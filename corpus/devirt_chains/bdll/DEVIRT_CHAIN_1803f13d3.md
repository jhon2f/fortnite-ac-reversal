# Devirtualized pseudocode — chain bdll_1803f13d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f13d3` |
| seed | `0xa616b60476e434c0` |
| insns_emulated | `4000` |
| expected_insns | `1745` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x34528f22d898e646` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1642 |
| raw mem_writes | 5863 |
| stmts after lifting | 3199 |
| constant-only writes before fold | 1530 |
| constant-only writes after fold  | 1530 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 1069 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.95 |

## Final register state (meta.final_regs)

```
   rax = 0x34528f22d898d524
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x34528f22d898e648
```

## CSE common sub-expressions

```
    t1 = (v5173 ^ v5171)
    t2 = (v5175 * v5171)
    t3 = (v5186 >> 0x3c)
    t4 = (v5195 >> 0x20)
    t5 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
    t6 = (v5213 ^ v5211)
    t7 = (v5215 * v5211)
    t8 = (v5226 >> 0x3c)
    t9 = (v5235 >> 0x20)
   t10 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t11 = (v5204 ^ v5182)
   t12 = (v5251 * v5171)
   t13 = (v5244 ^ v5222)
   t14 = (v5262 * v5211)
   t15 = (v5269 ^ v5258)
   t16 = (v5280 ^ v5273)
   t17 = (v5291 ^ v5289)
   t18 = (v5293 * v5289)
   t19 = (v5304 >> 0x3c)
   t20 = (v5313 >> 0x20)
   t21 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t22 = (v5322 ^ v5300)
   t23 = (v5329 * v5289)
   t24 = (v5336 ^ v5258)
   t25 = (v5347 ^ v5340)
   t26 = (v5358 ^ v5356)
   t27 = (v5360 * v5356)
   t28 = (v5371 >> 0x3c)
   t29 = (v5380 >> 0x20)
   t30 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
   t31 = (v5349 | v5282)
   t32 = (v5389 ^ v5367)
   t33 = (v5403 * v5356)
   t34 = (v5410 ^ v5258)
   t35 = (v5421 ^ v5414)
   t36 = (v5423 | v5396)
   t37 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
   t38 = (v5169 ^ v5499)
   t39 = (v5501 * v5499)
   t40 = (v5512 >> 0x3c)
   t41 = (v5521 >> 0x20)
   t42 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t43 = (v5530 ^ v5508)
   t44 = (v5537 * v5499)
   t45 = (v5544 ^ v5258)
   t46 = (v5566 - v4404)
   t47 = (v5568 - v4708)
   t48 = (v5584 - v5479)
   t49 = (v5600 + v5592)
   t50 = zext<?>(v5651)
   t51 = (v5602 * v5652)
   t52 = (v5643 + v5659)
   t53 = (v5767 - v5760)
   t54 = (v5893 - v5905)
   t55 = (v5925 | v5466)
   t56 = (v5927 | v4673)
   t57 = (v5917 * v5965)
   t58 = (v5972 + v5909)
   t59 = (v6051 - v5997)
   t60 = (v6108 * v6053)
   t61 = (v6115 + v5997)
   t62 = (v6027 - v5785)
   t63 = (v6191 - v6199)
   t64 = (v6213 * v5965)
   t65 = (v6221 + v6205)
   t66 = (v6273 * v6266)
   t67 = (v6279 + v6275)
   t68 = (v6281 * v2058)
   t69 = (v6499 * v5927)
   t70 = (v6535 + v6507)
   t71 = (v6562 * v6266)
   t72 = (v6568 + v6564)
   t73 = (v6570 * v2057)
   t74 = zext<?>(v6595)
   t75 = zext<?>(v6600)
   t76 = (v6608 >> 0x1f)
   t77 = concat(0x0, ((v6626 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6634)
   t79 = (v6643 << 0x1f)
   t80 = (v6601 | v6645)
   t81 = (v6025 >> 0x3e)
   t82 = concat(extract<63:8>(v6635), ((v6671 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (((v6626 == 1) ? 0x1 : 0x0) & ((v6671 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, ((((v6626 == 1) ? 0x1 : 0x0) & ((v6671 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6659)))
   t85 = (v6690 & v6652)
   t86 = zext<?>(v6700)
   t87 = (v6701 << 0x3e)
   t88 = (v6692 | v6703)
   t89 = (v6719 - v6710)
   t90 = (v6729 + v6721)
   t91 = (v6731 + v2946)
   t92 = (v6782 - v6753)
   t93 = (v6784 + v6773)
   t94 = (v6717 - v6753)
   t95 = (v6763 + v6842)
   t96 = (v6870 + v6862)
   t97 = (v6842 + v5053)
   t98 = (v6892 - v6888)
   t99 = (v6908 + v6900)
  t100 = (v6918 + v6888)
  t101 = (v6946 - v6938)
  t102 = (v6958 + v6938)
  t103 = (v6970 - v6962)
  t104 = (v6972 * v6980)
  t105 = (v6982 + v6962)
  t106 = zext<?>(v7085)
  t107 = zext<?>(v7090)
  t108 = zext<?>(v7183)
  t109 = zext<?>(v7188)
  t110 = (v6824 + v5548)
  t111 = zext<?>(v7233)
  t112 = zext<?>(v7236)
  t113 = zext<?>(v7253)
  t114 = zext<?>(v7264)
  t115 = zext<?>(v7269)
  t116 = (v7225 >> 0x20)
  t117 = zext<?>(v7292)
  t118 = zext<?>(v7301)
  t119 = zext<?>(v7306)
  t120 = (v7435 * v7181)
  t121 = (v7479 + v7443)
  t122 = (v7495 + v7487)
  t123 = (v7497 + v5676)
  t124 = concat(v7198, v7199, v7200, v7201, v7100, v7101, v7102, v7103)
  t125 = (v7694 + v7675)
  t126 = (v7715 * v7597)
  t127 = (v7732 + v7717)
  t128 = concat(v7316, v7317, v7318, v7319, v7279, v7280, v7281, v7282)
  t129 = (v7965 ^ v7963)
  t130 = (v7967 * v7963)
  t131 = (v7978 >> 0x3c)
  t132 = (v7987 >> 0x20)
  t133 = (v7989 >> (zext<64>(extract<7:0>(v7980)) & 0x3f))
  t134 = (v8005 ^ v8003)
  t135 = (v8007 * v8003)
  t136 = (v8018 >> 0x3c)
  t137 = (v8027 >> 0x20)
  t138 = (v8029 >> (zext<64>(extract<7:0>(v8020)) & 0x3f))
  t139 = (v7996 ^ v7974)
  t140 = (v8043 * v7963)
  t141 = (v8036 ^ v8014)
  t142 = (v8054 * v8003)
  t143 = (v8067 ^ v8065)
  t144 = (v8069 * v8065)
  t145 = (v8080 >> 0x3c)
  t146 = (v8089 >> 0x20)
  t147 = (v8091 >> (zext<64>(extract<7:0>(v8082)) & 0x3f))
  t148 = (v8098 ^ v8076)
  t149 = (v8105 * v8065)
  t150 = (v8050 ^ v8061)
  t151 = (v8138 + v8120)
  t152 = (v8112 ^ v8061)
  t153 = (v8155 ^ v8148)
  t154 = concat(0x0, ((v8169 == 0) ? 0x1 : 0x0))
  t155 = (v8186 ^ v8184)
  t156 = (v8188 * v8184)
  t157 = (v8199 >> 0x3c)
  t158 = (v8208 >> 0x20)
  t159 = (v8210 >> (zext<64>(extract<7:0>(v8201)) & 0x3f))
  t160 = (v8217 ^ v8195)
  t161 = (v8224 * v8184)
  t162 = (v8231 ^ v8061)
  t163 = (v8242 ^ v8235)
  t164 = concat(0x0, ((v8256 == 0) ? 0x1 : 0x0))
  t165 = (v8251 | v8164)
  t166 = concat(0x0, ((v8283 == 1) ? 0x1 : 0x0))
  t167 = (v7833 ^ v8287)
  t168 = (v8289 * v8287)
  t169 = (v8300 >> 0x3c)
  t170 = (v8309 >> 0x20)
  t171 = (v8311 >> (zext<64>(extract<7:0>(v8302)) & 0x3f))
  t172 = (v8318 ^ v8296)
  t173 = (v8325 * v8287)
  t174 = (v8332 ^ v8061)
  t175 = concat(0x0, ((v8358 == 0) ? 0x1 : 0x0))
  t176 = concat(0x0, ((v8358 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v8377)
  t178 = (v8400 ^ v8398)
  t179 = (v8402 * v8398)
  t180 = (v8413 >> 0x3c)
  t181 = (v8422 >> 0x20)
  t182 = (v8424 >> (zext<64>(extract<7:0>(v8415)) & 0x3f))
  t183 = (v8440 ^ v8438)
  t184 = (v8442 * v8438)
  t185 = (v8453 >> 0x3c)
  t186 = (v8462 >> 0x20)
  t187 = (v8464 >> (zext<64>(extract<7:0>(v8455)) & 0x3f))
  t188 = (v8431 ^ v8409)
  t189 = (v8478 * v8398)
  t190 = (v8471 ^ v8449)
  t191 = (v8489 * v8438)
  t192 = (v8485 ^ v8496)
  t193 = (v8507 ^ v8500)
  t194 = (v8518 ^ v8516)
  t195 = (v8520 * v8516)
  t196 = (v8531 >> 0x3c)
  t197 = (v8540 >> 0x20)
  t198 = (v8542 >> (zext<64>(extract<7:0>(v8533)) & 0x3f))
  t199 = (v8549 ^ v8527)
  t200 = (v8556 * v8516)
  t201 = (v8563 ^ v8496)
  t202 = (v8574 ^ v8567)
  t203 = (v8140 * v8385)
  t204 = (v8576 | v8509)
  t205 = concat(0x0, ((v8599 == 1) ? 0x1 : 0x0))
  t206 = (v8605 ^ v8603)
  t207 = (v8618 * v8603)
  t208 = (v8629 >> 0x3c)
  t209 = (v8638 >> 0x20)
  t210 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
  t211 = (v8647 ^ v8625)
  t212 = (v8654 * v8603)
  t213 = (v8661 ^ v8496)
  t214 = concat(0x0, ((v8687 == 1) ? 0x1 : 0x0))
  t215 = (v8695 ^ v8693)
  t216 = (v8697 * v8693)
  t217 = (v8708 >> 0x3c)
  t218 = (v8717 >> 0x20)
  t219 = (v8719 >> (zext<64>(extract<7:0>(v8710)) & 0x3f))
  t220 = zext<?>(v8733)
  t221 = (v8726 ^ v8704)
  t222 = (v8752 * v8693)
  t223 = (v8759 ^ v8496)
  t224 = (v8781 - v8583)
  t225 = (v8791 + v8783)
  t226 = (v8793 * v8734)
  t227 = (v8801 + v8583)
  t228 = (v8847 ^ v8843)
  t229 = (v8849 * v8843)
  t230 = (v8860 >> 0x3c)
  t231 = (v8869 >> 0x20)
  t232 = (v8871 >> (zext<64>(extract<7:0>(v8862)) & 0x3f))
  t233 = (v8887 ^ v8885)
  t234 = (v8891 * v8885)
  t235 = (v8902 >> 0x3c)
  t236 = (v8911 >> 0x20)
  t237 = (v8913 >> (zext<64>(extract<7:0>(v8904)) & 0x3f))
  t238 = (v8878 ^ v8856)
  t239 = (v8927 * v8843)
  t240 = (v8920 ^ v8898)
  t241 = (v8938 * v8885)
  t242 = (v8934 ^ v8945)
  t243 = (v8956 ^ v8949)
  t244 = (v8967 ^ v8965)
  t245 = (v8969 * v8965)
  t246 = (v8980 >> 0x3c)
  t247 = (v8989 >> 0x20)
  t248 = (v8991 >> (zext<64>(extract<7:0>(v8982)) & 0x3f))
  t249 = (v8998 ^ v8976)
  t250 = (v9005 * v8965)
  t251 = (v9012 ^ v8945)
  t252 = (v9023 ^ v9016)
  t253 = (v9034 ^ v9032)
  t254 = (v9036 * v9032)
  t255 = (v9047 >> 0x3c)
  t256 = (v9056 >> 0x20)
  t257 = (v9058 >> (zext<64>(extract<7:0>(v9049)) & 0x3f))
  t258 = (v9025 | v8958)
  t259 = (v9065 ^ v9043)
  t260 = (v9079 * v9032)
  t261 = (v9086 ^ v8945)
  t262 = (v9097 ^ v9090)
  t263 = (v9128 - v8835)
  t264 = (v9099 | v9072)
  t265 = concat(0x0, ((v9156 == 1) ? 0x1 : 0x0))
  t266 = (v9162 ^ v9160)
  t267 = (v9164 * v9160)
  t268 = (v9175 >> 0x3c)
  t269 = (v9184 >> 0x20)
  t270 = (v9186 >> (zext<64>(extract<7:0>(v9177)) & 0x3f))
  t271 = (v9193 ^ v9171)
  t272 = (v9200 * v9160)
  t273 = (v9207 ^ v8945)
  t274 = (v9229 - v8835)
  t275 = (v9231 - v9142)
  t276 = (v9247 + v9239)
  t277 = (v9259 ^ v9257)
  t278 = (v9261 * v9257)
  t279 = (v9272 >> 0x3c)
  t280 = (v9281 >> 0x20)
  t281 = (v9283 >> (zext<64>(extract<7:0>(v9274)) & 0x3f))
  t282 = (v9290 ^ v9268)
  t283 = (v9306 ^ v9304)
  t284 = (v9308 * v9304)
  t285 = (v9319 >> 0x3c)
  t286 = (v9328 >> 0x20)
  t287 = (v9330 >> (zext<64>(extract<7:0>(v9321)) & 0x3f))
  t288 = (v9297 * v9257)
  t289 = (v9337 ^ v9315)
  t290 = (v9348 * v9304)
  t291 = (v9344 ^ v9355)
  t292 = (v9368 ^ v9366)
  t293 = (v9370 * v9366)
  t294 = (v9381 >> 0x3c)
  t295 = (v9390 >> 0x20)
  t296 = (v9392 >> (zext<64>(extract<7:0>(v9383)) & 0x3f))
  t297 = (v9406 ^ v9359)
  t298 = (v9399 ^ v9377)
  t299 = (v9415 * v9366)
  t300 = (v9422 ^ v9355)
  t301 = (v9433 ^ v9426)
  t302 = zext<?>(v9442)
  t303 = (v9249 * v9443)
  t304 = (v9435 | v9408)
  t305 = concat(extract<63:8>(v9465), ((v9470 == 1) ? 0x1 : 0x0))
  t306 = (v9487 ^ v9474)
  t307 = (v9489 * v9474)
  t308 = (v9500 >> 0x3c)
  t309 = (v9509 >> 0x20)
  t310 = (v9511 >> (zext<64>(extract<7:0>(v9502)) & 0x3f))
  t311 = (v9518 ^ v9496)
  t312 = (v9525 * v9474)
  t313 = concat(0x0, (0x1 & ((v9470 == 1) ? 0x1 : 0x0)))
  t314 = (v9532 ^ v9355)
  t315 = concat(0x0, ((v9565 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v9572)
  t317 = (v9577 ^ v9575)
  t318 = (v9579 * v9575)
  t319 = (v9590 >> 0x3c)
  t320 = (v9599 >> 0x20)
  t321 = (v9601 >> (zext<64>(extract<7:0>(v9592)) & 0x3f))
  t322 = zext<?>(v9615)
  t323 = (v9608 ^ v9586)
  t324 = (v9634 * v9575)
  t325 = (v9641 ^ v9355)
  t326 = (v9663 - v8835)
  t327 = (v9665 - v9142)
  t328 = (v9684 - v9461)
  t329 = (v9700 + v9692)
  t330 = (v9702 * v9616)
  t331 = (v9142 + v9461)
  t332 = (v9714 + v8835)
  t333 = (v9727 + v9710)
  t334 = (v9743 - v9735)
  t335 = (v9757 ^ v9753)
  t336 = (v9759 * v9753)
  t337 = (v9770 >> 0x3c)
  t338 = (v9779 >> 0x20)
  t339 = (v9781 >> (zext<64>(extract<7:0>(v9772)) & 0x3f))
  t340 = (v9808 ^ v9795)
  t341 = (v9810 * v9795)
  t342 = (v9821 >> 0x3c)
  t343 = (v9830 >> 0x20)
  t344 = (v9832 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t345 = (v9788 ^ v9766)
  t346 = (v9846 * v9753)
  t347 = (v9839 ^ v9817)
  t348 = (v9857 * v9795)
  t349 = (v9853 ^ v9864)
  t350 = (v9875 ^ v9868)
  t351 = (v9886 ^ v9884)
  t352 = (v9888 * v9884)
  t353 = (v9899 >> 0x3c)
  t354 = (v9908 >> 0x20)
  t355 = (v9910 >> (zext<64>(extract<7:0>(v9901)) & 0x3f))
  t356 = (v9917 ^ v9895)
  t357 = (v9924 * v9884)
  t358 = (v9931 ^ v9864)
  t359 = (v9942 ^ v9935)
  t360 = (v9953 ^ v9951)
  t361 = (v9955 * v9951)
  t362 = (v9966 >> 0x3c)
  t363 = (v9975 >> 0x20)
  t364 = (v9977 >> (zext<64>(extract<7:0>(v9968)) & 0x3f))
  t365 = (v9944 | v9877)
  t366 = (v9984 ^ v9962)
  t367 = (v9998 * v9951)
  t368 = (v10005 ^ v9864)
  t369 = (v10016 ^ v10009)
  t370 = (v10018 | v9991)
  t371 = concat(0x0, ((v10056 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v10075)
  t373 = (v10038 | v10076)
  t374 = zext<?>(v10092)
  t375 = (v10093 - v9755)
  t376 = (v10097 * v10083)
  t377 = (v10105 + v9755)
  t378 = (v9755 ^ v10128)
  t379 = (v10130 * v10128)
  t380 = (v10141 >> 0x3c)
  t381 = (v10150 >> 0x20)
  t382 = (v10152 >> (zext<64>(extract<7:0>(v10143)) & 0x3f))
  t383 = (v10159 ^ v10137)
  t384 = (v10166 * v10128)
  t385 = (v10173 ^ v9864)
  t386 = (v10177 - v8835)
  t387 = (v10184 - v9142)
  t388 = (v10192 - v9461)
  t389 = (v10200 - v9710)
  t390 = (v10208 - v10040)
  t391 = (v10224 + v10216)
  t392 = (v10226 * v10076)
  t393 = (v8835 + v7550)
  t394 = (v10238 + v9714)
  t395 = (v10246 + v9710)
  t396 = (v10254 + v10040)
  t397 = (v10270 + v10262)
  t398 = (v10272 + v10234)
  t399 = (v10310 - v10303)
  t400 = (v10320 + v10312)
  t401 = (v10342 | v9115)
  t402 = (v10351 | v10083)
  t403 = (v10366 | v8378)
  t404 = (v10368 | v10375)
  t405 = (v10357 | v10377)
  t406 = (v10322 * v10384)
  t407 = (v10340 + v10391)
  t408 = (v10377 | v10353)
  t409 = (v10414 * v7696)
  t410 = (v10436 + v7753)
  t411 = (v10438 - v10432)
  t412 = (v10432 + v7655)
  t413 = (v10462 + v10454)
  t414 = (v10446 * v10355)
  t415 = (v10464 + v10472)
  t416 = (v10508 - v10510)
  t417 = (v10512 * v10384)
  t418 = (v10526 * v10090)
  t419 = (v10528 * v10476)
  t420 = (v10532 + v10090)
  t421 = (v10544 | v8171)
  t422 = (v10553 | v10546)
  t423 = (v10555 | v10364)
  t424 = (v10562 | v10353)
  t425 = (v10569 * v7734)
  t426 = (v10524 + v10510)
  t427 = (v10631 * v10629)
  t428 = (v10629 * v10608)
  t429 = (v10652 - v10576)
  t430 = (v10648 + v10654)
  t431 = (v10662 * v10375)
  t432 = (v10654 - v10670)
  t433 = (v11112 + v11105)
  t434 = (v10576 + v10633)
  t435 = (v11155 + v10670)
  t436 = (v11147 * v11171)
  t437 = (v11163 + v11173)
  t438 = (v11196 * v11198)
  t439 = (v11200 * v11171)
  t440 = (v11204 + v11198)
  t441 = (v11227 + v11229)
  t442 = (v11233 - v11231)
  t443 = (v11243 + v11235)
  t444 = (v11198 - v11231)
  t445 = (v11262 + v11255)
  t446 = (v11245 * v11278)
  t447 = (v11270 - v11280)
  t448 = (v11292 + v11284)
  t449 = (v11294 * v10353)
  t450 = (v11306 + v11280)
  t451 = (v11316 - v11308)
  t452 = (v11318 - v11302)
  t453 = (v11334 + v11326)
  t454 = (v11280 + v11231)
  t455 = (v11344 + v11302)
  t456 = (v11360 + v11352)
  t457 = (v11336 * v11370)
  t458 = (v11362 + v11372)
  t459 = (v11395 + v11227)
  t460 = (v11399 - v11401)
  t461 = (v11411 + v11403)
  t462 = (v11403 + v9211)
  t463 = (v11401 + v11431)
  t464 = (v11421 - v11431)
  t465 = (v11451 + v11443)
  t466 = (v11453 * v11461)
  t467 = (v11463 + v11435)
  t468 = (v11486 + v11397)
  t469 = (v11488 + v8763)
  t470 = (v11515 * v11517)
  t471 = (v11523 + v11519)
  t472 = (v11525 * v11278)
  t473 = (v11519 - v11533)
  t474 = (v11545 + v11537)
  t475 = (v11537 - v11555)
  t476 = (v11567 + v11559)
  t477 = (v11569 * v11461)
  t478 = (v11517 * v11581)
  t479 = (v11559 - v11577)
  t480 = (v11581 + v11587)
  t481 = (v11595 * v11370)
  t482 = (v11587 - v11603)
  t483 = (v11615 + v11607)
  t484 = (v11617 * v11171)
  t485 = (v11583 + v11395)
  t486 = (v11629 + v11533)
  t487 = (v11637 + v11555)
  t488 = (v11645 + v11577)
  t489 = (v11653 + v11603)
  t490 = (v11661 + v11625)
  t491 = (v11677 + v11669)
  t492 = (v11679 + v11019)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2050)
  t501 = extract<55:48>(v2050)
  t502 = extract<47:40>(v2050)
  t503 = extract<39:32>(v2050)
  t504 = extract<31:24>(v2050)
  t505 = extract<23:16>(v2050)
  t506 = extract<15:8>(v2050)
  t507 = extract<63:56>(v2056)
  t508 = extract<55:48>(v2056)
  t509 = extract<47:40>(v2056)
  t510 = extract<39:32>(v2056)
  t511 = extract<31:24>(v2056)
  t512 = extract<23:16>(v2056)
  t513 = extract<15:8>(v2056)
  t514 = extract<63:56>(v2048)
  t515 = extract<55:48>(v2048)
  t516 = extract<47:40>(v2048)
  t517 = extract<39:32>(v2048)
  t518 = extract<31:24>(v2048)
  t519 = extract<23:16>(v2048)
  t520 = extract<15:8>(v2048)
  t521 = extract<63:56>(v2049)
  t522 = extract<55:48>(v2049)
  t523 = extract<47:40>(v2049)
  t524 = extract<39:32>(v2049)
  t525 = extract<31:24>(v2049)
  t526 = extract<23:16>(v2049)
  t527 = extract<15:8>(v2049)
  t528 = extract<63:56>(v2055)
  t529 = extract<55:48>(v2055)
  t530 = extract<47:40>(v2055)
  t531 = extract<39:32>(v2055)
  t532 = extract<31:24>(v2055)
  t533 = extract<23:16>(v2055)
  t534 = extract<15:8>(v2055)
  t535 = extract<63:56>(v2054)
  t536 = extract<55:48>(v2054)
  t537 = extract<47:40>(v2054)
  t538 = extract<39:32>(v2054)
  t539 = extract<31:24>(v2054)
  t540 = extract<23:16>(v2054)
  t541 = extract<15:8>(v2054)
  t542 = extract<63:56>(v2051)
  t543 = extract<55:48>(v2051)
  t544 = extract<47:40>(v2051)
  t545 = extract<39:32>(v2051)
  t546 = extract<31:24>(v2051)
  t547 = extract<23:16>(v2051)
  t548 = extract<15:8>(v2051)
  t549 = extract<63:56>(v2247)
  t550 = extract<55:48>(v2247)
  t551 = extract<47:40>(v2247)
  t552 = extract<39:32>(v2247)
  t553 = extract<31:24>(v2247)
  t554 = extract<23:16>(v2247)
  t555 = extract<15:8>(v2247)
  t556 = extract<63:56>(v2058)
  t557 = extract<55:48>(v2058)
  t558 = extract<47:40>(v2058)
  t559 = extract<39:32>(v2058)
  t560 = extract<31:24>(v2058)
  t561 = extract<23:16>(v2058)
  t562 = extract<15:8>(v2058)
  t563 = extract<63:56>(v2053)
  t564 = extract<55:48>(v2053)
  t565 = extract<47:40>(v2053)
  t566 = extract<39:32>(v2053)
  t567 = extract<31:24>(v2053)
  t568 = extract<23:16>(v2053)
  t569 = extract<15:8>(v2053)
  t570 = extract<63:56>(v2057)
  t571 = extract<55:48>(v2057)
  t572 = extract<47:40>(v2057)
  t573 = extract<39:32>(v2057)
  t574 = extract<31:24>(v2057)
  t575 = extract<23:16>(v2057)
  t576 = extract<15:8>(v2057)
  t577 = extract<63:56>(v5548)
  t578 = extract<55:48>(v5548)
  t579 = extract<47:40>(v5548)
  t580 = extract<39:32>(v5548)
  t581 = extract<31:24>(v5548)
  t582 = extract<23:16>(v5548)
  t583 = extract<15:8>(v5548)
  t584 = (extract<31:0>(v5497) & 0x1)
  t585 = extract<63:56>(v5652)
  t586 = extract<55:48>(v5652)
  t587 = extract<47:40>(v5652)
  t588 = extract<39:32>(v5652)
  t589 = extract<31:24>(v5651)
  t590 = extract<23:16>(v5651)
  t591 = extract<15:8>(v5651)
  t592 = extract<63:56>(v5676)
  t593 = extract<55:48>(v5676)
  t594 = extract<47:40>(v5676)
  t595 = extract<39:32>(v5676)
  t596 = extract<31:24>(v5676)
  t597 = extract<23:16>(v5676)
  t598 = extract<15:8>(v5676)
  t599 = extract<63:56>(v5927)
  t600 = extract<55:48>(v5927)
  t601 = extract<47:40>(v5927)
  t602 = extract<39:32>(v5927)
  t603 = extract<31:24>(v5927)
  t604 = extract<23:16>(v5927)
  t605 = extract<15:8>(v5927)
  t606 = extract<63:56>(v5684)
  t607 = extract<55:48>(v5684)
  t608 = extract<47:40>(v5684)
  t609 = extract<39:32>(v5684)
  t610 = extract<31:24>(v5684)
  t611 = extract<23:16>(v5684)
  t612 = extract<15:8>(v5684)
  t613 = extract<63:56>(v6004)
  t614 = extract<55:48>(v6004)
  t615 = extract<47:40>(v6004)
  t616 = extract<39:32>(v6004)
  t617 = extract<31:24>(v6004)
  t618 = extract<23:16>(v6004)
  t619 = extract<15:8>(v6004)
  t620 = extract<63:56>(v6119)
  t621 = extract<55:48>(v6119)
  t622 = extract<47:40>(v6119)
  t623 = extract<39:32>(v6119)
  t624 = extract<31:24>(v6119)
  t625 = extract<23:16>(v6119)
  t626 = extract<15:8>(v6119)
  t627 = extract<63:56>(v6225)
  t628 = extract<55:48>(v6225)
  t629 = extract<47:40>(v6225)
  t630 = extract<39:32>(v6225)
  t631 = extract<31:24>(v6225)
  t632 = extract<23:16>(v6225)
  t633 = extract<15:8>(v6225)
  t634 = extract<63:56>(v6289)
  t635 = extract<55:48>(v6289)
  t636 = extract<47:40>(v6289)
  t637 = extract<39:32>(v6289)
  t638 = extract<31:24>(v6289)
  t639 = extract<23:16>(v6289)
  t640 = extract<15:8>(v6289)
  t641 = extract<63:56>(v6543)
  t642 = extract<55:48>(v6543)
  t643 = extract<47:40>(v6543)
  t644 = extract<39:32>(v6543)
  t645 = extract<31:24>(v6543)
  t646 = extract<23:16>(v6543)
  t647 = extract<15:8>(v6543)
  t648 = extract<63:56>(v6580)
  t649 = extract<55:48>(v6580)
  t650 = extract<47:40>(v6580)
  t651 = extract<39:32>(v6580)
  t652 = extract<31:24>(v6580)
  t653 = extract<23:16>(v6580)
  t654 = extract<15:8>(v6580)
  t655 = extract<31:0>((0x34 + v6025))
  t656 = (v6595 & 0x7fffffff)
  t657 = (v6600 - 0x34)
  t658 = (extract<31:0>(v6610) + extract<31:0>(v6632))
  t659 = (v6634 & 0x7fffffff)
  t660 = ((((v6626 == 1) ? 0x1 : 0x0) & ((v6671 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6659))
  t661 = zext<?>(v6699)
  t662 = extract<63:56>(v6986)
  t663 = extract<55:48>(v6986)
  t664 = extract<47:40>(v6986)
  t665 = extract<39:32>(v6986)
  t666 = extract<31:24>(v6986)
  t667 = extract<23:16>(v6986)
  t668 = extract<15:8>(v6986)
  t669 = (0x51f78859 * v5651)
  t670 = (v7085 + 0xb1ead108)
  t671 = extract<31:24>(v7090)
  t672 = extract<23:16>(v7090)
  t673 = extract<15:8>(v7090)
  t674 = (0x4c5ab173 * v5651)
  t675 = (v7183 + 0xa03e25df)
  t676 = extract<31:24>(v7188)
  t677 = extract<23:16>(v7188)
  t678 = extract<15:8>(v7188)
  t679 = extract<7:0>(v7188)
  t680 = extract<31:0>(v7225)
  t681 = (v7233 - 0x1)
  t682 = (v7236 - 0xfef18509)
  t683 = (v7253 * v5651)
  t684 = (v7264 + 0xfef1850a)
  t685 = extract<31:24>(v7269)
  t686 = extract<23:16>(v7269)
  t687 = extract<15:8>(v7269)
  t688 = (extract<31:0>(v7285) + 0x8f7e2693)
  t689 = (v7292 * v5651)
  t690 = (v7301 + 0x7081d96d)
  t691 = extract<31:24>(v7306)
  t692 = extract<23:16>(v7306)
  t693 = extract<15:8>(v7306)
  t694 = extract<7:0>(v7306)
  t695 = extract<63:56>(v7523)
  t696 = extract<55:48>(v7523)
  t697 = extract<47:40>(v7523)
  t698 = extract<39:32>(v7523)
  t699 = extract<31:24>(v7523)
  t700 = extract<23:16>(v7523)
  t701 = extract<15:8>(v7523)
  t702 = extract<63:56>(v7550)
  t703 = extract<55:48>(v7550)
  t704 = extract<47:40>(v7550)
  t705 = extract<39:32>(v7550)
  t706 = extract<31:24>(v7550)
  t707 = extract<23:16>(v7550)
  t708 = extract<15:8>(v7550)
  t709 = extract<63:56>(v7696)
  t710 = extract<55:48>(v7696)
  t711 = extract<47:40>(v7696)
  t712 = extract<39:32>(v7696)
  t713 = extract<31:24>(v7696)
  t714 = extract<23:16>(v7696)
  t715 = extract<15:8>(v7696)
  t716 = extract<63:56>(v7717)
  t717 = extract<55:48>(v7717)
  t718 = extract<47:40>(v7717)
  t719 = extract<39:32>(v7717)
  t720 = extract<31:24>(v7717)
  t721 = extract<23:16>(v7717)
  t722 = extract<15:8>(v7717)
  t723 = extract<63:56>(v7734)
  t724 = extract<55:48>(v7734)
  t725 = extract<47:40>(v7734)
  t726 = extract<39:32>(v7734)
  t727 = extract<31:24>(v7734)
  t728 = extract<23:16>(v7734)
  t729 = extract<15:8>(v7734)
  t730 = extract<63:56>(v7753)
  t731 = extract<55:48>(v7753)
  t732 = extract<47:40>(v7753)
  t733 = extract<39:32>(v7753)
  t734 = extract<31:24>(v7753)
  t735 = extract<23:16>(v7753)
  t736 = extract<15:8>(v7753)
  t737 = extract<63:56>(v7766)
  t738 = extract<55:48>(v7766)
  t739 = extract<47:40>(v7766)
  t740 = extract<39:32>(v7766)
  t741 = extract<31:24>(v7766)
  t742 = extract<23:16>(v7766)
  t743 = extract<15:8>(v7766)
  t744 = extract<63:56>(v7779)
  t745 = extract<55:48>(v7779)
  t746 = extract<47:40>(v7779)
  t747 = extract<39:32>(v7779)
  t748 = extract<31:24>(v7779)
  t749 = extract<23:16>(v7779)
  t750 = extract<15:8>(v7779)
  t751 = extract<63:56>(v7792)
  t752 = extract<55:48>(v7792)
  t753 = extract<47:40>(v7792)
  t754 = extract<39:32>(v7792)
  t755 = extract<31:24>(v7792)
  t756 = extract<23:16>(v7792)
  t757 = extract<15:8>(v7792)
  t758 = extract<63:56>(v7805)
  t759 = extract<55:48>(v7805)
  t760 = extract<47:40>(v7805)
  t761 = extract<39:32>(v7805)
  t762 = extract<31:24>(v7805)
  t763 = extract<23:16>(v7805)
  t764 = extract<15:8>(v7805)
  t765 = extract<63:56>(v7818)
  t766 = extract<55:48>(v7818)
  t767 = extract<47:40>(v7818)
  t768 = extract<39:32>(v7818)
  t769 = extract<31:24>(v7818)
  t770 = extract<23:16>(v7818)
  t771 = extract<15:8>(v7818)
  t772 = extract<63:56>(v8120)
  t773 = extract<55:48>(v8120)
  t774 = extract<47:40>(v8120)
  t775 = extract<39:32>(v8120)
  t776 = extract<31:24>(v8120)
  t777 = extract<23:16>(v8120)
  t778 = extract<15:8>(v8120)
  t779 = (v8336 - v8343)
  t780 = (extract<31:0>(v8375) & extract<31:0>(v8285))
  t781 = extract<63:56>(v8378)
  t782 = extract<55:48>(v8378)
  t783 = extract<47:40>(v8378)
  t784 = extract<39:32>(v8378)
  t785 = extract<31:24>(v8377)
  t786 = extract<23:16>(v8377)
  t787 = extract<15:8>(v8377)
  t788 = extract<63:56>(v7831)
  t789 = extract<55:48>(v7831)
  t790 = extract<47:40>(v7831)
  t791 = extract<39:32>(v7831)
  t792 = extract<31:24>(v7831)
  t793 = extract<23:16>(v7831)
  t794 = extract<15:8>(v7831)
  t795 = (v8665 - v8672)
  t796 = (extract<31:0>(v8691) & extract<31:0>(v8601))
  t797 = extract<63:56>(v8734)
  t798 = extract<55:48>(v8734)
  t799 = extract<47:40>(v8734)
  t800 = extract<39:32>(v8734)
  t801 = extract<31:24>(v8733)
  t802 = extract<23:16>(v8733)
  t803 = extract<15:8>(v8733)
  t804 = extract<63:56>(v8763)
  t805 = extract<55:48>(v8763)
  t806 = extract<47:40>(v8763)
  t807 = extract<39:32>(v8763)
  t808 = extract<31:24>(v8763)
  t809 = extract<23:16>(v8763)
  t810 = extract<15:8>(v8763)
  t811 = extract<63:56>(v9211)
  t812 = extract<55:48>(v9211)
  t813 = extract<47:40>(v9211)
  t814 = extract<39:32>(v9211)
  t815 = extract<31:24>(v9211)
  t816 = extract<23:16>(v9211)
  t817 = extract<15:8>(v9211)
  t818 = (extract<31:0>(v9158) & 0x1)
  t819 = extract<63:56>(v9443)
  t820 = extract<55:48>(v9443)
  t821 = extract<47:40>(v9443)
  t822 = extract<39:32>(v9443)
  t823 = extract<31:24>(v9442)
  t824 = extract<23:16>(v9442)
  t825 = extract<15:8>(v9442)
  t826 = (v9543 - v9550)
  t827 = (0x1 & ((v9470 == 1) ? 0x1 : 0x0))
  t828 = zext<?>(v9571)
  t829 = (extract<31:0>(v9569) & v9572)
  t830 = extract<63:56>(v9616)
  t831 = extract<55:48>(v9616)
  t832 = extract<47:40>(v9616)
  t833 = extract<39:32>(v9616)
  t834 = extract<31:24>(v9615)
  t835 = extract<23:16>(v9615)
  t836 = extract<15:8>(v9615)
  t837 = extract<63:56>(v9645)
  t838 = extract<55:48>(v9645)
  t839 = extract<47:40>(v9645)
  t840 = extract<39:32>(v9645)
  t841 = extract<31:24>(v9645)
  t842 = extract<23:16>(v9645)
  t843 = extract<15:8>(v9645)
  t844 = extract<63:56>(v9142)
  t845 = extract<55:48>(v9142)
  t846 = extract<47:40>(v9142)
  t847 = extract<39:32>(v9142)
  t848 = extract<31:24>(v9142)
  t849 = extract<23:16>(v9142)
  t850 = extract<15:8>(v9142)
  t851 = extract<63:56>(v9714)
  t852 = extract<55:48>(v9714)
  t853 = extract<47:40>(v9714)
  t854 = extract<39:32>(v9714)
  t855 = extract<31:24>(v9714)
  t856 = extract<23:16>(v9714)
  t857 = extract<15:8>(v9714)
  t858 = (extract<31:0>(v10073) & 0x1)
  t859 = (extract<31:0>(v10090) * 0x8e3d6ad5)
  t860 = extract<63:56>(v10109)
  t861 = extract<55:48>(v10109)
  t862 = extract<47:40>(v10109)
  t863 = extract<39:32>(v10109)
  t864 = extract<31:24>(v10109)
  t865 = extract<23:16>(v10109)
  t866 = extract<15:8>(v10109)
  t867 = extract<63:56>(v10280)
  t868 = extract<55:48>(v10280)
  t869 = extract<47:40>(v10280)
  t870 = extract<39:32>(v10280)
  t871 = extract<31:24>(v10280)
  t872 = extract<23:16>(v10280)
  t873 = extract<15:8>(v10280)
  t874 = extract<63:56>(v10395)
  t875 = extract<55:48>(v10395)
  t876 = extract<47:40>(v10395)
  t877 = extract<39:32>(v10395)
  t878 = extract<31:24>(v10395)
  t879 = extract<23:16>(v10395)
  t880 = extract<15:8>(v10395)
  t881 = extract<63:56>(v10353)
  t882 = extract<55:48>(v10353)
  t883 = extract<47:40>(v10353)
  t884 = extract<39:32>(v10353)
  t885 = extract<31:24>(v10353)
  t886 = extract<23:16>(v10353)
  t887 = extract<15:8>(v10353)
  t888 = extract<63:56>(v10355)
  t889 = extract<55:48>(v10355)
  t890 = extract<47:40>(v10355)
  t891 = extract<39:32>(v10355)
  t892 = extract<31:24>(v10355)
  t893 = extract<23:16>(v10355)
  t894 = extract<15:8>(v10355)
  t895 = extract<63:56>(v10489)
  t896 = extract<55:48>(v10489)
  t897 = extract<47:40>(v10489)
  t898 = extract<39:32>(v10489)
  t899 = extract<31:24>(v10489)
  t900 = extract<23:16>(v10489)
  t901 = extract<15:8>(v10489)
  t902 = extract<63:56>(v10610)
  t903 = extract<55:48>(v10610)
  t904 = extract<47:40>(v10610)
  t905 = extract<39:32>(v10610)
  t906 = extract<31:24>(v10610)
  t907 = extract<23:16>(v10610)
  t908 = extract<15:8>(v10610)
  t909 = extract<63:56>(v10633)
  t910 = extract<55:48>(v10633)
  t911 = extract<47:40>(v10633)
  t912 = extract<39:32>(v10633)
  t913 = extract<31:24>(v10633)
  t914 = extract<23:16>(v10633)
  t915 = extract<15:8>(v10633)
  t916 = extract<63:56>(v11019)
  t917 = extract<55:48>(v11019)
  t918 = extract<47:40>(v11019)
  t919 = extract<39:32>(v11019)
  t920 = extract<31:24>(v11019)
  t921 = extract<23:16>(v11019)
  t922 = extract<15:8>(v11019)
  t923 = extract<63:56>(v11032)
  t924 = extract<55:48>(v11032)
  t925 = extract<47:40>(v11032)
  t926 = extract<39:32>(v11032)
  t927 = extract<31:24>(v11032)
  t928 = extract<23:16>(v11032)
  t929 = extract<15:8>(v11032)
  t930 = extract<63:56>(v11045)
  t931 = extract<55:48>(v11045)
  t932 = extract<47:40>(v11045)
  t933 = extract<39:32>(v11045)
  t934 = extract<31:24>(v11045)
  t935 = extract<23:16>(v11045)
  t936 = extract<15:8>(v11045)
  t937 = extract<63:56>(v11058)
  t938 = extract<55:48>(v11058)
  t939 = extract<47:40>(v11058)
  t940 = extract<39:32>(v11058)
  t941 = extract<31:24>(v11058)
  t942 = extract<23:16>(v11058)
  t943 = extract<15:8>(v11058)
  t944 = extract<63:56>(v11071)
  t945 = extract<55:48>(v11071)
  t946 = extract<47:40>(v11071)
  t947 = extract<39:32>(v11071)
  t948 = extract<31:24>(v11071)
  t949 = extract<23:16>(v11071)
  t950 = extract<15:8>(v11071)
  t951 = extract<63:56>(v10536)
  t952 = extract<55:48>(v10536)
  t953 = extract<47:40>(v10536)
  t954 = extract<39:32>(v10536)
  t955 = extract<31:24>(v10536)
  t956 = extract<23:16>(v10536)
  t957 = extract<15:8>(v10536)
  t958 = extract<63:56>(v11177)
  t959 = extract<55:48>(v11177)
  t960 = extract<47:40>(v11177)
  t961 = extract<39:32>(v11177)
  t962 = extract<31:24>(v11177)
  t963 = extract<23:16>(v11177)
  t964 = extract<15:8>(v11177)
  t965 = extract<63:56>(v11208)
  t966 = extract<55:48>(v11208)
  t967 = extract<47:40>(v11208)
  t968 = extract<39:32>(v11208)
  t969 = extract<31:24>(v11208)
  t970 = extract<23:16>(v11208)
  t971 = extract<15:8>(v11208)
  t972 = extract<63:56>(v11376)
  t973 = extract<55:48>(v11376)
  t974 = extract<47:40>(v11376)
  t975 = extract<39:32>(v11376)
  t976 = extract<31:24>(v11376)
  t977 = extract<23:16>(v11376)
  t978 = extract<15:8>(v11376)
  t979 = extract<63:56>(v11467)
  t980 = extract<55:48>(v11467)
  t981 = extract<47:40>(v11467)
  t982 = extract<39:32>(v11467)
  t983 = extract<31:24>(v11467)
  t984 = extract<23:16>(v11467)
  t985 = extract<15:8>(v11467)
  t986 = extract<63:56>(v11496)
  t987 = extract<55:48>(v11496)
  t988 = extract<47:40>(v11496)
  t989 = extract<39:32>(v11496)
  t990 = extract<31:24>(v11496)
  t991 = extract<23:16>(v11496)
  t992 = extract<15:8>(v11496)
  t993 = extract<7:0>(v11777)
  t994 = (0x2 * extract<7:0>(v11777))
  t995 = (0x3 * extract<7:0>(v11777))
  t996 = (0x4 * extract<7:0>(v11777))
  t997 = (0x5 * extract<7:0>(v11777))
  t998 = (0x6 * extract<7:0>(v11777))
  t999 = (0x7 * extract<7:0>(v11777))
  t1000 = (0x8 * extract<7:0>(v11777))
  t1001 = (0x9 * extract<7:0>(v11777))
  t1002 = (0xa * extract<7:0>(v11777))
  t1003 = (0xb * extract<7:0>(v11777))
  t1004 = (0xc * extract<7:0>(v11777))
  t1005 = (0xd * extract<7:0>(v11777))
  t1006 = (0xe * extract<7:0>(v11777))
  t1007 = (0xf * extract<7:0>(v11777))
  t1008 = (0x10 * extract<7:0>(v11777))
  t1009 = (0x11 * extract<7:0>(v11777))
  t1010 = (0x12 * extract<7:0>(v11777))
  t1011 = (0x13 * extract<7:0>(v11777))
  t1012 = (0x14 * extract<7:0>(v11777))
  t1013 = (0x15 * extract<7:0>(v11777))
  t1014 = (0x16 * extract<7:0>(v11777))
  t1015 = (0x17 * extract<7:0>(v11777))
  t1016 = (0x18 * extract<7:0>(v11777))
  t1017 = (0x19 * extract<7:0>(v11777))
  t1018 = (0x1a * extract<7:0>(v11777))
  t1019 = (0x1b * extract<7:0>(v11777))
  t1020 = (0x1c * extract<7:0>(v11777))
  t1021 = (0x1d * extract<7:0>(v11777))
  t1022 = (0x1e * extract<7:0>(v11777))
  t1023 = (0x1f * extract<7:0>(v11777))
  t1024 = (0x20 * extract<7:0>(v11777))
  t1025 = (0x21 * extract<7:0>(v11777))
  t1026 = (0x22 * extract<7:0>(v11777))
  t1027 = (0x23 * extract<7:0>(v11777))
  t1028 = (0x24 * extract<7:0>(v11777))
  t1029 = (0x25 * extract<7:0>(v11777))
  t1030 = (0x26 * extract<7:0>(v11777))
  t1031 = (0x27 * extract<7:0>(v11777))
  t1032 = (0x28 * extract<7:0>(v11777))
  t1033 = (0x29 * extract<7:0>(v11777))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815d4460: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806917e3: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1806917eb: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2742;

    // 0x1806917f3: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x1806917fb: mov rax, rsi
    rax = v2833;

    // 0x18069180d: mov r8, rax
    r8 = v2837;

    // 0x180691817: mov rcx, r8
    rcx = v2855;

    // 0x18069181e: mov rdi, r8
    rdi = v2855;

    // 0x180691832: mov r10, rax
    r10 = v2837;

    // 0x18069183c: mov rcx, r10
    rcx = v2895;

    // 0x180691843: mov r11, r10
    r11 = v2895;

    // 0x18069187d: mov r8, rbx
    r8 = v2829;

    // 0x180691880: xor r8, r10
    r8 = v2974;

    // 0x180691887: mov rcx, r8
    rcx = v2985;

    // 0x18069188e: mov r9, r8
    r9 = v2985;

    // 0x1806918a5: mov r14, rbx
    r14 = v2829;

    // 0x1806918a8: xor r14, r11
    r14 = v3021;

    // 0x1806918af: mov rcx, r14
    rcx = v3032;

    // 0x1806918b6: mov r8, r14
    r8 = v3032;

    // 0x1806918d8: mov r11, rbx
    r11 = v2829;

    // 0x1806918e3: xor r11, r10
    r11 = v3083;

    // 0x1806918ea: mov rcx, r11
    rcx = v3105;

    // 0x1806918f1: mov r14, r11
    r14 = v3105;

    // 0x180691908: mov r15, rcx
    r15 = v3136;

    // 0x180691946: mov r11, rbx
    r11 = v2829;

    // 0x180691949: xor r11, r10
    r11 = v3210;

    // 0x180691950: mov rcx, r11
    rcx = v3221;

    // 0x180691957: mov r14, r11
    r14 = v3221;

    // 0x180691994: mov r10, rax
    r10 = v2837;

    // 0x18069199e: mov rcx, r10
    rcx = v3315;

    // 0x1806919a5: mov r11, r10
    r11 = v3315;

    // 0x1806919c6: mov rbx, rcx
    rbx = v3364;

    // 0x1806919db: mov r10, rax
    r10 = v2837;

    // 0x1806919e5: mov rcx, r10
    rcx = v3395;

    // 0x1806919ec: mov r11, r10
    r11 = v3395;

    // 0x180691a30: mov rcx, rax
    rcx = v3487;

    // 0x180691a37: mov r11, rax
    r11 = v3487;

    // 0x180691a6b: mov rbp, qword ptr [r12 + 0x1b0]
    rbp = v2770;

    // 0x180691ab5: mov r8, rsi
    r8 = v2833;

    // 0x180691abf: mov rcx, r8
    rcx = v3649;

    // 0x180691ac6: mov r9, r8
    r9 = v3649;

    // 0x180691ae1: mov r10, rsi
    r10 = v2833;

    // 0x180691aeb: mov rcx, r10
    rcx = v3700;

    // 0x180691af2: mov rdi, r10
    rdi = v3700;

    // 0x180691b1d: mov r11, rsi
    r11 = v2833;

    // 0x180691b27: mov rcx, r11
    rcx = v3767;

    // 0x180691b2e: mov r9, r11
    r9 = v3767;

    // 0x180691b4c: mov r11, rsi
    r11 = v2833;

    // 0x180691b56: mov rcx, r11
    rcx = v3825;

    // 0x180691b5d: mov r14, r11
    r14 = v3825;

    // 0x180691b77: mov r8, rcx
    r8 = v3863;

    // 0x180691bb9: mov r9, rsi
    r9 = v2833;

    // 0x180691bc3: mov rcx, r9
    rcx = v3957;

    // 0x180691bca: mov rdi, r9
    rdi = v3957;

    // 0x180691be5: mov r11, rsi
    r11 = v2833;

    // 0x180691bef: mov rcx, r11
    rcx = v4008;

    // 0x180691bf6: mov r8, r11
    r8 = v4008;

    // 0x180691c14: mov r11, rsi
    r11 = v2833;

    // 0x180691c1e: mov rcx, r11
    rcx = v4066;

    // 0x180691c25: mov r14, r11
    r14 = v4066;

    // 0x180691c64: sub r9, rdx
    r9 = v4149;

    // 0x180691c67: imul r9, rbx
    r9 = v4151;

    // 0x180691c7c: mov r14, rsi
    r14 = v2833;

    // 0x180691c86: mov rcx, r14
    rcx = v4183;

    // 0x180691c8d: mov r15, r14
    r15 = v4183;

    // 0x180691cbe: mov r11, rcx
    r11 = v4253;

    // 0x180691cd0: mov rdi, rsi
    rdi = v2833;

    // 0x180691cda: mov rcx, rdi
    rcx = v4284;

    // 0x180691ce1: mov r10, rdi
    r10 = v4284;

    // 0x180691cfd: add r9, rdx
    r9 = v4159;

    // 0x180691d00: mov rax, r10
    rax = v4324;

    // 0x180691d2e: add rdx, r9
    rdx = v4342;

    // 0x180691d3b: mov r8, rsi
    r8 = v2833;

    // 0x180691d45: mov rcx, r8
    rcx = v4423;

    // 0x180691d4c: mov rax, r8
    rax = v4423;

    // 0x180691d63: mov r9, rsi
    r9 = v2833;

    // 0x180691d6d: mov rcx, r9
    rcx = v4470;

    // 0x180691d74: mov r14, r9
    r14 = v4470;

    // 0x180691d96: mov r8, rsi
    r8 = v2833;

    // 0x180691da0: mov rcx, r8
    rcx = v4532;

    // 0x180691da7: mov r9, r8
    r9 = v4532;

    // 0x180691de2: mov r9, rsi
    r9 = v2833;

    // 0x180691dec: mov rcx, r9
    rcx = v4615;

    // 0x180691df3: mov r14, r9
    r14 = v4615;

    // 0x180691e30: imul r14, r8
    r14 = v4700;

    // 0x180691e46: mov r11, r13
    r11 = v2831;

    // 0x180691e49: mov r15, r13
    r15 = v2831;

    // 0x180691e53: mov rcx, r15
    rcx = v4736;

    // 0x180691e5a: mov r9, r15
    r9 = v4736;

    // 0x180691e64: mov r8, r12
    r8 = v2673;

    // 0x180691e78: mov rcx, r13
    rcx = v4776;

    // 0x180691e7f: mov rbp, r13
    rbp = v4776;

    // 0x180691eb6: mov r12, r11
    r12 = v4725;

    // 0x180691ec0: mov rcx, r12
    rcx = v4865;

    // 0x180691ec7: mov r13, r12
    r13 = v4865;

    // 0x180691ef2: mov r13, r11
    r13 = v4725;

    // 0x180691efc: mov rcx, r13
    rcx = v4932;

    // 0x180691f03: mov rbp, r13
    rbp = v4932;

    // 0x180691f3f: mov rcx, rsi
    rcx = v5013;

    // 0x180691f46: mov r10, rsi
    r10 = v5013;

    // 0x180691f62: mov rcx, r10
    rcx = v5053;

    // 0x180691f96: mov r10, qword ptr [rsp + 0x30]
    r10 = v3565;

    // 0x180691fb8: mov rbp, r8
    rbp = v4765;

    // 0x180691fbb: mov r8, qword ptr [r8 + 8]
    r8 = v2059;

    // 0x180691fc9: mov r9, r8
    r9 = v5169;

    // 0x180691fcc: xor r9, rdi
    r9 = t1;

    // 0x180691fcf: imul r9, rdi
    r9 = t2;

    // 0x180691fd3: mov rcx, r9
    rcx = v5182;

    // 0x180691fd6: shr rcx, 0x3c
    rcx = t3;

    // 0x180691fda: mov rsi, r9
    rsi = v5182;

    // 0x180691fdd: shr rsi, 0x20
    rsi = t4;

    // 0x180691fe1: shr rsi, cl
    rsi = t5;

    // 0x180691fee: mov r12, r8
    r12 = v5169;

    // 0x180691ff1: xor r12, r15
    r12 = t6;

    // 0x180691ff4: imul r12, r15
    r12 = t7;

    // 0x180691ff8: mov rcx, r12
    rcx = v5222;

    // 0x180691ffb: shr rcx, 0x3c
    rcx = t8;

    // 0x180691fff: mov r13, r12
    r13 = v5222;

    // 0x180692002: shr r13, 0x20
    r13 = t9;

    // 0x180692006: shr r13, cl
    r13 = t10;

    // 0x180692009: xor rsi, r9
    rsi = t11;

    // 0x18069200c: imul rsi, rdi
    rsi = t12;

    // 0x180692010: xor r13, r12
    r13 = t13;

    // 0x180692013: imul r13, r15
    r13 = t14;

    // 0x180692017: xor r13, rsi
    r13 = t15;

    // 0x180692024: xor rdi, r13
    rdi = t16;

    // 0x180692031: mov r15, r8
    r15 = v5169;

    // 0x180692034: xor r15, r9
    r15 = t17;

    // 0x180692037: imul r15, r9
    r15 = t18;

    // 0x18069203b: mov rcx, r15
    rcx = v5300;

    // 0x18069203e: shr rcx, 0x3c
    rcx = t19;

    // 0x180692042: mov r12, r15
    r12 = v5300;

    // 0x180692045: shr r12, 0x20
    r12 = t20;

    // 0x180692049: shr r12, cl
    r12 = t21;

    // 0x18069204c: xor r12, r15
    r12 = t22;

    // 0x18069204f: imul r12, r9
    r12 = t23;

    // 0x180692053: xor r12, rsi
    r12 = t24;

    // 0x180692060: xor r15, r12
    r15 = t25;

    // 0x18069206d: mov r12, r8
    r12 = v5169;

    // 0x180692070: xor r12, r9
    r12 = t26;

    // 0x180692073: imul r12, r9
    r12 = t27;

    // 0x180692077: mov rcx, r12
    rcx = v5367;

    // 0x18069207a: shr rcx, 0x3c
    rcx = t28;

    // 0x18069207e: mov r13, r12
    r13 = v5367;

    // 0x180692081: shr r13, 0x20
    r13 = t29;

    // 0x180692085: shr r13, cl
    r13 = t30;

    // 0x180692088: or r15, rdi
    r15 = t31;

    // 0x18069208b: xor r13, r12
    r13 = t32;

    // 0x18069208e: imul r13, r9
    r13 = t33;

    // 0x180692092: xor r13, rsi
    r13 = t34;

    // 0x18069209f: xor rcx, r13
    rcx = t35;

    // 0x1806920ac: lea rdi, [r14 + rax]
    rdi = v4708;

    // 0x1806920c9: imul r9, r10
    r9 = v5458;

    // 0x1806920d0: or rcx, r15
    rcx = t36;

    // 0x1806920d3: sete r10b
    r10 = t37;

    // 0x1806920e1: xor r8, r12
    r8 = t38;

    // 0x1806920e4: imul r8, r12
    r8 = t39;

    // 0x1806920e8: mov rcx, r8
    rcx = v5508;

    // 0x1806920eb: shr rcx, 0x3c
    rcx = t40;

    // 0x1806920ef: mov r11, r8
    r11 = v5508;

    // 0x1806920f2: shr r11, 0x20
    r11 = t41;

    // 0x1806920f6: shr r11, cl
    r11 = t42;

    // 0x1806920f9: xor r11, r8
    r11 = t43;

    // 0x1806920fc: imul r11, r12
    r11 = t44;

    // 0x180692100: xor r11, rsi
    r11 = t45;

    // 0x18069210b: mov rcx, r11
    rcx = v5548;

    // 0x18069210e: sub rcx, rdx
    rcx = t46;

    // 0x180692111: sub rcx, r14
    rcx = t47;

    // 0x180692114: sub rcx, rax
    rcx = v5576;

    // 0x180692117: sub rcx, r9
    rcx = t48;

    // 0x180692124: add rax, rcx
    rax = t49;

    // 0x180692127: mov r15, rbp
    r15 = v5167;

    // 0x18069212a: mov rcx, qword ptr [rbp]
    rcx = v2710;

    // 0x180692146: and r10d, ebx
    r10 = t50;

    // 0x180692149: imul rax, r10
    rax = t51;

    // 0x18069214d: mov rsi, r10
    rsi = v5652;

    // 0x180692155: add rcx, rax
    rcx = t52;

    // 0x180692158: mov r14, rcx
    r14 = v5676;

    // 0x180692160: mov r13, qword ptr [rbp + 0x198]
    r13 = v2729;

    // 0x18069218c: mov rax, qword ptr [rbp + 0x38]
    rax = v2050;

    // 0x180692190: sub rax, rdi
    rax = t53;

    // 0x180692193: mov r10, rdi
    r10 = v5760;

    // 0x180692196: mov rcx, qword ptr [rsp + 0x20]
    rcx = v3567;

    // 0x1806921a7: mov r8, r9
    r8 = v5785;

    // 0x1806921db: or rdx, r8
    rdx = v5829;

    // 0x1806921e6: sub rdx, rcx
    rdx = v5877;

    // 0x1806921e9: sub rax, rcx
    rax = v5769;

    // 0x1806921ec: lea rbp, [rcx + r10]
    rbp = v5777;

    // 0x1806921f0: mov r10, qword ptr [rsp + 0x40]
    r10 = v4131;

    // 0x1806921f5: imul rdx, r10
    rdx = v5885;

    // 0x1806921fc: sub rax, rdx
    rax = t54;

    // 0x1806921ff: mov r8, rsi
    r8 = v5663;

    // 0x180692202: or r8, qword ptr [rsp + 0x48]
    r8 = t55;

    // 0x18069220c: or r8, qword ptr [rsp + 0x18]
    r8 = t56;

    // 0x180692211: mov rbx, qword ptr [rsp + 0x10]
    rbx = v4253;

    // 0x180692216: mov rdx, rbx
    rdx = v5952;

    // 0x180692219: mov rsi, qword ptr [rsp + 8]
    rsi = v5108;

    // 0x18069221e: or rdx, rsi
    rdx = v5956;

    // 0x180692221: or rdx, r8
    rdx = v5945;

    // 0x180692224: imul rax, rdx
    rax = t57;

    // 0x180692228: mov r11, qword ptr [rsp + 0x30]
    r11 = v3565;

    // 0x180692236: mov rdi, r13
    rdi = v5697;

    // 0x18069223c: add rax, rbp
    rax = t58;

    // 0x18069223f: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x180692248: mov r12, qword ptr [r15 + 0x78]
    r12 = v2048;

    // 0x18069224c: mov rbp, qword ptr [r15 + 0x80]
    rbp = v2049;

    // 0x18069225a: mov r14, r12
    r14 = v6025;

    // 0x18069225d: sub r14, rdi
    r14 = t59;

    // 0x18069226e: mov rax, qword ptr [rsp + 0x90]
    rax = v3917;

    // 0x180692278: or rax, qword ptr [rsp + 0xa8]
    rax = v3606;

    // 0x180692280: or rax, rbx
    rax = v5952;

    // 0x180692283: or rax, r8
    rax = v5945;

    // 0x180692286: or rax, rsi
    rax = v6101;

    // 0x180692289: imul rax, r14
    rax = t60;

    // 0x18069228d: add rax, rdi
    rax = t61;

    // 0x180692294: sub rbp, r9
    rbp = t62;

    // 0x180692297: mov rax, qword ptr [rsp + 0x20]
    rax = v3567;

    // 0x1806922aa: mov r14, r11
    r14 = v5976;

    // 0x1806922b3: sub rcx, rax
    rcx = v6163;

    // 0x1806922c3: lea rcx, [rax + r9]
    rcx = v5785;

    // 0x1806922c7: sub rbp, rax
    rbp = v6138;

    // 0x1806922ca: imul rdi, r10
    rdi = v6181;

    // 0x1806922ce: mov r11, r10
    r11 = v5903;

    // 0x1806922d4: sub rbp, rdi
    rbp = t63;

    // 0x1806922d7: imul rbp, rdx
    rbp = t64;

    // 0x1806922db: add rbp, rcx
    rbp = t65;

    // 0x1806922f6: or rax, qword ptr [rsp + 0x38]
    rax = v5652;

    // 0x180692305: imul rcx, rax
    rcx = t66;

    // 0x180692313: add rdi, rcx
    rdi = t67;

    // 0x180692316: imul rdi, qword ptr [r15 + 0x120]
    rdi = t68;

    // 0x18069231e: mov rcx, qword ptr [rsp + 0x68]
    rcx = v4725;

    // 0x180692323: mov rsi, rcx
    rsi = v6293;

    // 0x18069232b: mov r9, qword ptr [rsp + 0xc8]
    r9 = v3277;

    // 0x180692357: mov rbp, qword ptr [rsp + 0xd8]
    rbp = v2829;

    // 0x18069235f: add rbp, rdx
    rbp = v6315;

    // 0x180692371: mov r9, qword ptr [rsp + 0xb0]
    r9 = v3536;

    // 0x18069239a: mov r8, rcx
    r8 = v6293;

    // 0x1806923a4: imul r10, rbp
    r10 = v6327;

    // 0x1806923ab: add r8, rdx
    r8 = v6396;

    // 0x1806923ae: add rdx, r13
    rdx = v5697;

    // 0x1806923b1: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4253;

    // 0x1806923ba: sub rdx, rdi
    rdx = v6427;

    // 0x1806923bd: imul rdx, qword ptr [rsp + 0x18]
    rdx = v6441;

    // 0x1806923c3: sub r8, rdi
    r8 = v6419;

    // 0x1806923cc: sub rbp, rdi
    rbp = v6469;

    // 0x1806923d5: mov rcx, rbp
    rcx = v6477;

    // 0x1806923d8: sub rcx, r8
    rcx = v6489;

    // 0x1806923de: imul rcx, qword ptr [rsp + 0x50]
    rcx = t69;

    // 0x1806923e4: add rdi, rsi
    rdi = v6321;

    // 0x1806923ea: add rdi, rdx
    rdi = v6449;

    // 0x1806923ed: add rdi, r8
    rdi = v6527;

    // 0x1806923f0: add rdi, rcx
    rdi = t70;

    // 0x180692404: imul rcx, rax
    rcx = t71;

    // 0x180692412: add rax, rcx
    rax = t72;

    // 0x180692415: mov r10, r15
    r10 = v5610;

    // 0x180692418: imul rax, qword ptr [r15 + 0x178]
    rax = t73;

    // 0x180692427: lea eax, [r12 + 0x34]
    rax = t74;

    // 0x180692431: and eax, ecx
    rax = t75;

    // 0x180692433: mov rcx, r12
    rcx = v6025;

    // 0x180692436: shr rcx, 0x1f
    rcx = t76;

    // 0x18069243f: setb dl
    rdx = t77;

    // 0x180692442: add ecx, edx
    rcx = t78;

    // 0x180692444: mov rsi, rcx
    rsi = v6635;

    // 0x180692447: shl rsi, 0x1f
    rsi = t79;

    // 0x18069244b: or rax, rsi
    rax = t80;

    // 0x18069244e: shr r12, 0x3e
    r12 = t81;

    // 0x180692458: sete cl
    rcx = t82;

    // 0x18069245b: and dl, cl
    rdx = t83;

    // 0x18069245d: add dl, r12b
    rdx = t84;

    // 0x18069246a: and rcx, rax
    rcx = t85;

    // 0x18069246d: movzx eax, dl
    rax = t86;

    // 0x180692470: shl rax, 0x3e
    rax = t87;

    // 0x180692474: or rcx, rax
    rcx = t88;

    // 0x180692477: mov r9, qword ptr [rsp + 0x60]
    r9 = v5612;

    // 0x18069247c: mov rdx, r9
    rdx = v6717;

    // 0x18069247f: sub rdx, rcx
    rdx = t89;

    // 0x18069248c: add rax, rdx
    rax = t90;

    // 0x18069248f: add rax, qword ptr [rsp + 0xe8]
    rax = t91;

    // 0x180692497: mov r8, qword ptr [rsp + 0x20]
    r8 = v3567;

    // 0x1806924a0: add rax, rcx
    rax = v6710;

    // 0x1806924c2: mov rsi, qword ptr [rsp + 0x58]
    rsi = v6012;

    // 0x1806924c7: mov rcx, rsi
    rcx = v6780;

    // 0x1806924ca: sub rcx, rax
    rcx = t92;

    // 0x1806924cd: add rcx, rdx
    rcx = t93;

    // 0x1806924ec: add r8, rsi
    r8 = v6780;

    // 0x18069250d: sub r9, rax
    r9 = t94;

    // 0x180692510: add rdi, r9
    rdi = t95;

    // 0x180692519: sub rcx, rdi
    rcx = v6792;

    // 0x180692526: add r12, rcx
    r12 = t96;

    // 0x180692529: add r9, qword ptr [rsp + 0x98]
    r9 = t97;

    // 0x180692531: imul r12, qword ptr [rsp + 0x18]
    r12 = v6872;

    // 0x180692537: sub r9, rdi
    r9 = v6880;

    // 0x18069253a: sub r9, r12
    r9 = t98;

    // 0x180692547: add rcx, r9
    rcx = t99;

    // 0x18069254a: add rdi, rax
    rdi = v6753;

    // 0x18069254d: add rdi, r12
    rdi = t100;

    // 0x180692556: add rdi, rcx
    rdi = v6926;

    // 0x180692563: sub rax, rdi
    rax = t101;

    // 0x180692566: mov rbp, qword ptr [rsp + 0x48]
    rbp = v5466;

    // 0x18069256b: imul rax, rbp
    rax = v6948;

    // 0x18069256f: add rax, rdi
    rax = t102;

    // 0x18069257c: sub rcx, rax
    rcx = t103;

    // 0x18069257f: mov rsi, qword ptr [rsp + 0x38]
    rsi = v5652;

    // 0x180692584: imul rcx, rsi
    rcx = t104;

    // 0x180692588: add rcx, rax
    rcx = t105;

    // 0x1806925b5: mov r14, qword ptr [rsp + 0x70]
    r14 = v5777;

    // 0x1806925dd: imul r9d, esi
    r9 = t106;

    // 0x1806925e1: add r9d, r14d
    r9 = t107;

    // 0x180692614: mov r9, rsi
    r9 = v6980;

    // 0x180692617: imul edi, r9d
    rdi = t108;

    // 0x18069261b: add edi, eax
    rdi = t109;

    // 0x180692633: add rdx, qword ptr [rsp + 0x80]
    rdx = t110;

    // 0x18069263b: mov edi, edx
    rdi = t111;

    // 0x18069263d: sub edi, ecx
    rdi = t112;

    // 0x180692641: sub edi, eax
    rdi = t113;

    // 0x180692643: mov rax, rsi
    rax = v6980;

    // 0x180692646: imul edi, eax
    rdi = t114;

    // 0x180692649: add edi, ecx
    rdi = t115;

    // 0x180692652: shr rdx, 0x20
    rdx = t116;

    // 0x180692656: add edx, 0x8f7e2693
    rdx = t117;

    // 0x18069265c: imul edx, eax
    rdx = t118;

    // 0x18069265f: add edx, 0x7081d96d
    rdx = t119;

    // 0x18069267d: add rax, rbx
    rax = v7333;

    // 0x180692680: imul rax, qword ptr [rsp + 0x40]
    rax = v7335;

    // 0x180692693: sub rbx, rcx
    rbx = v7347;

    // 0x1806926a3: imul rdx, qword ptr [rsp + 0x18]
    rdx = v7371;

    // 0x1806926b5: sub rbx, r11
    rbx = v7383;

    // 0x1806926c5: imul rsi, rbp
    rsi = v7413;

    // 0x1806926d9: imul rdi, r9
    rdi = t120;

    // 0x1806926e0: add r8, rcx
    r8 = v7447;

    // 0x1806926e6: add r8, r11
    r8 = v7463;

    // 0x1806926ec: add r8, rdi
    r8 = t121;

    // 0x1806926f9: add rax, r8
    rax = t122;

    // 0x1806926fc: add rax, qword ptr [rsp + 0x78]
    rax = t123;

    // 0x180692701: mov r12, r10
    r12 = v6578;

    // 0x18069270b: pop rbp
    rbp = v2057;

    // 0x180a7d5d9: mov rbp, rsp
    rbp = v7528;

    // 0x180a7d5e3: mov rax, qword ptr [r12]
    rax = v5684;

    // 0x180a7d5ee: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a7d5fa: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v6834;

    // 0x180a7d615: mov r14, qword ptr [r12 + 0x1a0]
    r14 = t124;

    // 0x180a7d644: imul rdx, rsi
    rdx = v7628;

    // 0x180a7d648: mov rbx, rsi
    rbx = v7595;

    // 0x180a7d677: mov rax, qword ptr [r12 + 0x78]
    rax = v6119;

    // 0x180a7d67c: add rax, rcx
    rax = t125;

    // 0x180a7d690: imul rax, r14
    rax = t126;

    // 0x180a7d69b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6543;

    // 0x180a7d6a3: add rcx, rax
    rcx = t127;

    // 0x180a7d6aa: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a7d6b3: mov rax, qword ptr [r12 + 0x38]
    rax = v6004;

    // 0x180a7d6bc: mov rax, qword ptr [r12 + 0x80]
    rax = v6225;

    // 0x180a7d6c8: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180a7d6d4: mov rax, qword ptr [r12 + 0x120]
    rax = v6289;

    // 0x180a7d6e3: mov rax, qword ptr [r12 + 0x178]
    rax = v6580;

    // 0x180a7d6f2: mov r15, qword ptr [r12 + 0x198]
    r15 = v6986;

    // 0x180a7d6fa: mov rax, qword ptr [r12 + 0x1a8]
    rax = t128;

    // 0x180a7d712: mov rdx, rcx
    rdx = v7835;

    // 0x180a7d725: mov rdi, rdx
    rdi = v7874;

    // 0x180a7d72c: or r11, rdi
    r11 = v7841;

    // 0x180a7d75a: add r11, rcx
    r11 = v7947;

    // 0x180a7d767: mov rdi, rax
    rdi = v7833;

    // 0x180a7d76a: xor rdi, rdx
    rdi = t129;

    // 0x180a7d76d: imul rdi, rdx
    rdi = t130;

    // 0x180a7d771: mov rcx, rdi
    rcx = v7974;

    // 0x180a7d774: shr rcx, 0x3c
    rcx = t131;

    // 0x180a7d778: mov r10, rdi
    r10 = v7974;

    // 0x180a7d77b: shr r10, 0x20
    r10 = t132;

    // 0x180a7d77f: shr r10, cl
    r10 = t133;

    // 0x180a7d78c: mov r9, rax
    r9 = v7833;

    // 0x180a7d78f: xor r9, r8
    r9 = t134;

    // 0x180a7d792: imul r9, r8
    r9 = t135;

    // 0x180a7d796: mov rcx, r9
    rcx = v8014;

    // 0x180a7d799: shr rcx, 0x3c
    rcx = t136;

    // 0x180a7d79d: mov rsi, r9
    rsi = v8014;

    // 0x180a7d7a0: shr rsi, 0x20
    rsi = t137;

    // 0x180a7d7a4: shr rsi, cl
    rsi = t138;

    // 0x180a7d7a7: xor r10, rdi
    r10 = t139;

    // 0x180a7d7aa: imul r10, rdx
    r10 = t140;

    // 0x180a7d7ae: xor rsi, r9
    rsi = t141;

    // 0x180a7d7b1: imul rsi, r8
    rsi = t142;

    // 0x180a7d7bf: mov rdi, rax
    rdi = v7833;

    // 0x180a7d7c2: xor rdi, rdx
    rdi = t143;

    // 0x180a7d7c5: imul rdi, rdx
    rdi = t144;

    // 0x180a7d7c9: mov rcx, rdi
    rcx = v8076;

    // 0x180a7d7cc: shr rcx, 0x3c
    rcx = t145;

    // 0x180a7d7d0: mov r9, rdi
    r9 = v8076;

    // 0x180a7d7d3: shr r9, 0x20
    r9 = t146;

    // 0x180a7d7d7: shr r9, cl
    r9 = t147;

    // 0x180a7d7da: xor r9, rdi
    r9 = t148;

    // 0x180a7d7dd: imul r9, rdx
    r9 = t149;

    // 0x180a7d7e1: imul r11, rbx
    r11 = v7955;

    // 0x180a7d7e5: xor r10, rsi
    r10 = t150;

    // 0x180a7d7f9: add rdx, r10
    rdx = t151;

    // 0x180a7d7fc: xor r9, rsi
    r9 = t152;

    // 0x180a7d80b: xor r8, r9
    r8 = t153;

    // 0x180a7d80e: setne cl
    rcx = t154;

    // 0x180a7d822: mov r9, rax
    r9 = v7833;

    // 0x180a7d825: xor r9, rdi
    r9 = t155;

    // 0x180a7d828: imul r9, rdi
    r9 = t156;

    // 0x180a7d82c: mov rcx, r9
    rcx = v8195;

    // 0x180a7d82f: shr rcx, 0x3c
    rcx = t157;

    // 0x180a7d833: mov r10, r9
    r10 = v8195;

    // 0x180a7d836: shr r10, 0x20
    r10 = t158;

    // 0x180a7d83a: shr r10, cl
    r10 = t159;

    // 0x180a7d83d: xor r10, r9
    r10 = t160;

    // 0x180a7d840: imul r10, rdi
    r10 = t161;

    // 0x180a7d844: xor r10, rsi
    r10 = t162;

    // 0x180a7d853: xor rcx, r10
    rcx = t163;

    // 0x180a7d856: setne dil
    rdi = t164;

    // 0x180a7d863: or rcx, r8
    rcx = t165;

    // 0x180a7d866: sete dil
    rdi = t166;

    // 0x180a7d874: xor rax, r8
    rax = t167;

    // 0x180a7d877: imul rax, r8
    rax = t168;

    // 0x180a7d87b: mov rcx, rax
    rcx = v8296;

    // 0x180a7d87e: shr rcx, 0x3c
    rcx = t169;

    // 0x180a7d882: mov r9, rax
    r9 = v8296;

    // 0x180a7d885: shr r9, 0x20
    r9 = t170;

    // 0x180a7d889: shr r9, cl
    r9 = t171;

    // 0x180a7d88c: xor r9, rax
    r9 = t172;

    // 0x180a7d88f: imul r9, r8
    r9 = t173;

    // 0x180a7d893: xor r9, rsi
    r9 = t174;

    // 0x180a7d8a5: setne cl
    rcx = t175;

    // 0x180a7d8b4: sete al
    rax = t176;

    // 0x180a7d8b7: and eax, edi
    rax = t177;

    // 0x180a7d8b9: mov rbx, rax
    rbx = v8378;

    // 0x180a7d8ca: mov r8, r15
    r8 = v7831;

    // 0x180a7d8cd: xor r8, rdi
    r8 = t178;

    // 0x180a7d8d0: imul r8, rdi
    r8 = t179;

    // 0x180a7d8d4: mov rcx, r8
    rcx = v8409;

    // 0x180a7d8d7: shr rcx, 0x3c
    rcx = t180;

    // 0x180a7d8db: mov rsi, r8
    rsi = v8409;

    // 0x180a7d8de: shr rsi, 0x20
    rsi = t181;

    // 0x180a7d8e2: shr rsi, cl
    rsi = t182;

    // 0x180a7d8ef: mov r10, r15
    r10 = v7831;

    // 0x180a7d8f2: xor r10, r9
    r10 = t183;

    // 0x180a7d8f5: imul r10, r9
    r10 = t184;

    // 0x180a7d8f9: mov rcx, r10
    rcx = v8449;

    // 0x180a7d8fc: shr rcx, 0x3c
    rcx = t185;

    // 0x180a7d900: mov rax, r10
    rax = v8449;

    // 0x180a7d903: shr rax, 0x20
    rax = t186;

    // 0x180a7d907: shr rax, cl
    rax = t187;

    // 0x180a7d90a: xor rsi, r8
    rsi = t188;

    // 0x180a7d90d: imul rsi, rdi
    rsi = t189;

    // 0x180a7d911: xor rax, r10
    rax = t190;

    // 0x180a7d914: imul rax, r9
    rax = t191;

    // 0x180a7d918: xor rsi, rax
    rsi = t192;

    // 0x180a7d925: xor rdi, rsi
    rdi = t193;

    // 0x180a7d932: mov r8, r15
    r8 = v7831;

    // 0x180a7d935: xor r8, rsi
    r8 = t194;

    // 0x180a7d938: imul r8, rsi
    r8 = t195;

    // 0x180a7d93c: mov rcx, r8
    rcx = v8527;

    // 0x180a7d93f: shr rcx, 0x3c
    rcx = t196;

    // 0x180a7d943: mov r9, r8
    r9 = v8527;

    // 0x180a7d946: shr r9, 0x20
    r9 = t197;

    // 0x180a7d94a: shr r9, cl
    r9 = t198;

    // 0x180a7d94d: xor r9, r8
    r9 = t199;

    // 0x180a7d950: imul r9, rsi
    r9 = t200;

    // 0x180a7d954: xor r9, rax
    r9 = t201;

    // 0x180a7d961: xor rcx, r9
    rcx = t202;

    // 0x180a7d964: imul rdx, rbx
    rdx = t203;

    // 0x180a7d96a: or rcx, rdi
    rcx = t204;

    // 0x180a7d96d: sete sil
    rsi = t205;

    // 0x180a7d97b: mov r8, r15
    r8 = v7831;

    // 0x180a7d982: xor r8, rdi
    r8 = t206;

    // 0x180a7d985: imul r8, rdi
    r8 = t207;

    // 0x180a7d989: mov rcx, r8
    rcx = v8625;

    // 0x180a7d98c: shr rcx, 0x3c
    rcx = t208;

    // 0x180a7d990: mov r9, r8
    r9 = v8625;

    // 0x180a7d993: shr r9, 0x20
    r9 = t209;

    // 0x180a7d997: shr r9, cl
    r9 = t210;

    // 0x180a7d99a: xor r9, r8
    r9 = t211;

    // 0x180a7d99d: imul r9, rdi
    r9 = t212;

    // 0x180a7d9a1: xor r9, rax
    r9 = t213;

    // 0x180a7d9b3: sete dil
    rdi = t214;

    // 0x180a7d9b7: mov r9, rdi
    r9 = v8689;

    // 0x180a7d9c4: mov r8, r15
    r8 = v7831;

    // 0x180a7d9c7: xor r8, rdi
    r8 = t215;

    // 0x180a7d9ca: imul r8, rdi
    r8 = t216;

    // 0x180a7d9ce: mov rcx, r8
    rcx = v8704;

    // 0x180a7d9d1: shr rcx, 0x3c
    rcx = t217;

    // 0x180a7d9d5: mov r10, r8
    r10 = v8704;

    // 0x180a7d9d8: shr r10, 0x20
    r10 = t218;

    // 0x180a7d9dc: shr r10, cl
    r10 = t219;

    // 0x180a7d9df: and r9d, esi
    r9 = t220;

    // 0x180a7d9e6: xor r10, r8
    r10 = t221;

    // 0x180a7d9e9: imul r10, rdi
    r10 = t222;

    // 0x180a7d9ed: xor r10, rax
    r10 = t223;

    // 0x180a7d9f7: mov rax, r10
    rax = v8763;

    // 0x180a7d9fa: sub rax, rdx
    rax = t224;

    // 0x180a7da07: add rsi, rax
    rsi = t225;

    // 0x180a7da0a: imul rsi, r9
    rsi = t226;

    // 0x180a7da24: add rsi, rdx
    rsi = t227;

    // 0x180a7da31: mov rdx, qword ptr [rbp - 8]
    rdx = v7753;

    // 0x180a7da35: mov r9, rdx
    r9 = v8845;

    // 0x180a7da38: xor r9, rdi
    r9 = t228;

    // 0x180a7da3b: imul r9, rdi
    r9 = t229;

    // 0x180a7da3f: mov rcx, r9
    rcx = v8856;

    // 0x180a7da42: shr rcx, 0x3c
    rcx = t230;

    // 0x180a7da46: mov r8, r9
    r8 = v8856;

    // 0x180a7da49: shr r8, 0x20
    r8 = t231;

    // 0x180a7da4d: shr r8, cl
    r8 = t232;

    // 0x180a7da5a: mov rbx, rdx
    rbx = v8845;

    // 0x180a7da5d: mov r15, rdx
    r15 = v8845;

    // 0x180a7da60: xor rbx, r10
    rbx = t233;

    // 0x180a7da63: imul rbx, r10
    rbx = t234;

    // 0x180a7da67: mov rcx, rbx
    rcx = v8898;

    // 0x180a7da6a: shr rcx, 0x3c
    rcx = t235;

    // 0x180a7da6e: mov rdx, rbx
    rdx = v8898;

    // 0x180a7da71: shr rdx, 0x20
    rdx = t236;

    // 0x180a7da75: shr rdx, cl
    rdx = t237;

    // 0x180a7da78: xor r8, r9
    r8 = t238;

    // 0x180a7da7b: imul r8, rdi
    r8 = t239;

    // 0x180a7da7f: xor rdx, rbx
    rdx = t240;

    // 0x180a7da82: imul rdx, r10
    rdx = t241;

    // 0x180a7da86: xor r8, rdx
    r8 = t242;

    // 0x180a7da93: xor rdi, r8
    rdi = t243;

    // 0x180a7daa0: mov r9, r15
    r9 = v8889;

    // 0x180a7daa3: xor r9, r8
    r9 = t244;

    // 0x180a7daa6: imul r9, r8
    r9 = t245;

    // 0x180a7daaa: mov rcx, r9
    rcx = v8976;

    // 0x180a7daad: shr rcx, 0x3c
    rcx = t246;

    // 0x180a7dab1: mov r10, r9
    r10 = v8976;

    // 0x180a7dab4: shr r10, 0x20
    r10 = t247;

    // 0x180a7dab8: shr r10, cl
    r10 = t248;

    // 0x180a7dabb: xor r10, r9
    r10 = t249;

    // 0x180a7dabe: imul r10, r8
    r10 = t250;

    // 0x180a7dac2: xor r10, rdx
    r10 = t251;

    // 0x180a7dacf: xor r8, r10
    r8 = t252;

    // 0x180a7dadc: mov r10, r15
    r10 = v8889;

    // 0x180a7dadf: xor r10, r9
    r10 = t253;

    // 0x180a7dae2: imul r10, r9
    r10 = t254;

    // 0x180a7dae6: mov rcx, r10
    rcx = v9043;

    // 0x180a7dae9: shr rcx, 0x3c
    rcx = t255;

    // 0x180a7daed: mov rbx, r10
    rbx = v9043;

    // 0x180a7daf0: shr rbx, 0x20
    rbx = t256;

    // 0x180a7daf4: shr rbx, cl
    rbx = t257;

    // 0x180a7daf7: or r8, rdi
    r8 = t258;

    // 0x180a7dafa: xor rbx, r10
    rbx = t259;

    // 0x180a7dafd: imul rbx, r9
    rbx = t260;

    // 0x180a7db01: xor rbx, rdx
    rbx = t261;

    // 0x180a7db0e: xor rcx, rbx
    rcx = t262;

    // 0x180a7db28: sub r9, rsi
    r9 = t263;

    // 0x180a7db2b: imul r9, rdi
    r9 = v9130;

    // 0x180a7db2f: mov rbx, r9
    rbx = v9138;

    // 0x180a7db35: or rcx, r8
    rcx = t264;

    // 0x180a7db38: sete r13b
    r13 = t265;

    // 0x180a7db46: mov r8, r15
    r8 = v8889;

    // 0x180a7db49: xor r8, rdi
    r8 = t266;

    // 0x180a7db4c: imul r8, rdi
    r8 = t267;

    // 0x180a7db50: mov rcx, r8
    rcx = v9171;

    // 0x180a7db53: shr rcx, 0x3c
    rcx = t268;

    // 0x180a7db57: mov r9, r8
    r9 = v9171;

    // 0x180a7db5a: shr r9, 0x20
    r9 = t269;

    // 0x180a7db5e: shr r9, cl
    r9 = t270;

    // 0x180a7db61: xor r9, r8
    r9 = t271;

    // 0x180a7db64: imul r9, rdi
    r9 = t272;

    // 0x180a7db68: xor r9, rdx
    r9 = t273;

    // 0x180a7db72: mov rcx, r9
    rcx = v9211;

    // 0x180a7db75: sub rcx, rsi
    rcx = t274;

    // 0x180a7db78: sub rcx, rbx
    rcx = t275;

    // 0x180a7db85: add r15, rcx
    r15 = t276;

    // 0x180a7db92: mov rdx, r14
    rdx = v7597;

    // 0x180a7db95: xor rdx, r8
    rdx = t277;

    // 0x180a7db98: imul rdx, r8
    rdx = t278;

    // 0x180a7db9c: mov rcx, rdx
    rcx = v9268;

    // 0x180a7db9f: shr rcx, 0x3c
    rcx = t279;

    // 0x180a7dba3: mov rdi, rdx
    rdi = v9268;

    // 0x180a7dba6: shr rdi, 0x20
    rdi = t280;

    // 0x180a7dbaa: shr rdi, cl
    rdi = t281;

    // 0x180a7dbad: xor rdi, rdx
    rdi = t282;

    // 0x180a7dbba: mov r10, r14
    r10 = v7597;

    // 0x180a7dbbd: xor r10, r9
    r10 = t283;

    // 0x180a7dbc0: imul r10, r9
    r10 = t284;

    // 0x180a7dbc4: mov rcx, r10
    rcx = v9315;

    // 0x180a7dbc7: shr rcx, 0x3c
    rcx = t285;

    // 0x180a7dbcb: mov rdx, r10
    rdx = v9315;

    // 0x180a7dbce: shr rdx, 0x20
    rdx = t286;

    // 0x180a7dbd2: shr rdx, cl
    rdx = t287;

    // 0x180a7dbd5: imul rdi, r8
    rdi = t288;

    // 0x180a7dbd9: xor rdx, r10
    rdx = t289;

    // 0x180a7dbdc: imul rdx, r9
    rdx = t290;

    // 0x180a7dbe0: xor rdi, rdx
    rdi = t291;

    // 0x180a7dbed: mov r9, r14
    r9 = v7597;

    // 0x180a7dbf0: xor r9, r8
    r9 = t292;

    // 0x180a7dbf3: imul r9, r8
    r9 = t293;

    // 0x180a7dbf7: mov rcx, r9
    rcx = v9377;

    // 0x180a7dbfa: shr rcx, 0x3c
    rcx = t294;

    // 0x180a7dbfe: mov r10, r9
    r10 = v9377;

    // 0x180a7dc01: shr r10, 0x20
    r10 = t295;

    // 0x180a7dc05: shr r10, cl
    r10 = t296;

    // 0x180a7dc12: xor rcx, rdi
    rcx = t297;

    // 0x180a7dc15: xor r10, r9
    r10 = t298;

    // 0x180a7dc18: imul r10, r8
    r10 = t299;

    // 0x180a7dc1c: xor r10, rdx
    r10 = t300;

    // 0x180a7dc29: xor rdi, r10
    rdi = t301;

    // 0x180a7dc2c: and r13d, eax
    r13 = t302;

    // 0x180a7dc33: imul r15, r13
    r15 = t303;

    // 0x180a7dc37: or rdi, rcx
    rdi = t304;

    // 0x180a7dc3a: sete dil
    rdi = t305;

    // 0x180a7dc4c: mov r9, r14
    r9 = v7597;

    // 0x180a7dc4f: xor r9, r8
    r9 = t306;

    // 0x180a7dc52: imul r9, r8
    r9 = t307;

    // 0x180a7dc56: mov rcx, r9
    rcx = v9496;

    // 0x180a7dc59: shr rcx, 0x3c
    rcx = t308;

    // 0x180a7dc5d: mov r10, r9
    r10 = v9496;

    // 0x180a7dc60: shr r10, 0x20
    r10 = t309;

    // 0x180a7dc64: shr r10, cl
    r10 = t310;

    // 0x180a7dc67: xor r10, r9
    r10 = t311;

    // 0x180a7dc6a: imul r10, r8
    r10 = t312;

    // 0x180a7dc6e: and al, dil
    rax = t313;

    // 0x180a7dc71: xor r10, rdx
    r10 = t314;

    // 0x180a7dc83: sete dil
    rdi = t315;

    // 0x180a7dc87: mov r9, rdi
    r9 = v9567;

    // 0x180a7dc8a: movzx eax, al
    rax = t316;

    // 0x180a7dc97: mov r8, r14
    r8 = v7597;

    // 0x180a7dc9a: xor r8, rdi
    r8 = t317;

    // 0x180a7dc9d: imul r8, rdi
    r8 = t318;

    // 0x180a7dca1: mov rcx, r8
    rcx = v9586;

    // 0x180a7dca4: shr rcx, 0x3c
    rcx = t319;

    // 0x180a7dca8: mov r10, r8
    r10 = v9586;

    // 0x180a7dcab: shr r10, 0x20
    r10 = t320;

    // 0x180a7dcaf: shr r10, cl
    r10 = t321;

    // 0x180a7dcb2: and r9d, eax
    r9 = t322;

    // 0x180a7dcb9: xor r10, r8
    r10 = t323;

    // 0x180a7dcbc: imul r10, rdi
    r10 = t324;

    // 0x180a7dcc0: xor r10, rdx
    r10 = t325;

    // 0x180a7dcca: mov rax, r10
    rax = v9645;

    // 0x180a7dccd: sub rax, rsi
    rax = t326;

    // 0x180a7dcd7: sub rax, rbx
    rax = t327;

    // 0x180a7dcda: sub rax, r15
    rax = t328;

    // 0x180a7dce7: add rdi, rax
    rdi = t329;

    // 0x180a7dcea: imul rdi, r9
    rdi = t330;

    // 0x180a7dcee: lea rax, [rbx + r15]
    rax = t331;

    // 0x180a7dcf6: add rax, rsi
    rax = t332;

    // 0x180a7dcf9: add rax, rdi
    rax = t333;

    // 0x180a7dd06: sub rbx, rax
    rbx = t334;

    // 0x180a7dd13: mov r13, qword ptr [rbp - 0x20]
    r13 = v7779;

    // 0x180a7dd17: mov r10, r13
    r10 = v9755;

    // 0x180a7dd1a: xor r10, rdx
    r10 = t335;

    // 0x180a7dd1d: imul r10, rdx
    r10 = t336;

    // 0x180a7dd21: mov rcx, r10
    rcx = v9766;

    // 0x180a7dd24: shr rcx, 0x3c
    rcx = t337;

    // 0x180a7dd28: mov r8, r10
    r8 = v9766;

    // 0x180a7dd2b: shr r8, 0x20
    r8 = t338;

    // 0x180a7dd2f: shr r8, cl
    r8 = t339;

    // 0x180a7dd43: mov r12, r13
    r12 = v9755;

    // 0x180a7dd46: xor r12, r14
    r12 = t340;

    // 0x180a7dd49: imul r12, r14
    r12 = t341;

    // 0x180a7dd4d: mov rcx, r12
    rcx = v9817;

    // 0x180a7dd50: shr rcx, 0x3c
    rcx = t342;

    // 0x180a7dd54: mov rax, r12
    rax = v9817;

    // 0x180a7dd57: shr rax, 0x20
    rax = t343;

    // 0x180a7dd5b: shr rax, cl
    rax = t344;

    // 0x180a7dd5e: xor r8, r10
    r8 = t345;

    // 0x180a7dd61: imul r8, rdx
    r8 = t346;

    // 0x180a7dd65: xor rax, r12
    rax = t347;

    // 0x180a7dd68: imul rax, r14
    rax = t348;

    // 0x180a7dd6c: xor r8, rax
    r8 = t349;

    // 0x180a7dd79: xor rdx, r8
    rdx = t350;

    // 0x180a7dd86: mov r10, r13
    r10 = v9755;

    // 0x180a7dd89: xor r10, r8
    r10 = t351;

    // 0x180a7dd8c: imul r10, r8
    r10 = t352;

    // 0x180a7dd90: mov rcx, r10
    rcx = v9895;

    // 0x180a7dd93: shr rcx, 0x3c
    rcx = t353;

    // 0x180a7dd97: mov r14, r10
    r14 = v9895;

    // 0x180a7dd9a: shr r14, 0x20
    r14 = t354;

    // 0x180a7dd9e: shr r14, cl
    r14 = t355;

    // 0x180a7dda1: xor r14, r10
    r14 = t356;

    // 0x180a7dda4: imul r14, r8
    r14 = t357;

    // 0x180a7dda8: xor r14, rax
    r14 = t358;

    // 0x180a7ddb5: xor r8, r14
    r8 = t359;

    // 0x180a7ddc2: mov r14, r13
    r14 = v9755;

    // 0x180a7ddc5: xor r14, r10
    r14 = t360;

    // 0x180a7ddc8: imul r14, r10
    r14 = t361;

    // 0x180a7ddcc: mov rcx, r14
    rcx = v9962;

    // 0x180a7ddcf: shr rcx, 0x3c
    rcx = t362;

    // 0x180a7ddd3: mov r12, r14
    r12 = v9962;

    // 0x180a7ddd6: shr r12, 0x20
    r12 = t363;

    // 0x180a7ddda: shr r12, cl
    r12 = t364;

    // 0x180a7dddd: or r8, rdx
    r8 = t365;

    // 0x180a7dde0: xor r12, r14
    r12 = t366;

    // 0x180a7dde3: imul r12, r10
    r12 = t367;

    // 0x180a7dde7: xor r12, rax
    r12 = t368;

    // 0x180a7ddf4: xor rcx, r12
    rcx = t369;

    // 0x180a7ddf7: mov r10, qword ptr [rbp - 0x18]
    r10 = v7595;

    // 0x180a7ddfe: mov r12, qword ptr [rbp - 0x50]
    r12 = v7576;

    // 0x180a7de09: imul rbx, r9
    rbx = v9745;

    // 0x180a7de0f: or rcx, r8
    rcx = t370;

    // 0x180a7de21: sete dl
    rdx = t371;

    // 0x180a7de24: and edx, r10d
    rdx = t372;

    // 0x180a7de27: or r9, rdx
    r9 = t373;

    // 0x180a7de2a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7805;

    // 0x180a7de31: imul ecx, r10d, 0x8e3d6ad5
    rcx = t374;

    // 0x180a7de38: sub rcx, r13
    rcx = t375;

    // 0x180a7de3b: imul rcx, r9
    rcx = t376;

    // 0x180a7de3f: add rcx, r13
    rcx = t377;

    // 0x180a7de50: xor r13, r11
    r13 = t378;

    // 0x180a7de53: imul r13, r11
    r13 = t379;

    // 0x180a7de57: mov rcx, r13
    rcx = v10137;

    // 0x180a7de5a: shr rcx, 0x3c
    rcx = t380;

    // 0x180a7de5e: mov r14, r13
    r14 = v10137;

    // 0x180a7de61: shr r14, 0x20
    r14 = t381;

    // 0x180a7de65: shr r14, cl
    r14 = t382;

    // 0x180a7de68: xor r14, r13
    r14 = t383;

    // 0x180a7de6b: imul r14, r11
    r14 = t384;

    // 0x180a7de6f: xor r14, rax
    r14 = t385;

    // 0x180a7de72: sub r14, rsi
    r14 = t386;

    // 0x180a7de75: sub r14, qword ptr [rbp - 0x98]
    r14 = t387;

    // 0x180a7de7c: sub r14, r15
    r14 = t388;

    // 0x180a7de7f: sub r14, rdi
    r14 = t389;

    // 0x180a7de82: sub r14, rbx
    r14 = t390;

    // 0x180a7de8f: add rax, r14
    rax = t391;

    // 0x180a7de92: imul rax, rdx
    rax = t392;

    // 0x180a7de96: add rsi, qword ptr [rbp - 0x88]
    rsi = t393;

    // 0x180a7de9d: add rsi, qword ptr [rbp - 0x10]
    rsi = t394;

    // 0x180a7dea1: add rsi, rdi
    rsi = t395;

    // 0x180a7dea4: add rsi, rbx
    rsi = t396;

    // 0x180a7deb1: add rcx, rsi
    rcx = t397;

    // 0x180a7deb4: add rcx, rax
    rcx = t398;

    // 0x180a7dec5: mov rsi, r12
    rsi = v10029;

    // 0x180a7decb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7766;

    // 0x180a7decf: sub rdx, rax
    rdx = t399;

    // 0x180a7dedc: add rcx, rdx
    rcx = t400;

    // 0x180a7deec: mov rbx, rdx
    rbx = v10332;

    // 0x180a7deef: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9443;

    // 0x180a7def3: or rdx, qword ptr [rbp - 0x78]
    rdx = t401;

    // 0x180a7def7: mov rax, rdx
    rax = v10344;

    // 0x180a7defa: mov r11, rdx
    r11 = v10344;

    // 0x180a7defd: mov r8, r9
    r8 = v10083;

    // 0x180a7df00: or rax, r9
    rax = t402;

    // 0x180a7df03: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8734;

    // 0x180a7df07: mov rdx, rdi
    rdx = v10364;

    // 0x180a7df0a: or rdx, qword ptr [rbp - 0x80]
    rdx = t403;

    // 0x180a7df0e: mov r9, qword ptr [rbp - 0x48]
    r9 = v9616;

    // 0x180a7df12: or rdx, r9
    rdx = t404;

    // 0x180a7df15: or rax, rdx
    rax = t405;

    // 0x180a7df18: imul rcx, rax
    rcx = t406;

    // 0x180a7df1c: add rbx, rcx
    rbx = t407;

    // 0x180a7df23: or rdx, r11
    rdx = t408;

    // 0x180a7df2a: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t409;

    // 0x180a7df32: mov r13, qword ptr [rbp - 0xe0]
    r13 = v7675;

    // 0x180a7df39: add r13, qword ptr [rbp - 8]
    r13 = t410;

    // 0x180a7df3d: sub r13, rdx
    r13 = t411;

    // 0x180a7df40: add rdx, qword ptr [rbp - 0xf0]
    rdx = t412;

    // 0x180a7df51: add rcx, rdx
    rcx = t413;

    // 0x180a7df54: imul r13, r8
    r13 = t414;

    // 0x180a7df58: mov rdx, r8
    rdx = v10355;

    // 0x180a7df62: add rcx, r13
    rcx = t415;

    // 0x180a7df69: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7792;

    // 0x180a7df6d: mov r8, qword ptr [rbp - 0x68]
    r8 = v7831;

    // 0x180a7df71: sub rcx, r8
    rcx = t416;

    // 0x180a7df74: imul rcx, rax
    rcx = t417;

    // 0x180a7df78: mov rbx, rcx
    rbx = v10520;

    // 0x180a7df85: imul r13, r10
    r13 = t418;

    // 0x180a7df89: imul r13, rdx
    r13 = t419;

    // 0x180a7df8d: add r13, r10
    r13 = t420;

    // 0x180a7df90: mov rax, qword ptr [rbp - 0xb8]
    rax = v8360;

    // 0x180a7df97: or rax, qword ptr [rbp - 0xc8]
    rax = t421;

    // 0x180a7df9e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8258;

    // 0x180a7dfa5: or r12, rax
    r12 = t422;

    // 0x180a7dfa8: or r12, rdi
    r12 = t423;

    // 0x180a7dfab: or r12, r11
    r12 = t424;

    // 0x180a7dfae: imul r12, qword ptr [rbp - 0x30]
    r12 = t425;

    // 0x180a7dfbc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10060;

    // 0x180a7dfcd: mov rdx, r8
    rdx = v10510;

    // 0x180a7dfd0: add rbx, r8
    rbx = t426;

    // 0x180a7dfe1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7597;

    // 0x180a7dfe5: imul rsi, r8
    rsi = t427;

    // 0x180a7dfed: imul r8, rdx
    r8 = t428;

    // 0x180a7dff1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7717;

    // 0x180a7dff8: sub rsi, r12
    rsi = t429;

    // 0x180a7dffb: add r8, rsi
    r8 = t430;

    // 0x180a7dffe: imul r8, r9
    r8 = t431;

    // 0x180a7e002: mov rdx, rdi
    rdx = v10586;

    // 0x180a7e01e: mov r11, rdi
    r11 = v10586;

    // 0x180a7e025: mov r14, rdi
    r14 = v10586;

    // 0x180a7e035: mov r9, rdx
    r9 = v10674;

    // 0x180a7e074: mov rdi, r9
    rdi = v10746;

    // 0x180a7e0d0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7513;

    // 0x180a7e0d7: mov r14, qword ptr [rbp - 0x20]
    r14 = v10280;

    // 0x180a7e0de: mov rax, qword ptr [rbp - 0x10]
    rax = v10395;

    // 0x180a7e0e6: mov rax, qword ptr [rbp - 8]
    rax = v10489;

    // 0x180a7e0ee: mov rax, qword ptr [rbp - 0x18]
    rax = v10109;

    // 0x180a7e0f9: mov rax, qword ptr [rbp - 0x38]
    rax = v10610;

    // 0x180a7e11b: sub rsi, r8
    rsi = t432;

    // 0x180a7e11e: add rsi, r15
    rsi = t433;

    // 0x180a7e12c: add rsi, rax
    rsi = v11120;

    // 0x180a7e12f: add r12, qword ptr [rbp - 0x30]
    r12 = t434;

    // 0x180a7e133: add r12, r8
    r12 = t435;

    // 0x180a7e136: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10355;

    // 0x180a7e13d: imul rsi, rbx
    rsi = t436;

    // 0x180a7e141: add r12, rsi
    r12 = t437;

    // 0x180a7e155: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7818;

    // 0x180a7e15c: imul rax, rsi
    rax = t438;

    // 0x180a7e160: imul rax, rbx
    rax = t439;

    // 0x180a7e164: add rax, rsi
    rax = t440;

    // 0x180a7e16e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7550;

    // 0x180a7e175: mov r8, qword ptr [rbp - 0x100]
    r8 = v8120;

    // 0x180a7e17c: lea rcx, [rdi + r8]
    rcx = t441;

    // 0x180a7e180: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7831;

    // 0x180a7e184: sub rdx, rcx
    rdx = t442;

    // 0x180a7e191: add rax, rdx
    rax = t443;

    // 0x180a7e1a2: sub rsi, rcx
    rsi = t444;

    // 0x180a7e1a5: add rsi, rdx
    rsi = t445;

    // 0x180a7e1a8: mov r9, qword ptr [rbp - 0x58]
    r9 = v8734;

    // 0x180a7e1ac: imul rax, r9
    rax = t446;

    // 0x180a7e1b0: sub rsi, rax
    rsi = t447;

    // 0x180a7e1bd: add rdx, rsi
    rdx = t448;

    // 0x180a7e1c0: imul rdx, qword ptr [rbp - 0x28]
    rdx = t449;

    // 0x180a7e1c5: mov rsi, r8
    rsi = v11229;

    // 0x180a7e1c8: add rsi, rax
    rsi = t450;

    // 0x180a7e1cb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9645;

    // 0x180a7e1d2: sub r8, rsi
    r8 = t451;

    // 0x180a7e1d5: sub r8, rdx
    r8 = t452;

    // 0x180a7e1e2: add rsi, r8
    rsi = t453;

    // 0x180a7e1e5: add rax, rcx
    rax = t454;

    // 0x180a7e1e8: add rax, rdx
    rax = t455;

    // 0x180a7e1f5: add rcx, rax
    rcx = t456;

    // 0x180a7e1f8: mov r15, qword ptr [rbp - 0x48]
    r15 = v9616;

    // 0x180a7e1fc: imul rsi, r15
    rsi = t457;

    // 0x180a7e200: add rcx, rsi
    rcx = t458;

    // 0x180a7e20a: mov r10, qword ptr [rbp - 0x110]
    r10 = v7563;

    // 0x180a7e211: mov rdx, rdi
    rdx = v11227;

    // 0x180a7e214: lea rax, [r10 + rdi]
    rax = t459;

    // 0x180a7e218: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7597;

    // 0x180a7e21c: sub rax, rsi
    rax = t460;

    // 0x180a7e229: add rcx, rax
    rcx = t461;

    // 0x180a7e22c: add rax, qword ptr [rbp - 0xb0]
    rax = t462;

    // 0x180a7e233: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9115;

    // 0x180a7e237: imul rcx, rdi
    rcx = v11413;

    // 0x180a7e23b: add rsi, rcx
    rsi = t463;

    // 0x180a7e23e: sub rax, rcx
    rax = t464;

    // 0x180a7e24b: add rcx, rax
    rcx = t465;

    // 0x180a7e24e: mov r8, qword ptr [rbp - 0x70]
    r8 = v9443;

    // 0x180a7e252: imul rcx, r8
    rcx = t466;

    // 0x180a7e256: add rcx, rsi
    rcx = t467;

    // 0x180a7e26a: add rax, rdx
    rax = t468;

    // 0x180a7e26d: add rax, qword ptr [rbp - 0xd8]
    rax = t469;

    // 0x180a7e285: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8378;

    // 0x180a7e289: imul rcx, rsi
    rcx = t470;

    // 0x180a7e297: add rax, rcx
    rax = t471;

    // 0x180a7e29a: imul rax, r9
    rax = t472;

    // 0x180a7e29e: sub rcx, rax
    rcx = t473;

    // 0x180a7e2ab: add rdx, rcx
    rdx = t474;

    // 0x180a7e2ae: imul rdx, rdi
    rdx = v11547;

    // 0x180a7e2b2: sub rcx, rdx
    rcx = t475;

    // 0x180a7e2bf: add rdi, rcx
    rdi = t476;

    // 0x180a7e2c2: imul rdi, r8
    rdi = t477;

    // 0x180a7e2d0: imul rsi, r8
    rsi = t478;

    // 0x180a7e2d4: sub rcx, rdi
    rcx = t479;

    // 0x180a7e2d7: add r8, rcx
    r8 = t480;

    // 0x180a7e2da: imul r8, r15
    r8 = t481;

    // 0x180a7e2de: sub rcx, r8
    rcx = t482;

    // 0x180a7e2eb: add r9, rcx
    r9 = t483;

    // 0x180a7e2ee: imul r9, rbx
    r9 = t484;

    // 0x180a7e2f2: add rsi, r10
    rsi = t485;

    // 0x180a7e2f5: add rsi, rax
    rsi = t486;

    // 0x180a7e2f8: add rsi, rdx
    rsi = t487;

    // 0x180a7e2fb: add rsi, rdi
    rsi = t488;

    // 0x180a7e2fe: add rsi, r8
    rsi = t489;

    // 0x180a7e301: add rsi, r9
    rsi = t490;

    // 0x180a7e30e: add rax, rsi
    rax = t491;

    // 0x180a7e311: add rax, r14
    rax = t492;

    // 0x180a7e314: mov r12, r11
    r12 = v11017;

    // 0x180a7e31e: pop rbp
    rbp = v7523;

    // 0x1803f5348: mov rsp, r12
    rsp = v11695;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11032;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11045;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11058;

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
    r9 = v11071;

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
    rsi = v10536;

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
    rax = v11177;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11208;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f5358: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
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
    *(uint8_t*)0x7fff001fee7f = t500;
    *(uint8_t*)0x7fff001fee7e = t501;
    *(uint8_t*)0x7fff001fee7d = t502;
    *(uint8_t*)0x7fff001fee7c = t503;
    *(uint8_t*)0x7fff001fee7b = t504;
    *(uint8_t*)0x7fff001fee7a = t505;
    *(uint8_t*)0x7fff001fee79 = t506;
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
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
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
    *(uint8_t*)0x7fff001feebf = t514;
    *(uint8_t*)0x7fff001feebe = t515;
    *(uint8_t*)0x7fff001feebd = t516;
    *(uint8_t*)0x7fff001feebc = t517;
    *(uint8_t*)0x7fff001feebb = t518;
    *(uint8_t*)0x7fff001feeba = t519;
    *(uint8_t*)0x7fff001feeb9 = t520;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t521;
    *(uint8_t*)0x7fff001feec6 = t522;
    *(uint8_t*)0x7fff001feec5 = t523;
    *(uint8_t*)0x7fff001feec4 = t524;
    *(uint8_t*)0x7fff001feec3 = t525;
    *(uint8_t*)0x7fff001feec2 = t526;
    *(uint8_t*)0x7fff001feec1 = t527;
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
    *(uint8_t*)0x7fff001feee7 = t528;
    *(uint8_t*)0x7fff001feee6 = t529;
    *(uint8_t*)0x7fff001feee5 = t530;
    *(uint8_t*)0x7fff001feee4 = t531;
    *(uint8_t*)0x7fff001feee3 = t532;
    *(uint8_t*)0x7fff001feee2 = t533;
    *(uint8_t*)0x7fff001feee1 = t534;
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
    *(uint8_t*)0x7fff001feeff = t535;
    *(uint8_t*)0x7fff001feefe = t536;
    *(uint8_t*)0x7fff001feefd = t537;
    *(uint8_t*)0x7fff001feefc = t538;
    *(uint8_t*)0x7fff001feefb = t539;
    *(uint8_t*)0x7fff001feefa = t540;
    *(uint8_t*)0x7fff001feef9 = t541;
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
    *(uint8_t*)0x7fff001fef0f = t542;
    *(uint8_t*)0x7fff001fef0e = t543;
    *(uint8_t*)0x7fff001fef0d = t544;
    *(uint8_t*)0x7fff001fef0c = t545;
    *(uint8_t*)0x7fff001fef0b = t546;
    *(uint8_t*)0x7fff001fef0a = t547;
    *(uint8_t*)0x7fff001fef09 = t548;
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
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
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
    *(uint8_t*)0x7fff001fef7f = t563;
    *(uint8_t*)0x7fff001fef7e = t564;
    *(uint8_t*)0x7fff001fef7d = t565;
    *(uint8_t*)0x7fff001fef7c = t566;
    *(uint8_t*)0x7fff001fef7b = t567;
    *(uint8_t*)0x7fff001fef7a = t568;
    *(uint8_t*)0x7fff001fef79 = t569;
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
    *(uint8_t*)0x7fff001fefbf = t570;
    *(uint8_t*)0x7fff001fefbe = t571;
    *(uint8_t*)0x7fff001fefbd = t572;
    *(uint8_t*)0x7fff001fefbc = t573;
    *(uint8_t*)0x7fff001fefbb = t574;
    *(uint8_t*)0x7fff001fefba = t575;
    *(uint8_t*)0x7fff001fefb9 = t576;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f13ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815d4471: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815d447f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815d4491: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1815d44a3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1815d44b8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1806917db: push rbp
    *(uint8_t*)0x7fff001fee37 = t570;
    *(uint8_t*)0x7fff001fee36 = t571;
    *(uint8_t*)0x7fff001fee35 = t572;
    *(uint8_t*)0x7fff001fee34 = t573;
    *(uint8_t*)0x7fff001fee33 = t574;
    *(uint8_t*)0x7fff001fee32 = t575;
    *(uint8_t*)0x7fff001fee31 = t576;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18069185e: mov qword ptr [rsp + 0xe8], r11
    *(uint64_t*)0x7fff001fee28 = v2946;

    // 0x1806918db: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x18069190b: mov qword ptr [rsp + 0xd0], rcx
    *(uint64_t*)0x7fff001fee10 = v3136;

    // 0x18069192a: mov qword ptr [rsp + 0xe0], rcx
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x18069197b: mov qword ptr [rsp + 0xc8], rcx
    *(uint64_t*)0x7fff001fee08 = v3277;

    // 0x1806919c9: mov qword ptr [rsp + 0xb8], rcx
    *(uint64_t*)0x7fff001fedf8 = v3364;

    // 0x180691a0d: mov qword ptr [rsp + 0xc0], rcx
    *(uint64_t*)0x7fff001fee00 = v3444;

    // 0x180691a58: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedf0 = v3536;

    // 0x180691a76: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fed60 = v3567;

    // 0x180691a8b: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x927484136e1cdef5;

    // 0x180691a91: mov qword ptr [rsp + 0xa8], rcx
    *(uint64_t*)0x7fff001fede8 = v3606;

    // 0x180691aa5: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x927484136e1cdef6;

    // 0x180691b7a: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fedc8 = v3863;

    // 0x180691b9f: mov qword ptr [rsp + 0x90], rdi
    *(uint64_t*)0x7fff001fedd0 = v3917;

    // 0x180691c55: mov qword ptr [rsp + 0x40], rbx
    *(uint64_t*)0x7fff001fed80 = v4131;

    // 0x180691cae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeddb6fe51923826b;

    // 0x180691cc1: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed50 = v4253;

    // 0x180691cf5: mov qword ptr [rsp + 0xa0], r10
    *(uint64_t*)0x7fff001fede0 = v4324;

    // 0x180691d23: mov qword ptr [rsp + 0x30], rbp
    *(uint64_t*)0x7fff001fed70 = v3565;

    // 0x180691d28: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x633d319db6877792;

    // 0x180691e1a: mov qword ptr [rsp + 0x18], r8
    *(uint64_t*)0x7fff001fed58 = v4673;

    // 0x180691e1f: mov dword ptr [rsp + 0x2c], ebx
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x180691eb1: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001feda8 = v4725;

    // 0x180691f5a: mov qword ptr [rsp + 0x98], r10
    *(uint64_t*)0x7fff001fedd8 = v5053;

    // 0x180691f83: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v5108;

    // 0x180691f9b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x442c112b0ff286c9;

    // 0x180691faf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x442c112b0ff286ca;

    // 0x1806920a5: mov dword ptr [rsp + 0x28], ebx
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1806920c4: mov qword ptr [rsp + 0x48], r10
    *(uint64_t*)0x7fff001fed88 = v5466;

    // 0x180692103: mov qword ptr [rsp + 0x80], r11
    *(uint8_t*)0x7fff001fedc7 = t577;
    *(uint8_t*)0x7fff001fedc6 = t578;
    *(uint8_t*)0x7fff001fedc5 = t579;
    *(uint8_t*)0x7fff001fedc4 = t580;
    *(uint8_t*)0x7fff001fedc3 = t581;
    *(uint8_t*)0x7fff001fedc2 = t582;
    *(uint8_t*)0x7fff001fedc1 = t583;
    *(uint64_t*)0x7fff001fedc0 = v5548;

    // 0x18069212e: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001feda0 = v5612;

    // 0x180692146: and r10d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x180692150: mov qword ptr [rsp + 0x38], r10
    *(uint8_t*)0x7fff001fed7f = t585;
    *(uint8_t*)0x7fff001fed7e = t586;
    *(uint8_t*)0x7fff001fed7d = t587;
    *(uint8_t*)0x7fff001fed7c = t588;
    *(uint8_t*)0x7fff001fed7b = t589;
    *(uint8_t*)0x7fff001fed7a = t590;
    *(uint8_t*)0x7fff001fed79 = t591;
    *(uint64_t*)0x7fff001fed78 = v5652;

    // 0x18069215b: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t592;
    *(uint8_t*)0x7fff001fedbe = t593;
    *(uint8_t*)0x7fff001fedbd = t594;
    *(uint8_t*)0x7fff001fedbc = t595;
    *(uint8_t*)0x7fff001fedbb = t596;
    *(uint8_t*)0x7fff001fedba = t597;
    *(uint8_t*)0x7fff001fedb9 = t598;
    *(uint64_t*)0x7fff001fedb8 = v5676;

    // 0x18069217f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1806921b6: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x5d01b4b;

    // 0x1806921d1: cmp r12, r8
    *(bytes<0>*)<sym> = 0x5ffffff;

    // 0x1806921de: mov qword ptr [rsp + 0x70], r10
    *(uint64_t*)0x7fff001fedb0 = v5777;

    // 0x180692207: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fed97 = t599;
    *(uint8_t*)0x7fff001fed96 = t600;
    *(uint8_t*)0x7fff001fed95 = t601;
    *(uint8_t*)0x7fff001fed94 = t602;
    *(uint8_t*)0x7fff001fed93 = t603;
    *(uint8_t*)0x7fff001fed92 = t604;
    *(uint8_t*)0x7fff001fed91 = t605;
    *(uint64_t*)0x7fff001fed90 = v5927;

    // 0x180692243: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fed98 = v6012;

    // 0x180692253: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = t606;
    *(uint8_t*)0x7fff001fee46 = t607;
    *(uint8_t*)0x7fff001fee45 = t608;
    *(uint8_t*)0x7fff001fee44 = t609;
    *(uint8_t*)0x7fff001fee43 = t610;
    *(uint8_t*)0x7fff001fee42 = t611;
    *(uint8_t*)0x7fff001fee41 = t612;
    *(uint64_t*)0x7fff001fee40 = v5684;

    // 0x180692256: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t613;
    *(uint8_t*)0x7fff001fee7e = t614;
    *(uint8_t*)0x7fff001fee7d = t615;
    *(uint8_t*)0x7fff001fee7c = t616;
    *(uint8_t*)0x7fff001fee7b = t617;
    *(uint8_t*)0x7fff001fee7a = t618;
    *(uint8_t*)0x7fff001fee79 = t619;
    *(uint64_t*)0x7fff001fee78 = v6004;

    // 0x180692262: cmp qword ptr [rsp + 0x88], 0
    *(bytes<0>*)<sym> = v3863;

    // 0x180692290: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t620;
    *(uint8_t*)0x7fff001feebe = t621;
    *(uint8_t*)0x7fff001feebd = t622;
    *(uint8_t*)0x7fff001feebc = t623;
    *(uint8_t*)0x7fff001feebb = t624;
    *(uint8_t*)0x7fff001feeba = t625;
    *(uint8_t*)0x7fff001feeb9 = t626;
    *(uint64_t*)0x7fff001feeb8 = v6119;

    // 0x1806922de: mov qword ptr [r15 + 0x80], rbp
    *(uint8_t*)0x7fff001feec7 = t627;
    *(uint8_t*)0x7fff001feec6 = t628;
    *(uint8_t*)0x7fff001feec5 = t629;
    *(uint8_t*)0x7fff001feec4 = t630;
    *(uint8_t*)0x7fff001feec3 = t631;
    *(uint8_t*)0x7fff001feec2 = t632;
    *(uint8_t*)0x7fff001feec1 = t633;
    *(uint64_t*)0x7fff001feec0 = v6225;

    // 0x18069238c: mov qword ptr [r15 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
    *(uint64_t*)0x7fff001fef60 = v6289;

    // 0x1806923f3: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t641;
    *(uint8_t*)0x7fff001fefb6 = t642;
    *(uint8_t*)0x7fff001fefb5 = t643;
    *(uint8_t*)0x7fff001fefb4 = t644;
    *(uint8_t*)0x7fff001fefb3 = t645;
    *(uint8_t*)0x7fff001fefb2 = t646;
    *(uint8_t*)0x7fff001fefb1 = t647;
    *(uint64_t*)0x7fff001fefb0 = v6543;

    // 0x180692420: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t648;
    *(uint8_t*)0x7fff001fefbe = t649;
    *(uint8_t*)0x7fff001fefbd = t650;
    *(uint8_t*)0x7fff001fefbc = t651;
    *(uint8_t*)0x7fff001fefbb = t652;
    *(uint8_t*)0x7fff001fefba = t653;
    *(uint8_t*)0x7fff001fefb9 = t654;
    *(uint64_t*)0x7fff001fefb8 = v6580;

    // 0x180692427: lea eax, [r12 + 0x34]
    *(bytes<0>*)<sym> = t655;

    // 0x180692431: and eax, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x18069243c: cmp eax, 0x34
    *(bytes<0>*)<sym> = t657;

    // 0x180692442: add ecx, edx
    *(bytes<0>*)<sym> = t658;

    // 0x180692452: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t659;

    // 0x18069246d: movzx eax, dl
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x18069258b: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v6986;

    // 0x1806925dd: imul r9d, esi
    *(bytes<0>*)<sym> = t669;

    // 0x1806925e1: add r9d, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x1806925e4: mov dword ptr [r10 + 0x1a0], r9d
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint32_t*)0x7fff001fefe0 = v7090;

    // 0x180692617: imul edi, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x18069261b: add edi, eax
    *(bytes<0>*)<sym> = t675;

    // 0x18069261d: mov dword ptr [r10 + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = t676;
    *(uint8_t*)0x7fff001fefe6 = t677;
    *(uint8_t*)0x7fff001fefe5 = t678;
    *(uint8_t*)0x7fff001fefe4 = t679;
    *(uint32_t*)0x7fff001fefe4 = v7188;

    // 0x18069263b: mov edi, edx
    *(bytes<0>*)<sym> = t680;

    // 0x18069263d: sub edi, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x180692641: sub edi, eax
    *(bytes<0>*)<sym> = t682;

    // 0x180692646: imul edi, eax
    *(bytes<0>*)<sym> = t683;

    // 0x180692649: add edi, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x18069264b: mov dword ptr [r10 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint32_t*)0x7fff001fefe8 = v7269;

    // 0x180692656: add edx, 0x8f7e2693
    *(bytes<0>*)<sym> = t688;

    // 0x18069265c: imul edx, eax
    *(bytes<0>*)<sym> = t689;

    // 0x18069265f: add edx, 0x7081d96d
    *(bytes<0>*)<sym> = t690;

    // 0x180692665: mov dword ptr [r10 + 0x1ac], edx
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint32_t*)0x7fff001fefec = v7306;

    // 0x18069266c: mov qword ptr [r10 + 0x1b0], r13
    *(uint64_t*)0x7fff001feff0 = v6834;

    // 0x180a7d5d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t695;
    *(uint8_t*)0x7fff001fee36 = t696;
    *(uint8_t*)0x7fff001fee35 = t697;
    *(uint8_t*)0x7fff001fee34 = t698;
    *(uint8_t*)0x7fff001fee33 = t699;
    *(uint8_t*)0x7fff001fee32 = t700;
    *(uint8_t*)0x7fff001fee31 = t701;
    *(uint64_t*)0x7fff001fee30 = v7523;

    // 0x180a7d5e7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t702;
    *(uint8_t*)0x7fff001fedae = t703;
    *(uint8_t*)0x7fff001fedad = t704;
    *(uint8_t*)0x7fff001fedac = t705;
    *(uint8_t*)0x7fff001fedab = t706;
    *(uint8_t*)0x7fff001fedaa = t707;
    *(uint8_t*)0x7fff001feda9 = t708;
    *(uint64_t*)0x7fff001feda8 = v7550;

    // 0x180a7d5f3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v7563;

    // 0x180a7d60e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3466eb2de6913f22;

    // 0x180a7d64b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7595;

    // 0x180a7d65c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xbf;
    *(uint8_t*)0x7fff001fed46 = 0xaf;
    *(uint8_t*)0x7fff001fed45 = 0x65;
    *(uint8_t*)0x7fff001fed44 = 0x63;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0xb;
    *(uint8_t*)0x7fff001fed41 = 0x9c;
    *(uint64_t*)0x7fff001fed40 = v7655;

    // 0x180a7d670: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0xfa;
    *(uint8_t*)0x7fff001fed55 = 0x11;
    *(uint8_t*)0x7fff001fed54 = 0x95;
    *(uint8_t*)0x7fff001fed53 = 0x67;
    *(uint8_t*)0x7fff001fed52 = 0xce;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v7675;

    // 0x180a7d67f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t709;
    *(uint8_t*)0x7fff001fed4e = t710;
    *(uint8_t*)0x7fff001fed4d = t711;
    *(uint8_t*)0x7fff001fed4c = t712;
    *(uint8_t*)0x7fff001fed4b = t713;
    *(uint8_t*)0x7fff001fed4a = t714;
    *(uint8_t*)0x7fff001fed49 = t715;
    *(uint64_t*)0x7fff001fed48 = v7696;

    // 0x180a7d694: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t716;
    *(uint8_t*)0x7fff001fed3e = t717;
    *(uint8_t*)0x7fff001fed3d = t718;
    *(uint8_t*)0x7fff001fed3c = t719;
    *(uint8_t*)0x7fff001fed3b = t720;
    *(uint8_t*)0x7fff001fed3a = t721;
    *(uint8_t*)0x7fff001fed39 = t722;
    *(uint64_t*)0x7fff001fed38 = v7717;

    // 0x180a7d6a6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t723;
    *(uint8_t*)0x7fff001fee06 = t724;
    *(uint8_t*)0x7fff001fee05 = t725;
    *(uint8_t*)0x7fff001fee04 = t726;
    *(uint8_t*)0x7fff001fee03 = t727;
    *(uint8_t*)0x7fff001fee02 = t728;
    *(uint8_t*)0x7fff001fee01 = t729;
    *(uint64_t*)0x7fff001fee00 = v7734;

    // 0x180a7d6af: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t730;
    *(uint8_t*)0x7fff001fee2e = t731;
    *(uint8_t*)0x7fff001fee2d = t732;
    *(uint8_t*)0x7fff001fee2c = t733;
    *(uint8_t*)0x7fff001fee2b = t734;
    *(uint8_t*)0x7fff001fee2a = t735;
    *(uint8_t*)0x7fff001fee29 = t736;
    *(uint64_t*)0x7fff001fee28 = v7753;

    // 0x180a7d6b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t737;
    *(uint8_t*)0x7fff001fee0e = t738;
    *(uint8_t*)0x7fff001fee0d = t739;
    *(uint8_t*)0x7fff001fee0c = t740;
    *(uint8_t*)0x7fff001fee0b = t741;
    *(uint8_t*)0x7fff001fee0a = t742;
    *(uint8_t*)0x7fff001fee09 = t743;
    *(uint64_t*)0x7fff001fee08 = v7766;

    // 0x180a7d6c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t744;
    *(uint8_t*)0x7fff001fee16 = t745;
    *(uint8_t*)0x7fff001fee15 = t746;
    *(uint8_t*)0x7fff001fee14 = t747;
    *(uint8_t*)0x7fff001fee13 = t748;
    *(uint8_t*)0x7fff001fee12 = t749;
    *(uint8_t*)0x7fff001fee11 = t750;
    *(uint64_t*)0x7fff001fee10 = v7779;

    // 0x180a7d6d0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t751;
    *(uint8_t*)0x7fff001fedfe = t752;
    *(uint8_t*)0x7fff001fedfd = t753;
    *(uint8_t*)0x7fff001fedfc = t754;
    *(uint8_t*)0x7fff001fedfb = t755;
    *(uint8_t*)0x7fff001fedfa = t756;
    *(uint8_t*)0x7fff001fedf9 = t757;
    *(uint64_t*)0x7fff001fedf8 = v7792;

    // 0x180a7d6dc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t758;
    *(uint8_t*)0x7fff001fed66 = t759;
    *(uint8_t*)0x7fff001fed65 = t760;
    *(uint8_t*)0x7fff001fed64 = t761;
    *(uint8_t*)0x7fff001fed63 = t762;
    *(uint8_t*)0x7fff001fed62 = t763;
    *(uint8_t*)0x7fff001fed61 = t764;
    *(uint64_t*)0x7fff001fed60 = v7805;

    // 0x180a7d6eb: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t765;
    *(uint8_t*)0x7fff001fed2e = t766;
    *(uint8_t*)0x7fff001fed2d = t767;
    *(uint8_t*)0x7fff001fed2c = t768;
    *(uint8_t*)0x7fff001fed2b = t769;
    *(uint8_t*)0x7fff001fed2a = t770;
    *(uint8_t*)0x7fff001fed29 = t771;
    *(uint64_t*)0x7fff001fed28 = v7818;

    // 0x180a7d71b: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7d733: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7d7e8: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t772;
    *(uint8_t*)0x7fff001fed36 = t773;
    *(uint8_t*)0x7fff001fed35 = t774;
    *(uint8_t*)0x7fff001fed34 = t775;
    *(uint8_t*)0x7fff001fed33 = t776;
    *(uint8_t*)0x7fff001fed32 = t777;
    *(uint8_t*)0x7fff001fed31 = t778;
    *(uint64_t*)0x7fff001fed30 = v8120;

    // 0x180a7d811: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8171;

    // 0x180a7d85a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8258;

    // 0x180a7d8a2: cmp r9, rax
    *(bytes<0>*)<sym> = t779;

    // 0x180a7d8a8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8360;

    // 0x180a7d8b7: and eax, edi
    *(bytes<0>*)<sym> = t780;

    // 0x180a7d8bc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t781;
    *(uint8_t*)0x7fff001fedb6 = t782;
    *(uint8_t*)0x7fff001fedb5 = t783;
    *(uint8_t*)0x7fff001fedb4 = t784;
    *(uint8_t*)0x7fff001fedb3 = t785;
    *(uint8_t*)0x7fff001fedb2 = t786;
    *(uint8_t*)0x7fff001fedb1 = t787;
    *(uint64_t*)0x7fff001fedb0 = v8378;

    // 0x180a7d97e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t788;
    *(uint8_t*)0x7fff001fedce = t789;
    *(uint8_t*)0x7fff001fedcd = t790;
    *(uint8_t*)0x7fff001fedcc = t791;
    *(uint8_t*)0x7fff001fedcb = t792;
    *(uint8_t*)0x7fff001fedca = t793;
    *(uint8_t*)0x7fff001fedc9 = t794;
    *(uint64_t*)0x7fff001fedc8 = v7831;

    // 0x180a7d9b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x180a7d9df: and r9d, esi
    *(bytes<0>*)<sym> = t796;

    // 0x180a7d9e2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t797;
    *(uint8_t*)0x7fff001fedde = t798;
    *(uint8_t*)0x7fff001feddd = t799;
    *(uint8_t*)0x7fff001feddc = t800;
    *(uint8_t*)0x7fff001feddb = t801;
    *(uint8_t*)0x7fff001fedda = t802;
    *(uint8_t*)0x7fff001fedd9 = t803;
    *(uint64_t*)0x7fff001fedd8 = v8734;

    // 0x180a7d9f0: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t804;
    *(uint8_t*)0x7fff001fed5e = t805;
    *(uint8_t*)0x7fff001fed5d = t806;
    *(uint8_t*)0x7fff001fed5c = t807;
    *(uint8_t*)0x7fff001fed5b = t808;
    *(uint8_t*)0x7fff001fed5a = t809;
    *(uint8_t*)0x7fff001fed59 = t810;
    *(uint64_t*)0x7fff001fed58 = v8763;

    // 0x180a7da1a: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0xae;
    *(uint8_t*)0x7fff001fede4 = 0x64;
    *(uint8_t*)0x7fff001fede3 = 0xd7;
    *(uint8_t*)0x7fff001fede2 = 0x6c;
    *(uint8_t*)0x7fff001fede1 = 0xf2;
    *(uint64_t*)0x7fff001fede0 = v7576;

    // 0x180a7da1e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x497477f47c78effc;

    // 0x180a7db1a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9115;

    // 0x180a7db6b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t811;
    *(uint8_t*)0x7fff001fed86 = t812;
    *(uint8_t*)0x7fff001fed85 = t813;
    *(uint8_t*)0x7fff001fed84 = t814;
    *(uint8_t*)0x7fff001fed83 = t815;
    *(uint8_t*)0x7fff001fed82 = t816;
    *(uint8_t*)0x7fff001fed81 = t817;
    *(uint64_t*)0x7fff001fed80 = v9211;

    // 0x180a7dc2c: and r13d, eax
    *(bytes<0>*)<sym> = t818;

    // 0x180a7dc2f: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t819;
    *(uint8_t*)0x7fff001fedc6 = t820;
    *(uint8_t*)0x7fff001fedc5 = t821;
    *(uint8_t*)0x7fff001fedc4 = t822;
    *(uint8_t*)0x7fff001fedc3 = t823;
    *(uint8_t*)0x7fff001fedc2 = t824;
    *(uint8_t*)0x7fff001fedc1 = t825;
    *(uint64_t*)0x7fff001fedc0 = v9443;

    // 0x180a7dc48: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = v7198;
    *(uint8_t*)0x7fff001fedd6 = v7199;
    *(uint8_t*)0x7fff001fedd5 = v7200;
    *(uint8_t*)0x7fff001fedd4 = v7201;
    *(uint8_t*)0x7fff001fedd3 = v7100;
    *(uint8_t*)0x7fff001fedd2 = v7101;
    *(uint8_t*)0x7fff001fedd1 = v7102;
    *(uint64_t*)0x7fff001fedd0 = v7597;

    // 0x180a7dc80: cmp r10, rcx
    *(bytes<0>*)<sym> = t826;

    // 0x180a7dc8a: movzx eax, al
    *(bytes<0>*)<sym> = t827;
    *(bytes<0>*)<sym> = t828;

    // 0x180a7dcb2: and r9d, eax
    *(bytes<0>*)<sym> = t829;

    // 0x180a7dcb5: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t830;
    *(uint8_t*)0x7fff001fedee = t831;
    *(uint8_t*)0x7fff001feded = t832;
    *(uint8_t*)0x7fff001fedec = t833;
    *(uint8_t*)0x7fff001fedeb = t834;
    *(uint8_t*)0x7fff001fedea = t835;
    *(uint8_t*)0x7fff001fede9 = t836;
    *(uint64_t*)0x7fff001fede8 = v9616;

    // 0x180a7dcc3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t837;
    *(uint8_t*)0x7fff001fed8e = t838;
    *(uint8_t*)0x7fff001fed8d = t839;
    *(uint8_t*)0x7fff001fed8c = t840;
    *(uint8_t*)0x7fff001fed8b = t841;
    *(uint8_t*)0x7fff001fed8a = t842;
    *(uint8_t*)0x7fff001fed89 = t843;
    *(uint64_t*)0x7fff001fed88 = v9645;

    // 0x180a7dcd0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t844;
    *(uint8_t*)0x7fff001fed9e = t845;
    *(uint8_t*)0x7fff001fed9d = t846;
    *(uint8_t*)0x7fff001fed9c = t847;
    *(uint8_t*)0x7fff001fed9b = t848;
    *(uint8_t*)0x7fff001fed9a = t849;
    *(uint8_t*)0x7fff001fed99 = t850;
    *(uint64_t*)0x7fff001fed98 = v9142;

    // 0x180a7dcf2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t851;
    *(uint8_t*)0x7fff001fee26 = t852;
    *(uint8_t*)0x7fff001fee25 = t853;
    *(uint8_t*)0x7fff001fee24 = t854;
    *(uint8_t*)0x7fff001fee23 = t855;
    *(uint8_t*)0x7fff001fee22 = t856;
    *(uint8_t*)0x7fff001fee21 = t857;
    *(uint64_t*)0x7fff001fee20 = v9714;

    // 0x180a7dd3c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v7513;

    // 0x180a7de1d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10060;

    // 0x180a7de24: and edx, r10d
    *(bytes<0>*)<sym> = t858;

    // 0x180a7de31: imul ecx, r10d, 0x8e3d6ad5
    *(bytes<0>*)<sym> = t859;

    // 0x180a7de42: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t860;
    *(uint8_t*)0x7fff001fee1e = t861;
    *(uint8_t*)0x7fff001fee1d = t862;
    *(uint8_t*)0x7fff001fee1c = t863;
    *(uint8_t*)0x7fff001fee1b = t864;
    *(uint8_t*)0x7fff001fee1a = t865;
    *(uint8_t*)0x7fff001fee19 = t866;
    *(uint64_t*)0x7fff001fee18 = v10109;

    // 0x180a7deb7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t867;
    *(uint8_t*)0x7fff001fee16 = t868;
    *(uint8_t*)0x7fff001fee15 = t869;
    *(uint8_t*)0x7fff001fee14 = t870;
    *(uint8_t*)0x7fff001fee13 = t871;
    *(uint8_t*)0x7fff001fee12 = t872;
    *(uint8_t*)0x7fff001fee11 = t873;
    *(uint64_t*)0x7fff001fee10 = v10280;

    // 0x180a7df1f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t874;
    *(uint8_t*)0x7fff001fee26 = t875;
    *(uint8_t*)0x7fff001fee25 = t876;
    *(uint8_t*)0x7fff001fee24 = t877;
    *(uint8_t*)0x7fff001fee23 = t878;
    *(uint8_t*)0x7fff001fee22 = t879;
    *(uint8_t*)0x7fff001fee21 = t880;
    *(uint64_t*)0x7fff001fee20 = v10395;

    // 0x180a7df26: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t881;
    *(uint8_t*)0x7fff001fee0e = t882;
    *(uint8_t*)0x7fff001fee0d = t883;
    *(uint8_t*)0x7fff001fee0c = t884;
    *(uint8_t*)0x7fff001fee0b = t885;
    *(uint8_t*)0x7fff001fee0a = t886;
    *(uint8_t*)0x7fff001fee09 = t887;
    *(uint64_t*)0x7fff001fee08 = v10353;

    // 0x180a7df5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t888;
    *(uint8_t*)0x7fff001feda6 = t889;
    *(uint8_t*)0x7fff001feda5 = t890;
    *(uint8_t*)0x7fff001feda4 = t891;
    *(uint8_t*)0x7fff001feda3 = t892;
    *(uint8_t*)0x7fff001feda2 = t893;
    *(uint8_t*)0x7fff001feda1 = t894;
    *(uint64_t*)0x7fff001feda0 = v10355;

    // 0x180a7df65: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t895;
    *(uint8_t*)0x7fff001fee2e = t896;
    *(uint8_t*)0x7fff001fee2d = t897;
    *(uint8_t*)0x7fff001fee2c = t898;
    *(uint8_t*)0x7fff001fee2b = t899;
    *(uint8_t*)0x7fff001fee2a = t900;
    *(uint8_t*)0x7fff001fee29 = t901;
    *(uint64_t*)0x7fff001fee28 = v10489;

    // 0x180a7dfd3: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t902;
    *(uint8_t*)0x7fff001fedfe = t903;
    *(uint8_t*)0x7fff001fedfd = t904;
    *(uint8_t*)0x7fff001fedfc = t905;
    *(uint8_t*)0x7fff001fedfb = t906;
    *(uint8_t*)0x7fff001fedfa = t907;
    *(uint8_t*)0x7fff001fedf9 = t908;
    *(uint64_t*)0x7fff001fedf8 = v10610;

    // 0x180a7dfe9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t909;
    *(uint8_t*)0x7fff001fee06 = t910;
    *(uint8_t*)0x7fff001fee05 = t911;
    *(uint8_t*)0x7fff001fee04 = t912;
    *(uint8_t*)0x7fff001fee03 = t913;
    *(uint8_t*)0x7fff001fee02 = t914;
    *(uint8_t*)0x7fff001fee01 = t915;
    *(uint64_t*)0x7fff001fee00 = v10633;

    // 0x180a7e03c: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e050: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e057: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x3ba68be2;

    // 0x180a7e07b: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e098: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e0b0: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e0bc: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a7e0cd: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xf176f5d5;

    // 0x180a7e0db: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t916;
    *(uint8_t*)0x7fff001fee46 = t917;
    *(uint8_t*)0x7fff001fee45 = t918;
    *(uint8_t*)0x7fff001fee44 = t919;
    *(uint8_t*)0x7fff001fee43 = t920;
    *(uint8_t*)0x7fff001fee42 = t921;
    *(uint8_t*)0x7fff001fee41 = t922;
    *(uint64_t*)0x7fff001fee40 = v11019;

    // 0x180a7e0e2: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t923;
    *(uint8_t*)0x7fff001fee7e = t924;
    *(uint8_t*)0x7fff001fee7d = t925;
    *(uint8_t*)0x7fff001fee7c = t926;
    *(uint8_t*)0x7fff001fee7b = t927;
    *(uint8_t*)0x7fff001fee7a = t928;
    *(uint8_t*)0x7fff001fee79 = t929;
    *(uint64_t*)0x7fff001fee78 = v11032;

    // 0x180a7e0ea: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t930;
    *(uint8_t*)0x7fff001feebe = t931;
    *(uint8_t*)0x7fff001feebd = t932;
    *(uint8_t*)0x7fff001feebc = t933;
    *(uint8_t*)0x7fff001feebb = t934;
    *(uint8_t*)0x7fff001feeba = t935;
    *(uint8_t*)0x7fff001feeb9 = t936;
    *(uint64_t*)0x7fff001feeb8 = v11045;

    // 0x180a7e0f2: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t937;
    *(uint8_t*)0x7fff001feec6 = t938;
    *(uint8_t*)0x7fff001feec5 = t939;
    *(uint8_t*)0x7fff001feec4 = t940;
    *(uint8_t*)0x7fff001feec3 = t941;
    *(uint8_t*)0x7fff001feec2 = t942;
    *(uint8_t*)0x7fff001feec1 = t943;
    *(uint64_t*)0x7fff001feec0 = v11058;

    // 0x180a7e0fd: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t944;
    *(uint8_t*)0x7fff001fef0e = t945;
    *(uint8_t*)0x7fff001fef0d = t946;
    *(uint8_t*)0x7fff001fef0c = t947;
    *(uint8_t*)0x7fff001fef0b = t948;
    *(uint8_t*)0x7fff001fef0a = t949;
    *(uint8_t*)0x7fff001fef09 = t950;
    *(uint64_t*)0x7fff001fef08 = v11071;

    // 0x180a7e104: mov qword ptr [r11 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t951;
    *(uint8_t*)0x7fff001fef66 = t952;
    *(uint8_t*)0x7fff001fef65 = t953;
    *(uint8_t*)0x7fff001fef64 = t954;
    *(uint8_t*)0x7fff001fef63 = t955;
    *(uint8_t*)0x7fff001fef62 = t956;
    *(uint8_t*)0x7fff001fef61 = t957;
    *(uint64_t*)0x7fff001fef60 = v10536;

    // 0x180a7e144: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t958;
    *(uint8_t*)0x7fff001fefb6 = t959;
    *(uint8_t*)0x7fff001fefb5 = t960;
    *(uint8_t*)0x7fff001fefb4 = t961;
    *(uint8_t*)0x7fff001fefb3 = t962;
    *(uint8_t*)0x7fff001fefb2 = t963;
    *(uint8_t*)0x7fff001fefb1 = t964;
    *(uint64_t*)0x7fff001fefb0 = v11177;

    // 0x180a7e167: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t965;
    *(uint8_t*)0x7fff001fefbe = t966;
    *(uint8_t*)0x7fff001fefbd = t967;
    *(uint8_t*)0x7fff001fefbc = t968;
    *(uint8_t*)0x7fff001fefbb = t969;
    *(uint8_t*)0x7fff001fefba = t970;
    *(uint8_t*)0x7fff001fefb9 = t971;
    *(uint64_t*)0x7fff001fefb8 = v11208;

    // 0x180a7e203: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t972;
    *(uint8_t*)0x7fff001fefde = t973;
    *(uint8_t*)0x7fff001fefdd = t974;
    *(uint8_t*)0x7fff001fefdc = t975;
    *(uint8_t*)0x7fff001fefdb = t976;
    *(uint8_t*)0x7fff001fefda = t977;
    *(uint8_t*)0x7fff001fefd9 = t978;
    *(uint64_t*)0x7fff001fefd8 = v11376;

    // 0x180a7e259: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t979;
    *(uint8_t*)0x7fff001fefe6 = t980;
    *(uint8_t*)0x7fff001fefe5 = t981;
    *(uint8_t*)0x7fff001fefe4 = t982;
    *(uint8_t*)0x7fff001fefe3 = t983;
    *(uint8_t*)0x7fff001fefe2 = t984;
    *(uint8_t*)0x7fff001fefe1 = t985;
    *(uint64_t*)0x7fff001fefe0 = v11467;

    // 0x180a7e274: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t986;
    *(uint8_t*)0x7fff001feff6 = t987;
    *(uint8_t*)0x7fff001feff5 = t988;
    *(uint8_t*)0x7fff001feff4 = t989;
    *(uint8_t*)0x7fff001feff3 = t990;
    *(uint8_t*)0x7fff001feff2 = t991;
    *(uint8_t*)0x7fff001feff1 = t992;
    *(uint64_t*)0x7fff001feff0 = v11496;

    // 0x1803f534b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5350;

    // 0x1803f5358: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1803f535a;

    // 0x34528f22d898d524: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t993;
    *(uint8_t*)0x34528f22d898d524 = t993;

    // 0x34528f22d898d526: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t994;
    *(uint8_t*)0x34528f22d898d524 = t994;

    // 0x34528f22d898d528: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t995;
    *(uint8_t*)0x34528f22d898d524 = t995;

    // 0x34528f22d898d52a: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t996;
    *(uint8_t*)0x34528f22d898d524 = t996;

    // 0x34528f22d898d52c: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t997;
    *(uint8_t*)0x34528f22d898d524 = t997;

    // 0x34528f22d898d52e: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t998;
    *(uint8_t*)0x34528f22d898d524 = t998;

    // 0x34528f22d898d530: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t999;
    *(uint8_t*)0x34528f22d898d524 = t999;

    // 0x34528f22d898d532: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1000;
    *(uint8_t*)0x34528f22d898d524 = t1000;

    // 0x34528f22d898d534: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1001;
    *(uint8_t*)0x34528f22d898d524 = t1001;

    // 0x34528f22d898d536: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1002;
    *(uint8_t*)0x34528f22d898d524 = t1002;

    // 0x34528f22d898d538: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1003;
    *(uint8_t*)0x34528f22d898d524 = t1003;

    // 0x34528f22d898d53a: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1004;
    *(uint8_t*)0x34528f22d898d524 = t1004;

    // 0x34528f22d898d53c: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1005;
    *(uint8_t*)0x34528f22d898d524 = t1005;

    // 0x34528f22d898d53e: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1006;
    *(uint8_t*)0x34528f22d898d524 = t1006;

    // 0x34528f22d898d540: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1007;
    *(uint8_t*)0x34528f22d898d524 = t1007;

    // 0x34528f22d898d542: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1008;
    *(uint8_t*)0x34528f22d898d524 = t1008;

    // 0x34528f22d898d544: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1009;
    *(uint8_t*)0x34528f22d898d524 = t1009;

    // 0x34528f22d898d546: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1010;
    *(uint8_t*)0x34528f22d898d524 = t1010;

    // 0x34528f22d898d548: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1011;
    *(uint8_t*)0x34528f22d898d524 = t1011;

    // 0x34528f22d898d54a: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1012;
    *(uint8_t*)0x34528f22d898d524 = t1012;

    // 0x34528f22d898d54c: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1013;
    *(uint8_t*)0x34528f22d898d524 = t1013;

    // 0x34528f22d898d54e: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1014;
    *(uint8_t*)0x34528f22d898d524 = t1014;

    // 0x34528f22d898d550: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1015;
    *(uint8_t*)0x34528f22d898d524 = t1015;

    // 0x34528f22d898d552: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1016;
    *(uint8_t*)0x34528f22d898d524 = t1016;

    // 0x34528f22d898d554: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1017;
    *(uint8_t*)0x34528f22d898d524 = t1017;

    // 0x34528f22d898d556: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1018;
    *(uint8_t*)0x34528f22d898d524 = t1018;

    // 0x34528f22d898d558: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1019;
    *(uint8_t*)0x34528f22d898d524 = t1019;

    // 0x34528f22d898d55a: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1020;
    *(uint8_t*)0x34528f22d898d524 = t1020;

    // 0x34528f22d898d55c: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1021;
    *(uint8_t*)0x34528f22d898d524 = t1021;

    // 0x34528f22d898d55e: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1022;
    *(uint8_t*)0x34528f22d898d524 = t1022;

    // 0x34528f22d898d560: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1023;
    *(uint8_t*)0x34528f22d898d524 = t1023;

    // 0x34528f22d898d562: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1024;
    *(uint8_t*)0x34528f22d898d524 = t1024;

    // 0x34528f22d898d564: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1025;
    *(uint8_t*)0x34528f22d898d524 = t1025;

    // 0x34528f22d898d566: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1026;
    *(uint8_t*)0x34528f22d898d524 = t1026;

    // 0x34528f22d898d568: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1027;
    *(uint8_t*)0x34528f22d898d524 = t1027;

    // 0x34528f22d898d56a: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1028;
    *(uint8_t*)0x34528f22d898d524 = t1028;

    // 0x34528f22d898d56c: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1029;
    *(uint8_t*)0x34528f22d898d524 = t1029;

    // 0x34528f22d898d56e: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1030;
    *(uint8_t*)0x34528f22d898d524 = t1030;

    // 0x34528f22d898d570: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1031;
    *(uint8_t*)0x34528f22d898d524 = t1031;

    // 0x34528f22d898d572: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1032;
    *(uint8_t*)0x34528f22d898d524 = t1032;

    // 0x34528f22d898d574: add byte ptr [rax], al
    *(uint8_t*)0x34528f22d898d524 = t1033;
    *(uint8_t*)0x34528f22d898d524 = t1033;
```
