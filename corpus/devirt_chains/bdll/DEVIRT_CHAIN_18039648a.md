# Devirtualized pseudocode — chain bdll_18039648a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039648a` |
| seed | `0x9662642b422fcb83` |
| insns_emulated | `1234` |
| expected_insns | `1173` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a15d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1077 |
| raw mem_writes | 1458 |
| stmts after lifting | 2535 |
| constant-only writes before fold | 1412 |
| constant-only writes after fold  | 1412 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2801 ^ v2799)
    t2 = (v2803 * v2799)
    t3 = (v2814 >> 0x3c)
    t4 = (v2823 >> 0x20)
    t5 = (v2825 >> (zext<64>(extract<7:0>(v2816)) & 0x3f))
    t6 = (v2832 ^ v2810)
    t7 = (v2841 * v2799)
    t8 = (v2854 ^ v2852)
    t9 = (v2856 * v2852)
   t10 = (v2867 >> 0x3c)
   t11 = (v2876 >> 0x20)
   t12 = (v2878 >> (zext<64>(extract<7:0>(v2869)) & 0x3f))
   t13 = (v2885 ^ v2863)
   t14 = (v2892 * v2852)
   t15 = (v2899 ^ v2848)
   t16 = (v2910 + v2903)
   t17 = (v2922 ^ v2920)
   t18 = (v2924 * v2920)
   t19 = (v2935 >> 0x3c)
   t20 = (v2944 >> 0x20)
   t21 = (v2946 >> (zext<64>(extract<7:0>(v2937)) & 0x3f))
   t22 = (v2953 ^ v2931)
   t23 = (v2960 * v2920)
   t24 = (v2967 ^ v2848)
   t25 = (v2982 ^ v2980)
   t26 = (v2984 * v2980)
   t27 = (v2995 >> 0x3c)
   t28 = (v3004 >> 0x20)
   t29 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t30 = (v2978 ^ v2971)
   t31 = (v3013 ^ v2991)
   t32 = (v3027 * v2980)
   t33 = (v3034 ^ v2848)
   t34 = (v3045 ^ v3038)
   t35 = (v3047 | v3020)
   t36 = concat(0x0, ((v3066 == 1) ? 0x1 : 0x0))
   t37 = (v2795 ^ v3070)
   t38 = (v3072 * v3070)
   t39 = (v3083 >> 0x3c)
   t40 = (v3092 >> 0x20)
   t41 = (v3094 >> (zext<64>(extract<7:0>(v3085)) & 0x3f))
   t42 = (v3101 ^ v3079)
   t43 = (v3108 * v3070)
   t44 = (v3115 ^ v2848)
   t45 = concat(0x0, ((v3141 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3145)
   t47 = (v3146 * v2912)
   t48 = (v3183 - v3153)
   t49 = (v3539 - v3153)
   t50 = (v3556 - v3233)
   t51 = (v3572 + v3564)
   t52 = (v3153 + v3431)
   t53 = (v3586 + v3233)
   t54 = (v3602 + v3594)
   t55 = (v3433 - v3435)
   t56 = (v3646 + v3435)
   t57 = (v3612 + v2234)
   t58 = (v3718 + v3708)
   t59 = (v3936 ^ v3650)
   t60 = (v5055 ^ v5051)
   t61 = (v5057 * v5051)
   t62 = (v5068 >> 0x3c)
   t63 = (v5077 >> 0x20)
   t64 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t65 = (v5095 ^ v5093)
   t66 = (v5099 * v5093)
   t67 = (v5110 >> 0x3c)
   t68 = (v5119 >> 0x20)
   t69 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t70 = (v5086 ^ v5064)
   t71 = (v5135 * v5051)
   t72 = (v5128 ^ v5106)
   t73 = (v5146 * v5093)
   t74 = (v5142 ^ v5153)
   t75 = (v5164 ^ v5157)
   t76 = (v5177 ^ v5173)
   t77 = (v5179 * v5173)
   t78 = (v5190 >> 0x3c)
   t79 = (v5199 >> 0x20)
   t80 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t81 = (v5208 ^ v5186)
   t82 = (v5215 * v5173)
   t83 = (v5222 ^ v5153)
   t84 = (v5233 ^ v5226)
   t85 = (v5235 | v5166)
   t86 = concat(extract<63:8>(v5278), ((v5283 == 1) ? 0x1 : 0x0))
   t87 = (v5289 ^ v5287)
   t88 = (v5291 * v5287)
   t89 = (v5302 >> 0x3c)
   t90 = (v5311 >> 0x20)
   t91 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t92 = (v5320 ^ v5298)
   t93 = (v5327 * v5287)
   t94 = concat(extract<63:8>(v5278), 0x0)
   t95 = (v5334 ^ v5153)
   t96 = concat(0x0, ((v5360 == 1) ? 0x1 : 0x0))
   t97 = (v5390 ^ v5388)
   t98 = (v5392 * v5388)
   t99 = (v5403 >> 0x3c)
  t100 = (v5412 >> 0x20)
  t101 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
  t102 = (v5421 ^ v5399)
  t103 = (v5428 * v5388)
  t104 = (v5435 ^ v5153)
  t105 = (v5446 - v5043)
  t106 = (v5464 + v5456)
  t107 = (v5043 + v5894)
  t108 = (v5928 + v5920)
  t109 = (v6013 - v5894)
  t110 = (v6020 - v6028)
  t111 = (v6038 + v6030)
  t112 = (v6075 - v6061)
  t113 = (v6085 + v6077)
  t114 = (v6067 + v5439)
  t115 = (v6095 - v6061)
  t116 = (v6125 + v6117)
  t117 = (v6227 - v6229)
  t118 = (v6262 - v6264)
  t119 = (v6299 - v6306)
  t120 = (v6316 + v6308)
  t121 = (v6420 - v6446)
  t122 = (v6448 + v6439)
  t123 = (v6464 + v6456)
  t124 = (v6497 - v6499)
  t125 = -(v6515)
  t126 = (v6527 + v6519)
  t127 = (v6539 - v6515)
  t128 = (v6550 - v6546)
  t129 = (v6566 + v6558)
  t130 = (v6546 + v6515)
  t131 = (v6612 + v6604)
  t132 = -(v6596)
  t133 = (v6655 + v6499)
  t134 = (v6657 + v6061)
  t135 = (v6681 + v6673)
  t136 = (v6499 + v6724)
  t137 = (v6734 + v6726)
  t138 = (v6889 + v5942)
  t139 = (v6905 + v6919)
  t140 = zext<?>(v6945)
  t141 = zext<?>(v7006)
  t142 = zext<?>(v7127)
  t143 = zext<?>(v7158)
  t144 = zext<?>(v7249)
  t145 = zext<?>(v7340)
  t146 = zext<?>(v7371)
  t147 = zext<?>(v7402)
  t148 = zext<?>(v7463)
  t149 = zext<?>(v7494)
  t150 = zext<?>(v7615)
  t151 = zext<?>(v7706)
  t152 = (v6925 + v6919)
  t153 = (v7729 & 0xfffffffffffffff0)
  t154 = (v7740 - 0x8)
  t155 = (v7759 + v7757)
  t156 = (v7780 + v7757)
  t157 = (v7761 + 0x17fffb669)
  t158 = (v7809 + v7801)
  t159 = (v7747 - 0x8)
  t160 = (v7839 ^ v7837)
  t161 = (v7841 * v7837)
  t162 = (v7852 >> 0x3c)
  t163 = (v7861 >> 0x20)
  t164 = (v7863 >> (zext<64>(extract<7:0>(v7854)) & 0x3f))
  t165 = (v7870 ^ v7848)
  t166 = (v7879 * v7837)
  t167 = (v7892 ^ v7890)
  t168 = (v7894 * v7890)
  t169 = (v7905 >> 0x3c)
  t170 = (v7914 >> 0x20)
  t171 = (v7916 >> (zext<64>(extract<7:0>(v7907)) & 0x3f))
  t172 = (v7923 ^ v7901)
  t173 = (v7930 * v7890)
  t174 = (v7937 ^ v7886)
  t175 = (v7948 + v7941)
  t176 = (v7960 ^ v7958)
  t177 = (v7962 * v7958)
  t178 = (v7973 >> 0x3c)
  t179 = (v7982 >> 0x20)
  t180 = (v7984 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
  t181 = (v7991 ^ v7969)
  t182 = (v7998 * v7958)
  t183 = (v8005 ^ v7886)
  t184 = (v8020 ^ v8018)
  t185 = (v8022 * v8018)
  t186 = (v8033 >> 0x3c)
  t187 = (v8042 >> 0x20)
  t188 = (v8044 >> (zext<64>(extract<7:0>(v8035)) & 0x3f))
  t189 = (v8016 ^ v8009)
  t190 = (v8051 ^ v8029)
  t191 = (v8065 * v8018)
  t192 = (v8072 ^ v7886)
  t193 = (v8083 ^ v8076)
  t194 = (v8085 | v8058)
  t195 = concat(0x0, ((v8104 == 1) ? 0x1 : 0x0))
  t196 = (v7833 ^ v8108)
  t197 = (v8110 * v8108)
  t198 = (v8121 >> 0x3c)
  t199 = (v8130 >> 0x20)
  t200 = (v8132 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
  t201 = (v8139 ^ v8117)
  t202 = (v8146 * v8108)
  t203 = (v8153 ^ v7886)
  t204 = concat(0x0, ((v8179 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8183)
  t206 = (v8184 * v7950)
  t207 = concat(0x0, (((~(v8206) & ~(v8210)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8214)
  t209 = (v8222 - v8191)
  t210 = (v8264 * v8215)
  t211 = (v8578 - v8191)
  t212 = (v8595 - v8272)
  t213 = (v8611 + v8603)
  t214 = (v8191 + v8470)
  t215 = (v8625 + v8272)
  t216 = (v8641 + v8633)
  t217 = (v8472 - v8474)
  t218 = (v8670 * v8678)
  t219 = (v8685 + v8474)
  t220 = (v8712 + v8470)
  t221 = (v8741 * v8678)
  t222 = (v8651 + 0x17fffb669)
  t223 = (v8755 + v8743)
  t224 = (v8757 + v8747)
  t225 = (v7821 + 0x8)
  t226 = (v8777 - 0x8)
  t227 = (v8779 + 0x8)
  t228 = (0x1c0 + v8854)
  t229 = (v8855 + 0x8)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2247)
  t287 = extract<55:48>(v2247)
  t288 = extract<47:40>(v2247)
  t289 = extract<39:32>(v2247)
  t290 = extract<31:24>(v2247)
  t291 = extract<23:16>(v2247)
  t292 = extract<15:8>(v2247)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = (v3119 - v3126)
  t315 = (extract<31:0>(v3143) & extract<31:0>(v3068))
  t316 = extract<63:56>(v3612)
  t317 = extract<55:48>(v3612)
  t318 = extract<47:40>(v3612)
  t319 = extract<39:32>(v3612)
  t320 = extract<31:24>(v3612)
  t321 = extract<23:16>(v3612)
  t322 = extract<15:8>(v3612)
  t323 = extract<63:56>(v3650)
  t324 = extract<55:48>(v3650)
  t325 = extract<47:40>(v3650)
  t326 = extract<39:32>(v3650)
  t327 = extract<31:24>(v3650)
  t328 = extract<23:16>(v3650)
  t329 = extract<15:8>(v3650)
  t330 = extract<63:56>(v3734)
  t331 = extract<55:48>(v3734)
  t332 = extract<47:40>(v3734)
  t333 = extract<39:32>(v3734)
  t334 = extract<31:24>(v3734)
  t335 = extract<23:16>(v3734)
  t336 = extract<15:8>(v3734)
  t337 = extract<63:56>(v3761)
  t338 = extract<55:48>(v3761)
  t339 = extract<47:40>(v3761)
  t340 = extract<39:32>(v3761)
  t341 = extract<31:24>(v3761)
  t342 = extract<23:16>(v3761)
  t343 = extract<15:8>(v3761)
  t344 = extract<63:56>(v3774)
  t345 = extract<55:48>(v3774)
  t346 = extract<47:40>(v3774)
  t347 = extract<39:32>(v3774)
  t348 = extract<31:24>(v3774)
  t349 = extract<23:16>(v3774)
  t350 = extract<15:8>(v3774)
  t351 = extract<63:56>(v3944)
  t352 = extract<55:48>(v3944)
  t353 = extract<47:40>(v3944)
  t354 = extract<39:32>(v3944)
  t355 = extract<31:24>(v3944)
  t356 = extract<23:16>(v3944)
  t357 = extract<15:8>(v3944)
  t358 = extract<63:56>(v3957)
  t359 = extract<55:48>(v3957)
  t360 = extract<47:40>(v3957)
  t361 = extract<39:32>(v3957)
  t362 = extract<31:24>(v3957)
  t363 = extract<23:16>(v3957)
  t364 = extract<15:8>(v3957)
  t365 = extract<63:56>(v3988)
  t366 = extract<55:48>(v3988)
  t367 = extract<47:40>(v3988)
  t368 = extract<39:32>(v3988)
  t369 = extract<31:24>(v3988)
  t370 = extract<23:16>(v3988)
  t371 = extract<15:8>(v3988)
  t372 = extract<63:56>(v4001)
  t373 = extract<55:48>(v4001)
  t374 = extract<47:40>(v4001)
  t375 = extract<39:32>(v4001)
  t376 = extract<31:24>(v4001)
  t377 = extract<23:16>(v4001)
  t378 = extract<15:8>(v4001)
  t379 = extract<63:56>(v4014)
  t380 = extract<55:48>(v4014)
  t381 = extract<47:40>(v4014)
  t382 = extract<39:32>(v4014)
  t383 = extract<31:24>(v4014)
  t384 = extract<23:16>(v4014)
  t385 = extract<15:8>(v4014)
  t386 = (v5345 - v5352)
  t387 = extract<63:56>(v5942)
  t388 = extract<55:48>(v5942)
  t389 = extract<47:40>(v5942)
  t390 = extract<39:32>(v5942)
  t391 = extract<31:24>(v5942)
  t392 = extract<23:16>(v5942)
  t393 = extract<15:8>(v5942)
  t394 = extract<63:56>(v5972)
  t395 = extract<55:48>(v5972)
  t396 = extract<47:40>(v5972)
  t397 = extract<39:32>(v5972)
  t398 = extract<31:24>(v5972)
  t399 = extract<23:16>(v5972)
  t400 = extract<15:8>(v5972)
  t401 = extract<63:56>(v6203)
  t402 = extract<55:48>(v6203)
  t403 = extract<47:40>(v6203)
  t404 = extract<39:32>(v6203)
  t405 = extract<31:24>(v6203)
  t406 = extract<23:16>(v6203)
  t407 = extract<15:8>(v6203)
  t408 = extract<63:56>(v6243)
  t409 = extract<55:48>(v6243)
  t410 = extract<47:40>(v6243)
  t411 = extract<39:32>(v6243)
  t412 = extract<31:24>(v6243)
  t413 = extract<23:16>(v6243)
  t414 = extract<15:8>(v6243)
  t415 = extract<63:56>(v6278)
  t416 = extract<55:48>(v6278)
  t417 = extract<47:40>(v6278)
  t418 = extract<39:32>(v6278)
  t419 = extract<31:24>(v6278)
  t420 = extract<23:16>(v6278)
  t421 = extract<15:8>(v6278)
  t422 = extract<63:56>(v6330)
  t423 = extract<55:48>(v6330)
  t424 = extract<47:40>(v6330)
  t425 = extract<39:32>(v6330)
  t426 = extract<31:24>(v6330)
  t427 = extract<23:16>(v6330)
  t428 = extract<15:8>(v6330)
  t429 = extract<63:56>(v6478)
  t430 = extract<55:48>(v6478)
  t431 = extract<47:40>(v6478)
  t432 = extract<39:32>(v6478)
  t433 = extract<31:24>(v6478)
  t434 = extract<23:16>(v6478)
  t435 = extract<15:8>(v6478)
  t436 = extract<63:56>(v6636)
  t437 = extract<55:48>(v6636)
  t438 = extract<47:40>(v6636)
  t439 = extract<39:32>(v6636)
  t440 = extract<31:24>(v6636)
  t441 = extract<23:16>(v6636)
  t442 = extract<15:8>(v6636)
  t443 = extract<63:56>(v6691)
  t444 = extract<55:48>(v6691)
  t445 = extract<47:40>(v6691)
  t446 = extract<39:32>(v6691)
  t447 = extract<31:24>(v6691)
  t448 = extract<23:16>(v6691)
  t449 = extract<15:8>(v6691)
  t450 = extract<63:56>(v6744)
  t451 = extract<55:48>(v6744)
  t452 = extract<47:40>(v6744)
  t453 = extract<39:32>(v6744)
  t454 = extract<31:24>(v6744)
  t455 = extract<23:16>(v6744)
  t456 = extract<15:8>(v6744)
  t457 = concat(v6645, v6646, v6647, v6648, v6649, v6650, v6651, v6652, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t458 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v2622, v2623, v2624, v2625, v2626, v2627, v2628, v2629)
  t459 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t460 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v3659, v3660, v3661, v3662, v3663, v3664, v3665, v3666)
  t461 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t462 = concat(v6487, v6488, v6489, v6490, v6491, v6492, v6493, v6494, v6427, v6428, v6429, v6430, v6431, v6432, v6433, v6434)
  t463 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t464 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t465 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6339, v6340, v6341, v6342, v6343, v6344, v6345, v6346)
  t466 = concat(v6287, v6288, v6289, v6290, v6291, v6292, v6293, v6294, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t467 = concat(v6252, v6253, v6254, v6255, v6256, v6257, v6258, v6259, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t468 = concat(v6217, v6218, v6219, v6220, v6221, v6222, v6223, v6224, v6206, v6207, v6208, v6209, v6210, v6211, v6212, v6213)
  t469 = extract<63:56>(v7761)
  t470 = extract<55:48>(v7761)
  t471 = extract<47:40>(v7761)
  t472 = extract<39:32>(v7761)
  t473 = extract<31:24>(v7761)
  t474 = extract<23:16>(v7761)
  t475 = extract<15:8>(v7761)
  t476 = extract<63:56>(v7782)
  t477 = extract<55:48>(v7782)
  t478 = extract<47:40>(v7782)
  t479 = extract<39:32>(v7782)
  t480 = extract<31:24>(v7782)
  t481 = extract<23:16>(v7782)
  t482 = extract<15:8>(v7782)
  t483 = extract<63:56>(v6915)
  t484 = extract<55:48>(v6915)
  t485 = extract<47:40>(v6915)
  t486 = extract<39:32>(v6915)
  t487 = extract<31:24>(v6915)
  t488 = extract<23:16>(v6915)
  t489 = extract<15:8>(v6915)
  t490 = (v8157 - v8164)
  t491 = (extract<31:0>(v8181) & extract<31:0>(v8106))
  t492 = (v7877 - v8195)
  t493 = (extract<31:0>(v7877) & extract<31:0>(v8212))
  t494 = extract<63:56>(v8651)
  t495 = extract<55:48>(v8651)
  t496 = extract<47:40>(v8651)
  t497 = extract<39:32>(v8651)
  t498 = extract<31:24>(v8651)
  t499 = extract<23:16>(v8651)
  t500 = extract<15:8>(v8651)
  t501 = extract<63:56>(v8689)
  t502 = extract<55:48>(v8689)
  t503 = extract<47:40>(v8689)
  t504 = extract<39:32>(v8689)
  t505 = extract<31:24>(v8689)
  t506 = extract<23:16>(v8689)
  t507 = extract<15:8>(v8689)
  t508 = extract<63:56>(v8722)
  t509 = extract<55:48>(v8722)
  t510 = extract<47:40>(v8722)
  t511 = extract<39:32>(v8722)
  t512 = extract<31:24>(v8722)
  t513 = extract<23:16>(v8722)
  t514 = extract<15:8>(v8722)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dcf420: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d81612: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180d8161a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180d8162c: mov r9, rsi
    r9 = v2795;

    // 0x180d8162f: xor r9, r8
    r9 = t1;

    // 0x180d81632: imul r9, r8
    r9 = t2;

    // 0x180d81636: mov rcx, r9
    rcx = v2810;

    // 0x180d81639: shr rcx, 0x3c
    rcx = t3;

    // 0x180d8163d: mov rdi, r9
    rdi = v2810;

    // 0x180d81640: shr rdi, 0x20
    rdi = t4;

    // 0x180d81644: shr rdi, cl
    rdi = t5;

    // 0x180d81647: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x180d8164f: xor rdi, r9
    rdi = t6;

    // 0x180d81652: imul rdi, r8
    rdi = t7;

    // 0x180d81660: mov r9, rsi
    r9 = v2795;

    // 0x180d81663: xor r9, r8
    r9 = t8;

    // 0x180d81666: imul r9, r8
    r9 = t9;

    // 0x180d8166a: mov rcx, r9
    rcx = v2863;

    // 0x180d8166d: shr rcx, 0x3c
    rcx = t10;

    // 0x180d81671: mov r10, r9
    r10 = v2863;

    // 0x180d81674: shr r10, 0x20
    r10 = t11;

    // 0x180d81678: shr r10, cl
    r10 = t12;

    // 0x180d8167b: xor r10, r9
    r10 = t13;

    // 0x180d8167e: imul r10, r8
    r10 = t14;

    // 0x180d81682: xor r10, rdi
    r10 = t15;

    // 0x180d8168f: add r8, r10
    r8 = t16;

    // 0x180d8169c: mov r10, rsi
    r10 = v2795;

    // 0x180d8169f: xor r10, r9
    r10 = t17;

    // 0x180d816a2: imul r10, r9
    r10 = t18;

    // 0x180d816a6: mov rcx, r10
    rcx = v2931;

    // 0x180d816a9: shr rcx, 0x3c
    rcx = t19;

    // 0x180d816ad: mov r11, r10
    r11 = v2931;

    // 0x180d816b0: shr r11, 0x20
    r11 = t20;

    // 0x180d816b4: shr r11, cl
    r11 = t21;

    // 0x180d816b7: xor r11, r10
    r11 = t22;

    // 0x180d816ba: imul r11, r9
    r11 = t23;

    // 0x180d816be: xor r11, rdi
    r11 = t24;

    // 0x180d816d5: mov rbx, rsi
    rbx = v2795;

    // 0x180d816d8: xor rbx, r10
    rbx = t25;

    // 0x180d816db: imul rbx, r10
    rbx = t26;

    // 0x180d816df: mov rcx, rbx
    rcx = v2991;

    // 0x180d816e2: shr rcx, 0x3c
    rcx = t27;

    // 0x180d816e6: mov r14, rbx
    r14 = v2991;

    // 0x180d816e9: shr r14, 0x20
    r14 = t28;

    // 0x180d816ed: shr r14, cl
    r14 = t29;

    // 0x180d816f0: xor r9, r11
    r9 = t30;

    // 0x180d816f3: xor r14, rbx
    r14 = t31;

    // 0x180d816f6: imul r14, r10
    r14 = t32;

    // 0x180d816fa: xor r14, rdi
    r14 = t33;

    // 0x180d81707: xor rcx, r14
    rcx = t34;

    // 0x180d8170c: or rcx, r9
    rcx = t35;

    // 0x180d8170f: sete bl
    rbx = t36;

    // 0x180d8171c: xor rsi, r9
    rsi = t37;

    // 0x180d8171f: imul rsi, r9
    rsi = t38;

    // 0x180d81723: mov rcx, rsi
    rcx = v3079;

    // 0x180d81726: shr rcx, 0x3c
    rcx = t39;

    // 0x180d8172a: mov r10, rsi
    r10 = v3079;

    // 0x180d8172d: shr r10, 0x20
    r10 = t40;

    // 0x180d81731: shr r10, cl
    r10 = t41;

    // 0x180d81734: xor r10, rsi
    r10 = t42;

    // 0x180d81737: imul r10, r9
    r10 = t43;

    // 0x180d8173b: xor r10, rdi
    r10 = t44;

    // 0x180d8174d: sete sil
    rsi = t45;

    // 0x180d81751: and esi, ebx
    rsi = t46;

    // 0x180d81753: imul rsi, r8
    rsi = t47;

    // 0x180d8177f: mov r10, rdx
    r10 = v2797;

    // 0x180d81782: xor r10, r8
    r10 = v3185;

    // 0x180d81789: mov rcx, r10
    rcx = v3196;

    // 0x180d81790: mov r9, r10
    r9 = v3196;

    // 0x180d8179a: sub rdi, rsi
    rdi = t48;

    // 0x180d8179d: imul rdi, rax
    rdi = v3225;

    // 0x180d817b2: mov r11, rdx
    r11 = v2797;

    // 0x180d817b5: xor r11, r10
    r11 = v3248;

    // 0x180d817bc: mov rcx, r11
    rcx = v3259;

    // 0x180d817c3: mov r8, r11
    r8 = v3259;

    // 0x180d817eb: mov r14, rdx
    r14 = v2797;

    // 0x180d817ee: xor r14, r11
    r14 = v3308;

    // 0x180d817f5: mov rcx, r14
    rcx = v3319;

    // 0x180d817fc: mov r15, r14
    r15 = v3319;

    // 0x180d81831: mov r13, rdx
    r13 = v2797;

    // 0x180d81834: xor r13, r15
    r13 = v3391;

    // 0x180d8183b: mov rcx, r13
    rcx = v3402;

    // 0x180d81842: mov rbp, r13
    rbp = v3402;

    // 0x180d8184c: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x180d81850: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180d81858: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x180d8188f: xor rdx, r13
    rdx = v3483;

    // 0x180d81896: mov rcx, rdx
    rcx = v3492;

    // 0x180d8189d: mov rbx, rdx
    rbx = v3492;

    // 0x180d818c1: sub rbx, rsi
    rbx = t49;

    // 0x180d818c4: sub rbx, rdi
    rbx = t50;

    // 0x180d818d1: add rdx, rbx
    rdx = t51;

    // 0x180d818d8: add rsi, r9
    rsi = t52;

    // 0x180d818db: add rsi, rdi
    rsi = t53;

    // 0x180d818e8: add rdi, rsi
    rdi = t54;

    // 0x180d818eb: add rdi, rdx
    rdi = v3604;

    // 0x180d818f2: sub r10, r11
    r10 = t55;

    // 0x180d818f5: or rax, r14
    rax = v3176;

    // 0x180d818f8: imul r10, rax
    r10 = v3631;

    // 0x180d818fc: add r10, r11
    r10 = t56;

    // 0x180d81918: add rdx, rcx
    rdx = v3675;

    // 0x180d8192d: imul rcx, rax
    rcx = v3702;

    // 0x180d81931: add rdi, qword ptr [r12 + 0x50]
    rdi = t57;

    // 0x180d81943: add rax, rdi
    rax = t58;

    // 0x180d81946: pop rbp
    rbp = v2057;

    // 0x180ddc15c: mov rbp, rsp
    rbp = v3739;

    // 0x180ddc166: mov rax, qword ptr [r12]
    rax = v3612;

    // 0x180ddc16e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ddc177: mov r11, qword ptr [r12 + 0x198]
    r11 = v3683;

    // 0x180ddc1af: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180ddc1da: mov rdi, rdx
    rdi = v3858;

    // 0x180ddc1f4: add rsi, r8
    rsi = v3890;

    // 0x180ddc22b: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180ddc237: xor r10, qword ptr [r12 + 0x120]
    r10 = t59;

    // 0x180ddc246: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180ddc24f: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180ddc25b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180ddc267: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180ddc27d: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ddc2a0: mov rdi, rdx
    rdi = v3858;

    // 0x180ddc2c1: add rsi, r8
    rsi = v4097;

    // 0x180ddc2e8: add rdi, r8
    rdi = v4144;

    // 0x180ddc2f5: mov r9, r12
    r9 = v4038;

    // 0x180ddc2f8: xor r9, rdx
    r9 = v4160;

    // 0x180ddc2ff: mov rcx, r9
    rcx = v4171;

    // 0x180ddc306: mov r8, r9
    r8 = v4171;

    // 0x180ddc31d: mov r10, r12
    r10 = v4038;

    // 0x180ddc320: xor r10, r9
    r10 = v4207;

    // 0x180ddc327: mov rcx, r10
    rcx = v4218;

    // 0x180ddc32e: mov rbx, r10
    rbx = v4218;

    // 0x180ddc343: mov r14, rbx
    r14 = v4258;

    // 0x180ddc350: mov r9, r12
    r9 = v4038;

    // 0x180ddc353: xor r9, rdx
    r9 = v4264;

    // 0x180ddc35a: mov rcx, r9
    rcx = v4275;

    // 0x180ddc361: mov rbx, r9
    rbx = v4275;

    // 0x180ddc38c: mov r9, r12
    r9 = v4038;

    // 0x180ddc38f: xor r9, rdx
    r9 = v4331;

    // 0x180ddc396: mov rcx, r9
    rcx = v4342;

    // 0x180ddc39d: mov rbx, r9
    rbx = v4342;

    // 0x180ddc3e4: mov r10, r12
    r10 = v4038;

    // 0x180ddc3e7: xor r10, r9
    r10 = v4442;

    // 0x180ddc3ee: mov rcx, r10
    rcx = v4453;

    // 0x180ddc3f5: mov r14, r10
    r14 = v4453;

    // 0x180ddc440: mov r14, rcx
    r14 = v4533;

    // 0x180ddc454: mov rbx, rsi
    rbx = v4527;

    // 0x180ddc457: mov r8, rsi
    r8 = v4527;

    // 0x180ddc45a: xor r8, rdi
    r8 = v4553;

    // 0x180ddc461: mov rcx, r8
    rcx = v4566;

    // 0x180ddc468: mov rsi, r8
    rsi = v4566;

    // 0x180ddc47f: mov r10, rbx
    r10 = v4555;

    // 0x180ddc482: xor r10, r9
    r10 = v4602;

    // 0x180ddc489: mov rcx, r10
    rcx = v4613;

    // 0x180ddc490: mov r8, r10
    r8 = v4613;

    // 0x180ddc4b2: mov r9, rbx
    r9 = v4555;

    // 0x180ddc4b5: mov r13, rbx
    r13 = v4555;

    // 0x180ddc4b8: xor r9, rdi
    r9 = v4664;

    // 0x180ddc4bf: mov rcx, r9
    rcx = v4677;

    // 0x180ddc4c6: mov r10, r9
    r10 = v4677;

    // 0x180ddc4dd: mov r8, rcx
    r8 = v4708;

    // 0x180ddc519: sub rdi, rdx
    rdi = v4790;

    // 0x180ddc51c: imul rdi, rcx
    rdi = v4792;

    // 0x180ddc520: mov rcx, r8
    rcx = v4715;

    // 0x180ddc533: mov r9, r13
    r9 = v4668;

    // 0x180ddc53d: xor r9, r8
    r9 = v4815;

    // 0x180ddc544: mov rcx, r9
    rcx = v4837;

    // 0x180ddc54b: mov r10, r9
    r10 = v4837;

    // 0x180ddc577: mov r10, rcx
    r10 = v4918;

    // 0x180ddc584: mov r9, r13
    r9 = v4668;

    // 0x180ddc587: xor r9, r8
    r9 = v4922;

    // 0x180ddc58e: mov rcx, r9
    rcx = v4933;

    // 0x180ddc595: mov rbx, r9
    rbx = v4933;

    // 0x180ddc5ba: add rdi, rdx
    rdi = v4800;

    // 0x180ddc5bd: mov rax, rbx
    rax = v4993;

    // 0x180ddc5d4: add r9, rdi
    r9 = v5011;

    // 0x180ddc5e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4001;

    // 0x180ddc5e5: mov r8, rdi
    r8 = v5053;

    // 0x180ddc5e8: xor r8, rsi
    r8 = t60;

    // 0x180ddc5eb: imul r8, rsi
    r8 = t61;

    // 0x180ddc5ef: mov rcx, r8
    rcx = v5064;

    // 0x180ddc5f2: shr rcx, 0x3c
    rcx = t62;

    // 0x180ddc5f6: mov rax, r8
    rax = v5064;

    // 0x180ddc5f9: shr rax, 0x20
    rax = t63;

    // 0x180ddc5fd: shr rax, cl
    rax = t64;

    // 0x180ddc60a: mov r10, rdi
    r10 = v5053;

    // 0x180ddc60d: mov rbx, rdi
    rbx = v5053;

    // 0x180ddc610: xor r10, rdx
    r10 = t65;

    // 0x180ddc613: imul r10, rdx
    r10 = t66;

    // 0x180ddc617: mov rcx, r10
    rcx = v5106;

    // 0x180ddc61a: shr rcx, 0x3c
    rcx = t67;

    // 0x180ddc61e: mov rdi, r10
    rdi = v5106;

    // 0x180ddc621: shr rdi, 0x20
    rdi = t68;

    // 0x180ddc625: shr rdi, cl
    rdi = t69;

    // 0x180ddc628: xor rax, r8
    rax = t70;

    // 0x180ddc62b: imul rax, rsi
    rax = t71;

    // 0x180ddc62f: xor rdi, r10
    rdi = t72;

    // 0x180ddc632: imul rdi, rdx
    rdi = t73;

    // 0x180ddc636: xor rax, rdi
    rax = t74;

    // 0x180ddc643: xor rsi, rax
    rsi = t75;

    // 0x180ddc650: mov r10, rbx
    r10 = v5097;

    // 0x180ddc653: mov rdx, rbx
    rdx = v5097;

    // 0x180ddc656: xor rdx, rax
    rdx = t76;

    // 0x180ddc659: imul rdx, rax
    rdx = t77;

    // 0x180ddc65d: mov rcx, rdx
    rcx = v5186;

    // 0x180ddc660: shr rcx, 0x3c
    rcx = t78;

    // 0x180ddc664: mov r8, rdx
    r8 = v5186;

    // 0x180ddc667: shr r8, 0x20
    r8 = t79;

    // 0x180ddc66b: shr r8, cl
    r8 = t80;

    // 0x180ddc66e: xor r8, rdx
    r8 = t81;

    // 0x180ddc671: imul r8, rax
    r8 = t82;

    // 0x180ddc675: xor r8, rdi
    r8 = t83;

    // 0x180ddc682: xor rax, r8
    rax = t84;

    // 0x180ddc6a6: or rax, rsi
    rax = t85;

    // 0x180ddc6a9: sete al
    rax = t86;

    // 0x180ddc6b6: mov rsi, rbx
    rsi = v5097;

    // 0x180ddc6b9: xor rsi, rdx
    rsi = t87;

    // 0x180ddc6bc: imul rsi, rdx
    rsi = t88;

    // 0x180ddc6c0: mov rcx, rsi
    rcx = v5298;

    // 0x180ddc6c3: shr rcx, 0x3c
    rcx = t89;

    // 0x180ddc6c7: mov rbx, rsi
    rbx = v5298;

    // 0x180ddc6ca: shr rbx, 0x20
    rbx = t90;

    // 0x180ddc6ce: shr rbx, cl
    rbx = t91;

    // 0x180ddc6d1: xor rbx, rsi
    rbx = t92;

    // 0x180ddc6d4: imul rbx, rdx
    rbx = t93;

    // 0x180ddc6d8: and al, r15b
    rax = t94;

    // 0x180ddc6db: xor rbx, rdi
    rbx = t95;

    // 0x180ddc6f0: sete cl
    rcx = t96;

    // 0x180ddc6f8: mov rbx, rcx
    rbx = v5368;

    // 0x180ddc709: mov rdx, r10
    rdx = v5175;

    // 0x180ddc70c: xor rdx, rax
    rdx = t97;

    // 0x180ddc70f: imul rdx, rax
    rdx = t98;

    // 0x180ddc713: mov rcx, rdx
    rcx = v5399;

    // 0x180ddc716: shr rcx, 0x3c
    rcx = t99;

    // 0x180ddc71a: mov rsi, rdx
    rsi = v5399;

    // 0x180ddc71d: shr rsi, 0x20
    rsi = t100;

    // 0x180ddc721: shr rsi, cl
    rsi = t101;

    // 0x180ddc724: xor rsi, rdx
    rsi = t102;

    // 0x180ddc727: imul rsi, rax
    rsi = t103;

    // 0x180ddc72b: xor rsi, rdi
    rsi = t104;

    // 0x180ddc72e: mov rax, rsi
    rax = v5439;

    // 0x180ddc731: sub rax, r9
    rax = t105;

    // 0x180ddc734: sub rax, r8
    rax = v5448;

    // 0x180ddc741: add r14, rax
    r14 = t106;

    // 0x180ddc785: mov rbx, r12
    rbx = v4038;

    // 0x180ddc788: xor rbx, rdi
    rbx = v5540;

    // 0x180ddc78f: mov rcx, rbx
    rcx = v5551;

    // 0x180ddc796: mov rax, rbx
    rax = v5551;

    // 0x180ddc7aa: mov r15, r12
    r15 = v4038;

    // 0x180ddc7ad: xor r15, rdx
    r15 = v5580;

    // 0x180ddc7b4: mov rcx, r15
    rcx = v5591;

    // 0x180ddc7bb: mov r11, r15
    r11 = v5591;

    // 0x180ddc7ed: mov r11, r12
    r11 = v4038;

    // 0x180ddc7f0: xor r11, rdx
    r11 = v5658;

    // 0x180ddc7f7: mov rcx, r11
    rcx = v5669;

    // 0x180ddc7fe: mov rbx, r11
    rbx = v5669;

    // 0x180ddc82c: xor r12, rdi
    r12 = v5732;

    // 0x180ddc833: mov rcx, r12
    rcx = v5741;

    // 0x180ddc83a: mov r11, r12
    r11 = v5741;

    // 0x180ddc841: shr r11, cl
    r11 = v5756;

    // 0x180ddc85b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3787;

    // 0x180ddc866: lea rdi, [r9 + r8]
    rdi = v5043;

    // 0x180ddc86a: add rdi, r14
    rdi = v5808;

    // 0x180ddc878: mov r15, rdi
    r15 = v5818;

    // 0x180ddc88d: mov r10, rax
    r10 = v5856;

    // 0x180ddc894: sub rdi, r15
    rdi = v5818;

    // 0x180ddc8a4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3761;

    // 0x180ddc8a8: add r9, rcx
    r9 = t107;

    // 0x180ddc8ab: add r9, r8
    r9 = v5896;

    // 0x180ddc8ae: add r9, r14
    r9 = v5904;

    // 0x180ddc8b1: add r9, r15
    r9 = v5912;

    // 0x180ddc8be: add rdx, r9
    rdx = t108;

    // 0x180ddc8c5: add rdx, rax
    rdx = v5930;

    // 0x180ddc8cc: mov rax, qword ptr [rbp - 0x78]
    rax = v4900;

    // 0x180ddc8d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3774;

    // 0x180ddc8d8: sub rdx, qword ptr [rbp - 0x40]
    rdx = v5970;

    // 0x180ddc8ff: sub rdx, rcx
    rdx = t109;

    // 0x180ddc902: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4398;

    // 0x180ddc906: sub rdx, rcx
    rdx = t110;

    // 0x180ddc913: add rax, rdx
    rax = t111;

    // 0x180ddc916: mov r15, qword ptr [rbp - 0x38]
    r15 = v4964;

    // 0x180ddc91a: mov r13, r15
    r13 = v6048;

    // 0x180ddc91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4772;

    // 0x180ddc924: or r13, rbx
    r13 = v6052;

    // 0x180ddc927: imul rax, r13
    rax = v6040;

    // 0x180ddc92b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3975;

    // 0x180ddc932: mov rdx, r9
    rdx = v6067;

    // 0x180ddc935: sub rdx, rax
    rdx = t112;

    // 0x180ddc942: add rdi, rdx
    rdi = t113;

    // 0x180ddc945: add r9, rsi
    r9 = t114;

    // 0x180ddc948: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5261;

    // 0x180ddc953: sub r9, rax
    r9 = t115;

    // 0x180ddc956: sub r9, rdi
    r9 = v6109;

    // 0x180ddc963: add rdx, r9
    rdx = t116;

    // 0x180ddc966: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5368;

    // 0x180ddc96e: or rcx, rsi
    rcx = v6103;

    // 0x180ddc977: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5826;

    // 0x180ddc97b: mov r14, qword ptr [rbp - 0x18]
    r14 = v5856;

    // 0x180ddc97f: or rsi, r14
    rsi = v6164;

    // 0x180ddc982: or rsi, rcx
    rsi = v6141;

    // 0x180ddc989: or rsi, r8
    rsi = v6180;

    // 0x180ddc991: add rsi, qword ptr [rbp - 0x40]
    rsi = v4512;

    // 0x180ddc995: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x180ddc99c: mov r8, qword ptr [rbp - 0x28]
    r8 = v5942;

    // 0x180ddc9a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3957;

    // 0x180ddc9ae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3944;

    // 0x180ddc9b5: sub rsi, r8
    rsi = t117;

    // 0x180ddc9bc: add rsi, r8
    rsi = v6229;

    // 0x180ddc9c3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3774;

    // 0x180ddc9c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3988;

    // 0x180ddc9ce: sub rsi, r8
    rsi = t118;

    // 0x180ddc9d5: add rsi, r8
    rsi = v6264;

    // 0x180ddc9e9: mov r9, qword ptr [rbp - 0x30]
    r9 = v4001;

    // 0x180ddc9ed: sub rsi, r9
    rsi = t119;

    // 0x180ddc9fa: add r8, rsi
    r8 = t120;

    // 0x180ddca01: add r8, r9
    r8 = v6306;

    // 0x180ddca11: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4533;

    // 0x180ddca37: imul rsi, r8
    rsi = v6404;

    // 0x180ddca48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3829;

    // 0x180ddca4f: imul r8, r9
    r8 = v6420;

    // 0x180ddca67: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4014;

    // 0x180ddca6e: sub r9, r8
    r9 = t121;

    // 0x180ddca71: add r9, rsi
    r9 = t122;

    // 0x180ddca7e: add rsi, r9
    rsi = t123;

    // 0x180ddca85: add rsi, r8
    rsi = v6446;

    // 0x180ddca99: mov r12, qword ptr [rbp - 0x50]
    r12 = v3761;

    // 0x180ddca9d: sub rsi, r12
    rsi = t124;

    // 0x180ddcaa4: mov r14, rbx
    r14 = v6358;

    // 0x180ddcaa7: lea r8, [r12 + rsi]
    r8 = v6499;

    // 0x180ddcaab: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4668;

    // 0x180ddcab2: sub rbx, r8
    rbx = t125;

    // 0x180ddcabf: add r9, rbx
    r9 = t126;

    // 0x180ddcacf: imul r9, r13
    r9 = v6529;

    // 0x180ddcad3: sub rbx, r8
    rbx = t127;

    // 0x180ddcad6: sub rbx, r9
    rbx = t128;

    // 0x180ddcae3: add r15, rbx
    r15 = t129;

    // 0x180ddcae6: add rsi, r9
    rsi = v6546;

    // 0x180ddcae9: add r9, r8
    r9 = t130;

    // 0x180ddcaf0: add rsi, r15
    rsi = v6576;

    // 0x180ddcaf3: add r9, r15
    r9 = v6584;

    // 0x180ddcb00: add r8, r9
    r8 = t131;

    // 0x180ddcb03: neg rsi
    rsi = t132;

    // 0x180ddcb06: mov r11, qword ptr [rbp - 0x20]
    r11 = v5826;

    // 0x180ddcb0e: add r8, rsi
    r8 = v6614;

    // 0x180ddcb18: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4398;

    // 0x180ddcb1c: add rsi, r12
    rsi = t133;

    // 0x180ddcb1f: add rsi, rax
    rsi = t134;

    // 0x180ddcb22: add rsi, rdi
    rsi = v6665;

    // 0x180ddcb2f: add rax, rsi
    rax = t135;

    // 0x180ddcb32: add rax, rdx
    rax = v6683;

    // 0x180ddcb52: mov r9, qword ptr [rbp - 0x58]
    r9 = v3975;

    // 0x180ddcb56: add r12, r9
    r12 = t136;

    // 0x180ddcb63: add rdx, r12
    rdx = t137;

    // 0x180ddcb66: add rdx, rax
    rdx = v6736;

    // 0x180ddcb96: add rsi, rdx
    rsi = v6775;

    // 0x180ddcb99: imul rsi, r13
    rsi = v6777;

    // 0x180ddcbb1: sub rdx, rdi
    rdx = v6789;

    // 0x180ddcbb4: mov rcx, r11
    rcx = v6630;

    // 0x180ddcbbb: sub rdx, rcx
    rdx = v6811;

    // 0x180ddcbd0: add rax, r9
    rax = v6724;

    // 0x180ddcbd6: add rax, rdi
    rax = v6855;

    // 0x180ddcbd9: add rax, rcx
    rax = v6863;

    // 0x180ddcbdc: add rax, r8
    rax = v6871;

    // 0x180ddcbec: add rcx, qword ptr [rbp - 0x28]
    rcx = t138;

    // 0x180ddcbf0: mov r12, r10
    r12 = v6201;

    // 0x180ddcbfa: pop rbp
    rbp = v3734;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6691;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6744;

    // 0x180390c4e: mov rsp, r12
    rsp = v6905;

    // 0x180390c51: lea rdx, [r12 + rax]
    rdx = t139;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;

    // 0x180390c69: add rsp, rax
    rsp = t152;

    // 0x180390c85: mov r12, rsp
    r12 = v7729;

    // 0x180390c88: and rsp, 0xfffffffffffffff0
    rsp = t153;

    // 0x180390c8c: sub rsp, 8
    rsp = t154;

    // 0x181218d6d: mov rax, qword ptr [r12]
    rax = v6203;

    // 0x181218d7b: add rcx, rax
    rcx = t155;

    // 0x181218d8c: add rdx, rax
    rdx = t156;

    // 0x181218d97: add rcx, qword ptr [r12 + 0x50]
    rcx = t157;

    // 0x181218da6: add rax, rcx
    rax = t158;

    // 0x180d81611: push rbp
    rsp = t159;

    // 0x180d81612: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180d8162c: mov r9, rsi
    r9 = v7833;

    // 0x180d8162f: xor r9, r8
    r9 = t160;

    // 0x180d81632: imul r9, r8
    r9 = t161;

    // 0x180d81636: mov rcx, r9
    rcx = v7848;

    // 0x180d81639: shr rcx, 0x3c
    rcx = t162;

    // 0x180d8163d: mov rdi, r9
    rdi = v7848;

    // 0x180d81640: shr rdi, 0x20
    rdi = t163;

    // 0x180d81644: shr rdi, cl
    rdi = t164;

    // 0x180d81647: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7782;

    // 0x180d8164f: xor rdi, r9
    rdi = t165;

    // 0x180d81652: imul rdi, r8
    rdi = t166;

    // 0x180d81660: mov r9, rsi
    r9 = v7833;

    // 0x180d81663: xor r9, r8
    r9 = t167;

    // 0x180d81666: imul r9, r8
    r9 = t168;

    // 0x180d8166a: mov rcx, r9
    rcx = v7901;

    // 0x180d8166d: shr rcx, 0x3c
    rcx = t169;

    // 0x180d81671: mov r10, r9
    r10 = v7901;

    // 0x180d81674: shr r10, 0x20
    r10 = t170;

    // 0x180d81678: shr r10, cl
    r10 = t171;

    // 0x180d8167b: xor r10, r9
    r10 = t172;

    // 0x180d8167e: imul r10, r8
    r10 = t173;

    // 0x180d81682: xor r10, rdi
    r10 = t174;

    // 0x180d8168f: add r8, r10
    r8 = t175;

    // 0x180d8169c: mov r10, rsi
    r10 = v7833;

    // 0x180d8169f: xor r10, r9
    r10 = t176;

    // 0x180d816a2: imul r10, r9
    r10 = t177;

    // 0x180d816a6: mov rcx, r10
    rcx = v7969;

    // 0x180d816a9: shr rcx, 0x3c
    rcx = t178;

    // 0x180d816ad: mov r11, r10
    r11 = v7969;

    // 0x180d816b0: shr r11, 0x20
    r11 = t179;

    // 0x180d816b4: shr r11, cl
    r11 = t180;

    // 0x180d816b7: xor r11, r10
    r11 = t181;

    // 0x180d816ba: imul r11, r9
    r11 = t182;

    // 0x180d816be: xor r11, rdi
    r11 = t183;

    // 0x180d816d5: mov rbx, rsi
    rbx = v7833;

    // 0x180d816d8: xor rbx, r10
    rbx = t184;

    // 0x180d816db: imul rbx, r10
    rbx = t185;

    // 0x180d816df: mov rcx, rbx
    rcx = v8029;

    // 0x180d816e2: shr rcx, 0x3c
    rcx = t186;

    // 0x180d816e6: mov r14, rbx
    r14 = v8029;

    // 0x180d816e9: shr r14, 0x20
    r14 = t187;

    // 0x180d816ed: shr r14, cl
    r14 = t188;

    // 0x180d816f0: xor r9, r11
    r9 = t189;

    // 0x180d816f3: xor r14, rbx
    r14 = t190;

    // 0x180d816f6: imul r14, r10
    r14 = t191;

    // 0x180d816fa: xor r14, rdi
    r14 = t192;

    // 0x180d81707: xor rcx, r14
    rcx = t193;

    // 0x180d8170c: or rcx, r9
    rcx = t194;

    // 0x180d8170f: sete bl
    rbx = t195;

    // 0x180d8171c: xor rsi, r9
    rsi = t196;

    // 0x180d8171f: imul rsi, r9
    rsi = t197;

    // 0x180d81723: mov rcx, rsi
    rcx = v8117;

    // 0x180d81726: shr rcx, 0x3c
    rcx = t198;

    // 0x180d8172a: mov r10, rsi
    r10 = v8117;

    // 0x180d8172d: shr r10, 0x20
    r10 = t199;

    // 0x180d81731: shr r10, cl
    r10 = t200;

    // 0x180d81734: xor r10, rsi
    r10 = t201;

    // 0x180d81737: imul r10, r9
    r10 = t202;

    // 0x180d8173b: xor r10, rdi
    r10 = t203;

    // 0x180d8174d: sete sil
    rsi = t204;

    // 0x180d81751: and esi, ebx
    rsi = t205;

    // 0x180d81753: imul rsi, r8
    rsi = t206;

    // 0x180d81766: seta bl
    rbx = t207;

    // 0x180d81769: and eax, ebx
    rax = t208;

    // 0x180d8177f: mov r10, rdx
    r10 = v7835;

    // 0x180d81782: xor r10, r8
    r10 = v8224;

    // 0x180d81789: mov rcx, r10
    rcx = v8235;

    // 0x180d81790: mov r9, r10
    r9 = v8235;

    // 0x180d8179a: sub rdi, rsi
    rdi = t209;

    // 0x180d8179d: imul rdi, rax
    rdi = t210;

    // 0x180d817b2: mov r11, rdx
    r11 = v7835;

    // 0x180d817b5: xor r11, r10
    r11 = v8287;

    // 0x180d817bc: mov rcx, r11
    rcx = v8298;

    // 0x180d817c3: mov r8, r11
    r8 = v8298;

    // 0x180d817eb: mov r14, rdx
    r14 = v7835;

    // 0x180d817ee: xor r14, r11
    r14 = v8347;

    // 0x180d817f5: mov rcx, r14
    rcx = v8358;

    // 0x180d817fc: mov r15, r14
    r15 = v8358;

    // 0x180d81831: mov r13, rdx
    r13 = v7835;

    // 0x180d81834: xor r13, r15
    r13 = v8430;

    // 0x180d8183b: mov rcx, r13
    rcx = v8441;

    // 0x180d81842: mov rbp, r13
    rbp = v8441;

    // 0x180d8184c: mov r9, qword ptr [r12]
    r9 = v7761;

    // 0x180d81850: mov r10, qword ptr [r12 + 0x120]
    r10 = v3650;

    // 0x180d81858: mov r11, qword ptr [r12 + 0x198]
    r11 = v6636;

    // 0x180d8188f: xor rdx, r13
    rdx = v8522;

    // 0x180d81896: mov rcx, rdx
    rcx = v8531;

    // 0x180d8189d: mov rbx, rdx
    rbx = v8531;

    // 0x180d818c1: sub rbx, rsi
    rbx = t211;

    // 0x180d818c4: sub rbx, rdi
    rbx = t212;

    // 0x180d818d1: add rdx, rbx
    rdx = t213;

    // 0x180d818d8: add rsi, r9
    rsi = t214;

    // 0x180d818db: add rsi, rdi
    rsi = t215;

    // 0x180d818e8: add rdi, rsi
    rdi = t216;

    // 0x180d818eb: add rdi, rdx
    rdi = v8643;

    // 0x180d818f2: sub r10, r11
    r10 = t217;

    // 0x180d818f5: or rax, r14
    rax = v8215;

    // 0x180d818f8: imul r10, rax
    r10 = t218;

    // 0x180d818fc: add r10, r11
    r10 = t219;

    // 0x180d81915: add rdx, r9
    rdx = t220;

    // 0x180d81918: add rdx, rcx
    rdx = v8714;

    // 0x180d8192d: imul rcx, rax
    rcx = t221;

    // 0x180d81931: add rdi, qword ptr [r12 + 0x50]
    rdi = t222;

    // 0x180d81940: add rax, rcx
    rax = t223;

    // 0x180d81943: add rax, rdi
    rax = t224;

    // 0x180d81946: pop rbp
    rbp = v6915;
    rsp = t225;

    // 0x1803a15c1: mov rsp, r12
    rsp = v7738;

    // 0x1803a15c4: call 0x180390039
    rsp = t226;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6243;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6278;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6330;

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
    r9 = v6478;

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
    rsi = v8689;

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
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390124: ret
    rsp = t227;

    // 0x1803a15c9: lea rsp, [rsp + 0x1c0]
    rsp = t228;

    // 0x1803a15d1: ret
    rsp = t229;

    // 0x180396492: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x180396497;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee7f = t237;
    *(uint8_t*)0x7fff001fee7e = t238;
    *(uint8_t*)0x7fff001fee7d = t239;
    *(uint8_t*)0x7fff001fee7c = t240;
    *(uint8_t*)0x7fff001fee7b = t241;
    *(uint8_t*)0x7fff001fee7a = t242;
    *(uint8_t*)0x7fff001fee79 = t243;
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
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t251;
    *(uint8_t*)0x7fff001feebe = t252;
    *(uint8_t*)0x7fff001feebd = t253;
    *(uint8_t*)0x7fff001feebc = t254;
    *(uint8_t*)0x7fff001feebb = t255;
    *(uint8_t*)0x7fff001feeba = t256;
    *(uint8_t*)0x7fff001feeb9 = t257;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t258;
    *(uint8_t*)0x7fff001feec6 = t259;
    *(uint8_t*)0x7fff001feec5 = t260;
    *(uint8_t*)0x7fff001feec4 = t261;
    *(uint8_t*)0x7fff001feec3 = t262;
    *(uint8_t*)0x7fff001feec2 = t263;
    *(uint8_t*)0x7fff001feec1 = t264;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t265;
    *(uint8_t*)0x7fff001feee6 = t266;
    *(uint8_t*)0x7fff001feee5 = t267;
    *(uint8_t*)0x7fff001feee4 = t268;
    *(uint8_t*)0x7fff001feee3 = t269;
    *(uint8_t*)0x7fff001feee2 = t270;
    *(uint8_t*)0x7fff001feee1 = t271;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t272;
    *(uint8_t*)0x7fff001feefe = t273;
    *(uint8_t*)0x7fff001feefd = t274;
    *(uint8_t*)0x7fff001feefc = t275;
    *(uint8_t*)0x7fff001feefb = t276;
    *(uint8_t*)0x7fff001feefa = t277;
    *(uint8_t*)0x7fff001feef9 = t278;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t279;
    *(uint8_t*)0x7fff001fef0e = t280;
    *(uint8_t*)0x7fff001fef0d = t281;
    *(uint8_t*)0x7fff001fef0c = t282;
    *(uint8_t*)0x7fff001fef0b = t283;
    *(uint8_t*)0x7fff001fef0a = t284;
    *(uint8_t*)0x7fff001fef09 = t285;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t286;
    *(uint8_t*)0x7fff001fef36 = t287;
    *(uint8_t*)0x7fff001fef35 = t288;
    *(uint8_t*)0x7fff001fef34 = t289;
    *(uint8_t*)0x7fff001fef33 = t290;
    *(uint8_t*)0x7fff001fef32 = t291;
    *(uint8_t*)0x7fff001fef31 = t292;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t300;
    *(uint8_t*)0x7fff001fef7e = t301;
    *(uint8_t*)0x7fff001fef7d = t302;
    *(uint8_t*)0x7fff001fef7c = t303;
    *(uint8_t*)0x7fff001fef7b = t304;
    *(uint8_t*)0x7fff001fef7a = t305;
    *(uint8_t*)0x7fff001fef79 = t306;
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
    *(uint8_t*)0x7fff001fefbf = t307;
    *(uint8_t*)0x7fff001fefbe = t308;
    *(uint8_t*)0x7fff001fefbd = t309;
    *(uint8_t*)0x7fff001fefbc = t310;
    *(uint8_t*)0x7fff001fefbb = t311;
    *(uint8_t*)0x7fff001fefba = t312;
    *(uint8_t*)0x7fff001fefb9 = t313;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803964a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dcf431: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dcf43f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180dcf454: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180d81611: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d8174a: cmp r10, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x180d81751: and esi, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x180d81763: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xae2220ad3d277262;

    // 0x180d8187a: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x6f12256752730bf;

    // 0x180d818ee: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t316;
    *(uint8_t*)0x7fff001fee46 = t317;
    *(uint8_t*)0x7fff001fee45 = t318;
    *(uint8_t*)0x7fff001fee44 = t319;
    *(uint8_t*)0x7fff001fee43 = t320;
    *(uint8_t*)0x7fff001fee42 = t321;
    *(uint8_t*)0x7fff001fee41 = t322;
    *(uint64_t*)0x7fff001fee40 = v3612;

    // 0x180d818ff: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v3650;

    // 0x180d8191b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v3683;

    // 0x180ddc15b: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v3734;

    // 0x180ddc16a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t337;
    *(uint8_t*)0x7fff001fede6 = t338;
    *(uint8_t*)0x7fff001fede5 = t339;
    *(uint8_t*)0x7fff001fede4 = t340;
    *(uint8_t*)0x7fff001fede3 = t341;
    *(uint8_t*)0x7fff001fede2 = t342;
    *(uint8_t*)0x7fff001fede1 = t343;
    *(uint64_t*)0x7fff001fede0 = v3761;

    // 0x180ddc173: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t344;
    *(uint8_t*)0x7fff001fedd6 = t345;
    *(uint8_t*)0x7fff001fedd5 = t346;
    *(uint8_t*)0x7fff001fedd4 = t347;
    *(uint8_t*)0x7fff001fedd3 = t348;
    *(uint8_t*)0x7fff001fedd2 = t349;
    *(uint8_t*)0x7fff001fedd1 = t350;
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x180ddc196: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf81b941a050ea454;

    // 0x180ddc1a9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2e7d50ef7c42e8;

    // 0x180ddc1c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2e7d50ef7c42e7;

    // 0x180ddc1c7: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ddc230: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t351;
    *(uint8_t*)0x7fff001fed66 = t352;
    *(uint8_t*)0x7fff001fed65 = t353;
    *(uint8_t*)0x7fff001fed64 = t354;
    *(uint8_t*)0x7fff001fed63 = t355;
    *(uint8_t*)0x7fff001fed62 = t356;
    *(uint8_t*)0x7fff001fed61 = t357;
    *(uint64_t*)0x7fff001fed60 = v3944;

    // 0x180ddc23f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t358;
    *(uint8_t*)0x7fff001fed76 = t359;
    *(uint8_t*)0x7fff001fed75 = t360;
    *(uint8_t*)0x7fff001fed74 = t361;
    *(uint8_t*)0x7fff001fed73 = t362;
    *(uint8_t*)0x7fff001fed72 = t363;
    *(uint8_t*)0x7fff001fed71 = t364;
    *(uint64_t*)0x7fff001fed70 = v3957;

    // 0x180ddc24b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v3975;

    // 0x180ddc254: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v3988;

    // 0x180ddc263: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v4001;

    // 0x180ddc26f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t379;
    *(uint8_t*)0x7fff001fed5e = t380;
    *(uint8_t*)0x7fff001fed5d = t381;
    *(uint8_t*)0x7fff001fed5c = t382;
    *(uint8_t*)0x7fff001fed5b = t383;
    *(uint8_t*)0x7fff001fed5a = t384;
    *(uint8_t*)0x7fff001fed59 = t385;
    *(uint64_t*)0x7fff001fed58 = v4014;

    // 0x180ddc276: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180ddc28f: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v3917;

    // 0x180ddc2b7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x180ddc3c1: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xba;
    *(uint8_t*)0x7fff001fedee = 0x1a;
    *(uint8_t*)0x7fff001feded = 0x2;
    *(uint8_t*)0x7fff001fedec = 0x11;
    *(uint8_t*)0x7fff001fedeb = 0xc3;
    *(uint8_t*)0x7fff001fedea = 0xc3;
    *(uint8_t*)0x7fff001fede9 = 0x98;
    *(uint64_t*)0x7fff001fede8 = v4398;

    // 0x180ddc413: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x180405bcb24abdef;

    // 0x180ddc424: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4512;

    // 0x180ddc443: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4533;

    // 0x180ddc4e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x64;
    *(uint8_t*)0x7fff001fedb6 = 0x66;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0x42;
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v4708;

    // 0x180ddc4fb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4748;

    // 0x180ddc508: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4772;

    // 0x180ddc536: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4668;

    // 0x180ddc570: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0xb7;
    *(uint8_t*)0x7fff001fedbd = 0x5e;
    *(uint8_t*)0x7fff001fedbc = 0xf2;
    *(uint8_t*)0x7fff001fedbb = 0x10;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v4900;

    // 0x180ddc5a5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4964;

    // 0x180ddc5b3: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x22;
    *(uint8_t*)0x7fff001fed96 = 0xbc;
    *(uint8_t*)0x7fff001fed95 = 0x75;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xb9;
    *(uint8_t*)0x7fff001fed92 = 0x2c;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v4993;

    // 0x180ddc69b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5261;

    // 0x180ddc6e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x180ddc6fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5368;

    // 0x180ddc752: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x2c;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0x83;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x2a;
    *(uint8_t*)0x7fff001fedca = 0xbc;
    *(uint8_t*)0x7fff001fedc9 = 0xb0;
    *(uint64_t*)0x7fff001fedc8 = v3787;

    // 0x180ddc756: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6c21610c4d8dd509;

    // 0x180ddc759: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ddc769: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6c21610c4d8dd50a;

    // 0x180ddc874: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5826;

    // 0x180ddc890: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5856;

    // 0x180ddc8c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v5942;

    // 0x180ddc8dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v5972;

    // 0x180ddc9a0: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v6203;

    // 0x180ddc9a3: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6193;

    // 0x180ddc9bf: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t408;
    *(uint8_t*)0x7fff001fee7e = t409;
    *(uint8_t*)0x7fff001fee7d = t410;
    *(uint8_t*)0x7fff001fee7c = t411;
    *(uint8_t*)0x7fff001fee7b = t412;
    *(uint8_t*)0x7fff001fee7a = t413;
    *(uint8_t*)0x7fff001fee79 = t414;
    *(uint64_t*)0x7fff001fee78 = v6243;

    // 0x180ddc9d8: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t415;
    *(uint8_t*)0x7fff001feebe = t416;
    *(uint8_t*)0x7fff001feebd = t417;
    *(uint8_t*)0x7fff001feebc = t418;
    *(uint8_t*)0x7fff001feebb = t419;
    *(uint8_t*)0x7fff001feeba = t420;
    *(uint8_t*)0x7fff001feeb9 = t421;
    *(uint64_t*)0x7fff001feeb8 = v6278;

    // 0x180ddca04: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t422;
    *(uint8_t*)0x7fff001feec6 = t423;
    *(uint8_t*)0x7fff001feec5 = t424;
    *(uint8_t*)0x7fff001feec4 = t425;
    *(uint8_t*)0x7fff001feec3 = t426;
    *(uint8_t*)0x7fff001feec2 = t427;
    *(uint8_t*)0x7fff001feec1 = t428;
    *(uint64_t*)0x7fff001feec0 = v6330;

    // 0x180ddca53: mov qword ptr [r10 + 0xc0], r8
    *(uint64_t*)0x7fff001fef00 = v6422;

    // 0x180ddca88: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
    *(uint64_t*)0x7fff001fef08 = v6478;

    // 0x180ddcb11: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v6636;

    // 0x180ddcb35: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t443;
    *(uint8_t*)0x7fff001fefe6 = t444;
    *(uint8_t*)0x7fff001fefe5 = t445;
    *(uint8_t*)0x7fff001fefe4 = t446;
    *(uint8_t*)0x7fff001fefe3 = t447;
    *(uint8_t*)0x7fff001fefe2 = t448;
    *(uint8_t*)0x7fff001fefe1 = t449;
    *(uint64_t*)0x7fff001fefe0 = v6691;

    // 0x180ddcb69: mov qword ptr [r10 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t450;
    *(uint8_t*)0x7fff001fefee = t451;
    *(uint8_t*)0x7fff001fefed = t452;
    *(uint8_t*)0x7fff001fefec = t453;
    *(uint8_t*)0x7fff001fefeb = t454;
    *(uint8_t*)0x7fff001fefea = t455;
    *(uint8_t*)0x7fff001fefe9 = t456;
    *(uint64_t*)0x7fff001fefe8 = v6744;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v6919;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t457;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v6645;
    *(uint8_t*)0x7fff001ff066 = v6646;
    *(uint8_t*)0x7fff001ff065 = v6647;
    *(uint8_t*)0x7fff001ff064 = v6648;
    *(uint8_t*)0x7fff001ff063 = v6649;
    *(uint8_t*)0x7fff001ff062 = v6650;
    *(uint8_t*)0x7fff001ff061 = v6651;
    *(uint8_t*)0x7fff001ff05f = v2663;
    *(uint8_t*)0x7fff001ff05e = v2664;
    *(uint8_t*)0x7fff001ff05d = v2665;
    *(uint8_t*)0x7fff001ff05c = v2666;
    *(uint8_t*)0x7fff001ff05b = v2667;
    *(uint8_t*)0x7fff001ff05a = v2668;
    *(uint8_t*)0x7fff001ff059 = v2669;
    *(uint128_t*)0x7fff001ff058 = v6945;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2633;
    *(uint8_t*)0x7fff001ff046 = v2634;
    *(uint8_t*)0x7fff001ff045 = v2635;
    *(uint8_t*)0x7fff001ff044 = v2636;
    *(uint8_t*)0x7fff001ff043 = v2637;
    *(uint8_t*)0x7fff001ff042 = v2638;
    *(uint8_t*)0x7fff001ff041 = v2639;
    *(uint8_t*)0x7fff001ff040 = v2640;
    *(uint8_t*)0x7fff001ff03f = v2622;
    *(uint8_t*)0x7fff001ff03e = v2623;
    *(uint8_t*)0x7fff001ff03d = v2624;
    *(uint8_t*)0x7fff001ff03c = v2625;
    *(uint8_t*)0x7fff001ff03b = v2626;
    *(uint8_t*)0x7fff001ff03a = v2627;
    *(uint8_t*)0x7fff001ff039 = v2628;
    *(uint128_t*)0x7fff001ff038 = v7006;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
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
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2554;
    *(uint8_t*)0x7fff001ff006 = v2555;
    *(uint8_t*)0x7fff001ff005 = v2556;
    *(uint8_t*)0x7fff001ff004 = v2557;
    *(uint8_t*)0x7fff001ff003 = v2558;
    *(uint8_t*)0x7fff001ff002 = v2559;
    *(uint8_t*)0x7fff001ff001 = v2560;
    *(uint8_t*)0x7fff001ff000 = v2561;
    *(uint8_t*)0x7fff001fefff = v2535;
    *(uint8_t*)0x7fff001feffe = v2536;
    *(uint8_t*)0x7fff001feffd = v2537;
    *(uint8_t*)0x7fff001feffc = v2538;
    *(uint8_t*)0x7fff001feffb = v2539;
    *(uint8_t*)0x7fff001feffa = v2540;
    *(uint8_t*)0x7fff001feff9 = v2541;
    *(uint128_t*)0x7fff001feff8 = v7127;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t460;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2543;
    *(uint8_t*)0x7fff001feff6 = v2544;
    *(uint8_t*)0x7fff001feff5 = v2545;
    *(uint8_t*)0x7fff001feff4 = v2546;
    *(uint8_t*)0x7fff001feff3 = v2547;
    *(uint8_t*)0x7fff001feff2 = v2548;
    *(uint8_t*)0x7fff001feff1 = v2549;
    *(uint8_t*)0x7fff001feff0 = v2550;
    *(uint8_t*)0x7fff001fefef = v3659;
    *(uint8_t*)0x7fff001fefee = v3660;
    *(uint8_t*)0x7fff001fefed = v3661;
    *(uint8_t*)0x7fff001fefec = v3662;
    *(uint8_t*)0x7fff001fefeb = v3663;
    *(uint8_t*)0x7fff001fefea = v3664;
    *(uint8_t*)0x7fff001fefe9 = v3665;
    *(uint128_t*)0x7fff001fefe8 = v7158;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2475;
    *(uint8_t*)0x7fff001fefc6 = v2476;
    *(uint8_t*)0x7fff001fefc5 = v2477;
    *(uint8_t*)0x7fff001fefc4 = v2478;
    *(uint8_t*)0x7fff001fefc3 = v2479;
    *(uint8_t*)0x7fff001fefc2 = v2480;
    *(uint8_t*)0x7fff001fefc1 = v2481;
    *(uint8_t*)0x7fff001fefbf = v2464;
    *(uint8_t*)0x7fff001fefbe = v2465;
    *(uint8_t*)0x7fff001fefbd = v2466;
    *(uint8_t*)0x7fff001fefbc = v2467;
    *(uint8_t*)0x7fff001fefbb = v2468;
    *(uint8_t*)0x7fff001fefba = v2469;
    *(uint8_t*)0x7fff001fefb9 = v2470;
    *(uint128_t*)0x7fff001fefb8 = v7249;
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
    *(bytes<0>*)<sym> = t462;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v6487;
    *(uint8_t*)0x7fff001fef96 = v6488;
    *(uint8_t*)0x7fff001fef95 = v6489;
    *(uint8_t*)0x7fff001fef94 = v6490;
    *(uint8_t*)0x7fff001fef93 = v6491;
    *(uint8_t*)0x7fff001fef92 = v6492;
    *(uint8_t*)0x7fff001fef91 = v6493;
    *(uint8_t*)0x7fff001fef8f = v6427;
    *(uint8_t*)0x7fff001fef8e = v6428;
    *(uint8_t*)0x7fff001fef8d = v6429;
    *(uint8_t*)0x7fff001fef8c = v6430;
    *(uint8_t*)0x7fff001fef8b = v6431;
    *(uint8_t*)0x7fff001fef8a = v6432;
    *(uint8_t*)0x7fff001fef89 = v6433;
    *(uint128_t*)0x7fff001fef88 = v7340;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t463;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2376;
    *(uint8_t*)0x7fff001fef86 = v2377;
    *(uint8_t*)0x7fff001fef85 = v2378;
    *(uint8_t*)0x7fff001fef84 = v2379;
    *(uint8_t*)0x7fff001fef83 = v2380;
    *(uint8_t*)0x7fff001fef82 = v2381;
    *(uint8_t*)0x7fff001fef81 = v2382;
    *(uint8_t*)0x7fff001fef7f = v2357;
    *(uint8_t*)0x7fff001fef7e = v2358;
    *(uint8_t*)0x7fff001fef7d = v2359;
    *(uint8_t*)0x7fff001fef7c = v2360;
    *(uint8_t*)0x7fff001fef7b = v2361;
    *(uint8_t*)0x7fff001fef7a = v2362;
    *(uint8_t*)0x7fff001fef79 = v2363;
    *(uint128_t*)0x7fff001fef78 = v7371;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2365;
    *(uint8_t*)0x7fff001fef76 = v2366;
    *(uint8_t*)0x7fff001fef75 = v2367;
    *(uint8_t*)0x7fff001fef74 = v2368;
    *(uint8_t*)0x7fff001fef73 = v2369;
    *(uint8_t*)0x7fff001fef72 = v2370;
    *(uint8_t*)0x7fff001fef71 = v2371;
    *(uint8_t*)0x7fff001fef70 = v2372;
    *(uint8_t*)0x7fff001fef6f = v2346;
    *(uint8_t*)0x7fff001fef6e = v2347;
    *(uint8_t*)0x7fff001fef6d = v2348;
    *(uint8_t*)0x7fff001fef6c = v2349;
    *(uint8_t*)0x7fff001fef6b = v2350;
    *(uint8_t*)0x7fff001fef6a = v2351;
    *(uint8_t*)0x7fff001fef69 = v2352;
    *(uint128_t*)0x7fff001fef68 = v7402;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t465;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2316;
    *(uint8_t*)0x7fff001fef56 = v2317;
    *(uint8_t*)0x7fff001fef55 = v2318;
    *(uint8_t*)0x7fff001fef54 = v2319;
    *(uint8_t*)0x7fff001fef53 = v2320;
    *(uint8_t*)0x7fff001fef52 = v2321;
    *(uint8_t*)0x7fff001fef51 = v2322;
    *(uint8_t*)0x7fff001fef4f = v6339;
    *(uint8_t*)0x7fff001fef4e = v6340;
    *(uint8_t*)0x7fff001fef4d = v6341;
    *(uint8_t*)0x7fff001fef4c = v6342;
    *(uint8_t*)0x7fff001fef4b = v6343;
    *(uint8_t*)0x7fff001fef4a = v6344;
    *(uint8_t*)0x7fff001fef49 = v6345;
    *(uint128_t*)0x7fff001fef48 = v7463;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t466;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v6287;
    *(uint8_t*)0x7fff001fef46 = v6288;
    *(uint8_t*)0x7fff001fef45 = v6289;
    *(uint8_t*)0x7fff001fef44 = v6290;
    *(uint8_t*)0x7fff001fef43 = v6291;
    *(uint8_t*)0x7fff001fef42 = v6292;
    *(uint8_t*)0x7fff001fef41 = v6293;
    *(uint8_t*)0x7fff001fef3f = v2275;
    *(uint8_t*)0x7fff001fef3e = v2276;
    *(uint8_t*)0x7fff001fef3d = v2277;
    *(uint8_t*)0x7fff001fef3c = v2278;
    *(uint8_t*)0x7fff001fef3b = v2279;
    *(uint8_t*)0x7fff001fef3a = v2280;
    *(uint8_t*)0x7fff001fef39 = v2281;
    *(uint128_t*)0x7fff001fef38 = v7494;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x7f;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xb6;
    *(uint128_t*)0x7fff001fef18 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t467;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v6252;
    *(uint8_t*)0x7fff001fef06 = v6253;
    *(uint8_t*)0x7fff001fef05 = v6254;
    *(uint8_t*)0x7fff001fef04 = v6255;
    *(uint8_t*)0x7fff001fef03 = v6256;
    *(uint8_t*)0x7fff001fef02 = v6257;
    *(uint8_t*)0x7fff001fef01 = v6258;
    *(uint8_t*)0x7fff001feeff = v2146;
    *(uint8_t*)0x7fff001feefe = v2147;
    *(uint8_t*)0x7fff001feefd = v2148;
    *(uint8_t*)0x7fff001feefc = v2149;
    *(uint8_t*)0x7fff001feefb = v2150;
    *(uint8_t*)0x7fff001feefa = v2151;
    *(uint8_t*)0x7fff001feef9 = v2152;
    *(uint128_t*)0x7fff001feef8 = v7615;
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
    *(uint128_t*)0x7fff001feed8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t468;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v6217;
    *(uint8_t*)0x7fff001feed6 = v6218;
    *(uint8_t*)0x7fff001feed5 = v6219;
    *(uint8_t*)0x7fff001feed4 = v6220;
    *(uint8_t*)0x7fff001feed3 = v6221;
    *(uint8_t*)0x7fff001feed2 = v6222;
    *(uint8_t*)0x7fff001feed1 = v6223;
    *(uint8_t*)0x7fff001feecf = v6206;
    *(uint8_t*)0x7fff001feece = v6207;
    *(uint8_t*)0x7fff001feecd = v6208;
    *(uint8_t*)0x7fff001feecc = v6209;
    *(uint8_t*)0x7fff001feecb = v6210;
    *(uint8_t*)0x7fff001feeca = v6211;
    *(uint8_t*)0x7fff001feec9 = v6212;
    *(uint128_t*)0x7fff001feec8 = v7706;

    // 0x181218d7e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feecf = t469;
    *(uint8_t*)0x7fff001feece = t470;
    *(uint8_t*)0x7fff001feecd = t471;
    *(uint8_t*)0x7fff001feecc = t472;
    *(uint8_t*)0x7fff001feecb = t473;
    *(uint8_t*)0x7fff001feeca = t474;
    *(uint8_t*)0x7fff001feec9 = t475;
    *(uint64_t*)0x7fff001feec8 = v7761;

    // 0x181218d8f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = t476;
    *(uint8_t*)0x7fff001ff06e = t477;
    *(uint8_t*)0x7fff001ff06d = t478;
    *(uint8_t*)0x7fff001ff06c = t479;
    *(uint8_t*)0x7fff001ff06b = t480;
    *(uint8_t*)0x7fff001ff06a = t481;
    *(uint8_t*)0x7fff001ff069 = t482;
    *(uint64_t*)0x7fff001ff068 = v7782;

    // 0x180d81611: push rbp
    *(uint8_t*)0x7fff001feeb7 = t483;
    *(uint8_t*)0x7fff001feeb6 = t484;
    *(uint8_t*)0x7fff001feeb5 = t485;
    *(uint8_t*)0x7fff001feeb4 = t486;
    *(uint8_t*)0x7fff001feeb3 = t487;
    *(uint8_t*)0x7fff001feeb2 = t488;
    *(uint8_t*)0x7fff001feeb1 = t489;
    *(uint64_t*)0x7fff001feeb0 = v6915;

    // 0x180d8174a: cmp r10, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x180d81751: and esi, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x180d81763: cmp rax, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x180d81769: and eax, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x180d8187a: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x6f12256752730bf;

    // 0x180d818ee: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v8651;

    // 0x180d818ff: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v8689;

    // 0x180d8191b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff067 = t508;
    *(uint8_t*)0x7fff001ff066 = t509;
    *(uint8_t*)0x7fff001ff065 = t510;
    *(uint8_t*)0x7fff001ff064 = t511;
    *(uint8_t*)0x7fff001ff063 = t512;
    *(uint8_t*)0x7fff001ff062 = t513;
    *(uint8_t*)0x7fff001ff061 = t514;
    *(uint64_t*)0x7fff001ff060 = v8722;

    // 0x1803a15c4: call 0x180390039
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x3a;
    *(uint8_t*)0x7fff001feec1 = 0x15;
    *(uint64_t*)0x7fff001feec0 = 0x1803a15c9;
```
