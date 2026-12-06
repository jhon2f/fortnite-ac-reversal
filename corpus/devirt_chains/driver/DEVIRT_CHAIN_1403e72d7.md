# Devirtualized pseudocode — chain driver_1403e72d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e72d7` |
| seed | `0x33ab56ced101613c` |
| insns_emulated | `3895` |
| expected_insns | `1271` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1220 |
| raw mem_writes | 6527 |
| stmts after lifting | 2781 |
| constant-only writes before fold | 1162 |
| constant-only writes after fold  | 1162 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 622 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259ce
```

## CSE common sub-expressions

```
    t1 = (v2980 ^ v2978)
    t2 = (v2982 * v2978)
    t3 = (v2993 >> 0x3c)
    t4 = (v3002 >> 0x20)
    t5 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
    t6 = (v3020 ^ v3018)
    t7 = (v3022 * v3018)
    t8 = (v3033 >> 0x3c)
    t9 = (v3042 >> 0x20)
   t10 = (v3044 >> (zext<64>(extract<7:0>(v3035)) & 0x3f))
   t11 = (v3011 ^ v2989)
   t12 = (v3058 * v2978)
   t13 = (v3051 ^ v3029)
   t14 = (v3069 * v3018)
   t15 = (v3076 ^ v3065)
   t16 = (v3087 + v3080)
   t17 = (v3110 ^ v3108)
   t18 = (v3112 * v3108)
   t19 = (v3123 >> 0x3c)
   t20 = (v3132 >> 0x20)
   t21 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t22 = (v3141 ^ v3119)
   t23 = (v3148 * v3108)
   t24 = (v3155 ^ v3065)
   t25 = (v3166 ^ v3159)
   t26 = (v3177 ^ v3175)
   t27 = (v3190 * v3175)
   t28 = (v3201 >> 0x3c)
   t29 = (v3210 >> 0x20)
   t30 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t31 = (v3219 ^ v3197)
   t32 = (v3226 * v3175)
   t33 = (v3233 ^ v3065)
   t34 = (v3244 ^ v3237)
   t35 = (v3246 | v3168)
   t36 = concat(0x0, ((v3265 == 1) ? 0x1 : 0x0))
   t37 = (v3271 ^ v3269)
   t38 = (v3273 * v3269)
   t39 = (v3284 >> 0x3c)
   t40 = (v3293 >> 0x20)
   t41 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t42 = (v3302 ^ v3280)
   t43 = (v3309 * v3269)
   t44 = (v3316 ^ v3065)
   t45 = concat(0x0, ((v3342 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3764)
   t47 = (v3765 * v3089)
   t48 = (v3911 ^ v3907)
   t49 = (v3913 * v3907)
   t50 = (v3924 >> 0x3c)
   t51 = (v3933 >> 0x20)
   t52 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t53 = (v3951 ^ v3949)
   t54 = (v3953 * v3949)
   t55 = (v3964 >> 0x3c)
   t56 = (v3973 >> 0x20)
   t57 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t58 = (v3942 ^ v3920)
   t59 = (v3989 * v3907)
   t60 = (v3982 ^ v3960)
   t61 = (v4000 * v3949)
   t62 = (v3996 ^ v4007)
   t63 = (v4018 ^ v4011)
   t64 = (v4042 ^ v4040)
   t65 = (v4044 * v4040)
   t66 = (v4055 >> 0x3c)
   t67 = (v4064 >> 0x20)
   t68 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t69 = (v4073 ^ v4051)
   t70 = (v4080 * v4040)
   t71 = (v4087 ^ v4007)
   t72 = (v4109 ^ v4091)
   t73 = (v4111 | v4027)
   t74 = concat(0x0, ((v4183 == 1) ? 0x1 : 0x0))
   t75 = (v3909 ^ v4187)
   t76 = (v4189 * v4187)
   t77 = (v4200 >> 0x3c)
   t78 = (v4209 >> 0x20)
   t79 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t80 = (v4218 ^ v4196)
   t81 = (v4240 * v4187)
   t82 = (v4247 ^ v4007)
   t83 = (v4258 ^ v4251)
   t84 = concat(0x0, ((v4265 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4282)
   t86 = (v3899 * v4283)
   t87 = (v4311 + v4319)
   t88 = (v4729 * v4755)
   t89 = (v4747 + v4757)
   t90 = (v4816 * v4755)
   t91 = (v4830 + v4824)
   t92 = (v4838 + 0xffffffffffffffa0)
   t93 = (v4896 - v4594)
   t94 = (v4594 + v4828)
   t95 = (v4908 - v4951)
   t96 = (v4951 + v4828)
   t97 = (v4936 + v4971)
   t98 = (v4920 - v4971)
   t99 = (v5073 ^ v5071)
  t100 = (v5075 * v5071)
  t101 = (v5086 >> 0x3c)
  t102 = (v5095 >> 0x20)
  t103 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t104 = (v5104 ^ v5082)
  t105 = (v5134 * v5071)
  t106 = (v5141 ^ v4007)
  t107 = (v5185 - v5187)
  t108 = (v5189 + 0xee927)
  t109 = (v5187 + v5205)
  t110 = (v5152 - v5209)
  t111 = (v5223 ^ v5219)
  t112 = (v5225 * v5219)
  t113 = (v5236 >> 0x3c)
  t114 = (v5245 >> 0x20)
  t115 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
  t116 = (v5261 + v5211)
  t117 = (v5254 ^ v5232)
  t118 = (v5273 * v5219)
  t119 = (v5286 ^ v5284)
  t120 = (v5288 * v5284)
  t121 = (v5299 >> 0x3c)
  t122 = (v5308 >> 0x20)
  t123 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t124 = (v5317 ^ v5295)
  t125 = (v5324 * v5284)
  t126 = (v5280 ^ v5331)
  t127 = (v5342 ^ v5335)
  t128 = (v5353 ^ v5351)
  t129 = (v5355 * v5351)
  t130 = (v5366 >> 0x3c)
  t131 = (v5375 >> 0x20)
  t132 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t133 = (v5384 ^ v5362)
  t134 = (v5391 * v5351)
  t135 = (v5398 ^ v5331)
  t136 = (v5411 ^ v5409)
  t137 = (v5413 * v5409)
  t138 = (v5424 >> 0x3c)
  t139 = (v5433 >> 0x20)
  t140 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
  t141 = (v5449 ^ v5402)
  t142 = (v5451 | v5344)
  t143 = (v5442 ^ v5420)
  t144 = (v5465 * v5409)
  t145 = (v5472 ^ v5331)
  t146 = (v5483 ^ v5476)
  t147 = zext<?>(v5523)
  t148 = (v5271 * v5524)
  t149 = (v5485 | v5458)
  t150 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v4963), ((v5562 == 0) ? 0x1 : 0x0))
  t152 = zext<?>(v5587)
  t153 = (v5221 ^ v5608)
  t154 = (v5610 * v5608)
  t155 = (v5621 >> 0x3c)
  t156 = (v5630 >> 0x20)
  t157 = (v5632 >> (zext<64>(extract<7:0>(v5623)) & 0x3f))
  t158 = (v5639 ^ v5617)
  t159 = (v5646 * v5608)
  t160 = (v5653 ^ v5331)
  t161 = (v5209 + v5542)
  t162 = (v5657 - v5664)
  t163 = (v5680 + v5672)
  t164 = (v5682 * v5595)
  t165 = (v5734 - v5664)
  t166 = (v5736 - v5690)
  t167 = (v6140 - v5664)
  t168 = (v6147 - v5690)
  t169 = (v6155 - v5958)
  t170 = (v6171 + v6163)
  t171 = (v6241 - v5664)
  t172 = (v6248 - v5690)
  t173 = (v6271 - v5958)
  t174 = (v6295 + v6287)
  t175 = (v5205 + (v3450 + v3772))
  t176 = (v6305 + v5542)
  t177 = (v6313 + v5690)
  t178 = (v6321 + v5958)
  t179 = (v6345 + v6337)
  t180 = (v6347 + v6355)
  t181 = concat(extract<63:8>(v6355), 0x0)
  t182 = concat(extract<63:8>(v6359), 0x26)
  t183 = zext<?>(v6398)
  t184 = zext<?>(v6407)
  t185 = zext<?>(v6410)
  t186 = (v6411 | v6460)
  t187 = (v6452 * v6469)
  t188 = -(v6476)
  t189 = (v6532 + v6516)
  t190 = zext<?>(v6557)
  t191 = zext<?>(v6560)
  t192 = zext<?>(v6570)
  t193 = zext<?>(v6573)
  t194 = zext<?>(v6581)
  t195 = zext<?>(v6590)
  t196 = zext<?>(v6599)
  t197 = zext<?>(v6607)
  t198 = zext<?>(v6616)
  t199 = zext<?>(v6619)
  t200 = zext<?>(v6628)
  t201 = (v6636 >> 0x17)
  t202 = zext<?>(v6645)
  t203 = zext<?>(v6648)
  t204 = (v6656 >> 0x16)
  t205 = zext<?>(v6665)
  t206 = concat(0x0, (((~(v6682) & ~(v6686)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6698)
  t208 = zext<?>(v6709)
  t209 = zext<?>(v6718)
  t210 = (v6719 << 0x17)
  t211 = (v6629 | v6729)
  t212 = zext<?>(v6743)
  t213 = (v6751 >> 0x2e)
  t214 = (v6760 >> 0x2d)
  t215 = zext<?>(v6769)
  t216 = zext<?>(v6777)
  t217 = zext<?>(v6792)
  t218 = concat(0x0, ((v6798 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v6802)
  t220 = concat(0x0, (((~(v6819) & ~(v6823)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6827)
  t222 = zext<?>(v6835)
  t223 = zext<?>(v6851)
  t224 = zext<?>(v6860)
  t225 = zext<?>(v6869)
  t226 = (v6870 << 0x2e)
  t227 = (v6887 & v6885)
  t228 = (v6889 | v6878)
  t229 = (v6914 - v6896)
  t230 = (v6916 * v6480)
  t231 = (v6928 - v6896)
  t232 = (v6949 - v6924)
  t233 = (v6924 + v6896)
  t234 = (v6967 + v6959)
  t235 = (v6990 - v6448)
  t236 = (v7000 | v6223)
  t237 = (v7039 ^ v7035)
  t238 = (v7041 * v7035)
  t239 = (v7052 >> 0x3c)
  t240 = (v7061 >> 0x20)
  t241 = (v7063 >> (zext<64>(extract<7:0>(v7054)) & 0x3f))
  t242 = (v7077 * v7022)
  t243 = (v7079 + v6448)
  t244 = (v7070 ^ v7048)
  t245 = (v7113 * v7035)
  t246 = (v7126 ^ v7124)
  t247 = (v7128 * v7124)
  t248 = (v7139 >> 0x3c)
  t249 = (v7148 >> 0x20)
  t250 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t251 = (v7157 ^ v7135)
  t252 = (v7164 * v7124)
  t253 = (v7171 ^ v7120)
  t254 = (v7193 ^ v7175)
  t255 = (v7202 + v7195)
  t256 = (v7212 - v7037)
  t257 = (v7214 * v7022)
  t258 = (v7222 + v7037)
  t259 = zext<?>(v7245)
  t260 = zext<?>(v7248)
  t261 = zext<?>(v7258)
  t262 = zext<?>(v7261)
  t263 = (v7293 >> 0x17)
  t264 = zext<?>(v7302)
  t265 = zext<?>(v7305)
  t266 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7330)
  t268 = zext<?>(v7333)
  t269 = (v7334 << 0x17)
  t270 = (v7262 | v7344)
  t271 = zext<?>(v7358)
  t272 = (v7204 >> 0x2e)
  t273 = zext<?>(v7393)
  t274 = concat(0x0, (((~(v7411) & ~(v7415)) == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((v7431 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v7435)
  t277 = zext<?>(v7443)
  t278 = zext<?>(v7451)
  t279 = (v7452 << 0x2e)
  t280 = (v7351 & v7467)
  t281 = (v7469 | v7460)
  t282 = (v7483 | v4020)
  t283 = (v7494 * v7492)
  t284 = (v7485 | v4111)
  t285 = concat(extract<63:8>(v7359), ((v7505 == 0) ? 0x1 : 0x0))
  t286 = (v7509 * v7476)
  t287 = zext<?>(v7529)
  t288 = (v7530 | v5588)
  t289 = (v7517 + v7511)
  t290 = (v7511 + v7271)
  t291 = (v7543 * v7558)
  t292 = (v7496 + v7566)
  t293 = (v7550 - v7566)
  t294 = (v7558 - v7566)
  t295 = (v7570 + v7594)
  t296 = (v7586 - v7594)
  t297 = (v7634 + v7598)
  t298 = zext<?>(v7925)
  t299 = zext<?>(v7933)
  t300 = (v7948 * v7002)
  t301 = zext<?>(v7982)
  t302 = (v7997 >> 0x16)
  t303 = zext<?>(v8024)
  t304 = zext<?>(v8027)
  t305 = concat(0x0, (((~(v8044) & ~(v8048)) == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, (((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v8069)
  t308 = zext<?>(v8080)
  t309 = zext<?>(v8088)
  t310 = zext<?>(v8097)
  t311 = zext<?>(v8106)
  t312 = (v8098 << 0x16)
  t313 = (v8128 >> 0x2c)
  t314 = zext<?>(v8146)
  t315 = concat(0x0, (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v8171)
  t317 = concat(0x0, ((v8192 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v8196)
  t319 = zext<?>(v8204)
  t320 = concat(0x0, (((~(v8221) & ~(v8225)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v8229)
  t322 = zext<?>(v8238)
  t323 = concat(0x0, ((v8259 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v8263)
  t325 = zext<?>(v8271)
  t326 = zext<?>(v8279)
  t327 = zext<?>(v8288)
  t328 = zext<?>(v8297)
  t329 = zext<?>(v8306)
  t330 = (v8315 & v8121)
  t331 = (v8307 << 0x2c)
  t332 = (v8317 | v8324)
  t333 = (v8340 - v8348)
  t334 = (v8360 + v8348)
  t335 = (v8380 ^ v7175)
  t336 = (v8389 + v8382)
  t337 = zext<?>(v8417)
  t338 = zext<?>(v8422)
  t339 = zext<?>(v8432)
  t340 = zext<?>(v8435)
  t341 = (v8443 >> 0x17)
  t342 = zext<?>(v8452)
  t343 = zext<?>(v8455)
  t344 = concat(0x0, (((~(v8474) & ~(v8478)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v8484)
  t346 = zext<?>(v8493)
  t347 = zext<?>(v8502)
  t348 = (v8494 << 0x17)
  t349 = (v8436 | v8510)
  t350 = (v8391 >> 0x2e)
  t351 = zext<?>(v8531)
  t352 = concat(0x0, (((~(v8549) & ~(v8553)) == 1) ? 0x1 : 0x0))
  t353 = concat(0x0, ((v8586 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v8590)
  t355 = zext<?>(v8598)
  t356 = zext<?>(v8606)
  t357 = (v8517 & v8615)
  t358 = (v8607 << 0x2e)
  t359 = (v8617 | v8624)
  t360 = (v8640 * v8631)
  t361 = (v8642 - v8648)
  t362 = (v8654 * v8662)
  t363 = (v8413 + v8664)
  t364 = (v8676 - v8668)
  t365 = (v8678 * v8686)
  t366 = (v8668 + v8688)
  t367 = -(v8692)
  t368 = (v8692 + v8708)
  t369 = -(v8712)
  t370 = (v8664 + v8648)
  t371 = (v8732 + v8688)
  t372 = (v8740 + v8708)
  t373 = (v8748 + v8728)
  t374 = (v8764 * v6930)
  t375 = (v8766 + v6896)
  t376 = (v8799 + v8791)
  t377 = (v8801 * v6480)
  t378 = (v8791 - v8809)
  t379 = (v8813 + v8331)
  t380 = (v8809 + v8782)
  t381 = (v8837 + v8829)
  t382 = (v8839 + v8847)
  t383 = -(v8870)
  t384 = concat(extract<63:8>(v8847), 0x26)
  t385 = concat(extract<63:8>(v8756), 0x1)
  t386 = zext<?>(v9038)
  t387 = zext<?>(v9046)
  t388 = zext<?>(v9056)
  t389 = zext<?>(v9073)
  t390 = zext<?>(v9081)
  t391 = (v9082 * v8872)
  t392 = (v9089 + v8870)
  t393 = (v9121 + v9123)
  t394 = (v9133 - v9125)
  t395 = (v9145 + v9135)
  t396 = (v9147 * v8662)
  t397 = (v9171 * v8662)
  t398 = (v9179 | v9181)
  t399 = (v9183 * v9157)
  t400 = (v9196 + v9190)
  t401 = (v9143 + v9165)
  t402 = (v9231 - v9223)
  t403 = (v3450 + v3772)
  t404 = (v9241 + v9123)
  t405 = (v9243 + v9165)
  t406 = (v9259 + v9251)
  t407 = (v9261 + v9269)
  t408 = (v9292 - v9175)
  t409 = (v9294 + v9302)
  t410 = (v9304 * v8686)
  t411 = (v9294 - v9306)
  t412 = (v9169 + v9310)
  t413 = (v9310 - v9326)
  t414 = (v9302 + v9330)
  t415 = (v9360 + v9358)
  t416 = (v9374 + v9175)
  t417 = (v9382 + v9306)
  t418 = (v9390 + v9326)
  t419 = (v9406 + v9370)
  t420 = (v9414 + v6359)
  t421 = (v9430 + v9422)
  t422 = (v9606 * v9604)
  t423 = (v9612 >> 0x20)
  t424 = (v9621 >> 0x3c)
  t425 = (v9614 >> (zext<64>(extract<7:0>(v9623)) & 0x3f))
  t426 = (v9630 ^ v9608)
  t427 = (v9639 * v9604)
  t428 = (v9646 ^ v9600)
  t429 = (v9602 << 0x30)
  t430 = (v9657 | v9496)
  t431 = (v9671 * v9650)
  t432 = -(v9673)
  t433 = (v9689 * v9650)
  t434 = (v9695 ^ v9600)
  t435 = (v9697 ^ v9691)
  t436 = (v9711 * v9650)
  t437 = (v9717 - v9713)
  t438 = extract<63:56>(v2048)
  t439 = extract<55:48>(v2048)
  t440 = extract<47:40>(v2048)
  t441 = extract<39:32>(v2048)
  t442 = extract<31:24>(v2048)
  t443 = extract<23:16>(v2048)
  t444 = extract<15:8>(v2048)
  t445 = extract<63:56>(v2050)
  t446 = extract<55:48>(v2050)
  t447 = extract<47:40>(v2050)
  t448 = extract<39:32>(v2050)
  t449 = extract<31:24>(v2050)
  t450 = extract<23:16>(v2050)
  t451 = extract<15:8>(v2050)
  t452 = extract<63:56>(v2054)
  t453 = extract<55:48>(v2054)
  t454 = extract<47:40>(v2054)
  t455 = extract<39:32>(v2054)
  t456 = extract<31:24>(v2054)
  t457 = extract<23:16>(v2054)
  t458 = extract<15:8>(v2054)
  t459 = extract<63:56>(v2058)
  t460 = extract<55:48>(v2058)
  t461 = extract<47:40>(v2058)
  t462 = extract<39:32>(v2058)
  t463 = extract<31:24>(v2058)
  t464 = extract<23:16>(v2058)
  t465 = extract<15:8>(v2058)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2051)
  t474 = extract<55:48>(v2051)
  t475 = extract<47:40>(v2051)
  t476 = extract<39:32>(v2051)
  t477 = extract<31:24>(v2051)
  t478 = extract<23:16>(v2051)
  t479 = extract<15:8>(v2051)
  t480 = extract<63:56>(v2053)
  t481 = extract<55:48>(v2053)
  t482 = extract<47:40>(v2053)
  t483 = extract<39:32>(v2053)
  t484 = extract<31:24>(v2053)
  t485 = extract<23:16>(v2053)
  t486 = extract<15:8>(v2053)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2057)
  t495 = extract<55:48>(v2057)
  t496 = extract<47:40>(v2057)
  t497 = extract<39:32>(v2057)
  t498 = extract<31:24>(v2057)
  t499 = extract<23:16>(v2057)
  t500 = extract<15:8>(v2057)
  t501 = extract<63:56>(v2403)
  t502 = extract<55:48>(v2403)
  t503 = extract<47:40>(v2403)
  t504 = extract<39:32>(v2403)
  t505 = extract<31:24>(v2403)
  t506 = extract<23:16>(v2403)
  t507 = extract<15:8>(v2403)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2049)
  t516 = extract<55:48>(v2049)
  t517 = extract<47:40>(v2049)
  t518 = extract<39:32>(v2049)
  t519 = extract<31:24>(v2049)
  t520 = extract<23:16>(v2049)
  t521 = extract<15:8>(v2049)
  t522 = extract<63:56>(v3089)
  t523 = extract<55:48>(v3089)
  t524 = extract<47:40>(v3089)
  t525 = extract<39:32>(v3089)
  t526 = extract<31:24>(v3089)
  t527 = extract<23:16>(v3089)
  t528 = extract<15:8>(v3089)
  t529 = extract<63:56>(v2792)
  t530 = extract<55:48>(v2792)
  t531 = extract<47:40>(v2792)
  t532 = extract<39:32>(v2792)
  t533 = extract<31:24>(v2792)
  t534 = extract<23:16>(v2792)
  t535 = extract<15:8>(v2792)
  t536 = (v3320 - v3327)
  t537 = extract<63:56>(v3344)
  t538 = extract<55:48>(v3344)
  t539 = extract<47:40>(v3344)
  t540 = extract<39:32>(v3344)
  t541 = extract<31:24>(v3344)
  t542 = extract<23:16>(v3344)
  t543 = extract<15:8>(v3344)
  t544 = extract<63:56>(v3357)
  t545 = extract<55:48>(v3357)
  t546 = extract<47:40>(v3357)
  t547 = extract<39:32>(v3357)
  t548 = extract<31:24>(v3357)
  t549 = extract<23:16>(v3357)
  t550 = extract<15:8>(v3357)
  t551 = extract<63:56>(v3370)
  t552 = extract<55:48>(v3370)
  t553 = extract<47:40>(v3370)
  t554 = extract<39:32>(v3370)
  t555 = extract<31:24>(v3370)
  t556 = extract<23:16>(v3370)
  t557 = extract<15:8>(v3370)
  t558 = extract<63:56>(v3385)
  t559 = extract<55:48>(v3385)
  t560 = extract<47:40>(v3385)
  t561 = extract<39:32>(v3385)
  t562 = extract<31:24>(v3385)
  t563 = extract<23:16>(v3385)
  t564 = extract<15:8>(v3385)
  t565 = extract<63:56>(v3411)
  t566 = extract<55:48>(v3411)
  t567 = extract<47:40>(v3411)
  t568 = extract<39:32>(v3411)
  t569 = extract<31:24>(v3411)
  t570 = extract<23:16>(v3411)
  t571 = extract<15:8>(v3411)
  t572 = extract<63:56>(v3424)
  t573 = extract<55:48>(v3424)
  t574 = extract<47:40>(v3424)
  t575 = extract<39:32>(v3424)
  t576 = extract<31:24>(v3424)
  t577 = extract<23:16>(v3424)
  t578 = extract<15:8>(v3424)
  t579 = extract<63:56>(v3437)
  t580 = extract<55:48>(v3437)
  t581 = extract<47:40>(v3437)
  t582 = extract<39:32>(v3437)
  t583 = extract<31:24>(v3437)
  t584 = extract<23:16>(v3437)
  t585 = extract<15:8>(v3437)
  t586 = (extract<31:0>(v3762) & extract<31:0>(v3267))
  t587 = extract<63:56>(v3772)
  t588 = extract<55:48>(v3772)
  t589 = extract<47:40>(v3772)
  t590 = extract<39:32>(v3772)
  t591 = extract<31:24>(v3772)
  t592 = extract<23:16>(v3772)
  t593 = extract<15:8>(v3772)
  t594 = extract<63:56>(v4020)
  t595 = extract<55:48>(v4020)
  t596 = extract<47:40>(v4020)
  t597 = extract<39:32>(v4020)
  t598 = extract<31:24>(v4020)
  t599 = extract<23:16>(v4020)
  t600 = extract<15:8>(v4020)
  t601 = extract<63:56>(v4007)
  t602 = extract<55:48>(v4007)
  t603 = extract<47:40>(v4007)
  t604 = extract<39:32>(v4007)
  t605 = extract<31:24>(v4007)
  t606 = extract<23:16>(v4007)
  t607 = extract<15:8>(v4007)
  t608 = extract<63:56>(v4111)
  t609 = extract<55:48>(v4111)
  t610 = extract<47:40>(v4111)
  t611 = extract<39:32>(v4111)
  t612 = extract<31:24>(v4111)
  t613 = extract<23:16>(v4111)
  t614 = extract<15:8>(v4111)
  t615 = extract<63:56>((v3450 + v3772))
  t616 = extract<55:48>((v3450 + v3772))
  t617 = extract<47:40>((v3450 + v3772))
  t618 = extract<39:32>((v3450 + v3772))
  t619 = extract<31:24>((v3450 + v3772))
  t620 = extract<23:16>((v3450 + v3772))
  t621 = extract<15:8>((v3450 + v3772))
  t622 = extract<63:56>(v4260)
  t623 = extract<55:48>(v4260)
  t624 = extract<47:40>(v4260)
  t625 = extract<39:32>(v4260)
  t626 = extract<31:24>(v4260)
  t627 = extract<23:16>(v4260)
  t628 = extract<15:8>(v4260)
  t629 = (extract<31:0>(v4280) & extract<31:0>(v4185))
  t630 = extract<63:56>(v4283)
  t631 = extract<55:48>(v4283)
  t632 = extract<47:40>(v4283)
  t633 = extract<39:32>(v4283)
  t634 = extract<31:24>(v4282)
  t635 = extract<23:16>(v4282)
  t636 = extract<15:8>(v4282)
  t637 = extract<63:56>(v4938)
  t638 = extract<55:48>(v4938)
  t639 = extract<47:40>(v4938)
  t640 = extract<39:32>(v4938)
  t641 = extract<31:24>(v4938)
  t642 = extract<23:16>(v4938)
  t643 = extract<15:8>(v4938)
  t644 = extract<63:56>(v4975)
  t645 = extract<55:48>(v4975)
  t646 = extract<47:40>(v4975)
  t647 = extract<39:32>(v4975)
  t648 = extract<31:24>(v4975)
  t649 = extract<23:16>(v4975)
  t650 = extract<15:8>(v4975)
  t651 = extract<63:56>(v4994)
  t652 = extract<55:48>(v4994)
  t653 = extract<47:40>(v4994)
  t654 = extract<39:32>(v4994)
  t655 = extract<31:24>(v4994)
  t656 = extract<23:16>(v4994)
  t657 = extract<15:8>(v4994)
  t658 = extract<63:56>(v5145)
  t659 = extract<55:48>(v5145)
  t660 = extract<47:40>(v5145)
  t661 = extract<39:32>(v5145)
  t662 = extract<31:24>(v5145)
  t663 = extract<23:16>(v5145)
  t664 = extract<15:8>(v5145)
  t665 = extract<63:56>(v5504)
  t666 = extract<55:48>(v5504)
  t667 = extract<47:40>(v5504)
  t668 = extract<39:32>(v5504)
  t669 = extract<31:24>(v5504)
  t670 = extract<23:16>(v5504)
  t671 = extract<15:8>(v5504)
  t672 = (v4282 & 0x1)
  t673 = extract<63:56>(v5524)
  t674 = extract<55:48>(v5524)
  t675 = extract<47:40>(v5524)
  t676 = extract<39:32>(v5524)
  t677 = extract<31:24>(v5523)
  t678 = extract<23:16>(v5523)
  t679 = extract<15:8>(v5523)
  t680 = extract<63:56>(v5542)
  t681 = extract<55:48>(v5542)
  t682 = extract<47:40>(v5542)
  t683 = extract<39:32>(v5542)
  t684 = extract<31:24>(v5542)
  t685 = extract<23:16>(v5542)
  t686 = extract<15:8>(v5542)
  t687 = (extract<31:0>(v5583) & 0x1)
  t688 = extract<63:56>(v5588)
  t689 = extract<55:48>(v5588)
  t690 = extract<47:40>(v5588)
  t691 = extract<39:32>(v5588)
  t692 = extract<31:24>(v5587)
  t693 = extract<23:16>(v5587)
  t694 = extract<15:8>(v5587)
  t695 = extract<63:56>(v6359)
  t696 = extract<55:48>(v6359)
  t697 = extract<47:40>(v6359)
  t698 = extract<39:32>(v6359)
  t699 = extract<31:24>(v6359)
  t700 = extract<23:16>(v6359)
  t701 = extract<15:8>(v6359)
  t702 = (0x26 | v5523)
  t703 = ((v5562 == 0) ? 0x1 : 0x0)
  t704 = zext<?>(v6406)
  t705 = (v6407 & v6398)
  t706 = extract<63:56>(v6536)
  t707 = extract<55:48>(v6536)
  t708 = extract<47:40>(v6536)
  t709 = extract<39:32>(v6536)
  t710 = extract<31:24>(v6536)
  t711 = extract<23:16>(v6536)
  t712 = extract<15:8>(v6536)
  t713 = extract<31:0>(v6448)
  t714 = (v6557 & 0x7fffff)
  t715 = (v6570 & 0x2ca70c)
  t716 = (v6573 + v6573)
  t717 = (0x2ca70c + extract<31:0>(v6448))
  t718 = (v6590 & 0x7fffff)
  t719 = -(v6581)
  t720 = extract<31:0>((v6448 + v6608))
  t721 = (v6616 + 0x2ca70c)
  t722 = (v6619 & 0x7fffff)
  t723 = extract<31:0>(v6638)
  t724 = (v6645 & 0x7fffff)
  t725 = (extract<31:0>(v6658) & 0x1d066e)
  t726 = (v6628 - v6599)
  t727 = (v6599 - v6560)
  t728 = ((extract<31:0>(v6638) + 0xe8337) + zext<?>(v6692))
  t729 = (v6698 - v6665)
  t730 = (v6709 - extract<31:0>(v6688))
  t731 = (v6718 & 0x7fffff)
  t732 = (extract<31:0>(v6762) & 0x1eee6)
  t733 = (v6698 & 0x7fffff)
  t734 = (v6665 | extract<31:0>(v6688))
  t735 = (extract<31:0>(v6800) & extract<31:0>(v6688))
  t736 = (v6743 - v6777)
  t737 = (extract<31:0>(v6825) | v6802)
  t738 = (v6827 | v6769)
  t739 = (v6777 - v6648)
  t740 = (extract<31:0>(v6753) + zext<?>(v6845))
  t741 = (v6851 - v6835)
  t742 = (v6860 + 0xf773)
  t743 = extract<63:56>(v6896)
  t744 = extract<55:48>(v6896)
  t745 = extract<47:40>(v6896)
  t746 = extract<39:32>(v6896)
  t747 = extract<31:24>(v6896)
  t748 = extract<23:16>(v6896)
  t749 = extract<15:8>(v6896)
  t750 = extract<63:56>(v6930)
  t751 = extract<55:48>(v6930)
  t752 = extract<47:40>(v6930)
  t753 = extract<39:32>(v6930)
  t754 = extract<31:24>(v6930)
  t755 = extract<23:16>(v6930)
  t756 = extract<15:8>(v6930)
  t757 = extract<63:56>(v6971)
  t758 = extract<55:48>(v6971)
  t759 = extract<47:40>(v6971)
  t760 = extract<39:32>(v6971)
  t761 = extract<31:24>(v6971)
  t762 = extract<23:16>(v6971)
  t763 = extract<15:8>(v6971)
  t764 = extract<63:56>(v6480)
  t765 = extract<55:48>(v6480)
  t766 = extract<47:40>(v6480)
  t767 = extract<39:32>(v6480)
  t768 = extract<31:24>(v6480)
  t769 = extract<23:16>(v6480)
  t770 = extract<15:8>(v6480)
  t771 = extract<63:56>(v7022)
  t772 = extract<55:48>(v7022)
  t773 = extract<47:40>(v7022)
  t774 = extract<39:32>(v7022)
  t775 = extract<31:24>(v7022)
  t776 = extract<23:16>(v7022)
  t777 = extract<15:8>(v7022)
  t778 = extract<63:56>(v7094)
  t779 = extract<55:48>(v7094)
  t780 = extract<47:40>(v7094)
  t781 = extract<39:32>(v7094)
  t782 = extract<31:24>(v7094)
  t783 = extract<23:16>(v7094)
  t784 = extract<15:8>(v7094)
  t785 = extract<63:56>(v7175)
  t786 = extract<55:48>(v7175)
  t787 = extract<47:40>(v7175)
  t788 = extract<39:32>(v7175)
  t789 = extract<31:24>(v7175)
  t790 = extract<23:16>(v7175)
  t791 = extract<15:8>(v7175)
  t792 = extract<63:56>(v7226)
  t793 = extract<55:48>(v7226)
  t794 = extract<47:40>(v7226)
  t795 = extract<39:32>(v7226)
  t796 = extract<31:24>(v7226)
  t797 = extract<23:16>(v7226)
  t798 = extract<15:8>(v7226)
  t799 = extract<31:0>(v7204)
  t800 = (v7245 & 0x7fffff)
  t801 = extract<31:0>((v7204 + v7256))
  t802 = (v7258 & 0x7fffff)
  t803 = extract<31:0>(v7295)
  t804 = (v7302 & 0x7fffff)
  t805 = (v7248 - v7261)
  t806 = extract<31:0>((v7328 + v7280))
  t807 = (extract<31:0>(v7295) + v7330)
  t808 = (v7333 & 0x7fffff)
  t809 = (extract<31:0>(v7386) + 0x1)
  t810 = (v7305 - v7358)
  t811 = (v7330 & 0x7fffff)
  t812 = (extract<31:0>(v7433) & extract<31:0>(v7328))
  t813 = (v7435 | extract<31:0>(v7417))
  t814 = (v7443 + v7393)
  t815 = ((v7505 == 0) ? 0x1 : 0x0)
  t816 = zext<?>(v7528)
  t817 = extract<63:56>(v7530)
  t818 = extract<55:48>(v7530)
  t819 = extract<47:40>(v7530)
  t820 = extract<39:32>(v7530)
  t821 = extract<31:24>(v7529)
  t822 = extract<23:16>(v7529)
  t823 = extract<15:8>(v7529)
  t824 = extract<63:56>(v7638)
  t825 = extract<55:48>(v7638)
  t826 = extract<47:40>(v7638)
  t827 = extract<39:32>(v7638)
  t828 = extract<31:24>(v7638)
  t829 = extract<23:16>(v7638)
  t830 = extract<15:8>(v7638)
  t831 = extract<31:0>(v7923)
  t832 = extract<63:56>(v7956)
  t833 = extract<55:48>(v7956)
  t834 = extract<47:40>(v7956)
  t835 = extract<39:32>(v7956)
  t836 = extract<31:24>(v7956)
  t837 = extract<23:16>(v7956)
  t838 = extract<15:8>(v7956)
  t839 = (v7933 & 0x3fffff)
  t840 = extract<31:0>(v7999)
  t841 = -(v7982)
  t842 = (v8024 + extract<31:0>(v8050))
  t843 = (v8069 & 0x3fffff)
  t844 = (v8069 - v8027)
  t845 = (v8088 - extract<31:0>(v8067))
  t846 = (0x3fffff & v8097)
  t847 = extract<31:0>(v8130)
  t848 = -(v8080)
  t849 = (extract<31:0>(v7999) + extract<31:0>(v8050))
  t850 = (v8171 & 0x3fffff)
  t851 = (extract<31:0>(v8194) & extract<31:0>(v8050))
  t852 = (v8196 | extract<31:0>(v8169))
  t853 = (v8106 - v8080)
  t854 = (v8027 + extract<31:0>(v8067))
  t855 = -(v8229)
  t856 = (v8238 & 0x3fffff)
  t857 = (extract<31:0>(v8261) & extract<31:0>(v8067))
  t858 = (v8263 | extract<31:0>(v8227))
  t859 = (v8271 + v8146)
  t860 = (v8288 + v8204)
  t861 = (v8297 - v8279)
  t862 = extract<31:0>(v8391)
  t863 = (v8417 & 0x7fffff)
  t864 = extract<31:0>((v8391 + v8430))
  t865 = (v8432 & 0x7fffff)
  t866 = extract<31:0>(v8445)
  t867 = (v8452 & 0x7fffff)
  t868 = (v8422 - v8435)
  t869 = (0xfffe00 + extract<31:0>(v8480))
  t870 = (extract<31:0>(v8445) + v8484)
  t871 = (0x7fffff & v8493)
  t872 = (extract<31:0>(v8524) + 0x1)
  t873 = (v8455 - v8502)
  t874 = (v8484 & 0x7fffff)
  t875 = (extract<31:0>(v8588) & extract<31:0>(v8480))
  t876 = (v8590 | extract<31:0>(v8555))
  t877 = (v8598 + v8531)
  t878 = extract<63:56>(v8900)
  t879 = extract<55:48>(v8900)
  t880 = extract<47:40>(v8900)
  t881 = extract<39:32>(v8900)
  t882 = extract<31:24>(v8900)
  t883 = extract<23:16>(v8900)
  t884 = extract<15:8>(v8900)
  t885 = extract<63:56>(v8913)
  t886 = extract<55:48>(v8913)
  t887 = extract<47:40>(v8913)
  t888 = extract<39:32>(v8913)
  t889 = extract<31:24>(v8913)
  t890 = extract<23:16>(v8913)
  t891 = extract<15:8>(v8913)
  t892 = extract<63:56>(v8926)
  t893 = extract<55:48>(v8926)
  t894 = extract<47:40>(v8926)
  t895 = extract<39:32>(v8926)
  t896 = extract<31:24>(v8926)
  t897 = extract<23:16>(v8926)
  t898 = extract<15:8>(v8926)
  t899 = extract<63:56>(v8939)
  t900 = extract<55:48>(v8939)
  t901 = extract<47:40>(v8939)
  t902 = extract<39:32>(v8939)
  t903 = extract<31:24>(v8939)
  t904 = extract<23:16>(v8939)
  t905 = extract<15:8>(v8939)
  t906 = extract<63:56>(v8952)
  t907 = extract<55:48>(v8952)
  t908 = extract<47:40>(v8952)
  t909 = extract<39:32>(v8952)
  t910 = extract<31:24>(v8952)
  t911 = extract<23:16>(v8952)
  t912 = extract<15:8>(v8952)
  t913 = extract<63:56>(v8965)
  t914 = extract<55:48>(v8965)
  t915 = extract<47:40>(v8965)
  t916 = extract<39:32>(v8965)
  t917 = extract<31:24>(v8965)
  t918 = extract<23:16>(v8965)
  t919 = extract<15:8>(v8965)
  t920 = extract<63:56>(v8372)
  t921 = extract<55:48>(v8372)
  t922 = extract<47:40>(v8372)
  t923 = extract<39:32>(v8372)
  t924 = extract<31:24>(v8372)
  t925 = extract<23:16>(v8372)
  t926 = extract<15:8>(v8372)
  t927 = extract<63:56>(v8756)
  t928 = extract<55:48>(v8756)
  t929 = extract<47:40>(v8756)
  t930 = extract<39:32>(v8756)
  t931 = extract<31:24>(v8756)
  t932 = extract<23:16>(v8756)
  t933 = extract<15:8>(v8756)
  t934 = extract<63:56>(v8770)
  t935 = extract<55:48>(v8770)
  t936 = extract<47:40>(v8770)
  t937 = extract<39:32>(v8770)
  t938 = extract<31:24>(v8770)
  t939 = extract<23:16>(v8770)
  t940 = extract<15:8>(v8770)
  t941 = extract<63:56>(v8851)
  t942 = extract<55:48>(v8851)
  t943 = extract<47:40>(v8851)
  t944 = extract<39:32>(v8851)
  t945 = extract<31:24>(v8851)
  t946 = extract<23:16>(v8851)
  t947 = extract<15:8>(v8851)
  t948 = (0x1 & concat(v7537, v7538, v7539, v7540))
  t949 = (v9038 | v5587)
  t950 = (0x26 & v9046)
  t951 = (0x1 & v9056)
  t952 = (v9073 | 0x1)
  t953 = extract<63:56>(v9093)
  t954 = extract<55:48>(v9093)
  t955 = extract<47:40>(v9093)
  t956 = extract<39:32>(v9093)
  t957 = extract<31:24>(v9093)
  t958 = extract<23:16>(v9093)
  t959 = extract<15:8>(v9093)
  t960 = extract<63:56>(v9204)
  t961 = extract<55:48>(v9204)
  t962 = extract<47:40>(v9204)
  t963 = extract<39:32>(v9204)
  t964 = extract<31:24>(v9204)
  t965 = extract<23:16>(v9204)
  t966 = extract<15:8>(v9204)
  t967 = extract<63:56>(v9273)
  t968 = extract<55:48>(v9273)
  t969 = extract<47:40>(v9273)
  t970 = extract<39:32>(v9273)
  t971 = extract<31:24>(v9273)
  t972 = extract<23:16>(v9273)
  t973 = extract<15:8>(v9273)
  t974 = extract<63:56>(v9478)
  t975 = extract<55:48>(v9478)
  t976 = extract<47:40>(v9478)
  t977 = extract<39:32>(v9478)
  t978 = extract<31:24>(v9478)
  t979 = extract<23:16>(v9478)
  t980 = extract<15:8>(v9478)
  t981 = extract<63:56>(v9486)
  t982 = extract<55:48>(v9486)
  t983 = extract<47:40>(v9486)
  t984 = extract<39:32>(v9486)
  t985 = extract<31:24>(v9486)
  t986 = extract<23:16>(v9486)
  t987 = extract<15:8>(v9486)
  t988 = extract<63:56>(v9518)
  t989 = extract<55:48>(v9518)
  t990 = extract<47:40>(v9518)
  t991 = extract<39:32>(v9518)
  t992 = extract<31:24>(v9518)
  t993 = extract<23:16>(v9518)
  t994 = extract<15:8>(v9518)
  t995 = extract<63:56>(v9516)
  t996 = extract<55:48>(v9516)
  t997 = extract<47:40>(v9516)
  t998 = extract<39:32>(v9516)
  t999 = extract<31:24>(v9516)
  t1000 = extract<23:16>(v9516)
  t1001 = extract<15:8>(v9516)
  t1002 = extract<7:0>(v9664)
  t1003 = (0x2 * extract<7:0>(v9664))
  t1004 = (0x3 * extract<7:0>(v9664))
  t1005 = (0x4 * extract<7:0>(v9664))
  t1006 = (0x5 * extract<7:0>(v9664))
  t1007 = (0x6 * extract<7:0>(v9664))
  t1008 = (0x7 * extract<7:0>(v9664))
  t1009 = (0x8 * extract<7:0>(v9664))
  t1010 = (0x9 * extract<7:0>(v9664))
  t1011 = (0xa * extract<7:0>(v9664))
  t1012 = (0xb * extract<7:0>(v9664))
  t1013 = (0xc * extract<7:0>(v9664))
  t1014 = (0xd * extract<7:0>(v9664))
  t1015 = (0xe * extract<7:0>(v9664))
  t1016 = (0xf * extract<7:0>(v9664))
  t1017 = (0x10 * extract<7:0>(v9664))
  t1018 = (0x11 * extract<7:0>(v9664))
  t1019 = (0x12 * extract<7:0>(v9664))
  t1020 = (0x13 * extract<7:0>(v9664))
  t1021 = (0x14 * extract<7:0>(v9664))
  t1022 = (0x15 * extract<7:0>(v9664))
  t1023 = (0x16 * extract<7:0>(v9664))
  t1024 = (0x17 * extract<7:0>(v9664))
  t1025 = (0x18 * extract<7:0>(v9664))
  t1026 = (0x19 * extract<7:0>(v9664))
  t1027 = (0x1a * extract<7:0>(v9664))
  t1028 = (0x1b * extract<7:0>(v9664))
  t1029 = (0x1c * extract<7:0>(v9664))
  t1030 = (0x1d * extract<7:0>(v9664))
  t1031 = (0x1e * extract<7:0>(v9664))
  t1032 = (0x1f * extract<7:0>(v9664))
  t1033 = (0x20 * extract<7:0>(v9664))
  t1034 = (0x21 * extract<7:0>(v9664))
  t1035 = (0x22 * extract<7:0>(v9664))
  t1036 = (0x23 * extract<7:0>(v9664))
  t1037 = (0x24 * extract<7:0>(v9664))
  t1038 = (0x25 * extract<7:0>(v9664))
  t1039 = (0x26 * extract<7:0>(v9664))
  t1040 = (0x27 * extract<7:0>(v9664))
  t1041 = (0x28 * extract<7:0>(v9664))
  t1042 = (0x29 * extract<7:0>(v9664))
  t1043 = (0x2a * extract<7:0>(v9664))
  t1044 = (0x2b * extract<7:0>(v9664))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e5e9b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14267fabd: mov rbp, rsp
    rbp = v2770;

    // 0x14267fac7: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x14267facc: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14267fad4: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14267fb51: mov rcx, r15
    rcx = v2930;

    // 0x14267fb64: imul rdi, rax
    rdi = v2950;

    // 0x14267fb78: mov r9, r14
    r9 = v2792;

    // 0x14267fb7b: xor r9, rdi
    r9 = t1;

    // 0x14267fb7e: imul r9, rdi
    r9 = t2;

    // 0x14267fb82: mov rcx, r9
    rcx = v2989;

    // 0x14267fb85: shr rcx, 0x3c
    rcx = t3;

    // 0x14267fb89: mov r8, r9
    r8 = v2989;

    // 0x14267fb8c: shr r8, 0x20
    r8 = t4;

    // 0x14267fb90: shr r8, cl
    r8 = t5;

    // 0x14267fb9d: mov r11, r14
    r11 = v2792;

    // 0x14267fba0: xor r11, r10
    r11 = t6;

    // 0x14267fba3: imul r11, r10
    r11 = t7;

    // 0x14267fba7: mov rcx, r11
    rcx = v3029;

    // 0x14267fbaa: shr rcx, 0x3c
    rcx = t8;

    // 0x14267fbae: mov rbx, r11
    rbx = v3029;

    // 0x14267fbb1: shr rbx, 0x20
    rbx = t9;

    // 0x14267fbb5: shr rbx, cl
    rbx = t10;

    // 0x14267fbb8: xor r8, r9
    r8 = t11;

    // 0x14267fbbb: imul r8, rdi
    r8 = t12;

    // 0x14267fbbf: xor rbx, r11
    rbx = t13;

    // 0x14267fbc2: imul rbx, r10
    rbx = t14;

    // 0x14267fbc6: xor rbx, r8
    rbx = t15;

    // 0x14267fbd3: add rcx, rbx
    rcx = t16;

    // 0x14267fbe4: mov r10, r14
    r10 = v2792;

    // 0x14267fbe7: xor r10, r9
    r10 = t17;

    // 0x14267fbea: imul r10, r9
    r10 = t18;

    // 0x14267fbee: mov rcx, r10
    rcx = v3119;

    // 0x14267fbf1: shr rcx, 0x3c
    rcx = t19;

    // 0x14267fbf5: mov r11, r10
    r11 = v3119;

    // 0x14267fbf8: shr r11, 0x20
    r11 = t20;

    // 0x14267fbfc: shr r11, cl
    r11 = t21;

    // 0x14267fbff: xor r11, r10
    r11 = t22;

    // 0x14267fc02: imul r11, r9
    r11 = t23;

    // 0x14267fc06: xor r11, r8
    r11 = t24;

    // 0x14267fc13: xor r9, r11
    r9 = t25;

    // 0x14267fc20: mov r11, r14
    r11 = v2792;

    // 0x14267fc27: xor r11, r10
    r11 = t26;

    // 0x14267fc2a: imul r11, r10
    r11 = t27;

    // 0x14267fc2e: mov rcx, r11
    rcx = v3197;

    // 0x14267fc31: shr rcx, 0x3c
    rcx = t28;

    // 0x14267fc35: mov rbx, r11
    rbx = v3197;

    // 0x14267fc38: shr rbx, 0x20
    rbx = t29;

    // 0x14267fc3c: shr rbx, cl
    rbx = t30;

    // 0x14267fc3f: xor rbx, r11
    rbx = t31;

    // 0x14267fc42: imul rbx, r10
    rbx = t32;

    // 0x14267fc46: xor rbx, r8
    rbx = t33;

    // 0x14267fc53: xor rcx, rbx
    rcx = t34;

    // 0x14267fc58: or rcx, r9
    rcx = t35;

    // 0x14267fc5b: sete bl
    rbx = t36;

    // 0x14267fc68: mov r10, r14
    r10 = v2792;

    // 0x14267fc6b: xor r10, r9
    r10 = t37;

    // 0x14267fc6e: imul r10, r9
    r10 = t38;

    // 0x14267fc72: mov rcx, r10
    rcx = v3280;

    // 0x14267fc75: shr rcx, 0x3c
    rcx = t39;

    // 0x14267fc79: mov r11, r10
    r11 = v3280;

    // 0x14267fc7c: shr r11, 0x20
    r11 = t40;

    // 0x14267fc80: shr r11, cl
    r11 = t41;

    // 0x14267fc83: xor r11, r10
    r11 = t42;

    // 0x14267fc86: imul r11, r9
    r11 = t43;

    // 0x14267fc8a: xor r11, r8
    r11 = t44;

    // 0x14267fc9d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14267fca6: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14267fcb2: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x14267fcc1: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14267fcc9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14267fcd8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14267fce7: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x14267fcf6: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14267fd05: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14267fd11: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14267fd2a: sete r10b
    r10 = t45;

    // 0x14267fd38: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2796;

    // 0x14267fd3f: mov rsi, r15
    rsi = v2930;

    // 0x14267fd52: mov rdi, rax
    rdi = v2915;

    // 0x14267fd55: imul r8, rax
    r8 = v3501;

    // 0x14267fd59: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x14267fd7e: mov rsi, r15
    rsi = v2930;

    // 0x14267fd91: imul r8, rdi
    r8 = v3567;

    // 0x14267fdb6: mov rsi, r15
    rsi = v2930;

    // 0x14267fdc9: imul r8, rdi
    r8 = v3629;

    // 0x14267fe1f: mov rax, rdx
    rax = v3480;

    // 0x14267fe32: imul rsi, rdi
    rsi = v3689;

    // 0x14267fe3a: mov r13, r10
    r13 = v3476;

    // 0x14267fe3d: and r13d, ebx
    r13 = t46;

    // 0x14267fe40: imul r13, qword ptr [rbp - 0x10]
    r13 = t47;

    // 0x14267fe60: mov rcx, r8
    rcx = v3796;

    // 0x14267fe76: imul rsi, rdi
    rsi = v3818;

    // 0x14267fea2: mov rcx, rax
    rcx = v3868;

    // 0x14267febf: mov r11, qword ptr [rbp - 0x58]
    r11 = v3437;

    // 0x14267fec3: mov rbx, r11
    rbx = v3909;

    // 0x14267fec6: xor rbx, r10
    rbx = t48;

    // 0x14267fec9: imul rbx, r10
    rbx = t49;

    // 0x14267fecd: mov rcx, rbx
    rcx = v3920;

    // 0x14267fed0: shr rcx, 0x3c
    rcx = t50;

    // 0x14267fed4: mov rsi, rbx
    rsi = v3920;

    // 0x14267fed7: shr rsi, 0x20
    rsi = t51;

    // 0x14267fedb: shr rsi, cl
    rsi = t52;

    // 0x14267fee8: mov r15, r11
    r15 = v3909;

    // 0x14267feeb: xor r15, r14
    r15 = t53;

    // 0x14267feee: imul r15, r14
    r15 = t54;

    // 0x14267fef2: mov rcx, r15
    rcx = v3960;

    // 0x14267fef5: shr rcx, 0x3c
    rcx = t55;

    // 0x14267fef9: mov rax, r15
    rax = v3960;

    // 0x14267fefc: shr rax, 0x20
    rax = t56;

    // 0x14267ff00: shr rax, cl
    rax = t57;

    // 0x14267ff03: xor rsi, rbx
    rsi = t58;

    // 0x14267ff06: imul rsi, r10
    rsi = t59;

    // 0x14267ff0a: xor rax, r15
    rax = t60;

    // 0x14267ff0d: imul rax, r14
    rax = t61;

    // 0x14267ff11: xor rsi, rax
    rsi = t62;

    // 0x14267ff1e: xor rcx, rsi
    rcx = t63;

    // 0x14267ff21: mov r14, rcx
    r14 = v4020;

    // 0x14267ff35: mov r10, r11
    r10 = v3909;

    // 0x14267ff38: xor r10, rsi
    r10 = t64;

    // 0x14267ff3b: imul r10, rsi
    r10 = t65;

    // 0x14267ff3f: mov rcx, r10
    rcx = v4051;

    // 0x14267ff42: shr rcx, 0x3c
    rcx = t66;

    // 0x14267ff46: mov rbx, r10
    rbx = v4051;

    // 0x14267ff49: shr rbx, 0x20
    rbx = t67;

    // 0x14267ff4d: shr rbx, cl
    rbx = t68;

    // 0x14267ff50: xor rbx, r10
    rbx = t69;

    // 0x14267ff53: imul rbx, rsi
    rbx = t70;

    // 0x14267ff57: xor rbx, rax
    rbx = t71;

    // 0x14267ff68: xor rcx, rbx
    rcx = t72;

    // 0x14267ff79: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3383;

    // 0x14267ff80: mov rsi, r13
    rsi = v4146;

    // 0x14267ff86: mov r8, rsi
    r8 = v4150;

    // 0x14267ff8f: or rcx, r14
    rcx = t73;

    // 0x14267ff92: sete sil
    rsi = t74;

    // 0x14267ffa0: xor r11, rbx
    r11 = t75;

    // 0x14267ffa3: imul r11, rbx
    r11 = t76;

    // 0x14267ffa7: mov rcx, r11
    rcx = v4196;

    // 0x14267ffaa: shr rcx, 0x3c
    rcx = t77;

    // 0x14267ffae: mov r15, r11
    r15 = v4196;

    // 0x14267ffb1: shr r15, 0x20
    r15 = t78;

    // 0x14267ffb5: shr r15, cl
    r15 = t79;

    // 0x14267ffc2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3707;

    // 0x14267ffcd: xor r15, r11
    r15 = t80;

    // 0x14267ffd0: imul r15, rbx
    r15 = t81;

    // 0x14267ffd4: xor r15, rax
    r15 = t82;

    // 0x14267ffe1: xor rcx, r15
    rcx = t83;

    // 0x14267fff0: sete cl
    rcx = t84;

    // 0x14267fff3: and ecx, esi
    rcx = t85;

    // 0x142680009: imul r9, rcx
    r9 = t86;

    // 0x14268000d: add rbx, r9
    rbx = t87;

    // 0x14268001a: mov r10, qword ptr [rbp - 0x38]
    r10 = v2796;

    // 0x142680021: mov rdi, r13
    rdi = v4146;

    // 0x14268004a: mov r12, r15
    r12 = v4362;

    // 0x14268004d: xor r12, r8
    r12 = v4364;

    // 0x142680054: mov rcx, r12
    rcx = v4386;

    // 0x14268005b: mov rdx, r12
    rdx = v4386;

    // 0x142680083: mov r12, r15
    r12 = v4362;

    // 0x142680086: xor r12, rsi
    r12 = v4436;

    // 0x14268008d: mov rcx, r12
    rcx = v4447;

    // 0x142680094: mov r8, r12
    r8 = v4447;

    // 0x1426800b2: mov r12, r15
    r12 = v4362;

    // 0x1426800b9: xor r12, rsi
    r12 = v4494;

    // 0x1426800c0: mov rcx, r12
    rcx = v4516;

    // 0x1426800c7: mov r13, r12
    r13 = v4516;

    // 0x1426800f9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2879;

    // 0x1426800fd: imul rbx, r11
    rbx = v4323;

    // 0x142680101: mov rsi, r9
    rsi = v4344;

    // 0x142680110: or r12, rcx
    r12 = v4547;

    // 0x142680120: xor r15, r12
    r15 = v4626;

    // 0x142680127: mov rcx, r15
    rcx = v4635;

    // 0x14268012e: mov r13, r15
    r13 = v4635;

    // 0x142680166: mov rax, qword ptr [rbp - 0x30]
    rax = v3868;

    // 0x14268018b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4283;

    // 0x14268018f: imul r15, rdx
    r15 = t88;

    // 0x142680193: add r8, r15
    r8 = t89;

    // 0x1426801b3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x1426801b7: mov rdi, rcx
    rdi = v4796;

    // 0x1426801c4: imul r9, rdx
    r9 = t90;

    // 0x1426801d2: add rcx, r9
    rcx = t91;

    // 0x1426801d5: add rcx, -0x60
    rcx = t92;

    // 0x1426801fd: imul r14, r12
    r14 = v4417;

    // 0x142680204: imul rax, r12
    rax = v4788;

    // 0x14268020b: imul rdi, r12
    rdi = v4873;

    // 0x142680212: sub r14, rbx
    r14 = t93;

    // 0x142680215: mov rsi, r15
    rsi = v4828;

    // 0x142680218: lea rdx, [rbx + r15]
    rdx = t94;

    // 0x142680220: imul r8, r11
    r8 = v4761;

    // 0x142680224: sub rax, r8
    rax = t95;

    // 0x142680227: add r8, r15
    r8 = t96;

    // 0x14268022a: imul rcx, r11
    rcx = v4846;

    // 0x14268022e: add rsi, rcx
    rsi = t97;

    // 0x142680238: sub rdi, rcx
    rdi = t98;

    // 0x142680259: mov rdx, r10
    rdx = v4333;

    // 0x142680280: mov rbx, rdi
    rbx = v5061;

    // 0x14268028d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3437;

    // 0x142680291: xor r9, rdi
    r9 = t99;

    // 0x142680294: imul r9, rdi
    r9 = t100;

    // 0x142680298: mov rcx, r9
    rcx = v5082;

    // 0x14268029b: shr rcx, 0x3c
    rcx = t101;

    // 0x14268029f: mov r10, r9
    r10 = v5082;

    // 0x1426802a2: shr r10, 0x20
    r10 = t102;

    // 0x1426802a6: shr r10, cl
    r10 = t103;

    // 0x1426802a9: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5043;

    // 0x1426802b8: xor r10, r9
    r10 = t104;

    // 0x1426802bb: imul r10, rdi
    r10 = t105;

    // 0x1426802bf: xor r10, qword ptr [rbp - 0x48]
    r10 = t106;

    // 0x1426802c3: mov r9, r10
    r9 = v5145;

    // 0x1426802e0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3772;

    // 0x1426802e7: sub rbx, rcx
    rbx = t107;

    // 0x1426802ea: add rbx, 0xee927
    rbx = t108;

    // 0x1426802f1: imul rbx, rsi
    rbx = v5197;

    // 0x1426802f5: lea rdi, [rcx + rbx]
    rdi = t109;

    // 0x1426802f9: sub r9, rdi
    r9 = t110;

    // 0x142680306: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3344;

    // 0x14268030a: mov r15, rdx
    r15 = v5221;

    // 0x14268030d: xor r15, r10
    r15 = t111;

    // 0x142680310: imul r15, r10
    r15 = t112;

    // 0x142680314: mov rcx, r15
    rcx = v5232;

    // 0x142680317: shr rcx, 0x3c
    rcx = t113;

    // 0x14268031b: mov r11, r15
    r11 = v5232;

    // 0x14268031e: shr r11, 0x20
    r11 = t114;

    // 0x142680322: shr r11, cl
    r11 = t115;

    // 0x14268032f: add rcx, r9
    rcx = t116;

    // 0x142680332: mov rsi, rcx
    rsi = v5263;

    // 0x142680335: xor r11, r15
    r11 = t117;

    // 0x142680338: imul r11, r10
    r11 = t118;

    // 0x142680346: mov r15, rdx
    r15 = v5221;

    // 0x142680349: xor r15, r9
    r15 = t119;

    // 0x14268034c: imul r15, r9
    r15 = t120;

    // 0x142680350: mov rcx, r15
    rcx = v5295;

    // 0x142680353: shr rcx, 0x3c
    rcx = t121;

    // 0x142680357: mov r10, r15
    r10 = v5295;

    // 0x14268035a: shr r10, 0x20
    r10 = t122;

    // 0x14268035e: shr r10, cl
    r10 = t123;

    // 0x142680361: xor r10, r15
    r10 = t124;

    // 0x142680364: imul r10, r9
    r10 = t125;

    // 0x142680368: xor r11, r10
    r11 = t126;

    // 0x142680375: xor r9, r11
    r9 = t127;

    // 0x142680382: mov r12, rdx
    r12 = v5221;

    // 0x142680385: xor r12, r15
    r12 = t128;

    // 0x142680388: imul r12, r15
    r12 = t129;

    // 0x14268038c: mov rcx, r12
    rcx = v5362;

    // 0x14268038f: shr rcx, 0x3c
    rcx = t130;

    // 0x142680393: mov r11, r12
    r11 = v5362;

    // 0x142680396: shr r11, 0x20
    r11 = t131;

    // 0x14268039a: shr r11, cl
    r11 = t132;

    // 0x14268039d: xor r11, r12
    r11 = t133;

    // 0x1426803a0: imul r11, r15
    r11 = t134;

    // 0x1426803a4: xor r11, r10
    r11 = t135;

    // 0x1426803b1: mov r12, rdx
    r12 = v5221;

    // 0x1426803b4: xor r12, r15
    r12 = t136;

    // 0x1426803b7: imul r12, r15
    r12 = t137;

    // 0x1426803bb: mov rcx, r12
    rcx = v5420;

    // 0x1426803be: shr rcx, 0x3c
    rcx = t138;

    // 0x1426803c2: mov r13, r12
    r13 = v5420;

    // 0x1426803c5: shr r13, 0x20
    r13 = t139;

    // 0x1426803c9: shr r13, cl
    r13 = t140;

    // 0x1426803d6: xor rcx, r11
    rcx = t141;

    // 0x1426803d9: or rcx, r9
    rcx = t142;

    // 0x1426803dc: xor r13, r12
    r13 = t143;

    // 0x1426803df: imul r13, r15
    r13 = t144;

    // 0x1426803e3: xor r13, r10
    r13 = t145;

    // 0x1426803f0: xor r9, r13
    r9 = t146;

    // 0x1426803f3: mov r15, qword ptr [rbp - 0x28]
    r15 = v2849;

    // 0x1426803f7: imul r14, r15
    r14 = v4928;

    // 0x1426803fb: imul rax, r15
    rax = v4955;

    // 0x1426803ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v4994;

    // 0x142680403: imul r11, r15
    r11 = v5502;

    // 0x14268040b: mov r11, qword ptr [rbp - 0x10]
    r11 = v4283;

    // 0x14268040f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2879;

    // 0x142680413: and r11d, r15d
    r11 = t147;

    // 0x14268041a: imul rsi, r11
    rsi = t148;

    // 0x142680422: or r9, rcx
    r9 = t149;

    // 0x142680425: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4938;

    // 0x14268043d: sete al
    rax = t150;

    // 0x142680440: setne r8b
    r8 = t151;

    // 0x142680444: and eax, r15d
    rax = t152;

    // 0x142680447: mov r14, rax
    r14 = v5588;

    // 0x142680458: xor rdx, rax
    rdx = t153;

    // 0x14268045b: imul rdx, rax
    rdx = t154;

    // 0x14268045f: mov rcx, rdx
    rcx = v5617;

    // 0x142680462: shr rcx, 0x3c
    rcx = t155;

    // 0x142680466: mov r11, rdx
    r11 = v5617;

    // 0x142680469: shr r11, 0x20
    r11 = t156;

    // 0x14268046d: shr r11, cl
    r11 = t157;

    // 0x142680470: xor r11, rdx
    r11 = t158;

    // 0x142680473: imul r11, rax
    r11 = t159;

    // 0x142680477: xor r11, r10
    r11 = t160;

    // 0x14268047a: add rdi, rsi
    rdi = t161;

    // 0x14268047d: sub r11, rdi
    r11 = t162;

    // 0x14268048a: add rdx, r11
    rdx = t163;

    // 0x14268048d: imul rdx, r14
    rdx = t164;

    // 0x14268049b: mov r10, r12
    r10 = v5579;

    // 0x14268049e: xor r10, r9
    r10 = v5694;

    // 0x1426804a5: mov rcx, r10
    rcx = v5705;

    // 0x1426804ac: mov r11, r10
    r11 = v5705;

    // 0x1426804c0: sub r14, rdi
    r14 = t165;

    // 0x1426804c3: sub r14, rdx
    r14 = t166;

    // 0x1426804d7: mov r15, r12
    r15 = v5579;

    // 0x1426804da: xor r15, r9
    r15 = v5763;

    // 0x1426804e1: mov rcx, r15
    rcx = v5774;

    // 0x1426804e8: mov r10, r15
    r10 = v5774;

    // 0x142680506: mov r15, r12
    r15 = v5579;

    // 0x142680509: xor r15, r9
    r15 = v5821;

    // 0x142680510: mov rcx, r15
    rcx = v5832;

    // 0x142680517: mov r13, r15
    r13 = v5832;

    // 0x142680553: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2796;

    // 0x142680561: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2849;

    // 0x14268056f: imul r14, rcx
    r14 = v5744;

    // 0x142680573: mov rcx, rax
    rcx = v5863;

    // 0x142680587: mov r15, r12
    r15 = v5579;

    // 0x14268058a: mov rax, r12
    rax = v5579;

    // 0x142680594: xor r15, r9
    r15 = v5973;

    // 0x14268059b: mov rcx, r15
    rcx = v5997;

    // 0x1426805a2: mov r13, r15
    r13 = v5997;

    // 0x1426805d2: mov r12, rcx
    r12 = v6078;

    // 0x1426805df: xor rax, r9
    rax = v6082;

    // 0x1426805e6: mov rcx, rax
    rcx = v6091;

    // 0x1426805ed: mov r13, rax
    r13 = v6091;

    // 0x142680608: sub r13, rdi
    r13 = t167;

    // 0x14268060b: sub r13, rdx
    r13 = t168;

    // 0x14268060e: sub r13, r14
    r13 = t169;

    // 0x14268061b: add r10, r13
    r10 = t170;

    // 0x142680628: mov rax, qword ptr [rbp - 0x78]
    rax = v4362;

    // 0x14268062c: xor rax, r9
    rax = v6181;

    // 0x142680633: mov rcx, rax
    rcx = v6192;

    // 0x14268063a: mov r11, rax
    r11 = v6192;

    // 0x142680644: mov r15, qword ptr [rbp - 0x98]
    r15 = v4701;

    // 0x142680659: sub r11, rdi
    r11 = t171;

    // 0x142680667: sub r11, rdx
    r11 = t172;

    // 0x14268066a: sub r11, r14
    r11 = t173;

    // 0x14268066d: sub r11, r10
    r11 = v6279;

    // 0x14268067a: add rcx, r11
    rcx = t174;

    // 0x14268067d: add rbx, qword ptr [rbp - 0xc8]
    rbx = t175;

    // 0x142680684: add rbx, qword ptr [rbp - 0x68]
    rbx = t176;

    // 0x142680688: add rbx, rdx
    rbx = t177;

    // 0x14268068b: add rbx, r14
    rbx = t178;

    // 0x14268068e: add rbx, r10
    rbx = v6329;

    // 0x14268069b: add rax, rbx
    rax = t179;

    // 0x14268069e: imul rcx, r15
    rcx = v6297;

    // 0x1426806a2: add rax, rcx
    rax = t180;

    // 0x1426806a9: mov cl, byte ptr [rbp - 0x50]
    rcx = t181;

    // 0x1426806ac: or r8b, cl
    r8 = t151;

    // 0x1426806af: mov al, byte ptr [rbp - 1]
    rax = t182;

    // 0x1426806b2: or al, cl
    rax = t182;

    // 0x1426806b7: or eax, dword ptr [rbp - 0x10]
    rax = t183;

    // 0x1426806ba: movzx edi, r8b
    rdi = t184;

    // 0x1426806be: and edi, eax
    rdi = t185;

    // 0x1426806c0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2796;

    // 0x1426806cc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5566;

    // 0x1426806d3: mov rax, r8
    rax = v6437;

    // 0x1426806d9: mov r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x1426806dd: mov rdx, r14
    rdx = v6448;

    // 0x1426806e0: sub rdx, rax
    rdx = v6450;

    // 0x1426806e3: mov r13, qword ptr [rbp - 0x20]
    r13 = v5945;

    // 0x1426806e7: or rdi, r13
    rdi = t186;

    // 0x1426806ea: or rdi, r12
    rdi = v6462;

    // 0x1426806ed: imul rdx, rdi
    rdx = t187;

    // 0x1426806f1: mov r11, rdi
    r11 = v6469;

    // 0x1426806fc: mov rsi, r8
    rsi = v6437;

    // 0x142680702: sub rsi, rax
    rsi = v6501;

    // 0x142680705: add rax, rdx
    rax = v6476;

    // 0x142680708: sub rsi, rdx
    rsi = t188;

    // 0x14268070b: imul rsi, r15
    rsi = v6524;

    // 0x14268070f: add rsi, rax
    rsi = t189;

    // 0x14268071c: mov edx, r14d
    rdx = t190;

    // 0x14268071f: and edx, r12d
    rdx = t191;

    // 0x142680727: mov eax, r14d
    rax = t192;

    // 0x14268072a: and eax, ebx
    rax = t193;

    // 0x14268072c: add eax, eax
    rax = t194;

    // 0x14268072e: add ebx, r14d
    rbx = t195;

    // 0x142680731: and ebx, r12d
    rbx = t196;

    // 0x142680734: neg eax
    rax = t197;

    // 0x142680736: lea ecx, [r14 + rax]
    rcx = t198;

    // 0x14268073a: add ecx, 0x2ca70c
    rcx = t199;

    // 0x142680740: and ecx, r12d
    rcx = t200;

    // 0x142680743: mov rax, r14
    rax = v6448;

    // 0x142680746: shr rax, 0x17
    rax = t201;

    // 0x14268074a: mov r10d, eax
    r10 = t202;

    // 0x14268074d: and r10d, r12d
    r10 = t203;

    // 0x142680750: mov rsi, r14
    rsi = v6448;

    // 0x142680753: shr rsi, 0x16
    rsi = t204;

    // 0x142680757: and esi, 0x1d066e
    rsi = t205;

    // 0x142680761: seta dil
    rdi = t206;

    // 0x142680767: adc eax, 0xe8337
    rax = t207;

    // 0x14268076c: mov edx, eax
    rdx = t207;

    // 0x14268076e: sub edx, esi
    rdx = t208;

    // 0x142680770: sub edx, edi
    rdx = t209;

    // 0x142680772: mov ebx, edx
    rbx = t209;

    // 0x142680774: shl rdx, 0x17
    rdx = t210;

    // 0x142680778: or rcx, rdx
    rcx = t211;

    // 0x14268077b: and ebx, r12d
    rbx = t212;

    // 0x14268077e: mov rdx, r14
    rdx = v6448;

    // 0x142680781: shr rdx, 0x2e
    rdx = t213;

    // 0x142680785: mov r8, r14
    r8 = v6448;

    // 0x142680788: shr r8, 0x2d
    r8 = t214;

    // 0x14268078c: and r8d, 0x1eee6
    r8 = t215;

    // 0x142680793: and eax, r12d
    rax = t216;

    // 0x142680799: or esi, edi
    rsi = t217;

    // 0x14268079b: sete r9b
    r9 = t218;

    // 0x14268079f: and r9d, edi
    r9 = t219;

    // 0x1426807a6: seta sil
    rsi = t220;

    // 0x1426807aa: or esi, r9d
    rsi = t221;

    // 0x1426807ad: or esi, r8d
    rsi = t222;

    // 0x1426807b3: adc edx, 0
    rdx = t223;

    // 0x1426807b6: sub edx, esi
    rdx = t224;

    // 0x1426807b8: add edx, 0xf773
    rdx = t225;

    // 0x1426807be: shl rdx, 0x2e
    rdx = t226;

    // 0x1426807cc: mov rsi, rcx
    rsi = v6736;

    // 0x1426807cf: and rsi, rax
    rsi = t227;

    // 0x1426807d2: or rsi, rdx
    rsi = t228;

    // 0x1426807d9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3344;

    // 0x1426807dd: sub rcx, rsi
    rcx = t229;

    // 0x1426807e0: imul rcx, r11
    rcx = t230;

    // 0x1426807e4: mov rax, qword ptr [rbp - 0xa0]
    rax = v3411;

    // 0x1426807eb: sub rax, rsi
    rax = t231;

    // 0x1426807f5: mov rdx, rax
    rdx = v6930;

    // 0x1426807f8: sub rdx, rcx
    rdx = t232;

    // 0x1426807fb: add rcx, rsi
    rcx = t233;

    // 0x1426807fe: imul rdx, r15
    rdx = v6951;

    // 0x142680802: add rdx, rcx
    rdx = t234;

    // 0x142680809: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3357;

    // 0x142680810: sub rdi, r14
    rdi = t235;

    // 0x142680813: mov rcx, r11
    rcx = v6480;

    // 0x142680816: mov r10, r11
    r10 = v6480;

    // 0x142680820: or rcx, r15
    rcx = t236;

    // 0x142680823: mov r9, rcx
    r9 = v7015;

    // 0x142680837: mov r8, qword ptr [rbp - 0x58]
    r8 = v3437;

    // 0x14268083b: mov rsi, r8
    rsi = v7037;

    // 0x14268083e: xor rsi, rdx
    rsi = t237;

    // 0x142680841: imul rsi, rdx
    rsi = t238;

    // 0x142680845: mov rcx, rsi
    rcx = v7048;

    // 0x142680848: shr rcx, 0x3c
    rcx = t239;

    // 0x14268084c: mov rax, rsi
    rax = v7048;

    // 0x14268084f: shr rax, 0x20
    rax = t240;

    // 0x142680853: shr rax, cl
    rax = t241;

    // 0x142680856: mov rcx, rdi
    rcx = v6992;

    // 0x142680859: imul rcx, r9
    rcx = t242;

    // 0x142680861: add rcx, r14
    rcx = t243;

    // 0x14268086b: xor rax, rsi
    rax = t244;

    // 0x14268086e: imul rax, rdx
    rax = t245;

    // 0x14268087c: mov rsi, r8
    rsi = v7037;

    // 0x14268087f: xor rsi, rdx
    rsi = t246;

    // 0x142680882: imul rsi, rdx
    rsi = t247;

    // 0x142680886: mov rcx, rsi
    rcx = v7135;

    // 0x142680889: shr rcx, 0x3c
    rcx = t248;

    // 0x14268088d: mov rdi, rsi
    rdi = v7135;

    // 0x142680890: shr rdi, 0x20
    rdi = t249;

    // 0x142680894: shr rdi, cl
    rdi = t250;

    // 0x142680897: xor rdi, rsi
    rdi = t251;

    // 0x14268089a: imul rdi, rdx
    rdi = t252;

    // 0x14268089e: xor rdi, rax
    rdi = t253;

    // 0x1426808af: xor rax, rdi
    rax = t254;

    // 0x1426808bc: add rdi, rax
    rdi = t255;

    // 0x1426808bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3370;

    // 0x1426808c6: sub rcx, r8
    rcx = t256;

    // 0x1426808c9: imul rcx, r9
    rcx = t257;

    // 0x1426808cd: add rcx, r8
    rcx = t258;

    // 0x1426808d7: mov esi, edi
    rsi = t259;

    // 0x1426808d9: and esi, r12d
    rsi = t260;

    // 0x1426808dc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x1426808e0: lea eax, [rdi + rcx]
    rax = t261;

    // 0x1426808e3: and eax, r12d
    rax = t262;

    // 0x1426808e6: mov rdx, rcx
    rdx = v7256;

    // 0x1426808e9: mov r14, rcx
    r14 = v7256;

    // 0x1426808f0: mov r9, rdx
    r9 = v7273;

    // 0x1426808fa: mov r8, rdi
    r8 = v7204;

    // 0x1426808fd: shr r8, 0x17
    r8 = t263;

    // 0x142680901: mov edx, r8d
    rdx = t264;

    // 0x142680904: and edx, r12d
    rdx = t265;

    // 0x14268090b: seta cl
    rcx = t266;

    // 0x14268090e: lea esi, [rcx + r9]
    rsi = t267;

    // 0x142680912: add r8d, esi
    r8 = t268;

    // 0x142680915: mov ebx, r8d
    rbx = t268;

    // 0x142680918: shl r8, 0x17
    r8 = t269;

    // 0x14268091c: or rax, r8
    rax = t270;

    // 0x14268091f: and ebx, r12d
    rbx = t271;

    // 0x142680922: mov r8, r14
    r8 = v7271;

    // 0x142680930: shr rdi, 0x2e
    rdi = t272;

    // 0x142680934: add edi, r8d
    rdi = t273;

    // 0x14268093c: seta r8b
    r8 = t274;

    // 0x142680948: sete dl
    rdx = t275;

    // 0x14268094b: and edx, ecx
    rdx = t276;

    // 0x14268094d: or edx, r8d
    rdx = t277;

    // 0x142680950: add edx, edi
    rdx = t278;

    // 0x142680952: shl rdx, 0x2e
    rdx = t279;

    // 0x142680960: and rax, r12
    rax = t280;

    // 0x142680963: or rax, rdx
    rax = t281;

    // 0x142680966: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4260;

    // 0x14268096d: or rsi, qword ptr [rbp - 0x88]
    rsi = t282;

    // 0x14268097e: mov rcx, rax
    rcx = v7476;

    // 0x142680981: imul rcx, rdx
    rcx = t283;

    // 0x142680985: or rsi, qword ptr [rbp - 0x90]
    rsi = t284;

    // 0x14268098c: setne bl
    rbx = t285;

    // 0x142680999: imul rsi, rax
    rsi = t286;

    // 0x14268099d: mov rax, r14
    rax = v7271;

    // 0x1426809a4: or bl, byte ptr [rbp - 0x50]
    rbx = t285;

    // 0x1426809a7: movzx edx, bl
    rdx = t287;

    // 0x1426809ae: or rdx, qword ptr [rbp - 0x18]
    rdx = t288;

    // 0x1426809b2: add rax, rsi
    rax = t289;

    // 0x1426809b5: add rsi, r14
    rsi = t290;

    // 0x1426809b8: imul rdx, rsi
    rdx = t291;

    // 0x1426809bc: add rcx, rdx
    rcx = t292;

    // 0x1426809bf: sub rax, rdx
    rax = t293;

    // 0x1426809c2: sub rsi, rdx
    rsi = t294;

    // 0x1426809c5: imul rax, r13
    rax = v7578;

    // 0x1426809c9: add rcx, rax
    rcx = t295;

    // 0x1426809cc: sub rsi, rax
    rsi = t296;

    // 0x1426809cf: mov rax, qword ptr [rbp - 0xe0]
    rax = v6122;

    // 0x1426809d6: or rax, r15
    rax = v6223;

    // 0x1426809e0: imul rsi, rax
    rsi = v7606;

    // 0x1426809e4: add rsi, rcx
    rsi = t297;

    // 0x1426809ee: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5566;

    // 0x1426809ff: mov rdx, r11
    rdx = v7657;

    // 0x142680a37: or r14, rdi
    r14 = v7738;

    // 0x142680a3d: mov rdi, r11
    rdi = v7657;

    // 0x142680a8b: or r14, rdx
    r14 = v7900;

    // 0x142680a91: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3424;

    // 0x142680a98: or eax, ecx
    rax = t298;

    // 0x142680a9a: lea r15d, [r11 + rcx]
    r15 = t299;

    // 0x142680a9e: mov esi, r15d
    rsi = t299;

    // 0x142680aa4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3385;

    // 0x142680aab: sub rax, r14
    rax = v7946;

    // 0x142680aae: imul rax, r10
    rax = t300;

    // 0x142680ac3: and esi, edx
    rsi = t301;

    // 0x142680ac8: mov rax, rcx
    rax = v7923;

    // 0x142680acb: shr rax, 0x16
    rax = t302;

    // 0x142680acf: mov rdi, r11
    rdi = v7657;

    // 0x142680adc: lea r8d, [rdi + rax]
    r8 = t303;

    // 0x142680ae0: or edi, eax
    rdi = t304;

    // 0x142680ae7: seta r10b
    r10 = t305;

    // 0x142680af1: seta r13b
    r13 = t306;

    // 0x142680af5: add r8d, r10d
    r8 = t307;

    // 0x142680af8: mov esi, r8d
    rsi = t307;

    // 0x142680afb: and esi, edx
    rsi = t308;

    // 0x142680afd: sub r8d, edi
    r8 = t309;

    // 0x142680b00: sub r8d, r13d
    r8 = t310;

    // 0x142680b03: and edx, r8d
    rdx = t311;

    // 0x142680b06: shl r8, 0x16
    r8 = t312;

    // 0x142680b0a: or r15, r8
    r15 = v8114;

    // 0x142680b0d: mov r8, rcx
    r8 = v7923;

    // 0x142680b10: shr r8, 0x2c
    r8 = t313;

    // 0x142680b1b: or ebx, r8d
    rbx = t314;

    // 0x142680b23: seta cl
    rcx = t315;

    // 0x142680b26: add eax, r10d
    rax = t316;

    // 0x142680b31: sete r9b
    r9 = t317;

    // 0x142680b35: and r9d, r10d
    r9 = t318;

    // 0x142680b38: or r9d, ecx
    r9 = t319;

    // 0x142680b3f: seta al
    rax = t320;

    // 0x142680b42: add edi, r13d
    rdi = t321;

    // 0x142680b45: neg edi
    rdi = t322;

    // 0x142680b4f: sete cl
    rcx = t323;

    // 0x142680b52: and ecx, r13d
    rcx = t324;

    // 0x142680b55: or ecx, eax
    rcx = t325;

    // 0x142680b57: add ecx, ebx
    rcx = t326;

    // 0x142680b59: add r11d, r8d
    r11 = t327;

    // 0x142680b5c: add r11d, r9d
    r11 = t328;

    // 0x142680b5f: sub r11d, ecx
    r11 = t329;

    // 0x142680b6c: and r12, r15
    r12 = t330;

    // 0x142680b6f: shl r11, 0x2c
    r11 = t331;

    // 0x142680b73: or r12, r11
    r12 = t332;

    // 0x142680b76: mov rdi, r12
    rdi = v8331;

    // 0x142680b79: sub rdi, r14
    rdi = v8338;

    // 0x142680b7c: mov rax, qword ptr [rbp - 0xb8]
    rax = v7956;

    // 0x142680b83: sub rdi, rax
    rdi = t333;

    // 0x142680b86: mov r13, qword ptr [rbp - 0x98]
    r13 = v6223;

    // 0x142680b8d: imul rdi, r13
    rdi = v8350;

    // 0x142680b91: add rdi, rax
    rdi = t334;

    // 0x142680b94: add rdi, r14
    rdi = v8364;

    // 0x142680ba1: xor rcx, qword ptr [rbp - 0x80]
    rcx = t335;

    // 0x142680baf: add r14, rcx
    r14 = t336;

    // 0x142680bb2: mov r10, qword ptr [rbp - 0x100]
    r10 = v3398;

    // 0x142680bb9: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3707;

    // 0x142680bc0: sub r15, r10
    r15 = v8401;

    // 0x142680bc3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5167;

    // 0x142680bc7: imul rsi, r15
    rsi = v8403;

    // 0x142680bcb: mov edx, r14d
    rdx = t337;

    // 0x142680bd3: and edx, ecx
    rdx = t338;

    // 0x142680bd5: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x142680bd9: lea r9d, [r14 + rax]
    r9 = t339;

    // 0x142680bdd: and r9d, ecx
    r9 = t340;

    // 0x142680be0: mov r8, r14
    r8 = v8391;

    // 0x142680be3: shr r8, 0x17
    r8 = t341;

    // 0x142680be7: mov ebx, r8d
    rbx = t342;

    // 0x142680bea: and ebx, ecx
    rbx = t343;

    // 0x142680bf7: seta cl
    rcx = t344;

    // 0x142680bfa: mov rax, qword ptr [rbp - 0x118]
    rax = v7273;

    // 0x142680c01: add eax, ecx
    rax = t345;

    // 0x142680c03: add r8d, eax
    r8 = t346;

    // 0x142680c06: and r11d, r8d
    r11 = t347;

    // 0x142680c09: shl r8, 0x17
    r8 = t348;

    // 0x142680c0d: or r9, r8
    r9 = t349;

    // 0x142680c10: shr r14, 0x2e
    r14 = t350;

    // 0x142680c14: add r14d, dword ptr [rbp - 0x110]
    r14 = t351;

    // 0x142680c20: seta dl
    rdx = t352;

    // 0x142680c23: mov r8, qword ptr [rbp - 0x150]
    r8 = v4975;

    // 0x142680c2a: mov r11, qword ptr [rbp - 0x30]
    r11 = v5504;

    // 0x142680c2e: mov rbx, qword ptr [rbp - 0x148]
    rbx = v5115;

    // 0x142680c41: sete r8b
    r8 = t353;

    // 0x142680c45: and r8d, ecx
    r8 = t354;

    // 0x142680c48: or r8d, edx
    r8 = t355;

    // 0x142680c4b: add r8d, r14d
    r8 = t356;

    // 0x142680c58: and r9, rax
    r9 = t357;

    // 0x142680c5b: shl r8, 0x2e
    r8 = t358;

    // 0x142680c5f: or r9, r8
    r9 = t359;

    // 0x142680c70: imul rcx, r9
    rcx = t360;

    // 0x142680c74: mov r9, r10
    r9 = v8399;

    // 0x142680c77: lea rdx, [rsi + r10]
    rdx = v8413;

    // 0x142680c7f: sub rcx, rdx
    rcx = t361;

    // 0x142680c82: mov r14, qword ptr [rbp - 0x10]
    r14 = v5524;

    // 0x142680c86: imul rcx, r14
    rcx = t362;

    // 0x142680c8a: add rsi, rcx
    rsi = t363;

    // 0x142680c8d: mov r8, r15
    r8 = v8403;

    // 0x142680c90: sub r8, rsi
    r8 = t364;

    // 0x142680c93: mov r15, qword ptr [rbp - 0x18]
    r15 = v5588;

    // 0x142680c97: imul r8, r15
    r8 = t365;

    // 0x142680c9b: add rsi, r8
    rsi = t366;

    // 0x142680c9e: sub r9, rsi
    r9 = t367;

    // 0x142680ca1: imul r9, qword ptr [rbp - 0x20]
    r9 = v8700;

    // 0x142680ca6: add rsi, r9
    rsi = t368;

    // 0x142680ca9: neg rsi
    rsi = t369;

    // 0x142680cac: imul rsi, qword ptr [rbp - 0x88]
    rsi = v8720;

    // 0x142680cb4: add rcx, rdx
    rcx = t370;

    // 0x142680cb7: add rcx, r8
    rcx = t371;

    // 0x142680cba: add rcx, r9
    rcx = t372;

    // 0x142680cbd: add rcx, rsi
    rcx = t373;

    // 0x142680cc0: mov r9, qword ptr [rbp - 0x68]
    r9 = v7022;

    // 0x142680cc4: imul r9, qword ptr [rbp - 0xa0]
    r9 = t374;

    // 0x142680ccc: add r9, qword ptr [rbp - 0x70]
    r9 = t375;

    // 0x142680cda: mov r11, qword ptr [rbp - 0x38]
    r11 = v2796;

    // 0x142680cee: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3424;

    // 0x142680cf5: add r8, rsi
    r8 = t376;

    // 0x142680cf8: imul r8, qword ptr [rbp - 0x108]
    r8 = t377;

    // 0x142680d00: sub rsi, r8
    rsi = t378;

    // 0x142680d03: add rsi, r12
    rsi = t379;

    // 0x142680d06: add r8, rdx
    r8 = t380;

    // 0x142680d13: add rax, r8
    rax = t381;

    // 0x142680d16: imul rsi, r13
    rsi = v8821;

    // 0x142680d1a: add rax, rsi
    rax = t382;

    // 0x142680d1d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6060;

    // 0x142680d2b: mov r8, qword ptr [rbp - 0x120]
    r8 = v5579;

    // 0x142680d32: mov r10, qword ptr [rbp - 0x58]
    r10 = v3437;

    // 0x142680d36: sub r8, r10
    r8 = t383;

    // 0x142680d3c: mov sil, byte ptr [rbp - 1]
    rsi = t384;

    // 0x142680d40: or sil, bl
    rsi = t384;

    // 0x142680d4a: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x142680d51: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6359;

    // 0x142680d59: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6536;

    // 0x142680d62: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6971;

    // 0x142680d6b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7094;

    // 0x142680d77: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7226;

    // 0x142680d86: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7638;

    // 0x142680db5: setne cl
    rcx = t385;

    // 0x142680dc2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5167;

    // 0x142680dc6: imul rax, rdx
    rax = v9024;

    // 0x142680dd4: imul r9, rdx
    r9 = v9032;

    // 0x142680dd8: and edx, dword ptr [rbp - 0x50]
    rdx = t386;

    // 0x142680ddb: or edx, r15d
    rdx = t387;

    // 0x142680de2: and esi, edx
    rsi = t388;

    // 0x142680de4: or cl, bl
    rcx = t385;

    // 0x142680de9: and ecx, esi
    rcx = t389;

    // 0x142680deb: or ecx, r13d
    rcx = t390;

    // 0x142680dee: imul rcx, r8
    rcx = t391;

    // 0x142680df2: add rcx, r10
    rcx = t392;

    // 0x142680e0a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3772;

    // 0x142680e11: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3383;

    // 0x142680e18: add rcx, r11
    rcx = t393;

    // 0x142680e1b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5145;

    // 0x142680e22: sub rdx, rcx
    rdx = t394;

    // 0x142680e25: mov r10, rcx
    r10 = v9125;

    // 0x142680e32: add rdi, rdx
    rdi = t395;

    // 0x142680e42: imul rdi, r14
    rdi = t396;

    // 0x142680e54: mov rbx, r9
    rbx = v9034;

    // 0x142680e57: imul rdx, r14
    rdx = t397;

    // 0x142680e5b: mov r9, r14
    r9 = v8662;

    // 0x142680e5e: mov r14, qword ptr [rbp - 0x20]
    r14 = v5945;

    // 0x142680e62: or r9, r14
    r9 = t398;

    // 0x142680e65: imul r9, r8
    r9 = t399;

    // 0x142680e76: add r8, r9
    r8 = t400;

    // 0x142680e81: add r10, rdi
    r10 = t401;

    // 0x142680e8e: sub rsi, r10
    rsi = t402;

    // 0x142680e91: mov r8, qword ptr [rbp - 0xc8]
    r8 = t403;

    // 0x142680e98: add r8, r11
    r8 = t404;

    // 0x142680e9b: add r8, rdi
    r8 = t405;

    // 0x142680ea8: add rdi, r8
    rdi = t406;

    // 0x142680eab: imul rsi, r14
    rsi = v9233;

    // 0x142680eaf: add rdi, rsi
    rdi = t407;

    // 0x142680eba: mov r8, rbx
    r8 = v9173;

    // 0x142680ebd: sub r8, rdx
    r8 = t408;

    // 0x142680eca: lea rdi, [r8 + rsi]
    rdi = t409;

    // 0x142680ece: imul rdi, r15
    rdi = t410;

    // 0x142680ed2: sub r8, rdi
    r8 = t411;

    // 0x142680ed5: add rcx, r8
    rcx = t412;

    // 0x142680ed8: imul rcx, r14
    rcx = v9318;

    // 0x142680edc: sub r8, rcx
    r8 = t413;

    // 0x142680edf: add rsi, r8
    rsi = t414;

    // 0x142680eea: sub r8, rsi
    r8 = v9330;

    // 0x142680eed: mov r10, r8
    r10 = v9350;

    // 0x142680efa: add r8, r10
    r8 = t415;

    // 0x142680efd: imul r8, r13
    r8 = v9362;

    // 0x142680f04: add rax, rdx
    rax = t416;

    // 0x142680f07: add rax, rdi
    rax = t417;

    // 0x142680f0a: add rax, rcx
    rax = t418;

    // 0x142680f0d: add rax, rsi
    rax = v9398;

    // 0x142680f10: add rax, r8
    rax = t419;

    // 0x142680f13: add rax, qword ptr [rbp - 0x28]
    rax = t420;

    // 0x142680f21: add rcx, rax
    rcx = t421;

    // 0x142680f2b: pop rbp
    rbp = v2057;

    // 0x14040fb67: mov rsp, r12
    rsp = v8898;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8913;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8926;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8939;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8952;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8372;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8756;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8770;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8851;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9093;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9472;

    // 0x14014ff7b: mov rax, rcx
    rax = v9466;

    // 0x14014ff88: mov r10, rsi
    r10 = v9600;

    // 0x14014ff8b: imul r10, r8
    r10 = t422;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9608;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t423;

    // 0x14014ff96: mov rcx, r10
    rcx = v9608;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t424;

    // 0x14014ff9d: shr rbx, cl
    rbx = t425;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9522;

    // 0x14014ffa3: xor rbx, r10
    rbx = t426;

    // 0x14014ffa6: imul rbx, r8
    rbx = t427;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t428;

    // 0x14014ffad: shl rax, 0x30
    rax = t429;

    // 0x14014ffb1: or rax, r9
    rax = t430;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t431;

    // 0x14014ffc9: neg rcx
    rcx = t432;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t433;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t434;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t435;

    // 0x14014fff8: imul rdx, rbx
    rdx = t436;

    // 0x140150003: sub r9, rdx
    r9 = t437;

    // 0x140150006: mov rdx, rax
    rdx = v9664;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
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
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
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
    *(uint8_t*)0x7fff001fee97 = t452;
    *(uint8_t*)0x7fff001fee96 = t453;
    *(uint8_t*)0x7fff001fee95 = t454;
    *(uint8_t*)0x7fff001fee94 = t455;
    *(uint8_t*)0x7fff001fee93 = t456;
    *(uint8_t*)0x7fff001fee92 = t457;
    *(uint8_t*)0x7fff001fee91 = t458;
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
    *(uint8_t*)0x7fff001feecf = t459;
    *(uint8_t*)0x7fff001feece = t460;
    *(uint8_t*)0x7fff001feecd = t461;
    *(uint8_t*)0x7fff001feecc = t462;
    *(uint8_t*)0x7fff001feecb = t463;
    *(uint8_t*)0x7fff001feeca = t464;
    *(uint8_t*)0x7fff001feec9 = t465;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t480;
    *(uint8_t*)0x7fff001fef3e = t481;
    *(uint8_t*)0x7fff001fef3d = t482;
    *(uint8_t*)0x7fff001fef3c = t483;
    *(uint8_t*)0x7fff001fef3b = t484;
    *(uint8_t*)0x7fff001fef3a = t485;
    *(uint8_t*)0x7fff001fef39 = t486;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t487;
    *(uint8_t*)0x7fff001fef46 = t488;
    *(uint8_t*)0x7fff001fef45 = t489;
    *(uint8_t*)0x7fff001fef44 = t490;
    *(uint8_t*)0x7fff001fef43 = t491;
    *(uint8_t*)0x7fff001fef42 = t492;
    *(uint8_t*)0x7fff001fef41 = t493;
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
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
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
    *(uint8_t*)0x7fff001fef97 = t501;
    *(uint8_t*)0x7fff001fef96 = t502;
    *(uint8_t*)0x7fff001fef95 = t503;
    *(uint8_t*)0x7fff001fef94 = t504;
    *(uint8_t*)0x7fff001fef93 = t505;
    *(uint8_t*)0x7fff001fef92 = t506;
    *(uint8_t*)0x7fff001fef91 = t507;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t508;
    *(uint8_t*)0x7fff001fef9e = t509;
    *(uint8_t*)0x7fff001fef9d = t510;
    *(uint8_t*)0x7fff001fef9c = t511;
    *(uint8_t*)0x7fff001fef9b = t512;
    *(uint8_t*)0x7fff001fef9a = t513;
    *(uint8_t*)0x7fff001fef99 = t514;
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
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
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

    // 0x1403e72ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e5e9c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e5e9d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14267fabc: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14267fadc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xc9;
    *(uint8_t*)0x7fff001fedfe = 0x83;
    *(uint8_t*)0x7fff001fedfd = 0xfc;
    *(uint8_t*)0x7fff001fedfc = 0xdf;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x14267faf7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x167c4dfca864cc49;

    // 0x14267fafa: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14267fb0a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x167c4dfca864cc4a;

    // 0x14267fb10: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2849;

    // 0x14267fb20: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa1c4768228d1eb32;

    // 0x14267fb27: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x14267fb35: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa1c4768228d1eb31;

    // 0x14267fb4a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14267fbd6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v3089;

    // 0x14267fc23: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14267fc9a: cmp r11, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x14267fca2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t537;
    *(uint8_t*)0x7fff001fedf6 = t538;
    *(uint8_t*)0x7fff001fedf5 = t539;
    *(uint8_t*)0x7fff001fedf4 = t540;
    *(uint8_t*)0x7fff001fedf3 = t541;
    *(uint8_t*)0x7fff001fedf2 = t542;
    *(uint8_t*)0x7fff001fedf1 = t543;
    *(uint64_t*)0x7fff001fedf0 = v3344;

    // 0x14267fcab: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t544;
    *(uint8_t*)0x7fff001fed8e = t545;
    *(uint8_t*)0x7fff001fed8d = t546;
    *(uint8_t*)0x7fff001fed8c = t547;
    *(uint8_t*)0x7fff001fed8b = t548;
    *(uint8_t*)0x7fff001fed8a = t549;
    *(uint8_t*)0x7fff001fed89 = t550;
    *(uint64_t*)0x7fff001fed88 = v3357;

    // 0x14267fcba: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t551;
    *(uint8_t*)0x7fff001fed86 = t552;
    *(uint8_t*)0x7fff001fed85 = t553;
    *(uint8_t*)0x7fff001fed84 = t554;
    *(uint8_t*)0x7fff001fed83 = t555;
    *(uint8_t*)0x7fff001fed82 = t556;
    *(uint8_t*)0x7fff001fed81 = t557;
    *(uint64_t*)0x7fff001fed80 = v3370;

    // 0x14267fcd1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t558;
    *(uint8_t*)0x7fff001fed7e = t559;
    *(uint8_t*)0x7fff001fed7d = t560;
    *(uint8_t*)0x7fff001fed7c = t561;
    *(uint8_t*)0x7fff001fed7b = t562;
    *(uint8_t*)0x7fff001fed7a = t563;
    *(uint8_t*)0x7fff001fed79 = t564;
    *(uint64_t*)0x7fff001fed78 = v3385;

    // 0x14267fce0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3398;

    // 0x14267fcef: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v3411;

    // 0x14267fcfe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t572;
    *(uint8_t*)0x7fff001fed46 = t573;
    *(uint8_t*)0x7fff001fed45 = t574;
    *(uint8_t*)0x7fff001fed44 = t575;
    *(uint8_t*)0x7fff001fed43 = t576;
    *(uint8_t*)0x7fff001fed42 = t577;
    *(uint8_t*)0x7fff001fed41 = t578;
    *(uint64_t*)0x7fff001fed40 = v3424;

    // 0x14267fd0d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t579;
    *(uint8_t*)0x7fff001fedde = t580;
    *(uint8_t*)0x7fff001feddd = t581;
    *(uint8_t*)0x7fff001feddc = t582;
    *(uint8_t*)0x7fff001feddb = t583;
    *(uint8_t*)0x7fff001fedda = t584;
    *(uint8_t*)0x7fff001fedd9 = t585;
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x14267fd15: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3450;

    // 0x14267fd26: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fed67 = t544;
    *(uint8_t*)0x7fff001fed66 = t545;
    *(uint8_t*)0x7fff001fed65 = t546;
    *(uint8_t*)0x7fff001fed64 = t547;
    *(uint8_t*)0x7fff001fed63 = t548;
    *(uint8_t*)0x7fff001fed62 = t549;
    *(uint8_t*)0x7fff001fed61 = t550;
    *(uint64_t*)0x7fff001fed60 = v3357;

    // 0x14267fd6d: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001fed67 = t551;
    *(uint8_t*)0x7fff001fed66 = t552;
    *(uint8_t*)0x7fff001fed65 = t553;
    *(uint8_t*)0x7fff001fed64 = t554;
    *(uint8_t*)0x7fff001fed63 = t555;
    *(uint8_t*)0x7fff001fed62 = t556;
    *(uint8_t*)0x7fff001fed61 = t557;
    *(uint64_t*)0x7fff001fed60 = v3370;

    // 0x14267fda5: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fed67 = t572;
    *(uint8_t*)0x7fff001fed66 = t573;
    *(uint8_t*)0x7fff001fed65 = t574;
    *(uint8_t*)0x7fff001fed64 = t575;
    *(uint8_t*)0x7fff001fed63 = t576;
    *(uint8_t*)0x7fff001fed62 = t577;
    *(uint8_t*)0x7fff001fed61 = t578;
    *(uint64_t*)0x7fff001fed60 = v3424;

    // 0x14267fddd: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed67 = t565;
    *(uint8_t*)0x7fff001fed66 = t566;
    *(uint8_t*)0x7fff001fed65 = t567;
    *(uint8_t*)0x7fff001fed64 = t568;
    *(uint8_t*)0x7fff001fed63 = t569;
    *(uint8_t*)0x7fff001fed62 = t570;
    *(uint8_t*)0x7fff001fed61 = t571;
    *(uint64_t*)0x7fff001fed60 = v3411;

    // 0x14267fe0e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x5c;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0xfb;
    *(uint8_t*)0x7fff001fed3c = 0xef;
    *(uint8_t*)0x7fff001fed3b = 0x49;
    *(uint8_t*)0x7fff001fed3a = 0xfc;
    *(uint8_t*)0x7fff001fed39 = 0xe6;
    *(uint64_t*)0x7fff001fed38 = v3707;

    // 0x14267fe36: mov qword ptr [rsi + r8], rdx
    *(uint64_t*)0x7fff001fed60 = v3739;

    // 0x14267fe3d: and r13d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x14267fe45: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t587;
    *(uint8_t*)0x7fff001fed4e = t588;
    *(uint8_t*)0x7fff001fed4d = t589;
    *(uint8_t*)0x7fff001fed4c = t590;
    *(uint8_t*)0x7fff001fed4b = t591;
    *(uint8_t*)0x7fff001fed4a = t592;
    *(uint8_t*)0x7fff001fed49 = t593;
    *(uint64_t*)0x7fff001fed48 = v3772;

    // 0x14267fe7d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3383;

    // 0x14267fe9e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3868;

    // 0x14267ff24: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t594;
    *(uint8_t*)0x7fff001fedae = t595;
    *(uint8_t*)0x7fff001fedad = t596;
    *(uint8_t*)0x7fff001fedac = t597;
    *(uint8_t*)0x7fff001fedab = t598;
    *(uint8_t*)0x7fff001fedaa = t599;
    *(uint8_t*)0x7fff001feda9 = t600;
    *(uint64_t*)0x7fff001feda8 = v4020;

    // 0x14267ff5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t601;
    *(uint8_t*)0x7fff001fedee = t602;
    *(uint8_t*)0x7fff001feded = t603;
    *(uint8_t*)0x7fff001fedec = t604;
    *(uint8_t*)0x7fff001fedeb = t605;
    *(uint8_t*)0x7fff001fedea = t606;
    *(uint8_t*)0x7fff001fede9 = t607;
    *(uint64_t*)0x7fff001fede8 = v4007;

    // 0x14267ff6b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint8_t*)0x7fff001feda3 = t612;
    *(uint8_t*)0x7fff001feda2 = t613;
    *(uint8_t*)0x7fff001feda1 = t614;
    *(uint64_t*)0x7fff001feda0 = v4111;

    // 0x14267ff72: add qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t615;
    *(uint8_t*)0x7fff001fed6e = t616;
    *(uint8_t*)0x7fff001fed6d = t617;
    *(uint8_t*)0x7fff001fed6c = t618;
    *(uint8_t*)0x7fff001fed6b = t619;
    *(uint8_t*)0x7fff001fed6a = t620;
    *(uint8_t*)0x7fff001fed69 = t621;
    *(uint64_t*)0x7fff001fed68 = t403;

    // 0x14267ff89: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4150;

    // 0x14267ffc9: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fed67 = 0x5c;
    *(uint8_t*)0x7fff001fed66 = 0xda;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0xfc;
    *(uint8_t*)0x7fff001fed61 = 0xe6;
    *(uint64_t*)0x7fff001fed60 = v4227;

    // 0x14267ffe4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t622;
    *(uint8_t*)0x7fff001fecf6 = t623;
    *(uint8_t*)0x7fff001fecf5 = t624;
    *(uint8_t*)0x7fff001fecf4 = t625;
    *(uint8_t*)0x7fff001fecf3 = t626;
    *(uint8_t*)0x7fff001fecf2 = t627;
    *(uint8_t*)0x7fff001fecf1 = t628;
    *(uint64_t*)0x7fff001fecf0 = v4260;

    // 0x14267fff3: and ecx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x14267fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t630;
    *(uint8_t*)0x7fff001fee26 = t631;
    *(uint8_t*)0x7fff001fee25 = t632;
    *(uint8_t*)0x7fff001fee24 = t633;
    *(uint8_t*)0x7fff001fee23 = t634;
    *(uint8_t*)0x7fff001fee22 = t635;
    *(uint8_t*)0x7fff001fee21 = t636;
    *(uint64_t*)0x7fff001fee20 = v4283;

    // 0x142680043: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1426800b5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4362;

    // 0x1426800e5: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4483;

    // 0x14268014f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426801f6: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v4701;

    // 0x14268021c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t637;
    *(uint8_t*)0x7fff001fee1e = t638;
    *(uint8_t*)0x7fff001fee1d = t639;
    *(uint8_t*)0x7fff001fee1c = t640;
    *(uint8_t*)0x7fff001fee1b = t641;
    *(uint8_t*)0x7fff001fee1a = t642;
    *(uint8_t*)0x7fff001fee19 = t643;
    *(uint64_t*)0x7fff001fee18 = v4938;

    // 0x142680231: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t644;
    *(uint8_t*)0x7fff001fece6 = t645;
    *(uint8_t*)0x7fff001fece5 = t646;
    *(uint8_t*)0x7fff001fece4 = t647;
    *(uint8_t*)0x7fff001fece3 = t648;
    *(uint8_t*)0x7fff001fece2 = t649;
    *(uint8_t*)0x7fff001fece1 = t650;
    *(uint64_t*)0x7fff001fece0 = v4975;

    // 0x14268023b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t651;
    *(uint8_t*)0x7fff001fee06 = t652;
    *(uint8_t*)0x7fff001fee05 = t653;
    *(uint8_t*)0x7fff001fee04 = t654;
    *(uint8_t*)0x7fff001fee03 = t655;
    *(uint8_t*)0x7fff001fee02 = t656;
    *(uint8_t*)0x7fff001fee01 = t657;
    *(uint64_t*)0x7fff001fee00 = v4994;

    // 0x1426802b1: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v5115;

    // 0x1426802c6: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t658;
    *(uint8_t*)0x7fff001fecde = t659;
    *(uint8_t*)0x7fff001fecdd = t660;
    *(uint8_t*)0x7fff001fecdc = t661;
    *(uint8_t*)0x7fff001fecdb = t662;
    *(uint8_t*)0x7fff001fecda = t663;
    *(uint8_t*)0x7fff001fecd9 = t664;
    *(uint64_t*)0x7fff001fecd8 = v5145;

    // 0x1426802d2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5167;

    // 0x142680407: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t665;
    *(uint8_t*)0x7fff001fee06 = t666;
    *(uint8_t*)0x7fff001fee05 = t667;
    *(uint8_t*)0x7fff001fee04 = t668;
    *(uint8_t*)0x7fff001fee03 = t669;
    *(uint8_t*)0x7fff001fee02 = t670;
    *(uint8_t*)0x7fff001fee01 = t671;
    *(uint64_t*)0x7fff001fee00 = v5504;

    // 0x142680413: and r11d, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x142680416: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t673;
    *(uint8_t*)0x7fff001fee26 = t674;
    *(uint8_t*)0x7fff001fee25 = t675;
    *(uint8_t*)0x7fff001fee24 = t676;
    *(uint8_t*)0x7fff001fee23 = t677;
    *(uint8_t*)0x7fff001fee22 = t678;
    *(uint8_t*)0x7fff001fee21 = t679;
    *(uint64_t*)0x7fff001fee20 = v5524;

    // 0x14268041e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t680;
    *(uint8_t*)0x7fff001fedce = t681;
    *(uint8_t*)0x7fff001fedcd = t682;
    *(uint8_t*)0x7fff001fedcc = t683;
    *(uint8_t*)0x7fff001fedcb = t684;
    *(uint8_t*)0x7fff001fedca = t685;
    *(uint8_t*)0x7fff001fedc9 = t686;
    *(uint64_t*)0x7fff001fedc8 = v5542;

    // 0x14268042d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5566;

    // 0x142680444: and eax, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x14268044a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t688;
    *(uint8_t*)0x7fff001fee1e = t689;
    *(uint8_t*)0x7fff001fee1d = t690;
    *(uint8_t*)0x7fff001fee1c = t691;
    *(uint8_t*)0x7fff001fee1b = t692;
    *(uint8_t*)0x7fff001fee1a = t693;
    *(uint8_t*)0x7fff001fee19 = t694;
    *(uint64_t*)0x7fff001fee18 = v5588;

    // 0x14268052e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x9d;
    *(uint8_t*)0x7fff001fecfe = 0x6b;
    *(uint8_t*)0x7fff001fecfd = 0xc5;
    *(uint8_t*)0x7fff001fecfc = 0x8e;
    *(uint8_t*)0x7fff001fecfb = 0x5a;
    *(uint8_t*)0x7fff001fecfa = 0x4c;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v5863;

    // 0x14268054c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x2a;
    *(uint8_t*)0x7fff001fed06 = 0x22;
    *(uint8_t*)0x7fff001fed05 = 0xbc;
    *(uint8_t*)0x7fff001fed04 = 0x83;
    *(uint8_t*)0x7fff001fed03 = 0x75;
    *(uint8_t*)0x7fff001fed02 = 0xf5;
    *(uint8_t*)0x7fff001fed01 = 0x7a;
    *(uint64_t*)0x7fff001fed00 = v5901;

    // 0x14268055c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x14268056b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x14268058d: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5579;

    // 0x1426805c8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x73;
    *(uint8_t*)0x7fff001fed0e = 0x5e;
    *(uint8_t*)0x7fff001fed0d = 0x25;
    *(uint8_t*)0x7fff001fed0c = 0x47;
    *(uint8_t*)0x7fff001fed0b = 0xea;
    *(uint8_t*)0x7fff001fed0a = 0x69;
    *(uint8_t*)0x7fff001fed09 = 0x7c;
    *(uint64_t*)0x7fff001fed08 = v6060;

    // 0x14268065c: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6122;

    // 0x1426806a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t695;
    *(uint8_t*)0x7fff001fee0e = t696;
    *(uint8_t*)0x7fff001fee0d = t697;
    *(uint8_t*)0x7fff001fee0c = t698;
    *(uint8_t*)0x7fff001fee0b = t699;
    *(uint8_t*)0x7fff001fee0a = t700;
    *(uint8_t*)0x7fff001fee09 = t701;
    *(uint64_t*)0x7fff001fee08 = v6359;

    // 0x1426806b7: or eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t702;

    // 0x1426806ba: movzx edi, r8b
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x1426806be: and edi, eax
    *(bytes<0>*)<sym> = t705;

    // 0x142680712: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t706;
    *(uint8_t*)0x7fff001fedbe = t707;
    *(uint8_t*)0x7fff001fedbd = t708;
    *(uint8_t*)0x7fff001fedbc = t709;
    *(uint8_t*)0x7fff001fedbb = t710;
    *(uint8_t*)0x7fff001fedba = t711;
    *(uint8_t*)0x7fff001fedb9 = t712;
    *(uint64_t*)0x7fff001fedb8 = v6536;

    // 0x14268071c: mov edx, r14d
    *(bytes<0>*)<sym> = t713;

    // 0x14268071f: and edx, r12d
    *(bytes<0>*)<sym> = t714;

    // 0x142680727: mov eax, r14d
    *(bytes<0>*)<sym> = t713;

    // 0x14268072a: and eax, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x14268072c: add eax, eax
    *(bytes<0>*)<sym> = t716;

    // 0x14268072e: add ebx, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x142680731: and ebx, r12d
    *(bytes<0>*)<sym> = t718;

    // 0x142680734: neg eax
    *(bytes<0>*)<sym> = t719;

    // 0x142680736: lea ecx, [r14 + rax]
    *(bytes<0>*)<sym> = t720;

    // 0x14268073a: add ecx, 0x2ca70c
    *(bytes<0>*)<sym> = t721;

    // 0x142680740: and ecx, r12d
    *(bytes<0>*)<sym> = t722;

    // 0x14268074a: mov r10d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x14268074d: and r10d, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x142680757: and esi, 0x1d066e
    *(bytes<0>*)<sym> = t725;

    // 0x14268075f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x142680765: cmp ebx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x142680767: adc eax, 0xe8337
    *(bytes<0>*)<sym> = t728;

    // 0x14268076e: sub edx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x142680770: sub edx, edi
    *(bytes<0>*)<sym> = t730;

    // 0x14268077b: and ebx, r12d
    *(bytes<0>*)<sym> = t731;

    // 0x14268078c: and r8d, 0x1eee6
    *(bytes<0>*)<sym> = t732;

    // 0x142680793: and eax, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x142680799: or esi, edi
    *(bytes<0>*)<sym> = t734;

    // 0x14268079f: and r9d, edi
    *(bytes<0>*)<sym> = t735;

    // 0x1426807a4: cmp ebx, eax
    *(bytes<0>*)<sym> = t736;

    // 0x1426807aa: or esi, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x1426807ad: or esi, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x1426807b0: cmp eax, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x1426807b3: adc edx, 0
    *(bytes<0>*)<sym> = t740;

    // 0x1426807b6: sub edx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x1426807b8: add edx, 0xf773
    *(bytes<0>*)<sym> = t742;

    // 0x1426807d5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t743;
    *(uint8_t*)0x7fff001fedc6 = t744;
    *(uint8_t*)0x7fff001fedc5 = t745;
    *(uint8_t*)0x7fff001fedc4 = t746;
    *(uint8_t*)0x7fff001fedc3 = t747;
    *(uint8_t*)0x7fff001fedc2 = t748;
    *(uint8_t*)0x7fff001fedc1 = t749;
    *(uint64_t*)0x7fff001fedc0 = v6896;

    // 0x1426807ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t750;
    *(uint8_t*)0x7fff001fed96 = t751;
    *(uint8_t*)0x7fff001fed95 = t752;
    *(uint8_t*)0x7fff001fed94 = t753;
    *(uint8_t*)0x7fff001fed93 = t754;
    *(uint8_t*)0x7fff001fed92 = t755;
    *(uint8_t*)0x7fff001fed91 = t756;
    *(uint64_t*)0x7fff001fed90 = v6930;

    // 0x142680805: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t757;
    *(uint8_t*)0x7fff001fedf6 = t758;
    *(uint8_t*)0x7fff001fedf5 = t759;
    *(uint8_t*)0x7fff001fedf4 = t760;
    *(uint8_t*)0x7fff001fedf3 = t761;
    *(uint8_t*)0x7fff001fedf2 = t762;
    *(uint8_t*)0x7fff001fedf1 = t763;
    *(uint64_t*)0x7fff001fedf0 = v6971;

    // 0x142680819: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t764;
    *(uint8_t*)0x7fff001fed2e = t765;
    *(uint8_t*)0x7fff001fed2d = t766;
    *(uint8_t*)0x7fff001fed2c = t767;
    *(uint8_t*)0x7fff001fed2b = t768;
    *(uint8_t*)0x7fff001fed2a = t769;
    *(uint8_t*)0x7fff001fed29 = t770;
    *(uint64_t*)0x7fff001fed28 = v6480;

    // 0x142680826: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6223;

    // 0x14268085d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t771;
    *(uint8_t*)0x7fff001fedce = t772;
    *(uint8_t*)0x7fff001fedcd = t773;
    *(uint8_t*)0x7fff001fedcc = t774;
    *(uint8_t*)0x7fff001fedcb = t775;
    *(uint8_t*)0x7fff001fedca = t776;
    *(uint8_t*)0x7fff001fedc9 = t777;
    *(uint64_t*)0x7fff001fedc8 = v7022;

    // 0x142680864: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t778;
    *(uint8_t*)0x7fff001fed8e = t779;
    *(uint8_t*)0x7fff001fed8d = t780;
    *(uint8_t*)0x7fff001fed8c = t781;
    *(uint8_t*)0x7fff001fed8b = t782;
    *(uint8_t*)0x7fff001fed8a = t783;
    *(uint8_t*)0x7fff001fed89 = t784;
    *(uint64_t*)0x7fff001fed88 = v7094;

    // 0x1426808a1: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t785;
    *(uint8_t*)0x7fff001fedb6 = t786;
    *(uint8_t*)0x7fff001fedb5 = t787;
    *(uint8_t*)0x7fff001fedb4 = t788;
    *(uint8_t*)0x7fff001fedb3 = t789;
    *(uint8_t*)0x7fff001fedb2 = t790;
    *(uint8_t*)0x7fff001fedb1 = t791;
    *(uint64_t*)0x7fff001fedb0 = v7175;

    // 0x1426808d0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t792;
    *(uint8_t*)0x7fff001fed86 = t793;
    *(uint8_t*)0x7fff001fed85 = t794;
    *(uint8_t*)0x7fff001fed84 = t795;
    *(uint8_t*)0x7fff001fed83 = t796;
    *(uint8_t*)0x7fff001fed82 = t797;
    *(uint8_t*)0x7fff001fed81 = t798;
    *(uint64_t*)0x7fff001fed80 = v7226;

    // 0x1426808d7: mov esi, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1426808d9: and esi, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x1426808e0: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t801;

    // 0x1426808e3: and eax, r12d
    *(bytes<0>*)<sym> = t802;

    // 0x1426808f3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xfe;
    *(uint64_t*)0x7fff001fed18 = v7273;

    // 0x142680901: mov edx, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x142680904: and edx, r12d
    *(bytes<0>*)<sym> = t804;

    // 0x142680909: cmp esi, eax
    *(bytes<0>*)<sym> = t805;

    // 0x14268090e: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t806;

    // 0x142680912: add r8d, esi
    *(bytes<0>*)<sym> = t807;

    // 0x14268091f: and ebx, r12d
    *(bytes<0>*)<sym> = t808;

    // 0x142680929: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7368;

    // 0x142680934: add edi, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x14268093a: cmp edx, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x142680942: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t811;

    // 0x14268094b: and edx, ecx
    *(bytes<0>*)<sym> = t812;

    // 0x14268094d: or edx, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x142680950: add edx, edi
    *(bytes<0>*)<sym> = t814;

    // 0x1426809a7: movzx edx, bl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x1426809aa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t817;
    *(uint8_t*)0x7fff001fede6 = t818;
    *(uint8_t*)0x7fff001fede5 = t819;
    *(uint8_t*)0x7fff001fede4 = t820;
    *(uint8_t*)0x7fff001fede3 = t821;
    *(uint8_t*)0x7fff001fede2 = t822;
    *(uint8_t*)0x7fff001fede1 = t823;
    *(uint64_t*)0x7fff001fede0 = v7530;

    // 0x1426809d9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7616;

    // 0x1426809e7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t824;
    *(uint8_t*)0x7fff001feda6 = t825;
    *(uint8_t*)0x7fff001feda5 = t826;
    *(uint8_t*)0x7fff001feda4 = t827;
    *(uint8_t*)0x7fff001feda3 = t828;
    *(uint8_t*)0x7fff001feda2 = t829;
    *(uint8_t*)0x7fff001feda1 = t830;
    *(uint64_t*)0x7fff001feda0 = v7638;

    // 0x142680a0e: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a1b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142680a58: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a61: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142680a6f: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142680a98: or eax, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x142680a9a: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t831;

    // 0x142680ab2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t832;
    *(uint8_t*)0x7fff001fed7e = t833;
    *(uint8_t*)0x7fff001fed7d = t834;
    *(uint8_t*)0x7fff001fed7c = t835;
    *(uint8_t*)0x7fff001fed7b = t836;
    *(uint8_t*)0x7fff001fed7a = t837;
    *(uint8_t*)0x7fff001fed79 = t838;
    *(uint64_t*)0x7fff001fed78 = v7956;

    // 0x142680ac3: and esi, edx
    *(bytes<0>*)<sym> = t839;

    // 0x142680adc: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t840;

    // 0x142680ae0: or edi, eax
    *(bytes<0>*)<sym> = t840;

    // 0x142680ae5: cmp ebx, esi
    *(bytes<0>*)<sym> = t841;

    // 0x142680aee: cmp r15d, esi
    *(bytes<0>*)<sym> = t841;

    // 0x142680af5: add r8d, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x142680afb: and esi, edx
    *(bytes<0>*)<sym> = t843;

    // 0x142680afd: sub r8d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x142680b00: sub r8d, r13d
    *(bytes<0>*)<sym> = t845;

    // 0x142680b03: and edx, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x142680b1b: or ebx, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x142680b20: cmp r9d, esi
    *(bytes<0>*)<sym> = t848;

    // 0x142680b26: add eax, r10d
    *(bytes<0>*)<sym> = t849;

    // 0x142680b2c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t850;

    // 0x142680b35: and r9d, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x142680b38: or r9d, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x142680b3d: cmp edx, esi
    *(bytes<0>*)<sym> = t853;

    // 0x142680b42: add edi, r13d
    *(bytes<0>*)<sym> = t854;

    // 0x142680b45: neg edi
    *(bytes<0>*)<sym> = t855;

    // 0x142680b49: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t856;

    // 0x142680b52: and ecx, r13d
    *(bytes<0>*)<sym> = t857;

    // 0x142680b55: or ecx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x142680b57: add ecx, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x142680b59: add r11d, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x142680b5c: add r11d, r9d
    *(bytes<0>*)<sym> = t860;

    // 0x142680b5f: sub r11d, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x142680bcb: mov edx, r14d
    *(bytes<0>*)<sym> = t862;

    // 0x142680bd3: and edx, ecx
    *(bytes<0>*)<sym> = t863;

    // 0x142680bd9: lea r9d, [r14 + rax]
    *(bytes<0>*)<sym> = t864;

    // 0x142680bdd: and r9d, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x142680be7: mov ebx, r8d
    *(bytes<0>*)<sym> = t866;

    // 0x142680bea: and ebx, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x142680bf4: cmp edx, r9d
    *(bytes<0>*)<sym> = t868;

    // 0x142680c01: add eax, ecx
    *(bytes<0>*)<sym> = t869;

    // 0x142680c03: add r8d, eax
    *(bytes<0>*)<sym> = t870;

    // 0x142680c06: and r11d, r8d
    *(bytes<0>*)<sym> = t871;

    // 0x142680c14: add r14d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t872;

    // 0x142680c1d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t873;

    // 0x142680c35: mov qword ptr [r11 + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8561;

    // 0x142680c3c: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t874;

    // 0x142680c45: and r8d, ecx
    *(bytes<0>*)<sym> = t875;

    // 0x142680c48: or r8d, edx
    *(bytes<0>*)<sym> = t876;

    // 0x142680c4b: add r8d, r14d
    *(bytes<0>*)<sym> = t877;

    // 0x142680d55: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t878;
    *(uint8_t*)0x7fff001fee46 = t879;
    *(uint8_t*)0x7fff001fee45 = t880;
    *(uint8_t*)0x7fff001fee44 = t881;
    *(uint8_t*)0x7fff001fee43 = t882;
    *(uint8_t*)0x7fff001fee42 = t883;
    *(uint8_t*)0x7fff001fee41 = t884;
    *(uint64_t*)0x7fff001fee40 = v8900;

    // 0x142680d5d: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t885;
    *(uint8_t*)0x7fff001fee4e = t886;
    *(uint8_t*)0x7fff001fee4d = t887;
    *(uint8_t*)0x7fff001fee4c = t888;
    *(uint8_t*)0x7fff001fee4b = t889;
    *(uint8_t*)0x7fff001fee4a = t890;
    *(uint8_t*)0x7fff001fee49 = t891;
    *(uint64_t*)0x7fff001fee48 = v8913;

    // 0x142680d66: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t892;
    *(uint8_t*)0x7fff001fee76 = t893;
    *(uint8_t*)0x7fff001fee75 = t894;
    *(uint8_t*)0x7fff001fee74 = t895;
    *(uint8_t*)0x7fff001fee73 = t896;
    *(uint8_t*)0x7fff001fee72 = t897;
    *(uint8_t*)0x7fff001fee71 = t898;
    *(uint64_t*)0x7fff001fee70 = v8926;

    // 0x142680d72: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t899;
    *(uint8_t*)0x7fff001fee96 = t900;
    *(uint8_t*)0x7fff001fee95 = t901;
    *(uint8_t*)0x7fff001fee94 = t902;
    *(uint8_t*)0x7fff001fee93 = t903;
    *(uint8_t*)0x7fff001fee92 = t904;
    *(uint8_t*)0x7fff001fee91 = t905;
    *(uint64_t*)0x7fff001fee90 = v8939;

    // 0x142680d7e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t906;
    *(uint8_t*)0x7fff001feece = t907;
    *(uint8_t*)0x7fff001feecd = t908;
    *(uint8_t*)0x7fff001feecc = t909;
    *(uint8_t*)0x7fff001feecb = t910;
    *(uint8_t*)0x7fff001feeca = t911;
    *(uint8_t*)0x7fff001feec9 = t912;
    *(uint64_t*)0x7fff001feec8 = v8952;

    // 0x142680d8d: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t913;
    *(uint8_t*)0x7fff001feeee = t914;
    *(uint8_t*)0x7fff001feeed = t915;
    *(uint8_t*)0x7fff001feeec = t916;
    *(uint8_t*)0x7fff001feeeb = t917;
    *(uint8_t*)0x7fff001feeea = t918;
    *(uint8_t*)0x7fff001feee9 = t919;
    *(uint64_t*)0x7fff001feee8 = v8965;

    // 0x142680d95: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t920;
    *(uint8_t*)0x7fff001fef2e = t921;
    *(uint8_t*)0x7fff001fef2d = t922;
    *(uint8_t*)0x7fff001fef2c = t923;
    *(uint8_t*)0x7fff001fef2b = t924;
    *(uint8_t*)0x7fff001fef2a = t925;
    *(uint8_t*)0x7fff001fef29 = t926;
    *(uint64_t*)0x7fff001fef28 = v8372;

    // 0x142680d9d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t927;
    *(uint8_t*)0x7fff001fef36 = t928;
    *(uint8_t*)0x7fff001fef35 = t929;
    *(uint8_t*)0x7fff001fef34 = t930;
    *(uint8_t*)0x7fff001fef33 = t931;
    *(uint8_t*)0x7fff001fef32 = t932;
    *(uint8_t*)0x7fff001fef31 = t933;
    *(uint64_t*)0x7fff001fef30 = v8756;

    // 0x142680da5: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t934;
    *(uint8_t*)0x7fff001fef96 = t935;
    *(uint8_t*)0x7fff001fef95 = t936;
    *(uint8_t*)0x7fff001fef94 = t937;
    *(uint8_t*)0x7fff001fef93 = t938;
    *(uint8_t*)0x7fff001fef92 = t939;
    *(uint8_t*)0x7fff001fef91 = t940;
    *(uint64_t*)0x7fff001fef90 = v8770;

    // 0x142680dad: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t941;
    *(uint8_t*)0x7fff001fef9e = t942;
    *(uint8_t*)0x7fff001fef9d = t943;
    *(uint8_t*)0x7fff001fef9c = t944;
    *(uint8_t*)0x7fff001fef9b = t945;
    *(uint8_t*)0x7fff001fef9a = t946;
    *(uint8_t*)0x7fff001fef99 = t947;
    *(uint64_t*)0x7fff001fef98 = v8851;

    // 0x142680dd8: and edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t948;

    // 0x142680ddb: or edx, r15d
    *(bytes<0>*)<sym> = t949;

    // 0x142680de2: and esi, edx
    *(bytes<0>*)<sym> = t950;

    // 0x142680de9: and ecx, esi
    *(bytes<0>*)<sym> = t951;

    // 0x142680deb: or ecx, r13d
    *(bytes<0>*)<sym> = t952;

    // 0x142680df5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t953;
    *(uint8_t*)0x7fff001fefb6 = t954;
    *(uint8_t*)0x7fff001fefb5 = t955;
    *(uint8_t*)0x7fff001fefb4 = t956;
    *(uint8_t*)0x7fff001fefb3 = t957;
    *(uint8_t*)0x7fff001fefb2 = t958;
    *(uint8_t*)0x7fff001fefb1 = t959;
    *(uint64_t*)0x7fff001fefb0 = v9093;

    // 0x142680e79: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t960;
    *(uint8_t*)0x7fff001fefde = t961;
    *(uint8_t*)0x7fff001fefdd = t962;
    *(uint8_t*)0x7fff001fefdc = t963;
    *(uint8_t*)0x7fff001fefdb = t964;
    *(uint8_t*)0x7fff001fefda = t965;
    *(uint8_t*)0x7fff001fefd9 = t966;
    *(uint64_t*)0x7fff001fefd8 = v9204;

    // 0x142680eb2: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t967;
    *(uint8_t*)0x7fff001fefe6 = t968;
    *(uint8_t*)0x7fff001fefe5 = t969;
    *(uint8_t*)0x7fff001fefe4 = t970;
    *(uint8_t*)0x7fff001fefe3 = t971;
    *(uint8_t*)0x7fff001fefe2 = t972;
    *(uint8_t*)0x7fff001fefe1 = t973;
    *(uint64_t*)0x7fff001fefe0 = v9273;

    // 0x14040fb6a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14040fb6f;

    // 0x14040fb77: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14040fb7b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t974;
    *(uint8_t*)0x7fff001feff6 = t975;
    *(uint8_t*)0x7fff001feff5 = t976;
    *(uint8_t*)0x7fff001feff4 = t977;
    *(uint8_t*)0x7fff001feff3 = t978;
    *(uint8_t*)0x7fff001feff2 = t979;
    *(uint8_t*)0x7fff001feff1 = t980;
    *(uint64_t*)0x7fff001feff0 = v9478;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t981;
    *(uint8_t*)0x7fff001fefee = t982;
    *(uint8_t*)0x7fff001fefed = t983;
    *(uint8_t*)0x7fff001fefec = t984;
    *(uint8_t*)0x7fff001fefeb = t985;
    *(uint8_t*)0x7fff001fefea = t986;
    *(uint8_t*)0x7fff001fefe9 = t987;
    *(uint64_t*)0x7fff001fefe8 = v9486;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t988;
    *(uint8_t*)0x7fff001fefe6 = t989;
    *(uint8_t*)0x7fff001fefe5 = t990;
    *(uint8_t*)0x7fff001fefe4 = t991;
    *(uint8_t*)0x7fff001fefe3 = t992;
    *(uint8_t*)0x7fff001fefe2 = t993;
    *(uint8_t*)0x7fff001fefe1 = t994;
    *(uint64_t*)0x7fff001fefe0 = v9518;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t995;
    *(uint8_t*)0x7fff001fefde = t996;
    *(uint8_t*)0x7fff001fefdd = t997;
    *(uint8_t*)0x7fff001fefdc = t998;
    *(uint8_t*)0x7fff001fefdb = t999;
    *(uint8_t*)0x7fff001fefda = t1000;
    *(uint8_t*)0x7fff001fefd9 = t1001;
    *(uint64_t*)0x7fff001fefd8 = v9516;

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
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;
```
