# Devirtualized pseudocode — chain bdll_1803a8674

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a8674` |
| seed | `0x53fff42f45623996` |
| insns_emulated | `10000` |
| expected_insns | `1590` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db684785` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1549 |
| raw mem_writes | 18056 |
| stmts after lifting | 19605 |
| constant-only writes before fold | 18106 |
| constant-only writes after fold  | 18106 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 17449 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db684787
```

## CSE common sub-expressions

```
    t1 = (v2868 ^ v2866)
    t2 = (v2870 * v2866)
    t3 = (v2881 >> 0x3c)
    t4 = (v2890 >> 0x20)
    t5 = (v2892 >> (zext<64>(extract<7:0>(v2883)) & 0x3f))
    t6 = (v2899 ^ v2877)
    t7 = (v2915 ^ v2913)
    t8 = (v2917 * v2913)
    t9 = (v2928 >> 0x3c)
   t10 = (v2937 >> 0x20)
   t11 = (v2939 >> (zext<64>(extract<7:0>(v2930)) & 0x3f))
   t12 = (v2906 * v2866)
   t13 = (v2946 ^ v2924)
   t14 = (v2957 * v2913)
   t15 = (v2953 ^ v2964)
   t16 = (v2977 ^ v2975)
   t17 = (v2990 * v2975)
   t18 = (v3001 >> 0x3c)
   t19 = (v3010 >> 0x20)
   t20 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t21 = (v3026 ^ v2968)
   t22 = (v3019 ^ v2997)
   t23 = (v3046 * v2975)
   t24 = (v3053 ^ v2964)
   t25 = (v3077 ^ v3070)
   t26 = (v3088 ^ v3086)
   t27 = (v3090 * v3086)
   t28 = (v3101 >> 0x3c)
   t29 = (v3110 >> 0x20)
   t30 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t31 = (v3119 * v2794)
   t32 = (v3121 ^ v3097)
   t33 = (v3132 * v3086)
   t34 = (v3141 ^ v3057)
   t35 = (v3152 ^ v3145)
   t36 = (v3172 - v3139)
   t37 = (v3079 | v3028)
   t38 = (v3682 | v3154)
   t39 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3747 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, (((v3747 == 0) ? 0x1 : 0x0) | 0x1))
   t42 = concat(0x0, ((((v3747 == 0) ? 0x1 : 0x0) | 0x1) & 0x79))
   t43 = zext<?>(v3779)
   t44 = (v3789 * v3782)
   t45 = (v3795 + v3791)
   t46 = (v3797 * v2059)
   t47 = (v3822 >> 0x25)
   t48 = (0x8 + v3128)
   t49 = (v3831 & v3833)
   t50 = zext<?>(v3850)
   t51 = zext<?>(v3853)
   t52 = (v3854 << 0x25)
   t53 = (v3835 - v3139)
   t54 = (v3869 + v3862)
   t55 = (0x10 + v3128)
   t56 = (v3964 & v3833)
   t57 = zext<?>(v3992)
   t58 = zext<?>(v4006)
   t59 = (v4007 << 0x25)
   t60 = (v3977 - v4022)
   t61 = (v4024 + v4015)
   t62 = (v4032 - v3893)
   t63 = (v4056 + v4048)
   t64 = (0x18 + v3820)
   t65 = (v4809 & v4811)
   t66 = zext<?>(v4828)
   t67 = zext<?>(v4831)
   t68 = (v4813 + v4773)
   t69 = (v4832 << 0x25)
   t70 = (v4840 + v4848)
   t71 = (v4855 - v4580)
   t72 = (v5823 ^ v5821)
   t73 = (v5825 * v5821)
   t74 = (v5836 >> 0x3c)
   t75 = (v5845 >> 0x20)
   t76 = (v5847 >> (zext<64>(extract<7:0>(v5838)) & 0x3f))
   t77 = (v5854 ^ v5832)
   t78 = (v5869 * v5821)
   t79 = (v5876 ^ v2964)
   t80 = (v5966 + v5958)
   t81 = (v6063 * v4222)
   t82 = (v6065 >> 0x24)
   t83 = (v6138 - v4209)
   t84 = (v6203 & v6199)
   t85 = (v6120 & v6212)
   t86 = (v6088 & v6212)
   t87 = (v6122 >> 0x25)
   t88 = zext<?>(v6252)
   t89 = (v6090 & v6212)
   t90 = (v6284 << 0x25)
   t91 = (v6286 | v6261)
   t92 = (v6300 & v6302)
   t93 = (v6311 * v6205)
   t94 = (v6317 >> 0x1e)
   t95 = (v6319 & v6302)
   t96 = (v6335 * v6326)
   t97 = (v6343 << 0x1e)
   t98 = (v6345 + v6313)
   t99 = (v6293 >> 0x1e)
  t100 = (v6360 & v6333)
  t101 = (v6374 * v6205)
  t102 = (v6380 << 0x1e)
  t103 = (v6382 + v6352)
  t104 = (v6352 & v6397)
  t105 = (v6406 & v6397)
  t106 = (v6201 >> 0x3c)
  t107 = (v6304 * v6415)
  t108 = (v6367 * v6341)
  t109 = zext<?>(v6443)
  t110 = zext<?>(v6451)
  t111 = (v6452 * v6205)
  t112 = (v6376 >> 0x1e)
  t113 = (v6337 >> 0x1e)
  t114 = concat(0x0, (((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0))
  t115 = (v6459 + v6422)
  t116 = (v6494 + v6439)
  t117 = (v6502 + v6463)
  t118 = (v6510 + v6470)
  t119 = ((v6518 + v6492) + zext<?>(v6528))
  t120 = zext<?>(v6542)
  t121 = concat(extract<63:8>(v6543), (extract<7:0>(v6534) & 0xf))
  t122 = (v6575 << 0x3c)
  t123 = (v6577 | v6408)
  t124 = (v6584 >> 0x16)
  t125 = zext<?>(v6598)
  t126 = (v6591 >> (zext<64>((extract<7:0>(v6534) & 0xf)) & 0x3f))
  t127 = (v6601 + v6389)
  t128 = (v6389 & v6601)
  t129 = (v6610 + v6610)
  t130 = (v6608 - v6617)
  t131 = (v6408 >> 0x24)
  t132 = zext<?>(v6644)
  t133 = zext<?>(v6647)
  t134 = zext<?>(v6655)
  t135 = (v6601 >> 0x24)
  t136 = zext<?>(v6674)
  t137 = (v6635 >> 0x25)
  t138 = zext<?>(v6689)
  t139 = zext<?>(v6697)
  t140 = (v6663 & v6705)
  t141 = (v6625 & v6705)
  t142 = (v6665 >> 0x25)
  t143 = zext<?>(v6736)
  t144 = (v6627 & v6705)
  t145 = zext<?>(v6760)
  t146 = (v6769 << 0x25)
  t147 = (v6771 | v6745)
  t148 = (v6785 & v6787)
  t149 = (v6796 * v6205)
  t150 = (v6802 * v6341)
  t151 = (v6819 << 0x1e)
  t152 = (v6821 + v6798)
  t153 = (v6778 >> 0x1e)
  t154 = (v6836 & v6787)
  t155 = (v6850 * v6205)
  t156 = (v6856 << 0x1e)
  t157 = (v6858 + v6828)
  t158 = (v6828 & v6873)
  t159 = (v6865 & v6873)
  t160 = zext<?>(v6889)
  t161 = zext<?>(v6894)
  t162 = zext<?>(v6899)
  t163 = zext<?>(v6907)
  t164 = zext<?>(v6915)
  t165 = (v6815 >> 0x1e)
  t166 = (v6852 >> 0x1e)
  t167 = concat(0x0, (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((~(v6960) & ~(v6964)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6968)
  t170 = zext<?>(v6977)
  t171 = zext<?>(v6986)
  t172 = zext<?>(v6995)
  t173 = zext<?>(v7004)
  t174 = zext<?>(v7013)
  t175 = (v7014 << 0x3c)
  t176 = (v7022 | v6882)
  t177 = (v7047 * v4118)
  t178 = (v7053 * v7029)
  t179 = (v7055 - v7061)
  t180 = (v7049 - v7061)
  t181 = (v7307 * v7309)
  t182 = (v7350 + v7309)
  t183 = (v7364 + v7311)
  t184 = (v7311 >> 0x24)
  t185 = (v7383 & v7416)
  t186 = (v7338 & v7416)
  t187 = (v7385 >> 0x25)
  t188 = zext<?>(v7456)
  t189 = (v7340 & v7416)
  t190 = (v7488 << 0x25)
  t191 = (v7490 | v7465)
  t192 = (v7504 & v7506)
  t193 = (v7515 * v6205)
  t194 = (v7497 >> 0x1e)
  t195 = (v7521 & v7506)
  t196 = (v7535 * v6205)
  t197 = (v7541 << 0x1e)
  t198 = (v7550 * v7552)
  t199 = (v7558 << 0x1e)
  t200 = (v7560 + v7517)
  t201 = (v7567 + v7543)
  t202 = (v7508 * v7585)
  t203 = zext<?>(v7591)
  t204 = zext<?>(v7599)
  t205 = (v7600 * v6205)
  t206 = (v7607 + v7587)
  t207 = (v7528 * v7552)
  t208 = (v7619 + v7611)
  t209 = (v7537 >> 0x1e)
  t210 = (v7631 + v7623)
  t211 = (v7554 >> 0x1e)
  t212 = (v7646 + v7638)
  t213 = (v7575 & v7661)
  t214 = (v7670 & v7661)
  t215 = (v7679 & v7681)
  t216 = concat(0x0, (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0))
  t217 = ((v7705 + v7653) + zext<?>(v7709))
  t218 = zext<?>(v7723)
  t219 = concat(extract<63:8>(v7724), (extract<7:0>(v7715) & 0xf))
  t220 = (v7733 << 0x3c)
  t221 = (v7735 | v7672)
  t222 = (v7742 >> 0x16)
  t223 = zext<?>(v7758)
  t224 = (v7751 >> (zext<64>((extract<7:0>(v7715) & 0xf)) & 0x3f))
  t225 = (v7761 + v7577)
  t226 = (v7577 & v7761)
  t227 = (v7770 + v7770)
  t228 = (v7768 - v7777)
  t229 = (v7672 >> 0x24)
  t230 = zext<?>(v7804)
  t231 = zext<?>(v7807)
  t232 = zext<?>(v7815)
  t233 = (v7761 >> 0x24)
  t234 = zext<?>(v7832)
  t235 = (v7795 >> 0x25)
  t236 = zext<?>(v7847)
  t237 = zext<?>(v7855)
  t238 = (v7785 & v7681)
  t239 = (v7823 >> 0x25)
  t240 = zext<?>(v7885)
  t241 = (v7787 & v7681)
  t242 = zext<?>(v7909)
  t243 = (v7918 << 0x25)
  t244 = (v7920 | v7894)
  t245 = (v7934 & v7936)
  t246 = (v7945 * v6205)
  t247 = (v7951 * v7953)
  t248 = (v7959 << 0x1e)
  t249 = (v7927 >> 0x1e)
  t250 = (v7968 & v7936)
  t251 = (v7982 * v6205)
  t252 = (v7988 << 0x1e)
  t253 = (v7990 + v7947)
  t254 = (v7997 + v7961)
  t255 = (v8005 & v8015)
  t256 = (v8007 & v8015)
  t257 = zext<?>(v8031)
  t258 = zext<?>(v8036)
  t259 = zext<?>(v8043)
  t260 = zext<?>(v8051)
  t261 = zext<?>(v8059)
  t262 = (v7955 >> 0x1e)
  t263 = (v7984 >> 0x1e)
  t264 = concat(0x0, (((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8112)
  t267 = zext<?>(v8121)
  t268 = zext<?>(v8130)
  t269 = zext<?>(v8139)
  t270 = zext<?>(v8148)
  t271 = zext<?>(v8157)
  t272 = (v8158 << 0x3c)
  t273 = (v8166 | v8024)
  t274 = (v8180 * v8173)
  t275 = (v8188 + v8182)
  t276 = (v8257 * v8173)
  t277 = (v8340 * v4183)
  t278 = (v8342 >> 0x24)
  t279 = (v8367 & v8404)
  t280 = (v8388 >> 0x25)
  t281 = zext<?>(v8442)
  t282 = (v8369 & v8404)
  t283 = (v8474 << 0x25)
  t284 = (v8476 | v8451)
  t285 = (v8490 & v8492)
  t286 = (v8501 * v6205)
  t287 = (v8483 >> 0x1e)
  t288 = (v8507 & v8492)
  t289 = (v8523 * v6205)
  t290 = (v8529 << 0x1e)
  t291 = (v8538 * v8041)
  t292 = (v8546 << 0x1e)
  t293 = (v8548 + v8503)
  t294 = (v8555 + v8531)
  t295 = (v8494 * v8573)
  t296 = zext<?>(v8579)
  t297 = zext<?>(v8587)
  t298 = (v8588 * v6205)
  t299 = (v8595 + v8575)
  t300 = (v8514 * v8540)
  t301 = (v8607 + v8599)
  t302 = (v8525 >> 0x1e)
  t303 = (v8619 + v8611)
  t304 = (v8542 >> 0x1e)
  t305 = (v8634 + v8626)
  t306 = (v8563 & v8649)
  t307 = (v8658 & v8649)
  t308 = concat(0x0, (((~(v8676) & ~(v8680)) == 1) ? 0x1 : 0x0))
  t309 = ((v8682 + v8641) + zext<?>(v8686))
  t310 = zext<?>(v8700)
  t311 = concat(extract<63:8>(v8701), (extract<7:0>(v8692) & 0xf))
  t312 = (v8710 << 0x3c)
  t313 = (v8712 | v8660)
  t314 = (v8719 >> 0x16)
  t315 = zext<?>(v8735)
  t316 = (v8728 >> (zext<64>((extract<7:0>(v8692) & 0xf)) & 0x3f))
  t317 = (v8738 + v8565)
  t318 = (v8565 & v8738)
  t319 = (v8747 + v8747)
  t320 = (v8745 - v8754)
  t321 = (v8660 >> 0x24)
  t322 = zext<?>(v8781)
  t323 = zext<?>(v8784)
  t324 = zext<?>(v8792)
  t325 = (v8738 >> 0x24)
  t326 = zext<?>(v8811)
  t327 = (v8772 >> 0x25)
  t328 = zext<?>(v8826)
  t329 = zext<?>(v8834)
  t330 = (v8800 & v8842)
  t331 = (v8762 & v8842)
  t332 = (v8802 >> 0x25)
  t333 = zext<?>(v8873)
  t334 = (v8764 & v8842)
  t335 = zext<?>(v8897)
  t336 = (v8906 << 0x25)
  t337 = (v8908 | v8882)
  t338 = (v8922 & v8521)
  t339 = (v8931 * v6205)
  t340 = (v8937 * v8540)
  t341 = (v8943 << 0x1e)
  t342 = (v8915 >> 0x1e)
  t343 = (v8952 & v8521)
  t344 = (v8966 * v6205)
  t345 = (v8972 << 0x1e)
  t346 = (v8974 + v8933)
  t347 = (v8981 + v8945)
  t348 = (v8989 & v8999)
  t349 = (v8991 & v8999)
  t350 = zext<?>(v9015)
  t351 = zext<?>(v9020)
  t352 = zext<?>(v9025)
  t353 = zext<?>(v9033)
  t354 = zext<?>(v9041)
  t355 = (v8939 >> 0x1e)
  t356 = (v8968 >> 0x1e)
  t357 = concat(0x0, (((~(v9069) & ~(v9073)) == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, (((~(v9086) & ~(v9090)) == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v9094)
  t360 = zext<?>(v9103)
  t361 = zext<?>(v9112)
  t362 = zext<?>(v9121)
  t363 = zext<?>(v9130)
  t364 = zext<?>(v9139)
  t365 = (v9140 << 0x3c)
  t366 = (v9148 | v9008)
  t367 = (v9162 * v9155)
  t368 = (v9164 - v9179)
  t369 = (v9193 * v9179)
  t370 = (v9199 * v9155)
  t371 = (v9201 - v9179)
  t372 = -(v10129)
  t373 = (v10121 * v10129)
  t374 = (v10227 + 0x20)
  t375 = (v10231 & v9860)
  t376 = zext<?>(v10270)
  t377 = (v10271 << 0x25)
  t378 = (v10279 | v10239)
  t379 = (v10293 * v10286)
  t380 = (v10337 * v9155)
  t381 = (v10339 - v10343)
  t382 = (v10335 * v10343)
  t383 = (v10411 * v10413)
  t384 = (v10419 * v10413)
  t385 = (v10415 - v10425)
  t386 = (v10439 * v10425)
  t387 = (v10421 - v10425)
  t388 = (v10975 - v10967)
  t389 = (v10985 + v10977)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2050)
  t398 = extract<55:48>(v2050)
  t399 = extract<47:40>(v2050)
  t400 = extract<39:32>(v2050)
  t401 = extract<31:24>(v2050)
  t402 = extract<23:16>(v2050)
  t403 = extract<15:8>(v2050)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2048)
  t412 = extract<55:48>(v2048)
  t413 = extract<47:40>(v2048)
  t414 = extract<39:32>(v2048)
  t415 = extract<31:24>(v2048)
  t416 = extract<23:16>(v2048)
  t417 = extract<15:8>(v2048)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2054)
  t433 = extract<55:48>(v2054)
  t434 = extract<47:40>(v2054)
  t435 = extract<39:32>(v2054)
  t436 = extract<31:24>(v2054)
  t437 = extract<23:16>(v2054)
  t438 = extract<15:8>(v2054)
  t439 = extract<63:56>(v2051)
  t440 = extract<55:48>(v2051)
  t441 = extract<47:40>(v2051)
  t442 = extract<39:32>(v2051)
  t443 = extract<31:24>(v2051)
  t444 = extract<23:16>(v2051)
  t445 = extract<15:8>(v2051)
  t446 = extract<63:56>(v2247)
  t447 = extract<55:48>(v2247)
  t448 = extract<47:40>(v2247)
  t449 = extract<39:32>(v2247)
  t450 = extract<31:24>(v2247)
  t451 = extract<23:16>(v2247)
  t452 = extract<15:8>(v2247)
  t453 = extract<63:56>(v2058)
  t454 = extract<55:48>(v2058)
  t455 = extract<47:40>(v2058)
  t456 = extract<39:32>(v2058)
  t457 = extract<31:24>(v2058)
  t458 = extract<23:16>(v2058)
  t459 = extract<15:8>(v2058)
  t460 = extract<63:56>(v2053)
  t461 = extract<55:48>(v2053)
  t462 = extract<47:40>(v2053)
  t463 = extract<39:32>(v2053)
  t464 = extract<31:24>(v2053)
  t465 = extract<23:16>(v2053)
  t466 = extract<15:8>(v2053)
  t467 = extract<63:56>(v2057)
  t468 = extract<55:48>(v2057)
  t469 = extract<47:40>(v2057)
  t470 = extract<39:32>(v2057)
  t471 = extract<31:24>(v2057)
  t472 = extract<23:16>(v2057)
  t473 = extract<15:8>(v2057)
  t474 = extract<63:56>(v2794)
  t475 = extract<55:48>(v2794)
  t476 = extract<47:40>(v2794)
  t477 = extract<39:32>(v2794)
  t478 = extract<31:24>(v2794)
  t479 = extract<23:16>(v2794)
  t480 = extract<15:8>(v2794)
  t481 = extract<63:56>(v2792)
  t482 = extract<55:48>(v2792)
  t483 = extract<47:40>(v2792)
  t484 = extract<39:32>(v2792)
  t485 = extract<31:24>(v2792)
  t486 = extract<23:16>(v2792)
  t487 = extract<15:8>(v2792)
  t488 = extract<63:56>(v3028)
  t489 = extract<55:48>(v3028)
  t490 = extract<47:40>(v3028)
  t491 = extract<39:32>(v3028)
  t492 = extract<31:24>(v3028)
  t493 = extract<23:16>(v3028)
  t494 = extract<15:8>(v3028)
  t495 = extract<63:56>(v2964)
  t496 = extract<55:48>(v2964)
  t497 = extract<47:40>(v2964)
  t498 = extract<39:32>(v2964)
  t499 = extract<31:24>(v2964)
  t500 = extract<23:16>(v2964)
  t501 = extract<15:8>(v2964)
  t502 = extract<63:56>(v3154)
  t503 = extract<55:48>(v3154)
  t504 = extract<47:40>(v3154)
  t505 = extract<39:32>(v3154)
  t506 = extract<31:24>(v3154)
  t507 = extract<23:16>(v3154)
  t508 = extract<15:8>(v3154)
  t509 = ((((v3747 == 0) ? 0x1 : 0x0) | 0x1) & 0x79)
  t510 = zext<?>(v3778)
  t511 = extract<63:56>(v3805)
  t512 = extract<55:48>(v3805)
  t513 = extract<47:40>(v3805)
  t514 = extract<39:32>(v3805)
  t515 = extract<31:24>(v3805)
  t516 = extract<23:16>(v3805)
  t517 = extract<15:8>(v3805)
  t518 = (v3835 - 0x8)
  t519 = extract<31:0>(v3824)
  t520 = (v3850 + zext<?>(v3844))
  t521 = extract<63:56>(v3128)
  t522 = extract<55:48>(v3128)
  t523 = extract<47:40>(v3128)
  t524 = extract<39:32>(v3128)
  t525 = extract<31:24>(v3128)
  t526 = extract<23:16>(v3128)
  t527 = extract<15:8>(v3128)
  t528 = (v3977 - 0x10)
  t529 = extract<63:56>(v3824)
  t530 = extract<55:48>(v3824)
  t531 = extract<47:40>(v3824)
  t532 = extract<39:32>(v3824)
  t533 = extract<31:24>(v3824)
  t534 = extract<23:16>(v3824)
  t535 = extract<15:8>(v3824)
  t536 = (v3992 + zext<?>(v3986))
  t537 = extract<63:56>(v4118)
  t538 = extract<55:48>(v4118)
  t539 = extract<47:40>(v4118)
  t540 = extract<39:32>(v4118)
  t541 = extract<31:24>(v4118)
  t542 = extract<23:16>(v4118)
  t543 = extract<15:8>(v4118)
  t544 = extract<63:56>(v4144)
  t545 = extract<55:48>(v4144)
  t546 = extract<47:40>(v4144)
  t547 = extract<39:32>(v4144)
  t548 = extract<31:24>(v4144)
  t549 = extract<23:16>(v4144)
  t550 = extract<15:8>(v4144)
  t551 = extract<63:56>(v4157)
  t552 = extract<55:48>(v4157)
  t553 = extract<47:40>(v4157)
  t554 = extract<39:32>(v4157)
  t555 = extract<31:24>(v4157)
  t556 = extract<23:16>(v4157)
  t557 = extract<15:8>(v4157)
  t558 = extract<63:56>(v4183)
  t559 = extract<55:48>(v4183)
  t560 = extract<47:40>(v4183)
  t561 = extract<39:32>(v4183)
  t562 = extract<31:24>(v4183)
  t563 = extract<23:16>(v4183)
  t564 = extract<15:8>(v4183)
  t565 = extract<63:56>(v4196)
  t566 = extract<55:48>(v4196)
  t567 = extract<47:40>(v4196)
  t568 = extract<39:32>(v4196)
  t569 = extract<31:24>(v4196)
  t570 = extract<23:16>(v4196)
  t571 = extract<15:8>(v4196)
  t572 = extract<63:56>(v4209)
  t573 = extract<55:48>(v4209)
  t574 = extract<47:40>(v4209)
  t575 = extract<39:32>(v4209)
  t576 = extract<31:24>(v4209)
  t577 = extract<23:16>(v4209)
  t578 = extract<15:8>(v4209)
  t579 = extract<63:56>(v4222)
  t580 = extract<55:48>(v4222)
  t581 = extract<47:40>(v4222)
  t582 = extract<39:32>(v4222)
  t583 = extract<31:24>(v4222)
  t584 = extract<23:16>(v4222)
  t585 = extract<15:8>(v4222)
  t586 = (v4813 - 0x18)
  t587 = (v4828 + zext<?>(v4822))
  t588 = extract<63:56>(v5880)
  t589 = extract<55:48>(v5880)
  t590 = extract<47:40>(v5880)
  t591 = extract<39:32>(v5880)
  t592 = extract<31:24>(v5880)
  t593 = extract<23:16>(v5880)
  t594 = extract<15:8>(v5880)
  t595 = extract<63:56>(v6140)
  t596 = extract<55:48>(v6140)
  t597 = extract<47:40>(v6140)
  t598 = extract<39:32>(v6140)
  t599 = extract<31:24>(v6140)
  t600 = extract<23:16>(v6140)
  t601 = extract<15:8>(v6140)
  t602 = (v6221 - v6214)
  t603 = (extract<31:0>(v6237) + zext<?>(v6246))
  t604 = extract<63:56>(v6415)
  t605 = extract<55:48>(v6415)
  t606 = extract<47:40>(v6415)
  t607 = extract<39:32>(v6415)
  t608 = extract<31:24>(v6415)
  t609 = extract<23:16>(v6415)
  t610 = extract<15:8>(v6415)
  t611 = (v6252 >> 0x17)
  t612 = (v6443 & 0xf)
  t613 = (v6313 - v6399)
  t614 = (v6408 - v6399)
  t615 = extract<31:0>(v6534)
  t616 = extract<31:0>(v6545)
  t617 = (extract<31:0>(v6534) << 0x18)
  t618 = (extract<31:0>(v6637) | v6647)
  t619 = (extract<31:0>(v6667) & v6655)
  t620 = (v6644 << 0x17)
  t621 = (extract<31:0>(v6682) | v6689)
  t622 = (v6714 - v6707)
  t623 = ((v6697 + extract<31:0>(v6721)) + zext<?>(v6730))
  t624 = (v6714 - v6745)
  t625 = (v6736 - (v6674 + zext<?>(v6754)))
  t626 = extract<63:56>(v6341)
  t627 = extract<55:48>(v6341)
  t628 = extract<47:40>(v6341)
  t629 = extract<39:32>(v6341)
  t630 = extract<31:24>(v6341)
  t631 = extract<23:16>(v6341)
  t632 = extract<15:8>(v6341)
  t633 = (extract<31:0>(v6843) * extract<31:0>(v6341))
  t634 = (extract<31:0>(v6789) * extract<31:0>(v6426))
  t635 = (v6760 >> 0x17)
  t636 = (v6899 & 0xf)
  t637 = (v6907 * extract<31:0>(v6205))
  t638 = (v6798 - v6875)
  t639 = (v6875 - v6882)
  t640 = (v6915 + v6894)
  t641 = (v6968 + v6889)
  t642 = (extract<31:0>(v6920) + v6977)
  t643 = (extract<31:0>(v6927) + v6986)
  t644 = (extract<31:0>(v6949) + v6995)
  t645 = (extract<31:0>(v6966) + v7004)
  t646 = extract<63:56>(v7029)
  t647 = extract<55:48>(v7029)
  t648 = extract<47:40>(v7029)
  t649 = extract<39:32>(v7029)
  t650 = extract<31:24>(v7029)
  t651 = extract<23:16>(v7029)
  t652 = extract<15:8>(v7029)
  t653 = extract<63:56>(v7153)
  t654 = extract<55:48>(v7153)
  t655 = extract<47:40>(v7153)
  t656 = extract<39:32>(v7153)
  t657 = extract<31:24>(v7153)
  t658 = extract<23:16>(v7153)
  t659 = extract<15:8>(v7153)
  t660 = (v7425 - v7418)
  t661 = (extract<31:0>(v7441) + zext<?>(v7450))
  t662 = (v7456 >> 0x17)
  t663 = (v7591 & 0xf)
  t664 = (v7517 - v7663)
  t665 = (v7672 - v7663)
  t666 = extract<31:0>(v7715)
  t667 = extract<31:0>(v7726)
  t668 = (extract<31:0>(v7715) << 0x18)
  t669 = (extract<31:0>(v7797) | v7807)
  t670 = (extract<31:0>(v7825) & v7815)
  t671 = (v7804 << 0x17)
  t672 = (extract<31:0>(v7840) | v7847)
  t673 = (v7863 - v7683)
  t674 = ((v7855 + extract<31:0>(v7870)) + zext<?>(v7879))
  t675 = (v7863 - v7894)
  t676 = (v7885 - (v7832 + zext<?>(v7903)))
  t677 = (extract<31:0>(v7938) * extract<31:0>(v7585))
  t678 = (extract<31:0>(v7975) * extract<31:0>(v7953))
  t679 = (v7909 >> 0x17)
  t680 = (v8043 & 0xf)
  t681 = (v8051 * extract<31:0>(v6205))
  t682 = (v7947 - v8017)
  t683 = (v8017 - v8024)
  t684 = (v8059 + v8031)
  t685 = (v8112 + v8036)
  t686 = (extract<31:0>(v8064) + v8121)
  t687 = (extract<31:0>(v8071) + v8130)
  t688 = (extract<31:0>(v8093) + v8139)
  t689 = (extract<31:0>(v8110) + v8148)
  t690 = (extract<31:0>(v8427) + zext<?>(v8436))
  t691 = (v8442 >> 0x17)
  t692 = (v8579 & 0xf)
  t693 = (v8503 - v8651)
  t694 = (v8660 - v8651)
  t695 = extract<31:0>(v8692)
  t696 = extract<31:0>(v8703)
  t697 = (extract<31:0>(v8692) << 0x18)
  t698 = (extract<31:0>(v8774) | v8784)
  t699 = (extract<31:0>(v8804) & v8792)
  t700 = (v8781 << 0x17)
  t701 = (extract<31:0>(v8819) | v8826)
  t702 = (v8851 - v8844)
  t703 = ((v8834 + extract<31:0>(v8858)) + zext<?>(v8867))
  t704 = (v8851 - v8882)
  t705 = (v8873 - (v8811 + zext<?>(v8891)))
  t706 = (extract<31:0>(v8924) * extract<31:0>(v8573))
  t707 = (extract<31:0>(v8959) * extract<31:0>(v8540))
  t708 = (v8897 >> 0x17)
  t709 = (v9025 & 0xf)
  t710 = (v9033 * extract<31:0>(v6205))
  t711 = (v8933 - v9001)
  t712 = (v9001 - v9008)
  t713 = (v9041 + v9015)
  t714 = (v9094 + v9020)
  t715 = (extract<31:0>(v9046) + v9103)
  t716 = (extract<31:0>(v9053) + v9112)
  t717 = (extract<31:0>(v9075) + v9121)
  t718 = (extract<31:0>(v9092) + v9130)
  t719 = extract<63:56>(v9155)
  t720 = extract<55:48>(v9155)
  t721 = extract<47:40>(v9155)
  t722 = extract<39:32>(v9155)
  t723 = extract<31:24>(v9155)
  t724 = extract<23:16>(v9155)
  t725 = extract<15:8>(v9155)
  t726 = (v10239 - 0x20)
  t727 = (extract<31:0>(v10268) + zext<?>(v10262))
  t728 = extract<63:56>(v10560)
  t729 = extract<55:48>(v10560)
  t730 = extract<47:40>(v10560)
  t731 = extract<39:32>(v10560)
  t732 = extract<31:24>(v10560)
  t733 = extract<23:16>(v10560)
  t734 = extract<15:8>(v10560)
  t735 = extract<63:56>(v10573)
  t736 = extract<55:48>(v10573)
  t737 = extract<47:40>(v10573)
  t738 = extract<39:32>(v10573)
  t739 = extract<31:24>(v10573)
  t740 = extract<23:16>(v10573)
  t741 = extract<15:8>(v10573)
  t742 = extract<63:56>(v9261)
  t743 = extract<55:48>(v9261)
  t744 = extract<47:40>(v9261)
  t745 = extract<39:32>(v9261)
  t746 = extract<31:24>(v9261)
  t747 = extract<23:16>(v9261)
  t748 = extract<15:8>(v9261)
  t749 = extract<63:56>(v10193)
  t750 = extract<55:48>(v10193)
  t751 = extract<47:40>(v10193)
  t752 = extract<39:32>(v10193)
  t753 = extract<31:24>(v10193)
  t754 = extract<23:16>(v10193)
  t755 = extract<15:8>(v10193)
  t756 = extract<63:56>(v10403)
  t757 = extract<55:48>(v10403)
  t758 = extract<47:40>(v10403)
  t759 = extract<39:32>(v10403)
  t760 = extract<31:24>(v10403)
  t761 = extract<23:16>(v10403)
  t762 = extract<15:8>(v10403)
  t763 = extract<63:56>(v10501)
  t764 = extract<55:48>(v10501)
  t765 = extract<47:40>(v10501)
  t766 = extract<39:32>(v10501)
  t767 = extract<31:24>(v10501)
  t768 = extract<23:16>(v10501)
  t769 = extract<15:8>(v10501)
  t770 = extract<63:56>(v11200)
  t771 = extract<55:48>(v11200)
  t772 = extract<47:40>(v11200)
  t773 = extract<39:32>(v11200)
  t774 = extract<31:24>(v11200)
  t775 = extract<23:16>(v11200)
  t776 = extract<15:8>(v11200)
  t777 = extract<63:56>(v11204)
  t778 = extract<55:48>(v11204)
  t779 = extract<47:40>(v11204)
  t780 = extract<39:32>(v11204)
  t781 = extract<31:24>(v11204)
  t782 = extract<23:16>(v11204)
  t783 = extract<15:8>(v11204)
  t784 = extract<63:56>(v11224)
  t785 = extract<55:48>(v11224)
  t786 = extract<47:40>(v11224)
  t787 = extract<39:32>(v11224)
  t788 = extract<31:24>(v11224)
  t789 = extract<23:16>(v11224)
  t790 = extract<15:8>(v11224)
  t791 = extract<63:56>(v11220)
  t792 = extract<55:48>(v11220)
  t793 = extract<47:40>(v11220)
  t794 = extract<39:32>(v11220)
  t795 = extract<31:24>(v11220)
  t796 = extract<23:16>(v11220)
  t797 = extract<15:8>(v11220)
  t798 = extract<63:56>(v11178)
  t799 = extract<55:48>(v11178)
  t800 = extract<47:40>(v11178)
  t801 = extract<39:32>(v11178)
  t802 = extract<31:24>(v11178)
  t803 = extract<23:16>(v11178)
  t804 = extract<15:8>(v11178)
  t805 = extract<63:56>(v11234)
  t806 = extract<55:48>(v11234)
  t807 = extract<47:40>(v11234)
  t808 = extract<39:32>(v11234)
  t809 = extract<31:24>(v11234)
  t810 = extract<23:16>(v11234)
  t811 = extract<15:8>(v11234)
  t812 = extract<63:56>(v11212)
  t813 = extract<55:48>(v11212)
  t814 = extract<47:40>(v11212)
  t815 = extract<39:32>(v11212)
  t816 = extract<31:24>(v11212)
  t817 = extract<23:16>(v11212)
  t818 = extract<15:8>(v11212)
  t819 = extract<63:56>(v11360)
  t820 = extract<55:48>(v11360)
  t821 = extract<47:40>(v11360)
  t822 = extract<39:32>(v11360)
  t823 = extract<31:24>(v11360)
  t824 = extract<23:16>(v11360)
  t825 = extract<15:8>(v11360)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dbaf04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18139da99: mov rbp, rsp
    rbp = v2770;

    // 0x18139daa3: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18139daab: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x18139daba: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18139dae9: mov r14, rcx
    r14 = v2851;

    // 0x18139dafa: mov rsi, r9
    rsi = v2792;

    // 0x18139dafd: xor rsi, rdx
    rsi = t1;

    // 0x18139db00: imul rsi, rdx
    rsi = t2;

    // 0x18139db04: mov rcx, rsi
    rcx = v2877;

    // 0x18139db07: shr rcx, 0x3c
    rcx = t3;

    // 0x18139db0b: mov rax, rsi
    rax = v2877;

    // 0x18139db0e: shr rax, 0x20
    rax = t4;

    // 0x18139db12: shr rax, cl
    rax = t5;

    // 0x18139db15: xor rax, rsi
    rax = t6;

    // 0x18139db22: mov rdi, r9
    rdi = v2792;

    // 0x18139db25: xor rdi, rsi
    rdi = t7;

    // 0x18139db28: imul rdi, rsi
    rdi = t8;

    // 0x18139db2c: mov rcx, rdi
    rcx = v2924;

    // 0x18139db2f: shr rcx, 0x3c
    rcx = t9;

    // 0x18139db33: mov r10, rdi
    r10 = v2924;

    // 0x18139db36: shr r10, 0x20
    r10 = t10;

    // 0x18139db3a: shr r10, cl
    r10 = t11;

    // 0x18139db3d: imul rax, rdx
    rax = t12;

    // 0x18139db41: xor r10, rdi
    r10 = t13;

    // 0x18139db44: imul r10, rsi
    r10 = t14;

    // 0x18139db48: xor rax, r10
    rax = t15;

    // 0x18139db55: mov rsi, r9
    rsi = v2792;

    // 0x18139db5f: xor rsi, rdx
    rsi = t16;

    // 0x18139db62: imul rsi, rdx
    rsi = t17;

    // 0x18139db66: mov rcx, rsi
    rcx = v2997;

    // 0x18139db69: shr rcx, 0x3c
    rcx = t18;

    // 0x18139db6d: mov rdi, rsi
    rdi = v2997;

    // 0x18139db70: shr rdi, 0x20
    rdi = t19;

    // 0x18139db74: shr rdi, cl
    rdi = t20;

    // 0x18139db81: xor rcx, rax
    rcx = t21;

    // 0x18139db88: xor rdi, rsi
    rdi = t22;

    // 0x18139db8b: imul rdi, rdx
    rdi = t23;

    // 0x18139db8f: mov rsi, r10
    rsi = v2964;

    // 0x18139db96: xor rdi, r10
    rdi = t24;

    // 0x18139dba3: xor r10, rdi
    r10 = t25;

    // 0x18139dbb0: mov rdx, r9
    rdx = v2792;

    // 0x18139dbb3: xor rdx, rax
    rdx = t26;

    // 0x18139dbb6: imul rdx, rax
    rdx = t27;

    // 0x18139dbba: mov rcx, rdx
    rcx = v3097;

    // 0x18139dbbd: shr rcx, 0x3c
    rcx = t28;

    // 0x18139dbc1: mov r9, rdx
    r9 = v3097;

    // 0x18139dbc4: shr r9, 0x20
    r9 = t29;

    // 0x18139dbd2: shr r9, cl
    r9 = t30;

    // 0x18139dbd5: imul rbx, r8
    rbx = t31;

    // 0x18139dbd9: xor r9, rdx
    r9 = t32;

    // 0x18139dbe3: imul r9, rax
    r9 = t33;

    // 0x18139dbe7: xor r9, rsi
    r9 = t34;

    // 0x18139dbf4: xor rax, r9
    rax = t35;

    // 0x18139dbfb: mov rax, rbx
    rax = v3128;

    // 0x18139dbfe: sub rax, r11
    rax = t36;

    // 0x18139dc09: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18139dc26: mov rcx, r8
    rcx = v3212;

    // 0x18139dc37: mov rax, r8
    rax = v3212;

    // 0x18139dc47: lea r14, [r8 + rdx]
    r14 = v3236;

    // 0x18139dc58: add rdi, r8
    rdi = v3247;

    // 0x18139dc9c: mov r9, r12
    r9 = v2673;

    // 0x18139dca9: mov rdx, r8
    rdx = v3212;

    // 0x18139dcac: xor rdx, r12
    rdx = v3375;

    // 0x18139dcb3: mov rcx, rdx
    rcx = v3386;

    // 0x18139dcba: mov rax, rdx
    rax = v3386;

    // 0x18139dcce: mov r13, r8
    r13 = v3212;

    // 0x18139dcd1: xor r13, rdi
    r13 = v3415;

    // 0x18139dcd8: mov rcx, r13
    rcx = v3426;

    // 0x18139dcdf: mov rsi, r13
    rsi = v3426;

    // 0x18139dd18: mov rdx, r8
    rdx = v3212;

    // 0x18139dd1b: xor rdx, rax
    rdx = v3493;

    // 0x18139dd22: mov rcx, rdx
    rcx = v3515;

    // 0x18139dd29: mov rdi, rdx
    rdi = v3515;

    // 0x18139dd54: xor r8, rdx
    r8 = v3571;

    // 0x18139dd5b: mov rcx, r8
    rcx = v3580;

    // 0x18139dd62: mov r13, r8
    r13 = v3580;

    // 0x18139dd9b: or r10, qword ptr [rbp - 0x20]
    r10 = t37;

    // 0x18139dda1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2807;

    // 0x18139ddad: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2851;

    // 0x18139ddb3: mov rdx, rcx
    rdx = v3706;

    // 0x18139ddc3: or r10, qword ptr [rbp - 0x40]
    r10 = t38;

    // 0x18139ddc7: sete cl
    rcx = t39;

    // 0x18139ddce: setne cl
    rcx = t40;

    // 0x18139ddd1: or cl, dil
    rcx = t41;

    // 0x18139ddd4: and cl, al
    rcx = t42;

    // 0x18139ddd6: movzx eax, cl
    rax = t43;

    // 0x18139ddd9: or eax, edx
    rax = t43;

    // 0x18139dde5: imul rcx, rax
    rcx = t44;

    // 0x18139ddf3: add rax, rcx
    rax = t45;

    // 0x18139ddf6: imul rax, qword ptr [r9 + 8]
    rax = t46;

    // 0x18139de02: mov r12, rbx
    r12 = v3128;

    // 0x18139de05: mov r15, rbx
    r15 = v3128;

    // 0x18139de08: shr r15, 0x25
    r15 = t47;

    // 0x18139de0c: lea rcx, [rbx + 8]
    rcx = t48;

    // 0x18139de1a: and rcx, rdi
    rcx = t49;

    // 0x18139de21: mov eax, r15d
    rax = t50;

    // 0x18139de24: adc eax, 0
    rax = t51;

    // 0x18139de27: shl rax, 0x25
    rax = t52;

    // 0x18139de2b: sub rcx, r11
    rcx = t53;

    // 0x18139de2e: add rcx, rax
    rcx = t54;

    // 0x18139de35: mov r13, rsi
    r13 = v3704;

    // 0x18139de8a: lea rdx, [rbx + 0x10]
    rdx = t55;

    // 0x18139de95: and rdx, rdi
    rdx = t56;

    // 0x18139de9c: mov edi, r15d
    rdi = t57;

    // 0x18139dea6: adc edi, 0
    rdi = t58;

    // 0x18139dea9: shl rdi, 0x25
    rdi = t59;

    // 0x18139dead: mov r8, qword ptr [r9 + 0xc0]
    r8 = v2398;

    // 0x18139deb4: sub rdx, r8
    rdx = t60;

    // 0x18139deb7: add rdx, rdi
    rdx = t61;

    // 0x18139deba: sub rdx, r10
    rdx = t62;

    // 0x18139debd: sub rdx, rax
    rdx = v4040;

    // 0x18139deca: add rdi, rdx
    rdi = t63;

    // 0x18139ded0: add r10, rax
    r10 = v4066;

    // 0x18139ded7: add r10, rdi
    r10 = v4074;

    // 0x18139dee1: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x18139deeb: mov rdx, qword ptr [r9 + 0x38]
    rdx = v2050;

    // 0x18139def3: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2234;

    // 0x18139defe: mov rdx, qword ptr [r9 + 0x78]
    rdx = v2048;

    // 0x18139df06: mov rdx, qword ptr [r9 + 0x80]
    rdx = v2049;

    // 0x18139df1c: mov rdx, qword ptr [r9 + 0xa0]
    rdx = v2055;

    // 0x18139df2a: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v2247;

    // 0x18139df35: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2058;

    // 0x18139df40: mov rdx, qword ptr [r9 + 0x138]
    rdx = v2053;

    // 0x18139df5c: mov rax, qword ptr [rbp - 0x30]
    rax = v3182;

    // 0x18139dfa8: add r9, rax
    r9 = v4319;

    // 0x18139dfcf: mov r10, r13
    r10 = v4278;

    // 0x18139dfd2: xor r10, rdi
    r10 = v4354;

    // 0x18139dfd9: mov rcx, r10
    rcx = v4365;

    // 0x18139dfe0: mov rax, r10
    rax = v4365;

    // 0x18139e009: mov rdi, r13
    rdi = v4278;

    // 0x18139e00c: xor rdi, rdx
    rdi = v4418;

    // 0x18139e013: mov rcx, rdi
    rcx = v4429;

    // 0x18139e01a: mov r9, rdi
    r9 = v4429;

    // 0x18139e038: mov rdi, r13
    rdi = v4278;

    // 0x18139e03b: xor rdi, rdx
    rdi = v4476;

    // 0x18139e042: mov rcx, rdi
    rcx = v4487;

    // 0x18139e049: mov r10, rdi
    r10 = v4487;

    // 0x18139e060: mov r11, rcx
    r11 = v4518;

    // 0x18139e081: mov rdi, rax
    rdi = v4558;

    // 0x18139e0cc: mov rcx, rdi
    rcx = v4565;

    // 0x18139e0cf: or rcx, r11
    rcx = v4525;

    // 0x18139e0df: mov r11, r13
    r11 = v4278;

    // 0x18139e0e2: xor r11, rdi
    r11 = v4656;

    // 0x18139e0e9: mov rcx, r11
    rcx = v4667;

    // 0x18139e0f0: mov r14, r11
    r14 = v4667;

    // 0x18139e126: imul rbx, rcx
    rbx = v4630;

    // 0x18139e14b: lea rdx, [r12 + 0x18]
    rdx = t64;

    // 0x18139e15a: and rdx, rdi
    rdx = t65;

    // 0x18139e161: mov edi, r15d
    rdi = t66;

    // 0x18139e164: adc edi, 0
    rdi = t67;

    // 0x18139e167: add rdx, rcx
    rdx = t68;

    // 0x18139e16a: shl rdi, 0x25
    rdi = t69;

    // 0x18139e16e: add rdx, rdi
    rdx = t70;

    // 0x18139e171: sub rdx, rax
    rdx = t71;

    // 0x18139e174: sub rdx, r10
    rdx = v4863;

    // 0x18139e17a: add rax, r10
    rax = v4879;

    // 0x18139e182: add rax, rdx
    rax = v4887;

    // 0x18139e19d: mov rdi, rax
    rdi = v4909;

    // 0x18139e1a0: mov r15, rax
    r15 = v4909;

    // 0x18139e1a3: xor rdi, rdx
    rdi = v4911;

    // 0x18139e1aa: mov rcx, rdi
    rcx = v4924;

    // 0x18139e1b1: mov rax, rdi
    rax = v4924;

    // 0x18139e1c8: mov r11, r15
    r11 = v4915;

    // 0x18139e1cb: xor r11, r10
    r11 = v4960;

    // 0x18139e1d2: mov rcx, r11
    rcx = v4971;

    // 0x18139e1d9: mov rdi, r11
    rdi = v4971;

    // 0x18139e1fb: mov r11, r15
    r11 = v4915;

    // 0x18139e1fe: xor r11, rdx
    r11 = v5022;

    // 0x18139e205: mov rcx, r11
    rcx = v5033;

    // 0x18139e20c: mov rbx, r11
    rbx = v5033;

    // 0x18139e244: mov r11, r15
    r11 = v4915;

    // 0x18139e247: xor r11, rdx
    r11 = v5099;

    // 0x18139e24e: mov rcx, r11
    rcx = v5110;

    // 0x18139e255: mov rbx, r11
    rbx = v5110;

    // 0x18139e288: mov r11, r15
    r11 = v4915;

    // 0x18139e28b: xor r11, rdi
    r11 = v5182;

    // 0x18139e292: mov rcx, r11
    rcx = v5193;

    // 0x18139e299: mov rbx, r11
    rbx = v5193;

    // 0x18139e2c4: mov r11, rax
    r11 = v5254;

    // 0x18139e2d8: mov rdx, r13
    rdx = v4278;

    // 0x18139e2db: xor rdx, rax
    rdx = v5274;

    // 0x18139e2e2: mov rcx, rdx
    rcx = v5285;

    // 0x18139e2e9: mov rdi, rdx
    rdi = v5285;

    // 0x18139e301: mov r8, qword ptr [rbp - 0x28]
    r8 = v2807;

    // 0x18139e318: sub rax, r10
    rax = v5358;

    // 0x18139e31f: add rax, r10
    rax = v5332;

    // 0x18139e322: sub rdi, rax
    rdi = v5325;

    // 0x18139e33c: mov rdi, r15
    rdi = v4915;

    // 0x18139e33f: xor rdi, rdx
    rdi = v5398;

    // 0x18139e346: mov rcx, rdi
    rcx = v5409;

    // 0x18139e34d: mov r10, rdi
    r10 = v5409;

    // 0x18139e361: mov rbx, r15
    rbx = v4915;

    // 0x18139e364: xor rbx, r11
    rbx = v5438;

    // 0x18139e36b: mov rcx, rbx
    rcx = v5449;

    // 0x18139e372: mov r14, rbx
    r14 = v5449;

    // 0x18139e38a: mov r12, qword ptr [rbp - 0x30]
    r12 = v4738;

    // 0x18139e3b6: mov rsi, r15
    rsi = v4915;

    // 0x18139e3b9: xor rsi, rdx
    rsi = v5546;

    // 0x18139e3c0: mov rcx, rsi
    rcx = v5557;

    // 0x18139e3c7: mov rdi, rsi
    rdi = v5557;

    // 0x18139e3f7: mov rdi, r15
    rdi = v4915;

    // 0x18139e401: xor rdi, rsi
    rdi = v5623;

    // 0x18139e408: mov rcx, rdi
    rcx = v5645;

    // 0x18139e40f: mov r11, rdi
    r11 = v5645;

    // 0x18139e43c: mov r11, rcx
    r11 = v5713;

    // 0x18139e449: mov rsi, r15
    rsi = v4915;

    // 0x18139e44c: xor rsi, rdx
    rsi = v5722;

    // 0x18139e453: mov rcx, rsi
    rcx = v5733;

    // 0x18139e45a: mov rdi, rsi
    rdi = v5733;

    // 0x18139e46e: add r9, rax
    r9 = v5372;

    // 0x18139e471: sub rdi, r9
    rdi = v5773;

    // 0x18139e496: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x18139e49d: xor rdx, rax
    rdx = t72;

    // 0x18139e4a0: imul rdx, rax
    rdx = t73;

    // 0x18139e4a4: mov rcx, rdx
    rcx = v5832;

    // 0x18139e4a7: shr rcx, 0x3c
    rcx = t74;

    // 0x18139e4ab: mov rsi, rdx
    rsi = v5832;

    // 0x18139e4ae: shr rsi, 0x20
    rsi = t75;

    // 0x18139e4b2: shr rsi, cl
    rsi = t76;

    // 0x18139e4b5: add r10, r9
    r10 = v5780;

    // 0x18139e4b8: xor rsi, rdx
    rsi = t77;

    // 0x18139e4bb: imul rsi, rax
    rsi = t78;

    // 0x18139e4bf: xor rsi, qword ptr [rbp - 0x38]
    rsi = t79;

    // 0x18139e4c3: mov rdx, rsi
    rdx = v5880;

    // 0x18139e4cd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3749;

    // 0x18139e4d1: mov rax, qword ptr [rbp - 0x10]
    rax = v2851;

    // 0x18139e4e8: sub rcx, r10
    rcx = v5929;

    // 0x18139e4fa: sub rdx, rax
    rdx = v5887;

    // 0x18139e507: add rsi, rdx
    rsi = t80;

    // 0x18139e511: sub rax, rsi
    rax = v5980;

    // 0x18139e51e: add rdx, rax
    rdx = v5996;

    // 0x18139e521: add r10, qword ptr [rbp - 0xa8]
    r10 = v4105;

    // 0x18139e528: add r10, rcx
    r10 = v6006;

    // 0x18139e52b: add r10, rsi
    r10 = v6014;

    // 0x18139e540: add r10, rdx
    r10 = v6036;

    // 0x18139e554: imul rax, qword ptr [rbp - 0xb0]
    rax = t81;

    // 0x18139e55c: mov rsi, r13
    rsi = v4278;

    // 0x18139e562: add rsi, rsi
    rsi = v6071;

    // 0x18139e565: lea rdx, [rax + r13]
    rdx = v6065;

    // 0x18139e569: mov rcx, rdx
    rcx = v6086;

    // 0x18139e56c: sub rdx, rsi
    rdx = v6086;

    // 0x18139e56f: mov rsi, r13
    rsi = v4278;

    // 0x18139e572: mov r8, r13
    r8 = v4278;

    // 0x18139e580: mov rdi, rax
    rdi = v6065;

    // 0x18139e583: mov r9, rax
    r9 = v6065;

    // 0x18139e586: shr rax, 0x24
    rax = t82;

    // 0x18139e58c: mov r10, qword ptr [rbp - 0x50]
    r10 = v4118;

    // 0x18139e590: sub r10, qword ptr [rbp - 0x40]
    r10 = t83;

    // 0x18139e598: or r12, r11
    r12 = v5720;

    // 0x18139e59f: or r12, qword ptr [rbp - 0x80]
    r12 = v5340;

    // 0x18139e5b3: mov r11, qword ptr [rbp - 0x18]
    r11 = v4196;

    // 0x18139e5b7: mov r13, r11
    r13 = v6201;

    // 0x18139e5ba: and r13, rsi
    r13 = t84;

    // 0x18139e5c7: and rdi, rsi
    rdi = t85;

    // 0x18139e5ca: and rcx, rsi
    rcx = t86;

    // 0x18139e5cd: mov r10, r8
    r10 = v6100;

    // 0x18139e5d4: shr r9, 0x25
    r9 = t87;

    // 0x18139e5db: adc r9d, r10d
    r9 = t88;

    // 0x18139e5de: and rdx, rsi
    rdx = t89;

    // 0x18139e5e4: sbb r9d, eax
    r9 = t88;

    // 0x18139e5e7: mov rcx, r9
    rcx = v6276;

    // 0x18139e5ea: shl rcx, 0x25
    rcx = t90;

    // 0x18139e5ee: or rcx, rdx
    rcx = t91;

    // 0x18139e5f1: mov rdx, rcx
    rdx = v6293;

    // 0x18139e5f9: and rdx, rsi
    rdx = t92;

    // 0x18139e5fc: mov r14, rdx
    r14 = v6304;

    // 0x18139e5ff: imul r14, r13
    r14 = t93;

    // 0x18139e603: mov rax, r11
    rax = v6201;

    // 0x18139e606: shr rax, 0x1e
    rax = t94;

    // 0x18139e60a: and rax, rsi
    rax = t95;

    // 0x18139e613: mov rdi, rdx
    rdi = v6304;

    // 0x18139e616: imul rdi, rax
    rdi = t96;

    // 0x18139e61a: mov rsi, rax
    rsi = v6326;

    // 0x18139e61d: mov r15, rdi
    r15 = v6337;

    // 0x18139e620: shl r15, 0x1e
    r15 = t97;

    // 0x18139e624: add r15, r14
    r15 = t98;

    // 0x18139e627: shr rcx, 0x1e
    rcx = t99;

    // 0x18139e62b: and rcx, r8
    rcx = t100;

    // 0x18139e62e: mov rbx, rcx
    rbx = v6367;

    // 0x18139e631: imul rbx, r13
    rbx = t101;

    // 0x18139e635: mov rax, rbx
    rax = v6376;

    // 0x18139e638: shl rax, 0x1e
    rax = t102;

    // 0x18139e63c: add rax, r15
    rax = t103;

    // 0x18139e649: and r15, r8
    r15 = t104;

    // 0x18139e64c: mov r10, rax
    r10 = v6389;

    // 0x18139e64f: and r10, r8
    r10 = t105;

    // 0x18139e652: shr r11, 0x3c
    r11 = t106;

    // 0x18139e656: imul rdx, r11
    rdx = t107;

    // 0x18139e65a: mov r8, r11
    r8 = v6415;

    // 0x18139e661: imul rcx, rsi
    rcx = t108;

    // 0x18139e665: shr r9d, 0x17
    r9 = t109;

    // 0x18139e669: and r9d, 0xf
    r9 = t110;

    // 0x18139e66d: imul r9, r13
    r9 = t111;

    // 0x18139e671: shr rbx, 0x1e
    rbx = t112;

    // 0x18139e675: shr rdi, 0x1e
    rdi = t113;

    // 0x18139e67f: seta r11b
    r11 = t114;

    // 0x18139e683: add r9, rdx
    r9 = t115;

    // 0x18139e686: add r9, rcx
    r9 = t116;

    // 0x18139e689: add r9, rbx
    r9 = t117;

    // 0x18139e68c: add r9, rdi
    r9 = t118;

    // 0x18139e692: adc r9, r11
    r9 = t119;

    // 0x18139e695: mov edx, r9d
    rdx = t120;

    // 0x18139e698: and dl, 0xf
    rdx = t121;

    // 0x18139e69b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2807;

    // 0x18139e6ab: mov rdi, r9
    rdi = v6534;

    // 0x18139e6ae: shl rdi, 0x3c
    rdi = t122;

    // 0x18139e6b2: or rdi, r10
    rdi = t123;

    // 0x18139e6b5: shr rdi, cl
    rdi = t124;

    // 0x18139e6b8: mov ecx, edx
    rcx = t125;

    // 0x18139e6ba: shr rdi, cl
    rdi = t126;

    // 0x18139e6bd: lea rdx, [rdi + rax]
    rdx = t127;

    // 0x18139e6c1: and rax, rdi
    rax = t128;

    // 0x18139e6c4: add rax, rax
    rax = t129;

    // 0x18139e6c7: mov rcx, rdx
    rcx = v6608;

    // 0x18139e6ca: sub rdx, rax
    rdx = t130;

    // 0x18139e6cd: mov rax, r10
    rax = v6408;

    // 0x18139e6d0: shr r10, 0x24
    r10 = t131;

    // 0x18139e6d4: mov ebx, r9d
    rbx = t132;

    // 0x18139e6d7: shl r9d, 0x18
    r9 = t133;

    // 0x18139e6db: or r10d, r9d
    r10 = t134;

    // 0x18139e6de: mov r9, rdi
    r9 = v6601;

    // 0x18139e6e1: mov r11, rdi
    r11 = v6601;

    // 0x18139e6e4: shr rdi, 0x24
    rdi = t135;

    // 0x18139e6e8: and edi, r10d
    rdi = t136;

    // 0x18139e6eb: shr rax, 0x25
    rax = t137;

    // 0x18139e6ef: shl ebx, 0x17
    rbx = t138;

    // 0x18139e6f2: or eax, ebx
    rax = t139;

    // 0x18139e6fe: and r9, r10
    r9 = t140;

    // 0x18139e701: and rcx, r10
    rcx = t141;

    // 0x18139e704: shr r11, 0x25
    r11 = t142;

    // 0x18139e70b: adc eax, r11d
    rax = t143;

    // 0x18139e70e: and rdx, r10
    rdx = t144;

    // 0x18139e714: sbb eax, edi
    rax = t145;

    // 0x18139e716: mov rcx, rax
    rcx = v6761;

    // 0x18139e719: shl rcx, 0x25
    rcx = t146;

    // 0x18139e71d: or rcx, rdx
    rcx = t147;

    // 0x18139e720: mov r9, rcx
    r9 = v6778;

    // 0x18139e728: and r9, rdi
    r9 = t148;

    // 0x18139e72b: mov rbx, r9
    rbx = v6789;

    // 0x18139e72e: imul rbx, r13
    rbx = t149;

    // 0x18139e732: mov rdx, r9
    rdx = v6789;

    // 0x18139e739: imul rdx, rsi
    rdx = t150;

    // 0x18139e73d: mov r11, rdx
    r11 = v6815;

    // 0x18139e740: shl r11, 0x1e
    r11 = t151;

    // 0x18139e744: add r11, rbx
    r11 = t152;

    // 0x18139e747: shr rcx, 0x1e
    rcx = t153;

    // 0x18139e74b: and rcx, rdi
    rcx = t154;

    // 0x18139e74e: mov r10, rcx
    r10 = v6843;

    // 0x18139e751: imul r10, r13
    r10 = t155;

    // 0x18139e755: mov rdi, r10
    rdi = v6852;

    // 0x18139e758: shl rdi, 0x1e
    rdi = t156;

    // 0x18139e75c: add rdi, r11
    rdi = t157;

    // 0x18139e769: and r11, r14
    r11 = t158;

    // 0x18139e76c: and rdi, r14
    rdi = t159;

    // 0x18139e76f: imul ecx, esi
    rcx = t160;

    // 0x18139e772: imul r9d, r8d
    r9 = t161;

    // 0x18139e776: shr eax, 0x17
    rax = t162;

    // 0x18139e779: and eax, 0xf
    rax = t163;

    // 0x18139e77c: imul eax, r13d
    rax = t164;

    // 0x18139e780: shr rdx, 0x1e
    rdx = t165;

    // 0x18139e784: shr r10, 0x1e
    r10 = t166;

    // 0x18139e78e: seta r14b
    r14 = t167;

    // 0x18139e797: seta bl
    rbx = t168;

    // 0x18139e79a: add eax, r9d
    rax = t169;

    // 0x18139e79d: add eax, ecx
    rax = t170;

    // 0x18139e79f: add edx, eax
    rdx = t171;

    // 0x18139e7a1: add r10d, edx
    r10 = t172;

    // 0x18139e7a4: add r14d, r10d
    r14 = t173;

    // 0x18139e7a7: add ebx, r14d
    rbx = t174;

    // 0x18139e7aa: shl rbx, 0x3c
    rbx = t175;

    // 0x18139e7ae: or rbx, rdi
    rbx = t176;

    // 0x18139e7c2: imul rax, qword ptr [rbp - 0x50]
    rax = t177;

    // 0x18139e7d1: imul rcx, rbx
    rcx = t178;

    // 0x18139e7d5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4209;

    // 0x18139e7d9: add rdx, r12
    rdx = v7059;

    // 0x18139e7dc: sub rcx, rdx
    rcx = t179;

    // 0x18139e7df: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5939;

    // 0x18139e7e7: sub rax, rdx
    rax = t180;

    // 0x18139e7ea: add rdx, rcx
    rdx = v7061;

    // 0x18139e7ed: sub rax, rcx
    rax = v7083;

    // 0x18139e7f0: add rcx, r12
    rcx = v6195;

    // 0x18139e7f3: mov r9, qword ptr [rbp - 0x38]
    r9 = v6140;

    // 0x18139e7f7: sub r9, rcx
    r9 = v7115;

    // 0x18139e7fa: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5904;

    // 0x18139e802: add rdx, rax
    rdx = v7091;

    // 0x18139e805: sub r9, rax
    r9 = v7117;

    // 0x18139e808: mov r8, qword ptr [rbp - 0x48]
    r8 = v3706;

    // 0x18139e810: add r9, rdx
    r9 = v7131;

    // 0x18139e817: mov rax, qword ptr [rbp - 0xa0]
    rax = v4609;

    // 0x18139e81e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4278;

    // 0x18139e825: sub rax, rcx
    rax = v7172;

    // 0x18139e82d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4144;

    // 0x18139e831: sub rdx, rcx
    rdx = v7188;

    // 0x18139e834: add rcx, rax
    rcx = v7184;

    // 0x18139e837: sub rdx, rax
    rdx = v7190;

    // 0x18139e83a: mov r9, rdx
    r9 = v7206;

    // 0x18139e83d: mov rax, rdi
    rax = v7077;

    // 0x18139e840: or rax, rsi
    rax = v7125;

    // 0x18139e843: mov rdx, rax
    rdx = v7218;

    // 0x18139e846: mov rbx, rax
    rbx = v7218;

    // 0x18139e84d: or rdx, r8
    rdx = v7147;

    // 0x18139e850: or rdx, qword ptr [rbp - 0x30]
    rdx = v6159;

    // 0x18139e858: add rdx, rcx
    rdx = v7198;

    // 0x18139e873: mov r9, rax
    r9 = v7286;

    // 0x18139e884: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4157;

    // 0x18139e888: imul rax, rdi
    rax = t181;

    // 0x18139e88c: mov r8, qword ptr [rbp - 0x88]
    r8 = v4915;

    // 0x18139e893: mov rcx, r8
    rcx = v7315;

    // 0x18139e899: add rcx, rcx
    rcx = v7319;

    // 0x18139e89c: lea rdx, [r8 + rax]
    rdx = v7311;

    // 0x18139e8a0: mov r14, r8
    r14 = v7315;

    // 0x18139e8a3: mov rsi, rdx
    rsi = v7334;

    // 0x18139e8a6: sub rdx, rcx
    rdx = v7334;

    // 0x18139e8b6: lea r11, [r10 + rdi]
    r11 = t182;

    // 0x18139e8c2: sub r10, r11
    r10 = v7350;

    // 0x18139e8c5: mov rdi, r8
    rdi = v7315;

    // 0x18139e8cc: lea r9, [r10 + rax]
    r9 = t183;

    // 0x18139e8d0: mov r8, rax
    r8 = v7311;

    // 0x18139e8d3: mov rcx, rax
    rcx = v7311;

    // 0x18139e8d6: shr rax, 0x24
    rax = t184;

    // 0x18139e8ee: and r8, r9
    r8 = t185;

    // 0x18139e8f1: and rsi, r9
    rsi = t186;

    // 0x18139e8f4: mov rdi, r14
    rdi = v7336;

    // 0x18139e8fb: shr rcx, 0x25
    rcx = t187;

    // 0x18139e902: adc ecx, edi
    rcx = t188;

    // 0x18139e904: and rdx, r9
    rdx = t189;

    // 0x18139e90a: sbb ecx, eax
    rcx = t188;

    // 0x18139e90c: mov rsi, rcx
    rsi = v7480;

    // 0x18139e90f: shl rsi, 0x25
    rsi = t190;

    // 0x18139e913: or rsi, rdx
    rsi = t191;

    // 0x18139e916: mov rdi, rsi
    rdi = v7497;

    // 0x18139e91e: and rdi, rax
    rdi = t192;

    // 0x18139e921: mov rbx, rdi
    rbx = v7508;

    // 0x18139e924: imul rbx, r13
    rbx = t193;

    // 0x18139e928: shr rsi, 0x1e
    rsi = t194;

    // 0x18139e92c: and rsi, rax
    rsi = t195;

    // 0x18139e92f: mov rdx, rsi
    rdx = v7528;

    // 0x18139e932: imul rdx, r13
    rdx = t196;

    // 0x18139e936: mov r12, rdx
    r12 = v7537;

    // 0x18139e939: shl r12, 0x1e
    r12 = t197;

    // 0x18139e93d: mov r14, rdi
    r14 = v7508;

    // 0x18139e940: mov r8, qword ptr [rbp - 0x78]
    r8 = v6341;

    // 0x18139e944: imul r14, r8
    r14 = t198;

    // 0x18139e948: mov rax, r14
    rax = v7554;

    // 0x18139e94b: shl rax, 0x1e
    rax = t199;

    // 0x18139e94f: add rax, rbx
    rax = t200;

    // 0x18139e952: mov r9, rax
    r9 = v7567;

    // 0x18139e955: add rax, r12
    rax = t201;

    // 0x18139e958: mov r15, qword ptr [rbp - 0x18]
    r15 = v6415;

    // 0x18139e95c: imul rdi, r15
    rdi = t202;

    // 0x18139e960: shr ecx, 0x17
    rcx = t203;

    // 0x18139e963: and ecx, 0xf
    rcx = t204;

    // 0x18139e966: imul rcx, r13
    rcx = t205;

    // 0x18139e96a: add rcx, rdi
    rcx = t206;

    // 0x18139e96d: imul rsi, r8
    rsi = t207;

    // 0x18139e971: add rsi, rcx
    rsi = t208;

    // 0x18139e974: shr rdx, 0x1e
    rdx = t209;

    // 0x18139e978: add rdx, rsi
    rdx = t210;

    // 0x18139e97b: shr r14, 0x1e
    r14 = t211;

    // 0x18139e97f: add r14, rdx
    r14 = t212;

    // 0x18139e98c: and r9, rcx
    r9 = t213;

    // 0x18139e98f: mov rdi, rax
    rdi = v7577;

    // 0x18139e992: and rdi, rcx
    rdi = t214;

    // 0x18139e995: mov rsi, rax
    rsi = v7577;

    // 0x18139e9a2: and rsi, r12
    rsi = t215;

    // 0x18139e9aa: seta dl
    rdx = t216;

    // 0x18139e9b0: adc rdx, r14
    rdx = t217;

    // 0x18139e9b3: mov ebx, edx
    rbx = t218;

    // 0x18139e9b5: and bl, 0xf
    rbx = t219;

    // 0x18139e9b8: mov r14, rdx
    r14 = v7715;

    // 0x18139e9bb: shl r14, 0x3c
    r14 = t220;

    // 0x18139e9bf: or r14, rdi
    r14 = t221;

    // 0x18139e9c5: shr r14, cl
    r14 = t222;

    // 0x18139e9c8: mov ecx, ebx
    rcx = t223;

    // 0x18139e9ca: shr r14, cl
    r14 = t224;

    // 0x18139e9cd: lea rcx, [r14 + rax]
    rcx = t225;

    // 0x18139e9d1: and rax, r14
    rax = t226;

    // 0x18139e9d4: add rax, rax
    rax = t227;

    // 0x18139e9d7: mov r8, rcx
    r8 = v7768;

    // 0x18139e9da: sub rcx, rax
    rcx = t228;

    // 0x18139e9dd: mov rax, rdi
    rax = v7672;

    // 0x18139e9e0: shr rdi, 0x24
    rdi = t229;

    // 0x18139e9e4: mov ebx, edx
    rbx = t230;

    // 0x18139e9e6: shl edx, 0x18
    rdx = t231;

    // 0x18139e9e9: or edi, edx
    rdi = t232;

    // 0x18139e9eb: mov rdx, r14
    rdx = v7761;

    // 0x18139e9ee: shr r14, 0x24
    r14 = t233;

    // 0x18139e9f2: and r14d, edi
    r14 = t234;

    // 0x18139e9f5: shr rax, 0x25
    rax = t235;

    // 0x18139e9f9: shl ebx, 0x17
    rbx = t236;

    // 0x18139e9fc: or eax, ebx
    rax = t237;

    // 0x18139e9fe: and r8, r12
    r8 = t238;

    // 0x18139ea01: shr rdx, 0x25
    rdx = t239;

    // 0x18139ea08: adc eax, edx
    rax = t240;

    // 0x18139ea0a: and rcx, r12
    rcx = t241;

    // 0x18139ea10: sbb eax, r14d
    rax = t242;

    // 0x18139ea13: mov rdx, rax
    rdx = v7910;

    // 0x18139ea16: shl rdx, 0x25
    rdx = t243;

    // 0x18139ea1a: or rdx, rcx
    rdx = t244;

    // 0x18139ea1d: mov rbx, rdx
    rbx = v7927;

    // 0x18139ea25: and rbx, rcx
    rbx = t245;

    // 0x18139ea28: mov rdi, rbx
    rdi = v7938;

    // 0x18139ea2b: imul rdi, r13
    rdi = t246;

    // 0x18139ea2f: mov rsi, rbx
    rsi = v7938;

    // 0x18139ea32: mov r9, qword ptr [rbp - 0x78]
    r9 = v6341;

    // 0x18139ea36: imul rsi, r9
    rsi = t247;

    // 0x18139ea3a: mov r8, rsi
    r8 = v7955;

    // 0x18139ea3d: shl r8, 0x1e
    r8 = t248;

    // 0x18139ea41: shr rdx, 0x1e
    rdx = t249;

    // 0x18139ea45: and rdx, rcx
    rdx = t250;

    // 0x18139ea48: mov r14, rdx
    r14 = v7975;

    // 0x18139ea4b: imul r14, r13
    r14 = t251;

    // 0x18139ea4f: mov rcx, r14
    rcx = v7984;

    // 0x18139ea52: shl rcx, 0x1e
    rcx = t252;

    // 0x18139ea56: add rcx, rdi
    rcx = t253;

    // 0x18139ea59: mov r12, rcx
    r12 = v7997;

    // 0x18139ea5c: add rcx, r8
    rcx = t254;

    // 0x18139ea69: and r12, r8
    r12 = t255;

    // 0x18139ea6c: and rcx, r8
    rcx = t256;

    // 0x18139ea6f: imul ebx, r15d
    rbx = t257;

    // 0x18139ea73: imul edx, r9d
    rdx = t258;

    // 0x18139ea77: mov r15, r9
    r15 = v7953;

    // 0x18139ea7a: shr eax, 0x17
    rax = t259;

    // 0x18139ea7d: and eax, 0xf
    rax = t260;

    // 0x18139ea80: imul eax, r13d
    rax = t261;

    // 0x18139ea84: shr rsi, 0x1e
    rsi = t262;

    // 0x18139ea88: shr r14, 0x1e
    r14 = t263;

    // 0x18139ea92: seta r8b
    r8 = t264;

    // 0x18139ea9b: seta dil
    rdi = t265;

    // 0x18139ea9f: add eax, ebx
    rax = t266;

    // 0x18139eaa1: add eax, edx
    rax = t267;

    // 0x18139eaa3: add esi, eax
    rsi = t268;

    // 0x18139eaa5: add r14d, esi
    r14 = t269;

    // 0x18139eaa8: add r8d, r14d
    r8 = t270;

    // 0x18139eaab: add edi, r8d
    rdi = t271;

    // 0x18139eaae: shl rdi, 0x3c
    rdi = t272;

    // 0x18139eab2: or rdi, rcx
    rdi = t273;

    // 0x18139eabf: imul rax, rdi
    rax = t274;

    // 0x18139eac3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7401;

    // 0x18139eac7: sub r10, rcx
    r10 = v7364;

    // 0x18139eaca: add r10, rax
    r10 = t275;

    // 0x18139eacd: add r11, qword ptr [rbp - 0x28]
    r11 = v7286;

    // 0x18139ead1: add r11, rcx
    r11 = v8204;

    // 0x18139eae1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3706;

    // 0x18139eae9: add rax, r10
    rax = v8222;

    // 0x18139eafe: imul rax, rdi
    rax = t276;

    // 0x18139eb02: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4170;

    // 0x18139eb06: sub rax, rcx
    rax = v8259;

    // 0x18139eb12: sub rsi, rax
    rsi = v8277;

    // 0x18139eb1a: add rsi, rax
    rsi = v8273;

    // 0x18139eb1d: add rcx, rsi
    rcx = v8293;

    // 0x18139eb27: add rsi, rcx
    rsi = v8301;

    // 0x18139eb38: imul rax, qword ptr [rbp - 0x98]
    rax = t277;

    // 0x18139eb40: mov r9, qword ptr [rbp - 0x70]
    r9 = v4263;

    // 0x18139eb44: mov rcx, r9
    rcx = v8346;

    // 0x18139eb4a: add rcx, rcx
    rcx = v8350;

    // 0x18139eb4d: lea rdx, [r9 + rax]
    rdx = v8342;

    // 0x18139eb51: mov rsi, rdx
    rsi = v8365;

    // 0x18139eb54: sub rdx, rcx
    rdx = v8365;

    // 0x18139eb57: mov rdi, r9
    rdi = v8346;

    // 0x18139eb5a: mov r8, r9
    r8 = v8346;

    // 0x18139eb61: mov rcx, rax
    rcx = v8342;

    // 0x18139eb64: shr rax, 0x24
    rax = t278;

    // 0x18139eb78: and rsi, r9
    rsi = t279;

    // 0x18139eb7f: shr rcx, 0x25
    rcx = t280;

    // 0x18139eb86: adc ecx, r8d
    rcx = t281;

    // 0x18139eb89: and rdx, r9
    rdx = t282;

    // 0x18139eb8f: sbb ecx, eax
    rcx = t281;

    // 0x18139eb91: mov rsi, rcx
    rsi = v8466;

    // 0x18139eb94: shl rsi, 0x25
    rsi = t283;

    // 0x18139eb98: or rsi, rdx
    rsi = t284;

    // 0x18139eb9b: mov r8, rsi
    r8 = v8483;

    // 0x18139eba3: and r8, rax
    r8 = t285;

    // 0x18139eba6: mov rdx, r8
    rdx = v8494;

    // 0x18139eba9: imul rdx, r13
    rdx = t286;

    // 0x18139ebad: shr rsi, 0x1e
    rsi = t287;

    // 0x18139ebb1: and rsi, rax
    rsi = t288;

    // 0x18139ebba: mov rdi, rsi
    rdi = v8514;

    // 0x18139ebbd: imul rdi, r13
    rdi = t289;

    // 0x18139ebc1: mov r9, rdi
    r9 = v8525;

    // 0x18139ebc4: shl r9, 0x1e
    r9 = t290;

    // 0x18139ebc8: mov r10, r8
    r10 = v8494;

    // 0x18139ebcb: mov r14, r15
    r14 = v8041;

    // 0x18139ebce: imul r10, r15
    r10 = t291;

    // 0x18139ebd2: mov rax, r10
    rax = v8542;

    // 0x18139ebd5: shl rax, 0x1e
    rax = t292;

    // 0x18139ebd9: add rax, rdx
    rax = t293;

    // 0x18139ebdc: mov r11, rax
    r11 = v8555;

    // 0x18139ebdf: add rax, r9
    rax = t294;

    // 0x18139ebe2: mov r15, qword ptr [rbp - 0x18]
    r15 = v6415;

    // 0x18139ebe6: imul r8, r15
    r8 = t295;

    // 0x18139ebea: shr ecx, 0x17
    rcx = t296;

    // 0x18139ebed: and ecx, 0xf
    rcx = t297;

    // 0x18139ebf0: imul rcx, r13
    rcx = t298;

    // 0x18139ebf4: add rcx, r8
    rcx = t299;

    // 0x18139ebf7: imul rsi, r14
    rsi = t300;

    // 0x18139ebfb: add rsi, rcx
    rsi = t301;

    // 0x18139ebfe: shr rdi, 0x1e
    rdi = t302;

    // 0x18139ec02: add rdi, rsi
    rdi = t303;

    // 0x18139ec05: shr r10, 0x1e
    r10 = t304;

    // 0x18139ec09: add r10, rdi
    r10 = t305;

    // 0x18139ec16: and r11, rcx
    r11 = t306;

    // 0x18139ec19: mov rdi, rax
    rdi = v8565;

    // 0x18139ec1c: and rdi, rcx
    rdi = t307;

    // 0x18139ec25: seta r8b
    r8 = t308;

    // 0x18139ec2c: adc r8, r10
    r8 = t309;

    // 0x18139ec2f: mov edx, r8d
    rdx = t310;

    // 0x18139ec32: and dl, 0xf
    rdx = t311;

    // 0x18139ec35: mov rsi, r8
    rsi = v8692;

    // 0x18139ec38: shl rsi, 0x3c
    rsi = t312;

    // 0x18139ec3c: or rsi, rdi
    rsi = t313;

    // 0x18139ec42: shr rsi, cl
    rsi = t314;

    // 0x18139ec45: mov ecx, edx
    rcx = t315;

    // 0x18139ec47: shr rsi, cl
    rsi = t316;

    // 0x18139ec4a: lea rcx, [rsi + rax]
    rcx = t317;

    // 0x18139ec4e: and rax, rsi
    rax = t318;

    // 0x18139ec51: add rax, rax
    rax = t319;

    // 0x18139ec54: mov rdx, rcx
    rdx = v8745;

    // 0x18139ec57: sub rcx, rax
    rcx = t320;

    // 0x18139ec5a: mov rax, rdi
    rax = v8660;

    // 0x18139ec5d: shr rdi, 0x24
    rdi = t321;

    // 0x18139ec61: mov ebx, r8d
    rbx = t322;

    // 0x18139ec64: shl r8d, 0x18
    r8 = t323;

    // 0x18139ec68: or edi, r8d
    rdi = t324;

    // 0x18139ec6b: mov r8, rsi
    r8 = v8738;

    // 0x18139ec6e: mov r9, rsi
    r9 = v8738;

    // 0x18139ec71: shr rsi, 0x24
    rsi = t325;

    // 0x18139ec75: and esi, edi
    rsi = t326;

    // 0x18139ec77: shr rax, 0x25
    rax = t327;

    // 0x18139ec7b: shl ebx, 0x17
    rbx = t328;

    // 0x18139ec7e: or eax, ebx
    rax = t329;

    // 0x18139ec8a: and r8, rdi
    r8 = t330;

    // 0x18139ec8d: and rdx, rdi
    rdx = t331;

    // 0x18139ec90: shr r9, 0x25
    r9 = t332;

    // 0x18139ec97: adc eax, r9d
    rax = t333;

    // 0x18139ec9a: and rcx, rdi
    rcx = t334;

    // 0x18139eca0: sbb eax, esi
    rax = t335;

    // 0x18139eca2: mov rdx, rax
    rdx = v8898;

    // 0x18139eca5: shl rdx, 0x25
    rdx = t336;

    // 0x18139eca9: or rdx, rcx
    rdx = t337;

    // 0x18139ecac: mov rdi, rdx
    rdi = v8915;

    // 0x18139ecaf: and rdi, r12
    rdi = t338;

    // 0x18139ecb2: mov r10, rdi
    r10 = v8924;

    // 0x18139ecb5: imul r10, r13
    r10 = t339;

    // 0x18139ecb9: mov rsi, rdi
    rsi = v8924;

    // 0x18139ecbc: imul rsi, r14
    rsi = t340;

    // 0x18139ecc0: mov r9, rsi
    r9 = v8939;

    // 0x18139ecc3: shl r9, 0x1e
    r9 = t341;

    // 0x18139ecc7: shr rdx, 0x1e
    rdx = t342;

    // 0x18139eccb: and rdx, r12
    rdx = t343;

    // 0x18139ecce: mov r8, rdx
    r8 = v8959;

    // 0x18139ecd1: imul r8, r13
    r8 = t344;

    // 0x18139ecd5: mov rcx, r8
    rcx = v8968;

    // 0x18139ecd8: shl rcx, 0x1e
    rcx = t345;

    // 0x18139ecdc: add rcx, r10
    rcx = t346;

    // 0x18139ecdf: mov rbx, rcx
    rbx = v8981;

    // 0x18139ece2: add rcx, r9
    rcx = t347;

    // 0x18139ecef: and rbx, r9
    rbx = t348;

    // 0x18139ecf2: and rcx, r9
    rcx = t349;

    // 0x18139ecf5: imul edi, r15d
    rdi = t350;

    // 0x18139ecf9: imul edx, r14d
    rdx = t351;

    // 0x18139ecfd: shr eax, 0x17
    rax = t352;

    // 0x18139ed00: and eax, 0xf
    rax = t353;

    // 0x18139ed03: imul eax, r13d
    rax = t354;

    // 0x18139ed07: shr rsi, 0x1e
    rsi = t355;

    // 0x18139ed0b: shr r8, 0x1e
    r8 = t356;

    // 0x18139ed15: seta r9b
    r9 = t357;

    // 0x18139ed1f: seta r10b
    r10 = t358;

    // 0x18139ed23: add eax, edi
    rax = t359;

    // 0x18139ed25: add eax, edx
    rax = t360;

    // 0x18139ed27: add esi, eax
    rsi = t361;

    // 0x18139ed29: add r8d, esi
    r8 = t362;

    // 0x18139ed2c: add r9d, r8d
    r9 = t363;

    // 0x18139ed2f: add r10d, r9d
    r10 = t364;

    // 0x18139ed32: shl r10, 0x3c
    r10 = t365;

    // 0x18139ed36: or r10, rcx
    r10 = t366;

    // 0x18139ed43: imul rax, r10
    rax = t367;

    // 0x18139ed4b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4183;

    // 0x18139ed52: sub rax, rdx
    rax = t368;

    // 0x18139ed64: imul rcx, rdx
    rcx = t369;

    // 0x18139ed72: imul r11, r10
    r11 = t370;

    // 0x18139ed76: sub r11, rdx
    r11 = t371;

    // 0x18139ed79: add rdx, rax
    rdx = v9179;

    // 0x18139ed7c: sub rcx, rax
    rcx = v9195;

    // 0x18139ed7f: sub r11, rax
    r11 = v9205;

    // 0x18139ed87: add rdx, rcx
    rdx = v9213;

    // 0x18139ed8a: sub r11, rcx
    r11 = v9229;

    // 0x18139ed92: add r11, rdx
    r11 = v9241;

    // 0x18139edaa: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4250;

    // 0x18139edb1: mov rcx, rsi
    rcx = v9282;

    // 0x18139edb7: add rcx, rcx
    rcx = v9286;

    // 0x18139edbe: mov rdi, rdx
    rdi = v9301;

    // 0x18139edc1: sub rdx, rcx
    rdx = v9301;

    // 0x18139edc4: mov rcx, rsi
    rcx = v9282;

    // 0x18139edcb: mov r9, rsi
    r9 = v9315;

    // 0x18139edce: mov r8, rax
    r8 = v9278;

    // 0x18139edd1: mov rsi, rax
    rsi = v9278;

    // 0x18139ee00: mov rcx, rsi
    rcx = v9403;

    // 0x18139ee07: or rcx, rdx
    rcx = v9388;

    // 0x18139ee0a: mov rax, rcx
    rax = v9420;

    // 0x18139ee15: mov rbx, rax
    rbx = v9431;

    // 0x18139ee23: mov r9, rcx
    r9 = v9451;

    // 0x18139ee2a: mov r8, r9
    r8 = v9460;

    // 0x18139ee31: add r8, rbx
    r8 = v9440;

    // 0x18139ee34: mov r15, rax
    r15 = v9431;

    // 0x18139ee37: mov rdx, r14
    rdx = v8540;

    // 0x18139ee3e: mov rdi, r15
    rdi = v9485;

    // 0x18139ee45: add rdi, r8
    rdi = v9473;

    // 0x18139ee55: mov r14, rdi
    r14 = v9498;

    // 0x18139ee5b: mov r10, rdi
    r10 = v9498;

    // 0x18139ee8e: add rsi, rax
    rsi = v9539;

    // 0x18139ee91: add rsi, rcx
    rsi = v9535;

    // 0x18139ee94: add rsi, r15
    rsi = v9561;

    // 0x18139ee97: add rsi, r9
    rsi = v9568;

    // 0x18139eeba: mov rax, rsi
    rax = v9632;

    // 0x18139eec1: or rax, r14
    rax = v9517;

    // 0x18139eed6: add rdi, rdi
    rdi = v9734;

    // 0x18139eed9: mov rbx, rdx
    rbx = v9732;

    // 0x18139eedc: sub rdx, rdi
    rdx = v9732;

    // 0x18139eedf: mov rcx, r14
    rcx = v9517;

    // 0x18139eeee: mov rsi, rax
    rsi = v9725;

    // 0x18139ef1a: mov r10, rdi
    r10 = v9821;

    // 0x18139ef22: mov rax, rcx
    rax = v9870;

    // 0x18139ef29: or rax, rdx
    rax = v9853;

    // 0x18139ef2c: mov rdx, rax
    rdx = v9887;

    // 0x18139ef3e: mov rsi, rdx
    rsi = v9898;

    // 0x18139ef53: mov r8, qword ptr [rbp - 0x78]
    r8 = v6341;

    // 0x18139ef5f: mov r9, r8
    r9 = v9953;

    // 0x18139ef66: add r9, rsi
    r9 = v9921;

    // 0x18139ef69: mov rdi, r13
    rdi = v9943;

    // 0x18139ef70: add rdi, r9
    rdi = v9966;

    // 0x18139efb2: or rcx, rdi
    rcx = v10000;

    // 0x18139efc7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x18139efce: sub rax, rsi
    rax = t372;

    // 0x18139efd1: mov r12, qword ptr [rbp - 0x10]
    r12 = v5939;

    // 0x18139efd9: imul rdx, rsi
    rdx = t373;

    // 0x18139efdd: sub rdx, rax
    rdx = v10145;

    // 0x18139efe0: mov r14, qword ptr [rbp - 0x20]
    r14 = v5904;

    // 0x18139efe8: add rdx, rax
    rdx = v10141;

    // 0x18139efeb: add rsi, rdx
    rsi = v10129;

    // 0x18139eff1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3706;

    // 0x18139eff9: add rdx, rsi
    rdx = v10171;

    // 0x18139effc: mov rax, qword ptr [rbp - 0x150]
    rax = v2794;

    // 0x18139f003: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4915;

    // 0x18139f00a: sub rax, rsi
    rax = v10201;

    // 0x18139f015: add rax, rsi
    rax = v10203;

    // 0x18139f018: mov rdi, rax
    rdi = v10217;

    // 0x18139f01b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3128;

    // 0x18139f022: mov rax, rsi
    rax = v10227;

    // 0x18139f025: add rsi, 0x20
    rsi = t374;

    // 0x18139f029: and rsi, r10
    rsi = t375;

    // 0x18139f02c: sub rax, rdi
    rax = v10229;

    // 0x18139f02f: mov r13, qword ptr [rbp - 0x58]
    r13 = v7218;

    // 0x18139f03b: mov r8, qword ptr [rbp - 0x108]
    r8 = v3824;

    // 0x18139f042: adc r8d, 0
    r8 = t376;

    // 0x18139f046: shl r8, 0x25
    r8 = t377;

    // 0x18139f04a: or r8, rsi
    r8 = t378;

    // 0x18139f057: imul rsi, r8
    rsi = t379;

    // 0x18139f05b: sub rsi, rdi
    rsi = v10295;

    // 0x18139f05e: sub rsi, rax
    rsi = v10299;

    // 0x18139f061: add rax, rdi
    rax = v10225;

    // 0x18139f068: add rax, rsi
    rax = v10323;

    // 0x18139f079: imul rdi, qword ptr [rbp - 0x70]
    rdi = t380;

    // 0x18139f07e: mov r8, qword ptr [rbp - 0x40]
    r8 = v4209;

    // 0x18139f082: sub rdi, r8
    rdi = t381;

    // 0x18139f089: imul rsi, r8
    rsi = t382;

    // 0x18139f08d: sub rsi, rdi
    rsi = v10357;

    // 0x18139f094: mov r15, r14
    r15 = v10157;

    // 0x18139f097: add rsi, rdi
    rsi = v10353;

    // 0x18139f09a: add r8, rsi
    r8 = v10343;

    // 0x18139f0a4: add rsi, r8
    rsi = v10383;

    // 0x18139f0b1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7029;

    // 0x18139f0b8: imul rdi, r9
    rdi = t383;

    // 0x18139f0c6: imul r8, r9
    r8 = t384;

    // 0x18139f0ca: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4222;

    // 0x18139f0d1: sub rdi, r10
    rdi = t385;

    // 0x18139f0e2: imul r9, r10
    r9 = t386;

    // 0x18139f0e6: sub r8, r10
    r8 = t387;

    // 0x18139f0e9: add r10, rdi
    r10 = v10425;

    // 0x18139f0ec: sub r9, rdi
    r9 = v10441;

    // 0x18139f0ef: sub r8, rdi
    r8 = v10445;

    // 0x18139f0f6: add r10, r9
    r10 = v10453;

    // 0x18139f0f9: sub r8, r9
    r8 = v10469;

    // 0x18139f100: add r8, r10
    r8 = v10481;

    // 0x18139f114: mov r10, qword ptr [rbp - 0x118]
    r10 = v4716;

    // 0x18139f11b: or r10, qword ptr [rbp - 0x120]
    r10 = v4558;

    // 0x18139f122: mov r9, qword ptr [rbp - 0x160]
    r9 = v3197;

    // 0x18139f129: add r9, rdi
    r9 = v10511;

    // 0x18139f12c: or r10, qword ptr [rbp - 0x130]
    r10 = v4518;

    // 0x18139f133: mov r12, qword ptr [rbp - 0x138]
    r12 = v3373;

    // 0x18139f13a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6044;

    // 0x18139f145: mov r10, qword ptr [rbp - 0x140]
    r10 = v3805;

    // 0x18139f151: mov r10, qword ptr [rbp - 0x38]
    r10 = v7153;

    // 0x18139f15a: mov r10, qword ptr [rbp - 0x50]
    r10 = v7258;

    // 0x18139f163: mov r10, qword ptr [rbp - 0x28]
    r10 = v8236;

    // 0x18139f16f: mov r10, qword ptr [rbp - 0x68]
    r10 = v8321;

    // 0x18139f1ac: or rax, qword ptr [rbp - 0xe0]
    rax = v10689;

    // 0x18139f1b3: imul rax, r9
    rax = v10530;

    // 0x18139f1b7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3285;

    // 0x18139f1c9: mov rsi, rdx
    rsi = v10711;

    // 0x18139f1da: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3212;

    // 0x18139f1e1: add rsi, rdi
    rsi = v10511;

    // 0x18139f1f4: mov r8, r13
    r8 = v10254;

    // 0x18139f1fb: sub rdx, rsi
    rdx = v10753;

    // 0x18139f1fe: add rax, rsi
    rax = v10771;

    // 0x18139f205: add rax, rdx
    rax = v10791;

    // 0x18139f21a: mov r11, qword ptr [rbp - 0x110]
    r11 = v5254;

    // 0x18139f22f: add rax, rdx
    rax = v10822;

    // 0x18139f237: sub rdx, rax
    rdx = v10818;

    // 0x18139f244: add rsi, rdx
    rsi = v10844;

    // 0x18139f24c: sub rdx, rsi
    rdx = v10836;

    // 0x18139f259: add rdi, rdx
    rdi = v10866;

    // 0x18139f260: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4235;

    // 0x18139f287: add r13, r10
    r13 = v10880;

    // 0x18139f28a: sub r9, r10
    r9 = v10894;

    // 0x18139f29b: add r8, r9
    r8 = v10906;

    // 0x18139f2a2: add r8, r13
    r8 = v10898;

    // 0x18139f2b7: mov r10, qword ptr [rbp - 0x148]
    r10 = v4131;

    // 0x18139f2c6: add rcx, r10
    rcx = v10953;

    // 0x18139f2c9: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5880;

    // 0x18139f2d0: sub r9, rcx
    r9 = t388;

    // 0x18139f2dd: add r8, r9
    r8 = t389;

    // 0x18139f2e4: add r8, rcx
    r8 = v10967;

    // 0x18139f30c: add r9, rcx
    r9 = v11027;

    // 0x18139f325: sub rdx, rdi
    rdx = v10858;

    // 0x18139f332: add rdx, r8
    rdx = v11072;

    // 0x18139f340: add rcx, r10
    rcx = v10953;

    // 0x18139f343: add rcx, rax
    rcx = v11094;

    // 0x18139f346: add rcx, rsi
    rcx = v11102;

    // 0x18139f349: add rcx, rdi
    rcx = v11110;

    // 0x18139f34c: add rcx, rdx
    rcx = v11118;

    // 0x18139f366: pop rbp
    rbp = v2057;

    // 0x1803c78f9: mov rsp, r12
    rsp = v10545;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10560;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10573;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10586;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10599;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10612;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9261;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10193;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10327;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10403;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10501;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10795;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10932;

    // 0x180019c50: mov r15, r8
    r15 = v11184;

    // 0x180019c53: mov rbp, rdx
    rbp = v11194;

    // 0x180019c56: mov rsi, rcx
    rsi = v11192;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4346;

    // 0x180019c6b: mov rdi, r9
    rdi = v11206;

    // 0x180019c72: mov r8, rdi
    r8 = v11372;

    // 0x180019c79: mov rcx, rdi
    rcx = v11372;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v11411;

    // 0x180019c97: sub rcx, r12
    rcx = v11413;

    // 0x180019ca3: xor rdi, r8
    rdi = v11372;

    // 0x180019caa: xor rdi, r9
    rdi = v11439;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v11409;

    // 0x180019cb8: sub rcx, r13
    rcx = v11463;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v11366;

    // 0x180019cc4: sub rax, r13
    rax = v11411;

    // 0x180019cdf: xor r15, rcx
    r15 = v11500;

    // 0x180019ce7: mov rbp, rax
    rbp = v11486;

    // 0x180019d08: xor rdx, rcx
    rdx = v11537;

    // 0x180019d0b: mov rcx, rdx
    rcx = v11539;

    // 0x180019d0e: xor rcx, rbp
    rcx = v11546;

    // 0x180019d11: add rbp, rax
    rbp = v11486;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v11484;

    // 0x180019d23: cmova rbp, rdx
    rbp = v11582;

    // 0x180019d44: xor rcx, r9
    rcx = v11600;

    // 0x180019d47: xor rcx, rax
    rcx = v11613;

    // 0x180019d54: imul rax, rdi
    rax = 0x0;

    // 0x180019d5f: sub r8, rax
    r8 = v11633;

    // 0x180019d62: mov rdx, rbp
    rdx = v11592;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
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
    *(uint8_t*)0x7fff001fee7f = t397;
    *(uint8_t*)0x7fff001fee7e = t398;
    *(uint8_t*)0x7fff001fee7d = t399;
    *(uint8_t*)0x7fff001fee7c = t400;
    *(uint8_t*)0x7fff001fee7b = t401;
    *(uint8_t*)0x7fff001fee7a = t402;
    *(uint8_t*)0x7fff001fee79 = t403;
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t418;
    *(uint8_t*)0x7fff001feec6 = t419;
    *(uint8_t*)0x7fff001feec5 = t420;
    *(uint8_t*)0x7fff001feec4 = t421;
    *(uint8_t*)0x7fff001feec3 = t422;
    *(uint8_t*)0x7fff001feec2 = t423;
    *(uint8_t*)0x7fff001feec1 = t424;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t425;
    *(uint8_t*)0x7fff001feee6 = t426;
    *(uint8_t*)0x7fff001feee5 = t427;
    *(uint8_t*)0x7fff001feee4 = t428;
    *(uint8_t*)0x7fff001feee3 = t429;
    *(uint8_t*)0x7fff001feee2 = t430;
    *(uint8_t*)0x7fff001feee1 = t431;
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
    *(uint8_t*)0x7fff001feeff = t432;
    *(uint8_t*)0x7fff001feefe = t433;
    *(uint8_t*)0x7fff001feefd = t434;
    *(uint8_t*)0x7fff001feefc = t435;
    *(uint8_t*)0x7fff001feefb = t436;
    *(uint8_t*)0x7fff001feefa = t437;
    *(uint8_t*)0x7fff001feef9 = t438;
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
    *(uint8_t*)0x7fff001fef0f = t439;
    *(uint8_t*)0x7fff001fef0e = t440;
    *(uint8_t*)0x7fff001fef0d = t441;
    *(uint8_t*)0x7fff001fef0c = t442;
    *(uint8_t*)0x7fff001fef0b = t443;
    *(uint8_t*)0x7fff001fef0a = t444;
    *(uint8_t*)0x7fff001fef09 = t445;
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
    *(uint8_t*)0x7fff001fef37 = t446;
    *(uint8_t*)0x7fff001fef36 = t447;
    *(uint8_t*)0x7fff001fef35 = t448;
    *(uint8_t*)0x7fff001fef34 = t449;
    *(uint8_t*)0x7fff001fef33 = t450;
    *(uint8_t*)0x7fff001fef32 = t451;
    *(uint8_t*)0x7fff001fef31 = t452;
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
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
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
    *(uint8_t*)0x7fff001fef7f = t460;
    *(uint8_t*)0x7fff001fef7e = t461;
    *(uint8_t*)0x7fff001fef7d = t462;
    *(uint8_t*)0x7fff001fef7c = t463;
    *(uint8_t*)0x7fff001fef7b = t464;
    *(uint8_t*)0x7fff001fef7a = t465;
    *(uint8_t*)0x7fff001fef79 = t466;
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
    *(uint8_t*)0x7fff001fefbf = t467;
    *(uint8_t*)0x7fff001fefbe = t468;
    *(uint8_t*)0x7fff001fefbd = t469;
    *(uint8_t*)0x7fff001fefbc = t470;
    *(uint8_t*)0x7fff001fefbb = t471;
    *(uint8_t*)0x7fff001fefba = t472;
    *(uint8_t*)0x7fff001fefb9 = t473;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a868b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dbaf15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dbaf26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18139da98: push rbp
    *(uint8_t*)0x7fff001fee37 = t467;
    *(uint8_t*)0x7fff001fee36 = t468;
    *(uint8_t*)0x7fff001fee35 = t469;
    *(uint8_t*)0x7fff001fee34 = t470;
    *(uint8_t*)0x7fff001fee33 = t471;
    *(uint8_t*)0x7fff001fee32 = t472;
    *(uint8_t*)0x7fff001fee31 = t473;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18139dab3: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t474;
    *(uint8_t*)0x7fff001fece6 = t475;
    *(uint8_t*)0x7fff001fece5 = t476;
    *(uint8_t*)0x7fff001fece4 = t477;
    *(uint8_t*)0x7fff001fece3 = t478;
    *(uint8_t*)0x7fff001fece2 = t479;
    *(uint8_t*)0x7fff001fece1 = t480;
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x18139dac2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x18139dad0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x87ea2080095b23c9;

    // 0x18139dae3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x87ea2080095b23ca;

    // 0x18139daec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x18139db58: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18139db84: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v3028;

    // 0x18139db92: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x18139dbf7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t502;
    *(uint8_t*)0x7fff001fedf6 = t503;
    *(uint8_t*)0x7fff001fedf5 = t504;
    *(uint8_t*)0x7fff001fedf4 = t505;
    *(uint8_t*)0x7fff001fedf3 = t506;
    *(uint8_t*)0x7fff001fedf2 = t507;
    *(uint8_t*)0x7fff001fedf1 = t508;
    *(uint64_t*)0x7fff001fedf0 = v3154;

    // 0x18139dc05: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3182;

    // 0x18139dc11: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3197;

    // 0x18139dc5e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1f;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v3257;

    // 0x18139dc65: cmp rdi, rax
    *(bytes<0>*)<sym> = v3257;

    // 0x18139dc6f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x7;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v3285;

    // 0x18139dc76: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18139dd11: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3212;

    // 0x18139ddb6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3706;

    // 0x18139ddca: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3749;

    // 0x18139ddd6: movzx eax, cl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x18139ddfb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t511;
    *(uint8_t*)0x7fff001fecf6 = t512;
    *(uint8_t*)0x7fff001fecf5 = t513;
    *(uint8_t*)0x7fff001fecf4 = t514;
    *(uint8_t*)0x7fff001fecf3 = t515;
    *(uint8_t*)0x7fff001fecf2 = t516;
    *(uint8_t*)0x7fff001fecf1 = t517;
    *(uint64_t*)0x7fff001fecf0 = v3805;

    // 0x18139de1d: cmp rcx, 8
    *(bytes<0>*)<sym> = t518;

    // 0x18139de21: mov eax, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x18139de24: adc eax, 0
    *(bytes<0>*)<sym> = t520;

    // 0x18139de4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfccc376c234237cf;

    // 0x18139de52: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18139de62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfccc376c234237d0;

    // 0x18139de8e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t521;
    *(uint8_t*)0x7fff001fed36 = t522;
    *(uint8_t*)0x7fff001fed35 = t523;
    *(uint8_t*)0x7fff001fed34 = t524;
    *(uint8_t*)0x7fff001fed33 = t525;
    *(uint8_t*)0x7fff001fed32 = t526;
    *(uint8_t*)0x7fff001fed31 = t527;
    *(uint64_t*)0x7fff001fed30 = v3128;

    // 0x18139de98: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t528;

    // 0x18139de9c: mov edi, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x18139de9f: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v3824;

    // 0x18139dea6: adc edi, 0
    *(bytes<0>*)<sym> = t536;

    // 0x18139deda: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3373;

    // 0x18139dee4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x6d;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xbb;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0xd0;
    *(uint8_t*)0x7fff001fed89 = 0xc9;
    *(uint64_t*)0x7fff001fed88 = v4105;

    // 0x18139deef: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v4118;

    // 0x18139def7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v4131;

    // 0x18139df02: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t544;
    *(uint8_t*)0x7fff001fedde = t545;
    *(uint8_t*)0x7fff001feddd = t546;
    *(uint8_t*)0x7fff001feddc = t547;
    *(uint8_t*)0x7fff001feddb = t548;
    *(uint8_t*)0x7fff001fedda = t549;
    *(uint8_t*)0x7fff001fedd9 = t550;
    *(uint64_t*)0x7fff001fedd8 = v4144;

    // 0x18139df0d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v4157;

    // 0x18139df18: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4170;

    // 0x18139df23: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t558;
    *(uint8_t*)0x7fff001fed9e = t559;
    *(uint8_t*)0x7fff001fed9d = t560;
    *(uint8_t*)0x7fff001fed9c = t561;
    *(uint8_t*)0x7fff001fed9b = t562;
    *(uint8_t*)0x7fff001fed9a = t563;
    *(uint8_t*)0x7fff001fed99 = t564;
    *(uint64_t*)0x7fff001fed98 = v4183;

    // 0x18139df31: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t565;
    *(uint8_t*)0x7fff001fee1e = t566;
    *(uint8_t*)0x7fff001fee1d = t567;
    *(uint8_t*)0x7fff001fee1c = t568;
    *(uint8_t*)0x7fff001fee1b = t569;
    *(uint8_t*)0x7fff001fee1a = t570;
    *(uint8_t*)0x7fff001fee19 = t571;
    *(uint64_t*)0x7fff001fee18 = v4196;

    // 0x18139df3c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
    *(uint64_t*)0x7fff001fedf0 = v4209;

    // 0x18139df47: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t579;
    *(uint8_t*)0x7fff001fed86 = t580;
    *(uint8_t*)0x7fff001fed85 = t581;
    *(uint8_t*)0x7fff001fed84 = t582;
    *(uint8_t*)0x7fff001fed83 = t583;
    *(uint8_t*)0x7fff001fed82 = t584;
    *(uint8_t*)0x7fff001fed81 = t585;
    *(uint64_t*)0x7fff001fed80 = v4222;

    // 0x18139df55: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4235;

    // 0x18139df64: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4250;

    // 0x18139df6f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4263;

    // 0x18139dff4: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4346;

    // 0x18139e063: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4518;

    // 0x18139e084: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4558;

    // 0x18139e0a5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0x79;
    *(uint8_t*)0x7fff001fed0c = 0x92;
    *(uint8_t*)0x7fff001fed0b = 0xcd;
    *(uint8_t*)0x7fff001fed0a = 0xb6;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v4589;

    // 0x18139e0b9: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xc2;
    *(uint8_t*)0x7fff001fed96 = 0xae;
    *(uint8_t*)0x7fff001fed95 = 0xab;
    *(uint8_t*)0x7fff001fed94 = 0x61;
    *(uint8_t*)0x7fff001fed93 = 0xbf;
    *(uint8_t*)0x7fff001fed92 = 0xa8;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v4609;

    // 0x18139e111: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4716;

    // 0x18139e122: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4738;

    // 0x18139e134: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v4022;

    // 0x18139e15d: cmp rdx, 0x18
    *(bytes<0>*)<sym> = t586;

    // 0x18139e161: mov edi, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x18139e164: adc edi, 0
    *(bytes<0>*)<sym> = t587;

    // 0x18139e2b7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6375a0c4119e9766;

    // 0x18139e2c7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5254;

    // 0x18139e30a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5340;

    // 0x18139e3a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6528e80d57fb8dc0;

    // 0x18139e3e7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xddc36d95d2105e45;

    // 0x18139e3fa: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4915;

    // 0x18139e42d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3c442d2b70e1799;

    // 0x18139e485: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5720;

    // 0x18139e4c6: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t588;
    *(uint8_t*)0x7fff001fed3e = t589;
    *(uint8_t*)0x7fff001fed3d = t590;
    *(uint8_t*)0x7fff001fed3c = t591;
    *(uint8_t*)0x7fff001fed3b = t592;
    *(uint8_t*)0x7fff001fed3a = t593;
    *(uint8_t*)0x7fff001fed39 = t594;
    *(uint64_t*)0x7fff001fed38 = v5880;

    // 0x18139e4d7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5904;

    // 0x18139e4ee: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5939;

    // 0x18139e543: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xfe;
    *(uint8_t*)0x7fff001fed4e = 0x4f;
    *(uint8_t*)0x7fff001fed4d = 0xc4;
    *(uint8_t*)0x7fff001fed4c = 0x48;
    *(uint8_t*)0x7fff001fed4b = 0x1b;
    *(uint8_t*)0x7fff001fed4a = 0x65;
    *(uint8_t*)0x7fff001fed49 = 0x4a;
    *(uint64_t*)0x7fff001fed48 = v6044;

    // 0x18139e575: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4278;

    // 0x18139e594: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t595;
    *(uint8_t*)0x7fff001fedfe = t596;
    *(uint8_t*)0x7fff001fedfd = t597;
    *(uint8_t*)0x7fff001fedfc = t598;
    *(uint8_t*)0x7fff001fedfb = t599;
    *(uint8_t*)0x7fff001fedfa = t600;
    *(uint8_t*)0x7fff001fedf9 = t601;
    *(uint64_t*)0x7fff001fedf8 = v6140;

    // 0x18139e59b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6159;

    // 0x18139e5a3: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6177;

    // 0x18139e5d8: cmp rcx, rdi
    *(bytes<0>*)<sym> = t602;

    // 0x18139e5db: adc r9d, r10d
    *(bytes<0>*)<sym> = t603;

    // 0x18139e5e1: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18139e65d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v6415;

    // 0x18139e665: shr r9d, 0x17
    *(bytes<0>*)<sym> = t611;

    // 0x18139e669: and r9d, 0xf
    *(bytes<0>*)<sym> = t612;

    // 0x18139e67c: cmp r14, r15
    *(bytes<0>*)<sym> = t613;

    // 0x18139e68f: cmp r10, r15
    *(bytes<0>*)<sym> = t614;

    // 0x18139e695: mov edx, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x18139e6a8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x18139e6b8: mov ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x18139e6d4: mov ebx, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x18139e6d7: shl r9d, 0x18
    *(bytes<0>*)<sym> = t617;

    // 0x18139e6db: or r10d, r9d
    *(bytes<0>*)<sym> = t618;

    // 0x18139e6e8: and edi, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x18139e6ef: shl ebx, 0x17
    *(bytes<0>*)<sym> = t620;

    // 0x18139e6f2: or eax, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x18139e708: cmp rcx, r9
    *(bytes<0>*)<sym> = t622;

    // 0x18139e70b: adc eax, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x18139e711: cmp rcx, rdx
    *(bytes<0>*)<sym> = t624;

    // 0x18139e714: sbb eax, edi
    *(bytes<0>*)<sym> = t625;

    // 0x18139e735: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t626;
    *(uint8_t*)0x7fff001fedbe = t627;
    *(uint8_t*)0x7fff001fedbd = t628;
    *(uint8_t*)0x7fff001fedbc = t629;
    *(uint8_t*)0x7fff001fedbb = t630;
    *(uint8_t*)0x7fff001fedba = t631;
    *(uint8_t*)0x7fff001fedb9 = t632;
    *(uint64_t*)0x7fff001fedb8 = v6341;

    // 0x18139e76f: imul ecx, esi
    *(bytes<0>*)<sym> = t633;

    // 0x18139e772: imul r9d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x18139e776: shr eax, 0x17
    *(bytes<0>*)<sym> = t635;

    // 0x18139e779: and eax, 0xf
    *(bytes<0>*)<sym> = t636;

    // 0x18139e77c: imul eax, r13d
    *(bytes<0>*)<sym> = t637;

    // 0x18139e78b: cmp rbx, r11
    *(bytes<0>*)<sym> = t638;

    // 0x18139e794: cmp r11, rdi
    *(bytes<0>*)<sym> = t639;

    // 0x18139e79a: add eax, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x18139e79d: add eax, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x18139e79f: add edx, eax
    *(bytes<0>*)<sym> = t642;

    // 0x18139e7a1: add r10d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x18139e7a4: add r14d, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18139e7a7: add ebx, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x18139e7b1: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t646;
    *(uint8_t*)0x7fff001fed5e = t647;
    *(uint8_t*)0x7fff001fed5d = t648;
    *(uint8_t*)0x7fff001fed5c = t649;
    *(uint8_t*)0x7fff001fed5b = t650;
    *(uint8_t*)0x7fff001fed5a = t651;
    *(uint8_t*)0x7fff001fed59 = t652;
    *(uint64_t*)0x7fff001fed58 = v7029;

    // 0x18139e813: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t653;
    *(uint8_t*)0x7fff001fedfe = t654;
    *(uint8_t*)0x7fff001fedfd = t655;
    *(uint8_t*)0x7fff001fedfc = t656;
    *(uint8_t*)0x7fff001fedfb = t657;
    *(uint8_t*)0x7fff001fedfa = t658;
    *(uint8_t*)0x7fff001fedf9 = t659;
    *(uint64_t*)0x7fff001fedf8 = v7153;

    // 0x18139e849: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7218;

    // 0x18139e85b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7258;

    // 0x18139e876: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7286;

    // 0x18139e8e0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7401;

    // 0x18139e8ff: cmp rsi, r8
    *(bytes<0>*)<sym> = t660;

    // 0x18139e902: adc ecx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x18139e907: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18139e960: shr ecx, 0x17
    *(bytes<0>*)<sym> = t662;

    // 0x18139e963: and ecx, 0xf
    *(bytes<0>*)<sym> = t663;

    // 0x18139e9a7: cmp rbx, r9
    *(bytes<0>*)<sym> = t664;

    // 0x18139e9ad: cmp rdi, r9
    *(bytes<0>*)<sym> = t665;

    // 0x18139e9b3: mov ebx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x18139e9c8: mov ecx, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x18139e9e4: mov ebx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x18139e9e6: shl edx, 0x18
    *(bytes<0>*)<sym> = t668;

    // 0x18139e9e9: or edi, edx
    *(bytes<0>*)<sym> = t669;

    // 0x18139e9f2: and r14d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x18139e9f9: shl ebx, 0x17
    *(bytes<0>*)<sym> = t671;

    // 0x18139e9fc: or eax, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x18139ea05: cmp r8, rsi
    *(bytes<0>*)<sym> = t673;

    // 0x18139ea08: adc eax, edx
    *(bytes<0>*)<sym> = t674;

    // 0x18139ea0d: cmp r8, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x18139ea10: sbb eax, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x18139ea6f: imul ebx, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x18139ea73: imul edx, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x18139ea7a: shr eax, 0x17
    *(bytes<0>*)<sym> = t679;

    // 0x18139ea7d: and eax, 0xf
    *(bytes<0>*)<sym> = t680;

    // 0x18139ea80: imul eax, r13d
    *(bytes<0>*)<sym> = t681;

    // 0x18139ea8f: cmp rdi, r12
    *(bytes<0>*)<sym> = t682;

    // 0x18139ea98: cmp r12, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x18139ea9f: add eax, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x18139eaa1: add eax, edx
    *(bytes<0>*)<sym> = t685;

    // 0x18139eaa3: add esi, eax
    *(bytes<0>*)<sym> = t686;

    // 0x18139eaa5: add r14d, esi
    *(bytes<0>*)<sym> = t687;

    // 0x18139eaa8: add r8d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x18139eaab: add edi, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x18139eaec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v8236;

    // 0x18139eb2a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8321;

    // 0x18139eb83: cmp rsi, rdi
    *(bytes<0>*)<sym> = v8413;

    // 0x18139eb86: adc ecx, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x18139eb8c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18139ebea: shr ecx, 0x17
    *(bytes<0>*)<sym> = t691;

    // 0x18139ebed: and ecx, 0xf
    *(bytes<0>*)<sym> = t692;

    // 0x18139ec22: cmp rdx, r11
    *(bytes<0>*)<sym> = t693;

    // 0x18139ec29: cmp rdi, r11
    *(bytes<0>*)<sym> = t694;

    // 0x18139ec2f: mov edx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x18139ec45: mov ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x18139ec61: mov ebx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x18139ec64: shl r8d, 0x18
    *(bytes<0>*)<sym> = t697;

    // 0x18139ec68: or edi, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x18139ec75: and esi, edi
    *(bytes<0>*)<sym> = t699;

    // 0x18139ec7b: shl ebx, 0x17
    *(bytes<0>*)<sym> = t700;

    // 0x18139ec7e: or eax, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x18139ec94: cmp rdx, r8
    *(bytes<0>*)<sym> = t702;

    // 0x18139ec97: adc eax, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x18139ec9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x18139eca0: sbb eax, esi
    *(bytes<0>*)<sym> = t705;

    // 0x18139ecf5: imul edi, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x18139ecf9: imul edx, r14d
    *(bytes<0>*)<sym> = t707;

    // 0x18139ecfd: shr eax, 0x17
    *(bytes<0>*)<sym> = t708;

    // 0x18139ed00: and eax, 0xf
    *(bytes<0>*)<sym> = t709;

    // 0x18139ed03: imul eax, r13d
    *(bytes<0>*)<sym> = t710;

    // 0x18139ed12: cmp r10, rbx
    *(bytes<0>*)<sym> = t711;

    // 0x18139ed1c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x18139ed23: add eax, edi
    *(bytes<0>*)<sym> = t713;

    // 0x18139ed25: add eax, edx
    *(bytes<0>*)<sym> = t714;

    // 0x18139ed27: add esi, eax
    *(bytes<0>*)<sym> = t715;

    // 0x18139ed29: add r8d, esi
    *(bytes<0>*)<sym> = t716;

    // 0x18139ed2c: add r9d, r8d
    *(bytes<0>*)<sym> = t717;

    // 0x18139ed2f: add r10d, r9d
    *(bytes<0>*)<sym> = t718;

    // 0x18139ed47: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t719;
    *(uint8_t*)0x7fff001fedc6 = t720;
    *(uint8_t*)0x7fff001fedc5 = t721;
    *(uint8_t*)0x7fff001fedc4 = t722;
    *(uint8_t*)0x7fff001fedc3 = t723;
    *(uint8_t*)0x7fff001fedc2 = t724;
    *(uint8_t*)0x7fff001fedc1 = t725;
    *(uint64_t*)0x7fff001fedc0 = v9155;

    // 0x18139edf3: cmp rdi, r8
    *(bytes<0>*)<sym> = v9351;

    // 0x18139edfb: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9351;

    // 0x18139ee88: cmp rbx, r8
    *(bytes<0>*)<sym> = v9440;

    // 0x18139ee9a: cmp r14, r8
    *(bytes<0>*)<sym> = v9517;

    // 0x18139eeaa: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18139eeb0: cmp cl, al
    *(bytes<0>*)<sym> = 0x1f;

    // 0x18139ef12: cmp rbx, r10
    *(bytes<0>*)<sym> = v9823;

    // 0x18139ef1d: cmp rbx, rdx
    *(bytes<0>*)<sym> = v9823;

    // 0x18139ef9b: cmp rsi, r9
    *(bytes<0>*)<sym> = v9921;

    // 0x18139efa6: cmp r9, rdi
    *(bytes<0>*)<sym> = v9993;

    // 0x18139f037: cmp rsi, 0x20
    *(bytes<0>*)<sym> = t726;

    // 0x18139f042: adc r8d, 0
    *(bytes<0>*)<sym> = t727;

    // 0x18139f141: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xfe;
    *(uint8_t*)0x7fff001fee46 = 0x4f;
    *(uint8_t*)0x7fff001fee45 = 0xc4;
    *(uint8_t*)0x7fff001fee44 = 0x48;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x65;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v10547;

    // 0x18139f14c: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t728;
    *(uint8_t*)0x7fff001fee4e = t729;
    *(uint8_t*)0x7fff001fee4d = t730;
    *(uint8_t*)0x7fff001fee4c = t731;
    *(uint8_t*)0x7fff001fee4b = t732;
    *(uint8_t*)0x7fff001fee4a = t733;
    *(uint8_t*)0x7fff001fee49 = t734;
    *(uint64_t*)0x7fff001fee48 = v10560;

    // 0x18139f155: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t735;
    *(uint8_t*)0x7fff001fee7e = t736;
    *(uint8_t*)0x7fff001fee7d = t737;
    *(uint8_t*)0x7fff001fee7c = t738;
    *(uint8_t*)0x7fff001fee7b = t739;
    *(uint8_t*)0x7fff001fee7a = t740;
    *(uint8_t*)0x7fff001fee79 = t741;
    *(uint64_t*)0x7fff001fee78 = v10573;

    // 0x18139f15e: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10586;

    // 0x18139f167: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v10599;

    // 0x18139f173: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10612;

    // 0x18139f17b: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t742;
    *(uint8_t*)0x7fff001feee6 = t743;
    *(uint8_t*)0x7fff001feee5 = t744;
    *(uint8_t*)0x7fff001feee4 = t745;
    *(uint8_t*)0x7fff001feee3 = t746;
    *(uint8_t*)0x7fff001feee2 = t747;
    *(uint8_t*)0x7fff001feee1 = t748;
    *(uint64_t*)0x7fff001feee0 = v9261;

    // 0x18139f183: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t749;
    *(uint8_t*)0x7fff001feefe = t750;
    *(uint8_t*)0x7fff001feefd = t751;
    *(uint8_t*)0x7fff001feefc = t752;
    *(uint8_t*)0x7fff001feefb = t753;
    *(uint8_t*)0x7fff001feefa = t754;
    *(uint8_t*)0x7fff001feef9 = t755;
    *(uint64_t*)0x7fff001feef8 = v10193;

    // 0x18139f18b: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10327;

    // 0x18139f193: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t756;
    *(uint8_t*)0x7fff001fef66 = t757;
    *(uint8_t*)0x7fff001fef65 = t758;
    *(uint8_t*)0x7fff001fef64 = t759;
    *(uint8_t*)0x7fff001fef63 = t760;
    *(uint8_t*)0x7fff001fef62 = t761;
    *(uint8_t*)0x7fff001fef61 = t762;
    *(uint64_t*)0x7fff001fef60 = v10403;

    // 0x18139f19b: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t763;
    *(uint8_t*)0x7fff001fef7e = t764;
    *(uint8_t*)0x7fff001fef7d = t765;
    *(uint8_t*)0x7fff001fef7c = t766;
    *(uint8_t*)0x7fff001fef7b = t767;
    *(uint8_t*)0x7fff001fef7a = t768;
    *(uint8_t*)0x7fff001fef79 = t769;
    *(uint64_t*)0x7fff001fef78 = v10501;

    // 0x18139f208: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10795;

    // 0x18139f2a5: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v10932;

    // 0x18139f30f: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v11039;

    // 0x1803c78fc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7901;

    // 0x1803c7909: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1803c790e;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t770;
    *(uint8_t*)0x7fff001feff6 = t771;
    *(uint8_t*)0x7fff001feff5 = t772;
    *(uint8_t*)0x7fff001feff4 = t773;
    *(uint8_t*)0x7fff001feff3 = t774;
    *(uint8_t*)0x7fff001feff2 = t775;
    *(uint8_t*)0x7fff001feff1 = t776;
    *(uint64_t*)0x7fff001feff0 = v11200;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t777;
    *(uint8_t*)0x7fff001fefee = t778;
    *(uint8_t*)0x7fff001fefed = t779;
    *(uint8_t*)0x7fff001fefec = t780;
    *(uint8_t*)0x7fff001fefeb = t781;
    *(uint8_t*)0x7fff001fefea = t782;
    *(uint8_t*)0x7fff001fefe9 = t783;
    *(uint64_t*)0x7fff001fefe8 = v11204;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v11224;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11214;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t791;
    *(uint8_t*)0x7fff001fefd6 = t792;
    *(uint8_t*)0x7fff001fefd5 = t793;
    *(uint8_t*)0x7fff001fefd4 = t794;
    *(uint8_t*)0x7fff001fefd3 = t795;
    *(uint8_t*)0x7fff001fefd2 = t796;
    *(uint8_t*)0x7fff001fefd1 = t797;
    *(uint64_t*)0x7fff001fefd0 = v11220;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t798;
    *(uint8_t*)0x7fff001fefce = t799;
    *(uint8_t*)0x7fff001fefcd = t800;
    *(uint8_t*)0x7fff001fefcc = t801;
    *(uint8_t*)0x7fff001fefcb = t802;
    *(uint8_t*)0x7fff001fefca = t803;
    *(uint8_t*)0x7fff001fefc9 = t804;
    *(uint64_t*)0x7fff001fefc8 = v11178;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t805;
    *(uint8_t*)0x7fff001fefc6 = t806;
    *(uint8_t*)0x7fff001fefc5 = t807;
    *(uint8_t*)0x7fff001fefc4 = t808;
    *(uint8_t*)0x7fff001fefc3 = t809;
    *(uint8_t*)0x7fff001fefc2 = t810;
    *(uint8_t*)0x7fff001fefc1 = t811;
    *(uint64_t*)0x7fff001fefc0 = v11234;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t812;
    *(uint8_t*)0x7fff001fefbe = t813;
    *(uint8_t*)0x7fff001fefbd = t814;
    *(uint8_t*)0x7fff001fefbc = t815;
    *(uint8_t*)0x7fff001fefbb = t816;
    *(uint8_t*)0x7fff001fefba = t817;
    *(uint8_t*)0x7fff001fefb9 = t818;
    *(uint64_t*)0x7fff001fefb8 = v11212;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v11366;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v11366;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t819;
    *(uint8_t*)0x7fff001fefb6 = t820;
    *(uint8_t*)0x7fff001fefb5 = t821;
    *(uint8_t*)0x7fff001fefb4 = t822;
    *(uint8_t*)0x7fff001fefb3 = t823;
    *(uint8_t*)0x7fff001fefb2 = t824;
    *(uint8_t*)0x7fff001fefb1 = t825;
    *(uint64_t*)0x7fff001fefb0 = v11360;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11465;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v11362;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11484;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4fa71c2a02f61eab;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11206;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db684785: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
