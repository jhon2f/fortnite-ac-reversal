# Devirtualized pseudocode — chain bdll_1803ed513

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed513` |
| seed | `0xffaff22f0bb2ad91` |
| insns_emulated | `4000` |
| expected_insns | `7281` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1808c3dc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3369 |
| raw mem_writes | 3926 |
| stmts after lifting | 7295 |
| constant-only writes before fold | 4872 |
| constant-only writes after fold  | 4872 |
| byte-stores coalesced | 427 |
| stmts killed by DCE | 3891 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfffffffffffffff
   rdx = 0x0
   r12 = 0x0
   r13 = 0xcc5
   rsp = 0x7fff001feaa0
   rip = 0x1808c3dc5
```

## CSE common sub-expressions

```
    t1 = (v2824 * v2805)
    t2 = zext<?>(v2830)
    t3 = zext<?>(v2833)
    t4 = zext<?>(v2843)
    t5 = zext<?>(v2852)
    t6 = zext<?>(v2855)
    t7 = zext<?>(v2863)
    t8 = zext<?>(v2871)
    t9 = zext<?>(v2874)
   t10 = zext<?>(v2887)
   t11 = (v2895 >> 0x18)
   t12 = zext<?>(v2917)
   t13 = zext<?>(v2920)
   t14 = (v2928 >> 0x18)
   t15 = zext<?>(v2939)
   t16 = zext<?>(v2953)
   t17 = concat(0x0, (((~(v2979) & ~(v2983)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v2987)
   t19 = zext<?>(v2996)
   t20 = zext<?>(v3007)
   t21 = concat(0x0, ((v3024 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3032)
   t23 = zext<?>(v3035)
   t24 = (v3043 << 0x18)
   t25 = (v2888 | v3045)
   t26 = (v3059 >> 0x30)
   t27 = (v3068 >> 0x30)
   t28 = concat(0x0, (((~(v3099) & ~(v3103)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((v3119 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3123)
   t31 = zext<?>(v3131)
   t32 = zext<?>(v3139)
   t33 = zext<?>(v3156)
   t34 = concat(0x0, ((v3154 == 0) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v3173 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3177)
   t37 = zext<?>(v3185)
   t38 = zext<?>(v3193)
   t39 = zext<?>(v3213)
   t40 = zext<?>(v3222)
   t41 = zext<?>(v3225)
   t42 = (v3226 << 0x30)
   t43 = (v3052 & v3240)
   t44 = (v3242 | v3233)
   t45 = (v3328 - v3249)
   t46 = zext<?>(v3370)
   t47 = zext<?>(v3375)
   t48 = (v3383 >> 0x18)
   t49 = concat(0x0, (((~(v3414) & ~(v3418)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3422)
   t51 = zext<?>(v3433)
   t52 = (v3434 << 0x18)
   t53 = (v3376 | v3438)
   t54 = zext<?>(v3452)
   t55 = (v3460 >> 0x30)
   t56 = zext<?>(v3469)
   t57 = concat(0x0, (((~(v3487) & ~(v3491)) == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v3507 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3511)
   t60 = zext<?>(v3519)
   t61 = zext<?>(v3527)
   t62 = (v3528 << 0x30)
   t63 = (v3445 & v3543)
   t64 = (v3545 | v3536)
   t65 = (v3330 - v3552)
   t66 = (v7604 ^ v7600)
   t67 = (v7606 * v7600)
   t68 = (v7617 >> 0x3c)
   t69 = (v7626 >> 0x20)
   t70 = (v7628 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
   t71 = (v7635 ^ v7613)
   t72 = (v7651 ^ v7649)
   t73 = (v7653 * v7649)
   t74 = (v7664 >> 0x3c)
   t75 = (v7673 >> 0x20)
   t76 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
   t77 = (v7642 * v7600)
   t78 = (v7682 ^ v7660)
   t79 = (v7693 * v7649)
   t80 = (v7717 ^ v7715)
   t81 = (v7721 * v7715)
   t82 = (v7732 >> 0x3c)
   t83 = (v7741 >> 0x20)
   t84 = (v7743 >> (zext<64>(extract<7:0>(v7734)) & 0x3f))
   t85 = (v7750 ^ v7728)
   t86 = (v7757 * v7715)
   t87 = (v7764 ^ v7689)
   t88 = (v7775 ^ v7768)
   t89 = (v7786 ^ v7784)
   t90 = (v7788 * v7784)
   t91 = (v7799 >> 0x3c)
   t92 = (v7808 >> 0x20)
   t93 = (v7810 >> (zext<64>(extract<7:0>(v7801)) & 0x3f))
   t94 = (v7817 ^ v7795)
   t95 = (v7824 * v7784)
   t96 = (v7831 ^ v7689)
   t97 = (v7842 ^ v7835)
   t98 = (v7992 ^ v7689)
   t99 = (v8012 + v7994)
  t100 = (v7844 | v7777)
  t101 = concat(0x0, ((v8034 == 1) ? 0x1 : 0x0))
  t102 = (v8051 ^ v8049)
  t103 = (v8053 * v8049)
  t104 = (v8064 >> 0x3c)
  t105 = (v8073 >> 0x20)
  t106 = (v8075 >> (zext<64>(extract<7:0>(v8066)) & 0x3f))
  t107 = (v8082 ^ v8060)
  t108 = (v8104 * v8049)
  t109 = (v8111 ^ v7689)
  t110 = (v8122 ^ v8115)
  t111 = concat(0x0, ((v8129 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v8146)
  t113 = (v8014 * v8147)
  t114 = (v8508 - v8165)
  t115 = (v8518 + v8510)
  t116 = (v8844 + v3368)
  t117 = (v8858 ^ v8856)
  t118 = (v8860 * v8856)
  t119 = (v8871 >> 0x3c)
  t120 = (v8880 >> 0x20)
  t121 = (v8882 >> (zext<64>(extract<7:0>(v8873)) & 0x3f))
  t122 = (v8889 ^ v8867)
  t123 = (v8905 ^ v8903)
  t124 = (v8907 * v8903)
  t125 = (v8918 >> 0x3c)
  t126 = (v8927 >> 0x20)
  t127 = (v8929 >> (zext<64>(extract<7:0>(v8920)) & 0x3f))
  t128 = (v8896 * v8856)
  t129 = (v8936 ^ v8914)
  t130 = (v8947 * v8903)
  t131 = (v8954 ^ v8943)
  t132 = (v8967 ^ v8965)
  t133 = (v8969 * v8965)
  t134 = (v8980 >> 0x3c)
  t135 = (v8989 >> 0x20)
  t136 = (v8991 >> (zext<64>(extract<7:0>(v8982)) & 0x3f))
  t137 = (v9005 ^ v8958)
  t138 = (v8998 ^ v8976)
  t139 = (v9014 * v8965)
  t140 = (v9021 ^ v8943)
  t141 = (v9032 ^ v9025)
  t142 = (v9052 - v8815)
  t143 = (v9034 | v9007)
  t144 = concat(extract<63:8>(v9081), ((v9086 == 1) ? 0x1 : 0x0))
  t145 = (v9092 ^ v9090)
  t146 = (v9094 * v9090)
  t147 = (v9105 >> 0x3c)
  t148 = (v9114 >> 0x20)
  t149 = (v9116 >> (zext<64>(extract<7:0>(v9107)) & 0x3f))
  t150 = (v9123 ^ v9101)
  t151 = (v9130 * v9090)
  t152 = concat(extract<63:8>(v9081), (((v9086 == 1) ? 0x1 : 0x0) & 0x1))
  t153 = (v9137 ^ v8943)
  t154 = concat(0x0, ((v9163 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v9170)
  t156 = zext<?>(v9173)
  t157 = (v8848 ^ v9192)
  t158 = (v9194 * v9192)
  t159 = (v9205 >> 0x3c)
  t160 = (v9214 >> 0x20)
  t161 = (v9216 >> (zext<64>(extract<7:0>(v9207)) & 0x3f))
  t162 = (v9223 ^ v9201)
  t163 = (v9230 * v9192)
  t164 = (v9237 ^ v8943)
  t165 = (v9259 - v8815)
  t166 = (v9261 - v9079)
  t167 = (v9279 + v9271)
  t168 = (v9478 * v9174)
  t169 = (v8815 + v9484)
  t170 = (v9269 + v9480)
  t171 = (v9486 + v9488)
  t172 = concat(extract<63:8>(v9480), 0x0)
  t173 = (v9697 - v8815)
  t174 = (v9710 - v9269)
  t175 = (v9718 - v9490)
  t176 = (v9734 + v9726)
  t177 = (v9488 + v8815)
  t178 = (v9764 - v9756)
  t179 = concat(extract<63:8>(v9269), 0x0)
  t180 = (v10117 + v7994)
  t181 = (v10119 * v8147)
  t182 = (v8501 - v10127)
  t183 = (v10152 + v10131)
  t184 = -(v10285)
  t185 = (v10298 - v6732)
  t186 = (v10181 + v10317)
  t187 = (v10317 - v10333)
  t188 = (v10348 + v8091)
  t189 = (v10455 - v8815)
  t190 = (v10457 - v9269)
  t191 = (v10465 - v9480)
  t192 = (v10497 + v10489)
  t193 = (v10208 - v10541)
  t194 = (v10605 - v10598)
  t195 = (v10615 + v10607)
  t196 = (v10657 * v10617)
  t197 = (v10860 * v10862)
  t198 = (v10864 + v10868)
  t199 = (v10870 * v10878)
  t200 = zext<?>(v10897)
  t201 = zext<?>(v10900)
  t202 = concat(0x0, (((~(v10937) & ~(v10941)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v10947)
  t204 = zext<?>(v10956)
  t205 = (v10957 << 0x18)
  t206 = (v10901 | v10969)
  t207 = zext<?>(v10990)
  t208 = zext<?>(v10999)
  t209 = concat(0x0, (((~(v11016) & ~(v11020)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((v11036 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v11040)
  t212 = zext<?>(v11048)
  t213 = zext<?>(v11056)
  t214 = (v11057 << 0x30)
  t215 = (v10976 & v11072)
  t216 = (v11074 | v11065)
  t217 = (v11088 * v11081)
  t218 = (v10868 - v10880)
  t219 = (v11102 - v10862)
  t220 = (v11104 + v11090)
  t221 = (v10880 + v10862)
  t222 = (v10598 - v11132)
  t223 = (v11148 + v11140)
  t224 = (v11158 * v10862)
  t225 = (v11094 - v11164)
  t226 = (v11164 + v11132)
  t227 = (v11160 + v11176)
  t228 = (v11192 * v9174)
  t229 = (v11176 - v11200)
  t230 = (v11184 + v11200)
  t231 = (v11220 + v11212)
  t232 = (v11291 * v10878)
  t233 = (v11289 - v11299)
  t234 = (v11528 + v11514)
  t235 = (v11584 | v9062)
  t236 = (v11568 * v11586)
  t237 = (v11593 - v11609)
  t238 = (v11601 - v11609)
  t239 = (v11576 + v11609)
  t240 = (v11657 + v11649)
  t241 = (v11692 - v11694)
  t242 = (v11774 | v11727)
  t243 = (v11776 | v11761)
  t244 = (v11790 * v11783)
  t245 = (v11796 + v11792)
  t246 = (v11798 * v6797)
  t247 = (v20040 - v20044)
  t248 = (v20066 - v20058)
  t249 = (v20088 - v20058)
  t250 = (v20090 - v20076)
  t251 = (v20076 + v20058)
  t252 = -(v20080)
  t253 = (v20136 * v20118)
  t254 = (v20098 - v20144)
  t255 = (v20106 + v20144)
  t256 = (v20244 - v20226)
  t257 = (v20284 - v20282)
  t258 = (v20520 * v8147)
  t259 = (v20508 + v20522)
  t260 = (v20514 - v20522)
  t261 = (v20678 + v20534)
  t262 = (v20732 - v20720)
  t263 = (v20740 * v20118)
  t264 = zext<?>(v20754)
  t265 = (v20755 + v20534)
  t266 = (v20767 + v20720)
  t267 = (v20775 - v20720)
  t268 = (v20783 + v20752)
  t269 = (v20791 - v20752)
  t270 = (v20829 - v20827)
  t271 = (v20860 | v8029)
  t272 = concat(0x0, ((v20867 == 0) ? 0x1 : 0x0))
  t273 = zext<?>(v21047)
  t274 = (v21048 | v11727)
  t275 = (v21091 + v9241)
  t276 = (v21103 - v21101)
  t277 = (v21093 + v21105)
  t278 = (v21121 - v10285)
  t279 = (v21113 * v21131)
  t280 = (v21123 - v21101)
  t281 = (v21137 - v21133)
  t282 = (v21155 + v21153)
  t283 = (v21171 - v21133)
  t284 = (v21191 + v21189)
  t285 = (v21203 + v21201)
  t286 = (v21213 + v21101)
  t287 = (v21221 + v21133)
  t288 = (v21245 + v21237)
  t289 = (v21443 * v21131)
  t290 = (v21433 - v21451)
  t291 = (v21479 + v21469)
  t292 = (v21501 + v21451)
  t293 = (v21525 + v21329)
  t294 = (v21533 + v20871)
  t295 = extract<127:64>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t296 = extract<63:0>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t297 = zext<?>(v21619)
  t298 = (v21649 + v21647)
  t299 = (v21670 + v21647)
  t300 = (v21651 + v2234)
  t301 = (v21699 + v21691)
  t302 = (v21748 ^ v21746)
  t303 = concat(0x0, (((~(v21768) & ~(v21772)) == 1) ? 0x1 : 0x0))
  t304 = (v21780 - v21750)
  t305 = (v21792 + v21784)
  t306 = (v21794 * v21776)
  t307 = (v21802 + v21750)
  t308 = zext<?>(v22582)
  t309 = (v22596 ^ v21746)
  t310 = (v22605 - v22598)
  t311 = (v22615 + v22607)
  t312 = (v22617 * v21776)
  t313 = (v22625 + v22598)
  t314 = zext<?>(v22639)
  t315 = (v22653 ^ v21746)
  t316 = (v22662 - v22655)
  t317 = (v22672 + v22664)
  t318 = (v22674 * v21776)
  t319 = (v22682 + v22655)
  t320 = (v22705 ^ v21746)
  t321 = (v22714 - v22707)
  t322 = (v22724 + v22716)
  t323 = (v22726 * v21776)
  t324 = (v22734 + v22707)
  t325 = (v22757 ^ v21746)
  t326 = (v22766 - v22759)
  t327 = (v22776 + v22768)
  t328 = (v22778 * v21776)
  t329 = (v22786 + v22759)
  t330 = (v22809 ^ v21746)
  t331 = (v22818 - v22811)
  t332 = (v22828 + v22820)
  t333 = (v22830 * v21776)
  t334 = (v22838 + v22811)
  t335 = (v22861 ^ v21746)
  t336 = (v22870 + v22863)
  t337 = (v22946 ^ v21746)
  t338 = (v22979 - v22948)
  t339 = (v22578 + v22981)
  t340 = (v23019 - v22431)
  t341 = (v23023 * v21776)
  t342 = zext<?>(v23048)
  t343 = zext<?>(v23051)
  t344 = zext<?>(v23066)
  t345 = zext<?>(v23069)
  t346 = (v23077 >> 0x1e)
  t347 = zext<?>(v23086)
  t348 = zext<?>(v23091)
  t349 = concat(0x0, ((v23117 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v23125)
  t351 = (v23147 << 0x1e)
  t352 = (v23149 | v23070)
  t353 = (v23163 >> 0x3c)
  t354 = concat(extract<63:8>(v23070), ((v23188 == 1) ? 0x1 : 0x0))
  t355 = concat(0x0, (((v23117 == 1) ? 0x1 : 0x0) & ((v23188 == 1) ? 0x1 : 0x0)))
  t356 = concat(0x0, ((((v23117 == 1) ? 0x1 : 0x0) & ((v23188 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23176)))
  t357 = zext<?>(v23219)
  t358 = (v23220 << 0x3c)
  t359 = (v23156 & v23229)
  t360 = (v23231 | v23222)
  t361 = (v23256 - v23238)
  t362 = (v23260 * v21776)
  t363 = zext<?>(v23296)
  t364 = zext<?>(v23299)
  t365 = zext<?>(v23307)
  t366 = zext<?>(v23323)
  t367 = zext<?>(v23326)
  t368 = concat(0x0, ((v23343 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v23351)
  t370 = (v23354 << 0x1e)
  t371 = (v23356 | v23327)
  t372 = concat(extract<63:8>(v23327), ((v23375 == 1) ? 0x1 : 0x0))
  t373 = concat(0x0, (((v23343 == 1) ? 0x1 : 0x0) & ((v23375 == 1) ? 0x1 : 0x0)))
  t374 = concat(0x0, ((((v23343 == 1) ? 0x1 : 0x0) & ((v23375 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23176)))
  t375 = zext<?>(v23395)
  t376 = (v23396 << 0x3c)
  t377 = (v23363 & v23229)
  t378 = (v23405 | v23398)
  t379 = zext<?>(v23438)
  t380 = zext<?>(v23446)
  t381 = zext<?>(v23462)
  t382 = zext<?>(v23471)
  t383 = (v23258 - v23419)
  t384 = (v23480 * v23283)
  t385 = zext<?>(v23507)
  t386 = zext<?>(v23515)
  t387 = zext<?>(v23525)
  t388 = zext<?>(v23539)
  t389 = zext<?>(v23547)
  t390 = zext<?>(v23556)
  t391 = zext<?>(v23570)
  t392 = zext<?>(v23578)
  t393 = zext<?>(v23587)
  t394 = zext<?>(v23590)
  t395 = zext<?>(v23599)
  t396 = zext<?>(v23611)
  t397 = zext<?>(v23621)
  t398 = zext<?>(v23638)
  t399 = zext<?>(v23646)
  t400 = zext<?>(v23655)
  t401 = concat(0x0, (((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0))
  t402 = concat(0x0, (((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v23697)
  t404 = zext<?>(v23708)
  t405 = zext<?>(v23716)
  t406 = zext<?>(v23725)
  t407 = zext<?>(v23736)
  t408 = concat(0x0, ((v23771 == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v23779)
  t410 = zext<?>(v23793)
  t411 = zext<?>(v23802)
  t412 = concat(0x0, (((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v23829)
  t414 = zext<?>(v23840)
  t415 = zext<?>(v23849)
  t416 = zext<?>(v23860)
  t417 = zext<?>(v23868)
  t418 = zext<?>(v23885)
  t419 = zext<?>(v23893)
  t420 = zext<?>(v23903)
  t421 = zext<?>(v23926)
  t422 = zext<?>(v23947)
  t423 = zext<?>(v23964)
  t424 = zext<?>(v23979)
  t425 = concat(extract<63:8>(v23980), (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0))
  t426 = zext<?>(v24006)
  t427 = concat(extract<63:8>(v24007), ((v24020 == 1) ? 0x1 : 0x0))
  t428 = concat(0x0, ((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)))
  t429 = concat(0x0, (((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)) | (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0)))
  t430 = concat(extract<63:8>(v24007), ((v24043 == 1) ? 0x1 : 0x0))
  t431 = concat(0x0, (((v23771 == 1) ? 0x1 : 0x0) & ((v24043 == 1) ? 0x1 : 0x0)))
  t432 = concat(extract<63:8>(v24007), ((v24058 == 1) ? 0x1 : 0x0))
  t433 = concat(extract<63:8>(v24007), (((v24058 == 1) ? 0x1 : 0x0) | (((v23771 == 1) ? 0x1 : 0x0) & ((v24043 == 1) ? 0x1 : 0x0))))
  t434 = concat(0xc, (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v24083)
  t436 = zext<?>(v24092)
  t437 = concat(extract<63:8>(v23948), ((v24106 == 1) ? 0x1 : 0x0))
  t438 = concat(0x0, ((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)))
  t439 = concat(0x0, (((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)) | (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0)))
  t440 = concat(0xc, (((~(v24126) & ~(v24130)) == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v24134)
  t442 = concat(extract<63:16>(v24135), (extract<15:0>(v23825) | extract<15:0>(v23802)))
  t443 = zext<?>(v24148)
  t444 = zext<?>(v24155)
  t445 = concat(extract<63:8>(v24156), ((v24142 == 1) ? 0x1 : 0x0))
  t446 = concat(0x0, ((((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0) & ((v24142 == 1) ? 0x1 : 0x0)))
  t447 = concat(0x0, (((((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0) & ((v24142 == 1) ? 0x1 : 0x0)) | (((~(v24126) & ~(v24130)) == 1) ? 0x1 : 0x0)))
  t448 = concat(0x0, ((((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)) | (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23979)))
  t449 = concat(0x0, (((((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)) | (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23979)) + (((((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0) & ((v24142 == 1) ? 0x1 : 0x0)) | (((~(v24126) & ~(v24130)) == 1) ? 0x1 : 0x0))))
  t450 = zext<?>(v24203)
  t451 = concat(extract<63:8>(v24204), (extract<7:0>(v24203) + (((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)) | (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0))))
  t452 = concat(extract<63:8>(v24204), ((extract<7:0>(v24203) + (((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)) | (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0))) + (((v24058 == 1) ? 0x1 : 0x0) | (((v23771 == 1) ? 0x1 : 0x0) & ((v24043 == 1) ? 0x1 : 0x0)))))
  t453 = concat(extract<63:8>(v24204), (((extract<7:0>(v24203) + (((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)) | (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0))) + (((v24058 == 1) ? 0x1 : 0x0) | (((v23771 == 1) ? 0x1 : 0x0) & ((v24043 == 1) ? 0x1 : 0x0)))) - (((((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)) | (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23979)) + (((((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0) & ((v24142 == 1) ? 0x1 : 0x0)) | (((~(v24126) & ~(v24130)) == 1) ? 0x1 : 0x0)))))
  t454 = zext<?>(v24237)
  t455 = zext<?>(v24240)
  t456 = zext<?>(v24252)
  t457 = zext<?>(v24260)
  t458 = zext<?>(v24277)
  t459 = zext<?>(v24280)
  t460 = concat(0x0, ((v24297 == 1) ? 0x1 : 0x0))
  t461 = zext<?>(v24307)
  t462 = (v24316 << 0x1e)
  t463 = (v24318 | v24281)
  t464 = concat(extract<63:8>(v24281), ((v24337 == 1) ? 0x1 : 0x0))
  t465 = concat(0x0, (((v24297 == 1) ? 0x1 : 0x0) & ((v24337 == 1) ? 0x1 : 0x0)))
  t466 = concat(0x0, ((((v24297 == 1) ? 0x1 : 0x0) & ((v24337 == 1) ? 0x1 : 0x0)) + v23215))
  t467 = zext<?>(v24357)
  t468 = (v24358 << 0x3c)
  t469 = (v24325 & v24367)
  t470 = (v24369 | v24360)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2050)
  t479 = extract<55:48>(v2050)
  t480 = extract<47:40>(v2050)
  t481 = extract<39:32>(v2050)
  t482 = extract<31:24>(v2050)
  t483 = extract<23:16>(v2050)
  t484 = extract<15:8>(v2050)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2048)
  t493 = extract<55:48>(v2048)
  t494 = extract<47:40>(v2048)
  t495 = extract<39:32>(v2048)
  t496 = extract<31:24>(v2048)
  t497 = extract<23:16>(v2048)
  t498 = extract<15:8>(v2048)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2054)
  t514 = extract<55:48>(v2054)
  t515 = extract<47:40>(v2054)
  t516 = extract<39:32>(v2054)
  t517 = extract<31:24>(v2054)
  t518 = extract<23:16>(v2054)
  t519 = extract<15:8>(v2054)
  t520 = extract<63:56>(v2051)
  t521 = extract<55:48>(v2051)
  t522 = extract<47:40>(v2051)
  t523 = extract<39:32>(v2051)
  t524 = extract<31:24>(v2051)
  t525 = extract<23:16>(v2051)
  t526 = extract<15:8>(v2051)
  t527 = extract<63:56>(v2247)
  t528 = extract<55:48>(v2247)
  t529 = extract<47:40>(v2247)
  t530 = extract<39:32>(v2247)
  t531 = extract<31:24>(v2247)
  t532 = extract<23:16>(v2247)
  t533 = extract<15:8>(v2247)
  t534 = extract<63:56>(v2058)
  t535 = extract<55:48>(v2058)
  t536 = extract<47:40>(v2058)
  t537 = extract<39:32>(v2058)
  t538 = extract<31:24>(v2058)
  t539 = extract<23:16>(v2058)
  t540 = extract<15:8>(v2058)
  t541 = extract<63:56>(v2053)
  t542 = extract<55:48>(v2053)
  t543 = extract<47:40>(v2053)
  t544 = extract<39:32>(v2053)
  t545 = extract<31:24>(v2053)
  t546 = extract<23:16>(v2053)
  t547 = extract<15:8>(v2053)
  t548 = extract<63:56>(v2057)
  t549 = extract<55:48>(v2057)
  t550 = extract<47:40>(v2057)
  t551 = extract<39:32>(v2057)
  t552 = extract<31:24>(v2057)
  t553 = extract<23:16>(v2057)
  t554 = extract<15:8>(v2057)
  t555 = extract<63:56>(v2805)
  t556 = extract<55:48>(v2805)
  t557 = extract<47:40>(v2805)
  t558 = extract<39:32>(v2805)
  t559 = extract<31:24>(v2805)
  t560 = extract<23:16>(v2805)
  t561 = extract<15:8>(v2805)
  t562 = extract<31:0>(v2826)
  t563 = (v2830 & 0xffffff)
  t564 = (extract<31:0>(v2803) + extract<31:0>(v2826))
  t565 = extract<31:0>(v2841)
  t566 = (v2852 & 0xffffff)
  t567 = (v2843 & 0xffffff)
  t568 = extract<31:0>((v2826 + v2841))
  t569 = (v2871 + 0xffffffdc)
  t570 = (v2874 & 0xffffff)
  t571 = extract<63:56>(v2883)
  t572 = extract<55:48>(v2883)
  t573 = extract<47:40>(v2883)
  t574 = extract<39:32>(v2883)
  t575 = extract<31:24>(v2883)
  t576 = extract<23:16>(v2883)
  t577 = extract<15:8>(v2883)
  t578 = extract<31:0>(v2910)
  t579 = (v2917 & 0xffffff)
  t580 = extract<31:0>(v2932)
  t581 = extract<63:56>(v2932)
  t582 = extract<55:48>(v2932)
  t583 = extract<47:40>(v2932)
  t584 = extract<39:32>(v2932)
  t585 = extract<31:24>(v2932)
  t586 = extract<23:16>(v2932)
  t587 = extract<15:8>(v2932)
  t588 = (v2939 & 0xffffff)
  t589 = extract<31:24>(v2953)
  t590 = extract<23:16>(v2953)
  t591 = extract<15:8>(v2953)
  t592 = (v2855 - v2863)
  t593 = (extract<31:0>(v2932) + extract<31:0>(v2985))
  t594 = (extract<31:0>(v2910) + v2987)
  t595 = (v2996 & 0xffffff)
  t596 = (v2887 - 0xffffdc)
  t597 = extract<31:0>((v3030 + v2997))
  t598 = (v3032 - 0x1)
  t599 = extract<63:56>(v2930)
  t600 = extract<55:48>(v2930)
  t601 = extract<47:40>(v2930)
  t602 = extract<39:32>(v2930)
  t603 = extract<31:24>(v2930)
  t604 = extract<23:16>(v2930)
  t605 = extract<15:8>(v2930)
  t606 = (v2920 - v3007)
  t607 = (v2987 & 0xffffff)
  t608 = (extract<31:0>(v3121) & extract<31:0>(v2985))
  t609 = (v3123 | extract<31:0>(v3105))
  t610 = ~(v3035)
  t611 = (v3139 & 0xffffff)
  t612 = (v3156 & 0xffffff)
  t613 = (extract<31:0>(v3175) & extract<31:0>(v3030))
  t614 = (v3177 | extract<31:0>(v3159))
  t615 = (extract<31:0>(v3061) + extract<31:0>(v3083))
  t616 = extract<63:56>(v3083)
  t617 = extract<55:48>(v3083)
  t618 = extract<47:40>(v3083)
  t619 = extract<39:32>(v3083)
  t620 = extract<31:24>(v3083)
  t621 = extract<23:16>(v3083)
  t622 = extract<15:8>(v3083)
  t623 = (v3193 + v3131)
  t624 = extract<31:0>((v3186 + v3214))
  t625 = (v3222 - 0x1)
  t626 = extract<63:56>(v3249)
  t627 = extract<55:48>(v3249)
  t628 = extract<47:40>(v3249)
  t629 = extract<39:32>(v3249)
  t630 = extract<31:24>(v3249)
  t631 = extract<23:16>(v3249)
  t632 = extract<15:8>(v3249)
  t633 = extract<63:56>(v3340)
  t634 = extract<55:48>(v3340)
  t635 = extract<47:40>(v3340)
  t636 = extract<39:32>(v3340)
  t637 = extract<31:24>(v3340)
  t638 = extract<23:16>(v3340)
  t639 = extract<15:8>(v3340)
  t640 = extract<31:0>((v3368 + v3070))
  t641 = (v3370 & 0xffffff)
  t642 = extract<63:56>(v3368)
  t643 = extract<55:48>(v3368)
  t644 = extract<47:40>(v3368)
  t645 = extract<39:32>(v3368)
  t646 = extract<31:24>(v3368)
  t647 = extract<23:16>(v3368)
  t648 = extract<15:8>(v3368)
  t649 = (v2833 - v3375)
  t650 = (extract<31:0>(v3398) + extract<31:0>(v3420))
  t651 = extract<31:0>((v3423 + v3431))
  t652 = (v3433 & 0xffffff)
  t653 = (extract<31:0>(v3462) + extract<31:0>(v3083))
  t654 = (v2953 - v3452)
  t655 = (v3422 & 0xffffff)
  t656 = (extract<31:0>(v3509) & extract<31:0>(v3420))
  t657 = (v3511 | extract<31:0>(v3493))
  t658 = (v3519 + v3469)
  t659 = extract<63:56>(v3552)
  t660 = extract<55:48>(v3552)
  t661 = extract<47:40>(v3552)
  t662 = extract<39:32>(v3552)
  t663 = extract<31:24>(v3552)
  t664 = extract<23:16>(v3552)
  t665 = extract<15:8>(v3552)
  t666 = extract<63:56>(v3578)
  t667 = extract<55:48>(v3578)
  t668 = extract<47:40>(v3578)
  t669 = extract<39:32>(v3578)
  t670 = extract<31:24>(v3578)
  t671 = extract<23:16>(v3578)
  t672 = extract<15:8>(v3578)
  t673 = extract<63:56>(v6758)
  t674 = extract<55:48>(v6758)
  t675 = extract<47:40>(v6758)
  t676 = extract<39:32>(v6758)
  t677 = extract<31:24>(v6758)
  t678 = extract<23:16>(v6758)
  t679 = extract<15:8>(v6758)
  t680 = extract<63:56>(v6771)
  t681 = extract<55:48>(v6771)
  t682 = extract<47:40>(v6771)
  t683 = extract<39:32>(v6771)
  t684 = extract<31:24>(v6771)
  t685 = extract<23:16>(v6771)
  t686 = extract<15:8>(v6771)
  t687 = extract<63:56>(v6797)
  t688 = extract<55:48>(v6797)
  t689 = extract<47:40>(v6797)
  t690 = extract<39:32>(v6797)
  t691 = extract<31:24>(v6797)
  t692 = extract<23:16>(v6797)
  t693 = extract<15:8>(v6797)
  t694 = extract<63:56>(v6810)
  t695 = extract<55:48>(v6810)
  t696 = extract<47:40>(v6810)
  t697 = extract<39:32>(v6810)
  t698 = extract<31:24>(v6810)
  t699 = extract<23:16>(v6810)
  t700 = extract<15:8>(v6810)
  t701 = extract<63:56>(v6836)
  t702 = extract<55:48>(v6836)
  t703 = extract<47:40>(v6836)
  t704 = extract<39:32>(v6836)
  t705 = extract<31:24>(v6836)
  t706 = extract<23:16>(v6836)
  t707 = extract<15:8>(v6836)
  t708 = extract<63:56>(v6849)
  t709 = extract<55:48>(v6849)
  t710 = extract<47:40>(v6849)
  t711 = extract<39:32>(v6849)
  t712 = extract<31:24>(v6849)
  t713 = extract<23:16>(v6849)
  t714 = extract<15:8>(v6849)
  t715 = extract<63:56>(v6862)
  t716 = extract<55:48>(v6862)
  t717 = extract<47:40>(v6862)
  t718 = extract<39:32>(v6862)
  t719 = extract<31:24>(v6862)
  t720 = extract<23:16>(v6862)
  t721 = extract<15:8>(v6862)
  t722 = extract<63:56>(v7700)
  t723 = extract<55:48>(v7700)
  t724 = extract<47:40>(v7700)
  t725 = extract<39:32>(v7700)
  t726 = extract<31:24>(v7700)
  t727 = extract<23:16>(v7700)
  t728 = extract<15:8>(v7700)
  t729 = extract<63:56>(v7994)
  t730 = extract<55:48>(v7994)
  t731 = extract<47:40>(v7994)
  t732 = extract<39:32>(v7994)
  t733 = extract<31:24>(v7994)
  t734 = extract<23:16>(v7994)
  t735 = extract<15:8>(v7994)
  t736 = extract<63:56>(v8029)
  t737 = extract<55:48>(v8029)
  t738 = extract<47:40>(v8029)
  t739 = extract<39:32>(v8029)
  t740 = extract<31:24>(v8029)
  t741 = extract<23:16>(v8029)
  t742 = extract<15:8>(v8029)
  t743 = extract<63:56>(v8124)
  t744 = extract<55:48>(v8124)
  t745 = extract<47:40>(v8124)
  t746 = extract<39:32>(v8124)
  t747 = extract<31:24>(v8124)
  t748 = extract<23:16>(v8124)
  t749 = extract<15:8>(v8124)
  t750 = (extract<31:0>(v8144) & extract<31:0>(v8047))
  t751 = extract<63:56>(v8147)
  t752 = extract<55:48>(v8147)
  t753 = extract<47:40>(v8147)
  t754 = extract<39:32>(v8147)
  t755 = extract<31:24>(v8146)
  t756 = extract<23:16>(v8146)
  t757 = extract<15:8>(v8146)
  t758 = (v9148 - v9155)
  t759 = (((v9086 == 1) ? 0x1 : 0x0) & 0x1)
  t760 = zext<?>(v9169)
  t761 = (extract<31:0>(v9167) & v9170)
  t762 = extract<63:56>(v9174)
  t763 = extract<55:48>(v9174)
  t764 = extract<47:40>(v9174)
  t765 = extract<39:32>(v9174)
  t766 = extract<31:24>(v9173)
  t767 = extract<23:16>(v9173)
  t768 = extract<15:8>(v9173)
  t769 = extract<63:56>(v9241)
  t770 = extract<55:48>(v9241)
  t771 = extract<47:40>(v9241)
  t772 = extract<39:32>(v9241)
  t773 = extract<31:24>(v9241)
  t774 = extract<23:16>(v9241)
  t775 = extract<15:8>(v9241)
  t776 = extract<63:56>(v9480)
  t777 = extract<55:48>(v9480)
  t778 = extract<47:40>(v9480)
  t779 = extract<39:32>(v9480)
  t780 = extract<31:24>(v9480)
  t781 = extract<23:16>(v9480)
  t782 = extract<15:8>(v9480)
  t783 = extract<63:56>(v9269)
  t784 = extract<55:48>(v9269)
  t785 = extract<47:40>(v9269)
  t786 = extract<39:32>(v9269)
  t787 = extract<31:24>(v9269)
  t788 = extract<23:16>(v9269)
  t789 = extract<15:8>(v9269)
  t790 = extract<63:56>(v8815)
  t791 = extract<55:48>(v8815)
  t792 = extract<47:40>(v8815)
  t793 = extract<39:32>(v8815)
  t794 = extract<31:24>(v8815)
  t795 = extract<23:16>(v8815)
  t796 = extract<15:8>(v8815)
  t797 = extract<63:56>(v10127)
  t798 = extract<55:48>(v10127)
  t799 = extract<47:40>(v10127)
  t800 = extract<39:32>(v10127)
  t801 = extract<31:24>(v10127)
  t802 = extract<23:16>(v10127)
  t803 = extract<15:8>(v10127)
  t804 = extract<63:56>(v10285)
  t805 = extract<55:48>(v10285)
  t806 = extract<47:40>(v10285)
  t807 = extract<39:32>(v10285)
  t808 = extract<31:24>(v10285)
  t809 = extract<23:16>(v10285)
  t810 = extract<15:8>(v10285)
  t811 = extract<63:56>(v10298)
  t812 = extract<55:48>(v10298)
  t813 = extract<47:40>(v10298)
  t814 = extract<39:32>(v10298)
  t815 = extract<31:24>(v10298)
  t816 = extract<23:16>(v10298)
  t817 = extract<15:8>(v10298)
  t818 = extract<63:56>(v10333)
  t819 = extract<55:48>(v10333)
  t820 = extract<47:40>(v10333)
  t821 = extract<39:32>(v10333)
  t822 = extract<31:24>(v10333)
  t823 = extract<23:16>(v10333)
  t824 = extract<15:8>(v10333)
  t825 = extract<63:56>(v10358)
  t826 = extract<55:48>(v10358)
  t827 = extract<47:40>(v10358)
  t828 = extract<39:32>(v10358)
  t829 = extract<31:24>(v10358)
  t830 = extract<23:16>(v10358)
  t831 = extract<15:8>(v10358)
  t832 = extract<63:56>(v10522)
  t833 = extract<55:48>(v10522)
  t834 = extract<47:40>(v10522)
  t835 = extract<39:32>(v10522)
  t836 = extract<31:24>(v10522)
  t837 = extract<23:16>(v10522)
  t838 = extract<15:8>(v10522)
  t839 = extract<63:56>(v10575)
  t840 = extract<55:48>(v10575)
  t841 = extract<47:40>(v10575)
  t842 = extract<39:32>(v10575)
  t843 = extract<31:24>(v10575)
  t844 = extract<23:16>(v10575)
  t845 = extract<15:8>(v10575)
  t846 = extract<63:56>(v10841)
  t847 = extract<55:48>(v10841)
  t848 = extract<47:40>(v10841)
  t849 = extract<39:32>(v10841)
  t850 = extract<31:24>(v10841)
  t851 = extract<23:16>(v10841)
  t852 = extract<15:8>(v10841)
  t853 = extract<31:0>((v10812 + v10895))
  t854 = (v10897 & 0xffffff)
  t855 = (0xdfd1a4 - v10900)
  t856 = (extract<31:0>(v10945) + extract<31:0>(v10943))
  t857 = (0xf303fb49 + v10947)
  t858 = (0xc6f3 + extract<31:0>(v3083))
  t859 = (v10956 & 0xffffff)
  t860 = (0x3fb49 - v10999)
  t861 = (v10947 & 0xffffff)
  t862 = (extract<31:0>(v11038) & extract<31:0>(v10943))
  t863 = (v11040 | extract<31:0>(v11022))
  t864 = (v11048 + v10990)
  t865 = extract<63:56>(v11243)
  t866 = extract<55:48>(v11243)
  t867 = extract<47:40>(v11243)
  t868 = extract<39:32>(v11243)
  t869 = extract<31:24>(v11243)
  t870 = extract<23:16>(v11243)
  t871 = extract<15:8>(v11243)
  t872 = extract<63:56>(v11673)
  t873 = extract<55:48>(v11673)
  t874 = extract<47:40>(v11673)
  t875 = extract<39:32>(v11673)
  t876 = extract<31:24>(v11673)
  t877 = extract<23:16>(v11673)
  t878 = extract<15:8>(v11673)
  t879 = extract<63:56>(v11708)
  t880 = extract<55:48>(v11708)
  t881 = extract<47:40>(v11708)
  t882 = extract<39:32>(v11708)
  t883 = extract<31:24>(v11708)
  t884 = extract<23:16>(v11708)
  t885 = extract<15:8>(v11708)
  t886 = extract<63:56>(v11727)
  t887 = extract<55:48>(v11727)
  t888 = extract<47:40>(v11727)
  t889 = extract<39:32>(v11727)
  t890 = extract<31:24>(v11727)
  t891 = extract<23:16>(v11727)
  t892 = extract<15:8>(v11727)
  t893 = extract<63:56>(v11806)
  t894 = extract<55:48>(v11806)
  t895 = extract<47:40>(v11806)
  t896 = extract<39:32>(v11806)
  t897 = extract<31:24>(v11806)
  t898 = extract<23:16>(v11806)
  t899 = extract<15:8>(v11806)
  t900 = extract<63:56>(v20118)
  t901 = extract<55:48>(v20118)
  t902 = extract<47:40>(v20118)
  t903 = extract<39:32>(v20118)
  t904 = extract<63:56>(v20170)
  t905 = extract<55:48>(v20170)
  t906 = extract<47:40>(v20170)
  t907 = extract<39:32>(v20170)
  t908 = extract<31:24>(v20170)
  t909 = extract<23:16>(v20170)
  t910 = extract<15:8>(v20170)
  t911 = extract<63:56>(v20298)
  t912 = extract<55:48>(v20298)
  t913 = extract<47:40>(v20298)
  t914 = extract<39:32>(v20298)
  t915 = extract<31:24>(v20298)
  t916 = extract<23:16>(v20298)
  t917 = extract<15:8>(v20298)
  t918 = (extract<31:0>(v20226) * 0x7660db6b)
  t919 = extract<63:56>(v20871)
  t920 = extract<55:48>(v20871)
  t921 = extract<47:40>(v20871)
  t922 = extract<39:32>(v20871)
  t923 = extract<31:24>(v20871)
  t924 = extract<23:16>(v20871)
  t925 = extract<15:8>(v20871)
  t926 = extract<63:56>(v20884)
  t927 = extract<55:48>(v20884)
  t928 = extract<47:40>(v20884)
  t929 = extract<39:32>(v20884)
  t930 = extract<31:24>(v20884)
  t931 = extract<23:16>(v20884)
  t932 = extract<15:8>(v20884)
  t933 = extract<63:56>(v20897)
  t934 = extract<55:48>(v20897)
  t935 = extract<47:40>(v20897)
  t936 = extract<39:32>(v20897)
  t937 = extract<31:24>(v20897)
  t938 = extract<23:16>(v20897)
  t939 = extract<15:8>(v20897)
  t940 = extract<63:56>(v20910)
  t941 = extract<55:48>(v20910)
  t942 = extract<47:40>(v20910)
  t943 = extract<39:32>(v20910)
  t944 = extract<31:24>(v20910)
  t945 = extract<23:16>(v20910)
  t946 = extract<15:8>(v20910)
  t947 = extract<63:56>(v20923)
  t948 = extract<55:48>(v20923)
  t949 = extract<47:40>(v20923)
  t950 = extract<39:32>(v20923)
  t951 = extract<31:24>(v20923)
  t952 = extract<23:16>(v20923)
  t953 = extract<15:8>(v20923)
  t954 = extract<63:56>(v20936)
  t955 = extract<55:48>(v20936)
  t956 = extract<47:40>(v20936)
  t957 = extract<39:32>(v20936)
  t958 = extract<31:24>(v20936)
  t959 = extract<23:16>(v20936)
  t960 = extract<15:8>(v20936)
  t961 = extract<63:56>(v20949)
  t962 = extract<55:48>(v20949)
  t963 = extract<47:40>(v20949)
  t964 = extract<39:32>(v20949)
  t965 = extract<31:24>(v20949)
  t966 = extract<23:16>(v20949)
  t967 = extract<15:8>(v20949)
  t968 = extract<63:56>(v20962)
  t969 = extract<55:48>(v20962)
  t970 = extract<47:40>(v20962)
  t971 = extract<39:32>(v20962)
  t972 = extract<31:24>(v20962)
  t973 = extract<23:16>(v20962)
  t974 = extract<15:8>(v20962)
  t975 = extract<63:56>(v20274)
  t976 = extract<55:48>(v20274)
  t977 = extract<47:40>(v20274)
  t978 = extract<39:32>(v20274)
  t979 = extract<31:24>(v20274)
  t980 = extract<23:16>(v20274)
  t981 = extract<15:8>(v20274)
  t982 = extract<63:56>(v20999)
  t983 = extract<55:48>(v20999)
  t984 = extract<47:40>(v20999)
  t985 = extract<39:32>(v20999)
  t986 = extract<31:24>(v20999)
  t987 = extract<23:16>(v20999)
  t988 = extract<15:8>(v20999)
  t989 = extract<63:56>(v20819)
  t990 = extract<55:48>(v20819)
  t991 = extract<47:40>(v20819)
  t992 = extract<39:32>(v20819)
  t993 = extract<31:24>(v20819)
  t994 = extract<23:16>(v20819)
  t995 = extract<15:8>(v20819)
  t996 = extract<63:56>(v20851)
  t997 = extract<55:48>(v20851)
  t998 = extract<47:40>(v20851)
  t999 = extract<39:32>(v20851)
  t1000 = extract<31:24>(v20851)
  t1001 = extract<23:16>(v20851)
  t1002 = extract<15:8>(v20851)
  t1003 = (extract<31:0>(v21034) & 0x1)
  t1004 = extract<63:56>(v21259)
  t1005 = extract<55:48>(v21259)
  t1006 = extract<47:40>(v21259)
  t1007 = extract<39:32>(v21259)
  t1008 = extract<31:24>(v21259)
  t1009 = extract<23:16>(v21259)
  t1010 = extract<15:8>(v21259)
  t1011 = concat(v21569, v21563)
  t1012 = extract<127:120>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1013 = extract<119:112>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1014 = extract<111:104>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1015 = extract<103:96>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1016 = extract<95:88>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1017 = extract<87:80>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1018 = extract<79:72>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1019 = extract<71:64>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1020 = extract<63:56>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1021 = extract<55:48>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1022 = extract<47:40>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1023 = extract<39:32>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1024 = extract<31:24>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1025 = extract<23:16>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1026 = extract<15:8>(((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0))
  t1027 = ((concat(v21569, v21563) == 0x0) ? concat(v21567, v21565) : 0x0)
  t1028 = extract<63:56>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1029 = extract<55:48>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1030 = extract<47:40>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1031 = extract<39:32>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1032 = extract<31:24>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1033 = extract<23:16>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1034 = extract<15:8>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1035 = extract<127:120>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1036 = extract<119:112>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1037 = extract<111:104>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1038 = extract<103:96>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1039 = extract<95:88>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1040 = extract<87:80>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1041 = extract<79:72>(((concat(v21569, v21563) == 0x0) ? concat(v21569, v21563) : 0x0))
  t1042 = extract<63:56>(zext<?>(v21619))
  t1043 = extract<55:48>(zext<?>(v21619))
  t1044 = extract<47:40>(zext<?>(v21619))
  t1045 = extract<39:32>(zext<?>(v21619))
  t1046 = extract<31:24>(zext<?>(v21619))
  t1047 = extract<23:16>(zext<?>(v21619))
  t1048 = extract<15:8>(v21619)
  t1049 = extract<63:56>(v21631)
  t1050 = extract<55:48>(v21631)
  t1051 = extract<47:40>(v21631)
  t1052 = extract<39:32>(v21631)
  t1053 = extract<31:24>(v21631)
  t1054 = extract<23:16>(v21631)
  t1055 = extract<63:56>(v21651)
  t1056 = extract<55:48>(v21651)
  t1057 = extract<47:40>(v21651)
  t1058 = extract<39:32>(v21651)
  t1059 = extract<31:24>(v21651)
  t1060 = extract<23:16>(v21651)
  t1061 = extract<15:8>(v21651)
  t1062 = extract<63:56>(v21672)
  t1063 = extract<55:48>(v21672)
  t1064 = extract<47:40>(v21672)
  t1065 = extract<39:32>(v21672)
  t1066 = extract<31:24>(v21672)
  t1067 = extract<23:16>(v21672)
  t1068 = extract<15:8>(v21672)
  t1069 = (v21746 - v21757)
  t1070 = extract<63:56>(v22353)
  t1071 = extract<55:48>(v22353)
  t1072 = extract<47:40>(v22353)
  t1073 = extract<39:32>(v22353)
  t1074 = extract<31:24>(v22353)
  t1075 = extract<23:16>(v22353)
  t1076 = extract<15:8>(v22353)
  t1077 = extract<63:56>(v22366)
  t1078 = extract<55:48>(v22366)
  t1079 = extract<47:40>(v22366)
  t1080 = extract<39:32>(v22366)
  t1081 = extract<31:24>(v22366)
  t1082 = extract<23:16>(v22366)
  t1083 = extract<15:8>(v22366)
  t1084 = extract<63:56>(v22379)
  t1085 = extract<55:48>(v22379)
  t1086 = extract<47:40>(v22379)
  t1087 = extract<39:32>(v22379)
  t1088 = extract<31:24>(v22379)
  t1089 = extract<23:16>(v22379)
  t1090 = extract<15:8>(v22379)
  t1091 = extract<63:56>(v22405)
  t1092 = extract<55:48>(v22405)
  t1093 = extract<47:40>(v22405)
  t1094 = extract<39:32>(v22405)
  t1095 = extract<31:24>(v22405)
  t1096 = extract<23:16>(v22405)
  t1097 = extract<15:8>(v22405)
  t1098 = extract<63:56>(v22418)
  t1099 = extract<55:48>(v22418)
  t1100 = extract<47:40>(v22418)
  t1101 = extract<39:32>(v22418)
  t1102 = extract<31:24>(v22418)
  t1103 = extract<23:16>(v22418)
  t1104 = extract<15:8>(v22418)
  t1105 = extract<63:56>(v22433)
  t1106 = extract<55:48>(v22433)
  t1107 = extract<47:40>(v22433)
  t1108 = extract<39:32>(v22433)
  t1109 = extract<31:24>(v22433)
  t1110 = extract<23:16>(v22433)
  t1111 = extract<15:8>(v22433)
  t1112 = extract<63:56>(v22446)
  t1113 = extract<55:48>(v22446)
  t1114 = extract<47:40>(v22446)
  t1115 = extract<39:32>(v22446)
  t1116 = extract<31:24>(v22446)
  t1117 = extract<23:16>(v22446)
  t1118 = extract<15:8>(v22446)
  t1119 = extract<63:56>(v22459)
  t1120 = extract<55:48>(v22459)
  t1121 = extract<47:40>(v22459)
  t1122 = extract<39:32>(v22459)
  t1123 = extract<31:24>(v22459)
  t1124 = extract<23:16>(v22459)
  t1125 = extract<15:8>(v22459)
  t1126 = extract<63:56>(v22472)
  t1127 = extract<55:48>(v22472)
  t1128 = extract<47:40>(v22472)
  t1129 = extract<39:32>(v22472)
  t1130 = extract<31:24>(v22472)
  t1131 = extract<23:16>(v22472)
  t1132 = extract<15:8>(v22472)
  t1133 = extract<63:56>(v22485)
  t1134 = extract<55:48>(v22485)
  t1135 = extract<47:40>(v22485)
  t1136 = extract<39:32>(v22485)
  t1137 = extract<31:24>(v22485)
  t1138 = extract<23:16>(v22485)
  t1139 = extract<15:8>(v22485)
  t1140 = extract<63:56>(v22498)
  t1141 = extract<55:48>(v22498)
  t1142 = extract<47:40>(v22498)
  t1143 = extract<39:32>(v22498)
  t1144 = extract<31:24>(v22498)
  t1145 = extract<23:16>(v22498)
  t1146 = extract<15:8>(v22498)
  t1147 = extract<63:56>(v22563)
  t1148 = extract<55:48>(v22563)
  t1149 = extract<47:40>(v22563)
  t1150 = extract<39:32>(v22563)
  t1151 = extract<31:24>(v22563)
  t1152 = extract<23:16>(v22563)
  t1153 = extract<31:0>(v10285)
  t1154 = extract<63:56>(v22583)
  t1155 = extract<55:48>(v22583)
  t1156 = extract<47:40>(v22583)
  t1157 = extract<39:32>(v22583)
  t1158 = extract<63:56>(v22640)
  t1159 = extract<55:48>(v22640)
  t1160 = extract<47:40>(v22640)
  t1161 = extract<39:32>(v22640)
  t1162 = extract<63:56>(v22686)
  t1163 = extract<55:48>(v22686)
  t1164 = extract<47:40>(v22686)
  t1165 = extract<39:32>(v22686)
  t1166 = extract<31:24>(v22686)
  t1167 = extract<23:16>(v22686)
  t1168 = extract<15:8>(v22686)
  t1169 = extract<63:56>(v22738)
  t1170 = extract<55:48>(v22738)
  t1171 = extract<47:40>(v22738)
  t1172 = extract<39:32>(v22738)
  t1173 = extract<31:24>(v22738)
  t1174 = extract<23:16>(v22738)
  t1175 = extract<15:8>(v22738)
  t1176 = extract<63:56>(v22790)
  t1177 = extract<55:48>(v22790)
  t1178 = extract<47:40>(v22790)
  t1179 = extract<39:32>(v22790)
  t1180 = extract<31:24>(v22790)
  t1181 = extract<23:16>(v22790)
  t1182 = extract<15:8>(v22790)
  t1183 = extract<63:56>(v22842)
  t1184 = extract<55:48>(v22842)
  t1185 = extract<47:40>(v22842)
  t1186 = extract<39:32>(v22842)
  t1187 = extract<31:24>(v22842)
  t1188 = extract<23:16>(v22842)
  t1189 = extract<15:8>(v22842)
  t1190 = extract<63:56>(v22872)
  t1191 = extract<55:48>(v22872)
  t1192 = extract<47:40>(v22872)
  t1193 = extract<39:32>(v22872)
  t1194 = extract<31:24>(v22872)
  t1195 = extract<23:16>(v22872)
  t1196 = extract<15:8>(v22872)
  t1197 = extract<63:56>(v21746)
  t1198 = extract<55:48>(v21746)
  t1199 = extract<47:40>(v21746)
  t1200 = extract<39:32>(v21746)
  t1201 = extract<31:24>(v21746)
  t1202 = extract<23:16>(v21746)
  t1203 = extract<15:8>(v21746)
  t1204 = extract<63:56>(v22948)
  t1205 = extract<55:48>(v22948)
  t1206 = extract<47:40>(v22948)
  t1207 = extract<39:32>(v22948)
  t1208 = extract<31:24>(v22948)
  t1209 = extract<23:16>(v22948)
  t1210 = extract<15:8>(v22948)
  t1211 = extract<63:56>(v22981)
  t1212 = extract<55:48>(v22981)
  t1213 = extract<47:40>(v22981)
  t1214 = extract<39:32>(v22981)
  t1215 = extract<31:24>(v22981)
  t1216 = extract<23:16>(v22981)
  t1217 = extract<15:8>(v22981)
  t1218 = extract<63:56>(v23000)
  t1219 = extract<55:48>(v23000)
  t1220 = extract<47:40>(v23000)
  t1221 = extract<39:32>(v23000)
  t1222 = extract<31:24>(v23000)
  t1223 = extract<23:16>(v23000)
  t1224 = extract<15:8>(v23000)
  t1225 = extract<63:56>(v23031)
  t1226 = extract<55:48>(v23031)
  t1227 = extract<47:40>(v23031)
  t1228 = extract<39:32>(v23031)
  t1229 = extract<31:24>(v23031)
  t1230 = extract<23:16>(v23031)
  t1231 = extract<15:8>(v23031)
  t1232 = extract<31:0>(v23021)
  t1233 = (v23048 & 0x3fffffff)
  t1234 = extract<31:24>(v23051)
  t1235 = extract<23:16>(v23051)
  t1236 = extract<15:8>(v23051)
  t1237 = extract<31:0>((0x8 + v22431))
  t1238 = (v23066 & 0x3fffffff)
  t1239 = extract<31:0>(v23079)
  t1240 = (v23086 & 0x3fffffff)
  t1241 = extract<31:24>(v23091)
  t1242 = extract<23:16>(v23091)
  t1243 = extract<15:8>(v23091)
  t1244 = (v23069 - 0x8)
  t1245 = (extract<31:0>(v23079) + extract<31:0>(v23123))
  t1246 = extract<63:56>(v23089)
  t1247 = extract<55:48>(v23089)
  t1248 = extract<47:40>(v23089)
  t1249 = extract<39:32>(v23089)
  t1250 = extract<31:24>(v23089)
  t1251 = extract<23:16>(v23089)
  t1252 = extract<15:8>(v23089)
  t1253 = extract<63:56>(v23021)
  t1254 = extract<55:48>(v23021)
  t1255 = extract<47:40>(v23021)
  t1256 = extract<39:32>(v23021)
  t1257 = extract<31:24>(v23021)
  t1258 = extract<23:16>(v23021)
  t1259 = extract<15:8>(v23021)
  t1260 = (v23125 & 0x3fffffff)
  t1261 = extract<63:56>(v23176)
  t1262 = extract<55:48>(v23176)
  t1263 = extract<47:40>(v23176)
  t1264 = extract<39:32>(v23176)
  t1265 = extract<31:24>(v23176)
  t1266 = extract<23:16>(v23176)
  t1267 = extract<15:8>(v23176)
  t1268 = ((((v23117 == 1) ? 0x1 : 0x0) & ((v23188 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23176))
  t1269 = zext<?>(v23218)
  t1270 = extract<63:56>(v23238)
  t1271 = extract<55:48>(v23238)
  t1272 = extract<47:40>(v23238)
  t1273 = extract<39:32>(v23238)
  t1274 = extract<31:24>(v23238)
  t1275 = extract<23:16>(v23238)
  t1276 = extract<15:8>(v23238)
  t1277 = extract<63:56>(v23268)
  t1278 = extract<55:48>(v23268)
  t1279 = extract<47:40>(v23268)
  t1280 = extract<39:32>(v23268)
  t1281 = extract<31:24>(v23268)
  t1282 = extract<23:16>(v23268)
  t1283 = extract<15:8>(v23268)
  t1284 = extract<31:0>(v22955)
  t1285 = (v23296 ^ 0x95e527de)
  t1286 = (v23299 + 0xab3e261d)
  t1287 = extract<31:24>(v23307)
  t1288 = extract<23:16>(v23307)
  t1289 = extract<15:8>(v23307)
  t1290 = extract<7:0>(v23307)
  t1291 = extract<31:0>((0xc + v23021))
  t1292 = (v23323 & 0x3fffffff)
  t1293 = (v23326 - 0xc)
  t1294 = extract<31:0>((v23349 + v23134))
  t1295 = (v23351 & 0x3fffffff)
  t1296 = ((((v23343 == 1) ? 0x1 : 0x0) & ((v23375 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23176))
  t1297 = zext<?>(v23394)
  t1298 = extract<63:56>(v23412)
  t1299 = extract<55:48>(v23412)
  t1300 = extract<47:40>(v23412)
  t1301 = extract<39:32>(v23412)
  t1302 = extract<31:24>(v23412)
  t1303 = extract<23:16>(v23412)
  t1304 = extract<15:8>(v23412)
  t1305 = (v22639 & v22582)
  t1306 = extract<31:0>((v23432 + v23436))
  t1307 = extract<31:24>((v23432 + v23436))
  t1308 = extract<23:16>((v23432 + v23436))
  t1309 = extract<15:8>((v23432 + v23436))
  t1310 = (v23446 - v23438)
  t1311 = (v23462 - v23438)
  t1312 = extract<63:56>(v23488)
  t1313 = extract<55:48>(v23488)
  t1314 = extract<47:40>(v23488)
  t1315 = extract<39:32>(v23488)
  t1316 = extract<31:24>(v23488)
  t1317 = extract<23:16>(v23488)
  t1318 = extract<15:8>(v23488)
  t1319 = (v22639 & 0x7fff)
  t1320 = (v23446 & 0x7fff)
  t1321 = (v23471 & 0x7fff)
  t1322 = (v23471 & 0x2231)
  t1323 = (v23539 + v23539)
  t1324 = extract<31:0>((v23472 + v23535))
  t1325 = extract<63:56>(v23472)
  t1326 = extract<55:48>(v23472)
  t1327 = extract<47:40>(v23472)
  t1328 = extract<39:32>(v23472)
  t1329 = extract<31:24>(v23471)
  t1330 = extract<23:16>(v23471)
  t1331 = extract<15:8>(v23471)
  t1332 = (v23556 & 0x7fff)
  t1333 = -(v23547)
  t1334 = extract<31:0>((v23472 + v23579))
  t1335 = (v23587 + 0x2231)
  t1336 = (v23590 & 0x7fff)
  t1337 = (v22639 >> 0xf)
  t1338 = (v23611 & 0x7fff)
  t1339 = extract<31:24>(v23621)
  t1340 = extract<23:16>(v23621)
  t1341 = extract<15:8>(v23621)
  t1342 = extract<7:0>(v23621)
  t1343 = (v22582 >> 0xf)
  t1344 = (v23611 + v23638)
  t1345 = (v23438 >> 0xe)
  t1346 = (extract<15:0>(v23507) - extract<15:0>(v23515))
  t1347 = (extract<15:0>(v23525) - extract<15:0>(v23515))
  t1348 = (v23646 + extract<31:0>(v23678))
  t1349 = (v23697 & 0x7fff)
  t1350 = (v23697 - v23655)
  t1351 = (v23716 - extract<31:0>(v23695))
  t1352 = (v23725 & 0x7fff)
  t1353 = extract<31:24>(v23736)
  t1354 = extract<23:16>(v23736)
  t1355 = extract<15:8>(v23736)
  t1356 = (v23570 - 0x2231)
  t1357 = extract<31:0>((v23726 + v23777))
  t1358 = extract<63:56>(v23780)
  t1359 = extract<55:48>(v23780)
  t1360 = extract<47:40>(v23780)
  t1361 = extract<39:32>(v23780)
  t1362 = extract<31:24>((v23726 + v23777))
  t1363 = extract<23:16>((v23726 + v23777))
  t1364 = extract<15:8>((v23726 + v23777))
  t1365 = (v23725 + v23725)
  t1366 = (v23793 & 0x198a)
  t1367 = (extract<15:0>(v23599) - extract<15:0>(v23570))
  t1368 = (0xcc5 + v23779)
  t1369 = (v23829 - extract<31:0>(v23825))
  t1370 = (v23840 - v23802)
  t1371 = (v23849 << 0xf)
  t1372 = (v23860 | v23599)
  t1373 = extract<31:24>(v23868)
  t1374 = extract<23:16>(v23868)
  t1375 = extract<15:8>(v23868)
  t1376 = (v23829 & 0x7fff)
  t1377 = (v23849 & 0x7fff)
  t1378 = (v22639 >> 0x1e)
  t1379 = extract<63:56>(v23904)
  t1380 = extract<55:48>(v23904)
  t1381 = extract<47:40>(v23904)
  t1382 = extract<39:32>(v23904)
  t1383 = extract<31:24>(v23903)
  t1384 = extract<23:16>(v23903)
  t1385 = extract<15:8>(v23903)
  t1386 = (v22582 >> 0x1e)
  t1387 = extract<63:56>(v23927)
  t1388 = extract<55:48>(v23927)
  t1389 = extract<47:40>(v23927)
  t1390 = extract<39:32>(v23927)
  t1391 = extract<31:24>(v23926)
  t1392 = extract<23:16>(v23926)
  t1393 = extract<15:8>(v23926)
  t1394 = (v22582 >> 0x1d)
  t1395 = extract<31:24>(v23947)
  t1396 = extract<23:16>(v23947)
  t1397 = extract<15:8>(v23947)
  t1398 = (v22639 >> 0x1d)
  t1399 = extract<31:24>(v23964)
  t1400 = extract<23:16>(v23964)
  t1401 = extract<15:8>(v23964)
  t1402 = extract<7:0>(v23964)
  t1403 = (v23964 & v23947)
  t1404 = extract<31:24>(v23979)
  t1405 = extract<23:16>(v23979)
  t1406 = extract<15:8>(v23979)
  t1407 = extract<7:0>(v23979)
  t1408 = (extract<15:0>(v23621) - extract<15:0>(v23708))
  t1409 = (v23638 + extract<31:0>(v23678))
  t1410 = (v24006 & 0x7fff)
  t1411 = (extract<31:0>((v23726 + v23777)) & 0x7fff)
  t1412 = (v23885 - 0xcc5)
  t1413 = (extract<15:0>(v23736) - extract<15:0>(v23708))
  t1414 = (v23655 + extract<31:0>(v23695))
  t1415 = -(v24083)
  t1416 = (v24092 & 0x7fff)
  t1417 = (extract<15:0>(v23893) - extract<15:0>(v23885))
  t1418 = extract<31:0>(v23825)
  t1419 = extract<63:56>(v24156)
  t1420 = extract<55:48>(v24156)
  t1421 = extract<47:40>(v24156)
  t1422 = extract<39:32>(v24156)
  t1423 = (v23903 + v23926)
  t1424 = (((extract<7:0>(v24203) + (((((~(v23672) & ~(v23676)) == 1) ? 0x1 : 0x0) & ((v24020 == 1) ? 0x1 : 0x0)) | (((~(v23998) & ~(v24002)) == 1) ? 0x1 : 0x0))) + (((v24058 == 1) ? 0x1 : 0x0) | (((v23771 == 1) ? 0x1 : 0x0) & ((v24043 == 1) ? 0x1 : 0x0)))) - (((((((~(v23689) & ~(v23693)) == 1) ? 0x1 : 0x0) & ((v24106 == 1) ? 0x1 : 0x0)) | (((~(v24075) & ~(v24079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v23979)) + (((((~(v23819) & ~(v23823)) == 1) ? 0x1 : 0x0) & ((v24142 == 1) ? 0x1 : 0x0)) | (((~(v24126) & ~(v24130)) == 1) ? 0x1 : 0x0))))
  t1425 = zext<?>(v24236)
  t1426 = (v24237 << 0x1e)
  t1427 = (v23868 & 0x3fffffff)
  t1428 = (v24252 | v24240)
  t1429 = extract<31:24>(v24260)
  t1430 = extract<23:16>(v24260)
  t1431 = extract<15:8>(v24260)
  t1432 = extract<31:0>((0x10 + v24275))
  t1433 = (v24277 & 0x3fffffff)
  t1434 = (v24280 - 0x10)
  t1435 = (extract<31:0>(v24305) + extract<31:0>(v24303))
  t1436 = (v24307 & 0x3fffffff)
  t1437 = ((((v24297 == 1) ? 0x1 : 0x0) & ((v24337 == 1) ? 0x1 : 0x0)) + v23215)
  t1438 = zext<?>(v24356)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18177262a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18042c34b: mov rbp, rsp
    rbp = v2770;

    // 0x18042c35c: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18042c361: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18042c369: mov r15, r12
    r15 = v2673;

    // 0x18042c386: imul rdx, rax
    rdx = t1;

    // 0x18042c38a: mov r12d, edx
    r12 = t2;

    // 0x18042c38d: and r12d, edi
    r12 = t3;

    // 0x18042c390: mov rax, rsi
    rax = v2803;

    // 0x18042c393: add esi, edx
    rsi = t4;

    // 0x18042c395: mov r8d, eax
    r8 = t5;

    // 0x18042c398: and r8d, edi
    r8 = t6;

    // 0x18042c39b: and esi, edi
    rsi = t7;

    // 0x18042c39d: lea ecx, [rdx + rax]
    rcx = t8;

    // 0x18042c3a0: add ecx, -0x24
    rcx = t9;

    // 0x18042c3a3: mov r9, rax
    r9 = v2841;

    // 0x18042c3a6: mov rax, rdx
    rax = v2826;

    // 0x18042c3a9: and ecx, edi
    rcx = t10;

    // 0x18042c3ab: mov rdx, r9
    rdx = v2883;

    // 0x18042c3ae: mov r13, r9
    r13 = v2883;

    // 0x18042c3b8: shr rdx, 0x18
    rdx = t11;

    // 0x18042c3bc: mov ebx, edx
    rbx = t12;

    // 0x18042c3be: and ebx, edi
    rbx = t13;

    // 0x18042c3c0: mov r9, rax
    r9 = v2885;

    // 0x18042c3c3: mov r14, rax
    r14 = v2885;

    // 0x18042c3c6: shr r9, 0x18
    r9 = t14;

    // 0x18042c3ca: mov eax, r9d
    rax = t15;

    // 0x18042c3d4: and eax, edi
    rax = t16;

    // 0x18042c3e3: seta dil
    rdi = t17;

    // 0x18042c3e7: add r9d, edi
    r9 = t18;

    // 0x18042c3ea: add edx, r9d
    rdx = t19;

    // 0x18042c3ed: mov r11d, edx
    r11 = t19;

    // 0x18042c3f0: and r11d, eax
    r11 = t20;

    // 0x18042c3fb: setb sil
    rsi = t21;

    // 0x18042c3ff: lea r10d, [rsi + rdx]
    r10 = t22;

    // 0x18042c403: dec r10d
    r10 = t23;

    // 0x18042c406: mov r8, r10
    r8 = v3036;

    // 0x18042c409: shl r8, 0x18
    r8 = t24;

    // 0x18042c40d: or rcx, r8
    rcx = t25;

    // 0x18042c410: mov r8, r13
    r8 = v2897;

    // 0x18042c413: shr r8, 0x30
    r8 = t26;

    // 0x18042c417: mov r13, r14
    r13 = v2930;

    // 0x18042c41a: mov rax, r14
    rax = v2930;

    // 0x18042c424: shr r13, 0x30
    r13 = t27;

    // 0x18042c42e: seta r14b
    r14 = t28;

    // 0x18042c43b: sete bl
    rbx = t29;

    // 0x18042c43e: and ebx, edi
    rbx = t30;

    // 0x18042c440: or ebx, r14d
    rbx = t31;

    // 0x18042c443: not r10d
    r10 = t32;

    // 0x18042c44f: lea edx, [rsi + rdx]
    rdx = t33;

    // 0x18042c452: setne dil
    rdi = t34;

    // 0x18042c45f: sete r9b
    r9 = t35;

    // 0x18042c463: and r9d, esi
    r9 = t36;

    // 0x18042c466: or r9d, edi
    r9 = t37;

    // 0x18042c469: add r8d, r13d
    r8 = t38;

    // 0x18042c470: add r8d, ebx
    r8 = t39;

    // 0x18042c473: lea edx, [r9 + r8]
    rdx = t40;

    // 0x18042c477: dec edx
    rdx = t41;

    // 0x18042c479: shl rdx, 0x30
    rdx = t42;

    // 0x18042c487: and rcx, rsi
    rcx = t43;

    // 0x18042c48a: or rcx, rdx
    rcx = t44;

    // 0x18042c494: mov r14, r15
    r14 = v2807;

    // 0x18042c497: mov r15, qword ptr [r15 + 0x198]
    r15 = v2731;

    // 0x18042c4d9: mov rdi, rdx
    rdi = v3326;

    // 0x18042c4dc: mov r10, rdx
    r10 = v3326;

    // 0x18042c4df: sub rdi, rcx
    rdi = t45;

    // 0x18042c4e2: imul rdi, rsi
    rdi = v3332;

    // 0x18042c4ea: mov r11, rsi
    r11 = v3324;

    // 0x18042c4f4: mov rdx, qword ptr [r14 + 0xa0]
    rdx = v2055;

    // 0x18042c4fb: lea r8d, [rdx + rax]
    r8 = t46;

    // 0x18042c504: and r8d, ebx
    r8 = t47;

    // 0x18042c507: mov rsi, rdx
    rsi = v3368;

    // 0x18042c50a: mov r9, rdx
    r9 = v3368;

    // 0x18042c514: shr rsi, 0x18
    rsi = t48;

    // 0x18042c51d: seta dl
    rdx = t49;

    // 0x18042c520: add esi, edx
    rsi = t50;

    // 0x18042c522: mov rax, qword ptr [rbp - 0x198]
    rax = v2932;

    // 0x18042c529: lea ecx, [rsi + rax]
    rcx = t51;

    // 0x18042c52c: mov edi, ecx
    rdi = t51;

    // 0x18042c52e: shl rcx, 0x18
    rcx = t52;

    // 0x18042c532: or r8, rcx
    r8 = t53;

    // 0x18042c535: and edi, ebx
    rdi = t54;

    // 0x18042c537: mov rcx, r9
    rcx = v3385;

    // 0x18042c53a: shr rcx, 0x30
    rcx = t55;

    // 0x18042c53e: add ecx, r13d
    rcx = t56;

    // 0x18042c546: seta bl
    rbx = t57;

    // 0x18042c551: sete al
    rax = t58;

    // 0x18042c554: and eax, edx
    rax = t59;

    // 0x18042c556: or eax, ebx
    rax = t60;

    // 0x18042c558: add eax, ecx
    rax = t61;

    // 0x18042c55a: shl rax, 0x30
    rax = t62;

    // 0x18042c568: and r8, rcx
    r8 = t63;

    // 0x18042c56b: or r8, rax
    r8 = t64;

    // 0x18042c575: sub r10, r8
    r10 = t65;

    // 0x18042c578: imul r10, r11
    r10 = v3570;

    // 0x18042c5af: mov rax, qword ptr [r14 + 0x170]
    rax = v2411;

    // 0x18042c5dc: mov r9, rcx
    r9 = v3673;

    // 0x18042c658: mov rsi, r9
    rsi = v3697;

    // 0x18042c671: mov r10, rsi
    r10 = v3933;

    // 0x18042c68c: mov r13, r8
    r13 = v3974;

    // 0x18042c696: mov r11, r10
    r11 = v3972;

    // 0x18042c9d6: mov rdi, qword ptr [rbp - 0x200]
    rdi = v4497;

    // 0x18042ca11: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4833;

    // 0x18042ca1b: mov rax, qword ptr [rbp - 0x178]
    rax = v4665;

    // 0x18042cb83: mov r12, r10
    r12 = v5598;

    // 0x18042cc52: mov rdx, r12
    rdx = v5855;

    // 0x18042cdaa: mov rcx, qword ptr [rbp - 0x280]
    rcx = v2673;

    // 0x18042cdb1: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x18042cdbb: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x18042cdc6: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x18042cdd1: mov rdx, qword ptr [rcx + 0xb8]
    rdx = v2054;

    // 0x18042cddc: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2398;

    // 0x18042cdea: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v2051;

    // 0x18042cdf5: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x18042ce11: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2058;

    // 0x18042ce1f: mov rdx, qword ptr [rcx + 0x138]
    rdx = v2053;

    // 0x18042ce2d: mov rdx, qword ptr [rcx + 0x178]
    rdx = v2057;

    // 0x18042ce49: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3249;

    // 0x18042ce50: mov r12, qword ptr [rbp - 0x18]
    r12 = v3340;

    // 0x18042cf17: mov rax, qword ptr [rbp - 0x108]
    rax = v3552;

    // 0x18042cf1e: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3578;

    // 0x18042cf41: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3269;

    // 0x18042cf5c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6784;

    // 0x18042d021: mov r15, r8
    r15 = v7480;

    // 0x18042d041: mov r12, r8
    r12 = v7509;

    // 0x18042d0a5: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6758;

    // 0x18042d0ac: mov r8, r10
    r8 = v7602;

    // 0x18042d0af: xor r8, rdx
    r8 = t66;

    // 0x18042d0b2: imul r8, rdx
    r8 = t67;

    // 0x18042d0b6: mov rcx, r8
    rcx = v7613;

    // 0x18042d0b9: shr rcx, 0x3c
    rcx = t68;

    // 0x18042d0bd: mov rdi, r8
    rdi = v7613;

    // 0x18042d0c0: shr rdi, 0x20
    rdi = t69;

    // 0x18042d0c4: shr rdi, cl
    rdi = t70;

    // 0x18042d0c7: xor rdi, r8
    rdi = t71;

    // 0x18042d0d4: mov r9, r10
    r9 = v7602;

    // 0x18042d0d7: xor r9, r8
    r9 = t72;

    // 0x18042d0da: imul r9, r8
    r9 = t73;

    // 0x18042d0de: mov rcx, r9
    rcx = v7660;

    // 0x18042d0e1: shr rcx, 0x3c
    rcx = t74;

    // 0x18042d0e5: mov rax, r9
    rax = v7660;

    // 0x18042d0e8: shr rax, 0x20
    rax = t75;

    // 0x18042d0ec: shr rax, cl
    rax = t76;

    // 0x18042d0ef: imul rdi, rdx
    rdi = t77;

    // 0x18042d0f3: xor rax, r9
    rax = t78;

    // 0x18042d0f6: imul rax, r8
    rax = t79;

    // 0x18042d108: mov r8, r10
    r8 = v7602;

    // 0x18042d10b: mov rax, r10
    rax = v7602;

    // 0x18042d10e: xor r8, rdx
    r8 = t80;

    // 0x18042d111: imul r8, rdx
    r8 = t81;

    // 0x18042d115: mov rcx, r8
    rcx = v7728;

    // 0x18042d118: shr rcx, 0x3c
    rcx = t82;

    // 0x18042d11c: mov r9, r8
    r9 = v7728;

    // 0x18042d11f: shr r9, 0x20
    r9 = t83;

    // 0x18042d123: shr r9, cl
    r9 = t84;

    // 0x18042d126: xor r9, r8
    r9 = t85;

    // 0x18042d129: imul r9, rdx
    r9 = t86;

    // 0x18042d12d: xor r9, rdi
    r9 = t87;

    // 0x18042d13a: xor r8, r9
    r8 = t88;

    // 0x18042d147: mov r9, r10
    r9 = v7602;

    // 0x18042d14a: xor r9, rdx
    r9 = t89;

    // 0x18042d14d: imul r9, rdx
    r9 = t90;

    // 0x18042d151: mov rcx, r9
    rcx = v7795;

    // 0x18042d154: shr rcx, 0x3c
    rcx = t91;

    // 0x18042d158: mov r10, r9
    r10 = v7795;

    // 0x18042d15b: shr r10, 0x20
    r10 = t92;

    // 0x18042d15f: shr r10, cl
    r10 = t93;

    // 0x18042d162: xor r10, r9
    r10 = t94;

    // 0x18042d165: imul r10, rdx
    r10 = t95;

    // 0x18042d169: xor r10, rdi
    r10 = t96;

    // 0x18042d176: xor rcx, r10
    rcx = t97;

    // 0x18042d184: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7366;

    // 0x18042d196: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7404;

    // 0x18042d1a2: mov rdx, qword ptr [rbp - 8]
    rdx = v7442;

    // 0x18042d1e5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7700;

    // 0x18042d1e9: xor rsi, rdi
    rsi = t98;

    // 0x18042d1fa: add rdx, rsi
    rdx = t99;

    // 0x18042d200: or rcx, r8
    rcx = t100;

    // 0x18042d20a: sete r9b
    r9 = t101;

    // 0x18042d218: mov r10, rax
    r10 = v7719;

    // 0x18042d21b: xor r10, r8
    r10 = t102;

    // 0x18042d21e: imul r10, r8
    r10 = t103;

    // 0x18042d222: mov rcx, r10
    rcx = v8060;

    // 0x18042d225: shr rcx, 0x3c
    rcx = t104;

    // 0x18042d229: mov r11, r10
    r11 = v8060;

    // 0x18042d22c: shr r11, 0x20
    r11 = t105;

    // 0x18042d230: shr r11, cl
    r11 = t106;

    // 0x18042d23a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7328;

    // 0x18042d245: xor r11, r10
    r11 = t107;

    // 0x18042d248: imul r11, r8
    r11 = t108;

    // 0x18042d24c: xor r11, rdi
    r11 = t109;

    // 0x18042d259: xor rax, r11
    rax = t110;

    // 0x18042d268: sete al
    rax = t111;

    // 0x18042d26b: and eax, r9d
    rax = t112;

    // 0x18042d275: imul rdx, rax
    rdx = t113;

    // 0x18042d2aa: mov r10, rax
    r10 = v8171;

    // 0x18042d2bc: mov rdi, r9
    rdi = v8177;

    // 0x18042d2de: or r15, r10
    r15 = v8276;

    // 0x18042d2e1: mov r10, r9
    r10 = v8177;

    // 0x18042d31f: or r15, rsi
    r15 = v8376;

    // 0x18042d32c: mov rsi, r15
    rsi = v8392;

    // 0x18042d32f: xor rsi, rdi
    rsi = v8399;

    // 0x18042d336: mov rcx, rsi
    rcx = v8410;

    // 0x18042d33d: mov rax, rsi
    rax = v8410;

    // 0x18042d354: mov r8, r15
    r8 = v8392;

    // 0x18042d357: xor r8, rsi
    r8 = v8446;

    // 0x18042d35e: mov rcx, r8
    rcx = v8457;

    // 0x18042d365: mov r12, r8
    r12 = v8457;

    // 0x18042d36c: shr r12, cl
    r12 = v8472;

    // 0x18042d37d: mov rcx, r12
    rcx = v8501;

    // 0x18042d380: sub rcx, rdx
    rcx = t114;

    // 0x18042d38d: add rbx, rcx
    rbx = t115;

    // 0x18042d39a: mov r8, r15
    r8 = v8392;

    // 0x18042d39d: xor r8, rdi
    r8 = v8528;

    // 0x18042d3a4: mov rcx, r8
    rcx = v8539;

    // 0x18042d3ab: mov rsi, r8
    rsi = v8539;

    // 0x18042d3c9: mov r8, r15
    r8 = v8392;

    // 0x18042d3cc: xor r8, rdi
    r8 = v8586;

    // 0x18042d3d3: mov rcx, r8
    rcx = v8597;

    // 0x18042d3da: mov r11, r8
    r11 = v8597;

    // 0x18042d3f1: mov r9, rcx
    r9 = v8628;

    // 0x18042d42f: mov r8, r15
    r8 = v8392;

    // 0x18042d432: xor r8, rsi
    r8 = v8711;

    // 0x18042d439: mov rcx, r8
    rcx = v8722;

    // 0x18042d440: mov r11, r8
    r11 = v8722;

    // 0x18042d447: shr r11, cl
    r11 = v8737;

    // 0x18042d47d: add rbx, rdx
    rbx = v8165;

    // 0x18042d48a: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3269;

    // 0x18042d4a9: add rax, qword ptr [rbp - 0x208]
    rax = t116;

    // 0x18042d4ba: mov rsi, rax
    rsi = v8848;

    // 0x18042d4bd: xor rsi, rdi
    rsi = t117;

    // 0x18042d4c0: imul rsi, rdi
    rsi = t118;

    // 0x18042d4c4: mov rcx, rsi
    rcx = v8867;

    // 0x18042d4c7: shr rcx, 0x3c
    rcx = t119;

    // 0x18042d4cb: mov rdx, rsi
    rdx = v8867;

    // 0x18042d4ce: shr rdx, 0x20
    rdx = t120;

    // 0x18042d4d2: shr rdx, cl
    rdx = t121;

    // 0x18042d4d5: xor rdx, rsi
    rdx = t122;

    // 0x18042d4e2: mov r11, rax
    r11 = v8848;

    // 0x18042d4e5: xor r11, rsi
    r11 = t123;

    // 0x18042d4e8: imul r11, rsi
    r11 = t124;

    // 0x18042d4ec: mov rcx, r11
    rcx = v8914;

    // 0x18042d4ef: shr rcx, 0x3c
    rcx = t125;

    // 0x18042d4f3: mov r8, r11
    r8 = v8914;

    // 0x18042d4f6: shr r8, 0x20
    r8 = t126;

    // 0x18042d4fa: shr r8, cl
    r8 = t127;

    // 0x18042d4fd: imul rdx, rdi
    rdx = t128;

    // 0x18042d501: xor r8, r11
    r8 = t129;

    // 0x18042d504: imul r8, rsi
    r8 = t130;

    // 0x18042d508: xor r8, rdx
    r8 = t131;

    // 0x18042d515: mov rdi, rax
    rdi = v8848;

    // 0x18042d518: xor rdi, rsi
    rdi = t132;

    // 0x18042d51b: imul rdi, rsi
    rdi = t133;

    // 0x18042d51f: mov rcx, rdi
    rcx = v8976;

    // 0x18042d522: shr rcx, 0x3c
    rcx = t134;

    // 0x18042d526: mov r11, rdi
    r11 = v8976;

    // 0x18042d529: shr r11, 0x20
    r11 = t135;

    // 0x18042d52d: shr r11, cl
    r11 = t136;

    // 0x18042d53a: xor rcx, r8
    rcx = t137;

    // 0x18042d53d: xor r11, rdi
    r11 = t138;

    // 0x18042d540: imul r11, rsi
    r11 = t139;

    // 0x18042d544: xor r11, rdx
    r11 = t140;

    // 0x18042d551: xor rsi, r11
    rsi = t141;

    // 0x18042d554: mov r11, qword ptr [rbp - 0x138]
    r11 = v3324;

    // 0x18042d56b: sub r8, rbx
    r8 = t142;

    // 0x18042d579: imul r8, rdi
    r8 = v9054;

    // 0x18042d57d: mov r9, r8
    r9 = v9075;

    // 0x18042d580: or rsi, rcx
    rsi = t143;

    // 0x18042d583: sete sil
    rsi = t144;

    // 0x18042d591: mov r8, rax
    r8 = v8848;

    // 0x18042d594: xor r8, rdi
    r8 = t145;

    // 0x18042d597: imul r8, rdi
    r8 = t146;

    // 0x18042d59b: mov rcx, r8
    rcx = v9101;

    // 0x18042d59e: shr rcx, 0x3c
    rcx = t147;

    // 0x18042d5a2: mov r14, r8
    r14 = v9101;

    // 0x18042d5a5: shr r14, 0x20
    r14 = t148;

    // 0x18042d5a9: shr r14, cl
    r14 = t149;

    // 0x18042d5ac: xor r14, r8
    r14 = t150;

    // 0x18042d5af: imul r14, rdi
    r14 = t151;

    // 0x18042d5b3: and sil, r11b
    rsi = t152;

    // 0x18042d5b6: xor r14, rdx
    r14 = t153;

    // 0x18042d5cc: sete r11b
    r11 = t154;

    // 0x18042d5d0: movzx ecx, sil
    rcx = t155;

    // 0x18042d5d4: and r11d, ecx
    r11 = t156;

    // 0x18042d5e8: xor rax, rsi
    rax = t157;

    // 0x18042d5eb: imul rax, rsi
    rax = t158;

    // 0x18042d5ef: mov rcx, rax
    rcx = v9201;

    // 0x18042d5f2: shr rcx, 0x3c
    rcx = t159;

    // 0x18042d5f6: mov rdi, rax
    rdi = v9201;

    // 0x18042d5f9: shr rdi, 0x20
    rdi = t160;

    // 0x18042d5fd: shr rdi, cl
    rdi = t161;

    // 0x18042d600: xor rdi, rax
    rdi = t162;

    // 0x18042d603: imul rdi, rsi
    rdi = t163;

    // 0x18042d607: xor rdi, rdx
    rdi = t164;

    // 0x18042d611: mov rax, rdi
    rax = v9241;

    // 0x18042d614: sub rax, rbx
    rax = t165;

    // 0x18042d617: mov r14, r9
    r14 = v9079;

    // 0x18042d61a: sub rax, r9
    rax = t166;

    // 0x18042d627: add r13, rax
    r13 = t167;

    // 0x18042d634: mov r8, qword ptr [rbp - 0x278]
    r8 = v3658;

    // 0x18042d63b: mov rsi, r8
    rsi = v9291;

    // 0x18042d63e: xor rsi, r10
    rsi = v9289;

    // 0x18042d645: mov rcx, rsi
    rcx = v9302;

    // 0x18042d64c: mov rdx, rsi
    rdx = v9302;

    // 0x18042d660: mov rax, r8
    rax = v9291;

    // 0x18042d663: xor rax, r9
    rax = v9331;

    // 0x18042d66a: mov rcx, rax
    rcx = v9342;

    // 0x18042d671: mov rdi, rax
    rdi = v9342;

    // 0x18042d6a3: mov rdx, r8
    rdx = v9291;

    // 0x18042d6a6: mov r10, r8
    r10 = v9291;

    // 0x18042d6a9: xor rdx, rax
    rdx = v9409;

    // 0x18042d6b0: mov rcx, rdx
    rcx = v9422;

    // 0x18042d6b7: mov r8, rdx
    r8 = v9422;

    // 0x18042d6be: shr r8, cl
    r8 = v9437;

    // 0x18042d6d8: mov rdx, r13
    rdx = v9281;

    // 0x18042d6db: imul rdx, r11
    rdx = t168;

    // 0x18042d6df: mov rax, qword ptr [rbp - 0x178]
    rax = v6732;

    // 0x18042d6e6: lea r13, [rbx + rax]
    r13 = t169;

    // 0x18042d6ea: lea r9, [r14 + rdx]
    r9 = t170;

    // 0x18042d6ee: mov r11, rdx
    r11 = v9480;

    // 0x18042d6ff: add r13, r9
    r13 = t171;

    // 0x18042d705: sete dl
    rdx = t172;

    // 0x18042d708: and dl, byte ptr [rbp - 0x138]
    rdx = t172;

    // 0x18042d718: mov rax, r10
    rax = v9413;

    // 0x18042d71b: xor rax, rsi
    rax = v9538;

    // 0x18042d722: mov rcx, rax
    rcx = v9549;

    // 0x18042d729: mov r8, rax
    r8 = v9549;

    // 0x18042d76b: xor r10, rax
    r10 = v9630;

    // 0x18042d772: mov rcx, r10
    rcx = v9639;

    // 0x18042d779: mov rsi, r10
    rsi = v9639;

    // 0x18042d794: mov rax, rsi
    rax = v9679;

    // 0x18042d79e: sub rax, rbx
    rax = t173;

    // 0x18042d7a1: sub rax, r14
    rax = t174;

    // 0x18042d7a4: sub rax, r11
    rax = t175;

    // 0x18042d7b1: add r10, rax
    r10 = t176;

    // 0x18042d7b8: add r9, rbx
    r9 = t177;

    // 0x18042d7bb: add r9, r10
    r9 = v9748;

    // 0x18042d7c8: sub r11, r9
    r11 = t178;

    // 0x18042d7cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v7868;

    // 0x18042d7d9: mov rcx, qword ptr [rax + rcx]
    rcx = v8091;

    // 0x18042d7e7: mov rax, rcx
    rax = v9778;

    // 0x18042d7ea: mov rdx, rcx
    rdx = v9778;

    // 0x18042d7f4: mov rcx, rax
    rcx = v9793;

    // 0x18042d7fb: mov rbx, rax
    rbx = v9793;

    // 0x18042d812: mov r9, rdx
    r9 = v9784;

    // 0x18042d81c: mov rcx, r9
    rcx = v9840;

    // 0x18042d823: mov rdi, r9
    rdi = v9840;

    // 0x18042d845: mov rsi, rdx
    rsi = v9784;

    // 0x18042d856: mov rcx, rsi
    rcx = v9913;

    // 0x18042d85d: mov r9, rsi
    r9 = v9913;

    // 0x18042d88b: add r13, r10
    r13 = v9514;

    // 0x18042d88e: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3269;

    // 0x18042d898: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7276;

    // 0x18042d8b1: add r13, r11
    r13 = v9978;

    // 0x18042d8b7: sete r14b
    r14 = t179;

    // 0x18042d8bb: and r14b, dil
    r14 = t179;

    // 0x18042d8c8: mov rsi, rdx
    rsi = v9784;

    // 0x18042d8d2: mov rcx, rsi
    rcx = v10051;

    // 0x18042d8d9: mov r9, rsi
    r9 = v10051;

    // 0x18042d8e0: shr r9, cl
    r9 = v10066;

    // 0x18042d90a: add rax, qword ptr [rbp - 0x10]
    rax = t180;

    // 0x18042d90e: imul rax, qword ptr [rbp - 0x170]
    rax = t181;

    // 0x18042d916: sub r12, rax
    r12 = t182;

    // 0x18042d919: mov rsi, rax
    rsi = v10127;

    // 0x18042d92d: add rdx, r12
    rdx = t183;

    // 0x18042d958: mov rax, qword ptr [rbp - 0x18]
    rax = v7885;

    // 0x18042d95c: mov rax, qword ptr [rax + r8]
    rax = v8091;

    // 0x18042d967: mov rax, qword ptr [rbp - 8]
    rax = v7902;

    // 0x18042d96b: mov r12, qword ptr [rax + r8]
    r12 = v8091;

    // 0x18042d96f: mov rax, qword ptr [rbp - 0x100]
    rax = v7917;

    // 0x18042d976: mov rax, qword ptr [rax + r8]
    rax = v8091;

    // 0x18042d981: mov rax, qword ptr [rbp - 0xf8]
    rax = v7932;

    // 0x18042d988: mov rax, qword ptr [rax + r8]
    rax = v8091;

    // 0x18042d993: mov rax, qword ptr [rbp - 0xf0]
    rax = v7947;

    // 0x18042d99a: mov rax, qword ptr [rax + r8]
    rax = v8091;

    // 0x18042d9a5: mov rax, qword ptr [rbp - 0xb8]
    rax = v7962;

    // 0x18042d9ac: mov rax, qword ptr [rax + r8]
    rax = v8091;

    // 0x18042d9c6: lea rax, [rsi + rdx]
    rax = v10139;

    // 0x18042d9d1: neg rax
    rax = t184;

    // 0x18042d9db: sub rax, qword ptr [rbp - 0x178]
    rax = t185;

    // 0x18042d9e2: add r9, rax
    r9 = t186;

    // 0x18042d9e5: imul r9, qword ptr [rbp - 0x108]
    r9 = v10325;

    // 0x18042d9f4: sub rax, r9
    rax = t187;

    // 0x18042d9f7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7977;

    // 0x18042d9fe: add rax, qword ptr [rcx + r8]
    rax = t188;

    // 0x18042da13: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v9784;

    // 0x18042da21: mov rcx, rsi
    rcx = v10388;

    // 0x18042da28: mov r9, rsi
    r9 = v10388;

    // 0x18042da49: mov rax, r9
    rax = v10437;

    // 0x18042da4c: sub rax, qword ptr [rbp - 0x158]
    rax = t189;

    // 0x18042da53: sub rax, qword ptr [rbp - 0xe8]
    rax = t190;

    // 0x18042da5a: sub rax, qword ptr [rbp - 0xe0]
    rax = t191;

    // 0x18042da61: sub rax, r10
    rax = v10473;

    // 0x18042da64: sub rax, r11
    rax = v10481;

    // 0x18042da71: add rcx, rax
    rcx = t192;

    // 0x18042da7f: add rcx, r13
    rcx = v10016;

    // 0x18042da89: mov rax, qword ptr [rbp - 0xc0]
    rax = v2883;

    // 0x18042da90: sub r12, rax
    r12 = t193;

    // 0x18042da93: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9999;

    // 0x18042da9a: or r10, rdi
    r10 = v10419;

    // 0x18042daa8: add r12, rax
    r12 = v10541;

    // 0x18042dabc: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3269;

    // 0x18042dac6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6758;

    // 0x18042dacd: sub rsi, rax
    rsi = t194;

    // 0x18042dada: add rcx, rsi
    rcx = t195;

    // 0x18042dae5: or rdx, qword ptr [rbp - 0x48]
    rdx = v3288;

    // 0x18042dae9: or rdx, qword ptr [rbp - 0x138]
    rdx = v9612;

    // 0x18042daf0: or rdx, qword ptr [rbp - 0xa8]
    rdx = v9174;

    // 0x18042daf7: or rdx, r10
    rdx = v10650;

    // 0x18042dafa: imul rdx, rcx
    rdx = t196;

    // 0x18042dafe: mov r9, rdx
    r9 = v10664;

    // 0x18042db0b: mov rdx, r15
    rdx = v8392;

    // 0x18042db0e: xor rdx, rsi
    rdx = v10670;

    // 0x18042db15: mov rcx, rdx
    rcx = v10681;

    // 0x18042db1c: mov rdi, rdx
    rdi = v10681;

    // 0x18042db33: xor r15, r8
    r15 = v10717;

    // 0x18042db3a: mov rcx, r15
    rcx = v10726;

    // 0x18042db41: mov r13, r15
    r13 = v10726;

    // 0x18042db5a: mov rdx, r13
    rdx = v10777;

    // 0x18042db92: add r9, rcx
    r9 = v10668;

    // 0x18042dba6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2805;

    // 0x18042dbad: imul r15, rdi
    r15 = t197;

    // 0x18042dbbb: add r15, rcx
    r15 = t198;

    // 0x18042dbbe: mov r14, qword ptr [rbp - 0x170]
    r14 = v8147;

    // 0x18042dbc5: imul r15, r14
    r15 = t199;

    // 0x18042dbd4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2930;

    // 0x18042dbdb: lea r8d, [rsi + rdx]
    r8 = t200;

    // 0x18042dbdf: and r8d, ebx
    r8 = t201;

    // 0x18042dbe2: mov r10, rsi
    r10 = v10812;

    // 0x18042dbf9: seta bl
    rbx = t202;

    // 0x18042dbfc: mov r9, qword ptr [rbp - 0x198]
    r9 = v2932;

    // 0x18042dc03: add r9d, ebx
    r9 = t203;

    // 0x18042dc06: add r10d, r9d
    r10 = t204;

    // 0x18042dc09: mov r12, r9
    r12 = v10948;

    // 0x18042dc0c: mov r9d, r10d
    r9 = t204;

    // 0x18042dc0f: shl r10, 0x18
    r10 = t205;

    // 0x18042dc13: or r8, r10
    r8 = t206;

    // 0x18042dc1a: add esi, dword ptr [rbp - 0x70]
    rsi = t207;

    // 0x18042dc1d: and r9d, edx
    r9 = t208;

    // 0x18042dc26: seta r10b
    r10 = t209;

    // 0x18042dc34: sete r9b
    r9 = t210;

    // 0x18042dc38: and r9d, ebx
    r9 = t211;

    // 0x18042dc3b: or r9d, r10d
    r9 = t212;

    // 0x18042dc3e: add r9d, esi
    r9 = t213;

    // 0x18042dc41: shl r9, 0x30
    r9 = t214;

    // 0x18042dc4f: and r8, rdx
    r8 = t215;

    // 0x18042dc52: or r8, r9
    r8 = t216;

    // 0x18042dc5f: imul rsi, r8
    rsi = t217;

    // 0x18042dc63: sub rcx, r15
    rcx = t218;

    // 0x18042dc66: mov r8, rcx
    r8 = v11094;

    // 0x18042dc69: sub r8, rdi
    r8 = t219;

    // 0x18042dc6c: add r8, rsi
    r8 = t220;

    // 0x18042dc77: add r15, rdi
    r15 = t221;

    // 0x18042dc7a: add r15, r8
    r15 = v11124;

    // 0x18042dc7d: sub rax, r15
    rax = t222;

    // 0x18042dc8a: add rsi, rax
    rsi = t223;

    // 0x18042dc97: imul rax, rdi
    rax = t224;

    // 0x18042dc9b: imul rsi, qword ptr [rbp - 0x108]
    rsi = v11150;

    // 0x18042dca3: sub rcx, rsi
    rcx = t225;

    // 0x18042dca6: sub rcx, r8
    rcx = v11168;

    // 0x18042dca9: add rsi, r15
    rsi = t226;

    // 0x18042dcac: add rax, rcx
    rax = t227;

    // 0x18042dcaf: imul rax, qword ptr [rbp - 0xa8]
    rax = t228;

    // 0x18042dcb7: sub rcx, rax
    rcx = t229;

    // 0x18042dcba: add rsi, rax
    rsi = t230;

    // 0x18042dcc7: add r8, rsi
    r8 = t231;

    // 0x18042dcca: mov r12, qword ptr [rbp - 0xa0]
    r12 = v10553;

    // 0x18042dcd1: or r12, qword ptr [rbp - 0x138]
    r12 = v9612;

    // 0x18042dcdc: add r8, rcx
    r8 = v11222;

    // 0x18042dd0b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3593;

    // 0x18042dd1d: add rax, rcx
    rax = v11289;

    // 0x18042dd20: imul rax, r14
    rax = t232;

    // 0x18042dd2f: mov r10, qword ptr [rbp - 0x78]
    r10 = v3615;

    // 0x18042dd40: mov r9, r10
    r9 = v11314;

    // 0x18042dd43: mov rdx, r10
    rdx = v11314;

    // 0x18042dd4a: mov r14, rsi
    r14 = v11273;

    // 0x18042ddbf: sub rcx, rax
    rcx = t233;

    // 0x18042ddc2: mov r8, rcx
    r8 = v11518;

    // 0x18042ddc5: sub r8, rdi
    r8 = v11526;

    // 0x18042ddc8: add r8, rsi
    r8 = t234;

    // 0x18042dde7: add rax, rdi
    rax = v11299;

    // 0x18042ddf2: sub rcx, r8
    rcx = v11518;

    // 0x18042ddf5: add rax, r8
    rax = v11556;

    // 0x18042ddf8: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9174;

    // 0x18042ddff: or r15, qword ptr [rbp - 0x108]
    r15 = t235;

    // 0x18042de06: add rsi, rcx
    rsi = v11568;

    // 0x18042de09: add r9, rcx
    r9 = v11568;

    // 0x18042de0c: imul rcx, r15
    rcx = t236;

    // 0x18042de10: sub rsi, rcx
    rsi = t237;

    // 0x18042de13: sub r9, rcx
    r9 = t238;

    // 0x18042de16: add rax, rcx
    rax = t239;

    // 0x18042de21: sub r9, rsi
    r9 = v11621;

    // 0x18042de24: add rax, rsi
    rax = v11629;

    // 0x18042de31: add rcx, rax
    rcx = t240;

    // 0x18042de34: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10553;

    // 0x18042de3f: add rcx, r9
    rcx = v11659;

    // 0x18042de49: mov rax, qword ptr [rbp - 0xf0]
    rax = v10257;

    // 0x18042de50: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6771;

    // 0x18042de54: sub rax, rcx
    rax = t241;

    // 0x18042de5b: add rax, rcx
    rax = v11694;

    // 0x18042de65: or r15, r12
    r15 = v11586;

    // 0x18042de71: mov rax, qword ptr [rbp - 0x1e0]
    rax = v8771;

    // 0x18042de86: mov rax, qword ptr [rbp - 0x1f0]
    rax = v8682;

    // 0x18042de8d: or rax, r15
    rax = t242;

    // 0x18042de90: or rax, rcx
    rax = t243;

    // 0x18042de9d: imul rcx, rax
    rcx = t244;

    // 0x18042deab: add rax, rcx
    rax = t245;

    // 0x18042deae: imul rax, qword ptr [rbp - 0x38]
    rax = t246;

    // 0x18042deba: mov r8, qword ptr [rbp - 8]
    r8 = v10755;

    // 0x18042decb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10783;

    // 0x18042df07: mov r14, qword ptr [rbp - 0x80]
    r14 = v3699;

    // 0x18042df20: mov r12, r8
    r12 = v11823;

    // 0x18042df77: mov rsi, r12
    rsi = v11931;

    // 0x18042e05b: mov rdx, qword ptr [rbp - 0x270]
    rdx = v4038;

    // 0x18042e090: mov r12, qword ptr [rbp - 0x20]
    r12 = v3974;

    // 0x18042e140: mov rcx, r12
    rcx = v12593;

    // 0x18042e1a5: mov rax, qword ptr [rbp - 8]
    rax = v12025;

    // 0x18042e1b3: mov rax, qword ptr [rbp - 0x18]
    rax = v10783;

    // 0x18042e243: mov rdi, rax
    rdi = v13210;

    // 0x18042e26a: mov rsi, rdx
    rsi = v13259;

    // 0x18042e2c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12789;

    // 0x18042e362: mov r11, rbx
    r11 = v13591;

    // 0x18042e3e1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13180;

    // 0x18042e411: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10783;

    // 0x18042e4b2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13349;

    // 0x18042e500: mov rax, qword ptr [rbp - 0xe0]
    rax = v13259;

    // 0x18042e558: mov rax, qword ptr [rbp - 0x58]
    rax = v13755;

    // 0x18042e57b: mov rdx, qword ptr [rbp - 8]
    rdx = v13720;

    // 0x18042e59e: mov rax, qword ptr [rbp - 0x40]
    rax = v13770;

    // 0x18042e5ab: mov rsi, rax
    rsi = v14471;

    // 0x18042e5c9: mov rax, qword ptr [rbp - 0x190]
    rax = v13735;

    // 0x18042e5e7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13601;

    // 0x18042e638: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v11862;

    // 0x18042e648: mov rax, qword ptr [rbp - 0x48]
    rax = v13404;

    // 0x18042e6be: mov rax, rcx
    rax = v14785;

    // 0x18042e6c5: mov rcx, qword ptr [rbp - 0x288]
    rcx = v14573;

    // 0x18042e6dd: mov r10, rdx
    r10 = v14869;

    // 0x18042e727: mov rdx, rax
    rdx = v14973;

    // 0x18042e754: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14304;

    // 0x18042e75b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v14348;

    // 0x18042e769: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14396;

    // 0x18042e770: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14363;

    // 0x18042e77b: mov rcx, qword ptr [rbp - 8]
    rcx = v14416;

    // 0x18042e77f: mov r13, qword ptr [rbp - 0x290]
    r13 = v14449;

    // 0x18042e7d8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13961;

    // 0x18042e8d1: mov rax, qword ptr [rbp - 0x48]
    rax = v14785;

    // 0x18042e917: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14396;

    // 0x18042e928: mov rdx, r13
    rdx = v15088;

    // 0x18042e942: mov rsi, qword ptr [rbp - 0x218]
    rsi = v14869;

    // 0x18042e985: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v14348;

    // 0x18042e9a2: mov r11, qword ptr [rbp - 0x58]
    r11 = v14363;

    // 0x18042ea88: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13601;

    // 0x18042ea92: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14785;

    // 0x18042eaa3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15561;

    // 0x18042eac2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15287;

    // 0x18042ead6: mov rax, qword ptr [rbp - 0x98]
    rax = v13848;

    // 0x18042eae4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10783;

    // 0x18042eb74: mov rcx, rax
    rcx = v16547;

    // 0x18042eb90: mov rsi, rdx
    rsi = v16596;

    // 0x18042ec20: mov r15, qword ptr [rbp - 0x130]
    r15 = v15241;

    // 0x18042ec2b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16296;

    // 0x18042ec9c: mov rcx, rdi
    rcx = v16977;

    // 0x18042ece3: mov r8, rcx
    r8 = v17014;

    // 0x18042ed07: mov r10, rcx
    r10 = v17137;

    // 0x18042ee0c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v16596;

    // 0x18042ee9c: mov rax, qword ptr [rbp - 8]
    rax = v17077;

    // 0x18042eee8: mov r15, qword ptr [rbp - 0x78]
    r15 = v16248;

    // 0x18042eef0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16296;

    // 0x18042ef00: mov r9, qword ptr [rbp - 0x130]
    r9 = v16987;

    // 0x18042ef20: mov rdi, qword ptr [rbp - 0x148]
    rdi = v16875;

    // 0x18042efbc: mov r9, rax
    r9 = v18186;

    // 0x18042efdf: mov r8, rax
    r8 = v18235;

    // 0x18042f006: mov rbx, rax
    rbx = v18298;

    // 0x18042f016: mov rax, qword ptr [rbp - 0xd0]
    rax = v17621;

    // 0x18042f01d: mov r12, qword ptr [rbp - 0x228]
    r12 = v17680;

    // 0x18042f032: mov rax, qword ptr [rbp - 0xe0]
    rax = v17741;

    // 0x18042f039: mov r11, qword ptr [rbp - 8]
    r11 = v17761;

    // 0x18042f08f: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v17292;

    // 0x18042f148: mov rdi, qword ptr [rbp - 0x98]
    rdi = v17491;

    // 0x18042f14f: mov rax, qword ptr [rbp - 0x1d0]
    rax = v17357;

    // 0x18042f1b8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v17741;

    // 0x18042f1d2: mov rax, qword ptr [rbp - 0x158]
    rax = v17710;

    // 0x18042f1fd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18073;

    // 0x18042f242: mov rsi, qword ptr [rbp - 0x140]
    rsi = v18186;

    // 0x18042f26b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v18235;

    // 0x18042f283: mov r8, qword ptr [rbp - 8]
    r8 = v17761;

    // 0x18042f329: mov rdx, qword ptr [rbp - 0x130]
    rdx = v16987;

    // 0x18042f333: mov rsi, qword ptr [rbp - 0x78]
    rsi = v18073;

    // 0x18042f3c2: mov rcx, qword ptr [rbp - 0x298]
    rcx = v11933;

    // 0x18042f45a: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v11843;

    // 0x18042f4c0: mov rdx, qword ptr [rbp - 0x368]
    rdx = v6810;

    // 0x18042f4c7: sub rcx, rdx
    rcx = t247;

    // 0x18042f4d2: add rdx, rcx
    rdx = v20044;

    // 0x18042f4d5: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3368;

    // 0x18042f4dc: sub rdi, rdx
    rdi = t248;

    // 0x18042f4df: imul rdi, qword ptr [rbp - 0x108]
    rdi = v20068;

    // 0x18042f4e7: add rcx, rdi
    rcx = v20076;

    // 0x18042f4ea: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v9784;

    // 0x18042f4f1: sub rsi, rdx
    rsi = t249;

    // 0x18042f4f4: sub rsi, rdi
    rsi = t250;

    // 0x18042f4f7: add rdi, rdx
    rdi = t251;

    // 0x18042f4fa: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9174;

    // 0x18042f501: mov rax, qword ptr [rbp - 0x138]
    rax = v9612;

    // 0x18042f508: or rdx, rax
    rdx = v20114;

    // 0x18042f50f: neg rcx
    rcx = t252;

    // 0x18042f512: imul rcx, rdx
    rcx = t253;

    // 0x18042f516: sub rsi, rcx
    rsi = t254;

    // 0x18042f519: add rdi, rcx
    rdi = t255;

    // 0x18042f51c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10553;

    // 0x18042f527: add rdi, rsi
    rdi = v20156;

    // 0x18042f531: mov rcx, qword ptr [rbp - 0x370]
    rcx = v6823;

    // 0x18042f538: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10227;

    // 0x18042f546: add rdx, rcx
    rdx = v20189;

    // 0x18042f550: mov rsi, rax
    rsi = v20116;

    // 0x18042f553: mov r12, qword ptr [rbp - 0x378]
    r12 = v6836;

    // 0x18042f57a: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v10212;

    // 0x18042f581: sub rdx, r12
    rdx = t256;

    // 0x18042f584: add rcx, rdx
    rcx = v20246;

    // 0x18042f587: add rdi, r12
    rdi = v20226;

    // 0x18042f58e: add rcx, rdi
    rcx = v20262;

    // 0x18042f591: mov rsi, qword ptr [rbp - 0x380]
    rsi = v6849;

    // 0x18042f598: mov rax, qword ptr [rbp - 0x100]
    rax = v10242;

    // 0x18042f59f: sub rax, rsi
    rax = t257;

    // 0x18042f5a6: add rax, rsi
    rax = v20282;

    // 0x18042f5b0: mov r13, qword ptr [rbp - 0x388]
    r13 = v6701;

    // 0x18042f602: mov r8, rdi
    r8 = v20424;

    // 0x18042f62e: or r13, rsi
    r13 = v20492;

    // 0x18042f64d: mov r13, qword ptr [rbp - 0x270]
    r13 = v4038;

    // 0x18042f654: lea r8, [rdi + r13]
    r8 = v20514;

    // 0x18042f658: imul r8, qword ptr [rbp - 0x170]
    r8 = t258;

    // 0x18042f660: add rsi, r8
    rsi = t259;

    // 0x18042f663: sub rdi, r8
    rdi = t260;

    // 0x18042f681: mov rax, qword ptr [rbp - 0x18]
    rax = v19997;

    // 0x18042f6ab: or r14, rax
    r14 = v20662;

    // 0x18042f6bc: add r8, rdi
    r8 = t261;

    // 0x18042f6bf: mov r13, qword ptr [rbp - 0x180]
    r13 = v8793;

    // 0x18042f6ca: mov rax, qword ptr [rbp - 0x2d0]
    rax = v10822;

    // 0x18042f6d1: add rax, rdi
    rax = v20534;

    // 0x18042f6d4: sub rax, r8
    rax = v20698;

    // 0x18042f6d7: mov r14, qword ptr [rbp - 0x108]
    r14 = v9062;

    // 0x18042f6de: imul rax, r14
    rax = v20706;

    // 0x18042f6e2: mov r10, rax
    r10 = v20716;

    // 0x18042f6e5: mov rax, qword ptr [rbp - 0x278]
    rax = v3658;

    // 0x18042f6ec: add rax, rdi
    rax = v20534;

    // 0x18042f6ef: sub rax, r8
    rax = v20724;

    // 0x18042f6f2: sub rax, r10
    rax = t262;

    // 0x18042f6f5: imul rax, qword ptr [rbp - 0x20]
    rax = t263;

    // 0x18042f6fa: mov rdx, rax
    rdx = v20748;

    // 0x18042f6fd: imul eax, r12d, 0x7660db6b
    rax = t264;

    // 0x18042f704: add rax, rdi
    rax = t265;

    // 0x18042f707: add rsi, r8
    rsi = v20526;

    // 0x18042f70a: sub rax, r8
    rax = v20759;

    // 0x18042f70d: add rsi, r10
    rsi = t266;

    // 0x18042f710: sub rax, r10
    rax = t267;

    // 0x18042f713: add rsi, rdx
    rsi = t268;

    // 0x18042f716: sub rax, rdx
    rax = t269;

    // 0x18042f71d: add rax, rsi
    rax = v20799;

    // 0x18042f720: mov rdx, qword ptr [rbp - 0x390]
    rdx = v6862;

    // 0x18042f727: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v10193;

    // 0x18042f72e: sub rsi, rdx
    rsi = t270;

    // 0x18042f735: add rsi, rdx
    rsi = v20827;

    // 0x18042f738: mov rdi, rsi
    rdi = v20843;

    // 0x18042f73d: mov rsi, qword ptr [rbp - 0x358]
    rsi = v8124;

    // 0x18042f744: or rsi, qword ptr [rbp - 0x360]
    rsi = t271;

    // 0x18042f74b: mov r12, qword ptr [rbp - 0x280]
    r12 = v2673;

    // 0x18042f752: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v10522;

    // 0x18042f75d: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v10575;

    // 0x18042f769: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v10841;

    // 0x18042f775: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v11243;

    // 0x18042f784: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v11673;

    // 0x18042f793: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v11708;

    // 0x18042f7a2: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v11806;

    // 0x18042f7b1: mov rsi, qword ptr [rbp - 0x208]
    rsi = v20170;

    // 0x18042f7c0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v20205;

    // 0x18042f7d7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v20298;

    // 0x18042f7f6: setne dl
    rdx = t272;

    // 0x18042f7f9: mov rax, qword ptr [rbp - 0x2b0]
    rax = v11761;

    // 0x18042f809: and edx, eax
    rdx = t273;

    // 0x18042f80b: or rdx, qword ptr [rbp - 0x2b8]
    rdx = t274;

    // 0x18042f828: add rax, qword ptr [rbp - 0x350]
    rax = v8177;

    // 0x18042f841: add rax, qword ptr [rbp - 0x348]
    rax = t275;

    // 0x18042f848: mov r9, qword ptr [rbp - 0x300]
    r9 = v10333;

    // 0x18042f84f: mov rcx, qword ptr [rbp - 0x308]
    rcx = v10298;

    // 0x18042f856: sub rcx, r9
    rcx = t276;

    // 0x18042f859: add rax, rcx
    rax = t277;

    // 0x18042f85c: mov rcx, qword ptr [rbp - 0x340]
    rcx = v9679;

    // 0x18042f863: sub rcx, qword ptr [rbp - 0x310]
    rcx = t278;

    // 0x18042f86a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9174;

    // 0x18042f871: imul rax, r8
    rax = t279;

    // 0x18042f875: sub rcx, r9
    rcx = t280;

    // 0x18042f878: sub rcx, rax
    rcx = t281;

    // 0x18042f87b: mov rdx, rcx
    rdx = v21145;

    // 0x18042f888: add rcx, rdx
    rcx = t282;

    // 0x18042f88b: mov r10, qword ptr [rbp - 0x138]
    r10 = v9612;

    // 0x18042f896: mov rdx, qword ptr [rbp - 0x318]
    rdx = v10358;

    // 0x18042f89d: sub rdx, rax
    rdx = t283;

    // 0x18042f8a0: sub rdx, rcx
    rdx = v21173;

    // 0x18042f8a3: mov rsi, rdx
    rsi = v21181;

    // 0x18042f8b0: add rdx, rsi
    rdx = t284;

    // 0x18042f8b3: mov rsi, qword ptr [rbp - 0x178]
    rsi = v6732;

    // 0x18042f8ba: mov rdi, qword ptr [rbp - 0x328]
    rdi = v10127;

    // 0x18042f8c1: add rdi, rsi
    rdi = t285;

    // 0x18042f8c4: add rdi, qword ptr [rbp - 0x330]
    rdi = v21205;

    // 0x18042f8cb: add rdi, r9
    rdi = t286;

    // 0x18042f8ce: add rdi, rax
    rdi = t287;

    // 0x18042f8d1: add rdi, rcx
    rdi = v21229;

    // 0x18042f8de: add rax, rdi
    rax = t288;

    // 0x18042f8e5: add rax, rdx
    rax = v21247;

    // 0x18042f8f0: mov r9, qword ptr [rbp - 0x200]
    r9 = v6745;

    // 0x18042f8f7: mov rdx, rsi
    rdx = v21201;

    // 0x18042f922: add rcx, rdx
    rcx = v21282;

    // 0x18042f95a: add rcx, rdx
    rcx = v21282;

    // 0x18042f995: add rsi, rdx
    rsi = v21419;

    // 0x18042f998: imul rsi, r14
    rsi = v21421;

    // 0x18042f9ac: imul rdi, r8
    rdi = t289;

    // 0x18042f9b0: sub rdx, rdi
    rdx = t290;

    // 0x18042f9b3: mov r8, r10
    r8 = v21165;

    // 0x18042f9ba: sub rdx, r8
    rdx = v21455;

    // 0x18042f9bd: mov r10, r8
    r10 = v21465;

    // 0x18042f9ca: add r8, rdx
    r8 = t291;

    // 0x18042f9d1: add rcx, r9
    rcx = v21278;

    // 0x18042f9d7: add rcx, rdi
    rcx = t292;

    // 0x18042f9da: add rcx, r10
    rcx = v21509;

    // 0x18042f9dd: add rcx, r8
    rcx = v21517;

    // 0x18042f9e0: add rcx, rax
    rcx = t293;

    // 0x18042f9e3: add rcx, r11
    rcx = t294;

    // 0x18042f9ed: pop rbp
    rbp = v2057;

    // 0x1803ac19a: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v21339;

    // 0x1803ac1a2: mov rax, qword ptr [r12 + 0x170]
    rax = v20819;

    // 0x1803ac1aa: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v20962;

    // 0x1803ac1b2: mov rcx, qword ptr [r12 + 0x78]
    rcx = v20897;

    // 0x1803ac1b7: mov rdx, qword ptr [r12 + 0x80]
    rdx = v20910;

    // 0x1803ac1bf: mov rsi, qword ptr [r12 + 0x198]
    rsi = v21259;

    // 0x1803ac1c7: lock cmpxchg16b xmmword ptr [rsi]
    rdx = t295;
    rax = t296;

    // 0x1803ac1dd: pop rdi
    rdi = t297;

    // 0x180e25752: mov rax, qword ptr [r12]
    rax = v20871;

    // 0x180e25760: add rcx, rax
    rcx = t298;

    // 0x180e25771: add rdx, rax
    rdx = t299;

    // 0x180e2577c: add rcx, qword ptr [r12 + 0x50]
    rcx = t300;

    // 0x180e2578b: add rax, rcx
    rax = t301;

    // 0x1808c3596: mov rbp, rsp
    rbp = v21711;

    // 0x1808c3599: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x1808c35a0: mov rsi, qword ptr [r12 + 0x190]
    rsi = v21072;

    // 0x1808c35af: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v21672;

    // 0x1808c35c1: xor rcx, r15
    rcx = t302;

    // 0x1808c35d3: seta dl
    rdx = t303;

    // 0x1808c35d6: mov rbx, rdx
    rbx = v21774;

    // 0x1808c35e0: mov rdx, rax
    rdx = v21778;

    // 0x1808c35e3: mov r14, rax
    r14 = v21778;

    // 0x1808c35e6: sub rdx, rcx
    rdx = t304;

    // 0x1808c35f3: add rax, rdx
    rax = t305;

    // 0x1808c35f6: imul rax, rbx
    rax = t306;

    // 0x1808c35fa: add rax, rcx
    rax = t307;

    // 0x1808c3615: mov rdx, rcx
    rdx = v21816;

    // 0x1808c3618: mov r9, rcx
    r9 = v21816;

    // 0x1808c361b: xor rdx, rsi
    rdx = v21820;

    // 0x1808c3622: mov rcx, rdx
    rcx = v21833;

    // 0x1808c3629: mov rdi, rdx
    rdi = v21833;

    // 0x1808c3636: mov r10, rdi
    r10 = v21862;

    // 0x1808c3643: mov r8, r9
    r8 = v21824;

    // 0x1808c3646: xor r8, rdi
    r8 = v21871;

    // 0x1808c364d: mov rcx, r8
    rcx = v21882;

    // 0x1808c3654: mov rdx, r8
    rdx = v21882;

    // 0x1808c365b: shr rdx, cl
    rdx = v21897;

    // 0x1808c3676: mov r8, r9
    r8 = v21824;

    // 0x1808c3679: xor r8, rdi
    r8 = v21933;

    // 0x1808c3680: mov rcx, r8
    rcx = v21944;

    // 0x1808c3687: mov rsi, r8
    rsi = v21944;

    // 0x1808c369b: mov r11, r10
    r11 = v21911;

    // 0x1808c36af: mov r8, r9
    r8 = v21824;

    // 0x1808c36b2: mov r10, r9
    r10 = v21824;

    // 0x1808c36b5: xor r8, rdi
    r8 = v22004;

    // 0x1808c36bc: mov rcx, r8
    rcx = v22017;

    // 0x1808c36c3: mov r9, r8
    r9 = v22017;

    // 0x1808c372d: or rsi, rcx
    rsi = v22112;

    // 0x1808c3735: mov r11, rdi
    r11 = v22177;

    // 0x1808c3749: mov r9, r10
    r9 = v22008;

    // 0x1808c3753: mov rdi, r10
    rdi = v22008;

    // 0x1808c3756: xor rdi, rdx
    rdi = v22197;

    // 0x1808c375d: mov rcx, rdi
    rcx = v22221;

    // 0x1808c3764: mov rsi, rdi
    rsi = v22221;

    // 0x1808c3778: xor r9, r8
    r9 = v22250;

    // 0x1808c377f: mov rcx, r9
    rcx = v22259;

    // 0x1808c3786: mov r10, r9
    r10 = v22259;

    // 0x1808c37d0: mov rcx, qword ptr [r12]
    rcx = v21651;

    // 0x1808c37db: mov rcx, qword ptr [r12 + 8]
    rcx = v20884;

    // 0x1808c37e7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1808c37f3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1808c37ff: mov rcx, qword ptr [r12 + 0x78]
    rcx = v20897;

    // 0x1808c380b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v20910;

    // 0x1808c381a: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x1808c3822: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v20936;

    // 0x1808c3831: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v20949;

    // 0x1808c3840: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v20962;

    // 0x1808c384c: mov rcx, qword ptr [r12 + 0x138]
    rcx = v20999;

    // 0x1808c385b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v20819;

    // 0x1808c386a: mov rcx, qword ptr [r12 + 0x178]
    rcx = v20851;

    // 0x1808c3897: mov rcx, qword ptr [r12 + 0x198]
    rcx = v21593;

    // 0x1808c38a6: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v21592;

    // 0x1808c38b5: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v21631;

    // 0x1808c38c4: mov r10, qword ptr [r12 + 0xf8]
    r10 = v20975;

    // 0x1808c38cc: mov rsi, qword ptr [r12 + 0x88]
    rsi = v20923;

    // 0x1808c38de: mov eax, dword ptr [rcx + rax]
    rax = t308;

    // 0x1808c38ef: xor rax, r15
    rax = t309;

    // 0x1808c38f2: mov rcx, r14
    rcx = v21782;

    // 0x1808c38f5: sub rcx, rax
    rcx = t310;

    // 0x1808c3902: add rdx, rcx
    rdx = t311;

    // 0x1808c3905: imul rdx, rbx
    rdx = t312;

    // 0x1808c3909: add rdx, rax
    rdx = t313;

    // 0x1808c3916: mov eax, dword ptr [rax + rdx]
    rax = t314;

    // 0x1808c392a: xor rax, r15
    rax = t315;

    // 0x1808c392d: mov rcx, r14
    rcx = v21782;

    // 0x1808c3930: sub rcx, rax
    rcx = t316;

    // 0x1808c393d: add rdx, rcx
    rdx = t317;

    // 0x1808c3940: imul rdx, rbx
    rdx = t318;

    // 0x1808c3944: add rdx, rax
    rdx = t319;

    // 0x1808c3958: xor rax, r15
    rax = t320;

    // 0x1808c395b: mov rcx, r14
    rcx = v21782;

    // 0x1808c395e: sub rcx, rax
    rcx = t321;

    // 0x1808c396b: add rdx, rcx
    rdx = t322;

    // 0x1808c396e: imul rdx, rbx
    rdx = t323;

    // 0x1808c3972: add rdx, rax
    rdx = t324;

    // 0x1808c3983: xor rax, r15
    rax = t325;

    // 0x1808c3986: mov rcx, r14
    rcx = v21782;

    // 0x1808c3989: sub rcx, rax
    rcx = t326;

    // 0x1808c3996: add rdx, rcx
    rdx = t327;

    // 0x1808c3999: imul rdx, rbx
    rdx = t328;

    // 0x1808c399d: add rdx, rax
    rdx = t329;

    // 0x1808c39b1: xor rax, r15
    rax = t330;

    // 0x1808c39b4: mov rcx, r14
    rcx = v21782;

    // 0x1808c39b7: sub rcx, rax
    rcx = t331;

    // 0x1808c39c4: add rdx, rcx
    rdx = t332;

    // 0x1808c39c7: imul rdx, rbx
    rdx = t333;

    // 0x1808c39cb: add rdx, rax
    rdx = t334;

    // 0x1808c39dc: xor rax, r15
    rax = t335;

    // 0x1808c39e9: add rcx, rax
    rcx = t336;

    // 0x1808c39f3: imul r9, r11
    r9 = v22345;

    // 0x1808c3a26: xor rax, r15
    rax = t337;

    // 0x1808c3a29: mov r9, r15
    r9 = v21746;

    // 0x1808c3a44: sub rcx, rax
    rcx = t338;

    // 0x1808c3a4e: add rsi, rcx
    rsi = t339;

    // 0x1808c3a58: mov rax, r14
    rax = v21782;

    // 0x1808c3a5b: mov r10, r13
    r10 = v22431;

    // 0x1808c3a5e: sub rax, r13
    rax = t340;

    // 0x1808c3a61: imul rax, rbx
    rax = t341;

    // 0x1808c3a72: mov eax, r10d
    rax = t342;

    // 0x1808c3a75: and eax, r11d
    rax = t343;

    // 0x1808c3a7e: lea eax, [r13 + 8]
    rax = t344;

    // 0x1808c3a82: and eax, r11d
    rax = t345;

    // 0x1808c3a85: mov rdx, r13
    rdx = v22431;

    // 0x1808c3a88: shr rdx, 0x1e
    rdx = t346;

    // 0x1808c3a8c: mov ecx, edx
    rcx = t347;

    // 0x1808c3a8e: mov rsi, rdx
    rsi = v23079;

    // 0x1808c3a91: and ecx, r11d
    rcx = t348;

    // 0x1808c3aa5: setb cl
    rcx = t349;

    // 0x1808c3aa8: add edx, ecx
    rdx = t350;

    // 0x1808c3aaa: mov r11, rsi
    r11 = v23089;

    // 0x1808c3ab1: mov r13, rdx
    r13 = v23126;

    // 0x1808c3ab4: shl r13, 0x1e
    r13 = t351;

    // 0x1808c3ab8: or r13, rax
    r13 = t352;

    // 0x1808c3abb: mov rsi, r10
    rsi = v23021;

    // 0x1808c3ac2: shr rsi, 0x3c
    rsi = t353;

    // 0x1808c3acc: sete al
    rax = t354;

    // 0x1808c3acf: and cl, al
    rcx = t355;

    // 0x1808c3ad1: add cl, sil
    rcx = t356;

    // 0x1808c3adb: movzx eax, cl
    rax = t357;

    // 0x1808c3ade: shl rax, 0x3c
    rax = t358;

    // 0x1808c3aec: and r13, rdi
    r13 = t359;

    // 0x1808c3aef: or r13, rax
    r13 = t360;

    // 0x1808c3af6: mov rax, r14
    rax = v21782;

    // 0x1808c3af9: mov r15, r14
    r15 = v21782;

    // 0x1808c3afc: sub rax, r13
    rax = t361;

    // 0x1808c3aff: imul rax, rbx
    rax = t362;

    // 0x1808c3b07: mov r14, rbx
    r14 = v21776;

    // 0x1808c3b0e: mov eax, r9d
    rax = t363;

    // 0x1808c3b11: xor eax, 0x95e527de
    rax = t364;

    // 0x1808c3b16: add eax, 0xab3e261d
    rax = t365;

    // 0x1808c3b21: lea eax, [r10 + 0xc]
    rax = t366;

    // 0x1808c3b25: and eax, r8d
    rax = t367;

    // 0x1808c3b2d: setb cl
    rcx = t368;

    // 0x1808c3b30: lea edx, [rcx + r11]
    rdx = t369;

    // 0x1808c3b34: mov r9, rdx
    r9 = v23352;

    // 0x1808c3b37: shl r9, 0x1e
    r9 = t370;

    // 0x1808c3b3b: or r9, rax
    r9 = t371;

    // 0x1808c3b44: sete al
    rax = t372;

    // 0x1808c3b47: and cl, al
    rcx = t373;

    // 0x1808c3b49: add cl, sil
    rcx = t374;

    // 0x1808c3b4c: movzx eax, cl
    rax = t375;

    // 0x1808c3b4f: shl rax, 0x3c
    rax = t376;

    // 0x1808c3b53: and r9, rdi
    r9 = t377;

    // 0x1808c3b56: or r9, rax
    r9 = t378;

    // 0x1808c3b59: mov rdx, r9
    rdx = v23412;

    // 0x1808c3b63: mov rax, qword ptr [rbp - 0xd0]
    rax = v22640;

    // 0x1808c3b6a: mov r9d, eax
    r9 = t314;

    // 0x1808c3b6d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v22583;

    // 0x1808c3b71: and r9d, edi
    r9 = t379;

    // 0x1808c3b74: lea ebx, [rax + rdi]
    rbx = t380;

    // 0x1808c3b77: mov r8, rax
    r8 = v23432;

    // 0x1808c3b7a: mov r10, rdi
    r10 = v23436;

    // 0x1808c3b83: mov edi, ebx
    rdi = t380;

    // 0x1808c3b85: sub edi, r9d
    rdi = t381;

    // 0x1808c3b88: sub edi, r9d
    rdi = t382;

    // 0x1808c3b8b: sub r15, rdx
    r15 = t383;

    // 0x1808c3b8e: imul r15, r14
    r15 = t384;

    // 0x1808c3b9e: mov esi, r8d
    rsi = t314;

    // 0x1808c3ba1: and esi, eax
    rsi = t385;

    // 0x1808c3ba3: and ebx, eax
    rbx = t386;

    // 0x1808c3ba5: mov r11d, edi
    r11 = t382;

    // 0x1808c3ba8: and r11d, eax
    r11 = t387;

    // 0x1808c3bb5: mov ecx, edi
    rcx = t382;

    // 0x1808c3bb7: and ecx, eax
    rcx = t388;

    // 0x1808c3bb9: add ecx, ecx
    rcx = t389;

    // 0x1808c3bbb: lea r13d, [rdi + rax]
    r13 = t390;

    // 0x1808c3bc6: and r13d, edx
    r13 = t391;

    // 0x1808c3bc9: neg ecx
    rcx = t392;

    // 0x1808c3bcb: lea r15d, [rdi + rcx]
    r15 = t393;

    // 0x1808c3bcf: add r15d, 0x2231
    r15 = t394;

    // 0x1808c3bd6: and r15d, edx
    r15 = t395;

    // 0x1808c3bd9: mov edi, r8d
    rdi = t314;

    // 0x1808c3bdc: mov rcx, r8
    rcx = v23449;

    // 0x1808c3bdf: shr edi, 0xf
    rdi = t396;

    // 0x1808c3be2: mov r8d, edi
    r8 = t396;

    // 0x1808c3be5: and r8d, edx
    r8 = t397;

    // 0x1808c3bec: mov r8d, r10d
    r8 = t308;

    // 0x1808c3bef: shr r8d, 0xf
    r8 = t398;

    // 0x1808c3bf3: add edi, r8d
    rdi = t399;

    // 0x1808c3bf6: shr r9d, 0xe
    r9 = t400;

    // 0x1808c3c00: seta r10b
    r10 = t401;

    // 0x1808c3c0a: seta sil
    rsi = t402;

    // 0x1808c3c0e: add edi, r10d
    rdi = t403;

    // 0x1808c3c11: mov r14d, edi
    r14 = t403;

    // 0x1808c3c14: and r14d, edx
    r14 = t404;

    // 0x1808c3c17: sub edi, r9d
    rdi = t405;

    // 0x1808c3c1a: sub edi, esi
    rdi = t406;

    // 0x1808c3c1c: mov ebx, edi
    rbx = t406;

    // 0x1808c3c1e: and ebx, edx
    rbx = t407;

    // 0x1808c3c30: setb r12b
    r12 = t408;

    // 0x1808c3c34: lea edx, [rdi + r12]
    rdx = t409;

    // 0x1808c3c3c: add edi, edi
    rdi = t410;

    // 0x1808c3c3e: and edi, 0x198a
    rdi = t411;

    // 0x1808c3c4a: seta bl
    rbx = t412;

    // 0x1808c3c52: add eax, edx
    rax = t413;

    // 0x1808c3c54: mov r13d, eax
    r13 = t413;

    // 0x1808c3c57: sub eax, ebx
    rax = t414;

    // 0x1808c3c59: sub eax, edi
    rax = t415;

    // 0x1808c3c5b: mov r11d, eax
    r11 = t415;

    // 0x1808c3c5e: shl eax, 0xf
    rax = t416;

    // 0x1808c3c61: or eax, r15d
    rax = t417;

    // 0x1808c3c6f: and r13d, eax
    r13 = t418;

    // 0x1808c3c72: and r11d, eax
    r11 = t419;

    // 0x1808c3c75: mov eax, ecx
    rax = t314;

    // 0x1808c3c77: shr eax, 0x1e
    rax = t420;

    // 0x1808c3c81: mov rax, qword ptr [rbp - 0x48]
    rax = v22583;

    // 0x1808c3c85: mov r15d, eax
    r15 = t308;

    // 0x1808c3c88: shr r15d, 0x1e
    r15 = t421;

    // 0x1808c3c93: mov edx, eax
    rdx = t308;

    // 0x1808c3c95: shr edx, 0x1d
    rdx = t422;

    // 0x1808c3c9e: mov eax, ecx
    rax = t314;

    // 0x1808c3ca0: shr eax, 0x1d
    rax = t423;

    // 0x1808c3ca9: and eax, edx
    rax = t424;

    // 0x1808c3cab: mov ecx, eax
    rcx = t424;

    // 0x1808c3cb5: seta al
    rax = t425;

    // 0x1808c3cb8: add r8d, r10d
    r8 = t426;

    // 0x1808c3cc2: sete r8b
    r8 = t427;

    // 0x1808c3cc6: and r10b, r8b
    r10 = t428;

    // 0x1808c3cc9: or r10b, al
    r10 = t429;

    // 0x1808c3cd3: sete r8b
    r8 = t430;

    // 0x1808c3cd7: and r12b, r8b
    r12 = t431;

    // 0x1808c3ce2: setb r8b
    r8 = t432;

    // 0x1808c3ce6: or r8b, r12b
    r8 = t433;

    // 0x1808c3cee: seta al
    rax = t434;

    // 0x1808c3cf1: add r9d, esi
    r9 = t435;

    // 0x1808c3cf4: neg r9d
    r9 = t436;

    // 0x1808c3cfe: sete dl
    rdx = t437;

    // 0x1808c3d01: and sil, dl
    rsi = t438;

    // 0x1808c3d04: or sil, al
    rsi = t439;

    // 0x1808c3d0b: seta al
    rax = t440;

    // 0x1808c3d0e: mov edx, ebx
    rdx = t441;

    // 0x1808c3d10: or dx, di
    rdx = t442;

    // 0x1808c3d1d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v22686;

    // 0x1808c3d24: mov edi, dword ptr [rdx + rdi]
    rdi = t443;

    // 0x1808c3d31: mov r9, qword ptr [rbp - 0x60]
    r9 = v22738;

    // 0x1808c3d35: mov edx, dword ptr [rdx + r9]
    rdx = t444;

    // 0x1808c3d3d: sete dl
    rdx = t445;

    // 0x1808c3d40: and bl, dl
    rbx = t446;

    // 0x1808c3d42: or bl, al
    rbx = t447;

    // 0x1808c3d44: add sil, cl
    rsi = t448;

    // 0x1808c3d47: add sil, bl
    rsi = t449;

    // 0x1808c3d4a: mov rax, qword ptr [rbp - 0xb0]
    rax = v23904;

    // 0x1808c3d51: add eax, r15d
    rax = t450;

    // 0x1808c3d54: add al, r10b
    rax = t451;

    // 0x1808c3d57: add al, r8b
    rax = t452;

    // 0x1808c3d5a: sub al, sil
    rax = t453;

    // 0x1808c3d5d: movzx eax, al
    rax = t454;

    // 0x1808c3d60: shl eax, 0x1e
    rax = t455;

    // 0x1808c3d63: mov ecx, dword ptr [rbp - 0xa8]
    rcx = t417;

    // 0x1808c3d6e: and ecx, edx
    rcx = t456;

    // 0x1808c3d70: or ecx, eax
    rcx = t457;

    // 0x1808c3d78: mov r8, qword ptr [rbp - 0x78]
    r8 = v23021;

    // 0x1808c3d7c: lea eax, [r8 + 0x10]
    rax = t458;

    // 0x1808c3d80: and eax, edx
    rax = t459;

    // 0x1808c3d87: setb cl
    rcx = t460;

    // 0x1808c3d8a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v23089;

    // 0x1808c3d8e: add edx, ecx
    rdx = t461;

    // 0x1808c3d90: mov rsi, rdx
    rsi = v24308;

    // 0x1808c3d93: shl rsi, 0x1e
    rsi = t462;

    // 0x1808c3d97: or rsi, rax
    rsi = t463;

    // 0x1808c3da0: sete al
    rax = t464;

    // 0x1808c3da3: and cl, al
    rcx = t465;

    // 0x1808c3da5: add cl, byte ptr [rbp - 0xa0]
    rcx = t466;

    // 0x1808c3dab: movzx eax, cl
    rax = t467;

    // 0x1808c3dae: shl rax, 0x3c
    rax = t468;

    // 0x1808c3db2: movabs rcx, 0xfffffffffffffff
    rcx = 0xfffffffffffffff;

    // 0x1808c3dbc: and rsi, rcx
    rsi = t469;

    // 0x1808c3dbf: or rsi, rax
    rsi = t470;

    // 0x1808c3dc2: mov r9, rsi
    r9 = v24376;

    // 0x1803ed51b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed520;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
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
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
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
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001feebf = t492;
    *(uint8_t*)0x7fff001feebe = t493;
    *(uint8_t*)0x7fff001feebd = t494;
    *(uint8_t*)0x7fff001feebc = t495;
    *(uint8_t*)0x7fff001feebb = t496;
    *(uint8_t*)0x7fff001feeba = t497;
    *(uint8_t*)0x7fff001feeb9 = t498;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t499;
    *(uint8_t*)0x7fff001feec6 = t500;
    *(uint8_t*)0x7fff001feec5 = t501;
    *(uint8_t*)0x7fff001feec4 = t502;
    *(uint8_t*)0x7fff001feec3 = t503;
    *(uint8_t*)0x7fff001feec2 = t504;
    *(uint8_t*)0x7fff001feec1 = t505;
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
    *(uint8_t*)0x7fff001feee7 = t506;
    *(uint8_t*)0x7fff001feee6 = t507;
    *(uint8_t*)0x7fff001feee5 = t508;
    *(uint8_t*)0x7fff001feee4 = t509;
    *(uint8_t*)0x7fff001feee3 = t510;
    *(uint8_t*)0x7fff001feee2 = t511;
    *(uint8_t*)0x7fff001feee1 = t512;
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
    *(uint8_t*)0x7fff001feeff = t513;
    *(uint8_t*)0x7fff001feefe = t514;
    *(uint8_t*)0x7fff001feefd = t515;
    *(uint8_t*)0x7fff001feefc = t516;
    *(uint8_t*)0x7fff001feefb = t517;
    *(uint8_t*)0x7fff001feefa = t518;
    *(uint8_t*)0x7fff001feef9 = t519;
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
    *(uint8_t*)0x7fff001fef0f = t520;
    *(uint8_t*)0x7fff001fef0e = t521;
    *(uint8_t*)0x7fff001fef0d = t522;
    *(uint8_t*)0x7fff001fef0c = t523;
    *(uint8_t*)0x7fff001fef0b = t524;
    *(uint8_t*)0x7fff001fef0a = t525;
    *(uint8_t*)0x7fff001fef09 = t526;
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
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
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
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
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
    *(uint8_t*)0x7fff001fef7f = t541;
    *(uint8_t*)0x7fff001fef7e = t542;
    *(uint8_t*)0x7fff001fef7d = t543;
    *(uint8_t*)0x7fff001fef7c = t544;
    *(uint8_t*)0x7fff001fef7b = t545;
    *(uint8_t*)0x7fff001fef7a = t546;
    *(uint8_t*)0x7fff001fef79 = t547;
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
    *(uint8_t*)0x7fff001fefbf = t548;
    *(uint8_t*)0x7fff001fefbe = t549;
    *(uint8_t*)0x7fff001fefbd = t550;
    *(uint8_t*)0x7fff001fefbc = t551;
    *(uint8_t*)0x7fff001fefbb = t552;
    *(uint8_t*)0x7fff001fefba = t553;
    *(uint8_t*)0x7fff001fefb9 = t554;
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

    // 0x1803ed52a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18177263b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18177264c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18042c34a: push rbp
    *(uint8_t*)0x7fff001fee37 = t548;
    *(uint8_t*)0x7fff001fee36 = t549;
    *(uint8_t*)0x7fff001fee35 = t550;
    *(uint8_t*)0x7fff001fee34 = t551;
    *(uint8_t*)0x7fff001fee33 = t552;
    *(uint8_t*)0x7fff001fee32 = t553;
    *(uint8_t*)0x7fff001fee31 = t554;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18042c355: mov qword ptr [rbp - 0x280], r12
    *(uint64_t*)0x7fff001febb0 = v2673;

    // 0x18042c36c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t555;
    *(uint8_t*)0x7fff001fed66 = t556;
    *(uint8_t*)0x7fff001fed65 = t557;
    *(uint8_t*)0x7fff001fed64 = t558;
    *(uint8_t*)0x7fff001fed63 = t559;
    *(uint8_t*)0x7fff001fed62 = t560;
    *(uint8_t*)0x7fff001fed61 = t561;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x18042c38a: mov r12d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x18042c38d: and r12d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x18042c393: add esi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x18042c395: mov r8d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x18042c398: and r8d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x18042c39b: and esi, edi
    *(bytes<0>*)<sym> = t567;

    // 0x18042c39d: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t568;

    // 0x18042c3a0: add ecx, -0x24
    *(bytes<0>*)<sym> = t569;

    // 0x18042c3a9: and ecx, edi
    *(bytes<0>*)<sym> = t570;

    // 0x18042c3b1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t571;
    *(uint8_t*)0x7fff001fed76 = t572;
    *(uint8_t*)0x7fff001fed75 = t573;
    *(uint8_t*)0x7fff001fed74 = t574;
    *(uint8_t*)0x7fff001fed73 = t575;
    *(uint8_t*)0x7fff001fed72 = t576;
    *(uint8_t*)0x7fff001fed71 = t577;
    *(uint64_t*)0x7fff001fed70 = v2883;

    // 0x18042c3bc: mov ebx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x18042c3be: and ebx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x18042c3ca: mov eax, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x18042c3cd: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t581;
    *(uint8_t*)0x7fff001fec9e = t582;
    *(uint8_t*)0x7fff001fec9d = t583;
    *(uint8_t*)0x7fff001fec9c = t584;
    *(uint8_t*)0x7fff001fec9b = t585;
    *(uint8_t*)0x7fff001fec9a = t586;
    *(uint8_t*)0x7fff001fec99 = t587;
    *(uint64_t*)0x7fff001fec98 = v2932;

    // 0x18042c3d4: and eax, edi
    *(bytes<0>*)<sym> = t588;

    // 0x18042c3d6: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint32_t*)0x7fff001fee10 = v2953;

    // 0x18042c3e0: cmp r8d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x18042c3e7: add r9d, edi
    *(bytes<0>*)<sym> = t593;

    // 0x18042c3ea: add edx, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x18042c3f0: and r11d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x18042c3f5: cmp ecx, 0xffffdc
    *(bytes<0>*)<sym> = t596;

    // 0x18042c3ff: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t597;

    // 0x18042c403: dec r10d
    *(bytes<0>*)<sym> = t598;

    // 0x18042c41d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t599;
    *(uint8_t*)0x7fff001fed6e = t600;
    *(uint8_t*)0x7fff001fed6d = t601;
    *(uint8_t*)0x7fff001fed6c = t602;
    *(uint8_t*)0x7fff001fed6b = t603;
    *(uint8_t*)0x7fff001fed6a = t604;
    *(uint8_t*)0x7fff001fed69 = t605;
    *(uint64_t*)0x7fff001fed68 = v2930;

    // 0x18042c42b: cmp ebx, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x18042c434: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t607;

    // 0x18042c43e: and ebx, edi
    *(bytes<0>*)<sym> = t608;

    // 0x18042c440: or ebx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x18042c443: not r10d
    *(bytes<0>*)<sym> = t610;

    // 0x18042c448: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t611;

    // 0x18042c44f: lea edx, [rsi + rdx]
    *(bytes<0>*)<sym> = t597;

    // 0x18042c459: test edx, 0xffffff
    *(bytes<0>*)<sym> = t612;

    // 0x18042c463: and r9d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x18042c466: or r9d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x18042c469: add r8d, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x18042c46c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t616;
    *(uint8_t*)0x7fff001fedc6 = t617;
    *(uint8_t*)0x7fff001fedc5 = t618;
    *(uint8_t*)0x7fff001fedc4 = t619;
    *(uint8_t*)0x7fff001fedc3 = t620;
    *(uint8_t*)0x7fff001fedc2 = t621;
    *(uint8_t*)0x7fff001fedc1 = t622;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x18042c470: add r8d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x18042c473: lea edx, [r9 + r8]
    *(bytes<0>*)<sym> = t624;

    // 0x18042c477: dec edx
    *(bytes<0>*)<sym> = t625;

    // 0x18042c48d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t626;
    *(uint8_t*)0x7fff001fed96 = t627;
    *(uint8_t*)0x7fff001fed95 = t628;
    *(uint8_t*)0x7fff001fed94 = t629;
    *(uint8_t*)0x7fff001fed93 = t630;
    *(uint8_t*)0x7fff001fed92 = t631;
    *(uint8_t*)0x7fff001fed91 = t632;
    *(uint64_t*)0x7fff001fed90 = v3249;

    // 0x18042c4aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x2abcd2ea8f0a0741;

    // 0x18042c4b1: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3288;

    // 0x18042c4bf: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x2abcd2ea8f0a0742;

    // 0x18042c4c2: mov qword ptr [rbp - 0x1b8], r15
    *(uint64_t*)0x7fff001fec78 = v3269;

    // 0x18042c4e6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t633;
    *(uint8_t*)0x7fff001fee1e = t634;
    *(uint8_t*)0x7fff001fee1d = t635;
    *(uint8_t*)0x7fff001fee1c = t636;
    *(uint8_t*)0x7fff001fee1b = t637;
    *(uint8_t*)0x7fff001fee1a = t638;
    *(uint8_t*)0x7fff001fee19 = t639;
    *(uint64_t*)0x7fff001fee18 = v3340;

    // 0x18042c4ed: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3324;

    // 0x18042c4fb: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t640;

    // 0x18042c504: and r8d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x18042c50d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t642;
    *(uint8_t*)0x7fff001fec2e = t643;
    *(uint8_t*)0x7fff001fec2d = t644;
    *(uint8_t*)0x7fff001fec2c = t645;
    *(uint8_t*)0x7fff001fec2b = t646;
    *(uint8_t*)0x7fff001fec2a = t647;
    *(uint8_t*)0x7fff001fec29 = t648;
    *(uint64_t*)0x7fff001fec28 = v3368;

    // 0x18042c51a: cmp r12d, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x18042c520: add esi, edx
    *(bytes<0>*)<sym> = t650;

    // 0x18042c529: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t651;

    // 0x18042c535: and edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x18042c53e: add ecx, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x18042c543: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = t654;

    // 0x18042c54b: test esi, 0xffffff
    *(bytes<0>*)<sym> = t655;

    // 0x18042c554: and eax, edx
    *(bytes<0>*)<sym> = t656;

    // 0x18042c556: or eax, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x18042c558: add eax, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x18042c56e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t659;
    *(uint8_t*)0x7fff001fed2e = t660;
    *(uint8_t*)0x7fff001fed2d = t661;
    *(uint8_t*)0x7fff001fed2c = t662;
    *(uint8_t*)0x7fff001fed2b = t663;
    *(uint8_t*)0x7fff001fed2a = t664;
    *(uint8_t*)0x7fff001fed29 = t665;
    *(uint64_t*)0x7fff001fed28 = v3552;

    // 0x18042c57c: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t666;
    *(uint8_t*)0x7fff001fecb6 = t667;
    *(uint8_t*)0x7fff001fecb5 = t668;
    *(uint8_t*)0x7fff001fecb4 = t669;
    *(uint8_t*)0x7fff001fecb3 = t670;
    *(uint8_t*)0x7fff001fecb2 = t671;
    *(uint8_t*)0x7fff001fecb1 = t672;
    *(uint64_t*)0x7fff001fecb0 = v3578;

    // 0x18042c58a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3593;

    // 0x18042c59f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3615;

    // 0x18042c5b6: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3658;

    // 0x18042c5e2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3699;

    // 0x18042c5ef: cmp al, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x18042c5f4: cmp dl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x18042c5fd: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c618: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c61f: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c62c: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18042c632: cmp al, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042c68f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3974;

    // 0x18042c6af: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c6b9: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c6dd: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4038;

    // 0x18042c6fc: mov dword ptr [rbp - 0x130], r11d
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x18042c70c: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c71a: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c72d: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c73c: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c7bb: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v4497;

    // 0x18042c815: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c834: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4665;

    // 0x18042c84a: mov dword ptr [rbp - 0x1e8], eax
    *(uint32_t*)0x7fff001fec48 = 0x54a;

    // 0x18042c86b: mov dword ptr [rbp - 0x1f0], ecx
    *(uint32_t*)0x7fff001fec40 = 0xa0;

    // 0x18042c874: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0xa0;

    // 0x18042c87d: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x300;

    // 0x18042c8ac: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4833;

    // 0x18042c90e: cmp dword ptr [rbp - 0xf0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c924: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c93d: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c946: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c975: cmp word ptr [rbp - 0x1f8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c983: cmp di, ax
    *(bytes<0>*)<sym> = 0x3;

    // 0x18042c9ae: cmp bx, word ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x200;

    // 0x18042c9bd: cmp bx, ax
    *(bytes<0>*)<sym> = 0xffa4;

    // 0x18042ca0a: mov dword ptr [rbp - 0x100], r12d
    *(uint32_t*)0x7fff001fed30 = 0x6;

    // 0x18042ca5f: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xfb15;

    // 0x18042ca66: cmp r15w, di
    *(bytes<0>*)<sym> = 0xfe2e;

    // 0x18042ca74: mov dword ptr [rbp - 0x170], r10d
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x18042cae8: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xfafe;

    // 0x18042caf6: mov dword ptr [rbp - 0x178], r8d
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x18042cb06: mov dword ptr [rbp - 0xf8], r8d
    *(uint32_t*)0x7fff001fed38 = 0x59e;

    // 0x18042cb10: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cb18: mov dword ptr [rbp - 0xf0], r8d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18042cb40: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x8;

    // 0x18042cb6d: cmp word ptr [rbp - 0xa8], r12w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x18042cb7f: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0xfff4;

    // 0x18042cc0d: cmp dword ptr [rbp - 0xf8], 0x2b6
    *(bytes<0>*)<sym> = 0x2e8;

    // 0x18042cc28: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfd18;

    // 0x18042cc40: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xe;

    // 0x18042cc69: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cc77: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cd25: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0xfce5;

    // 0x18042cd3f: mov dword ptr [rbp - 0x264], r12d
    *(uint32_t*)0x7fff001febcc = 0xcfd04b;

    // 0x18042cd74: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x3a6000;

    // 0x18042cd7a: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x9f0000;

    // 0x18042cd7f: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xfb00;

    // 0x18042cd9c: mov qword ptr [rbp - 0x388], rcx
    *(uint64_t*)0x7fff001feaa8 = v6701;

    // 0x18042cdb4: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x48;
    *(uint8_t*)0x7fff001fecbe = 0x89;
    *(uint8_t*)0x7fff001fecbd = 0xb1;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x20;
    *(uint8_t*)0x7fff001fecba = 0x6;
    *(uint8_t*)0x7fff001fecb9 = 0x82;
    *(uint64_t*)0x7fff001fecb8 = v6732;

    // 0x18042cdbf: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v6745;

    // 0x18042cdca: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t673;
    *(uint8_t*)0x7fff001fed5e = t674;
    *(uint8_t*)0x7fff001fed5d = t675;
    *(uint8_t*)0x7fff001fed5c = t676;
    *(uint8_t*)0x7fff001fed5b = t677;
    *(uint8_t*)0x7fff001fed5a = t678;
    *(uint8_t*)0x7fff001fed59 = t679;
    *(uint64_t*)0x7fff001fed58 = v6758;

    // 0x18042cdd8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t680;
    *(uint8_t*)0x7fff001fedce = t681;
    *(uint8_t*)0x7fff001fedcd = t682;
    *(uint8_t*)0x7fff001fedcc = t683;
    *(uint8_t*)0x7fff001fedcb = t684;
    *(uint8_t*)0x7fff001fedca = t685;
    *(uint8_t*)0x7fff001fedc9 = t686;
    *(uint64_t*)0x7fff001fedc8 = v6771;

    // 0x18042cde3: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6784;

    // 0x18042cdf1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v6797;

    // 0x18042cdfc: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t694;
    *(uint8_t*)0x7fff001feace = t695;
    *(uint8_t*)0x7fff001feacd = t696;
    *(uint8_t*)0x7fff001feacc = t697;
    *(uint8_t*)0x7fff001feacb = t698;
    *(uint8_t*)0x7fff001feaca = t699;
    *(uint8_t*)0x7fff001feac9 = t700;
    *(uint64_t*)0x7fff001feac8 = v6810;

    // 0x18042ce0a: mov qword ptr [rbp - 0x370], rdx
    *(uint64_t*)0x7fff001feac0 = v6823;

    // 0x18042ce18: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = t701;
    *(uint8_t*)0x7fff001feabe = t702;
    *(uint8_t*)0x7fff001feabd = t703;
    *(uint8_t*)0x7fff001feabc = t704;
    *(uint8_t*)0x7fff001feabb = t705;
    *(uint8_t*)0x7fff001feaba = t706;
    *(uint8_t*)0x7fff001feab9 = t707;
    *(uint64_t*)0x7fff001feab8 = v6836;

    // 0x18042ce26: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = t708;
    *(uint8_t*)0x7fff001feab6 = t709;
    *(uint8_t*)0x7fff001feab5 = t710;
    *(uint8_t*)0x7fff001feab4 = t711;
    *(uint8_t*)0x7fff001feab3 = t712;
    *(uint8_t*)0x7fff001feab2 = t713;
    *(uint8_t*)0x7fff001feab1 = t714;
    *(uint64_t*)0x7fff001feab0 = v6849;

    // 0x18042ce34: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = t715;
    *(uint8_t*)0x7fff001feaa6 = t716;
    *(uint8_t*)0x7fff001feaa5 = t717;
    *(uint8_t*)0x7fff001feaa4 = t718;
    *(uint8_t*)0x7fff001feaa3 = t719;
    *(uint8_t*)0x7fff001feaa2 = t720;
    *(uint8_t*)0x7fff001feaa1 = t721;
    *(uint64_t*)0x7fff001feaa0 = v6862;

    // 0x18042ce42: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v6875;

    // 0x18042ce70: mov dword ptr [rbp - 0x260], edi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x3;
    *(uint8_t*)0x7fff001febd0 = 0xb8;
    *(uint32_t*)0x7fff001febd0 = 0x3b8;

    // 0x18042ce9b: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cea6: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ced4: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cede: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ceec: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cef8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cf2e: mov dword ptr [rbp - 0x25c], eax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x4b;
    *(uint32_t*)0x7fff001febd4 = 0x4b;

    // 0x18042cf48: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe319a5c56e6335ac;

    // 0x18042cf97: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7328;

    // 0x18042cfbb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7366;

    // 0x18042cfdf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7404;

    // 0x18042d000: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7442;

    // 0x18042d0fa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t722;
    *(uint8_t*)0x7fff001fee26 = t723;
    *(uint8_t*)0x7fff001fee25 = t724;
    *(uint8_t*)0x7fff001fee24 = t725;
    *(uint8_t*)0x7fff001fee23 = t726;
    *(uint8_t*)0x7fff001fee22 = t727;
    *(uint8_t*)0x7fff001fee21 = t728;
    *(uint64_t*)0x7fff001fee20 = v7700;

    // 0x18042d179: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fecd0 = v7276;

    // 0x18042d18f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7868;

    // 0x18042d19e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7885;

    // 0x18042d1aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7902;

    // 0x18042d1b2: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v7917;

    // 0x18042d1bd: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v7932;

    // 0x18042d1c8: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v7947;

    // 0x18042d1d3: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v7962;

    // 0x18042d1de: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v7977;

    // 0x18042d1ec: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t729;
    *(uint8_t*)0x7fff001fee26 = t730;
    *(uint8_t*)0x7fff001fee25 = t731;
    *(uint8_t*)0x7fff001fee24 = t732;
    *(uint8_t*)0x7fff001fee23 = t733;
    *(uint8_t*)0x7fff001fee22 = t734;
    *(uint8_t*)0x7fff001fee21 = t735;
    *(uint64_t*)0x7fff001fee20 = v7994;

    // 0x18042d203: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t736;
    *(uint8_t*)0x7fff001fead6 = t737;
    *(uint8_t*)0x7fff001fead5 = t738;
    *(uint8_t*)0x7fff001fead4 = t739;
    *(uint8_t*)0x7fff001fead3 = t740;
    *(uint8_t*)0x7fff001fead2 = t741;
    *(uint8_t*)0x7fff001fead1 = t742;
    *(uint64_t*)0x7fff001fead0 = v8029;

    // 0x18042d241: mov qword ptr [r14 + rax], rcx
    *(uint8_t*)0x7fff001fec27 = 0xd4;
    *(uint8_t*)0x7fff001fec26 = 0xd7;
    *(uint8_t*)0x7fff001fec25 = 0x6f;
    *(uint8_t*)0x7fff001fec24 = 0x41;
    *(uint8_t*)0x7fff001fec23 = 0xeb;
    *(uint8_t*)0x7fff001fec22 = 0x50;
    *(uint8_t*)0x7fff001fec21 = 0xbc;
    *(uint64_t*)0x7fff001fec20 = v8091;

    // 0x18042d25c: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = t743;
    *(uint8_t*)0x7fff001feade = t744;
    *(uint8_t*)0x7fff001feadd = t745;
    *(uint8_t*)0x7fff001feadc = t746;
    *(uint8_t*)0x7fff001feadb = t747;
    *(uint8_t*)0x7fff001feada = t748;
    *(uint8_t*)0x7fff001fead9 = t749;
    *(uint64_t*)0x7fff001fead8 = v8124;

    // 0x18042d26b: and eax, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x18042d26e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t751;
    *(uint8_t*)0x7fff001fecc6 = t752;
    *(uint8_t*)0x7fff001fecc5 = t753;
    *(uint8_t*)0x7fff001fecc4 = t754;
    *(uint8_t*)0x7fff001fecc3 = t755;
    *(uint8_t*)0x7fff001fecc2 = t756;
    *(uint8_t*)0x7fff001fecc1 = t757;
    *(uint64_t*)0x7fff001fecc0 = v8147;

    // 0x18042d2bf: mov qword ptr [rbp - 0x350], r9
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8177;

    // 0x18042d2cc: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d2f4: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d2fd: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d3f4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8628;

    // 0x18042d415: mov qword ptr [rbp - 0x1f0], rsi
    *(uint64_t*)0x7fff001fec40 = v8682;

    // 0x18042d461: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v8771;

    // 0x18042d472: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8793;

    // 0x18042d572: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9062;

    // 0x18042d5c3: cmp r14, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x18042d5d0: movzx ecx, sil
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x18042d5d4: and r11d, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x18042d5d7: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t762;
    *(uint8_t*)0x7fff001fed8e = t763;
    *(uint8_t*)0x7fff001fed8d = t764;
    *(uint8_t*)0x7fff001fed8c = t765;
    *(uint8_t*)0x7fff001fed8b = t766;
    *(uint8_t*)0x7fff001fed8a = t767;
    *(uint8_t*)0x7fff001fed89 = t768;
    *(uint64_t*)0x7fff001fed88 = v9174;

    // 0x18042d60a: mov qword ptr [rbp - 0x348], rdi
    *(uint8_t*)0x7fff001feaef = t769;
    *(uint8_t*)0x7fff001feaee = t770;
    *(uint8_t*)0x7fff001feaed = t771;
    *(uint8_t*)0x7fff001feaec = t772;
    *(uint8_t*)0x7fff001feaeb = t773;
    *(uint8_t*)0x7fff001feaea = t774;
    *(uint8_t*)0x7fff001feae9 = t775;
    *(uint64_t*)0x7fff001feae8 = v9241;

    // 0x18042d6f1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t776;
    *(uint8_t*)0x7fff001fed56 = t777;
    *(uint8_t*)0x7fff001fed55 = t778;
    *(uint8_t*)0x7fff001fed54 = t779;
    *(uint8_t*)0x7fff001fed53 = t780;
    *(uint8_t*)0x7fff001fed52 = t781;
    *(uint8_t*)0x7fff001fed51 = t782;
    *(uint64_t*)0x7fff001fed50 = v9480;

    // 0x18042d6f8: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t783;
    *(uint8_t*)0x7fff001fed4e = t784;
    *(uint8_t*)0x7fff001fed4d = t785;
    *(uint8_t*)0x7fff001fed4c = t786;
    *(uint8_t*)0x7fff001fed4b = t787;
    *(uint8_t*)0x7fff001fed4a = t788;
    *(uint8_t*)0x7fff001fed49 = t789;
    *(uint64_t*)0x7fff001fed48 = v9269;

    // 0x18042d747: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8bce6816b5932d4d;

    // 0x18042d75a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9612;

    // 0x18042d78d: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x48;
    *(uint8_t*)0x7fff001feaf6 = 0x7b;
    *(uint8_t*)0x7fff001feaf5 = 0x29;
    *(uint8_t*)0x7fff001feaf4 = 0x59;
    *(uint8_t*)0x7fff001feaf3 = 0x32;
    *(uint8_t*)0x7fff001feaf2 = 0xd;
    *(uint8_t*)0x7fff001feaf1 = 0xb5;
    *(uint64_t*)0x7fff001feaf0 = v9679;

    // 0x18042d797: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t790;
    *(uint8_t*)0x7fff001fecde = t791;
    *(uint8_t*)0x7fff001fecdd = t792;
    *(uint8_t*)0x7fff001fecdc = t793;
    *(uint8_t*)0x7fff001fecdb = t794;
    *(uint8_t*)0x7fff001fecda = t795;
    *(uint8_t*)0x7fff001fecd9 = t796;
    *(uint64_t*)0x7fff001fecd8 = v8815;

    // 0x18042d848: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v9784;

    // 0x18042d8a6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9999;

    // 0x18042d8f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbed9bfd3f0201123;

    // 0x18042d91c: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = t797;
    *(uint8_t*)0x7fff001feb0e = t798;
    *(uint8_t*)0x7fff001feb0d = t799;
    *(uint8_t*)0x7fff001feb0c = t800;
    *(uint8_t*)0x7fff001feb0b = t801;
    *(uint8_t*)0x7fff001feb0a = t802;
    *(uint8_t*)0x7fff001feb09 = t803;
    *(uint64_t*)0x7fff001feb08 = v10127;

    // 0x18042d960: mov qword ptr [rbp - 0x2f8], rax
    *(uint64_t*)0x7fff001feb38 = v10193;

    // 0x18042d97a: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0xd4;
    *(uint8_t*)0x7fff001feb5e = 0xd7;
    *(uint8_t*)0x7fff001feb5d = 0x6f;
    *(uint8_t*)0x7fff001feb5c = 0x41;
    *(uint8_t*)0x7fff001feb5b = 0xeb;
    *(uint8_t*)0x7fff001feb5a = 0x50;
    *(uint8_t*)0x7fff001feb59 = 0xbc;
    *(uint64_t*)0x7fff001feb58 = v10212;

    // 0x18042d98c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10227;

    // 0x18042d99e: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v10242;

    // 0x18042d9b0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10257;

    // 0x18042d9bf: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v10270;

    // 0x18042d9ca: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = t804;
    *(uint8_t*)0x7fff001feb26 = t805;
    *(uint8_t*)0x7fff001feb25 = t806;
    *(uint8_t*)0x7fff001feb24 = t807;
    *(uint8_t*)0x7fff001feb23 = t808;
    *(uint8_t*)0x7fff001feb22 = t809;
    *(uint8_t*)0x7fff001feb21 = t810;
    *(uint64_t*)0x7fff001feb20 = v10285;

    // 0x18042d9d4: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t811;
    *(uint8_t*)0x7fff001feb2e = t812;
    *(uint8_t*)0x7fff001feb2d = t813;
    *(uint8_t*)0x7fff001feb2c = t814;
    *(uint8_t*)0x7fff001feb2b = t815;
    *(uint8_t*)0x7fff001feb2a = t816;
    *(uint8_t*)0x7fff001feb29 = t817;
    *(uint64_t*)0x7fff001feb28 = v10298;

    // 0x18042d9ed: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = t818;
    *(uint8_t*)0x7fff001feb36 = t819;
    *(uint8_t*)0x7fff001feb35 = t820;
    *(uint8_t*)0x7fff001feb34 = t821;
    *(uint8_t*)0x7fff001feb33 = t822;
    *(uint8_t*)0x7fff001feb32 = t823;
    *(uint8_t*)0x7fff001feb31 = t824;
    *(uint64_t*)0x7fff001feb30 = v10333;

    // 0x18042da02: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t825;
    *(uint8_t*)0x7fff001feb1e = t826;
    *(uint8_t*)0x7fff001feb1d = t827;
    *(uint8_t*)0x7fff001feb1c = t828;
    *(uint8_t*)0x7fff001feb1b = t829;
    *(uint8_t*)0x7fff001feb1a = t830;
    *(uint8_t*)0x7fff001feb19 = t831;
    *(uint64_t*)0x7fff001feb18 = v10358;

    // 0x18042da42: mov qword ptr [rbp - 0x338], r9
    *(uint8_t*)0x7fff001feaff = 0xc7;
    *(uint8_t*)0x7fff001feafe = 0xcb;
    *(uint8_t*)0x7fff001feafd = 0x7a;
    *(uint8_t*)0x7fff001feafc = 0xa4;
    *(uint8_t*)0x7fff001feafb = 0x79;
    *(uint8_t*)0x7fff001feafa = 0xf2;
    *(uint8_t*)0x7fff001feaf9 = 0xae;
    *(uint64_t*)0x7fff001feaf8 = v10437;

    // 0x18042da74: mov qword ptr [rbp - 0x320], rdi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10419;

    // 0x18042da82: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t832;
    *(uint8_t*)0x7fff001feb46 = t833;
    *(uint8_t*)0x7fff001feb45 = t834;
    *(uint8_t*)0x7fff001feb44 = t835;
    *(uint8_t*)0x7fff001feb43 = t836;
    *(uint8_t*)0x7fff001feb42 = t837;
    *(uint8_t*)0x7fff001feb41 = t838;
    *(uint64_t*)0x7fff001feb40 = v10522;

    // 0x18042daa1: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v10553;

    // 0x18042daab: mov qword ptr [rbp - 0x2e8], r12
    *(uint8_t*)0x7fff001feb4f = t839;
    *(uint8_t*)0x7fff001feb4e = t840;
    *(uint8_t*)0x7fff001feb4d = t841;
    *(uint8_t*)0x7fff001feb4c = t842;
    *(uint8_t*)0x7fff001feb4b = t843;
    *(uint8_t*)0x7fff001feb4a = t844;
    *(uint8_t*)0x7fff001feb49 = t845;
    *(uint64_t*)0x7fff001feb48 = v10575;

    // 0x18042db4f: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10755;

    // 0x18042db60: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10783;

    // 0x18042db8b: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10822;

    // 0x18042db95: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = t846;
    *(uint8_t*)0x7fff001feb56 = t847;
    *(uint8_t*)0x7fff001feb55 = t848;
    *(uint8_t*)0x7fff001feb54 = t849;
    *(uint8_t*)0x7fff001feb53 = t850;
    *(uint8_t*)0x7fff001feb52 = t851;
    *(uint8_t*)0x7fff001feb51 = t852;
    *(uint64_t*)0x7fff001feb50 = v10841;

    // 0x18042dbdb: lea r8d, [rsi + rdx]
    *(bytes<0>*)<sym> = t853;

    // 0x18042dbdf: and r8d, ebx
    *(bytes<0>*)<sym> = t854;

    // 0x18042dbf6: cmp r9d, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x18042dc03: add r9d, ebx
    *(bytes<0>*)<sym> = t856;

    // 0x18042dc06: add r10d, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x18042dc1a: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t858;

    // 0x18042dc1d: and r9d, edx
    *(bytes<0>*)<sym> = t859;

    // 0x18042dc23: cmp r11d, r9d
    *(bytes<0>*)<sym> = t860;

    // 0x18042dc2d: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t861;

    // 0x18042dc38: and r9d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x18042dc3b: or r9d, r10d
    *(bytes<0>*)<sym> = t863;

    // 0x18042dc3e: add r9d, esi
    *(bytes<0>*)<sym> = t864;

    // 0x18042dcdf: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t865;
    *(uint8_t*)0x7fff001feb6e = t866;
    *(uint8_t*)0x7fff001feb6d = t867;
    *(uint8_t*)0x7fff001feb6c = t868;
    *(uint8_t*)0x7fff001feb6b = t869;
    *(uint8_t*)0x7fff001feb6a = t870;
    *(uint8_t*)0x7fff001feb69 = t871;
    *(uint64_t*)0x7fff001feb68 = v11243;

    // 0x18042dd59: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042dd7f: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042dd89: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042de42: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t872;
    *(uint8_t*)0x7fff001feb76 = t873;
    *(uint8_t*)0x7fff001feb75 = t874;
    *(uint8_t*)0x7fff001feb74 = t875;
    *(uint8_t*)0x7fff001feb73 = t876;
    *(uint8_t*)0x7fff001feb72 = t877;
    *(uint8_t*)0x7fff001feb71 = t878;
    *(uint64_t*)0x7fff001feb70 = v11673;

    // 0x18042de5e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t879;
    *(uint8_t*)0x7fff001fed46 = t880;
    *(uint8_t*)0x7fff001fed45 = t881;
    *(uint8_t*)0x7fff001fed44 = t882;
    *(uint8_t*)0x7fff001fed43 = t883;
    *(uint8_t*)0x7fff001fed42 = t884;
    *(uint8_t*)0x7fff001fed41 = t885;
    *(uint64_t*)0x7fff001fed40 = v11708;

    // 0x18042de68: mov qword ptr [rbp - 0x2b8], r15
    *(uint8_t*)0x7fff001feb7f = t886;
    *(uint8_t*)0x7fff001feb7e = t887;
    *(uint8_t*)0x7fff001feb7d = t888;
    *(uint8_t*)0x7fff001feb7c = t889;
    *(uint8_t*)0x7fff001feb7b = t890;
    *(uint8_t*)0x7fff001feb7a = t891;
    *(uint8_t*)0x7fff001feb79 = t892;
    *(uint64_t*)0x7fff001feb78 = v11727;

    // 0x18042de7f: mov qword ptr [rbp - 0x2b0], rcx
    *(uint64_t*)0x7fff001feb80 = v11761;

    // 0x18042deb3: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = t893;
    *(uint8_t*)0x7fff001feb8e = t894;
    *(uint8_t*)0x7fff001feb8d = t895;
    *(uint8_t*)0x7fff001feb8c = t896;
    *(uint8_t*)0x7fff001feb8b = t897;
    *(uint8_t*)0x7fff001feb8a = t898;
    *(uint8_t*)0x7fff001feb89 = t899;
    *(uint64_t*)0x7fff001feb88 = v11806;

    // 0x18042df29: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0xed;
    *(uint8_t*)0x7fff001feb9a = 0x35;
    *(uint8_t*)0x7fff001feb99 = 0x70;
    *(uint64_t*)0x7fff001feb98 = v11933;

    // 0x18042df47: mov dword ptr [rbp - 0x258], r8d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x3;
    *(uint8_t*)0x7fff001febd8 = 0x42;
    *(uint32_t*)0x7fff001febd8 = 0x342;

    // 0x18042df4e: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x4a;
    *(uint8_t*)0x7fff001feb96 = 0xe7;
    *(uint8_t*)0x7fff001feb95 = 0x4;
    *(uint8_t*)0x7fff001feb94 = 0x7;
    *(uint8_t*)0x7fff001feb93 = 0xdc;
    *(uint8_t*)0x7fff001feb92 = 0xbf;
    *(uint8_t*)0x7fff001feb91 = 0x81;
    *(uint64_t*)0x7fff001feb90 = v11843;

    // 0x18042df71: mov dword ptr [rbp - 0x1e0], esi
    *(uint32_t*)0x7fff001fec50 = 0x178;

    // 0x18042df80: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12025;

    // 0x18042df96: mov qword ptr [rbp - 0x1b0], r15
    *(uint64_t*)0x7fff001fec80 = v11862;

    // 0x18042dfc1: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18042dfc8: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042dfed: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042e00c: test r12b, r12b
    *(bytes<0>*)<sym> = 0x5;

    // 0x18042e015: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e01f: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e033: cmp r13b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e03a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e09a: cmp word ptr [rbp - 0x98], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0a8: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0e1: cmp word ptr [rbp - 0x50], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0f0: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e104: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e113: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e134: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12789;

    // 0x18042e157: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12840;

    // 0x18042e171: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x8a7;

    // 0x18042e1d5: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18042e22f: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v13180;

    // 0x18042e246: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v13210;

    // 0x18042e24d: mov dword ptr [rbp - 0x1d0], r15d
    *(uint32_t*)0x7fff001fec60 = 0x40000;

    // 0x18042e26d: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13259;

    // 0x18042e2a9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v13349;

    // 0x18042e2b2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13366;

    // 0x18042e2cb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13404;

    // 0x18042e2e7: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x18042e32a: mov dword ptr [rbp - 0x240], esi
    *(uint32_t*)0x7fff001febf0 = 0x148;

    // 0x18042e337: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e33f: mov dword ptr [rbp - 0x244], edx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x18042e347: mov dword ptr [rbp - 0x23c], esi
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x18042e353: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13601;

    // 0x18042e37c: cmp word ptr [rbp - 8], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e385: mov dword ptr [rbp - 0x218], esi
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x18042e38d: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e394: mov dword ptr [rbp - 0x250], edx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x18042e3ab: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v13720;

    // 0x18042e3b2: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13735;

    // 0x18042e3c0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13755;

    // 0x18042e3c7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13770;

    // 0x18042e3ea: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v13848;

    // 0x18042e3fe: mov dword ptr [rbp - 0x238], esi
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x18042e428: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e42f: mov dword ptr [rbp - 0x220], edx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18042e438: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v13961;

    // 0x18042e441: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e447: mov dword ptr [rbp - 0x254], edx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x18042e466: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14026;

    // 0x18042e486: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14056;

    // 0x18042e493: mov dword ptr [rbp - 0x228], esi
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x18042e4b9: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14131;

    // 0x18042e4cb: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x18042e4f7: mov dword ptr [rbp - 0x1d8], ecx
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x18042e516: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e53c: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v14304;

    // 0x18042e54b: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e551: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v14348;

    // 0x18042e55f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14363;

    // 0x18042e574: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14396;

    // 0x18042e582: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v14416;

    // 0x18042e597: mov qword ptr [rbp - 0x290], rax
    *(uint64_t*)0x7fff001feba0 = v14449;

    // 0x18042e5ae: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14471;

    // 0x18042e5bc: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e5d5: mov dword ptr [rbp - 0x234], edx
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x18042e5dd: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e5f3: mov qword ptr [rbp - 0x288], rax
    *(uint64_t*)0x7fff001feba8 = v14573;

    // 0x18042e607: cmp word ptr [rbp - 0x240], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e614: test dword ptr [rbp - 0x23c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e67b: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e68c: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e6c1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14785;

    // 0x18042e6e0: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v14869;

    // 0x18042e71c: cmp word ptr [rbp - 0x234], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e72a: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v14973;

    // 0x18042e739: cmp word ptr [rbp - 0x68], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e742: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x18042e79f: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x18042e7e6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v15241;

    // 0x18042e80c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15287;

    // 0x18042e816: cmp word ptr [rbp - 0x90], si
    *(bytes<0>*)<sym> = 0xfa00;

    // 0x18042e829: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x600;

    // 0x18042e841: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e848: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e85a: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x18042e89d: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0xa0;

    // 0x18042e8ee: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v15561;

    // 0x18042e901: shr dword ptr [rbp - 0xe0], 5
    *(uint32_t*)0x7fff001fed50 = 0x4;

    // 0x18042e910: shr dword ptr [rbp - 0x158], 5
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18042e955: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e969: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea00: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea08: cmp r12w, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea29: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea37: cmp bx, word ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea45: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea5e: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0xa3;

    // 0x18042ea67: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea73: cmp ax, dx
    *(bytes<0>*)<sym> = 0xa3;

    // 0x18042eab4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16248;

    // 0x18042ead2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16296;

    // 0x18042eb0f: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18042eb5b: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0xd9fa4fb3;

    // 0x18042eb77: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16547;

    // 0x18042eb7b: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x100;

    // 0x18042eb86: mov dword ptr [rbp - 0x40], r14d
    *(uint32_t*)0x7fff001fedf0 = 0x13;

    // 0x18042eb93: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16596;

    // 0x18042eb9c: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18042eba7: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18042ebcf: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v16695;

    // 0x18042ec06: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x18042ec4b: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v16875;

    // 0x18042ec54: cmp bx, r13w
    *(bytes<0>*)<sym> = 0xfac1;

    // 0x18042ec63: cmp di, r13w
    *(bytes<0>*)<sym> = 0xffe8;

    // 0x18042ec6e: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18042ec7f: mov dword ptr [rbp - 0x1a8], edx
    *(uint32_t*)0x7fff001fec88 = 0x749;

    // 0x18042ec8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x7;
    *(uint64_t*)0x7fff001fed00 = v16987;

    // 0x18042eca7: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x13;

    // 0x18042ecc5: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ecd9: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v17077;

    // 0x18042ecec: mov dword ptr [rbp - 0x168], edx
    *(uint32_t*)0x7fff001fecc8 = 0x14;

    // 0x18042ed0a: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v17137;

    // 0x18042ed33: mov dword ptr [rbp - 0x1a0], esi
    *(uint32_t*)0x7fff001fec90 = 0x3ec;

    // 0x18042ed4a: cmp cx, ax
    *(bytes<0>*)<sym> = 0x4d;

    // 0x18042ed55: mov dword ptr [rbp - 0x110], ecx
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x18042ed5e: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x3a;
    *(uint8_t*)0x7fff001fec81 = 0x7f;
    *(uint64_t*)0x7fff001fec80 = v17292;

    // 0x18042ed67: cmp dx, ax
    *(bytes<0>*)<sym> = 0x200;

    // 0x18042ed6d: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x18042ed88: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v17357;

    // 0x18042eda7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v17385;

    // 0x18042edc2: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x18042edcb: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17439;

    // 0x18042edda: mov dword ptr [rbp - 0x10c], r12d
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x18042ede5: mov dword ptr [rbp - 0x118], edi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18042edf0: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v17491;

    // 0x18042ee20: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ee26: mov dword ptr [rbp - 0x124], ecx
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x18042ee40: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v17621;

    // 0x18042ee4e: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ee54: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18042ee68: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v17680;

    // 0x18042ee74: mov dword ptr [rbp - 0x114], edx
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18042ee7f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17710;

    // 0x18042ee8c: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18042ee95: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v17741;

    // 0x18042eea3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17761;

    // 0x18042eea7: shr dword ptr [rbp - 0x58], 5
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18042eeb7: cmp word ptr [rbp - 0xc0], ax
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x18042eec1: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18042eed0: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042eefc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17885;

    // 0x18042ef1a: cmp cx, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x18042ef31: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042ef40: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ef56: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ef6f: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v18073;

    // 0x18042efbf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18186;

    // 0x18042efe2: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v18235;

    // 0x18042efeb: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xff14;

    // 0x18042eff4: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18042efff: cmp word ptr [rbp - 0x80], di
    *(bytes<0>*)<sym> = 0xfc14;

    // 0x18042f009: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v18298;

    // 0x18042f02d: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0xa0;

    // 0x18042f043: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x4;

    // 0x18042f05d: mov dword ptr [rbp - 0xac], eax
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18042f063: mov qword ptr [rbp - 0x1a8], r13
    *(uint64_t*)0x7fff001fec88 = v18160;

    // 0x18042f070: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x1f00;

    // 0x18042f0b3: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x3;
    *(uint8_t*)0x7fff001fee0c = 0xa4;
    *(uint32_t*)0x7fff001fee0c = 0x3a4;

    // 0x18042f0c9: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x74a;

    // 0x18042f0e3: cmp cx, dx
    *(bytes<0>*)<sym> = 0xb6;

    // 0x18042f0ed: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x18042f0f6: cmp ax, dx
    *(bytes<0>*)<sym> = 0x57f;

    // 0x18042f0fc: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x281;

    // 0x18042f10e: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x18042f163: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f171: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v18823;

    // 0x18042f178: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1c9: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1df: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1e6: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18042f1f0: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x48;

    // 0x18042f23e: shr dword ptr [rbp - 0x38], 5
    *(uint32_t*)0x7fff001fedf8 = 0x7;

    // 0x18042f261: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f268: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18042f279: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f280: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18042f2de: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xfc5c;

    // 0x18042f2f9: cmp r12w, word ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = 0x300;

    // 0x18042f306: cmp r8w, di
    *(bytes<0>*)<sym> = 0xa4;

    // 0x18042f312: cmp ax, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x3a4;

    // 0x18042f385: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x12a6e8;

    // 0x18042f391: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0xbf8;

    // 0x18042f403: cmp word ptr [rbp - 0x258], r10w
    *(bytes<0>*)<sym> = 0x118;

    // 0x18042f422: mov dword ptr [rbp - 0x198], r12d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x68;

    // 0x18042f42c: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x1cb;

    // 0x18042f437: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x635;

    // 0x18042f47f: cmp dword ptr [rbp - 0x20], r8d
    *(bytes<0>*)<sym> = 0xff198000;

    // 0x18042f487: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xff388000;

    // 0x18042f49f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v19997;

    // 0x18042f50b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t900;
    *(uint8_t*)0x7fff001fee16 = t901;
    *(uint8_t*)0x7fff001fee15 = t902;
    *(uint8_t*)0x7fff001fee14 = t903;
    *(uint8_t*)0x7fff001fee13 = t766;
    *(uint8_t*)0x7fff001fee12 = t767;
    *(uint8_t*)0x7fff001fee11 = t768;
    *(uint64_t*)0x7fff001fee10 = v20118;

    // 0x18042f52a: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t904;
    *(uint8_t*)0x7fff001fec2e = t905;
    *(uint8_t*)0x7fff001fec2d = t906;
    *(uint8_t*)0x7fff001fec2c = t907;
    *(uint8_t*)0x7fff001fec2b = t908;
    *(uint8_t*)0x7fff001fec2a = t909;
    *(uint8_t*)0x7fff001fec29 = t910;
    *(uint64_t*)0x7fff001fec28 = v20170;

    // 0x18042f549: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v20205;

    // 0x18042f5a9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t911;
    *(uint8_t*)0x7fff001fed36 = t912;
    *(uint8_t*)0x7fff001fed35 = t913;
    *(uint8_t*)0x7fff001fed34 = t914;
    *(uint8_t*)0x7fff001fed33 = t915;
    *(uint8_t*)0x7fff001fed32 = t916;
    *(uint8_t*)0x7fff001fed31 = t917;
    *(uint64_t*)0x7fff001fed30 = v20298;

    // 0x18042f5f0: cmp edi, esi
    *(bytes<0>*)<sym> = 0x4b;

    // 0x18042f5fa: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x96;

    // 0x18042f60e: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f614: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f688: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x4b;

    // 0x18042f68e: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x14;

    // 0x18042f6fd: imul eax, r12d, 0x7660db6b
    *(bytes<0>*)<sym> = t918;

    // 0x18042f759: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t919;
    *(uint8_t*)0x7fff001fee46 = t920;
    *(uint8_t*)0x7fff001fee45 = t921;
    *(uint8_t*)0x7fff001fee44 = t922;
    *(uint8_t*)0x7fff001fee43 = t923;
    *(uint8_t*)0x7fff001fee42 = t924;
    *(uint8_t*)0x7fff001fee41 = t925;
    *(uint64_t*)0x7fff001fee40 = v20871;

    // 0x18042f764: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t926;
    *(uint8_t*)0x7fff001fee4e = t927;
    *(uint8_t*)0x7fff001fee4d = t928;
    *(uint8_t*)0x7fff001fee4c = t929;
    *(uint8_t*)0x7fff001fee4b = t930;
    *(uint8_t*)0x7fff001fee4a = t931;
    *(uint8_t*)0x7fff001fee49 = t932;
    *(uint64_t*)0x7fff001fee48 = v20884;

    // 0x18042f770: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t933;
    *(uint8_t*)0x7fff001feebe = t934;
    *(uint8_t*)0x7fff001feebd = t935;
    *(uint8_t*)0x7fff001feebc = t936;
    *(uint8_t*)0x7fff001feebb = t937;
    *(uint8_t*)0x7fff001feeba = t938;
    *(uint8_t*)0x7fff001feeb9 = t939;
    *(uint64_t*)0x7fff001feeb8 = v20897;

    // 0x18042f77c: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t940;
    *(uint8_t*)0x7fff001feec6 = t941;
    *(uint8_t*)0x7fff001feec5 = t942;
    *(uint8_t*)0x7fff001feec4 = t943;
    *(uint8_t*)0x7fff001feec3 = t944;
    *(uint8_t*)0x7fff001feec2 = t945;
    *(uint8_t*)0x7fff001feec1 = t946;
    *(uint64_t*)0x7fff001feec0 = v20910;

    // 0x18042f78b: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t947;
    *(uint8_t*)0x7fff001feece = t948;
    *(uint8_t*)0x7fff001feecd = t949;
    *(uint8_t*)0x7fff001feecc = t950;
    *(uint8_t*)0x7fff001feecb = t951;
    *(uint8_t*)0x7fff001feeca = t952;
    *(uint8_t*)0x7fff001feec9 = t953;
    *(uint64_t*)0x7fff001feec8 = v20923;

    // 0x18042f79a: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t954;
    *(uint8_t*)0x7fff001feefe = t955;
    *(uint8_t*)0x7fff001feefd = t956;
    *(uint8_t*)0x7fff001feefc = t957;
    *(uint8_t*)0x7fff001feefb = t958;
    *(uint8_t*)0x7fff001feefa = t959;
    *(uint8_t*)0x7fff001feef9 = t960;
    *(uint64_t*)0x7fff001feef8 = v20936;

    // 0x18042f7a9: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t961;
    *(uint8_t*)0x7fff001fef0e = t962;
    *(uint8_t*)0x7fff001fef0d = t963;
    *(uint8_t*)0x7fff001fef0c = t964;
    *(uint8_t*)0x7fff001fef0b = t965;
    *(uint8_t*)0x7fff001fef0a = t966;
    *(uint8_t*)0x7fff001fef09 = t967;
    *(uint64_t*)0x7fff001fef08 = v20949;

    // 0x18042f7b8: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t968;
    *(uint8_t*)0x7fff001fef36 = t969;
    *(uint8_t*)0x7fff001fef35 = t970;
    *(uint8_t*)0x7fff001fef34 = t971;
    *(uint8_t*)0x7fff001fef33 = t972;
    *(uint8_t*)0x7fff001fef32 = t973;
    *(uint8_t*)0x7fff001fef31 = t974;
    *(uint64_t*)0x7fff001fef30 = v20962;

    // 0x18042f7c7: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v20975;

    // 0x18042f7cf: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t975;
    *(uint8_t*)0x7fff001fef66 = t976;
    *(uint8_t*)0x7fff001fef65 = t977;
    *(uint8_t*)0x7fff001fef64 = t978;
    *(uint8_t*)0x7fff001fef63 = t979;
    *(uint8_t*)0x7fff001fef62 = t980;
    *(uint8_t*)0x7fff001fef61 = t981;
    *(uint64_t*)0x7fff001fef60 = v20274;

    // 0x18042f7de: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t982;
    *(uint8_t*)0x7fff001fef7e = t983;
    *(uint8_t*)0x7fff001fef7d = t984;
    *(uint8_t*)0x7fff001fef7c = t985;
    *(uint8_t*)0x7fff001fef7b = t986;
    *(uint8_t*)0x7fff001fef7a = t987;
    *(uint8_t*)0x7fff001fef79 = t988;
    *(uint64_t*)0x7fff001fef78 = v20999;

    // 0x18042f7e6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t989;
    *(uint8_t*)0x7fff001fefb6 = t990;
    *(uint8_t*)0x7fff001fefb5 = t991;
    *(uint8_t*)0x7fff001fefb4 = t992;
    *(uint8_t*)0x7fff001fefb3 = t993;
    *(uint8_t*)0x7fff001fefb2 = t994;
    *(uint8_t*)0x7fff001fefb1 = t995;
    *(uint64_t*)0x7fff001fefb0 = v20819;

    // 0x18042f7ee: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t996;
    *(uint8_t*)0x7fff001fefbe = t997;
    *(uint8_t*)0x7fff001fefbd = t998;
    *(uint8_t*)0x7fff001fefbc = t999;
    *(uint8_t*)0x7fff001fefbb = t1000;
    *(uint8_t*)0x7fff001fefba = t1001;
    *(uint8_t*)0x7fff001fefb9 = t1002;
    *(uint64_t*)0x7fff001fefb8 = v20851;

    // 0x18042f809: and edx, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x18042f82f: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v21072;

    // 0x18042f8e8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1004;
    *(uint8_t*)0x7fff001fefde = t1005;
    *(uint8_t*)0x7fff001fefdd = t1006;
    *(uint8_t*)0x7fff001fefdc = t1007;
    *(uint8_t*)0x7fff001fefdb = t1008;
    *(uint8_t*)0x7fff001fefda = t1009;
    *(uint8_t*)0x7fff001fefd9 = t1010;
    *(uint64_t*)0x7fff001fefd8 = v21259;

    // 0x18042f939: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v21339;

    // 0x18042f967: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v21388;

    // 0x1803ac1c7: lock cmpxchg16b xmmword ptr [rsi]
    *(bytes<0>*)<sym> = t1011;
    *(uint8_t*)0x180340f8f = t1012;
    *(uint8_t*)0x180340f8e = t1013;
    *(uint8_t*)0x180340f8d = t1014;
    *(uint8_t*)0x180340f8c = t1015;
    *(uint8_t*)0x180340f8b = t1016;
    *(uint8_t*)0x180340f8a = t1017;
    *(uint8_t*)0x180340f89 = t1018;
    *(uint8_t*)0x180340f88 = t1019;
    *(uint8_t*)0x180340f87 = t1020;
    *(uint8_t*)0x180340f86 = t1021;
    *(uint8_t*)0x180340f85 = t1022;
    *(uint8_t*)0x180340f84 = t1023;
    *(uint8_t*)0x180340f83 = t1024;
    *(uint8_t*)0x180340f82 = t1025;
    *(uint8_t*)0x180340f81 = t1026;
    *(uint128_t*)0x180340f80 = t1027;

    // 0x1803ac1cc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1028;
    *(uint8_t*)0x7fff001fefde = t1029;
    *(uint8_t*)0x7fff001fefdd = t1030;
    *(uint8_t*)0x7fff001fefdc = t1031;
    *(uint8_t*)0x7fff001fefdb = t1032;
    *(uint8_t*)0x7fff001fefda = t1033;
    *(uint8_t*)0x7fff001fefd9 = t1034;
    *(uint64_t*)0x7fff001fefd8 = v21593;

    // 0x1803ac1d4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1035;
    *(uint8_t*)0x7fff001fefe6 = t1036;
    *(uint8_t*)0x7fff001fefe5 = t1037;
    *(uint8_t*)0x7fff001fefe4 = t1038;
    *(uint8_t*)0x7fff001fefe3 = t1039;
    *(uint8_t*)0x7fff001fefe2 = t1040;
    *(uint8_t*)0x7fff001fefe1 = t1041;
    *(uint64_t*)0x7fff001fefe0 = v21592;

    // 0x1803ac1dc: pushfq
    *(uint8_t*)0x7fff001fee37 = t1042;
    *(uint8_t*)0x7fff001fee36 = t1043;
    *(uint8_t*)0x7fff001fee35 = t1044;
    *(uint8_t*)0x7fff001fee34 = t1045;
    *(uint8_t*)0x7fff001fee33 = t1046;
    *(uint8_t*)0x7fff001fee32 = t1047;
    *(uint8_t*)0x7fff001fee31 = t1048;
    *(uint64_t*)0x7fff001fee30 = t297;

    // 0x1803ac1de: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = t1049;
    *(uint8_t*)0x7fff001fefee = t1050;
    *(uint8_t*)0x7fff001fefed = t1051;
    *(uint8_t*)0x7fff001fefec = t1052;
    *(uint8_t*)0x7fff001fefeb = t1053;
    *(uint8_t*)0x7fff001fefea = t1054;
    *(uint8_t*)0x7fff001fefe9 = t1048;
    *(uint64_t*)0x7fff001fefe8 = v21631;

    // 0x180e25763: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t1055;
    *(uint8_t*)0x7fff001fee46 = t1056;
    *(uint8_t*)0x7fff001fee45 = t1057;
    *(uint8_t*)0x7fff001fee44 = t1058;
    *(uint8_t*)0x7fff001fee43 = t1059;
    *(uint8_t*)0x7fff001fee42 = t1060;
    *(uint8_t*)0x7fff001fee41 = t1061;
    *(uint64_t*)0x7fff001fee40 = v21651;

    // 0x180e25774: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t1062;
    *(uint8_t*)0x7fff001feff6 = t1063;
    *(uint8_t*)0x7fff001feff5 = t1064;
    *(uint8_t*)0x7fff001feff4 = t1065;
    *(uint8_t*)0x7fff001feff3 = t1066;
    *(uint8_t*)0x7fff001feff2 = t1067;
    *(uint8_t*)0x7fff001feff1 = t1068;
    *(uint64_t*)0x7fff001feff0 = v21672;

    // 0x1808c3595: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3d;
    *(uint8_t*)0x7fff001fee31 = 0x23;
    *(uint64_t*)0x7fff001fee30 = v21561;

    // 0x1808c35a8: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v21733;

    // 0x1808c35d0: cmp r15, rax
    *(bytes<0>*)<sym> = t1069;

    // 0x1808c369e: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0xef;
    *(uint8_t*)0x7fff001fec5e = 0xd0;
    *(uint8_t*)0x7fff001fec5d = 0xce;
    *(uint8_t*)0x7fff001fec5c = 0x24;
    *(uint8_t*)0x7fff001fec5b = 0xf9;
    *(uint8_t*)0x7fff001fec5a = 0xe7;
    *(uint8_t*)0x7fff001fec59 = 0xc3;
    *(uint64_t*)0x7fff001fec58 = v21911;

    // 0x1808c36e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c36ed: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22088;

    // 0x1808c3709: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22119;

    // 0x1808c3724: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22148;

    // 0x1808c3738: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v22177;

    // 0x1808c374c: mov qword ptr [rbp - 0x300], r10
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v22008;

    // 0x1808c37a1: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0xa3;
    *(uint8_t*)0x7fff001feb86 = 0xbc;
    *(uint8_t*)0x7fff001feb85 = 0x32;
    *(uint8_t*)0x7fff001feb84 = 0xcd;
    *(uint8_t*)0x7fff001feb83 = 0x56;
    *(uint8_t*)0x7fff001feb82 = 0x49;
    *(uint8_t*)0x7fff001feb81 = 0xfe;
    *(uint64_t*)0x7fff001feb80 = v22310;

    // 0x1808c37d4: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = t1070;
    *(uint8_t*)0x7fff001feb3e = t1071;
    *(uint8_t*)0x7fff001feb3d = t1072;
    *(uint8_t*)0x7fff001feb3c = t1073;
    *(uint8_t*)0x7fff001feb3b = t1074;
    *(uint8_t*)0x7fff001feb3a = t1075;
    *(uint8_t*)0x7fff001feb39 = t1076;
    *(uint64_t*)0x7fff001feb38 = v22353;

    // 0x1808c37e0: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t1077;
    *(uint8_t*)0x7fff001fec7e = t1078;
    *(uint8_t*)0x7fff001fec7d = t1079;
    *(uint8_t*)0x7fff001fec7c = t1080;
    *(uint8_t*)0x7fff001fec7b = t1081;
    *(uint8_t*)0x7fff001fec7a = t1082;
    *(uint8_t*)0x7fff001fec79 = t1083;
    *(uint64_t*)0x7fff001fec78 = v22366;

    // 0x1808c37ec: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t1084;
    *(uint8_t*)0x7fff001febf6 = t1085;
    *(uint8_t*)0x7fff001febf5 = t1086;
    *(uint8_t*)0x7fff001febf4 = t1087;
    *(uint8_t*)0x7fff001febf3 = t1088;
    *(uint8_t*)0x7fff001febf2 = t1089;
    *(uint8_t*)0x7fff001febf1 = t1090;
    *(uint64_t*)0x7fff001febf0 = v22379;

    // 0x1808c37f8: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x7f;
    *(uint8_t*)0x7fff001feab2 = 0xff;
    *(uint8_t*)0x7fff001feab1 = 0xb6;
    *(uint64_t*)0x7fff001feab0 = v22392;

    // 0x1808c3804: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t1091;
    *(uint8_t*)0x7fff001fec66 = t1092;
    *(uint8_t*)0x7fff001fec65 = t1093;
    *(uint8_t*)0x7fff001fec64 = t1094;
    *(uint8_t*)0x7fff001fec63 = t1095;
    *(uint8_t*)0x7fff001fec62 = t1096;
    *(uint8_t*)0x7fff001fec61 = t1097;
    *(uint64_t*)0x7fff001fec60 = v22405;

    // 0x1808c3813: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t1098;
    *(uint8_t*)0x7fff001fec8e = t1099;
    *(uint8_t*)0x7fff001fec8d = t1100;
    *(uint8_t*)0x7fff001fec8c = t1101;
    *(uint8_t*)0x7fff001fec8b = t1102;
    *(uint8_t*)0x7fff001fec8a = t1103;
    *(uint8_t*)0x7fff001fec89 = t1104;
    *(uint64_t*)0x7fff001fec88 = v22418;

    // 0x1808c382a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1105;
    *(uint8_t*)0x7fff001fed5e = t1106;
    *(uint8_t*)0x7fff001fed5d = t1107;
    *(uint8_t*)0x7fff001fed5c = t1108;
    *(uint8_t*)0x7fff001fed5b = t1109;
    *(uint8_t*)0x7fff001fed5a = t1110;
    *(uint8_t*)0x7fff001fed59 = t1111;
    *(uint64_t*)0x7fff001fed58 = v22433;

    // 0x1808c3839: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t1112;
    *(uint8_t*)0x7fff001fed56 = t1113;
    *(uint8_t*)0x7fff001fed55 = t1114;
    *(uint8_t*)0x7fff001fed54 = t1115;
    *(uint8_t*)0x7fff001fed53 = t1116;
    *(uint8_t*)0x7fff001fed52 = t1117;
    *(uint8_t*)0x7fff001fed51 = t1118;
    *(uint64_t*)0x7fff001fed50 = v22446;

    // 0x1808c3848: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1119;
    *(uint8_t*)0x7fff001fedfe = t1120;
    *(uint8_t*)0x7fff001fedfd = t1121;
    *(uint8_t*)0x7fff001fedfc = t1122;
    *(uint8_t*)0x7fff001fedfb = t1123;
    *(uint8_t*)0x7fff001fedfa = t1124;
    *(uint8_t*)0x7fff001fedf9 = t1125;
    *(uint64_t*)0x7fff001fedf8 = v22459;

    // 0x1808c3854: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t1126;
    *(uint8_t*)0x7fff001feb8e = t1127;
    *(uint8_t*)0x7fff001feb8d = t1128;
    *(uint8_t*)0x7fff001feb8c = t1129;
    *(uint8_t*)0x7fff001feb8b = t1130;
    *(uint8_t*)0x7fff001feb8a = t1131;
    *(uint8_t*)0x7fff001feb89 = t1132;
    *(uint64_t*)0x7fff001feb88 = v22472;

    // 0x1808c3863: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t1133;
    *(uint8_t*)0x7fff001feb4e = t1134;
    *(uint8_t*)0x7fff001feb4d = t1135;
    *(uint8_t*)0x7fff001feb4c = t1136;
    *(uint8_t*)0x7fff001feb4b = t1137;
    *(uint8_t*)0x7fff001feb4a = t1138;
    *(uint8_t*)0x7fff001feb49 = t1139;
    *(uint64_t*)0x7fff001feb48 = v22485;

    // 0x1808c3872: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = t1140;
    *(uint8_t*)0x7fff001feace = t1141;
    *(uint8_t*)0x7fff001feacd = t1142;
    *(uint8_t*)0x7fff001feacc = t1143;
    *(uint8_t*)0x7fff001feacb = t1144;
    *(uint8_t*)0x7fff001feaca = t1145;
    *(uint8_t*)0x7fff001feac9 = t1146;
    *(uint64_t*)0x7fff001feac8 = v22498;

    // 0x1808c3881: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v22511;

    // 0x1808c3890: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v22524;

    // 0x1808c389f: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t1028;
    *(uint8_t*)0x7fff001feb46 = t1029;
    *(uint8_t*)0x7fff001feb45 = t1030;
    *(uint8_t*)0x7fff001feb44 = t1031;
    *(uint8_t*)0x7fff001feb43 = t1032;
    *(uint8_t*)0x7fff001feb42 = t1033;
    *(uint8_t*)0x7fff001feb41 = t1034;
    *(uint64_t*)0x7fff001feb40 = v22537;

    // 0x1808c38ae: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t1035;
    *(uint8_t*)0x7fff001fec96 = t1036;
    *(uint8_t*)0x7fff001fec95 = t1037;
    *(uint8_t*)0x7fff001fec94 = t1038;
    *(uint8_t*)0x7fff001fec93 = t1039;
    *(uint8_t*)0x7fff001fec92 = t1040;
    *(uint8_t*)0x7fff001fec91 = t1041;
    *(uint64_t*)0x7fff001fec90 = v22550;

    // 0x1808c38bd: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t1147;
    *(uint8_t*)0x7fff001fec56 = t1148;
    *(uint8_t*)0x7fff001fec55 = t1149;
    *(uint8_t*)0x7fff001fec54 = t1150;
    *(uint8_t*)0x7fff001fec53 = t1151;
    *(uint8_t*)0x7fff001fec52 = t1152;
    *(uint8_t*)0x7fff001fec51 = t1048;
    *(uint64_t*)0x7fff001fec50 = v22563;

    // 0x1808c38de: mov eax, dword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t1153;

    // 0x1808c38e1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1154;
    *(uint8_t*)0x7fff001fedee = t1155;
    *(uint8_t*)0x7fff001feded = t1156;
    *(uint8_t*)0x7fff001fedec = t1157;
    *(uint8_t*)0x7fff001fedeb = t808;
    *(uint8_t*)0x7fff001fedea = t809;
    *(uint8_t*)0x7fff001fede9 = t810;
    *(uint64_t*)0x7fff001fede8 = v22583;

    // 0x1808c3916: mov eax, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t1153;

    // 0x1808c3919: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1158;
    *(uint8_t*)0x7fff001fed66 = t1159;
    *(uint8_t*)0x7fff001fed65 = t1160;
    *(uint8_t*)0x7fff001fed64 = t1161;
    *(uint8_t*)0x7fff001fed63 = t808;
    *(uint8_t*)0x7fff001fed62 = t809;
    *(uint8_t*)0x7fff001fed61 = t810;
    *(uint64_t*)0x7fff001fed60 = v22640;

    // 0x1808c3947: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t1162;
    *(uint8_t*)0x7fff001fedae = t1163;
    *(uint8_t*)0x7fff001fedad = t1164;
    *(uint8_t*)0x7fff001fedac = t1165;
    *(uint8_t*)0x7fff001fedab = t1166;
    *(uint8_t*)0x7fff001fedaa = t1167;
    *(uint8_t*)0x7fff001feda9 = t1168;
    *(uint64_t*)0x7fff001feda8 = v22686;

    // 0x1808c3975: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t1169;
    *(uint8_t*)0x7fff001fedd6 = t1170;
    *(uint8_t*)0x7fff001fedd5 = t1171;
    *(uint8_t*)0x7fff001fedd4 = t1172;
    *(uint8_t*)0x7fff001fedd3 = t1173;
    *(uint8_t*)0x7fff001fedd2 = t1174;
    *(uint8_t*)0x7fff001fedd1 = t1175;
    *(uint64_t*)0x7fff001fedd0 = v22738;

    // 0x1808c39a0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t1176;
    *(uint8_t*)0x7fff001fece6 = t1177;
    *(uint8_t*)0x7fff001fece5 = t1178;
    *(uint8_t*)0x7fff001fece4 = t1179;
    *(uint8_t*)0x7fff001fece3 = t1180;
    *(uint8_t*)0x7fff001fece2 = t1181;
    *(uint8_t*)0x7fff001fece1 = t1182;
    *(uint64_t*)0x7fff001fece0 = v22790;

    // 0x1808c39ce: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t1183;
    *(uint8_t*)0x7fff001fedf6 = t1184;
    *(uint8_t*)0x7fff001fedf5 = t1185;
    *(uint8_t*)0x7fff001fedf4 = t1186;
    *(uint8_t*)0x7fff001fedf3 = t1187;
    *(uint8_t*)0x7fff001fedf2 = t1188;
    *(uint8_t*)0x7fff001fedf1 = t1189;
    *(uint64_t*)0x7fff001fedf0 = v22842;

    // 0x1808c39ec: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1190;
    *(uint8_t*)0x7fff001fed9e = t1191;
    *(uint8_t*)0x7fff001fed9d = t1192;
    *(uint8_t*)0x7fff001fed9c = t1193;
    *(uint8_t*)0x7fff001fed9b = t1194;
    *(uint8_t*)0x7fff001fed9a = t1195;
    *(uint8_t*)0x7fff001fed99 = t1196;
    *(uint64_t*)0x7fff001fed98 = v22872;

    // 0x1808c39f7: mov qword ptr [rbp - 0x238], r9
    *(uint8_t*)0x7fff001febff = 0x7f;
    *(uint8_t*)0x7fff001febfe = 0x18;
    *(uint8_t*)0x7fff001febfd = 0xc5;
    *(uint8_t*)0x7fff001febfc = 0x32;
    *(uint8_t*)0x7fff001febfb = 0x3e;
    *(uint8_t*)0x7fff001febfa = 0x8a;
    *(uint8_t*)0x7fff001febf9 = 0x58;
    *(uint64_t*)0x7fff001febf8 = v22891;

    // 0x1808c3a0b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x3f;
    *(uint8_t*)0x7fff001fecd6 = 0x40;
    *(uint8_t*)0x7fff001fecd5 = 0xfd;
    *(uint8_t*)0x7fff001fecd4 = 0x90;
    *(uint8_t*)0x7fff001fecd3 = 0xfe;
    *(uint8_t*)0x7fff001fecd2 = 0xf7;
    *(uint8_t*)0x7fff001fecd1 = 0x6c;
    *(uint64_t*)0x7fff001fecd0 = v22908;

    // 0x1808c3a15: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x3f;
    *(uint8_t*)0x7fff001fecce = 0x41;
    *(uint8_t*)0x7fff001feccd = 0x5d;
    *(uint8_t*)0x7fff001feccc = 0x90;
    *(uint8_t*)0x7fff001feccb = 0xfe;
    *(uint8_t*)0x7fff001fecca = 0xf7;
    *(uint8_t*)0x7fff001fecc9 = 0x70;
    *(uint64_t*)0x7fff001fecc8 = v22927;

    // 0x1808c3a2c: mov qword ptr [rbp - 0x1f0], r15
    *(uint8_t*)0x7fff001fec47 = t1197;
    *(uint8_t*)0x7fff001fec46 = t1198;
    *(uint8_t*)0x7fff001fec45 = t1199;
    *(uint8_t*)0x7fff001fec44 = t1200;
    *(uint8_t*)0x7fff001fec43 = t1201;
    *(uint8_t*)0x7fff001fec42 = t1202;
    *(uint8_t*)0x7fff001fec41 = t1203;
    *(uint64_t*)0x7fff001fec40 = v21746;

    // 0x1808c3a33: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = t1204;
    *(uint8_t*)0x7fff001feba6 = t1205;
    *(uint8_t*)0x7fff001feba5 = t1206;
    *(uint8_t*)0x7fff001feba4 = t1207;
    *(uint8_t*)0x7fff001feba3 = t1208;
    *(uint8_t*)0x7fff001feba2 = t1209;
    *(uint8_t*)0x7fff001feba1 = t1210;
    *(uint64_t*)0x7fff001feba0 = v22948;

    // 0x1808c3a47: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t1211;
    *(uint8_t*)0x7fff001febb6 = t1212;
    *(uint8_t*)0x7fff001febb5 = t1213;
    *(uint8_t*)0x7fff001febb4 = t1214;
    *(uint8_t*)0x7fff001febb3 = t1215;
    *(uint8_t*)0x7fff001febb2 = t1216;
    *(uint8_t*)0x7fff001febb1 = t1217;
    *(uint64_t*)0x7fff001febb0 = v22981;

    // 0x1808c3a51: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = t1218;
    *(uint8_t*)0x7fff001febae = t1219;
    *(uint8_t*)0x7fff001febad = t1220;
    *(uint8_t*)0x7fff001febac = t1221;
    *(uint8_t*)0x7fff001febab = t1222;
    *(uint8_t*)0x7fff001febaa = t1223;
    *(uint8_t*)0x7fff001feba9 = t1224;
    *(uint64_t*)0x7fff001feba8 = v23000;

    // 0x1808c3a65: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t1225;
    *(uint8_t*)0x7fff001fec4e = t1226;
    *(uint8_t*)0x7fff001fec4d = t1227;
    *(uint8_t*)0x7fff001fec4c = t1228;
    *(uint8_t*)0x7fff001fec4b = t1229;
    *(uint8_t*)0x7fff001fec4a = t1230;
    *(uint8_t*)0x7fff001fec49 = t1231;
    *(uint64_t*)0x7fff001fec48 = v23031;

    // 0x1808c3a72: mov eax, r10d
    *(bytes<0>*)<sym> = t1232;

    // 0x1808c3a75: and eax, r11d
    *(bytes<0>*)<sym> = t1233;

    // 0x1808c3a78: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t1234;
    *(uint8_t*)0x7fff001fed6a = t1235;
    *(uint8_t*)0x7fff001fed69 = t1236;
    *(uint32_t*)0x7fff001fed68 = v23051;

    // 0x1808c3a7e: lea eax, [r13 + 8]
    *(bytes<0>*)<sym> = t1237;

    // 0x1808c3a82: and eax, r11d
    *(bytes<0>*)<sym> = t1238;

    // 0x1808c3a8c: mov ecx, edx
    *(bytes<0>*)<sym> = t1239;

    // 0x1808c3a91: and ecx, r11d
    *(bytes<0>*)<sym> = t1240;

    // 0x1808c3a9a: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t1241;
    *(uint8_t*)0x7fff001fecf2 = t1242;
    *(uint8_t*)0x7fff001fecf1 = t1243;
    *(uint32_t*)0x7fff001fecf0 = v23091;

    // 0x1808c3aa2: cmp eax, 8
    *(bytes<0>*)<sym> = t1244;

    // 0x1808c3aa8: add edx, ecx
    *(bytes<0>*)<sym> = t1245;

    // 0x1808c3aad: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t1246;
    *(uint8_t*)0x7fff001fedb6 = t1247;
    *(uint8_t*)0x7fff001fedb5 = t1248;
    *(uint8_t*)0x7fff001fedb4 = t1249;
    *(uint8_t*)0x7fff001fedb3 = t1250;
    *(uint8_t*)0x7fff001fedb2 = t1251;
    *(uint8_t*)0x7fff001fedb1 = t1252;
    *(uint64_t*)0x7fff001fedb0 = v23089;

    // 0x1808c3abe: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t1253;
    *(uint8_t*)0x7fff001fedbe = t1254;
    *(uint8_t*)0x7fff001fedbd = t1255;
    *(uint8_t*)0x7fff001fedbc = t1256;
    *(uint8_t*)0x7fff001fedbb = t1257;
    *(uint8_t*)0x7fff001fedba = t1258;
    *(uint8_t*)0x7fff001fedb9 = t1259;
    *(uint64_t*)0x7fff001fedb8 = v23021;

    // 0x1808c3ac6: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t1260;

    // 0x1808c3ad4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t1261;
    *(uint8_t*)0x7fff001fed96 = t1262;
    *(uint8_t*)0x7fff001fed95 = t1263;
    *(uint8_t*)0x7fff001fed94 = t1264;
    *(uint8_t*)0x7fff001fed93 = t1265;
    *(uint8_t*)0x7fff001fed92 = t1266;
    *(uint8_t*)0x7fff001fed91 = t1267;
    *(uint64_t*)0x7fff001fed90 = v23176;

    // 0x1808c3adb: movzx eax, cl
    *(bytes<0>*)<sym> = t1268;
    *(bytes<0>*)<sym> = t1269;

    // 0x1808c3af2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t1270;
    *(uint8_t*)0x7fff001fedde = t1271;
    *(uint8_t*)0x7fff001feddd = t1272;
    *(uint8_t*)0x7fff001feddc = t1273;
    *(uint8_t*)0x7fff001feddb = t1274;
    *(uint8_t*)0x7fff001fedda = t1275;
    *(uint8_t*)0x7fff001fedd9 = t1276;
    *(uint64_t*)0x7fff001fedd8 = v23238;

    // 0x1808c3b03: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1277;
    *(uint8_t*)0x7fff001fee16 = t1278;
    *(uint8_t*)0x7fff001fee15 = t1279;
    *(uint8_t*)0x7fff001fee14 = t1280;
    *(uint8_t*)0x7fff001fee13 = t1281;
    *(uint8_t*)0x7fff001fee12 = t1282;
    *(uint8_t*)0x7fff001fee11 = t1283;
    *(uint64_t*)0x7fff001fee10 = v23268;

    // 0x1808c3b0a: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21776;

    // 0x1808c3b0e: mov eax, r9d
    *(bytes<0>*)<sym> = t1284;

    // 0x1808c3b11: xor eax, 0x95e527de
    *(bytes<0>*)<sym> = t1285;

    // 0x1808c3b16: add eax, 0xab3e261d
    *(bytes<0>*)<sym> = t1286;

    // 0x1808c3b1b: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t1287;
    *(uint8_t*)0x7fff001fed12 = t1288;
    *(uint8_t*)0x7fff001fed11 = t1289;
    *(uint8_t*)0x7fff001fed10 = t1290;
    *(uint32_t*)0x7fff001fed10 = v23307;

    // 0x1808c3b21: lea eax, [r10 + 0xc]
    *(bytes<0>*)<sym> = t1291;

    // 0x1808c3b25: and eax, r8d
    *(bytes<0>*)<sym> = t1292;

    // 0x1808c3b2a: cmp eax, 0xc
    *(bytes<0>*)<sym> = t1293;

    // 0x1808c3b30: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t1294;

    // 0x1808c3b3e: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t1295;

    // 0x1808c3b4c: movzx eax, cl
    *(bytes<0>*)<sym> = t1296;
    *(bytes<0>*)<sym> = t1297;

    // 0x1808c3b5c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t1298;
    *(uint8_t*)0x7fff001fecee = t1299;
    *(uint8_t*)0x7fff001feced = t1300;
    *(uint8_t*)0x7fff001fecec = t1301;
    *(uint8_t*)0x7fff001feceb = t1302;
    *(uint8_t*)0x7fff001fecea = t1303;
    *(uint8_t*)0x7fff001fece9 = t1304;
    *(uint64_t*)0x7fff001fece8 = v23412;

    // 0x1808c3b71: and r9d, edi
    *(bytes<0>*)<sym> = t1305;

    // 0x1808c3b74: lea ebx, [rax + rdi]
    *(bytes<0>*)<sym> = t1306;

    // 0x1808c3b7d: mov dword ptr [rbp - 0x278], ebx
    *(uint8_t*)0x7fff001febbb = t1307;
    *(uint8_t*)0x7fff001febba = t1308;
    *(uint8_t*)0x7fff001febb9 = t1309;
    *(uint32_t*)0x7fff001febb8 = v23446;

    // 0x1808c3b85: sub edi, r9d
    *(bytes<0>*)<sym> = t1310;

    // 0x1808c3b88: sub edi, r9d
    *(bytes<0>*)<sym> = t1311;

    // 0x1808c3b92: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t1312;
    *(uint8_t*)0x7fff001fed0e = t1313;
    *(uint8_t*)0x7fff001fed0d = t1314;
    *(uint8_t*)0x7fff001fed0c = t1315;
    *(uint8_t*)0x7fff001fed0b = t1316;
    *(uint8_t*)0x7fff001fed0a = t1317;
    *(uint8_t*)0x7fff001fed09 = t1318;
    *(uint64_t*)0x7fff001fed08 = v23488;

    // 0x1808c3ba1: and esi, eax
    *(bytes<0>*)<sym> = t1319;

    // 0x1808c3ba3: and ebx, eax
    *(bytes<0>*)<sym> = t1320;

    // 0x1808c3ba8: and r11d, eax
    *(bytes<0>*)<sym> = t1321;

    // 0x1808c3bb7: and ecx, eax
    *(bytes<0>*)<sym> = t1322;

    // 0x1808c3bb9: add ecx, ecx
    *(bytes<0>*)<sym> = t1323;

    // 0x1808c3bbb: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t1324;

    // 0x1808c3bbf: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = t1325;
    *(uint8_t*)0x7fff001febce = t1326;
    *(uint8_t*)0x7fff001febcd = t1327;
    *(uint8_t*)0x7fff001febcc = t1328;
    *(uint8_t*)0x7fff001febcb = t1329;
    *(uint8_t*)0x7fff001febca = t1330;
    *(uint8_t*)0x7fff001febc9 = t1331;
    *(uint64_t*)0x7fff001febc8 = v23472;

    // 0x1808c3bc6: and r13d, edx
    *(bytes<0>*)<sym> = t1332;

    // 0x1808c3bc9: neg ecx
    *(bytes<0>*)<sym> = t1333;

    // 0x1808c3bcb: lea r15d, [rdi + rcx]
    *(bytes<0>*)<sym> = t1334;

    // 0x1808c3bcf: add r15d, 0x2231
    *(bytes<0>*)<sym> = t1335;

    // 0x1808c3bd6: and r15d, edx
    *(bytes<0>*)<sym> = t1336;

    // 0x1808c3bdf: shr edi, 0xf
    *(bytes<0>*)<sym> = t1337;

    // 0x1808c3be5: and r8d, edx
    *(bytes<0>*)<sym> = t1338;

    // 0x1808c3be8: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = t1339;
    *(uint8_t*)0x7fff001fee2e = t1340;
    *(uint8_t*)0x7fff001fee2d = t1341;
    *(uint8_t*)0x7fff001fee2c = t1342;
    *(uint32_t*)0x7fff001fee2c = v23621;

    // 0x1808c3bef: shr r8d, 0xf
    *(bytes<0>*)<sym> = t1343;

    // 0x1808c3bf3: add edi, r8d
    *(bytes<0>*)<sym> = t1344;

    // 0x1808c3bf6: shr r9d, 0xe
    *(bytes<0>*)<sym> = t1345;

    // 0x1808c3bfd: cmp si, bx
    *(bytes<0>*)<sym> = t1346;

    // 0x1808c3c06: cmp r11w, bx
    *(bytes<0>*)<sym> = t1347;

    // 0x1808c3c0e: add edi, r10d
    *(bytes<0>*)<sym> = t1348;

    // 0x1808c3c14: and r14d, edx
    *(bytes<0>*)<sym> = t1349;

    // 0x1808c3c17: sub edi, r9d
    *(bytes<0>*)<sym> = t1350;

    // 0x1808c3c1a: sub edi, esi
    *(bytes<0>*)<sym> = t1351;

    // 0x1808c3c1e: and ebx, edx
    *(bytes<0>*)<sym> = t1352;

    // 0x1808c3c20: mov dword ptr [rbp - 0x30], ebx
    *(uint8_t*)0x7fff001fee03 = t1353;
    *(uint8_t*)0x7fff001fee02 = t1354;
    *(uint8_t*)0x7fff001fee01 = t1355;
    *(uint32_t*)0x7fff001fee00 = v23736;

    // 0x1808c3c23: mov qword ptr [rbp - 0x360], r12
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x7f;
    *(uint8_t*)0x7fff001fead4 = 0xff;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x1f;
    *(uint8_t*)0x7fff001fead1 = 0xee;
    *(uint64_t*)0x7fff001fead0 = v20869;

    // 0x1808c3c2d: cmp r13d, eax
    *(bytes<0>*)<sym> = t1356;

    // 0x1808c3c34: lea edx, [rdi + r12]
    *(bytes<0>*)<sym> = t1357;

    // 0x1808c3c38: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t1358;
    *(uint8_t*)0x7fff001fede6 = t1359;
    *(uint8_t*)0x7fff001fede5 = t1360;
    *(uint8_t*)0x7fff001fede4 = t1361;
    *(uint8_t*)0x7fff001fede3 = t1362;
    *(uint8_t*)0x7fff001fede2 = t1363;
    *(uint8_t*)0x7fff001fede1 = t1364;
    *(uint64_t*)0x7fff001fede0 = v23780;

    // 0x1808c3c3c: add edi, edi
    *(bytes<0>*)<sym> = t1365;

    // 0x1808c3c3e: and edi, 0x198a
    *(bytes<0>*)<sym> = t1366;

    // 0x1808c3c46: cmp r15w, r13w
    *(bytes<0>*)<sym> = t1367;

    // 0x1808c3c52: add eax, edx
    *(bytes<0>*)<sym> = t1368;

    // 0x1808c3c57: sub eax, ebx
    *(bytes<0>*)<sym> = t1369;

    // 0x1808c3c59: sub eax, edi
    *(bytes<0>*)<sym> = t1370;

    // 0x1808c3c5e: shl eax, 0xf
    *(bytes<0>*)<sym> = t1371;

    // 0x1808c3c61: or eax, r15d
    *(bytes<0>*)<sym> = t1372;

    // 0x1808c3c64: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t1373;
    *(uint8_t*)0x7fff001fed8a = t1374;
    *(uint8_t*)0x7fff001fed89 = t1375;
    *(uint32_t*)0x7fff001fed88 = v23868;

    // 0x1808c3c6f: and r13d, eax
    *(bytes<0>*)<sym> = t1376;

    // 0x1808c3c72: and r11d, eax
    *(bytes<0>*)<sym> = t1377;

    // 0x1808c3c77: shr eax, 0x1e
    *(bytes<0>*)<sym> = t1378;

    // 0x1808c3c7a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1379;
    *(uint8_t*)0x7fff001fed86 = t1380;
    *(uint8_t*)0x7fff001fed85 = t1381;
    *(uint8_t*)0x7fff001fed84 = t1382;
    *(uint8_t*)0x7fff001fed83 = t1383;
    *(uint8_t*)0x7fff001fed82 = t1384;
    *(uint8_t*)0x7fff001fed81 = t1385;
    *(uint64_t*)0x7fff001fed80 = v23904;

    // 0x1808c3c88: shr r15d, 0x1e
    *(bytes<0>*)<sym> = t1386;

    // 0x1808c3c8c: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t1387;
    *(uint8_t*)0x7fff001fed7e = t1388;
    *(uint8_t*)0x7fff001fed7d = t1389;
    *(uint8_t*)0x7fff001fed7c = t1390;
    *(uint8_t*)0x7fff001fed7b = t1391;
    *(uint8_t*)0x7fff001fed7a = t1392;
    *(uint8_t*)0x7fff001fed79 = t1393;
    *(uint64_t*)0x7fff001fed78 = v23927;

    // 0x1808c3c95: shr edx, 0x1d
    *(bytes<0>*)<sym> = t1394;

    // 0x1808c3c98: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = t1395;
    *(uint8_t*)0x7fff001fec6a = t1396;
    *(uint8_t*)0x7fff001fec69 = t1397;
    *(uint32_t*)0x7fff001fec68 = v23947;

    // 0x1808c3ca0: shr eax, 0x1d
    *(bytes<0>*)<sym> = t1398;

    // 0x1808c3ca3: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = t1399;
    *(uint8_t*)0x7fff001fed76 = t1400;
    *(uint8_t*)0x7fff001fed75 = t1401;
    *(uint8_t*)0x7fff001fed74 = t1402;
    *(uint32_t*)0x7fff001fed74 = v23964;

    // 0x1808c3ca9: and eax, edx
    *(bytes<0>*)<sym> = t1403;

    // 0x1808c3cad: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t1404;
    *(uint8_t*)0x7fff001fee1e = t1405;
    *(uint8_t*)0x7fff001fee1d = t1406;
    *(uint8_t*)0x7fff001fee1c = t1407;
    *(uint32_t*)0x7fff001fee1c = v23979;

    // 0x1808c3cb0: cmp word ptr [rbp - 4], r14w
    *(bytes<0>*)<sym> = t1408;

    // 0x1808c3cb8: add r8d, r10d
    *(bytes<0>*)<sym> = t1409;

    // 0x1808c3cbb: test r8d, 0x7fff
    *(bytes<0>*)<sym> = t1410;

    // 0x1808c3ccc: test dword ptr [rbp - 0x50], 0x7fff
    *(bytes<0>*)<sym> = t1411;

    // 0x1808c3cdf: cmp r13d, eax
    *(bytes<0>*)<sym> = t1412;

    // 0x1808c3ce9: cmp word ptr [rbp - 0x30], r14w
    *(bytes<0>*)<sym> = t1413;

    // 0x1808c3cf1: add r9d, esi
    *(bytes<0>*)<sym> = t1414;

    // 0x1808c3cf4: neg r9d
    *(bytes<0>*)<sym> = t1415;

    // 0x1808c3cf7: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t1416;

    // 0x1808c3d07: cmp r11w, r13w
    *(bytes<0>*)<sym> = t1417;

    // 0x1808c3d0e: mov edx, ebx
    *(bytes<0>*)<sym> = t1418;

    // 0x1808c3d24: mov edi, dword ptr [rdx + rdi]
    *(bytes<0>*)<sym> = t1153;

    // 0x1808c3d35: mov edx, dword ptr [rdx + r9]
    *(bytes<0>*)<sym> = t1153;

    // 0x1808c3d39: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1419;
    *(uint8_t*)0x7fff001fee06 = t1420;
    *(uint8_t*)0x7fff001fee05 = t1421;
    *(uint8_t*)0x7fff001fee04 = t1422;
    *(uint8_t*)0x7fff001fee03 = t808;
    *(uint8_t*)0x7fff001fee02 = t809;
    *(uint8_t*)0x7fff001fee01 = t810;
    *(uint64_t*)0x7fff001fee00 = v24156;

    // 0x1808c3d51: add eax, r15d
    *(bytes<0>*)<sym> = t1423;

    // 0x1808c3d5d: movzx eax, al
    *(bytes<0>*)<sym> = t1424;
    *(bytes<0>*)<sym> = t1425;

    // 0x1808c3d60: shl eax, 0x1e
    *(bytes<0>*)<sym> = t1426;

    // 0x1808c3d6e: and ecx, edx
    *(bytes<0>*)<sym> = t1427;

    // 0x1808c3d70: or ecx, eax
    *(bytes<0>*)<sym> = t1428;

    // 0x1808c3d72: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t1429;
    *(uint8_t*)0x7fff001fed8a = t1430;
    *(uint8_t*)0x7fff001fed89 = t1431;
    *(uint32_t*)0x7fff001fed88 = v24260;

    // 0x1808c3d7c: lea eax, [r8 + 0x10]
    *(bytes<0>*)<sym> = t1432;

    // 0x1808c3d80: and eax, edx
    *(bytes<0>*)<sym> = t1433;

    // 0x1808c3d84: cmp eax, 0x10
    *(bytes<0>*)<sym> = t1434;

    // 0x1808c3d8e: add edx, ecx
    *(bytes<0>*)<sym> = t1435;

    // 0x1808c3d9a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t1436;

    // 0x1808c3dab: movzx eax, cl
    *(bytes<0>*)<sym> = t1437;
    *(bytes<0>*)<sym> = t1438;
```
