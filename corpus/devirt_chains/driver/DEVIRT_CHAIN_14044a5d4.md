# Devirtualized pseudocode — chain driver_14044a5d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044a5d4` |
| seed | `0xe6a0be52a4c58e3b` |
| insns_emulated | `1431` |
| expected_insns | `1244` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1266 |
| raw mem_writes | 1799 |
| stmts after lifting | 3065 |
| constant-only writes before fold | 1638 |
| constant-only writes after fold  | 1638 |
| byte-stores coalesced | 191 |
| stmts killed by DCE | 1081 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3767 - v3774)
    t2 = (v3784 + v3776)
    t3 = (v3794 + v3774)
    t4 = (v4704 ^ v4700)
    t5 = (v4706 * v4700)
    t6 = (v4717 >> 0x3c)
    t7 = (v4726 >> 0x20)
    t8 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
    t9 = (v4735 ^ v4713)
   t10 = (v4761 * v4700)
   t11 = (v4774 ^ v4772)
   t12 = (v4776 * v4772)
   t13 = (v4787 >> 0x3c)
   t14 = (v4796 >> 0x20)
   t15 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t16 = (v4805 ^ v4783)
   t17 = (v4821 ^ v4819)
   t18 = (v4823 * v4819)
   t19 = (v4834 >> 0x3c)
   t20 = (v4843 >> 0x20)
   t21 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t22 = (v4812 * v4772)
   t23 = (v4852 ^ v4830)
   t24 = (v4863 * v4819)
   t25 = (v4876 ^ v4874)
   t26 = (v4878 * v4874)
   t27 = (v4889 >> 0x3c)
   t28 = (v4898 >> 0x20)
   t29 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t30 = (v4907 ^ v4885)
   t31 = (v4914 * v4874)
   t32 = (v4859 ^ v4768)
   t33 = (v4870 ^ v4768)
   t34 = (v4921 ^ v4768)
   t35 = concat(0x0, ((v4979 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4979 == 1) ? 0x1 : 0x0))
   t37 = (v4996 ^ v4943)
   t38 = concat(0x0, ((v5010 == 0) ? 0x1 : 0x0))
   t39 = (v5025 ^ v4936)
   t40 = concat(0x0, ((v5039 == 0) ? 0x1 : 0x0))
   t41 = (v5034 | v5005)
   t42 = concat(0x0, ((v5066 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5070)
   t44 = (v5838 * v5840)
   t45 = (v5857 * v5842)
   t46 = (v5863 - v5836)
   t47 = (v5873 + v5865)
   t48 = (v5859 - v5885)
   t49 = (v5865 - v5885)
   t50 = (v5934 - v5919)
   t51 = (v6072 ^ v6070)
   t52 = (v6074 * v6070)
   t53 = (v6085 >> 0x3c)
   t54 = (v6094 >> 0x20)
   t55 = (v6096 >> (zext<64>(extract<7:0>(v6087)) & 0x3f))
   t56 = (v6103 ^ v6081)
   t57 = (v6117 * v6070)
   t58 = (v6124 ^ v4768)
   t59 = (v6204 + v6128)
   t60 = (v6206 * v5840)
   t61 = (v6218 - v6214)
   t62 = (v6228 + v6214)
   t63 = (v6197 - v6232)
   t64 = (v6248 + v6240)
   t65 = -(v6339)
   t66 = (v6349 - v6262)
   t67 = (v6363 - v6359)
   t68 = (v6386 + v6365)
   t69 = (v6341 - v6406)
   t70 = (v6462 + v6414)
   t71 = (v6790 - v6783)
   t72 = (v6792 + v6800)
   t73 = (v6810 * v5071)
   t74 = (v6783 + v6812)
   t75 = (v6800 - v6816)
   t76 = (v6824 + v6832)
   t77 = (v6812 + v6836)
   t78 = (v6802 - v6840)
   t79 = (v6824 - v6836)
   t80 = (v6862 - v6858)
   t81 = (v6968 - v6976)
   t82 = (v6990 + v6986)
   t83 = (v6262 + v2792)
   t84 = (v7006 + v6406)
   t85 = (v7014 + v6976)
   t86 = (v6836 + v6816)
   t87 = (v6848 - v6858)
   t88 = (v7042 + v6858)
   t89 = (v7050 - v7068)
   t90 = (v7058 + v7068)
   t91 = (v7088 + v7080)
   t92 = (v7123 + v7034)
   t93 = (v7125 + 0x599bf)
   t94 = (v7170 | v5041)
   t95 = (v7179 | v7172)
   t96 = (v7181 | v7188)
   t97 = (v7190 | v5796)
   t98 = (v7206 * v7208)
   t99 = (v7216 * v7208)
  t100 = (v7229 * v7227)
  t101 = (v7231 + v7210)
  t102 = (v7223 * v7204)
  t103 = (v7258 * v7208)
  t104 = (v7264 + v7260)
  t105 = (v7280 + v7272)
  t106 = (v7290 * v7227)
  t107 = (v7282 + v7243)
  t108 = (v7292 + v7243)
  t109 = (v7235 + v7312)
  t110 = (v7304 - v7312)
  t111 = (v7440 + v7448)
  t112 = (v7450 + v7469)
  t113 = (v7471 * v7473)
  t114 = (v7496 * v7473)
  t115 = (v7521 * v7519)
  t116 = (v7538 * v7519)
  t117 = (v7519 | v7544)
  t118 = (v7546 | v7188)
  t119 = (v7702 + v7540)
  t120 = (v7540 - v7712)
  t121 = (v7737 + v7729)
  t122 = (v7729 - v7747)
  t123 = (v7770 + v7762)
  t124 = (v7799 + v7791)
  t125 = (v7791 - v7811)
  t126 = (v7826 + v7770)
  t127 = -(v7886)
  t128 = (v7571 | v7953)
  t129 = (v7960 * v7376)
  t130 = (v7973 + v7967)
  t131 = (v8011 - v8004)
  t132 = (v8021 + v8013)
  t133 = (v8042 + v8075)
  t134 = (v8100 >> 0x2)
  t135 = zext<?>(v8126)
  t136 = (v8172 ^ v8127)
  t137 = (v8181 * v8174)
  t138 = (v8187 * v7448)
  t139 = (v8193 - v7475)
  t140 = (v8203 - v2844)
  t141 = (v8205 - v7420)
  t142 = (v8189 + v8213)
  t143 = (v8213 - v8242)
  t144 = (v8246 + v8183)
  t145 = (v8353 - v7504)
  t146 = (v8098 >> 0xc)
  t147 = (v8395 * v8378)
  t148 = (v8397 + v8355)
  t149 = (v8378 + v8355)
  t150 = (v8401 - v8425)
  t151 = (v8409 - v8425)
  t152 = (v8443 - v8439)
  t153 = (v8417 - v8425)
  t154 = (v8474 - v8439)
  t155 = (v8195 + v7450)
  t156 = (v8532 + v7475)
  t157 = (v8522 - v8242)
  t158 = (v8540 + v8242)
  t159 = (v8548 - v8564)
  t160 = (v8556 + v8564)
  t161 = (v8586 + v8584)
  t162 = (v8588 + v8596)
  t163 = (v8621 - v8266)
  t164 = (v8631 + v8623)
  t165 = (v8676 + v4184)
  t166 = (v8678 + v8425)
  t167 = (v8686 + v8439)
  t168 = (v8702 + v8498)
  t169 = (v8747 * v8743)
  t170 = (v8753 * v8743)
  t171 = (v8749 + v8741)
  t172 = (v8767 - v8741)
  t173 = (v8769 + v8733)
  t174 = (v8759 + v8787)
  t175 = (v8755 - v8787)
  t176 = (v8807 + v8791)
  t177 = (v8830 - v8832)
  t178 = (v8842 + v8834)
  t179 = (v8854 + v8864)
  t180 = (v8889 ^ v8127)
  t181 = (v8904 * v8897)
  t182 = (v8918 * v8914)
  t183 = (v8920 + v8912)
  t184 = (v8906 - v8912)
  t185 = (v8940 * v8914)
  t186 = (v8932 + v8942)
  t187 = (v8924 + v8954)
  t188 = (v8942 - v8954)
  t189 = (v8974 + v8958)
  t190 = (v8997 - v8999)
  t191 = (v9009 + v9001)
  t192 = (v9021 + v9029)
  t193 = (v9052 - v9054)
  t194 = (v9064 + v9056)
  t195 = (v9080 + v9074)
  t196 = (v9107 * v5842)
  t197 = (v9109 + v3058)
  t198 = (v9113 + v5885)
  t199 = (v9121 + v5919)
  t200 = (v9129 + v7886)
  t201 = (v9205 + v6128)
  t202 = (v9226 + v2954)
  t203 = (v9228 + v7712)
  t204 = (v9236 + v7747)
  t205 = (v9252 + v7811)
  t206 = (v9278 + v9276)
  t207 = (v9280 + v7127)
  t208 = (v9531 * v9529)
  t209 = (v9537 >> 0x20)
  t210 = (v9546 >> 0x3c)
  t211 = (v9539 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t212 = (v9555 ^ v9533)
  t213 = (v9562 * v9529)
  t214 = (v9569 ^ v9523)
  t215 = (v9580 * v9573)
  t216 = (v9586 ^ v9582)
  t217 = (v9599 * v9573)
  t218 = -(v9601)
  t219 = (v9617 * v9573)
  t220 = -(v9619)
  t221 = (v9635 * v9573)
  t222 = (v9641 ^ v9523)
  t223 = (v9643 ^ v9637)
  t224 = (v9525 * v9573)
  t225 = (v9677 - v9673)
  t226 = (v9763 * v9761)
  t227 = (v9769 >> 0x20)
  t228 = (v9778 >> 0x3c)
  t229 = (v9771 >> (zext<64>(extract<7:0>(v9780)) & 0x3f))
  t230 = (v9787 ^ v9765)
  t231 = (v9796 * v9761)
  t232 = (v9803 ^ v9757)
  t233 = (v9828 * v9807)
  t234 = -(v9830)
  t235 = (v9846 * v9807)
  t236 = (v9852 ^ v9757)
  t237 = (v9854 ^ v9848)
  t238 = (v9868 * v9807)
  t239 = (v9874 - v9870)
  t240 = (v9940 * v9938)
  t241 = (v9946 >> 0x20)
  t242 = (v9955 >> 0x3c)
  t243 = (v9948 >> (zext<64>(extract<7:0>(v9957)) & 0x3f))
  t244 = (v9964 ^ v9942)
  t245 = (v9971 * v9938)
  t246 = (v9978 ^ v9936)
  t247 = (v9989 * v9982)
  t248 = (v9995 ^ v9991)
  t249 = (v10004 * v9982)
  t250 = (v10010 ^ v10006)
  t251 = (v10019 * v9982)
  t252 = (v10025 ^ v10021)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2805)
  t338 = extract<55:48>(v2805)
  t339 = extract<47:40>(v2805)
  t340 = extract<39:32>(v2805)
  t341 = extract<31:24>(v2805)
  t342 = extract<23:16>(v2805)
  t343 = extract<15:8>(v2805)
  t344 = extract<63:56>(v2818)
  t345 = extract<55:48>(v2818)
  t346 = extract<47:40>(v2818)
  t347 = extract<39:32>(v2818)
  t348 = extract<31:24>(v2818)
  t349 = extract<23:16>(v2818)
  t350 = extract<15:8>(v2818)
  t351 = extract<63:56>(v2908)
  t352 = extract<55:48>(v2908)
  t353 = extract<47:40>(v2908)
  t354 = extract<39:32>(v2908)
  t355 = extract<31:24>(v2908)
  t356 = extract<23:16>(v2908)
  t357 = extract<15:8>(v2908)
  t358 = extract<63:56>(v2941)
  t359 = extract<55:48>(v2941)
  t360 = extract<47:40>(v2941)
  t361 = extract<39:32>(v2941)
  t362 = extract<31:24>(v2941)
  t363 = extract<23:16>(v2941)
  t364 = extract<15:8>(v2941)
  t365 = extract<63:56>(v2967)
  t366 = extract<55:48>(v2967)
  t367 = extract<47:40>(v2967)
  t368 = extract<39:32>(v2967)
  t369 = extract<31:24>(v2967)
  t370 = extract<23:16>(v2967)
  t371 = extract<15:8>(v2967)
  t372 = extract<63:56>(v2993)
  t373 = extract<55:48>(v2993)
  t374 = extract<47:40>(v2993)
  t375 = extract<39:32>(v2993)
  t376 = extract<31:24>(v2993)
  t377 = extract<23:16>(v2993)
  t378 = extract<15:8>(v2993)
  t379 = extract<63:56>(v3006)
  t380 = extract<55:48>(v3006)
  t381 = extract<47:40>(v3006)
  t382 = extract<39:32>(v3006)
  t383 = extract<31:24>(v3006)
  t384 = extract<23:16>(v3006)
  t385 = extract<15:8>(v3006)
  t386 = extract<63:56>(v3019)
  t387 = extract<55:48>(v3019)
  t388 = extract<47:40>(v3019)
  t389 = extract<39:32>(v3019)
  t390 = extract<31:24>(v3019)
  t391 = extract<23:16>(v3019)
  t392 = extract<15:8>(v3019)
  t393 = extract<63:56>(v3032)
  t394 = extract<55:48>(v3032)
  t395 = extract<47:40>(v3032)
  t396 = extract<39:32>(v3032)
  t397 = extract<31:24>(v3032)
  t398 = extract<23:16>(v3032)
  t399 = extract<15:8>(v3032)
  t400 = extract<63:56>(v3045)
  t401 = extract<55:48>(v3045)
  t402 = extract<47:40>(v3045)
  t403 = extract<39:32>(v3045)
  t404 = extract<31:24>(v3045)
  t405 = extract<23:16>(v3045)
  t406 = extract<15:8>(v3045)
  t407 = extract<63:56>(v3058)
  t408 = extract<55:48>(v3058)
  t409 = extract<47:40>(v3058)
  t410 = extract<39:32>(v3058)
  t411 = extract<31:24>(v3058)
  t412 = extract<23:16>(v3058)
  t413 = extract<15:8>(v3058)
  t414 = extract<63:56>(v3507)
  t415 = extract<55:48>(v3507)
  t416 = extract<47:40>(v3507)
  t417 = extract<39:32>(v3507)
  t418 = extract<31:24>(v3507)
  t419 = extract<23:16>(v3507)
  t420 = extract<15:8>(v3507)
  t421 = extract<63:56>(v3571)
  t422 = extract<55:48>(v3571)
  t423 = extract<47:40>(v3571)
  t424 = extract<39:32>(v3571)
  t425 = extract<31:24>(v3571)
  t426 = extract<23:16>(v3571)
  t427 = extract<15:8>(v3571)
  t428 = extract<63:56>(v3798)
  t429 = extract<55:48>(v3798)
  t430 = extract<47:40>(v3798)
  t431 = extract<39:32>(v3798)
  t432 = extract<31:24>(v3798)
  t433 = extract<23:16>(v3798)
  t434 = extract<15:8>(v3798)
  t435 = extract<63:56>(v4768)
  t436 = extract<55:48>(v4768)
  t437 = extract<47:40>(v4768)
  t438 = extract<39:32>(v4768)
  t439 = extract<31:24>(v4768)
  t440 = extract<23:16>(v4768)
  t441 = extract<15:8>(v4768)
  t442 = (v4950 - v4957)
  t443 = (extract<31:0>(v4994) & extract<31:0>(v5068))
  t444 = extract<63:56>(v5071)
  t445 = extract<55:48>(v5071)
  t446 = extract<47:40>(v5071)
  t447 = extract<39:32>(v5071)
  t448 = extract<31:24>(v5070)
  t449 = extract<23:16>(v5070)
  t450 = extract<15:8>(v5070)
  t451 = extract<63:56>(v5842)
  t452 = extract<55:48>(v5842)
  t453 = extract<47:40>(v5842)
  t454 = extract<39:32>(v5842)
  t455 = extract<31:24>(v5842)
  t456 = extract<23:16>(v5842)
  t457 = extract<15:8>(v5842)
  t458 = extract<63:56>(v5885)
  t459 = extract<55:48>(v5885)
  t460 = extract<47:40>(v5885)
  t461 = extract<39:32>(v5885)
  t462 = extract<31:24>(v5885)
  t463 = extract<23:16>(v5885)
  t464 = extract<15:8>(v5885)
  t465 = extract<63:56>(v5900)
  t466 = extract<55:48>(v5900)
  t467 = extract<47:40>(v5900)
  t468 = extract<39:32>(v5900)
  t469 = extract<31:24>(v5900)
  t470 = extract<23:16>(v5900)
  t471 = extract<15:8>(v5900)
  t472 = extract<63:56>(v5919)
  t473 = extract<55:48>(v5919)
  t474 = extract<47:40>(v5919)
  t475 = extract<39:32>(v5919)
  t476 = extract<31:24>(v5919)
  t477 = extract<23:16>(v5919)
  t478 = extract<15:8>(v5919)
  t479 = extract<63:56>(v5952)
  t480 = extract<55:48>(v5952)
  t481 = extract<47:40>(v5952)
  t482 = extract<39:32>(v5952)
  t483 = extract<31:24>(v5952)
  t484 = extract<23:16>(v5952)
  t485 = extract<15:8>(v5952)
  t486 = extract<63:56>(v6128)
  t487 = extract<55:48>(v6128)
  t488 = extract<47:40>(v6128)
  t489 = extract<39:32>(v6128)
  t490 = extract<31:24>(v6128)
  t491 = extract<23:16>(v6128)
  t492 = extract<15:8>(v6128)
  t493 = extract<63:56>(v6365)
  t494 = extract<55:48>(v6365)
  t495 = extract<47:40>(v6365)
  t496 = extract<39:32>(v6365)
  t497 = extract<31:24>(v6365)
  t498 = extract<23:16>(v6365)
  t499 = extract<15:8>(v6365)
  t500 = extract<63:56>(v6658)
  t501 = extract<55:48>(v6658)
  t502 = extract<47:40>(v6658)
  t503 = extract<39:32>(v6658)
  t504 = extract<31:24>(v6658)
  t505 = extract<23:16>(v6658)
  t506 = extract<15:8>(v6658)
  t507 = extract<63:56>(v7127)
  t508 = extract<55:48>(v7127)
  t509 = extract<47:40>(v7127)
  t510 = extract<39:32>(v7127)
  t511 = extract<31:24>(v7127)
  t512 = extract<23:16>(v7127)
  t513 = extract<15:8>(v7127)
  t514 = extract<63:56>(v7115)
  t515 = extract<55:48>(v7115)
  t516 = extract<47:40>(v7115)
  t517 = extract<39:32>(v7115)
  t518 = extract<31:24>(v7115)
  t519 = extract<23:16>(v7115)
  t520 = extract<15:8>(v7115)
  t521 = extract<63:56>(v7336)
  t522 = extract<55:48>(v7336)
  t523 = extract<47:40>(v7336)
  t524 = extract<39:32>(v7336)
  t525 = extract<31:24>(v7336)
  t526 = extract<23:16>(v7336)
  t527 = extract<15:8>(v7336)
  t528 = extract<63:56>(v7450)
  t529 = extract<55:48>(v7450)
  t530 = extract<47:40>(v7450)
  t531 = extract<39:32>(v7450)
  t532 = extract<31:24>(v7450)
  t533 = extract<23:16>(v7450)
  t534 = extract<15:8>(v7450)
  t535 = extract<63:56>(v7475)
  t536 = extract<55:48>(v7475)
  t537 = extract<47:40>(v7475)
  t538 = extract<39:32>(v7475)
  t539 = extract<31:24>(v7475)
  t540 = extract<23:16>(v7475)
  t541 = extract<15:8>(v7475)
  t542 = extract<63:56>(v7504)
  t543 = extract<55:48>(v7504)
  t544 = extract<47:40>(v7504)
  t545 = extract<39:32>(v7504)
  t546 = extract<31:24>(v7504)
  t547 = extract<23:16>(v7504)
  t548 = extract<15:8>(v7504)
  t549 = extract<63:56>(v7523)
  t550 = extract<55:48>(v7523)
  t551 = extract<47:40>(v7523)
  t552 = extract<39:32>(v7523)
  t553 = extract<31:24>(v7523)
  t554 = extract<23:16>(v7523)
  t555 = extract<15:8>(v7523)
  t556 = extract<63:56>(v7712)
  t557 = extract<55:48>(v7712)
  t558 = extract<47:40>(v7712)
  t559 = extract<39:32>(v7712)
  t560 = extract<31:24>(v7712)
  t561 = extract<23:16>(v7712)
  t562 = extract<15:8>(v7712)
  t563 = extract<63:56>(v7747)
  t564 = extract<55:48>(v7747)
  t565 = extract<47:40>(v7747)
  t566 = extract<39:32>(v7747)
  t567 = extract<31:24>(v7747)
  t568 = extract<23:16>(v7747)
  t569 = extract<15:8>(v7747)
  t570 = extract<63:56>(v7811)
  t571 = extract<55:48>(v7811)
  t572 = extract<47:40>(v7811)
  t573 = extract<39:32>(v7811)
  t574 = extract<31:24>(v7811)
  t575 = extract<23:16>(v7811)
  t576 = extract<15:8>(v7811)
  t577 = extract<63:56>(v7886)
  t578 = extract<55:48>(v7886)
  t579 = extract<47:40>(v7886)
  t580 = extract<39:32>(v7886)
  t581 = extract<31:24>(v7886)
  t582 = extract<23:16>(v7886)
  t583 = extract<15:8>(v7886)
  t584 = extract<63:56>(v7981)
  t585 = extract<55:48>(v7981)
  t586 = extract<47:40>(v7981)
  t587 = extract<39:32>(v7981)
  t588 = extract<31:24>(v7981)
  t589 = extract<23:16>(v7981)
  t590 = extract<15:8>(v7981)
  t591 = extract<63:56>(v8079)
  t592 = extract<55:48>(v8079)
  t593 = extract<47:40>(v8079)
  t594 = extract<39:32>(v8079)
  t595 = extract<31:24>(v8079)
  t596 = extract<23:16>(v8079)
  t597 = extract<15:8>(v8079)
  t598 = (extract<31:0>(v8102) * 0x8fe99be9)
  t599 = extract<63:56>(v8498)
  t600 = extract<55:48>(v8498)
  t601 = extract<47:40>(v8498)
  t602 = extract<39:32>(v8498)
  t603 = extract<31:24>(v8498)
  t604 = extract<23:16>(v8498)
  t605 = extract<15:8>(v8498)
  t606 = extract<63:56>(v8600)
  t607 = extract<55:48>(v8600)
  t608 = extract<47:40>(v8600)
  t609 = extract<39:32>(v8600)
  t610 = extract<31:24>(v8600)
  t611 = extract<23:16>(v8600)
  t612 = extract<15:8>(v8600)
  t613 = extract<63:56>(v8710)
  t614 = extract<55:48>(v8710)
  t615 = extract<47:40>(v8710)
  t616 = extract<39:32>(v8710)
  t617 = extract<31:24>(v8710)
  t618 = extract<23:16>(v8710)
  t619 = extract<15:8>(v8710)
  t620 = extract<63:56>(v8811)
  t621 = extract<55:48>(v8811)
  t622 = extract<47:40>(v8811)
  t623 = extract<39:32>(v8811)
  t624 = extract<31:24>(v8811)
  t625 = extract<23:16>(v8811)
  t626 = extract<15:8>(v8811)
  t627 = extract<63:56>(v8868)
  t628 = extract<55:48>(v8868)
  t629 = extract<47:40>(v8868)
  t630 = extract<39:32>(v8868)
  t631 = extract<31:24>(v8868)
  t632 = extract<23:16>(v8868)
  t633 = extract<15:8>(v8868)
  t634 = extract<63:56>(v8978)
  t635 = extract<55:48>(v8978)
  t636 = extract<47:40>(v8978)
  t637 = extract<39:32>(v8978)
  t638 = extract<31:24>(v8978)
  t639 = extract<23:16>(v8978)
  t640 = extract<15:8>(v8978)
  t641 = extract<63:56>(v9033)
  t642 = extract<55:48>(v9033)
  t643 = extract<47:40>(v9033)
  t644 = extract<39:32>(v9033)
  t645 = extract<31:24>(v9033)
  t646 = extract<23:16>(v9033)
  t647 = extract<15:8>(v9033)
  t648 = extract<63:56>(v9088)
  t649 = extract<55:48>(v9088)
  t650 = extract<47:40>(v9088)
  t651 = extract<39:32>(v9088)
  t652 = extract<31:24>(v9088)
  t653 = extract<23:16>(v9088)
  t654 = extract<15:8>(v9088)
  t655 = extract<63:56>(v9147)
  t656 = extract<55:48>(v9147)
  t657 = extract<47:40>(v9147)
  t658 = extract<39:32>(v9147)
  t659 = extract<31:24>(v9147)
  t660 = extract<23:16>(v9147)
  t661 = extract<15:8>(v9147)
  t662 = extract<63:56>(v9207)
  t663 = extract<55:48>(v9207)
  t664 = extract<47:40>(v9207)
  t665 = extract<39:32>(v9207)
  t666 = extract<31:24>(v9207)
  t667 = extract<23:16>(v9207)
  t668 = extract<15:8>(v9207)
  t669 = extract<63:56>(v9358)
  t670 = extract<55:48>(v9358)
  t671 = extract<47:40>(v9358)
  t672 = extract<39:32>(v9358)
  t673 = extract<31:24>(v9358)
  t674 = extract<23:16>(v9358)
  t675 = extract<15:8>(v9358)
  t676 = extract<63:56>(v9334)
  t677 = extract<55:48>(v9334)
  t678 = extract<47:40>(v9334)
  t679 = extract<39:32>(v9334)
  t680 = extract<31:24>(v9334)
  t681 = extract<23:16>(v9334)
  t682 = extract<15:8>(v9334)
  t683 = extract<63:56>(v9356)
  t684 = extract<55:48>(v9356)
  t685 = extract<47:40>(v9356)
  t686 = extract<39:32>(v9356)
  t687 = extract<31:24>(v9356)
  t688 = extract<23:16>(v9356)
  t689 = extract<15:8>(v9356)
  t690 = extract<63:56>(v9332)
  t691 = extract<55:48>(v9332)
  t692 = extract<47:40>(v9332)
  t693 = extract<39:32>(v9332)
  t694 = extract<31:24>(v9332)
  t695 = extract<23:16>(v9332)
  t696 = extract<15:8>(v9332)
  t697 = extract<63:56>(v9342)
  t698 = extract<55:48>(v9342)
  t699 = extract<47:40>(v9342)
  t700 = extract<39:32>(v9342)
  t701 = extract<31:24>(v9342)
  t702 = extract<23:16>(v9342)
  t703 = extract<15:8>(v9342)
  t704 = extract<63:56>(v9374)
  t705 = extract<55:48>(v9374)
  t706 = extract<47:40>(v9374)
  t707 = extract<39:32>(v9374)
  t708 = extract<31:24>(v9374)
  t709 = extract<23:16>(v9374)
  t710 = extract<15:8>(v9374)
  t711 = extract<63:56>(v9364)
  t712 = extract<55:48>(v9364)
  t713 = extract<47:40>(v9364)
  t714 = extract<39:32>(v9364)
  t715 = extract<31:24>(v9364)
  t716 = extract<23:16>(v9364)
  t717 = extract<15:8>(v9364)
  t718 = extract<63:56>(v9372)
  t719 = extract<55:48>(v9372)
  t720 = extract<47:40>(v9372)
  t721 = extract<39:32>(v9372)
  t722 = extract<31:24>(v9372)
  t723 = extract<23:16>(v9372)
  t724 = extract<15:8>(v9372)
  t725 = extract<63:56>(v9378)
  t726 = extract<55:48>(v9378)
  t727 = extract<47:40>(v9378)
  t728 = extract<39:32>(v9378)
  t729 = extract<31:24>(v9378)
  t730 = extract<23:16>(v9378)
  t731 = extract<15:8>(v9378)
  t732 = extract<63:56>(v9506)
  t733 = extract<55:48>(v9506)
  t734 = extract<47:40>(v9506)
  t735 = extract<39:32>(v9506)
  t736 = extract<31:24>(v9506)
  t737 = extract<23:16>(v9506)
  t738 = extract<15:8>(v9506)
  t739 = extract<63:56>(v9523)
  t740 = extract<55:48>(v9523)
  t741 = extract<47:40>(v9523)
  t742 = extract<39:32>(v9523)
  t743 = extract<31:24>(v9523)
  t744 = extract<23:16>(v9523)
  t745 = extract<15:8>(v9523)
  t746 = extract<63:56>(v9757)
  t747 = extract<55:48>(v9757)
  t748 = extract<47:40>(v9757)
  t749 = extract<39:32>(v9757)
  t750 = extract<31:24>(v9757)
  t751 = extract<23:16>(v9757)
  t752 = extract<15:8>(v9757)
  t753 = extract<63:56>(v9807)
  t754 = extract<55:48>(v9807)
  t755 = extract<47:40>(v9807)
  t756 = extract<39:32>(v9807)
  t757 = extract<31:24>(v9807)
  t758 = extract<23:16>(v9807)
  t759 = extract<15:8>(v9807)
  t760 = (v10012 & v9997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429785ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141534212: mov rbp, rsp
    rbp = v2770;

    // 0x14153421c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141534227: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141534230: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141534242: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14153424a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14153427c: mov rcx, rdx
    rcx = v2878;

    // 0x14153427f: mov r11, rdx
    r11 = v2878;

    // 0x141534292: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14153429e: imul rdx, rdi
    rdx = v2900;

    // 0x1415342a8: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1415342b7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1415342c6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1415342d5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1415342e4: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1415342f3: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141534302: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141534311: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141534320: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14153432f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141534359: mov rcx, r11
    rcx = v2888;

    // 0x14153436c: imul rdx, rdi
    rdx = v3105;

    // 0x141534391: mov rcx, r11
    rcx = v2888;

    // 0x1415343a4: imul rdx, rdi
    rdx = v3167;

    // 0x1415343c9: mov rcx, r11
    rcx = v2888;

    // 0x1415343dc: imul rdx, rdi
    rdx = v3229;

    // 0x141534401: mov rcx, r11
    rcx = v2888;

    // 0x141534414: imul rdx, rdi
    rdx = v3291;

    // 0x141534439: mov rcx, r11
    rcx = v2888;

    // 0x14153444c: imul rdx, rdi
    rdx = v3353;

    // 0x141534471: mov rcx, r11
    rcx = v2888;

    // 0x141534484: imul rdx, rdi
    rdx = v3415;

    // 0x1415344a9: mov rcx, r11
    rcx = v2888;

    // 0x1415344bc: imul rdx, rdi
    rdx = v3477;

    // 0x1415344d0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3032;

    // 0x1415344e8: mov rcx, r11
    rcx = v2888;

    // 0x1415344fb: imul rdx, rdi
    rdx = v3541;

    // 0x14153450f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3058;

    // 0x141534527: mov rdx, r11
    rdx = v2888;

    // 0x14153452a: mov r8, r11
    r8 = v2888;

    // 0x141534541: mov rdx, r10
    rdx = v2844;

    // 0x14153454e: imul rcx, rdi
    rcx = v3618;

    // 0x141534552: mov r9, rdi
    r9 = v2874;

    // 0x1415345a9: imul rsi, r11
    rsi = v3729;

    // 0x1415345bd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x1415345c1: sub rcx, rsi
    rcx = t1;

    // 0x1415345ce: add rdx, rcx
    rdx = t2;

    // 0x1415345d1: imul rdx, r11
    rdx = v3786;

    // 0x1415345d5: add rdx, rsi
    rdx = t3;

    // 0x1415345f3: mov rax, r8
    rax = v3595;

    // 0x141534606: imul rax, rdi
    rax = v3840;

    // 0x141534676: imul r8, r11
    r8 = v3947;

    // 0x14153468a: mov rsi, r10
    rsi = v2844;

    // 0x1415346e3: mov r12, r10
    r12 = v2844;

    // 0x1415346ec: imul rbx, r9
    rbx = v4054;

    // 0x141534703: imul r15, r11
    r15 = v4114;

    // 0x14153471e: mov r15, r10
    r15 = v2844;

    // 0x14153472b: mov r10, r8
    r10 = v4176;

    // 0x14153472e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3628;

    // 0x141534738: mov r14, r8
    r14 = v4188;

    // 0x14153475c: mov r12, r8
    r12 = v4228;

    // 0x1415347a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3890;

    // 0x1415347aa: imul rbx, r11
    rbx = v4301;

    // 0x1415347b8: mov r8, qword ptr [rbp - 0x18]
    r8 = v4008;

    // 0x1415347bc: imul r8, r11
    r8 = v4326;

    // 0x1415347c7: imul rcx, r11
    rcx = v4343;

    // 0x1415347d5: imul r12, r11
    r12 = v4236;

    // 0x1415347dd: imul rsi, r11
    rsi = v4257;

    // 0x1415347e5: mov r14, qword ptr [rbp - 0x30]
    r14 = v2874;

    // 0x1415347e9: imul r9, r14
    r9 = v4293;

    // 0x141534816: mov rsi, rcx
    rsi = v4457;

    // 0x141534824: mov rax, qword ptr [rbp - 8]
    rax = v2888;

    // 0x141534838: imul rcx, rsi
    rcx = v4503;

    // 0x141534866: imul rdx, r11
    rdx = v4542;

    // 0x141534897: imul rdx, r14
    rdx = v4617;

    // 0x14153489b: mov rbx, r14
    rbx = v4404;

    // 0x1415348ab: mov r14, r13
    r14 = v2846;

    // 0x1415348d8: mov r10, rcx
    r10 = v4686;

    // 0x1415348db: imul r8, r11
    r8 = v4660;

    // 0x1415348e9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2818;

    // 0x1415348ed: mov rdx, rsi
    rdx = v4702;

    // 0x1415348f0: xor rdx, rax
    rdx = t4;

    // 0x1415348f3: imul rdx, rax
    rdx = t5;

    // 0x1415348f7: mov rcx, rdx
    rcx = v4713;

    // 0x1415348fa: shr rcx, 0x3c
    rcx = t6;

    // 0x1415348fe: mov rdi, rdx
    rdi = v4713;

    // 0x141534901: shr rdi, 0x20
    rdi = t7;

    // 0x141534905: shr rdi, cl
    rdi = t8;

    // 0x14153490f: xor rdi, rdx
    rdi = t9;

    // 0x141534912: imul rdi, rax
    rdi = t10;

    // 0x141534920: mov rdx, rsi
    rdx = v4702;

    // 0x141534923: xor rdx, r8
    rdx = t11;

    // 0x141534926: imul rdx, r8
    rdx = t12;

    // 0x14153492a: mov rcx, rdx
    rcx = v4783;

    // 0x14153492d: shr rcx, 0x3c
    rcx = t13;

    // 0x141534931: mov rax, rdx
    rax = v4783;

    // 0x141534934: shr rax, 0x20
    rax = t14;

    // 0x141534938: shr rax, cl
    rax = t15;

    // 0x14153493b: xor rax, rdx
    rax = t16;

    // 0x141534948: mov r13, rsi
    r13 = v4702;

    // 0x14153494b: xor r13, r15
    r13 = t17;

    // 0x14153494e: imul r13, r15
    r13 = t18;

    // 0x141534952: mov rcx, r13
    rcx = v4830;

    // 0x141534955: shr rcx, 0x3c
    rcx = t19;

    // 0x141534959: mov rdx, r13
    rdx = v4830;

    // 0x14153495c: shr rdx, 0x20
    rdx = t20;

    // 0x141534960: shr rdx, cl
    rdx = t21;

    // 0x141534963: imul rax, r8
    rax = t22;

    // 0x141534967: xor rdx, r13
    rdx = t23;

    // 0x14153496a: imul rdx, r15
    rdx = t24;

    // 0x141534978: mov r15, rsi
    r15 = v4702;

    // 0x14153497b: xor r15, r8
    r15 = t25;

    // 0x14153497e: imul r15, r8
    r15 = t26;

    // 0x141534982: mov rcx, r15
    rcx = v4885;

    // 0x141534985: shr rcx, 0x3c
    rcx = t27;

    // 0x141534989: mov r13, r15
    r13 = v4885;

    // 0x14153498c: shr r13, 0x20
    r13 = t28;

    // 0x141534990: shr r13, cl
    r13 = t29;

    // 0x141534993: xor r13, r15
    r13 = t30;

    // 0x141534996: imul r13, r8
    r13 = t31;

    // 0x1415349a1: xor rax, rdi
    rax = t32;

    // 0x1415349a4: xor rdx, rdi
    rdx = t33;

    // 0x1415349a7: xor r13, rdi
    r13 = t34;

    // 0x1415349bb: setne dil
    rdi = t35;

    // 0x1415349c6: sete sil
    rsi = t36;

    // 0x1415349d6: xor rcx, rdx
    rcx = t37;

    // 0x1415349d9: setne dil
    rdi = t38;

    // 0x1415349f0: xor rdx, rax
    rdx = t39;

    // 0x1415349f3: setne dil
    rdi = t40;

    // 0x141534a00: or rdx, rcx
    rdx = t41;

    // 0x141534a03: sete al
    rax = t42;

    // 0x141534a06: and esi, eax
    rsi = t43;

    // 0x141534a16: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2980;

    // 0x141534a2b: mov r15, rax
    r15 = v5093;

    // 0x141534a2e: xor r15, rdi
    r15 = v5097;

    // 0x141534a35: mov rcx, r15
    rcx = v5108;

    // 0x141534a3c: mov r10, r15
    r10 = v5108;

    // 0x141534a50: mov rdx, rax
    rdx = v5093;

    // 0x141534a53: mov r8, rax
    r8 = v5093;

    // 0x141534a56: xor rdx, r13
    rdx = v5137;

    // 0x141534a5d: mov rcx, rdx
    rcx = v5150;

    // 0x141534a64: mov rax, rdx
    rax = v5150;

    // 0x141534a96: mov rdi, r8
    rdi = v5141;

    // 0x141534aa0: xor rdi, rax
    rdi = v5217;

    // 0x141534aa7: mov rcx, rdi
    rcx = v5239;

    // 0x141534aae: mov r15, rdi
    r15 = v5239;

    // 0x141534ad2: mov r11, rbx
    r11 = v4629;

    // 0x141534aec: mov rdi, r8
    rdi = v5141;

    // 0x141534aef: xor rdi, rdx
    rdi = v5326;

    // 0x141534af6: mov rcx, rdi
    rcx = v5337;

    // 0x141534afd: mov r15, rdi
    r15 = v5337;

    // 0x141534b11: mov r8, r11
    r8 = v5377;

    // 0x141534b29: mov rdx, rcx
    rdx = v5410;

    // 0x141534b36: mov rdi, r12
    rdi = v5091;

    // 0x141534b39: xor rdi, rax
    rdi = v5414;

    // 0x141534b40: mov rcx, rdi
    rcx = v5425;

    // 0x141534b47: mov rsi, rdi
    rsi = v5425;

    // 0x141534b6c: mov rdi, r12
    rdi = v5091;

    // 0x141534b6f: xor rdi, rax
    rdi = v5485;

    // 0x141534b76: mov rcx, rdi
    rcx = v5496;

    // 0x141534b7d: mov r11, rdi
    r11 = v5496;

    // 0x141534b9b: mov rdi, r12
    rdi = v5091;

    // 0x141534b9e: xor rdi, rax
    rdi = v5543;

    // 0x141534ba5: mov rcx, rdi
    rcx = v5554;

    // 0x141534bac: mov r15, rdi
    r15 = v5554;

    // 0x141534bda: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4457;

    // 0x141534be4: mov rbx, r14
    rbx = v4640;

    // 0x141534bf1: mov rdi, r12
    rdi = v5091;

    // 0x141534bfb: mov rax, qword ptr [rbp - 0x18]
    rax = v4328;

    // 0x141534c11: xor rdi, rax
    rdi = v5665;

    // 0x141534c18: mov rcx, rdi
    rcx = v5674;

    // 0x141534c1f: mov r13, rdi
    r13 = v5674;

    // 0x141534c33: mov r8, qword ptr [rbp - 0x88]
    r8 = v4355;

    // 0x141534c3a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4134;

    // 0x141534c71: mov rax, qword ptr [rbp - 0x68]
    rax = v4374;

    // 0x141534c81: or rcx, rax
    rcx = v5783;

    // 0x141534c8b: mov r13, qword ptr [rbp - 0x30]
    r13 = v5456;

    // 0x141534c8f: or rcx, r13
    rcx = v5796;

    // 0x141534c92: mov rdi, rcx
    rdi = v5816;

    // 0x141534c9c: mov rax, qword ptr [rbp - 0x100]
    rax = v3058;

    // 0x141534ca3: mov rcx, rax
    rcx = v5836;

    // 0x141534ca6: mov r8, qword ptr [rbp - 0x60]
    r8 = v5071;

    // 0x141534caa: imul rcx, r8
    rcx = t44;

    // 0x141534cbf: imul r11, rcx
    r11 = t45;

    // 0x141534cc3: mov rcx, r11
    rcx = v5859;

    // 0x141534cc6: sub rcx, rax
    rcx = t46;

    // 0x141534cc9: mov rax, qword ptr [rbp - 0x138]
    rax = v3006;

    // 0x141534cd0: add rax, rcx
    rax = t47;

    // 0x141534cd3: mov r15, qword ptr [rbp - 0x58]
    r15 = v5299;

    // 0x141534cd7: imul rax, r15
    rax = v5875;

    // 0x141534ce2: sub r11, rax
    r11 = t48;

    // 0x141534ce9: imul rdi, r11
    rdi = v5900;

    // 0x141534cf4: sub rcx, rax
    rcx = t49;

    // 0x141534cf7: sub rcx, rdi
    rcx = t50;

    // 0x141534cfa: mov rax, qword ptr [rbp - 0x70]
    rax = v4389;

    // 0x141534cfe: add rcx, qword ptr [rax + r12]
    rcx = v5942;

    // 0x141534d10: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4742;

    // 0x141534d25: mov rdi, qword ptr [rbp - 8]
    rdi = v2888;

    // 0x141534d39: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4427;

    // 0x141534d3d: or rdi, qword ptr [rbp - 0x10]
    rdi = v3700;

    // 0x141534d41: imul rdi, rcx
    rdi = v6007;

    // 0x141534d59: mov r12, rcx
    r12 = v6038;

    // 0x141534d63: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2980;

    // 0x141534d6a: mov rax, r14
    rax = v6059;

    // 0x141534d7b: mov r11, qword ptr [rbp - 0x28]
    r11 = v2818;

    // 0x141534d7f: xor r11, r9
    r11 = t51;

    // 0x141534d82: imul r11, r9
    r11 = t52;

    // 0x141534d86: mov rcx, r11
    rcx = v6081;

    // 0x141534d89: shr rcx, 0x3c
    rcx = t53;

    // 0x141534d8d: mov rbx, r11
    rbx = v6081;

    // 0x141534d90: shr rbx, 0x20
    rbx = t54;

    // 0x141534d94: shr rbx, cl
    rbx = t55;

    // 0x141534d9b: xor rbx, r11
    rbx = t56;

    // 0x141534d9e: imul rbx, r9
    rbx = t57;

    // 0x141534da2: xor rbx, qword ptr [rbp - 0xe8]
    rbx = t58;

    // 0x141534dba: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5141;

    // 0x141534dc1: xor rdi, rax
    rdi = v6146;

    // 0x141534dc8: mov rcx, rdi
    rcx = v6157;

    // 0x141534dcf: mov r9, rdi
    r9 = v6157;

    // 0x141534dd6: shr r9, cl
    r9 = v6172;

    // 0x141534ded: add rax, rbx
    rax = t59;

    // 0x141534df0: imul rax, r8
    rax = t60;

    // 0x141534dfe: sub rcx, rax
    rcx = t61;

    // 0x141534e01: imul rcx, r15
    rcx = v6220;

    // 0x141534e05: add rcx, rax
    rcx = t62;

    // 0x141534e08: sub r9, rcx
    r9 = t63;

    // 0x141534e15: add r10, r9
    r10 = t64;

    // 0x141534e1c: add r10, rcx
    r10 = v6232;

    // 0x141534e29: mov rdi, r14
    rdi = v6059;

    // 0x141534e2c: xor rdi, rax
    rdi = v6270;

    // 0x141534e33: mov rcx, rdi
    rcx = v6281;

    // 0x141534e3a: mov r8, rdi
    r8 = v6281;

    // 0x141534e55: mov r11, r10
    r11 = v6262;

    // 0x141534e58: neg r11
    r11 = t65;

    // 0x141534e65: sub r12, r10
    r12 = t66;

    // 0x141534e68: imul r12, qword ptr [rbp - 0x68]
    r12 = v6351;

    // 0x141534e6d: mov rcx, r11
    rcx = v6341;

    // 0x141534e70: sub rcx, r12
    rcx = t67;

    // 0x141534e87: add r13, rcx
    r13 = t68;

    // 0x141534e8f: add r12, r13
    r12 = v6359;

    // 0x141534e92: sub r11, r12
    r11 = t69;

    // 0x141534e9f: mov rbx, rdx
    rbx = v5781;

    // 0x141534ea2: xor rbx, r9
    rbx = v6422;

    // 0x141534ea9: mov rcx, rbx
    rcx = v6433;

    // 0x141534eb0: mov r15, rbx
    r15 = v6433;

    // 0x141534ec4: add rcx, r11
    rcx = t70;

    // 0x141534ec7: mov rsi, rcx
    rsi = v6464;

    // 0x141534edb: mov r11, rdx
    r11 = v5781;

    // 0x141534ede: xor r11, r9
    r11 = v6485;

    // 0x141534ee5: mov rcx, r11
    rcx = v6496;

    // 0x141534eec: mov rbx, r11
    rbx = v6496;

    // 0x141534f17: mov r14, rdx
    r14 = v5781;

    // 0x141534f1a: mov rdi, rdx
    rdi = v5781;

    // 0x141534f21: xor r14, r9
    r14 = v6552;

    // 0x141534f28: mov rcx, r14
    rcx = v6576;

    // 0x141534f2f: mov r15, r14
    r15 = v6576;

    // 0x141534f50: mov rax, qword ptr [rbp - 0x120]
    rax = v4640;

    // 0x141534f5a: mov r14, qword ptr [rbp - 0x10]
    r14 = v3700;

    // 0x141534f69: imul rsi, rdx
    rsi = v6472;

    // 0x141534f8a: mov r11, rdi
    r11 = v6556;

    // 0x141534f8d: xor r11, r9
    r11 = v6693;

    // 0x141534f94: mov rcx, r11
    rcx = v6704;

    // 0x141534f9b: mov r14, r11
    r14 = v6704;

    // 0x141534fd2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141534fd6: sub rsi, r14
    rsi = t71;

    // 0x141534fe3: add rsi, r11
    rsi = t72;

    // 0x141534fe6: mov rcx, rsi
    rcx = v6802;

    // 0x141534fe9: imul rcx, qword ptr [rbp - 0x60]
    rcx = t73;

    // 0x141534fee: add r14, rcx
    r14 = t74;

    // 0x141534ff1: sub r11, r14
    r11 = t75;

    // 0x141534ff4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2908;

    // 0x141534ffb: lea r15, [r11 + rdx]
    r15 = t76;

    // 0x141534fff: imul r15, qword ptr [rbp - 0x58]
    r15 = v6834;

    // 0x141535004: add rcx, r15
    rcx = t77;

    // 0x141535007: sub rsi, rcx
    rsi = t78;

    // 0x14153500a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5816;

    // 0x141535011: imul r8, rsi
    r8 = v6848;

    // 0x141535015: sub r11, r15
    r11 = t79;

    // 0x141535018: sub r11, r8
    r11 = t80;

    // 0x14153501b: mov rax, qword ptr [rbp - 0x40]
    rax = v5781;

    // 0x14153501f: add r11, rax
    r11 = v6870;

    // 0x14153502c: xor rax, rdi
    rax = v6888;

    // 0x141535033: mov rcx, rax
    rcx = v6897;

    // 0x14153503a: mov r9, rax
    r9 = v6897;

    // 0x141535048: mov rdx, qword ptr [rbp - 8]
    rdx = v6768;

    // 0x14153505c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6365;

    // 0x141535063: sub rcx, r13
    rcx = v6966;

    // 0x141535066: mov rax, qword ptr [rbp - 0x150]
    rax = v6658;

    // 0x14153506d: sub rcx, rax
    rcx = t81;

    // 0x141535070: mov rdi, rcx
    rdi = v6978;

    // 0x141535080: add rcx, rdi
    rcx = t82;

    // 0x141535083: add r10, qword ptr [rbp - 0x90]
    r10 = t83;

    // 0x14153508a: add r10, r12
    r10 = t84;

    // 0x14153508d: add r10, rax
    r10 = t85;

    // 0x141535094: add r10, rcx
    r10 = v7022;

    // 0x141535097: add r15, r14
    r15 = t86;

    // 0x14153509a: sub rsi, r8
    rsi = t87;

    // 0x14153509d: add r15, r8
    r15 = t88;

    // 0x1415350a0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6645;

    // 0x1415350a4: imul r11, rbx
    r11 = v6880;

    // 0x1415350a8: sub rsi, r11
    rsi = t89;

    // 0x1415350ab: add r15, r11
    r15 = t90;

    // 0x1415350b8: add rcx, r15
    rcx = t91;

    // 0x1415350bf: mov rdi, rdx
    rdi = v6930;

    // 0x1415350c6: add rcx, rsi
    rcx = v7090;

    // 0x1415350d3: lea rdx, [rax + r10]
    rdx = t92;

    // 0x1415350d7: add rdx, 0x599bf
    rdx = t93;

    // 0x1415350e5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2673;

    // 0x1415350f3: mov rax, qword ptr [rbp - 0xd0]
    rax = v4981;

    // 0x1415350fa: or rax, qword ptr [rbp - 0xc0]
    rax = t94;

    // 0x141535101: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5012;

    // 0x141535108: or r9, rax
    r9 = t95;

    // 0x14153510b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5299;

    // 0x14153510f: or r9, r15
    r9 = t96;

    // 0x141535112: or r9, qword ptr [rbp - 0xb8]
    r9 = t97;

    // 0x141535127: mov r8, qword ptr [rbp - 0x28]
    r8 = v2818;

    // 0x14153512b: imul rsi, r8
    rsi = t98;

    // 0x14153512f: mov r11, qword ptr [rbp - 0x30]
    r11 = v5456;

    // 0x141535133: or r9, r11
    r9 = v7197;

    // 0x141535136: imul r9, r8
    r9 = t99;

    // 0x141535144: mov rax, r9
    rax = v7223;

    // 0x141535147: imul rax, rcx
    rax = t100;

    // 0x14153514b: add rax, rsi
    rax = t101;

    // 0x14153514e: imul r9, rdx
    r9 = t102;

    // 0x14153515c: mov r14, qword ptr [rbp - 0x120]
    r14 = v4640;

    // 0x14153516a: imul rsi, r8
    rsi = t103;

    // 0x141535175: add rdx, rsi
    rdx = t104;

    // 0x141535182: add rsi, rdx
    rsi = t105;

    // 0x141535185: mov rdx, r8
    rdx = v7208;

    // 0x141535188: imul rdx, rcx
    rdx = t106;

    // 0x14153518c: add rsi, r9
    rsi = t107;

    // 0x14153518f: add rdx, r9
    rdx = t108;

    // 0x141535192: imul rsi, rbx
    rsi = v7296;

    // 0x141535196: add rax, rsi
    rax = t109;

    // 0x141535199: sub rdx, rsi
    rdx = t110;

    // 0x1415351a0: add rdx, rax
    rdx = v7316;

    // 0x1415351b4: mov rax, qword ptr [rbp - 0x48]
    rax = v2831;

    // 0x1415351cc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4188;

    // 0x1415351f2: mov rax, qword ptr [rbp - 0xa8]
    rax = v3628;

    // 0x1415351fc: mov r12, qword ptr [rbp - 0x108]
    r12 = v2941;

    // 0x141535203: add rax, r12
    rax = t111;

    // 0x141535217: lea rcx, [rax + rsi]
    rcx = t112;

    // 0x14153521b: mov rax, qword ptr [rbp - 0x60]
    rax = v5071;

    // 0x14153521f: imul rcx, rax
    rcx = t113;

    // 0x141535239: add rsi, rdx
    rsi = v7399;

    // 0x14153523c: imul rsi, rax
    rsi = t114;

    // 0x141535244: mov rdx, rax
    rdx = v7473;

    // 0x141535251: imul rax, rdx
    rax = t115;

    // 0x141535266: imul r13, rdx
    r13 = t116;

    // 0x14153526a: mov r10, qword ptr [rbp - 0x68]
    r10 = v5783;

    // 0x14153526e: or rdx, r10
    rdx = t117;

    // 0x141535271: or rdx, r15
    rdx = t118;

    // 0x141535274: mov r8, qword ptr [rbp - 0x80]
    r8 = v5761;

    // 0x141535278: or rdx, r8
    rdx = v7553;

    // 0x14153527b: mov rax, r11
    rax = v7214;

    // 0x14153527e: or rdx, r11
    rdx = v7562;

    // 0x141535281: or rax, r15
    rax = v7188;

    // 0x141535284: mov r11, rax
    r11 = v7578;

    // 0x141535291: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x14153529b: imul rdi, r10
    rdi = v7591;

    // 0x1415352d6: sub rax, rcx
    rax = v7635;

    // 0x1415352f4: add rax, r13
    rax = t119;

    // 0x1415352f7: imul rax, r11
    rax = v7704;

    // 0x1415352fb: mov rbx, r11
    rbx = v7585;

    // 0x141535305: sub r13, rax
    r13 = t120;

    // 0x141535312: add rax, r13
    rax = t121;

    // 0x141535315: imul rax, r10
    rax = v7739;

    // 0x141535320: sub r13, rax
    r13 = t122;

    // 0x14153532d: lea rsi, [rax + r13]
    rsi = t123;

    // 0x141535335: mov r10, r8
    r10 = v7560;

    // 0x14153533f: sub r13, rsi
    r13 = v7762;

    // 0x14153534c: add rsi, r13
    rsi = t124;

    // 0x14153534f: mov r8, qword ptr [rbp - 0x20]
    r8 = v6645;

    // 0x141535353: imul rsi, r8
    rsi = v7801;

    // 0x14153535e: sub r13, rsi
    r13 = t125;

    // 0x141535361: add r13, rax
    r13 = t126;

    // 0x14153536f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3670;

    // 0x141535376: or rsi, rax
    rsi = v7848;

    // 0x141535379: mov r11, qword ptr [rbp - 8]
    r11 = v6930;

    // 0x14153537d: or rsi, r11
    rsi = v7864;

    // 0x141535387: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5952;

    // 0x14153538b: imul rdi, r8
    rdi = v7884;

    // 0x141535393: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5900;

    // 0x14153539e: sub rsi, rdi
    rsi = t127;

    // 0x1415353b5: or r11, r8
    r11 = v7809;

    // 0x1415353b8: or rdx, r11
    rdx = t128;

    // 0x1415353bb: imul rdx, qword ptr [rbp - 0x48]
    rdx = t129;

    // 0x1415353cd: add rdi, rdx
    rdi = t130;

    // 0x1415353d0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x1415353e8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2908;

    // 0x1415353ef: sub rdi, rcx
    rdi = t131;

    // 0x1415353fc: add rdx, rdi
    rdx = t132;

    // 0x1415353ff: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4427;

    // 0x141535403: or rdi, rax
    rdi = v7848;

    // 0x141535413: or rdi, r10
    rdi = v7778;

    // 0x141535416: or rdi, r11
    rdi = v7953;

    // 0x14153541d: imul rdx, rdi
    rdx = v8023;

    // 0x141535421: add rax, rdx
    rax = t133;

    // 0x141535428: mov r9, r12
    r9 = v7448;

    // 0x14153542b: mov r15, r12
    r15 = v7448;

    // 0x14153542e: shr r15, 2
    r15 = t134;

    // 0x14153543f: imul r15d, eax
    r15 = t135;

    // 0x141535443: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6038;

    // 0x14153545e: mov rdx, r14
    rdx = v7249;

    // 0x141535471: mov rax, rcx
    rax = v8140;

    // 0x141535474: xor rax, r15
    rax = t136;

    // 0x141535481: imul rcx, rax
    rcx = t137;

    // 0x14153548f: imul rsi, r12
    rsi = t138;

    // 0x14153549d: sub rdi, qword ptr [rbp - 0x10]
    rdi = t139;

    // 0x1415354a1: mov r12, rdi
    r12 = v8195;

    // 0x1415354a4: sub r12, qword ptr [rbp - 0x110]
    r12 = t140;

    // 0x1415354ab: sub r12, qword ptr [rbp - 0x50]
    r12 = t141;

    // 0x1415354af: add rsi, r12
    rsi = t142;

    // 0x1415354b2: mov r8, rbx
    r8 = v7716;

    // 0x1415354b9: imul rsi, rbx
    rsi = v8221;

    // 0x1415354bd: sub r12, rsi
    r12 = t143;

    // 0x1415354c0: add r12, rcx
    r12 = t144;

    // 0x1415354cd: mov rcx, rdx
    rcx = v8153;

    // 0x14153551a: mov rax, qword ptr [rbp - 0x78]
    rax = v7399;

    // 0x14153551e: sub rax, qword ptr [rbp - 0x28]
    rax = t145;

    // 0x141535528: shr r9, cl
    r9 = t146;

    // 0x14153552b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5141;

    // 0x141535532: add rcx, rax
    rcx = v8355;

    // 0x14153553f: imul rdx, r9
    rdx = t147;

    // 0x141535543: add rdx, rax
    rdx = t148;

    // 0x141535546: add r9, rax
    r9 = t149;

    // 0x141535549: add rax, qword ptr [rbp - 0xa0]
    rax = v8355;

    // 0x141535550: imul rcx, r8
    rcx = v8387;

    // 0x141535554: sub rdx, rcx
    rdx = t150;

    // 0x141535557: mov r8, qword ptr [rbp - 0x68]
    r8 = v5783;

    // 0x14153555b: imul rdx, r8
    rdx = v8429;

    // 0x14153555f: sub r9, rcx
    r9 = t151;

    // 0x141535562: sub r9, rdx
    r9 = t152;

    // 0x141535570: sub rax, rcx
    rax = t153;

    // 0x141535573: sub rax, rdx
    rax = t154;

    // 0x141535576: sub rax, r9
    rax = v8482;

    // 0x141535579: imul rax, r11
    rax = v8490;

    // 0x141535581: mov r9, r11
    r9 = v7953;

    // 0x141535584: or r9, r10
    r9 = v8513;

    // 0x141535587: add rdi, qword ptr [rbp - 0xa8]
    rdi = t155;

    // 0x14153558e: mov rax, qword ptr [rbp - 0x50]
    rax = v7420;

    // 0x141535599: add rax, qword ptr [rbp - 0x10]
    rax = t156;

    // 0x14153559d: sub rdi, rsi
    rdi = t157;

    // 0x1415355a0: add rax, rsi
    rax = t158;

    // 0x1415355a3: imul r12, r8
    r12 = v8254;

    // 0x1415355a7: sub rdi, r12
    rdi = t159;

    // 0x1415355aa: add rax, r12
    rax = t160;

    // 0x1415355ad: mov rsi, rax
    rsi = v8576;

    // 0x1415355ba: add rax, rsi
    rax = t161;

    // 0x1415355bd: imul rdi, r9
    rdi = v8568;

    // 0x1415355c1: add rax, rdi
    rax = t162;

    // 0x1415355c4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x1415355d2: mov r12, qword ptr [rbp - 0x188]
    r12 = v2967;

    // 0x1415355d9: sub r12, rbx
    r12 = t163;

    // 0x1415355e6: add rax, r12
    rax = t164;

    // 0x1415355e9: mov rdi, qword ptr [rbp - 0x118]
    rdi = v7866;

    // 0x141535601: add rax, rdi
    rax = v8649;

    // 0x14153560b: mov rax, qword ptr [rbp - 0x28]
    rax = v7504;

    // 0x14153560f: add rax, qword ptr [rbp - 0x168]
    rax = t165;

    // 0x141535616: add rax, rcx
    rax = t166;

    // 0x141535619: add rax, rdx
    rax = t167;

    // 0x14153561c: add rax, qword ptr [rbp - 0x108]
    rax = v8694;

    // 0x141535623: add rax, qword ptr [rbp - 0x78]
    rax = t168;

    // 0x14153562e: mov r12, rsi
    r12 = v8608;

    // 0x14153563f: mov r10, qword ptr [rbp - 0x30]
    r10 = v7716;

    // 0x141535643: mov rcx, r10
    rcx = v8737;

    // 0x141535646: mov r11, qword ptr [rbp - 0x178]
    r11 = v2993;

    // 0x14153564d: imul rcx, r11
    rcx = v8741;

    // 0x14153565b: imul rdx, rcx
    rdx = t169;

    // 0x141535669: imul rdi, rcx
    rdi = t170;

    // 0x14153566d: add rdx, r11
    rdx = t171;

    // 0x141535670: mov rcx, rdi
    rcx = v8755;

    // 0x141535673: sub rcx, r11
    rcx = t172;

    // 0x141535676: add rcx, rax
    rcx = t173;

    // 0x141535679: mov rsi, r8
    rsi = v8437;

    // 0x14153567c: imul rcx, r8
    rcx = v8777;

    // 0x141535680: add rdx, rcx
    rdx = t174;

    // 0x141535683: sub rdi, rcx
    rdi = t175;

    // 0x141535686: imul rdi, r9
    rdi = v8799;

    // 0x14153568a: add rdi, rdx
    rdi = t176;

    // 0x141535695: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3006;

    // 0x14153569c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8275;

    // 0x1415356a0: sub rcx, rdx
    rcx = t177;

    // 0x1415356ad: add rax, rcx
    rax = t178;

    // 0x1415356bd: mov r8, qword ptr [rbp - 0x38]
    r8 = v8057;

    // 0x1415356c1: imul rax, r8
    rax = v8844;

    // 0x1415356c5: add rcx, rax
    rcx = t179;

    // 0x1415356de: xor rax, r15
    rax = t180;

    // 0x1415356eb: imul rcx, rax
    rcx = t181;

    // 0x1415356ef: mov rax, r10
    rax = v8737;

    // 0x1415356f2: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3019;

    // 0x1415356f9: imul rax, rdi
    rax = v8912;

    // 0x141535707: imul rdx, rax
    rdx = t182;

    // 0x14153570b: add rdx, rdi
    rdx = t183;

    // 0x14153570e: sub rcx, rdi
    rcx = t184;

    // 0x14153571b: imul rdi, rax
    rdi = t185;

    // 0x14153571f: add rcx, rdi
    rcx = t186;

    // 0x141535722: imul rcx, rsi
    rcx = v8946;

    // 0x141535726: add rdx, rcx
    rdx = t187;

    // 0x141535729: sub rdi, rcx
    rdi = t188;

    // 0x14153572c: imul rdi, r9
    rdi = v8966;

    // 0x141535730: add rdi, rdx
    rdi = t189;

    // 0x14153573b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3032;

    // 0x141535742: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8315;

    // 0x141535749: sub rcx, rdx
    rcx = t190;

    // 0x141535756: add rax, rcx
    rax = t191;

    // 0x141535766: imul rax, r8
    rax = v9011;

    // 0x14153576a: add rcx, rax
    rcx = t192;

    // 0x141535775: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3045;

    // 0x14153577c: mov rsi, qword ptr [rbp - 8]
    rsi = v8335;

    // 0x141535780: sub rcx, rsi
    rcx = t193;

    // 0x14153578d: add rax, rcx
    rax = t194;

    // 0x141535790: imul rax, r8
    rax = v9066;

    // 0x1415357a1: add rcx, rax
    rcx = t195;

    // 0x1415357b6: imul rax, qword ptr [rbp - 0xf0]
    rax = t196;

    // 0x1415357be: add rax, qword ptr [rbp - 0x100]
    rax = t197;

    // 0x1415357c5: add rax, qword ptr [rbp - 0x160]
    rax = t198;

    // 0x1415357cc: add rax, qword ptr [rbp - 0x88]
    rax = t199;

    // 0x1415357d3: add rax, qword ptr [rbp - 0x70]
    rax = t200;

    // 0x1415357d7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7919;

    // 0x1415357db: add rcx, rax
    rcx = v9137;

    // 0x1415357e6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7661;

    // 0x1415357ed: add rcx, qword ptr [rbp - 0x58]
    rcx = v7599;

    // 0x1415357fe: add rax, qword ptr [rbp - 0x40]
    rax = v9178;

    // 0x14153580a: mov rax, qword ptr [rbp - 0x60]
    rax = v7616;

    // 0x14153580e: add rax, qword ptr [rbp - 0xe8]
    rax = t201;

    // 0x14153581d: mov rax, qword ptr [rbp - 0xb8]
    rax = v7523;

    // 0x141535824: add rax, qword ptr [rbp - 0xb0]
    rax = t202;

    // 0x14153582b: add rax, qword ptr [rbp - 0x90]
    rax = t203;

    // 0x141535832: add rax, qword ptr [rbp - 0xd0]
    rax = t204;

    // 0x141535839: add rax, qword ptr [rbp - 0xc8]
    rax = v9244;

    // 0x141535840: add rax, qword ptr [rbp - 0xc0]
    rax = t205;

    // 0x141535847: add rax, r13
    rax = v9260;

    // 0x14153584a: mov rcx, rax
    rcx = v9268;

    // 0x141535857: add rax, rcx
    rax = t206;

    // 0x14153585a: add rax, qword ptr [rbp - 0xe0]
    rax = t207;

    // 0x141535868: pop rbp
    rbp = v2057;

    // 0x140419061: mov rsp, r12
    rsp = v8729;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7115;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7336;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7981;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8079;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8600;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8657;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8710;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8811;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8868;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8978;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9033;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9088;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v9352;

    // 0x1401c07ec: mov rsi, r8
    rsi = v9328;

    // 0x1401c07f4: mov r15, rcx
    r15 = v9322;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3798;

    // 0x1401c0824: mov r8, rbx
    r8 = v9523;

    // 0x1401c0827: imul r8, rdx
    r8 = t208;

    // 0x1401c082b: mov r13, r8
    r13 = v9533;

    // 0x1401c082e: shr r13, 0x20
    r13 = t209;

    // 0x1401c0832: mov rcx, r8
    rcx = v9533;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t210;

    // 0x1401c0839: shr r13, cl
    r13 = t211;

    // 0x1401c083c: xor r13, r8
    r13 = t212;

    // 0x1401c083f: imul r13, rdx
    r13 = t213;

    // 0x1401c0843: xor r13, rbx
    r13 = t214;

    // 0x1401c0850: imul rcx, r13
    rcx = t215;

    // 0x1401c085e: xor r14, rcx
    r14 = t216;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c086f: imul rax, r13
    rax = t217;

    // 0x1401c087a: neg rax
    rax = t218;

    // 0x1401c088b: imul rax, r13
    rax = t219;

    // 0x1401c0896: neg rax
    rax = t220;

    // 0x1401c08a7: imul rax, r13
    rax = t221;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t222;

    // 0x1401c08b8: xor rbp, rax
    rbp = t223;

    // 0x1401c08bb: mov r9, rcx
    r9 = v9615;

    // 0x1401c08c5: imul r12, r13
    r12 = t224;

    // 0x1401c08d0: sub rax, r12
    rax = t225;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9650;

    // 0x14014ff78: mov rsi, r8
    rsi = v9687;

    // 0x14014ff7b: mov rax, rcx
    rax = v9666;

    // 0x14014ff88: mov r10, rsi
    r10 = v9757;

    // 0x14014ff8b: imul r10, r8
    r10 = t226;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9765;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t227;

    // 0x14014ff96: mov rcx, r10
    rcx = v9765;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t228;

    // 0x14014ff9d: shr rbx, cl
    rbx = t229;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9633;

    // 0x14014ffa3: xor rbx, r10
    rbx = t230;

    // 0x14014ffa6: imul rbx, r8
    rbx = t231;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t232;

    // 0x14014ffb1: or rax, r9
    rax = v9659;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t233;

    // 0x14014ffc9: neg rcx
    rcx = t234;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t235;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t236;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t237;

    // 0x14014fff8: imul rdx, rbx
    rdx = t238;

    // 0x140150003: sub r9, rdx
    r9 = t239;

    // 0x140150006: mov rdx, rax
    rdx = v9821;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v9884;

    // 0x140097d94: mov rax, rcx
    rax = v9861;

    // 0x140097da1: mov r10, rcx
    r10 = v9861;

    // 0x140097da4: imul r10, rdx
    r10 = t240;

    // 0x140097da8: mov rsi, r10
    rsi = v9942;

    // 0x140097dab: shr rsi, 0x20
    rsi = t241;

    // 0x140097daf: mov rcx, r10
    rcx = v9942;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t242;

    // 0x140097db6: shr rsi, cl
    rsi = t243;

    // 0x140097db9: xor rsi, r10
    rsi = t244;

    // 0x140097dbc: imul rsi, rdx
    rsi = t245;

    // 0x140097dc0: xor rsi, rax
    rsi = t246;

    // 0x140097dcd: imul rax, rsi
    rax = t247;

    // 0x140097ddb: xor rcx, rax
    rcx = t248;

    // 0x140097de8: imul rax, rsi
    rax = t249;

    // 0x140097df6: xor r11, rax
    r11 = t250;

    // 0x140097e03: imul rax, rsi
    rax = t251;

    // 0x140097e11: xor rsi, rax
    rsi = t252;

    // 0x140097e14: mov r10, rcx
    r10 = v9997;

    // 0x140097e1c: mov rax, r10
    rax = v10034;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044a5eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429785df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429785f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141534211: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141534220: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14153422c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t337;
    *(uint8_t*)0x7fff001fede6 = t338;
    *(uint8_t*)0x7fff001fede5 = t339;
    *(uint8_t*)0x7fff001fede4 = t340;
    *(uint8_t*)0x7fff001fede3 = t341;
    *(uint8_t*)0x7fff001fede2 = t342;
    *(uint8_t*)0x7fff001fede1 = t343;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141534235: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14153423e: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x14153426b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb1d4018db8f9b97a;

    // 0x141534297: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t351;
    *(uint8_t*)0x7fff001fed9e = t352;
    *(uint8_t*)0x7fff001fed9d = t353;
    *(uint8_t*)0x7fff001fed9c = t354;
    *(uint8_t*)0x7fff001fed9b = t355;
    *(uint8_t*)0x7fff001fed9a = t356;
    *(uint8_t*)0x7fff001fed99 = t357;
    *(uint64_t*)0x7fff001fed98 = v2908;

    // 0x1415342b0: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v2941;

    // 0x1415342bf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2954;

    // 0x1415342ce: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t365;
    *(uint8_t*)0x7fff001fecae = t366;
    *(uint8_t*)0x7fff001fecad = t367;
    *(uint8_t*)0x7fff001fecac = t368;
    *(uint8_t*)0x7fff001fecab = t369;
    *(uint8_t*)0x7fff001fecaa = t370;
    *(uint8_t*)0x7fff001feca9 = t371;
    *(uint64_t*)0x7fff001feca8 = v2967;

    // 0x1415342dd: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2980;

    // 0x1415342ec: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t372;
    *(uint8_t*)0x7fff001fecbe = t373;
    *(uint8_t*)0x7fff001fecbd = t374;
    *(uint8_t*)0x7fff001fecbc = t375;
    *(uint8_t*)0x7fff001fecbb = t376;
    *(uint8_t*)0x7fff001fecba = t377;
    *(uint8_t*)0x7fff001fecb9 = t378;
    *(uint64_t*)0x7fff001fecb8 = v2993;

    // 0x1415342fb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t379;
    *(uint8_t*)0x7fff001fecfe = t380;
    *(uint8_t*)0x7fff001fecfd = t381;
    *(uint8_t*)0x7fff001fecfc = t382;
    *(uint8_t*)0x7fff001fecfb = t383;
    *(uint8_t*)0x7fff001fecfa = t384;
    *(uint8_t*)0x7fff001fecf9 = t385;
    *(uint64_t*)0x7fff001fecf8 = v3006;

    // 0x14153430a: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t386;
    *(uint8_t*)0x7fff001fecc6 = t387;
    *(uint8_t*)0x7fff001fecc5 = t388;
    *(uint8_t*)0x7fff001fecc4 = t389;
    *(uint8_t*)0x7fff001fecc3 = t390;
    *(uint8_t*)0x7fff001fecc2 = t391;
    *(uint8_t*)0x7fff001fecc1 = t392;
    *(uint64_t*)0x7fff001fecc0 = v3019;

    // 0x141534319: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v3032;

    // 0x141534328: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t400;
    *(uint8_t*)0x7fff001fecb6 = t401;
    *(uint8_t*)0x7fff001fecb5 = t402;
    *(uint8_t*)0x7fff001fecb4 = t403;
    *(uint8_t*)0x7fff001fecb3 = t404;
    *(uint8_t*)0x7fff001fecb2 = t405;
    *(uint8_t*)0x7fff001fecb1 = t406;
    *(uint64_t*)0x7fff001fecb0 = v3045;

    // 0x141534337: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t407;
    *(uint8_t*)0x7fff001fed36 = t408;
    *(uint8_t*)0x7fff001fed35 = t409;
    *(uint8_t*)0x7fff001fed34 = t410;
    *(uint8_t*)0x7fff001fed33 = t411;
    *(uint8_t*)0x7fff001fed32 = t412;
    *(uint8_t*)0x7fff001fed31 = t413;
    *(uint64_t*)0x7fff001fed30 = v3058;

    // 0x141534348: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t379;
    *(uint8_t*)0x7fff001fecf6 = t380;
    *(uint8_t*)0x7fff001fecf5 = t381;
    *(uint8_t*)0x7fff001fecf4 = t382;
    *(uint8_t*)0x7fff001fecf3 = t383;
    *(uint8_t*)0x7fff001fecf2 = t384;
    *(uint8_t*)0x7fff001fecf1 = t385;
    *(uint64_t*)0x7fff001fecf0 = v3006;

    // 0x141534380: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecf7 = t351;
    *(uint8_t*)0x7fff001fecf6 = t352;
    *(uint8_t*)0x7fff001fecf5 = t353;
    *(uint8_t*)0x7fff001fecf4 = t354;
    *(uint8_t*)0x7fff001fecf3 = t355;
    *(uint8_t*)0x7fff001fecf2 = t356;
    *(uint8_t*)0x7fff001fecf1 = t357;
    *(uint64_t*)0x7fff001fecf0 = v2908;

    // 0x1415343b8: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecf7 = t372;
    *(uint8_t*)0x7fff001fecf6 = t373;
    *(uint8_t*)0x7fff001fecf5 = t374;
    *(uint8_t*)0x7fff001fecf4 = t375;
    *(uint8_t*)0x7fff001fecf3 = t376;
    *(uint8_t*)0x7fff001fecf2 = t377;
    *(uint8_t*)0x7fff001fecf1 = t378;
    *(uint64_t*)0x7fff001fecf0 = v2993;

    // 0x1415343f0: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x141534428: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fecf7 = t358;
    *(uint8_t*)0x7fff001fecf6 = t359;
    *(uint8_t*)0x7fff001fecf5 = t360;
    *(uint8_t*)0x7fff001fecf4 = t361;
    *(uint8_t*)0x7fff001fecf3 = t362;
    *(uint8_t*)0x7fff001fecf2 = t363;
    *(uint8_t*)0x7fff001fecf1 = t364;
    *(uint64_t*)0x7fff001fecf0 = v2941;

    // 0x141534460: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecf7 = t400;
    *(uint8_t*)0x7fff001fecf6 = t401;
    *(uint8_t*)0x7fff001fecf5 = t402;
    *(uint8_t*)0x7fff001fecf4 = t403;
    *(uint8_t*)0x7fff001fecf3 = t404;
    *(uint8_t*)0x7fff001fecf2 = t405;
    *(uint8_t*)0x7fff001fecf1 = t406;
    *(uint64_t*)0x7fff001fecf0 = v3045;

    // 0x141534498: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fecf7 = t386;
    *(uint8_t*)0x7fff001fecf6 = t387;
    *(uint8_t*)0x7fff001fecf5 = t388;
    *(uint8_t*)0x7fff001fecf4 = t389;
    *(uint8_t*)0x7fff001fecf3 = t390;
    *(uint8_t*)0x7fff001fecf2 = t391;
    *(uint8_t*)0x7fff001fecf1 = t392;
    *(uint64_t*)0x7fff001fecf0 = v3019;

    // 0x1415344d7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t414;
    *(uint8_t*)0x7fff001fecf6 = t415;
    *(uint8_t*)0x7fff001fecf5 = t416;
    *(uint8_t*)0x7fff001fecf4 = t417;
    *(uint8_t*)0x7fff001fecf3 = t418;
    *(uint8_t*)0x7fff001fecf2 = t419;
    *(uint8_t*)0x7fff001fecf1 = t420;
    *(uint64_t*)0x7fff001fecf0 = v3507;

    // 0x141534516: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t421;
    *(uint8_t*)0x7fff001fecf6 = t422;
    *(uint8_t*)0x7fff001fecf5 = t423;
    *(uint8_t*)0x7fff001fecf4 = t424;
    *(uint8_t*)0x7fff001fecf3 = t425;
    *(uint8_t*)0x7fff001fecf2 = t426;
    *(uint8_t*)0x7fff001fecf1 = t427;
    *(uint64_t*)0x7fff001fecf0 = v3571;

    // 0x14153452d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2888;

    // 0x141534547: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3628;

    // 0x141534561: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x846f9e1fb8741f1;

    // 0x141534568: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3670;

    // 0x14153457c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x846f9e1fb8741f2;

    // 0x1415345e2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t428;
    *(uint8_t*)0x7fff001ff03e = t429;
    *(uint8_t*)0x7fff001ff03d = t430;
    *(uint8_t*)0x7fff001ff03c = t431;
    *(uint8_t*)0x7fff001ff03b = t432;
    *(uint8_t*)0x7fff001ff03a = t433;
    *(uint8_t*)0x7fff001ff039 = t434;
    *(uint64_t*)0x7fff001ff038 = v3798;

    // 0x14153460a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x14153462e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3890;

    // 0x1415346a7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4008;

    // 0x1415346dc: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14153470a: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v4134;

    // 0x141534721: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x14153473b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4188;

    // 0x1415347ae: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x31;
    *(uint8_t*)0x7fff001fecce = 0x95;
    *(uint8_t*)0x7fff001feccd = 0x73;
    *(uint8_t*)0x7fff001feccc = 0xba;
    *(uint8_t*)0x7fff001feccb = 0xf;
    *(uint8_t*)0x7fff001fecca = 0x8a;
    *(uint8_t*)0x7fff001fecc9 = 0xd4;
    *(uint64_t*)0x7fff001fecc8 = v4184;

    // 0x1415347c0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4328;

    // 0x1415347ce: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4355;

    // 0x1415347d9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4374;

    // 0x1415347e1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4389;

    // 0x1415347f9: cmp r13, r8
    *(bytes<0>*)<sym> = 0x4c651ed00554b7cd;

    // 0x141534800: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4427;

    // 0x141534810: cmp r13, r8
    *(bytes<0>*)<sym> = 0x4c651ed00554b7ce;

    // 0x141534819: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4457;

    // 0x14153481d: mov qword ptr [rbx + rax], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3969;

    // 0x141534862: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3700;

    // 0x14153490b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4742;

    // 0x14153499a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t435;
    *(uint8_t*)0x7fff001fed4e = t436;
    *(uint8_t*)0x7fff001fed4d = t437;
    *(uint8_t*)0x7fff001fed4c = t438;
    *(uint8_t*)0x7fff001fed4b = t439;
    *(uint8_t*)0x7fff001fed4a = t440;
    *(uint8_t*)0x7fff001fed49 = t441;
    *(uint64_t*)0x7fff001fed48 = v4768;

    // 0x1415349b8: cmp r13, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x1415349bf: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4981;

    // 0x1415349dd: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5012;

    // 0x1415349f7: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5041;

    // 0x141534a06: and esi, eax
    *(bytes<0>*)<sym> = t443;

    // 0x141534a08: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v5071;

    // 0x141534a99: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5141;

    // 0x141534ad8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5299;

    // 0x141534b23: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7117fce82e63caa8;

    // 0x141534b57: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5456;

    // 0x141534be7: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xef;
    *(uint8_t*)0x7fff001fed16 = 0x5b;
    *(uint8_t*)0x7fff001fed15 = 0xcf;
    *(uint8_t*)0x7fff001fed14 = 0x50;
    *(uint8_t*)0x7fff001fed13 = 0xf5;
    *(uint8_t*)0x7fff001fed12 = 0x7a;
    *(uint8_t*)0x7fff001fed11 = 0xcd;
    *(uint64_t*)0x7fff001fed10 = v4640;

    // 0x141534bff: mov dword ptr [rax + r12], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x141534c41: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v5705;

    // 0x141534c5c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf0eef824b0802dff;

    // 0x141534c6d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5761;

    // 0x141534c7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5783;

    // 0x141534c84: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5796;

    // 0x141534c95: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5816;

    // 0x141534cae: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t451;
    *(uint8_t*)0x7fff001fed46 = t452;
    *(uint8_t*)0x7fff001fed45 = t453;
    *(uint8_t*)0x7fff001fed44 = t454;
    *(uint8_t*)0x7fff001fed43 = t455;
    *(uint8_t*)0x7fff001fed42 = t456;
    *(uint8_t*)0x7fff001fed41 = t457;
    *(uint64_t*)0x7fff001fed40 = v5842;

    // 0x141534cdb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t458;
    *(uint8_t*)0x7fff001fecd6 = t459;
    *(uint8_t*)0x7fff001fecd5 = t460;
    *(uint8_t*)0x7fff001fecd4 = t461;
    *(uint8_t*)0x7fff001fecd3 = t462;
    *(uint8_t*)0x7fff001fecd2 = t463;
    *(uint8_t*)0x7fff001fecd1 = t464;
    *(uint64_t*)0x7fff001fecd0 = v5885;

    // 0x141534ce5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v5900;

    // 0x141534ced: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t472;
    *(uint8_t*)0x7fff001fedae = t473;
    *(uint8_t*)0x7fff001fedad = t474;
    *(uint8_t*)0x7fff001fedac = t475;
    *(uint8_t*)0x7fff001fedab = t476;
    *(uint8_t*)0x7fff001fedaa = t477;
    *(uint8_t*)0x7fff001feda9 = t478;
    *(uint64_t*)0x7fff001feda8 = v5919;

    // 0x141534d02: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t479;
    *(uint8_t*)0x7fff001fedc6 = t480;
    *(uint8_t*)0x7fff001fedc5 = t481;
    *(uint8_t*)0x7fff001fedc4 = t482;
    *(uint8_t*)0x7fff001fedc3 = t483;
    *(uint8_t*)0x7fff001fedc2 = t484;
    *(uint8_t*)0x7fff001fedc1 = t485;
    *(uint64_t*)0x7fff001fedc0 = v5952;

    // 0x141534d14: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5973;

    // 0x141534d5c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xfc;
    *(uint8_t*)0x7fff001fecde = 0x31;
    *(uint8_t*)0x7fff001fecdd = 0xc5;
    *(uint8_t*)0x7fff001fecdc = 0xf9;
    *(uint8_t*)0x7fff001fecdb = 0x71;
    *(uint8_t*)0x7fff001fecda = 0x1c;
    *(uint8_t*)0x7fff001fecd9 = 0xa0;
    *(uint64_t*)0x7fff001fecd8 = v6038;

    // 0x141534d97: mov dword ptr [rdi + r12], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141534da9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t486;
    *(uint8_t*)0x7fff001fed4e = t487;
    *(uint8_t*)0x7fff001fed4d = t488;
    *(uint8_t*)0x7fff001fed4c = t489;
    *(uint8_t*)0x7fff001fed4b = t490;
    *(uint8_t*)0x7fff001fed4a = t491;
    *(uint8_t*)0x7fff001fed49 = t492;
    *(uint64_t*)0x7fff001fed48 = v6128;

    // 0x141534e4e: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v6321;

    // 0x141534e73: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t493;
    *(uint8_t*)0x7fff001fecee = t494;
    *(uint8_t*)0x7fff001feced = t495;
    *(uint8_t*)0x7fff001fecec = t496;
    *(uint8_t*)0x7fff001feceb = t497;
    *(uint8_t*)0x7fff001fecea = t498;
    *(uint8_t*)0x7fff001fece9 = t499;
    *(uint64_t*)0x7fff001fece8 = v6365;

    // 0x141534f1d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5781;

    // 0x141534f65: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6645;

    // 0x141534f6d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t500;
    *(uint8_t*)0x7fff001fece6 = t501;
    *(uint8_t*)0x7fff001fece5 = t502;
    *(uint8_t*)0x7fff001fece4 = t503;
    *(uint8_t*)0x7fff001fece3 = t504;
    *(uint8_t*)0x7fff001fece2 = t505;
    *(uint8_t*)0x7fff001fece1 = t506;
    *(uint64_t*)0x7fff001fece0 = v6658;

    // 0x141534fbb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x66f6346f6b9f4dfe;

    // 0x141534fc1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6768;

    // 0x141535058: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6948;

    // 0x1415350c2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6930;

    // 0x1415350de: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t507;
    *(uint8_t*)0x7fff001fed56 = t508;
    *(uint8_t*)0x7fff001fed55 = t509;
    *(uint8_t*)0x7fff001fed54 = t510;
    *(uint8_t*)0x7fff001fed53 = t511;
    *(uint8_t*)0x7fff001fed52 = t512;
    *(uint8_t*)0x7fff001fed51 = t513;
    *(uint64_t*)0x7fff001fed50 = v7127;

    // 0x1415350ec: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v7127;

    // 0x1415350ef: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v7115;

    // 0x1415351a3: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v7336;

    // 0x1415351c8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7376;

    // 0x1415351dd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7399;

    // 0x1415351ee: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x6b;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0x71;
    *(uint8_t*)0x7fff001fede4 = 0xb3;
    *(uint8_t*)0x7fff001fede3 = 0xc3;
    *(uint8_t*)0x7fff001fede2 = 0xe2;
    *(uint8_t*)0x7fff001fede1 = 0xb9;
    *(uint64_t*)0x7fff001fede0 = v7420;

    // 0x141535206: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t528;
    *(uint8_t*)0x7fff001fed8e = t529;
    *(uint8_t*)0x7fff001fed8d = t530;
    *(uint8_t*)0x7fff001fed8c = t531;
    *(uint8_t*)0x7fff001fed8b = t532;
    *(uint8_t*)0x7fff001fed8a = t533;
    *(uint8_t*)0x7fff001fed89 = t534;
    *(uint64_t*)0x7fff001fed88 = v7450;

    // 0x141535223: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
    *(uint64_t*)0x7fff001fee20 = v7475;

    // 0x141535240: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t542;
    *(uint8_t*)0x7fff001fee0e = t543;
    *(uint8_t*)0x7fff001fee0d = t544;
    *(uint8_t*)0x7fff001fee0c = t545;
    *(uint8_t*)0x7fff001fee0b = t546;
    *(uint8_t*)0x7fff001fee0a = t547;
    *(uint8_t*)0x7fff001fee09 = t548;
    *(uint64_t*)0x7fff001fee08 = v7504;

    // 0x141535255: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t549;
    *(uint8_t*)0x7fff001fed7e = t550;
    *(uint8_t*)0x7fff001fed7d = t551;
    *(uint8_t*)0x7fff001fed7c = t552;
    *(uint8_t*)0x7fff001fed7b = t553;
    *(uint8_t*)0x7fff001fed7a = t554;
    *(uint8_t*)0x7fff001fed79 = t555;
    *(uint64_t*)0x7fff001fed78 = v7523;

    // 0x14153529f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x44;
    *(uint8_t*)0x7fff001fedde = 0x70;
    *(uint8_t*)0x7fff001feddd = 0x67;
    *(uint8_t*)0x7fff001feddc = 0x97;
    *(uint8_t*)0x7fff001feddb = 0xaf;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0x32;
    *(uint64_t*)0x7fff001fedd8 = v7599;

    // 0x1415352b0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x25;
    *(uint8_t*)0x7fff001fedd6 = 0x91;
    *(uint8_t*)0x7fff001fedd5 = 0xdc;
    *(uint8_t*)0x7fff001fedd4 = 0xc6;
    *(uint8_t*)0x7fff001fedd3 = 0x71;
    *(uint8_t*)0x7fff001fedd2 = 0x88;
    *(uint8_t*)0x7fff001fedd1 = 0x32;
    *(uint64_t*)0x7fff001fedd0 = v7616;

    // 0x1415352cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7661;

    // 0x1415352fe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t556;
    *(uint8_t*)0x7fff001feda6 = t557;
    *(uint8_t*)0x7fff001feda5 = t558;
    *(uint8_t*)0x7fff001feda4 = t559;
    *(uint8_t*)0x7fff001feda3 = t560;
    *(uint8_t*)0x7fff001feda2 = t561;
    *(uint8_t*)0x7fff001feda1 = t562;
    *(uint64_t*)0x7fff001feda0 = v7712;

    // 0x141535319: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t563;
    *(uint8_t*)0x7fff001fed66 = t564;
    *(uint8_t*)0x7fff001fed65 = t565;
    *(uint8_t*)0x7fff001fed64 = t566;
    *(uint8_t*)0x7fff001fed63 = t567;
    *(uint8_t*)0x7fff001fed62 = t568;
    *(uint8_t*)0x7fff001fed61 = t569;
    *(uint64_t*)0x7fff001fed60 = v7747;

    // 0x141535338: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7774;

    // 0x141535357: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t570;
    *(uint8_t*)0x7fff001fed76 = t571;
    *(uint8_t*)0x7fff001fed75 = t572;
    *(uint8_t*)0x7fff001fed74 = t573;
    *(uint8_t*)0x7fff001fed73 = t574;
    *(uint8_t*)0x7fff001fed72 = t575;
    *(uint8_t*)0x7fff001fed71 = t576;
    *(uint64_t*)0x7fff001fed70 = v7811;

    // 0x141535380: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7866;

    // 0x14153538f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t577;
    *(uint8_t*)0x7fff001fedc6 = t578;
    *(uint8_t*)0x7fff001fedc5 = t579;
    *(uint8_t*)0x7fff001fedc4 = t580;
    *(uint8_t*)0x7fff001fedc3 = t581;
    *(uint8_t*)0x7fff001fedc2 = t582;
    *(uint8_t*)0x7fff001fedc1 = t583;
    *(uint64_t*)0x7fff001fedc0 = v7886;

    // 0x1415353a5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7919;

    // 0x1415353ad: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7934;

    // 0x1415353d7: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t584;
    *(uint8_t*)0x7fff001fee8e = t585;
    *(uint8_t*)0x7fff001fee8d = t586;
    *(uint8_t*)0x7fff001fee8c = t587;
    *(uint8_t*)0x7fff001fee8b = t588;
    *(uint8_t*)0x7fff001fee8a = t589;
    *(uint8_t*)0x7fff001fee89 = t590;
    *(uint64_t*)0x7fff001fee88 = v7981;

    // 0x141535419: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8057;

    // 0x141535424: mov qword ptr [rsi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t591;
    *(uint8_t*)0x7fff001fee96 = t592;
    *(uint8_t*)0x7fff001fee95 = t593;
    *(uint8_t*)0x7fff001fee94 = t594;
    *(uint8_t*)0x7fff001fee93 = t595;
    *(uint8_t*)0x7fff001fee92 = t596;
    *(uint8_t*)0x7fff001fee91 = t597;
    *(uint64_t*)0x7fff001fee90 = v8079;

    // 0x14153543f: imul r15d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1415354b5: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7716;

    // 0x1415354e0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0xb9;
    *(uint8_t*)0x7fff001feded = 0xf8;
    *(uint8_t*)0x7fff001fedec = 0xb2;
    *(uint8_t*)0x7fff001fedeb = 0xbb;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v8275;

    // 0x1415354f1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xa9;
    *(uint8_t*)0x7fff001fee16 = 0x57;
    *(uint8_t*)0x7fff001fee15 = 0xa5;
    *(uint8_t*)0x7fff001fee14 = 0xca;
    *(uint8_t*)0x7fff001fee13 = 0x7b;
    *(uint8_t*)0x7fff001fee12 = 0xb9;
    *(uint8_t*)0x7fff001fee11 = 0xb5;
    *(uint64_t*)0x7fff001fee10 = v8295;

    // 0x141535502: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x2f;
    *(uint8_t*)0x7fff001fed9e = 0x7b;
    *(uint8_t*)0x7fff001fed9d = 0x61;
    *(uint8_t*)0x7fff001fed9c = 0xda;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x92;
    *(uint8_t*)0x7fff001fed99 = 0xc3;
    *(uint64_t*)0x7fff001fed98 = v8315;

    // 0x141535516: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x2c;
    *(uint8_t*)0x7fff001fee2e = 0xa9;
    *(uint8_t*)0x7fff001fee2d = 0x4;
    *(uint8_t*)0x7fff001fee2c = 0x61;
    *(uint8_t*)0x7fff001fee2b = 0xf6;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0x3f;
    *(uint64_t*)0x7fff001fee28 = v8335;

    // 0x141535569: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8459;

    // 0x14153557d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t599;
    *(uint8_t*)0x7fff001fedbe = t600;
    *(uint8_t*)0x7fff001fedbd = t601;
    *(uint8_t*)0x7fff001fedbc = t602;
    *(uint8_t*)0x7fff001fedbb = t603;
    *(uint8_t*)0x7fff001fedba = t604;
    *(uint8_t*)0x7fff001fedb9 = t605;
    *(uint64_t*)0x7fff001fedb8 = v8498;

    // 0x1415355cb: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t606;
    *(uint8_t*)0x7fff001feece = t607;
    *(uint8_t*)0x7fff001feecd = t608;
    *(uint8_t*)0x7fff001feecc = t609;
    *(uint8_t*)0x7fff001feecb = t610;
    *(uint8_t*)0x7fff001feeca = t611;
    *(uint8_t*)0x7fff001feec9 = t612;
    *(uint64_t*)0x7fff001feec8 = v8600;

    // 0x141535604: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0xc8;
    *(uint8_t*)0x7fff001fef2e = 0xc6;
    *(uint8_t*)0x7fff001fef2d = 0x81;
    *(uint8_t*)0x7fff001fef2c = 0xc3;
    *(uint8_t*)0x7fff001fef2b = 0x8a;
    *(uint8_t*)0x7fff001fef2a = 0x72;
    *(uint8_t*)0x7fff001fef29 = 0x4f;
    *(uint64_t*)0x7fff001fef28 = v8657;

    // 0x141535627: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t613;
    *(uint8_t*)0x7fff001fef36 = t614;
    *(uint8_t*)0x7fff001fef35 = t615;
    *(uint8_t*)0x7fff001fef34 = t616;
    *(uint8_t*)0x7fff001fef33 = t617;
    *(uint8_t*)0x7fff001fef32 = t618;
    *(uint8_t*)0x7fff001fef31 = t619;
    *(uint64_t*)0x7fff001fef30 = v8710;

    // 0x14153568d: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t620;
    *(uint8_t*)0x7fff001fef3e = t621;
    *(uint8_t*)0x7fff001fef3d = t622;
    *(uint8_t*)0x7fff001fef3c = t623;
    *(uint8_t*)0x7fff001fef3b = t624;
    *(uint8_t*)0x7fff001fef3a = t625;
    *(uint8_t*)0x7fff001fef39 = t626;
    *(uint64_t*)0x7fff001fef38 = v8811;

    // 0x1415356c8: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t627;
    *(uint8_t*)0x7fff001fef46 = t628;
    *(uint8_t*)0x7fff001fef45 = t629;
    *(uint8_t*)0x7fff001fef44 = t630;
    *(uint8_t*)0x7fff001fef43 = t631;
    *(uint8_t*)0x7fff001fef42 = t632;
    *(uint8_t*)0x7fff001fef41 = t633;
    *(uint64_t*)0x7fff001fef40 = v8868;

    // 0x141535733: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
    *(uint64_t*)0x7fff001fef60 = v8978;

    // 0x14153576d: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t641;
    *(uint8_t*)0x7fff001fef96 = t642;
    *(uint8_t*)0x7fff001fef95 = t643;
    *(uint8_t*)0x7fff001fef94 = t644;
    *(uint8_t*)0x7fff001fef93 = t645;
    *(uint8_t*)0x7fff001fef92 = t646;
    *(uint8_t*)0x7fff001fef91 = t647;
    *(uint64_t*)0x7fff001fef90 = v9033;

    // 0x1415357a4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t648;
    *(uint8_t*)0x7fff001fef9e = t649;
    *(uint8_t*)0x7fff001fef9d = t650;
    *(uint8_t*)0x7fff001fef9c = t651;
    *(uint8_t*)0x7fff001fef9b = t652;
    *(uint8_t*)0x7fff001fef9a = t653;
    *(uint8_t*)0x7fff001fef99 = t654;
    *(uint64_t*)0x7fff001fef98 = v9088;

    // 0x1415357de: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v9147;

    // 0x141535802: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9186;

    // 0x141535815: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v9207;

    // 0x140419064: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x140419069;

    // 0x140419071: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x140419075;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v9358;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint8_t*)0x7fff001fefeb = t680;
    *(uint8_t*)0x7fff001fefea = t681;
    *(uint8_t*)0x7fff001fefe9 = t682;
    *(uint64_t*)0x7fff001fefe8 = v9334;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t683;
    *(uint8_t*)0x7fff001fefe6 = t684;
    *(uint8_t*)0x7fff001fefe5 = t685;
    *(uint8_t*)0x7fff001fefe4 = t686;
    *(uint8_t*)0x7fff001fefe3 = t687;
    *(uint8_t*)0x7fff001fefe2 = t688;
    *(uint8_t*)0x7fff001fefe1 = t689;
    *(uint64_t*)0x7fff001fefe0 = v9356;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint64_t*)0x7fff001fefd8 = v9332;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint64_t*)0x7fff001fefd0 = v9342;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t704;
    *(uint8_t*)0x7fff001fefce = t705;
    *(uint8_t*)0x7fff001fefcd = t706;
    *(uint8_t*)0x7fff001fefcc = t707;
    *(uint8_t*)0x7fff001fefcb = t708;
    *(uint8_t*)0x7fff001fefca = t709;
    *(uint8_t*)0x7fff001fefc9 = t710;
    *(uint64_t*)0x7fff001fefc8 = v9374;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t711;
    *(uint8_t*)0x7fff001fefc6 = t712;
    *(uint8_t*)0x7fff001fefc5 = t713;
    *(uint8_t*)0x7fff001fefc4 = t714;
    *(uint8_t*)0x7fff001fefc3 = t715;
    *(uint8_t*)0x7fff001fefc2 = t716;
    *(uint8_t*)0x7fff001fefc1 = t717;
    *(uint64_t*)0x7fff001fefc0 = v9364;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t718;
    *(uint8_t*)0x7fff001fefbe = t719;
    *(uint8_t*)0x7fff001fefbd = t720;
    *(uint8_t*)0x7fff001fefbc = t721;
    *(uint8_t*)0x7fff001fefbb = t722;
    *(uint8_t*)0x7fff001fefba = t723;
    *(uint8_t*)0x7fff001fefb9 = t724;
    *(uint64_t*)0x7fff001fefb8 = v9372;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t725;
    *(uint8_t*)0x7fff001fef16 = t726;
    *(uint8_t*)0x7fff001fef15 = t727;
    *(uint8_t*)0x7fff001fef14 = t728;
    *(uint8_t*)0x7fff001fef13 = t729;
    *(uint8_t*)0x7fff001fef12 = t730;
    *(uint8_t*)0x7fff001fef11 = t731;
    *(uint64_t*)0x7fff001fef10 = v9378;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9595;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t732;
    *(uint8_t*)0x7fff001feece = t733;
    *(uint8_t*)0x7fff001feecd = t734;
    *(uint8_t*)0x7fff001feecc = t735;
    *(uint8_t*)0x7fff001feecb = t736;
    *(uint8_t*)0x7fff001feeca = t737;
    *(uint8_t*)0x7fff001feec9 = t738;
    *(uint64_t*)0x7fff001feec8 = v9506;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = 0xc8;
    *(uint8_t*)0x7fff001feec6 = 0xc6;
    *(uint8_t*)0x7fff001feec5 = 0x81;
    *(uint8_t*)0x7fff001feec4 = 0xc3;
    *(uint8_t*)0x7fff001feec3 = 0x8a;
    *(uint8_t*)0x7fff001feec2 = 0x72;
    *(uint8_t*)0x7fff001feec1 = 0x4f;
    *(uint64_t*)0x7fff001feec0 = v9504;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t739;
    *(uint8_t*)0x7fff001feebe = t740;
    *(uint8_t*)0x7fff001feebd = t741;
    *(uint8_t*)0x7fff001feebc = t742;
    *(uint8_t*)0x7fff001feebb = t743;
    *(uint8_t*)0x7fff001feeba = t744;
    *(uint8_t*)0x7fff001feeb9 = t745;
    *(uint64_t*)0x7fff001feeb8 = v9523;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t746;
    *(uint8_t*)0x7fff001fee86 = t747;
    *(uint8_t*)0x7fff001fee85 = t748;
    *(uint8_t*)0x7fff001fee84 = t749;
    *(uint8_t*)0x7fff001fee83 = t750;
    *(uint8_t*)0x7fff001fee82 = t751;
    *(uint8_t*)0x7fff001fee81 = t752;
    *(uint64_t*)0x7fff001fee80 = v9757;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9794;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t753;
    *(uint8_t*)0x7fff001fee76 = t754;
    *(uint8_t*)0x7fff001fee75 = t755;
    *(uint8_t*)0x7fff001fee74 = t756;
    *(uint8_t*)0x7fff001fee73 = t757;
    *(uint8_t*)0x7fff001fee72 = t758;
    *(uint8_t*)0x7fff001fee71 = t759;
    *(uint64_t*)0x7fff001fee70 = v9807;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t760;
```
