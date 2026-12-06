# Devirtualized pseudocode — chain driver_1403a0253

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0253` |
| seed | `0xbc34df060241ddad` |
| insns_emulated | `3989` |
| expected_insns | `1559` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b5ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 6384 |
| stmts after lifting | 3157 |
| constant-only writes before fold | 1651 |
| constant-only writes after fold  | 1651 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1047 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b5ee
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4605)
    t2 = zext<?>(v4608)
    t3 = zext<?>(v4616)
    t4 = zext<?>(v4619)
    t5 = (v4603 >> 0x1f)
    t6 = zext<?>(v4636)
    t7 = zext<?>(v4641)
    t8 = zext<?>(v4657)
    t9 = (v4658 << 0x1f)
   t10 = (v4620 | v4668)
   t11 = zext<?>(v4682)
   t12 = (v4627 >> 0x3e)
   t13 = concat(extract<63:8>(v4690), (extract<7:0>(v4690) + zext<?>(v4699)))
   t14 = zext<?>(v4793)
   t15 = (v4794 << 0x3e)
   t16 = (v4675 & v4803)
   t17 = (v4805 - v4812)
   t18 = (v4814 + v4796)
   t19 = (v4864 - v4830)
   t20 = (v4880 + v4872)
   t21 = (v4890 + v4830)
   t22 = (v4894 + v2782)
   t23 = (v4902 + 0xffffffffffffffc8)
   t24 = -(v4894)
   t25 = (v7221 ^ v7217)
   t26 = (v7223 * v7217)
   t27 = (v7234 >> 0x3c)
   t28 = (v7243 >> 0x20)
   t29 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
   t30 = (v7252 ^ v7230)
   t31 = (v7270 * v7217)
   t32 = (v7283 ^ v7281)
   t33 = (v7285 * v7281)
   t34 = (v7296 >> 0x3c)
   t35 = (v7305 >> 0x20)
   t36 = (v7307 >> (zext<64>(extract<7:0>(v7298)) & 0x3f))
   t37 = (v7314 ^ v7292)
   t38 = (v7321 * v7281)
   t39 = (v7328 ^ v7277)
   t40 = (v7341 ^ v7339)
   t41 = (v7345 * v7339)
   t42 = (v7356 >> 0x3c)
   t43 = (v7365 >> 0x20)
   t44 = (v7367 >> (zext<64>(extract<7:0>(v7358)) & 0x3f))
   t45 = (v7381 ^ v7332)
   t46 = (v7374 ^ v7352)
   t47 = (v7390 * v7339)
   t48 = (v7397 ^ v7277)
   t49 = (v7408 ^ v7401)
   t50 = (v7410 | v7383)
   t51 = (v7426 ^ v7424)
   t52 = (v7428 * v7424)
   t53 = (v7439 >> 0x3c)
   t54 = (v7448 >> 0x20)
   t55 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
   t56 = (v7457 ^ v7435)
   t57 = (v7464 * v7424)
   t58 = (v7471 ^ v7277)
   t59 = (v7482 ^ v7475)
   t60 = (v7484 | v7417)
   t61 = concat(0x0, ((v7553 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v7559)
   t63 = (v7582 ^ v7580)
   t64 = (v7584 * v7580)
   t65 = (v7595 >> 0x3c)
   t66 = (v7604 >> 0x20)
   t67 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
   t68 = (v7613 ^ v7591)
   t69 = (v7620 * v7580)
   t70 = (v7627 ^ v7277)
   t71 = (v7631 - v7659)
   t72 = (v7675 + v7667)
   t73 = (v7689 ^ v7685)
   t74 = (v7691 * v7685)
   t75 = (v7702 >> 0x3c)
   t76 = (v7711 >> 0x20)
   t77 = (v7713 >> (zext<64>(extract<7:0>(v7704)) & 0x3f))
   t78 = (v7720 ^ v7698)
   t79 = (v7736 ^ v7734)
   t80 = (v7740 * v7734)
   t81 = (v7751 >> 0x3c)
   t82 = (v7760 >> 0x20)
   t83 = (v7762 >> (zext<64>(extract<7:0>(v7753)) & 0x3f))
   t84 = (v7727 * v7685)
   t85 = (v7769 ^ v7747)
   t86 = (v7780 * v7734)
   t87 = (v7787 ^ v7776)
   t88 = (v7800 ^ v7798)
   t89 = (v7802 * v7798)
   t90 = (v7813 >> 0x3c)
   t91 = (v7822 >> 0x20)
   t92 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
   t93 = (v7838 ^ v7791)
   t94 = (v7831 ^ v7809)
   t95 = (v7860 * v7798)
   t96 = (v7867 ^ v7776)
   t97 = (v7878 ^ v7871)
   t98 = (v7677 * v7567)
   t99 = (v7659 + v7898)
  t100 = (v7932 - v7924)
  t101 = (v7959 | v7880)
  t102 = concat(0xc2ec21b3a6bbb9, ((v7966 == 1) ? 0x1 : 0x0))
  t103 = concat(0xc2ec21b3a6bbb9, (((v7966 == 1) ? 0x1 : 0x0) & 0x1))
  t104 = (v7979 ^ v7977)
  t105 = (v7981 * v7977)
  t106 = (v7992 >> 0x3c)
  t107 = (v8001 >> 0x20)
  t108 = (v8003 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t109 = (v8010 ^ v7988)
  t110 = (v8017 * v7977)
  t111 = (v8024 ^ v7776)
  t112 = (v8035 ^ v8028)
  t113 = concat(0x0, ((v8042 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8060)
  t115 = zext<?>(v8063)
  t116 = (v8086 ^ v8084)
  t117 = (v8088 * v8084)
  t118 = (v8099 >> 0x3c)
  t119 = (v8108 >> 0x20)
  t120 = (v8110 >> (zext<64>(extract<7:0>(v8101)) & 0x3f))
  t121 = (v8117 ^ v8095)
  t122 = (v8124 * v8084)
  t123 = (v8131 ^ v7776)
  t124 = (v8153 - v7924)
  t125 = (v8155 - v7955)
  t126 = (v8171 + v8163)
  t127 = (v8185 ^ v8181)
  t128 = (v8187 * v8181)
  t129 = (v8198 >> 0x3c)
  t130 = (v8207 >> 0x20)
  t131 = (v8209 >> (zext<64>(extract<7:0>(v8200)) & 0x3f))
  t132 = (v8173 * v8071)
  t133 = (v8223 + v7955)
  t134 = (v8229 - v7924)
  t135 = (v8231 - v8227)
  t136 = (v8216 ^ v8194)
  t137 = (v8247 * v8181)
  t138 = (v8260 ^ v8258)
  t139 = (v8262 * v8258)
  t140 = (v8273 >> 0x3c)
  t141 = (v8282 >> 0x20)
  t142 = (v8284 >> (zext<64>(extract<7:0>(v8275)) & 0x3f))
  t143 = (v8291 ^ v8269)
  t144 = (v8298 * v8258)
  t145 = (v8254 ^ v8305)
  t146 = (v8316 ^ v8309)
  t147 = (v7343 ^ v8325)
  t148 = (v8327 * v8325)
  t149 = (v8338 >> 0x3c)
  t150 = (v8347 >> 0x20)
  t151 = (v8349 >> (zext<64>(extract<7:0>(v8340)) & 0x3f))
  t152 = (v8356 ^ v8334)
  t153 = (v8363 * v8325)
  t154 = (v8370 ^ v8305)
  t155 = (v8383 ^ v8381)
  t156 = (v8385 * v8381)
  t157 = (v8396 >> 0x3c)
  t158 = (v8405 >> 0x20)
  t159 = (v8407 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
  t160 = (v8421 ^ v8374)
  t161 = (v8423 | v8318)
  t162 = (v8414 ^ v8392)
  t163 = (v8437 * v8381)
  t164 = (v8444 ^ v8305)
  t165 = (v8455 ^ v8448)
  t166 = (v8457 | v8430)
  t167 = concat(0x0, ((v8488 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v8494)
  t169 = (v8183 ^ v8504)
  t170 = (v8506 * v8504)
  t171 = (v8517 >> 0x3c)
  t172 = (v8526 >> 0x20)
  t173 = (v8528 >> (zext<64>(extract<7:0>(v8519)) & 0x3f))
  t174 = (v8535 ^ v8513)
  t175 = (v8542 * v8504)
  t176 = (v8549 ^ v8305)
  t177 = (v8553 - v7924)
  t178 = (v8571 - v7955)
  t179 = (v8579 - v8223)
  t180 = (v8587 - v8479)
  t181 = (v8603 + v8595)
  t182 = (v8615 + v7898)
  t183 = (v8623 + v8227)
  t184 = (v8631 + v8479)
  t185 = (v8605 * v8502)
  t186 = (v8639 + v8651)
  t187 = (v8653 + v8647)
  t188 = (v8743 * v8739)
  t189 = (v8749 + v8745)
  t190 = (v8759 | v7497)
  t191 = (v8751 * v8761)
  t192 = (v8774 - v8768)
  t193 = (v8731 + v8776)
  t194 = (v8768 + v8796)
  t195 = (v8745 - v8809)
  t196 = (v8819 + v8811)
  t197 = (v8835 * v8741)
  t198 = (v8842 - v8809)
  t199 = (v8846 * v8854)
  t200 = (v8827 - v8856)
  t201 = (v8868 + v8860)
  t202 = (v8878 * v8741)
  t203 = (v8886 * v8884)
  t204 = (v8888 - v8809)
  t205 = (v8784 + v8880)
  t206 = (v8900 + v8796)
  t207 = (v8892 - v8856)
  t208 = (v8908 + v8856)
  t209 = (v8916 - v8932)
  t210 = (v8924 + v8932)
  t211 = (v8936 * v8502)
  t212 = (v8944 + v8952)
  t213 = (v8975 - v8977)
  t214 = (v8979 * v8772)
  t215 = (v9002 | v8794)
  t216 = (v9026 - v8977)
  t217 = (v9028 - v8998)
  t218 = (v9036 * v9006)
  t219 = (v9044 + v8998)
  t220 = (v8977 + v9048)
  t221 = (v9064 | v8477)
  t222 = -(v9048)
  t223 = (v9095 * v9077)
  t224 = (v9103 + v9056)
  t225 = (v9138 | v8854)
  t226 = (v9145 | v8772)
  t227 = (v9159 | v8502)
  t228 = (v9130 * v9161)
  t229 = (v9168 + v9128)
  t230 = (v9206 - v9208)
  t231 = (v9210 * v9152)
  t232 = (v9222 * v9204)
  t233 = (v9224 - v9208)
  t234 = (v9228 - v9218)
  t235 = (v9236 * v8502)
  t236 = (v9244 + v9218)
  t237 = (v9259 + v9208)
  t238 = (v9152 * v8719)
  t239 = (v9290 * v9286)
  t240 = (v9292 + v3835)
  t241 = (v9286 * v9310)
  t242 = (v9312 + v9306)
  t243 = (v9316 * v8502)
  t244 = (v9324 + v9296)
  t245 = zext<?>(v9342)
  t246 = zext<?>(v9350)
  t247 = zext<?>(v9357)
  t248 = (v9366 - v9336)
  t249 = (v9368 * v9172)
  t250 = (v9376 + v9336)
  t251 = (v9399 * v9401)
  t252 = (v9401 * v9418)
  t253 = zext<?>(v9435)
  t254 = zext<?>(v9443)
  t255 = (v9473 >> 0x1f)
  t256 = zext<?>(v9484)
  t257 = zext<?>(v9487)
  t258 = concat(0x0, (((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v9529)
  t261 = zext<?>(v9540)
  t262 = zext<?>(v9548)
  t263 = zext<?>(v9557)
  t264 = zext<?>(v9566)
  t265 = (v9558 << 0x1f)
  t266 = (v9444 | v9574)
  t267 = (v9595 >> 0x3e)
  t268 = concat(0x0, (0x1 | extract<7:0>(v9597)))
  t269 = concat(0x54ef9d, (((~(v9615) & ~(v9619)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v9623)
  t271 = concat(extract<63:8>(v9624), ((v9637 == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, ((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9637 == 1) ? 0x1 : 0x0)))
  t273 = concat(0x0, (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9637 == 1) ? 0x1 : 0x0)) | (((~(v9615) & ~(v9619)) == 1) ? 0x1 : 0x0)))
  t274 = concat(extract<63:8>(v9624), (((~(v9657) & ~(v9661)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v9665)
  t276 = zext<?>(v9674)
  t277 = concat(extract<63:8>(v9541), ((v9688 == 1) ? 0x1 : 0x0))
  t278 = concat(0x0, (0x1 + extract<7:0>(v9597)))
  t279 = concat(0x0, ((0x1 + extract<7:0>(v9597)) + (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9637 == 1) ? 0x1 : 0x0)) | (((~(v9615) & ~(v9619)) == 1) ? 0x1 : 0x0))))
  t280 = concat(0x0, ((((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0) & ((v9688 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, (((((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0) & ((v9688 == 1) ? 0x1 : 0x0)) | (((~(v9657) & ~(v9661)) == 1) ? 0x1 : 0x0)))
  t282 = concat(0x0, ((((((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0) & ((v9688 == 1) ? 0x1 : 0x0)) | (((~(v9657) & ~(v9661)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v9597))))
  t283 = concat(0x0, (((0x1 + extract<7:0>(v9597)) + (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9637 == 1) ? 0x1 : 0x0)) | (((~(v9615) & ~(v9619)) == 1) ? 0x1 : 0x0))) - ((((((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0) & ((v9688 == 1) ? 0x1 : 0x0)) | (((~(v9657) & ~(v9661)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v9597)))))
  t284 = zext<?>(v9739)
  t285 = (v9740 << 0x3e)
  t286 = (v9581 & v9749)
  t287 = (v9751 + v9420)
  t288 = (v9758 + v9742)
  t289 = (v9766 * v9774)
  t290 = (v9420 + v9780)
  t291 = (v9782 - v9776)
  t292 = (v9790 * v9798)
  t293 = (v9800 + v9776)
  t294 = (v9812 * v9819)
  t295 = (v9825 * v9819)
  t296 = (v9831 + v9804)
  t297 = (v9821 - v9804)
  t298 = (v9827 - v9804)
  t299 = (v9833 + v9859)
  t300 = (v9849 - v9859)
  t301 = (v9871 * v9879)
  t302 = (v9881 + v9863)
  t303 = (v9893 * v9895)
  t304 = (v9901 * v9895)
  t305 = (v9925 + v9903)
  t306 = (v9959 * v9774)
  t307 = (v9897 + v9967)
  t308 = (v9979 + v9903)
  t309 = (v9981 - v9967)
  t310 = (v9903 - v9967)
  t311 = (v10005 + v9997)
  t312 = (v9989 * v9798)
  t313 = (v9971 + v10023)
  t314 = (v10007 - v10023)
  t315 = (v10015 - v10023)
  t316 = (v10027 + v10051)
  t317 = (v10043 - v10051)
  t318 = (v10063 * v9879)
  t319 = (v10071 + v10055)
  t320 = (v10085 - v10087)
  t321 = (v10089 * v10097)
  t322 = (v10099 + v10087)
  t323 = (v10113 - v10115)
  t324 = (v10117 * v10097)
  t325 = (v10125 + v10115)
  t326 = (v10139 | v7880)
  t327 = concat(extract<63:8>(v9774), 0x0)
  t328 = (v10141 | v7840)
  t329 = concat(extract<63:8>(v9885), ((v10168 == 0) ? 0x1 : 0x0))
  t330 = concat(extract<63:8>(v9885), (((v10168 == 0) ? 0x1 : 0x0) & 0xd4))
  t331 = zext<?>(v10334)
  t332 = (v10335 | v10337)
  t333 = (v10311 * v10339)
  t334 = (v10364 + v10346)
  t335 = (v10391 - v10393)
  t336 = (v10395 * v10097)
  t337 = (v10403 + v10393)
  t338 = (v10426 - v10428)
  t339 = (v10430 * v10097)
  t340 = (v10438 + v10428)
  t341 = (v10463 - v10465)
  t342 = (v10467 * v8772)
  t343 = (v10481 - v10465)
  t344 = (v10488 - v10475)
  t345 = (v10504 + v10496)
  t346 = (v10506 * v9798)
  t347 = (v10514 + v10475)
  t348 = (v10465 + v10518)
  t349 = -(v10518)
  t350 = (v10534 * v10337)
  t351 = (v10542 + v10526)
  t352 = (v10565 + v8135)
  t353 = (v10567 + v10579)
  t354 = (v10579 + v8553)
  t355 = (v10587 * v10603)
  t356 = (v10577 + v10605)
  t357 = (v10595 - v10605)
  t358 = (v10625 + v10617)
  t359 = (v10627 * v10075)
  t360 = (v10637 + v10609)
  t361 = (v10737 * v7560)
  t362 = (v10731 - v10739)
  t363 = (v10751 + v10743)
  t364 = (v10743 - v10761)
  t365 = (v10773 + v10765)
  t366 = (v10775 * v10603)
  t367 = (v10765 - v10783)
  t368 = (v10735 + v10787)
  t369 = (v10787 - v10803)
  t370 = (v10807 + v10815)
  t371 = (v10817 + 0x504ec)
  t372 = (v10825 * v10635)
  t373 = (v10837 + v10739)
  t374 = (v10845 + v10761)
  t375 = (v10853 + v10783)
  t376 = (v10861 + v10803)
  t377 = (v10869 + v10833)
  t378 = (v10885 + v10877)
  t379 = (v10887 + v10172)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v3489)
  t465 = extract<55:48>(v3489)
  t466 = extract<47:40>(v3489)
  t467 = extract<39:32>(v3489)
  t468 = extract<31:24>(v3489)
  t469 = extract<23:16>(v3489)
  t470 = extract<15:8>(v3489)
  t471 = extract<63:56>(v3502)
  t472 = extract<55:48>(v3502)
  t473 = extract<47:40>(v3502)
  t474 = extract<39:32>(v3502)
  t475 = extract<31:24>(v3502)
  t476 = extract<23:16>(v3502)
  t477 = extract<15:8>(v3502)
  t478 = extract<63:56>(v3528)
  t479 = extract<55:48>(v3528)
  t480 = extract<47:40>(v3528)
  t481 = extract<39:32>(v3528)
  t482 = extract<31:24>(v3528)
  t483 = extract<23:16>(v3528)
  t484 = extract<15:8>(v3528)
  t485 = extract<63:56>(v3541)
  t486 = extract<55:48>(v3541)
  t487 = extract<47:40>(v3541)
  t488 = extract<39:32>(v3541)
  t489 = extract<31:24>(v3541)
  t490 = extract<23:16>(v3541)
  t491 = extract<15:8>(v3541)
  t492 = extract<63:56>(v3554)
  t493 = extract<55:48>(v3554)
  t494 = extract<47:40>(v3554)
  t495 = extract<39:32>(v3554)
  t496 = extract<31:24>(v3554)
  t497 = extract<23:16>(v3554)
  t498 = extract<15:8>(v3554)
  t499 = extract<63:56>(v3567)
  t500 = extract<55:48>(v3567)
  t501 = extract<47:40>(v3567)
  t502 = extract<39:32>(v3567)
  t503 = extract<31:24>(v3567)
  t504 = extract<23:16>(v3567)
  t505 = extract<15:8>(v3567)
  t506 = extract<63:56>(v3580)
  t507 = extract<55:48>(v3580)
  t508 = extract<47:40>(v3580)
  t509 = extract<39:32>(v3580)
  t510 = extract<31:24>(v3580)
  t511 = extract<23:16>(v3580)
  t512 = extract<15:8>(v3580)
  t513 = extract<63:56>(v3593)
  t514 = extract<55:48>(v3593)
  t515 = extract<47:40>(v3593)
  t516 = extract<39:32>(v3593)
  t517 = extract<31:24>(v3593)
  t518 = extract<23:16>(v3593)
  t519 = extract<15:8>(v3593)
  t520 = extract<63:56>(v3606)
  t521 = extract<55:48>(v3606)
  t522 = extract<47:40>(v3606)
  t523 = extract<39:32>(v3606)
  t524 = extract<31:24>(v3606)
  t525 = extract<23:16>(v3606)
  t526 = extract<15:8>(v3606)
  t527 = extract<63:56>(v3619)
  t528 = extract<55:48>(v3619)
  t529 = extract<47:40>(v3619)
  t530 = extract<39:32>(v3619)
  t531 = extract<31:24>(v3619)
  t532 = extract<23:16>(v3619)
  t533 = extract<15:8>(v3619)
  t534 = extract<63:56>(v4268)
  t535 = extract<55:48>(v4268)
  t536 = extract<47:40>(v4268)
  t537 = extract<39:32>(v4268)
  t538 = extract<31:24>(v4268)
  t539 = extract<23:16>(v4268)
  t540 = extract<15:8>(v4268)
  t541 = extract<31:0>(v4603)
  t542 = (v4605 & 0x7fffffff)
  t543 = extract<31:0>((0x68 + v4603))
  t544 = (v4616 & 0x7fffffff)
  t545 = extract<31:0>(v4629)
  t546 = (v4636 & 0x7fffffff)
  t547 = (v4619 - v4608)
  t548 = (extract<31:0>(v4629) + zext<?>(v4651))
  t549 = (v4657 & 0x7fffffff)
  t550 = (v4682 - v4641)
  t551 = (extract<7:0>(v4690) + zext<?>(v4699))
  t552 = zext<?>(v4792)
  t553 = extract<63:56>(v4904)
  t554 = extract<55:48>(v4904)
  t555 = extract<47:40>(v4904)
  t556 = extract<39:32>(v4904)
  t557 = extract<31:24>(v4904)
  t558 = extract<23:16>(v4904)
  t559 = extract<15:8>(v4904)
  t560 = extract<63:56>(v4931)
  t561 = extract<55:48>(v4931)
  t562 = extract<47:40>(v4931)
  t563 = extract<39:32>(v4931)
  t564 = extract<31:24>(v4931)
  t565 = extract<23:16>(v4931)
  t566 = extract<15:8>(v4931)
  t567 = (extract<31:0>(v7557) & 0x1)
  t568 = extract<63:56>(v7560)
  t569 = extract<55:48>(v7560)
  t570 = extract<47:40>(v7560)
  t571 = extract<39:32>(v7560)
  t572 = extract<31:24>(v7559)
  t573 = extract<23:16>(v7559)
  t574 = extract<15:8>(v7559)
  t575 = extract<63:56>(v7840)
  t576 = extract<55:48>(v7840)
  t577 = extract<47:40>(v7840)
  t578 = extract<39:32>(v7840)
  t579 = extract<31:24>(v7840)
  t580 = extract<23:16>(v7840)
  t581 = extract<15:8>(v7840)
  t582 = extract<63:56>(v7880)
  t583 = extract<55:48>(v7880)
  t584 = extract<47:40>(v7880)
  t585 = extract<39:32>(v7880)
  t586 = extract<31:24>(v7880)
  t587 = extract<23:16>(v7880)
  t588 = extract<15:8>(v7880)
  t589 = extract<63:56>(v7898)
  t590 = extract<55:48>(v7898)
  t591 = extract<47:40>(v7898)
  t592 = extract<39:32>(v7898)
  t593 = extract<31:24>(v7898)
  t594 = extract<23:16>(v7898)
  t595 = extract<15:8>(v7898)
  t596 = extract<63:56>(v8037)
  t597 = extract<55:48>(v8037)
  t598 = extract<47:40>(v8037)
  t599 = extract<39:32>(v8037)
  t600 = extract<31:24>(v8037)
  t601 = extract<23:16>(v8037)
  t602 = extract<15:8>(v8037)
  t603 = (((v7966 == 1) ? 0x1 : 0x0) & 0x1)
  t604 = zext<?>(v8059)
  t605 = (extract<31:0>(v8057) & v8060)
  t606 = extract<63:56>(v8064)
  t607 = extract<55:48>(v8064)
  t608 = extract<47:40>(v8064)
  t609 = extract<39:32>(v8064)
  t610 = extract<31:24>(v8063)
  t611 = extract<23:16>(v8063)
  t612 = extract<15:8>(v8063)
  t613 = extract<63:56>(v8135)
  t614 = extract<55:48>(v8135)
  t615 = extract<47:40>(v8135)
  t616 = extract<39:32>(v8135)
  t617 = extract<31:24>(v8135)
  t618 = extract<23:16>(v8135)
  t619 = extract<15:8>(v8135)
  t620 = (extract<31:0>(v8492) & 0x1)
  t621 = extract<63:56>(v8553)
  t622 = extract<55:48>(v8553)
  t623 = extract<47:40>(v8553)
  t624 = extract<39:32>(v8553)
  t625 = extract<31:24>(v8553)
  t626 = extract<23:16>(v8553)
  t627 = extract<15:8>(v8553)
  t628 = extract<63:56>(v8689)
  t629 = extract<55:48>(v8689)
  t630 = extract<47:40>(v8689)
  t631 = extract<39:32>(v8689)
  t632 = extract<31:24>(v8689)
  t633 = extract<23:16>(v8689)
  t634 = extract<15:8>(v8689)
  t635 = extract<63:56>(v8956)
  t636 = extract<55:48>(v8956)
  t637 = extract<47:40>(v8956)
  t638 = extract<39:32>(v8956)
  t639 = extract<31:24>(v8956)
  t640 = extract<23:16>(v8956)
  t641 = extract<15:8>(v8956)
  t642 = extract<63:56>(v8772)
  t643 = extract<55:48>(v8772)
  t644 = extract<47:40>(v8772)
  t645 = extract<39:32>(v8772)
  t646 = extract<31:24>(v8772)
  t647 = extract<23:16>(v8772)
  t648 = extract<15:8>(v8772)
  t649 = extract<63:56>(v9006)
  t650 = extract<55:48>(v9006)
  t651 = extract<47:40>(v9006)
  t652 = extract<39:32>(v9006)
  t653 = extract<31:24>(v9006)
  t654 = extract<23:16>(v9006)
  t655 = extract<15:8>(v9006)
  t656 = extract<63:56>(v9077)
  t657 = extract<55:48>(v9077)
  t658 = extract<47:40>(v9077)
  t659 = extract<39:32>(v9077)
  t660 = extract<31:24>(v9077)
  t661 = extract<23:16>(v9077)
  t662 = extract<15:8>(v9077)
  t663 = extract<63:56>(v9107)
  t664 = extract<55:48>(v9107)
  t665 = extract<47:40>(v9107)
  t666 = extract<39:32>(v9107)
  t667 = extract<31:24>(v9107)
  t668 = extract<23:16>(v9107)
  t669 = extract<15:8>(v9107)
  t670 = extract<63:56>(v9161)
  t671 = extract<55:48>(v9161)
  t672 = extract<47:40>(v9161)
  t673 = extract<39:32>(v9161)
  t674 = extract<31:24>(v9161)
  t675 = extract<23:16>(v9161)
  t676 = extract<15:8>(v9161)
  t677 = extract<63:56>(v9185)
  t678 = extract<55:48>(v9185)
  t679 = extract<47:40>(v9185)
  t680 = extract<39:32>(v9185)
  t681 = extract<31:24>(v9185)
  t682 = extract<23:16>(v9185)
  t683 = extract<15:8>(v9185)
  t684 = extract<63:56>(v8502)
  t685 = extract<55:48>(v8502)
  t686 = extract<47:40>(v8502)
  t687 = extract<39:32>(v8502)
  t688 = extract<31:24>(v8494)
  t689 = extract<23:16>(v8494)
  t690 = extract<15:8>(v8494)
  t691 = extract<63:56>(v9267)
  t692 = extract<55:48>(v9267)
  t693 = extract<47:40>(v9267)
  t694 = extract<39:32>(v9267)
  t695 = extract<31:24>(v9267)
  t696 = extract<23:16>(v9267)
  t697 = extract<15:8>(v9267)
  t698 = (0x5b4caeac | extract<31:0>(v9340))
  t699 = extract<31:0>((v9336 + v9340))
  t700 = (v9350 - v9342)
  t701 = extract<63:56>(v9380)
  t702 = extract<55:48>(v9380)
  t703 = extract<47:40>(v9380)
  t704 = extract<39:32>(v9380)
  t705 = extract<31:24>(v9380)
  t706 = extract<23:16>(v9380)
  t707 = extract<15:8>(v9380)
  t708 = extract<63:56>(v9403)
  t709 = extract<55:48>(v9403)
  t710 = extract<47:40>(v9403)
  t711 = extract<39:32>(v9403)
  t712 = extract<31:24>(v9403)
  t713 = extract<23:16>(v9403)
  t714 = extract<15:8>(v9403)
  t715 = (v9350 & 0x7fffffff)
  t716 = (v9357 & 0x7fffffff)
  t717 = extract<31:0>((v9477 + v9455))
  t718 = (0xd4ef9d94 | extract<31:0>(v9477))
  t719 = (0x5b4caeac - v9435)
  t720 = (v9443 - v9435)
  t721 = (v9484 + extract<31:0>(v9510))
  t722 = (v9529 & 0x7fffffff)
  t723 = (v9529 - v9487)
  t724 = (v9548 - extract<31:0>(v9527))
  t725 = (0x7fffffff & v9557)
  t726 = (0x54ef9d94 - v9540)
  t727 = (extract<31:0>(v9477) + extract<31:0>(v9510))
  t728 = (v9623 & 0x7fffffff)
  t729 = (v9566 - v9540)
  t730 = (v9487 + extract<31:0>(v9527))
  t731 = -(v9665)
  t732 = (v9674 & 0x7fffffff)
  t733 = (((0x1 + extract<7:0>(v9597)) + (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9637 == 1) ? 0x1 : 0x0)) | (((~(v9615) & ~(v9619)) == 1) ? 0x1 : 0x0))) - ((((((~(v9521) & ~(v9525)) == 1) ? 0x1 : 0x0) & ((v9688 == 1) ? 0x1 : 0x0)) | (((~(v9657) & ~(v9661)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v9597))))
  t734 = zext<?>(v9738)
  t735 = extract<63:56>(v10172)
  t736 = extract<55:48>(v10172)
  t737 = extract<47:40>(v10172)
  t738 = extract<39:32>(v10172)
  t739 = extract<31:24>(v10172)
  t740 = extract<23:16>(v10172)
  t741 = extract<15:8>(v10172)
  t742 = extract<63:56>(v10185)
  t743 = extract<55:48>(v10185)
  t744 = extract<47:40>(v10185)
  t745 = extract<39:32>(v10185)
  t746 = extract<31:24>(v10185)
  t747 = extract<23:16>(v10185)
  t748 = extract<15:8>(v10185)
  t749 = extract<63:56>(v10198)
  t750 = extract<55:48>(v10198)
  t751 = extract<47:40>(v10198)
  t752 = extract<39:32>(v10198)
  t753 = extract<31:24>(v10198)
  t754 = extract<23:16>(v10198)
  t755 = extract<15:8>(v10198)
  t756 = extract<63:56>(v10211)
  t757 = extract<55:48>(v10211)
  t758 = extract<47:40>(v10211)
  t759 = extract<39:32>(v10211)
  t760 = extract<31:24>(v10211)
  t761 = extract<23:16>(v10211)
  t762 = extract<15:8>(v10211)
  t763 = extract<63:56>(v10224)
  t764 = extract<55:48>(v10224)
  t765 = extract<47:40>(v10224)
  t766 = extract<39:32>(v10224)
  t767 = extract<31:24>(v10224)
  t768 = extract<23:16>(v10224)
  t769 = extract<15:8>(v10224)
  t770 = extract<63:56>(v10237)
  t771 = extract<55:48>(v10237)
  t772 = extract<47:40>(v10237)
  t773 = extract<39:32>(v10237)
  t774 = extract<31:24>(v10237)
  t775 = extract<23:16>(v10237)
  t776 = extract<15:8>(v10237)
  t777 = extract<63:56>(v9328)
  t778 = extract<55:48>(v9328)
  t779 = extract<47:40>(v9328)
  t780 = extract<39:32>(v9328)
  t781 = extract<31:24>(v9328)
  t782 = extract<23:16>(v9328)
  t783 = extract<15:8>(v9328)
  t784 = extract<63:56>(v9885)
  t785 = extract<55:48>(v9885)
  t786 = extract<47:40>(v9885)
  t787 = extract<39:32>(v9885)
  t788 = extract<31:24>(v9885)
  t789 = extract<23:16>(v9885)
  t790 = extract<15:8>(v9885)
  t791 = extract<63:56>(v10077)
  t792 = extract<55:48>(v10077)
  t793 = extract<47:40>(v10077)
  t794 = extract<39:32>(v10077)
  t795 = extract<31:24>(v10077)
  t796 = extract<23:16>(v10077)
  t797 = extract<15:8>(v10077)
  t798 = extract<63:56>(v10111)
  t799 = extract<55:48>(v10111)
  t800 = extract<47:40>(v10111)
  t801 = extract<39:32>(v10111)
  t802 = extract<31:24>(v10111)
  t803 = extract<23:16>(v10111)
  t804 = extract<15:8>(v10111)
  t805 = extract<63:56>(v10137)
  t806 = extract<55:48>(v10137)
  t807 = extract<47:40>(v10137)
  t808 = extract<39:32>(v10137)
  t809 = extract<31:24>(v10137)
  t810 = extract<23:16>(v10137)
  t811 = extract<15:8>(v10137)
  t812 = (((v10168 == 0) ? 0x1 : 0x0) & 0xd4)
  t813 = zext<?>(v10333)
  t814 = extract<63:56>(v10372)
  t815 = extract<55:48>(v10372)
  t816 = extract<47:40>(v10372)
  t817 = extract<39:32>(v10372)
  t818 = extract<31:24>(v10372)
  t819 = extract<23:16>(v10372)
  t820 = extract<15:8>(v10372)
  t821 = extract<63:56>(v10407)
  t822 = extract<55:48>(v10407)
  t823 = extract<47:40>(v10407)
  t824 = extract<39:32>(v10407)
  t825 = extract<31:24>(v10407)
  t826 = extract<23:16>(v10407)
  t827 = extract<15:8>(v10407)
  t828 = extract<63:56>(v10442)
  t829 = extract<55:48>(v10442)
  t830 = extract<47:40>(v10442)
  t831 = extract<39:32>(v10442)
  t832 = extract<31:24>(v10442)
  t833 = extract<23:16>(v10442)
  t834 = extract<15:8>(v10442)
  t835 = extract<63:56>(v10546)
  t836 = extract<55:48>(v10546)
  t837 = extract<47:40>(v10546)
  t838 = extract<39:32>(v10546)
  t839 = extract<31:24>(v10546)
  t840 = extract<23:16>(v10546)
  t841 = extract<15:8>(v10546)
  t842 = extract<63:56>(v10641)
  t843 = extract<55:48>(v10641)
  t844 = extract<47:40>(v10641)
  t845 = extract<39:32>(v10641)
  t846 = extract<31:24>(v10641)
  t847 = extract<23:16>(v10641)
  t848 = extract<15:8>(v10641)
  t849 = extract<7:0>(v10961)
  t850 = (0x2 * extract<7:0>(v10961))
  t851 = (0x3 * extract<7:0>(v10961))
  t852 = (0x4 * extract<7:0>(v10961))
  t853 = (0x5 * extract<7:0>(v10961))
  t854 = (0x6 * extract<7:0>(v10961))
  t855 = (0x7 * extract<7:0>(v10961))
  t856 = (0x8 * extract<7:0>(v10961))
  t857 = (0x9 * extract<7:0>(v10961))
  t858 = (0xa * extract<7:0>(v10961))
  t859 = (0xb * extract<7:0>(v10961))
  t860 = (0xc * extract<7:0>(v10961))
  t861 = (0xd * extract<7:0>(v10961))
  t862 = (0xe * extract<7:0>(v10961))
  t863 = (0xf * extract<7:0>(v10961))
  t864 = (0x10 * extract<7:0>(v10961))
  t865 = (0x11 * extract<7:0>(v10961))
  t866 = (0x12 * extract<7:0>(v10961))
  t867 = (0x13 * extract<7:0>(v10961))
  t868 = (0x14 * extract<7:0>(v10961))
  t869 = (0x15 * extract<7:0>(v10961))
  t870 = (0x16 * extract<7:0>(v10961))
  t871 = (0x17 * extract<7:0>(v10961))
  t872 = (0x18 * extract<7:0>(v10961))
  t873 = (0x19 * extract<7:0>(v10961))
  t874 = (0x1a * extract<7:0>(v10961))
  t875 = (0x1b * extract<7:0>(v10961))
  t876 = (0x1c * extract<7:0>(v10961))
  t877 = (0x1d * extract<7:0>(v10961))
  t878 = (0x1e * extract<7:0>(v10961))
  t879 = (0x1f * extract<7:0>(v10961))
  t880 = (0x20 * extract<7:0>(v10961))
  t881 = (0x21 * extract<7:0>(v10961))
  t882 = (0x22 * extract<7:0>(v10961))
  t883 = (0x23 * extract<7:0>(v10961))
  t884 = (0x24 * extract<7:0>(v10961))
  t885 = (0x25 * extract<7:0>(v10961))
  t886 = (0x26 * extract<7:0>(v10961))
  t887 = (0x27 * extract<7:0>(v10961))
  t888 = (0x28 * extract<7:0>(v10961))
  t889 = (0x29 * extract<7:0>(v10961))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400184f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f42be1: mov rbp, rsp
    rbp = v2770;

    // 0x140f42beb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140f42bf3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140f42bfb: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140f42c61: mov rdx, rcx
    rdx = v2903;

    // 0x140f42c64: mov rdi, rsi
    rdi = v2794;

    // 0x140f42c7a: imul rsi, r8
    rsi = v2927;

    // 0x140f42c7e: mov rbx, r8
    rbx = v2901;

    // 0x140f42c88: mov r10, rdi
    r10 = v2907;

    // 0x140f42c9f: mov rdx, rcx
    rdx = v2903;

    // 0x140f42ca9: mov rdi, rdx
    rdi = v3003;

    // 0x140f42cbc: imul r8, rbx
    r8 = v3023;

    // 0x140f42cc6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f42cd5: mov rdi, rcx
    rdi = v3051;

    // 0x140f42d05: add rdi, r8
    rdi = v3075;

    // 0x140f42d08: mov rcx, r10
    rcx = v2960;

    // 0x140f42d42: mov r14, rdi
    r14 = v3094;

    // 0x140f42d49: mov r10, rdi
    r10 = v3094;

    // 0x140f42d72: mov rcx, r12
    rcx = v2673;

    // 0x140f42d8f: mov r12, rdi
    r12 = v3094;

    // 0x140f42dfb: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x140f42e05: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x140f42e10: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x140f42e26: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140f42e2e: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x140f42e3c: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x140f42e4a: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x140f42e58: mov rdi, qword ptr [rcx + 0x120]
    rdi = v2057;

    // 0x140f42e66: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x140f42e74: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140f42e82: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x140f42ec8: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x140f42ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v3104;

    // 0x140f42eea: mov rdi, rsi
    rdi = v3707;

    // 0x140f42f0e: imul rsi, qword ptr [rbp - 0x70]
    rsi = v3747;

    // 0x140f42f13: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x140f42f1d: add rcx, rdi
    rcx = v3715;

    // 0x140f42f38: mov rsi, rdx
    rsi = v3759;

    // 0x140f42f45: mov rdx, rcx
    rdx = v3805;

    // 0x140f42f4b: mov r12, rdx
    r12 = v3815;

    // 0x140f42f4e: mov rdi, rcx
    rdi = v3805;

    // 0x140f42f59: mov rbx, rcx
    rbx = v3805;

    // 0x140f42f65: mov r14, rdi
    r14 = v3826;

    // 0x140f42f9d: mov r8, r10
    r8 = v3922;

    // 0x140f42fa3: mov rdx, r11
    rdx = v3895;

    // 0x140f42fa6: imul rdx, r8
    rdx = v3926;

    // 0x140f42fc0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2854;

    // 0x140f42fc4: imul rdi, r9
    rdi = v3950;

    // 0x140f43010: imul rsi, r9
    rsi = v4043;

    // 0x140f43017: imul r8, qword ptr [rbp - 0x20]
    r8 = v3999;

    // 0x140f4302b: mov rsi, r14
    rsi = v3854;

    // 0x140f43040: mov r9, r10
    r9 = v3922;

    // 0x140f43043: mov rcx, r10
    rcx = v3922;

    // 0x140f43049: imul rcx, r11
    rcx = v4135;

    // 0x140f43066: mov rdi, rsi
    rdi = v4096;

    // 0x140f43077: imul r9, r11
    r9 = v4203;

    // 0x140f4308c: mov rsi, r12
    rsi = v3822;

    // 0x140f430a7: mov r10, qword ptr [rbp - 0x88]
    r10 = v3541;

    // 0x140f430bd: mov rax, rcx
    rax = v4295;

    // 0x140f430c3: mov r10, r11
    r10 = v3895;

    // 0x140f430c6: imul rax, r11
    rax = v4299;

    // 0x140f430de: mov rsi, rdi
    rsi = v4179;

    // 0x140f430ef: mov rax, rcx
    rax = v4295;

    // 0x140f430f5: imul rax, r11
    rax = v4369;

    // 0x140f43109: mov rdx, rbx
    rdx = v3835;

    // 0x140f4312b: imul rbx, r11
    rbx = v4459;

    // 0x140f43147: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3980;

    // 0x140f43174: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x140f4317e: imul r11, r10
    r11 = v4567;

    // 0x140f4318c: imul r13, qword ptr [rbp - 0x18]
    r13 = v4589;

    // 0x140f43197: mov rax, qword ptr [rbp - 0x88]
    rax = v3541;

    // 0x140f4319e: mov edx, eax
    rdx = t1;

    // 0x140f431a0: and edx, r10d
    rdx = t2;

    // 0x140f431a3: lea r8d, [rax + 0x68]
    r8 = t3;

    // 0x140f431a7: and r8d, r10d
    r8 = t4;

    // 0x140f431aa: mov r10, rax
    r10 = v4603;

    // 0x140f431ad: shr rax, 0x1f
    rax = t5;

    // 0x140f431b1: mov esi, eax
    rsi = t6;

    // 0x140f431b9: and esi, r15d
    rsi = t7;

    // 0x140f431bf: adc eax, 0
    rax = t8;

    // 0x140f431c2: mov edx, eax
    rdx = t8;

    // 0x140f431c4: shl rax, 0x1f
    rax = t9;

    // 0x140f431c8: or r8, rax
    r8 = t10;

    // 0x140f431cb: and edx, r15d
    rdx = t11;

    // 0x140f431ce: shr r10, 0x3e
    r10 = t12;

    // 0x140f431d4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4143;

    // 0x140f431db: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4113;

    // 0x140f431e2: mov rdx, qword ptr [rdx + rsi]
    rdx = v4065;

    // 0x140f431ed: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4211;

    // 0x140f431f4: mov rdx, qword ptr [rdx + r14]
    rdx = v4065;

    // 0x140f431ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4309;

    // 0x140f43206: mov rdx, qword ptr [rdx + r12]
    rdx = v4065;

    // 0x140f43211: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4377;

    // 0x140f43218: mov rdx, qword ptr [rdx + r9]
    rdx = v4065;

    // 0x140f43223: mov rdx, qword ptr [rbx + rdi]
    rdx = v4065;

    // 0x140f43232: mov rsi, qword ptr [r13 + rcx]
    rsi = v4065;

    // 0x140f43237: adc r10b, 0
    r10 = t13;

    // 0x140f4323b: movzx eax, r10b
    rax = t14;

    // 0x140f4323f: shl rax, 0x3e
    rax = t15;

    // 0x140f4324d: and r8, rcx
    r8 = t16;

    // 0x140f43254: sub r8, rcx
    r8 = t17;

    // 0x140f43257: add r8, rax
    r8 = t18;

    // 0x140f4325a: imul r8, qword ptr [rbp - 0x58]
    r8 = v4822;

    // 0x140f4325f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x140f4327e: sub rax, r8
    rax = t19;

    // 0x140f4328b: add rcx, rax
    rcx = t20;

    // 0x140f4328e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4882;

    // 0x140f43293: add rcx, r8
    rcx = t21;

    // 0x140f43296: lea rax, [rcx + rbp]
    rax = t22;

    // 0x140f4329a: add rax, -0x38
    rax = t23;

    // 0x140f432a5: neg rcx
    rcx = t24;

    // 0x140f432a8: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4923;

    // 0x140f432c5: mov r8, rdx
    r8 = v4954;

    // 0x140f432f5: mov r9, rsi
    r9 = v4782;

    // 0x140f432f8: mov rbx, rsi
    rbx = v4782;

    // 0x140f4338f: mov rbx, r9
    rbx = v5246;

    // 0x140f433ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v2796;

    // 0x140f4341d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2854;

    // 0x140f43421: imul rcx, rsi
    rcx = v5437;

    // 0x140f4342f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3835;

    // 0x140f4344b: mov r13, qword ptr [rbp - 0x28]
    r13 = v4179;

    // 0x140f43476: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2907;

    // 0x140f4347a: mov rax, rdx
    rax = v5536;

    // 0x140f43480: mov r9, rcx
    r9 = v5510;

    // 0x140f43499: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3895;

    // 0x140f4349d: imul r8, rdi
    r8 = v5561;

    // 0x140f434ac: mov r10, rbx
    r10 = v5597;

    // 0x140f434b5: imul r10, rsi
    r10 = v5609;

    // 0x140f434e8: mov rax, rdx
    rax = v5536;

    // 0x140f43502: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4836;

    // 0x140f43519: imul rcx, rdi
    rcx = v5731;

    // 0x140f4351d: mov r10, rdi
    r10 = v5580;

    // 0x140f43520: mov rax, rbx
    rax = v5597;

    // 0x140f4352a: mov rdi, rax
    rdi = v5758;

    // 0x140f4355a: mov r15, r11
    r15 = v5407;

    // 0x140f43560: mov r9, rsi
    r9 = v5445;

    // 0x140f43563: imul rcx, rsi
    rcx = v5795;

    // 0x140f43581: mov r14, rcx
    r14 = v5857;

    // 0x140f43584: mov r11, qword ptr [rbp - 0x40]
    r11 = v3707;

    // 0x140f4358c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3647;

    // 0x140f435b1: mov rdx, rbx
    rdx = v5916;

    // 0x140f435bb: mov rcx, rdx
    rcx = v5929;

    // 0x140f435c2: mov rax, rdx
    rax = v5929;

    // 0x140f435d9: mov r8, rbx
    r8 = v5916;

    // 0x140f435e3: mov rcx, r8
    rcx = v5976;

    // 0x140f435ea: mov rdx, r8
    rdx = v5976;

    // 0x140f4360c: mov rdi, rbx
    rdi = v5916;

    // 0x140f43616: mov rcx, rdi
    rcx = v6038;

    // 0x140f4361d: mov r8, rdi
    r8 = v6038;

    // 0x140f4364b: imul r12, r10
    r12 = v5702;

    // 0x140f43653: mov rax, qword ptr [rbp - 0x10]
    rax = v5597;

    // 0x140f4365d: imul rax, r9
    rax = v6128;

    // 0x140f43665: mov r13, r9
    r13 = v5822;

    // 0x140f43668: imul r14, qword ptr [rbp - 0x20]
    r14 = v5865;

    // 0x140f43697: mov rcx, rbx
    rcx = v6202;

    // 0x140f4369e: mov rdi, rbx
    rdi = v6202;

    // 0x140f436d4: mov rax, qword ptr [rbp - 0x128]
    rax = v3677;

    // 0x140f436db: add rax, rcx
    rax = v6285;

    // 0x140f436fa: mov r14, qword ptr [rbp - 0x138]
    r14 = v3051;

    // 0x140f43701: mov rdx, r14
    rdx = v6326;

    // 0x140f43707: mov rax, r14
    rax = v6326;

    // 0x140f43718: mov rdi, rsi
    rdi = v6353;

    // 0x140f4372a: add rdi, rcx
    rdi = v6366;

    // 0x140f43734: mov rbx, rcx
    rbx = v6389;

    // 0x140f4373b: add rbx, rdi
    rbx = v6381;

    // 0x140f43758: mov r9, rbx
    r9 = v6402;

    // 0x140f4375e: mov r12, rbx
    r12 = v6402;

    // 0x140f43761: add rbx, r8
    rbx = v6426;

    // 0x140f43764: add r9, r9
    r9 = v6430;

    // 0x140f43767: mov r8, rbx
    r8 = v6439;

    // 0x140f4376a: sub rbx, r9
    rbx = v6439;

    // 0x140f43780: imul r11, r13
    r11 = v6316;

    // 0x140f437b8: mov rdx, r15
    rdx = v6419;

    // 0x140f437eb: mov rax, qword ptr [rbp - 0xc8]
    rax = v4904;

    // 0x140f437f2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4931;

    // 0x140f437f9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5451;

    // 0x140f4381b: mov rax, qword ptr [rbp - 0x68]
    rax = v3104;

    // 0x140f43825: mov rcx, rax
    rcx = v6744;

    // 0x140f4384c: imul rax, qword ptr [rbp - 0x20]
    rax = v6764;

    // 0x140f4385e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3835;

    // 0x140f43862: mov rdx, r8
    rdx = v6812;

    // 0x140f4386c: mov rcx, rdx
    rcx = v6823;

    // 0x140f43873: mov r9, rdx
    r9 = v6823;

    // 0x140f43887: mov rdi, r8
    rdi = v6812;

    // 0x140f4388a: mov r10, r8
    r10 = v6812;

    // 0x140f43894: mov rcx, rdi
    rcx = v6865;

    // 0x140f4389b: mov r8, rdi
    r8 = v6865;

    // 0x140f438cd: mov rsi, r10
    rsi = v6856;

    // 0x140f438d7: mov rcx, rsi
    rcx = v6944;

    // 0x140f438de: mov rdi, rsi
    rdi = v6944;

    // 0x140f43909: mov rdi, r10
    rdi = v6856;

    // 0x140f43913: mov rcx, rdi
    rcx = v7011;

    // 0x140f4391a: mov r8, rdi
    r8 = v7011;

    // 0x140f43941: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5510;

    // 0x140f43948: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5582;

    // 0x140f43953: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5617;

    // 0x140f4395a: mov rcx, qword ptr [rdx + rcx]
    rcx = v6680;

    // 0x140f43962: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5655;

    // 0x140f43966: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6103;

    // 0x140f4396e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6136;

    // 0x140f43972: mov rcx, qword ptr [rdx + rcx]
    rcx = v6680;

    // 0x140f4398b: mov rsi, r10
    rsi = v6856;

    // 0x140f43995: mov rcx, rsi
    rcx = v7136;

    // 0x140f4399c: mov rdi, rsi
    rdi = v7136;

    // 0x140f439a6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5828;

    // 0x140f439ad: mov r8, qword ptr [rbp - 0x48]
    r8 = v6153;

    // 0x140f439dd: mov r13, qword ptr [rbp - 0x80]
    r13 = v3528;

    // 0x140f439e1: mov rdi, r13
    rdi = v7219;

    // 0x140f439e4: xor rdi, rsi
    rdi = t25;

    // 0x140f439e7: imul rdi, rsi
    rdi = t26;

    // 0x140f439eb: mov rcx, rdi
    rcx = v7230;

    // 0x140f439ee: shr rcx, 0x3c
    rcx = t27;

    // 0x140f439f2: mov rdx, rdi
    rdx = v7230;

    // 0x140f439f5: shr rdx, 0x20
    rdx = t28;

    // 0x140f439f9: shr rdx, cl
    rdx = t29;

    // 0x140f43a03: xor rdx, rdi
    rdx = t30;

    // 0x140f43a06: imul rdx, rsi
    rdx = t31;

    // 0x140f43a14: mov rdi, r13
    rdi = v7219;

    // 0x140f43a17: xor rdi, rsi
    rdi = t32;

    // 0x140f43a1a: imul rdi, rsi
    rdi = t33;

    // 0x140f43a1e: mov rcx, rdi
    rcx = v7292;

    // 0x140f43a21: shr rcx, 0x3c
    rcx = t34;

    // 0x140f43a25: mov rax, rdi
    rax = v7292;

    // 0x140f43a28: shr rax, 0x20
    rax = t35;

    // 0x140f43a2c: shr rax, cl
    rax = t36;

    // 0x140f43a2f: xor rax, rdi
    rax = t37;

    // 0x140f43a32: imul rax, rsi
    rax = t38;

    // 0x140f43a36: xor rax, rdx
    rax = t39;

    // 0x140f43a43: mov rdi, r13
    rdi = v7219;

    // 0x140f43a46: mov r15, r13
    r15 = v7219;

    // 0x140f43a49: xor rdi, rsi
    rdi = t40;

    // 0x140f43a4c: imul rdi, rsi
    rdi = t41;

    // 0x140f43a50: mov rcx, rdi
    rcx = v7352;

    // 0x140f43a53: shr rcx, 0x3c
    rcx = t42;

    // 0x140f43a57: mov r8, rdi
    r8 = v7352;

    // 0x140f43a5a: shr r8, 0x20
    r8 = t43;

    // 0x140f43a5e: shr r8, cl
    r8 = t44;

    // 0x140f43a6b: xor rcx, rax
    rcx = t45;

    // 0x140f43a6e: xor r8, rdi
    r8 = t46;

    // 0x140f43a71: imul r8, rsi
    r8 = t47;

    // 0x140f43a75: xor r8, rdx
    r8 = t48;

    // 0x140f43a82: xor rax, r8
    rax = t49;

    // 0x140f43a85: or rax, rcx
    rax = t50;

    // 0x140f43a92: mov rdi, r13
    rdi = v7219;

    // 0x140f43a95: xor rdi, rsi
    rdi = t51;

    // 0x140f43a98: imul rdi, rsi
    rdi = t52;

    // 0x140f43a9c: mov rcx, rdi
    rcx = v7435;

    // 0x140f43a9f: shr rcx, 0x3c
    rcx = t53;

    // 0x140f43aa3: mov r8, rdi
    r8 = v7435;

    // 0x140f43aa6: shr r8, 0x20
    r8 = t54;

    // 0x140f43aaa: shr r8, cl
    r8 = t55;

    // 0x140f43aad: xor r8, rdi
    r8 = t56;

    // 0x140f43ab0: imul r8, rsi
    r8 = t57;

    // 0x140f43ab4: xor r8, rdx
    r8 = t58;

    // 0x140f43ac1: xor rcx, r8
    rcx = t59;

    // 0x140f43ac4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x140f43aca: mov r8, qword ptr [rbp - 0x58]
    r8 = v3895;

    // 0x140f43adf: sub r13, r14
    r13 = v7515;

    // 0x140f43ae9: imul r13, rsi
    r13 = v7525;

    // 0x140f43af1: or rcx, rax
    rcx = t60;

    // 0x140f43af9: sete al
    rax = t61;

    // 0x140f43afc: and eax, r8d
    rax = t62;

    // 0x140f43aff: mov r11, rax
    r11 = v7560;

    // 0x140f43b10: mov rsi, r15
    rsi = v7343;

    // 0x140f43b13: xor rsi, rax
    rsi = t63;

    // 0x140f43b16: imul rsi, rax
    rsi = t64;

    // 0x140f43b1a: mov rcx, rsi
    rcx = v7591;

    // 0x140f43b1d: shr rcx, 0x3c
    rcx = t65;

    // 0x140f43b21: mov rdi, rsi
    rdi = v7591;

    // 0x140f43b24: shr rdi, 0x20
    rdi = t66;

    // 0x140f43b28: shr rdi, cl
    rdi = t67;

    // 0x140f43b2b: xor rdi, rsi
    rdi = t68;

    // 0x140f43b2e: imul rdi, rax
    rdi = t69;

    // 0x140f43b32: xor rdi, rdx
    rdi = t70;

    // 0x140f43b35: mov rax, qword ptr [rbp - 0x150]
    rax = v3476;

    // 0x140f43b3c: add rax, r14
    rax = v7638;

    // 0x140f43b43: add r14, r13
    r14 = v7533;

    // 0x140f43b46: sub rdi, r14
    rdi = t71;

    // 0x140f43b53: add r12, rdi
    r12 = t72;

    // 0x140f43b60: mov r10, qword ptr [rbp - 0x120]
    r10 = v3606;

    // 0x140f43b67: mov rdi, r10
    rdi = v7687;

    // 0x140f43b6a: xor rdi, rdx
    rdi = t73;

    // 0x140f43b6d: imul rdi, rdx
    rdi = t74;

    // 0x140f43b71: mov rcx, rdi
    rcx = v7698;

    // 0x140f43b74: shr rcx, 0x3c
    rcx = t75;

    // 0x140f43b78: mov rsi, rdi
    rsi = v7698;

    // 0x140f43b7b: shr rsi, 0x20
    rsi = t76;

    // 0x140f43b7f: shr rsi, cl
    rsi = t77;

    // 0x140f43b82: xor rsi, rdi
    rsi = t78;

    // 0x140f43b8f: mov r9, r10
    r9 = v7687;

    // 0x140f43b92: mov rax, r10
    rax = v7687;

    // 0x140f43b95: xor r9, r8
    r9 = t79;

    // 0x140f43b98: imul r9, r8
    r9 = t80;

    // 0x140f43b9c: mov rcx, r9
    rcx = v7747;

    // 0x140f43b9f: shr rcx, 0x3c
    rcx = t81;

    // 0x140f43ba3: mov rdi, r9
    rdi = v7747;

    // 0x140f43ba6: shr rdi, 0x20
    rdi = t82;

    // 0x140f43baa: shr rdi, cl
    rdi = t83;

    // 0x140f43bad: imul rsi, rdx
    rsi = t84;

    // 0x140f43bb1: xor rdi, r9
    rdi = t85;

    // 0x140f43bb4: imul rdi, r8
    rdi = t86;

    // 0x140f43bb8: xor rdi, rsi
    rdi = t87;

    // 0x140f43bc5: mov r8, r10
    r8 = v7687;

    // 0x140f43bc8: xor r8, rdx
    r8 = t88;

    // 0x140f43bcb: imul r8, rdx
    r8 = t89;

    // 0x140f43bcf: mov rcx, r8
    rcx = v7809;

    // 0x140f43bd2: shr rcx, 0x3c
    rcx = t90;

    // 0x140f43bd6: mov r9, r8
    r9 = v7809;

    // 0x140f43bd9: shr r9, 0x20
    r9 = t91;

    // 0x140f43bdd: shr r9, cl
    r9 = t92;

    // 0x140f43bea: xor rcx, rdi
    rcx = t93;

    // 0x140f43bed: mov r10, rcx
    r10 = v7840;

    // 0x140f43bf7: xor r9, r8
    r9 = t94;

    // 0x140f43bfa: imul r9, rdx
    r9 = t95;

    // 0x140f43bfe: xor r9, rsi
    r9 = t96;

    // 0x140f43c0b: xor r8, r9
    r8 = t97;

    // 0x140f43c15: imul r12, r11
    r12 = t98;

    // 0x140f43c20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x140f43c28: add r14, r12
    r14 = t99;

    // 0x140f43c35: sub r13, r14
    r13 = t100;

    // 0x140f43c3f: imul r13, rcx
    r13 = v7934;

    // 0x140f43c43: mov rcx, r10
    rcx = v7847;

    // 0x140f43c46: or rcx, r8
    rcx = t101;

    // 0x140f43c49: sete bl
    rbx = t102;

    // 0x140f43c4c: and bl, dil
    rbx = t103;

    // 0x140f43c59: mov r8, rax
    r8 = v7738;

    // 0x140f43c5c: xor r8, rdi
    r8 = t104;

    // 0x140f43c5f: imul r8, rdi
    r8 = t105;

    // 0x140f43c63: mov rcx, r8
    rcx = v7988;

    // 0x140f43c66: shr rcx, 0x3c
    rcx = t106;

    // 0x140f43c6a: mov r9, r8
    r9 = v7988;

    // 0x140f43c6d: shr r9, 0x20
    r9 = t107;

    // 0x140f43c71: shr r9, cl
    r9 = t108;

    // 0x140f43c74: xor r9, r8
    r9 = t109;

    // 0x140f43c77: imul r9, rdi
    r9 = t110;

    // 0x140f43c7b: xor r9, rsi
    r9 = t111;

    // 0x140f43c88: xor rcx, r9
    rcx = t112;

    // 0x140f43c97: sete dil
    rdi = t113;

    // 0x140f43c9b: movzx ecx, bl
    rcx = t114;

    // 0x140f43c9e: and edi, ecx
    rdi = t115;

    // 0x140f43ca0: mov rdx, rdi
    rdx = v8064;

    // 0x140f43cb1: mov r8, rax
    r8 = v7738;

    // 0x140f43cb4: xor r8, rdi
    r8 = t116;

    // 0x140f43cb7: imul r8, rdi
    r8 = t117;

    // 0x140f43cbb: mov rcx, r8
    rcx = v8095;

    // 0x140f43cbe: shr rcx, 0x3c
    rcx = t118;

    // 0x140f43cc2: mov r9, r8
    r9 = v8095;

    // 0x140f43cc5: shr r9, 0x20
    r9 = t119;

    // 0x140f43cc9: shr r9, cl
    r9 = t120;

    // 0x140f43ccc: xor r9, r8
    r9 = t121;

    // 0x140f43ccf: imul r9, rdi
    r9 = t122;

    // 0x140f43cd3: xor r9, rsi
    r9 = t123;

    // 0x140f43cdd: mov rcx, r9
    rcx = v8135;

    // 0x140f43ce0: sub rcx, r14
    rcx = t124;

    // 0x140f43ce3: sub rcx, r13
    rcx = t125;

    // 0x140f43cf0: add rsi, rcx
    rsi = t126;

    // 0x140f43cfd: mov rax, r15
    rax = v7343;

    // 0x140f43d00: mov r10, r15
    r10 = v7343;

    // 0x140f43d03: xor r10, r9
    r10 = t127;

    // 0x140f43d06: imul r10, r9
    r10 = t128;

    // 0x140f43d0a: mov rcx, r10
    rcx = v8194;

    // 0x140f43d0d: shr rcx, 0x3c
    rcx = t129;

    // 0x140f43d11: mov r11, r10
    r11 = v8194;

    // 0x140f43d14: shr r11, 0x20
    r11 = t130;

    // 0x140f43d18: shr r11, cl
    r11 = t131;

    // 0x140f43d1b: imul rsi, rdx
    rsi = t132;

    // 0x140f43d1f: lea rdi, [rsi + r13]
    rdi = t133;

    // 0x140f43d2d: sub r8, r14
    r8 = t134;

    // 0x140f43d30: sub r8, rdi
    r8 = t135;

    // 0x140f43d33: xor r11, r10
    r11 = t136;

    // 0x140f43d36: imul r11, r9
    r11 = t137;

    // 0x140f43d44: mov rbx, r15
    rbx = v7343;

    // 0x140f43d47: xor rbx, r10
    rbx = t138;

    // 0x140f43d4a: imul rbx, r10
    rbx = t139;

    // 0x140f43d4e: mov rcx, rbx
    rcx = v8269;

    // 0x140f43d51: shr rcx, 0x3c
    rcx = t140;

    // 0x140f43d55: mov r9, rbx
    r9 = v8269;

    // 0x140f43d58: shr r9, 0x20
    r9 = t141;

    // 0x140f43d5c: shr r9, cl
    r9 = t142;

    // 0x140f43d5f: xor r9, rbx
    r9 = t143;

    // 0x140f43d62: imul r9, r10
    r9 = t144;

    // 0x140f43d66: xor r11, r9
    r11 = t145;

    // 0x140f43d73: xor r10, r11
    r10 = t146;

    // 0x140f43d80: xor r15, rbx
    r15 = t147;

    // 0x140f43d83: imul r15, rbx
    r15 = t148;

    // 0x140f43d87: mov rcx, r15
    rcx = v8334;

    // 0x140f43d8a: shr rcx, 0x3c
    rcx = t149;

    // 0x140f43d8e: mov r11, r15
    r11 = v8334;

    // 0x140f43d91: shr r11, 0x20
    r11 = t150;

    // 0x140f43d95: shr r11, cl
    r11 = t151;

    // 0x140f43d98: xor r11, r15
    r11 = t152;

    // 0x140f43d9b: imul r11, rbx
    r11 = t153;

    // 0x140f43d9f: xor r11, r9
    r11 = t154;

    // 0x140f43dac: mov r15, rax
    r15 = v8183;

    // 0x140f43daf: xor r15, rbx
    r15 = t155;

    // 0x140f43db2: imul r15, rbx
    r15 = t156;

    // 0x140f43db6: mov rcx, r15
    rcx = v8392;

    // 0x140f43db9: shr rcx, 0x3c
    rcx = t157;

    // 0x140f43dbd: mov r12, r15
    r12 = v8392;

    // 0x140f43dc0: shr r12, 0x20
    r12 = t158;

    // 0x140f43dc4: shr r12, cl
    r12 = t159;

    // 0x140f43dd1: xor rcx, r11
    rcx = t160;

    // 0x140f43dd4: or rcx, r10
    rcx = t161;

    // 0x140f43dd7: xor r12, r15
    r12 = t162;

    // 0x140f43dda: imul r12, rbx
    r12 = t163;

    // 0x140f43dde: xor r12, r9
    r12 = t164;

    // 0x140f43deb: xor r10, r12
    r10 = t165;

    // 0x140f43dee: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140f43df5: mov r11, qword ptr [rbp - 0x20]
    r11 = v2824;

    // 0x140f43dff: imul r8, rbx
    r8 = v8239;

    // 0x140f43e03: or r10, rcx
    r10 = t166;

    // 0x140f43e0b: sete cl
    rcx = t167;

    // 0x140f43e0e: and ecx, r11d
    rcx = t168;

    // 0x140f43e11: mov r12, rcx
    r12 = v8495;

    // 0x140f43e1e: xor rax, r10
    rax = t169;

    // 0x140f43e21: imul rax, r10
    rax = t170;

    // 0x140f43e25: mov rcx, rax
    rcx = v8513;

    // 0x140f43e28: shr rcx, 0x3c
    rcx = t171;

    // 0x140f43e2c: mov r11, rax
    r11 = v8513;

    // 0x140f43e2f: shr r11, 0x20
    r11 = t172;

    // 0x140f43e33: shr r11, cl
    r11 = t173;

    // 0x140f43e36: xor r11, rax
    r11 = t174;

    // 0x140f43e39: imul r11, r10
    r11 = t175;

    // 0x140f43e3d: xor r11, r9
    r11 = t176;

    // 0x140f43e47: sub r11, r14
    r11 = t177;

    // 0x140f43e4a: sub r11, r13
    r11 = t178;

    // 0x140f43e4d: sub r11, rsi
    r11 = t179;

    // 0x140f43e50: sub r11, r8
    r11 = t180;

    // 0x140f43e5d: add rdx, r11
    rdx = t181;

    // 0x140f43e60: mov r13, qword ptr [rbp - 0x28]
    r13 = v7533;

    // 0x140f43e68: add r13, qword ptr [rbp - 0x90]
    r13 = t182;

    // 0x140f43e6f: add r13, rdi
    r13 = t183;

    // 0x140f43e72: add r13, r8
    r13 = t184;

    // 0x140f43e75: imul rdx, r12
    rdx = t185;

    // 0x140f43e83: add r13, rax
    r13 = t186;

    // 0x140f43e86: mov rax, r15
    rax = v8464;

    // 0x140f43e91: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f43e98: add r13, rdx
    r13 = t187;

    // 0x140f43eac: mov rdi, r15
    rdi = v8464;

    // 0x140f43eaf: mov r11, qword ptr [rbp - 0x60]
    r11 = v2792;

    // 0x140f43ecd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3489;

    // 0x140f43ed4: mov rdx, r8
    rdx = v8741;

    // 0x140f43ed7: imul rdx, rcx
    rdx = t188;

    // 0x140f43edb: mov r9, rsi
    r9 = v8682;

    // 0x140f43ede: add r9, rdx
    r9 = t189;

    // 0x140f43ee1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7560;

    // 0x140f43ee5: or rsi, qword ptr [rbp - 0x10]
    rsi = t190;

    // 0x140f43ee9: imul r9, rsi
    r9 = t191;

    // 0x140f43eed: mov r14, rsi
    r14 = v8761;

    // 0x140f43ef0: mov rsi, rdx
    rsi = v8745;

    // 0x140f43ef3: sub rsi, r9
    rsi = t192;

    // 0x140f43ef6: mov r15, r9
    r15 = v8768;

    // 0x140f43ef9: add rax, rsi
    rax = t193;

    // 0x140f43efc: mov r13, qword ptr [rbp - 0x48]
    r13 = v7942;

    // 0x140f43f00: imul rax, r13
    rax = v8786;

    // 0x140f43f11: lea rdi, [r9 + rax]
    rdi = t194;

    // 0x140f43f15: sub rdx, rdi
    rdx = t195;

    // 0x140f43f1c: add rsi, rdx
    rsi = t196;

    // 0x140f43f22: imul rcx, r8
    rcx = t197;

    // 0x140f43f26: sub rcx, rdi
    rcx = t198;

    // 0x140f43f29: mov r10, qword ptr [rbp - 0x18]
    r10 = v8064;

    // 0x140f43f2d: imul rcx, r10
    rcx = t199;

    // 0x140f43f31: sub rsi, rcx
    rsi = t200;

    // 0x140f43f3e: add rdx, rsi
    rdx = t201;

    // 0x140f43f4b: imul rsi, r8
    rsi = t202;

    // 0x140f43f4f: mov r9, r8
    r9 = v8741;

    // 0x140f43f5c: imul r8, r9
    r8 = t203;

    // 0x140f43f60: sub r8, rdi
    r8 = t204;

    // 0x140f43f63: add r15, rsi
    r15 = t205;

    // 0x140f43f66: add r15, rax
    r15 = t206;

    // 0x140f43f69: sub r8, rcx
    r8 = t207;

    // 0x140f43f6c: add r15, rcx
    r15 = t208;

    // 0x140f43f6f: imul rdx, rbx
    rdx = v8870;

    // 0x140f43f73: sub r8, rdx
    r8 = t209;

    // 0x140f43f76: add r15, rdx
    r15 = t210;

    // 0x140f43f79: imul r8, r12
    r8 = t211;

    // 0x140f43f7d: add r15, r8
    r15 = t212;

    // 0x140f43f87: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f43f8e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3502;

    // 0x140f43f95: sub rax, rdx
    rax = t213;

    // 0x140f43f9c: imul rax, r14
    rax = t214;

    // 0x140f43fa0: mov rsi, r10
    rsi = v8854;

    // 0x140f43fa3: mov r15, r13
    r15 = v8794;

    // 0x140f43fa6: or rsi, r13
    rsi = t215;

    // 0x140f43fb0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3515;

    // 0x140f43fb7: mov r8, rcx
    r8 = v9024;

    // 0x140f43fba: sub r8, rdx
    r8 = t216;

    // 0x140f43fbd: sub r8, rax
    r8 = t217;

    // 0x140f43fc0: imul r8, rsi
    r8 = t218;

    // 0x140f43fc4: add r8, rax
    r8 = t219;

    // 0x140f43fc7: add rdx, r8
    rdx = t220;

    // 0x140f43fca: mov rax, r12
    rax = v8502;

    // 0x140f43fd1: or rax, rbx
    rax = t221;

    // 0x140f43fdb: neg r8
    r8 = t222;

    // 0x140f43fde: imul r8, rax
    r8 = t223;

    // 0x140f43fe2: add r8, rdx
    r8 = t224;

    // 0x140f43fec: mov rax, rcx
    rax = v9024;

    // 0x140f43fef: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4767;

    // 0x140f43ffc: or r15, r10
    r15 = t225;

    // 0x140f43fff: or r15, r14
    r15 = t226;

    // 0x140f44002: mov rdx, r15
    rdx = v9152;

    // 0x140f44005: or rdx, r12
    rdx = t227;

    // 0x140f44008: imul rax, rdx
    rax = t228;

    // 0x140f4400c: mov rdi, rdx
    rdi = v9161;

    // 0x140f44016: add rax, rcx
    rax = t229;

    // 0x140f44020: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3541;

    // 0x140f44027: mov rax, rcx
    rax = v9204;

    // 0x140f4402a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4754;

    // 0x140f44031: sub rax, rdx
    rax = t230;

    // 0x140f44034: imul rax, r15
    rax = t231;

    // 0x140f44042: imul rsi, rcx
    rsi = t232;

    // 0x140f44046: sub rsi, rdx
    rsi = t233;

    // 0x140f44049: sub rsi, rax
    rsi = t234;

    // 0x140f4404c: imul rsi, r12
    rsi = t235;

    // 0x140f44057: add rsi, rax
    rsi = t236;

    // 0x140f4405a: add rsi, rdx
    rsi = t237;

    // 0x140f44064: imul r15, r11
    r15 = t238;

    // 0x140f44072: imul rax, r15
    rax = t239;

    // 0x140f44076: add rax, qword ptr [rbp - 0x70]
    rax = t240;

    // 0x140f44092: imul r15, rdx
    r15 = t241;

    // 0x140f44096: add r15, rcx
    r15 = t242;

    // 0x140f44099: imul r15, r12
    r15 = t243;

    // 0x140f4409d: add r15, rax
    r15 = t244;

    // 0x140f440a0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x140f440a6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3606;

    // 0x140f440ad: or eax, edx
    rax = t245;

    // 0x140f440af: lea ecx, [rsi + rdx]
    rcx = t246;

    // 0x140f440b2: mov r8, rdx
    r8 = v9340;

    // 0x140f440b5: mov ebx, ecx
    rbx = t246;

    // 0x140f440b7: sub ecx, eax
    rcx = t247;

    // 0x140f440b9: mov rax, qword ptr [rbp - 0x80]
    rax = v3528;

    // 0x140f440bd: sub rax, rsi
    rax = t248;

    // 0x140f440c0: imul rax, rdi
    rax = t249;

    // 0x140f440c4: add rax, rsi
    rax = t250;

    // 0x140f440d5: mov r9, qword ptr [rbp - 0x140]
    r9 = v3554;

    // 0x140f440dc: imul rdx, r9
    rdx = t251;

    // 0x140f440ee: imul r9, r10
    r9 = t252;

    // 0x140f440fb: and ebx, edx
    rbx = t253;

    // 0x140f440fd: and ecx, edx
    rcx = t254;

    // 0x140f440ff: mov r13, rsi
    r13 = v9336;

    // 0x140f44102: mov rdi, rsi
    rdi = v9336;

    // 0x140f44115: mov rdx, r8
    rdx = v9353;

    // 0x140f44118: mov r11, r8
    r11 = v9353;

    // 0x140f4411b: shr rdx, 0x1f
    rdx = t255;

    // 0x140f4411f: lea r8d, [rdx + r13]
    r8 = t256;

    // 0x140f44123: or r13d, edx
    r13 = t257;

    // 0x140f4412a: seta sil
    rsi = t258;

    // 0x140f44132: seta al
    rax = t259;

    // 0x140f44135: add r8d, esi
    r8 = t260;

    // 0x140f44138: mov ebx, r8d
    rbx = t260;

    // 0x140f4413b: and ebx, r14d
    rbx = t261;

    // 0x140f4413e: sub r8d, r13d
    r8 = t262;

    // 0x140f44141: sub r8d, eax
    r8 = t263;

    // 0x140f44144: and r14d, r8d
    r14 = t264;

    // 0x140f44147: shl r8, 0x1f
    r8 = t265;

    // 0x140f4414b: or rcx, r8
    rcx = t266;

    // 0x140f44152: mov r8, r11
    r8 = v9475;

    // 0x140f44155: shr r8, 0x3e
    r8 = t267;

    // 0x140f4415c: or r11b, r8b
    r11 = t268;

    // 0x140f44162: seta r12b
    r12 = t269;

    // 0x140f44166: add edx, esi
    rdx = t270;

    // 0x140f4416e: sete dl
    rdx = t271;

    // 0x140f44171: and sil, dl
    rsi = t272;

    // 0x140f44174: or sil, r12b
    rsi = t273;

    // 0x140f4417a: seta dl
    rdx = t274;

    // 0x140f4417d: add r13d, eax
    r13 = t275;

    // 0x140f44180: neg r13d
    r13 = t276;

    // 0x140f4418a: sete bl
    rbx = t277;

    // 0x140f4418d: add dil, r8b
    rdi = t278;

    // 0x140f44190: add dil, sil
    rdi = t279;

    // 0x140f44193: and al, bl
    rax = t280;

    // 0x140f44195: or al, dl
    rax = t281;

    // 0x140f44197: add al, r11b
    rax = t282;

    // 0x140f4419a: sub dil, al
    rdi = t283;

    // 0x140f4419d: movzx eax, dil
    rax = t284;

    // 0x140f441a1: shl rax, 0x3e
    rax = t285;

    // 0x140f441af: and rcx, rsi
    rcx = t286;

    // 0x140f441b2: add rcx, r9
    rcx = t287;

    // 0x140f441b5: add rcx, rax
    rcx = t288;

    // 0x140f441b8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8772;

    // 0x140f441bc: imul rcx, rbx
    rcx = t289;

    // 0x140f441c0: mov r11, qword ptr [rbp - 0x178]
    r11 = v5418;

    // 0x140f441c7: add r9, r11
    r9 = t290;

    // 0x140f441ca: sub r9, rcx
    r9 = t291;

    // 0x140f441cd: mov r13, qword ptr [rbp - 0x160]
    r13 = v9006;

    // 0x140f441d4: imul r9, r13
    r9 = t292;

    // 0x140f441d8: add r9, rcx
    r9 = t293;

    // 0x140f441de: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3554;

    // 0x140f441e5: imul r10, rcx
    r10 = t294;

    // 0x140f441f3: imul rax, rcx
    rax = t295;

    // 0x140f441f7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9403;

    // 0x140f441fb: add rcx, r9
    rcx = t296;

    // 0x140f441fe: sub r10, r9
    r10 = t297;

    // 0x140f44201: sub rax, r9
    rax = t298;

    // 0x140f44204: mov r9, qword ptr [rbp - 0x40]
    r9 = v8477;

    // 0x140f44208: imul r10, r9
    r10 = v9841;

    // 0x140f4420c: add rcx, r10
    rcx = t299;

    // 0x140f4420f: sub rax, r10
    rax = t300;

    // 0x140f44212: mov r14, qword ptr [rbp - 0x158]
    r14 = v8502;

    // 0x140f44219: imul rax, r14
    rax = t301;

    // 0x140f4421d: add rax, rcx
    rax = t302;

    // 0x140f4422a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3541;

    // 0x140f44231: imul rdx, rdi
    rdx = t303;

    // 0x140f4423f: imul rcx, rdi
    rcx = t304;

    // 0x140f44243: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5102;

    // 0x140f4424e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4954;

    // 0x140f4425b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5246;

    // 0x140f4426d: add rdi, rcx
    rdi = t305;

    // 0x140f44270: add rdi, rsi
    rdi = v9951;

    // 0x140f44273: imul rdi, rbx
    rdi = t306;

    // 0x140f44277: add rdx, rdi
    rdx = t307;

    // 0x140f4427a: mov rsi, r11
    rsi = v9780;

    // 0x140f4427d: add rsi, rcx
    rsi = t308;

    // 0x140f44280: sub rsi, rdi
    rsi = t309;

    // 0x140f44283: sub rcx, rdi
    rcx = t310;

    // 0x140f44286: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6716;

    // 0x140f4428d: add rdi, rcx
    rdi = t311;

    // 0x140f44290: add rcx, qword ptr [rbp - 0x138]
    rcx = v9997;

    // 0x140f44297: imul rsi, r13
    rsi = t312;

    // 0x140f4429b: add rdx, rsi
    rdx = t313;

    // 0x140f4429e: sub rdi, rsi
    rdi = t314;

    // 0x140f442a1: sub rcx, rsi
    rcx = t315;

    // 0x140f442a4: imul rdi, r9
    rdi = v10035;

    // 0x140f442a8: add rdx, rdi
    rdx = t316;

    // 0x140f442ab: sub rcx, rdi
    rcx = t317;

    // 0x140f442ae: imul rcx, r14
    rcx = t318;

    // 0x140f442b2: mov r11, r14
    r11 = v9879;

    // 0x140f442b5: add rcx, rdx
    rcx = t319;

    // 0x140f442b8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3567;

    // 0x140f442bf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4782;

    // 0x140f442c6: sub rdx, rsi
    rdx = t320;

    // 0x140f442c9: mov r10, qword ptr [rbp - 0x168]
    r10 = v9161;

    // 0x140f442d0: imul rdx, r10
    rdx = t321;

    // 0x140f442d4: add rdx, rsi
    rdx = t322;

    // 0x140f442d7: mov rdi, rdx
    rdi = v10103;

    // 0x140f442da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3580;

    // 0x140f442e1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4724;

    // 0x140f442e8: sub rdx, rsi
    rdx = t323;

    // 0x140f442eb: imul rdx, r10
    rdx = t324;

    // 0x140f442ef: add rdx, rsi
    rdx = t325;

    // 0x140f442f2: mov r8, rdx
    r8 = v10129;

    // 0x140f442f5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8037;

    // 0x140f442fc: or rsi, qword ptr [rbp - 0xa8]
    rsi = t326;

    // 0x140f44303: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x140f4430c: mov bl, byte ptr [rbp - 1]
    rbx = t327;

    // 0x140f44311: or rsi, qword ptr [rbp - 0xb0]
    rsi = t328;

    // 0x140f44318: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3253;

    // 0x140f4431f: mov r14, qword ptr [rbp - 0x28]
    r14 = v8689;

    // 0x140f44326: mov r12, qword ptr [rbp - 0xf8]
    r12 = v8956;

    // 0x140f44331: mov r12, qword ptr [rbp - 0x90]
    r12 = v9107;

    // 0x140f4433c: mov r12, qword ptr [rbp - 0x130]
    r12 = v9185;

    // 0x140f44347: mov r12, qword ptr [rbp - 0x80]
    r12 = v9380;

    // 0x140f4434f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9267;

    // 0x140f44380: mov r12, rsi
    r12 = v10170;

    // 0x140f44383: setne al
    rax = t329;

    // 0x140f44386: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3777;

    // 0x140f4438d: sub rcx, qword ptr [rbp - 0xd0]
    rcx = v10309;

    // 0x140f44394: or al, bl
    rax = t329;

    // 0x140f44396: and al, dl
    rax = t330;

    // 0x140f44398: movzx eax, al
    rax = t331;

    // 0x140f4439b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v9077;

    // 0x140f443a2: or rax, rbx
    rax = t332;

    // 0x140f443a5: imul rcx, rax
    rcx = t333;

    // 0x140f443a9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2907;

    // 0x140f443ad: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6287;

    // 0x140f443c4: add rax, rcx
    rax = t334;

    // 0x140f443ce: mov rax, qword ptr [rbp - 0x148]
    rax = v3593;

    // 0x140f443d5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4709;

    // 0x140f443dc: sub rax, rcx
    rax = t335;

    // 0x140f443df: imul rax, r10
    rax = t336;

    // 0x140f443e3: add rax, rcx
    rax = t337;

    // 0x140f443ed: mov rax, qword ptr [rbp - 0x120]
    rax = v3606;

    // 0x140f443f4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4739;

    // 0x140f443fb: sub rax, rcx
    rax = t338;

    // 0x140f443fe: imul rax, r10
    rax = t339;

    // 0x140f44402: add rax, rcx
    rax = t340;

    // 0x140f4440c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7110;

    // 0x140f44413: mov rax, r8
    rax = v10461;

    // 0x140f44416: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3619;

    // 0x140f4441d: sub rax, rsi
    rax = t341;

    // 0x140f44420: imul rax, qword ptr [rbp - 0x20]
    rax = t342;

    // 0x140f44432: sub rcx, rsi
    rcx = t343;

    // 0x140f44435: sub rcx, rax
    rcx = t344;

    // 0x140f44442: add rdx, rcx
    rdx = t345;

    // 0x140f44445: imul rdx, r13
    rdx = t346;

    // 0x140f44449: add rdx, rax
    rdx = t347;

    // 0x140f4444c: add rsi, rdx
    rsi = t348;

    // 0x140f4444f: neg rdx
    rdx = t349;

    // 0x140f44452: imul rdx, rbx
    rdx = t350;

    // 0x140f44456: add rdx, rsi
    rdx = t351;

    // 0x140f4446b: add rax, qword ptr [rbp - 0xb8]
    rax = t352;

    // 0x140f44472: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3476;

    // 0x140f44479: mov rdx, r8
    rdx = v10461;

    // 0x140f4447f: add rax, rcx
    rax = t353;

    // 0x140f44482: add rcx, qword ptr [rbp - 0x98]
    rcx = t354;

    // 0x140f44489: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8064;

    // 0x140f4448d: imul rax, rbx
    rax = t355;

    // 0x140f44491: add rdx, rax
    rdx = t356;

    // 0x140f44494: sub rcx, rax
    rcx = t357;

    // 0x140f444a1: add rax, rcx
    rax = t358;

    // 0x140f444a4: mov r10, r11
    r10 = v10075;

    // 0x140f444a7: imul rax, r11
    rax = t359;

    // 0x140f444ab: add rax, rdx
    rax = t360;

    // 0x140f444e5: mov r9, rdi
    r9 = v10350;

    // 0x140f444fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v7497;

    // 0x140f44502: imul rax, r8
    rax = v10721;

    // 0x140f44510: imul r8, rcx
    r8 = v10729;

    // 0x140f44522: imul rdx, qword ptr [rbp - 0x68]
    rdx = t361;

    // 0x140f44527: sub r8, rdx
    r8 = t362;

    // 0x140f44534: add rsi, r8
    rsi = t363;

    // 0x140f44537: imul rsi, qword ptr [rbp - 0x48]
    rsi = v10753;

    // 0x140f4453c: sub r8, rsi
    r8 = t364;

    // 0x140f44549: add rdi, r8
    rdi = t365;

    // 0x140f4454c: imul rdi, rbx
    rdi = t366;

    // 0x140f44550: sub r8, rdi
    r8 = t367;

    // 0x140f44553: add rcx, r8
    rcx = t368;

    // 0x140f44556: imul rcx, qword ptr [rbp - 0x40]
    rcx = v10795;

    // 0x140f4455b: sub r8, rcx
    r8 = t369;

    // 0x140f44568: add r8, r11
    r8 = t370;

    // 0x140f4456b: add r8, 0x504ec
    r8 = t371;

    // 0x140f44572: imul r8, r10
    r8 = t372;

    // 0x140f44579: add rax, rdx
    rax = t373;

    // 0x140f4457c: add rax, rsi
    rax = t374;

    // 0x140f4457f: add rax, rdi
    rax = t375;

    // 0x140f44582: add rax, rcx
    rax = t376;

    // 0x140f44585: add rax, r8
    rax = t377;

    // 0x140f44592: add rcx, rax
    rcx = t378;

    // 0x140f44595: add rcx, r14
    rcx = t379;

    // 0x140f4459f: pop rbp
    rbp = v2057;

    // 0x14047bf59: mov rsp, r12
    rsp = v10305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10185;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10198;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10211;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10224;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10237;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9885;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10077;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10111;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10137;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10372;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10407;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10442;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10546;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047bf69: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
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
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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

    // 0x1403a026a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140018504: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140018515: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f42be0: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f42c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x776884c0e9f85cc;

    // 0x140f42c23: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x140f42c34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4e4841e9780dba68;

    // 0x140f42c3b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x140f42c49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4e4841e9780dba67;

    // 0x140f42c4c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xc2;
    *(uint8_t*)0x7fff001fee06 = 0xec;
    *(uint8_t*)0x7fff001fee05 = 0x21;
    *(uint8_t*)0x7fff001fee04 = 0xb3;
    *(uint8_t*)0x7fff001fee03 = 0xa6;
    *(uint8_t*)0x7fff001fee02 = 0xbb;
    *(uint8_t*)0x7fff001fee01 = 0xb9;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140f42c53: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f42c81: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2901;

    // 0x140f42c8b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2907;

    // 0x140f42ca2: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x140f42cce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3051;

    // 0x140f42d0e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3104;

    // 0x140f42d59: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d62: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d9e: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42da5: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dbc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dca: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42df7: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3458;

    // 0x140f42dfe: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x8b;
    *(uint8_t*)0x7fff001fece6 = 0xd4;
    *(uint8_t*)0x7fff001fece5 = 0xaf;
    *(uint8_t*)0x7fff001fece4 = 0xf8;
    *(uint8_t*)0x7fff001fece3 = 0x8;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0x9d;
    *(uint64_t*)0x7fff001fece0 = v3476;

    // 0x140f42e09: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v3489;

    // 0x140f42e14: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t471;
    *(uint8_t*)0x7fff001fed36 = t472;
    *(uint8_t*)0x7fff001fed35 = t473;
    *(uint8_t*)0x7fff001fed34 = t474;
    *(uint8_t*)0x7fff001fed33 = t475;
    *(uint8_t*)0x7fff001fed32 = t476;
    *(uint8_t*)0x7fff001fed31 = t477;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x140f42e1f: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3515;

    // 0x140f42e2a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v3528;

    // 0x140f42e35: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v3541;

    // 0x140f42e43: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t492;
    *(uint8_t*)0x7fff001fecf6 = t493;
    *(uint8_t*)0x7fff001fecf5 = t494;
    *(uint8_t*)0x7fff001fecf4 = t495;
    *(uint8_t*)0x7fff001fecf3 = t496;
    *(uint8_t*)0x7fff001fecf2 = t497;
    *(uint8_t*)0x7fff001fecf1 = t498;
    *(uint64_t*)0x7fff001fecf0 = v3554;

    // 0x140f42e51: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t499;
    *(uint8_t*)0x7fff001fecae = t500;
    *(uint8_t*)0x7fff001fecad = t501;
    *(uint8_t*)0x7fff001fecac = t502;
    *(uint8_t*)0x7fff001fecab = t503;
    *(uint8_t*)0x7fff001fecaa = t504;
    *(uint8_t*)0x7fff001feca9 = t505;
    *(uint64_t*)0x7fff001feca8 = v3567;

    // 0x140f42e5f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t506;
    *(uint8_t*)0x7fff001fec9e = t507;
    *(uint8_t*)0x7fff001fec9d = t508;
    *(uint8_t*)0x7fff001fec9c = t509;
    *(uint8_t*)0x7fff001fec9b = t510;
    *(uint8_t*)0x7fff001fec9a = t511;
    *(uint8_t*)0x7fff001fec99 = t512;
    *(uint64_t*)0x7fff001fec98 = v3580;

    // 0x140f42e6d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v3593;

    // 0x140f42e7b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t520;
    *(uint8_t*)0x7fff001fed16 = t521;
    *(uint8_t*)0x7fff001fed15 = t522;
    *(uint8_t*)0x7fff001fed14 = t523;
    *(uint8_t*)0x7fff001fed13 = t524;
    *(uint8_t*)0x7fff001fed12 = t525;
    *(uint8_t*)0x7fff001fed11 = t526;
    *(uint64_t*)0x7fff001fed10 = v3606;

    // 0x140f42e89: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t527;
    *(uint8_t*)0x7fff001fec8e = t528;
    *(uint8_t*)0x7fff001fec8d = t529;
    *(uint8_t*)0x7fff001fec8c = t530;
    *(uint8_t*)0x7fff001fec8b = t531;
    *(uint8_t*)0x7fff001fec8a = t532;
    *(uint8_t*)0x7fff001fec89 = t533;
    *(uint64_t*)0x7fff001fec88 = v3619;

    // 0x140f42e90: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v3253;

    // 0x140f42eac: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3647;

    // 0x140f42eba: mov qword ptr [rax + rsi], r10
    *(uint64_t*)0x7fff001fedf8 = v3458;

    // 0x140f42ecf: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3677;

    // 0x140f42eed: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3707;

    // 0x140f42f20: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x54;
    *(uint8_t*)0x7fff001feca6 = 0x88;
    *(uint8_t*)0x7fff001feca5 = 0x31;
    *(uint8_t*)0x7fff001feca4 = 0x34;
    *(uint8_t*)0x7fff001feca3 = 0x57;
    *(uint8_t*)0x7fff001feca2 = 0x7c;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v3777;

    // 0x140f42f5f: cmp rdx, 0x70
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f42f7f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7c5863f127e46528;

    // 0x140f42fcb: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3980;

    // 0x140f43028: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f43039: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v4113;

    // 0x140f4304d: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4143;

    // 0x140f43060: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f4307b: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v4211;

    // 0x140f4308f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3822;

    // 0x140f43093: cmp rcx, r12
    *(bytes<0>*)<sym> = 0xb8;

    // 0x140f430ae: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fedff = t534;
    *(uint8_t*)0x7fff001fedfe = t535;
    *(uint8_t*)0x7fff001fedfd = t536;
    *(uint8_t*)0x7fff001fedfc = t537;
    *(uint8_t*)0x7fff001fedfb = t538;
    *(uint8_t*)0x7fff001fedfa = t539;
    *(uint8_t*)0x7fff001fedf9 = t540;
    *(uint64_t*)0x7fff001fedf8 = v4268;

    // 0x140f430ca: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4309;

    // 0x140f430db: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xc0;

    // 0x140f430f9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4377;

    // 0x140f4310c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xcc;
    *(uint8_t*)0x7fff001fedc6 = 0xbc;
    *(uint8_t*)0x7fff001fedc5 = 0xda;
    *(uint8_t*)0x7fff001fedc4 = 0x55;
    *(uint8_t*)0x7fff001fedc3 = 0xe2;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x70;
    *(uint64_t*)0x7fff001fedc0 = v3835;

    // 0x140f43113: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f43116: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4179;

    // 0x140f4312f: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3895;

    // 0x140f4313f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f4314e: mov qword ptr [r8 + rdx], r13
    *(uint64_t*)0x7fff001fedf8 = v4065;

    // 0x140f4319e: mov edx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140f431a0: and edx, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x140f431a3: lea r8d, [rax + 0x68]
    *(bytes<0>*)<sym> = t543;

    // 0x140f431a7: and r8d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x140f431b1: mov esi, eax
    *(bytes<0>*)<sym> = t545;

    // 0x140f431b9: and esi, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x140f431bc: cmp r8d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x140f431bf: adc eax, 0
    *(bytes<0>*)<sym> = t548;

    // 0x140f431cb: and edx, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x140f431d2: cmp edx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x140f431e6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xb5;
    *(uint8_t*)0x7fff001fed26 = 0x87;
    *(uint8_t*)0x7fff001fed25 = 0xcf;
    *(uint8_t*)0x7fff001fed24 = 0x46;
    *(uint8_t*)0x7fff001fed23 = 0xeb;
    *(uint8_t*)0x7fff001fed22 = 0xba;
    *(uint8_t*)0x7fff001fed21 = 0x2d;
    *(uint64_t*)0x7fff001fed20 = v4709;

    // 0x140f431f8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xb5;
    *(uint8_t*)0x7fff001fed2e = 0x87;
    *(uint8_t*)0x7fff001fed2d = 0xcf;
    *(uint8_t*)0x7fff001fed2c = 0x46;
    *(uint8_t*)0x7fff001fed2b = 0xeb;
    *(uint8_t*)0x7fff001fed2a = 0xba;
    *(uint8_t*)0x7fff001fed29 = 0x2d;
    *(uint64_t*)0x7fff001fed28 = v4724;

    // 0x140f4320a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xb5;
    *(uint8_t*)0x7fff001fed1e = 0x87;
    *(uint8_t*)0x7fff001fed1d = 0xcf;
    *(uint8_t*)0x7fff001fed1c = 0x46;
    *(uint8_t*)0x7fff001fed1b = 0xeb;
    *(uint8_t*)0x7fff001fed1a = 0xba;
    *(uint8_t*)0x7fff001fed19 = 0x2d;
    *(uint64_t*)0x7fff001fed18 = v4739;

    // 0x140f4321c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4754;

    // 0x140f43227: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xb5;
    *(uint8_t*)0x7fff001fecc6 = 0x87;
    *(uint8_t*)0x7fff001fecc5 = 0xcf;
    *(uint8_t*)0x7fff001fecc4 = 0x46;
    *(uint8_t*)0x7fff001fecc3 = 0xeb;
    *(uint8_t*)0x7fff001fecc2 = 0xba;
    *(uint8_t*)0x7fff001fecc1 = 0x2d;
    *(uint64_t*)0x7fff001fecc0 = v4767;

    // 0x140f4323b: movzx eax, r10b
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x140f43266: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4836;

    // 0x140f4329e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v4904;

    // 0x140f432ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t560;
    *(uint8_t*)0x7fff001fed76 = t561;
    *(uint8_t*)0x7fff001fed75 = t562;
    *(uint8_t*)0x7fff001fed74 = t563;
    *(uint8_t*)0x7fff001fed73 = t564;
    *(uint8_t*)0x7fff001fed72 = t565;
    *(uint8_t*)0x7fff001fed71 = t566;
    *(uint64_t*)0x7fff001fed70 = v4931;

    // 0x140f432c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x30;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0xa1;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x140f432fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xb5;
    *(uint8_t*)0x7fff001fed46 = 0x87;
    *(uint8_t*)0x7fff001fed45 = 0xcf;
    *(uint8_t*)0x7fff001fed44 = 0x46;
    *(uint8_t*)0x7fff001fed43 = 0xeb;
    *(uint8_t*)0x7fff001fed42 = 0xba;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v4782;

    // 0x140f43308: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xebba2d9c;

    // 0x140f43314: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x3013a1ba;

    // 0x140f4332b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x79;
    *(uint8_t*)0x7fff001fed52 = 0x98;
    *(uint8_t*)0x7fff001fed51 = 0xa8;
    *(uint64_t*)0x7fff001fed50 = v5102;

    // 0x140f43346: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xdfdbfdfc;

    // 0x140f43374: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x6b0f9e8e;

    // 0x140f43382: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x6b0f9e8e;

    // 0x140f43392: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x6b;
    *(uint8_t*)0x7fff001fecb2 = 0xf;
    *(uint8_t*)0x7fff001fecb1 = 0x9e;
    *(uint64_t*)0x7fff001fecb0 = v5246;

    // 0x140f43399: cmp r10d, 0x772e2870
    *(bytes<0>*)<sym> = 0xf998a8b8;

    // 0x140f433a4: cmp r11d, 0x7176f5d6
    *(bytes<0>*)<sym> = 0xf998a8b8;

    // 0x140f433be: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1defafa0;

    // 0x140f433cc: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x9defafa0;

    // 0x140f43413: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x6a;
    *(uint8_t*)0x7fff001fecbe = 0x77;
    *(uint8_t*)0x7fff001fecbd = 0xce;
    *(uint8_t*)0x7fff001fecbc = 0xca;
    *(uint8_t*)0x7fff001fecbb = 0x5b;
    *(uint8_t*)0x7fff001fecba = 0x4c;
    *(uint8_t*)0x7fff001fecb9 = 0xae;
    *(uint64_t*)0x7fff001fecb8 = v5418;

    // 0x140f43428: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5451;

    // 0x140f43447: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xd8;

    // 0x140f43483: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5510;

    // 0x140f434a1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5582;

    // 0x140f434b9: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5617;

    // 0x140f434c0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5e24a7000;

    // 0x140f434ee: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5655;

    // 0x140f43523: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5597;

    // 0x140f4356a: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5828;

    // 0x140f4364f: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6103;

    // 0x140f43661: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6136;

    // 0x140f4366d: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6153;

    // 0x140f436bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffd75c7444e416ec;

    // 0x140f436cd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6270;

    // 0x140f436de: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x30;
    *(uint8_t*)0x7fff001fed0e = 0xa4;
    *(uint8_t*)0x7fff001fed0d = 0x3a;
    *(uint8_t*)0x7fff001fed0c = 0x2a;
    *(uint8_t*)0x7fff001fed0b = 0xee;
    *(uint8_t*)0x7fff001fed0a = 0x1d;
    *(uint8_t*)0x7fff001fed09 = 0xd4;
    *(uint64_t*)0x7fff001fed08 = v6287;

    // 0x140f43726: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6366;

    // 0x140f43787: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f437c1: cmp qword ptr [rbp - 0x50], rdi
    *(bytes<0>*)<sym> = v6366;

    // 0x140f437c8: cmp r15, rdi
    *(bytes<0>*)<sym> = v6419;

    // 0x140f437e6: cmp r8, r12
    *(bytes<0>*)<sym> = v6474;

    // 0x140f43800: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0x77;
    *(uint8_t*)0x7fff001fedfd = 0xce;
    *(uint8_t*)0x7fff001fedfc = 0xca;
    *(uint8_t*)0x7fff001fedfb = 0x5b;
    *(uint8_t*)0x7fff001fedfa = 0x4c;
    *(uint8_t*)0x7fff001fedf9 = 0xae;
    *(uint64_t*)0x7fff001fedf8 = v6680;

    // 0x140f43814: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x51;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x8;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v6716;

    // 0x140f4395e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6a;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0xce;
    *(uint8_t*)0x7fff001fede4 = 0xca;
    *(uint8_t*)0x7fff001fede3 = 0x5b;
    *(uint8_t*)0x7fff001fede2 = 0x4c;
    *(uint8_t*)0x7fff001fede1 = 0xae;
    *(uint64_t*)0x7fff001fede0 = v7089;

    // 0x140f43976: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x6a;
    *(uint8_t*)0x7fff001fed76 = 0x77;
    *(uint8_t*)0x7fff001fed75 = 0xce;
    *(uint8_t*)0x7fff001fed74 = 0xca;
    *(uint8_t*)0x7fff001fed73 = 0x5b;
    *(uint8_t*)0x7fff001fed72 = 0x4c;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v7110;

    // 0x140f439b1: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v6802;

    // 0x140f439cc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6cf849e91854192;

    // 0x140f43ad1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7497;

    // 0x140f43aed: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v7533;

    // 0x140f43afc: and eax, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x140f43b02: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t568;
    *(uint8_t*)0x7fff001fedce = t569;
    *(uint8_t*)0x7fff001fedcd = t570;
    *(uint8_t*)0x7fff001fedcc = t571;
    *(uint8_t*)0x7fff001fedcb = t572;
    *(uint8_t*)0x7fff001fedca = t573;
    *(uint8_t*)0x7fff001fedc9 = t574;
    *(uint64_t*)0x7fff001fedc8 = v7560;

    // 0x140f43b3f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x8b;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xaf;
    *(uint8_t*)0x7fff001feddc = 0xf8;
    *(uint8_t*)0x7fff001feddb = 0x8;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v7640;

    // 0x140f43bf0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t575;
    *(uint8_t*)0x7fff001fed86 = t576;
    *(uint8_t*)0x7fff001fed85 = t577;
    *(uint8_t*)0x7fff001fed84 = t578;
    *(uint8_t*)0x7fff001fed83 = t579;
    *(uint8_t*)0x7fff001fed82 = t580;
    *(uint8_t*)0x7fff001fed81 = t581;
    *(uint64_t*)0x7fff001fed80 = v7840;

    // 0x140f43c0e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t582;
    *(uint8_t*)0x7fff001fed8e = t583;
    *(uint8_t*)0x7fff001fed8d = t584;
    *(uint8_t*)0x7fff001fed8c = t585;
    *(uint8_t*)0x7fff001fed8b = t586;
    *(uint8_t*)0x7fff001fed8a = t587;
    *(uint8_t*)0x7fff001fed89 = t588;
    *(uint64_t*)0x7fff001fed88 = v7880;

    // 0x140f43c19: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t589;
    *(uint8_t*)0x7fff001feda6 = t590;
    *(uint8_t*)0x7fff001feda5 = t591;
    *(uint8_t*)0x7fff001feda4 = t592;
    *(uint8_t*)0x7fff001feda3 = t593;
    *(uint8_t*)0x7fff001feda2 = t594;
    *(uint8_t*)0x7fff001feda1 = t595;
    *(uint64_t*)0x7fff001feda0 = v7898;

    // 0x140f43c3b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7942;

    // 0x140f43c8b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t596;
    *(uint8_t*)0x7fff001fed96 = t597;
    *(uint8_t*)0x7fff001fed95 = t598;
    *(uint8_t*)0x7fff001fed94 = t599;
    *(uint8_t*)0x7fff001fed93 = t600;
    *(uint8_t*)0x7fff001fed92 = t601;
    *(uint8_t*)0x7fff001fed91 = t602;
    *(uint64_t*)0x7fff001fed90 = v8037;

    // 0x140f43c9b: movzx ecx, bl
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x140f43c9e: and edi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140f43ca3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint8_t*)0x7fff001fee1b = t610;
    *(uint8_t*)0x7fff001fee1a = t611;
    *(uint8_t*)0x7fff001fee19 = t612;
    *(uint64_t*)0x7fff001fee18 = v8064;

    // 0x140f43cd6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t613;
    *(uint8_t*)0x7fff001fed7e = t614;
    *(uint8_t*)0x7fff001fed7d = t615;
    *(uint8_t*)0x7fff001fed7c = t616;
    *(uint8_t*)0x7fff001fed7b = t617;
    *(uint8_t*)0x7fff001fed7a = t618;
    *(uint8_t*)0x7fff001fed79 = t619;
    *(uint64_t*)0x7fff001fed78 = v8135;

    // 0x140f43e0e: and ecx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x140f43e40: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t621;
    *(uint8_t*)0x7fff001fed9e = t622;
    *(uint8_t*)0x7fff001fed9d = t623;
    *(uint8_t*)0x7fff001fed9c = t624;
    *(uint8_t*)0x7fff001fed9b = t625;
    *(uint8_t*)0x7fff001fed9a = t626;
    *(uint8_t*)0x7fff001fed99 = t627;
    *(uint64_t*)0x7fff001fed98 = v8553;

    // 0x140f43e9b: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t628;
    *(uint8_t*)0x7fff001fee0e = t629;
    *(uint8_t*)0x7fff001fee0d = t630;
    *(uint8_t*)0x7fff001fee0c = t631;
    *(uint8_t*)0x7fff001fee0b = t632;
    *(uint8_t*)0x7fff001fee0a = t633;
    *(uint8_t*)0x7fff001fee09 = t634;
    *(uint64_t*)0x7fff001fee08 = v8689;

    // 0x140f43f80: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t635;
    *(uint8_t*)0x7fff001fed3e = t636;
    *(uint8_t*)0x7fff001fed3d = t637;
    *(uint8_t*)0x7fff001fed3c = t638;
    *(uint8_t*)0x7fff001fed3b = t639;
    *(uint8_t*)0x7fff001fed3a = t640;
    *(uint8_t*)0x7fff001fed39 = t641;
    *(uint64_t*)0x7fff001fed38 = v8956;

    // 0x140f43f98: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v8772;

    // 0x140f43fa9: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t649;
    *(uint8_t*)0x7fff001fecd6 = t650;
    *(uint8_t*)0x7fff001fecd5 = t651;
    *(uint8_t*)0x7fff001fecd4 = t652;
    *(uint8_t*)0x7fff001fecd3 = t653;
    *(uint8_t*)0x7fff001fecd2 = t654;
    *(uint8_t*)0x7fff001fecd1 = t655;
    *(uint64_t*)0x7fff001fecd0 = v9006;

    // 0x140f43fcd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8477;

    // 0x140f43fd4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t656;
    *(uint8_t*)0x7fff001fed36 = t657;
    *(uint8_t*)0x7fff001fed35 = t658;
    *(uint8_t*)0x7fff001fed34 = t659;
    *(uint8_t*)0x7fff001fed33 = t660;
    *(uint8_t*)0x7fff001fed32 = t661;
    *(uint8_t*)0x7fff001fed31 = t662;
    *(uint64_t*)0x7fff001fed30 = v9077;

    // 0x140f43fe5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t663;
    *(uint8_t*)0x7fff001feda6 = t664;
    *(uint8_t*)0x7fff001feda5 = t665;
    *(uint8_t*)0x7fff001feda4 = t666;
    *(uint8_t*)0x7fff001feda3 = t667;
    *(uint8_t*)0x7fff001feda2 = t668;
    *(uint8_t*)0x7fff001feda1 = t669;
    *(uint64_t*)0x7fff001feda0 = v9107;

    // 0x140f4400f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t670;
    *(uint8_t*)0x7fff001fecce = t671;
    *(uint8_t*)0x7fff001feccd = t672;
    *(uint8_t*)0x7fff001feccc = t673;
    *(uint8_t*)0x7fff001feccb = t674;
    *(uint8_t*)0x7fff001fecca = t675;
    *(uint8_t*)0x7fff001fecc9 = t676;
    *(uint64_t*)0x7fff001fecc8 = v9161;

    // 0x140f44019: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t677;
    *(uint8_t*)0x7fff001fed06 = t678;
    *(uint8_t*)0x7fff001fed05 = t679;
    *(uint8_t*)0x7fff001fed04 = t680;
    *(uint8_t*)0x7fff001fed03 = t681;
    *(uint8_t*)0x7fff001fed02 = t682;
    *(uint8_t*)0x7fff001fed01 = t683;
    *(uint64_t*)0x7fff001fed00 = v9185;

    // 0x140f44050: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t684;
    *(uint8_t*)0x7fff001fecde = t685;
    *(uint8_t*)0x7fff001fecdd = t686;
    *(uint8_t*)0x7fff001fecdc = t687;
    *(uint8_t*)0x7fff001fecdb = t688;
    *(uint8_t*)0x7fff001fecda = t689;
    *(uint8_t*)0x7fff001fecd9 = t690;
    *(uint64_t*)0x7fff001fecd8 = v8502;

    // 0x140f4405d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t691;
    *(uint8_t*)0x7fff001fed5e = t692;
    *(uint8_t*)0x7fff001fed5d = t693;
    *(uint8_t*)0x7fff001fed5c = t694;
    *(uint8_t*)0x7fff001fed5b = t695;
    *(uint8_t*)0x7fff001fed5a = t696;
    *(uint8_t*)0x7fff001fed59 = t697;
    *(uint64_t*)0x7fff001fed58 = v9267;

    // 0x140f440ad: or eax, edx
    *(bytes<0>*)<sym> = t698;

    // 0x140f440af: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t699;

    // 0x140f440b7: sub ecx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x140f440c7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t701;
    *(uint8_t*)0x7fff001fedb6 = t702;
    *(uint8_t*)0x7fff001fedb5 = t703;
    *(uint8_t*)0x7fff001fedb4 = t704;
    *(uint8_t*)0x7fff001fedb3 = t705;
    *(uint8_t*)0x7fff001fedb2 = t706;
    *(uint8_t*)0x7fff001fedb1 = t707;
    *(uint64_t*)0x7fff001fedb0 = v9380;

    // 0x140f440e0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t708;
    *(uint8_t*)0x7fff001fedd6 = t709;
    *(uint8_t*)0x7fff001fedd5 = t710;
    *(uint8_t*)0x7fff001fedd4 = t711;
    *(uint8_t*)0x7fff001fedd3 = t712;
    *(uint8_t*)0x7fff001fedd2 = t713;
    *(uint8_t*)0x7fff001fedd1 = t714;
    *(uint64_t*)0x7fff001fedd0 = v9403;

    // 0x140f440fb: and ebx, edx
    *(bytes<0>*)<sym> = t715;

    // 0x140f440fd: and ecx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x140f4411f: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t717;

    // 0x140f44123: or r13d, edx
    *(bytes<0>*)<sym> = t718;

    // 0x140f44128: cmp eax, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x140f44130: cmp ecx, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x140f44135: add r8d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x140f4413b: and ebx, r14d
    *(bytes<0>*)<sym> = t722;

    // 0x140f4413e: sub r8d, r13d
    *(bytes<0>*)<sym> = t723;

    // 0x140f44141: sub r8d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x140f44144: and r14d, r8d
    *(bytes<0>*)<sym> = t725;

    // 0x140f4415f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x140f44166: add edx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x140f44168: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t728;

    // 0x140f44177: cmp r14d, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x140f4417d: add r13d, eax
    *(bytes<0>*)<sym> = t730;

    // 0x140f44180: neg r13d
    *(bytes<0>*)<sym> = t731;

    // 0x140f44183: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t732;

    // 0x140f4419d: movzx eax, dil
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x140f44323: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t735;
    *(uint8_t*)0x7fff001fee46 = t736;
    *(uint8_t*)0x7fff001fee45 = t737;
    *(uint8_t*)0x7fff001fee44 = t738;
    *(uint8_t*)0x7fff001fee43 = t739;
    *(uint8_t*)0x7fff001fee42 = t740;
    *(uint8_t*)0x7fff001fee41 = t741;
    *(uint64_t*)0x7fff001fee40 = v10172;

    // 0x140f4432d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v10185;

    // 0x140f44338: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t749;
    *(uint8_t*)0x7fff001fee76 = t750;
    *(uint8_t*)0x7fff001fee75 = t751;
    *(uint8_t*)0x7fff001fee74 = t752;
    *(uint8_t*)0x7fff001fee73 = t753;
    *(uint8_t*)0x7fff001fee72 = t754;
    *(uint8_t*)0x7fff001fee71 = t755;
    *(uint64_t*)0x7fff001fee70 = v10198;

    // 0x140f44343: mov qword ptr [rsi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t756;
    *(uint8_t*)0x7fff001fee8e = t757;
    *(uint8_t*)0x7fff001fee8d = t758;
    *(uint8_t*)0x7fff001fee8c = t759;
    *(uint8_t*)0x7fff001fee8b = t760;
    *(uint8_t*)0x7fff001fee8a = t761;
    *(uint8_t*)0x7fff001fee89 = t762;
    *(uint64_t*)0x7fff001fee88 = v10211;

    // 0x140f4434b: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t763;
    *(uint8_t*)0x7fff001fee96 = t764;
    *(uint8_t*)0x7fff001fee95 = t765;
    *(uint8_t*)0x7fff001fee94 = t766;
    *(uint8_t*)0x7fff001fee93 = t767;
    *(uint8_t*)0x7fff001fee92 = t768;
    *(uint8_t*)0x7fff001fee91 = t769;
    *(uint64_t*)0x7fff001fee90 = v10224;

    // 0x140f44356: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t770;
    *(uint8_t*)0x7fff001feece = t771;
    *(uint8_t*)0x7fff001feecd = t772;
    *(uint8_t*)0x7fff001feecc = t773;
    *(uint8_t*)0x7fff001feecb = t774;
    *(uint8_t*)0x7fff001feeca = t775;
    *(uint8_t*)0x7fff001feec9 = t776;
    *(uint64_t*)0x7fff001feec8 = v10237;

    // 0x140f4435d: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t777;
    *(uint8_t*)0x7fff001feeee = t778;
    *(uint8_t*)0x7fff001feeed = t779;
    *(uint8_t*)0x7fff001feeec = t780;
    *(uint8_t*)0x7fff001feeeb = t781;
    *(uint8_t*)0x7fff001feeea = t782;
    *(uint8_t*)0x7fff001feee9 = t783;
    *(uint64_t*)0x7fff001feee8 = v9328;

    // 0x140f44364: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t784;
    *(uint8_t*)0x7fff001fef2e = t785;
    *(uint8_t*)0x7fff001fef2d = t786;
    *(uint8_t*)0x7fff001fef2c = t787;
    *(uint8_t*)0x7fff001fef2b = t788;
    *(uint8_t*)0x7fff001fef2a = t789;
    *(uint8_t*)0x7fff001fef29 = t790;
    *(uint64_t*)0x7fff001fef28 = v9885;

    // 0x140f4436b: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t791;
    *(uint8_t*)0x7fff001fef36 = t792;
    *(uint8_t*)0x7fff001fef35 = t793;
    *(uint8_t*)0x7fff001fef34 = t794;
    *(uint8_t*)0x7fff001fef33 = t795;
    *(uint8_t*)0x7fff001fef32 = t796;
    *(uint8_t*)0x7fff001fef31 = t797;
    *(uint64_t*)0x7fff001fef30 = v10077;

    // 0x140f44372: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t798;
    *(uint8_t*)0x7fff001fef3e = t799;
    *(uint8_t*)0x7fff001fef3d = t800;
    *(uint8_t*)0x7fff001fef3c = t801;
    *(uint8_t*)0x7fff001fef3b = t802;
    *(uint8_t*)0x7fff001fef3a = t803;
    *(uint8_t*)0x7fff001fef39 = t804;
    *(uint64_t*)0x7fff001fef38 = v10111;

    // 0x140f44379: mov qword ptr [rsi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t805;
    *(uint8_t*)0x7fff001fef66 = t806;
    *(uint8_t*)0x7fff001fef65 = t807;
    *(uint8_t*)0x7fff001fef64 = t808;
    *(uint8_t*)0x7fff001fef63 = t809;
    *(uint8_t*)0x7fff001fef62 = t810;
    *(uint8_t*)0x7fff001fef61 = t811;
    *(uint64_t*)0x7fff001fef60 = v10137;

    // 0x140f44398: movzx eax, al
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x140f443c7: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t814;
    *(uint8_t*)0x7fff001fef6e = t815;
    *(uint8_t*)0x7fff001fef6d = t816;
    *(uint8_t*)0x7fff001fef6c = t817;
    *(uint8_t*)0x7fff001fef6b = t818;
    *(uint8_t*)0x7fff001fef6a = t819;
    *(uint8_t*)0x7fff001fef69 = t820;
    *(uint64_t*)0x7fff001fef68 = v10372;

    // 0x140f443e6: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t821;
    *(uint8_t*)0x7fff001fef96 = t822;
    *(uint8_t*)0x7fff001fef95 = t823;
    *(uint8_t*)0x7fff001fef94 = t824;
    *(uint8_t*)0x7fff001fef93 = t825;
    *(uint8_t*)0x7fff001fef92 = t826;
    *(uint8_t*)0x7fff001fef91 = t827;
    *(uint64_t*)0x7fff001fef90 = v10407;

    // 0x140f44405: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t828;
    *(uint8_t*)0x7fff001fef9e = t829;
    *(uint8_t*)0x7fff001fef9d = t830;
    *(uint8_t*)0x7fff001fef9c = t831;
    *(uint8_t*)0x7fff001fef9b = t832;
    *(uint8_t*)0x7fff001fef9a = t833;
    *(uint8_t*)0x7fff001fef99 = t834;
    *(uint64_t*)0x7fff001fef98 = v10442;

    // 0x140f44459: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t835;
    *(uint8_t*)0x7fff001fefb6 = t836;
    *(uint8_t*)0x7fff001fefb5 = t837;
    *(uint8_t*)0x7fff001fefb4 = t838;
    *(uint8_t*)0x7fff001fefb3 = t839;
    *(uint8_t*)0x7fff001fefb2 = t840;
    *(uint8_t*)0x7fff001fefb1 = t841;
    *(uint64_t*)0x7fff001fefb0 = v10546;

    // 0x140f444ae: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t842;
    *(uint8_t*)0x7fff001fefde = t843;
    *(uint8_t*)0x7fff001fefdd = t844;
    *(uint8_t*)0x7fff001fefdc = t845;
    *(uint8_t*)0x7fff001fefdb = t846;
    *(uint8_t*)0x7fff001fefda = t847;
    *(uint8_t*)0x7fff001fefd9 = t848;
    *(uint64_t*)0x7fff001fefd8 = v10641;

    // 0x140f444d0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x43;
    *(uint8_t*)0x7fff001fefe6 = 0xe7;
    *(uint8_t*)0x7fff001fefe5 = 0x68;
    *(uint8_t*)0x7fff001fefe4 = 0xf6;
    *(uint8_t*)0x7fff001fefe3 = 0x74;
    *(uint8_t*)0x7fff001fefe2 = 0x83;
    *(uint8_t*)0x7fff001fefe1 = 0xd0;
    *(uint64_t*)0x7fff001fefe0 = v10671;

    // 0x140f444ec: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0xb9;
    *(uint64_t*)0x7fff001fefe8 = v10702;

    // 0x14047bf5c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x14047bf61;

    // 0x14047bf69: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14047bf6d;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t849;
    *(uint8_t*)0x515a08d09627a36c = t849;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t850;
    *(uint8_t*)0x515a08d09627a36c = t850;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t851;
    *(uint8_t*)0x515a08d09627a36c = t851;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t852;
    *(uint8_t*)0x515a08d09627a36c = t852;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t853;
    *(uint8_t*)0x515a08d09627a36c = t853;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t854;
    *(uint8_t*)0x515a08d09627a36c = t854;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t855;
    *(uint8_t*)0x515a08d09627a36c = t855;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t856;
    *(uint8_t*)0x515a08d09627a36c = t856;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t857;
    *(uint8_t*)0x515a08d09627a36c = t857;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t858;
    *(uint8_t*)0x515a08d09627a36c = t858;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t859;
    *(uint8_t*)0x515a08d09627a36c = t859;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t860;
    *(uint8_t*)0x515a08d09627a36c = t860;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t861;
    *(uint8_t*)0x515a08d09627a36c = t861;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t862;
    *(uint8_t*)0x515a08d09627a36c = t862;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t863;
    *(uint8_t*)0x515a08d09627a36c = t863;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t864;
    *(uint8_t*)0x515a08d09627a36c = t864;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t865;
    *(uint8_t*)0x515a08d09627a36c = t865;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t866;
    *(uint8_t*)0x515a08d09627a36c = t866;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t867;
    *(uint8_t*)0x515a08d09627a36c = t867;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t868;
    *(uint8_t*)0x515a08d09627a36c = t868;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t869;
    *(uint8_t*)0x515a08d09627a36c = t869;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t870;
    *(uint8_t*)0x515a08d09627a36c = t870;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t871;
    *(uint8_t*)0x515a08d09627a36c = t871;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t872;
    *(uint8_t*)0x515a08d09627a36c = t872;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t873;
    *(uint8_t*)0x515a08d09627a36c = t873;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t874;
    *(uint8_t*)0x515a08d09627a36c = t874;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t875;
    *(uint8_t*)0x515a08d09627a36c = t875;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t876;
    *(uint8_t*)0x515a08d09627a36c = t876;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t877;
    *(uint8_t*)0x515a08d09627a36c = t877;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t878;
    *(uint8_t*)0x515a08d09627a36c = t878;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t879;
    *(uint8_t*)0x515a08d09627a36c = t879;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t880;
    *(uint8_t*)0x515a08d09627a36c = t880;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t881;
    *(uint8_t*)0x515a08d09627a36c = t881;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t882;
    *(uint8_t*)0x515a08d09627a36c = t882;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t883;
    *(uint8_t*)0x515a08d09627a36c = t883;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t884;
    *(uint8_t*)0x515a08d09627a36c = t884;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t885;
    *(uint8_t*)0x515a08d09627a36c = t885;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t886;
    *(uint8_t*)0x515a08d09627a36c = t886;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t887;
    *(uint8_t*)0x515a08d09627a36c = t887;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t888;
    *(uint8_t*)0x515a08d09627a36c = t888;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t889;
    *(uint8_t*)0x515a08d09627a36c = t889;
```
