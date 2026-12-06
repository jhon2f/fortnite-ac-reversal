# Devirtualized pseudocode — chain driver_1403c5293

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5293` |
| seed | `0x4ddf270212d1bf56` |
| insns_emulated | `3923` |
| expected_insns | `1429` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922e7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 6350 |
| stmts after lifting | 2901 |
| constant-only writes before fold | 1427 |
| constant-only writes after fold  | 1427 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 709 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922e80
```

## CSE common sub-expressions

```
    t1 = (v2847 ^ v2845)
    t2 = (v2849 * v2845)
    t3 = (v2860 >> 0x3c)
    t4 = (v2869 >> 0x20)
    t5 = (v2871 >> (zext<64>(extract<7:0>(v2862)) & 0x3f))
    t6 = (v2878 ^ v2856)
    t7 = (v2893 * v2845)
    t8 = (v2908 ^ v2906)
    t9 = (v2912 * v2906)
   t10 = (v2923 >> 0x3c)
   t11 = (v2932 >> 0x20)
   t12 = (v2934 >> (zext<64>(extract<7:0>(v2925)) & 0x3f))
   t13 = (v2941 ^ v2919)
   t14 = (v2948 * v2906)
   t15 = (v2955 ^ v2904)
   t16 = (v2968 ^ v2959)
   t17 = (v2979 ^ v2977)
   t18 = (v2994 * v2977)
   t19 = (v3005 >> 0x3c)
   t20 = (v3014 >> 0x20)
   t21 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
   t22 = (v3023 ^ v3001)
   t23 = (v3030 * v2977)
   t24 = (v3037 ^ v2966)
   t25 = (v3059 ^ v3041)
   t26 = (v3061 | v2970)
   t27 = concat(0x0, ((v3080 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3095)
   t29 = (v3107 ^ v3105)
   t30 = (v3109 * v3105)
   t31 = (v3120 >> 0x3c)
   t32 = (v3129 >> 0x20)
   t33 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t34 = (v3138 ^ v3116)
   t35 = (v3145 * v3105)
   t36 = (v3152 ^ v2966)
   t37 = (v3163 ^ v3156)
   t38 = concat(0x0, ((v3170 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3196)
   t40 = (v2885 * v3197)
   t41 = (v3303 - v3204)
   t42 = (v3319 + v3204)
   t43 = (v3327 + v3342)
   t44 = (v3597 * v3208)
   t45 = (v3635 - v3621)
   t46 = (v3621 + v3659)
   t47 = (v3724 * v3208)
   t48 = (v3726 - v3734)
   t49 = (v3750 + v3734)
   t50 = (v3771 + v3746)
   t51 = (v3832 * v3367)
   t52 = (v3838 - v3293)
   t53 = (v3824 + v3842)
   t54 = (v4456 + v4368)
   t55 = (v4532 & v4519)
   t56 = zext<?>(v4541)
   t57 = zext<?>(v4544)
   t58 = zext<?>(v4553)
   t59 = (v4573 * v3367)
   t60 = (v4587 >> 0x28)
   t61 = (v4596 & v4519)
   t62 = (v4579 - v4456)
   t63 = (v4629 & v4612)
   t64 = zext<?>(v4646)
   t65 = zext<?>(v4663)
   t66 = zext<?>(v4672)
   t67 = (v4614 + 0xfffc)
   t68 = (v4681 & v4612)
   t69 = zext<?>(v4706)
   t70 = zext<?>(v4715)
   t71 = zext<?>(v4723)
   t72 = (v4368 >> 0x28)
   t73 = zext<?>(v4746)
   t74 = zext<?>(v4755)
   t75 = zext<?>(v4763)
   t76 = concat(extract<63:8>(v4771), (extract<7:0>(v4763) & extract<7:0>(v4723)))
   t77 = concat(extract<63:8>(v4771), ((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723)))
   t78 = (v4673 << 0x28)
   t79 = (v4787 | v4631)
   t80 = (v4803 ^ v4801)
   t81 = (v4805 * v4801)
   t82 = (v4816 >> 0x3c)
   t83 = (v4825 >> 0x20)
   t84 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t85 = (v4834 ^ v4812)
   t86 = (v4850 ^ v4848)
   t87 = (v4852 * v4848)
   t88 = (v4863 >> 0x3c)
   t89 = (v4872 >> 0x20)
   t90 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t91 = (v4841 * v4801)
   t92 = (v4881 ^ v4859)
   t93 = (v4892 * v4848)
   t94 = (v4888 ^ v4899)
   t95 = (v4912 ^ v4910)
   t96 = (v4914 * v4910)
   t97 = (v4925 >> 0x3c)
   t98 = (v4934 >> 0x20)
   t99 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
  t100 = (v4950 ^ v4903)
  t101 = (v4943 ^ v4921)
  t102 = (v4959 * v4910)
  t103 = (v4966 ^ v4899)
  t104 = (v4977 ^ v4970)
  t105 = (v4979 | v4952)
  t106 = (v4794 ^ v4993)
  t107 = (v4995 * v4993)
  t108 = (v5006 >> 0x3c)
  t109 = (v5015 >> 0x20)
  t110 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
  t111 = (v5024 ^ v5002)
  t112 = (v5031 * v4993)
  t113 = (v5038 ^ v4899)
  t114 = (v5049 ^ v5042)
  t115 = (v5051 | v4986)
  t116 = concat(extract<63:8>(v4771), ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723))))
  t117 = concat(extract<63:8>(v4986), ((v5063 == 0) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v4986), (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723)))))
  t119 = concat(extract<63:8>(v4764), (extract<7:0>(v4763) & (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723))))))
  t120 = concat(extract<63:8>(v4764), ((extract<7:0>(v4763) & (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723))))) ^ (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723))))))
  t121 = zext<?>(v5091)
  t122 = zext<?>(v5094)
  t123 = zext<?>(v5099)
  t124 = zext<?>(v5102)
  t125 = zext<?>(v5161)
  t126 = zext<?>(v5164)
  t127 = zext<?>(v5169)
  t128 = zext<?>(v5177)
  t129 = zext<?>(v5186)
  t130 = zext<?>(v5191)
  t131 = zext<?>(v5194)
  t132 = zext<?>(v5205)
  t133 = zext<?>(v5213)
  t134 = concat(0x0, (((~(v5263) & ~(v5267)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5271)
  t136 = zext<?>(v5371)
  t137 = (v5577 * v3208)
  t138 = (v5607 + v5615)
  t139 = zext<?>(v5962)
  t140 = (v6103 ^ v6099)
  t141 = (v6105 * v6099)
  t142 = (v6116 >> 0x3c)
  t143 = (v6125 >> 0x20)
  t144 = (v6127 >> (zext<64>(extract<7:0>(v6118)) & 0x3f))
  t145 = (v6134 ^ v6112)
  t146 = (v6164 * v6099)
  t147 = (v6177 ^ v6175)
  t148 = (v6179 * v6175)
  t149 = (v6190 >> 0x3c)
  t150 = (v6199 >> 0x20)
  t151 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t152 = (v6217 ^ v6215)
  t153 = (v6219 * v6215)
  t154 = (v6230 >> 0x3c)
  t155 = (v6239 >> 0x20)
  t156 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
  t157 = (v6208 ^ v6186)
  t158 = (v6255 * v6175)
  t159 = (v6248 ^ v6226)
  t160 = (v6266 * v6215)
  t161 = (v6279 ^ v6277)
  t162 = (v6281 * v6277)
  t163 = (v6292 >> 0x3c)
  t164 = (v6301 >> 0x20)
  t165 = (v6303 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
  t166 = (v6310 ^ v6288)
  t167 = (v6317 * v6277)
  t168 = (v6171 ^ v6262)
  t169 = (v6273 ^ v6262)
  t170 = (v6324 ^ v6262)
  t171 = (v6349 ^ v6342)
  t172 = concat(0x0, ((v6363 == 0) ? 0x1 : 0x0))
  t173 = (v6378 ^ v6335)
  t174 = concat(0x0, ((v6392 == 0) ? 0x1 : 0x0))
  t175 = (v6407 ^ v6328)
  t176 = concat(0x0, ((v6421 == 0) ? 0x1 : 0x0))
  t177 = (v6416 | v6387)
  t178 = (v6436 | v6358)
  t179 = concat(0x0, ((v6455 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6527)
  t181 = (v6497 ^ v3460)
  t182 = (v6662 - v6626)
  t183 = (v6664 + v6683)
  t184 = (v6685 * v6598)
  t185 = (v6702 - v6687)
  t186 = (v6723 - v6626)
  t187 = (v6725 + v6644)
  t188 = (v6785 ^ v6781)
  t189 = (v6787 * v6781)
  t190 = (v6798 >> 0x3c)
  t191 = (v6807 >> 0x20)
  t192 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
  t193 = (v6825 ^ v6823)
  t194 = (v6827 * v6823)
  t195 = (v6838 >> 0x3c)
  t196 = (v6847 >> 0x20)
  t197 = (v6849 >> (zext<64>(extract<7:0>(v6840)) & 0x3f))
  t198 = (v6816 ^ v6794)
  t199 = (v6863 * v6781)
  t200 = (v6856 ^ v6834)
  t201 = (v6874 * v6823)
  t202 = (v6881 ^ v6870)
  t203 = (v6892 + v6885)
  t204 = (v6904 ^ v6902)
  t205 = (v6906 * v6902)
  t206 = (v6917 >> 0x3c)
  t207 = (v6926 >> 0x20)
  t208 = (v6928 >> (zext<64>(extract<7:0>(v6919)) & 0x3f))
  t209 = (v6935 ^ v6913)
  t210 = (v6942 * v6902)
  t211 = (v6949 ^ v6870)
  t212 = (v6960 ^ v6953)
  t213 = (v6971 ^ v6969)
  t214 = (v6973 * v6969)
  t215 = (v6984 >> 0x3c)
  t216 = (v6993 >> 0x20)
  t217 = (v6995 >> (zext<64>(extract<7:0>(v6986)) & 0x3f))
  t218 = (v7002 ^ v6980)
  t219 = (v7009 * v6969)
  t220 = (v7016 ^ v6870)
  t221 = (v7027 ^ v7020)
  t222 = (v7029 | v6962)
  t223 = concat(0x0, ((v7048 == 1) ? 0x1 : 0x0))
  t224 = (v7054 ^ v7052)
  t225 = (v7056 * v7052)
  t226 = (v7067 >> 0x3c)
  t227 = (v7076 >> 0x20)
  t228 = (v7078 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t229 = (v7085 ^ v7063)
  t230 = (v7092 * v7052)
  t231 = (v7099 ^ v6870)
  t232 = concat(0x0, ((v7125 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7129)
  t234 = (v7130 * v6894)
  t235 = (v7145 ^ v7141)
  t236 = (v7147 * v7141)
  t237 = (v7158 >> 0x3c)
  t238 = (v7167 >> 0x20)
  t239 = (v7169 >> (zext<64>(extract<7:0>(v7160)) & 0x3f))
  t240 = (v7176 ^ v7154)
  t241 = (v7183 * v7141)
  t242 = (v7190 ^ v6262)
  t243 = (v7232 - v7137)
  t244 = (v7234 + 0x5274d)
  t245 = (v7250 + v7137)
  t246 = (v7262 - v7254)
  t247 = (v7272 + v7264)
  t248 = (v7274 * v6611)
  t249 = (v7282 + v7254)
  t250 = (v7296 ^ v7294)
  t251 = (v7298 * v7294)
  t252 = (v7309 >> 0x3c)
  t253 = (v7318 >> 0x20)
  t254 = (v7320 >> (zext<64>(extract<7:0>(v7311)) & 0x3f))
  t255 = (v7327 ^ v7305)
  t256 = (v7343 ^ v7341)
  t257 = (v7345 * v7341)
  t258 = (v7356 >> 0x3c)
  t259 = (v7365 >> 0x20)
  t260 = (v7367 >> (zext<64>(extract<7:0>(v7358)) & 0x3f))
  t261 = (v7334 * v7294)
  t262 = (v7374 ^ v7352)
  t263 = (v7385 * v7341)
  t264 = (v7381 ^ v7392)
  t265 = (v7405 ^ v7403)
  t266 = (v7407 * v7403)
  t267 = (v7418 >> 0x3c)
  t268 = (v7427 >> 0x20)
  t269 = (v7429 >> (zext<64>(extract<7:0>(v7420)) & 0x3f))
  t270 = (v7443 ^ v7396)
  t271 = (v7436 ^ v7414)
  t272 = (v7465 * v7403)
  t273 = (v7472 ^ v7392)
  t274 = (v7483 ^ v7476)
  t275 = (v7507 ^ v7505)
  t276 = (v7509 * v7505)
  t277 = (v7520 >> 0x3c)
  t278 = (v7529 >> 0x20)
  t279 = (v7531 >> (zext<64>(extract<7:0>(v7522)) & 0x3f))
  t280 = (v7538 ^ v7516)
  t281 = (v7545 * v7505)
  t282 = (v7552 ^ v7392)
  t283 = (v7563 ^ v7556)
  t284 = (v7583 - v7286)
  t285 = (v7599 | v7452)
  t286 = (v7601 | v7565)
  t287 = concat(0x0, ((v7620 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7624)
  t289 = (v7636 ^ v7634)
  t290 = (v7638 * v7634)
  t291 = (v7649 >> 0x3c)
  t292 = (v7658 >> 0x20)
  t293 = (v7660 >> (zext<64>(extract<7:0>(v7651)) & 0x3f))
  t294 = (v7667 ^ v7645)
  t295 = (v7674 * v7634)
  t296 = (v7681 ^ v2966)
  t297 = (v7703 - v7286)
  t298 = (v7763 + v7713)
  t299 = zext<?>(v7839)
  t300 = concat(extract<63:8>(v7625), 0x1)
  t301 = (v8108 - v7286)
  t302 = (v8167 - v8117)
  t303 = (v8200 + v8192)
  t304 = (v8117 + v3354)
  t305 = (v8218 + v8239)
  t306 = (v8280 * v8282)
  t307 = (v8282 - v8288)
  t308 = (v8300 * v8290)
  t309 = (v8288 + v8302)
  t310 = (v8308 - v8306)
  t311 = (v8272 + v8310)
  t312 = (v8290 - v8353)
  t313 = (v8284 - v8345)
  t314 = (v8415 + v8381)
  t315 = -(v8345)
  t316 = (v8483 - v8485)
  t317 = (v8531 ^ v8529)
  t318 = (v8533 * v8529)
  t319 = (v8544 >> 0x3c)
  t320 = (v8553 >> 0x20)
  t321 = (v8555 >> (zext<64>(extract<7:0>(v8546)) & 0x3f))
  t322 = (v8562 ^ v8540)
  t323 = (v8569 * v8529)
  t324 = (v8582 ^ v8580)
  t325 = (v8584 * v8580)
  t326 = (v8595 >> 0x3c)
  t327 = (v8591 >> 0x20)
  t328 = (v8606 >> (zext<64>(extract<7:0>(v8599)) & 0x3f))
  t329 = (v8613 ^ v8597)
  t330 = (v8620 * v8580)
  t331 = (v8627 ^ v8576)
  t332 = (v8638 ^ v8631)
  t333 = (v8647 * v8640)
  t334 = (v8655 * v8521)
  t335 = (v8649 - v8509)
  t336 = (v8666 - v8662)
  t337 = (v8682 + v8674)
  t338 = (v8521 - v8662)
  t339 = (v8772 + v3406)
  t340 = (v8774 - v8782)
  t341 = (v8817 + v3659)
  t342 = (v8829 | v7445)
  t343 = (v8831 | v7485)
  t344 = concat(0x0, ((v8850 == 0) ? 0x1 : 0x0))
  t345 = (v8861 | v3075)
  t346 = concat(0x0, ((v8868 == 0) ? 0x1 : 0x0))
  t347 = zext<?>(v8933)
  t348 = (v8934 | v8794)
  t349 = (v8948 * v8941)
  t350 = (v8954 + v8950)
  t351 = (v8956 * v8782)
  t352 = (v9004 & v9006)
  t353 = (v8994 & v9006)
  t354 = (v8983 >> 0x28)
  t355 = zext<?>(v9038)
  t356 = zext<?>(v9054)
  t357 = zext<?>(v9078)
  t358 = (v9079 << 0x28)
  t359 = -(v9094)
  t360 = (v9096 + v9087)
  t361 = (v9147 * v9139)
  t362 = (v9137 + v9149)
  t363 = (v9155 - v9149)
  t364 = (v9139 - v9149)
  t365 = (v9263 - v9265)
  t366 = (v9275 | v7214)
  t367 = (v9277 * v9267)
  t368 = (v9265 + v9284)
  t369 = (v9290 - v9288)
  t370 = (v9267 - v9284)
  t371 = (v9332 - v9284)
  t372 = (v9401 | v6423)
  t373 = (v9410 | v9403)
  t374 = (v9449 * v9447)
  t375 = (v9455 + v9451)
  t376 = (v9457 * v3473)
  t377 = zext<?>(v9569)
  t378 = concat(extract<63:8>(v9570), (((v3170 == 1) ? 0x1 : 0x0) & v3102))
  t379 = zext<?>(v9579)
  t380 = concat(extract<63:8>(v9580), (((v7620 == 1) ? 0x1 : 0x0) | (((v3170 == 1) ? 0x1 : 0x0) & v3102)))
  t381 = zext<?>(v9590)
  t382 = (v9686 + v6664)
  t383 = (v9771 - v9769)
  t384 = (v9781 + v9773)
  t385 = (v9769 + v9797)
  t386 = (v9815 - v9807)
  t387 = (v9827 + v9825)
  t388 = (v9899 * v6528)
  t389 = (v9893 - v9901)
  t390 = (v9913 + v9905)
  t391 = (v9897 + v9927)
  t392 = (v9955 + v9947)
  t393 = (v9957 + 0xdb109)
  t394 = (v9985 + v9977)
  t395 = (v9999 + v9901)
  t396 = (v10039 + v8249)
  t397 = (v10055 + v10047)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v2910)
  t483 = extract<55:48>(v2910)
  t484 = extract<47:40>(v2910)
  t485 = extract<39:32>(v2910)
  t486 = extract<31:24>(v2910)
  t487 = extract<23:16>(v2910)
  t488 = extract<15:8>(v2910)
  t489 = extract<63:56>(v2966)
  t490 = extract<55:48>(v2966)
  t491 = extract<47:40>(v2966)
  t492 = extract<39:32>(v2966)
  t493 = extract<31:24>(v2966)
  t494 = extract<23:16>(v2966)
  t495 = extract<15:8>(v2966)
  t496 = extract<63:56>(v3075)
  t497 = extract<55:48>(v3075)
  t498 = extract<47:40>(v3075)
  t499 = extract<39:32>(v3075)
  t500 = extract<31:24>(v3075)
  t501 = extract<23:16>(v3075)
  t502 = extract<15:8>(v3075)
  t503 = extract<31:0>(v3093)
  t504 = ((v3080 == 1) ? 0x1 : 0x0)
  t505 = extract<63:56>(v3165)
  t506 = extract<55:48>(v3165)
  t507 = extract<47:40>(v3165)
  t508 = extract<39:32>(v3165)
  t509 = extract<31:24>(v3165)
  t510 = extract<23:16>(v3165)
  t511 = extract<15:8>(v3165)
  t512 = ((v3170 == 1) ? 0x1 : 0x0)
  t513 = extract<31:0>(v3185)
  t514 = (v3095 & extract<31:0>(v3185))
  t515 = extract<63:56>(v3367)
  t516 = extract<55:48>(v3367)
  t517 = extract<47:40>(v3367)
  t518 = extract<39:32>(v3367)
  t519 = extract<31:24>(v3367)
  t520 = extract<23:16>(v3367)
  t521 = extract<15:8>(v3367)
  t522 = extract<63:56>(v3380)
  t523 = extract<55:48>(v3380)
  t524 = extract<47:40>(v3380)
  t525 = extract<39:32>(v3380)
  t526 = extract<31:24>(v3380)
  t527 = extract<23:16>(v3380)
  t528 = extract<15:8>(v3380)
  t529 = extract<63:56>(v3406)
  t530 = extract<55:48>(v3406)
  t531 = extract<47:40>(v3406)
  t532 = extract<39:32>(v3406)
  t533 = extract<31:24>(v3406)
  t534 = extract<23:16>(v3406)
  t535 = extract<15:8>(v3406)
  t536 = extract<63:56>(v3419)
  t537 = extract<55:48>(v3419)
  t538 = extract<47:40>(v3419)
  t539 = extract<39:32>(v3419)
  t540 = extract<31:24>(v3419)
  t541 = extract<23:16>(v3419)
  t542 = extract<15:8>(v3419)
  t543 = extract<63:56>(v3434)
  t544 = extract<55:48>(v3434)
  t545 = extract<47:40>(v3434)
  t546 = extract<39:32>(v3434)
  t547 = extract<31:24>(v3434)
  t548 = extract<23:16>(v3434)
  t549 = extract<15:8>(v3434)
  t550 = extract<63:56>(v3460)
  t551 = extract<55:48>(v3460)
  t552 = extract<47:40>(v3460)
  t553 = extract<39:32>(v3460)
  t554 = extract<31:24>(v3460)
  t555 = extract<23:16>(v3460)
  t556 = extract<15:8>(v3460)
  t557 = extract<63:56>(v3473)
  t558 = extract<55:48>(v3473)
  t559 = extract<47:40>(v3473)
  t560 = extract<39:32>(v3473)
  t561 = extract<31:24>(v3473)
  t562 = extract<23:16>(v3473)
  t563 = extract<15:8>(v3473)
  t564 = extract<63:56>(v3512)
  t565 = extract<55:48>(v3512)
  t566 = extract<47:40>(v3512)
  t567 = extract<39:32>(v3512)
  t568 = extract<31:24>(v3512)
  t569 = extract<23:16>(v3512)
  t570 = extract<15:8>(v3512)
  t571 = extract<63:56>(v3208)
  t572 = extract<55:48>(v3208)
  t573 = extract<47:40>(v3208)
  t574 = extract<39:32>(v3208)
  t575 = extract<31:24>(v3196)
  t576 = extract<23:16>(v3196)
  t577 = extract<15:8>(v3196)
  t578 = extract<31:0>(v4530)
  t579 = (v4541 - 0xd8aa0085)
  t580 = (v4544 + 0xffffa119)
  t581 = (v4631 - v4598)
  t582 = (extract<31:0>(v4589) + zext<?>(v4640))
  t583 = (v4646 + 0xffffffff)
  t584 = (v4663 - 0xf9173b)
  t585 = (v4689 - v4631)
  t586 = (v4672 + zext<?>(v4698))
  t587 = (v4706 >> 0x17)
  t588 = (v4715 & 0x1)
  t589 = (v4534 - v4523)
  t590 = ((extract<31:0>(v4731) + 0xf9173b) + zext<?>(v4740))
  t591 = (v4746 >> 0x17)
  t592 = (v4755 & 0x1)
  t593 = ((extract<7:0>(v4763) & (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723))))) ^ (((v5063 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4763) & extract<7:0>(v4723)) ^ extract<7:0>(v4723)))))
  t594 = zext<?>(v5090)
  t595 = (v4553 * v5091)
  t596 = extract<31:0>((v4512 + v5095))
  t597 = (v5099 + 0x5ee7)
  t598 = extract<15:8>(v5102)
  t599 = extract<15:0>(v5102)
  t600 = extract<31:0>((0x4 + v4530))
  t601 = (v5161 * v5091)
  t602 = (extract<31:0>(v4530) >> 0xd)
  t603 = (v5169 + 0x1ff9)
  t604 = (v5177 * v5091)
  t605 = extract<31:0>((0x1ffe + v5165))
  t606 = (v5164 + 0x1ffc)
  t607 = (v5194 & 0x1fff)
  t608 = (v5191 & 0x1fff)
  t609 = extract<63:56>(v5214)
  t610 = extract<55:48>(v5214)
  t611 = extract<47:40>(v5214)
  t612 = extract<39:32>(v5214)
  t613 = extract<31:24>(v5213)
  t614 = extract<23:16>(v5213)
  t615 = extract<15:8>(v5213)
  t616 = (extract<15:0>(v5205) - extract<15:0>(v5213))
  t617 = (extract<31:0>(v5269) + v5186)
  t618 = (v5271 << 0xd)
  t619 = extract<31:0>((0xffffffffffffe000 + (v5372 + v5960)))
  t620 = extract<15:8>((0xffffffffffffe000 + (v5372 + v5960)))
  t621 = extract<15:0>((0xffffffffffffe000 + (v5372 + v5960)))
  t622 = (extract<31:0>(v6474) & 0x1)
  t623 = extract<63:56>(v6591)
  t624 = extract<55:48>(v6591)
  t625 = extract<47:40>(v6591)
  t626 = extract<39:32>(v6591)
  t627 = extract<31:24>(v6527)
  t628 = extract<23:16>(v6527)
  t629 = extract<15:8>(v6527)
  t630 = extract<63:56>(v6528)
  t631 = extract<55:48>(v6528)
  t632 = extract<47:40>(v6528)
  t633 = extract<39:32>(v6528)
  t634 = extract<63:56>(v6644)
  t635 = extract<55:48>(v6644)
  t636 = extract<47:40>(v6644)
  t637 = extract<39:32>(v6644)
  t638 = extract<31:24>(v6644)
  t639 = extract<23:16>(v6644)
  t640 = extract<15:8>(v6644)
  t641 = extract<63:56>(v6664)
  t642 = extract<55:48>(v6664)
  t643 = extract<47:40>(v6664)
  t644 = extract<39:32>(v6664)
  t645 = extract<31:24>(v6664)
  t646 = extract<23:16>(v6664)
  t647 = extract<15:8>(v6664)
  t648 = extract<63:56>(v6687)
  t649 = extract<55:48>(v6687)
  t650 = extract<47:40>(v6687)
  t651 = extract<39:32>(v6687)
  t652 = extract<31:24>(v6687)
  t653 = extract<23:16>(v6687)
  t654 = extract<15:8>(v6687)
  t655 = extract<63:56>(v6704)
  t656 = extract<55:48>(v6704)
  t657 = extract<47:40>(v6704)
  t658 = extract<39:32>(v6704)
  t659 = extract<31:24>(v6704)
  t660 = extract<23:16>(v6704)
  t661 = extract<15:8>(v6704)
  t662 = extract<63:56>(v6762)
  t663 = extract<55:48>(v6762)
  t664 = extract<47:40>(v6762)
  t665 = extract<39:32>(v6762)
  t666 = extract<31:24>(v6762)
  t667 = extract<23:16>(v6762)
  t668 = extract<15:8>(v6762)
  t669 = (v7103 - v7110)
  t670 = (extract<31:0>(v7127) & extract<31:0>(v7050))
  t671 = extract<63:56>(v7194)
  t672 = extract<55:48>(v7194)
  t673 = extract<47:40>(v7194)
  t674 = extract<39:32>(v7194)
  t675 = extract<31:24>(v7194)
  t676 = extract<23:16>(v7194)
  t677 = extract<15:8>(v7194)
  t678 = extract<63:56>(v7445)
  t679 = extract<55:48>(v7445)
  t680 = extract<47:40>(v7445)
  t681 = extract<39:32>(v7445)
  t682 = extract<31:24>(v7445)
  t683 = extract<23:16>(v7445)
  t684 = extract<15:8>(v7445)
  t685 = extract<63:56>(v7485)
  t686 = extract<55:48>(v7485)
  t687 = extract<47:40>(v7485)
  t688 = extract<39:32>(v7485)
  t689 = extract<31:24>(v7485)
  t690 = extract<23:16>(v7485)
  t691 = extract<15:8>(v7485)
  t692 = extract<63:56>(v7565)
  t693 = extract<55:48>(v7565)
  t694 = extract<47:40>(v7565)
  t695 = extract<39:32>(v7565)
  t696 = extract<31:24>(v7565)
  t697 = extract<23:16>(v7565)
  t698 = extract<15:8>(v7565)
  t699 = extract<31:0>(v7622)
  t700 = ((v7620 == 1) ? 0x1 : 0x0)
  t701 = extract<63:56>(v7685)
  t702 = extract<55:48>(v7685)
  t703 = extract<47:40>(v7685)
  t704 = extract<39:32>(v7685)
  t705 = extract<31:24>(v7685)
  t706 = extract<23:16>(v7685)
  t707 = extract<15:8>(v7685)
  t708 = (v3196 | v7624)
  t709 = extract<63:56>(v8249)
  t710 = extract<55:48>(v8249)
  t711 = extract<47:40>(v8249)
  t712 = extract<39:32>(v8249)
  t713 = extract<31:24>(v8249)
  t714 = extract<23:16>(v8249)
  t715 = extract<15:8>(v8249)
  t716 = extract<63:56>(v8872)
  t717 = extract<55:48>(v8872)
  t718 = extract<47:40>(v8872)
  t719 = extract<39:32>(v8872)
  t720 = extract<31:24>(v8872)
  t721 = extract<23:16>(v8872)
  t722 = extract<15:8>(v8872)
  t723 = extract<63:56>(v8475)
  t724 = extract<55:48>(v8475)
  t725 = extract<47:40>(v8475)
  t726 = extract<39:32>(v8475)
  t727 = extract<31:24>(v8475)
  t728 = extract<23:16>(v8475)
  t729 = extract<15:8>(v8475)
  t730 = extract<63:56>(v8499)
  t731 = extract<55:48>(v8499)
  t732 = extract<47:40>(v8499)
  t733 = extract<39:32>(v8499)
  t734 = extract<31:24>(v8499)
  t735 = extract<23:16>(v8499)
  t736 = extract<15:8>(v8499)
  t737 = extract<63:56>(v8764)
  t738 = extract<55:48>(v8764)
  t739 = extract<47:40>(v8764)
  t740 = extract<39:32>(v8764)
  t741 = extract<31:24>(v8764)
  t742 = extract<23:16>(v8764)
  t743 = extract<15:8>(v8764)
  t744 = extract<63:56>(v8821)
  t745 = extract<55:48>(v8821)
  t746 = extract<47:40>(v8821)
  t747 = extract<39:32>(v8821)
  t748 = extract<31:24>(v8821)
  t749 = extract<23:16>(v8821)
  t750 = extract<15:8>(v8821)
  t751 = (extract<31:0>(v8931) & extract<31:0>(v8852))
  t752 = extract<63:56>(v8964)
  t753 = extract<55:48>(v8964)
  t754 = extract<47:40>(v8964)
  t755 = extract<39:32>(v8964)
  t756 = extract<31:24>(v8964)
  t757 = extract<23:16>(v8964)
  t758 = extract<15:8>(v8964)
  t759 = extract<31:0>(v9022)
  t760 = (v9015 - v9008)
  t761 = (extract<31:0>(v9022) + zext<?>(v9048))
  t762 = (v9054 - (v9038 + zext<?>(v9072)))
  t763 = extract<63:56>(v9116)
  t764 = extract<55:48>(v9116)
  t765 = extract<47:40>(v9116)
  t766 = extract<39:32>(v9116)
  t767 = extract<31:24>(v9116)
  t768 = extract<23:16>(v9116)
  t769 = extract<15:8>(v9116)
  t770 = extract<63:56>(v9244)
  t771 = extract<55:48>(v9244)
  t772 = extract<47:40>(v9244)
  t773 = extract<39:32>(v9244)
  t774 = extract<31:24>(v9244)
  t775 = extract<23:16>(v9244)
  t776 = extract<15:8>(v9244)
  t777 = extract<63:56>(v9382)
  t778 = extract<55:48>(v9382)
  t779 = extract<47:40>(v9382)
  t780 = extract<39:32>(v9382)
  t781 = extract<31:24>(v9382)
  t782 = extract<23:16>(v9382)
  t783 = extract<15:8>(v9382)
  t784 = extract<63:56>(v9465)
  t785 = extract<55:48>(v9465)
  t786 = extract<47:40>(v9465)
  t787 = extract<39:32>(v9465)
  t788 = extract<31:24>(v9465)
  t789 = extract<23:16>(v9465)
  t790 = extract<15:8>(v9465)
  t791 = (((v7620 == 1) ? 0x1 : 0x0) | (((v3170 == 1) ? 0x1 : 0x0) & v3102))
  t792 = zext<?>(v9589)
  t793 = extract<63:56>(v9750)
  t794 = extract<55:48>(v9750)
  t795 = extract<47:40>(v9750)
  t796 = extract<39:32>(v9750)
  t797 = extract<31:24>(v9750)
  t798 = extract<23:16>(v9750)
  t799 = extract<15:8>(v9750)
  t800 = extract<63:56>(v9843)
  t801 = extract<55:48>(v9843)
  t802 = extract<47:40>(v9843)
  t803 = extract<39:32>(v9843)
  t804 = extract<31:24>(v9843)
  t805 = extract<23:16>(v9843)
  t806 = extract<15:8>(v9843)
  t807 = extract<7:0>(v10125)
  t808 = (0x2 * extract<7:0>(v10125))
  t809 = (0x3 * extract<7:0>(v10125))
  t810 = (0x4 * extract<7:0>(v10125))
  t811 = (0x5 * extract<7:0>(v10125))
  t812 = (0x6 * extract<7:0>(v10125))
  t813 = (0x7 * extract<7:0>(v10125))
  t814 = (0x8 * extract<7:0>(v10125))
  t815 = (0x9 * extract<7:0>(v10125))
  t816 = (0xa * extract<7:0>(v10125))
  t817 = (0xb * extract<7:0>(v10125))
  t818 = (0xc * extract<7:0>(v10125))
  t819 = (0xd * extract<7:0>(v10125))
  t820 = (0xe * extract<7:0>(v10125))
  t821 = (0xf * extract<7:0>(v10125))
  t822 = (0x10 * extract<7:0>(v10125))
  t823 = (0x11 * extract<7:0>(v10125))
  t824 = (0x12 * extract<7:0>(v10125))
  t825 = (0x13 * extract<7:0>(v10125))
  t826 = (0x14 * extract<7:0>(v10125))
  t827 = (0x15 * extract<7:0>(v10125))
  t828 = (0x16 * extract<7:0>(v10125))
  t829 = (0x17 * extract<7:0>(v10125))
  t830 = (0x18 * extract<7:0>(v10125))
  t831 = (0x19 * extract<7:0>(v10125))
  t832 = (0x1a * extract<7:0>(v10125))
  t833 = (0x1b * extract<7:0>(v10125))
  t834 = (0x1c * extract<7:0>(v10125))
  t835 = (0x1d * extract<7:0>(v10125))
  t836 = (0x1e * extract<7:0>(v10125))
  t837 = (0x1f * extract<7:0>(v10125))
  t838 = (0x20 * extract<7:0>(v10125))
  t839 = (0x21 * extract<7:0>(v10125))
  t840 = (0x22 * extract<7:0>(v10125))
  t841 = (0x23 * extract<7:0>(v10125))
  t842 = (0x24 * extract<7:0>(v10125))
  t843 = (0x25 * extract<7:0>(v10125))
  t844 = (0x26 * extract<7:0>(v10125))
  t845 = (0x27 * extract<7:0>(v10125))
  t846 = (0x28 * extract<7:0>(v10125))
  t847 = (0x29 * extract<7:0>(v10125))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c4f71e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14256b7f4: mov rbp, rsp
    rbp = v2783;

    // 0x14256b7fe: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14256b806: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x14256b80e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x14256b84c: mov r9, r11
    r9 = v2807;

    // 0x14256b84f: xor r9, r8
    r9 = t1;

    // 0x14256b852: imul r9, r8
    r9 = t2;

    // 0x14256b856: mov rcx, r9
    rcx = v2856;

    // 0x14256b859: shr rcx, 0x3c
    rcx = t3;

    // 0x14256b85d: mov rbx, r9
    rbx = v2856;

    // 0x14256b860: shr rbx, 0x20
    rbx = t4;

    // 0x14256b864: shr rbx, cl
    rbx = t5;

    // 0x14256b86a: xor rbx, r9
    rbx = t6;

    // 0x14256b86d: imul rbx, r8
    rbx = t7;

    // 0x14256b871: mov r14, rbx
    r14 = v2900;

    // 0x14256b87e: mov r9, r11
    r9 = v2807;

    // 0x14256b881: mov rbx, r11
    rbx = v2807;

    // 0x14256b884: xor r9, r8
    r9 = t8;

    // 0x14256b887: imul r9, r8
    r9 = t9;

    // 0x14256b88b: mov rcx, r9
    rcx = v2919;

    // 0x14256b88e: shr rcx, 0x3c
    rcx = t10;

    // 0x14256b892: mov r11, r9
    r11 = v2919;

    // 0x14256b895: shr r11, 0x20
    r11 = t11;

    // 0x14256b899: shr r11, cl
    r11 = t12;

    // 0x14256b89c: xor r11, r9
    r11 = t13;

    // 0x14256b89f: imul r11, r8
    r11 = t14;

    // 0x14256b8a3: xor r11, r14
    r11 = t15;

    // 0x14256b8a6: mov r15, r14
    r15 = v2904;

    // 0x14256b8b3: xor r8, r11
    r8 = t16;

    // 0x14256b8c0: mov r11, rbx
    r11 = v2910;

    // 0x14256b8c3: mov r14, rbx
    r14 = v2910;

    // 0x14256b8cd: xor r11, r9
    r11 = t17;

    // 0x14256b8d0: imul r11, r9
    r11 = t18;

    // 0x14256b8d4: mov rcx, r11
    rcx = v3001;

    // 0x14256b8d7: shr rcx, 0x3c
    rcx = t19;

    // 0x14256b8db: mov rbx, r11
    rbx = v3001;

    // 0x14256b8de: shr rbx, 0x20
    rbx = t20;

    // 0x14256b8e2: shr rbx, cl
    rbx = t21;

    // 0x14256b8e5: xor rbx, r11
    rbx = t22;

    // 0x14256b8e8: imul rbx, r9
    rbx = t23;

    // 0x14256b8ec: xor rbx, r15
    rbx = t24;

    // 0x14256b8fd: xor r9, rbx
    r9 = t25;

    // 0x14256b902: or r9, r8
    r9 = t26;

    // 0x14256b90c: sete cl
    rcx = t27;

    // 0x14256b90f: mov ebx, ecx
    rbx = t28;

    // 0x14256b921: mov r9, r14
    r9 = v2981;

    // 0x14256b924: xor r9, r8
    r9 = t29;

    // 0x14256b927: imul r9, r8
    r9 = t30;

    // 0x14256b92b: mov rcx, r9
    rcx = v3116;

    // 0x14256b92e: shr rcx, 0x3c
    rcx = t31;

    // 0x14256b932: mov r11, r9
    r11 = v3116;

    // 0x14256b935: shr r11, 0x20
    r11 = t32;

    // 0x14256b939: shr r11, cl
    r11 = t33;

    // 0x14256b93c: xor r11, r9
    r11 = t34;

    // 0x14256b93f: imul r11, r8
    r11 = t35;

    // 0x14256b943: xor r11, r15
    r11 = t36;

    // 0x14256b950: xor rcx, r11
    rcx = t37;

    // 0x14256b95f: sete cl
    rcx = t38;

    // 0x14256b968: mov r8d, ebx
    r8 = t28;

    // 0x14256b96b: and r8d, ecx
    r8 = t39;

    // 0x14256b96e: imul rdi, r8
    rdi = t40;

    // 0x14256b972: mov rbx, r8
    rbx = v3197;

    // 0x14256b9b1: mov r14, r10
    r14 = v2809;

    // 0x14256b9b8: mov rcx, r8
    rcx = v3278;

    // 0x14256b9cf: sub rsi, rdi
    rsi = t41;

    // 0x14256b9d5: add rdx, rdi
    rdx = t42;

    // 0x14256b9d8: or rcx, r15
    rcx = v3280;

    // 0x14256b9db: imul rsi, rcx
    rsi = v3311;

    // 0x14256b9df: add rdx, rsi
    rdx = t43;

    // 0x14256b9e2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14256b9ed: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x14256b9f9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14256ba11: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14256ba1a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14256ba29: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14256ba31: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14256ba40: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14256ba4c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14256ba5b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14256ba85: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14256ba91: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14256bac3: mov rax, rdi
    rax = v3432;

    // 0x14256bad6: mov r9, rsi
    r9 = v3544;

    // 0x14256baf3: imul rsi, rbx
    rsi = t44;

    // 0x14256baf7: mov rdi, r13
    rdi = v3293;

    // 0x14256bb01: sub r8, rsi
    r8 = t45;

    // 0x14256bb04: imul r8, rcx
    r8 = v3637;

    // 0x14256bb1f: add rsi, rdx
    rsi = t46;

    // 0x14256bb49: imul r9, rbx
    r9 = t47;

    // 0x14256bb4d: sub r8, r9
    r8 = t48;

    // 0x14256bb50: imul r8, rcx
    r8 = v3738;

    // 0x14256bb57: mov rdx, rax
    rdx = v3553;

    // 0x14256bb61: add rsi, r9
    rsi = t49;

    // 0x14256bb64: add rsi, r8
    rsi = t50;

    // 0x14256bba7: imul r8, r11
    r8 = t51;

    // 0x14256bbab: mov rcx, r8
    rcx = v3834;

    // 0x14256bbae: mov r10, r13
    r10 = v3293;

    // 0x14256bbb1: sub rcx, r13
    rcx = t52;

    // 0x14256bbb4: add rsi, rcx
    rsi = t53;

    // 0x14256bbc4: mov r13, r14
    r13 = v3276;

    // 0x14256bbf5: mov rdi, rcx
    rdi = v3913;

    // 0x14256bbf8: mov r14, rcx
    r14 = v3913;

    // 0x14256bc02: mov rcx, rdi
    rcx = v3928;

    // 0x14256bc09: mov rdx, rdi
    rdx = v3928;

    // 0x14256bc20: mov r9, r14
    r9 = v3919;

    // 0x14256bc2a: mov rcx, r9
    rcx = v3975;

    // 0x14256bc31: mov r11, r9
    r11 = v3975;

    // 0x14256bc4d: mov rcx, rsi
    rcx = v4019;

    // 0x14256bc57: mov r10, rax
    r10 = v3879;

    // 0x14256bc82: mov r9, r14
    r9 = v3919;

    // 0x14256bc8c: mov rcx, r9
    rcx = v4096;

    // 0x14256bc93: mov r11, r9
    r11 = v4096;

    // 0x14256bca7: mov rsi, rdx
    rsi = v4004;

    // 0x14256bcd4: mov r9, r14
    r9 = v3919;

    // 0x14256bcde: mov rcx, r9
    rcx = v4197;

    // 0x14256bce5: mov r11, r9
    r11 = v4197;

    // 0x14256bd22: mov rax, r13
    rax = v3867;

    // 0x14256bd46: mov rdx, r14
    rdx = v3919;

    // 0x14256bd57: mov rcx, r14
    rcx = v4333;

    // 0x14256bd5e: mov r9, r14
    r9 = v4333;

    // 0x14256bd68: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3447;

    // 0x14256bd70: add rdi, r8
    rdi = v3834;

    // 0x14256bd84: mov r11, rdx
    r11 = v4313;

    // 0x14256bd8e: mov rcx, r11
    rcx = v4398;

    // 0x14256bd95: mov r14, r11
    r14 = v4398;

    // 0x14256bdde: add r10, qword ptr [rbp - 0x10]
    r10 = v4023;

    // 0x14256bdfb: mov r14, rcx
    r14 = v4456;

    // 0x14256be01: lea r8, [rcx + rdi]
    r8 = t54;

    // 0x14256be05: mov r15, r8
    r15 = v4530;

    // 0x14256be08: and r15, rdx
    r15 = t55;

    // 0x14256be0b: mov r11d, r8d
    r11 = t56;

    // 0x14256be0e: sub r11d, r9d
    r11 = t57;

    // 0x14256be11: add r11d, 0xffffa119
    r11 = t58;

    // 0x14256be29: imul r12, qword ptr [rbp - 0xc8]
    r12 = t59;

    // 0x14256be31: add r12, rsi
    r12 = v4575;

    // 0x14256be34: mov rbx, r12
    rbx = v4579;

    // 0x14256be37: shr rbx, 0x28
    rbx = t60;

    // 0x14256be3b: mov rax, r12
    rax = v4579;

    // 0x14256be3e: and rax, rdx
    rax = t61;

    // 0x14256be44: mov rsi, rdx
    rsi = v4519;

    // 0x14256be47: sub r12, rcx
    r12 = t62;

    // 0x14256be4e: mov rdx, r12
    rdx = v4614;

    // 0x14256be51: and rdx, rsi
    rdx = t63;

    // 0x14256be57: adc ebx, 0
    rbx = t64;

    // 0x14256be5e: adc ebx, -1
    rbx = t65;

    // 0x14256be61: sub ebx, ecx
    rbx = t66;

    // 0x14256be63: add r12, 0xfffc
    r12 = t67;

    // 0x14256be6a: and r12, rsi
    r12 = t68;

    // 0x14256be70: mov eax, ebx
    rax = t66;

    // 0x14256be72: adc eax, 0
    rax = t69;

    // 0x14256be75: shr eax, 0x17
    rax = t70;

    // 0x14256be78: and eax, 1
    rax = t71;

    // 0x14256be7b: shr rdi, 0x28
    rdi = t72;

    // 0x14256be82: adc edi, ecx
    rdi = t73;

    // 0x14256be84: shr edi, 0x17
    rdi = t74;

    // 0x14256be87: and edi, 1
    rdi = t75;

    // 0x14256be8a: mov r14d, edi
    r14 = t75;

    // 0x14256be8d: and r14b, al
    r14 = t76;

    // 0x14256be90: xor r14b, al
    r14 = t77;

    // 0x14256be93: shl rbx, 0x28
    rbx = t78;

    // 0x14256be97: or rbx, rdx
    rbx = t79;

    // 0x14256bea4: mov rax, rbx
    rax = v4794;

    // 0x14256bea7: xor rax, r13
    rax = t80;

    // 0x14256beaa: imul rax, r13
    rax = t81;

    // 0x14256beae: mov rcx, rax
    rcx = v4812;

    // 0x14256beb1: shr rcx, 0x3c
    rcx = t82;

    // 0x14256beb5: mov r12, rax
    r12 = v4812;

    // 0x14256beb8: shr r12, 0x20
    r12 = t83;

    // 0x14256bebc: shr r12, cl
    r12 = t84;

    // 0x14256bebf: xor r12, rax
    r12 = t85;

    // 0x14256becc: mov rdx, rbx
    rdx = v4794;

    // 0x14256becf: xor rdx, rax
    rdx = t86;

    // 0x14256bed2: imul rdx, rax
    rdx = t87;

    // 0x14256bed6: mov rcx, rdx
    rcx = v4859;

    // 0x14256bed9: shr rcx, 0x3c
    rcx = t88;

    // 0x14256bedd: mov r15, rdx
    r15 = v4859;

    // 0x14256bee0: shr r15, 0x20
    r15 = t89;

    // 0x14256bee4: shr r15, cl
    r15 = t90;

    // 0x14256bee7: imul r12, r13
    r12 = t91;

    // 0x14256beeb: xor r15, rdx
    r15 = t92;

    // 0x14256beee: imul r15, rax
    r15 = t93;

    // 0x14256bef2: xor r12, r15
    r12 = t94;

    // 0x14256beff: mov rdx, rbx
    rdx = v4794;

    // 0x14256bf02: xor rdx, rax
    rdx = t95;

    // 0x14256bf05: imul rdx, rax
    rdx = t96;

    // 0x14256bf09: mov rcx, rdx
    rcx = v4921;

    // 0x14256bf0c: shr rcx, 0x3c
    rcx = t97;

    // 0x14256bf10: mov r13, rdx
    r13 = v4921;

    // 0x14256bf13: shr r13, 0x20
    r13 = t98;

    // 0x14256bf17: shr r13, cl
    r13 = t99;

    // 0x14256bf24: xor rcx, r12
    rcx = t100;

    // 0x14256bf27: xor r13, rdx
    r13 = t101;

    // 0x14256bf2a: imul r13, rax
    r13 = t102;

    // 0x14256bf2e: xor r13, r15
    r13 = t103;

    // 0x14256bf3b: xor rax, r13
    rax = t104;

    // 0x14256bf3e: or rax, rcx
    rax = t105;

    // 0x14256bf4b: xor rbx, rdx
    rbx = t106;

    // 0x14256bf4e: imul rbx, rdx
    rbx = t107;

    // 0x14256bf52: mov rcx, rbx
    rcx = v5002;

    // 0x14256bf55: shr rcx, 0x3c
    rcx = t108;

    // 0x14256bf59: mov r12, rbx
    r12 = v5002;

    // 0x14256bf5c: shr r12, 0x20
    r12 = t109;

    // 0x14256bf60: shr r12, cl
    r12 = t110;

    // 0x14256bf63: xor r12, rbx
    r12 = t111;

    // 0x14256bf66: imul r12, rdx
    r12 = t112;

    // 0x14256bf6a: xor r12, r15
    r12 = t113;

    // 0x14256bf77: xor rcx, r12
    rcx = t114;

    // 0x14256bf7a: or rcx, rax
    rcx = t115;

    // 0x14256bf7d: not r14b
    r14 = t116;

    // 0x14256bf80: setne al
    rax = t117;

    // 0x14256bf83: and al, r14b
    rax = t118;

    // 0x14256bf86: and dil, al
    rdi = t119;

    // 0x14256bf89: xor dil, al
    rdi = t120;

    // 0x14256bf8c: movzx edi, dil
    rdi = t121;

    // 0x14256bf90: imul r11d, edi
    r11 = t122;

    // 0x14256bf94: lea eax, [r9 + r11]
    rax = t123;

    // 0x14256bf98: add eax, 0x5ee7
    rax = t124;

    // 0x14256bfb3: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3867;

    // 0x14256bfbd: mov r12, qword ptr [rbp - 0x88]
    r12 = v3553;

    // 0x14256bfc4: mov r9, r12
    r9 = v5129;

    // 0x14256bfe1: lea eax, [r8 + 4]
    rax = t125;

    // 0x14256bfe5: imul eax, edi
    rax = t126;

    // 0x14256bfe8: shr r8d, 0xd
    r8 = t127;

    // 0x14256bfec: add r8d, 0x1ff9
    r8 = t128;

    // 0x14256bff3: imul r8d, edi
    r8 = t129;

    // 0x14256bff7: lea ebx, [rax + 0x1ffe]
    rbx = t130;

    // 0x14256bffd: add eax, 0x1ffc
    rax = t131;

    // 0x14256c007: and eax, edx
    rax = t132;

    // 0x14256c009: and ebx, edx
    rbx = t133;

    // 0x14256c00f: mov r11, qword ptr [rbp - 0x48]
    r11 = v4476;

    // 0x14256c017: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4023;

    // 0x14256c01b: add r15, rdi
    r15 = v5238;

    // 0x14256c01e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3227;

    // 0x14256c02c: seta r13b
    r13 = t134;

    // 0x14256c030: add r13d, r8d
    r13 = t135;

    // 0x14256c050: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x14256c094: shl r13d, 0xd
    r13 = t136;

    // 0x14256c09c: add r14, rdi
    r14 = v5238;

    // 0x14256c09f: mov rax, rsi
    rax = v5248;

    // 0x14256c0aa: add r8, rdi
    r8 = v5238;

    // 0x14256c0b9: mov rbx, r11
    rbx = v5232;

    // 0x14256c0bc: add rcx, rdi
    rcx = v5238;

    // 0x14256c0bf: mov rsi, rdi
    rsi = v5238;

    // 0x14256c0d6: mov r11, r10
    r11 = v5120;

    // 0x14256c0fc: mov rdx, r12
    rdx = v5129;

    // 0x14256c133: mov r12, qword ptr [rbp - 0x18]
    r12 = v3555;

    // 0x14256c14a: imul rax, rcx
    rax = v5548;

    // 0x14256c15e: imul r8, qword ptr [rbp - 0x28]
    r8 = t137;

    // 0x14256c163: add rdx, r8
    rdx = t138;

    // 0x14256c189: mov r12, qword ptr [rbp - 0x70]
    r12 = v3246;

    // 0x14256c191: add rax, rdx
    rax = v5662;

    // 0x14256c19b: sub rsi, rdx
    rsi = v5654;

    // 0x14256c1a2: add rsi, rcx
    rsi = v5695;

    // 0x14256c1a5: mov r9, rsi
    r9 = v5707;

    // 0x14256c1a8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3447;

    // 0x14256c1ac: mov r8, rsi
    r8 = v5717;

    // 0x14256c1c5: mov rax, r8
    rax = v5721;

    // 0x14256c1cb: mov rdi, rax
    rdi = v5736;

    // 0x14256c1ce: mov rcx, rdx
    rcx = v5737;

    // 0x14256c1e0: mov rdx, rsi
    rdx = v5717;

    // 0x14256c1e3: mov rax, rsi
    rax = v5717;

    // 0x14256c1ff: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3227;

    // 0x14256c20b: add rax, rdi
    rax = v5741;

    // 0x14256c21a: lea rcx, [rax + r9]
    rcx = v5839;

    // 0x14256c221: add r9, r9
    r9 = v5843;

    // 0x14256c224: mov rdi, rcx
    rdi = v5841;

    // 0x14256c227: sub rcx, r9
    rcx = v5841;

    // 0x14256c22d: mov r9, rax
    r9 = v5823;

    // 0x14256c237: mov rdx, rax
    rdx = v5823;

    // 0x14256c259: mov rax, qword ptr [rbp - 0x38]
    rax = v5214;

    // 0x14256c25d: lea eax, [r13 + rax - 0x2000]
    rax = t139;

    // 0x14256c299: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x14256c2bd: mov r13, r12
    r13 = v5670;

    // 0x14256c2c4: sub rdx, rcx
    rdx = v6065;

    // 0x14256c2d4: lea rdx, [r9 + rcx]
    rdx = v6001;

    // 0x14256c2e2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3406;

    // 0x14256c2e6: mov r8, r9
    r8 = v6101;

    // 0x14256c2e9: xor r8, rdi
    r8 = t140;

    // 0x14256c2ec: imul r8, rdi
    r8 = t141;

    // 0x14256c2f0: mov rcx, r8
    rcx = v6112;

    // 0x14256c2f3: shr rcx, 0x3c
    rcx = t142;

    // 0x14256c2f7: mov rax, r8
    rax = v6112;

    // 0x14256c2fa: shr rax, 0x20
    rax = t143;

    // 0x14256c2fe: shr rax, cl
    rax = t144;

    // 0x14256c305: add rbx, rdx
    rbx = v6097;

    // 0x14256c30f: xor rax, r8
    rax = t145;

    // 0x14256c312: imul rax, rdi
    rax = t146;

    // 0x14256c320: mov rbx, r9
    rbx = v6101;

    // 0x14256c323: xor rbx, r8
    rbx = t147;

    // 0x14256c326: imul rbx, r8
    rbx = t148;

    // 0x14256c32a: mov rcx, rbx
    rcx = v6186;

    // 0x14256c32d: shr rcx, 0x3c
    rcx = t149;

    // 0x14256c331: mov rdx, rbx
    rdx = v6186;

    // 0x14256c334: shr rdx, 0x20
    rdx = t150;

    // 0x14256c338: shr rdx, cl
    rdx = t151;

    // 0x14256c345: mov r12, r9
    r12 = v6101;

    // 0x14256c348: xor r12, r15
    r12 = t152;

    // 0x14256c34b: imul r12, r15
    r12 = t153;

    // 0x14256c34f: mov rcx, r12
    rcx = v6226;

    // 0x14256c352: shr rcx, 0x3c
    rcx = t154;

    // 0x14256c356: mov rdi, r12
    rdi = v6226;

    // 0x14256c359: shr rdi, 0x20
    rdi = t155;

    // 0x14256c35d: shr rdi, cl
    rdi = t156;

    // 0x14256c360: xor rdx, rbx
    rdx = t157;

    // 0x14256c363: imul rdx, r8
    rdx = t158;

    // 0x14256c367: xor rdi, r12
    rdi = t159;

    // 0x14256c36a: imul rdi, r15
    rdi = t160;

    // 0x14256c378: mov rbx, r9
    rbx = v6101;

    // 0x14256c37b: xor rbx, r8
    rbx = t161;

    // 0x14256c37e: imul rbx, r8
    rbx = t162;

    // 0x14256c382: mov rcx, rbx
    rcx = v6288;

    // 0x14256c385: shr rcx, 0x3c
    rcx = t163;

    // 0x14256c389: mov r15, rbx
    r15 = v6288;

    // 0x14256c38c: shr r15, 0x20
    r15 = t164;

    // 0x14256c390: shr r15, cl
    r15 = t165;

    // 0x14256c393: xor r15, rbx
    r15 = t166;

    // 0x14256c396: imul r15, r8
    r15 = t167;

    // 0x14256c39a: xor rax, rdx
    rax = t168;

    // 0x14256c39d: xor rdi, rdx
    rdi = t169;

    // 0x14256c3a0: xor r15, rdx
    r15 = t170;

    // 0x14256c3b0: xor rcx, r15
    rcx = t171;

    // 0x14256c3b3: setne r8b
    r8 = t172;

    // 0x14256c3cb: xor r8, rdi
    r8 = t173;

    // 0x14256c3ce: setne r9b
    r9 = t174;

    // 0x14256c3e6: xor rdi, rax
    rdi = t175;

    // 0x14256c3e9: setne r9b
    r9 = t176;

    // 0x14256c3f4: or rdi, r8
    rdi = t177;

    // 0x14256c3f9: or rdi, rcx
    rdi = t178;

    // 0x14256c3fc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3447;

    // 0x14256c40b: sete al
    rax = t179;

    // 0x14256c40e: mov rdi, rax
    rdi = v6472;

    // 0x14256c41b: mov r10, r11
    r10 = v5464;

    // 0x14256c42e: mov rbx, rcx
    rbx = v6489;

    // 0x14256c438: mov rax, qword ptr [rbp - 0x40]
    rax = v5409;

    // 0x14256c43c: mov rax, qword ptr [rax + r8]
    rax = v6457;

    // 0x14256c444: mov r12, qword ptr [rbp - 0x50]
    r12 = v5504;

    // 0x14256c448: and edi, r12d
    rdi = t180;

    // 0x14256c46a: or rax, qword ptr [rbp - 0xc0]
    rax = v5474;

    // 0x14256c471: or rax, rdi
    rax = v6528;

    // 0x14256c474: mov r11, rax
    r11 = v6591;

    // 0x14256c47b: mov r13, rdi
    r13 = v6528;

    // 0x14256c496: xor rbx, qword ptr [rbp - 0xd8]
    rbx = t181;

    // 0x14256c4a4: mov rax, qword ptr [rbp - 0x78]
    rax = v3512;

    // 0x14256c4a8: sub rax, rsi
    rax = t182;

    // 0x14256c4b9: lea rdi, [rax + r14]
    rdi = t183;

    // 0x14256c4bd: imul rdi, r11
    rdi = t184;

    // 0x14256c4c8: mov rax, r14
    rax = v6683;

    // 0x14256c4cb: sub rax, rdi
    rax = t185;

    // 0x14256c4d5: mov rdi, rax
    rdi = v6704;

    // 0x14256c4d8: sub rdi, rsi
    rdi = t186;

    // 0x14256c4df: lea rcx, [rdi + rbx]
    rcx = t187;

    // 0x14256c4ee: sub rdi, rcx
    rdi = v6725;

    // 0x14256c4f1: mov rax, qword ptr [rbp - 0x60]
    rax = v5440;

    // 0x14256c4f5: add rdi, qword ptr [rax + r8]
    rdi = v6752;

    // 0x14256c507: mov r8, qword ptr [rbp - 0x80]
    r8 = v3473;

    // 0x14256c50b: mov rdi, r8
    rdi = v6783;

    // 0x14256c50e: xor rdi, rsi
    rdi = t188;

    // 0x14256c511: imul rdi, rsi
    rdi = t189;

    // 0x14256c515: mov rcx, rdi
    rcx = v6794;

    // 0x14256c518: shr rcx, 0x3c
    rcx = t190;

    // 0x14256c51c: mov rax, rdi
    rax = v6794;

    // 0x14256c51f: shr rax, 0x20
    rax = t191;

    // 0x14256c523: shr rax, cl
    rax = t192;

    // 0x14256c530: mov r14, r8
    r14 = v6783;

    // 0x14256c533: xor r14, r11
    r14 = t193;

    // 0x14256c536: imul r14, r11
    r14 = t194;

    // 0x14256c53a: mov rcx, r14
    rcx = v6834;

    // 0x14256c53d: shr rcx, 0x3c
    rcx = t195;

    // 0x14256c541: mov r15, r14
    r15 = v6834;

    // 0x14256c544: shr r15, 0x20
    r15 = t196;

    // 0x14256c548: shr r15, cl
    r15 = t197;

    // 0x14256c54b: xor rax, rdi
    rax = t198;

    // 0x14256c54e: imul rax, rsi
    rax = t199;

    // 0x14256c552: xor r15, r14
    r15 = t200;

    // 0x14256c555: imul r15, r11
    r15 = t201;

    // 0x14256c559: xor r15, rax
    r15 = t202;

    // 0x14256c566: add rsi, r15
    rsi = t203;

    // 0x14256c573: mov r11, r8
    r11 = v6783;

    // 0x14256c576: xor r11, rdi
    r11 = t204;

    // 0x14256c579: imul r11, rdi
    r11 = t205;

    // 0x14256c57d: mov rcx, r11
    rcx = v6913;

    // 0x14256c580: shr rcx, 0x3c
    rcx = t206;

    // 0x14256c584: mov r14, r11
    r14 = v6913;

    // 0x14256c587: shr r14, 0x20
    r14 = t207;

    // 0x14256c58b: shr r14, cl
    r14 = t208;

    // 0x14256c58e: xor r14, r11
    r14 = t209;

    // 0x14256c591: imul r14, rdi
    r14 = t210;

    // 0x14256c595: xor r14, rax
    r14 = t211;

    // 0x14256c5a2: xor r11, r14
    r11 = t212;

    // 0x14256c5af: mov r14, r8
    r14 = v6783;

    // 0x14256c5b2: xor r14, rdi
    r14 = t213;

    // 0x14256c5b5: imul r14, rdi
    r14 = t214;

    // 0x14256c5b9: mov rcx, r14
    rcx = v6980;

    // 0x14256c5bc: shr rcx, 0x3c
    rcx = t215;

    // 0x14256c5c0: mov r15, r14
    r15 = v6980;

    // 0x14256c5c3: shr r15, 0x20
    r15 = t216;

    // 0x14256c5c7: shr r15, cl
    r15 = t217;

    // 0x14256c5ca: xor r15, r14
    r15 = t218;

    // 0x14256c5cd: imul r15, rdi
    r15 = t219;

    // 0x14256c5d1: xor r15, rax
    r15 = t220;

    // 0x14256c5de: xor rcx, r15
    rcx = t221;

    // 0x14256c5e3: or rcx, r11
    rcx = t222;

    // 0x14256c5e6: sete dil
    rdi = t223;

    // 0x14256c5f4: mov r14, r8
    r14 = v6783;

    // 0x14256c5f7: xor r14, r11
    r14 = t224;

    // 0x14256c5fa: imul r14, r11
    r14 = t225;

    // 0x14256c5fe: mov rcx, r14
    rcx = v7063;

    // 0x14256c601: shr rcx, 0x3c
    rcx = t226;

    // 0x14256c605: mov r15, r14
    r15 = v7063;

    // 0x14256c608: shr r15, 0x20
    r15 = t227;

    // 0x14256c60c: shr r15, cl
    r15 = t228;

    // 0x14256c60f: xor r15, r14
    r15 = t229;

    // 0x14256c612: imul r15, r11
    r15 = t230;

    // 0x14256c616: xor r15, rax
    r15 = t231;

    // 0x14256c628: sete al
    rax = t232;

    // 0x14256c62b: and eax, edi
    rax = t233;

    // 0x14256c62d: imul rax, rsi
    rax = t234;

    // 0x14256c63b: mov r8, qword ptr [rbp - 0x68]
    r8 = v3406;

    // 0x14256c63f: mov r11, r8
    r11 = v7143;

    // 0x14256c642: xor r11, rsi
    r11 = t235;

    // 0x14256c645: imul r11, rsi
    r11 = t236;

    // 0x14256c649: mov rcx, r11
    rcx = v7154;

    // 0x14256c64c: shr rcx, 0x3c
    rcx = t237;

    // 0x14256c650: mov rdi, r11
    rdi = v7154;

    // 0x14256c653: shr rdi, 0x20
    rdi = t238;

    // 0x14256c657: shr rdi, cl
    rdi = t239;

    // 0x14256c65a: xor rdi, r11
    rdi = t240;

    // 0x14256c65d: imul rdi, rsi
    rdi = t241;

    // 0x14256c661: xor rdi, rdx
    rdi = t242;

    // 0x14256c66b: mov rdx, r12
    rdx = v6525;

    // 0x14256c67f: sub rcx, rax
    rcx = t243;

    // 0x14256c682: add rcx, 0x5274d
    rcx = t244;

    // 0x14256c689: imul rcx, rdx
    rcx = v7242;

    // 0x14256c68d: add rcx, rax
    rcx = t245;

    // 0x14256c690: mov rax, rdi
    rax = v7194;

    // 0x14256c693: sub rax, rcx
    rax = t246;

    // 0x14256c6a0: add r12, rax
    r12 = t247;

    // 0x14256c6a3: imul r12, r13
    r12 = t248;

    // 0x14256c6a7: add r12, rcx
    r12 = t249;

    // 0x14256c6b4: mov rax, r8
    rax = v7143;

    // 0x14256c6b7: xor rax, rsi
    rax = t250;

    // 0x14256c6ba: imul rax, rsi
    rax = t251;

    // 0x14256c6be: mov rcx, rax
    rcx = v7305;

    // 0x14256c6c1: shr rcx, 0x3c
    rcx = t252;

    // 0x14256c6c5: mov rdx, rax
    rdx = v7305;

    // 0x14256c6c8: shr rdx, 0x20
    rdx = t253;

    // 0x14256c6cc: shr rdx, cl
    rdx = t254;

    // 0x14256c6cf: xor rdx, rax
    rdx = t255;

    // 0x14256c6dc: mov r14, r8
    r14 = v7143;

    // 0x14256c6df: xor r14, r11
    r14 = t256;

    // 0x14256c6e2: imul r14, r11
    r14 = t257;

    // 0x14256c6e6: mov rcx, r14
    rcx = v7352;

    // 0x14256c6e9: shr rcx, 0x3c
    rcx = t258;

    // 0x14256c6ed: mov rax, r14
    rax = v7352;

    // 0x14256c6f0: shr rax, 0x20
    rax = t259;

    // 0x14256c6f4: shr rax, cl
    rax = t260;

    // 0x14256c6f7: imul rdx, rsi
    rdx = t261;

    // 0x14256c6fb: xor rax, r14
    rax = t262;

    // 0x14256c6fe: imul rax, r11
    rax = t263;

    // 0x14256c702: xor rdx, rax
    rdx = t264;

    // 0x14256c70f: mov r11, r8
    r11 = v7143;

    // 0x14256c712: xor r11, rsi
    r11 = t265;

    // 0x14256c715: imul r11, rsi
    r11 = t266;

    // 0x14256c719: mov rcx, r11
    rcx = v7414;

    // 0x14256c71c: shr rcx, 0x3c
    rcx = t267;

    // 0x14256c720: mov r14, r11
    r14 = v7414;

    // 0x14256c723: shr r14, 0x20
    r14 = t268;

    // 0x14256c727: shr r14, cl
    r14 = t269;

    // 0x14256c734: xor rcx, rdx
    rcx = t270;

    // 0x14256c737: mov rdi, rcx
    rdi = v7445;

    // 0x14256c741: xor r14, r11
    r14 = t271;

    // 0x14256c744: imul r14, rsi
    r14 = t272;

    // 0x14256c748: xor r14, rax
    r14 = t273;

    // 0x14256c755: xor rcx, r14
    rcx = t274;

    // 0x14256c758: mov r15, rcx
    r15 = v7485;

    // 0x14256c76c: mov rsi, r8
    rsi = v7143;

    // 0x14256c76f: xor rsi, rdx
    rsi = t275;

    // 0x14256c772: imul rsi, rdx
    rsi = t276;

    // 0x14256c776: mov rcx, rsi
    rcx = v7516;

    // 0x14256c779: shr rcx, 0x3c
    rcx = t277;

    // 0x14256c77d: mov r11, rsi
    r11 = v7516;

    // 0x14256c780: shr r11, 0x20
    r11 = t278;

    // 0x14256c784: shr r11, cl
    r11 = t279;

    // 0x14256c787: xor r11, rsi
    r11 = t280;

    // 0x14256c78a: imul r11, rdx
    r11 = t281;

    // 0x14256c78e: xor r11, rax
    r11 = t282;

    // 0x14256c79b: xor rdx, r11
    rdx = t283;

    // 0x14256c7af: sub r13, r12
    r13 = t284;

    // 0x14256c7b6: mov rbx, r9
    rbx = v6733;

    // 0x14256c7b9: mov rax, r15
    rax = v7492;

    // 0x14256c7bc: or rax, rdi
    rax = t285;

    // 0x14256c7c1: or rax, rdx
    rax = t286;

    // 0x14256c7c4: sete cl
    rcx = t287;

    // 0x14256c7c7: mov r11d, ecx
    r11 = t288;

    // 0x14256c7da: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2910;

    // 0x14256c7e1: xor rdx, rax
    rdx = t289;

    // 0x14256c7e4: imul rdx, rax
    rdx = t290;

    // 0x14256c7e8: mov rcx, rdx
    rcx = v7645;

    // 0x14256c7eb: shr rcx, 0x3c
    rcx = t291;

    // 0x14256c7ef: mov rsi, rdx
    rsi = v7645;

    // 0x14256c7f2: shr rsi, 0x20
    rsi = t292;

    // 0x14256c7f6: shr rsi, cl
    rsi = t293;

    // 0x14256c7f9: xor rsi, rdx
    rsi = t294;

    // 0x14256c7fc: imul rsi, rax
    rsi = t295;

    // 0x14256c800: xor rsi, qword ptr [rbp - 0x30]
    rsi = t296;

    // 0x14256c80b: mov rax, rsi
    rax = v7685;

    // 0x14256c80e: sub rax, r12
    rax = t297;

    // 0x14256c811: sub rax, r13
    rax = v7705;

    // 0x14256c81e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6512;

    // 0x14256c822: mov r8, rdi
    r8 = v7723;

    // 0x14256c825: xor r8, rsi
    r8 = v7721;

    // 0x14256c82c: mov rcx, r8
    rcx = v7734;

    // 0x14256c833: mov r15, r8
    r15 = v7734;

    // 0x14256c847: add rdx, rax
    rdx = t298;

    // 0x14256c85b: mov r8, rdi
    r8 = v7723;

    // 0x14256c85e: mov r9, rdi
    r9 = v7723;

    // 0x14256c861: xor r8, rax
    r8 = v7784;

    // 0x14256c868: mov rcx, r8
    rcx = v7797;

    // 0x14256c86f: mov rsi, r8
    rsi = v7797;

    // 0x14256c880: mov r14, qword ptr [rbp - 0x28]
    r14 = v3208;

    // 0x14256c884: or r14d, r11d
    r14 = t299;

    // 0x14256c8b1: mov r8, r9
    r8 = v7788;

    // 0x14256c8b4: mov r10, r9
    r10 = v7788;

    // 0x14256c8b7: xor r8, rax
    r8 = v7881;

    // 0x14256c8be: mov rcx, r8
    rcx = v7894;

    // 0x14256c8c5: mov r15, r8
    r15 = v7894;

    // 0x14256c8f8: mov r15, r10
    r15 = v7885;

    // 0x14256c8fb: xor r15, rax
    r15 = v7957;

    // 0x14256c902: mov rcx, r15
    rcx = v7968;

    // 0x14256c909: mov r8, r15
    r8 = v7968;

    // 0x14256c930: setne r11b
    r11 = t300;

    // 0x14256c942: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3919;

    // 0x14256c950: mov rcx, r8
    rcx = v8051;

    // 0x14256c957: mov rax, r8
    rax = v8051;

    // 0x14256c961: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5676;

    // 0x14256c968: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5808;

    // 0x14256c96c: mov r9, qword ptr [rbp - 0x140]
    r9 = v6145;

    // 0x14256c989: add rdi, r12
    rdi = v7286;

    // 0x14256c98c: sub rax, r12
    rax = t301;

    // 0x14256c98f: sub rax, r13
    rax = v8125;

    // 0x14256c992: sub rax, rdx
    rax = v8133;

    // 0x14256c99c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3227;

    // 0x14256c9ad: sub rcx, rdi
    rcx = t302;

    // 0x14256c9b8: sub rax, rcx
    rax = v8141;

    // 0x14256c9c5: add rdx, rax
    rdx = t303;

    // 0x14256c9c8: add rdi, qword ptr [rbp - 0xe8]
    rdi = t304;

    // 0x14256c9cf: add rdi, rcx
    rdi = v8210;

    // 0x14256c9d2: mov r10, qword ptr [rbp - 0x48]
    r10 = v4476;

    // 0x14256c9e7: add rdi, rax
    rdi = t305;

    // 0x14256c9ea: add rdi, rdx
    rdi = v8241;

    // 0x14256c9f1: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3544;

    // 0x14256ca0f: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3367;

    // 0x14256ca16: imul r13, r15
    r13 = t306;

    // 0x14256ca1a: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2910;

    // 0x14256ca21: sub r15, r12
    r15 = t307;

    // 0x14256ca24: mov r11, qword ptr [rbp - 0x38]
    r11 = v6591;

    // 0x14256ca28: mov rcx, r11
    rcx = v8298;

    // 0x14256ca2b: imul rcx, r15
    rcx = t308;

    // 0x14256ca2f: lea rax, [r12 + rcx]
    rax = t309;

    // 0x14256ca33: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3553;

    // 0x14256ca3a: sub rdx, rax
    rdx = t310;

    // 0x14256ca3d: add rsi, rdx
    rsi = t311;

    // 0x14256ca40: mov rdx, rsi
    rdx = v8318;

    // 0x14256ca43: mov r9, rbx
    r9 = v7597;

    // 0x14256ca51: add rax, rdx
    rax = v8306;

    // 0x14256ca54: add rdx, rcx
    rdx = v8302;

    // 0x14256ca57: sub r15, rdx
    r15 = t312;

    // 0x14256ca5a: sub r13, rax
    r13 = t313;

    // 0x14256ca61: sub r15, r13
    r15 = v8361;

    // 0x14256ca64: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3867;

    // 0x14256ca71: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6512;

    // 0x14256ca82: add rcx, r15
    rcx = t314;

    // 0x14256ca85: sub rdx, rax
    rdx = t315;

    // 0x14256ca88: sub rdx, r13
    rdx = v8425;

    // 0x14256ca8b: add r13, rax
    r13 = v8345;

    // 0x14256ca92: sub rdx, rcx
    rdx = v8433;

    // 0x14256ca95: add r13, rcx
    r13 = v8441;

    // 0x14256ca98: mov rbx, r10
    rbx = v8228;

    // 0x14256ca9f: add r13, rdx
    r13 = v8461;

    // 0x14256caa2: mov rax, qword ptr [rbp - 0x80]
    rax = v3473;

    // 0x14256caa6: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3380;

    // 0x14256caad: sub rax, rcx
    rax = t316;

    // 0x14256cab4: add rax, rcx
    rax = v8485;

    // 0x14256cab7: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3393;

    // 0x14256cabe: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6626;

    // 0x14256cadf: mov r8, r12
    r8 = v8288;

    // 0x14256cae2: xor r8, rdx
    r8 = t317;

    // 0x14256cae5: imul r8, rdx
    r8 = t318;

    // 0x14256cae9: mov rcx, r8
    rcx = v8540;

    // 0x14256caec: shr rcx, 0x3c
    rcx = t319;

    // 0x14256caf0: mov r10, r8
    r10 = v8540;

    // 0x14256caf3: shr r10, 0x20
    r10 = t320;

    // 0x14256caf7: shr r10, cl
    r10 = t321;

    // 0x14256cafa: xor r10, r8
    r10 = t322;

    // 0x14256cafd: imul r10, rdx
    r10 = t323;

    // 0x14256cb0b: mov r8, r12
    r8 = v8288;

    // 0x14256cb0e: xor r8, rdx
    r8 = t324;

    // 0x14256cb11: imul r8, rdx
    r8 = t325;

    // 0x14256cb15: mov rcx, r8
    rcx = v8591;

    // 0x14256cb18: mov r15, r8
    r15 = v8591;

    // 0x14256cb1b: shr rcx, 0x3c
    rcx = t326;

    // 0x14256cb1f: shr r8, 0x20
    r8 = t327;

    // 0x14256cb23: shr r8, cl
    r8 = t328;

    // 0x14256cb26: xor r8, r15
    r8 = t329;

    // 0x14256cb29: imul r8, rdx
    r8 = t330;

    // 0x14256cb2d: xor r8, r10
    r8 = t331;

    // 0x14256cb3a: xor rcx, r8
    rcx = t332;

    // 0x14256cb47: imul rdx, rcx
    rdx = t333;

    // 0x14256cb4b: mov r15, r11
    r15 = v8298;

    // 0x14256cb4e: or r15, r9
    r15 = v8653;

    // 0x14256cb51: imul r15, rsi
    r15 = t334;

    // 0x14256cb55: sub rdx, rdi
    rdx = t335;

    // 0x14256cb58: sub rdx, r15
    rdx = t336;

    // 0x14256cb65: add r8, rdx
    r8 = t337;

    // 0x14256cb7d: sub rsi, r15
    rsi = t338;

    // 0x14256cb80: sub rsi, r8
    rsi = v8717;

    // 0x14256cb83: add r15, r11
    r15 = v8662;

    // 0x14256cb86: add r15, r8
    r15 = v8733;

    // 0x14256cb89: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8160;

    // 0x14256cb8d: mov r12, rcx
    r12 = v8749;

    // 0x14256cb90: or r12, rbx
    r12 = v8469;

    // 0x14256cb97: add r15, rsi
    r15 = v8741;

    // 0x14256cb9a: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3565;

    // 0x14256cba1: add rdx, qword ptr [rbp - 0x68]
    rdx = t339;

    // 0x14256cba5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3553;

    // 0x14256cbac: sub rdx, rsi
    rdx = t340;

    // 0x14256cbaf: mov r10, r12
    r10 = v8753;

    // 0x14256cbb2: or r10, qword ptr [rbp - 0xe0]
    r10 = v3278;

    // 0x14256cbb9: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6566;

    // 0x14256cbc0: or rdi, r14
    rdi = v7847;

    // 0x14256cbc3: or rdi, r10
    rdi = v8794;

    // 0x14256cbc6: imul rdi, rdx
    rdi = v8784;

    // 0x14256cbca: add rdi, qword ptr [rbp - 0x1e8]
    rdi = t341;

    // 0x14256cbd1: mov r8, qword ptr [rbp - 0x118]
    r8 = v7565;

    // 0x14256cbd8: or r8, qword ptr [rbp - 0x128]
    r8 = t342;

    // 0x14256cbe1: or r8, qword ptr [rbp - 0x130]
    r8 = t343;

    // 0x14256cbe8: setne dl
    rdx = t344;

    // 0x14256cbee: mov r14, qword ptr [rbp - 0x208]
    r14 = v3165;

    // 0x14256cbf5: or r14, qword ptr [rbp - 0x218]
    r14 = t345;

    // 0x14256cbfc: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v2673;

    // 0x14256cc03: mov r9, qword ptr [rbp - 0x10]
    r9 = v8249;

    // 0x14256cc1a: mov r13, r14
    r13 = v8870;

    // 0x14256cc1d: setne r8b
    r8 = t346;

    // 0x14256cc21: and r8d, edx
    r8 = t347;

    // 0x14256cc24: or r8, r10
    r8 = t348;

    // 0x14256cc31: imul rax, r8
    rax = t349;

    // 0x14256cc3f: add rdx, rax
    rdx = t350;

    // 0x14256cc42: imul rdx, rsi
    rdx = t351;

    // 0x14256cc4d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6512;

    // 0x14256cc51: mov rdx, rdi
    rdx = v8979;

    // 0x14256cc54: mov r14, qword ptr [rbp - 0x200]
    r14 = v3419;

    // 0x14256cc5b: or rdx, r14
    rdx = v8983;

    // 0x14256cc5e: lea rax, [rdi + r14]
    rax = v8983;

    // 0x14256cc62: mov r8, rax
    r8 = v8992;

    // 0x14256cc68: mov rdx, r14
    rdx = v8983;

    // 0x14256cc75: and rdx, rsi
    rdx = t352;

    // 0x14256cc78: and r8, rsi
    r8 = t353;

    // 0x14256cc7b: shr r14, 0x28
    r14 = t354;

    // 0x14256cc86: or r10d, r14d
    r10 = t355;

    // 0x14256cc8c: adc edi, r14d
    rdi = t356;

    // 0x14256cc95: sbb edi, r10d
    rdi = t357;

    // 0x14256cc98: shl rdi, 0x28
    rdi = t358;

    // 0x14256cc9c: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3434;

    // 0x14256cca3: sub rax, rdx
    rax = t359;

    // 0x14256cca6: add rax, rdi
    rax = t360;

    // 0x14256ccad: add rax, rdx
    rax = v9094;

    // 0x14256ccb7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3447;

    // 0x14256ccbb: mov rax, qword ptr [rbp - 0x198]
    rax = v6001;

    // 0x14256ccc5: mov r8, qword ptr [rbp - 0x38]
    r8 = v6591;

    // 0x14256ccc9: imul r8, rsi
    r8 = t361;

    // 0x14256cccd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6489;

    // 0x14256ccd7: add rax, r8
    rax = t362;

    // 0x14256ccda: sub rdx, r8
    rdx = t363;

    // 0x14256ccdd: sub rsi, r8
    rsi = t364;

    // 0x14256cce0: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7597;

    // 0x14256cceb: add rax, rdx
    rax = v9163;

    // 0x14256ccee: sub rsi, rdx
    rsi = v9179;

    // 0x14256ccf1: mov r9, rcx
    r9 = v8749;

    // 0x14256ccf4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7847;

    // 0x14256ccf8: or r9, rcx
    r9 = v9211;

    // 0x14256ccfb: mov rdx, r9
    rdx = v9213;

    // 0x14256ccfe: or rdx, rbx
    rdx = v8469;

    // 0x14256cd09: add rsi, rax
    rsi = v9193;

    // 0x14256cd13: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3460;

    // 0x14256cd1a: mov r14, qword ptr [rbp - 0x220]
    r14 = v3525;

    // 0x14256cd21: sub r10, r14
    r10 = t365;

    // 0x14256cd24: mov rax, qword ptr [rbp - 0x40]
    rax = v6528;

    // 0x14256cd28: or rax, qword ptr [rbp - 0x50]
    rax = t366;

    // 0x14256cd2c: imul rax, r10
    rax = t367;

    // 0x14256cd30: lea rdx, [r14 + rax]
    rdx = t368;

    // 0x14256cd34: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6644;

    // 0x14256cd3b: sub rsi, rdx
    rsi = t369;

    // 0x14256cd42: sub r10, rax
    r10 = t370;

    // 0x14256cd45: sub r10, rsi
    r10 = v9304;

    // 0x14256cd48: mov r8, r10
    r8 = v9312;

    // 0x14256cd4b: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v3879;

    // 0x14256cd55: sub r10, rsi
    r10 = v9324;

    // 0x14256cd58: sub r10, rax
    r10 = t371;

    // 0x14256cd5b: add rsi, rdx
    rsi = v9288;

    // 0x14256cd5e: mov rax, r8
    rax = v9320;

    // 0x14256cd65: sub r10, rax
    r10 = v9340;

    // 0x14256cd68: add rsi, rax
    rsi = v9348;

    // 0x14256cd6f: add rsi, r10
    rsi = v9370;

    // 0x14256cd79: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6365;

    // 0x14256cd80: or rdx, qword ptr [rbp - 0x178]
    rdx = t372;

    // 0x14256cd87: mov rax, qword ptr [rbp - 0x180]
    rax = v6394;

    // 0x14256cd8e: or rax, rdx
    rax = t373;

    // 0x14256cd91: or rax, qword ptr [rbp - 0xc0]
    rax = v9412;

    // 0x14256cd98: or rax, r15
    rax = v9419;

    // 0x14256cd9b: or rax, rcx
    rax = v9426;

    // 0x14256cd9e: or rax, r12
    rax = v9433;

    // 0x14256cda1: mov rdx, rax
    rdx = v9440;

    // 0x14256cdae: imul rax, rdx
    rax = t374;

    // 0x14256cdbc: add rdx, rax
    rdx = t375;

    // 0x14256cdbf: imul rdx, qword ptr [rbp - 0x80]
    rdx = t376;

    // 0x14256cdd5: mov r14, qword ptr [rbp - 0x228]
    r14 = v3499;

    // 0x14256cddc: sub r14, r8
    r14 = v9484;

    // 0x14256cde4: mov r15, qword ptr [rbp - 0x230]
    r15 = v3486;

    // 0x14256cdeb: sbb r15, r10
    r15 = v9496;

    // 0x14256cdee: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6553;

    // 0x14256cdfc: mov rax, qword ptr [rbp - 0x1f8]
    rax = v4173;

    // 0x14256ce0f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3227;

    // 0x14256ce17: mov r12, rax
    r12 = v9535;

    // 0x14256ce28: mov eax, dword ptr [rbp - 0xa0]
    rax = t377;

    // 0x14256ce2e: and al, byte ptr [rbp - 0xa4]
    rax = t378;

    // 0x14256ce34: mov edi, dword ptr [rbp - 0x94]
    rdi = t379;

    // 0x14256ce3a: or dil, al
    rdi = t380;

    // 0x14256ce3d: movzx eax, dil
    rax = t381;

    // 0x14256ce4b: or rax, rbx
    rax = v9602;

    // 0x14256ce4e: or rax, r12
    rax = v9609;

    // 0x14256ce51: or rax, rdx
    rax = v9616;

    // 0x14256ce54: mov rbx, r15
    rbx = v9498;

    // 0x14256ce5e: or rdx, rbx
    rdx = v9632;

    // 0x14256ce61: add rax, r8
    rax = v9482;

    // 0x14256ce75: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6704;

    // 0x14256ce7c: add rax, qword ptr [rbp - 0x78]
    rax = t382;

    // 0x14256ce80: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6737;

    // 0x14256ce87: sub rax, rdx
    rax = v9688;

    // 0x14256ce8e: add r11, qword ptr [rbp - 0x1a8]
    r11 = v6687;

    // 0x14256ce95: add r11, rdx
    r11 = v9710;

    // 0x14256ce98: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6762;

    // 0x14256ce9c: sub rdx, rax
    rdx = v9726;

    // 0x14256ce9f: add r11, rax
    r11 = v9718;

    // 0x14256cea2: mov r10, qword ptr [rbp - 0x48]
    r10 = v8469;

    // 0x14256ceaa: add r11, rdx
    r11 = v9736;

    // 0x14256ceb4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7194;

    // 0x14256cebb: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7685;

    // 0x14256cec2: sub rdx, rcx
    rdx = t383;

    // 0x14256cecf: add rax, rdx
    rax = t384;

    // 0x14256ced2: mov r8, qword ptr [rbp - 0x28]
    r8 = v7847;

    // 0x14256ceda: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3354;

    // 0x14256cee1: add rcx, rdx
    rcx = t385;

    // 0x14256cee4: add rcx, rax
    rcx = v9799;

    // 0x14256cef1: sub rax, rcx
    rax = t386;

    // 0x14256cef4: mov rsi, rcx
    rsi = v9807;

    // 0x14256cf01: add rcx, rsi
    rcx = t387;

    // 0x14256cf04: mov r9, qword ptr [rbp - 0x30]
    r9 = v8160;

    // 0x14256cf0c: add rcx, rax
    rcx = v9829;

    // 0x14256cf34: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7214;

    // 0x14256cf38: imul rax, rsi
    rax = v9883;

    // 0x14256cf46: imul rsi, rcx
    rsi = v9891;

    // 0x14256cf58: imul rdx, qword ptr [rbp - 0x40]
    rdx = t388;

    // 0x14256cf5d: sub rsi, rdx
    rsi = t389;

    // 0x14256cf6a: add rdi, rsi
    rdi = t390;

    // 0x14256cf75: sub rsi, rdi
    rsi = v9905;

    // 0x14256cf78: add rcx, rsi
    rcx = t391;

    // 0x14256cf7f: sub rsi, rcx
    rsi = v9927;

    // 0x14256cf8c: add r8, rsi
    r8 = t392;

    // 0x14256cf8f: add r8, 0xdb109
    r8 = t393;

    // 0x14256cf9a: sub rsi, r8
    rsi = v9947;

    // 0x14256cfa7: add r9, rsi
    r9 = t394;

    // 0x14256cfb5: add rax, rdx
    rax = t395;

    // 0x14256cfb8: add rax, rdi
    rax = v10007;

    // 0x14256cfbb: add rax, rcx
    rax = v10015;

    // 0x14256cfbe: add rax, r8
    rax = v10023;

    // 0x14256cfc1: add rax, r9
    rax = v10031;

    // 0x14256cfc4: add rax, qword ptr [rbp - 0x10]
    rax = t396;

    // 0x14256cfd2: add rcx, rax
    rcx = t397;

    // 0x14256cfd5: mov r12, r13
    r12 = v8929;

    // 0x14256cfdf: pop rbp
    rbp = v2057;

    // 0x1403e7fa7: mov rsp, r12
    rsp = v10065;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8475;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8499;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8764;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8821;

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
    r9 = v9116;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9244;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9382;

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
    rdi = v9465;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9750;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e7fb7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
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
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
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
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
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
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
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
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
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

    // 0x1403c52aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c4f72f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c4f73d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c4f752: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14256b7f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14256b830: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14256b8c6: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t482;
    *(uint8_t*)0x7fff001fed66 = t483;
    *(uint8_t*)0x7fff001fed65 = t484;
    *(uint8_t*)0x7fff001fed64 = t485;
    *(uint8_t*)0x7fff001fed63 = t486;
    *(uint8_t*)0x7fff001fed62 = t487;
    *(uint8_t*)0x7fff001fed61 = t488;
    *(uint64_t*)0x7fff001fed60 = v2910;

    // 0x14256b8ef: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t489;
    *(uint8_t*)0x7fff001fee06 = t490;
    *(uint8_t*)0x7fff001fee05 = t491;
    *(uint8_t*)0x7fff001fee04 = t492;
    *(uint8_t*)0x7fff001fee03 = t493;
    *(uint8_t*)0x7fff001fee02 = t494;
    *(uint8_t*)0x7fff001fee01 = t495;
    *(uint64_t*)0x7fff001fee00 = v2966;

    // 0x14256b905: mov qword ptr [rbp - 0x218], r9
    *(uint8_t*)0x7fff001fec1f = t496;
    *(uint8_t*)0x7fff001fec1e = t497;
    *(uint8_t*)0x7fff001fec1d = t498;
    *(uint8_t*)0x7fff001fec1c = t499;
    *(uint8_t*)0x7fff001fec1b = t500;
    *(uint8_t*)0x7fff001fec1a = t501;
    *(uint8_t*)0x7fff001fec19 = t502;
    *(uint64_t*)0x7fff001fec18 = v3075;

    // 0x14256b90f: mov ebx, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x14256b911: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t504;
    *(uint32_t*)0x7fff001fed8c = t503;

    // 0x14256b953: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t505;
    *(uint8_t*)0x7fff001fec2e = t506;
    *(uint8_t*)0x7fff001fec2d = t507;
    *(uint8_t*)0x7fff001fec2c = t508;
    *(uint8_t*)0x7fff001fec2b = t509;
    *(uint8_t*)0x7fff001fec2a = t510;
    *(uint8_t*)0x7fff001fec29 = t511;
    *(uint64_t*)0x7fff001fec28 = v3165;

    // 0x14256b962: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t512;
    *(uint32_t*)0x7fff001fed90 = t513;

    // 0x14256b96b: and r8d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x14256b982: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x809ded6fa1056d12;

    // 0x14256b996: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb4ac525bb3b14312;

    // 0x14256b99d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3246;

    // 0x14256b9ae: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb4ac525bb3b14311;

    // 0x14256b9bb: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3278;

    // 0x14256b9e6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xda;
    *(uint8_t*)0x7fff001fed4e = 0x3b;
    *(uint8_t*)0x7fff001fed4d = 0x48;
    *(uint8_t*)0x7fff001fed4c = 0x24;
    *(uint8_t*)0x7fff001fed4b = 0x6f;
    *(uint8_t*)0x7fff001fed4a = 0xae;
    *(uint8_t*)0x7fff001fed49 = 0x84;
    *(uint64_t*)0x7fff001fed48 = v3354;

    // 0x14256b9f2: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v3367;

    // 0x14256b9fe: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t522;
    *(uint8_t*)0x7fff001fec66 = t523;
    *(uint8_t*)0x7fff001fec65 = t524;
    *(uint8_t*)0x7fff001fec64 = t525;
    *(uint8_t*)0x7fff001fec63 = t526;
    *(uint8_t*)0x7fff001fec62 = t527;
    *(uint8_t*)0x7fff001fec61 = t528;
    *(uint64_t*)0x7fff001fec60 = v3380;

    // 0x14256ba0a: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x60;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v3393;

    // 0x14256ba16: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t529;
    *(uint8_t*)0x7fff001fedce = t530;
    *(uint8_t*)0x7fff001fedcd = t531;
    *(uint8_t*)0x7fff001fedcc = t532;
    *(uint8_t*)0x7fff001fedcb = t533;
    *(uint8_t*)0x7fff001fedca = t534;
    *(uint8_t*)0x7fff001fedc9 = t535;
    *(uint64_t*)0x7fff001fedc8 = v3406;

    // 0x14256ba22: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t536;
    *(uint8_t*)0x7fff001fec36 = t537;
    *(uint8_t*)0x7fff001fec35 = t538;
    *(uint8_t*)0x7fff001fec34 = t539;
    *(uint8_t*)0x7fff001fec33 = t540;
    *(uint8_t*)0x7fff001fec32 = t541;
    *(uint8_t*)0x7fff001fec31 = t542;
    *(uint64_t*)0x7fff001fec30 = v3419;

    // 0x14256ba39: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t543;
    *(uint8_t*)0x7fff001fec26 = t544;
    *(uint8_t*)0x7fff001fec25 = t545;
    *(uint8_t*)0x7fff001fec24 = t546;
    *(uint8_t*)0x7fff001fec23 = t547;
    *(uint8_t*)0x7fff001fec22 = t548;
    *(uint8_t*)0x7fff001fec21 = t549;
    *(uint64_t*)0x7fff001fec20 = v3434;

    // 0x14256ba48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3447;

    // 0x14256ba54: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t550;
    *(uint8_t*)0x7fff001fed5e = t551;
    *(uint8_t*)0x7fff001fed5d = t552;
    *(uint8_t*)0x7fff001fed5c = t553;
    *(uint8_t*)0x7fff001fed5b = t554;
    *(uint8_t*)0x7fff001fed5a = t555;
    *(uint8_t*)0x7fff001fed59 = t556;
    *(uint64_t*)0x7fff001fed58 = v3460;

    // 0x14256ba63: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v3473;

    // 0x14256ba6f: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3486;

    // 0x14256ba7e: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3499;

    // 0x14256ba8d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t564;
    *(uint8_t*)0x7fff001fedbe = t565;
    *(uint8_t*)0x7fff001fedbd = t566;
    *(uint8_t*)0x7fff001fedbc = t567;
    *(uint8_t*)0x7fff001fedbb = t568;
    *(uint8_t*)0x7fff001fedba = t569;
    *(uint8_t*)0x7fff001fedb9 = t570;
    *(uint64_t*)0x7fff001fedb8 = v3512;

    // 0x14256ba99: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x62;
    *(uint8_t*)0x7fff001fec16 = 0xfd;
    *(uint8_t*)0x7fff001fec15 = 0xed;
    *(uint8_t*)0x7fff001fec14 = 0xb;
    *(uint8_t*)0x7fff001fec13 = 0x8a;
    *(uint8_t*)0x7fff001fec12 = 0x8a;
    *(uint8_t*)0x7fff001fec11 = 0x22;
    *(uint64_t*)0x7fff001fec10 = v3525;

    // 0x14256bad9: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x40;
    *(uint8_t*)0x7fff001fec6e = 0xde;
    *(uint8_t*)0x7fff001fec6d = 0x3a;
    *(uint8_t*)0x7fff001fec6c = 0xfe;
    *(uint8_t*)0x7fff001fec6b = 0xc5;
    *(uint8_t*)0x7fff001fec6a = 0xd4;
    *(uint8_t*)0x7fff001fec69 = 0xc6;
    *(uint64_t*)0x7fff001fec68 = v3544;

    // 0x14256bae0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x52;
    *(uint8_t*)0x7fff001fec56 = 0x19;
    *(uint8_t*)0x7fff001fec55 = 0x7a;
    *(uint8_t*)0x7fff001fec54 = 0x83;
    *(uint8_t*)0x7fff001fec53 = 0xd2;
    *(uint8_t*)0x7fff001fec52 = 0x26;
    *(uint8_t*)0x7fff001fec51 = 0x1b;
    *(uint64_t*)0x7fff001fec50 = v3565;

    // 0x14256baeb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3555;

    // 0x14256baef: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t571;
    *(uint8_t*)0x7fff001fee0e = t572;
    *(uint8_t*)0x7fff001fee0d = t573;
    *(uint8_t*)0x7fff001fee0c = t574;
    *(uint8_t*)0x7fff001fee0b = t575;
    *(uint8_t*)0x7fff001fee0a = t576;
    *(uint8_t*)0x7fff001fee09 = t577;
    *(uint64_t*)0x7fff001fee08 = v3208;

    // 0x14256bb18: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0xad;
    *(uint8_t*)0x7fff001fec4e = 0xe7;
    *(uint8_t*)0x7fff001fec4d = 0x5;
    *(uint8_t*)0x7fff001fec4c = 0x7b;
    *(uint8_t*)0x7fff001fec4b = 0x2d;
    *(uint8_t*)0x7fff001fec4a = 0xf9;
    *(uint8_t*)0x7fff001fec49 = 0xd4;
    *(uint64_t*)0x7fff001fec48 = v3659;

    // 0x14256bb22: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14256bb5a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3553;

    // 0x14256bb80: mov dword ptr [rdi + rsi], ecx
    *(uint32_t*)0x7fff001fed20 = 0xb17f326e;

    // 0x14256bbd7: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x9c;
    *(uint8_t*)0x7fff001fec46 = 0xf4;
    *(uint8_t*)0x7fff001fec45 = 0xc4;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x9a;
    *(uint8_t*)0x7fff001fec42 = 0xa7;
    *(uint8_t*)0x7fff001fec41 = 0x4f;
    *(uint64_t*)0x7fff001fec40 = v3879;

    // 0x14256bbde: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3227;

    // 0x14256bc53: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4023;

    // 0x14256bc6c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6aa448dc5401e03f;

    // 0x14256bc72: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14256bcaa: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x6b;
    *(uint8_t*)0x7fff001fec7e = 0xc1;
    *(uint8_t*)0x7fff001fec7d = 0xce;
    *(uint8_t*)0x7fff001fec7c = 0xfc;
    *(uint8_t*)0x7fff001fec7b = 0x5d;
    *(uint8_t*)0x7fff001fec7a = 0x85;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v4004;

    // 0x14256bcbd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57c2e62b68d604c4;

    // 0x14256bcc3: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4173;

    // 0x14256bd0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd63fa1bee35be7ba;

    // 0x14256bd11: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14256bd25: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x4a;
    *(uint8_t*)0x7fff001fed7e = 0x55;
    *(uint8_t*)0x7fff001fed7d = 0xaa;
    *(uint8_t*)0x7fff001fed7c = 0x36;
    *(uint8_t*)0x7fff001fed7b = 0x27;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0xd8;
    *(uint64_t*)0x7fff001fed78 = v3867;

    // 0x14256bd49: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x32;
    *(uint64_t*)0x7fff001fec80 = v3919;

    // 0x14256bdd6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4476;

    // 0x14256be0b: mov r11d, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x14256be0e: sub r11d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x14256be11: add r11d, 0xffffa119
    *(bytes<0>*)<sym> = t580;

    // 0x14256be18: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x14256be54: cmp rdx, rax
    *(bytes<0>*)<sym> = t581;

    // 0x14256be57: adc ebx, 0
    *(bytes<0>*)<sym> = t582;

    // 0x14256be5a: cmp r13, 1
    *(bytes<0>*)<sym> = 0xefd3ac92d0;

    // 0x14256be5e: adc ebx, -1
    *(bytes<0>*)<sym> = t583;

    // 0x14256be61: sub ebx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14256be6d: cmp r12, rdx
    *(bytes<0>*)<sym> = t585;

    // 0x14256be72: adc eax, 0
    *(bytes<0>*)<sym> = t586;

    // 0x14256be75: shr eax, 0x17
    *(bytes<0>*)<sym> = t587;

    // 0x14256be78: and eax, 1
    *(bytes<0>*)<sym> = t588;

    // 0x14256be7f: cmp r15, r14
    *(bytes<0>*)<sym> = t589;

    // 0x14256be82: adc edi, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x14256be84: shr edi, 0x17
    *(bytes<0>*)<sym> = t591;

    // 0x14256be87: and edi, 1
    *(bytes<0>*)<sym> = t592;

    // 0x14256bf8c: movzx edi, dil
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x14256bf90: imul r11d, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14256bf94: lea eax, [r9 + r11]
    *(bytes<0>*)<sym> = t596;

    // 0x14256bf98: add eax, 0x5ee7
    *(bytes<0>*)<sym> = t597;

    // 0x14256bfa4: mov word ptr [r10 + rcx], ax
    *(uint8_t*)0x7fff001fed21 = t598;
    *(uint16_t*)0x7fff001fed20 = t599;

    // 0x14256bfe1: lea eax, [r8 + 4]
    *(bytes<0>*)<sym> = t600;

    // 0x14256bfe5: imul eax, edi
    *(bytes<0>*)<sym> = t601;

    // 0x14256bfe8: shr r8d, 0xd
    *(bytes<0>*)<sym> = t602;

    // 0x14256bfec: add r8d, 0x1ff9
    *(bytes<0>*)<sym> = t603;

    // 0x14256bff3: imul r8d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x14256bff7: lea ebx, [rax + 0x1ffe]
    *(bytes<0>*)<sym> = t605;

    // 0x14256bffd: add eax, 0x1ffc
    *(bytes<0>*)<sym> = t606;

    // 0x14256c007: and eax, edx
    *(bytes<0>*)<sym> = t607;

    // 0x14256c009: and ebx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x14256c00b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t609;
    *(uint8_t*)0x7fff001fedfe = t610;
    *(uint8_t*)0x7fff001fedfd = t611;
    *(uint8_t*)0x7fff001fedfc = t612;
    *(uint8_t*)0x7fff001fedfb = t613;
    *(uint8_t*)0x7fff001fedfa = t614;
    *(uint8_t*)0x7fff001fedf9 = t615;
    *(uint64_t*)0x7fff001fedf8 = v5214;

    // 0x14256c029: cmp ax, bx
    *(bytes<0>*)<sym> = t616;

    // 0x14256c030: add r13d, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x14256c094: shl r13d, 0xd
    *(bytes<0>*)<sym> = t618;

    // 0x14256c0b1: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5409;

    // 0x14256c0c6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5440;

    // 0x14256c0d9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1cdf4621d8e2816d;

    // 0x14256c0df: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5474;

    // 0x14256c0f2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1cdf4621d8e2816e;

    // 0x14256c0f8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5504;

    // 0x14256c194: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v5676;

    // 0x14256c207: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5808;

    // 0x14256c24e: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14256c256: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5900;

    // 0x14256c25d: lea eax, [r13 + rax - 0x2000]
    *(bytes<0>*)<sym> = t619;

    // 0x14256c269: mov word ptr [r15 + r10], ax
    *(uint8_t*)0x7fff001fed21 = t620;
    *(uint16_t*)0x7fff001fed20 = t621;

    // 0x14256c2a3: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x46;
    *(uint8_t*)0x7fff001fec9e = 0x50;
    *(uint8_t*)0x7fff001fec9d = 0x54;
    *(uint8_t*)0x7fff001fec9c = 0x5b;
    *(uint8_t*)0x7fff001fec9b = 0x62;
    *(uint8_t*)0x7fff001fec9a = 0x92;
    *(uint8_t*)0x7fff001fec99 = 0x1b;
    *(uint64_t*)0x7fff001fec98 = v6001;

    // 0x14256c308: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x46;
    *(uint8_t*)0x7fff001fecf6 = 0x50;
    *(uint8_t*)0x7fff001fecf5 = 0x54;
    *(uint8_t*)0x7fff001fecf4 = 0x5b;
    *(uint8_t*)0x7fff001fecf3 = 0x62;
    *(uint8_t*)0x7fff001fecf2 = 0x92;
    *(uint8_t*)0x7fff001fecf1 = 0x1b;
    *(uint64_t*)0x7fff001fecf0 = v6145;

    // 0x14256c3b7: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6365;

    // 0x14256c3d2: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6394;

    // 0x14256c3ed: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6423;

    // 0x14256c407: mov qword ptr [r14 + r8], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6457;

    // 0x14256c431: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x11;
    *(uint8_t*)0x7fff001fecce = 0x3c;
    *(uint8_t*)0x7fff001feccd = 0x2b;
    *(uint8_t*)0x7fff001feccc = 0xef;
    *(uint8_t*)0x7fff001feccb = 0x92;
    *(uint8_t*)0x7fff001fecca = 0x7b;
    *(uint8_t*)0x7fff001fecc9 = 0xf;
    *(uint64_t*)0x7fff001fecc8 = v6489;

    // 0x14256c440: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6512;

    // 0x14256c448: and edi, r12d
    *(bytes<0>*)<sym> = t622;

    // 0x14256c459: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6553;

    // 0x14256c463: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6566;

    // 0x14256c477: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v6591;

    // 0x14256c47e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t630;
    *(uint8_t*)0x7fff001fedf6 = t631;
    *(uint8_t*)0x7fff001fedf5 = t632;
    *(uint8_t*)0x7fff001fedf4 = t633;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v6528;

    // 0x14256c48f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x68;
    *(uint8_t*)0x7fff001fecfe = 0xf3;
    *(uint8_t*)0x7fff001fecfd = 0xa0;
    *(uint8_t*)0x7fff001fecfc = 0x35;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0x4a;
    *(uint8_t*)0x7fff001fecf9 = 0xf3;
    *(uint64_t*)0x7fff001fecf8 = v6626;

    // 0x14256c49d: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t634;
    *(uint8_t*)0x7fff001fed16 = t635;
    *(uint8_t*)0x7fff001fed15 = t636;
    *(uint8_t*)0x7fff001fed14 = t637;
    *(uint8_t*)0x7fff001fed13 = t638;
    *(uint8_t*)0x7fff001fed12 = t639;
    *(uint8_t*)0x7fff001fed11 = t640;
    *(uint64_t*)0x7fff001fed10 = v6644;

    // 0x14256c4ab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t641;
    *(uint8_t*)0x7fff001fedbe = t642;
    *(uint8_t*)0x7fff001fedbd = t643;
    *(uint8_t*)0x7fff001fedbc = t644;
    *(uint8_t*)0x7fff001fedbb = t645;
    *(uint8_t*)0x7fff001fedba = t646;
    *(uint8_t*)0x7fff001fedb9 = t647;
    *(uint64_t*)0x7fff001fedb8 = v6664;

    // 0x14256c4c1: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t648;
    *(uint8_t*)0x7fff001fec8e = t649;
    *(uint8_t*)0x7fff001fec8d = t650;
    *(uint8_t*)0x7fff001fec8c = t651;
    *(uint8_t*)0x7fff001fec8b = t652;
    *(uint8_t*)0x7fff001fec8a = t653;
    *(uint8_t*)0x7fff001fec89 = t654;
    *(uint64_t*)0x7fff001fec88 = v6687;

    // 0x14256c4ce: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t655;
    *(uint8_t*)0x7fff001fec96 = t656;
    *(uint8_t*)0x7fff001fec95 = t657;
    *(uint8_t*)0x7fff001fec94 = t658;
    *(uint8_t*)0x7fff001fec93 = t659;
    *(uint8_t*)0x7fff001fec92 = t660;
    *(uint8_t*)0x7fff001fec91 = t661;
    *(uint64_t*)0x7fff001fec90 = v6704;

    // 0x14256c4e7: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6737;

    // 0x14256c4f9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t662;
    *(uint8_t*)0x7fff001fedd6 = t663;
    *(uint8_t*)0x7fff001fedd5 = t664;
    *(uint8_t*)0x7fff001fedd4 = t665;
    *(uint8_t*)0x7fff001fedd3 = t666;
    *(uint8_t*)0x7fff001fedd2 = t667;
    *(uint8_t*)0x7fff001fedd1 = t668;
    *(uint64_t*)0x7fff001fedd0 = v6762;

    // 0x14256c625: cmp r15, rcx
    *(bytes<0>*)<sym> = t669;

    // 0x14256c62b: and eax, edi
    *(bytes<0>*)<sym> = t670;

    // 0x14256c664: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t671;
    *(uint8_t*)0x7fff001fecd6 = t672;
    *(uint8_t*)0x7fff001fecd5 = t673;
    *(uint8_t*)0x7fff001fecd4 = t674;
    *(uint8_t*)0x7fff001fecd3 = t675;
    *(uint8_t*)0x7fff001fecd2 = t676;
    *(uint8_t*)0x7fff001fecd1 = t677;
    *(uint64_t*)0x7fff001fecd0 = v7194;

    // 0x14256c671: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7214;

    // 0x14256c73a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t678;
    *(uint8_t*)0x7fff001fed0e = t679;
    *(uint8_t*)0x7fff001fed0d = t680;
    *(uint8_t*)0x7fff001fed0c = t681;
    *(uint8_t*)0x7fff001fed0b = t682;
    *(uint8_t*)0x7fff001fed0a = t683;
    *(uint8_t*)0x7fff001fed09 = t684;
    *(uint64_t*)0x7fff001fed08 = v7445;

    // 0x14256c75b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t685;
    *(uint8_t*)0x7fff001fed06 = t686;
    *(uint8_t*)0x7fff001fed05 = t687;
    *(uint8_t*)0x7fff001fed04 = t688;
    *(uint8_t*)0x7fff001fed03 = t689;
    *(uint8_t*)0x7fff001fed02 = t690;
    *(uint8_t*)0x7fff001fed01 = t691;
    *(uint64_t*)0x7fff001fed00 = v7485;

    // 0x14256c79e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t692;
    *(uint8_t*)0x7fff001fed1e = t693;
    *(uint8_t*)0x7fff001fed1d = t694;
    *(uint8_t*)0x7fff001fed1c = t695;
    *(uint8_t*)0x7fff001fed1b = t696;
    *(uint8_t*)0x7fff001fed1a = t697;
    *(uint8_t*)0x7fff001fed19 = t698;
    *(uint64_t*)0x7fff001fed18 = v7565;

    // 0x14256c7c7: mov r11d, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x14256c7ca: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t700;
    *(uint32_t*)0x7fff001fed9c = t699;

    // 0x14256c804: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t701;
    *(uint8_t*)0x7fff001fecee = t702;
    *(uint8_t*)0x7fff001feced = t703;
    *(uint8_t*)0x7fff001fecec = t704;
    *(uint8_t*)0x7fff001feceb = t705;
    *(uint8_t*)0x7fff001fecea = t706;
    *(uint8_t*)0x7fff001fece9 = t707;
    *(uint64_t*)0x7fff001fece8 = v7685;

    // 0x14256c884: or r14d, r11d
    *(bytes<0>*)<sym> = t708;

    // 0x14256c89c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36cfc20a34be07f0;

    // 0x14256c8a3: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14256c8e3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8b2254de7d3fc319;

    // 0x14256c8ea: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14256c92d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5718612a587e7c70;

    // 0x14256c934: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14256c973: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v8084;

    // 0x14256c9b4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8160;

    // 0x14256c9ed: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t709;
    *(uint8_t*)0x7fff001fee26 = t710;
    *(uint8_t*)0x7fff001fee25 = t711;
    *(uint8_t*)0x7fff001fee24 = t712;
    *(uint8_t*)0x7fff001fee23 = t713;
    *(uint8_t*)0x7fff001fee22 = t714;
    *(uint8_t*)0x7fff001fee21 = t715;
    *(uint64_t*)0x7fff001fee20 = v8249;

    // 0x14256ca46: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7597;

    // 0x14256cb75: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7847;

    // 0x14256cc07: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v8872;

    // 0x14256cc0a: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v8475;

    // 0x14256cc0e: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v8499;

    // 0x14256cc12: mov qword ptr [r14 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t737;
    *(uint8_t*)0x7fff001fee8e = t738;
    *(uint8_t*)0x7fff001fee8d = t739;
    *(uint8_t*)0x7fff001fee8c = t740;
    *(uint8_t*)0x7fff001fee8b = t741;
    *(uint8_t*)0x7fff001fee8a = t742;
    *(uint8_t*)0x7fff001fee89 = t743;
    *(uint64_t*)0x7fff001fee88 = v8764;

    // 0x14256cc16: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t744;
    *(uint8_t*)0x7fff001fee96 = t745;
    *(uint8_t*)0x7fff001fee95 = t746;
    *(uint8_t*)0x7fff001fee94 = t747;
    *(uint8_t*)0x7fff001fee93 = t748;
    *(uint8_t*)0x7fff001fee92 = t749;
    *(uint8_t*)0x7fff001fee91 = t750;
    *(uint64_t*)0x7fff001fee90 = v8821;

    // 0x14256cc21: and r8d, edx
    *(bytes<0>*)<sym> = t751;

    // 0x14256cc46: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t752;
    *(uint8_t*)0x7fff001feeee = t753;
    *(uint8_t*)0x7fff001feeed = t754;
    *(uint8_t*)0x7fff001feeec = t755;
    *(uint8_t*)0x7fff001feeeb = t756;
    *(uint8_t*)0x7fff001feeea = t757;
    *(uint8_t*)0x7fff001feee9 = t758;
    *(uint64_t*)0x7fff001feee8 = v8964;

    // 0x14256cc86: or r10d, r14d
    *(bytes<0>*)<sym> = t759;

    // 0x14256cc89: cmp r8, rdx
    *(bytes<0>*)<sym> = t760;

    // 0x14256cc8c: adc edi, r14d
    *(bytes<0>*)<sym> = t761;

    // 0x14256cc92: cmp r8, rax
    *(bytes<0>*)<sym> = v9015;

    // 0x14256cc95: sbb edi, r10d
    *(bytes<0>*)<sym> = t762;

    // 0x14256ccb0: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t763;
    *(uint8_t*)0x7fff001fef2e = t764;
    *(uint8_t*)0x7fff001fef2d = t765;
    *(uint8_t*)0x7fff001fef2c = t766;
    *(uint8_t*)0x7fff001fef2b = t767;
    *(uint8_t*)0x7fff001fef2a = t768;
    *(uint8_t*)0x7fff001fef29 = t769;
    *(uint64_t*)0x7fff001fef28 = v9116;

    // 0x14256cd01: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8469;

    // 0x14256cd0c: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t770;
    *(uint8_t*)0x7fff001fef36 = t771;
    *(uint8_t*)0x7fff001fef35 = t772;
    *(uint8_t*)0x7fff001fef34 = t773;
    *(uint8_t*)0x7fff001fef33 = t774;
    *(uint8_t*)0x7fff001fef32 = t775;
    *(uint8_t*)0x7fff001fef31 = t776;
    *(uint64_t*)0x7fff001fef30 = v9244;

    // 0x14256cd72: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t777;
    *(uint8_t*)0x7fff001fef46 = t778;
    *(uint8_t*)0x7fff001fef45 = t779;
    *(uint8_t*)0x7fff001fef44 = t780;
    *(uint8_t*)0x7fff001fef43 = t781;
    *(uint8_t*)0x7fff001fef42 = t782;
    *(uint8_t*)0x7fff001fef41 = t783;
    *(uint64_t*)0x7fff001fef40 = v9382;

    // 0x14256cdc4: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t784;
    *(uint8_t*)0x7fff001fef9e = t785;
    *(uint8_t*)0x7fff001fef9d = t786;
    *(uint8_t*)0x7fff001fef9c = t787;
    *(uint8_t*)0x7fff001fef9b = t788;
    *(uint8_t*)0x7fff001fef9a = t789;
    *(uint8_t*)0x7fff001fef99 = t790;
    *(uint64_t*)0x7fff001fef98 = v9465;

    // 0x14256ce28: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t513;

    // 0x14256ce34: mov edi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t699;

    // 0x14256ce3d: movzx eax, dil
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x14256ce67: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9648;

    // 0x14256ce6e: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9656;

    // 0x14256cead: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t793;
    *(uint8_t*)0x7fff001fefb6 = t794;
    *(uint8_t*)0x7fff001fefb5 = t795;
    *(uint8_t*)0x7fff001fefb4 = t796;
    *(uint8_t*)0x7fff001fefb3 = t797;
    *(uint8_t*)0x7fff001fefb2 = t798;
    *(uint8_t*)0x7fff001fefb1 = t799;
    *(uint64_t*)0x7fff001fefb0 = v9750;

    // 0x14256cf0f: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t800;
    *(uint8_t*)0x7fff001fefde = t801;
    *(uint8_t*)0x7fff001fefdd = t802;
    *(uint8_t*)0x7fff001fefdc = t803;
    *(uint8_t*)0x7fff001fefdb = t804;
    *(uint8_t*)0x7fff001fefda = t805;
    *(uint8_t*)0x7fff001fefd9 = t806;
    *(uint64_t*)0x7fff001fefd8 = v9843;

    // 0x14256cf23: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xe9;
    *(uint8_t*)0x7fff001fefe6 = 0x41;
    *(uint8_t*)0x7fff001fefe5 = 0xef;
    *(uint8_t*)0x7fff001fefe4 = 0x36;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0xad;
    *(uint8_t*)0x7fff001fefe1 = 0x79;
    *(uint64_t*)0x7fff001fefe0 = v9864;

    // 0x1403e7faa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7faf;

    // 0x1403e7fb7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7fbb;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t807;
    *(uint8_t*)0x4650545b62921b7e = t807;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t808;
    *(uint8_t*)0x4650545b62921b7e = t808;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t809;
    *(uint8_t*)0x4650545b62921b7e = t809;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t810;
    *(uint8_t*)0x4650545b62921b7e = t810;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t811;
    *(uint8_t*)0x4650545b62921b7e = t811;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t812;
    *(uint8_t*)0x4650545b62921b7e = t812;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t813;
    *(uint8_t*)0x4650545b62921b7e = t813;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t814;
    *(uint8_t*)0x4650545b62921b7e = t814;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t815;
    *(uint8_t*)0x4650545b62921b7e = t815;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t816;
    *(uint8_t*)0x4650545b62921b7e = t816;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t817;
    *(uint8_t*)0x4650545b62921b7e = t817;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t818;
    *(uint8_t*)0x4650545b62921b7e = t818;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t819;
    *(uint8_t*)0x4650545b62921b7e = t819;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t820;
    *(uint8_t*)0x4650545b62921b7e = t820;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t821;
    *(uint8_t*)0x4650545b62921b7e = t821;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t822;
    *(uint8_t*)0x4650545b62921b7e = t822;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t823;
    *(uint8_t*)0x4650545b62921b7e = t823;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t824;
    *(uint8_t*)0x4650545b62921b7e = t824;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t825;
    *(uint8_t*)0x4650545b62921b7e = t825;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t826;
    *(uint8_t*)0x4650545b62921b7e = t826;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t827;
    *(uint8_t*)0x4650545b62921b7e = t827;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t828;
    *(uint8_t*)0x4650545b62921b7e = t828;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t829;
    *(uint8_t*)0x4650545b62921b7e = t829;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t830;
    *(uint8_t*)0x4650545b62921b7e = t830;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t831;
    *(uint8_t*)0x4650545b62921b7e = t831;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t832;
    *(uint8_t*)0x4650545b62921b7e = t832;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t833;
    *(uint8_t*)0x4650545b62921b7e = t833;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t834;
    *(uint8_t*)0x4650545b62921b7e = t834;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t835;
    *(uint8_t*)0x4650545b62921b7e = t835;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t836;
    *(uint8_t*)0x4650545b62921b7e = t836;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t837;
    *(uint8_t*)0x4650545b62921b7e = t837;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t838;
    *(uint8_t*)0x4650545b62921b7e = t838;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t839;
    *(uint8_t*)0x4650545b62921b7e = t839;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t840;
    *(uint8_t*)0x4650545b62921b7e = t840;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t841;
    *(uint8_t*)0x4650545b62921b7e = t841;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t842;
    *(uint8_t*)0x4650545b62921b7e = t842;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t843;
    *(uint8_t*)0x4650545b62921b7e = t843;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t844;
    *(uint8_t*)0x4650545b62921b7e = t844;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t845;
    *(uint8_t*)0x4650545b62921b7e = t845;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t846;
    *(uint8_t*)0x4650545b62921b7e = t846;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t847;
    *(uint8_t*)0x4650545b62921b7e = t847;
```
