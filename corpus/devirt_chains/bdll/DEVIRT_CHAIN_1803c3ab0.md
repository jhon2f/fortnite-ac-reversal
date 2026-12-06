# Devirtualized pseudocode — chain bdll_1803c3ab0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3ab0` |
| seed | `0xcda9abd9394e67b1` |
| insns_emulated | `4000` |
| expected_insns | `1301` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x558cd043756a6f80` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1290 |
| raw mem_writes | 6545 |
| stmts after lifting | 2785 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xcc6fbd9484ee1d64
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x558cd043756a6f82
```

## CSE common sub-expressions

```
    t1 = (v3258 - v3045)
    t2 = (v3268 - v3219)
    t3 = (v3278 + v3270)
    t4 = (v3316 - v3045)
    t5 = (v3296 + v3318)
    t6 = (v3326 - v3219)
    t7 = (v3350 + v3342)
    t8 = (v3219 + v3045)
    t9 = (v2805 - v3045)
   t10 = (v3429 + v3318)
   t11 = (v3452 + v3444)
   t12 = (v3260 - v3487)
   t13 = (v3502 + v3494)
   t14 = (v3514 + v3318)
   t15 = (v3521 - v3487)
   t16 = (v3549 + v3541)
   t17 = (v3487 + v3045)
   t18 = (v3598 - v3045)
   t19 = (v3644 - v3017)
   t20 = (v3654 - v3635)
   t21 = (v3664 + v3656)
   t22 = (v3635 + v3017)
   t23 = (v3691 + v3699)
   t24 = (v3722 - v3017)
   t25 = (v3724 - v3635)
   t26 = (v3748 + v3740)
   t27 = (v3646 - v3816)
   t28 = (v3831 + v3823)
   t29 = (v3850 - v3017)
   t30 = (v3852 + v3843)
   t31 = (v3860 - v3816)
   t32 = (v3888 + v3880)
   t33 = (v3816 + v3017)
   t34 = (v3997 - v3642)
   t35 = zext<?>(v4147)
   t36 = zext<?>(v4158)
   t37 = (v4166 >> 0x18)
   t38 = concat(0x0, ((v4195 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4203)
   t40 = (v4212 << 0x18)
   t41 = (v4159 | v4214)
   t42 = (v4228 >> 0x30)
   t43 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4253)
   t45 = zext<?>(v4261)
   t46 = (v4262 << 0x30)
   t47 = (v4281 * v3019)
   t48 = (v4307 + v2965)
   t49 = (v4321 ^ v4319)
   t50 = (v4323 * v4319)
   t51 = (v4334 >> 0x3c)
   t52 = (v4354 >> 0x20)
   t53 = (v4356 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t54 = (v4221 & v4370)
   t55 = (v4372 | v4300)
   t56 = (v4363 ^ v4330)
   t57 = (v4386 * v4319)
   t58 = (v4399 ^ v4397)
   t59 = (v4401 * v4397)
   t60 = (v4412 >> 0x3c)
   t61 = (v4421 >> 0x20)
   t62 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t63 = (v4430 ^ v4408)
   t64 = (v4437 * v4397)
   t65 = (v4393 ^ v4444)
   t66 = (v4457 ^ v4455)
   t67 = (v4459 * v4455)
   t68 = (v4470 >> 0x3c)
   t69 = (v4479 >> 0x20)
   t70 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
   t71 = (v4495 ^ v4448)
   t72 = (v4488 ^ v4466)
   t73 = (v4504 * v4455)
   t74 = (v4511 ^ v4444)
   t75 = (v4522 ^ v4515)
   t76 = (v4531 - v4379)
   t77 = (v4524 | v4497)
   t78 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t79 = (v4559 ^ v4557)
   t80 = (v4561 * v4557)
   t81 = (v4572 >> 0x3c)
   t82 = (v4581 >> 0x20)
   t83 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t84 = (v4590 ^ v4568)
   t85 = (v4610 * v4557)
   t86 = (v4617 ^ v4444)
   t87 = concat(0x0, ((v4636 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4642)
   t89 = (v4533 * v4643)
   t90 = (v4661 + v4379)
   t91 = (v4665 - v4138)
   t92 = (v4702 & v4700)
   t93 = (0x8 + v4675)
   t94 = (v4711 & v4700)
   t95 = (v4675 >> 0x27)
   t96 = zext<?>(v4735)
   t97 = (v4736 << 0x27)
   t98 = (v4744 | v4713)
   t99 = (v4751 - v4138)
  t100 = (v4784 >> 0x27)
  t101 = (0x19 + v4782)
  t102 = (v4804 & v4700)
  t103 = zext<?>(v4821)
  t104 = (v4822 << 0x27)
  t105 = (v4806 - v4673)
  t106 = (v4837 + v4830)
  t107 = (v5213 ^ v5211)
  t108 = (v5215 * v5211)
  t109 = (v5226 >> 0x3c)
  t110 = (v5235 >> 0x20)
  t111 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t112 = (v5244 ^ v5222)
  t113 = (v5271 * v5211)
  t114 = (v5284 ^ v5282)
  t115 = (v5286 * v5282)
  t116 = (v5297 >> 0x3c)
  t117 = (v5306 >> 0x20)
  t118 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
  t119 = (v5315 ^ v5293)
  t120 = (v5322 * v5282)
  t121 = (v5329 ^ v5278)
  t122 = concat(0x0, ((v5395 == 1) ? 0x1 : 0x0))
  t123 = (v5401 ^ v5399)
  t124 = (v5403 * v5399)
  t125 = (v5414 >> 0x3c)
  t126 = (v5423 >> 0x20)
  t127 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
  t128 = (v5432 ^ v5410)
  t129 = (v5439 * v5399)
  t130 = (v5446 ^ v5278)
  t131 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
  t132 = (v5485 ^ v5483)
  t133 = (v5498 * v5483)
  t134 = (v5509 >> 0x3c)
  t135 = (v5518 >> 0x20)
  t136 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t137 = (v5527 ^ v5505)
  t138 = (v5534 * v5483)
  t139 = (v5541 ^ v5278)
  t140 = zext<?>(v5571)
  t141 = concat(0x0, ((v5567 == 1) ? 0x1 : 0x0))
  t142 = (v4782 ^ v5576)
  t143 = (v5578 * v5576)
  t144 = (v5589 >> 0x3c)
  t145 = (v5598 >> 0x20)
  t146 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
  t147 = zext<?>(v5614)
  t148 = (v5607 ^ v5585)
  t149 = (v5642 * v5576)
  t150 = (v5649 ^ v5278)
  t151 = (v4311 ^ v5689)
  t152 = (v5691 * v5689)
  t153 = (v5702 >> 0x3c)
  t154 = (v5711 >> 0x20)
  t155 = (v5715 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t156 = (v5729 + v5681)
  t157 = (v5722 ^ v5713)
  t158 = (v5759 * v5689)
  t159 = (v5766 ^ v4444)
  t160 = (v5810 + v5802)
  t161 = (v5822 ^ v5820)
  t162 = (v5824 * v5820)
  t163 = (v5835 >> 0x3c)
  t164 = (v5844 >> 0x20)
  t165 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
  t166 = (v5853 ^ v5831)
  t167 = (v5869 ^ v5867)
  t168 = (v5871 * v5867)
  t169 = (v5882 >> 0x3c)
  t170 = (v5891 >> 0x20)
  t171 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t172 = (v5860 * v5820)
  t173 = (v5900 ^ v5878)
  t174 = (v5911 * v5867)
  t175 = (v5918 ^ v5907)
  t176 = (v5931 ^ v5929)
  t177 = (v5933 * v5929)
  t178 = (v5944 >> 0x3c)
  t179 = (v5953 >> 0x20)
  t180 = (v5955 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
  t181 = (v5969 ^ v5922)
  t182 = (v5962 ^ v5940)
  t183 = (v5989 * v5929)
  t184 = (v5996 ^ v5907)
  t185 = (v6007 ^ v6000)
  t186 = (v6099 | v6016)
  t187 = concat(extract<63:8>(v6016), ((v6106 == 1) ? 0x1 : 0x0))
  t188 = (v6112 ^ v6110)
  t189 = (v6114 * v6110)
  t190 = (v6125 >> 0x3c)
  t191 = (v6134 >> 0x20)
  t192 = (v6136 >> (zext<64>(extract<7:0>(v6127)) & 0x3f))
  t193 = (v6143 ^ v6121)
  t194 = (v6150 * v6110)
  t195 = concat(extract<63:8>(v6016), 0x0)
  t196 = (v6157 ^ v5907)
  t197 = (v6175 ^ v6168)
  t198 = concat(0x0, ((v6189 == 1) ? 0x1 : 0x0))
  t199 = (v6206 ^ v6204)
  t200 = (v6208 * v6204)
  t201 = (v6219 >> 0x3c)
  t202 = (v6228 >> 0x20)
  t203 = (v6230 >> (zext<64>(extract<7:0>(v6221)) & 0x3f))
  t204 = (v6237 ^ v6215)
  t205 = (v6253 * v6204)
  t206 = (v6260 ^ v5907)
  t207 = (v6299 ^ v6295)
  t208 = (v6301 * v6295)
  t209 = (v6312 >> 0x3c)
  t210 = (v6321 >> 0x20)
  t211 = (v6323 >> (zext<64>(extract<7:0>(v6314)) & 0x3f))
  t212 = (v6337 + v6287)
  t213 = (v6330 ^ v6308)
  t214 = (v6347 * v6295)
  t215 = (v6360 ^ v6358)
  t216 = (v6362 * v6358)
  t217 = (v6373 >> 0x3c)
  t218 = (v6382 >> 0x20)
  t219 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t220 = (v6391 ^ v6369)
  t221 = (v6398 * v6358)
  t222 = (v6405 ^ v6354)
  t223 = (v6418 ^ v6416)
  t224 = (v6420 * v6416)
  t225 = (v6431 >> 0x3c)
  t226 = (v6440 >> 0x20)
  t227 = (v6442 >> (zext<64>(extract<7:0>(v6433)) & 0x3f))
  t228 = (v6456 ^ v6409)
  t229 = (v6449 ^ v6427)
  t230 = (v6465 * v6416)
  t231 = (v6472 ^ v6354)
  t232 = (v6483 ^ v6476)
  t233 = (v6485 | v6458)
  t234 = (v6501 ^ v6499)
  t235 = (v6503 * v6499)
  t236 = (v6514 >> 0x3c)
  t237 = (v6523 >> 0x20)
  t238 = (v6525 >> (zext<64>(extract<7:0>(v6516)) & 0x3f))
  t239 = (v6532 ^ v6510)
  t240 = (v6539 * v6499)
  t241 = (v6546 ^ v6354)
  t242 = (v6557 ^ v6550)
  t243 = (v6559 | v6492)
  t244 = concat(0x0, ((v6593 == 1) ? 0x1 : 0x0))
  t245 = (v6601 ^ v6599)
  t246 = (v6605 * v6599)
  t247 = (v6616 >> 0x3c)
  t248 = (v6625 >> 0x20)
  t249 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t250 = (v6634 ^ v6612)
  t251 = (v6648 * v6599)
  t252 = (v6655 ^ v6354)
  t253 = (v6698 + v6690)
  t254 = (v6780 - v6787)
  t255 = (v6799 ^ v6797)
  t256 = (v6801 * v6797)
  t257 = (v6812 >> 0x3c)
  t258 = (v6821 >> 0x20)
  t259 = (v6823 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t260 = (v6837 + v6789)
  t261 = (v6830 ^ v6808)
  t262 = (v6847 * v6797)
  t263 = (v5572 ^ v6858)
  t264 = (v6860 * v6858)
  t265 = (v6871 >> 0x3c)
  t266 = (v6880 >> 0x20)
  t267 = (v6882 >> (zext<64>(extract<7:0>(v6873)) & 0x3f))
  t268 = (v6889 ^ v6867)
  t269 = (v6896 * v6858)
  t270 = (v6903 ^ v6854)
  t271 = (v6914 ^ v6907)
  t272 = (v6923 + v6916)
  t273 = (v6925 - v6787)
  t274 = zext<?>(v7021)
  t275 = zext<?>(v7026)
  t276 = (v7034 * v2965)
  t277 = zext<?>(v7040)
  t278 = zext<?>(v7043)
  t279 = (v7051 >> 0x18)
  t280 = zext<?>(v7062)
  t281 = zext<?>(v7065)
  t282 = (v7075 >> 0x18)
  t283 = concat(0x0, (((~(v7093) & ~(v7097)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v7101)
  t285 = zext<?>(v7110)
  t286 = zext<?>(v7119)
  t287 = (v7111 << 0x18)
  t288 = (v7044 | v7127)
  t289 = (v7141 >> 0x30)
  t290 = (v7150 >> 0x30)
  t291 = zext<?>(v7159)
  t292 = concat(0x0, (((~(v7177) & ~(v7181)) == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, ((v7197 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7201)
  t295 = zext<?>(v7209)
  t296 = zext<?>(v7217)
  t297 = (v7134 & v7226)
  t298 = (v7218 << 0x30)
  t299 = (v7228 | v7235)
  t300 = (v7251 * v7242)
  t301 = (v7242 - v6603)
  t302 = (v7253 - v7269)
  t303 = (v7301 ^ v6907)
  t304 = (v7310 + v7303)
  t305 = (v7249 * v6603)
  t306 = zext<?>(v7376)
  t307 = concat(extract<63:8>(v7377), (extract<7:0>(v6907) ^ 0x9d))
  t308 = concat(extract<63:8>(v7377), ((extract<7:0>(v6907) ^ 0x9d) + 0x84))
  t309 = (v7405 & v7407)
  t310 = (v7416 & v7407)
  t311 = (v7312 + v7271)
  t312 = (v7436 & v7407)
  t313 = (v7456 >> 0x27)
  t314 = (v7476 >> 0x27)
  t315 = zext<?>(v7504)
  t316 = (v7505 << 0x27)
  t317 = (v7524 | v7449)
  t318 = (v7538 >> (zext<64>(((extract<7:0>(v6907) ^ 0x9d) + 0x84)) & 0x3f))
  t319 = -(v7271)
  t320 = (v7547 + v7540)
  t321 = (v7650 - v7652)
  t322 = (v7672 - v7668)
  t323 = (v7640 + v7674)
  t324 = (v7628 + v7670)
  t325 = (v7694 * v7702)
  t326 = (v7704 - v7708)
  t327 = (v7724 + v7716)
  t328 = (v7770 ^ v6907)
  t329 = (v7779 + v7772)
  t330 = (v7789 & v7648)
  t331 = (v7793 + v7793)
  t332 = (v7781 + v7648)
  t333 = (v7808 - v7800)
  t334 = (v7820 >> 0x26)
  t335 = (v7781 >> 0x26)
  t336 = zext<?>(v7838)
  t337 = (v7702 * v7791)
  t338 = (v7846 - v7754)
  t339 = (v7876 & v7880)
  t340 = (v7810 & v7880)
  t341 = (v7878 >> 0x27)
  t342 = (v7829 >> 0x27)
  t343 = zext<?>(v7918)
  t344 = (v7812 & v7880)
  t345 = zext<?>(v7942)
  t346 = (v7943 << 0x27)
  t347 = (v7951 | v7927)
  t348 = (v7989 - v7973)
  t349 = (v8035 - v8037)
  t350 = (v8081 - v8073)
  t351 = (v7312 + v4782)
  t352 = (v8126 & v8134)
  t353 = zext<?>(v8153)
  t354 = (v8154 << 0x27)
  t355 = (v8136 - v8169)
  t356 = (v8185 + v8162)
  t357 = (v8249 | v6009)
  t358 = (v8251 | v5971)
  t359 = concat(0x7fff001fee, ((v8263 == 0) ? 0x1 : 0x0))
  t360 = concat(0x7fff001fee, (((v8263 == 0) ? 0x1 : 0x0) | 0x1))
  t361 = zext<?>(v8340)
  t362 = (v8352 - v7958)
  t363 = (v8354 * v8345)
  t364 = (v8362 + v7958)
  t365 = (v8385 + 0x20)
  t366 = (v8387 & v8395)
  t367 = zext<?>(v8414)
  t368 = (v8415 << 0x27)
  t369 = (v8423 | v8397)
  t370 = (v8437 * v8430)
  t371 = (v8439 - v8443)
  t372 = (v7531 - v8457)
  t373 = (v8619 + v8617)
  t374 = (v8619 | v8617)
  t375 = (v8621 - v8630)
  t376 = (v8642 & v8644)
  t377 = (v8632 & v8644)
  t378 = (v8617 >> 0x27)
  t379 = zext<?>(v8671)
  t380 = zext<?>(v8687)
  t381 = (v8634 & v8644)
  t382 = zext<?>(v8711)
  t383 = (v8712 << 0x27)
  t384 = (v8720 | v8696)
  t385 = (v8734 - v8727)
  t386 = (v8736 * v8345)
  t387 = (v8744 + v8727)
  t388 = concat(0x0, (0xf1 & v8339))
  t389 = (v8776 - v8774)
  t390 = zext<?>(v8787)
  t391 = (v8790 * v8778)
  t392 = (v8797 + v8774)
  t393 = (v8877 - v8822)
  t394 = (v8885 + v8859)
  t395 = (v8981 - v8983)
  t396 = (v8985 * v8345)
  t397 = (v8993 + v8983)
  t398 = (v9016 * v9018)
  t399 = (v9020 - v9024)
  t400 = (v9018 - v9024)
  t401 = (v9105 ^ v6907)
  t402 = (v9114 + v9107)
  t403 = (v9124 & v9126)
  t404 = (v9116 + v8526)
  t405 = (v9135 & v9126)
  t406 = (v9116 >> 0x27)
  t407 = zext<?>(v9166)
  t408 = (v9167 << 0x27)
  t409 = (v9175 | v9137)
  t410 = -(v9182)
  t411 = (v9191 * v8345)
  t412 = (v9199 + v9182)
  t413 = (v9311 - v9309)
  t414 = (v9321 + v9313)
  t415 = (v9343 - v9335)
  t416 = (v9335 + v2792)
  t417 = (v9361 + v9353)
  t418 = (v9806 * v9793)
  t419 = (v9812 >> 0x20)
  t420 = (v9821 >> 0x3c)
  t421 = (v9830 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t422 = (v9832 ^ v9808)
  t423 = (v9814 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t424 = (v9848 * v9793)
  t425 = (v9862 ^ v9866)
  t426 = (v9855 ^ v9808)
  t427 = (v9875 * v9793)
  t428 = (v9882 ^ v9866)
  t429 = (v9893 * v9886)
  t430 = (v9899 ^ v9866)
  t431 = (v9901 ^ v9895)
  t432 = (v9926 * v9886)
  t433 = (v9932 ^ v9866)
  t434 = (v9934 ^ v9928)
  t435 = (v9959 * v9886)
  t436 = (v9965 ^ v9866)
  t437 = (v9967 ^ v9961)
  t438 = (v9992 * v9886)
  t439 = (v9998 ^ v9994)
  t440 = (v10007 * v9868)
  t441 = (v10013 - v10009)
  t442 = (v10023 * v9868)
  t443 = (v10029 - v10025)
  t444 = (v10039 * v9868)
  t445 = (v10045 - v10041)
  t446 = (v10055 * v9868)
  t447 = (v10061 - v10057)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2048)
  t470 = extract<55:48>(v2048)
  t471 = extract<47:40>(v2048)
  t472 = extract<39:32>(v2048)
  t473 = extract<31:24>(v2048)
  t474 = extract<23:16>(v2048)
  t475 = extract<15:8>(v2048)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2054)
  t491 = extract<55:48>(v2054)
  t492 = extract<47:40>(v2054)
  t493 = extract<39:32>(v2054)
  t494 = extract<31:24>(v2054)
  t495 = extract<23:16>(v2054)
  t496 = extract<15:8>(v2054)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2247)
  t505 = extract<55:48>(v2247)
  t506 = extract<47:40>(v2247)
  t507 = extract<39:32>(v2247)
  t508 = extract<31:24>(v2247)
  t509 = extract<23:16>(v2247)
  t510 = extract<15:8>(v2247)
  t511 = extract<63:56>(v2058)
  t512 = extract<55:48>(v2058)
  t513 = extract<47:40>(v2058)
  t514 = extract<39:32>(v2058)
  t515 = extract<31:24>(v2058)
  t516 = extract<23:16>(v2058)
  t517 = extract<15:8>(v2058)
  t518 = extract<63:56>(v2053)
  t519 = extract<55:48>(v2053)
  t520 = extract<47:40>(v2053)
  t521 = extract<39:32>(v2053)
  t522 = extract<31:24>(v2053)
  t523 = extract<23:16>(v2053)
  t524 = extract<15:8>(v2053)
  t525 = extract<63:56>(v2057)
  t526 = extract<55:48>(v2057)
  t527 = extract<47:40>(v2057)
  t528 = extract<39:32>(v2057)
  t529 = extract<31:24>(v2057)
  t530 = extract<23:16>(v2057)
  t531 = extract<15:8>(v2057)
  t532 = extract<63:56>(v2805)
  t533 = extract<55:48>(v2805)
  t534 = extract<47:40>(v2805)
  t535 = extract<39:32>(v2805)
  t536 = extract<31:24>(v2805)
  t537 = extract<23:16>(v2805)
  t538 = extract<15:8>(v2805)
  t539 = extract<63:56>(v2818)
  t540 = extract<55:48>(v2818)
  t541 = extract<47:40>(v2818)
  t542 = extract<39:32>(v2818)
  t543 = extract<31:24>(v2818)
  t544 = extract<23:16>(v2818)
  t545 = extract<15:8>(v2818)
  t546 = extract<63:56>(v2922)
  t547 = extract<55:48>(v2922)
  t548 = extract<47:40>(v2922)
  t549 = extract<39:32>(v2922)
  t550 = extract<31:24>(v2922)
  t551 = extract<23:16>(v2922)
  t552 = extract<15:8>(v2922)
  t553 = extract<63:56>(v2939)
  t554 = extract<55:48>(v2939)
  t555 = extract<47:40>(v2939)
  t556 = extract<39:32>(v2939)
  t557 = extract<31:24>(v2939)
  t558 = extract<23:16>(v2939)
  t559 = extract<15:8>(v2939)
  t560 = extract<63:56>(v2952)
  t561 = extract<55:48>(v2952)
  t562 = extract<47:40>(v2952)
  t563 = extract<39:32>(v2952)
  t564 = extract<31:24>(v2952)
  t565 = extract<23:16>(v2952)
  t566 = extract<15:8>(v2952)
  t567 = extract<63:56>(v2965)
  t568 = extract<55:48>(v2965)
  t569 = extract<47:40>(v2965)
  t570 = extract<39:32>(v2965)
  t571 = extract<31:24>(v2965)
  t572 = extract<23:16>(v2965)
  t573 = extract<15:8>(v2965)
  t574 = extract<63:56>(v2978)
  t575 = extract<55:48>(v2978)
  t576 = extract<47:40>(v2978)
  t577 = extract<39:32>(v2978)
  t578 = extract<31:24>(v2978)
  t579 = extract<23:16>(v2978)
  t580 = extract<15:8>(v2978)
  t581 = extract<63:56>(v2991)
  t582 = extract<55:48>(v2991)
  t583 = extract<47:40>(v2991)
  t584 = extract<39:32>(v2991)
  t585 = extract<31:24>(v2991)
  t586 = extract<23:16>(v2991)
  t587 = extract<15:8>(v2991)
  t588 = extract<63:56>(v3019)
  t589 = extract<55:48>(v3019)
  t590 = extract<47:40>(v3019)
  t591 = extract<39:32>(v3019)
  t592 = extract<31:24>(v3019)
  t593 = extract<23:16>(v3019)
  t594 = extract<15:8>(v3019)
  t595 = extract<63:56>(v3017)
  t596 = extract<55:48>(v3017)
  t597 = extract<47:40>(v3017)
  t598 = extract<39:32>(v3017)
  t599 = extract<31:24>(v3017)
  t600 = extract<23:16>(v3017)
  t601 = extract<15:8>(v3017)
  t602 = extract<63:56>(v3400)
  t603 = extract<55:48>(v3400)
  t604 = extract<47:40>(v3400)
  t605 = extract<39:32>(v3400)
  t606 = extract<31:24>(v3400)
  t607 = extract<23:16>(v3400)
  t608 = extract<15:8>(v3400)
  t609 = extract<63:56>(v3045)
  t610 = extract<55:48>(v3045)
  t611 = extract<47:40>(v3045)
  t612 = extract<39:32>(v3045)
  t613 = extract<31:24>(v3045)
  t614 = extract<23:16>(v3045)
  t615 = extract<15:8>(v3045)
  t616 = extract<63:56>(v3612)
  t617 = extract<55:48>(v3612)
  t618 = extract<47:40>(v3612)
  t619 = extract<39:32>(v3612)
  t620 = extract<31:24>(v3612)
  t621 = extract<23:16>(v3612)
  t622 = extract<15:8>(v3612)
  t623 = (extract<31:0>(v3017) + 0x50)
  t624 = (v4147 & 0xffffff)
  t625 = extract<63:56>(v4145)
  t626 = extract<55:48>(v4145)
  t627 = extract<47:40>(v4145)
  t628 = extract<39:32>(v4145)
  t629 = extract<31:24>(v4145)
  t630 = extract<23:16>(v4145)
  t631 = extract<15:8>(v4145)
  t632 = (v4158 - 0x50)
  t633 = (extract<31:0>(v4179) + extract<31:0>(v4201))
  t634 = (v4203 & 0xffffff)
  t635 = (extract<31:0>(v4251) & extract<31:0>(v4201))
  t636 = (v4253 + extract<31:0>(v4230))
  t637 = (v4621 - v4628)
  t638 = (extract<31:0>(v4640) & extract<31:0>(v4555))
  t639 = extract<63:56>(v4643)
  t640 = extract<55:48>(v4643)
  t641 = extract<47:40>(v4643)
  t642 = extract<39:32>(v4643)
  t643 = extract<31:24>(v4642)
  t644 = extract<23:16>(v4642)
  t645 = extract<15:8>(v4642)
  t646 = extract<63:56>(v4675)
  t647 = extract<55:48>(v4675)
  t648 = extract<47:40>(v4675)
  t649 = extract<39:32>(v4675)
  t650 = extract<31:24>(v4675)
  t651 = extract<23:16>(v4675)
  t652 = extract<15:8>(v4675)
  t653 = (v4713 - v4704)
  t654 = (extract<31:0>(v4720) + zext<?>(v4729))
  t655 = extract<63:56>(v4786)
  t656 = extract<55:48>(v4786)
  t657 = extract<47:40>(v4786)
  t658 = extract<39:32>(v4786)
  t659 = extract<31:24>(v4786)
  t660 = extract<23:16>(v4786)
  t661 = extract<15:8>(v4786)
  t662 = (v4806 - 0x19)
  t663 = (extract<31:0>(v4786) + zext<?>(v4815))
  t664 = (v5373 - v5380)
  t665 = (v5457 - v5464)
  t666 = extract<63:56>(v4782)
  t667 = extract<55:48>(v4782)
  t668 = extract<47:40>(v4782)
  t669 = extract<39:32>(v4782)
  t670 = extract<31:24>(v4782)
  t671 = extract<23:16>(v4782)
  t672 = extract<15:8>(v4782)
  t673 = (v5545 - v5552)
  t674 = zext<?>(v3255)
  t675 = (extract<31:0>(v5574) & extract<31:0>(v5481))
  t676 = extract<63:56>(v5653)
  t677 = extract<55:48>(v5653)
  t678 = extract<47:40>(v5653)
  t679 = extract<39:32>(v5653)
  t680 = extract<31:24>(v5653)
  t681 = extract<23:16>(v5653)
  t682 = extract<15:8>(v5653)
  t683 = extract<63:56>(v5770)
  t684 = extract<55:48>(v5770)
  t685 = extract<47:40>(v5770)
  t686 = extract<39:32>(v5770)
  t687 = extract<31:24>(v5770)
  t688 = extract<23:16>(v5770)
  t689 = extract<15:8>(v5770)
  t690 = extract<63:56>(v5971)
  t691 = extract<55:48>(v5971)
  t692 = extract<47:40>(v5971)
  t693 = extract<39:32>(v5971)
  t694 = extract<31:24>(v5971)
  t695 = extract<23:16>(v5971)
  t696 = extract<15:8>(v5971)
  t697 = extract<63:56>(v6009)
  t698 = extract<55:48>(v6009)
  t699 = extract<47:40>(v6009)
  t700 = extract<39:32>(v6009)
  t701 = extract<31:24>(v6009)
  t702 = extract<23:16>(v6009)
  t703 = extract<15:8>(v6009)
  t704 = extract<63:56>(v6184)
  t705 = extract<55:48>(v6184)
  t706 = extract<47:40>(v6184)
  t707 = extract<39:32>(v6184)
  t708 = extract<31:24>(v6184)
  t709 = extract<23:16>(v6184)
  t710 = extract<15:8>(v6184)
  t711 = extract<63:56>(v6925)
  t712 = extract<55:48>(v6925)
  t713 = extract<47:40>(v6925)
  t714 = extract<39:32>(v6925)
  t715 = extract<31:24>(v6925)
  t716 = extract<23:16>(v6925)
  t717 = extract<15:8>(v6925)
  t718 = extract<63:56>(v7000)
  t719 = extract<55:48>(v7000)
  t720 = extract<47:40>(v7000)
  t721 = extract<39:32>(v7000)
  t722 = extract<31:24>(v7000)
  t723 = extract<23:16>(v7000)
  t724 = extract<15:8>(v7000)
  t725 = extract<31:0>(v7019)
  t726 = (v7021 & 0xffffff)
  t727 = extract<31:0>((v7036 + v7019))
  t728 = (v7040 & 0xffffff)
  t729 = extract<31:0>(v7055)
  t730 = (v7062 & 0xffffff)
  t731 = (v7026 - v7043)
  t732 = (extract<31:0>(v7077) + extract<31:0>(v7099))
  t733 = (extract<31:0>(v7055) + v7101)
  t734 = (0xffffff & v7110)
  t735 = (extract<31:0>(v7152) + extract<31:0>(v7143))
  t736 = (v7065 - v7119)
  t737 = (v7101 & 0xffffff)
  t738 = (extract<31:0>(v7199) & extract<31:0>(v7099))
  t739 = (v7201 | extract<31:0>(v7183))
  t740 = (v7209 + v7159)
  t741 = extract<31:0>(v6907)
  t742 = extract<63:56>(v6907)
  t743 = extract<55:48>(v6907)
  t744 = extract<47:40>(v6907)
  t745 = extract<39:32>(v6907)
  t746 = extract<31:24>(v6907)
  t747 = extract<23:16>(v6907)
  t748 = extract<15:8>(v6907)
  t749 = extract<63:56>(v7418)
  t750 = extract<55:48>(v7418)
  t751 = extract<47:40>(v7418)
  t752 = extract<39:32>(v7418)
  t753 = extract<31:24>(v7418)
  t754 = extract<23:16>(v7418)
  t755 = extract<15:8>(v7418)
  t756 = extract<63:56>(v7436)
  t757 = extract<55:48>(v7436)
  t758 = extract<47:40>(v7436)
  t759 = extract<39:32>(v7436)
  t760 = extract<31:24>(v7436)
  t761 = extract<23:16>(v7436)
  t762 = extract<15:8>(v7436)
  t763 = extract<63:56>(v7458)
  t764 = extract<55:48>(v7458)
  t765 = extract<47:40>(v7458)
  t766 = extract<39:32>(v7458)
  t767 = extract<31:24>(v7458)
  t768 = extract<23:16>(v7458)
  t769 = extract<15:8>(v7458)
  t770 = extract<63:56>(v7478)
  t771 = extract<55:48>(v7478)
  t772 = extract<47:40>(v7478)
  t773 = extract<39:32>(v7478)
  t774 = extract<31:24>(v7478)
  t775 = extract<23:16>(v7478)
  t776 = extract<15:8>(v7478)
  t777 = (v7449 - v7409)
  t778 = ((extract<31:0>(v7478) + extract<31:0>(v7458)) + zext<?>(v7498))
  t779 = extract<63:56>(v7505)
  t780 = extract<55:48>(v7505)
  t781 = extract<47:40>(v7505)
  t782 = extract<39:32>(v7505)
  t783 = extract<31:24>(v7504)
  t784 = extract<23:16>(v7504)
  t785 = extract<15:8>(v7504)
  t786 = (extract<31:0>(v7822) & extract<31:0>(v7831))
  t787 = (v7889 - v7882)
  t788 = ((extract<31:0>(v7903) + extract<31:0>(v7896)) + zext<?>(v7912))
  t789 = (v7889 - v7927)
  t790 = (v7918 - (v7838 + zext<?>(v7936)))
  t791 = (v8136 - v7418)
  t792 = ((extract<31:0>(v8151) + extract<31:0>(v4786)) + zext<?>(v8145))
  t793 = extract<63:56>(v8280)
  t794 = extract<55:48>(v8280)
  t795 = extract<47:40>(v8280)
  t796 = extract<39:32>(v8280)
  t797 = extract<31:24>(v8280)
  t798 = extract<23:16>(v8280)
  t799 = extract<15:8>(v8280)
  t800 = extract<63:56>(v7611)
  t801 = extract<55:48>(v7611)
  t802 = extract<47:40>(v7611)
  t803 = extract<39:32>(v7611)
  t804 = extract<31:24>(v7611)
  t805 = extract<23:16>(v7611)
  t806 = extract<15:8>(v7611)
  t807 = extract<63:56>(v8027)
  t808 = extract<55:48>(v8027)
  t809 = extract<47:40>(v8027)
  t810 = extract<39:32>(v8027)
  t811 = extract<31:24>(v8027)
  t812 = extract<23:16>(v8027)
  t813 = extract<15:8>(v8027)
  t814 = extract<63:56>(v8241)
  t815 = extract<55:48>(v8241)
  t816 = extract<47:40>(v8241)
  t817 = extract<39:32>(v8241)
  t818 = extract<31:24>(v8241)
  t819 = extract<23:16>(v8241)
  t820 = extract<15:8>(v8241)
  t821 = (((v8263 == 0) ? 0x1 : 0x0) | 0x1)
  t822 = zext<?>(v8339)
  t823 = extract<63:56>(v8366)
  t824 = extract<55:48>(v8366)
  t825 = extract<47:40>(v8366)
  t826 = extract<39:32>(v8366)
  t827 = extract<31:24>(v8366)
  t828 = extract<23:16>(v8366)
  t829 = extract<15:8>(v8366)
  t830 = (v8397 - 0x20)
  t831 = (extract<31:0>(v8412) + zext<?>(v8406))
  t832 = extract<63:56>(v8505)
  t833 = extract<55:48>(v8505)
  t834 = extract<47:40>(v8505)
  t835 = extract<39:32>(v8505)
  t836 = extract<31:24>(v8505)
  t837 = extract<23:16>(v8505)
  t838 = extract<15:8>(v8505)
  t839 = (v7504 | extract<31:0>(v8660))
  t840 = (v8653 - v8646)
  t841 = ((v7504 + extract<31:0>(v8660)) + zext<?>(v8681))
  t842 = (v8653 - v8696)
  t843 = (v8687 - (v8671 + zext<?>(v8705)))
  t844 = extract<63:56>(v8748)
  t845 = extract<55:48>(v8748)
  t846 = extract<47:40>(v8748)
  t847 = extract<39:32>(v8748)
  t848 = extract<31:24>(v8748)
  t849 = extract<23:16>(v8748)
  t850 = extract<15:8>(v8748)
  t851 = (0xf1 & v8339)
  t852 = zext<?>(v8786)
  t853 = extract<63:56>(v8801)
  t854 = extract<55:48>(v8801)
  t855 = extract<47:40>(v8801)
  t856 = extract<39:32>(v8801)
  t857 = extract<31:24>(v8801)
  t858 = extract<23:16>(v8801)
  t859 = extract<15:8>(v8801)
  t860 = extract<63:56>(v8997)
  t861 = extract<55:48>(v8997)
  t862 = extract<47:40>(v8997)
  t863 = extract<39:32>(v8997)
  t864 = extract<31:24>(v8997)
  t865 = extract<23:16>(v8997)
  t866 = extract<15:8>(v8997)
  t867 = extract<63:56>(v9086)
  t868 = extract<55:48>(v9086)
  t869 = extract<47:40>(v9086)
  t870 = extract<39:32>(v9086)
  t871 = extract<31:24>(v9086)
  t872 = extract<23:16>(v9086)
  t873 = extract<15:8>(v9086)
  t874 = (v9137 - v9128)
  t875 = ((extract<31:0>(v9151) + 0xff) + zext<?>(v9160))
  t876 = extract<63:56>(v9203)
  t877 = extract<55:48>(v9203)
  t878 = extract<47:40>(v9203)
  t879 = extract<39:32>(v9203)
  t880 = extract<31:24>(v9203)
  t881 = extract<23:16>(v9203)
  t882 = extract<15:8>(v9203)
  t883 = extract<63:56>(v9375)
  t884 = extract<55:48>(v9375)
  t885 = extract<47:40>(v9375)
  t886 = extract<39:32>(v9375)
  t887 = extract<31:24>(v9375)
  t888 = extract<23:16>(v9375)
  t889 = extract<15:8>(v9375)
  t890 = extract<63:56>(v9631)
  t891 = extract<55:48>(v9631)
  t892 = extract<47:40>(v9631)
  t893 = extract<39:32>(v9631)
  t894 = extract<31:24>(v9631)
  t895 = extract<23:16>(v9631)
  t896 = extract<15:8>(v9631)
  t897 = extract<63:56>(v9635)
  t898 = extract<55:48>(v9635)
  t899 = extract<47:40>(v9635)
  t900 = extract<39:32>(v9635)
  t901 = extract<31:24>(v9635)
  t902 = extract<23:16>(v9635)
  t903 = extract<15:8>(v9635)
  t904 = extract<63:56>(v9655)
  t905 = extract<55:48>(v9655)
  t906 = extract<47:40>(v9655)
  t907 = extract<39:32>(v9655)
  t908 = extract<31:24>(v9655)
  t909 = extract<23:16>(v9655)
  t910 = extract<15:8>(v9655)
  t911 = extract<63:56>(v9651)
  t912 = extract<55:48>(v9651)
  t913 = extract<47:40>(v9651)
  t914 = extract<39:32>(v9651)
  t915 = extract<31:24>(v9651)
  t916 = extract<23:16>(v9651)
  t917 = extract<15:8>(v9651)
  t918 = extract<63:56>(v9609)
  t919 = extract<55:48>(v9609)
  t920 = extract<47:40>(v9609)
  t921 = extract<39:32>(v9609)
  t922 = extract<31:24>(v9609)
  t923 = extract<23:16>(v9609)
  t924 = extract<15:8>(v9609)
  t925 = extract<63:56>(v9643)
  t926 = extract<55:48>(v9643)
  t927 = extract<47:40>(v9643)
  t928 = extract<39:32>(v9643)
  t929 = extract<31:24>(v9643)
  t930 = extract<23:16>(v9643)
  t931 = extract<15:8>(v9643)
  t932 = extract<63:56>(v9625)
  t933 = extract<55:48>(v9625)
  t934 = extract<47:40>(v9625)
  t935 = extract<39:32>(v9625)
  t936 = extract<31:24>(v9625)
  t937 = extract<23:16>(v9625)
  t938 = extract<15:8>(v9625)
  t939 = extract<63:56>(v9908)
  t940 = extract<55:48>(v9908)
  t941 = extract<47:40>(v9908)
  t942 = extract<39:32>(v9908)
  t943 = extract<31:24>(v9908)
  t944 = extract<23:16>(v9908)
  t945 = extract<15:8>(v9908)
  t946 = extract<63:56>(v9941)
  t947 = extract<55:48>(v9941)
  t948 = extract<47:40>(v9941)
  t949 = extract<39:32>(v9941)
  t950 = extract<31:24>(v9941)
  t951 = extract<23:16>(v9941)
  t952 = extract<15:8>(v9941)
  t953 = extract<63:56>(v9974)
  t954 = extract<55:48>(v9974)
  t955 = extract<47:40>(v9974)
  t956 = extract<39:32>(v9974)
  t957 = extract<31:24>(v9974)
  t958 = extract<23:16>(v9974)
  t959 = extract<15:8>(v9974)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181636de7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d384fc: mov rbp, rsp
    rbp = v2770;

    // 0x180d38506: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d38511: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180d3851a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d38523: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d3852f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180d3855b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d3856a: mov rcx, rax
    rcx = v2879;

    // 0x180d3856d: mov r11, rax
    r11 = v2879;

    // 0x180d38590: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d385a0: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d385af: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180d385be: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180d385ca: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d385d9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180d385f1: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180d385f9: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180d38608: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d38617: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d3869c: mov rsi, r10
    rsi = v2844;

    // 0x180d386d7: mov r10, r9
    r10 = v3243;

    // 0x180d386de: mov rcx, rbx
    rcx = v2881;

    // 0x180d386e1: sub rcx, rax
    rcx = t1;

    // 0x180d386e4: mov rdx, rcx
    rdx = v3260;

    // 0x180d386e7: sub rdx, r8
    rdx = t2;

    // 0x180d386f4: add r9, rdx
    r9 = t3;

    // 0x180d386fb: mov rbx, r10
    rbx = v3245;

    // 0x180d3870b: mov r14, r11
    r14 = v2885;

    // 0x180d38715: mov rdx, r11
    rdx = v2885;

    // 0x180d38718: sub rdx, rax
    rdx = t4;

    // 0x180d3871b: add r10, rdx
    r10 = t5;

    // 0x180d3871e: sub r10, r8
    r10 = t6;

    // 0x180d38721: sub r10, r9
    r10 = v3334;

    // 0x180d3872e: add r11, r10
    r11 = t7;

    // 0x180d38731: add r8, rax
    r8 = t8;

    // 0x180d38734: add r8, r9
    r8 = v3360;

    // 0x180d3873b: add r8, r11
    r8 = v3368;

    // 0x180d3873e: sub r13, rax
    r13 = t9;

    // 0x180d38745: add r13, rax
    r13 = v3045;

    // 0x180d38756: mov r8, rbx
    r8 = v3292;

    // 0x180d3876a: add r9, rdx
    r9 = t10;

    // 0x180d3876d: sub r9, r8
    r9 = v3436;

    // 0x180d3877a: add r10, r9
    r10 = t11;

    // 0x180d3877d: add r8, rax
    r8 = v3045;

    // 0x180d38795: sub rcx, r8
    rcx = t12;

    // 0x180d387a2: add r9, rcx
    r9 = t13;

    // 0x180d387b2: add rcx, rdx
    rcx = t14;

    // 0x180d387b9: sub rcx, r8
    rcx = t15;

    // 0x180d387bc: sub rcx, r9
    rcx = v3533;

    // 0x180d387c9: add rdx, rcx
    rdx = t16;

    // 0x180d387d3: add r8, rax
    r8 = t17;

    // 0x180d387d6: add r8, r9
    r8 = v3570;

    // 0x180d387dd: add r8, rdx
    r8 = v3578;

    // 0x180d387e0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2991;

    // 0x180d387e4: sub rcx, rax
    rcx = t18;

    // 0x180d387eb: add rcx, rax
    rcx = v3045;

    // 0x180d38810: mov r8, r13
    r8 = v3642;

    // 0x180d38813: sub r8, r15
    r8 = t19;

    // 0x180d38816: mov rcx, r8
    rcx = v3646;

    // 0x180d38819: sub rcx, r9
    rcx = t20;

    // 0x180d38826: add r10, rcx
    r10 = t21;

    // 0x180d38831: lea rcx, [r9 + r15]
    rcx = t22;

    // 0x180d38835: add rcx, r10
    rcx = v3689;

    // 0x180d38842: lea rdx, [rcx + r11]
    rdx = t23;

    // 0x180d3885a: mov r11, rcx
    r11 = v3714;

    // 0x180d3885d: sub r11, r15
    r11 = t24;

    // 0x180d38860: sub r11, r9
    r11 = t25;

    // 0x180d38863: sub r11, r10
    r11 = v3732;

    // 0x180d38870: add r9, r11
    r9 = t26;

    // 0x180d38880: mov r14, qword ptr [rbp - 0x78]
    r14 = v3004;

    // 0x180d3889c: add r11, r14
    r11 = v3767;

    // 0x180d388b0: sub r8, rdx
    r8 = t27;

    // 0x180d388bd: add r9, r8
    r9 = t28;

    // 0x180d388cd: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2831;

    // 0x180d388d4: sub r10, r15
    r10 = t29;

    // 0x180d388d7: add r10, r8
    r10 = t30;

    // 0x180d388de: sub r10, rdx
    r10 = t31;

    // 0x180d388e1: sub r10, r9
    r10 = v3872;

    // 0x180d388ee: add r8, r10
    r8 = t32;

    // 0x180d388f1: add rdx, r15
    rdx = t33;

    // 0x180d388f4: add rdx, r9
    rdx = v3898;

    // 0x180d388fb: add rdx, r8
    rdx = v3906;

    // 0x180d38934: add rbx, r9
    rbx = v3985;

    // 0x180d38937: mov r9, qword ptr [rbp - 0x88]
    r9 = v2939;

    // 0x180d3893e: sub r9, r13
    r9 = t34;

    // 0x180d38957: mov r11, rax
    r11 = v3703;

    // 0x180d38979: or rcx, r11
    rcx = v4024;

    // 0x180d3897c: mov r10, rax
    r10 = v3703;

    // 0x180d3899b: or r14, r10
    r14 = v4124;

    // 0x180d3899e: mov rax, r15
    rax = v3017;

    // 0x180d389a1: add r15d, 0x50
    r15 = t35;

    // 0x180d389aa: and r15d, ecx
    r15 = t36;

    // 0x180d389ad: mov rcx, rax
    rcx = v4145;

    // 0x180d389b7: shr rcx, 0x18
    rcx = t37;

    // 0x180d389c2: setb r8b
    r8 = t38;

    // 0x180d389c6: add ecx, r8d
    rcx = t39;

    // 0x180d389c9: mov r10, rcx
    r10 = v4204;

    // 0x180d389cc: shl r10, 0x18
    r10 = t40;

    // 0x180d389d0: or r15, r10
    r15 = t41;

    // 0x180d389d3: mov r10, rax
    r10 = v4145;

    // 0x180d389d6: shr r10, 0x30
    r10 = t42;

    // 0x180d389e3: sete r11b
    r11 = t43;

    // 0x180d389e7: and r11d, r8d
    r11 = t44;

    // 0x180d389ea: add r11d, r10d
    r11 = t45;

    // 0x180d38a0b: shl r11, 0x30
    r11 = t46;

    // 0x180d38a0f: imul rsi, qword ptr [rbp - 0x90]
    rsi = t47;

    // 0x180d38a17: add rsi, qword ptr [rbp - 0x48]
    rsi = t48;

    // 0x180d38a25: mov r8, rsi
    r8 = v4311;

    // 0x180d38a28: xor r8, r13
    r8 = t49;

    // 0x180d38a2b: imul r8, r13
    r8 = t50;

    // 0x180d38a2f: mov rcx, r8
    rcx = v4330;

    // 0x180d38a32: shr rcx, 0x3c
    rcx = t51;

    // 0x180d38a3d: mov r12, r8
    r12 = v4330;

    // 0x180d38a40: shr r12, 0x20
    r12 = t52;

    // 0x180d38a44: shr r12, cl
    r12 = t53;

    // 0x180d38a51: and r15, rax
    r15 = t54;

    // 0x180d38a54: or r15, r11
    r15 = t55;

    // 0x180d38a57: xor r12, r8
    r12 = t56;

    // 0x180d38a5a: imul r12, r13
    r12 = t57;

    // 0x180d38a68: mov r13, rsi
    r13 = v4311;

    // 0x180d38a6b: xor r13, r8
    r13 = t58;

    // 0x180d38a6e: imul r13, r8
    r13 = t59;

    // 0x180d38a72: mov rcx, r13
    rcx = v4408;

    // 0x180d38a75: shr rcx, 0x3c
    rcx = t60;

    // 0x180d38a79: mov r11, r13
    r11 = v4408;

    // 0x180d38a7c: shr r11, 0x20
    r11 = t61;

    // 0x180d38a80: shr r11, cl
    r11 = t62;

    // 0x180d38a83: xor r11, r13
    r11 = t63;

    // 0x180d38a86: imul r11, r8
    r11 = t64;

    // 0x180d38a8a: xor r12, r11
    r12 = t65;

    // 0x180d38a97: mov r10, rsi
    r10 = v4311;

    // 0x180d38a9a: xor r10, r8
    r10 = t66;

    // 0x180d38a9d: imul r10, r8
    r10 = t67;

    // 0x180d38aa1: mov rcx, r10
    rcx = v4466;

    // 0x180d38aa4: shr rcx, 0x3c
    rcx = t68;

    // 0x180d38aa8: mov r13, r10
    r13 = v4466;

    // 0x180d38aab: shr r13, 0x20
    r13 = t69;

    // 0x180d38aaf: shr r13, cl
    r13 = t70;

    // 0x180d38abc: xor rcx, r12
    rcx = t71;

    // 0x180d38abf: xor r13, r10
    r13 = t72;

    // 0x180d38ac2: imul r13, r8
    r13 = t73;

    // 0x180d38ac6: xor r13, r11
    r13 = t74;

    // 0x180d38ad3: xor r8, r13
    r8 = t75;

    // 0x180d38add: sub r12, r15
    r12 = t76;

    // 0x180d38ae3: or r8, rcx
    r8 = t77;

    // 0x180d38ae6: sete r13b
    r13 = t78;

    // 0x180d38af4: mov rax, rsi
    rax = v4311;

    // 0x180d38af7: xor rax, r8
    rax = t79;

    // 0x180d38afa: imul rax, r8
    rax = t80;

    // 0x180d38afe: mov rcx, rax
    rcx = v4568;

    // 0x180d38b01: shr rcx, 0x3c
    rcx = t81;

    // 0x180d38b05: mov r10, rax
    r10 = v4568;

    // 0x180d38b08: shr r10, 0x20
    r10 = t82;

    // 0x180d38b0c: shr r10, cl
    r10 = t83;

    // 0x180d38b1d: xor r10, rax
    r10 = t84;

    // 0x180d38b20: imul r10, r8
    r10 = t85;

    // 0x180d38b24: xor r10, r11
    r10 = t86;

    // 0x180d38b39: sete al
    rax = t87;

    // 0x180d38b3c: and eax, r13d
    rax = t88;

    // 0x180d38b43: imul r12, rax
    r12 = t89;

    // 0x180d38b47: add r12, r15
    r12 = t90;

    // 0x180d38b51: mov rdx, qword ptr [r9 + r8]
    rdx = v3017;

    // 0x180d38b5c: sub r12, r14
    r12 = t91;

    // 0x180d38b6e: mov rax, rdx
    rax = v4675;

    // 0x180d38b71: and rax, r9
    rax = t92;

    // 0x180d38b74: lea rcx, [rdx + 8]
    rcx = t93;

    // 0x180d38b78: and rcx, r9
    rcx = t94;

    // 0x180d38b7b: shr rdx, 0x27
    rdx = t95;

    // 0x180d38b82: adc edx, 0
    rdx = t96;

    // 0x180d38b85: shl rdx, 0x27
    rdx = t97;

    // 0x180d38b89: or rdx, rcx
    rdx = t98;

    // 0x180d38b8c: sub rdx, r14
    rdx = t99;

    // 0x180d38b8f: lea rax, [r12 + r14]
    rax = v4138;

    // 0x180d38b93: sub rdx, r12
    rdx = v4758;

    // 0x180d38b96: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2877;

    // 0x180d38b9e: mov r13, qword ptr [rdx + rax]
    r13 = v3400;

    // 0x180d38ba2: mov rax, r13
    rax = v4782;

    // 0x180d38ba5: shr rax, 0x27
    rax = t100;

    // 0x180d38bb0: lea rdx, [r13 + 0x19]
    rdx = t101;

    // 0x180d38bb4: and rdx, r9
    rdx = t102;

    // 0x180d38bbb: adc eax, 0
    rax = t103;

    // 0x180d38bbe: shl rax, 0x27
    rax = t104;

    // 0x180d38bc2: sub rdx, r8
    rdx = t105;

    // 0x180d38bc5: add rdx, rax
    rdx = t106;

    // 0x180d38bd2: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3703;

    // 0x180d38bd9: mov rax, r10
    rax = v4855;

    // 0x180d38bdc: xor rax, r9
    rax = v4853;

    // 0x180d38be3: mov rcx, rax
    rcx = v4866;

    // 0x180d38bea: mov rbx, rax
    rbx = v4866;

    // 0x180d38c01: mov r8, r10
    r8 = v4855;

    // 0x180d38c04: xor r8, rax
    r8 = v4902;

    // 0x180d38c0b: mov rcx, r8
    rcx = v4913;

    // 0x180d38c12: mov r14, r8
    r14 = v4913;

    // 0x180d38c34: mov r8, r10
    r8 = v4855;

    // 0x180d38c37: mov r15, r10
    r15 = v4855;

    // 0x180d38c3a: xor r8, rax
    r8 = v4964;

    // 0x180d38c41: mov rcx, r8
    rcx = v4977;

    // 0x180d38c48: mov r10, r8
    r10 = v4977;

    // 0x180d38c80: mov r10, r15
    r10 = v4968;

    // 0x180d38c83: mov r12, r15
    r12 = v4968;

    // 0x180d38c86: xor r10, r8
    r10 = v5043;

    // 0x180d38c8d: mov rcx, r10
    rcx = v5056;

    // 0x180d38c94: mov r14, r10
    r14 = v5056;

    // 0x180d38ccd: mov r8, r12
    r8 = v5047;

    // 0x180d38cd0: xor r8, rax
    r8 = v5132;

    // 0x180d38cd7: mov rcx, r8
    rcx = v5143;

    // 0x180d38cde: mov r10, r8
    r10 = v5143;

    // 0x180d38d04: mov r10, rcx
    r10 = v5207;

    // 0x180d38d11: mov r8, r13
    r8 = v4782;

    // 0x180d38d14: xor r8, rax
    r8 = t107;

    // 0x180d38d17: imul r8, rax
    r8 = t108;

    // 0x180d38d1b: mov rcx, r8
    rcx = v5222;

    // 0x180d38d1e: shr rcx, 0x3c
    rcx = t109;

    // 0x180d38d22: mov r14, r8
    r14 = v5222;

    // 0x180d38d25: shr r14, 0x20
    r14 = t110;

    // 0x180d38d29: shr r14, cl
    r14 = t111;

    // 0x180d38d2f: mov rdi, r10
    rdi = v5251;

    // 0x180d38d36: xor r14, r8
    r14 = t112;

    // 0x180d38d39: imul r14, rax
    r14 = t113;

    // 0x180d38d47: mov r8, r13
    r8 = v4782;

    // 0x180d38d4a: xor r8, rax
    r8 = t114;

    // 0x180d38d4d: imul r8, rax
    r8 = t115;

    // 0x180d38d51: mov rcx, r8
    rcx = v5293;

    // 0x180d38d54: shr rcx, 0x3c
    rcx = t116;

    // 0x180d38d58: mov r10, r8
    r10 = v5293;

    // 0x180d38d5b: shr r10, 0x20
    r10 = t117;

    // 0x180d38d5f: shr r10, cl
    r10 = t118;

    // 0x180d38d62: xor r10, r8
    r10 = t119;

    // 0x180d38d65: imul r10, rax
    r10 = t120;

    // 0x180d38d6d: mov rax, qword ptr [rbp - 0x28]
    rax = v3186;

    // 0x180d38d71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3292;

    // 0x180d38d85: sub rbx, r9
    rbx = v5359;

    // 0x180d38d8c: xor r10, r14
    r10 = t121;

    // 0x180d38d9f: sete r15b
    r15 = t122;

    // 0x180d38dad: mov r8, r13
    r8 = v4782;

    // 0x180d38db0: xor r8, rax
    r8 = t123;

    // 0x180d38db3: imul r8, rax
    r8 = t124;

    // 0x180d38db7: mov rcx, r8
    rcx = v5410;

    // 0x180d38dba: shr rcx, 0x3c
    rcx = t125;

    // 0x180d38dbe: mov r10, r8
    r10 = v5410;

    // 0x180d38dc1: shr r10, 0x20
    r10 = t126;

    // 0x180d38dc5: shr r10, cl
    r10 = t127;

    // 0x180d38dc8: xor r10, r8
    r10 = t128;

    // 0x180d38dcb: imul r10, rax
    r10 = t129;

    // 0x180d38dd2: xor r10, r14
    r10 = t130;

    // 0x180d38de5: sete r12b
    r12 = t131;

    // 0x180d38df3: mov r8, r13
    r8 = v4782;

    // 0x180d38dfa: xor r8, rax
    r8 = t132;

    // 0x180d38dfd: imul r8, rax
    r8 = t133;

    // 0x180d38e01: mov rcx, r8
    rcx = v5505;

    // 0x180d38e04: shr rcx, 0x3c
    rcx = t134;

    // 0x180d38e08: mov r10, r8
    r10 = v5505;

    // 0x180d38e0b: shr r10, 0x20
    r10 = t135;

    // 0x180d38e0f: shr r10, cl
    r10 = t136;

    // 0x180d38e12: xor r10, r8
    r10 = t137;

    // 0x180d38e15: imul r10, rax
    r10 = t138;

    // 0x180d38e19: xor r10, r14
    r10 = t139;

    // 0x180d38e33: movzx r10d, byte ptr [rdx + rax]
    r10 = t140;

    // 0x180d38e38: sete r8b
    r8 = t141;

    // 0x180d38e46: xor r13, rax
    r13 = t142;

    // 0x180d38e49: imul r13, rax
    r13 = t143;

    // 0x180d38e4d: mov rcx, r13
    rcx = v5585;

    // 0x180d38e50: shr rcx, 0x3c
    rcx = t144;

    // 0x180d38e54: mov rdx, r13
    rdx = v5585;

    // 0x180d38e57: shr rdx, 0x20
    rdx = t145;

    // 0x180d38e5b: shr rdx, cl
    rdx = t146;

    // 0x180d38e5e: and r8d, r12d
    r8 = t147;

    // 0x180d38e64: mov r15, r8
    r15 = v5622;

    // 0x180d38e6b: xor rdx, r13
    rdx = t148;

    // 0x180d38e6e: imul rdx, rax
    rdx = t149;

    // 0x180d38e72: xor rdx, r14
    rdx = t150;

    // 0x180d38e7c: add rbx, r9
    rbx = v5333;

    // 0x180d38e7f: mov rax, rdx
    rax = v5653;

    // 0x180d38e82: sub rax, rbx
    rax = v5679;

    // 0x180d38e8f: xor rsi, r8
    rsi = t151;

    // 0x180d38e92: imul rsi, r8
    rsi = t152;

    // 0x180d38e96: mov rcx, rsi
    rcx = v5698;

    // 0x180d38e99: shr rcx, 0x3c
    rcx = t153;

    // 0x180d38e9d: mov rdi, rsi
    rdi = v5698;

    // 0x180d38ea0: mov rdx, rsi
    rdx = v5698;

    // 0x180d38ea3: shr rdi, 0x20
    rdi = t154;

    // 0x180d38ea7: shr rdi, cl
    rdi = t155;

    // 0x180d38eb4: add rsi, rax
    rsi = t156;

    // 0x180d38eb7: mov r14, qword ptr [rbp - 0x20]
    r14 = v4643;

    // 0x180d38ec3: xor rdi, rdx
    rdi = t157;

    // 0x180d38ec6: imul rdi, r8
    rdi = t158;

    // 0x180d38eca: xor rdi, r11
    rdi = t159;

    // 0x180d38ed8: add rsi, rbx
    rsi = v5671;

    // 0x180d38edb: mov rax, rdi
    rax = v5770;

    // 0x180d38ede: sub rax, rsi
    rax = v5800;

    // 0x180d38eeb: add rdx, rax
    rdx = t160;

    // 0x180d38ef8: mov rax, r10
    rax = v5572;

    // 0x180d38efb: xor rax, r8
    rax = t161;

    // 0x180d38efe: imul rax, r8
    rax = t162;

    // 0x180d38f02: mov rcx, rax
    rcx = v5831;

    // 0x180d38f05: shr rcx, 0x3c
    rcx = t163;

    // 0x180d38f09: mov r11, rax
    r11 = v5831;

    // 0x180d38f0c: shr r11, 0x20
    r11 = t164;

    // 0x180d38f10: shr r11, cl
    r11 = t165;

    // 0x180d38f13: xor r11, rax
    r11 = t166;

    // 0x180d38f20: mov rbx, r10
    rbx = v5572;

    // 0x180d38f23: xor rbx, rax
    rbx = t167;

    // 0x180d38f26: imul rbx, rax
    rbx = t168;

    // 0x180d38f2a: mov rcx, rbx
    rcx = v5878;

    // 0x180d38f2d: shr rcx, 0x3c
    rcx = t169;

    // 0x180d38f31: mov r9, rbx
    r9 = v5878;

    // 0x180d38f34: shr r9, 0x20
    r9 = t170;

    // 0x180d38f38: shr r9, cl
    r9 = t171;

    // 0x180d38f3b: imul r11, r8
    r11 = t172;

    // 0x180d38f3f: xor r9, rbx
    r9 = t173;

    // 0x180d38f42: imul r9, rax
    r9 = t174;

    // 0x180d38f46: xor r9, r11
    r9 = t175;

    // 0x180d38f53: mov r8, r10
    r8 = v5572;

    // 0x180d38f56: xor r8, rax
    r8 = t176;

    // 0x180d38f59: imul r8, rax
    r8 = t177;

    // 0x180d38f5d: mov rcx, r8
    rcx = v5940;

    // 0x180d38f60: shr rcx, 0x3c
    rcx = t178;

    // 0x180d38f64: mov rbx, r8
    rbx = v5940;

    // 0x180d38f67: shr rbx, 0x20
    rbx = t179;

    // 0x180d38f6b: shr rbx, cl
    rbx = t180;

    // 0x180d38f78: xor rcx, r9
    rcx = t181;

    // 0x180d38f82: xor rbx, r8
    rbx = t182;

    // 0x180d38f85: imul rbx, rax
    rbx = t183;

    // 0x180d38f89: xor rbx, r11
    rbx = t184;

    // 0x180d38f96: xor rax, rbx
    rax = t185;

    // 0x180d38f99: mov rbx, rax
    rbx = v6009;

    // 0x180d38fa7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3186;

    // 0x180d38fb4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2877;

    // 0x180d38fcd: sub r9, r8
    r9 = v6072;

    // 0x180d38fdb: mov rax, rcx
    rax = v5971;

    // 0x180d38fde: or rax, rbx
    rax = t186;

    // 0x180d38fe1: sete bl
    rbx = t187;

    // 0x180d38fee: mov r14, r10
    r14 = v5572;

    // 0x180d38ff1: xor r14, rax
    r14 = t188;

    // 0x180d38ff4: imul r14, rax
    r14 = t189;

    // 0x180d38ff8: mov rcx, r14
    rcx = v6121;

    // 0x180d38ffb: shr rcx, 0x3c
    rcx = t190;

    // 0x180d38fff: mov r15, r14
    r15 = v6121;

    // 0x180d39002: shr r15, 0x20
    r15 = t191;

    // 0x180d39006: shr r15, cl
    r15 = t192;

    // 0x180d39009: xor r15, r14
    r15 = t193;

    // 0x180d3900c: imul r15, rax
    r15 = t194;

    // 0x180d39010: and bl, dil
    rbx = t195;

    // 0x180d39013: xor r15, r11
    r15 = t196;

    // 0x180d39023: xor rcx, r15
    rcx = t197;

    // 0x180d3902d: sete r13b
    r13 = t198;

    // 0x180d3903b: mov r15, r10
    r15 = v5572;

    // 0x180d3903e: xor r15, rax
    r15 = t199;

    // 0x180d39041: imul r15, rax
    r15 = t200;

    // 0x180d39045: mov rcx, r15
    rcx = v6215;

    // 0x180d39048: shr rcx, 0x3c
    rcx = t201;

    // 0x180d3904c: mov r14, r15
    r14 = v6215;

    // 0x180d3904f: shr r14, 0x20
    r14 = t202;

    // 0x180d39053: shr r14, cl
    r14 = t203;

    // 0x180d3905c: xor r14, r15
    r14 = t204;

    // 0x180d3905f: imul r14, rax
    r14 = t205;

    // 0x180d39063: xor r14, r11
    r14 = t206;

    // 0x180d39066: sub r14, rsi
    r14 = v6264;

    // 0x180d39069: sub r14, rdx
    r14 = v6271;

    // 0x180d3906c: sub r14, r9
    r14 = v6279;

    // 0x180d39079: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x180d3907d: mov r15, rdx
    r15 = v6297;

    // 0x180d39080: xor r15, rax
    r15 = t207;

    // 0x180d39083: imul r15, rax
    r15 = t208;

    // 0x180d39087: mov rcx, r15
    rcx = v6308;

    // 0x180d3908a: shr rcx, 0x3c
    rcx = t209;

    // 0x180d3908e: mov rbx, r15
    rbx = v6308;

    // 0x180d39091: shr rbx, 0x20
    rbx = t210;

    // 0x180d39095: shr rbx, cl
    rbx = t211;

    // 0x180d390a2: add r11, r14
    r11 = t212;

    // 0x180d390a5: xor rbx, r15
    rbx = t213;

    // 0x180d390a8: imul rbx, rax
    rbx = t214;

    // 0x180d390b6: mov r15, rdx
    r15 = v6297;

    // 0x180d390b9: xor r15, rax
    r15 = t215;

    // 0x180d390bc: imul r15, rax
    r15 = t216;

    // 0x180d390c0: mov rcx, r15
    rcx = v6369;

    // 0x180d390c3: shr rcx, 0x3c
    rcx = t217;

    // 0x180d390c7: mov r14, r15
    r14 = v6369;

    // 0x180d390ca: shr r14, 0x20
    r14 = t218;

    // 0x180d390ce: shr r14, cl
    r14 = t219;

    // 0x180d390d1: xor r14, r15
    r14 = t220;

    // 0x180d390d4: imul r14, rax
    r14 = t221;

    // 0x180d390d8: xor r14, rbx
    r14 = t222;

    // 0x180d390e5: mov r15, rdx
    r15 = v6297;

    // 0x180d390e8: xor r15, rax
    r15 = t223;

    // 0x180d390eb: imul r15, rax
    r15 = t224;

    // 0x180d390ef: mov rcx, r15
    rcx = v6427;

    // 0x180d390f2: shr rcx, 0x3c
    rcx = t225;

    // 0x180d390f6: mov r12, r15
    r12 = v6427;

    // 0x180d390f9: shr r12, 0x20
    r12 = t226;

    // 0x180d390fd: shr r12, cl
    r12 = t227;

    // 0x180d3910a: xor rcx, r14
    rcx = t228;

    // 0x180d3910d: xor r12, r15
    r12 = t229;

    // 0x180d39110: imul r12, rax
    r12 = t230;

    // 0x180d39114: xor r12, rbx
    r12 = t231;

    // 0x180d39121: xor r14, r12
    r14 = t232;

    // 0x180d39124: or r14, rcx
    r14 = t233;

    // 0x180d39131: mov r15, rdx
    r15 = v6297;

    // 0x180d39134: xor r15, rax
    r15 = t234;

    // 0x180d39137: imul r15, rax
    r15 = t235;

    // 0x180d3913b: mov rcx, r15
    rcx = v6510;

    // 0x180d3913e: shr rcx, 0x3c
    rcx = t236;

    // 0x180d39142: mov r12, r15
    r12 = v6510;

    // 0x180d39145: shr r12, 0x20
    r12 = t237;

    // 0x180d39149: shr r12, cl
    r12 = t238;

    // 0x180d3914c: xor r12, r15
    r12 = t239;

    // 0x180d3914f: imul r12, rax
    r12 = t240;

    // 0x180d39153: xor r12, rbx
    r12 = t241;

    // 0x180d39160: xor rax, r12
    rax = t242;

    // 0x180d39170: or rax, r14
    rax = t243;

    // 0x180d39173: sete cl
    rcx = t244;

    // 0x180d39176: mov rdi, rcx
    rdi = v6595;

    // 0x180d39183: mov r14, rdx
    r14 = v6297;

    // 0x180d39186: mov r12, rdx
    r12 = v6297;

    // 0x180d39189: xor r14, rax
    r14 = t245;

    // 0x180d3918c: imul r14, rax
    r14 = t246;

    // 0x180d39190: mov rcx, r14
    rcx = v6612;

    // 0x180d39193: shr rcx, 0x3c
    rcx = t247;

    // 0x180d39197: mov r15, r14
    r15 = v6612;

    // 0x180d3919a: shr r15, 0x20
    r15 = t248;

    // 0x180d3919e: shr r15, cl
    r15 = t249;

    // 0x180d391a4: xor r15, r14
    r15 = t250;

    // 0x180d391a7: imul r15, rax
    r15 = t251;

    // 0x180d391ab: xor r15, rbx
    r15 = t252;

    // 0x180d391ae: sub r15, rsi
    r15 = v6659;

    // 0x180d391b1: sub r15, qword ptr [rbp - 0x50]
    r15 = v6666;

    // 0x180d391b5: sub r15, r9
    r15 = v6674;

    // 0x180d391b8: sub r15, r11
    r15 = v6682;

    // 0x180d391c5: add rax, r15
    rax = t253;

    // 0x180d391c8: add r8, qword ptr [rbp - 0xc8]
    r8 = v2792;

    // 0x180d391cf: add r8, r9
    r8 = v6708;

    // 0x180d391d2: add r8, r11
    r8 = v6716;

    // 0x180d391e6: mov rbx, rdi
    rbx = v6641;

    // 0x180d391f0: add rcx, rax
    rcx = v6734;

    // 0x180d39205: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x180d39209: sub rax, r9
    rax = t254;

    // 0x180d39216: mov r8, r10
    r8 = v5572;

    // 0x180d39219: xor r8, rdi
    r8 = t255;

    // 0x180d3921c: imul r8, rdi
    r8 = t256;

    // 0x180d39220: mov rcx, r8
    rcx = v6808;

    // 0x180d39223: shr rcx, 0x3c
    rcx = t257;

    // 0x180d39227: mov rsi, r8
    rsi = v6808;

    // 0x180d3922a: shr rsi, 0x20
    rsi = t258;

    // 0x180d3922e: shr rsi, cl
    rsi = t259;

    // 0x180d3923b: add rdx, rax
    rdx = t260;

    // 0x180d3923e: xor rsi, r8
    rsi = t261;

    // 0x180d39241: imul rsi, rdi
    rsi = t262;

    // 0x180d3924f: xor r10, rax
    r10 = t263;

    // 0x180d39252: imul r10, rax
    r10 = t264;

    // 0x180d39256: mov rcx, r10
    rcx = v6867;

    // 0x180d39259: shr rcx, 0x3c
    rcx = t265;

    // 0x180d3925d: mov r11, r10
    r11 = v6867;

    // 0x180d39260: shr r11, 0x20
    r11 = t266;

    // 0x180d39264: shr r11, cl
    r11 = t267;

    // 0x180d39267: xor r11, r10
    r11 = t268;

    // 0x180d3926a: imul r11, rax
    r11 = t269;

    // 0x180d3926e: xor r11, rsi
    r11 = t270;

    // 0x180d3927b: xor rax, r11
    rax = t271;

    // 0x180d39288: add rcx, rax
    rcx = t272;

    // 0x180d3928f: mov r10, qword ptr [rbp - 0x10]
    r10 = v6082;

    // 0x180d39297: mov rax, r9
    rax = v6787;

    // 0x180d3929a: sub rcx, r9
    rcx = t273;

    // 0x180d3929d: sub rcx, rdx
    rcx = v6952;

    // 0x180d392a4: add rcx, rdx
    rcx = v6946;

    // 0x180d392a7: add rax, rcx
    rax = v6950;

    // 0x180d392b1: add rcx, rax
    rcx = v6980;

    // 0x180d392b8: mov rax, qword ptr [rbp - 0x30]
    rax = v4782;

    // 0x180d392bc: mov edi, eax
    rdi = t274;

    // 0x180d392c3: and edi, edx
    rdi = t275;

    // 0x180d392c5: mov r9, qword ptr [rbp - 0x58]
    r9 = v4281;

    // 0x180d392c9: imul r9, qword ptr [rbp - 0x48]
    r9 = t276;

    // 0x180d392ce: lea ecx, [r9 + rax]
    rcx = t277;

    // 0x180d392d2: and ecx, edx
    rcx = t278;

    // 0x180d392d4: mov r8, rax
    r8 = v7019;

    // 0x180d392d7: mov r14, rax
    r14 = v7019;

    // 0x180d392da: shr r8, 0x18
    r8 = t279;

    // 0x180d392de: mov esi, r8d
    rsi = t280;

    // 0x180d392e1: and esi, edx
    rsi = t281;

    // 0x180d392e8: mov rdx, r9
    rdx = v7036;

    // 0x180d392eb: shr rdx, 0x18
    rdx = t282;

    // 0x180d392f3: seta al
    rax = t283;

    // 0x180d392f6: add edx, eax
    rdx = t284;

    // 0x180d392f8: add r8d, edx
    r8 = t285;

    // 0x180d392fb: and ebx, r8d
    rbx = t286;

    // 0x180d392fe: shl r8, 0x18
    r8 = t287;

    // 0x180d39302: or rcx, r8
    rcx = t288;

    // 0x180d39305: mov rdi, r14
    rdi = v7053;

    // 0x180d39308: shr rdi, 0x30
    rdi = t289;

    // 0x180d3930c: mov r8, r9
    r8 = v7036;

    // 0x180d3930f: shr r8, 0x30
    r8 = t290;

    // 0x180d39313: add r8d, edi
    r8 = t291;

    // 0x180d3931a: seta dil
    rdi = t292;

    // 0x180d39326: sete sil
    rsi = t293;

    // 0x180d3932a: and esi, eax
    rsi = t294;

    // 0x180d3932c: or esi, edi
    rsi = t295;

    // 0x180d3932e: add esi, r8d
    rsi = t296;

    // 0x180d3933b: and rcx, rax
    rcx = t297;

    // 0x180d3933e: shl rsi, 0x30
    rsi = t298;

    // 0x180d39342: or rcx, rsi
    rcx = t299;

    // 0x180d39353: imul rax, rcx
    rax = t300;

    // 0x180d39357: sub rcx, r12
    rcx = t301;

    // 0x180d3935f: lea rdx, [rcx + r12]
    rdx = v6603;

    // 0x180d39363: mov r9, r12
    r9 = v6603;

    // 0x180d39366: sub rax, rdx
    rax = t302;

    // 0x180d3936e: add rdx, rax
    rdx = v7269;

    // 0x180d39371: add rax, rcx
    rax = v7265;

    // 0x180d3937e: xor rcx, r11
    rcx = t303;

    // 0x180d3938b: add r15, rcx
    r15 = t304;

    // 0x180d3938e: imul r13, r12
    r13 = t305;

    // 0x180d39392: sub r13, rax
    r13 = v7320;

    // 0x180d3939d: add rdx, r13
    rdx = v7285;

    // 0x180d393a0: mov r12, rax
    r12 = v7332;

    // 0x180d393a3: sub r12, r13
    r12 = v7352;

    // 0x180d393a6: mov r14, r12
    r14 = v7354;

    // 0x180d393ad: add rdx, r14
    rdx = v7344;

    // 0x180d393b0: mov ecx, r11d
    rcx = t306;

    // 0x180d393ba: xor cl, 0x9d
    rcx = t307;

    // 0x180d393bd: add cl, 0x84
    rcx = t308;

    // 0x180d393c0: mov rsi, r9
    rsi = v7271;

    // 0x180d393cd: and rsi, r8
    rsi = t309;

    // 0x180d393d0: mov rdi, r15
    rdi = v7312;

    // 0x180d393d3: and rdi, r8
    rdi = t310;

    // 0x180d393dd: lea rdi, [r15 + r9]
    rdi = t311;

    // 0x180d393e8: and rdi, r8
    rdi = t312;

    // 0x180d393eb: mov r8, r9
    r8 = v7271;

    // 0x180d393ee: shr r8, 0x27
    r8 = t313;

    // 0x180d393f9: mov rbx, r15
    rbx = v7312;

    // 0x180d393fc: shr rbx, 0x27
    rbx = t314;

    // 0x180d3940a: adc ebx, r8d
    rbx = t315;

    // 0x180d39411: shl rbx, 0x27
    rbx = t316;

    // 0x180d39415: or rbx, rdi
    rbx = t317;

    // 0x180d39418: mov rsi, rbx
    rsi = v7531;

    // 0x180d3941b: shr rsi, cl
    rsi = t318;

    // 0x180d3941e: sub rax, r9
    rax = t319;

    // 0x180d39421: add rax, rsi
    rax = t320;

    // 0x180d39424: sub rax, r13
    rax = v7555;

    // 0x180d39427: sub rax, r14
    rax = v7563;

    // 0x180d3942a: sub r12, r14
    r12 = v7354;

    // 0x180d39435: add rdx, rax
    rdx = v7368;

    // 0x180d39438: sub r12, rax
    r12 = v7579;

    // 0x180d39443: add r12, rdx
    r12 = v7591;

    // 0x180d39454: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3004;

    // 0x180d39468: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2922;

    // 0x180d3946f: mov r8, r10
    r8 = v7648;

    // 0x180d39472: mov rax, qword ptr [rbp - 0x30]
    rax = v4782;

    // 0x180d39476: sub r8, rax
    r8 = t321;

    // 0x180d39479: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5251;

    // 0x180d39481: lea r13, [rax + rsi]
    r13 = v7652;

    // 0x180d39485: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2991;

    // 0x180d39489: mov rax, rcx
    rax = v7670;

    // 0x180d3948c: sub rax, r13
    rax = t322;

    // 0x180d3948f: add rdx, rax
    rdx = t323;

    // 0x180d39497: add rdi, rcx
    rdi = t324;

    // 0x180d394a4: imul rdi, r9
    rdi = t325;

    // 0x180d394a8: add r13, rdx
    r13 = v7668;

    // 0x180d394ab: sub rdi, r13
    rdi = t326;

    // 0x180d394b8: add r14, rdi
    r14 = t327;

    // 0x180d394bb: add rdx, rsi
    rdx = v7664;

    // 0x180d394be: sub r8, rdx
    r8 = v7654;

    // 0x180d394c6: add r13, r14
    r13 = v7708;

    // 0x180d394c9: sub r8, r14
    r8 = v7742;

    // 0x180d394d6: xor rdx, r11
    rdx = t328;

    // 0x180d394e3: add rsi, rdx
    rsi = t329;

    // 0x180d394e6: mov rdx, rsi
    rdx = v7781;

    // 0x180d394e9: mov rax, r10
    rax = v7648;

    // 0x180d394ec: and rdx, r10
    rdx = t330;

    // 0x180d394ef: add rdx, rdx
    rdx = t331;

    // 0x180d394f2: lea r14, [rsi + r10]
    r14 = t332;

    // 0x180d394f6: mov r10, r14
    r10 = v7808;

    // 0x180d394f9: sub r14, rdx
    r14 = t333;

    // 0x180d394fc: mov rdx, rax
    rdx = v7791;

    // 0x180d394ff: shr rdx, 0x26
    rdx = t334;

    // 0x180d39503: mov r11, rsi
    r11 = v7781;

    // 0x180d39506: shr rsi, 0x26
    rsi = t335;

    // 0x180d3950a: and edx, esi
    rdx = t336;

    // 0x180d3950c: imul r9, rax
    r9 = t337;

    // 0x180d39510: sub r9, r13
    r9 = t338;

    // 0x180d39518: sub r8, r9
    r8 = v7762;

    // 0x180d3951b: mov rdi, r8
    rdi = v7862;

    // 0x180d39523: mov rcx, rax
    rcx = v7791;

    // 0x180d39526: mov rsi, rax
    rsi = v7791;

    // 0x180d39533: and rcx, rax
    rcx = t339;

    // 0x180d39536: and r10, rax
    r10 = t340;

    // 0x180d39539: shr rsi, 0x27
    rsi = t341;

    // 0x180d3953d: shr r11, 0x27
    r11 = t342;

    // 0x180d39544: adc r11d, esi
    r11 = t343;

    // 0x180d39547: and r14, rax
    r14 = t344;

    // 0x180d3954d: sbb r11d, edx
    r11 = t345;

    // 0x180d39550: shl r11, 0x27
    r11 = t346;

    // 0x180d39554: or r11, r14
    r11 = t347;

    // 0x180d39557: add r9, r13
    r9 = v7754;

    // 0x180d3955a: add r9, rdi
    r9 = v7965;

    // 0x180d3955d: sub r8, rdi
    r8 = v7862;

    // 0x180d39560: mov r13, r11
    r13 = v7958;

    // 0x180d39563: sub r13, r9
    r13 = t348;

    // 0x180d39566: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6246;

    // 0x180d39571: sub r8, r13
    r8 = v7981;

    // 0x180d39574: add r13, r9
    r13 = v7973;

    // 0x180d39577: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6641;

    // 0x180d39582: add r13, r8
    r13 = v8013;

    // 0x180d39585: mov rax, qword ptr [rbp - 0x88]
    rax = v2939;

    // 0x180d3958c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3019;

    // 0x180d39593: sub rax, rcx
    rax = t349;

    // 0x180d39596: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5251;

    // 0x180d3959e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5622;

    // 0x180d395a2: or rdi, qword ptr [rbp - 0x40]
    rdi = v5341;

    // 0x180d395ad: add rcx, rsi
    rcx = v8037;

    // 0x180d395b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2965;

    // 0x180d395b4: sub rdx, rcx
    rdx = t350;

    // 0x180d395bb: add rsi, rdx
    rsi = v8091;

    // 0x180d395be: sub rax, rsi
    rax = v8039;

    // 0x180d395c1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5741;

    // 0x180d395c5: mov r8, qword ptr [rbp - 0x10]
    r8 = v6082;

    // 0x180d395c9: or rsi, r8
    rsi = v8113;

    // 0x180d395d0: add r15, qword ptr [rbp - 0x30]
    r15 = t351;

    // 0x180d395de: and r15, rdi
    r15 = t352;

    // 0x180d395e8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7478;

    // 0x180d395ef: adc edi, dword ptr [rbp - 0x120]
    rdi = t353;

    // 0x180d395f5: shl rdi, 0x27
    rdi = t354;

    // 0x180d395f9: add rcx, rsi
    rcx = v8073;

    // 0x180d395fc: sub r15, rcx
    r15 = t355;

    // 0x180d395ff: sub r15, rdx
    r15 = v8177;

    // 0x180d39602: add r15, rdi
    r15 = t356;

    // 0x180d39605: sub rax, rsi
    rax = v8103;

    // 0x180d39608: add rcx, rdx
    rcx = v8169;

    // 0x180d3960f: sub rax, r15
    rax = v8201;

    // 0x180d39612: add rcx, r15
    rcx = v8209;

    // 0x180d39619: add rcx, rax
    rcx = v8229;

    // 0x180d3961c: mov rax, qword ptr [rbp - 0x100]
    rax = v6184;

    // 0x180d39623: or rax, qword ptr [rbp - 0x108]
    rax = t357;

    // 0x180d3962a: or rax, qword ptr [rbp - 0x110]
    rax = t358;

    // 0x180d39631: mov rax, qword ptr [rbp - 0x130]
    rax = v2673;

    // 0x180d39638: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6759;

    // 0x180d3963f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7000;

    // 0x180d39656: mov r12, rax
    r12 = v8265;

    // 0x180d39659: setne al
    rax = t359;

    // 0x180d39660: or al, sil
    rax = t360;

    // 0x180d39663: movzx ecx, al
    rcx = t361;

    // 0x180d39666: mov r13, rcx
    r13 = v8341;

    // 0x180d39669: or r13, r10
    r13 = v8343;

    // 0x180d3966c: mov rax, qword ptr [rbp - 0x150]
    rax = v2952;

    // 0x180d39673: sub rax, r11
    rax = t362;

    // 0x180d39676: imul rax, r13
    rax = t363;

    // 0x180d3967a: add rax, r11
    rax = t364;

    // 0x180d39685: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x180d39689: add rax, 0x20
    rax = t365;

    // 0x180d39697: and rax, rdx
    rax = t366;

    // 0x180d3969e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7458;

    // 0x180d396a5: adc edx, 0
    rdx = t367;

    // 0x180d396a8: shl rdx, 0x27
    rdx = t368;

    // 0x180d396ac: or rdx, rax
    rdx = t369;

    // 0x180d396b9: imul rax, rdx
    rax = t370;

    // 0x180d396bd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2965;

    // 0x180d396c1: sub rax, rdx
    rax = t371;

    // 0x180d396c8: add rdx, rax
    rdx = v8443;

    // 0x180d396cb: sub rbx, rdx
    rbx = t372;

    // 0x180d396d2: add rdx, rbx
    rdx = v8457;

    // 0x180d396d5: add rbx, rax
    rbx = v8453;

    // 0x180d396df: add rbx, rdx
    rbx = v8477;

    // 0x180d396f4: mov r9, qword ptr [rbp - 0x148]
    r9 = v2885;

    // 0x180d3971a: or rsi, r10
    rsi = v8555;

    // 0x180d3971d: or rsi, r14
    rsi = v8562;

    // 0x180d39720: mov r15, r14
    r15 = v7999;

    // 0x180d39723: imul rsi, rdx
    rsi = v8534;

    // 0x180d3974d: mov r11, qword ptr [rbp - 0x50]
    r11 = v6925;

    // 0x180d39751: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7436;

    // 0x180d39758: lea rdx, [rsi + r11]
    rdx = t373;

    // 0x180d3975c: or rsi, r11
    rsi = t374;

    // 0x180d3975f: mov rdi, rsi
    rdi = v8623;

    // 0x180d39762: mov rsi, rdx
    rsi = v8621;

    // 0x180d39765: sub rdx, rdi
    rdx = t375;

    // 0x180d39768: mov rdi, r11
    rdi = v8617;

    // 0x180d39775: and rdi, r14
    rdi = t376;

    // 0x180d39778: and rsi, r14
    rsi = t377;

    // 0x180d3977b: shr r11, 0x27
    r11 = t378;

    // 0x180d3977f: mov r8, qword ptr [rbp - 0x58]
    r8 = v7505;

    // 0x180d39783: mov ebx, r8d
    rbx = t315;

    // 0x180d39786: or ebx, r11d
    rbx = t379;

    // 0x180d3978c: adc r8d, r11d
    r8 = t380;

    // 0x180d3978f: and rdx, r14
    rdx = t381;

    // 0x180d39795: sbb r8d, ebx
    r8 = t382;

    // 0x180d39798: shl r8, 0x27
    r8 = t383;

    // 0x180d3979c: or r8, rdx
    r8 = t384;

    // 0x180d3979f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2978;

    // 0x180d397a6: sub rdx, r8
    rdx = t385;

    // 0x180d397a9: imul rdx, r13
    rdx = t386;

    // 0x180d397ad: add rdx, r8
    rdx = t387;

    // 0x180d397b8: and al, cl
    rax = t388;

    // 0x180d397ba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2939;

    // 0x180d397c1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2991;

    // 0x180d397c5: sub rdx, rcx
    rdx = t389;

    // 0x180d397c8: movzx eax, al
    rax = t390;

    // 0x180d397cb: or rax, r10
    rax = v8788;

    // 0x180d397ce: imul rax, rdx
    rax = t391;

    // 0x180d397d2: add rax, rcx
    rax = t392;

    // 0x180d397eb: mov r8, qword ptr [rbp - 0x20]
    r8 = v5741;

    // 0x180d397ef: mov rax, r8
    rax = v8829;

    // 0x180d397f2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5251;

    // 0x180d397f6: or rax, rbx
    rax = v8833;

    // 0x180d397f9: or rax, qword ptr [rbp - 0xd0]
    rax = v8055;

    // 0x180d39800: mov r11, qword ptr [rbp - 0x78]
    r11 = v3004;

    // 0x180d39814: mov rsi, rax
    rsi = v8842;

    // 0x180d3981b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2922;

    // 0x180d39822: sub rdi, rsi
    rdi = v8875;

    // 0x180d39825: sub rdi, rcx
    rdi = t393;

    // 0x180d39828: add rdi, rdx
    rdi = t394;

    // 0x180d3982b: sub r11, rsi
    r11 = v8861;

    // 0x180d3982e: add rsi, rcx
    rsi = v8822;

    // 0x180d39831: mov rcx, r15
    rcx = v8576;

    // 0x180d39834: mov r14, qword ptr [rbp - 0x10]
    r14 = v6082;

    // 0x180d39838: or rcx, r14
    rcx = v8919;

    // 0x180d3983f: sub r11, rdi
    r11 = v8901;

    // 0x180d39842: add rsi, rdi
    rsi = v8909;

    // 0x180d39856: add rdx, r11
    rdx = v8950;

    // 0x180d39861: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4145;

    // 0x180d39868: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4782;

    // 0x180d3986c: sub rdx, rsi
    rdx = t395;

    // 0x180d3986f: imul rdx, r13
    rdx = t396;

    // 0x180d39873: add rdx, rsi
    rdx = t397;

    // 0x180d39888: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4675;

    // 0x180d3988f: imul rdx, rdi
    rdx = t398;

    // 0x180d39893: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3019;

    // 0x180d3989a: sub rdx, rsi
    rdx = t399;

    // 0x180d398a1: sub rdi, rsi
    rdi = t400;

    // 0x180d398a4: sub rdi, rdx
    rdi = v9038;

    // 0x180d398ab: add rdi, rdx
    rdi = v9034;

    // 0x180d398ae: add rsi, rdi
    rsi = v9024;

    // 0x180d398b8: add rdi, rsi
    rdi = v9066;

    // 0x180d398cd: xor rdx, qword ptr [rbp - 0xf8]
    rdx = t401;

    // 0x180d398de: add rsi, rdx
    rsi = t402;

    // 0x180d398e1: mov rdx, rsi
    rdx = v9116;

    // 0x180d398ee: and rdx, r11
    rdx = t403;

    // 0x180d398f1: lea rdi, [rsi + r9]
    rdi = t404;

    // 0x180d398f5: and rdi, r11
    rdi = t405;

    // 0x180d398fc: shr rsi, 0x27
    rsi = t406;

    // 0x180d39903: adc esi, r9d
    rsi = t407;

    // 0x180d39906: shl rsi, 0x27
    rsi = t408;

    // 0x180d3990a: or rsi, rdi
    rsi = t409;

    // 0x180d3990d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3032;

    // 0x180d39914: sub rdx, rsi
    rdx = t410;

    // 0x180d39917: imul rdx, r13
    rdx = t411;

    // 0x180d3991b: add rdx, rsi
    rdx = t412;

    // 0x180d39926: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3045;

    // 0x180d3992d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3703;

    // 0x180d39934: sub rsi, rdi
    rsi = v9222;

    // 0x180d3993b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x180d3993f: sub rdx, rdi
    rdx = v9238;

    // 0x180d39942: sub rdx, rax
    rdx = v9240;

    // 0x180d3994d: sub rsi, rax
    rsi = v9226;

    // 0x180d39950: add rcx, rdx
    rcx = v9256;

    // 0x180d39953: sub rsi, rdx
    rsi = v9262;

    // 0x180d3995a: add rsi, rcx
    rsi = v9270;

    // 0x180d39965: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5653;

    // 0x180d3996c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5770;

    // 0x180d39973: sub rdx, rcx
    rdx = t413;

    // 0x180d39980: add rax, rdx
    rax = t414;

    // 0x180d39987: add rax, rcx
    rax = v9309;

    // 0x180d39994: sub rcx, rax
    rcx = t415;

    // 0x180d39997: add rax, qword ptr [rbp - 0xc8]
    rax = t416;

    // 0x180d399a8: add rdx, rax
    rdx = t417;

    // 0x180d399af: add rdx, rcx
    rdx = v9363;

    // 0x180d399e0: add rcx, rdx
    rcx = v9406;

    // 0x180d399e8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5622;

    // 0x180d399ec: or rdi, r8
    rdi = v8829;

    // 0x180d399ef: sub rdx, rcx
    rdx = v9402;

    // 0x180d399fc: add rsi, rdx
    rsi = v9437;

    // 0x180d39a03: sub rdx, rsi
    rdx = v9429;

    // 0x180d39a10: add rdi, rdx
    rdi = v9459;

    // 0x180d39a17: sub rdx, rdi
    rdx = v9451;

    // 0x180d39a24: add r8, rdx
    r8 = v9481;

    // 0x180d39a2b: sub rdx, r8
    rdx = v9473;

    // 0x180d39a38: add r9, rdx
    r9 = v9503;

    // 0x180d39a3f: add rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x180d39a46: add rax, rcx
    rax = v9517;

    // 0x180d39a49: add rax, rsi
    rax = v9525;

    // 0x180d39a4c: add rax, rdi
    rax = v9533;

    // 0x180d39a4f: add rax, r8
    rax = v9541;

    // 0x180d39a52: add rax, r9
    rax = v9549;

    // 0x180d39a6d: pop rbp
    rbp = v2057;

    // 0x1803c7c6e: mov rsp, r12
    rsp = v8326;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8280;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7611;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8027;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8241;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8366;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8505;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8748;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8801;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8962;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8997;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9086;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9203;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9290;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180059ef0: mov rdi, rcx
    rdi = v9623;

    // 0x180059f02: mov r9, rdx
    r9 = v9625;

    // 0x180059f05: imul r9, r8
    r9 = t418;

    // 0x180059f09: mov rdx, r9
    rdx = v9808;

    // 0x180059f0c: shr rdx, 0x20
    rdx = t419;

    // 0x180059f10: mov rcx, r9
    rcx = v9808;

    // 0x180059f13: shr rcx, 0x3c
    rcx = t420;

    // 0x180059f17: mov rax, rdx
    rax = v9814;

    // 0x180059f1a: shr rax, cl
    rax = t421;

    // 0x180059f27: xor rax, r9
    rax = t422;

    // 0x180059f2a: shr rdx, cl
    rdx = t423;

    // 0x180059f2d: imul rax, r8
    rax = t424;

    // 0x180059f31: mov r10, qword ptr [rsp + 0x28]
    r10 = v9625;

    // 0x180059f36: xor rax, r10
    rax = t425;

    // 0x180059f39: xor rdx, r9
    rdx = t426;

    // 0x180059f3c: imul rdx, r8
    rdx = t427;

    // 0x180059f40: xor rdx, r10
    rdx = t428;

    // 0x180059f4d: imul rcx, rdx
    rcx = t429;

    // 0x180059f5b: xor r8, r10
    r8 = t430;

    // 0x180059f5e: xor r8, rcx
    r8 = t431;

    // 0x180059f70: imul rcx, rdx
    rcx = t432;

    // 0x180059f7e: xor r8, r10
    r8 = t433;

    // 0x180059f81: xor r8, rcx
    r8 = t434;

    // 0x180059f93: imul rcx, rdx
    rcx = t435;

    // 0x180059fa1: xor r8, r10
    r8 = t436;

    // 0x180059fa4: xor r8, rcx
    r8 = t437;

    // 0x180059fb6: imul rcx, rdx
    rcx = t438;

    // 0x180059fc4: xor r12, rcx
    r12 = t439;

    // 0x180059fd1: imul rcx, rax
    rcx = t440;

    // 0x180059fdc: sub rbp, rcx
    rbp = t441;

    // 0x180059fe9: imul rcx, rax
    rcx = t442;

    // 0x180059ff4: sub rsi, rcx
    rsi = t443;

    // 0x18005a001: imul rcx, rax
    rcx = t444;

    // 0x18005a00c: sub rbx, rcx
    rbx = t445;

    // 0x18005a019: imul rcx, rax
    rcx = t446;

    // 0x18005a024: sub r14, rcx
    r14 = t447;

    // 0x18005a027: mov rcx, qword ptr [rdi + 0x10]
    rcx = v3612;

    // 0x18005a02b: mov rdx, qword ptr [rsp + 0x28]
    rdx = v9625;

    // 0x18005a030: call rbp
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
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
    *(uint8_t*)0x7fff001fee7f = t455;
    *(uint8_t*)0x7fff001fee7e = t456;
    *(uint8_t*)0x7fff001fee7d = t457;
    *(uint8_t*)0x7fff001fee7c = t458;
    *(uint8_t*)0x7fff001fee7b = t459;
    *(uint8_t*)0x7fff001fee7a = t460;
    *(uint8_t*)0x7fff001fee79 = t461;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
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
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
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
    *(uint8_t*)0x7fff001feee7 = t483;
    *(uint8_t*)0x7fff001feee6 = t484;
    *(uint8_t*)0x7fff001feee5 = t485;
    *(uint8_t*)0x7fff001feee4 = t486;
    *(uint8_t*)0x7fff001feee3 = t487;
    *(uint8_t*)0x7fff001feee2 = t488;
    *(uint8_t*)0x7fff001feee1 = t489;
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
    *(uint8_t*)0x7fff001feeff = t490;
    *(uint8_t*)0x7fff001feefe = t491;
    *(uint8_t*)0x7fff001feefd = t492;
    *(uint8_t*)0x7fff001feefc = t493;
    *(uint8_t*)0x7fff001feefb = t494;
    *(uint8_t*)0x7fff001feefa = t495;
    *(uint8_t*)0x7fff001feef9 = t496;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t497;
    *(uint8_t*)0x7fff001fef0e = t498;
    *(uint8_t*)0x7fff001fef0d = t499;
    *(uint8_t*)0x7fff001fef0c = t500;
    *(uint8_t*)0x7fff001fef0b = t501;
    *(uint8_t*)0x7fff001fef0a = t502;
    *(uint8_t*)0x7fff001fef09 = t503;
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
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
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
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t518;
    *(uint8_t*)0x7fff001fef7e = t519;
    *(uint8_t*)0x7fff001fef7d = t520;
    *(uint8_t*)0x7fff001fef7c = t521;
    *(uint8_t*)0x7fff001fef7b = t522;
    *(uint8_t*)0x7fff001fef7a = t523;
    *(uint8_t*)0x7fff001fef79 = t524;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbe = t526;
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbc = t528;
    *(uint8_t*)0x7fff001fefbb = t529;
    *(uint8_t*)0x7fff001fefba = t530;
    *(uint8_t*)0x7fff001fefb9 = t531;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c3ac7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181636df8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181636e09: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d384fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t525;
    *(uint8_t*)0x7fff001fee36 = t526;
    *(uint8_t*)0x7fff001fee35 = t527;
    *(uint8_t*)0x7fff001fee34 = t528;
    *(uint8_t*)0x7fff001fee33 = t529;
    *(uint8_t*)0x7fff001fee32 = t530;
    *(uint8_t*)0x7fff001fee31 = t531;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d3850a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x14;
    *(uint8_t*)0x7fff001fed6e = 0x34;
    *(uint8_t*)0x7fff001fed6d = 0x45;
    *(uint8_t*)0x7fff001fed6c = 0x58;
    *(uint8_t*)0x7fff001fed6b = 0x78;
    *(uint8_t*)0x7fff001fed6a = 0xc;
    *(uint8_t*)0x7fff001fed69 = 0xad;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180d38516: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t532;
    *(uint8_t*)0x7fff001fedd6 = t533;
    *(uint8_t*)0x7fff001fedd5 = t534;
    *(uint8_t*)0x7fff001fedd4 = t535;
    *(uint8_t*)0x7fff001fedd3 = t536;
    *(uint8_t*)0x7fff001fedd2 = t537;
    *(uint8_t*)0x7fff001fedd1 = t538;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180d3851f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t539;
    *(uint8_t*)0x7fff001fedce = t540;
    *(uint8_t*)0x7fff001fedcd = t541;
    *(uint8_t*)0x7fff001fedcc = t542;
    *(uint8_t*)0x7fff001fedcb = t543;
    *(uint8_t*)0x7fff001fedca = t544;
    *(uint8_t*)0x7fff001fedc9 = t545;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x180d38528: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x180d38541: cmp r10, rax
    *(bytes<0>*)<sym> = 0x95ac4a796563a94d;

    // 0x180d38544: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180d38554: cmp r10, rax
    *(bytes<0>*)<sym> = 0x95ac4a796563a94e;

    // 0x180d38595: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t546;
    *(uint8_t*)0x7fff001fed7e = t547;
    *(uint8_t*)0x7fff001fed7d = t548;
    *(uint8_t*)0x7fff001fed7c = t549;
    *(uint8_t*)0x7fff001fed7b = t550;
    *(uint8_t*)0x7fff001fed7a = t551;
    *(uint8_t*)0x7fff001fed79 = t552;
    *(uint64_t*)0x7fff001fed78 = v2922;

    // 0x180d385a8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t553;
    *(uint8_t*)0x7fff001fedae = t554;
    *(uint8_t*)0x7fff001fedad = t555;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint8_t*)0x7fff001fedab = t557;
    *(uint8_t*)0x7fff001fedaa = t558;
    *(uint8_t*)0x7fff001feda9 = t559;
    *(uint64_t*)0x7fff001feda8 = v2939;

    // 0x180d385b7: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t560;
    *(uint8_t*)0x7fff001fece6 = t561;
    *(uint8_t*)0x7fff001fece5 = t562;
    *(uint8_t*)0x7fff001fece4 = t563;
    *(uint8_t*)0x7fff001fece3 = t564;
    *(uint8_t*)0x7fff001fece2 = t565;
    *(uint8_t*)0x7fff001fece1 = t566;
    *(uint64_t*)0x7fff001fece0 = v2952;

    // 0x180d385c6: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v2965;

    // 0x180d385d2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t574;
    *(uint8_t*)0x7fff001fecd6 = t575;
    *(uint8_t*)0x7fff001fecd5 = t576;
    *(uint8_t*)0x7fff001fecd4 = t577;
    *(uint8_t*)0x7fff001fecd3 = t578;
    *(uint8_t*)0x7fff001fecd2 = t579;
    *(uint8_t*)0x7fff001fecd1 = t580;
    *(uint64_t*)0x7fff001fecd0 = v2978;

    // 0x180d385e1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t581;
    *(uint8_t*)0x7fff001fedb6 = t582;
    *(uint8_t*)0x7fff001fedb5 = t583;
    *(uint8_t*)0x7fff001fedb4 = t584;
    *(uint8_t*)0x7fff001fedb3 = t585;
    *(uint8_t*)0x7fff001fedb2 = t586;
    *(uint8_t*)0x7fff001fedb1 = t587;
    *(uint64_t*)0x7fff001fedb0 = v2991;

    // 0x180d385ed: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3004;

    // 0x180d38601: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t588;
    *(uint8_t*)0x7fff001feda6 = t589;
    *(uint8_t*)0x7fff001feda5 = t590;
    *(uint8_t*)0x7fff001feda4 = t591;
    *(uint8_t*)0x7fff001feda3 = t592;
    *(uint8_t*)0x7fff001feda2 = t593;
    *(uint8_t*)0x7fff001feda1 = t594;
    *(uint64_t*)0x7fff001feda0 = v3019;

    // 0x180d38610: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3032;

    // 0x180d3861f: mov qword ptr [rsi + rbx], rdx
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v2952;

    // 0x180d38644: mov qword ptr [rsi + rbx], r8
    *(uint8_t*)0x7fff001fed9f = t567;
    *(uint8_t*)0x7fff001fed9e = t568;
    *(uint8_t*)0x7fff001fed9d = t569;
    *(uint8_t*)0x7fff001fed9c = t570;
    *(uint8_t*)0x7fff001fed9b = t571;
    *(uint8_t*)0x7fff001fed9a = t572;
    *(uint8_t*)0x7fff001fed99 = t573;
    *(uint64_t*)0x7fff001fed98 = v2965;

    // 0x180d38669: mov qword ptr [rsi + rbx], r9
    *(uint8_t*)0x7fff001fed9f = t588;
    *(uint8_t*)0x7fff001fed9e = t589;
    *(uint8_t*)0x7fff001fed9d = t590;
    *(uint8_t*)0x7fff001fed9c = t591;
    *(uint8_t*)0x7fff001fed9b = t592;
    *(uint8_t*)0x7fff001fed9a = t593;
    *(uint8_t*)0x7fff001fed99 = t594;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x180d3868e: mov qword ptr [rsi + rbx], r14
    *(uint64_t*)0x7fff001fed98 = v3004;

    // 0x180d386d0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xb9a788ba1a37ffa6;

    // 0x180d386da: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001fed9f = t595;
    *(uint8_t*)0x7fff001fed9e = t596;
    *(uint8_t*)0x7fff001fed9d = t597;
    *(uint8_t*)0x7fff001fed9c = t598;
    *(uint8_t*)0x7fff001fed9b = t599;
    *(uint8_t*)0x7fff001fed9a = t600;
    *(uint8_t*)0x7fff001fed99 = t601;
    *(uint64_t*)0x7fff001fed98 = v3017;

    // 0x180d3870e: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2885;

    // 0x180d38752: mov qword ptr [r10 + r8], r13
    *(uint8_t*)0xf = t602;
    *(uint8_t*)0xe = t603;
    *(uint8_t*)0xd = t604;
    *(uint8_t*)0xc = t605;
    *(uint8_t*)0xb = t606;
    *(uint8_t*)0xa = t607;
    *(uint8_t*)0x9 = t608;
    *(uint64_t*)0x8 = v3400;

    // 0x180d38784: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7 = t609;
    *(uint8_t*)0x6 = t610;
    *(uint8_t*)0x5 = t611;
    *(uint8_t*)0x4 = t612;
    *(uint8_t*)0x3 = t613;
    *(uint8_t*)0x2 = t614;
    *(uint8_t*)0x1 = t615;
    *(uint64_t*)0x0 = v3045;

    // 0x180d387cc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t609;
    *(uint8_t*)0x7fff001fecde = t610;
    *(uint8_t*)0x7fff001fecdd = t611;
    *(uint8_t*)0x7fff001fecdc = t612;
    *(uint8_t*)0x7fff001fecdb = t613;
    *(uint8_t*)0x7fff001fecda = t614;
    *(uint8_t*)0x7fff001fecd9 = t615;
    *(uint64_t*)0x7fff001fecd8 = v3045;

    // 0x180d387f8: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x17 = t616;
    *(uint8_t*)0x16 = t617;
    *(uint8_t*)0x15 = t618;
    *(uint8_t*)0x14 = t619;
    *(uint8_t*)0x13 = t620;
    *(uint8_t*)0x12 = t621;
    *(uint8_t*)0x11 = t622;
    *(uint64_t*)0x10 = v3612;

    // 0x180d3882d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3292;

    // 0x180d3889f: mov qword ptr [r9 + rdx], r11
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x60;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x4;
    *(uint64_t*)0x50 = v3795;

    // 0x180d3890b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x4d;
    *(uint8_t*)0x7fff001fee0e = 0xf9;
    *(uint8_t*)0x7fff001fee0d = 0x9;
    *(uint8_t*)0x7fff001fee0c = 0xfe;
    *(uint8_t*)0x7fff001fee0b = 0x37;
    *(uint8_t*)0x7fff001fee0a = 0xbc;
    *(uint8_t*)0x7fff001fee09 = 0x54;
    *(uint64_t*)0x7fff001fee08 = v3186;

    // 0x180d3892c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x180d3895a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3703;

    // 0x180d3896b: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d38983: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d389a1: add r15d, 0x50
    *(bytes<0>*)<sym> = t623;

    // 0x180d389aa: and r15d, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x180d389b0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t625;
    *(uint8_t*)0x7fff001fecf6 = t626;
    *(uint8_t*)0x7fff001fecf5 = t627;
    *(uint8_t*)0x7fff001fecf4 = t628;
    *(uint8_t*)0x7fff001fecf3 = t629;
    *(uint8_t*)0x7fff001fecf2 = t630;
    *(uint8_t*)0x7fff001fecf1 = t631;
    *(uint64_t*)0x7fff001fecf0 = v4145;

    // 0x180d389be: cmp r15d, 0x50
    *(bytes<0>*)<sym> = t632;

    // 0x180d389c6: add ecx, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x180d389dd: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t634;

    // 0x180d389e7: and r11d, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x180d389ea: add r11d, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x180d38a07: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4281;

    // 0x180d38a36: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x180d38b19: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v3989;

    // 0x180d38b31: cmp r10, rax
    *(bytes<0>*)<sym> = t637;

    // 0x180d38b3c: and eax, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x180d38b3f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t639;
    *(uint8_t*)0x7fff001fee16 = t640;
    *(uint8_t*)0x7fff001fee15 = t641;
    *(uint8_t*)0x7fff001fee14 = t642;
    *(uint8_t*)0x7fff001fee13 = t643;
    *(uint8_t*)0x7fff001fee12 = t644;
    *(uint8_t*)0x7fff001fee11 = t645;
    *(uint64_t*)0x7fff001fee10 = v4643;

    // 0x180d38b55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t646;
    *(uint8_t*)0x7fff001fecfe = t647;
    *(uint8_t*)0x7fff001fecfd = t648;
    *(uint8_t*)0x7fff001fecfc = t649;
    *(uint8_t*)0x7fff001fecfb = t650;
    *(uint8_t*)0x7fff001fecfa = t651;
    *(uint8_t*)0x7fff001fecf9 = t652;
    *(uint64_t*)0x7fff001fecf8 = v4675;

    // 0x180d38b7f: cmp rcx, rax
    *(bytes<0>*)<sym> = t653;

    // 0x180d38b82: adc edx, 0
    *(bytes<0>*)<sym> = t654;

    // 0x180d38ba9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t655;
    *(uint8_t*)0x7fff001fed16 = t656;
    *(uint8_t*)0x7fff001fed15 = t657;
    *(uint8_t*)0x7fff001fed14 = t658;
    *(uint8_t*)0x7fff001fed13 = t659;
    *(uint8_t*)0x7fff001fed12 = t660;
    *(uint8_t*)0x7fff001fed11 = t661;
    *(uint64_t*)0x7fff001fed10 = v4786;

    // 0x180d38bb7: cmp rdx, 0x19
    *(bytes<0>*)<sym> = t662;

    // 0x180d38bbb: adc eax, 0
    *(bytes<0>*)<sym> = t663;

    // 0x180d38cfe: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe9f652f8517f395d;

    // 0x180d38d32: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5251;

    // 0x180d38d77: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5341;

    // 0x180d38d9c: cmp r10, rax
    *(bytes<0>*)<sym> = t664;

    // 0x180d38de2: cmp r10, rax
    *(bytes<0>*)<sym> = t665;

    // 0x180d38df6: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = v4782;

    // 0x180d38e29: cmp r10, rax
    *(bytes<0>*)<sym> = t673;

    // 0x180d38e33: movzx r10d, byte ptr [rdx + rax]
    *(bytes<0>*)<sym> = t674;

    // 0x180d38e5e: and r8d, r12d
    *(bytes<0>*)<sym> = t675;

    // 0x180d38e67: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5622;

    // 0x180d38e75: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t676;
    *(uint8_t*)0x7fff001fed0e = t677;
    *(uint8_t*)0x7fff001fed0d = t678;
    *(uint8_t*)0x7fff001fed0c = t679;
    *(uint8_t*)0x7fff001fed0b = t680;
    *(uint8_t*)0x7fff001fed0a = t681;
    *(uint8_t*)0x7fff001fed09 = t682;
    *(uint64_t*)0x7fff001fed08 = v5653;

    // 0x180d38ebf: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5741;

    // 0x180d38ecd: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t683;
    *(uint8_t*)0x7fff001fed1e = t684;
    *(uint8_t*)0x7fff001fed1d = t685;
    *(uint8_t*)0x7fff001fed1c = t686;
    *(uint8_t*)0x7fff001fed1b = t687;
    *(uint8_t*)0x7fff001fed1a = t688;
    *(uint8_t*)0x7fff001fed19 = t689;
    *(uint64_t*)0x7fff001fed18 = v5770;

    // 0x180d38f7b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t690;
    *(uint8_t*)0x7fff001fed26 = t691;
    *(uint8_t*)0x7fff001fed25 = t692;
    *(uint8_t*)0x7fff001fed24 = t693;
    *(uint8_t*)0x7fff001fed23 = t694;
    *(uint8_t*)0x7fff001fed22 = t695;
    *(uint8_t*)0x7fff001fed21 = t696;
    *(uint64_t*)0x7fff001fed20 = v5971;

    // 0x180d38f9c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t697;
    *(uint8_t*)0x7fff001fed2e = t698;
    *(uint8_t*)0x7fff001fed2d = t699;
    *(uint8_t*)0x7fff001fed2c = t700;
    *(uint8_t*)0x7fff001fed2b = t701;
    *(uint8_t*)0x7fff001fed2a = t702;
    *(uint8_t*)0x7fff001fed29 = t703;
    *(uint64_t*)0x7fff001fed28 = v6009;

    // 0x180d38faf: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xf0;

    // 0x180d38fbf: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6029;

    // 0x180d38fd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6082;

    // 0x180d39026: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t704;
    *(uint8_t*)0x7fff001fed36 = t705;
    *(uint8_t*)0x7fff001fed35 = t706;
    *(uint8_t*)0x7fff001fed34 = t707;
    *(uint8_t*)0x7fff001fed33 = t708;
    *(uint8_t*)0x7fff001fed32 = t709;
    *(uint8_t*)0x7fff001fed31 = t710;
    *(uint64_t*)0x7fff001fed30 = v6184;

    // 0x180d39163: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6246;

    // 0x180d391e9: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6641;

    // 0x180d391f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc7;
    *(uint8_t*)0x7fff001fee1e = 0x32;
    *(uint8_t*)0x7fff001fee1d = 0x3a;
    *(uint8_t*)0x7fff001fee1c = 0xe6;
    *(uint8_t*)0x7fff001fee1b = 0xd7;
    *(uint8_t*)0x7fff001fee1a = 0xd5;
    *(uint8_t*)0x7fff001fee19 = 0x6d;
    *(uint64_t*)0x7fff001fee18 = v6759;

    // 0x180d3928b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t711;
    *(uint8_t*)0x7fff001fede6 = t712;
    *(uint8_t*)0x7fff001fede5 = t713;
    *(uint8_t*)0x7fff001fede4 = t714;
    *(uint8_t*)0x7fff001fede3 = t715;
    *(uint8_t*)0x7fff001fede2 = t716;
    *(uint8_t*)0x7fff001fede1 = t717;
    *(uint64_t*)0x7fff001fede0 = v6925;

    // 0x180d392b4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t718;
    *(uint8_t*)0x7fff001fedd6 = t719;
    *(uint8_t*)0x7fff001fedd5 = t720;
    *(uint8_t*)0x7fff001fedd4 = t721;
    *(uint8_t*)0x7fff001fedd3 = t722;
    *(uint8_t*)0x7fff001fedd2 = t723;
    *(uint8_t*)0x7fff001fedd1 = t724;
    *(uint64_t*)0x7fff001fedd0 = v7000;

    // 0x180d392bc: mov edi, eax
    *(bytes<0>*)<sym> = t725;

    // 0x180d392c3: and edi, edx
    *(bytes<0>*)<sym> = t726;

    // 0x180d392ce: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t727;

    // 0x180d392d2: and ecx, edx
    *(bytes<0>*)<sym> = t728;

    // 0x180d392de: mov esi, r8d
    *(bytes<0>*)<sym> = t729;

    // 0x180d392e1: and esi, edx
    *(bytes<0>*)<sym> = t730;

    // 0x180d392f1: cmp edi, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x180d392f6: add edx, eax
    *(bytes<0>*)<sym> = t732;

    // 0x180d392f8: add r8d, edx
    *(bytes<0>*)<sym> = t733;

    // 0x180d392fb: and ebx, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x180d39313: add r8d, edi
    *(bytes<0>*)<sym> = t735;

    // 0x180d39318: cmp esi, ebx
    *(bytes<0>*)<sym> = t736;

    // 0x180d39320: test edx, 0xffffff
    *(bytes<0>*)<sym> = t737;

    // 0x180d3932a: and esi, eax
    *(bytes<0>*)<sym> = t738;

    // 0x180d3932c: or esi, edi
    *(bytes<0>*)<sym> = t739;

    // 0x180d3932e: add esi, r8d
    *(bytes<0>*)<sym> = t740;

    // 0x180d393b0: mov ecx, r11d
    *(bytes<0>*)<sym> = t741;

    // 0x180d393b3: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t742;
    *(uint8_t*)0x7fff001fed3e = t743;
    *(uint8_t*)0x7fff001fed3d = t744;
    *(uint8_t*)0x7fff001fed3c = t745;
    *(uint8_t*)0x7fff001fed3b = t746;
    *(uint8_t*)0x7fff001fed3a = t747;
    *(uint8_t*)0x7fff001fed39 = t748;
    *(uint64_t*)0x7fff001fed38 = v6907;

    // 0x180d393d6: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t749;
    *(uint8_t*)0x7fff001fed56 = t750;
    *(uint8_t*)0x7fff001fed55 = t751;
    *(uint8_t*)0x7fff001fed54 = t752;
    *(uint8_t*)0x7fff001fed53 = t753;
    *(uint8_t*)0x7fff001fed52 = t754;
    *(uint8_t*)0x7fff001fed51 = t755;
    *(uint64_t*)0x7fff001fed50 = v7418;

    // 0x180d393e1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t756;
    *(uint8_t*)0x7fff001fed46 = t757;
    *(uint8_t*)0x7fff001fed45 = t758;
    *(uint8_t*)0x7fff001fed44 = t759;
    *(uint8_t*)0x7fff001fed43 = t760;
    *(uint8_t*)0x7fff001fed42 = t761;
    *(uint8_t*)0x7fff001fed41 = t762;
    *(uint64_t*)0x7fff001fed40 = v7436;

    // 0x180d393f2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t763;
    *(uint8_t*)0x7fff001fed4e = t764;
    *(uint8_t*)0x7fff001fed4d = t765;
    *(uint8_t*)0x7fff001fed4c = t766;
    *(uint8_t*)0x7fff001fed4b = t767;
    *(uint8_t*)0x7fff001fed4a = t768;
    *(uint8_t*)0x7fff001fed49 = t769;
    *(uint64_t*)0x7fff001fed48 = v7458;

    // 0x180d39400: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t770;
    *(uint8_t*)0x7fff001fed5e = t771;
    *(uint8_t*)0x7fff001fed5d = t772;
    *(uint8_t*)0x7fff001fed5c = t773;
    *(uint8_t*)0x7fff001fed5b = t774;
    *(uint8_t*)0x7fff001fed5a = t775;
    *(uint8_t*)0x7fff001fed59 = t776;
    *(uint64_t*)0x7fff001fed58 = v7478;

    // 0x180d39407: cmp rdi, rsi
    *(bytes<0>*)<sym> = t777;

    // 0x180d3940a: adc ebx, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x180d3940d: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t779;
    *(uint8_t*)0x7fff001fedde = t780;
    *(uint8_t*)0x7fff001feddd = t781;
    *(uint8_t*)0x7fff001feddc = t782;
    *(uint8_t*)0x7fff001feddb = t783;
    *(uint8_t*)0x7fff001fedda = t784;
    *(uint8_t*)0x7fff001fedd9 = t785;
    *(uint64_t*)0x7fff001fedd8 = v7505;

    // 0x180d3950a: and edx, esi
    *(bytes<0>*)<sym> = t786;

    // 0x180d39541: cmp r10, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x180d39544: adc r11d, esi
    *(bytes<0>*)<sym> = t788;

    // 0x180d3954a: cmp r10, r14
    *(bytes<0>*)<sym> = t789;

    // 0x180d3954d: sbb r11d, edx
    *(bytes<0>*)<sym> = t790;

    // 0x180d395a6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8055;

    // 0x180d395e1: cmp r15, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t791;

    // 0x180d395ef: adc edi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t792;

    // 0x180d3963c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0xc7;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v8267;

    // 0x180d39643: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t793;
    *(uint8_t*)0x7fff001fee4e = t794;
    *(uint8_t*)0x7fff001fee4d = t795;
    *(uint8_t*)0x7fff001fee4c = t796;
    *(uint8_t*)0x7fff001fee4b = t797;
    *(uint8_t*)0x7fff001fee4a = t798;
    *(uint8_t*)0x7fff001fee49 = t799;
    *(uint64_t*)0x7fff001fee48 = v8280;

    // 0x180d39647: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t800;
    *(uint8_t*)0x7fff001fee7e = t801;
    *(uint8_t*)0x7fff001fee7d = t802;
    *(uint8_t*)0x7fff001fee7c = t803;
    *(uint8_t*)0x7fff001fee7b = t804;
    *(uint8_t*)0x7fff001fee7a = t805;
    *(uint8_t*)0x7fff001fee79 = t806;
    *(uint64_t*)0x7fff001fee78 = v7611;

    // 0x180d3964b: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t807;
    *(uint8_t*)0x7fff001feebe = t808;
    *(uint8_t*)0x7fff001feebd = t809;
    *(uint8_t*)0x7fff001feebc = t810;
    *(uint8_t*)0x7fff001feebb = t811;
    *(uint8_t*)0x7fff001feeba = t812;
    *(uint8_t*)0x7fff001feeb9 = t813;
    *(uint64_t*)0x7fff001feeb8 = v8027;

    // 0x180d3964f: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t814;
    *(uint8_t*)0x7fff001feec6 = t815;
    *(uint8_t*)0x7fff001feec5 = t816;
    *(uint8_t*)0x7fff001feec4 = t817;
    *(uint8_t*)0x7fff001feec3 = t818;
    *(uint8_t*)0x7fff001feec2 = t819;
    *(uint8_t*)0x7fff001feec1 = t820;
    *(uint64_t*)0x7fff001feec0 = v8241;

    // 0x180d39663: movzx ecx, al
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x180d3967d: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t823;
    *(uint8_t*)0x7fff001feee6 = t824;
    *(uint8_t*)0x7fff001feee5 = t825;
    *(uint8_t*)0x7fff001feee4 = t826;
    *(uint8_t*)0x7fff001feee3 = t827;
    *(uint8_t*)0x7fff001feee2 = t828;
    *(uint8_t*)0x7fff001feee1 = t829;
    *(uint64_t*)0x7fff001feee0 = v8366;

    // 0x180d3969a: cmp rax, 0x20
    *(bytes<0>*)<sym> = t830;

    // 0x180d396a5: adc edx, 0
    *(bytes<0>*)<sym> = t831;

    // 0x180d396e2: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t832;
    *(uint8_t*)0x7fff001feefe = t833;
    *(uint8_t*)0x7fff001feefd = t834;
    *(uint8_t*)0x7fff001feefc = t835;
    *(uint8_t*)0x7fff001feefb = t836;
    *(uint8_t*)0x7fff001feefa = t837;
    *(uint8_t*)0x7fff001feef9 = t838;
    *(uint64_t*)0x7fff001feef8 = v8505;

    // 0x180d39745: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8598;

    // 0x180d39786: or ebx, r11d
    *(bytes<0>*)<sym> = t839;

    // 0x180d39789: cmp rsi, rdi
    *(bytes<0>*)<sym> = t840;

    // 0x180d3978c: adc r8d, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x180d39792: cmp rsi, rdx
    *(bytes<0>*)<sym> = t842;

    // 0x180d39795: sbb r8d, ebx
    *(bytes<0>*)<sym> = t843;

    // 0x180d397b0: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t844;
    *(uint8_t*)0x7fff001fef0e = t845;
    *(uint8_t*)0x7fff001fef0d = t846;
    *(uint8_t*)0x7fff001fef0c = t847;
    *(uint8_t*)0x7fff001fef0b = t848;
    *(uint8_t*)0x7fff001fef0a = t849;
    *(uint8_t*)0x7fff001fef09 = t850;
    *(uint64_t*)0x7fff001fef08 = v8748;

    // 0x180d397c8: movzx eax, al
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x180d397d5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t853;
    *(uint8_t*)0x7fff001fef36 = t854;
    *(uint8_t*)0x7fff001fef35 = t855;
    *(uint8_t*)0x7fff001fef34 = t856;
    *(uint8_t*)0x7fff001fef33 = t857;
    *(uint8_t*)0x7fff001fef32 = t858;
    *(uint8_t*)0x7fff001fef31 = t859;
    *(uint64_t*)0x7fff001fef30 = v8801;

    // 0x180d39859: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x7;
    *(uint8_t*)0x7fff001fef3d = 0xff;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0xff;
    *(uint8_t*)0x7fff001fef3a = 0xff;
    *(uint8_t*)0x7fff001fef39 = 0xff;
    *(uint64_t*)0x7fff001fef38 = v8962;

    // 0x180d39876: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t860;
    *(uint8_t*)0x7fff001fef66 = t861;
    *(uint8_t*)0x7fff001fef65 = t862;
    *(uint8_t*)0x7fff001fef64 = t863;
    *(uint8_t*)0x7fff001fef63 = t864;
    *(uint8_t*)0x7fff001fef62 = t865;
    *(uint8_t*)0x7fff001fef61 = t866;
    *(uint64_t*)0x7fff001fef60 = v8997;

    // 0x180d398bb: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t867;
    *(uint8_t*)0x7fff001fef7e = t868;
    *(uint8_t*)0x7fff001fef7d = t869;
    *(uint8_t*)0x7fff001fef7c = t870;
    *(uint8_t*)0x7fff001fef7b = t871;
    *(uint8_t*)0x7fff001fef7a = t872;
    *(uint8_t*)0x7fff001fef79 = t873;
    *(uint64_t*)0x7fff001fef78 = v9086;

    // 0x180d39900: cmp rdi, rdx
    *(bytes<0>*)<sym> = t874;

    // 0x180d39903: adc esi, r9d
    *(bytes<0>*)<sym> = t875;

    // 0x180d3991e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t876;
    *(uint8_t*)0x7fff001fefb6 = t877;
    *(uint8_t*)0x7fff001fefb5 = t878;
    *(uint8_t*)0x7fff001fefb4 = t879;
    *(uint8_t*)0x7fff001fefb3 = t880;
    *(uint8_t*)0x7fff001fefb2 = t881;
    *(uint8_t*)0x7fff001fefb1 = t882;
    *(uint64_t*)0x7fff001fefb0 = v9203;

    // 0x180d3995d: mov qword ptr [r12 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v9290;

    // 0x180d399b2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t883;
    *(uint8_t*)0x7fff001fefde = t884;
    *(uint8_t*)0x7fff001fefdd = t885;
    *(uint8_t*)0x7fff001fefdc = t886;
    *(uint8_t*)0x7fff001fefdb = t887;
    *(uint8_t*)0x7fff001fefda = t888;
    *(uint8_t*)0x7fff001fefd9 = t889;
    *(uint64_t*)0x7fff001fefd8 = v9375;

    // 0x1803c7c71: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7c76;

    // 0x1803c7c7e: call 0x180059ee0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7c83;

    // 0x180059ee0: push r15
    *(uint8_t*)0x7fff001feff7 = t890;
    *(uint8_t*)0x7fff001feff6 = t891;
    *(uint8_t*)0x7fff001feff5 = t892;
    *(uint8_t*)0x7fff001feff4 = t893;
    *(uint8_t*)0x7fff001feff3 = t894;
    *(uint8_t*)0x7fff001feff2 = t895;
    *(uint8_t*)0x7fff001feff1 = t896;
    *(uint64_t*)0x7fff001feff0 = v9631;

    // 0x180059ee2: push r14
    *(uint8_t*)0x7fff001fefef = t897;
    *(uint8_t*)0x7fff001fefee = t898;
    *(uint8_t*)0x7fff001fefed = t899;
    *(uint8_t*)0x7fff001fefec = t900;
    *(uint8_t*)0x7fff001fefeb = t901;
    *(uint8_t*)0x7fff001fefea = t902;
    *(uint8_t*)0x7fff001fefe9 = t903;
    *(uint64_t*)0x7fff001fefe8 = v9635;

    // 0x180059ee4: push r13
    *(uint8_t*)0x7fff001fefe7 = t904;
    *(uint8_t*)0x7fff001fefe6 = t905;
    *(uint8_t*)0x7fff001fefe5 = t906;
    *(uint8_t*)0x7fff001fefe4 = t907;
    *(uint8_t*)0x7fff001fefe3 = t908;
    *(uint8_t*)0x7fff001fefe2 = t909;
    *(uint8_t*)0x7fff001fefe1 = t910;
    *(uint64_t*)0x7fff001fefe0 = v9655;

    // 0x180059ee6: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v9645;

    // 0x180059ee8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t911;
    *(uint8_t*)0x7fff001fefd6 = t912;
    *(uint8_t*)0x7fff001fefd5 = t913;
    *(uint8_t*)0x7fff001fefd4 = t914;
    *(uint8_t*)0x7fff001fefd3 = t915;
    *(uint8_t*)0x7fff001fefd2 = t916;
    *(uint8_t*)0x7fff001fefd1 = t917;
    *(uint64_t*)0x7fff001fefd0 = v9651;

    // 0x180059ee9: push rdi
    *(uint8_t*)0x7fff001fefcf = t918;
    *(uint8_t*)0x7fff001fefce = t919;
    *(uint8_t*)0x7fff001fefcd = t920;
    *(uint8_t*)0x7fff001fefcc = t921;
    *(uint8_t*)0x7fff001fefcb = t922;
    *(uint8_t*)0x7fff001fefca = t923;
    *(uint8_t*)0x7fff001fefc9 = t924;
    *(uint64_t*)0x7fff001fefc8 = v9609;

    // 0x180059eea: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9665;

    // 0x180059eeb: push rbx
    *(uint8_t*)0x7fff001fefbf = t925;
    *(uint8_t*)0x7fff001fefbe = t926;
    *(uint8_t*)0x7fff001fefbd = t927;
    *(uint8_t*)0x7fff001fefbc = t928;
    *(uint8_t*)0x7fff001fefbb = t929;
    *(uint8_t*)0x7fff001fefba = t930;
    *(uint8_t*)0x7fff001fefb9 = t931;
    *(uint64_t*)0x7fff001fefb8 = v9643;

    // 0x180059efd: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = t932;
    *(uint8_t*)0x7fff001fef9e = t933;
    *(uint8_t*)0x7fff001fef9d = t934;
    *(uint8_t*)0x7fff001fef9c = t935;
    *(uint8_t*)0x7fff001fef9b = t936;
    *(uint8_t*)0x7fff001fef9a = t937;
    *(uint8_t*)0x7fff001fef99 = t938;
    *(uint64_t*)0x7fff001fef98 = v9625;

    // 0x180059f1d: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059f61: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t939;
    *(uint8_t*)0x7fff001fefb6 = t940;
    *(uint8_t*)0x7fff001fefb5 = t941;
    *(uint8_t*)0x7fff001fefb4 = t942;
    *(uint8_t*)0x7fff001fefb3 = t943;
    *(uint8_t*)0x7fff001fefb2 = t944;
    *(uint8_t*)0x7fff001fefb1 = t945;
    *(uint64_t*)0x7fff001fefb0 = v9908;

    // 0x180059f84: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fefaf = t946;
    *(uint8_t*)0x7fff001fefae = t947;
    *(uint8_t*)0x7fff001fefad = t948;
    *(uint8_t*)0x7fff001fefac = t949;
    *(uint8_t*)0x7fff001fefab = t950;
    *(uint8_t*)0x7fff001fefaa = t951;
    *(uint8_t*)0x7fff001fefa9 = t952;
    *(uint64_t*)0x7fff001fefa8 = v9941;

    // 0x180059fa7: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t953;
    *(uint8_t*)0x7fff001fefa6 = t954;
    *(uint8_t*)0x7fff001fefa5 = t955;
    *(uint8_t*)0x7fff001fefa4 = t956;
    *(uint8_t*)0x7fff001fefa3 = t957;
    *(uint8_t*)0x7fff001fefa2 = t958;
    *(uint8_t*)0x7fff001fefa1 = t959;
    *(uint64_t*)0x7fff001fefa0 = v9974;

    // 0x18005a030: call rbp
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x5;
    *(uint8_t*)0x7fff001fef69 = 0xa0;
    *(uint64_t*)0x7fff001fef68 = 0x18005a032;
```
