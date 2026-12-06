# Devirtualized pseudocode — chain bdll_180406c83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406c83` |
| seed | `0xfc1569aa8b21d258` |
| insns_emulated | `3957` |
| expected_insns | `1263` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x29d4f024b01540d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1217 |
| raw mem_writes | 6678 |
| stmts after lifting | 2803 |
| constant-only writes before fold | 1357 |
| constant-only writes after fold  | 1357 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x29cfffce1d45e18c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x29d4f024b01540d4
```

## CSE common sub-expressions

```
    t1 = (v2992 - v2805)
    t2 = concat(extract<63:8>(v2054), 0x1)
    t3 = (v4330 + v3527)
    t4 = (v3408 - v4337)
    t5 = (v4353 + v4345)
    t6 = (v4410 - v4337)
    t7 = (v4412 + v4365)
    t8 = (v4420 - v4430)
    t9 = (v4442 + v4434)
   t10 = (v4444 + v4452)
   t11 = (v4355 - v4430)
   t12 = (v4430 + v4337)
   t13 = (v4464 - v4480)
   t14 = (v4472 + v4480)
   t15 = (v4492 + v4500)
   t16 = (v5407 ^ v5403)
   t17 = (v5409 * v5403)
   t18 = (v5420 >> 0x3c)
   t19 = (v5429 >> 0x20)
   t20 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t21 = (v5438 ^ v5416)
   t22 = (v5454 ^ v5452)
   t23 = (v5456 * v5452)
   t24 = (v5467 >> 0x3c)
   t25 = (v5476 >> 0x20)
   t26 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
   t27 = (v5445 * v5403)
   t28 = (v5485 ^ v5463)
   t29 = (v5496 * v5452)
   t30 = (v5503 ^ v5492)
   t31 = (v5516 ^ v5514)
   t32 = (v5520 * v5514)
   t33 = (v5531 >> 0x3c)
   t34 = (v5540 >> 0x20)
   t35 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t36 = (v5556 ^ v5507)
   t37 = (v5549 ^ v5527)
   t38 = (v5578 * v5514)
   t39 = (v5585 ^ v5492)
   t40 = (v5596 ^ v5589)
   t41 = (v5656 | v5598)
   t42 = concat(extract<63:8>(v5405), ((v5663 == 1) ? 0x1 : 0x0))
   t43 = (v5669 ^ v5667)
   t44 = (v5671 * v5667)
   t45 = (v5682 >> 0x3c)
   t46 = (v5691 >> 0x20)
   t47 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t48 = (v5700 ^ v5678)
   t49 = (v5707 * v5667)
   t50 = concat(0x0, (0x1 & ((v5663 == 1) ? 0x1 : 0x0)))
   t51 = (v5714 ^ v5492)
   t52 = (v5732 ^ v5725)
   t53 = concat(0x0, ((v5746 == 1) ? 0x1 : 0x0))
   t54 = (v5765 ^ v5763)
   t55 = (v5767 * v5763)
   t56 = (v5778 >> 0x3c)
   t57 = (v5787 >> 0x20)
   t58 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t59 = zext<?>(v5804)
   t60 = zext<?>(v5807)
   t61 = (v5796 ^ v5774)
   t62 = (v5826 * v5763)
   t63 = (v5833 ^ v5492)
   t64 = (v5837 - v5844)
   t65 = (v5864 ^ v5860)
   t66 = (v5866 * v5860)
   t67 = (v5877 >> 0x3c)
   t68 = (v5886 >> 0x20)
   t69 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
   t70 = (v5902 + v5852)
   t71 = (v5895 ^ v5873)
   t72 = (v5912 * v5860)
   t73 = (v5925 ^ v5923)
   t74 = (v5927 * v5923)
   t75 = (v5938 >> 0x3c)
   t76 = (v5947 >> 0x20)
   t77 = (v5949 >> (zext<64>(extract<7:0>(v5940)) & 0x3f))
   t78 = (v5956 ^ v5934)
   t79 = (v5963 * v5923)
   t80 = (v5904 * v5808)
   t81 = (v5919 ^ v5970)
   t82 = (v5985 ^ v5978)
   t83 = concat(0x0, ((v5999 == 1) ? 0x1 : 0x0))
   t84 = (v6012 ^ v6010)
   t85 = (v6014 * v6010)
   t86 = (v6025 >> 0x3c)
   t87 = (v6034 >> 0x20)
   t88 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t89 = (v6043 ^ v6021)
   t90 = (v6065 * v6010)
   t91 = (v6072 ^ v5970)
   t92 = (v6083 ^ v6076)
   t93 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
   t94 = (v6114 ^ v6112)
   t95 = (v6116 * v6112)
   t96 = (v6127 >> 0x3c)
   t97 = (v6136 >> 0x20)
   t98 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
   t99 = (v6092 | v5994)
  t100 = (v6145 ^ v6123)
  t101 = (v6159 * v6112)
  t102 = (v6166 ^ v5970)
  t103 = (v6177 ^ v6170)
  t104 = (v6179 | v6152)
  t105 = zext<?>(v6206)
  t106 = concat(0x0, ((v6202 == 0) ? 0x1 : 0x0))
  t107 = (v5974 + v5844)
  t108 = zext<?>(v6290)
  t109 = (v6309 - v6211)
  t110 = (v6311 * v6291)
  t111 = (v6323 - v6211)
  t112 = (v6325 - v6319)
  t113 = (v6352 + v6344)
  t114 = (v6364 ^ v6362)
  t115 = (v6366 * v6362)
  t116 = (v6377 >> 0x3c)
  t117 = (v6386 >> 0x20)
  t118 = (v6388 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
  t119 = (v6404 ^ v6402)
  t120 = (v6406 * v6402)
  t121 = (v6417 >> 0x3c)
  t122 = (v6426 >> 0x20)
  t123 = (v6428 >> (zext<64>(extract<7:0>(v6419)) & 0x3f))
  t124 = (v6395 ^ v6373)
  t125 = (v6442 * v6362)
  t126 = (v6435 ^ v6413)
  t127 = (v6453 * v6402)
  t128 = (v6460 ^ v6449)
  t129 = (v6471 ^ v6464)
  t130 = (v6495 ^ v6493)
  t131 = (v6497 * v6493)
  t132 = (v6508 >> 0x3c)
  t133 = (v6517 >> 0x20)
  t134 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
  t135 = (v6526 ^ v6504)
  t136 = (v6533 * v6493)
  t137 = (v6540 ^ v6449)
  t138 = (v6575 ^ v6568)
  t139 = concat(0x0, ((v6589 == 1) ? 0x1 : 0x0))
  t140 = (v6606 ^ v6604)
  t141 = (v6608 * v6604)
  t142 = (v6619 >> 0x3c)
  t143 = (v6628 >> 0x20)
  t144 = (v6630 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t145 = (v6637 ^ v6615)
  t146 = (v6644 * v6604)
  t147 = (v6651 ^ v6449)
  t148 = (v6662 ^ v6655)
  t149 = (v6584 | v6480)
  t150 = (v6682 | v6664)
  t151 = concat(0x0, ((v6701 == 0) ? 0x1 : 0x0))
  t152 = zext<?>(v6705)
  t153 = (v6717 ^ v6715)
  t154 = (v6719 * v6715)
  t155 = (v6730 >> 0x3c)
  t156 = (v6739 >> 0x20)
  t157 = (v6741 >> (zext<64>(extract<7:0>(v6732)) & 0x3f))
  t158 = (v6748 ^ v6726)
  t159 = (v6755 * v6715)
  t160 = (v6768 ^ v6766)
  t161 = (v6772 * v6766)
  t162 = (v6783 >> 0x3c)
  t163 = (v6792 >> 0x20)
  t164 = (v6794 >> (zext<64>(extract<7:0>(v6785)) & 0x3f))
  t165 = (v6801 ^ v6779)
  t166 = (v6808 * v6766)
  t167 = zext<?>(v6823)
  t168 = (v6319 + v6564)
  t169 = (v6842 + v6211)
  t170 = (v6852 - v6844)
  t171 = (v6854 * v6824)
  t172 = (v6762 ^ v6815)
  t173 = concat(extract<63:8>(v6207), ((v6881 == 1) ? 0x1 : 0x0))
  t174 = (v6891 ^ v6889)
  t175 = (v6895 * v6889)
  t176 = (v6906 >> 0x3c)
  t177 = (v6915 >> 0x20)
  t178 = (v6917 >> (zext<64>(extract<7:0>(v6908)) & 0x3f))
  t179 = (v6924 ^ v6902)
  t180 = (v6931 * v6889)
  t181 = (v6938 ^ v6815)
  t182 = concat(0x0, ((v6964 == 1) ? 0x1 : 0x0))
  t183 = (v6983 ^ v6981)
  t184 = (v6996 * v6981)
  t185 = (v7007 >> 0x3c)
  t186 = (v7016 >> 0x20)
  t187 = (v7018 >> (zext<64>(extract<7:0>(v7009)) & 0x3f))
  t188 = (v7025 ^ v7003)
  t189 = (v7032 * v6981)
  t190 = zext<?>(v7043)
  t191 = concat(extract<63:8>(v7044), (((v6881 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v7044), ((((v6881 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) & 0x1))
  t193 = (v7039 ^ v6815)
  t194 = concat(0x0, ((v7082 == 1) ? 0x1 : 0x0))
  t195 = (v6893 ^ v7093)
  t196 = (v7095 * v7093)
  t197 = (v7106 >> 0x3c)
  t198 = (v7115 >> 0x20)
  t199 = (v7117 >> (zext<64>(extract<7:0>(v7108)) & 0x3f))
  t200 = (v7124 ^ v7102)
  t201 = (v7131 * v7093)
  t202 = (v7138 ^ v6815)
  t203 = (v7142 - v6211)
  t204 = (v7149 - v6319)
  t205 = (v7157 - v6564)
  t206 = (v7165 - v6862)
  t207 = (v7181 + v7173)
  t208 = (v6844 + v3436)
  t209 = (v7191 + v6862)
  t210 = (v7207 + v7199)
  t211 = zext<?>(v7218)
  t212 = zext<?>(v7221)
  t213 = (v7183 * v7222)
  t214 = (v7209 + v7229)
  t215 = (v7267 - v7265)
  t216 = (v7279 | v5808)
  t217 = (v7304 * v7269)
  t218 = (v7265 + v7306)
  t219 = (v7314 - v7321)
  t220 = (v7331 + v7323)
  t221 = (v7333 * v7341)
  t222 = (v7306 + v7343)
  t223 = (v7269 - v7347)
  t224 = (v7343 + v7321)
  t225 = (v7395 + v7405)
  t226 = (v7421 ^ v7417)
  t227 = (v7423 * v7417)
  t228 = (v7434 >> 0x3c)
  t229 = (v7443 >> 0x20)
  t230 = (v7445 >> (zext<64>(extract<7:0>(v7436)) & 0x3f))
  t231 = (v7452 ^ v7430)
  t232 = (v7419 ^ v7466)
  t233 = (v7468 * v7466)
  t234 = (v7479 >> 0x3c)
  t235 = (v7488 >> 0x20)
  t236 = (v7490 >> (zext<64>(extract<7:0>(v7481)) & 0x3f))
  t237 = (v7459 * v7417)
  t238 = (v7497 ^ v7475)
  t239 = (v7508 * v7466)
  t240 = (v7515 ^ v7504)
  t241 = (v7526 ^ v7519)
  t242 = (v7535 + v7528)
  t243 = (v7545 ^ v7547)
  t244 = (v7549 - v7409)
  t245 = (v7567 * v7575)
  t246 = (v7537 + v7581)
  t247 = (v7594 & v7585)
  t248 = (v7537 >> 0x24)
  t249 = zext<?>(v7638)
  t250 = (v7639 << 0x24)
  t251 = (v7596 - v7409)
  t252 = (v7654 - v7577)
  t253 = (v7662 + v7647)
  t254 = (v7577 + v7409)
  t255 = (v7670 * v7233)
  t256 = (v7678 + v7686)
  t257 = (v7711 ^ v7547)
  t258 = (v7726 - v7719)
  t259 = (v7297 * v7728)
  t260 = (v7719 + v7736)
  t261 = (v7744 - v7751)
  t262 = (v7767 + v7759)
  t263 = (v7769 * v7341)
  t264 = (v7736 + v7779)
  t265 = (v7740 - v7783)
  t266 = (v7779 + v7751)
  t267 = (v7799 + v7807)
  t268 = (v7819 ^ v7519)
  t269 = (v7828 + v7821)
  t270 = (v7838 & v7547)
  t271 = (v7840 + v7840)
  t272 = (v7830 + v7547)
  t273 = (v7855 - v7847)
  t274 = (v7867 >> 0x23)
  t275 = (v7830 >> 0x23)
  t276 = zext<?>(v7889)
  t277 = (v7897 - v7811)
  t278 = (v7899 * v7575)
  t279 = (v7878 & v7913)
  t280 = (v7857 & v7913)
  t281 = (v7929 >> 0x24)
  t282 = (v7880 >> 0x24)
  t283 = zext<?>(v7953)
  t284 = (v7859 & v7913)
  t285 = zext<?>(v7977)
  t286 = (v7907 + v7811)
  t287 = (v7978 << 0x24)
  t288 = (v7962 - v7986)
  t289 = (v8001 + v7994)
  t290 = (v8009 * v8017)
  t291 = (v8019 + v7986)
  t292 = (v8031 | v5598)
  t293 = (v8046 - v8048)
  t294 = (v8060 | v7777)
  t295 = concat(extract<63:8>(v7931), 0x0)
  t296 = (v8033 | v5558)
  t297 = concat(extract<63:8>(v8078), ((v8083 == 0) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v8078), (((v8083 == 0) ? 0x1 : 0x0) & 0xc))
  t299 = zext<?>(v8102)
  t300 = (v8103 | v8062)
  t301 = (v8105 * v8050)
  t302 = (v8116 & 0xffffffffffffff00)
  t303 = (v8118 - v8048)
  t304 = (v8125 + v6893)
  t305 = (v8112 + v8048)
  t306 = (v8133 - v8112)
  t307 = (v8151 | v7911)
  t308 = (v8143 * v8153)
  t309 = (v8160 + v8141)
  t310 = concat(0x0, (((v6097 == 1) ? 0x1 : 0x0) & ((v6184 == 1) ? 0x1 : 0x0)))
  t311 = zext<?>(v8193)
  t312 = zext<?>(v8196)
  t313 = (v8204 | v8058)
  t314 = (v8211 | v8153)
  t315 = (v8218 * v8229)
  t316 = (v8241 ^ v7519)
  t317 = (v8250 + v8243)
  t318 = (v8252 + v8268)
  t319 = (v8281 & v8272)
  t320 = (v8252 >> 0x24)
  t321 = zext<?>(v8312)
  t322 = (v8313 << 0x24)
  t323 = (v8321 | v8283)
  t324 = (v8335 - v8337)
  t325 = (v8339 * v8017)
  t326 = (v8349 + v8337)
  t327 = (v8363 - v8361)
  t328 = (v8380 | v6473)
  t329 = concat(0x0, ((v8387 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v8465)
  t331 = (v8473 | v8347)
  t332 = (v8480 * v8365)
  t333 = (v8489 + v8361)
  t334 = (v8512 ^ v7519)
  t335 = (v8521 + v8514)
  t336 = (v8531 & v8533)
  t337 = (v8523 + v8337)
  t338 = (v8544 & v8533)
  t339 = (v8523 >> 0x24)
  t340 = zext<?>(v8572)
  t341 = (v8573 << 0x24)
  t342 = (v8546 - v8588)
  t343 = (v8590 + v8581)
  t344 = (v8598 * v8487)
  t345 = (v8606 + v8588)
  t346 = (v8062 | v8629)
  t347 = (v8631 | v7279)
  t348 = (v8703 * v8711)
  t349 = (v8328 - v8717)
  t350 = (v8725 * v8487)
  t351 = (v8733 + v8717)
  t352 = (v8756 ^ v7519)
  t353 = (v8765 + v8758)
  t354 = (v8775 & v8553)
  t355 = (v8784 + v8767)
  t356 = (v8786 & v8553)
  t357 = (v8767 >> 0x24)
  t358 = zext<?>(v8816)
  t359 = (v8817 << 0x24)
  t360 = (v8794 - v8832)
  t361 = (v8834 + v8825)
  t362 = (v8842 * v8487)
  t363 = (v8850 + v8832)
  t364 = zext<?>(v8913)
  t365 = concat(extract<63:8>(v8914), (((v5999 == 1) ? 0x1 : 0x0) & ((v6184 == 1) ? 0x1 : 0x0)))
  t366 = zext<?>(v8924)
  t367 = zext<?>(v8929)
  t368 = zext<?>(v8973)
  t369 = concat(extract<63:8>(v8974), (((v7082 == 1) ? 0x1 : 0x0) & ((v6881 == 1) ? 0x1 : 0x0)))
  t370 = concat(extract<63:8>(v8974), ((((v7082 == 1) ? 0x1 : 0x0) & ((v6881 == 1) ? 0x1 : 0x0)) & 0x1))
  t371 = zext<?>(v8993)
  t372 = zext<?>(v8998)
  t373 = zext<?>(v9006)
  t374 = concat(extract<63:8>(v9007), (((v6701 == 0) ? 0x1 : 0x0) & 0x1))
  t375 = zext<?>(v9017)
  t376 = (v9018 | v8937)
  t377 = (v9020 | v8966)
  t378 = (v9027 | v8999)
  t379 = (v8894 * v9034)
  t380 = (v9034 * v8886)
  t381 = extract<127:64>((zext<?>(v9034) * 0xf9b467f9c549ebe8))
  t382 = (v9046 + v9041)
  t383 = (v9045 + v3688)
  t384 = (v9050 + zext<?>(v9060))
  t385 = (v9141 | v5624)
  t386 = (v9158 * v9143)
  t387 = -(v9166)
  t388 = (v9178 + v9170)
  t389 = (v9180 * v6291)
  t390 = (v9170 - v9188)
  t391 = (v9200 + v9192)
  t392 = (v9192 - v9210)
  t393 = (v9222 + v9214)
  t394 = (v9224 * v8711)
  t395 = (v9214 - v9232)
  t396 = (v9244 + v9236)
  t397 = (v9246 * v8487)
  t398 = (v9166 + v9133)
  t399 = (v9258 + v9188)
  t400 = (v9266 + v9210)
  t401 = (v9274 + v9232)
  t402 = (v9282 + v9254)
  t403 = (v9298 + v9290)
  t404 = (v9300 + v7246)
  t405 = zext<?>(v9400)
  t406 = (v9493 * v9491)
  t407 = (v9499 >> 0x20)
  t408 = (v9508 >> 0x3c)
  t409 = (v9501 >> (zext<64>(extract<7:0>(v9510)) & 0x3f))
  t410 = (v9517 ^ v9495)
  t411 = (v9526 * v9491)
  t412 = (v9533 ^ v9489)
  t413 = (v9544 * v9537)
  t414 = -(v9546)
  t415 = (v9562 * v9537)
  t416 = -(v9564)
  t417 = (v9580 * v9537)
  t418 = -(v9582)
  t419 = (v9598 * v9537)
  t420 = (v9604 ^ v9489)
  t421 = (v9606 ^ v9600)
  t422 = (v9620 * v9537)
  t423 = (v9626 - v9622)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2056)
  t439 = extract<55:48>(v2056)
  t440 = extract<47:40>(v2056)
  t441 = extract<39:32>(v2056)
  t442 = extract<31:24>(v2056)
  t443 = extract<23:16>(v2056)
  t444 = extract<15:8>(v2056)
  t445 = extract<63:56>(v2048)
  t446 = extract<55:48>(v2048)
  t447 = extract<47:40>(v2048)
  t448 = extract<39:32>(v2048)
  t449 = extract<31:24>(v2048)
  t450 = extract<23:16>(v2048)
  t451 = extract<15:8>(v2048)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2055)
  t460 = extract<55:48>(v2055)
  t461 = extract<47:40>(v2055)
  t462 = extract<39:32>(v2055)
  t463 = extract<31:24>(v2055)
  t464 = extract<23:16>(v2055)
  t465 = extract<15:8>(v2055)
  t466 = extract<63:56>(v2054)
  t467 = extract<55:48>(v2054)
  t468 = extract<47:40>(v2054)
  t469 = extract<39:32>(v2054)
  t470 = extract<31:24>(v2054)
  t471 = extract<23:16>(v2054)
  t472 = extract<15:8>(v2054)
  t473 = extract<63:56>(v2051)
  t474 = extract<55:48>(v2051)
  t475 = extract<47:40>(v2051)
  t476 = extract<39:32>(v2051)
  t477 = extract<31:24>(v2051)
  t478 = extract<23:16>(v2051)
  t479 = extract<15:8>(v2051)
  t480 = extract<63:56>(v2247)
  t481 = extract<55:48>(v2247)
  t482 = extract<47:40>(v2247)
  t483 = extract<39:32>(v2247)
  t484 = extract<31:24>(v2247)
  t485 = extract<23:16>(v2247)
  t486 = extract<15:8>(v2247)
  t487 = extract<63:56>(v2058)
  t488 = extract<55:48>(v2058)
  t489 = extract<47:40>(v2058)
  t490 = extract<39:32>(v2058)
  t491 = extract<31:24>(v2058)
  t492 = extract<23:16>(v2058)
  t493 = extract<15:8>(v2058)
  t494 = extract<63:56>(v2053)
  t495 = extract<55:48>(v2053)
  t496 = extract<47:40>(v2053)
  t497 = extract<39:32>(v2053)
  t498 = extract<31:24>(v2053)
  t499 = extract<23:16>(v2053)
  t500 = extract<15:8>(v2053)
  t501 = extract<63:56>(v2057)
  t502 = extract<55:48>(v2057)
  t503 = extract<47:40>(v2057)
  t504 = extract<39:32>(v2057)
  t505 = extract<31:24>(v2057)
  t506 = extract<23:16>(v2057)
  t507 = extract<15:8>(v2057)
  t508 = extract<63:56>(v2805)
  t509 = extract<55:48>(v2805)
  t510 = extract<47:40>(v2805)
  t511 = extract<39:32>(v2805)
  t512 = extract<31:24>(v2805)
  t513 = extract<23:16>(v2805)
  t514 = extract<15:8>(v2805)
  t515 = extract<63:56>(v3449)
  t516 = extract<55:48>(v3449)
  t517 = extract<47:40>(v3449)
  t518 = extract<39:32>(v3449)
  t519 = extract<31:24>(v3449)
  t520 = extract<23:16>(v3449)
  t521 = extract<15:8>(v3449)
  t522 = extract<63:56>(v3475)
  t523 = extract<55:48>(v3475)
  t524 = extract<47:40>(v3475)
  t525 = extract<39:32>(v3475)
  t526 = extract<31:24>(v3475)
  t527 = extract<23:16>(v3475)
  t528 = extract<15:8>(v3475)
  t529 = extract<63:56>(v3488)
  t530 = extract<55:48>(v3488)
  t531 = extract<47:40>(v3488)
  t532 = extract<39:32>(v3488)
  t533 = extract<31:24>(v3488)
  t534 = extract<23:16>(v3488)
  t535 = extract<15:8>(v3488)
  t536 = extract<63:56>(v3501)
  t537 = extract<55:48>(v3501)
  t538 = extract<47:40>(v3501)
  t539 = extract<39:32>(v3501)
  t540 = extract<31:24>(v3501)
  t541 = extract<23:16>(v3501)
  t542 = extract<15:8>(v3501)
  t543 = extract<63:56>(v3527)
  t544 = extract<55:48>(v3527)
  t545 = extract<47:40>(v3527)
  t546 = extract<39:32>(v3527)
  t547 = extract<31:24>(v3527)
  t548 = extract<23:16>(v3527)
  t549 = extract<15:8>(v3527)
  t550 = extract<63:56>(v3553)
  t551 = extract<55:48>(v3553)
  t552 = extract<47:40>(v3553)
  t553 = extract<39:32>(v3553)
  t554 = extract<31:24>(v3553)
  t555 = extract<23:16>(v3553)
  t556 = extract<15:8>(v3553)
  t557 = extract<63:56>(v3566)
  t558 = extract<55:48>(v3566)
  t559 = extract<47:40>(v3566)
  t560 = extract<39:32>(v3566)
  t561 = extract<31:24>(v3566)
  t562 = extract<23:16>(v3566)
  t563 = extract<15:8>(v3566)
  t564 = extract<63:56>(v3579)
  t565 = extract<55:48>(v3579)
  t566 = extract<47:40>(v3579)
  t567 = extract<39:32>(v3579)
  t568 = extract<31:24>(v3579)
  t569 = extract<23:16>(v3579)
  t570 = extract<15:8>(v3579)
  t571 = extract<63:56>(v4504)
  t572 = extract<55:48>(v4504)
  t573 = extract<47:40>(v4504)
  t574 = extract<39:32>(v4504)
  t575 = extract<31:24>(v4504)
  t576 = extract<23:16>(v4504)
  t577 = extract<15:8>(v4504)
  t578 = extract<63:56>(v5558)
  t579 = extract<55:48>(v5558)
  t580 = extract<47:40>(v5558)
  t581 = extract<39:32>(v5558)
  t582 = extract<31:24>(v5558)
  t583 = extract<23:16>(v5558)
  t584 = extract<15:8>(v5558)
  t585 = extract<63:56>(v5598)
  t586 = extract<55:48>(v5598)
  t587 = extract<47:40>(v5598)
  t588 = extract<39:32>(v5598)
  t589 = extract<31:24>(v5598)
  t590 = extract<23:16>(v5598)
  t591 = extract<15:8>(v5598)
  t592 = extract<63:56>(v5741)
  t593 = extract<55:48>(v5741)
  t594 = extract<47:40>(v5741)
  t595 = extract<39:32>(v5741)
  t596 = extract<31:24>(v5741)
  t597 = extract<23:16>(v5741)
  t598 = extract<15:8>(v5741)
  t599 = (0x1 & ((v5663 == 1) ? 0x1 : 0x0))
  t600 = zext<?>(v5803)
  t601 = (extract<31:0>(v5761) & v5804)
  t602 = extract<63:56>(v5808)
  t603 = extract<55:48>(v5808)
  t604 = extract<47:40>(v5808)
  t605 = extract<39:32>(v5808)
  t606 = extract<31:24>(v5807)
  t607 = extract<23:16>(v5807)
  t608 = extract<15:8>(v5807)
  t609 = extract<31:0>(v6001)
  t610 = zext<?>(vip_ctx_251)
  t611 = (extract<31:0>(v6209) & 0x1)
  t612 = extract<63:56>(v6291)
  t613 = extract<55:48>(v6291)
  t614 = extract<47:40>(v6291)
  t615 = extract<39:32>(v6291)
  t616 = extract<31:24>(v6290)
  t617 = extract<23:16>(v6290)
  t618 = extract<15:8>(v6290)
  t619 = extract<63:56>(v6211)
  t620 = extract<55:48>(v6211)
  t621 = extract<47:40>(v6211)
  t622 = extract<39:32>(v6211)
  t623 = extract<31:24>(v6211)
  t624 = extract<23:16>(v6211)
  t625 = extract<15:8>(v6211)
  t626 = extract<63:56>(v6473)
  t627 = extract<55:48>(v6473)
  t628 = extract<47:40>(v6473)
  t629 = extract<39:32>(v6473)
  t630 = extract<31:24>(v6473)
  t631 = extract<23:16>(v6473)
  t632 = extract<15:8>(v6473)
  t633 = extract<63:56>(v6664)
  t634 = extract<55:48>(v6664)
  t635 = extract<47:40>(v6664)
  t636 = extract<39:32>(v6664)
  t637 = extract<31:24>(v6664)
  t638 = extract<23:16>(v6664)
  t639 = extract<15:8>(v6664)
  t640 = extract<31:0>(v6703)
  t641 = ((v6701 == 0) ? 0x1 : 0x0)
  t642 = (0x1 & v6705)
  t643 = extract<63:56>(v6824)
  t644 = extract<55:48>(v6824)
  t645 = extract<47:40>(v6824)
  t646 = extract<39:32>(v6824)
  t647 = extract<31:24>(v6823)
  t648 = extract<23:16>(v6823)
  t649 = extract<15:8>(v6823)
  t650 = (v6866 - v6873)
  t651 = ((v6881 == 1) ? 0x1 : 0x0)
  t652 = (v6942 - v6949)
  t653 = extract<63:56>(v6893)
  t654 = extract<55:48>(v6893)
  t655 = extract<47:40>(v6893)
  t656 = extract<39:32>(v6893)
  t657 = extract<31:24>(v6206)
  t658 = extract<23:16>(v6206)
  t659 = extract<15:8>(v6206)
  t660 = extract<31:0>(v6883)
  t661 = (v7060 - v7067)
  t662 = ((v7082 == 1) ? 0x1 : 0x0)
  t663 = extract<31:0>(v7084)
  t664 = ((((v6881 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) & 0x1)
  t665 = zext<?>(v7217)
  t666 = (v7218 & extract<31:0>(v7084))
  t667 = extract<63:56>(v7222)
  t668 = extract<55:48>(v7222)
  t669 = extract<47:40>(v7222)
  t670 = extract<39:32>(v7222)
  t671 = extract<31:24>(v7221)
  t672 = extract<23:16>(v7221)
  t673 = extract<15:8>(v7221)
  t674 = extract<63:56>(v7246)
  t675 = extract<55:48>(v7246)
  t676 = extract<47:40>(v7246)
  t677 = extract<39:32>(v7246)
  t678 = extract<31:24>(v7246)
  t679 = extract<23:16>(v7246)
  t680 = extract<15:8>(v7246)
  t681 = extract<63:56>(v7549)
  t682 = extract<55:48>(v7549)
  t683 = extract<47:40>(v7549)
  t684 = extract<39:32>(v7549)
  t685 = extract<31:24>(v7549)
  t686 = extract<23:16>(v7549)
  t687 = extract<15:8>(v7549)
  t688 = (v7596 - v7587)
  t689 = ((extract<31:0>(v7623) + 0x600) + zext<?>(v7632))
  t690 = (extract<31:0>(v7871) & extract<31:0>(v7882))
  t691 = (v7922 - v7915)
  t692 = ((extract<31:0>(v7938) + extract<31:0>(v7931)) + zext<?>(v7947))
  t693 = (v7922 - v7962)
  t694 = (v7953 - (v7889 + zext<?>(v7971)))
  t695 = (((v8083 == 0) ? 0x1 : 0x0) & 0xc)
  t696 = zext<?>(v8101)
  t697 = extract<63:56>(v8164)
  t698 = extract<55:48>(v8164)
  t699 = extract<47:40>(v8164)
  t700 = extract<39:32>(v8164)
  t701 = extract<31:24>(v8164)
  t702 = extract<23:16>(v8164)
  t703 = extract<15:8>(v8164)
  t704 = (((v6097 == 1) ? 0x1 : 0x0) & ((v6184 == 1) ? 0x1 : 0x0))
  t705 = zext<?>(v8192)
  t706 = (v8193 & extract<31:0>(v6001))
  t707 = (v8283 - v8274)
  t708 = ((extract<31:0>(v8297) + 0x7ff) + zext<?>(v8306))
  t709 = extract<63:56>(v8391)
  t710 = extract<55:48>(v8391)
  t711 = extract<47:40>(v8391)
  t712 = extract<39:32>(v8391)
  t713 = extract<31:24>(v8391)
  t714 = extract<23:16>(v8391)
  t715 = extract<15:8>(v8391)
  t716 = extract<63:56>(v7690)
  t717 = extract<55:48>(v7690)
  t718 = extract<47:40>(v7690)
  t719 = extract<39:32>(v7690)
  t720 = extract<31:24>(v7690)
  t721 = extract<23:16>(v7690)
  t722 = extract<15:8>(v7690)
  t723 = extract<63:56>(v8023)
  t724 = extract<55:48>(v8023)
  t725 = extract<47:40>(v8023)
  t726 = extract<39:32>(v8023)
  t727 = extract<31:24>(v8023)
  t728 = extract<23:16>(v8023)
  t729 = extract<15:8>(v8023)
  t730 = extract<63:56>(v8426)
  t731 = extract<55:48>(v8426)
  t732 = extract<47:40>(v8426)
  t733 = extract<39:32>(v8426)
  t734 = extract<31:24>(v8426)
  t735 = extract<23:16>(v8426)
  t736 = extract<15:8>(v8426)
  t737 = extract<63:56>(v8260)
  t738 = extract<55:48>(v8260)
  t739 = extract<47:40>(v8260)
  t740 = extract<39:32>(v8260)
  t741 = extract<31:24>(v8260)
  t742 = extract<23:16>(v8260)
  t743 = extract<15:8>(v8260)
  t744 = extract<63:56>(v8353)
  t745 = extract<55:48>(v8353)
  t746 = extract<47:40>(v8353)
  t747 = extract<39:32>(v8353)
  t748 = extract<31:24>(v8353)
  t749 = extract<23:16>(v8353)
  t750 = extract<15:8>(v8353)
  t751 = (extract<31:0>(v8463) & extract<31:0>(v8461))
  t752 = extract<63:56>(v8493)
  t753 = extract<55:48>(v8493)
  t754 = extract<47:40>(v8493)
  t755 = extract<39:32>(v8493)
  t756 = extract<31:24>(v8493)
  t757 = extract<23:16>(v8493)
  t758 = extract<15:8>(v8493)
  t759 = (v8546 - v8535)
  t760 = ((extract<31:0>(v8555) + 0x600) + zext<?>(v8564))
  t761 = extract<63:56>(v8610)
  t762 = extract<55:48>(v8610)
  t763 = extract<47:40>(v8610)
  t764 = extract<39:32>(v8610)
  t765 = extract<31:24>(v8610)
  t766 = extract<23:16>(v8610)
  t767 = extract<15:8>(v8610)
  t768 = extract<63:56>(v8737)
  t769 = extract<55:48>(v8737)
  t770 = extract<47:40>(v8737)
  t771 = extract<39:32>(v8737)
  t772 = extract<31:24>(v8737)
  t773 = extract<23:16>(v8737)
  t774 = extract<15:8>(v8737)
  t775 = (v8794 - v8777)
  t776 = ((extract<31:0>(v8801) + 0x600) + zext<?>(v8810))
  t777 = extract<63:56>(v8854)
  t778 = extract<55:48>(v8854)
  t779 = extract<47:40>(v8854)
  t780 = extract<39:32>(v8854)
  t781 = extract<31:24>(v8854)
  t782 = extract<23:16>(v8854)
  t783 = extract<15:8>(v8854)
  t784 = (((v5999 == 1) ? 0x1 : 0x0) & ((v6184 == 1) ? 0x1 : 0x0))
  t785 = zext<?>(v8923)
  t786 = (extract<31:0>(v8927) & v8924)
  t787 = ((((v7082 == 1) ? 0x1 : 0x0) & ((v6881 == 1) ? 0x1 : 0x0)) & 0x1)
  t788 = zext<?>(v8992)
  t789 = (extract<31:0>(v8996) & v8993)
  t790 = (((v6701 == 0) ? 0x1 : 0x0) & 0x1)
  t791 = zext<?>(v9016)
  t792 = extract<63:56>(v9058)
  t793 = extract<55:48>(v9058)
  t794 = extract<47:40>(v9058)
  t795 = extract<39:32>(v9058)
  t796 = extract<31:24>(v9058)
  t797 = extract<23:16>(v9058)
  t798 = extract<15:8>(v9058)
  t799 = extract<63:56>(v9066)
  t800 = extract<55:48>(v9066)
  t801 = extract<47:40>(v9066)
  t802 = extract<39:32>(v9066)
  t803 = extract<31:24>(v9066)
  t804 = extract<23:16>(v9066)
  t805 = extract<15:8>(v9066)
  t806 = concat(v9086, v9087, v9088, v9089, v9090, v9091, v9092, v9093, v9075, v9076, v9077, v9078, v9079, v9080, v9081, v9082)
  t807 = extract<63:56>(v9364)
  t808 = extract<55:48>(v9364)
  t809 = extract<47:40>(v9364)
  t810 = extract<39:32>(v9364)
  t811 = extract<31:24>(v9364)
  t812 = extract<23:16>(v9364)
  t813 = extract<15:8>(v9364)
  t814 = extract<63:56>(v9368)
  t815 = extract<55:48>(v9368)
  t816 = extract<47:40>(v9368)
  t817 = extract<39:32>(v9368)
  t818 = extract<31:24>(v9368)
  t819 = extract<23:16>(v9368)
  t820 = extract<15:8>(v9368)
  t821 = extract<63:56>(v9384)
  t822 = extract<55:48>(v9384)
  t823 = extract<47:40>(v9384)
  t824 = extract<39:32>(v9384)
  t825 = extract<31:24>(v9384)
  t826 = extract<23:16>(v9384)
  t827 = extract<15:8>(v9384)
  t828 = extract<63:56>(v9342)
  t829 = extract<55:48>(v9342)
  t830 = extract<47:40>(v9342)
  t831 = extract<39:32>(v9342)
  t832 = extract<31:24>(v9342)
  t833 = extract<23:16>(v9342)
  t834 = extract<15:8>(v9342)
  t835 = extract<63:56>(v9376)
  t836 = extract<55:48>(v9376)
  t837 = extract<47:40>(v9376)
  t838 = extract<39:32>(v9376)
  t839 = extract<31:24>(v9376)
  t840 = extract<23:16>(v9376)
  t841 = extract<15:8>(v9376)
  t842 = extract<7:0>(v9622)
  t843 = (0x2 * extract<7:0>(v9622))
  t844 = (0x3 * extract<7:0>(v9622))
  t845 = (0x4 * extract<7:0>(v9622))
  t846 = (0x5 * extract<7:0>(v9622))
  t847 = (0x6 * extract<7:0>(v9622))
  t848 = (0x7 * extract<7:0>(v9622))
  t849 = (0x8 * extract<7:0>(v9622))
  t850 = (0x9 * extract<7:0>(v9622))
  t851 = (0xa * extract<7:0>(v9622))
  t852 = (0xb * extract<7:0>(v9622))
  t853 = (0xc * extract<7:0>(v9622))
  t854 = (0xd * extract<7:0>(v9622))
  t855 = (0xe * extract<7:0>(v9622))
  t856 = (0xf * extract<7:0>(v9622))
  t857 = (0x10 * extract<7:0>(v9622))
  t858 = (0x11 * extract<7:0>(v9622))
  t859 = (0x12 * extract<7:0>(v9622))
  t860 = (0x13 * extract<7:0>(v9622))
  t861 = (0x14 * extract<7:0>(v9622))
  t862 = (0x15 * extract<7:0>(v9622))
  t863 = (0x16 * extract<7:0>(v9622))
  t864 = (0x17 * extract<7:0>(v9622))
  t865 = (0x18 * extract<7:0>(v9622))
  t866 = (0x19 * extract<7:0>(v9622))
  t867 = (0x1a * extract<7:0>(v9622))
  t868 = (0x1b * extract<7:0>(v9622))
  t869 = (0x1c * extract<7:0>(v9622))
  t870 = (0x1d * extract<7:0>(v9622))
  t871 = (0x1e * extract<7:0>(v9622))
  t872 = (0x1f * extract<7:0>(v9622))
  t873 = (0x20 * extract<7:0>(v9622))
  t874 = (0x21 * extract<7:0>(v9622))
  t875 = (0x22 * extract<7:0>(v9622))
  t876 = (0x23 * extract<7:0>(v9622))
  t877 = (0x24 * extract<7:0>(v9622))
  t878 = (0x25 * extract<7:0>(v9622))
  t879 = (0x26 * extract<7:0>(v9622))
  t880 = (0x27 * extract<7:0>(v9622))
  t881 = (0x28 * extract<7:0>(v9622))
  t882 = (0x29 * extract<7:0>(v9622))
  t883 = (0x2a * extract<7:0>(v9622))
  t884 = (0x2b * extract<7:0>(v9622))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ba7854: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b1757d: mov rbp, rsp
    rbp = v2783;

    // 0x180b17587: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180b17593: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180b1759b: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x180b17636: sub rsi, r8
    rsi = t1;

    // 0x180b17639: imul rsi, rcx
    rsi = v2994;

    // 0x180b17647: mov rdx, rdi
    rdx = v2818;

    // 0x180b1764a: mov r13, rdi
    r13 = v2818;

    // 0x180b17650: mov rbx, rdi
    rbx = v2818;

    // 0x180b17675: mov r10, rdx
    r10 = v3008;

    // 0x180b17678: xor r10, r9
    r10 = v3062;

    // 0x180b1767f: mov rcx, r10
    rcx = v3073;

    // 0x180b17686: mov rax, r10
    rax = v3073;

    // 0x180b17690: or rdi, r8
    rdi = v3030;

    // 0x180b176a4: mov r9, rdx
    r9 = v3008;

    // 0x180b176a7: xor r9, r8
    r9 = v3120;

    // 0x180b176ae: mov rcx, r9
    rcx = v3131;

    // 0x180b176b5: mov r10, r9
    r10 = v3131;

    // 0x180b176e0: sete r14b
    r14 = t2;

    // 0x180b176f2: mov r10, rdx
    r10 = v3008;

    // 0x180b176f5: xor r10, r9
    r10 = v3204;

    // 0x180b176fc: mov rcx, r10
    rcx = v3215;

    // 0x180b17703: mov r11, r10
    r11 = v3215;

    // 0x180b1772f: mov r15, r9
    r15 = v3290;

    // 0x180b17743: mov r10, rdx
    r10 = v3008;

    // 0x180b17746: xor r10, r9
    r10 = v3305;

    // 0x180b1774d: mov rcx, r10
    rcx = v3316;

    // 0x180b17754: mov r11, r10
    r11 = v3316;

    // 0x180b17792: imul r8, rcx
    r8 = v3173;

    // 0x180b17796: mov r14, rcx
    r14 = v3395;

    // 0x180b177a0: mov r9, r11
    r9 = v3408;

    // 0x180b177ac: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180b177b7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b177c0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180b177cc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180b177d8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180b177e7: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180b177f6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180b17805: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b17823: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b17832: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180b17841: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180b1786e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180b1787d: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x180b17889: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2924;

    // 0x180b17890: or rcx, qword ptr [rbp - 0x38]
    rcx = v2954;

    // 0x180b17894: imul r9, rcx
    r9 = v3428;

    // 0x180b178ff: or rdi, rsi
    rdi = v3755;

    // 0x180b17909: mov rsi, r15
    rsi = v3794;

    // 0x180b1790f: imul rsi, r14
    rsi = v3798;

    // 0x180b17913: mov r8, r11
    r8 = v3408;

    // 0x180b1791f: imul r8, rcx
    r8 = v3828;

    // 0x180b1793d: or rdi, rsi
    rdi = v3861;

    // 0x180b17940: mov rsi, r15
    rsi = v3794;

    // 0x180b17946: imul rsi, r14
    rsi = v3902;

    // 0x180b1794a: mov r8, r11
    r8 = v3408;

    // 0x180b17956: imul r8, rcx
    r8 = v3932;

    // 0x180b17974: or rdi, rsi
    rdi = v3965;

    // 0x180b17977: mov rsi, r15
    rsi = v3794;

    // 0x180b1797d: imul rsi, r14
    rsi = v4006;

    // 0x180b17981: mov r8, r11
    r8 = v3408;

    // 0x180b1798d: imul r8, rcx
    r8 = v4036;

    // 0x180b179ad: or r9, rsi
    r9 = v4050;

    // 0x180b179b0: mov rsi, r15
    rsi = v3794;

    // 0x180b179b6: imul rsi, r14
    rsi = v4110;

    // 0x180b179ba: mov rdi, r11
    rdi = v3408;

    // 0x180b179ce: imul rdi, rcx
    rdi = v4134;

    // 0x180b179e2: or rbx, rsi
    rbx = v4144;

    // 0x180b179e9: mov r13, r15
    r13 = v3794;

    // 0x180b179ef: mov rsi, r14
    rsi = v3406;

    // 0x180b179f2: imul r13, r14
    r13 = v4217;

    // 0x180b179f6: mov r14, r11
    r14 = v3408;

    // 0x180b179ff: imul r14, rcx
    r14 = v4241;

    // 0x180b17a03: mov r8, r15
    r8 = v3794;

    // 0x180b17a06: sub r8, rdx
    r8 = v4253;

    // 0x180b17a09: imul r8, rsi
    r8 = v4255;

    // 0x180b17a11: mov r9, rsi
    r9 = v4225;

    // 0x180b17a18: mov r15, r11
    r15 = v3408;

    // 0x180b17a1b: sub r15, rdx
    r15 = v4291;

    // 0x180b17a1e: mov r10, rdx
    r10 = v3008;

    // 0x180b17a28: imul r15, rcx
    r15 = v4314;

    // 0x180b17a36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180b17a3d: add rax, qword ptr [rbp - 0xd0]
    rax = t3;

    // 0x180b17a44: sub r11, rax
    r11 = t4;

    // 0x180b17a51: add rcx, r11
    rcx = t5;

    // 0x180b17a61: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3514;

    // 0x180b17a86: mov rsi, r8
    rsi = v4372;

    // 0x180b17a89: sub rsi, rax
    rsi = t6;

    // 0x180b17a8c: add rsi, rdx
    rsi = t7;

    // 0x180b17a8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2979;

    // 0x180b17a93: imul r8, rcx
    r8 = v4355;

    // 0x180b17a97: sub rsi, r8
    rsi = t8;

    // 0x180b17aa4: add rdx, rsi
    rdx = t9;

    // 0x180b17aa7: imul rdi, r9
    rdi = v4402;

    // 0x180b17aab: add rdx, rdi
    rdx = t10;

    // 0x180b17aae: sub rcx, r8
    rcx = t11;

    // 0x180b17ab1: add r8, rax
    r8 = t12;

    // 0x180b17ab4: imul rdx, qword ptr [rbp - 0x70]
    rdx = v4456;

    // 0x180b17ab9: sub rcx, rdx
    rcx = t13;

    // 0x180b17abc: add r8, rdx
    r8 = t14;

    // 0x180b17abf: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4484;

    // 0x180b17ac4: add r8, rcx
    r8 = t15;

    // 0x180b17acb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3633;

    // 0x180b17acf: mov rcx, rdx
    rcx = v4523;

    // 0x180b17ae0: mov r9, rdx
    r9 = v4523;

    // 0x180b17ae6: mov rbx, rcx
    rbx = v4527;

    // 0x180b17b29: mov rdi, rax
    rdi = v4628;

    // 0x180b17b2c: mov rcx, rdx
    rcx = v4629;

    // 0x180b17b2f: mov r10, rdx
    r10 = v4629;

    // 0x180b17b3e: mov rsi, r8
    rsi = v4646;

    // 0x180b17b45: mov rax, r9
    rax = v4538;

    // 0x180b17b4b: mov r12, r8
    r12 = v4646;

    // 0x180b17b56: add r8, rax
    r8 = v4661;

    // 0x180b17b66: mov rax, r9
    rax = v4700;

    // 0x180b17b69: sbb rax, rdx
    rax = v4715;

    // 0x180b17b6c: mov rax, qword ptr [rbp - 0x58]
    rax = v4197;

    // 0x180b17b81: add rdi, r8
    rdi = v4682;

    // 0x180b17b9b: add rsi, qword ptr [rbp - 0x50]
    rsi = v4600;

    // 0x180b17b9f: add rsi, r11
    rsi = v4565;

    // 0x180b17ba2: add rsi, rdx
    rsi = v4782;

    // 0x180b17ba5: add rsi, r10
    rsi = v4639;

    // 0x180b17bae: mov rdx, rcx
    rdx = v4818;

    // 0x180b17bb1: sbb rdx, r9
    rdx = v4833;

    // 0x180b17bb4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4263;

    // 0x180b17bd6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2820;

    // 0x180b17c05: or rax, rcx
    rax = v4931;

    // 0x180b17c08: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b17c0c: sub rdx, rax
    rdx = v4975;

    // 0x180b17c14: add rdx, rax
    rdx = v4968;

    // 0x180b17c24: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3540;

    // 0x180b17c4f: mov r14, qword ptr [rbp - 0x28]
    r14 = v3633;

    // 0x180b17c53: mov r8, r14
    r8 = v5038;

    // 0x180b17c56: xor r8, rsi
    r8 = v5036;

    // 0x180b17c5d: mov rcx, r8
    rcx = v5049;

    // 0x180b17c64: mov rdi, r8
    rdi = v5049;

    // 0x180b17c7b: mov r10, r14
    r10 = v5038;

    // 0x180b17c7e: xor r10, r9
    r10 = v5085;

    // 0x180b17c85: mov rcx, r10
    rcx = v5096;

    // 0x180b17c8c: mov r8, r10
    r8 = v5096;

    // 0x180b17cae: mov r10, r14
    r10 = v5038;

    // 0x180b17cb1: xor r10, r9
    r10 = v5147;

    // 0x180b17cb8: mov rcx, r10
    rcx = v5158;

    // 0x180b17cbf: mov r11, r10
    r11 = v5158;

    // 0x180b17cf7: mov r10, r14
    r10 = v5038;

    // 0x180b17cfa: xor r10, r9
    r10 = v5224;

    // 0x180b17d01: mov rcx, r10
    rcx = v5235;

    // 0x180b17d08: mov r11, r10
    r11 = v5235;

    // 0x180b17d29: imul rax, qword ptr [rbp - 0x38]
    rax = v5028;

    // 0x180b17d40: mov r10, r14
    r10 = v5038;

    // 0x180b17d43: xor r10, r8
    r10 = v5311;

    // 0x180b17d4a: mov rcx, r10
    rcx = v5322;

    // 0x180b17d51: mov r9, r10
    r9 = v5322;

    // 0x180b17d7c: mov r14, rcx
    r14 = v5383;

    // 0x180b17d8d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3566;

    // 0x180b17d94: mov r9, rbx
    r9 = v5405;

    // 0x180b17d97: xor r9, rdi
    r9 = t16;

    // 0x180b17d9a: imul r9, rdi
    r9 = t17;

    // 0x180b17d9e: mov rcx, r9
    rcx = v5416;

    // 0x180b17da1: shr rcx, 0x3c
    rcx = t18;

    // 0x180b17da5: mov r8, r9
    r8 = v5416;

    // 0x180b17da8: shr r8, 0x20
    r8 = t19;

    // 0x180b17dac: shr r8, cl
    r8 = t20;

    // 0x180b17daf: xor r8, r9
    r8 = t21;

    // 0x180b17dbc: mov r11, rbx
    r11 = v5405;

    // 0x180b17dbf: xor r11, r10
    r11 = t22;

    // 0x180b17dc2: imul r11, r10
    r11 = t23;

    // 0x180b17dc6: mov rcx, r11
    rcx = v5463;

    // 0x180b17dc9: shr rcx, 0x3c
    rcx = t24;

    // 0x180b17dcd: mov r9, r11
    r9 = v5463;

    // 0x180b17dd0: shr r9, 0x20
    r9 = t25;

    // 0x180b17dd4: shr r9, cl
    r9 = t26;

    // 0x180b17dd7: imul r8, rdi
    r8 = t27;

    // 0x180b17ddb: xor r9, r11
    r9 = t28;

    // 0x180b17dde: imul r9, r10
    r9 = t29;

    // 0x180b17de2: xor r9, r8
    r9 = t30;

    // 0x180b17def: mov r10, rbx
    r10 = v5405;

    // 0x180b17df2: mov r13, rbx
    r13 = v5405;

    // 0x180b17df5: xor r10, rdi
    r10 = t31;

    // 0x180b17df8: imul r10, rdi
    r10 = t32;

    // 0x180b17dfc: mov rcx, r10
    rcx = v5527;

    // 0x180b17dff: shr rcx, 0x3c
    rcx = t33;

    // 0x180b17e03: mov r11, r10
    r11 = v5527;

    // 0x180b17e06: shr r11, 0x20
    r11 = t34;

    // 0x180b17e0a: shr r11, cl
    r11 = t35;

    // 0x180b17e17: xor rcx, r9
    rcx = t36;

    // 0x180b17e1a: mov r9, rcx
    r9 = v5558;

    // 0x180b17e24: xor r11, r10
    r11 = t37;

    // 0x180b17e27: imul r11, rdi
    r11 = t38;

    // 0x180b17e2b: xor r11, r8
    r11 = t39;

    // 0x180b17e38: xor r10, r11
    r10 = t40;

    // 0x180b17e49: mov r14, qword ptr [rbp - 0x18]
    r14 = v2979;

    // 0x180b17e5e: sub rdi, rsi
    rdi = v5642;

    // 0x180b17e61: imul rdi, rcx
    rdi = v5644;

    // 0x180b17e65: mov rcx, r9
    rcx = v5565;

    // 0x180b17e68: or rcx, r10
    rcx = t41;

    // 0x180b17e6b: sete bl
    rbx = t42;

    // 0x180b17e78: mov r10, r13
    r10 = v5518;

    // 0x180b17e7b: xor r10, r9
    r10 = t43;

    // 0x180b17e7e: imul r10, r9
    r10 = t44;

    // 0x180b17e82: mov rcx, r10
    rcx = v5678;

    // 0x180b17e85: shr rcx, 0x3c
    rcx = t45;

    // 0x180b17e89: mov r11, r10
    r11 = v5678;

    // 0x180b17e8c: shr r11, 0x20
    r11 = t46;

    // 0x180b17e90: shr r11, cl
    r11 = t47;

    // 0x180b17e93: xor r11, r10
    r11 = t48;

    // 0x180b17e96: imul r11, r9
    r11 = t49;

    // 0x180b17e9a: and r14b, bl
    r14 = t50;

    // 0x180b17e9d: xor r11, r8
    r11 = t51;

    // 0x180b17eac: xor r9, r11
    r9 = t52;

    // 0x180b17eb6: sete cl
    rcx = t53;

    // 0x180b17eb9: mov rbx, rcx
    rbx = v5759;

    // 0x180b17ec6: mov r11, r13
    r11 = v5518;

    // 0x180b17ec9: xor r11, r10
    r11 = t54;

    // 0x180b17ecc: imul r11, r10
    r11 = t55;

    // 0x180b17ed0: mov rcx, r11
    rcx = v5774;

    // 0x180b17ed3: shr rcx, 0x3c
    rcx = t56;

    // 0x180b17ed7: mov r9, r11
    r9 = v5774;

    // 0x180b17eda: shr r9, 0x20
    r9 = t57;

    // 0x180b17ede: shr r9, cl
    r9 = t58;

    // 0x180b17ee1: movzx ecx, r14b
    rcx = t59;

    // 0x180b17ee5: and ebx, ecx
    rbx = t60;

    // 0x180b17eeb: xor r9, r11
    r9 = t61;

    // 0x180b17eee: imul r9, r10
    r9 = t62;

    // 0x180b17ef2: xor r9, r8
    r9 = t63;

    // 0x180b17ef5: add rdi, rsi
    rdi = v5652;

    // 0x180b17ef8: sub r9, rdi
    r9 = t64;

    // 0x180b17f05: mov r13, qword ptr [rbp - 0x40]
    r13 = v3449;

    // 0x180b17f09: mov r11, r13
    r11 = v5862;

    // 0x180b17f0c: xor r11, r8
    r11 = t65;

    // 0x180b17f0f: imul r11, r8
    r11 = t66;

    // 0x180b17f13: mov rcx, r11
    rcx = v5873;

    // 0x180b17f16: shr rcx, 0x3c
    rcx = t67;

    // 0x180b17f1a: mov r10, r11
    r10 = v5873;

    // 0x180b17f1d: shr r10, 0x20
    r10 = t68;

    // 0x180b17f21: shr r10, cl
    r10 = t69;

    // 0x180b17f2e: add r15, r9
    r15 = t70;

    // 0x180b17f31: xor r10, r11
    r10 = t71;

    // 0x180b17f34: imul r10, r8
    r10 = t72;

    // 0x180b17f42: mov r11, r13
    r11 = v5862;

    // 0x180b17f45: xor r11, r9
    r11 = t73;

    // 0x180b17f48: imul r11, r9
    r11 = t74;

    // 0x180b17f4c: mov rcx, r11
    rcx = v5934;

    // 0x180b17f4f: shr rcx, 0x3c
    rcx = t75;

    // 0x180b17f53: mov r8, r11
    r8 = v5934;

    // 0x180b17f56: shr r8, 0x20
    r8 = t76;

    // 0x180b17f5a: shr r8, cl
    r8 = t77;

    // 0x180b17f5d: xor r8, r11
    r8 = t78;

    // 0x180b17f60: imul r8, r9
    r8 = t79;

    // 0x180b17f64: imul r15, rbx
    r15 = t80;

    // 0x180b17f68: xor r10, r8
    r10 = t81;

    // 0x180b17f77: xor r9, r10
    r9 = t82;

    // 0x180b17f7a: sete cl
    rcx = t83;

    // 0x180b17f8a: mov r11, r13
    r11 = v5862;

    // 0x180b17f8d: xor r11, r10
    r11 = t84;

    // 0x180b17f90: imul r11, r10
    r11 = t85;

    // 0x180b17f94: mov rcx, r11
    rcx = v6021;

    // 0x180b17f97: shr rcx, 0x3c
    rcx = t86;

    // 0x180b17f9b: mov rbx, r11
    rbx = v6021;

    // 0x180b17f9e: shr rbx, 0x20
    rbx = t87;

    // 0x180b17fa2: shr rbx, cl
    rbx = t88;

    // 0x180b17faf: mov r14, qword ptr [rbp - 0x60]
    r14 = v4504;

    // 0x180b17fb7: xor rbx, r11
    rbx = t89;

    // 0x180b17fba: imul rbx, r10
    rbx = t90;

    // 0x180b17fbe: xor rbx, r8
    rbx = t91;

    // 0x180b17fcd: xor rdx, rbx
    rdx = t92;

    // 0x180b17fd0: sete cl
    rcx = t93;

    // 0x180b17fe1: mov r11, r13
    r11 = v5862;

    // 0x180b17fe4: xor r11, r10
    r11 = t94;

    // 0x180b17fe7: imul r11, r10
    r11 = t95;

    // 0x180b17feb: mov rcx, r11
    rcx = v6123;

    // 0x180b17fee: shr rcx, 0x3c
    rcx = t96;

    // 0x180b17ff2: mov rbx, r11
    rbx = v6123;

    // 0x180b17ff5: shr rbx, 0x20
    rbx = t97;

    // 0x180b17ff9: shr rbx, cl
    rbx = t98;

    // 0x180b17ffc: or rdx, r9
    rdx = t99;

    // 0x180b17fff: xor rbx, r11
    rbx = t100;

    // 0x180b18002: imul rbx, r10
    rbx = t101;

    // 0x180b18006: xor rbx, r8
    rbx = t102;

    // 0x180b18013: xor rcx, rbx
    rcx = t103;

    // 0x180b1801d: or rcx, rdx
    rcx = t104;

    // 0x180b18027: movzx r12d, byte ptr [rax + rcx]
    r12 = t105;

    // 0x180b1802c: setne r8b
    r8 = t106;

    // 0x180b18030: add r15, rdi
    r15 = t107;

    // 0x180b1803d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b18041: xor rdx, rax
    rdx = v6219;

    // 0x180b18048: mov rcx, rdx
    rcx = v6230;

    // 0x180b1804f: mov rdi, rdx
    rdi = v6230;

    // 0x180b1806b: mov r14, qword ptr [rbp - 0x70]
    r14 = v2894;

    // 0x180b1806f: and r8d, r14d
    r8 = t108;

    // 0x180b18083: sub rsi, r15
    rsi = t109;

    // 0x180b18086: imul rsi, r8
    rsi = t110;

    // 0x180b1808a: mov rcx, rdi
    rcx = v6270;

    // 0x180b1808d: sub rcx, r15
    rcx = t111;

    // 0x180b18094: sub rcx, rsi
    rcx = t112;

    // 0x180b180a1: add rdi, rcx
    rdi = t113;

    // 0x180b180ae: mov r9, r13
    r9 = v5862;

    // 0x180b180b1: xor r9, r8
    r9 = t114;

    // 0x180b180b4: imul r9, r8
    r9 = t115;

    // 0x180b180b8: mov rcx, r9
    rcx = v6373;

    // 0x180b180bb: shr rcx, 0x3c
    rcx = t116;

    // 0x180b180bf: mov rdx, r9
    rdx = v6373;

    // 0x180b180c2: shr rdx, 0x20
    rdx = t117;

    // 0x180b180c6: shr rdx, cl
    rdx = t118;

    // 0x180b180d3: mov r11, r13
    r11 = v5862;

    // 0x180b180d6: xor r11, r10
    r11 = t119;

    // 0x180b180d9: imul r11, r10
    r11 = t120;

    // 0x180b180dd: mov rcx, r11
    rcx = v6413;

    // 0x180b180e0: shr rcx, 0x3c
    rcx = t121;

    // 0x180b180e4: mov rbx, r11
    rbx = v6413;

    // 0x180b180e7: shr rbx, 0x20
    rbx = t122;

    // 0x180b180eb: shr rbx, cl
    rbx = t123;

    // 0x180b180ee: xor rdx, r9
    rdx = t124;

    // 0x180b180f1: imul rdx, r8
    rdx = t125;

    // 0x180b180f5: xor rbx, r11
    rbx = t126;

    // 0x180b180f8: imul rbx, r10
    rbx = t127;

    // 0x180b180fc: xor rbx, rdx
    rbx = t128;

    // 0x180b18109: xor rcx, rbx
    rcx = t129;

    // 0x180b1810c: mov rbx, rcx
    rbx = v6473;

    // 0x180b18120: mov r9, r13
    r9 = v5862;

    // 0x180b18123: xor r9, r8
    r9 = t130;

    // 0x180b18126: imul r9, r8
    r9 = t131;

    // 0x180b1812a: mov rcx, r9
    rcx = v6504;

    // 0x180b1812d: shr rcx, 0x3c
    rcx = t132;

    // 0x180b18131: mov r10, r9
    r10 = v6504;

    // 0x180b18134: shr r10, 0x20
    r10 = t133;

    // 0x180b18138: shr r10, cl
    r10 = t134;

    // 0x180b1813b: xor r10, r9
    r10 = t135;

    // 0x180b1813e: imul r10, r8
    r10 = t136;

    // 0x180b18142: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4225;

    // 0x180b1814d: imul rdi, rcx
    rdi = v6354;

    // 0x180b18151: xor r10, rdx
    r10 = t137;

    // 0x180b18160: xor r9, r10
    r9 = t138;

    // 0x180b18163: sete cl
    rcx = t139;

    // 0x180b18177: mov r8, r13
    r8 = v5862;

    // 0x180b1817a: xor r8, r10
    r8 = t140;

    // 0x180b1817d: imul r8, r10
    r8 = t141;

    // 0x180b18181: mov rcx, r8
    rcx = v6615;

    // 0x180b18184: shr rcx, 0x3c
    rcx = t142;

    // 0x180b18188: mov r11, r8
    r11 = v6615;

    // 0x180b1818b: shr r11, 0x20
    r11 = t143;

    // 0x180b1818f: shr r11, cl
    r11 = t144;

    // 0x180b18192: xor r11, r8
    r11 = t145;

    // 0x180b18195: imul r11, r10
    r11 = t146;

    // 0x180b18199: xor r11, rdx
    r11 = t147;

    // 0x180b181a6: xor rdx, r11
    rdx = t148;

    // 0x180b181b0: or r9, rbx
    r9 = t149;

    // 0x180b181b5: or r9, rdx
    r9 = t150;

    // 0x180b181b8: setne cl
    rcx = t151;

    // 0x180b181bb: mov r10d, ecx
    r10 = t152;

    // 0x180b181ce: mov r9, r12
    r9 = v6207;

    // 0x180b181d1: xor r9, rdx
    r9 = t153;

    // 0x180b181d4: imul r9, rdx
    r9 = t154;

    // 0x180b181d8: mov rcx, r9
    rcx = v6726;

    // 0x180b181db: shr rcx, 0x3c
    rcx = t155;

    // 0x180b181df: mov rbx, r9
    rbx = v6726;

    // 0x180b181e2: shr rbx, 0x20
    rbx = t156;

    // 0x180b181e6: shr rbx, cl
    rbx = t157;

    // 0x180b181e9: xor rbx, r9
    rbx = t158;

    // 0x180b181ec: imul rbx, rdx
    rbx = t159;

    // 0x180b181fa: mov r9, r12
    r9 = v6207;

    // 0x180b181fd: mov r14, r12
    r14 = v6207;

    // 0x180b18200: xor r9, rdx
    r9 = t160;

    // 0x180b18203: imul r9, rdx
    r9 = t161;

    // 0x180b18207: mov rcx, r9
    rcx = v6779;

    // 0x180b1820a: shr rcx, 0x3c
    rcx = t162;

    // 0x180b1820e: mov r11, r9
    r11 = v6779;

    // 0x180b18211: shr r11, 0x20
    r11 = t163;

    // 0x180b18215: shr r11, cl
    r11 = t164;

    // 0x180b18218: xor r11, r9
    r11 = t165;

    // 0x180b1821b: imul r11, rdx
    r11 = t166;

    // 0x180b1821f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2954;

    // 0x180b18226: and ecx, r10d
    rcx = t167;

    // 0x180b1822d: lea rdx, [rsi + rdi]
    rdx = t168;

    // 0x180b18231: add rdx, r15
    rdx = t169;

    // 0x180b1823e: sub r9, rdx
    r9 = t170;

    // 0x180b18241: imul r9, rcx
    r9 = t171;

    // 0x180b18245: xor rbx, r11
    rbx = t172;

    // 0x180b18255: sete r12b
    r12 = t173;

    // 0x180b18267: mov rbx, r14
    rbx = v6770;

    // 0x180b1826a: mov rax, r14
    rax = v6770;

    // 0x180b1826d: xor rbx, r10
    rbx = t174;

    // 0x180b18270: imul rbx, r10
    rbx = t175;

    // 0x180b18274: mov rcx, rbx
    rcx = v6902;

    // 0x180b18277: shr rcx, 0x3c
    rcx = t176;

    // 0x180b1827b: mov r14, rbx
    r14 = v6902;

    // 0x180b1827e: shr r14, 0x20
    r14 = t177;

    // 0x180b18282: shr r14, cl
    r14 = t178;

    // 0x180b18285: xor r14, rbx
    r14 = t179;

    // 0x180b18288: imul r14, r10
    r14 = t180;

    // 0x180b1828c: xor r14, r11
    r14 = t181;

    // 0x180b1829f: sete r10b
    r10 = t182;

    // 0x180b182a3: mov r13, r10
    r13 = v6966;

    // 0x180b182b7: mov rbx, rax
    rbx = v6893;

    // 0x180b182c1: xor rbx, r10
    rbx = t183;

    // 0x180b182c4: imul rbx, r10
    rbx = t184;

    // 0x180b182c8: mov rcx, rbx
    rcx = v7003;

    // 0x180b182cb: shr rcx, 0x3c
    rcx = t185;

    // 0x180b182cf: mov r15, rbx
    r15 = v7003;

    // 0x180b182d2: shr r15, 0x20
    r15 = t186;

    // 0x180b182d6: shr r15, cl
    r15 = t187;

    // 0x180b182d9: xor r15, rbx
    r15 = t188;

    // 0x180b182dc: imul r15, r10
    r15 = t189;

    // 0x180b182e0: mov r14d, r12d
    r14 = t190;

    // 0x180b182e3: and r14b, r13b
    r14 = t191;

    // 0x180b182e6: and r14b, r8b
    r14 = t192;

    // 0x180b182e9: xor r15, r11
    r15 = t193;

    // 0x180b182fb: sete bl
    rbx = t194;

    // 0x180b1830e: xor rax, r10
    rax = t195;

    // 0x180b18311: imul rax, r10
    rax = t196;

    // 0x180b18315: mov rcx, rax
    rcx = v7102;

    // 0x180b18318: shr rcx, 0x3c
    rcx = t197;

    // 0x180b1831c: mov r12, rax
    r12 = v7102;

    // 0x180b1831f: shr r12, 0x20
    r12 = t198;

    // 0x180b18323: shr r12, cl
    r12 = t199;

    // 0x180b18326: xor r12, rax
    r12 = t200;

    // 0x180b18329: imul r12, r10
    r12 = t201;

    // 0x180b1832d: xor r12, r11
    r12 = t202;

    // 0x180b18330: sub r12, qword ptr [rbp - 0x80]
    r12 = t203;

    // 0x180b18334: sub r12, rsi
    r12 = t204;

    // 0x180b18337: sub r12, rdi
    r12 = t205;

    // 0x180b1833a: sub r12, r9
    r12 = t206;

    // 0x180b18347: add rax, r12
    rax = t207;

    // 0x180b1834a: add rdx, qword ptr [rbp - 0xe8]
    rdx = t208;

    // 0x180b18351: add rdx, r9
    rdx = t209;

    // 0x180b1835e: add rcx, rdx
    rcx = t210;

    // 0x180b18361: movzx edx, r14b
    rdx = t211;

    // 0x180b18365: and edx, ebx
    rdx = t212;

    // 0x180b18367: imul rax, rdx
    rax = t213;

    // 0x180b1836b: mov r13, rdx
    r13 = v7222;

    // 0x180b18375: add rcx, rax
    rcx = t214;

    // 0x180b1837c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3501;

    // 0x180b18383: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3475;

    // 0x180b1838a: sub rdi, rdx
    rdi = t215;

    // 0x180b1838d: mov rax, qword ptr [rbp - 0x28]
    rax = v5383;

    // 0x180b18391: or rax, qword ptr [rbp - 0x20]
    rax = v5624;

    // 0x180b1839c: or rax, qword ptr [rbp - 0x58]
    rax = t216;

    // 0x180b183a0: mov rcx, rax
    rcx = v7297;

    // 0x180b183a3: imul rcx, rdi
    rcx = t217;

    // 0x180b183b1: mov r8, qword ptr [rbp - 0x10]
    r8 = v2820;

    // 0x180b183b8: lea r9, [rdx + rcx]
    r9 = t218;

    // 0x180b183bc: sub rsi, r9
    rsi = t219;

    // 0x180b183c9: add rdx, rsi
    rdx = t220;

    // 0x180b183cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6291;

    // 0x180b183d3: imul rdx, r15
    rdx = t221;

    // 0x180b183d7: add rcx, rdx
    rcx = t222;

    // 0x180b183da: sub rdi, rcx
    rdi = t223;

    // 0x180b183f7: mov r12, rsi
    r12 = v7374;

    // 0x180b18401: add rdx, r9
    rdx = t224;

    // 0x180b18404: mov r8, qword ptr [rbp - 0x30]
    r8 = v6546;

    // 0x180b18408: imul rdi, r8
    rdi = v7355;

    // 0x180b1840c: add rdx, rdi
    rdx = t225;

    // 0x180b18419: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6893;

    // 0x180b18420: mov rsi, r14
    rsi = v7419;

    // 0x180b18423: xor rsi, r9
    rsi = t226;

    // 0x180b18426: imul rsi, r9
    rsi = t227;

    // 0x180b1842a: mov rcx, rsi
    rcx = v7430;

    // 0x180b1842d: shr rcx, 0x3c
    rcx = t228;

    // 0x180b18431: mov r10, rsi
    r10 = v7430;

    // 0x180b18434: shr r10, 0x20
    r10 = t229;

    // 0x180b18438: shr r10, cl
    r10 = t230;

    // 0x180b1843b: xor r10, rsi
    r10 = t231;

    // 0x180b18448: xor r14, r11
    r14 = t232;

    // 0x180b1844b: imul r14, r11
    r14 = t233;

    // 0x180b1844f: mov rcx, r14
    rcx = v7475;

    // 0x180b18452: shr rcx, 0x3c
    rcx = t234;

    // 0x180b18456: mov rbx, r14
    rbx = v7475;

    // 0x180b18459: shr rbx, 0x20
    rbx = t235;

    // 0x180b1845d: shr rbx, cl
    rbx = t236;

    // 0x180b18460: imul r10, r9
    r10 = t237;

    // 0x180b18464: xor rbx, r14
    rbx = t238;

    // 0x180b18467: imul rbx, r11
    rbx = t239;

    // 0x180b1846b: xor rbx, r10
    rbx = t240;

    // 0x180b18478: xor r9, rbx
    r9 = t241;

    // 0x180b18485: add rcx, r9
    rcx = t242;

    // 0x180b18488: mov r14, r12
    r14 = v7382;

    // 0x180b1848b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3553;

    // 0x180b18492: xor r14, r10
    r14 = t243;

    // 0x180b1849c: sub r14, rdx
    r14 = t244;

    // 0x180b1849f: mov r9, qword ptr [rbp - 0x40]
    r9 = v6824;

    // 0x180b184a3: imul r14, r9
    r14 = t245;

    // 0x180b184a7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3540;

    // 0x180b184ae: mov r11, rsi
    r11 = v7581;

    // 0x180b184be: lea r12, [rcx + rsi]
    r12 = t246;

    // 0x180b184c2: and r12, rdi
    r12 = t247;

    // 0x180b184c5: mov rdi, rsi
    rdi = v7581;

    // 0x180b184d0: shr rcx, 0x24
    rcx = t248;

    // 0x180b184d7: adc ecx, edi
    rcx = t249;

    // 0x180b184d9: shl rcx, 0x24
    rcx = t250;

    // 0x180b184dd: sub r12, rdx
    r12 = t251;

    // 0x180b184e0: sub r12, r14
    r12 = t252;

    // 0x180b184e3: add r12, rcx
    r12 = t253;

    // 0x180b184e6: add r14, rdx
    r14 = t254;

    // 0x180b184e9: imul r12, r13
    r12 = t255;

    // 0x180b184ed: add r14, r12
    r14 = t256;

    // 0x180b184fa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2820;

    // 0x180b1850e: xor r11, r10
    r11 = t257;

    // 0x180b18511: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3488;

    // 0x180b18518: sub rcx, r11
    rcx = t258;

    // 0x180b1851b: imul rax, rcx
    rax = t259;

    // 0x180b1851f: mov rsi, rcx
    rsi = v7728;

    // 0x180b1852f: add r11, rax
    r11 = t260;

    // 0x180b18532: sub rcx, r11
    rcx = t261;

    // 0x180b1853f: add rdx, rcx
    rdx = t262;

    // 0x180b18542: mov r13, r15
    r13 = v7341;

    // 0x180b18545: imul rdx, r15
    rdx = t263;

    // 0x180b18549: add rax, rdx
    rax = t264;

    // 0x180b1854c: sub rsi, rax
    rsi = t265;

    // 0x180b1854f: add rdx, r11
    rdx = t266;

    // 0x180b18552: imul rsi, r8
    rsi = v7791;

    // 0x180b18556: add rdx, rsi
    rdx = t267;

    // 0x180b18563: xor rax, rbx
    rax = t268;

    // 0x180b18570: add r12, rax
    r12 = t269;

    // 0x180b18573: mov rax, r12
    rax = v7830;

    // 0x180b18576: and rax, r10
    rax = t270;

    // 0x180b18579: add rax, rax
    rax = t271;

    // 0x180b1857c: lea rdi, [r12 + r10]
    rdi = t272;

    // 0x180b18580: mov r11, rdi
    r11 = v7855;

    // 0x180b18583: sub rdi, rax
    rdi = t273;

    // 0x180b18586: mov rcx, r10
    rcx = v7547;

    // 0x180b18589: mov r15, r10
    r15 = v7547;

    // 0x180b1858c: shr rcx, 0x23
    rcx = t274;

    // 0x180b18590: mov rsi, r12
    rsi = v7830;

    // 0x180b18593: mov rax, r12
    rax = v7830;

    // 0x180b18596: shr r12, 0x23
    r12 = t275;

    // 0x180b1859a: and ecx, r12d
    rcx = t276;

    // 0x180b1859d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3527;

    // 0x180b185a4: sub r8, rdx
    r8 = t277;

    // 0x180b185a7: imul r8, r9
    r8 = t278;

    // 0x180b185ab: mov r10, r9
    r10 = v7575;

    // 0x180b185b8: and rsi, r9
    rsi = t279;

    // 0x180b185bb: and r11, r9
    r11 = t280;

    // 0x180b185be: mov r12, r15
    r12 = v7869;

    // 0x180b185c1: shr r12, 0x24
    r12 = t281;

    // 0x180b185c5: shr rax, 0x24
    rax = t282;

    // 0x180b185cc: adc eax, r12d
    rax = t283;

    // 0x180b185cf: and rdi, r9
    rdi = t284;

    // 0x180b185d5: sbb eax, ecx
    rax = t285;

    // 0x180b185d7: add r8, rdx
    r8 = t286;

    // 0x180b185da: shl rax, 0x24
    rax = t287;

    // 0x180b185de: sub rdi, r8
    rdi = t288;

    // 0x180b185e1: add rdi, rax
    rdi = t289;

    // 0x180b185e4: mov r15, qword ptr [rbp - 0x108]
    r15 = v7222;

    // 0x180b185eb: imul rdi, r15
    rdi = t290;

    // 0x180b185ef: add rdi, r8
    rdi = t291;

    // 0x180b185f2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5741;

    // 0x180b185f9: or rsi, qword ptr [rbp - 0x148]
    rsi = t292;

    // 0x180b18600: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x180b18606: mov r11, qword ptr [rbp - 0x78]
    r11 = v2805;

    // 0x180b1860a: mov rcx, r11
    rcx = v8044;

    // 0x180b1860d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3618;

    // 0x180b18614: sub rcx, rdx
    rcx = t293;

    // 0x180b18617: mov r8, qword ptr [rbp - 0x30]
    r8 = v6546;

    // 0x180b1861b: mov r9, r8
    r9 = v8058;

    // 0x180b1861e: or r9, r13
    r9 = t294;

    // 0x180b18621: mov r12b, byte ptr [rbp - 2]
    r12 = t295;

    // 0x180b18628: or rsi, qword ptr [rbp - 0x150]
    rsi = t296;

    // 0x180b1862f: setne sil
    rsi = t297;

    // 0x180b18633: or sil, r12b
    rsi = t297;

    // 0x180b18636: and sil, al
    rsi = t298;

    // 0x180b18639: movzx eax, sil
    rax = t299;

    // 0x180b1863d: or rax, r9
    rax = t300;

    // 0x180b18640: imul rax, rcx
    rax = t301;

    // 0x180b18644: mov rsi, r11
    rsi = v8044;

    // 0x180b18647: and rsi, 0xffffffffffffff00
    rsi = t302;

    // 0x180b1864e: sub rsi, rdx
    rsi = t303;

    // 0x180b18651: add rsi, qword ptr [rbp - 0xb0]
    rsi = t304;

    // 0x180b18658: lea rcx, [rax + rdx]
    rcx = t305;

    // 0x180b1865c: sub rsi, rax
    rsi = t306;

    // 0x180b1865f: mov rax, r15
    rax = v8017;

    // 0x180b18662: or rax, r10
    rax = t307;

    // 0x180b18665: imul rsi, rax
    rsi = t308;

    // 0x180b18669: add rsi, rcx
    rsi = t309;

    // 0x180b18670: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6099;

    // 0x180b18674: and cl, byte ptr [rbp - 0x60]
    rcx = t310;

    // 0x180b18677: movzx ecx, cl
    rcx = t311;

    // 0x180b1867a: and ecx, dword ptr [rbp - 0x18]
    rcx = t312;

    // 0x180b1867d: or rcx, qword ptr [rbp - 0x98]
    rcx = v8197;

    // 0x180b18684: or rcx, r8
    rcx = t313;

    // 0x180b18687: or rcx, rax
    rcx = t314;

    // 0x180b1868a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3501;

    // 0x180b18691: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3008;

    // 0x180b18695: sub rax, rdx
    rax = v8225;

    // 0x180b18698: imul rcx, rax
    rcx = t315;

    // 0x180b186a6: xor rax, rbx
    rax = t316;

    // 0x180b186b3: add r11, rax
    r11 = t317;

    // 0x180b186b6: add rcx, rdx
    rcx = v8237;

    // 0x180b186b9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3514;

    // 0x180b186c0: mov rax, rdx
    rax = v8268;

    // 0x180b186d0: lea r12, [r11 + rdx]
    r12 = t318;

    // 0x180b186d4: and r12, rsi
    r12 = t319;

    // 0x180b186db: shr r11, 0x24
    r11 = t320;

    // 0x180b186e2: adc r11d, edx
    r11 = t321;

    // 0x180b186e5: shl r11, 0x24
    r11 = t322;

    // 0x180b186e9: or r11, r12
    r11 = t323;

    // 0x180b186ec: mov rax, r11
    rax = v8328;

    // 0x180b186ef: mov r13, qword ptr [rbp - 0x90]
    r13 = v3540;

    // 0x180b186f6: sub rax, r13
    rax = t324;

    // 0x180b186f9: mov r8, r15
    r8 = v8017;

    // 0x180b186fc: imul rax, r15
    rax = t325;

    // 0x180b18700: add rax, r13
    rax = t326;

    // 0x180b18703: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7549;

    // 0x180b1870a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3553;

    // 0x180b18711: sub r10, rsi
    r10 = t327;

    // 0x180b18716: mov r15, qword ptr [rbp - 0x120]
    r15 = v6664;

    // 0x180b1871d: or r15, qword ptr [rbp - 0x128]
    r15 = t328;

    // 0x180b18724: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x180b1872b: mov r15, qword ptr [rbp - 0x48]
    r15 = v7246;

    // 0x180b18740: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8164;

    // 0x180b1875c: sete dl
    rdx = t329;

    // 0x180b1875f: mov rax, qword ptr [rbp - 0x130]
    rax = v6591;

    // 0x180b18766: and eax, edx
    rax = t330;

    // 0x180b18768: or rax, qword ptr [rbp - 0x1b8]
    rax = v8466;

    // 0x180b1876f: or rax, r8
    rax = t331;

    // 0x180b18772: mov r14, r8
    r14 = v8347;

    // 0x180b18775: imul rax, r10
    rax = t332;

    // 0x180b18779: add rax, rsi
    rax = t333;

    // 0x180b1878e: xor rax, rbx
    rax = t334;

    // 0x180b1879b: add rcx, rax
    rcx = t335;

    // 0x180b1879e: mov rax, rcx
    rax = v8523;

    // 0x180b187ab: and rax, rdx
    rax = t336;

    // 0x180b187ae: mov r8, r13
    r8 = v8337;

    // 0x180b187b1: lea rsi, [rcx + r13]
    rsi = t337;

    // 0x180b187b5: and rsi, rdx
    rsi = t338;

    // 0x180b187b8: mov r13, rdx
    r13 = v8533;

    // 0x180b187bb: shr rcx, 0x24
    rcx = t339;

    // 0x180b187c2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7605;

    // 0x180b187c6: adc ecx, edi
    rcx = t340;

    // 0x180b187c8: shl rcx, 0x24
    rcx = t341;

    // 0x180b187cc: mov rax, qword ptr [rbp - 0xc0]
    rax = v3566;

    // 0x180b187d3: sub rsi, rax
    rsi = t342;

    // 0x180b187d6: add rsi, rcx
    rsi = t343;

    // 0x180b187d9: imul rsi, r14
    rsi = t344;

    // 0x180b187dd: add rsi, rax
    rsi = t345;

    // 0x180b187e8: mov r10, qword ptr [rbp - 0x58]
    r10 = v5808;

    // 0x180b187ec: or r9, r10
    r9 = t346;

    // 0x180b187ef: or r9, qword ptr [rbp - 0x88]
    r9 = t347;

    // 0x180b187f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2820;

    // 0x180b18800: mov rax, qword ptr [rbp - 0x160]
    rax = v4874;

    // 0x180b1880a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3008;

    // 0x180b1880e: sub rcx, rax
    rcx = v8671;

    // 0x180b18815: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7374;

    // 0x180b1881c: sub rdx, rax
    rdx = v8685;

    // 0x180b1881f: add rax, rcx
    rax = v8681;

    // 0x180b18822: sub rdx, rcx
    rdx = v8687;

    // 0x180b18825: mov r15, qword ptr [rbp - 0x40]
    r15 = v6824;

    // 0x180b18829: imul rdx, r15
    rdx = t348;

    // 0x180b1882d: add rdx, rax
    rdx = v8713;

    // 0x180b18830: sub r11, rdx
    r11 = t349;

    // 0x180b18833: imul r11, r14
    r11 = t350;

    // 0x180b18837: add r11, rdx
    r11 = t351;

    // 0x180b1884c: xor rax, rbx
    rax = t352;

    // 0x180b18859: add rcx, rax
    rcx = t353;

    // 0x180b1885c: mov rax, rcx
    rax = v8767;

    // 0x180b1885f: and rax, r13
    rax = t354;

    // 0x180b18862: mov rdx, r8
    rdx = v8542;

    // 0x180b18865: add rdx, rcx
    rdx = t355;

    // 0x180b18868: and rdx, r13
    rdx = t356;

    // 0x180b1886b: shr rcx, 0x24
    rcx = t357;

    // 0x180b18872: adc ecx, edi
    rcx = t358;

    // 0x180b18874: shl rcx, 0x24
    rcx = t359;

    // 0x180b18878: mov rax, qword ptr [rbp - 0x188]
    rax = v3579;

    // 0x180b1887f: sub rdx, rax
    rdx = t360;

    // 0x180b18882: add rdx, rcx
    rdx = t361;

    // 0x180b18885: imul rdx, r14
    rdx = t362;

    // 0x180b18889: add rdx, rax
    rdx = t363;

    // 0x180b1888c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3605;

    // 0x180b188a4: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3592;

    // 0x180b188c6: mov eax, dword ptr [rbp - 0x18]
    rax = t364;

    // 0x180b188c9: and al, byte ptr [rbp - 0x60]
    rax = t365;

    // 0x180b188cc: movzx eax, al
    rax = t366;

    // 0x180b188cf: mov r8, qword ptr [rbp - 0x50]
    r8 = v6099;

    // 0x180b188d3: and r8d, eax
    r8 = t367;

    // 0x180b188d6: or r8, qword ptr [rbp - 0x98]
    r8 = v8930;

    // 0x180b188e6: mov rax, qword ptr [rbp - 0x70]
    rax = v2894;

    // 0x180b188ef: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3290;

    // 0x180b188f8: mov eax, dword ptr [rbp - 0x9c]
    rax = t368;

    // 0x180b188fe: and al, byte ptr [rbp - 1]
    rax = t369;

    // 0x180b18901: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2954;

    // 0x180b18905: and al, dl
    rax = t370;

    // 0x180b18907: movzx eax, al
    rax = t371;

    // 0x180b1890a: mov r9, qword ptr [rbp - 0x138]
    r9 = v6966;

    // 0x180b18911: and r9d, eax
    r9 = t372;

    // 0x180b18914: mov eax, dword ptr [rbp - 0xa0]
    rax = t373;

    // 0x180b1891a: and al, dl
    rax = t374;

    // 0x180b1891c: movzx eax, al
    rax = t375;

    // 0x180b1891f: or rax, r8
    rax = t376;

    // 0x180b18922: or rax, rsi
    rax = t377;

    // 0x180b18925: or rax, r9
    rax = t378;

    // 0x180b18928: imul rdi, rax
    rdi = t379;

    // 0x180b1892c: mul rcx
    rax = t380;
    rdx = t381;

    // 0x180b1892f: add rdx, rdi
    rdx = t382;

    // 0x180b18932: add rax, qword ptr [rbp - 0x1a0]
    rax = t383;

    // 0x180b18939: adc rdx, qword ptr [rbp - 0x1a8]
    rdx = t384;

    // 0x180b1897a: mov rax, qword ptr [rbp - 0x28]
    rax = v5383;

    // 0x180b18982: add rcx, qword ptr [rbp - 0x1c0]
    rcx = v3462;

    // 0x180b18989: mov rsi, r10
    rsi = v8629;

    // 0x180b1898c: or rsi, qword ptr [rbp - 0x20]
    rsi = t385;

    // 0x180b189a8: add rax, rdx
    rax = v9156;

    // 0x180b189ab: imul rax, rsi
    rax = t386;

    // 0x180b189af: sub rdx, rax
    rdx = t387;

    // 0x180b189bc: add rsi, rdx
    rsi = t388;

    // 0x180b189bf: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t389;

    // 0x180b189c7: sub rdx, rsi
    rdx = t390;

    // 0x180b189d4: add rdi, rdx
    rdi = t391;

    // 0x180b189d7: imul rdi, qword ptr [rbp - 0x30]
    rdi = v9202;

    // 0x180b189dc: sub rdx, rdi
    rdx = t392;

    // 0x180b189e9: add r8, rdx
    r8 = t393;

    // 0x180b189ec: imul r8, r15
    r8 = t394;

    // 0x180b189f0: sub rdx, r8
    rdx = t395;

    // 0x180b189fd: add r9, rdx
    r9 = t396;

    // 0x180b18a00: imul r9, r14
    r9 = t397;

    // 0x180b18a04: add rax, rcx
    rax = t398;

    // 0x180b18a07: add rax, rsi
    rax = t399;

    // 0x180b18a0a: add rax, rdi
    rax = t400;

    // 0x180b18a0d: add rax, r8
    rax = t401;

    // 0x180b18a10: add rax, r9
    rax = t402;

    // 0x180b18a1d: add rcx, rax
    rcx = t403;

    // 0x180b18a20: add rcx, qword ptr [rbp - 0x48]
    rcx = t404;

    // 0x180b18a2b: pop rbp
    rbp = v2057;

    // 0x1803bb80c: mov rsp, r12
    rsp = v8389;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7690;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8023;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8426;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8260;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8353;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8493;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8610;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8737;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8854;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t405;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v9356;

    // 0x180198970: mov r8, rcx
    r8 = v9356;

    // 0x180198973: imul r8, rax
    r8 = t406;

    // 0x180198977: mov r14, r8
    r14 = v9495;

    // 0x18019897a: shr r14, 0x20
    r14 = t407;

    // 0x18019897e: mov rcx, r8
    rcx = v9495;

    // 0x180198981: shr rcx, 0x3c
    rcx = t408;

    // 0x180198985: shr r14, cl
    r14 = t409;

    // 0x180198988: mov rsi, rdx
    rsi = v9358;

    // 0x18019898b: xor r14, r8
    r14 = t410;

    // 0x18019898e: imul r14, rax
    r14 = t411;

    // 0x180198992: xor r14, rdi
    r14 = t412;

    // 0x18019899f: imul rax, r14
    rax = t413;

    // 0x1801989aa: neg rax
    rax = t414;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t415;

    // 0x1801989c6: neg rax
    rax = t416;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t417;

    // 0x1801989e2: neg rax
    rax = t418;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t419;

    // 0x180198a01: xor r8, rdi
    r8 = t420;

    // 0x180198a04: xor r8, rax
    r8 = t421;

    // 0x180198a11: imul rax, r14
    rax = t422;

    // 0x180198a1c: sub r9, rax
    r9 = t423;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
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
    *(uint8_t*)0x7fff001fee7f = t431;
    *(uint8_t*)0x7fff001fee7e = t432;
    *(uint8_t*)0x7fff001fee7d = t433;
    *(uint8_t*)0x7fff001fee7c = t434;
    *(uint8_t*)0x7fff001fee7b = t435;
    *(uint8_t*)0x7fff001fee7a = t436;
    *(uint8_t*)0x7fff001fee79 = t437;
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
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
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
    *(uint8_t*)0x7fff001feebf = t445;
    *(uint8_t*)0x7fff001feebe = t446;
    *(uint8_t*)0x7fff001feebd = t447;
    *(uint8_t*)0x7fff001feebc = t448;
    *(uint8_t*)0x7fff001feebb = t449;
    *(uint8_t*)0x7fff001feeba = t450;
    *(uint8_t*)0x7fff001feeb9 = t451;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t452;
    *(uint8_t*)0x7fff001feec6 = t453;
    *(uint8_t*)0x7fff001feec5 = t454;
    *(uint8_t*)0x7fff001feec4 = t455;
    *(uint8_t*)0x7fff001feec3 = t456;
    *(uint8_t*)0x7fff001feec2 = t457;
    *(uint8_t*)0x7fff001feec1 = t458;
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
    *(uint8_t*)0x7fff001feee7 = t459;
    *(uint8_t*)0x7fff001feee6 = t460;
    *(uint8_t*)0x7fff001feee5 = t461;
    *(uint8_t*)0x7fff001feee4 = t462;
    *(uint8_t*)0x7fff001feee3 = t463;
    *(uint8_t*)0x7fff001feee2 = t464;
    *(uint8_t*)0x7fff001feee1 = t465;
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
    *(uint8_t*)0x7fff001feeff = t466;
    *(uint8_t*)0x7fff001feefe = t467;
    *(uint8_t*)0x7fff001feefd = t468;
    *(uint8_t*)0x7fff001feefc = t469;
    *(uint8_t*)0x7fff001feefb = t470;
    *(uint8_t*)0x7fff001feefa = t471;
    *(uint8_t*)0x7fff001feef9 = t472;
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
    *(uint8_t*)0x7fff001fef0f = t473;
    *(uint8_t*)0x7fff001fef0e = t474;
    *(uint8_t*)0x7fff001fef0d = t475;
    *(uint8_t*)0x7fff001fef0c = t476;
    *(uint8_t*)0x7fff001fef0b = t477;
    *(uint8_t*)0x7fff001fef0a = t478;
    *(uint8_t*)0x7fff001fef09 = t479;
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
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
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
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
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
    *(uint8_t*)0x7fff001fef7f = t494;
    *(uint8_t*)0x7fff001fef7e = t495;
    *(uint8_t*)0x7fff001fef7d = t496;
    *(uint8_t*)0x7fff001fef7c = t497;
    *(uint8_t*)0x7fff001fef7b = t498;
    *(uint8_t*)0x7fff001fef7a = t499;
    *(uint8_t*)0x7fff001fef79 = t500;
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
    *(uint8_t*)0x7fff001fefbf = t501;
    *(uint8_t*)0x7fff001fefbe = t502;
    *(uint8_t*)0x7fff001fefbd = t503;
    *(uint8_t*)0x7fff001fefbc = t504;
    *(uint8_t*)0x7fff001fefbb = t505;
    *(uint8_t*)0x7fff001fefba = t506;
    *(uint8_t*)0x7fff001fefb9 = t507;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406c9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ba7865: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ba7873: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ba7888: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180b1757c: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b1758f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t508;
    *(uint8_t*)0x7fff001fedbe = t509;
    *(uint8_t*)0x7fff001fedbd = t510;
    *(uint8_t*)0x7fff001fedbc = t511;
    *(uint8_t*)0x7fff001fedbb = t512;
    *(uint8_t*)0x7fff001fedba = t513;
    *(uint8_t*)0x7fff001fedb9 = t514;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x180b175a3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa6;
    *(uint8_t*)0x7fff001fee26 = 0xca;
    *(uint8_t*)0x7fff001fee25 = 0xac;
    *(uint8_t*)0x7fff001fee24 = 0x46;
    *(uint8_t*)0x7fff001fee23 = 0x59;
    *(uint8_t*)0x7fff001fee22 = 0x5a;
    *(uint8_t*)0x7fff001fee21 = 0xe5;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x180b175b3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5d60107bfd5d87b;

    // 0x180b175b9: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2850;

    // 0x180b175ca: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x332135450c09e33b;

    // 0x180b175cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b175dd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1e22b555cf33f3a4;

    // 0x180b175e3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2894;

    // 0x180b175f3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1e22b555cf33f3a3;

    // 0x180b175f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2924;

    // 0x180b1760c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5d60107bfd5d87c;

    // 0x180b17612: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2954;

    // 0x180b17620: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x332135450c09e33c;

    // 0x180b1762b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2979;

    // 0x180b1765e: cmp r8, 0x5c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b176dd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b176e4: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b17717: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3116;

    // 0x180b17728: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17732: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3290;

    // 0x180b17778: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17785: mov dword ptr [rbp - 0xa4], r9d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x180b177b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x88;
    *(uint8_t*)0x7fff001fed4e = 0x65;
    *(uint8_t*)0x7fff001fed4d = 0x6b;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0xb3;
    *(uint8_t*)0x7fff001fed4a = 0xfc;
    *(uint8_t*)0x7fff001fed49 = 0xbe;
    *(uint64_t*)0x7fff001fed48 = v3436;

    // 0x180b177bc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t515;
    *(uint8_t*)0x7fff001fedf6 = t516;
    *(uint8_t*)0x7fff001fedf5 = t517;
    *(uint8_t*)0x7fff001fedf4 = t518;
    *(uint8_t*)0x7fff001fedf3 = t519;
    *(uint8_t*)0x7fff001fedf2 = t520;
    *(uint8_t*)0x7fff001fedf1 = t521;
    *(uint64_t*)0x7fff001fedf0 = v3449;

    // 0x180b177c5: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v3462;

    // 0x180b177d1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t522;
    *(uint8_t*)0x7fff001fedae = t523;
    *(uint8_t*)0x7fff001fedad = t524;
    *(uint8_t*)0x7fff001fedac = t525;
    *(uint8_t*)0x7fff001fedab = t526;
    *(uint8_t*)0x7fff001fedaa = t527;
    *(uint8_t*)0x7fff001feda9 = t528;
    *(uint64_t*)0x7fff001feda8 = v3475;

    // 0x180b177e0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t529;
    *(uint8_t*)0x7fff001fecc6 = t530;
    *(uint8_t*)0x7fff001fecc5 = t531;
    *(uint8_t*)0x7fff001fecc4 = t532;
    *(uint8_t*)0x7fff001fecc3 = t533;
    *(uint8_t*)0x7fff001fecc2 = t534;
    *(uint8_t*)0x7fff001fecc1 = t535;
    *(uint64_t*)0x7fff001fecc0 = v3488;

    // 0x180b177ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t536;
    *(uint8_t*)0x7fff001fed6e = t537;
    *(uint8_t*)0x7fff001fed6d = t538;
    *(uint8_t*)0x7fff001fed6c = t539;
    *(uint8_t*)0x7fff001fed6b = t540;
    *(uint8_t*)0x7fff001fed6a = t541;
    *(uint8_t*)0x7fff001fed69 = t542;
    *(uint64_t*)0x7fff001fed68 = v3501;

    // 0x180b177fe: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3514;

    // 0x180b1780d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t543;
    *(uint8_t*)0x7fff001fed66 = t544;
    *(uint8_t*)0x7fff001fed65 = t545;
    *(uint8_t*)0x7fff001fed64 = t546;
    *(uint8_t*)0x7fff001fed63 = t547;
    *(uint8_t*)0x7fff001fed62 = t548;
    *(uint8_t*)0x7fff001fed61 = t549;
    *(uint64_t*)0x7fff001fed60 = v3527;

    // 0x180b1781c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3540;

    // 0x180b1782b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t550;
    *(uint8_t*)0x7fff001fed5e = t551;
    *(uint8_t*)0x7fff001fed5d = t552;
    *(uint8_t*)0x7fff001fed5c = t553;
    *(uint8_t*)0x7fff001fed5b = t554;
    *(uint8_t*)0x7fff001fed5a = t555;
    *(uint8_t*)0x7fff001fed59 = t556;
    *(uint64_t*)0x7fff001fed58 = v3553;

    // 0x180b1783a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t557;
    *(uint8_t*)0x7fff001fed76 = t558;
    *(uint8_t*)0x7fff001fed75 = t559;
    *(uint8_t*)0x7fff001fed74 = t560;
    *(uint8_t*)0x7fff001fed73 = t561;
    *(uint8_t*)0x7fff001fed72 = t562;
    *(uint8_t*)0x7fff001fed71 = t563;
    *(uint64_t*)0x7fff001fed70 = v3566;

    // 0x180b17849: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t564;
    *(uint8_t*)0x7fff001fecae = t565;
    *(uint8_t*)0x7fff001fecad = t566;
    *(uint8_t*)0x7fff001fecac = t567;
    *(uint8_t*)0x7fff001fecab = t568;
    *(uint8_t*)0x7fff001fecaa = t569;
    *(uint8_t*)0x7fff001feca9 = t570;
    *(uint64_t*)0x7fff001feca8 = v3579;

    // 0x180b17858: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3592;

    // 0x180b17867: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3605;

    // 0x180b17876: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x4d;
    *(uint8_t*)0x7fff001fecbe = 0x50;
    *(uint8_t*)0x7fff001fecbd = 0xd4;
    *(uint8_t*)0x7fff001fecbc = 0x34;
    *(uint8_t*)0x7fff001fecbb = 0x4b;
    *(uint8_t*)0x7fff001fecba = 0xd3;
    *(uint8_t*)0x7fff001fecb9 = 0x84;
    *(uint64_t*)0x7fff001fecb8 = v3618;

    // 0x180b17885: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x180b178a6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x23;
    *(uint8_t*)0x7fff001fecb6 = 0xef;
    *(uint8_t*)0x7fff001fecb5 = 0xca;
    *(uint8_t*)0x7fff001fecb4 = 0xfd;
    *(uint8_t*)0x7fff001fecb3 = 0xc0;
    *(uint8_t*)0x7fff001fecb2 = 0xc6;
    *(uint8_t*)0x7fff001fecb1 = 0x32;
    *(uint64_t*)0x7fff001fecb0 = v3661;

    // 0x180b178bc: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x6;
    *(uint8_t*)0x7fff001fec96 = 0x4b;
    *(uint8_t*)0x7fff001fec95 = 0x98;
    *(uint8_t*)0x7fff001fec94 = 0x6;
    *(uint8_t*)0x7fff001fec93 = 0x3a;
    *(uint8_t*)0x7fff001fec92 = 0xb6;
    *(uint8_t*)0x7fff001fec91 = 0x14;
    *(uint64_t*)0x7fff001fec90 = v3688;

    // 0x180b178c7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3707;

    // 0x180b178f3: cmp rsi, r13
    *(bytes<0>*)<sym> = v3755;

    // 0x180b17930: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17967: cmp rsi, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17998: cmp rsi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b179d2: cmp rsi, r13
    *(bytes<0>*)<sym> = v4144;

    // 0x180b179e5: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4197;

    // 0x180b17a0d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4263;

    // 0x180b17a14: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4225;

    // 0x180b17a21: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3008;

    // 0x180b17ac7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t571;
    *(uint8_t*)0x7fff001fedd6 = t572;
    *(uint8_t*)0x7fff001fedd5 = t573;
    *(uint8_t*)0x7fff001fedd4 = t574;
    *(uint8_t*)0x7fff001fedd3 = t575;
    *(uint8_t*)0x7fff001fedd2 = t576;
    *(uint8_t*)0x7fff001fedd1 = t577;
    *(uint64_t*)0x7fff001fedd0 = v4504;

    // 0x180b17b02: add qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4263;

    // 0x180b17b15: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4600;

    // 0x180b17b19: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x180b17b63: cmp r8, rax
    *(bytes<0>*)<sym> = v4682;

    // 0x180b17bab: cmp rdi, r8
    *(bytes<0>*)<sym> = v4745;

    // 0x180b17bb8: movdqu xmmword ptr [r15 + rdx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x64b98063ab61418;

    // 0x180b17bc8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4874;

    // 0x180b17bfb: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4931;

    // 0x180b17d6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x711af0c7a837876a;

    // 0x180b17d7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5383;

    // 0x180b17e1d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t578;
    *(uint8_t*)0x7fff001fece6 = t579;
    *(uint8_t*)0x7fff001fece5 = t580;
    *(uint8_t*)0x7fff001fece4 = t581;
    *(uint8_t*)0x7fff001fece3 = t582;
    *(uint8_t*)0x7fff001fece2 = t583;
    *(uint8_t*)0x7fff001fece1 = t584;
    *(uint64_t*)0x7fff001fece0 = v5558;

    // 0x180b17e3b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t585;
    *(uint8_t*)0x7fff001fecee = t586;
    *(uint8_t*)0x7fff001feced = t587;
    *(uint8_t*)0x7fff001fecec = t588;
    *(uint8_t*)0x7fff001feceb = t589;
    *(uint8_t*)0x7fff001fecea = t590;
    *(uint8_t*)0x7fff001fece9 = t591;
    *(uint64_t*)0x7fff001fece8 = v5598;

    // 0x180b17e50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5624;

    // 0x180b17eaf: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t592;
    *(uint8_t*)0x7fff001fecf6 = t593;
    *(uint8_t*)0x7fff001fecf5 = t594;
    *(uint8_t*)0x7fff001fecf4 = t595;
    *(uint8_t*)0x7fff001fecf3 = t596;
    *(uint8_t*)0x7fff001fecf2 = t597;
    *(uint8_t*)0x7fff001fecf1 = t598;
    *(uint64_t*)0x7fff001fecf0 = v5741;

    // 0x180b17ee1: movzx ecx, r14b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x180b17ee5: and ebx, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x180b17ee7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v5808;

    // 0x180b17f7d: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = t609;

    // 0x180b17fb3: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4989;

    // 0x180b17fd3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6099;

    // 0x180b18027: movzx r12d, byte ptr [rax + rcx]
    *(bytes<0>*)<sym> = t610;

    // 0x180b18064: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xaf;
    *(uint8_t*)0x7fff001fecde = 0x5;
    *(uint8_t*)0x7fff001fecdd = 0xc7;
    *(uint8_t*)0x7fff001fecdc = 0x20;
    *(uint8_t*)0x7fff001fecdb = 0x79;
    *(uint8_t*)0x7fff001fecda = 0x77;
    *(uint8_t*)0x7fff001fecd9 = 0x7e;
    *(uint64_t*)0x7fff001fecd8 = v6270;

    // 0x180b1806f: and r8d, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x180b18072: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t612;
    *(uint8_t*)0x7fff001fed7e = t613;
    *(uint8_t*)0x7fff001fed7d = t614;
    *(uint8_t*)0x7fff001fed7c = t615;
    *(uint8_t*)0x7fff001fed7b = t616;
    *(uint8_t*)0x7fff001fed7a = t617;
    *(uint8_t*)0x7fff001fed79 = t618;
    *(uint64_t*)0x7fff001fed78 = v6291;

    // 0x180b18090: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v6211;

    // 0x180b1810f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t626;
    *(uint8_t*)0x7fff001fed0e = t627;
    *(uint8_t*)0x7fff001fed0d = t628;
    *(uint8_t*)0x7fff001fed0c = t629;
    *(uint8_t*)0x7fff001fed0b = t630;
    *(uint8_t*)0x7fff001fed0a = t631;
    *(uint8_t*)0x7fff001fed09 = t632;
    *(uint64_t*)0x7fff001fed08 = v6473;

    // 0x180b18149: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6546;

    // 0x180b18166: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6591;

    // 0x180b181a9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t633;
    *(uint8_t*)0x7fff001fed16 = t634;
    *(uint8_t*)0x7fff001fed15 = t635;
    *(uint8_t*)0x7fff001fed14 = t636;
    *(uint8_t*)0x7fff001fed13 = t637;
    *(uint8_t*)0x7fff001fed12 = t638;
    *(uint8_t*)0x7fff001fed11 = t639;
    *(uint64_t*)0x7fff001fed10 = v6664;

    // 0x180b181bb: mov r10d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x180b181be: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t641;
    *(uint32_t*)0x7fff001fed90 = t640;

    // 0x180b18226: and ecx, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x180b18229: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t643;
    *(uint8_t*)0x7fff001fedf6 = t644;
    *(uint8_t*)0x7fff001fedf5 = t645;
    *(uint8_t*)0x7fff001fedf4 = t646;
    *(uint8_t*)0x7fff001fedf3 = t647;
    *(uint8_t*)0x7fff001fedf2 = t648;
    *(uint8_t*)0x7fff001fedf1 = t649;
    *(uint64_t*)0x7fff001fedf0 = v6824;

    // 0x180b18252: cmp rbx, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x180b18259: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t651;
    *(uint8_t*)0x7fff001fee2f = t651;

    // 0x180b1829c: cmp r14, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x180b182a6: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6966;

    // 0x180b182ba: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t653;
    *(uint8_t*)0x7fff001fed86 = t654;
    *(uint8_t*)0x7fff001fed85 = t655;
    *(uint8_t*)0x7fff001fed84 = t656;
    *(uint8_t*)0x7fff001fed83 = t657;
    *(uint8_t*)0x7fff001fed82 = t658;
    *(uint8_t*)0x7fff001fed81 = t659;
    *(uint64_t*)0x7fff001fed80 = v6893;

    // 0x180b182e0: mov r14d, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x180b182f8: cmp r15, rcx
    *(bytes<0>*)<sym> = t661;

    // 0x180b182fe: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t662;
    *(uint32_t*)0x7fff001fed94 = t663;

    // 0x180b18361: movzx edx, r14b
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x180b18365: and edx, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x180b1836e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t667;
    *(uint8_t*)0x7fff001fed2e = t668;
    *(uint8_t*)0x7fff001fed2d = t669;
    *(uint8_t*)0x7fff001fed2c = t670;
    *(uint8_t*)0x7fff001fed2b = t671;
    *(uint8_t*)0x7fff001fed2a = t672;
    *(uint8_t*)0x7fff001fed29 = t673;
    *(uint64_t*)0x7fff001fed28 = v7222;

    // 0x180b18378: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t674;
    *(uint8_t*)0x7fff001fedee = t675;
    *(uint8_t*)0x7fff001feded = t676;
    *(uint8_t*)0x7fff001fedec = t677;
    *(uint8_t*)0x7fff001fedeb = t678;
    *(uint8_t*)0x7fff001fedea = t679;
    *(uint8_t*)0x7fff001fede9 = t680;
    *(uint64_t*)0x7fff001fede8 = v7246;

    // 0x180b18395: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7279;

    // 0x180b183fa: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x96;
    *(uint8_t*)0x7fff001fed1e = 0xec;
    *(uint8_t*)0x7fff001fed1d = 0x44;
    *(uint8_t*)0x7fff001fed1c = 0x37;
    *(uint8_t*)0x7fff001fed1b = 0x76;
    *(uint8_t*)0x7fff001fed1a = 0x6;
    *(uint8_t*)0x7fff001fed19 = 0x33;
    *(uint64_t*)0x7fff001fed18 = v7374;

    // 0x180b18495: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t681;
    *(uint8_t*)0x7fff001fed26 = t682;
    *(uint8_t*)0x7fff001fed25 = t683;
    *(uint8_t*)0x7fff001fed24 = t684;
    *(uint8_t*)0x7fff001fed23 = t685;
    *(uint8_t*)0x7fff001fed22 = t686;
    *(uint8_t*)0x7fff001fed21 = t687;
    *(uint64_t*)0x7fff001fed20 = v7549;

    // 0x180b184cc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x6;
    *(uint64_t*)0x7fff001fedb0 = v7605;

    // 0x180b184d4: cmp r12, r11
    *(bytes<0>*)<sym> = t688;

    // 0x180b184d7: adc ecx, edi
    *(bytes<0>*)<sym> = t689;

    // 0x180b1859a: and ecx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x180b185c9: cmp r11, rsi
    *(bytes<0>*)<sym> = t691;

    // 0x180b185cc: adc eax, r12d
    *(bytes<0>*)<sym> = t692;

    // 0x180b185d2: cmp r11, rdi
    *(bytes<0>*)<sym> = t693;

    // 0x180b185d5: sbb eax, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x180b18639: movzx eax, sil
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x180b1866c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t697;
    *(uint8_t*)0x7fff001fedbe = t698;
    *(uint8_t*)0x7fff001fedbd = t699;
    *(uint8_t*)0x7fff001fedbc = t700;
    *(uint8_t*)0x7fff001fedbb = t701;
    *(uint8_t*)0x7fff001fedba = t702;
    *(uint8_t*)0x7fff001fedb9 = t703;
    *(uint64_t*)0x7fff001fedb8 = v8164;

    // 0x180b18677: movzx ecx, cl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x180b1867a: and ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t706;

    // 0x180b186df: cmp r12, rax
    *(bytes<0>*)<sym> = t707;

    // 0x180b186e2: adc r11d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x180b1872f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v8391;

    // 0x180b18733: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t716;
    *(uint8_t*)0x7fff001feebe = t717;
    *(uint8_t*)0x7fff001feebd = t718;
    *(uint8_t*)0x7fff001feebc = t719;
    *(uint8_t*)0x7fff001feebb = t720;
    *(uint8_t*)0x7fff001feeba = t721;
    *(uint8_t*)0x7fff001feeb9 = t722;
    *(uint64_t*)0x7fff001feeb8 = v7690;

    // 0x180b18738: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t723;
    *(uint8_t*)0x7fff001feec6 = t724;
    *(uint8_t*)0x7fff001feec5 = t725;
    *(uint8_t*)0x7fff001feec4 = t726;
    *(uint8_t*)0x7fff001feec3 = t727;
    *(uint8_t*)0x7fff001feec2 = t728;
    *(uint8_t*)0x7fff001feec1 = t729;
    *(uint64_t*)0x7fff001feec0 = v8023;

    // 0x180b18744: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t730;
    *(uint8_t*)0x7fff001feee6 = t731;
    *(uint8_t*)0x7fff001feee5 = t732;
    *(uint8_t*)0x7fff001feee4 = t733;
    *(uint8_t*)0x7fff001feee3 = t734;
    *(uint8_t*)0x7fff001feee2 = t735;
    *(uint8_t*)0x7fff001feee1 = t736;
    *(uint64_t*)0x7fff001feee0 = v8426;

    // 0x180b1874c: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t737;
    *(uint8_t*)0x7fff001feefe = t738;
    *(uint8_t*)0x7fff001feefd = t739;
    *(uint8_t*)0x7fff001feefc = t740;
    *(uint8_t*)0x7fff001feefb = t741;
    *(uint8_t*)0x7fff001feefa = t742;
    *(uint8_t*)0x7fff001feef9 = t743;
    *(uint64_t*)0x7fff001feef8 = v8260;

    // 0x180b18754: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t744;
    *(uint8_t*)0x7fff001fef3e = t745;
    *(uint8_t*)0x7fff001fef3d = t746;
    *(uint8_t*)0x7fff001fef3c = t747;
    *(uint8_t*)0x7fff001fef3b = t748;
    *(uint8_t*)0x7fff001fef3a = t749;
    *(uint8_t*)0x7fff001fef39 = t750;
    *(uint64_t*)0x7fff001fef38 = v8353;

    // 0x180b18766: and eax, edx
    *(bytes<0>*)<sym> = t751;

    // 0x180b1877c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t752;
    *(uint8_t*)0x7fff001fef66 = t753;
    *(uint8_t*)0x7fff001fef65 = t754;
    *(uint8_t*)0x7fff001fef64 = t755;
    *(uint8_t*)0x7fff001fef63 = t756;
    *(uint8_t*)0x7fff001fef62 = t757;
    *(uint8_t*)0x7fff001fef61 = t758;
    *(uint64_t*)0x7fff001fef60 = v8493;

    // 0x180b187bf: cmp rsi, rax
    *(bytes<0>*)<sym> = t759;

    // 0x180b187c6: adc ecx, edi
    *(bytes<0>*)<sym> = t760;

    // 0x180b187e0: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t761;
    *(uint8_t*)0x7fff001fef7e = t762;
    *(uint8_t*)0x7fff001fef7d = t763;
    *(uint8_t*)0x7fff001fef7c = t764;
    *(uint8_t*)0x7fff001fef7b = t765;
    *(uint8_t*)0x7fff001fef7a = t766;
    *(uint8_t*)0x7fff001fef79 = t767;
    *(uint64_t*)0x7fff001fef78 = v8610;

    // 0x180b1883a: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v8737;

    // 0x180b1886f: cmp rdx, rax
    *(bytes<0>*)<sym> = t775;

    // 0x180b18872: adc ecx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x180b188be: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t777;
    *(uint8_t*)0x7fff001fefbe = t778;
    *(uint8_t*)0x7fff001fefbd = t779;
    *(uint8_t*)0x7fff001fefbc = t780;
    *(uint8_t*)0x7fff001fefbb = t781;
    *(uint8_t*)0x7fff001fefba = t782;
    *(uint8_t*)0x7fff001fefb9 = t783;
    *(uint64_t*)0x7fff001fefb8 = v8854;

    // 0x180b188c6: mov eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t609;

    // 0x180b188cc: movzx eax, al
    *(bytes<0>*)<sym> = t784;
    *(bytes<0>*)<sym> = t785;

    // 0x180b188d3: and r8d, eax
    *(bytes<0>*)<sym> = t786;

    // 0x180b188f8: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t663;

    // 0x180b18907: movzx eax, al
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x180b18911: and r9d, eax
    *(bytes<0>*)<sym> = t789;

    // 0x180b18914: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t640;

    // 0x180b1891c: movzx eax, al
    *(bytes<0>*)<sym> = t790;
    *(bytes<0>*)<sym> = t791;

    // 0x180b18940: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t792;
    *(uint8_t*)0x7fff001fefc6 = t793;
    *(uint8_t*)0x7fff001fefc5 = t794;
    *(uint8_t*)0x7fff001fefc4 = t795;
    *(uint8_t*)0x7fff001fefc3 = t796;
    *(uint8_t*)0x7fff001fefc2 = t797;
    *(uint8_t*)0x7fff001fefc1 = t798;
    *(uint64_t*)0x7fff001fefc0 = v9058;

    // 0x180b18948: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t799;
    *(uint8_t*)0x7fff001fefce = t800;
    *(uint8_t*)0x7fff001fefcd = t801;
    *(uint8_t*)0x7fff001fefcc = t802;
    *(uint8_t*)0x7fff001fefcb = t803;
    *(uint8_t*)0x7fff001fefca = t804;
    *(uint8_t*)0x7fff001fefc9 = t805;
    *(uint64_t*)0x7fff001fefc8 = v9066;

    // 0x180b18968: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9106;

    // 0x1803bb80f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb814;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t806;

    // 0x1803bb81c: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb821;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t807;
    *(uint8_t*)0x7fff001feff6 = t808;
    *(uint8_t*)0x7fff001feff5 = t809;
    *(uint8_t*)0x7fff001feff4 = t810;
    *(uint8_t*)0x7fff001feff3 = t811;
    *(uint8_t*)0x7fff001feff2 = t812;
    *(uint8_t*)0x7fff001feff1 = t813;
    *(uint64_t*)0x7fff001feff0 = v9364;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t814;
    *(uint8_t*)0x7fff001fefee = t815;
    *(uint8_t*)0x7fff001fefed = t816;
    *(uint8_t*)0x7fff001fefec = t817;
    *(uint8_t*)0x7fff001fefeb = t818;
    *(uint8_t*)0x7fff001fefea = t819;
    *(uint8_t*)0x7fff001fefe9 = t820;
    *(uint64_t*)0x7fff001fefe8 = v9368;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t821;
    *(uint8_t*)0x7fff001fefe6 = t822;
    *(uint8_t*)0x7fff001fefe5 = t823;
    *(uint8_t*)0x7fff001fefe4 = t824;
    *(uint8_t*)0x7fff001fefe3 = t825;
    *(uint8_t*)0x7fff001fefe2 = t826;
    *(uint8_t*)0x7fff001fefe1 = t827;
    *(uint64_t*)0x7fff001fefe0 = v9384;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t828;
    *(uint8_t*)0x7fff001fefde = t829;
    *(uint8_t*)0x7fff001fefdd = t830;
    *(uint8_t*)0x7fff001fefdc = t831;
    *(uint8_t*)0x7fff001fefdb = t832;
    *(uint8_t*)0x7fff001fefda = t833;
    *(uint8_t*)0x7fff001fefd9 = t834;
    *(uint64_t*)0x7fff001fefd8 = v9342;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t835;
    *(uint8_t*)0x7fff001fefd6 = t836;
    *(uint8_t*)0x7fff001fefd5 = t837;
    *(uint8_t*)0x7fff001fefd4 = t838;
    *(uint8_t*)0x7fff001fefd3 = t839;
    *(uint8_t*)0x7fff001fefd2 = t840;
    *(uint8_t*)0x7fff001fefd1 = t841;
    *(uint64_t*)0x7fff001fefd0 = v9376;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x29d4f024b0152c9a: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t842;
    *(uint8_t*)0x29cfffce1d45e18c = t842;

    // 0x29d4f024b0152c9c: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t843;
    *(uint8_t*)0x29cfffce1d45e18c = t843;

    // 0x29d4f024b0152c9e: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t844;
    *(uint8_t*)0x29cfffce1d45e18c = t844;

    // 0x29d4f024b0152ca0: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t845;
    *(uint8_t*)0x29cfffce1d45e18c = t845;

    // 0x29d4f024b0152ca2: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t846;
    *(uint8_t*)0x29cfffce1d45e18c = t846;

    // 0x29d4f024b0152ca4: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t847;
    *(uint8_t*)0x29cfffce1d45e18c = t847;

    // 0x29d4f024b0152ca6: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t848;
    *(uint8_t*)0x29cfffce1d45e18c = t848;

    // 0x29d4f024b0152ca8: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t849;
    *(uint8_t*)0x29cfffce1d45e18c = t849;

    // 0x29d4f024b0152caa: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t850;
    *(uint8_t*)0x29cfffce1d45e18c = t850;

    // 0x29d4f024b0152cac: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t851;
    *(uint8_t*)0x29cfffce1d45e18c = t851;

    // 0x29d4f024b0152cae: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t852;
    *(uint8_t*)0x29cfffce1d45e18c = t852;

    // 0x29d4f024b0152cb0: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t853;
    *(uint8_t*)0x29cfffce1d45e18c = t853;

    // 0x29d4f024b0152cb2: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t854;
    *(uint8_t*)0x29cfffce1d45e18c = t854;

    // 0x29d4f024b0152cb4: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t855;
    *(uint8_t*)0x29cfffce1d45e18c = t855;

    // 0x29d4f024b0152cb6: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t856;
    *(uint8_t*)0x29cfffce1d45e18c = t856;

    // 0x29d4f024b0152cb8: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t857;
    *(uint8_t*)0x29cfffce1d45e18c = t857;

    // 0x29d4f024b0152cba: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t858;
    *(uint8_t*)0x29cfffce1d45e18c = t858;

    // 0x29d4f024b0152cbc: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t859;
    *(uint8_t*)0x29cfffce1d45e18c = t859;

    // 0x29d4f024b0152cbe: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t860;
    *(uint8_t*)0x29cfffce1d45e18c = t860;

    // 0x29d4f024b0152cc0: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t861;
    *(uint8_t*)0x29cfffce1d45e18c = t861;

    // 0x29d4f024b0152cc2: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t862;
    *(uint8_t*)0x29cfffce1d45e18c = t862;

    // 0x29d4f024b0152cc4: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t863;
    *(uint8_t*)0x29cfffce1d45e18c = t863;

    // 0x29d4f024b0152cc6: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t864;
    *(uint8_t*)0x29cfffce1d45e18c = t864;

    // 0x29d4f024b0152cc8: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t865;
    *(uint8_t*)0x29cfffce1d45e18c = t865;

    // 0x29d4f024b0152cca: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t866;
    *(uint8_t*)0x29cfffce1d45e18c = t866;

    // 0x29d4f024b0152ccc: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t867;
    *(uint8_t*)0x29cfffce1d45e18c = t867;

    // 0x29d4f024b0152cce: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t868;
    *(uint8_t*)0x29cfffce1d45e18c = t868;

    // 0x29d4f024b0152cd0: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t869;
    *(uint8_t*)0x29cfffce1d45e18c = t869;

    // 0x29d4f024b0152cd2: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t870;
    *(uint8_t*)0x29cfffce1d45e18c = t870;

    // 0x29d4f024b0152cd4: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t871;
    *(uint8_t*)0x29cfffce1d45e18c = t871;

    // 0x29d4f024b0152cd6: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t872;
    *(uint8_t*)0x29cfffce1d45e18c = t872;

    // 0x29d4f024b0152cd8: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t873;
    *(uint8_t*)0x29cfffce1d45e18c = t873;

    // 0x29d4f024b0152cda: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t874;
    *(uint8_t*)0x29cfffce1d45e18c = t874;

    // 0x29d4f024b0152cdc: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t875;
    *(uint8_t*)0x29cfffce1d45e18c = t875;

    // 0x29d4f024b0152cde: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t876;
    *(uint8_t*)0x29cfffce1d45e18c = t876;

    // 0x29d4f024b0152ce0: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t877;
    *(uint8_t*)0x29cfffce1d45e18c = t877;

    // 0x29d4f024b0152ce2: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t878;
    *(uint8_t*)0x29cfffce1d45e18c = t878;

    // 0x29d4f024b0152ce4: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t879;
    *(uint8_t*)0x29cfffce1d45e18c = t879;

    // 0x29d4f024b0152ce6: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t880;
    *(uint8_t*)0x29cfffce1d45e18c = t880;

    // 0x29d4f024b0152ce8: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t881;
    *(uint8_t*)0x29cfffce1d45e18c = t881;

    // 0x29d4f024b0152cea: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t882;
    *(uint8_t*)0x29cfffce1d45e18c = t882;

    // 0x29d4f024b0152cec: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t883;
    *(uint8_t*)0x29cfffce1d45e18c = t883;

    // 0x29d4f024b0152cee: add byte ptr [rax], al
    *(uint8_t*)0x29cfffce1d45e18c = t884;
    *(uint8_t*)0x29cfffce1d45e18c = t884;
```
