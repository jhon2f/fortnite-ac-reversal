# Devirtualized pseudocode — chain driver_1404924b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404924b6` |
| seed | `0x6b5143c95f5d77b2` |
| insns_emulated | `4000` |
| expected_insns | `1135` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25bae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6763 |
| stmts after lifting | 2420 |
| constant-only writes before fold | 1207 |
| constant-only writes after fold  | 1207 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25bb0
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
  t198 = zext<?>(v6814)
  t199 = (v6494 ^ v6822)
  t200 = (v6824 * v6822)
  t201 = (v6835 >> 0x3c)
  t202 = (v6844 >> 0x20)
  t203 = (v6846 >> (zext<64>(extract<7:0>(v6837)) & 0x3f))
  t204 = (v6853 ^ v6831)
  t205 = (v6860 * v6822)
  t206 = (v6867 ^ v6579)
  t207 = (v6889 - v6054)
  t208 = (v6891 - v6361)
  t209 = (v6899 - v6751)
  t210 = (v6907 - v6799)
  t211 = (v6923 + v6915)
  t212 = (v6768 + v5012)
  t213 = (v6933 + v6799)
  t214 = (v6949 + v6941)
  t215 = (v6925 * v6815)
  t216 = (v6951 + v6959)
  t217 = (v6982 * v3769)
  t218 = (v6984 + v3749)
  t219 = (v6996 + v6998)
  t220 = (v6988 + v7004)
  t221 = (v7016 - v7004)
  t222 = (v7036 + v6996)
  t223 = (v7038 - v7004)
  t224 = (v7046 - v7032)
  t225 = (v7032 + v7064)
  t226 = (v7008 + v7068)
  t227 = (v7028 - v7068)
  t228 = (v7116 - v7004)
  t229 = (v7124 - v7032)
  t230 = (v7132 - v7070)
  t231 = (v7080 * v7148)
  t232 = (v7072 + v7150)
  t233 = (v7140 - v7150)
  t234 = (v7181 | v7183)
  t235 = (v7162 * v7185)
  t236 = (v7192 + v7154)
  t237 = -(v7214)
  t238 = (v7224 + v7214)
  t239 = -(v7228)
  t240 = (v7236 * v7148)
  t241 = (v7248 - v7228)
  t242 = (v7228 + v7244)
  t243 = (v7250 - v7244)
  t244 = (v7266 * v7196)
  t245 = (v7274 + v7258)
  t246 = (v7299 | v7062)
  t247 = (v7310 | v6815)
  t248 = (v7317 | v7301)
  t249 = (v7030 | v3300)
  t250 = (v7331 | v7324)
  t251 = (v7345 - v7347)
  t252 = (v7349 * v7338)
  t253 = (v7357 + v7347)
  t254 = (v7371 - v7380)
  t255 = (v7390 + v7382)
  t256 = (v7392 * v7301)
  t257 = (v7400 + v7380)
  t258 = -(v7404)
  t259 = (v7700 * v7278)
  t260 = (v7708 + v7404)
  t261 = (v7735 - v7742)
  t262 = (v7752 + v7744)
  t263 = (v7764 + v7742)
  t264 = (v7776 - v7768)
  t265 = (v7803 + v7805)
  t266 = (v7826 - v7807)
  t267 = (v7842 * v3300)
  t268 = (v7848 + v7844)
  t269 = (v7844 - v7858)
  t270 = (v7870 + v7862)
  t271 = (v7994 * v8010)
  t272 = (v7986 + v8012)
  t273 = (v8002 - v8012)
  t274 = (v8032 + v8024)
  t275 = (v8034 * v7712)
  t276 = (v8042 + v8016)
  t277 = (v8078 - v7768)
  t278 = (v8084 + v8069)
  t279 = (v8092 - v8100)
  t280 = (v8110 + v8102)
  t281 = (v8080 - v7768)
  t282 = (v8124 - v8100)
  t283 = (v8132 - v8120)
  t284 = (v8148 + v8140)
  t285 = -(v7768)
  t286 = (v7768 + v8100)
  t287 = (v8160 - v8100)
  t288 = (v8168 + v8120)
  t289 = (v8170 - v8120)
  t290 = (v8150 * v8010)
  t291 = (v8178 + v8194)
  t292 = (v8186 - v8194)
  t293 = (v8206 * v7712)
  t294 = (v8214 + v8198)
  t295 = (v8237 + v7836)
  t296 = (v8247 - v8239)
  t297 = (v8259 + v8249)
  t298 = (v8269 - v8257)
  t299 = (v8261 * v8010)
  t300 = (v8271 - v8279)
  t301 = (v8291 + v8283)
  t302 = (v7836 + v7807)
  t303 = (v8301 + v8279)
  t304 = (v8317 + v8309)
  t305 = (v8293 * v8327)
  t306 = (v8319 + v8329)
  t307 = (v8381 * v3300)
  t308 = (v7862 - v7880)
  t309 = (v8395 + v8387)
  t310 = (v8387 - v8405)
  t311 = (v8417 + v8409)
  t312 = (v8419 * v8010)
  t313 = (v8409 - v8427)
  t314 = (v8439 + v8431)
  t315 = (v8431 - v8449)
  t316 = (v8461 + v8453)
  t317 = (v8463 * v8327)
  t318 = (v8383 + v3924)
  t319 = (v8475 + v7858)
  t320 = (v8483 + v7880)
  t321 = (v8491 + v8405)
  t322 = (v8499 + v8427)
  t323 = (v8507 + v8449)
  t324 = (v8515 + v8471)
  t325 = (v8531 + v8523)
  t326 = (v8533 + v6963)
  t327 = (v8717 * v8715)
  t328 = (v8723 >> 0x20)
  t329 = (v8732 >> 0x3c)
  t330 = (v8725 >> (zext<64>(extract<7:0>(v8734)) & 0x3f))
  t331 = (v8741 ^ v8719)
  t332 = (v8750 * v8715)
  t333 = (v8757 ^ v8711)
  t334 = (v8713 << 0x30)
  t335 = (v8768 | v8607)
  t336 = (v8782 * v8761)
  t337 = -(v8784)
  t338 = (v8800 * v8761)
  t339 = (v8806 ^ v8711)
  t340 = (v8808 ^ v8802)
  t341 = (v8822 * v8761)
  t342 = (v8828 - v8824)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v2946)
  t428 = extract<55:48>(v2946)
  t429 = extract<47:40>(v2946)
  t430 = extract<39:32>(v2946)
  t431 = extract<31:24>(v2946)
  t432 = extract<23:16>(v2946)
  t433 = extract<15:8>(v2946)
  t434 = extract<63:56>(v3109)
  t435 = extract<55:48>(v3109)
  t436 = extract<47:40>(v3109)
  t437 = extract<39:32>(v3109)
  t438 = extract<31:24>(v3109)
  t439 = extract<23:16>(v3109)
  t440 = extract<15:8>(v3109)
  t441 = (v3278 - v3285)
  t442 = (extract<31:0>(v3297) & extract<31:0>(v3225))
  t443 = extract<63:56>(v3300)
  t444 = extract<55:48>(v3300)
  t445 = extract<47:40>(v3300)
  t446 = extract<39:32>(v3300)
  t447 = extract<31:24>(v3299)
  t448 = extract<23:16>(v3299)
  t449 = extract<15:8>(v3299)
  t450 = extract<31:0>(v3320)
  t451 = (v3322 & extract<31:0>(v3318))
  t452 = (v3325 + v3325)
  t453 = extract<31:0>((v3320 + v3318))
  t454 = (v3342 - v3333)
  t455 = (extract<31:0>(v3367) & extract<31:0>(v3358))
  t456 = (v3384 & 0x7fffffff)
  t457 = (v3342 & 0x7fffffff)
  t458 = (v3347 & 0x7fffffff)
  t459 = extract<31:0>(v3413)
  t460 = (v3420 & 0x7fffffff)
  t461 = (extract<31:0>(v3413) + extract<31:0>(v3433))
  t462 = (v3387 - v3395)
  t463 = (v3403 - v3395)
  t464 = (v3440 + extract<31:0>(v3464))
  t465 = (v3483 & 0x7fffffff)
  t466 = (v3483 - v3374)
  t467 = (v3502 - extract<31:0>(v3481))
  t468 = (0x7fffffff & v3511)
  t469 = extract<63:56>(v3318)
  t470 = extract<55:48>(v3318)
  t471 = extract<47:40>(v3318)
  t472 = extract<39:32>(v3318)
  t473 = extract<31:24>(v3318)
  t474 = extract<23:16>(v3318)
  t475 = extract<15:8>(v3318)
  t476 = extract<63:56>(v3320)
  t477 = extract<55:48>(v3320)
  t478 = extract<47:40>(v3320)
  t479 = extract<39:32>(v3320)
  t480 = extract<31:24>(v3320)
  t481 = extract<23:16>(v3320)
  t482 = extract<15:8>(v3320)
  t483 = (extract<31:0>(v3575) & extract<31:0>(v3555))
  t484 = (v3423 - v3494)
  t485 = (extract<31:0>(v3433) + extract<31:0>(v3464))
  t486 = (v3614 & 0x7fffffff)
  t487 = (v3520 - v3494)
  t488 = (v3374 + extract<31:0>(v3481))
  t489 = -(v3656)
  t490 = (v3665 & 0x7fffffff)
  t491 = (((extract<7:0>(v3597) + extract<7:0>(v3590)) + (((((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0) & ((v3628 == 1) ? 0x1 : 0x0)) | (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))) - ((((((~(v3475) & ~(v3479)) == 1) ? 0x1 : 0x0) & ((v3679 == 1) ? 0x1 : 0x0)) | (((~(v3648) & ~(v3652)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3582)))
  t492 = zext<?>(v3738)
  t493 = extract<63:56>(v3749)
  t494 = extract<55:48>(v3749)
  t495 = extract<47:40>(v3749)
  t496 = extract<39:32>(v3749)
  t497 = extract<31:24>(v3749)
  t498 = extract<23:16>(v3749)
  t499 = extract<15:8>(v3749)
  t500 = extract<63:56>(v3769)
  t501 = extract<55:48>(v3769)
  t502 = extract<47:40>(v3769)
  t503 = extract<39:32>(v3769)
  t504 = extract<31:24>(v3769)
  t505 = extract<23:16>(v3769)
  t506 = extract<15:8>(v3769)
  t507 = extract<63:56>(v3790)
  t508 = extract<55:48>(v3790)
  t509 = extract<47:40>(v3790)
  t510 = extract<39:32>(v3790)
  t511 = extract<31:24>(v3790)
  t512 = extract<23:16>(v3790)
  t513 = extract<15:8>(v3790)
  t514 = extract<63:56>(v3811)
  t515 = extract<55:48>(v3811)
  t516 = extract<47:40>(v3811)
  t517 = extract<39:32>(v3811)
  t518 = extract<31:24>(v3811)
  t519 = extract<23:16>(v3811)
  t520 = extract<15:8>(v3811)
  t521 = extract<63:56>(v5025)
  t522 = extract<55:48>(v5025)
  t523 = extract<47:40>(v5025)
  t524 = extract<39:32>(v5025)
  t525 = extract<31:24>(v5025)
  t526 = extract<23:16>(v5025)
  t527 = extract<15:8>(v5025)
  t528 = extract<63:56>(v5038)
  t529 = extract<55:48>(v5038)
  t530 = extract<47:40>(v5038)
  t531 = extract<39:32>(v5038)
  t532 = extract<31:24>(v5038)
  t533 = extract<23:16>(v5038)
  t534 = extract<15:8>(v5038)
  t535 = extract<63:56>(v5051)
  t536 = extract<55:48>(v5051)
  t537 = extract<47:40>(v5051)
  t538 = extract<39:32>(v5051)
  t539 = extract<31:24>(v5051)
  t540 = extract<23:16>(v5051)
  t541 = extract<15:8>(v5051)
  t542 = extract<63:56>(v5064)
  t543 = extract<55:48>(v5064)
  t544 = extract<47:40>(v5064)
  t545 = extract<39:32>(v5064)
  t546 = extract<31:24>(v5064)
  t547 = extract<23:16>(v5064)
  t548 = extract<15:8>(v5064)
  t549 = extract<63:56>(v5077)
  t550 = extract<55:48>(v5077)
  t551 = extract<47:40>(v5077)
  t552 = extract<39:32>(v5077)
  t553 = extract<31:24>(v5077)
  t554 = extract<23:16>(v5077)
  t555 = extract<15:8>(v5077)
  t556 = extract<63:56>(v5599)
  t557 = extract<55:48>(v5599)
  t558 = extract<47:40>(v5599)
  t559 = extract<39:32>(v5599)
  t560 = extract<31:24>(v5599)
  t561 = extract<23:16>(v5599)
  t562 = extract<15:8>(v5599)
  t563 = (extract<31:0>(v6374) & 0x1)
  t564 = extract<63:56>(v6377)
  t565 = extract<55:48>(v6377)
  t566 = extract<47:40>(v6377)
  t567 = extract<39:32>(v6377)
  t568 = extract<31:24>(v6376)
  t569 = extract<23:16>(v6376)
  t570 = extract<15:8>(v6376)
  t571 = extract<63:56>(v6446)
  t572 = extract<55:48>(v6446)
  t573 = extract<47:40>(v6446)
  t574 = extract<39:32>(v6446)
  t575 = extract<31:24>(v6446)
  t576 = extract<23:16>(v6446)
  t577 = extract<15:8>(v6446)
  t578 = (extract<31:0>(v6812) & 0x1)
  t579 = extract<63:56>(v6871)
  t580 = extract<55:48>(v6871)
  t581 = extract<47:40>(v6871)
  t582 = extract<39:32>(v6871)
  t583 = extract<31:24>(v6871)
  t584 = extract<23:16>(v6871)
  t585 = extract<15:8>(v6871)
  t586 = extract<63:56>(v6963)
  t587 = extract<55:48>(v6963)
  t588 = extract<47:40>(v6963)
  t589 = extract<39:32>(v6963)
  t590 = extract<31:24>(v6963)
  t591 = extract<23:16>(v6963)
  t592 = extract<15:8>(v6963)
  t593 = extract<63:56>(v6815)
  t594 = extract<55:48>(v6815)
  t595 = extract<47:40>(v6815)
  t596 = extract<39:32>(v6815)
  t597 = extract<31:24>(v6814)
  t598 = extract<23:16>(v6814)
  t599 = extract<15:8>(v6814)
  t600 = extract<63:56>(v7280)
  t601 = extract<55:48>(v7280)
  t602 = extract<47:40>(v7280)
  t603 = extract<39:32>(v7280)
  t604 = extract<31:24>(v7280)
  t605 = extract<23:16>(v7280)
  t606 = extract<15:8>(v7280)
  t607 = extract<63:56>(v7610)
  t608 = extract<55:48>(v7610)
  t609 = extract<47:40>(v7610)
  t610 = extract<39:32>(v7610)
  t611 = extract<31:24>(v7610)
  t612 = extract<23:16>(v7610)
  t613 = extract<15:8>(v7610)
  t614 = extract<63:56>(v7198)
  t615 = extract<55:48>(v7198)
  t616 = extract<47:40>(v7198)
  t617 = extract<39:32>(v7198)
  t618 = extract<31:24>(v7198)
  t619 = extract<23:16>(v7198)
  t620 = extract<15:8>(v7198)
  t621 = extract<63:56>(v7634)
  t622 = extract<55:48>(v7634)
  t623 = extract<47:40>(v7634)
  t624 = extract<39:32>(v7634)
  t625 = extract<31:24>(v7634)
  t626 = extract<23:16>(v7634)
  t627 = extract<15:8>(v7634)
  t628 = extract<63:56>(v7361)
  t629 = extract<55:48>(v7361)
  t630 = extract<47:40>(v7361)
  t631 = extract<39:32>(v7361)
  t632 = extract<31:24>(v7361)
  t633 = extract<23:16>(v7361)
  t634 = extract<15:8>(v7361)
  t635 = extract<63:56>(v7714)
  t636 = extract<55:48>(v7714)
  t637 = extract<47:40>(v7714)
  t638 = extract<39:32>(v7714)
  t639 = extract<31:24>(v7714)
  t640 = extract<23:16>(v7714)
  t641 = extract<15:8>(v7714)
  t642 = extract<63:56>(v7788)
  t643 = extract<55:48>(v7788)
  t644 = extract<47:40>(v7788)
  t645 = extract<39:32>(v7788)
  t646 = extract<31:24>(v7788)
  t647 = extract<23:16>(v7788)
  t648 = extract<15:8>(v7788)
  t649 = extract<63:56>(v7807)
  t650 = extract<55:48>(v7807)
  t651 = extract<47:40>(v7807)
  t652 = extract<39:32>(v7807)
  t653 = extract<31:24>(v7807)
  t654 = extract<23:16>(v7807)
  t655 = extract<15:8>(v7807)
  t656 = extract<63:56>(v8046)
  t657 = extract<55:48>(v8046)
  t658 = extract<47:40>(v8046)
  t659 = extract<39:32>(v8046)
  t660 = extract<31:24>(v8046)
  t661 = extract<23:16>(v8046)
  t662 = extract<15:8>(v8046)
  t663 = extract<63:56>(v8218)
  t664 = extract<55:48>(v8218)
  t665 = extract<47:40>(v8218)
  t666 = extract<39:32>(v8218)
  t667 = extract<31:24>(v8218)
  t668 = extract<23:16>(v8218)
  t669 = extract<15:8>(v8218)
  t670 = extract<63:56>(v8333)
  t671 = extract<55:48>(v8333)
  t672 = extract<47:40>(v8333)
  t673 = extract<39:32>(v8333)
  t674 = extract<31:24>(v8333)
  t675 = extract<23:16>(v8333)
  t676 = extract<15:8>(v8333)
  t677 = extract<63:56>(v8589)
  t678 = extract<55:48>(v8589)
  t679 = extract<47:40>(v8589)
  t680 = extract<39:32>(v8589)
  t681 = extract<31:24>(v8589)
  t682 = extract<23:16>(v8589)
  t683 = extract<15:8>(v8589)
  t684 = extract<63:56>(v8597)
  t685 = extract<55:48>(v8597)
  t686 = extract<47:40>(v8597)
  t687 = extract<39:32>(v8597)
  t688 = extract<31:24>(v8597)
  t689 = extract<23:16>(v8597)
  t690 = extract<15:8>(v8597)
  t691 = extract<63:56>(v8629)
  t692 = extract<55:48>(v8629)
  t693 = extract<47:40>(v8629)
  t694 = extract<39:32>(v8629)
  t695 = extract<31:24>(v8629)
  t696 = extract<23:16>(v8629)
  t697 = extract<15:8>(v8629)
  t698 = extract<63:56>(v8627)
  t699 = extract<55:48>(v8627)
  t700 = extract<47:40>(v8627)
  t701 = extract<39:32>(v8627)
  t702 = extract<31:24>(v8627)
  t703 = extract<23:16>(v8627)
  t704 = extract<15:8>(v8627)
  t705 = extract<7:0>(v8775)
  t706 = (0x2 * extract<7:0>(v8775))
  t707 = (0x3 * extract<7:0>(v8775))
  t708 = (0x4 * extract<7:0>(v8775))
  t709 = (0x5 * extract<7:0>(v8775))
  t710 = (0x6 * extract<7:0>(v8775))
  t711 = (0x7 * extract<7:0>(v8775))
  t712 = (0x8 * extract<7:0>(v8775))
  t713 = (0x9 * extract<7:0>(v8775))
  t714 = (0xa * extract<7:0>(v8775))
  t715 = (0xb * extract<7:0>(v8775))
  t716 = (0xc * extract<7:0>(v8775))
  t717 = (0xd * extract<7:0>(v8775))
  t718 = (0xe * extract<7:0>(v8775))
  t719 = (0xf * extract<7:0>(v8775))
  t720 = (0x10 * extract<7:0>(v8775))
  t721 = (0x11 * extract<7:0>(v8775))
  t722 = (0x12 * extract<7:0>(v8775))
  t723 = (0x13 * extract<7:0>(v8775))
  t724 = (0x14 * extract<7:0>(v8775))
  t725 = (0x15 * extract<7:0>(v8775))
  t726 = (0x16 * extract<7:0>(v8775))
  t727 = (0x17 * extract<7:0>(v8775))
  t728 = (0x18 * extract<7:0>(v8775))
  t729 = (0x19 * extract<7:0>(v8775))
  t730 = (0x1a * extract<7:0>(v8775))
  t731 = (0x1b * extract<7:0>(v8775))
  t732 = (0x1c * extract<7:0>(v8775))
  t733 = (0x1d * extract<7:0>(v8775))
  t734 = (0x1e * extract<7:0>(v8775))
  t735 = (0x1f * extract<7:0>(v8775))
  t736 = (0x20 * extract<7:0>(v8775))
  t737 = (0x21 * extract<7:0>(v8775))
  t738 = (0x22 * extract<7:0>(v8775))
  t739 = (0x23 * extract<7:0>(v8775))
  t740 = (0x24 * extract<7:0>(v8775))
  t741 = (0x25 * extract<7:0>(v8775))
  t742 = (0x26 * extract<7:0>(v8775))
  t743 = (0x27 * extract<7:0>(v8775))
  t744 = (0x28 * extract<7:0>(v8775))
  t745 = (0x29 * extract<7:0>(v8775))
  t746 = (0x2a * extract<7:0>(v8775))
  t747 = (0x2b * extract<7:0>(v8775))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142694124: mov rax, qword ptr [r12]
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

    // 0x141600c53: imul rcx, rax
    rcx = v3872;

    // 0x141600c57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2794;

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

    // 0x141600d56: imul r15, r9
    r15 = v3987;

    // 0x141600d61: imul r12, r9
    r12 = v4016;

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

    // 0x141600ea1: imul rdx, rbx
    rdx = v4522;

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

    // 0x1416010cc: mov r9, qword ptr [rbp - 0x88]
    r9 = v4176;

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

    // 0x14160117d: imul rax, qword ptr [rbp - 0x60]
    rax = v5435;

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

    // 0x1416015d8: imul r15, rdx
    r15 = v6778;

    // 0x1416015dc: or rcx, r12
    rcx = t196;

    // 0x1416015e4: sete bl
    rbx = t197;

    // 0x1416015e7: and ebx, esi
    rbx = t198;

    // 0x1416015f3: xor rax, r12
    rax = t199;

    // 0x1416015f6: imul rax, r12
    rax = t200;

    // 0x1416015fa: mov rcx, rax
    rcx = v6831;

    // 0x1416015fd: shr rcx, 0x3c
    rcx = t201;

    // 0x141601601: mov rsi, rax
    rsi = v6831;

    // 0x141601604: shr rsi, 0x20
    rsi = t202;

    // 0x141601608: shr rsi, cl
    rsi = t203;

    // 0x14160160b: xor rsi, rax
    rsi = t204;

    // 0x14160160e: imul rsi, r12
    rsi = t205;

    // 0x141601612: xor rsi, r14
    rsi = t206;

    // 0x141601619: mov rcx, rsi
    rcx = v6871;

    // 0x14160161c: sub rcx, r10
    rcx = t207;

    // 0x14160161f: sub rcx, r11
    rcx = t208;

    // 0x141601622: sub rcx, r9
    rcx = t209;

    // 0x141601625: sub rcx, r15
    rcx = t210;

    // 0x141601632: add rax, rcx
    rax = t211;

    // 0x141601635: add r8, qword ptr [rbp - 8]
    r8 = t212;

    // 0x141601639: add r8, r15
    r8 = t213;

    // 0x141601646: add rcx, r8
    rcx = t214;

    // 0x141601649: imul rax, rbx
    rax = t215;

    // 0x14160164d: add rcx, rax
    rcx = t216;

    // 0x14160165e: imul r8, qword ptr [rbp - 0x108]
    r8 = t217;

    // 0x141601666: add r8, qword ptr [rbp - 0xb8]
    r8 = t218;

    // 0x14160166d: mov r15, qword ptr [rbp - 0x100]
    r15 = v3790;

    // 0x141601674: mov r9, qword ptr [rbp - 0x20]
    r9 = v5051;

    // 0x141601678: lea r10, [r15 + r9]
    r10 = t219;

    // 0x14160167c: mov r12, qword ptr [rbp - 0x50]
    r12 = v5869;

    // 0x141601680: imul r10, r12
    r10 = v7000;

    // 0x141601684: add r8, r10
    r8 = t220;

    // 0x141601687: mov rax, qword ptr [rbp - 0x110]
    rax = v3811;

    // 0x14160168e: sub rax, r10
    rax = t221;

    // 0x141601691: mov r11, rax
    r11 = v7018;

    // 0x141601694: mov r14, rax
    r14 = v7018;

    // 0x141601697: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5975;

    // 0x14160169b: imul r11, rdi
    r11 = v7026;

    // 0x14160169f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3320;

    // 0x1416016a6: add rcx, r15
    rcx = t222;

    // 0x1416016a9: sub rcx, r10
    rcx = t223;

    // 0x1416016ac: sub rcx, r11
    rcx = t224;

    // 0x1416016af: mov r13, qword ptr [rbp - 0x40]
    r13 = v6348;

    // 0x1416016b3: imul rcx, r13
    rcx = v7054;

    // 0x1416016b7: lea rax, [r11 + rcx]
    rax = t225;

    // 0x1416016bb: mov rdx, rcx
    rdx = v7064;

    // 0x1416016be: add r8, rax
    r8 = t226;

    // 0x1416016c1: sub r14, rax
    r14 = t227;

    // 0x1416016c4: mov rax, qword ptr [rbp - 0xa0]
    rax = v2796;

    // 0x1416016d3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5263;

    // 0x1416016da: add rsi, r15
    rsi = v6996;

    // 0x1416016dd: sub rsi, r10
    rsi = t228;

    // 0x1416016e0: sub rsi, r11
    rsi = t229;

    // 0x1416016e3: sub rsi, rdx
    rsi = t230;

    // 0x1416016e6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6377;

    // 0x1416016ea: imul r14, r10
    r14 = t231;

    // 0x1416016ee: add r8, r14
    r8 = t232;

    // 0x1416016f1: sub rsi, r14
    rsi = t233;

    // 0x1416016f8: mov rcx, rbx
    rcx = v6815;

    // 0x1416016fb: mov r11, qword ptr [rbp - 0x10]
    r11 = v6786;

    // 0x1416016ff: or rcx, r11
    rcx = t234;

    // 0x141601702: imul rsi, rcx
    rsi = t235;

    // 0x141601706: mov r15, rcx
    r15 = v7185;

    // 0x141601709: add rsi, r8
    rsi = t236;

    // 0x141601716: mov r8, qword ptr [rbp - 0x78]
    r8 = v5246;

    // 0x14160171e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5025;

    // 0x141601725: sub r8, rcx
    r8 = t237;

    // 0x141601728: imul r8, r13
    r8 = v7216;

    // 0x14160172c: add r8, rcx
    r8 = t238;

    // 0x14160172f: sub rdx, r8
    rdx = t239;

    // 0x141601732: imul rdx, r10
    rdx = t240;

    // 0x141601736: mov rcx, r9
    rcx = v6998;

    // 0x141601739: sub rcx, r8
    rcx = t241;

    // 0x14160173c: add r8, rdx
    r8 = t242;

    // 0x14160173f: sub rcx, rdx
    rcx = t243;

    // 0x141601742: imul rcx, r15
    rcx = t244;

    // 0x141601746: mov r9, r15
    r9 = v7196;

    // 0x141601749: add rcx, r8
    rcx = t245;

    // 0x141601750: mov rdx, r10
    rdx = v7148;

    // 0x141601753: or rdx, r13
    rdx = t246;

    // 0x141601756: mov r8, r11
    r8 = v7183;

    // 0x14160175c: or r8, rbx
    r8 = t247;

    // 0x14160175f: or r8, rdx
    r8 = t248;

    // 0x141601762: or rdi, qword ptr [rbp - 0x30]
    rdi = t249;

    // 0x141601766: or rdi, r8
    rdi = t250;

    // 0x141601769: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3318;

    // 0x141601770: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3749;

    // 0x141601777: sub r13, rcx
    r13 = t251;

    // 0x14160177a: imul r13, rdi
    r13 = t252;

    // 0x14160177e: add r13, rcx
    r13 = t253;

    // 0x14160178e: mov rbx, rax
    rbx = v7088;

    // 0x141601791: mov rax, qword ptr [rbp - 0xe8]
    rax = v5038;

    // 0x141601798: sub r10, rax
    r10 = t254;

    // 0x1416017a5: add r8, r10
    r8 = t255;

    // 0x1416017a8: imul r8, rdx
    r8 = t256;

    // 0x1416017ac: add r8, rax
    r8 = t257;

    // 0x1416017af: mov rax, qword ptr [rbp - 0x58]
    rax = v5263;

    // 0x1416017b3: mov r14, rax
    r14 = v7412;

    // 0x1416017dc: or r10, rdx
    r10 = v7452;

    // 0x14160182b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x141601832: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6963;

    // 0x14160183d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7280;

    // 0x141601851: mov rcx, rax
    rcx = v7608;

    // 0x141601868: sub rax, r8
    rax = t258;

    // 0x14160186b: add rax, r14
    rax = v7692;

    // 0x14160186e: imul rax, r9
    rax = t259;

    // 0x141601872: mov r11, r9
    r11 = v7278;

    // 0x141601875: add rax, r8
    rax = t260;

    // 0x14160188c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5064;

    // 0x141601893: sub rax, rcx
    rax = t261;

    // 0x1416018a0: add r8, rax
    r8 = t262;

    // 0x1416018a3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5869;

    // 0x1416018a7: imul r8, rsi
    r8 = v7754;

    // 0x1416018ab: add r8, rcx
    r8 = t263;

    // 0x1416018ae: mov rax, qword ptr [rbp - 0x28]
    rax = v5077;

    // 0x1416018b2: sub rax, r8
    rax = t264;

    // 0x1416018b5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5975;

    // 0x1416018b9: imul rax, rdx
    rax = v7778;

    // 0x1416018c1: mov rax, qword ptr [rbp - 8]
    rax = v5012;

    // 0x1416018c5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5599;

    // 0x1416018c9: add rax, rcx
    rax = t265;

    // 0x1416018da: sub r10, rax
    r10 = t266;

    // 0x1416018dd: imul r10, rdx
    r10 = v7828;

    // 0x1416018e1: mov rcx, rdx
    rcx = v7786;

    // 0x1416018ee: imul r14, qword ptr [rbp - 0x30]
    r14 = t267;

    // 0x1416018fd: add r13, r14
    r13 = t268;

    // 0x141601900: imul r13, rsi
    r13 = v7850;

    // 0x141601904: sub r14, r13
    r14 = t269;

    // 0x141601911: add r12, r14
    r12 = t270;

    // 0x141601914: imul r12, rdx
    r12 = v7872;

    // 0x141601929: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5105;

    // 0x14160194a: add r15, rsi
    r15 = v7897;

    // 0x141601955: add rcx, rdi
    rcx = v7921;

    // 0x141601962: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5348;

    // 0x14160196d: add rsi, rcx
    rsi = v7939;

    // 0x141601970: add rdx, rcx
    rdx = v7941;

    // 0x14160197d: mov rax, rbx
    rax = v7378;

    // 0x141601983: add rdi, rcx
    rdi = v7965;

    // 0x141601986: mov r9, qword ptr [rbp - 0x40]
    r9 = v6348;

    // 0x14160198a: imul rsi, r9
    rsi = v7945;

    // 0x14160198e: add r15, rsi
    r15 = v7982;

    // 0x141601997: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6377;

    // 0x14160199b: imul rdx, rbx
    rdx = t271;

    // 0x14160199f: add r15, rdx
    r15 = t272;

    // 0x1416019a2: sub rdi, rdx
    rdi = t273;

    // 0x1416019af: add rcx, rdi
    rcx = t274;

    // 0x1416019b2: imul rcx, r11
    rcx = t275;

    // 0x1416019b6: add rcx, r15
    rcx = t276;

    // 0x1416019b9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2792;

    // 0x1416019de: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2794;

    // 0x1416019e9: sub rsi, r8
    rsi = t277;

    // 0x1416019ec: add rsi, rcx
    rsi = t278;

    // 0x1416019ef: mov rax, qword ptr [rbp - 0x28]
    rax = v7788;

    // 0x1416019f3: sub rsi, rax
    rsi = t279;

    // 0x141601a00: add rcx, rsi
    rcx = t280;

    // 0x141601a03: imul rcx, r9
    rcx = v8112;

    // 0x141601a07: sub rdx, r8
    rdx = t281;

    // 0x141601a0a: sub rdx, rax
    rdx = t282;

    // 0x141601a0d: sub rdx, rcx
    rdx = t283;

    // 0x141601a1a: add rsi, rdx
    rsi = t284;

    // 0x141601a1d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5278;

    // 0x141601a24: sub rdi, r8
    rdi = t285;

    // 0x141601a27: lea rdx, [r8 + rax]
    rdx = t286;

    // 0x141601a2b: sub rdi, rax
    rdi = t287;

    // 0x141601a2e: add rdx, rcx
    rdx = t288;

    // 0x141601a31: sub rdi, rcx
    rdi = t289;

    // 0x141601a34: imul rsi, rbx
    rsi = t290;

    // 0x141601a38: add rdx, rsi
    rdx = t291;

    // 0x141601a3b: sub rdi, rsi
    rdi = t292;

    // 0x141601a3e: imul rdi, r11
    rdi = t293;

    // 0x141601a42: add rdi, rdx
    rdi = t294;

    // 0x141601a4c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5599;

    // 0x141601a50: add rcx, r10
    rcx = t295;

    // 0x141601a53: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6446;

    // 0x141601a57: sub rsi, rcx
    rsi = t296;

    // 0x141601a5a: mov rdx, rcx
    rdx = v8239;

    // 0x141601a67: add rcx, rsi
    rcx = t297;

    // 0x141601a6a: mov rax, qword ptr [rbp - 0x70]
    rax = v6871;

    // 0x141601a6e: sub rax, rdx
    rax = t298;

    // 0x141601a71: imul rcx, rbx
    rcx = t299;

    // 0x141601a75: sub rax, rcx
    rax = t300;

    // 0x141601a82: add rdx, rax
    rdx = t301;

    // 0x141601a85: add r10, qword ptr [rbp - 0x20]
    r10 = t302;

    // 0x141601a89: add r10, rcx
    r10 = t303;

    // 0x141601a96: add rcx, r10
    rcx = t304;

    // 0x141601a99: mov r8, qword ptr [rbp - 0x60]
    r8 = v6815;

    // 0x141601a9d: imul rdx, r8
    rdx = t305;

    // 0x141601aa1: add rcx, rdx
    rcx = t306;

    // 0x141601ad1: imul rax, qword ptr [rbp - 0x30]
    rax = t307;

    // 0x141601ad6: sub r14, r12
    r14 = t308;

    // 0x141601ae3: add rcx, r14
    rcx = t309;

    // 0x141601ae6: imul rcx, r9
    rcx = v8397;

    // 0x141601aea: sub r14, rcx
    r14 = t310;

    // 0x141601af7: add rdx, r14
    rdx = t311;

    // 0x141601afa: imul rdx, rbx
    rdx = t312;

    // 0x141601afe: sub r14, rdx
    r14 = t313;

    // 0x141601b0b: add rsi, r14
    rsi = t314;

    // 0x141601b0e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8441;

    // 0x141601b13: sub r14, rsi
    r14 = t315;

    // 0x141601b20: add rdi, r14
    rdi = t316;

    // 0x141601b23: imul rdi, r8
    rdi = t317;

    // 0x141601b27: add rax, qword ptr [rbp - 0xc0]
    rax = t318;

    // 0x141601b2e: add rax, r13
    rax = t319;

    // 0x141601b31: add rax, r12
    rax = t320;

    // 0x141601b34: add rax, rcx
    rax = t321;

    // 0x141601b37: add rax, rdx
    rax = t322;

    // 0x141601b3a: add rax, rsi
    rax = t323;

    // 0x141601b3d: add rax, rdi
    rax = t324;

    // 0x141601b4a: add rcx, rax
    rcx = t325;

    // 0x141601b4d: add rcx, qword ptr [rbp - 0x18]
    rcx = t326;

    // 0x141601b51: mov r12, r15
    r12 = v8054;

    // 0x141601b5b: pop rbp
    rbp = v2057;

    // 0x1403cab00: mov rsp, r12
    rsp = v8549;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7198;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7634;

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
    rsi = v7361;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7714;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8046;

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
    rdx = v8218;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8583;

    // 0x14014ff7b: mov rax, rcx
    rax = v8577;

    // 0x14014ff88: mov r10, rsi
    r10 = v8711;

    // 0x14014ff8b: imul r10, r8
    r10 = t327;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8719;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t328;

    // 0x14014ff96: mov rcx, r10
    rcx = v8719;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t329;

    // 0x14014ff9d: shr rbx, cl
    rbx = t330;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8633;

    // 0x14014ffa3: xor rbx, r10
    rbx = t331;

    // 0x14014ffa6: imul rbx, r8
    rbx = t332;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t333;

    // 0x14014ffad: shl rax, 0x30
    rax = t334;

    // 0x14014ffb1: or rax, r9
    rax = t335;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t336;

    // 0x14014ffc9: neg rcx
    rcx = t337;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t338;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t339;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t340;

    // 0x14014fff8: imul rdx, rbx
    rdx = t341;

    // 0x140150003: sub r9, rdx
    r9 = t342;

    // 0x140150006: mov rdx, rax
    rdx = v8775;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1404924cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142694135: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142694146: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141600904: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141600922: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0x75;
    *(uint8_t*)0x7fff001fed95 = 0x39;
    *(uint8_t*)0x7fff001fed94 = 0x53;
    *(uint8_t*)0x7fff001fed93 = 0xc5;
    *(uint8_t*)0x7fff001fed92 = 0x3;
    *(uint8_t*)0x7fff001fed91 = 0x6b;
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
    *(bytes<0>*)<sym> = 0x6580b7f806e064c1;

    // 0x14160097e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6580b7f806e064c2;

    // 0x141600984: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x141600994: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bb3adc4b06a451c;

    // 0x14160099b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x1416009b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bb3adc4b06a451b;

    // 0x1416009eb: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x141600a42: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t427;
    *(uint8_t*)0x7fff001fede6 = t428;
    *(uint8_t*)0x7fff001fede5 = t429;
    *(uint8_t*)0x7fff001fede4 = t430;
    *(uint8_t*)0x7fff001fede3 = t431;
    *(uint8_t*)0x7fff001fede2 = t432;
    *(uint8_t*)0x7fff001fede1 = t433;
    *(uint64_t*)0x7fff001fede0 = v2946;

    // 0x141600a6b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v3109;

    // 0x141600abe: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x141600ac9: and eax, esi
    *(bytes<0>*)<sym> = t442;

    // 0x141600acb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v3300;

    // 0x141600ade: mov esi, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x141600ae1: and esi, r12d
    *(bytes<0>*)<sym> = t451;

    // 0x141600ae4: add esi, esi
    *(bytes<0>*)<sym> = t452;

    // 0x141600ae6: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t453;

    // 0x141600aed: sub ecx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x141600afd: and esi, edi
    *(bytes<0>*)<sym> = t455;

    // 0x141600b05: mov ebx, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x141600b08: and ebx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x141600b0b: and r11d, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x141600b0e: and ecx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x141600b18: mov r10d, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x141600b1b: and r10d, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x141600b25: add r14d, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x141600b2a: cmp ebx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x141600b33: cmp ecx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x141600b39: add r14d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x141600b3f: and r11d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x141600b42: sub r14d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x141600b45: sub r14d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x141600b48: and r8d, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x141600b52: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t469;
    *(uint8_t*)0x7fff001fed86 = t470;
    *(uint8_t*)0x7fff001fed85 = t471;
    *(uint8_t*)0x7fff001fed84 = t472;
    *(uint8_t*)0x7fff001fed83 = t473;
    *(uint8_t*)0x7fff001fed82 = t474;
    *(uint8_t*)0x7fff001fed81 = t475;
    *(uint64_t*)0x7fff001fed80 = v3318;

    // 0x141600b60: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t476;
    *(uint8_t*)0x7fff001fed1e = t477;
    *(uint8_t*)0x7fff001fed1d = t478;
    *(uint8_t*)0x7fff001fed1c = t479;
    *(uint8_t*)0x7fff001fed1b = t480;
    *(uint8_t*)0x7fff001fed1a = t481;
    *(uint8_t*)0x7fff001fed19 = t482;
    *(uint64_t*)0x7fff001fed18 = v3320;

    // 0x141600b6e: and eax, r14d
    *(bytes<0>*)<sym> = t483;

    // 0x141600b79: cmp r10d, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x141600b80: add r9d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x141600b83: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t486;

    // 0x141600b94: cmp r8d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x141600b9b: add esi, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x141600b9d: neg esi
    *(bytes<0>*)<sym> = t489;

    // 0x141600b9f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x141600bc7: movzx ecx, r15b
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x141600bd2: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v3749;

    // 0x141600be1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t500;
    *(uint8_t*)0x7fff001fed2e = t501;
    *(uint8_t*)0x7fff001fed2d = t502;
    *(uint8_t*)0x7fff001fed2c = t503;
    *(uint8_t*)0x7fff001fed2b = t504;
    *(uint8_t*)0x7fff001fed2a = t505;
    *(uint8_t*)0x7fff001fed29 = t506;
    *(uint64_t*)0x7fff001fed28 = v3769;

    // 0x141600bf9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t507;
    *(uint8_t*)0x7fff001fed36 = t508;
    *(uint8_t*)0x7fff001fed35 = t509;
    *(uint8_t*)0x7fff001fed34 = t510;
    *(uint8_t*)0x7fff001fed33 = t511;
    *(uint8_t*)0x7fff001fed32 = t512;
    *(uint8_t*)0x7fff001fed31 = t513;
    *(uint64_t*)0x7fff001fed30 = v3790;

    // 0x141600c07: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t514;
    *(uint8_t*)0x7fff001fed26 = t515;
    *(uint8_t*)0x7fff001fed25 = t516;
    *(uint8_t*)0x7fff001fed24 = t517;
    *(uint8_t*)0x7fff001fed23 = t518;
    *(uint8_t*)0x7fff001fed22 = t519;
    *(uint8_t*)0x7fff001fed21 = t520;
    *(uint64_t*)0x7fff001fed20 = v3811;

    // 0x141600c2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fa92f7d36e29c8c;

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
    *(uint8_t*)0x7fff001fed5f = 0x85;
    *(uint8_t*)0x7fff001fed5e = 0x4f;
    *(uint8_t*)0x7fff001fed5d = 0x2a;
    *(uint8_t*)0x7fff001fed5c = 0xe7;
    *(uint8_t*)0x7fff001fed5b = 0xb9;
    *(uint8_t*)0x7fff001fed5a = 0x4f;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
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
    *(uint8_t*)0x7fff001fed57 = t521;
    *(uint8_t*)0x7fff001fed56 = t522;
    *(uint8_t*)0x7fff001fed55 = t523;
    *(uint8_t*)0x7fff001fed54 = t524;
    *(uint8_t*)0x7fff001fed53 = t525;
    *(uint8_t*)0x7fff001fed52 = t526;
    *(uint8_t*)0x7fff001fed51 = t527;
    *(uint64_t*)0x7fff001fed50 = v5025;

    // 0x141601010: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t528;
    *(uint8_t*)0x7fff001fed4e = t529;
    *(uint8_t*)0x7fff001fed4d = t530;
    *(uint8_t*)0x7fff001fed4c = t531;
    *(uint8_t*)0x7fff001fed4b = t532;
    *(uint8_t*)0x7fff001fed4a = t533;
    *(uint8_t*)0x7fff001fed49 = t534;
    *(uint64_t*)0x7fff001fed48 = v5038;

    // 0x14160101e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t535;
    *(uint8_t*)0x7fff001fee16 = t536;
    *(uint8_t*)0x7fff001fee15 = t537;
    *(uint8_t*)0x7fff001fee14 = t538;
    *(uint8_t*)0x7fff001fee13 = t539;
    *(uint8_t*)0x7fff001fee12 = t540;
    *(uint8_t*)0x7fff001fee11 = t541;
    *(uint64_t*)0x7fff001fee10 = v5051;

    // 0x141601029: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t542;
    *(uint8_t*)0x7fff001fed3e = t543;
    *(uint8_t*)0x7fff001fed3d = t544;
    *(uint8_t*)0x7fff001fed3c = t545;
    *(uint8_t*)0x7fff001fed3b = t546;
    *(uint8_t*)0x7fff001fed3a = t547;
    *(uint8_t*)0x7fff001fed39 = t548;
    *(uint64_t*)0x7fff001fed38 = v5064;

    // 0x141601037: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t549;
    *(uint8_t*)0x7fff001fee0e = t550;
    *(uint8_t*)0x7fff001fee0d = t551;
    *(uint8_t*)0x7fff001fee0c = t552;
    *(uint8_t*)0x7fff001fee0b = t553;
    *(uint8_t*)0x7fff001fee0a = t554;
    *(uint8_t*)0x7fff001fee09 = t555;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5483;

    // 0x1416011f3: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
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
    *(bytes<0>*)<sym> = t563;

    // 0x141601481: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v6377;

    // 0x1416014b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t571;
    *(uint8_t*)0x7fff001fedb6 = t572;
    *(uint8_t*)0x7fff001fedb5 = t573;
    *(uint8_t*)0x7fff001fedb4 = t574;
    *(uint8_t*)0x7fff001fedb3 = t575;
    *(uint8_t*)0x7fff001fedb2 = t576;
    *(uint8_t*)0x7fff001fedb1 = t577;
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

    // 0x1416015e7: and ebx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x141601615: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t579;
    *(uint8_t*)0x7fff001fedc6 = t580;
    *(uint8_t*)0x7fff001fedc5 = t581;
    *(uint8_t*)0x7fff001fedc4 = t582;
    *(uint8_t*)0x7fff001fedc3 = t583;
    *(uint8_t*)0x7fff001fedc2 = t584;
    *(uint8_t*)0x7fff001fedc1 = t585;
    *(uint64_t*)0x7fff001fedc0 = v6871;

    // 0x141601650: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t586;
    *(uint8_t*)0x7fff001fee1e = t587;
    *(uint8_t*)0x7fff001fee1d = t588;
    *(uint8_t*)0x7fff001fee1c = t589;
    *(uint8_t*)0x7fff001fee1b = t590;
    *(uint8_t*)0x7fff001fee1a = t591;
    *(uint8_t*)0x7fff001fee19 = t592;
    *(uint64_t*)0x7fff001fee18 = v6963;

    // 0x1416016f4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t593;
    *(uint8_t*)0x7fff001fedd6 = t594;
    *(uint8_t*)0x7fff001fedd5 = t595;
    *(uint8_t*)0x7fff001fedd4 = t596;
    *(uint8_t*)0x7fff001fedd3 = t597;
    *(uint8_t*)0x7fff001fedd2 = t598;
    *(uint8_t*)0x7fff001fedd1 = t599;
    *(uint64_t*)0x7fff001fedd0 = v6815;

    // 0x14160174c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t600;
    *(uint8_t*)0x7fff001fee16 = t601;
    *(uint8_t*)0x7fff001fee15 = t602;
    *(uint8_t*)0x7fff001fee14 = t603;
    *(uint8_t*)0x7fff001fee13 = t604;
    *(uint8_t*)0x7fff001fee12 = t605;
    *(uint8_t*)0x7fff001fee11 = t606;
    *(uint64_t*)0x7fff001fee10 = v7280;

    // 0x1416017f8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x14160180b: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141601817: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141601828: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141601836: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v7610;

    // 0x141601839: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t614;
    *(uint8_t*)0x7fff001fee4e = t615;
    *(uint8_t*)0x7fff001fee4d = t616;
    *(uint8_t*)0x7fff001fee4c = t617;
    *(uint8_t*)0x7fff001fee4b = t618;
    *(uint8_t*)0x7fff001fee4a = t619;
    *(uint8_t*)0x7fff001fee49 = t620;
    *(uint64_t*)0x7fff001fee48 = v7198;

    // 0x141601841: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t621;
    *(uint8_t*)0x7fff001fee76 = t622;
    *(uint8_t*)0x7fff001fee75 = t623;
    *(uint8_t*)0x7fff001fee74 = t624;
    *(uint8_t*)0x7fff001fee73 = t625;
    *(uint8_t*)0x7fff001fee72 = t626;
    *(uint8_t*)0x7fff001fee71 = t627;
    *(uint64_t*)0x7fff001fee70 = v7634;

    // 0x14160184a: mov qword ptr [rax + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t628;
    *(uint8_t*)0x7fff001feece = t629;
    *(uint8_t*)0x7fff001feecd = t630;
    *(uint8_t*)0x7fff001feecc = t631;
    *(uint8_t*)0x7fff001feecb = t632;
    *(uint8_t*)0x7fff001feeca = t633;
    *(uint8_t*)0x7fff001feec9 = t634;
    *(uint64_t*)0x7fff001feec8 = v7361;

    // 0x141601878: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t635;
    *(uint8_t*)0x7fff001fef2e = t636;
    *(uint8_t*)0x7fff001fef2d = t637;
    *(uint8_t*)0x7fff001fef2c = t638;
    *(uint8_t*)0x7fff001fef2b = t639;
    *(uint8_t*)0x7fff001fef2a = t640;
    *(uint8_t*)0x7fff001fef29 = t641;
    *(uint64_t*)0x7fff001fef28 = v7714;

    // 0x1416018bd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t642;
    *(uint8_t*)0x7fff001fee0e = t643;
    *(uint8_t*)0x7fff001fee0d = t644;
    *(uint8_t*)0x7fff001fee0c = t645;
    *(uint8_t*)0x7fff001fee0b = t646;
    *(uint8_t*)0x7fff001fee0a = t647;
    *(uint8_t*)0x7fff001fee09 = t648;
    *(uint64_t*)0x7fff001fee08 = v7788;

    // 0x1416018cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t649;
    *(uint8_t*)0x7fff001fee16 = t650;
    *(uint8_t*)0x7fff001fee15 = t651;
    *(uint8_t*)0x7fff001fee14 = t652;
    *(uint8_t*)0x7fff001fee13 = t653;
    *(uint8_t*)0x7fff001fee12 = t654;
    *(uint8_t*)0x7fff001fee11 = t655;
    *(uint64_t*)0x7fff001fee10 = v7807;

    // 0x1416019c0: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t656;
    *(uint8_t*)0x7fff001fef36 = t657;
    *(uint8_t*)0x7fff001fef35 = t658;
    *(uint8_t*)0x7fff001fef34 = t659;
    *(uint8_t*)0x7fff001fef33 = t660;
    *(uint8_t*)0x7fff001fef32 = t661;
    *(uint8_t*)0x7fff001fef31 = t662;
    *(uint64_t*)0x7fff001fef30 = v8046;

    // 0x141601a45: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t663;
    *(uint8_t*)0x7fff001fefb6 = t664;
    *(uint8_t*)0x7fff001fefb5 = t665;
    *(uint8_t*)0x7fff001fefb4 = t666;
    *(uint8_t*)0x7fff001fefb3 = t667;
    *(uint8_t*)0x7fff001fefb2 = t668;
    *(uint8_t*)0x7fff001fefb1 = t669;
    *(uint64_t*)0x7fff001fefb0 = v8218;

    // 0x141601aa4: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t670;
    *(uint8_t*)0x7fff001fefde = t671;
    *(uint8_t*)0x7fff001fefdd = t672;
    *(uint8_t*)0x7fff001fefdc = t673;
    *(uint8_t*)0x7fff001fefdb = t674;
    *(uint8_t*)0x7fff001fefda = t675;
    *(uint8_t*)0x7fff001fefd9 = t676;
    *(uint64_t*)0x7fff001fefd8 = v8333;

    // 0x141601ac0: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8362;

    // 0x1403cab03: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403cab08;

    // 0x1403cab10: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403cab14;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t677;
    *(uint8_t*)0x7fff001feff6 = t678;
    *(uint8_t*)0x7fff001feff5 = t679;
    *(uint8_t*)0x7fff001feff4 = t680;
    *(uint8_t*)0x7fff001feff3 = t681;
    *(uint8_t*)0x7fff001feff2 = t682;
    *(uint8_t*)0x7fff001feff1 = t683;
    *(uint64_t*)0x7fff001feff0 = v8589;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v8597;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v8629;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t698;
    *(uint8_t*)0x7fff001fefde = t699;
    *(uint8_t*)0x7fff001fefdd = t700;
    *(uint8_t*)0x7fff001fefdc = t701;
    *(uint8_t*)0x7fff001fefdb = t702;
    *(uint8_t*)0x7fff001fefda = t703;
    *(uint8_t*)0x7fff001fefd9 = t704;
    *(uint64_t*)0x7fff001fefd8 = v8627;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;
```
