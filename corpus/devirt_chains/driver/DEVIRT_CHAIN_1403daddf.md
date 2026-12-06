# Devirtualized pseudocode — chain driver_1403daddf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403daddf` |
| seed | `0x29fa543eb23ed756` |
| insns_emulated | `4000` |
| expected_insns | `1645` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1582 |
| raw mem_writes | 6019 |
| stmts after lifting | 3169 |
| constant-only writes before fold | 1454 |
| constant-only writes after fold  | 1454 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257b4
```

## CSE common sub-expressions

```
    t1 = (v2903 - v2839)
    t2 = (v2914 + v2403)
    t3 = (v2922 + v2907)
    t4 = (v2930 - v2867)
    t5 = (v2946 + v2938)
    t6 = (v4109 * v2049)
    t7 = (v4138 ^ v4136)
    t8 = (v4140 * v4136)
    t9 = (v4151 >> 0x3c)
   t10 = (v4160 >> 0x20)
   t11 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t12 = (v4169 ^ v4147)
   t13 = (v4241 * v4136)
   t14 = (v4254 ^ v4252)
   t15 = (v4256 * v4252)
   t16 = (v4267 >> 0x3c)
   t17 = (v4276 >> 0x20)
   t18 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t19 = (v4285 ^ v4263)
   t20 = (v4292 * v4252)
   t21 = (v4299 ^ v4248)
   t22 = (v4310 + v4303)
   t23 = (v4322 ^ v4320)
   t24 = (v4324 * v4320)
   t25 = (v4335 >> 0x3c)
   t26 = (v4344 >> 0x20)
   t27 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t28 = (v4353 ^ v4331)
   t29 = (v4360 * v4320)
   t30 = (v4367 ^ v4248)
   t31 = (v4380 ^ v4378)
   t32 = (v4382 * v4378)
   t33 = (v4393 >> 0x3c)
   t34 = (v4402 >> 0x20)
   t35 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t36 = (v4418 ^ v4371)
   t37 = (v4411 ^ v4389)
   t38 = (v4427 * v4378)
   t39 = (v4434 ^ v4248)
   t40 = (v4445 ^ v4438)
   t41 = (v4447 | v4420)
   t42 = concat(0x0, ((v4466 == 1) ? 0x1 : 0x0))
   t43 = (v4134 ^ v4470)
   t44 = (v4472 * v4470)
   t45 = (v4483 >> 0x3c)
   t46 = (v4492 >> 0x20)
   t47 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t48 = (v4501 ^ v4479)
   t49 = (v4508 * v4470)
   t50 = (v4515 ^ v4248)
   t51 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4540)
   t53 = (v4312 * v4548)
   t54 = (v4772 - v4746)
   t55 = (v4782 + v4746)
   t56 = (v4945 - v4952)
   t57 = (v4989 + v4981)
   t58 = (v5117 - v5058)
   t59 = (v5077 - v5058)
   t60 = (v5211 - v5127)
   t61 = (v5227 + v5219)
   t62 = (v5301 + v5058)
   t63 = (v5288 - v5058)
   t64 = (v5341 - v5127)
   t65 = (v5365 - v5303)
   t66 = (v5387 + v5379)
   t67 = (v5303 + v5159)
   t68 = (v5429 - v5427)
   t69 = (v5463 * v4541)
   t70 = (v5469 + v5465)
   t71 = (v5515 + v5427)
   t72 = (v5527 + v5419)
   t73 = (v5529 + 0x3da97)
   t74 = (v5844 * v4541)
   t75 = (v5465 - v5479)
   t76 = (v5858 + v5850)
   t77 = (v5889 + v5881)
   t78 = (v5881 - v5899)
   t79 = (v5911 + v5903)
   t80 = (v5925 + v5933)
   t81 = (v5846 + v5795)
   t82 = (v5947 + v5479)
   t83 = (v5963 + v5899)
   t84 = (v5995 + v5987)
   t85 = (v5997 + v5537)
   t86 = (v6145 + v2055)
   t87 = (v7335 ^ v7331)
   t88 = (v7337 * v7331)
   t89 = (v7348 >> 0x3c)
   t90 = (v7357 >> 0x20)
   t91 = (v7359 >> (zext<64>(extract<7:0>(v7350)) & 0x3f))
   t92 = (v7366 ^ v7344)
   t93 = (v7384 ^ v7382)
   t94 = (v7388 * v7382)
   t95 = (v7399 >> 0x3c)
   t96 = (v7408 >> 0x20)
   t97 = (v7410 >> (zext<64>(extract<7:0>(v7401)) & 0x3f))
   t98 = (v7380 * v7331)
   t99 = (v7417 ^ v7395)
  t100 = (v7428 * v7382)
  t101 = (v7441 ^ v7439)
  t102 = (v7443 * v7439)
  t103 = (v7454 >> 0x3c)
  t104 = (v7463 >> 0x20)
  t105 = (v7465 >> (zext<64>(extract<7:0>(v7456)) & 0x3f))
  t106 = (v7472 ^ v7450)
  t107 = (v7479 * v7439)
  t108 = (v7486 ^ v7435)
  t109 = (v7497 ^ v7490)
  t110 = (v7508 ^ v7506)
  t111 = (v7510 * v7506)
  t112 = (v7521 >> 0x3c)
  t113 = (v7530 >> 0x20)
  t114 = (v7532 >> (zext<64>(extract<7:0>(v7523)) & 0x3f))
  t115 = (v7539 ^ v7517)
  t116 = (v7546 * v7506)
  t117 = (v7553 ^ v7435)
  t118 = (v7564 ^ v7557)
  t119 = (v7424 ^ v7435)
  t120 = (v7591 + v7573)
  t121 = (v7566 | v7499)
  t122 = concat(0x0, ((v7613 == 1) ? 0x1 : 0x0))
  t123 = (v7619 ^ v7617)
  t124 = (v7621 * v7617)
  t125 = (v7632 >> 0x3c)
  t126 = (v7641 >> 0x20)
  t127 = (v7643 >> (zext<64>(extract<7:0>(v7634)) & 0x3f))
  t128 = (v7650 ^ v7628)
  t129 = (v7657 * v7617)
  t130 = (v7664 ^ v7435)
  t131 = concat(0x0, ((v7683 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7689)
  t133 = (v7712 ^ v7710)
  t134 = (v7714 * v7710)
  t135 = (v7725 >> 0x3c)
  t136 = (v7734 >> 0x20)
  t137 = (v7736 >> (zext<64>(extract<7:0>(v7727)) & 0x3f))
  t138 = (v7743 ^ v7721)
  t139 = (v7759 ^ v7757)
  t140 = (v7761 * v7757)
  t141 = (v7772 >> 0x3c)
  t142 = (v7781 >> 0x20)
  t143 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t144 = (v7750 * v7710)
  t145 = (v7790 ^ v7768)
  t146 = (v7801 * v7757)
  t147 = (v7797 ^ v7808)
  t148 = (v7821 ^ v7819)
  t149 = (v7823 * v7819)
  t150 = (v7834 >> 0x3c)
  t151 = (v7843 >> 0x20)
  t152 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
  t153 = (v7859 ^ v7812)
  t154 = (v7852 ^ v7830)
  t155 = (v7868 * v7819)
  t156 = (v7875 ^ v7808)
  t157 = (v7886 ^ v7879)
  t158 = (v7888 | v7861)
  t159 = (v7904 ^ v7902)
  t160 = (v7906 * v7902)
  t161 = (v7917 >> 0x3c)
  t162 = (v7926 >> 0x20)
  t163 = (v7928 >> (zext<64>(extract<7:0>(v7919)) & 0x3f))
  t164 = (v7935 ^ v7913)
  t165 = (v7942 * v7902)
  t166 = (v7949 ^ v7808)
  t167 = (v7960 ^ v7953)
  t168 = (v7593 * v7697)
  t169 = (v7995 - v7969)
  t170 = (v7962 | v7895)
  t171 = concat(0x0, ((v8014 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v8020)
  t173 = (v8043 ^ v8041)
  t174 = (v8045 * v8041)
  t175 = (v8056 >> 0x3c)
  t176 = (v8065 >> 0x20)
  t177 = (v8067 >> (zext<64>(extract<7:0>(v8058)) & 0x3f))
  t178 = (v8074 ^ v8052)
  t179 = (v8081 * v8041)
  t180 = (v8088 ^ v7808)
  t181 = (v8005 + v7969)
  t182 = (v8092 - v8099)
  t183 = (v8115 + v8107)
  t184 = (v8117 * v8028)
  t185 = (v8125 + v8099)
  t186 = (v8139 ^ v8137)
  t187 = (v8141 * v8137)
  t188 = (v8152 >> 0x3c)
  t189 = (v8161 >> 0x20)
  t190 = (v8163 >> (zext<64>(extract<7:0>(v8154)) & 0x3f))
  t191 = (v8179 ^ v8177)
  t192 = (v8181 * v8177)
  t193 = (v8192 >> 0x3c)
  t194 = (v8201 >> 0x20)
  t195 = (v8203 >> (zext<64>(extract<7:0>(v8194)) & 0x3f))
  t196 = (v8170 ^ v8148)
  t197 = (v8217 * v8137)
  t198 = (v8210 ^ v8188)
  t199 = (v8228 * v8177)
  t200 = (v8235 ^ v8224)
  t201 = (v8246 ^ v8239)
  t202 = (v8257 ^ v8255)
  t203 = (v8259 * v8255)
  t204 = (v8270 >> 0x3c)
  t205 = (v8279 >> 0x20)
  t206 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t207 = (v8288 ^ v8266)
  t208 = (v8295 * v8255)
  t209 = (v8302 ^ v8224)
  t210 = (v8313 ^ v8306)
  t211 = (v8324 ^ v8322)
  t212 = (v8326 * v8322)
  t213 = (v8337 >> 0x3c)
  t214 = (v8346 >> 0x20)
  t215 = (v8348 >> (zext<64>(extract<7:0>(v8339)) & 0x3f))
  t216 = (v8315 | v8248)
  t217 = (v8355 ^ v8333)
  t218 = (v8369 * v8322)
  t219 = (v8376 ^ v8224)
  t220 = (v8387 ^ v8380)
  t221 = (v8405 - v8129)
  t222 = (v8389 | v8362)
  t223 = concat(0x0, ((v8437 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8443)
  t225 = (v8453 ^ v8451)
  t226 = (v8455 * v8451)
  t227 = (v8466 >> 0x3c)
  t228 = (v8475 >> 0x20)
  t229 = (v8477 >> (zext<64>(extract<7:0>(v8468)) & 0x3f))
  t230 = (v8484 ^ v8462)
  t231 = (v8491 * v8451)
  t232 = (v8498 ^ v8224)
  t233 = (v8520 - v8129)
  t234 = (v8522 - v8428)
  t235 = (v8538 + v8530)
  t236 = (v8550 * v6385)
  t237 = (v8558 ^ v8556)
  t238 = (v8560 * v8556)
  t239 = (v8571 >> 0x3c)
  t240 = (v8580 >> 0x20)
  t241 = (v8582 >> (zext<64>(extract<7:0>(v8573)) & 0x3f))
  t242 = (v8589 ^ v8567)
  t243 = (v8605 ^ v8603)
  t244 = (v8607 * v8603)
  t245 = (v8618 >> 0x3c)
  t246 = (v8627 >> 0x20)
  t247 = (v8629 >> (zext<64>(extract<7:0>(v8620)) & 0x3f))
  t248 = (v8596 * v8556)
  t249 = (v8636 ^ v8614)
  t250 = (v8647 * v8603)
  t251 = (v8654 ^ v8643)
  t252 = (v8667 ^ v8665)
  t253 = (v8669 * v8665)
  t254 = (v8680 >> 0x3c)
  t255 = (v8689 >> 0x20)
  t256 = (v8691 >> (zext<64>(extract<7:0>(v8682)) & 0x3f))
  t257 = (v8705 ^ v8658)
  t258 = (v8698 ^ v8676)
  t259 = (v8714 * v8665)
  t260 = (v8721 ^ v8643)
  t261 = (v8732 ^ v8725)
  t262 = (v8540 * v8444)
  t263 = (v8428 + v8741)
  t264 = (v8767 + v8129)
  t265 = (v8777 - v8769)
  t266 = (v8734 | v8707)
  t267 = concat(0xd72496, ((v8809 == 1) ? 0x1 : 0x0))
  t268 = concat(0xd72496, (((v8809 == 1) ? 0x1 : 0x0) & 0x1))
  t269 = (v8822 ^ v8820)
  t270 = (v8824 * v8820)
  t271 = (v8835 >> 0x3c)
  t272 = (v8844 >> 0x20)
  t273 = (v8846 >> (zext<64>(extract<7:0>(v8837)) & 0x3f))
  t274 = (v8853 ^ v8831)
  t275 = (v8860 * v8820)
  t276 = (v8867 ^ v8643)
  t277 = concat(0x0, ((v8886 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8893)
  t279 = zext<?>(v8896)
  t280 = (v8552 ^ v8906)
  t281 = (v8908 * v8906)
  t282 = (v8919 >> 0x3c)
  t283 = (v8928 >> 0x20)
  t284 = (v8930 >> (zext<64>(extract<7:0>(v8921)) & 0x3f))
  t285 = (v8937 ^ v8915)
  t286 = (v8944 * v8906)
  t287 = (v8951 ^ v8643)
  t288 = (v8973 - v8129)
  t289 = (v8975 - v8428)
  t290 = (v8983 - v8741)
  t291 = (v8991 - v8789)
  t292 = (v9007 + v8999)
  t293 = (v8769 + v6279)
  t294 = (v9017 + v8789)
  t295 = (v9033 + v9025)
  t296 = (v9009 * v8904)
  t297 = (v9035 + v9043)
  t298 = (v9088 - v9090)
  t299 = (v9092 + v9081)
  t300 = (v9108 + v9100)
  t301 = (v9118 | v7977)
  t302 = (v9110 * v9120)
  t303 = (v9090 + v9138)
  t304 = (v9150 - v9142)
  t305 = (v9138 + v9186)
  t306 = -(v9142)
  t307 = (v9198 - v9186)
  t308 = (v9186 + v9142)
  t309 = -(v9190)
  t310 = (v9230 * v8444)
  t311 = (v9206 - v9232)
  t312 = (v9222 - v9232)
  t313 = (v9214 + v9232)
  t314 = (v9244 - v9260)
  t315 = (v9252 + v9260)
  t316 = (v9264 * v8904)
  t317 = (v9272 + v9280)
  t318 = zext<?>(v9305)
  t319 = zext<?>(v9310)
  t320 = zext<?>(v9318)
  t321 = zext<?>(v9327)
  t322 = zext<?>(v9334)
  t323 = (v9343 >> 0x1a)
  t324 = (v9352 >> 0x1a)
  t325 = zext<?>(v9361)
  t326 = zext<?>(v9371)
  t327 = zext<?>(v9374)
  t328 = zext<?>(v9382)
  t329 = zext<?>(v9390)
  t330 = (v9398 >> 0x1b)
  t331 = (v9407 >> 0x1b)
  t332 = zext<?>(v9416)
  t333 = zext<?>(v9419)
  t334 = concat(0x0, (((~(v9436) & ~(v9440)) == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v9461)
  t337 = zext<?>(v9472)
  t338 = zext<?>(v9481)
  t339 = (v9482 << 0x1b)
  t340 = (v9391 | v9492)
  t341 = (v9330 >> 0x35)
  t342 = (v9515 >> 0x35)
  t343 = zext<?>(v9524)
  t344 = zext<?>(v9532)
  t345 = zext<?>(v9540)
  t346 = (v9548 >> 0x36)
  t347 = (v9557 >> 0x36)
  t348 = concat(0x0, (((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v9583)
  t350 = concat(0x0, ((v9604 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v9608)
  t352 = zext<?>(v9616)
  t353 = concat(0x0, (((~(v9633) & ~(v9637)) == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v9641)
  t355 = zext<?>(v9650)
  t356 = concat(0x0, ((v9671 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v9675)
  t358 = zext<?>(v9683)
  t359 = zext<?>(v9691)
  t360 = zext<?>(v9700)
  t361 = zext<?>(v9709)
  t362 = zext<?>(v9718)
  t363 = (v9719 << 0x36)
  t364 = (v9499 & v9734)
  t365 = (v9736 | v9727)
  t366 = (v9763 ^ v6359)
  t367 = (v9778 * v9771)
  t368 = (v9784 * v9771)
  t369 = (v9786 + v6318)
  t370 = (v9798 | v8415)
  t371 = (v9800 | v8787)
  t372 = (v9807 | v9120)
  t373 = (v9814 | v8444)
  t374 = (v9821 | v9828)
  t375 = (v9790 * v9830)
  t376 = (v9848 + v9780)
  t377 = (v9898 - v9743)
  t378 = (v9900 * v9880)
  t379 = (v9908 + v9743)
  t380 = (v9308 - v9743)
  t381 = (v9931 * v9880)
  t382 = (v9939 + v9743)
  t383 = zext<?>(v9968)
  t384 = zext<?>(v9976)
  t385 = zext<?>(v9989)
  t386 = zext<?>(v9992)
  t387 = zext<?>(v10000)
  t388 = (v10024 >> 0x1b)
  t389 = zext<?>(v10033)
  t390 = zext<?>(v10036)
  t391 = zext<?>(v10044)
  t392 = zext<?>(v10047)
  t393 = concat(0x0, (((~(v10081) & ~(v10085)) == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v10099)
  t395 = zext<?>(v10115)
  t396 = zext<?>(v10124)
  t397 = (v10116 << 0x1b)
  t398 = (v9966 >> 0x36)
  t399 = zext<?>(v10173)
  t400 = concat(0x0, (((~(v10262) & ~(v10266)) == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v10335)
  t402 = zext<?>(v10344)
  t403 = concat(0x0, ((v10365 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v10369)
  t405 = zext<?>(v10377)
  t406 = zext<?>(v10385)
  t407 = zext<?>(v10396)
  t408 = zext<?>(v10413)
  t409 = (v10139 & v10422)
  t410 = (v10414 << 0x36)
  t411 = (v10424 | v10431)
  t412 = (v10445 - v10438)
  t413 = (v10447 * v9880)
  t414 = (v10455 + v10438)
  t415 = (v10541 * v9120)
  t416 = (v10555 - v10553)
  t417 = (v10565 + v10557)
  t418 = (v10577 * v10488)
  t419 = (v10585 + v10581)
  t420 = (v10581 - v10595)
  t421 = (v10618 + v10610)
  t422 = (v10620 * v8021)
  t423 = (v10645 - v10647)
  t424 = (v10649 * v10579)
  t425 = (v10657 + v10647)
  t426 = (v10669 - v10661)
  t427 = (v10671 * v10679)
  t428 = (v10575 * v10679)
  t429 = (v10610 - v10632)
  t430 = (v10710 + v10702)
  t431 = (v10702 - v10722)
  t432 = (v10734 + v10726)
  t433 = (v10736 * v10679)
  t434 = (v10679 | v10720)
  t435 = (v10755 - v10549)
  t436 = (v10763 * v10748)
  t437 = -(v10775)
  t438 = (v10789 + v10775)
  t439 = (v10775 * v10806)
  t440 = (v10808 - v10789)
  t441 = (v10681 + v10661)
  t442 = (v10828 - v10553)
  t443 = (v10830 - v10689)
  t444 = (v10846 + v10838)
  t445 = (v10812 * v10856)
  t446 = (v10862 - v10820)
  t447 = (v10864 * v10856)
  t448 = (v10848 * v10856)
  t449 = (v10726 - v10744)
  t450 = (v10888 + v10880)
  t451 = (v10880 - v10900)
  t452 = (v10904 + v10912)
  t453 = (v10914 * v10856)
  t454 = (v10856 | v10898)
  t455 = -(v10549)
  t456 = (v10947 + v10771)
  t457 = (v10955 - v10771)
  t458 = (v10971 * v10926)
  t459 = (v10979 + v10963)
  t460 = (v11004 + v6149)
  t461 = (v11006 * v11032)
  t462 = (v11024 + v11034)
  t463 = (v11066 - v11059)
  t464 = (v11076 + v11068)
  t465 = (v11078 * v11032)
  t466 = (v11092 + v11086)
  t467 = (v10858 + v10793)
  t468 = (v11138 + v10820)
  t469 = (v11140 + v10872)
  t470 = (v11167 + v6279)
  t471 = (v11169 + v10685)
  t472 = (v11187 + v11185)
  t473 = (v11189 + v10876)
  t474 = (v11216 * v11218)
  t475 = (v11220 + v11016)
  t476 = (v11224 + v10595)
  t477 = (v11232 + v10628)
  t478 = (v11240 + v10722)
  t479 = (v11248 + v10744)
  t480 = (v11256 + v10900)
  t481 = (v11264 + v10922)
  t482 = (v11280 + v11272)
  t483 = (v11282 + v9058)
  t484 = (v11466 * v11464)
  t485 = (v11472 >> 0x20)
  t486 = (v11481 >> 0x3c)
  t487 = (v11474 >> (zext<64>(extract<7:0>(v11483)) & 0x3f))
  t488 = (v11490 ^ v11468)
  t489 = (v11499 * v11464)
  t490 = (v11506 ^ v11460)
  t491 = (v11462 << 0x30)
  t492 = (v11517 | v11356)
  t493 = (v11531 * v11510)
  t494 = -(v11533)
  t495 = (v11549 * v11510)
  t496 = (v11555 ^ v11460)
  t497 = (v11557 ^ v11551)
  t498 = (v11571 * v11510)
  t499 = (v11577 - v11573)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2050)
  t508 = extract<55:48>(v2050)
  t509 = extract<47:40>(v2050)
  t510 = extract<39:32>(v2050)
  t511 = extract<31:24>(v2050)
  t512 = extract<23:16>(v2050)
  t513 = extract<15:8>(v2050)
  t514 = extract<63:56>(v2054)
  t515 = extract<55:48>(v2054)
  t516 = extract<47:40>(v2054)
  t517 = extract<39:32>(v2054)
  t518 = extract<31:24>(v2054)
  t519 = extract<23:16>(v2054)
  t520 = extract<15:8>(v2054)
  t521 = extract<63:56>(v2058)
  t522 = extract<55:48>(v2058)
  t523 = extract<47:40>(v2058)
  t524 = extract<39:32>(v2058)
  t525 = extract<31:24>(v2058)
  t526 = extract<23:16>(v2058)
  t527 = extract<15:8>(v2058)
  t528 = extract<63:56>(v2056)
  t529 = extract<55:48>(v2056)
  t530 = extract<47:40>(v2056)
  t531 = extract<39:32>(v2056)
  t532 = extract<31:24>(v2056)
  t533 = extract<23:16>(v2056)
  t534 = extract<15:8>(v2056)
  t535 = extract<63:56>(v2051)
  t536 = extract<55:48>(v2051)
  t537 = extract<47:40>(v2051)
  t538 = extract<39:32>(v2051)
  t539 = extract<31:24>(v2051)
  t540 = extract<23:16>(v2051)
  t541 = extract<15:8>(v2051)
  t542 = extract<63:56>(v2053)
  t543 = extract<55:48>(v2053)
  t544 = extract<47:40>(v2053)
  t545 = extract<39:32>(v2053)
  t546 = extract<31:24>(v2053)
  t547 = extract<23:16>(v2053)
  t548 = extract<15:8>(v2053)
  t549 = extract<63:56>(v2055)
  t550 = extract<55:48>(v2055)
  t551 = extract<47:40>(v2055)
  t552 = extract<39:32>(v2055)
  t553 = extract<31:24>(v2055)
  t554 = extract<23:16>(v2055)
  t555 = extract<15:8>(v2055)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v2403)
  t564 = extract<55:48>(v2403)
  t565 = extract<47:40>(v2403)
  t566 = extract<39:32>(v2403)
  t567 = extract<31:24>(v2403)
  t568 = extract<23:16>(v2403)
  t569 = extract<15:8>(v2403)
  t570 = extract<63:56>(v2059)
  t571 = extract<55:48>(v2059)
  t572 = extract<47:40>(v2059)
  t573 = extract<39:32>(v2059)
  t574 = extract<31:24>(v2059)
  t575 = extract<23:16>(v2059)
  t576 = extract<15:8>(v2059)
  t577 = extract<63:56>(v2049)
  t578 = extract<55:48>(v2049)
  t579 = extract<47:40>(v2049)
  t580 = extract<39:32>(v2049)
  t581 = extract<31:24>(v2049)
  t582 = extract<23:16>(v2049)
  t583 = extract<15:8>(v2049)
  t584 = extract<63:56>(v4119)
  t585 = extract<55:48>(v4119)
  t586 = extract<47:40>(v4119)
  t587 = extract<39:32>(v4119)
  t588 = extract<31:24>(v4119)
  t589 = extract<23:16>(v4119)
  t590 = extract<15:8>(v4119)
  t591 = extract<63:56>(v4189)
  t592 = extract<55:48>(v4189)
  t593 = extract<47:40>(v4189)
  t594 = extract<39:32>(v4189)
  t595 = extract<31:24>(v4189)
  t596 = extract<23:16>(v4189)
  t597 = extract<15:8>(v4189)
  t598 = extract<63:56>(v4202)
  t599 = extract<55:48>(v4202)
  t600 = extract<47:40>(v4202)
  t601 = extract<39:32>(v4202)
  t602 = extract<31:24>(v4202)
  t603 = extract<23:16>(v4202)
  t604 = extract<15:8>(v4202)
  t605 = (v4519 - v4526)
  t606 = (extract<31:0>(v4538) & extract<31:0>(v4468))
  t607 = extract<63:56>(v4541)
  t608 = extract<55:48>(v4541)
  t609 = extract<47:40>(v4541)
  t610 = extract<39:32>(v4541)
  t611 = extract<31:24>(v4540)
  t612 = extract<23:16>(v4540)
  t613 = extract<15:8>(v4540)
  t614 = extract<63:56>(v5537)
  t615 = extract<55:48>(v5537)
  t616 = extract<47:40>(v5537)
  t617 = extract<39:32>(v5537)
  t618 = extract<31:24>(v5537)
  t619 = extract<23:16>(v5537)
  t620 = extract<15:8>(v5537)
  t621 = extract<63:56>(v5519)
  t622 = extract<55:48>(v5519)
  t623 = extract<47:40>(v5519)
  t624 = extract<39:32>(v5519)
  t625 = extract<31:24>(v5519)
  t626 = extract<23:16>(v5519)
  t627 = extract<15:8>(v5519)
  t628 = extract<63:56>(v5699)
  t629 = extract<55:48>(v5699)
  t630 = extract<47:40>(v5699)
  t631 = extract<39:32>(v5699)
  t632 = extract<31:24>(v5699)
  t633 = extract<23:16>(v5699)
  t634 = extract<15:8>(v5699)
  t635 = extract<63:56>(v6021)
  t636 = extract<55:48>(v6021)
  t637 = extract<47:40>(v6021)
  t638 = extract<39:32>(v6021)
  t639 = extract<31:24>(v6021)
  t640 = extract<23:16>(v6021)
  t641 = extract<15:8>(v6021)
  t642 = extract<63:56>(v6149)
  t643 = extract<55:48>(v6149)
  t644 = extract<47:40>(v6149)
  t645 = extract<39:32>(v6149)
  t646 = extract<31:24>(v6149)
  t647 = extract<23:16>(v6149)
  t648 = extract<15:8>(v6149)
  t649 = extract<63:56>(v6279)
  t650 = extract<55:48>(v6279)
  t651 = extract<47:40>(v6279)
  t652 = extract<39:32>(v6279)
  t653 = extract<31:24>(v6279)
  t654 = extract<23:16>(v6279)
  t655 = extract<15:8>(v6279)
  t656 = extract<63:56>(v6292)
  t657 = extract<55:48>(v6292)
  t658 = extract<47:40>(v6292)
  t659 = extract<39:32>(v6292)
  t660 = extract<31:24>(v6292)
  t661 = extract<23:16>(v6292)
  t662 = extract<15:8>(v6292)
  t663 = extract<63:56>(v6305)
  t664 = extract<55:48>(v6305)
  t665 = extract<47:40>(v6305)
  t666 = extract<39:32>(v6305)
  t667 = extract<31:24>(v6305)
  t668 = extract<23:16>(v6305)
  t669 = extract<15:8>(v6305)
  t670 = extract<63:56>(v6318)
  t671 = extract<55:48>(v6318)
  t672 = extract<47:40>(v6318)
  t673 = extract<39:32>(v6318)
  t674 = extract<31:24>(v6318)
  t675 = extract<23:16>(v6318)
  t676 = extract<15:8>(v6318)
  t677 = extract<63:56>(v6331)
  t678 = extract<55:48>(v6331)
  t679 = extract<47:40>(v6331)
  t680 = extract<39:32>(v6331)
  t681 = extract<31:24>(v6331)
  t682 = extract<23:16>(v6331)
  t683 = extract<15:8>(v6331)
  t684 = extract<63:56>(v6344)
  t685 = extract<55:48>(v6344)
  t686 = extract<47:40>(v6344)
  t687 = extract<39:32>(v6344)
  t688 = extract<31:24>(v6344)
  t689 = extract<23:16>(v6344)
  t690 = extract<15:8>(v6344)
  t691 = extract<63:56>(v6359)
  t692 = extract<55:48>(v6359)
  t693 = extract<47:40>(v6359)
  t694 = extract<39:32>(v6359)
  t695 = extract<31:24>(v6359)
  t696 = extract<23:16>(v6359)
  t697 = extract<15:8>(v6359)
  t698 = extract<63:56>(v6372)
  t699 = extract<55:48>(v6372)
  t700 = extract<47:40>(v6372)
  t701 = extract<39:32>(v6372)
  t702 = extract<31:24>(v6372)
  t703 = extract<23:16>(v6372)
  t704 = extract<15:8>(v6372)
  t705 = extract<63:56>(v6385)
  t706 = extract<55:48>(v6385)
  t707 = extract<47:40>(v6385)
  t708 = extract<39:32>(v6385)
  t709 = extract<31:24>(v6385)
  t710 = extract<23:16>(v6385)
  t711 = extract<15:8>(v6385)
  t712 = extract<63:56>(v7573)
  t713 = extract<55:48>(v7573)
  t714 = extract<47:40>(v7573)
  t715 = extract<39:32>(v7573)
  t716 = extract<31:24>(v7573)
  t717 = extract<23:16>(v7573)
  t718 = extract<15:8>(v7573)
  t719 = (v7668 - v7675)
  t720 = (extract<31:0>(v7687) & extract<31:0>(v7615))
  t721 = extract<63:56>(v7690)
  t722 = extract<55:48>(v7690)
  t723 = extract<47:40>(v7690)
  t724 = extract<39:32>(v7690)
  t725 = extract<31:24>(v7689)
  t726 = extract<23:16>(v7689)
  t727 = extract<15:8>(v7689)
  t728 = (extract<31:0>(v8018) & 0x1)
  t729 = extract<63:56>(v8021)
  t730 = extract<55:48>(v8021)
  t731 = extract<47:40>(v8021)
  t732 = extract<39:32>(v8021)
  t733 = extract<31:24>(v8020)
  t734 = extract<23:16>(v8020)
  t735 = extract<15:8>(v8020)
  t736 = (extract<31:0>(v8441) & 0x1)
  t737 = extract<63:56>(v8502)
  t738 = extract<55:48>(v8502)
  t739 = extract<47:40>(v8502)
  t740 = extract<39:32>(v8502)
  t741 = extract<31:24>(v8502)
  t742 = extract<23:16>(v8502)
  t743 = extract<15:8>(v8502)
  t744 = extract<63:56>(v8444)
  t745 = extract<55:48>(v8444)
  t746 = extract<47:40>(v8444)
  t747 = extract<39:32>(v8444)
  t748 = extract<31:24>(v8443)
  t749 = extract<23:16>(v8443)
  t750 = extract<15:8>(v8443)
  t751 = (v8871 - v8878)
  t752 = (((v8809 == 1) ? 0x1 : 0x0) & 0x1)
  t753 = zext<?>(v8892)
  t754 = (extract<31:0>(v8890) & v8893)
  t755 = extract<63:56>(v8955)
  t756 = extract<55:48>(v8955)
  t757 = extract<47:40>(v8955)
  t758 = extract<39:32>(v8955)
  t759 = extract<31:24>(v8955)
  t760 = extract<23:16>(v8955)
  t761 = extract<15:8>(v8955)
  t762 = extract<63:56>(v8904)
  t763 = extract<55:48>(v8904)
  t764 = extract<47:40>(v8904)
  t765 = extract<39:32>(v8904)
  t766 = extract<31:24>(v8896)
  t767 = extract<23:16>(v8896)
  t768 = extract<15:8>(v8896)
  t769 = extract<63:56>(v9058)
  t770 = extract<55:48>(v9058)
  t771 = extract<47:40>(v9058)
  t772 = extract<39:32>(v9058)
  t773 = extract<31:24>(v9058)
  t774 = extract<23:16>(v9058)
  t775 = extract<15:8>(v9058)
  t776 = extract<63:56>(v9120)
  t777 = extract<55:48>(v9120)
  t778 = extract<47:40>(v9120)
  t779 = extract<39:32>(v9120)
  t780 = extract<31:24>(v9120)
  t781 = extract<23:16>(v9120)
  t782 = extract<15:8>(v9120)
  t783 = extract<63:56>(v9284)
  t784 = extract<55:48>(v9284)
  t785 = extract<47:40>(v9284)
  t786 = extract<39:32>(v9284)
  t787 = extract<31:24>(v9284)
  t788 = extract<23:16>(v9284)
  t789 = extract<15:8>(v9284)
  t790 = extract<31:0>(v9303)
  t791 = (v9305 & extract<31:0>(v9308))
  t792 = (v9310 + v9310)
  t793 = extract<31:0>((v9303 + v9308))
  t794 = (v9327 - v9318)
  t795 = (extract<31:0>(v9345) & extract<31:0>(v9354))
  t796 = extract<31:0>(v9308)
  t797 = (v9371 & 0x7ffffff)
  t798 = (v9327 & 0x7ffffff)
  t799 = (v9334 & 0x7ffffff)
  t800 = extract<31:0>((v9400 + v9409))
  t801 = (extract<31:0>(v9409) & 0x7ffffff)
  t802 = (v9374 - v9382)
  t803 = (v9390 - v9382)
  t804 = (v9416 + extract<31:0>(v9442))
  t805 = (v9461 - v9361)
  t806 = (v9472 - extract<31:0>(v9459))
  t807 = (extract<31:0>(v9508) & extract<31:0>(v9517))
  t808 = (v9461 & 0x7ffffff)
  t809 = (v9481 & 0x7ffffff)
  t810 = (v9419 - v9532)
  t811 = (extract<31:0>(v9400) + extract<31:0>(v9442))
  t812 = (v9583 & 0x7ffffff)
  t813 = (extract<31:0>(v9606) & extract<31:0>(v9442))
  t814 = (v9608 | extract<31:0>(v9581))
  t815 = (v9540 - v9532)
  t816 = (v9361 + extract<31:0>(v9459))
  t817 = -(v9641)
  t818 = (v9650 & 0x7ffffff)
  t819 = (extract<31:0>(v9673) & extract<31:0>(v9459))
  t820 = (v9675 | extract<31:0>(v9639))
  t821 = (v9683 + v9524)
  t822 = (extract<31:0>(v9559) + extract<31:0>(v9550))
  t823 = (v9700 + v9616)
  t824 = (v9709 - v9691)
  t825 = extract<63:56>(v9830)
  t826 = extract<55:48>(v9830)
  t827 = extract<47:40>(v9830)
  t828 = extract<39:32>(v9830)
  t829 = extract<31:24>(v9830)
  t830 = extract<23:16>(v9830)
  t831 = extract<15:8>(v9830)
  t832 = extract<63:56>(v9880)
  t833 = extract<55:48>(v9880)
  t834 = extract<47:40>(v9880)
  t835 = extract<39:32>(v9880)
  t836 = extract<63:56>(v9912)
  t837 = extract<55:48>(v9912)
  t838 = extract<47:40>(v9912)
  t839 = extract<39:32>(v9912)
  t840 = extract<31:24>(v9912)
  t841 = extract<23:16>(v9912)
  t842 = extract<15:8>(v9912)
  t843 = extract<63:56>(v9943)
  t844 = extract<55:48>(v9943)
  t845 = extract<47:40>(v9943)
  t846 = extract<39:32>(v9943)
  t847 = extract<31:24>(v9943)
  t848 = extract<23:16>(v9943)
  t849 = extract<15:8>(v9943)
  t850 = extract<31:0>(v9966)
  t851 = (v9989 & 0x7ffffff)
  t852 = (v9976 & 0x7ffffff)
  t853 = extract<31:0>(v10026)
  t854 = (v10033 & 0x7ffffff)
  t855 = -(v10000)
  t856 = (v10044 & 0x7ffffff)
  t857 = -(extract<31:0>(v10087))
  t858 = (0x7ffffff & v10115)
  t859 = extract<31:0>(v10164)
  t860 = (v10124 - v10099)
  t861 = extract<63:56>(v10270)
  t862 = extract<55:48>(v10270)
  t863 = extract<47:40>(v10270)
  t864 = extract<39:32>(v10270)
  t865 = extract<31:24>(v10270)
  t866 = extract<23:16>(v10270)
  t867 = extract<15:8>(v10270)
  t868 = extract<63:56>(v10283)
  t869 = extract<55:48>(v10283)
  t870 = extract<47:40>(v10283)
  t871 = extract<39:32>(v10283)
  t872 = extract<31:24>(v10283)
  t873 = extract<23:16>(v10283)
  t874 = extract<15:8>(v10283)
  t875 = extract<63:56>(v10296)
  t876 = extract<55:48>(v10296)
  t877 = extract<47:40>(v10296)
  t878 = extract<39:32>(v10296)
  t879 = extract<31:24>(v10296)
  t880 = extract<23:16>(v10296)
  t881 = extract<15:8>(v10296)
  t882 = extract<63:56>(v9852)
  t883 = extract<55:48>(v9852)
  t884 = extract<47:40>(v9852)
  t885 = extract<39:32>(v9852)
  t886 = extract<31:24>(v9852)
  t887 = extract<23:16>(v9852)
  t888 = extract<15:8>(v9852)
  t889 = extract<63:56>(v10320)
  t890 = extract<55:48>(v10320)
  t891 = extract<47:40>(v10320)
  t892 = extract<39:32>(v10320)
  t893 = extract<31:24>(v10320)
  t894 = extract<23:16>(v10320)
  t895 = extract<15:8>(v10320)
  t896 = (v10047 + extract<31:0>(v10087))
  t897 = -(v10335)
  t898 = (v10344 & 0x7ffffff)
  t899 = (extract<31:0>(v10367) & extract<31:0>(v10087))
  t900 = (v10369 | extract<31:0>(v10333))
  t901 = (v10377 + v10173)
  t902 = (v10396 - v10385)
  t903 = extract<63:56>(v10459)
  t904 = extract<55:48>(v10459)
  t905 = extract<47:40>(v10459)
  t906 = extract<39:32>(v10459)
  t907 = extract<31:24>(v10459)
  t908 = extract<23:16>(v10459)
  t909 = extract<15:8>(v10459)
  t910 = extract<63:56>(v10595)
  t911 = extract<55:48>(v10595)
  t912 = extract<47:40>(v10595)
  t913 = extract<39:32>(v10595)
  t914 = extract<31:24>(v10595)
  t915 = extract<23:16>(v10595)
  t916 = extract<15:8>(v10595)
  t917 = extract<63:56>(v10628)
  t918 = extract<55:48>(v10628)
  t919 = extract<47:40>(v10628)
  t920 = extract<39:32>(v10628)
  t921 = extract<31:24>(v10628)
  t922 = extract<23:16>(v10628)
  t923 = extract<15:8>(v10628)
  t924 = extract<63:56>(v10685)
  t925 = extract<55:48>(v10685)
  t926 = extract<47:40>(v10685)
  t927 = extract<39:32>(v10685)
  t928 = extract<31:24>(v10685)
  t929 = extract<23:16>(v10685)
  t930 = extract<15:8>(v10685)
  t931 = extract<63:56>(v10793)
  t932 = extract<55:48>(v10793)
  t933 = extract<47:40>(v10793)
  t934 = extract<39:32>(v10793)
  t935 = extract<31:24>(v10793)
  t936 = extract<23:16>(v10793)
  t937 = extract<15:8>(v10793)
  t938 = extract<63:56>(v10983)
  t939 = extract<55:48>(v10983)
  t940 = extract<47:40>(v10983)
  t941 = extract<39:32>(v10983)
  t942 = extract<31:24>(v10983)
  t943 = extract<23:16>(v10983)
  t944 = extract<15:8>(v10983)
  t945 = extract<63:56>(v11038)
  t946 = extract<55:48>(v11038)
  t947 = extract<47:40>(v11038)
  t948 = extract<39:32>(v11038)
  t949 = extract<31:24>(v11038)
  t950 = extract<23:16>(v11038)
  t951 = extract<15:8>(v11038)
  t952 = extract<63:56>(v11100)
  t953 = extract<55:48>(v11100)
  t954 = extract<47:40>(v11100)
  t955 = extract<39:32>(v11100)
  t956 = extract<31:24>(v11100)
  t957 = extract<23:16>(v11100)
  t958 = extract<15:8>(v11100)
  t959 = extract<63:56>(v11119)
  t960 = extract<55:48>(v11119)
  t961 = extract<47:40>(v11119)
  t962 = extract<39:32>(v11119)
  t963 = extract<31:24>(v11119)
  t964 = extract<23:16>(v11119)
  t965 = extract<15:8>(v11119)
  t966 = extract<63:56>(v11148)
  t967 = extract<55:48>(v11148)
  t968 = extract<47:40>(v11148)
  t969 = extract<39:32>(v11148)
  t970 = extract<31:24>(v11148)
  t971 = extract<23:16>(v11148)
  t972 = extract<15:8>(v11148)
  t973 = extract<63:56>(v11197)
  t974 = extract<55:48>(v11197)
  t975 = extract<47:40>(v11197)
  t976 = extract<39:32>(v11197)
  t977 = extract<31:24>(v11197)
  t978 = extract<23:16>(v11197)
  t979 = extract<15:8>(v11197)
  t980 = extract<63:56>(v11338)
  t981 = extract<55:48>(v11338)
  t982 = extract<47:40>(v11338)
  t983 = extract<39:32>(v11338)
  t984 = extract<31:24>(v11338)
  t985 = extract<23:16>(v11338)
  t986 = extract<15:8>(v11338)
  t987 = extract<63:56>(v11346)
  t988 = extract<55:48>(v11346)
  t989 = extract<47:40>(v11346)
  t990 = extract<39:32>(v11346)
  t991 = extract<31:24>(v11346)
  t992 = extract<23:16>(v11346)
  t993 = extract<15:8>(v11346)
  t994 = extract<63:56>(v11378)
  t995 = extract<55:48>(v11378)
  t996 = extract<47:40>(v11378)
  t997 = extract<39:32>(v11378)
  t998 = extract<31:24>(v11378)
  t999 = extract<23:16>(v11378)
  t1000 = extract<15:8>(v11378)
  t1001 = extract<63:56>(v11376)
  t1002 = extract<55:48>(v11376)
  t1003 = extract<47:40>(v11376)
  t1004 = extract<39:32>(v11376)
  t1005 = extract<31:24>(v11376)
  t1006 = extract<23:16>(v11376)
  t1007 = extract<15:8>(v11376)
  t1008 = extract<7:0>(v11524)
  t1009 = (0x2 * extract<7:0>(v11524))
  t1010 = (0x3 * extract<7:0>(v11524))
  t1011 = (0x4 * extract<7:0>(v11524))
  t1012 = (0x5 * extract<7:0>(v11524))
  t1013 = (0x6 * extract<7:0>(v11524))
  t1014 = (0x7 * extract<7:0>(v11524))
  t1015 = (0x8 * extract<7:0>(v11524))
  t1016 = (0x9 * extract<7:0>(v11524))
  t1017 = (0xa * extract<7:0>(v11524))
  t1018 = (0xb * extract<7:0>(v11524))
  t1019 = (0xc * extract<7:0>(v11524))
  t1020 = (0xd * extract<7:0>(v11524))
  t1021 = (0xe * extract<7:0>(v11524))
  t1022 = (0xf * extract<7:0>(v11524))
  t1023 = (0x10 * extract<7:0>(v11524))
  t1024 = (0x11 * extract<7:0>(v11524))
  t1025 = (0x12 * extract<7:0>(v11524))
  t1026 = (0x13 * extract<7:0>(v11524))
  t1027 = (0x14 * extract<7:0>(v11524))
  t1028 = (0x15 * extract<7:0>(v11524))
  t1029 = (0x16 * extract<7:0>(v11524))
  t1030 = (0x17 * extract<7:0>(v11524))
  t1031 = (0x18 * extract<7:0>(v11524))
  t1032 = (0x19 * extract<7:0>(v11524))
  t1033 = (0x1a * extract<7:0>(v11524))
  t1034 = (0x1b * extract<7:0>(v11524))
  t1035 = (0x1c * extract<7:0>(v11524))
  t1036 = (0x1d * extract<7:0>(v11524))
  t1037 = (0x1e * extract<7:0>(v11524))
  t1038 = (0x1f * extract<7:0>(v11524))
  t1039 = (0x20 * extract<7:0>(v11524))
  t1040 = (0x21 * extract<7:0>(v11524))
  t1041 = (0x22 * extract<7:0>(v11524))
  t1042 = (0x23 * extract<7:0>(v11524))
  t1043 = (0x24 * extract<7:0>(v11524))
  t1044 = (0x25 * extract<7:0>(v11524))
  t1045 = (0x26 * extract<7:0>(v11524))
  t1046 = (0x27 * extract<7:0>(v11524))
  t1047 = (0x28 * extract<7:0>(v11524))
  t1048 = (0x29 * extract<7:0>(v11524))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141750806: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d7847a: mov rbp, rsp
    rbp = v2770;

    // 0x140d78484: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140d7848c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140d78494: mov rdi, r12
    rdi = v2673;

    // 0x140d784b3: mov r12, rdx
    r12 = v2794;

    // 0x140d784dc: imul rax, rsi
    rax = v2859;

    // 0x140d784f2: mov r9, rdi
    r9 = v2796;

    // 0x140d784f9: mov rsi, qword ptr [rdi + 0x100]
    rsi = v2055;

    // 0x140d7850d: sub rsi, rcx
    rsi = t1;

    // 0x140d78510: add rsi, qword ptr [r9 + 0x150]
    rsi = t2;

    // 0x140d78517: add rsi, rdi
    rsi = t3;

    // 0x140d7851a: sub rsi, rax
    rsi = t4;

    // 0x140d78527: add rdi, rsi
    rdi = t5;

    // 0x140d78531: add rax, rdi
    rax = v2960;

    // 0x140d78539: mov r10, r8
    r10 = v2792;

    // 0x140d78546: mov r14, r8
    r14 = v2792;

    // 0x140d78549: mov r13, r8
    r13 = v2792;

    // 0x140d7855a: mov rcx, rsi
    rcx = v3009;

    // 0x140d78568: mov r11, rbx
    r11 = v3022;

    // 0x140d7856f: add r11, rdi
    r11 = v2987;

    // 0x140d78572: mov r9, r11
    r9 = v3035;

    // 0x140d78575: add r11, rcx
    r11 = v3015;

    // 0x140d78585: add r15, r15
    r15 = v3055;

    // 0x140d78592: add rcx, r11
    rcx = v3070;

    // 0x140d78595: mov r8, rcx
    r8 = v3072;

    // 0x140d78598: sub rcx, r15
    rcx = v3072;

    // 0x140d785a2: mov r15, r13
    r15 = v2993;

    // 0x140d785da: mov rbx, r11
    rbx = v3045;

    // 0x140d785ed: mov r15, r10
    r15 = v3166;

    // 0x140d78661: add rdi, r15
    rdi = v3324;

    // 0x140d7869c: mov r10, r13
    r10 = v2993;

    // 0x140d7869f: xor r10, r9
    r10 = v3439;

    // 0x140d786a6: mov rcx, r10
    rcx = v3450;

    // 0x140d786ad: mov r8, r10
    r8 = v3450;

    // 0x140d786c8: mov r10, r13
    r10 = v2993;

    // 0x140d786cb: xor r10, r9
    r10 = v3490;

    // 0x140d786d2: mov rcx, r10
    rcx = v3501;

    // 0x140d786d9: mov r11, r10
    r11 = v3501;

    // 0x140d786e0: shr r11, cl
    r11 = v3516;

    // 0x140d786f7: mov r10, r13
    r10 = v2993;

    // 0x140d786fa: xor r10, r9
    r10 = v3548;

    // 0x140d78701: mov rcx, r10
    rcx = v3559;

    // 0x140d78708: mov rbx, r10
    rbx = v3559;

    // 0x140d78746: mov r9, r13
    r9 = v2993;

    // 0x140d78749: xor r9, r8
    r9 = v3633;

    // 0x140d78750: mov rcx, r9
    rcx = v3644;

    // 0x140d78757: mov r10, r9
    r10 = v3644;

    // 0x140d7875e: shr r10, cl
    r10 = v3659;

    // 0x140d78797: mov r10, r13
    r10 = v2993;

    // 0x140d7879a: xor r10, r9
    r10 = v3732;

    // 0x140d787a1: mov rcx, r10
    rcx = v3743;

    // 0x140d787a8: mov r8, r10
    r8 = v3743;

    // 0x140d787bc: mov r14, r13
    r14 = v2993;

    // 0x140d787bf: xor r14, rbx
    r14 = v3772;

    // 0x140d787c6: mov rcx, r14
    rcx = v3783;

    // 0x140d787cd: mov r15, r14
    r15 = v3783;

    // 0x140d787ff: mov r10, r13
    r10 = v2993;

    // 0x140d78802: xor r10, r8
    r10 = v3850;

    // 0x140d78809: mov rcx, r10
    rcx = v3861;

    // 0x140d78810: mov rbx, r10
    rbx = v3861;

    // 0x140d78847: mov r10, r13
    r10 = v2993;

    // 0x140d7884a: xor r10, r9
    r10 = v3935;

    // 0x140d78851: mov rcx, r10
    rcx = v3946;

    // 0x140d78858: mov r14, r10
    r14 = v3946;

    // 0x140d7888a: mov r9, rdx
    r9 = v4016;

    // 0x140d7889c: or rcx, qword ptr [rbp - 8]
    rcx = v3398;

    // 0x140d788a7: or rsi, rdx
    rsi = v4056;

    // 0x140d788b1: or rcx, r9
    rcx = v4023;

    // 0x140d788b4: or rcx, rsi
    rcx = v4069;

    // 0x140d788cf: add rcx, rdx
    rcx = v4107;

    // 0x140d788d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v2796;

    // 0x140d788d6: imul rcx, qword ptr [r10 + 0x170]
    rcx = t6;

    // 0x140d788e5: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x140d788f6: mov r9, rdx
    r9 = v4134;

    // 0x140d788f9: xor r9, rsi
    r9 = t7;

    // 0x140d788fc: imul r9, rsi
    r9 = t8;

    // 0x140d78900: mov rcx, r9
    rcx = v4147;

    // 0x140d78903: shr rcx, 0x3c
    rcx = t9;

    // 0x140d78907: mov r8, r9
    r8 = v4147;

    // 0x140d7890a: shr r8, 0x20
    r8 = t10;

    // 0x140d7890e: shr r8, cl
    r8 = t11;

    // 0x140d78911: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x140d78918: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x140d78920: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x140d78928: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x140d78941: xor r8, r9
    r8 = t12;

    // 0x140d78944: imul r8, rsi
    r8 = t13;

    // 0x140d78952: mov rsi, rdx
    rsi = v4134;

    // 0x140d78955: xor rsi, rax
    rsi = t14;

    // 0x140d78958: imul rsi, rax
    rsi = t15;

    // 0x140d7895c: mov rcx, rsi
    rcx = v4263;

    // 0x140d7895f: shr rcx, 0x3c
    rcx = t16;

    // 0x140d78963: mov rdi, rsi
    rdi = v4263;

    // 0x140d78966: shr rdi, 0x20
    rdi = t17;

    // 0x140d7896a: shr rdi, cl
    rdi = t18;

    // 0x140d7896d: xor rdi, rsi
    rdi = t19;

    // 0x140d78970: imul rdi, rax
    rdi = t20;

    // 0x140d78974: xor rdi, r8
    rdi = t21;

    // 0x140d78981: add rsi, rdi
    rsi = t22;

    // 0x140d7898e: mov r9, rdx
    r9 = v4134;

    // 0x140d78991: xor r9, rdi
    r9 = t23;

    // 0x140d78994: imul r9, rdi
    r9 = t24;

    // 0x140d78998: mov rcx, r9
    rcx = v4331;

    // 0x140d7899b: shr rcx, 0x3c
    rcx = t25;

    // 0x140d7899f: mov rax, r9
    rax = v4331;

    // 0x140d789a2: shr rax, 0x20
    rax = t26;

    // 0x140d789a6: shr rax, cl
    rax = t27;

    // 0x140d789a9: xor rax, r9
    rax = t28;

    // 0x140d789ac: imul rax, rdi
    rax = t29;

    // 0x140d789b0: xor rax, r8
    rax = t30;

    // 0x140d789bd: mov r9, rdx
    r9 = v4134;

    // 0x140d789c0: xor r9, rdi
    r9 = t31;

    // 0x140d789c3: imul r9, rdi
    r9 = t32;

    // 0x140d789c7: mov rcx, r9
    rcx = v4389;

    // 0x140d789ca: shr rcx, 0x3c
    rcx = t33;

    // 0x140d789ce: mov r10, r9
    r10 = v4389;

    // 0x140d789d1: shr r10, 0x20
    r10 = t34;

    // 0x140d789d5: shr r10, cl
    r10 = t35;

    // 0x140d789e2: xor rcx, rax
    rcx = t36;

    // 0x140d789e5: xor r10, r9
    r10 = t37;

    // 0x140d789e8: imul r10, rdi
    r10 = t38;

    // 0x140d789ec: xor r10, r8
    r10 = t39;

    // 0x140d789f9: xor rdi, r10
    rdi = t40;

    // 0x140d789fe: or rdi, rcx
    rdi = t41;

    // 0x140d78a01: sete al
    rax = t42;

    // 0x140d78a0e: xor rdx, rdi
    rdx = t43;

    // 0x140d78a11: imul rdx, rdi
    rdx = t44;

    // 0x140d78a15: mov rcx, rdx
    rcx = v4479;

    // 0x140d78a18: shr rcx, 0x3c
    rcx = t45;

    // 0x140d78a1c: mov r9, rdx
    r9 = v4479;

    // 0x140d78a1f: shr r9, 0x20
    r9 = t46;

    // 0x140d78a23: shr r9, cl
    r9 = t47;

    // 0x140d78a26: xor r9, rdx
    r9 = t48;

    // 0x140d78a29: imul r9, rdi
    r9 = t49;

    // 0x140d78a2d: xor r9, r8
    r9 = t50;

    // 0x140d78a42: sete cl
    rcx = t51;

    // 0x140d78a45: and ecx, eax
    rcx = t52;

    // 0x140d78a47: mov rbx, rcx
    rbx = v4541;

    // 0x140d78a58: mov r8, r13
    r8 = v2993;

    // 0x140d78a5b: xor r8, rdx
    r8 = v4561;

    // 0x140d78a62: mov rcx, r8
    rcx = v4572;

    // 0x140d78a69: mov rax, r8
    rax = v4572;

    // 0x140d78a7d: mov r10, r13
    r10 = v2993;

    // 0x140d78a80: xor r10, r9
    r10 = v4601;

    // 0x140d78a87: mov rcx, r10
    rcx = v4612;

    // 0x140d78a8e: mov rdi, r10
    rdi = v4612;

    // 0x140d78ac0: mov rdx, r13
    rdx = v2993;

    // 0x140d78ac3: xor rdx, rax
    rdx = v4679;

    // 0x140d78aca: mov rcx, rdx
    rcx = v4690;

    // 0x140d78ad1: mov r9, rdx
    r9 = v4690;

    // 0x140d78af2: imul rsi, rbx
    rsi = t53;

    // 0x140d78af9: mov r14, qword ptr [rbp - 0x18]
    r14 = v2826;

    // 0x140d78b0e: sub rdx, rsi
    rdx = t54;

    // 0x140d78b11: imul rdx, rcx
    rdx = v4774;

    // 0x140d78b25: mov r9, r13
    r9 = v2993;

    // 0x140d78b28: mov rbx, r13
    rbx = v2993;

    // 0x140d78b2b: xor r9, r8
    r9 = v4795;

    // 0x140d78b32: mov rcx, r9
    rcx = v4808;

    // 0x140d78b39: mov r10, r9
    r10 = v4808;

    // 0x140d78b62: mov r10, rcx
    r10 = v4879;

    // 0x140d78b6f: mov r9, r13
    r9 = v2993;

    // 0x140d78b72: xor r9, r8
    r9 = v4883;

    // 0x140d78b79: mov rcx, r9
    rcx = v4894;

    // 0x140d78b80: mov rax, r9
    rax = v4894;

    // 0x140d78b91: mov r14, r10
    r14 = v4925;

    // 0x140d78b9e: add rdx, rsi
    rdx = t55;

    // 0x140d78bb2: sub rax, rdx
    rax = t56;

    // 0x140d78bbf: add r13, rax
    r13 = t57;

    // 0x140d78bcc: mov r10, rbx
    r10 = v4799;

    // 0x140d78bd3: mov rsi, rbx
    rsi = v4799;

    // 0x140d78bd6: xor rsi, rax
    rsi = v4999;

    // 0x140d78bdd: mov rcx, rsi
    rcx = v5023;

    // 0x140d78be4: mov rdi, rsi
    rdi = v5023;

    // 0x140d78bf2: mov rbx, r14
    rbx = v4932;

    // 0x140d78bf5: add r13, rdx
    r13 = v4952;

    // 0x140d78c1d: sub rsi, r13
    rsi = t58;

    // 0x140d78c20: imul rsi, rcx
    rsi = v5119;

    // 0x140d78c39: mov r14, qword ptr [rbp - 0x38]
    r14 = v4176;

    // 0x140d78c3d: mov r8, r14
    r8 = v5159;

    // 0x140d78c50: imul r11, rcx
    r11 = v5173;

    // 0x140d78c67: sub rdi, r13
    rdi = t59;

    // 0x140d78c6a: sub rdi, rsi
    rdi = t60;

    // 0x140d78c77: add rdx, rdi
    rdx = t61;

    // 0x140d78c84: mov rax, r10
    rax = v5001;

    // 0x140d78c87: xor rax, rdi
    rax = v5237;

    // 0x140d78c8e: mov rcx, rax
    rcx = v5248;

    // 0x140d78c95: mov r12, rax
    r12 = v5248;

    // 0x140d78ca9: mov rax, qword ptr [rbp - 0x40]
    rax = v3714;

    // 0x140d78cb1: lea r15, [rsi + rdx]
    r15 = v5127;

    // 0x140d78cb5: add r15, r13
    r15 = t62;

    // 0x140d78cbc: sub r8, r9
    r8 = v5185;

    // 0x140d78ccf: sub r12, r13
    r12 = t63;

    // 0x140d78cd2: sub r12, rsi
    r12 = t64;

    // 0x140d78cd5: sub r12, rdx
    r12 = v5349;

    // 0x140d78ce2: sub rax, r15
    rax = t65;

    // 0x140d78cea: sub r12, rax
    r12 = v5357;

    // 0x140d78cf7: add rcx, r12
    rcx = t66;

    // 0x140d78cfa: add r15, r14
    r15 = t67;

    // 0x140d78cfd: add r15, rax
    r15 = v5397;

    // 0x140d78d00: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4016;

    // 0x140d78d08: add r15, rcx
    r15 = v5405;

    // 0x140d78d0b: mov r12, qword ptr [rbp - 0x80]
    r12 = v4202;

    // 0x140d78d0f: mov rax, qword ptr [rbp - 0x10]
    rax = v4189;

    // 0x140d78d13: sub rax, r12
    rax = t68;

    // 0x140d78d16: mov r10, rbx
    r10 = v5056;

    // 0x140d78d1d: mov r14, rbx
    r14 = v5056;

    // 0x140d78d20: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4754;

    // 0x140d78d24: or r14, rdx
    r14 = v5454;

    // 0x140d78d31: imul rcx, qword ptr [rbp - 0x30]
    rcx = t69;

    // 0x140d78d40: add r13, rcx
    r13 = t70;

    // 0x140d78d43: imul r13, rdx
    r13 = v5471;

    // 0x140d78d47: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5104;

    // 0x140d78d4b: or rdx, rbx
    rdx = v5454;

    // 0x140d78d4e: or rdx, rsi
    rdx = v5485;

    // 0x140d78d51: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4069;

    // 0x140d78d58: or rdx, rsi
    rdx = v5492;

    // 0x140d78d5b: or rdx, r10
    rdx = v5501;

    // 0x140d78d5e: imul rdx, rax
    rdx = v5431;

    // 0x140d78d62: add rdx, r12
    rdx = t71;

    // 0x140d78d6f: add rax, r15
    rax = t72;

    // 0x140d78d72: add rax, 0x3da97
    rax = t73;

    // 0x140d78d7c: mov r10, qword ptr [rbp - 0x28]
    r10 = v2796;

    // 0x140d78d95: mov r12, qword ptr [rbp - 0x98]
    r12 = v3324;

    // 0x140d78dac: imul r15, r14
    r15 = v5601;

    // 0x140d78dbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4799;

    // 0x140d78dc8: imul rax, rbx
    rax = v5629;

    // 0x140d78dd5: mov r10, qword ptr [rbp - 0x48]
    r10 = v4016;

    // 0x140d78dd9: or rsi, r10
    rsi = v5665;

    // 0x140d78de0: add rdx, r15
    rdx = v5649;

    // 0x140d78de3: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x140d78def: mov rax, qword ptr [rbp - 0x90]
    rax = v4119;

    // 0x140d78dfe: mov r15, qword ptr [rbp - 8]
    r15 = v4056;

    // 0x140d78e06: sub r8, rdi
    r8 = v5333;

    // 0x140d78e1a: add r11, r9
    r11 = v5736;

    // 0x140d78e1d: add r11, rdi
    r11 = v5744;

    // 0x140d78e31: mov r9, r10
    r9 = v5665;

    // 0x140d78e34: add rdx, rax
    rdx = v5762;

    // 0x140d78e3f: mov r10, qword ptr [rbp - 0x50]
    r10 = v4215;

    // 0x140d78e43: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4176;

    // 0x140d78e57: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5056;

    // 0x140d78e5b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4962;

    // 0x140d78e63: add rax, rdx
    rax = v5809;

    // 0x140d78e78: imul rax, qword ptr [rbp - 0x30]
    rax = t74;

    // 0x140d78e7d: sub rcx, r13
    rcx = t75;

    // 0x140d78e8a: add rdx, rcx
    rdx = t76;

    // 0x140d78e91: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3714;

    // 0x140d78e95: or rsi, rbx
    rsi = v5483;

    // 0x140d78e98: sub rcx, rdx
    rcx = v5850;

    // 0x140d78ea5: add rdi, rcx
    rdi = t77;

    // 0x140d78ea8: imul rdi, rsi
    rdi = v5891;

    // 0x140d78eac: sub rcx, rdi
    rcx = t78;

    // 0x140d78eb9: add r8, rcx
    r8 = t79;

    // 0x140d78ec0: sub rcx, r8
    rcx = v5903;

    // 0x140d78ecd: add rcx, rsi
    rcx = t80;

    // 0x140d78ed4: add rax, r10
    rax = t81;

    // 0x140d78ed7: add rax, r13
    rax = t82;

    // 0x140d78eda: add rax, rdx
    rax = v5955;

    // 0x140d78edd: add rax, rdi
    rax = t83;

    // 0x140d78ee0: add rax, r8
    rax = v5971;

    // 0x140d78ee3: add rax, rcx
    rax = v5979;

    // 0x140d78ef0: add rcx, rax
    rcx = t84;

    // 0x140d78ef3: add rcx, qword ptr [rbp - 0x10]
    rcx = t85;

    // 0x140d78efe: pop rbp
    rbp = v2057;

    // 0x1408e74b6: mov rbp, rsp
    rbp = v6026;

    // 0x1408e74c0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408e74c8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1408e74d4: mov r8, qword ptr [r12 + 0x198]
    r8 = v5776;

    // 0x1408e7500: mov r9, rsi
    r9 = v6096;

    // 0x1408e750a: mov rdx, rdi
    rdx = v6050;

    // 0x1408e752d: imul rcx, r9
    rcx = v6131;

    // 0x1408e753f: add rsi, qword ptr [r12 + 0x100]
    rsi = t86;

    // 0x1408e756b: imul rdx, r9
    rdx = v6187;

    // 0x1408e756f: mov r11, r9
    r11 = v6098;

    // 0x1408e7589: mov rbx, rdi
    rbx = v6229;

    // 0x1408e75b0: mov rdi, qword ptr [r12]
    rdi = v5537;

    // 0x1408e75b8: mov rdi, qword ptr [r12 + 8]
    rdi = v5519;

    // 0x1408e75c1: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1408e75ca: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1408e75d3: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1408e75df: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408e75ee: mov r9, qword ptr [r12 + 0xf0]
    r9 = v5678;

    // 0x1408e75f6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408e7602: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1408e7611: mov rdi, qword ptr [r12 + 0x170]
    rdi = v5699;

    // 0x1408e7633: imul rsi, rbx
    rsi = v6271;

    // 0x1408e764c: mov rdi, rdx
    rdi = v6453;

    // 0x1408e7687: imul rdx, rdi
    rdx = v6506;

    // 0x1408e76a5: mov rsi, rax
    rsi = v6564;

    // 0x1408e76ad: mov rbx, r9
    rbx = v6357;

    // 0x1408e76b4: mov rdx, r9
    rdx = v6357;

    // 0x1408e76c8: mov rax, rcx
    rax = v6612;

    // 0x1408e76d6: mov rdi, r8
    rdi = v6625;

    // 0x1408e76e4: add rdi, r13
    rdi = v6638;

    // 0x1408e76e7: mov r14, rdi
    r14 = v6642;

    // 0x1408e76ea: add rdi, rax
    rdi = v6618;

    // 0x1408e76fa: add r10, r10
    r10 = v6662;

    // 0x1408e7707: add rax, rdi
    rax = v6677;

    // 0x1408e770a: mov r9, rax
    r9 = v6679;

    // 0x1408e770d: sub rax, r10
    rax = v6679;

    // 0x1408e7710: imul rsi, r11
    rsi = v6572;

    // 0x1408e772f: mov r12, rdi
    r12 = v6652;

    // 0x1408e7745: mov r11, rdi
    r11 = v6734;

    // 0x1408e7757: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6357;

    // 0x1408e77d7: mov r8, qword ptr [rbp - 0x50]
    r8 = v6357;

    // 0x1408e77db: mov rcx, r8
    rcx = v6994;

    // 0x1408e77ec: mov rax, rcx
    rax = v6998;

    // 0x1408e77f2: mov rsi, rax
    rsi = v7009;

    // 0x1408e77f5: mov rdi, rdx
    rdi = v7010;

    // 0x1408e781c: add rax, rsi
    rax = v7014;

    // 0x1408e782e: add rsi, rsi
    rsi = v7072;

    // 0x1408e783b: lea rcx, [rax + rdi]
    rcx = v7087;

    // 0x1408e783f: mov r8, rcx
    r8 = v7089;

    // 0x1408e7842: sub rcx, rsi
    rcx = v7089;

    // 0x1408e784b: mov rsi, rax
    rsi = v7054;

    // 0x1408e788c: mov rax, rsi
    rax = v7208;

    // 0x1408e7899: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6453;

    // 0x1408e789d: imul rax, rbx
    rax = v7239;

    // 0x1408e78ab: mov r12, qword ptr [rbp - 0x48]
    r12 = v6063;

    // 0x1408e78cc: mov r15, qword ptr [rbp - 0x30]
    r15 = v6098;

    // 0x1408e78d0: imul rdx, r15
    rdx = v7290;

    // 0x1408e78e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v6318;

    // 0x1408e78ec: mov rdx, r8
    rdx = v7333;

    // 0x1408e78ef: xor rdx, rax
    rdx = t87;

    // 0x1408e78f2: imul rdx, rax
    rdx = t88;

    // 0x1408e78f6: mov rcx, rdx
    rcx = v7344;

    // 0x1408e78f9: shr rcx, 0x3c
    rcx = t89;

    // 0x1408e78fd: mov rsi, rdx
    rsi = v7344;

    // 0x1408e7900: shr rsi, 0x20
    rsi = t90;

    // 0x1408e7904: shr rsi, cl
    rsi = t91;

    // 0x1408e7907: xor rsi, rdx
    rsi = t92;

    // 0x1408e790a: mov r9, rsi
    r9 = v7373;

    // 0x1408e7917: mov rdi, r8
    rdi = v7333;

    // 0x1408e791a: mov r11, r8
    r11 = v7333;

    // 0x1408e791d: xor rdi, rsi
    rdi = t93;

    // 0x1408e7920: imul rdi, rsi
    rdi = t94;

    // 0x1408e7924: mov rcx, rdi
    rcx = v7395;

    // 0x1408e7927: shr rcx, 0x3c
    rcx = t95;

    // 0x1408e792b: mov rdx, rdi
    rdx = v7395;

    // 0x1408e792e: shr rdx, 0x20
    rdx = t96;

    // 0x1408e7932: shr rdx, cl
    rdx = t97;

    // 0x1408e7935: imul r9, rax
    r9 = t98;

    // 0x1408e7939: xor rdx, rdi
    rdx = t99;

    // 0x1408e793c: imul rdx, rsi
    rdx = t100;

    // 0x1408e794a: mov rsi, r8
    rsi = v7333;

    // 0x1408e794d: xor rsi, rax
    rsi = t101;

    // 0x1408e7950: imul rsi, rax
    rsi = t102;

    // 0x1408e7954: mov rcx, rsi
    rcx = v7450;

    // 0x1408e7957: shr rcx, 0x3c
    rcx = t103;

    // 0x1408e795b: mov r8, rsi
    r8 = v7450;

    // 0x1408e795e: shr r8, 0x20
    r8 = t104;

    // 0x1408e7962: shr r8, cl
    r8 = t105;

    // 0x1408e7965: xor r8, rsi
    r8 = t106;

    // 0x1408e7968: imul r8, rax
    r8 = t107;

    // 0x1408e796c: xor r8, rdx
    r8 = t108;

    // 0x1408e7979: xor rdi, r8
    rdi = t109;

    // 0x1408e7986: mov rsi, r11
    rsi = v7386;

    // 0x1408e7989: xor rsi, rax
    rsi = t110;

    // 0x1408e798c: imul rsi, rax
    rsi = t111;

    // 0x1408e7990: mov rcx, rsi
    rcx = v7517;

    // 0x1408e7993: shr rcx, 0x3c
    rcx = t112;

    // 0x1408e7997: mov r8, rsi
    r8 = v7517;

    // 0x1408e799a: shr r8, 0x20
    r8 = t113;

    // 0x1408e799e: shr r8, cl
    r8 = t114;

    // 0x1408e79a1: xor r8, rsi
    r8 = t115;

    // 0x1408e79a4: imul r8, rax
    r8 = t116;

    // 0x1408e79a8: xor r8, rdx
    r8 = t117;

    // 0x1408e79b5: xor rcx, r8
    rcx = t118;

    // 0x1408e79b8: xor r9, rdx
    r9 = t119;

    // 0x1408e79cc: add rax, r9
    rax = t120;

    // 0x1408e79d1: or rcx, rdi
    rcx = t121;

    // 0x1408e79d4: sete sil
    rsi = t122;

    // 0x1408e79e2: mov r8, r11
    r8 = v7386;

    // 0x1408e79e5: xor r8, rdi
    r8 = t123;

    // 0x1408e79e8: imul r8, rdi
    r8 = t124;

    // 0x1408e79ec: mov rcx, r8
    rcx = v7628;

    // 0x1408e79ef: shr rcx, 0x3c
    rcx = t125;

    // 0x1408e79f3: mov r9, r8
    r9 = v7628;

    // 0x1408e79f6: shr r9, 0x20
    r9 = t126;

    // 0x1408e79fa: shr r9, cl
    r9 = t127;

    // 0x1408e79fd: xor r9, r8
    r9 = t128;

    // 0x1408e7a00: imul r9, rdi
    r9 = t129;

    // 0x1408e7a04: xor r9, rdx
    r9 = t130;

    // 0x1408e7a19: sete cl
    rcx = t131;

    // 0x1408e7a1c: and ecx, esi
    rcx = t132;

    // 0x1408e7a1e: mov r10, rcx
    r10 = v7690;

    // 0x1408e7a2f: mov rdx, r11
    rdx = v7386;

    // 0x1408e7a32: xor rdx, rdi
    rdx = t133;

    // 0x1408e7a35: imul rdx, rdi
    rdx = t134;

    // 0x1408e7a39: mov rcx, rdx
    rcx = v7721;

    // 0x1408e7a3c: shr rcx, 0x3c
    rcx = t135;

    // 0x1408e7a40: mov rsi, rdx
    rsi = v7721;

    // 0x1408e7a43: shr rsi, 0x20
    rsi = t136;

    // 0x1408e7a47: shr rsi, cl
    rsi = t137;

    // 0x1408e7a4a: xor rsi, rdx
    rsi = t138;

    // 0x1408e7a57: mov r9, r11
    r9 = v7386;

    // 0x1408e7a5a: xor r9, r8
    r9 = t139;

    // 0x1408e7a5d: imul r9, r8
    r9 = t140;

    // 0x1408e7a61: mov rcx, r9
    rcx = v7768;

    // 0x1408e7a64: shr rcx, 0x3c
    rcx = t141;

    // 0x1408e7a68: mov rdx, r9
    rdx = v7768;

    // 0x1408e7a6b: shr rdx, 0x20
    rdx = t142;

    // 0x1408e7a6f: shr rdx, cl
    rdx = t143;

    // 0x1408e7a72: imul rsi, rdi
    rsi = t144;

    // 0x1408e7a76: xor rdx, r9
    rdx = t145;

    // 0x1408e7a79: imul rdx, r8
    rdx = t146;

    // 0x1408e7a7d: xor rsi, rdx
    rsi = t147;

    // 0x1408e7a8a: mov r8, r11
    r8 = v7386;

    // 0x1408e7a8d: xor r8, rdi
    r8 = t148;

    // 0x1408e7a90: imul r8, rdi
    r8 = t149;

    // 0x1408e7a94: mov rcx, r8
    rcx = v7830;

    // 0x1408e7a97: shr rcx, 0x3c
    rcx = t150;

    // 0x1408e7a9b: mov r9, r8
    r9 = v7830;

    // 0x1408e7a9e: shr r9, 0x20
    r9 = t151;

    // 0x1408e7aa2: shr r9, cl
    r9 = t152;

    // 0x1408e7aaf: xor rcx, rsi
    rcx = t153;

    // 0x1408e7ab2: xor r9, r8
    r9 = t154;

    // 0x1408e7ab5: imul r9, rdi
    r9 = t155;

    // 0x1408e7ab9: xor r9, rdx
    r9 = t156;

    // 0x1408e7ac6: xor rdi, r9
    rdi = t157;

    // 0x1408e7ac9: or rdi, rcx
    rdi = t158;

    // 0x1408e7ad6: mov r8, r11
    r8 = v7386;

    // 0x1408e7ad9: xor r8, rsi
    r8 = t159;

    // 0x1408e7adc: imul r8, rsi
    r8 = t160;

    // 0x1408e7ae0: mov rcx, r8
    rcx = v7913;

    // 0x1408e7ae3: shr rcx, 0x3c
    rcx = t161;

    // 0x1408e7ae7: mov r9, r8
    r9 = v7913;

    // 0x1408e7aea: shr r9, 0x20
    r9 = t162;

    // 0x1408e7aee: shr r9, cl
    r9 = t163;

    // 0x1408e7af1: xor r9, r8
    r9 = t164;

    // 0x1408e7af4: imul r9, rsi
    r9 = t165;

    // 0x1408e7af8: xor r9, rdx
    r9 = t166;

    // 0x1408e7b05: xor rcx, r9
    rcx = t167;

    // 0x1408e7b08: imul rax, r10
    rax = t168;

    // 0x1408e7b0f: mov r9, qword ptr [rbp - 8]
    r9 = v6229;

    // 0x1408e7b24: sub rsi, rax
    rsi = t169;

    // 0x1408e7b27: imul rsi, r8
    rsi = v7997;

    // 0x1408e7b2b: or rcx, rdi
    rcx = t170;

    // 0x1408e7b33: sete cl
    rcx = t171;

    // 0x1408e7b36: and ecx, r9d
    rcx = t172;

    // 0x1408e7b39: mov r10, rcx
    r10 = v8021;

    // 0x1408e7b4d: mov r8, r11
    r8 = v7386;

    // 0x1408e7b50: xor r8, rdi
    r8 = t173;

    // 0x1408e7b53: imul r8, rdi
    r8 = t174;

    // 0x1408e7b57: mov rcx, r8
    rcx = v8052;

    // 0x1408e7b5a: shr rcx, 0x3c
    rcx = t175;

    // 0x1408e7b5e: mov r9, r8
    r9 = v8052;

    // 0x1408e7b61: shr r9, 0x20
    r9 = t176;

    // 0x1408e7b65: shr r9, cl
    r9 = t177;

    // 0x1408e7b68: xor r9, r8
    r9 = t178;

    // 0x1408e7b6b: imul r9, rdi
    r9 = t179;

    // 0x1408e7b6f: xor r9, rdx
    r9 = t180;

    // 0x1408e7b72: add rsi, rax
    rsi = t181;

    // 0x1408e7b75: sub r9, rsi
    r9 = t182;

    // 0x1408e7b82: add r14, r9
    r14 = t183;

    // 0x1408e7b85: imul r14, r10
    r14 = t184;

    // 0x1408e7b89: add r14, rsi
    r14 = t185;

    // 0x1408e7b96: mov rsi, r11
    rsi = v7386;

    // 0x1408e7b99: xor rsi, rax
    rsi = t186;

    // 0x1408e7b9c: imul rsi, rax
    rsi = t187;

    // 0x1408e7ba0: mov rcx, rsi
    rcx = v8148;

    // 0x1408e7ba3: shr rcx, 0x3c
    rcx = t188;

    // 0x1408e7ba7: mov rdx, rsi
    rdx = v8148;

    // 0x1408e7baa: shr rdx, 0x20
    rdx = t189;

    // 0x1408e7bae: shr rdx, cl
    rdx = t190;

    // 0x1408e7bbb: mov r8, r11
    r8 = v7386;

    // 0x1408e7bbe: xor r8, rdi
    r8 = t191;

    // 0x1408e7bc1: imul r8, rdi
    r8 = t192;

    // 0x1408e7bc5: mov rcx, r8
    rcx = v8188;

    // 0x1408e7bc8: shr rcx, 0x3c
    rcx = t193;

    // 0x1408e7bcc: mov r9, r8
    r9 = v8188;

    // 0x1408e7bcf: shr r9, 0x20
    r9 = t194;

    // 0x1408e7bd3: shr r9, cl
    r9 = t195;

    // 0x1408e7bd6: xor rdx, rsi
    rdx = t196;

    // 0x1408e7bd9: imul rdx, rax
    rdx = t197;

    // 0x1408e7bdd: xor r9, r8
    r9 = t198;

    // 0x1408e7be0: imul r9, rdi
    r9 = t199;

    // 0x1408e7be4: xor r9, rdx
    r9 = t200;

    // 0x1408e7bf1: xor rax, r9
    rax = t201;

    // 0x1408e7bfe: mov rdi, r11
    rdi = v7386;

    // 0x1408e7c01: xor rdi, rsi
    rdi = t202;

    // 0x1408e7c04: imul rdi, rsi
    rdi = t203;

    // 0x1408e7c08: mov rcx, rdi
    rcx = v8266;

    // 0x1408e7c0b: shr rcx, 0x3c
    rcx = t204;

    // 0x1408e7c0f: mov r8, rdi
    r8 = v8266;

    // 0x1408e7c12: shr r8, 0x20
    r8 = t205;

    // 0x1408e7c16: shr r8, cl
    r8 = t206;

    // 0x1408e7c19: xor r8, rdi
    r8 = t207;

    // 0x1408e7c1c: imul r8, rsi
    r8 = t208;

    // 0x1408e7c20: xor r8, rdx
    r8 = t209;

    // 0x1408e7c2d: xor rsi, r8
    rsi = t210;

    // 0x1408e7c3a: mov r8, r11
    r8 = v7386;

    // 0x1408e7c3d: xor r8, rdi
    r8 = t211;

    // 0x1408e7c40: imul r8, rdi
    r8 = t212;

    // 0x1408e7c44: mov rcx, r8
    rcx = v8333;

    // 0x1408e7c47: shr rcx, 0x3c
    rcx = t213;

    // 0x1408e7c4b: mov r9, r8
    r9 = v8333;

    // 0x1408e7c4e: shr r9, 0x20
    r9 = t214;

    // 0x1408e7c52: shr r9, cl
    r9 = t215;

    // 0x1408e7c55: or rsi, rax
    rsi = t216;

    // 0x1408e7c58: xor r9, r8
    r9 = t217;

    // 0x1408e7c5b: imul r9, rdi
    r9 = t218;

    // 0x1408e7c5f: xor r9, rdx
    r9 = t219;

    // 0x1408e7c6c: xor rcx, r9
    rcx = t220;

    // 0x1408e7c6f: mov r8, rbx
    r8 = v7247;

    // 0x1408e7c7f: sub rax, r14
    rax = t221;

    // 0x1408e7c89: imul rax, rdi
    rax = v8407;

    // 0x1408e7c8d: or rcx, rsi
    rcx = t222;

    // 0x1408e7c96: sete r13b
    r13 = t223;

    // 0x1408e7c9a: and r13d, r8d
    r13 = t224;

    // 0x1408e7ca7: mov rdi, r11
    rdi = v7386;

    // 0x1408e7caa: xor rdi, rsi
    rdi = t225;

    // 0x1408e7cad: imul rdi, rsi
    rdi = t226;

    // 0x1408e7cb1: mov rcx, rdi
    rcx = v8462;

    // 0x1408e7cb4: shr rcx, 0x3c
    rcx = t227;

    // 0x1408e7cb8: mov r8, rdi
    r8 = v8462;

    // 0x1408e7cbb: shr r8, 0x20
    r8 = t228;

    // 0x1408e7cbf: shr r8, cl
    r8 = t229;

    // 0x1408e7cc2: xor r8, rdi
    r8 = t230;

    // 0x1408e7cc5: imul r8, rsi
    r8 = t231;

    // 0x1408e7cc9: xor r8, rdx
    r8 = t232;

    // 0x1408e7cd3: mov rcx, r8
    rcx = v8502;

    // 0x1408e7cd6: sub rcx, r14
    rcx = t233;

    // 0x1408e7cd9: sub rcx, rax
    rcx = t234;

    // 0x1408e7ce6: add rdx, rcx
    rdx = t235;

    // 0x1408e7cf7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t236;

    // 0x1408e7d09: mov r8, rsi
    r8 = v8552;

    // 0x1408e7d0c: xor r8, rdi
    r8 = t237;

    // 0x1408e7d0f: imul r8, rdi
    r8 = t238;

    // 0x1408e7d13: mov rcx, r8
    rcx = v8567;

    // 0x1408e7d16: shr rcx, 0x3c
    rcx = t239;

    // 0x1408e7d1a: mov r9, r8
    r9 = v8567;

    // 0x1408e7d1d: shr r9, 0x20
    r9 = t240;

    // 0x1408e7d21: shr r9, cl
    r9 = t241;

    // 0x1408e7d24: xor r9, r8
    r9 = t242;

    // 0x1408e7d31: mov r11, rsi
    r11 = v8552;

    // 0x1408e7d34: xor r11, r10
    r11 = t243;

    // 0x1408e7d37: imul r11, r10
    r11 = t244;

    // 0x1408e7d3b: mov rcx, r11
    rcx = v8614;

    // 0x1408e7d3e: shr rcx, 0x3c
    rcx = t245;

    // 0x1408e7d42: mov r8, r11
    r8 = v8614;

    // 0x1408e7d45: shr r8, 0x20
    r8 = t246;

    // 0x1408e7d49: shr r8, cl
    r8 = t247;

    // 0x1408e7d4c: imul r9, rdi
    r9 = t248;

    // 0x1408e7d50: xor r8, r11
    r8 = t249;

    // 0x1408e7d53: imul r8, r10
    r8 = t250;

    // 0x1408e7d57: xor r8, r9
    r8 = t251;

    // 0x1408e7d64: mov r10, rsi
    r10 = v8552;

    // 0x1408e7d67: xor r10, rdi
    r10 = t252;

    // 0x1408e7d6a: imul r10, rdi
    r10 = t253;

    // 0x1408e7d6e: mov rcx, r10
    rcx = v8676;

    // 0x1408e7d71: shr rcx, 0x3c
    rcx = t254;

    // 0x1408e7d75: mov r11, r10
    r11 = v8676;

    // 0x1408e7d78: shr r11, 0x20
    r11 = t255;

    // 0x1408e7d7c: shr r11, cl
    r11 = t256;

    // 0x1408e7d89: xor rcx, r8
    rcx = t257;

    // 0x1408e7d8c: xor r11, r10
    r11 = t258;

    // 0x1408e7d8f: imul r11, rdi
    r11 = t259;

    // 0x1408e7d93: xor r11, r9
    r11 = t260;

    // 0x1408e7da0: xor rdi, r11
    rdi = t261;

    // 0x1408e7da3: imul rdx, r13
    rdx = t262;

    // 0x1408e7db1: mov r10, r15
    r10 = v7306;

    // 0x1408e7db7: lea r8, [rax + rdx]
    r8 = t263;

    // 0x1408e7dbb: add r8, r14
    r8 = t264;

    // 0x1408e7dc8: sub r11, r8
    r11 = t265;

    // 0x1408e7dcf: imul r11, r12
    r11 = v8779;

    // 0x1408e7dda: or rdi, rcx
    rdi = t266;

    // 0x1408e7ddd: sete bl
    rbx = t267;

    // 0x1408e7de0: and bl, r10b
    rbx = t268;

    // 0x1408e7ded: mov r10, rsi
    r10 = v8552;

    // 0x1408e7df0: xor r10, rdi
    r10 = t269;

    // 0x1408e7df3: imul r10, rdi
    r10 = t270;

    // 0x1408e7df7: mov rcx, r10
    rcx = v8831;

    // 0x1408e7dfa: shr rcx, 0x3c
    rcx = t271;

    // 0x1408e7dfe: mov r15, r10
    r15 = v8831;

    // 0x1408e7e01: shr r15, 0x20
    r15 = t272;

    // 0x1408e7e05: shr r15, cl
    r15 = t273;

    // 0x1408e7e08: xor r15, r10
    r15 = t274;

    // 0x1408e7e0b: imul r15, rdi
    r15 = t275;

    // 0x1408e7e0f: xor r15, r9
    r15 = t276;

    // 0x1408e7e24: sete dil
    rdi = t277;

    // 0x1408e7e28: movzx ecx, bl
    rcx = t278;

    // 0x1408e7e2b: and edi, ecx
    rdi = t279;

    // 0x1408e7e2d: mov rbx, rdi
    rbx = v8897;

    // 0x1408e7e3a: xor rsi, rdi
    rsi = t280;

    // 0x1408e7e3d: imul rsi, rdi
    rsi = t281;

    // 0x1408e7e41: mov rcx, rsi
    rcx = v8915;

    // 0x1408e7e44: shr rcx, 0x3c
    rcx = t282;

    // 0x1408e7e48: mov r10, rsi
    r10 = v8915;

    // 0x1408e7e4b: shr r10, 0x20
    r10 = t283;

    // 0x1408e7e4f: shr r10, cl
    r10 = t284;

    // 0x1408e7e52: xor r10, rsi
    r10 = t285;

    // 0x1408e7e55: imul r10, rdi
    r10 = t286;

    // 0x1408e7e59: xor r10, r9
    r10 = t287;

    // 0x1408e7e63: mov rcx, r10
    rcx = v8955;

    // 0x1408e7e66: sub rcx, r14
    rcx = t288;

    // 0x1408e7e69: sub rcx, rax
    rcx = t289;

    // 0x1408e7e6c: sub rcx, rdx
    rcx = t290;

    // 0x1408e7e6f: sub rcx, r11
    rcx = t291;

    // 0x1408e7e7c: add rax, rcx
    rax = t292;

    // 0x1408e7e7f: add r8, qword ptr [rbp - 0x80]
    r8 = t293;

    // 0x1408e7e83: add r8, r11
    r8 = t294;

    // 0x1408e7e90: add rcx, r8
    rcx = t295;

    // 0x1408e7e93: imul rax, rbx
    rax = t296;

    // 0x1408e7e9e: add rcx, rax
    rcx = t297;

    // 0x1408e7eaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6063;

    // 0x1408e7eb6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6050;

    // 0x1408e7eba: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6292;

    // 0x1408e7ebe: sub rcx, rsi
    rcx = t298;

    // 0x1408e7ec1: add rcx, rax
    rcx = t299;

    // 0x1408e7ece: add rax, rcx
    rax = t300;

    // 0x1408e7ed1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8021;

    // 0x1408e7ed8: or rcx, qword ptr [rbp - 0x40]
    rcx = t301;

    // 0x1408e7ee0: imul rax, rcx
    rax = t302;

    // 0x1408e7ee4: add rsi, rax
    rsi = t303;

    // 0x1408e7ee7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6318;

    // 0x1408e7eeb: sub rdi, rsi
    rdi = t304;

    // 0x1408e7ef6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6398;

    // 0x1408e7efd: imul rdi, qword ptr [rbp - 8]
    rdi = v9152;

    // 0x1408e7f02: add rax, rdi
    rax = t305;

    // 0x1408e7f05: sub rdx, rsi
    rdx = t306;

    // 0x1408e7f08: sub rdx, rdi
    rdx = t307;

    // 0x1408e7f0b: add rdi, rsi
    rdi = t308;

    // 0x1408e7f0e: neg rax
    rax = t309;

    // 0x1408e7f11: mov rcx, rax
    rcx = v9222;

    // 0x1408e7f14: imul rcx, r13
    rcx = t310;

    // 0x1408e7f18: sub rdx, rcx
    rdx = t311;

    // 0x1408e7f1b: sub rax, rcx
    rax = t312;

    // 0x1408e7f1e: add rdi, rcx
    rdi = t313;

    // 0x1408e7f21: imul rdx, r12
    rdx = v9236;

    // 0x1408e7f25: sub rax, rdx
    rax = t314;

    // 0x1408e7f28: add rdi, rdx
    rdi = t315;

    // 0x1408e7f2b: imul rax, rbx
    rax = t316;

    // 0x1408e7f2f: add rdi, rax
    rdi = t317;

    // 0x1408e7f36: mov rax, qword ptr [rbp - 0x78]
    rax = v6359;

    // 0x1408e7f3a: mov ecx, eax
    rcx = t318;

    // 0x1408e7f3c: mov r15, qword ptr [rbp - 0x20]
    r15 = v6331;

    // 0x1408e7f40: and ecx, r15d
    rcx = t319;

    // 0x1408e7f43: add ecx, ecx
    rcx = t320;

    // 0x1408e7f45: lea r9d, [rax + r15]
    r9 = t321;

    // 0x1408e7f49: mov rdx, rax
    rdx = v9303;

    // 0x1408e7f4c: mov eax, r9d
    rax = t321;

    // 0x1408e7f4f: sub r9d, ecx
    r9 = t322;

    // 0x1408e7f52: mov rcx, rdx
    rcx = v9330;

    // 0x1408e7f55: shr rcx, 0x1a
    rcx = t323;

    // 0x1408e7f59: mov rsi, r15
    rsi = v9308;

    // 0x1408e7f5c: shr rsi, 0x1a
    rsi = t324;

    // 0x1408e7f60: and ecx, esi
    rcx = t325;

    // 0x1408e7f68: mov esi, r15d
    rsi = t326;

    // 0x1408e7f6b: and esi, r10d
    rsi = t327;

    // 0x1408e7f6e: and eax, r10d
    rax = t328;

    // 0x1408e7f71: and r9d, r10d
    r9 = t329;

    // 0x1408e7f74: mov r8, rdx
    r8 = v9330;

    // 0x1408e7f77: shr r8, 0x1b
    r8 = t330;

    // 0x1408e7f7b: mov r13, r15
    r13 = v9308;

    // 0x1408e7f7e: shr r13, 0x1b
    r13 = t331;

    // 0x1408e7f82: lea edi, [r8 + r13]
    rdi = t332;

    // 0x1408e7f86: and r13d, r10d
    r13 = t333;

    // 0x1408e7f8d: seta bl
    rbx = t334;

    // 0x1408e7f95: seta sil
    rsi = t335;

    // 0x1408e7f99: add edi, ebx
    rdi = t336;

    // 0x1408e7f9b: mov r11d, edi
    r11 = t336;

    // 0x1408e7f9e: sub edi, ecx
    rdi = t337;

    // 0x1408e7fa0: sub edi, esi
    rdi = t338;

    // 0x1408e7fa2: mov r14d, edi
    r14 = t338;

    // 0x1408e7fa5: shl rdi, 0x1b
    rdi = t339;

    // 0x1408e7fa9: or r9, rdi
    r9 = t340;

    // 0x1408e7fac: mov rax, rdx
    rax = v9330;

    // 0x1408e7faf: shr rdx, 0x35
    rdx = t341;

    // 0x1408e7fb3: mov rdi, r15
    rdi = v9308;

    // 0x1408e7fb6: shr rdi, 0x35
    rdi = t342;

    // 0x1408e7fba: and edx, edi
    rdx = t343;

    // 0x1408e7fbc: and r11d, r10d
    r11 = t344;

    // 0x1408e7fbf: and r14d, r10d
    r14 = t345;

    // 0x1408e7fc2: mov rdi, rax
    rdi = v9506;

    // 0x1408e7fc5: shr rdi, 0x36
    rdi = t346;

    // 0x1408e7fc9: mov r12, r15
    r12 = v9308;

    // 0x1408e7fcc: shr r12, 0x36
    r12 = t347;

    // 0x1408e7fd5: seta al
    rax = t348;

    // 0x1408e7fd8: add r8d, ebx
    r8 = t349;

    // 0x1408e7fe5: sete r13b
    r13 = t350;

    // 0x1408e7fe9: and r13d, ebx
    r13 = t351;

    // 0x1408e7fec: or r13d, eax
    r13 = t352;

    // 0x1408e7ff4: seta al
    rax = t353;

    // 0x1408e7ff7: add ecx, esi
    rcx = t354;

    // 0x1408e7ff9: neg ecx
    rcx = t355;

    // 0x1408e8003: sete bl
    rbx = t356;

    // 0x1408e8006: and ebx, esi
    rbx = t357;

    // 0x1408e8008: or ebx, eax
    rbx = t358;

    // 0x1408e800a: add ebx, edx
    rbx = t359;

    // 0x1408e800c: add r12d, edi
    r12 = t360;

    // 0x1408e800f: add r12d, r13d
    r12 = t361;

    // 0x1408e8012: sub r12d, ebx
    r12 = t362;

    // 0x1408e8015: shl r12, 0x36
    r12 = t363;

    // 0x1408e8023: and r9, rax
    r9 = t364;

    // 0x1408e8026: or r9, r12
    r9 = t365;

    // 0x1408e8033: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6063;

    // 0x1408e8047: xor rdx, qword ptr [rbp - 0x78]
    rdx = t366;

    // 0x1408e8055: imul rax, rdx
    rax = t367;

    // 0x1408e8063: imul rcx, rdx
    rcx = t368;

    // 0x1408e8067: add rcx, qword ptr [rbp - 0x18]
    rcx = t369;

    // 0x1408e806b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7690;

    // 0x1408e806f: or rdi, qword ptr [rbp - 8]
    rdi = t370;

    // 0x1408e8073: or rdi, qword ptr [rbp - 0x98]
    rdi = t371;

    // 0x1408e807a: or rdi, qword ptr [rbp - 0x30]
    rdi = t372;

    // 0x1408e807e: or rdi, qword ptr [rbp - 0x90]
    rdi = t373;

    // 0x1408e8085: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8904;

    // 0x1408e808c: or rdi, rdx
    rdi = t374;

    // 0x1408e8093: imul rcx, rdi
    rcx = t375;

    // 0x1408e8097: add rcx, rax
    rcx = t376;

    // 0x1408e80a7: or rsi, rdx
    rsi = v9828;

    // 0x1408e80ae: mov rax, qword ptr [rbp - 0x28]
    rax = v6305;

    // 0x1408e80b2: sub rax, r9
    rax = t377;

    // 0x1408e80b5: imul rax, rsi
    rax = t378;

    // 0x1408e80b9: add rax, r9
    rax = t379;

    // 0x1408e80c0: sub r15, r9
    r15 = t380;

    // 0x1408e80c3: imul r15, rsi
    r15 = t381;

    // 0x1408e80c7: add r15, r9
    r15 = t382;

    // 0x1408e80ce: mov r14, qword ptr [rbp - 0x10]
    r14 = v6398;

    // 0x1408e80d5: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6372;

    // 0x1408e80dc: or edx, r12d
    rdx = t383;

    // 0x1408e80df: lea eax, [r14 + r12]
    rax = t384;

    // 0x1408e80e3: mov edi, eax
    rdi = t384;

    // 0x1408e80e7: mov r8d, r12d
    r8 = t385;

    // 0x1408e80ea: and r8d, r10d
    r8 = t386;

    // 0x1408e80ed: and edi, r10d
    rdi = t387;

    // 0x1408e80f3: mov r11, r14
    r11 = v9962;

    // 0x1408e80fa: mov rsi, r12
    rsi = v9966;

    // 0x1408e80fd: shr rsi, 0x1b
    rsi = t388;

    // 0x1408e8101: mov ebx, esi
    rbx = t389;

    // 0x1408e8103: and ebx, r10d
    rbx = t390;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    r9 = t391;

    // 0x1408e810a: or esi, r11d
    rsi = t392;

    // 0x1408e811a: seta r8b
    r8 = t393;

    // 0x1408e811e: add r9d, edx
    r9 = t391;

    // 0x1408e8121: mov r13d, r9d
    r13 = t391;

    // 0x1408e8124: and r13d, r10d
    r13 = t394;

    // 0x1408e812a: sub r9d, r8d
    r9 = t395;

    // 0x1408e812d: and r10d, r9d
    r10 = t396;

    // 0x1408e8130: shl r9, 0x1b
    r9 = t397;

    // 0x1408e8134: or rax, r9
    rax = v10132;

    // 0x1408e813f: shr r12, 0x36
    r12 = t398;

    // 0x1408e8146: or edi, r12d
    rdi = t399;

    // 0x1408e8153: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6535;

    // 0x1408e815a: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6697;

    // 0x1408e8161: mov r14, qword ptr [rbp - 0xd0]
    r14 = v7312;

    // 0x1408e8185: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5686;

    // 0x1408e818c: mov r10, qword ptr [rbp - 0x38]
    r10 = v9058;

    // 0x1408e8193: mov r10, qword ptr [rbp - 0x58]
    r10 = v9284;

    // 0x1408e819b: mov r10, qword ptr [rbp - 0x28]
    r10 = v9912;

    // 0x1408e81a7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9943;

    // 0x1408e81b2: seta dl
    rdx = t400;

    // 0x1408e81b5: add esi, r8d
    rsi = t401;

    // 0x1408e81b8: neg esi
    rsi = t402;

    // 0x1408e81c2: sete cl
    rcx = t403;

    // 0x1408e81c5: and ecx, r8d
    rcx = t404;

    // 0x1408e81c8: or ecx, edx
    rcx = t405;

    // 0x1408e81ca: add ecx, edi
    rcx = t406;

    // 0x1408e81cc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10146;

    // 0x1408e81d0: add edx, r12d
    rdx = t407;

    // 0x1408e81d3: add edx, ebx
    rdx = t407;

    // 0x1408e81d5: sub edx, ecx
    rdx = t408;

    // 0x1408e81e1: and rax, rcx
    rax = t409;

    // 0x1408e81e4: shl rdx, 0x36
    rdx = t410;

    // 0x1408e81e8: or rax, rdx
    rax = t411;

    // 0x1408e81eb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6344;

    // 0x1408e81f2: sub rcx, rax
    rcx = t412;

    // 0x1408e81f5: imul rcx, qword ptr [rbp - 0x60]
    rcx = t413;

    // 0x1408e81fa: add rcx, rax
    rcx = t414;

    // 0x1408e8212: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6357;

    // 0x1408e821a: mov r8, qword ptr [rbp - 0x70]
    r8 = v7690;

    // 0x1408e821e: mov rsi, r8
    rsi = v10488;

    // 0x1408e8237: add r12, rcx
    r12 = v10484;

    // 0x1408e8246: add r10, rsi
    r10 = v10512;

    // 0x1408e8249: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6987;

    // 0x1408e8250: add r11, r10
    r11 = v10539;

    // 0x1408e8253: imul r11, qword ptr [rbp - 0x30]
    r11 = t415;

    // 0x1408e8258: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7573;

    // 0x1408e825f: mov rax, qword ptr [rbp - 0xc8]
    rax = v8502;

    // 0x1408e8266: sub rax, rsi
    rax = t416;

    // 0x1408e8273: add rcx, rax
    rcx = t417;

    // 0x1408e8276: mov r9, rcx
    r9 = v10567;

    // 0x1408e8283: mov rdx, r8
    rdx = v10488;

    // 0x1408e8286: imul rdi, r8
    rdi = t418;

    // 0x1408e8294: add rax, rdi
    rax = t419;

    // 0x1408e8297: imul rax, qword ptr [rbp - 0x40]
    rax = v10587;

    // 0x1408e82a0: sub rdi, rax
    rdi = t420;

    // 0x1408e82ad: add rax, rdi
    rax = t421;

    // 0x1408e82b0: imul rax, qword ptr [rbp - 0xa0]
    rax = t422;

    // 0x1408e82b8: mov r8, rax
    r8 = v10628;

    // 0x1408e82c9: mov rax, qword ptr [rbp - 0x80]
    rax = v6279;

    // 0x1408e82cd: sub rcx, rax
    rcx = t423;

    // 0x1408e82d0: imul rcx, rdx
    rcx = t424;

    // 0x1408e82d4: add rcx, rax
    rcx = t425;

    // 0x1408e82e1: sub rdx, rcx
    rdx = t426;

    // 0x1408e82e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v8444;

    // 0x1408e82eb: imul rdx, r15
    rdx = t427;

    // 0x1408e82ef: imul r9, r15
    r9 = t428;

    // 0x1408e82f3: mov r13, r9
    r13 = v10685;

    // 0x1408e82fa: sub rdi, r8
    rdi = t429;

    // 0x1408e8307: add r14, rdi
    r14 = t430;

    // 0x1408e830a: mov rax, qword ptr [rbp - 8]
    rax = v8415;

    // 0x1408e830e: imul r14, rax
    r14 = v10712;

    // 0x1408e8312: sub rdi, r14
    rdi = t431;

    // 0x1408e831f: add rbx, rdi
    rbx = t432;

    // 0x1408e8322: imul rbx, r15
    rbx = t433;

    // 0x1408e8326: or r15, rax
    r15 = t434;

    // 0x1408e8329: add r10, qword ptr [rbp - 0xf8]
    r10 = v7208;

    // 0x1408e8330: sub r10, r11
    r10 = t435;

    // 0x1408e8333: imul r10, r15
    r10 = t436;

    // 0x1408e8337: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6385;

    // 0x1408e833e: mov rax, qword ptr [rbp - 0x108]
    rax = v6411;

    // 0x1408e8345: sub rax, r8
    rax = t437;

    // 0x1408e8348: mov r9, qword ptr [rbp - 0x98]
    r9 = v8787;

    // 0x1408e834f: imul rax, r9
    rax = v10779;

    // 0x1408e8353: lea r15, [rax + r8]
    r15 = t438;

    // 0x1408e8365: imul r8, r15
    r8 = t439;

    // 0x1408e8369: sub r8, rax
    r8 = t440;

    // 0x1408e836c: add rdx, rcx
    rdx = t441;

    // 0x1408e836f: mov rax, qword ptr [rbp - 0xc0]
    rax = v8955;

    // 0x1408e8376: sub rax, rsi
    rax = t442;

    // 0x1408e8379: sub rax, r13
    rax = t443;

    // 0x1408e8386: add r13, rax
    r13 = t444;

    // 0x1408e8389: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8904;

    // 0x1408e8390: imul r8, rcx
    r8 = t445;

    // 0x1408e839e: sub rsi, rdx
    rsi = t446;

    // 0x1408e83a1: imul rsi, rcx
    rsi = t447;

    // 0x1408e83a5: imul r13, rcx
    r13 = t448;

    // 0x1408e83a9: sub rdi, rbx
    rdi = t449;

    // 0x1408e83b6: add r15, rdi
    r15 = t450;

    // 0x1408e83b9: mov rax, r9
    rax = v10787;

    // 0x1408e83bc: imul r15, r9
    r15 = v10890;

    // 0x1408e83c0: sub rdi, r15
    rdi = t451;

    // 0x1408e83cd: add rdi, r9
    rdi = t452;

    // 0x1408e83d0: imul rdi, rcx
    rdi = t453;

    // 0x1408e83d4: or rcx, rax
    rcx = t454;

    // 0x1408e83e6: add rax, qword ptr [rbp - 0x10]
    rax = v10512;

    // 0x1408e83ea: add r12, r11
    r12 = v10549;

    // 0x1408e83ed: sub rax, r11
    rax = t455;

    // 0x1408e83f0: add r12, r10
    r12 = t456;

    // 0x1408e83f3: sub rax, r10
    rax = t457;

    // 0x1408e83f6: imul rax, rcx
    rax = t458;

    // 0x1408e83fa: add rax, r12
    rax = t459;

    // 0x1408e83fd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5686;

    // 0x1408e8415: add rax, qword ptr [rbp - 0x110]
    rax = t460;

    // 0x1408e8426: mov r12, qword ptr [rbp - 0x68]
    r12 = v6050;

    // 0x1408e843b: mov r10, qword ptr [rbp - 0x18]
    r10 = v9830;

    // 0x1408e843f: imul rax, r10
    rax = t461;

    // 0x1408e8443: add r9, rax
    r9 = t462;

    // 0x1408e845b: mov r9, qword ptr [rbp - 0x78]
    r9 = v6359;

    // 0x1408e845f: sub r9, rax
    r9 = t463;

    // 0x1408e846c: add rcx, r9
    rcx = t464;

    // 0x1408e846f: imul rcx, r10
    rcx = t465;

    // 0x1408e8480: add r9, rcx
    r9 = t466;

    // 0x1408e848a: add r8, qword ptr [rbp - 8]
    r8 = t467;

    // 0x1408e849f: add rax, rdx
    rax = t468;

    // 0x1408e84a2: add rax, rsi
    rax = t469;

    // 0x1408e84ac: mov rax, qword ptr [rbp - 0xa8]
    rax = v7573;

    // 0x1408e84b3: add rax, qword ptr [rbp - 0x80]
    rax = t470;

    // 0x1408e84b7: add rax, qword ptr [rbp - 0x40]
    rax = t471;

    // 0x1408e84bb: mov rcx, rax
    rcx = v11177;

    // 0x1408e84c8: add rax, rcx
    rax = t472;

    // 0x1408e84cb: add rax, r13
    rax = t473;

    // 0x1408e84d5: mov rax, qword ptr [rbp - 0x70]
    rax = v7690;

    // 0x1408e84e3: imul rax, rcx
    rax = t474;

    // 0x1408e84e7: add rax, r12
    rax = t475;

    // 0x1408e84ea: add rax, qword ptr [rbp - 0x28]
    rax = t476;

    // 0x1408e84ee: add rax, qword ptr [rbp - 0x20]
    rax = t477;

    // 0x1408e84f2: add rax, r14
    rax = t478;

    // 0x1408e84f5: add rax, rbx
    rax = t479;

    // 0x1408e84f8: add rax, r15
    rax = t480;

    // 0x1408e84fb: add rax, rdi
    rax = t481;

    // 0x1408e8508: add rcx, rax
    rcx = t482;

    // 0x1408e850b: add rcx, qword ptr [rbp - 0x38]
    rcx = t483;

    // 0x1408e850f: mov r12, r11
    r12 = v10991;

    // 0x1408e8519: pop rbp
    rbp = v6021;

    // 0x140487e52: mov rsp, r12
    rsp = v11298;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10283;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10296;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9852;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10320;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10459;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10983;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11038;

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
    rbx = v11100;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11119;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11332;

    // 0x14014ff7b: mov rax, rcx
    rax = v11326;

    // 0x14014ff88: mov r10, rsi
    r10 = v11460;

    // 0x14014ff8b: imul r10, r8
    r10 = t484;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11468;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t485;

    // 0x14014ff96: mov rcx, r10
    rcx = v11468;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t486;

    // 0x14014ff9d: shr rbx, cl
    rbx = t487;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11382;

    // 0x14014ffa3: xor rbx, r10
    rbx = t488;

    // 0x14014ffa6: imul rbx, r8
    rbx = t489;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t490;

    // 0x14014ffad: shl rax, 0x30
    rax = t491;

    // 0x14014ffb1: or rax, r9
    rax = t492;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t493;

    // 0x14014ffc9: neg rcx
    rcx = t494;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t495;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t496;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t497;

    // 0x14014fff8: imul rdx, rbx
    rdx = t498;

    // 0x140150003: sub r9, rdx
    r9 = t499;

    // 0x140150006: mov rdx, rax
    rdx = v11524;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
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
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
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
    *(uint8_t*)0x7fff001fee97 = t514;
    *(uint8_t*)0x7fff001fee96 = t515;
    *(uint8_t*)0x7fff001fee95 = t516;
    *(uint8_t*)0x7fff001fee94 = t517;
    *(uint8_t*)0x7fff001fee93 = t518;
    *(uint8_t*)0x7fff001fee92 = t519;
    *(uint8_t*)0x7fff001fee91 = t520;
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
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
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
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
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
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t542;
    *(uint8_t*)0x7fff001fef3e = t543;
    *(uint8_t*)0x7fff001fef3d = t544;
    *(uint8_t*)0x7fff001fef3c = t545;
    *(uint8_t*)0x7fff001fef3b = t546;
    *(uint8_t*)0x7fff001fef3a = t547;
    *(uint8_t*)0x7fff001fef39 = t548;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t549;
    *(uint8_t*)0x7fff001fef46 = t550;
    *(uint8_t*)0x7fff001fef45 = t551;
    *(uint8_t*)0x7fff001fef44 = t552;
    *(uint8_t*)0x7fff001fef43 = t553;
    *(uint8_t*)0x7fff001fef42 = t554;
    *(uint8_t*)0x7fff001fef41 = t555;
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
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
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
    *(uint8_t*)0x7fff001fef97 = t563;
    *(uint8_t*)0x7fff001fef96 = t564;
    *(uint8_t*)0x7fff001fef95 = t565;
    *(uint8_t*)0x7fff001fef94 = t566;
    *(uint8_t*)0x7fff001fef93 = t567;
    *(uint8_t*)0x7fff001fef92 = t568;
    *(uint8_t*)0x7fff001fef91 = t569;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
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
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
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

    // 0x1403dadf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141750817: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141750828: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d78479: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d784b0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2e1554847a06f168;

    // 0x140d784ba: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x140d784ec: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xeedd179129f1d68a;

    // 0x140d784f5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x140d785f7: cmp rdi, r9
    *(bytes<0>*)<sym> = v2987;

    // 0x140d785fe: cmp r10, r9
    *(bytes<0>*)<sym> = v3166;

    // 0x140d7861c: cmp r8, rbx
    *(bytes<0>*)<sym> = v3184;

    // 0x140d78625: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d78649: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3324;

    // 0x140d78670: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x13e591fc92c9567b;

    // 0x140d78677: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3398;

    // 0x140d78687: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x13e591fc92c9567c;

    // 0x140d7868f: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140d78778: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6ac753982f855d37;

    // 0x140d78789: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3714;

    // 0x140d78879: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc901b4ae0f53a93;

    // 0x140d7888d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x140d788a3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4056;

    // 0x140d788aa: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4069;

    // 0x140d788de: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t584;
    *(uint8_t*)0x7fff001feda6 = t585;
    *(uint8_t*)0x7fff001feda5 = t586;
    *(uint8_t*)0x7fff001feda4 = t587;
    *(uint8_t*)0x7fff001feda3 = t588;
    *(uint8_t*)0x7fff001feda2 = t589;
    *(uint8_t*)0x7fff001feda1 = t590;
    *(uint64_t*)0x7fff001feda0 = v4119;

    // 0x140d78914: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4176;

    // 0x140d7891c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v4189;

    // 0x140d78924: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t598;
    *(uint8_t*)0x7fff001fedb6 = t599;
    *(uint8_t*)0x7fff001fedb5 = t600;
    *(uint8_t*)0x7fff001fedb4 = t601;
    *(uint8_t*)0x7fff001fedb3 = t602;
    *(uint8_t*)0x7fff001fedb2 = t603;
    *(uint8_t*)0x7fff001fedb1 = t604;
    *(uint64_t*)0x7fff001fedb0 = v4202;

    // 0x140d7892f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4215;

    // 0x140d7893d: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed90 = v3373;

    // 0x140d78a3a: cmp r9, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x140d78a45: and ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x140d78a4a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v4541;

    // 0x140d78b00: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4754;

    // 0x140d78b5c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1455444f21dca7d1;

    // 0x140d78bae: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4962;

    // 0x140d78bcf: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4799;

    // 0x140d78c02: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2824;

    // 0x140d78c0f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5104;

    // 0x140d78c35: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5140;

    // 0x140d78d19: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5056;

    // 0x140d78d78: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t614;
    *(uint8_t*)0x7fff001fee26 = t615;
    *(uint8_t*)0x7fff001fee25 = t616;
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint8_t*)0x7fff001fee23 = t618;
    *(uint8_t*)0x7fff001fee22 = t619;
    *(uint8_t*)0x7fff001fee21 = t620;
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x140d78d80: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t614;
    *(uint8_t*)0x7fff001fee46 = t615;
    *(uint8_t*)0x7fff001fee45 = t616;
    *(uint8_t*)0x7fff001fee44 = t617;
    *(uint8_t*)0x7fff001fee43 = t618;
    *(uint8_t*)0x7fff001fee42 = t619;
    *(uint8_t*)0x7fff001fee41 = t620;
    *(uint64_t*)0x7fff001fee40 = v5537;

    // 0x140d78d83: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v5519;

    // 0x140d78de7: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5678;

    // 0x140d78df6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v5699;

    // 0x140d78e37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5776;

    // 0x140d78e66: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5825;

    // 0x1408e74b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t635;
    *(uint8_t*)0x7fff001fee36 = t636;
    *(uint8_t*)0x7fff001fee35 = t637;
    *(uint8_t*)0x7fff001fee34 = t638;
    *(uint8_t*)0x7fff001fee33 = t639;
    *(uint8_t*)0x7fff001fee32 = t640;
    *(uint8_t*)0x7fff001fee31 = t641;
    *(uint64_t*)0x7fff001fee30 = v6021;

    // 0x1408e74d0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v6050;

    // 0x1408e74e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2f07d708e8d0fbe9;

    // 0x1408e74f9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2f07d708e8d0fbea;

    // 0x1408e7547: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t642;
    *(uint8_t*)0x7fff001fed26 = t643;
    *(uint8_t*)0x7fff001fed25 = t644;
    *(uint8_t*)0x7fff001fed24 = t645;
    *(uint8_t*)0x7fff001fed23 = t646;
    *(uint8_t*)0x7fff001fed22 = t647;
    *(uint8_t*)0x7fff001fed21 = t648;
    *(uint64_t*)0x7fff001fed20 = v6149;

    // 0x1408e7572: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6098;

    // 0x1408e7582: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x7fde63c7bab70924;

    // 0x1408e758c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6229;

    // 0x1408e75b4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t649;
    *(uint8_t*)0x7fff001fedb6 = t650;
    *(uint8_t*)0x7fff001fedb5 = t651;
    *(uint8_t*)0x7fff001fedb4 = t652;
    *(uint8_t*)0x7fff001fedb3 = t653;
    *(uint8_t*)0x7fff001fedb2 = t654;
    *(uint8_t*)0x7fff001fedb1 = t655;
    *(uint64_t*)0x7fff001fedb0 = v6279;

    // 0x1408e75bd: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t656;
    *(uint8_t*)0x7fff001fedde = t657;
    *(uint8_t*)0x7fff001feddd = t658;
    *(uint8_t*)0x7fff001feddc = t659;
    *(uint8_t*)0x7fff001feddb = t660;
    *(uint8_t*)0x7fff001fedda = t661;
    *(uint8_t*)0x7fff001fedd9 = t662;
    *(uint64_t*)0x7fff001fedd8 = v6292;

    // 0x1408e75c6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t663;
    *(uint8_t*)0x7fff001fee0e = t664;
    *(uint8_t*)0x7fff001fee0d = t665;
    *(uint8_t*)0x7fff001fee0c = t666;
    *(uint8_t*)0x7fff001fee0b = t667;
    *(uint8_t*)0x7fff001fee0a = t668;
    *(uint8_t*)0x7fff001fee09 = t669;
    *(uint64_t*)0x7fff001fee08 = v6305;

    // 0x1408e75cf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v6318;

    // 0x1408e75db: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t677;
    *(uint8_t*)0x7fff001fee16 = t678;
    *(uint8_t*)0x7fff001fee15 = t679;
    *(uint8_t*)0x7fff001fee14 = t680;
    *(uint8_t*)0x7fff001fee13 = t681;
    *(uint8_t*)0x7fff001fee12 = t682;
    *(uint8_t*)0x7fff001fee11 = t683;
    *(uint64_t*)0x7fff001fee10 = v6331;

    // 0x1408e75e7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t684;
    *(uint8_t*)0x7fff001fed36 = t685;
    *(uint8_t*)0x7fff001fed35 = t686;
    *(uint8_t*)0x7fff001fed34 = t687;
    *(uint8_t*)0x7fff001fed33 = t688;
    *(uint8_t*)0x7fff001fed32 = t689;
    *(uint8_t*)0x7fff001fed31 = t690;
    *(uint64_t*)0x7fff001fed30 = v6344;

    // 0x1408e75fe: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v6359;

    // 0x1408e760a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t698;
    *(uint8_t*)0x7fff001fed4e = t699;
    *(uint8_t*)0x7fff001fed4d = t700;
    *(uint8_t*)0x7fff001fed4c = t701;
    *(uint8_t*)0x7fff001fed4b = t702;
    *(uint8_t*)0x7fff001fed4a = t703;
    *(uint8_t*)0x7fff001fed49 = t704;
    *(uint64_t*)0x7fff001fed48 = v6372;

    // 0x1408e7619: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t705;
    *(uint8_t*)0x7fff001fed7e = t706;
    *(uint8_t*)0x7fff001fed7d = t707;
    *(uint8_t*)0x7fff001fed7c = t708;
    *(uint8_t*)0x7fff001fed7b = t709;
    *(uint8_t*)0x7fff001fed7a = t710;
    *(uint8_t*)0x7fff001fed79 = t711;
    *(uint64_t*)0x7fff001fed78 = v6385;

    // 0x1408e7624: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6398;

    // 0x1408e762c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6411;

    // 0x1408e7646: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b599b93ec989ce4;

    // 0x1408e764f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6453;

    // 0x1408e7663: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xeb;
    *(uint8_t*)0x7fff001fedee = 0x3f;
    *(uint8_t*)0x7fff001feded = 0xaa;
    *(uint8_t*)0x7fff001fedec = 0x14;
    *(uint8_t*)0x7fff001fedeb = 0xd7;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v6063;

    // 0x1408e768e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xba;
    *(uint8_t*)0x7fff001fed46 = 0x2;
    *(uint8_t*)0x7fff001fed45 = 0x7b;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x86;
    *(uint8_t*)0x7fff001fed42 = 0xc2;
    *(uint8_t*)0x7fff001fed41 = 0x93;
    *(uint64_t*)0x7fff001fed40 = v6535;

    // 0x1408e76b0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6357;

    // 0x1408e7714: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0x4;
    *(uint8_t*)0x7fff001fed54 = 0x44;
    *(uint8_t*)0x7fff001fed53 = 0x79;
    *(uint8_t*)0x7fff001fed52 = 0x5d;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v6697;

    // 0x1408e7728: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v5686;

    // 0x1408e7777: cmp r13, r14
    *(bytes<0>*)<sym> = v6638;

    // 0x1408e7797: cmp rdi, r14
    *(bytes<0>*)<sym> = v6734;

    // 0x1408e77b0: cmp r9, r12
    *(bytes<0>*)<sym> = v6750;

    // 0x1408e77c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e786a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7873: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7885: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x1;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0x5d;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v7208;

    // 0x1408e788f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0x3f;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0xdf;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v6987;

    // 0x1408e78d7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v7312;

    // 0x1408e79bb: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t712;
    *(uint8_t*)0x7fff001fed8e = t713;
    *(uint8_t*)0x7fff001fed8d = t714;
    *(uint8_t*)0x7fff001fed8c = t715;
    *(uint8_t*)0x7fff001fed8b = t716;
    *(uint8_t*)0x7fff001fed8a = t717;
    *(uint8_t*)0x7fff001fed89 = t718;
    *(uint64_t*)0x7fff001fed88 = v7573;

    // 0x1408e7a11: cmp r9, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x1408e7a1c: and ecx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x1408e7a21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t721;
    *(uint8_t*)0x7fff001fedc6 = t722;
    *(uint8_t*)0x7fff001fedc5 = t723;
    *(uint8_t*)0x7fff001fedc4 = t724;
    *(uint8_t*)0x7fff001fedc3 = t725;
    *(uint8_t*)0x7fff001fedc2 = t726;
    *(uint8_t*)0x7fff001fedc1 = t727;
    *(uint64_t*)0x7fff001fedc0 = v7690;

    // 0x1408e7b16: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7977;

    // 0x1408e7b36: and ecx, r9d
    *(bytes<0>*)<sym> = t728;

    // 0x1408e7b3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t729;
    *(uint8_t*)0x7fff001fed96 = t730;
    *(uint8_t*)0x7fff001fed95 = t731;
    *(uint8_t*)0x7fff001fed94 = t732;
    *(uint8_t*)0x7fff001fed93 = t733;
    *(uint8_t*)0x7fff001fed92 = t734;
    *(uint8_t*)0x7fff001fed91 = t735;
    *(uint64_t*)0x7fff001fed90 = v8021;

    // 0x1408e7c85: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8415;

    // 0x1408e7c9a: and r13d, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1408e7ccc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t737;
    *(uint8_t*)0x7fff001fed6e = t738;
    *(uint8_t*)0x7fff001fed6d = t739;
    *(uint8_t*)0x7fff001fed6c = t740;
    *(uint8_t*)0x7fff001fed6b = t741;
    *(uint8_t*)0x7fff001fed6a = t742;
    *(uint8_t*)0x7fff001fed69 = t743;
    *(uint64_t*)0x7fff001fed68 = v8502;

    // 0x1408e7da7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t744;
    *(uint8_t*)0x7fff001feda6 = t745;
    *(uint8_t*)0x7fff001feda5 = t746;
    *(uint8_t*)0x7fff001feda4 = t747;
    *(uint8_t*)0x7fff001feda3 = t748;
    *(uint8_t*)0x7fff001feda2 = t749;
    *(uint8_t*)0x7fff001feda1 = t750;
    *(uint64_t*)0x7fff001feda0 = v8444;

    // 0x1408e7dd3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8787;

    // 0x1408e7e1c: cmp r15, rcx
    *(bytes<0>*)<sym> = t751;

    // 0x1408e7e28: movzx ecx, bl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x1408e7e2b: and edi, ecx
    *(bytes<0>*)<sym> = t754;

    // 0x1408e7e5c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t755;
    *(uint8_t*)0x7fff001fed76 = t756;
    *(uint8_t*)0x7fff001fed75 = t757;
    *(uint8_t*)0x7fff001fed74 = t758;
    *(uint8_t*)0x7fff001fed73 = t759;
    *(uint8_t*)0x7fff001fed72 = t760;
    *(uint8_t*)0x7fff001fed71 = t761;
    *(uint64_t*)0x7fff001fed70 = v8955;

    // 0x1408e7e97: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t762;
    *(uint8_t*)0x7fff001fedae = t763;
    *(uint8_t*)0x7fff001fedad = t764;
    *(uint8_t*)0x7fff001fedac = t765;
    *(uint8_t*)0x7fff001fedab = t766;
    *(uint8_t*)0x7fff001fedaa = t767;
    *(uint8_t*)0x7fff001feda9 = t768;
    *(uint64_t*)0x7fff001feda8 = v8904;

    // 0x1408e7ea1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t769;
    *(uint8_t*)0x7fff001fedfe = t770;
    *(uint8_t*)0x7fff001fedfd = t771;
    *(uint8_t*)0x7fff001fedfc = t772;
    *(uint8_t*)0x7fff001fedfb = t773;
    *(uint8_t*)0x7fff001fedfa = t774;
    *(uint8_t*)0x7fff001fedf9 = t775;
    *(uint64_t*)0x7fff001fedf8 = v9058;

    // 0x1408e7edc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t776;
    *(uint8_t*)0x7fff001fee06 = t777;
    *(uint8_t*)0x7fff001fee05 = t778;
    *(uint8_t*)0x7fff001fee04 = t779;
    *(uint8_t*)0x7fff001fee03 = t780;
    *(uint8_t*)0x7fff001fee02 = t781;
    *(uint8_t*)0x7fff001fee01 = t782;
    *(uint64_t*)0x7fff001fee00 = v9120;

    // 0x1408e7f32: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t783;
    *(uint8_t*)0x7fff001fedde = t784;
    *(uint8_t*)0x7fff001feddd = t785;
    *(uint8_t*)0x7fff001feddc = t786;
    *(uint8_t*)0x7fff001feddb = t787;
    *(uint8_t*)0x7fff001fedda = t788;
    *(uint8_t*)0x7fff001fedd9 = t789;
    *(uint64_t*)0x7fff001fedd8 = v9284;

    // 0x1408e7f3a: mov ecx, eax
    *(bytes<0>*)<sym> = t790;

    // 0x1408e7f40: and ecx, r15d
    *(bytes<0>*)<sym> = t791;

    // 0x1408e7f43: add ecx, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x1408e7f45: lea r9d, [rax + r15]
    *(bytes<0>*)<sym> = t793;

    // 0x1408e7f4f: sub r9d, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x1408e7f60: and ecx, esi
    *(bytes<0>*)<sym> = t795;

    // 0x1408e7f68: mov esi, r15d
    *(bytes<0>*)<sym> = t796;

    // 0x1408e7f6b: and esi, r10d
    *(bytes<0>*)<sym> = t797;

    // 0x1408e7f6e: and eax, r10d
    *(bytes<0>*)<sym> = t798;

    // 0x1408e7f71: and r9d, r10d
    *(bytes<0>*)<sym> = t799;

    // 0x1408e7f82: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t800;

    // 0x1408e7f86: and r13d, r10d
    *(bytes<0>*)<sym> = t801;

    // 0x1408e7f8b: cmp esi, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1408e7f92: cmp r9d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1408e7f99: add edi, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x1408e7f9e: sub edi, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x1408e7fa0: sub edi, esi
    *(bytes<0>*)<sym> = t806;

    // 0x1408e7fba: and edx, edi
    *(bytes<0>*)<sym> = t807;

    // 0x1408e7fbc: and r11d, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x1408e7fbf: and r14d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x1408e7fd2: cmp r13d, r11d
    *(bytes<0>*)<sym> = t810;

    // 0x1408e7fd8: add r8d, ebx
    *(bytes<0>*)<sym> = t811;

    // 0x1408e7fde: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t812;

    // 0x1408e7fe9: and r13d, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x1408e7fec: or r13d, eax
    *(bytes<0>*)<sym> = t814;

    // 0x1408e7ff1: cmp r14d, r11d
    *(bytes<0>*)<sym> = t815;

    // 0x1408e7ff7: add ecx, esi
    *(bytes<0>*)<sym> = t816;

    // 0x1408e7ff9: neg ecx
    *(bytes<0>*)<sym> = t817;

    // 0x1408e7ffd: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t818;

    // 0x1408e8006: and ebx, esi
    *(bytes<0>*)<sym> = t819;

    // 0x1408e8008: or ebx, eax
    *(bytes<0>*)<sym> = t820;

    // 0x1408e800a: add ebx, edx
    *(bytes<0>*)<sym> = t821;

    // 0x1408e800c: add r12d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1408e800f: add r12d, r13d
    *(bytes<0>*)<sym> = t823;

    // 0x1408e8012: sub r12d, ebx
    *(bytes<0>*)<sym> = t824;

    // 0x1408e808f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t825;
    *(uint8_t*)0x7fff001fee1e = t826;
    *(uint8_t*)0x7fff001fee1d = t827;
    *(uint8_t*)0x7fff001fee1c = t828;
    *(uint8_t*)0x7fff001fee1b = t829;
    *(uint8_t*)0x7fff001fee1a = t830;
    *(uint8_t*)0x7fff001fee19 = t831;
    *(uint64_t*)0x7fff001fee18 = v9830;

    // 0x1408e80aa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t832;
    *(uint8_t*)0x7fff001fedd6 = t833;
    *(uint8_t*)0x7fff001fedd5 = t834;
    *(uint8_t*)0x7fff001fedd4 = t835;
    *(uint8_t*)0x7fff001fedd3 = t766;
    *(uint8_t*)0x7fff001fedd2 = t767;
    *(uint8_t*)0x7fff001fedd1 = t768;
    *(uint64_t*)0x7fff001fedd0 = v9880;

    // 0x1408e80bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t836;
    *(uint8_t*)0x7fff001fee0e = t837;
    *(uint8_t*)0x7fff001fee0d = t838;
    *(uint8_t*)0x7fff001fee0c = t839;
    *(uint8_t*)0x7fff001fee0b = t840;
    *(uint8_t*)0x7fff001fee0a = t841;
    *(uint8_t*)0x7fff001fee09 = t842;
    *(uint64_t*)0x7fff001fee08 = v9912;

    // 0x1408e80ca: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t843;
    *(uint8_t*)0x7fff001fee16 = t844;
    *(uint8_t*)0x7fff001fee15 = t845;
    *(uint8_t*)0x7fff001fee14 = t846;
    *(uint8_t*)0x7fff001fee13 = t847;
    *(uint8_t*)0x7fff001fee12 = t848;
    *(uint8_t*)0x7fff001fee11 = t849;
    *(uint64_t*)0x7fff001fee10 = v9943;

    // 0x1408e80dc: or edx, r12d
    *(bytes<0>*)<sym> = t850;

    // 0x1408e80df: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t850;

    // 0x1408e80e7: mov r8d, r12d
    *(bytes<0>*)<sym> = t850;

    // 0x1408e80ea: and r8d, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x1408e80ed: and edi, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x1408e8101: mov ebx, esi
    *(bytes<0>*)<sym> = t853;

    // 0x1408e8103: and ebx, r10d
    *(bytes<0>*)<sym> = t854;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    *(bytes<0>*)<sym> = t853;

    // 0x1408e810a: or esi, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x1408e810f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8118: cmp eax, edi
    *(bytes<0>*)<sym> = t855;

    // 0x1408e8124: and r13d, r10d
    *(bytes<0>*)<sym> = t856;

    // 0x1408e812a: sub r9d, r8d
    *(bytes<0>*)<sym> = t857;

    // 0x1408e812d: and r10d, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x1408e813b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10146;

    // 0x1408e8146: or edi, r12d
    *(bytes<0>*)<sym> = t859;

    // 0x1408e814c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8168: mov qword ptr [r15 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10202;

    // 0x1408e8171: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8182: cmp r10d, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x1408e8190: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t861;
    *(uint8_t*)0x7fff001fee46 = t862;
    *(uint8_t*)0x7fff001fee45 = t863;
    *(uint8_t*)0x7fff001fee44 = t864;
    *(uint8_t*)0x7fff001fee43 = t865;
    *(uint8_t*)0x7fff001fee42 = t866;
    *(uint8_t*)0x7fff001fee41 = t867;
    *(uint64_t*)0x7fff001fee40 = v10270;

    // 0x1408e8197: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t868;
    *(uint8_t*)0x7fff001fee4e = t869;
    *(uint8_t*)0x7fff001fee4d = t870;
    *(uint8_t*)0x7fff001fee4c = t871;
    *(uint8_t*)0x7fff001fee4b = t872;
    *(uint8_t*)0x7fff001fee4a = t873;
    *(uint8_t*)0x7fff001fee49 = t874;
    *(uint64_t*)0x7fff001fee48 = v10283;

    // 0x1408e819f: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t875;
    *(uint8_t*)0x7fff001fee76 = t876;
    *(uint8_t*)0x7fff001fee75 = t877;
    *(uint8_t*)0x7fff001fee74 = t878;
    *(uint8_t*)0x7fff001fee73 = t879;
    *(uint8_t*)0x7fff001fee72 = t880;
    *(uint8_t*)0x7fff001fee71 = t881;
    *(uint64_t*)0x7fff001fee70 = v10296;

    // 0x1408e81a3: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t882;
    *(uint8_t*)0x7fff001fee96 = t883;
    *(uint8_t*)0x7fff001fee95 = t884;
    *(uint8_t*)0x7fff001fee94 = t885;
    *(uint8_t*)0x7fff001fee93 = t886;
    *(uint8_t*)0x7fff001fee92 = t887;
    *(uint8_t*)0x7fff001fee91 = t888;
    *(uint64_t*)0x7fff001fee90 = v9852;

    // 0x1408e81ab: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t889;
    *(uint8_t*)0x7fff001feece = t890;
    *(uint8_t*)0x7fff001feecd = t891;
    *(uint8_t*)0x7fff001feecc = t892;
    *(uint8_t*)0x7fff001feecb = t893;
    *(uint8_t*)0x7fff001feeca = t894;
    *(uint8_t*)0x7fff001feec9 = t895;
    *(uint64_t*)0x7fff001feec8 = v10320;

    // 0x1408e81b5: add esi, r8d
    *(bytes<0>*)<sym> = t896;

    // 0x1408e81b8: neg esi
    *(bytes<0>*)<sym> = t897;

    // 0x1408e81bc: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t898;

    // 0x1408e81c5: and ecx, r8d
    *(bytes<0>*)<sym> = t899;

    // 0x1408e81c8: or ecx, edx
    *(bytes<0>*)<sym> = t900;

    // 0x1408e81ca: add ecx, edi
    *(bytes<0>*)<sym> = t901;

    // 0x1408e81d0: add edx, r12d
    *(bytes<0>*)<sym> = t859;

    // 0x1408e81d5: sub edx, ecx
    *(bytes<0>*)<sym> = t902;

    // 0x1408e81fd: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t903;
    *(uint8_t*)0x7fff001fef2e = t904;
    *(uint8_t*)0x7fff001fef2d = t905;
    *(uint8_t*)0x7fff001fef2c = t906;
    *(uint8_t*)0x7fff001fef2b = t907;
    *(uint8_t*)0x7fff001fef2a = t908;
    *(uint8_t*)0x7fff001fef29 = t909;
    *(uint64_t*)0x7fff001fef28 = v10459;

    // 0x1408e823e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10512;

    // 0x1408e829c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t910;
    *(uint8_t*)0x7fff001fee0e = t911;
    *(uint8_t*)0x7fff001fee0d = t912;
    *(uint8_t*)0x7fff001fee0c = t913;
    *(uint8_t*)0x7fff001fee0b = t914;
    *(uint8_t*)0x7fff001fee0a = t915;
    *(uint8_t*)0x7fff001fee09 = t916;
    *(uint64_t*)0x7fff001fee08 = v10595;

    // 0x1408e82bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t917;
    *(uint8_t*)0x7fff001fee16 = t918;
    *(uint8_t*)0x7fff001fee15 = t919;
    *(uint8_t*)0x7fff001fee14 = t920;
    *(uint8_t*)0x7fff001fee13 = t921;
    *(uint8_t*)0x7fff001fee12 = t922;
    *(uint8_t*)0x7fff001fee11 = t923;
    *(uint64_t*)0x7fff001fee10 = v10628;

    // 0x1408e82f6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t924;
    *(uint8_t*)0x7fff001fedf6 = t925;
    *(uint8_t*)0x7fff001fedf5 = t926;
    *(uint8_t*)0x7fff001fedf4 = t927;
    *(uint8_t*)0x7fff001fedf3 = t928;
    *(uint8_t*)0x7fff001fedf2 = t929;
    *(uint8_t*)0x7fff001fedf1 = t930;
    *(uint64_t*)0x7fff001fedf0 = v10685;

    // 0x1408e8357: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t931;
    *(uint8_t*)0x7fff001fee2e = t932;
    *(uint8_t*)0x7fff001fee2d = t933;
    *(uint8_t*)0x7fff001fee2c = t934;
    *(uint8_t*)0x7fff001fee2b = t935;
    *(uint8_t*)0x7fff001fee2a = t936;
    *(uint8_t*)0x7fff001fee29 = t937;
    *(uint64_t*)0x7fff001fee28 = v10793;

    // 0x1408e8404: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t938;
    *(uint8_t*)0x7fff001fef36 = t939;
    *(uint8_t*)0x7fff001fef35 = t940;
    *(uint8_t*)0x7fff001fef34 = t941;
    *(uint8_t*)0x7fff001fef33 = t942;
    *(uint8_t*)0x7fff001fef32 = t943;
    *(uint8_t*)0x7fff001fef31 = t944;
    *(uint64_t*)0x7fff001fef30 = v10983;

    // 0x1408e8446: mov qword ptr [r11 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t945;
    *(uint8_t*)0x7fff001fef46 = t946;
    *(uint8_t*)0x7fff001fef45 = t947;
    *(uint8_t*)0x7fff001fef44 = t948;
    *(uint8_t*)0x7fff001fef43 = t949;
    *(uint8_t*)0x7fff001fef42 = t950;
    *(uint8_t*)0x7fff001fef41 = t951;
    *(uint64_t*)0x7fff001fef40 = v11038;

    // 0x1408e8483: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t952;
    *(uint8_t*)0x7fff001fef96 = t953;
    *(uint8_t*)0x7fff001fef95 = t954;
    *(uint8_t*)0x7fff001fef94 = t955;
    *(uint8_t*)0x7fff001fef93 = t956;
    *(uint8_t*)0x7fff001fef92 = t957;
    *(uint8_t*)0x7fff001fef91 = t958;
    *(uint64_t*)0x7fff001fef90 = v11100;

    // 0x1408e848e: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t959;
    *(uint8_t*)0x7fff001fefb6 = t960;
    *(uint8_t*)0x7fff001fefb5 = t961;
    *(uint8_t*)0x7fff001fefb4 = t962;
    *(uint8_t*)0x7fff001fefb3 = t963;
    *(uint8_t*)0x7fff001fefb2 = t964;
    *(uint8_t*)0x7fff001fefb1 = t965;
    *(uint64_t*)0x7fff001fefb0 = v11119;

    // 0x1408e84a5: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t966;
    *(uint8_t*)0x7fff001fefde = t967;
    *(uint8_t*)0x7fff001fefdd = t968;
    *(uint8_t*)0x7fff001fefdc = t969;
    *(uint8_t*)0x7fff001fefdb = t970;
    *(uint8_t*)0x7fff001fefda = t971;
    *(uint8_t*)0x7fff001fefd9 = t972;
    *(uint64_t*)0x7fff001fefd8 = v11148;

    // 0x1408e84ce: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t973;
    *(uint8_t*)0x7fff001fefe6 = t974;
    *(uint8_t*)0x7fff001fefe5 = t975;
    *(uint8_t*)0x7fff001fefe4 = t976;
    *(uint8_t*)0x7fff001fefe3 = t977;
    *(uint8_t*)0x7fff001fefe2 = t978;
    *(uint8_t*)0x7fff001fefe1 = t979;
    *(uint64_t*)0x7fff001fefe0 = v11197;

    // 0x140487e55: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x140487e5a;

    // 0x140487e62: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x140487e66;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t980;
    *(uint8_t*)0x7fff001feff6 = t981;
    *(uint8_t*)0x7fff001feff5 = t982;
    *(uint8_t*)0x7fff001feff4 = t983;
    *(uint8_t*)0x7fff001feff3 = t984;
    *(uint8_t*)0x7fff001feff2 = t985;
    *(uint8_t*)0x7fff001feff1 = t986;
    *(uint64_t*)0x7fff001feff0 = v11338;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t987;
    *(uint8_t*)0x7fff001fefee = t988;
    *(uint8_t*)0x7fff001fefed = t989;
    *(uint8_t*)0x7fff001fefec = t990;
    *(uint8_t*)0x7fff001fefeb = t991;
    *(uint8_t*)0x7fff001fefea = t992;
    *(uint8_t*)0x7fff001fefe9 = t993;
    *(uint64_t*)0x7fff001fefe8 = v11346;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t994;
    *(uint8_t*)0x7fff001fefe6 = t995;
    *(uint8_t*)0x7fff001fefe5 = t996;
    *(uint8_t*)0x7fff001fefe4 = t997;
    *(uint8_t*)0x7fff001fefe3 = t998;
    *(uint8_t*)0x7fff001fefe2 = t999;
    *(uint8_t*)0x7fff001fefe1 = t1000;
    *(uint64_t*)0x7fff001fefe0 = v11378;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1001;
    *(uint8_t*)0x7fff001fefde = t1002;
    *(uint8_t*)0x7fff001fefdd = t1003;
    *(uint8_t*)0x7fff001fefdc = t1004;
    *(uint8_t*)0x7fff001fefdb = t1005;
    *(uint8_t*)0x7fff001fefda = t1006;
    *(uint8_t*)0x7fff001fefd9 = t1007;
    *(uint64_t*)0x7fff001fefd8 = v11376;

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
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;
```
