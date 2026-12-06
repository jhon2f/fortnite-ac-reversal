# Devirtualized pseudocode — chain driver_1403e21e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e21e7` |
| seed | `0xb6876cad66903f27` |
| insns_emulated | `3661` |
| expected_insns | `1135` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbf64aef43f9f4e9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1068 |
| raw mem_writes | 6113 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1202 |
| constant-only writes after fold  | 1202 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 661 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0xbf64aef43f9f3b5e
   rcx = 0x0
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbf64aef43f9f4ea0
```

## CSE common sub-expressions

```
    t1 = (v2983 ^ v2981)
    t2 = (v2985 * v2981)
    t3 = (v2996 >> 0x3c)
    t4 = (v3005 >> 0x20)
    t5 = (v3007 >> (zext<64>(extract<7:0>(v2998)) & 0x3f))
    t6 = (v3014 ^ v2992)
    t7 = (v3040 * v2981)
    t8 = (v3053 ^ v3051)
    t9 = (v3055 * v3051)
   t10 = (v3066 >> 0x3c)
   t11 = (v3075 >> 0x20)
   t12 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t13 = (v3084 ^ v3062)
   t14 = (v3091 * v3051)
   t15 = (v3098 ^ v3047)
   t16 = (v3111 ^ v3102)
   t17 = (v3135 ^ v3120)
   t18 = (v3137 * v3120)
   t19 = (v3148 >> 0x3c)
   t20 = (v3157 >> 0x20)
   t21 = (v3159 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t22 = (v3166 ^ v3144)
   t23 = (v3173 * v3120)
   t24 = (v3180 ^ v3109)
   t25 = (v3202 ^ v3184)
   t26 = (v3204 | v3113)
   t27 = concat(0x0, ((v3223 == 1) ? 0x1 : 0x0))
   t28 = (v3229 ^ v3227)
   t29 = (v3231 * v3227)
   t30 = (v3242 >> 0x3c)
   t31 = (v3251 >> 0x20)
   t32 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t33 = (v3260 ^ v3238)
   t34 = (v3267 * v3227)
   t35 = (v3274 ^ v3109)
   t36 = concat(0x0, ((v3293 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3299)
   t38 = zext<?>(v3322)
   t39 = zext<?>(v3325)
   t40 = zext<?>(v3333)
   t41 = zext<?>(v3342)
   t42 = zext<?>(v3347)
   t43 = (v3356 >> 0x1e)
   t44 = (v3365 >> 0x1e)
   t45 = zext<?>(v3374)
   t46 = zext<?>(v3384)
   t47 = zext<?>(v3387)
   t48 = zext<?>(v3395)
   t49 = zext<?>(v3403)
   t50 = (v3411 >> 0x1f)
   t51 = zext<?>(v3420)
   t52 = zext<?>(v3423)
   t53 = (v3431 >> 0x1f)
   t54 = zext<?>(v3440)
   t55 = concat(0x0, (((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v3483)
   t58 = zext<?>(v3494)
   t59 = zext<?>(v3502)
   t60 = zext<?>(v3511)
   t61 = zext<?>(v3520)
   t62 = (v3512 << 0x1f)
   t63 = (v3404 | v3528)
   t64 = (v3553 >> 0x3d)
   t65 = (v3573 >> 0x3d)
   t66 = zext<?>(v3582)
   t67 = (v3318 >> 0x3e)
   t68 = (v3320 >> 0x3e)
   t69 = concat(extract<63:8>(v3424), (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v3614)
   t71 = concat(extract<63:8>(v3615), ((v3628 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, ((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, (((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)) | (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v3521), (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3656)
   t76 = zext<?>(v3665)
   t77 = concat(extract<63:8>(v3666), ((v3679 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, ((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, (((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) | (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, ((((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) | (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3582)))
   t81 = concat(extract<63:8>(v3597), (extract<7:0>(v3597) + extract<7:0>(v3590)))
   t82 = concat(extract<63:8>(v3597), ((extract<7:0>(v3597) + extract<7:0>(v3590)) + (((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)) | (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))))
   t83 = concat(extract<63:8>(v3597), (((extract<7:0>(v3597) + extract<7:0>(v3590)) + (((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)) | (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))) - ((((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) | (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3582))))
   t84 = (v3729 & v3535)
   t85 = zext<?>(v3739)
   t86 = (v3740 << 0x3e)
   t87 = (v3731 | v3742)
   t88 = (v3767 * v3300)
   t89 = (v3784 * v3769)
   t90 = (v3786 - v3749)
   t91 = (v3809 + v3790)
   t92 = (v5508 ^ v5506)
   t93 = (v5510 * v5506)
   t94 = (v5521 >> 0x3c)
   t95 = (v5530 >> 0x20)
   t96 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
   t97 = (v5539 ^ v5517)
   t98 = (v5553 * v5506)
   t99 = (v5595 ^ v3109)
  t100 = (v5849 + v5606)
  t101 = (v5851 * v3300)
  t102 = (v5887 - v5859)
  t103 = (v5897 + v5859)
  t104 = (v6030 - v6022)
  t105 = (v6040 + v6032)
  t106 = (v6050 + v6022)
  t107 = (v6066 ^ v6062)
  t108 = (v6068 * v6062)
  t109 = (v6079 >> 0x3c)
  t110 = (v6088 >> 0x20)
  t111 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
  t112 = (v6106 ^ v6104)
  t113 = (v6110 * v6104)
  t114 = (v6121 >> 0x3c)
  t115 = (v6130 >> 0x20)
  t116 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
  t117 = (v6097 ^ v6075)
  t118 = (v6146 * v6062)
  t119 = (v6139 ^ v6117)
  t120 = (v6157 * v6104)
  t121 = (v6153 ^ v6164)
  t122 = (v6175 ^ v6168)
  t123 = (v6186 ^ v6184)
  t124 = (v6188 * v6184)
  t125 = (v6199 >> 0x3c)
  t126 = (v6208 >> 0x20)
  t127 = (v6210 >> (zext<64>(extract<7:0>(v6201)) & 0x3f))
  t128 = (v6217 ^ v6195)
  t129 = (v6224 * v6184)
  t130 = (v6231 ^ v6164)
  t131 = (v6242 ^ v6235)
  t132 = (v6253 ^ v6251)
  t133 = (v6255 * v6251)
  t134 = (v6266 >> 0x3c)
  t135 = (v6275 >> 0x20)
  t136 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
  t137 = (v6244 | v6177)
  t138 = (v6284 ^ v6262)
  t139 = (v6298 * v6251)
  t140 = (v6305 ^ v6164)
  t141 = (v6316 ^ v6309)
  t142 = (v6338 - v6054)
  t143 = (v6318 | v6291)
  t144 = concat(0x0, ((v6370 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6376)
  t146 = (v6397 ^ v6395)
  t147 = (v6399 * v6395)
  t148 = (v6410 >> 0x3c)
  t149 = (v6419 >> 0x20)
  t150 = (v6421 >> (zext<64>(extract<7:0>(v6412)) & 0x3f))
  t151 = (v6428 ^ v6406)
  t152 = (v6435 * v6395)
  t153 = (v6442 ^ v6164)
  t154 = (v6464 - v6054)
  t155 = (v6466 - v6361)
  t156 = (v6482 + v6474)
  t157 = (v6496 ^ v6492)
  t158 = (v6498 * v6492)
  t159 = (v6509 >> 0x3c)
  t160 = (v6518 >> 0x20)
  t161 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t162 = (v6108 ^ v6534)
  t163 = (v6536 * v6534)
  t164 = (v6547 >> 0x3c)
  t165 = (v6556 >> 0x20)
  t166 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t167 = (v6527 ^ v6505)
  t168 = (v6572 * v6492)
  t169 = (v6565 ^ v6543)
  t170 = (v6583 * v6534)
  t171 = (v6590 ^ v6579)
  t172 = (v6601 ^ v6594)
  t173 = (v6612 ^ v6610)
  t174 = (v6614 * v6610)
  t175 = (v6625 >> 0x3c)
  t176 = (v6634 >> 0x20)
  t177 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t178 = (v6643 ^ v6621)
  t179 = (v6650 * v6610)
  t180 = (v6657 ^ v6579)
  t181 = (v6668 ^ v6661)
  t182 = (v6679 ^ v6677)
  t183 = (v6681 * v6677)
  t184 = (v6692 >> 0x3c)
  t185 = (v6701 >> 0x20)
  t186 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
  t187 = (v6670 | v6603)
  t188 = (v6710 ^ v6688)
  t189 = (v6724 * v6677)
  t190 = (v6731 ^ v6579)
  t191 = (v6742 ^ v6735)
  t192 = (v6484 * v6377)
  t193 = (v6361 + v6751)
  t194 = (v6766 + v6054)
  t195 = (v6776 - v6768)
  t196 = (v6744 | v6717)
  t197 = concat(0x0, ((v6808 == 1) ? 0x1 : 0x0))
  t198 = (v6494 ^ v6821)
  t199 = (v6823 * v6821)
  t200 = (v6834 >> 0x3c)
  t201 = (v6843 >> 0x20)
  t202 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t203 = (v6852 ^ v6830)
  t204 = (v6859 * v6821)
  t205 = (v6866 ^ v6579)
  t206 = (v6888 - v6054)
  t207 = (v6890 - v6361)
  t208 = (v6898 - v6751)
  t209 = (v6922 + v6914)
  t210 = (v6768 + v5012)
  t211 = (v6948 + v6940)
  t212 = (v6981 * v3769)
  t213 = (v6983 + v3749)
  t214 = (v6995 + v6997)
  t215 = (v6987 + v7003)
  t216 = (v7015 - v7003)
  t217 = (v7035 + v6995)
  t218 = (v7037 - v7003)
  t219 = (v7045 - v7031)
  t220 = (v7031 + v7063)
  t221 = (v7007 + v7067)
  t222 = (v7027 - v7067)
  t223 = (v7115 - v7003)
  t224 = (v7123 - v7031)
  t225 = (v7131 - v7069)
  t226 = (v7079 * v7147)
  t227 = (v7071 + v7149)
  t228 = (v7139 - v7149)
  t229 = -(v7213)
  t230 = (v7223 + v7213)
  t231 = -(v7227)
  t232 = (v7235 * v7147)
  t233 = (v7247 - v7227)
  t234 = (v7227 + v7243)
  t235 = (v7249 - v7243)
  t236 = (v7298 | v7061)
  t237 = (v7316 | v7300)
  t238 = (v7029 | v3300)
  t239 = (v7330 | v7323)
  t240 = (v7344 - v7346)
  t241 = (v7348 * v7337)
  t242 = (v7356 + v7346)
  t243 = (v7370 - v7379)
  t244 = (v7389 + v7381)
  t245 = (v7391 * v7300)
  t246 = (v7399 + v7379)
  t247 = -(v7403)
  t248 = (v7734 - v7741)
  t249 = (v7751 + v7743)
  t250 = (v7763 + v7741)
  t251 = (v7775 - v7767)
  t252 = (v7802 + v7804)
  t253 = (v7825 - v7806)
  t254 = (v7841 * v3300)
  t255 = (v7847 + v7843)
  t256 = (v7843 - v7857)
  t257 = (v7869 + v7861)
  t258 = (v7993 * v8009)
  t259 = (v7985 + v8011)
  t260 = (v8001 - v8011)
  t261 = (v8031 + v8023)
  t262 = (v8077 - v7767)
  t263 = (v8083 + v8068)
  t264 = (v8091 - v8099)
  t265 = (v8109 + v8101)
  t266 = (v8079 - v7767)
  t267 = (v8123 - v8099)
  t268 = (v8131 - v8119)
  t269 = (v8147 + v8139)
  t270 = -(v7767)
  t271 = (v7767 + v8099)
  t272 = (v8159 - v8099)
  t273 = (v8167 + v8119)
  t274 = (v8169 - v8119)
  t275 = (v8149 * v8009)
  t276 = (v8177 + v8193)
  t277 = (v8185 - v8193)
  t278 = (v8236 + v7835)
  t279 = (v8246 - v8238)
  t280 = (v8258 + v8248)
  t281 = (v8268 - v8256)
  t282 = (v8260 * v8009)
  t283 = (v8270 - v8278)
  t284 = (v8290 + v8282)
  t285 = (v7835 + v7806)
  t286 = (v8300 + v8278)
  t287 = (v8316 + v8308)
  t288 = (v8380 * v3300)
  t289 = (v7861 - v7879)
  t290 = (v8394 + v8386)
  t291 = (v8386 - v8404)
  t292 = (v8416 + v8408)
  t293 = (v8418 * v8009)
  t294 = (v8408 - v8426)
  t295 = (v8438 + v8430)
  t296 = (v8460 + v8452)
  t297 = (v8382 + v3924)
  t298 = (v8474 + v7857)
  t299 = (v8482 + v7879)
  t300 = (v8490 + v8404)
  t301 = (v8498 + v8426)
  t302 = (v8530 + v8522)
  t303 = (v8532 + v6962)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2946)
  t389 = extract<55:48>(v2946)
  t390 = extract<47:40>(v2946)
  t391 = extract<39:32>(v2946)
  t392 = extract<31:24>(v2946)
  t393 = extract<23:16>(v2946)
  t394 = extract<15:8>(v2946)
  t395 = extract<63:56>(v3109)
  t396 = extract<55:48>(v3109)
  t397 = extract<47:40>(v3109)
  t398 = extract<39:32>(v3109)
  t399 = extract<31:24>(v3109)
  t400 = extract<23:16>(v3109)
  t401 = extract<15:8>(v3109)
  t402 = (v3278 - v3285)
  t403 = (extract<31:0>(v3297) & extract<31:0>(v3225))
  t404 = extract<63:56>(v3300)
  t405 = extract<55:48>(v3300)
  t406 = extract<47:40>(v3300)
  t407 = extract<39:32>(v3300)
  t408 = extract<31:24>(v3299)
  t409 = extract<23:16>(v3299)
  t410 = extract<15:8>(v3299)
  t411 = extract<31:0>(v3320)
  t412 = (v3322 & extract<31:0>(v3318))
  t413 = (v3325 + v3325)
  t414 = extract<31:0>((v3320 + v3318))
  t415 = (v3342 - v3333)
  t416 = (extract<31:0>(v3367) & extract<31:0>(v3358))
  t417 = (v3384 & 0x7fffffff)
  t418 = (v3342 & 0x7fffffff)
  t419 = (v3347 & 0x7fffffff)
  t420 = extract<31:0>(v3413)
  t421 = (v3420 & 0x7fffffff)
  t422 = (extract<31:0>(v3413) + extract<31:0>(v3433))
  t423 = (v3387 - v3395)
  t424 = (v3403 - v3395)
  t425 = (v3440 + extract<31:0>(v3464))
  t426 = (v3483 & 0x7fffffff)
  t427 = (v3483 - v3374)
  t428 = (v3502 - extract<31:0>(v3481))
  t429 = (0x7fffffff & v3511)
  t430 = extract<63:56>(v3318)
  t431 = extract<55:48>(v3318)
  t432 = extract<47:40>(v3318)
  t433 = extract<39:32>(v3318)
  t434 = extract<31:24>(v3318)
  t435 = extract<23:16>(v3318)
  t436 = extract<15:8>(v3318)
  t437 = extract<63:56>(v3320)
  t438 = extract<55:48>(v3320)
  t439 = extract<47:40>(v3320)
  t440 = extract<39:32>(v3320)
  t441 = extract<31:24>(v3320)
  t442 = extract<23:16>(v3320)
  t443 = extract<15:8>(v3320)
  t444 = (extract<31:0>(v3575) & extract<31:0>(v3555))
  t445 = (v3423 - v3494)
  t446 = (extract<31:0>(v3433) + extract<31:0>(v3464))
  t447 = (v3614 & 0x7fffffff)
  t448 = (v3520 - v3494)
  t449 = (v3374 + extract<31:0>(v3481))
  t450 = -(v3656)
  t451 = (v3665 & 0x7fffffff)
  t452 = (((extract<7:0>(v3597) + extract<7:0>(v3590)) + (((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)) | (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))) - ((((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) | (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3582)))
  t453 = zext<?>(v3738)
  t454 = extract<63:56>(v3749)
  t455 = extract<55:48>(v3749)
  t456 = extract<47:40>(v3749)
  t457 = extract<39:32>(v3749)
  t458 = extract<31:24>(v3749)
  t459 = extract<23:16>(v3749)
  t460 = extract<15:8>(v3749)
  t461 = extract<63:56>(v3769)
  t462 = extract<55:48>(v3769)
  t463 = extract<47:40>(v3769)
  t464 = extract<39:32>(v3769)
  t465 = extract<31:24>(v3769)
  t466 = extract<23:16>(v3769)
  t467 = extract<15:8>(v3769)
  t468 = extract<63:56>(v3790)
  t469 = extract<55:48>(v3790)
  t470 = extract<47:40>(v3790)
  t471 = extract<39:32>(v3790)
  t472 = extract<31:24>(v3790)
  t473 = extract<23:16>(v3790)
  t474 = extract<15:8>(v3790)
  t475 = extract<63:56>(v3811)
  t476 = extract<55:48>(v3811)
  t477 = extract<47:40>(v3811)
  t478 = extract<39:32>(v3811)
  t479 = extract<31:24>(v3811)
  t480 = extract<23:16>(v3811)
  t481 = extract<15:8>(v3811)
  t482 = extract<63:56>(v5025)
  t483 = extract<55:48>(v5025)
  t484 = extract<47:40>(v5025)
  t485 = extract<39:32>(v5025)
  t486 = extract<31:24>(v5025)
  t487 = extract<23:16>(v5025)
  t488 = extract<15:8>(v5025)
  t489 = extract<63:56>(v5038)
  t490 = extract<55:48>(v5038)
  t491 = extract<47:40>(v5038)
  t492 = extract<39:32>(v5038)
  t493 = extract<31:24>(v5038)
  t494 = extract<23:16>(v5038)
  t495 = extract<15:8>(v5038)
  t496 = extract<63:56>(v5051)
  t497 = extract<55:48>(v5051)
  t498 = extract<47:40>(v5051)
  t499 = extract<39:32>(v5051)
  t500 = extract<31:24>(v5051)
  t501 = extract<23:16>(v5051)
  t502 = extract<15:8>(v5051)
  t503 = extract<63:56>(v5064)
  t504 = extract<55:48>(v5064)
  t505 = extract<47:40>(v5064)
  t506 = extract<39:32>(v5064)
  t507 = extract<31:24>(v5064)
  t508 = extract<23:16>(v5064)
  t509 = extract<15:8>(v5064)
  t510 = extract<63:56>(v5077)
  t511 = extract<55:48>(v5077)
  t512 = extract<47:40>(v5077)
  t513 = extract<39:32>(v5077)
  t514 = extract<31:24>(v5077)
  t515 = extract<23:16>(v5077)
  t516 = extract<15:8>(v5077)
  t517 = extract<63:56>(v5599)
  t518 = extract<55:48>(v5599)
  t519 = extract<47:40>(v5599)
  t520 = extract<39:32>(v5599)
  t521 = extract<31:24>(v5599)
  t522 = extract<23:16>(v5599)
  t523 = extract<15:8>(v5599)
  t524 = (extract<31:0>(v6374) & 0x1)
  t525 = extract<63:56>(v6377)
  t526 = extract<55:48>(v6377)
  t527 = extract<47:40>(v6377)
  t528 = extract<39:32>(v6377)
  t529 = extract<31:24>(v6376)
  t530 = extract<23:16>(v6376)
  t531 = extract<15:8>(v6376)
  t532 = extract<63:56>(v6446)
  t533 = extract<55:48>(v6446)
  t534 = extract<47:40>(v6446)
  t535 = extract<39:32>(v6446)
  t536 = extract<31:24>(v6446)
  t537 = extract<23:16>(v6446)
  t538 = extract<15:8>(v6446)
  t539 = extract<63:56>(v6870)
  t540 = extract<55:48>(v6870)
  t541 = extract<47:40>(v6870)
  t542 = extract<39:32>(v6870)
  t543 = extract<31:24>(v6870)
  t544 = extract<23:16>(v6870)
  t545 = extract<15:8>(v6870)
  t546 = extract<63:56>(v6962)
  t547 = extract<55:48>(v6962)
  t548 = extract<47:40>(v6962)
  t549 = extract<39:32>(v6962)
  t550 = extract<31:24>(v6962)
  t551 = extract<23:16>(v6962)
  t552 = extract<15:8>(v6962)
  t553 = extract<63:56>(v7279)
  t554 = extract<55:48>(v7279)
  t555 = extract<47:40>(v7279)
  t556 = extract<39:32>(v7279)
  t557 = extract<31:24>(v7279)
  t558 = extract<23:16>(v7279)
  t559 = extract<15:8>(v7279)
  t560 = extract<63:56>(v7609)
  t561 = extract<55:48>(v7609)
  t562 = extract<47:40>(v7609)
  t563 = extract<39:32>(v7609)
  t564 = extract<31:24>(v7609)
  t565 = extract<23:16>(v7609)
  t566 = extract<15:8>(v7609)
  t567 = extract<63:56>(v7197)
  t568 = extract<55:48>(v7197)
  t569 = extract<47:40>(v7197)
  t570 = extract<39:32>(v7197)
  t571 = extract<31:24>(v7197)
  t572 = extract<23:16>(v7197)
  t573 = extract<15:8>(v7197)
  t574 = extract<63:56>(v7633)
  t575 = extract<55:48>(v7633)
  t576 = extract<47:40>(v7633)
  t577 = extract<39:32>(v7633)
  t578 = extract<31:24>(v7633)
  t579 = extract<23:16>(v7633)
  t580 = extract<15:8>(v7633)
  t581 = extract<63:56>(v7360)
  t582 = extract<55:48>(v7360)
  t583 = extract<47:40>(v7360)
  t584 = extract<39:32>(v7360)
  t585 = extract<31:24>(v7360)
  t586 = extract<23:16>(v7360)
  t587 = extract<15:8>(v7360)
  t588 = extract<63:56>(v7713)
  t589 = extract<55:48>(v7713)
  t590 = extract<47:40>(v7713)
  t591 = extract<39:32>(v7713)
  t592 = extract<31:24>(v7713)
  t593 = extract<23:16>(v7713)
  t594 = extract<15:8>(v7713)
  t595 = extract<63:56>(v7787)
  t596 = extract<55:48>(v7787)
  t597 = extract<47:40>(v7787)
  t598 = extract<39:32>(v7787)
  t599 = extract<31:24>(v7787)
  t600 = extract<23:16>(v7787)
  t601 = extract<15:8>(v7787)
  t602 = extract<63:56>(v7806)
  t603 = extract<55:48>(v7806)
  t604 = extract<47:40>(v7806)
  t605 = extract<39:32>(v7806)
  t606 = extract<31:24>(v7806)
  t607 = extract<23:16>(v7806)
  t608 = extract<15:8>(v7806)
  t609 = extract<63:56>(v8045)
  t610 = extract<55:48>(v8045)
  t611 = extract<47:40>(v8045)
  t612 = extract<39:32>(v8045)
  t613 = extract<31:24>(v8045)
  t614 = extract<23:16>(v8045)
  t615 = extract<15:8>(v8045)
  t616 = extract<63:56>(v8217)
  t617 = extract<55:48>(v8217)
  t618 = extract<47:40>(v8217)
  t619 = extract<39:32>(v8217)
  t620 = extract<31:24>(v8217)
  t621 = extract<23:16>(v8217)
  t622 = extract<15:8>(v8217)
  t623 = extract<63:56>(v8332)
  t624 = extract<55:48>(v8332)
  t625 = extract<47:40>(v8332)
  t626 = extract<39:32>(v8332)
  t627 = extract<31:24>(v8332)
  t628 = extract<23:16>(v8332)
  t629 = extract<15:8>(v8332)
  t630 = extract<7:0>(v8608)
  t631 = (0x2 * extract<7:0>(v8608))
  t632 = (0x3 * extract<7:0>(v8608))
  t633 = (0x4 * extract<7:0>(v8608))
  t634 = (0x5 * extract<7:0>(v8608))
  t635 = (0x6 * extract<7:0>(v8608))
  t636 = (0x7 * extract<7:0>(v8608))
  t637 = (0x8 * extract<7:0>(v8608))
  t638 = (0x9 * extract<7:0>(v8608))
  t639 = (0xa * extract<7:0>(v8608))
  t640 = (0xb * extract<7:0>(v8608))
  t641 = (0xc * extract<7:0>(v8608))
  t642 = (0xd * extract<7:0>(v8608))
  t643 = (0xe * extract<7:0>(v8608))
  t644 = (0xf * extract<7:0>(v8608))
  t645 = (0x10 * extract<7:0>(v8608))
  t646 = (0x11 * extract<7:0>(v8608))
  t647 = (0x12 * extract<7:0>(v8608))
  t648 = (0x13 * extract<7:0>(v8608))
  t649 = (0x14 * extract<7:0>(v8608))
  t650 = (0x15 * extract<7:0>(v8608))
  t651 = (0x16 * extract<7:0>(v8608))
  t652 = (0x17 * extract<7:0>(v8608))
  t653 = (0x18 * extract<7:0>(v8608))
  t654 = (0x19 * extract<7:0>(v8608))
  t655 = (0x1a * extract<7:0>(v8608))
  t656 = (0x1b * extract<7:0>(v8608))
  t657 = (0x1c * extract<7:0>(v8608))
  t658 = (0x1d * extract<7:0>(v8608))
  t659 = (0x1e * extract<7:0>(v8608))
  t660 = (0x1f * extract<7:0>(v8608))
  t661 = (0x20 * extract<7:0>(v8608))
  t662 = (0x21 * extract<7:0>(v8608))
  t663 = (0x22 * extract<7:0>(v8608))
  t664 = (0x23 * extract<7:0>(v8608))
  t665 = (0x24 * extract<7:0>(v8608))
  t666 = (0x25 * extract<7:0>(v8608))
  t667 = (0x26 * extract<7:0>(v8608))
  t668 = (0x27 * extract<7:0>(v8608))
  t669 = (0x28 * extract<7:0>(v8608))
  t670 = (0x29 * extract<7:0>(v8608))
  t671 = (0x2a * extract<7:0>(v8608))
  t672 = (0x2b * extract<7:0>(v8608))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420fafa0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141600905: mov rbp, rsp
    rbp = v2770;

    // 0x14160090f: mov rdx, r12
    rdx = v2673;

    // 0x141600912: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14160091a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14160094b: mov rcx, rax
    rcx = v2820;

    // 0x141600951: mov r10, rsi
    r10 = v2811;

    // 0x14160099f: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1416009bc: imul rdi, rsi
    rdi = v2864;

    // 0x1416009cd: mov r8, r9
    r8 = v2946;

    // 0x1416009d0: xor r8, rsi
    r8 = t1;

    // 0x1416009d3: imul r8, rsi
    r8 = t2;

    // 0x1416009d7: mov rcx, r8
    rcx = v2992;

    // 0x1416009da: shr rcx, 0x3c
    rcx = t3;

    // 0x1416009de: mov rax, r8
    rax = v2992;

    // 0x1416009e1: shr rax, 0x20
    rax = t4;

    // 0x1416009e5: shr rax, cl
    rax = t5;

    // 0x1416009ef: xor rax, r8
    rax = t6;

    // 0x1416009f2: imul rax, rsi
    rax = t7;

    // 0x141600a00: mov rdi, r9
    rdi = v2946;

    // 0x141600a03: xor rdi, rsi
    rdi = t8;

    // 0x141600a06: imul rdi, rsi
    rdi = t9;

    // 0x141600a0a: mov rcx, rdi
    rcx = v3062;

    // 0x141600a0d: shr rcx, 0x3c
    rcx = t10;

    // 0x141600a11: mov r8, rdi
    r8 = v3062;

    // 0x141600a14: shr r8, 0x20
    r8 = t11;

    // 0x141600a18: shr r8, cl
    r8 = t12;

    // 0x141600a1b: xor r8, rdi
    r8 = t13;

    // 0x141600a1e: imul r8, rsi
    r8 = t14;

    // 0x141600a22: xor r8, rax
    r8 = t15;

    // 0x141600a25: mov r10, rax
    r10 = v3047;

    // 0x141600a32: xor rdi, r8
    rdi = t16;

    // 0x141600a3f: mov rax, r9
    rax = v2946;

    // 0x141600a46: mov r8, r9
    r8 = v2946;

    // 0x141600a49: xor r8, rsi
    r8 = t17;

    // 0x141600a4c: imul r8, rsi
    r8 = t18;

    // 0x141600a50: mov rcx, r8
    rcx = v3144;

    // 0x141600a53: shr rcx, 0x3c
    rcx = t19;

    // 0x141600a57: mov r9, r8
    r9 = v3144;

    // 0x141600a5a: shr r9, 0x20
    r9 = t20;

    // 0x141600a5e: shr r9, cl
    r9 = t21;

    // 0x141600a61: xor r9, r8
    r9 = t22;

    // 0x141600a64: imul r9, rsi
    r9 = t23;

    // 0x141600a68: xor r9, r10
    r9 = t24;

    // 0x141600a79: xor rcx, r9
    rcx = t25;

    // 0x141600a7e: or rcx, rdi
    rcx = t26;

    // 0x141600a81: sete sil
    rsi = t27;

    // 0x141600a8f: mov r8, rax
    r8 = v3122;

    // 0x141600a92: xor r8, rdi
    r8 = t28;

    // 0x141600a95: imul r8, rdi
    r8 = t29;

    // 0x141600a99: mov rcx, r8
    rcx = v3238;

    // 0x141600a9c: shr rcx, 0x3c
    rcx = t30;

    // 0x141600aa0: mov r9, r8
    r9 = v3238;

    // 0x141600aa3: shr r9, 0x20
    r9 = t31;

    // 0x141600aa7: shr r9, cl
    r9 = t32;

    // 0x141600aaa: xor r9, r8
    r9 = t33;

    // 0x141600aad: imul r9, rdi
    r9 = t34;

    // 0x141600ab1: xor r9, r10
    r9 = t35;

    // 0x141600ac6: sete al
    rax = t36;

    // 0x141600ac9: and eax, esi
    rax = t37;

    // 0x141600acf: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x141600ad7: mov r15, qword ptr [rdx + 0x120]
    r15 = v2057;

    // 0x141600ade: mov esi, r15d
    rsi = t38;

    // 0x141600ae1: and esi, r12d
    rsi = t39;

    // 0x141600ae4: add esi, esi
    rsi = t40;

    // 0x141600ae6: lea ecx, [r15 + r12]
    rcx = t41;

    // 0x141600aea: mov r11d, ecx
    r11 = t41;

    // 0x141600aed: sub ecx, esi
    rcx = t42;

    // 0x141600aef: mov rdi, r12
    rdi = v3318;

    // 0x141600af2: shr rdi, 0x1e
    rdi = t43;

    // 0x141600af6: mov rsi, r15
    rsi = v3320;

    // 0x141600af9: shr rsi, 0x1e
    rsi = t44;

    // 0x141600afd: and esi, edi
    rsi = t45;

    // 0x141600b05: mov ebx, r15d
    rbx = t46;

    // 0x141600b08: and ebx, r8d
    rbx = t47;

    // 0x141600b0b: and r11d, r8d
    r11 = t48;

    // 0x141600b0e: and ecx, r8d
    rcx = t49;

    // 0x141600b11: mov r14, r15
    r14 = v3320;

    // 0x141600b14: shr r14, 0x1f
    r14 = t50;

    // 0x141600b18: mov r10d, r14d
    r10 = t51;

    // 0x141600b1b: and r10d, r8d
    r10 = t52;

    // 0x141600b1e: mov r9, r12
    r9 = v3318;

    // 0x141600b21: shr r9, 0x1f
    r9 = t53;

    // 0x141600b25: add r14d, r9d
    r14 = t54;

    // 0x141600b2d: seta dil
    rdi = t55;

    // 0x141600b36: seta bl
    rbx = t56;

    // 0x141600b39: add r14d, edi
    r14 = t57;

    // 0x141600b3c: mov r11d, r14d
    r11 = t57;

    // 0x141600b3f: and r11d, r8d
    r11 = t58;

    // 0x141600b42: sub r14d, esi
    r14 = t59;

    // 0x141600b45: sub r14d, ebx
    r14 = t60;

    // 0x141600b48: and r8d, r14d
    r8 = t61;

    // 0x141600b4b: shl r14, 0x1f
    r14 = t62;

    // 0x141600b4f: or rcx, r14
    rcx = t63;

    // 0x141600b59: mov r14, r12
    r14 = v3318;

    // 0x141600b5c: shr r14, 0x3d
    r14 = t64;

    // 0x141600b67: mov rax, r15
    rax = v3320;

    // 0x141600b6a: shr rax, 0x3d
    rax = t65;

    // 0x141600b6e: and eax, r14d
    rax = t66;

    // 0x141600b71: shr r12, 0x3e
    r12 = t67;

    // 0x141600b75: shr r15, 0x3e
    r15 = t68;

    // 0x141600b7c: seta r10b
    r10 = t69;

    // 0x141600b80: add r9d, edi
    r9 = t70;

    // 0x141600b8a: sete r9b
    r9 = t71;

    // 0x141600b8e: and dil, r9b
    rdi = t72;

    // 0x141600b91: or dil, r10b
    rdi = t73;

    // 0x141600b97: seta r8b
    r8 = t74;

    // 0x141600b9b: add esi, ebx
    rsi = t75;

    // 0x141600b9d: neg esi
    rsi = t76;

    // 0x141600ba5: sete sil
    rsi = t77;

    // 0x141600ba9: and bl, sil
    rbx = t78;

    // 0x141600bac: or bl, r8b
    rbx = t79;

    // 0x141600baf: add bl, al
    rbx = t80;

    // 0x141600bb1: add r15b, r12b
    r15 = t81;

    // 0x141600bb4: add r15b, dil
    r15 = t82;

    // 0x141600bb7: sub r15b, bl
    r15 = t83;

    // 0x141600bc4: and rsi, rcx
    rsi = t84;

    // 0x141600bc7: movzx ecx, r15b
    rcx = t85;

    // 0x141600bcb: shl rcx, 0x3e
    rcx = t86;

    // 0x141600bcf: or rsi, rcx
    rsi = t87;

    // 0x141600bd9: mov rcx, rsi
    rcx = v3749;

    // 0x141600bdc: imul rcx, qword ptr [rbp - 0x30]
    rcx = t88;

    // 0x141600bf2: imul rax, rcx
    rax = t89;

    // 0x141600bf6: sub rax, rsi
    rax = t90;

    // 0x141600c00: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141600c04: add rcx, rax
    rcx = t91;

    // 0x141600c18: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2796;

    // 0x141600c36: mov rax, qword ptr [rbp - 8]
    rax = v2820;

    // 0x141600c57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2794;

    // 0x141600c61: add rsi, rcx
    rsi = v3897;

    // 0x141600c6b: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x141600c79: mov r8, rdx
    r8 = v2792;

    // 0x141600caa: mov r15, rdx
    r15 = v3979;

    // 0x141600cca: mov r12, rax
    r12 = v4008;

    // 0x141600ce7: mov r11, qword ptr [r8 + 0xf0]
    r11 = v2406;

    // 0x141600cf8: mov r8, r11
    r8 = v4045;

    // 0x141600cfb: xor r8, rdi
    r8 = v4047;

    // 0x141600d02: mov rcx, r8
    rcx = v4058;

    // 0x141600d09: mov rbx, r8
    rbx = v4058;

    // 0x141600d27: mov r14, rbx
    r14 = v4104;

    // 0x141600d34: mov rdi, r11
    rdi = v4045;

    // 0x141600d37: xor rdi, rsi
    rdi = v4110;

    // 0x141600d3e: mov rcx, rdi
    rcx = v4121;

    // 0x141600d45: mov r8, rdi
    r8 = v4121;

    // 0x141600d6c: mov rbx, r9
    rbx = v3858;

    // 0x141600da0: mov r8, r11
    r8 = v4045;

    // 0x141600da3: xor r8, rdi
    r8 = v4239;

    // 0x141600daa: mov rcx, r8
    rcx = v4250;

    // 0x141600db1: mov r9, r8
    r9 = v4250;

    // 0x141600db8: shr r9, cl
    r9 = v4265;

    // 0x141600df0: mov rdi, r11
    rdi = v4045;

    // 0x141600df3: xor rdi, rsi
    rdi = v4338;

    // 0x141600dfa: mov rcx, rdi
    rcx = v4349;

    // 0x141600e01: mov r8, rdi
    r8 = v4349;

    // 0x141600e33: imul rcx, rax
    rcx = v4089;

    // 0x141600e4a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2933;

    // 0x141600e4e: imul rax, r8
    rax = v4448;

    // 0x141600e83: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4483;

    // 0x141600ea5: add r15, rdx
    r15 = v4546;

    // 0x141600edd: mov rdx, rcx
    rdx = v4616;

    // 0x141600ee5: mov rdi, r11
    rdi = v4045;

    // 0x141600eeb: mov rcx, r11
    rcx = v4045;

    // 0x141600eee: mov r10, r11
    r10 = v4045;

    // 0x141600ef8: imul rdx, r8
    rdx = v4624;

    // 0x141600f07: mov r12, rdx
    r12 = v4670;

    // 0x141600f19: add r12, rax
    r12 = v4683;

    // 0x141600f23: mov rbx, r13
    rbx = v4706;

    // 0x141600f2a: add rbx, r12
    rbx = v4698;

    // 0x141600f3e: mov r9, rbx
    r9 = v4719;

    // 0x141600f6e: mov r11, r9
    r11 = v4749;

    // 0x141600fcc: mov rdi, r10
    rdi = v4639;

    // 0x141600fcf: mov rax, r10
    rax = v4639;

    // 0x141600fe4: mov rax, qword ptr [rbp - 0x78]
    rax = v4729;

    // 0x141600ff0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x141600ff7: mov r13, qword ptr [rdx]
    r13 = v2710;

    // 0x141600ffe: mov r13, qword ptr [rdx + 0x30]
    r13 = v2050;

    // 0x141601009: mov r13, qword ptr [rdx + 0xe8]
    r13 = v2051;

    // 0x141601017: mov r13, qword ptr [rdx + 0xf8]
    r13 = v2053;

    // 0x141601022: mov r13, qword ptr [rdx + 0x150]
    r13 = v2403;

    // 0x141601030: mov r13, qword ptr [rdx + 0x170]
    r13 = v2049;

    // 0x141601045: mov r13, qword ptr [rbp - 0x58]
    r13 = v3021;

    // 0x14160104d: mov r13, rdi
    r13 = v4960;

    // 0x1416010a7: mov r9, qword ptr [rbp - 0x98]
    r9 = v3905;

    // 0x1416010bd: mov r9, qword ptr [rbp - 0x90]
    r9 = v4161;

    // 0x1416010c4: mov r9, qword ptr [r9 + r8]
    r9 = v4960;

    // 0x1416010cc: mov r9, qword ptr [rbp - 0x88]
    r9 = v4176;

    // 0x1416010d3: mov r8, qword ptr [r9 + r8]
    r8 = v4960;

    // 0x14160110c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4655;

    // 0x141601110: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4579;

    // 0x14160111b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3924;

    // 0x14160113f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2796;

    // 0x14160114c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2903;

    // 0x141601150: imul rcx, rbx
    rcx = v5392;

    // 0x141601164: mov rdx, r8
    rdx = v5368;

    // 0x141601182: add rcx, rax
    rcx = v5471;

    // 0x14160118f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4558;

    // 0x1416011a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2946;

    // 0x1416011a5: xor rsi, rdx
    rsi = t92;

    // 0x1416011a8: imul rsi, rdx
    rsi = t93;

    // 0x1416011ac: mov rcx, rsi
    rcx = v5517;

    // 0x1416011af: shr rcx, 0x3c
    rcx = t94;

    // 0x1416011b3: mov rax, rsi
    rax = v5517;

    // 0x1416011b6: shr rax, 0x20
    rax = t95;

    // 0x1416011ba: shr rax, cl
    rax = t96;

    // 0x1416011bd: xor rax, rsi
    rax = t97;

    // 0x1416011c0: mov r8, rax
    r8 = v5546;

    // 0x1416011cd: mov rdi, r13
    rdi = v5105;

    // 0x1416011d0: xor rdi, rsi
    rdi = v5555;

    // 0x1416011d7: mov rcx, rdi
    rcx = v5566;

    // 0x1416011de: mov rax, rdi
    rax = v5566;

    // 0x1416011e8: imul r8, rdx
    r8 = t98;

    // 0x1416011ec: xor r8, qword ptr [rbp - 0x68]
    r8 = t99;

    // 0x1416011f0: mov r9, r8
    r9 = v5599;

    // 0x141601208: mov rdi, r13
    rdi = v5105;

    // 0x14160120b: xor rdi, rsi
    rdi = v5630;

    // 0x141601212: mov rcx, rdi
    rcx = v5641;

    // 0x141601219: mov rdx, rdi
    rdx = v5641;

    // 0x141601237: mov rdi, r13
    rdi = v5105;

    // 0x14160123a: xor rdi, rsi
    rdi = v5688;

    // 0x141601241: mov rcx, rdi
    rcx = v5699;

    // 0x141601248: mov r8, rdi
    r8 = v5699;

    // 0x141601283: mov rdi, r13
    rdi = v5105;

    // 0x14160128d: xor rdi, rdx
    rdi = v5771;

    // 0x141601294: mov rcx, rdi
    rcx = v5793;

    // 0x14160129b: mov r8, rdi
    r8 = v5793;

    // 0x1416012c6: add rdx, r9
    rdx = t100;

    // 0x1416012c9: imul rdx, qword ptr [rbp - 0x30]
    rdx = t101;

    // 0x1416012d1: mov r14, r11
    r14 = v5402;

    // 0x1416012d4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2933;

    // 0x1416012e9: sub rax, rdx
    rax = t102;

    // 0x1416012ec: imul rax, r8
    rax = v5889;

    // 0x1416012fa: mov r11, r8
    r11 = v5915;

    // 0x141601300: mov r8, rdi
    r8 = v5919;

    // 0x14160130d: mov rdi, r13
    rdi = v5105;

    // 0x141601310: xor rdi, rsi
    rdi = v5928;

    // 0x141601317: mov rcx, rdi
    rcx = v5939;

    // 0x14160131e: mov r9, rdi
    r9 = v5939;

    // 0x141601345: add rax, rdx
    rax = t103;

    // 0x141601348: mov rcx, r9
    rcx = v6004;

    // 0x14160134b: sub rcx, rax
    rcx = t104;

    // 0x141601358: add r10, rcx
    r10 = t105;

    // 0x14160135b: imul r10, r11
    r10 = v6042;

    // 0x14160135f: add r10, rax
    r10 = t106;

    // 0x14160136c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3318;

    // 0x141601373: mov rdi, r9
    rdi = v6064;

    // 0x141601376: xor rdi, rdx
    rdi = t107;

    // 0x141601379: imul rdi, rdx
    rdi = t108;

    // 0x14160137d: mov rcx, rdi
    rcx = v6075;

    // 0x141601380: shr rcx, 0x3c
    rcx = t109;

    // 0x141601384: mov rsi, rdi
    rsi = v6075;

    // 0x141601387: shr rsi, 0x20
    rsi = t110;

    // 0x14160138b: shr rsi, cl
    rsi = t111;

    // 0x141601398: mov r11, r9
    r11 = v6064;

    // 0x14160139b: mov r15, r9
    r15 = v6064;

    // 0x14160139e: xor r11, r8
    r11 = t112;

    // 0x1416013a1: imul r11, r8
    r11 = t113;

    // 0x1416013a5: mov rcx, r11
    rcx = v6117;

    // 0x1416013a8: shr rcx, 0x3c
    rcx = t114;

    // 0x1416013ac: mov rax, r11
    rax = v6117;

    // 0x1416013af: shr rax, 0x20
    rax = t115;

    // 0x1416013b3: shr rax, cl
    rax = t116;

    // 0x1416013b6: xor rsi, rdi
    rsi = t117;

    // 0x1416013b9: imul rsi, rdx
    rsi = t118;

    // 0x1416013bd: xor rax, r11
    rax = t119;

    // 0x1416013c0: imul rax, r8
    rax = t120;

    // 0x1416013c4: xor rsi, rax
    rsi = t121;

    // 0x1416013d1: xor rdx, rsi
    rdx = t122;

    // 0x1416013de: mov rdi, r9
    rdi = v6064;

    // 0x1416013e1: xor rdi, rsi
    rdi = t123;

    // 0x1416013e4: imul rdi, rsi
    rdi = t124;

    // 0x1416013e8: mov rcx, rdi
    rcx = v6195;

    // 0x1416013eb: shr rcx, 0x3c
    rcx = t125;

    // 0x1416013ef: mov r8, rdi
    r8 = v6195;

    // 0x1416013f2: shr r8, 0x20
    r8 = t126;

    // 0x1416013f6: shr r8, cl
    r8 = t127;

    // 0x1416013f9: xor r8, rdi
    r8 = t128;

    // 0x1416013fc: imul r8, rsi
    r8 = t129;

    // 0x141601400: xor r8, rax
    r8 = t130;

    // 0x14160140d: xor rsi, r8
    rsi = t131;

    // 0x14160141a: mov r8, r9
    r8 = v6064;

    // 0x14160141d: xor r8, rdi
    r8 = t132;

    // 0x141601420: imul r8, rdi
    r8 = t133;

    // 0x141601424: mov rcx, r8
    rcx = v6262;

    // 0x141601427: shr rcx, 0x3c
    rcx = t134;

    // 0x14160142b: mov r11, r8
    r11 = v6262;

    // 0x14160142e: shr r11, 0x20
    r11 = t135;

    // 0x141601432: shr r11, cl
    r11 = t136;

    // 0x141601435: or rsi, rdx
    rsi = t137;

    // 0x141601438: xor r11, r8
    r11 = t138;

    // 0x14160143b: imul r11, rdi
    r11 = t139;

    // 0x14160143f: xor r11, rax
    r11 = t140;

    // 0x14160144c: xor rcx, r11
    rcx = t141;

    // 0x14160144f: mov rdi, rbx
    rdi = v5419;

    // 0x141601454: mov rbx, r14
    rbx = v5865;

    // 0x141601463: sub r11, r10
    r11 = t142;

    // 0x14160146d: imul r11, rdx
    r11 = v6340;

    // 0x141601471: or rcx, rsi
    rcx = t143;

    // 0x14160147a: sete r13b
    r13 = t144;

    // 0x14160147e: and r13d, edi
    r13 = t145;

    // 0x14160148f: mov rdi, r9
    rdi = v6064;

    // 0x141601492: xor rdi, rdx
    rdi = t146;

    // 0x141601495: imul rdi, rdx
    rdi = t147;

    // 0x141601499: mov rcx, rdi
    rcx = v6406;

    // 0x14160149c: shr rcx, 0x3c
    rcx = t148;

    // 0x1416014a0: mov rsi, rdi
    rsi = v6406;

    // 0x1416014a3: shr rsi, 0x20
    rsi = t149;

    // 0x1416014a7: shr rsi, cl
    rsi = t150;

    // 0x1416014aa: xor rsi, rdi
    rsi = t151;

    // 0x1416014ad: imul rsi, rdx
    rsi = t152;

    // 0x1416014b1: xor rsi, rax
    rsi = t153;

    // 0x1416014b8: mov rcx, rsi
    rcx = v6446;

    // 0x1416014bb: sub rcx, r10
    rcx = t154;

    // 0x1416014be: sub rcx, r11
    rcx = t155;

    // 0x1416014cb: add r9, rcx
    r9 = t156;

    // 0x1416014d8: mov rax, r15
    rax = v6108;

    // 0x1416014db: mov rdi, r15
    rdi = v6108;

    // 0x1416014de: xor rdi, rdx
    rdi = t157;

    // 0x1416014e1: imul rdi, rdx
    rdi = t158;

    // 0x1416014e5: mov rcx, rdi
    rcx = v6505;

    // 0x1416014e8: shr rcx, 0x3c
    rcx = t159;

    // 0x1416014ec: mov r14, rdi
    r14 = v6505;

    // 0x1416014ef: shr r14, 0x20
    r14 = t160;

    // 0x1416014f3: shr r14, cl
    r14 = t161;

    // 0x141601500: xor r15, r8
    r15 = t162;

    // 0x141601503: imul r15, r8
    r15 = t163;

    // 0x141601507: mov rcx, r15
    rcx = v6543;

    // 0x14160150a: shr rcx, 0x3c
    rcx = t164;

    // 0x14160150e: mov r12, r15
    r12 = v6543;

    // 0x141601511: shr r12, 0x20
    r12 = t165;

    // 0x141601515: shr r12, cl
    r12 = t166;

    // 0x141601518: xor r14, rdi
    r14 = t167;

    // 0x14160151b: imul r14, rdx
    r14 = t168;

    // 0x14160151f: xor r12, r15
    r12 = t169;

    // 0x141601522: imul r12, r8
    r12 = t170;

    // 0x141601526: xor r12, r14
    r12 = t171;

    // 0x141601533: xor rdx, r12
    rdx = t172;

    // 0x141601540: mov r8, rax
    r8 = v6494;

    // 0x141601543: xor r8, rdi
    r8 = t173;

    // 0x141601546: imul r8, rdi
    r8 = t174;

    // 0x14160154a: mov rcx, r8
    rcx = v6621;

    // 0x14160154d: shr rcx, 0x3c
    rcx = t175;

    // 0x141601551: mov r15, r8
    r15 = v6621;

    // 0x141601554: shr r15, 0x20
    r15 = t176;

    // 0x141601558: shr r15, cl
    r15 = t177;

    // 0x14160155b: xor r15, r8
    r15 = t178;

    // 0x14160155e: imul r15, rdi
    r15 = t179;

    // 0x141601562: xor r15, r14
    r15 = t180;

    // 0x14160156f: xor r12, r15
    r12 = t181;

    // 0x14160157c: mov r8, rax
    r8 = v6494;

    // 0x14160157f: xor r8, rdi
    r8 = t182;

    // 0x141601582: imul r8, rdi
    r8 = t183;

    // 0x141601586: mov rcx, r8
    rcx = v6688;

    // 0x141601589: shr rcx, 0x3c
    rcx = t184;

    // 0x14160158d: mov r15, r8
    r15 = v6688;

    // 0x141601590: shr r15, 0x20
    r15 = t185;

    // 0x141601594: shr r15, cl
    r15 = t186;

    // 0x141601597: or r12, rdx
    r12 = t187;

    // 0x14160159a: xor r15, r8
    r15 = t188;

    // 0x14160159d: imul r15, rdi
    r15 = t189;

    // 0x1416015a1: xor r15, r14
    r15 = t190;

    // 0x1416015ae: xor rcx, r15
    rcx = t191;

    // 0x1416015b1: imul r9, r13
    r9 = t192;

    // 0x1416015b5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3858;

    // 0x1416015bd: lea r8, [r11 + r9]
    r8 = t193;

    // 0x1416015c1: add r8, r10
    r8 = t194;

    // 0x1416015ce: sub r15, r8
    r15 = t195;

    // 0x1416015dc: or rcx, r12
    rcx = t196;

    // 0x1416015e4: sete bl
    rbx = t197;

    // 0x1416015f3: xor rax, r12
    rax = t198;

    // 0x1416015f6: imul rax, r12
    rax = t199;

    // 0x1416015fa: mov rcx, rax
    rcx = v6830;

    // 0x1416015fd: shr rcx, 0x3c
    rcx = t200;

    // 0x141601601: mov rsi, rax
    rsi = v6830;

    // 0x141601604: shr rsi, 0x20
    rsi = t201;

    // 0x141601608: shr rsi, cl
    rsi = t202;

    // 0x14160160b: xor rsi, rax
    rsi = t203;

    // 0x14160160e: imul rsi, r12
    rsi = t204;

    // 0x141601612: xor rsi, r14
    rsi = t205;

    // 0x141601619: mov rcx, rsi
    rcx = v6870;

    // 0x14160161c: sub rcx, r10
    rcx = t206;

    // 0x14160161f: sub rcx, r11
    rcx = t207;

    // 0x141601622: sub rcx, r9
    rcx = t208;

    // 0x141601625: sub rcx, r15
    rcx = v6906;

    // 0x141601632: add rax, rcx
    rax = t209;

    // 0x141601635: add r8, qword ptr [rbp - 8]
    r8 = t210;

    // 0x141601639: add r8, r15
    r8 = v6932;

    // 0x141601646: add rcx, r8
    rcx = t211;

    // 0x14160164d: add rcx, rax
    rcx = v6950;

    // 0x14160165e: imul r8, qword ptr [rbp - 0x108]
    r8 = t212;

    // 0x141601666: add r8, qword ptr [rbp - 0xb8]
    r8 = t213;

    // 0x14160166d: mov r15, qword ptr [rbp - 0x100]
    r15 = v3790;

    // 0x141601674: mov r9, qword ptr [rbp - 0x20]
    r9 = v5051;

    // 0x141601678: lea r10, [r15 + r9]
    r10 = t214;

    // 0x14160167c: mov r12, qword ptr [rbp - 0x50]
    r12 = v5869;

    // 0x141601680: imul r10, r12
    r10 = v6999;

    // 0x141601684: add r8, r10
    r8 = t215;

    // 0x141601687: mov rax, qword ptr [rbp - 0x110]
    rax = v3811;

    // 0x14160168e: sub rax, r10
    rax = t216;

    // 0x141601691: mov r11, rax
    r11 = v7017;

    // 0x141601694: mov r14, rax
    r14 = v7017;

    // 0x141601697: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5975;

    // 0x14160169b: imul r11, rdi
    r11 = v7025;

    // 0x14160169f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3320;

    // 0x1416016a6: add rcx, r15
    rcx = t217;

    // 0x1416016a9: sub rcx, r10
    rcx = t218;

    // 0x1416016ac: sub rcx, r11
    rcx = t219;

    // 0x1416016af: mov r13, qword ptr [rbp - 0x40]
    r13 = v6348;

    // 0x1416016b3: imul rcx, r13
    rcx = v7053;

    // 0x1416016b7: lea rax, [r11 + rcx]
    rax = t220;

    // 0x1416016bb: mov rdx, rcx
    rdx = v7063;

    // 0x1416016be: add r8, rax
    r8 = t221;

    // 0x1416016c1: sub r14, rax
    r14 = t222;

    // 0x1416016c4: mov rax, qword ptr [rbp - 0xa0]
    rax = v2796;

    // 0x1416016d3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5263;

    // 0x1416016da: add rsi, r15
    rsi = v6995;

    // 0x1416016dd: sub rsi, r10
    rsi = t223;

    // 0x1416016e0: sub rsi, r11
    rsi = t224;

    // 0x1416016e3: sub rsi, rdx
    rsi = t225;

    // 0x1416016e6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6377;

    // 0x1416016ea: imul r14, r10
    r14 = t226;

    // 0x1416016ee: add r8, r14
    r8 = t227;

    // 0x1416016f1: sub rsi, r14
    rsi = t228;

    // 0x1416016f8: mov rcx, rbx
    rcx = v6814;

    // 0x1416016fb: mov r11, qword ptr [rbp - 0x10]
    r11 = v6786;

    // 0x1416016ff: or rcx, r11
    rcx = v7182;

    // 0x141601706: mov r15, rcx
    r15 = v7184;

    // 0x141601709: add rsi, r8
    rsi = v7153;

    // 0x141601716: mov r8, qword ptr [rbp - 0x78]
    r8 = v5246;

    // 0x14160171e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5025;

    // 0x141601725: sub r8, rcx
    r8 = t229;

    // 0x141601728: imul r8, r13
    r8 = v7215;

    // 0x14160172c: add r8, rcx
    r8 = t230;

    // 0x14160172f: sub rdx, r8
    rdx = t231;

    // 0x141601732: imul rdx, r10
    rdx = t232;

    // 0x141601736: mov rcx, r9
    rcx = v6997;

    // 0x141601739: sub rcx, r8
    rcx = t233;

    // 0x14160173c: add r8, rdx
    r8 = t234;

    // 0x14160173f: sub rcx, rdx
    rcx = t235;

    // 0x141601746: mov r9, r15
    r9 = v7195;

    // 0x141601749: add rcx, r8
    rcx = v7257;

    // 0x141601750: mov rdx, r10
    rdx = v7147;

    // 0x141601753: or rdx, r13
    rdx = t236;

    // 0x141601756: mov r8, r11
    r8 = v7182;

    // 0x141601759: or r8, r12
    r8 = v7001;

    // 0x14160175c: or r8, rbx
    r8 = v7309;

    // 0x14160175f: or r8, rdx
    r8 = t237;

    // 0x141601762: or rdi, qword ptr [rbp - 0x30]
    rdi = t238;

    // 0x141601766: or rdi, r8
    rdi = t239;

    // 0x141601769: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3318;

    // 0x141601770: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3749;

    // 0x141601777: sub r13, rcx
    r13 = t240;

    // 0x14160177a: imul r13, rdi
    r13 = t241;

    // 0x14160177e: add r13, rcx
    r13 = t242;

    // 0x14160178e: mov rbx, rax
    rbx = v7087;

    // 0x141601791: mov rax, qword ptr [rbp - 0xe8]
    rax = v5038;

    // 0x141601798: sub r10, rax
    r10 = t243;

    // 0x1416017a5: add r8, r10
    r8 = t244;

    // 0x1416017a8: imul r8, rdx
    r8 = t245;

    // 0x1416017ac: add r8, rax
    r8 = t246;

    // 0x1416017af: mov rax, qword ptr [rbp - 0x58]
    rax = v5263;

    // 0x1416017b3: mov r14, rax
    r14 = v7411;

    // 0x1416017dc: or r10, rdx
    r10 = v7451;

    // 0x14160182b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x141601832: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6962;

    // 0x14160183d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7279;

    // 0x141601851: mov rcx, rax
    rcx = v7607;

    // 0x141601868: sub rax, r8
    rax = t247;

    // 0x14160186b: add rax, r14
    rax = v7691;

    // 0x141601872: mov r11, r9
    r11 = v7277;

    // 0x141601875: add rax, r8
    rax = v7403;

    // 0x14160188c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5064;

    // 0x141601893: sub rax, rcx
    rax = t248;

    // 0x1416018a0: add r8, rax
    r8 = t249;

    // 0x1416018a3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5869;

    // 0x1416018a7: imul r8, rsi
    r8 = v7753;

    // 0x1416018ab: add r8, rcx
    r8 = t250;

    // 0x1416018ae: mov rax, qword ptr [rbp - 0x28]
    rax = v5077;

    // 0x1416018b2: sub rax, r8
    rax = t251;

    // 0x1416018b5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5975;

    // 0x1416018b9: imul rax, rdx
    rax = v7777;

    // 0x1416018c1: mov rax, qword ptr [rbp - 8]
    rax = v5012;

    // 0x1416018c5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5599;

    // 0x1416018c9: add rax, rcx
    rax = t252;

    // 0x1416018da: sub r10, rax
    r10 = t253;

    // 0x1416018dd: imul r10, rdx
    r10 = v7827;

    // 0x1416018e1: mov rcx, rdx
    rcx = v7785;

    // 0x1416018ee: imul r14, qword ptr [rbp - 0x30]
    r14 = t254;

    // 0x1416018fd: add r13, r14
    r13 = t255;

    // 0x141601900: imul r13, rsi
    r13 = v7849;

    // 0x141601904: sub r14, r13
    r14 = t256;

    // 0x141601911: add r12, r14
    r12 = t257;

    // 0x141601914: imul r12, rdx
    r12 = v7871;

    // 0x141601929: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5105;

    // 0x14160194a: add r15, rsi
    r15 = v7896;

    // 0x141601955: add rcx, rdi
    rcx = v7920;

    // 0x141601962: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5348;

    // 0x14160196d: add rsi, rcx
    rsi = v7938;

    // 0x141601970: add rdx, rcx
    rdx = v7940;

    // 0x14160197d: mov rax, rbx
    rax = v7377;

    // 0x141601983: add rdi, rcx
    rdi = v7964;

    // 0x141601986: mov r9, qword ptr [rbp - 0x40]
    r9 = v6348;

    // 0x14160198a: imul rsi, r9
    rsi = v7944;

    // 0x14160198e: add r15, rsi
    r15 = v7981;

    // 0x141601997: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6377;

    // 0x14160199b: imul rdx, rbx
    rdx = t258;

    // 0x14160199f: add r15, rdx
    r15 = t259;

    // 0x1416019a2: sub rdi, rdx
    rdi = t260;

    // 0x1416019af: add rcx, rdi
    rcx = t261;

    // 0x1416019b6: add rcx, r15
    rcx = v8015;

    // 0x1416019b9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2792;

    // 0x1416019de: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2794;

    // 0x1416019e9: sub rsi, r8
    rsi = t262;

    // 0x1416019ec: add rsi, rcx
    rsi = t263;

    // 0x1416019ef: mov rax, qword ptr [rbp - 0x28]
    rax = v7787;

    // 0x1416019f3: sub rsi, rax
    rsi = t264;

    // 0x141601a00: add rcx, rsi
    rcx = t265;

    // 0x141601a03: imul rcx, r9
    rcx = v8111;

    // 0x141601a07: sub rdx, r8
    rdx = t266;

    // 0x141601a0a: sub rdx, rax
    rdx = t267;

    // 0x141601a0d: sub rdx, rcx
    rdx = t268;

    // 0x141601a1a: add rsi, rdx
    rsi = t269;

    // 0x141601a1d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5278;

    // 0x141601a24: sub rdi, r8
    rdi = t270;

    // 0x141601a27: lea rdx, [r8 + rax]
    rdx = t271;

    // 0x141601a2b: sub rdi, rax
    rdi = t272;

    // 0x141601a2e: add rdx, rcx
    rdx = t273;

    // 0x141601a31: sub rdi, rcx
    rdi = t274;

    // 0x141601a34: imul rsi, rbx
    rsi = t275;

    // 0x141601a38: add rdx, rsi
    rdx = t276;

    // 0x141601a3b: sub rdi, rsi
    rdi = t277;

    // 0x141601a42: add rdi, rdx
    rdi = v8197;

    // 0x141601a4c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5599;

    // 0x141601a50: add rcx, r10
    rcx = t278;

    // 0x141601a53: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6446;

    // 0x141601a57: sub rsi, rcx
    rsi = t279;

    // 0x141601a5a: mov rdx, rcx
    rdx = v8238;

    // 0x141601a67: add rcx, rsi
    rcx = t280;

    // 0x141601a6a: mov rax, qword ptr [rbp - 0x70]
    rax = v6870;

    // 0x141601a6e: sub rax, rdx
    rax = t281;

    // 0x141601a71: imul rcx, rbx
    rcx = t282;

    // 0x141601a75: sub rax, rcx
    rax = t283;

    // 0x141601a82: add rdx, rax
    rdx = t284;

    // 0x141601a85: add r10, qword ptr [rbp - 0x20]
    r10 = t285;

    // 0x141601a89: add r10, rcx
    r10 = t286;

    // 0x141601a96: add rcx, r10
    rcx = t287;

    // 0x141601a99: mov r8, qword ptr [rbp - 0x60]
    r8 = v6814;

    // 0x141601aa1: add rcx, rdx
    rcx = v8318;

    // 0x141601ad1: imul rax, qword ptr [rbp - 0x30]
    rax = t288;

    // 0x141601ad6: sub r14, r12
    r14 = t289;

    // 0x141601ae3: add rcx, r14
    rcx = t290;

    // 0x141601ae6: imul rcx, r9
    rcx = v8396;

    // 0x141601aea: sub r14, rcx
    r14 = t291;

    // 0x141601af7: add rdx, r14
    rdx = t292;

    // 0x141601afa: imul rdx, rbx
    rdx = t293;

    // 0x141601afe: sub r14, rdx
    r14 = t294;

    // 0x141601b0b: add rsi, r14
    rsi = t295;

    // 0x141601b13: sub r14, rsi
    r14 = v8430;

    // 0x141601b20: add rdi, r14
    rdi = t296;

    // 0x141601b27: add rax, qword ptr [rbp - 0xc0]
    rax = t297;

    // 0x141601b2e: add rax, r13
    rax = t298;

    // 0x141601b31: add rax, r12
    rax = t299;

    // 0x141601b34: add rax, rcx
    rax = t300;

    // 0x141601b37: add rax, rdx
    rax = t301;

    // 0x141601b3a: add rax, rsi
    rax = v8506;

    // 0x141601b3d: add rax, rdi
    rax = v8514;

    // 0x141601b4a: add rcx, rax
    rcx = t302;

    // 0x141601b4d: add rcx, qword ptr [rbp - 0x18]
    rcx = t303;

    // 0x141601b51: mov r12, r15
    r12 = v8053;

    // 0x141601b5b: pop rbp
    rbp = v2057;

    // 0x1404928c2: mov rsp, r12
    rsp = v8548;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7197;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7633;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7360;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7713;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8045;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8217;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404928d2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403e21fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420fafb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420fafc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141600904: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141600922: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x7f;
    *(uint8_t*)0x7fff001fed96 = 0xfa;
    *(uint8_t*)0x7fff001fed95 = 0xe9;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0xaf;
    *(uint8_t*)0x7fff001fed92 = 0x7e;
    *(uint8_t*)0x7fff001fed91 = 0xb1;
    *(uint64_t*)0x7fff001fed90 = v2796;

    // 0x141600940: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x141600944: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x14160096b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b066882f15baa59;

    // 0x14160097e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b066882f15baa5a;

    // 0x141600984: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x141600994: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41395e4f9ae58ab4;

    // 0x14160099b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x1416009b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41395e4f9ae58ab3;

    // 0x1416009eb: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x141600a42: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v2946;

    // 0x141600a6b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v3109;

    // 0x141600abe: cmp r9, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x141600ac9: and eax, esi
    *(bytes<0>*)<sym> = t403;

    // 0x141600acb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v3300;

    // 0x141600ade: mov esi, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x141600ae1: and esi, r12d
    *(bytes<0>*)<sym> = t412;

    // 0x141600ae4: add esi, esi
    *(bytes<0>*)<sym> = t413;

    // 0x141600ae6: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t414;

    // 0x141600aed: sub ecx, esi
    *(bytes<0>*)<sym> = t415;

    // 0x141600afd: and esi, edi
    *(bytes<0>*)<sym> = t416;

    // 0x141600b05: mov ebx, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x141600b08: and ebx, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x141600b0b: and r11d, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x141600b0e: and ecx, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x141600b18: mov r10d, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x141600b1b: and r10d, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x141600b25: add r14d, r9d
    *(bytes<0>*)<sym> = t422;

    // 0x141600b2a: cmp ebx, r11d
    *(bytes<0>*)<sym> = t423;

    // 0x141600b33: cmp ecx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x141600b39: add r14d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141600b3f: and r11d, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x141600b42: sub r14d, esi
    *(bytes<0>*)<sym> = t427;

    // 0x141600b45: sub r14d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141600b48: and r8d, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x141600b52: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t430;
    *(uint8_t*)0x7fff001fed86 = t431;
    *(uint8_t*)0x7fff001fed85 = t432;
    *(uint8_t*)0x7fff001fed84 = t433;
    *(uint8_t*)0x7fff001fed83 = t434;
    *(uint8_t*)0x7fff001fed82 = t435;
    *(uint8_t*)0x7fff001fed81 = t436;
    *(uint64_t*)0x7fff001fed80 = v3318;

    // 0x141600b60: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t437;
    *(uint8_t*)0x7fff001fed1e = t438;
    *(uint8_t*)0x7fff001fed1d = t439;
    *(uint8_t*)0x7fff001fed1c = t440;
    *(uint8_t*)0x7fff001fed1b = t441;
    *(uint8_t*)0x7fff001fed1a = t442;
    *(uint8_t*)0x7fff001fed19 = t443;
    *(uint64_t*)0x7fff001fed18 = v3320;

    // 0x141600b6e: and eax, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x141600b79: cmp r10d, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x141600b80: add r9d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x141600b83: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t447;

    // 0x141600b94: cmp r8d, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x141600b9b: add esi, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x141600b9d: neg esi
    *(bytes<0>*)<sym> = t450;

    // 0x141600b9f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t451;

    // 0x141600bc7: movzx ecx, r15b
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x141600bd2: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v3749;

    // 0x141600be1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t461;
    *(uint8_t*)0x7fff001fed2e = t462;
    *(uint8_t*)0x7fff001fed2d = t463;
    *(uint8_t*)0x7fff001fed2c = t464;
    *(uint8_t*)0x7fff001fed2b = t465;
    *(uint8_t*)0x7fff001fed2a = t466;
    *(uint8_t*)0x7fff001fed29 = t467;
    *(uint64_t*)0x7fff001fed28 = v3769;

    // 0x141600bf9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t468;
    *(uint8_t*)0x7fff001fed36 = t469;
    *(uint8_t*)0x7fff001fed35 = t470;
    *(uint8_t*)0x7fff001fed34 = t471;
    *(uint8_t*)0x7fff001fed33 = t472;
    *(uint8_t*)0x7fff001fed32 = t473;
    *(uint8_t*)0x7fff001fed31 = t474;
    *(uint64_t*)0x7fff001fed30 = v3790;

    // 0x141600c07: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t475;
    *(uint8_t*)0x7fff001fed26 = t476;
    *(uint8_t*)0x7fff001fed25 = t477;
    *(uint8_t*)0x7fff001fed24 = t478;
    *(uint8_t*)0x7fff001fed23 = t479;
    *(uint8_t*)0x7fff001fed22 = t480;
    *(uint8_t*)0x7fff001fed21 = t481;
    *(uint64_t*)0x7fff001fed20 = v3811;

    // 0x141600c2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf52ee008215de224;

    // 0x141600c64: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3905;

    // 0x141600c72: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3924;

    // 0x141600c7c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141600d5a: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4161;

    // 0x141600d65: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4176;

    // 0x141600d6f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3858;

    // 0x141600d8f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141600dc5: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4108;

    // 0x141600dd3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141600de3: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141600e1f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141600e2b: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141600ea8: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4558;

    // 0x141600eb9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x30;
    *(uint8_t*)0x7fff001fed5e = 0xc0;
    *(uint8_t*)0x7fff001fed5d = 0xfa;
    *(uint8_t*)0x7fff001fed5c = 0x6a;
    *(uint8_t*)0x7fff001fed5b = 0xd3;
    *(uint8_t*)0x7fff001fed5a = 0x32;
    *(uint8_t*)0x7fff001fed59 = 0x57;
    *(uint64_t*)0x7fff001fed58 = v4579;

    // 0x141600efc: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4655;

    // 0x141600f15: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4683;

    // 0x141600f3a: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4729;

    // 0x141600f81: cmp r15d, 0x9f3b5e
    *(bytes<0>*)<sym> = 0x0;

    // 0x141600f8f: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141600fe8: cmp qword ptr [rbp - 8], rax
    *(bytes<0>*)<sym> = v4683;

    // 0x141600ffa: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0xd0;
    *(uint8_t*)0x7fff001fee2e = 0xaa;
    *(uint8_t*)0x7fff001fee2d = 0x5c;
    *(uint8_t*)0x7fff001fee2c = 0xa0;
    *(uint8_t*)0x7fff001fee2b = 0x3d;
    *(uint8_t*)0x7fff001fee2a = 0x67;
    *(uint8_t*)0x7fff001fee29 = 0x56;
    *(uint64_t*)0x7fff001fee28 = v5012;

    // 0x141601002: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v5025;

    // 0x141601010: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t489;
    *(uint8_t*)0x7fff001fed4e = t490;
    *(uint8_t*)0x7fff001fed4d = t491;
    *(uint8_t*)0x7fff001fed4c = t492;
    *(uint8_t*)0x7fff001fed4b = t493;
    *(uint8_t*)0x7fff001fed4a = t494;
    *(uint8_t*)0x7fff001fed49 = t495;
    *(uint64_t*)0x7fff001fed48 = v5038;

    // 0x14160101e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t496;
    *(uint8_t*)0x7fff001fee16 = t497;
    *(uint8_t*)0x7fff001fee15 = t498;
    *(uint8_t*)0x7fff001fee14 = t499;
    *(uint8_t*)0x7fff001fee13 = t500;
    *(uint8_t*)0x7fff001fee12 = t501;
    *(uint8_t*)0x7fff001fee11 = t502;
    *(uint64_t*)0x7fff001fee10 = v5051;

    // 0x141601029: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t507;
    *(uint8_t*)0x7fff001fed3a = t508;
    *(uint8_t*)0x7fff001fed39 = t509;
    *(uint64_t*)0x7fff001fed38 = v5064;

    // 0x141601037: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v5077;

    // 0x141601049: mov qword ptr [rdx + r13], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4960;

    // 0x141601050: cmp r9, rax
    *(bytes<0>*)<sym> = v4749;

    // 0x14160105c: cmp r15d, 0xaef43f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141601069: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160108b: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160109a: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416010b2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5246;

    // 0x1416010c8: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5263;

    // 0x1416010d7: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5278;

    // 0x141601105: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0x64;
    *(uint8_t*)0x7fff001feda5 = 0xae;
    *(uint8_t*)0x7fff001feda4 = 0xf4;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x9f;
    *(uint8_t*)0x7fff001feda1 = 0x3b;
    *(uint64_t*)0x7fff001feda0 = v5348;

    // 0x141601193: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x9f;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5483;

    // 0x1416011f3: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t517;
    *(uint8_t*)0x7fff001fedce = t518;
    *(uint8_t*)0x7fff001fedcd = t519;
    *(uint8_t*)0x7fff001fedcc = t520;
    *(uint8_t*)0x7fff001fedcb = t521;
    *(uint8_t*)0x7fff001fedca = t522;
    *(uint8_t*)0x7fff001fedc9 = t523;
    *(uint64_t*)0x7fff001fedc8 = v5599;

    // 0x141601286: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5105;

    // 0x1416012db: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5869;

    // 0x14160132f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5975;

    // 0x14160133e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xf0;
    *(uint8_t*)0x7fff001fedae = 0xe4;
    *(uint8_t*)0x7fff001fedad = 0x8;
    *(uint8_t*)0x7fff001fedac = 0x2c;
    *(uint8_t*)0x7fff001fedab = 0xb7;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0x90;
    *(uint64_t*)0x7fff001feda8 = v6004;

    // 0x141601469: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6348;

    // 0x14160147e: and r13d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141601481: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t525;
    *(uint8_t*)0x7fff001fedfe = t526;
    *(uint8_t*)0x7fff001fedfd = t527;
    *(uint8_t*)0x7fff001fedfc = t528;
    *(uint8_t*)0x7fff001fedfb = t529;
    *(uint8_t*)0x7fff001fedfa = t530;
    *(uint8_t*)0x7fff001fedf9 = t531;
    *(uint64_t*)0x7fff001fedf8 = v6377;

    // 0x1416014b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v6446;

    // 0x1416015d4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6786;

    // 0x141601615: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t539;
    *(uint8_t*)0x7fff001fedc6 = t540;
    *(uint8_t*)0x7fff001fedc5 = t541;
    *(uint8_t*)0x7fff001fedc4 = t542;
    *(uint8_t*)0x7fff001fedc3 = t543;
    *(uint8_t*)0x7fff001fedc2 = t544;
    *(uint8_t*)0x7fff001fedc1 = t545;
    *(uint64_t*)0x7fff001fedc0 = v6870;

    // 0x141601650: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t546;
    *(uint8_t*)0x7fff001fee1e = t547;
    *(uint8_t*)0x7fff001fee1d = t548;
    *(uint8_t*)0x7fff001fee1c = t549;
    *(uint8_t*)0x7fff001fee1b = t550;
    *(uint8_t*)0x7fff001fee1a = t551;
    *(uint8_t*)0x7fff001fee19 = t552;
    *(uint64_t*)0x7fff001fee18 = v6962;

    // 0x1416016f4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6814;

    // 0x14160174c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t553;
    *(uint8_t*)0x7fff001fee16 = t554;
    *(uint8_t*)0x7fff001fee15 = t555;
    *(uint8_t*)0x7fff001fee14 = t556;
    *(uint8_t*)0x7fff001fee13 = t557;
    *(uint8_t*)0x7fff001fee12 = t558;
    *(uint8_t*)0x7fff001fee11 = t559;
    *(uint64_t*)0x7fff001fee10 = v7279;

    // 0x1416017f8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x14160180b: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141601817: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141601828: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141601836: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v7609;

    // 0x141601839: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v7197;

    // 0x141601841: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v7633;

    // 0x14160184a: mov qword ptr [rax + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t581;
    *(uint8_t*)0x7fff001feece = t582;
    *(uint8_t*)0x7fff001feecd = t583;
    *(uint8_t*)0x7fff001feecc = t584;
    *(uint8_t*)0x7fff001feecb = t585;
    *(uint8_t*)0x7fff001feeca = t586;
    *(uint8_t*)0x7fff001feec9 = t587;
    *(uint64_t*)0x7fff001feec8 = v7360;

    // 0x141601878: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v7713;

    // 0x1416018bd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t595;
    *(uint8_t*)0x7fff001fee0e = t596;
    *(uint8_t*)0x7fff001fee0d = t597;
    *(uint8_t*)0x7fff001fee0c = t598;
    *(uint8_t*)0x7fff001fee0b = t599;
    *(uint8_t*)0x7fff001fee0a = t600;
    *(uint8_t*)0x7fff001fee09 = t601;
    *(uint64_t*)0x7fff001fee08 = v7787;

    // 0x1416018cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t602;
    *(uint8_t*)0x7fff001fee16 = t603;
    *(uint8_t*)0x7fff001fee15 = t604;
    *(uint8_t*)0x7fff001fee14 = t605;
    *(uint8_t*)0x7fff001fee13 = t606;
    *(uint8_t*)0x7fff001fee12 = t607;
    *(uint8_t*)0x7fff001fee11 = t608;
    *(uint64_t*)0x7fff001fee10 = v7806;

    // 0x1416019c0: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t609;
    *(uint8_t*)0x7fff001fef36 = t610;
    *(uint8_t*)0x7fff001fef35 = t611;
    *(uint8_t*)0x7fff001fef34 = t612;
    *(uint8_t*)0x7fff001fef33 = t613;
    *(uint8_t*)0x7fff001fef32 = t614;
    *(uint8_t*)0x7fff001fef31 = t615;
    *(uint64_t*)0x7fff001fef30 = v8045;

    // 0x141601a45: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t616;
    *(uint8_t*)0x7fff001fefb6 = t617;
    *(uint8_t*)0x7fff001fefb5 = t618;
    *(uint8_t*)0x7fff001fefb4 = t619;
    *(uint8_t*)0x7fff001fefb3 = t620;
    *(uint8_t*)0x7fff001fefb2 = t621;
    *(uint8_t*)0x7fff001fefb1 = t622;
    *(uint64_t*)0x7fff001fefb0 = v8217;

    // 0x141601aa4: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t623;
    *(uint8_t*)0x7fff001fefde = t624;
    *(uint8_t*)0x7fff001fefdd = t625;
    *(uint8_t*)0x7fff001fefdc = t626;
    *(uint8_t*)0x7fff001fefdb = t627;
    *(uint8_t*)0x7fff001fefda = t628;
    *(uint8_t*)0x7fff001fefd9 = t629;
    *(uint64_t*)0x7fff001fefd8 = v8332;

    // 0x141601ac0: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xc7;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7a;
    *(uint8_t*)0x7fff001fefe4 = 0x31;
    *(uint8_t*)0x7fff001fefe3 = 0xf;
    *(uint8_t*)0x7fff001fefe2 = 0x83;
    *(uint8_t*)0x7fff001fefe1 = 0x12;
    *(uint64_t*)0x7fff001fefe0 = v8361;

    // 0x1404928c5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1404928ca;

    // 0x1404928d2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1404928d6;

    // 0xbf64aef43f9f3b5e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t630;
    *(uint8_t*)0xbf64aef43f9f3b5e = t630;

    // 0xbf64aef43f9f3b60: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t631;
    *(uint8_t*)0xbf64aef43f9f3b5e = t631;

    // 0xbf64aef43f9f3b62: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t632;
    *(uint8_t*)0xbf64aef43f9f3b5e = t632;

    // 0xbf64aef43f9f3b64: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t633;
    *(uint8_t*)0xbf64aef43f9f3b5e = t633;

    // 0xbf64aef43f9f3b66: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t634;
    *(uint8_t*)0xbf64aef43f9f3b5e = t634;

    // 0xbf64aef43f9f3b68: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t635;
    *(uint8_t*)0xbf64aef43f9f3b5e = t635;

    // 0xbf64aef43f9f3b6a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t636;
    *(uint8_t*)0xbf64aef43f9f3b5e = t636;

    // 0xbf64aef43f9f3b6c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t637;
    *(uint8_t*)0xbf64aef43f9f3b5e = t637;

    // 0xbf64aef43f9f3b6e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t638;
    *(uint8_t*)0xbf64aef43f9f3b5e = t638;

    // 0xbf64aef43f9f3b70: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t639;
    *(uint8_t*)0xbf64aef43f9f3b5e = t639;

    // 0xbf64aef43f9f3b72: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t640;
    *(uint8_t*)0xbf64aef43f9f3b5e = t640;

    // 0xbf64aef43f9f3b74: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t641;
    *(uint8_t*)0xbf64aef43f9f3b5e = t641;

    // 0xbf64aef43f9f3b76: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t642;
    *(uint8_t*)0xbf64aef43f9f3b5e = t642;

    // 0xbf64aef43f9f3b78: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t643;
    *(uint8_t*)0xbf64aef43f9f3b5e = t643;

    // 0xbf64aef43f9f3b7a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t644;
    *(uint8_t*)0xbf64aef43f9f3b5e = t644;

    // 0xbf64aef43f9f3b7c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t645;
    *(uint8_t*)0xbf64aef43f9f3b5e = t645;

    // 0xbf64aef43f9f3b7e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t646;
    *(uint8_t*)0xbf64aef43f9f3b5e = t646;

    // 0xbf64aef43f9f3b80: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t647;
    *(uint8_t*)0xbf64aef43f9f3b5e = t647;

    // 0xbf64aef43f9f3b82: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t648;
    *(uint8_t*)0xbf64aef43f9f3b5e = t648;

    // 0xbf64aef43f9f3b84: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t649;
    *(uint8_t*)0xbf64aef43f9f3b5e = t649;

    // 0xbf64aef43f9f3b86: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t650;
    *(uint8_t*)0xbf64aef43f9f3b5e = t650;

    // 0xbf64aef43f9f3b88: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t651;
    *(uint8_t*)0xbf64aef43f9f3b5e = t651;

    // 0xbf64aef43f9f3b8a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t652;
    *(uint8_t*)0xbf64aef43f9f3b5e = t652;

    // 0xbf64aef43f9f3b8c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t653;
    *(uint8_t*)0xbf64aef43f9f3b5e = t653;

    // 0xbf64aef43f9f3b8e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t654;
    *(uint8_t*)0xbf64aef43f9f3b5e = t654;

    // 0xbf64aef43f9f3b90: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t655;
    *(uint8_t*)0xbf64aef43f9f3b5e = t655;

    // 0xbf64aef43f9f3b92: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t656;
    *(uint8_t*)0xbf64aef43f9f3b5e = t656;

    // 0xbf64aef43f9f3b94: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t657;
    *(uint8_t*)0xbf64aef43f9f3b5e = t657;

    // 0xbf64aef43f9f3b96: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t658;
    *(uint8_t*)0xbf64aef43f9f3b5e = t658;

    // 0xbf64aef43f9f3b98: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t659;
    *(uint8_t*)0xbf64aef43f9f3b5e = t659;

    // 0xbf64aef43f9f3b9a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t660;
    *(uint8_t*)0xbf64aef43f9f3b5e = t660;

    // 0xbf64aef43f9f3b9c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t661;
    *(uint8_t*)0xbf64aef43f9f3b5e = t661;

    // 0xbf64aef43f9f3b9e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t662;
    *(uint8_t*)0xbf64aef43f9f3b5e = t662;

    // 0xbf64aef43f9f3ba0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t663;
    *(uint8_t*)0xbf64aef43f9f3b5e = t663;

    // 0xbf64aef43f9f3ba2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t664;
    *(uint8_t*)0xbf64aef43f9f3b5e = t664;

    // 0xbf64aef43f9f3ba4: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t665;
    *(uint8_t*)0xbf64aef43f9f3b5e = t665;

    // 0xbf64aef43f9f3ba6: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t666;
    *(uint8_t*)0xbf64aef43f9f3b5e = t666;

    // 0xbf64aef43f9f3ba8: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t667;
    *(uint8_t*)0xbf64aef43f9f3b5e = t667;

    // 0xbf64aef43f9f3baa: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t668;
    *(uint8_t*)0xbf64aef43f9f3b5e = t668;

    // 0xbf64aef43f9f3bac: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t669;
    *(uint8_t*)0xbf64aef43f9f3b5e = t669;

    // 0xbf64aef43f9f3bae: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t670;
    *(uint8_t*)0xbf64aef43f9f3b5e = t670;

    // 0xbf64aef43f9f3bb0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t671;
    *(uint8_t*)0xbf64aef43f9f3b5e = t671;

    // 0xbf64aef43f9f3bb2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t672;
    *(uint8_t*)0xbf64aef43f9f3b5e = t672;
```
