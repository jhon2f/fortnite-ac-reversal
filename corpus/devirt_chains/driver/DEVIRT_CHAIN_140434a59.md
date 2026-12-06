# Devirtualized pseudocode — chain driver_140434a59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434a59` |
| seed | `0x90beb36f5fe7d0ec` |
| insns_emulated | `1357` |
| expected_insns | `1296` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14041d5e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1171 |
| raw mem_writes | 1701 |
| stmts after lifting | 2872 |
| constant-only writes before fold | 1304 |
| constant-only writes after fold  | 1304 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 934 |
| CSE duplicate RHS avoided | 16 |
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
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2978 ^ v2976)
    t3 = (v2980 * v2976)
    t4 = (v2991 >> 0x3c)
    t5 = (v3000 >> 0x20)
    t6 = (v3002 >> (zext<64>(extract<7:0>(v2993)) & 0x3f))
    t7 = (v3018 ^ v3016)
    t8 = (v3020 * v3016)
    t9 = (v3031 >> 0x3c)
   t10 = (v3040 >> 0x20)
   t11 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t12 = (v3009 ^ v2987)
   t13 = (v3056 * v2976)
   t14 = (v3049 ^ v3027)
   t15 = (v3067 * v3016)
   t16 = (v3063 ^ v3074)
   t17 = (v3085 + v3078)
   t18 = (v3108 ^ v3106)
   t19 = (v3110 * v3106)
   t20 = (v3121 >> 0x3c)
   t21 = (v3130 >> 0x20)
   t22 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t23 = (v3139 ^ v3117)
   t24 = (v3146 * v3106)
   t25 = (v3153 ^ v3074)
   t26 = (v3164 ^ v3157)
   t27 = (v3175 ^ v3173)
   t28 = (v3188 * v3173)
   t29 = (v3199 >> 0x3c)
   t30 = (v3208 >> 0x20)
   t31 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t32 = (v3217 ^ v3195)
   t33 = (v3224 * v3173)
   t34 = (v3231 ^ v3074)
   t35 = (v3242 ^ v3235)
   t36 = (v3244 | v3166)
   t37 = concat(0x0, ((v3263 == 1) ? 0x1 : 0x0))
   t38 = (v3269 ^ v3267)
   t39 = (v3271 * v3267)
   t40 = (v3282 >> 0x3c)
   t41 = (v3291 >> 0x20)
   t42 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t43 = (v3300 ^ v3278)
   t44 = (v3411 * v3267)
   t45 = (v3418 ^ v3074)
   t46 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3597)
   t48 = (v3598 * v3087)
   t49 = (v3396 + v3605)
   t50 = (v3869 - v3628)
   t51 = concat(extract<63:8>(v3628), 0x0)
   t52 = (v4055 - v3871)
   t53 = (v4083 - v3881)
   t54 = (v4097 ^ v4093)
   t55 = (v4099 * v4093)
   t56 = (v4110 >> 0x3c)
   t57 = (v4119 >> 0x20)
   t58 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t59 = (v4135 + v4085)
   t60 = (v4128 ^ v4106)
   t61 = (v4145 * v4093)
   t62 = (v4158 ^ v4156)
   t63 = (v4162 * v4156)
   t64 = (v4173 >> 0x3c)
   t65 = (v4182 >> 0x20)
   t66 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t67 = (v4191 ^ v4169)
   t68 = (v4198 * v4156)
   t69 = (v4152 ^ v4205)
   t70 = (v4216 ^ v4209)
   t71 = (v4227 ^ v4225)
   t72 = (v4229 * v4225)
   t73 = (v4240 >> 0x3c)
   t74 = (v4249 >> 0x20)
   t75 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t76 = (v4258 ^ v4236)
   t77 = (v4265 * v4225)
   t78 = (v4272 ^ v4205)
   t79 = (v4283 ^ v4276)
   t80 = (v4070 + v3881)
   t81 = (v4343 - v4335)
   t82 = (v4285 | v4218)
   t83 = concat(extract<63:8>(v4218), ((v4362 == 1) ? 0x1 : 0x0))
   t84 = (v4370 ^ v4366)
   t85 = (v4372 * v4366)
   t86 = (v4383 >> 0x3c)
   t87 = (v4392 >> 0x20)
   t88 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t89 = (v4401 ^ v4379)
   t90 = (v4408 * v4366)
   t91 = (v4415 ^ v4205)
   t92 = concat(0x0, ((v4448 == 1) ? 0x1 : 0x0))
   t93 = (v4456 ^ v4454)
   t94 = (v4458 * v4454)
   t95 = (v4469 >> 0x3c)
   t96 = (v4478 >> 0x20)
   t97 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t98 = (v4487 ^ v4465)
   t99 = (v4514 * v4454)
  t100 = (v4521 ^ v4205)
  t101 = (v4525 - v4335)
  t102 = (v4601 + v4551)
  t103 = (v4636 - v4628)
  t104 = (v4978 - v4335)
  t105 = (v5017 + v5009)
  t106 = (v3881 + v5027)
  t107 = (v5061 + v5053)
  t108 = (v5152 - v5154)
  t109 = (v5180 + v5154)
  t110 = (v5154 - v5150)
  t111 = (v5211 + v5150)
  t112 = (v5236 - v5234)
  t113 = (v5246 + v5234)
  t114 = -(v5234)
  t115 = (v5277 + v5234)
  t116 = -(v5150)
  t117 = (v5310 + v5150)
  t118 = (v5234 - v5087)
  t119 = (v5343 + v5341)
  t120 = (v5359 + v5353)
  t121 = (v5404 - v3871)
  t122 = (v4062 - v5416)
  t123 = (v5428 + v5420)
  t124 = (v5486 + v5484)
  t125 = (v5488 + v5416)
  t126 = (v5506 + v5504)
  t127 = (v5618 + v5075)
  t128 = zext<?>(v5734)
  t129 = zext<?>(v5795)
  t130 = zext<?>(v5886)
  t131 = zext<?>(v5947)
  t132 = zext<?>(v5978)
  t133 = zext<?>(v6009)
  t134 = zext<?>(v6190)
  t135 = zext<?>(v6281)
  t136 = zext<?>(v6342)
  t137 = zext<?>(v6433)
  t138 = (v6486 + v6484)
  t139 = (v6507 + v6484)
  t140 = (v6488 + 0x140003dc3)
  t141 = (v6536 + v6528)
  t142 = (v6576 ^ v6574)
  t143 = (v6606 - v6578)
  t144 = (v6616 + v6608)
  t145 = concat(extract<63:8>(v5650), (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v6655) & ~(v6659)) == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((v6674 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v6674 == 1) ? 0x1 : 0x0) | (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0)))
  t149 = zext<?>(v6703)
  t150 = (v6618 * v6704)
  t151 = (v6578 + v6572)
  t152 = (v6721 + v6717)
  t153 = (v6737 ^ v6574)
  t154 = (v6746 + v6739)
  t155 = (v6758 ^ v6756)
  t156 = (v6760 * v6756)
  t157 = (v6771 >> 0x3c)
  t158 = (v6780 >> 0x20)
  t159 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
  t160 = (v6798 ^ v6796)
  t161 = (v6800 * v6796)
  t162 = (v6811 >> 0x3c)
  t163 = (v6820 >> 0x20)
  t164 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
  t165 = (v6789 ^ v6767)
  t166 = (v6836 * v6756)
  t167 = (v6829 ^ v6807)
  t168 = (v6847 * v6796)
  t169 = (v6843 ^ v6854)
  t170 = (v6865 + v6858)
  t171 = (v6888 ^ v6886)
  t172 = (v6890 * v6886)
  t173 = (v6901 >> 0x3c)
  t174 = (v6910 >> 0x20)
  t175 = (v6912 >> (zext<64>(extract<7:0>(v6903)) & 0x3f))
  t176 = (v6919 ^ v6897)
  t177 = (v6926 * v6886)
  t178 = (v6933 ^ v6854)
  t179 = (v6944 ^ v6937)
  t180 = (v6955 ^ v6953)
  t181 = (v6968 * v6953)
  t182 = (v6979 >> 0x3c)
  t183 = (v6988 >> 0x20)
  t184 = (v6990 >> (zext<64>(extract<7:0>(v6981)) & 0x3f))
  t185 = (v6997 ^ v6975)
  t186 = (v7004 * v6953)
  t187 = (v7011 ^ v6854)
  t188 = (v7022 ^ v7015)
  t189 = (v7024 | v6946)
  t190 = concat(0x0, ((v7043 == 1) ? 0x1 : 0x0))
  t191 = (v7049 ^ v7047)
  t192 = (v7051 * v7047)
  t193 = (v7062 >> 0x3c)
  t194 = (v7071 >> 0x20)
  t195 = (v7073 >> (zext<64>(extract<7:0>(v7064)) & 0x3f))
  t196 = (v7080 ^ v7058)
  t197 = (v7191 * v7047)
  t198 = (v7198 ^ v6854)
  t199 = concat(0x0, ((v7224 == 1) ? 0x1 : 0x0))
  t200 = (v7228 ^ v6574)
  t201 = (v7237 - v7230)
  t202 = (v7247 + v7239)
  t203 = (v7249 * v7257)
  t204 = (v7230 + v7263)
  t205 = (v7265 + v7259)
  t206 = (v7290 ^ v6574)
  t207 = (v6587 - v7292)
  t208 = (v7307 + v7299)
  t209 = (v7309 * v7257)
  t210 = (v7292 + v7263)
  t211 = (v7321 + v7317)
  t212 = (v7337 ^ v6574)
  t213 = (v7348 + v7339)
  t214 = zext<?>(v7377)
  t215 = (v7378 * v6867)
  t216 = (v7176 + v7385)
  t217 = concat(0x0, (((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0))
  t218 = (v7435 ^ v7431)
  t219 = (v7437 * v7431)
  t220 = (v7448 >> 0x3c)
  t221 = (v7457 >> 0x20)
  t222 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t223 = (v7466 ^ v7444)
  t224 = (v7482 ^ v7480)
  t225 = (v7484 * v7480)
  t226 = (v7495 >> 0x3c)
  t227 = (v7504 >> 0x20)
  t228 = (v7506 >> (zext<64>(extract<7:0>(v7497)) & 0x3f))
  t229 = (v7473 * v7431)
  t230 = (v7513 ^ v7491)
  t231 = (v7524 * v7480)
  t232 = (v7520 ^ v7531)
  t233 = (v7544 ^ v7542)
  t234 = (v7546 * v7542)
  t235 = (v7557 >> 0x3c)
  t236 = (v7566 >> 0x20)
  t237 = (v7568 >> (zext<64>(extract<7:0>(v7559)) & 0x3f))
  t238 = (v7582 ^ v7535)
  t239 = (v7575 ^ v7553)
  t240 = (v7591 * v7542)
  t241 = (v7598 ^ v7531)
  t242 = (v7609 ^ v7602)
  t243 = zext<?>(v7618)
  t244 = zext<?>(v7632)
  t245 = (v7651 - v7408)
  t246 = (v7655 * v7633)
  t247 = (v7611 | v7584)
  t248 = concat(extract<63:8>(v7408), ((v7672 == 1) ? 0x1 : 0x0))
  t249 = (v7678 ^ v7676)
  t250 = (v7682 * v7676)
  t251 = (v7693 >> 0x3c)
  t252 = (v7702 >> 0x20)
  t253 = (v7704 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
  t254 = (v7711 ^ v7689)
  t255 = (v7718 * v7676)
  t256 = concat(0x0, ((((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)))
  t257 = (v7725 ^ v7531)
  t258 = concat(0x0, ((v7758 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7765)
  t260 = (v7770 ^ v7768)
  t261 = (v7772 * v7768)
  t262 = (v7783 >> 0x3c)
  t263 = (v7792 >> 0x20)
  t264 = (v7794 >> (zext<64>(extract<7:0>(v7785)) & 0x3f))
  t265 = zext<?>(v7808)
  t266 = (v7801 ^ v7779)
  t267 = (v7829 * v7768)
  t268 = (v7836 ^ v7531)
  t269 = (v7840 - v7653)
  t270 = (v7868 - v7663)
  t271 = (v7882 ^ v7878)
  t272 = (v7884 * v7878)
  t273 = (v7895 >> 0x3c)
  t274 = (v7904 >> 0x20)
  t275 = (v7906 >> (zext<64>(extract<7:0>(v7897)) & 0x3f))
  t276 = (v7920 + v7870)
  t277 = (v7913 ^ v7891)
  t278 = (v7930 * v7878)
  t279 = (v7943 ^ v7941)
  t280 = (v7947 * v7941)
  t281 = (v7958 >> 0x3c)
  t282 = (v7967 >> 0x20)
  t283 = (v7969 >> (zext<64>(extract<7:0>(v7960)) & 0x3f))
  t284 = (v7976 ^ v7954)
  t285 = (v7983 * v7941)
  t286 = (v7937 ^ v7990)
  t287 = (v8001 ^ v7994)
  t288 = (v8012 ^ v8010)
  t289 = (v8014 * v8010)
  t290 = (v8025 >> 0x3c)
  t291 = (v8034 >> 0x20)
  t292 = (v8036 >> (zext<64>(extract<7:0>(v8027)) & 0x3f))
  t293 = (v8043 ^ v8021)
  t294 = (v8050 * v8010)
  t295 = (v8057 ^ v7990)
  t296 = (v8068 ^ v8061)
  t297 = (v8077 * v7816)
  t298 = zext<?>(v8094)
  t299 = zext<?>(v8097)
  t300 = zext<?>(v8100)
  t301 = zext<?>(v8109)
  t302 = (v7855 + v7663)
  t303 = (v8123 + v8079)
  t304 = (v8133 - v8125)
  t305 = (v8135 * v8110)
  t306 = (v8070 | v8003)
  t307 = concat(extract<63:8>(v8003), ((v8152 == 1) ? 0x1 : 0x0))
  t308 = (v8160 ^ v8156)
  t309 = (v8162 * v8156)
  t310 = (v8173 >> 0x3c)
  t311 = (v8182 >> 0x20)
  t312 = (v8184 >> (zext<64>(extract<7:0>(v8175)) & 0x3f))
  t313 = (v8191 ^ v8169)
  t314 = (v8198 * v8156)
  t315 = concat(extract<63:8>(v8098), ((((~(v6655) & ~(v6659)) == 1) ? 0x1 : 0x0) & ((v8152 == 1) ? 0x1 : 0x0)))
  t316 = (v8205 ^ v7990)
  t317 = concat(0x0, ((v8238 == 1) ? 0x1 : 0x0))
  t318 = (v8246 ^ v8244)
  t319 = (v8248 * v8244)
  t320 = (v8259 >> 0x3c)
  t321 = (v8268 >> 0x20)
  t322 = (v8270 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t323 = zext<?>(v8285)
  t324 = zext<?>(v8288)
  t325 = (v8277 ^ v8255)
  t326 = (v8307 * v8244)
  t327 = (v8314 ^ v7990)
  t328 = (v8318 - v8125)
  t329 = (v8336 - v8143)
  t330 = (v8356 ^ v8352)
  t331 = (v8358 * v8352)
  t332 = (v8369 >> 0x3c)
  t333 = (v8378 >> 0x20)
  t334 = (v8380 >> (zext<64>(extract<7:0>(v8371)) & 0x3f))
  t335 = (v8394 + v8344)
  t336 = (v8396 * v8289)
  t337 = (v8143 + v8404)
  t338 = (v8408 + v8125)
  t339 = (v8429 - v8421)
  t340 = (v8387 ^ v8365)
  t341 = (v8439 * v8352)
  t342 = (v8452 ^ v8450)
  t343 = (v8456 * v8450)
  t344 = (v8467 >> 0x3c)
  t345 = (v8476 >> 0x20)
  t346 = (v8478 >> (zext<64>(extract<7:0>(v8469)) & 0x3f))
  t347 = (v8485 ^ v8463)
  t348 = (v8492 * v8450)
  t349 = (v8499 ^ v8446)
  t350 = (v8514 ^ v8510)
  t351 = (v8516 * v8510)
  t352 = (v8527 >> 0x3c)
  t353 = (v8536 >> 0x20)
  t354 = (v8538 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t355 = (v8552 ^ v8503)
  t356 = (v8545 ^ v8523)
  t357 = (v8561 * v8510)
  t358 = (v8568 ^ v8446)
  t359 = (v8579 ^ v8572)
  t360 = zext<?>(v8590)
  t361 = concat(extract<63:8>(v8588), (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0))
  t362 = concat(extract<63:8>(v8591), (extract<7:0>(v8588) & (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0)))
  t363 = zext<?>(v8603)
  t364 = (v8431 * v8604)
  t365 = (v8581 | v8554)
  t366 = concat(extract<63:8>(v8621), ((v8626 == 1) ? 0x1 : 0x0))
  t367 = (v8632 ^ v8630)
  t368 = (v8634 * v8630)
  t369 = (v8645 >> 0x3c)
  t370 = (v8654 >> 0x20)
  t371 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t372 = (v8663 ^ v8641)
  t373 = (v8670 * v8630)
  t374 = concat(extract<63:8>(v8621), (((v8626 == 1) ? 0x1 : 0x0) & (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0)))
  t375 = (v8677 ^ v8446)
  t376 = concat(0x0, ((v8710 == 1) ? 0x1 : 0x0))
  t377 = (v8716 ^ v8714)
  t378 = (v8718 * v8714)
  t379 = (v8729 >> 0x3c)
  t380 = (v8738 >> 0x20)
  t381 = (v8740 >> (zext<64>(extract<7:0>(v8731)) & 0x3f))
  t382 = zext<?>(v8755)
  t383 = zext<?>(v8758)
  t384 = (v8747 ^ v8725)
  t385 = (v8766 * v8714)
  t386 = (v8773 ^ v8446)
  t387 = (v8777 - v8125)
  t388 = (v8784 - v8143)
  t389 = (v8792 - v8404)
  t390 = (v8800 - v8617)
  t391 = (v8816 + v8808)
  t392 = (v7663 + v8826)
  t393 = (v8828 + v8079)
  t394 = (v8836 + v8408)
  t395 = (v8844 + v8617)
  t396 = (v8860 + v8852)
  t397 = (v8818 * v8759)
  t398 = (v8862 + v8870)
  t399 = (v8882 ^ v8884)
  t400 = (v8893 ^ v8884)
  t401 = (v8902 ^ v8884)
  t402 = zext<?>(v8911)
  t403 = concat(extract<63:8>(v8912), ~(extract<7:0>(v8884)))
  t404 = zext<?>(v8917)
  t405 = zext<?>(v8920)
  t406 = (v8921 | v6682)
  t407 = (v8759 | v8604)
  t408 = (v8955 - v8957)
  t409 = (v8928 | v8967)
  t410 = (v8969 | v8935)
  t411 = (v8959 * v8976)
  t412 = (v8983 + v8957)
  t413 = (v8957 - v8953)
  t414 = (v9006 * v8976)
  t415 = (v9014 + v8953)
  t416 = (v9039 - v9037)
  t417 = (v9041 * v8976)
  t418 = (v9049 + v9037)
  t419 = (v8454 - v9037)
  t420 = (v9072 * v8976)
  t421 = (v9080 + v9037)
  t422 = (v9103 - v8953)
  t423 = (v9105 * v8976)
  t424 = (v9113 + v8953)
  t425 = (v9037 - v8886)
  t426 = (v9146 + v9144)
  t427 = (v9148 * v8976)
  t428 = (v9160 + v8886)
  t429 = (v9162 + v9156)
  t430 = (v8904 - v8895)
  t431 = (v9197 + v9189)
  t432 = (v9207 - v7653)
  t433 = (v9209 * v9217)
  t434 = (v7847 - v9219)
  t435 = (v9231 + v9223)
  t436 = (v9233 * v9241)
  t437 = (v9241 | v9217)
  t438 = (v9254 + v8895)
  t439 = (v9199 * v9247)
  t440 = (v9256 + v9264)
  t441 = (v9289 + v9287)
  t442 = (v9291 + v9219)
  t443 = (v9309 + v9307)
  t444 = (v9311 + v9243)
  t445 = (v9338 | v8110)
  t446 = (v9347 * v9247)
  t447 = (v9247 * v9353)
  t448 = (v9359 + v9355)
  t449 = (v9361 * v9340)
  t450 = (v9355 - v9369)
  t451 = (v9381 + v9373)
  t452 = (v9383 * v8935)
  t453 = (v9349 + v9287)
  t454 = (v9395 + v9369)
  t455 = (v9403 + v9391)
  t456 = (v9419 + v9411)
  t457 = (v9421 + v8874)
  t458 = extract<63:56>(v2048)
  t459 = extract<55:48>(v2048)
  t460 = extract<47:40>(v2048)
  t461 = extract<39:32>(v2048)
  t462 = extract<31:24>(v2048)
  t463 = extract<23:16>(v2048)
  t464 = extract<15:8>(v2048)
  t465 = extract<63:56>(v2050)
  t466 = extract<55:48>(v2050)
  t467 = extract<47:40>(v2050)
  t468 = extract<39:32>(v2050)
  t469 = extract<31:24>(v2050)
  t470 = extract<23:16>(v2050)
  t471 = extract<15:8>(v2050)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2058)
  t480 = extract<55:48>(v2058)
  t481 = extract<47:40>(v2058)
  t482 = extract<39:32>(v2058)
  t483 = extract<31:24>(v2058)
  t484 = extract<23:16>(v2058)
  t485 = extract<15:8>(v2058)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2057)
  t515 = extract<55:48>(v2057)
  t516 = extract<47:40>(v2057)
  t517 = extract<39:32>(v2057)
  t518 = extract<31:24>(v2057)
  t519 = extract<23:16>(v2057)
  t520 = extract<15:8>(v2057)
  t521 = extract<63:56>(v2403)
  t522 = extract<55:48>(v2403)
  t523 = extract<47:40>(v2403)
  t524 = extract<39:32>(v2403)
  t525 = extract<31:24>(v2403)
  t526 = extract<23:16>(v2403)
  t527 = extract<15:8>(v2403)
  t528 = extract<63:56>(v2059)
  t529 = extract<55:48>(v2059)
  t530 = extract<47:40>(v2059)
  t531 = extract<39:32>(v2059)
  t532 = extract<31:24>(v2059)
  t533 = extract<23:16>(v2059)
  t534 = extract<15:8>(v2059)
  t535 = extract<63:56>(v2049)
  t536 = extract<55:48>(v2049)
  t537 = extract<47:40>(v2049)
  t538 = extract<39:32>(v2049)
  t539 = extract<31:24>(v2049)
  t540 = extract<23:16>(v2049)
  t541 = extract<15:8>(v2049)
  t542 = extract<63:56>(v3087)
  t543 = extract<55:48>(v3087)
  t544 = extract<47:40>(v3087)
  t545 = extract<39:32>(v3087)
  t546 = extract<31:24>(v3087)
  t547 = extract<23:16>(v3087)
  t548 = extract<15:8>(v3087)
  t549 = extract<63:56>(v2864)
  t550 = extract<55:48>(v2864)
  t551 = extract<47:40>(v2864)
  t552 = extract<39:32>(v2864)
  t553 = extract<31:24>(v2864)
  t554 = extract<23:16>(v2864)
  t555 = extract<15:8>(v2864)
  t556 = extract<63:56>(v3307)
  t557 = extract<55:48>(v3307)
  t558 = extract<47:40>(v3307)
  t559 = extract<39:32>(v3307)
  t560 = extract<31:24>(v3307)
  t561 = extract<23:16>(v3307)
  t562 = extract<15:8>(v3307)
  t563 = extract<63:56>(v3333)
  t564 = extract<55:48>(v3333)
  t565 = extract<47:40>(v3333)
  t566 = extract<39:32>(v3333)
  t567 = extract<31:24>(v3333)
  t568 = extract<23:16>(v3333)
  t569 = extract<15:8>(v3333)
  t570 = extract<63:56>(v3372)
  t571 = extract<55:48>(v3372)
  t572 = extract<47:40>(v3372)
  t573 = extract<39:32>(v3372)
  t574 = extract<31:24>(v3372)
  t575 = extract<23:16>(v3372)
  t576 = extract<15:8>(v3372)
  t577 = (v3422 - v3429)
  t578 = extract<31:0>(v3333)
  t579 = (extract<31:0>(v3446) & extract<31:0>(v3265))
  t580 = extract<63:56>(v3609)
  t581 = extract<55:48>(v3609)
  t582 = extract<47:40>(v3609)
  t583 = extract<39:32>(v3609)
  t584 = extract<31:24>(v3609)
  t585 = extract<23:16>(v3609)
  t586 = extract<15:8>(v3609)
  t587 = extract<63:56>(v3871)
  t588 = extract<55:48>(v3871)
  t589 = extract<47:40>(v3871)
  t590 = extract<39:32>(v3871)
  t591 = extract<31:24>(v3871)
  t592 = extract<23:16>(v3871)
  t593 = extract<15:8>(v3871)
  t594 = (v4426 - v4433)
  t595 = extract<63:56>(v4335)
  t596 = extract<55:48>(v4335)
  t597 = extract<47:40>(v4335)
  t598 = extract<39:32>(v4335)
  t599 = extract<31:24>(v4335)
  t600 = extract<23:16>(v4335)
  t601 = extract<15:8>(v4335)
  t602 = extract<63:56>(v5075)
  t603 = extract<55:48>(v5075)
  t604 = extract<47:40>(v5075)
  t605 = extract<39:32>(v5075)
  t606 = extract<31:24>(v5075)
  t607 = extract<23:16>(v5075)
  t608 = extract<15:8>(v5075)
  t609 = extract<63:56>(v5184)
  t610 = extract<55:48>(v5184)
  t611 = extract<47:40>(v5184)
  t612 = extract<39:32>(v5184)
  t613 = extract<31:24>(v5184)
  t614 = extract<23:16>(v5184)
  t615 = extract<15:8>(v5184)
  t616 = extract<63:56>(v5215)
  t617 = extract<55:48>(v5215)
  t618 = extract<47:40>(v5215)
  t619 = extract<39:32>(v5215)
  t620 = extract<31:24>(v5215)
  t621 = extract<23:16>(v5215)
  t622 = extract<15:8>(v5215)
  t623 = extract<63:56>(v5250)
  t624 = extract<55:48>(v5250)
  t625 = extract<47:40>(v5250)
  t626 = extract<39:32>(v5250)
  t627 = extract<31:24>(v5250)
  t628 = extract<23:16>(v5250)
  t629 = extract<15:8>(v5250)
  t630 = extract<63:56>(v5281)
  t631 = extract<55:48>(v5281)
  t632 = extract<47:40>(v5281)
  t633 = extract<39:32>(v5281)
  t634 = extract<31:24>(v5281)
  t635 = extract<23:16>(v5281)
  t636 = extract<15:8>(v5281)
  t637 = extract<63:56>(v5314)
  t638 = extract<55:48>(v5314)
  t639 = extract<47:40>(v5314)
  t640 = extract<39:32>(v5314)
  t641 = extract<31:24>(v5314)
  t642 = extract<23:16>(v5314)
  t643 = extract<15:8>(v5314)
  t644 = extract<63:56>(v5367)
  t645 = extract<55:48>(v5367)
  t646 = extract<47:40>(v5367)
  t647 = extract<39:32>(v5367)
  t648 = extract<31:24>(v5367)
  t649 = extract<23:16>(v5367)
  t650 = extract<15:8>(v5367)
  t651 = extract<63:56>(v5516)
  t652 = extract<55:48>(v5516)
  t653 = extract<47:40>(v5516)
  t654 = extract<39:32>(v5516)
  t655 = extract<31:24>(v5516)
  t656 = extract<23:16>(v5516)
  t657 = extract<15:8>(v5516)
  t658 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5376, v5377, v5378, v5379, v5380, v5381, v5382, v5383)
  t659 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t660 = concat(v5323, v5324, v5325, v5326, v5327, v5328, v5329, v5330, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t661 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t662 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5290, v5291, v5292, v5293, v5294, v5295, v5296, v5297)
  t663 = concat(v5259, v5260, v5261, v5262, v5263, v5264, v5265, v5266, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t664 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t665 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t666 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5224, v5225, v5226, v5227, v5228, v5229, v5230, v5231)
  t667 = concat(v5193, v5194, v5195, v5196, v5197, v5198, v5199, v5200, v5140, v5141, v5142, v5143, v5144, v5145, v5146, v5147)
  t668 = extract<63:56>(v6488)
  t669 = extract<55:48>(v6488)
  t670 = extract<47:40>(v6488)
  t671 = extract<39:32>(v6488)
  t672 = extract<31:24>(v6488)
  t673 = extract<23:16>(v6488)
  t674 = extract<15:8>(v6488)
  t675 = extract<63:56>(v6509)
  t676 = extract<55:48>(v6509)
  t677 = extract<47:40>(v6509)
  t678 = extract<39:32>(v6509)
  t679 = extract<31:24>(v6509)
  t680 = extract<23:16>(v6509)
  t681 = extract<15:8>(v6509)
  t682 = extract<63:56>(v5644)
  t683 = extract<55:48>(v5644)
  t684 = extract<47:40>(v5644)
  t685 = extract<39:32>(v5644)
  t686 = extract<31:24>(v5644)
  t687 = extract<23:16>(v5644)
  t688 = extract<15:8>(v5644)
  t689 = (v6574 - v6626)
  t690 = (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0)
  t691 = (v6574 - v6644)
  t692 = extract<31:0>(v6661)
  t693 = (v6574 - v6670)
  t694 = (((v6674 == 1) ? 0x1 : 0x0) | (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0))
  t695 = zext<?>(v6702)
  t696 = extract<63:56>(v6704)
  t697 = extract<55:48>(v6704)
  t698 = extract<47:40>(v6704)
  t699 = extract<39:32>(v6704)
  t700 = extract<31:24>(v6703)
  t701 = extract<23:16>(v6703)
  t702 = extract<15:8>(v6703)
  t703 = extract<63:56>(v6867)
  t704 = extract<55:48>(v6867)
  t705 = extract<47:40>(v6867)
  t706 = extract<39:32>(v6867)
  t707 = extract<31:24>(v6867)
  t708 = extract<23:16>(v6867)
  t709 = extract<15:8>(v6867)
  t710 = extract<63:56>(v6642)
  t711 = extract<55:48>(v6642)
  t712 = extract<47:40>(v6642)
  t713 = extract<39:32>(v6642)
  t714 = extract<31:24>(v6642)
  t715 = extract<23:16>(v6642)
  t716 = extract<15:8>(v6642)
  t717 = extract<63:56>(v7087)
  t718 = extract<55:48>(v7087)
  t719 = extract<47:40>(v7087)
  t720 = extract<39:32>(v7087)
  t721 = extract<31:24>(v7087)
  t722 = extract<23:16>(v7087)
  t723 = extract<15:8>(v7087)
  t724 = extract<63:56>(v7113)
  t725 = extract<55:48>(v7113)
  t726 = extract<47:40>(v7113)
  t727 = extract<39:32>(v7113)
  t728 = extract<31:24>(v7113)
  t729 = extract<23:16>(v7113)
  t730 = extract<15:8>(v7113)
  t731 = extract<63:56>(v7126)
  t732 = extract<55:48>(v7126)
  t733 = extract<47:40>(v7126)
  t734 = extract<39:32>(v7126)
  t735 = extract<31:24>(v7126)
  t736 = extract<23:16>(v7126)
  t737 = extract<15:8>(v7126)
  t738 = extract<63:56>(v7139)
  t739 = extract<55:48>(v7139)
  t740 = extract<47:40>(v7139)
  t741 = extract<39:32>(v7139)
  t742 = extract<31:24>(v7139)
  t743 = extract<23:16>(v7139)
  t744 = extract<15:8>(v7139)
  t745 = extract<63:56>(v7152)
  t746 = extract<55:48>(v7152)
  t747 = extract<47:40>(v7152)
  t748 = extract<39:32>(v7152)
  t749 = extract<31:24>(v7152)
  t750 = extract<23:16>(v7152)
  t751 = extract<15:8>(v7152)
  t752 = extract<63:56>(v6748)
  t753 = extract<55:48>(v6748)
  t754 = extract<47:40>(v6748)
  t755 = extract<39:32>(v6748)
  t756 = extract<31:24>(v6748)
  t757 = extract<23:16>(v6748)
  t758 = extract<15:8>(v6748)
  t759 = (v7202 - v7209)
  t760 = extract<31:0>(v7113)
  t761 = extract<63:56>(v7356)
  t762 = extract<55:48>(v7356)
  t763 = extract<47:40>(v7356)
  t764 = extract<39:32>(v7356)
  t765 = extract<31:24>(v7356)
  t766 = extract<23:16>(v7356)
  t767 = extract<15:8>(v7356)
  t768 = (extract<31:0>(v7226) & extract<31:0>(v7045))
  t769 = extract<63:56>(v7389)
  t770 = extract<55:48>(v7389)
  t771 = extract<47:40>(v7389)
  t772 = extract<39:32>(v7389)
  t773 = extract<31:24>(v7389)
  t774 = extract<23:16>(v7389)
  t775 = extract<15:8>(v7389)
  t776 = (v6574 - v7410)
  t777 = extract<31:0>(v7427)
  t778 = extract<63:56>(v6574)
  t779 = extract<55:48>(v6574)
  t780 = extract<47:40>(v6574)
  t781 = extract<39:32>(v6574)
  t782 = extract<31:24>(v6574)
  t783 = extract<23:16>(v6574)
  t784 = extract<15:8>(v6574)
  t785 = (v7618 & extract<31:0>(v7429))
  t786 = extract<63:56>(v7633)
  t787 = extract<55:48>(v7633)
  t788 = extract<47:40>(v7633)
  t789 = extract<39:32>(v7633)
  t790 = extract<31:24>(v7632)
  t791 = extract<23:16>(v7632)
  t792 = extract<15:8>(v7632)
  t793 = (v7736 - v7743)
  t794 = ((((~(v7421) & ~(v7425)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0))
  t795 = zext<?>(v7764)
  t796 = (extract<31:0>(v7762) & v7765)
  t797 = extract<63:56>(v7809)
  t798 = extract<55:48>(v7809)
  t799 = extract<47:40>(v7809)
  t800 = extract<39:32>(v7809)
  t801 = extract<31:24>(v7808)
  t802 = extract<23:16>(v7808)
  t803 = extract<15:8>(v7808)
  t804 = extract<63:56>(v7653)
  t805 = extract<55:48>(v7653)
  t806 = extract<47:40>(v7653)
  t807 = extract<39:32>(v7653)
  t808 = extract<31:24>(v7653)
  t809 = extract<23:16>(v7653)
  t810 = extract<15:8>(v7653)
  t811 = extract<63:56>(v8079)
  t812 = extract<55:48>(v8079)
  t813 = extract<47:40>(v8079)
  t814 = extract<39:32>(v8079)
  t815 = extract<31:24>(v8079)
  t816 = extract<23:16>(v8079)
  t817 = extract<15:8>(v8079)
  t818 = (v8094 & v8097)
  t819 = extract<7:0>(v8100)
  t820 = zext<?>(v8108)
  t821 = extract<63:56>(v8110)
  t822 = extract<55:48>(v8110)
  t823 = extract<47:40>(v8110)
  t824 = extract<39:32>(v8110)
  t825 = extract<31:24>(v8109)
  t826 = extract<23:16>(v8109)
  t827 = extract<15:8>(v8109)
  t828 = (v8216 - v8223)
  t829 = ((((~(v6655) & ~(v6659)) == 1) ? 0x1 : 0x0) & ((v8152 == 1) ? 0x1 : 0x0))
  t830 = zext<?>(v8284)
  t831 = (extract<31:0>(v8242) & v8285)
  t832 = extract<63:56>(v8289)
  t833 = extract<55:48>(v8289)
  t834 = extract<47:40>(v8289)
  t835 = extract<39:32>(v8289)
  t836 = extract<31:24>(v8288)
  t837 = extract<23:16>(v8288)
  t838 = extract<15:8>(v8288)
  t839 = extract<63:56>(v8125)
  t840 = extract<55:48>(v8125)
  t841 = extract<47:40>(v8125)
  t842 = extract<39:32>(v8125)
  t843 = extract<31:24>(v8125)
  t844 = extract<23:16>(v8125)
  t845 = extract<15:8>(v8125)
  t846 = extract<63:56>(v8408)
  t847 = extract<55:48>(v8408)
  t848 = extract<47:40>(v8408)
  t849 = extract<39:32>(v8408)
  t850 = extract<31:24>(v8408)
  t851 = extract<23:16>(v8408)
  t852 = extract<15:8>(v8408)
  t853 = extract<31:0>(v8588)
  t854 = (extract<7:0>(v8588) & (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0))
  t855 = zext<?>(v8602)
  t856 = extract<63:56>(v8604)
  t857 = extract<55:48>(v8604)
  t858 = extract<47:40>(v8604)
  t859 = extract<39:32>(v8604)
  t860 = extract<31:24>(v8603)
  t861 = extract<23:16>(v8603)
  t862 = extract<15:8>(v8603)
  t863 = (v8688 - v8695)
  t864 = (((v8626 == 1) ? 0x1 : 0x0) & (((~(v6630) & ~(v6634)) == 1) ? 0x1 : 0x0))
  t865 = zext<?>(v8754)
  t866 = (extract<31:0>(v8712) & v8755)
  t867 = extract<31:0>(v8884)
  t868 = ~(extract<7:0>(v8884))
  t869 = zext<?>(v8916)
  t870 = (v8917 & 0x1)
  t871 = extract<63:56>(v8874)
  t872 = extract<55:48>(v8874)
  t873 = extract<47:40>(v8874)
  t874 = extract<39:32>(v8874)
  t875 = extract<31:24>(v8874)
  t876 = extract<23:16>(v8874)
  t877 = extract<15:8>(v8874)
  t878 = extract<63:56>(v8987)
  t879 = extract<55:48>(v8987)
  t880 = extract<47:40>(v8987)
  t881 = extract<39:32>(v8987)
  t882 = extract<31:24>(v8987)
  t883 = extract<23:16>(v8987)
  t884 = extract<15:8>(v8987)
  t885 = extract<63:56>(v9018)
  t886 = extract<55:48>(v9018)
  t887 = extract<47:40>(v9018)
  t888 = extract<39:32>(v9018)
  t889 = extract<31:24>(v9018)
  t890 = extract<23:16>(v9018)
  t891 = extract<15:8>(v9018)
  t892 = extract<63:56>(v9053)
  t893 = extract<55:48>(v9053)
  t894 = extract<47:40>(v9053)
  t895 = extract<39:32>(v9053)
  t896 = extract<31:24>(v9053)
  t897 = extract<23:16>(v9053)
  t898 = extract<15:8>(v9053)
  t899 = extract<63:56>(v9084)
  t900 = extract<55:48>(v9084)
  t901 = extract<47:40>(v9084)
  t902 = extract<39:32>(v9084)
  t903 = extract<31:24>(v9084)
  t904 = extract<23:16>(v9084)
  t905 = extract<15:8>(v9084)
  t906 = extract<63:56>(v9117)
  t907 = extract<55:48>(v9117)
  t908 = extract<47:40>(v9117)
  t909 = extract<39:32>(v9117)
  t910 = extract<31:24>(v9117)
  t911 = extract<23:16>(v9117)
  t912 = extract<15:8>(v9117)
  t913 = extract<63:56>(v9170)
  t914 = extract<55:48>(v9170)
  t915 = extract<47:40>(v9170)
  t916 = extract<39:32>(v9170)
  t917 = extract<31:24>(v9170)
  t918 = extract<23:16>(v9170)
  t919 = extract<15:8>(v9170)
  t920 = extract<63:56>(v9268)
  t921 = extract<55:48>(v9268)
  t922 = extract<47:40>(v9268)
  t923 = extract<39:32>(v9268)
  t924 = extract<31:24>(v9268)
  t925 = extract<23:16>(v9268)
  t926 = extract<15:8>(v9268)
  t927 = extract<63:56>(v9319)
  t928 = extract<55:48>(v9319)
  t929 = extract<47:40>(v9319)
  t930 = extract<39:32>(v9319)
  t931 = extract<31:24>(v9319)
  t932 = extract<23:16>(v9319)
  t933 = extract<15:8>(v9319)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003b54b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401b5c37: mov rbp, rsp
    rbp = v2770;

    // 0x1401b5c41: mov rsi, r12
    rsi = v2673;

    // 0x1401b5c44: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1401b5c4c: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1401b5c6f: mov rax, r13
    rax = v2809;

    // 0x1401b5c8f: seta bl
    rbx = t1;

    // 0x1401b5c95: mov r15, qword ptr [rsi + 8]
    r15 = v2048;

    // 0x1401b5cd6: imul rcx, rax
    rcx = v2840;

    // 0x1401b5d04: mov r11, r15
    r11 = v2864;

    // 0x1401b5d07: xor r11, r8
    r11 = t2;

    // 0x1401b5d0a: imul r11, r8
    r11 = t3;

    // 0x1401b5d0e: mov rcx, r11
    rcx = v2987;

    // 0x1401b5d11: shr rcx, 0x3c
    rcx = t4;

    // 0x1401b5d15: mov rax, r11
    rax = v2987;

    // 0x1401b5d18: shr rax, 0x20
    rax = t5;

    // 0x1401b5d1c: shr rax, cl
    rax = t6;

    // 0x1401b5d29: mov r14, r15
    r14 = v2864;

    // 0x1401b5d2c: xor r14, rbx
    r14 = t7;

    // 0x1401b5d2f: imul r14, rbx
    r14 = t8;

    // 0x1401b5d33: mov rcx, r14
    rcx = v3027;

    // 0x1401b5d36: shr rcx, 0x3c
    rcx = t9;

    // 0x1401b5d3a: mov r10, r14
    r10 = v3027;

    // 0x1401b5d3d: shr r10, 0x20
    r10 = t10;

    // 0x1401b5d41: shr r10, cl
    r10 = t11;

    // 0x1401b5d44: xor rax, r11
    rax = t12;

    // 0x1401b5d47: imul rax, r8
    rax = t13;

    // 0x1401b5d4b: xor r10, r14
    r10 = t14;

    // 0x1401b5d4e: imul r10, rbx
    r10 = t15;

    // 0x1401b5d52: xor rax, r10
    rax = t16;

    // 0x1401b5d5f: add rcx, rax
    rcx = t17;

    // 0x1401b5d70: mov r11, r15
    r11 = v2864;

    // 0x1401b5d73: xor r11, rax
    r11 = t18;

    // 0x1401b5d76: imul r11, rax
    r11 = t19;

    // 0x1401b5d7a: mov rcx, r11
    rcx = v3117;

    // 0x1401b5d7d: shr rcx, 0x3c
    rcx = t20;

    // 0x1401b5d81: mov rbx, r11
    rbx = v3117;

    // 0x1401b5d84: shr rbx, 0x20
    rbx = t21;

    // 0x1401b5d88: shr rbx, cl
    rbx = t22;

    // 0x1401b5d8b: xor rbx, r11
    rbx = t23;

    // 0x1401b5d8e: imul rbx, rax
    rbx = t24;

    // 0x1401b5d92: xor rbx, r10
    rbx = t25;

    // 0x1401b5d9f: xor rax, rbx
    rax = t26;

    // 0x1401b5dac: mov rbx, r15
    rbx = v2864;

    // 0x1401b5db6: xor rbx, r11
    rbx = t27;

    // 0x1401b5db9: imul rbx, r11
    rbx = t28;

    // 0x1401b5dbd: mov rcx, rbx
    rcx = v3195;

    // 0x1401b5dc0: shr rcx, 0x3c
    rcx = t29;

    // 0x1401b5dc4: mov r14, rbx
    r14 = v3195;

    // 0x1401b5dc7: shr r14, 0x20
    r14 = t30;

    // 0x1401b5dcb: shr r14, cl
    r14 = t31;

    // 0x1401b5dce: xor r14, rbx
    r14 = t32;

    // 0x1401b5dd1: imul r14, r11
    r14 = t33;

    // 0x1401b5dd5: xor r14, r10
    r14 = t34;

    // 0x1401b5de2: xor rcx, r14
    rcx = t35;

    // 0x1401b5de7: or rcx, rax
    rcx = t36;

    // 0x1401b5dea: sete bl
    rbx = t37;

    // 0x1401b5df7: mov rax, r15
    rax = v2864;

    // 0x1401b5dfa: xor rax, r11
    rax = t38;

    // 0x1401b5dfd: imul rax, r11
    rax = t39;

    // 0x1401b5e01: mov rcx, rax
    rcx = v3278;

    // 0x1401b5e04: shr rcx, 0x3c
    rcx = t40;

    // 0x1401b5e08: mov r15, rax
    r15 = v3278;

    // 0x1401b5e0b: shr r15, 0x20
    r15 = t41;

    // 0x1401b5e0f: shr r15, cl
    r15 = t42;

    // 0x1401b5e12: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1401b5e1d: mov r14, qword ptr [rsi + 0xc0]
    r14 = v2390;

    // 0x1401b5e28: mov rdx, qword ptr [rsi + 0xe8]
    rdx = v2051;

    // 0x1401b5e33: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x1401b5e4c: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x1401b5e5e: mov r8, qword ptr [rsi]
    r8 = v2710;

    // 0x1401b5e6f: xor r15, rax
    r15 = t43;

    // 0x1401b5e72: imul r15, r11
    r15 = t44;

    // 0x1401b5e76: xor r15, r10
    r15 = t45;

    // 0x1401b5e89: sete r9b
    r9 = t46;

    // 0x1401b5e9a: mov rcx, r13
    rcx = v2809;

    // 0x1401b5ead: mov r10, qword ptr [rbp - 0x20]
    r10 = v2924;

    // 0x1401b5eb1: imul rdi, r10
    rdi = v3469;

    // 0x1401b5eb5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x1401b5ee9: imul rcx, r10
    rcx = v3529;

    // 0x1401b5f1e: and r9d, ebx
    r9 = t47;

    // 0x1401b5f21: imul r9, qword ptr [rbp - 0x10]
    r9 = t48;

    // 0x1401b5f26: add r8, r9
    r8 = t49;

    // 0x1401b5f2d: mov rbx, r9
    rbx = v3605;

    // 0x1401b5f3f: mov r14, r12
    r14 = v2796;

    // 0x1401b5f4f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3346;

    // 0x1401b5f53: mov rdx, r10
    rdx = v3653;

    // 0x1401b5f56: xor rdx, rdi
    rdx = v3651;

    // 0x1401b5f5d: mov rcx, rdx
    rcx = v3664;

    // 0x1401b5f64: mov rsi, rdx
    rsi = v3664;

    // 0x1401b5f7b: mov r9, r10
    r9 = v3653;

    // 0x1401b5f7e: xor r9, r8
    r9 = v3700;

    // 0x1401b5f85: mov rcx, r9
    rcx = v3711;

    // 0x1401b5f8c: mov rdx, r9
    rdx = v3711;

    // 0x1401b5fae: mov r8, r10
    r8 = v3653;

    // 0x1401b5fb1: xor r8, rdi
    r8 = v3762;

    // 0x1401b5fb8: mov rcx, r8
    rcx = v3773;

    // 0x1401b5fbf: mov r9, r8
    r9 = v3773;

    // 0x1401b6004: mov r8, rbx
    r8 = v3628;

    // 0x1401b6007: sub r11, rbx
    r11 = t50;

    // 0x1401b600a: imul r11, rdi
    r11 = v3873;

    // 0x1401b6011: sete bl
    rbx = t51;

    // 0x1401b601e: mov rdi, r10
    rdi = v3653;

    // 0x1401b6021: mov r15, r10
    r15 = v3653;

    // 0x1401b6024: xor rdi, rsi
    rdi = v3894;

    // 0x1401b602b: mov rcx, rdi
    rcx = v3907;

    // 0x1401b6032: mov r9, rdi
    r9 = v3907;

    // 0x1401b605b: mov r10, rsi
    r10 = v3978;

    // 0x1401b606b: mov rdi, r15
    rdi = v3898;

    // 0x1401b606e: xor rdi, rsi
    rdi = v3984;

    // 0x1401b6075: mov rcx, rdi
    rcx = v3995;

    // 0x1401b607c: mov r15, rdi
    r15 = v3995;

    // 0x1401b6089: mov rbx, r10
    rbx = v4024;

    // 0x1401b609a: sub r15, r8
    r15 = t52;

    // 0x1401b609d: mov r12, r8
    r12 = v3871;

    // 0x1401b60a4: mov rax, r15
    rax = v4062;

    // 0x1401b60a7: sub rax, r11
    rax = t53;

    // 0x1401b60b4: mov r8, qword ptr [rbp - 0x38]
    r8 = v3333;

    // 0x1401b60b8: mov rdi, r8
    rdi = v4095;

    // 0x1401b60bb: xor rdi, rdx
    rdi = t54;

    // 0x1401b60be: imul rdi, rdx
    rdi = t55;

    // 0x1401b60c2: mov rcx, rdi
    rcx = v4106;

    // 0x1401b60c5: shr rcx, 0x3c
    rcx = t56;

    // 0x1401b60c9: mov rsi, rdi
    rsi = v4106;

    // 0x1401b60cc: shr rsi, 0x20
    rsi = t57;

    // 0x1401b60d0: shr rsi, cl
    rsi = t58;

    // 0x1401b60dd: add r9, rax
    r9 = t59;

    // 0x1401b60e0: xor rsi, rdi
    rsi = t60;

    // 0x1401b60e3: imul rsi, rdx
    rsi = t61;

    // 0x1401b60f1: mov rdi, r8
    rdi = v4095;

    // 0x1401b60f4: mov r13, r8
    r13 = v4095;

    // 0x1401b60f7: xor rdi, rdx
    rdi = t62;

    // 0x1401b60fa: imul rdi, rdx
    rdi = t63;

    // 0x1401b60fe: mov rcx, rdi
    rcx = v4169;

    // 0x1401b6101: shr rcx, 0x3c
    rcx = t64;

    // 0x1401b6105: mov rax, rdi
    rax = v4169;

    // 0x1401b6108: shr rax, 0x20
    rax = t65;

    // 0x1401b610c: shr rax, cl
    rax = t66;

    // 0x1401b610f: xor rax, rdi
    rax = t67;

    // 0x1401b6112: imul rax, rdx
    rax = t68;

    // 0x1401b6116: xor rsi, rax
    rsi = t69;

    // 0x1401b6123: xor rdx, rsi
    rdx = t70;

    // 0x1401b6130: mov rdi, r8
    rdi = v4095;

    // 0x1401b6133: xor rdi, rsi
    rdi = t71;

    // 0x1401b6136: imul rdi, rsi
    rdi = t72;

    // 0x1401b613a: mov rcx, rdi
    rcx = v4236;

    // 0x1401b613d: shr rcx, 0x3c
    rcx = t73;

    // 0x1401b6141: mov r10, rdi
    r10 = v4236;

    // 0x1401b6144: shr r10, 0x20
    r10 = t74;

    // 0x1401b6148: shr r10, cl
    r10 = t75;

    // 0x1401b614b: xor r10, rdi
    r10 = t76;

    // 0x1401b614e: imul r10, rsi
    r10 = t77;

    // 0x1401b6152: xor r10, rax
    r10 = t78;

    // 0x1401b615f: xor rcx, r10
    rcx = t79;

    // 0x1401b6162: mov rdi, r9
    rdi = v4137;

    // 0x1401b617f: lea r9, [r12 + r11]
    r9 = t80;

    // 0x1401b6183: add r9, rdi
    r9 = v4333;

    // 0x1401b6190: sub rbx, r9
    rbx = t81;

    // 0x1401b6197: or rcx, rdx
    rcx = t82;

    // 0x1401b619a: sete dl
    rdx = t83;

    // 0x1401b61a7: mov r10, r13
    r10 = v4160;

    // 0x1401b61aa: mov rdi, r13
    rdi = v4160;

    // 0x1401b61ad: xor rdi, rsi
    rdi = t84;

    // 0x1401b61b0: imul rdi, rsi
    rdi = t85;

    // 0x1401b61b4: mov rcx, rdi
    rcx = v4379;

    // 0x1401b61b7: shr rcx, 0x3c
    rcx = t86;

    // 0x1401b61bb: mov r13, rdi
    r13 = v4379;

    // 0x1401b61be: shr r13, 0x20
    r13 = t87;

    // 0x1401b61c2: shr r13, cl
    r13 = t88;

    // 0x1401b61c5: xor r13, rdi
    r13 = t89;

    // 0x1401b61c8: imul r13, rsi
    r13 = t90;

    // 0x1401b61cf: xor r13, rax
    r13 = t91;

    // 0x1401b61e1: sete dl
    rdx = t92;

    // 0x1401b61e4: mov r12, rdx
    r12 = v4450;

    // 0x1401b61f1: mov rdi, r10
    rdi = v4368;

    // 0x1401b61f4: xor rdi, rdx
    rdi = t93;

    // 0x1401b61f7: imul rdi, rdx
    rdi = t94;

    // 0x1401b61fb: mov rcx, rdi
    rcx = v4465;

    // 0x1401b61fe: shr rcx, 0x3c
    rcx = t95;

    // 0x1401b6202: mov rsi, rdi
    rsi = v4465;

    // 0x1401b6205: shr rsi, 0x20
    rsi = t96;

    // 0x1401b6209: shr rsi, cl
    rsi = t97;

    // 0x1401b6217: xor rsi, rdi
    rsi = t98;

    // 0x1401b621a: imul rsi, rdx
    rsi = t99;

    // 0x1401b621e: xor rsi, rax
    rsi = t100;

    // 0x1401b6225: sub rsi, r9
    rsi = t101;

    // 0x1401b6228: sub rsi, rbx
    rsi = v4543;

    // 0x1401b6235: mov rax, qword ptr [rbp - 0x30]
    rax = v3346;

    // 0x1401b6239: mov r13, rax
    r13 = v4561;

    // 0x1401b623c: xor r13, rdx
    r13 = v4559;

    // 0x1401b6243: mov rcx, r13
    rcx = v4572;

    // 0x1401b624a: mov rdi, r13
    rdi = v4572;

    // 0x1401b625e: add r8, rsi
    r8 = t102;

    // 0x1401b626d: add rcx, r9
    rcx = v4335;

    // 0x1401b627a: sub rsi, rcx
    rsi = t103;

    // 0x1401b628e: mov r14, rax
    r14 = v4561;

    // 0x1401b6291: mov r9, rax
    r9 = v4561;

    // 0x1401b6294: xor r14, r13
    r14 = v4657;

    // 0x1401b629b: mov rcx, r14
    rcx = v4670;

    // 0x1401b62a2: mov rdx, r14
    rdx = v4670;

    // 0x1401b62a9: shr rdx, cl
    rdx = v4685;

    // 0x1401b62c0: mov r10, qword ptr [rbp - 0x78]
    r10 = v2792;

    // 0x1401b62c4: mov r12, rax
    r12 = v4561;

    // 0x1401b62c7: xor r12, r14
    r12 = v4717;

    // 0x1401b62ce: mov rcx, r12
    rcx = v4730;

    // 0x1401b62d5: mov r13, r12
    r13 = v4730;

    // 0x1401b6303: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x1401b632c: mov r13, r9
    r13 = v4661;

    // 0x1401b632f: xor r13, r14
    r13 = v4834;

    // 0x1401b6336: mov rcx, r13
    rcx = v4845;

    // 0x1401b633d: mov r12, r13
    r12 = v4845;

    // 0x1401b6371: mov rax, r9
    rax = v4661;

    // 0x1401b6374: xor rax, r14
    rax = v4918;

    // 0x1401b637b: mov rcx, rax
    rcx = v4929;

    // 0x1401b6382: mov r12, rax
    r12 = v4929;

    // 0x1401b639c: sub r12, qword ptr [rbp - 0x48]
    r12 = t104;

    // 0x1401b63a0: sub r12, rbx
    r12 = v4985;

    // 0x1401b63a3: sub r12, r8
    r12 = v4993;

    // 0x1401b63a6: sub r12, rsi
    r12 = v5001;

    // 0x1401b63b3: add rax, r12
    rax = t105;

    // 0x1401b63b6: mov r14, qword ptr [rbp - 0x20]
    r14 = v3609;

    // 0x1401b63ba: add r11, r14
    r11 = t106;

    // 0x1401b63bd: add r11, qword ptr [rbp - 0x60]
    r11 = v5029;

    // 0x1401b63c1: add r11, qword ptr [rbp - 0x50]
    r11 = v5037;

    // 0x1401b63c5: add r11, rsi
    r11 = v5045;

    // 0x1401b63d2: add rcx, r11
    rcx = t107;

    // 0x1401b63d9: add rcx, rax
    rcx = v5063;

    // 0x1401b63e6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2796;

    // 0x1401b6411: or rdi, qword ptr [rbp - 0xa8]
    rdi = v2904;

    // 0x1401b6418: or r13, qword ptr [rbp - 0x58]
    r13 = v4808;

    // 0x1401b641f: mov r11, qword ptr [rbp - 0x98]
    r11 = v2864;

    // 0x1401b6426: mov r8, r11
    r8 = v5150;

    // 0x1401b6429: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3307;

    // 0x1401b6430: sub r8, rbx
    r8 = t108;

    // 0x1401b6433: mov r12, qword ptr [rbp - 0x18]
    r12 = v4496;

    // 0x1401b6437: or rdi, r12
    rdi = v5125;

    // 0x1401b643a: or rdi, r13
    rdi = v5166;

    // 0x1401b643d: imul r8, rdi
    r8 = v5156;

    // 0x1401b6441: add r8, rbx
    r8 = t109;

    // 0x1401b6448: sub rbx, r11
    rbx = t110;

    // 0x1401b644b: imul rbx, rdi
    rbx = v5203;

    // 0x1401b644f: add rbx, r11
    rbx = t111;

    // 0x1401b6456: mov r8, qword ptr [rbp - 0x90]
    r8 = v3372;

    // 0x1401b645d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3333;

    // 0x1401b6461: sub rbx, r8
    rbx = t112;

    // 0x1401b6464: imul rbx, rdi
    rbx = v5238;

    // 0x1401b6468: add rbx, r8
    rbx = t113;

    // 0x1401b6472: sub r9, r8
    r9 = t114;

    // 0x1401b6475: imul r9, rdi
    r9 = v5269;

    // 0x1401b6479: add r9, r8
    r9 = t115;

    // 0x1401b6483: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3359;

    // 0x1401b648a: sub rbx, r11
    rbx = t116;

    // 0x1401b648d: imul rbx, rdi
    rbx = v5302;

    // 0x1401b6491: add rbx, r11
    rbx = t117;

    // 0x1401b649b: sub r8, rdx
    r8 = t118;

    // 0x1401b649e: mov r11, r8
    r11 = v5333;

    // 0x1401b64ab: add r8, r11
    r8 = t119;

    // 0x1401b64ae: imul r8, rdi
    r8 = v5345;

    // 0x1401b64bf: add rdi, r8
    rdi = t120;

    // 0x1401b64de: sub rsi, qword ptr [rbp - 0x68]
    rsi = t121;

    // 0x1401b64e2: mov r11, qword ptr [rbp - 0x28]
    r11 = v3851;

    // 0x1401b64e6: imul rsi, r11
    rsi = v5406;

    // 0x1401b64ea: sub r15, rsi
    r15 = t122;

    // 0x1401b64f7: add r8, r15
    r8 = t123;

    // 0x1401b64fa: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4024;

    // 0x1401b6502: or rdx, r11
    rdx = v5414;

    // 0x1401b6512: imul rdi, rdx
    rdi = v5396;

    // 0x1401b6520: mov r9, qword ptr [rbp - 0x80]
    r9 = v3320;

    // 0x1401b6524: mov rax, r14
    rax = v5027;

    // 0x1401b6527: add rax, r9
    rax = t124;

    // 0x1401b652a: add rax, rsi
    rax = t125;

    // 0x1401b652d: mov rsi, rax
    rsi = v5496;

    // 0x1401b653a: add rax, rsi
    rax = t126;

    // 0x1401b653d: add rax, r8
    rax = v5508;

    // 0x1401b6547: mov rdi, r12
    rdi = v5164;

    // 0x1401b654a: or rdi, qword ptr [rbp - 0x10]
    rdi = v4320;

    // 0x1401b6558: imul rax, rdx
    rax = v5544;

    // 0x1401b6566: imul rdx, rsi
    rdx = v5550;

    // 0x1401b657b: sub rdx, rsi
    rdx = v5552;

    // 0x1401b6592: add rax, rsi
    rax = v5592;

    // 0x1401b6595: add rax, rdi
    rax = v5600;

    // 0x1401b65a5: add rdx, rcx
    rdx = t127;

    // 0x1401b65a8: mov r12, r10
    r12 = v4719;

    // 0x1401b65b2: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5465;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5516;

    // 0x14038d534: mov rsp, r12
    rsp = v5634;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;

    // 0x14038d56b: mov r12, rsp
    r12 = v6456;

    // 0x141e2ca33: mov rax, qword ptr [r12]
    rax = v5075;

    // 0x141e2ca41: add rcx, rax
    rcx = t138;

    // 0x141e2ca52: add rdx, rax
    rdx = t139;

    // 0x141e2ca5d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t140;

    // 0x141e2ca6f: add rax, rcx
    rax = t141;

    // 0x1401b5c37: mov rbp, rsp
    rbp = v6548;

    // 0x1401b5c41: mov rsi, r12
    rsi = v6465;

    // 0x1401b5c4c: mov r12, qword ptr [r12 + 0x198]
    r12 = v6509;

    // 0x1401b5c5e: xor rdi, r12
    rdi = t142;

    // 0x1401b5c6f: mov rax, r13
    rax = v6587;

    // 0x1401b5c72: sub rax, rdi
    rax = t143;

    // 0x1401b5c7f: add rcx, rax
    rcx = t144;

    // 0x1401b5c8f: seta bl
    rbx = t145;

    // 0x1401b5c95: mov r15, qword ptr [rsi + 8]
    r15 = v5184;

    // 0x1401b5ca9: seta r9b
    r9 = t146;

    // 0x1401b5cc3: setb al
    rax = t147;

    // 0x1401b5ccd: or al, bl
    rax = t148;

    // 0x1401b5ccf: movzx eax, al
    rax = t149;

    // 0x1401b5cd6: imul rcx, rax
    rcx = t150;

    // 0x1401b5cda: add rdi, rdx
    rdi = t151;

    // 0x1401b5cdd: add rdi, rcx
    rdi = t152;

    // 0x1401b5cea: xor rax, r12
    rax = t153;

    // 0x1401b5cf7: add r9, rax
    r9 = t154;

    // 0x1401b5d04: mov r11, r15
    r11 = v6642;

    // 0x1401b5d07: xor r11, r8
    r11 = t155;

    // 0x1401b5d0a: imul r11, r8
    r11 = t156;

    // 0x1401b5d0e: mov rcx, r11
    rcx = v6767;

    // 0x1401b5d11: shr rcx, 0x3c
    rcx = t157;

    // 0x1401b5d15: mov rax, r11
    rax = v6767;

    // 0x1401b5d18: shr rax, 0x20
    rax = t158;

    // 0x1401b5d1c: shr rax, cl
    rax = t159;

    // 0x1401b5d29: mov r14, r15
    r14 = v6642;

    // 0x1401b5d2c: xor r14, rbx
    r14 = t160;

    // 0x1401b5d2f: imul r14, rbx
    r14 = t161;

    // 0x1401b5d33: mov rcx, r14
    rcx = v6807;

    // 0x1401b5d36: shr rcx, 0x3c
    rcx = t162;

    // 0x1401b5d3a: mov r10, r14
    r10 = v6807;

    // 0x1401b5d3d: shr r10, 0x20
    r10 = t163;

    // 0x1401b5d41: shr r10, cl
    r10 = t164;

    // 0x1401b5d44: xor rax, r11
    rax = t165;

    // 0x1401b5d47: imul rax, r8
    rax = t166;

    // 0x1401b5d4b: xor r10, r14
    r10 = t167;

    // 0x1401b5d4e: imul r10, rbx
    r10 = t168;

    // 0x1401b5d52: xor rax, r10
    rax = t169;

    // 0x1401b5d5f: add rcx, rax
    rcx = t170;

    // 0x1401b5d70: mov r11, r15
    r11 = v6642;

    // 0x1401b5d73: xor r11, rax
    r11 = t171;

    // 0x1401b5d76: imul r11, rax
    r11 = t172;

    // 0x1401b5d7a: mov rcx, r11
    rcx = v6897;

    // 0x1401b5d7d: shr rcx, 0x3c
    rcx = t173;

    // 0x1401b5d81: mov rbx, r11
    rbx = v6897;

    // 0x1401b5d84: shr rbx, 0x20
    rbx = t174;

    // 0x1401b5d88: shr rbx, cl
    rbx = t175;

    // 0x1401b5d8b: xor rbx, r11
    rbx = t176;

    // 0x1401b5d8e: imul rbx, rax
    rbx = t177;

    // 0x1401b5d92: xor rbx, r10
    rbx = t178;

    // 0x1401b5d9f: xor rax, rbx
    rax = t179;

    // 0x1401b5dac: mov rbx, r15
    rbx = v6642;

    // 0x1401b5db6: xor rbx, r11
    rbx = t180;

    // 0x1401b5db9: imul rbx, r11
    rbx = t181;

    // 0x1401b5dbd: mov rcx, rbx
    rcx = v6975;

    // 0x1401b5dc0: shr rcx, 0x3c
    rcx = t182;

    // 0x1401b5dc4: mov r14, rbx
    r14 = v6975;

    // 0x1401b5dc7: shr r14, 0x20
    r14 = t183;

    // 0x1401b5dcb: shr r14, cl
    r14 = t184;

    // 0x1401b5dce: xor r14, rbx
    r14 = t185;

    // 0x1401b5dd1: imul r14, r11
    r14 = t186;

    // 0x1401b5dd5: xor r14, r10
    r14 = t187;

    // 0x1401b5de2: xor rcx, r14
    rcx = t188;

    // 0x1401b5de7: or rcx, rax
    rcx = t189;

    // 0x1401b5dea: sete bl
    rbx = t190;

    // 0x1401b5df7: mov rax, r15
    rax = v6642;

    // 0x1401b5dfa: xor rax, r11
    rax = t191;

    // 0x1401b5dfd: imul rax, r11
    rax = t192;

    // 0x1401b5e01: mov rcx, rax
    rcx = v7058;

    // 0x1401b5e04: shr rcx, 0x3c
    rcx = t193;

    // 0x1401b5e08: mov r15, rax
    r15 = v7058;

    // 0x1401b5e0b: shr r15, 0x20
    r15 = t194;

    // 0x1401b5e0f: shr r15, cl
    r15 = t195;

    // 0x1401b5e12: mov rcx, qword ptr [rsi + 0x30]
    rcx = v5215;

    // 0x1401b5e28: mov rdx, qword ptr [rsi + 0xe8]
    rdx = v5250;

    // 0x1401b5e33: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v5281;

    // 0x1401b5e3e: mov rcx, qword ptr [rsi + 0x128]
    rcx = v5314;

    // 0x1401b5e4c: mov rcx, qword ptr [rsi + 0x170]
    rcx = v5367;

    // 0x1401b5e5e: mov r8, qword ptr [rsi]
    r8 = v6488;

    // 0x1401b5e6f: xor r15, rax
    r15 = t196;

    // 0x1401b5e72: imul r15, r11
    r15 = t197;

    // 0x1401b5e76: xor r15, r10
    r15 = t198;

    // 0x1401b5e89: sete r9b
    r9 = t199;

    // 0x1401b5e97: xor rax, r12
    rax = t200;

    // 0x1401b5e9a: mov rcx, r13
    rcx = v6587;

    // 0x1401b5e9d: sub rcx, rax
    rcx = t201;

    // 0x1401b5eaa: add rdi, rcx
    rdi = t202;

    // 0x1401b5ead: mov r10, qword ptr [rbp - 0x20]
    r10 = v6704;

    // 0x1401b5eb1: imul rdi, r10
    rdi = t203;

    // 0x1401b5eb5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6572;

    // 0x1401b5eb9: add rax, rsi
    rax = t204;

    // 0x1401b5ebc: add rax, rdi
    rax = t205;

    // 0x1401b5ed6: xor rax, r12
    rax = t206;

    // 0x1401b5ed9: sub r13, rax
    r13 = t207;

    // 0x1401b5ee6: add rcx, r13
    rcx = t208;

    // 0x1401b5ee9: imul rcx, r10
    rcx = t209;

    // 0x1401b5eed: add rax, rsi
    rax = t210;

    // 0x1401b5ef0: add rax, rcx
    rax = t211;

    // 0x1401b5efd: xor rcx, r12
    rcx = t212;

    // 0x1401b5f0d: add rdx, rcx
    rdx = t213;

    // 0x1401b5f1e: and r9d, ebx
    r9 = t214;

    // 0x1401b5f21: imul r9, qword ptr [rbp - 0x10]
    r9 = t215;

    // 0x1401b5f26: add r8, r9
    r8 = t216;

    // 0x1401b5f2d: mov rbx, r9
    rbx = v7385;

    // 0x1401b5f3f: mov r14, r12
    r14 = v6574;

    // 0x1401b5f42: seta al
    rax = t217;

    // 0x1401b5f4f: mov r10, qword ptr [rbp - 0x30]
    r10 = v7126;

    // 0x1401b5f53: mov rdx, r10
    rdx = v7433;

    // 0x1401b5f56: xor rdx, rdi
    rdx = t218;

    // 0x1401b5f59: imul rdx, rdi
    rdx = t219;

    // 0x1401b5f5d: mov rcx, rdx
    rcx = v7444;

    // 0x1401b5f60: shr rcx, 0x3c
    rcx = t220;

    // 0x1401b5f64: mov rsi, rdx
    rsi = v7444;

    // 0x1401b5f67: shr rsi, 0x20
    rsi = t221;

    // 0x1401b5f6b: shr rsi, cl
    rsi = t222;

    // 0x1401b5f6e: xor rsi, rdx
    rsi = t223;

    // 0x1401b5f7b: mov r9, r10
    r9 = v7433;

    // 0x1401b5f7e: xor r9, r8
    r9 = t224;

    // 0x1401b5f81: imul r9, r8
    r9 = t225;

    // 0x1401b5f85: mov rcx, r9
    rcx = v7491;

    // 0x1401b5f88: shr rcx, 0x3c
    rcx = t226;

    // 0x1401b5f8c: mov rdx, r9
    rdx = v7491;

    // 0x1401b5f8f: shr rdx, 0x20
    rdx = t227;

    // 0x1401b5f93: shr rdx, cl
    rdx = t228;

    // 0x1401b5f96: imul rsi, rdi
    rsi = t229;

    // 0x1401b5f9a: xor rdx, r9
    rdx = t230;

    // 0x1401b5f9d: imul rdx, r8
    rdx = t231;

    // 0x1401b5fa1: xor rsi, rdx
    rsi = t232;

    // 0x1401b5fae: mov r8, r10
    r8 = v7433;

    // 0x1401b5fb1: xor r8, rdi
    r8 = t233;

    // 0x1401b5fb4: imul r8, rdi
    r8 = t234;

    // 0x1401b5fb8: mov rcx, r8
    rcx = v7553;

    // 0x1401b5fbb: shr rcx, 0x3c
    rcx = t235;

    // 0x1401b5fbf: mov r9, r8
    r9 = v7553;

    // 0x1401b5fc2: shr r9, 0x20
    r9 = t236;

    // 0x1401b5fc6: shr r9, cl
    r9 = t237;

    // 0x1401b5fd3: xor rcx, rsi
    rcx = t238;

    // 0x1401b5fd6: xor r9, r8
    r9 = t239;

    // 0x1401b5fd9: imul r9, rdi
    r9 = t240;

    // 0x1401b5fdd: xor r9, rdx
    r9 = t241;

    // 0x1401b5fea: xor rsi, r9
    rsi = t242;

    // 0x1401b5fed: mov edi, r14d
    rdi = t243;

    // 0x1401b5ff4: and edi, eax
    rdi = t244;

    // 0x1401b6004: mov r8, rbx
    r8 = v7408;

    // 0x1401b6007: sub r11, rbx
    r11 = t245;

    // 0x1401b600a: imul r11, rdi
    r11 = t246;

    // 0x1401b600e: or rsi, rcx
    rsi = t247;

    // 0x1401b6011: sete bl
    rbx = t248;

    // 0x1401b601e: mov rdi, r10
    rdi = v7433;

    // 0x1401b6021: mov r15, r10
    r15 = v7433;

    // 0x1401b6024: xor rdi, rsi
    rdi = t249;

    // 0x1401b6027: imul rdi, rsi
    rdi = t250;

    // 0x1401b602b: mov rcx, rdi
    rcx = v7689;

    // 0x1401b602e: shr rcx, 0x3c
    rcx = t251;

    // 0x1401b6032: mov r9, rdi
    r9 = v7689;

    // 0x1401b6035: shr r9, 0x20
    r9 = t252;

    // 0x1401b6039: shr r9, cl
    r9 = t253;

    // 0x1401b603c: xor r9, rdi
    r9 = t254;

    // 0x1401b603f: imul r9, rsi
    r9 = t255;

    // 0x1401b6043: and al, bl
    rax = t256;

    // 0x1401b6045: xor r9, rdx
    r9 = t257;

    // 0x1401b6057: sete sil
    rsi = t258;

    // 0x1401b605b: mov r10, rsi
    r10 = v7760;

    // 0x1401b605e: movzx eax, al
    rax = t259;

    // 0x1401b606b: mov rdi, r15
    rdi = v7680;

    // 0x1401b606e: xor rdi, rsi
    rdi = t260;

    // 0x1401b6071: imul rdi, rsi
    rdi = t261;

    // 0x1401b6075: mov rcx, rdi
    rcx = v7779;

    // 0x1401b6078: shr rcx, 0x3c
    rcx = t262;

    // 0x1401b607c: mov r15, rdi
    r15 = v7779;

    // 0x1401b607f: shr r15, 0x20
    r15 = t263;

    // 0x1401b6083: shr r15, cl
    r15 = t264;

    // 0x1401b6086: and r10d, eax
    r10 = t265;

    // 0x1401b6089: mov rbx, r10
    rbx = v7809;

    // 0x1401b6090: xor r15, rdi
    r15 = t266;

    // 0x1401b6093: imul r15, rsi
    r15 = t267;

    // 0x1401b6097: xor r15, rdx
    r15 = t268;

    // 0x1401b609a: sub r15, r8
    r15 = t269;

    // 0x1401b609d: mov r12, r8
    r12 = v7653;

    // 0x1401b60a4: mov rax, r15
    rax = v7847;

    // 0x1401b60a7: sub rax, r11
    rax = t270;

    // 0x1401b60b4: mov r8, qword ptr [rbp - 0x38]
    r8 = v7113;

    // 0x1401b60b8: mov rdi, r8
    rdi = v7880;

    // 0x1401b60bb: xor rdi, rdx
    rdi = t271;

    // 0x1401b60be: imul rdi, rdx
    rdi = t272;

    // 0x1401b60c2: mov rcx, rdi
    rcx = v7891;

    // 0x1401b60c5: shr rcx, 0x3c
    rcx = t273;

    // 0x1401b60c9: mov rsi, rdi
    rsi = v7891;

    // 0x1401b60cc: shr rsi, 0x20
    rsi = t274;

    // 0x1401b60d0: shr rsi, cl
    rsi = t275;

    // 0x1401b60dd: add r9, rax
    r9 = t276;

    // 0x1401b60e0: xor rsi, rdi
    rsi = t277;

    // 0x1401b60e3: imul rsi, rdx
    rsi = t278;

    // 0x1401b60f1: mov rdi, r8
    rdi = v7880;

    // 0x1401b60f4: mov r13, r8
    r13 = v7880;

    // 0x1401b60f7: xor rdi, rdx
    rdi = t279;

    // 0x1401b60fa: imul rdi, rdx
    rdi = t280;

    // 0x1401b60fe: mov rcx, rdi
    rcx = v7954;

    // 0x1401b6101: shr rcx, 0x3c
    rcx = t281;

    // 0x1401b6105: mov rax, rdi
    rax = v7954;

    // 0x1401b6108: shr rax, 0x20
    rax = t282;

    // 0x1401b610c: shr rax, cl
    rax = t283;

    // 0x1401b610f: xor rax, rdi
    rax = t284;

    // 0x1401b6112: imul rax, rdx
    rax = t285;

    // 0x1401b6116: xor rsi, rax
    rsi = t286;

    // 0x1401b6123: xor rdx, rsi
    rdx = t287;

    // 0x1401b6130: mov rdi, r8
    rdi = v7880;

    // 0x1401b6133: xor rdi, rsi
    rdi = t288;

    // 0x1401b6136: imul rdi, rsi
    rdi = t289;

    // 0x1401b613a: mov rcx, rdi
    rcx = v8021;

    // 0x1401b613d: shr rcx, 0x3c
    rcx = t290;

    // 0x1401b6141: mov r10, rdi
    r10 = v8021;

    // 0x1401b6144: shr r10, 0x20
    r10 = t291;

    // 0x1401b6148: shr r10, cl
    r10 = t292;

    // 0x1401b614b: xor r10, rdi
    r10 = t293;

    // 0x1401b614e: imul r10, rsi
    r10 = t294;

    // 0x1401b6152: xor r10, rax
    r10 = t295;

    // 0x1401b615f: xor rcx, r10
    rcx = t296;

    // 0x1401b6162: mov rdi, r9
    rdi = v7922;

    // 0x1401b6165: imul rdi, rbx
    rdi = t297;

    // 0x1401b616d: mov esi, r14d
    rsi = t298;

    // 0x1401b6170: mov r8d, dword ptr [rbp - 0x18]
    r8 = t299;

    // 0x1401b6174: and esi, r8d
    rsi = t300;

    // 0x1401b6177: movzx esi, sil
    rsi = t301;

    // 0x1401b617f: lea r9, [r12 + r11]
    r9 = t302;

    // 0x1401b6183: add r9, rdi
    r9 = t303;

    // 0x1401b6190: sub rbx, r9
    rbx = t304;

    // 0x1401b6193: imul rbx, rsi
    rbx = t305;

    // 0x1401b6197: or rcx, rdx
    rcx = t306;

    // 0x1401b619a: sete dl
    rdx = t307;

    // 0x1401b61a7: mov r10, r13
    r10 = v7945;

    // 0x1401b61aa: mov rdi, r13
    rdi = v7945;

    // 0x1401b61ad: xor rdi, rsi
    rdi = t308;

    // 0x1401b61b0: imul rdi, rsi
    rdi = t309;

    // 0x1401b61b4: mov rcx, rdi
    rcx = v8169;

    // 0x1401b61b7: shr rcx, 0x3c
    rcx = t310;

    // 0x1401b61bb: mov r13, rdi
    r13 = v8169;

    // 0x1401b61be: shr r13, 0x20
    r13 = t311;

    // 0x1401b61c2: shr r13, cl
    r13 = t312;

    // 0x1401b61c5: xor r13, rdi
    r13 = t313;

    // 0x1401b61c8: imul r13, rsi
    r13 = t314;

    // 0x1401b61cc: and r8b, dl
    r8 = t315;

    // 0x1401b61cf: xor r13, rax
    r13 = t316;

    // 0x1401b61e1: sete dl
    rdx = t317;

    // 0x1401b61e4: mov r12, rdx
    r12 = v8240;

    // 0x1401b61f1: mov rdi, r10
    rdi = v8158;

    // 0x1401b61f4: xor rdi, rdx
    rdi = t318;

    // 0x1401b61f7: imul rdi, rdx
    rdi = t319;

    // 0x1401b61fb: mov rcx, rdi
    rcx = v8255;

    // 0x1401b61fe: shr rcx, 0x3c
    rcx = t320;

    // 0x1401b6202: mov rsi, rdi
    rsi = v8255;

    // 0x1401b6205: shr rsi, 0x20
    rsi = t321;

    // 0x1401b6209: shr rsi, cl
    rsi = t322;

    // 0x1401b620c: movzx ecx, r8b
    rcx = t323;

    // 0x1401b6210: and r12d, ecx
    r12 = t324;

    // 0x1401b6217: xor rsi, rdi
    rsi = t325;

    // 0x1401b621a: imul rsi, rdx
    rsi = t326;

    // 0x1401b621e: xor rsi, rax
    rsi = t327;

    // 0x1401b6225: sub rsi, r9
    rsi = t328;

    // 0x1401b6228: sub rsi, rbx
    rsi = t329;

    // 0x1401b6235: mov rax, qword ptr [rbp - 0x30]
    rax = v7126;

    // 0x1401b6239: mov r13, rax
    r13 = v8354;

    // 0x1401b623c: xor r13, rdx
    r13 = t330;

    // 0x1401b623f: imul r13, rdx
    r13 = t331;

    // 0x1401b6243: mov rcx, r13
    rcx = v8365;

    // 0x1401b6246: shr rcx, 0x3c
    rcx = t332;

    // 0x1401b624a: mov rdi, r13
    rdi = v8365;

    // 0x1401b624d: shr rdi, 0x20
    rdi = t333;

    // 0x1401b6251: shr rdi, cl
    rdi = t334;

    // 0x1401b625e: add r8, rsi
    r8 = t335;

    // 0x1401b6261: imul r8, r12
    r8 = t336;

    // 0x1401b6265: lea rcx, [rbx + r8]
    rcx = t337;

    // 0x1401b626d: add rcx, r9
    rcx = t338;

    // 0x1401b627a: sub rsi, rcx
    rsi = t339;

    // 0x1401b627d: xor rdi, r13
    rdi = t340;

    // 0x1401b6280: imul rdi, rdx
    rdi = t341;

    // 0x1401b628e: mov r14, rax
    r14 = v8354;

    // 0x1401b6291: mov r9, rax
    r9 = v8354;

    // 0x1401b6294: xor r14, r13
    r14 = t342;

    // 0x1401b6297: imul r14, r13
    r14 = t343;

    // 0x1401b629b: mov rcx, r14
    rcx = v8463;

    // 0x1401b629e: shr rcx, 0x3c
    rcx = t344;

    // 0x1401b62a2: mov rdx, r14
    rdx = v8463;

    // 0x1401b62a5: shr rdx, 0x20
    rdx = t345;

    // 0x1401b62a9: shr rdx, cl
    rdx = t346;

    // 0x1401b62ac: xor rdx, r14
    rdx = t347;

    // 0x1401b62af: imul rdx, r13
    rdx = t348;

    // 0x1401b62b3: xor rdx, rdi
    rdx = t349;

    // 0x1401b62c0: mov r10, qword ptr [rbp - 0x78]
    r10 = v6570;

    // 0x1401b62c4: mov r12, rax
    r12 = v8354;

    // 0x1401b62c7: xor r12, r14
    r12 = t350;

    // 0x1401b62ca: imul r12, r14
    r12 = t351;

    // 0x1401b62ce: mov rcx, r12
    rcx = v8523;

    // 0x1401b62d1: shr rcx, 0x3c
    rcx = t352;

    // 0x1401b62d5: mov r13, r12
    r13 = v8523;

    // 0x1401b62d8: shr r13, 0x20
    r13 = t353;

    // 0x1401b62dc: shr r13, cl
    r13 = t354;

    // 0x1401b62e9: xor rcx, rdx
    rcx = t355;

    // 0x1401b62ec: xor r13, r12
    r13 = t356;

    // 0x1401b62ef: imul r13, r14
    r13 = t357;

    // 0x1401b62f3: xor r13, rdi
    r13 = t358;

    // 0x1401b6300: xor rdx, r13
    rdx = t359;

    // 0x1401b6303: mov rax, qword ptr [rbp - 0x40]
    rax = v6574;

    // 0x1401b6307: mov r14d, eax
    r14 = t360;

    // 0x1401b630a: mov al, byte ptr [rbp - 1]
    rax = t361;

    // 0x1401b630d: and r14b, al
    r14 = t362;

    // 0x1401b6310: movzx r14d, r14b
    r14 = t363;

    // 0x1401b6318: imul rsi, r14
    rsi = t364;

    // 0x1401b631c: or rdx, rcx
    rdx = t365;

    // 0x1401b631f: sete dl
    rdx = t366;

    // 0x1401b632c: mov r13, r9
    r13 = v8454;

    // 0x1401b632f: xor r13, r14
    r13 = t367;

    // 0x1401b6332: imul r13, r14
    r13 = t368;

    // 0x1401b6336: mov rcx, r13
    rcx = v8641;

    // 0x1401b6339: shr rcx, 0x3c
    rcx = t369;

    // 0x1401b633d: mov r12, r13
    r12 = v8641;

    // 0x1401b6340: shr r12, 0x20
    r12 = t370;

    // 0x1401b6344: shr r12, cl
    r12 = t371;

    // 0x1401b6347: xor r12, r13
    r12 = t372;

    // 0x1401b634a: imul r12, r14
    r12 = t373;

    // 0x1401b634e: and dl, al
    rdx = t374;

    // 0x1401b6350: xor r12, rdi
    r12 = t375;

    // 0x1401b6363: sete r13b
    r13 = t376;

    // 0x1401b6371: mov rax, r9
    rax = v8454;

    // 0x1401b6374: xor rax, r14
    rax = t377;

    // 0x1401b6377: imul rax, r14
    rax = t378;

    // 0x1401b637b: mov rcx, rax
    rcx = v8725;

    // 0x1401b637e: shr rcx, 0x3c
    rcx = t379;

    // 0x1401b6382: mov r12, rax
    r12 = v8725;

    // 0x1401b6385: shr r12, 0x20
    r12 = t380;

    // 0x1401b6389: shr r12, cl
    r12 = t381;

    // 0x1401b638c: movzx ecx, dl
    rcx = t382;

    // 0x1401b638f: and r13d, ecx
    r13 = t383;

    // 0x1401b6392: xor r12, rax
    r12 = t384;

    // 0x1401b6395: imul r12, r14
    r12 = t385;

    // 0x1401b6399: xor r12, rdi
    r12 = t386;

    // 0x1401b639c: sub r12, qword ptr [rbp - 0x48]
    r12 = t387;

    // 0x1401b63a0: sub r12, rbx
    r12 = t388;

    // 0x1401b63a3: sub r12, r8
    r12 = t389;

    // 0x1401b63a6: sub r12, rsi
    r12 = t390;

    // 0x1401b63b3: add rax, r12
    rax = t391;

    // 0x1401b63b6: mov r14, qword ptr [rbp - 0x20]
    r14 = v7389;

    // 0x1401b63ba: add r11, r14
    r11 = t392;

    // 0x1401b63bd: add r11, qword ptr [rbp - 0x60]
    r11 = t393;

    // 0x1401b63c1: add r11, qword ptr [rbp - 0x50]
    r11 = t394;

    // 0x1401b63c5: add r11, rsi
    r11 = t395;

    // 0x1401b63d2: add rcx, r11
    rcx = t396;

    // 0x1401b63d5: imul rax, r13
    rax = t397;

    // 0x1401b63d9: add rcx, rax
    rcx = t398;

    // 0x1401b63e6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6574;

    // 0x1401b63ea: xor rdx, rdi
    rdx = t399;

    // 0x1401b63f7: xor rax, rdi
    rax = t400;

    // 0x1401b6404: xor rsi, rdi
    rsi = t401;

    // 0x1401b6407: mov ebx, edi
    rbx = t402;

    // 0x1401b6409: not bl
    rbx = t403;

    // 0x1401b640b: movzx edi, bl
    rdi = t404;

    // 0x1401b640e: and edi, 1
    rdi = t405;

    // 0x1401b6411: or rdi, qword ptr [rbp - 0xa8]
    rdi = t406;

    // 0x1401b6418: or r13, qword ptr [rbp - 0x58]
    r13 = t407;

    // 0x1401b641f: mov r11, qword ptr [rbp - 0x98]
    r11 = v6642;

    // 0x1401b6426: mov r8, r11
    r8 = v8953;

    // 0x1401b6429: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7087;

    // 0x1401b6430: sub r8, rbx
    r8 = t408;

    // 0x1401b6433: mov r12, qword ptr [rbp - 0x18]
    r12 = v8289;

    // 0x1401b6437: or rdi, r12
    rdi = t409;

    // 0x1401b643a: or rdi, r13
    rdi = t410;

    // 0x1401b643d: imul r8, rdi
    r8 = t411;

    // 0x1401b6441: add r8, rbx
    r8 = t412;

    // 0x1401b6448: sub rbx, r11
    rbx = t413;

    // 0x1401b644b: imul rbx, rdi
    rbx = t414;

    // 0x1401b644f: add rbx, r11
    rbx = t415;

    // 0x1401b6456: mov r8, qword ptr [rbp - 0x90]
    r8 = v7152;

    // 0x1401b645d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7113;

    // 0x1401b6461: sub rbx, r8
    rbx = t416;

    // 0x1401b6464: imul rbx, rdi
    rbx = t417;

    // 0x1401b6468: add rbx, r8
    rbx = t418;

    // 0x1401b6472: sub r9, r8
    r9 = t419;

    // 0x1401b6475: imul r9, rdi
    r9 = t420;

    // 0x1401b6479: add r9, r8
    r9 = t421;

    // 0x1401b6483: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7139;

    // 0x1401b648a: sub rbx, r11
    rbx = t422;

    // 0x1401b648d: imul rbx, rdi
    rbx = t423;

    // 0x1401b6491: add rbx, r11
    rbx = t424;

    // 0x1401b649b: sub r8, rdx
    r8 = t425;

    // 0x1401b649e: mov r11, r8
    r11 = v9136;

    // 0x1401b64ab: add r8, r11
    r8 = t426;

    // 0x1401b64ae: imul r8, rdi
    r8 = t427;

    // 0x1401b64bc: add rdi, rdx
    rdi = t428;

    // 0x1401b64bf: add rdi, r8
    rdi = t429;

    // 0x1401b64c9: sub rsi, rax
    rsi = t430;

    // 0x1401b64d6: add rdi, rsi
    rdi = t431;

    // 0x1401b64de: sub rsi, qword ptr [rbp - 0x68]
    rsi = t432;

    // 0x1401b64e2: mov r11, qword ptr [rbp - 0x28]
    r11 = v7633;

    // 0x1401b64e6: imul rsi, r11
    rsi = t433;

    // 0x1401b64ea: sub r15, rsi
    r15 = t434;

    // 0x1401b64f7: add r8, r15
    r8 = t435;

    // 0x1401b64fa: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7809;

    // 0x1401b64fe: imul r8, rdx
    r8 = t436;

    // 0x1401b6502: or rdx, r11
    rdx = t437;

    // 0x1401b650f: add r9, rax
    r9 = t438;

    // 0x1401b6512: imul rdi, rdx
    rdi = t439;

    // 0x1401b6516: add r9, rdi
    r9 = t440;

    // 0x1401b6520: mov r9, qword ptr [rbp - 0x80]
    r9 = v7100;

    // 0x1401b6524: mov rax, r14
    rax = v8826;

    // 0x1401b6527: add rax, r9
    rax = t441;

    // 0x1401b652a: add rax, rsi
    rax = t442;

    // 0x1401b652d: mov rsi, rax
    rsi = v9299;

    // 0x1401b653a: add rax, rsi
    rax = t443;

    // 0x1401b653d: add rax, r8
    rax = t444;

    // 0x1401b6547: mov rdi, r12
    rdi = v8967;

    // 0x1401b654a: or rdi, qword ptr [rbp - 0x10]
    rdi = t445;

    // 0x1401b6558: imul rax, rdx
    rax = t446;

    // 0x1401b6566: imul rdx, rsi
    rdx = t447;

    // 0x1401b6574: add rsi, rdx
    rsi = t448;

    // 0x1401b6577: imul rsi, rdi
    rsi = t449;

    // 0x1401b657b: sub rdx, rsi
    rdx = t450;

    // 0x1401b6588: add rdi, rdx
    rdi = t451;

    // 0x1401b658b: imul rdi, r13
    rdi = t452;

    // 0x1401b658f: add rax, r9
    rax = t453;

    // 0x1401b6592: add rax, rsi
    rax = t454;

    // 0x1401b6595: add rax, rdi
    rax = t455;

    // 0x1401b65a2: add rdx, rax
    rdx = t456;

    // 0x1401b65a5: add rdx, rcx
    rdx = t457;

    // 0x1401b65a8: mov r12, r10
    r12 = v8512;

    // 0x1401b65b2: pop rbp
    rbp = v5644;

    // 0x14041d5d7: mov rsp, r12
    rsp = v9437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9018;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9053;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9084;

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
    r10 = v9117;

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
    rdx = v9170;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041d5e7: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t472;
    *(uint8_t*)0x7fff001fee96 = t473;
    *(uint8_t*)0x7fff001fee95 = t474;
    *(uint8_t*)0x7fff001fee94 = t475;
    *(uint8_t*)0x7fff001fee93 = t476;
    *(uint8_t*)0x7fff001fee92 = t477;
    *(uint8_t*)0x7fff001fee91 = t478;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t479;
    *(uint8_t*)0x7fff001feece = t480;
    *(uint8_t*)0x7fff001feecd = t481;
    *(uint8_t*)0x7fff001feecc = t482;
    *(uint8_t*)0x7fff001feecb = t483;
    *(uint8_t*)0x7fff001feeca = t484;
    *(uint8_t*)0x7fff001feec9 = t485;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t507;
    *(uint8_t*)0x7fff001fef46 = t508;
    *(uint8_t*)0x7fff001fef45 = t509;
    *(uint8_t*)0x7fff001fef44 = t510;
    *(uint8_t*)0x7fff001fef43 = t511;
    *(uint8_t*)0x7fff001fef42 = t512;
    *(uint8_t*)0x7fff001fef41 = t513;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t521;
    *(uint8_t*)0x7fff001fef96 = t522;
    *(uint8_t*)0x7fff001fef95 = t523;
    *(uint8_t*)0x7fff001fef94 = t524;
    *(uint8_t*)0x7fff001fef93 = t525;
    *(uint8_t*)0x7fff001fef92 = t526;
    *(uint8_t*)0x7fff001fef91 = t527;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140434a70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003b55c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003b56d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401b5c36: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401b5c6b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1401b5c8c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe593bb4ce3b36c56;

    // 0x1401b5ca6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xed56db70fd8d0ee4;

    // 0x1401b5cad: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1401b5cbb: cmp r12, rax
    *(bytes<0>*)<sym> = 0xed56db70fd8d0ee3;

    // 0x1401b5cc6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2904;

    // 0x1401b5cd2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x1401b5d62: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
    *(uint64_t*)0x7fff001fee20 = v3087;

    // 0x1401b5daf: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t549;
    *(uint8_t*)0x7fff001fed9e = t550;
    *(uint8_t*)0x7fff001fed9d = t551;
    *(uint8_t*)0x7fff001fed9c = t552;
    *(uint8_t*)0x7fff001fed9b = t553;
    *(uint8_t*)0x7fff001fed9a = t554;
    *(uint8_t*)0x7fff001fed99 = t555;
    *(uint64_t*)0x7fff001fed98 = v2864;

    // 0x1401b5e16: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t556;
    *(uint8_t*)0x7fff001fedae = t557;
    *(uint8_t*)0x7fff001fedad = t558;
    *(uint8_t*)0x7fff001fedac = t559;
    *(uint8_t*)0x7fff001fedab = t560;
    *(uint8_t*)0x7fff001fedaa = t561;
    *(uint8_t*)0x7fff001feda9 = t562;
    *(uint64_t*)0x7fff001feda8 = v3307;

    // 0x1401b5e24: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3320;

    // 0x1401b5e2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x1401b5e3a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3346;

    // 0x1401b5e45: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3359;

    // 0x1401b5e53: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1401b5e57: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t570;
    *(uint8_t*)0x7fff001feda6 = t571;
    *(uint8_t*)0x7fff001feda5 = t572;
    *(uint8_t*)0x7fff001feda4 = t573;
    *(uint8_t*)0x7fff001feda3 = t574;
    *(uint8_t*)0x7fff001feda2 = t575;
    *(uint8_t*)0x7fff001feda1 = t576;
    *(uint64_t*)0x7fff001feda0 = v3372;

    // 0x1401b5e6b: mov qword ptr [rcx + rdi], r9
    *(uint64_t*)0x7fff001fed80 = v2968;

    // 0x1401b5e86: cmp r15, rax
    *(bytes<0>*)<sym> = t577;

    // 0x1401b5ec9: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fed83 = t567;
    *(uint8_t*)0x7fff001fed82 = t568;
    *(uint8_t*)0x7fff001fed81 = t569;
    *(uint32_t*)0x7fff001fed80 = t578;

    // 0x1401b5f1a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xbe;
    *(uint8_t*)0x7fff001fed85 = 0x8;
    *(uint8_t*)0x7fff001fed84 = 0x5c;
    *(uint8_t*)0x7fff001fed83 = 0xf5;
    *(uint8_t*)0x7fff001fed82 = 0x68;
    *(uint8_t*)0x7fff001fed81 = 0x17;
    *(uint64_t*)0x7fff001fed80 = v3576;

    // 0x1401b5f1e: and r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x1401b5f29: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t580;
    *(uint8_t*)0x7fff001fee16 = t581;
    *(uint8_t*)0x7fff001fee15 = t582;
    *(uint8_t*)0x7fff001fee14 = t583;
    *(uint8_t*)0x7fff001fee13 = t584;
    *(uint8_t*)0x7fff001fee12 = t585;
    *(uint8_t*)0x7fff001fee11 = t586;
    *(uint64_t*)0x7fff001fee10 = v3609;

    // 0x1401b5f3c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x513ad93edae92478;

    // 0x1401b5ff0: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1401b5ff6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3851;

    // 0x1401b6054: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9a049ed56be51a55;

    // 0x1401b608c: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4024;

    // 0x1401b60a0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t587;
    *(uint8_t*)0x7fff001fedce = t588;
    *(uint8_t*)0x7fff001fedcd = t589;
    *(uint8_t*)0x7fff001fedcc = t590;
    *(uint8_t*)0x7fff001fedcb = t591;
    *(uint8_t*)0x7fff001fedca = t592;
    *(uint8_t*)0x7fff001fedc9 = t593;
    *(uint64_t*)0x7fff001fedc8 = v3871;

    // 0x1401b6169: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4294;

    // 0x1401b617b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4320;

    // 0x1401b61de: cmp r13, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x1401b6213: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4496;

    // 0x1401b6221: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t595;
    *(uint8_t*)0x7fff001fedee = t596;
    *(uint8_t*)0x7fff001feded = t597;
    *(uint8_t*)0x7fff001fedec = t598;
    *(uint8_t*)0x7fff001fedeb = t599;
    *(uint8_t*)0x7fff001fedea = t600;
    *(uint8_t*)0x7fff001fede9 = t601;
    *(uint64_t*)0x7fff001fede8 = v4335;

    // 0x1401b6269: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4615;

    // 0x1401b6314: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4808;

    // 0x1401b6360: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd3a41768887365bd;

    // 0x1401b641c: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v5075;

    // 0x1401b6444: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v5184;

    // 0x1401b6452: mov qword ptr [r10 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t616;
    *(uint8_t*)0x7fff001fee76 = t617;
    *(uint8_t*)0x7fff001fee75 = t618;
    *(uint8_t*)0x7fff001fee74 = t619;
    *(uint8_t*)0x7fff001fee73 = t620;
    *(uint8_t*)0x7fff001fee72 = t621;
    *(uint8_t*)0x7fff001fee71 = t622;
    *(uint64_t*)0x7fff001fee70 = v5215;

    // 0x1401b646b: mov qword ptr [r10 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v5250;

    // 0x1401b647c: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t630;
    *(uint8_t*)0x7fff001fef36 = t631;
    *(uint8_t*)0x7fff001fef35 = t632;
    *(uint8_t*)0x7fff001fef34 = t633;
    *(uint8_t*)0x7fff001fef33 = t634;
    *(uint8_t*)0x7fff001fef32 = t635;
    *(uint8_t*)0x7fff001fef31 = t636;
    *(uint64_t*)0x7fff001fef30 = v5281;

    // 0x1401b6494: mov qword ptr [r10 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = t637;
    *(uint8_t*)0x7fff001fef6e = t638;
    *(uint8_t*)0x7fff001fef6d = t639;
    *(uint8_t*)0x7fff001fef6c = t640;
    *(uint8_t*)0x7fff001fef6b = t641;
    *(uint8_t*)0x7fff001fef6a = t642;
    *(uint8_t*)0x7fff001fef69 = t643;
    *(uint64_t*)0x7fff001fef68 = v5314;

    // 0x1401b64c2: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v5367;

    // 0x1401b6519: mov qword ptr [r10 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v5465;

    // 0x1401b6540: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v5516;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5648;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5376;
    *(uint8_t*)0x7fff001fefee = v5377;
    *(uint8_t*)0x7fff001fefed = v5378;
    *(uint8_t*)0x7fff001fefec = v5379;
    *(uint8_t*)0x7fff001fefeb = v5380;
    *(uint8_t*)0x7fff001fefea = v5381;
    *(uint8_t*)0x7fff001fefe9 = v5382;
    *(uint128_t*)0x7fff001fefe8 = v5734;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5795;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t660;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v5323;
    *(uint8_t*)0x7fff001fefa6 = v5324;
    *(uint8_t*)0x7fff001fefa5 = v5325;
    *(uint8_t*)0x7fff001fefa4 = v5326;
    *(uint8_t*)0x7fff001fefa3 = v5327;
    *(uint8_t*)0x7fff001fefa2 = v5328;
    *(uint8_t*)0x7fff001fefa1 = v5329;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5886;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t661;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v5947;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5290;
    *(uint8_t*)0x7fff001fef6e = v5291;
    *(uint8_t*)0x7fff001fef6d = v5292;
    *(uint8_t*)0x7fff001fef6c = v5293;
    *(uint8_t*)0x7fff001fef6b = v5294;
    *(uint8_t*)0x7fff001fef6a = v5295;
    *(uint8_t*)0x7fff001fef69 = v5296;
    *(uint128_t*)0x7fff001fef68 = v5978;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t663;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5259;
    *(uint8_t*)0x7fff001fef66 = v5260;
    *(uint8_t*)0x7fff001fef65 = v5261;
    *(uint8_t*)0x7fff001fef64 = v5262;
    *(uint8_t*)0x7fff001fef63 = v5263;
    *(uint8_t*)0x7fff001fef62 = v5264;
    *(uint8_t*)0x7fff001fef61 = v5265;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6009;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6190;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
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
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6281;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5224;
    *(uint8_t*)0x7fff001feeae = v5225;
    *(uint8_t*)0x7fff001feead = v5226;
    *(uint8_t*)0x7fff001feeac = v5227;
    *(uint8_t*)0x7fff001feeab = v5228;
    *(uint8_t*)0x7fff001feeaa = v5229;
    *(uint8_t*)0x7fff001feea9 = v5230;
    *(uint128_t*)0x7fff001feea8 = v6342;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5193;
    *(uint8_t*)0x7fff001fee86 = v5194;
    *(uint8_t*)0x7fff001fee85 = v5195;
    *(uint8_t*)0x7fff001fee84 = v5196;
    *(uint8_t*)0x7fff001fee83 = v5197;
    *(uint8_t*)0x7fff001fee82 = v5198;
    *(uint8_t*)0x7fff001fee81 = v5199;
    *(uint8_t*)0x7fff001fee7f = v5140;
    *(uint8_t*)0x7fff001fee7e = v5141;
    *(uint8_t*)0x7fff001fee7d = v5142;
    *(uint8_t*)0x7fff001fee7c = v5143;
    *(uint8_t*)0x7fff001fee7b = v5144;
    *(uint8_t*)0x7fff001fee7a = v5145;
    *(uint8_t*)0x7fff001fee79 = v5146;
    *(uint128_t*)0x7fff001fee78 = v6433;

    // 0x141e2ca44: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t668;
    *(uint8_t*)0x7fff001fee7e = t669;
    *(uint8_t*)0x7fff001fee7d = t670;
    *(uint8_t*)0x7fff001fee7c = t671;
    *(uint8_t*)0x7fff001fee7b = t672;
    *(uint8_t*)0x7fff001fee7a = t673;
    *(uint8_t*)0x7fff001fee79 = t674;
    *(uint64_t*)0x7fff001fee78 = v6488;

    // 0x141e2ca55: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t675;
    *(uint8_t*)0x7fff001ff016 = t676;
    *(uint8_t*)0x7fff001ff015 = t677;
    *(uint8_t*)0x7fff001ff014 = t678;
    *(uint8_t*)0x7fff001ff013 = t679;
    *(uint8_t*)0x7fff001ff012 = t680;
    *(uint8_t*)0x7fff001ff011 = t681;
    *(uint64_t*)0x7fff001ff010 = v6509;

    // 0x1401b5c36: push rbp
    *(uint8_t*)0x7fff001fee67 = t682;
    *(uint8_t*)0x7fff001fee66 = t683;
    *(uint8_t*)0x7fff001fee65 = t684;
    *(uint8_t*)0x7fff001fee64 = t685;
    *(uint8_t*)0x7fff001fee63 = t686;
    *(uint8_t*)0x7fff001fee62 = t687;
    *(uint8_t*)0x7fff001fee61 = t688;
    *(uint64_t*)0x7fff001fee60 = v5644;

    // 0x1401b5c6b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee38 = v6572;

    // 0x1401b5c8c: cmp r12, rax
    *(bytes<0>*)<sym> = t689;

    // 0x1401b5c92: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee5f = t690;
    *(uint8_t*)0x7fff001fee5f = t690;

    // 0x1401b5ca6: cmp r12, rax
    *(bytes<0>*)<sym> = t691;

    // 0x1401b5cad: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee48 = t692;

    // 0x1401b5cbb: cmp r12, rax
    *(bytes<0>*)<sym> = t693;

    // 0x1401b5cc6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6682;

    // 0x1401b5ccf: movzx eax, al
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x1401b5cd2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v6704;

    // 0x1401b5d62: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t703;
    *(uint8_t*)0x7fff001fee56 = t704;
    *(uint8_t*)0x7fff001fee55 = t705;
    *(uint8_t*)0x7fff001fee54 = t706;
    *(uint8_t*)0x7fff001fee53 = t707;
    *(uint8_t*)0x7fff001fee52 = t708;
    *(uint8_t*)0x7fff001fee51 = t709;
    *(uint64_t*)0x7fff001fee50 = v6867;

    // 0x1401b5daf: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fedcf = t710;
    *(uint8_t*)0x7fff001fedce = t711;
    *(uint8_t*)0x7fff001fedcd = t712;
    *(uint8_t*)0x7fff001fedcc = t713;
    *(uint8_t*)0x7fff001fedcb = t714;
    *(uint8_t*)0x7fff001fedca = t715;
    *(uint8_t*)0x7fff001fedc9 = t716;
    *(uint64_t*)0x7fff001fedc8 = v6642;

    // 0x1401b5e16: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001feddf = t717;
    *(uint8_t*)0x7fff001fedde = t718;
    *(uint8_t*)0x7fff001feddd = t719;
    *(uint8_t*)0x7fff001feddc = t720;
    *(uint8_t*)0x7fff001feddb = t721;
    *(uint8_t*)0x7fff001fedda = t722;
    *(uint8_t*)0x7fff001fedd9 = t723;
    *(uint64_t*)0x7fff001fedd8 = v7087;

    // 0x1401b5e24: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v7100;

    // 0x1401b5e2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee2f = t724;
    *(uint8_t*)0x7fff001fee2e = t725;
    *(uint8_t*)0x7fff001fee2d = t726;
    *(uint8_t*)0x7fff001fee2c = t727;
    *(uint8_t*)0x7fff001fee2b = t728;
    *(uint8_t*)0x7fff001fee2a = t729;
    *(uint8_t*)0x7fff001fee29 = t730;
    *(uint64_t*)0x7fff001fee28 = v7113;

    // 0x1401b5e3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = t731;
    *(uint8_t*)0x7fff001fee36 = t732;
    *(uint8_t*)0x7fff001fee35 = t733;
    *(uint8_t*)0x7fff001fee34 = t734;
    *(uint8_t*)0x7fff001fee33 = t735;
    *(uint8_t*)0x7fff001fee32 = t736;
    *(uint8_t*)0x7fff001fee31 = t737;
    *(uint64_t*)0x7fff001fee30 = v7126;

    // 0x1401b5e45: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fedc7 = t738;
    *(uint8_t*)0x7fff001fedc6 = t739;
    *(uint8_t*)0x7fff001fedc5 = t740;
    *(uint8_t*)0x7fff001fedc4 = t741;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v7139;

    // 0x1401b5e53: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v6570;

    // 0x1401b5e57: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = t745;
    *(uint8_t*)0x7fff001fedd6 = t746;
    *(uint8_t*)0x7fff001fedd5 = t747;
    *(uint8_t*)0x7fff001fedd4 = t748;
    *(uint8_t*)0x7fff001fedd3 = t749;
    *(uint8_t*)0x7fff001fedd2 = t750;
    *(uint8_t*)0x7fff001fedd1 = t751;
    *(uint64_t*)0x7fff001fedd0 = v7152;

    // 0x1401b5e6b: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001fedb7 = t752;
    *(uint8_t*)0x7fff001fedb6 = t753;
    *(uint8_t*)0x7fff001fedb5 = t754;
    *(uint8_t*)0x7fff001fedb4 = t755;
    *(uint8_t*)0x7fff001fedb3 = t756;
    *(uint8_t*)0x7fff001fedb2 = t757;
    *(uint8_t*)0x7fff001fedb1 = t758;
    *(uint64_t*)0x7fff001fedb0 = v6748;

    // 0x1401b5e86: cmp r15, rax
    *(bytes<0>*)<sym> = t759;

    // 0x1401b5ec9: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fedb3 = t728;
    *(uint8_t*)0x7fff001fedb2 = t729;
    *(uint8_t*)0x7fff001fedb1 = t730;
    *(uint32_t*)0x7fff001fedb0 = t760;

    // 0x1401b5f1a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedb7 = t761;
    *(uint8_t*)0x7fff001fedb6 = t762;
    *(uint8_t*)0x7fff001fedb5 = t763;
    *(uint8_t*)0x7fff001fedb4 = t764;
    *(uint8_t*)0x7fff001fedb3 = t765;
    *(uint8_t*)0x7fff001fedb2 = t766;
    *(uint8_t*)0x7fff001fedb1 = t767;
    *(uint64_t*)0x7fff001fedb0 = v7356;

    // 0x1401b5f1e: and r9d, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x1401b5f29: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee47 = t769;
    *(uint8_t*)0x7fff001fee46 = t770;
    *(uint8_t*)0x7fff001fee45 = t771;
    *(uint8_t*)0x7fff001fee44 = t772;
    *(uint8_t*)0x7fff001fee43 = t773;
    *(uint8_t*)0x7fff001fee42 = t774;
    *(uint8_t*)0x7fff001fee41 = t775;
    *(uint64_t*)0x7fff001fee40 = v7389;

    // 0x1401b5f3c: cmp r12, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x1401b5fed: mov edi, r14d
    *(bytes<0>*)<sym> = t777;

    // 0x1401b5ff0: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fee27 = t778;
    *(uint8_t*)0x7fff001fee26 = t779;
    *(uint8_t*)0x7fff001fee25 = t780;
    *(uint8_t*)0x7fff001fee24 = t781;
    *(uint8_t*)0x7fff001fee23 = t782;
    *(uint8_t*)0x7fff001fee22 = t783;
    *(uint8_t*)0x7fff001fee21 = t784;
    *(uint64_t*)0x7fff001fee20 = v6574;

    // 0x1401b5ff4: and edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1401b5ff6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee3f = t786;
    *(uint8_t*)0x7fff001fee3e = t787;
    *(uint8_t*)0x7fff001fee3d = t788;
    *(uint8_t*)0x7fff001fee3c = t789;
    *(uint8_t*)0x7fff001fee3b = t790;
    *(uint8_t*)0x7fff001fee3a = t791;
    *(uint8_t*)0x7fff001fee39 = t792;
    *(uint64_t*)0x7fff001fee38 = v7633;

    // 0x1401b6054: cmp r9, rcx
    *(bytes<0>*)<sym> = t793;

    // 0x1401b605e: movzx eax, al
    *(bytes<0>*)<sym> = t794;
    *(bytes<0>*)<sym> = t795;

    // 0x1401b6086: and r10d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1401b608c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedf7 = t797;
    *(uint8_t*)0x7fff001fedf6 = t798;
    *(uint8_t*)0x7fff001fedf5 = t799;
    *(uint8_t*)0x7fff001fedf4 = t800;
    *(uint8_t*)0x7fff001fedf3 = t801;
    *(uint8_t*)0x7fff001fedf2 = t802;
    *(uint8_t*)0x7fff001fedf1 = t803;
    *(uint64_t*)0x7fff001fedf0 = v7809;

    // 0x1401b60a0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedff = t804;
    *(uint8_t*)0x7fff001fedfe = t805;
    *(uint8_t*)0x7fff001fedfd = t806;
    *(uint8_t*)0x7fff001fedfc = t807;
    *(uint8_t*)0x7fff001fedfb = t808;
    *(uint8_t*)0x7fff001fedfa = t809;
    *(uint8_t*)0x7fff001fedf9 = t810;
    *(uint64_t*)0x7fff001fedf8 = v7653;

    // 0x1401b6169: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee07 = t811;
    *(uint8_t*)0x7fff001fee06 = t812;
    *(uint8_t*)0x7fff001fee05 = t813;
    *(uint8_t*)0x7fff001fee04 = t814;
    *(uint8_t*)0x7fff001fee03 = t815;
    *(uint8_t*)0x7fff001fee02 = t816;
    *(uint8_t*)0x7fff001fee01 = t817;
    *(uint64_t*)0x7fff001fee00 = v8079;

    // 0x1401b616d: mov esi, r14d
    *(bytes<0>*)<sym> = t777;

    // 0x1401b6170: mov r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t692;

    // 0x1401b6174: and esi, r8d
    *(bytes<0>*)<sym> = t818;

    // 0x1401b6177: movzx esi, sil
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x1401b617b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = t821;
    *(uint8_t*)0x7fff001fee56 = t822;
    *(uint8_t*)0x7fff001fee55 = t823;
    *(uint8_t*)0x7fff001fee54 = t824;
    *(uint8_t*)0x7fff001fee53 = t825;
    *(uint8_t*)0x7fff001fee52 = t826;
    *(uint8_t*)0x7fff001fee51 = t827;
    *(uint64_t*)0x7fff001fee50 = v8110;

    // 0x1401b61de: cmp r13, rcx
    *(bytes<0>*)<sym> = t828;

    // 0x1401b620c: movzx ecx, r8b
    *(bytes<0>*)<sym> = t829;
    *(bytes<0>*)<sym> = t830;

    // 0x1401b6210: and r12d, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x1401b6213: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee4f = t832;
    *(uint8_t*)0x7fff001fee4e = t833;
    *(uint8_t*)0x7fff001fee4d = t834;
    *(uint8_t*)0x7fff001fee4c = t835;
    *(uint8_t*)0x7fff001fee4b = t836;
    *(uint8_t*)0x7fff001fee4a = t837;
    *(uint8_t*)0x7fff001fee49 = t838;
    *(uint64_t*)0x7fff001fee48 = v8289;

    // 0x1401b6221: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee1f = t839;
    *(uint8_t*)0x7fff001fee1e = t840;
    *(uint8_t*)0x7fff001fee1d = t841;
    *(uint8_t*)0x7fff001fee1c = t842;
    *(uint8_t*)0x7fff001fee1b = t843;
    *(uint8_t*)0x7fff001fee1a = t844;
    *(uint8_t*)0x7fff001fee19 = t845;
    *(uint64_t*)0x7fff001fee18 = v8125;

    // 0x1401b6269: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t846;
    *(uint8_t*)0x7fff001fee16 = t847;
    *(uint8_t*)0x7fff001fee15 = t848;
    *(uint8_t*)0x7fff001fee14 = t849;
    *(uint8_t*)0x7fff001fee13 = t850;
    *(uint8_t*)0x7fff001fee12 = t851;
    *(uint8_t*)0x7fff001fee11 = t852;
    *(uint64_t*)0x7fff001fee10 = v8408;

    // 0x1401b6307: mov r14d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x1401b6310: movzx r14d, r14b
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x1401b6314: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee0f = t856;
    *(uint8_t*)0x7fff001fee0e = t857;
    *(uint8_t*)0x7fff001fee0d = t858;
    *(uint8_t*)0x7fff001fee0c = t859;
    *(uint8_t*)0x7fff001fee0b = t860;
    *(uint8_t*)0x7fff001fee0a = t861;
    *(uint8_t*)0x7fff001fee09 = t862;
    *(uint64_t*)0x7fff001fee08 = v8604;

    // 0x1401b6360: cmp r12, rcx
    *(bytes<0>*)<sym> = t863;

    // 0x1401b638c: movzx ecx, dl
    *(bytes<0>*)<sym> = t864;
    *(bytes<0>*)<sym> = t865;

    // 0x1401b638f: and r13d, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x1401b6407: mov ebx, edi
    *(bytes<0>*)<sym> = t867;

    // 0x1401b640b: movzx edi, bl
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x1401b640e: and edi, 1
    *(bytes<0>*)<sym> = t870;

    // 0x1401b641c: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee7f = t871;
    *(uint8_t*)0x7fff001fee7e = t872;
    *(uint8_t*)0x7fff001fee7d = t873;
    *(uint8_t*)0x7fff001fee7c = t874;
    *(uint8_t*)0x7fff001fee7b = t875;
    *(uint8_t*)0x7fff001fee7a = t876;
    *(uint8_t*)0x7fff001fee79 = t877;
    *(uint64_t*)0x7fff001fee78 = v8874;

    // 0x1401b6444: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee87 = t878;
    *(uint8_t*)0x7fff001fee86 = t879;
    *(uint8_t*)0x7fff001fee85 = t880;
    *(uint8_t*)0x7fff001fee84 = t881;
    *(uint8_t*)0x7fff001fee83 = t882;
    *(uint8_t*)0x7fff001fee82 = t883;
    *(uint8_t*)0x7fff001fee81 = t884;
    *(uint64_t*)0x7fff001fee80 = v8987;

    // 0x1401b6452: mov qword ptr [r10 + 0x30], rbx
    *(uint8_t*)0x7fff001feeaf = t885;
    *(uint8_t*)0x7fff001feeae = t886;
    *(uint8_t*)0x7fff001feead = t887;
    *(uint8_t*)0x7fff001feeac = t888;
    *(uint8_t*)0x7fff001feeab = t889;
    *(uint8_t*)0x7fff001feeaa = t890;
    *(uint8_t*)0x7fff001feea9 = t891;
    *(uint64_t*)0x7fff001feea8 = v9018;

    // 0x1401b646b: mov qword ptr [r10 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef67 = t892;
    *(uint8_t*)0x7fff001fef66 = t893;
    *(uint8_t*)0x7fff001fef65 = t894;
    *(uint8_t*)0x7fff001fef64 = t895;
    *(uint8_t*)0x7fff001fef63 = t896;
    *(uint8_t*)0x7fff001fef62 = t897;
    *(uint8_t*)0x7fff001fef61 = t898;
    *(uint64_t*)0x7fff001fef60 = v9053;

    // 0x1401b647c: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef6f = t899;
    *(uint8_t*)0x7fff001fef6e = t900;
    *(uint8_t*)0x7fff001fef6d = t901;
    *(uint8_t*)0x7fff001fef6c = t902;
    *(uint8_t*)0x7fff001fef6b = t903;
    *(uint8_t*)0x7fff001fef6a = t904;
    *(uint8_t*)0x7fff001fef69 = t905;
    *(uint64_t*)0x7fff001fef68 = v9084;

    // 0x1401b6494: mov qword ptr [r10 + 0x128], rbx
    *(uint8_t*)0x7fff001fefa7 = t906;
    *(uint8_t*)0x7fff001fefa6 = t907;
    *(uint8_t*)0x7fff001fefa5 = t908;
    *(uint8_t*)0x7fff001fefa4 = t909;
    *(uint8_t*)0x7fff001fefa3 = t910;
    *(uint8_t*)0x7fff001fefa2 = t911;
    *(uint8_t*)0x7fff001fefa1 = t912;
    *(uint64_t*)0x7fff001fefa0 = v9117;

    // 0x1401b64c2: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefef = t913;
    *(uint8_t*)0x7fff001fefee = t914;
    *(uint8_t*)0x7fff001fefed = t915;
    *(uint8_t*)0x7fff001fefec = t916;
    *(uint8_t*)0x7fff001fefeb = t917;
    *(uint8_t*)0x7fff001fefea = t918;
    *(uint8_t*)0x7fff001fefe9 = t919;
    *(uint64_t*)0x7fff001fefe8 = v9170;

    // 0x1401b6519: mov qword ptr [r10 + 0x198], r9
    *(uint8_t*)0x7fff001ff017 = t920;
    *(uint8_t*)0x7fff001ff016 = t921;
    *(uint8_t*)0x7fff001ff015 = t922;
    *(uint8_t*)0x7fff001ff014 = t923;
    *(uint8_t*)0x7fff001ff013 = t924;
    *(uint8_t*)0x7fff001ff012 = t925;
    *(uint8_t*)0x7fff001ff011 = t926;
    *(uint64_t*)0x7fff001ff010 = v9268;

    // 0x1401b6540: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t927;
    *(uint8_t*)0x7fff001ff01e = t928;
    *(uint8_t*)0x7fff001ff01d = t929;
    *(uint8_t*)0x7fff001ff01c = t930;
    *(uint8_t*)0x7fff001ff01b = t931;
    *(uint8_t*)0x7fff001ff01a = t932;
    *(uint8_t*)0x7fff001ff019 = t933;
    *(uint64_t*)0x7fff001ff018 = v9319;

    // 0x14041d5da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x41;
    *(uint8_t*)0x7fff001fee71 = 0xd5;
    *(uint64_t*)0x7fff001fee70 = 0x14041d5df;
```
