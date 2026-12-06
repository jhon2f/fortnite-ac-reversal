# Devirtualized pseudocode — chain bdll_1803bdf38

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bdf38` |
| seed | `0x72c009eccc8b1d00` |
| insns_emulated | `1435` |
| expected_insns | `703` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803d6f02)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d6f02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1250 |
| raw mem_writes | 1902 |
| stmts after lifting | 3152 |
| constant-only writes before fold | 1582 |
| constant-only writes after fold  | 1582 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1143 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x1803d6ef5
   rdx = 0xe55d9f48ad8b778d
   r12 = 0x7fff001fee40
   r13 = 0xeac03007
   rsp = 0x7fff001fee38
   rip = 0x1803d6f02
```

## CSE common sub-expressions

```
    t1 = (v3099 ^ v3097)
    t2 = (v3101 * v3097)
    t3 = (v3112 >> 0x3c)
    t4 = (v3121 >> 0x20)
    t5 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
    t6 = (v3130 ^ v3108)
    t7 = (v3145 * v3097)
    t8 = (v3160 ^ v3158)
    t9 = (v3162 * v3158)
   t10 = (v3173 >> 0x3c)
   t11 = (v3182 >> 0x20)
   t12 = (v3184 >> (zext<64>(extract<7:0>(v3175)) & 0x3f))
   t13 = (v3191 ^ v3169)
   t14 = (v3207 ^ v3205)
   t15 = (v3209 * v3205)
   t16 = (v3220 >> 0x3c)
   t17 = (v3229 >> 0x20)
   t18 = (v3231 >> (zext<64>(extract<7:0>(v3222)) & 0x3f))
   t19 = (v3198 * v3158)
   t20 = (v3238 ^ v3216)
   t21 = (v3249 * v3205)
   t22 = (v3256 ^ v3245)
   t23 = (v3269 ^ v3267)
   t24 = (v3271 * v3267)
   t25 = (v3282 >> 0x3c)
   t26 = (v3291 >> 0x20)
   t27 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t28 = (v3307 ^ v3260)
   t29 = (v3300 ^ v3278)
   t30 = (v3316 * v3267)
   t31 = (v3323 ^ v3245)
   t32 = (v3334 ^ v3327)
   t33 = (v3156 ^ v3245)
   t34 = (v3361 + v3343)
   t35 = (v3336 | v3309)
   t36 = concat(0x0, ((v3383 == 1) ? 0x1 : 0x0))
   t37 = (v3083 ^ v3387)
   t38 = (v3389 * v3387)
   t39 = (v3400 >> 0x3c)
   t40 = (v3409 >> 0x20)
   t41 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t42 = (v3418 ^ v3396)
   t43 = (v3425 * v3387)
   t44 = (v3432 ^ v3245)
   t45 = concat(0x0, ((v3458 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3532)
   t47 = zext<?>(v3637)
   t48 = (v3363 * v3638)
   t49 = (v3853 - v3827)
   t50 = (v3863 + v3827)
   t51 = (v4084 - v4076)
   t52 = (v4134 + v4086)
   t53 = (v4148 - v4076)
   t54 = (v4505 - v4076)
   t55 = (v4536 + v4528)
   t56 = (v4076 + v3519)
   t57 = (v4562 + v4585)
   t58 = (v4614 - v4616)
   t59 = (v4628 | v3638)
   t60 = (v4618 * v4646)
   t61 = (v4653 + v4616)
   t62 = (v5022 - v5036)
   t63 = (v5038 + v5029)
   t64 = (v5068 - v5070)
   t65 = (v5072 * v4646)
   t66 = (v5084 + v5070)
   t67 = (v5107 - v5084)
   t68 = (v5125 + v5117)
   t69 = (v5160 * v5168)
   t70 = (v5184 - v5174)
   t71 = (v5199 + v5191)
   t72 = (v5215 - v5174)
   t73 = (v5174 + v5209)
   t74 = (v5222 - v5209)
   t75 = (v5246 + v5238)
   t76 = zext<?>(v5323)
   t77 = zext<?>(v5333)
   t78 = zext<?>(v5341)
   t79 = zext<?>(v5348)
   t80 = zext<?>(v5356)
   t81 = zext<?>(v5364)
   t82 = zext<?>(v5371)
   t83 = zext<?>(v5379)
   t84 = zext<?>(v5384)
   t85 = zext<?>(v5395)
   t86 = zext<?>(v5406)
   t87 = zext<?>(v5414)
   t88 = zext<?>(v5423)
   t89 = zext<?>(v5428)
   t90 = zext<?>(v5437)
   t91 = zext<?>(v5445)
   t92 = zext<?>(v5454)
   t93 = zext<?>(v5462)
   t94 = zext<?>(v5467)
   t95 = zext<?>(v5475)
   t96 = zext<?>(v5484)
   t97 = zext<?>(v5495)
   t98 = zext<?>(v5503)
   t99 = zext<?>(v5511)
  t100 = zext<?>(v5519)
  t101 = concat(0x0, (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5553)
  t103 = zext<?>(v5564)
  t104 = zext<?>(v5572)
  t105 = zext<?>(v5582)
  t106 = zext<?>(v5593)
  t107 = zext<?>(v5604)
  t108 = zext<?>(v5612)
  t109 = zext<?>(v5622)
  t110 = concat(0x0, ((v5639 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, (((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5666)
  t113 = zext<?>(v5669)
  t114 = zext<?>(v5678)
  t115 = zext<?>(v5683)
  t116 = zext<?>(v5692)
  t117 = (v5701 << 0x1f)
  t118 = (v5605 | v5703)
  t119 = concat(extract<63:8>(v5703), ((v5722 == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v5670), ((v5731 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v5639 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((((v5639 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)) | ((v5722 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v5670), (((~(v5751) & ~(v5755)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5759)
  t125 = concat(extract<63:8>(v5679), ((v5766 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, ((((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, (((((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) | (((~(v5751) & ~(v5755)) == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, (((((v5639 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)) | ((v5722 == 1) ? 0x1 : 0x0)) - (((((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) | (((~(v5751) & ~(v5755)) == 1) ? 0x1 : 0x0))))
  t129 = (v5792 & v5710)
  t130 = zext<?>(v5810)
  t131 = (v5811 << 0x3e)
  t132 = (v5820 + v5813)
  t133 = (v5840 - v5836)
  t134 = concat(extract<63:8>(v5060), 0x1)
  t135 = concat(extract<63:8>(v5060), 0x0)
  t136 = (v6116 + v3343)
  t137 = (v6143 * v6151)
  t138 = (v6157 * v6151)
  t139 = (v6159 + v6163)
  t140 = (v6159 - v6167)
  t141 = (v6179 + v6171)
  t142 = (v6201 + v6193)
  t143 = (v6215 + v6163)
  t144 = (v6153 + v6057)
  t145 = (v6235 + v6167)
  t146 = (v6267 + v5936)
  t147 = (v6283 + v6275)
  t148 = (v7150 * v7135)
  t149 = (v7158 & v7156)
  t150 = (0x48 + v7152)
  t151 = (v7169 >> 0x22)
  t152 = (v7167 & v7156)
  t153 = zext<?>(v7204)
  t154 = zext<?>(v7207)
  t155 = (v7208 << 0x22)
  t156 = (v7216 | v7189)
  t157 = (v7230 - v7223)
  t158 = -(v7253)
  t159 = (v7255 & v7156)
  t160 = (v7152 - v7148)
  t161 = (v7148 >> 0x22)
  t162 = (v7270 & v7156)
  t163 = zext<?>(v7300)
  t164 = zext<?>(v7317)
  t165 = zext<?>(v7326)
  t166 = (v7327 << 0x22)
  t167 = (v7335 | v7285)
  t168 = (v7351 ^ v7349)
  t169 = (v7353 * v7349)
  t170 = (v7364 >> 0x3c)
  t171 = (v7373 >> 0x20)
  t172 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t173 = (v7382 ^ v7360)
  t174 = (v7389 * v7349)
  t175 = (v7402 ^ v7400)
  t176 = (v7404 * v7400)
  t177 = (v7415 >> 0x3c)
  t178 = (v7424 >> 0x20)
  t179 = (v7426 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
  t180 = (v7433 ^ v7411)
  t181 = (v7440 * v7400)
  t182 = (v7396 ^ v7447)
  t183 = (v7458 ^ v7451)
  t184 = (v7469 ^ v7467)
  t185 = (v7471 * v7467)
  t186 = (v7482 >> 0x3c)
  t187 = (v7491 >> 0x20)
  t188 = (v7493 >> (zext<64>(extract<7:0>(v7484)) & 0x3f))
  t189 = (v7500 ^ v7478)
  t190 = (v7507 * v7467)
  t191 = (v7514 ^ v7447)
  t192 = (v7525 ^ v7518)
  t193 = (v7527 | v7460)
  t194 = concat(0x0, ((v7546 == 1) ? 0x1 : 0x0))
  t195 = (v7552 ^ v7550)
  t196 = (v7554 * v7550)
  t197 = (v7565 >> 0x3c)
  t198 = (v7574 >> 0x20)
  t199 = (v7576 >> (zext<64>(extract<7:0>(v7567)) & 0x3f))
  t200 = (v7583 ^ v7561)
  t201 = (v7592 * v7550)
  t202 = (v7599 ^ v7447)
  t203 = concat(0x0, ((v7618 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7624)
  t205 = (v7251 * v7625)
  t206 = (v7342 ^ v7679)
  t207 = (v7681 * v7679)
  t208 = (v7692 >> 0x3c)
  t209 = (v7701 >> 0x20)
  t210 = (v7703 >> (zext<64>(extract<7:0>(v7694)) & 0x3f))
  t211 = (v7712 ^ v7688)
  t212 = (v7730 ^ v7728)
  t213 = (v7732 * v7728)
  t214 = (v7743 >> 0x3c)
  t215 = (v7752 >> 0x20)
  t216 = (v7754 >> (zext<64>(extract<7:0>(v7745)) & 0x3f))
  t217 = (v7726 * v7679)
  t218 = (v7768 ^ v7447)
  t219 = (v7761 ^ v7739)
  t220 = (v7790 * v7728)
  t221 = (v7803 ^ v7801)
  t222 = (v7805 * v7801)
  t223 = (v7816 >> 0x3c)
  t224 = (v7825 >> 0x20)
  t225 = (v7827 >> (zext<64>(extract<7:0>(v7818)) & 0x3f))
  t226 = (v7834 ^ v7812)
  t227 = (v7841 * v7801)
  t228 = (v7797 ^ v7848)
  t229 = (v7861 ^ v7859)
  t230 = (v7863 * v7859)
  t231 = (v7874 >> 0x3c)
  t232 = (v7883 >> 0x20)
  t233 = (v7885 >> (zext<64>(extract<7:0>(v7876)) & 0x3f))
  t234 = (v7899 ^ v7852)
  t235 = (v7892 ^ v7870)
  t236 = (v7908 * v7859)
  t237 = (v7915 ^ v7848)
  t238 = (v7926 ^ v7919)
  t239 = (v7928 | v7901)
  t240 = (v7944 ^ v7942)
  t241 = (v7957 * v7942)
  t242 = (v7968 >> 0x3c)
  t243 = (v7977 >> 0x20)
  t244 = (v7979 >> (zext<64>(extract<7:0>(v7970)) & 0x3f))
  t245 = (v7986 ^ v7964)
  t246 = (v7993 * v7942)
  t247 = (v8000 ^ v7848)
  t248 = (v8011 ^ v8004)
  t249 = (v8020 - v7223)
  t250 = (v8022 - v7632)
  t251 = (v8040 * v8038)
  t252 = (v8042 + v6325)
  t253 = (v8080 + v7772)
  t254 = (v8082 * v7647)
  t255 = (v8114 - v8090)
  t256 = (v8013 | v7935)
  t257 = concat(0x0, ((v8140 == 1) ? 0x1 : 0x0))
  t258 = (v7710 ^ v8144)
  t259 = (v8146 * v8144)
  t260 = (v8157 >> 0x3c)
  t261 = (v8166 >> 0x20)
  t262 = (v8168 >> (zext<64>(extract<7:0>(v8159)) & 0x3f))
  t263 = zext<?>(v8184)
  t264 = (v8175 ^ v8153)
  t265 = (v8203 * v8144)
  t266 = (v8210 ^ v7848)
  t267 = (v8124 + v8090)
  t268 = (v8214 - v8221)
  t269 = (v8237 + v8229)
  t270 = (v8239 * v8185)
  t271 = (v8247 + v8221)
  t272 = (v8289 ^ v8287)
  t273 = (v8293 * v8287)
  t274 = (v8304 >> 0x3c)
  t275 = (v8313 >> 0x20)
  t276 = (v8315 >> (zext<64>(extract<7:0>(v8306)) & 0x3f))
  t277 = (v8322 ^ v8300)
  t278 = (v8336 ^ v8338)
  t279 = (v8340 * v8338)
  t280 = (v8351 >> 0x3c)
  t281 = (v8360 >> 0x20)
  t282 = (v8362 >> (zext<64>(extract<7:0>(v8353)) & 0x3f))
  t283 = (v8329 * v8287)
  t284 = (v8369 ^ v8347)
  t285 = (v8380 * v8338)
  t286 = (v8376 ^ v8387)
  t287 = (v8398 ^ v8400)
  t288 = (v8402 * v8400)
  t289 = (v8413 >> 0x3c)
  t290 = (v8422 >> 0x20)
  t291 = (v8424 >> (zext<64>(extract<7:0>(v8415)) & 0x3f))
  t292 = (v8438 ^ v8391)
  t293 = (v8431 ^ v8409)
  t294 = (v8460 * v8400)
  t295 = (v8467 ^ v8387)
  t296 = (v8478 ^ v8471)
  t297 = (v8511 - v8277)
  t298 = (v8538 | v8480)
  t299 = concat(0x8ce9d7c643d679, ((v8545 == 1) ? 0x1 : 0x0))
  t300 = (v8560 ^ v8562)
  t301 = (v8564 * v8562)
  t302 = (v8575 >> 0x3c)
  t303 = (v8584 >> 0x20)
  t304 = (v8586 >> (zext<64>(extract<7:0>(v8577)) & 0x3f))
  t305 = (v8593 ^ v8571)
  t306 = (v8600 * v8562)
  t307 = (v8607 ^ v8387)
  t308 = (v8625 ^ v8618)
  t309 = concat(0x0, ((v8639 == 1) ? 0x1 : 0x0))
  t310 = (v8656 ^ v8658)
  t311 = (v8660 * v8658)
  t312 = (v8671 >> 0x3c)
  t313 = (v8680 >> 0x20)
  t314 = (v8682 >> (zext<64>(extract<7:0>(v8673)) & 0x3f))
  t315 = (v8689 ^ v8667)
  t316 = (v8716 * v8658)
  t317 = (v8723 ^ v8387)
  t318 = (v8745 - v8277)
  t319 = (v8776 + v8755)
  t320 = (v8821 ^ v8819)
  t321 = (v8823 * v8819)
  t322 = (v8834 >> 0x3c)
  t323 = (v8843 >> 0x20)
  t324 = (v8845 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t325 = (v8852 ^ v8830)
  t326 = (v8859 * v8819)
  t327 = (v8872 ^ v8870)
  t328 = (v8874 * v8870)
  t329 = (v8885 >> 0x3c)
  t330 = (v8894 >> 0x20)
  t331 = (v8896 >> (zext<64>(extract<7:0>(v8887)) & 0x3f))
  t332 = (v8903 ^ v8881)
  t333 = (v8910 * v8870)
  t334 = (v8917 ^ v8866)
  t335 = (v8930 ^ v8928)
  t336 = (v8932 * v8928)
  t337 = (v8943 >> 0x3c)
  t338 = (v8952 >> 0x20)
  t339 = (v8954 >> (zext<64>(extract<7:0>(v8945)) & 0x3f))
  t340 = (v8968 ^ v8921)
  t341 = (v8961 ^ v8939)
  t342 = (v8977 * v8928)
  t343 = (v8984 ^ v8866)
  t344 = (v8995 ^ v8988)
  t345 = (v9023 - v9015)
  t346 = (v8997 | v8970)
  t347 = concat(0x43d679, ((v9055 == 1) ? 0x1 : 0x0))
  t348 = (v9061 ^ v9059)
  t349 = (v9063 * v9059)
  t350 = (v9074 >> 0x3c)
  t351 = (v9083 >> 0x20)
  t352 = (v9085 >> (zext<64>(extract<7:0>(v9076)) & 0x3f))
  t353 = (v9099 + v9101)
  t354 = (v9092 ^ v9070)
  t355 = (v9224 * v9059)
  t356 = (v9231 ^ v8866)
  t357 = concat(0x0, ((v9264 == 1) ? 0x1 : 0x0))
  t358 = (v8817 ^ v9277)
  t359 = (v9279 * v9277)
  t360 = (v9290 >> 0x3c)
  t361 = (v9299 >> 0x20)
  t362 = (v9301 >> (zext<64>(extract<7:0>(v9292)) & 0x3f))
  t363 = (v9308 ^ v9286)
  t364 = (v9315 * v9277)
  t365 = (v9322 ^ v8866)
  t366 = (v9326 - v8277)
  t367 = (v9365 + v9357)
  t368 = (v9015 + v9113)
  t369 = (v9391 + v9383)
  t370 = (v9426 | v8480)
  t371 = zext<?>(v9435)
  t372 = (v9438 - v9436)
  t373 = concat(extract<63:8>(v9383), 0x1)
  t374 = (v9428 | v8440)
  t375 = concat(extract<63:8>(v9474), ((v9479 == 0) ? 0x1 : 0x0))
  t376 = concat(extract<63:8>(v9474), (((v9479 == 0) ? 0x1 : 0x0) | 0x1))
  t377 = concat(extract<63:8>(v9474), ((((v9479 == 0) ? 0x1 : 0x0) | 0x1) & 0xef))
  t378 = zext<?>(v9498)
  t379 = (v9501 * v9440)
  t380 = (v9508 + v9436)
  t381 = (v9556 - v9558)
  t382 = (v9581 * v9560)
  t383 = (v9589 - v9558)
  t384 = (v9596 - v9583)
  t385 = (v9612 + v9604)
  t386 = (v9622 * v9579)
  t387 = (v9624 + v9628)
  t388 = (v9624 - v9634)
  t389 = (v9657 + v9649)
  t390 = (v9659 * v9667)
  t391 = (v9667 | v9632)
  t392 = (v9614 * v9673)
  t393 = (v9673 | v9579)
  t394 = (v9722 * v9579)
  t395 = (v9579 | v9698)
  t396 = (v9728 * v8046)
  t397 = (v9735 + v7152)
  t398 = (v9711 + v9583)
  t399 = (v9724 + v9766)
  t400 = (v9766 - v7772)
  t401 = (v9784 + v9776)
  t402 = (v9776 + v8727)
  t403 = (v9798 - v9794)
  t404 = (v9814 + v9806)
  t405 = (v9649 - v9669)
  t406 = (v9836 + v9828)
  t407 = (v9628 + v9852)
  t408 = (v9881 + v9758)
  t409 = (v9891 - v9758)
  t410 = -(v9758)
  t411 = (v9963 ^ v8817)
  t412 = (v9980 - v9978)
  t413 = (v9715 * v9982)
  t414 = (v9971 - v9978)
  t415 = (v9994 - v9990)
  t416 = (v9982 - v9990)
  t417 = (v9978 + v9990)
  t418 = (v10063 - v9978)
  t419 = (v10098 * v7135)
  t420 = (v10105 * v9691)
  t421 = (v10109 + v7152)
  t422 = (v10132 + v9113)
  t423 = (v10134 + v9794)
  t424 = (v10150 + v10142)
  t425 = (v10187 + v10179)
  t426 = (v9768 + v9634)
  t427 = (v10201 + v9669)
  t428 = (v10241 + v10233)
  t429 = (v10243 + v9405)
  t430 = extract<63:56>(v2059)
  t431 = extract<55:48>(v2059)
  t432 = extract<47:40>(v2059)
  t433 = extract<39:32>(v2059)
  t434 = extract<31:24>(v2059)
  t435 = extract<23:16>(v2059)
  t436 = extract<15:8>(v2059)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2048)
  t452 = extract<55:48>(v2048)
  t453 = extract<47:40>(v2048)
  t454 = extract<39:32>(v2048)
  t455 = extract<31:24>(v2048)
  t456 = extract<23:16>(v2048)
  t457 = extract<15:8>(v2048)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2051)
  t480 = extract<55:48>(v2051)
  t481 = extract<47:40>(v2051)
  t482 = extract<39:32>(v2051)
  t483 = extract<31:24>(v2051)
  t484 = extract<23:16>(v2051)
  t485 = extract<15:8>(v2051)
  t486 = extract<63:56>(v2247)
  t487 = extract<55:48>(v2247)
  t488 = extract<47:40>(v2247)
  t489 = extract<39:32>(v2247)
  t490 = extract<31:24>(v2247)
  t491 = extract<23:16>(v2247)
  t492 = extract<15:8>(v2247)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2057)
  t508 = extract<55:48>(v2057)
  t509 = extract<47:40>(v2057)
  t510 = extract<39:32>(v2057)
  t511 = extract<31:24>(v2057)
  t512 = extract<23:16>(v2057)
  t513 = extract<15:8>(v2057)
  t514 = extract<63:56>(v3343)
  t515 = extract<55:48>(v3343)
  t516 = extract<47:40>(v3343)
  t517 = extract<39:32>(v3343)
  t518 = extract<31:24>(v3343)
  t519 = extract<23:16>(v3343)
  t520 = extract<15:8>(v3343)
  t521 = (v3436 - v3443)
  t522 = extract<31:0>(v2059)
  t523 = extract<7:0>(v2059)
  t524 = extract<63:56>(v3542)
  t525 = extract<55:48>(v3542)
  t526 = extract<47:40>(v3542)
  t527 = extract<39:32>(v3542)
  t528 = extract<31:24>(v3542)
  t529 = extract<23:16>(v3542)
  t530 = extract<15:8>(v3542)
  t531 = extract<63:56>(v3568)
  t532 = extract<55:48>(v3568)
  t533 = extract<47:40>(v3568)
  t534 = extract<39:32>(v3568)
  t535 = extract<31:24>(v3568)
  t536 = extract<23:16>(v3568)
  t537 = extract<15:8>(v3568)
  t538 = extract<63:56>(v3581)
  t539 = extract<55:48>(v3581)
  t540 = extract<47:40>(v3581)
  t541 = extract<39:32>(v3581)
  t542 = extract<31:24>(v3581)
  t543 = extract<23:16>(v3581)
  t544 = extract<15:8>(v3581)
  t545 = extract<63:56>(v3594)
  t546 = extract<55:48>(v3594)
  t547 = extract<47:40>(v3594)
  t548 = extract<39:32>(v3594)
  t549 = extract<31:24>(v3594)
  t550 = extract<23:16>(v3594)
  t551 = extract<15:8>(v3594)
  t552 = (extract<31:0>(v3462) & extract<31:0>(v3385))
  t553 = extract<63:56>(v3638)
  t554 = extract<55:48>(v3638)
  t555 = extract<47:40>(v3638)
  t556 = extract<39:32>(v3638)
  t557 = extract<31:24>(v3637)
  t558 = extract<23:16>(v3637)
  t559 = extract<15:8>(v3637)
  t560 = extract<63:56>(v4595)
  t561 = extract<55:48>(v4595)
  t562 = extract<47:40>(v4595)
  t563 = extract<39:32>(v4595)
  t564 = extract<31:24>(v4595)
  t565 = extract<23:16>(v4595)
  t566 = extract<15:8>(v4595)
  t567 = extract<63:56>(v4657)
  t568 = extract<55:48>(v4657)
  t569 = extract<47:40>(v4657)
  t570 = extract<39:32>(v4657)
  t571 = extract<31:24>(v4657)
  t572 = extract<23:16>(v4657)
  t573 = extract<15:8>(v4657)
  t574 = extract<63:56>(v5139)
  t575 = extract<55:48>(v5139)
  t576 = extract<47:40>(v5139)
  t577 = extract<39:32>(v5139)
  t578 = extract<31:24>(v5139)
  t579 = extract<23:16>(v5139)
  t580 = extract<15:8>(v5139)
  t581 = (v3532 & 0x3fff8000)
  t582 = (v3532 & 0x7fff)
  t583 = (v5333 * 0x4a06)
  t584 = (v5341 << 0xf)
  t585 = (v5323 >> 0xf)
  t586 = (v5356 * 0x7757)
  t587 = (v5364 << 0xf)
  t588 = (v5333 * 0x7757)
  t589 = (v5371 + v5379)
  t590 = (v5384 + v5348)
  t591 = (v5333 << 0xf)
  t592 = (v5406 - v5333)
  t593 = (v5356 * 0x4a06)
  t594 = (v5423 + v5414)
  t595 = (v5364 >> 0xf)
  t596 = (v5437 + v5428)
  t597 = (v3532 >> 0x1e)
  t598 = (v5454 * 0x7757)
  t599 = (v5341 >> 0xf)
  t600 = (v5467 + v5462)
  t601 = (v5475 + v5445)
  t602 = (v5384 & 0x3fffffff)
  t603 = (0x3fffffff & v5395)
  t604 = (v5395 & 0x39863005)
  t605 = (v5511 + v5511)
  t606 = (v5379 - v5495)
  t607 = (v5503 - v5495)
  t608 = ((extract<31:0>(v5543) + v5484) + zext<?>(v5547))
  t609 = (v5553 << 0x1e)
  t610 = (v5564 | v5503)
  t611 = (v5572 + 0x79863005)
  t612 = (v5582 - v5519)
  t613 = (v5593 & 0x7fffffff)
  t614 = (v5582 & 0x7fffffff)
  t615 = (v5553 & 0x3)
  t616 = (v5612 - 0x79863005)
  t617 = (v5604 - v5612)
  t618 = extract<31:0>(v5645)
  t619 = (v5666 + zext<?>(v5664))
  t620 = extract<31:0>((0x1 + v5670))
  t621 = (v5678 - v5622)
  t622 = (v5683 - extract<31:0>(v5662))
  t623 = (v5692 - v5678)
  t624 = (v5622 + extract<31:0>(v5662))
  t625 = (((((v5639 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)) | ((v5722 == 1) ? 0x1 : 0x0)) - (((((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) | (((~(v5751) & ~(v5755)) == 1) ? 0x1 : 0x0)))
  t626 = zext<?>(v5809)
  t627 = extract<63:56>(v5936)
  t628 = extract<55:48>(v5936)
  t629 = extract<47:40>(v5936)
  t630 = extract<39:32>(v5936)
  t631 = extract<31:24>(v5936)
  t632 = extract<23:16>(v5936)
  t633 = extract<15:8>(v5936)
  t634 = extract<63:56>(v5060)
  t635 = extract<55:48>(v5060)
  t636 = extract<47:40>(v5060)
  t637 = extract<39:32>(v5060)
  t638 = extract<31:24>(v5060)
  t639 = extract<23:16>(v5060)
  t640 = extract<15:8>(v5060)
  t641 = extract<63:56>(v5962)
  t642 = extract<55:48>(v5962)
  t643 = extract<47:40>(v5962)
  t644 = extract<39:32>(v5962)
  t645 = extract<31:24>(v5962)
  t646 = extract<23:16>(v5962)
  t647 = extract<15:8>(v5962)
  t648 = extract<63:56>(v5260)
  t649 = extract<55:48>(v5260)
  t650 = extract<47:40>(v5260)
  t651 = extract<39:32>(v5260)
  t652 = extract<31:24>(v5260)
  t653 = extract<23:16>(v5260)
  t654 = extract<15:8>(v5260)
  t655 = extract<63:56>(v5870)
  t656 = extract<55:48>(v5870)
  t657 = extract<47:40>(v5870)
  t658 = extract<39:32>(v5870)
  t659 = extract<31:24>(v5870)
  t660 = extract<23:16>(v5870)
  t661 = extract<15:8>(v5870)
  t662 = extract<63:56>(v6124)
  t663 = extract<55:48>(v6124)
  t664 = extract<47:40>(v6124)
  t665 = extract<39:32>(v6124)
  t666 = extract<31:24>(v6124)
  t667 = extract<23:16>(v6124)
  t668 = extract<15:8>(v6124)
  t669 = extract<63:56>(v6319)
  t670 = extract<55:48>(v6319)
  t671 = extract<47:40>(v6319)
  t672 = extract<39:32>(v6319)
  t673 = extract<31:24>(v6319)
  t674 = extract<23:16>(v6319)
  t675 = extract<15:8>(v6319)
  t676 = extract<63:56>(v6373)
  t677 = extract<55:48>(v6373)
  t678 = extract<47:40>(v6373)
  t679 = extract<39:32>(v6373)
  t680 = extract<31:24>(v6373)
  t681 = extract<23:16>(v6373)
  t682 = extract<15:8>(v6373)
  t683 = extract<63:56>(v6325)
  t684 = extract<55:48>(v6325)
  t685 = extract<47:40>(v6325)
  t686 = extract<39:32>(v6325)
  t687 = extract<31:24>(v6325)
  t688 = extract<23:16>(v6325)
  t689 = extract<15:8>(v6325)
  t690 = extract<63:56>(v6451)
  t691 = extract<55:48>(v6451)
  t692 = extract<47:40>(v6451)
  t693 = extract<39:32>(v6451)
  t694 = extract<31:24>(v6451)
  t695 = extract<23:16>(v6451)
  t696 = extract<15:8>(v6451)
  t697 = extract<63:56>(v6353)
  t698 = extract<55:48>(v6353)
  t699 = extract<47:40>(v6353)
  t700 = extract<39:32>(v6353)
  t701 = extract<31:24>(v6353)
  t702 = extract<23:16>(v6353)
  t703 = extract<15:8>(v6353)
  t704 = extract<63:56>(v6335)
  t705 = extract<55:48>(v6335)
  t706 = extract<47:40>(v6335)
  t707 = extract<39:32>(v6335)
  t708 = extract<31:24>(v6335)
  t709 = extract<23:16>(v6335)
  t710 = extract<15:8>(v6335)
  t711 = extract<63:56>(v6341)
  t712 = extract<55:48>(v6341)
  t713 = extract<47:40>(v6341)
  t714 = extract<39:32>(v6341)
  t715 = extract<31:24>(v6341)
  t716 = extract<23:16>(v6341)
  t717 = extract<15:8>(v6341)
  t718 = extract<63:56>(v6345)
  t719 = extract<55:48>(v6345)
  t720 = extract<47:40>(v6345)
  t721 = extract<39:32>(v6345)
  t722 = extract<31:24>(v6345)
  t723 = extract<23:16>(v6345)
  t724 = extract<15:8>(v6345)
  t725 = extract<63:56>(v6578)
  t726 = extract<55:48>(v6578)
  t727 = extract<47:40>(v6578)
  t728 = extract<39:32>(v6578)
  t729 = extract<31:24>(v6578)
  t730 = extract<23:16>(v6578)
  t731 = extract<15:8>(v6578)
  t732 = extract<63:56>(v6347)
  t733 = extract<55:48>(v6347)
  t734 = extract<47:40>(v6347)
  t735 = extract<39:32>(v6347)
  t736 = extract<31:24>(v6347)
  t737 = extract<23:16>(v6347)
  t738 = extract<15:8>(v6347)
  t739 = extract<63:56>(v6575)
  t740 = extract<55:48>(v6575)
  t741 = extract<47:40>(v6575)
  t742 = extract<39:32>(v6575)
  t743 = extract<31:24>(v6575)
  t744 = extract<23:16>(v6575)
  t745 = extract<15:8>(v6575)
  t746 = extract<63:56>(v6361)
  t747 = extract<55:48>(v6361)
  t748 = extract<47:40>(v6361)
  t749 = extract<39:32>(v6361)
  t750 = extract<31:24>(v6361)
  t751 = extract<23:16>(v6361)
  t752 = extract<15:8>(v6361)
  t753 = extract<63:56>(v6365)
  t754 = extract<55:48>(v6365)
  t755 = extract<47:40>(v6365)
  t756 = extract<39:32>(v6365)
  t757 = extract<31:24>(v6365)
  t758 = extract<23:16>(v6365)
  t759 = extract<15:8>(v6365)
  t760 = extract<63:56>(v6739)
  t761 = extract<55:48>(v6739)
  t762 = extract<47:40>(v6739)
  t763 = extract<39:32>(v6739)
  t764 = extract<31:24>(v6739)
  t765 = extract<23:16>(v6739)
  t766 = extract<15:8>(v6739)
  t767 = extract<63:56>(v6375)
  t768 = extract<55:48>(v6375)
  t769 = extract<47:40>(v6375)
  t770 = extract<39:32>(v6375)
  t771 = extract<31:24>(v6375)
  t772 = extract<23:16>(v6375)
  t773 = extract<15:8>(v6375)
  t774 = extract<63:56>(v7135)
  t775 = extract<55:48>(v7135)
  t776 = extract<47:40>(v7135)
  t777 = extract<39:32>(v7135)
  t778 = extract<31:24>(v7135)
  t779 = extract<23:16>(v7135)
  t780 = extract<15:8>(v7135)
  t781 = extract<63:56>(v7152)
  t782 = extract<55:48>(v7152)
  t783 = extract<47:40>(v7152)
  t784 = extract<39:32>(v7152)
  t785 = extract<31:24>(v7152)
  t786 = extract<23:16>(v7152)
  t787 = extract<15:8>(v7152)
  t788 = (v7189 - 0x48)
  t789 = extract<31:0>(v7182)
  t790 = (v7204 + zext<?>(v7198))
  t791 = extract<63:56>(v7223)
  t792 = extract<55:48>(v7223)
  t793 = extract<47:40>(v7223)
  t794 = extract<39:32>(v7223)
  t795 = extract<31:24>(v7223)
  t796 = extract<23:16>(v7223)
  t797 = extract<15:8>(v7223)
  t798 = (v7285 - v7160)
  t799 = (extract<31:0>(v7182) + zext<?>(v7294))
  t800 = (v7263 - 0x1)
  t801 = ((v7300 + 0xffffffff) + zext<?>(v7311))
  t802 = (v7317 - extract<31:0>(v7278))
  t803 = (v7603 - v7610)
  t804 = (extract<31:0>(v7622) & extract<31:0>(v7548))
  t805 = extract<63:56>(v7632)
  t806 = extract<55:48>(v7632)
  t807 = extract<47:40>(v7632)
  t808 = extract<39:32>(v7632)
  t809 = extract<31:24>(v7632)
  t810 = extract<23:16>(v7632)
  t811 = extract<15:8>(v7632)
  t812 = extract<63:56>(v7625)
  t813 = extract<55:48>(v7625)
  t814 = extract<47:40>(v7625)
  t815 = extract<39:32>(v7625)
  t816 = extract<31:24>(v7624)
  t817 = extract<23:16>(v7624)
  t818 = extract<15:8>(v7624)
  t819 = extract<63:56>(v7772)
  t820 = extract<55:48>(v7772)
  t821 = extract<47:40>(v7772)
  t822 = extract<39:32>(v7772)
  t823 = extract<31:24>(v7772)
  t824 = extract<23:16>(v7772)
  t825 = extract<15:8>(v7772)
  t826 = extract<63:56>(v7710)
  t827 = extract<55:48>(v7710)
  t828 = extract<47:40>(v7710)
  t829 = extract<39:32>(v7710)
  t830 = extract<31:24>(v7710)
  t831 = extract<23:16>(v7710)
  t832 = extract<15:8>(v7710)
  t833 = extract<63:56>(v8046)
  t834 = extract<55:48>(v8046)
  t835 = extract<47:40>(v8046)
  t836 = extract<39:32>(v8046)
  t837 = extract<31:24>(v8046)
  t838 = extract<23:16>(v8046)
  t839 = extract<15:8>(v8046)
  t840 = extract<63:56>(v8065)
  t841 = extract<55:48>(v8065)
  t842 = extract<47:40>(v8065)
  t843 = extract<39:32>(v8065)
  t844 = extract<31:24>(v8065)
  t845 = extract<23:16>(v8065)
  t846 = extract<15:8>(v8065)
  t847 = (extract<31:0>(v8182) & 0x1)
  t848 = extract<63:56>(v8185)
  t849 = extract<55:48>(v8185)
  t850 = extract<47:40>(v8185)
  t851 = extract<39:32>(v8185)
  t852 = extract<31:24>(v8184)
  t853 = extract<23:16>(v8184)
  t854 = extract<15:8>(v8184)
  t855 = extract<63:56>(v8440)
  t856 = extract<55:48>(v8440)
  t857 = extract<47:40>(v8440)
  t858 = extract<39:32>(v8440)
  t859 = extract<31:24>(v8440)
  t860 = extract<23:16>(v8440)
  t861 = extract<15:8>(v8440)
  t862 = extract<63:56>(v8480)
  t863 = extract<55:48>(v8480)
  t864 = extract<47:40>(v8480)
  t865 = extract<39:32>(v8480)
  t866 = extract<31:24>(v8480)
  t867 = extract<23:16>(v8480)
  t868 = extract<15:8>(v8480)
  t869 = extract<63:56>(v8291)
  t870 = extract<55:48>(v8291)
  t871 = extract<47:40>(v8291)
  t872 = extract<39:32>(v8291)
  t873 = extract<31:24>(v8291)
  t874 = extract<23:16>(v8291)
  t875 = extract<15:8>(v8291)
  t876 = extract<63:56>(v8634)
  t877 = extract<55:48>(v8634)
  t878 = extract<47:40>(v8634)
  t879 = extract<39:32>(v8634)
  t880 = extract<31:24>(v8634)
  t881 = extract<23:16>(v8634)
  t882 = extract<15:8>(v8634)
  t883 = extract<63:56>(v8727)
  t884 = extract<55:48>(v8727)
  t885 = extract<47:40>(v8727)
  t886 = extract<39:32>(v8727)
  t887 = extract<31:24>(v8727)
  t888 = extract<23:16>(v8727)
  t889 = extract<15:8>(v8727)
  t890 = extract<63:56>(v9152)
  t891 = extract<55:48>(v9152)
  t892 = extract<47:40>(v9152)
  t893 = extract<39:32>(v9152)
  t894 = extract<31:24>(v9152)
  t895 = extract<23:16>(v9152)
  t896 = extract<15:8>(v9152)
  t897 = extract<63:56>(v9165)
  t898 = extract<55:48>(v9165)
  t899 = extract<47:40>(v9165)
  t900 = extract<39:32>(v9165)
  t901 = extract<31:24>(v9165)
  t902 = extract<23:16>(v9165)
  t903 = extract<15:8>(v9165)
  t904 = extract<63:56>(v9178)
  t905 = extract<55:48>(v9178)
  t906 = extract<47:40>(v9178)
  t907 = extract<39:32>(v9178)
  t908 = extract<31:24>(v9178)
  t909 = extract<23:16>(v9178)
  t910 = extract<15:8>(v9178)
  t911 = extract<63:56>(v8817)
  t912 = extract<55:48>(v8817)
  t913 = extract<47:40>(v8817)
  t914 = extract<39:32>(v8817)
  t915 = extract<31:24>(v8817)
  t916 = extract<23:16>(v8817)
  t917 = extract<15:8>(v8817)
  t918 = extract<7:0>(v8817)
  t919 = extract<31:0>(v8817)
  t920 = (v9242 - v9249)
  t921 = extract<63:56>(v9405)
  t922 = extract<55:48>(v9405)
  t923 = extract<47:40>(v9405)
  t924 = extract<39:32>(v9405)
  t925 = extract<31:24>(v9405)
  t926 = extract<23:16>(v9405)
  t927 = extract<15:8>(v9405)
  t928 = extract<31:0>(v8291)
  t929 = ((((v9479 == 0) ? 0x1 : 0x0) | 0x1) & 0xef)
  t930 = zext<?>(v9497)
  t931 = extract<63:56>(v9413)
  t932 = extract<55:48>(v9413)
  t933 = extract<47:40>(v9413)
  t934 = extract<39:32>(v9413)
  t935 = extract<31:24>(v9413)
  t936 = extract<23:16>(v9413)
  t937 = extract<15:8>(v9413)
  t938 = extract<63:56>(v9512)
  t939 = extract<55:48>(v9512)
  t940 = extract<47:40>(v9512)
  t941 = extract<39:32>(v9512)
  t942 = extract<31:24>(v9512)
  t943 = extract<23:16>(v9512)
  t944 = extract<15:8>(v9512)
  t945 = extract<63:56>(v9560)
  t946 = extract<55:48>(v9560)
  t947 = extract<47:40>(v9560)
  t948 = extract<39:32>(v9560)
  t949 = extract<31:24>(v9560)
  t950 = extract<23:16>(v9560)
  t951 = extract<15:8>(v9560)
  t952 = extract<63:56>(v9634)
  t953 = extract<55:48>(v9634)
  t954 = extract<47:40>(v9634)
  t955 = extract<39:32>(v9634)
  t956 = extract<31:24>(v9634)
  t957 = extract<23:16>(v9634)
  t958 = extract<15:8>(v9634)
  t959 = extract<63:56>(v9691)
  t960 = extract<55:48>(v9691)
  t961 = extract<47:40>(v9691)
  t962 = extract<39:32>(v9691)
  t963 = extract<31:24>(v9691)
  t964 = extract<23:16>(v9691)
  t965 = extract<15:8>(v9691)
  t966 = extract<63:56>(v9739)
  t967 = extract<55:48>(v9739)
  t968 = extract<47:40>(v9739)
  t969 = extract<39:32>(v9739)
  t970 = extract<31:24>(v9739)
  t971 = extract<23:16>(v9739)
  t972 = extract<15:8>(v9739)
  t973 = extract<63:56>(v9933)
  t974 = extract<55:48>(v9933)
  t975 = extract<47:40>(v9933)
  t976 = extract<39:32>(v9933)
  t977 = extract<31:24>(v9933)
  t978 = extract<23:16>(v9933)
  t979 = extract<15:8>(v9933)
  t980 = extract<63:56>(v10044)
  t981 = extract<55:48>(v10044)
  t982 = extract<47:40>(v10044)
  t983 = extract<39:32>(v10044)
  t984 = extract<31:24>(v10044)
  t985 = extract<23:16>(v10044)
  t986 = extract<15:8>(v10044)
  t987 = extract<63:56>(v10077)
  t988 = extract<55:48>(v10077)
  t989 = extract<47:40>(v10077)
  t990 = extract<39:32>(v10077)
  t991 = extract<31:24>(v10077)
  t992 = extract<23:16>(v10077)
  t993 = extract<15:8>(v10077)
  t994 = extract<63:56>(v10113)
  t995 = extract<55:48>(v10113)
  t996 = extract<47:40>(v10113)
  t997 = extract<39:32>(v10113)
  t998 = extract<31:24>(v10113)
  t999 = extract<23:16>(v10113)
  t1000 = extract<15:8>(v10113)
  t1001 = extract<63:56>(v10160)
  t1002 = extract<55:48>(v10160)
  t1003 = extract<47:40>(v10160)
  t1004 = extract<39:32>(v10160)
  t1005 = extract<31:24>(v10160)
  t1006 = extract<23:16>(v10160)
  t1007 = extract<15:8>(v10160)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18111e746: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181453b9d: mov rbp, rsp
    rbp = v2783;

    // 0x181453ba7: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181453bb3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x181453beb: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x181453c0d: imul rdx, rax
    rdx = v2884;

    // 0x181453c24: mov r15, rdi
    r15 = v2913;

    // 0x181453c3e: mov r9, r10
    r9 = v2862;

    // 0x181453c65: mov r9, r10
    r9 = v2862;

    // 0x181453c91: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x181453caa: mov r9, rdi
    r9 = v3083;

    // 0x181453cad: xor r9, rsi
    r9 = t1;

    // 0x181453cb0: imul r9, rsi
    r9 = t2;

    // 0x181453cb4: mov rcx, r9
    rcx = v3108;

    // 0x181453cb7: shr rcx, 0x3c
    rcx = t3;

    // 0x181453cbb: mov r10, r9
    r10 = v3108;

    // 0x181453cbe: shr r10, 0x20
    r10 = t4;

    // 0x181453cc2: shr r10, cl
    r10 = t5;

    // 0x181453cc5: add rdx, r8
    rdx = v3089;

    // 0x181453cc8: xor r10, r9
    r10 = t6;

    // 0x181453ccb: imul r10, rsi
    r10 = t7;

    // 0x181453ccf: mov rbx, r10
    rbx = v3152;

    // 0x181453cdc: mov r9, rdi
    r9 = v3083;

    // 0x181453cdf: xor r9, rsi
    r9 = t8;

    // 0x181453ce2: imul r9, rsi
    r9 = t9;

    // 0x181453ce6: mov rcx, r9
    rcx = v3169;

    // 0x181453ce9: shr rcx, 0x3c
    rcx = t10;

    // 0x181453ced: mov r8, r9
    r8 = v3169;

    // 0x181453cf0: shr r8, 0x20
    r8 = t11;

    // 0x181453cf4: shr r8, cl
    r8 = t12;

    // 0x181453cf7: xor r8, r9
    r8 = t13;

    // 0x181453d04: mov r11, rdi
    r11 = v3083;

    // 0x181453d07: xor r11, r10
    r11 = t14;

    // 0x181453d0a: imul r11, r10
    r11 = t15;

    // 0x181453d0e: mov rcx, r11
    rcx = v3216;

    // 0x181453d11: shr rcx, 0x3c
    rcx = t16;

    // 0x181453d15: mov r9, r11
    r9 = v3216;

    // 0x181453d18: shr r9, 0x20
    r9 = t17;

    // 0x181453d1c: shr r9, cl
    r9 = t18;

    // 0x181453d1f: imul r8, rsi
    r8 = t19;

    // 0x181453d23: xor r9, r11
    r9 = t20;

    // 0x181453d26: imul r9, r10
    r9 = t21;

    // 0x181453d2a: xor r9, r8
    r9 = t22;

    // 0x181453d37: mov r10, rdi
    r10 = v3083;

    // 0x181453d3a: xor r10, rsi
    r10 = t23;

    // 0x181453d3d: imul r10, rsi
    r10 = t24;

    // 0x181453d41: mov rcx, r10
    rcx = v3278;

    // 0x181453d44: shr rcx, 0x3c
    rcx = t25;

    // 0x181453d48: mov r11, r10
    r11 = v3278;

    // 0x181453d4b: shr r11, 0x20
    r11 = t26;

    // 0x181453d4f: shr r11, cl
    r11 = t27;

    // 0x181453d5c: xor rcx, r9
    rcx = t28;

    // 0x181453d5f: xor r11, r10
    r11 = t29;

    // 0x181453d62: imul r11, rsi
    r11 = t30;

    // 0x181453d66: xor r11, r8
    r11 = t31;

    // 0x181453d73: xor rsi, r11
    rsi = t32;

    // 0x181453d76: xor rbx, r8
    rbx = t33;

    // 0x181453d8a: add r11, rbx
    r11 = t34;

    // 0x181453d8f: or rsi, rcx
    rsi = t35;

    // 0x181453d92: sete bl
    rbx = t36;

    // 0x181453d9f: xor rdi, rsi
    rdi = t37;

    // 0x181453da2: imul rdi, rsi
    rdi = t38;

    // 0x181453da6: mov rcx, rdi
    rcx = v3396;

    // 0x181453da9: shr rcx, 0x3c
    rcx = t39;

    // 0x181453dad: mov r9, rdi
    r9 = v3396;

    // 0x181453db0: shr r9, 0x20
    r9 = t40;

    // 0x181453db4: shr r9, cl
    r9 = t41;

    // 0x181453db7: xor r9, rdi
    r9 = t42;

    // 0x181453dba: imul r9, rsi
    r9 = t43;

    // 0x181453dbe: xor r9, r8
    r9 = t44;

    // 0x181453dd0: sete sil
    rsi = t45;

    // 0x181453dd4: mov r9, rsi
    r9 = v3460;

    // 0x181453dd7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181453de9: mov rdi, rcx
    rdi = v3464;

    // 0x181453dec: mov r8, rcx
    r8 = v3464;

    // 0x181453def: xor rdi, rsi
    rdi = v3466;

    // 0x181453df6: mov rcx, rdi
    rcx = v3479;

    // 0x181453dfd: mov r15, rdi
    r15 = v3479;

    // 0x181453e0e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181453e16: mov ecx, dword ptr [r12 + 8]
    rcx = t46;

    // 0x181453e1e: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181453e27: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181453e33: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181453e3c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181453e4b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181453e80: and r9d, ebx
    r9 = t47;

    // 0x181453e98: mov rdi, r8
    rdi = v3470;

    // 0x181453e9b: xor rdi, rsi
    rdi = v3667;

    // 0x181453ea2: mov rcx, rdi
    rcx = v3678;

    // 0x181453ea9: mov rdx, rdi
    rdx = v3678;

    // 0x181453eb0: shr rdx, cl
    rdx = v3693;

    // 0x181453ec7: mov rdi, r8
    rdi = v3470;

    // 0x181453eca: mov rbx, r8
    rbx = v3470;

    // 0x181453ecd: xor rdi, rsi
    rdi = v3725;

    // 0x181453ed4: mov rcx, rdi
    rcx = v3738;

    // 0x181453edb: mov r8, rdi
    r8 = v3738;

    // 0x181453ee2: shr r8, cl
    r8 = v3753;

    // 0x181453ef2: mov rdx, rcx
    rdx = v3769;

    // 0x181453f1a: imul r11, r9
    r11 = t48;

    // 0x181453f1e: mov r9, r14
    r9 = v2818;

    // 0x181453f34: sub r10, r11
    r10 = t49;

    // 0x181453f37: imul r10, rcx
    r10 = v3855;

    // 0x181453f3b: mov rcx, rdx
    rcx = v3776;

    // 0x181453f4e: mov rdi, rbx
    rdi = v3729;

    // 0x181453f55: xor rdi, rsi
    rdi = v3878;

    // 0x181453f5c: mov rcx, rdi
    rcx = v3900;

    // 0x181453f63: mov r8, rdi
    r8 = v3900;

    // 0x181453f92: mov rdi, rcx
    rdi = v3981;

    // 0x181453fa2: mov rsi, rbx
    rsi = v3729;

    // 0x181453fa5: xor rsi, rdx
    rsi = v3987;

    // 0x181453fac: mov rcx, rsi
    rcx = v3998;

    // 0x181453fb3: mov r8, rsi
    r8 = v3998;

    // 0x181453fbf: mov rbx, rdi
    rbx = v4027;

    // 0x181453fd7: add r10, r11
    r10 = t50;

    // 0x181453fda: mov rdx, r8
    rdx = v4058;

    // 0x181453fdd: sub rdx, r10
    rdx = t51;

    // 0x181453fea: mov rdi, r13
    rdi = v3635;

    // 0x181453fed: xor rdi, rsi
    rdi = v4094;

    // 0x181453ff4: mov rcx, rdi
    rcx = v4105;

    // 0x181453ffb: mov r14, rdi
    r14 = v4105;

    // 0x18145400f: add rax, rdx
    rax = t52;

    // 0x181454020: sub r11, r10
    r11 = t53;

    // 0x181454023: sub r11, rax
    r11 = v4150;

    // 0x181454037: mov rsi, r13
    rsi = v3635;

    // 0x18145403a: xor rsi, rdx
    rsi = v4177;

    // 0x181454041: mov rcx, rsi
    rcx = v4188;

    // 0x181454048: mov rdi, rsi
    rdi = v4188;

    // 0x181454073: mov rdi, r13
    rdi = v3635;

    // 0x181454076: xor rdi, rsi
    rdi = v4244;

    // 0x18145407d: mov rcx, rdi
    rcx = v4255;

    // 0x181454084: mov r8, rdi
    r8 = v4255;

    // 0x1814540ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2913;

    // 0x1814540d1: mov rdi, r13
    rdi = v3635;

    // 0x1814540d4: xor rdi, rsi
    rdi = v4366;

    // 0x1814540db: mov rcx, rdi
    rcx = v4377;

    // 0x1814540e2: mov r8, rdi
    r8 = v4377;

    // 0x181454109: mov rbx, rsi
    rbx = v4441;

    // 0x181454116: mov rdi, r13
    rdi = v3635;

    // 0x181454119: xor rdi, rsi
    rdi = v4445;

    // 0x181454120: mov rcx, rdi
    rcx = v4456;

    // 0x181454127: mov r8, rdi
    r8 = v4456;

    // 0x18145412e: shr r8, cl
    r8 = v4471;

    // 0x181454140: sub r8, r10
    r8 = t54;

    // 0x181454143: sub r8, rax
    r8 = v4512;

    // 0x181454146: sub r8, r11
    r8 = v4520;

    // 0x181454153: add rcx, r8
    rcx = t55;

    // 0x181454156: add r10, qword ptr [rbp - 0x68]
    r10 = t56;

    // 0x18145415a: add r10, rax
    r10 = v4546;

    // 0x18145415d: add r10, r11
    r10 = v4554;

    // 0x181454175: add r10, r15
    r10 = t57;

    // 0x181454178: add r10, rcx
    r10 = v4587;

    // 0x18145417f: mov rax, qword ptr [rbp - 0x10]
    rax = v3542;

    // 0x181454183: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3594;

    // 0x181454187: sub rax, rcx
    rax = t58;

    // 0x18145418a: mov r12, qword ptr [rbp - 0x50]
    r12 = v4027;

    // 0x18145418e: or r12, qword ptr [rbp - 0x58]
    r12 = v3835;

    // 0x181454196: or r12, qword ptr [rbp - 0x30]
    r12 = t59;

    // 0x18145419a: imul rax, r12
    rax = t60;

    // 0x18145419e: add rax, rcx
    rax = t61;

    // 0x1814541bf: or rbx, qword ptr [rbp - 0x48]
    rbx = v4333;

    // 0x1814541db: mov r11, r13
    r11 = v3635;

    // 0x1814541ef: mov rdi, r13
    rdi = v3635;

    // 0x181454200: mov rcx, rax
    rcx = v4713;

    // 0x181454229: mov r8, r10
    r8 = v4854;

    // 0x181454233: mov r8, r11
    r8 = v4730;

    // 0x181454292: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4657;

    // 0x181454296: sub rbx, rcx
    rbx = t62;

    // 0x181454299: add rbx, rax
    rbx = t63;

    // 0x18145429c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4695;

    // 0x1814542a4: add rbx, rcx
    rbx = v5036;

    // 0x1814542a7: mov rax, qword ptr [rbp - 0x80]
    rax = v3568;

    // 0x1814542ab: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3607;

    // 0x1814542af: sub rax, rdi
    rax = t64;

    // 0x1814542b2: imul rax, r12
    rax = t65;

    // 0x1814542b6: mov rsi, rax
    rsi = v5080;

    // 0x1814542c3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3831;

    // 0x1814542ca: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x1814542d4: lea rax, [rsi + rdi]
    rax = t66;

    // 0x1814542d8: sub rcx, rsi
    rcx = t67;

    // 0x1814542e5: add rsi, rcx
    rsi = t68;

    // 0x1814542ec: add rsi, rax
    rsi = v5115;

    // 0x1814542f3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3581;

    // 0x1814542fa: sub rdi, r11
    rdi = v5158;

    // 0x1814542fd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3638;

    // 0x181454301: imul rdi, rsi
    rdi = t69;

    // 0x181454305: add rdi, r11
    rdi = v5170;

    // 0x181454315: sub rax, rdi
    rax = t70;

    // 0x181454322: add rcx, rax
    rcx = t71;

    // 0x181454325: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5201;

    // 0x181454337: sub rax, rdi
    rax = t72;

    // 0x18145433a: add rdi, rcx
    rdi = t73;

    // 0x18145433d: sub rax, rcx
    rax = t74;

    // 0x18145434a: add r12, rax
    r12 = t75;

    // 0x181454351: add r12, rdi
    r12 = v5230;

    // 0x181454362: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3729;

    // 0x18145436a: mov rdi, rsi
    rdi = v5168;

    // 0x181454383: add r14, rdx
    r14 = v5274;

    // 0x181454392: mov esi, dword ptr [rbp - 0x34]
    rsi = t46;

    // 0x181454395: mov ecx, esi
    rcx = t46;

    // 0x181454397: and ecx, 0x3fff8000
    rcx = t76;

    // 0x18145439d: mov eax, esi
    rax = t46;

    // 0x18145439f: and eax, 0x7fff
    rax = t77;

    // 0x1814543a4: imul r8d, eax, 0x4a06
    r8 = t78;

    // 0x1814543ab: mov edx, r8d
    rdx = t78;

    // 0x1814543ae: shl edx, 0xf
    rdx = t79;

    // 0x1814543b1: shr ecx, 0xf
    rcx = t80;

    // 0x1814543b4: imul r13d, ecx, 0x7757
    r13 = t81;

    // 0x1814543bb: mov r11d, r13d
    r11 = t81;

    // 0x1814543be: shl r11d, 0xf
    r11 = t82;

    // 0x1814543c2: imul r10d, eax, 0x7757
    r10 = t83;

    // 0x1814543c9: add r11d, r10d
    r11 = t84;

    // 0x1814543cc: mov r9d, r11d
    r9 = t84;

    // 0x1814543cf: add r11d, edx
    r11 = t85;

    // 0x1814543d2: mov edx, eax
    rdx = t77;

    // 0x1814543d4: shl edx, 0xf
    rdx = t86;

    // 0x1814543d7: sub edx, eax
    rdx = t87;

    // 0x1814543d9: imul eax, ecx, 0x4a06
    rax = t88;

    // 0x1814543df: add eax, edx
    rax = t89;

    // 0x1814543e1: shr r13d, 0xf
    r13 = t90;

    // 0x1814543e5: add r13d, eax
    r13 = t91;

    // 0x1814543e8: shr esi, 0x1e
    rsi = t92;

    // 0x1814543eb: imul eax, esi, 0x7757
    rax = t93;

    // 0x1814543f1: shr r8d, 0xf
    r8 = t94;

    // 0x1814543f5: add r8d, eax
    r8 = t95;

    // 0x1814543f8: add r8d, r13d
    r8 = t96;

    // 0x181454400: and r9d, eax
    r9 = t97;

    // 0x181454403: and eax, r11d
    rax = t98;

    // 0x181454406: and r11d, 0x39863005
    r11 = t99;

    // 0x18145440d: add r11d, r11d
    r11 = t100;

    // 0x181454416: seta r13b
    r13 = t101;

    // 0x18145441d: adc r13d, r8d
    r13 = t102;

    // 0x181454420: mov ecx, r13d
    rcx = t102;

    // 0x181454423: shl ecx, 0x1e
    rcx = t103;

    // 0x181454426: or ecx, eax
    rcx = t104;

    // 0x18145442d: add ecx, eax
    rcx = t105;

    // 0x18145442f: mov r8d, ecx
    r8 = t105;

    // 0x181454432: sub r8d, r11d
    r8 = t106;

    // 0x18145443a: and r8d, edx
    r8 = t107;

    // 0x18145443d: and ecx, edx
    rcx = t108;

    // 0x18145443f: mov r11d, r13d
    r11 = t102;

    // 0x181454442: and r11d, 3
    r11 = t109;

    // 0x18145444b: setb r9b
    r9 = t110;

    // 0x181454454: seta dl
    rdx = t111;

    // 0x18145445c: mov eax, r9d
    rax = t112;

    // 0x18145445f: adc eax, 0
    rax = t113;

    // 0x181454462: lea ecx, [rax + 1]
    rcx = t114;

    // 0x181454465: mov esi, ecx
    rsi = t114;

    // 0x181454467: sub esi, r11d
    rsi = t115;

    // 0x18145446a: sub esi, edx
    rsi = t116;

    // 0x18145446c: mov r13, rsi
    r13 = v5693;

    // 0x18145446f: shl r13, 0x1f
    r13 = t117;

    // 0x181454473: or r8, r13
    r8 = t118;

    // 0x181454478: sete r13b
    r13 = t119;

    // 0x18145447e: sete al
    rax = t120;

    // 0x181454481: and r9b, al
    r9 = t121;

    // 0x181454484: or r9b, r13b
    r9 = t122;

    // 0x181454489: seta al
    rax = t123;

    // 0x18145448c: add r11d, edx
    r11 = t124;

    // 0x18145448f: sete cl
    rcx = t125;

    // 0x181454492: and dl, cl
    rdx = t126;

    // 0x181454494: or dl, al
    rdx = t127;

    // 0x181454496: sub r9b, dl
    r9 = t128;

    // 0x1814544a3: and rax, r8
    rax = t129;

    // 0x1814544a6: add rdi, qword ptr [rbp - 0x28]
    rdi = v5300;

    // 0x1814544aa: movzx ecx, r9b
    rcx = t130;

    // 0x1814544ae: shl rcx, 0x3e
    rcx = t131;

    // 0x1814544b2: add rax, rdi
    rax = v5794;

    // 0x1814544b5: add rax, rcx
    rax = t132;

    // 0x1814544b8: imul rax, qword ptr [rbp - 0x20]
    rax = v5828;

    // 0x1814544bd: add rdi, qword ptr [rbp - 0xd8]
    rdi = v2862;

    // 0x1814544c4: add r14, rax
    r14 = v5836;

    // 0x1814544c7: sub rdi, rax
    rdi = t133;

    // 0x1814544ca: mov r11, qword ptr [rbp - 0x18]
    r11 = v4695;

    // 0x1814544d2: add rdi, r14
    rdi = v5848;

    // 0x1814544df: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3831;

    // 0x1814544e6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3620;

    // 0x1814544fd: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3963;

    // 0x18145451b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4595;

    // 0x18145451f: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x18145452d: mov r10, qword ptr [rbp - 0x10]
    r10 = v5139;

    // 0x181454543: mov r12, r8
    r12 = v5938;

    // 0x181454546: setne bl
    rbx = t134;

    // 0x181454549: or bl, sil
    rbx = t134;

    // 0x18145454c: and bl, cl
    rbx = t135;

    // 0x181454551: or rcx, r11
    rcx = v5864;

    // 0x181454565: add rax, rcx
    rax = v6030;

    // 0x18145456f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3555;

    // 0x181454576: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3519;

    // 0x181454591: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4027;

    // 0x1814545a3: add rax, rcx
    rax = v6093;

    // 0x1814545bb: add rax, qword ptr [rbp - 0xd0]
    rax = t136;

    // 0x1814545d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3638;

    // 0x1814545d5: imul r15, rcx
    r15 = t137;

    // 0x1814545e3: imul rax, rcx
    rax = t138;

    // 0x1814545f1: lea rdx, [rax + rcx]
    rdx = t139;

    // 0x1814545f5: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6165;

    // 0x1814545fa: sub rax, rdx
    rax = t140;

    // 0x181454607: add rsi, rax
    rsi = t141;

    // 0x18145460e: sub rax, rsi
    rax = v6171;

    // 0x18145461b: add rdi, rax
    rdi = t142;

    // 0x181454623: sub rax, rdi
    rax = v6193;

    // 0x181454626: add rax, rcx
    rax = t143;

    // 0x181454631: add r15, r8
    r15 = t144;

    // 0x181454634: add r15, rdx
    r15 = t145;

    // 0x181454637: add r15, rsi
    r15 = v6243;

    // 0x18145463a: add r15, rdi
    r15 = v6251;

    // 0x18145463d: add r15, rax
    r15 = v6259;

    // 0x181454640: add r15, r9
    r15 = t146;

    // 0x18145464d: add rax, r15
    rax = t147;

    // 0x181454657: pop rbp
    rbp = v2057;

    // 0x1803c0b45: mov rsp, r12
    rsp = v5997;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5060;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5962;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5260;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v2058;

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
    rax = v5870;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6038;

    // 0x180390143: pop rax
    rax = v6373;

    // 0x18039025e: pop rbx
    rbx = v6353;

    // 0x18039025f: pop rax
    rax = v6451;

    // 0x1803901b4: pop rax
    rax = v6578;

    // 0x180ec0687: mov rax, qword ptr [r12]
    rax = v7005;

    // 0x18123704d: mov rbp, rsp
    rbp = v7111;

    // 0x181237057: mov r13, r12
    r13 = v7001;

    // 0x18123705a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6575;

    // 0x181237066: mov rax, qword ptr [r12 + 0x178]
    rax = v6375;

    // 0x181237078: imul r8, rcx
    r8 = t148;

    // 0x181237086: mov rdx, r8
    rdx = v7152;

    // 0x181237089: and rdx, rcx
    rdx = t149;

    // 0x18123708c: lea rdi, [r8 + 0x48]
    rdi = t150;

    // 0x181237090: mov rsi, r8
    rsi = v7152;

    // 0x181237097: shr rsi, 0x22
    rsi = t151;

    // 0x18123709b: and rdi, rcx
    rdi = t152;

    // 0x1812370a2: mov r11d, esi
    r11 = t153;

    // 0x1812370a5: adc r11d, 0
    r11 = t154;

    // 0x1812370a9: shl r11, 0x22
    r11 = t155;

    // 0x1812370ad: or r11, rdi
    r11 = t156;

    // 0x1812370b7: sub rdi, r11
    rdi = t157;

    // 0x1812370be: mov r9, rdi
    r9 = v7232;

    // 0x1812370c1: mov rdi, rax
    rdi = v7148;

    // 0x1812370c4: neg rdi
    rdi = t158;

    // 0x1812370c7: and rdi, rcx
    rdi = t159;

    // 0x1812370ca: sub r8, rax
    r8 = t160;

    // 0x1812370cd: shr rax, 0x22
    rax = t161;

    // 0x1812370d1: and r8, rcx
    r8 = t162;

    // 0x1812370d7: adc esi, 0
    rsi = t163;

    // 0x1812370de: adc esi, -1
    rsi = t164;

    // 0x1812370e1: sub esi, eax
    rsi = t165;

    // 0x1812370e3: shl rsi, 0x22
    rsi = t166;

    // 0x1812370e7: or rsi, r8
    rsi = t167;

    // 0x1812370f4: mov rdi, rsi
    rdi = v7342;

    // 0x1812370f7: xor rdi, rdx
    rdi = t168;

    // 0x1812370fa: imul rdi, rdx
    rdi = t169;

    // 0x1812370fe: mov rcx, rdi
    rcx = v7360;

    // 0x181237101: shr rcx, 0x3c
    rcx = t170;

    // 0x181237105: mov rax, rdi
    rax = v7360;

    // 0x181237108: shr rax, 0x20
    rax = t171;

    // 0x18123710c: shr rax, cl
    rax = t172;

    // 0x18123710f: xor rax, rdi
    rax = t173;

    // 0x181237112: imul rax, rdx
    rax = t174;

    // 0x181237120: mov r8, rsi
    r8 = v7342;

    // 0x181237123: xor r8, rdx
    r8 = t175;

    // 0x181237126: imul r8, rdx
    r8 = t176;

    // 0x18123712a: mov rcx, r8
    rcx = v7411;

    // 0x18123712d: shr rcx, 0x3c
    rcx = t177;

    // 0x181237131: mov rdi, r8
    rdi = v7411;

    // 0x181237134: shr rdi, 0x20
    rdi = t178;

    // 0x181237138: shr rdi, cl
    rdi = t179;

    // 0x18123713b: xor rdi, r8
    rdi = t180;

    // 0x18123713e: imul rdi, rdx
    rdi = t181;

    // 0x181237142: xor rax, rdi
    rax = t182;

    // 0x18123714f: xor rdx, rax
    rdx = t183;

    // 0x18123715c: mov r8, rsi
    r8 = v7342;

    // 0x18123715f: xor r8, rax
    r8 = t184;

    // 0x181237162: imul r8, rax
    r8 = t185;

    // 0x181237166: mov rcx, r8
    rcx = v7478;

    // 0x181237169: shr rcx, 0x3c
    rcx = t186;

    // 0x18123716d: mov r10, r8
    r10 = v7478;

    // 0x181237170: shr r10, 0x20
    r10 = t187;

    // 0x181237174: shr r10, cl
    r10 = t188;

    // 0x181237177: xor r10, r8
    r10 = t189;

    // 0x18123717a: imul r10, rax
    r10 = t190;

    // 0x18123717e: xor r10, rdi
    r10 = t191;

    // 0x18123718b: xor rcx, r10
    rcx = t192;

    // 0x181237190: or rcx, rdx
    rcx = t193;

    // 0x181237193: sete al
    rax = t194;

    // 0x1812371a0: mov r8, rsi
    r8 = v7342;

    // 0x1812371a3: xor r8, rdx
    r8 = t195;

    // 0x1812371a6: imul r8, rdx
    r8 = t196;

    // 0x1812371aa: mov rcx, r8
    rcx = v7561;

    // 0x1812371ad: shr rcx, 0x3c
    rcx = t197;

    // 0x1812371b1: mov r10, r8
    r10 = v7561;

    // 0x1812371b4: shr r10, 0x20
    r10 = t198;

    // 0x1812371b8: shr r10, cl
    r10 = t199;

    // 0x1812371bb: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7072;

    // 0x1812371c3: xor r10, r8
    r10 = t200;

    // 0x1812371c6: imul r10, rdx
    r10 = t201;

    // 0x1812371ca: xor r10, rdi
    r10 = t202;

    // 0x1812371df: sete cl
    rcx = t203;

    // 0x1812371e2: and ecx, eax
    rcx = t204;

    // 0x1812371e4: imul r9, rcx
    r9 = t205;

    // 0x1812371ec: mov r12, rcx
    r12 = v7625;

    // 0x181237212: xor rsi, rax
    rsi = t206;

    // 0x181237215: imul rsi, rax
    rsi = t207;

    // 0x181237219: mov rcx, rsi
    rcx = v7688;

    // 0x18123721c: shr rcx, 0x3c
    rcx = t208;

    // 0x181237220: mov r8, rsi
    r8 = v7688;

    // 0x181237223: shr r8, 0x20
    r8 = t209;

    // 0x181237227: mov r15, qword ptr [r13 + 8]
    r15 = v6319;

    // 0x18123722b: shr r8, cl
    r8 = t210;

    // 0x18123722e: xor r8, rsi
    r8 = t211;

    // 0x181237231: mov r14, r8
    r14 = v7719;

    // 0x18123723e: mov r10, r15
    r10 = v7710;

    // 0x181237241: xor r10, r8
    r10 = t212;

    // 0x181237244: imul r10, r8
    r10 = t213;

    // 0x181237248: mov rcx, r10
    rcx = v7739;

    // 0x18123724b: shr rcx, 0x3c
    rcx = t214;

    // 0x18123724f: mov rsi, r10
    rsi = v7739;

    // 0x181237252: shr rsi, 0x20
    rsi = t215;

    // 0x181237256: shr rsi, cl
    rsi = t216;

    // 0x181237259: imul r14, rax
    r14 = t217;

    // 0x18123725d: xor r14, rdi
    r14 = t218;

    // 0x181237264: xor rsi, r10
    rsi = t219;

    // 0x181237267: imul rsi, r8
    rsi = t220;

    // 0x181237275: mov r8, r15
    r8 = v7710;

    // 0x181237278: xor r8, rdi
    r8 = t221;

    // 0x18123727b: imul r8, rdi
    r8 = t222;

    // 0x18123727f: mov rcx, r8
    rcx = v7812;

    // 0x181237282: shr rcx, 0x3c
    rcx = t223;

    // 0x181237286: mov rax, r8
    rax = v7812;

    // 0x181237289: shr rax, 0x20
    rax = t224;

    // 0x18123728d: shr rax, cl
    rax = t225;

    // 0x181237290: xor rax, r8
    rax = t226;

    // 0x181237293: imul rax, rdi
    rax = t227;

    // 0x181237297: xor rsi, rax
    rsi = t228;

    // 0x1812372a4: mov r8, r15
    r8 = v7710;

    // 0x1812372a7: xor r8, rdi
    r8 = t229;

    // 0x1812372aa: imul r8, rdi
    r8 = t230;

    // 0x1812372ae: mov rcx, r8
    rcx = v7870;

    // 0x1812372b1: shr rcx, 0x3c
    rcx = t231;

    // 0x1812372b5: mov r10, r8
    r10 = v7870;

    // 0x1812372b8: shr r10, 0x20
    r10 = t232;

    // 0x1812372bc: shr r10, cl
    r10 = t233;

    // 0x1812372c9: xor rcx, rsi
    rcx = t234;

    // 0x1812372cc: xor r10, r8
    r10 = t235;

    // 0x1812372cf: imul r10, rdi
    r10 = t236;

    // 0x1812372d3: xor r10, rax
    r10 = t237;

    // 0x1812372e0: xor rdi, r10
    rdi = t238;

    // 0x1812372e3: or rdi, rcx
    rdi = t239;

    // 0x1812372f0: mov r8, r15
    r8 = v7710;

    // 0x1812372f7: xor r8, rsi
    r8 = t240;

    // 0x1812372fa: imul r8, rsi
    r8 = t241;

    // 0x1812372fe: mov rcx, r8
    rcx = v7964;

    // 0x181237301: shr rcx, 0x3c
    rcx = t242;

    // 0x181237305: mov r10, r8
    r10 = v7964;

    // 0x181237308: shr r10, 0x20
    r10 = t243;

    // 0x18123730c: shr r10, cl
    r10 = t244;

    // 0x18123730f: xor r10, r8
    r10 = t245;

    // 0x181237312: imul r10, rsi
    r10 = t246;

    // 0x181237316: xor r10, rax
    r10 = t247;

    // 0x181237323: xor rcx, r10
    rcx = t248;

    // 0x18123732d: sub r8, r11
    r8 = t249;

    // 0x181237330: sub r8, r9
    r8 = t250;

    // 0x18123733d: mov r11, qword ptr [rbp - 0x50]
    r11 = v7135;

    // 0x181237341: imul r11, rsi
    r11 = t251;

    // 0x181237345: add r11, qword ptr [r13 + 0x38]
    r11 = t252;

    // 0x181237350: imul r8, rdx
    r8 = v8030;

    // 0x181237362: add r8, r14
    r8 = t253;

    // 0x181237365: imul r8, r12
    r8 = t254;

    // 0x181237380: sub rsi, r8
    rsi = t255;

    // 0x181237383: imul rsi, r10
    rsi = v8116;

    // 0x18123738a: or rcx, rdi
    rcx = t256;

    // 0x18123738d: sete r10b
    r10 = t257;

    // 0x18123739b: xor r15, rdi
    r15 = t258;

    // 0x18123739e: imul r15, rdi
    r15 = t259;

    // 0x1812373a2: mov rcx, r15
    rcx = v8153;

    // 0x1812373a5: shr rcx, 0x3c
    rcx = t260;

    // 0x1812373a9: mov r11, r15
    r11 = v8153;

    // 0x1812373ac: shr r11, 0x20
    r11 = t261;

    // 0x1812373b0: shr r11, cl
    r11 = t262;

    // 0x1812373b3: mov rcx, r10
    rcx = v8142;

    // 0x1812373b6: and ecx, edx
    rcx = t263;

    // 0x1812373bf: xor r11, r15
    r11 = t264;

    // 0x1812373c2: imul r11, rdi
    r11 = t265;

    // 0x1812373c6: xor r11, rax
    r11 = t266;

    // 0x1812373c9: add rsi, r8
    rsi = t267;

    // 0x1812373cc: sub r11, rsi
    r11 = t268;

    // 0x1812373d9: add r12, r11
    r12 = t269;

    // 0x1812373dc: imul r12, rcx
    r12 = t270;

    // 0x181237401: add r12, rsi
    r12 = t271;

    // 0x181237404: mov rcx, qword ptr [r13 + 0x170]
    rcx = v6739;

    // 0x181237415: mov rdx, rcx
    rdx = v8285;

    // 0x181237418: mov r8, rcx
    r8 = v8285;

    // 0x18123741b: xor rdx, rdi
    rdx = t272;

    // 0x18123741e: imul rdx, rdi
    rdx = t273;

    // 0x181237422: mov rcx, rdx
    rcx = v8300;

    // 0x181237425: shr rcx, 0x3c
    rcx = t274;

    // 0x181237429: mov rsi, rdx
    rsi = v8300;

    // 0x18123742c: shr rsi, 0x20
    rsi = t275;

    // 0x181237430: shr rsi, cl
    rsi = t276;

    // 0x181237433: xor rsi, rdx
    rsi = t277;

    // 0x181237436: mov r10, r8
    r10 = v8291;

    // 0x181237443: xor r10, r11
    r10 = t278;

    // 0x181237446: imul r10, r11
    r10 = t279;

    // 0x18123744a: mov rcx, r10
    rcx = v8347;

    // 0x18123744d: shr rcx, 0x3c
    rcx = t280;

    // 0x181237451: mov rdx, r10
    rdx = v8347;

    // 0x181237454: shr rdx, 0x20
    rdx = t281;

    // 0x181237458: shr rdx, cl
    rdx = t282;

    // 0x18123745b: imul rsi, rdi
    rsi = t283;

    // 0x18123745f: xor rdx, r10
    rdx = t284;

    // 0x181237462: imul rdx, r11
    rdx = t285;

    // 0x181237466: xor rsi, rdx
    rsi = t286;

    // 0x181237469: mov rdi, r8
    rdi = v8291;

    // 0x181237476: xor rdi, r10
    rdi = t287;

    // 0x181237479: imul rdi, r10
    rdi = t288;

    // 0x18123747d: mov rcx, rdi
    rcx = v8409;

    // 0x181237480: shr rcx, 0x3c
    rcx = t289;

    // 0x181237484: mov r11, rdi
    r11 = v8409;

    // 0x181237487: shr r11, 0x20
    r11 = t290;

    // 0x18123748b: shr r11, cl
    r11 = t291;

    // 0x181237498: xor rcx, rsi
    rcx = t292;

    // 0x18123749b: mov rsi, rcx
    rsi = v8440;

    // 0x1812374a2: xor r11, rdi
    r11 = t293;

    // 0x1812374a5: imul r11, r10
    r11 = t294;

    // 0x1812374a9: xor r11, rdx
    r11 = t295;

    // 0x1812374b6: xor rdi, r11
    rdi = t296;

    // 0x1812374bf: mov r9, rbx
    r9 = v7590;

    // 0x1812374c4: mov r14, r13
    r14 = v7133;

    // 0x1812374d1: sub r10, r12
    r10 = t297;

    // 0x1812374df: mov rcx, rsi
    rcx = v8447;

    // 0x1812374e2: or rcx, rdi
    rcx = t298;

    // 0x1812374e5: sete bl
    rbx = t299;

    // 0x1812374ec: mov rsi, r8
    rsi = v8291;

    // 0x1812374f9: xor rsi, rdi
    rsi = t300;

    // 0x1812374fc: imul rsi, rdi
    rsi = t301;

    // 0x181237500: mov rcx, rsi
    rcx = v8571;

    // 0x181237503: shr rcx, 0x3c
    rcx = t302;

    // 0x181237507: mov r11, rsi
    r11 = v8571;

    // 0x18123750a: shr r11, 0x20
    r11 = t303;

    // 0x18123750e: shr r11, cl
    r11 = t304;

    // 0x181237511: xor r11, rsi
    r11 = t305;

    // 0x181237514: imul r11, rdi
    r11 = t306;

    // 0x18123751a: xor r11, rdx
    r11 = t307;

    // 0x181237529: xor rcx, r11
    rcx = t308;

    // 0x181237530: sete al
    rax = t309;

    // 0x181237533: mov rdi, rax
    rdi = v8652;

    // 0x181237536: mov rax, r8
    rax = v8291;

    // 0x181237543: xor rax, rsi
    rax = t310;

    // 0x181237546: imul rax, rsi
    rax = t311;

    // 0x18123754a: mov rcx, rax
    rcx = v8667;

    // 0x18123754d: shr rcx, 0x3c
    rcx = t312;

    // 0x181237551: mov r8, rax
    r8 = v8667;

    // 0x181237554: shr r8, 0x20
    r8 = t313;

    // 0x181237558: shr r8, cl
    r8 = t314;

    // 0x181237567: xor r8, rax
    r8 = t315;

    // 0x18123756a: imul r8, rsi
    r8 = t316;

    // 0x18123756e: xor r8, rdx
    r8 = t317;

    // 0x181237578: mov rax, r8
    rax = v8727;

    // 0x18123757b: sub rax, r12
    rax = t318;

    // 0x18123757e: sub rax, r10
    rax = v8747;

    // 0x181237581: mov r15, r10
    r15 = v8534;

    // 0x181237592: add r10, rax
    r10 = t319;

    // 0x1812375b0: mov r8, qword ptr [r13 + 0x138]
    r8 = v6365;

    // 0x1812375c1: mov rdi, r8
    rdi = v8817;

    // 0x1812375c4: xor rdi, rdx
    rdi = t320;

    // 0x1812375c7: imul rdi, rdx
    rdi = t321;

    // 0x1812375cb: mov rcx, rdi
    rcx = v8830;

    // 0x1812375ce: shr rcx, 0x3c
    rcx = t322;

    // 0x1812375d2: mov rsi, rdi
    rsi = v8830;

    // 0x1812375d5: shr rsi, 0x20
    rsi = t323;

    // 0x1812375d9: shr rsi, cl
    rsi = t324;

    // 0x1812375dc: xor rsi, rdi
    rsi = t325;

    // 0x1812375df: imul rsi, rdx
    rsi = t326;

    // 0x1812375ed: mov r11, r8
    r11 = v8817;

    // 0x1812375f0: xor r11, rdi
    r11 = t327;

    // 0x1812375f3: imul r11, rdi
    r11 = t328;

    // 0x1812375f7: mov rcx, r11
    rcx = v8881;

    // 0x1812375fa: shr rcx, 0x3c
    rcx = t329;

    // 0x1812375fe: mov rdx, r11
    rdx = v8881;

    // 0x181237601: shr rdx, 0x20
    rdx = t330;

    // 0x181237605: shr rdx, cl
    rdx = t331;

    // 0x181237608: xor rdx, r11
    rdx = t332;

    // 0x18123760b: imul rdx, rdi
    rdx = t333;

    // 0x18123760f: xor rdx, rsi
    rdx = t334;

    // 0x18123761c: mov r11, r8
    r11 = v8817;

    // 0x18123761f: xor r11, rdi
    r11 = t335;

    // 0x181237622: imul r11, rdi
    r11 = t336;

    // 0x181237626: mov rcx, r11
    rcx = v8939;

    // 0x181237629: shr rcx, 0x3c
    rcx = t337;

    // 0x18123762d: mov rbx, r11
    rbx = v8939;

    // 0x181237630: shr rbx, 0x20
    rbx = t338;

    // 0x181237634: shr rbx, cl
    rbx = t339;

    // 0x181237641: xor rcx, rdx
    rcx = t340;

    // 0x181237644: xor rbx, r11
    rbx = t341;

    // 0x181237647: imul rbx, rdi
    rbx = t342;

    // 0x18123764b: xor rbx, rsi
    rbx = t343;

    // 0x181237658: xor rdx, rbx
    rdx = t344;

    // 0x181237665: add rbx, r12
    rbx = v8277;

    // 0x181237672: sub r13, rbx
    r13 = t345;

    // 0x181237681: or rdx, rcx
    rdx = t346;

    // 0x181237684: sete dil
    rdi = t347;

    // 0x181237692: mov rdx, r8
    rdx = v8817;

    // 0x181237695: xor rdx, r9
    rdx = t348;

    // 0x181237698: imul rdx, r9
    rdx = t349;

    // 0x18123769c: mov rcx, rdx
    rcx = v9070;

    // 0x18123769f: shr rcx, 0x3c
    rcx = t350;

    // 0x1812376a3: mov rax, rdx
    rax = v9070;

    // 0x1812376a6: shr rax, 0x20
    rax = t351;

    // 0x1812376aa: shr rax, cl
    rax = t352;

    // 0x1812376ad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7223;

    // 0x1812376b1: mov r11, qword ptr [rbp - 0x18]
    r11 = v7632;

    // 0x1812376b5: add rcx, r11
    rcx = t353;

    // 0x1812376b8: mov r11, r14
    r11 = v8509;

    // 0x1812376bb: mov r14, qword ptr [r14]
    r14 = v7038;

    // 0x1812376c5: mov r15, qword ptr [r11 + 0x50]
    r15 = v6562;

    // 0x1812376d0: mov r15, qword ptr [r11 + 0x78]
    r15 = v6385;

    // 0x1812376d8: mov r15, qword ptr [r11 + 0x80]
    r15 = v6335;

    // 0x1812376e6: mov r15, qword ptr [r11 + 0xa0]
    r15 = v6341;

    // 0x1812376f4: mov r15, qword ptr [r11 + 0x120]
    r15 = v6361;

    // 0x1812376ff: mov r15, qword ptr [r11 + 0x198]
    r15 = v7057;

    // 0x181237714: mov r15, qword ptr [rbp - 0x20]
    r15 = v8065;

    // 0x18123771c: xor rax, rdx
    rax = t354;

    // 0x18123771f: imul rax, r9
    rax = t355;

    // 0x181237727: xor rax, rsi
    rax = t356;

    // 0x18123773a: sete r15b
    r15 = t357;

    // 0x18123774f: xor r8, rax
    r8 = t358;

    // 0x181237752: imul r8, rax
    r8 = t359;

    // 0x181237756: mov rcx, r8
    rcx = v9286;

    // 0x181237759: shr rcx, 0x3c
    rcx = t360;

    // 0x18123775d: mov rdi, r8
    rdi = v9286;

    // 0x181237760: shr rdi, 0x20
    rdi = t361;

    // 0x181237764: shr rdi, cl
    rdi = t362;

    // 0x181237767: xor rdi, r8
    rdi = t363;

    // 0x18123776a: imul rdi, rax
    rdi = t364;

    // 0x18123776e: xor rdi, rsi
    rdi = t365;

    // 0x181237771: sub rdi, r12
    rdi = t366;

    // 0x181237774: sub rdi, qword ptr [rbp - 0x60]
    rdi = v9333;

    // 0x181237778: sub rdi, r10
    rdi = v9341;

    // 0x18123777b: sub rdi, r13
    rdi = v9349;

    // 0x181237788: add rax, rdi
    rax = t367;

    // 0x18123778b: add rbx, r14
    rbx = t368;

    // 0x18123778e: add rbx, r13
    rbx = v9375;

    // 0x18123779b: add rcx, rbx
    rcx = t369;

    // 0x1812377a2: add rcx, rax
    rcx = v9393;

    // 0x1812377a5: mov r8, rcx
    r8 = v9405;

    // 0x1812377ac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8634;

    // 0x1812377b0: or rdx, qword ptr [rbp - 0x78]
    rdx = t370;

    // 0x1812377b4: mov eax, dword ptr [rbp - 0x68]
    rax = t371;

    // 0x1812377b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7710;

    // 0x1812377bb: sub rsi, rax
    rsi = t372;

    // 0x1812377be: mov r10, r15
    r10 = v9270;

    // 0x1812377c1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9033;

    // 0x1812377c5: or r10, r9
    r10 = v9450;

    // 0x1812377c8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8500;

    // 0x1812377d0: mov bl, byte ptr [rbp - 2]
    rbx = t373;

    // 0x1812377d5: or rdx, qword ptr [rbp - 0x80]
    rdx = t374;

    // 0x1812377d9: setne dl
    rdx = t375;

    // 0x1812377dc: or dl, bl
    rdx = t376;

    // 0x1812377de: and dl, cl
    rdx = t377;

    // 0x1812377e0: movzx ecx, dl
    rcx = t378;

    // 0x1812377e3: or rcx, r10
    rcx = v9499;

    // 0x1812377e6: imul rcx, rsi
    rcx = t379;

    // 0x1812377ea: add rcx, rax
    rcx = t380;

    // 0x1812377f4: or r9, qword ptr [rbp - 0x40]
    r9 = v8521;

    // 0x1812377f8: or r9, r15
    r9 = v9270;

    // 0x1812377fb: mov rax, qword ptr [rbp - 0x10]
    rax = v9139;

    // 0x1812377ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9178;

    // 0x181237803: sub rax, rdx
    rax = t381;

    // 0x18123780a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7625;

    // 0x181237811: mov rsi, rcx
    rsi = v9579;

    // 0x181237814: imul rsi, rax
    rsi = t382;

    // 0x181237825: sub rax, rdx
    rax = t383;

    // 0x181237828: sub rax, rsi
    rax = t384;

    // 0x181237835: add r8, rax
    r8 = t385;

    // 0x181237842: imul r14, rcx
    r14 = t386;

    // 0x181237850: lea rax, [r14 + rbx]
    rax = t387;

    // 0x181237854: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8096;

    // 0x18123785b: imul rax, rdi
    rax = v9630;

    // 0x181237863: sub r14, rax
    r14 = t388;

    // 0x181237870: add r15, r14
    r15 = t389;

    // 0x181237873: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8185;

    // 0x18123787a: imul r15, r13
    r15 = t390;

    // 0x18123787e: or r13, rdi
    r13 = t391;

    // 0x181237881: mov rax, r9
    rax = v9549;

    // 0x181237884: or rax, r13
    rax = v9673;

    // 0x181237887: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8698;

    // 0x18123788e: or rax, r9
    rax = v9682;

    // 0x181237891: mov rdx, rax
    rdx = v9691;

    // 0x181237898: imul r8, r13
    r8 = t392;

    // 0x18123789c: or r13, rcx
    r13 = t393;

    // 0x1812378a9: imul rax, rcx
    rax = t394;

    // 0x1812378ad: or rcx, rdx
    rcx = t395;

    // 0x1812378b0: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t396;

    // 0x1812378b8: add rcx, qword ptr [rbp - 0x58]
    rcx = t397;

    // 0x1812378c0: add r8, rsi
    r8 = t398;

    // 0x1812378c3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9126;

    // 0x1812378ca: add rax, rsi
    rax = t399;

    // 0x1812378cd: sub rsi, qword ptr [rbp - 0x48]
    rsi = t400;

    // 0x1812378db: add rdx, rsi
    rdx = t401;

    // 0x1812378de: imul rdx, rdi
    rdx = v9786;

    // 0x1812378e2: add rsi, qword ptr [rbp - 0xc0]
    rsi = t402;

    // 0x1812378e9: sub rsi, rdx
    rsi = t403;

    // 0x1812378f6: add r12, rsi
    r12 = t404;

    // 0x1812378fd: sub r14, r15
    r14 = t405;

    // 0x18123790a: add rsi, r14
    rsi = t406;

    // 0x18123790d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8521;

    // 0x181237911: imul rsi, rcx
    rsi = 0x0;

    // 0x181237915: sub r14, rsi
    r14 = v9828;

    // 0x181237918: add rbx, r14
    rbx = t407;

    // 0x18123791b: imul rbx, r9
    rbx = 0x0;

    // 0x18123791f: mov rdi, r9
    rdi = v9689;

    // 0x181237922: or rdi, rcx
    rdi = v9846;

    // 0x181237925: mov r9, qword ptr [rbp - 0x18]
    r9 = v9178;

    // 0x181237929: add r9, r8
    r9 = t408;

    // 0x18123792c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9560;

    // 0x181237930: sub rcx, r8
    rcx = t409;

    // 0x181237933: neg r8
    r8 = t410;

    // 0x18123793a: add r9, r8
    r9 = v9883;

    // 0x18123793d: sub rcx, r8
    rcx = v9893;

    // 0x181237944: add rcx, r9
    rcx = v9913;

    // 0x181237966: xor r9, qword ptr [rbp - 0x98]
    r9 = t411;

    // 0x18123796d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9165;

    // 0x181237974: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9152;

    // 0x18123797b: sub r8, rcx
    r8 = t412;

    // 0x18123797e: imul r13, r8
    r13 = t413;

    // 0x181237982: sub r9, rcx
    r9 = t414;

    // 0x181237985: sub r9, r13
    r9 = t415;

    // 0x181237988: imul r9, rdi
    r9 = 0x0;

    // 0x18123798c: sub r8, r13
    r8 = t416;

    // 0x18123798f: lea rdi, [rcx + r13]
    rdi = t417;

    // 0x181237993: add rdi, r9
    rdi = v10022;

    // 0x181237996: sub r8, r9
    r8 = v10014;

    // 0x18123799d: add r8, rdi
    r8 = v10024;

    // 0x1812379a7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9191;

    // 0x1812379ae: sub rdi, rcx
    rdi = t418;

    // 0x1812379b5: add rdi, rcx
    rdi = v9978;

    // 0x1812379cc: imul rdi, qword ptr [rbp - 0x50]
    rdi = t419;

    // 0x1812379d1: imul rdi, qword ptr [rbp - 0x30]
    rdi = t420;

    // 0x1812379d6: add rdi, qword ptr [rbp - 0x58]
    rdi = t421;

    // 0x1812379e1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7772;

    // 0x1812379e5: add rdi, qword ptr [rbp - 0x88]
    rdi = t422;

    // 0x1812379ec: add rdi, rdx
    rdi = t423;

    // 0x1812379f9: add rcx, rdi
    rcx = t424;

    // 0x1812379fc: add rcx, r12
    rcx = v10152;

    // 0x181237a06: sub r14, rbx
    r14 = v9852;

    // 0x181237a13: add rcx, r14
    rcx = t425;

    // 0x181237a1a: add rax, qword ptr [rbp - 0x28]
    rax = t426;

    // 0x181237a1e: add rax, r15
    rax = t427;

    // 0x181237a21: add rax, rsi
    rax = v10209;

    // 0x181237a24: add rax, rbx
    rax = v10217;

    // 0x181237a27: add rax, rcx
    rax = v10225;

    // 0x181237a34: add rcx, rax
    rcx = t428;

    // 0x181237a37: add rcx, qword ptr [rbp - 0x20]
    rcx = t429;

    // 0x181237a3b: mov r12, r11
    r12 = v9111;

    // 0x181237a45: pop rbp
    rbp = v6375;
    rsp = 0x7fff001fee38;

    // 0x1803d6ef5: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10160;

    // 0x1803d6efd: mov rax, qword ptr [r12 + 0x78]
    rax = v9933;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t451;
    *(uint8_t*)0x7fff001feebe = t452;
    *(uint8_t*)0x7fff001feebd = t453;
    *(uint8_t*)0x7fff001feebc = t454;
    *(uint8_t*)0x7fff001feebb = t455;
    *(uint8_t*)0x7fff001feeba = t456;
    *(uint8_t*)0x7fff001feeb9 = t457;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t458;
    *(uint8_t*)0x7fff001feec6 = t459;
    *(uint8_t*)0x7fff001feec5 = t460;
    *(uint8_t*)0x7fff001feec4 = t461;
    *(uint8_t*)0x7fff001feec3 = t462;
    *(uint8_t*)0x7fff001feec2 = t463;
    *(uint8_t*)0x7fff001feec1 = t464;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t465;
    *(uint8_t*)0x7fff001feee6 = t466;
    *(uint8_t*)0x7fff001feee5 = t467;
    *(uint8_t*)0x7fff001feee4 = t468;
    *(uint8_t*)0x7fff001feee3 = t469;
    *(uint8_t*)0x7fff001feee2 = t470;
    *(uint8_t*)0x7fff001feee1 = t471;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t472;
    *(uint8_t*)0x7fff001feefe = t473;
    *(uint8_t*)0x7fff001feefd = t474;
    *(uint8_t*)0x7fff001feefc = t475;
    *(uint8_t*)0x7fff001feefb = t476;
    *(uint8_t*)0x7fff001feefa = t477;
    *(uint8_t*)0x7fff001feef9 = t478;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t479;
    *(uint8_t*)0x7fff001fef0e = t480;
    *(uint8_t*)0x7fff001fef0d = t481;
    *(uint8_t*)0x7fff001fef0c = t482;
    *(uint8_t*)0x7fff001fef0b = t483;
    *(uint8_t*)0x7fff001fef0a = t484;
    *(uint8_t*)0x7fff001fef09 = t485;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t500;
    *(uint8_t*)0x7fff001fef7e = t501;
    *(uint8_t*)0x7fff001fef7d = t502;
    *(uint8_t*)0x7fff001fef7c = t503;
    *(uint8_t*)0x7fff001fef7b = t504;
    *(uint8_t*)0x7fff001fef7a = t505;
    *(uint8_t*)0x7fff001fef79 = t506;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t507;
    *(uint8_t*)0x7fff001fefbe = t508;
    *(uint8_t*)0x7fff001fefbd = t509;
    *(uint8_t*)0x7fff001fefbc = t510;
    *(uint8_t*)0x7fff001fefbb = t511;
    *(uint8_t*)0x7fff001fefba = t512;
    *(uint8_t*)0x7fff001fefb9 = t513;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bdf4f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18111e757: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18111e765: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18111e77a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181453b9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181453baf: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x181453bd2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3929f768e66994a3;

    // 0x181453be5: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3929f768e66994a4;

    // 0x181453c1d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf0b10a808380226e;

    // 0x181453c27: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x181453c41: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v2862;

    // 0x181453c52: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181453c6c: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181453d79: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v3343;

    // 0x181453dcd: cmp r9, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x181453e07: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x181453e12: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3519;

    // 0x181453e16: mov ecx, dword ptr [r12 + 8]
    *(bytes<0>*)<sym> = t522;

    // 0x181453e1b: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint32_t*)0x7fff001fedfc = v3532;

    // 0x181453e23: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t524;
    *(uint8_t*)0x7fff001fee26 = t525;
    *(uint8_t*)0x7fff001fee25 = t526;
    *(uint8_t*)0x7fff001fee24 = t527;
    *(uint8_t*)0x7fff001fee23 = t528;
    *(uint8_t*)0x7fff001fee22 = t529;
    *(uint8_t*)0x7fff001fee21 = t530;
    *(uint64_t*)0x7fff001fee20 = v3542;

    // 0x181453e2c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3555;

    // 0x181453e38: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v3568;

    // 0x181453e44: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v3581;

    // 0x181453e53: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t545;
    *(uint8_t*)0x7fff001fee1e = t546;
    *(uint8_t*)0x7fff001fee1d = t547;
    *(uint8_t*)0x7fff001fee1c = t548;
    *(uint8_t*)0x7fff001fee1b = t549;
    *(uint8_t*)0x7fff001fee1a = t550;
    *(uint8_t*)0x7fff001fee19 = t551;
    *(uint64_t*)0x7fff001fee18 = v3594;

    // 0x181453e5f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3607;

    // 0x181453e6b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3620;

    // 0x181453e80: and r9d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x181453e83: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t553;
    *(uint8_t*)0x7fff001fee06 = t554;
    *(uint8_t*)0x7fff001fee05 = t555;
    *(uint8_t*)0x7fff001fee04 = t556;
    *(uint8_t*)0x7fff001fee03 = t557;
    *(uint8_t*)0x7fff001fee02 = t558;
    *(uint8_t*)0x7fff001fee01 = t559;
    *(uint64_t*)0x7fff001fee00 = v3638;

    // 0x181453ef5: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3769;

    // 0x181453f13: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x181453f26: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3835;

    // 0x181453f51: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3729;

    // 0x181453f88: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3963;

    // 0x181453fc2: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4027;

    // 0x181453fd0: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4058;

    // 0x1814540a8: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3831;

    // 0x1814540b6: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4333;

    // 0x181454102: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xab386bdf03e523da;

    // 0x181454164: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4487;

    // 0x18145417b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t560;
    *(uint8_t*)0x7fff001fedc6 = t561;
    *(uint8_t*)0x7fff001fedc5 = t562;
    *(uint8_t*)0x7fff001fedc4 = t563;
    *(uint8_t*)0x7fff001fedc3 = t564;
    *(uint8_t*)0x7fff001fedc2 = t565;
    *(uint8_t*)0x7fff001fedc1 = t566;
    *(uint64_t*)0x7fff001fedc0 = v4595;

    // 0x181454192: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4628;

    // 0x1814541a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v4657;

    // 0x1814541c3: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4695;

    // 0x181454209: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfa403000;

    // 0x18145421c: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfdbfd000;

    // 0x181454241: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xfdfd4da5;

    // 0x18145424a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x202b25b;

    // 0x18145425b: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x202b25c;

    // 0x18145426c: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x5fd4da4;

    // 0x1814542ef: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t574;
    *(uint8_t*)0x7fff001fee26 = t575;
    *(uint8_t*)0x7fff001fee25 = t576;
    *(uint8_t*)0x7fff001fee24 = t577;
    *(uint8_t*)0x7fff001fee23 = t578;
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee21 = t580;
    *(uint64_t*)0x7fff001fee20 = v5139;

    // 0x18145438a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5300;

    // 0x181454397: and ecx, 0x3fff8000
    *(bytes<0>*)<sym> = t581;

    // 0x18145439f: and eax, 0x7fff
    *(bytes<0>*)<sym> = t582;

    // 0x1814543a4: imul r8d, eax, 0x4a06
    *(bytes<0>*)<sym> = t583;

    // 0x1814543ae: shl edx, 0xf
    *(bytes<0>*)<sym> = t584;

    // 0x1814543b1: shr ecx, 0xf
    *(bytes<0>*)<sym> = t585;

    // 0x1814543b4: imul r13d, ecx, 0x7757
    *(bytes<0>*)<sym> = t586;

    // 0x1814543be: shl r11d, 0xf
    *(bytes<0>*)<sym> = t587;

    // 0x1814543c2: imul r10d, eax, 0x7757
    *(bytes<0>*)<sym> = t588;

    // 0x1814543c9: add r11d, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x1814543cf: add r11d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1814543d4: shl edx, 0xf
    *(bytes<0>*)<sym> = t591;

    // 0x1814543d7: sub edx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1814543d9: imul eax, ecx, 0x4a06
    *(bytes<0>*)<sym> = t593;

    // 0x1814543df: add eax, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1814543e1: shr r13d, 0xf
    *(bytes<0>*)<sym> = t595;

    // 0x1814543e5: add r13d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1814543e8: shr esi, 0x1e
    *(bytes<0>*)<sym> = t597;

    // 0x1814543eb: imul eax, esi, 0x7757
    *(bytes<0>*)<sym> = t598;

    // 0x1814543f1: shr r8d, 0xf
    *(bytes<0>*)<sym> = t599;

    // 0x1814543f5: add r8d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x1814543f8: add r8d, r13d
    *(bytes<0>*)<sym> = t601;

    // 0x181454400: and r9d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x181454403: and eax, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x181454406: and r11d, 0x39863005
    *(bytes<0>*)<sym> = t604;

    // 0x18145440d: add r11d, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x181454413: cmp r10d, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x18145441a: cmp eax, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x18145441d: adc r13d, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x181454423: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t609;

    // 0x181454426: or ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x18145442d: add ecx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x181454432: sub r8d, r11d
    *(bytes<0>*)<sym> = t612;

    // 0x18145443a: and r8d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x18145443d: and ecx, edx
    *(bytes<0>*)<sym> = t614;

    // 0x181454442: and r11d, 3
    *(bytes<0>*)<sym> = t615;

    // 0x181454449: cmp ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x181454451: cmp r8d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x18145445c: mov eax, r9d
    *(bytes<0>*)<sym> = t618;

    // 0x18145445f: adc eax, 0
    *(bytes<0>*)<sym> = t619;

    // 0x181454462: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t620;

    // 0x181454467: sub esi, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x18145446a: sub esi, edx
    *(bytes<0>*)<sym> = t622;

    // 0x181454476: test ecx, ecx
    *(bytes<0>*)<sym> = v5678;

    // 0x18145447c: test eax, eax
    *(bytes<0>*)<sym> = v5669;

    // 0x181454487: cmp esi, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x18145448c: add r11d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1814544aa: movzx ecx, r9b
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x181454526: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t627;
    *(uint8_t*)0x7fff001fee46 = t628;
    *(uint8_t*)0x7fff001fee45 = t629;
    *(uint8_t*)0x7fff001fee44 = t630;
    *(uint8_t*)0x7fff001fee43 = t631;
    *(uint8_t*)0x7fff001fee42 = t632;
    *(uint8_t*)0x7fff001fee41 = t633;
    *(uint64_t*)0x7fff001fee40 = v5936;

    // 0x181454529: mov qword ptr [r8 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t634;
    *(uint8_t*)0x7fff001fee7e = t635;
    *(uint8_t*)0x7fff001fee7d = t636;
    *(uint8_t*)0x7fff001fee7c = t637;
    *(uint8_t*)0x7fff001fee7b = t638;
    *(uint8_t*)0x7fff001fee7a = t639;
    *(uint8_t*)0x7fff001fee79 = t640;
    *(uint64_t*)0x7fff001fee78 = v5060;

    // 0x181454531: mov qword ptr [r8 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t641;
    *(uint8_t*)0x7fff001feebe = t642;
    *(uint8_t*)0x7fff001feebd = t643;
    *(uint8_t*)0x7fff001feebc = t644;
    *(uint8_t*)0x7fff001feebb = t645;
    *(uint8_t*)0x7fff001feeba = t646;
    *(uint8_t*)0x7fff001feeb9 = t647;
    *(uint64_t*)0x7fff001feeb8 = v5962;

    // 0x181454535: mov qword ptr [r8 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t648;
    *(uint8_t*)0x7fff001feec6 = t649;
    *(uint8_t*)0x7fff001feec5 = t650;
    *(uint8_t*)0x7fff001feec4 = t651;
    *(uint8_t*)0x7fff001feec3 = t652;
    *(uint8_t*)0x7fff001feec2 = t653;
    *(uint8_t*)0x7fff001feec1 = t654;
    *(uint64_t*)0x7fff001feec0 = v5260;

    // 0x18145453c: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v5870;

    // 0x181454568: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6038;

    // 0x1814545a6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6095;

    // 0x1814545c2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v6124;

    // 0x1803c0b5f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0b64;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t669;
    *(uint8_t*)0x7fff001fee4e = t670;
    *(uint8_t*)0x7fff001fee4d = t671;
    *(uint8_t*)0x7fff001fee4c = t672;
    *(uint8_t*)0x7fff001fee4b = t673;
    *(uint8_t*)0x7fff001fee4a = t674;
    *(uint8_t*)0x7fff001fee49 = t675;
    *(uint64_t*)0x7fff001fee48 = v6319;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t676;
    *(uint8_t*)0x7fff001fee36 = t677;
    *(uint8_t*)0x7fff001fee35 = t678;
    *(uint8_t*)0x7fff001fee34 = t679;
    *(uint8_t*)0x7fff001fee33 = t680;
    *(uint8_t*)0x7fff001fee32 = t681;
    *(uint8_t*)0x7fff001fee31 = t682;
    *(uint64_t*)0x7fff001fee30 = v6373;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6437;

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
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v6325;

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
    *(uint8_t*)0x7fff001fee2f = t690;
    *(uint8_t*)0x7fff001fee2e = t691;
    *(uint8_t*)0x7fff001fee2d = t692;
    *(uint8_t*)0x7fff001fee2c = t693;
    *(uint8_t*)0x7fff001fee2b = t694;
    *(uint8_t*)0x7fff001fee2a = t695;
    *(uint8_t*)0x7fff001fee29 = t696;
    *(uint64_t*)0x7fff001fee28 = v6451;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t697;
    *(uint8_t*)0x7fff001fee26 = t698;
    *(uint8_t*)0x7fff001fee25 = t699;
    *(uint8_t*)0x7fff001fee24 = t700;
    *(uint8_t*)0x7fff001fee23 = t701;
    *(uint8_t*)0x7fff001fee22 = t702;
    *(uint8_t*)0x7fff001fee21 = t703;
    *(uint64_t*)0x7fff001fee20 = v6353;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6562;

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
    *(uint64_t*)0x7fff001feeb8 = v6385;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t704;
    *(uint8_t*)0x7fff001feec6 = t705;
    *(uint8_t*)0x7fff001feec5 = t706;
    *(uint8_t*)0x7fff001feec4 = t707;
    *(uint8_t*)0x7fff001feec3 = t708;
    *(uint8_t*)0x7fff001feec2 = t709;
    *(uint8_t*)0x7fff001feec1 = t710;
    *(uint64_t*)0x7fff001feec0 = v6335;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6386;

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
    *(uint8_t*)0x7fff001feee7 = t711;
    *(uint8_t*)0x7fff001feee6 = t712;
    *(uint8_t*)0x7fff001feee5 = t713;
    *(uint8_t*)0x7fff001feee4 = t714;
    *(uint8_t*)0x7fff001feee3 = t715;
    *(uint8_t*)0x7fff001feee2 = t716;
    *(uint8_t*)0x7fff001feee1 = t717;
    *(uint64_t*)0x7fff001feee0 = v6341;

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
    *(uint8_t*)0x7fff001feeff = t718;
    *(uint8_t*)0x7fff001feefe = t719;
    *(uint8_t*)0x7fff001feefd = t720;
    *(uint8_t*)0x7fff001feefc = t721;
    *(uint8_t*)0x7fff001feefb = t722;
    *(uint8_t*)0x7fff001feefa = t723;
    *(uint8_t*)0x7fff001feef9 = t724;
    *(uint64_t*)0x7fff001feef8 = v6345;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t725;
    *(uint8_t*)0x7fff001fee36 = t726;
    *(uint8_t*)0x7fff001fee35 = t727;
    *(uint8_t*)0x7fff001fee34 = t728;
    *(uint8_t*)0x7fff001fee33 = t729;
    *(uint8_t*)0x7fff001fee32 = t730;
    *(uint8_t*)0x7fff001fee31 = t731;
    *(uint64_t*)0x7fff001fee30 = v6578;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6726;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t732;
    *(uint8_t*)0x7fff001fef0e = t733;
    *(uint8_t*)0x7fff001fef0d = t734;
    *(uint8_t*)0x7fff001fef0c = t735;
    *(uint8_t*)0x7fff001fef0b = t736;
    *(uint8_t*)0x7fff001fef0a = t737;
    *(uint8_t*)0x7fff001fef09 = t738;
    *(uint64_t*)0x7fff001fef08 = v6347;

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
    *(uint8_t*)0x7fff001fef37 = t739;
    *(uint8_t*)0x7fff001fef36 = t740;
    *(uint8_t*)0x7fff001fef35 = t741;
    *(uint8_t*)0x7fff001fef34 = t742;
    *(uint8_t*)0x7fff001fef33 = t743;
    *(uint8_t*)0x7fff001fef32 = t744;
    *(uint8_t*)0x7fff001fef31 = t745;
    *(uint64_t*)0x7fff001fef30 = v6575;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6355;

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
    *(uint8_t*)0x7fff001fef67 = t746;
    *(uint8_t*)0x7fff001fef66 = t747;
    *(uint8_t*)0x7fff001fef65 = t748;
    *(uint8_t*)0x7fff001fef64 = t749;
    *(uint8_t*)0x7fff001fef63 = t750;
    *(uint8_t*)0x7fff001fef62 = t751;
    *(uint8_t*)0x7fff001fef61 = t752;
    *(uint64_t*)0x7fff001fef60 = v6361;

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
    *(uint8_t*)0x7fff001fef7f = t753;
    *(uint8_t*)0x7fff001fef7e = t754;
    *(uint8_t*)0x7fff001fef7d = t755;
    *(uint8_t*)0x7fff001fef7c = t756;
    *(uint8_t*)0x7fff001fef7b = t757;
    *(uint8_t*)0x7fff001fef7a = t758;
    *(uint8_t*)0x7fff001fef79 = t759;
    *(uint64_t*)0x7fff001fef78 = v6365;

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
    *(uint8_t*)0x7fff001fefb7 = t760;
    *(uint8_t*)0x7fff001fefb6 = t761;
    *(uint8_t*)0x7fff001fefb5 = t762;
    *(uint8_t*)0x7fff001fefb4 = t763;
    *(uint8_t*)0x7fff001fefb3 = t764;
    *(uint8_t*)0x7fff001fefb2 = t765;
    *(uint8_t*)0x7fff001fefb1 = t766;
    *(uint64_t*)0x7fff001fefb0 = v6739;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t767;
    *(uint8_t*)0x7fff001fefbe = t768;
    *(uint8_t*)0x7fff001fefbd = t769;
    *(uint8_t*)0x7fff001fefbc = t770;
    *(uint8_t*)0x7fff001fefbb = t771;
    *(uint8_t*)0x7fff001fefba = t772;
    *(uint8_t*)0x7fff001fefb9 = t773;
    *(uint64_t*)0x7fff001fefb8 = v6375;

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
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6379;

    // 0x1803c0b6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7005;

    // 0x180ec0698: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7038;

    // 0x180ec06a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7057;

    // 0x180ec06bb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x8c;
    *(uint8_t*)0x7fff001fefe6 = 0xe9;
    *(uint8_t*)0x7fff001fefe5 = 0xd7;
    *(uint8_t*)0x7fff001fefe4 = 0xc6;
    *(uint8_t*)0x7fff001fefe3 = 0x43;
    *(uint8_t*)0x7fff001fefe2 = 0xd6;
    *(uint8_t*)0x7fff001fefe1 = 0x79;
    *(uint64_t*)0x7fff001fefe0 = v7072;

    // 0x18123704c: push rbp
    *(uint8_t*)0x7fff001fee37 = t767;
    *(uint8_t*)0x7fff001fee36 = t768;
    *(uint8_t*)0x7fff001fee35 = t769;
    *(uint8_t*)0x7fff001fee34 = t770;
    *(uint8_t*)0x7fff001fee33 = t771;
    *(uint8_t*)0x7fff001fee32 = t772;
    *(uint8_t*)0x7fff001fee31 = t773;
    *(uint64_t*)0x7fff001fee30 = v6375;

    // 0x181237062: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t774;
    *(uint8_t*)0x7fff001fede6 = t775;
    *(uint8_t*)0x7fff001fede5 = t776;
    *(uint8_t*)0x7fff001fede4 = t777;
    *(uint8_t*)0x7fff001fede3 = t778;
    *(uint8_t*)0x7fff001fede2 = t779;
    *(uint8_t*)0x7fff001fede1 = t780;
    *(uint64_t*)0x7fff001fede0 = v7135;

    // 0x181237093: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t781;
    *(uint8_t*)0x7fff001fedde = t782;
    *(uint8_t*)0x7fff001feddd = t783;
    *(uint8_t*)0x7fff001feddc = t784;
    *(uint8_t*)0x7fff001feddb = t785;
    *(uint8_t*)0x7fff001fedda = t786;
    *(uint8_t*)0x7fff001fedd9 = t787;
    *(uint64_t*)0x7fff001fedd8 = v7152;

    // 0x18123709e: cmp rdi, 0x48
    *(bytes<0>*)<sym> = t788;

    // 0x1812370a2: mov r11d, esi
    *(bytes<0>*)<sym> = t789;

    // 0x1812370a5: adc r11d, 0
    *(bytes<0>*)<sym> = t790;

    // 0x1812370ba: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t791;
    *(uint8_t*)0x7fff001fee26 = t792;
    *(uint8_t*)0x7fff001fee25 = t793;
    *(uint8_t*)0x7fff001fee24 = t794;
    *(uint8_t*)0x7fff001fee23 = t795;
    *(uint8_t*)0x7fff001fee22 = t796;
    *(uint8_t*)0x7fff001fee21 = t797;
    *(uint64_t*)0x7fff001fee20 = v7223;

    // 0x1812370d4: cmp r8, rdx
    *(bytes<0>*)<sym> = t798;

    // 0x1812370d7: adc esi, 0
    *(bytes<0>*)<sym> = t799;

    // 0x1812370da: cmp rdi, 1
    *(bytes<0>*)<sym> = t800;

    // 0x1812370de: adc esi, -1
    *(bytes<0>*)<sym> = t801;

    // 0x1812370e1: sub esi, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1812371d7: cmp r10, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x1812371e2: and ecx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1812371e8: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t805;
    *(uint8_t*)0x7fff001fee1e = t806;
    *(uint8_t*)0x7fff001fee1d = t807;
    *(uint8_t*)0x7fff001fee1c = t808;
    *(uint8_t*)0x7fff001fee1b = t809;
    *(uint8_t*)0x7fff001fee1a = t810;
    *(uint8_t*)0x7fff001fee19 = t811;
    *(uint64_t*)0x7fff001fee18 = v7632;

    // 0x1812371ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t812;
    *(uint8_t*)0x7fff001fed6e = t813;
    *(uint8_t*)0x7fff001fed6d = t814;
    *(uint8_t*)0x7fff001fed6c = t815;
    *(uint8_t*)0x7fff001fed6b = t816;
    *(uint8_t*)0x7fff001fed6a = t817;
    *(uint8_t*)0x7fff001fed69 = t818;
    *(uint64_t*)0x7fff001fed68 = v7625;

    // 0x181237202: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1f446e6c7a44048;

    // 0x181237260: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t819;
    *(uint8_t*)0x7fff001fedee = t820;
    *(uint8_t*)0x7fff001feded = t821;
    *(uint8_t*)0x7fff001fedec = t822;
    *(uint8_t*)0x7fff001fedeb = t823;
    *(uint8_t*)0x7fff001fedea = t824;
    *(uint8_t*)0x7fff001fede9 = t825;
    *(uint64_t*)0x7fff001fede8 = v7772;

    // 0x1812372f3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t826;
    *(uint8_t*)0x7fff001fee0e = t827;
    *(uint8_t*)0x7fff001fee0d = t828;
    *(uint8_t*)0x7fff001fee0c = t829;
    *(uint8_t*)0x7fff001fee0b = t830;
    *(uint8_t*)0x7fff001fee0a = t831;
    *(uint8_t*)0x7fff001fee09 = t832;
    *(uint64_t*)0x7fff001fee08 = v7710;

    // 0x181237349: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t833;
    *(uint8_t*)0x7fff001fed56 = t834;
    *(uint8_t*)0x7fff001fed55 = t835;
    *(uint8_t*)0x7fff001fed54 = t836;
    *(uint8_t*)0x7fff001fed53 = t837;
    *(uint8_t*)0x7fff001fed52 = t838;
    *(uint8_t*)0x7fff001fed51 = t839;
    *(uint64_t*)0x7fff001fed50 = v8046;

    // 0x181237354: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t840;
    *(uint8_t*)0x7fff001fee16 = t841;
    *(uint8_t*)0x7fff001fee15 = t842;
    *(uint8_t*)0x7fff001fee14 = t843;
    *(uint8_t*)0x7fff001fee13 = t844;
    *(uint8_t*)0x7fff001fee12 = t845;
    *(uint8_t*)0x7fff001fee11 = t846;
    *(uint64_t*)0x7fff001fee10 = v8065;

    // 0x18123736f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8096;

    // 0x1812373b6: and ecx, edx
    *(bytes<0>*)<sym> = t847;

    // 0x1812373b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t848;
    *(uint8_t*)0x7fff001fed66 = t849;
    *(uint8_t*)0x7fff001fed65 = t850;
    *(uint8_t*)0x7fff001fed64 = t851;
    *(uint8_t*)0x7fff001fed63 = t852;
    *(uint8_t*)0x7fff001fed62 = t853;
    *(uint8_t*)0x7fff001fed61 = t854;
    *(uint64_t*)0x7fff001fed60 = v8185;

    // 0x1812373ea: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf8cc4cb96c869f69;

    // 0x1812373ed: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1812373fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf8cc4cb96c869f6a;

    // 0x18123749e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t855;
    *(uint8_t*)0x7fff001fedb6 = t856;
    *(uint8_t*)0x7fff001fedb5 = t857;
    *(uint8_t*)0x7fff001fedb4 = t858;
    *(uint8_t*)0x7fff001fedb3 = t859;
    *(uint8_t*)0x7fff001fedb2 = t860;
    *(uint8_t*)0x7fff001fedb1 = t861;
    *(uint64_t*)0x7fff001fedb0 = v8440;

    // 0x1812374b9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t862;
    *(uint8_t*)0x7fff001fedbe = t863;
    *(uint8_t*)0x7fff001fedbd = t864;
    *(uint8_t*)0x7fff001fedbc = t865;
    *(uint8_t*)0x7fff001fedbb = t866;
    *(uint8_t*)0x7fff001fedba = t867;
    *(uint8_t*)0x7fff001fedb9 = t868;
    *(uint64_t*)0x7fff001fedb8 = v8480;

    // 0x1812374d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8521;

    // 0x1812374e8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t869;
    *(uint8_t*)0x7fff001fedce = t870;
    *(uint8_t*)0x7fff001fedcd = t871;
    *(uint8_t*)0x7fff001fedcc = t872;
    *(uint8_t*)0x7fff001fedcb = t873;
    *(uint8_t*)0x7fff001fedca = t874;
    *(uint8_t*)0x7fff001fedc9 = t875;
    *(uint64_t*)0x7fff001fedc8 = v8291;

    // 0x18123752c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t876;
    *(uint8_t*)0x7fff001fedc6 = t877;
    *(uint8_t*)0x7fff001fedc5 = t878;
    *(uint8_t*)0x7fff001fedc4 = t879;
    *(uint8_t*)0x7fff001fedc3 = t880;
    *(uint8_t*)0x7fff001fedc2 = t881;
    *(uint8_t*)0x7fff001fedc1 = t882;
    *(uint64_t*)0x7fff001fedc0 = v8634;

    // 0x181237560: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8698;

    // 0x181237571: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t883;
    *(uint8_t*)0x7fff001fed76 = t884;
    *(uint8_t*)0x7fff001fed75 = t885;
    *(uint8_t*)0x7fff001fed74 = t886;
    *(uint8_t*)0x7fff001fed73 = t887;
    *(uint8_t*)0x7fff001fed72 = t888;
    *(uint8_t*)0x7fff001fed71 = t889;
    *(uint64_t*)0x7fff001fed70 = v8727;

    // 0x181237584: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8534;

    // 0x1812375a3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd0b099851bcf0170;

    // 0x1812375a6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8c;
    *(uint8_t*)0x7fff001fedfe = 0xe9;
    *(uint8_t*)0x7fff001fedfd = 0xd7;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0x43;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0x79;
    *(uint64_t*)0x7fff001fedf8 = v8500;

    // 0x1812375ad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181237679: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9033;

    // 0x1812376be: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xa;
    *(uint8_t*)0x7fff001fedae = 0x80;
    *(uint8_t*)0x7fff001fedad = 0xe7;
    *(uint8_t*)0x7fff001fedac = 0xc0;
    *(uint8_t*)0x7fff001fedab = 0xa9;
    *(uint8_t*)0x7fff001fedaa = 0xb3;
    *(uint8_t*)0x7fff001feda9 = 0xfa;
    *(uint64_t*)0x7fff001feda8 = v9113;

    // 0x1812376c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v9126;

    // 0x1812376d4: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v9139;

    // 0x1812376df: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t890;
    *(uint8_t*)0x7fff001fed8e = t891;
    *(uint8_t*)0x7fff001fed8d = t892;
    *(uint8_t*)0x7fff001fed8c = t893;
    *(uint8_t*)0x7fff001fed8b = t894;
    *(uint8_t*)0x7fff001fed8a = t895;
    *(uint8_t*)0x7fff001fed89 = t896;
    *(uint64_t*)0x7fff001fed88 = v9152;

    // 0x1812376ed: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t897;
    *(uint8_t*)0x7fff001fed96 = t898;
    *(uint8_t*)0x7fff001fed95 = t899;
    *(uint8_t*)0x7fff001fed94 = t900;
    *(uint8_t*)0x7fff001fed93 = t901;
    *(uint8_t*)0x7fff001fed92 = t902;
    *(uint8_t*)0x7fff001fed91 = t903;
    *(uint64_t*)0x7fff001fed90 = v9165;

    // 0x1812376fb: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t904;
    *(uint8_t*)0x7fff001fee1e = t905;
    *(uint8_t*)0x7fff001fee1d = t906;
    *(uint8_t*)0x7fff001fee1c = t907;
    *(uint8_t*)0x7fff001fee1b = t908;
    *(uint8_t*)0x7fff001fee1a = t909;
    *(uint8_t*)0x7fff001fee19 = t910;
    *(uint64_t*)0x7fff001fee18 = v9178;

    // 0x181237706: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x24;
    *(uint8_t*)0x7fff001fed86 = 0xa;
    *(uint8_t*)0x7fff001fed85 = 0x3f;
    *(uint8_t*)0x7fff001fed84 = 0x16;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xf8;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v9191;

    // 0x18123770d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t911;
    *(uint8_t*)0x7fff001fed9e = t912;
    *(uint8_t*)0x7fff001fed9d = t913;
    *(uint8_t*)0x7fff001fed9c = t914;
    *(uint8_t*)0x7fff001fed9b = t915;
    *(uint8_t*)0x7fff001fed9a = t916;
    *(uint8_t*)0x7fff001fed99 = t917;
    *(uint64_t*)0x7fff001fed98 = v8817;

    // 0x181237718: mov dword ptr [r15 + rcx], r8d
    *(uint8_t*)0x7fff001fed4b = t915;
    *(uint8_t*)0x7fff001fed4a = t916;
    *(uint8_t*)0x7fff001fed49 = t917;
    *(uint8_t*)0x7fff001fed48 = t918;
    *(uint32_t*)0x7fff001fed48 = t919;

    // 0x181237737: cmp rax, rcx
    *(bytes<0>*)<sym> = t920;

    // 0x1812377a8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t921;
    *(uint8_t*)0x7fff001fee16 = t922;
    *(uint8_t*)0x7fff001fee15 = t923;
    *(uint8_t*)0x7fff001fee14 = t924;
    *(uint8_t*)0x7fff001fee13 = t925;
    *(uint8_t*)0x7fff001fee12 = t926;
    *(uint8_t*)0x7fff001fee11 = t927;
    *(uint64_t*)0x7fff001fee10 = v9405;

    // 0x1812377b4: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t928;

    // 0x1812377e0: movzx ecx, dl
    *(bytes<0>*)<sym> = t929;
    *(bytes<0>*)<sym> = t930;

    // 0x1812377ed: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t931;
    *(uint8_t*)0x7fff001fee46 = t932;
    *(uint8_t*)0x7fff001fee45 = t933;
    *(uint8_t*)0x7fff001fee44 = t934;
    *(uint8_t*)0x7fff001fee43 = t935;
    *(uint8_t*)0x7fff001fee42 = t936;
    *(uint8_t*)0x7fff001fee41 = t937;
    *(uint64_t*)0x7fff001fee40 = v9413;

    // 0x1812377f0: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t938;
    *(uint8_t*)0x7fff001fee4e = t939;
    *(uint8_t*)0x7fff001fee4d = t940;
    *(uint8_t*)0x7fff001fee4c = t941;
    *(uint8_t*)0x7fff001fee4b = t942;
    *(uint8_t*)0x7fff001fee4a = t943;
    *(uint8_t*)0x7fff001fee49 = t944;
    *(uint64_t*)0x7fff001fee48 = v9512;

    // 0x181237806: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t945;
    *(uint8_t*)0x7fff001fee26 = t946;
    *(uint8_t*)0x7fff001fee25 = t947;
    *(uint8_t*)0x7fff001fee24 = t948;
    *(uint8_t*)0x7fff001fee23 = t949;
    *(uint8_t*)0x7fff001fee22 = t950;
    *(uint8_t*)0x7fff001fee21 = t951;
    *(uint64_t*)0x7fff001fee20 = v9560;

    // 0x18123785f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t952;
    *(uint8_t*)0x7fff001fee0e = t953;
    *(uint8_t*)0x7fff001fee0d = t954;
    *(uint8_t*)0x7fff001fee0c = t955;
    *(uint8_t*)0x7fff001fee0b = t956;
    *(uint8_t*)0x7fff001fee0a = t957;
    *(uint8_t*)0x7fff001fee09 = t958;
    *(uint64_t*)0x7fff001fee08 = v9634;

    // 0x181237894: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t959;
    *(uint8_t*)0x7fff001fee06 = t960;
    *(uint8_t*)0x7fff001fee05 = t961;
    *(uint8_t*)0x7fff001fee04 = t962;
    *(uint8_t*)0x7fff001fee03 = t963;
    *(uint8_t*)0x7fff001fee02 = t964;
    *(uint8_t*)0x7fff001fee01 = t965;
    *(uint64_t*)0x7fff001fee00 = v9691;

    // 0x1812378bc: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t966;
    *(uint8_t*)0x7fff001fee7e = t967;
    *(uint8_t*)0x7fff001fee7d = t968;
    *(uint8_t*)0x7fff001fee7c = t969;
    *(uint8_t*)0x7fff001fee7b = t970;
    *(uint8_t*)0x7fff001fee7a = t971;
    *(uint8_t*)0x7fff001fee79 = t972;
    *(uint64_t*)0x7fff001fee78 = v9739;

    // 0x181237947: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t973;
    *(uint8_t*)0x7fff001feebe = t974;
    *(uint8_t*)0x7fff001feebd = t975;
    *(uint8_t*)0x7fff001feebc = t976;
    *(uint8_t*)0x7fff001feebb = t977;
    *(uint8_t*)0x7fff001feeba = t978;
    *(uint8_t*)0x7fff001feeb9 = t979;
    *(uint64_t*)0x7fff001feeb8 = v9933;

    // 0x1812379a0: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t980;
    *(uint8_t*)0x7fff001feec6 = t981;
    *(uint8_t*)0x7fff001feec5 = t982;
    *(uint8_t*)0x7fff001feec4 = t983;
    *(uint8_t*)0x7fff001feec3 = t984;
    *(uint8_t*)0x7fff001feec2 = t985;
    *(uint8_t*)0x7fff001feec1 = t986;
    *(uint64_t*)0x7fff001feec0 = v10044;

    // 0x1812379b8: mov qword ptr [r11 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t987;
    *(uint8_t*)0x7fff001feee6 = t988;
    *(uint8_t*)0x7fff001feee5 = t989;
    *(uint8_t*)0x7fff001feee4 = t990;
    *(uint8_t*)0x7fff001feee3 = t991;
    *(uint8_t*)0x7fff001feee2 = t992;
    *(uint8_t*)0x7fff001feee1 = t993;
    *(uint64_t*)0x7fff001feee0 = v10077;

    // 0x1812379da: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t994;
    *(uint8_t*)0x7fff001fef36 = t995;
    *(uint8_t*)0x7fff001fef35 = t996;
    *(uint8_t*)0x7fff001fef34 = t997;
    *(uint8_t*)0x7fff001fef33 = t998;
    *(uint8_t*)0x7fff001fef32 = t999;
    *(uint8_t*)0x7fff001fef31 = t1000;
    *(uint64_t*)0x7fff001fef30 = v10113;

    // 0x1812379ff: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1001;
    *(uint8_t*)0x7fff001fefde = t1002;
    *(uint8_t*)0x7fff001fefdd = t1003;
    *(uint8_t*)0x7fff001fefdc = t1004;
    *(uint8_t*)0x7fff001fefdb = t1005;
    *(uint8_t*)0x7fff001fefda = t1006;
    *(uint8_t*)0x7fff001fefd9 = t1007;
    *(uint64_t*)0x7fff001fefd8 = v10160;
```
