# Devirtualized pseudocode — chain driver_14044d06f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d06f` |
| seed | `0xb8a0033876c0c052` |
| insns_emulated | `3948` |
| expected_insns | `1249` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1192 |
| raw mem_writes | 6731 |
| stmts after lifting | 2807 |
| constant-only writes before fold | 1334 |
| constant-only writes after fold  | 1334 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x607c6123328aa035
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a64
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
   t36 = concat(0xbd67dddc606aab, (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0))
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
  t217 = (v6739 + v6731)
  t218 = (v6785 - v6768)
  t219 = (v6768 + v2792)
  t220 = (v6826 * v6828)
  t221 = (v6838 ^ v6834)
  t222 = (v6840 * v6834)
  t223 = (v6851 >> 0x3c)
  t224 = (v6860 >> 0x20)
  t225 = (v6862 >> (zext<64>(extract<7:0>(v6853)) & 0x3f))
  t226 = (v6876 * v6828)
  t227 = (v6836 ^ v6882)
  t228 = (v6884 * v6882)
  t229 = (v6895 >> 0x3c)
  t230 = (v6904 >> 0x20)
  t231 = (v6906 >> (zext<64>(extract<7:0>(v6897)) & 0x3f))
  t232 = (v6869 ^ v6847)
  t233 = (v6920 * v6834)
  t234 = (v6913 ^ v6891)
  t235 = (v6931 * v6882)
  t236 = (v6938 ^ v6927)
  t237 = (v6949 ^ v6942)
  t238 = (v6951 + v2904)
  t239 = (v6966 * v6958)
  t240 = (v6972 + v6878)
  t241 = (v6974 + v6968)
  t242 = (v6982 * v5440)
  t243 = (v6878 - v6990)
  t244 = (v7002 + v6994)
  t245 = (v7050 * v7052)
  t246 = (v6994 + v7052)
  t247 = (v7054 + v6994)
  t248 = (v7100 * v5789)
  t249 = (v7042 - v7102)
  t250 = (v7058 - v7102)
  t251 = (v7118 - v7114)
  t252 = (v7084 - v7102)
  t253 = (v7142 - v7114)
  t254 = (v7092 - v7102)
  t255 = (v7172 - v7114)
  t256 = (v6990 + v6830)
  t257 = (v7212 + v7102)
  t258 = (v7220 + v7114)
  t259 = (v7308 - v7310)
  t260 = (v7580 - v4113)
  t261 = (v7582 + v7590)
  t262 = (v7707 | v5193)
  t263 = (v7709 | v5233)
  t264 = concat(0x0, ((v7728 == 0) ? 0x1 : 0x0))
  t265 = (v7732 | v5617)
  t266 = (v7734 | v5657)
  t267 = concat(0x0, ((v7753 == 0) ? 0x1 : 0x0))
  t268 = zext<?>(v7757)
  t269 = (v7765 | v6491)
  t270 = (v7790 * v7772)
  t271 = (v7796 + v7792)
  t272 = (v7798 * v2969)
  t273 = zext<?>(v7947)
  t274 = zext<?>(v7955)
  t275 = zext<?>(v8021)
  t276 = (v8036 >> 0x1e)
  t277 = zext<?>(v8067)
  t278 = zext<?>(v8070)
  t279 = concat(0x0, (((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v8112)
  t282 = zext<?>(v8123)
  t283 = zext<?>(v8131)
  t284 = zext<?>(v8140)
  t285 = zext<?>(v8149)
  t286 = (v8141 << 0x1e)
  t287 = (v8189 >> 0x3c)
  t288 = concat(0x0, extract<7:0>(v8191))
  t289 = zext<?>(v8236)
  t290 = concat(extract<63:8>(v8237), ((v8250 == 1) ? 0x1 : 0x0))
  t291 = concat(0x0, ((((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)))
  t292 = concat(0x0, (((((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)))
  t293 = concat(extract<63:8>(v8237), (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8356)
  t295 = zext<?>(v8365)
  t296 = concat(extract<63:8>(v8124), ((v8379 == 1) ? 0x1 : 0x0))
  t297 = concat(0x0, (extract<7:0>(v8191) + (((((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0))))
  t298 = concat(0x0, ((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) & ((v8379 == 1) ? 0x1 : 0x0)))
  t299 = concat(0x0, (((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) & ((v8379 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, ((((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) & ((v8379 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8191)))
  t301 = concat(0x0, ((extract<7:0>(v8191) + (((((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0))) - ((((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) & ((v8379 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8191))))
  t302 = (v8431 & v8164)
  t303 = zext<?>(v8441)
  t304 = (v8442 << 0x3c)
  t305 = (v8461 + v8444)
  t306 = (v8532 + v5311)
  t307 = (v8534 * v8542)
  t308 = (v8548 * v8542)
  t309 = (v8554 * v8542)
  t310 = (v8542 | v8560)
  t311 = (v8571 * v8569)
  t312 = (v8573 + v8577)
  t313 = (v8579 * v8562)
  t314 = (v8750 * v3047)
  t315 = (v8752 * v8756)
  t316 = (v8758 + v5468)
  t317 = (v8781 * v8756)
  t318 = (v8787 + v8783)
  t319 = (v8789 * v3060)
  t320 = (v8821 - v8814)
  t321 = (v8831 + v8823)
  t322 = -(v8569)
  t323 = (v8878 - v8587)
  t324 = (v8888 + v8577)
  t325 = (v8886 + v8906)
  t326 = (v8896 - v8906)
  t327 = (v8577 - v8912)
  t328 = (v8912 + v8874)
  t329 = (v9002 + v8994)
  t330 = (v9031 - v8544)
  t331 = (v9055 - v9047)
  t332 = (v9065 + v9057)
  t333 = (v9089 - v9081)
  t334 = (v9081 + v2792)
  t335 = (v9107 + v9099)
  t336 = (v9142 + v8556)
  t337 = (v9144 * v8560)
  t338 = (v8556 - v9152)
  t339 = (v9164 + v9156)
  t340 = (v9156 - v9174)
  t341 = (v9186 + v9178)
  t342 = (v9208 + v9200)
  t343 = (v9230 + v9222)
  t344 = (v9252 + v9244)
  t345 = (v8550 + v2982)
  t346 = (v9266 + v9152)
  t347 = (v9274 + v9174)
  t348 = (v9314 + v6807)
  t349 = (v9330 + v9322)
  t350 = (v9506 * v9504)
  t351 = (v9512 >> 0x20)
  t352 = (v9521 >> 0x3c)
  t353 = (v9514 >> (zext<64>(extract<7:0>(v9523)) & 0x3f))
  t354 = (v9530 ^ v9508)
  t355 = (v9539 * v9504)
  t356 = (v9546 ^ v9500)
  t357 = (v9502 << 0x30)
  t358 = (v9571 * v9550)
  t359 = -(v9573)
  t360 = (v9589 * v9550)
  t361 = (v9595 ^ v9500)
  t362 = (v9597 ^ v9591)
  t363 = (v9611 * v9550)
  t364 = (v9617 - v9613)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2805)
  t450 = extract<55:48>(v2805)
  t451 = extract<47:40>(v2805)
  t452 = extract<39:32>(v2805)
  t453 = extract<31:24>(v2805)
  t454 = extract<23:16>(v2805)
  t455 = extract<15:8>(v2805)
  t456 = extract<63:56>(v2818)
  t457 = extract<55:48>(v2818)
  t458 = extract<47:40>(v2818)
  t459 = extract<39:32>(v2818)
  t460 = extract<31:24>(v2818)
  t461 = extract<23:16>(v2818)
  t462 = extract<15:8>(v2818)
  t463 = extract<63:56>(v2934)
  t464 = extract<55:48>(v2934)
  t465 = extract<47:40>(v2934)
  t466 = extract<39:32>(v2934)
  t467 = extract<31:24>(v2934)
  t468 = extract<23:16>(v2934)
  t469 = extract<15:8>(v2934)
  t470 = extract<63:56>(v2969)
  t471 = extract<55:48>(v2969)
  t472 = extract<47:40>(v2969)
  t473 = extract<39:32>(v2969)
  t474 = extract<31:24>(v2969)
  t475 = extract<23:16>(v2969)
  t476 = extract<15:8>(v2969)
  t477 = extract<63:56>(v2995)
  t478 = extract<55:48>(v2995)
  t479 = extract<47:40>(v2995)
  t480 = extract<39:32>(v2995)
  t481 = extract<31:24>(v2995)
  t482 = extract<23:16>(v2995)
  t483 = extract<15:8>(v2995)
  t484 = extract<63:56>(v3021)
  t485 = extract<55:48>(v3021)
  t486 = extract<47:40>(v3021)
  t487 = extract<39:32>(v3021)
  t488 = extract<31:24>(v3021)
  t489 = extract<23:16>(v3021)
  t490 = extract<15:8>(v3021)
  t491 = extract<63:56>(v3034)
  t492 = extract<55:48>(v3034)
  t493 = extract<47:40>(v3034)
  t494 = extract<39:32>(v3034)
  t495 = extract<31:24>(v3034)
  t496 = extract<23:16>(v3034)
  t497 = extract<15:8>(v3034)
  t498 = extract<63:56>(v3047)
  t499 = extract<55:48>(v3047)
  t500 = extract<47:40>(v3047)
  t501 = extract<39:32>(v3047)
  t502 = extract<31:24>(v3047)
  t503 = extract<23:16>(v3047)
  t504 = extract<15:8>(v3047)
  t505 = extract<63:56>(v3060)
  t506 = extract<55:48>(v3060)
  t507 = extract<47:40>(v3060)
  t508 = extract<39:32>(v3060)
  t509 = extract<31:24>(v3060)
  t510 = extract<23:16>(v3060)
  t511 = extract<15:8>(v3060)
  t512 = extract<63:56>(v3073)
  t513 = extract<55:48>(v3073)
  t514 = extract<47:40>(v3073)
  t515 = extract<39:32>(v3073)
  t516 = extract<31:24>(v3073)
  t517 = extract<23:16>(v3073)
  t518 = extract<15:8>(v3073)
  t519 = extract<63:56>(v3086)
  t520 = extract<55:48>(v3086)
  t521 = extract<47:40>(v3086)
  t522 = extract<39:32>(v3086)
  t523 = extract<31:24>(v3086)
  t524 = extract<23:16>(v3086)
  t525 = extract<15:8>(v3086)
  t526 = extract<31:0>(v3105)
  t527 = (v3109 & 0x7ffffffc)
  t528 = extract<31:24>(v3112)
  t529 = extract<23:16>(v3112)
  t530 = extract<15:8>(v3112)
  t531 = (v3129 & 0x7fffffff)
  t532 = extract<31:0>(v3153)
  t533 = (v3160 & 0x7fffffff)
  t534 = extract<31:24>(v3163)
  t535 = extract<23:16>(v3163)
  t536 = extract<15:8>(v3163)
  t537 = (v3112 - v3134)
  t538 = extract<31:0>(v3195)
  t539 = extract<31:0>((v3198 + v3153))
  t540 = (v3206 & 0x7fffffff)
  t541 = extract<63:56>(v3242)
  t542 = extract<55:48>(v3242)
  t543 = extract<47:40>(v3242)
  t544 = extract<39:32>(v3242)
  t545 = extract<31:24>(v3242)
  t546 = extract<23:16>(v3242)
  t547 = extract<15:8>(v3242)
  t548 = (v3163 - v3225)
  t549 = (v3197 & 0x7fffffff)
  t550 = ((((((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0) & ((v3283 == 1) ? 0x1 : 0x0)) | (((~(v3270) & ~(v3274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3242))
  t551 = zext<?>(v3309)
  t552 = extract<63:56>(v3546)
  t553 = extract<55:48>(v3546)
  t554 = extract<47:40>(v3546)
  t555 = extract<39:32>(v3546)
  t556 = extract<31:24>(v3546)
  t557 = extract<23:16>(v3546)
  t558 = extract<15:8>(v3546)
  t559 = (v3756 & 0x7fffffff)
  t560 = (v3112 - v3765)
  t561 = extract<31:0>(v3808)
  t562 = (extract<31:0>(v3153) + v3810)
  t563 = (0x7fffffff & v3819)
  t564 = (v3163 - v3828)
  t565 = (v3810 & 0x7fffffff)
  t566 = ((((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) & ((v3880 == 1) ? 0x1 : 0x0)) | (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0)) + v3257)
  t567 = zext<?>(v3915)
  t568 = extract<63:56>(v3952)
  t569 = extract<55:48>(v3952)
  t570 = extract<47:40>(v3952)
  t571 = extract<39:32>(v3952)
  t572 = extract<31:24>(v3952)
  t573 = extract<23:16>(v3952)
  t574 = extract<15:8>(v3952)
  t575 = (extract<31:0>(v3952) * 0x79c90813)
  t576 = extract<31:0>((v3974 + v3968))
  t577 = (v3981 + 0x8bbd3762)
  t578 = (0xcecffdeb + v3967)
  t579 = (v3993 + 0x8bbd3762)
  t580 = extract<63:56>(v3985)
  t581 = extract<55:48>(v3985)
  t582 = extract<47:40>(v3985)
  t583 = extract<39:32>(v3985)
  t584 = extract<31:24>(v3984)
  t585 = extract<23:16>(v3984)
  t586 = extract<15:8>(v3984)
  t587 = (v3984 & 0x3ffff)
  t588 = (v4006 & 0x3ffff)
  t589 = extract<63:56>(v3926)
  t590 = extract<55:48>(v3926)
  t591 = extract<47:40>(v3926)
  t592 = extract<39:32>(v3926)
  t593 = extract<31:24>(v3926)
  t594 = extract<23:16>(v3926)
  t595 = extract<15:8>(v3926)
  t596 = extract<63:56>(v4198)
  t597 = extract<55:48>(v4198)
  t598 = extract<47:40>(v4198)
  t599 = extract<39:32>(v4198)
  t600 = extract<31:24>(v4198)
  t601 = extract<23:16>(v4198)
  t602 = extract<15:8>(v4198)
  t603 = (v3984 >> 0x12)
  t604 = (v4067 - v4059)
  t605 = extract<31:0>(v4296)
  t606 = (v4304 << 0x12)
  t607 = (v4313 | v4075)
  t608 = (0x8cf620f5 - v4321)
  t609 = (v4338 + 0x7309df0b)
  t610 = (v4347 + v4321)
  t611 = extract<31:24>(v4362)
  t612 = extract<23:16>(v4362)
  t613 = extract<15:8>(v4362)
  t614 = extract<63:56>(v4980)
  t615 = extract<55:48>(v4980)
  t616 = extract<47:40>(v4980)
  t617 = extract<39:32>(v4980)
  t618 = extract<31:24>(v4980)
  t619 = extract<23:16>(v4980)
  t620 = extract<15:8>(v4980)
  t621 = extract<63:56>(v5193)
  t622 = extract<55:48>(v5193)
  t623 = extract<47:40>(v5193)
  t624 = extract<39:32>(v5193)
  t625 = extract<31:24>(v5193)
  t626 = extract<23:16>(v5193)
  t627 = extract<15:8>(v5193)
  t628 = extract<63:56>(v5233)
  t629 = extract<55:48>(v5233)
  t630 = extract<47:40>(v5233)
  t631 = extract<39:32>(v5233)
  t632 = extract<31:24>(v5233)
  t633 = extract<23:16>(v5233)
  t634 = extract<15:8>(v5233)
  t635 = extract<63:56>(v5311)
  t636 = extract<55:48>(v5311)
  t637 = extract<47:40>(v5311)
  t638 = extract<39:32>(v5311)
  t639 = extract<31:24>(v5311)
  t640 = extract<23:16>(v5311)
  t641 = extract<15:8>(v5311)
  t642 = extract<63:56>(v5417)
  t643 = extract<55:48>(v5417)
  t644 = extract<47:40>(v5417)
  t645 = extract<39:32>(v5417)
  t646 = extract<31:24>(v5417)
  t647 = extract<23:16>(v5417)
  t648 = extract<15:8>(v5417)
  t649 = (extract<31:0>(v5437) & extract<31:0>(v5355))
  t650 = extract<63:56>(v5440)
  t651 = extract<55:48>(v5440)
  t652 = extract<47:40>(v5440)
  t653 = extract<39:32>(v5440)
  t654 = extract<31:24>(v5439)
  t655 = extract<23:16>(v5439)
  t656 = extract<15:8>(v5439)
  t657 = extract<63:56>(v5617)
  t658 = extract<55:48>(v5617)
  t659 = extract<47:40>(v5617)
  t660 = extract<39:32>(v5617)
  t661 = extract<31:24>(v5617)
  t662 = extract<23:16>(v5617)
  t663 = extract<15:8>(v5617)
  t664 = extract<63:56>(v5657)
  t665 = extract<55:48>(v5657)
  t666 = extract<47:40>(v5657)
  t667 = extract<39:32>(v5657)
  t668 = extract<31:24>(v5657)
  t669 = extract<23:16>(v5657)
  t670 = extract<15:8>(v5657)
  t671 = extract<63:56>(v5468)
  t672 = extract<55:48>(v5468)
  t673 = extract<47:40>(v5468)
  t674 = extract<39:32>(v5468)
  t675 = extract<31:24>(v5468)
  t676 = extract<23:16>(v5468)
  t677 = extract<15:8>(v5468)
  t678 = extract<63:56>(v5766)
  t679 = extract<55:48>(v5766)
  t680 = extract<47:40>(v5766)
  t681 = extract<39:32>(v5766)
  t682 = extract<31:24>(v5766)
  t683 = extract<23:16>(v5766)
  t684 = extract<15:8>(v5766)
  t685 = (extract<31:0>(v5786) & extract<31:0>(v5693))
  t686 = extract<63:56>(v5789)
  t687 = extract<55:48>(v5789)
  t688 = extract<47:40>(v5789)
  t689 = extract<39:32>(v5789)
  t690 = extract<31:24>(v5788)
  t691 = extract<23:16>(v5788)
  t692 = extract<15:8>(v5788)
  t693 = extract<7:0>(v4362)
  t694 = extract<63:56>(v6689)
  t695 = extract<55:48>(v6689)
  t696 = extract<47:40>(v6689)
  t697 = extract<39:32>(v6689)
  t698 = extract<31:24>(v6689)
  t699 = extract<23:16>(v6689)
  t700 = extract<15:8>(v6689)
  t701 = extract<63:56>(v6807)
  t702 = extract<55:48>(v6807)
  t703 = extract<47:40>(v6807)
  t704 = extract<39:32>(v6807)
  t705 = extract<31:24>(v6807)
  t706 = extract<23:16>(v6807)
  t707 = extract<15:8>(v6807)
  t708 = extract<63:56>(v7276)
  t709 = extract<55:48>(v7276)
  t710 = extract<47:40>(v7276)
  t711 = extract<39:32>(v7276)
  t712 = extract<31:24>(v7276)
  t713 = extract<23:16>(v7276)
  t714 = extract<15:8>(v7276)
  t715 = extract<63:56>(v7435)
  t716 = extract<55:48>(v7435)
  t717 = extract<47:40>(v7435)
  t718 = extract<39:32>(v7435)
  t719 = extract<31:24>(v7435)
  t720 = extract<23:16>(v7435)
  t721 = extract<15:8>(v7435)
  t722 = (extract<31:0>(v7730) & extract<31:0>(v7755))
  t723 = extract<63:56>(v7772)
  t724 = extract<55:48>(v7772)
  t725 = extract<47:40>(v7772)
  t726 = extract<39:32>(v7772)
  t727 = extract<31:24>(v7772)
  t728 = extract<23:16>(v7772)
  t729 = extract<15:8>(v7772)
  t730 = extract<63:56>(v7806)
  t731 = extract<55:48>(v7806)
  t732 = extract<47:40>(v7806)
  t733 = extract<39:32>(v7806)
  t734 = extract<31:24>(v7806)
  t735 = extract<23:16>(v7806)
  t736 = extract<15:8>(v7806)
  t737 = extract<31:0>(v7945)
  t738 = extract<63:56>(v7976)
  t739 = extract<55:48>(v7976)
  t740 = extract<47:40>(v7976)
  t741 = extract<39:32>(v7976)
  t742 = extract<31:24>(v7976)
  t743 = extract<23:16>(v7976)
  t744 = extract<15:8>(v7976)
  t745 = (v7955 & 0x3fffffff)
  t746 = extract<31:0>(v8040)
  t747 = -(v8021)
  t748 = (v8067 + extract<31:0>(v8093))
  t749 = (v8112 & 0x3fffffff)
  t750 = (v8112 - v8070)
  t751 = (v8131 - extract<31:0>(v8110))
  t752 = (0x3fffffff & v8140)
  t753 = -(v8123)
  t754 = (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)
  t755 = (extract<31:0>(v8040) + extract<31:0>(v8093))
  t756 = (v8236 & 0x3fffffff)
  t757 = (v8149 - v8123)
  t758 = extract<63:56>(v8278)
  t759 = extract<55:48>(v8278)
  t760 = extract<47:40>(v8278)
  t761 = extract<39:32>(v8278)
  t762 = extract<31:24>(v8278)
  t763 = extract<23:16>(v8278)
  t764 = extract<15:8>(v8278)
  t765 = extract<63:56>(v8291)
  t766 = extract<55:48>(v8291)
  t767 = extract<47:40>(v8291)
  t768 = extract<39:32>(v8291)
  t769 = extract<31:24>(v8291)
  t770 = extract<23:16>(v8291)
  t771 = extract<15:8>(v8291)
  t772 = extract<63:56>(v8304)
  t773 = extract<55:48>(v8304)
  t774 = extract<47:40>(v8304)
  t775 = extract<39:32>(v8304)
  t776 = extract<31:24>(v8304)
  t777 = extract<23:16>(v8304)
  t778 = extract<15:8>(v8304)
  t779 = extract<63:56>(v8341)
  t780 = extract<55:48>(v8341)
  t781 = extract<47:40>(v8341)
  t782 = extract<39:32>(v8341)
  t783 = extract<31:24>(v8341)
  t784 = extract<23:16>(v8341)
  t785 = extract<15:8>(v8341)
  t786 = (v8070 + extract<31:0>(v8110))
  t787 = -(v8356)
  t788 = (v8365 & 0x3fffffff)
  t789 = ((extract<7:0>(v8191) + (((((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0))) - ((((((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0) & ((v8379 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8191)))
  t790 = zext<?>(v8440)
  t791 = extract<63:56>(v8762)
  t792 = extract<55:48>(v8762)
  t793 = extract<47:40>(v8762)
  t794 = extract<39:32>(v8762)
  t795 = extract<31:24>(v8762)
  t796 = extract<23:16>(v8762)
  t797 = extract<15:8>(v8762)
  t798 = extract<63:56>(v8797)
  t799 = extract<55:48>(v8797)
  t800 = extract<47:40>(v8797)
  t801 = extract<39:32>(v8797)
  t802 = extract<31:24>(v8797)
  t803 = extract<23:16>(v8797)
  t804 = extract<15:8>(v8797)
  t805 = extract<63:56>(v9012)
  t806 = extract<55:48>(v9012)
  t807 = extract<47:40>(v9012)
  t808 = extract<39:32>(v9012)
  t809 = extract<31:24>(v9012)
  t810 = extract<23:16>(v9012)
  t811 = extract<15:8>(v9012)
  t812 = extract<63:56>(v9123)
  t813 = extract<55:48>(v9123)
  t814 = extract<47:40>(v9123)
  t815 = extract<39:32>(v9123)
  t816 = extract<31:24>(v9123)
  t817 = extract<23:16>(v9123)
  t818 = extract<15:8>(v9123)
  t819 = extract<63:56>(v9386)
  t820 = extract<55:48>(v9386)
  t821 = extract<47:40>(v9386)
  t822 = extract<39:32>(v9386)
  t823 = extract<31:24>(v9386)
  t824 = extract<23:16>(v9386)
  t825 = extract<15:8>(v9386)
  t826 = extract<63:56>(v9416)
  t827 = extract<55:48>(v9416)
  t828 = extract<47:40>(v9416)
  t829 = extract<39:32>(v9416)
  t830 = extract<31:24>(v9416)
  t831 = extract<23:16>(v9416)
  t832 = extract<15:8>(v9416)
  t833 = extract<7:0>(v9564)
  t834 = (0x2 * extract<7:0>(v9564))
  t835 = (0x3 * extract<7:0>(v9564))
  t836 = (0x4 * extract<7:0>(v9564))
  t837 = (0x5 * extract<7:0>(v9564))
  t838 = (0x6 * extract<7:0>(v9564))
  t839 = (0x7 * extract<7:0>(v9564))
  t840 = (0x8 * extract<7:0>(v9564))
  t841 = (0x9 * extract<7:0>(v9564))
  t842 = (0xa * extract<7:0>(v9564))
  t843 = (0xb * extract<7:0>(v9564))
  t844 = (0xc * extract<7:0>(v9564))
  t845 = (0xd * extract<7:0>(v9564))
  t846 = (0xe * extract<7:0>(v9564))
  t847 = (0xf * extract<7:0>(v9564))
  t848 = (0x10 * extract<7:0>(v9564))
  t849 = (0x11 * extract<7:0>(v9564))
  t850 = (0x12 * extract<7:0>(v9564))
  t851 = (0x13 * extract<7:0>(v9564))
  t852 = (0x14 * extract<7:0>(v9564))
  t853 = (0x15 * extract<7:0>(v9564))
  t854 = (0x16 * extract<7:0>(v9564))
  t855 = (0x17 * extract<7:0>(v9564))
  t856 = (0x18 * extract<7:0>(v9564))
  t857 = (0x19 * extract<7:0>(v9564))
  t858 = (0x1a * extract<7:0>(v9564))
  t859 = (0x1b * extract<7:0>(v9564))
  t860 = (0x1c * extract<7:0>(v9564))
  t861 = (0x1d * extract<7:0>(v9564))
  t862 = (0x1e * extract<7:0>(v9564))
  t863 = (0x1f * extract<7:0>(v9564))
  t864 = (0x20 * extract<7:0>(v9564))
  t865 = (0x21 * extract<7:0>(v9564))
  t866 = (0x22 * extract<7:0>(v9564))
  t867 = (0x23 * extract<7:0>(v9564))
  t868 = (0x24 * extract<7:0>(v9564))
  t869 = (0x25 * extract<7:0>(v9564))
  t870 = (0x26 * extract<7:0>(v9564))
  t871 = (0x27 * extract<7:0>(v9564))
  t872 = (0x28 * extract<7:0>(v9564))
  t873 = (0x29 * extract<7:0>(v9564))
  t874 = (0x2a * extract<7:0>(v9564))
  t875 = (0x2b * extract<7:0>(v9564))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142624c6b: mov rax, qword ptr [r12]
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

    // 0x141151f06: add r14, rcx
    r14 = v3730;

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

    // 0x141152298: add rcx, rsi
    rcx = v4932;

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

    // 0x1411523b5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4661;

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
    r8 = v6723;

    // 0x141152887: add rcx, r8
    rcx = t217;

    // 0x14115288a: add rdi, r9
    rdi = v6572;

    // 0x141152894: add rdi, rcx
    rdi = v6749;

    // 0x1411528a8: sub rax, rdi
    rax = t218;

    // 0x1411528ab: add rdi, qword ptr [rbp - 0x108]
    rdi = t219;

    // 0x1411528b6: add rax, rdi
    rax = v6795;

    // 0x1411528c7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3985;

    // 0x1411528ce: imul rax, rsi
    rax = t220;

    // 0x1411528dc: mov r10, qword ptr [rbp - 0x110]
    r10 = v4980;

    // 0x1411528e3: mov r9, r10
    r9 = v6836;

    // 0x1411528e6: xor r9, rdx
    r9 = t221;

    // 0x1411528e9: imul r9, rdx
    r9 = t222;

    // 0x1411528ed: mov rcx, r9
    rcx = v6847;

    // 0x1411528f0: shr rcx, 0x3c
    rcx = t223;

    // 0x1411528f4: mov r8, r9
    r8 = v6847;

    // 0x1411528f7: shr r8, 0x20
    r8 = t224;

    // 0x1411528fb: shr r8, cl
    r8 = t225;

    // 0x141152908: imul rdi, rsi
    rdi = t226;

    // 0x141152916: xor r10, rsi
    r10 = t227;

    // 0x141152919: imul r10, rsi
    r10 = t228;

    // 0x14115291d: mov rcx, r10
    rcx = v6891;

    // 0x141152920: shr rcx, 0x3c
    rcx = t229;

    // 0x141152924: mov rbx, r10
    rbx = v6891;

    // 0x141152927: shr rbx, 0x20
    rbx = t230;

    // 0x14115292b: shr rbx, cl
    rbx = t231;

    // 0x14115292e: xor r8, r9
    r8 = t232;

    // 0x141152931: imul r8, rdx
    r8 = t233;

    // 0x141152935: xor rbx, r10
    rbx = t234;

    // 0x141152938: imul rbx, rsi
    rbx = t235;

    // 0x14115293c: xor rbx, r8
    rbx = t236;

    // 0x141152949: xor rcx, rbx
    rcx = t237;

    // 0x14115294c: add rcx, qword ptr [rbp - 0x50]
    rcx = t238;

    // 0x14115295a: imul rdx, rcx
    rdx = t239;

    // 0x141152968: add r13, rdi
    r13 = t240;

    // 0x14115296b: add r13, rdx
    r13 = t241;

    // 0x14115296e: imul r13, qword ptr [rbp - 0x68]
    r13 = t242;

    // 0x141152973: sub rdi, r13
    rdi = t243;

    // 0x141152976: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3952;

    // 0x14115297d: add rbx, rdi
    rbx = t244;

    // 0x141152980: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2844;

    // 0x141152990: mov r9, qword ptr [rbp - 0x10]
    r9 = v6625;

    // 0x141152994: mov rsi, r9
    rsi = v7031;

    // 0x14115299a: add rsi, rdi
    rsi = v6994;

    // 0x1411529a7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1411529ab: imul rdx, rcx
    rdx = t245;

    // 0x1411529af: lea r8, [rdi + rcx]
    r8 = t246;

    // 0x1411529bf: add r9, rdi
    r9 = v6994;

    // 0x1411529c2: add rdx, rdi
    rdx = t247;

    // 0x1411529c5: mov rdi, rbx
    rdi = v7004;

    // 0x1411529c8: imul rdi, qword ptr [rbp - 0x58]
    rdi = t248;

    // 0x1411529cd: sub rsi, rdi
    rsi = t249;

    // 0x1411529d0: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7106;

    // 0x1411529d5: sub r8, rdi
    r8 = t250;

    // 0x1411529d8: sub r8, rsi
    r8 = t251;

    // 0x1411529db: mov rcx, r8
    rcx = v7126;

    // 0x1411529de: mov r12, qword ptr [rbp - 0x48]
    r12 = v6532;

    // 0x1411529e6: sub r9, rdi
    r9 = t252;

    // 0x1411529e9: sub r9, rsi
    r9 = t253;

    // 0x1411529ec: sub r9, rcx
    r9 = v7150;

    // 0x1411529ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v6590;

    // 0x1411529f7: sub rdx, rdi
    rdx = t254;

    // 0x1411529fa: sub rdx, rsi
    rdx = t255;

    // 0x1411529fd: sub rdx, rcx
    rdx = v7180;

    // 0x141152a00: add rcx, r9
    rcx = v7168;

    // 0x141152a03: sub rdx, r9
    rdx = v7188;

    // 0x141152a06: add r13, rax
    r13 = t256;

    // 0x141152a09: add r13, rdi
    r13 = t257;

    // 0x141152a0c: add r13, rsi
    r13 = t258;

    // 0x141152a0f: sub r8, rcx
    r8 = v7126;

    // 0x141152a12: add r13, rcx
    r13 = v7228;

    // 0x141152a19: sub rdx, r8
    rdx = v7204;

    // 0x141152a1c: add r13, r8
    r13 = v7244;

    // 0x141152a23: add r13, rdx
    r13 = v7264;

    // 0x141152a2d: mov r8, r11
    r8 = v7012;

    // 0x141152a38: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2818;

    // 0x141152a3f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3034;

    // 0x141152a46: sub rsi, rdi
    rsi = t259;

    // 0x141152a49: mov rcx, r15
    rcx = v6757;

    // 0x141152a53: or rcx, r14
    rcx = v6783;

    // 0x141152a56: mov r11, rcx
    r11 = v7333;

    // 0x141152a59: mov rcx, r12
    rcx = v7136;

    // 0x141152a5c: or rcx, qword ptr [rbp - 0x100]
    rcx = v2872;

    // 0x141152a6d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6014;

    // 0x141152a74: mov rbx, r9
    rbx = v7370;

    // 0x141152a7b: or rbx, rcx
    rbx = v7344;

    // 0x141152a86: or rax, r11
    rax = v7340;

    // 0x141152a91: add rax, rdi
    rax = v7310;

    // 0x141152ab5: mov rax, r15
    rax = v6757;

    // 0x141152ab8: mov r13, r10
    r13 = v7166;

    // 0x141152abb: or rax, r10
    rax = v7166;

    // 0x141152abe: or rcx, rax
    rcx = v7477;

    // 0x141152ac1: or rcx, r9
    rcx = v7370;

    // 0x141152ac4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2831;

    // 0x141152ae4: sub rdi, rcx
    rdi = v7512;

    // 0x141152ae7: add rcx, rdx
    rcx = v7456;

    // 0x141152aff: add rdx, rdi
    rdx = v7538;

    // 0x141152b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2934;

    // 0x141152b0d: sub rcx, qword ptr [rbp - 0x170]
    rcx = t260;

    // 0x141152b1e: add rcx, rdx
    rcx = t261;

    // 0x141152b21: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4094;

    // 0x141152b2c: mov r10, rbx
    r10 = v7390;

    // 0x141152b2f: mov r15, rbx
    r15 = v7390;

    // 0x141152b36: add rdx, qword ptr [rbp - 0xc0]
    rdx = v7602;

    // 0x141152b3d: sub rdx, r15
    rdx = v7618;

    // 0x141152b40: sub rcx, r15
    rcx = v7592;

    // 0x141152b43: add r15, qword ptr [rbp - 0x188]
    r15 = v4150;

    // 0x141152b4e: sub rcx, rdx
    rcx = v7634;

    // 0x141152b51: add r15, rdx
    r15 = v7642;

    // 0x141152b58: add r15, rcx
    r15 = v7662;

    // 0x141152b5b: or r14, r12
    r14 = v7136;

    // 0x141152b5e: or r14, rax
    r14 = v7477;

    // 0x141152b65: mov rax, qword ptr [rbp - 0x130]
    rax = v5417;

    // 0x141152b6c: or rax, qword ptr [rbp - 0x138]
    rax = t262;

    // 0x141152b75: or rax, qword ptr [rbp - 0x140]
    rax = t263;

    // 0x141152b7c: setne dl
    rdx = t264;

    // 0x141152b7f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5766;

    // 0x141152b86: or rcx, qword ptr [rbp - 0x120]
    rcx = t265;

    // 0x141152b8f: or rcx, qword ptr [rbp - 0x128]
    rcx = t266;

    // 0x141152b96: setne al
    rax = t267;

    // 0x141152b99: and edx, eax
    rdx = t268;

    // 0x141152b9b: or rdx, r14
    rdx = v7758;

    // 0x141152b9e: or rdx, qword ptr [rbp - 0x18]
    rdx = t269;

    // 0x141152bb0: imul rax, rdx
    rax = t270;

    // 0x141152bbe: add rcx, rax
    rcx = t271;

    // 0x141152bc1: imul rcx, qword ptr [rbp - 0x60]
    rcx = t272;

    // 0x141152bca: mov r9, qword ptr [rbp - 0x10]
    r9 = v6625;

    // 0x141152bce: mov rax, r9
    rax = v7821;

    // 0x141152bec: and rsi, r8
    rsi = v7845;

    // 0x141152c02: mov rax, qword ptr [rbp - 0x20]
    rax = v5281;

    // 0x141152c06: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4813;

    // 0x141152c1b: or rdi, r8
    rdi = v7879;

    // 0x141152c1e: mov r8, r9
    r8 = v7821;

    // 0x141152c24: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3073;

    // 0x141152c2b: or eax, ecx
    rax = t273;

    // 0x141152c2d: add r9d, ecx
    r9 = t274;

    // 0x141152c30: mov ebx, r9d
    rbx = t274;

    // 0x141152c36: mov rax, qword ptr [rbp - 0xc8]
    rax = v2995;

    // 0x141152c3d: sub rax, rdi
    rax = v7974;

    // 0x141152c5c: and ebx, esi
    rbx = t275;

    // 0x141152c61: mov rdx, rcx
    rdx = v7945;

    // 0x141152c64: mov r11, rcx
    r11 = v7945;

    // 0x141152c67: shr rdx, 0x1e
    rdx = t276;

    // 0x141152c6b: mov r10, r8
    r10 = v7941;

    // 0x141152c6e: mov r12, r8
    r12 = v7941;

    // 0x141152c7b: lea r8d, [r10 + rdx]
    r8 = t277;

    // 0x141152c7f: or r10d, edx
    r10 = t278;

    // 0x141152c86: seta cl
    rcx = t279;

    // 0x141152c8e: seta al
    rax = t280;

    // 0x141152c91: add r8d, ecx
    r8 = t281;

    // 0x141152c94: mov ebx, r8d
    rbx = t281;

    // 0x141152c97: and ebx, esi
    rbx = t282;

    // 0x141152c99: sub r8d, r10d
    r8 = t283;

    // 0x141152c9c: sub r8d, eax
    r8 = t284;

    // 0x141152c9f: and esi, r8d
    rsi = t285;

    // 0x141152ca2: shl r8, 0x1e
    r8 = t286;

    // 0x141152ca6: or r9, r8
    r9 = v8157;

    // 0x141152cb1: mov r8, r11
    r8 = v8038;

    // 0x141152cb4: shr r8, 0x3c
    r8 = t287;

    // 0x141152cbb: or r11b, r8b
    r11 = t288;

    // 0x141152cc5: mov r13, qword ptr [rbp - 0x178]
    r13 = v4836;

    // 0x141152ccc: mov r12, qword ptr [rbp - 0x160]
    r12 = v4944;

    // 0x141152cd3: mov r14, qword ptr [rbp - 0x150]
    r14 = v5296;

    // 0x141152cde: add edx, ecx
    rdx = t289;

    // 0x141152ce6: sete dl
    rdx = t290;

    // 0x141152ce9: and cl, dl
    rcx = t291;

    // 0x141152ceb: or cl, byte ptr [rbp - 1]
    rcx = t292;

    // 0x141152cf0: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x141152cf7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6807;

    // 0x141152cff: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7276;

    // 0x141152d0b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7435;

    // 0x141152d17: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7561;

    // 0x141152d28: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7806;

    // 0x141152d34: seta dl
    rdx = t293;

    // 0x141152d37: add r10d, eax
    r10 = t294;

    // 0x141152d3a: neg r10d
    r10 = t295;

    // 0x141152d44: sete bl
    rbx = t296;

    // 0x141152d47: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8171;

    // 0x141152d4b: add sil, r8b
    rsi = t288;

    // 0x141152d4e: add sil, cl
    rsi = t297;

    // 0x141152d51: and al, bl
    rax = t298;

    // 0x141152d53: or al, dl
    rax = t299;

    // 0x141152d55: add al, r11b
    rax = t300;

    // 0x141152d58: sub sil, al
    rsi = t301;

    // 0x141152d65: and rax, r9
    rax = t302;

    // 0x141152d68: movzx ecx, sil
    rcx = t303;

    // 0x141152d6c: shl rcx, 0x3c
    rcx = t304;

    // 0x141152d70: sub rax, rdi
    rax = v8433;

    // 0x141152d73: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7995;

    // 0x141152d7a: sub rax, rsi
    rax = v8451;

    // 0x141152d7d: add rax, rcx
    rax = t305;

    // 0x141152d84: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7976;

    // 0x141152d8b: sub rdx, rsi
    rdx = v8479;

    // 0x141152d93: add rcx, rax
    rcx = v8489;

    // 0x141152d96: sub rdx, rax
    rdx = v8481;

    // 0x141152d9e: add rdx, rcx
    rdx = v8493;

    // 0x141152db3: add r11, qword ptr [rbp - 0x190]
    r11 = t306;

    // 0x141152dba: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5440;

    // 0x141152dbe: imul r11, rdi
    r11 = t307;

    // 0x141152dcc: imul rax, rdi
    rax = t308;

    // 0x141152dda: imul rcx, rdi
    rcx = t309;

    // 0x141152dde: mov r13, qword ptr [rbp - 0x58]
    r13 = v5789;

    // 0x141152de2: or rdi, r13
    rdi = t310;

    // 0x141152de5: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3086;

    // 0x141152df6: imul rbx, r14
    rbx = t311;

    // 0x141152e04: add rbx, rsi
    rbx = t312;

    // 0x141152e07: imul rbx, rdi
    rbx = t313;

    // 0x141152e0b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3008;

    // 0x141152e32: add r8, r10
    r8 = v8591;

    // 0x141152e3f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2844;

    // 0x141152e49: sub rdi, r10
    rdi = v8621;

    // 0x141152e59: add r10, r9
    r10 = v8638;

    // 0x141152e5c: mov r15, qword ptr [rbp - 0x18]
    r15 = v6491;

    // 0x141152e60: imul r10, r15
    r10 = v8646;

    // 0x141152e64: add r8, r10
    r8 = v8656;

    // 0x141152e6a: mov r10, qword ptr [rbp - 0x50]
    r10 = v7689;

    // 0x141152e72: add r9, r8
    r9 = v8660;

    // 0x141152e7d: or r10, qword ptr [rbp - 0x100]
    r10 = v2872;

    // 0x141152e84: or r10, qword ptr [rbp - 0x30]
    r10 = v7370;

    // 0x141152e88: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3021;

    // 0x141152e8f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3754;

    // 0x141152e96: sub rdi, r8
    rdi = v8715;

    // 0x141152e9d: add rdi, r8
    rdi = v8717;

    // 0x141152eb2: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t314;

    // 0x141152eba: mov r8, qword ptr [rbp - 0x70]
    r8 = v7772;

    // 0x141152ebe: imul rdi, r8
    rdi = t315;

    // 0x141152ec2: add rdi, qword ptr [rbp - 0x168]
    rdi = t316;

    // 0x141152edb: imul rdi, r8
    rdi = t317;

    // 0x141152ee9: add r8, rdi
    r8 = t318;

    // 0x141152eec: imul r8, qword ptr [rbp - 0x1a8]
    r8 = t319;

    // 0x141152f09: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3073;

    // 0x141152f10: sub rdx, rdi
    rdx = t320;

    // 0x141152f1d: add r8, rdx
    r8 = t321;

    // 0x141152f31: add r9, r8
    r9 = v8847;

    // 0x141152f3c: mov r8, r14
    r8 = v8569;

    // 0x141152f3f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7906;

    // 0x141152f43: sub rdx, r14
    rdx = t322;

    // 0x141152f46: mov r9, rbx
    r9 = v8587;

    // 0x141152f49: sub rdx, rbx
    rdx = t323;

    // 0x141152f4c: add rdx, rsi
    rdx = t324;

    // 0x141152f4f: mov rdi, rdx
    rdi = v8896;

    // 0x141152f52: imul rdi, r15
    rdi = v8904;

    // 0x141152f56: mov r14, r15
    r14 = v8654;

    // 0x141152f59: add r9, rdi
    r9 = t325;

    // 0x141152f5c: sub rdx, rdi
    rdx = t326;

    // 0x141152f5f: sub rsi, r9
    rsi = t327;

    // 0x141152f62: mov rdi, rsi
    rdi = v8928;

    // 0x141152f65: mov r10, qword ptr [rbp - 0x48]
    r10 = v6532;

    // 0x141152f6d: sub rdx, rdi
    rdx = v8920;

    // 0x141152f70: mov r15, qword ptr [rbp - 0x28]
    r15 = v6590;

    // 0x141152f78: sub rsi, rdi
    rsi = v8928;

    // 0x141152f7b: sub rsi, rdx
    rsi = v8958;

    // 0x141152f83: add r9, r8
    r9 = t328;

    // 0x141152f86: add r9, rdi
    r9 = v8978;

    // 0x141152f89: add r9, rdx
    r9 = v8986;

    // 0x141152f96: add rdi, r9
    rdi = t329;

    // 0x141152f99: add rdi, rsi
    rdi = v9004;

    // 0x141152fae: sub rsi, r11
    rsi = t330;

    // 0x141152fb5: mov r8, r10
    r8 = v8938;

    // 0x141152fb8: add rsi, r11
    rsi = v8544;

    // 0x141152fbb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6689;

    // 0x141152fc2: sub rdi, rsi
    rdi = t331;

    // 0x141152fcf: add rdx, rdi
    rdx = t332;

    // 0x141152fd2: mov r10, qword ptr [rbp - 0x88]
    r10 = v6757;

    // 0x141152fdd: add rdx, rsi
    rdx = v9047;

    // 0x141152fea: sub rsi, rdx
    rsi = t333;

    // 0x141152fed: add rdx, qword ptr [rbp - 0x108]
    rdx = t334;

    // 0x141152ffe: add rdi, rdx
    rdi = t335;

    // 0x141153001: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6783;

    // 0x141153009: add rdi, rsi
    rdi = v9109;

    // 0x14115301e: add rdx, rcx
    rdx = t336;

    // 0x141153021: imul rdx, r13
    rdx = t337;

    // 0x141153025: sub rcx, rdx
    rcx = t338;

    // 0x141153032: add rsi, rcx
    rsi = t339;

    // 0x141153035: imul rsi, r14
    rsi = v9166;

    // 0x141153039: sub rcx, rsi
    rcx = t340;

    // 0x141153046: add rdi, rcx
    rdi = t341;

    // 0x14115304d: sub rcx, rdi
    rcx = v9178;

    // 0x14115305a: add r8, rcx
    r8 = t342;

    // 0x141153061: sub rcx, r8
    rcx = v9200;

    // 0x14115306e: add r9, rcx
    r9 = t343;

    // 0x141153075: sub rcx, r9
    rcx = v9222;

    // 0x141153082: add r10, rcx
    r10 = t344;

    // 0x141153089: add rax, qword ptr [rbp - 0xd8]
    rax = t345;

    // 0x141153090: add rax, rdx
    rax = t346;

    // 0x141153093: add rax, rsi
    rax = t347;

    // 0x141153096: add rax, rdi
    rax = v9282;

    // 0x141153099: add rax, r8
    rax = v9290;

    // 0x14115309c: add rax, r9
    rax = v9298;

    // 0x14115309f: add rax, r10
    rax = v9306;

    // 0x1411530a2: add rax, qword ptr [rbp - 0x38]
    rax = t348;

    // 0x1411530b0: add rcx, rax
    rcx = t349;

    // 0x1411530ba: pop rbp
    rbp = v2057;

    // 0x1404761fc: mov rsp, r12
    rsp = v8276;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8291;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8304;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8317;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7674;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8341;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8513;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8682;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8731;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8762;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8797;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8855;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9012;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9372;

    // 0x14014ff7b: mov rax, rcx
    rax = v9366;

    // 0x14014ff88: mov r10, rsi
    r10 = v9500;

    // 0x14014ff8b: imul r10, r8
    r10 = t350;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9508;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t351;

    // 0x14014ff96: mov rcx, r10
    rcx = v9508;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t352;

    // 0x14014ff9d: shr rbx, cl
    rbx = t353;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9422;

    // 0x14014ffa3: xor rbx, r10
    rbx = t354;

    // 0x14014ffa6: imul rbx, r8
    rbx = t355;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t356;

    // 0x14014ffad: shl rax, 0x30
    rax = t357;

    // 0x14014ffb1: or rax, r9
    rax = v9557;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t358;

    // 0x14014ffc9: neg rcx
    rcx = t359;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t360;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t361;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t362;

    // 0x14014fff8: imul rdx, rbx
    rdx = t363;

    // 0x140150003: sub r9, rdx
    r9 = t364;

    // 0x140150006: mov rdx, rax
    rdx = v9564;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14044d086: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142624c7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142624c8d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141151bc2: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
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
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141151be6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141151bf2: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x141151c1a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x360ac40730fcd5f;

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
    *(bytes<0>*)<sym> = 0x360ac40730fcd60;

    // 0x141151c62: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v2934;

    // 0x141151c7b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t470;
    *(uint8_t*)0x7fff001fedd6 = t471;
    *(uint8_t*)0x7fff001fedd5 = t472;
    *(uint8_t*)0x7fff001fedd4 = t473;
    *(uint8_t*)0x7fff001fedd3 = t474;
    *(uint8_t*)0x7fff001fedd2 = t475;
    *(uint8_t*)0x7fff001fedd1 = t476;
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
    *(uint8_t*)0x7fff001fed6f = t477;
    *(uint8_t*)0x7fff001fed6e = t478;
    *(uint8_t*)0x7fff001fed6d = t479;
    *(uint8_t*)0x7fff001fed6c = t480;
    *(uint8_t*)0x7fff001fed6b = t481;
    *(uint8_t*)0x7fff001fed6a = t482;
    *(uint8_t*)0x7fff001fed69 = t483;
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
    *(uint8_t*)0x7fff001fec97 = t484;
    *(uint8_t*)0x7fff001fec96 = t485;
    *(uint8_t*)0x7fff001fec95 = t486;
    *(uint8_t*)0x7fff001fec94 = t487;
    *(uint8_t*)0x7fff001fec93 = t488;
    *(uint8_t*)0x7fff001fec92 = t489;
    *(uint8_t*)0x7fff001fec91 = t490;
    *(uint64_t*)0x7fff001fec90 = v3021;

    // 0x141151cc3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t491;
    *(uint8_t*)0x7fff001fed96 = t492;
    *(uint8_t*)0x7fff001fed95 = t493;
    *(uint8_t*)0x7fff001fed94 = t494;
    *(uint8_t*)0x7fff001fed93 = t495;
    *(uint8_t*)0x7fff001fed92 = t496;
    *(uint8_t*)0x7fff001fed91 = t497;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x141151cd2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t498;
    *(uint8_t*)0x7fff001fed3e = t499;
    *(uint8_t*)0x7fff001fed3d = t500;
    *(uint8_t*)0x7fff001fed3c = t501;
    *(uint8_t*)0x7fff001fed3b = t502;
    *(uint8_t*)0x7fff001fed3a = t503;
    *(uint8_t*)0x7fff001fed39 = t504;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x141151ce1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t505;
    *(uint8_t*)0x7fff001fec8e = t506;
    *(uint8_t*)0x7fff001fec8d = t507;
    *(uint8_t*)0x7fff001fec8c = t508;
    *(uint8_t*)0x7fff001fec8b = t509;
    *(uint8_t*)0x7fff001fec8a = t510;
    *(uint8_t*)0x7fff001fec89 = t511;
    *(uint64_t*)0x7fff001fec88 = v3060;

    // 0x141151cf0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t512;
    *(uint8_t*)0x7fff001fed56 = t513;
    *(uint8_t*)0x7fff001fed55 = t514;
    *(uint8_t*)0x7fff001fed54 = t515;
    *(uint8_t*)0x7fff001fed53 = t516;
    *(uint8_t*)0x7fff001fed52 = t517;
    *(uint8_t*)0x7fff001fed51 = t518;
    *(uint64_t*)0x7fff001fed50 = v3073;

    // 0x141151cff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t519;
    *(uint8_t*)0x7fff001fed4e = t520;
    *(uint8_t*)0x7fff001fed4d = t521;
    *(uint8_t*)0x7fff001fed4c = t522;
    *(uint8_t*)0x7fff001fed4b = t523;
    *(uint8_t*)0x7fff001fed4a = t524;
    *(uint8_t*)0x7fff001fed49 = t525;
    *(uint64_t*)0x7fff001fed48 = v3086;

    // 0x141151d22: mov eax, r11d
    *(bytes<0>*)<sym> = t526;

    // 0x141151d25: and eax, 0x7ffffffc
    *(bytes<0>*)<sym> = t527;

    // 0x141151d2c: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t528;
    *(uint8_t*)0x7fff001fee12 = t529;
    *(uint8_t*)0x7fff001fee11 = t530;
    *(uint32_t*)0x7fff001fee10 = v3112;

    // 0x141151d2f: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t526;

    // 0x141151d39: and eax, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x141151d4a: mov edx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141151d4d: and edx, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x141151d52: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t534;
    *(uint8_t*)0x7fff001fee1a = t535;
    *(uint8_t*)0x7fff001fee19 = t536;
    *(uint32_t*)0x7fff001fee18 = v3163;

    // 0x141151d57: cmp ebx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141151d5c: add r10d, edx
    *(bytes<0>*)<sym> = t538;

    // 0x141151d5f: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t539;

    // 0x141151d6d: and r14d, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x141151d7b: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t541;
    *(uint8_t*)0x7fff001fedde = t542;
    *(uint8_t*)0x7fff001feddd = t543;
    *(uint8_t*)0x7fff001feddc = t544;
    *(uint8_t*)0x7fff001feddb = t545;
    *(uint8_t*)0x7fff001fedda = t546;
    *(uint8_t*)0x7fff001fedd9 = t547;
    *(uint64_t*)0x7fff001fedd8 = v3242;

    // 0x141151d81: cmp esi, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x141151d87: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t549;

    // 0x141151d99: movzx ecx, dl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x141151dc0: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x141151dcb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3365;

    // 0x141151dd9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe961cdc70d03a145;

    // 0x141151dec: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe961cdc70d03a146;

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
    *(uint8_t*)0x7fff001fed67 = t552;
    *(uint8_t*)0x7fff001fed66 = t553;
    *(uint8_t*)0x7fff001fed65 = t554;
    *(uint8_t*)0x7fff001fed64 = t555;
    *(uint8_t*)0x7fff001fed63 = t556;
    *(uint8_t*)0x7fff001fed62 = t557;
    *(uint8_t*)0x7fff001fed61 = t558;
    *(uint64_t*)0x7fff001fed60 = v3546;

    // 0x141151e7c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3434;

    // 0x141151ef8: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2904;

    // 0x141151f17: add r11d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x141151f1a: and r11d, r15d
    *(bytes<0>*)<sym> = t559;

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
    *(bytes<0>*)<sym> = t560;

    // 0x141151f36: add eax, r14d
    *(bytes<0>*)<sym> = t561;

    // 0x141151f39: add r8d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x141151f3c: and r15d, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x141151f4d: cmp dword ptr [rbp - 0x18], r15d
    *(bytes<0>*)<sym> = t564;

    // 0x141151f54: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t565;

    // 0x141151f72: movzx eax, r14b
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x141151f99: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t568;
    *(uint8_t*)0x7fff001fed9e = t569;
    *(uint8_t*)0x7fff001fed9d = t570;
    *(uint8_t*)0x7fff001fed9c = t571;
    *(uint8_t*)0x7fff001fed9b = t572;
    *(uint8_t*)0x7fff001fed9a = t573;
    *(uint8_t*)0x7fff001fed99 = t574;
    *(uint64_t*)0x7fff001fed98 = v3952;

    // 0x141151fa0: imul ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x141151fab: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t576;

    // 0x141151faf: add r9d, 0x8bbd3762
    *(bytes<0>*)<sym> = t577;

    // 0x141151fb6: add eax, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x141151fc0: add esi, 0x8bbd3762
    *(bytes<0>*)<sym> = t579;

    // 0x141151fde: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t580;
    *(uint8_t*)0x7fff001fecee = t581;
    *(uint8_t*)0x7fff001feced = t582;
    *(uint8_t*)0x7fff001fecec = t583;
    *(uint8_t*)0x7fff001feceb = t584;
    *(uint8_t*)0x7fff001fecea = t585;
    *(uint8_t*)0x7fff001fece9 = t586;
    *(uint64_t*)0x7fff001fece8 = v3985;

    // 0x141151fe5: and r14d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141151fe8: and r8d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x141151feb: and esi, eax
    *(bytes<0>*)<sym> = t588;

    // 0x141152007: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v4094;

    // 0x141152011: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x57;
    *(uint8_t*)0x7fff001fecc6 = 0x1f;
    *(uint8_t*)0x7fff001fecc5 = 0xc0;
    *(uint8_t*)0x7fff001fecc4 = 0x89;
    *(uint8_t*)0x7fff001fecc3 = 0x95;
    *(uint8_t*)0x7fff001fecc2 = 0x5b;
    *(uint8_t*)0x7fff001fecc1 = 0x61;
    *(uint64_t*)0x7fff001fecc0 = v4113;

    // 0x141152034: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v4150;

    // 0x14115203e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v3926;

    // 0x14115204d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t596;
    *(uint8_t*)0x7fff001fedee = t597;
    *(uint8_t*)0x7fff001feded = t598;
    *(uint8_t*)0x7fff001fedec = t599;
    *(uint8_t*)0x7fff001fedeb = t600;
    *(uint8_t*)0x7fff001fedea = t601;
    *(uint8_t*)0x7fff001fede9 = t602;
    *(uint64_t*)0x7fff001fede8 = v4198;

    // 0x141152065: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4233;

    // 0x141152072: shr eax, 0x12
    *(bytes<0>*)<sym> = t603;

    // 0x141152078: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115207f: cmp r8d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x141152085: sub eax, edi
    *(bytes<0>*)<sym> = t605;

    // 0x141152087: shl eax, 0x12
    *(bytes<0>*)<sym> = t606;

    // 0x14115208a: or eax, esi
    *(bytes<0>*)<sym> = t607;

    // 0x141152095: sub edx, eax
    *(bytes<0>*)<sym> = t608;

    // 0x141152097: add edx, 0x7309df0b
    *(bytes<0>*)<sym> = t609;

    // 0x1411520a3: add edx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1411520a5: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = t611;
    *(uint8_t*)0x7fff001fedba = t612;
    *(uint8_t*)0x7fff001fedb9 = t613;
    *(uint32_t*)0x7fff001fedb8 = v4362;

    // 0x141152134: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x1411521aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4661;

    // 0x141152221: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4794;

    // 0x14115222b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x33;
    *(uint8_t*)0x7fff001fecd9 = 0x78;
    *(uint64_t*)0x7fff001fecd8 = v4813;

    // 0x141152239: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v4836;

    // 0x14115225d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x1e;
    *(uint8_t*)0x7fff001fed7e = 0x13;
    *(uint8_t*)0x7fff001fed7d = 0x7c;
    *(uint8_t*)0x7fff001fed7c = 0xe0;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0xa;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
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
    *(uint8_t*)0x7fff001fed27 = t614;
    *(uint8_t*)0x7fff001fed26 = t615;
    *(uint8_t*)0x7fff001fed25 = t616;
    *(uint8_t*)0x7fff001fed24 = t617;
    *(uint8_t*)0x7fff001fed23 = t618;
    *(uint8_t*)0x7fff001fed22 = t619;
    *(uint8_t*)0x7fff001fed21 = t620;
    *(uint64_t*)0x7fff001fed20 = v4980;

    // 0x141152380: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t621;
    *(uint8_t*)0x7fff001fecfe = t622;
    *(uint8_t*)0x7fff001fecfd = t623;
    *(uint8_t*)0x7fff001fecfc = t624;
    *(uint8_t*)0x7fff001fecfb = t625;
    *(uint8_t*)0x7fff001fecfa = t626;
    *(uint8_t*)0x7fff001fecf9 = t627;
    *(uint64_t*)0x7fff001fecf8 = v5193;

    // 0x14115239e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t628;
    *(uint8_t*)0x7fff001fecf6 = t629;
    *(uint8_t*)0x7fff001fecf5 = t630;
    *(uint8_t*)0x7fff001fecf4 = t631;
    *(uint8_t*)0x7fff001fecf3 = t632;
    *(uint8_t*)0x7fff001fecf2 = t633;
    *(uint8_t*)0x7fff001fecf1 = t634;
    *(uint64_t*)0x7fff001fecf0 = v5233;

    // 0x1411523a5: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3738;

    // 0x1411523b1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x1411523bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x1411523c5: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5296;

    // 0x1411523cf: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t635;
    *(uint8_t*)0x7fff001feca6 = t636;
    *(uint8_t*)0x7fff001feca5 = t637;
    *(uint8_t*)0x7fff001feca4 = t638;
    *(uint8_t*)0x7fff001feca3 = t639;
    *(uint8_t*)0x7fff001feca2 = t640;
    *(uint8_t*)0x7fff001feca1 = t641;
    *(uint64_t*)0x7fff001feca0 = v5311;

    // 0x14115242a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t642;
    *(uint8_t*)0x7fff001fed06 = t643;
    *(uint8_t*)0x7fff001fed05 = t644;
    *(uint8_t*)0x7fff001fed04 = t645;
    *(uint8_t*)0x7fff001fed03 = t646;
    *(uint8_t*)0x7fff001fed02 = t647;
    *(uint8_t*)0x7fff001fed01 = t648;
    *(uint64_t*)0x7fff001fed00 = v5417;

    // 0x141152439: and edx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x14115243b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t650;
    *(uint8_t*)0x7fff001fedce = t651;
    *(uint8_t*)0x7fff001fedcd = t652;
    *(uint8_t*)0x7fff001fedcc = t653;
    *(uint8_t*)0x7fff001fedcb = t654;
    *(uint8_t*)0x7fff001fedca = t655;
    *(uint8_t*)0x7fff001fedc9 = t656;
    *(uint64_t*)0x7fff001fedc8 = v5440;

    // 0x1411524e4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t657;
    *(uint8_t*)0x7fff001fed16 = t658;
    *(uint8_t*)0x7fff001fed15 = t659;
    *(uint8_t*)0x7fff001fed14 = t660;
    *(uint8_t*)0x7fff001fed13 = t661;
    *(uint8_t*)0x7fff001fed12 = t662;
    *(uint8_t*)0x7fff001fed11 = t663;
    *(uint64_t*)0x7fff001fed10 = v5617;

    // 0x141152502: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t664;
    *(uint8_t*)0x7fff001fed0e = t665;
    *(uint8_t*)0x7fff001fed0d = t666;
    *(uint8_t*)0x7fff001fed0c = t667;
    *(uint8_t*)0x7fff001fed0b = t668;
    *(uint8_t*)0x7fff001fed0a = t669;
    *(uint8_t*)0x7fff001fed09 = t670;
    *(uint64_t*)0x7fff001fed08 = v5657;

    // 0x141152522: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t671;
    *(uint8_t*)0x7fff001fecce = t672;
    *(uint8_t*)0x7fff001feccd = t673;
    *(uint8_t*)0x7fff001feccc = t674;
    *(uint8_t*)0x7fff001feccb = t675;
    *(uint8_t*)0x7fff001fecca = t676;
    *(uint8_t*)0x7fff001fecc9 = t677;
    *(uint64_t*)0x7fff001fecc8 = v5468;

    // 0x141152558: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t678;
    *(uint8_t*)0x7fff001fed1e = t679;
    *(uint8_t*)0x7fff001fed1d = t680;
    *(uint8_t*)0x7fff001fed1c = t681;
    *(uint8_t*)0x7fff001fed1b = t682;
    *(uint8_t*)0x7fff001fed1a = t683;
    *(uint8_t*)0x7fff001fed19 = t684;
    *(uint64_t*)0x7fff001fed18 = v5766;

    // 0x141152568: and edi, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x14115256a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t686;
    *(uint8_t*)0x7fff001fedde = t687;
    *(uint8_t*)0x7fff001feddd = t688;
    *(uint8_t*)0x7fff001feddc = t689;
    *(uint8_t*)0x7fff001feddb = t690;
    *(uint8_t*)0x7fff001fedda = t691;
    *(uint8_t*)0x7fff001fedd9 = t692;
    *(uint64_t*)0x7fff001fedd8 = v5789;

    // 0x141152625: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6014;

    // 0x141152666: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001ff0c3 = t611;
    *(uint8_t*)0x7fff001ff0c2 = t612;
    *(uint8_t*)0x7fff001ff0c1 = t613;
    *(uint8_t*)0x7fff001ff0c0 = t693;
    *(uint32_t*)0x7fff001ff0c0 = v4362;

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
    *(uint8_t*)0x7fff001feda7 = t694;
    *(uint8_t*)0x7fff001feda6 = t695;
    *(uint8_t*)0x7fff001feda5 = t696;
    *(uint8_t*)0x7fff001feda4 = t697;
    *(uint8_t*)0x7fff001feda3 = t698;
    *(uint8_t*)0x7fff001feda2 = t699;
    *(uint8_t*)0x7fff001feda1 = t700;
    *(uint64_t*)0x7fff001feda0 = v6689;

    // 0x1411528b9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t701;
    *(uint8_t*)0x7fff001fedfe = t702;
    *(uint8_t*)0x7fff001fedfd = t703;
    *(uint8_t*)0x7fff001fedfc = t704;
    *(uint8_t*)0x7fff001fedfb = t705;
    *(uint8_t*)0x7fff001fedfa = t706;
    *(uint8_t*)0x7fff001fedf9 = t707;
    *(uint64_t*)0x7fff001fedf8 = v6807;

    // 0x141152a26: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t708;
    *(uint8_t*)0x7fff001fed9e = t709;
    *(uint8_t*)0x7fff001fed9d = t710;
    *(uint8_t*)0x7fff001fed9c = t711;
    *(uint8_t*)0x7fff001fed9b = t712;
    *(uint8_t*)0x7fff001fed9a = t713;
    *(uint8_t*)0x7fff001fed99 = t714;
    *(uint64_t*)0x7fff001fed98 = v7276;

    // 0x141152a4c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6757;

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
    *(uint64_t*)0x7fff001fee00 = v7370;

    // 0x141152a89: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7340;

    // 0x141152a94: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t715;
    *(uint8_t*)0x7fff001fed8e = t716;
    *(uint8_t*)0x7fff001fed8d = t717;
    *(uint8_t*)0x7fff001fed8c = t718;
    *(uint8_t*)0x7fff001fed8b = t719;
    *(uint8_t*)0x7fff001fed8a = t720;
    *(uint8_t*)0x7fff001fed89 = t721;
    *(uint64_t*)0x7fff001fed88 = v7435;

    // 0x141152af7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6783;

    // 0x141152b02: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x60;
    *(uint8_t*)0x7fff001fed86 = 0x7c;
    *(uint8_t*)0x7fff001fed85 = 0x61;
    *(uint8_t*)0x7fff001fed84 = 0x23;
    *(uint8_t*)0x7fff001fed83 = 0x32;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0xa0;
    *(uint64_t*)0x7fff001fed80 = v7561;

    // 0x141152b61: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7689;

    // 0x141152b99: and edx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x141152ba2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t723;
    *(uint8_t*)0x7fff001fedc6 = t724;
    *(uint8_t*)0x7fff001fedc5 = t725;
    *(uint8_t*)0x7fff001fedc4 = t726;
    *(uint8_t*)0x7fff001fedc3 = t727;
    *(uint8_t*)0x7fff001fedc2 = t728;
    *(uint8_t*)0x7fff001fedc1 = t729;
    *(uint64_t*)0x7fff001fedc0 = v7772;

    // 0x141152bc6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t730;
    *(uint8_t*)0x7fff001fedd6 = t731;
    *(uint8_t*)0x7fff001fedd5 = t732;
    *(uint8_t*)0x7fff001fedd4 = t733;
    *(uint8_t*)0x7fff001fedd3 = t734;
    *(uint8_t*)0x7fff001fedd2 = t735;
    *(uint8_t*)0x7fff001fedd1 = t736;
    *(uint64_t*)0x7fff001fedd0 = v7806;

    // 0x141152bf1: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141152bfd: cmp rsi, r8
    *(bytes<0>*)<sym> = v7847;

    // 0x141152c11: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7906;

    // 0x141152c2b: or eax, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141152c2d: add r9d, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141152c40: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t738;
    *(uint8_t*)0x7fff001fed6e = t739;
    *(uint8_t*)0x7fff001fed6d = t740;
    *(uint8_t*)0x7fff001fed6c = t741;
    *(uint8_t*)0x7fff001fed6b = t742;
    *(uint8_t*)0x7fff001fed6a = t743;
    *(uint8_t*)0x7fff001fed69 = t744;
    *(uint64_t*)0x7fff001fed68 = v7976;

    // 0x141152c4b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7995;

    // 0x141152c5c: and ebx, esi
    *(bytes<0>*)<sym> = t745;

    // 0x141152c7b: lea r8d, [r10 + rdx]
    *(bytes<0>*)<sym> = t746;

    // 0x141152c7f: or r10d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x141152c84: cmp eax, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x141152c8b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x141152c91: add r8d, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x141152c97: and ebx, esi
    *(bytes<0>*)<sym> = t749;

    // 0x141152c99: sub r8d, r10d
    *(bytes<0>*)<sym> = t750;

    // 0x141152c9c: sub r8d, eax
    *(bytes<0>*)<sym> = t751;

    // 0x141152c9f: and esi, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x141152cad: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8171;

    // 0x141152cbe: cmp r14d, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x141152cc1: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t754;
    *(uint8_t*)0x7fff001fee2f = t754;

    // 0x141152cda: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8221;

    // 0x141152cde: add edx, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x141152ce0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t756;

    // 0x141152cee: cmp esi, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x141152cfb: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t758;
    *(uint8_t*)0x7fff001fee46 = t759;
    *(uint8_t*)0x7fff001fee45 = t760;
    *(uint8_t*)0x7fff001fee44 = t761;
    *(uint8_t*)0x7fff001fee43 = t762;
    *(uint8_t*)0x7fff001fee42 = t763;
    *(uint8_t*)0x7fff001fee41 = t764;
    *(uint64_t*)0x7fff001fee40 = v8278;

    // 0x141152d06: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t765;
    *(uint8_t*)0x7fff001fee4e = t766;
    *(uint8_t*)0x7fff001fee4d = t767;
    *(uint8_t*)0x7fff001fee4c = t768;
    *(uint8_t*)0x7fff001fee4b = t769;
    *(uint8_t*)0x7fff001fee4a = t770;
    *(uint8_t*)0x7fff001fee49 = t771;
    *(uint64_t*)0x7fff001fee48 = v8291;

    // 0x141152d12: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t772;
    *(uint8_t*)0x7fff001fee76 = t773;
    *(uint8_t*)0x7fff001fee75 = t774;
    *(uint8_t*)0x7fff001fee74 = t775;
    *(uint8_t*)0x7fff001fee73 = t776;
    *(uint8_t*)0x7fff001fee72 = t777;
    *(uint8_t*)0x7fff001fee71 = t778;
    *(uint64_t*)0x7fff001fee70 = v8304;

    // 0x141152d1e: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x60;
    *(uint8_t*)0x7fff001fee8e = 0x7c;
    *(uint8_t*)0x7fff001fee8d = 0x61;
    *(uint8_t*)0x7fff001fee8c = 0x23;
    *(uint8_t*)0x7fff001fee8b = 0x32;
    *(uint8_t*)0x7fff001fee8a = 0x8a;
    *(uint8_t*)0x7fff001fee89 = 0xa0;
    *(uint64_t*)0x7fff001fee88 = v8317;

    // 0x141152d23: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v7674;

    // 0x141152d2c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t779;
    *(uint8_t*)0x7fff001feece = t780;
    *(uint8_t*)0x7fff001feecd = t781;
    *(uint8_t*)0x7fff001feecc = t782;
    *(uint8_t*)0x7fff001feecb = t783;
    *(uint8_t*)0x7fff001feeca = t784;
    *(uint8_t*)0x7fff001feec9 = t785;
    *(uint64_t*)0x7fff001feec8 = v8341;

    // 0x141152d37: add r10d, eax
    *(bytes<0>*)<sym> = t786;

    // 0x141152d3a: neg r10d
    *(bytes<0>*)<sym> = t787;

    // 0x141152d3d: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t788;

    // 0x141152d68: movzx ecx, sil
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x141152da1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8513;

    // 0x141152e75: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8682;

    // 0x141152ea0: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8731;

    // 0x141152ec9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t791;
    *(uint8_t*)0x7fff001fef66 = t792;
    *(uint8_t*)0x7fff001fef65 = t793;
    *(uint8_t*)0x7fff001fef64 = t794;
    *(uint8_t*)0x7fff001fef63 = t795;
    *(uint8_t*)0x7fff001fef62 = t796;
    *(uint8_t*)0x7fff001fef61 = t797;
    *(uint64_t*)0x7fff001fef60 = v8762;

    // 0x141152ef4: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t798;
    *(uint8_t*)0x7fff001fef96 = t799;
    *(uint8_t*)0x7fff001fef95 = t800;
    *(uint8_t*)0x7fff001fef94 = t801;
    *(uint8_t*)0x7fff001fef93 = t802;
    *(uint8_t*)0x7fff001fef92 = t803;
    *(uint8_t*)0x7fff001fef91 = t804;
    *(uint64_t*)0x7fff001fef90 = v8797;

    // 0x141152f34: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = 0x2c;
    *(uint8_t*)0x7fff001fef9e = 0x52;
    *(uint8_t*)0x7fff001fef9d = 0x43;
    *(uint8_t*)0x7fff001fef9c = 0xc9;
    *(uint8_t*)0x7fff001fef9b = 0xac;
    *(uint8_t*)0x7fff001fef9a = 0xf7;
    *(uint8_t*)0x7fff001fef99 = 0x36;
    *(uint64_t*)0x7fff001fef98 = v8855;

    // 0x141152f9c: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t805;
    *(uint8_t*)0x7fff001fefb6 = t806;
    *(uint8_t*)0x7fff001fefb5 = t807;
    *(uint8_t*)0x7fff001fefb4 = t808;
    *(uint8_t*)0x7fff001fefb3 = t809;
    *(uint8_t*)0x7fff001fefb2 = t810;
    *(uint8_t*)0x7fff001fefb1 = t811;
    *(uint64_t*)0x7fff001fefb0 = v9012;

    // 0x14115300c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t812;
    *(uint8_t*)0x7fff001fefde = t813;
    *(uint8_t*)0x7fff001fefdd = t814;
    *(uint8_t*)0x7fff001fefdc = t815;
    *(uint8_t*)0x7fff001fefdb = t816;
    *(uint8_t*)0x7fff001fefda = t817;
    *(uint8_t*)0x7fff001fefd9 = t818;
    *(uint64_t*)0x7fff001fefd8 = v9123;

    // 0x1404761ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x140476204;

    // 0x14047620c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x140476210;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v9378;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t819;
    *(uint8_t*)0x7fff001fefee = t820;
    *(uint8_t*)0x7fff001fefed = t821;
    *(uint8_t*)0x7fff001fefec = t822;
    *(uint8_t*)0x7fff001fefeb = t823;
    *(uint8_t*)0x7fff001fefea = t824;
    *(uint8_t*)0x7fff001fefe9 = t825;
    *(uint64_t*)0x7fff001fefe8 = v9386;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x2c;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0x43;
    *(uint8_t*)0x7fff001fefe4 = 0xc9;
    *(uint8_t*)0x7fff001fefe3 = 0xac;
    *(uint8_t*)0x7fff001fefe2 = 0xf7;
    *(uint8_t*)0x7fff001fefe1 = 0x36;
    *(uint64_t*)0x7fff001fefe0 = v9418;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t826;
    *(uint8_t*)0x7fff001fefde = t827;
    *(uint8_t*)0x7fff001fefdd = t828;
    *(uint8_t*)0x7fff001fefdc = t829;
    *(uint8_t*)0x7fff001fefdb = t830;
    *(uint8_t*)0x7fff001fefda = t831;
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint64_t*)0x7fff001fefd8 = v9416;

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
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;
```
