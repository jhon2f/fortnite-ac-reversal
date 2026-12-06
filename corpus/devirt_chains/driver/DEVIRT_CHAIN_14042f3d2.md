# Devirtualized pseudocode — chain driver_14042f3d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042f3d2` |
| seed | `0x464f9d46bd8b3bae` |
| insns_emulated | `4000` |
| expected_insns | `1555` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25866` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1482 |
| raw mem_writes | 6289 |
| stmts after lifting | 3159 |
| constant-only writes before fold | 1449 |
| constant-only writes after fold  | 1449 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 923 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25868
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2975)
    t2 = zext<?>(v2978)
    t3 = zext<?>(v2986)
    t4 = zext<?>(v2995)
    t5 = zext<?>(v2998)
    t6 = zext<?>(v3007)
    t7 = zext<?>(v3020)
    t8 = zext<?>(v3028)
    t9 = zext<?>(v3037)
   t10 = zext<?>(v3040)
   t11 = zext<?>(v3051)
   t12 = zext<?>(v3062)
   t13 = zext<?>(v3076)
   t14 = zext<?>(v3086)
   t15 = zext<?>(v3094)
   t16 = zext<?>(v3102)
   t17 = concat(0x0, (((~(v3121) & ~(v3125)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3159)
   t20 = zext<?>(v3162)
   t21 = (v3171 << 0x1e)
   t22 = (v3103 | v3173)
   t23 = (v3187 >> 0x1e)
   t24 = zext<?>(v3207)
   t25 = zext<?>(v3215)
   t26 = zext<?>(v3224)
   t27 = zext<?>(v3249)
   t28 = (v2792 >> 0x1d)
   t29 = zext<?>(v3276)
   t30 = zext<?>(v3279)
   t31 = zext<?>(v3289)
   t32 = concat(0x0, (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3315)
   t34 = zext<?>(v3331)
   t35 = zext<?>(v3340)
   t36 = zext<?>(v3349)
   t37 = concat(extract<63:8>(v3163), (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3368)
   t39 = zext<?>(v3377)
   t40 = zext<?>(v3386)
   t41 = concat(extract<63:8>(v3387), ((v3401 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
   t45 = concat(0x0, -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421))))
   t46 = zext<?>(v3444)
   t47 = (v3445 << 0x3c)
   t48 = (v3180 & v3454)
   t49 = (v3456 | v3447)
   t50 = zext<?>(v3843)
   t51 = (v3857 * v3844)
   t52 = (v3859 + v2057)
   t53 = (v5592 * v5588)
   t54 = (v5598 * v5588)
   t55 = (v5594 + v5586)
   t56 = (v5612 - v5586)
   t57 = (v5614 + v3463)
   t58 = (v5604 + v5632)
   t59 = (v5600 - v5632)
   t60 = (v5668 + v5636)
   t61 = (v5701 * v5697)
   t62 = (v5703 + v5695)
   t63 = (v5715 - v5695)
   t64 = (v5725 * v5697)
   t65 = (v5717 + v5727)
   t66 = (v5707 + v5739)
   t67 = (v5727 - v5739)
   t68 = (v5759 + v5743)
   t69 = zext<?>(v5805)
   t70 = concat(0x0, ((v5824 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5834)
   t72 = zext<?>(v5845)
   t73 = zext<?>(v5852)
   t74 = zext<?>(v5860)
   t75 = zext<?>(v5869)
   t76 = zext<?>(v5872)
   t77 = zext<?>(v5881)
   t78 = (v5873 << 0x1e)
   t79 = (v5896 | v5889)
   t80 = (v5907 >> 0x3c)
   t81 = (v5905 >> 0x3b)
   t82 = concat(extract<63:8>(v5916), (extract<7:0>(v5916) & 0xa))
   t83 = concat(0x186539, ((v5932 == 1) ? 0x1 : 0x0))
   t84 = concat(0x43235, ((v5945 == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, (((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, ((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)))
   t87 = concat(0x43235, (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6010)
   t89 = zext<?>(v6018)
   t90 = concat(extract<63:8>(v5685), ((v6032 == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v5870), ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)))
   t92 = concat(extract<63:8>(v5870), (((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)))
   t93 = concat(extract<63:8>(v5870), ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa)))
   t94 = concat(0x0, (((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)))
   t95 = concat(0x0, ((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))))
   t96 = (v5898 & v6073)
   t97 = concat(0x0, (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5))
   t98 = zext<?>(v6091)
   t99 = (v6092 << 0x3c)
  t100 = (v6075 | v6094)
  t101 = concat(extract<63:8>(v6094), 0x8b)
  t102 = concat(extract<63:8>(v6094), 0x74)
  t103 = (v6101 >> 0x14)
  t104 = (v6168 - v6121)
  t105 = (v6178 + v6121)
  t106 = (v6203 * v3844)
  t107 = (v6241 - v6121)
  t108 = (v6251 + v6121)
  t109 = (v6304 * v6300)
  t110 = (v6306 + v6298)
  t111 = (v6318 - v6298)
  t112 = (v6328 * v6300)
  t113 = (v6320 + v6330)
  t114 = (v6310 + v6344)
  t115 = (v6330 - v6344)
  t116 = (v6364 + v6348)
  t117 = (v7426 ^ v7424)
  t118 = (v7428 * v7424)
  t119 = (v7439 >> 0x3c)
  t120 = (v7448 >> 0x20)
  t121 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
  t122 = (v7466 ^ v7464)
  t123 = (v7468 * v7464)
  t124 = (v7479 >> 0x3c)
  t125 = (v7488 >> 0x20)
  t126 = (v7490 >> (zext<64>(extract<7:0>(v7481)) & 0x3f))
  t127 = (v7457 ^ v7435)
  t128 = (v7504 * v7424)
  t129 = (v7497 ^ v7475)
  t130 = (v7515 * v7464)
  t131 = (v7511 ^ v7522)
  t132 = (v7533 + v7526)
  t133 = (v7545 ^ v7543)
  t134 = (v7547 * v7543)
  t135 = (v7558 >> 0x3c)
  t136 = (v7567 >> 0x20)
  t137 = (v7569 >> (zext<64>(extract<7:0>(v7560)) & 0x3f))
  t138 = (v7576 ^ v7554)
  t139 = (v7583 * v7543)
  t140 = (v7590 ^ v7522)
  t141 = (v7601 ^ v7594)
  t142 = (v7612 ^ v7610)
  t143 = (v7625 * v7610)
  t144 = (v7636 >> 0x3c)
  t145 = (v7645 >> 0x20)
  t146 = (v7647 >> (zext<64>(extract<7:0>(v7638)) & 0x3f))
  t147 = (v7654 ^ v7632)
  t148 = (v7661 * v7610)
  t149 = (v7668 ^ v7522)
  t150 = (v7679 ^ v7672)
  t151 = (v7681 | v7603)
  t152 = concat(0x0, ((v7700 == 1) ? 0x1 : 0x0))
  t153 = (v7706 ^ v7704)
  t154 = (v7708 * v7704)
  t155 = (v7719 >> 0x3c)
  t156 = (v7728 >> 0x20)
  t157 = (v7730 >> (zext<64>(extract<7:0>(v7721)) & 0x3f))
  t158 = (v7737 ^ v7715)
  t159 = (v7744 * v7704)
  t160 = (v7751 ^ v7522)
  t161 = concat(0x0, ((v7770 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7776)
  t163 = (v7797 ^ v7795)
  t164 = (v7799 * v7795)
  t165 = (v7810 >> 0x3c)
  t166 = (v7819 >> 0x20)
  t167 = (v7821 >> (zext<64>(extract<7:0>(v7812)) & 0x3f))
  t168 = (v7837 ^ v7835)
  t169 = (v7839 * v7835)
  t170 = (v7850 >> 0x3c)
  t171 = (v7859 >> 0x20)
  t172 = (v7861 >> (zext<64>(extract<7:0>(v7852)) & 0x3f))
  t173 = (v7828 ^ v7806)
  t174 = (v7875 * v7795)
  t175 = (v7868 ^ v7846)
  t176 = (v7886 * v7835)
  t177 = (v7893 ^ v7882)
  t178 = (v7904 ^ v7897)
  t179 = (v7915 ^ v7913)
  t180 = (v7917 * v7913)
  t181 = (v7928 >> 0x3c)
  t182 = (v7937 >> 0x20)
  t183 = (v7939 >> (zext<64>(extract<7:0>(v7930)) & 0x3f))
  t184 = (v7946 ^ v7924)
  t185 = (v7953 * v7913)
  t186 = (v7960 ^ v7882)
  t187 = (v7971 ^ v7964)
  t188 = (v7535 * v7777)
  t189 = (v8004 - v7980)
  t190 = (v7973 | v7906)
  t191 = concat(extract<63:8>(v7906), ((v8023 == 1) ? 0x1 : 0x0))
  t192 = (v8029 ^ v8027)
  t193 = (v8044 * v8027)
  t194 = (v8055 >> 0x3c)
  t195 = (v8064 >> 0x20)
  t196 = (v8066 >> (zext<64>(extract<7:0>(v8057)) & 0x3f))
  t197 = (v8073 ^ v8051)
  t198 = (v8080 * v8027)
  t199 = concat(0x0, (0x1 & ((v8023 == 1) ? 0x1 : 0x0)))
  t200 = (v8087 ^ v7882)
  t201 = concat(0x0, ((v8120 == 1) ? 0x1 : 0x0))
  t202 = (v8128 ^ v8126)
  t203 = (v8130 * v8126)
  t204 = (v8141 >> 0x3c)
  t205 = (v8150 >> 0x20)
  t206 = (v8152 >> (zext<64>(extract<7:0>(v8143)) & 0x3f))
  t207 = zext<?>(v8167)
  t208 = zext<?>(v8170)
  t209 = (v8159 ^ v8137)
  t210 = (v8189 * v8126)
  t211 = (v8196 ^ v7882)
  t212 = (v8014 + v7980)
  t213 = (v8226 - v8218)
  t214 = (v8236 + v8228)
  t215 = (v8238 * v8171)
  t216 = (v8246 + v8218)
  t217 = (v8262 ^ v8258)
  t218 = (v8264 * v8258)
  t219 = (v8275 >> 0x3c)
  t220 = (v8284 >> 0x20)
  t221 = (v8286 >> (zext<64>(extract<7:0>(v8277)) & 0x3f))
  t222 = (v8302 ^ v8300)
  t223 = (v8306 * v8300)
  t224 = (v8317 >> 0x3c)
  t225 = (v8326 >> 0x20)
  t226 = (v8328 >> (zext<64>(extract<7:0>(v8319)) & 0x3f))
  t227 = (v8293 ^ v8271)
  t228 = (v8342 * v8258)
  t229 = (v8335 ^ v8313)
  t230 = (v8353 * v8300)
  t231 = (v8349 ^ v8360)
  t232 = (v8371 ^ v8364)
  t233 = (v8382 ^ v8380)
  t234 = (v8384 * v8380)
  t235 = (v8395 >> 0x3c)
  t236 = (v8404 >> 0x20)
  t237 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t238 = (v8413 ^ v8391)
  t239 = (v8420 * v8380)
  t240 = (v8427 ^ v8360)
  t241 = (v8438 ^ v8431)
  t242 = (v8449 ^ v8447)
  t243 = (v8453 * v8447)
  t244 = (v8464 >> 0x3c)
  t245 = (v8473 >> 0x20)
  t246 = (v8475 >> (zext<64>(extract<7:0>(v8466)) & 0x3f))
  t247 = (v8440 | v8373)
  t248 = (v8482 ^ v8460)
  t249 = (v8496 * v8447)
  t250 = (v8503 ^ v8360)
  t251 = (v8514 ^ v8507)
  t252 = (v8547 - v8250)
  t253 = (v8516 | v8489)
  t254 = concat(0x0, ((v8579 == 1) ? 0x1 : 0x0))
  t255 = (v8607 ^ v8605)
  t256 = (v8609 * v8605)
  t257 = (v8620 >> 0x3c)
  t258 = (v8629 >> 0x20)
  t259 = (v8631 >> (zext<64>(extract<7:0>(v8622)) & 0x3f))
  t260 = (v8638 ^ v8616)
  t261 = (v8645 * v8605)
  t262 = (v8652 ^ v8360)
  t263 = (v8656 - v8250)
  t264 = (v8679 + v8671)
  t265 = (v8691 ^ v8689)
  t266 = (v8693 * v8689)
  t267 = (v8704 >> 0x3c)
  t268 = (v8713 >> 0x20)
  t269 = (v8715 >> (zext<64>(extract<7:0>(v8706)) & 0x3f))
  t270 = (v8722 ^ v8700)
  t271 = (v8738 ^ v8736)
  t272 = (v8740 * v8736)
  t273 = (v8751 >> 0x3c)
  t274 = (v8760 >> 0x20)
  t275 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
  t276 = (v8729 * v8689)
  t277 = (v8769 ^ v8747)
  t278 = (v8780 * v8736)
  t279 = (v8787 ^ v8776)
  t280 = (v8800 ^ v8798)
  t281 = (v8802 * v8798)
  t282 = (v8813 >> 0x3c)
  t283 = (v8822 >> 0x20)
  t284 = (v8824 >> (zext<64>(extract<7:0>(v8815)) & 0x3f))
  t285 = (v8838 ^ v8791)
  t286 = (v8831 ^ v8809)
  t287 = (v8847 * v8798)
  t288 = (v8854 ^ v8776)
  t289 = (v8865 ^ v8858)
  t290 = (v8867 | v8840)
  t291 = (v8883 ^ v8881)
  t292 = (v8885 * v8881)
  t293 = (v8896 >> 0x3c)
  t294 = (v8905 >> 0x20)
  t295 = (v8907 >> (zext<64>(extract<7:0>(v8898)) & 0x3f))
  t296 = (v8914 ^ v8892)
  t297 = (v8921 * v8881)
  t298 = (v8928 ^ v8776)
  t299 = (v8939 ^ v8932)
  t300 = (v8973 - v8965)
  t301 = (v8941 | v8874)
  t302 = concat(0x0, ((v9012 == 1) ? 0x1 : 0x0))
  t303 = (v9020 ^ v9018)
  t304 = (v9022 * v9018)
  t305 = (v9033 >> 0x3c)
  t306 = (v9042 >> 0x20)
  t307 = zext<?>(v9051)
  t308 = (v9044 >> (zext<64>(extract<7:0>(v9035)) & 0x3f))
  t309 = (v9054 ^ v9029)
  t310 = (v9068 * v9018)
  t311 = (v9075 ^ v8776)
  t312 = (v9079 - v8250)
  t313 = (v9129 + v9121)
  t314 = (v8965 + v6787)
  t315 = (v9155 + v9147)
  t316 = (v9232 | v9239)
  t317 = (v9248 | v9255)
  t318 = (v9264 * v9257)
  t319 = (v9270 + v9266)
  t320 = (v9310 * v9312)
  t321 = (v9373 * v9318)
  t322 = (v9272 * v9387)
  t323 = (v9387 - v9379)
  t324 = (v9318 - v9416)
  t325 = (v9314 - v9379)
  t326 = (v9504 * v9506)
  t327 = (v9512 * v9506)
  t328 = (v9520 * v9518)
  t329 = (v9522 + v9508)
  t330 = (v9534 * v9506)
  t331 = (v9536 + v7075)
  t332 = (v9514 * v9502)
  t333 = (v9552 | v9230)
  t334 = (v9540 + v9548)
  t335 = (v9563 * v9554)
  t336 = (v9506 * v9518)
  t337 = (v9575 + v9548)
  t338 = (v9526 + v9571)
  t339 = (v9579 - v9571)
  t340 = (v9662 * v9664)
  t341 = (v9652 & v9682)
  t342 = (v9700 >> 0x2a)
  t343 = zext<?>(v9718)
  t344 = zext<?>(v9734)
  t345 = zext<?>(v9758)
  t346 = (v9759 << 0x2a)
  t347 = (v9781 - v9774)
  t348 = (v9818 * v9783)
  t349 = (v9825 + v9774)
  t350 = (v9914 * v9910)
  t351 = (v9920 * v9910)
  t352 = (v9916 + v9908)
  t353 = (v9934 * v9908)
  t354 = (v9936 + v9922)
  t355 = (v9940 * v9816)
  t356 = (v9926 + v9948)
  t357 = (v9922 - v9948)
  t358 = (v9968 * v9908)
  t359 = (v9970 + v9960)
  t360 = (v10014 * v9641)
  t361 = (v10036 & v10032)
  t362 = (v10038 + v10038)
  t363 = (v10032 + v10034)
  t364 = (v10053 - v10045)
  t365 = (v10071 & v9682)
  t366 = (v10061 & v9682)
  t367 = (v10063 & v9682)
  t368 = (v9366 * v10100)
  t369 = (v10112 >> 0x2a)
  t370 = (v10034 >> 0x29)
  t371 = zext<?>(v10128)
  t372 = concat(0x0, (((~(v10147) & ~(v10151)) == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v10155)
  t374 = zext<?>(v10271)
  t375 = zext<?>(v10293)
  t376 = zext<?>(v10302)
  t377 = (v10303 << 0x2a)
  t378 = (v10087 - v10318)
  t379 = (v10326 + v10311)
  t380 = (v10100 - v10348)
  t381 = (v10368 * v10094)
  t382 = (v10370 - v10318)
  t383 = (v10439 + v8200)
  t384 = (v10441 * v10449)
  t385 = (v10455 - v10451)
  t386 = (v10471 - v10451)
  t387 = (v10491 + v10489)
  t388 = (v10451 + v6787)
  t389 = (v10517 + v10509)
  t390 = (v10550 * v10552)
  t391 = (v10558 * v10552)
  t392 = (v10564 + v10560)
  t393 = (v10560 - v10574)
  t394 = (v10586 + v10578)
  t395 = (v10588 * v10449)
  t396 = (v10578 - v10596)
  t397 = (v10608 + v10600)
  t398 = (v10630 + v10622)
  t399 = (v10652 + v10644)
  t400 = (v10674 + v10666)
  t401 = (v10554 + v6802)
  t402 = (v10688 + v10574)
  t403 = (v10696 + v10596)
  t404 = (v10744 + v10736)
  t405 = (v10746 + v9182)
  t406 = (v10928 * v10926)
  t407 = (v10934 >> 0x20)
  t408 = (v10943 >> 0x3c)
  t409 = (v10936 >> (zext<64>(extract<7:0>(v10945)) & 0x3f))
  t410 = (v10952 ^ v10930)
  t411 = (v10961 * v10926)
  t412 = (v10968 ^ v10922)
  t413 = (v10924 << 0x30)
  t414 = (v10979 | v10818)
  t415 = (v10993 * v10972)
  t416 = -(v10995)
  t417 = (v11011 * v10972)
  t418 = (v11017 ^ v10922)
  t419 = (v11019 ^ v11013)
  t420 = (v11033 * v10972)
  t421 = (v11039 - v11035)
  t422 = extract<63:56>(v2048)
  t423 = extract<55:48>(v2048)
  t424 = extract<47:40>(v2048)
  t425 = extract<39:32>(v2048)
  t426 = extract<31:24>(v2048)
  t427 = extract<23:16>(v2048)
  t428 = extract<15:8>(v2048)
  t429 = extract<63:56>(v2050)
  t430 = extract<55:48>(v2050)
  t431 = extract<47:40>(v2050)
  t432 = extract<39:32>(v2050)
  t433 = extract<31:24>(v2050)
  t434 = extract<23:16>(v2050)
  t435 = extract<15:8>(v2050)
  t436 = extract<63:56>(v2054)
  t437 = extract<55:48>(v2054)
  t438 = extract<47:40>(v2054)
  t439 = extract<39:32>(v2054)
  t440 = extract<31:24>(v2054)
  t441 = extract<23:16>(v2054)
  t442 = extract<15:8>(v2054)
  t443 = extract<63:56>(v2058)
  t444 = extract<55:48>(v2058)
  t445 = extract<47:40>(v2058)
  t446 = extract<39:32>(v2058)
  t447 = extract<31:24>(v2058)
  t448 = extract<23:16>(v2058)
  t449 = extract<15:8>(v2058)
  t450 = extract<63:56>(v2056)
  t451 = extract<55:48>(v2056)
  t452 = extract<47:40>(v2056)
  t453 = extract<39:32>(v2056)
  t454 = extract<31:24>(v2056)
  t455 = extract<23:16>(v2056)
  t456 = extract<15:8>(v2056)
  t457 = extract<63:56>(v2051)
  t458 = extract<55:48>(v2051)
  t459 = extract<47:40>(v2051)
  t460 = extract<39:32>(v2051)
  t461 = extract<31:24>(v2051)
  t462 = extract<23:16>(v2051)
  t463 = extract<15:8>(v2051)
  t464 = extract<63:56>(v2053)
  t465 = extract<55:48>(v2053)
  t466 = extract<47:40>(v2053)
  t467 = extract<39:32>(v2053)
  t468 = extract<31:24>(v2053)
  t469 = extract<23:16>(v2053)
  t470 = extract<15:8>(v2053)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2057)
  t479 = extract<55:48>(v2057)
  t480 = extract<47:40>(v2057)
  t481 = extract<39:32>(v2057)
  t482 = extract<31:24>(v2057)
  t483 = extract<23:16>(v2057)
  t484 = extract<15:8>(v2057)
  t485 = extract<63:56>(v2403)
  t486 = extract<55:48>(v2403)
  t487 = extract<47:40>(v2403)
  t488 = extract<39:32>(v2403)
  t489 = extract<31:24>(v2403)
  t490 = extract<23:16>(v2403)
  t491 = extract<15:8>(v2403)
  t492 = extract<63:56>(v2059)
  t493 = extract<55:48>(v2059)
  t494 = extract<47:40>(v2059)
  t495 = extract<39:32>(v2059)
  t496 = extract<31:24>(v2059)
  t497 = extract<23:16>(v2059)
  t498 = extract<15:8>(v2059)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<31:0>(v2792)
  t507 = (v2975 & 0x43235a5)
  t508 = (v2978 + v2978)
  t509 = (v2995 - v2986)
  t510 = (v2998 + 0x43235a5)
  t511 = (v3007 | 0x3)
  t512 = -(v2986)
  t513 = extract<31:0>((v2792 + v3029))
  t514 = (v3037 + 0x43235a8)
  t515 = (v3040 - v3020)
  t516 = extract<63:56>(v2792)
  t517 = extract<55:48>(v2792)
  t518 = extract<47:40>(v2792)
  t519 = extract<39:32>(v2792)
  t520 = extract<31:24>(v2792)
  t521 = extract<23:16>(v2792)
  t522 = extract<15:8>(v2792)
  t523 = (v3062 & 0x3fffffff)
  t524 = (v3007 & 0x3fffffff)
  t525 = (v3040 & 0x3fffffff)
  t526 = (v3051 & 0x3fffffff)
  t527 = (v3086 - v3094)
  t528 = extract<63:56>(v3087)
  t529 = extract<55:48>(v3087)
  t530 = extract<47:40>(v3087)
  t531 = extract<39:32>(v3087)
  t532 = extract<31:24>(v3086)
  t533 = extract<23:16>(v3086)
  t534 = extract<15:8>(v3086)
  t535 = (v3102 - v3094)
  t536 = extract<31:0>(v3140)
  t537 = (v3159 - extract<31:0>(v3157))
  t538 = extract<63:56>(v3189)
  t539 = extract<55:48>(v3189)
  t540 = extract<47:40>(v3189)
  t541 = extract<39:32>(v3189)
  t542 = extract<31:24>(v3189)
  t543 = extract<23:16>(v3189)
  t544 = extract<15:8>(v3189)
  t545 = (extract<31:0>(v3189) & 0x3)
  t546 = (0x43235a5 + extract<31:0>(v2792))
  t547 = (v3215 & 0x3fffffff)
  t548 = (v3224 - v3076)
  t549 = extract<31:24>(v3224)
  t550 = extract<23:16>(v3224)
  t551 = extract<15:8>(v3224)
  t552 = (v3207 + zext<?>(v3234))
  t553 = extract<63:56>(v3258)
  t554 = extract<55:48>(v3258)
  t555 = extract<47:40>(v3258)
  t556 = extract<39:32>(v3258)
  t557 = extract<31:24>(v3258)
  t558 = extract<23:16>(v3258)
  t559 = extract<15:8>(v3258)
  t560 = extract<31:0>(v3258)
  t561 = (v3276 & 0x4)
  t562 = (v3249 - v3279)
  t563 = (v3086 - v3224)
  t564 = (v3289 - extract<31:0>(v3313))
  t565 = (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0)
  t566 = extract<31:0>(v3313)
  t567 = (extract<31:0>(v3140) + v3315)
  t568 = (v3331 + 0x2)
  t569 = (v3315 + 0x2)
  t570 = (v3162 - v3340)
  t571 = (v3279 - v3249)
  t572 = (v3368 + extract<31:0>(v3313))
  t573 = (v3377 - extract<31:0>(v3157))
  t574 = (v3386 - 0x2)
  t575 = (v3340 - v3349)
  t576 = -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
  t577 = zext<?>(v3443)
  t578 = extract<63:56>(v3463)
  t579 = extract<55:48>(v3463)
  t580 = extract<47:40>(v3463)
  t581 = extract<39:32>(v3463)
  t582 = extract<31:24>(v3463)
  t583 = extract<23:16>(v3463)
  t584 = extract<15:8>(v3463)
  t585 = extract<63:56>(v3830)
  t586 = extract<55:48>(v3830)
  t587 = extract<47:40>(v3830)
  t588 = extract<39:32>(v3830)
  t589 = extract<31:24>(v3830)
  t590 = extract<23:16>(v3830)
  t591 = extract<15:8>(v3830)
  t592 = extract<31:0>(v3830)
  t593 = extract<63:56>(v3844)
  t594 = extract<55:48>(v3844)
  t595 = extract<47:40>(v3844)
  t596 = extract<39:32>(v3844)
  t597 = extract<63:56>(v3863)
  t598 = extract<55:48>(v3863)
  t599 = extract<47:40>(v3863)
  t600 = extract<39:32>(v3863)
  t601 = extract<31:24>(v3863)
  t602 = extract<23:16>(v3863)
  t603 = extract<15:8>(v3863)
  t604 = extract<63:56>(v4778)
  t605 = extract<55:48>(v4778)
  t606 = extract<47:40>(v4778)
  t607 = extract<39:32>(v4778)
  t608 = extract<31:24>(v4778)
  t609 = extract<23:16>(v4778)
  t610 = extract<15:8>(v4778)
  t611 = extract<63:56>(v4791)
  t612 = extract<55:48>(v4791)
  t613 = extract<47:40>(v4791)
  t614 = extract<39:32>(v4791)
  t615 = extract<31:24>(v4791)
  t616 = extract<23:16>(v4791)
  t617 = extract<15:8>(v4791)
  t618 = extract<63:56>(v4804)
  t619 = extract<55:48>(v4804)
  t620 = extract<47:40>(v4804)
  t621 = extract<39:32>(v4804)
  t622 = extract<31:24>(v4804)
  t623 = extract<23:16>(v4804)
  t624 = extract<15:8>(v4804)
  t625 = extract<63:56>(v4817)
  t626 = extract<55:48>(v4817)
  t627 = extract<47:40>(v4817)
  t628 = extract<39:32>(v4817)
  t629 = extract<31:24>(v4817)
  t630 = extract<23:16>(v4817)
  t631 = extract<15:8>(v4817)
  t632 = extract<63:56>(v4830)
  t633 = extract<55:48>(v4830)
  t634 = extract<47:40>(v4830)
  t635 = extract<39:32>(v4830)
  t636 = extract<31:24>(v4830)
  t637 = extract<23:16>(v4830)
  t638 = extract<15:8>(v4830)
  t639 = extract<63:56>(v4843)
  t640 = extract<55:48>(v4843)
  t641 = extract<47:40>(v4843)
  t642 = extract<39:32>(v4843)
  t643 = extract<31:24>(v4843)
  t644 = extract<23:16>(v4843)
  t645 = extract<15:8>(v4843)
  t646 = extract<63:56>(v4858)
  t647 = extract<55:48>(v4858)
  t648 = extract<47:40>(v4858)
  t649 = extract<39:32>(v4858)
  t650 = extract<31:24>(v4858)
  t651 = extract<23:16>(v4858)
  t652 = extract<15:8>(v4858)
  t653 = (extract<31:0>(v5803) & 0x30ca730c)
  t654 = (v3224 - 0x43235a5)
  t655 = (extract<31:0>(v5832) + extract<31:0>(v5830))
  t656 = extract<31:0>((v5835 + v5843))
  t657 = (v5845 & 0x3fffffff)
  t658 = (v5845 - v5805)
  t659 = (v5860 - v5869)
  t660 = (0x3fffffff & v5872)
  t661 = (v5852 - 0x18653986)
  t662 = (v5834 & 0x3fffffff)
  t663 = (v5881 - v5852)
  t664 = extract<63:56>(v5685)
  t665 = extract<55:48>(v5685)
  t666 = extract<47:40>(v5685)
  t667 = extract<39:32>(v5685)
  t668 = extract<31:24>(v5685)
  t669 = extract<23:16>(v5685)
  t670 = extract<15:8>(v5685)
  t671 = extract<63:56>(v5763)
  t672 = extract<55:48>(v5763)
  t673 = extract<47:40>(v5763)
  t674 = extract<39:32>(v5763)
  t675 = extract<31:24>(v5763)
  t676 = extract<23:16>(v5763)
  t677 = extract<15:8>(v5763)
  t678 = (v5805 | v5869)
  t679 = -(v6010)
  t680 = (v6018 & 0x3fffffff)
  t681 = (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5)
  t682 = zext<?>(v6090)
  t683 = extract<63:56>(v6184)
  t684 = extract<55:48>(v6184)
  t685 = extract<47:40>(v6184)
  t686 = extract<39:32>(v6184)
  t687 = extract<31:24>(v6184)
  t688 = extract<23:16>(v6184)
  t689 = extract<15:8>(v6184)
  t690 = extract<63:56>(v6222)
  t691 = extract<55:48>(v6222)
  t692 = extract<47:40>(v6222)
  t693 = extract<39:32>(v6222)
  t694 = extract<31:24>(v6222)
  t695 = extract<23:16>(v6222)
  t696 = extract<15:8>(v6222)
  t697 = extract<63:56>(v6255)
  t698 = extract<55:48>(v6255)
  t699 = extract<47:40>(v6255)
  t700 = extract<39:32>(v6255)
  t701 = extract<31:24>(v6255)
  t702 = extract<23:16>(v6255)
  t703 = extract<15:8>(v6255)
  t704 = extract<63:56>(v6368)
  t705 = extract<55:48>(v6368)
  t706 = extract<47:40>(v6368)
  t707 = extract<39:32>(v6368)
  t708 = extract<31:24>(v6368)
  t709 = extract<23:16>(v6368)
  t710 = extract<15:8>(v6368)
  t711 = extract<63:56>(v6758)
  t712 = extract<55:48>(v6758)
  t713 = extract<47:40>(v6758)
  t714 = extract<39:32>(v6758)
  t715 = extract<31:24>(v6758)
  t716 = extract<23:16>(v6758)
  t717 = extract<15:8>(v6758)
  t718 = extract<63:56>(v6995)
  t719 = extract<55:48>(v6995)
  t720 = extract<47:40>(v6995)
  t721 = extract<39:32>(v6995)
  t722 = extract<31:24>(v6995)
  t723 = extract<23:16>(v6995)
  t724 = extract<15:8>(v6995)
  t725 = extract<63:56>(v7008)
  t726 = extract<55:48>(v7008)
  t727 = extract<47:40>(v7008)
  t728 = extract<39:32>(v7008)
  t729 = extract<31:24>(v7008)
  t730 = extract<23:16>(v7008)
  t731 = extract<15:8>(v7008)
  t732 = extract<63:56>(v7036)
  t733 = extract<55:48>(v7036)
  t734 = extract<47:40>(v7036)
  t735 = extract<39:32>(v7036)
  t736 = extract<31:24>(v7036)
  t737 = extract<23:16>(v7036)
  t738 = extract<15:8>(v7036)
  t739 = extract<63:56>(v7049)
  t740 = extract<55:48>(v7049)
  t741 = extract<47:40>(v7049)
  t742 = extract<39:32>(v7049)
  t743 = extract<31:24>(v7049)
  t744 = extract<23:16>(v7049)
  t745 = extract<15:8>(v7049)
  t746 = extract<63:56>(v7077)
  t747 = extract<55:48>(v7077)
  t748 = extract<47:40>(v7077)
  t749 = extract<39:32>(v7077)
  t750 = extract<31:24>(v7077)
  t751 = extract<23:16>(v7077)
  t752 = extract<15:8>(v7077)
  t753 = extract<63:56>(v7090)
  t754 = extract<55:48>(v7090)
  t755 = extract<47:40>(v7090)
  t756 = extract<39:32>(v7090)
  t757 = extract<31:24>(v7090)
  t758 = extract<23:16>(v7090)
  t759 = extract<15:8>(v7090)
  t760 = extract<63:56>(v7105)
  t761 = extract<55:48>(v7105)
  t762 = extract<47:40>(v7105)
  t763 = extract<39:32>(v7105)
  t764 = extract<31:24>(v7105)
  t765 = extract<23:16>(v7105)
  t766 = extract<15:8>(v7105)
  t767 = extract<63:56>(v7103)
  t768 = extract<55:48>(v7103)
  t769 = extract<47:40>(v7103)
  t770 = extract<39:32>(v7103)
  t771 = extract<31:24>(v7103)
  t772 = extract<23:16>(v7103)
  t773 = extract<15:8>(v7103)
  t774 = (v7755 - v7762)
  t775 = (extract<31:0>(v7774) & extract<31:0>(v7702))
  t776 = extract<63:56>(v7777)
  t777 = extract<55:48>(v7777)
  t778 = extract<47:40>(v7777)
  t779 = extract<39:32>(v7777)
  t780 = extract<31:24>(v7776)
  t781 = extract<23:16>(v7776)
  t782 = extract<15:8>(v7776)
  t783 = extract<63:56>(v7075)
  t784 = extract<55:48>(v7075)
  t785 = extract<47:40>(v7075)
  t786 = extract<39:32>(v7075)
  t787 = extract<31:24>(v7075)
  t788 = extract<23:16>(v7075)
  t789 = extract<15:8>(v7075)
  t790 = (v8098 - v8105)
  t791 = (0x1 & ((v8023 == 1) ? 0x1 : 0x0))
  t792 = zext<?>(v8166)
  t793 = (extract<31:0>(v8124) & v8167)
  t794 = extract<63:56>(v8171)
  t795 = extract<55:48>(v8171)
  t796 = extract<47:40>(v8171)
  t797 = extract<39:32>(v8171)
  t798 = extract<31:24>(v8170)
  t799 = extract<23:16>(v8170)
  t800 = extract<15:8>(v8170)
  t801 = extract<63:56>(v8200)
  t802 = extract<55:48>(v8200)
  t803 = extract<47:40>(v8200)
  t804 = extract<39:32>(v8200)
  t805 = extract<31:24>(v8200)
  t806 = extract<23:16>(v8200)
  t807 = extract<15:8>(v8200)
  t808 = extract<31:0>(v9035)
  t809 = extract<63:56>(v9079)
  t810 = extract<55:48>(v9079)
  t811 = extract<47:40>(v9079)
  t812 = extract<39:32>(v9079)
  t813 = extract<31:24>(v9079)
  t814 = extract<23:16>(v9079)
  t815 = extract<15:8>(v9079)
  t816 = extract<63:56>(v9182)
  t817 = extract<55:48>(v9182)
  t818 = extract<47:40>(v9182)
  t819 = extract<39:32>(v9182)
  t820 = extract<31:24>(v9182)
  t821 = extract<23:16>(v9182)
  t822 = extract<15:8>(v9182)
  t823 = extract<63:56>(v9389)
  t824 = extract<55:48>(v9389)
  t825 = extract<47:40>(v9389)
  t826 = extract<39:32>(v9389)
  t827 = extract<31:24>(v9389)
  t828 = extract<23:16>(v9389)
  t829 = extract<15:8>(v9389)
  t830 = extract<63:56>(v9618)
  t831 = extract<55:48>(v9618)
  t832 = extract<47:40>(v9618)
  t833 = extract<39:32>(v9618)
  t834 = extract<31:24>(v9618)
  t835 = extract<23:16>(v9618)
  t836 = extract<15:8>(v9618)
  t837 = extract<31:0>(v9702)
  t838 = (extract<31:0>(v9702) + zext<?>(v9728))
  t839 = (v9734 - (v9718 + zext<?>(v9752)))
  t840 = extract<63:56>(v9829)
  t841 = extract<55:48>(v9829)
  t842 = extract<47:40>(v9829)
  t843 = extract<39:32>(v9829)
  t844 = extract<31:24>(v9829)
  t845 = extract<23:16>(v9829)
  t846 = extract<15:8>(v9829)
  t847 = extract<63:56>(v9887)
  t848 = extract<55:48>(v9887)
  t849 = extract<47:40>(v9887)
  t850 = extract<39:32>(v9887)
  t851 = extract<31:24>(v9887)
  t852 = extract<23:16>(v9887)
  t853 = extract<15:8>(v9887)
  t854 = (extract<31:0>(v10121) & 0x327f9e)
  t855 = (v10087 - v10080)
  t856 = (extract<31:0>(v10153) | v10128)
  t857 = (v10080 - v10073)
  t858 = extract<63:56>(v10171)
  t859 = extract<55:48>(v10171)
  t860 = extract<47:40>(v10171)
  t861 = extract<39:32>(v10171)
  t862 = extract<31:24>(v10171)
  t863 = extract<23:16>(v10171)
  t864 = extract<15:8>(v10171)
  t865 = extract<63:56>(v9494)
  t866 = extract<55:48>(v9494)
  t867 = extract<47:40>(v9494)
  t868 = extract<39:32>(v9494)
  t869 = extract<31:24>(v9494)
  t870 = extract<23:16>(v9494)
  t871 = extract<15:8>(v9494)
  t872 = extract<63:56>(v10197)
  t873 = extract<55:48>(v10197)
  t874 = extract<47:40>(v10197)
  t875 = extract<39:32>(v10197)
  t876 = extract<31:24>(v10197)
  t877 = extract<23:16>(v10197)
  t878 = extract<15:8>(v10197)
  t879 = extract<63:56>(v10210)
  t880 = extract<55:48>(v10210)
  t881 = extract<47:40>(v10210)
  t882 = extract<39:32>(v10210)
  t883 = extract<31:24>(v10210)
  t884 = extract<23:16>(v10210)
  t885 = extract<15:8>(v10210)
  t886 = extract<63:56>(v9674)
  t887 = extract<55:48>(v9674)
  t888 = extract<47:40>(v9674)
  t889 = extract<39:32>(v9674)
  t890 = extract<31:24>(v9674)
  t891 = extract<23:16>(v9674)
  t892 = extract<15:8>(v9674)
  t893 = extract<63:56>(v10234)
  t894 = extract<55:48>(v10234)
  t895 = extract<47:40>(v10234)
  t896 = extract<39:32>(v10234)
  t897 = extract<31:24>(v10234)
  t898 = extract<23:16>(v10234)
  t899 = extract<15:8>(v10234)
  t900 = extract<63:56>(v10247)
  t901 = extract<55:48>(v10247)
  t902 = extract<47:40>(v10247)
  t903 = extract<39:32>(v10247)
  t904 = extract<31:24>(v10247)
  t905 = extract<23:16>(v10247)
  t906 = extract<15:8>(v10247)
  t907 = extract<63:56>(v10006)
  t908 = extract<55:48>(v10006)
  t909 = extract<47:40>(v10006)
  t910 = extract<39:32>(v10006)
  t911 = extract<31:24>(v10006)
  t912 = extract<23:16>(v10006)
  t913 = extract<15:8>(v10006)
  t914 = (extract<31:0>(v10114) + zext<?>(v10165))
  t915 = extract<63:56>(v10024)
  t916 = extract<55:48>(v10024)
  t917 = extract<47:40>(v10024)
  t918 = extract<39:32>(v10024)
  t919 = extract<31:24>(v10024)
  t920 = extract<23:16>(v10024)
  t921 = extract<15:8>(v10024)
  t922 = (v10271 - v10155)
  t923 = (v10293 + 0x193fcf)
  t924 = extract<63:56>(v10420)
  t925 = extract<55:48>(v10420)
  t926 = extract<47:40>(v10420)
  t927 = extract<39:32>(v10420)
  t928 = extract<31:24>(v10420)
  t929 = extract<23:16>(v10420)
  t930 = extract<15:8>(v10420)
  t931 = extract<63:56>(v10531)
  t932 = extract<55:48>(v10531)
  t933 = extract<47:40>(v10531)
  t934 = extract<39:32>(v10531)
  t935 = extract<31:24>(v10531)
  t936 = extract<23:16>(v10531)
  t937 = extract<15:8>(v10531)
  t938 = extract<63:56>(v10800)
  t939 = extract<55:48>(v10800)
  t940 = extract<47:40>(v10800)
  t941 = extract<39:32>(v10800)
  t942 = extract<31:24>(v10800)
  t943 = extract<23:16>(v10800)
  t944 = extract<15:8>(v10800)
  t945 = extract<63:56>(v10808)
  t946 = extract<55:48>(v10808)
  t947 = extract<47:40>(v10808)
  t948 = extract<39:32>(v10808)
  t949 = extract<31:24>(v10808)
  t950 = extract<23:16>(v10808)
  t951 = extract<15:8>(v10808)
  t952 = extract<63:56>(v10840)
  t953 = extract<55:48>(v10840)
  t954 = extract<47:40>(v10840)
  t955 = extract<39:32>(v10840)
  t956 = extract<31:24>(v10840)
  t957 = extract<23:16>(v10840)
  t958 = extract<15:8>(v10840)
  t959 = extract<63:56>(v10838)
  t960 = extract<55:48>(v10838)
  t961 = extract<47:40>(v10838)
  t962 = extract<39:32>(v10838)
  t963 = extract<31:24>(v10838)
  t964 = extract<23:16>(v10838)
  t965 = extract<15:8>(v10838)
  t966 = extract<7:0>(v10986)
  t967 = (0x2 * extract<7:0>(v10986))
  t968 = (0x3 * extract<7:0>(v10986))
  t969 = (0x4 * extract<7:0>(v10986))
  t970 = (0x5 * extract<7:0>(v10986))
  t971 = (0x6 * extract<7:0>(v10986))
  t972 = (0x7 * extract<7:0>(v10986))
  t973 = (0x8 * extract<7:0>(v10986))
  t974 = (0x9 * extract<7:0>(v10986))
  t975 = (0xa * extract<7:0>(v10986))
  t976 = (0xb * extract<7:0>(v10986))
  t977 = (0xc * extract<7:0>(v10986))
  t978 = (0xd * extract<7:0>(v10986))
  t979 = (0xe * extract<7:0>(v10986))
  t980 = (0xf * extract<7:0>(v10986))
  t981 = (0x10 * extract<7:0>(v10986))
  t982 = (0x11 * extract<7:0>(v10986))
  t983 = (0x12 * extract<7:0>(v10986))
  t984 = (0x13 * extract<7:0>(v10986))
  t985 = (0x14 * extract<7:0>(v10986))
  t986 = (0x15 * extract<7:0>(v10986))
  t987 = (0x16 * extract<7:0>(v10986))
  t988 = (0x17 * extract<7:0>(v10986))
  t989 = (0x18 * extract<7:0>(v10986))
  t990 = (0x19 * extract<7:0>(v10986))
  t991 = (0x1a * extract<7:0>(v10986))
  t992 = (0x1b * extract<7:0>(v10986))
  t993 = (0x1c * extract<7:0>(v10986))
  t994 = (0x1d * extract<7:0>(v10986))
  t995 = (0x1e * extract<7:0>(v10986))
  t996 = (0x1f * extract<7:0>(v10986))
  t997 = (0x20 * extract<7:0>(v10986))
  t998 = (0x21 * extract<7:0>(v10986))
  t999 = (0x22 * extract<7:0>(v10986))
  t1000 = (0x23 * extract<7:0>(v10986))
  t1001 = (0x24 * extract<7:0>(v10986))
  t1002 = (0x25 * extract<7:0>(v10986))
  t1003 = (0x26 * extract<7:0>(v10986))
  t1004 = (0x27 * extract<7:0>(v10986))
  t1005 = (0x28 * extract<7:0>(v10986))
  t1006 = (0x29 * extract<7:0>(v10986))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402271ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142191a3d: mov rbp, rsp
    rbp = v2770;

    // 0x142191a47: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142191a4f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142191aa5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142191ad8: mov rdi, rsi
    rdi = v2914;

    // 0x142191aeb: imul r8, rdx
    r8 = v2934;

    // 0x142191aff: mov edi, r11d
    rdi = t1;

    // 0x142191b02: and edi, r10d
    rdi = t2;

    // 0x142191b05: add edi, edi
    rdi = t3;

    // 0x142191b07: mov ebx, r11d
    rbx = t4;

    // 0x142191b0a: sub ebx, edi
    rbx = t5;

    // 0x142191b0c: add ebx, r10d
    rbx = t6;

    // 0x142191b15: mov r8d, ebx
    r8 = t6;

    // 0x142191b18: or ebx, 3
    rbx = t7;

    // 0x142191b1b: neg edi
    rdi = t8;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    r13 = t9;

    // 0x142191b21: add r13d, 0x43235a8
    r13 = t10;

    // 0x142191b28: mov r9d, r13d
    r9 = t10;

    // 0x142191b2b: sub r13d, ebx
    r13 = t11;

    // 0x142191b34: mov ebx, r11d
    rbx = t12;

    // 0x142191b3e: and ebx, r10d
    rbx = t13;

    // 0x142191b41: mov rdi, r8
    rdi = v3018;

    // 0x142191b44: and edi, r10d
    rdi = t14;

    // 0x142191b47: and r9d, r10d
    r9 = t15;

    // 0x142191b4a: and r13d, r10d
    r13 = t16;

    // 0x142191b58: mov r14, rdi
    r14 = v3087;

    // 0x142191b62: seta r8b
    r8 = t17;

    // 0x142191b6b: seta dil
    rdi = t18;

    // 0x142191b6f: mov r9d, r8d
    r9 = t19;

    // 0x142191b72: sub r9d, edi
    r9 = t20;

    // 0x142191b75: mov r10, r9
    r10 = v3163;

    // 0x142191b78: shl r10, 0x1e
    r10 = t21;

    // 0x142191b7c: or r13, r10
    r13 = t22;

    // 0x142191b7f: mov r10, r11
    r10 = v2792;

    // 0x142191b82: shr r10, 0x1e
    r10 = t23;

    // 0x142191b8d: and r10d, 3
    r10 = t24;

    // 0x142191b91: add r15d, r11d
    r15 = t25;

    // 0x142191b94: and r15d, eax
    r15 = t26;

    // 0x142191b9a: mov eax, r15d
    rax = t26;

    // 0x142191ba1: adc r10d, 0
    r10 = t27;

    // 0x142191ba5: shr r11, 0x1d
    r11 = t28;

    // 0x142191bb0: mov ebx, r11d
    rbx = t29;

    // 0x142191bb3: and ebx, 4
    rbx = t30;

    // 0x142191bb6: mov r11d, r10d
    r11 = t27;

    // 0x142191bb9: sub r11d, ebx
    r11 = t31;

    // 0x142191bc2: seta r15b
    r15 = t32;

    // 0x142191bc6: sub r11d, r15d
    r11 = t33;

    // 0x142191bcd: add r8d, r11d
    r8 = t34;

    // 0x142191bd0: add r8d, 2
    r8 = t35;

    // 0x142191bd4: add r11d, 2
    r11 = t36;

    // 0x142191bdb: seta r9b
    r9 = t37;

    // 0x142191bdf: sub ebx, r10d
    rbx = t38;

    // 0x142191be2: add ebx, r15d
    rbx = t39;

    // 0x142191be5: sub ebx, edi
    rbx = t40;

    // 0x142191bea: sete bl
    rbx = t41;

    // 0x142191bed: and dil, bl
    rdi = t42;

    // 0x142191bf0: or dil, r9b
    rdi = t43;

    // 0x142191bf6: sbb dil, 0
    rdi = t44;

    // 0x142191bfa: neg dil
    rdi = t45;

    // 0x142191bfd: movzx edi, dil
    rdi = t46;

    // 0x142191c01: shl rdi, 0x3c
    rdi = t47;

    // 0x142191c0f: and r13, r8
    r13 = t48;

    // 0x142191c12: or r13, rdi
    r13 = t49;

    // 0x142191c23: mov r14, qword ptr [rbp - 8]
    r14 = v2794;

    // 0x142191c3a: imul rdi, rdx
    rdi = v3502;

    // 0x142191c48: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142191c5a: mov rdi, r15
    rdi = v3541;

    // 0x142191c5d: xor rdi, rsi
    rdi = v3543;

    // 0x142191c64: mov rcx, rdi
    rcx = v3554;

    // 0x142191c6b: mov rdx, rdi
    rdx = v3554;

    // 0x142191c82: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142191cb6: mov rdi, r15
    rdi = v3541;

    // 0x142191cb9: xor rdi, rsi
    rdi = v3645;

    // 0x142191cc0: mov rcx, rdi
    rcx = v3656;

    // 0x142191cc7: mov r9, rdi
    r9 = v3656;

    // 0x142191cdb: mov r10, r15
    r10 = v3541;

    // 0x142191cde: xor r10, r8
    r10 = v3685;

    // 0x142191ce5: mov rcx, r10
    rcx = v3696;

    // 0x142191cec: mov r11, r10
    r11 = v3696;

    // 0x142191d1e: mov r8, r15
    r8 = v3541;

    // 0x142191d21: xor r8, rsi
    r8 = v3763;

    // 0x142191d28: mov rcx, r8
    rcx = v3774;

    // 0x142191d2f: mov r10, r8
    r10 = v3774;

    // 0x142191d50: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142191d59: mov esi, eax
    rsi = t50;

    // 0x142191d6c: imul rax, rsi
    rax = t51;

    // 0x142191d70: add rax, qword ptr [r12 + 0x120]
    rax = t52;

    // 0x142191da8: mov r8, r15
    r8 = v3541;

    // 0x142191dab: xor r8, rdi
    r8 = v3926;

    // 0x142191db2: mov rcx, r8
    rcx = v3937;

    // 0x142191db9: mov r10, r8
    r10 = v3937;

    // 0x142191e0c: mov r10, r15
    r10 = v3541;

    // 0x142191e0f: xor r10, r8
    r10 = v4039;

    // 0x142191e16: mov rcx, r10
    rcx = v4050;

    // 0x142191e1d: mov rdx, r10
    rdx = v4050;

    // 0x142191e24: shr rdx, cl
    rdx = v4065;

    // 0x142191e38: mov r10, r15
    r10 = v3541;

    // 0x142191e3b: xor r10, r8
    r10 = v4090;

    // 0x142191e42: mov rcx, r10
    rcx = v4101;

    // 0x142191e49: mov r11, r10
    r11 = v4101;

    // 0x142191e74: mov r11, r15
    r11 = v3541;

    // 0x142191e77: xor r11, r8
    r11 = v4157;

    // 0x142191e7e: mov rcx, r11
    rcx = v4168;

    // 0x142191e85: mov rbx, r11
    rbx = v4168;

    // 0x142191ea9: mov r13, r14
    r13 = v3483;

    // 0x142191ebc: sub r8, rsi
    r8 = v4246;

    // 0x142191ebf: imul r8, rax
    r8 = v4248;

    // 0x142191ed3: mov r11, r15
    r11 = v3541;

    // 0x142191ed6: xor r11, r10
    r11 = v4269;

    // 0x142191edd: mov rcx, r11
    rcx = v4280;

    // 0x142191ee4: mov r14, r11
    r14 = v4280;

    // 0x142191f17: mov r11, r15
    r11 = v3541;

    // 0x142191f1a: xor r11, r10
    r11 = v4353;

    // 0x142191f21: mov rcx, r11
    rcx = v4364;

    // 0x142191f28: mov r9, r11
    r9 = v4364;

    // 0x142191f4d: add r8, rsi
    r8 = v4256;

    // 0x142191f50: mov rcx, r9
    rcx = v4424;

    // 0x142191f67: add r10, r8
    r10 = v4442;

    // 0x142191f74: mov rdi, r15
    rdi = v3541;

    // 0x142191f77: xor rdi, rdx
    rdi = v4482;

    // 0x142191f7e: mov rcx, rdi
    rcx = v4493;

    // 0x142191f85: mov rsi, rdi
    rsi = v4493;

    // 0x142191f99: mov r11, r15
    r11 = v3541;

    // 0x142191f9c: xor r11, r8
    r11 = v4522;

    // 0x142191fa3: mov rcx, r11
    rcx = v4533;

    // 0x142191faa: mov rbx, r11
    rbx = v4533;

    // 0x142191fb1: shr rbx, cl
    rbx = v4548;

    // 0x142191fdc: mov r8, r15
    r8 = v3541;

    // 0x142191fdf: xor r8, rdi
    r8 = v4600;

    // 0x142191fe6: mov rcx, r8
    rcx = v4611;

    // 0x142191fed: mov r11, r8
    r11 = v4611;

    // 0x142191ff4: shr r11, cl
    r11 = v4626;

    // 0x14219202c: imul r13, rax
    r13 = v4680;

    // 0x142192040: mov r8, r15
    r8 = v3541;

    // 0x142192043: xor r8, rdi
    r8 = v4714;

    // 0x14219204a: mov rcx, r8
    rcx = v4725;

    // 0x142192051: mov rbx, r8
    rbx = v4725;

    // 0x142192062: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14219206a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142192073: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14219207c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14219208b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14219209a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1421920a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1421920c2: mov rax, qword ptr [rbp - 0x20]
    rax = v3463;

    // 0x1421920c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2954;

    // 0x1421920f5: mov r11, rcx
    r11 = v4914;

    // 0x142192106: mov rdx, r15
    rdx = v3541;

    // 0x142192109: xor rdx, rax
    rdx = v4934;

    // 0x142192110: mov rcx, rdx
    rcx = v4945;

    // 0x142192117: mov rdi, rdx
    rdi = v4945;

    // 0x142192132: mov rax, rdi
    rax = v4985;

    // 0x142192156: mov rsi, r15
    rsi = v3541;

    // 0x142192159: xor rsi, rdx
    rsi = v5042;

    // 0x142192160: mov rcx, rsi
    rcx = v5053;

    // 0x142192167: mov rax, rsi
    rax = v5053;

    // 0x14219217b: mov r9, r15
    r9 = v3541;

    // 0x14219217e: xor r9, r8
    r9 = v5082;

    // 0x142192185: mov rcx, r9
    rcx = v5093;

    // 0x14219218c: mov rbx, r9
    rbx = v5093;

    // 0x1421921be: mov rsi, r15
    rsi = v3541;

    // 0x1421921c1: xor rsi, rdx
    rsi = v5160;

    // 0x1421921c8: mov rcx, rsi
    rcx = v5171;

    // 0x1421921cf: mov r9, rsi
    r9 = v5171;

    // 0x1421921f4: mov rdx, qword ptr [rbp - 8]
    rdx = v2794;

    // 0x142192201: lea rdx, [rdi + r13]
    rdx = v4701;

    // 0x14219221d: imul rsi, r9
    rsi = v5256;

    // 0x142192231: mov r13, r15
    r13 = v3541;

    // 0x142192234: xor r13, r8
    r13 = v5290;

    // 0x14219223b: mov rcx, r13
    rcx = v5301;

    // 0x142192242: mov r9, r13
    r9 = v5301;

    // 0x142192256: mov r12, qword ptr [rbp - 0x30]
    r12 = v3522;

    // 0x14219225a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3615;

    // 0x142192283: mov r11, r8
    r11 = v5389;

    // 0x142192290: xor r15, r9
    r15 = v5393;

    // 0x142192297: mov rcx, r15
    rcx = v5402;

    // 0x14219229e: mov r8, r15
    r8 = v5402;

    // 0x1421922b8: mov rax, r8
    rax = v5451;

    // 0x1421922c2: sub rax, rdi
    rax = v5468;

    // 0x1421922f1: add rax, rcx
    rax = v5520;

    // 0x1421922f8: mov rax, qword ptr [rbp - 0x60]
    rax = v4395;

    // 0x1421922fc: or rax, qword ptr [rbp - 0x68]
    rax = v4228;

    // 0x142192300: mov rdi, rax
    rdi = v5564;

    // 0x142192303: mov rsi, rax
    rsi = v5564;

    // 0x14219230a: mov rax, qword ptr [rbp - 0x78]
    rax = v4778;

    // 0x14219230e: imul rdi, rax
    rdi = v5586;

    // 0x14219231c: imul rdx, rdi
    rdx = t53;

    // 0x14219232a: imul rcx, rdi
    rcx = t54;

    // 0x14219232e: add rdx, rax
    rdx = t55;

    // 0x142192331: mov rdi, rcx
    rdi = v5600;

    // 0x142192334: sub rdi, rax
    rdi = t56;

    // 0x142192337: add rdi, qword ptr [rbp - 0x20]
    rdi = t57;

    // 0x14219233b: mov rax, qword ptr [rbp - 0x50]
    rax = v4688;

    // 0x14219233f: imul rdi, rax
    rdi = v5622;

    // 0x142192343: add rdx, rdi
    rdx = t58;

    // 0x142192346: sub rcx, rdi
    rcx = t59;

    // 0x142192349: mov rdi, r11
    rdi = v5433;

    // 0x14219234c: or rdi, qword ptr [rbp - 0x10]
    rdi = v5264;

    // 0x142192350: or rdi, qword ptr [rbp - 0x18]
    rdi = v5654;

    // 0x142192354: imul rcx, rdi
    rcx = v5644;

    // 0x142192358: mov r11, rdi
    r11 = v5661;

    // 0x14219235f: add rcx, rdx
    rcx = t60;

    // 0x142192362: mov rdx, rsi
    rdx = v5573;

    // 0x142192365: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4791;

    // 0x142192369: imul rdx, rdi
    rdx = v5695;

    // 0x142192377: imul r9, rdx
    r9 = t61;

    // 0x14219237b: add r9, rdi
    r9 = t62;

    // 0x14219237e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3830;

    // 0x142192382: sub rsi, rdi
    rsi = t63;

    // 0x14219238f: imul r10, rdx
    r10 = t64;

    // 0x142192393: add rsi, r10
    rsi = t65;

    // 0x142192396: imul rsi, rax
    rsi = v5731;

    // 0x14219239a: add r9, rsi
    r9 = t66;

    // 0x14219239d: sub r10, rsi
    r10 = t67;

    // 0x1421923a0: imul r10, r11
    r10 = v5751;

    // 0x1421923a4: add r10, r9
    r10 = t68;

    // 0x1421923a7: mov rax, qword ptr [rbp - 8]
    rax = v2794;

    // 0x1421923b6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3258;

    // 0x1421923bd: and r13d, 0x30ca730c
    r13 = t69;

    // 0x1421923cf: setb r9b
    r9 = t70;

    // 0x1421923d3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3189;

    // 0x1421923da: add r14d, r9d
    r14 = t71;

    // 0x1421923e3: lea r11d, [r14 + r15]
    r11 = t72;

    // 0x1421923e7: mov ebx, r11d
    rbx = t72;

    // 0x1421923ef: and ebx, edi
    rbx = t73;

    // 0x1421923f1: sub r11d, r13d
    r11 = t74;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    rsi = t75;

    // 0x1421923f7: sub r11d, esi
    r11 = t76;

    // 0x1421923fa: and edi, r11d
    rdi = t77;

    // 0x1421923fd: shl r11, 0x1e
    r11 = t78;

    // 0x142192401: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3087;

    // 0x142192408: or rdx, r11
    rdx = t79;

    // 0x14219240b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x142192412: mov r11, r12
    r11 = v5905;

    // 0x142192415: shr r11, 0x3c
    r11 = t80;

    // 0x142192419: shr r12, 0x3b
    r12 = t81;

    // 0x14219241d: and r12b, 0xa
    r12 = t82;

    // 0x142192424: setb r15b
    r15 = t83;

    // 0x14219242f: sete al
    rax = t84;

    // 0x142192432: and r9b, al
    r9 = t85;

    // 0x142192435: or r9b, r15b
    r9 = t86;

    // 0x14219243a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x142192441: mov r15, qword ptr [rbp - 0x28]
    r15 = v5543;

    // 0x14219244c: seta al
    rax = t87;

    // 0x142192453: or r13d, esi
    r13 = t88;

    // 0x142192456: neg r13d
    r13 = t89;

    // 0x142192460: sete cl
    rcx = t90;

    // 0x142192463: and sil, cl
    rsi = t91;

    // 0x142192466: or sil, al
    rsi = t92;

    // 0x142192469: or sil, r12b
    rsi = t93;

    // 0x14219246c: add r9b, r11b
    r9 = t94;

    // 0x14219246f: sub r9b, sil
    r9 = t95;

    // 0x14219247c: and rdx, rax
    rdx = t96;

    // 0x14219247f: add r9b, 5
    r9 = t97;

    // 0x142192483: movzx eax, r9b
    rax = t98;

    // 0x142192487: shl rax, 0x3c
    rax = t99;

    // 0x14219248b: or rdx, rax
    rdx = t100;

    // 0x14219248e: mov al, byte ptr [rbp - 0x38]
    rax = t101;

    // 0x142192491: not al
    rax = t102;

    // 0x142192493: mov rcx, qword ptr [rbp - 8]
    rcx = v5784;

    // 0x142192497: shr rdx, cl
    rdx = t103;

    // 0x14219249a: mov r10, rdx
    r10 = v6114;

    // 0x1421924a3: mov r12, qword ptr [rbp - 0x30]
    r12 = v5433;

    // 0x1421924a7: or rax, r12
    rax = v6132;

    // 0x1421924aa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2890;

    // 0x1421924b1: mov r14, qword ptr [rbp - 0x10]
    r14 = v5264;

    // 0x1421924b5: or rcx, r14
    rcx = v6143;

    // 0x1421924b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4914;

    // 0x1421924bc: or rcx, r11
    rcx = v6145;

    // 0x1421924bf: or rcx, rax
    rcx = v6154;

    // 0x1421924c2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4804;

    // 0x1421924c9: sub rdx, r10
    rdx = t104;

    // 0x1421924cc: imul rdx, rcx
    rdx = v6170;

    // 0x1421924d0: mov r9, rcx
    r9 = v6161;

    // 0x1421924d3: add rdx, r10
    rdx = t105;

    // 0x1421924e7: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t106;

    // 0x1421924ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2833;

    // 0x1421924f6: or rdx, rax
    rdx = v6134;

    // 0x142192501: add rdx, rcx
    rdx = v6205;

    // 0x14219250b: mov rax, qword ptr [rbp - 0x98]
    rax = v4830;

    // 0x142192512: sub rax, r10
    rax = t107;

    // 0x142192515: imul rax, r9
    rax = v6243;

    // 0x142192519: add rax, r10
    rax = t108;

    // 0x14219252d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3998;

    // 0x142192542: add rcx, rdx
    rcx = v6282;

    // 0x142192545: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5564;

    // 0x142192549: imul rcx, rsi
    rcx = v6284;

    // 0x14219254d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4843;

    // 0x142192554: imul rsi, r9
    rsi = v6298;

    // 0x142192562: imul rax, rsi
    rax = t109;

    // 0x142192566: add rax, r9
    rax = t110;

    // 0x142192569: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4817;

    // 0x142192570: sub r10, r9
    r10 = t111;

    // 0x14219257d: imul r9, rsi
    r9 = t112;

    // 0x142192581: add r10, r9
    r10 = t113;

    // 0x142192584: mov r13, qword ptr [rbp - 0x50]
    r13 = v4688;

    // 0x142192588: imul r10, r13
    r10 = v6334;

    // 0x14219258c: add rax, r10
    rax = t114;

    // 0x14219258f: sub r9, r10
    r9 = t115;

    // 0x142192592: imul r9, qword ptr [rbp - 0x20]
    r9 = v6356;

    // 0x142192597: add r9, rax
    r9 = t116;

    // 0x1421925b6: mov r9, rdi
    r9 = v6276;

    // 0x1421925c3: sub rsi, rax
    rsi = v6403;

    // 0x1421925c6: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6405;

    // 0x1421925cb: add rsi, rax
    rsi = v6413;

    // 0x1421925ce: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4424;

    // 0x1421925ea: add rax, rsi
    rax = v6417;

    // 0x1421925ed: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4985;

    // 0x142192604: mov r10, r11
    r10 = v6152;

    // 0x14219260e: add rax, rsi
    rax = v6449;

    // 0x142192611: sub r8, rsi
    r8 = v6483;

    // 0x142192621: imul rsi, r14
    rsi = v6509;

    // 0x14219264d: add rsi, rdi
    rsi = v6557;

    // 0x142192675: imul rdi, r13
    rdi = v6604;

    // 0x14219268d: sub rdx, rax
    rdx = v6616;

    // 0x14219269d: imul r8, r14
    r8 = v6648;

    // 0x1421926b5: add rsi, qword ptr [rbp - 0x108]
    rsi = v3592;

    // 0x1421926c2: add rsi, rax
    rsi = v6698;

    // 0x1421926c8: add rsi, r9
    rsi = v6714;

    // 0x1421926db: mov r12, rbx
    r12 = v5971;

    // 0x1421926e5: pop rbp
    rbp = v2057;

    // 0x1401db77a: mov rbp, rsp
    rbp = v6763;

    // 0x1401db784: mov r11, r12
    r11 = v6748;

    // 0x1401db787: mov rax, qword ptr [r12]
    rax = v5973;

    // 0x1401db792: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1401db79a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1401db7a2: mov r8, qword ptr [r12 + 0x198]
    r8 = v6569;

    // 0x1401db809: mov rbx, r9
    rbx = v6900;

    // 0x1401db81d: mov rdi, rdx
    rdi = v6925;

    // 0x1401db830: mov rdi, rbx
    rdi = v6902;

    // 0x1401db833: or rdi, rsi
    rdi = v6862;

    // 0x1401db83d: add rcx, r9
    rcx = v6966;

    // 0x1401db840: mov rbx, r11
    rbx = v6785;

    // 0x1401db84a: mov r9, qword ptr [r11 + 8]
    r9 = v5685;

    // 0x1401db852: mov r9, qword ptr [r11 + 0x30]
    r9 = v5763;

    // 0x1401db862: mov r11, qword ptr [r11 + 0x50]
    r11 = v2054;

    // 0x1401db866: mov r9, qword ptr [rbx + 0x88]
    r9 = v2058;

    // 0x1401db871: mov r9, qword ptr [rbx + 0xe8]
    r9 = v6184;

    // 0x1401db88d: mov r14, qword ptr [rbx + 0xf8]
    r14 = v2053;

    // 0x1401db894: mov r9, qword ptr [rbx + 0x100]
    r9 = v2055;

    // 0x1401db8a2: mov r9, qword ptr [rbx + 0x120]
    r9 = v6222;

    // 0x1401db8b0: mov r15, qword ptr [rbx + 0x158]
    r15 = v6255;

    // 0x1401db8b7: mov r9, qword ptr [rbx + 0x170]
    r9 = v6368;

    // 0x1401db902: add rcx, r9
    rcx = v7164;

    // 0x1401db947: imul rdx, r12
    rdx = v7225;

    // 0x1401db963: add rax, rdx
    rax = v7250;

    // 0x1401db9bc: add rdx, rdi
    rdx = v7371;

    // 0x1401db9df: mov r9, r15
    r9 = v7103;

    // 0x1401db9e2: xor r9, rax
    r9 = t117;

    // 0x1401db9e5: imul r9, rax
    r9 = t118;

    // 0x1401db9e9: mov rcx, r9
    rcx = v7435;

    // 0x1401db9ec: shr rcx, 0x3c
    rcx = t119;

    // 0x1401db9f0: mov rdx, r9
    rdx = v7435;

    // 0x1401db9f3: shr rdx, 0x20
    rdx = t120;

    // 0x1401db9f7: shr rdx, cl
    rdx = t121;

    // 0x1401dba04: mov rbx, r15
    rbx = v7103;

    // 0x1401dba07: xor rbx, r10
    rbx = t122;

    // 0x1401dba0a: imul rbx, r10
    rbx = t123;

    // 0x1401dba0e: mov rcx, rbx
    rcx = v7475;

    // 0x1401dba11: shr rcx, 0x3c
    rcx = t124;

    // 0x1401dba15: mov rdi, rbx
    rdi = v7475;

    // 0x1401dba18: shr rdi, 0x20
    rdi = t125;

    // 0x1401dba1c: shr rdi, cl
    rdi = t126;

    // 0x1401dba1f: xor rdx, r9
    rdx = t127;

    // 0x1401dba22: imul rdx, rax
    rdx = t128;

    // 0x1401dba26: xor rdi, rbx
    rdi = t129;

    // 0x1401dba29: imul rdi, r10
    rdi = t130;

    // 0x1401dba2d: xor rdx, rdi
    rdx = t131;

    // 0x1401dba3a: add rsi, rdx
    rsi = t132;

    // 0x1401dba47: mov r9, r15
    r9 = v7103;

    // 0x1401dba4a: xor r9, rdx
    r9 = t133;

    // 0x1401dba4d: imul r9, rdx
    r9 = t134;

    // 0x1401dba51: mov rcx, r9
    rcx = v7554;

    // 0x1401dba54: shr rcx, 0x3c
    rcx = t135;

    // 0x1401dba58: mov r10, r9
    r10 = v7554;

    // 0x1401dba5b: shr r10, 0x20
    r10 = t136;

    // 0x1401dba5f: shr r10, cl
    r10 = t137;

    // 0x1401dba62: xor r10, r9
    r10 = t138;

    // 0x1401dba65: imul r10, rdx
    r10 = t139;

    // 0x1401dba69: xor r10, rdi
    r10 = t140;

    // 0x1401dba76: xor r9, r10
    r9 = t141;

    // 0x1401dba83: mov r10, r15
    r10 = v7103;

    // 0x1401dba8d: xor r10, rdx
    r10 = t142;

    // 0x1401dba90: imul r10, rdx
    r10 = t143;

    // 0x1401dba94: mov rcx, r10
    rcx = v7632;

    // 0x1401dba97: shr rcx, 0x3c
    rcx = t144;

    // 0x1401dba9b: mov rbx, r10
    rbx = v7632;

    // 0x1401dba9e: shr rbx, 0x20
    rbx = t145;

    // 0x1401dbaa2: shr rbx, cl
    rbx = t146;

    // 0x1401dbaa5: xor rbx, r10
    rbx = t147;

    // 0x1401dbaa8: imul rbx, rdx
    rbx = t148;

    // 0x1401dbaac: xor rbx, rdi
    rbx = t149;

    // 0x1401dbab9: xor rcx, rbx
    rcx = t150;

    // 0x1401dbabe: or rcx, r9
    rcx = t151;

    // 0x1401dbac1: sete dl
    rdx = t152;

    // 0x1401dbace: mov r10, r15
    r10 = v7103;

    // 0x1401dbad1: xor r10, r9
    r10 = t153;

    // 0x1401dbad4: imul r10, r9
    r10 = t154;

    // 0x1401dbad8: mov rcx, r10
    rcx = v7715;

    // 0x1401dbadb: shr rcx, 0x3c
    rcx = t155;

    // 0x1401dbadf: mov rbx, r10
    rbx = v7715;

    // 0x1401dbae2: shr rbx, 0x20
    rbx = t156;

    // 0x1401dbae6: shr rbx, cl
    rbx = t157;

    // 0x1401dbae9: xor rbx, r10
    rbx = t158;

    // 0x1401dbaec: imul rbx, r9
    rbx = t159;

    // 0x1401dbaf0: xor rbx, rdi
    rbx = t160;

    // 0x1401dbb05: sete al
    rax = t161;

    // 0x1401dbb08: and eax, edx
    rax = t162;

    // 0x1401dbb18: mov r9, r14
    r9 = v7075;

    // 0x1401dbb1b: xor r9, rdx
    r9 = t163;

    // 0x1401dbb1e: imul r9, rdx
    r9 = t164;

    // 0x1401dbb22: mov rcx, r9
    rcx = v7806;

    // 0x1401dbb25: shr rcx, 0x3c
    rcx = t165;

    // 0x1401dbb29: mov rdi, r9
    rdi = v7806;

    // 0x1401dbb2c: shr rdi, 0x20
    rdi = t166;

    // 0x1401dbb30: shr rdi, cl
    rdi = t167;

    // 0x1401dbb3d: mov rbx, r14
    rbx = v7075;

    // 0x1401dbb40: xor rbx, r10
    rbx = t168;

    // 0x1401dbb43: imul rbx, r10
    rbx = t169;

    // 0x1401dbb47: mov rcx, rbx
    rcx = v7846;

    // 0x1401dbb4a: shr rcx, 0x3c
    rcx = t170;

    // 0x1401dbb4e: mov r15, rbx
    r15 = v7846;

    // 0x1401dbb51: shr r15, 0x20
    r15 = t171;

    // 0x1401dbb55: shr r15, cl
    r15 = t172;

    // 0x1401dbb58: xor rdi, r9
    rdi = t173;

    // 0x1401dbb5b: imul rdi, rdx
    rdi = t174;

    // 0x1401dbb5f: xor r15, rbx
    r15 = t175;

    // 0x1401dbb62: imul r15, r10
    r15 = t176;

    // 0x1401dbb66: xor r15, rdi
    r15 = t177;

    // 0x1401dbb73: xor rdx, r15
    rdx = t178;

    // 0x1401dbb80: mov r10, r14
    r10 = v7075;

    // 0x1401dbb83: xor r10, r9
    r10 = t179;

    // 0x1401dbb86: imul r10, r9
    r10 = t180;

    // 0x1401dbb8a: mov rcx, r10
    rcx = v7924;

    // 0x1401dbb8d: shr rcx, 0x3c
    rcx = t181;

    // 0x1401dbb91: mov rbx, r10
    rbx = v7924;

    // 0x1401dbb94: shr rbx, 0x20
    rbx = t182;

    // 0x1401dbb98: shr rbx, cl
    rbx = t183;

    // 0x1401dbb9b: xor rbx, r10
    rbx = t184;

    // 0x1401dbb9e: imul rbx, r9
    rbx = t185;

    // 0x1401dbba2: xor rbx, rdi
    rbx = t186;

    // 0x1401dbbaf: xor rcx, rbx
    rcx = t187;

    // 0x1401dbbb2: imul rsi, rax
    rsi = t188;

    // 0x1401dbbca: sub r9, rsi
    r9 = t189;

    // 0x1401dbbcd: imul r9, rax
    r9 = v8006;

    // 0x1401dbbd1: or rcx, rdx
    rcx = t190;

    // 0x1401dbbd4: sete dl
    rdx = t191;

    // 0x1401dbbe1: mov rbx, r14
    rbx = v7075;

    // 0x1401dbbe4: mov rax, r14
    rax = v7075;

    // 0x1401dbbee: xor rbx, r10
    rbx = t192;

    // 0x1401dbbf1: imul rbx, r10
    rbx = t193;

    // 0x1401dbbf5: mov rcx, rbx
    rcx = v8051;

    // 0x1401dbbf8: shr rcx, 0x3c
    rcx = t194;

    // 0x1401dbbfc: mov r15, rbx
    r15 = v8051;

    // 0x1401dbbff: shr r15, 0x20
    r15 = t195;

    // 0x1401dbc03: shr r15, cl
    r15 = t196;

    // 0x1401dbc06: xor r15, rbx
    r15 = t197;

    // 0x1401dbc09: imul r15, r10
    r15 = t198;

    // 0x1401dbc0d: and r12b, dl
    r12 = t199;

    // 0x1401dbc10: xor r15, rdi
    r15 = t200;

    // 0x1401dbc22: sete dl
    rdx = t201;

    // 0x1401dbc25: mov r14, rdx
    r14 = v8122;

    // 0x1401dbc32: mov r10, rax
    r10 = v8031;

    // 0x1401dbc35: xor r10, rdx
    r10 = t202;

    // 0x1401dbc38: imul r10, rdx
    r10 = t203;

    // 0x1401dbc3c: mov rcx, r10
    rcx = v8137;

    // 0x1401dbc3f: shr rcx, 0x3c
    rcx = t204;

    // 0x1401dbc43: mov rbx, r10
    rbx = v8137;

    // 0x1401dbc46: shr rbx, 0x20
    rbx = t205;

    // 0x1401dbc4a: shr rbx, cl
    rbx = t206;

    // 0x1401dbc4d: movzx ecx, r12b
    rcx = t207;

    // 0x1401dbc51: and r14d, ecx
    r14 = t208;

    // 0x1401dbc58: xor rbx, r10
    rbx = t209;

    // 0x1401dbc5b: imul rbx, rdx
    rbx = t210;

    // 0x1401dbc5f: xor rbx, rdi
    rbx = t211;

    // 0x1401dbc69: add r9, rsi
    r9 = t212;

    // 0x1401dbc6c: mov rax, rbx
    rax = v8200;

    // 0x1401dbc6f: sub rax, r9
    rax = t213;

    // 0x1401dbc7c: add r12, rax
    r12 = t214;

    // 0x1401dbc7f: imul r12, r14
    r12 = t215;

    // 0x1401dbc83: add r12, r9
    r12 = t216;

    // 0x1401dbc90: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7036;

    // 0x1401dbc94: mov r9, rsi
    r9 = v8260;

    // 0x1401dbc97: xor r9, rax
    r9 = t217;

    // 0x1401dbc9a: imul r9, rax
    r9 = t218;

    // 0x1401dbc9e: mov rcx, r9
    rcx = v8271;

    // 0x1401dbca1: shr rcx, 0x3c
    rcx = t219;

    // 0x1401dbca5: mov rdi, r9
    rdi = v8271;

    // 0x1401dbca8: shr rdi, 0x20
    rdi = t220;

    // 0x1401dbcac: shr rdi, cl
    rdi = t221;

    // 0x1401dbcb9: mov rbx, rsi
    rbx = v8260;

    // 0x1401dbcbc: mov r15, rsi
    r15 = v8260;

    // 0x1401dbcbf: xor rbx, r10
    rbx = t222;

    // 0x1401dbcc2: imul rbx, r10
    rbx = t223;

    // 0x1401dbcc6: mov rcx, rbx
    rcx = v8313;

    // 0x1401dbcc9: shr rcx, 0x3c
    rcx = t224;

    // 0x1401dbccd: mov rsi, rbx
    rsi = v8313;

    // 0x1401dbcd0: shr rsi, 0x20
    rsi = t225;

    // 0x1401dbcd4: shr rsi, cl
    rsi = t226;

    // 0x1401dbcd7: xor rdi, r9
    rdi = t227;

    // 0x1401dbcda: imul rdi, rax
    rdi = t228;

    // 0x1401dbcde: xor rsi, rbx
    rsi = t229;

    // 0x1401dbce1: imul rsi, r10
    rsi = t230;

    // 0x1401dbce5: xor rdi, rsi
    rdi = t231;

    // 0x1401dbcf2: xor rax, rdi
    rax = t232;

    // 0x1401dbcff: mov r9, r15
    r9 = v8304;

    // 0x1401dbd02: xor r9, rdi
    r9 = t233;

    // 0x1401dbd05: imul r9, rdi
    r9 = t234;

    // 0x1401dbd09: mov rcx, r9
    rcx = v8391;

    // 0x1401dbd0c: shr rcx, 0x3c
    rcx = t235;

    // 0x1401dbd10: mov r10, r9
    r10 = v8391;

    // 0x1401dbd13: shr r10, 0x20
    r10 = t236;

    // 0x1401dbd17: shr r10, cl
    r10 = t237;

    // 0x1401dbd1a: xor r10, r9
    r10 = t238;

    // 0x1401dbd1d: imul r10, rdi
    r10 = t239;

    // 0x1401dbd21: xor r10, rsi
    r10 = t240;

    // 0x1401dbd2e: xor rdi, r10
    rdi = t241;

    // 0x1401dbd3b: mov r10, r15
    r10 = v8304;

    // 0x1401dbd3e: mov rdx, r15
    rdx = v8304;

    // 0x1401dbd41: xor r10, r9
    r10 = t242;

    // 0x1401dbd44: imul r10, r9
    r10 = t243;

    // 0x1401dbd48: mov rcx, r10
    rcx = v8460;

    // 0x1401dbd4b: shr rcx, 0x3c
    rcx = t244;

    // 0x1401dbd4f: mov rbx, r10
    rbx = v8460;

    // 0x1401dbd52: shr rbx, 0x20
    rbx = t245;

    // 0x1401dbd56: shr rbx, cl
    rbx = t246;

    // 0x1401dbd59: or rdi, rax
    rdi = t247;

    // 0x1401dbd5c: xor rbx, r10
    rbx = t248;

    // 0x1401dbd5f: imul rbx, r9
    rbx = t249;

    // 0x1401dbd63: xor rbx, rsi
    rbx = t250;

    // 0x1401dbd70: xor rax, rbx
    rax = t251;

    // 0x1401dbd73: mov r9, qword ptr [rbp - 0x18]
    r9 = v6862;

    // 0x1401dbd7a: mov r13, r8
    r13 = v6804;

    // 0x1401dbd8e: sub r15, r12
    r15 = t252;

    // 0x1401dbd9c: or rax, rdi
    rax = t253;

    // 0x1401dbda4: sete al
    rax = t254;

    // 0x1401dbdaa: mov r8, rax
    r8 = v8585;

    // 0x1401dbdbb: mov rdi, rdx
    rdi = v8451;

    // 0x1401dbdbe: xor rdi, rax
    rdi = t255;

    // 0x1401dbdc1: imul rdi, rax
    rdi = t256;

    // 0x1401dbdc5: mov rcx, rdi
    rcx = v8616;

    // 0x1401dbdc8: shr rcx, 0x3c
    rcx = t257;

    // 0x1401dbdcc: mov r10, rdi
    r10 = v8616;

    // 0x1401dbdcf: shr r10, 0x20
    r10 = t258;

    // 0x1401dbdd3: shr r10, cl
    r10 = t259;

    // 0x1401dbdd6: xor r10, rdi
    r10 = t260;

    // 0x1401dbdd9: imul r10, rax
    r10 = t261;

    // 0x1401dbddd: xor r10, rsi
    r10 = t262;

    // 0x1401dbde0: sub r10, r12
    r10 = t263;

    // 0x1401dbde3: sub r10, r15
    r10 = v8663;

    // 0x1401dbdf0: add r14, r10
    r14 = t264;

    // 0x1401dbdfd: mov rsi, r11
    rsi = v7034;

    // 0x1401dbe00: xor rsi, rax
    rsi = t265;

    // 0x1401dbe03: imul rsi, rax
    rsi = t266;

    // 0x1401dbe07: mov rcx, rsi
    rcx = v8700;

    // 0x1401dbe0a: shr rcx, 0x3c
    rcx = t267;

    // 0x1401dbe0e: mov rdx, rsi
    rdx = v8700;

    // 0x1401dbe11: shr rdx, 0x20
    rdx = t268;

    // 0x1401dbe15: shr rdx, cl
    rdx = t269;

    // 0x1401dbe18: xor rdx, rsi
    rdx = t270;

    // 0x1401dbe25: mov rbx, r11
    rbx = v7034;

    // 0x1401dbe28: xor rbx, r10
    rbx = t271;

    // 0x1401dbe2b: imul rbx, r10
    rbx = t272;

    // 0x1401dbe2f: mov rcx, rbx
    rcx = v8747;

    // 0x1401dbe32: shr rcx, 0x3c
    rcx = t273;

    // 0x1401dbe36: mov rsi, rbx
    rsi = v8747;

    // 0x1401dbe39: shr rsi, 0x20
    rsi = t274;

    // 0x1401dbe3d: shr rsi, cl
    rsi = t275;

    // 0x1401dbe40: imul rdx, rax
    rdx = t276;

    // 0x1401dbe44: xor rsi, rbx
    rsi = t277;

    // 0x1401dbe47: imul rsi, r10
    rsi = t278;

    // 0x1401dbe4b: xor rsi, rdx
    rsi = t279;

    // 0x1401dbe58: mov r10, r11
    r10 = v7034;

    // 0x1401dbe5b: xor r10, rax
    r10 = t280;

    // 0x1401dbe5e: imul r10, rax
    r10 = t281;

    // 0x1401dbe62: mov rcx, r10
    rcx = v8809;

    // 0x1401dbe65: shr rcx, 0x3c
    rcx = t282;

    // 0x1401dbe69: mov rbx, r10
    rbx = v8809;

    // 0x1401dbe6c: shr rbx, 0x20
    rbx = t283;

    // 0x1401dbe70: shr rbx, cl
    rbx = t284;

    // 0x1401dbe7d: xor rcx, rsi
    rcx = t285;

    // 0x1401dbe80: xor rbx, r10
    rbx = t286;

    // 0x1401dbe83: imul rbx, rax
    rbx = t287;

    // 0x1401dbe87: xor rbx, rdx
    rbx = t288;

    // 0x1401dbe94: xor rsi, rbx
    rsi = t289;

    // 0x1401dbe97: or rsi, rcx
    rsi = t290;

    // 0x1401dbea4: mov r10, r11
    r10 = v7034;

    // 0x1401dbea7: xor r10, rax
    r10 = t291;

    // 0x1401dbeaa: imul r10, rax
    r10 = t292;

    // 0x1401dbeae: mov rcx, r10
    rcx = v8892;

    // 0x1401dbeb1: shr rcx, 0x3c
    rcx = t293;

    // 0x1401dbeb5: mov rbx, r10
    rbx = v8892;

    // 0x1401dbeb8: shr rbx, 0x20
    rbx = t294;

    // 0x1401dbebc: shr rbx, cl
    rbx = t295;

    // 0x1401dbebf: xor rbx, r10
    rbx = t296;

    // 0x1401dbec2: imul rbx, rax
    rbx = t297;

    // 0x1401dbec6: xor rbx, rdx
    rbx = t298;

    // 0x1401dbed3: xor rcx, rbx
    rcx = t299;

    // 0x1401dbeda: mov r8, qword ptr [rbp - 0x20]
    r8 = v7312;

    // 0x1401dbee8: add r10, r12
    r10 = v8250;

    // 0x1401dbef5: sub rdi, r10
    rdi = t300;

    // 0x1401dbf05: or rcx, rsi
    rcx = t301;

    // 0x1401dbf08: sete al
    rax = t302;

    // 0x1401dbf0b: mov r13, rax
    r13 = v9014;

    // 0x1401dbf18: mov rsi, r11
    rsi = v7034;

    // 0x1401dbf1b: xor rsi, r9
    rsi = t303;

    // 0x1401dbf1e: imul rsi, r9
    rsi = t304;

    // 0x1401dbf22: mov rax, rsi
    rax = v9029;

    // 0x1401dbf25: shr rax, 0x3c
    rax = t305;

    // 0x1401dbf29: mov r11, rsi
    r11 = v9029;

    // 0x1401dbf2c: shr r11, 0x20
    r11 = t306;

    // 0x1401dbf30: mov ecx, eax
    rcx = t307;

    // 0x1401dbf32: shr r11, cl
    r11 = t308;

    // 0x1401dbf38: xor r11, rsi
    r11 = t309;

    // 0x1401dbf3b: imul r11, r9
    r11 = t310;

    // 0x1401dbf3f: xor r11, rdx
    r11 = t311;

    // 0x1401dbf49: sub r11, r12
    r11 = t312;

    // 0x1401dbf4c: sub r11, r15
    r11 = v9097;

    // 0x1401dbf4f: sub r11, r14
    r11 = v9105;

    // 0x1401dbf52: sub r11, rdi
    r11 = v9113;

    // 0x1401dbf5f: add rdx, r11
    rdx = t313;

    // 0x1401dbf62: add r10, qword ptr [rbp - 0x88]
    r10 = t314;

    // 0x1401dbf69: add r10, rdi
    r10 = v9139;

    // 0x1401dbf76: add rax, r10
    rax = t315;

    // 0x1401dbf7d: mov rcx, r13
    rcx = v9061;

    // 0x1401dbf84: add rax, rdx
    rax = v9157;

    // 0x1401dbf8b: mov r9, qword ptr [rbp - 0x38]
    r9 = v8557;

    // 0x1401dbf8f: mov rax, r9
    rax = v9201;

    // 0x1401dbf92: or rax, rbx
    rax = v8983;

    // 0x1401dbf95: mov r11, qword ptr [rbp - 0x68]
    r11 = v8585;

    // 0x1401dbf99: mov r15, r11
    r15 = v9212;

    // 0x1401dbf9c: or r15, rax
    r15 = v9205;

    // 0x1401dbf9f: or rcx, r11
    rcx = v9212;

    // 0x1401dbfa2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7986;

    // 0x1401dbfa6: or rax, rbx
    rax = v9230;

    // 0x1401dbfa9: mov r12, qword ptr [rbp - 0x48]
    r12 = v8171;

    // 0x1401dbfad: or rax, r12
    rax = t316;

    // 0x1401dbfb0: or rax, rcx
    rax = v9241;

    // 0x1401dbfb3: mov r10, qword ptr [rbp - 0x78]
    r10 = v7777;

    // 0x1401dbfb7: or rax, r10
    rax = t317;

    // 0x1401dbfc4: imul rcx, rax
    rcx = t318;

    // 0x1401dbfd2: add rdx, rcx
    rdx = t319;

    // 0x1401dbfd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6804;

    // 0x1401dbfe3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7120;

    // 0x1401dbff4: mov r8, qword ptr [rbp - 0x30]
    r8 = v6995;

    // 0x1401dbff8: imul r14, r8
    r14 = t320;

    // 0x1401dbffc: sub r8, rsi
    r8 = v9312;

    // 0x1401dc009: mov r13, qword ptr [rbp - 8]
    r13 = v6900;

    // 0x1401dc00d: or r13, rax
    r13 = v9328;

    // 0x1401dc014: or r13, r12
    r13 = v9239;

    // 0x1401dc017: mov rax, r13
    rax = v9366;

    // 0x1401dc01a: imul rax, r8
    rax = t321;

    // 0x1401dc01e: add rsi, rax
    rsi = v9375;

    // 0x1401dc021: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7021;

    // 0x1401dc025: imul rdx, rdi
    rdx = t322;

    // 0x1401dc02d: sub rdi, rsi
    rdi = t323;

    // 0x1401dc034: add rax, rdi
    rax = v9375;

    // 0x1401dc037: sub r8, rax
    r8 = t324;

    // 0x1401dc03a: sub r14, rsi
    r14 = t325;

    // 0x1401dc03d: lea rax, [rsi + rdi]
    rax = v9379;

    // 0x1401dc041: sub r14, rdi
    r14 = v9432;

    // 0x1401dc044: or r11, qword ptr [rbp - 0x18]
    r11 = v8983;

    // 0x1401dc050: add rax, r8
    rax = v9440;

    // 0x1401dc053: sub r14, r8
    r14 = v9442;

    // 0x1401dc056: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9061;

    // 0x1401dc05e: add r14, rax
    r14 = v9472;

    // 0x1401dc06f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7008;

    // 0x1401dc073: imul rsi, rcx
    rsi = t326;

    // 0x1401dc077: mov r8, r10
    r8 = v9255;

    // 0x1401dc07a: imul r8, rcx
    r8 = t327;

    // 0x1401dc088: mov rax, r8
    rax = v9514;

    // 0x1401dc08b: imul rax, r10
    rax = t328;

    // 0x1401dc08f: add rax, rsi
    rax = t329;

    // 0x1401dc096: imul rsi, rcx
    rsi = t330;

    // 0x1401dc09a: add rsi, qword ptr [rbp - 0x98]
    rsi = t331;

    // 0x1401dc0a1: imul r8, rdx
    r8 = t332;

    // 0x1401dc0a5: mov rdx, r12
    rdx = v9239;

    // 0x1401dc0a8: or rdx, rbx
    rdx = t333;

    // 0x1401dc0ab: mov r11, rbx
    r11 = v9230;

    // 0x1401dc0ae: add rsi, r8
    rsi = t334;

    // 0x1401dc0b1: imul rsi, rdx
    rsi = t335;

    // 0x1401dc0b5: imul rcx, r10
    rcx = t336;

    // 0x1401dc0b9: add rcx, r8
    rcx = t337;

    // 0x1401dc0bc: add rax, rsi
    rax = t338;

    // 0x1401dc0bf: sub rcx, rsi
    rcx = t339;

    // 0x1401dc0c2: mov rdx, r15
    rdx = v9216;

    // 0x1401dc0c5: or rdx, rdi
    rdx = v9488;

    // 0x1401dc0c8: mov r10, rdi
    r10 = v9488;

    // 0x1401dc0cf: add rcx, rax
    rcx = v9587;

    // 0x1401dc0d6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7120;

    // 0x1401dc0da: mov rax, rdx
    rax = v9637;

    // 0x1401dc0dd: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7103;

    // 0x1401dc0e4: or rax, rbx
    rax = v9641;

    // 0x1401dc0e7: lea r8, [rdx + rbx]
    r8 = v9641;

    // 0x1401dc0eb: mov r9, r8
    r9 = v9650;

    // 0x1401dc0fb: mov rax, qword ptr [rbp - 0x40]
    rax = v7036;

    // 0x1401dc0ff: imul r12, rax
    r12 = t340;

    // 0x1401dc107: add r12, rax
    r12 = v9664;

    // 0x1401dc114: mov rsi, rdx
    rsi = v9637;

    // 0x1401dc11a: and r9, rdi
    r9 = t341;

    // 0x1401dc11d: mov rax, rbx
    rax = v9641;

    // 0x1401dc120: shr rax, 0x2a
    rax = t342;

    // 0x1401dc12a: or ecx, eax
    rcx = t343;

    // 0x1401dc12f: adc edx, eax
    rdx = t344;

    // 0x1401dc137: sbb edx, ecx
    rdx = t345;

    // 0x1401dc139: shl rdx, 0x2a
    rdx = t346;

    // 0x1401dc13d: or rdx, r8
    rdx = v9767;

    // 0x1401dc140: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7049;

    // 0x1401dc147: sub rcx, rdx
    rcx = t347;

    // 0x1401dc14a: mov rax, qword ptr [rbp - 8]
    rax = v9348;

    // 0x1401dc14e: or rax, qword ptr [rbp - 0x38]
    rax = v8557;

    // 0x1401dc152: or rax, r10
    rax = v9612;

    // 0x1401dc155: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9450;

    // 0x1401dc159: or rax, rsi
    rax = v9807;

    // 0x1401dc15c: mov r9, qword ptr [rbp - 0x48]
    r9 = v8171;

    // 0x1401dc160: or rax, r9
    rax = v9816;

    // 0x1401dc163: imul rax, rcx
    rax = t348;

    // 0x1401dc167: add rax, rdx
    rax = t349;

    // 0x1401dc16e: mov rax, qword ptr [rbp - 0x58]
    rax = v6832;

    // 0x1401dc172: or rax, qword ptr [rbp - 0x28]
    rax = v9848;

    // 0x1401dc176: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7062;

    // 0x1401dc17d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7077;

    // 0x1401dc184: sub rdx, rcx
    rdx = v9859;

    // 0x1401dc187: or rax, r10
    rax = v9850;

    // 0x1401dc18a: or rax, rsi
    rax = v9869;

    // 0x1401dc18d: imul rax, rdx
    rax = v9861;

    // 0x1401dc191: add rax, rcx
    rax = v9883;

    // 0x1401dc198: mov rax, r11
    rax = v9561;

    // 0x1401dc19b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7090;

    // 0x1401dc1a2: imul rax, rsi
    rax = v9908;

    // 0x1401dc1b0: imul rdx, rax
    rdx = t350;

    // 0x1401dc1be: imul rcx, rax
    rcx = t351;

    // 0x1401dc1c2: add rdx, rsi
    rdx = t352;

    // 0x1401dc1cf: imul rax, rsi
    rax = t353;

    // 0x1401dc1d3: add rax, rcx
    rax = t354;

    // 0x1401dc1d6: imul rax, r9
    rax = t355;

    // 0x1401dc1da: add rdx, rax
    rdx = t356;

    // 0x1401dc1dd: sub rcx, rax
    rcx = t357;

    // 0x1401dc1ea: imul r11, rsi
    r11 = t358;

    // 0x1401dc1f2: add r11, rcx
    r11 = t359;

    // 0x1401dc1f5: add rdx, r15
    rdx = v9952;

    // 0x1401dc1f8: sub r11, r15
    r11 = v9978;

    // 0x1401dc1ff: add r11, rdx
    r11 = v9986;

    // 0x1401dc20c: imul r15, rbx
    r15 = t360;

    // 0x1401dc214: add r15, rbx
    r15 = v9641;

    // 0x1401dc221: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7036;

    // 0x1401dc225: mov rcx, rsi
    rcx = v10034;

    // 0x1401dc228: and rcx, rdx
    rcx = t361;

    // 0x1401dc22b: add rcx, rcx
    rcx = t362;

    // 0x1401dc22e: add rdx, rsi
    rdx = t363;

    // 0x1401dc231: mov rax, rdx
    rax = v10053;

    // 0x1401dc234: sub rdx, rcx
    rdx = t364;

    // 0x1401dc237: mov rcx, rsi
    rcx = v10034;

    // 0x1401dc23a: and rcx, rdi
    rcx = t365;

    // 0x1401dc23d: and rax, rdi
    rax = t366;

    // 0x1401dc240: and rdx, rdi
    rdx = t367;

    // 0x1401dc243: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7105;

    // 0x1401dc24a: mov r10, r9
    r10 = v10094;

    // 0x1401dc24d: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7193;

    // 0x1401dc254: sub r10, rbx
    r10 = v10096;

    // 0x1401dc257: imul r13, r10
    r13 = t368;

    // 0x1401dc25b: mov r8, rsi
    r8 = v10034;

    // 0x1401dc25e: shr r8, 0x2a
    r8 = t369;

    // 0x1401dc262: shr rsi, 0x29
    rsi = t370;

    // 0x1401dc266: and esi, 0x327f9e
    rsi = t371;

    // 0x1401dc26c: mov rdi, rsi
    rdi = v10129;

    // 0x1401dc274: seta sil
    rsi = t372;

    // 0x1401dc278: or esi, edi
    rsi = t373;

    // 0x1401dc27d: mov rax, qword ptr [rbp - 0x20]
    rax = v9182;

    // 0x1401dc281: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6785;

    // 0x1401dc28f: mov rax, qword ptr [rbp - 0x50]
    rax = v9618;

    // 0x1401dc297: mov rax, qword ptr [rbp - 0x30]
    rax = v9389;

    // 0x1401dc2a6: mov rax, qword ptr [rbp - 8]
    rax = v9829;

    // 0x1401dc2b1: mov rax, qword ptr [rbp - 0x58]
    rax = v9887;

    // 0x1401dc2c3: adc r8d, 0
    r8 = t374;

    // 0x1401dc2ce: mov r12, rcx
    r12 = v10173;

    // 0x1401dc2d1: sub r8d, esi
    r8 = t375;

    // 0x1401dc2d4: add r8d, 0x193fcf
    r8 = t376;

    // 0x1401dc2db: shl r8, 0x2a
    r8 = t377;

    // 0x1401dc2df: add rbx, r13
    rbx = v10108;

    // 0x1401dc2e2: sub rdx, rbx
    rdx = t378;

    // 0x1401dc2e5: add rdx, r8
    rdx = t379;

    // 0x1401dc2e8: mov r8, qword ptr [rbp - 0x38]
    r8 = v8557;

    // 0x1401dc2f0: add r13, rdx
    r13 = v10108;

    // 0x1401dc2f3: sub r10, r13
    r10 = t380;

    // 0x1401dc305: imul rax, r9
    rax = t381;

    // 0x1401dc309: sub rax, rbx
    rax = t382;

    // 0x1401dc30c: sub rax, rdx
    rax = v10374;

    // 0x1401dc30f: add rdx, rbx
    rdx = v10318;

    // 0x1401dc312: sub rax, r10
    rax = v10382;

    // 0x1401dc315: add rdx, r10
    rdx = v10390;

    // 0x1401dc318: mov r11, qword ptr [rbp - 0x60]
    r11 = v9061;

    // 0x1401dc320: add rdx, rax
    rdx = v10406;

    // 0x1401dc334: add rax, qword ptr [rbp - 0xa8]
    rax = t383;

    // 0x1401dc33b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8171;

    // 0x1401dc33f: imul rax, rdi
    rax = t384;

    // 0x1401dc34d: sub rcx, rax
    rcx = t385;

    // 0x1401dc350: mov r10, qword ptr [rbp - 0x18]
    r10 = v8983;

    // 0x1401dc358: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9079;

    // 0x1401dc35f: sub rdx, rax
    rdx = t386;

    // 0x1401dc362: sub rdx, rcx
    rdx = v10473;

    // 0x1401dc365: mov rsi, rdx
    rsi = v10481;

    // 0x1401dc372: add rdx, rsi
    rdx = t387;

    // 0x1401dc375: add rax, qword ptr [rbp - 0x88]
    rax = t388;

    // 0x1401dc37c: add rax, rcx
    rax = v10501;

    // 0x1401dc389: add rcx, rax
    rcx = t389;

    // 0x1401dc390: add rcx, rdx
    rcx = v10519;

    // 0x1401dc3a5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7777;

    // 0x1401dc3a9: imul rax, rcx
    rax = t390;

    // 0x1401dc3b7: imul rdx, rcx
    rdx = t391;

    // 0x1401dc3c5: add rcx, rdx
    rcx = t392;

    // 0x1401dc3c8: imul rcx, qword ptr [rbp - 0x70]
    rcx = v10566;

    // 0x1401dc3cd: sub rdx, rcx
    rdx = t393;

    // 0x1401dc3da: add rsi, rdx
    rsi = t394;

    // 0x1401dc3dd: imul rsi, rdi
    rsi = t395;

    // 0x1401dc3e1: sub rdx, rsi
    rdx = t396;

    // 0x1401dc3ee: add rdi, rdx
    rdi = t397;

    // 0x1401dc3f5: sub rdx, rdi
    rdx = v10600;

    // 0x1401dc402: add r8, rdx
    r8 = t398;

    // 0x1401dc40a: sub rdx, r8
    rdx = v10622;

    // 0x1401dc417: add r9, rdx
    r9 = t399;

    // 0x1401dc41e: sub rdx, r9
    rdx = v10644;

    // 0x1401dc42b: add r10, rdx
    r10 = t400;

    // 0x1401dc432: add rax, qword ptr [rbp - 0xe8]
    rax = t401;

    // 0x1401dc439: add rax, rcx
    rax = t402;

    // 0x1401dc43c: add rax, rsi
    rax = t403;

    // 0x1401dc43f: add rax, rdi
    rax = v10704;

    // 0x1401dc442: add rax, r8
    rax = v10712;

    // 0x1401dc445: add rax, r9
    rax = v10720;

    // 0x1401dc448: add rax, r10
    rax = v10728;

    // 0x1401dc455: add rcx, rax
    rcx = t404;

    // 0x1401dc458: add rcx, qword ptr [rbp - 0x20]
    rcx = t405;

    // 0x1401dc463: pop rbp
    rbp = v6758;

    // 0x1404722c3: mov rsp, r12
    rsp = v10291;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9494;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10197;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10210;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9674;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10234;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10247;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10006;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10024;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10420;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10794;

    // 0x14014ff7b: mov rax, rcx
    rax = v10788;

    // 0x14014ff88: mov r10, rsi
    r10 = v10922;

    // 0x14014ff8b: imul r10, r8
    r10 = t406;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10930;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t407;

    // 0x14014ff96: mov rcx, r10
    rcx = v10930;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t408;

    // 0x14014ff9d: shr rbx, cl
    rbx = t409;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10844;

    // 0x14014ffa3: xor rbx, r10
    rbx = t410;

    // 0x14014ffa6: imul rbx, r8
    rbx = t411;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t412;

    // 0x14014ffad: shl rax, 0x30
    rax = t413;

    // 0x14014ffb1: or rax, r9
    rax = t414;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t415;

    // 0x14014ffc9: neg rcx
    rcx = t416;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t417;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t418;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t419;

    // 0x14014fff8: imul rdx, rbx
    rdx = t420;

    // 0x140150003: sub r9, rdx
    r9 = t421;

    // 0x140150006: mov rdx, rax
    rdx = v10986;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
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
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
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
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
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
    *(uint8_t*)0x7fff001feecf = t443;
    *(uint8_t*)0x7fff001feece = t444;
    *(uint8_t*)0x7fff001feecd = t445;
    *(uint8_t*)0x7fff001feecc = t446;
    *(uint8_t*)0x7fff001feecb = t447;
    *(uint8_t*)0x7fff001feeca = t448;
    *(uint8_t*)0x7fff001feec9 = t449;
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
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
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
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t464;
    *(uint8_t*)0x7fff001fef3e = t465;
    *(uint8_t*)0x7fff001fef3d = t466;
    *(uint8_t*)0x7fff001fef3c = t467;
    *(uint8_t*)0x7fff001fef3b = t468;
    *(uint8_t*)0x7fff001fef3a = t469;
    *(uint8_t*)0x7fff001fef39 = t470;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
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
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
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
    *(uint8_t*)0x7fff001fef97 = t485;
    *(uint8_t*)0x7fff001fef96 = t486;
    *(uint8_t*)0x7fff001fef95 = t487;
    *(uint8_t*)0x7fff001fef94 = t488;
    *(uint8_t*)0x7fff001fef93 = t489;
    *(uint8_t*)0x7fff001fef92 = t490;
    *(uint8_t*)0x7fff001fef91 = t491;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t492;
    *(uint8_t*)0x7fff001fef9e = t493;
    *(uint8_t*)0x7fff001fef9d = t494;
    *(uint8_t*)0x7fff001fef9c = t495;
    *(uint8_t*)0x7fff001fef9b = t496;
    *(uint8_t*)0x7fff001fef9a = t497;
    *(uint8_t*)0x7fff001fef99 = t498;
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
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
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

    // 0x14042f3e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402271fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022720f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142191a3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t478;
    *(uint8_t*)0x7fff001fee36 = t479;
    *(uint8_t*)0x7fff001fee35 = t480;
    *(uint8_t*)0x7fff001fee34 = t481;
    *(uint8_t*)0x7fff001fee33 = t482;
    *(uint8_t*)0x7fff001fee32 = t483;
    *(uint8_t*)0x7fff001fee31 = t484;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142191a57: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x142191a74: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16322db84ce5561b;

    // 0x142191a7a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x142191a8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16322db84ce5561c;

    // 0x142191a9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x405bbfed9d82dc96;

    // 0x142191ab7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x405bbfed9d82dc95;

    // 0x142191ac2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2890;

    // 0x142191af5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x142191aff: mov edi, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x142191b02: and edi, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x142191b05: add edi, edi
    *(bytes<0>*)<sym> = t508;

    // 0x142191b07: mov ebx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x142191b0a: sub ebx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142191b0c: add ebx, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x142191b18: or ebx, 3
    *(bytes<0>*)<sym> = t511;

    // 0x142191b1b: neg edi
    *(bytes<0>*)<sym> = t512;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    *(bytes<0>*)<sym> = t513;

    // 0x142191b21: add r13d, 0x43235a8
    *(bytes<0>*)<sym> = t514;

    // 0x142191b2b: sub r13d, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x142191b34: mov ebx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x142191b37: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t516;
    *(uint8_t*)0x7fff001fed46 = t517;
    *(uint8_t*)0x7fff001fed45 = t518;
    *(uint8_t*)0x7fff001fed44 = t519;
    *(uint8_t*)0x7fff001fed43 = t520;
    *(uint8_t*)0x7fff001fed42 = t521;
    *(uint8_t*)0x7fff001fed41 = t522;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142191b3e: and ebx, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x142191b44: and edi, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x142191b47: and r9d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x142191b4a: and r13d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x142191b55: cmp edi, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x142191b5b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t528;
    *(uint8_t*)0x7fff001fed4e = t529;
    *(uint8_t*)0x7fff001fed4d = t530;
    *(uint8_t*)0x7fff001fed4c = t531;
    *(uint8_t*)0x7fff001fed4b = t532;
    *(uint8_t*)0x7fff001fed4a = t533;
    *(uint8_t*)0x7fff001fed49 = t534;
    *(uint64_t*)0x7fff001fed48 = v3087;

    // 0x142191b68: cmp r13d, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x142191b6f: mov r9d, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x142191b72: sub r9d, edi
    *(bytes<0>*)<sym> = t537;

    // 0x142191b86: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t538;
    *(uint8_t*)0x7fff001fed56 = t539;
    *(uint8_t*)0x7fff001fed55 = t540;
    *(uint8_t*)0x7fff001fed54 = t541;
    *(uint8_t*)0x7fff001fed53 = t542;
    *(uint8_t*)0x7fff001fed52 = t543;
    *(uint8_t*)0x7fff001fed51 = t544;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x142191b8d: and r10d, 3
    *(bytes<0>*)<sym> = t545;

    // 0x142191b91: add r15d, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x142191b94: and r15d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x142191b97: cmp r15d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x142191b9d: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = t549;
    *(uint8_t*)0x7fff001fedea = t550;
    *(uint8_t*)0x7fff001fede9 = t551;
    *(uint32_t*)0x7fff001fede8 = v3224;

    // 0x142191ba1: adc r10d, 0
    *(bytes<0>*)<sym> = t552;

    // 0x142191ba9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t553;
    *(uint8_t*)0x7fff001fed5e = t554;
    *(uint8_t*)0x7fff001fed5d = t555;
    *(uint8_t*)0x7fff001fed5c = t556;
    *(uint8_t*)0x7fff001fed5b = t557;
    *(uint8_t*)0x7fff001fed5a = t558;
    *(uint8_t*)0x7fff001fed59 = t559;
    *(uint64_t*)0x7fff001fed58 = v3258;

    // 0x142191bb0: mov ebx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x142191bb3: and ebx, 4
    *(bytes<0>*)<sym> = t561;

    // 0x142191bb9: sub r11d, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x142191bbf: cmp r14d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x142191bc6: sub r11d, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x142191bc9: mov dword ptr [rbp - 0x44], r15d
    *(uint8_t*)0x7fff001fedec = t565;
    *(uint32_t*)0x7fff001fedec = t566;

    // 0x142191bcd: add r8d, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x142191bd0: add r8d, 2
    *(bytes<0>*)<sym> = t568;

    // 0x142191bd4: add r11d, 2
    *(bytes<0>*)<sym> = t569;

    // 0x142191bd8: cmp r9d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x142191bdf: sub ebx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x142191be2: add ebx, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x142191be5: sub ebx, edi
    *(bytes<0>*)<sym> = t573;

    // 0x142191be7: cmp ebx, 2
    *(bytes<0>*)<sym> = t574;

    // 0x142191bf3: cmp r8d, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x142191bfd: movzx edi, dil
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x142191c15: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t578;
    *(uint8_t*)0x7fff001fee16 = t579;
    *(uint8_t*)0x7fff001fee15 = t580;
    *(uint8_t*)0x7fff001fee14 = t581;
    *(uint8_t*)0x7fff001fee13 = t582;
    *(uint8_t*)0x7fff001fee12 = t583;
    *(uint8_t*)0x7fff001fee11 = t584;
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x142191c44: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x142191c8a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3592;

    // 0x142191ca1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3615;

    // 0x142191d55: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t585;
    *(uint8_t*)0x7fff001fedfe = t586;
    *(uint8_t*)0x7fff001fedfd = t587;
    *(uint8_t*)0x7fff001fedfc = t588;
    *(uint8_t*)0x7fff001fedfb = t589;
    *(uint8_t*)0x7fff001fedfa = t590;
    *(uint8_t*)0x7fff001fedf9 = t591;
    *(uint64_t*)0x7fff001fedf8 = v3830;

    // 0x142191d59: mov esi, eax
    *(bytes<0>*)<sym> = t592;

    // 0x142191d5b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t593;
    *(uint8_t*)0x7fff001fed76 = t594;
    *(uint8_t*)0x7fff001fed75 = t595;
    *(uint8_t*)0x7fff001fed74 = t596;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v3844;

    // 0x142191d78: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t597;
    *(uint8_t*)0x7fff001fed6e = t598;
    *(uint8_t*)0x7fff001fed6d = t599;
    *(uint8_t*)0x7fff001fed6c = t600;
    *(uint8_t*)0x7fff001fed6b = t601;
    *(uint8_t*)0x7fff001fed6a = t602;
    *(uint8_t*)0x7fff001fed69 = t603;
    *(uint64_t*)0x7fff001fed68 = v3863;

    // 0x142191d82: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0xf4;
    *(uint8_t*)0x7fff001fed3d = 0x6;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0x2f;
    *(uint8_t*)0x7fff001fed39 = 0x58;
    *(uint64_t*)0x7fff001fed38 = v3882;

    // 0x142191dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc9fff96702ad84f;

    // 0x142191de4: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3998;

    // 0x142191dfb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8a95bf2cc01ea068;

    // 0x142191eae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4228;

    // 0x142191f07: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf101c2a25e216c3f;

    // 0x142191f38: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x142191f46: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4424;

    // 0x142192028: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4688;

    // 0x14219205b: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142192066: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4765;

    // 0x14219206f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t604;
    *(uint8_t*)0x7fff001fedbe = t605;
    *(uint8_t*)0x7fff001fedbd = t606;
    *(uint8_t*)0x7fff001fedbc = t607;
    *(uint8_t*)0x7fff001fedbb = t608;
    *(uint8_t*)0x7fff001fedba = t609;
    *(uint8_t*)0x7fff001fedb9 = t610;
    *(uint64_t*)0x7fff001fedb8 = v4778;

    // 0x142192078: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t611;
    *(uint8_t*)0x7fff001fedb6 = t612;
    *(uint8_t*)0x7fff001fedb5 = t613;
    *(uint8_t*)0x7fff001fedb4 = t614;
    *(uint8_t*)0x7fff001fedb3 = t615;
    *(uint8_t*)0x7fff001fedb2 = t616;
    *(uint8_t*)0x7fff001fedb1 = t617;
    *(uint64_t*)0x7fff001fedb0 = v4791;

    // 0x142192084: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t618;
    *(uint8_t*)0x7fff001feda6 = t619;
    *(uint8_t*)0x7fff001feda5 = t620;
    *(uint8_t*)0x7fff001feda4 = t621;
    *(uint8_t*)0x7fff001feda3 = t622;
    *(uint8_t*)0x7fff001feda2 = t623;
    *(uint8_t*)0x7fff001feda1 = t624;
    *(uint64_t*)0x7fff001feda0 = v4804;

    // 0x142192093: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t625;
    *(uint8_t*)0x7fff001fed86 = t626;
    *(uint8_t*)0x7fff001fed85 = t627;
    *(uint8_t*)0x7fff001fed84 = t628;
    *(uint8_t*)0x7fff001fed83 = t629;
    *(uint8_t*)0x7fff001fed82 = t630;
    *(uint8_t*)0x7fff001fed81 = t631;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x1421920a2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t632;
    *(uint8_t*)0x7fff001fed9e = t633;
    *(uint8_t*)0x7fff001fed9d = t634;
    *(uint8_t*)0x7fff001fed9c = t635;
    *(uint8_t*)0x7fff001fed9b = t636;
    *(uint8_t*)0x7fff001fed9a = t637;
    *(uint8_t*)0x7fff001fed99 = t638;
    *(uint64_t*)0x7fff001fed98 = v4830;

    // 0x1421920b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t639;
    *(uint8_t*)0x7fff001fed8e = t640;
    *(uint8_t*)0x7fff001fed8d = t641;
    *(uint8_t*)0x7fff001fed8c = t642;
    *(uint8_t*)0x7fff001fed8b = t643;
    *(uint8_t*)0x7fff001fed8a = t644;
    *(uint8_t*)0x7fff001fed89 = t645;
    *(uint64_t*)0x7fff001fed88 = v4843;

    // 0x1421920ca: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fed1f = t646;
    *(uint8_t*)0x7fff001fed1e = t647;
    *(uint8_t*)0x7fff001fed1d = t648;
    *(uint8_t*)0x7fff001fed1c = t649;
    *(uint8_t*)0x7fff001fed1b = t650;
    *(uint8_t*)0x7fff001fed1a = t651;
    *(uint8_t*)0x7fff001fed19 = t652;
    *(uint64_t*)0x7fff001fed18 = v4858;

    // 0x1421920e5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdff07f4d2d5d4d15;

    // 0x1421920f8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4914;

    // 0x14219212b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4985;

    // 0x142192138: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4701;

    // 0x142192219: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x14219225e: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001fed1f = 0xcb;
    *(uint8_t*)0x7fff001fed1e = 0x31;
    *(uint8_t*)0x7fff001fed1d = 0xd9;
    *(uint8_t*)0x7fff001fed1c = 0x73;
    *(uint8_t*)0x7fff001fed1b = 0x5d;
    *(uint8_t*)0x7fff001fed1a = 0xf7;
    *(uint8_t*)0x7fff001fed19 = 0x8a;
    *(uint64_t*)0x7fff001fed18 = v5334;

    // 0x14219227c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47e38f8f3ccf2727;

    // 0x1421922ed: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5433;

    // 0x1421922f4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5543;

    // 0x142192306: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5564;

    // 0x14219235b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5661;

    // 0x1421923b2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5784;

    // 0x1421923bd: and r13d, 0x30ca730c
    *(bytes<0>*)<sym> = t653;

    // 0x1421923cc: cmp dword ptr [rbp - 0x48], eax
    *(bytes<0>*)<sym> = t654;

    // 0x1421923da: add r14d, r9d
    *(bytes<0>*)<sym> = t655;

    // 0x1421923e3: lea r11d, [r14 + r15]
    *(bytes<0>*)<sym> = t656;

    // 0x1421923ef: and ebx, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1421923f1: sub r11d, r13d
    *(bytes<0>*)<sym> = t658;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t566;

    // 0x1421923f7: sub r11d, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1421923fa: and edi, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x142192421: cmp ebx, r15d
    *(bytes<0>*)<sym> = t661;

    // 0x142192428: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t662;

    // 0x142192438: cmp edi, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x142192445: mov qword ptr [rbx], r15
    *(uint64_t*)0x7fff001fee40 = v5973;

    // 0x142192448: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v5685;

    // 0x14219244f: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t671;
    *(uint8_t*)0x7fff001fee76 = t672;
    *(uint8_t*)0x7fff001fee75 = t673;
    *(uint8_t*)0x7fff001fee74 = t674;
    *(uint8_t*)0x7fff001fee73 = t675;
    *(uint8_t*)0x7fff001fee72 = t676;
    *(uint8_t*)0x7fff001fee71 = t677;
    *(uint64_t*)0x7fff001fee70 = v5763;

    // 0x142192453: or r13d, esi
    *(bytes<0>*)<sym> = t678;

    // 0x142192456: neg r13d
    *(bytes<0>*)<sym> = t679;

    // 0x142192459: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t680;

    // 0x142192483: movzx eax, r9b
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x1421924d6: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v6184;

    // 0x142192504: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t690;
    *(uint8_t*)0x7fff001fef66 = t691;
    *(uint8_t*)0x7fff001fef65 = t692;
    *(uint8_t*)0x7fff001fef64 = t693;
    *(uint8_t*)0x7fff001fef63 = t694;
    *(uint8_t*)0x7fff001fef62 = t695;
    *(uint8_t*)0x7fff001fef61 = t696;
    *(uint64_t*)0x7fff001fef60 = v6222;

    // 0x14219251c: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t697;
    *(uint8_t*)0x7fff001fef9e = t698;
    *(uint8_t*)0x7fff001fef9d = t699;
    *(uint8_t*)0x7fff001fef9c = t700;
    *(uint8_t*)0x7fff001fef9b = t701;
    *(uint8_t*)0x7fff001fef9a = t702;
    *(uint8_t*)0x7fff001fef99 = t703;
    *(uint64_t*)0x7fff001fef98 = v6255;

    // 0x14219259a: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v6368;

    // 0x142192650: mov qword ptr [rbx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6569;

    // 0x1401db779: push rbp
    *(uint8_t*)0x7fff001fee37 = t711;
    *(uint8_t*)0x7fff001fee36 = t712;
    *(uint8_t*)0x7fff001fee35 = t713;
    *(uint8_t*)0x7fff001fee34 = t714;
    *(uint8_t*)0x7fff001fee33 = t715;
    *(uint8_t*)0x7fff001fee32 = t716;
    *(uint8_t*)0x7fff001fee31 = t717;
    *(uint64_t*)0x7fff001fee30 = v6758;

    // 0x1401db78b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xd4;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x65;
    *(uint8_t*)0x7fff001fedab = 0x1c;
    *(uint8_t*)0x7fff001fedaa = 0x52;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v6787;

    // 0x1401db7c3: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe206391c90533cd3;

    // 0x1401db7ca: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6832;

    // 0x1401db7da: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe206391c90533cd4;

    // 0x1401db7ee: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x427feeb18c1e938;

    // 0x1401db802: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x427feeb18c1e937;

    // 0x1401db80c: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6900;

    // 0x1401db843: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6785;

    // 0x1401db84e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t718;
    *(uint8_t*)0x7fff001fee06 = t719;
    *(uint8_t*)0x7fff001fee05 = t720;
    *(uint8_t*)0x7fff001fee04 = t721;
    *(uint8_t*)0x7fff001fee03 = t722;
    *(uint8_t*)0x7fff001fee02 = t723;
    *(uint8_t*)0x7fff001fee01 = t724;
    *(uint64_t*)0x7fff001fee00 = v6995;

    // 0x1401db856: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v7008;

    // 0x1401db85e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7021;

    // 0x1401db86d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t732;
    *(uint8_t*)0x7fff001fedf6 = t733;
    *(uint8_t*)0x7fff001fedf5 = t734;
    *(uint8_t*)0x7fff001fedf4 = t735;
    *(uint8_t*)0x7fff001fedf3 = t736;
    *(uint8_t*)0x7fff001fedf2 = t737;
    *(uint8_t*)0x7fff001fedf1 = t738;
    *(uint64_t*)0x7fff001fedf0 = v7036;

    // 0x1401db878: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t739;
    *(uint8_t*)0x7fff001fed7e = t740;
    *(uint8_t*)0x7fff001fed7d = t741;
    *(uint8_t*)0x7fff001fed7c = t742;
    *(uint8_t*)0x7fff001fed7b = t743;
    *(uint8_t*)0x7fff001fed7a = t744;
    *(uint8_t*)0x7fff001fed79 = t745;
    *(uint64_t*)0x7fff001fed78 = v7049;

    // 0x1401db886: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7062;

    // 0x1401db89b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t746;
    *(uint8_t*)0x7fff001fed76 = t747;
    *(uint8_t*)0x7fff001fed75 = t748;
    *(uint8_t*)0x7fff001fed74 = t749;
    *(uint8_t*)0x7fff001fed73 = t750;
    *(uint8_t*)0x7fff001fed72 = t751;
    *(uint8_t*)0x7fff001fed71 = t752;
    *(uint64_t*)0x7fff001fed70 = v7077;

    // 0x1401db8a9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t753;
    *(uint8_t*)0x7fff001fed66 = t754;
    *(uint8_t*)0x7fff001fed65 = t755;
    *(uint8_t*)0x7fff001fed64 = t756;
    *(uint8_t*)0x7fff001fed63 = t757;
    *(uint8_t*)0x7fff001fed62 = t758;
    *(uint8_t*)0x7fff001fed61 = t759;
    *(uint64_t*)0x7fff001fed60 = v7090;

    // 0x1401db8be: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t760;
    *(uint8_t*)0x7fff001fed56 = t761;
    *(uint8_t*)0x7fff001fed55 = t762;
    *(uint8_t*)0x7fff001fed54 = t763;
    *(uint8_t*)0x7fff001fed53 = t764;
    *(uint8_t*)0x7fff001fed52 = t765;
    *(uint8_t*)0x7fff001fed51 = t766;
    *(uint64_t*)0x7fff001fed50 = v7105;

    // 0x1401db8d3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7120;

    // 0x1401db8fb: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v6802;

    // 0x1401db913: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7193;

    // 0x1401db95b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6862;

    // 0x1401db973: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9274e6ab4b5ee0e4;

    // 0x1401db97a: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7312;

    // 0x1401db9d1: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7383;

    // 0x1401dba86: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t767;
    *(uint8_t*)0x7fff001fed96 = t768;
    *(uint8_t*)0x7fff001fed95 = t769;
    *(uint8_t*)0x7fff001fed94 = t770;
    *(uint8_t*)0x7fff001fed93 = t771;
    *(uint8_t*)0x7fff001fed92 = t772;
    *(uint8_t*)0x7fff001fed91 = t773;
    *(uint64_t*)0x7fff001fed90 = v7103;

    // 0x1401dbafd: cmp rbx, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x1401dbb08: and eax, edx
    *(bytes<0>*)<sym> = t775;

    // 0x1401dbb0a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t776;
    *(uint8_t*)0x7fff001fedbe = t777;
    *(uint8_t*)0x7fff001fedbd = t778;
    *(uint8_t*)0x7fff001fedbc = t779;
    *(uint8_t*)0x7fff001fedbb = t780;
    *(uint8_t*)0x7fff001fedba = t781;
    *(uint8_t*)0x7fff001fedb9 = t782;
    *(uint64_t*)0x7fff001fedb8 = v7777;

    // 0x1401dbbbc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7986;

    // 0x1401dbbe7: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t783;
    *(uint8_t*)0x7fff001fed9e = t784;
    *(uint8_t*)0x7fff001fed9d = t785;
    *(uint8_t*)0x7fff001fed9c = t786;
    *(uint8_t*)0x7fff001fed9b = t787;
    *(uint8_t*)0x7fff001fed9a = t788;
    *(uint8_t*)0x7fff001fed99 = t789;
    *(uint64_t*)0x7fff001fed98 = v7075;

    // 0x1401dbc1f: cmp r15, rcx
    *(bytes<0>*)<sym> = t790;

    // 0x1401dbc4d: movzx ecx, r12b
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x1401dbc51: and r14d, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x1401dbc54: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t794;
    *(uint8_t*)0x7fff001fedee = t795;
    *(uint8_t*)0x7fff001feded = t796;
    *(uint8_t*)0x7fff001fedec = t797;
    *(uint8_t*)0x7fff001fedeb = t798;
    *(uint8_t*)0x7fff001fedea = t799;
    *(uint8_t*)0x7fff001fede9 = t800;
    *(uint64_t*)0x7fff001fede8 = v8171;

    // 0x1401dbc62: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t801;
    *(uint8_t*)0x7fff001fed8e = t802;
    *(uint8_t*)0x7fff001fed8d = t803;
    *(uint8_t*)0x7fff001fed8c = t804;
    *(uint8_t*)0x7fff001fed8b = t805;
    *(uint8_t*)0x7fff001fed8a = t806;
    *(uint8_t*)0x7fff001fed89 = t807;
    *(uint64_t*)0x7fff001fed88 = v8200;

    // 0x1401dbd7d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6804;

    // 0x1401dbd94: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8557;

    // 0x1401dbdad: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8585;

    // 0x1401dbeff: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8983;

    // 0x1401dbf30: mov ecx, eax
    *(bytes<0>*)<sym> = t808;

    // 0x1401dbf42: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t809;
    *(uint8_t*)0x7fff001feda6 = t810;
    *(uint8_t*)0x7fff001feda5 = t811;
    *(uint8_t*)0x7fff001feda4 = t812;
    *(uint8_t*)0x7fff001feda3 = t813;
    *(uint8_t*)0x7fff001feda2 = t814;
    *(uint8_t*)0x7fff001feda1 = t815;
    *(uint64_t*)0x7fff001feda0 = v9079;

    // 0x1401dbf80: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9061;

    // 0x1401dbf87: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t816;
    *(uint8_t*)0x7fff001fee16 = t817;
    *(uint8_t*)0x7fff001fee15 = t818;
    *(uint8_t*)0x7fff001fee14 = t819;
    *(uint8_t*)0x7fff001fee13 = t820;
    *(uint8_t*)0x7fff001fee12 = t821;
    *(uint8_t*)0x7fff001fee11 = t822;
    *(uint64_t*)0x7fff001fee10 = v9182;

    // 0x1401dc005: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9328;

    // 0x1401dc010: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v9348;

    // 0x1401dc029: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t823;
    *(uint8_t*)0x7fff001fee06 = t824;
    *(uint8_t*)0x7fff001fee05 = t825;
    *(uint8_t*)0x7fff001fee04 = t826;
    *(uint8_t*)0x7fff001fee03 = t827;
    *(uint8_t*)0x7fff001fee02 = t828;
    *(uint8_t*)0x7fff001fee01 = t829;
    *(uint64_t*)0x7fff001fee00 = v9389;

    // 0x1401dc048: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9450;

    // 0x1401dc0d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t830;
    *(uint8_t*)0x7fff001fede6 = t831;
    *(uint8_t*)0x7fff001fede5 = t832;
    *(uint8_t*)0x7fff001fede4 = t833;
    *(uint8_t*)0x7fff001fede3 = t834;
    *(uint8_t*)0x7fff001fede2 = t835;
    *(uint8_t*)0x7fff001fede1 = t836;
    *(uint64_t*)0x7fff001fede0 = v9618;

    // 0x1401dc12a: or ecx, eax
    *(bytes<0>*)<sym> = t837;

    // 0x1401dc12c: cmp r9, rsi
    *(bytes<0>*)<sym> = v9693;

    // 0x1401dc12f: adc edx, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1401dc134: cmp r9, r8
    *(bytes<0>*)<sym> = v9693;

    // 0x1401dc137: sbb edx, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x1401dc16a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t840;
    *(uint8_t*)0x7fff001fee2e = t841;
    *(uint8_t*)0x7fff001fee2d = t842;
    *(uint8_t*)0x7fff001fee2c = t843;
    *(uint8_t*)0x7fff001fee2b = t844;
    *(uint8_t*)0x7fff001fee2a = t845;
    *(uint8_t*)0x7fff001fee29 = t846;
    *(uint64_t*)0x7fff001fee28 = v9829;

    // 0x1401dc194: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t847;
    *(uint8_t*)0x7fff001fedde = t848;
    *(uint8_t*)0x7fff001feddd = t849;
    *(uint8_t*)0x7fff001feddc = t850;
    *(uint8_t*)0x7fff001feddb = t851;
    *(uint8_t*)0x7fff001fedda = t852;
    *(uint8_t*)0x7fff001fedd9 = t853;
    *(uint64_t*)0x7fff001fedd8 = v9887;

    // 0x1401dc266: and esi, 0x327f9e
    *(bytes<0>*)<sym> = t854;

    // 0x1401dc271: cmp rdx, rax
    *(bytes<0>*)<sym> = t855;

    // 0x1401dc278: or esi, edi
    *(bytes<0>*)<sym> = t856;

    // 0x1401dc27a: cmp rax, rcx
    *(bytes<0>*)<sym> = t857;

    // 0x1401dc288: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v10171;

    // 0x1401dc28b: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t865;
    *(uint8_t*)0x7fff001fee4e = t866;
    *(uint8_t*)0x7fff001fee4d = t867;
    *(uint8_t*)0x7fff001fee4c = t868;
    *(uint8_t*)0x7fff001fee4b = t869;
    *(uint8_t*)0x7fff001fee4a = t870;
    *(uint8_t*)0x7fff001fee49 = t871;
    *(uint64_t*)0x7fff001fee48 = v9494;

    // 0x1401dc293: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t872;
    *(uint8_t*)0x7fff001fee76 = t873;
    *(uint8_t*)0x7fff001fee75 = t874;
    *(uint8_t*)0x7fff001fee74 = t875;
    *(uint8_t*)0x7fff001fee73 = t876;
    *(uint8_t*)0x7fff001fee72 = t877;
    *(uint8_t*)0x7fff001fee71 = t878;
    *(uint64_t*)0x7fff001fee70 = v10197;

    // 0x1401dc29b: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t879;
    *(uint8_t*)0x7fff001fee8e = t880;
    *(uint8_t*)0x7fff001fee8d = t881;
    *(uint8_t*)0x7fff001fee8c = t882;
    *(uint8_t*)0x7fff001fee8b = t883;
    *(uint8_t*)0x7fff001fee8a = t884;
    *(uint8_t*)0x7fff001fee89 = t885;
    *(uint64_t*)0x7fff001fee88 = v10210;

    // 0x1401dc29f: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t886;
    *(uint8_t*)0x7fff001feece = t887;
    *(uint8_t*)0x7fff001feecd = t888;
    *(uint8_t*)0x7fff001feecc = t889;
    *(uint8_t*)0x7fff001feecb = t890;
    *(uint8_t*)0x7fff001feeca = t891;
    *(uint8_t*)0x7fff001feec9 = t892;
    *(uint64_t*)0x7fff001feec8 = v9674;

    // 0x1401dc2aa: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t893;
    *(uint8_t*)0x7fff001fef2e = t894;
    *(uint8_t*)0x7fff001fef2d = t895;
    *(uint8_t*)0x7fff001fef2c = t896;
    *(uint8_t*)0x7fff001fef2b = t897;
    *(uint8_t*)0x7fff001fef2a = t898;
    *(uint8_t*)0x7fff001fef29 = t899;
    *(uint64_t*)0x7fff001fef28 = v10234;

    // 0x1401dc2b5: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t900;
    *(uint8_t*)0x7fff001fef46 = t901;
    *(uint8_t*)0x7fff001fef45 = t902;
    *(uint8_t*)0x7fff001fef44 = t903;
    *(uint8_t*)0x7fff001fef43 = t904;
    *(uint8_t*)0x7fff001fef42 = t905;
    *(uint8_t*)0x7fff001fef41 = t906;
    *(uint64_t*)0x7fff001fef40 = v10247;

    // 0x1401dc2bc: mov qword ptr [rcx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t907;
    *(uint8_t*)0x7fff001fef66 = t908;
    *(uint8_t*)0x7fff001fef65 = t909;
    *(uint8_t*)0x7fff001fef64 = t910;
    *(uint8_t*)0x7fff001fef63 = t911;
    *(uint8_t*)0x7fff001fef62 = t912;
    *(uint8_t*)0x7fff001fef61 = t913;
    *(uint64_t*)0x7fff001fef60 = v10006;

    // 0x1401dc2c3: adc r8d, 0
    *(bytes<0>*)<sym> = t914;

    // 0x1401dc2c7: mov qword ptr [rcx + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t915;
    *(uint8_t*)0x7fff001fef9e = t916;
    *(uint8_t*)0x7fff001fef9d = t917;
    *(uint8_t*)0x7fff001fef9c = t918;
    *(uint8_t*)0x7fff001fef9b = t919;
    *(uint8_t*)0x7fff001fef9a = t920;
    *(uint8_t*)0x7fff001fef99 = t921;
    *(uint64_t*)0x7fff001fef98 = v10024;

    // 0x1401dc2d1: sub r8d, esi
    *(bytes<0>*)<sym> = t922;

    // 0x1401dc2d4: add r8d, 0x193fcf
    *(bytes<0>*)<sym> = t923;

    // 0x1401dc323: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t924;
    *(uint8_t*)0x7fff001fefb6 = t925;
    *(uint8_t*)0x7fff001fefb5 = t926;
    *(uint8_t*)0x7fff001fefb4 = t927;
    *(uint8_t*)0x7fff001fefb3 = t928;
    *(uint8_t*)0x7fff001fefb2 = t929;
    *(uint8_t*)0x7fff001fefb1 = t930;
    *(uint64_t*)0x7fff001fefb0 = v10420;

    // 0x1401dc393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t931;
    *(uint8_t*)0x7fff001fefde = t932;
    *(uint8_t*)0x7fff001fefdd = t933;
    *(uint8_t*)0x7fff001fefdc = t934;
    *(uint8_t*)0x7fff001fefdb = t935;
    *(uint8_t*)0x7fff001fefda = t936;
    *(uint8_t*)0x7fff001fefd9 = t937;
    *(uint64_t*)0x7fff001fefd8 = v10531;

    // 0x1404722c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1404722cb;

    // 0x1404722d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1404722d7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t938;
    *(uint8_t*)0x7fff001feff6 = t939;
    *(uint8_t*)0x7fff001feff5 = t940;
    *(uint8_t*)0x7fff001feff4 = t941;
    *(uint8_t*)0x7fff001feff3 = t942;
    *(uint8_t*)0x7fff001feff2 = t943;
    *(uint8_t*)0x7fff001feff1 = t944;
    *(uint64_t*)0x7fff001feff0 = v10800;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t945;
    *(uint8_t*)0x7fff001fefee = t946;
    *(uint8_t*)0x7fff001fefed = t947;
    *(uint8_t*)0x7fff001fefec = t948;
    *(uint8_t*)0x7fff001fefeb = t949;
    *(uint8_t*)0x7fff001fefea = t950;
    *(uint8_t*)0x7fff001fefe9 = t951;
    *(uint64_t*)0x7fff001fefe8 = v10808;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t952;
    *(uint8_t*)0x7fff001fefe6 = t953;
    *(uint8_t*)0x7fff001fefe5 = t954;
    *(uint8_t*)0x7fff001fefe4 = t955;
    *(uint8_t*)0x7fff001fefe3 = t956;
    *(uint8_t*)0x7fff001fefe2 = t957;
    *(uint8_t*)0x7fff001fefe1 = t958;
    *(uint64_t*)0x7fff001fefe0 = v10840;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t959;
    *(uint8_t*)0x7fff001fefde = t960;
    *(uint8_t*)0x7fff001fefdd = t961;
    *(uint8_t*)0x7fff001fefdc = t962;
    *(uint8_t*)0x7fff001fefdb = t963;
    *(uint8_t*)0x7fff001fefda = t964;
    *(uint8_t*)0x7fff001fefd9 = t965;
    *(uint64_t*)0x7fff001fefd8 = v10838;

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
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;
```
