# Devirtualized pseudocode — chain bdll_180408143

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408143` |
| seed | `0x5d60f9b428d8e304` |
| insns_emulated | `4000` |
| expected_insns | `700` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb2b78af244a90a9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1401 |
| raw mem_writes | 6882 |
| stmts after lifting | 3511 |
| constant-only writes before fold | 1896 |
| constant-only writes after fold  | 1896 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1371 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x8cd45d918063b97a
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb2b78af244a90aa0
```

## CSE common sub-expressions

```
    t1 = (v3033 - v3026)
    t2 = (v3043 + v3035)
    t3 = (v4034 ^ v4030)
    t4 = (v4036 * v4030)
    t5 = (v4047 >> 0x3c)
    t6 = (v4056 >> 0x20)
    t7 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
    t8 = (v4074 ^ v4072)
    t9 = (v4078 * v4072)
   t10 = (v4089 >> 0x3c)
   t11 = (v4098 >> 0x20)
   t12 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t13 = (v4065 ^ v4043)
   t14 = (v4114 * v4030)
   t15 = (v4107 ^ v4085)
   t16 = (v4125 * v4072)
   t17 = (v4132 ^ v4121)
   t18 = (v4143 ^ v4136)
   t19 = (v4156 ^ v4152)
   t20 = (v4158 * v4152)
   t21 = (v4169 >> 0x3c)
   t22 = (v4178 >> 0x20)
   t23 = (v4180 >> (zext<64>(extract<7:0>(v4171)) & 0x3f))
   t24 = (v4187 ^ v4165)
   t25 = (v4194 * v4152)
   t26 = (v4201 ^ v4121)
   t27 = (v4212 ^ v4205)
   t28 = (v4214 | v4145)
   t29 = concat(0x18049f, ((v4262 == 1) ? 0x1 : 0x0))
   t30 = (v4268 ^ v4266)
   t31 = (v4270 * v4266)
   t32 = (v4281 >> 0x3c)
   t33 = (v4290 >> 0x20)
   t34 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t35 = (v4299 ^ v4277)
   t36 = (v4313 * v4266)
   t37 = (v4320 ^ v4121)
   t38 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
   t39 = (v4354 ^ v4352)
   t40 = (v4356 * v4352)
   t41 = (v4367 >> 0x3c)
   t42 = (v4376 >> 0x20)
   t43 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t44 = (v4385 ^ v4363)
   t45 = (v4412 * v4352)
   t46 = (v4419 ^ v4121)
   t47 = (v4430 - v4022)
   t48 = (v4450 ^ v4448)
   t49 = (v4452 * v4448)
   t50 = (v4463 >> 0x3c)
   t51 = (v4472 >> 0x20)
   t52 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t53 = (v4488 + v4440)
   t54 = (v4481 ^ v4459)
   t55 = (v4498 * v4448)
   t56 = (v4511 ^ v4509)
   t57 = (v4513 * v4509)
   t58 = (v4524 >> 0x3c)
   t59 = (v4533 >> 0x20)
   t60 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t61 = (v4542 ^ v4520)
   t62 = (v4549 * v4509)
   t63 = (v4556 ^ v4505)
   t64 = (v4569 ^ v4567)
   t65 = (v4571 * v4567)
   t66 = (v4582 >> 0x3c)
   t67 = (v4591 >> 0x20)
   t68 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t69 = (v4607 ^ v4560)
   t70 = (v4600 ^ v4578)
   t71 = (v4616 * v4567)
   t72 = (v4623 ^ v4505)
   t73 = (v4634 ^ v4627)
   t74 = (v4636 | v4609)
   t75 = (v4652 ^ v4650)
   t76 = (v4654 * v4650)
   t77 = (v4665 >> 0x3c)
   t78 = (v4674 >> 0x20)
   t79 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t80 = (v4683 ^ v4661)
   t81 = (v4690 * v4650)
   t82 = (v4697 ^ v4505)
   t83 = (v4708 ^ v4701)
   t84 = (v4710 | v4643)
   t85 = concat(0x0, ((v4774 == 1) ? 0x1 : 0x0))
   t86 = (v3408 ^ v4800)
   t87 = (v4802 * v4800)
   t88 = (v4813 >> 0x3c)
   t89 = (v4833 >> 0x20)
   t90 = (v4835 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t91 = (v4842 ^ v4809)
   t92 = (v4849 * v4800)
   t93 = (v4856 ^ v4505)
   t94 = (v4878 - v4022)
   t95 = (v4912 + v4904)
   t96 = (v4423 - v3311)
   t97 = (v5011 + v5003)
   t98 = (v5228 ^ v5226)
   t99 = (v5237 - v5230)
  t100 = (v5230 + v5258)
  t101 = (v5262 - v5269)
  t102 = (v5239 - v5300)
  t103 = (v5316 - v5269)
  t104 = (v5432 >> 0x33)
  t105 = (v5398 ^ v5226)
  t106 = (v5441 - v5434)
  t107 = (v5456 + v5434)
  t108 = (v5468 - v5460)
  t109 = (v5408 - v5460)
  t110 = (v5500 + v5492)
  t111 = (v5521 ^ v3501)
  t112 = (v5529 - v5460)
  t113 = (v5627 - v5629)
  t114 = (v5639 + v5629)
  t115 = (v5687 - v5643)
  t116 = (v5697 - v5643)
  t117 = (v5730 - v5643)
  t118 = (v5829 & v5837)
  t119 = (v5846 - v5839)
  t120 = (v5860 - v5839)
  t121 = (v5862 - v5856)
  t122 = (v5839 + v5856)
  t123 = (v5848 - v5856)
  t124 = (v5937 - v5434)
  t125 = (v5947 + v5434)
  t126 = (v5972 - v5970)
  t127 = (v5994 + v5992)
  t128 = (v6379 * v6377)
  t129 = (v6385 >> 0x20)
  t130 = (v6394 >> 0x3c)
  t131 = (v6387 >> (zext<64>(extract<7:0>(v6396)) & 0x3f))
  t132 = concat(extract<63:8>(v6634), 0x0)
  t133 = (v7320 ^ v6436)
  t134 = (v7450 + v7646)
  t135 = (v7452 + v7646)
  t136 = zext<?>(v7830)
  t137 = concat(extract<63:8>(v7831), 0x0)
  t138 = (v7192 ^ v7865)
  t139 = (v7869 * v7865)
  t140 = (v7880 >> 0x3c)
  t141 = (v7889 >> 0x20)
  t142 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t143 = (v7898 ^ v7876)
  t144 = (v7913 * v7865)
  t145 = (v7926 ^ v7924)
  t146 = (v7928 * v7924)
  t147 = (v7939 >> 0x3c)
  t148 = (v7948 >> 0x20)
  t149 = (v7950 >> (zext<64>(extract<7:0>(v7941)) & 0x3f))
  t150 = (v7957 ^ v7935)
  t151 = (v7975 ^ v7973)
  t152 = (v7977 * v7973)
  t153 = (v7988 >> 0x3c)
  t154 = (v7997 >> 0x20)
  t155 = (v7999 >> (zext<64>(extract<7:0>(v7990)) & 0x3f))
  t156 = (v7971 * v7924)
  t157 = (v8006 ^ v7984)
  t158 = (v8017 * v7973)
  t159 = (v8013 ^ v7920)
  t160 = (v8097 + v8079)
  t161 = (v8024 ^ v7920)
  t162 = concat(0x0, ((v8129 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v8133)
  t164 = (v8145 ^ v8143)
  t165 = (v8147 * v8143)
  t166 = (v8158 >> 0x3c)
  t167 = (v8167 >> 0x20)
  t168 = (v8169 >> (zext<64>(extract<7:0>(v8160)) & 0x3f))
  t169 = (v8176 ^ v8154)
  t170 = (v8192 * v8143)
  t171 = (v8199 ^ v7920)
  t172 = concat(extract<63:8>(v8203), ((v8218 == 1) ? 0x1 : 0x0))
  t173 = (v8228 ^ v8226)
  t174 = (v8230 * v8226)
  t175 = (v8241 >> 0x3c)
  t176 = (v8250 >> 0x20)
  t177 = (v8252 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t178 = (v8259 ^ v8237)
  t179 = (v8279 * v8226)
  t180 = (v8286 ^ v7920)
  t181 = zext<?>(v8297)
  t182 = concat(extract<63:8>(v8298), (((v8218 == 1) ? 0x1 : 0x0) & ((v8129 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((v8322 == 1) ? 0x1 : 0x0))
  t184 = (v8335 ^ v8333)
  t185 = (v8337 * v8333)
  t186 = (v8348 >> 0x3c)
  t187 = (v8357 >> 0x20)
  t188 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t189 = (v8366 ^ v8344)
  t190 = (v8382 ^ v8380)
  t191 = (v8384 * v8380)
  t192 = (v8395 >> 0x3c)
  t193 = (v8404 >> 0x20)
  t194 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t195 = (v8373 * v8333)
  t196 = (v8413 ^ v8391)
  t197 = (v8424 * v8380)
  t198 = (v8431 ^ v8420)
  t199 = (v8444 ^ v8442)
  t200 = (v8446 * v8442)
  t201 = (v8457 >> 0x3c)
  t202 = (v8466 >> 0x20)
  t203 = (v8468 >> (zext<64>(extract<7:0>(v8459)) & 0x3f))
  t204 = (v8482 ^ v8435)
  t205 = (v8475 ^ v8453)
  t206 = (v8491 * v8442)
  t207 = (v8498 ^ v8420)
  t208 = (v8509 ^ v8502)
  t209 = (v8511 | v8484)
  t210 = (v8527 ^ v8525)
  t211 = (v8540 * v8525)
  t212 = (v8551 >> 0x3c)
  t213 = (v8560 >> 0x20)
  t214 = (v8562 >> (zext<64>(extract<7:0>(v8553)) & 0x3f))
  t215 = (v8569 ^ v8547)
  t216 = (v8576 * v8525)
  t217 = (v8583 ^ v8420)
  t218 = (v8594 ^ v8587)
  t219 = zext<?>(v8615)
  t220 = zext<?>(v8618)
  t221 = (v8099 * v8619)
  t222 = (v8663 - v8637)
  t223 = (v8596 | v8518)
  t224 = concat(0x0, ((v8689 == 1) ? 0x1 : 0x0))
  t225 = (v8695 ^ v8693)
  t226 = (v8697 * v8693)
  t227 = (v8708 >> 0x3c)
  t228 = (v8717 >> 0x20)
  t229 = (v8719 >> (zext<64>(extract<7:0>(v8710)) & 0x3f))
  t230 = zext<?>(v8733)
  t231 = (v8726 ^ v8704)
  t232 = (v8754 * v8693)
  t233 = (v8761 ^ v8420)
  t234 = (v8673 + v8637)
  t235 = (v8765 - v8783)
  t236 = (v8841 + v8791)
  t237 = (v8843 * v8741)
  t238 = (v8783 + v8996)
  t239 = -(v9013)
  t240 = (v9023 + v9015)
  t241 = (v9025 + 0x56293)
  t242 = (v9228 - v8783)
  t243 = (v9230 - v8996)
  t244 = (v9254 + v9246)
  t245 = (v8783 + v7179)
  t246 = (v9273 + v8996)
  t247 = (v9297 + v9289)
  t248 = (v9356 - v9349)
  t249 = (v9366 + v9358)
  t250 = (v9376 * v9378)
  t251 = (v9393 - v9380)
  t252 = (v9409 + v9401)
  t253 = (v9368 - v9380)
  t254 = (v9380 + v9349)
  t255 = (v9419 - v9437)
  t256 = (v9427 + v9437)
  t257 = (v9457 + v9449)
  t258 = (v9441 * v9478)
  t259 = (v9459 + v9485)
  t260 = (v9521 + v7867)
  t261 = (v9551 * v9555)
  t262 = (v9523 - v9557)
  t263 = (v9555 - v9557)
  t264 = (v9573 - v9569)
  t265 = (v9557 + v9543)
  t266 = (v9589 + v9569)
  t267 = (v9581 * v9478)
  t268 = (v9597 + v9607)
  t269 = (v9661 * v9553)
  t270 = (v9676 - v9663)
  t271 = (v9692 + v9684)
  t272 = (v9653 - v9663)
  t273 = (v9706 - v9702)
  t274 = (v9663 + v9724)
  t275 = (v9732 + v9702)
  t276 = (v9714 * v9605)
  t277 = (v9740 + v9748)
  t278 = (v9793 - v9533)
  t279 = (v9795 - v9786)
  t280 = (v9811 + v9803)
  t281 = (v9881 * v9871)
  t282 = (v9901 - v9888)
  t283 = (v9917 + v9909)
  t284 = (v9927 - v9634)
  t285 = (v9929 + v9937)
  t286 = (v9955 | v9957)
  t287 = (v9959 | v9879)
  t288 = (v9939 * v9966)
  t289 = (v9947 - v9975)
  t290 = (v9989 + v9979)
  t291 = (v9813 * v10007)
  t292 = (v10024 + v10032)
  t293 = (v10059 - v10057)
  t294 = (v9864 * v10061)
  t295 = (v10069 + v10057)
  t296 = (v10007 * v7735)
  t297 = (v10092 + v9543)
  t298 = (v9888 + v8058)
  t299 = (v9987 + v9724)
  t300 = zext<?>(v10206)
  t301 = concat(extract<63:8>(v10207), (((v8322 == 1) ? 0x1 : 0x0) & ((v8218 == 1) ? 0x1 : 0x0)))
  t302 = zext<?>(v10217)
  t303 = zext<?>(v10220)
  t304 = zext<?>(v10223)
  t305 = zext<?>(v10240)
  t306 = zext<?>(v10248)
  t307 = (v10189 * v10258)
  t308 = (v10258 * v10177)
  t309 = extract<127:64>((zext<?>(v10258) * 0xffffffffecceee15))
  t310 = (v10272 + v10269)
  t311 = (v10271 + v10173)
  t312 = (v10276 + zext<?>(v10286))
  t313 = (v10324 - v10322)
  t314 = (v10334 + v10326)
  t315 = (v10336 * v9973)
  t316 = (v10344 + v10322)
  t317 = (v10356 - v10348)
  t318 = (v10370 - v10348)
  t319 = (v10390 + v10388)
  t320 = (v10348 + v7179)
  t321 = (v10420 + v10412)
  t322 = (v10449 * v10453)
  t323 = (v10459 + v10455)
  t324 = (v10451 * v10473)
  t325 = (v10455 - v10469)
  t326 = (v10479 + v10473)
  t327 = (v10487 * v9605)
  t328 = (v10475 + v7328)
  t329 = (v10499 + v10469)
  t330 = (v10507 + v10495)
  t331 = (v10523 + v10515)
  t332 = (v10525 + v9324)
  t333 = zext<?>(v10627)
  t334 = (v10720 * v10718)
  t335 = (v10726 >> 0x20)
  t336 = (v10735 >> 0x3c)
  t337 = (v10744 >> (zext<64>(extract<7:0>(v10737)) & 0x3f))
  t338 = (v10753 << 0x32)
  t339 = (v10757 | v10575)
  t340 = (v10746 ^ v10722)
  t341 = (v10792 * v10718)
  t342 = (v10799 ^ v10597)
  t343 = (v10728 >> (zext<64>(extract<7:0>(v10737)) & 0x3f))
  t344 = (v10810 ^ v10722)
  t345 = (v10817 * v10718)
  t346 = (v10824 ^ v10597)
  t347 = (v10835 * v10828)
  t348 = (v10841 ^ v10597)
  t349 = (v10843 ^ v10837)
  t350 = (v10857 * v10803)
  t351 = (v10863 - v10859)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2247)
  t409 = extract<55:48>(v2247)
  t410 = extract<47:40>(v2247)
  t411 = extract<39:32>(v2247)
  t412 = extract<31:24>(v2247)
  t413 = extract<23:16>(v2247)
  t414 = extract<15:8>(v2247)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2794)
  t437 = extract<55:48>(v2794)
  t438 = extract<47:40>(v2794)
  t439 = extract<39:32>(v2794)
  t440 = extract<31:24>(v2794)
  t441 = extract<23:16>(v2794)
  t442 = extract<15:8>(v2794)
  t443 = extract<63:56>(v3410)
  t444 = extract<55:48>(v3410)
  t445 = extract<47:40>(v3410)
  t446 = extract<39:32>(v3410)
  t447 = extract<31:24>(v3410)
  t448 = extract<23:16>(v3410)
  t449 = extract<15:8>(v3410)
  t450 = extract<63:56>(v3436)
  t451 = extract<55:48>(v3436)
  t452 = extract<47:40>(v3436)
  t453 = extract<39:32>(v3436)
  t454 = extract<31:24>(v3436)
  t455 = extract<23:16>(v3436)
  t456 = extract<15:8>(v3436)
  t457 = extract<63:56>(v3449)
  t458 = extract<55:48>(v3449)
  t459 = extract<47:40>(v3449)
  t460 = extract<39:32>(v3449)
  t461 = extract<31:24>(v3449)
  t462 = extract<23:16>(v3449)
  t463 = extract<15:8>(v3449)
  t464 = extract<63:56>(v3462)
  t465 = extract<55:48>(v3462)
  t466 = extract<47:40>(v3462)
  t467 = extract<39:32>(v3462)
  t468 = extract<31:24>(v3462)
  t469 = extract<23:16>(v3462)
  t470 = extract<15:8>(v3462)
  t471 = extract<63:56>(v3475)
  t472 = extract<55:48>(v3475)
  t473 = extract<47:40>(v3475)
  t474 = extract<39:32>(v3475)
  t475 = extract<31:24>(v3475)
  t476 = extract<23:16>(v3475)
  t477 = extract<15:8>(v3475)
  t478 = extract<63:56>(v3501)
  t479 = extract<55:48>(v3501)
  t480 = extract<47:40>(v3501)
  t481 = extract<39:32>(v3501)
  t482 = extract<31:24>(v3501)
  t483 = extract<23:16>(v3501)
  t484 = extract<15:8>(v3501)
  t485 = extract<63:56>(v3514)
  t486 = extract<55:48>(v3514)
  t487 = extract<47:40>(v3514)
  t488 = extract<39:32>(v3514)
  t489 = extract<31:24>(v3514)
  t490 = extract<23:16>(v3514)
  t491 = extract<15:8>(v3514)
  t492 = (v4324 - v4331)
  t493 = extract<63:56>(v4860)
  t494 = extract<55:48>(v4860)
  t495 = extract<47:40>(v4860)
  t496 = extract<39:32>(v4860)
  t497 = extract<31:24>(v4860)
  t498 = extract<23:16>(v4860)
  t499 = extract<15:8>(v4860)
  t500 = extract<63:56>(v5366)
  t501 = extract<55:48>(v5366)
  t502 = extract<47:40>(v5366)
  t503 = extract<39:32>(v5366)
  t504 = extract<31:24>(v5366)
  t505 = extract<23:16>(v5366)
  t506 = extract<15:8>(v5366)
  t507 = extract<63:56>(v5606)
  t508 = extract<55:48>(v5606)
  t509 = extract<47:40>(v5606)
  t510 = extract<39:32>(v5606)
  t511 = extract<31:24>(v5606)
  t512 = extract<23:16>(v5606)
  t513 = extract<15:8>(v5606)
  t514 = extract<63:56>(v5806)
  t515 = extract<55:48>(v5806)
  t516 = extract<47:40>(v5806)
  t517 = extract<39:32>(v5806)
  t518 = extract<31:24>(v5806)
  t519 = extract<23:16>(v5806)
  t520 = extract<15:8>(v5806)
  t521 = extract<63:56>(v5918)
  t522 = extract<55:48>(v5918)
  t523 = extract<47:40>(v5918)
  t524 = extract<39:32>(v5918)
  t525 = extract<31:24>(v5918)
  t526 = extract<23:16>(v5918)
  t527 = extract<15:8>(v5918)
  t528 = extract<63:56>(v5951)
  t529 = extract<55:48>(v5951)
  t530 = extract<47:40>(v5951)
  t531 = extract<39:32>(v5951)
  t532 = extract<31:24>(v5951)
  t533 = extract<23:16>(v5951)
  t534 = extract<15:8>(v5951)
  t535 = extract<63:56>(v6251)
  t536 = extract<55:48>(v6251)
  t537 = extract<47:40>(v6251)
  t538 = extract<39:32>(v6251)
  t539 = extract<31:24>(v6251)
  t540 = extract<23:16>(v6251)
  t541 = extract<15:8>(v6251)
  t542 = extract<63:56>(v6255)
  t543 = extract<55:48>(v6255)
  t544 = extract<47:40>(v6255)
  t545 = extract<39:32>(v6255)
  t546 = extract<31:24>(v6255)
  t547 = extract<23:16>(v6255)
  t548 = extract<15:8>(v6255)
  t549 = extract<63:56>(v6271)
  t550 = extract<55:48>(v6271)
  t551 = extract<47:40>(v6271)
  t552 = extract<39:32>(v6271)
  t553 = extract<31:24>(v6271)
  t554 = extract<23:16>(v6271)
  t555 = extract<15:8>(v6271)
  t556 = extract<63:56>(v6229)
  t557 = extract<55:48>(v6229)
  t558 = extract<47:40>(v6229)
  t559 = extract<39:32>(v6229)
  t560 = extract<31:24>(v6229)
  t561 = extract<23:16>(v6229)
  t562 = extract<15:8>(v6229)
  t563 = extract<63:56>(v6263)
  t564 = extract<55:48>(v6263)
  t565 = extract<47:40>(v6263)
  t566 = extract<39:32>(v6263)
  t567 = extract<31:24>(v6263)
  t568 = extract<23:16>(v6263)
  t569 = extract<15:8>(v6263)
  t570 = extract<63:56>(v6433)
  t571 = extract<55:48>(v6433)
  t572 = extract<47:40>(v6433)
  t573 = extract<39:32>(v6433)
  t574 = extract<31:24>(v6433)
  t575 = extract<23:16>(v6433)
  t576 = extract<15:8>(v6433)
  t577 = extract<63:56>(v6403)
  t578 = extract<55:48>(v6403)
  t579 = extract<47:40>(v6403)
  t580 = extract<39:32>(v6403)
  t581 = extract<31:24>(v6403)
  t582 = extract<23:16>(v6403)
  t583 = extract<15:8>(v6403)
  t584 = extract<63:56>(v6430)
  t585 = extract<55:48>(v6430)
  t586 = extract<47:40>(v6430)
  t587 = extract<39:32>(v6430)
  t588 = extract<31:24>(v6430)
  t589 = extract<23:16>(v6430)
  t590 = extract<15:8>(v6430)
  t591 = extract<63:56>(v6396)
  t592 = extract<55:48>(v6396)
  t593 = extract<47:40>(v6396)
  t594 = extract<39:32>(v6396)
  t595 = extract<31:24>(v6396)
  t596 = extract<23:16>(v6396)
  t597 = extract<15:8>(v6396)
  t598 = extract<63:56>(v6442)
  t599 = extract<55:48>(v6442)
  t600 = extract<47:40>(v6442)
  t601 = extract<39:32>(v6442)
  t602 = extract<31:24>(v6442)
  t603 = extract<23:16>(v6442)
  t604 = extract<15:8>(v6442)
  t605 = extract<63:56>(v6439)
  t606 = extract<55:48>(v6439)
  t607 = extract<47:40>(v6439)
  t608 = extract<39:32>(v6439)
  t609 = extract<31:24>(v6439)
  t610 = extract<23:16>(v6439)
  t611 = extract<15:8>(v6439)
  t612 = extract<63:56>(v6257)
  t613 = extract<55:48>(v6257)
  t614 = extract<47:40>(v6257)
  t615 = extract<39:32>(v6257)
  t616 = extract<31:24>(v6257)
  t617 = extract<23:16>(v6257)
  t618 = extract<15:8>(v6257)
  t619 = extract<63:56>(v6634)
  t620 = extract<55:48>(v6634)
  t621 = extract<47:40>(v6634)
  t622 = extract<39:32>(v6634)
  t623 = extract<31:24>(v6634)
  t624 = extract<23:16>(v6634)
  t625 = extract<15:8>(v6634)
  t626 = extract<63:56>(v6436)
  t627 = extract<55:48>(v6436)
  t628 = extract<47:40>(v6436)
  t629 = extract<39:32>(v6436)
  t630 = extract<31:24>(v6436)
  t631 = extract<23:16>(v6436)
  t632 = extract<15:8>(v6436)
  t633 = extract<63:56>(v6275)
  t634 = extract<55:48>(v6275)
  t635 = extract<47:40>(v6275)
  t636 = extract<39:32>(v6275)
  t637 = extract<31:24>(v6275)
  t638 = extract<23:16>(v6275)
  t639 = extract<15:8>(v6275)
  t640 = extract<63:56>(v6285)
  t641 = extract<55:48>(v6285)
  t642 = extract<47:40>(v6285)
  t643 = extract<39:32>(v6285)
  t644 = extract<31:24>(v6285)
  t645 = extract<23:16>(v6285)
  t646 = extract<15:8>(v6285)
  t647 = extract<63:56>(v7194)
  t648 = extract<55:48>(v7194)
  t649 = extract<47:40>(v7194)
  t650 = extract<39:32>(v7194)
  t651 = extract<31:24>(v7194)
  t652 = extract<23:16>(v7194)
  t653 = extract<15:8>(v7194)
  t654 = extract<63:56>(v7341)
  t655 = extract<55:48>(v7341)
  t656 = extract<47:40>(v7341)
  t657 = extract<39:32>(v7341)
  t658 = extract<31:24>(v7341)
  t659 = extract<23:16>(v7341)
  t660 = extract<15:8>(v7341)
  t661 = extract<63:56>(v7372)
  t662 = extract<55:48>(v7372)
  t663 = extract<47:40>(v7372)
  t664 = extract<39:32>(v7372)
  t665 = extract<31:24>(v7372)
  t666 = extract<23:16>(v7372)
  t667 = extract<15:8>(v7372)
  t668 = extract<63:56>(v7385)
  t669 = extract<55:48>(v7385)
  t670 = extract<47:40>(v7385)
  t671 = extract<39:32>(v7385)
  t672 = extract<31:24>(v7385)
  t673 = extract<23:16>(v7385)
  t674 = extract<15:8>(v7385)
  t675 = extract<63:56>(v7411)
  t676 = extract<55:48>(v7411)
  t677 = extract<47:40>(v7411)
  t678 = extract<39:32>(v7411)
  t679 = extract<31:24>(v7411)
  t680 = extract<23:16>(v7411)
  t681 = extract<15:8>(v7411)
  t682 = extract<63:56>(v7716)
  t683 = extract<55:48>(v7716)
  t684 = extract<47:40>(v7716)
  t685 = extract<39:32>(v7716)
  t686 = extract<31:24>(v7716)
  t687 = extract<23:16>(v7716)
  t688 = extract<15:8>(v7716)
  t689 = extract<63:56>(v7735)
  t690 = extract<55:48>(v7735)
  t691 = extract<47:40>(v7735)
  t692 = extract<39:32>(v7735)
  t693 = extract<31:24>(v7735)
  t694 = extract<23:16>(v7735)
  t695 = extract<15:8>(v7735)
  t696 = extract<31:0>(v7230)
  t697 = extract<63:56>(v8079)
  t698 = extract<55:48>(v8079)
  t699 = extract<47:40>(v8079)
  t700 = extract<39:32>(v8079)
  t701 = extract<31:24>(v8079)
  t702 = extract<23:16>(v8079)
  t703 = extract<15:8>(v8079)
  t704 = (v8107 - v8114)
  t705 = extract<31:0>(v8131)
  t706 = (v8203 - v8210)
  t707 = ((v8218 == 1) ? 0x1 : 0x0)
  t708 = extract<31:0>(v8220)
  t709 = (v8290 - v8307)
  t710 = ((v8322 == 1) ? 0x1 : 0x0)
  t711 = extract<31:0>(v8324)
  t712 = extract<63:56>(v7867)
  t713 = extract<55:48>(v7867)
  t714 = extract<47:40>(v7867)
  t715 = extract<39:32>(v7867)
  t716 = extract<31:24>(v7867)
  t717 = extract<23:16>(v7867)
  t718 = extract<15:8>(v7867)
  t719 = (((v8218 == 1) ? 0x1 : 0x0) & ((v8129 == 1) ? 0x1 : 0x0))
  t720 = zext<?>(v8614)
  t721 = (v8615 & extract<31:0>(v8324))
  t722 = extract<63:56>(v8619)
  t723 = extract<55:48>(v8619)
  t724 = extract<47:40>(v8619)
  t725 = extract<39:32>(v8619)
  t726 = extract<31:24>(v8618)
  t727 = extract<23:16>(v8618)
  t728 = extract<15:8>(v8618)
  t729 = (extract<31:0>(v8691) & 0x1)
  t730 = extract<63:56>(v8734)
  t731 = extract<55:48>(v8734)
  t732 = extract<47:40>(v8734)
  t733 = extract<39:32>(v8734)
  t734 = extract<31:24>(v8733)
  t735 = extract<23:16>(v8733)
  t736 = extract<15:8>(v8733)
  t737 = extract<63:56>(v8765)
  t738 = extract<55:48>(v8765)
  t739 = extract<47:40>(v8765)
  t740 = extract<39:32>(v8765)
  t741 = extract<31:24>(v8765)
  t742 = extract<23:16>(v8765)
  t743 = extract<15:8>(v8765)
  t744 = extract<63:56>(v9324)
  t745 = extract<55:48>(v9324)
  t746 = extract<47:40>(v9324)
  t747 = extract<39:32>(v9324)
  t748 = extract<31:24>(v9324)
  t749 = extract<23:16>(v9324)
  t750 = extract<15:8>(v9324)
  t751 = extract<63:56>(v9332)
  t752 = extract<55:48>(v9332)
  t753 = extract<47:40>(v9332)
  t754 = extract<39:32>(v9332)
  t755 = extract<31:24>(v9332)
  t756 = extract<23:16>(v9332)
  t757 = extract<15:8>(v9332)
  t758 = extract<63:56>(v9489)
  t759 = extract<55:48>(v9489)
  t760 = extract<47:40>(v9489)
  t761 = extract<39:32>(v9489)
  t762 = extract<31:24>(v9489)
  t763 = extract<23:16>(v9489)
  t764 = extract<15:8>(v9489)
  t765 = extract<63:56>(v9611)
  t766 = extract<55:48>(v9611)
  t767 = extract<47:40>(v9611)
  t768 = extract<39:32>(v9611)
  t769 = extract<31:24>(v9611)
  t770 = extract<23:16>(v9611)
  t771 = extract<15:8>(v9611)
  t772 = extract<63:56>(v9605)
  t773 = extract<55:48>(v9605)
  t774 = extract<47:40>(v9605)
  t775 = extract<39:32>(v9605)
  t776 = extract<63:56>(v9765)
  t777 = extract<55:48>(v9765)
  t778 = extract<47:40>(v9765)
  t779 = extract<39:32>(v9765)
  t780 = extract<31:24>(v9765)
  t781 = extract<23:16>(v9765)
  t782 = extract<15:8>(v9765)
  t783 = extract<63:56>(v10036)
  t784 = extract<55:48>(v10036)
  t785 = extract<47:40>(v10036)
  t786 = extract<39:32>(v10036)
  t787 = extract<31:24>(v10036)
  t788 = extract<23:16>(v10036)
  t789 = extract<15:8>(v10036)
  t790 = extract<63:56>(v10073)
  t791 = extract<55:48>(v10073)
  t792 = extract<47:40>(v10073)
  t793 = extract<39:32>(v10073)
  t794 = extract<31:24>(v10073)
  t795 = extract<23:16>(v10073)
  t796 = extract<15:8>(v10073)
  t797 = extract<63:56>(v10096)
  t798 = extract<55:48>(v10096)
  t799 = extract<47:40>(v10096)
  t800 = extract<39:32>(v10096)
  t801 = extract<31:24>(v10096)
  t802 = extract<23:16>(v10096)
  t803 = extract<15:8>(v10096)
  t804 = extract<63:56>(v10123)
  t805 = extract<55:48>(v10123)
  t806 = extract<47:40>(v10123)
  t807 = extract<39:32>(v10123)
  t808 = extract<31:24>(v10123)
  t809 = extract<23:16>(v10123)
  t810 = extract<15:8>(v10123)
  t811 = extract<63:56>(v10150)
  t812 = extract<55:48>(v10150)
  t813 = extract<47:40>(v10150)
  t814 = extract<39:32>(v10150)
  t815 = extract<31:24>(v10150)
  t816 = extract<23:16>(v10150)
  t817 = extract<15:8>(v10150)
  t818 = (((v8322 == 1) ? 0x1 : 0x0) & ((v8218 == 1) ? 0x1 : 0x0))
  t819 = zext<?>(v10216)
  t820 = (v10220 & v10217)
  t821 = (0x1 | v10223)
  t822 = (v10240 | v8733)
  t823 = extract<63:56>(v10284)
  t824 = extract<55:48>(v10284)
  t825 = extract<47:40>(v10284)
  t826 = extract<39:32>(v10284)
  t827 = extract<31:24>(v10284)
  t828 = extract<23:16>(v10284)
  t829 = extract<15:8>(v10284)
  t830 = extract<63:56>(v10292)
  t831 = extract<55:48>(v10292)
  t832 = extract<47:40>(v10292)
  t833 = extract<39:32>(v10292)
  t834 = extract<31:24>(v10292)
  t835 = extract<23:16>(v10292)
  t836 = extract<15:8>(v10292)
  t837 = extract<63:56>(v10430)
  t838 = extract<55:48>(v10430)
  t839 = extract<47:40>(v10430)
  t840 = extract<39:32>(v10430)
  t841 = extract<31:24>(v10430)
  t842 = extract<23:16>(v10430)
  t843 = extract<15:8>(v10430)
  t844 = concat(v10312, v10313, v10314, v10315, v10316, v10317, v10318, v10319, v10301, v10302, v10303, v10304, v10305, v10306, v10307, v10308)
  t845 = extract<63:56>(v10591)
  t846 = extract<55:48>(v10591)
  t847 = extract<47:40>(v10591)
  t848 = extract<39:32>(v10591)
  t849 = extract<31:24>(v10591)
  t850 = extract<23:16>(v10591)
  t851 = extract<15:8>(v10591)
  t852 = extract<63:56>(v10595)
  t853 = extract<55:48>(v10595)
  t854 = extract<47:40>(v10595)
  t855 = extract<39:32>(v10595)
  t856 = extract<31:24>(v10595)
  t857 = extract<23:16>(v10595)
  t858 = extract<15:8>(v10595)
  t859 = extract<63:56>(v10611)
  t860 = extract<55:48>(v10611)
  t861 = extract<47:40>(v10611)
  t862 = extract<39:32>(v10611)
  t863 = extract<31:24>(v10611)
  t864 = extract<23:16>(v10611)
  t865 = extract<15:8>(v10611)
  t866 = extract<63:56>(v10569)
  t867 = extract<55:48>(v10569)
  t868 = extract<47:40>(v10569)
  t869 = extract<39:32>(v10569)
  t870 = extract<31:24>(v10569)
  t871 = extract<23:16>(v10569)
  t872 = extract<15:8>(v10569)
  t873 = extract<63:56>(v10603)
  t874 = extract<55:48>(v10603)
  t875 = extract<47:40>(v10603)
  t876 = extract<39:32>(v10603)
  t877 = extract<31:24>(v10603)
  t878 = extract<23:16>(v10603)
  t879 = extract<15:8>(v10603)
  t880 = extract<7:0>(v10859)
  t881 = (0x2 * extract<7:0>(v10859))
  t882 = (0x3 * extract<7:0>(v10859))
  t883 = (0x4 * extract<7:0>(v10859))
  t884 = (0x5 * extract<7:0>(v10859))
  t885 = (0x6 * extract<7:0>(v10859))
  t886 = (0x7 * extract<7:0>(v10859))
  t887 = (0x8 * extract<7:0>(v10859))
  t888 = (0x9 * extract<7:0>(v10859))
  t889 = (0xa * extract<7:0>(v10859))
  t890 = (0xb * extract<7:0>(v10859))
  t891 = (0xc * extract<7:0>(v10859))
  t892 = (0xd * extract<7:0>(v10859))
  t893 = (0xe * extract<7:0>(v10859))
  t894 = (0xf * extract<7:0>(v10859))
  t895 = (0x10 * extract<7:0>(v10859))
  t896 = (0x11 * extract<7:0>(v10859))
  t897 = (0x12 * extract<7:0>(v10859))
  t898 = (0x13 * extract<7:0>(v10859))
  t899 = (0x14 * extract<7:0>(v10859))
  t900 = (0x15 * extract<7:0>(v10859))
  t901 = (0x16 * extract<7:0>(v10859))
  t902 = (0x17 * extract<7:0>(v10859))
  t903 = (0x18 * extract<7:0>(v10859))
  t904 = (0x19 * extract<7:0>(v10859))
  t905 = (0x1a * extract<7:0>(v10859))
  t906 = (0x1b * extract<7:0>(v10859))
  t907 = (0x1c * extract<7:0>(v10859))
  t908 = (0x1d * extract<7:0>(v10859))
  t909 = (0x1e * extract<7:0>(v10859))
  t910 = (0x1f * extract<7:0>(v10859))
  t911 = (0x20 * extract<7:0>(v10859))
  t912 = (0x21 * extract<7:0>(v10859))
  t913 = (0x22 * extract<7:0>(v10859))
  t914 = (0x23 * extract<7:0>(v10859))
  t915 = (0x24 * extract<7:0>(v10859))
  t916 = (0x25 * extract<7:0>(v10859))
  t917 = (0x26 * extract<7:0>(v10859))
  t918 = (0x27 * extract<7:0>(v10859))
  t919 = (0x28 * extract<7:0>(v10859))
  t920 = (0x29 * extract<7:0>(v10859))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18089dec2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180af5496: mov rbp, rsp
    rbp = v2770;

    // 0x180af54a0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180af54a8: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180af54b4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180af54bc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180af54fe: mov r9, r8
    r9 = v2859;

    // 0x180af5501: imul r9, rsi
    r9 = v2867;

    // 0x180af555d: sub r8, r11
    r8 = v2972;

    // 0x180af556a: add rdi, r11
    rdi = v3000;

    // 0x180af556d: add rdi, r8
    rdi = v3008;

    // 0x180af557d: mov r8, rbx
    r8 = v2794;

    // 0x180af5580: sub r8, rcx
    r8 = t1;

    // 0x180af558d: add r10, r8
    r10 = t2;

    // 0x180af55a1: add r9, r10
    r9 = v3059;

    // 0x180af55ae: mov r10, rdx
    r10 = v2807;

    // 0x180af55b1: xor r10, r8
    r10 = v3075;

    // 0x180af55b8: mov rcx, r10
    rcx = v3086;

    // 0x180af55bf: mov r11, r10
    r11 = v3086;

    // 0x180af55d3: mov r14, rdx
    r14 = v2807;

    // 0x180af55d6: xor r14, rbx
    r14 = v3115;

    // 0x180af55dd: mov rcx, r14
    rcx = v3126;

    // 0x180af55e4: mov r15, r14
    r15 = v3126;

    // 0x180af5606: mov rbx, rdx
    rbx = v2807;

    // 0x180af5609: xor rbx, r10
    rbx = v3177;

    // 0x180af5610: mov rcx, rbx
    rcx = v3188;

    // 0x180af5617: mov r8, rbx
    r8 = v3188;

    // 0x180af5635: mov rbx, rdx
    rbx = v2807;

    // 0x180af5638: xor rbx, r10
    rbx = v3235;

    // 0x180af563f: mov rcx, rbx
    rcx = v3246;

    // 0x180af5646: mov r14, rbx
    r14 = v3246;

    // 0x180af569a: mov r14, rdx
    r14 = v2807;

    // 0x180af569d: xor r14, r10
    r14 = v3355;

    // 0x180af56a4: mov rcx, r14
    rcx = v3366;

    // 0x180af56ab: mov r15, r14
    r15 = v3366;

    // 0x180af56b5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180af56bd: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180af56c2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180af56ce: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180af56d7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180af56e3: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180af56f2: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180af5701: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180af571f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180af572b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180af5762: mov r11, rdi
    r11 = v3575;

    // 0x180af576f: mov r10, rdx
    r10 = v2807;

    // 0x180af5772: xor r10, r9
    r10 = v3579;

    // 0x180af5779: mov rcx, r10
    rcx = v3590;

    // 0x180af5780: mov rdi, r10
    rdi = v3590;

    // 0x180af578d: mov r14, r11
    r14 = v3619;

    // 0x180af57a5: mov r10, rdx
    r10 = v2807;

    // 0x180af57a8: xor r10, r9
    r10 = v3650;

    // 0x180af57af: mov rcx, r10
    rcx = v3661;

    // 0x180af57b6: mov r11, r10
    r11 = v3661;

    // 0x180af57e1: mov r11, rdx
    r11 = v2807;

    // 0x180af57e4: xor r11, r9
    r11 = v3717;

    // 0x180af57eb: mov rcx, r11
    rcx = v3728;

    // 0x180af57f2: mov rbx, r11
    rbx = v3728;

    // 0x180af5819: mov r14, qword ptr [rbp - 0x90]
    r14 = v2809;

    // 0x180af582d: sub r9, r8
    r9 = v3799;

    // 0x180af5838: imul r9, r11
    r9 = v3801;

    // 0x180af584f: mov r10, rdx
    r10 = v2807;

    // 0x180af5852: xor r10, rsi
    r10 = v3842;

    // 0x180af5859: mov rcx, r10
    rcx = v3853;

    // 0x180af5860: mov r11, r10
    r11 = v3853;

    // 0x180af588f: mov r11, rsi
    r11 = v3916;

    // 0x180af58a0: xor rdx, rsi
    rdx = v3936;

    // 0x180af58a7: mov rcx, rdx
    rcx = v3945;

    // 0x180af58ae: mov r10, rdx
    r10 = v3945;

    // 0x180af58c2: add r9, r8
    r9 = v3822;

    // 0x180af58d9: add r15, r9
    r15 = v3992;

    // 0x180af58e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v3501;

    // 0x180af58ea: mov r8, r11
    r8 = v4032;

    // 0x180af58ed: xor r8, rdi
    r8 = t3;

    // 0x180af58f0: imul r8, rdi
    r8 = t4;

    // 0x180af58f4: mov rcx, r8
    rcx = v4043;

    // 0x180af58f7: shr rcx, 0x3c
    rcx = t5;

    // 0x180af58fb: mov rdx, r8
    rdx = v4043;

    // 0x180af58fe: shr rdx, 0x20
    rdx = t6;

    // 0x180af5902: shr rdx, cl
    rdx = t7;

    // 0x180af590f: mov r10, r11
    r10 = v4032;

    // 0x180af5912: mov rbx, r11
    rbx = v4032;

    // 0x180af5915: xor r10, r9
    r10 = t8;

    // 0x180af5918: imul r10, r9
    r10 = t9;

    // 0x180af591c: mov rcx, r10
    rcx = v4085;

    // 0x180af591f: shr rcx, 0x3c
    rcx = t10;

    // 0x180af5923: mov r11, r10
    r11 = v4085;

    // 0x180af5926: shr r11, 0x20
    r11 = t11;

    // 0x180af592a: shr r11, cl
    r11 = t12;

    // 0x180af592d: xor rdx, r8
    rdx = t13;

    // 0x180af5930: imul rdx, rdi
    rdx = t14;

    // 0x180af5934: xor r11, r10
    r11 = t15;

    // 0x180af5937: imul r11, r9
    r11 = t16;

    // 0x180af593b: xor r11, rdx
    r11 = t17;

    // 0x180af5948: xor r8, r11
    r8 = t18;

    // 0x180af5955: mov r11, rbx
    r11 = v4076;

    // 0x180af5958: mov r9, rbx
    r9 = v4076;

    // 0x180af595b: xor r9, rdi
    r9 = t19;

    // 0x180af595e: imul r9, rdi
    r9 = t20;

    // 0x180af5962: mov rcx, r9
    rcx = v4165;

    // 0x180af5965: shr rcx, 0x3c
    rcx = t21;

    // 0x180af5969: mov r10, r9
    r10 = v4165;

    // 0x180af596c: shr r10, 0x20
    r10 = t22;

    // 0x180af5970: shr r10, cl
    r10 = t23;

    // 0x180af5973: xor r10, r9
    r10 = t24;

    // 0x180af5976: imul r10, rdi
    r10 = t25;

    // 0x180af597a: xor r10, rdx
    r10 = t26;

    // 0x180af5987: xor rcx, r10
    rcx = t27;

    // 0x180af59a7: or rcx, r8
    rcx = t28;

    // 0x180af59aa: sete bl
    rbx = t29;

    // 0x180af59b7: mov r9, r11
    r9 = v4154;

    // 0x180af59ba: xor r9, r8
    r9 = t30;

    // 0x180af59bd: imul r9, r8
    r9 = t31;

    // 0x180af59c1: mov rcx, r9
    rcx = v4277;

    // 0x180af59c4: shr rcx, 0x3c
    rcx = t32;

    // 0x180af59c8: mov r10, r9
    r10 = v4277;

    // 0x180af59cb: shr r10, 0x20
    r10 = t33;

    // 0x180af59cf: shr r10, cl
    r10 = t34;

    // 0x180af59d4: xor r10, r9
    r10 = t35;

    // 0x180af59d7: imul r10, r8
    r10 = t36;

    // 0x180af59db: xor r10, rdx
    r10 = t37;

    // 0x180af59ed: sete cl
    rcx = t38;

    // 0x180af59f0: mov rax, rcx
    rax = v4348;

    // 0x180af59fd: mov r9, r11
    r9 = v4154;

    // 0x180af5a00: xor r9, r8
    r9 = t39;

    // 0x180af5a03: imul r9, r8
    r9 = t40;

    // 0x180af5a07: mov rcx, r9
    rcx = v4363;

    // 0x180af5a0a: shr rcx, 0x3c
    rcx = t41;

    // 0x180af5a0e: mov rsi, r9
    rsi = v4363;

    // 0x180af5a11: shr rsi, 0x20
    rsi = t42;

    // 0x180af5a15: shr rsi, cl
    rsi = t43;

    // 0x180af5a24: xor rsi, r9
    rsi = t44;

    // 0x180af5a27: imul rsi, r8
    rsi = t45;

    // 0x180af5a2b: xor rsi, rdx
    rsi = t46;

    // 0x180af5a2e: mov r9, rsi
    r9 = v4423;

    // 0x180af5a31: sub r9, r15
    r9 = t47;

    // 0x180af5a34: sub r9, rdi
    r9 = v4432;

    // 0x180af5a41: mov r11, r13
    r11 = v3408;

    // 0x180af5a44: xor r11, r10
    r11 = t48;

    // 0x180af5a47: imul r11, r10
    r11 = t49;

    // 0x180af5a4b: mov rcx, r11
    rcx = v4459;

    // 0x180af5a4e: shr rcx, 0x3c
    rcx = t50;

    // 0x180af5a52: mov r8, r11
    r8 = v4459;

    // 0x180af5a55: shr r8, 0x20
    r8 = t51;

    // 0x180af5a59: shr r8, cl
    r8 = t52;

    // 0x180af5a66: add rdx, r9
    rdx = t53;

    // 0x180af5a69: xor r8, r11
    r8 = t54;

    // 0x180af5a6c: imul r8, r10
    r8 = t55;

    // 0x180af5a7a: mov r11, r13
    r11 = v3408;

    // 0x180af5a7d: xor r11, r10
    r11 = t56;

    // 0x180af5a80: imul r11, r10
    r11 = t57;

    // 0x180af5a84: mov rcx, r11
    rcx = v4520;

    // 0x180af5a87: shr rcx, 0x3c
    rcx = t58;

    // 0x180af5a8b: mov r9, r11
    r9 = v4520;

    // 0x180af5a8e: shr r9, 0x20
    r9 = t59;

    // 0x180af5a92: shr r9, cl
    r9 = t60;

    // 0x180af5a95: xor r9, r11
    r9 = t61;

    // 0x180af5a98: imul r9, r10
    r9 = t62;

    // 0x180af5a9c: xor r9, r8
    r9 = t63;

    // 0x180af5aa9: mov r11, r13
    r11 = v3408;

    // 0x180af5aac: xor r11, r10
    r11 = t64;

    // 0x180af5aaf: imul r11, r10
    r11 = t65;

    // 0x180af5ab3: mov rcx, r11
    rcx = v4578;

    // 0x180af5ab6: shr rcx, 0x3c
    rcx = t66;

    // 0x180af5aba: mov rbx, r11
    rbx = v4578;

    // 0x180af5abd: shr rbx, 0x20
    rbx = t67;

    // 0x180af5ac1: shr rbx, cl
    rbx = t68;

    // 0x180af5ace: xor rcx, r9
    rcx = t69;

    // 0x180af5ad1: xor rbx, r11
    rbx = t70;

    // 0x180af5ad4: imul rbx, r10
    rbx = t71;

    // 0x180af5ad8: xor rbx, r8
    rbx = t72;

    // 0x180af5ae5: xor r9, rbx
    r9 = t73;

    // 0x180af5ae8: or r9, rcx
    r9 = t74;

    // 0x180af5af5: mov r11, r13
    r11 = v3408;

    // 0x180af5af8: xor r11, r10
    r11 = t75;

    // 0x180af5afb: imul r11, r10
    r11 = t76;

    // 0x180af5aff: mov rcx, r11
    rcx = v4661;

    // 0x180af5b02: shr rcx, 0x3c
    rcx = t77;

    // 0x180af5b06: mov rbx, r11
    rbx = v4661;

    // 0x180af5b09: shr rbx, 0x20
    rbx = t78;

    // 0x180af5b0d: shr rbx, cl
    rbx = t79;

    // 0x180af5b10: xor rbx, r11
    rbx = t80;

    // 0x180af5b13: imul rbx, r10
    rbx = t81;

    // 0x180af5b17: xor rbx, r8
    rbx = t82;

    // 0x180af5b24: xor rcx, rbx
    rcx = t83;

    // 0x180af5b2b: mov r10, qword ptr [rbp - 8]
    r10 = v2959;

    // 0x180af5b39: add rax, r15
    rax = v4022;

    // 0x180af5b54: or rcx, r9
    rcx = t84;

    // 0x180af5b5c: sete cl
    rcx = t85;

    // 0x180af5b62: mov rbx, rcx
    rbx = v4780;

    // 0x180af5b73: xor r13, r9
    r13 = t86;

    // 0x180af5b76: imul r13, r9
    r13 = t87;

    // 0x180af5b7a: mov rcx, r13
    rcx = v4809;

    // 0x180af5b7d: shr rcx, 0x3c
    rcx = t88;

    // 0x180af5b85: mov r10, r13
    r10 = v4809;

    // 0x180af5b88: shr r10, 0x20
    r10 = t89;

    // 0x180af5b8c: shr r10, cl
    r10 = t90;

    // 0x180af5b8f: xor r10, r13
    r10 = t91;

    // 0x180af5b92: imul r10, r9
    r10 = t92;

    // 0x180af5b96: xor r10, r8
    r10 = t93;

    // 0x180af5ba0: mov rcx, r10
    rcx = v4860;

    // 0x180af5ba3: sub rcx, r15
    rcx = t94;

    // 0x180af5ba6: sub rcx, rdi
    rcx = v4880;

    // 0x180af5ba9: sub rcx, rdx
    rcx = v4888;

    // 0x180af5bac: sub rcx, r11
    rcx = v4896;

    // 0x180af5bb9: add rdx, rcx
    rdx = t95;

    // 0x180af5bc0: add rax, r11
    rax = v4922;

    // 0x180af5bc7: add rax, rdx
    rax = v4930;

    // 0x180af5c04: sub rsi, qword ptr [rbp - 0x58]
    rsi = t96;

    // 0x180af5c12: add r8, rsi
    r8 = t97;

    // 0x180af5c15: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4240;

    // 0x180af5c19: mov rbx, rdx
    rbx = v5021;

    // 0x180af5c1c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3809;

    // 0x180af5c20: or rbx, rcx
    rbx = v5025;

    // 0x180af5c23: mov r12, qword ptr [rbp - 0x98]
    r12 = v4394;

    // 0x180af5c2a: or rbx, r12
    rbx = v5027;

    // 0x180af5c51: add r10, r8
    r10 = v5064;

    // 0x180af5c54: imul r10, rcx
    r10 = v5066;

    // 0x180af5c68: mov r11, qword ptr [rbp - 0x30]
    r11 = v3916;

    // 0x180af5c74: sub r8, rax
    r8 = v5078;

    // 0x180af5c84: mov rax, rdx
    rax = v5021;

    // 0x180af5c8f: sub r8, r9
    r8 = v5113;

    // 0x180af5c9e: or r12, rax
    r12 = v5131;

    // 0x180af5cd9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3501;

    // 0x180af5cdd: mov rsi, r15
    rsi = v4995;

    // 0x180af5ce0: xor rsi, rdi
    rsi = t98;

    // 0x180af5ce3: mov rax, qword ptr [rbp - 0xb0]
    rax = v3410;

    // 0x180af5cea: sub rax, rsi
    rax = t99;

    // 0x180af5ced: or r11, rcx
    r11 = v5025;

    // 0x180af5cf0: mov r15, rcx
    r15 = v5025;

    // 0x180af5cf3: mov rdx, r11
    rdx = v5247;

    // 0x180af5cf6: imul rdx, rax
    rdx = v5239;

    // 0x180af5cfd: add rsi, rdx
    rsi = t100;

    // 0x180af5d00: sub r9, rsi
    r9 = t101;

    // 0x180af5d0b: add rdx, r9
    rdx = v5258;

    // 0x180af5d0e: sub rax, rdx
    rax = t102;

    // 0x180af5d11: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3514;

    // 0x180af5d15: sub rdx, rsi
    rdx = t103;

    // 0x180af5d18: sub rdx, r9
    rdx = v5318;

    // 0x180af5d1b: add r9, rsi
    r9 = v5269;

    // 0x180af5d23: sub rax, rdx
    rax = v5308;

    // 0x180af5d26: add r9, rdx
    r9 = v5334;

    // 0x180af5d2e: add r9, rax
    r9 = v5354;

    // 0x180af5d31: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x180af5d69: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x180af5d6d: shr r9, cl
    r9 = t104;

    // 0x180af5d70: xor rdx, rdi
    rdx = t105;

    // 0x180af5d73: sub rdx, r9
    rdx = t106;

    // 0x180af5d76: imul rdx, r15
    rdx = v5448;

    // 0x180af5d7a: add rdx, r9
    rdx = t107;

    // 0x180af5d7d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3436;

    // 0x180af5d84: sub r15, rdx
    r15 = t108;

    // 0x180af5d87: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3916;

    // 0x180af5d8f: sub rsi, rdx
    rsi = t109;

    // 0x180af5d92: sub rsi, rdi
    rsi = v5484;

    // 0x180af5d9f: add rcx, rsi
    rcx = t110;

    // 0x180af5dbc: xor rax, qword ptr [rbp - 0x28]
    rax = t111;

    // 0x180af5dc4: sub rax, rdx
    rax = t112;

    // 0x180af5dc7: sub rax, rdi
    rax = v5540;

    // 0x180af5dce: sub rax, rcx
    rax = v5548;

    // 0x180af5dd1: lea rcx, [rsi + rdx]
    rcx = v5460;

    // 0x180af5dd5: mov rdx, r15
    rdx = v5470;

    // 0x180af5dd8: sub rdx, rsi
    rdx = v5568;

    // 0x180af5ddb: mov r12, qword ptr [rbp - 0x20]
    r12 = v4752;

    // 0x180af5de3: add rcx, rax
    rcx = v5566;

    // 0x180af5de6: sub rdx, rax
    rdx = v5570;

    // 0x180af5de9: mov r15, qword ptr [rbp - 8]
    r15 = v4780;

    // 0x180af5df1: add rdx, rcx
    rdx = v5584;

    // 0x180af5df4: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x180af5dfc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3514;

    // 0x180af5e00: mov rax, qword ptr [rbp - 0xc0]
    rax = v3462;

    // 0x180af5e07: sub rdi, rax
    rdi = t113;

    // 0x180af5e0a: imul rdi, qword ptr [rbp - 0x38]
    rdi = v5631;

    // 0x180af5e0f: add rdi, rax
    rdi = t114;

    // 0x180af5e12: mov rdx, r15
    rdx = v5600;

    // 0x180af5e15: or rdx, r12
    rdx = v5578;

    // 0x180af5e18: or rbx, rdx
    rbx = v5036;

    // 0x180af5e1b: mov rax, qword ptr [rbp - 0x30]
    rax = v3916;

    // 0x180af5e1f: or rbx, rax
    rbx = v5660;

    // 0x180af5e33: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3449;

    // 0x180af5e3a: sub r15, rdi
    r15 = t115;

    // 0x180af5e44: sub r13, rdi
    r13 = t116;

    // 0x180af5e47: sub r13, rax
    r13 = v5708;

    // 0x180af5e4f: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3488;

    // 0x180af5e56: mov rcx, r14
    rcx = v5728;

    // 0x180af5e59: sub rcx, rdi
    rcx = t117;

    // 0x180af5e5c: sub rcx, rax
    rcx = v5732;

    // 0x180af5e5f: add rax, r13
    rax = v5724;

    // 0x180af5e62: sub rcx, r13
    rcx = v5740;

    // 0x180af5e65: add rdi, rax
    rdi = v5643;

    // 0x180af5e68: mov r13, r15
    r13 = v5689;

    // 0x180af5e6b: sub r13, rax
    r13 = v5772;

    // 0x180af5e72: add rdi, rcx
    rdi = v5764;

    // 0x180af5e75: sub r13, rcx
    r13 = v5774;

    // 0x180af5e7d: add r13, rdi
    r13 = v5786;

    // 0x180af5e80: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x180af5e99: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x180af5e9d: and rax, rcx
    rax = t118;

    // 0x180af5ea0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3475;

    // 0x180af5ea7: sub rsi, rax
    rsi = t119;

    // 0x180af5eaa: imul r11, rsi
    r11 = v5848;

    // 0x180af5eae: mov rdi, r14
    rdi = v5728;

    // 0x180af5eb1: sub rdi, rax
    rdi = t120;

    // 0x180af5eb4: sub rdi, r11
    rdi = t121;

    // 0x180af5ebc: add rax, r11
    rax = t122;

    // 0x180af5ebf: sub rsi, r11
    rsi = t123;

    // 0x180af5ec2: add rax, rdi
    rax = v5882;

    // 0x180af5ec5: sub rsi, rdi
    rsi = v5890;

    // 0x180af5ecc: add rsi, rax
    rsi = v5898;

    // 0x180af5ed7: mov rax, rcx
    rax = v5837;

    // 0x180af5eda: sub rax, r9
    rax = t124;

    // 0x180af5edd: imul rbx, rax
    rbx = v5939;

    // 0x180af5ee1: add rbx, r9
    rbx = t125;

    // 0x180af5eec: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3311;

    // 0x180af5ef0: mov rax, qword ptr [rbp - 0xa8]
    rax = v4860;

    // 0x180af5ef7: sub rax, rcx
    rax = t126;

    // 0x180af5efa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5043;

    // 0x180af5f01: sub rax, rsi
    rax = v5974;

    // 0x180af5f04: mov rdx, rax
    rdx = v5984;

    // 0x180af5f11: add rax, rdx
    rax = t127;

    // 0x180af5f18: add rcx, rsi
    rcx = v6004;

    // 0x180af5f1b: mov rdx, rcx
    rdx = v6012;

    // 0x180af5f2b: mov r9, qword ptr [rbp - 8]
    r9 = v4780;

    // 0x180af5f33: add rcx, rax
    rcx = v6024;

    // 0x180af5f4d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5158;

    // 0x180af5f51: sub r8, rdi
    r8 = v5148;

    // 0x180af5f66: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4942;

    // 0x180af5f7a: sub r8, rcx
    r8 = v6065;

    // 0x180af5f84: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3423;

    // 0x180af5f92: add r10, rax
    r10 = v5074;

    // 0x180af5f95: add r10, qword ptr [rbp - 0x80]
    r10 = v6137;

    // 0x180af5f99: add r10, qword ptr [rbp - 0x78]
    r10 = v6145;

    // 0x180af5f9d: add r10, rdi
    r10 = v6153;

    // 0x180af5fa0: add r10, rcx
    r10 = v6161;

    // 0x180af5fa3: add r10, r8
    r10 = v6169;

    // 0x180af5fbd: pop rbp
    rbp = v2057;

    // 0x1803c344f: mov rsp, r12
    rsp = v5814;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5366;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5606;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5806;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5918;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5951;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18018cd92: mov rdi, rcx
    rdi = v6243;

    // 0x18018cd9f: mov rbx, rcx
    rbx = v6243;

    // 0x18018cda2: imul rbx, rax
    rbx = t128;

    // 0x18018cda6: mov r8, rbx
    r8 = v6381;

    // 0x18018cda9: shr r8, 0x20
    r8 = t129;

    // 0x18018cdad: mov rcx, rbx
    rcx = v6381;

    // 0x18018cdb0: shr rcx, 0x3c
    rcx = t130;

    // 0x18018cdb4: shr r8, cl
    r8 = t131;

    // 0x18018cdb7: mov rsi, rdx
    rsi = v6245;

    // 0x18018ce9a: pop rbx
    rbx = v6263;

    // 0x18018ce9b: pop rdi
    rdi = v6229;

    // 0x18018ce9c: pop rsi
    rsi = v6271;

    // 0x18018ce9d: pop r14
    r14 = v6255;

    // 0x18018ce9f: pop r15
    r15 = v6251;

    // 0x180390143: pop rax
    rax = v6377;

    // 0x18039025e: pop rbx
    rbx = v6430;

    // 0x18039025f: pop rax
    rax = v6510;

    // 0x1803901b4: pop rax
    rax = v6637;

    // 0x1811c565c: mov rax, qword ptr [r12]
    rax = v7064;

    // 0x1800f2a46: mov rbp, rsp
    rbp = v7157;

    // 0x1800f2a50: mov rax, qword ptr [r12]
    rax = v7097;

    // 0x1800f2a58: mov r11, qword ptr [r12 + 8]
    r11 = v6433;

    // 0x1800f2a5d: mov rax, qword ptr [r12 + 0x38]
    rax = v6403;

    // 0x1800f2a66: mov r9, qword ptr [r12 + 0xc0]
    r9 = v6785;

    // 0x1800f2a6e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7118;

    // 0x1800f2a90: setb bl
    rbx = t132;

    // 0x1800f2aa9: mov r14, rdi
    r14 = v7253;

    // 0x1800f2ab3: mov rcx, rdx
    rcx = v7257;

    // 0x1800f2ab9: mov rdi, rcx
    rdi = v7261;

    // 0x1800f2acc: imul r8, r14
    r8 = v7281;

    // 0x1800f2af0: mov r8, qword ptr [r12 + 0x50]
    r8 = v6621;

    // 0x1800f2afc: xor r10, qword ptr [r12 + 0x120]
    r10 = t133;

    // 0x1800f2b0b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6412;

    // 0x1800f2b1a: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v6439;

    // 0x1800f2b29: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v6257;

    // 0x1800f2b38: mov r13, qword ptr [r12 + 0x170]
    r13 = v6798;

    // 0x1800f2b44: mov rdi, qword ptr [r12 + 0x178]
    rdi = v6285;

    // 0x1800f2b71: mov r15, qword ptr [r12 + 0x78]
    r15 = v6396;

    // 0x1800f2b76: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6634;

    // 0x1800f2bac: imul rdi, r14
    rdi = v7490;

    // 0x1800f2bcf: mov rdx, rcx
    rdx = v7261;

    // 0x1800f2be2: imul rdi, r14
    rdi = v7535;

    // 0x1800f2bff: mov rax, r9
    rax = v7207;

    // 0x1800f2c3d: mov rax, rcx
    rax = v7261;

    // 0x1800f2c50: imul rdx, r14
    rdx = v7675;

    // 0x1800f2c57: mov r14, r9
    r14 = v7207;

    // 0x1800f2c64: add r15, r8
    r15 = t134;

    // 0x1800f2c6e: add r10, r8
    r10 = t135;

    // 0x1800f2c78: mov r15, rsi
    r15 = v7209;

    // 0x1800f2cc1: mov ecx, ebx
    rcx = t136;

    // 0x1800f2cc3: or cl, r9b
    rcx = t137;

    // 0x1800f2cde: mov rsi, r11
    rsi = v7192;

    // 0x1800f2ce1: xor r11, r10
    r11 = t138;

    // 0x1800f2ce4: imul r11, r10
    r11 = t139;

    // 0x1800f2ce8: mov rcx, r11
    rcx = v7876;

    // 0x1800f2ceb: shr rcx, 0x3c
    rcx = t140;

    // 0x1800f2cef: mov r9, r11
    r9 = v7876;

    // 0x1800f2cf2: shr r9, 0x20
    r9 = t141;

    // 0x1800f2cf6: shr r9, cl
    r9 = t142;

    // 0x1800f2cf9: add rax, rdx
    rax = v7846;

    // 0x1800f2cfc: xor r9, r11
    r9 = t143;

    // 0x1800f2cff: imul r9, r10
    r9 = t144;

    // 0x1800f2d0d: mov r10, rsi
    r10 = v7867;

    // 0x1800f2d10: xor r10, rdx
    r10 = t145;

    // 0x1800f2d13: imul r10, rdx
    r10 = t146;

    // 0x1800f2d17: mov rcx, r10
    rcx = v7935;

    // 0x1800f2d1a: shr rcx, 0x3c
    rcx = t147;

    // 0x1800f2d1e: mov r11, r10
    r11 = v7935;

    // 0x1800f2d21: shr r11, 0x20
    r11 = t148;

    // 0x1800f2d25: shr r11, cl
    r11 = t149;

    // 0x1800f2d28: xor r11, r10
    r11 = t150;

    // 0x1800f2d2b: mov r13, r11
    r13 = v7964;

    // 0x1800f2d38: mov r11, rsi
    r11 = v7867;

    // 0x1800f2d3b: xor r11, r10
    r11 = t151;

    // 0x1800f2d3e: imul r11, r10
    r11 = t152;

    // 0x1800f2d42: mov rcx, r11
    rcx = v7984;

    // 0x1800f2d45: shr rcx, 0x3c
    rcx = t153;

    // 0x1800f2d49: mov rbx, r11
    rbx = v7984;

    // 0x1800f2d4c: shr rbx, 0x20
    rbx = t154;

    // 0x1800f2d50: shr rbx, cl
    rbx = t155;

    // 0x1800f2d53: imul r13, rdx
    r13 = t156;

    // 0x1800f2d57: xor rbx, r11
    rbx = t157;

    // 0x1800f2d5a: imul rbx, r10
    rbx = t158;

    // 0x1800f2d82: mov rdx, rcx
    rdx = v8058;

    // 0x1800f2d8c: xor r13, r9
    r13 = t159;

    // 0x1800f2da0: add r14, r13
    r14 = t160;

    // 0x1800f2da3: xor rbx, r9
    rbx = t161;

    // 0x1800f2db6: sete r10b
    r10 = t162;

    // 0x1800f2dba: mov r13d, r10d
    r13 = t163;

    // 0x1800f2dcb: mov r11, rsi
    r11 = v7867;

    // 0x1800f2dce: xor r11, r10
    r11 = t164;

    // 0x1800f2dd1: imul r11, r10
    r11 = t165;

    // 0x1800f2dd5: mov rcx, r11
    rcx = v8154;

    // 0x1800f2dd8: shr rcx, 0x3c
    rcx = t166;

    // 0x1800f2ddc: mov rbx, r11
    rbx = v8154;

    // 0x1800f2ddf: shr rbx, 0x20
    rbx = t167;

    // 0x1800f2de3: shr rbx, cl
    rbx = t168;

    // 0x1800f2df4: xor rbx, r11
    rbx = t169;

    // 0x1800f2df7: imul rbx, r10
    rbx = t170;

    // 0x1800f2dfb: xor rbx, r9
    rbx = t171;

    // 0x1800f2e0b: sete bl
    rbx = t172;

    // 0x1800f2e1b: mov r8, rsi
    r8 = v7867;

    // 0x1800f2e1e: xor r8, rdi
    r8 = t173;

    // 0x1800f2e21: imul r8, rdi
    r8 = t174;

    // 0x1800f2e25: mov rcx, r8
    rcx = v8237;

    // 0x1800f2e28: shr rcx, 0x3c
    rcx = t175;

    // 0x1800f2e2c: mov r10, r8
    r10 = v8237;

    // 0x1800f2e2f: shr r10, 0x20
    r10 = t176;

    // 0x1800f2e33: shr r10, cl
    r10 = t177;

    // 0x1800f2e44: xor r10, r8
    r10 = t178;

    // 0x1800f2e47: imul r10, rdi
    r10 = t179;

    // 0x1800f2e4b: xor r10, r9
    r10 = t180;

    // 0x1800f2e4e: mov eax, ebx
    rax = t181;

    // 0x1800f2e50: and al, r13b
    rax = t182;

    // 0x1800f2e62: sete dl
    rdx = t183;

    // 0x1800f2e72: mov r9, rsi
    r9 = v7867;

    // 0x1800f2e75: xor r9, r8
    r9 = t184;

    // 0x1800f2e78: imul r9, r8
    r9 = t185;

    // 0x1800f2e7c: mov rcx, r9
    rcx = v8344;

    // 0x1800f2e7f: shr rcx, 0x3c
    rcx = t186;

    // 0x1800f2e83: mov rdi, r9
    rdi = v8344;

    // 0x1800f2e86: shr rdi, 0x20
    rdi = t187;

    // 0x1800f2e8a: shr rdi, cl
    rdi = t188;

    // 0x1800f2e8d: xor rdi, r9
    rdi = t189;

    // 0x1800f2e9a: mov r11, rsi
    r11 = v7867;

    // 0x1800f2e9d: xor r11, r10
    r11 = t190;

    // 0x1800f2ea0: imul r11, r10
    r11 = t191;

    // 0x1800f2ea4: mov rcx, r11
    rcx = v8391;

    // 0x1800f2ea7: shr rcx, 0x3c
    rcx = t192;

    // 0x1800f2eab: mov r9, r11
    r9 = v8391;

    // 0x1800f2eae: shr r9, 0x20
    r9 = t193;

    // 0x1800f2eb2: shr r9, cl
    r9 = t194;

    // 0x1800f2eb5: imul rdi, r8
    rdi = t195;

    // 0x1800f2eb9: xor r9, r11
    r9 = t196;

    // 0x1800f2ebc: imul r9, r10
    r9 = t197;

    // 0x1800f2ec0: xor r9, rdi
    r9 = t198;

    // 0x1800f2ecd: mov r10, rsi
    r10 = v7867;

    // 0x1800f2ed0: xor r10, r8
    r10 = t199;

    // 0x1800f2ed3: imul r10, r8
    r10 = t200;

    // 0x1800f2ed7: mov rcx, r10
    rcx = v8453;

    // 0x1800f2eda: shr rcx, 0x3c
    rcx = t201;

    // 0x1800f2ede: mov r11, r10
    r11 = v8453;

    // 0x1800f2ee1: shr r11, 0x20
    r11 = t202;

    // 0x1800f2ee5: shr r11, cl
    r11 = t203;

    // 0x1800f2ef2: xor rcx, r9
    rcx = t204;

    // 0x1800f2ef5: xor r11, r10
    r11 = t205;

    // 0x1800f2ef8: imul r11, r8
    r11 = t206;

    // 0x1800f2efc: xor r11, rdi
    r11 = t207;

    // 0x1800f2f09: xor r8, r11
    r8 = t208;

    // 0x1800f2f0c: or r8, rcx
    r8 = t209;

    // 0x1800f2f19: mov r10, rsi
    r10 = v7867;

    // 0x1800f2f20: xor r10, r9
    r10 = t210;

    // 0x1800f2f23: imul r10, r9
    r10 = t211;

    // 0x1800f2f27: mov rcx, r10
    rcx = v8547;

    // 0x1800f2f2a: shr rcx, 0x3c
    rcx = t212;

    // 0x1800f2f2e: mov r11, r10
    r11 = v8547;

    // 0x1800f2f31: shr r11, 0x20
    r11 = t213;

    // 0x1800f2f35: shr r11, cl
    r11 = t214;

    // 0x1800f2f38: xor r11, r10
    r11 = t215;

    // 0x1800f2f3b: imul r11, r9
    r11 = t216;

    // 0x1800f2f3f: xor r11, rdi
    r11 = t217;

    // 0x1800f2f4c: xor rcx, r11
    rcx = t218;

    // 0x1800f2f53: movzx eax, al
    rax = t219;

    // 0x1800f2f56: and eax, edx
    rax = t220;

    // 0x1800f2f5c: imul r14, rax
    r14 = t221;

    // 0x1800f2f63: mov r10, qword ptr [rbp - 0x10]
    r10 = v7255;

    // 0x1800f2f78: sub rax, r14
    rax = t222;

    // 0x1800f2f7b: imul rax, rdx
    rax = v8665;

    // 0x1800f2f81: or rcx, r8
    rcx = t223;

    // 0x1800f2f84: sete dl
    rdx = t224;

    // 0x1800f2f91: mov r9, rsi
    r9 = v7867;

    // 0x1800f2f94: xor r9, r8
    r9 = t225;

    // 0x1800f2f97: imul r9, r8
    r9 = t226;

    // 0x1800f2f9b: mov rcx, r9
    rcx = v8704;

    // 0x1800f2f9e: shr rcx, 0x3c
    rcx = t227;

    // 0x1800f2fa2: mov rsi, r9
    rsi = v8704;

    // 0x1800f2fa5: shr rsi, 0x20
    rsi = t228;

    // 0x1800f2fa9: shr rsi, cl
    rsi = t229;

    // 0x1800f2fac: and edx, r10d
    rdx = t230;

    // 0x1800f2faf: mov rbx, rdx
    rbx = v8734;

    // 0x1800f2fb6: xor rsi, r9
    rsi = t231;

    // 0x1800f2fb9: imul rsi, r8
    rsi = t232;

    // 0x1800f2fbd: xor rsi, rdi
    rsi = t233;

    // 0x1800f2fc7: add rax, r14
    rax = t234;

    // 0x1800f2fca: sub rsi, rax
    rsi = t235;

    // 0x1800f2fd7: mov r11, qword ptr [rbp - 0x18]
    r11 = v7398;

    // 0x1800f2fdb: mov r8, r11
    r8 = v8801;

    // 0x1800f2fe5: mov rcx, r8
    rcx = v8812;

    // 0x1800f2fec: mov rdx, r8
    rdx = v8812;

    // 0x1800f3000: add r10, rsi
    r10 = t236;

    // 0x1800f3014: mov rdi, r11
    rdi = v8801;

    // 0x1800f301e: mov rcx, rdi
    rcx = v8873;

    // 0x1800f3025: mov r8, rdi
    r8 = v8873;

    // 0x1800f3050: mov r8, r11
    r8 = v8801;

    // 0x1800f305a: mov rcx, r8
    rcx = v8940;

    // 0x1800f3061: mov r9, r8
    r9 = v8940;

    // 0x1800f3082: imul r10, rbx
    r10 = t237;

    // 0x1800f3089: mov r14, r15
    r14 = v7754;

    // 0x1800f308c: mov r9, qword ptr [rbp - 0x38]
    r9 = v7799;

    // 0x1800f3093: lea rdi, [rax + r10]
    rdi = t238;

    // 0x1800f3097: neg rdi
    rdi = t239;

    // 0x1800f30a4: lea r13, [r8 + rdi]
    r13 = t240;

    // 0x1800f30a8: add r13, 0x56293
    r13 = t241;

    // 0x1800f30b6: mov rbx, rdi
    rbx = v9035;

    // 0x1800f30ce: mov rdi, r11
    rdi = v8801;

    // 0x1800f30d8: mov rcx, rdi
    rcx = v9074;

    // 0x1800f30df: mov r8, rdi
    r8 = v9074;

    // 0x1800f3113: mov rsi, r11
    rsi = v8801;

    // 0x1800f311d: mov rcx, rsi
    rcx = v9158;

    // 0x1800f3124: mov r8, rsi
    r8 = v9158;

    // 0x1800f3153: mov rcx, r8
    rcx = v9210;

    // 0x1800f3156: sub rcx, rax
    rcx = t242;

    // 0x1800f3159: sub rcx, r10
    rcx = t243;

    // 0x1800f315c: sub rcx, r13
    rcx = v9238;

    // 0x1800f3169: add rdx, rcx
    rdx = t244;

    // 0x1800f3172: add rax, qword ptr [rbp - 0x58]
    rax = t245;

    // 0x1800f3176: add rax, r10
    rax = t246;

    // 0x1800f3179: add rax, r13
    rax = v9281;

    // 0x1800f3186: add rcx, rax
    rcx = t247;

    // 0x1800f318d: mov r8, rdi
    r8 = v9266;

    // 0x1800f3194: add rcx, rdx
    rcx = v9299;

    // 0x1800f3197: mov r11, rcx
    r11 = v9324;

    // 0x1800f31a8: mov r15, r14
    r15 = v9002;

    // 0x1800f31ae: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7194;

    // 0x1800f31b2: sub rdx, rax
    rdx = t248;

    // 0x1800f31bf: add rcx, rdx
    rcx = t249;

    // 0x1800f31c2: mov rdx, rcx
    rdx = v9368;

    // 0x1800f31c5: mov r10, qword ptr [rbp - 0x28]
    r10 = v8619;

    // 0x1800f31c9: imul rdx, r10
    rdx = t250;

    // 0x1800f31dd: sub rsi, rdx
    rsi = t251;

    // 0x1800f31ea: add rdi, rsi
    rdi = t252;

    // 0x1800f31ed: sub rcx, rdx
    rcx = t253;

    // 0x1800f31f0: add rdx, rax
    rdx = t254;

    // 0x1800f31f3: mov r13, qword ptr [rbp - 0x40]
    r13 = v8645;

    // 0x1800f31f7: imul rdi, r13
    rdi = v9411;

    // 0x1800f31fb: sub rcx, rdi
    rcx = t255;

    // 0x1800f31fe: add rdx, rdi
    rdx = t256;

    // 0x1800f320b: add rax, rdx
    rax = t257;

    // 0x1800f320e: mov r14, r8
    r14 = v9311;

    // 0x1800f3211: or r14, rbx
    r14 = v9041;

    // 0x1800f3214: mov r9, r14
    r9 = v9469;

    // 0x1800f3217: or r9, qword ptr [rbp - 0x10]
    r9 = v8734;

    // 0x1800f321b: imul rcx, r9
    rcx = t258;

    // 0x1800f321f: add rax, rcx
    rax = t259;

    // 0x1800f3222: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7060;

    // 0x1800f322d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7646;

    // 0x1800f3234: add rdx, qword ptr [rbp - 0x80]
    rdx = t260;

    // 0x1800f3242: mov r11, qword ptr [rbp - 0x50]
    r11 = v7695;

    // 0x1800f3250: mov rax, r10
    rax = v9378;

    // 0x1800f3253: mov r8, r10
    r8 = v9378;

    // 0x1800f3256: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7716;

    // 0x1800f325d: imul rax, rcx
    rax = t261;

    // 0x1800f3261: sub rdx, rax
    rdx = t262;

    // 0x1800f3264: imul rdx, r13
    rdx = v9561;

    // 0x1800f3268: sub rcx, rax
    rcx = t263;

    // 0x1800f326b: sub rcx, rdx
    rcx = t264;

    // 0x1800f326e: add rax, rbx
    rax = t265;

    // 0x1800f3271: add rax, rdx
    rax = t266;

    // 0x1800f3274: mov r10, r9
    r10 = v9478;

    // 0x1800f3277: imul rcx, r9
    rcx = t267;

    // 0x1800f327b: add rax, rcx
    rax = t268;

    // 0x1800f3282: mov r9, rdi
    r9 = v9497;

    // 0x1800f3292: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7359;

    // 0x1800f32a9: mov rax, rdi
    rax = v9653;

    // 0x1800f32ac: imul rax, r8
    rax = t269;

    // 0x1800f32c0: sub rcx, rax
    rcx = t270;

    // 0x1800f32cd: add rsi, rcx
    rsi = t271;

    // 0x1800f32d0: imul rsi, r13
    rsi = v9694;

    // 0x1800f32d4: sub rdi, rax
    rdi = t272;

    // 0x1800f32d7: sub rdi, rsi
    rdi = t273;

    // 0x1800f32e7: add rax, r13
    rax = t274;

    // 0x1800f32ea: add rax, rsi
    rax = t275;

    // 0x1800f32ed: imul rdi, r10
    rdi = t276;

    // 0x1800f32f1: mov r8, r10
    r8 = v9605;

    // 0x1800f32f8: add rax, rdi
    rax = t277;

    // 0x1800f330f: mov rax, qword ptr [rbp - 0xd8]
    rax = v7372;

    // 0x1800f3316: sub rax, r11
    rax = t278;

    // 0x1800f3319: sub rax, r10
    rax = t279;

    // 0x1800f3326: add r11, rax
    r11 = t280;

    // 0x1800f3329: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7597;

    // 0x1800f3349: mov r9, r8
    r9 = v9752;

    // 0x1800f334c: or r9, rax
    r9 = v9862;

    // 0x1800f3352: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8734;

    // 0x1800f3356: or rax, rdi
    rax = v9879;

    // 0x1800f3359: imul rax, r12
    rax = t281;

    // 0x1800f336d: sub rsi, rax
    rsi = t282;

    // 0x1800f337a: add r8, rsi
    r8 = t283;

    // 0x1800f337d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7411;

    // 0x1800f3384: sub rsi, rdx
    rsi = t284;

    // 0x1800f3391: add rsi, r15
    rsi = t285;

    // 0x1800f3397: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8619;

    // 0x1800f339b: mov r15, qword ptr [rbp - 0x40]
    r15 = v8645;

    // 0x1800f339f: or rdx, r15
    rdx = t286;

    // 0x1800f33a2: or rdx, rdi
    rdx = t287;

    // 0x1800f33a5: mov r12, rdi
    r12 = v9879;

    // 0x1800f33a8: imul rsi, rdx
    rsi = t288;

    // 0x1800f33ac: sub rcx, rsi
    rcx = t289;

    // 0x1800f33af: mov rdi, rsi
    rdi = v9975;

    // 0x1800f33bc: add rsi, rcx
    rsi = t290;

    // 0x1800f33c7: or r14, rdx
    r14 = v9966;

    // 0x1800f33db: imul r11, r14
    r11 = t291;

    // 0x1800f33df: add rcx, r11
    rcx = t292;

    // 0x1800f33e2: mov r10, qword ptr [rbp - 0x48]
    r10 = v7060;

    // 0x1800f33ed: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7341;

    // 0x1800f33f4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7385;

    // 0x1800f33fb: sub rdx, rcx
    rdx = t293;

    // 0x1800f33fe: imul r9, rdx
    r9 = t294;

    // 0x1800f3402: add r9, rcx
    r9 = t295;

    // 0x1800f340c: imul r14, qword ptr [rbp - 0xd0]
    r14 = t296;

    // 0x1800f3414: add r14, rbx
    r14 = t297;

    // 0x1800f341e: add rax, qword ptr [rbp - 0x98]
    rax = t298;

    // 0x1800f3425: add rax, r8
    rax = v10115;

    // 0x1800f342f: add rdi, r13
    rdi = t299;

    // 0x1800f3432: add rdi, rsi
    rdi = v10142;

    // 0x1800f343c: mov r9, r10
    r9 = v10044;

    // 0x1800f3449: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7437;

    // 0x1800f3458: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7424;

    // 0x1800f3462: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7799;

    // 0x1800f3469: mov eax, dword ptr [rbp - 0x2c]
    rax = t300;

    // 0x1800f346c: and al, byte ptr [rbp - 1]
    rax = t301;

    // 0x1800f346f: movzx eax, al
    rax = t302;

    // 0x1800f3472: mov ebx, dword ptr [rbp - 0x30]
    rbx = t303;

    // 0x1800f3475: and ebx, eax
    rbx = t304;

    // 0x1800f3477: mov rax, rdi
    rax = v10199;

    // 0x1800f347d: or eax, ebx
    rax = t305;

    // 0x1800f347f: or eax, r12d
    rax = t306;

    // 0x1800f3482: mov r10, qword ptr [rbp - 0x70]
    r10 = v9266;

    // 0x1800f3486: or eax, r10d
    rax = t306;

    // 0x1800f3489: imul rdx, rax
    rdx = t307;

    // 0x1800f348d: mov rdi, rdx
    rdi = v10265;

    // 0x1800f3490: mul r8
    rax = t308;
    rdx = t309;

    // 0x1800f3493: add rdx, rdi
    rdx = t310;

    // 0x1800f3496: add rax, rcx
    rax = t311;

    // 0x1800f3499: adc rdx, rsi
    rdx = t312;

    // 0x1800f34aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8079;

    // 0x1800f34b1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8765;

    // 0x1800f34b8: sub rdx, rcx
    rdx = t313;

    // 0x1800f34c5: add rax, rdx
    rax = t314;

    // 0x1800f34c8: imul rax, r12
    rax = t315;

    // 0x1800f34cc: add rax, rcx
    rax = t316;

    // 0x1800f34d9: sub rcx, rax
    rcx = t317;

    // 0x1800f34e1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9210;

    // 0x1800f34e5: sub rdx, rax
    rdx = t318;

    // 0x1800f34e8: sub rdx, rcx
    rdx = v10372;

    // 0x1800f34eb: mov rsi, rdx
    rsi = v10380;

    // 0x1800f34f8: add rdx, rsi
    rdx = t319;

    // 0x1800f34ff: add rax, qword ptr [rbp - 0x58]
    rax = t320;

    // 0x1800f3503: add rax, rcx
    rax = v10404;

    // 0x1800f3510: add rcx, rax
    rcx = t321;

    // 0x1800f3513: add rcx, rdx
    rcx = v10422;

    // 0x1800f351d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8619;

    // 0x1800f3521: mov rax, rsi
    rax = v10449;

    // 0x1800f352e: imul rsi, rcx
    rsi = t322;

    // 0x1800f353c: add rcx, rsi
    rcx = t323;

    // 0x1800f353f: imul rcx, r15
    rcx = v10461;

    // 0x1800f354d: imul rax, rdx
    rax = t324;

    // 0x1800f3551: sub rsi, rcx
    rsi = t325;

    // 0x1800f3554: add rsi, rdx
    rsi = t326;

    // 0x1800f3557: imul rsi, qword ptr [rbp - 0x20]
    rsi = t327;

    // 0x1800f355c: add rax, qword ptr [rbp - 0x108]
    rax = t328;

    // 0x1800f3563: add rax, rcx
    rax = t329;

    // 0x1800f3566: add rax, rsi
    rax = t330;

    // 0x1800f3573: add rcx, rax
    rcx = t331;

    // 0x1800f3576: add rcx, qword ptr [rbp - 0x18]
    rcx = t332;

    // 0x1800f357a: mov r12, r9
    r12 = v10169;

    // 0x1800f3584: pop rbp
    rbp = v6285;

    // 0x1803e1543: mov rsp, r12
    rsp = v10541;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6433;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9489;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9611;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9765;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6247;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6442;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10036;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10073;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10096;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6265;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6436;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6275;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10123;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10150;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t333;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6289;

    // 0x18004ef91: mov rsi, rcx
    rsi = v10583;

    // 0x18004ef94: movabs r14, 0x94d049bb133111eb
    r14 = 0x94d049bb133111eb;

    // 0x18004ef9e: mov r15, r9
    r15 = v10597;

    // 0x18004efa1: imul r15, r14
    r15 = t334;

    // 0x18004efa5: mov r11, r15
    r11 = v10722;

    // 0x18004efa8: shr r11, 0x20
    r11 = t335;

    // 0x18004efac: mov rcx, r15
    rcx = v10722;

    // 0x18004efaf: shr rcx, 0x3c
    rcx = t336;

    // 0x18004efb3: mov r10, r11
    r10 = v10728;

    // 0x18004efb6: shr r10, cl
    r10 = t337;

    // 0x18004efb9: mov rbx, rdx
    rbx = v10585;

    // 0x18004efbc: mov rdi, qword ptr [rsp + 0x70]
    rdi = v8066;

    // 0x18004efc1: shl rbx, 0x32
    rbx = t338;

    // 0x18004efc5: or rbx, r8
    rbx = t339;

    // 0x18004efcf: sub rdx, rax
    rdx = v10773;

    // 0x18004efd7: xor r10, r15
    r10 = t340;

    // 0x18004efda: imul r10, r14
    r10 = t341;

    // 0x18004efde: xor r10, r9
    r10 = t342;

    // 0x18004efe1: shr r11, cl
    r11 = t343;

    // 0x18004efe4: xor r11, r15
    r11 = t344;

    // 0x18004efe7: imul r11, r14
    r11 = t345;

    // 0x18004efeb: xor r11, r9
    r11 = t346;

    // 0x18004eff8: imul rax, r11
    rax = t347;

    // 0x18004f006: xor r8, r9
    r8 = t348;

    // 0x18004f009: xor r8, rax
    r8 = t349;

    // 0x18004f016: imul rax, r10
    rax = t350;

    // 0x18004f021: sub r9, rax
    r9 = t351;

    // 0x18004f024: mov rcx, rsi
    rcx = v10716;

    // 0x18004f027: mov rdx, rbx
    rdx = v10764;

    // 0x18004f02a: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t373;
    *(uint8_t*)0x7fff001feebe = t374;
    *(uint8_t*)0x7fff001feebd = t375;
    *(uint8_t*)0x7fff001feebc = t376;
    *(uint8_t*)0x7fff001feebb = t377;
    *(uint8_t*)0x7fff001feeba = t378;
    *(uint8_t*)0x7fff001feeb9 = t379;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t380;
    *(uint8_t*)0x7fff001feec6 = t381;
    *(uint8_t*)0x7fff001feec5 = t382;
    *(uint8_t*)0x7fff001feec4 = t383;
    *(uint8_t*)0x7fff001feec3 = t384;
    *(uint8_t*)0x7fff001feec2 = t385;
    *(uint8_t*)0x7fff001feec1 = t386;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t387;
    *(uint8_t*)0x7fff001feee6 = t388;
    *(uint8_t*)0x7fff001feee5 = t389;
    *(uint8_t*)0x7fff001feee4 = t390;
    *(uint8_t*)0x7fff001feee3 = t391;
    *(uint8_t*)0x7fff001feee2 = t392;
    *(uint8_t*)0x7fff001feee1 = t393;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t394;
    *(uint8_t*)0x7fff001feefe = t395;
    *(uint8_t*)0x7fff001feefd = t396;
    *(uint8_t*)0x7fff001feefc = t397;
    *(uint8_t*)0x7fff001feefb = t398;
    *(uint8_t*)0x7fff001feefa = t399;
    *(uint8_t*)0x7fff001feef9 = t400;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t401;
    *(uint8_t*)0x7fff001fef0e = t402;
    *(uint8_t*)0x7fff001fef0d = t403;
    *(uint8_t*)0x7fff001fef0c = t404;
    *(uint8_t*)0x7fff001fef0b = t405;
    *(uint8_t*)0x7fff001fef0a = t406;
    *(uint8_t*)0x7fff001fef09 = t407;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t422;
    *(uint8_t*)0x7fff001fef7e = t423;
    *(uint8_t*)0x7fff001fef7d = t424;
    *(uint8_t*)0x7fff001fef7c = t425;
    *(uint8_t*)0x7fff001fef7b = t426;
    *(uint8_t*)0x7fff001fef7a = t427;
    *(uint8_t*)0x7fff001fef79 = t428;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t429;
    *(uint8_t*)0x7fff001fefbe = t430;
    *(uint8_t*)0x7fff001fefbd = t431;
    *(uint8_t*)0x7fff001fefbc = t432;
    *(uint8_t*)0x7fff001fefbb = t433;
    *(uint8_t*)0x7fff001fefba = t434;
    *(uint8_t*)0x7fff001fefb9 = t435;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18040815a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18089ded3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18089dee4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180af5495: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180af54b0: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t436;
    *(uint8_t*)0x7fff001fedce = t437;
    *(uint8_t*)0x7fff001fedcd = t438;
    *(uint8_t*)0x7fff001fedcc = t439;
    *(uint8_t*)0x7fff001fedcb = t440;
    *(uint8_t*)0x7fff001fedca = t441;
    *(uint8_t*)0x7fff001fedc9 = t442;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x180af54dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf2dfe1d7a64ccae;

    // 0x180af5511: cmp r14, r10
    *(bytes<0>*)<sym> = 0xfcf5e4dfebd8f76c;

    // 0x180af5548: cmp r14, r10
    *(bytes<0>*)<sym> = 0x9f52a83ab9f6da82;

    // 0x180af554b: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x180af5556: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2959;

    // 0x180af5677: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3311;

    // 0x180af56b9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3395;

    // 0x180af56c7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t443;
    *(uint8_t*)0x7fff001fed86 = t444;
    *(uint8_t*)0x7fff001fed85 = t445;
    *(uint8_t*)0x7fff001fed84 = t446;
    *(uint8_t*)0x7fff001fed83 = t447;
    *(uint8_t*)0x7fff001fed82 = t448;
    *(uint8_t*)0x7fff001fed81 = t449;
    *(uint64_t*)0x7fff001fed80 = v3410;

    // 0x180af56d3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3423;

    // 0x180af56dc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t450;
    *(uint8_t*)0x7fff001fed7e = t451;
    *(uint8_t*)0x7fff001fed7d = t452;
    *(uint8_t*)0x7fff001fed7c = t453;
    *(uint8_t*)0x7fff001fed7b = t454;
    *(uint8_t*)0x7fff001fed7a = t455;
    *(uint8_t*)0x7fff001fed79 = t456;
    *(uint64_t*)0x7fff001fed78 = v3436;

    // 0x180af56eb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t457;
    *(uint8_t*)0x7fff001fed6e = t458;
    *(uint8_t*)0x7fff001fed6d = t459;
    *(uint8_t*)0x7fff001fed6c = t460;
    *(uint8_t*)0x7fff001fed6b = t461;
    *(uint8_t*)0x7fff001fed6a = t462;
    *(uint8_t*)0x7fff001fed69 = t463;
    *(uint64_t*)0x7fff001fed68 = v3449;

    // 0x180af56fa: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v3462;

    // 0x180af5709: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t471;
    *(uint8_t*)0x7fff001fed5e = t472;
    *(uint8_t*)0x7fff001fed5d = t473;
    *(uint8_t*)0x7fff001fed5c = t474;
    *(uint8_t*)0x7fff001fed5b = t475;
    *(uint8_t*)0x7fff001fed5a = t476;
    *(uint8_t*)0x7fff001fed59 = t477;
    *(uint64_t*)0x7fff001fed58 = v3475;

    // 0x180af5718: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3488;

    // 0x180af5727: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t478;
    *(uint8_t*)0x7fff001fee0e = t479;
    *(uint8_t*)0x7fff001fee0d = t480;
    *(uint8_t*)0x7fff001fee0c = t481;
    *(uint8_t*)0x7fff001fee0b = t482;
    *(uint8_t*)0x7fff001fee0a = t483;
    *(uint8_t*)0x7fff001fee09 = t484;
    *(uint64_t*)0x7fff001fee08 = v3501;

    // 0x180af5733: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t485;
    *(uint8_t*)0x7fff001fedee = t486;
    *(uint8_t*)0x7fff001feded = t487;
    *(uint8_t*)0x7fff001fedec = t488;
    *(uint8_t*)0x7fff001fedeb = t489;
    *(uint8_t*)0x7fff001fedea = t490;
    *(uint8_t*)0x7fff001fede9 = t491;
    *(uint64_t*)0x7fff001fede8 = v3514;

    // 0x180af5741: mov qword ptr [rcx + rdi], r9
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x180af575b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4e38615c8b7a80ee;

    // 0x180af5790: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3619;

    // 0x180af5834: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3809;

    // 0x180af587e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1d5ff71ed818248;

    // 0x180af5892: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3916;

    // 0x180af599f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4240;

    // 0x180af59ea: cmp r10, rax
    *(bytes<0>*)<sym> = t492;

    // 0x180af5a1d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4394;

    // 0x180af5b4c: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4752;

    // 0x180af5b65: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4780;

    // 0x180af5b81: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x180af5b99: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t493;
    *(uint8_t*)0x7fff001fed8e = t494;
    *(uint8_t*)0x7fff001fed8d = t495;
    *(uint8_t*)0x7fff001fed8c = t496;
    *(uint8_t*)0x7fff001fed8b = t497;
    *(uint8_t*)0x7fff001fed8a = t498;
    *(uint8_t*)0x7fff001fed89 = t499;
    *(uint64_t*)0x7fff001fed88 = v4860;

    // 0x180af5bca: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4942;

    // 0x180af5be6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v4965;

    // 0x180af5c31: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5043;

    // 0x180af5c70: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5098;

    // 0x180af5c8b: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5133;

    // 0x180af5c9a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5158;

    // 0x180af5d07: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5173;

    // 0x180af5d35: mov qword ptr [rax + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t500;
    *(uint8_t*)0x7fff001fee7e = t501;
    *(uint8_t*)0x7fff001fee7d = t502;
    *(uint8_t*)0x7fff001fee7c = t503;
    *(uint8_t*)0x7fff001fee7b = t504;
    *(uint8_t*)0x7fff001fee7a = t505;
    *(uint8_t*)0x7fff001fee79 = t506;
    *(uint64_t*)0x7fff001fee78 = v5366;

    // 0x180af5df8: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t507;
    *(uint8_t*)0x7fff001feebe = t508;
    *(uint8_t*)0x7fff001feebd = t509;
    *(uint8_t*)0x7fff001feebc = t510;
    *(uint8_t*)0x7fff001feebb = t511;
    *(uint8_t*)0x7fff001feeba = t512;
    *(uint8_t*)0x7fff001feeb9 = t513;
    *(uint64_t*)0x7fff001feeb8 = v5606;

    // 0x180af5e84: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t514;
    *(uint8_t*)0x7fff001feec6 = t515;
    *(uint8_t*)0x7fff001feec5 = t516;
    *(uint8_t*)0x7fff001feec4 = t517;
    *(uint8_t*)0x7fff001feec3 = t518;
    *(uint8_t*)0x7fff001feec2 = t519;
    *(uint8_t*)0x7fff001feec1 = t520;
    *(uint64_t*)0x7fff001feec0 = v5806;

    // 0x180af5ecf: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t521;
    *(uint8_t*)0x7fff001fef0e = t522;
    *(uint8_t*)0x7fff001fef0d = t523;
    *(uint8_t*)0x7fff001fef0c = t524;
    *(uint8_t*)0x7fff001fef0b = t525;
    *(uint8_t*)0x7fff001fef0a = t526;
    *(uint8_t*)0x7fff001fef09 = t527;
    *(uint64_t*)0x7fff001fef08 = v5918;

    // 0x180af5ee4: mov qword ptr [r12 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t528;
    *(uint8_t*)0x7fff001fef7e = t529;
    *(uint8_t*)0x7fff001fef7d = t530;
    *(uint8_t*)0x7fff001fef7c = t531;
    *(uint8_t*)0x7fff001fef7b = t532;
    *(uint8_t*)0x7fff001fef7a = t533;
    *(uint8_t*)0x7fff001fef79 = t534;
    *(uint64_t*)0x7fff001fef78 = v5951;

    // 0x180af5f36: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6038;

    // 0x18018cd87: push r15
    *(uint8_t*)0x7fff001feff7 = t535;
    *(uint8_t*)0x7fff001feff6 = t536;
    *(uint8_t*)0x7fff001feff5 = t537;
    *(uint8_t*)0x7fff001feff4 = t538;
    *(uint8_t*)0x7fff001feff3 = t539;
    *(uint8_t*)0x7fff001feff2 = t540;
    *(uint8_t*)0x7fff001feff1 = t541;
    *(uint64_t*)0x7fff001feff0 = v6251;

    // 0x18018cd89: push r14
    *(uint8_t*)0x7fff001fefef = t542;
    *(uint8_t*)0x7fff001fefee = t543;
    *(uint8_t*)0x7fff001fefed = t544;
    *(uint8_t*)0x7fff001fefec = t545;
    *(uint8_t*)0x7fff001fefeb = t546;
    *(uint8_t*)0x7fff001fefea = t547;
    *(uint8_t*)0x7fff001fefe9 = t548;
    *(uint64_t*)0x7fff001fefe8 = v6255;

    // 0x18018cd8b: push rsi
    *(uint8_t*)0x7fff001fefe7 = t549;
    *(uint8_t*)0x7fff001fefe6 = t550;
    *(uint8_t*)0x7fff001fefe5 = t551;
    *(uint8_t*)0x7fff001fefe4 = t552;
    *(uint8_t*)0x7fff001fefe3 = t553;
    *(uint8_t*)0x7fff001fefe2 = t554;
    *(uint8_t*)0x7fff001fefe1 = t555;
    *(uint64_t*)0x7fff001fefe0 = v6271;

    // 0x18018cd8c: push rdi
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v6229;

    // 0x18018cd8d: push rbx
    *(uint8_t*)0x7fff001fefd7 = t563;
    *(uint8_t*)0x7fff001fefd6 = t564;
    *(uint8_t*)0x7fff001fefd5 = t565;
    *(uint8_t*)0x7fff001fefd4 = t566;
    *(uint8_t*)0x7fff001fefd3 = t567;
    *(uint8_t*)0x7fff001fefd2 = t568;
    *(uint8_t*)0x7fff001fefd1 = t569;
    *(uint64_t*)0x7fff001fefd0 = v6263;

    // 0x18018cdbd: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v6433;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6377;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6496;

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
    *(uint8_t*)0x7fff001fee7f = t577;
    *(uint8_t*)0x7fff001fee7e = t578;
    *(uint8_t*)0x7fff001fee7d = t579;
    *(uint8_t*)0x7fff001fee7c = t580;
    *(uint8_t*)0x7fff001fee7b = t581;
    *(uint8_t*)0x7fff001fee7a = t582;
    *(uint8_t*)0x7fff001fee79 = t583;
    *(uint64_t*)0x7fff001fee78 = v6403;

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
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint8_t*)0x7fff001fee2c = 0xbb;
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0x31;
    *(uint8_t*)0x7fff001fee29 = 0x11;
    *(uint64_t*)0x7fff001fee28 = v6510;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v6430;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6621;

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
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v6396;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6412;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6247;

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
    *(uint8_t*)0x7fff001feee7 = t598;
    *(uint8_t*)0x7fff001feee6 = t599;
    *(uint8_t*)0x7fff001feee5 = t600;
    *(uint8_t*)0x7fff001feee4 = t601;
    *(uint8_t*)0x7fff001feee3 = t602;
    *(uint8_t*)0x7fff001feee2 = t603;
    *(uint8_t*)0x7fff001feee1 = t604;
    *(uint64_t*)0x7fff001feee0 = v6442;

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
    *(uint8_t*)0x7fff001feeff = t605;
    *(uint8_t*)0x7fff001feefe = t606;
    *(uint8_t*)0x7fff001feefd = t607;
    *(uint8_t*)0x7fff001feefc = t608;
    *(uint8_t*)0x7fff001feefb = t609;
    *(uint8_t*)0x7fff001feefa = t610;
    *(uint8_t*)0x7fff001feef9 = t611;
    *(uint64_t*)0x7fff001feef8 = v6439;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6637;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6785;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v6257;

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
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v6634;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6265;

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
    *(uint8_t*)0x7fff001fef67 = t626;
    *(uint8_t*)0x7fff001fef66 = t627;
    *(uint8_t*)0x7fff001fef65 = t628;
    *(uint8_t*)0x7fff001fef64 = t629;
    *(uint8_t*)0x7fff001fef63 = t630;
    *(uint8_t*)0x7fff001fef62 = t631;
    *(uint8_t*)0x7fff001fef61 = t632;
    *(uint64_t*)0x7fff001fef60 = v6436;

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
    *(uint8_t*)0x7fff001fef7f = t633;
    *(uint8_t*)0x7fff001fef7e = t634;
    *(uint8_t*)0x7fff001fef7d = t635;
    *(uint8_t*)0x7fff001fef7c = t636;
    *(uint8_t*)0x7fff001fef7b = t637;
    *(uint8_t*)0x7fff001fef7a = t638;
    *(uint8_t*)0x7fff001fef79 = t639;
    *(uint64_t*)0x7fff001fef78 = v6275;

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
    *(uint64_t*)0x7fff001fefb0 = v6798;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t640;
    *(uint8_t*)0x7fff001fefbe = t641;
    *(uint8_t*)0x7fff001fefbd = t642;
    *(uint8_t*)0x7fff001fefbc = t643;
    *(uint8_t*)0x7fff001fefbb = t644;
    *(uint8_t*)0x7fff001fefba = t645;
    *(uint8_t*)0x7fff001fefb9 = t646;
    *(uint64_t*)0x7fff001fefb8 = v6285;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6289;

    // 0x1803c347b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7064;

    // 0x1811c566d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7097;

    // 0x1811c567e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7118;

    // 0x1800f2a45: push rbp
    *(uint8_t*)0x7fff001fee37 = t640;
    *(uint8_t*)0x7fff001fee36 = t641;
    *(uint8_t*)0x7fff001fee35 = t642;
    *(uint8_t*)0x7fff001fee34 = t643;
    *(uint8_t*)0x7fff001fee33 = t644;
    *(uint8_t*)0x7fff001fee32 = t645;
    *(uint8_t*)0x7fff001fee31 = t646;
    *(uint64_t*)0x7fff001fee30 = v6285;

    // 0x1800f2a54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x14;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0xd3;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v7179;

    // 0x1800f2a62: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t647;
    *(uint8_t*)0x7fff001fee16 = t648;
    *(uint8_t*)0x7fff001fee15 = t649;
    *(uint8_t*)0x7fff001fee14 = t650;
    *(uint8_t*)0x7fff001fee13 = t651;
    *(uint8_t*)0x7fff001fee12 = t652;
    *(uint8_t*)0x7fff001fee11 = t653;
    *(uint64_t*)0x7fff001fee10 = v7194;

    // 0x1800f2a8d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x40ad261723ca23db;

    // 0x1800f2a93: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1800f2aa2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x40ad261723ca23dc;

    // 0x1800f2af5: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v7328;

    // 0x1800f2b04: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t654;
    *(uint8_t*)0x7fff001fed46 = t655;
    *(uint8_t*)0x7fff001fed45 = t656;
    *(uint8_t*)0x7fff001fed44 = t657;
    *(uint8_t*)0x7fff001fed43 = t658;
    *(uint8_t*)0x7fff001fed42 = t659;
    *(uint8_t*)0x7fff001fed41 = t660;
    *(uint64_t*)0x7fff001fed40 = v7341;

    // 0x1800f2b13: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7359;

    // 0x1800f2b22: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t661;
    *(uint8_t*)0x7fff001fed5e = t662;
    *(uint8_t*)0x7fff001fed5d = t663;
    *(uint8_t*)0x7fff001fed5c = t664;
    *(uint8_t*)0x7fff001fed5b = t665;
    *(uint8_t*)0x7fff001fed5a = t666;
    *(uint8_t*)0x7fff001fed59 = t667;
    *(uint64_t*)0x7fff001fed58 = v7372;

    // 0x1800f2b31: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t668;
    *(uint8_t*)0x7fff001fed4e = t669;
    *(uint8_t*)0x7fff001fed4d = t670;
    *(uint8_t*)0x7fff001fed4c = t671;
    *(uint8_t*)0x7fff001fed4b = t672;
    *(uint8_t*)0x7fff001fed4a = t673;
    *(uint8_t*)0x7fff001fed49 = t674;
    *(uint64_t*)0x7fff001fed48 = v7385;

    // 0x1800f2b40: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7398;

    // 0x1800f2b4c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t675;
    *(uint8_t*)0x7fff001fed56 = t676;
    *(uint8_t*)0x7fff001fed55 = t677;
    *(uint8_t*)0x7fff001fed54 = t678;
    *(uint8_t*)0x7fff001fed53 = t679;
    *(uint8_t*)0x7fff001fed52 = t680;
    *(uint8_t*)0x7fff001fed51 = t681;
    *(uint64_t*)0x7fff001fed50 = v7411;

    // 0x1800f2b5b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7424;

    // 0x1800f2b6a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7437;

    // 0x1800f2be6: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7255;

    // 0x1800f2bfa: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x133111eb;

    // 0x1800f2c05: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v7597;

    // 0x1800f2c19: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3d;
    *(uint8_t*)0x7fff001fed86 = 0xbc;
    *(uint8_t*)0x7fff001fed85 = 0x8a;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0x5d;
    *(uint8_t*)0x7fff001fed82 = 0x7b;
    *(uint8_t*)0x7fff001fed81 = 0x87;
    *(uint64_t*)0x7fff001fed80 = v7618;

    // 0x1800f2c5d: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x69;
    *(uint8_t*)0x7fff001fed96 = 0xf8;
    *(uint8_t*)0x7fff001fed95 = 0xa9;
    *(uint8_t*)0x7fff001fed94 = 0x29;
    *(uint8_t*)0x7fff001fed93 = 0x9a;
    *(uint8_t*)0x7fff001fed92 = 0x74;
    *(uint8_t*)0x7fff001fed91 = 0x5a;
    *(uint64_t*)0x7fff001fed90 = v7646;

    // 0x1800f2c67: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t682;
    *(uint8_t*)0x7fff001fed8e = t683;
    *(uint8_t*)0x7fff001fed8d = t684;
    *(uint8_t*)0x7fff001fed8c = t685;
    *(uint8_t*)0x7fff001fed8b = t686;
    *(uint8_t*)0x7fff001fed8a = t687;
    *(uint8_t*)0x7fff001fed89 = t688;
    *(uint64_t*)0x7fff001fed88 = v7716;

    // 0x1800f2c71: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t689;
    *(uint8_t*)0x7fff001fed66 = t690;
    *(uint8_t*)0x7fff001fed65 = t691;
    *(uint8_t*)0x7fff001fed64 = t692;
    *(uint8_t*)0x7fff001fed63 = t693;
    *(uint8_t*)0x7fff001fed62 = t694;
    *(uint8_t*)0x7fff001fed61 = t695;
    *(uint64_t*)0x7fff001fed60 = v7735;

    // 0x1800f2ca6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe0f40edbb7ccf066;

    // 0x1800f2cad: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7799;

    // 0x1800f2cc1: mov ecx, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x1800f2cd0: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7695;

    // 0x1800f2d6b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x59;
    *(uint8_t*)0x7fff001feda6 = 0xa4;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0xe6;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x9b;
    *(uint64_t*)0x7fff001feda0 = v8030;

    // 0x1800f2d85: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v8058;

    // 0x1800f2d8f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t697;
    *(uint8_t*)0x7fff001fed7e = t698;
    *(uint8_t*)0x7fff001fed7d = t699;
    *(uint8_t*)0x7fff001fed7c = t700;
    *(uint8_t*)0x7fff001fed7b = t701;
    *(uint8_t*)0x7fff001fed7a = t702;
    *(uint8_t*)0x7fff001fed79 = t703;
    *(uint64_t*)0x7fff001fed78 = v8079;

    // 0x1800f2db3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x1800f2dba: mov r13d, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x1800f2dbd: mov dword ptr [rbp - 0x30], r10d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t705;

    // 0x1800f2df0: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001fed13 = 0x9a;
    *(uint8_t*)0x7fff001fed12 = 0xac;
    *(uint8_t*)0x7fff001fed11 = 0x65;
    *(uint32_t*)0x7fff001fed10 = 0x9aac6526;

    // 0x1800f2e08: cmp rbx, rcx
    *(bytes<0>*)<sym> = t706;

    // 0x1800f2e0e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t707;
    *(uint8_t*)0x7fff001fee2f = t707;

    // 0x1800f2e40: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v8066;

    // 0x1800f2e4e: mov eax, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x1800f2e5f: cmp r10, rcx
    *(bytes<0>*)<sym> = t709;

    // 0x1800f2e65: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t710;
    *(uint32_t*)0x7fff001fee04 = t711;

    // 0x1800f2f1c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t712;
    *(uint8_t*)0x7fff001fedb6 = t713;
    *(uint8_t*)0x7fff001fedb5 = t714;
    *(uint8_t*)0x7fff001fedb4 = t715;
    *(uint8_t*)0x7fff001fedb3 = t716;
    *(uint8_t*)0x7fff001fedb2 = t717;
    *(uint8_t*)0x7fff001fedb1 = t718;
    *(uint64_t*)0x7fff001fedb0 = v7867;

    // 0x1800f2f4f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7060;

    // 0x1800f2f53: movzx eax, al
    *(bytes<0>*)<sym> = t719;
    *(bytes<0>*)<sym> = t720;

    // 0x1800f2f56: and eax, edx
    *(bytes<0>*)<sym> = t721;

    // 0x1800f2f58: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t722;
    *(uint8_t*)0x7fff001fee0e = t723;
    *(uint8_t*)0x7fff001fee0d = t724;
    *(uint8_t*)0x7fff001fee0c = t725;
    *(uint8_t*)0x7fff001fee0b = t726;
    *(uint8_t*)0x7fff001fee0a = t727;
    *(uint8_t*)0x7fff001fee09 = t728;
    *(uint64_t*)0x7fff001fee08 = v8619;

    // 0x1800f2f6a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8645;

    // 0x1800f2fac: and edx, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x1800f2fb2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t730;
    *(uint8_t*)0x7fff001fee26 = t731;
    *(uint8_t*)0x7fff001fee25 = t732;
    *(uint8_t*)0x7fff001fee24 = t733;
    *(uint8_t*)0x7fff001fee23 = t734;
    *(uint8_t*)0x7fff001fee22 = t735;
    *(uint8_t*)0x7fff001fee21 = t736;
    *(uint64_t*)0x7fff001fee20 = v8734;

    // 0x1800f2fc0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t737;
    *(uint8_t*)0x7fff001fedae = t738;
    *(uint8_t*)0x7fff001fedad = t739;
    *(uint8_t*)0x7fff001fedac = t740;
    *(uint8_t*)0x7fff001fedab = t741;
    *(uint8_t*)0x7fff001fedaa = t742;
    *(uint8_t*)0x7fff001feda9 = t743;
    *(uint64_t*)0x7fff001feda8 = v8765;

    // 0x1800f30b9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9035;

    // 0x1800f3102: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9b6e23e75b7977fa;

    // 0x1800f314f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x11;
    *(uint8_t*)0x7fff001fedce = 0x12;
    *(uint8_t*)0x7fff001fedcd = 0xac;
    *(uint8_t*)0x7fff001fedcc = 0xeb;
    *(uint8_t*)0x7fff001fedcb = 0x58;
    *(uint8_t*)0x7fff001fedca = 0x3b;
    *(uint8_t*)0x7fff001fedc9 = 0x16;
    *(uint64_t*)0x7fff001fedc8 = v9210;

    // 0x1800f3190: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9266;

    // 0x1800f319a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t744;
    *(uint8_t*)0x7fff001fee1e = t745;
    *(uint8_t*)0x7fff001fee1d = t746;
    *(uint8_t*)0x7fff001fee1c = t747;
    *(uint8_t*)0x7fff001fee1b = t748;
    *(uint8_t*)0x7fff001fee1a = t749;
    *(uint8_t*)0x7fff001fee19 = t750;
    *(uint64_t*)0x7fff001fee18 = v9324;

    // 0x1800f3226: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t751;
    *(uint8_t*)0x7fff001fee46 = t752;
    *(uint8_t*)0x7fff001fee45 = t753;
    *(uint8_t*)0x7fff001fee44 = t754;
    *(uint8_t*)0x7fff001fee43 = t755;
    *(uint8_t*)0x7fff001fee42 = t756;
    *(uint8_t*)0x7fff001fee41 = t757;
    *(uint64_t*)0x7fff001fee40 = v9332;

    // 0x1800f3229: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t758;
    *(uint8_t*)0x7fff001fee7e = t759;
    *(uint8_t*)0x7fff001fee7d = t760;
    *(uint8_t*)0x7fff001fee7c = t761;
    *(uint8_t*)0x7fff001fee7b = t762;
    *(uint8_t*)0x7fff001fee7a = t763;
    *(uint8_t*)0x7fff001fee79 = t764;
    *(uint64_t*)0x7fff001fee78 = v9489;

    // 0x1800f327e: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t765;
    *(uint8_t*)0x7fff001feebe = t766;
    *(uint8_t*)0x7fff001feebd = t767;
    *(uint8_t*)0x7fff001feebc = t768;
    *(uint8_t*)0x7fff001feebb = t769;
    *(uint8_t*)0x7fff001feeba = t770;
    *(uint8_t*)0x7fff001feeb9 = t771;
    *(uint64_t*)0x7fff001feeb8 = v9611;

    // 0x1800f32f4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t772;
    *(uint8_t*)0x7fff001fee16 = t773;
    *(uint8_t*)0x7fff001fee15 = t774;
    *(uint8_t*)0x7fff001fee14 = t775;
    *(uint8_t*)0x7fff001fee13 = t734;
    *(uint8_t*)0x7fff001fee12 = t735;
    *(uint8_t*)0x7fff001fee11 = t736;
    *(uint64_t*)0x7fff001fee10 = v9605;

    // 0x1800f32fb: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t776;
    *(uint8_t*)0x7fff001feec6 = t777;
    *(uint8_t*)0x7fff001feec5 = t778;
    *(uint8_t*)0x7fff001feec4 = t779;
    *(uint8_t*)0x7fff001feec3 = t780;
    *(uint8_t*)0x7fff001feec2 = t781;
    *(uint8_t*)0x7fff001feec1 = t782;
    *(uint64_t*)0x7fff001feec0 = v9765;

    // 0x1800f333a: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xb6;
    *(uint8_t*)0x7fff001fedd6 = 0x38;
    *(uint8_t*)0x7fff001fedd5 = 0x3e;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x26;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v9347;

    // 0x1800f33e6: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t783;
    *(uint8_t*)0x7fff001feefe = t784;
    *(uint8_t*)0x7fff001feefd = t785;
    *(uint8_t*)0x7fff001feefc = t786;
    *(uint8_t*)0x7fff001feefb = t787;
    *(uint8_t*)0x7fff001feefa = t788;
    *(uint8_t*)0x7fff001feef9 = t789;
    *(uint64_t*)0x7fff001feef8 = v10036;

    // 0x1800f3405: mov qword ptr [r10 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t790;
    *(uint8_t*)0x7fff001fef0e = t791;
    *(uint8_t*)0x7fff001fef0d = t792;
    *(uint8_t*)0x7fff001fef0c = t793;
    *(uint8_t*)0x7fff001fef0b = t794;
    *(uint8_t*)0x7fff001fef0a = t795;
    *(uint8_t*)0x7fff001fef09 = t796;
    *(uint64_t*)0x7fff001fef08 = v10073;

    // 0x1800f3417: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t797;
    *(uint8_t*)0x7fff001fef36 = t798;
    *(uint8_t*)0x7fff001fef35 = t799;
    *(uint8_t*)0x7fff001fef34 = t800;
    *(uint8_t*)0x7fff001fef33 = t801;
    *(uint8_t*)0x7fff001fef32 = t802;
    *(uint8_t*)0x7fff001fef31 = t803;
    *(uint64_t*)0x7fff001fef30 = v10096;

    // 0x1800f3428: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t804;
    *(uint8_t*)0x7fff001fefb6 = t805;
    *(uint8_t*)0x7fff001fefb5 = t806;
    *(uint8_t*)0x7fff001fefb4 = t807;
    *(uint8_t*)0x7fff001fefb3 = t808;
    *(uint8_t*)0x7fff001fefb2 = t809;
    *(uint8_t*)0x7fff001fefb1 = t810;
    *(uint64_t*)0x7fff001fefb0 = v10123;

    // 0x1800f3435: mov qword ptr [r10 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t811;
    *(uint8_t*)0x7fff001fefbe = t812;
    *(uint8_t*)0x7fff001fefbd = t813;
    *(uint8_t*)0x7fff001fefbc = t814;
    *(uint8_t*)0x7fff001fefbb = t815;
    *(uint8_t*)0x7fff001fefba = t816;
    *(uint8_t*)0x7fff001fefb9 = t817;
    *(uint64_t*)0x7fff001fefb8 = v10150;

    // 0x1800f3469: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t711;

    // 0x1800f346f: movzx eax, al
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x1800f3472: mov ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t705;

    // 0x1800f3475: and ebx, eax
    *(bytes<0>*)<sym> = t820;

    // 0x1800f347d: or eax, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x1800f347f: or eax, r12d
    *(bytes<0>*)<sym> = t822;

    // 0x1800f349c: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t823;
    *(uint8_t*)0x7fff001fefc6 = t824;
    *(uint8_t*)0x7fff001fefc5 = t825;
    *(uint8_t*)0x7fff001fefc4 = t826;
    *(uint8_t*)0x7fff001fefc3 = t827;
    *(uint8_t*)0x7fff001fefc2 = t828;
    *(uint8_t*)0x7fff001fefc1 = t829;
    *(uint64_t*)0x7fff001fefc0 = v10284;

    // 0x1800f34a3: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t830;
    *(uint8_t*)0x7fff001fefce = t831;
    *(uint8_t*)0x7fff001fefcd = t832;
    *(uint8_t*)0x7fff001fefcc = t833;
    *(uint8_t*)0x7fff001fefcb = t834;
    *(uint8_t*)0x7fff001fefca = t835;
    *(uint8_t*)0x7fff001fefc9 = t836;
    *(uint64_t*)0x7fff001fefc8 = v10292;

    // 0x1800f3516: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t837;
    *(uint8_t*)0x7fff001fefde = t838;
    *(uint8_t*)0x7fff001fefdd = t839;
    *(uint8_t*)0x7fff001fefdc = t840;
    *(uint8_t*)0x7fff001fefdb = t841;
    *(uint8_t*)0x7fff001fefda = t842;
    *(uint8_t*)0x7fff001fefd9 = t843;
    *(uint64_t*)0x7fff001fefd8 = v10430;

    // 0x1803e1546: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803e154b;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t844;

    // 0x1803e1553: call 0x18004ef86
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803e1558;

    // 0x18004ef86: push r15
    *(uint8_t*)0x7fff001feff7 = t845;
    *(uint8_t*)0x7fff001feff6 = t846;
    *(uint8_t*)0x7fff001feff5 = t847;
    *(uint8_t*)0x7fff001feff4 = t848;
    *(uint8_t*)0x7fff001feff3 = t849;
    *(uint8_t*)0x7fff001feff2 = t850;
    *(uint8_t*)0x7fff001feff1 = t851;
    *(uint64_t*)0x7fff001feff0 = v10591;

    // 0x18004ef88: push r14
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v10595;

    // 0x18004ef8a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t859;
    *(uint8_t*)0x7fff001fefe6 = t860;
    *(uint8_t*)0x7fff001fefe5 = t861;
    *(uint8_t*)0x7fff001fefe4 = t862;
    *(uint8_t*)0x7fff001fefe3 = t863;
    *(uint8_t*)0x7fff001fefe2 = t864;
    *(uint8_t*)0x7fff001fefe1 = t865;
    *(uint64_t*)0x7fff001fefe0 = v10611;

    // 0x18004ef8b: push rdi
    *(uint8_t*)0x7fff001fefdf = t866;
    *(uint8_t*)0x7fff001fefde = t867;
    *(uint8_t*)0x7fff001fefdd = t868;
    *(uint8_t*)0x7fff001fefdc = t869;
    *(uint8_t*)0x7fff001fefdb = t870;
    *(uint8_t*)0x7fff001fefda = t871;
    *(uint8_t*)0x7fff001fefd9 = t872;
    *(uint64_t*)0x7fff001fefd8 = v10569;

    // 0x18004ef8c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t873;
    *(uint8_t*)0x7fff001fefd6 = t874;
    *(uint8_t*)0x7fff001fefd5 = t875;
    *(uint8_t*)0x7fff001fefd4 = t876;
    *(uint8_t*)0x7fff001fefd3 = t877;
    *(uint8_t*)0x7fff001fefd2 = t878;
    *(uint8_t*)0x7fff001fefd1 = t879;
    *(uint64_t*)0x7fff001fefd0 = v10603;

    // 0x18004efd2: cmp rbx, rdx
    *(bytes<0>*)<sym> = v10764;

    // 0x18004f02a: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x18004f02d;

    // 0xb2b78af244a8f7aa: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t880;
    *(uint8_t*)0x8cd45d918063b97a = t880;

    // 0xb2b78af244a8f7ac: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t881;
    *(uint8_t*)0x8cd45d918063b97a = t881;

    // 0xb2b78af244a8f7ae: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t882;
    *(uint8_t*)0x8cd45d918063b97a = t882;

    // 0xb2b78af244a8f7b0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t883;
    *(uint8_t*)0x8cd45d918063b97a = t883;

    // 0xb2b78af244a8f7b2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t884;
    *(uint8_t*)0x8cd45d918063b97a = t884;

    // 0xb2b78af244a8f7b4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t885;
    *(uint8_t*)0x8cd45d918063b97a = t885;

    // 0xb2b78af244a8f7b6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t886;
    *(uint8_t*)0x8cd45d918063b97a = t886;

    // 0xb2b78af244a8f7b8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t887;
    *(uint8_t*)0x8cd45d918063b97a = t887;

    // 0xb2b78af244a8f7ba: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t888;
    *(uint8_t*)0x8cd45d918063b97a = t888;

    // 0xb2b78af244a8f7bc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t889;
    *(uint8_t*)0x8cd45d918063b97a = t889;

    // 0xb2b78af244a8f7be: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t890;
    *(uint8_t*)0x8cd45d918063b97a = t890;

    // 0xb2b78af244a8f7c0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t891;
    *(uint8_t*)0x8cd45d918063b97a = t891;

    // 0xb2b78af244a8f7c2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t892;
    *(uint8_t*)0x8cd45d918063b97a = t892;

    // 0xb2b78af244a8f7c4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t893;
    *(uint8_t*)0x8cd45d918063b97a = t893;

    // 0xb2b78af244a8f7c6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t894;
    *(uint8_t*)0x8cd45d918063b97a = t894;

    // 0xb2b78af244a8f7c8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t895;
    *(uint8_t*)0x8cd45d918063b97a = t895;

    // 0xb2b78af244a8f7ca: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t896;
    *(uint8_t*)0x8cd45d918063b97a = t896;

    // 0xb2b78af244a8f7cc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t897;
    *(uint8_t*)0x8cd45d918063b97a = t897;

    // 0xb2b78af244a8f7ce: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t898;
    *(uint8_t*)0x8cd45d918063b97a = t898;

    // 0xb2b78af244a8f7d0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t899;
    *(uint8_t*)0x8cd45d918063b97a = t899;

    // 0xb2b78af244a8f7d2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t900;
    *(uint8_t*)0x8cd45d918063b97a = t900;

    // 0xb2b78af244a8f7d4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t901;
    *(uint8_t*)0x8cd45d918063b97a = t901;

    // 0xb2b78af244a8f7d6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t902;
    *(uint8_t*)0x8cd45d918063b97a = t902;

    // 0xb2b78af244a8f7d8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t903;
    *(uint8_t*)0x8cd45d918063b97a = t903;

    // 0xb2b78af244a8f7da: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t904;
    *(uint8_t*)0x8cd45d918063b97a = t904;

    // 0xb2b78af244a8f7dc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t905;
    *(uint8_t*)0x8cd45d918063b97a = t905;

    // 0xb2b78af244a8f7de: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t906;
    *(uint8_t*)0x8cd45d918063b97a = t906;

    // 0xb2b78af244a8f7e0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t907;
    *(uint8_t*)0x8cd45d918063b97a = t907;

    // 0xb2b78af244a8f7e2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t908;
    *(uint8_t*)0x8cd45d918063b97a = t908;

    // 0xb2b78af244a8f7e4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t909;
    *(uint8_t*)0x8cd45d918063b97a = t909;

    // 0xb2b78af244a8f7e6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t910;
    *(uint8_t*)0x8cd45d918063b97a = t910;

    // 0xb2b78af244a8f7e8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t911;
    *(uint8_t*)0x8cd45d918063b97a = t911;

    // 0xb2b78af244a8f7ea: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t912;
    *(uint8_t*)0x8cd45d918063b97a = t912;

    // 0xb2b78af244a8f7ec: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t913;
    *(uint8_t*)0x8cd45d918063b97a = t913;

    // 0xb2b78af244a8f7ee: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t914;
    *(uint8_t*)0x8cd45d918063b97a = t914;

    // 0xb2b78af244a8f7f0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t915;
    *(uint8_t*)0x8cd45d918063b97a = t915;

    // 0xb2b78af244a8f7f2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t916;
    *(uint8_t*)0x8cd45d918063b97a = t916;

    // 0xb2b78af244a8f7f4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t917;
    *(uint8_t*)0x8cd45d918063b97a = t917;

    // 0xb2b78af244a8f7f6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t918;
    *(uint8_t*)0x8cd45d918063b97a = t918;

    // 0xb2b78af244a8f7f8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t919;
    *(uint8_t*)0x8cd45d918063b97a = t919;

    // 0xb2b78af244a8f7fa: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t920;
    *(uint8_t*)0x8cd45d918063b97a = t920;
```
