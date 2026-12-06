# Devirtualized pseudocode — chain driver_1404938ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404938ba` |
| seed | `0xa99699a827a1a56e` |
| insns_emulated | `4000` |
| expected_insns | `1363` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fcd8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1288 |
| raw mem_writes | 6537 |
| stmts after lifting | 2754 |
| constant-only writes before fold | 1062 |
| constant-only writes after fold  | 1062 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 532 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.80 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fcda
```

## CSE common sub-expressions

```
    t1 = (v2807 & v2805)
    t2 = (0x4 + v2792)
    t3 = (v2816 & v2805)
    t4 = (v2792 >> 0x21)
    t5 = zext<?>(v2840)
    t6 = (v2841 << 0x21)
    t7 = (v2818 - v2869)
    t8 = (v2871 + v2862)
    t9 = (v3294 - v3267)
   t10 = (v3267 + v2869)
   t11 = (v3523 * v3398)
   t12 = sext<?>(v3561)
   t13 = zext<?>(v3561)
   t14 = zext<?>(v3585)
   t15 = (v3595 + v3450)
   t16 = (v3515 * v3562)
   t17 = (v3614 - v3602)
   t18 = (v3616 - v3610)
   t19 = (v3624 + v3632)
   t20 = zext<?>(v3655)
   t21 = concat(extract<63:16>(v3656), (extract<15:0>(v3655) + zext<?>(v3690)))
   t22 = zext<?>(v3704)
   t23 = zext<?>(v3713)
   t24 = zext<?>(v3721)
   t25 = zext<?>(v3738)
   t26 = zext<?>(v3753)
   t27 = zext<?>(v3761)
   t28 = zext<?>(v3769)
   t29 = (v3779 - v3602)
   t30 = (v3781 - v3610)
   t31 = (v3789 + v3632)
   t32 = (v3805 + v3602)
   t33 = (v3807 + v3610)
   t34 = concat(extract<63:8>(v3823), (extract<7:0>(v3769) ^ 0x1))
   t35 = concat(0x0, (extract<7:0>(v3769) ^ 0x1))
   t36 = zext<?>(v3879)
   t37 = zext<?>(v3893)
   t38 = (v3901 - v3903)
   t39 = (v3905 * v3894)
   t40 = (v3894 * v3634)
   t41 = (v3921 - v3917)
   t42 = (v3917 + v3815)
   t43 = (v3956 * v3825)
   t44 = (v3964 + v3634)
   t45 = (v3797 - v3976)
   t46 = (v3976 + v3815)
   t47 = (v4009 * v3359)
   t48 = (v4015 & v4011)
   t49 = (v4026 + 0xc)
   t50 = (v4011 >> 0x21)
   t51 = zext<?>(v4050)
   t52 = (v4059 - v3903)
   t53 = (v4061 - v3913)
   t54 = (v3913 + v3903)
   t55 = (v4024 & v4104)
   t56 = (v4028 & v4104)
   t57 = concat(0x0, (((~(v4129) & ~(v4133)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4147)
   t59 = (v4148 << 0x21)
   t60 = (v4158 | v4113)
   t61 = (v2869 - v4165)
   t62 = concat(0x0, (0x1 | (extract<7:0>(v3769) ^ 0x1)))
   t63 = zext<?>(v4700)
   t64 = zext<?>(v4705)
   t65 = (v4713 * v4172)
   t66 = zext<?>(v4726)
   t67 = zext<?>(v4747)
   t68 = zext<?>(v4755)
   t69 = (v4794 * v4172)
   t70 = (v3321 - v4165)
   t71 = (v4805 - v4801)
   t72 = (v4821 + v4813)
   t73 = (v4908 - v4165)
   t74 = (v4921 - v4720)
   t75 = (v4720 + v4165)
   t76 = (v5204 * v3476)
   t77 = (v5221 * v3359)
   t78 = (v5227 & v5229)
   t79 = (v5206 + v5223)
   t80 = (v5238 & v5229)
   t81 = (v5206 >> 0x21)
   t82 = (v5223 >> 0x21)
   t83 = zext<?>(v5269)
   t84 = (v5270 << 0x21)
   t85 = (v5278 | v5240)
   t86 = (v5294 ^ v5292)
   t87 = (v5296 * v5292)
   t88 = (v5307 >> 0x3c)
   t89 = (v5316 >> 0x20)
   t90 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t91 = (v5345 + v4801)
   t92 = (v5325 ^ v5303)
   t93 = (v5349 * v5292)
   t94 = (v5364 ^ v5362)
   t95 = (v5366 * v5362)
   t96 = (v5377 >> 0x3c)
   t97 = (v5386 >> 0x20)
   t98 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t99 = (v5404 ^ v5402)
  t100 = (v5406 * v5402)
  t101 = (v5417 >> 0x3c)
  t102 = (v5426 >> 0x20)
  t103 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t104 = (v5395 ^ v5373)
  t105 = (v5442 * v5362)
  t106 = (v5435 ^ v5413)
  t107 = (v5453 * v5402)
  t108 = (v5360 ^ v5449)
  t109 = (v5471 + v5464)
  t110 = (v5460 ^ v5449)
  t111 = (v5499 ^ v5492)
  t112 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
  t113 = (v5530 ^ v5528)
  t114 = (v5532 * v5528)
  t115 = (v5543 >> 0x3c)
  t116 = (v5552 >> 0x20)
  t117 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t118 = (v5561 ^ v5539)
  t119 = (v5579 * v5528)
  t120 = (v5586 ^ v5449)
  t121 = (v5597 ^ v5590)
  t122 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5621)
  t124 = (v5285 ^ v5638)
  t125 = (v5640 * v5638)
  t126 = (v5651 >> 0x3c)
  t127 = (v5660 >> 0x20)
  t128 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t129 = (v5669 ^ v5647)
  t130 = (v5676 * v5638)
  t131 = (v5683 ^ v5449)
  t132 = concat(0x0, ((v5716 == 0) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v5716 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5729)
  t135 = zext<?>(v5799)
  t136 = (v5473 * v5800)
  t137 = (v5824 - v5807)
  t138 = (v5839 + v5847)
  t139 = zext<?>(v5869)
  t140 = (v5896 + v5826)
  t141 = (v5865 + v5807)
  t142 = (v5900 - v5941)
  t143 = (v5951 + v5943)
  t144 = (v5953 * v5877)
  t145 = (v5965 + v5807)
  t146 = (v5865 + v5961)
  t147 = (v5967 + v5969)
  t148 = (v5849 - v5969)
  t149 = (v6002 ^ v5998)
  t150 = (v6004 * v5998)
  t151 = (v6015 >> 0x3c)
  t152 = (v6024 >> 0x20)
  t153 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
  t154 = (v6033 ^ v6011)
  t155 = (v6049 ^ v6047)
  t156 = (v6051 * v6047)
  t157 = (v6062 >> 0x3c)
  t158 = (v6071 >> 0x20)
  t159 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
  t160 = (v6040 * v5998)
  t161 = (v6080 ^ v6058)
  t162 = (v6091 * v6047)
  t163 = (v6087 ^ v6098)
  t164 = (v6111 ^ v6109)
  t165 = (v6113 * v6109)
  t166 = (v6124 >> 0x3c)
  t167 = (v6133 >> 0x20)
  t168 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
  t169 = (v6149 ^ v6102)
  t170 = (v6142 ^ v6120)
  t171 = (v6158 * v6109)
  t172 = (v6165 ^ v6098)
  t173 = (v6176 ^ v6169)
  t174 = (v6185 * v6187)
  t175 = (v6178 | v6151)
  t176 = concat(0x0, ((v6207 == 1) ? 0x1 : 0x0))
  t177 = (v6224 ^ v6222)
  t178 = (v6226 * v6222)
  t179 = (v6237 >> 0x3c)
  t180 = (v6246 >> 0x20)
  t181 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t182 = (v6255 ^ v6233)
  t183 = (v6262 * v6222)
  t184 = (v6269 ^ v6098)
  t185 = (v6280 ^ v6273)
  t186 = concat(0x0, ((v6287 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6304)
  t188 = (v6327 ^ v6325)
  t189 = (v6329 * v6325)
  t190 = (v6340 >> 0x3c)
  t191 = (v6349 >> 0x20)
  t192 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
  t193 = (v6358 ^ v6336)
  t194 = (v6365 * v6325)
  t195 = (v6372 ^ v6098)
  t196 = (v5961 + v6193)
  t197 = (v5941 + v6405)
  t198 = (v6415 - v6407)
  t199 = (v6425 + v6417)
  t200 = (v5943 - v6405)
  t201 = (v6427 * v6312)
  t202 = (v6435 - v6443)
  t203 = (v6447 + v6455)
  t204 = (v6443 + v6193)
  t205 = (v5982 + v6465)
  t206 = (v5990 - v6465)
  t207 = zext<?>(v6485)
  t208 = (v6493 * v6486)
  t209 = (v6475 - v6495)
  t210 = (v6457 - v6495)
  t211 = -(v6407)
  t212 = (v6564 - v6443)
  t213 = (v6572 - v6495)
  t214 = (v6604 + v6596)
  t215 = (v6618 ^ v6614)
  t216 = (v6620 * v6614)
  t217 = (v6631 >> 0x3c)
  t218 = (v6640 >> 0x20)
  t219 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
  t220 = (v6658 ^ v6656)
  t221 = (v6660 * v6656)
  t222 = (v6671 >> 0x3c)
  t223 = (v6680 >> 0x20)
  t224 = (v6682 >> (zext<64>(extract<7:0>(v6673)) & 0x3f))
  t225 = (v6649 ^ v6627)
  t226 = (v6696 * v6614)
  t227 = (v6689 ^ v6667)
  t228 = (v6707 * v6656)
  t229 = (v6703 ^ v6714)
  t230 = (v6725 ^ v6718)
  t231 = (v6736 ^ v6734)
  t232 = (v6740 * v6734)
  t233 = (v6751 >> 0x3c)
  t234 = (v6760 >> 0x20)
  t235 = (v6762 >> (zext<64>(extract<7:0>(v6753)) & 0x3f))
  t236 = (v6769 ^ v6747)
  t237 = (v6776 * v6734)
  t238 = (v6783 ^ v6714)
  t239 = (v6794 ^ v6787)
  t240 = (v6805 ^ v6803)
  t241 = (v6807 * v6803)
  t242 = (v6818 >> 0x3c)
  t243 = (v6827 >> 0x20)
  t244 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t245 = (v6796 | v6727)
  t246 = (v6836 ^ v6814)
  t247 = (v6850 * v6803)
  t248 = (v6857 ^ v6714)
  t249 = (v6868 ^ v6861)
  t250 = (v6467 + v6495)
  t251 = (v6893 + v6923)
  t252 = (v6870 | v6843)
  t253 = concat(0x0, ((v6947 == 1) ? 0x1 : 0x0))
  t254 = (v6953 ^ v6951)
  t255 = (v6955 * v6951)
  t256 = (v6966 >> 0x3c)
  t257 = (v6975 >> 0x20)
  t258 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
  t259 = zext<?>(v6991)
  t260 = (v6984 ^ v6962)
  t261 = (v6999 * v6951)
  t262 = (v7006 ^ v6714)
  t263 = (v7028 - v5807)
  t264 = (v7030 - v5865)
  t265 = (v7038 - v5961)
  t266 = (v7046 - v6193)
  t267 = (v7054 - v6443)
  t268 = (v7062 - v6495)
  t269 = (v7086 - v6923)
  t270 = (v7102 + v7094)
  t271 = (v7104 * v6992)
  t272 = (v7112 + v6927)
  t273 = (v7137 * v7139)
  t274 = (v7152 | v5508)
  t275 = concat(0x0, ((v7159 == 0) ? 0x1 : 0x0))
  t276 = zext<?>(v7174)
  t277 = zext<?>(v7184)
  t278 = zext<?>(v7196)
  t279 = zext<?>(v7204)
  t280 = zext<?>(v7212)
  t281 = zext<?>(v7222)
  t282 = (v7223 * v7139)
  t283 = (v7247 * v7245)
  t284 = (v7249 + v7141)
  t285 = (v7241 * v7135)
  t286 = (v7265 * v7139)
  t287 = (v7267 + v7261)
  t288 = (v7271 * v7279)
  t289 = (v7253 + v7281)
  t290 = (v7261 - v7281)
  t291 = (v7301 * v7245)
  t292 = (v7307 * v7139)
  t293 = (v7314 + v3424)
  t294 = (v7326 * v7139)
  t295 = (v7303 + v7293)
  t296 = (v7318 + v7293)
  t297 = (v7328 + v7293)
  t298 = (v7293 * v7358)
  t299 = (v7332 - v7360)
  t300 = (v7285 + v7376)
  t301 = (v7356 - v7376)
  t302 = (v7340 - v7360)
  t303 = (v7348 - v7360)
  t304 = (v7434 + v7460)
  t305 = (v7450 - v7460)
  t306 = (v7472 * v6992)
  t307 = (v7480 + v7464)
  t308 = zext<?>(v7519)
  t309 = zext<?>(v7540)
  t310 = zext<?>(v7548)
  t311 = (v7556 * v7558)
  t312 = (v7560 + v7564)
  t313 = zext<?>(v7583)
  t314 = zext<?>(v7598)
  t315 = (v7566 * v7606)
  t316 = (v7564 - v7624)
  t317 = (v7636 * v7558)
  t318 = (v7624 + v7558)
  t319 = (v7638 + v7628)
  t320 = (v7650 - v7658)
  t321 = (v7642 + v7658)
  t322 = (v7678 + v7670)
  t323 = (v7662 * v6992)
  t324 = (v7680 + v7688)
  t325 = (v7711 * v7713)
  t326 = (v7715 * v6992)
  t327 = (v7719 + v7713)
  t328 = zext<?>(v7753)
  t329 = zext<?>(v7756)
  t330 = (v7765 * v7757)
  t331 = (v7771 * v7757)
  t332 = (v7777 * v7773)
  t333 = (v7773 * v7783)
  t334 = (v7785 + v7767)
  t335 = (v7797 * v7757)
  t336 = (v7757 * v7783)
  t337 = (v7807 * v7809)
  t338 = (v7815 * v7809)
  t339 = (v7809 + v7799)
  t340 = (v7811 + v7799)
  t341 = (v7837 + v7799)
  t342 = (v7817 + v7799)
  t343 = (v7821 + v7779)
  t344 = (v7847 - v7865)
  t345 = (v7869 + v7779)
  t346 = (v7779 - v7865)
  t347 = (v7829 + v7885)
  t348 = (v7901 * v7529)
  t349 = (v7855 - v7865)
  t350 = (v7907 - v7903)
  t351 = (v7923 + v7885)
  t352 = (v7885 - v7903)
  t353 = (v7803 + v7933)
  t354 = (v7933 * v7220)
  t355 = (v7925 - v7903)
  t356 = (v7955 - v7951)
  t357 = (v7941 - v7951)
  t358 = (v7915 - v7951)
  t359 = (v7877 - v7903)
  t360 = (v7903 + v7951)
  t361 = (v7987 - v7951)
  t362 = (v7865 + v7789)
  t363 = (v7893 - v7995)
  t364 = (v8011 + v7995)
  t365 = (v8035 * v7527)
  t366 = (v7971 - v8037)
  t367 = (v7979 - v8037)
  t368 = (v8019 - v8037)
  t369 = (v8003 - v8037)
  t370 = (v8027 + v8037)
  t371 = (v8041 * v8081)
  t372 = (v8049 - v8083)
  t373 = (v8057 - v8083)
  t374 = (v8065 - v8083)
  t375 = (v8073 + v8083)
  t376 = (v8171 - v8189)
  t377 = (v8179 + v8189)
  t378 = (v8193 * v6992)
  t379 = (v8201 + v8211)
  t380 = (v8299 * v8209)
  t381 = (v8307 + v8291)
  t382 = (v8469 | v8187)
  t383 = (v8512 * v8514)
  t384 = (v8516 * v8456)
  t385 = (v8520 + v8514)
  t386 = (v8643 * v5870)
  t387 = -(v8645)
  t388 = (v8617 - v8645)
  t389 = (v8673 * v4756)
  t390 = (v8635 - v8645)
  t391 = (v8679 - v8675)
  t392 = (v8707 - v8675)
  t393 = (v8715 * v8723)
  t394 = (v8733 - v8675)
  t395 = (v8741 - v8725)
  t396 = (v8657 - v8675)
  t397 = (v8757 - v8725)
  t398 = (v8687 - v8725)
  t399 = (v8725 + v8675)
  t400 = (v8749 * v6486)
  t401 = (v8765 - v8789)
  t402 = (v8773 - v8789)
  t403 = (v8665 - v8781)
  t404 = (v8825 - v8789)
  t405 = (v8849 * v8471)
  t406 = (v8869 + v8645)
  t407 = (v8877 + v8781)
  t408 = (v8885 + v8789)
  t409 = (v8909 + v8857)
  t410 = zext<?>(v8944)
  t411 = zext<?>(v8947)
  t412 = zext<?>(v8955)
  t413 = zext<?>(v8958)
  t414 = zext<?>(v8966)
  t415 = zext<?>(v8974)
  t416 = zext<?>(v8982)
  t417 = (v8990 * v8992)
  t418 = zext<?>(v9010)
  t419 = (v9011 * v9000)
  t420 = (v9022 - v9018)
  t421 = (v9030 * v9038)
  t422 = (v9040 + v9018)
  t423 = zext<?>(v9062)
  t424 = (v9077 | v6202)
  t425 = concat(0x0, ((v9084 == 0) ? 0x1 : 0x0))
  t426 = zext<?>(v9210)
  t427 = zext<?>(v9218)
  t428 = zext<?>(v9235)
  t429 = zext<?>(v9243)
  t430 = (v9244 * v9251)
  t431 = (v9257 * v9253)
  t432 = (v9259 + v5206)
  t433 = (v9271 * v9251)
  t434 = (v9253 * v9277)
  t435 = (v9279 + v9273)
  t436 = (v9283 * v9038)
  t437 = (v9291 + v9263)
  t438 = (v9320 * v5800)
  t439 = (v9332 - v9328)
  t440 = (v9334 + v9342)
  t441 = (v9328 + v9354)
  t442 = (v9358 + v9318)
  t443 = (v9362 - v9360)
  t444 = (v9364 * v9372)
  t445 = (v9354 + v9374)
  t446 = (v9344 - v9378)
  t447 = (v9394 * v4756)
  t448 = (v9400 - v9358)
  t449 = (v9402 - v9374)
  t450 = (v9410 - v9396)
  t451 = (v9428 + v9426)
  t452 = (v9430 * v9438)
  t453 = (v9360 + v9374)
  t454 = (v9444 + v9396)
  t455 = (v9452 + v9440)
  t456 = (v9314 - v9460)
  t457 = (v9476 - v9358)
  t458 = (v9478 - v9374)
  t459 = (v9486 - v9396)
  t460 = (v9396 + v9440)
  t461 = (v9494 - v9440)
  t462 = (v9512 * v9514)
  t463 = (v9520 - v9502)
  t464 = (v9522 - v9516)
  t465 = (v9468 - v9516)
  t466 = (v9504 - v9516)
  t467 = (v9590 + v9582)
  t468 = (v9328 + v9318)
  t469 = (v9600 + v9378)
  t470 = (v9608 + v9502)
  t471 = (v9616 + v9516)
  t472 = (v9648 + v9640)
  t473 = (v9592 * v9658)
  t474 = (v9650 + v9660)
  t475 = (v9687 - v9685)
  t476 = (v9697 + v9689)
  t477 = (v9707 | v9514)
  t478 = (v9709 * v9699)
  t479 = (v9685 + v9318)
  t480 = (v9728 + v9720)
  t481 = (v9730 + v9716)
  t482 = (v9759 * v9761)
  t483 = (v9761 * v9757)
  t484 = (v9767 + v3385)
  t485 = (v9779 + v9763)
  t486 = (v9781 * v9438)
  t487 = (v9763 - v9789)
  t488 = (v9801 * v9514)
  t489 = (v9793 - v9803)
  t490 = (v9757 + v9807)
  t491 = (v9849 + v9841)
  t492 = (v9841 - v9859)
  t493 = (v9871 + v9863)
  t494 = (v9873 * v9658)
  t495 = (v9789 + v9771)
  t496 = (v9885 + v9803)
  t497 = (v9909 + v9859)
  t498 = (v9917 + v9881)
  t499 = (v9925 + v7116)
  t500 = (v9941 + v9933)
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2056)
  t530 = extract<55:48>(v2056)
  t531 = extract<47:40>(v2056)
  t532 = extract<39:32>(v2056)
  t533 = extract<31:24>(v2056)
  t534 = extract<23:16>(v2056)
  t535 = extract<15:8>(v2056)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2055)
  t551 = extract<55:48>(v2055)
  t552 = extract<47:40>(v2055)
  t553 = extract<39:32>(v2055)
  t554 = extract<31:24>(v2055)
  t555 = extract<23:16>(v2055)
  t556 = extract<15:8>(v2055)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v2403)
  t565 = extract<55:48>(v2403)
  t566 = extract<47:40>(v2403)
  t567 = extract<39:32>(v2403)
  t568 = extract<31:24>(v2403)
  t569 = extract<23:16>(v2403)
  t570 = extract<15:8>(v2403)
  t571 = extract<63:56>(v2059)
  t572 = extract<55:48>(v2059)
  t573 = extract<47:40>(v2059)
  t574 = extract<39:32>(v2059)
  t575 = extract<31:24>(v2059)
  t576 = extract<23:16>(v2059)
  t577 = extract<15:8>(v2059)
  t578 = extract<63:56>(v2049)
  t579 = extract<55:48>(v2049)
  t580 = extract<47:40>(v2049)
  t581 = extract<39:32>(v2049)
  t582 = extract<31:24>(v2049)
  t583 = extract<23:16>(v2049)
  t584 = extract<15:8>(v2049)
  t585 = extract<63:56>(v2792)
  t586 = extract<55:48>(v2792)
  t587 = extract<47:40>(v2792)
  t588 = extract<39:32>(v2792)
  t589 = extract<31:24>(v2792)
  t590 = extract<23:16>(v2792)
  t591 = extract<15:8>(v2792)
  t592 = (v2818 - v2809)
  t593 = (extract<31:0>(v2825) + zext<?>(v2834))
  t594 = extract<63:56>(v3346)
  t595 = extract<55:48>(v3346)
  t596 = extract<47:40>(v3346)
  t597 = extract<39:32>(v3346)
  t598 = extract<31:24>(v3346)
  t599 = extract<23:16>(v3346)
  t600 = extract<15:8>(v3346)
  t601 = extract<63:56>(v3359)
  t602 = extract<55:48>(v3359)
  t603 = extract<47:40>(v3359)
  t604 = extract<39:32>(v3359)
  t605 = extract<31:24>(v3359)
  t606 = extract<23:16>(v3359)
  t607 = extract<15:8>(v3359)
  t608 = extract<63:56>(v3372)
  t609 = extract<55:48>(v3372)
  t610 = extract<47:40>(v3372)
  t611 = extract<39:32>(v3372)
  t612 = extract<31:24>(v3372)
  t613 = extract<23:16>(v3372)
  t614 = extract<15:8>(v3372)
  t615 = extract<63:56>(v3398)
  t616 = extract<55:48>(v3398)
  t617 = extract<47:40>(v3398)
  t618 = extract<39:32>(v3398)
  t619 = extract<31:24>(v3398)
  t620 = extract<23:16>(v3398)
  t621 = extract<15:8>(v3398)
  t622 = extract<63:56>(v3424)
  t623 = extract<55:48>(v3424)
  t624 = extract<47:40>(v3424)
  t625 = extract<39:32>(v3424)
  t626 = extract<31:24>(v3424)
  t627 = extract<23:16>(v3424)
  t628 = extract<15:8>(v3424)
  t629 = extract<63:56>(v3450)
  t630 = extract<55:48>(v3450)
  t631 = extract<47:40>(v3450)
  t632 = extract<39:32>(v3450)
  t633 = extract<31:24>(v3450)
  t634 = extract<23:16>(v3450)
  t635 = extract<15:8>(v3450)
  t636 = extract<63:56>(v3463)
  t637 = extract<55:48>(v3463)
  t638 = extract<47:40>(v3463)
  t639 = extract<39:32>(v3463)
  t640 = extract<31:24>(v3463)
  t641 = extract<23:16>(v3463)
  t642 = extract<15:8>(v3463)
  t643 = extract<63:56>(v3476)
  t644 = extract<55:48>(v3476)
  t645 = extract<47:40>(v3476)
  t646 = extract<39:32>(v3476)
  t647 = extract<31:24>(v3476)
  t648 = extract<23:16>(v3476)
  t649 = extract<15:8>(v3476)
  t650 = extract<63:56>(v3525)
  t651 = extract<55:48>(v3525)
  t652 = extract<47:40>(v3525)
  t653 = extract<39:32>(v3525)
  t654 = extract<31:24>(v3525)
  t655 = extract<23:16>(v3525)
  t656 = extract<15:8>(v3525)
  t657 = extract<31:0>(v3529)
  t658 = (v3561 & 0x1fffff)
  t659 = extract<63:56>(v3562)
  t660 = extract<55:48>(v3562)
  t661 = extract<47:40>(v3562)
  t662 = extract<39:32>(v3562)
  t663 = extract<31:24>(v3529)
  t664 = extract<23:16>(v3529)
  t665 = extract<15:8>(v3529)
  t666 = (v3561 >> 0x15)
  t667 = extract<31:0>(v3696)
  t668 = (v3704 >> 0xa)
  t669 = (v3713 & 0x1)
  t670 = (v3561 >> 0x1f)
  t671 = (v3738 ^ v3721)
  t672 = (v3753 & v3738)
  t673 = (v3761 ^ v3721)
  t674 = extract<63:56>(v3770)
  t675 = extract<55:48>(v3770)
  t676 = extract<47:40>(v3770)
  t677 = extract<39:32>(v3770)
  t678 = extract<31:24>(v3769)
  t679 = extract<23:16>(v3769)
  t680 = extract<15:8>(v3769)
  t681 = (extract<7:0>(v3769) ^ 0x1)
  t682 = zext<?>(v3878)
  t683 = extract<63:56>(v3880)
  t684 = extract<55:48>(v3880)
  t685 = extract<47:40>(v3880)
  t686 = extract<39:32>(v3880)
  t687 = extract<31:24>(v3879)
  t688 = extract<23:16>(v3879)
  t689 = extract<15:8>(v3879)
  t690 = (v3879 & 0x1)
  t691 = extract<31:0>(v4043)
  t692 = (v4017 - v4106)
  t693 = (v4113 - v4106)
  t694 = ((extract<31:0>(v4135) + v4050) + zext<?>(v4141))
  t695 = (0x1 | (extract<7:0>(v3769) ^ 0x1))
  t696 = zext<?>(v4699)
  t697 = (v4700 & v3769)
  t698 = extract<63:56>(v4727)
  t699 = extract<55:48>(v4727)
  t700 = extract<47:40>(v4727)
  t701 = extract<39:32>(v4727)
  t702 = extract<31:24>(v4726)
  t703 = extract<23:16>(v4726)
  t704 = extract<15:8>(v4726)
  t705 = (v4726 & 0x1)
  t706 = (v3769 & 0x1)
  t707 = extract<63:56>(v4756)
  t708 = extract<55:48>(v4756)
  t709 = extract<47:40>(v4756)
  t710 = extract<39:32>(v4756)
  t711 = extract<31:24>(v4755)
  t712 = extract<23:16>(v4755)
  t713 = extract<15:8>(v4755)
  t714 = extract<63:56>(v4165)
  t715 = extract<55:48>(v4165)
  t716 = extract<47:40>(v4165)
  t717 = extract<39:32>(v4165)
  t718 = extract<31:24>(v4165)
  t719 = extract<23:16>(v4165)
  t720 = extract<15:8>(v4165)
  t721 = extract<63:56>(v5206)
  t722 = extract<55:48>(v5206)
  t723 = extract<47:40>(v5206)
  t724 = extract<39:32>(v5206)
  t725 = extract<31:24>(v5206)
  t726 = extract<23:16>(v5206)
  t727 = extract<15:8>(v5206)
  t728 = (v5240 - v5231)
  t729 = ((extract<31:0>(v5254) + extract<31:0>(v5247)) + zext<?>(v5263))
  t730 = extract<63:56>(v5332)
  t731 = extract<55:48>(v5332)
  t732 = extract<47:40>(v5332)
  t733 = extract<39:32>(v5332)
  t734 = extract<31:24>(v5332)
  t735 = extract<23:16>(v5332)
  t736 = extract<15:8>(v5332)
  t737 = extract<63:56>(v5464)
  t738 = extract<55:48>(v5464)
  t739 = extract<47:40>(v5464)
  t740 = extract<39:32>(v5464)
  t741 = extract<31:24>(v5464)
  t742 = extract<23:16>(v5464)
  t743 = extract<15:8>(v5464)
  t744 = extract<63:56>(v5508)
  t745 = extract<55:48>(v5508)
  t746 = extract<47:40>(v5508)
  t747 = extract<39:32>(v5508)
  t748 = extract<31:24>(v5508)
  t749 = extract<23:16>(v5508)
  t750 = extract<15:8>(v5508)
  t751 = extract<63:56>(v5599)
  t752 = extract<55:48>(v5599)
  t753 = extract<47:40>(v5599)
  t754 = extract<39:32>(v5599)
  t755 = extract<31:24>(v5599)
  t756 = extract<23:16>(v5599)
  t757 = extract<15:8>(v5599)
  t758 = (extract<31:0>(v5619) & extract<31:0>(v5526))
  t759 = extract<31:24>(v5621)
  t760 = extract<23:16>(v5621)
  t761 = extract<15:8>(v5621)
  t762 = extract<7:0>(v5621)
  t763 = (v5687 - v5694)
  t764 = ((v5716 == 0) ? 0x1 : 0x0)
  t765 = extract<31:0>(v5718)
  t766 = extract<31:0>(v5727)
  t767 = ((v5716 == 1) ? 0x1 : 0x0)
  t768 = (v5621 & v5729)
  t769 = extract<63:56>(v5800)
  t770 = extract<55:48>(v5800)
  t771 = extract<47:40>(v5800)
  t772 = extract<39:32>(v5800)
  t773 = extract<31:24>(v5799)
  t774 = extract<23:16>(v5799)
  t775 = extract<15:8>(v5799)
  t776 = (v5799 & 0x1)
  t777 = extract<63:56>(v5870)
  t778 = extract<55:48>(v5870)
  t779 = extract<47:40>(v5870)
  t780 = extract<39:32>(v5870)
  t781 = extract<31:24>(v5869)
  t782 = extract<23:16>(v5869)
  t783 = extract<15:8>(v5869)
  t784 = extract<63:56>(v5900)
  t785 = extract<55:48>(v5900)
  t786 = extract<47:40>(v5900)
  t787 = extract<39:32>(v5900)
  t788 = extract<31:24>(v5900)
  t789 = extract<23:16>(v5900)
  t790 = extract<15:8>(v5900)
  t791 = extract<63:56>(v5807)
  t792 = extract<55:48>(v5807)
  t793 = extract<47:40>(v5807)
  t794 = extract<39:32>(v5807)
  t795 = extract<31:24>(v5807)
  t796 = extract<23:16>(v5807)
  t797 = extract<15:8>(v5807)
  t798 = extract<63:56>(v5865)
  t799 = extract<55:48>(v5865)
  t800 = extract<47:40>(v5865)
  t801 = extract<39:32>(v5865)
  t802 = extract<31:24>(v5865)
  t803 = extract<23:16>(v5865)
  t804 = extract<15:8>(v5865)
  t805 = extract<63:56>(v5961)
  t806 = extract<55:48>(v5961)
  t807 = extract<47:40>(v5961)
  t808 = extract<39:32>(v5961)
  t809 = extract<31:24>(v5961)
  t810 = extract<23:16>(v5961)
  t811 = extract<15:8>(v5961)
  t812 = extract<63:56>(v6202)
  t813 = extract<55:48>(v6202)
  t814 = extract<47:40>(v6202)
  t815 = extract<39:32>(v6202)
  t816 = extract<31:24>(v6202)
  t817 = extract<23:16>(v6202)
  t818 = extract<15:8>(v6202)
  t819 = extract<63:56>(v6282)
  t820 = extract<55:48>(v6282)
  t821 = extract<47:40>(v6282)
  t822 = extract<39:32>(v6282)
  t823 = extract<31:24>(v6282)
  t824 = extract<23:16>(v6282)
  t825 = extract<15:8>(v6282)
  t826 = (extract<31:0>(v6302) & extract<31:0>(v6220))
  t827 = extract<63:56>(v6305)
  t828 = extract<55:48>(v6305)
  t829 = extract<47:40>(v6305)
  t830 = extract<39:32>(v6305)
  t831 = extract<31:24>(v6304)
  t832 = extract<23:16>(v6304)
  t833 = extract<15:8>(v6304)
  t834 = extract<63:56>(v6376)
  t835 = extract<55:48>(v6376)
  t836 = extract<47:40>(v6376)
  t837 = extract<39:32>(v6376)
  t838 = extract<31:24>(v6376)
  t839 = extract<23:16>(v6376)
  t840 = extract<15:8>(v6376)
  t841 = extract<63:56>(v6193)
  t842 = extract<55:48>(v6193)
  t843 = extract<47:40>(v6193)
  t844 = extract<39:32>(v6193)
  t845 = extract<31:24>(v6193)
  t846 = extract<23:16>(v6193)
  t847 = extract<15:8>(v6193)
  t848 = (v5799 & v4755)
  t849 = extract<63:56>(v6486)
  t850 = extract<55:48>(v6486)
  t851 = extract<47:40>(v6486)
  t852 = extract<39:32>(v6486)
  t853 = extract<31:24>(v6485)
  t854 = extract<23:16>(v6485)
  t855 = extract<15:8>(v6485)
  t856 = (extract<31:0>(v6949) & 0x1)
  t857 = extract<63:56>(v7010)
  t858 = extract<55:48>(v7010)
  t859 = extract<47:40>(v7010)
  t860 = extract<39:32>(v7010)
  t861 = extract<31:24>(v7010)
  t862 = extract<23:16>(v7010)
  t863 = extract<15:8>(v7010)
  t864 = extract<63:56>(v7116)
  t865 = extract<55:48>(v7116)
  t866 = extract<47:40>(v7116)
  t867 = extract<39:32>(v7116)
  t868 = extract<31:24>(v7116)
  t869 = extract<23:16>(v7116)
  t870 = extract<15:8>(v7116)
  t871 = extract<31:0>(v7161)
  t872 = (v7174 | extract<31:0>(v7161))
  t873 = (0x1 | v7174)
  t874 = (v7196 | extract<31:0>(v7161))
  t875 = (v7204 & v7184)
  t876 = (v7212 | v4755)
  t877 = extract<63:56>(v7223)
  t878 = extract<55:48>(v7223)
  t879 = extract<47:40>(v7223)
  t880 = extract<39:32>(v7223)
  t881 = extract<31:24>(v7222)
  t882 = extract<23:16>(v7222)
  t883 = extract<15:8>(v7222)
  t884 = extract<63:56>(v7484)
  t885 = extract<55:48>(v7484)
  t886 = extract<47:40>(v7484)
  t887 = extract<39:32>(v7484)
  t888 = extract<31:24>(v7484)
  t889 = extract<23:16>(v7484)
  t890 = extract<15:8>(v7484)
  t891 = (v6485 | v6304)
  t892 = (v5869 & v4726)
  t893 = (v7540 | v7519)
  t894 = (0x1 | v4726)
  t895 = extract<31:24>(v7583)
  t896 = extract<23:16>(v7583)
  t897 = extract<15:8>(v7583)
  t898 = extract<7:0>(v7583)
  t899 = (v7548 & v7583)
  t900 = extract<63:56>(v7606)
  t901 = extract<55:48>(v7606)
  t902 = extract<47:40>(v7606)
  t903 = extract<39:32>(v7606)
  t904 = extract<31:24>(v7598)
  t905 = extract<23:16>(v7598)
  t906 = extract<15:8>(v7598)
  t907 = extract<63:56>(v7692)
  t908 = extract<55:48>(v7692)
  t909 = extract<47:40>(v7692)
  t910 = extract<39:32>(v7692)
  t911 = extract<31:24>(v7692)
  t912 = extract<23:16>(v7692)
  t913 = extract<15:8>(v7692)
  t914 = extract<63:56>(v7723)
  t915 = extract<55:48>(v7723)
  t916 = extract<47:40>(v7723)
  t917 = extract<39:32>(v7723)
  t918 = extract<31:24>(v7723)
  t919 = extract<23:16>(v7723)
  t920 = extract<15:8>(v7723)
  t921 = extract<31:0>((v7751 + v7744))
  t922 = (v7753 + 0x5f0ff3bc)
  t923 = extract<63:56>(v8209)
  t924 = extract<55:48>(v8209)
  t925 = extract<47:40>(v8209)
  t926 = extract<39:32>(v8209)
  t927 = extract<31:24>(v6991)
  t928 = extract<23:16>(v6991)
  t929 = extract<15:8>(v6991)
  t930 = extract<63:56>(v8471)
  t931 = extract<55:48>(v8471)
  t932 = extract<47:40>(v8471)
  t933 = extract<39:32>(v8471)
  t934 = extract<31:24>(v8471)
  t935 = extract<23:16>(v8471)
  t936 = extract<15:8>(v8471)
  t937 = zext<?>(v8943)
  t938 = (v8944 | v6304)
  t939 = (v8955 | extract<31:0>(v5718))
  t940 = (v8958 | v4726)
  t941 = (v8947 & v8966)
  t942 = (v8974 & v7583)
  t943 = (v8982 | 0x1)
  t944 = (0x1 | v8966)
  t945 = extract<63:56>(v9088)
  t946 = extract<55:48>(v9088)
  t947 = extract<47:40>(v9088)
  t948 = extract<39:32>(v9088)
  t949 = extract<31:24>(v9088)
  t950 = extract<23:16>(v9088)
  t951 = extract<15:8>(v9088)
  t952 = extract<63:56>(v9101)
  t953 = extract<55:48>(v9101)
  t954 = extract<47:40>(v9101)
  t955 = extract<39:32>(v9101)
  t956 = extract<31:24>(v9101)
  t957 = extract<23:16>(v9101)
  t958 = extract<15:8>(v9101)
  t959 = extract<63:56>(v9114)
  t960 = extract<55:48>(v9114)
  t961 = extract<47:40>(v9114)
  t962 = extract<39:32>(v9114)
  t963 = extract<31:24>(v9114)
  t964 = extract<23:16>(v9114)
  t965 = extract<15:8>(v9114)
  t966 = extract<63:56>(v9127)
  t967 = extract<55:48>(v9127)
  t968 = extract<47:40>(v9127)
  t969 = extract<39:32>(v9127)
  t970 = extract<31:24>(v9127)
  t971 = extract<23:16>(v9127)
  t972 = extract<15:8>(v9127)
  t973 = extract<63:56>(v8215)
  t974 = extract<55:48>(v8215)
  t975 = extract<47:40>(v8215)
  t976 = extract<39:32>(v8215)
  t977 = extract<31:24>(v8215)
  t978 = extract<23:16>(v8215)
  t979 = extract<15:8>(v8215)
  t980 = extract<63:56>(v8311)
  t981 = extract<55:48>(v8311)
  t982 = extract<47:40>(v8311)
  t983 = extract<39:32>(v8311)
  t984 = extract<31:24>(v8311)
  t985 = extract<23:16>(v8311)
  t986 = extract<15:8>(v8311)
  t987 = extract<63:56>(v8524)
  t988 = extract<55:48>(v8524)
  t989 = extract<47:40>(v8524)
  t990 = extract<39:32>(v8524)
  t991 = extract<31:24>(v8524)
  t992 = extract<23:16>(v8524)
  t993 = extract<15:8>(v8524)
  t994 = extract<63:56>(v8917)
  t995 = extract<55:48>(v8917)
  t996 = extract<47:40>(v8917)
  t997 = extract<39:32>(v8917)
  t998 = extract<31:24>(v8917)
  t999 = extract<23:16>(v8917)
  t1000 = extract<15:8>(v8917)
  t1001 = extract<63:56>(v9052)
  t1002 = extract<55:48>(v9052)
  t1003 = extract<47:40>(v9052)
  t1004 = extract<39:32>(v9052)
  t1005 = extract<31:24>(v9052)
  t1006 = extract<23:16>(v9052)
  t1007 = extract<15:8>(v9052)
  t1008 = (extract<31:0>(v9208) & v7222)
  t1009 = (v9210 & v8966)
  t1010 = (v9218 & v9062)
  t1011 = (v9235 | 0x1)
  t1012 = extract<63:56>(v9295)
  t1013 = extract<55:48>(v9295)
  t1014 = extract<47:40>(v9295)
  t1015 = extract<39:32>(v9295)
  t1016 = extract<31:24>(v9295)
  t1017 = extract<23:16>(v9295)
  t1018 = extract<15:8>(v9295)
  t1019 = extract<63:56>(v9664)
  t1020 = extract<55:48>(v9664)
  t1021 = extract<47:40>(v9664)
  t1022 = extract<39:32>(v9664)
  t1023 = extract<31:24>(v9664)
  t1024 = extract<23:16>(v9664)
  t1025 = extract<15:8>(v9664)
  t1026 = extract<63:56>(v9738)
  t1027 = extract<55:48>(v9738)
  t1028 = extract<47:40>(v9738)
  t1029 = extract<39:32>(v9738)
  t1030 = extract<31:24>(v9738)
  t1031 = extract<23:16>(v9738)
  t1032 = extract<15:8>(v9738)
  t1033 = extract<7:0>(v10009)
  t1034 = (0x2 * extract<7:0>(v10009))
  t1035 = (0x3 * extract<7:0>(v10009))
  t1036 = (0x4 * extract<7:0>(v10009))
  t1037 = (0x5 * extract<7:0>(v10009))
  t1038 = (0x6 * extract<7:0>(v10009))
  t1039 = (0x7 * extract<7:0>(v10009))
  t1040 = (0x8 * extract<7:0>(v10009))
  t1041 = (0x9 * extract<7:0>(v10009))
  t1042 = (0xa * extract<7:0>(v10009))
  t1043 = (0xb * extract<7:0>(v10009))
  t1044 = (0xc * extract<7:0>(v10009))
  t1045 = (0xd * extract<7:0>(v10009))
  t1046 = (0xe * extract<7:0>(v10009))
  t1047 = (0xf * extract<7:0>(v10009))
  t1048 = (0x10 * extract<7:0>(v10009))
  t1049 = (0x11 * extract<7:0>(v10009))
  t1050 = (0x12 * extract<7:0>(v10009))
  t1051 = (0x13 * extract<7:0>(v10009))
  t1052 = (0x14 * extract<7:0>(v10009))
  t1053 = (0x15 * extract<7:0>(v10009))
  t1054 = (0x16 * extract<7:0>(v10009))
  t1055 = (0x17 * extract<7:0>(v10009))
  t1056 = (0x18 * extract<7:0>(v10009))
  t1057 = (0x19 * extract<7:0>(v10009))
  t1058 = (0x1a * extract<7:0>(v10009))
  t1059 = (0x1b * extract<7:0>(v10009))
  t1060 = (0x1c * extract<7:0>(v10009))
  t1061 = (0x1d * extract<7:0>(v10009))
  t1062 = (0x1e * extract<7:0>(v10009))
  t1063 = (0x1f * extract<7:0>(v10009))
  t1064 = (0x20 * extract<7:0>(v10009))
  t1065 = (0x21 * extract<7:0>(v10009))
  t1066 = (0x22 * extract<7:0>(v10009))
  t1067 = (0x23 * extract<7:0>(v10009))
  t1068 = (0x24 * extract<7:0>(v10009))
  t1069 = (0x25 * extract<7:0>(v10009))
  t1070 = (0x26 * extract<7:0>(v10009))
  t1071 = (0x27 * extract<7:0>(v10009))
  t1072 = (0x28 * extract<7:0>(v10009))
  t1073 = (0x29 * extract<7:0>(v10009))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e70804: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140826115: mov rbp, rsp
    rbp = v2770;

    // 0x14082611f: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140826135: mov rax, rsi
    rax = v2792;

    // 0x140826138: and rax, rcx
    rax = t1;

    // 0x14082613b: lea rdx, [rsi + 4]
    rdx = t2;

    // 0x14082613f: and rdx, rcx
    rdx = t3;

    // 0x140826142: shr rsi, 0x21
    rsi = t4;

    // 0x140826149: adc esi, 0
    rsi = t5;

    // 0x14082615b: shl rsi, 0x21
    rsi = t6;

    // 0x140826166: sub rdx, r15
    rdx = t7;

    // 0x14082618e: mov r8, rcx
    r8 = v2903;

    // 0x140826191: mov r9, rcx
    r9 = v2903;

    // 0x140826194: xor r8, rax
    r8 = v2905;

    // 0x14082619b: mov rcx, r8
    rcx = v2918;

    // 0x1408261a2: mov rdi, r8
    rdi = v2918;

    // 0x1408261ac: add rdx, rsi
    rdx = t8;

    // 0x1408261c0: mov rsi, r9
    rsi = v2909;

    // 0x1408261c3: xor rsi, rax
    rsi = v2966;

    // 0x1408261ca: mov rcx, rsi
    rcx = v2977;

    // 0x1408261d1: mov r8, rsi
    r8 = v2977;

    // 0x1408261e5: mov r10, r8
    r10 = v3013;

    // 0x1408261ff: mov r8, r9
    r8 = v2909;

    // 0x140826206: xor r8, rax
    r8 = v3035;

    // 0x14082620d: mov rcx, r8
    rcx = v3057;

    // 0x140826214: mov rdi, r8
    rdi = v3057;

    // 0x140826236: mov r8, r9
    r8 = v2909;

    // 0x140826239: xor r8, rax
    r8 = v3115;

    // 0x140826240: mov rcx, r8
    rcx = v3126;

    // 0x140826247: mov r9, r8
    r9 = v3126;

    // 0x140826289: or rcx, rsi
    rcx = v3028;

    // 0x14082629d: imul rdx, r8
    rdx = v2947;

    // 0x1408262a1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1408262c7: sub rax, rdx
    rax = t9;

    // 0x1408262ca: lea rcx, [rdx + r15]
    rcx = t10;

    // 0x1408262e3: imul rax, r10
    rax = v3302;

    // 0x1408262e7: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1408262f2: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1408262fe: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140826307: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140826313: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140826322: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140826331: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140826340: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14082635e: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14082636d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14082637c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140826398: mov rdx, rsi
    rdx = v3271;

    // 0x1408263bc: imul rax, r8
    rax = t11;

    // 0x1408263c0: mov r11, rax
    r11 = v3525;

    // 0x1408263d5: movsxd r14, r11d
    r14 = t12;

    // 0x1408263df: mov r12d, r14d
    r12 = t13;

    // 0x1408263e2: sub r12d, edi
    r12 = t13;

    // 0x1408263e5: and r12d, ecx
    r12 = t14;

    // 0x1408263f5: add r8, r9
    r8 = t15;

    // 0x1408263f8: imul rsi, r14
    rsi = t16;

    // 0x1408263fc: mov rcx, r15
    rcx = v2869;

    // 0x1408263ff: sub rcx, r8
    rcx = t17;

    // 0x140826402: sub rcx, rsi
    rcx = t18;

    // 0x14082640f: add rcx, r9
    rcx = t19;

    // 0x140826412: mov r11d, r14d
    r11 = t13;

    // 0x14082641c: shr r11d, 0x15
    r11 = t20;

    // 0x140826432: adc r11w, 0
    r11 = t21;

    // 0x140826437: sub r11d, r13d
    r11 = t22;

    // 0x14082643a: shr r11d, 0xa
    r11 = t23;

    // 0x14082643e: and r11d, 1
    r11 = t24;

    // 0x140826445: mov eax, r14d
    rax = t13;

    // 0x140826448: shr eax, 0x1f
    rax = t25;

    // 0x14082644b: xor edi, eax
    rdi = t25;

    // 0x14082644d: xor eax, r11d
    rax = t26;

    // 0x140826450: and eax, edi
    rax = t27;

    // 0x140826452: xor eax, r11d
    rax = t28;

    // 0x14082645c: mov rdi, r14
    rdi = v3777;

    // 0x14082645f: sub rdi, r8
    rdi = t29;

    // 0x140826462: sub rdi, rsi
    rdi = t30;

    // 0x140826465: add rdi, r9
    rdi = t31;

    // 0x140826472: add r11, r8
    r11 = t32;

    // 0x140826475: add r11, rsi
    r11 = t33;

    // 0x140826478: mov edx, eax
    rdx = t28;

    // 0x14082647a: mov r12, rax
    r12 = v3770;

    // 0x140826481: xor dl, 1
    rdx = t34;

    // 0x140826494: or al, dl
    rax = t35;

    // 0x140826496: movzx eax, al
    rax = t36;

    // 0x1408264a0: and eax, 1
    rax = t37;

    // 0x1408264a3: mov rsi, r15
    rsi = v2869;

    // 0x1408264a6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3372;

    // 0x1408264aa: sub rsi, rdx
    rsi = t38;

    // 0x1408264ad: imul rsi, rax
    rsi = t39;

    // 0x1408264b1: imul rax, rcx
    rax = t40;

    // 0x1408264b5: mov r8, rdi
    r8 = v3797;

    // 0x1408264b8: sub r8, rax
    r8 = t41;

    // 0x1408264bb: imul r8, r10
    r8 = v3923;

    // 0x1408264bf: add rax, r11
    rax = t42;

    // 0x1408264d0: imul r9, r12
    r9 = t43;

    // 0x1408264d4: add r9, rcx
    r9 = t44;

    // 0x1408264d7: imul r9, qword ptr [rbp - 0x68]
    r9 = v3968;

    // 0x1408264dc: sub rdi, r9
    rdi = t45;

    // 0x1408264df: add r9, r11
    r9 = t46;

    // 0x140826501: imul rcx, qword ptr [rbp - 0x60]
    rcx = t47;

    // 0x140826510: and r12, rcx
    r12 = t48;

    // 0x140826513: lea r13, [rax + rcx]
    r13 = v4011;

    // 0x140826517: lea r11, [rax + rcx]
    r11 = v4011;

    // 0x14082651b: add r11, 0xc
    r11 = t49;

    // 0x140826523: shr rcx, 0x21
    rcx = t50;

    // 0x140826527: add ecx, eax
    rcx = t51;

    // 0x140826529: mov rax, r14
    rax = v3777;

    // 0x14082652c: sub rax, rdx
    rax = t52;

    // 0x14082652f: sub rax, rsi
    rax = t53;

    // 0x140826532: add rsi, rdx
    rsi = t54;

    // 0x140826539: imul rax, r10
    rax = v4069;

    // 0x14082653d: imul rdi, r10
    rdi = v3980;

    // 0x14082654b: and r13, r8
    r13 = t55;

    // 0x14082654e: and r11, r8
    r11 = t56;

    // 0x140826557: seta r10b
    r10 = t57;

    // 0x140826562: adc r10d, ecx
    r10 = t58;

    // 0x140826569: shl r10, 0x21
    r10 = t59;

    // 0x14082656d: or r10, r11
    r10 = t60;

    // 0x140826570: sub r15, r10
    r15 = t61;

    // 0x140826573: mov rdx, r14
    rdx = v4156;

    // 0x14082657a: mov rsi, rax
    rsi = v4137;

    // 0x140826581: mov rdi, rax
    rdi = v4137;

    // 0x14082658a: mov r9, r14
    r9 = v4156;

    // 0x140826590: mov rcx, r14
    rcx = v4156;

    // 0x140826593: sub rcx, rax
    rcx = v4224;

    // 0x1408265b6: or rdx, rcx
    rdx = v4245;

    // 0x1408265c1: mov r9, rax
    r9 = v4137;

    // 0x1408265c8: mov rdi, r14
    rdi = v4156;

    // 0x1408265e5: mov rsi, rdx
    rsi = v4301;

    // 0x1408265e8: xor rsi, rax
    rsi = v4363;

    // 0x1408265ef: mov rcx, rsi
    rcx = v4374;

    // 0x1408265f6: mov r12, rsi
    r12 = v4374;

    // 0x1408265fd: shr r12, cl
    r12 = v4389;

    // 0x140826614: mov r13, rdx
    r13 = v4301;

    // 0x140826617: xor r13, rax
    r13 = v4421;

    // 0x14082661e: mov rcx, r13
    rcx = v4432;

    // 0x140826625: mov rsi, r13
    rsi = v4432;

    // 0x140826650: mov rax, rdx
    rax = v4301;

    // 0x140826653: xor rax, r8
    rax = v4488;

    // 0x14082665a: mov rcx, rax
    rcx = v4499;

    // 0x140826661: mov rsi, rax
    rsi = v4499;

    // 0x140826668: shr rsi, cl
    rsi = v4514;

    // 0x14082668c: xor rdx, rsi
    rdx = v4555;

    // 0x140826693: mov rcx, rdx
    rcx = v4564;

    // 0x14082669a: mov r8, rdx
    r8 = v4564;

    // 0x1408266a4: or rax, r13
    rax = v4481;

    // 0x1408266be: or rcx, rax
    rcx = v4593;

    // 0x1408266e2: or al, byte ptr [rbp - 1]
    rax = t62;

    // 0x1408266e5: movzx edi, al
    rdi = t63;

    // 0x1408266e8: mov r11, qword ptr [rbp - 0x40]
    r11 = v3770;

    // 0x1408266ec: and edi, r11d
    rdi = t64;

    // 0x1408266ef: or rdi, qword ptr [rbp - 0x38]
    rdi = v4706;

    // 0x1408266f3: imul rdi, r15
    rdi = t65;

    // 0x1408266f7: mov r13, qword ptr [rbp - 0x90]
    r13 = v3880;

    // 0x1408266fe: and r13d, 1
    r13 = t66;

    // 0x140826709: mov rax, qword ptr [rbp - 0x68]
    rax = v3249;

    // 0x14082670d: and r13d, eax
    r13 = t67;

    // 0x140826710: and r11d, eax
    r11 = t68;

    // 0x140826720: or r13d, eax
    r13 = t67;

    // 0x140826723: imul r13, r15
    r13 = t69;

    // 0x140826727: sub rbx, r10
    rbx = t70;

    // 0x14082672a: sub rbx, r13
    rbx = t71;

    // 0x140826737: add r12, rbx
    r12 = t72;

    // 0x14082673a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3411;

    // 0x140826741: mov rsi, r8
    rsi = v4831;

    // 0x140826752: mov rax, rsi
    rax = v4835;

    // 0x140826758: mov rcx, rax
    rcx = v4846;

    // 0x14082676f: mov rdx, r8
    rdx = v4831;

    // 0x140826797: sub r15, r10
    r15 = t73;

    // 0x14082679a: sub r15, rdi
    r15 = t74;

    // 0x14082679d: add rdi, r10
    rdi = t75;

    // 0x1408267a0: mov r10, qword ptr [rbp - 0x58]
    r10 = v3290;

    // 0x1408267a4: imul r15, r10
    r15 = v4929;

    // 0x1408267a8: imul r12, r10
    r12 = v4823;

    // 0x1408267ac: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3943;

    // 0x1408267b3: sub r8, r14
    r8 = v4955;

    // 0x1408267c1: add rax, rcx
    rax = v4851;

    // 0x1408267d1: add rcx, rax
    rcx = v4996;

    // 0x1408267e1: add r8, r8
    r8 = v5008;

    // 0x1408267e4: mov r9, rcx
    r9 = v4998;

    // 0x1408267e7: sub rcx, r8
    rcx = v4998;

    // 0x1408267ed: mov rbx, rax
    rbx = v4980;

    // 0x140826838: mov rdx, rbx
    rdx = v5135;

    // 0x140826842: sub rdx, r14
    rdx = v5153;

    // 0x140826845: sub rdx, r11
    rdx = v5166;

    // 0x140826848: imul rdx, r10
    rdx = v5174;

    // 0x14082684c: add rdx, r11
    rdx = v5182;

    // 0x14082684f: add rdx, r14
    rdx = v5186;

    // 0x140826860: imul r8, qword ptr [rbp - 0xf0]
    r8 = t76;

    // 0x140826879: imul rax, qword ptr [rbp - 0x60]
    rax = t77;

    // 0x14082687e: mov rcx, rax
    rcx = v5223;

    // 0x14082688b: and rcx, r9
    rcx = t78;

    // 0x14082688e: lea rsi, [r8 + rax]
    rsi = t79;

    // 0x140826892: and rsi, r9
    rsi = t80;

    // 0x140826895: shr r8, 0x21
    r8 = t81;

    // 0x140826899: shr rax, 0x21
    rax = t82;

    // 0x1408268a0: adc eax, r8d
    rax = t83;

    // 0x1408268a3: shl rax, 0x21
    rax = t84;

    // 0x1408268a7: or rax, rsi
    rax = t85;

    // 0x1408268b4: mov r8, rax
    r8 = v5285;

    // 0x1408268b7: xor r8, rsi
    r8 = t86;

    // 0x1408268ba: imul r8, rsi
    r8 = t87;

    // 0x1408268be: mov rcx, r8
    rcx = v5303;

    // 0x1408268c1: shr rcx, 0x3c
    rcx = t88;

    // 0x1408268c5: mov r9, r8
    r9 = v5303;

    // 0x1408268c8: shr r9, 0x20
    r9 = t89;

    // 0x1408268cc: shr r9, cl
    r9 = t90;

    // 0x1408268cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3372;

    // 0x1408268d7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4165;

    // 0x1408268db: lea rdi, [rcx + r13]
    rdi = t91;

    // 0x1408268df: xor r9, r8
    r9 = t92;

    // 0x1408268e2: imul r9, rsi
    r9 = t93;

    // 0x1408268e6: mov r15, r9
    r15 = v5356;

    // 0x1408268f3: mov r9, rax
    r9 = v5285;

    // 0x1408268f6: xor r9, r8
    r9 = t94;

    // 0x1408268f9: imul r9, r8
    r9 = t95;

    // 0x1408268fd: mov rcx, r9
    rcx = v5373;

    // 0x140826900: shr rcx, 0x3c
    rcx = t96;

    // 0x140826904: mov rsi, r9
    rsi = v5373;

    // 0x140826907: shr rsi, 0x20
    rsi = t97;

    // 0x14082690b: shr rsi, cl
    rsi = t98;

    // 0x140826918: mov rbx, rax
    rbx = v5285;

    // 0x14082691b: xor rbx, r10
    rbx = t99;

    // 0x14082691e: imul rbx, r10
    rbx = t100;

    // 0x140826922: mov rcx, rbx
    rcx = v5413;

    // 0x140826925: shr rcx, 0x3c
    rcx = t101;

    // 0x140826929: mov r14, rbx
    r14 = v5413;

    // 0x14082692c: shr r14, 0x20
    r14 = t102;

    // 0x140826930: shr r14, cl
    r14 = t103;

    // 0x140826933: xor rsi, r9
    rsi = t104;

    // 0x140826936: imul rsi, r8
    rsi = t105;

    // 0x14082693a: xor r14, rbx
    r14 = t106;

    // 0x14082693d: imul r14, r10
    r14 = t107;

    // 0x140826941: xor r15, rsi
    r15 = t108;

    // 0x14082694e: add r13, r15
    r13 = t109;

    // 0x140826958: xor r14, rsi
    r14 = t110;

    // 0x140826968: xor rcx, r14
    rcx = t111;

    // 0x14082696f: sete r8b
    r8 = t112;

    // 0x14082697d: mov r10, rax
    r10 = v5285;

    // 0x140826980: xor r10, r9
    r10 = t113;

    // 0x140826983: imul r10, r9
    r10 = t114;

    // 0x140826987: mov rcx, r10
    rcx = v5539;

    // 0x14082698a: shr rcx, 0x3c
    rcx = t115;

    // 0x14082698e: mov rbx, r10
    rbx = v5539;

    // 0x140826991: shr rbx, 0x20
    rbx = t116;

    // 0x140826995: shr rbx, cl
    rbx = t117;

    // 0x14082699c: xor rbx, r10
    rbx = t118;

    // 0x14082699f: imul rbx, r9
    rbx = t119;

    // 0x1408269a3: xor rbx, rsi
    rbx = t120;

    // 0x1408269b0: xor rcx, rbx
    rcx = t121;

    // 0x1408269bf: sete cl
    rcx = t122;

    // 0x1408269c2: and ecx, r8d
    rcx = t123;

    // 0x1408269c5: mov ebx, ecx
    rbx = t123;

    // 0x1408269d7: xor rax, rdx
    rax = t124;

    // 0x1408269da: imul rax, rdx
    rax = t125;

    // 0x1408269de: mov rcx, rax
    rcx = v5647;

    // 0x1408269e1: shr rcx, 0x3c
    rcx = t126;

    // 0x1408269e5: mov rdi, rax
    rdi = v5647;

    // 0x1408269e8: shr rdi, 0x20
    rdi = t127;

    // 0x1408269ec: shr rdi, cl
    rdi = t128;

    // 0x1408269ef: xor rdi, rax
    rdi = t129;

    // 0x1408269f2: imul rdi, rdx
    rdi = t130;

    // 0x1408269f6: xor rdi, rsi
    rdi = t131;

    // 0x140826a0a: setne dl
    rdx = t132;

    // 0x140826a10: sete cl
    rcx = t133;

    // 0x140826a13: mov edi, ecx
    rdi = t134;

    // 0x140826a25: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2909;

    // 0x140826a29: xor rsi, rax
    rsi = v5739;

    // 0x140826a30: mov rcx, rsi
    rcx = v5750;

    // 0x140826a37: mov rdx, rsi
    rdx = v5750;

    // 0x140826a4c: mov eax, ebx
    rax = t123;

    // 0x140826a4e: and eax, edi
    rax = t135;

    // 0x140826a50: imul r13, rax
    r13 = t136;

    // 0x140826a54: mov rcx, rax
    rcx = v5800;

    // 0x140826a5b: mov rbx, rdx
    rbx = v5790;

    // 0x140826a5e: mov rsi, rdx
    rsi = v5790;

    // 0x140826a68: sub rbx, r13
    rbx = t137;

    // 0x140826a75: add rbx, rax
    rbx = t138;

    // 0x140826a78: mov rax, rbx
    rax = v5849;

    // 0x140826a7b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3249;

    // 0x140826a7f: imul rax, rdx
    rax = v5857;

    // 0x140826a83: mov rdi, rax
    rdi = v5861;

    // 0x140826a86: mov eax, ecx
    rax = t135;

    // 0x140826a88: and eax, edx
    rax = t139;

    // 0x140826a8a: mov rdx, rax
    rdx = v5870;

    // 0x140826a94: mov rax, qword ptr [rbp - 0x98]
    rax = v3271;

    // 0x140826aa1: mov r9, r15
    r9 = v5464;

    // 0x140826aa7: add r9, rsi
    r9 = t140;

    // 0x140826abf: lea rsi, [rdi + r13]
    rsi = t141;

    // 0x140826ac3: sub r9, rsi
    r9 = t142;

    // 0x140826ad0: add rax, r9
    rax = t143;

    // 0x140826ad3: imul rax, rdx
    rax = t144;

    // 0x140826ad7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3333;

    // 0x140826ade: lea r11, [rcx + r13]
    r11 = t145;

    // 0x140826ae2: lea rcx, [rdi + rax]
    rcx = t146;

    // 0x140826aed: add r11, rcx
    r11 = t147;

    // 0x140826af0: sub rbx, rcx
    rbx = t148;

    // 0x140826afd: mov r10, qword ptr [rbp - 0x10]
    r10 = v3372;

    // 0x140826b01: mov rdi, r10
    rdi = v6000;

    // 0x140826b04: xor rdi, rdx
    rdi = t149;

    // 0x140826b07: imul rdi, rdx
    rdi = t150;

    // 0x140826b0b: mov rcx, rdi
    rcx = v6011;

    // 0x140826b0e: shr rcx, 0x3c
    rcx = t151;

    // 0x140826b12: mov r8, rdi
    r8 = v6011;

    // 0x140826b15: shr r8, 0x20
    r8 = t152;

    // 0x140826b19: shr r8, cl
    r8 = t153;

    // 0x140826b1c: xor r8, rdi
    r8 = t154;

    // 0x140826b29: mov r15, r10
    r15 = v6000;

    // 0x140826b2c: xor r15, r14
    r15 = t155;

    // 0x140826b2f: imul r15, r14
    r15 = t156;

    // 0x140826b33: mov rcx, r15
    rcx = v6058;

    // 0x140826b36: shr rcx, 0x3c
    rcx = t157;

    // 0x140826b3a: mov rdi, r15
    rdi = v6058;

    // 0x140826b3d: shr rdi, 0x20
    rdi = t158;

    // 0x140826b41: shr rdi, cl
    rdi = t159;

    // 0x140826b44: imul r8, rdx
    r8 = t160;

    // 0x140826b48: xor rdi, r15
    rdi = t161;

    // 0x140826b4b: imul rdi, r14
    rdi = t162;

    // 0x140826b4f: xor r8, rdi
    r8 = t163;

    // 0x140826b5c: mov r14, r10
    r14 = v6000;

    // 0x140826b5f: xor r14, rdx
    r14 = t164;

    // 0x140826b62: imul r14, rdx
    r14 = t165;

    // 0x140826b66: mov rcx, r14
    rcx = v6120;

    // 0x140826b69: shr rcx, 0x3c
    rcx = t166;

    // 0x140826b6d: mov r15, r14
    r15 = v6120;

    // 0x140826b70: shr r15, 0x20
    r15 = t167;

    // 0x140826b74: shr r15, cl
    r15 = t168;

    // 0x140826b81: xor rcx, r8
    rcx = t169;

    // 0x140826b84: xor r15, r14
    r15 = t170;

    // 0x140826b87: imul r15, rdx
    r15 = t171;

    // 0x140826b8b: xor r15, rdi
    r15 = t172;

    // 0x140826b98: xor rdx, r15
    rdx = t173;

    // 0x140826b9b: mov r8, rbx
    r8 = v5990;

    // 0x140826b9e: mov r12, qword ptr [rbp - 0x40]
    r12 = v4756;

    // 0x140826ba2: imul r8, r12
    r8 = t174;

    // 0x140826ba6: mov r13, r8
    r13 = v6189;

    // 0x140826bac: or rdx, rcx
    rdx = t175;

    // 0x140826bb6: sete r8b
    r8 = t176;

    // 0x140826bc4: mov r14, r10
    r14 = v6000;

    // 0x140826bc7: xor r14, rdx
    r14 = t177;

    // 0x140826bca: imul r14, rdx
    r14 = t178;

    // 0x140826bce: mov rcx, r14
    rcx = v6233;

    // 0x140826bd1: shr rcx, 0x3c
    rcx = t179;

    // 0x140826bd5: mov r15, r14
    r15 = v6233;

    // 0x140826bd8: shr r15, 0x20
    r15 = t180;

    // 0x140826bdc: shr r15, cl
    r15 = t181;

    // 0x140826bdf: xor r15, r14
    r15 = t182;

    // 0x140826be2: imul r15, rdx
    r15 = t183;

    // 0x140826be6: xor r15, rdi
    r15 = t184;

    // 0x140826bf3: xor rcx, r15
    rcx = t185;

    // 0x140826c02: sete cl
    rcx = t186;

    // 0x140826c05: and ecx, r8d
    rcx = t187;

    // 0x140826c08: mov rdx, rcx
    rdx = v6305;

    // 0x140826c19: mov r14, r10
    r14 = v6000;

    // 0x140826c1c: xor r14, r8
    r14 = t188;

    // 0x140826c1f: imul r14, r8
    r14 = t189;

    // 0x140826c23: mov rcx, r14
    rcx = v6336;

    // 0x140826c26: shr rcx, 0x3c
    rcx = t190;

    // 0x140826c2a: mov r10, r14
    r10 = v6336;

    // 0x140826c2d: shr r10, 0x20
    r10 = t191;

    // 0x140826c31: shr r10, cl
    r10 = t192;

    // 0x140826c34: xor r10, r14
    r10 = t193;

    // 0x140826c37: imul r10, r8
    r10 = t194;

    // 0x140826c3b: xor r10, rdi
    r10 = t195;

    // 0x140826c4c: lea rcx, [rax + r13]
    rcx = t196;

    // 0x140826c50: add rsi, rcx
    rsi = t197;

    // 0x140826c53: mov rdi, r10
    rdi = v6376;

    // 0x140826c56: sub rdi, rsi
    rdi = t198;

    // 0x140826c63: add r10, rdi
    r10 = t199;

    // 0x140826c66: sub r9, rcx
    r9 = t200;

    // 0x140826c69: imul r10, rdx
    r10 = t201;

    // 0x140826c6d: sub r9, r10
    r9 = t202;

    // 0x140826c7a: add r9, rax
    r9 = t203;

    // 0x140826c7d: lea rax, [r10 + r13]
    rax = t204;

    // 0x140826c81: add r11, rax
    r11 = t205;

    // 0x140826c84: sub rbx, rax
    rbx = t206;

    // 0x140826c87: mov rax, qword ptr [rbp - 0x30]
    rax = v5800;

    // 0x140826c8b: and eax, r12d
    rax = t207;

    // 0x140826c8e: mov rdi, r9
    rdi = v6457;

    // 0x140826c91: imul rdi, rax
    rdi = t208;

    // 0x140826c95: mov rcx, rax
    rcx = v6486;

    // 0x140826c9c: sub rbx, rdi
    rbx = t209;

    // 0x140826ca4: mov rax, qword ptr [rbp - 0x48]
    rax = v4666;

    // 0x140826cae: sub r9, rdi
    r9 = t210;

    // 0x140826cb1: sub r9, rbx
    r9 = v6544;

    // 0x140826cb8: neg rsi
    rsi = t211;

    // 0x140826cbb: sub rsi, r10
    rsi = t212;

    // 0x140826cbe: sub rsi, rdi
    rsi = t213;

    // 0x140826cc1: sub rsi, rbx
    rsi = v6580;

    // 0x140826cc4: sub rsi, r9
    rsi = v6588;

    // 0x140826cd1: add r8, rsi
    r8 = t214;

    // 0x140826cde: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x140826ce5: mov r15, rsi
    r15 = v6616;

    // 0x140826ce8: xor r15, r13
    r15 = t215;

    // 0x140826ceb: imul r15, r13
    r15 = t216;

    // 0x140826cef: mov rcx, r15
    rcx = v6627;

    // 0x140826cf2: shr rcx, 0x3c
    rcx = t217;

    // 0x140826cf6: mov r14, r15
    r14 = v6627;

    // 0x140826cf9: shr r14, 0x20
    r14 = t218;

    // 0x140826cfd: shr r14, cl
    r14 = t219;

    // 0x140826d0a: mov rax, rsi
    rax = v6616;

    // 0x140826d0d: xor rax, r12
    rax = t220;

    // 0x140826d10: imul rax, r12
    rax = t221;

    // 0x140826d14: mov rcx, rax
    rcx = v6667;

    // 0x140826d17: shr rcx, 0x3c
    rcx = t222;

    // 0x140826d1b: mov rdx, rax
    rdx = v6667;

    // 0x140826d1e: shr rdx, 0x20
    rdx = t223;

    // 0x140826d22: shr rdx, cl
    rdx = t224;

    // 0x140826d25: xor r14, r15
    r14 = t225;

    // 0x140826d28: imul r14, r13
    r14 = t226;

    // 0x140826d2c: xor rdx, rax
    rdx = t227;

    // 0x140826d2f: imul rdx, r12
    rdx = t228;

    // 0x140826d33: xor r14, rdx
    r14 = t229;

    // 0x140826d40: xor rax, r14
    rax = t230;

    // 0x140826d4d: mov r14, rsi
    r14 = v6616;

    // 0x140826d50: mov r13, rsi
    r13 = v6616;

    // 0x140826d53: xor r14, r12
    r14 = t231;

    // 0x140826d56: imul r14, r12
    r14 = t232;

    // 0x140826d5a: mov rcx, r14
    rcx = v6747;

    // 0x140826d5d: shr rcx, 0x3c
    rcx = t233;

    // 0x140826d61: mov r15, r14
    r15 = v6747;

    // 0x140826d64: shr r15, 0x20
    r15 = t234;

    // 0x140826d68: shr r15, cl
    r15 = t235;

    // 0x140826d6b: xor r15, r14
    r15 = t236;

    // 0x140826d6e: imul r15, r12
    r15 = t237;

    // 0x140826d72: xor r15, rdx
    r15 = t238;

    // 0x140826d7f: xor r14, r15
    r14 = t239;

    // 0x140826d8c: mov r15, r13
    r15 = v6738;

    // 0x140826d8f: xor r15, rsi
    r15 = t240;

    // 0x140826d92: imul r15, rsi
    r15 = t241;

    // 0x140826d96: mov rcx, r15
    rcx = v6814;

    // 0x140826d99: shr rcx, 0x3c
    rcx = t242;

    // 0x140826d9d: mov r12, r15
    r12 = v6814;

    // 0x140826da0: shr r12, 0x20
    r12 = t243;

    // 0x140826da4: shr r12, cl
    r12 = t244;

    // 0x140826da7: or r14, rax
    r14 = t245;

    // 0x140826daa: xor r12, r15
    r12 = t246;

    // 0x140826dad: imul r12, rsi
    r12 = t247;

    // 0x140826db1: xor r12, rdx
    r12 = t248;

    // 0x140826dbe: xor rax, r12
    rax = t249;

    // 0x140826dc1: add r11, rdi
    r11 = t250;

    // 0x140826dc4: add r11, rbx
    r11 = v6877;

    // 0x140826dc7: add r11, r9
    r11 = v6885;

    // 0x140826dca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3271;

    // 0x140826dd1: mov r12, qword ptr [rbp - 0x58]
    r12 = v3290;

    // 0x140826ddc: imul r8, rcx
    r8 = v6606;

    // 0x140826de0: add r11, r8
    r11 = t251;

    // 0x140826de6: or rax, r14
    rax = t252;

    // 0x140826de9: sete r15b
    r15 = t253;

    // 0x140826df7: mov rsi, r13
    rsi = v6738;

    // 0x140826dfa: xor rsi, rax
    rsi = t254;

    // 0x140826dfd: imul rsi, rax
    rsi = t255;

    // 0x140826e01: mov rcx, rsi
    rcx = v6962;

    // 0x140826e04: shr rcx, 0x3c
    rcx = t256;

    // 0x140826e08: mov r14, rsi
    r14 = v6962;

    // 0x140826e0b: shr r14, 0x20
    r14 = t257;

    // 0x140826e0f: shr r14, cl
    r14 = t258;

    // 0x140826e12: and r15d, r12d
    r15 = t259;

    // 0x140826e15: xor r14, rsi
    r14 = t260;

    // 0x140826e18: imul r14, rax
    r14 = t261;

    // 0x140826e1c: xor r14, rdx
    r14 = t262;

    // 0x140826e26: mov rax, r14
    rax = v7010;

    // 0x140826e29: sub rax, qword ptr [rbp - 0x118]
    rax = t263;

    // 0x140826e30: sub rax, qword ptr [rbp - 0x120]
    rax = t264;

    // 0x140826e37: sub rax, qword ptr [rbp - 0x110]
    rax = t265;

    // 0x140826e3e: sub rax, qword ptr [rbp - 0x108]
    rax = t266;

    // 0x140826e45: sub rax, r10
    rax = t267;

    // 0x140826e48: sub rax, rdi
    rax = t268;

    // 0x140826e4b: sub rax, rbx
    rax = v7070;

    // 0x140826e4e: sub rax, r9
    rax = v7078;

    // 0x140826e51: sub rax, r8
    rax = t269;

    // 0x140826e5e: add rcx, rax
    rcx = t270;

    // 0x140826e61: imul rcx, r15
    rcx = t271;

    // 0x140826e65: add rcx, r11
    rcx = t272;

    // 0x140826e7a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3346;

    // 0x140826e81: imul rdi, r8
    rdi = t273;

    // 0x140826e88: mov rax, qword ptr [rbp - 0xa0]
    rax = v5599;

    // 0x140826e8f: or rax, qword ptr [rbp - 0x80]
    rax = t274;

    // 0x140826e93: setne r9b
    r9 = t275;

    // 0x140826e9e: mov r13, qword ptr [rbp - 0x38]
    r13 = v3858;

    // 0x140826ea5: mov ecx, dword ptr [rbp - 0x6c]
    rcx = t276;

    // 0x140826ea8: or eax, ecx
    rax = t276;

    // 0x140826eaa: or eax, r9d
    rax = t277;

    // 0x140826ead: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3249;

    // 0x140826eb3: or edx, ecx
    rdx = t278;

    // 0x140826eb5: or edx, r9d
    rdx = t279;

    // 0x140826eb8: and edx, eax
    rdx = t280;

    // 0x140826eba: mov r12, qword ptr [rbp - 0x40]
    r12 = v4756;

    // 0x140826ebe: or edx, r12d
    rdx = t281;

    // 0x140826ec5: imul rdx, r8
    rdx = t282;

    // 0x140826ed3: mov rax, rdx
    rax = v7241;

    // 0x140826ed6: imul rax, rcx
    rax = t283;

    // 0x140826eda: add rax, rdi
    rax = t284;

    // 0x140826edd: imul rdx, rsi
    rdx = t285;

    // 0x140826eeb: imul rsi, r8
    rsi = t286;

    // 0x140826eef: add rsi, rdx
    rsi = t287;

    // 0x140826ef2: mov r9, qword ptr [rbp - 0x28]
    r9 = v6305;

    // 0x140826ef6: imul rsi, r9
    rsi = t288;

    // 0x140826efa: add rax, rsi
    rax = t289;

    // 0x140826efd: sub rdx, rsi
    rdx = t290;

    // 0x140826f00: mov rsi, r8
    rsi = v7139;

    // 0x140826f03: imul rsi, rcx
    rsi = t291;

    // 0x140826f0a: imul rcx, r8
    rcx = t292;

    // 0x140826f0e: add rcx, qword ptr [rbp - 0xb0]
    rcx = t293;

    // 0x140826f1f: imul r10, r8
    r10 = t294;

    // 0x140826f23: add rsi, rdx
    rsi = t295;

    // 0x140826f26: add rcx, rdx
    rcx = t296;

    // 0x140826f29: add r10, rdx
    r10 = t297;

    // 0x140826f2c: mov rdi, rdx
    rdi = v7293;

    // 0x140826f2f: mov r11, qword ptr [rbp - 0x10]
    r11 = v6486;

    // 0x140826f33: imul rdx, r11
    rdx = t298;

    // 0x140826f37: sub rsi, rdx
    rsi = t299;

    // 0x140826f3f: lea r8, [rdx + rsi]
    r8 = v7360;

    // 0x140826f43: add rax, r8
    rax = t300;

    // 0x140826f46: sub rdi, r8
    rdi = t301;

    // 0x140826f49: sub rcx, rdx
    rcx = t302;

    // 0x140826f4c: sub r10, rdx
    r10 = t303;

    // 0x140826f4f: sub rcx, rsi
    rcx = v7394;

    // 0x140826f52: mov rdx, r10
    rdx = v7402;

    // 0x140826f55: sub rdx, rsi
    rdx = v7418;

    // 0x140826f58: mov r10, qword ptr [rbp - 0x48]
    r10 = v6526;

    // 0x140826f60: add rax, rdi
    rax = v7378;

    // 0x140826f63: sub rcx, rdi
    rcx = v7410;

    // 0x140826f66: sub rdx, rdi
    rdx = v7420;

    // 0x140826f69: mov r14, qword ptr [rbp - 0x20]
    r14 = v6905;

    // 0x140826f6d: imul rcx, r14
    rcx = v7442;

    // 0x140826f71: add rax, rcx
    rax = t304;

    // 0x140826f74: sub rdx, rcx
    rdx = t305;

    // 0x140826f77: imul rdx, r15
    rdx = t306;

    // 0x140826f7b: add rdx, rax
    rdx = t307;

    // 0x140826f93: mov eax, r11d
    rax = t207;

    // 0x140826f96: or eax, r9d
    rax = t308;

    // 0x140826f99: mov r11, r9
    r11 = v7279;

    // 0x140826f9c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5870;

    // 0x140826fa3: or r13d, r8d
    r13 = t139;

    // 0x140826fa6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4727;

    // 0x140826fad: and r13d, edx
    r13 = t309;

    // 0x140826fb0: or r13d, eax
    r13 = t310;

    // 0x140826fbd: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3359;

    // 0x140826fc1: imul rax, rsi
    rax = t311;

    // 0x140826fcf: add rax, rcx
    rax = t312;

    // 0x140826fdc: or edi, edx
    rdi = t313;

    // 0x140826fe1: and r13d, edi
    r13 = t314;

    // 0x140826fe4: or r13d, r10d
    r13 = t314;

    // 0x140826feb: imul rax, r13
    rax = t315;

    // 0x140826fef: sub rcx, rax
    rcx = t316;

    // 0x140826ffc: imul rdx, rsi
    rdx = t317;

    // 0x140827000: add rax, rsi
    rax = t318;

    // 0x140827003: add rdx, rcx
    rdx = t319;

    // 0x140827006: imul rcx, r14
    rcx = v7628;

    // 0x14082700a: sub rdx, rcx
    rdx = t320;

    // 0x14082700d: add rax, rcx
    rax = t321;

    // 0x14082701a: add rcx, rax
    rcx = t322;

    // 0x14082701d: imul rdx, r15
    rdx = t323;

    // 0x140827021: add rcx, rdx
    rcx = t324;

    // 0x140827032: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x140827039: imul rcx, rax
    rcx = t325;

    // 0x14082703d: imul rcx, r15
    rcx = t326;

    // 0x140827041: add rcx, rax
    rcx = t327;

    // 0x14082704b: mov rax, qword ptr [rbp - 0x98]
    rax = v3271;

    // 0x140827057: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3562;

    // 0x14082705e: lea edi, [rcx + rax]
    rdi = t328;

    // 0x140827061: add edi, 0x5f0ff3bc
    rdi = t329;

    // 0x140827071: imul rdx, rdi
    rdx = t330;

    // 0x140827075: mov r9, qword ptr [rbp - 0x30]
    r9 = v5800;

    // 0x140827079: imul r9, rdi
    r9 = t331;

    // 0x140827087: imul rax, r9
    rax = t332;

    // 0x140827095: imul r9, rcx
    r9 = t333;

    // 0x140827099: add r9, rdx
    r9 = t334;

    // 0x1408270a6: imul rdx, rdi
    rdx = t335;

    // 0x1408270aa: imul rdi, rcx
    rdi = t336;

    // 0x1408270b8: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3398;

    // 0x1408270bf: imul r10, rsi
    r10 = t337;

    // 0x1408270cd: imul rcx, rsi
    rcx = t338;

    // 0x1408270d1: add rsi, rdx
    rsi = t339;

    // 0x1408270d4: add r10, rdx
    r10 = t340;

    // 0x1408270d7: mov r14, qword ptr [rbp - 0x188]
    r14 = v3525;

    // 0x1408270de: add r14, rdx
    r14 = t341;

    // 0x1408270e1: add rcx, rdx
    rcx = t342;

    // 0x1408270e4: add rsi, rax
    rsi = t343;

    // 0x1408270e7: mov r13, rbx
    r13 = v7192;

    // 0x1408270ea: imul rbx, rsi
    rbx = v7855;

    // 0x1408270ee: sub rcx, rbx
    rcx = t344;

    // 0x1408270f1: add rcx, rax
    rcx = t345;

    // 0x1408270f4: sub rax, rbx
    rax = t346;

    // 0x1408270f7: add r10, rax
    r10 = t347;

    // 0x1408270fa: mov rdx, r10
    rdx = v7893;

    // 0x1408270fd: imul rdx, r8
    rdx = t348;

    // 0x140827101: sub rsi, rbx
    rsi = t349;

    // 0x140827104: sub rsi, rdx
    rsi = t350;

    // 0x140827107: mov r8, r14
    r8 = v7839;

    // 0x14082710a: add r8, rax
    r8 = t351;

    // 0x14082710d: sub rax, rdx
    rax = t352;

    // 0x140827110: add rdi, rax
    rdi = t353;

    // 0x140827113: mov r14, r12
    r14 = v7220;

    // 0x140827116: imul rax, r12
    rax = t354;

    // 0x14082711a: sub r8, rdx
    r8 = t355;

    // 0x14082711d: sub r8, rax
    r8 = t356;

    // 0x140827120: sub rdi, rax
    rdi = t357;

    // 0x140827123: sub rsi, rax
    rsi = t358;

    // 0x140827126: sub rcx, rdx
    rcx = t359;

    // 0x140827129: add rdx, rax
    rdx = t360;

    // 0x14082712c: sub rcx, rax
    rcx = t361;

    // 0x14082712f: add rbx, r9
    rbx = t362;

    // 0x140827132: sub r10, rdx
    r10 = t363;

    // 0x140827135: add rbx, rdx
    rbx = t364;

    // 0x140827138: mov rax, r8
    rax = v7963;

    // 0x14082713b: imul rax, r11
    rax = t365;

    // 0x14082713f: sub rdi, rax
    rdi = t366;

    // 0x140827142: sub rsi, rax
    rsi = t367;

    // 0x140827145: sub r10, rax
    r10 = t368;

    // 0x140827148: sub rcx, rax
    rcx = t369;

    // 0x14082714b: add rbx, rax
    rbx = t370;

    // 0x14082714e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6486;

    // 0x140827152: imul rdi, r11
    rdi = t371;

    // 0x140827156: sub rsi, rdi
    rsi = t372;

    // 0x140827159: sub r10, rdi
    r10 = t373;

    // 0x14082715c: sub rcx, rdi
    rcx = t374;

    // 0x14082715f: add rbx, rdi
    rbx = t375;

    // 0x140827162: mov rax, rsi
    rax = v8087;

    // 0x140827165: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4765;

    // 0x14082716d: sub r10, rax
    r10 = v8095;

    // 0x140827170: sub rsi, rax
    rsi = v8087;

    // 0x140827173: sub rcx, rax
    rcx = v8103;

    // 0x140827176: add rbx, rax
    rbx = v8111;

    // 0x14082717e: sub rsi, r10
    rsi = v8135;

    // 0x140827181: sub rcx, r10
    rcx = v8143;

    // 0x140827184: add rbx, r10
    rbx = v8151;

    // 0x140827187: mov r8, qword ptr [rbp - 0x20]
    r8 = v6905;

    // 0x14082718b: imul rsi, r8
    rsi = v8163;

    // 0x14082718f: sub rcx, rsi
    rcx = t376;

    // 0x140827192: add rbx, rsi
    rbx = t377;

    // 0x140827195: mov r12, r15
    r12 = v6992;

    // 0x140827198: imul rcx, r15
    rcx = t378;

    // 0x14082719c: add rbx, rcx
    rbx = t379;

    // 0x14082719f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3411;

    // 0x1408271a6: mov rax, qword ptr [rbp - 0x38]
    rax = v7606;

    // 0x1408271bc: mov rsi, rax
    rsi = v8227;

    // 0x1408271cd: add rcx, rdx
    rcx = v8223;

    // 0x1408271d0: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5135;

    // 0x1408271d7: sub rsi, rdx
    rsi = v8253;

    // 0x1408271e8: mov rdx, rsi
    rdx = v8255;

    // 0x1408271eb: add rdx, rax
    rdx = v8269;

    // 0x1408271ee: add r15, rax
    r15 = v8241;

    // 0x1408271f1: imul rdx, r8
    rdx = v8271;

    // 0x1408271f5: add rcx, rdx
    rcx = v8287;

    // 0x1408271fb: imul r15, r12
    r15 = t380;

    // 0x1408271ff: add r15, rcx
    r15 = t381;

    // 0x140827202: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3437;

    // 0x140827209: mov r9, qword ptr [rbp - 0x150]
    r9 = v4156;

    // 0x140827210: sub rdx, r9
    rdx = v8319;

    // 0x140827213: mov r10, r13
    r10 = v7863;

    // 0x140827216: mov rax, r13
    rax = v7863;

    // 0x14082721d: add r9, rax
    r9 = v8335;

    // 0x140827220: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4957;

    // 0x140827227: sub rsi, rax
    rsi = v8347;

    // 0x14082722a: sub rdx, rax
    rdx = v8323;

    // 0x14082722d: mov rax, rsi
    rax = v8349;

    // 0x140827234: add r9, rax
    r9 = v8367;

    // 0x140827237: sub rdx, rax
    rdx = v8357;

    // 0x14082723a: sub rsi, rax
    rsi = v8349;

    // 0x14082723d: mov rax, rdx
    rax = v8379;

    // 0x140827245: mov rcx, rdi
    rcx = v8121;

    // 0x140827248: or rcx, r11
    rcx = v8081;

    // 0x14082724b: sub rsi, rax
    rsi = v8387;

    // 0x140827252: add r9, rax
    r9 = v8397;

    // 0x140827255: mov rcx, rdx
    rcx = v8379;

    // 0x140827258: sub rcx, rax
    rcx = v8430;

    // 0x14082725b: add r9, rsi
    r9 = v8418;

    // 0x14082725e: sub rcx, rsi
    rcx = v8432;

    // 0x140827261: mov rdx, r12
    rdx = v8209;

    // 0x14082726b: mov rax, r12
    rax = v8209;

    // 0x14082726e: or rax, r8
    rax = t382;

    // 0x140827279: add rcx, r9
    rcx = v8440;

    // 0x14082728d: mov rax, qword ptr [rbp - 0x198]
    rax = v3450;

    // 0x140827294: imul r12, rax
    r12 = t383;

    // 0x140827298: imul r12, rdx
    r12 = t384;

    // 0x14082729c: add r12, rax
    r12 = t385;

    // 0x14082729f: mov rax, qword ptr [rbp - 0x98]
    rax = v3271;

    // 0x1408272aa: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2888;

    // 0x1408272bb: or rax, rcx
    rax = v8558;

    // 0x1408272be: mov r13, qword ptr [rbp - 0x30]
    r13 = v5800;

    // 0x1408272c2: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2849;

    // 0x1408272e9: mov rcx, r11
    rcx = v8583;

    // 0x1408272ec: sub rcx, r14
    rcx = v8587;

    // 0x1408272ef: add rcx, rdx
    rcx = v8577;

    // 0x140827300: mov r9, r10
    r9 = v8331;

    // 0x140827303: imul r9, rcx
    r9 = v8597;

    // 0x14082730a: mov rdx, r11
    rdx = v8617;

    // 0x14082730d: sub rdx, r14
    rdx = v8625;

    // 0x140827313: mov r8, rdx
    r8 = v8635;

    // 0x140827316: imul r8, qword ptr [rbp - 0xb8]
    r8 = t386;

    // 0x140827321: sub rcx, r8
    rcx = t387;

    // 0x140827324: sub r11, r8
    r11 = t388;

    // 0x140827327: mov rsi, r11
    rsi = v8665;

    // 0x14082732a: imul rsi, qword ptr [rbp - 0x40]
    rsi = t389;

    // 0x14082732f: sub rdx, r8
    rdx = t390;

    // 0x140827332: sub rdx, rsi
    rdx = t391;

    // 0x140827351: add rdi, r11
    rdi = v8665;

    // 0x140827354: sub rdi, rsi
    rdi = t392;

    // 0x140827357: mov r10, qword ptr [rbp - 0x28]
    r10 = v6305;

    // 0x14082735b: imul rdi, r10
    rdi = t393;

    // 0x140827363: add rax, r11
    rax = v8665;

    // 0x140827366: sub rax, rsi
    rax = t394;

    // 0x140827369: sub rax, rdi
    rax = t395;

    // 0x14082736c: sub rcx, rsi
    rcx = t396;

    // 0x14082736f: sub rcx, rdi
    rcx = t397;

    // 0x140827372: sub rdx, rdi
    rdx = t398;

    // 0x140827375: add rdi, rsi
    rdi = t399;

    // 0x140827378: imul rax, qword ptr [rbp - 0x10]
    rax = t400;

    // 0x14082737d: sub rcx, rax
    rcx = t401;

    // 0x140827385: sub rdx, rax
    rdx = t402;

    // 0x140827388: sub rdx, rcx
    rdx = v8805;

    // 0x140827390: sub r11, rdi
    r11 = t403;

    // 0x140827393: sub r11, rax
    r11 = t404;

    // 0x140827396: sub r11, rcx
    r11 = v8833;

    // 0x140827399: sub r11, rdx
    r11 = v8841;

    // 0x14082739c: imul r11, qword ptr [rbp - 0x38]
    r11 = t405;

    // 0x1408273a1: add r13, r14
    r13 = v8569;

    // 0x1408273a4: add r13, r9
    r13 = v8613;

    // 0x1408273a7: add r13, r8
    r13 = t406;

    // 0x1408273aa: add r13, rdi
    r13 = t407;

    // 0x1408273ad: add r13, rax
    r13 = t408;

    // 0x1408273b0: add r13, rcx
    r13 = v8893;

    // 0x1408273b3: add r13, rdx
    r13 = v8901;

    // 0x1408273b6: add r13, r11
    r13 = t409;

    // 0x1408273bc: or eax, r10d
    rax = t187;

    // 0x1408273bf: or eax, dword ptr [rbp - 0x70]
    rax = t187;

    // 0x1408273c2: mov ecx, eax
    rcx = t187;

    // 0x1408273c4: movzx eax, byte ptr [rbp - 1]
    rax = t410;

    // 0x1408273c8: or eax, ecx
    rax = t411;

    // 0x1408273ca: mov edi, dword ptr [rbp - 0xa0]
    rdi = t412;

    // 0x1408273d0: or edi, dword ptr [rbp - 0x6c]
    rdi = t413;

    // 0x1408273d3: or edi, dword ptr [rbp - 0x90]
    rdi = t414;

    // 0x1408273d9: and eax, edi
    rax = t415;

    // 0x1408273db: and eax, dword ptr [rbp - 0x14]
    rax = t416;

    // 0x1408273e8: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3463;

    // 0x1408273ef: imul rcx, rdx
    rcx = t417;

    // 0x1408273f3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4137;

    // 0x1408273fa: sub rdx, rsi
    rdx = v8992;

    // 0x1408273fd: mov r9, qword ptr [rbp - 0x20]
    r9 = v6905;

    // 0x140827401: or eax, r9d
    rax = t418;

    // 0x140827404: imul rax, rdx
    rax = t419;

    // 0x140827408: sub rcx, rsi
    rcx = v8994;

    // 0x14082740b: sub rcx, rax
    rcx = t420;

    // 0x14082740e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8209;

    // 0x140827415: imul rcx, r10
    rcx = t421;

    // 0x140827419: add rcx, rax
    rcx = t422;

    // 0x14082741c: add rcx, rsi
    rcx = v9044;

    // 0x140827426: or r8d, edi
    r8 = t423;

    // 0x14082742b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6282;

    // 0x140827432: or rdx, qword ptr [rbp - 0x138]
    rdx = t424;

    // 0x140827439: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2673;

    // 0x140827440: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7116;

    // 0x140827447: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7484;

    // 0x140827452: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7692;

    // 0x14082745a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7723;

    // 0x140827473: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8493;

    // 0x140827496: setne al
    rax = t425;

    // 0x140827499: and eax, dword ptr [rbp - 0x80]
    rax = t426;

    // 0x14082749c: and eax, edi
    rax = t427;

    // 0x14082749e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4765;

    // 0x1408274a2: or eax, ebx
    rax = t427;

    // 0x1408274a4: and eax, r8d
    rax = t428;

    // 0x1408274a7: or eax, r9d
    rax = t429;

    // 0x1408274aa: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3476;

    // 0x1408274b1: imul rax, rsi
    rax = t430;

    // 0x1408274bf: imul rcx, rax
    rcx = t431;

    // 0x1408274c3: add rcx, qword ptr [rbp - 0x178]
    rcx = t432;

    // 0x1408274d4: imul rdx, rsi
    rdx = t433;

    // 0x1408274e2: imul rax, rsi
    rax = t434;

    // 0x1408274e6: add rax, rdx
    rax = t435;

    // 0x1408274e9: imul rax, r10
    rax = t436;

    // 0x1408274ed: add rax, rcx
    rax = t437;

    // 0x140827501: mov rax, rcx
    rax = v9314;

    // 0x140827504: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3333;

    // 0x14082750e: imul rax, qword ptr [rbp - 0x30]
    rax = t438;

    // 0x140827513: mov r15, qword ptr [rbp - 0x158]
    r15 = v5790;

    // 0x14082751a: sub r15, rax
    r15 = t439;

    // 0x140827527: add r15, rdx
    r15 = t440;

    // 0x14082752a: mov rdx, r15
    rdx = v9344;

    // 0x14082752d: imul rdx, qword ptr [rbp - 0x68]
    rdx = v9352;

    // 0x140827532: lea rsi, [rax + rdx]
    rsi = t441;

    // 0x140827536: lea r10, [rsi + r11]
    r10 = t442;

    // 0x14082753a: mov rdi, rcx
    rdi = v9314;

    // 0x14082753d: sub rdi, r10
    rdi = t443;

    // 0x140827540: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5870;

    // 0x140827547: imul rdi, r14
    rdi = t444;

    // 0x14082754b: add rdx, rdi
    rdx = t445;

    // 0x14082754e: sub r15, rdx
    r15 = t446;

    // 0x140827551: mov r8, r15
    r8 = v9386;

    // 0x140827554: imul r8, qword ptr [rbp - 0x40]
    r8 = t447;

    // 0x140827559: mov r9, qword ptr [rbp - 0x140]
    r9 = v6376;

    // 0x140827560: sub r9, rsi
    r9 = t448;

    // 0x140827563: sub r9, rdi
    r9 = t449;

    // 0x140827566: sub r9, r8
    r9 = t450;

    // 0x140827569: mov r13, r9
    r13 = v9418;

    // 0x140827576: add r9, r13
    r9 = t451;

    // 0x140827579: mov r13, qword ptr [rbp - 0x28]
    r13 = v6305;

    // 0x14082757d: imul r9, r13
    r9 = t452;

    // 0x140827581: add r10, rdi
    r10 = t453;

    // 0x140827584: add r10, r8
    r10 = t454;

    // 0x140827587: add r10, r9
    r10 = t455;

    // 0x14082758a: sub rcx, r10
    rcx = t456;

    // 0x14082758d: mov r12, qword ptr [rbp - 0x128]
    r12 = v7010;

    // 0x140827594: sub r12, rsi
    r12 = t457;

    // 0x140827597: sub r12, rdi
    r12 = t458;

    // 0x14082759a: sub r12, r8
    r12 = t459;

    // 0x14082759d: lea rsi, [r8 + r9]
    rsi = t460;

    // 0x1408275a1: sub r12, r9
    r12 = t461;

    // 0x1408275a4: mov rdi, rcx
    rdi = v9468;

    // 0x1408275a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v6486;

    // 0x1408275ab: imul rdi, r10
    rdi = t462;

    // 0x1408275af: mov r8, r15
    r8 = v9386;

    // 0x1408275b2: sub r8, rsi
    r8 = t463;

    // 0x1408275b5: sub r8, rdi
    r8 = t464;

    // 0x1408275bc: sub rcx, rdi
    rcx = t465;

    // 0x1408275bf: sub rcx, r8
    rcx = v9542;

    // 0x1408275c2: mov r15, qword ptr [rbp - 0x48]
    r15 = v6526;

    // 0x1408275ca: sub r12, rdi
    r12 = t466;

    // 0x1408275cd: sub r12, r8
    r12 = v9564;

    // 0x1408275d0: mov r9, r8
    r9 = v9538;

    // 0x1408275d3: sub r12, rcx
    r12 = v9572;

    // 0x1408275e0: add r8, r12
    r8 = t467;

    // 0x1408275e3: add rax, r11
    rax = t468;

    // 0x1408275e6: add rax, rdx
    rax = t469;

    // 0x1408275e9: add rax, rsi
    rax = t470;

    // 0x1408275ec: add rax, rdi
    rax = t471;

    // 0x1408275ef: add rax, r9
    rax = v9624;

    // 0x1408275f2: add rax, rcx
    rax = v9632;

    // 0x1408275ff: add rcx, rax
    rcx = t472;

    // 0x140827602: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v8209;

    // 0x140827609: imul r8, rbx
    r8 = t473;

    // 0x14082760d: add rcx, r8
    rcx = t474;

    // 0x140827610: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x14082761f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5464;

    // 0x140827626: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5900;

    // 0x14082762d: sub rdx, rcx
    rdx = t475;

    // 0x14082763a: add rax, rdx
    rax = t476;

    // 0x14082763d: mov rdx, r14
    rdx = v9372;

    // 0x140827640: or rdx, r10
    rdx = t477;

    // 0x140827643: imul rdx, rax
    rdx = t478;

    // 0x140827647: add rcx, r11
    rcx = t479;

    // 0x140827654: add rax, rcx
    rax = t480;

    // 0x140827657: add rax, rdx
    rax = t481;

    // 0x140827676: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7223;

    // 0x14082767a: imul rsi, rdx
    rsi = t482;

    // 0x14082767e: imul rdx, rcx
    rdx = t483;

    // 0x140827682: add rdx, qword ptr [rbp - 0x1b8]
    rdx = t484;

    // 0x140827693: add rax, rsi
    rax = t485;

    // 0x140827696: imul rax, r13
    rax = t486;

    // 0x14082769a: sub rsi, rax
    rsi = t487;

    // 0x14082769d: mov rdi, rsi
    rdi = v9793;

    // 0x1408276a0: imul rdi, r10
    rdi = t488;

    // 0x1408276a4: sub rsi, rdi
    rsi = t489;

    // 0x1408276a7: add rcx, rsi
    rcx = t490;

    // 0x1408276af: sub rsi, rcx
    rsi = v9807;

    // 0x1408276b2: mov r8, rsi
    r8 = v9827;

    // 0x1408276b9: sub rsi, r8
    rsi = v9827;

    // 0x1408276c6: add r9, rsi
    r9 = t491;

    // 0x1408276c9: imul r9, qword ptr [rbp - 0x20]
    r9 = v9851;

    // 0x1408276ce: sub rsi, r9
    rsi = t492;

    // 0x1408276db: add r10, rsi
    r10 = t493;

    // 0x1408276de: imul r10, rbx
    r10 = t494;

    // 0x1408276e2: add rax, rdx
    rax = t495;

    // 0x1408276e5: add rax, rdi
    rax = t496;

    // 0x1408276e8: add rax, rcx
    rax = v9893;

    // 0x1408276eb: add rax, r8
    rax = v9901;

    // 0x1408276ee: add rax, r9
    rax = t497;

    // 0x1408276f1: add rax, r10
    rax = t498;

    // 0x1408276f4: add rax, qword ptr [rbp - 0x58]
    rax = t499;

    // 0x140827702: add rcx, rax
    rcx = t500;

    // 0x14082770c: pop rbp
    rbp = v2057;

    // 0x14041b68a: mov rsp, r12
    rsp = v9672;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9101;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9114;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9127;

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
    r9 = v8215;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8311;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9162;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8524;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8917;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9052;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9295;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041b69a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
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
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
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
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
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
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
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
    *(uint8_t*)0x7fff001fef2f = t536;
    *(uint8_t*)0x7fff001fef2e = t537;
    *(uint8_t*)0x7fff001fef2d = t538;
    *(uint8_t*)0x7fff001fef2c = t539;
    *(uint8_t*)0x7fff001fef2b = t540;
    *(uint8_t*)0x7fff001fef2a = t541;
    *(uint8_t*)0x7fff001fef29 = t542;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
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
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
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

    // 0x1404938d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e70815: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e70826: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140826114: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140826124: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t585;
    *(uint8_t*)0x7fff001fedae = t586;
    *(uint8_t*)0x7fff001fedad = t587;
    *(uint8_t*)0x7fff001fedac = t588;
    *(uint8_t*)0x7fff001fedab = t589;
    *(uint8_t*)0x7fff001fedaa = t590;
    *(uint8_t*)0x7fff001feda9 = t591;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140826146: cmp rdx, rax
    *(bytes<0>*)<sym> = t592;

    // 0x140826149: adc esi, 0
    *(bytes<0>*)<sym> = t593;

    // 0x140826154: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2849;

    // 0x14082617a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2888;

    // 0x140826202: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2909;

    // 0x140826228: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x140826277: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082627e: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x140826293: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140826299: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3249;

    // 0x1408262b6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7dd078fe6ba1d5e0;

    // 0x1408262eb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x63;
    *(uint8_t*)0x7fff001fed3e = 0x56;
    *(uint8_t*)0x7fff001fed3d = 0xb7;
    *(uint8_t*)0x7fff001fed3c = 0xa0;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0xd3;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v3333;

    // 0x1408262f7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t594;
    *(uint8_t*)0x7fff001fed8e = t595;
    *(uint8_t*)0x7fff001fed8d = t596;
    *(uint8_t*)0x7fff001fed8c = t597;
    *(uint8_t*)0x7fff001fed8b = t598;
    *(uint8_t*)0x7fff001fed8a = t599;
    *(uint8_t*)0x7fff001fed89 = t600;
    *(uint64_t*)0x7fff001fed88 = v3346;

    // 0x140826303: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t601;
    *(uint8_t*)0x7fff001fedd6 = t602;
    *(uint8_t*)0x7fff001fedd5 = t603;
    *(uint8_t*)0x7fff001fedd4 = t604;
    *(uint8_t*)0x7fff001fedd3 = t605;
    *(uint8_t*)0x7fff001fedd2 = t606;
    *(uint8_t*)0x7fff001fedd1 = t607;
    *(uint64_t*)0x7fff001fedd0 = v3359;

    // 0x14082630f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t608;
    *(uint8_t*)0x7fff001fee26 = t609;
    *(uint8_t*)0x7fff001fee25 = t610;
    *(uint8_t*)0x7fff001fee24 = t611;
    *(uint8_t*)0x7fff001fee23 = t612;
    *(uint8_t*)0x7fff001fee22 = t613;
    *(uint8_t*)0x7fff001fee21 = t614;
    *(uint64_t*)0x7fff001fee20 = v3372;

    // 0x14082631b: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3385;

    // 0x14082632a: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t615;
    *(uint8_t*)0x7fff001fecb6 = t616;
    *(uint8_t*)0x7fff001fecb5 = t617;
    *(uint8_t*)0x7fff001fecb4 = t618;
    *(uint8_t*)0x7fff001fecb3 = t619;
    *(uint8_t*)0x7fff001fecb2 = t620;
    *(uint8_t*)0x7fff001fecb1 = t621;
    *(uint64_t*)0x7fff001fecb0 = v3398;

    // 0x140826339: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3411;

    // 0x140826348: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint8_t*)0x7fff001fed83 = t626;
    *(uint8_t*)0x7fff001fed82 = t627;
    *(uint8_t*)0x7fff001fed81 = t628;
    *(uint64_t*)0x7fff001fed80 = v3424;

    // 0x140826357: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3437;

    // 0x140826366: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t629;
    *(uint8_t*)0x7fff001fec9e = t630;
    *(uint8_t*)0x7fff001fec9d = t631;
    *(uint8_t*)0x7fff001fec9c = t632;
    *(uint8_t*)0x7fff001fec9b = t633;
    *(uint8_t*)0x7fff001fec9a = t634;
    *(uint8_t*)0x7fff001fec99 = t635;
    *(uint64_t*)0x7fff001fec98 = v3450;

    // 0x140826375: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t636;
    *(uint8_t*)0x7fff001fec86 = t637;
    *(uint8_t*)0x7fff001fec85 = t638;
    *(uint8_t*)0x7fff001fec84 = t639;
    *(uint8_t*)0x7fff001fec83 = t640;
    *(uint8_t*)0x7fff001fec82 = t641;
    *(uint8_t*)0x7fff001fec81 = t642;
    *(uint64_t*)0x7fff001fec80 = v3463;

    // 0x140826384: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t643;
    *(uint8_t*)0x7fff001fed46 = t644;
    *(uint8_t*)0x7fff001fed45 = t645;
    *(uint8_t*)0x7fff001fed44 = t646;
    *(uint8_t*)0x7fff001fed43 = t647;
    *(uint8_t*)0x7fff001fed42 = t648;
    *(uint8_t*)0x7fff001fed41 = t649;
    *(uint64_t*)0x7fff001fed40 = v3476;

    // 0x14082639b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x18;
    *(uint8_t*)0x7fff001fed9b = 0x3e;
    *(uint8_t*)0x7fff001fed9a = 0x5f;
    *(uint8_t*)0x7fff001fed99 = 0xae;
    *(uint64_t*)0x7fff001fed98 = v3271;

    // 0x1408263c3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t650;
    *(uint8_t*)0x7fff001fecae = t651;
    *(uint8_t*)0x7fff001fecad = t652;
    *(uint8_t*)0x7fff001fecac = t653;
    *(uint8_t*)0x7fff001fecab = t654;
    *(uint8_t*)0x7fff001fecaa = t655;
    *(uint8_t*)0x7fff001feca9 = t656;
    *(uint64_t*)0x7fff001feca8 = v3525;

    // 0x1408263d5: movsxd r14, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x1408263d8: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1408263e5: and r12d, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x140826415: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t659;
    *(uint8_t*)0x7fff001fecc6 = t660;
    *(uint8_t*)0x7fff001fecc5 = t661;
    *(uint8_t*)0x7fff001fecc4 = t662;
    *(uint8_t*)0x7fff001fecc3 = t663;
    *(uint8_t*)0x7fff001fecc2 = t664;
    *(uint8_t*)0x7fff001fecc1 = t665;
    *(uint64_t*)0x7fff001fecc0 = v3562;

    // 0x14082641c: shr r11d, 0x15
    *(bytes<0>*)<sym> = t666;

    // 0x140826427: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14082642f: cmp r12d, eax
    *(bytes<0>*)<sym> = v3585;

    // 0x140826437: sub r11d, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x14082643a: shr r11d, 0xa
    *(bytes<0>*)<sym> = t668;

    // 0x14082643e: and r11d, 1
    *(bytes<0>*)<sym> = t669;

    // 0x140826448: shr eax, 0x1f
    *(bytes<0>*)<sym> = t670;

    // 0x14082644d: xor eax, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x140826450: and eax, edi
    *(bytes<0>*)<sym> = t672;

    // 0x140826452: xor eax, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x14082647d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t674;
    *(uint8_t*)0x7fff001fedf6 = t675;
    *(uint8_t*)0x7fff001fedf5 = t676;
    *(uint8_t*)0x7fff001fedf4 = t677;
    *(uint8_t*)0x7fff001fedf3 = t678;
    *(uint8_t*)0x7fff001fedf2 = t679;
    *(uint8_t*)0x7fff001fedf1 = t680;
    *(uint64_t*)0x7fff001fedf0 = v3770;

    // 0x140826484: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t681;
    *(uint8_t*)0x7fff001fee2f = t681;

    // 0x140826490: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3858;

    // 0x140826496: movzx eax, al
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x140826499: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t683;
    *(uint8_t*)0x7fff001feda6 = t684;
    *(uint8_t*)0x7fff001feda5 = t685;
    *(uint8_t*)0x7fff001feda4 = t686;
    *(uint8_t*)0x7fff001feda3 = t687;
    *(uint8_t*)0x7fff001feda2 = t688;
    *(uint8_t*)0x7fff001feda1 = t689;
    *(uint64_t*)0x7fff001feda0 = v3880;

    // 0x1408264a0: and eax, 1
    *(bytes<0>*)<sym> = t690;

    // 0x1408264c6: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v3943;

    // 0x140826527: add ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x140826535: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3290;

    // 0x140826554: cmp r12, r13
    *(bytes<0>*)<sym> = t692;

    // 0x14082655f: cmp r11, r13
    *(bytes<0>*)<sym> = t693;

    // 0x140826562: adc r10d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x140826596: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4137;

    // 0x1408265a0: cmp rcx, r9
    *(bytes<0>*)<sym> = v4245;

    // 0x1408265a6: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1408266d7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4666;

    // 0x1408266e5: movzx edi, al
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x1408266ec: and edi, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x1408266fe: and r13d, 1
    *(bytes<0>*)<sym> = t690;

    // 0x140826702: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t698;
    *(uint8_t*)0x7fff001feda6 = t699;
    *(uint8_t*)0x7fff001feda5 = t700;
    *(uint8_t*)0x7fff001feda4 = t701;
    *(uint8_t*)0x7fff001feda3 = t702;
    *(uint8_t*)0x7fff001feda2 = t703;
    *(uint8_t*)0x7fff001feda1 = t704;
    *(uint64_t*)0x7fff001feda0 = v4727;

    // 0x14082670d: and r13d, eax
    *(bytes<0>*)<sym> = t705;

    // 0x140826710: and r11d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x140826718: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4765;

    // 0x14082671c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t707;
    *(uint8_t*)0x7fff001fedf6 = t708;
    *(uint8_t*)0x7fff001fedf5 = t709;
    *(uint8_t*)0x7fff001fedf4 = t710;
    *(uint8_t*)0x7fff001fedf3 = t711;
    *(uint8_t*)0x7fff001fedf2 = t712;
    *(uint8_t*)0x7fff001fedf1 = t713;
    *(uint64_t*)0x7fff001fedf0 = v4756;

    // 0x140826793: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t714;
    *(uint8_t*)0x7fff001fee16 = t715;
    *(uint8_t*)0x7fff001fee15 = t716;
    *(uint8_t*)0x7fff001fee14 = t717;
    *(uint8_t*)0x7fff001fee13 = t718;
    *(uint8_t*)0x7fff001fee12 = t719;
    *(uint8_t*)0x7fff001fee11 = t720;
    *(uint64_t*)0x7fff001fee10 = v4165;

    // 0x1408267b6: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4957;

    // 0x140826816: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082681f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140826831: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x1;
    *(uint8_t*)0x7fff001fecee = 0x52;
    *(uint8_t*)0x7fff001feced = 0xab;
    *(uint8_t*)0x7fff001fecec = 0xe7;
    *(uint8_t*)0x7fff001feceb = 0x9d;
    *(uint8_t*)0x7fff001fecea = 0xb8;
    *(uint8_t*)0x7fff001fece9 = 0xe8;
    *(uint64_t*)0x7fff001fece8 = v5135;

    // 0x14082683b: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4156;

    // 0x140826868: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t721;
    *(uint8_t*)0x7fff001fecbe = t722;
    *(uint8_t*)0x7fff001fecbd = t723;
    *(uint8_t*)0x7fff001fecbc = t724;
    *(uint8_t*)0x7fff001fecbb = t725;
    *(uint8_t*)0x7fff001fecba = t726;
    *(uint8_t*)0x7fff001fecb9 = t727;
    *(uint64_t*)0x7fff001fecb8 = v5206;

    // 0x14082689d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1408268a0: adc eax, r8d
    *(bytes<0>*)<sym> = t729;

    // 0x1408268d3: mov qword ptr [r15 + rdi], rcx
    *(uint8_t*)0x7fff001fed37 = t730;
    *(uint8_t*)0x7fff001fed36 = t731;
    *(uint8_t*)0x7fff001fed35 = t732;
    *(uint8_t*)0x7fff001fed34 = t733;
    *(uint8_t*)0x7fff001fed33 = t734;
    *(uint8_t*)0x7fff001fed32 = t735;
    *(uint8_t*)0x7fff001fed31 = t736;
    *(uint64_t*)0x7fff001fed30 = v5332;

    // 0x140826951: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t737;
    *(uint8_t*)0x7fff001fecce = t738;
    *(uint8_t*)0x7fff001feccd = t739;
    *(uint8_t*)0x7fff001feccc = t740;
    *(uint8_t*)0x7fff001feccb = t741;
    *(uint8_t*)0x7fff001fecca = t742;
    *(uint8_t*)0x7fff001fecc9 = t743;
    *(uint64_t*)0x7fff001fecc8 = v5464;

    // 0x14082696b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t744;
    *(uint8_t*)0x7fff001fedb6 = t745;
    *(uint8_t*)0x7fff001fedb5 = t746;
    *(uint8_t*)0x7fff001fedb4 = t747;
    *(uint8_t*)0x7fff001fedb3 = t748;
    *(uint8_t*)0x7fff001fedb2 = t749;
    *(uint8_t*)0x7fff001fedb1 = t750;
    *(uint64_t*)0x7fff001fedb0 = v5508;

    // 0x140826998: mov qword ptr [r12 + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v5194;

    // 0x1408269b3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t751;
    *(uint8_t*)0x7fff001fed96 = t752;
    *(uint8_t*)0x7fff001fed95 = t753;
    *(uint8_t*)0x7fff001fed94 = t754;
    *(uint8_t*)0x7fff001fed93 = t755;
    *(uint8_t*)0x7fff001fed92 = t756;
    *(uint8_t*)0x7fff001fed91 = t757;
    *(uint64_t*)0x7fff001fed90 = v5599;

    // 0x1408269c2: and ecx, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x1408269c7: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = t759;
    *(uint8_t*)0x7fff001fed5a = t760;
    *(uint8_t*)0x7fff001fed59 = t761;
    *(uint8_t*)0x7fff001fed58 = t762;
    *(uint32_t*)0x7fff001fed58 = v5621;

    // 0x140826a07: cmp rdi, rax
    *(bytes<0>*)<sym> = t763;

    // 0x140826a0d: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t764;
    *(uint32_t*)0x7fff001fedc4 = t765;

    // 0x140826a13: mov edi, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x140826a15: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t767;
    *(uint32_t*)0x7fff001fed5c = t766;

    // 0x140826a4e: and eax, edi
    *(bytes<0>*)<sym> = t768;

    // 0x140826a57: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t769;
    *(uint8_t*)0x7fff001fee06 = t770;
    *(uint8_t*)0x7fff001fee05 = t771;
    *(uint8_t*)0x7fff001fee04 = t772;
    *(uint8_t*)0x7fff001fee03 = t773;
    *(uint8_t*)0x7fff001fee02 = t774;
    *(uint8_t*)0x7fff001fee01 = t775;
    *(uint64_t*)0x7fff001fee00 = v5800;

    // 0x140826a61: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xcf;
    *(uint8_t*)0x7fff001fecde = 0x6d;
    *(uint8_t*)0x7fff001fecdd = 0x75;
    *(uint8_t*)0x7fff001fecdc = 0x45;
    *(uint8_t*)0x7fff001fecdb = 0x3;
    *(uint8_t*)0x7fff001fecda = 0xa3;
    *(uint8_t*)0x7fff001fecd9 = 0xe5;
    *(uint64_t*)0x7fff001fecd8 = v5790;

    // 0x140826a88: and eax, edx
    *(bytes<0>*)<sym> = t776;

    // 0x140826a8d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t777;
    *(uint8_t*)0x7fff001fed7e = t778;
    *(uint8_t*)0x7fff001fed7d = t779;
    *(uint8_t*)0x7fff001fed7c = t780;
    *(uint8_t*)0x7fff001fed7b = t781;
    *(uint8_t*)0x7fff001fed7a = t782;
    *(uint8_t*)0x7fff001fed79 = t783;
    *(uint64_t*)0x7fff001fed78 = v5870;

    // 0x140826aaa: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t784;
    *(uint8_t*)0x7fff001fecd6 = t785;
    *(uint8_t*)0x7fff001fecd5 = t786;
    *(uint8_t*)0x7fff001fecd4 = t787;
    *(uint8_t*)0x7fff001fecd3 = t788;
    *(uint8_t*)0x7fff001fecd2 = t789;
    *(uint8_t*)0x7fff001fecd1 = t790;
    *(uint64_t*)0x7fff001fecd0 = v5900;

    // 0x140826ab1: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t791;
    *(uint8_t*)0x7fff001fed1e = t792;
    *(uint8_t*)0x7fff001fed1d = t793;
    *(uint8_t*)0x7fff001fed1c = t794;
    *(uint8_t*)0x7fff001fed1b = t795;
    *(uint8_t*)0x7fff001fed1a = t796;
    *(uint8_t*)0x7fff001fed19 = t797;
    *(uint64_t*)0x7fff001fed18 = v5807;

    // 0x140826ab8: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t798;
    *(uint8_t*)0x7fff001fed16 = t799;
    *(uint8_t*)0x7fff001fed15 = t800;
    *(uint8_t*)0x7fff001fed14 = t801;
    *(uint8_t*)0x7fff001fed13 = t802;
    *(uint8_t*)0x7fff001fed12 = t803;
    *(uint8_t*)0x7fff001fed11 = t804;
    *(uint64_t*)0x7fff001fed10 = v5865;

    // 0x140826ae6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t805;
    *(uint8_t*)0x7fff001fed26 = t806;
    *(uint8_t*)0x7fff001fed25 = t807;
    *(uint8_t*)0x7fff001fed24 = t808;
    *(uint8_t*)0x7fff001fed23 = t809;
    *(uint8_t*)0x7fff001fed22 = t810;
    *(uint8_t*)0x7fff001fed21 = t811;
    *(uint64_t*)0x7fff001fed20 = v5961;

    // 0x140826baf: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t812;
    *(uint8_t*)0x7fff001fecfe = t813;
    *(uint8_t*)0x7fff001fecfd = t814;
    *(uint8_t*)0x7fff001fecfc = t815;
    *(uint8_t*)0x7fff001fecfb = t816;
    *(uint8_t*)0x7fff001fecfa = t817;
    *(uint8_t*)0x7fff001fecf9 = t818;
    *(uint64_t*)0x7fff001fecf8 = v6202;

    // 0x140826bf6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t819;
    *(uint8_t*)0x7fff001fed06 = t820;
    *(uint8_t*)0x7fff001fed05 = t821;
    *(uint8_t*)0x7fff001fed04 = t822;
    *(uint8_t*)0x7fff001fed03 = t823;
    *(uint8_t*)0x7fff001fed02 = t824;
    *(uint8_t*)0x7fff001fed01 = t825;
    *(uint64_t*)0x7fff001fed00 = v6282;

    // 0x140826c05: and ecx, r8d
    *(bytes<0>*)<sym> = t826;

    // 0x140826c0b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t827;
    *(uint8_t*)0x7fff001fee0e = t828;
    *(uint8_t*)0x7fff001fee0d = t829;
    *(uint8_t*)0x7fff001fee0c = t830;
    *(uint8_t*)0x7fff001fee0b = t831;
    *(uint8_t*)0x7fff001fee0a = t832;
    *(uint8_t*)0x7fff001fee09 = t833;
    *(uint64_t*)0x7fff001fee08 = v6305;

    // 0x140826c3e: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t834;
    *(uint8_t*)0x7fff001fecf6 = t835;
    *(uint8_t*)0x7fff001fecf5 = t836;
    *(uint8_t*)0x7fff001fecf4 = t837;
    *(uint8_t*)0x7fff001fecf3 = t838;
    *(uint8_t*)0x7fff001fecf2 = t839;
    *(uint8_t*)0x7fff001fecf1 = t840;
    *(uint64_t*)0x7fff001fecf0 = v6376;

    // 0x140826c45: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t841;
    *(uint8_t*)0x7fff001fed2e = t842;
    *(uint8_t*)0x7fff001fed2d = t843;
    *(uint8_t*)0x7fff001fed2c = t844;
    *(uint8_t*)0x7fff001fed2b = t845;
    *(uint8_t*)0x7fff001fed2a = t846;
    *(uint8_t*)0x7fff001fed29 = t847;
    *(uint64_t*)0x7fff001fed28 = v6193;

    // 0x140826c8b: and eax, r12d
    *(bytes<0>*)<sym> = t848;

    // 0x140826c98: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t849;
    *(uint8_t*)0x7fff001fee26 = t850;
    *(uint8_t*)0x7fff001fee25 = t851;
    *(uint8_t*)0x7fff001fee24 = t852;
    *(uint8_t*)0x7fff001fee23 = t853;
    *(uint8_t*)0x7fff001fee22 = t854;
    *(uint8_t*)0x7fff001fee21 = t855;
    *(uint64_t*)0x7fff001fee20 = v6486;

    // 0x140826caa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6526;

    // 0x140826dd8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6905;

    // 0x140826e12: and r15d, r12d
    *(bytes<0>*)<sym> = t856;

    // 0x140826e1f: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t857;
    *(uint8_t*)0x7fff001fed0e = t858;
    *(uint8_t*)0x7fff001fed0d = t859;
    *(uint8_t*)0x7fff001fed0c = t860;
    *(uint8_t*)0x7fff001fed0b = t861;
    *(uint8_t*)0x7fff001fed0a = t862;
    *(uint8_t*)0x7fff001fed09 = t863;
    *(uint64_t*)0x7fff001fed08 = v7010;

    // 0x140826e68: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t864;
    *(uint8_t*)0x7fff001fedde = t865;
    *(uint8_t*)0x7fff001feddd = t866;
    *(uint8_t*)0x7fff001feddc = t867;
    *(uint8_t*)0x7fff001feddb = t868;
    *(uint8_t*)0x7fff001fedda = t869;
    *(uint8_t*)0x7fff001fedd9 = t870;
    *(uint64_t*)0x7fff001fedd8 = v7116;

    // 0x140826e97: mov dword ptr [rbp - 0xa0], r9d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t871;

    // 0x140826ea5: mov ecx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t765;

    // 0x140826eaa: or eax, r9d
    *(bytes<0>*)<sym> = t872;

    // 0x140826eb3: or edx, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x140826eb5: or edx, r9d
    *(bytes<0>*)<sym> = t874;

    // 0x140826eb8: and edx, eax
    *(bytes<0>*)<sym> = t875;

    // 0x140826ebe: or edx, r12d
    *(bytes<0>*)<sym> = t876;

    // 0x140826ec1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t877;
    *(uint8_t*)0x7fff001fedb6 = t878;
    *(uint8_t*)0x7fff001fedb5 = t879;
    *(uint8_t*)0x7fff001fedb4 = t880;
    *(uint8_t*)0x7fff001fedb3 = t881;
    *(uint8_t*)0x7fff001fedb2 = t882;
    *(uint8_t*)0x7fff001fedb1 = t883;
    *(uint64_t*)0x7fff001fedb0 = v7223;

    // 0x140826f7e: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t884;
    *(uint8_t*)0x7fff001fed86 = t885;
    *(uint8_t*)0x7fff001fed85 = t886;
    *(uint8_t*)0x7fff001fed84 = t887;
    *(uint8_t*)0x7fff001fed83 = t888;
    *(uint8_t*)0x7fff001fed82 = t889;
    *(uint8_t*)0x7fff001fed81 = t890;
    *(uint64_t*)0x7fff001fed80 = v7484;

    // 0x140826f96: or eax, r9d
    *(bytes<0>*)<sym> = t891;

    // 0x140826fad: and r13d, edx
    *(bytes<0>*)<sym> = t892;

    // 0x140826fb0: or r13d, eax
    *(bytes<0>*)<sym> = t893;

    // 0x140826fd6: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140826fdc: or edi, edx
    *(bytes<0>*)<sym> = t894;

    // 0x140826fde: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1f = t895;
    *(uint8_t*)0x7fff001fee1e = t896;
    *(uint8_t*)0x7fff001fee1d = t897;
    *(uint8_t*)0x7fff001fee1c = t898;
    *(uint32_t*)0x7fff001fee1c = v7583;

    // 0x140826fe1: and r13d, edi
    *(bytes<0>*)<sym> = t899;

    // 0x140826fe7: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t900;
    *(uint8_t*)0x7fff001fedfe = t901;
    *(uint8_t*)0x7fff001fedfd = t902;
    *(uint8_t*)0x7fff001fedfc = t903;
    *(uint8_t*)0x7fff001fedfb = t904;
    *(uint8_t*)0x7fff001fedfa = t905;
    *(uint8_t*)0x7fff001fedf9 = t906;
    *(uint64_t*)0x7fff001fedf8 = v7606;

    // 0x140827024: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t907;
    *(uint8_t*)0x7fff001fedd6 = t908;
    *(uint8_t*)0x7fff001fedd5 = t909;
    *(uint8_t*)0x7fff001fedd4 = t910;
    *(uint8_t*)0x7fff001fedd3 = t911;
    *(uint8_t*)0x7fff001fedd2 = t912;
    *(uint8_t*)0x7fff001fedd1 = t913;
    *(uint64_t*)0x7fff001fedd0 = v7692;

    // 0x140827044: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t914;
    *(uint8_t*)0x7fff001fedae = t915;
    *(uint8_t*)0x7fff001fedad = t916;
    *(uint8_t*)0x7fff001fedac = t917;
    *(uint8_t*)0x7fff001fedab = t918;
    *(uint8_t*)0x7fff001fedaa = t919;
    *(uint8_t*)0x7fff001feda9 = t920;
    *(uint64_t*)0x7fff001feda8 = v7723;

    // 0x14082705e: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t921;

    // 0x140827061: add edi, 0x5f0ff3bc
    *(bytes<0>*)<sym> = t922;

    // 0x140827264: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t923;
    *(uint8_t*)0x7fff001fed56 = t924;
    *(uint8_t*)0x7fff001fed55 = t925;
    *(uint8_t*)0x7fff001fed54 = t926;
    *(uint8_t*)0x7fff001fed53 = t927;
    *(uint8_t*)0x7fff001fed52 = t928;
    *(uint8_t*)0x7fff001fed51 = t929;
    *(uint64_t*)0x7fff001fed50 = v8209;

    // 0x140827271: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t930;
    *(uint8_t*)0x7fff001fedfe = t931;
    *(uint8_t*)0x7fff001fedfd = t932;
    *(uint8_t*)0x7fff001fedfc = t933;
    *(uint8_t*)0x7fff001fedfb = t934;
    *(uint8_t*)0x7fff001fedfa = t935;
    *(uint8_t*)0x7fff001fedf9 = t936;
    *(uint64_t*)0x7fff001fedf8 = v8471;

    // 0x14082727c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8493;

    // 0x1408273c4: movzx eax, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t937;

    // 0x1408273c8: or eax, ecx
    *(bytes<0>*)<sym> = t938;

    // 0x1408273ca: mov edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t871;

    // 0x1408273d0: or edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t939;

    // 0x1408273d3: or edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t940;

    // 0x1408273d9: and eax, edi
    *(bytes<0>*)<sym> = t941;

    // 0x1408273db: and eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t942;

    // 0x140827401: or eax, r9d
    *(bytes<0>*)<sym> = t943;

    // 0x140827426: or r8d, edi
    *(bytes<0>*)<sym> = t944;

    // 0x140827444: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t945;
    *(uint8_t*)0x7fff001fee46 = t946;
    *(uint8_t*)0x7fff001fee45 = t947;
    *(uint8_t*)0x7fff001fee44 = t948;
    *(uint8_t*)0x7fff001fee43 = t949;
    *(uint8_t*)0x7fff001fee42 = t950;
    *(uint8_t*)0x7fff001fee41 = t951;
    *(uint64_t*)0x7fff001fee40 = v9088;

    // 0x14082744e: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t952;
    *(uint8_t*)0x7fff001fee4e = t953;
    *(uint8_t*)0x7fff001fee4d = t954;
    *(uint8_t*)0x7fff001fee4c = t955;
    *(uint8_t*)0x7fff001fee4b = t956;
    *(uint8_t*)0x7fff001fee4a = t957;
    *(uint8_t*)0x7fff001fee49 = t958;
    *(uint64_t*)0x7fff001fee48 = v9101;

    // 0x140827456: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t959;
    *(uint8_t*)0x7fff001fee76 = t960;
    *(uint8_t*)0x7fff001fee75 = t961;
    *(uint8_t*)0x7fff001fee74 = t962;
    *(uint8_t*)0x7fff001fee73 = t963;
    *(uint8_t*)0x7fff001fee72 = t964;
    *(uint8_t*)0x7fff001fee71 = t965;
    *(uint64_t*)0x7fff001fee70 = v9114;

    // 0x140827461: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t966;
    *(uint8_t*)0x7fff001fee96 = t967;
    *(uint8_t*)0x7fff001fee95 = t968;
    *(uint8_t*)0x7fff001fee94 = t969;
    *(uint8_t*)0x7fff001fee93 = t970;
    *(uint8_t*)0x7fff001fee92 = t971;
    *(uint8_t*)0x7fff001fee91 = t972;
    *(uint64_t*)0x7fff001fee90 = v9127;

    // 0x140827465: mov qword ptr [r11 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t973;
    *(uint8_t*)0x7fff001fef2e = t974;
    *(uint8_t*)0x7fff001fef2d = t975;
    *(uint8_t*)0x7fff001fef2c = t976;
    *(uint8_t*)0x7fff001fef2b = t977;
    *(uint8_t*)0x7fff001fef2a = t978;
    *(uint8_t*)0x7fff001fef29 = t979;
    *(uint64_t*)0x7fff001fef28 = v8215;

    // 0x14082746c: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t980;
    *(uint8_t*)0x7fff001fef36 = t981;
    *(uint8_t*)0x7fff001fef35 = t982;
    *(uint8_t*)0x7fff001fef34 = t983;
    *(uint8_t*)0x7fff001fef33 = t984;
    *(uint8_t*)0x7fff001fef32 = t985;
    *(uint8_t*)0x7fff001fef31 = t986;
    *(uint64_t*)0x7fff001fef30 = v8311;

    // 0x14082747a: mov qword ptr [r11 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9162;

    // 0x140827481: mov qword ptr [r11 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t987;
    *(uint8_t*)0x7fff001fef66 = t988;
    *(uint8_t*)0x7fff001fef65 = t989;
    *(uint8_t*)0x7fff001fef64 = t990;
    *(uint8_t*)0x7fff001fef63 = t991;
    *(uint8_t*)0x7fff001fef62 = t992;
    *(uint8_t*)0x7fff001fef61 = t993;
    *(uint64_t*)0x7fff001fef60 = v8524;

    // 0x140827488: mov qword ptr [r11 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = t994;
    *(uint8_t*)0x7fff001fef6e = t995;
    *(uint8_t*)0x7fff001fef6d = t996;
    *(uint8_t*)0x7fff001fef6c = t997;
    *(uint8_t*)0x7fff001fef6b = t998;
    *(uint8_t*)0x7fff001fef6a = t999;
    *(uint8_t*)0x7fff001fef69 = t1000;
    *(uint64_t*)0x7fff001fef68 = v8917;

    // 0x14082748f: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1001;
    *(uint8_t*)0x7fff001fef9e = t1002;
    *(uint8_t*)0x7fff001fef9d = t1003;
    *(uint8_t*)0x7fff001fef9c = t1004;
    *(uint8_t*)0x7fff001fef9b = t1005;
    *(uint8_t*)0x7fff001fef9a = t1006;
    *(uint8_t*)0x7fff001fef99 = t1007;
    *(uint64_t*)0x7fff001fef98 = v9052;

    // 0x140827499: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1008;

    // 0x14082749c: and eax, edi
    *(bytes<0>*)<sym> = t1009;

    // 0x1408274a4: and eax, r8d
    *(bytes<0>*)<sym> = t1010;

    // 0x1408274a7: or eax, r9d
    *(bytes<0>*)<sym> = t1011;

    // 0x1408274f0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1012;
    *(uint8_t*)0x7fff001fefb6 = t1013;
    *(uint8_t*)0x7fff001fefb5 = t1014;
    *(uint8_t*)0x7fff001fefb4 = t1015;
    *(uint8_t*)0x7fff001fefb3 = t1016;
    *(uint8_t*)0x7fff001fefb2 = t1017;
    *(uint8_t*)0x7fff001fefb1 = t1018;
    *(uint64_t*)0x7fff001fefb0 = v9295;

    // 0x140827617: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1019;
    *(uint8_t*)0x7fff001fefde = t1020;
    *(uint8_t*)0x7fff001fefdd = t1021;
    *(uint8_t*)0x7fff001fefdc = t1022;
    *(uint8_t*)0x7fff001fefdb = t1023;
    *(uint8_t*)0x7fff001fefda = t1024;
    *(uint8_t*)0x7fff001fefd9 = t1025;
    *(uint64_t*)0x7fff001fefd8 = v9664;

    // 0x14082765a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1026;
    *(uint8_t*)0x7fff001fefe6 = t1027;
    *(uint8_t*)0x7fff001fefe5 = t1028;
    *(uint8_t*)0x7fff001fefe4 = t1029;
    *(uint8_t*)0x7fff001fefe3 = t1030;
    *(uint8_t*)0x7fff001fefe2 = t1031;
    *(uint8_t*)0x7fff001fefe1 = t1032;
    *(uint64_t*)0x7fff001fefe0 = v9738;

    // 0x14041b68d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x14041b692;

    // 0x14041b69a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14041b69e;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1033;
    *(uint8_t*)0x152abe79db8e8ba = t1033;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1034;
    *(uint8_t*)0x152abe79db8e8ba = t1034;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1035;
    *(uint8_t*)0x152abe79db8e8ba = t1035;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1036;
    *(uint8_t*)0x152abe79db8e8ba = t1036;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1037;
    *(uint8_t*)0x152abe79db8e8ba = t1037;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1038;
    *(uint8_t*)0x152abe79db8e8ba = t1038;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1039;
    *(uint8_t*)0x152abe79db8e8ba = t1039;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1040;
    *(uint8_t*)0x152abe79db8e8ba = t1040;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1041;
    *(uint8_t*)0x152abe79db8e8ba = t1041;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1042;
    *(uint8_t*)0x152abe79db8e8ba = t1042;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1043;
    *(uint8_t*)0x152abe79db8e8ba = t1043;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1044;
    *(uint8_t*)0x152abe79db8e8ba = t1044;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1045;
    *(uint8_t*)0x152abe79db8e8ba = t1045;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1046;
    *(uint8_t*)0x152abe79db8e8ba = t1046;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1047;
    *(uint8_t*)0x152abe79db8e8ba = t1047;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1048;
    *(uint8_t*)0x152abe79db8e8ba = t1048;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1049;
    *(uint8_t*)0x152abe79db8e8ba = t1049;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1050;
    *(uint8_t*)0x152abe79db8e8ba = t1050;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1051;
    *(uint8_t*)0x152abe79db8e8ba = t1051;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1052;
    *(uint8_t*)0x152abe79db8e8ba = t1052;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1053;
    *(uint8_t*)0x152abe79db8e8ba = t1053;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1054;
    *(uint8_t*)0x152abe79db8e8ba = t1054;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1055;
    *(uint8_t*)0x152abe79db8e8ba = t1055;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1056;
    *(uint8_t*)0x152abe79db8e8ba = t1056;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1057;
    *(uint8_t*)0x152abe79db8e8ba = t1057;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1058;
    *(uint8_t*)0x152abe79db8e8ba = t1058;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1059;
    *(uint8_t*)0x152abe79db8e8ba = t1059;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1060;
    *(uint8_t*)0x152abe79db8e8ba = t1060;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1061;
    *(uint8_t*)0x152abe79db8e8ba = t1061;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1062;
    *(uint8_t*)0x152abe79db8e8ba = t1062;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1063;
    *(uint8_t*)0x152abe79db8e8ba = t1063;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1064;
    *(uint8_t*)0x152abe79db8e8ba = t1064;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1065;
    *(uint8_t*)0x152abe79db8e8ba = t1065;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1066;
    *(uint8_t*)0x152abe79db8e8ba = t1066;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1067;
    *(uint8_t*)0x152abe79db8e8ba = t1067;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1068;
    *(uint8_t*)0x152abe79db8e8ba = t1068;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1069;
    *(uint8_t*)0x152abe79db8e8ba = t1069;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1070;
    *(uint8_t*)0x152abe79db8e8ba = t1070;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1071;
    *(uint8_t*)0x152abe79db8e8ba = t1071;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1072;
    *(uint8_t*)0x152abe79db8e8ba = t1072;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t1073;
    *(uint8_t*)0x152abe79db8e8ba = t1073;
```
