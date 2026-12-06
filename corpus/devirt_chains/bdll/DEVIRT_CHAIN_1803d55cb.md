# Devirtualized pseudocode — chain bdll_1803d55cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d55cb` |
| seed | `0x42c979db95c38fcf` |
| insns_emulated | `3922` |
| expected_insns | `1306` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa88516023427836f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 6530 |
| stmts after lifting | 2838 |
| constant-only writes before fold | 1260 |
| constant-only writes after fold  | 1260 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 811 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234278371
```

## CSE common sub-expressions

```
    t1 = (v2897 ^ v2895)
    t2 = (v2899 * v2895)
    t3 = (v2910 >> 0x3c)
    t4 = (v2919 >> 0x20)
    t5 = (v2921 >> (zext<64>(extract<7:0>(v2912)) & 0x3f))
    t6 = (v2928 ^ v2906)
    t7 = (v2956 * v2895)
    t8 = (v2971 ^ v2969)
    t9 = (v2973 * v2969)
   t10 = (v2984 >> 0x3c)
   t11 = (v2993 >> 0x20)
   t12 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
   t13 = (v3011 ^ v3009)
   t14 = (v3013 * v3009)
   t15 = (v3024 >> 0x3c)
   t16 = (v3033 >> 0x20)
   t17 = (v3035 >> (zext<64>(extract<7:0>(v3026)) & 0x3f))
   t18 = (v3002 ^ v2980)
   t19 = (v3049 * v2969)
   t20 = (v3042 ^ v3020)
   t21 = (v3060 * v3009)
   t22 = (v3067 ^ v3056)
   t23 = (v3078 ^ v3071)
   t24 = (v3102 ^ v3100)
   t25 = (v3104 * v3100)
   t26 = (v3115 >> 0x3c)
   t27 = (v3124 >> 0x20)
   t28 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t29 = (v3133 ^ v3111)
   t30 = (v2967 ^ v3056)
   t31 = (v3140 * v3100)
   t32 = (v3180 ^ v3056)
   t33 = (v3191 ^ v3184)
   t34 = (v3211 + v3162)
   t35 = (v3193 | v3087)
   t36 = concat(0x0, ((v3233 == 1) ? 0x1 : 0x0))
   t37 = (v3239 ^ v3237)
   t38 = (v3241 * v3237)
   t39 = (v3252 >> 0x3c)
   t40 = (v3261 >> 0x20)
   t41 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t42 = (v3270 ^ v3248)
   t43 = (v3277 * v3237)
   t44 = (v3284 ^ v3056)
   t45 = (v3295 ^ v3288)
   t46 = concat(0x0, ((v3309 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3324)
   t48 = (v3325 * v3213)
   t49 = (v3739 - v3332)
   t50 = -(v3774)
   t51 = (v4050 + v4042)
   t52 = (v4225 - v3753)
   t53 = (v4267 + v4259)
   t54 = (v4302 + v4294)
   t55 = (v4316 ^ v4314)
   t56 = (v4318 * v4314)
   t57 = (v4329 >> 0x3c)
   t58 = (v4338 >> 0x20)
   t59 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
   t60 = (v4356 ^ v4354)
   t61 = (v4358 * v4354)
   t62 = (v4369 >> 0x3c)
   t63 = (v4378 >> 0x20)
   t64 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t65 = (v4347 ^ v4325)
   t66 = (v4394 * v4314)
   t67 = (v4387 ^ v4365)
   t68 = (v4405 * v4354)
   t69 = (v4412 ^ v4401)
   t70 = (v4423 ^ v4416)
   t71 = (v4434 ^ v4432)
   t72 = (v4436 * v4432)
   t73 = (v4447 >> 0x3c)
   t74 = (v4456 >> 0x20)
   t75 = (v4458 >> (zext<64>(extract<7:0>(v4449)) & 0x3f))
   t76 = (v4465 ^ v4443)
   t77 = (v4472 * v4432)
   t78 = (v4479 ^ v4401)
   t79 = (v4490 ^ v4483)
   t80 = (v4501 ^ v4499)
   t81 = (v4503 * v4499)
   t82 = (v4514 >> 0x3c)
   t83 = (v4523 >> 0x20)
   t84 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
   t85 = (v4492 | v4425)
   t86 = (v4532 ^ v4510)
   t87 = (v4546 * v4499)
   t88 = (v4553 ^ v4401)
   t89 = (v4564 ^ v4557)
   t90 = (v4566 | v4539)
   t91 = concat(0x0, ((v4624 == 1) ? 0x1 : 0x0))
   t92 = (v4632 ^ v4630)
   t93 = (v4634 * v4630)
   t94 = (v4645 >> 0x3c)
   t95 = (v4654 >> 0x20)
   t96 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t97 = (v4663 ^ v4641)
   t98 = (v4765 * v4630)
   t99 = (v4772 ^ v4401)
  t100 = (v4776 - v3753)
  t101 = (v4827 + v4819)
  t102 = (v3753 + v4672)
  t103 = (v4869 + v4861)
  t104 = (v4685 - v4906)
  t105 = (v4921 + v4913)
  t106 = (v5024 + v5018)
  t107 = (v4700 - v5067)
  t108 = (v5060 - v5067)
  t109 = (v5083 - v5079)
  t110 = (v5099 + v5091)
  t111 = (v5079 + v5067)
  t112 = (v5069 - v5079)
  t113 = (v5298 & v5300)
  t114 = (v5302 + v5302)
  t115 = (v5300 + v5317)
  t116 = (v5319 - v5309)
  t117 = (v5331 - v5291)
  t118 = (v5321 & v5347)
  t119 = (v5356 >> 0x2a)
  t120 = (v5300 >> 0x29)
  t121 = zext<?>(v5372)
  t122 = zext<?>(v5388)
  t123 = (v5323 & v5347)
  t124 = zext<?>(v5412)
  t125 = zext<?>(v5421)
  t126 = (v5422 << 0x2a)
  t127 = (v5397 - v5291)
  t128 = (v5437 + v5430)
  t129 = (v5343 + v5291)
  t130 = (v5445 - v5343)
  t131 = (v5333 - v5343)
  t132 = (v5737 | v3080)
  t133 = (v5746 - v5748)
  t134 = (v5739 | v3193)
  t135 = concat(0xef5719eaddd710, ((v5763 == 0) ? 0x1 : 0x0))
  t136 = concat(0x0, ((v5763 == 0) ? 0x1 : 0x0))
  t137 = zext<?>(v5840)
  t138 = (v5841 * v5750)
  t139 = (v5748 + v4672)
  t140 = (v5855 + v5847)
  t141 = (v5857 + v5843)
  t142 = (v6000 + v5767)
  t143 = (v6079 ^ v6077)
  t144 = (v6081 + v6051)
  t145 = (v6107 + v6088)
  t146 = (v6218 - v6172)
  t147 = concat(0x0, (((~(v6515) & ~(v6519)) == 1) ? 0x1 : 0x0))
  t148 = (v6525 ^ v6077)
  t149 = (v6534 + v6527)
  t150 = (v6556 - v6484)
  t151 = (v6484 + v6172)
  t152 = (v6558 * v6523)
  t153 = zext<?>(v6578)
  t154 = zext<?>(v6581)
  t155 = zext<?>(v6589)
  t156 = (v6544 ^ v2054)
  t157 = zext<?>(v6640)
  t158 = (v6777 ^ v6077)
  t159 = (v6779 + v6769)
  t160 = (v6794 + v6786)
  t161 = (v6808 - v6804)
  t162 = (v6804 + v6172)
  t163 = (v6810 * v6523)
  t164 = concat(v4587, v4588, v4589, v4590, v6761, v6762, v6763, v6764)
  t165 = (v6843 ^ v6077)
  t166 = (v6845 + v6769)
  t167 = (v6871 + v6863)
  t168 = (v6548 - v6881)
  t169 = (v6881 + v6172)
  t170 = (v6896 * v6523)
  t171 = (v6931 ^ v6077)
  t172 = (v6933 + v6769)
  t173 = (v6948 + v6940)
  t174 = (v6958 + v6172)
  t175 = (v7095 - v6958)
  t176 = (v7105 * v6916)
  t177 = (v7270 * v7117)
  t178 = zext<?>(v7286)
  t179 = concat(extract<63:8>(v7287), (extract<7:0>(v7284) ^ 0x6d))
  t180 = concat(extract<63:8>(v7287), ((extract<7:0>(v7284) ^ 0x6d) + 0x12))
  t181 = (v7421 * v7117)
  t182 = zext<?>(v7435)
  t183 = concat(extract<63:8>(v7436), (extract<7:0>(v7284) ^ 0x85))
  t184 = concat(extract<63:8>(v7436), ((extract<7:0>(v7284) ^ 0x85) + 0x41))
  t185 = (v7529 ^ v7525)
  t186 = (v7531 * v7525)
  t187 = (v7542 >> 0x3c)
  t188 = (v7551 >> 0x20)
  t189 = (v7553 >> (zext<64>(extract<7:0>(v7544)) & 0x3f))
  t190 = (v7560 ^ v7538)
  t191 = (v7576 ^ v7574)
  t192 = (v7578 * v7574)
  t193 = (v7589 >> 0x3c)
  t194 = (v7598 >> 0x20)
  t195 = (v7600 >> (zext<64>(extract<7:0>(v7591)) & 0x3f))
  t196 = (v7567 * v7525)
  t197 = (v7607 ^ v7585)
  t198 = (v7618 * v7574)
  t199 = (v7614 ^ v7625)
  t200 = (v7638 ^ v7636)
  t201 = (v7640 * v7636)
  t202 = (v7651 >> 0x3c)
  t203 = (v7660 >> 0x20)
  t204 = (v7662 >> (zext<64>(extract<7:0>(v7653)) & 0x3f))
  t205 = (v7676 ^ v7629)
  t206 = (v7669 ^ v7647)
  t207 = (v7685 * v7636)
  t208 = (v7692 ^ v7625)
  t209 = (v7703 ^ v7696)
  t210 = (v7705 | v7678)
  t211 = (v7734 ^ v7732)
  t212 = (v7736 * v7732)
  t213 = (v7747 >> 0x3c)
  t214 = (v7756 >> 0x20)
  t215 = (v7758 >> (zext<64>(extract<7:0>(v7749)) & 0x3f))
  t216 = (v7765 ^ v7743)
  t217 = (v7772 * v7732)
  t218 = (v7779 ^ v7625)
  t219 = (v7790 ^ v7783)
  t220 = concat(0x0, ((v7804 == 1) ? 0x1 : 0x0))
  t221 = (v7799 | v7719)
  t222 = concat(0x0, ((v7824 == 0) ? 0x1 : 0x0))
  t223 = zext<?>(v7830)
  t224 = (v7844 ^ v7840)
  t225 = (v7846 * v7840)
  t226 = (v7857 >> 0x3c)
  t227 = (v7866 >> 0x20)
  t228 = (v7868 >> (zext<64>(extract<7:0>(v7859)) & 0x3f))
  t229 = (v7875 ^ v7853)
  t230 = (v7891 ^ v7889)
  t231 = (v7893 * v7889)
  t232 = (v7904 >> 0x3c)
  t233 = (v7913 >> 0x20)
  t234 = (v7915 >> (zext<64>(extract<7:0>(v7906)) & 0x3f))
  t235 = (v7882 * v7840)
  t236 = (v7922 ^ v7900)
  t237 = (v7933 * v7889)
  t238 = (v7940 ^ v7929)
  t239 = (v7953 ^ v7951)
  t240 = (v7955 * v7951)
  t241 = (v7966 >> 0x3c)
  t242 = (v7975 >> 0x20)
  t243 = (v7977 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
  t244 = (v7991 ^ v7944)
  t245 = (v7984 ^ v7962)
  t246 = (v8000 * v7951)
  t247 = (v8007 ^ v7929)
  t248 = (v8018 ^ v8011)
  t249 = (v8020 | v7993)
  t250 = (v8036 ^ v8034)
  t251 = (v8038 * v8034)
  t252 = (v8049 >> 0x3c)
  t253 = (v8058 >> 0x20)
  t254 = (v8060 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t255 = (v8067 ^ v8045)
  t256 = (v8074 * v8034)
  t257 = (v8081 ^ v7929)
  t258 = (v8092 ^ v8085)
  t259 = (v7517 * v7838)
  t260 = zext<?>(v8105)
  t261 = zext<?>(v8110)
  t262 = (v8118 - v8101)
  t263 = (v8120 * v8111)
  t264 = (v8094 | v8027)
  t265 = concat(0x0, ((v8148 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8154)
  t267 = (v8166 ^ v8164)
  t268 = (v8168 * v8164)
  t269 = (v8179 >> 0x3c)
  t270 = (v8190 >> 0x20)
  t271 = (v8192 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t272 = (v8199 ^ v8175)
  t273 = (v8206 * v8164)
  t274 = (v8213 ^ v7929)
  t275 = (v8224 - v8101)
  t276 = (v8226 - v8128)
  t277 = (v8242 + v8234)
  t278 = (v8101 + v6627)
  t279 = (v8252 + v8128)
  t280 = (v8268 + v8260)
  t281 = (v8244 * v8162)
  t282 = (v8270 + v8289)
  t283 = (v8312 - v7842)
  t284 = (v8322 - v7842)
  t285 = (v8314 * v7838)
  t286 = (v8324 - v8343)
  t287 = (v8162 | v8111)
  t288 = (v8347 * v8355)
  t289 = (v8373 + v8343)
  t290 = (v8377 + v7842)
  t291 = (v8404 - v8406)
  t292 = (v8408 * v7838)
  t293 = (v8416 + v8406)
  t294 = zext<?>(v8445)
  t295 = zext<?>(v8453)
  t296 = zext<?>(v8466)
  t297 = zext<?>(v8473)
  t298 = zext<?>(v8481)
  t299 = (v8507 >> 0x1e)
  t300 = zext<?>(v8518)
  t301 = zext<?>(v8521)
  t302 = zext<?>(v8529)
  t303 = zext<?>(v8532)
  t304 = concat(0x0, (((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8584)
  t306 = zext<?>(v8600)
  t307 = zext<?>(v8609)
  t308 = (v8601 << 0x1e)
  t309 = (v8631 >> 0x3c)
  t310 = concat(0x0, extract<7:0>(v8633))
  t311 = concat(extract<63:8>(v8522), 0x0)
  t312 = concat(0x0, (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v8735)
  t314 = zext<?>(v8744)
  t315 = concat(extract<63:8>(v8745), ((v8758 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)))
  t317 = concat(0x0, (((((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, ((((((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8633)))
  t319 = concat(0x0, (extract<7:0>(v8633) - ((((((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8633))))
  t320 = (v8624 & v8808)
  t321 = zext<?>(v8818)
  t322 = (v8819 << 0x3c)
  t323 = (v8810 | v8821)
  t324 = (v8835 - v8837)
  t325 = (v8839 * v8847)
  t326 = (v8849 + v8837)
  t327 = -(v8872)
  t328 = (v8874 * v8882)
  t329 = (v8888 ^ v8890)
  t330 = (v8892 - v8872)
  t331 = (v8872 + v8884)
  t332 = (v8899 - v8884)
  t333 = (v8923 + v8915)
  t334 = (v8925 * v8847)
  t335 = (v8933 + v8907)
  t336 = (v8960 * v8847)
  t337 = (v8964 + v8956)
  t338 = (v8987 - v8989)
  t339 = (v8991 * v8847)
  t340 = (v8999 + v8989)
  t341 = (v9022 - v6088)
  t342 = (v9032 + v9024)
  t343 = concat(0x0, ((v9055 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v9061)
  t345 = (v9087 | v9062)
  t346 = (v9034 * v9094)
  t347 = (v9101 + v6109)
  t348 = zext<?>(v9124)
  t349 = concat(extract<63:8>(v9125), ~(extract<7:0>(v8890)))
  t350 = concat(extract<63:8>(v9125), (~(extract<7:0>(v8890)) | ((v6494 == 1) ? 0x1 : 0x0)))
  t351 = zext<?>(v9137)
  t352 = zext<?>(v9140)
  t353 = (v9141 | v9148)
  t354 = (v9157 - v8828)
  t355 = (v9159 * v9150)
  t356 = (v9167 + v8828)
  t357 = (v9190 - v9192)
  t358 = (v9194 * v9094)
  t359 = (v9202 + v9192)
  t360 = (v9260 + v9262)
  t361 = (v9264 + v8217)
  t362 = (v9272 * v9148)
  t363 = (v9284 + v9280)
  t364 = (v9305 + v9262)
  t365 = (v9326 * v8882)
  t366 = (v9332 * v8882)
  t367 = (v9338 + v9334)
  t368 = (v9340 * v8111)
  t369 = (v9334 - v9348)
  t370 = (v9360 + v9352)
  t371 = (v9362 * v9148)
  t372 = (v9328 + v6667)
  t373 = (v9374 + v9348)
  t374 = (v9382 + v9370)
  t375 = (v9390 + v8707)
  t376 = (v9406 + v9398)
  t377 = concat(extract<63:8>(v9478), ((extract<7:0>(v7284) ^ 0x85) + 0x41))
  t378 = (v9450 * v9636)
  t379 = (v9642 >> 0x20)
  t380 = (v9651 >> 0x3c)
  t381 = (v9644 >> (zext<64>(extract<7:0>(v9653)) & 0x3f))
  t382 = (v9660 ^ v9638)
  t383 = (v9667 * v9636)
  t384 = (v9674 ^ v9626)
  t385 = (0x23e0 + v9692)
  t386 = (v9715 * v9678)
  t387 = (v9721 ^ v9626)
  t388 = (v9723 ^ v9717)
  t389 = (v9737 * v9678)
  t390 = (v9743 - v9739)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2048)
  t413 = extract<55:48>(v2048)
  t414 = extract<47:40>(v2048)
  t415 = extract<39:32>(v2048)
  t416 = extract<31:24>(v2048)
  t417 = extract<23:16>(v2048)
  t418 = extract<15:8>(v2048)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2054)
  t434 = extract<55:48>(v2054)
  t435 = extract<47:40>(v2054)
  t436 = extract<39:32>(v2054)
  t437 = extract<31:24>(v2054)
  t438 = extract<23:16>(v2054)
  t439 = extract<15:8>(v2054)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2247)
  t448 = extract<55:48>(v2247)
  t449 = extract<47:40>(v2247)
  t450 = extract<39:32>(v2247)
  t451 = extract<31:24>(v2247)
  t452 = extract<23:16>(v2247)
  t453 = extract<15:8>(v2247)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2053)
  t462 = extract<55:48>(v2053)
  t463 = extract<47:40>(v2053)
  t464 = extract<39:32>(v2053)
  t465 = extract<31:24>(v2053)
  t466 = extract<23:16>(v2053)
  t467 = extract<15:8>(v2053)
  t468 = extract<63:56>(v2057)
  t469 = extract<55:48>(v2057)
  t470 = extract<47:40>(v2057)
  t471 = extract<39:32>(v2057)
  t472 = extract<31:24>(v2057)
  t473 = extract<23:16>(v2057)
  t474 = extract<15:8>(v2057)
  t475 = extract<63:56>(v3080)
  t476 = extract<55:48>(v3080)
  t477 = extract<47:40>(v3080)
  t478 = extract<39:32>(v3080)
  t479 = extract<31:24>(v3080)
  t480 = extract<23:16>(v3080)
  t481 = extract<15:8>(v3080)
  t482 = extract<63:56>(v3162)
  t483 = extract<55:48>(v3162)
  t484 = extract<47:40>(v3162)
  t485 = extract<39:32>(v3162)
  t486 = extract<31:24>(v3162)
  t487 = extract<23:16>(v3162)
  t488 = extract<15:8>(v3162)
  t489 = extract<63:56>(v3193)
  t490 = extract<55:48>(v3193)
  t491 = extract<47:40>(v3193)
  t492 = extract<39:32>(v3193)
  t493 = extract<31:24>(v3193)
  t494 = extract<23:16>(v3193)
  t495 = extract<15:8>(v3193)
  t496 = extract<63:56>(v3304)
  t497 = extract<55:48>(v3304)
  t498 = extract<47:40>(v3304)
  t499 = extract<39:32>(v3304)
  t500 = extract<31:24>(v3304)
  t501 = extract<23:16>(v3304)
  t502 = extract<15:8>(v3304)
  t503 = (extract<31:0>(v3322) & extract<31:0>(v3235))
  t504 = extract<63:56>(v4702)
  t505 = extract<55:48>(v4702)
  t506 = extract<47:40>(v4702)
  t507 = extract<39:32>(v4702)
  t508 = extract<31:24>(v4702)
  t509 = extract<23:16>(v4702)
  t510 = extract<15:8>(v4702)
  t511 = extract<63:56>(v4715)
  t512 = extract<55:48>(v4715)
  t513 = extract<47:40>(v4715)
  t514 = extract<39:32>(v4715)
  t515 = extract<31:24>(v4715)
  t516 = extract<23:16>(v4715)
  t517 = extract<15:8>(v4715)
  t518 = extract<63:56>(v4728)
  t519 = extract<55:48>(v4728)
  t520 = extract<47:40>(v4728)
  t521 = extract<39:32>(v4728)
  t522 = extract<31:24>(v4728)
  t523 = extract<23:16>(v4728)
  t524 = extract<15:8>(v4728)
  t525 = extract<63:56>(v4883)
  t526 = extract<55:48>(v4883)
  t527 = extract<47:40>(v4883)
  t528 = extract<39:32>(v4883)
  t529 = extract<31:24>(v4883)
  t530 = extract<23:16>(v4883)
  t531 = extract<15:8>(v4883)
  t532 = extract<63:56>(v5032)
  t533 = extract<55:48>(v5032)
  t534 = extract<47:40>(v5032)
  t535 = extract<39:32>(v5032)
  t536 = extract<31:24>(v5032)
  t537 = extract<23:16>(v5032)
  t538 = extract<15:8>(v5032)
  t539 = extract<63:56>(v5150)
  t540 = extract<55:48>(v5150)
  t541 = extract<47:40>(v5150)
  t542 = extract<39:32>(v5150)
  t543 = extract<31:24>(v5150)
  t544 = extract<23:16>(v5150)
  t545 = extract<15:8>(v5150)
  t546 = (extract<31:0>(v5365) & 0xf902b)
  t547 = (v5349 - v5317)
  t548 = (extract<31:0>(v5358) + zext<?>(v5382))
  t549 = (v5349 - v5397)
  t550 = (v5388 - (v5372 + zext<?>(v5406)))
  t551 = (v5412 + 0x27c815)
  t552 = extract<63:56>(v5767)
  t553 = extract<55:48>(v5767)
  t554 = extract<47:40>(v5767)
  t555 = extract<39:32>(v5767)
  t556 = extract<31:24>(v5767)
  t557 = extract<23:16>(v5767)
  t558 = extract<15:8>(v5767)
  t559 = extract<63:56>(v5780)
  t560 = extract<55:48>(v5780)
  t561 = extract<47:40>(v5780)
  t562 = extract<39:32>(v5780)
  t563 = extract<31:24>(v5780)
  t564 = extract<23:16>(v5780)
  t565 = extract<15:8>(v5780)
  t566 = extract<63:56>(v5793)
  t567 = extract<55:48>(v5793)
  t568 = extract<47:40>(v5793)
  t569 = extract<39:32>(v5793)
  t570 = extract<31:24>(v5793)
  t571 = extract<23:16>(v5793)
  t572 = extract<15:8>(v5793)
  t573 = extract<63:56>(v5497)
  t574 = extract<55:48>(v5497)
  t575 = extract<47:40>(v5497)
  t576 = extract<39:32>(v5497)
  t577 = extract<31:24>(v5497)
  t578 = extract<23:16>(v5497)
  t579 = extract<15:8>(v5497)
  t580 = ((v5763 == 0) ? 0x1 : 0x0)
  t581 = zext<?>(v5839)
  t582 = extract<63:56>(v5865)
  t583 = extract<55:48>(v5865)
  t584 = extract<47:40>(v5865)
  t585 = extract<39:32>(v5865)
  t586 = extract<31:24>(v5865)
  t587 = extract<23:16>(v5865)
  t588 = extract<15:8>(v5865)
  t589 = extract<63:56>(v6024)
  t590 = extract<55:48>(v6024)
  t591 = extract<47:40>(v6024)
  t592 = extract<39:32>(v6024)
  t593 = extract<31:24>(v6024)
  t594 = extract<23:16>(v6024)
  t595 = extract<15:8>(v6024)
  t596 = extract<63:56>(v6088)
  t597 = extract<55:48>(v6088)
  t598 = extract<47:40>(v6088)
  t599 = extract<39:32>(v6088)
  t600 = extract<31:24>(v6088)
  t601 = extract<23:16>(v6088)
  t602 = extract<15:8>(v6088)
  t603 = extract<63:56>(v6109)
  t604 = extract<55:48>(v6109)
  t605 = extract<47:40>(v6109)
  t606 = extract<39:32>(v6109)
  t607 = extract<31:24>(v6109)
  t608 = extract<23:16>(v6109)
  t609 = extract<15:8>(v6109)
  t610 = (v6077 - v6490)
  t611 = ((v6494 == 1) ? 0x1 : 0x0)
  t612 = (v6077 - v6504)
  t613 = extract<31:0>(v6077)
  t614 = (v6578 ^ 0x4d879dd0)
  t615 = (v6581 + 0x91d0b5f9)
  t616 = extract<63:56>(v6609)
  t617 = extract<55:48>(v6609)
  t618 = extract<47:40>(v6609)
  t619 = extract<39:32>(v6609)
  t620 = extract<31:24>(v6609)
  t621 = extract<23:16>(v6609)
  t622 = extract<15:8>(v6609)
  t623 = extract<63:56>(v6627)
  t624 = extract<55:48>(v6627)
  t625 = extract<47:40>(v6627)
  t626 = extract<39:32>(v6627)
  t627 = extract<31:24>(v6627)
  t628 = extract<23:16>(v6627)
  t629 = extract<15:8>(v6627)
  t630 = extract<31:0>(v2059)
  t631 = extract<63:56>(v6641)
  t632 = extract<55:48>(v6641)
  t633 = extract<47:40>(v6641)
  t634 = extract<39:32>(v6641)
  t635 = extract<63:56>(v6654)
  t636 = extract<55:48>(v6654)
  t637 = extract<47:40>(v6654)
  t638 = extract<39:32>(v6654)
  t639 = extract<31:24>(v6654)
  t640 = extract<23:16>(v6654)
  t641 = extract<15:8>(v6654)
  t642 = extract<63:56>(v6669)
  t643 = extract<55:48>(v6669)
  t644 = extract<47:40>(v6669)
  t645 = extract<39:32>(v6669)
  t646 = extract<31:24>(v6669)
  t647 = extract<23:16>(v6669)
  t648 = extract<15:8>(v6669)
  t649 = extract<63:56>(v6682)
  t650 = extract<55:48>(v6682)
  t651 = extract<47:40>(v6682)
  t652 = extract<39:32>(v6682)
  t653 = extract<31:24>(v6682)
  t654 = extract<23:16>(v6682)
  t655 = extract<15:8>(v6682)
  t656 = extract<63:56>(v6695)
  t657 = extract<55:48>(v6695)
  t658 = extract<47:40>(v6695)
  t659 = extract<39:32>(v6695)
  t660 = extract<31:24>(v6695)
  t661 = extract<23:16>(v6695)
  t662 = extract<15:8>(v6695)
  t663 = extract<63:56>(v6708)
  t664 = extract<55:48>(v6708)
  t665 = extract<47:40>(v6708)
  t666 = extract<39:32>(v6708)
  t667 = extract<31:24>(v6708)
  t668 = extract<23:16>(v6708)
  t669 = extract<15:8>(v6708)
  t670 = extract<63:56>(v6734)
  t671 = extract<55:48>(v6734)
  t672 = extract<47:40>(v6734)
  t673 = extract<39:32>(v6734)
  t674 = extract<31:24>(v6734)
  t675 = extract<23:16>(v6734)
  t676 = extract<15:8>(v6734)
  t677 = extract<63:56>(v6747)
  t678 = extract<55:48>(v6747)
  t679 = extract<47:40>(v6747)
  t680 = extract<39:32>(v6747)
  t681 = extract<31:24>(v6747)
  t682 = extract<23:16>(v6747)
  t683 = extract<15:8>(v6747)
  t684 = extract<31:24>(v6589)
  t685 = extract<23:16>(v6589)
  t686 = extract<15:8>(v6589)
  t687 = extract<63:56>(v6077)
  t688 = extract<55:48>(v6077)
  t689 = extract<47:40>(v6077)
  t690 = extract<39:32>(v6077)
  t691 = extract<31:24>(v6077)
  t692 = extract<23:16>(v6077)
  t693 = extract<15:8>(v6077)
  t694 = extract<31:0>(v7284)
  t695 = ((extract<7:0>(v7284) ^ 0x85) + 0x41)
  t696 = extract<63:56>(v7712)
  t697 = extract<55:48>(v7712)
  t698 = extract<47:40>(v7712)
  t699 = extract<39:32>(v7712)
  t700 = extract<31:24>(v7712)
  t701 = extract<23:16>(v7712)
  t702 = extract<15:8>(v7712)
  t703 = (extract<31:0>(v7828) & 0x1)
  t704 = extract<31:0>(v7438)
  t705 = (v8105 & extract<31:0>(v8108))
  t706 = extract<63:56>(v8111)
  t707 = extract<55:48>(v8111)
  t708 = extract<47:40>(v8111)
  t709 = extract<39:32>(v8111)
  t710 = extract<31:24>(v8110)
  t711 = extract<23:16>(v8110)
  t712 = extract<15:8>(v8110)
  t713 = (extract<31:0>(v8152) & extract<31:0>(v8108))
  t714 = extract<63:56>(v8162)
  t715 = extract<55:48>(v8162)
  t716 = extract<47:40>(v8162)
  t717 = extract<39:32>(v8162)
  t718 = extract<31:24>(v8154)
  t719 = extract<23:16>(v8154)
  t720 = extract<15:8>(v8154)
  t721 = extract<63:56>(v8293)
  t722 = extract<55:48>(v8293)
  t723 = extract<47:40>(v8293)
  t724 = extract<39:32>(v8293)
  t725 = extract<31:24>(v8293)
  t726 = extract<23:16>(v8293)
  t727 = extract<15:8>(v8293)
  t728 = extract<63:56>(v7838)
  t729 = extract<55:48>(v7838)
  t730 = extract<47:40>(v7838)
  t731 = extract<39:32>(v7838)
  t732 = extract<31:24>(v7830)
  t733 = extract<23:16>(v7830)
  t734 = extract<15:8>(v7830)
  t735 = extract<63:56>(v8355)
  t736 = extract<55:48>(v8355)
  t737 = extract<47:40>(v8355)
  t738 = extract<39:32>(v8355)
  t739 = extract<31:24>(v8355)
  t740 = extract<23:16>(v8355)
  t741 = extract<15:8>(v8355)
  t742 = extract<63:56>(v8385)
  t743 = extract<55:48>(v8385)
  t744 = extract<47:40>(v8385)
  t745 = extract<39:32>(v8385)
  t746 = extract<31:24>(v8385)
  t747 = extract<23:16>(v8385)
  t748 = extract<15:8>(v8385)
  t749 = extract<63:56>(v8420)
  t750 = extract<55:48>(v8420)
  t751 = extract<47:40>(v8420)
  t752 = extract<39:32>(v8420)
  t753 = extract<31:24>(v8420)
  t754 = extract<23:16>(v8420)
  t755 = extract<15:8>(v8420)
  t756 = extract<31:0>(v8443)
  t757 = (v8466 & 0x3fffffff)
  t758 = (v8453 & 0x3fffffff)
  t759 = extract<31:0>(v8511)
  t760 = (v8518 & 0x3fffffff)
  t761 = -(v8481)
  t762 = (v8529 & 0x3fffffff)
  t763 = -(extract<31:0>(v8572))
  t764 = (0x3fffffff & v8600)
  t765 = (v8609 - v8584)
  t766 = extract<63:56>(v8707)
  t767 = extract<55:48>(v8707)
  t768 = extract<47:40>(v8707)
  t769 = extract<39:32>(v8707)
  t770 = extract<31:24>(v8707)
  t771 = extract<23:16>(v8707)
  t772 = extract<15:8>(v8707)
  t773 = extract<63:56>(v8722)
  t774 = extract<55:48>(v8722)
  t775 = extract<47:40>(v8722)
  t776 = extract<39:32>(v8722)
  t777 = extract<31:24>(v8722)
  t778 = extract<23:16>(v8722)
  t779 = extract<15:8>(v8722)
  t780 = (v8532 + extract<31:0>(v8572))
  t781 = -(v8735)
  t782 = (v8744 & 0x3fffffff)
  t783 = (extract<7:0>(v8633) - ((((((~(v8566) & ~(v8570)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8633)))
  t784 = zext<?>(v8817)
  t785 = extract<63:56>(v8853)
  t786 = extract<55:48>(v8853)
  t787 = extract<47:40>(v8853)
  t788 = extract<39:32>(v8853)
  t789 = extract<31:24>(v8853)
  t790 = extract<23:16>(v8853)
  t791 = extract<15:8>(v8853)
  t792 = extract<63:56>(v8937)
  t793 = extract<55:48>(v8937)
  t794 = extract<47:40>(v8937)
  t795 = extract<39:32>(v8937)
  t796 = extract<31:24>(v8937)
  t797 = extract<23:16>(v8937)
  t798 = extract<15:8>(v8937)
  t799 = extract<63:56>(v8968)
  t800 = extract<55:48>(v8968)
  t801 = extract<47:40>(v8968)
  t802 = extract<39:32>(v8968)
  t803 = extract<31:24>(v8968)
  t804 = extract<23:16>(v8968)
  t805 = extract<15:8>(v8968)
  t806 = extract<63:56>(v9003)
  t807 = extract<55:48>(v9003)
  t808 = extract<47:40>(v9003)
  t809 = extract<39:32>(v9003)
  t810 = extract<31:24>(v9003)
  t811 = extract<23:16>(v9003)
  t812 = extract<15:8>(v9003)
  t813 = (extract<31:0>(v9059) & extract<31:0>(v9057))
  t814 = extract<63:56>(v9105)
  t815 = extract<55:48>(v9105)
  t816 = extract<47:40>(v9105)
  t817 = extract<39:32>(v9105)
  t818 = extract<31:24>(v9105)
  t819 = extract<23:16>(v9105)
  t820 = extract<15:8>(v9105)
  t821 = extract<31:0>(v8890)
  t822 = (~(extract<7:0>(v8890)) | ((v6494 == 1) ? 0x1 : 0x0))
  t823 = zext<?>(v9136)
  t824 = (v9137 & 0x1)
  t825 = extract<63:56>(v9171)
  t826 = extract<55:48>(v9171)
  t827 = extract<47:40>(v9171)
  t828 = extract<39:32>(v9171)
  t829 = extract<31:24>(v9171)
  t830 = extract<23:16>(v9171)
  t831 = extract<15:8>(v9171)
  t832 = extract<63:56>(v9206)
  t833 = extract<55:48>(v9206)
  t834 = extract<47:40>(v9206)
  t835 = extract<39:32>(v9206)
  t836 = extract<31:24>(v9206)
  t837 = extract<23:16>(v9206)
  t838 = extract<15:8>(v9206)
  t839 = extract<63:56>(v9286)
  t840 = extract<55:48>(v9286)
  t841 = extract<47:40>(v9286)
  t842 = extract<39:32>(v9286)
  t843 = extract<31:24>(v9286)
  t844 = extract<23:16>(v9286)
  t845 = extract<15:8>(v9286)
  t846 = extract<63:56>(v9307)
  t847 = extract<55:48>(v9307)
  t848 = extract<47:40>(v9307)
  t849 = extract<39:32>(v9307)
  t850 = extract<31:24>(v9307)
  t851 = extract<23:16>(v9307)
  t852 = extract<15:8>(v9307)
  t853 = extract<63:56>(v9466)
  t854 = extract<55:48>(v9466)
  t855 = extract<47:40>(v9466)
  t856 = extract<39:32>(v9466)
  t857 = extract<31:24>(v9466)
  t858 = extract<23:16>(v9466)
  t859 = extract<15:8>(v9466)
  t860 = extract<63:56>(v9470)
  t861 = extract<55:48>(v9470)
  t862 = extract<47:40>(v9470)
  t863 = extract<39:32>(v9470)
  t864 = extract<31:24>(v9470)
  t865 = extract<23:16>(v9470)
  t866 = extract<15:8>(v9470)
  t867 = extract<63:56>(v9490)
  t868 = extract<55:48>(v9490)
  t869 = extract<47:40>(v9490)
  t870 = extract<39:32>(v9490)
  t871 = extract<31:24>(v9490)
  t872 = extract<23:16>(v9490)
  t873 = extract<15:8>(v9490)
  t874 = extract<63:56>(v9480)
  t875 = extract<55:48>(v9480)
  t876 = extract<47:40>(v9480)
  t877 = extract<39:32>(v9480)
  t878 = extract<31:24>(v9480)
  t879 = extract<23:16>(v9480)
  t880 = extract<15:8>(v9480)
  t881 = extract<63:56>(v9486)
  t882 = extract<55:48>(v9486)
  t883 = extract<47:40>(v9486)
  t884 = extract<39:32>(v9486)
  t885 = extract<31:24>(v9486)
  t886 = extract<23:16>(v9486)
  t887 = extract<15:8>(v9486)
  t888 = extract<63:56>(v9444)
  t889 = extract<55:48>(v9444)
  t890 = extract<47:40>(v9444)
  t891 = extract<39:32>(v9444)
  t892 = extract<31:24>(v9444)
  t893 = extract<23:16>(v9444)
  t894 = extract<15:8>(v9444)
  t895 = extract<63:56>(v9500)
  t896 = extract<55:48>(v9500)
  t897 = extract<47:40>(v9500)
  t898 = extract<39:32>(v9500)
  t899 = extract<31:24>(v9500)
  t900 = extract<23:16>(v9500)
  t901 = extract<15:8>(v9500)
  t902 = extract<63:56>(v9478)
  t903 = extract<55:48>(v9478)
  t904 = extract<47:40>(v9478)
  t905 = extract<39:32>(v9478)
  t906 = extract<31:24>(v9478)
  t907 = extract<23:16>(v9478)
  t908 = extract<15:8>(v9478)
  t909 = extract<31:24>(v9472)
  t910 = extract<23:16>(v9472)
  t911 = extract<15:8>(v9472)
  t912 = extract<31:0>(v9472)
  t913 = extract<7:0>(v9472)
  t914 = extract<7:0>(v9739)
  t915 = (0x2 * extract<7:0>(v9739))
  t916 = (0x3 * extract<7:0>(v9739))
  t917 = (0x4 * extract<7:0>(v9739))
  t918 = (0x5 * extract<7:0>(v9739))
  t919 = (0x6 * extract<7:0>(v9739))
  t920 = (0x7 * extract<7:0>(v9739))
  t921 = (0x8 * extract<7:0>(v9739))
  t922 = (0x9 * extract<7:0>(v9739))
  t923 = (0xa * extract<7:0>(v9739))
  t924 = (0xb * extract<7:0>(v9739))
  t925 = (0xc * extract<7:0>(v9739))
  t926 = (0xd * extract<7:0>(v9739))
  t927 = (0xe * extract<7:0>(v9739))
  t928 = (0xf * extract<7:0>(v9739))
  t929 = (0x10 * extract<7:0>(v9739))
  t930 = (0x11 * extract<7:0>(v9739))
  t931 = (0x12 * extract<7:0>(v9739))
  t932 = (0x13 * extract<7:0>(v9739))
  t933 = (0x14 * extract<7:0>(v9739))
  t934 = (0x15 * extract<7:0>(v9739))
  t935 = (0x16 * extract<7:0>(v9739))
  t936 = (0x17 * extract<7:0>(v9739))
  t937 = (0x18 * extract<7:0>(v9739))
  t938 = (0x19 * extract<7:0>(v9739))
  t939 = (0x1a * extract<7:0>(v9739))
  t940 = (0x1b * extract<7:0>(v9739))
  t941 = (0x1c * extract<7:0>(v9739))
  t942 = (0x1d * extract<7:0>(v9739))
  t943 = (0x1e * extract<7:0>(v9739))
  t944 = (0x1f * extract<7:0>(v9739))
  t945 = (0x20 * extract<7:0>(v9739))
  t946 = (0x21 * extract<7:0>(v9739))
  t947 = (0x22 * extract<7:0>(v9739))
  t948 = (0x23 * extract<7:0>(v9739))
  t949 = (0x24 * extract<7:0>(v9739))
  t950 = (0x25 * extract<7:0>(v9739))
  t951 = (0x26 * extract<7:0>(v9739))
  t952 = (0x27 * extract<7:0>(v9739))
  t953 = (0x28 * extract<7:0>(v9739))
  t954 = (0x29 * extract<7:0>(v9739))
  t955 = (0x2a * extract<7:0>(v9739))
  t956 = (0x2b * extract<7:0>(v9739))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18113bfa8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f63816: mov rbp, rsp
    rbp = v2770;

    // 0x180f63820: mov rax, r12
    rax = v2673;

    // 0x180f63823: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x180f63828: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2398;

    // 0x180f6382f: mov r11, qword ptr [rax + 0x198]
    r11 = v2731;

    // 0x180f63836: mov r15, rax
    r15 = v2792;

    // 0x180f6384f: mov r14, rcx
    r14 = v2830;

    // 0x180f6386d: mov rcx, rbx
    rcx = v2796;

    // 0x180f63883: mov r13, rax
    r13 = v2876;

    // 0x180f6389d: mov rsi, r12
    rsi = v2794;

    // 0x180f638a0: xor rsi, rdx
    rsi = t1;

    // 0x180f638a3: imul rsi, rdx
    rsi = t2;

    // 0x180f638a7: mov rcx, rsi
    rcx = v2906;

    // 0x180f638aa: shr rcx, 0x3c
    rcx = t3;

    // 0x180f638ae: mov rdi, rsi
    rdi = v2906;

    // 0x180f638b1: shr rdi, 0x20
    rdi = t4;

    // 0x180f638b5: shr rdi, cl
    rdi = t5;

    // 0x180f638c9: xor rdi, rsi
    rdi = t6;

    // 0x180f638cc: imul rdi, rdx
    rdi = t7;

    // 0x180f638d0: mov r10, rdi
    r10 = v2963;

    // 0x180f638dd: mov rsi, r12
    rsi = v2794;

    // 0x180f638e0: xor rsi, rdx
    rsi = t8;

    // 0x180f638e3: imul rsi, rdx
    rsi = t9;

    // 0x180f638e7: mov rcx, rsi
    rcx = v2980;

    // 0x180f638ea: shr rcx, 0x3c
    rcx = t10;

    // 0x180f638ee: mov rax, rsi
    rax = v2980;

    // 0x180f638f1: shr rax, 0x20
    rax = t11;

    // 0x180f638f5: shr rax, cl
    rax = t12;

    // 0x180f63902: mov r8, r12
    r8 = v2794;

    // 0x180f63905: xor r8, rdi
    r8 = t13;

    // 0x180f63908: imul r8, rdi
    r8 = t14;

    // 0x180f6390c: mov rcx, r8
    rcx = v3020;

    // 0x180f6390f: shr rcx, 0x3c
    rcx = t15;

    // 0x180f63913: mov r9, r8
    r9 = v3020;

    // 0x180f63916: shr r9, 0x20
    r9 = t16;

    // 0x180f6391a: shr r9, cl
    r9 = t17;

    // 0x180f6391d: xor rax, rsi
    rax = t18;

    // 0x180f63920: imul rax, rdx
    rax = t19;

    // 0x180f63924: xor r9, r8
    r9 = t20;

    // 0x180f63927: imul r9, rdi
    r9 = t21;

    // 0x180f6392b: xor r9, rax
    r9 = t22;

    // 0x180f63938: xor rcx, r9
    rcx = t23;

    // 0x180f6393b: mov r8, rcx
    r8 = v3080;

    // 0x180f6394f: mov rsi, r12
    rsi = v2794;

    // 0x180f63952: xor rsi, rdx
    rsi = t24;

    // 0x180f63955: imul rsi, rdx
    rsi = t25;

    // 0x180f63959: mov rcx, rsi
    rcx = v3111;

    // 0x180f6395c: shr rcx, 0x3c
    rcx = t26;

    // 0x180f63960: mov rdi, rsi
    rdi = v3111;

    // 0x180f63963: shr rdi, 0x20
    rdi = t27;

    // 0x180f63967: shr rdi, cl
    rdi = t28;

    // 0x180f6396a: xor rdi, rsi
    rdi = t29;

    // 0x180f63975: xor r10, rax
    r10 = t30;

    // 0x180f6397f: imul rdi, rdx
    rdi = t31;

    // 0x180f63983: xor rdi, rax
    rdi = t32;

    // 0x180f63990: xor rcx, rdi
    rcx = t33;

    // 0x180f639a4: add rdx, r10
    rdx = t34;

    // 0x180f639a9: or rcx, r8
    rcx = t35;

    // 0x180f639ac: sete sil
    rsi = t36;

    // 0x180f639ba: mov r8, r12
    r8 = v2794;

    // 0x180f639bd: xor r8, rdi
    r8 = t37;

    // 0x180f639c0: imul r8, rdi
    r8 = t38;

    // 0x180f639c4: mov rcx, r8
    rcx = v3248;

    // 0x180f639c7: shr rcx, 0x3c
    rcx = t39;

    // 0x180f639cb: mov r9, r8
    r9 = v3248;

    // 0x180f639ce: shr r9, 0x20
    r9 = t40;

    // 0x180f639d2: shr r9, cl
    r9 = t41;

    // 0x180f639d5: xor r9, r8
    r9 = t42;

    // 0x180f639d8: imul r9, rdi
    r9 = t43;

    // 0x180f639dc: xor r9, rax
    r9 = t44;

    // 0x180f639eb: xor rcx, r9
    rcx = t45;

    // 0x180f639f5: sete al
    rax = t46;

    // 0x180f639f8: and eax, esi
    rax = t47;

    // 0x180f639fa: imul rax, rdx
    rax = t48;

    // 0x180f63a23: mov r14, r11
    r14 = v2798;

    // 0x180f63a34: mov r8, rbx
    r8 = v2796;

    // 0x180f63a3e: mov rcx, r8
    rcx = v3398;

    // 0x180f63a45: mov rdx, r8
    rdx = v3398;

    // 0x180f63a59: mov r10, rbx
    r10 = v2796;

    // 0x180f63a63: mov rcx, r10
    rcx = v3438;

    // 0x180f63a6a: mov r11, r10
    r11 = v3438;

    // 0x180f63aa3: mov r9, rbx
    r9 = v2796;

    // 0x180f63aad: mov rcx, r9
    rcx = v3527;

    // 0x180f63ab4: mov r10, r9
    r10 = v3527;

    // 0x180f63ad5: mov r11, rcx
    r11 = v3576;

    // 0x180f63ae2: mov r9, rbx
    r9 = v2796;

    // 0x180f63aec: mov rcx, r9
    rcx = v3596;

    // 0x180f63af3: mov r10, r9
    r10 = v3596;

    // 0x180f63b37: mov rdi, rcx
    rdi = v3701;

    // 0x180f63b41: mov rdx, qword ptr [r15 + 0x170]
    rdx = v2411;

    // 0x180f63b5a: sub r10, rax
    r10 = t49;

    // 0x180f63b61: add r10, rax
    r10 = v3332;

    // 0x180f63b6c: mov rax, r10
    rax = v3753;

    // 0x180f63b6f: neg rax
    rax = t50;

    // 0x180f63b72: mov rsi, rax
    rsi = v3776;

    // 0x180f63b79: mov r15, rsi
    r15 = v3786;

    // 0x180f63b9d: mov r9, rdx
    r9 = v3721;

    // 0x180f63ba0: xor r9, r8
    r9 = v3822;

    // 0x180f63ba7: mov rcx, r9
    rcx = v3833;

    // 0x180f63bae: mov rdi, r9
    rdi = v3833;

    // 0x180f63bc5: mov rbx, rdx
    rbx = v3721;

    // 0x180f63bc8: xor rbx, r11
    rbx = v3869;

    // 0x180f63bcf: mov rcx, rbx
    rcx = v3880;

    // 0x180f63bd6: mov r9, rbx
    r9 = v3880;

    // 0x180f63bf8: mov r11, rdx
    r11 = v3721;

    // 0x180f63bfb: xor r11, r8
    r11 = v3931;

    // 0x180f63c02: mov rcx, r11
    rcx = v3942;

    // 0x180f63c09: mov rbx, r11
    rbx = v3942;

    // 0x180f63c44: mov r14, r15
    r14 = v3790;

    // 0x180f63c4b: sub rax, r15
    rax = v3776;

    // 0x180f63c58: add r11, rax
    r11 = t51;

    // 0x180f63c5f: mov r13, r11
    r13 = v4060;

    // 0x180f63c72: mov r11, rdx
    r11 = v3721;

    // 0x180f63c75: xor r11, r8
    r11 = v4075;

    // 0x180f63c7c: mov rcx, r11
    rcx = v4086;

    // 0x180f63c83: mov r15, r11
    r15 = v4086;

    // 0x180f63c8a: shr r15, cl
    r15 = v4101;

    // 0x180f63cb8: mov r9, r8
    r9 = v4156;

    // 0x180f63cc9: xor rdx, rsi
    rdx = v4176;

    // 0x180f63cd0: mov rcx, rdx
    rcx = v4185;

    // 0x180f63cd7: mov r8, rdx
    r8 = v4185;

    // 0x180f63ceb: sub r8, r10
    r8 = t52;

    // 0x180f63cee: sub r8, r14
    r8 = v4232;

    // 0x180f63cf5: sub r8, r13
    r8 = v4240;

    // 0x180f63d02: add r14, r8
    r14 = t53;

    // 0x180f63d11: sub rax, rcx
    rax = v4042;

    // 0x180f63d1e: add rcx, rax
    rcx = t54;

    // 0x180f63d21: mov rsi, rcx
    rsi = v4304;

    // 0x180f63d2e: mov rdi, r12
    rdi = v2794;

    // 0x180f63d31: xor rdi, rax
    rdi = t55;

    // 0x180f63d34: imul rdi, rax
    rdi = t56;

    // 0x180f63d38: mov rcx, rdi
    rcx = v4325;

    // 0x180f63d3b: shr rcx, 0x3c
    rcx = t57;

    // 0x180f63d3f: mov r13, rdi
    r13 = v4325;

    // 0x180f63d42: shr r13, 0x20
    r13 = t58;

    // 0x180f63d46: shr r13, cl
    r13 = t59;

    // 0x180f63d53: mov r11, r12
    r11 = v2794;

    // 0x180f63d56: xor r11, r8
    r11 = t60;

    // 0x180f63d59: imul r11, r8
    r11 = t61;

    // 0x180f63d5d: mov rcx, r11
    rcx = v4365;

    // 0x180f63d60: shr rcx, 0x3c
    rcx = t62;

    // 0x180f63d64: mov rbx, r11
    rbx = v4365;

    // 0x180f63d67: shr rbx, 0x20
    rbx = t63;

    // 0x180f63d6b: shr rbx, cl
    rbx = t64;

    // 0x180f63d6e: xor r13, rdi
    r13 = t65;

    // 0x180f63d71: imul r13, rax
    r13 = t66;

    // 0x180f63d75: xor rbx, r11
    rbx = t67;

    // 0x180f63d78: imul rbx, r8
    rbx = t68;

    // 0x180f63d7c: xor rbx, r13
    rbx = t69;

    // 0x180f63d89: xor rax, rbx
    rax = t70;

    // 0x180f63d96: mov r8, r12
    r8 = v2794;

    // 0x180f63d99: xor r8, rdi
    r8 = t71;

    // 0x180f63d9c: imul r8, rdi
    r8 = t72;

    // 0x180f63da0: mov rcx, r8
    rcx = v4443;

    // 0x180f63da3: shr rcx, 0x3c
    rcx = t73;

    // 0x180f63da7: mov r11, r8
    r11 = v4443;

    // 0x180f63daa: shr r11, 0x20
    r11 = t74;

    // 0x180f63dae: shr r11, cl
    r11 = t75;

    // 0x180f63db1: xor r11, r8
    r11 = t76;

    // 0x180f63db4: imul r11, rdi
    r11 = t77;

    // 0x180f63db8: xor r11, r13
    r11 = t78;

    // 0x180f63dc5: xor rdi, r11
    rdi = t79;

    // 0x180f63dd2: mov r11, r12
    r11 = v2794;

    // 0x180f63dd5: xor r11, r8
    r11 = t80;

    // 0x180f63dd8: imul r11, r8
    r11 = t81;

    // 0x180f63ddc: mov rcx, r11
    rcx = v4510;

    // 0x180f63ddf: shr rcx, 0x3c
    rcx = t82;

    // 0x180f63de3: mov rbx, r11
    rbx = v4510;

    // 0x180f63de6: shr rbx, 0x20
    rbx = t83;

    // 0x180f63dea: shr rbx, cl
    rbx = t84;

    // 0x180f63ded: or rdi, rax
    rdi = t85;

    // 0x180f63df0: xor rbx, r11
    rbx = t86;

    // 0x180f63df3: imul rbx, r8
    rbx = t87;

    // 0x180f63df7: xor rbx, r13
    rbx = t88;

    // 0x180f63e04: xor rax, rbx
    rax = t89;

    // 0x180f63e07: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2830;

    // 0x180f63e24: or rax, rdi
    rax = t90;

    // 0x180f63e27: sete cl
    rcx = t91;

    // 0x180f63e2a: mov rdi, rcx
    rdi = v4626;

    // 0x180f63e37: mov rsi, r12
    rsi = v2794;

    // 0x180f63e3a: xor rsi, r9
    rsi = t92;

    // 0x180f63e3d: imul rsi, r9
    rsi = t93;

    // 0x180f63e41: mov rcx, rsi
    rcx = v4641;

    // 0x180f63e44: shr rcx, 0x3c
    rcx = t94;

    // 0x180f63e48: mov r15, rsi
    r15 = v4641;

    // 0x180f63e4b: shr r15, 0x20
    r15 = t95;

    // 0x180f63e4f: shr r15, cl
    r15 = t96;

    // 0x180f63e52: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x180f63e56: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x180f63e60: mov r8, qword ptr [rcx + 0x38]
    r8 = v2050;

    // 0x180f63e64: mov r11, qword ptr [rcx + 0x50]
    r11 = v2234;

    // 0x180f63e6c: mov rbx, qword ptr [rcx + 0x78]
    rbx = v2048;

    // 0x180f63e70: mov r11, qword ptr [rcx + 0x80]
    r11 = v2049;

    // 0x180f63e7e: mov r11, qword ptr [rcx + 0xa0]
    r11 = v2055;

    // 0x180f63e89: mov rcx, qword ptr [rcx + 0xb8]
    rcx = v2054;

    // 0x180f63e9b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2937;

    // 0x180f63e9f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3147;

    // 0x180f63ea9: xor r15, rsi
    r15 = t97;

    // 0x180f63eac: imul r15, r9
    r15 = t98;

    // 0x180f63eb0: xor r15, r13
    r15 = t99;

    // 0x180f63eb3: sub r15, r10
    r15 = t100;

    // 0x180f63eb6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3790;

    // 0x180f63eba: sub r15, rcx
    r15 = v4783;

    // 0x180f63ebd: sub r15, qword ptr [rbp - 0x68]
    r15 = v4793;

    // 0x180f63ec1: sub r15, r14
    r15 = v4801;

    // 0x180f63ec4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4597;

    // 0x180f63ec8: sub r15, rsi
    r15 = v4809;

    // 0x180f63ed5: add rdx, r15
    rdx = t101;

    // 0x180f63ed8: add r10, rax
    r10 = t102;

    // 0x180f63edb: add r10, rcx
    r10 = v4837;

    // 0x180f63ede: add r10, qword ptr [rbp - 0x78]
    r10 = v4845;

    // 0x180f63ee2: add r10, rsi
    r10 = v4853;

    // 0x180f63eef: add rax, r10
    rax = t103;

    // 0x180f63ef6: add rax, rdx
    rax = v4871;

    // 0x180f63f07: mov r9, qword ptr [rbp - 8]
    r9 = v3383;

    // 0x180f63f0e: sub r8, rsi
    r8 = t104;

    // 0x180f63f1b: add rdx, r8
    rdx = t105;

    // 0x180f63f2b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3677;

    // 0x180f63f35: or rdi, qword ptr [rbp - 0x58]
    rdi = v4584;

    // 0x180f63f39: mov r15, qword ptr [rbp - 0x18]
    r15 = v3353;

    // 0x180f63f3d: or r15, qword ptr [rbp - 0x48]
    r15 = v4964;

    // 0x180f63f41: mov rax, r15
    rax = v4966;

    // 0x180f63f44: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4016;

    // 0x180f63f48: or rax, rcx
    rax = v4973;

    // 0x180f63f4b: or rax, r8
    rax = v4977;

    // 0x180f63f4e: or rax, rdi
    rax = v4984;

    // 0x180f63f55: mov r10, qword ptr [rbp - 0x30]
    r10 = v4156;

    // 0x180f63f59: or rax, r10
    rax = v4991;

    // 0x180f63f5c: imul rax, rdx
    rax = v4923;

    // 0x180f63f6d: add rdx, rax
    rdx = t106;

    // 0x180f63f74: or r15, r8
    r15 = v4966;

    // 0x180f63f84: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4715;

    // 0x180f63f88: sub rbx, rdx
    rbx = t107;

    // 0x180f63f8b: mov rsi, r15
    rsi = v5051;

    // 0x180f63f8e: imul rsi, rbx
    rsi = v5069;

    // 0x180f63f92: sub rax, rdx
    rax = t108;

    // 0x180f63f95: sub rax, rsi
    rax = t109;

    // 0x180f63fa2: add r9, rax
    r9 = t110;

    // 0x180f63fa5: lea rax, [rsi + rdx]
    rax = t111;

    // 0x180f63fa9: sub rbx, rsi
    rbx = t112;

    // 0x180f63fac: or r10, rcx
    r10 = v4975;

    // 0x180f63fb3: add rax, r9
    rax = v5109;

    // 0x180f63fb6: sub rbx, r9
    rbx = v5111;

    // 0x180f63fbd: add rbx, rax
    rbx = v5130;

    // 0x180f63fc9: mov r8, qword ptr [rbp - 0x28]
    r8 = v4687;

    // 0x180f63fdc: mov r9, r8
    r9 = v5171;

    // 0x180f63ffc: mov r9, r8
    r9 = v5171;

    // 0x180f6401f: or r11, rax
    r11 = v5284;

    // 0x180f6402c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4728;

    // 0x180f64030: and r14, rdi
    r14 = t113;

    // 0x180f64033: add r14, r14
    r14 = t114;

    // 0x180f64040: lea rax, [rdi + r12]
    rax = t115;

    // 0x180f64044: mov r13, rax
    r13 = v5319;

    // 0x180f64047: sub rax, r14
    rax = t116;

    // 0x180f6404a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4702;

    // 0x180f64051: sub rbx, r11
    rbx = t117;

    // 0x180f64054: mov r14, r15
    r14 = v5051;

    // 0x180f64057: imul r14, rbx
    r14 = v5333;

    // 0x180f64065: and r13, rdx
    r13 = t118;

    // 0x180f64068: mov rcx, rdi
    rcx = v5300;

    // 0x180f6406b: shr rcx, 0x2a
    rcx = t119;

    // 0x180f6406f: shr rdi, 0x29
    rdi = t120;

    // 0x180f64073: and edi, 0xf902b
    rdi = t121;

    // 0x180f6407c: adc ecx, 0
    rcx = t122;

    // 0x180f6407f: and rax, rdx
    rax = t123;

    // 0x180f64085: sbb ecx, edi
    rcx = t124;

    // 0x180f64087: add ecx, 0x27c815
    rcx = t125;

    // 0x180f6408d: shl rcx, 0x2a
    rcx = t126;

    // 0x180f64091: sub rax, r11
    rax = t127;

    // 0x180f64094: add rax, rcx
    rax = t128;

    // 0x180f64097: lea rcx, [r14 + r11]
    rcx = t129;

    // 0x180f6409b: sub rax, r14
    rax = t130;

    // 0x180f6409e: sub rbx, r14
    rbx = t131;

    // 0x180f640a5: add rcx, rax
    rcx = v5453;

    // 0x180f640a8: sub rbx, rax
    rbx = v5463;

    // 0x180f640ab: mov r11, qword ptr [rbp - 0x10]
    r11 = v4957;

    // 0x180f640b3: add rbx, rcx
    rbx = v5475;

    // 0x180f640c4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2796;

    // 0x180f640cf: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3701;

    // 0x180f640e4: mov rax, rdi
    rax = v5517;

    // 0x180f640e7: mov r13, rdi
    r13 = v5517;

    // 0x180f640ee: add rax, rdx
    rax = v5511;

    // 0x180f640f9: mov rdx, r12
    rdx = v5509;

    // 0x180f6410c: mov rdi, rdx
    rdi = v5574;

    // 0x180f64116: mov rdi, r12
    rdi = v5509;

    // 0x180f64137: or r14, rdx
    r14 = v5631;

    // 0x180f6413e: mov rcx, r12
    rcx = v5509;

    // 0x180f6414c: mov rcx, r12
    rcx = v5509;

    // 0x180f64153: add rdx, r13
    rdx = v5670;

    // 0x180f64156: add rcx, r13
    rcx = v5676;

    // 0x180f64159: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3761;

    // 0x180f64161: add rax, rdx
    rax = v5531;

    // 0x180f64164: sub rcx, rdx
    rcx = v5688;

    // 0x180f64167: or r10, r11
    r10 = v5491;

    // 0x180f6416e: add rcx, rax
    rcx = v5702;

    // 0x180f64171: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3304;

    // 0x180f64178: or rsi, qword ptr [rbp - 0xc8]
    rsi = t132;

    // 0x180f64189: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3162;

    // 0x180f64190: sub rax, rdx
    rax = t133;

    // 0x180f64193: or rsi, qword ptr [rbp - 0xd8]
    rsi = t134;

    // 0x180f6419a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2792;

    // 0x180f6419e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4883;

    // 0x180f641a6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5032;

    // 0x180f641af: mov rsi, qword ptr [rbp - 8]
    rsi = v5150;

    // 0x180f641c8: setne cl
    rcx = t135;

    // 0x180f641cb: mov rsi, rdi
    rsi = v5696;

    // 0x180f641ce: or sil, cl
    rsi = t136;

    // 0x180f641d1: movzx ecx, sil
    rcx = t137;

    // 0x180f641d5: imul rcx, rax
    rcx = t138;

    // 0x180f641d9: add rdx, qword ptr [rbp - 0x90]
    rdx = t139;

    // 0x180f641ea: add rax, rdx
    rax = t140;

    // 0x180f641ed: add rax, rcx
    rax = t141;

    // 0x180f64209: imul rdi, r15
    rdi = v5886;

    // 0x180f64217: imul rax, r15
    rax = v5898;

    // 0x180f6422d: sub rax, rcx
    rax = v5900;

    // 0x180f64242: sub rax, rdx
    rax = v5918;

    // 0x180f64256: mov rax, rdi
    rax = v5894;

    // 0x180f6425d: add rax, rcx
    rax = v5964;

    // 0x180f64260: add rax, rdx
    rax = v5972;

    // 0x180f64263: add rax, rsi
    rax = v5980;

    // 0x180f64266: mov rcx, rax
    rcx = v5988;

    // 0x180f64276: add rax, r9
    rax = t142;

    // 0x180f64280: pop rbp
    rbp = v2057;

    // 0x1808317b8: mov rbp, rsp
    rbp = v6029;

    // 0x1808317c2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v5729;

    // 0x1808317ce: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1808317dd: mov r10, qword ptr [r12 + 0x198]
    r10 = v5865;

    // 0x1808317ef: xor rdx, r10
    rdx = t143;

    // 0x1808317f2: add rdx, rcx
    rdx = t144;

    // 0x180831806: add rcx, rdx
    rcx = t145;

    // 0x180831809: mov r9, rcx
    r9 = v6109;

    // 0x180831820: mov rsi, r15
    rsi = v6130;

    // 0x180831823: xor rsi, rdx
    rsi = v6132;

    // 0x18083182a: mov rcx, rsi
    rcx = v6143;

    // 0x180831831: mov r14, rsi
    r14 = v6143;

    // 0x180831853: mov rdi, r15
    rdi = v6130;

    // 0x180831856: xor rdi, rsi
    rdi = v6185;

    // 0x18083185d: mov rcx, rdi
    rcx = v6196;

    // 0x180831864: mov r8, rdi
    r8 = v6196;

    // 0x18083186b: mov rdx, r9
    rdx = v6117;

    // 0x180831871: sub rdx, rax
    rdx = t146;

    // 0x1808318a1: mov r8, r15
    r8 = v6130;

    // 0x1808318a4: xor r8, rsi
    r8 = v6282;

    // 0x1808318ab: mov rcx, r8
    rcx = v6293;

    // 0x1808318b2: mov r9, r8
    r9 = v6293;

    // 0x1808318e2: or rcx, rdi
    rcx = v6262;

    // 0x1808318f3: mov r8, r15
    r8 = v6130;

    // 0x1808318f6: xor r8, rdi
    r8 = v6385;

    // 0x1808318fd: mov rcx, r8
    rcx = v6396;

    // 0x180831904: mov r9, r8
    r9 = v6396;

    // 0x18083190b: shr r9, cl
    r9 = v6411;

    // 0x18083193c: imul rdx, rcx
    rdx = v6227;

    // 0x180831940: mov r11, rcx
    r11 = v6477;

    // 0x180831963: seta sil
    rsi = t147;

    // 0x180831967: mov rbx, rsi
    rbx = v6521;

    // 0x180831974: xor rcx, r10
    rcx = t148;

    // 0x180831981: add rsi, rcx
    rsi = t149;

    // 0x180831984: mov r8, rsi
    r8 = v6536;

    // 0x18083198e: mov rsi, rcx
    rsi = v6548;

    // 0x180831991: sub rsi, rdx
    rsi = t150;

    // 0x180831994: add rdx, rax
    rdx = t151;

    // 0x180831997: imul rsi, rbx
    rsi = t152;

    // 0x18083199b: mov edi, r10d
    rdi = t153;

    // 0x18083199e: xor edi, 0x4d879dd0
    rdi = t154;

    // 0x1808319a4: add edi, 0x91d0b5f9
    rdi = t155;

    // 0x1808319b1: xor r8, qword ptr [r12 + 0xb8]
    r8 = t156;

    // 0x1808319bd: mov r8, qword ptr [r12]
    r8 = v5767;

    // 0x1808319c5: mov r8d, dword ptr [r12 + 8]
    r8 = t157;

    // 0x1808319d1: mov r8, qword ptr [r12 + 0x38]
    r8 = v5780;

    // 0x1808319da: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1808319df: mov r9, qword ptr [r12 + 0x78]
    r9 = v5793;

    // 0x1808319eb: mov r9, qword ptr [r12 + 0x80]
    r9 = v5497;

    // 0x1808319fa: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x180831a09: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180831a24: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180831a30: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180831a42: mov rdx, r8
    rdx = v6667;

    // 0x180831a52: xor rsi, r10
    rsi = t158;

    // 0x180831a55: add rsi, rdx
    rsi = t159;

    // 0x180831a62: add rdi, rsi
    rdi = t160;

    // 0x180831a65: imul rdi, r11
    rdi = v6796;

    // 0x180831a69: mov rsi, rcx
    rsi = v6548;

    // 0x180831a6c: sub rsi, rdi
    rsi = t161;

    // 0x180831a6f: add rdi, rax
    rdi = t162;

    // 0x180831a72: imul rsi, rbx
    rsi = t163;

    // 0x180831a76: mov rsi, qword ptr [rsi + rdi]
    rsi = t164;

    // 0x180831a88: xor rsi, r10
    rsi = t165;

    // 0x180831a8f: add rsi, rdx
    rsi = t166;

    // 0x180831a9c: add rdi, rsi
    rdi = t167;

    // 0x180831a9f: imul rdi, r11
    rdi = v6873;

    // 0x180831aa7: sub rcx, rdi
    rcx = t168;

    // 0x180831aaa: add rdi, rax
    rdi = t169;

    // 0x180831aad: imul rcx, rbx
    rcx = t170;

    // 0x180831ab1: mov r9, rbx
    r9 = v6523;

    // 0x180831ab4: mov rcx, qword ptr [rcx + rdi]
    rcx = t164;

    // 0x180831ac6: xor rcx, r10
    rcx = t171;

    // 0x180831ac9: add rcx, rdx
    rcx = t172;

    // 0x180831ad6: add rdx, rcx
    rdx = t173;

    // 0x180831ad9: imul rdx, r11
    rdx = v6950;

    // 0x180831aef: mov rdi, r8
    rdi = v6667;

    // 0x180831b06: mov rsi, rdi
    rsi = v7012;

    // 0x180831b10: mov rsi, r8
    rsi = v6667;

    // 0x180831b3e: add rcx, rsi
    rcx = v7087;

    // 0x180831b41: lea r10, [rdx + rax]
    r10 = t174;

    // 0x180831b45: sub rcx, rdx
    rcx = t175;

    // 0x180831b48: imul rcx, r9
    rcx = t176;

    // 0x180831b4c: mov r11, r9
    r11 = v6916;

    // 0x180831b6f: mov rsi, r8
    rsi = v7123;

    // 0x180831b8f: mov rdi, r8
    rdi = v7123;

    // 0x180831bb8: add rdx, rax
    rdx = v7262;

    // 0x180831bbf: imul rdx, r11
    rdx = t177;

    // 0x180831bc3: mov r8, qword ptr [rbp - 0x30]
    r8 = v6077;

    // 0x180831bc7: mov ecx, r8d
    rcx = t178;

    // 0x180831bca: xor cl, 0x6d
    rcx = t179;

    // 0x180831bcd: add cl, 0x12
    rcx = t180;

    // 0x180831c0b: add rax, rcx
    rax = v7413;

    // 0x180831c0e: imul rax, r11
    rax = t181;

    // 0x180831c12: mov r12, r11
    r12 = v7117;

    // 0x180831c15: mov edx, r8d
    rdx = t182;

    // 0x180831c18: mov rbx, r8
    rbx = v7284;

    // 0x180831c1b: xor dl, 0x85
    rdx = t183;

    // 0x180831c28: xor r15, rsi
    r15 = v7447;

    // 0x180831c2f: mov rcx, r15
    rcx = v7456;

    // 0x180831c36: mov rdi, r15
    rdi = v7456;

    // 0x180831c3d: shr rdi, cl
    rdi = v7471;

    // 0x180831c40: add dl, 0x41
    rdx = t184;

    // 0x180831c68: mov r10, qword ptr [rbp - 0x38]
    r10 = v6918;

    // 0x180831c6c: mov rax, r10
    rax = v7527;

    // 0x180831c6f: xor rax, rdi
    rax = t185;

    // 0x180831c72: imul rax, rdi
    rax = t186;

    // 0x180831c76: mov rcx, rax
    rcx = v7538;

    // 0x180831c79: shr rcx, 0x3c
    rcx = t187;

    // 0x180831c7d: mov rsi, rax
    rsi = v7538;

    // 0x180831c80: shr rsi, 0x20
    rsi = t188;

    // 0x180831c84: shr rsi, cl
    rsi = t189;

    // 0x180831c87: xor rsi, rax
    rsi = t190;

    // 0x180831c94: mov r9, r10
    r9 = v7527;

    // 0x180831c97: xor r9, r8
    r9 = t191;

    // 0x180831c9a: imul r9, r8
    r9 = t192;

    // 0x180831c9e: mov rcx, r9
    rcx = v7585;

    // 0x180831ca1: shr rcx, 0x3c
    rcx = t193;

    // 0x180831ca5: mov rax, r9
    rax = v7585;

    // 0x180831ca8: shr rax, 0x20
    rax = t194;

    // 0x180831cac: shr rax, cl
    rax = t195;

    // 0x180831caf: imul rsi, rdi
    rsi = t196;

    // 0x180831cb3: xor rax, r9
    rax = t197;

    // 0x180831cb6: imul rax, r8
    rax = t198;

    // 0x180831cba: xor rsi, rax
    rsi = t199;

    // 0x180831cc7: mov r8, r10
    r8 = v7527;

    // 0x180831cca: xor r8, rdi
    r8 = t200;

    // 0x180831ccd: imul r8, rdi
    r8 = t201;

    // 0x180831cd1: mov rcx, r8
    rcx = v7647;

    // 0x180831cd4: shr rcx, 0x3c
    rcx = t202;

    // 0x180831cd8: mov r9, r8
    r9 = v7647;

    // 0x180831cdb: shr r9, 0x20
    r9 = t203;

    // 0x180831cdf: shr r9, cl
    r9 = t204;

    // 0x180831cec: xor rcx, rsi
    rcx = t205;

    // 0x180831cef: xor r9, r8
    r9 = t206;

    // 0x180831cf2: imul r9, rdi
    r9 = t207;

    // 0x180831cf6: xor r9, rax
    r9 = t208;

    // 0x180831d03: xor rsi, r9
    rsi = t209;

    // 0x180831d06: or rsi, rcx
    rsi = t210;

    // 0x180831d09: mov r9, rsi
    r9 = v7712;

    // 0x180831d1a: mov rdi, r10
    rdi = v7527;

    // 0x180831d1d: xor rdi, rsi
    rdi = t211;

    // 0x180831d20: imul rdi, rsi
    rdi = t212;

    // 0x180831d24: mov rcx, rdi
    rcx = v7743;

    // 0x180831d27: shr rcx, 0x3c
    rcx = t213;

    // 0x180831d2b: mov r8, rdi
    r8 = v7743;

    // 0x180831d2e: shr r8, 0x20
    r8 = t214;

    // 0x180831d32: shr r8, cl
    r8 = t215;

    // 0x180831d35: xor r8, rdi
    r8 = t216;

    // 0x180831d38: imul r8, rsi
    r8 = t217;

    // 0x180831d3c: xor r8, rax
    r8 = t218;

    // 0x180831d4b: xor rax, r8
    rax = t219;

    // 0x180831d4e: sete cl
    rcx = t220;

    // 0x180831d58: or rax, r9
    rax = t221;

    // 0x180831d60: setne al
    rax = t222;

    // 0x180831d63: and eax, dword ptr [rbp - 0x10]
    rax = t223;

    // 0x180831d66: mov r11, rax
    r11 = v7831;

    // 0x180831d73: mov r10, qword ptr [rbp - 0x78]
    r10 = v6654;

    // 0x180831d77: mov rdi, r10
    rdi = v7842;

    // 0x180831d7a: xor rdi, rsi
    rdi = t224;

    // 0x180831d7d: imul rdi, rsi
    rdi = t225;

    // 0x180831d81: mov rcx, rdi
    rcx = v7853;

    // 0x180831d84: shr rcx, 0x3c
    rcx = t226;

    // 0x180831d88: mov rax, rdi
    rax = v7853;

    // 0x180831d8b: shr rax, 0x20
    rax = t227;

    // 0x180831d8f: shr rax, cl
    rax = t228;

    // 0x180831d92: xor rax, rdi
    rax = t229;

    // 0x180831d9f: mov r9, r10
    r9 = v7842;

    // 0x180831da2: xor r9, r8
    r9 = t230;

    // 0x180831da5: imul r9, r8
    r9 = t231;

    // 0x180831da9: mov rcx, r9
    rcx = v7900;

    // 0x180831dac: shr rcx, 0x3c
    rcx = t232;

    // 0x180831db0: mov rdi, r9
    rdi = v7900;

    // 0x180831db3: shr rdi, 0x20
    rdi = t233;

    // 0x180831db7: shr rdi, cl
    rdi = t234;

    // 0x180831dba: imul rax, rsi
    rax = t235;

    // 0x180831dbe: xor rdi, r9
    rdi = t236;

    // 0x180831dc1: imul rdi, r8
    rdi = t237;

    // 0x180831dc5: xor rdi, rax
    rdi = t238;

    // 0x180831dd2: mov r8, r10
    r8 = v7842;

    // 0x180831dd5: xor r8, rsi
    r8 = t239;

    // 0x180831dd8: imul r8, rsi
    r8 = t240;

    // 0x180831ddc: mov rcx, r8
    rcx = v7962;

    // 0x180831ddf: shr rcx, 0x3c
    rcx = t241;

    // 0x180831de3: mov r9, r8
    r9 = v7962;

    // 0x180831de6: shr r9, 0x20
    r9 = t242;

    // 0x180831dea: shr r9, cl
    r9 = t243;

    // 0x180831df7: xor rcx, rdi
    rcx = t244;

    // 0x180831dfa: xor r9, r8
    r9 = t245;

    // 0x180831dfd: imul r9, rsi
    r9 = t246;

    // 0x180831e01: xor r9, rax
    r9 = t247;

    // 0x180831e0e: xor rdi, r9
    rdi = t248;

    // 0x180831e11: or rdi, rcx
    rdi = t249;

    // 0x180831e1e: mov r8, r10
    r8 = v7842;

    // 0x180831e21: xor r8, rsi
    r8 = t250;

    // 0x180831e24: imul r8, rsi
    r8 = t251;

    // 0x180831e28: mov rcx, r8
    rcx = v8045;

    // 0x180831e2b: shr rcx, 0x3c
    rcx = t252;

    // 0x180831e2f: mov r9, r8
    r9 = v8045;

    // 0x180831e32: shr r9, 0x20
    r9 = t253;

    // 0x180831e36: shr r9, cl
    r9 = t254;

    // 0x180831e39: xor r9, r8
    r9 = t255;

    // 0x180831e3c: imul r9, rsi
    r9 = t256;

    // 0x180831e40: xor r9, rax
    r9 = t257;

    // 0x180831e4d: xor rcx, r9
    rcx = t258;

    // 0x180831e50: imul rdx, r11
    rdx = t259;

    // 0x180831e54: mov r9d, ebx
    r9 = t260;

    // 0x180831e57: mov r8, r12
    r8 = v7433;

    // 0x180831e5a: and r9d, r8d
    r9 = t261;

    // 0x180831e67: sub rsi, rdx
    rsi = t262;

    // 0x180831e6a: imul rsi, r9
    rsi = t263;

    // 0x180831e72: or rcx, rdi
    rcx = t264;

    // 0x180831e7a: sete cl
    rcx = t265;

    // 0x180831e7d: and ecx, r8d
    rcx = t266;

    // 0x180831e80: mov rbx, rcx
    rbx = v8155;

    // 0x180831e8d: mov r8, r10
    r8 = v7842;

    // 0x180831e90: xor r8, rdi
    r8 = t267;

    // 0x180831e93: imul r8, rdi
    r8 = t268;

    // 0x180831e97: mov rcx, r8
    rcx = v8175;

    // 0x180831e9a: shr rcx, 0x3c
    rcx = t269;

    // 0x180831e9e: mov r13, qword ptr [rbp - 0x98]
    r13 = v5765;

    // 0x180831ea5: mov r12, r8
    r12 = v8175;

    // 0x180831ea8: shr r12, 0x20
    r12 = t270;

    // 0x180831eac: shr r12, cl
    r12 = t271;

    // 0x180831eaf: xor r12, r8
    r12 = t272;

    // 0x180831eb2: imul r12, rdi
    r12 = t273;

    // 0x180831eb6: xor r12, rax
    r12 = t274;

    // 0x180831eb9: mov rax, r12
    rax = v8217;

    // 0x180831ebc: sub rax, rdx
    rax = t275;

    // 0x180831ebf: sub rax, rsi
    rax = t276;

    // 0x180831ecc: add rcx, rax
    rcx = t277;

    // 0x180831ecf: add rdx, qword ptr [rbp - 0x48]
    rdx = t278;

    // 0x180831ed3: add rdx, rsi
    rdx = t279;

    // 0x180831ee0: add rax, rdx
    rax = t280;

    // 0x180831ee7: imul rcx, rbx
    rcx = t281;

    // 0x180831eeb: add rax, rcx
    rax = t282;

    // 0x180831ef2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6609;

    // 0x180831ef6: sub rdx, r10
    rdx = t283;

    // 0x180831ef9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6708;

    // 0x180831efd: sub rcx, r10
    rcx = t284;

    // 0x180831f04: imul rdx, r11
    rdx = t285;

    // 0x180831f08: sub rcx, rdx
    rcx = t286;

    // 0x180831f0b: or rbx, r9
    rbx = t287;

    // 0x180831f12: imul rcx, rbx
    rcx = t288;

    // 0x180831f16: add rcx, rdx
    rcx = t289;

    // 0x180831f19: add rcx, r10
    rcx = t290;

    // 0x180831f20: mov rax, qword ptr [rbp - 0x20]
    rax = v6830;

    // 0x180831f24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6669;

    // 0x180831f2b: sub rax, rcx
    rax = t291;

    // 0x180831f2e: imul rax, r11
    rax = t292;

    // 0x180831f32: add rax, rcx
    rax = t293;

    // 0x180831f39: mov r15, qword ptr [rbp - 0x88]
    r15 = v7231;

    // 0x180831f43: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6734;

    // 0x180831f47: or eax, ecx
    rax = t294;

    // 0x180831f49: lea r10d, [r15 + rcx]
    r10 = t295;

    // 0x180831f4d: mov esi, r10d
    rsi = t295;

    // 0x180831f53: mov eax, ecx
    rax = t296;

    // 0x180831f55: mov rdx, rcx
    rdx = v8443;

    // 0x180831f5d: and eax, ecx
    rax = t297;

    // 0x180831f5f: and esi, ecx
    rsi = t298;

    // 0x180831f6a: mov rbx, r15
    rbx = v8439;

    // 0x180831f71: mov rcx, rdx
    rcx = v8469;

    // 0x180831f74: mov r9, rdx
    r9 = v8469;

    // 0x180831f77: shr rcx, 0x1e
    rcx = t299;

    // 0x180831f7b: mov r14d, ecx
    r14 = t300;

    // 0x180831f7e: and r14d, r8d
    r14 = t301;

    // 0x180831f81: lea edi, [rbx + rcx]
    rdi = t302;

    // 0x180831f84: or ecx, ebx
    rcx = t303;

    // 0x180831f93: seta r11b
    r11 = t304;

    // 0x180831f97: add edi, edx
    rdi = t302;

    // 0x180831f99: mov esi, edi
    rsi = t302;

    // 0x180831f9b: and esi, r8d
    rsi = t305;

    // 0x180831fa0: sub edi, r11d
    rdi = t306;

    // 0x180831fa3: and r8d, edi
    r8 = t307;

    // 0x180831fa6: shl rdi, 0x1e
    rdi = t308;

    // 0x180831faa: or r10, rdi
    r10 = v8617;

    // 0x180831fad: mov rdi, r9
    rdi = v8509;

    // 0x180831fb0: shr rdi, 0x3c
    rdi = t309;

    // 0x180831fb4: mov rax, r15
    rax = v8439;

    // 0x180831fbe: or r9b, dil
    r9 = t310;

    // 0x180831fc4: seta r14b
    r14 = t311;

    // 0x180831fdb: mov r8, qword ptr [rbp - 0x60]
    r8 = v8293;

    // 0x180831fe3: seta bl
    rbx = t312;

    // 0x180831fe6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8385;

    // 0x180831fee: add ecx, r11d
    rcx = t313;

    // 0x180831ff1: neg ecx
    rcx = t314;

    // 0x180831ff9: sete cl
    rcx = t315;

    // 0x180831ffc: add al, dil
    rax = t310;

    // 0x180831fff: add al, dl
    rax = t310;

    // 0x180832001: and r11b, cl
    r11 = t316;

    // 0x180832004: or r11b, bl
    r11 = t317;

    // 0x180832007: add r11b, r9b
    r11 = t318;

    // 0x18083200a: sub al, r11b
    rax = t319;

    // 0x180832017: and r10, rcx
    r10 = t320;

    // 0x18083201a: movzx eax, al
    rax = t321;

    // 0x18083201d: shl rax, 0x3c
    rax = t322;

    // 0x180832021: or r10, rax
    r10 = t323;

    // 0x180832024: mov rax, r10
    rax = v8828;

    // 0x180832027: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8420;

    // 0x18083202b: sub rax, rcx
    rax = t324;

    // 0x18083202e: mov r11, qword ptr [rbp - 0x18]
    r11 = v8355;

    // 0x180832032: imul rax, r11
    rax = t325;

    // 0x180832036: add rax, rcx
    rax = t326;

    // 0x18083203d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6682;

    // 0x180832044: sub r15, rcx
    r15 = t327;

    // 0x180832047: mov r9, qword ptr [rbp - 0x68]
    r9 = v7838;

    // 0x18083204b: imul r15, r9
    r15 = t328;

    // 0x180832059: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6077;

    // 0x18083205d: xor rax, rsi
    rax = t329;

    // 0x180832060: sub rax, rcx
    rax = t330;

    // 0x180832063: add rcx, r15
    rcx = t331;

    // 0x180832066: sub rax, r15
    rax = t332;

    // 0x180832073: add rdx, rax
    rdx = t333;

    // 0x180832076: imul rdx, r11
    rdx = t334;

    // 0x18083207a: add rdx, rcx
    rdx = t335;

    // 0x180832084: mov rax, qword ptr [rbp - 0x50]
    rax = v6051;

    // 0x180832096: imul rcx, r11
    rcx = t336;

    // 0x18083209a: add rcx, rax
    rcx = t337;

    // 0x1808320a4: mov rax, qword ptr [rbp - 0xc8]
    rax = v6641;

    // 0x1808320ab: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6695;

    // 0x1808320b2: sub rax, rcx
    rax = t338;

    // 0x1808320b5: imul rax, r11
    rax = t339;

    // 0x1808320b9: add rax, rcx
    rax = t340;

    // 0x1808320c3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6721;

    // 0x1808320ca: sub rcx, qword ptr [rbp - 0x100]
    rcx = t341;

    // 0x1808320db: add rax, rcx
    rax = t342;

    // 0x1808320e5: sete cl
    rcx = t343;

    // 0x1808320e8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7806;

    // 0x1808320ef: and edi, ecx
    rdi = t344;

    // 0x1808320f1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6460;

    // 0x1808320f8: or rdx, qword ptr [rbp - 0xf0]
    rdx = v6269;

    // 0x1808320ff: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6356;

    // 0x180832106: or rcx, rdx
    rcx = v9071;

    // 0x180832109: or rcx, r11
    rcx = v8847;

    // 0x18083210c: or rcx, rdi
    rcx = t345;

    // 0x18083210f: imul rax, rcx
    rax = t346;

    // 0x180832113: add rax, qword ptr [rbp - 0xf8]
    rax = t347;

    // 0x180832121: mov eax, esi
    rax = t348;

    // 0x180832123: not al
    rax = t349;

    // 0x180832125: or al, byte ptr [rbp - 1]
    rax = t350;

    // 0x180832128: movzx eax, al
    rax = t351;

    // 0x18083212b: and eax, 1
    rax = t352;

    // 0x18083212e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8162;

    // 0x180832132: or rax, rdi
    rax = t353;

    // 0x180832135: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6734;

    // 0x180832139: sub rdx, r10
    rdx = t354;

    // 0x18083213c: imul rdx, rax
    rdx = t355;

    // 0x180832140: add rdx, r10
    rdx = t356;

    // 0x18083214a: mov rax, qword ptr [rbp - 0xd8]
    rax = v6747;

    // 0x180832151: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6918;

    // 0x180832155: sub rax, rdx
    rax = t357;

    // 0x180832158: imul rax, rcx
    rax = t358;

    // 0x18083215c: add rax, rdx
    rax = t359;

    // 0x180832166: mov rax, qword ptr [rbp - 0x108]
    rax = v6064;

    // 0x18083216d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7304;

    // 0x180832174: sub rcx, rax
    rcx = v9227;

    // 0x18083217b: add rcx, rax
    rcx = v9225;

    // 0x18083218f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6627;

    // 0x180832193: add rax, rdx
    rax = t360;

    // 0x180832196: add rax, r12
    rax = t361;

    // 0x180832199: imul rax, rdi
    rax = t362;

    // 0x1808321a7: add rcx, rax
    rcx = t363;

    // 0x1808321bb: add rax, rdx
    rax = t364;

    // 0x1808321cf: imul rax, r9
    rax = t365;

    // 0x1808321dd: imul rcx, r9
    rcx = t366;

    // 0x1808321eb: add rdx, rcx
    rdx = t367;

    // 0x1808321ee: imul rdx, qword ptr [rbp - 0x10]
    rdx = t368;

    // 0x1808321f3: sub rcx, rdx
    rcx = t369;

    // 0x180832200: add rsi, rcx
    rsi = t370;

    // 0x180832203: imul rsi, rdi
    rsi = t371;

    // 0x180832207: add rax, qword ptr [rbp - 0xd0]
    rax = t372;

    // 0x18083220e: add rax, rdx
    rax = t373;

    // 0x180832211: add rax, rsi
    rax = t374;

    // 0x180832214: add rax, r8
    rax = t375;

    // 0x180832221: add rcx, rax
    rcx = t376;

    // 0x180832224: mov r12, r13
    r12 = v8188;

    // 0x18083222e: pop rbp
    rbp = v6024;

    // 0x1803b376a: mov rsp, r12
    rsp = v9416;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8722;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8853;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8937;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9003;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9105;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9171;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9206;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9241;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v9450;

    // 0x1801ddae2: mov r14, rdx
    r14 = v9460;

    // 0x1801ddae5: mov rax, rcx
    rax = v9458;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t377;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7304;

    // 0x1801ddb01: imul r8, rdx
    r8 = t378;

    // 0x1801ddb05: mov rdi, r8
    rdi = v9638;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t379;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v9638;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t380;

    // 0x1801ddb13: shr rdi, cl
    rdi = t381;

    // 0x1801ddb16: xor rdi, r8
    rdi = t382;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t383;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t384;

    // 0x1801ddb24: or rsi, rax
    rsi = v9630;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t385;

    // 0x1801ddb42: imul rax, rdi
    rax = t386;

    // 0x1801ddb50: xor rcx, r15
    rcx = t387;

    // 0x1801ddb53: xor rcx, rax
    rcx = t388;

    // 0x1801ddb60: imul rax, rdi
    rax = t389;

    // 0x1801ddb6b: sub r8, rax
    r8 = t390;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v9713;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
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
    *(uint8_t*)0x7fff001fee7f = t398;
    *(uint8_t*)0x7fff001fee7e = t399;
    *(uint8_t*)0x7fff001fee7d = t400;
    *(uint8_t*)0x7fff001fee7c = t401;
    *(uint8_t*)0x7fff001fee7b = t402;
    *(uint8_t*)0x7fff001fee7a = t403;
    *(uint8_t*)0x7fff001fee79 = t404;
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
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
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
    *(uint8_t*)0x7fff001feebf = t412;
    *(uint8_t*)0x7fff001feebe = t413;
    *(uint8_t*)0x7fff001feebd = t414;
    *(uint8_t*)0x7fff001feebc = t415;
    *(uint8_t*)0x7fff001feebb = t416;
    *(uint8_t*)0x7fff001feeba = t417;
    *(uint8_t*)0x7fff001feeb9 = t418;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t419;
    *(uint8_t*)0x7fff001feec6 = t420;
    *(uint8_t*)0x7fff001feec5 = t421;
    *(uint8_t*)0x7fff001feec4 = t422;
    *(uint8_t*)0x7fff001feec3 = t423;
    *(uint8_t*)0x7fff001feec2 = t424;
    *(uint8_t*)0x7fff001feec1 = t425;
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
    *(uint8_t*)0x7fff001feee7 = t426;
    *(uint8_t*)0x7fff001feee6 = t427;
    *(uint8_t*)0x7fff001feee5 = t428;
    *(uint8_t*)0x7fff001feee4 = t429;
    *(uint8_t*)0x7fff001feee3 = t430;
    *(uint8_t*)0x7fff001feee2 = t431;
    *(uint8_t*)0x7fff001feee1 = t432;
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
    *(uint8_t*)0x7fff001feeff = t433;
    *(uint8_t*)0x7fff001feefe = t434;
    *(uint8_t*)0x7fff001feefd = t435;
    *(uint8_t*)0x7fff001feefc = t436;
    *(uint8_t*)0x7fff001feefb = t437;
    *(uint8_t*)0x7fff001feefa = t438;
    *(uint8_t*)0x7fff001feef9 = t439;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t440;
    *(uint8_t*)0x7fff001fef0e = t441;
    *(uint8_t*)0x7fff001fef0d = t442;
    *(uint8_t*)0x7fff001fef0c = t443;
    *(uint8_t*)0x7fff001fef0b = t444;
    *(uint8_t*)0x7fff001fef0a = t445;
    *(uint8_t*)0x7fff001fef09 = t446;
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
    *(uint8_t*)0x7fff001fef37 = t447;
    *(uint8_t*)0x7fff001fef36 = t448;
    *(uint8_t*)0x7fff001fef35 = t449;
    *(uint8_t*)0x7fff001fef34 = t450;
    *(uint8_t*)0x7fff001fef33 = t451;
    *(uint8_t*)0x7fff001fef32 = t452;
    *(uint8_t*)0x7fff001fef31 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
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
    *(uint8_t*)0x7fff001fef7f = t461;
    *(uint8_t*)0x7fff001fef7e = t462;
    *(uint8_t*)0x7fff001fef7d = t463;
    *(uint8_t*)0x7fff001fef7c = t464;
    *(uint8_t*)0x7fff001fef7b = t465;
    *(uint8_t*)0x7fff001fef7a = t466;
    *(uint8_t*)0x7fff001fef79 = t467;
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
    *(uint8_t*)0x7fff001fefbf = t468;
    *(uint8_t*)0x7fff001fefbe = t469;
    *(uint8_t*)0x7fff001fefbd = t470;
    *(uint8_t*)0x7fff001fefbc = t471;
    *(uint8_t*)0x7fff001fefbb = t472;
    *(uint8_t*)0x7fff001fefba = t473;
    *(uint8_t*)0x7fff001fefb9 = t474;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d55e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18113bfb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18113bfca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f63815: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f63839: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x180f63849: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7c005ce6aa0d025c;

    // 0x180f63852: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2830;

    // 0x180f638c5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x180f6393e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v3080;

    // 0x180f63971: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3147;

    // 0x180f63978: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t482;
    *(uint8_t*)0x7fff001fed66 = t483;
    *(uint8_t*)0x7fff001fed65 = t484;
    *(uint8_t*)0x7fff001fed64 = t485;
    *(uint8_t*)0x7fff001fed63 = t486;
    *(uint8_t*)0x7fff001fed62 = t487;
    *(uint8_t*)0x7fff001fed61 = t488;
    *(uint64_t*)0x7fff001fed60 = v3162;

    // 0x180f63993: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t489;
    *(uint8_t*)0x7fff001fed5e = t490;
    *(uint8_t*)0x7fff001fed5d = t491;
    *(uint8_t*)0x7fff001fed5c = t492;
    *(uint8_t*)0x7fff001fed5b = t493;
    *(uint8_t*)0x7fff001fed5a = t494;
    *(uint8_t*)0x7fff001fed59 = t495;
    *(uint64_t*)0x7fff001fed58 = v3193;

    // 0x180f639ee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t496;
    *(uint8_t*)0x7fff001fed76 = t497;
    *(uint8_t*)0x7fff001fed75 = t498;
    *(uint8_t*)0x7fff001fed74 = t499;
    *(uint8_t*)0x7fff001fed73 = t500;
    *(uint8_t*)0x7fff001fed72 = t501;
    *(uint8_t*)0x7fff001fed71 = t502;
    *(uint64_t*)0x7fff001fed70 = v3304;

    // 0x180f639f8: and eax, esi
    *(bytes<0>*)<sym> = t503;

    // 0x180f63a0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfae3b80c210f6343;

    // 0x180f63a10: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3353;

    // 0x180f63a20: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfae3b80c210f6344;

    // 0x180f63a9c: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2796;

    // 0x180f63b00: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3625;

    // 0x180f63b23: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3677;

    // 0x180f63b3a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3701;

    // 0x180f63b68: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3761;

    // 0x180f63b88: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xab782ae1a9720f8a;

    // 0x180f63b8b: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3383;

    // 0x180f63c40: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4016;

    // 0x180f63c47: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3790;

    // 0x180f63ca4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8e9d3776340f11cd;

    // 0x180f63cbb: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4156;

    // 0x180f63cf1: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4064;

    // 0x180f63d0d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4281;

    // 0x180f63e16: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4584;

    // 0x180f63e1e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4597;

    // 0x180f63e59: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4672;

    // 0x180f63e68: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4687;

    // 0x180f63e77: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v4702;

    // 0x180f63e85: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t511;
    *(uint8_t*)0x7fff001fedd6 = t512;
    *(uint8_t*)0x7fff001fedd5 = t513;
    *(uint8_t*)0x7fff001fedd4 = t514;
    *(uint8_t*)0x7fff001fedd3 = t515;
    *(uint8_t*)0x7fff001fedd2 = t516;
    *(uint8_t*)0x7fff001fedd1 = t517;
    *(uint64_t*)0x7fff001fedd0 = v4715;

    // 0x180f63e90: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t518;
    *(uint8_t*)0x7fff001fedb6 = t519;
    *(uint8_t*)0x7fff001fedb5 = t520;
    *(uint8_t*)0x7fff001fedb4 = t521;
    *(uint8_t*)0x7fff001fedb3 = t522;
    *(uint8_t*)0x7fff001fedb2 = t523;
    *(uint8_t*)0x7fff001fedb1 = t524;
    *(uint64_t*)0x7fff001fedb0 = v4728;

    // 0x180f63ea3: mov qword ptr [r11 + rcx], r12
    *(uint64_t*)0x7fff001fed50 = v4743;

    // 0x180f63ef9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t525;
    *(uint8_t*)0x7fff001fee16 = t526;
    *(uint8_t*)0x7fff001fee15 = t527;
    *(uint8_t*)0x7fff001fee14 = t528;
    *(uint8_t*)0x7fff001fee13 = t529;
    *(uint8_t*)0x7fff001fee12 = t530;
    *(uint8_t*)0x7fff001fee11 = t531;
    *(uint64_t*)0x7fff001fee10 = v4883;

    // 0x180f63f20: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v3625;

    // 0x180f63f51: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4957;

    // 0x180f63f70: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t532;
    *(uint8_t*)0x7fff001fee1e = t533;
    *(uint8_t*)0x7fff001fee1d = t534;
    *(uint8_t*)0x7fff001fee1c = t535;
    *(uint8_t*)0x7fff001fee1b = t536;
    *(uint8_t*)0x7fff001fee1a = t537;
    *(uint8_t*)0x7fff001fee19 = t538;
    *(uint64_t*)0x7fff001fee18 = v5032;

    // 0x180f63fc0: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t539;
    *(uint8_t*)0x7fff001fee2e = t540;
    *(uint8_t*)0x7fff001fee2d = t541;
    *(uint8_t*)0x7fff001fee2c = t542;
    *(uint8_t*)0x7fff001fee2b = t543;
    *(uint8_t*)0x7fff001fee2a = t544;
    *(uint8_t*)0x7fff001fee29 = t545;
    *(uint64_t*)0x7fff001fee28 = v5150;

    // 0x180f63fe9: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x802f1fcf;

    // 0x180f64003: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f64073: and edi, 0xf902b
    *(bytes<0>*)<sym> = t546;

    // 0x180f64079: cmp r13, r12
    *(bytes<0>*)<sym> = t547;

    // 0x180f6407c: adc ecx, 0
    *(bytes<0>*)<sym> = t548;

    // 0x180f64082: cmp r13, rax
    *(bytes<0>*)<sym> = t549;

    // 0x180f64085: sbb ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x180f64087: add ecx, 0x27c815
    *(bytes<0>*)<sym> = t551;

    // 0x180f64102: cmp r14d, 0x30
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180f6411d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180f641a2: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v5767;

    // 0x180f641aa: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t559;
    *(uint8_t*)0x7fff001fee7e = t560;
    *(uint8_t*)0x7fff001fee7d = t561;
    *(uint8_t*)0x7fff001fee7c = t562;
    *(uint8_t*)0x7fff001fee7b = t563;
    *(uint8_t*)0x7fff001fee7a = t564;
    *(uint8_t*)0x7fff001fee79 = t565;
    *(uint64_t*)0x7fff001fee78 = v5780;

    // 0x180f641b3: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t566;
    *(uint8_t*)0x7fff001feebe = t567;
    *(uint8_t*)0x7fff001feebd = t568;
    *(uint8_t*)0x7fff001feebc = t569;
    *(uint8_t*)0x7fff001feebb = t570;
    *(uint8_t*)0x7fff001feeba = t571;
    *(uint8_t*)0x7fff001feeb9 = t572;
    *(uint64_t*)0x7fff001feeb8 = v5793;

    // 0x180f641b8: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t573;
    *(uint8_t*)0x7fff001feec6 = t574;
    *(uint8_t*)0x7fff001feec5 = t575;
    *(uint8_t*)0x7fff001feec4 = t576;
    *(uint8_t*)0x7fff001feec3 = t577;
    *(uint8_t*)0x7fff001feec2 = t578;
    *(uint8_t*)0x7fff001feec1 = t579;
    *(uint64_t*)0x7fff001feec0 = v5497;

    // 0x180f641c0: mov qword ptr [r12 + 0xc0], rcx
    *(uint64_t*)0x7fff001fef00 = v5729;

    // 0x180f641d1: movzx ecx, sil
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x180f641f0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v5865;

    // 0x1808317b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t589;
    *(uint8_t*)0x7fff001fee36 = t590;
    *(uint8_t*)0x7fff001fee35 = t591;
    *(uint8_t*)0x7fff001fee34 = t592;
    *(uint8_t*)0x7fff001fee33 = t593;
    *(uint8_t*)0x7fff001fee32 = t594;
    *(uint8_t*)0x7fff001fee31 = t595;
    *(uint64_t*)0x7fff001fee30 = v6024;

    // 0x1808317ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xef;
    *(uint8_t*)0x7fff001fede6 = 0x57;
    *(uint8_t*)0x7fff001fede5 = 0x19;
    *(uint8_t*)0x7fff001fede4 = 0xea;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0xd7;
    *(uint8_t*)0x7fff001fede1 = 0x10;
    *(uint64_t*)0x7fff001fede0 = v6051;

    // 0x1808317d6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6064;

    // 0x1808317f5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t596;
    *(uint8_t*)0x7fff001fed36 = t597;
    *(uint8_t*)0x7fff001fed35 = t598;
    *(uint8_t*)0x7fff001fed34 = t599;
    *(uint8_t*)0x7fff001fed33 = t600;
    *(uint8_t*)0x7fff001fed32 = t601;
    *(uint8_t*)0x7fff001fed31 = t602;
    *(uint64_t*)0x7fff001fed30 = v6088;

    // 0x18083180c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t603;
    *(uint8_t*)0x7fff001fed3e = t604;
    *(uint8_t*)0x7fff001fed3d = t605;
    *(uint8_t*)0x7fff001fed3c = t606;
    *(uint8_t*)0x7fff001fed3b = t607;
    *(uint8_t*)0x7fff001fed3a = t608;
    *(uint8_t*)0x7fff001fed39 = t609;
    *(uint64_t*)0x7fff001fed38 = v6109;

    // 0x180831890: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6269;

    // 0x1808318d9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6356;

    // 0x180831924: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083192b: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6460;

    // 0x18083194d: cmp r10, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x180831950: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t611;
    *(uint8_t*)0x7fff001fee2f = t611;

    // 0x180831960: cmp r10, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x18083199b: mov edi, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x18083199e: xor edi, 0x4d879dd0
    *(bytes<0>*)<sym> = t614;

    // 0x1808319a4: add edi, 0x91d0b5f9
    *(bytes<0>*)<sym> = t615;

    // 0x1808319aa: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v5765;

    // 0x1808319b9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t616;
    *(uint8_t*)0x7fff001fee1e = t617;
    *(uint8_t*)0x7fff001fee1d = t618;
    *(uint8_t*)0x7fff001fee1c = t619;
    *(uint8_t*)0x7fff001fee1b = t620;
    *(uint8_t*)0x7fff001fee1a = t621;
    *(uint8_t*)0x7fff001fee19 = t622;
    *(uint64_t*)0x7fff001fee18 = v6609;

    // 0x1808319c1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t623;
    *(uint8_t*)0x7fff001fedee = t624;
    *(uint8_t*)0x7fff001feded = t625;
    *(uint8_t*)0x7fff001fedec = t626;
    *(uint8_t*)0x7fff001fedeb = t627;
    *(uint8_t*)0x7fff001fedea = t628;
    *(uint8_t*)0x7fff001fede9 = t629;
    *(uint64_t*)0x7fff001fede8 = v6627;

    // 0x1808319c5: mov r8d, dword ptr [r12 + 8]
    *(bytes<0>*)<sym> = t630;

    // 0x1808319ca: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t631;
    *(uint8_t*)0x7fff001fed6e = t632;
    *(uint8_t*)0x7fff001fed6d = t633;
    *(uint8_t*)0x7fff001fed6c = t634;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v6641;

    // 0x1808319d6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t635;
    *(uint8_t*)0x7fff001fedbe = t636;
    *(uint8_t*)0x7fff001fedbd = t637;
    *(uint8_t*)0x7fff001fedbc = t638;
    *(uint8_t*)0x7fff001fedbb = t639;
    *(uint8_t*)0x7fff001fedba = t640;
    *(uint8_t*)0x7fff001fedb9 = t641;
    *(uint64_t*)0x7fff001fedb8 = v6654;

    // 0x1808319e4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t642;
    *(uint8_t*)0x7fff001fed96 = t643;
    *(uint8_t*)0x7fff001fed95 = t644;
    *(uint8_t*)0x7fff001fed94 = t645;
    *(uint8_t*)0x7fff001fed93 = t646;
    *(uint8_t*)0x7fff001fed92 = t647;
    *(uint8_t*)0x7fff001fed91 = t648;
    *(uint64_t*)0x7fff001fed90 = v6669;

    // 0x1808319f3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t649;
    *(uint8_t*)0x7fff001fed86 = t650;
    *(uint8_t*)0x7fff001fed85 = t651;
    *(uint8_t*)0x7fff001fed84 = t652;
    *(uint8_t*)0x7fff001fed83 = t653;
    *(uint8_t*)0x7fff001fed82 = t654;
    *(uint8_t*)0x7fff001fed81 = t655;
    *(uint64_t*)0x7fff001fed80 = v6682;

    // 0x180831a02: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t656;
    *(uint8_t*)0x7fff001fed7e = t657;
    *(uint8_t*)0x7fff001fed7d = t658;
    *(uint8_t*)0x7fff001fed7c = t659;
    *(uint8_t*)0x7fff001fed7b = t660;
    *(uint8_t*)0x7fff001fed7a = t661;
    *(uint8_t*)0x7fff001fed79 = t662;
    *(uint64_t*)0x7fff001fed78 = v6695;

    // 0x180831a11: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t663;
    *(uint8_t*)0x7fff001fee0e = t664;
    *(uint8_t*)0x7fff001fee0d = t665;
    *(uint8_t*)0x7fff001fee0c = t666;
    *(uint8_t*)0x7fff001fee0b = t667;
    *(uint8_t*)0x7fff001fee0a = t668;
    *(uint8_t*)0x7fff001fee09 = t669;
    *(uint64_t*)0x7fff001fee08 = v6708;

    // 0x180831a1d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v6721;

    // 0x180831a2c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t670;
    *(uint8_t*)0x7fff001fedf6 = t671;
    *(uint8_t*)0x7fff001fedf5 = t672;
    *(uint8_t*)0x7fff001fedf4 = t673;
    *(uint8_t*)0x7fff001fedf3 = t674;
    *(uint8_t*)0x7fff001fedf2 = t675;
    *(uint8_t*)0x7fff001fedf1 = t676;
    *(uint64_t*)0x7fff001fedf0 = v6734;

    // 0x180831a38: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t677;
    *(uint8_t*)0x7fff001fed5e = t678;
    *(uint8_t*)0x7fff001fed5d = t679;
    *(uint8_t*)0x7fff001fed5c = t680;
    *(uint8_t*)0x7fff001fed5b = t681;
    *(uint8_t*)0x7fff001fed5a = t682;
    *(uint8_t*)0x7fff001fed59 = t683;
    *(uint64_t*)0x7fff001fed58 = v6747;

    // 0x180831a3f: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7fff001feddb = t684;
    *(uint8_t*)0x7fff001fedda = t685;
    *(uint8_t*)0x7fff001fedd9 = t686;
    *(uint32_t*)0x7fff001fedd8 = v6589;

    // 0x180831a7a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = v4587;
    *(uint8_t*)0x7fff001fee16 = v4588;
    *(uint8_t*)0x7fff001fee15 = v4589;
    *(uint8_t*)0x7fff001fee14 = v4590;
    *(uint8_t*)0x7fff001fee13 = v6761;
    *(uint8_t*)0x7fff001fee12 = v6762;
    *(uint8_t*)0x7fff001fee11 = v6763;
    *(uint64_t*)0x7fff001fee10 = v6830;

    // 0x180831a8b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t687;
    *(uint8_t*)0x7fff001fee06 = t688;
    *(uint8_t*)0x7fff001fee05 = t689;
    *(uint8_t*)0x7fff001fee04 = t690;
    *(uint8_t*)0x7fff001fee03 = t691;
    *(uint8_t*)0x7fff001fee02 = t692;
    *(uint8_t*)0x7fff001fee01 = t693;
    *(uint64_t*)0x7fff001fee00 = v6077;

    // 0x180831aa3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6488;

    // 0x180831ab8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = v4587;
    *(uint8_t*)0x7fff001fedfe = v4588;
    *(uint8_t*)0x7fff001fedfd = v4589;
    *(uint8_t*)0x7fff001fedfc = v4590;
    *(uint8_t*)0x7fff001fedfb = v6761;
    *(uint8_t*)0x7fff001fedfa = v6762;
    *(uint8_t*)0x7fff001fedf9 = v6763;
    *(uint64_t*)0x7fff001fedf8 = v6918;

    // 0x180831af2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v6667;

    // 0x180831aff: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180831b17: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x180831b7b: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x20;

    // 0x180831b96: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831ba0: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7231;

    // 0x180831bc7: mov ecx, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x180831bd3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7304;

    // 0x180831bdd: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x28;

    // 0x180831bef: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831bf9: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7304;

    // 0x180831c15: mov edx, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x180831c43: mov byte ptr [rax + r9], dl
    *(uint8_t*)0x7fff001ff028 = t695;
    *(uint8_t*)0x7fff001ff028 = t695;

    // 0x180831d0c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t696;
    *(uint8_t*)0x7fff001fedb6 = t697;
    *(uint8_t*)0x7fff001fedb5 = t698;
    *(uint8_t*)0x7fff001fedb4 = t699;
    *(uint8_t*)0x7fff001fedb3 = t700;
    *(uint8_t*)0x7fff001fedb2 = t701;
    *(uint8_t*)0x7fff001fedb1 = t702;
    *(uint64_t*)0x7fff001fedb0 = v7712;

    // 0x180831d51: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7806;

    // 0x180831d63: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t703;

    // 0x180831e54: mov r9d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x180831e5a: and r9d, r8d
    *(bytes<0>*)<sym> = t705;

    // 0x180831e6e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v8111;

    // 0x180831e7d: and ecx, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x180831ee3: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t714;
    *(uint8_t*)0x7fff001fedc6 = t715;
    *(uint8_t*)0x7fff001fedc5 = t716;
    *(uint8_t*)0x7fff001fedc4 = t717;
    *(uint8_t*)0x7fff001fedc3 = t718;
    *(uint8_t*)0x7fff001fedc2 = t719;
    *(uint8_t*)0x7fff001fedc1 = t720;
    *(uint64_t*)0x7fff001fedc0 = v8162;

    // 0x180831eee: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t721;
    *(uint8_t*)0x7fff001fedd6 = t722;
    *(uint8_t*)0x7fff001fedd5 = t723;
    *(uint8_t*)0x7fff001fedd4 = t724;
    *(uint8_t*)0x7fff001fedd3 = t725;
    *(uint8_t*)0x7fff001fedd2 = t726;
    *(uint8_t*)0x7fff001fedd1 = t727;
    *(uint64_t*)0x7fff001fedd0 = v8293;

    // 0x180831f00: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t728;
    *(uint8_t*)0x7fff001fedce = t729;
    *(uint8_t*)0x7fff001fedcd = t730;
    *(uint8_t*)0x7fff001fedcc = t731;
    *(uint8_t*)0x7fff001fedcb = t732;
    *(uint8_t*)0x7fff001fedca = t733;
    *(uint8_t*)0x7fff001fedc9 = t734;
    *(uint64_t*)0x7fff001fedc8 = v7838;

    // 0x180831f0e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t735;
    *(uint8_t*)0x7fff001fee1e = t736;
    *(uint8_t*)0x7fff001fee1d = t737;
    *(uint8_t*)0x7fff001fee1c = t738;
    *(uint8_t*)0x7fff001fee1b = t739;
    *(uint8_t*)0x7fff001fee1a = t740;
    *(uint8_t*)0x7fff001fee19 = t741;
    *(uint64_t*)0x7fff001fee18 = v8355;

    // 0x180831f1c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t742;
    *(uint8_t*)0x7fff001fee0e = t743;
    *(uint8_t*)0x7fff001fee0d = t744;
    *(uint8_t*)0x7fff001fee0c = t745;
    *(uint8_t*)0x7fff001fee0b = t746;
    *(uint8_t*)0x7fff001fee0a = t747;
    *(uint8_t*)0x7fff001fee09 = t748;
    *(uint64_t*)0x7fff001fee08 = v8385;

    // 0x180831f35: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t753;
    *(uint8_t*)0x7fff001fee12 = t754;
    *(uint8_t*)0x7fff001fee11 = t755;
    *(uint64_t*)0x7fff001fee10 = v8420;

    // 0x180831f47: or eax, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x180831f49: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t756;

    // 0x180831f53: mov eax, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x180831f5d: and eax, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x180831f5f: and esi, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x180831f7b: mov r14d, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x180831f7e: and r14d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x180831f81: lea edi, [rbx + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x180831f84: or ecx, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x180831f88: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831f90: cmp r10d, esi
    *(bytes<0>*)<sym> = t761;

    // 0x180831f9b: and esi, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x180831fa0: sub edi, r11d
    *(bytes<0>*)<sym> = t763;

    // 0x180831fa3: and r8d, edi
    *(bytes<0>*)<sym> = t764;

    // 0x180831fc1: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831fca: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831fd8: cmp r8d, esi
    *(bytes<0>*)<sym> = t765;

    // 0x180831fdf: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t766;
    *(uint8_t*)0x7fff001fee46 = t767;
    *(uint8_t*)0x7fff001fee45 = t768;
    *(uint8_t*)0x7fff001fee44 = t769;
    *(uint8_t*)0x7fff001fee43 = t770;
    *(uint8_t*)0x7fff001fee42 = t771;
    *(uint8_t*)0x7fff001fee41 = t772;
    *(uint64_t*)0x7fff001fee40 = v8707;

    // 0x180831fea: mov qword ptr [r13 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t773;
    *(uint8_t*)0x7fff001fee7e = t774;
    *(uint8_t*)0x7fff001fee7d = t775;
    *(uint8_t*)0x7fff001fee7c = t776;
    *(uint8_t*)0x7fff001fee7b = t777;
    *(uint8_t*)0x7fff001fee7a = t778;
    *(uint8_t*)0x7fff001fee79 = t779;
    *(uint64_t*)0x7fff001fee78 = v8722;

    // 0x180831fee: add ecx, r11d
    *(bytes<0>*)<sym> = t780;

    // 0x180831ff1: neg ecx
    *(bytes<0>*)<sym> = t781;

    // 0x180831ff3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t782;

    // 0x18083201a: movzx eax, al
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x180832039: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t785;
    *(uint8_t*)0x7fff001feebe = t786;
    *(uint8_t*)0x7fff001feebd = t787;
    *(uint8_t*)0x7fff001feebc = t788;
    *(uint8_t*)0x7fff001feebb = t789;
    *(uint8_t*)0x7fff001feeba = t790;
    *(uint8_t*)0x7fff001feeb9 = t791;
    *(uint64_t*)0x7fff001feeb8 = v8853;

    // 0x18083207d: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t792;
    *(uint8_t*)0x7fff001feec6 = t793;
    *(uint8_t*)0x7fff001feec5 = t794;
    *(uint8_t*)0x7fff001feec4 = t795;
    *(uint8_t*)0x7fff001feec3 = t796;
    *(uint8_t*)0x7fff001feec2 = t797;
    *(uint8_t*)0x7fff001feec1 = t798;
    *(uint64_t*)0x7fff001feec0 = v8937;

    // 0x18083209d: mov qword ptr [r13 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t799;
    *(uint8_t*)0x7fff001fef06 = t800;
    *(uint8_t*)0x7fff001fef05 = t801;
    *(uint8_t*)0x7fff001fef04 = t802;
    *(uint8_t*)0x7fff001fef03 = t803;
    *(uint8_t*)0x7fff001fef02 = t804;
    *(uint8_t*)0x7fff001fef01 = t805;
    *(uint64_t*)0x7fff001fef00 = v8968;

    // 0x1808320bc: mov qword ptr [r13 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t806;
    *(uint8_t*)0x7fff001fef0e = t807;
    *(uint8_t*)0x7fff001fef0d = t808;
    *(uint8_t*)0x7fff001fef0c = t809;
    *(uint8_t*)0x7fff001fef0b = t810;
    *(uint8_t*)0x7fff001fef0a = t811;
    *(uint8_t*)0x7fff001fef09 = t812;
    *(uint64_t*)0x7fff001fef08 = v9003;

    // 0x1808320e0: cmp qword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = v7712;

    // 0x1808320ef: and edi, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x18083211a: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t814;
    *(uint8_t*)0x7fff001fef3e = t815;
    *(uint8_t*)0x7fff001fef3d = t816;
    *(uint8_t*)0x7fff001fef3c = t817;
    *(uint8_t*)0x7fff001fef3b = t818;
    *(uint8_t*)0x7fff001fef3a = t819;
    *(uint8_t*)0x7fff001fef39 = t820;
    *(uint64_t*)0x7fff001fef38 = v9105;

    // 0x180832121: mov eax, esi
    *(bytes<0>*)<sym> = t821;

    // 0x180832128: movzx eax, al
    *(bytes<0>*)<sym> = t822;
    *(bytes<0>*)<sym> = t823;

    // 0x18083212b: and eax, 1
    *(bytes<0>*)<sym> = t824;

    // 0x180832143: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t825;
    *(uint8_t*)0x7fff001fef66 = t826;
    *(uint8_t*)0x7fff001fef65 = t827;
    *(uint8_t*)0x7fff001fef64 = t828;
    *(uint8_t*)0x7fff001fef63 = t829;
    *(uint8_t*)0x7fff001fef62 = t830;
    *(uint8_t*)0x7fff001fef61 = t831;
    *(uint64_t*)0x7fff001fef60 = v9171;

    // 0x18083215f: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t832;
    *(uint8_t*)0x7fff001fef7e = t833;
    *(uint8_t*)0x7fff001fef7d = t834;
    *(uint8_t*)0x7fff001fef7c = t835;
    *(uint8_t*)0x7fff001fef7b = t836;
    *(uint8_t*)0x7fff001fef7a = t837;
    *(uint8_t*)0x7fff001fef79 = t838;
    *(uint64_t*)0x7fff001fef78 = v9206;

    // 0x18083217e: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9241;

    // 0x1808321aa: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t839;
    *(uint8_t*)0x7fff001fefde = t840;
    *(uint8_t*)0x7fff001fefdd = t841;
    *(uint8_t*)0x7fff001fefdc = t842;
    *(uint8_t*)0x7fff001fefdb = t843;
    *(uint8_t*)0x7fff001fefda = t844;
    *(uint8_t*)0x7fff001fefd9 = t845;
    *(uint64_t*)0x7fff001fefd8 = v9286;

    // 0x1808321be: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t846;
    *(uint8_t*)0x7fff001fefe6 = t847;
    *(uint8_t*)0x7fff001fefe5 = t848;
    *(uint8_t*)0x7fff001fefe4 = t849;
    *(uint8_t*)0x7fff001fefe3 = t850;
    *(uint8_t*)0x7fff001fefe2 = t851;
    *(uint8_t*)0x7fff001fefe1 = t852;
    *(uint64_t*)0x7fff001fefe0 = v9307;

    // 0x1803b376d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3772;

    // 0x1803b377a: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1803b377f;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t853;
    *(uint8_t*)0x7fff001feff6 = t854;
    *(uint8_t*)0x7fff001feff5 = t855;
    *(uint8_t*)0x7fff001feff4 = t856;
    *(uint8_t*)0x7fff001feff3 = t857;
    *(uint8_t*)0x7fff001feff2 = t858;
    *(uint8_t*)0x7fff001feff1 = t859;
    *(uint64_t*)0x7fff001feff0 = v9466;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t860;
    *(uint8_t*)0x7fff001fefee = t861;
    *(uint8_t*)0x7fff001fefed = t862;
    *(uint8_t*)0x7fff001fefec = t863;
    *(uint8_t*)0x7fff001fefeb = t864;
    *(uint8_t*)0x7fff001fefea = t865;
    *(uint8_t*)0x7fff001fefe9 = t866;
    *(uint64_t*)0x7fff001fefe8 = v9470;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t867;
    *(uint8_t*)0x7fff001fefe6 = t868;
    *(uint8_t*)0x7fff001fefe5 = t869;
    *(uint8_t*)0x7fff001fefe4 = t870;
    *(uint8_t*)0x7fff001fefe3 = t871;
    *(uint8_t*)0x7fff001fefe2 = t872;
    *(uint8_t*)0x7fff001fefe1 = t873;
    *(uint64_t*)0x7fff001fefe0 = v9490;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = t874;
    *(uint8_t*)0x7fff001fefde = t875;
    *(uint8_t*)0x7fff001fefdd = t876;
    *(uint8_t*)0x7fff001fefdc = t877;
    *(uint8_t*)0x7fff001fefdb = t878;
    *(uint8_t*)0x7fff001fefda = t879;
    *(uint8_t*)0x7fff001fefd9 = t880;
    *(uint64_t*)0x7fff001fefd8 = v9480;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t881;
    *(uint8_t*)0x7fff001fefd6 = t882;
    *(uint8_t*)0x7fff001fefd5 = t883;
    *(uint8_t*)0x7fff001fefd4 = t884;
    *(uint8_t*)0x7fff001fefd3 = t885;
    *(uint8_t*)0x7fff001fefd2 = t886;
    *(uint8_t*)0x7fff001fefd1 = t887;
    *(uint64_t*)0x7fff001fefd0 = v9486;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t888;
    *(uint8_t*)0x7fff001fefce = t889;
    *(uint8_t*)0x7fff001fefcd = t890;
    *(uint8_t*)0x7fff001fefcc = t891;
    *(uint8_t*)0x7fff001fefcb = t892;
    *(uint8_t*)0x7fff001fefca = t893;
    *(uint8_t*)0x7fff001fefc9 = t894;
    *(uint64_t*)0x7fff001fefc8 = v9444;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t895;
    *(uint8_t*)0x7fff001fefc6 = t896;
    *(uint8_t*)0x7fff001fefc5 = t897;
    *(uint8_t*)0x7fff001fefc4 = t898;
    *(uint8_t*)0x7fff001fefc3 = t899;
    *(uint8_t*)0x7fff001fefc2 = t900;
    *(uint8_t*)0x7fff001fefc1 = t901;
    *(uint64_t*)0x7fff001fefc0 = v9500;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t902;
    *(uint8_t*)0x7fff001fefbe = t903;
    *(uint8_t*)0x7fff001fefbd = t904;
    *(uint8_t*)0x7fff001fefbc = t905;
    *(uint8_t*)0x7fff001fefbb = t906;
    *(uint8_t*)0x7fff001fefba = t907;
    *(uint8_t*)0x7fff001fefb9 = t908;
    *(uint64_t*)0x7fff001fefb8 = v9478;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t909;
    *(uint8_t*)0x7fff001fef42 = t910;
    *(uint8_t*)0x7fff001fef41 = t911;
    *(uint32_t*)0x7fff001fef40 = t912;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t909;
    *(uint8_t*)0x7fff001fef7e = t910;
    *(uint8_t*)0x7fff001fef7d = t911;
    *(uint8_t*)0x7fff001fef7c = t913;
    *(uint32_t*)0x7fff001fef7c = t912;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xa88516023427701d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xa88516023427701f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;
```
