# Devirtualized pseudocode — chain bdll_1803d6c17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6c17` |
| seed | `0x7a5908914b32d2c2` |
| insns_emulated | `1767` |
| expected_insns | `1706` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d31be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1550 |
| raw mem_writes | 1985 |
| stmts after lifting | 3535 |
| constant-only writes before fold | 1821 |
| constant-only writes after fold  | 1821 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 1317 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3223 - v3022)
    t3 = (v3225 + v3216)
    t4 = (v2916 - v3022)
    t5 = (v3274 + v3266)
    t6 = (v3818 ^ v3816)
    t7 = (v3820 * v3816)
    t8 = (v3831 >> 0x3c)
    t9 = (v3840 >> 0x20)
   t10 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t11 = (v3849 ^ v3827)
   t12 = (v3860 * v3816)
   t13 = (v3873 ^ v3871)
   t14 = (v3875 * v3871)
   t15 = (v3886 >> 0x3c)
   t16 = (v3895 >> 0x20)
   t17 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t18 = (v3904 ^ v3882)
   t19 = (v3911 * v3871)
   t20 = (v3867 ^ v3918)
   t21 = (v3929 ^ v3922)
   t22 = (v3940 ^ v3938)
   t23 = (v3942 * v3938)
   t24 = (v3953 >> 0x3c)
   t25 = (v3962 >> 0x20)
   t26 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t27 = (v3971 ^ v3949)
   t28 = (v3978 * v3938)
   t29 = (v3985 ^ v3918)
   t30 = (v3998 ^ v3996)
   t31 = (v4000 * v3996)
   t32 = (v4011 >> 0x3c)
   t33 = (v4020 >> 0x20)
   t34 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t35 = (v4036 ^ v3989)
   t36 = (v4038 | v3931)
   t37 = (v4029 ^ v4007)
   t38 = (v4052 * v3996)
   t39 = (v4059 ^ v3918)
   t40 = (v4070 ^ v4063)
   t41 = (v4072 | v4045)
   t42 = concat(0x0, ((v4140 == 1) ? 0x1 : 0x0))
   t43 = (v2818 ^ v4144)
   t44 = (v4146 * v4144)
   t45 = (v4157 >> 0x3c)
   t46 = (v4166 >> 0x20)
   t47 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t48 = (v4175 ^ v4153)
   t49 = (v4215 * v4144)
   t50 = (v4222 ^ v3918)
   t51 = (v4262 + v4254)
   t52 = (v4290 ^ v4286)
   t53 = (v4292 * v4286)
   t54 = (v4303 >> 0x3c)
   t55 = (v4312 >> 0x20)
   t56 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
   t57 = (v4330 ^ v4328)
   t58 = (v4332 * v4328)
   t59 = (v4343 >> 0x3c)
   t60 = (v4352 >> 0x20)
   t61 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t62 = (v4321 ^ v4299)
   t63 = (v4368 * v4286)
   t64 = (v4361 ^ v4339)
   t65 = (v4379 * v4328)
   t66 = (v4375 ^ v4386)
   t67 = (v4397 ^ v4390)
   t68 = (v4408 ^ v4406)
   t69 = (v4410 * v4406)
   t70 = (v4421 >> 0x3c)
   t71 = (v4430 >> 0x20)
   t72 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t73 = (v4439 ^ v4417)
   t74 = (v4446 * v4406)
   t75 = (v4453 ^ v4386)
   t76 = (v4464 ^ v4457)
   t77 = (v4466 | v4399)
   t78 = concat(extract<63:8>(v4515), ((v4520 == 1) ? 0x1 : 0x0))
   t79 = (v4537 ^ v4535)
   t80 = (v4539 * v4535)
   t81 = (v4550 >> 0x3c)
   t82 = (v4559 >> 0x20)
   t83 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t84 = concat(extract<63:8>(v4515), 0x0)
   t85 = (v4568 ^ v4546)
   t86 = (v4595 * v4535)
   t87 = (v4602 ^ v4386)
   t88 = (v4613 ^ v4606)
   t89 = concat(0x0, ((v4627 == 1) ? 0x1 : 0x0))
   t90 = (v4646 ^ v4644)
   t91 = (v4648 * v4644)
   t92 = (v4659 >> 0x3c)
   t93 = (v4668 >> 0x20)
   t94 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
   t95 = (v4677 ^ v4655)
   t96 = (v4706 * v4644)
   t97 = (v4713 ^ v4386)
   t98 = (v4784 + v4732)
   t99 = (v5803 - v5810)
  t100 = (v5820 + v5812)
  t101 = (v5856 - v5810)
  t102 = (v5881 + v5873)
  t103 = (v5969 - v5951)
  t104 = (v5979 + v5971)
  t105 = (v6004 | v4515)
  t106 = concat(extract<63:8>(v5941), ((v6011 == 0) ? 0x1 : 0x0))
  t107 = (v6056 + v3022)
  t108 = concat(extract<63:8>(v5941), (((v6011 == 0) ? 0x1 : 0x0) | 0x1))
  t109 = concat(extract<63:8>(v5941), ((((v6011 == 0) ? 0x1 : 0x0) | 0x1) & 0x13))
  t110 = zext<?>(v6081)
  t111 = (v6058 * v6084)
  t112 = (v6148 + v4226)
  t113 = (v6188 + v6180)
  t114 = (v6318 - v6091)
  t115 = (v5981 * v6352)
  t116 = (v6361 + v6369)
  t117 = (v6394 + v3176)
  t118 = (v6456 * v6352)
  t119 = (v6478 + v6464)
  t120 = zext<?>(v6863)
  t121 = zext<?>(v6984)
  t122 = zext<?>(v7015)
  t123 = zext<?>(v7106)
  t124 = zext<?>(v7197)
  t125 = zext<?>(v7228)
  t126 = zext<?>(v7259)
  t127 = zext<?>(v7320)
  t128 = zext<?>(v7351)
  t129 = zext<?>(v7472)
  t130 = zext<?>(v7563)
  t131 = (v8118 - v7917)
  t132 = (v8120 + v8111)
  t133 = (v7811 - v7917)
  t134 = (v8128 - v8157)
  t135 = (v8169 + v8161)
  t136 = (v8136 - v8157)
  t137 = (v8157 + v7917)
  t138 = (v8187 + v8197)
  t139 = (v8179 - v8197)
  t140 = (v8350 ^ v8346)
  t141 = (v8352 * v8346)
  t142 = (v8363 >> 0x3c)
  t143 = (v8372 >> 0x20)
  t144 = (v8374 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t145 = (v8381 ^ v8359)
  t146 = (v8397 ^ v8395)
  t147 = (v8399 * v8395)
  t148 = (v8410 >> 0x3c)
  t149 = (v8419 >> 0x20)
  t150 = (v8421 >> (zext<64>(extract<7:0>(v8412)) & 0x3f))
  t151 = (v8388 * v8346)
  t152 = (v8428 ^ v8406)
  t153 = (v8439 * v8395)
  t154 = (v8435 ^ v8446)
  t155 = (v8459 ^ v8457)
  t156 = (v8461 * v8457)
  t157 = (v8472 >> 0x3c)
  t158 = (v8492 >> 0x20)
  t159 = (v8494 >> (zext<64>(extract<7:0>(v8474)) & 0x3f))
  t160 = (v8508 + v8450)
  t161 = (v8501 ^ v8468)
  t162 = (v8518 * v8457)
  t163 = (v8525 ^ v8446)
  t164 = (v8536 ^ v8529)
  t165 = (v8547 ^ v8545)
  t166 = (v8549 * v8545)
  t167 = (v8560 >> 0x3c)
  t168 = (v8569 >> 0x20)
  t169 = (v8571 >> (zext<64>(extract<7:0>(v8562)) & 0x3f))
  t170 = (v8578 ^ v8556)
  t171 = (v8585 * v8545)
  t172 = (v8592 ^ v8446)
  t173 = (v8603 ^ v8596)
  t174 = (v8605 | v8538)
  t175 = concat(0x0, ((v8628 == 1) ? 0x1 : 0x0))
  t176 = (v8634 ^ v8632)
  t177 = (v8636 * v8632)
  t178 = (v8647 >> 0x3c)
  t179 = (v8656 >> 0x20)
  t180 = (v8658 >> (zext<64>(extract<7:0>(v8649)) & 0x3f))
  t181 = (v8665 ^ v8643)
  t182 = (v8672 * v8632)
  t183 = (v8679 ^ v8446)
  t184 = concat(0x0, ((v8698 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8704)
  t186 = (v8714 ^ v8712)
  t187 = (v8716 * v8712)
  t188 = (v8727 >> 0x3c)
  t189 = (v8736 >> 0x20)
  t190 = (v8738 >> (zext<64>(extract<7:0>(v8729)) & 0x3f))
  t191 = (v8705 * v8510)
  t192 = (v8745 ^ v8723)
  t193 = (v8756 * v8712)
  t194 = (v8769 ^ v8767)
  t195 = (v8771 * v8767)
  t196 = (v8782 >> 0x3c)
  t197 = (v8791 >> 0x20)
  t198 = (v8793 >> (zext<64>(extract<7:0>(v8784)) & 0x3f))
  t199 = (v8800 ^ v8778)
  t200 = (v8807 * v8767)
  t201 = (v8763 ^ v8814)
  t202 = (v8825 ^ v8818)
  t203 = (v8836 ^ v8834)
  t204 = (v8838 * v8834)
  t205 = (v8849 >> 0x3c)
  t206 = (v8858 >> 0x20)
  t207 = (v8860 >> (zext<64>(extract<7:0>(v8851)) & 0x3f))
  t208 = (v8867 ^ v8845)
  t209 = (v8874 * v8834)
  t210 = (v8881 ^ v8814)
  t211 = (v8894 ^ v8892)
  t212 = (v8896 * v8892)
  t213 = (v8907 >> 0x3c)
  t214 = (v8916 >> 0x20)
  t215 = (v8918 >> (zext<64>(extract<7:0>(v8909)) & 0x3f))
  t216 = (v8932 ^ v8885)
  t217 = (v8934 | v8827)
  t218 = (v8925 ^ v8903)
  t219 = (v8948 * v8892)
  t220 = (v8955 ^ v8814)
  t221 = (v8966 ^ v8959)
  t222 = (v8986 - v8752)
  t223 = (v8968 | v8941)
  t224 = concat(0x0, ((v9036 == 1) ? 0x1 : 0x0))
  t225 = (v7713 ^ v9040)
  t226 = (v9042 * v9040)
  t227 = (v9053 >> 0x3c)
  t228 = (v9062 >> 0x20)
  t229 = (v9064 >> (zext<64>(extract<7:0>(v9055)) & 0x3f))
  t230 = zext<?>(v9093)
  t231 = (v9071 ^ v9049)
  t232 = (v9112 * v9040)
  t233 = (v9119 ^ v8814)
  t234 = (v9020 + v8752)
  t235 = (v9149 - v9141)
  t236 = (v9159 + v9151)
  t237 = (v9161 * v9094)
  t238 = (v9169 + v9141)
  t239 = (v9187 ^ v9183)
  t240 = (v9189 * v9183)
  t241 = (v9200 >> 0x3c)
  t242 = (v9209 >> 0x20)
  t243 = (v9211 >> (zext<64>(extract<7:0>(v9202)) & 0x3f))
  t244 = (v9227 ^ v9225)
  t245 = (v9229 * v9225)
  t246 = (v9240 >> 0x3c)
  t247 = (v9249 >> 0x20)
  t248 = (v9251 >> (zext<64>(extract<7:0>(v9242)) & 0x3f))
  t249 = (v9218 ^ v9196)
  t250 = (v9265 * v9183)
  t251 = (v9258 ^ v9236)
  t252 = (v9276 * v9225)
  t253 = (v9272 ^ v9283)
  t254 = (v9294 ^ v9287)
  t255 = (v9305 ^ v9303)
  t256 = (v9307 * v9303)
  t257 = (v9318 >> 0x3c)
  t258 = (v9327 >> 0x20)
  t259 = (v9329 >> (zext<64>(extract<7:0>(v9320)) & 0x3f))
  t260 = (v9336 ^ v9314)
  t261 = (v9343 * v9303)
  t262 = (v9350 ^ v9283)
  t263 = (v9361 ^ v9354)
  t264 = (v9383 - v9181)
  t265 = (v9363 | v9296)
  t266 = concat(extract<63:8>(v9412), ((v9417 == 1) ? 0x1 : 0x0))
  t267 = (v9434 ^ v9432)
  t268 = (v9436 * v9432)
  t269 = (v9447 >> 0x3c)
  t270 = (v9456 >> 0x20)
  t271 = (v9458 >> (zext<64>(extract<7:0>(v9449)) & 0x3f))
  t272 = concat(extract<63:8>(v9412), (((v9417 == 1) ? 0x1 : 0x0) & 0x1))
  t273 = (v9465 ^ v9443)
  t274 = (v9492 * v9432)
  t275 = (v9499 ^ v9283)
  t276 = (v9510 ^ v9503)
  t277 = concat(0x0, ((v9524 == 1) ? 0x1 : 0x0))
  t278 = (v9543 ^ v9541)
  t279 = (v9545 * v9541)
  t280 = (v9556 >> 0x3c)
  t281 = (v9565 >> 0x20)
  t282 = (v9567 >> (zext<64>(extract<7:0>(v9558)) & 0x3f))
  t283 = zext<?>(v9582)
  t284 = zext<?>(v9585)
  t285 = (v9574 ^ v9552)
  t286 = (v9606 * v9541)
  t287 = (v9613 ^ v9283)
  t288 = (v9617 - v9181)
  t289 = (v9624 - v9410)
  t290 = (v9646 ^ v9642)
  t291 = (v9648 * v9642)
  t292 = (v9659 >> 0x3c)
  t293 = (v9668 >> 0x20)
  t294 = (v9670 >> (zext<64>(extract<7:0>(v9661)) & 0x3f))
  t295 = (v9684 + v9632)
  t296 = (v9677 ^ v9655)
  t297 = (v9694 * v9642)
  t298 = (v9707 ^ v9705)
  t299 = (v9711 * v9705)
  t300 = (v9722 >> 0x3c)
  t301 = (v9731 >> 0x20)
  t302 = (v9733 >> (zext<64>(extract<7:0>(v9724)) & 0x3f))
  t303 = (v9740 ^ v9718)
  t304 = (v9747 * v9705)
  t305 = (v9701 ^ v9754)
  t306 = (v9765 ^ v9758)
  t307 = (v9776 ^ v9774)
  t308 = (v9778 * v9774)
  t309 = (v9789 >> 0x3c)
  t310 = (v9798 >> 0x20)
  t311 = (v9800 >> (zext<64>(extract<7:0>(v9791)) & 0x3f))
  t312 = (v9807 ^ v9785)
  t313 = (v9814 * v9774)
  t314 = (v9821 ^ v9754)
  t315 = (v9832 ^ v9825)
  t316 = (v9686 * v9593)
  t317 = (v9640 + v9841)
  t318 = (v9181 + v9858)
  t319 = (v9899 - v9897)
  t320 = (v9834 | v9767)
  t321 = concat(extract<63:8>(v9767), ((v9931 == 1) ? 0x1 : 0x0))
  t322 = (v9937 ^ v9935)
  t323 = (v9939 * v9935)
  t324 = (v9950 >> 0x3c)
  t325 = (v9959 >> 0x20)
  t326 = (v9961 >> (zext<64>(extract<7:0>(v9952)) & 0x3f))
  t327 = concat(extract<63:8>(v9767), (((v9931 == 1) ? 0x1 : 0x0) & 0x1))
  t328 = (v9968 ^ v9946)
  t329 = (v9982 * v9935)
  t330 = (v9989 ^ v9754)
  t331 = concat(0x0, ((v10015 == 1) ? 0x1 : 0x0))
  t332 = (v10023 ^ v10021)
  t333 = (v10025 * v10021)
  t334 = (v10036 >> 0x3c)
  t335 = (v10045 >> 0x20)
  t336 = (v10047 >> (zext<64>(extract<7:0>(v10038)) & 0x3f))
  t337 = zext<?>(v10062)
  t338 = zext<?>(v10065)
  t339 = (v10054 ^ v10032)
  t340 = (v10084 * v10021)
  t341 = (v10091 ^ v9754)
  t342 = (v10113 - v9884)
  t343 = (v10115 - v9871)
  t344 = (v10123 - v9841)
  t345 = (v10131 - v9922)
  t346 = (v10147 + v10139)
  t347 = (v10149 * v10066)
  t348 = (v9922 + v10157)
  t349 = (v9897 + v10182)
  t350 = (v10205 ^ v10203)
  t351 = (v10207 * v10203)
  t352 = (v10218 >> 0x3c)
  t353 = (v10227 >> 0x20)
  t354 = (v10229 >> (zext<64>(extract<7:0>(v10220)) & 0x3f))
  t355 = (v10243 - v10195)
  t356 = (v10236 ^ v10214)
  t357 = (v10253 * v10203)
  t358 = (v10266 ^ v10264)
  t359 = (v10268 * v10264)
  t360 = (v10279 >> 0x3c)
  t361 = (v10288 >> 0x20)
  t362 = (v10290 >> (zext<64>(extract<7:0>(v10281)) & 0x3f))
  t363 = (v10297 ^ v10275)
  t364 = (v10304 * v10264)
  t365 = (v10311 ^ v10260)
  t366 = (v10324 ^ v10322)
  t367 = (v10328 * v10322)
  t368 = (v10339 >> 0x3c)
  t369 = (v10348 >> 0x20)
  t370 = (v10350 >> (zext<64>(extract<7:0>(v10341)) & 0x3f))
  t371 = (v10364 ^ v10315)
  t372 = (v10357 ^ v10335)
  t373 = (v10373 * v10322)
  t374 = (v10380 ^ v10260)
  t375 = (v10391 ^ v10384)
  t376 = (v10393 | v10366)
  t377 = concat(extract<63:8>(v10415), ((v10420 == 1) ? 0x1 : 0x0))
  t378 = (v10326 ^ v10424)
  t379 = (v10428 * v10424)
  t380 = (v10439 >> 0x3c)
  t381 = (v10448 >> 0x20)
  t382 = (v10450 >> (zext<64>(extract<7:0>(v10441)) & 0x3f))
  t383 = (v10457 ^ v10435)
  t384 = (v10464 * v10424)
  t385 = concat(0x0, (0x1 & ((v10420 == 1) ? 0x1 : 0x0)))
  t386 = (v10471 ^ v10260)
  t387 = concat(0x0, ((v10504 == 1) ? 0x1 : 0x0))
  t388 = (v10426 ^ v10508)
  t389 = (v10510 * v10508)
  t390 = (v10521 >> 0x3c)
  t391 = (v10530 >> 0x20)
  t392 = (v10532 >> (zext<64>(extract<7:0>(v10523)) & 0x3f))
  t393 = zext<?>(v10547)
  t394 = zext<?>(v10550)
  t395 = (v10539 ^ v10517)
  t396 = (v10558 * v10508)
  t397 = (v10565 ^ v10260)
  t398 = (v10569 - v10576)
  t399 = (v10578 - v9640)
  t400 = (v10586 - v9841)
  t401 = (v10594 - v9922)
  t402 = (v10602 - v10157)
  t403 = (v10610 - v10411)
  t404 = (v10626 + v10618)
  t405 = (v10638 + v10636)
  t406 = (v10640 + v9858)
  t407 = (v10648 + v10182)
  t408 = (v10656 + v10411)
  t409 = (v10628 * v10551)
  t410 = (v10664 + v10676)
  t411 = (v10678 + v10672)
  t412 = (v10709 - v10716)
  t413 = (v10726 + v10718)
  t414 = (v10736 | v9393)
  t415 = (v10728 * v10738)
  t416 = (v10762 - v10716)
  t417 = (v10771 - v10756)
  t418 = (v10787 + v10779)
  t419 = (v10797 | v10799)
  t420 = (v10789 * v10801)
  t421 = (v10808 + v10756)
  t422 = (v10551 | v10409)
  t423 = (v10716 + v10812)
  t424 = -(v10812)
  t425 = (v10835 * v10820)
  t426 = (v10843 + v10827)
  t427 = (v10875 - v10857)
  t428 = (v10885 + v10877)
  t429 = (v10910 | v9412)
  t430 = concat(extract<63:8>(v10847), ((v10917 == 0) ? 0x1 : 0x0))
  t431 = (v10962 + v7917)
  t432 = concat(extract<63:8>(v10847), (((v10917 == 0) ? 0x1 : 0x0) & 0xc2))
  t433 = zext<?>(v10987)
  t434 = (v10801 | v10988)
  t435 = (v10964 * v10990)
  t436 = (v11054 + v9123)
  t437 = (v11072 - v11082)
  t438 = (v11094 + v11086)
  t439 = (v11096 * v11104)
  t440 = (v11104 | v11080)
  t441 = (v11119 * v11110)
  t442 = (v11131 + v11127)
  t443 = (v11133 * v10738)
  t444 = (v11127 - v11141)
  t445 = (v11153 + v11145)
  t446 = (v11145 - v11165)
  t447 = (v11169 + v11177)
  t448 = (v11179 + 0x61ec5)
  t449 = (v11181 * v11189)
  t450 = (v11169 - v11191)
  t451 = (v11214 + v11206)
  t452 = (v11224 - v10997)
  t453 = (v11228 * v10820)
  t454 = (v11216 * v10820)
  t455 = (v10820 | v11163)
  t456 = (v10988 | v11189)
  t457 = (v11251 | v11244)
  t458 = (v10887 * v11258)
  t459 = (v11267 + v11275)
  t460 = (v11300 + v8071)
  t461 = (v11302 + v11236)
  t462 = (v11340 - v11342)
  t463 = (v11344 - v11333)
  t464 = (v11360 + v11352)
  t465 = (v11362 * v11258)
  t466 = (v11384 + v11370)
  t467 = (v11432 * v11110)
  t468 = (v11440 + v11420)
  t469 = (v11452 - v11444)
  t470 = (v11454 * v11189)
  t471 = (v11464 + v11444)
  t472 = (v11491 + v10095)
  t473 = (v11499 - v11082)
  t474 = (v11507 - v11106)
  t475 = (v11525 + v11523)
  t476 = (v11527 * v11462)
  t477 = (v11539 + v11106)
  t478 = (v11555 + v11547)
  t479 = (v11557 + v11535)
  t480 = (v11584 + v8752)
  t481 = (v11605 * v11110)
  t482 = (v11607 + v7865)
  t483 = (v11611 + v11141)
  t484 = (v11619 + v11165)
  t485 = (v11627 + v11191)
  t486 = (v11635 + v11240)
  t487 = (v11651 + v11643)
  t488 = (v11653 + v10686)
  t489 = extract<63:56>(v2059)
  t490 = extract<55:48>(v2059)
  t491 = extract<47:40>(v2059)
  t492 = extract<39:32>(v2059)
  t493 = extract<31:24>(v2059)
  t494 = extract<23:16>(v2059)
  t495 = extract<15:8>(v2059)
  t496 = extract<63:56>(v2050)
  t497 = extract<55:48>(v2050)
  t498 = extract<47:40>(v2050)
  t499 = extract<39:32>(v2050)
  t500 = extract<31:24>(v2050)
  t501 = extract<23:16>(v2050)
  t502 = extract<15:8>(v2050)
  t503 = extract<63:56>(v2056)
  t504 = extract<55:48>(v2056)
  t505 = extract<47:40>(v2056)
  t506 = extract<39:32>(v2056)
  t507 = extract<31:24>(v2056)
  t508 = extract<23:16>(v2056)
  t509 = extract<15:8>(v2056)
  t510 = extract<63:56>(v2048)
  t511 = extract<55:48>(v2048)
  t512 = extract<47:40>(v2048)
  t513 = extract<39:32>(v2048)
  t514 = extract<31:24>(v2048)
  t515 = extract<23:16>(v2048)
  t516 = extract<15:8>(v2048)
  t517 = extract<63:56>(v2049)
  t518 = extract<55:48>(v2049)
  t519 = extract<47:40>(v2049)
  t520 = extract<39:32>(v2049)
  t521 = extract<31:24>(v2049)
  t522 = extract<23:16>(v2049)
  t523 = extract<15:8>(v2049)
  t524 = extract<63:56>(v2055)
  t525 = extract<55:48>(v2055)
  t526 = extract<47:40>(v2055)
  t527 = extract<39:32>(v2055)
  t528 = extract<31:24>(v2055)
  t529 = extract<23:16>(v2055)
  t530 = extract<15:8>(v2055)
  t531 = extract<63:56>(v2054)
  t532 = extract<55:48>(v2054)
  t533 = extract<47:40>(v2054)
  t534 = extract<39:32>(v2054)
  t535 = extract<31:24>(v2054)
  t536 = extract<23:16>(v2054)
  t537 = extract<15:8>(v2054)
  t538 = extract<63:56>(v2051)
  t539 = extract<55:48>(v2051)
  t540 = extract<47:40>(v2051)
  t541 = extract<39:32>(v2051)
  t542 = extract<31:24>(v2051)
  t543 = extract<23:16>(v2051)
  t544 = extract<15:8>(v2051)
  t545 = extract<63:56>(v2247)
  t546 = extract<55:48>(v2247)
  t547 = extract<47:40>(v2247)
  t548 = extract<39:32>(v2247)
  t549 = extract<31:24>(v2247)
  t550 = extract<23:16>(v2247)
  t551 = extract<15:8>(v2247)
  t552 = extract<63:56>(v2058)
  t553 = extract<55:48>(v2058)
  t554 = extract<47:40>(v2058)
  t555 = extract<39:32>(v2058)
  t556 = extract<31:24>(v2058)
  t557 = extract<23:16>(v2058)
  t558 = extract<15:8>(v2058)
  t559 = extract<63:56>(v2053)
  t560 = extract<55:48>(v2053)
  t561 = extract<47:40>(v2053)
  t562 = extract<39:32>(v2053)
  t563 = extract<31:24>(v2053)
  t564 = extract<23:16>(v2053)
  t565 = extract<15:8>(v2053)
  t566 = extract<63:56>(v2057)
  t567 = extract<55:48>(v2057)
  t568 = extract<47:40>(v2057)
  t569 = extract<39:32>(v2057)
  t570 = extract<31:24>(v2057)
  t571 = extract<23:16>(v2057)
  t572 = extract<15:8>(v2057)
  t573 = extract<63:56>(v2983)
  t574 = extract<55:48>(v2983)
  t575 = extract<47:40>(v2983)
  t576 = extract<39:32>(v2983)
  t577 = extract<31:24>(v2983)
  t578 = extract<23:16>(v2983)
  t579 = extract<15:8>(v2983)
  t580 = extract<63:56>(v2996)
  t581 = extract<55:48>(v2996)
  t582 = extract<47:40>(v2996)
  t583 = extract<39:32>(v2996)
  t584 = extract<31:24>(v2996)
  t585 = extract<23:16>(v2996)
  t586 = extract<15:8>(v2996)
  t587 = extract<63:56>(v3009)
  t588 = extract<55:48>(v3009)
  t589 = extract<47:40>(v3009)
  t590 = extract<39:32>(v3009)
  t591 = extract<31:24>(v3009)
  t592 = extract<23:16>(v3009)
  t593 = extract<15:8>(v3009)
  t594 = extract<63:56>(v3022)
  t595 = extract<55:48>(v3022)
  t596 = extract<47:40>(v3022)
  t597 = extract<39:32>(v3022)
  t598 = extract<31:24>(v3022)
  t599 = extract<23:16>(v3022)
  t600 = extract<15:8>(v3022)
  t601 = extract<63:56>(v3306)
  t602 = extract<55:48>(v3306)
  t603 = extract<47:40>(v3306)
  t604 = extract<39:32>(v3306)
  t605 = extract<31:24>(v3306)
  t606 = extract<23:16>(v3306)
  t607 = extract<15:8>(v3306)
  t608 = extract<63:56>(v4226)
  t609 = extract<55:48>(v4226)
  t610 = extract<47:40>(v4226)
  t611 = extract<39:32>(v4226)
  t612 = extract<31:24>(v4226)
  t613 = extract<23:16>(v4226)
  t614 = extract<15:8>(v4226)
  t615 = extract<63:56>(v4515)
  t616 = extract<55:48>(v4515)
  t617 = extract<47:40>(v4515)
  t618 = extract<39:32>(v4515)
  t619 = extract<31:24>(v4515)
  t620 = extract<23:16>(v4515)
  t621 = extract<15:8>(v4515)
  t622 = extract<63:56>(v4622)
  t623 = extract<55:48>(v4622)
  t624 = extract<47:40>(v4622)
  t625 = extract<39:32>(v4622)
  t626 = extract<31:24>(v4622)
  t627 = extract<23:16>(v4622)
  t628 = extract<15:8>(v4622)
  t629 = extract<63:56>(v5941)
  t630 = extract<55:48>(v5941)
  t631 = extract<47:40>(v5941)
  t632 = extract<39:32>(v5941)
  t633 = extract<31:24>(v5941)
  t634 = extract<23:16>(v5941)
  t635 = extract<15:8>(v5941)
  t636 = ((((v6011 == 0) ? 0x1 : 0x0) | 0x1) & 0x13)
  t637 = zext<?>(v6080)
  t638 = extract<63:56>(v6373)
  t639 = extract<55:48>(v6373)
  t640 = extract<47:40>(v6373)
  t641 = extract<39:32>(v6373)
  t642 = extract<31:24>(v6373)
  t643 = extract<23:16>(v6373)
  t644 = extract<15:8>(v6373)
  t645 = extract<63:56>(v6404)
  t646 = extract<55:48>(v6404)
  t647 = extract<47:40>(v6404)
  t648 = extract<39:32>(v6404)
  t649 = extract<31:24>(v6404)
  t650 = extract<23:16>(v6404)
  t651 = extract<15:8>(v6404)
  t652 = extract<63:56>(v6486)
  t653 = extract<55:48>(v6486)
  t654 = extract<47:40>(v6486)
  t655 = extract<39:32>(v6486)
  t656 = extract<31:24>(v6486)
  t657 = extract<23:16>(v6486)
  t658 = extract<15:8>(v6486)
  t659 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v6495, v6496, v6497, v6498, v6499, v6500, v6501, v6502)
  t660 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t661 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v6413, v6414, v6415, v6416, v6417, v6418, v6419, v6420)
  t662 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t663 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t664 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t665 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t666 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6384, v6385, v6386, v6387, v6388, v6389, v6390, v6391)
  t667 = concat(v6044, v6045, v6046, v6047, v6048, v6049, v6050, v6051, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t668 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t669 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v6033, v6034, v6035, v6036, v6037, v6038, v6039, v6040)
  t670 = extract<63:56>(v6773)
  t671 = extract<55:48>(v6773)
  t672 = extract<47:40>(v6773)
  t673 = extract<39:32>(v6773)
  t674 = extract<31:24>(v6773)
  t675 = extract<23:16>(v6773)
  t676 = extract<15:8>(v6773)
  t677 = extract<63:56>(v7878)
  t678 = extract<55:48>(v7878)
  t679 = extract<47:40>(v7878)
  t680 = extract<39:32>(v7878)
  t681 = extract<31:24>(v7878)
  t682 = extract<23:16>(v7878)
  t683 = extract<15:8>(v7878)
  t684 = extract<63:56>(v7891)
  t685 = extract<55:48>(v7891)
  t686 = extract<47:40>(v7891)
  t687 = extract<39:32>(v7891)
  t688 = extract<31:24>(v7891)
  t689 = extract<23:16>(v7891)
  t690 = extract<15:8>(v7891)
  t691 = extract<63:56>(v7904)
  t692 = extract<55:48>(v7904)
  t693 = extract<47:40>(v7904)
  t694 = extract<39:32>(v7904)
  t695 = extract<31:24>(v7904)
  t696 = extract<23:16>(v7904)
  t697 = extract<15:8>(v7904)
  t698 = extract<63:56>(v7919)
  t699 = extract<55:48>(v7919)
  t700 = extract<47:40>(v7919)
  t701 = extract<39:32>(v7919)
  t702 = extract<31:24>(v7919)
  t703 = extract<23:16>(v7919)
  t704 = extract<15:8>(v7919)
  t705 = extract<63:56>(v7917)
  t706 = extract<55:48>(v7917)
  t707 = extract<47:40>(v7917)
  t708 = extract<39:32>(v7917)
  t709 = extract<31:24>(v7917)
  t710 = extract<23:16>(v7917)
  t711 = extract<15:8>(v7917)
  t712 = extract<63:56>(v8201)
  t713 = extract<55:48>(v8201)
  t714 = extract<47:40>(v8201)
  t715 = extract<39:32>(v8201)
  t716 = extract<31:24>(v8201)
  t717 = extract<23:16>(v8201)
  t718 = extract<15:8>(v8201)
  t719 = (v8683 - v8690)
  t720 = (extract<31:0>(v8702) & extract<31:0>(v8630))
  t721 = extract<63:56>(v8752)
  t722 = extract<55:48>(v8752)
  t723 = extract<47:40>(v8752)
  t724 = extract<39:32>(v8752)
  t725 = extract<31:24>(v8752)
  t726 = extract<23:16>(v8752)
  t727 = extract<15:8>(v8752)
  t728 = (extract<31:0>(v9038) & 0x1)
  t729 = extract<63:56>(v9094)
  t730 = extract<55:48>(v9094)
  t731 = extract<47:40>(v9094)
  t732 = extract<39:32>(v9094)
  t733 = extract<31:24>(v9093)
  t734 = extract<23:16>(v9093)
  t735 = extract<15:8>(v9093)
  t736 = extract<63:56>(v9123)
  t737 = extract<55:48>(v9123)
  t738 = extract<47:40>(v9123)
  t739 = extract<39:32>(v9123)
  t740 = extract<31:24>(v9123)
  t741 = extract<23:16>(v9123)
  t742 = extract<15:8>(v9123)
  t743 = extract<63:56>(v9412)
  t744 = extract<55:48>(v9412)
  t745 = extract<47:40>(v9412)
  t746 = extract<39:32>(v9412)
  t747 = extract<31:24>(v9412)
  t748 = extract<23:16>(v9412)
  t749 = extract<15:8>(v9412)
  t750 = extract<63:56>(v9519)
  t751 = extract<55:48>(v9519)
  t752 = extract<47:40>(v9519)
  t753 = extract<39:32>(v9519)
  t754 = extract<31:24>(v9519)
  t755 = extract<23:16>(v9519)
  t756 = extract<15:8>(v9519)
  t757 = (((v9417 == 1) ? 0x1 : 0x0) & 0x1)
  t758 = zext<?>(v9581)
  t759 = (extract<31:0>(v9539) & v9582)
  t760 = extract<63:56>(v9586)
  t761 = extract<55:48>(v9586)
  t762 = extract<47:40>(v9586)
  t763 = extract<39:32>(v9586)
  t764 = extract<31:24>(v9585)
  t765 = extract<23:16>(v9585)
  t766 = extract<15:8>(v9585)
  t767 = extract<63:56>(v9858)
  t768 = extract<55:48>(v9858)
  t769 = extract<47:40>(v9858)
  t770 = extract<39:32>(v9858)
  t771 = extract<31:24>(v9858)
  t772 = extract<23:16>(v9858)
  t773 = extract<15:8>(v9858)
  t774 = extract<63:56>(v9640)
  t775 = extract<55:48>(v9640)
  t776 = extract<47:40>(v9640)
  t777 = extract<39:32>(v9640)
  t778 = extract<31:24>(v9640)
  t779 = extract<23:16>(v9640)
  t780 = extract<15:8>(v9640)
  t781 = extract<63:56>(v9181)
  t782 = extract<55:48>(v9181)
  t783 = extract<47:40>(v9181)
  t784 = extract<39:32>(v9181)
  t785 = extract<31:24>(v9181)
  t786 = extract<23:16>(v9181)
  t787 = extract<15:8>(v9181)
  t788 = (v9993 - v10000)
  t789 = (((v9931 == 1) ? 0x1 : 0x0) & 0x1)
  t790 = zext<?>(v10061)
  t791 = (extract<31:0>(v10019) & v10062)
  t792 = extract<63:56>(v10066)
  t793 = extract<55:48>(v10066)
  t794 = extract<47:40>(v10066)
  t795 = extract<39:32>(v10066)
  t796 = extract<31:24>(v10065)
  t797 = extract<23:16>(v10065)
  t798 = extract<15:8>(v10065)
  t799 = extract<63:56>(v10095)
  t800 = extract<55:48>(v10095)
  t801 = extract<47:40>(v10095)
  t802 = extract<39:32>(v10095)
  t803 = extract<31:24>(v10095)
  t804 = extract<23:16>(v10095)
  t805 = extract<15:8>(v10095)
  t806 = extract<63:56>(v10182)
  t807 = extract<55:48>(v10182)
  t808 = extract<47:40>(v10182)
  t809 = extract<39:32>(v10182)
  t810 = extract<31:24>(v10182)
  t811 = extract<23:16>(v10182)
  t812 = extract<15:8>(v10182)
  t813 = (v10482 - v10489)
  t814 = (0x1 & ((v10420 == 1) ? 0x1 : 0x0))
  t815 = zext<?>(v10546)
  t816 = (extract<31:0>(v10506) & v10547)
  t817 = extract<63:56>(v10686)
  t818 = extract<55:48>(v10686)
  t819 = extract<47:40>(v10686)
  t820 = extract<39:32>(v10686)
  t821 = extract<31:24>(v10686)
  t822 = extract<23:16>(v10686)
  t823 = extract<15:8>(v10686)
  t824 = extract<63:56>(v10738)
  t825 = extract<55:48>(v10738)
  t826 = extract<47:40>(v10738)
  t827 = extract<39:32>(v10738)
  t828 = extract<31:24>(v10738)
  t829 = extract<23:16>(v10738)
  t830 = extract<15:8>(v10738)
  t831 = extract<63:56>(v10694)
  t832 = extract<55:48>(v10694)
  t833 = extract<47:40>(v10694)
  t834 = extract<39:32>(v10694)
  t835 = extract<31:24>(v10694)
  t836 = extract<23:16>(v10694)
  t837 = extract<15:8>(v10694)
  t838 = extract<63:56>(v10847)
  t839 = extract<55:48>(v10847)
  t840 = extract<47:40>(v10847)
  t841 = extract<39:32>(v10847)
  t842 = extract<31:24>(v10847)
  t843 = extract<23:16>(v10847)
  t844 = extract<15:8>(v10847)
  t845 = (((v10917 == 0) ? 0x1 : 0x0) & 0xc2)
  t846 = zext<?>(v10986)
  t847 = extract<63:56>(v11191)
  t848 = extract<55:48>(v11191)
  t849 = extract<47:40>(v11191)
  t850 = extract<39:32>(v11191)
  t851 = extract<31:24>(v11191)
  t852 = extract<23:16>(v11191)
  t853 = extract<15:8>(v11191)
  t854 = extract<63:56>(v11279)
  t855 = extract<55:48>(v11279)
  t856 = extract<47:40>(v11279)
  t857 = extract<39:32>(v11279)
  t858 = extract<31:24>(v11279)
  t859 = extract<23:16>(v11279)
  t860 = extract<15:8>(v11279)
  t861 = extract<63:56>(v11310)
  t862 = extract<55:48>(v11310)
  t863 = extract<47:40>(v11310)
  t864 = extract<39:32>(v11310)
  t865 = extract<31:24>(v11310)
  t866 = extract<23:16>(v11310)
  t867 = extract<15:8>(v11310)
  t868 = extract<63:56>(v11392)
  t869 = extract<55:48>(v11392)
  t870 = extract<47:40>(v11392)
  t871 = extract<39:32>(v11392)
  t872 = extract<31:24>(v11392)
  t873 = extract<23:16>(v11392)
  t874 = extract<15:8>(v11392)
  t875 = extract<63:56>(v11468)
  t876 = extract<55:48>(v11468)
  t877 = extract<47:40>(v11468)
  t878 = extract<39:32>(v11468)
  t879 = extract<31:24>(v11468)
  t880 = extract<23:16>(v11468)
  t881 = extract<15:8>(v11468)
  t882 = extract<63:56>(v11565)
  t883 = extract<55:48>(v11565)
  t884 = extract<47:40>(v11565)
  t885 = extract<39:32>(v11565)
  t886 = extract<31:24>(v11565)
  t887 = extract<23:16>(v11565)
  t888 = extract<15:8>(v11565)
  t889 = extract<63:56>(v11586)
  t890 = extract<55:48>(v11586)
  t891 = extract<47:40>(v11586)
  t892 = extract<39:32>(v11586)
  t893 = extract<31:24>(v11586)
  t894 = extract<23:16>(v11586)
  t895 = extract<15:8>(v11586)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18005858d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181357624: mov rbp, rsp
    rbp = v2783;

    // 0x18135762e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181357636: mov r15, qword ptr [r12 + 0x38]
    r15 = v2050;

    // 0x18135763b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181357643: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x181357692: setb bl
    rbx = t1;

    // 0x181357698: or bl, al
    rbx = t1;

    // 0x1813576a1: mov rcx, r13
    rcx = v2916;

    // 0x1813576a7: mov rsi, rcx
    rsi = v2920;

    // 0x1813576bd: imul r8, rdi
    r8 = v2940;

    // 0x1813576c7: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1813576d0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813576d9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813576e5: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813576f1: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813576f9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x181357705: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x181357735: mov r8, rsi
    r8 = v3063;

    // 0x18135773b: imul rsi, rdi
    rsi = v3073;

    // 0x181357771: mov rbx, r9
    rbx = v2820;

    // 0x1813577ac: mov r9, r10
    r9 = v2970;

    // 0x1813577af: sub r9, rax
    r9 = t2;

    // 0x1813577b2: add r9, r8
    r9 = t3;

    // 0x1813577b5: sub r13, rax
    r13 = t4;

    // 0x1813577bf: mov r8, rdi
    r8 = v3212;

    // 0x1813577c6: sub r9, r8
    r9 = v3233;

    // 0x1813577d3: add r10, r9
    r10 = t5;

    // 0x1813577d6: sub r13, r8
    r13 = v3241;

    // 0x1813577d9: add r8, rax
    r8 = v3022;

    // 0x1813577dc: mov rax, qword ptr [rbp - 8]
    rax = v2880;

    // 0x1813577e4: add r8, r10
    r8 = v3292;

    // 0x1813577eb: sub r13, r10
    r13 = v3284;

    // 0x181357820: add r11, r9
    r11 = v3381;

    // 0x181357847: add rax, rdx
    rax = v3424;

    // 0x18135785b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3024;

    // 0x18135785f: mov r8, r14
    r8 = v3453;

    // 0x181357862: xor r8, rdx
    r8 = v3451;

    // 0x181357869: mov rcx, r8
    rcx = v3464;

    // 0x181357870: mov r9, r8
    r9 = v3464;

    // 0x181357887: mov rbx, r14
    rbx = v3453;

    // 0x18135788a: xor rbx, r10
    rbx = v3500;

    // 0x181357891: mov rcx, rbx
    rcx = v3511;

    // 0x181357898: mov r8, rbx
    r8 = v3511;

    // 0x1813578ba: mov rbx, r14
    rbx = v3453;

    // 0x1813578bd: xor rbx, r10
    rbx = v3562;

    // 0x1813578c4: mov rcx, rbx
    rcx = v3573;

    // 0x1813578cf: mov r12, rbx
    r12 = v3573;

    // 0x181357907: mov rbx, r14
    rbx = v3453;

    // 0x18135790a: xor rbx, r10
    rbx = v3650;

    // 0x181357911: mov rcx, rbx
    rcx = v3661;

    // 0x181357918: mov r12, rbx
    r12 = v3661;

    // 0x181357950: mov r10, r14
    r10 = v3453;

    // 0x181357953: xor r10, r9
    r10 = v3737;

    // 0x18135795a: mov rcx, r10
    rcx = v3748;

    // 0x181357961: mov r12, r10
    r12 = v3748;

    // 0x181357996: mov r10, r15
    r10 = v2818;

    // 0x181357999: xor r10, r8
    r10 = t6;

    // 0x18135799c: imul r10, r8
    r10 = t7;

    // 0x1813579a0: mov rcx, r10
    rcx = v3827;

    // 0x1813579a3: shr rcx, 0x3c
    rcx = t8;

    // 0x1813579a7: mov r9, r10
    r9 = v3827;

    // 0x1813579aa: shr r9, 0x20
    r9 = t9;

    // 0x1813579ae: shr r9, cl
    r9 = t10;

    // 0x1813579b5: xor r9, r10
    r9 = t11;

    // 0x1813579b8: imul r9, r8
    r9 = t12;

    // 0x1813579c6: mov r10, r15
    r10 = v2818;

    // 0x1813579c9: xor r10, r8
    r10 = t13;

    // 0x1813579cc: imul r10, r8
    r10 = t14;

    // 0x1813579d0: mov rcx, r10
    rcx = v3882;

    // 0x1813579d3: shr rcx, 0x3c
    rcx = t15;

    // 0x1813579d7: mov rdx, r10
    rdx = v3882;

    // 0x1813579da: shr rdx, 0x20
    rdx = t16;

    // 0x1813579de: shr rdx, cl
    rdx = t17;

    // 0x1813579e1: xor rdx, r10
    rdx = t18;

    // 0x1813579e4: imul rdx, r8
    rdx = t19;

    // 0x1813579e8: xor r9, rdx
    r9 = t20;

    // 0x1813579f5: xor r8, r9
    r8 = t21;

    // 0x181357a02: mov rbx, r15
    rbx = v2818;

    // 0x181357a05: xor rbx, r10
    rbx = t22;

    // 0x181357a08: imul rbx, r10
    rbx = t23;

    // 0x181357a0c: mov rcx, rbx
    rcx = v3949;

    // 0x181357a0f: shr rcx, 0x3c
    rcx = t24;

    // 0x181357a13: mov r9, rbx
    r9 = v3949;

    // 0x181357a16: shr r9, 0x20
    r9 = t25;

    // 0x181357a1a: shr r9, cl
    r9 = t26;

    // 0x181357a1d: xor r9, rbx
    r9 = t27;

    // 0x181357a20: imul r9, r10
    r9 = t28;

    // 0x181357a24: xor r9, rdx
    r9 = t29;

    // 0x181357a31: mov rbx, r15
    rbx = v2818;

    // 0x181357a34: xor rbx, r10
    rbx = t30;

    // 0x181357a37: imul rbx, r10
    rbx = t31;

    // 0x181357a3b: mov rcx, rbx
    rcx = v4007;

    // 0x181357a3e: shr rcx, 0x3c
    rcx = t32;

    // 0x181357a42: mov r12, rbx
    r12 = v4007;

    // 0x181357a45: shr r12, 0x20
    r12 = t33;

    // 0x181357a49: shr r12, cl
    r12 = t34;

    // 0x181357a56: xor rcx, r9
    rcx = t35;

    // 0x181357a59: or rcx, r8
    rcx = t36;

    // 0x181357a5c: xor r12, rbx
    r12 = t37;

    // 0x181357a5f: imul r12, r10
    r12 = t38;

    // 0x181357a63: xor r12, rdx
    r12 = t39;

    // 0x181357a70: xor r9, r12
    r9 = t40;

    // 0x181357a75: mov r12, qword ptr [rbp - 0x58]
    r12 = v2822;

    // 0x181357a8d: sub r8, rax
    r8 = v4090;

    // 0x181357aa2: or r9, rcx
    r9 = t41;

    // 0x181357aa5: sete r10b
    r10 = t42;

    // 0x181357ab3: xor r15, r9
    r15 = t43;

    // 0x181357ab6: imul r15, r9
    r15 = t44;

    // 0x181357aba: mov rcx, r15
    rcx = v4153;

    // 0x181357abd: shr rcx, 0x3c
    rcx = t45;

    // 0x181357ac1: mov rbx, r15
    rbx = v4153;

    // 0x181357ac4: shr rbx, 0x20
    rbx = t46;

    // 0x181357ac8: shr rbx, cl
    rbx = t47;

    // 0x181357acb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3176;

    // 0x181357acf: mov r14, qword ptr [rbp - 0x18]
    r14 = v3096;

    // 0x181357ae1: xor rbx, r15
    rbx = t48;

    // 0x181357ae4: imul rbx, r9
    rbx = t49;

    // 0x181357ae8: xor rbx, rdx
    rbx = t50;

    // 0x181357af2: add r8, rax
    r8 = v3856;

    // 0x181357af5: mov rax, rbx
    rax = v4226;

    // 0x181357af8: sub rax, r8
    rax = v4252;

    // 0x181357b05: add rcx, rax
    rcx = t51;

    // 0x181357b0c: add rcx, r8
    rcx = v4244;

    // 0x181357b0f: mov r9, rcx
    r9 = v4276;

    // 0x181357b1c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3009;

    // 0x181357b20: mov rdi, rbx
    rdi = v4288;

    // 0x181357b23: xor rdi, rsi
    rdi = t52;

    // 0x181357b26: imul rdi, rsi
    rdi = t53;

    // 0x181357b2a: mov rcx, rdi
    rcx = v4299;

    // 0x181357b2d: shr rcx, 0x3c
    rcx = t54;

    // 0x181357b31: mov rdx, rdi
    rdx = v4299;

    // 0x181357b34: shr rdx, 0x20
    rdx = t55;

    // 0x181357b38: shr rdx, cl
    rdx = t56;

    // 0x181357b45: mov r10, rbx
    r10 = v4288;

    // 0x181357b48: xor r10, r8
    r10 = t57;

    // 0x181357b4b: imul r10, r8
    r10 = t58;

    // 0x181357b4f: mov rcx, r10
    rcx = v4339;

    // 0x181357b52: shr rcx, 0x3c
    rcx = t59;

    // 0x181357b56: mov rax, r10
    rax = v4339;

    // 0x181357b59: shr rax, 0x20
    rax = t60;

    // 0x181357b5d: shr rax, cl
    rax = t61;

    // 0x181357b60: xor rdx, rdi
    rdx = t62;

    // 0x181357b63: imul rdx, rsi
    rdx = t63;

    // 0x181357b67: xor rax, r10
    rax = t64;

    // 0x181357b6a: imul rax, r8
    rax = t65;

    // 0x181357b6e: xor rdx, rax
    rdx = t66;

    // 0x181357b7b: xor rsi, rdx
    rsi = t67;

    // 0x181357b88: mov rdi, rbx
    rdi = v4288;

    // 0x181357b8b: xor rdi, rdx
    rdi = t68;

    // 0x181357b8e: imul rdi, rdx
    rdi = t69;

    // 0x181357b92: mov rcx, rdi
    rcx = v4417;

    // 0x181357b95: shr rcx, 0x3c
    rcx = t70;

    // 0x181357b99: mov r8, rdi
    r8 = v4417;

    // 0x181357b9c: shr r8, 0x20
    r8 = t71;

    // 0x181357ba0: shr r8, cl
    r8 = t72;

    // 0x181357ba3: xor r8, rdi
    r8 = t73;

    // 0x181357ba6: imul r8, rdx
    r8 = t74;

    // 0x181357baa: xor r8, rax
    r8 = t75;

    // 0x181357bb7: xor rdx, r8
    rdx = t76;

    // 0x181357bbd: mov r15, r12
    r15 = v4081;

    // 0x181357bc0: mov r10, qword ptr [rbp - 8]
    r10 = v2880;

    // 0x181357bd1: sub rdi, r9
    rdi = v4486;

    // 0x181357be2: mov r12, rdi
    r12 = v4509;

    // 0x181357be5: or rdx, rsi
    rdx = t77;

    // 0x181357bef: sete dl
    rdx = t78;

    // 0x181357bfc: mov rdi, rbx
    rdi = v4288;

    // 0x181357bff: xor rdi, rsi
    rdi = t79;

    // 0x181357c02: imul rdi, rsi
    rdi = t80;

    // 0x181357c06: mov rcx, rdi
    rcx = v4546;

    // 0x181357c09: shr rcx, 0x3c
    rcx = t81;

    // 0x181357c0d: mov r8, rdi
    r8 = v4546;

    // 0x181357c10: shr r8, 0x20
    r8 = t82;

    // 0x181357c14: shr r8, cl
    r8 = t83;

    // 0x181357c17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3306;

    // 0x181357c20: and dl, r10b
    rdx = t84;

    // 0x181357c23: xor r8, rdi
    r8 = t85;

    // 0x181357c26: imul r8, rsi
    r8 = t86;

    // 0x181357c2a: xor r8, rax
    r8 = t87;

    // 0x181357c39: xor rcx, r8
    rcx = t88;

    // 0x181357c43: sete sil
    rsi = t89;

    // 0x181357c47: mov r10, rsi
    r10 = v4640;

    // 0x181357c54: mov r8, rbx
    r8 = v4288;

    // 0x181357c57: xor r8, rsi
    r8 = t90;

    // 0x181357c5a: imul r8, rsi
    r8 = t91;

    // 0x181357c5e: mov rcx, r8
    rcx = v4655;

    // 0x181357c61: shr rcx, 0x3c
    rcx = t92;

    // 0x181357c65: mov rdi, r8
    rdi = v4655;

    // 0x181357c68: shr rdi, 0x20
    rdi = t93;

    // 0x181357c6c: shr rdi, cl
    rdi = t94;

    // 0x181357c75: mov rbx, r10
    rbx = v4686;

    // 0x181357c7c: xor rdi, r8
    rdi = t95;

    // 0x181357c7f: imul rdi, rsi
    rdi = t96;

    // 0x181357c83: xor rdi, rax
    rdi = t97;

    // 0x181357c86: sub rdi, r9
    rdi = v4717;

    // 0x181357c89: sub rdi, r12
    rdi = v4724;

    // 0x181357c8c: mov r14, r12
    r14 = v4513;

    // 0x181357c99: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3024;

    // 0x181357c9d: mov rdx, rsi
    rdx = v4744;

    // 0x181357ca0: xor rdx, rax
    rdx = v4742;

    // 0x181357ca7: mov rcx, rdx
    rcx = v4755;

    // 0x181357cae: mov r8, rdx
    r8 = v4755;

    // 0x181357cc2: add r10, rdi
    r10 = t98;

    // 0x181357cd6: mov rdi, rsi
    rdi = v4744;

    // 0x181357cd9: mov r12, rsi
    r12 = v4744;

    // 0x181357cdc: xor rdi, rdx
    rdi = v4805;

    // 0x181357ce3: mov rcx, rdi
    rcx = v4818;

    // 0x181357cea: mov rax, rdi
    rax = v4818;

    // 0x181357d15: mov r8, rsi
    r8 = v4744;

    // 0x181357d18: xor r8, rdi
    r8 = v4874;

    // 0x181357d1f: mov rcx, r8
    rcx = v4885;

    // 0x181357d26: mov r11, r8
    r11 = v4885;

    // 0x181357d4b: mov rsi, r15
    rsi = v4475;

    // 0x181357d50: mov r15, qword ptr [rbp - 0x10]
    r15 = v2850;

    // 0x181357d62: mov r13, r14
    r13 = v4740;

    // 0x181357d6c: mov rdi, r9
    rdi = v4284;

    // 0x181357d81: sub r9, r14
    r9 = v4999;

    // 0x181357da0: mov r11, r12
    r11 = v4809;

    // 0x181357da3: xor r11, r8
    r11 = v5035;

    // 0x181357daa: mov rcx, r11
    rcx = v5046;

    // 0x181357db1: mov rbx, r11
    rbx = v5046;

    // 0x181357ddc: mov r15, r8
    r15 = v5117;

    // 0x181357de9: mov r11, r12
    r11 = v4809;

    // 0x181357dec: xor r11, r8
    r11 = v5121;

    // 0x181357df3: mov rcx, r11
    rcx = v5132;

    // 0x181357dfa: mov rbx, r11
    rbx = v5132;

    // 0x181357e1c: mov rax, rbx
    rax = v5192;

    // 0x181357e1f: sub rax, rdi
    rax = v5210;

    // 0x181357e22: sub rax, r13
    rax = v5212;

    // 0x181357e25: sub rax, r10
    rax = v5220;

    // 0x181357e28: sub rax, r9
    rax = v5228;

    // 0x181357e4c: mov rbx, rsi
    rbx = v4945;

    // 0x181357e5b: add r14, rax
    r14 = v5279;

    // 0x181357e68: mov r11, r12
    r11 = v4809;

    // 0x181357e6b: xor r11, r8
    r11 = v5300;

    // 0x181357e72: mov rcx, r11
    rcx = v5311;

    // 0x181357e79: mov rdx, r11
    rdx = v5311;

    // 0x181357e8d: sub rdi, r14
    rdi = v5340;

    // 0x181357ea1: mov r14, r12
    r14 = v4809;

    // 0x181357ea4: xor r14, r11
    r14 = v5361;

    // 0x181357eab: mov rcx, r14
    rcx = v5372;

    // 0x181357eb2: mov r8, r14
    r8 = v5372;

    // 0x181357ed0: mov r14, r12
    r14 = v4809;

    // 0x181357ed3: mov rax, r12
    rax = v4809;

    // 0x181357ed6: xor r14, r11
    r14 = v5419;

    // 0x181357edd: mov rcx, r14
    rcx = v5432;

    // 0x181357ee4: mov r12, r14
    r12 = v5432;

    // 0x181357f31: mov rsi, rax
    rsi = v5423;

    // 0x181357f34: xor rax, r11
    rax = v5521;

    // 0x181357f3b: mov rcx, rax
    rcx = v5532;

    // 0x181357f42: mov r14, rax
    r14 = v5532;

    // 0x181357f49: shr r14, cl
    r14 = v5547;

    // 0x181357f77: xor rsi, rax
    rsi = v5605;

    // 0x181357f7e: mov rcx, rsi
    rcx = v5614;

    // 0x181357f85: mov r14, rsi
    r14 = v5614;

    // 0x181357fa0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4284;

    // 0x181357fa4: sub r14, rcx
    r14 = v5663;

    // 0x181357fa7: sub r14, qword ptr [rbp - 0x88]
    r14 = v5672;

    // 0x181357fae: sub r14, r10
    r14 = v5680;

    // 0x181357fb1: sub r14, r9
    r14 = v5688;

    // 0x181357fb4: sub r14, r13
    r14 = v5696;

    // 0x181357fb7: sub r14, rdi
    r14 = v5704;

    // 0x181357fc7: mov r10, qword ptr [rbp - 0x68]
    r10 = v2805;

    // 0x181357fcb: mov r9, rcx
    r9 = v5670;

    // 0x181357fce: add r9, r10
    r9 = v5730;

    // 0x181357fd1: add r9, qword ptr [rbp - 0x90]
    r9 = v5734;

    // 0x181357fd8: add r9, qword ptr [rbp - 0x80]
    r9 = v5742;

    // 0x181357fdc: add r9, rdi
    r9 = v5750;

    // 0x181357ff0: add r9, rax
    r9 = v5772;

    // 0x181357ff3: mov rdi, r9
    rdi = v5780;

    // 0x181358007: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2983;

    // 0x18135800b: sub rax, rsi
    rax = t99;

    // 0x181358018: add rdx, rax
    rdx = t100;

    // 0x18135801b: mov rax, qword ptr [rbp - 8]
    rax = v4686;

    // 0x18135801f: or rax, qword ptr [rbp - 0x98]
    rax = v4496;

    // 0x18135803b: mov r8, rbx
    r8 = v5275;

    // 0x18135803e: sub rax, rsi
    rax = t101;

    // 0x181358041: sub rax, rdx
    rax = v5865;

    // 0x18135804e: add rcx, rax
    rcx = t102;

    // 0x181358051: mov rax, qword ptr [rbp - 0x10]
    rax = v5163;

    // 0x181358055: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5009;

    // 0x181358059: or rax, rbx
    rax = v5893;

    // 0x181358060: add rcx, rdx
    rcx = v5850;

    // 0x181358063: or r11, r12
    r11 = v5506;

    // 0x181358066: add rsi, rcx
    rsi = v5810;

    // 0x181358070: add rcx, rsi
    rcx = v5921;

    // 0x181358084: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2996;

    // 0x181358088: sub rdx, rsi
    rdx = t103;

    // 0x181358095: add r14, rdx
    r14 = t104;

    // 0x18135809b: mov r15, r8
    r15 = v5863;

    // 0x1813580a7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4622;

    // 0x1813580ae: or rsi, qword ptr [rbp - 0xa8]
    rsi = t105;

    // 0x1813580bf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3432;

    // 0x1813580ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1813580d9: setne cl
    rcx = t106;

    // 0x1813580dc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3115;

    // 0x1813580e0: add rdi, qword ptr [rbp - 0xd8]
    rdi = t107;

    // 0x1813580e7: or cl, r8b
    rcx = t108;

    // 0x1813580ea: and cl, dl
    rcx = t109;

    // 0x1813580ec: movzx r13d, cl
    r13 = t110;

    // 0x1813580f0: or rax, r13
    rax = v6082;

    // 0x1813580f3: imul rdi, rax
    rdi = t111;

    // 0x181358104: mov rcx, rax
    rcx = v6097;

    // 0x18135810b: mov rax, qword ptr [rbp - 0x78]
    rax = v2970;

    // 0x181358133: add rax, qword ptr [rbp - 0xb8]
    rax = t112;

    // 0x18135813a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4111;

    // 0x181358145: sub rax, r15
    rax = v6166;

    // 0x181358152: add rsi, rax
    rsi = t113;

    // 0x181358155: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4197;

    // 0x181358160: or r12, rdx
    r12 = v6174;

    // 0x181358181: add r10, rax
    r10 = v6225;

    // 0x181358189: sub rax, r10
    rax = v6221;

    // 0x181358196: add r9, rax
    r9 = v6247;

    // 0x181358199: mov rcx, rbx
    rcx = v5893;

    // 0x1813581a0: sub rax, r9
    rax = v6239;

    // 0x1813581ad: lea rdx, [rax + r8]
    rdx = v6271;

    // 0x1813581b8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5163;

    // 0x1813581c4: sub rax, rdx
    rax = v6263;

    // 0x1813581d1: add r8, rax
    r8 = v6308;

    // 0x1813581d4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3134;

    // 0x1813581db: mov rdx, rdi
    rdx = v6091;

    // 0x1813581de: sub rax, rdi
    rax = t114;

    // 0x1813581e9: or r11, rcx
    r11 = v6257;

    // 0x1813581ec: or r13, rbx
    r13 = v6082;

    // 0x1813581ef: or r13, r11
    r13 = v6345;

    // 0x181358200: imul r14, r13
    r14 = t115;

    // 0x181358204: add r11, r14
    r11 = t116;

    // 0x181358207: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x181358212: mov r11, rdx
    r11 = v6320;

    // 0x181358215: add r11, qword ptr [rbp - 0x70]
    r11 = t117;

    // 0x181358219: add r11, rax
    r11 = v6396;

    // 0x18135822d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2822;

    // 0x181358234: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3024;

    // 0x181358238: mov rax, qword ptr [rbp - 0xe0]
    rax = v2820;

    // 0x181358252: imul r14, r13
    r14 = t118;

    // 0x181358266: add r13, r14
    r13 = t119;

    // 0x18135827d: mov rax, qword ptr [rbp - 0x40]
    rax = v6017;

    // 0x181358281: sub r11, rax
    r11 = v6507;

    // 0x181358295: add r14, rax
    r14 = v6514;

    // 0x1813582a2: sub r11, r14
    r11 = v6546;

    // 0x1813582a5: mov rax, rbx
    rax = v6283;

    // 0x1813582ac: add r11, r14
    r11 = v6538;

    // 0x1813582b6: mov r11, qword ptr [rbp - 0x68]
    r11 = v2805;

    // 0x1813582ba: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6097;

    // 0x1813582c5: sub r11, r15
    r11 = v6593;

    // 0x1813582c8: sub r11, rsi
    r11 = v6601;

    // 0x1813582cb: mov rbx, r11
    rbx = v6609;

    // 0x1813582df: add r15, rcx
    r15 = v6583;

    // 0x1813582e2: add r15, rsi
    r15 = v6633;

    // 0x1813582f2: add rsi, r11
    rsi = v6651;

    // 0x1813582fc: mov rax, qword ptr [rbp - 0x48]
    rax = v6129;

    // 0x181358300: add rax, qword ptr [rbp - 0xc8]
    rax = v6678;

    // 0x18135831c: add rsi, qword ptr [rbp - 0x78]
    rsi = v2970;

    // 0x181358320: add rsi, r10
    rsi = v6705;

    // 0x181358323: add rsi, r9
    rsi = v6713;

    // 0x181358326: add rsi, qword ptr [rbp - 8]
    rsi = v6721;

    // 0x18135832a: add rsi, r8
    rsi = v6729;

    // 0x18135833e: mov r12, rdi
    r12 = v6381;

    // 0x181358348: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6659;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6680;

    // 0x180390c4e: mov rsp, r12
    rsp = v6763;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t120;
    zmm0 = t121;
    zmm0 = t122;
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;

    // 0x180390c85: mov r12, rsp
    r12 = v7586;

    // 0x181357624: mov rbp, rsp
    rbp = v7678;

    // 0x18135762e: mov rax, qword ptr [r12]
    rax = v7618;

    // 0x181357636: mov r15, qword ptr [r12 + 0x38]
    r15 = v2050;

    // 0x181357643: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7639;

    // 0x1813576a1: mov rcx, r13
    rcx = v7811;

    // 0x1813576a7: mov rsi, rcx
    rsi = v7815;

    // 0x1813576bd: imul r8, rdi
    r8 = v7835;

    // 0x1813576d0: mov rax, qword ptr [r12 + 0x78]
    rax = v5941;

    // 0x1813576d9: mov rax, qword ptr [r12 + 0x80]
    rax = v6373;

    // 0x1813576e5: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813576f1: mov rax, qword ptr [r12 + 0x120]
    rax = v6404;

    // 0x1813576f9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6486;

    // 0x181357735: mov r8, rsi
    r8 = v7958;

    // 0x18135773b: imul rsi, rdi
    rsi = v7968;

    // 0x181357764: add r11, r8
    r11 = v8010;

    // 0x181357771: mov rbx, r9
    rbx = v7715;

    // 0x1813577ac: mov r9, r10
    r9 = v7865;

    // 0x1813577af: sub r9, rax
    r9 = t131;

    // 0x1813577b2: add r9, r8
    r9 = t132;

    // 0x1813577b5: sub r13, rax
    r13 = t133;

    // 0x1813577bf: mov r8, rdi
    r8 = v8107;

    // 0x1813577c2: imul r8, r13
    r8 = v8136;

    // 0x1813577c6: sub r9, r8
    r9 = t134;

    // 0x1813577d3: add r10, r9
    r10 = t135;

    // 0x1813577d6: sub r13, r8
    r13 = t136;

    // 0x1813577d9: add r8, rax
    r8 = t137;

    // 0x1813577dc: mov rax, qword ptr [rbp - 8]
    rax = v7775;

    // 0x1813577e0: imul r10, rax
    r10 = v8171;

    // 0x1813577e4: add r8, r10
    r8 = t138;

    // 0x1813577eb: sub r13, r10
    r13 = t139;

    // 0x18135781c: imul r9, rax
    r9 = v8258;

    // 0x181357840: imul rdx, rdi
    rdx = v8307;

    // 0x18135785b: mov r14, qword ptr [rbp - 0x50]
    r14 = v7919;

    // 0x18135785f: mov r8, r14
    r8 = v8348;

    // 0x181357862: xor r8, rdx
    r8 = t140;

    // 0x181357865: imul r8, rdx
    r8 = t141;

    // 0x181357869: mov rcx, r8
    rcx = v8359;

    // 0x18135786c: shr rcx, 0x3c
    rcx = t142;

    // 0x181357870: mov r9, r8
    r9 = v8359;

    // 0x181357873: shr r9, 0x20
    r9 = t143;

    // 0x181357877: shr r9, cl
    r9 = t144;

    // 0x18135787a: xor r9, r8
    r9 = t145;

    // 0x181357887: mov rbx, r14
    rbx = v8348;

    // 0x18135788a: xor rbx, r10
    rbx = t146;

    // 0x18135788d: imul rbx, r10
    rbx = t147;

    // 0x181357891: mov rcx, rbx
    rcx = v8406;

    // 0x181357894: shr rcx, 0x3c
    rcx = t148;

    // 0x181357898: mov r8, rbx
    r8 = v8406;

    // 0x18135789b: shr r8, 0x20
    r8 = t149;

    // 0x18135789f: shr r8, cl
    r8 = t150;

    // 0x1813578a2: imul r9, rdx
    r9 = t151;

    // 0x1813578a6: xor r8, rbx
    r8 = t152;

    // 0x1813578a9: imul r8, r10
    r8 = t153;

    // 0x1813578ad: xor r9, r8
    r9 = t154;

    // 0x1813578ba: mov rbx, r14
    rbx = v8348;

    // 0x1813578bd: xor rbx, r10
    rbx = t155;

    // 0x1813578c0: imul rbx, r10
    rbx = t156;

    // 0x1813578c4: mov rcx, rbx
    rcx = v8468;

    // 0x1813578c7: shr rcx, 0x3c
    rcx = t157;

    // 0x1813578cf: mov r12, rbx
    r12 = v8468;

    // 0x1813578d2: shr r12, 0x20
    r12 = t158;

    // 0x1813578d6: shr r12, cl
    r12 = t159;

    // 0x1813578e3: add rdx, r9
    rdx = t160;

    // 0x1813578e6: xor r12, rbx
    r12 = t161;

    // 0x1813578e9: imul r12, r10
    r12 = t162;

    // 0x1813578ed: xor r12, r8
    r12 = t163;

    // 0x1813578fa: xor r9, r12
    r9 = t164;

    // 0x181357907: mov rbx, r14
    rbx = v8348;

    // 0x18135790a: xor rbx, r10
    rbx = t165;

    // 0x18135790d: imul rbx, r10
    rbx = t166;

    // 0x181357911: mov rcx, rbx
    rcx = v8556;

    // 0x181357914: shr rcx, 0x3c
    rcx = t167;

    // 0x181357918: mov r12, rbx
    r12 = v8556;

    // 0x18135791b: shr r12, 0x20
    r12 = t168;

    // 0x18135791f: shr r12, cl
    r12 = t169;

    // 0x181357922: xor r12, rbx
    r12 = t170;

    // 0x181357925: imul r12, r10
    r12 = t171;

    // 0x181357929: xor r12, r8
    r12 = t172;

    // 0x181357936: xor rcx, r12
    rcx = t173;

    // 0x181357939: imul r13, qword ptr [rbp - 0x10]
    r13 = v8220;

    // 0x181357940: or rcx, r9
    rcx = t174;

    // 0x181357943: sete bl
    rbx = t175;

    // 0x181357950: mov r10, r14
    r10 = v8348;

    // 0x181357953: xor r10, r9
    r10 = t176;

    // 0x181357956: imul r10, r9
    r10 = t177;

    // 0x18135795a: mov rcx, r10
    rcx = v8643;

    // 0x18135795d: shr rcx, 0x3c
    rcx = t178;

    // 0x181357961: mov r12, r10
    r12 = v8643;

    // 0x181357964: shr r12, 0x20
    r12 = t179;

    // 0x181357968: shr r12, cl
    r12 = t180;

    // 0x18135796b: xor r12, r10
    r12 = t181;

    // 0x18135796e: imul r12, r9
    r12 = t182;

    // 0x181357972: xor r12, r8
    r12 = t183;

    // 0x181357987: sete al
    rax = t184;

    // 0x18135798a: and eax, ebx
    rax = t185;

    // 0x181357996: mov r10, r15
    r10 = v7713;

    // 0x181357999: xor r10, r8
    r10 = t186;

    // 0x18135799c: imul r10, r8
    r10 = t187;

    // 0x1813579a0: mov rcx, r10
    rcx = v8723;

    // 0x1813579a3: shr rcx, 0x3c
    rcx = t188;

    // 0x1813579a7: mov r9, r10
    r9 = v8723;

    // 0x1813579aa: shr r9, 0x20
    r9 = t189;

    // 0x1813579ae: shr r9, cl
    r9 = t190;

    // 0x1813579b1: imul rax, rdx
    rax = t191;

    // 0x1813579b5: xor r9, r10
    r9 = t192;

    // 0x1813579b8: imul r9, r8
    r9 = t193;

    // 0x1813579c6: mov r10, r15
    r10 = v7713;

    // 0x1813579c9: xor r10, r8
    r10 = t194;

    // 0x1813579cc: imul r10, r8
    r10 = t195;

    // 0x1813579d0: mov rcx, r10
    rcx = v8778;

    // 0x1813579d3: shr rcx, 0x3c
    rcx = t196;

    // 0x1813579d7: mov rdx, r10
    rdx = v8778;

    // 0x1813579da: shr rdx, 0x20
    rdx = t197;

    // 0x1813579de: shr rdx, cl
    rdx = t198;

    // 0x1813579e1: xor rdx, r10
    rdx = t199;

    // 0x1813579e4: imul rdx, r8
    rdx = t200;

    // 0x1813579e8: xor r9, rdx
    r9 = t201;

    // 0x1813579f5: xor r8, r9
    r8 = t202;

    // 0x181357a02: mov rbx, r15
    rbx = v7713;

    // 0x181357a05: xor rbx, r10
    rbx = t203;

    // 0x181357a08: imul rbx, r10
    rbx = t204;

    // 0x181357a0c: mov rcx, rbx
    rcx = v8845;

    // 0x181357a0f: shr rcx, 0x3c
    rcx = t205;

    // 0x181357a13: mov r9, rbx
    r9 = v8845;

    // 0x181357a16: shr r9, 0x20
    r9 = t206;

    // 0x181357a1a: shr r9, cl
    r9 = t207;

    // 0x181357a1d: xor r9, rbx
    r9 = t208;

    // 0x181357a20: imul r9, r10
    r9 = t209;

    // 0x181357a24: xor r9, rdx
    r9 = t210;

    // 0x181357a31: mov rbx, r15
    rbx = v7713;

    // 0x181357a34: xor rbx, r10
    rbx = t211;

    // 0x181357a37: imul rbx, r10
    rbx = t212;

    // 0x181357a3b: mov rcx, rbx
    rcx = v8903;

    // 0x181357a3e: shr rcx, 0x3c
    rcx = t213;

    // 0x181357a42: mov r12, rbx
    r12 = v8903;

    // 0x181357a45: shr r12, 0x20
    r12 = t214;

    // 0x181357a49: shr r12, cl
    r12 = t215;

    // 0x181357a56: xor rcx, r9
    rcx = t216;

    // 0x181357a59: or rcx, r8
    rcx = t217;

    // 0x181357a5c: xor r12, rbx
    r12 = t218;

    // 0x181357a5f: imul r12, r10
    r12 = t219;

    // 0x181357a63: xor r12, rdx
    r12 = t220;

    // 0x181357a70: xor r9, r12
    r9 = t221;

    // 0x181357a75: mov r12, qword ptr [rbp - 0x58]
    r12 = v7717;

    // 0x181357a8d: sub r8, rax
    r8 = t222;

    // 0x181357a9b: imul r8, r10
    r8 = v8999;

    // 0x181357aa2: or r9, rcx
    r9 = t223;

    // 0x181357aa5: sete r10b
    r10 = t224;

    // 0x181357ab3: xor r15, r9
    r15 = t225;

    // 0x181357ab6: imul r15, r9
    r15 = t226;

    // 0x181357aba: mov rcx, r15
    rcx = v9049;

    // 0x181357abd: shr rcx, 0x3c
    rcx = t227;

    // 0x181357ac1: mov rbx, r15
    rbx = v9049;

    // 0x181357ac4: shr rbx, 0x20
    rbx = t228;

    // 0x181357ac8: shr rbx, cl
    rbx = t229;

    // 0x181357acb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8071;

    // 0x181357acf: mov r14, qword ptr [rbp - 0x18]
    r14 = v7991;

    // 0x181357ad7: and r10d, edi
    r10 = t230;

    // 0x181357ae1: xor rbx, r15
    rbx = t231;

    // 0x181357ae4: imul rbx, r9
    rbx = t232;

    // 0x181357ae8: xor rbx, rdx
    rbx = t233;

    // 0x181357af2: add r8, rax
    r8 = t234;

    // 0x181357af5: mov rax, rbx
    rax = v9123;

    // 0x181357af8: sub rax, r8
    rax = t235;

    // 0x181357b05: add rcx, rax
    rcx = t236;

    // 0x181357b08: imul rcx, r10
    rcx = t237;

    // 0x181357b0c: add rcx, r8
    rcx = t238;

    // 0x181357b0f: mov r9, rcx
    r9 = v9173;

    // 0x181357b1c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7904;

    // 0x181357b20: mov rdi, rbx
    rdi = v9185;

    // 0x181357b23: xor rdi, rsi
    rdi = t239;

    // 0x181357b26: imul rdi, rsi
    rdi = t240;

    // 0x181357b2a: mov rcx, rdi
    rcx = v9196;

    // 0x181357b2d: shr rcx, 0x3c
    rcx = t241;

    // 0x181357b31: mov rdx, rdi
    rdx = v9196;

    // 0x181357b34: shr rdx, 0x20
    rdx = t242;

    // 0x181357b38: shr rdx, cl
    rdx = t243;

    // 0x181357b45: mov r10, rbx
    r10 = v9185;

    // 0x181357b48: xor r10, r8
    r10 = t244;

    // 0x181357b4b: imul r10, r8
    r10 = t245;

    // 0x181357b4f: mov rcx, r10
    rcx = v9236;

    // 0x181357b52: shr rcx, 0x3c
    rcx = t246;

    // 0x181357b56: mov rax, r10
    rax = v9236;

    // 0x181357b59: shr rax, 0x20
    rax = t247;

    // 0x181357b5d: shr rax, cl
    rax = t248;

    // 0x181357b60: xor rdx, rdi
    rdx = t249;

    // 0x181357b63: imul rdx, rsi
    rdx = t250;

    // 0x181357b67: xor rax, r10
    rax = t251;

    // 0x181357b6a: imul rax, r8
    rax = t252;

    // 0x181357b6e: xor rdx, rax
    rdx = t253;

    // 0x181357b7b: xor rsi, rdx
    rsi = t254;

    // 0x181357b88: mov rdi, rbx
    rdi = v9185;

    // 0x181357b8b: xor rdi, rdx
    rdi = t255;

    // 0x181357b8e: imul rdi, rdx
    rdi = t256;

    // 0x181357b92: mov rcx, rdi
    rcx = v9314;

    // 0x181357b95: shr rcx, 0x3c
    rcx = t257;

    // 0x181357b99: mov r8, rdi
    r8 = v9314;

    // 0x181357b9c: shr r8, 0x20
    r8 = t258;

    // 0x181357ba0: shr r8, cl
    r8 = t259;

    // 0x181357ba3: xor r8, rdi
    r8 = t260;

    // 0x181357ba6: imul r8, rdx
    r8 = t261;

    // 0x181357baa: xor r8, rax
    r8 = t262;

    // 0x181357bb7: xor rdx, r8
    rdx = t263;

    // 0x181357bbd: mov r15, r12
    r15 = v8977;

    // 0x181357bc0: mov r10, qword ptr [rbp - 8]
    r10 = v7775;

    // 0x181357bd1: sub rdi, r9
    rdi = t264;

    // 0x181357bde: imul rdi, rcx
    rdi = v9385;

    // 0x181357be2: mov r12, rdi
    r12 = v9406;

    // 0x181357be5: or rdx, rsi
    rdx = t265;

    // 0x181357bef: sete dl
    rdx = t266;

    // 0x181357bfc: mov rdi, rbx
    rdi = v9185;

    // 0x181357bff: xor rdi, rsi
    rdi = t267;

    // 0x181357c02: imul rdi, rsi
    rdi = t268;

    // 0x181357c06: mov rcx, rdi
    rcx = v9443;

    // 0x181357c09: shr rcx, 0x3c
    rcx = t269;

    // 0x181357c0d: mov r8, rdi
    r8 = v9443;

    // 0x181357c10: shr r8, 0x20
    r8 = t270;

    // 0x181357c14: shr r8, cl
    r8 = t271;

    // 0x181357c17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8201;

    // 0x181357c20: and dl, r10b
    rdx = t272;

    // 0x181357c23: xor r8, rdi
    r8 = t273;

    // 0x181357c26: imul r8, rsi
    r8 = t274;

    // 0x181357c2a: xor r8, rax
    r8 = t275;

    // 0x181357c39: xor rcx, r8
    rcx = t276;

    // 0x181357c43: sete sil
    rsi = t277;

    // 0x181357c47: mov r10, rsi
    r10 = v9537;

    // 0x181357c54: mov r8, rbx
    r8 = v9185;

    // 0x181357c57: xor r8, rsi
    r8 = t278;

    // 0x181357c5a: imul r8, rsi
    r8 = t279;

    // 0x181357c5e: mov rcx, r8
    rcx = v9552;

    // 0x181357c61: shr rcx, 0x3c
    rcx = t280;

    // 0x181357c65: mov rdi, r8
    rdi = v9552;

    // 0x181357c68: shr rdi, 0x20
    rdi = t281;

    // 0x181357c6c: shr rdi, cl
    rdi = t282;

    // 0x181357c6f: movzx ecx, dl
    rcx = t283;

    // 0x181357c72: and r10d, ecx
    r10 = t284;

    // 0x181357c75: mov rbx, r10
    rbx = v9586;

    // 0x181357c7c: xor rdi, r8
    rdi = t285;

    // 0x181357c7f: imul rdi, rsi
    rdi = t286;

    // 0x181357c83: xor rdi, rax
    rdi = t287;

    // 0x181357c86: sub rdi, r9
    rdi = t288;

    // 0x181357c89: sub rdi, r12
    rdi = t289;

    // 0x181357c8c: mov r14, r12
    r14 = v9410;

    // 0x181357c99: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7919;

    // 0x181357c9d: mov rdx, rsi
    rdx = v9644;

    // 0x181357ca0: xor rdx, rax
    rdx = t290;

    // 0x181357ca3: imul rdx, rax
    rdx = t291;

    // 0x181357ca7: mov rcx, rdx
    rcx = v9655;

    // 0x181357caa: shr rcx, 0x3c
    rcx = t292;

    // 0x181357cae: mov r8, rdx
    r8 = v9655;

    // 0x181357cb1: shr r8, 0x20
    r8 = t293;

    // 0x181357cb5: shr r8, cl
    r8 = t294;

    // 0x181357cc2: add r10, rdi
    r10 = t295;

    // 0x181357cc5: xor r8, rdx
    r8 = t296;

    // 0x181357cc8: imul r8, rax
    r8 = t297;

    // 0x181357cd6: mov rdi, rsi
    rdi = v9644;

    // 0x181357cd9: mov r12, rsi
    r12 = v9644;

    // 0x181357cdc: xor rdi, rdx
    rdi = t298;

    // 0x181357cdf: imul rdi, rdx
    rdi = t299;

    // 0x181357ce3: mov rcx, rdi
    rcx = v9718;

    // 0x181357ce6: shr rcx, 0x3c
    rcx = t300;

    // 0x181357cea: mov rax, rdi
    rax = v9718;

    // 0x181357ced: shr rax, 0x20
    rax = t301;

    // 0x181357cf1: shr rax, cl
    rax = t302;

    // 0x181357cf4: xor rax, rdi
    rax = t303;

    // 0x181357cf7: imul rax, rdx
    rax = t304;

    // 0x181357cfb: xor r8, rax
    r8 = t305;

    // 0x181357d08: xor rdx, r8
    rdx = t306;

    // 0x181357d15: mov r8, rsi
    r8 = v9644;

    // 0x181357d18: xor r8, rdi
    r8 = t307;

    // 0x181357d1b: imul r8, rdi
    r8 = t308;

    // 0x181357d1f: mov rcx, r8
    rcx = v9785;

    // 0x181357d22: shr rcx, 0x3c
    rcx = t309;

    // 0x181357d26: mov r11, r8
    r11 = v9785;

    // 0x181357d29: shr r11, 0x20
    r11 = t310;

    // 0x181357d2d: shr r11, cl
    r11 = t311;

    // 0x181357d30: xor r11, r8
    r11 = t312;

    // 0x181357d33: imul r11, rdi
    r11 = t313;

    // 0x181357d37: xor r11, rax
    r11 = t314;

    // 0x181357d44: xor rcx, r11
    rcx = t315;

    // 0x181357d47: imul r10, rbx
    r10 = t316;

    // 0x181357d4b: mov rsi, r15
    rsi = v9372;

    // 0x181357d50: mov r15, qword ptr [rbp - 0x10]
    r15 = v7745;

    // 0x181357d57: lea r8, [r14 + r10]
    r8 = t317;

    // 0x181357d62: mov r13, r14
    r13 = v9640;

    // 0x181357d6c: mov rdi, r9
    rdi = v9181;

    // 0x181357d73: lea r14, [r9 + r8]
    r14 = t318;

    // 0x181357d81: sub r9, r14
    r9 = t319;

    // 0x181357d8c: imul r9, r8
    r9 = v9901;

    // 0x181357d90: or rcx, rdx
    rcx = t320;

    // 0x181357d93: sete dl
    rdx = t321;

    // 0x181357da0: mov r11, r12
    r11 = v9709;

    // 0x181357da3: xor r11, r8
    r11 = t322;

    // 0x181357da6: imul r11, r8
    r11 = t323;

    // 0x181357daa: mov rcx, r11
    rcx = v9946;

    // 0x181357dad: shr rcx, 0x3c
    rcx = t324;

    // 0x181357db1: mov rbx, r11
    rbx = v9946;

    // 0x181357db4: shr rbx, 0x20
    rbx = t325;

    // 0x181357db8: shr rbx, cl
    rbx = t326;

    // 0x181357dbb: and dl, r15b
    rdx = t327;

    // 0x181357dbe: xor rbx, r11
    rbx = t328;

    // 0x181357dc1: imul rbx, r8
    rbx = t329;

    // 0x181357dc5: xor rbx, rax
    rbx = t330;

    // 0x181357dd8: sete r8b
    r8 = t331;

    // 0x181357ddc: mov r15, r8
    r15 = v10017;

    // 0x181357de9: mov r11, r12
    r11 = v9709;

    // 0x181357dec: xor r11, r8
    r11 = t332;

    // 0x181357def: imul r11, r8
    r11 = t333;

    // 0x181357df3: mov rcx, r11
    rcx = v10032;

    // 0x181357df6: shr rcx, 0x3c
    rcx = t334;

    // 0x181357dfa: mov rbx, r11
    rbx = v10032;

    // 0x181357dfd: shr rbx, 0x20
    rbx = t335;

    // 0x181357e01: shr rbx, cl
    rbx = t336;

    // 0x181357e04: movzx ecx, dl
    rcx = t337;

    // 0x181357e07: and r15d, ecx
    r15 = t338;

    // 0x181357e0e: xor rbx, r11
    rbx = t339;

    // 0x181357e11: imul rbx, r8
    rbx = t340;

    // 0x181357e15: xor rbx, rax
    rbx = t341;

    // 0x181357e1c: mov rax, rbx
    rax = v10095;

    // 0x181357e1f: sub rax, rdi
    rax = t342;

    // 0x181357e22: sub rax, r13
    rax = t343;

    // 0x181357e25: sub rax, r10
    rax = t344;

    // 0x181357e28: sub rax, r9
    rax = t345;

    // 0x181357e35: add r13, rax
    r13 = t346;

    // 0x181357e38: imul r13, r15
    r13 = t347;

    // 0x181357e4c: mov rbx, rsi
    rbx = v9845;

    // 0x181357e53: lea rax, [r9 + r13]
    rax = t348;

    // 0x181357e5b: add r14, rax
    r14 = t349;

    // 0x181357e68: mov r11, r12
    r11 = v9709;

    // 0x181357e6b: xor r11, r8
    r11 = t350;

    // 0x181357e6e: imul r11, r8
    r11 = t351;

    // 0x181357e72: mov rcx, r11
    rcx = v10214;

    // 0x181357e75: shr rcx, 0x3c
    rcx = t352;

    // 0x181357e79: mov rdx, r11
    rdx = v10214;

    // 0x181357e7c: shr rdx, 0x20
    rdx = t353;

    // 0x181357e80: shr rdx, cl
    rdx = t354;

    // 0x181357e8d: sub rdi, r14
    rdi = t355;

    // 0x181357e90: xor rdx, r11
    rdx = t356;

    // 0x181357e93: imul rdx, r8
    rdx = t357;

    // 0x181357ea1: mov r14, r12
    r14 = v9709;

    // 0x181357ea4: xor r14, r11
    r14 = t358;

    // 0x181357ea7: imul r14, r11
    r14 = t359;

    // 0x181357eab: mov rcx, r14
    rcx = v10275;

    // 0x181357eae: shr rcx, 0x3c
    rcx = t360;

    // 0x181357eb2: mov r8, r14
    r8 = v10275;

    // 0x181357eb5: shr r8, 0x20
    r8 = t361;

    // 0x181357eb9: shr r8, cl
    r8 = t362;

    // 0x181357ebc: xor r8, r14
    r8 = t363;

    // 0x181357ebf: imul r8, r11
    r8 = t364;

    // 0x181357ec3: xor r8, rdx
    r8 = t365;

    // 0x181357ed0: mov r14, r12
    r14 = v9709;

    // 0x181357ed3: mov rax, r12
    rax = v9709;

    // 0x181357ed6: xor r14, r11
    r14 = t366;

    // 0x181357ed9: imul r14, r11
    r14 = t367;

    // 0x181357edd: mov rcx, r14
    rcx = v10335;

    // 0x181357ee0: shr rcx, 0x3c
    rcx = t368;

    // 0x181357ee4: mov r12, r14
    r12 = v10335;

    // 0x181357ee7: shr r12, 0x20
    r12 = t369;

    // 0x181357eeb: shr r12, cl
    r12 = t370;

    // 0x181357ef8: xor rcx, r8
    rcx = t371;

    // 0x181357efb: xor r12, r14
    r12 = t372;

    // 0x181357efe: imul r12, r11
    r12 = t373;

    // 0x181357f02: xor r12, rdx
    r12 = t374;

    // 0x181357f0f: xor r8, r12
    r8 = t375;

    // 0x181357f1c: imul rdi, r12
    rdi = v10245;

    // 0x181357f20: or r8, rcx
    r8 = t376;

    // 0x181357f23: sete r8b
    r8 = t377;

    // 0x181357f31: mov rsi, rax
    rsi = v10326;

    // 0x181357f34: xor rax, r11
    rax = t378;

    // 0x181357f37: imul rax, r11
    rax = t379;

    // 0x181357f3b: mov rcx, rax
    rcx = v10435;

    // 0x181357f3e: shr rcx, 0x3c
    rcx = t380;

    // 0x181357f42: mov r14, rax
    r14 = v10435;

    // 0x181357f45: shr r14, 0x20
    r14 = t381;

    // 0x181357f49: shr r14, cl
    r14 = t382;

    // 0x181357f4c: xor r14, rax
    r14 = t383;

    // 0x181357f4f: imul r14, r11
    r14 = t384;

    // 0x181357f53: and r15b, r8b
    r15 = t385;

    // 0x181357f56: xor r14, rdx
    r14 = t386;

    // 0x181357f69: sete r11b
    r11 = t387;

    // 0x181357f77: xor rsi, rax
    rsi = t388;

    // 0x181357f7a: imul rsi, rax
    rsi = t389;

    // 0x181357f7e: mov rcx, rsi
    rcx = v10517;

    // 0x181357f81: shr rcx, 0x3c
    rcx = t390;

    // 0x181357f85: mov r14, rsi
    r14 = v10517;

    // 0x181357f88: shr r14, 0x20
    r14 = t391;

    // 0x181357f8c: shr r14, cl
    r14 = t392;

    // 0x181357f8f: movzx ecx, r15b
    rcx = t393;

    // 0x181357f93: and r11d, ecx
    r11 = t394;

    // 0x181357f96: xor r14, rsi
    r14 = t395;

    // 0x181357f99: imul r14, rax
    r14 = t396;

    // 0x181357f9d: xor r14, rdx
    r14 = t397;

    // 0x181357fa0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9181;

    // 0x181357fa4: sub r14, rcx
    r14 = t398;

    // 0x181357fa7: sub r14, qword ptr [rbp - 0x88]
    r14 = t399;

    // 0x181357fae: sub r14, r10
    r14 = t400;

    // 0x181357fb1: sub r14, r9
    r14 = t401;

    // 0x181357fb4: sub r14, r13
    r14 = t402;

    // 0x181357fb7: sub r14, rdi
    r14 = t403;

    // 0x181357fc4: add rax, r14
    rax = t404;

    // 0x181357fc7: mov r10, qword ptr [rbp - 0x68]
    r10 = v7700;

    // 0x181357fcb: mov r9, rcx
    r9 = v10576;

    // 0x181357fce: add r9, r10
    r9 = t405;

    // 0x181357fd1: add r9, qword ptr [rbp - 0x90]
    r9 = t406;

    // 0x181357fd8: add r9, qword ptr [rbp - 0x80]
    r9 = t407;

    // 0x181357fdc: add r9, rdi
    r9 = t408;

    // 0x181357fdf: imul rax, r11
    rax = t409;

    // 0x181357fed: add r9, rcx
    r9 = t410;

    // 0x181357ff0: add r9, rax
    r9 = t411;

    // 0x181357ff3: mov rdi, r9
    rdi = v10686;

    // 0x181358007: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7878;

    // 0x18135800b: sub rax, rsi
    rax = t412;

    // 0x181358018: add rdx, rax
    rdx = t413;

    // 0x18135801b: mov rax, qword ptr [rbp - 8]
    rax = v9586;

    // 0x18135801f: or rax, qword ptr [rbp - 0x98]
    rax = t414;

    // 0x18135802a: imul rdx, rax
    rdx = t415;

    // 0x18135803b: mov r8, rbx
    r8 = v10178;

    // 0x18135803e: sub rax, rsi
    rax = t416;

    // 0x181358041: sub rax, rdx
    rax = t417;

    // 0x18135804e: add rcx, rax
    rcx = t418;

    // 0x181358051: mov rax, qword ptr [rbp - 0x10]
    rax = v10066;

    // 0x181358055: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9909;

    // 0x181358059: or rax, rbx
    rax = t419;

    // 0x18135805c: imul rcx, rax
    rcx = t420;

    // 0x181358060: add rcx, rdx
    rcx = t421;

    // 0x181358063: or r11, r12
    r11 = t422;

    // 0x181358066: add rsi, rcx
    rsi = t423;

    // 0x181358069: neg rcx
    rcx = t424;

    // 0x18135806c: imul rcx, r11
    rcx = t425;

    // 0x181358070: add rcx, rsi
    rcx = t426;

    // 0x181358084: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7891;

    // 0x181358088: sub rdx, rsi
    rdx = t427;

    // 0x181358095: add r14, rdx
    r14 = t428;

    // 0x18135809b: mov r15, r8
    r15 = v10769;

    // 0x1813580a7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9519;

    // 0x1813580ae: or rsi, qword ptr [rbp - 0xa8]
    rsi = t429;

    // 0x1813580bf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8327;

    // 0x1813580c6: mov rsi, qword ptr [rsi + r9]
    rsi = v8280;

    // 0x1813580ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7595;

    // 0x1813580d9: setne cl
    rcx = t430;

    // 0x1813580dc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8010;

    // 0x1813580e0: add rdi, qword ptr [rbp - 0xd8]
    rdi = t431;

    // 0x1813580e7: or cl, r8b
    rcx = t430;

    // 0x1813580ea: and cl, dl
    rcx = t432;

    // 0x1813580ec: movzx r13d, cl
    r13 = t433;

    // 0x1813580f0: or rax, r13
    rax = t434;

    // 0x1813580f3: imul rdi, rax
    rdi = t435;

    // 0x181358104: mov rcx, rax
    rcx = v11003;

    // 0x18135810b: mov rax, qword ptr [rbp - 0x78]
    rax = v7865;

    // 0x181358133: add rax, qword ptr [rbp - 0xb8]
    rax = t436;

    // 0x18135813a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9007;

    // 0x181358141: imul r15, rdx
    r15 = v11064;

    // 0x181358145: sub rax, r15
    rax = t437;

    // 0x181358152: add rsi, rax
    rsi = t438;

    // 0x181358155: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9094;

    // 0x18135815c: imul rsi, r12
    rsi = t439;

    // 0x181358160: or r12, rdx
    r12 = t440;

    // 0x181358173: imul rax, r12
    rax = t441;

    // 0x181358181: add r10, rax
    r10 = t442;

    // 0x181358184: imul r10, qword ptr [rbp - 8]
    r10 = t443;

    // 0x181358189: sub rax, r10
    rax = t444;

    // 0x181358196: add r9, rax
    r9 = t445;

    // 0x181358199: mov rcx, rbx
    rcx = v10799;

    // 0x18135819c: imul r9, rbx
    r9 = v11155;

    // 0x1813581a0: sub rax, r9
    rax = t446;

    // 0x1813581ad: lea rdx, [rax + r8]
    rdx = t447;

    // 0x1813581b1: add rdx, 0x61ec5
    rdx = t448;

    // 0x1813581b8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10066;

    // 0x1813581bc: imul rdx, rbx
    rdx = t449;

    // 0x1813581c4: sub rax, rdx
    rax = t450;

    // 0x1813581d1: add r8, rax
    r8 = t451;

    // 0x1813581d4: mov rax, qword ptr [rbp - 0xe8]
    rax = v8029;

    // 0x1813581db: mov rdx, rdi
    rdx = v10997;

    // 0x1813581de: sub rax, rdi
    rax = t452;

    // 0x1813581e1: imul rax, r11
    rax = t453;

    // 0x1813581e5: imul r8, r11
    r8 = t454;

    // 0x1813581e9: or r11, rcx
    r11 = t455;

    // 0x1813581ec: or r13, rbx
    r13 = t456;

    // 0x1813581ef: or r13, r11
    r13 = t457;

    // 0x181358200: imul r14, r13
    r14 = t458;

    // 0x181358204: add r11, r14
    r11 = t459;

    // 0x181358207: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7595;

    // 0x181358212: mov r11, rdx
    r11 = v11226;

    // 0x181358215: add r11, qword ptr [rbp - 0x70]
    r11 = t460;

    // 0x181358219: add r11, rax
    r11 = t461;

    // 0x18135822d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7717;

    // 0x181358234: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7919;

    // 0x181358238: mov rax, qword ptr [rbp - 0xe0]
    rax = v7715;

    // 0x18135823f: sub rdx, rax
    rdx = t462;

    // 0x181358242: sub rdx, r11
    rdx = t463;

    // 0x18135824f: add r14, rdx
    r14 = t464;

    // 0x181358252: imul r14, r13
    r14 = t465;

    // 0x181358266: add r13, r14
    r13 = t466;

    // 0x18135827d: mov rax, qword ptr [rbp - 0x40]
    rax = v10923;

    // 0x181358291: imul r14, r12
    r14 = t467;

    // 0x181358295: add r14, rax
    r14 = t468;

    // 0x1813582a2: sub r11, r14
    r11 = t469;

    // 0x1813582a5: mov rax, rbx
    rax = v11189;

    // 0x1813582a8: imul r11, rbx
    r11 = t470;

    // 0x1813582ac: add r11, r14
    r11 = t471;

    // 0x1813582b6: mov r11, qword ptr [rbp - 0x68]
    r11 = v7700;

    // 0x1813582ba: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11003;

    // 0x1813582c1: add r11, qword ptr [rbp - 0x28]
    r11 = t472;

    // 0x1813582c5: sub r11, r15
    r11 = t473;

    // 0x1813582c8: sub r11, rsi
    r11 = t474;

    // 0x1813582cb: mov rbx, r11
    rbx = v11515;

    // 0x1813582d8: add r11, rbx
    r11 = t475;

    // 0x1813582db: imul r11, rax
    r11 = t476;

    // 0x1813582e2: add r15, rsi
    r15 = t477;

    // 0x1813582ef: add rsi, r15
    rsi = t478;

    // 0x1813582f2: add rsi, r11
    rsi = t479;

    // 0x1813582fc: mov rax, qword ptr [rbp - 0x48]
    rax = v11035;

    // 0x181358300: add rax, qword ptr [rbp - 0xc8]
    rax = t480;

    // 0x181358318: imul rsi, r12
    rsi = t481;

    // 0x18135831c: add rsi, qword ptr [rbp - 0x78]
    rsi = t482;

    // 0x181358320: add rsi, r10
    rsi = t483;

    // 0x181358323: add rsi, r9
    rsi = t484;

    // 0x181358326: add rsi, qword ptr [rbp - 8]
    rsi = t485;

    // 0x18135832a: add rsi, r8
    rsi = t486;

    // 0x181358337: add rax, rsi
    rax = t487;

    // 0x18135833a: add rax, qword ptr [rbp - 0x18]
    rax = t488;

    // 0x18135833e: mov r12, rdi
    r12 = v11287;

    // 0x181358348: pop rbp
    rbp = v6773;

    // 0x1803d31ae: mov rsp, r12
    rsp = v11669;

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
    rcx = v10847;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11279;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11310;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11392;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d31be: ret
    rsp = 0x7fff001ff060;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t496;
    *(uint8_t*)0x7fff001fee7e = t497;
    *(uint8_t*)0x7fff001fee7d = t498;
    *(uint8_t*)0x7fff001fee7c = t499;
    *(uint8_t*)0x7fff001fee7b = t500;
    *(uint8_t*)0x7fff001fee7a = t501;
    *(uint8_t*)0x7fff001fee79 = t502;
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
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t510;
    *(uint8_t*)0x7fff001feebe = t511;
    *(uint8_t*)0x7fff001feebd = t512;
    *(uint8_t*)0x7fff001feebc = t513;
    *(uint8_t*)0x7fff001feebb = t514;
    *(uint8_t*)0x7fff001feeba = t515;
    *(uint8_t*)0x7fff001feeb9 = t516;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t517;
    *(uint8_t*)0x7fff001feec6 = t518;
    *(uint8_t*)0x7fff001feec5 = t519;
    *(uint8_t*)0x7fff001feec4 = t520;
    *(uint8_t*)0x7fff001feec3 = t521;
    *(uint8_t*)0x7fff001feec2 = t522;
    *(uint8_t*)0x7fff001feec1 = t523;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t524;
    *(uint8_t*)0x7fff001feee6 = t525;
    *(uint8_t*)0x7fff001feee5 = t526;
    *(uint8_t*)0x7fff001feee4 = t527;
    *(uint8_t*)0x7fff001feee3 = t528;
    *(uint8_t*)0x7fff001feee2 = t529;
    *(uint8_t*)0x7fff001feee1 = t530;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t531;
    *(uint8_t*)0x7fff001feefe = t532;
    *(uint8_t*)0x7fff001feefd = t533;
    *(uint8_t*)0x7fff001feefc = t534;
    *(uint8_t*)0x7fff001feefb = t535;
    *(uint8_t*)0x7fff001feefa = t536;
    *(uint8_t*)0x7fff001feef9 = t537;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t538;
    *(uint8_t*)0x7fff001fef0e = t539;
    *(uint8_t*)0x7fff001fef0d = t540;
    *(uint8_t*)0x7fff001fef0c = t541;
    *(uint8_t*)0x7fff001fef0b = t542;
    *(uint8_t*)0x7fff001fef0a = t543;
    *(uint8_t*)0x7fff001fef09 = t544;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t559;
    *(uint8_t*)0x7fff001fef7e = t560;
    *(uint8_t*)0x7fff001fef7d = t561;
    *(uint8_t*)0x7fff001fef7c = t562;
    *(uint8_t*)0x7fff001fef7b = t563;
    *(uint8_t*)0x7fff001fef7a = t564;
    *(uint8_t*)0x7fff001fef79 = t565;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d6c2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005859e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800585ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800585c1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181357623: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181357632: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x181357664: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2cf88372607ca40;

    // 0x18135766a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x18135767a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe284412db594f4dc;

    // 0x181357681: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x18135768f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe284412db594f4db;

    // 0x1813576cc: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2970;

    // 0x1813576d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x1813576e1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t580;
    *(uint8_t*)0x7fff001fedf6 = t581;
    *(uint8_t*)0x7fff001fedf5 = t582;
    *(uint8_t*)0x7fff001fedf4 = t583;
    *(uint8_t*)0x7fff001fedf3 = t584;
    *(uint8_t*)0x7fff001fedf2 = t585;
    *(uint8_t*)0x7fff001fedf1 = t586;
    *(uint64_t*)0x7fff001fedf0 = v2996;

    // 0x1813576ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t587;
    *(uint8_t*)0x7fff001fee16 = t588;
    *(uint8_t*)0x7fff001fee15 = t589;
    *(uint8_t*)0x7fff001fee14 = t590;
    *(uint8_t*)0x7fff001fee13 = t591;
    *(uint8_t*)0x7fff001fee12 = t592;
    *(uint8_t*)0x7fff001fee11 = t593;
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x181357701: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3024;

    // 0x181357717: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed47 = t594;
    *(uint8_t*)0x7fff001fed46 = t595;
    *(uint8_t*)0x7fff001fed45 = t596;
    *(uint8_t*)0x7fff001fed44 = t597;
    *(uint8_t*)0x7fff001fed43 = t598;
    *(uint8_t*)0x7fff001fed42 = t599;
    *(uint8_t*)0x7fff001fed41 = t600;
    *(uint64_t*)0x7fff001fed40 = v3022;

    // 0x181357759: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x181357760: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3115;

    // 0x181357767: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x11;
    *(uint8_t*)0x7fff001fed4e = 0x82;
    *(uint8_t*)0x7fff001fed4d = 0xf5;
    *(uint8_t*)0x7fff001fed4c = 0xbe;
    *(uint8_t*)0x7fff001fed4b = 0xe7;
    *(uint8_t*)0x7fff001fed4a = 0x64;
    *(uint8_t*)0x7fff001fed49 = 0x1c;
    *(uint64_t*)0x7fff001fed48 = v3134;

    // 0x181357774: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x181357788: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3176;

    // 0x181357798: cmp r14, r8
    *(bytes<0>*)<sym> = 0xec6789413556c79e;

    // 0x1813577b8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t594;
    *(uint8_t*)0x7fff001fed5e = t595;
    *(uint8_t*)0x7fff001fed5d = t596;
    *(uint8_t*)0x7fff001fed5c = t597;
    *(uint8_t*)0x7fff001fed5b = t598;
    *(uint8_t*)0x7fff001fed5a = t599;
    *(uint8_t*)0x7fff001fed59 = t600;
    *(uint64_t*)0x7fff001fed58 = v3022;

    // 0x1813577e7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t601;
    *(uint8_t*)0x7fff001fee0e = t602;
    *(uint8_t*)0x7fff001fee0d = t603;
    *(uint8_t*)0x7fff001fee0c = t604;
    *(uint8_t*)0x7fff001fee0b = t605;
    *(uint8_t*)0x7fff001fee0a = t606;
    *(uint8_t*)0x7fff001fee09 = t607;
    *(uint64_t*)0x7fff001fee08 = v3306;

    // 0x1813577f8: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x18135784a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5e;
    *(uint8_t*)0x7fff001fed66 = 0xc5;
    *(uint8_t*)0x7fff001fed65 = 0x12;
    *(uint8_t*)0x7fff001fed64 = 0xb;
    *(uint8_t*)0x7fff001fed63 = 0xed;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v3432;

    // 0x1813578cb: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18135797f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5cc21caaa73eb43d;

    // 0x181357a86: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3856;

    // 0x181357a94: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4111;

    // 0x181357ad3: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001fed47 = 0x27;
    *(uint8_t*)0x7fff001fed46 = 0xba;
    *(uint8_t*)0x7fff001fed45 = 0x82;
    *(uint8_t*)0x7fff001fed44 = 0x90;
    *(uint8_t*)0x7fff001fed43 = 0x62;
    *(uint8_t*)0x7fff001fed42 = 0x8;
    *(uint8_t*)0x7fff001fed41 = 0x91;
    *(uint64_t*)0x7fff001fed40 = v4184;

    // 0x181357ada: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4197;

    // 0x181357aeb: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t608;
    *(uint8_t*)0x7fff001fed7e = t609;
    *(uint8_t*)0x7fff001fed7d = t610;
    *(uint8_t*)0x7fff001fed7c = t611;
    *(uint8_t*)0x7fff001fed7b = t612;
    *(uint8_t*)0x7fff001fed7a = t613;
    *(uint8_t*)0x7fff001fed79 = t614;
    *(uint64_t*)0x7fff001fed78 = v4226;

    // 0x181357bd7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4496;

    // 0x181357be8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t615;
    *(uint8_t*)0x7fff001fed8e = t616;
    *(uint8_t*)0x7fff001fed8d = t617;
    *(uint8_t*)0x7fff001fed8c = t618;
    *(uint8_t*)0x7fff001fed8b = t619;
    *(uint8_t*)0x7fff001fed8a = t620;
    *(uint8_t*)0x7fff001fed89 = t621;
    *(uint64_t*)0x7fff001fed88 = v4515;

    // 0x181357c1b: mov qword ptr [r13 + rcx], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3385;

    // 0x181357c3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t622;
    *(uint8_t*)0x7fff001fed96 = t623;
    *(uint8_t*)0x7fff001fed95 = t624;
    *(uint8_t*)0x7fff001fed94 = t625;
    *(uint8_t*)0x7fff001fed93 = t626;
    *(uint8_t*)0x7fff001fed92 = t627;
    *(uint8_t*)0x7fff001fed91 = t628;
    *(uint64_t*)0x7fff001fed90 = v4622;

    // 0x181357c78: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4686;

    // 0x181357d5b: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4958;

    // 0x181357d65: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4740;

    // 0x181357d6f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4284;

    // 0x181357d88: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x181357dd5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbb83b33a9ad2d94e;

    // 0x181357e0a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5163;

    // 0x181357e18: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5192;

    // 0x181357e49: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3635eba38feff9b8;

    // 0x181357e57: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5279;

    // 0x181357f66: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1eb64eb527c16e80;

    // 0x181357ff6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5780;

    // 0x181358026: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5832;

    // 0x181358080: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5951;

    // 0x1813580ca: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6017;

    // 0x1813580d2: mov qword ptr [rsi], rdi
    *(uint64_t*)0x7fff001fee40 = v5788;

    // 0x1813580d5: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t629;
    *(uint8_t*)0x7fff001feebe = t630;
    *(uint8_t*)0x7fff001feebd = t631;
    *(uint8_t*)0x7fff001feebc = t632;
    *(uint8_t*)0x7fff001feebb = t633;
    *(uint8_t*)0x7fff001feeba = t634;
    *(uint8_t*)0x7fff001feeb9 = t635;
    *(uint64_t*)0x7fff001feeb8 = v5941;

    // 0x1813580ec: movzx r13d, cl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x181358107: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6097;

    // 0x18135811f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6129;

    // 0x1813581c0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6285;

    // 0x18135820b: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v6373;

    // 0x18135821c: mov qword ptr [rdi + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t645;
    *(uint8_t*)0x7fff001fef66 = t646;
    *(uint8_t*)0x7fff001fef65 = t647;
    *(uint8_t*)0x7fff001fef64 = t648;
    *(uint8_t*)0x7fff001fef63 = t649;
    *(uint8_t*)0x7fff001fef62 = t650;
    *(uint8_t*)0x7fff001fef61 = t651;
    *(uint64_t*)0x7fff001fef60 = v6404;

    // 0x181358269: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t652;
    *(uint8_t*)0x7fff001fefb6 = t653;
    *(uint8_t*)0x7fff001fefb5 = t654;
    *(uint8_t*)0x7fff001fefb4 = t655;
    *(uint8_t*)0x7fff001fefb3 = t656;
    *(uint8_t*)0x7fff001fefb2 = t657;
    *(uint8_t*)0x7fff001fefb1 = t658;
    *(uint64_t*)0x7fff001fefb0 = v6486;

    // 0x1813582af: mov qword ptr [rdi + 0x198], r11
    *(uint64_t*)0x7fff001fefd8 = v6562;

    // 0x1813582f5: mov qword ptr [rdi + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6659;

    // 0x181358307: mov qword ptr [rdi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6680;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v6777;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2633;
    *(uint8_t*)0x7fff001ff016 = v2634;
    *(uint8_t*)0x7fff001ff015 = v2635;
    *(uint8_t*)0x7fff001ff014 = v2636;
    *(uint8_t*)0x7fff001ff013 = v2637;
    *(uint8_t*)0x7fff001ff012 = v2638;
    *(uint8_t*)0x7fff001ff011 = v2639;
    *(uint8_t*)0x7fff001ff010 = v2640;
    *(uint8_t*)0x7fff001ff00f = v6495;
    *(uint8_t*)0x7fff001ff00e = v6496;
    *(uint8_t*)0x7fff001ff00d = v6497;
    *(uint8_t*)0x7fff001ff00c = v6498;
    *(uint8_t*)0x7fff001ff00b = v6499;
    *(uint8_t*)0x7fff001ff00a = v6500;
    *(uint8_t*)0x7fff001ff009 = v6501;
    *(uint128_t*)0x7fff001ff008 = v6863;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t660;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2554;
    *(uint8_t*)0x7fff001fefd6 = v2555;
    *(uint8_t*)0x7fff001fefd5 = v2556;
    *(uint8_t*)0x7fff001fefd4 = v2557;
    *(uint8_t*)0x7fff001fefd3 = v2558;
    *(uint8_t*)0x7fff001fefd2 = v2559;
    *(uint8_t*)0x7fff001fefd1 = v2560;
    *(uint8_t*)0x7fff001fefcf = v2535;
    *(uint8_t*)0x7fff001fefce = v2536;
    *(uint8_t*)0x7fff001fefcd = v2537;
    *(uint8_t*)0x7fff001fefcc = v2538;
    *(uint8_t*)0x7fff001fefcb = v2539;
    *(uint8_t*)0x7fff001fefca = v2540;
    *(uint8_t*)0x7fff001fefc9 = v2541;
    *(uint128_t*)0x7fff001fefc8 = v6984;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t661;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2543;
    *(uint8_t*)0x7fff001fefc6 = v2544;
    *(uint8_t*)0x7fff001fefc5 = v2545;
    *(uint8_t*)0x7fff001fefc4 = v2546;
    *(uint8_t*)0x7fff001fefc3 = v2547;
    *(uint8_t*)0x7fff001fefc2 = v2548;
    *(uint8_t*)0x7fff001fefc1 = v2549;
    *(uint8_t*)0x7fff001fefbf = v6413;
    *(uint8_t*)0x7fff001fefbe = v6414;
    *(uint8_t*)0x7fff001fefbd = v6415;
    *(uint8_t*)0x7fff001fefbc = v6416;
    *(uint8_t*)0x7fff001fefbb = v6417;
    *(uint8_t*)0x7fff001fefba = v6418;
    *(uint8_t*)0x7fff001fefb9 = v6419;
    *(uint128_t*)0x7fff001fefb8 = v7015;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2475;
    *(uint8_t*)0x7fff001fef96 = v2476;
    *(uint8_t*)0x7fff001fef95 = v2477;
    *(uint8_t*)0x7fff001fef94 = v2478;
    *(uint8_t*)0x7fff001fef93 = v2479;
    *(uint8_t*)0x7fff001fef92 = v2480;
    *(uint8_t*)0x7fff001fef91 = v2481;
    *(uint8_t*)0x7fff001fef8f = v2464;
    *(uint8_t*)0x7fff001fef8e = v2465;
    *(uint8_t*)0x7fff001fef8d = v2466;
    *(uint8_t*)0x7fff001fef8c = v2467;
    *(uint8_t*)0x7fff001fef8b = v2468;
    *(uint8_t*)0x7fff001fef8a = v2469;
    *(uint8_t*)0x7fff001fef89 = v2470;
    *(uint128_t*)0x7fff001fef88 = v7106;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t663;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2415;
    *(uint8_t*)0x7fff001fef66 = v2416;
    *(uint8_t*)0x7fff001fef65 = v2417;
    *(uint8_t*)0x7fff001fef64 = v2418;
    *(uint8_t*)0x7fff001fef63 = v2419;
    *(uint8_t*)0x7fff001fef62 = v2420;
    *(uint8_t*)0x7fff001fef61 = v2421;
    *(uint8_t*)0x7fff001fef5f = v2401;
    *(uint8_t*)0x7fff001fef5e = v2402;
    *(uint8_t*)0x7fff001fef5d = v2403;
    *(uint8_t*)0x7fff001fef5c = v2404;
    *(uint8_t*)0x7fff001fef5b = v2405;
    *(uint8_t*)0x7fff001fef5a = v2406;
    *(uint8_t*)0x7fff001fef59 = v2407;
    *(uint128_t*)0x7fff001fef58 = v7197;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2376;
    *(uint8_t*)0x7fff001fef56 = v2377;
    *(uint8_t*)0x7fff001fef55 = v2378;
    *(uint8_t*)0x7fff001fef54 = v2379;
    *(uint8_t*)0x7fff001fef53 = v2380;
    *(uint8_t*)0x7fff001fef52 = v2381;
    *(uint8_t*)0x7fff001fef51 = v2382;
    *(uint8_t*)0x7fff001fef4f = v2357;
    *(uint8_t*)0x7fff001fef4e = v2358;
    *(uint8_t*)0x7fff001fef4d = v2359;
    *(uint8_t*)0x7fff001fef4c = v2360;
    *(uint8_t*)0x7fff001fef4b = v2361;
    *(uint8_t*)0x7fff001fef4a = v2362;
    *(uint8_t*)0x7fff001fef49 = v2363;
    *(uint128_t*)0x7fff001fef48 = v7228;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2365;
    *(uint8_t*)0x7fff001fef46 = v2366;
    *(uint8_t*)0x7fff001fef45 = v2367;
    *(uint8_t*)0x7fff001fef44 = v2368;
    *(uint8_t*)0x7fff001fef43 = v2369;
    *(uint8_t*)0x7fff001fef42 = v2370;
    *(uint8_t*)0x7fff001fef41 = v2371;
    *(uint8_t*)0x7fff001fef3f = v2346;
    *(uint8_t*)0x7fff001fef3e = v2347;
    *(uint8_t*)0x7fff001fef3d = v2348;
    *(uint8_t*)0x7fff001fef3c = v2349;
    *(uint8_t*)0x7fff001fef3b = v2350;
    *(uint8_t*)0x7fff001fef3a = v2351;
    *(uint8_t*)0x7fff001fef39 = v2352;
    *(uint128_t*)0x7fff001fef38 = v7259;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2316;
    *(uint8_t*)0x7fff001fef26 = v2317;
    *(uint8_t*)0x7fff001fef25 = v2318;
    *(uint8_t*)0x7fff001fef24 = v2319;
    *(uint8_t*)0x7fff001fef23 = v2320;
    *(uint8_t*)0x7fff001fef22 = v2321;
    *(uint8_t*)0x7fff001fef21 = v2322;
    *(uint8_t*)0x7fff001fef1f = v6384;
    *(uint8_t*)0x7fff001fef1e = v6385;
    *(uint8_t*)0x7fff001fef1d = v6386;
    *(uint8_t*)0x7fff001fef1c = v6387;
    *(uint8_t*)0x7fff001fef1b = v6388;
    *(uint8_t*)0x7fff001fef1a = v6389;
    *(uint8_t*)0x7fff001fef19 = v6390;
    *(uint128_t*)0x7fff001fef18 = v7320;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v6044;
    *(uint8_t*)0x7fff001fef16 = v6045;
    *(uint8_t*)0x7fff001fef15 = v6046;
    *(uint8_t*)0x7fff001fef14 = v6047;
    *(uint8_t*)0x7fff001fef13 = v6048;
    *(uint8_t*)0x7fff001fef12 = v6049;
    *(uint8_t*)0x7fff001fef11 = v6050;
    *(uint8_t*)0x7fff001fef0f = v2275;
    *(uint8_t*)0x7fff001fef0e = v2276;
    *(uint8_t*)0x7fff001fef0d = v2277;
    *(uint8_t*)0x7fff001fef0c = v2278;
    *(uint8_t*)0x7fff001fef0b = v2279;
    *(uint8_t*)0x7fff001fef0a = v2280;
    *(uint8_t*)0x7fff001fef09 = v2281;
    *(uint128_t*)0x7fff001fef08 = v7351;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint128_t*)0x7fff001feee8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2165;
    *(uint8_t*)0x7fff001feed6 = v2166;
    *(uint8_t*)0x7fff001feed5 = v2167;
    *(uint8_t*)0x7fff001feed4 = v2168;
    *(uint8_t*)0x7fff001feed3 = v2169;
    *(uint8_t*)0x7fff001feed2 = v2170;
    *(uint8_t*)0x7fff001feed1 = v2171;
    *(uint8_t*)0x7fff001feecf = v2146;
    *(uint8_t*)0x7fff001feece = v2147;
    *(uint8_t*)0x7fff001feecd = v2148;
    *(uint8_t*)0x7fff001feecc = v2149;
    *(uint8_t*)0x7fff001feecb = v2150;
    *(uint8_t*)0x7fff001feeca = v2151;
    *(uint8_t*)0x7fff001feec9 = v2152;
    *(uint128_t*)0x7fff001feec8 = v7472;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;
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
    *(uint128_t*)0x7fff001feea8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001feea0 = v2082;
    *(uint8_t*)0x7fff001fee9f = v6033;
    *(uint8_t*)0x7fff001fee9e = v6034;
    *(uint8_t*)0x7fff001fee9d = v6035;
    *(uint8_t*)0x7fff001fee9c = v6036;
    *(uint8_t*)0x7fff001fee9b = v6037;
    *(uint8_t*)0x7fff001fee9a = v6038;
    *(uint8_t*)0x7fff001fee99 = v6039;
    *(uint128_t*)0x7fff001fee98 = v7563;

    // 0x18152f36d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v7618;

    // 0x18152f37e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v7639;

    // 0x181357623: push rbp
    *(uint8_t*)0x7fff001fee87 = t670;
    *(uint8_t*)0x7fff001fee86 = t671;
    *(uint8_t*)0x7fff001fee85 = t672;
    *(uint8_t*)0x7fff001fee84 = t673;
    *(uint8_t*)0x7fff001fee83 = t674;
    *(uint8_t*)0x7fff001fee82 = t675;
    *(uint8_t*)0x7fff001fee81 = t676;
    *(uint64_t*)0x7fff001fee80 = v6773;

    // 0x181357632: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee1f = 0x23;
    *(uint8_t*)0x7fff001fee1e = 0xe1;
    *(uint8_t*)0x7fff001fee1d = 0x7e;
    *(uint8_t*)0x7fff001fee1c = 0x81;
    *(uint8_t*)0x7fff001fee1b = 0x8c;
    *(uint8_t*)0x7fff001fee1a = 0x5f;
    *(uint8_t*)0x7fff001fee19 = 0x35;
    *(uint64_t*)0x7fff001fee18 = v7700;

    // 0x181357664: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x77a84ae9cb614d90;

    // 0x18135766a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee70 = v7745;

    // 0x18135767a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb75d03e05aee782c;

    // 0x181357681: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee78 = v7775;

    // 0x18135768f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb75d03e05aee782b;

    // 0x1813576cc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v7865;

    // 0x1813576d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t677;
    *(uint8_t*)0x7fff001fee56 = t678;
    *(uint8_t*)0x7fff001fee55 = t679;
    *(uint8_t*)0x7fff001fee54 = t680;
    *(uint8_t*)0x7fff001fee53 = t681;
    *(uint8_t*)0x7fff001fee52 = t682;
    *(uint8_t*)0x7fff001fee51 = t683;
    *(uint64_t*)0x7fff001fee50 = v7878;

    // 0x1813576e1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v7891;

    // 0x1813576ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t691;
    *(uint8_t*)0x7fff001fee66 = t692;
    *(uint8_t*)0x7fff001fee65 = t693;
    *(uint8_t*)0x7fff001fee64 = t694;
    *(uint8_t*)0x7fff001fee63 = t695;
    *(uint8_t*)0x7fff001fee62 = t696;
    *(uint8_t*)0x7fff001fee61 = t697;
    *(uint64_t*)0x7fff001fee60 = v7904;

    // 0x181357701: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee37 = t698;
    *(uint8_t*)0x7fff001fee36 = t699;
    *(uint8_t*)0x7fff001fee35 = t700;
    *(uint8_t*)0x7fff001fee34 = t701;
    *(uint8_t*)0x7fff001fee33 = t702;
    *(uint8_t*)0x7fff001fee32 = t703;
    *(uint8_t*)0x7fff001fee31 = t704;
    *(uint64_t*)0x7fff001fee30 = v7919;

    // 0x181357717: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed97 = t705;
    *(uint8_t*)0x7fff001fed96 = t706;
    *(uint8_t*)0x7fff001fed95 = t707;
    *(uint8_t*)0x7fff001fed94 = t708;
    *(uint8_t*)0x7fff001fed93 = t709;
    *(uint8_t*)0x7fff001fed92 = t710;
    *(uint8_t*)0x7fff001fed91 = t711;
    *(uint64_t*)0x7fff001fed90 = v7917;

    // 0x181357759: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee68 = v7991;

    // 0x181357760: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fee48 = v8010;

    // 0x181357767: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed9f = 0x82;
    *(uint8_t*)0x7fff001fed9e = 0x5a;
    *(uint8_t*)0x7fff001fed9d = 0x43;
    *(uint8_t*)0x7fff001fed9c = 0x45;
    *(uint8_t*)0x7fff001fed9b = 0x8d;
    *(uint8_t*)0x7fff001fed9a = 0xfe;
    *(uint8_t*)0x7fff001fed99 = 0x54;
    *(uint64_t*)0x7fff001fed98 = v8029;

    // 0x181357774: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7715;

    // 0x181357788: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee17 = 0x7d;
    *(uint8_t*)0x7fff001fee16 = 0xa5;
    *(uint8_t*)0x7fff001fee15 = 0xbc;
    *(uint8_t*)0x7fff001fee14 = 0xba;
    *(uint8_t*)0x7fff001fee13 = 0x72;
    *(uint8_t*)0x7fff001fee12 = 0x1;
    *(uint8_t*)0x7fff001fee11 = 0xab;
    *(uint64_t*)0x7fff001fee10 = v8071;

    // 0x181357798: cmp r14, r8
    *(bytes<0>*)<sym> = 0xc1404bf3dab04aee;

    // 0x1813577b8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedaf = t705;
    *(uint8_t*)0x7fff001fedae = t706;
    *(uint8_t*)0x7fff001fedad = t707;
    *(uint8_t*)0x7fff001fedac = t708;
    *(uint8_t*)0x7fff001fedab = t709;
    *(uint8_t*)0x7fff001fedaa = t710;
    *(uint8_t*)0x7fff001feda9 = t711;
    *(uint64_t*)0x7fff001feda8 = v7917;

    // 0x1813577e7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee5f = t712;
    *(uint8_t*)0x7fff001fee5e = t713;
    *(uint8_t*)0x7fff001fee5d = t714;
    *(uint8_t*)0x7fff001fee5c = t715;
    *(uint8_t*)0x7fff001fee5b = t716;
    *(uint8_t*)0x7fff001fee5a = t717;
    *(uint8_t*)0x7fff001fee59 = t718;
    *(uint64_t*)0x7fff001fee58 = v8201;

    // 0x1813577f8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee2f = 0xe0;
    *(uint8_t*)0x7fff001fee2e = 0xc3;
    *(uint8_t*)0x7fff001fee2d = 0x55;
    *(uint8_t*)0x7fff001fee2c = 0x4;
    *(uint8_t*)0x7fff001fee2b = 0x5d;
    *(uint8_t*)0x7fff001fee2a = 0x4f;
    *(uint8_t*)0x7fff001fee29 = 0x44;
    *(uint64_t*)0x7fff001fee28 = v7717;

    // 0x18135784a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fedb7 = 0x5e;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0x12;
    *(uint8_t*)0x7fff001fedb4 = 0xb;
    *(uint8_t*)0x7fff001fedb3 = 0xed;
    *(uint8_t*)0x7fff001fedb2 = 0xb5;
    *(uint8_t*)0x7fff001fedb1 = 0xc9;
    *(uint64_t*)0x7fff001fedb0 = v8327;

    // 0x1813578cb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v7595;

    // 0x18135797f: cmp r12, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x18135798a: and eax, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x181357a86: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fedbf = t721;
    *(uint8_t*)0x7fff001fedbe = t722;
    *(uint8_t*)0x7fff001fedbd = t723;
    *(uint8_t*)0x7fff001fedbc = t724;
    *(uint8_t*)0x7fff001fedbb = t725;
    *(uint8_t*)0x7fff001fedba = t726;
    *(uint8_t*)0x7fff001fedb9 = t727;
    *(uint64_t*)0x7fff001fedb8 = v8752;

    // 0x181357a94: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9007;

    // 0x181357ad3: mov qword ptr [rsi + rcx], r14
    *(uint64_t*)0x7fff001fed90 = v9080;

    // 0x181357ad7: and r10d, edi
    *(bytes<0>*)<sym> = t728;

    // 0x181357ada: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fedd7 = t729;
    *(uint8_t*)0x7fff001fedd6 = t730;
    *(uint8_t*)0x7fff001fedd5 = t731;
    *(uint8_t*)0x7fff001fedd4 = t732;
    *(uint8_t*)0x7fff001fedd3 = t733;
    *(uint8_t*)0x7fff001fedd2 = t734;
    *(uint8_t*)0x7fff001fedd1 = t735;
    *(uint64_t*)0x7fff001fedd0 = v9094;

    // 0x181357aeb: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fedcf = t736;
    *(uint8_t*)0x7fff001fedce = t737;
    *(uint8_t*)0x7fff001fedcd = t738;
    *(uint8_t*)0x7fff001fedcc = t739;
    *(uint8_t*)0x7fff001fedcb = t740;
    *(uint8_t*)0x7fff001fedca = t741;
    *(uint8_t*)0x7fff001fedc9 = t742;
    *(uint64_t*)0x7fff001fedc8 = v9123;

    // 0x181357bd7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9393;

    // 0x181357be8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001feddf = t743;
    *(uint8_t*)0x7fff001fedde = t744;
    *(uint8_t*)0x7fff001feddd = t745;
    *(uint8_t*)0x7fff001feddc = t746;
    *(uint8_t*)0x7fff001feddb = t747;
    *(uint8_t*)0x7fff001fedda = t748;
    *(uint8_t*)0x7fff001fedd9 = t749;
    *(uint64_t*)0x7fff001fedd8 = v9412;

    // 0x181357c1b: mov qword ptr [r13 + rcx], r11
    *(uint8_t*)0x7fff001fed97 = 0x7d;
    *(uint8_t*)0x7fff001fed96 = 0xa5;
    *(uint8_t*)0x7fff001fed95 = 0xbc;
    *(uint8_t*)0x7fff001fed94 = 0xba;
    *(uint8_t*)0x7fff001fed93 = 0x72;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v8280;

    // 0x181357c3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fede7 = t750;
    *(uint8_t*)0x7fff001fede6 = t751;
    *(uint8_t*)0x7fff001fede5 = t752;
    *(uint8_t*)0x7fff001fede4 = t753;
    *(uint8_t*)0x7fff001fede3 = t754;
    *(uint8_t*)0x7fff001fede2 = t755;
    *(uint8_t*)0x7fff001fede1 = t756;
    *(uint64_t*)0x7fff001fede0 = v9519;

    // 0x181357c6f: movzx ecx, dl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x181357c72: and r10d, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x181357c78: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee7f = t760;
    *(uint8_t*)0x7fff001fee7e = t761;
    *(uint8_t*)0x7fff001fee7d = t762;
    *(uint8_t*)0x7fff001fee7c = t763;
    *(uint8_t*)0x7fff001fee7b = t764;
    *(uint8_t*)0x7fff001fee7a = t765;
    *(uint8_t*)0x7fff001fee79 = t766;
    *(uint64_t*)0x7fff001fee78 = v9586;

    // 0x181357d5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = t767;
    *(uint8_t*)0x7fff001fedf6 = t768;
    *(uint8_t*)0x7fff001fedf5 = t769;
    *(uint8_t*)0x7fff001fedf4 = t770;
    *(uint8_t*)0x7fff001fedf3 = t771;
    *(uint8_t*)0x7fff001fedf2 = t772;
    *(uint8_t*)0x7fff001fedf1 = t773;
    *(uint64_t*)0x7fff001fedf0 = v9858;

    // 0x181357d65: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedff = t774;
    *(uint8_t*)0x7fff001fedfe = t775;
    *(uint8_t*)0x7fff001fedfd = t776;
    *(uint8_t*)0x7fff001fedfc = t777;
    *(uint8_t*)0x7fff001fedfb = t778;
    *(uint8_t*)0x7fff001fedfa = t779;
    *(uint8_t*)0x7fff001fedf9 = t780;
    *(uint64_t*)0x7fff001fedf8 = v9640;

    // 0x181357d6f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee6f = t781;
    *(uint8_t*)0x7fff001fee6e = t782;
    *(uint8_t*)0x7fff001fee6d = t783;
    *(uint8_t*)0x7fff001fee6c = t784;
    *(uint8_t*)0x7fff001fee6b = t785;
    *(uint8_t*)0x7fff001fee6a = t786;
    *(uint8_t*)0x7fff001fee69 = t787;
    *(uint64_t*)0x7fff001fee68 = v9181;

    // 0x181357d88: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9909;

    // 0x181357dd5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t788;

    // 0x181357e04: movzx ecx, dl
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x181357e07: and r15d, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x181357e0a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v10066;

    // 0x181357e18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee5f = t799;
    *(uint8_t*)0x7fff001fee5e = t800;
    *(uint8_t*)0x7fff001fee5d = t801;
    *(uint8_t*)0x7fff001fee5c = t802;
    *(uint8_t*)0x7fff001fee5b = t803;
    *(uint8_t*)0x7fff001fee5a = t804;
    *(uint8_t*)0x7fff001fee59 = t805;
    *(uint64_t*)0x7fff001fee58 = v10095;

    // 0x181357e49: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb0eae5635497d08;

    // 0x181357e57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t806;
    *(uint8_t*)0x7fff001fee06 = t807;
    *(uint8_t*)0x7fff001fee05 = t808;
    *(uint8_t*)0x7fff001fee04 = t809;
    *(uint8_t*)0x7fff001fee03 = t810;
    *(uint8_t*)0x7fff001fee02 = t811;
    *(uint8_t*)0x7fff001fee01 = t812;
    *(uint64_t*)0x7fff001fee00 = v10182;

    // 0x181357f66: cmp r14, rax
    *(bytes<0>*)<sym> = t813;

    // 0x181357f8f: movzx ecx, r15b
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x181357f93: and r11d, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x181357ff6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee6f = t817;
    *(uint8_t*)0x7fff001fee6e = t818;
    *(uint8_t*)0x7fff001fee6d = t819;
    *(uint8_t*)0x7fff001fee6c = t820;
    *(uint8_t*)0x7fff001fee6b = t821;
    *(uint8_t*)0x7fff001fee6a = t822;
    *(uint8_t*)0x7fff001fee69 = t823;
    *(uint64_t*)0x7fff001fee68 = v10686;

    // 0x181358026: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee7f = t824;
    *(uint8_t*)0x7fff001fee7e = t825;
    *(uint8_t*)0x7fff001fee7d = t826;
    *(uint8_t*)0x7fff001fee7c = t827;
    *(uint8_t*)0x7fff001fee7b = t828;
    *(uint8_t*)0x7fff001fee7a = t829;
    *(uint8_t*)0x7fff001fee79 = t830;
    *(uint64_t*)0x7fff001fee78 = v10738;

    // 0x181358080: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee57 = 0x84;
    *(uint8_t*)0x7fff001fee56 = 0x55;
    *(uint8_t*)0x7fff001fee55 = 0x47;
    *(uint8_t*)0x7fff001fee54 = 0x2b;
    *(uint8_t*)0x7fff001fee53 = 0x89;
    *(uint8_t*)0x7fff001fee52 = 0x77;
    *(uint8_t*)0x7fff001fee51 = 0x2c;
    *(uint64_t*)0x7fff001fee50 = v10857;

    // 0x1813580ca: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee47 = 0x7d;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0x72;
    *(uint8_t*)0x7fff001fee42 = 0x1;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v10923;

    // 0x1813580d2: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee9f = t831;
    *(uint8_t*)0x7fff001fee9e = t832;
    *(uint8_t*)0x7fff001fee9d = t833;
    *(uint8_t*)0x7fff001fee9c = t834;
    *(uint8_t*)0x7fff001fee9b = t835;
    *(uint8_t*)0x7fff001fee9a = t836;
    *(uint8_t*)0x7fff001fee99 = t837;
    *(uint64_t*)0x7fff001fee98 = v10694;

    // 0x1813580d5: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001fef17 = t838;
    *(uint8_t*)0x7fff001fef16 = t839;
    *(uint8_t*)0x7fff001fef15 = t840;
    *(uint8_t*)0x7fff001fef14 = t841;
    *(uint8_t*)0x7fff001fef13 = t842;
    *(uint8_t*)0x7fff001fef12 = t843;
    *(uint8_t*)0x7fff001fef11 = t844;
    *(uint64_t*)0x7fff001fef10 = v10847;

    // 0x1813580ec: movzx r13d, cl
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x181358107: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = 0xc0;
    *(uint8_t*)0x7fff001fee4e = 0x28;
    *(uint8_t*)0x7fff001fee4d = 0x35;
    *(uint8_t*)0x7fff001fee4c = 0xae;
    *(uint8_t*)0x7fff001fee4b = 0x2e;
    *(uint8_t*)0x7fff001fee4a = 0x5b;
    *(uint8_t*)0x7fff001fee49 = 0x38;
    *(uint64_t*)0x7fff001fee48 = v11003;

    // 0x18135811f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = v11035;

    // 0x1813581c0: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee7f = t847;
    *(uint8_t*)0x7fff001fee7e = t848;
    *(uint8_t*)0x7fff001fee7d = t849;
    *(uint8_t*)0x7fff001fee7c = t850;
    *(uint8_t*)0x7fff001fee7b = t851;
    *(uint8_t*)0x7fff001fee7a = t852;
    *(uint8_t*)0x7fff001fee79 = t853;
    *(uint64_t*)0x7fff001fee78 = v11191;

    // 0x18135820b: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001fef1f = t854;
    *(uint8_t*)0x7fff001fef1e = t855;
    *(uint8_t*)0x7fff001fef1d = t856;
    *(uint8_t*)0x7fff001fef1c = t857;
    *(uint8_t*)0x7fff001fef1b = t858;
    *(uint8_t*)0x7fff001fef1a = t859;
    *(uint8_t*)0x7fff001fef19 = t860;
    *(uint64_t*)0x7fff001fef18 = v11279;

    // 0x18135821c: mov qword ptr [rdi + 0x120], r11
    *(uint8_t*)0x7fff001fefbf = t861;
    *(uint8_t*)0x7fff001fefbe = t862;
    *(uint8_t*)0x7fff001fefbd = t863;
    *(uint8_t*)0x7fff001fefbc = t864;
    *(uint8_t*)0x7fff001fefbb = t865;
    *(uint8_t*)0x7fff001fefba = t866;
    *(uint8_t*)0x7fff001fefb9 = t867;
    *(uint64_t*)0x7fff001fefb8 = v11310;

    // 0x181358269: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001ff00f = t868;
    *(uint8_t*)0x7fff001ff00e = t869;
    *(uint8_t*)0x7fff001ff00d = t870;
    *(uint8_t*)0x7fff001ff00c = t871;
    *(uint8_t*)0x7fff001ff00b = t872;
    *(uint8_t*)0x7fff001ff00a = t873;
    *(uint8_t*)0x7fff001ff009 = t874;
    *(uint64_t*)0x7fff001ff008 = v11392;

    // 0x1813582af: mov qword ptr [rdi + 0x198], r11
    *(uint8_t*)0x7fff001ff037 = t875;
    *(uint8_t*)0x7fff001ff036 = t876;
    *(uint8_t*)0x7fff001ff035 = t877;
    *(uint8_t*)0x7fff001ff034 = t878;
    *(uint8_t*)0x7fff001ff033 = t879;
    *(uint8_t*)0x7fff001ff032 = t880;
    *(uint8_t*)0x7fff001ff031 = t881;
    *(uint64_t*)0x7fff001ff030 = v11468;

    // 0x1813582f5: mov qword ptr [rdi + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff03f = t882;
    *(uint8_t*)0x7fff001ff03e = t883;
    *(uint8_t*)0x7fff001ff03d = t884;
    *(uint8_t*)0x7fff001ff03c = t885;
    *(uint8_t*)0x7fff001ff03b = t886;
    *(uint8_t*)0x7fff001ff03a = t887;
    *(uint8_t*)0x7fff001ff039 = t888;
    *(uint64_t*)0x7fff001ff038 = v11565;

    // 0x181358307: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001ff047 = t889;
    *(uint8_t*)0x7fff001ff046 = t890;
    *(uint8_t*)0x7fff001ff045 = t891;
    *(uint8_t*)0x7fff001ff044 = t892;
    *(uint8_t*)0x7fff001ff043 = t893;
    *(uint8_t*)0x7fff001ff042 = t894;
    *(uint8_t*)0x7fff001ff041 = t895;
    *(uint64_t*)0x7fff001ff040 = v11586;

    // 0x1803d31b1: call 0x180390039
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x80;
    *(uint8_t*)0x7fff001fee92 = 0x3d;
    *(uint8_t*)0x7fff001fee91 = 0x31;
    *(uint64_t*)0x7fff001fee90 = 0x1803d31b6;
```
