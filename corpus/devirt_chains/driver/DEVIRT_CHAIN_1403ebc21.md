# Devirtualized pseudocode — chain driver_1403ebc21

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ebc21` |
| seed | `0xcf53843f98ab2eec` |
| insns_emulated | `1746` |
| expected_insns | `1638` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1577 |
| raw mem_writes | 1570 |
| stmts after lifting | 3147 |
| constant-only writes before fold | 1666 |
| constant-only writes after fold  | 1666 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1177 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v5853 - v5855)
    t2 = (v5865 + v5855)
    t3 = (v5897 - v5890)
    t4 = (v5907 + v5899)
    t5 = (v5984 + v5978)
    t6 = -(v6023)
    t7 = (v6037 * v6023)
    t8 = (v6039 - v6033)
    t9 = (v6051 + v6033)
   t10 = (v6023 + v6055)
   t11 = -(v6055)
   t12 = (v6079 + v6063)
   t13 = (v6118 & v6116)
   t14 = (v6106 & v6116)
   t15 = (v6093 >> 0x27)
   t16 = zext<?>(v6152)
   t17 = zext<?>(v6168)
   t18 = zext<?>(v6192)
   t19 = (v6193 << 0x27)
   t20 = (v6226 * v6228)
   t21 = (v6228 - v6219)
   t22 = (v6230 - v6219)
   t23 = (v6219 + v6242)
   t24 = (v6246 - v6242)
   t25 = (v6234 - v6242)
   t26 = (v6254 + v6278)
   t27 = (v6270 - v6278)
   t28 = (v6298 + v6282)
   t29 = (v6559 * v3019)
   t30 = -(v6582)
   t31 = (v6596 * v6582)
   t32 = (v6598 - v6592)
   t33 = (v6610 + v6592)
   t34 = (v6582 + v6614)
   t35 = -(v6614)
   t36 = (v6638 + v6622)
   t37 = -(v6810)
   t38 = (v6800 - v6810)
   t39 = (v6836 + v6832)
   t40 = (v6838 - v6832)
   t41 = (v6862 + v6846)
   t42 = (v8261 ^ v8259)
   t43 = (v8263 * v8259)
   t44 = (v8274 >> 0x3c)
   t45 = (v8283 >> 0x20)
   t46 = (v8285 >> (zext<64>(extract<7:0>(v8276)) & 0x3f))
   t47 = (v8301 ^ v8299)
   t48 = (v8303 * v8299)
   t49 = (v8314 >> 0x3c)
   t50 = (v8323 >> 0x20)
   t51 = (v8325 >> (zext<64>(extract<7:0>(v8316)) & 0x3f))
   t52 = (v8292 ^ v8270)
   t53 = (v8339 * v8259)
   t54 = (v8332 ^ v8310)
   t55 = (v8350 * v8299)
   t56 = (v8346 ^ v8357)
   t57 = (v8368 ^ v8361)
   t58 = (v8401 ^ v8388)
   t59 = (v8403 * v8388)
   t60 = (v8414 >> 0x3c)
   t61 = (v8423 >> 0x20)
   t62 = (v8425 >> (zext<64>(extract<7:0>(v8416)) & 0x3f))
   t63 = (v8432 ^ v8410)
   t64 = (v8439 * v8388)
   t65 = (v8446 ^ v8357)
   t66 = (v8457 ^ v8450)
   t67 = (v8479 ^ v8477)
   t68 = (v8481 * v8477)
   t69 = (v8492 >> 0x3c)
   t70 = (v8501 >> 0x20)
   t71 = (v8503 >> (zext<64>(extract<7:0>(v8494)) & 0x3f))
   t72 = (v8510 ^ v8488)
   t73 = (v8517 * v8477)
   t74 = (v8524 ^ v8357)
   t75 = (v8535 ^ v8528)
   t76 = concat(0x0, ((v8549 == 1) ? 0x1 : 0x0))
   t77 = (v8568 ^ v8566)
   t78 = (v8570 * v8566)
   t79 = (v8581 >> 0x3c)
   t80 = (v8590 >> 0x20)
   t81 = (v8592 >> (zext<64>(extract<7:0>(v8583)) & 0x3f))
   t82 = (v8608 ^ v8606)
   t83 = (v8610 * v8606)
   t84 = (v8621 >> 0x3c)
   t85 = (v8630 >> 0x20)
   t86 = (v8632 >> (zext<64>(extract<7:0>(v8623)) & 0x3f))
   t87 = (v8599 ^ v8577)
   t88 = (v8646 * v8566)
   t89 = (v8639 ^ v8617)
   t90 = (v8657 * v8606)
   t91 = (v8653 ^ v8664)
   t92 = (v8675 ^ v8668)
   t93 = (v8686 ^ v8684)
   t94 = (v8688 * v8684)
   t95 = (v8699 >> 0x3c)
   t96 = (v8708 >> 0x20)
   t97 = (v8710 >> (zext<64>(extract<7:0>(v8701)) & 0x3f))
   t98 = (v8717 ^ v8695)
   t99 = (v8724 * v8684)
  t100 = (v8731 ^ v8664)
  t101 = (v8742 ^ v8735)
  t102 = (v8753 ^ v8751)
  t103 = (v8755 * v8751)
  t104 = (v8766 >> 0x3c)
  t105 = (v8775 >> 0x20)
  t106 = (v8777 >> (zext<64>(extract<7:0>(v8768)) & 0x3f))
  t107 = (v8744 | v8677)
  t108 = (v8784 ^ v8762)
  t109 = (v8798 * v8751)
  t110 = (v8805 ^ v8664)
  t111 = (v8816 ^ v8809)
  t112 = (v8818 | v8791)
  t113 = concat(0x0, ((v8841 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8847)
  t115 = (v8879 | v8866)
  t116 = (v8544 | v8370)
  t117 = (v8912 | v8459)
  t118 = concat(0x0, ((v8924 == 0) ? 0x1 : 0x0))
  t119 = concat(0x0, (((v8924 == 0) ? 0x1 : 0x0) & 0xc))
  t120 = zext<?>(v8943)
  t121 = (v8944 | v8881)
  t122 = (v8964 * v8957)
  t123 = (v8970 + v8966)
  t124 = (v8972 * v6083)
  t125 = (v9077 ^ v9075)
  t126 = (v9079 * v9075)
  t127 = (v9090 >> 0x3c)
  t128 = (v9099 >> 0x20)
  t129 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t130 = (v9108 ^ v9086)
  t131 = (v9124 ^ v9122)
  t132 = (v9126 * v9122)
  t133 = (v9137 >> 0x3c)
  t134 = (v9146 >> 0x20)
  t135 = (v9148 >> (zext<64>(extract<7:0>(v9139)) & 0x3f))
  t136 = (v9115 * v9075)
  t137 = (v9155 ^ v9133)
  t138 = (v9166 * v9122)
  t139 = (v9179 ^ v9177)
  t140 = (v9181 * v9177)
  t141 = (v9192 >> 0x3c)
  t142 = (v9201 >> 0x20)
  t143 = (v9203 >> (zext<64>(extract<7:0>(v9194)) & 0x3f))
  t144 = (v9210 ^ v9188)
  t145 = (v9217 * v9177)
  t146 = (v9224 ^ v9162)
  t147 = (v9235 ^ v9228)
  t148 = (v9246 ^ v9244)
  t149 = (v9248 * v9244)
  t150 = (v9259 >> 0x3c)
  t151 = (v9268 >> 0x20)
  t152 = (v9270 >> (zext<64>(extract<7:0>(v9261)) & 0x3f))
  t153 = (v9277 ^ v9255)
  t154 = (v9284 * v9244)
  t155 = (v9291 ^ v9162)
  t156 = (v9302 ^ v9295)
  t157 = (v9173 ^ v9162)
  t158 = (v9318 + v9311)
  t159 = (v9304 | v9237)
  t160 = concat(0x0, ((v9340 == 1) ? 0x1 : 0x0))
  t161 = (v9346 ^ v9344)
  t162 = (v9348 * v9344)
  t163 = (v9359 >> 0x3c)
  t164 = (v9368 >> 0x20)
  t165 = (v9370 >> (zext<64>(extract<7:0>(v9361)) & 0x3f))
  t166 = (v9377 ^ v9355)
  t167 = (v9384 * v9344)
  t168 = (v9391 ^ v9162)
  t169 = concat(0x0, ((v9410 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v9416)
  t171 = (v9439 ^ v9437)
  t172 = (v9441 * v9437)
  t173 = (v9452 >> 0x3c)
  t174 = (v9461 >> 0x20)
  t175 = (v9463 >> (zext<64>(extract<7:0>(v9454)) & 0x3f))
  t176 = (v9470 ^ v9448)
  t177 = (v9486 ^ v9484)
  t178 = (v9488 * v9484)
  t179 = (v9499 >> 0x3c)
  t180 = (v9508 >> 0x20)
  t181 = (v9510 >> (zext<64>(extract<7:0>(v9501)) & 0x3f))
  t182 = (v9477 * v9437)
  t183 = (v9517 ^ v9495)
  t184 = (v9528 * v9484)
  t185 = (v9524 ^ v9535)
  t186 = (v9548 ^ v9546)
  t187 = (v9550 * v9546)
  t188 = (v9561 >> 0x3c)
  t189 = (v9570 >> 0x20)
  t190 = (v9572 >> (zext<64>(extract<7:0>(v9563)) & 0x3f))
  t191 = (v9586 ^ v9539)
  t192 = (v9579 ^ v9557)
  t193 = (v9595 * v9546)
  t194 = (v9602 ^ v9535)
  t195 = (v9613 ^ v9606)
  t196 = (v9615 | v9588)
  t197 = (v9631 ^ v9629)
  t198 = (v9633 * v9629)
  t199 = (v9644 >> 0x3c)
  t200 = (v9653 >> 0x20)
  t201 = (v9655 >> (zext<64>(extract<7:0>(v9646)) & 0x3f))
  t202 = (v9662 ^ v9640)
  t203 = (v9669 * v9629)
  t204 = (v9676 ^ v9535)
  t205 = (v9687 ^ v9680)
  t206 = (v9320 * v9424)
  t207 = (v9713 - v9696)
  t208 = (v9689 | v9622)
  t209 = concat(0x0, ((v9752 == 1) ? 0x1 : 0x0))
  t210 = (v9758 ^ v9756)
  t211 = (v9760 * v9756)
  t212 = (v9771 >> 0x3c)
  t213 = (v9780 >> 0x20)
  t214 = (v9782 >> (zext<64>(extract<7:0>(v9773)) & 0x3f))
  t215 = zext<?>(v9796)
  t216 = (v9789 ^ v9767)
  t217 = (v9804 * v9756)
  t218 = (v9811 ^ v9535)
  t219 = (v9736 + v9696)
  t220 = (v9830 - v9822)
  t221 = (v9840 + v9832)
  t222 = (v9842 * v9797)
  t223 = (v9850 + v9822)
  t224 = (v9873 - v9854)
  t225 = (v9900 | v8370)
  t226 = concat(extract<63:8>(v9535), ((v9907 == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v9535), (((v9907 == 1) ? 0x1 : 0x0) & 0x1))
  t228 = (v9920 - v9927)
  t229 = (v9937 + v9929)
  t230 = (v9939 * v8881)
  t231 = (v9947 + v9927)
  t232 = (v9927 ^ v9970)
  t233 = (v9972 * v9970)
  t234 = (v9983 >> 0x3c)
  t235 = (v9992 >> 0x20)
  t236 = (v9994 >> (zext<64>(extract<7:0>(v9985)) & 0x3f))
  t237 = zext<?>(v10009)
  t238 = zext<?>(v10014)
  t239 = (v10001 ^ v9979)
  t240 = (v10022 * v9970)
  t241 = (v10029 ^ v8357)
  t242 = (v10033 - v9854)
  t243 = (v10040 - v9896)
  t244 = (v10056 + v10048)
  t245 = (v10068 ^ v10066)
  t246 = (v10070 * v10066)
  t247 = (v10081 >> 0x3c)
  t248 = (v10090 >> 0x20)
  t249 = (v10092 >> (zext<64>(extract<7:0>(v10083)) & 0x3f))
  t250 = (v10099 ^ v10077)
  t251 = (v10106 * v10066)
  t252 = (v10113 ^ v8664)
  t253 = (v10058 * v10015)
  t254 = (v9896 + v10124)
  t255 = (v10130 + v9854)
  t256 = (v10140 - v9854)
  t257 = (v10142 - v9896)
  t258 = (v10150 - v10124)
  t259 = (v10166 - v10132)
  t260 = (v10158 - v10178)
  t261 = (v10190 + v10182)
  t262 = (v10132 + v8997)
  t263 = (v10200 + v10178)
  t264 = (v10216 + v10208)
  t265 = (v10192 * v10226)
  t266 = (v10218 + v10228)
  t267 = (v10251 - v9311)
  t268 = (v10263 + v9311)
  t269 = (v9815 - v10267)
  t270 = (v10283 + v10275)
  t271 = (v10285 * v9797)
  t272 = (v10308 | v10261)
  t273 = (v10319 * v10310)
  t274 = (v10344 + v10327)
  t275 = (v10346 * v9797)
  t276 = (v10369 | v10261)
  t277 = (v10378 - v8564)
  t278 = (v10390 * v8564)
  t279 = (v10412 | v10176)
  t280 = (v10414 * v8564)
  t281 = (v10436 * v8564)
  t282 = (v10442 * v10380)
  t283 = (v8564 + v10444)
  t284 = (v10456 - v10448)
  t285 = (v10444 + v10466)
  t286 = (v10380 - v10470)
  t287 = (v10486 * v10342)
  t288 = (v10488 + v10505)
  t289 = (v10505 - v10448)
  t290 = (v10519 + v10496)
  t291 = (v10478 * v10128)
  t292 = (v10527 - v10466)
  t293 = (v10539 - v10535)
  t294 = (v10555 + v10547)
  t295 = (v10507 - v10448)
  t296 = (v10569 - v10466)
  t297 = (v10577 - v10535)
  t298 = (v10585 - v10565)
  t299 = (v10601 + v10593)
  t300 = (v10466 + v10448)
  t301 = (v10611 + v10535)
  t302 = (v10619 + v10565)
  t303 = (v10603 * v10226)
  t304 = (v10627 + v10635)
  t305 = (v10677 - v10684)
  t306 = (v10694 + v10686)
  t307 = (v10696 * v10704)
  t308 = (v10706 + v10684)
  t309 = (v10729 * v10731)
  t310 = (v10733 + v10397)
  t311 = (v10731 * v10745)
  t312 = (v10747 + v10438)
  t313 = (v10751 * v10226)
  t314 = (v10759 + v10737)
  t315 = (v10797 - v10354)
  t316 = (v10807 + v10799)
  t317 = (v10799 - v10819)
  t318 = (v10831 + v10823)
  t319 = (v10833 * v10128)
  t320 = (v10128 | v10817)
  t321 = (v10371 * v10868)
  t322 = (v10866 + v10876)
  t323 = -(v10880)
  t324 = (v10888 * v10845)
  t325 = (v10876 + v10896)
  t326 = (v10868 - v10900)
  t327 = (v10896 + v10880)
  t328 = (v10916 - v10896)
  t329 = (v10924 + v10936)
  t330 = (v10926 - v10936)
  t331 = (v10948 * v10956)
  t332 = (v10958 + v10940)
  t333 = (v10981 * v10983)
  t334 = (v10985 * v10704)
  t335 = (v10989 + v10983)
  t336 = (v10117 - v10267)
  t337 = (v11025 - v11033)
  t338 = (v11043 + v11035)
  t339 = (v10267 + v8997)
  t340 = (v11053 + v11033)
  t341 = (v11069 + v11061)
  t342 = (v11045 * v10956)
  t343 = (v11071 + v11079)
  t344 = (v10823 - v10841)
  t345 = (v11110 + v11102)
  t346 = (v11102 - v11120)
  t347 = (v11132 + v11124)
  t348 = (v11134 * v10956)
  t349 = (v10511 + v10354)
  t350 = (v11146 + v10819)
  t351 = (v11154 + v10841)
  t352 = (v11162 + v11120)
  t353 = (v11170 + v11142)
  t354 = (v11186 + v11178)
  t355 = (v11188 + v10232)
  t356 = zext<?>(v11313)
  t357 = (v11314 * v11316)
  t358 = zext<?>(v11322)
  t359 = zext<?>(v11325)
  t360 = concat(extract<63:8>(v11238), 0x0)
  t361 = concat(extract<63:8>(v11238), 0x8)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2051)
  t398 = extract<55:48>(v2051)
  t399 = extract<47:40>(v2051)
  t400 = extract<39:32>(v2051)
  t401 = extract<31:24>(v2051)
  t402 = extract<23:16>(v2051)
  t403 = extract<15:8>(v2051)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2403)
  t426 = extract<55:48>(v2403)
  t427 = extract<47:40>(v2403)
  t428 = extract<39:32>(v2403)
  t429 = extract<31:24>(v2403)
  t430 = extract<23:16>(v2403)
  t431 = extract<15:8>(v2403)
  t432 = extract<63:56>(v2059)
  t433 = extract<55:48>(v2059)
  t434 = extract<47:40>(v2059)
  t435 = extract<39:32>(v2059)
  t436 = extract<31:24>(v2059)
  t437 = extract<23:16>(v2059)
  t438 = extract<15:8>(v2059)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2805)
  t447 = extract<55:48>(v2805)
  t448 = extract<47:40>(v2805)
  t449 = extract<39:32>(v2805)
  t450 = extract<31:24>(v2805)
  t451 = extract<23:16>(v2805)
  t452 = extract<15:8>(v2805)
  t453 = extract<63:56>(v2818)
  t454 = extract<55:48>(v2818)
  t455 = extract<47:40>(v2818)
  t456 = extract<39:32>(v2818)
  t457 = extract<31:24>(v2818)
  t458 = extract<23:16>(v2818)
  t459 = extract<15:8>(v2818)
  t460 = extract<63:56>(v2831)
  t461 = extract<55:48>(v2831)
  t462 = extract<47:40>(v2831)
  t463 = extract<39:32>(v2831)
  t464 = extract<31:24>(v2831)
  t465 = extract<23:16>(v2831)
  t466 = extract<15:8>(v2831)
  t467 = extract<63:56>(v2947)
  t468 = extract<55:48>(v2947)
  t469 = extract<47:40>(v2947)
  t470 = extract<39:32>(v2947)
  t471 = extract<31:24>(v2947)
  t472 = extract<23:16>(v2947)
  t473 = extract<15:8>(v2947)
  t474 = extract<63:56>(v2993)
  t475 = extract<55:48>(v2993)
  t476 = extract<47:40>(v2993)
  t477 = extract<39:32>(v2993)
  t478 = extract<31:24>(v2993)
  t479 = extract<23:16>(v2993)
  t480 = extract<15:8>(v2993)
  t481 = extract<63:56>(v3019)
  t482 = extract<55:48>(v3019)
  t483 = extract<47:40>(v3019)
  t484 = extract<39:32>(v3019)
  t485 = extract<31:24>(v3019)
  t486 = extract<23:16>(v3019)
  t487 = extract<15:8>(v3019)
  t488 = extract<63:56>(v3032)
  t489 = extract<55:48>(v3032)
  t490 = extract<47:40>(v3032)
  t491 = extract<39:32>(v3032)
  t492 = extract<31:24>(v3032)
  t493 = extract<23:16>(v3032)
  t494 = extract<15:8>(v3032)
  t495 = extract<63:56>(v3045)
  t496 = extract<55:48>(v3045)
  t497 = extract<47:40>(v3045)
  t498 = extract<39:32>(v3045)
  t499 = extract<31:24>(v3045)
  t500 = extract<23:16>(v3045)
  t501 = extract<15:8>(v3045)
  t502 = extract<63:56>(v3058)
  t503 = extract<55:48>(v3058)
  t504 = extract<47:40>(v3058)
  t505 = extract<39:32>(v3058)
  t506 = extract<31:24>(v3058)
  t507 = extract<23:16>(v3058)
  t508 = extract<15:8>(v3058)
  t509 = extract<63:56>(v3071)
  t510 = extract<55:48>(v3071)
  t511 = extract<47:40>(v3071)
  t512 = extract<39:32>(v3071)
  t513 = extract<31:24>(v3071)
  t514 = extract<23:16>(v3071)
  t515 = extract<15:8>(v3071)
  t516 = extract<63:56>(v5821)
  t517 = extract<55:48>(v5821)
  t518 = extract<47:40>(v5821)
  t519 = extract<39:32>(v5821)
  t520 = extract<31:24>(v5821)
  t521 = extract<23:16>(v5821)
  t522 = extract<15:8>(v5821)
  t523 = extract<63:56>(v5869)
  t524 = extract<55:48>(v5869)
  t525 = extract<47:40>(v5869)
  t526 = extract<39:32>(v5869)
  t527 = extract<31:24>(v5869)
  t528 = extract<23:16>(v5869)
  t529 = extract<15:8>(v5869)
  t530 = extract<63:56>(v5992)
  t531 = extract<55:48>(v5992)
  t532 = extract<47:40>(v5992)
  t533 = extract<39:32>(v5992)
  t534 = extract<31:24>(v5992)
  t535 = extract<23:16>(v5992)
  t536 = extract<15:8>(v5992)
  t537 = extract<31:0>(v6134)
  t538 = (v6127 - v6120)
  t539 = (extract<31:0>(v6134) + zext<?>(v6162))
  t540 = (v6168 - (v6152 + zext<?>(v6186)))
  t541 = extract<63:56>(v6083)
  t542 = extract<55:48>(v6083)
  t543 = extract<47:40>(v6083)
  t544 = extract<39:32>(v6083)
  t545 = extract<31:24>(v6083)
  t546 = extract<23:16>(v6083)
  t547 = extract<15:8>(v6083)
  t548 = extract<63:56>(v6302)
  t549 = extract<55:48>(v6302)
  t550 = extract<47:40>(v6302)
  t551 = extract<39:32>(v6302)
  t552 = extract<31:24>(v6302)
  t553 = extract<23:16>(v6302)
  t554 = extract<15:8>(v6302)
  t555 = extract<63:56>(v6567)
  t556 = extract<55:48>(v6567)
  t557 = extract<47:40>(v6567)
  t558 = extract<39:32>(v6567)
  t559 = extract<31:24>(v6567)
  t560 = extract<23:16>(v6567)
  t561 = extract<15:8>(v6567)
  t562 = extract<63:56>(v6642)
  t563 = extract<55:48>(v6642)
  t564 = extract<47:40>(v6642)
  t565 = extract<39:32>(v6642)
  t566 = extract<31:24>(v6642)
  t567 = extract<23:16>(v6642)
  t568 = extract<15:8>(v6642)
  t569 = extract<63:56>(v6866)
  t570 = extract<55:48>(v6866)
  t571 = extract<47:40>(v6866)
  t572 = extract<39:32>(v6866)
  t573 = extract<31:24>(v6866)
  t574 = extract<23:16>(v6866)
  t575 = extract<15:8>(v6866)
  t576 = extract<63:56>(v7199)
  t577 = extract<55:48>(v7199)
  t578 = extract<47:40>(v7199)
  t579 = extract<39:32>(v7199)
  t580 = extract<31:24>(v7199)
  t581 = extract<23:16>(v7199)
  t582 = extract<15:8>(v7199)
  t583 = extract<63:56>(v8370)
  t584 = extract<55:48>(v8370)
  t585 = extract<47:40>(v8370)
  t586 = extract<39:32>(v8370)
  t587 = extract<31:24>(v8370)
  t588 = extract<23:16>(v8370)
  t589 = extract<15:8>(v8370)
  t590 = extract<63:56>(v8048)
  t591 = extract<55:48>(v8048)
  t592 = extract<47:40>(v8048)
  t593 = extract<39:32>(v8048)
  t594 = extract<31:24>(v8048)
  t595 = extract<23:16>(v8048)
  t596 = extract<15:8>(v8048)
  t597 = extract<63:56>(v8459)
  t598 = extract<55:48>(v8459)
  t599 = extract<47:40>(v8459)
  t600 = extract<39:32>(v8459)
  t601 = extract<31:24>(v8459)
  t602 = extract<23:16>(v8459)
  t603 = extract<15:8>(v8459)
  t604 = (extract<31:0>(v8845) & 0x1)
  t605 = extract<63:56>(v8848)
  t606 = extract<55:48>(v8848)
  t607 = extract<47:40>(v8848)
  t608 = extract<39:32>(v8848)
  t609 = extract<31:24>(v8847)
  t610 = extract<23:16>(v8847)
  t611 = extract<15:8>(v8847)
  t612 = extract<63:56>(v8881)
  t613 = extract<55:48>(v8881)
  t614 = extract<47:40>(v8881)
  t615 = extract<39:32>(v8881)
  t616 = extract<31:24>(v8881)
  t617 = extract<23:16>(v8881)
  t618 = extract<15:8>(v8881)
  t619 = (((v8924 == 0) ? 0x1 : 0x0) & 0xc)
  t620 = zext<?>(v8942)
  t621 = extract<63:56>(v8944)
  t622 = extract<55:48>(v8944)
  t623 = extract<47:40>(v8944)
  t624 = extract<39:32>(v8944)
  t625 = extract<31:24>(v8943)
  t626 = extract<23:16>(v8943)
  t627 = extract<15:8>(v8943)
  t628 = extract<63:56>(v8982)
  t629 = extract<55:48>(v8982)
  t630 = extract<47:40>(v8982)
  t631 = extract<39:32>(v8982)
  t632 = extract<31:24>(v8982)
  t633 = extract<23:16>(v8982)
  t634 = extract<15:8>(v8982)
  t635 = extract<63:56>(v9010)
  t636 = extract<55:48>(v9010)
  t637 = extract<47:40>(v9010)
  t638 = extract<39:32>(v9010)
  t639 = extract<31:24>(v9010)
  t640 = extract<23:16>(v9010)
  t641 = extract<15:8>(v9010)
  t642 = extract<63:56>(v9023)
  t643 = extract<55:48>(v9023)
  t644 = extract<47:40>(v9023)
  t645 = extract<39:32>(v9023)
  t646 = extract<31:24>(v9023)
  t647 = extract<23:16>(v9023)
  t648 = extract<15:8>(v9023)
  t649 = extract<63:56>(v9036)
  t650 = extract<55:48>(v9036)
  t651 = extract<47:40>(v9036)
  t652 = extract<39:32>(v9036)
  t653 = extract<31:24>(v9036)
  t654 = extract<23:16>(v9036)
  t655 = extract<15:8>(v9036)
  t656 = extract<63:56>(v9049)
  t657 = extract<55:48>(v9049)
  t658 = extract<47:40>(v9049)
  t659 = extract<39:32>(v9049)
  t660 = extract<31:24>(v9049)
  t661 = extract<23:16>(v9049)
  t662 = extract<15:8>(v9049)
  t663 = (v9395 - v9402)
  t664 = (extract<31:0>(v9414) & extract<31:0>(v9342))
  t665 = extract<63:56>(v9417)
  t666 = extract<55:48>(v9417)
  t667 = extract<47:40>(v9417)
  t668 = extract<39:32>(v9417)
  t669 = extract<31:24>(v9416)
  t670 = extract<23:16>(v9416)
  t671 = extract<15:8>(v9416)
  t672 = (extract<31:0>(v9754) & 0x1)
  t673 = extract<63:56>(v9951)
  t674 = extract<55:48>(v9951)
  t675 = extract<47:40>(v9951)
  t676 = extract<39:32>(v9951)
  t677 = extract<31:24>(v9951)
  t678 = extract<23:16>(v9951)
  t679 = extract<15:8>(v9951)
  t680 = (((v9907 == 1) ? 0x1 : 0x0) & 0x1)
  t681 = zext<?>(v10008)
  t682 = (extract<31:0>(v10012) & v10009)
  t683 = extract<63:56>(v10232)
  t684 = extract<55:48>(v10232)
  t685 = extract<47:40>(v10232)
  t686 = extract<39:32>(v10232)
  t687 = extract<31:24>(v10232)
  t688 = extract<23:16>(v10232)
  t689 = extract<15:8>(v10232)
  t690 = extract<63:56>(v10293)
  t691 = extract<55:48>(v10293)
  t692 = extract<47:40>(v10293)
  t693 = extract<39:32>(v10293)
  t694 = extract<31:24>(v10293)
  t695 = extract<23:16>(v10293)
  t696 = extract<15:8>(v10293)
  t697 = extract<63:56>(v10327)
  t698 = extract<55:48>(v10327)
  t699 = extract<47:40>(v10327)
  t700 = extract<39:32>(v10327)
  t701 = extract<31:24>(v10327)
  t702 = extract<23:16>(v10327)
  t703 = extract<15:8>(v10327)
  t704 = extract<63:56>(v10354)
  t705 = extract<55:48>(v10354)
  t706 = extract<47:40>(v10354)
  t707 = extract<39:32>(v10354)
  t708 = extract<31:24>(v10354)
  t709 = extract<23:16>(v10354)
  t710 = extract<15:8>(v10354)
  t711 = extract<63:56>(v10397)
  t712 = extract<55:48>(v10397)
  t713 = extract<47:40>(v10397)
  t714 = extract<39:32>(v10397)
  t715 = extract<31:24>(v10397)
  t716 = extract<23:16>(v10397)
  t717 = extract<15:8>(v10397)
  t718 = extract<63:56>(v10421)
  t719 = extract<55:48>(v10421)
  t720 = extract<47:40>(v10421)
  t721 = extract<39:32>(v10421)
  t722 = extract<31:24>(v10421)
  t723 = extract<23:16>(v10421)
  t724 = extract<15:8>(v10421)
  t725 = extract<63:56>(v10651)
  t726 = extract<55:48>(v10651)
  t727 = extract<47:40>(v10651)
  t728 = extract<39:32>(v10651)
  t729 = extract<31:24>(v10651)
  t730 = extract<23:16>(v10651)
  t731 = extract<15:8>(v10651)
  t732 = extract<63:56>(v10647)
  t733 = extract<55:48>(v10647)
  t734 = extract<47:40>(v10647)
  t735 = extract<39:32>(v10647)
  t736 = extract<31:24>(v10647)
  t737 = extract<23:16>(v10647)
  t738 = extract<15:8>(v10647)
  t739 = extract<63:56>(v10710)
  t740 = extract<55:48>(v10710)
  t741 = extract<47:40>(v10710)
  t742 = extract<39:32>(v10710)
  t743 = extract<31:24>(v10710)
  t744 = extract<23:16>(v10710)
  t745 = extract<15:8>(v10710)
  t746 = extract<63:56>(v10763)
  t747 = extract<55:48>(v10763)
  t748 = extract<47:40>(v10763)
  t749 = extract<39:32>(v10763)
  t750 = extract<31:24>(v10763)
  t751 = extract<23:16>(v10763)
  t752 = extract<15:8>(v10763)
  t753 = extract<63:56>(v10782)
  t754 = extract<55:48>(v10782)
  t755 = extract<47:40>(v10782)
  t756 = extract<39:32>(v10782)
  t757 = extract<31:24>(v10782)
  t758 = extract<23:16>(v10782)
  t759 = extract<15:8>(v10782)
  t760 = extract<63:56>(v10962)
  t761 = extract<55:48>(v10962)
  t762 = extract<47:40>(v10962)
  t763 = extract<39:32>(v10962)
  t764 = extract<31:24>(v10962)
  t765 = extract<23:16>(v10962)
  t766 = extract<15:8>(v10962)
  t767 = extract<63:56>(v10993)
  t768 = extract<55:48>(v10993)
  t769 = extract<47:40>(v10993)
  t770 = extract<39:32>(v10993)
  t771 = extract<31:24>(v10993)
  t772 = extract<23:16>(v10993)
  t773 = extract<15:8>(v10993)
  t774 = extract<63:56>(v11012)
  t775 = extract<55:48>(v11012)
  t776 = extract<47:40>(v11012)
  t777 = extract<39:32>(v11012)
  t778 = extract<31:24>(v11012)
  t779 = extract<23:16>(v11012)
  t780 = extract<15:8>(v11012)
  t781 = extract<63:56>(v11083)
  t782 = extract<55:48>(v11083)
  t783 = extract<47:40>(v11083)
  t784 = extract<39:32>(v11083)
  t785 = extract<31:24>(v11083)
  t786 = extract<23:16>(v11083)
  t787 = extract<15:8>(v11083)
  t788 = extract<7:0>(v11288)
  t789 = zext<?>(v11312)
  t790 = zext<?>(v11318)
  t791 = concat(v11318, v11318)
  t792 = (v11238 - 0x40)
  t793 = (v11238 - 0x320)
  t794 = extract<63:56>(v11284)
  t795 = extract<55:48>(v11284)
  t796 = extract<47:40>(v11284)
  t797 = extract<39:32>(v11284)
  t798 = extract<31:24>(v11284)
  t799 = extract<23:16>(v11284)
  t800 = extract<15:8>(v11284)
  t801 = extract<63:56>(v11238)
  t802 = extract<55:48>(v11238)
  t803 = extract<47:40>(v11238)
  t804 = extract<39:32>(v11238)
  t805 = extract<31:24>(v11238)
  t806 = extract<23:16>(v11238)
  t807 = extract<15:8>(v11238)
  t808 = extract<63:56>(v11318)
  t809 = extract<55:48>(v11318)
  t810 = extract<47:40>(v11318)
  t811 = extract<39:32>(v11318)
  t812 = extract<31:24>(v11318)
  t813 = extract<23:16>(v11318)
  t814 = extract<15:8>(v11318)
  t815 = extract<63:56>(v11232)
  t816 = extract<55:48>(v11232)
  t817 = extract<47:40>(v11232)
  t818 = extract<39:32>(v11232)
  t819 = extract<31:24>(v11232)
  t820 = extract<23:16>(v11232)
  t821 = extract<15:8>(v11232)
  t822 = extract<63:56>(v11310)
  t823 = extract<55:48>(v11310)
  t824 = extract<47:40>(v11310)
  t825 = extract<39:32>(v11310)
  t826 = extract<31:24>(v11310)
  t827 = extract<23:16>(v11310)
  t828 = extract<15:8>(v11310)
  t829 = extract<63:56>(v11282)
  t830 = extract<55:48>(v11282)
  t831 = extract<47:40>(v11282)
  t832 = extract<39:32>(v11282)
  t833 = extract<31:24>(v11282)
  t834 = extract<23:16>(v11282)
  t835 = extract<15:8>(v11282)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14254c122: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d50dd7: mov rbp, rsp
    rbp = v2770;

    // 0x140d50de1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d50de9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d50df2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140d50dfe: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140d50e0a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140d50e12: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d50e4f: mov r8, rdx
    r8 = v2904;

    // 0x140d50e70: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140d50e7f: imul rsi, r8
    rsi = v2939;

    // 0x140d50e89: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d50e95: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140d50ea4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d50eb0: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140d50ebf: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140d50ece: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140d50edd: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140d50eec: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140d50f1c: mov r9, rdi
    r9 = v3097;

    // 0x140d50f22: mov rsi, r10
    rsi = v2844;

    // 0x140d50f25: mov r11, r9
    r11 = v3101;

    // 0x140d50f35: mov r14, rax
    r14 = v3086;

    // 0x140d50f38: xor r14, rbx
    r14 = v3121;

    // 0x140d50f3f: mov rcx, r14
    rcx = v3132;

    // 0x140d50f46: mov rdx, r14
    rdx = v3132;

    // 0x140d50f6e: mov rbx, rax
    rbx = v3086;

    // 0x140d50f71: xor rbx, r11
    rbx = v3182;

    // 0x140d50f78: mov rcx, rbx
    rcx = v3193;

    // 0x140d50f7f: mov r14, rbx
    r14 = v3193;

    // 0x140d50faa: mov r14, rax
    r14 = v3086;

    // 0x140d50fb1: xor r14, rbx
    r14 = v3249;

    // 0x140d50fb8: mov rcx, r14
    rcx = v3271;

    // 0x140d50fbf: mov r15, r14
    r15 = v3271;

    // 0x140d50fe2: or rcx, r11
    rcx = v3242;

    // 0x140d50ff2: mov r14, rax
    r14 = v3086;

    // 0x140d50ff5: xor r14, r11
    r14 = v3343;

    // 0x140d50ffc: mov rcx, r14
    rcx = v3354;

    // 0x140d51003: mov r15, r14
    r15 = v3354;

    // 0x140d5102e: imul r10, rcx
    r10 = v3163;

    // 0x140d51032: mov rax, rcx
    rax = v3415;

    // 0x140d5105f: imul r11, qword ptr [rbp - 8]
    r11 = v3466;

    // 0x140d51086: mov rcx, r9
    rcx = v3101;

    // 0x140d510b7: mov r13, r11
    r13 = v3504;

    // 0x140d510ba: mov r12, r11
    r12 = v3504;

    // 0x140d510bd: xor r12, r15
    r12 = v3563;

    // 0x140d510c4: mov rcx, r12
    rcx = v3587;

    // 0x140d510cb: mov r14, r12
    r14 = v3587;

    // 0x140d510f3: mov r15, r13
    r15 = v3576;

    // 0x140d510f6: mov r12, r13
    r12 = v3576;

    // 0x140d510f9: xor r15, r9
    r15 = v3637;

    // 0x140d51100: mov rcx, r15
    rcx = v3650;

    // 0x140d51107: mov r13, r15
    r13 = v3650;

    // 0x140d51118: imul rbx, rax
    rbx = v3538;

    // 0x140d51142: mov r14, r12
    r14 = v3641;

    // 0x140d51145: mov rax, r12
    rax = v3641;

    // 0x140d5114c: xor r14, r9
    r14 = v3730;

    // 0x140d51153: mov rcx, r14
    rcx = v3754;

    // 0x140d5115a: mov r12, r14
    r12 = v3754;

    // 0x140d5118c: or rcx, r15
    rcx = v3710;

    // 0x140d5119d: xor rax, r14
    rax = v3846;

    // 0x140d511a4: mov rcx, rax
    rcx = v3855;

    // 0x140d511ab: mov r12, rax
    r12 = v3855;

    // 0x140d511e9: imul r11, rax
    r11 = v3618;

    // 0x140d51210: mov rax, qword ptr [rbp - 8]
    rax = v2904;

    // 0x140d51218: add r8, rcx
    r8 = v4011;

    // 0x140d51225: mov r10, qword ptr [rbp - 0x20]
    r10 = v2980;

    // 0x140d51243: mov r9, qword ptr [rbp - 0x10]
    r9 = v2846;

    // 0x140d51253: mov r12, qword ptr [rbp - 0x38]
    r12 = v3415;

    // 0x140d51257: imul rdi, r12
    rdi = v4074;

    // 0x140d51261: imul rcx, rax
    rcx = v4104;

    // 0x140d5128f: mov r14, qword ptr [rbp - 0x68]
    r14 = v3086;

    // 0x140d51293: mov rdi, r14
    rdi = v4161;

    // 0x140d51296: xor rdi, rsi
    rdi = v4159;

    // 0x140d5129d: mov rcx, rdi
    rcx = v4172;

    // 0x140d512a4: mov rax, rdi
    rax = v4172;

    // 0x140d512b8: mov r11, r14
    r11 = v4161;

    // 0x140d512bb: mov r15, r14
    r15 = v4161;

    // 0x140d512be: xor r11, r9
    r11 = v4201;

    // 0x140d512c5: mov rcx, r11
    rcx = v4214;

    // 0x140d512cc: mov r14, r11
    r14 = v4214;

    // 0x140d512ee: mov r9, r15
    r9 = v4205;

    // 0x140d512f1: xor r9, rdi
    r9 = v4265;

    // 0x140d512f8: mov rcx, r9
    rcx = v4276;

    // 0x140d512ff: mov rsi, r9
    rsi = v4276;

    // 0x140d5131d: mov r9, r15
    r9 = v4205;

    // 0x140d51320: xor r9, rdi
    r9 = v4323;

    // 0x140d51327: mov rcx, r9
    rcx = v4334;

    // 0x140d5132e: mov r11, r9
    r11 = v4334;

    // 0x140d51383: mov r14, r15
    r14 = v4205;

    // 0x140d51386: mov r11, r15
    r11 = v4205;

    // 0x140d51389: xor r11, r9
    r11 = v4443;

    // 0x140d51390: mov rcx, r11
    rcx = v4456;

    // 0x140d51397: mov r15, r11
    r15 = v4456;

    // 0x140d513d0: mov r9, rax
    r9 = v4521;

    // 0x140d513e1: mov rsi, r14
    rsi = v4445;

    // 0x140d513e4: xor rsi, rax
    rsi = v4541;

    // 0x140d513eb: mov rcx, rsi
    rcx = v4552;

    // 0x140d513f2: mov r11, rsi
    r11 = v4552;

    // 0x140d5140e: mov rax, r11
    rax = v4592;

    // 0x140d51411: sub rax, rdi
    rax = v4614;

    // 0x140d51421: imul r9, r12
    r9 = v4626;

    // 0x140d5142f: mov rsi, r8
    rsi = v4515;

    // 0x140d51432: xor r8, rax
    r8 = v4638;

    // 0x140d51439: mov rcx, r8
    rcx = v4649;

    // 0x140d51440: mov rdx, r8
    rdx = v4649;

    // 0x140d5144a: add r9, rdi
    r9 = v4634;

    // 0x140d5145e: mov rdi, rsi
    rdi = v4640;

    // 0x140d51461: xor rdi, rax
    rdi = v4697;

    // 0x140d51468: mov rcx, rdi
    rcx = v4708;

    // 0x140d5146f: mov r8, rdi
    r8 = v4708;

    // 0x140d51480: mov r15, qword ptr [rbp - 8]
    r15 = v2904;

    // 0x140d5149e: imul r14, rax
    r14 = v4761;

    // 0x140d514c1: mov r8, rsi
    r8 = v4640;

    // 0x140d514c4: xor r8, rdi
    r8 = v4812;

    // 0x140d514cb: mov rcx, r8
    rcx = v4823;

    // 0x140d514d2: mov r11, r8
    r11 = v4823;

    // 0x140d51506: mov r11, rsi
    r11 = v4640;

    // 0x140d51510: xor r11, r8
    r11 = v4896;

    // 0x140d51517: mov rcx, r11
    rcx = v4918;

    // 0x140d5151e: mov r12, r11
    r12 = v4918;

    // 0x140d51525: shr r12, cl
    r12 = v4933;

    // 0x140d51560: mov rdi, rsi
    rdi = v4640;

    // 0x140d51563: xor rdi, rax
    rdi = v5011;

    // 0x140d5156a: mov rcx, rdi
    rcx = v5022;

    // 0x140d51571: mov rsi, rdi
    rsi = v5022;

    // 0x140d5158c: mov rax, rsi
    rax = v5062;

    // 0x140d515ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3641;

    // 0x140d515b0: xor rdx, rax
    rdx = v5108;

    // 0x140d515b7: mov rcx, rdx
    rcx = v5119;

    // 0x140d515be: mov rsi, rdx
    rsi = v5119;

    // 0x140d515d9: imul r11, rbx
    r11 = v5100;

    // 0x140d515dd: mov rax, rsi
    rax = v5159;

    // 0x140d515f3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3006;

    // 0x140d515f7: mov r12, rsi
    r12 = v5209;

    // 0x140d515fa: xor r12, rdx
    r12 = v5207;

    // 0x140d51601: mov rcx, r12
    rcx = v5220;

    // 0x140d51608: mov r10, r12
    r10 = v5220;

    // 0x140d51630: mov r12, rsi
    r12 = v5209;

    // 0x140d51633: xor r12, rax
    r12 = v5270;

    // 0x140d5163a: mov rcx, r12
    rcx = v5281;

    // 0x140d51641: mov rdx, r12
    rdx = v5281;

    // 0x140d51652: mov rax, qword ptr [rbp - 0x18]
    rax = v3936;

    // 0x140d5165d: imul r8, rax
    r8 = v5251;

    // 0x140d51681: mov r12, rsi
    r12 = v5209;

    // 0x140d51684: xor r12, r10
    r12 = v5371;

    // 0x140d5168b: mov rcx, r12
    rcx = v5382;

    // 0x140d51692: mov r13, r12
    r13 = v5382;

    // 0x140d516c7: mov rax, rsi
    rax = v5209;

    // 0x140d516ca: xor rax, r12
    rax = v5455;

    // 0x140d516d1: mov rcx, rax
    rcx = v5466;

    // 0x140d516d8: mov r13, rax
    r13 = v5466;

    // 0x140d51704: mov r12, rax
    r12 = v5527;

    // 0x140d51711: xor rsi, rax
    rsi = v5536;

    // 0x140d51718: mov rcx, rsi
    rcx = v5545;

    // 0x140d5171f: mov r13, rsi
    r13 = v5545;

    // 0x140d5173a: mov rax, r13
    rax = v5592;

    // 0x140d51774: mov r13, r12
    r13 = v5574;

    // 0x140d51777: add rax, rcx
    rax = v5688;

    // 0x140d5177a: mov rdi, rax
    rdi = v5702;

    // 0x140d51784: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x140d51791: mov r8, qword ptr [rbp - 0x40]
    r8 = v3641;

    // 0x140d51795: mov rax, r8
    rax = v5742;

    // 0x140d5179b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x140d5179f: sub rdx, rax
    rdx = v5753;

    // 0x140d517a2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3415;

    // 0x140d517a6: or rsi, qword ptr [rbp - 0x50]
    rsi = v5763;

    // 0x140d517ae: mov r9, qword ptr [rbp - 0x48]
    r9 = v4769;

    // 0x140d517b5: mov rcx, rsi
    rcx = v5785;

    // 0x140d517b8: or rcx, r12
    rcx = v5792;

    // 0x140d517bb: mov r15, qword ptr [rbp - 0x18]
    r15 = v5323;

    // 0x140d517c2: or rcx, rbx
    rcx = v5803;

    // 0x140d517c5: imul rdx, rcx
    rdx = v5755;

    // 0x140d517c9: add rdx, rax
    rdx = v5817;

    // 0x140d517cc: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140d517d9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2818;

    // 0x140d517e0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3045;

    // 0x140d517e7: sub rdx, rdi
    rdx = t1;

    // 0x140d517ea: imul rdx, rcx
    rdx = v5857;

    // 0x140d517ee: add rdx, rdi
    rdx = t2;

    // 0x140d51803: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2831;

    // 0x140d5180a: sub rdx, rax
    rdx = t3;

    // 0x140d51817: add rcx, rdx
    rcx = t4;

    // 0x140d51834: or r15, r13
    r15 = v5801;

    // 0x140d5183b: or rdi, qword ptr [rbp - 0x70]
    rdi = v2874;

    // 0x140d5183f: or rdi, r15
    rdi = v5939;

    // 0x140d51845: imul rdi, rcx
    rdi = v5909;

    // 0x140d51856: add rcx, rdi
    rcx = t5;

    // 0x140d5186b: mov rdx, rax
    rdx = v6013;

    // 0x140d5186e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2947;

    // 0x140d51875: sub rdx, rdi
    rdx = t6;

    // 0x140d51878: imul rdx, r9
    rdx = v6025;

    // 0x140d51886: imul rcx, rdi
    rcx = t7;

    // 0x140d5188a: sub rcx, rdx
    rcx = t8;

    // 0x140d5188d: imul rcx, rbx
    rcx = v6043;

    // 0x140d51891: add rcx, rdx
    rcx = t9;

    // 0x140d51894: add rdi, rcx
    rdi = t10;

    // 0x140d51897: neg rcx
    rcx = t11;

    // 0x140d5189a: imul rcx, r15
    rcx = v6071;

    // 0x140d5189e: add rcx, rdi
    rcx = t12;

    // 0x140d518a1: mov rdx, r8
    rdx = v5742;

    // 0x140d518a4: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3058;

    // 0x140d518ab: or rdx, r11
    rdx = v6093;

    // 0x140d518ae: lea rdi, [r8 + r11]
    rdi = v6093;

    // 0x140d518b2: mov r14, r8
    r14 = v5742;

    // 0x140d518b5: mov r8, rdi
    r8 = v6102;

    // 0x140d518c5: mov r10, r11
    r10 = v6093;

    // 0x140d518c8: and r10, r9
    r10 = t13;

    // 0x140d518cb: and r8, r9
    r8 = t14;

    // 0x140d518ce: shr r11, 0x27
    r11 = t15;

    // 0x140d518d2: mov rdx, r14
    rdx = v6104;

    // 0x140d518dc: or r14d, r11d
    r14 = t16;

    // 0x140d518e2: adc edx, r11d
    rdx = t17;

    // 0x140d518eb: sbb edx, r14d
    rdx = t18;

    // 0x140d518f6: shl rdx, 0x27
    rdx = t19;

    // 0x140d518fa: or rdx, rdi
    rdx = v6212;

    // 0x140d51907: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2993;

    // 0x140d5190e: imul rcx, rdi
    rcx = t20;

    // 0x140d51912: sub rdi, rdx
    rdi = t21;

    // 0x140d51915: imul rsi, rdi
    rsi = v6234;

    // 0x140d51919: sub rcx, rdx
    rcx = t22;

    // 0x140d5191c: add rdx, rsi
    rdx = t23;

    // 0x140d5191f: sub rcx, rsi
    rcx = t24;

    // 0x140d51922: sub rdi, rsi
    rdi = t25;

    // 0x140d51925: imul rcx, rbx
    rcx = v6262;

    // 0x140d51929: add rdx, rcx
    rdx = t26;

    // 0x140d5192c: sub rdi, rcx
    rdi = t27;

    // 0x140d5192f: imul rdi, r15
    rdi = v6290;

    // 0x140d51933: add rdi, rdx
    rdi = t28;

    // 0x140d51948: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4521;

    // 0x140d5195e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3086;

    // 0x140d51982: add rdi, rdx
    rdi = v6335;

    // 0x140d51993: add rcx, r8
    rcx = v6349;

    // 0x140d51996: sub r8, rdx
    r8 = v6349;

    // 0x140d519a3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3006;

    // 0x140d519af: add r9, r8
    r9 = v6375;

    // 0x140d519b2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3415;

    // 0x140d519ba: add rdi, rcx
    rdi = v6403;

    // 0x140d519bd: sub r10, rcx
    r10 = v6391;

    // 0x140d519c0: sub r9, rcx
    r9 = v6393;

    // 0x140d519c3: mov rcx, r10
    rcx = v6415;

    // 0x140d519c6: mov r8, qword ptr [rbp - 0x48]
    r8 = v4769;

    // 0x140d519ce: add rdi, rcx
    rdi = v6435;

    // 0x140d519d1: sub r9, rcx
    r9 = v6423;

    // 0x140d519d4: sub r10, rcx
    r10 = v6415;

    // 0x140d519db: add rdi, r9
    rdi = v6463;

    // 0x140d519de: sub r10, r9
    r10 = v6455;

    // 0x140d519e9: add r10, rdi
    r10 = v6467;

    // 0x140d519f4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3919;

    // 0x140d519fb: or rdx, qword ptr [rbp - 0xe0]
    rdx = v3817;

    // 0x140d51a02: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2874;

    // 0x140d51a06: or rcx, r13
    rcx = v5700;

    // 0x140d51a09: or rcx, qword ptr [rbp - 0xf0]
    rcx = v3717;

    // 0x140d51a10: or rcx, rdx
    rcx = v6519;

    // 0x140d51a13: mov rdx, rcx
    rdx = v6542;

    // 0x140d51a2e: add rdi, rcx
    rdi = v6557;

    // 0x140d51a31: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t29;

    // 0x140d51a41: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3032;

    // 0x140d51a48: sub rax, rdx
    rax = t30;

    // 0x140d51a4b: imul rax, r8
    rax = v6584;

    // 0x140d51a59: imul rcx, rdx
    rcx = t31;

    // 0x140d51a5d: sub rcx, rax
    rcx = t32;

    // 0x140d51a60: imul rcx, rbx
    rcx = v6602;

    // 0x140d51a64: add rcx, rax
    rcx = t33;

    // 0x140d51a67: add rdx, rcx
    rdx = t34;

    // 0x140d51a6a: neg rcx
    rcx = t35;

    // 0x140d51a6d: imul rcx, r15
    rcx = v6630;

    // 0x140d51a71: add rcx, rdx
    rcx = t36;

    // 0x140d51a7c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4399;

    // 0x140d51a80: mov rax, qword ptr [rbp - 0x80]
    rax = v4592;

    // 0x140d51a94: imul r15, rsi
    r15 = v6675;

    // 0x140d51aa9: mov rcx, r8
    rcx = v6433;

    // 0x140d51aac: imul rdi, r8
    rdi = v6691;

    // 0x140d51ab0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x140d51ad2: add r13, r11
    r13 = v6727;

    // 0x140d51ad5: imul r13, rsi
    r13 = v6729;

    // 0x140d51ad9: imul r9, rbx
    r9 = v6719;

    // 0x140d51aed: imul r12, rcx
    r12 = v6755;

    // 0x140d51b01: imul r8, rbx
    r8 = v6777;

    // 0x140d51b08: mov rax, qword ptr [rbp - 0x108]
    rax = v3071;

    // 0x140d51b0f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4640;

    // 0x140d51b16: sub rax, rsi
    rax = v6796;

    // 0x140d51b19: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5765;

    // 0x140d51b1d: imul rdx, rax
    rdx = v6800;

    // 0x140d51b21: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3641;

    // 0x140d51b25: sub rcx, rsi
    rcx = v6814;

    // 0x140d51b28: sub rcx, rdx
    rcx = t37;

    // 0x140d51b2b: imul rcx, rbx
    rcx = v6824;

    // 0x140d51b2f: lea rbx, [rdx + rsi]
    rbx = v6810;

    // 0x140d51b33: sub rax, rdx
    rax = t38;

    // 0x140d51b36: add rbx, rcx
    rbx = t39;

    // 0x140d51b39: sub rax, rcx
    rax = t40;

    // 0x140d51b3c: imul rax, qword ptr [rbp - 0x10]
    rax = v6854;

    // 0x140d51b41: add rax, rbx
    rax = t41;

    // 0x140d51b44: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x140d51b4f: mov rax, qword ptr [rbp - 0x90]
    rax = v5159;

    // 0x140d51b6c: mov rax, qword ptr [rbp - 8]
    rax = v5592;

    // 0x140d51b73: imul rbx, qword ptr [rbp - 0x18]
    rbx = v6915;

    // 0x140d51b8e: mov rax, qword ptr [rbp - 0x20]
    rax = v4399;

    // 0x140d51ba2: mov rcx, rax
    rcx = v7005;

    // 0x140d51bb2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5700;

    // 0x140d51bba: add rax, r10
    rax = v7017;

    // 0x140d51bf0: imul rax, qword ptr [rbp - 0x18]
    rax = v7089;

    // 0x140d51c09: add r14, qword ptr [rbp - 0xe8]
    r14 = v3109;

    // 0x140d51c1c: add r14, rcx
    r14 = v7155;

    // 0x140d51c33: mov r12, rdx
    r12 = v6874;

    // 0x140d51c3d: pop rbp
    rbp = v2057;

    // 0x141b062f8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b06300: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141b0630d: mov r8, qword ptr [r12 + 0x198]
    r8 = v7031;

    // 0x141b06339: mov r14, qword ptr [r12 + 0xf0]
    r14 = v6498;

    // 0x141b06364: imul r9, rsi
    r9 = v7317;

    // 0x141b0639f: mov r10, r8
    r10 = v7239;

    // 0x141b063ba: imul rax, rdi
    rax = v7413;

    // 0x141b063d1: mov r8, rdi
    r8 = v7442;

    // 0x141b063f9: imul rdi, r8
    rdi = v7484;

    // 0x141b06415: mov r12, r14
    r12 = v7280;

    // 0x141b06435: mov r11, r8
    r11 = v7582;

    // 0x141b0643c: add r11, rcx
    r11 = v7553;

    // 0x141b06446: mov rdi, r15
    rdi = v7603;

    // 0x141b0644d: add rdi, r11
    rdi = v7595;

    // 0x141b06487: mov r10, rdx
    r10 = v7633;

    // 0x141b064ec: mov rcx, qword ptr [rsp + 0x78]
    rcx = v7280;

    // 0x141b06514: mov rcx, rdx
    rcx = v7633;

    // 0x141b06551: mov rbp, qword ptr [rsp + 0x58]
    rbp = v7189;

    // 0x141b06556: mov r11, qword ptr [rbp + 0x170]
    r11 = v6866;

    // 0x141b06589: mov r8, qword ptr [rsp + 0x50]
    r8 = v7239;

    // 0x141b065a1: imul rax, qword ptr [rsp]
    rax = v8120;

    // 0x141b065b3: mov rdx, qword ptr [rsp + 0x70]
    rdx = v7226;

    // 0x141b065ea: imul rsi, qword ptr [rsp + 8]
    rsi = v8180;

    // 0x141b06606: mov rbx, qword ptr [rsp + 0x28]
    rbx = v7442;

    // 0x141b0660b: imul rdi, rbx
    rdi = v8237;

    // 0x141b0661c: mov rsi, r11
    rsi = v8048;

    // 0x141b0661f: xor rsi, rdx
    rsi = t42;

    // 0x141b06622: imul rsi, rdx
    rsi = t43;

    // 0x141b06626: mov rcx, rsi
    rcx = v8270;

    // 0x141b06629: shr rcx, 0x3c
    rcx = t44;

    // 0x141b0662d: mov rax, rsi
    rax = v8270;

    // 0x141b06630: shr rax, 0x20
    rax = t45;

    // 0x141b06634: shr rax, cl
    rax = t46;

    // 0x141b06641: mov r10, r11
    r10 = v8048;

    // 0x141b06644: xor r10, r8
    r10 = t47;

    // 0x141b06647: imul r10, r8
    r10 = t48;

    // 0x141b0664b: mov rcx, r10
    rcx = v8310;

    // 0x141b0664e: shr rcx, 0x3c
    rcx = t49;

    // 0x141b06652: mov r13, r10
    r13 = v8310;

    // 0x141b06655: shr r13, 0x20
    r13 = t50;

    // 0x141b06659: shr r13, cl
    r13 = t51;

    // 0x141b0665c: xor rax, rsi
    rax = t52;

    // 0x141b0665f: imul rax, rdx
    rax = t53;

    // 0x141b06663: xor r13, r10
    r13 = t54;

    // 0x141b06666: imul r13, r8
    r13 = t55;

    // 0x141b0666a: xor rax, r13
    rax = t56;

    // 0x141b06677: xor r12, rax
    r12 = t57;

    // 0x141b0668e: mov rdx, r11
    rdx = v8048;

    // 0x141b06691: xor rdx, rax
    rdx = t58;

    // 0x141b06694: imul rdx, rax
    rdx = t59;

    // 0x141b06698: mov rcx, rdx
    rcx = v8410;

    // 0x141b0669b: shr rcx, 0x3c
    rcx = t60;

    // 0x141b0669f: mov rsi, rdx
    rsi = v8410;

    // 0x141b066a2: shr rsi, 0x20
    rsi = t61;

    // 0x141b066a6: shr rsi, cl
    rsi = t62;

    // 0x141b066a9: xor rsi, rdx
    rsi = t63;

    // 0x141b066ac: imul rsi, rax
    rsi = t64;

    // 0x141b066b0: xor rsi, r13
    rsi = t65;

    // 0x141b066bd: xor r15, rsi
    r15 = t66;

    // 0x141b066d2: mov rdx, r11
    rdx = v8048;

    // 0x141b066d5: xor rdx, rax
    rdx = t67;

    // 0x141b066d8: imul rdx, rax
    rdx = t68;

    // 0x141b066dc: mov rcx, rdx
    rcx = v8488;

    // 0x141b066df: shr rcx, 0x3c
    rcx = t69;

    // 0x141b066e3: mov rsi, rdx
    rsi = v8488;

    // 0x141b066e6: shr rsi, 0x20
    rsi = t70;

    // 0x141b066ea: shr rsi, cl
    rsi = t71;

    // 0x141b066ed: xor rsi, rdx
    rsi = t72;

    // 0x141b066f0: imul rsi, rax
    rsi = t73;

    // 0x141b066f4: xor rsi, r13
    rsi = t74;

    // 0x141b06703: xor r8, rsi
    r8 = t75;

    // 0x141b06706: sete al
    rax = t76;

    // 0x141b0670e: mov r14, qword ptr [rbp + 0x50]
    r14 = v5992;

    // 0x141b0671c: mov rsi, r14
    rsi = v8564;

    // 0x141b0671f: xor rsi, rax
    rsi = t77;

    // 0x141b06722: imul rsi, rax
    rsi = t78;

    // 0x141b06726: mov rcx, rsi
    rcx = v8577;

    // 0x141b06729: shr rcx, 0x3c
    rcx = t79;

    // 0x141b0672d: mov rdx, rsi
    rdx = v8577;

    // 0x141b06730: shr rdx, 0x20
    rdx = t80;

    // 0x141b06734: shr rdx, cl
    rdx = t81;

    // 0x141b06741: mov r11, r14
    r11 = v8564;

    // 0x141b06744: xor r11, r10
    r11 = t82;

    // 0x141b06747: imul r11, r10
    r11 = t83;

    // 0x141b0674b: mov rcx, r11
    rcx = v8617;

    // 0x141b0674e: shr rcx, 0x3c
    rcx = t84;

    // 0x141b06752: mov rbp, r11
    rbp = v8617;

    // 0x141b06755: shr rbp, 0x20
    rbp = t85;

    // 0x141b06759: shr rbp, cl
    rbp = t86;

    // 0x141b0675c: xor rdx, rsi
    rdx = t87;

    // 0x141b0675f: imul rdx, rax
    rdx = t88;

    // 0x141b06763: xor rbp, r11
    rbp = t89;

    // 0x141b06766: imul rbp, r10
    rbp = t90;

    // 0x141b0676a: xor rdx, rbp
    rdx = t91;

    // 0x141b06777: xor rax, rdx
    rax = t92;

    // 0x141b06784: mov rsi, r14
    rsi = v8564;

    // 0x141b06787: xor rsi, rdx
    rsi = t93;

    // 0x141b0678a: imul rsi, rdx
    rsi = t94;

    // 0x141b0678e: mov rcx, rsi
    rcx = v8695;

    // 0x141b06791: shr rcx, 0x3c
    rcx = t95;

    // 0x141b06795: mov r10, rsi
    r10 = v8695;

    // 0x141b06798: shr r10, 0x20
    r10 = t96;

    // 0x141b0679c: shr r10, cl
    r10 = t97;

    // 0x141b0679f: xor r10, rsi
    r10 = t98;

    // 0x141b067a2: imul r10, rdx
    r10 = t99;

    // 0x141b067a6: xor r10, rbp
    r10 = t100;

    // 0x141b067b3: xor rdx, r10
    rdx = t101;

    // 0x141b067c0: mov r10, r14
    r10 = v8564;

    // 0x141b067c3: xor r10, rsi
    r10 = t102;

    // 0x141b067c6: imul r10, rsi
    r10 = t103;

    // 0x141b067ca: mov rcx, r10
    rcx = v8762;

    // 0x141b067cd: shr rcx, 0x3c
    rcx = t104;

    // 0x141b067d1: mov r11, r10
    r11 = v8762;

    // 0x141b067d4: shr r11, 0x20
    r11 = t105;

    // 0x141b067d8: shr r11, cl
    r11 = t106;

    // 0x141b067db: or rdx, rax
    rdx = t107;

    // 0x141b067de: xor r11, r10
    r11 = t108;

    // 0x141b067e1: imul r11, rsi
    r11 = t109;

    // 0x141b067e5: xor r11, rbp
    r11 = t110;

    // 0x141b067f2: xor rax, r11
    rax = t111;

    // 0x141b067f7: mov r10, qword ptr [rsp + 0x50]
    r10 = v7239;

    // 0x141b067ff: or rax, rdx
    rax = t112;

    // 0x141b06807: sete al
    rax = t113;

    // 0x141b0680a: and eax, ebx
    rax = t114;

    // 0x141b06819: mov rdx, rax
    rdx = v8848;

    // 0x141b0681c: or rdx, rcx
    rdx = t115;

    // 0x141b0682f: or r8, r12
    r8 = t116;

    // 0x141b06832: or r8, r15
    r8 = t117;

    // 0x141b06835: setne cl
    rcx = t118;

    // 0x141b06838: or cl, bl
    rcx = t118;

    // 0x141b0683a: and cl, al
    rcx = t119;

    // 0x141b0683c: movzx eax, cl
    rax = t120;

    // 0x141b06844: or rax, rdx
    rax = t121;

    // 0x141b06851: imul rcx, rax
    rcx = t122;

    // 0x141b0685f: add rdx, rcx
    rdx = t123;

    // 0x141b06862: mov rax, qword ptr [rsp + 0x58]
    rax = v7189;

    // 0x141b06867: imul rdx, qword ptr [rax + 0x88]
    rdx = t124;

    // 0x141b06877: mov rcx, qword ptr [rax]
    rcx = v5710;

    // 0x141b0687f: mov rcx, qword ptr [rax + 8]
    rcx = v5821;

    // 0x141b06888: mov rcx, qword ptr [rax + 0x30]
    rcx = v5869;

    // 0x141b06894: mov rcx, qword ptr [rax + 0xf8]
    rcx = v6567;

    // 0x141b068a3: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x141b068ca: mov rsi, r14
    rsi = v8564;

    // 0x141b068cd: xor rsi, rdx
    rsi = t125;

    // 0x141b068d0: imul rsi, rdx
    rsi = t126;

    // 0x141b068d4: mov rcx, rsi
    rcx = v9086;

    // 0x141b068d7: shr rcx, 0x3c
    rcx = t127;

    // 0x141b068db: mov rax, rsi
    rax = v9086;

    // 0x141b068de: shr rax, 0x20
    rax = t128;

    // 0x141b068e2: shr rax, cl
    rax = t129;

    // 0x141b068e5: xor rax, rsi
    rax = t130;

    // 0x141b068f2: mov rdi, r14
    rdi = v8564;

    // 0x141b068f5: xor rdi, rsi
    rdi = t131;

    // 0x141b068f8: imul rdi, rsi
    rdi = t132;

    // 0x141b068fc: mov rcx, rdi
    rcx = v9133;

    // 0x141b068ff: shr rcx, 0x3c
    rcx = t133;

    // 0x141b06903: mov r11, rdi
    r11 = v9133;

    // 0x141b06906: shr r11, 0x20
    r11 = t134;

    // 0x141b0690a: shr r11, cl
    r11 = t135;

    // 0x141b0690d: imul rax, rdx
    rax = t136;

    // 0x141b06911: xor r11, rdi
    r11 = t137;

    // 0x141b06914: imul r11, rsi
    r11 = t138;

    // 0x141b06922: mov rsi, r14
    rsi = v8564;

    // 0x141b06925: xor rsi, rdx
    rsi = t139;

    // 0x141b06928: imul rsi, rdx
    rsi = t140;

    // 0x141b0692c: mov rcx, rsi
    rcx = v9188;

    // 0x141b0692f: shr rcx, 0x3c
    rcx = t141;

    // 0x141b06933: mov rdi, rsi
    rdi = v9188;

    // 0x141b06936: shr rdi, 0x20
    rdi = t142;

    // 0x141b0693a: shr rdi, cl
    rdi = t143;

    // 0x141b0693d: xor rdi, rsi
    rdi = t144;

    // 0x141b06940: imul rdi, rdx
    rdi = t145;

    // 0x141b06944: xor rdi, rax
    rdi = t146;

    // 0x141b06951: xor r8, rdi
    r8 = t147;

    // 0x141b0695e: mov rsi, r14
    rsi = v8564;

    // 0x141b06961: xor rsi, rdx
    rsi = t148;

    // 0x141b06964: imul rsi, rdx
    rsi = t149;

    // 0x141b06968: mov rcx, rsi
    rcx = v9255;

    // 0x141b0696b: shr rcx, 0x3c
    rcx = t150;

    // 0x141b0696f: mov rdi, rsi
    rdi = v9255;

    // 0x141b06972: shr rdi, 0x20
    rdi = t151;

    // 0x141b06976: shr rdi, cl
    rdi = t152;

    // 0x141b06979: xor rdi, rsi
    rdi = t153;

    // 0x141b0697c: imul rdi, rdx
    rdi = t154;

    // 0x141b06980: xor rdi, rax
    rdi = t155;

    // 0x141b0698d: xor rcx, rdi
    rcx = t156;

    // 0x141b06990: xor r11, rax
    r11 = t157;

    // 0x141b0699d: add rdx, r11
    rdx = t158;

    // 0x141b069a2: or rcx, r8
    rcx = t159;

    // 0x141b069a5: sete sil
    rsi = t160;

    // 0x141b069b3: mov r8, r14
    r8 = v8564;

    // 0x141b069b6: xor r8, rdi
    r8 = t161;

    // 0x141b069b9: imul r8, rdi
    r8 = t162;

    // 0x141b069bd: mov rcx, r8
    rcx = v9355;

    // 0x141b069c0: shr rcx, 0x3c
    rcx = t163;

    // 0x141b069c4: mov r10, r8
    r10 = v9355;

    // 0x141b069c7: shr r10, 0x20
    r10 = t164;

    // 0x141b069cb: shr r10, cl
    r10 = t165;

    // 0x141b069ce: xor r10, r8
    r10 = t166;

    // 0x141b069d1: imul r10, rdi
    r10 = t167;

    // 0x141b069d5: xor r10, rax
    r10 = t168;

    // 0x141b069ea: sete al
    rax = t169;

    // 0x141b069ed: and eax, esi
    rax = t170;

    // 0x141b069ef: mov r9, rax
    r9 = v9417;

    // 0x141b06a01: mov rdi, r14
    rdi = v8564;

    // 0x141b06a04: xor rdi, rsi
    rdi = t171;

    // 0x141b06a07: imul rdi, rsi
    rdi = t172;

    // 0x141b06a0b: mov rcx, rdi
    rcx = v9448;

    // 0x141b06a0e: shr rcx, 0x3c
    rcx = t173;

    // 0x141b06a12: mov rax, rdi
    rax = v9448;

    // 0x141b06a15: shr rax, 0x20
    rax = t174;

    // 0x141b06a19: shr rax, cl
    rax = t175;

    // 0x141b06a1c: xor rax, rdi
    rax = t176;

    // 0x141b06a29: mov r10, r14
    r10 = v8564;

    // 0x141b06a2c: xor r10, r8
    r10 = t177;

    // 0x141b06a2f: imul r10, r8
    r10 = t178;

    // 0x141b06a33: mov rcx, r10
    rcx = v9495;

    // 0x141b06a36: shr rcx, 0x3c
    rcx = t179;

    // 0x141b06a3a: mov rdi, r10
    rdi = v9495;

    // 0x141b06a3d: shr rdi, 0x20
    rdi = t180;

    // 0x141b06a41: shr rdi, cl
    rdi = t181;

    // 0x141b06a44: imul rax, rsi
    rax = t182;

    // 0x141b06a48: xor rdi, r10
    rdi = t183;

    // 0x141b06a4b: imul rdi, r8
    rdi = t184;

    // 0x141b06a4f: xor rax, rdi
    rax = t185;

    // 0x141b06a5c: mov r8, r14
    r8 = v8564;

    // 0x141b06a5f: xor r8, rsi
    r8 = t186;

    // 0x141b06a62: imul r8, rsi
    r8 = t187;

    // 0x141b06a66: mov rcx, r8
    rcx = v9557;

    // 0x141b06a69: shr rcx, 0x3c
    rcx = t188;

    // 0x141b06a6d: mov r10, r8
    r10 = v9557;

    // 0x141b06a70: shr r10, 0x20
    r10 = t189;

    // 0x141b06a74: shr r10, cl
    r10 = t190;

    // 0x141b06a81: xor rcx, rax
    rcx = t191;

    // 0x141b06a84: xor r10, r8
    r10 = t192;

    // 0x141b06a87: imul r10, rsi
    r10 = t193;

    // 0x141b06a8b: xor r10, rdi
    r10 = t194;

    // 0x141b06a98: xor rax, r10
    rax = t195;

    // 0x141b06a9b: or rax, rcx
    rax = t196;

    // 0x141b06aa8: mov r8, r14
    r8 = v8564;

    // 0x141b06aab: xor r8, rsi
    r8 = t197;

    // 0x141b06aae: imul r8, rsi
    r8 = t198;

    // 0x141b06ab2: mov rcx, r8
    rcx = v9640;

    // 0x141b06ab5: shr rcx, 0x3c
    rcx = t199;

    // 0x141b06ab9: mov r10, r8
    r10 = v9640;

    // 0x141b06abc: shr r10, 0x20
    r10 = t200;

    // 0x141b06ac0: shr r10, cl
    r10 = t201;

    // 0x141b06ac3: xor r10, r8
    r10 = t202;

    // 0x141b06ac6: imul r10, rsi
    r10 = t203;

    // 0x141b06aca: xor r10, rdi
    r10 = t204;

    // 0x141b06ad7: xor rcx, r10
    rcx = t205;

    // 0x141b06ada: imul rdx, r9
    rdx = t206;

    // 0x141b06ade: mov r10, qword ptr [rsp]
    r10 = v7267;

    // 0x141b06ae5: mov r12, qword ptr [rsp + 0x50]
    r12 = v7239;

    // 0x141b06af7: sub r8, rdx
    r8 = t207;

    // 0x141b06b06: imul r8, rsi
    r8 = v9715;

    // 0x141b06b0c: or rcx, rax
    rcx = t208;

    // 0x141b06b0f: sete bl
    rbx = t209;

    // 0x141b06b1c: mov r15, r14
    r15 = v8564;

    // 0x141b06b1f: xor r15, rsi
    r15 = t210;

    // 0x141b06b22: imul r15, rsi
    r15 = t211;

    // 0x141b06b26: mov rcx, r15
    rcx = v9767;

    // 0x141b06b29: shr rcx, 0x3c
    rcx = t212;

    // 0x141b06b2d: mov r9, r15
    r9 = v9767;

    // 0x141b06b30: shr r9, 0x20
    r9 = t213;

    // 0x141b06b34: shr r9, cl
    r9 = t214;

    // 0x141b06b37: and ebx, r10d
    rbx = t215;

    // 0x141b06b3a: xor r9, r15
    r9 = t216;

    // 0x141b06b3d: imul r9, rsi
    r9 = t217;

    // 0x141b06b41: xor r9, rdi
    r9 = t218;

    // 0x141b06b44: add r8, rdx
    r8 = t219;

    // 0x141b06b47: mov rcx, r9
    rcx = v9815;

    // 0x141b06b4a: sub rcx, r8
    rcx = t220;

    // 0x141b06b57: add rdx, rcx
    rdx = t221;

    // 0x141b06b5a: imul rdx, rbx
    rdx = t222;

    // 0x141b06b5e: add rdx, r8
    rdx = t223;

    // 0x141b06b61: mov rax, qword ptr [rsp + 8]
    rax = v7360;

    // 0x141b06b75: sub r8, rdx
    r8 = t224;

    // 0x141b06b7f: imul r8, rcx
    r8 = v9875;

    // 0x141b06b83: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8459;

    // 0x141b06b8b: or rcx, qword ptr [rsp + 0x30]
    rcx = t225;

    // 0x141b06b90: sete dil
    rdi = t226;

    // 0x141b06b94: and dil, al
    rdi = t227;

    // 0x141b06ba4: mov rax, qword ptr [rsp + 0x18]
    rax = v8048;

    // 0x141b06ba9: sub rcx, rax
    rcx = t228;

    // 0x141b06bb6: add rsi, rcx
    rsi = t229;

    // 0x141b06bb9: imul rsi, qword ptr [rsp + 0x20]
    rsi = t230;

    // 0x141b06bbf: add rsi, rax
    rsi = t231;

    // 0x141b06bd1: xor rax, r15
    rax = t232;

    // 0x141b06bd4: imul rax, r15
    rax = t233;

    // 0x141b06bd8: mov rcx, rax
    rcx = v9979;

    // 0x141b06bdb: shr rcx, 0x3c
    rcx = t234;

    // 0x141b06bdf: mov rsi, rax
    rsi = v9979;

    // 0x141b06be2: shr rsi, 0x20
    rsi = t235;

    // 0x141b06be6: shr rsi, cl
    rsi = t236;

    // 0x141b06be9: movzx ecx, dil
    rcx = t237;

    // 0x141b06bed: mov rdi, qword ptr [rsp + 0x48]
    rdi = v8551;

    // 0x141b06bf2: and edi, ecx
    rdi = t238;

    // 0x141b06bf4: xor rsi, rax
    rsi = t239;

    // 0x141b06bf7: imul rsi, r15
    rsi = t240;

    // 0x141b06bfb: xor rsi, r13
    rsi = t241;

    // 0x141b06bfe: sub rsi, rdx
    rsi = t242;

    // 0x141b06c01: sub rsi, r8
    rsi = t243;

    // 0x141b06c0e: add rax, rsi
    rax = t244;

    // 0x141b06c1b: mov r15, r14
    r15 = v8564;

    // 0x141b06c1e: xor r15, rsi
    r15 = t245;

    // 0x141b06c21: imul r15, rsi
    r15 = t246;

    // 0x141b06c25: mov rcx, r15
    rcx = v10077;

    // 0x141b06c28: shr rcx, 0x3c
    rcx = t247;

    // 0x141b06c2c: mov r13, r15
    r13 = v10077;

    // 0x141b06c2f: shr r13, 0x20
    r13 = t248;

    // 0x141b06c33: shr r13, cl
    r13 = t249;

    // 0x141b06c36: xor r13, r15
    r13 = t250;

    // 0x141b06c39: imul r13, rsi
    r13 = t251;

    // 0x141b06c3d: xor r13, rbp
    r13 = t252;

    // 0x141b06c40: imul rax, rdi
    rax = t253;

    // 0x141b06c44: mov r15, rdi
    r15 = v10015;

    // 0x141b06c47: lea rcx, [r8 + rax]
    rcx = t254;

    // 0x141b06c4b: add rcx, rdx
    rcx = t255;

    // 0x141b06c4e: mov rsi, r13
    rsi = v10117;

    // 0x141b06c51: sub rsi, rdx
    rsi = t256;

    // 0x141b06c54: sub rsi, r8
    rsi = t257;

    // 0x141b06c57: sub rsi, rax
    rsi = t258;

    // 0x141b06c64: sub rax, rcx
    rax = t259;

    // 0x141b06c67: mov rdi, qword ptr [rsp + 0x60]
    rdi = v8866;

    // 0x141b06c6c: imul rax, rdi
    rax = v10168;

    // 0x141b06c70: sub rsi, rax
    rsi = t260;

    // 0x141b06c7d: add rdx, rsi
    rdx = t261;

    // 0x141b06c80: add rcx, qword ptr [rsp + 0x28]
    rcx = t262;

    // 0x141b06c85: add rcx, rax
    rcx = t263;

    // 0x141b06c92: add rax, rcx
    rax = t264;

    // 0x141b06c95: mov r10, qword ptr [rsp + 0x68]
    r10 = v8848;

    // 0x141b06c9a: imul rdx, r10
    rdx = t265;

    // 0x141b06c9e: add rax, rdx
    rax = t266;

    // 0x141b06cb0: sub r8, r11
    r8 = t267;

    // 0x141b06cb3: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9723;

    // 0x141b06cbb: imul r8, rsi
    r8 = v10253;

    // 0x141b06cbf: add r8, r11
    r8 = t268;

    // 0x141b06cc2: sub r9, r8
    r9 = t269;

    // 0x141b06ccf: add rax, r9
    rax = t270;

    // 0x141b06cd2: imul rax, rbx
    rax = t271;

    // 0x141b06cdb: mov rax, qword ptr [rsp + 0x38]
    rax = v9417;

    // 0x141b06ce0: or rax, rsi
    rax = t272;

    // 0x141b06cf4: imul rdx, rax
    rdx = t273;

    // 0x141b06cfd: mov rcx, rax
    rcx = v10310;

    // 0x141b06d0a: add rax, rdx
    rax = t274;

    // 0x141b06d0d: imul rax, rbx
    rax = t275;

    // 0x141b06d16: mov r11, rbx
    r11 = v9797;

    // 0x141b06d19: or r11, rsi
    r11 = t276;

    // 0x141b06d1c: mov rdx, qword ptr [rsp + 0x40]
    rdx = v9010;

    // 0x141b06d21: sub rdx, r14
    rdx = t277;

    // 0x141b06d31: imul rax, r14
    rax = t278;

    // 0x141b06d3a: mov rax, qword ptr [rsp + 0x10]
    rax = v8944;

    // 0x141b06d3f: or rax, rdi
    rax = t279;

    // 0x141b06d42: imul rax, r14
    rax = t280;

    // 0x141b06d55: imul rbp, r14
    rbp = t281;

    // 0x141b06d59: mov rax, r11
    rax = v10371;

    // 0x141b06d5c: imul rax, rdx
    rax = t282;

    // 0x141b06d60: add r14, rax
    r14 = t283;

    // 0x141b06d63: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9049;

    // 0x141b06d6b: sub rsi, r14
    rsi = t284;

    // 0x141b06d6e: imul rsi, qword ptr [rsp]
    rsi = v10458;

    // 0x141b06d73: add rax, rsi
    rax = t285;

    // 0x141b06d76: sub rdx, rax
    rdx = t286;

    // 0x141b06d83: imul r9, rcx
    r9 = t287;

    // 0x141b06d91: mov rbx, r12
    rbx = v9704;

    // 0x141b06da1: mov rax, qword ptr [rsp + 0x70]
    rax = v7226;

    // 0x141b06daa: add r9, rax
    r9 = t288;

    // 0x141b06dad: sub rax, r14
    rax = t289;

    // 0x141b06db0: add rax, rcx
    rax = t290;

    // 0x141b06db3: imul rdx, r15
    rdx = t291;

    // 0x141b06db7: sub rax, rsi
    rax = t292;

    // 0x141b06dba: sub rax, rdx
    rax = t293;

    // 0x141b06dc7: add rcx, rax
    rcx = t294;

    // 0x141b06dca: imul rcx, rdi
    rcx = v10557;

    // 0x141b06dce: sub r12, r14
    r12 = t295;

    // 0x141b06dd1: sub r12, rsi
    r12 = t296;

    // 0x141b06dd4: sub r12, rdx
    r12 = t297;

    // 0x141b06dd7: sub r12, rcx
    r12 = t298;

    // 0x141b06de4: add rax, r12
    rax = t299;

    // 0x141b06de7: add rsi, r14
    rsi = t300;

    // 0x141b06dea: add rsi, rdx
    rsi = t301;

    // 0x141b06ded: add rsi, rcx
    rsi = t302;

    // 0x141b06df0: imul rax, r10
    rax = t303;

    // 0x141b06df4: add rsi, rax
    rsi = t304;

    // 0x141b06df7: mov rax, rsi
    rax = v10639;

    // 0x141b06dfa: mov rsi, qword ptr [rsp + 0x58]
    rsi = v7189;

    // 0x141b06dff: mov rcx, qword ptr [rsp + 8]
    rcx = v10232;

    // 0x141b06e18: mov rbx, qword ptr [rsp + 0x98]
    rbx = v9023;

    // 0x141b06e20: sub rax, rbx
    rax = t305;

    // 0x141b06e2d: add rcx, rax
    rcx = t306;

    // 0x141b06e30: mov rdx, qword ptr [rsp + 0x20]
    rdx = v8881;

    // 0x141b06e35: imul rcx, rdx
    rcx = t307;

    // 0x141b06e39: add rcx, rbx
    rcx = t308;

    // 0x141b06e4a: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10421;

    // 0x141b06e4f: imul rax, rcx
    rax = t309;

    // 0x141b06e53: add rax, qword ptr [rsp + 0x40]
    rax = t310;

    // 0x141b06e62: imul rcx, rdi
    rcx = t311;

    // 0x141b06e66: add rcx, rbp
    rcx = t312;

    // 0x141b06e69: imul rcx, r10
    rcx = t313;

    // 0x141b06e6d: add rcx, rax
    rcx = t314;

    // 0x141b06e74: mov rax, qword ptr [rsp + 0xa0]
    rax = v8982;

    // 0x141b06e83: mov r10, rsi
    r10 = v10649;

    // 0x141b06e86: mov rcx, qword ptr [rsp + 0x38]
    rcx = v10327;

    // 0x141b06e8b: sub rcx, qword ptr [rsp + 0x18]
    rcx = t315;

    // 0x141b06e9a: add rsi, rcx
    rsi = t316;

    // 0x141b06e9d: mov rdi, qword ptr [rsp]
    rdi = v9883;

    // 0x141b06ea1: imul rsi, rdi
    rsi = v10809;

    // 0x141b06ea5: sub rcx, rsi
    rcx = t317;

    // 0x141b06eb2: add rbx, rcx
    rbx = t318;

    // 0x141b06eb5: imul rbx, r15
    rbx = t319;

    // 0x141b06eb9: or r15, rdi
    r15 = t320;

    // 0x141b06ec6: mov r12, qword ptr [rsp + 0x78]
    r12 = v7280;

    // 0x141b06edd: mov rbp, qword ptr [rsp + 0xb0]
    rbp = v8092;

    // 0x141b06ee8: imul r11, r12
    r11 = t321;

    // 0x141b06eec: add rbp, r11
    rbp = t322;

    // 0x141b06eef: sub rdi, rbp
    rdi = t323;

    // 0x141b06ef2: imul rdi, r15
    rdi = t324;

    // 0x141b06ef6: add r11, rdi
    r11 = t325;

    // 0x141b06ef9: sub r12, r11
    r12 = t326;

    // 0x141b06efc: sub r14, rbp
    r14 = t323;

    // 0x141b06eff: lea rax, [rdi + rbp]
    rax = t327;

    // 0x141b06f03: sub r14, rdi
    r14 = t328;

    // 0x141b06f06: mov rbp, qword ptr [rsp + 0x60]
    rbp = v8866;

    // 0x141b06f0b: imul r12, rbp
    r12 = v10908;

    // 0x141b06f0f: add rax, r12
    rax = t329;

    // 0x141b06f12: sub r14, r12
    r14 = t330;

    // 0x141b06f15: mov r11, qword ptr [rsp + 0x68]
    r11 = v8848;

    // 0x141b06f1a: imul r14, r11
    r14 = t331;

    // 0x141b06f1e: add r14, rax
    r14 = t332;

    // 0x141b06f32: mov rdi, qword ptr [rsp + 0xa8]
    rdi = v9036;

    // 0x141b06f3a: imul rax, rdi
    rax = t333;

    // 0x141b06f3e: imul rax, rdx
    rax = t334;

    // 0x141b06f42: add rax, rdi
    rax = t335;

    // 0x141b06f4c: mov rax, qword ptr [rsp + 0x30]
    rax = v9951;

    // 0x141b06f58: sub r13, r8
    r13 = t336;

    // 0x141b06f5b: mov rdx, qword ptr [rsp + 0x48]
    rdx = v10293;

    // 0x141b06f60: sub r13, rdx
    r13 = t337;

    // 0x141b06f6d: add rax, r13
    rax = t338;

    // 0x141b06f70: add r8, qword ptr [rsp + 0x28]
    r8 = t339;

    // 0x141b06f75: add r8, rdx
    r8 = t340;

    // 0x141b06f82: add rdi, r8
    rdi = t341;

    // 0x141b06f85: imul rax, r11
    rax = t342;

    // 0x141b06f89: add rdi, rax
    rdi = t343;

    // 0x141b06f93: sub rcx, rbx
    rcx = t344;

    // 0x141b06fa0: add rax, rcx
    rax = t345;

    // 0x141b06fa3: imul rax, rbp
    rax = v11112;

    // 0x141b06fa7: sub rcx, rax
    rcx = t346;

    // 0x141b06fb4: add rdx, rcx
    rdx = t347;

    // 0x141b06fb7: imul rdx, r11
    rdx = t348;

    // 0x141b06fbb: add r9, qword ptr [rsp + 0x18]
    r9 = t349;

    // 0x141b06fc0: add r9, rsi
    r9 = t350;

    // 0x141b06fc3: add r9, rbx
    r9 = t351;

    // 0x141b06fc6: add r9, rax
    r9 = t352;

    // 0x141b06fc9: add r9, rdx
    r9 = t353;

    // 0x141b06fd6: add rax, r9
    rax = t354;

    // 0x141b06fd9: add rax, qword ptr [rsp + 8]
    rax = t355;

    // 0x141b06fde: mov r12, r10
    r12 = v10795;

    // 0x141b06fe8: pop rbp
    rbp = v7199;

    // 0x14039836a: mov rsp, r12
    rsp = v11204;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10647;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10710;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10763;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10782;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6302;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10962;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10993;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6642;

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
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11012;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v11232;

    // 0x14027c203: movzx edx, dl
    rdx = t356;

    // 0x14027c210: imul rdx, r9
    rdx = t357;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t358;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t359;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t360;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t361;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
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
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t404;
    *(uint8_t*)0x7fff001fef3e = t405;
    *(uint8_t*)0x7fff001fef3d = t406;
    *(uint8_t*)0x7fff001fef3c = t407;
    *(uint8_t*)0x7fff001fef3b = t408;
    *(uint8_t*)0x7fff001fef3a = t409;
    *(uint8_t*)0x7fff001fef39 = t410;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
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
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t432;
    *(uint8_t*)0x7fff001fef9e = t433;
    *(uint8_t*)0x7fff001fef9d = t434;
    *(uint8_t*)0x7fff001fef9c = t435;
    *(uint8_t*)0x7fff001fef9b = t436;
    *(uint8_t*)0x7fff001fef9a = t437;
    *(uint8_t*)0x7fff001fef99 = t438;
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
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ebc38: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14254c133: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14254c144: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d50dd6: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d50de5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140d50dee: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t446;
    *(uint8_t*)0x7fff001fee06 = t447;
    *(uint8_t*)0x7fff001fee05 = t448;
    *(uint8_t*)0x7fff001fee04 = t449;
    *(uint8_t*)0x7fff001fee03 = t450;
    *(uint8_t*)0x7fff001fee02 = t451;
    *(uint8_t*)0x7fff001fee01 = t452;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140d50df7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x140d50e03: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t460;
    *(uint8_t*)0x7fff001fed7e = t461;
    *(uint8_t*)0x7fff001fed7d = t462;
    *(uint8_t*)0x7fff001fed7c = t463;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x140d50e33: cmp r13, rax
    *(bytes<0>*)<sym> = 0x68882898cf14fb7;

    // 0x140d50e39: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2874;

    // 0x140d50e49: cmp r13, rax
    *(bytes<0>*)<sym> = 0x68882898cf14fb8;

    // 0x140d50e52: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2904;

    // 0x140d50e78: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v2947;

    // 0x140d50e91: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2980;

    // 0x140d50e9d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t474;
    *(uint8_t*)0x7fff001fed5e = t475;
    *(uint8_t*)0x7fff001fed5d = t476;
    *(uint8_t*)0x7fff001fed5c = t477;
    *(uint8_t*)0x7fff001fed5b = t478;
    *(uint8_t*)0x7fff001fed5a = t479;
    *(uint8_t*)0x7fff001fed59 = t480;
    *(uint64_t*)0x7fff001fed58 = v2993;

    // 0x140d50eac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x140d50eb8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t481;
    *(uint8_t*)0x7fff001fed3e = t482;
    *(uint8_t*)0x7fff001fed3d = t483;
    *(uint8_t*)0x7fff001fed3c = t484;
    *(uint8_t*)0x7fff001fed3b = t485;
    *(uint8_t*)0x7fff001fed3a = t486;
    *(uint8_t*)0x7fff001fed39 = t487;
    *(uint64_t*)0x7fff001fed38 = v3019;

    // 0x140d50ec7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t488;
    *(uint8_t*)0x7fff001fed36 = t489;
    *(uint8_t*)0x7fff001fed35 = t490;
    *(uint8_t*)0x7fff001fed34 = t491;
    *(uint8_t*)0x7fff001fed33 = t492;
    *(uint8_t*)0x7fff001fed32 = t493;
    *(uint8_t*)0x7fff001fed31 = t494;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x140d50ed6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t495;
    *(uint8_t*)0x7fff001fed8e = t496;
    *(uint8_t*)0x7fff001fed8d = t497;
    *(uint8_t*)0x7fff001fed8c = t498;
    *(uint8_t*)0x7fff001fed8b = t499;
    *(uint8_t*)0x7fff001fed8a = t500;
    *(uint8_t*)0x7fff001fed89 = t501;
    *(uint64_t*)0x7fff001fed88 = v3045;

    // 0x140d50ee5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t502;
    *(uint8_t*)0x7fff001fed6e = t503;
    *(uint8_t*)0x7fff001fed6d = t504;
    *(uint8_t*)0x7fff001fed6c = t505;
    *(uint8_t*)0x7fff001fed6b = t506;
    *(uint8_t*)0x7fff001fed6a = t507;
    *(uint8_t*)0x7fff001fed69 = t508;
    *(uint64_t*)0x7fff001fed68 = v3058;

    // 0x140d50ef4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t509;
    *(uint8_t*)0x7fff001fed2e = t510;
    *(uint8_t*)0x7fff001fed2d = t511;
    *(uint8_t*)0x7fff001fed2c = t512;
    *(uint8_t*)0x7fff001fed2b = t513;
    *(uint8_t*)0x7fff001fed2a = t514;
    *(uint8_t*)0x7fff001fed29 = t515;
    *(uint64_t*)0x7fff001fed28 = v3071;

    // 0x140d50fad: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3086;

    // 0x140d51021: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d51035: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3415;

    // 0x140d5107f: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140d510b3: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140d51131: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3717;

    // 0x140d51148: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3641;

    // 0x140d51182: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3817;

    // 0x140d511cc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d511d3: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3919;

    // 0x140d511e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3936;

    // 0x140d51203: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3109;

    // 0x140d5135f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4399;

    // 0x140d513b5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe0979d0308efa9c5;

    // 0x140d513d3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4521;

    // 0x140d51406: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v4592;

    // 0x140d5149a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4769;

    // 0x140d514b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d514f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d51509: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4640;

    // 0x140d51532: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fed27 = 0x85;
    *(uint8_t*)0x7fff001fed26 = 0xca;
    *(uint8_t*)0x7fff001fed25 = 0x65;
    *(uint8_t*)0x7fff001fed24 = 0x13;
    *(uint8_t*)0x7fff001fed23 = 0x66;
    *(uint8_t*)0x7fff001fed22 = 0x6e;
    *(uint8_t*)0x7fff001fed21 = 0xde;
    *(uint64_t*)0x7fff001fed20 = v4151;

    // 0x140d5154c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d51585: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5062;

    // 0x140d515d2: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5159;

    // 0x140d51659: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5323;

    // 0x140d51670: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4527a4e11006a0c1;

    // 0x140d516b6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x71a86bb8eaa0beb;

    // 0x140d516f6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc6cd9d3e59a42eb1;

    // 0x140d51736: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5592;

    // 0x140d5177d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5702;

    // 0x140d517aa: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5765;

    // 0x140d517d0: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v5710;

    // 0x140d517d4: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v5821;

    // 0x140d517f1: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v5869;

    // 0x140d51837: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v5700;

    // 0x140d51859: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t530;
    *(uint8_t*)0x7fff001fee96 = t531;
    *(uint8_t*)0x7fff001fee95 = t532;
    *(uint8_t*)0x7fff001fee94 = t533;
    *(uint8_t*)0x7fff001fee93 = t534;
    *(uint8_t*)0x7fff001fee92 = t535;
    *(uint8_t*)0x7fff001fee91 = t536;
    *(uint64_t*)0x7fff001fee90 = v5992;

    // 0x140d518dc: or r14d, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x140d518df: cmp r8, r10
    *(bytes<0>*)<sym> = t538;

    // 0x140d518e2: adc edx, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x140d518e8: cmp r8, rdi
    *(bytes<0>*)<sym> = v6127;

    // 0x140d518eb: sbb edx, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x140d518ee: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t541;
    *(uint8_t*)0x7fff001feece = t542;
    *(uint8_t*)0x7fff001feecd = t543;
    *(uint8_t*)0x7fff001feecc = t544;
    *(uint8_t*)0x7fff001feecb = t545;
    *(uint8_t*)0x7fff001feeca = t546;
    *(uint8_t*)0x7fff001feec9 = t547;
    *(uint64_t*)0x7fff001feec8 = v6083;

    // 0x140d51936: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t548;
    *(uint8_t*)0x7fff001fef2e = t549;
    *(uint8_t*)0x7fff001fef2d = t550;
    *(uint8_t*)0x7fff001fef2c = t551;
    *(uint8_t*)0x7fff001fef2b = t552;
    *(uint8_t*)0x7fff001fef2a = t553;
    *(uint8_t*)0x7fff001fef29 = t554;
    *(uint64_t*)0x7fff001fef28 = v6302;

    // 0x140d519e1: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5939;

    // 0x140d519ec: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6498;

    // 0x140d51a39: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t555;
    *(uint8_t*)0x7fff001fef3e = t556;
    *(uint8_t*)0x7fff001fef3d = t557;
    *(uint8_t*)0x7fff001fef3c = t558;
    *(uint8_t*)0x7fff001fef3b = t559;
    *(uint8_t*)0x7fff001fef3a = t560;
    *(uint8_t*)0x7fff001fef39 = t561;
    *(uint64_t*)0x7fff001fef38 = v6567;

    // 0x140d51a74: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t562;
    *(uint8_t*)0x7fff001fef46 = t563;
    *(uint8_t*)0x7fff001fef45 = t564;
    *(uint8_t*)0x7fff001fef44 = t565;
    *(uint8_t*)0x7fff001fef43 = t566;
    *(uint8_t*)0x7fff001fef42 = t567;
    *(uint8_t*)0x7fff001fef41 = t568;
    *(uint64_t*)0x7fff001fef40 = v6642;

    // 0x140d51b48: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v6866;

    // 0x140d51bbd: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7031;

    // 0x140d51bd9: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7060;

    // 0x141b062f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v7199;

    // 0x141b06308: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v7226;

    // 0x141b0632e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xdbc5cd5aff3c9c50;

    // 0x141b06335: mov qword ptr [rsp], rsi
    *(uint64_t*)0x7fff001fed78 = v7267;

    // 0x141b06372: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6a807509903a9825;

    // 0x141b06386: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6a807509903a9826;

    // 0x141b0638d: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fed80 = v7360;

    // 0x141b063a2: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fedcf = 0xfa;
    *(uint8_t*)0x7fff001fedce = 0xbd;
    *(uint8_t*)0x7fff001fedcd = 0xeb;
    *(uint8_t*)0x7fff001fedcc = 0xb0;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0x59;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v7239;

    // 0x141b063ca: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4926c40f140639f0;

    // 0x141b063d4: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001feda0 = v7442;

    // 0x141b0640b: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7189;

    // 0x141b06410: mov qword ptr [rsp + 0x78], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7280;

    // 0x141b06422: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed98 = v7553;

    // 0x141b0649a: cmp ebp, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064a3: cmp esi, ebp
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064c8: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064dc: cmp ebp, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0651e: cmp qword ptr [rsp + 0x20], r11
    *(bytes<0>*)<sym> = v7553;

    // 0x141b06527: cmp rdx, r11
    *(bytes<0>*)<sym> = v7633;

    // 0x141b06547: cmp ebx, ebp
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b065bb: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0xb7;
    *(uint8_t*)0x7fff001fee2e = 0xb7;
    *(uint8_t*)0x7fff001fee2d = 0x88;
    *(uint8_t*)0x7fff001fee2c = 0x6b;
    *(uint8_t*)0x7fff001fee2b = 0x87;
    *(uint8_t*)0x7fff001fee2a = 0xac;
    *(uint8_t*)0x7fff001fee29 = 0x83;
    *(uint64_t*)0x7fff001fee28 = v8092;

    // 0x141b0667a: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001fedaf = t583;
    *(uint8_t*)0x7fff001fedae = t584;
    *(uint8_t*)0x7fff001fedad = t585;
    *(uint8_t*)0x7fff001fedac = t586;
    *(uint8_t*)0x7fff001fedab = t587;
    *(uint8_t*)0x7fff001fedaa = t588;
    *(uint8_t*)0x7fff001feda9 = t589;
    *(uint64_t*)0x7fff001feda8 = v8370;

    // 0x141b06689: mov qword ptr [rsp + 0x18], r11
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v8048;

    // 0x141b066c0: mov qword ptr [rsp + 0x80], r15
    *(uint8_t*)0x7fff001fedff = t597;
    *(uint8_t*)0x7fff001fedfe = t598;
    *(uint8_t*)0x7fff001fedfd = t599;
    *(uint8_t*)0x7fff001fedfc = t600;
    *(uint8_t*)0x7fff001fedfb = t601;
    *(uint8_t*)0x7fff001fedfa = t602;
    *(uint8_t*)0x7fff001fedf9 = t603;
    *(uint64_t*)0x7fff001fedf8 = v8459;

    // 0x141b06709: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fedc0 = v8551;

    // 0x141b0680a: and eax, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x141b0680c: mov qword ptr [rsp + 0x68], rax
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v8848;

    // 0x141b06814: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8866;

    // 0x141b0681f: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fed9f = t612;
    *(uint8_t*)0x7fff001fed9e = t613;
    *(uint8_t*)0x7fff001fed9d = t614;
    *(uint8_t*)0x7fff001fed9c = t615;
    *(uint8_t*)0x7fff001fed9b = t616;
    *(uint8_t*)0x7fff001fed9a = t617;
    *(uint8_t*)0x7fff001fed99 = t618;
    *(uint64_t*)0x7fff001fed98 = v8881;

    // 0x141b0683c: movzx eax, cl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x141b0683f: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed8f = t621;
    *(uint8_t*)0x7fff001fed8e = t622;
    *(uint8_t*)0x7fff001fed8d = t623;
    *(uint8_t*)0x7fff001fed8c = t624;
    *(uint8_t*)0x7fff001fed8b = t625;
    *(uint8_t*)0x7fff001fed8a = t626;
    *(uint8_t*)0x7fff001fed89 = t627;
    *(uint64_t*)0x7fff001fed88 = v8944;

    // 0x141b0686f: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fee1f = t628;
    *(uint8_t*)0x7fff001fee1e = t629;
    *(uint8_t*)0x7fff001fee1d = t630;
    *(uint8_t*)0x7fff001fee1c = t631;
    *(uint8_t*)0x7fff001fee1b = t632;
    *(uint8_t*)0x7fff001fee1a = t633;
    *(uint8_t*)0x7fff001fee19 = t634;
    *(uint64_t*)0x7fff001fee18 = v8982;

    // 0x141b0687a: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x99;
    *(uint8_t*)0x7fff001feda5 = 0xe2;
    *(uint8_t*)0x7fff001feda4 = 0xe9;
    *(uint8_t*)0x7fff001feda3 = 0x82;
    *(uint8_t*)0x7fff001feda2 = 0x20;
    *(uint8_t*)0x7fff001feda1 = 0x8;
    *(uint64_t*)0x7fff001feda0 = v8997;

    // 0x141b06883: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedbf = t635;
    *(uint8_t*)0x7fff001fedbe = t636;
    *(uint8_t*)0x7fff001fedbd = t637;
    *(uint8_t*)0x7fff001fedbc = t638;
    *(uint8_t*)0x7fff001fedbb = t639;
    *(uint8_t*)0x7fff001fedba = t640;
    *(uint8_t*)0x7fff001fedb9 = t641;
    *(uint64_t*)0x7fff001fedb8 = v9010;

    // 0x141b0688c: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v9023;

    // 0x141b0689b: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fee27 = t649;
    *(uint8_t*)0x7fff001fee26 = t650;
    *(uint8_t*)0x7fff001fee25 = t651;
    *(uint8_t*)0x7fff001fee24 = t652;
    *(uint8_t*)0x7fff001fee23 = t653;
    *(uint8_t*)0x7fff001fee22 = t654;
    *(uint8_t*)0x7fff001fee21 = t655;
    *(uint64_t*)0x7fff001fee20 = v9036;

    // 0x141b068aa: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fee0f = t656;
    *(uint8_t*)0x7fff001fee0e = t657;
    *(uint8_t*)0x7fff001fee0d = t658;
    *(uint8_t*)0x7fff001fee0c = t659;
    *(uint8_t*)0x7fff001fee0b = t660;
    *(uint8_t*)0x7fff001fee0a = t661;
    *(uint8_t*)0x7fff001fee09 = t662;
    *(uint64_t*)0x7fff001fee08 = v9049;

    // 0x141b068bc: mov qword ptr [rax + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v8251;

    // 0x141b069e2: cmp r10, rax
    *(bytes<0>*)<sym> = t663;

    // 0x141b069ed: and eax, esi
    *(bytes<0>*)<sym> = t664;

    // 0x141b069f2: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fedb7 = t665;
    *(uint8_t*)0x7fff001fedb6 = t666;
    *(uint8_t*)0x7fff001fedb5 = t667;
    *(uint8_t*)0x7fff001fedb4 = t668;
    *(uint8_t*)0x7fff001fedb3 = t669;
    *(uint8_t*)0x7fff001fedb2 = t670;
    *(uint8_t*)0x7fff001fedb1 = t671;
    *(uint64_t*)0x7fff001fedb0 = v9417;

    // 0x141b06afe: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9723;

    // 0x141b06b37: and ebx, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x141b06b7b: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9883;

    // 0x141b06bc2: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fedaf = t673;
    *(uint8_t*)0x7fff001fedae = t674;
    *(uint8_t*)0x7fff001fedad = t675;
    *(uint8_t*)0x7fff001fedac = t676;
    *(uint8_t*)0x7fff001fedab = t677;
    *(uint8_t*)0x7fff001fedaa = t678;
    *(uint8_t*)0x7fff001feda9 = t679;
    *(uint64_t*)0x7fff001feda8 = v9951;

    // 0x141b06be9: movzx ecx, dil
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x141b06bf2: and edi, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x141b06ca1: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed87 = t683;
    *(uint8_t*)0x7fff001fed86 = t684;
    *(uint8_t*)0x7fff001fed85 = t685;
    *(uint8_t*)0x7fff001fed84 = t686;
    *(uint8_t*)0x7fff001fed83 = t687;
    *(uint8_t*)0x7fff001fed82 = t688;
    *(uint8_t*)0x7fff001fed81 = t689;
    *(uint64_t*)0x7fff001fed80 = v10232;

    // 0x141b06cd6: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fedc7 = t690;
    *(uint8_t*)0x7fff001fedc6 = t691;
    *(uint8_t*)0x7fff001fedc5 = t692;
    *(uint8_t*)0x7fff001fedc4 = t693;
    *(uint8_t*)0x7fff001fedc3 = t694;
    *(uint8_t*)0x7fff001fedc2 = t695;
    *(uint8_t*)0x7fff001fedc1 = t696;
    *(uint64_t*)0x7fff001fedc0 = v10293;

    // 0x141b06cf8: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fedb7 = t697;
    *(uint8_t*)0x7fff001fedb6 = t698;
    *(uint8_t*)0x7fff001fedb5 = t699;
    *(uint8_t*)0x7fff001fedb4 = t700;
    *(uint8_t*)0x7fff001fedb3 = t701;
    *(uint8_t*)0x7fff001fedb2 = t702;
    *(uint8_t*)0x7fff001fedb1 = t703;
    *(uint64_t*)0x7fff001fedb0 = v10327;

    // 0x141b06d11: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed97 = t704;
    *(uint8_t*)0x7fff001fed96 = t705;
    *(uint8_t*)0x7fff001fed95 = t706;
    *(uint8_t*)0x7fff001fed94 = t707;
    *(uint8_t*)0x7fff001fed93 = t708;
    *(uint8_t*)0x7fff001fed92 = t709;
    *(uint8_t*)0x7fff001fed91 = t710;
    *(uint64_t*)0x7fff001fed90 = v10354;

    // 0x141b06d35: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedbf = t711;
    *(uint8_t*)0x7fff001fedbe = t712;
    *(uint8_t*)0x7fff001fedbd = t713;
    *(uint8_t*)0x7fff001fedbc = t714;
    *(uint8_t*)0x7fff001fedbb = t715;
    *(uint8_t*)0x7fff001fedba = t716;
    *(uint8_t*)0x7fff001fedb9 = t717;
    *(uint64_t*)0x7fff001fedb8 = v10397;

    // 0x141b06d46: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed8f = t718;
    *(uint8_t*)0x7fff001fed8e = t719;
    *(uint8_t*)0x7fff001fed8d = t720;
    *(uint8_t*)0x7fff001fed8c = t721;
    *(uint8_t*)0x7fff001fed8b = t722;
    *(uint8_t*)0x7fff001fed8a = t723;
    *(uint8_t*)0x7fff001fed89 = t724;
    *(uint64_t*)0x7fff001fed88 = v10421;

    // 0x141b06e04: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v10651;

    // 0x141b06e07: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t732;
    *(uint8_t*)0x7fff001fee4e = t733;
    *(uint8_t*)0x7fff001fee4d = t734;
    *(uint8_t*)0x7fff001fee4c = t735;
    *(uint8_t*)0x7fff001fee4b = t736;
    *(uint8_t*)0x7fff001fee4a = t737;
    *(uint8_t*)0x7fff001fee49 = t738;
    *(uint64_t*)0x7fff001fee48 = v10647;

    // 0x141b06e3c: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t739;
    *(uint8_t*)0x7fff001fee76 = t740;
    *(uint8_t*)0x7fff001fee75 = t741;
    *(uint8_t*)0x7fff001fee74 = t742;
    *(uint8_t*)0x7fff001fee73 = t743;
    *(uint8_t*)0x7fff001fee72 = t744;
    *(uint8_t*)0x7fff001fee71 = t745;
    *(uint64_t*)0x7fff001fee70 = v10710;

    // 0x141b06e70: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t746;
    *(uint8_t*)0x7fff001fee96 = t747;
    *(uint8_t*)0x7fff001fee95 = t748;
    *(uint8_t*)0x7fff001fee94 = t749;
    *(uint8_t*)0x7fff001fee93 = t750;
    *(uint8_t*)0x7fff001fee92 = t751;
    *(uint8_t*)0x7fff001fee91 = t752;
    *(uint64_t*)0x7fff001fee90 = v10763;

    // 0x141b06e7c: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t753;
    *(uint8_t*)0x7fff001feece = t754;
    *(uint8_t*)0x7fff001feecd = t755;
    *(uint8_t*)0x7fff001feecc = t756;
    *(uint8_t*)0x7fff001feecb = t757;
    *(uint8_t*)0x7fff001feeca = t758;
    *(uint8_t*)0x7fff001feec9 = t759;
    *(uint64_t*)0x7fff001feec8 = v10782;

    // 0x141b06f21: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t760;
    *(uint8_t*)0x7fff001fef36 = t761;
    *(uint8_t*)0x7fff001fef35 = t762;
    *(uint8_t*)0x7fff001fef34 = t763;
    *(uint8_t*)0x7fff001fef33 = t764;
    *(uint8_t*)0x7fff001fef32 = t765;
    *(uint8_t*)0x7fff001fef31 = t766;
    *(uint64_t*)0x7fff001fef30 = v10962;

    // 0x141b06f45: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t767;
    *(uint8_t*)0x7fff001fef3e = t768;
    *(uint8_t*)0x7fff001fef3d = t769;
    *(uint8_t*)0x7fff001fef3c = t770;
    *(uint8_t*)0x7fff001fef3b = t771;
    *(uint8_t*)0x7fff001fef3a = t772;
    *(uint8_t*)0x7fff001fef39 = t773;
    *(uint64_t*)0x7fff001fef38 = v10993;

    // 0x141b06f51: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t774;
    *(uint8_t*)0x7fff001fefb6 = t775;
    *(uint8_t*)0x7fff001fefb5 = t776;
    *(uint8_t*)0x7fff001fefb4 = t777;
    *(uint8_t*)0x7fff001fefb3 = t778;
    *(uint8_t*)0x7fff001fefb2 = t779;
    *(uint8_t*)0x7fff001fefb1 = t780;
    *(uint64_t*)0x7fff001fefb0 = v11012;

    // 0x141b06f8c: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t781;
    *(uint8_t*)0x7fff001fefde = t782;
    *(uint8_t*)0x7fff001fefdd = t783;
    *(uint8_t*)0x7fff001fefdc = t784;
    *(uint8_t*)0x7fff001fefdb = t785;
    *(uint8_t*)0x7fff001fefda = t786;
    *(uint8_t*)0x7fff001fefd9 = t787;
    *(uint64_t*)0x7fff001fefd8 = v11083;

    // 0x14039836d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x140398372;

    // 0x14039837a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x14039837e;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t790;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t791;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t792;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t793;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t794;
    *(uint8_t*)0x7fff001feff6 = t795;
    *(uint8_t*)0x7fff001feff5 = t796;
    *(uint8_t*)0x7fff001feff4 = t797;
    *(uint8_t*)0x7fff001feff3 = t798;
    *(uint8_t*)0x7fff001feff2 = t799;
    *(uint8_t*)0x7fff001feff1 = t800;
    *(uint64_t*)0x7fff001feff0 = v11284;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v11316;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t801;
    *(uint8_t*)0x7fff001fefde = t802;
    *(uint8_t*)0x7fff001fefdd = t803;
    *(uint8_t*)0x7fff001fefdc = t804;
    *(uint8_t*)0x7fff001fefdb = t805;
    *(uint8_t*)0x7fff001fefda = t806;
    *(uint8_t*)0x7fff001fefd9 = t807;
    *(uint64_t*)0x7fff001fefd8 = v11238;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t808;
    *(uint8_t*)0x7fff001fefd6 = t809;
    *(uint8_t*)0x7fff001fefd5 = t810;
    *(uint8_t*)0x7fff001fefd4 = t811;
    *(uint8_t*)0x7fff001fefd3 = t812;
    *(uint8_t*)0x7fff001fefd2 = t813;
    *(uint8_t*)0x7fff001fefd1 = t814;
    *(uint64_t*)0x7fff001fefd0 = v11318;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t815;
    *(uint8_t*)0x7fff001fefce = t816;
    *(uint8_t*)0x7fff001fefcd = t817;
    *(uint8_t*)0x7fff001fefcc = t818;
    *(uint8_t*)0x7fff001fefcb = t819;
    *(uint8_t*)0x7fff001fefca = t820;
    *(uint8_t*)0x7fff001fefc9 = t821;
    *(uint64_t*)0x7fff001fefc8 = v11232;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t822;
    *(uint8_t*)0x7fff001fefc6 = t823;
    *(uint8_t*)0x7fff001fefc5 = t824;
    *(uint8_t*)0x7fff001fefc4 = t825;
    *(uint8_t*)0x7fff001fefc3 = t826;
    *(uint8_t*)0x7fff001fefc2 = t827;
    *(uint8_t*)0x7fff001fefc1 = t828;
    *(uint64_t*)0x7fff001fefc0 = v11310;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t808;
    *(uint8_t*)0x7fff001fefbe = t809;
    *(uint8_t*)0x7fff001fefbd = t810;
    *(uint8_t*)0x7fff001fefbc = t811;
    *(uint8_t*)0x7fff001fefbb = t812;
    *(uint8_t*)0x7fff001fefba = t813;
    *(uint8_t*)0x7fff001fefb9 = t814;
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint128_t*)0x7fff001fefb0 = v11325;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t829;
    *(uint8_t*)0x7fff001fef86 = t830;
    *(uint8_t*)0x7fff001fef85 = t831;
    *(uint8_t*)0x7fff001fef84 = t832;
    *(uint8_t*)0x7fff001fef83 = t833;
    *(uint8_t*)0x7fff001fef82 = t834;
    *(uint8_t*)0x7fff001fef81 = t835;
    *(uint64_t*)0x7fff001fef80 = v11282;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
