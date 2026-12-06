# Devirtualized pseudocode — chain bdll_1803ef088

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef088` |
| seed | `0x159e42e8c839b08f` |
| insns_emulated | `4000` |
| expected_insns | `1351` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681a83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1291 |
| raw mem_writes | 6735 |
| stmts after lifting | 3074 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 914 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681a85
```

## CSE common sub-expressions

```
    t1 = (v2805 * v2913)
    t2 = (v2915 + v2729)
    t3 = (v3801 - v3773)
    t4 = (v4060 ^ v4056)
    t5 = (v4062 * v4056)
    t6 = (v4073 >> 0x3c)
    t7 = (v4082 >> 0x20)
    t8 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
    t9 = (v4100 ^ v4098)
   t10 = (v4104 * v4098)
   t11 = (v4115 >> 0x3c)
   t12 = (v4124 >> 0x20)
   t13 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t14 = (v4091 ^ v4069)
   t15 = (v4140 * v4056)
   t16 = (v4133 ^ v4111)
   t17 = (v4151 * v4098)
   t18 = (v4147 ^ v4158)
   t19 = (v4169 ^ v4162)
   t20 = (v4182 ^ v4178)
   t21 = (v4184 * v4178)
   t22 = (v4195 >> 0x3c)
   t23 = (v4204 >> 0x20)
   t24 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t25 = (v4213 ^ v4191)
   t26 = (v4220 * v4178)
   t27 = (v4227 ^ v4158)
   t28 = (v4238 ^ v4231)
   t29 = (v4249 ^ v4247)
   t30 = (v4251 * v4247)
   t31 = (v4262 >> 0x3c)
   t32 = (v4271 >> 0x20)
   t33 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t34 = (v4240 | v4171)
   t35 = (v4280 ^ v4258)
   t36 = (v4307 * v4247)
   t37 = (v4314 ^ v4158)
   t38 = (v4389 ^ v4318)
   t39 = concat(0x0, ((v4403 == 1) ? 0x1 : 0x0))
   t40 = (v4398 | v4294)
   t41 = concat(0x0, ((v4430 == 0) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v4158), 0x1)
   t43 = (v5690 ^ v5686)
   t44 = (v5692 * v5686)
   t45 = (v5703 >> 0x3c)
   t46 = (v5712 >> 0x20)
   t47 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t48 = (v5721 ^ v5699)
   t49 = (v5737 ^ v5735)
   t50 = (v5739 * v5735)
   t51 = (v5750 >> 0x3c)
   t52 = (v5759 >> 0x20)
   t53 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t54 = (v5728 * v5686)
   t55 = (v5768 ^ v5746)
   t56 = (v5779 * v5735)
   t57 = (v5775 ^ v5786)
   t58 = (v5799 ^ v5797)
   t59 = (v5801 * v5797)
   t60 = (v5812 >> 0x3c)
   t61 = (v5821 >> 0x20)
   t62 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
   t63 = (v5837 ^ v5790)
   t64 = (v5830 ^ v5808)
   t65 = (v5846 * v5797)
   t66 = (v5853 ^ v5786)
   t67 = (v5864 ^ v5857)
   t68 = (v5866 | v5839)
   t69 = (v5882 ^ v5880)
   t70 = (v5886 * v5880)
   t71 = (v5897 >> 0x3c)
   t72 = (v5906 >> 0x20)
   t73 = (v5908 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
   t74 = (v5915 ^ v5893)
   t75 = (v5922 * v5880)
   t76 = (v5929 ^ v5786)
   t77 = (v5940 ^ v5933)
   t78 = (v5942 | v5873)
   t79 = concat(0x0, ((v6077 == 1) ? 0x1 : 0x0))
   t80 = (v6085 ^ v6083)
   t81 = (v6087 * v6083)
   t82 = (v6098 >> 0x3c)
   t83 = (v6107 >> 0x20)
   t84 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
   t85 = zext<?>(v6123)
   t86 = (v6116 ^ v6094)
   t87 = (v6142 * v6083)
   t88 = (v6149 ^ v5786)
   t89 = (v6160 + v6153)
   t90 = (v6170 * v3048)
   t91 = (v6178 ^ v6176)
   t92 = (v6180 * v6176)
   t93 = (v6191 >> 0x3c)
   t94 = (v6200 >> 0x20)
   t95 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
   t96 = (v6218 ^ v6216)
   t97 = (v6220 * v6216)
   t98 = (v6231 >> 0x3c)
   t99 = (v6240 >> 0x20)
  t100 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t101 = (v6209 ^ v6187)
  t102 = (v6256 * v6176)
  t103 = (v6249 ^ v6227)
  t104 = (v6267 * v6216)
  t105 = (v6274 ^ v6263)
  t106 = (v6285 ^ v6278)
  t107 = (v6296 ^ v6294)
  t108 = (v6298 * v6294)
  t109 = (v6309 >> 0x3c)
  t110 = (v6318 >> 0x20)
  t111 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t112 = (v6327 ^ v6305)
  t113 = (v6334 * v6294)
  t114 = (v6341 ^ v6263)
  t115 = (v6352 ^ v6345)
  t116 = (v6363 ^ v6361)
  t117 = (v6365 * v6361)
  t118 = (v6376 >> 0x3c)
  t119 = (v6385 >> 0x20)
  t120 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t121 = (v6354 | v6287)
  t122 = (v6394 ^ v6372)
  t123 = (v6408 * v6361)
  t124 = (v6415 ^ v6263)
  t125 = (v6426 ^ v6419)
  t126 = (v6162 + v6435)
  t127 = (v6443 * v6124)
  t128 = (v6435 - v6451)
  t129 = (v6485 + v6477)
  t130 = (v6428 | v6401)
  t131 = concat(0x0, ((v6524 == 1) ? 0x1 : 0x0))
  t132 = (v6536 ^ v6534)
  t133 = (v6538 * v6534)
  t134 = (v6549 >> 0x3c)
  t135 = (v6558 >> 0x20)
  t136 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
  t137 = zext<?>(v6574)
  t138 = (v6567 ^ v6545)
  t139 = (v6593 * v6534)
  t140 = (v6600 ^ v6263)
  t141 = (v6477 + v6604)
  t142 = (v6622 - v6508)
  t143 = (v6632 + v6624)
  t144 = (v6634 * v6575)
  t145 = (v6508 + v6642)
  t146 = (v6659 - v6646)
  t147 = (v6673 ^ v6669)
  t148 = (v6675 * v6669)
  t149 = (v6686 >> 0x3c)
  t150 = (v6695 >> 0x20)
  t151 = (v6697 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t152 = (v6711 + v6661)
  t153 = (v6704 ^ v6682)
  t154 = (v6721 * v6669)
  t155 = (v6734 ^ v6732)
  t156 = (v6736 * v6732)
  t157 = (v6747 >> 0x3c)
  t158 = (v6756 >> 0x20)
  t159 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t160 = (v6765 ^ v6743)
  t161 = (v6772 * v6732)
  t162 = (v6779 ^ v6728)
  t163 = (v6792 ^ v6790)
  t164 = (v6794 * v6790)
  t165 = (v6805 >> 0x3c)
  t166 = (v6814 >> 0x20)
  t167 = (v6816 >> (zext<64>(extract<7:0>(v6807)) & 0x3f))
  t168 = (v6830 ^ v6783)
  t169 = (v6823 ^ v6801)
  t170 = (v6839 * v6790)
  t171 = (v6846 ^ v6728)
  t172 = (v6857 ^ v6850)
  t173 = (v6859 | v6832)
  t174 = (v6875 ^ v6873)
  t175 = (v6877 * v6873)
  t176 = (v6888 >> 0x3c)
  t177 = (v6897 >> 0x20)
  t178 = (v6899 >> (zext<64>(extract<7:0>(v6890)) & 0x3f))
  t179 = (v6906 ^ v6884)
  t180 = (v6913 * v6873)
  t181 = (v6920 ^ v6728)
  t182 = (v6931 ^ v6924)
  t183 = (v6933 | v6866)
  t184 = concat(0x0, ((v6975 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6981)
  t186 = (v6993 ^ v6991)
  t187 = (v6995 * v6991)
  t188 = (v7006 >> 0x3c)
  t189 = (v7015 >> 0x20)
  t190 = (v7017 >> (zext<64>(extract<7:0>(v7008)) & 0x3f))
  t191 = (v7024 ^ v7002)
  t192 = (v7031 * v6991)
  t193 = (v7038 ^ v6728)
  t194 = (v7042 + v6477)
  t195 = (v7049 - v6508)
  t196 = (v7057 - v6642)
  t197 = (v7065 - v6966)
  t198 = (v7081 + v7073)
  t199 = (v7099 + v6451)
  t200 = (v7107 + v6646)
  t201 = (v7115 + v6966)
  t202 = (v7131 + v7123)
  t203 = (v7083 * v6989)
  t204 = (v7133 + v7152)
  t205 = concat(extract<63:8>(v7156), 0x0)
  t206 = concat(extract<63:8>(v6728), ((v6524 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v6728), (((v6524 == 0) ? 0x1 : 0x0) & 0x2e))
  t208 = zext<?>(v7206)
  t209 = (v6671 - v7209)
  t210 = (v7219 | v7221)
  t211 = zext<?>(v7242)
  t212 = (v7243 | v7223)
  t213 = (v7211 * v7245)
  t214 = (v7263 + v7209)
  t215 = (v7579 | v6035)
  t216 = (v7604 * v7606)
  t217 = (v7606 + v7596)
  t218 = (v7620 * v7581)
  t219 = (v7637 | v6495)
  t220 = (v7608 + v7596)
  t221 = (v7646 - v7622)
  t222 = (v7654 * v7639)
  t223 = (v7612 - v7622)
  t224 = (v7666 - v7662)
  t225 = (v7596 + v3087)
  t226 = (v7682 - v7622)
  t227 = (v7622 + v7571)
  t228 = (v7690 - v7662)
  t229 = (v7698 + v7662)
  t230 = (v7674 - v7722)
  t231 = (v7714 + v7722)
  t232 = (v7728 * v7744)
  t233 = (v7736 + v7746)
  t234 = (v7769 + v7771)
  t235 = concat(0x0, ((v7794 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7800)
  t237 = (v7801 | v7581)
  t238 = (v7840 | v7827)
  t239 = (v7865 * v7773)
  t240 = (v6172 + v7771)
  t241 = (v7882 - v7878)
  t242 = (v7890 * v7639)
  t243 = (v7915 - v7878)
  t244 = (v7923 - v7909)
  t245 = (v7773 - v7878)
  t246 = (v7939 - v7909)
  t247 = (v7878 + v7810)
  t248 = (v7955 + v7909)
  t249 = (v7947 - v7982)
  t250 = (v7974 + v7982)
  t251 = (v8002 * v7744)
  t252 = (v7994 + v8004)
  t253 = (v8027 * v8029)
  t254 = (v8029 + v7771)
  t255 = (v7858 * v8035)
  t256 = (v8031 + v7771)
  t257 = (v8047 - v8043)
  t258 = (v8055 * v7639)
  t259 = (v8067 + v7771)
  t260 = (v8069 - v8043)
  t261 = (v8077 - v8063)
  t262 = (v8035 - v8043)
  t263 = (v8093 - v8063)
  t264 = (v8043 + v7810)
  t265 = (v8109 + v8063)
  t266 = (v8101 - v8125)
  t267 = (v8117 + v8125)
  t268 = (v8129 * v7744)
  t269 = (v8137 + v8145)
  t270 = (v8327 * v8329)
  t271 = (v8329 + v8315)
  t272 = (v8337 + v8345)
  t273 = (v8374 | v8376)
  t274 = (v8378 | v8385)
  t275 = (v8387 | v7827)
  t276 = (v8451 * v8453)
  t277 = (v8491 - v8455)
  t278 = (v8499 * v8507)
  t279 = (v8532 - v8455)
  t280 = (v8540 - v8509)
  t281 = (v8394 * v8403)
  t282 = (v8431 - v8562)
  t283 = (v8608 * v8453)
  t284 = -(v8616)
  t285 = (v8641 + v8633)
  t286 = (v8643 * v8507)
  t287 = (v8633 - v8651)
  t288 = (v8685 + v8666)
  t289 = (v8712 | v6989)
  t290 = (v8741 | v8453)
  t291 = (v8748 | v8385)
  t292 = (v8787 * v8789)
  t293 = (v8797 * v8789)
  t294 = (v8808 * v8453)
  t295 = (v8791 + v8810)
  t296 = (v8804 - v8810)
  t297 = (v8901 + v8899)
  t298 = (v8903 + v8923)
  t299 = (v8892 * v8927)
  t300 = (v8923 - v8935)
  t301 = (v8913 + v8939)
  t302 = (v8955 + v4347)
  t303 = (v8947 * v9086)
  t304 = (v9092 * v8957)
  t305 = (v9109 - v9094)
  t306 = (v9111 * v9086)
  t307 = (v9039 * v9086)
  t308 = (v9078 * v9086)
  t309 = (v9086 | v9142)
  t310 = (v8822 * v9144)
  t311 = (v9151 + v8814)
  t312 = (v8927 - v9088)
  t313 = (v9182 - v8935)
  t314 = (v8935 + v9178)
  t315 = (v9198 + v9088)
  t316 = (v9214 + v9206)
  t317 = (v9190 * v9142)
  t318 = (v9216 + v9224)
  t319 = (v9261 - v9263)
  t320 = (v9253 + v9263)
  t321 = (v9265 - v9281)
  t322 = (v9273 + v9281)
  t323 = (v9283 - v8558)
  t324 = (v9291 + v8558)
  t325 = (v9315 + v9307)
  t326 = (v9299 * v9325)
  t327 = (v9317 + v9327)
  t328 = (v9350 - v9352)
  t329 = (v9354 - v9119)
  t330 = (v9362 * v9142)
  t331 = (v9352 + v9374)
  t332 = (v9376 + v9119)
  t333 = (v9384 + v9370)
  t334 = (v9415 * v9423)
  t335 = (v9425 + v9413)
  t336 = (v9448 - v9450)
  t337 = (v9452 * v9423)
  t338 = (v9460 + v9450)
  t339 = (v9483 - v9485)
  t340 = (v9487 * v9423)
  t341 = (v9495 + v9485)
  t342 = (v9520 - v9518)
  t343 = (v9518 + v9374)
  t344 = (v9522 - v9538)
  t345 = (v9530 + v9538)
  t346 = (v9540 * v9325)
  t347 = (v9548 + v9556)
  t348 = (v9579 - v9581)
  t349 = (v9583 * v9423)
  t350 = (v9591 + v9581)
  t351 = (v9629 + v9123)
  t352 = (v9138 + v9074)
  t353 = (v9664 + v9656)
  t354 = (v9666 + 0x426aa)
  t355 = (v9687 + v6604)
  t356 = (v9689 * v6575)
  t357 = (v9701 + v9697)
  t358 = (v9730 - v9728)
  t359 = (v9740 + v9732)
  t360 = (v9742 * v9325)
  t361 = (v9756 + v8616)
  t362 = (v9764 + v8651)
  t363 = (v9772 + v9728)
  t364 = (v9780 + v9750)
  t365 = (v9796 + v9788)
  t366 = (v9798 + v7156)
  t367 = (v10032 * v10030)
  t368 = (v10038 >> 0x20)
  t369 = (v10047 >> 0x3c)
  t370 = (v10040 >> (zext<64>(extract<7:0>(v10049)) & 0x3f))
  t371 = (v10034 ^ v10056)
  t372 = (v10094 * v10030)
  t373 = (v10101 ^ v9868)
  t374 = (v10156 * v10105)
  t375 = (v10162 ^ v10158)
  t376 = zext<?>(v10184)
  t377 = (v10194 * v10105)
  t378 = (v10200 ^ v10196)
  t379 = (((~(v10249) & ~(v10253)) == 1) ? v10202 : v10245)
  t380 = (v10257 * v10105)
  t381 = (v10263 ^ v9868)
  t382 = (v10276 ^ v10259)
  t383 = (v10290 * v10105)
  t384 = (v10296 - v10292)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2050)
  t393 = extract<55:48>(v2050)
  t394 = extract<47:40>(v2050)
  t395 = extract<39:32>(v2050)
  t396 = extract<31:24>(v2050)
  t397 = extract<23:16>(v2050)
  t398 = extract<15:8>(v2050)
  t399 = extract<63:56>(v2056)
  t400 = extract<55:48>(v2056)
  t401 = extract<47:40>(v2056)
  t402 = extract<39:32>(v2056)
  t403 = extract<31:24>(v2056)
  t404 = extract<23:16>(v2056)
  t405 = extract<15:8>(v2056)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2055)
  t421 = extract<55:48>(v2055)
  t422 = extract<47:40>(v2055)
  t423 = extract<39:32>(v2055)
  t424 = extract<31:24>(v2055)
  t425 = extract<23:16>(v2055)
  t426 = extract<15:8>(v2055)
  t427 = extract<63:56>(v2054)
  t428 = extract<55:48>(v2054)
  t429 = extract<47:40>(v2054)
  t430 = extract<39:32>(v2054)
  t431 = extract<31:24>(v2054)
  t432 = extract<23:16>(v2054)
  t433 = extract<15:8>(v2054)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2247)
  t442 = extract<55:48>(v2247)
  t443 = extract<47:40>(v2247)
  t444 = extract<39:32>(v2247)
  t445 = extract<31:24>(v2247)
  t446 = extract<23:16>(v2247)
  t447 = extract<15:8>(v2247)
  t448 = extract<63:56>(v2058)
  t449 = extract<55:48>(v2058)
  t450 = extract<47:40>(v2058)
  t451 = extract<39:32>(v2058)
  t452 = extract<31:24>(v2058)
  t453 = extract<23:16>(v2058)
  t454 = extract<15:8>(v2058)
  t455 = extract<63:56>(v2053)
  t456 = extract<55:48>(v2053)
  t457 = extract<47:40>(v2053)
  t458 = extract<39:32>(v2053)
  t459 = extract<31:24>(v2053)
  t460 = extract<23:16>(v2053)
  t461 = extract<15:8>(v2053)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2805)
  t470 = extract<55:48>(v2805)
  t471 = extract<47:40>(v2805)
  t472 = extract<39:32>(v2805)
  t473 = extract<31:24>(v2805)
  t474 = extract<23:16>(v2805)
  t475 = extract<15:8>(v2805)
  t476 = extract<63:56>(v2919)
  t477 = extract<55:48>(v2919)
  t478 = extract<47:40>(v2919)
  t479 = extract<39:32>(v2919)
  t480 = extract<31:24>(v2919)
  t481 = extract<23:16>(v2919)
  t482 = extract<15:8>(v2919)
  t483 = extract<63:56>(v3009)
  t484 = extract<55:48>(v3009)
  t485 = extract<47:40>(v3009)
  t486 = extract<39:32>(v3009)
  t487 = extract<31:24>(v3009)
  t488 = extract<23:16>(v3009)
  t489 = extract<15:8>(v3009)
  t490 = extract<63:56>(v3022)
  t491 = extract<55:48>(v3022)
  t492 = extract<47:40>(v3022)
  t493 = extract<39:32>(v3022)
  t494 = extract<31:24>(v3022)
  t495 = extract<23:16>(v3022)
  t496 = extract<15:8>(v3022)
  t497 = extract<63:56>(v3048)
  t498 = extract<55:48>(v3048)
  t499 = extract<47:40>(v3048)
  t500 = extract<39:32>(v3048)
  t501 = extract<31:24>(v3048)
  t502 = extract<23:16>(v3048)
  t503 = extract<15:8>(v3048)
  t504 = extract<63:56>(v3061)
  t505 = extract<55:48>(v3061)
  t506 = extract<47:40>(v3061)
  t507 = extract<39:32>(v3061)
  t508 = extract<31:24>(v3061)
  t509 = extract<23:16>(v3061)
  t510 = extract<15:8>(v3061)
  t511 = extract<63:56>(v3087)
  t512 = extract<55:48>(v3087)
  t513 = extract<47:40>(v3087)
  t514 = extract<39:32>(v3087)
  t515 = extract<31:24>(v3087)
  t516 = extract<23:16>(v3087)
  t517 = extract<15:8>(v3087)
  t518 = extract<63:56>(v3100)
  t519 = extract<55:48>(v3100)
  t520 = extract<47:40>(v3100)
  t521 = extract<39:32>(v3100)
  t522 = extract<31:24>(v3100)
  t523 = extract<23:16>(v3100)
  t524 = extract<15:8>(v3100)
  t525 = extract<63:56>(v3113)
  t526 = extract<55:48>(v3113)
  t527 = extract<47:40>(v3113)
  t528 = extract<39:32>(v3113)
  t529 = extract<31:24>(v3113)
  t530 = extract<23:16>(v3113)
  t531 = extract<15:8>(v3113)
  t532 = extract<63:56>(v3139)
  t533 = extract<55:48>(v3139)
  t534 = extract<47:40>(v3139)
  t535 = extract<39:32>(v3139)
  t536 = extract<31:24>(v3139)
  t537 = extract<23:16>(v3139)
  t538 = extract<15:8>(v3139)
  t539 = extract<63:56>(v3152)
  t540 = extract<55:48>(v3152)
  t541 = extract<47:40>(v3152)
  t542 = extract<39:32>(v3152)
  t543 = extract<31:24>(v3152)
  t544 = extract<23:16>(v3152)
  t545 = extract<15:8>(v3152)
  t546 = extract<63:56>(v3178)
  t547 = extract<55:48>(v3178)
  t548 = extract<47:40>(v3178)
  t549 = extract<39:32>(v3178)
  t550 = extract<31:24>(v3178)
  t551 = extract<23:16>(v3178)
  t552 = extract<15:8>(v3178)
  t553 = extract<63:56>(v4287)
  t554 = extract<55:48>(v4287)
  t555 = extract<47:40>(v4287)
  t556 = extract<39:32>(v4287)
  t557 = extract<31:24>(v4287)
  t558 = extract<23:16>(v4287)
  t559 = extract<15:8>(v4287)
  t560 = (extract<31:0>(v6081) & 0x1)
  t561 = extract<63:56>(v6124)
  t562 = extract<55:48>(v6124)
  t563 = extract<47:40>(v6124)
  t564 = extract<39:32>(v6124)
  t565 = extract<31:24>(v6123)
  t566 = extract<23:16>(v6123)
  t567 = extract<15:8>(v6123)
  t568 = extract<63:56>(v6451)
  t569 = extract<55:48>(v6451)
  t570 = extract<47:40>(v6451)
  t571 = extract<39:32>(v6451)
  t572 = extract<31:24>(v6451)
  t573 = extract<23:16>(v6451)
  t574 = extract<15:8>(v6451)
  t575 = (extract<31:0>(v6528) & 0x1)
  t576 = extract<63:56>(v6575)
  t577 = extract<55:48>(v6575)
  t578 = extract<47:40>(v6575)
  t579 = extract<39:32>(v6575)
  t580 = extract<31:24>(v6574)
  t581 = extract<23:16>(v6574)
  t582 = extract<15:8>(v6574)
  t583 = extract<63:56>(v6604)
  t584 = extract<55:48>(v6604)
  t585 = extract<47:40>(v6604)
  t586 = extract<39:32>(v6604)
  t587 = extract<31:24>(v6604)
  t588 = extract<23:16>(v6604)
  t589 = extract<15:8>(v6604)
  t590 = extract<63:56>(v6646)
  t591 = extract<55:48>(v6646)
  t592 = extract<47:40>(v6646)
  t593 = extract<39:32>(v6646)
  t594 = extract<31:24>(v6646)
  t595 = extract<23:16>(v6646)
  t596 = extract<15:8>(v6646)
  t597 = (extract<31:0>(v6979) & 0x1)
  t598 = extract<63:56>(v6989)
  t599 = extract<55:48>(v6989)
  t600 = extract<47:40>(v6989)
  t601 = extract<39:32>(v6989)
  t602 = extract<31:24>(v6981)
  t603 = extract<23:16>(v6981)
  t604 = extract<15:8>(v6981)
  t605 = extract<63:56>(v7156)
  t606 = extract<55:48>(v7156)
  t607 = extract<47:40>(v7156)
  t608 = extract<39:32>(v7156)
  t609 = extract<31:24>(v7156)
  t610 = extract<23:16>(v7156)
  t611 = extract<15:8>(v7156)
  t612 = extract<31:0>(v7199)
  t613 = extract<63:56>(v7223)
  t614 = extract<55:48>(v7223)
  t615 = extract<47:40>(v7223)
  t616 = extract<39:32>(v7223)
  t617 = extract<31:24>(v7223)
  t618 = extract<23:16>(v7223)
  t619 = extract<15:8>(v7223)
  t620 = (((v6524 == 0) ? 0x1 : 0x0) & 0x2e)
  t621 = zext<?>(v7241)
  t622 = extract<63:56>(v7245)
  t623 = extract<55:48>(v7245)
  t624 = extract<47:40>(v7245)
  t625 = extract<39:32>(v7245)
  t626 = extract<31:24>(v7245)
  t627 = extract<23:16>(v7245)
  t628 = extract<15:8>(v7245)
  t629 = extract<63:56>(v7164)
  t630 = extract<55:48>(v7164)
  t631 = extract<47:40>(v7164)
  t632 = extract<39:32>(v7164)
  t633 = extract<31:24>(v7164)
  t634 = extract<23:16>(v7164)
  t635 = extract<15:8>(v7164)
  t636 = extract<63:56>(v7275)
  t637 = extract<55:48>(v7275)
  t638 = extract<47:40>(v7275)
  t639 = extract<39:32>(v7275)
  t640 = extract<31:24>(v7275)
  t641 = extract<23:16>(v7275)
  t642 = extract<15:8>(v7275)
  t643 = extract<63:56>(v7581)
  t644 = extract<55:48>(v7581)
  t645 = extract<47:40>(v7581)
  t646 = extract<39:32>(v7581)
  t647 = extract<31:24>(v7581)
  t648 = extract<23:16>(v7581)
  t649 = extract<15:8>(v7581)
  t650 = extract<63:56>(v7750)
  t651 = extract<55:48>(v7750)
  t652 = extract<47:40>(v7750)
  t653 = extract<39:32>(v7750)
  t654 = extract<31:24>(v7750)
  t655 = extract<23:16>(v7750)
  t656 = extract<15:8>(v7750)
  t657 = (extract<31:0>(v7798) & extract<31:0>(v7796))
  t658 = extract<63:56>(v7840)
  t659 = extract<55:48>(v7840)
  t660 = extract<47:40>(v7840)
  t661 = extract<39:32>(v7840)
  t662 = extract<31:24>(v7840)
  t663 = extract<23:16>(v7840)
  t664 = extract<15:8>(v7840)
  t665 = extract<63:56>(v7858)
  t666 = extract<55:48>(v7858)
  t667 = extract<47:40>(v7858)
  t668 = extract<39:32>(v7858)
  t669 = extract<31:24>(v7858)
  t670 = extract<23:16>(v7858)
  t671 = extract<15:8>(v7858)
  t672 = extract<63:56>(v7639)
  t673 = extract<55:48>(v7639)
  t674 = extract<47:40>(v7639)
  t675 = extract<39:32>(v7639)
  t676 = extract<31:24>(v7639)
  t677 = extract<23:16>(v7639)
  t678 = extract<15:8>(v7639)
  t679 = extract<63:56>(v8008)
  t680 = extract<55:48>(v8008)
  t681 = extract<47:40>(v8008)
  t682 = extract<39:32>(v8008)
  t683 = extract<31:24>(v8008)
  t684 = extract<23:16>(v8008)
  t685 = extract<15:8>(v8008)
  t686 = extract<63:56>(v8149)
  t687 = extract<55:48>(v8149)
  t688 = extract<47:40>(v8149)
  t689 = extract<39:32>(v8149)
  t690 = extract<31:24>(v8149)
  t691 = extract<23:16>(v8149)
  t692 = extract<15:8>(v8149)
  t693 = extract<63:56>(v8347)
  t694 = extract<55:48>(v8347)
  t695 = extract<47:40>(v8347)
  t696 = extract<39:32>(v8347)
  t697 = extract<31:24>(v8347)
  t698 = extract<23:16>(v8347)
  t699 = extract<15:8>(v8347)
  t700 = extract<63:56>(v8455)
  t701 = extract<55:48>(v8455)
  t702 = extract<47:40>(v8455)
  t703 = extract<39:32>(v8455)
  t704 = extract<31:24>(v8455)
  t705 = extract<23:16>(v8455)
  t706 = extract<15:8>(v8455)
  t707 = extract<63:56>(v8509)
  t708 = extract<55:48>(v8509)
  t709 = extract<47:40>(v8509)
  t710 = extract<39:32>(v8509)
  t711 = extract<31:24>(v8509)
  t712 = extract<23:16>(v8509)
  t713 = extract<15:8>(v8509)
  t714 = extract<63:56>(v8562)
  t715 = extract<55:48>(v8562)
  t716 = extract<47:40>(v8562)
  t717 = extract<39:32>(v8562)
  t718 = extract<31:24>(v8562)
  t719 = extract<23:16>(v8562)
  t720 = extract<15:8>(v8562)
  t721 = extract<63:56>(v8585)
  t722 = extract<55:48>(v8585)
  t723 = extract<47:40>(v8585)
  t724 = extract<39:32>(v8585)
  t725 = extract<31:24>(v8585)
  t726 = extract<23:16>(v8585)
  t727 = extract<15:8>(v8585)
  t728 = extract<63:56>(v8616)
  t729 = extract<55:48>(v8616)
  t730 = extract<47:40>(v8616)
  t731 = extract<39:32>(v8616)
  t732 = extract<31:24>(v8616)
  t733 = extract<23:16>(v8616)
  t734 = extract<15:8>(v8616)
  t735 = extract<63:56>(v8651)
  t736 = extract<55:48>(v8651)
  t737 = extract<47:40>(v8651)
  t738 = extract<39:32>(v8651)
  t739 = extract<31:24>(v8651)
  t740 = extract<23:16>(v8651)
  t741 = extract<15:8>(v8651)
  t742 = extract<63:56>(v8666)
  t743 = extract<55:48>(v8666)
  t744 = extract<47:40>(v8666)
  t745 = extract<39:32>(v8666)
  t746 = extract<31:24>(v8666)
  t747 = extract<23:16>(v8666)
  t748 = extract<15:8>(v8666)
  t749 = extract<63:56>(v8695)
  t750 = extract<55:48>(v8695)
  t751 = extract<47:40>(v8695)
  t752 = extract<39:32>(v8695)
  t753 = extract<31:24>(v8695)
  t754 = extract<23:16>(v8695)
  t755 = extract<15:8>(v8695)
  t756 = extract<63:56>(v8957)
  t757 = extract<55:48>(v8957)
  t758 = extract<47:40>(v8957)
  t759 = extract<39:32>(v8957)
  t760 = extract<31:24>(v8957)
  t761 = extract<23:16>(v8957)
  t762 = extract<15:8>(v8957)
  t763 = extract<63:56>(v9094)
  t764 = extract<55:48>(v9094)
  t765 = extract<47:40>(v9094)
  t766 = extract<39:32>(v9094)
  t767 = extract<31:24>(v9094)
  t768 = extract<23:16>(v9094)
  t769 = extract<15:8>(v9094)
  t770 = extract<63:56>(v9123)
  t771 = extract<55:48>(v9123)
  t772 = extract<47:40>(v9123)
  t773 = extract<39:32>(v9123)
  t774 = extract<31:24>(v9123)
  t775 = extract<23:16>(v9123)
  t776 = extract<15:8>(v9123)
  t777 = extract<63:56>(v9155)
  t778 = extract<55:48>(v9155)
  t779 = extract<47:40>(v9155)
  t780 = extract<39:32>(v9155)
  t781 = extract<31:24>(v9155)
  t782 = extract<23:16>(v9155)
  t783 = extract<15:8>(v9155)
  t784 = extract<63:56>(v9228)
  t785 = extract<55:48>(v9228)
  t786 = extract<47:40>(v9228)
  t787 = extract<39:32>(v9228)
  t788 = extract<31:24>(v9228)
  t789 = extract<23:16>(v9228)
  t790 = extract<15:8>(v9228)
  t791 = extract<63:56>(v9331)
  t792 = extract<55:48>(v9331)
  t793 = extract<47:40>(v9331)
  t794 = extract<39:32>(v9331)
  t795 = extract<31:24>(v9331)
  t796 = extract<23:16>(v9331)
  t797 = extract<15:8>(v9331)
  t798 = extract<63:56>(v9392)
  t799 = extract<55:48>(v9392)
  t800 = extract<47:40>(v9392)
  t801 = extract<39:32>(v9392)
  t802 = extract<31:24>(v9392)
  t803 = extract<23:16>(v9392)
  t804 = extract<15:8>(v9392)
  t805 = extract<63:56>(v9429)
  t806 = extract<55:48>(v9429)
  t807 = extract<47:40>(v9429)
  t808 = extract<39:32>(v9429)
  t809 = extract<31:24>(v9429)
  t810 = extract<23:16>(v9429)
  t811 = extract<15:8>(v9429)
  t812 = extract<63:56>(v9464)
  t813 = extract<55:48>(v9464)
  t814 = extract<47:40>(v9464)
  t815 = extract<39:32>(v9464)
  t816 = extract<31:24>(v9464)
  t817 = extract<23:16>(v9464)
  t818 = extract<15:8>(v9464)
  t819 = extract<63:56>(v9499)
  t820 = extract<55:48>(v9499)
  t821 = extract<47:40>(v9499)
  t822 = extract<39:32>(v9499)
  t823 = extract<31:24>(v9499)
  t824 = extract<23:16>(v9499)
  t825 = extract<15:8>(v9499)
  t826 = extract<63:56>(v9560)
  t827 = extract<55:48>(v9560)
  t828 = extract<47:40>(v9560)
  t829 = extract<39:32>(v9560)
  t830 = extract<31:24>(v9560)
  t831 = extract<23:16>(v9560)
  t832 = extract<15:8>(v9560)
  t833 = extract<63:56>(v9595)
  t834 = extract<55:48>(v9595)
  t835 = extract<47:40>(v9595)
  t836 = extract<39:32>(v9595)
  t837 = extract<31:24>(v9595)
  t838 = extract<23:16>(v9595)
  t839 = extract<15:8>(v9595)
  t840 = extract<63:56>(v9637)
  t841 = extract<55:48>(v9637)
  t842 = extract<47:40>(v9637)
  t843 = extract<39:32>(v9637)
  t844 = extract<31:24>(v9637)
  t845 = extract<23:16>(v9637)
  t846 = extract<15:8>(v9637)
  t847 = extract<63:56>(v9668)
  t848 = extract<55:48>(v9668)
  t849 = extract<47:40>(v9668)
  t850 = extract<39:32>(v9668)
  t851 = extract<31:24>(v9668)
  t852 = extract<23:16>(v9668)
  t853 = extract<15:8>(v9668)
  t854 = extract<63:56>(v9709)
  t855 = extract<55:48>(v9709)
  t856 = extract<47:40>(v9709)
  t857 = extract<39:32>(v9709)
  t858 = extract<31:24>(v9709)
  t859 = extract<23:16>(v9709)
  t860 = extract<15:8>(v9709)
  t861 = extract<63:56>(v9862)
  t862 = extract<55:48>(v9862)
  t863 = extract<47:40>(v9862)
  t864 = extract<39:32>(v9862)
  t865 = extract<31:24>(v9862)
  t866 = extract<23:16>(v9862)
  t867 = extract<15:8>(v9862)
  t868 = extract<63:56>(v9866)
  t869 = extract<55:48>(v9866)
  t870 = extract<47:40>(v9866)
  t871 = extract<39:32>(v9866)
  t872 = extract<31:24>(v9866)
  t873 = extract<23:16>(v9866)
  t874 = extract<15:8>(v9866)
  t875 = extract<63:56>(v9886)
  t876 = extract<55:48>(v9886)
  t877 = extract<47:40>(v9886)
  t878 = extract<39:32>(v9886)
  t879 = extract<31:24>(v9886)
  t880 = extract<23:16>(v9886)
  t881 = extract<15:8>(v9886)
  t882 = extract<63:56>(v9876)
  t883 = extract<55:48>(v9876)
  t884 = extract<47:40>(v9876)
  t885 = extract<39:32>(v9876)
  t886 = extract<31:24>(v9876)
  t887 = extract<23:16>(v9876)
  t888 = extract<15:8>(v9876)
  t889 = extract<63:56>(v9882)
  t890 = extract<55:48>(v9882)
  t891 = extract<47:40>(v9882)
  t892 = extract<39:32>(v9882)
  t893 = extract<31:24>(v9882)
  t894 = extract<23:16>(v9882)
  t895 = extract<15:8>(v9882)
  t896 = extract<63:56>(v9840)
  t897 = extract<55:48>(v9840)
  t898 = extract<47:40>(v9840)
  t899 = extract<39:32>(v9840)
  t900 = extract<31:24>(v9840)
  t901 = extract<23:16>(v9840)
  t902 = extract<15:8>(v9840)
  t903 = extract<63:56>(v9896)
  t904 = extract<55:48>(v9896)
  t905 = extract<47:40>(v9896)
  t906 = extract<39:32>(v9896)
  t907 = extract<31:24>(v9896)
  t908 = extract<23:16>(v9896)
  t909 = extract<15:8>(v9896)
  t910 = extract<63:56>(v9874)
  t911 = extract<55:48>(v9874)
  t912 = extract<47:40>(v9874)
  t913 = extract<39:32>(v9874)
  t914 = extract<31:24>(v9874)
  t915 = extract<23:16>(v9874)
  t916 = extract<15:8>(v9874)
  t917 = extract<63:56>(v10022)
  t918 = extract<55:48>(v10022)
  t919 = extract<47:40>(v10022)
  t920 = extract<39:32>(v10022)
  t921 = extract<31:24>(v10022)
  t922 = extract<23:16>(v10022)
  t923 = extract<15:8>(v10022)
  t924 = extract<63:56>(v10024)
  t925 = extract<55:48>(v10024)
  t926 = extract<47:40>(v10024)
  t927 = extract<39:32>(v10024)
  t928 = extract<31:24>(v10024)
  t929 = extract<23:16>(v10024)
  t930 = extract<15:8>(v10024)
  t931 = extract<31:0>(v10164)
  t932 = -(v10211)
  t933 = extract<63:56>(v9868)
  t934 = extract<55:48>(v9868)
  t935 = extract<47:40>(v9868)
  t936 = extract<39:32>(v9868)
  t937 = extract<31:24>(v9868)
  t938 = extract<23:16>(v9868)
  t939 = extract<15:8>(v9868)
  t940 = extract<7:0>(v10292)
  t941 = (0x2 * extract<7:0>(v10292))
  t942 = (0x3 * extract<7:0>(v10292))
  t943 = (0x4 * extract<7:0>(v10292))
  t944 = (0x5 * extract<7:0>(v10292))
  t945 = (0x6 * extract<7:0>(v10292))
  t946 = (0x7 * extract<7:0>(v10292))
  t947 = (0x8 * extract<7:0>(v10292))
  t948 = (0x9 * extract<7:0>(v10292))
  t949 = (0xa * extract<7:0>(v10292))
  t950 = (0xb * extract<7:0>(v10292))
  t951 = (0xc * extract<7:0>(v10292))
  t952 = (0xd * extract<7:0>(v10292))
  t953 = (0xe * extract<7:0>(v10292))
  t954 = (0xf * extract<7:0>(v10292))
  t955 = (0x10 * extract<7:0>(v10292))
  t956 = (0x11 * extract<7:0>(v10292))
  t957 = (0x12 * extract<7:0>(v10292))
  t958 = (0x13 * extract<7:0>(v10292))
  t959 = (0x14 * extract<7:0>(v10292))
  t960 = (0x15 * extract<7:0>(v10292))
  t961 = (0x16 * extract<7:0>(v10292))
  t962 = (0x17 * extract<7:0>(v10292))
  t963 = (0x18 * extract<7:0>(v10292))
  t964 = (0x19 * extract<7:0>(v10292))
  t965 = (0x1a * extract<7:0>(v10292))
  t966 = (0x1b * extract<7:0>(v10292))
  t967 = (0x1c * extract<7:0>(v10292))
  t968 = (0x1d * extract<7:0>(v10292))
  t969 = (0x1e * extract<7:0>(v10292))
  t970 = (0x1f * extract<7:0>(v10292))
  t971 = (0x20 * extract<7:0>(v10292))
  t972 = (0x21 * extract<7:0>(v10292))
  t973 = (0x22 * extract<7:0>(v10292))
  t974 = (0x23 * extract<7:0>(v10292))
  t975 = (0x24 * extract<7:0>(v10292))
  t976 = (0x25 * extract<7:0>(v10292))
  t977 = (0x26 * extract<7:0>(v10292))
  t978 = (0x27 * extract<7:0>(v10292))
  t979 = (0x28 * extract<7:0>(v10292))
  t980 = (0x29 * extract<7:0>(v10292))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ea5304: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805c7574: mov rbp, rsp
    rbp = v2783;

    // 0x1805c757e: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1805c758d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1805c7595: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1805c75bd: mov rax, rsi
    rax = v2848;

    // 0x1805c75ce: mov rsi, rcx
    rsi = v2865;

    // 0x1805c75e1: imul rdi, rax
    rdi = v2885;

    // 0x1805c75f5: imul r9, rsi
    r9 = t1;

    // 0x1805c75f9: add r9, qword ptr [r12 + 0x198]
    r9 = t2;

    // 0x1805c763f: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1805c764a: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x1805c7653: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1805c765f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1805c766b: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x1805c7674: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1805c7692: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805c76a1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1805c76b0: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1805c76cb: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x1805c76da: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1805c76e9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1805c76f8: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1805c773e: mov rdx, rcx
    rdx = v2865;

    // 0x1805c7759: imul r9, rdx
    r9 = v3243;

    // 0x1805c7798: mov r9, rcx
    r9 = v2865;

    // 0x1805c77ab: imul r10, rdx
    r10 = v3335;

    // 0x1805c77c2: mov r10, rcx
    r10 = v2865;

    // 0x1805c77d5: imul r11, rdx
    r11 = v3384;

    // 0x1805c77e9: mov r13, qword ptr [r10 + rsi]
    r13 = v3293;

    // 0x1805c77f7: mov rsi, qword ptr [rsi + r9]
    rsi = v3293;

    // 0x1805c780f: mov r9, rcx
    r9 = v2865;

    // 0x1805c7822: imul r10, rdx
    r10 = v3452;

    // 0x1805c7836: mov rsi, qword ptr [r9 + rsi]
    rsi = v3293;

    // 0x1805c784b: mov r9, rcx
    r9 = v2865;

    // 0x1805c785e: imul r10, rdx
    r10 = v3516;

    // 0x1805c7872: mov rsi, qword ptr [r9 + rsi]
    rsi = v3293;

    // 0x1805c788a: mov r9, rcx
    r9 = v2865;

    // 0x1805c789d: imul r10, rdx
    r10 = v3580;

    // 0x1805c78b1: mov rsi, qword ptr [r9 + rsi]
    rsi = v3293;

    // 0x1805c78c9: mov r9, rcx
    r9 = v2865;

    // 0x1805c78dc: imul r10, rdx
    r10 = v3644;

    // 0x1805c78f0: mov rsi, qword ptr [r9 + rsi]
    rsi = v3293;

    // 0x1805c7908: mov r9, rcx
    r9 = v2865;

    // 0x1805c791b: imul r10, rdx
    r10 = v3708;

    // 0x1805c792f: mov rdx, qword ptr [rdx + rsi]
    rdx = v3293;

    // 0x1805c7947: mov rdx, r8
    rdx = v2818;

    // 0x1805c796b: mov rsi, rbx
    rsi = v3139;

    // 0x1805c796e: sub rsi, rdi
    rsi = t3;

    // 0x1805c7971: imul rsi, rax
    rsi = v3803;

    // 0x1805c7980: imul r9, rax
    r9 = v3793;

    // 0x1805c79a5: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3855;

    // 0x1805c79ca: imul r9, r15
    r9 = v3894;

    // 0x1805c79f4: imul r10, rax
    r10 = v3933;

    // 0x1805c79f8: mov r8, rax
    r8 = v2964;

    // 0x1805c7a1a: mov rdi, r14
    rdi = v2820;

    // 0x1805c7a5c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3009;

    // 0x1805c7a60: mov rbx, rdx
    rbx = v4058;

    // 0x1805c7a63: xor rbx, rsi
    rbx = t4;

    // 0x1805c7a66: imul rbx, rsi
    rbx = t5;

    // 0x1805c7a6a: mov rcx, rbx
    rcx = v4069;

    // 0x1805c7a6d: shr rcx, 0x3c
    rcx = t6;

    // 0x1805c7a71: mov r9, rbx
    r9 = v4069;

    // 0x1805c7a74: shr r9, 0x20
    r9 = t7;

    // 0x1805c7a78: shr r9, cl
    r9 = t8;

    // 0x1805c7a85: mov r15, rdx
    r15 = v4058;

    // 0x1805c7a88: mov rax, rdx
    rax = v4058;

    // 0x1805c7a8b: xor r15, r14
    r15 = t9;

    // 0x1805c7a8e: imul r15, r14
    r15 = t10;

    // 0x1805c7a92: mov rcx, r15
    rcx = v4111;

    // 0x1805c7a95: shr rcx, 0x3c
    rcx = t11;

    // 0x1805c7a99: mov rdx, r15
    rdx = v4111;

    // 0x1805c7a9c: shr rdx, 0x20
    rdx = t12;

    // 0x1805c7aa0: shr rdx, cl
    rdx = t13;

    // 0x1805c7aa3: xor r9, rbx
    r9 = t14;

    // 0x1805c7aa6: imul r9, rsi
    r9 = t15;

    // 0x1805c7aaa: xor rdx, r15
    rdx = t16;

    // 0x1805c7aad: imul rdx, r14
    rdx = t17;

    // 0x1805c7ab1: xor r9, rdx
    r9 = t18;

    // 0x1805c7abe: xor rsi, r9
    rsi = t19;

    // 0x1805c7acb: mov r15, rax
    r15 = v4102;

    // 0x1805c7ace: mov rbx, rax
    rbx = v4102;

    // 0x1805c7ad1: xor rbx, r9
    rbx = t20;

    // 0x1805c7ad4: imul rbx, r9
    rbx = t21;

    // 0x1805c7ad8: mov rcx, rbx
    rcx = v4191;

    // 0x1805c7adb: shr rcx, 0x3c
    rcx = t22;

    // 0x1805c7adf: mov r14, rbx
    r14 = v4191;

    // 0x1805c7ae2: shr r14, 0x20
    r14 = t23;

    // 0x1805c7ae6: shr r14, cl
    r14 = t24;

    // 0x1805c7ae9: xor r14, rbx
    r14 = t25;

    // 0x1805c7aec: imul r14, r9
    r14 = t26;

    // 0x1805c7af0: xor r14, rdx
    r14 = t27;

    // 0x1805c7afd: xor rax, r14
    rax = t28;

    // 0x1805c7b0a: mov rbx, r15
    rbx = v4180;

    // 0x1805c7b0d: xor rbx, r9
    rbx = t29;

    // 0x1805c7b10: imul rbx, r9
    rbx = t30;

    // 0x1805c7b14: mov rcx, rbx
    rcx = v4258;

    // 0x1805c7b17: shr rcx, 0x3c
    rcx = t31;

    // 0x1805c7b1b: mov r14, rbx
    r14 = v4258;

    // 0x1805c7b1e: shr r14, 0x20
    r14 = t32;

    // 0x1805c7b22: shr r14, cl
    r14 = t33;

    // 0x1805c7b25: or rax, rsi
    rax = t34;

    // 0x1805c7b28: mov rsi, rax
    rsi = v4287;

    // 0x1805c7b32: xor r14, rbx
    r14 = t35;

    // 0x1805c7b35: imul r14, r9
    r14 = t36;

    // 0x1805c7b39: xor r14, rdx
    r14 = t37;

    // 0x1805c7b6e: imul r10, r8
    r10 = v4007;

    // 0x1805c7b7e: xor rcx, r14
    rcx = t38;

    // 0x1805c7b81: sete al
    rax = t39;

    // 0x1805c7b8a: or rcx, rsi
    rcx = t40;

    // 0x1805c7b8d: setne al
    rax = t41;

    // 0x1805c7c5f: mov r15, r9
    r15 = v4765;

    // 0x1805c7c62: xor r15, r14
    r15 = v4772;

    // 0x1805c7c69: mov rcx, r15
    rcx = v4783;

    // 0x1805c7c70: mov rbx, r15
    rbx = v4783;

    // 0x1805c7c84: mov r13, r9
    r13 = v4765;

    // 0x1805c7c87: xor r13, r12
    r13 = v4812;

    // 0x1805c7c8e: mov rcx, r13
    rcx = v4823;

    // 0x1805c7c95: mov rdi, r13
    rdi = v4823;

    // 0x1805c7cbd: setne dl
    rdx = t42;

    // 0x1805c7cd0: mov r14, r9
    r14 = v4765;

    // 0x1805c7cd3: xor r14, rbx
    r14 = v4897;

    // 0x1805c7cda: mov rcx, r14
    rcx = v4908;

    // 0x1805c7ce1: mov r15, r14
    r15 = v4908;

    // 0x1805c7d15: mov r14, r9
    r14 = v4765;

    // 0x1805c7d18: xor r14, rbx
    r14 = v4971;

    // 0x1805c7d1f: mov rcx, r14
    rcx = v4982;

    // 0x1805c7d26: mov r15, r14
    r15 = v4982;

    // 0x1805c7d37: mov r11, qword ptr [rbp - 0x38]
    r11 = v4037;

    // 0x1805c7de7: mov rax, qword ptr [rbp - 0x10]
    rax = v4746;

    // 0x1805c7df4: mov rdi, rax
    rdi = v5272;

    // 0x1805c7e12: mov r9, rcx
    r9 = v5276;

    // 0x1805c7eeb: mov r9, qword ptr [rbp - 0x50]
    r9 = v3113;

    // 0x1805c7eef: mov rdx, r9
    rdx = v5688;

    // 0x1805c7ef2: xor rdx, rdi
    rdx = t43;

    // 0x1805c7ef5: imul rdx, rdi
    rdx = t44;

    // 0x1805c7ef9: mov rcx, rdx
    rcx = v5699;

    // 0x1805c7efc: shr rcx, 0x3c
    rcx = t45;

    // 0x1805c7f00: mov rsi, rdx
    rsi = v5699;

    // 0x1805c7f03: shr rsi, 0x20
    rsi = t46;

    // 0x1805c7f07: shr rsi, cl
    rsi = t47;

    // 0x1805c7f0a: xor rsi, rdx
    rsi = t48;

    // 0x1805c7f17: mov r10, r9
    r10 = v5688;

    // 0x1805c7f1a: xor r10, r8
    r10 = t49;

    // 0x1805c7f1d: imul r10, r8
    r10 = t50;

    // 0x1805c7f21: mov rcx, r10
    rcx = v5746;

    // 0x1805c7f24: shr rcx, 0x3c
    rcx = t51;

    // 0x1805c7f28: mov rdx, r10
    rdx = v5746;

    // 0x1805c7f2b: shr rdx, 0x20
    rdx = t52;

    // 0x1805c7f2f: shr rdx, cl
    rdx = t53;

    // 0x1805c7f32: imul rsi, rdi
    rsi = t54;

    // 0x1805c7f36: xor rdx, r10
    rdx = t55;

    // 0x1805c7f39: imul rdx, r8
    rdx = t56;

    // 0x1805c7f3d: xor rsi, rdx
    rsi = t57;

    // 0x1805c7f4a: mov r8, r9
    r8 = v5688;

    // 0x1805c7f4d: xor r8, rdi
    r8 = t58;

    // 0x1805c7f50: imul r8, rdi
    r8 = t59;

    // 0x1805c7f54: mov rcx, r8
    rcx = v5808;

    // 0x1805c7f57: shr rcx, 0x3c
    rcx = t60;

    // 0x1805c7f5b: mov r10, r8
    r10 = v5808;

    // 0x1805c7f5e: shr r10, 0x20
    r10 = t61;

    // 0x1805c7f62: shr r10, cl
    r10 = t62;

    // 0x1805c7f6f: xor rcx, rsi
    rcx = t63;

    // 0x1805c7f72: xor r10, r8
    r10 = t64;

    // 0x1805c7f75: imul r10, rdi
    r10 = t65;

    // 0x1805c7f79: xor r10, rdx
    r10 = t66;

    // 0x1805c7f86: xor rsi, r10
    rsi = t67;

    // 0x1805c7f89: or rsi, rcx
    rsi = t68;

    // 0x1805c7f96: mov r8, r9
    r8 = v5688;

    // 0x1805c7f99: mov r11, r9
    r11 = v5688;

    // 0x1805c7f9c: xor r8, rdi
    r8 = t69;

    // 0x1805c7f9f: imul r8, rdi
    r8 = t70;

    // 0x1805c7fa3: mov rcx, r8
    rcx = v5893;

    // 0x1805c7fa6: shr rcx, 0x3c
    rcx = t71;

    // 0x1805c7faa: mov r10, r8
    r10 = v5893;

    // 0x1805c7fad: shr r10, 0x20
    r10 = t72;

    // 0x1805c7fb1: shr r10, cl
    r10 = t73;

    // 0x1805c7fb4: xor r10, r8
    r10 = t74;

    // 0x1805c7fb7: imul r10, rdi
    r10 = t75;

    // 0x1805c7fbb: xor r10, rdx
    r10 = t76;

    // 0x1805c7fc8: xor rcx, r10
    rcx = t77;

    // 0x1805c7fd7: mov r8, qword ptr [rbp - 0x68]
    r8 = v4432;

    // 0x1805c7fec: mov r14, r8
    r14 = v5967;

    // 0x1805c7ff3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2848;

    // 0x1805c8023: add r8, rbx
    r8 = v6025;

    // 0x1805c8030: imul r8, rax
    r8 = v6027;

    // 0x1805c8034: mov r10, r8
    r10 = v6048;

    // 0x1805c803d: or rcx, rsi
    rcx = t78;

    // 0x1805c8040: sete al
    rax = t79;

    // 0x1805c8043: mov r9, rax
    r9 = v6079;

    // 0x1805c8050: mov rsi, r11
    rsi = v5884;

    // 0x1805c8053: xor rsi, rax
    rsi = t80;

    // 0x1805c8056: imul rsi, rax
    rsi = t81;

    // 0x1805c805a: mov rcx, rsi
    rcx = v6094;

    // 0x1805c805d: shr rcx, 0x3c
    rcx = t82;

    // 0x1805c8061: mov r8, rsi
    r8 = v6094;

    // 0x1805c8064: shr r8, 0x20
    r8 = t83;

    // 0x1805c8068: shr r8, cl
    r8 = t84;

    // 0x1805c806b: and r9d, r15d
    r9 = t85;

    // 0x1805c8072: xor r8, rsi
    r8 = t86;

    // 0x1805c8075: imul r8, rax
    r8 = t87;

    // 0x1805c8079: xor r8, rdx
    r8 = t88;

    // 0x1805c8086: add rdi, r8
    rdi = t89;

    // 0x1805c8093: imul r13, qword ptr [rbp - 0x60]
    r13 = t90;

    // 0x1805c80a2: mov rsi, r13
    rsi = v6172;

    // 0x1805c80a5: xor rsi, rdx
    rsi = t91;

    // 0x1805c80a8: imul rsi, rdx
    rsi = t92;

    // 0x1805c80ac: mov rcx, rsi
    rcx = v6187;

    // 0x1805c80af: shr rcx, 0x3c
    rcx = t93;

    // 0x1805c80b3: mov rax, rsi
    rax = v6187;

    // 0x1805c80b6: shr rax, 0x20
    rax = t94;

    // 0x1805c80ba: shr rax, cl
    rax = t95;

    // 0x1805c80c7: mov r15, r13
    r15 = v6172;

    // 0x1805c80ca: xor r15, r11
    r15 = t96;

    // 0x1805c80cd: imul r15, r11
    r15 = t97;

    // 0x1805c80d1: mov rcx, r15
    rcx = v6227;

    // 0x1805c80d4: shr rcx, 0x3c
    rcx = t98;

    // 0x1805c80d8: mov r12, r15
    r12 = v6227;

    // 0x1805c80db: shr r12, 0x20
    r12 = t99;

    // 0x1805c80df: shr r12, cl
    r12 = t100;

    // 0x1805c80e2: xor rax, rsi
    rax = t101;

    // 0x1805c80e5: imul rax, rdx
    rax = t102;

    // 0x1805c80e9: xor r12, r15
    r12 = t103;

    // 0x1805c80ec: imul r12, r11
    r12 = t104;

    // 0x1805c80f0: xor r12, rax
    r12 = t105;

    // 0x1805c80fd: xor rdx, r12
    rdx = t106;

    // 0x1805c810a: mov r11, r13
    r11 = v6172;

    // 0x1805c810d: xor r11, rsi
    r11 = t107;

    // 0x1805c8110: imul r11, rsi
    r11 = t108;

    // 0x1805c8114: mov rcx, r11
    rcx = v6305;

    // 0x1805c8117: shr rcx, 0x3c
    rcx = t109;

    // 0x1805c811b: mov r15, r11
    r15 = v6305;

    // 0x1805c811e: shr r15, 0x20
    r15 = t110;

    // 0x1805c8122: shr r15, cl
    r15 = t111;

    // 0x1805c8125: xor r15, r11
    r15 = t112;

    // 0x1805c8128: imul r15, rsi
    r15 = t113;

    // 0x1805c812c: xor r15, rax
    r15 = t114;

    // 0x1805c8139: xor r11, r15
    r11 = t115;

    // 0x1805c8146: mov r15, r13
    r15 = v6172;

    // 0x1805c8149: xor r15, rsi
    r15 = t116;

    // 0x1805c814c: imul r15, rsi
    r15 = t117;

    // 0x1805c8150: mov rcx, r15
    rcx = v6372;

    // 0x1805c8153: shr rcx, 0x3c
    rcx = t118;

    // 0x1805c8157: mov r12, r15
    r12 = v6372;

    // 0x1805c815a: shr r12, 0x20
    r12 = t119;

    // 0x1805c815e: shr r12, cl
    r12 = t120;

    // 0x1805c8161: or r11, rdx
    r11 = t121;

    // 0x1805c8164: xor r12, r15
    r12 = t122;

    // 0x1805c8167: imul r12, rsi
    r12 = t123;

    // 0x1805c816b: xor r12, rax
    r12 = t124;

    // 0x1805c8178: xor rcx, r12
    rcx = t125;

    // 0x1805c817e: add rdi, rbx
    rdi = t126;

    // 0x1805c8181: imul rdi, r9
    rdi = t127;

    // 0x1805c818c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2983;

    // 0x1805c8195: sub rbx, rdi
    rbx = t128;

    // 0x1805c81a2: add r10, rbx
    r10 = t129;

    // 0x1805c81af: imul r10, rdx
    r10 = v6487;

    // 0x1805c81b5: or rcx, r11
    rcx = t130;

    // 0x1805c81b8: sete dl
    rdx = t131;

    // 0x1805c81bb: mov rdi, rdx
    rdi = v6526;

    // 0x1805c81cc: mov r15, r13
    r15 = v6172;

    // 0x1805c81cf: xor r15, rdx
    r15 = t132;

    // 0x1805c81d2: imul r15, rdx
    r15 = t133;

    // 0x1805c81d6: mov rcx, r15
    rcx = v6545;

    // 0x1805c81d9: shr rcx, 0x3c
    rcx = t134;

    // 0x1805c81dd: mov r8, r15
    r8 = v6545;

    // 0x1805c81e0: shr r8, 0x20
    r8 = t135;

    // 0x1805c81e4: shr r8, cl
    r8 = t136;

    // 0x1805c81e7: and edi, esi
    rdi = t137;

    // 0x1805c81ed: xor r8, r15
    r8 = t138;

    // 0x1805c81f0: imul r8, rdx
    r8 = t139;

    // 0x1805c81f4: xor r8, rax
    r8 = t140;

    // 0x1805c81fe: lea rax, [rbx + r8]
    rax = t141;

    // 0x1805c8202: sub rax, r10
    rax = t142;

    // 0x1805c820f: add r15, rax
    r15 = t143;

    // 0x1805c8212: imul r15, rdi
    r15 = t144;

    // 0x1805c8216: lea rax, [r10 + r15]
    rax = t145;

    // 0x1805c8221: mov r12, rbx
    r12 = v6477;

    // 0x1805c8224: sub r12, rax
    r12 = t146;

    // 0x1805c8231: mov r11, qword ptr [rbp - 0x28]
    r11 = v3009;

    // 0x1805c8235: mov rax, r11
    rax = v6671;

    // 0x1805c8238: xor rax, rsi
    rax = t147;

    // 0x1805c823b: imul rax, rsi
    rax = t148;

    // 0x1805c823f: mov rcx, rax
    rcx = v6682;

    // 0x1805c8242: shr rcx, 0x3c
    rcx = t149;

    // 0x1805c8246: mov rdx, rax
    rdx = v6682;

    // 0x1805c8249: shr rdx, 0x20
    rdx = t150;

    // 0x1805c824d: shr rdx, cl
    rdx = t151;

    // 0x1805c825a: add r9, r12
    r9 = t152;

    // 0x1805c825d: xor rdx, rax
    rdx = t153;

    // 0x1805c8260: imul rdx, rsi
    rdx = t154;

    // 0x1805c826e: mov rsi, r11
    rsi = v6671;

    // 0x1805c8271: xor rsi, rax
    rsi = t155;

    // 0x1805c8274: imul rsi, rax
    rsi = t156;

    // 0x1805c8278: mov rcx, rsi
    rcx = v6743;

    // 0x1805c827b: shr rcx, 0x3c
    rcx = t157;

    // 0x1805c827f: mov r12, rsi
    r12 = v6743;

    // 0x1805c8282: shr r12, 0x20
    r12 = t158;

    // 0x1805c8286: shr r12, cl
    r12 = t159;

    // 0x1805c8289: xor r12, rsi
    r12 = t160;

    // 0x1805c828c: imul r12, rax
    r12 = t161;

    // 0x1805c8290: xor r12, rdx
    r12 = t162;

    // 0x1805c829d: mov rax, r11
    rax = v6671;

    // 0x1805c82a0: xor rax, rdi
    rax = t163;

    // 0x1805c82a3: imul rax, rdi
    rax = t164;

    // 0x1805c82a7: mov rcx, rax
    rcx = v6801;

    // 0x1805c82aa: shr rcx, 0x3c
    rcx = t165;

    // 0x1805c82ae: mov rsi, rax
    rsi = v6801;

    // 0x1805c82b1: shr rsi, 0x20
    rsi = t166;

    // 0x1805c82b5: shr rsi, cl
    rsi = t167;

    // 0x1805c82c2: xor rcx, r12
    rcx = t168;

    // 0x1805c82c5: xor rsi, rax
    rsi = t169;

    // 0x1805c82c8: imul rsi, rdi
    rsi = t170;

    // 0x1805c82cc: xor rsi, rdx
    rsi = t171;

    // 0x1805c82d9: xor r12, rsi
    r12 = t172;

    // 0x1805c82dc: or r12, rcx
    r12 = t173;

    // 0x1805c82e9: mov rsi, r11
    rsi = v6671;

    // 0x1805c82ec: xor rsi, rax
    rsi = t174;

    // 0x1805c82ef: imul rsi, rax
    rsi = t175;

    // 0x1805c82f3: mov rcx, rsi
    rcx = v6884;

    // 0x1805c82f6: shr rcx, 0x3c
    rcx = t176;

    // 0x1805c82fa: mov rdi, rsi
    rdi = v6884;

    // 0x1805c82fd: shr rdi, 0x20
    rdi = t177;

    // 0x1805c8301: shr rdi, cl
    rdi = t178;

    // 0x1805c8304: xor rdi, rsi
    rdi = t179;

    // 0x1805c8307: imul rdi, rax
    rdi = t180;

    // 0x1805c830b: xor rdi, rdx
    rdi = t181;

    // 0x1805c8318: xor rax, rdi
    rax = t182;

    // 0x1805c831b: mov r8, qword ptr [rbp - 8]
    r8 = v2820;

    // 0x1805c8322: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2964;

    // 0x1805c8330: imul r9, rcx
    r9 = v6713;

    // 0x1805c8334: or rax, r12
    rax = t183;

    // 0x1805c833c: sete al
    rax = t184;

    // 0x1805c833f: and eax, esi
    rax = t185;

    // 0x1805c8341: mov r12, rax
    r12 = v6982;

    // 0x1805c834e: mov rsi, r11
    rsi = v6671;

    // 0x1805c8351: xor rsi, rax
    rsi = t186;

    // 0x1805c8354: imul rsi, rax
    rsi = t187;

    // 0x1805c8358: mov rcx, rsi
    rcx = v7002;

    // 0x1805c835b: shr rcx, 0x3c
    rcx = t188;

    // 0x1805c835f: mov rdi, rsi
    rdi = v7002;

    // 0x1805c8362: shr rdi, 0x20
    rdi = t189;

    // 0x1805c8366: shr rdi, cl
    rdi = t190;

    // 0x1805c8369: xor rdi, rsi
    rdi = t191;

    // 0x1805c836c: imul rdi, rax
    rdi = t192;

    // 0x1805c8370: xor rdi, rdx
    rdi = t193;

    // 0x1805c8373: add rdi, rbx
    rdi = t194;

    // 0x1805c8376: sub rdi, r10
    rdi = t195;

    // 0x1805c8379: sub rdi, r15
    rdi = t196;

    // 0x1805c837c: sub rdi, r9
    rdi = t197;

    // 0x1805c8389: add rax, rdi
    rax = t198;

    // 0x1805c838c: add r14, qword ptr [rbp - 0x128]
    r14 = v2996;

    // 0x1805c8397: add r14, qword ptr [rbp - 0x150]
    r14 = t199;

    // 0x1805c839e: add r14, qword ptr [rbp - 0x148]
    r14 = t200;

    // 0x1805c83a5: add r14, r9
    r14 = t201;

    // 0x1805c83b2: add rcx, r14
    rcx = t202;

    // 0x1805c83b9: imul rax, r12
    rax = t203;

    // 0x1805c83bd: add rcx, rax
    rcx = t204;

    // 0x1805c83c0: mov r9, rcx
    r9 = v7156;

    // 0x1805c83cc: mov cl, byte ptr [rbp - 0xb0]
    rcx = t205;

    // 0x1805c83d4: mov dl, byte ptr [rbp - 0x70]
    rdx = t206;

    // 0x1805c83d7: or dl, cl
    rdx = t206;

    // 0x1805c83d9: and dl, al
    rdx = t207;

    // 0x1805c83db: mov ecx, edx
    rcx = t208;

    // 0x1805c83dd: mov rax, qword ptr [rbp - 0x20]
    rax = v3482;

    // 0x1805c83e1: sub r11, rax
    r11 = t209;

    // 0x1805c83e4: mov rdx, r12
    rdx = v6989;

    // 0x1805c83e7: mov r10, qword ptr [rbp - 0x58]
    r10 = v6953;

    // 0x1805c83eb: or rdx, r10
    rdx = t210;

    // 0x1805c83f2: movzx ecx, cl
    rcx = t211;

    // 0x1805c83f5: or rcx, rdx
    rcx = t212;

    // 0x1805c83ff: imul r11, rcx
    r11 = t213;

    // 0x1805c8403: add r11, rax
    r11 = t214;

    // 0x1805c8406: mov r8, r11
    r8 = v7267;

    // 0x1805c8409: mov rax, qword ptr [rbp - 0x160]
    rax = v5327;

    // 0x1805c8417: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5272;

    // 0x1805c844b: mov rdi, rsi
    rdi = v7368;

    // 0x1805c8452: or rax, rdi
    rax = v7323;

    // 0x1805c8487: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x1805c84ae: or rdx, rax
    rdx = v7516;

    // 0x1805c84c3: mov r15, qword ptr [rbp - 0x68]
    r15 = v5967;

    // 0x1805c84c7: mov rax, r15
    rax = v7555;

    // 0x1805c84e0: add rcx, rdi
    rcx = v7551;

    // 0x1805c84e3: mov r12, qword ptr [rbp - 0x38]
    r12 = v6124;

    // 0x1805c84e7: or r12, qword ptr [rbp - 0x158]
    r12 = t215;

    // 0x1805c84f6: add rax, rdx
    rax = v7588;

    // 0x1805c8503: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3022;

    // 0x1805c850a: imul rdi, rdx
    rdi = t216;

    // 0x1805c850e: add rdx, rax
    rdx = t217;

    // 0x1805c8511: mov rsi, rdx
    rsi = v7612;

    // 0x1805c8514: imul rsi, r12
    rsi = t218;

    // 0x1805c851c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6575;

    // 0x1805c8520: or r11, qword ptr [rbp - 0x100]
    r11 = t219;

    // 0x1805c8527: add rdi, rax
    rdi = t220;

    // 0x1805c852a: sub rdi, rsi
    rdi = t221;

    // 0x1805c852d: imul rdi, r11
    rdi = t222;

    // 0x1805c8531: sub rdx, rsi
    rdx = t223;

    // 0x1805c8534: sub rdx, rdi
    rdx = t224;

    // 0x1805c8537: add rax, qword ptr [rbp - 0x130]
    rax = t225;

    // 0x1805c853e: sub rax, rsi
    rax = t226;

    // 0x1805c8541: add rsi, rcx
    rsi = t227;

    // 0x1805c8544: sub rax, rdi
    rax = t228;

    // 0x1805c8547: add rsi, rdi
    rsi = t229;

    // 0x1805c854a: imul rax, r10
    rax = v7706;

    // 0x1805c854e: mov r9, r10
    r9 = v7221;

    // 0x1805c8551: sub rdx, rax
    rdx = t230;

    // 0x1805c8554: add rsi, rax
    rsi = t231;

    // 0x1805c8557: mov r10, qword ptr [rbp - 0x30]
    r10 = v6989;

    // 0x1805c855b: imul rdx, r10
    rdx = t232;

    // 0x1805c855f: add rsi, rdx
    rsi = t233;

    // 0x1805c8566: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3048;

    // 0x1805c856a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4347;

    // 0x1805c8571: add rdx, rdi
    rdx = t234;

    // 0x1805c857e: sete al
    rax = t235;

    // 0x1805c8581: mov r8, qword ptr [rbp - 0x48]
    r8 = v4405;

    // 0x1805c8585: and r8d, eax
    r8 = t236;

    // 0x1805c85a8: or r8, r12
    r8 = t237;

    // 0x1805c85af: or r8, rax
    r8 = t238;

    // 0x1805c85b2: mov rax, r8
    rax = v7858;

    // 0x1805c85b9: imul rax, rdx
    rax = t239;

    // 0x1805c85bd: add r13, rdi
    r13 = t240;

    // 0x1805c85c0: sub r13, rax
    r13 = t241;

    // 0x1805c85c7: imul r13, r11
    r13 = t242;

    // 0x1805c85cb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3984;

    // 0x1805c85d2: add rcx, rdi
    rcx = v7771;

    // 0x1805c85d5: sub rcx, rax
    rcx = t243;

    // 0x1805c85d8: sub rcx, r13
    rcx = t244;

    // 0x1805c85db: sub rdx, rax
    rdx = t245;

    // 0x1805c85de: sub rdx, r13
    rdx = t246;

    // 0x1805c85e1: add rax, rbx
    rax = t247;

    // 0x1805c85e8: add rax, r13
    rax = t248;

    // 0x1805c85eb: imul rcx, r9
    rcx = v7931;

    // 0x1805c85ef: sub rdx, rcx
    rdx = t249;

    // 0x1805c85f2: add rax, rcx
    rax = t250;

    // 0x1805c85f5: mov rcx, rdx
    rcx = v7986;

    // 0x1805c85f8: imul rcx, r10
    rcx = t251;

    // 0x1805c85fc: add rax, rcx
    rax = t252;

    // 0x1805c860d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3061;

    // 0x1805c8614: imul rdx, rax
    rdx = t253;

    // 0x1805c8618: add rax, rdi
    rax = t254;

    // 0x1805c861b: imul r8, rax
    r8 = t255;

    // 0x1805c861f: add rdx, rdi
    rdx = t256;

    // 0x1805c8622: sub rdx, r8
    rdx = t257;

    // 0x1805c8625: imul rdx, r11
    rdx = t258;

    // 0x1805c8629: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3152;

    // 0x1805c8630: add rsi, rdi
    rsi = t259;

    // 0x1805c8633: sub rsi, r8
    rsi = t260;

    // 0x1805c8636: sub rsi, rdx
    rsi = t261;

    // 0x1805c8639: sub rax, r8
    rax = t262;

    // 0x1805c863c: sub rax, rdx
    rax = t263;

    // 0x1805c863f: add r8, rbx
    r8 = t264;

    // 0x1805c8642: add r8, rdx
    r8 = t265;

    // 0x1805c8645: imul rsi, r9
    rsi = v8085;

    // 0x1805c8649: sub rax, rsi
    rax = t266;

    // 0x1805c864c: add r8, rsi
    r8 = t267;

    // 0x1805c864f: imul rax, r10
    rax = t268;

    // 0x1805c8653: add r8, rax
    r8 = t269;

    // 0x1805c866a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4765;

    // 0x1805c8675: mov r10, r15
    r10 = v7555;

    // 0x1805c868e: add rcx, rax
    rcx = v8179;

    // 0x1805c86d2: imul rdx, rcx
    rdx = v8239;

    // 0x1805c8719: mov rax, qword ptr [rbp - 0xd0]
    rax = v3100;

    // 0x1805c8720: imul rbx, rax
    rbx = t270;

    // 0x1805c8724: lea r12, [rax + r13]
    r12 = t271;

    // 0x1805c8728: sub r12, r9
    r12 = v8335;

    // 0x1805c8735: add r12, rax
    r12 = t272;

    // 0x1805c8742: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7840;

    // 0x1805c8746: mov r11, qword ptr [rbp - 0x100]
    r11 = v6495;

    // 0x1805c874d: or rdx, r11
    rdx = t273;

    // 0x1805c8750: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6575;

    // 0x1805c8754: or rdx, rsi
    rdx = t274;

    // 0x1805c8757: or rdx, qword ptr [rbp - 0x20]
    rdx = t275;

    // 0x1805c875b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3165;

    // 0x1805c8762: lea r8, [rdi + r15]
    r8 = v7771;

    // 0x1805c8774: add r15, rdi
    r15 = v7771;

    // 0x1805c8777: add r15, qword ptr [rbp - 0xc8]
    r15 = v8423;

    // 0x1805c8790: mov rdi, r12
    rdi = v8347;

    // 0x1805c8793: mov r12, qword ptr [rbp - 0x38]
    r12 = v7581;

    // 0x1805c8797: imul rdi, r12
    rdi = t276;

    // 0x1805c879f: mov rcx, rbx
    rcx = v8331;

    // 0x1805c87a2: add rcx, r13
    rcx = v8470;

    // 0x1805c87ac: sub rcx, r9
    rcx = v8472;

    // 0x1805c87af: sub rcx, rdi
    rcx = t277;

    // 0x1805c87b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7639;

    // 0x1805c87b6: imul rcx, rbx
    rcx = t278;

    // 0x1805c87c1: add r13, qword ptr [rbp - 0x50]
    r13 = v3113;

    // 0x1805c87c5: sub r13, r9
    r13 = v8524;

    // 0x1805c87c8: sub r13, rdi
    r13 = t279;

    // 0x1805c87cb: sub r13, rcx
    r13 = t280;

    // 0x1805c87ce: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6953;

    // 0x1805c87d2: imul r13, rdi
    r13 = v8548;

    // 0x1805c87d6: imul rdx, r8
    rdx = t281;

    // 0x1805c87de: sub r15, rdx
    r15 = t282;

    // 0x1805c87e1: imul r15, rdi
    r15 = v8577;

    // 0x1805c87ec: mov r8, qword ptr [rbp - 0x68]
    r8 = v5967;

    // 0x1805c87fe: add rdx, rax
    rdx = v8606;

    // 0x1805c8801: imul rdx, r12
    rdx = t283;

    // 0x1805c880c: mov r9, r12
    r9 = v8453;

    // 0x1805c880f: sub rax, rdx
    rax = t284;

    // 0x1805c881c: add rdx, rax
    rdx = t285;

    // 0x1805c881f: imul rdx, rbx
    rdx = t286;

    // 0x1805c882a: sub rax, rdx
    rax = t287;

    // 0x1805c883b: add rdx, rax
    rdx = t288;

    // 0x1805c883e: imul rdx, rdi
    rdx = v8687;

    // 0x1805c8849: mov rdx, rdi
    rdx = v8556;

    // 0x1805c884f: add r14, qword ptr [rbp - 0x1b0]
    r14 = v3074;

    // 0x1805c8864: add r10, r14
    r10 = v8719;

    // 0x1805c8867: or rdx, qword ptr [rbp - 0x30]
    rdx = t289;

    // 0x1805c886b: or rdx, r12
    rdx = t290;

    // 0x1805c886e: or rdx, rsi
    rdx = t291;

    // 0x1805c8875: add r10, qword ptr [rbp - 0xc0]
    r10 = v8197;

    // 0x1805c887c: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x1805c8894: mov rax, qword ptr [rbp - 0x1c8]
    rax = v2805;

    // 0x1805c889b: imul rbx, rax
    rbx = t292;

    // 0x1805c88ac: imul r10, rax
    r10 = t293;

    // 0x1805c88b0: mov rax, qword ptr [rbp - 0x1c0]
    rax = v2919;

    // 0x1805c88b7: imul rax, r12
    rax = t294;

    // 0x1805c88bb: add rbx, rax
    rbx = t295;

    // 0x1805c88be: sub r10, rax
    r10 = t296;

    // 0x1805c88cf: mov r11, qword ptr [rbp - 0x120]
    r11 = v3035;

    // 0x1805c88d6: mov r14, r11
    r14 = v8839;

    // 0x1805c88d9: mov r12, qword ptr [rbp - 0x128]
    r12 = v2996;

    // 0x1805c88f7: mov rax, qword ptr [rbp - 0x40]
    rax = v6006;

    // 0x1805c8903: or r8, r9
    r8 = v8631;

    // 0x1805c8910: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3087;

    // 0x1805c8917: add rsi, r14
    rsi = t297;

    // 0x1805c891a: mov r9, qword ptr [rbp - 0x188]
    r9 = v3738;

    // 0x1805c8936: add rsi, r14
    rsi = t298;

    // 0x1805c8939: imul r8, rsi
    r8 = t299;

    // 0x1805c893d: sub r14, r8
    r14 = t300;

    // 0x1805c8940: add r9, r14
    r9 = t301;

    // 0x1805c8943: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3113;

    // 0x1805c8947: add rdi, qword ptr [rbp - 0x108]
    rdi = t302;

    // 0x1805c8952: mov rax, qword ptr [rbp - 0xe8]
    rax = v3191;

    // 0x1805c8959: mov r14, qword ptr [rbp - 0x110]
    r14 = v3984;

    // 0x1805c8960: sub rax, r14
    rax = v8976;

    // 0x1805c8967: add rax, r14
    rax = v8978;

    // 0x1805c8971: mov rdx, r12
    rdx = v8843;

    // 0x1805c8977: sub r14, r15
    r14 = v9013;

    // 0x1805c8987: mov r12, rcx
    r12 = v9031;

    // 0x1805c8998: add r15, rdx
    r15 = v9011;

    // 0x1805c89a1: mov r14, rdx
    r14 = v9058;

    // 0x1805c89b1: mov rax, qword ptr [rbp - 0x28]
    rax = v7639;

    // 0x1805c89b5: imul r9, rax
    r9 = t303;

    // 0x1805c89b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7858;

    // 0x1805c89bd: imul rcx, rdi
    rcx = t304;

    // 0x1805c89c5: mov r11, qword ptr [rbp - 0x180]
    r11 = v4366;

    // 0x1805c89cc: sub r11, rcx
    r11 = t305;

    // 0x1805c89cf: imul r11, rax
    r11 = t306;

    // 0x1805c89d3: imul r12, rax
    r12 = t307;

    // 0x1805c89db: imul rdx, rax
    rdx = t308;

    // 0x1805c89df: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7223;

    // 0x1805c89e3: or rax, rdi
    rax = t309;

    // 0x1805c89e6: imul r10, rax
    r10 = t310;

    // 0x1805c89ea: add r10, rbx
    r10 = t311;

    // 0x1805c89ed: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1805c8a0e: sub rsi, r9
    rsi = t312;

    // 0x1805c8a11: sub rsi, r8
    rsi = t313;

    // 0x1805c8a14: add r8, rax
    r8 = t314;

    // 0x1805c8a17: add r8, r9
    r8 = t315;

    // 0x1805c8a24: add rax, r8
    rax = t316;

    // 0x1805c8a27: imul rsi, rdi
    rsi = t317;

    // 0x1805c8a2b: add rax, rsi
    rax = t318;

    // 0x1805c8a48: add rax, qword ptr [rbp - 0x88]
    rax = v9249;

    // 0x1805c8a4f: mov r8, qword ptr [rbp - 0x98]
    r8 = v8347;

    // 0x1805c8a56: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8455;

    // 0x1805c8a5a: sub r8, rcx
    r8 = t319;

    // 0x1805c8a5d: add rax, rcx
    rax = t320;

    // 0x1805c8a60: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8509;

    // 0x1805c8a67: sub r8, rcx
    r8 = t321;

    // 0x1805c8a6a: add rax, rcx
    rax = t322;

    // 0x1805c8a6d: sub r8, r13
    r8 = t323;

    // 0x1805c8a70: add rax, r13
    rax = t324;

    // 0x1805c8a7d: add rcx, rax
    rcx = t325;

    // 0x1805c8a80: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6989;

    // 0x1805c8a84: imul r8, rsi
    r8 = t326;

    // 0x1805c8a88: add rcx, r8
    rcx = t327;

    // 0x1805c8a93: mov rax, qword ptr [rbp - 0x50]
    rax = v8957;

    // 0x1805c8a97: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9094;

    // 0x1805c8a9b: sub rax, rcx
    rax = t328;

    // 0x1805c8a9e: sub rax, r11
    rax = t329;

    // 0x1805c8aa1: imul rax, rdi
    rax = t330;

    // 0x1805c8aa5: mov r8, qword ptr [rbp - 0x60]
    r8 = v7810;

    // 0x1805c8aa9: add rcx, r8
    rcx = t331;

    // 0x1805c8aac: add rcx, r11
    rcx = t332;

    // 0x1805c8aaf: add rcx, rax
    rcx = t333;

    // 0x1805c8aba: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3126;

    // 0x1805c8ac1: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3610;

    // 0x1805c8acb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7245;

    // 0x1805c8ad2: imul rax, rdi
    rax = t334;

    // 0x1805c8ad6: add rax, rcx
    rax = t335;

    // 0x1805c8ae1: mov rax, qword ptr [rbp - 0x190]
    rax = v3139;

    // 0x1805c8ae8: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3546;

    // 0x1805c8aef: sub rax, rcx
    rax = t336;

    // 0x1805c8af2: imul rax, rdi
    rax = t337;

    // 0x1805c8af6: add rax, rcx
    rax = t338;

    // 0x1805c8b01: mov rax, qword ptr [rbp - 0x138]
    rax = v3152;

    // 0x1805c8b08: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3674;

    // 0x1805c8b0f: sub rax, rcx
    rax = t339;

    // 0x1805c8b12: imul rax, rdi
    rax = t340;

    // 0x1805c8b16: add rax, rcx
    rax = t341;

    // 0x1805c8b21: mov rax, qword ptr [rbp - 0x48]
    rax = v8562;

    // 0x1805c8b25: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8403;

    // 0x1805c8b2c: sub rcx, rax
    rcx = t342;

    // 0x1805c8b2f: add rax, r8
    rax = t343;

    // 0x1805c8b32: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8585;

    // 0x1805c8b39: sub rcx, r8
    rcx = t344;

    // 0x1805c8b3c: add rax, r8
    rax = t345;

    // 0x1805c8b3f: imul rcx, rsi
    rcx = t346;

    // 0x1805c8b43: add rax, rcx
    rax = t347;

    // 0x1805c8b4e: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3178;

    // 0x1805c8b55: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3418;

    // 0x1805c8b5c: sub rax, rcx
    rax = t348;

    // 0x1805c8b5f: imul rax, rdi
    rax = t349;

    // 0x1805c8b63: add rax, rcx
    rax = t350;

    // 0x1805c8b6e: mov rax, qword ptr [rbp - 0xe8]
    rax = v8992;

    // 0x1805c8b8a: add rax, qword ptr [rbp - 8]
    rax = t351;

    // 0x1805c8b96: add rdx, r14
    rdx = t352;

    // 0x1805c8ba3: lea rcx, [rax + rdx]
    rcx = t353;

    // 0x1805c8ba7: add rcx, 0x426aa
    rcx = t354;

    // 0x1805c8bc0: add rcx, qword ptr [rbp - 0x178]
    rcx = t355;

    // 0x1805c8bc7: imul rcx, qword ptr [rbp - 0x18]
    rcx = t356;

    // 0x1805c8bcf: add r14, rcx
    r14 = t357;

    // 0x1805c8bda: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8695;

    // 0x1805c8be1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8666;

    // 0x1805c8be5: sub rcx, rdx
    rcx = t358;

    // 0x1805c8bf2: add rax, rcx
    rax = t359;

    // 0x1805c8bf5: imul rax, rsi
    rax = t360;

    // 0x1805c8bf9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8877;

    // 0x1805c8bfd: add rcx, qword ptr [rbp - 0x120]
    rcx = v3035;

    // 0x1805c8c04: add rcx, qword ptr [rbp - 0xd0]
    rcx = t361;

    // 0x1805c8c0b: add rcx, qword ptr [rbp - 0xc8]
    rcx = t362;

    // 0x1805c8c12: add rcx, rdx
    rcx = t363;

    // 0x1805c8c15: add rcx, rax
    rcx = t364;

    // 0x1805c8c22: add rax, rcx
    rax = t365;

    // 0x1805c8c25: add rax, qword ptr [rbp - 0x78]
    rax = t366;

    // 0x1805c8c30: pop rbp
    rbp = v2057;

    // 0x1803ed62f: mov rsp, r12
    rsp = v9163;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7275;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7750;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8008;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8149;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8766;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9155;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9228;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9331;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9392;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9429;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9464;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9499;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9560;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9595;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9614;

    // 0x180019c50: mov r15, r8
    r15 = v9846;

    // 0x180019c53: mov rbp, rdx
    rbp = v9856;

    // 0x180019c56: mov rsi, rcx
    rsi = v9854;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5013;

    // 0x180019c6b: mov rdi, r9
    rdi = v9868;

    // 0x180019c6e: imul rdi, rdx
    rdi = t367;

    // 0x180019c72: mov r8, rdi
    r8 = v10034;

    // 0x180019c75: shr r8, 0x20
    r8 = t368;

    // 0x180019c79: mov rcx, rdi
    rcx = v10034;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t369;

    // 0x180019c80: shr r8, cl
    r8 = t370;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10073;

    // 0x180019c97: sub rcx, r12
    rcx = v10075;

    // 0x180019ca3: xor rdi, r8
    rdi = t371;

    // 0x180019ca6: imul rdi, rdx
    rdi = t372;

    // 0x180019caa: xor rdi, r9
    rdi = t373;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10071;

    // 0x180019cb8: sub rcx, r13
    rcx = v10125;

    // 0x180019cc4: sub rax, r13
    rax = v10073;

    // 0x180019cd1: imul rcx, rdi
    rcx = t374;

    // 0x180019cdf: xor r15, rcx
    r15 = t375;

    // 0x180019ce7: mov rbp, rax
    rbp = v10148;

    // 0x180019cea: mov ecx, r15d
    rcx = t376;

    // 0x180019cfa: imul rcx, rdi
    rcx = t377;

    // 0x180019d08: xor rdx, rcx
    rdx = t378;

    // 0x180019d0b: mov rcx, rdx
    rcx = v10202;

    // 0x180019d0e: xor rcx, rbp
    rcx = v10209;

    // 0x180019d11: add rbp, rax
    rbp = v10148;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v10146;

    // 0x180019d23: cmova rbp, rdx
    rbp = t379;

    // 0x180019d31: imul rax, rdi
    rax = t380;

    // 0x180019d44: xor rcx, r9
    rcx = t381;

    // 0x180019d47: xor rcx, rax
    rcx = t382;

    // 0x180019d54: imul rax, rdi
    rax = t383;

    // 0x180019d5f: sub r8, rax
    r8 = t384;

    // 0x180019d62: mov rdx, rbp
    rdx = v10255;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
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
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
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
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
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
    *(uint8_t*)0x7fff001feebf = t406;
    *(uint8_t*)0x7fff001feebe = t407;
    *(uint8_t*)0x7fff001feebd = t408;
    *(uint8_t*)0x7fff001feebc = t409;
    *(uint8_t*)0x7fff001feebb = t410;
    *(uint8_t*)0x7fff001feeba = t411;
    *(uint8_t*)0x7fff001feeb9 = t412;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t413;
    *(uint8_t*)0x7fff001feec6 = t414;
    *(uint8_t*)0x7fff001feec5 = t415;
    *(uint8_t*)0x7fff001feec4 = t416;
    *(uint8_t*)0x7fff001feec3 = t417;
    *(uint8_t*)0x7fff001feec2 = t418;
    *(uint8_t*)0x7fff001feec1 = t419;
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
    *(uint8_t*)0x7fff001feee7 = t420;
    *(uint8_t*)0x7fff001feee6 = t421;
    *(uint8_t*)0x7fff001feee5 = t422;
    *(uint8_t*)0x7fff001feee4 = t423;
    *(uint8_t*)0x7fff001feee3 = t424;
    *(uint8_t*)0x7fff001feee2 = t425;
    *(uint8_t*)0x7fff001feee1 = t426;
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
    *(uint8_t*)0x7fff001feeff = t427;
    *(uint8_t*)0x7fff001feefe = t428;
    *(uint8_t*)0x7fff001feefd = t429;
    *(uint8_t*)0x7fff001feefc = t430;
    *(uint8_t*)0x7fff001feefb = t431;
    *(uint8_t*)0x7fff001feefa = t432;
    *(uint8_t*)0x7fff001feef9 = t433;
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
    *(uint8_t*)0x7fff001fef0f = t434;
    *(uint8_t*)0x7fff001fef0e = t435;
    *(uint8_t*)0x7fff001fef0d = t436;
    *(uint8_t*)0x7fff001fef0c = t437;
    *(uint8_t*)0x7fff001fef0b = t438;
    *(uint8_t*)0x7fff001fef0a = t439;
    *(uint8_t*)0x7fff001fef09 = t440;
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
    *(uint8_t*)0x7fff001fef37 = t441;
    *(uint8_t*)0x7fff001fef36 = t442;
    *(uint8_t*)0x7fff001fef35 = t443;
    *(uint8_t*)0x7fff001fef34 = t444;
    *(uint8_t*)0x7fff001fef33 = t445;
    *(uint8_t*)0x7fff001fef32 = t446;
    *(uint8_t*)0x7fff001fef31 = t447;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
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
    *(uint8_t*)0x7fff001fef7f = t455;
    *(uint8_t*)0x7fff001fef7e = t456;
    *(uint8_t*)0x7fff001fef7d = t457;
    *(uint8_t*)0x7fff001fef7c = t458;
    *(uint8_t*)0x7fff001fef7b = t459;
    *(uint8_t*)0x7fff001fef7a = t460;
    *(uint8_t*)0x7fff001fef79 = t461;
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
    *(uint8_t*)0x7fff001fefbf = t462;
    *(uint8_t*)0x7fff001fefbe = t463;
    *(uint8_t*)0x7fff001fefbd = t464;
    *(uint8_t*)0x7fff001fefbc = t465;
    *(uint8_t*)0x7fff001fefbb = t466;
    *(uint8_t*)0x7fff001fefba = t467;
    *(uint8_t*)0x7fff001fefb9 = t468;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ef09f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ea5315: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ea5323: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ea5338: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805c7573: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805c7586: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t469;
    *(uint8_t*)0x7fff001fec6e = t470;
    *(uint8_t*)0x7fff001fec6d = t471;
    *(uint8_t*)0x7fff001fec6c = t472;
    *(uint8_t*)0x7fff001fec6b = t473;
    *(uint8_t*)0x7fff001fec6a = t474;
    *(uint8_t*)0x7fff001fec69 = t475;
    *(uint64_t*)0x7fff001fec68 = v2805;

    // 0x1805c75b6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99e1b2464fc69740;

    // 0x1805c75c0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x1805c7601: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t476;
    *(uint8_t*)0x7fff001fec76 = t477;
    *(uint8_t*)0x7fff001fec75 = t478;
    *(uint8_t*)0x7fff001fec74 = t479;
    *(uint8_t*)0x7fff001fec73 = t480;
    *(uint8_t*)0x7fff001fec72 = t481;
    *(uint8_t*)0x7fff001fec71 = t482;
    *(uint64_t*)0x7fff001fec70 = v2919;

    // 0x1805c7621: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xcf365e545ebb64c;

    // 0x1805c7634: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x76c6b53509570422;

    // 0x1805c763b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2983;

    // 0x1805c7643: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xcb;
    *(uint8_t*)0x7fff001fed0e = 0x3b;
    *(uint8_t*)0x7fff001fed0d = 0xf2;
    *(uint8_t*)0x7fff001fed0c = 0x48;
    *(uint8_t*)0x7fff001fed0b = 0x78;
    *(uint8_t*)0x7fff001fed0a = 0x10;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v2996;

    // 0x1805c764f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v3009;

    // 0x1805c7658: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t490;
    *(uint8_t*)0x7fff001fed7e = t491;
    *(uint8_t*)0x7fff001fed7d = t492;
    *(uint8_t*)0x7fff001fed7c = t493;
    *(uint8_t*)0x7fff001fed7b = t494;
    *(uint8_t*)0x7fff001fed7a = t495;
    *(uint8_t*)0x7fff001fed79 = t496;
    *(uint64_t*)0x7fff001fed78 = v3022;

    // 0x1805c7664: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3035;

    // 0x1805c7670: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v3048;

    // 0x1805c767c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t504;
    *(uint8_t*)0x7fff001fed76 = t505;
    *(uint8_t*)0x7fff001fed75 = t506;
    *(uint8_t*)0x7fff001fed74 = t507;
    *(uint8_t*)0x7fff001fed73 = t508;
    *(uint8_t*)0x7fff001fed72 = t509;
    *(uint8_t*)0x7fff001fed71 = t510;
    *(uint64_t*)0x7fff001fed70 = v3061;

    // 0x1805c768b: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3074;

    // 0x1805c769a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t511;
    *(uint8_t*)0x7fff001fed06 = t512;
    *(uint8_t*)0x7fff001fed05 = t513;
    *(uint8_t*)0x7fff001fed04 = t514;
    *(uint8_t*)0x7fff001fed03 = t515;
    *(uint8_t*)0x7fff001fed02 = t516;
    *(uint8_t*)0x7fff001fed01 = t517;
    *(uint64_t*)0x7fff001fed00 = v3087;

    // 0x1805c76a9: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t518;
    *(uint8_t*)0x7fff001fed66 = t519;
    *(uint8_t*)0x7fff001fed65 = t520;
    *(uint8_t*)0x7fff001fed64 = t521;
    *(uint8_t*)0x7fff001fed63 = t522;
    *(uint8_t*)0x7fff001fed62 = t523;
    *(uint8_t*)0x7fff001fed61 = t524;
    *(uint64_t*)0x7fff001fed60 = v3100;

    // 0x1805c76b8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v3113;

    // 0x1805c76c4: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v3126;

    // 0x1805c76d3: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = t532;
    *(uint8_t*)0x7fff001feca6 = t533;
    *(uint8_t*)0x7fff001feca5 = t534;
    *(uint8_t*)0x7fff001feca4 = t535;
    *(uint8_t*)0x7fff001feca3 = t536;
    *(uint8_t*)0x7fff001feca2 = t537;
    *(uint8_t*)0x7fff001feca1 = t538;
    *(uint64_t*)0x7fff001feca0 = v3139;

    // 0x1805c76e2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t539;
    *(uint8_t*)0x7fff001fecfe = t540;
    *(uint8_t*)0x7fff001fecfd = t541;
    *(uint8_t*)0x7fff001fecfc = t542;
    *(uint8_t*)0x7fff001fecfb = t543;
    *(uint8_t*)0x7fff001fecfa = t544;
    *(uint8_t*)0x7fff001fecf9 = t545;
    *(uint64_t*)0x7fff001fecf8 = v3152;

    // 0x1805c76f1: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3165;

    // 0x1805c7700: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t546;
    *(uint8_t*)0x7fff001fec5e = t547;
    *(uint8_t*)0x7fff001fec5d = t548;
    *(uint8_t*)0x7fff001fec5c = t549;
    *(uint8_t*)0x7fff001fec5b = t550;
    *(uint8_t*)0x7fff001fec5a = t551;
    *(uint8_t*)0x7fff001fec59 = t552;
    *(uint64_t*)0x7fff001fec58 = v3178;

    // 0x1805c770f: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3191;

    // 0x1805c7723: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805c7730: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x76c6b53509570421;

    // 0x1805c7787: mov qword ptr [r9 + rsi], r10
    *(uint8_t*)0x7fff001fecf7 = 0x57;
    *(uint8_t*)0x7fff001fecf6 = 0x98;
    *(uint8_t*)0x7fff001fecf5 = 0x90;
    *(uint8_t*)0x7fff001fecf4 = 0x2c;
    *(uint8_t*)0x7fff001fecf3 = 0xbe;
    *(uint8_t*)0x7fff001fecf2 = 0x2f;
    *(uint8_t*)0x7fff001fecf1 = 0x23;
    *(uint64_t*)0x7fff001fecf0 = v3293;

    // 0x1805c77fb: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x57;
    *(uint8_t*)0x7fff001fec7e = 0x98;
    *(uint8_t*)0x7fff001fec7d = 0x90;
    *(uint8_t*)0x7fff001fec7c = 0x2c;
    *(uint8_t*)0x7fff001fec7b = 0xbe;
    *(uint8_t*)0x7fff001fec7a = 0x2f;
    *(uint8_t*)0x7fff001fec79 = 0x23;
    *(uint64_t*)0x7fff001fec78 = v3418;

    // 0x1805c783a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3482;

    // 0x1805c7876: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x57;
    *(uint8_t*)0x7fff001fec8e = 0x98;
    *(uint8_t*)0x7fff001fec8d = 0x90;
    *(uint8_t*)0x7fff001fec8c = 0x2c;
    *(uint8_t*)0x7fff001fec8b = 0xbe;
    *(uint8_t*)0x7fff001fec8a = 0x2f;
    *(uint8_t*)0x7fff001fec89 = 0x23;
    *(uint64_t*)0x7fff001fec88 = v3546;

    // 0x1805c78b5: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x57;
    *(uint8_t*)0x7fff001fec96 = 0x98;
    *(uint8_t*)0x7fff001fec95 = 0x90;
    *(uint8_t*)0x7fff001fec94 = 0x2c;
    *(uint8_t*)0x7fff001fec93 = 0xbe;
    *(uint8_t*)0x7fff001fec92 = 0x2f;
    *(uint8_t*)0x7fff001fec91 = 0x23;
    *(uint64_t*)0x7fff001fec90 = v3610;

    // 0x1805c78f4: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x57;
    *(uint8_t*)0x7fff001fec9e = 0x98;
    *(uint8_t*)0x7fff001fec9d = 0x90;
    *(uint8_t*)0x7fff001fec9c = 0x2c;
    *(uint8_t*)0x7fff001fec9b = 0xbe;
    *(uint8_t*)0x7fff001fec9a = 0x2f;
    *(uint8_t*)0x7fff001fec99 = 0x23;
    *(uint64_t*)0x7fff001fec98 = v3674;

    // 0x1805c7933: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x57;
    *(uint8_t*)0x7fff001fecae = 0x98;
    *(uint8_t*)0x7fff001fecad = 0x90;
    *(uint8_t*)0x7fff001fecac = 0x2c;
    *(uint8_t*)0x7fff001fecab = 0xbe;
    *(uint8_t*)0x7fff001fecaa = 0x2f;
    *(uint8_t*)0x7fff001feca9 = 0x23;
    *(uint64_t*)0x7fff001feca8 = v3738;

    // 0x1805c794a: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x1805c7979: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3815;

    // 0x1805c7984: mov byte ptr [r9 + rdi], sil
    *(uint8_t*)0x7fff001ff02d = 0x0;

    // 0x1805c79fb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2964;

    // 0x1805c7a3d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x1805c7a4e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4037;

    // 0x1805c7b2b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t553;
    *(uint8_t*)0x7fff001fedae = t554;
    *(uint8_t*)0x7fff001fedad = t555;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint8_t*)0x7fff001fedab = t557;
    *(uint8_t*)0x7fff001fedaa = t558;
    *(uint8_t*)0x7fff001feda9 = t559;
    *(uint64_t*)0x7fff001feda8 = v4287;

    // 0x1805c7b49: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4327;

    // 0x1805c7b5d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x3c;
    *(uint8_t*)0x7fff001fed2e = 0x9d;
    *(uint8_t*)0x7fff001fed2d = 0xa3;
    *(uint8_t*)0x7fff001fed2c = 0x42;
    *(uint8_t*)0x7fff001fed2b = 0xde;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0x61;
    *(uint64_t*)0x7fff001fed28 = v4347;

    // 0x1805c7b67: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x94;
    *(uint8_t*)0x7fff001fecb6 = 0x36;
    *(uint8_t*)0x7fff001fecb5 = 0x33;
    *(uint8_t*)0x7fff001fecb4 = 0x6f;
    *(uint8_t*)0x7fff001fecb3 = 0x9c;
    *(uint8_t*)0x7fff001fecb2 = 0xb7;
    *(uint8_t*)0x7fff001fecb1 = 0x84;
    *(uint64_t*)0x7fff001fecb0 = v4366;

    // 0x1805c7b84: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4405;

    // 0x1805c7b90: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4432;

    // 0x1805c7bb9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3984;

    // 0x1805c7bc5: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7bce: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7be0: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1805c7bfe: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7c13: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7c1e: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7c4e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4746;

    // 0x1805c7cba: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1b422036b522b1ea;

    // 0x1805c7cff: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x94d7568d9dd6596e;

    // 0x1805c7d3b: mov qword ptr [r10 + rcx], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5013;

    // 0x1805c7d55: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xac5600022b82da37;

    // 0x1805c7d67: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4765;

    // 0x1805c7d75: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7d9b: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7da2: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5156;

    // 0x1805c7db0: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7dd9: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1805c7de1: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x1805c7df7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5272;

    // 0x1805c7e00: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x63;
    *(uint32_t*)0x7fff001fed40 = 0x63;

    // 0x1805c7e25: cmp r12w, ax
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x1805c7e47: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5327;

    // 0x1805c7e6b: cmp ebx, 0x201
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x1805c7e77: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x1805c7e84: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1805c7e98: cmp cx, 0xf
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c7eab: cmp r14w, di
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1805c7eb6: test esi, 0xff1
    *(bytes<0>*)<sym> = 0xff0;

    // 0x1805c7ec8: cmp r10w, 0xf
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1805c7edc: cmp di, dx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1805c7fd1: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1805c7fde: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5967;

    // 0x1805c800d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6006;

    // 0x1805c8029: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6035;

    // 0x1805c8037: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6048;

    // 0x1805c806b: and r9d, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x1805c806e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t561;
    *(uint8_t*)0x7fff001fedfe = t562;
    *(uint8_t*)0x7fff001fedfd = t563;
    *(uint8_t*)0x7fff001fedfc = t564;
    *(uint8_t*)0x7fff001fedfb = t565;
    *(uint8_t*)0x7fff001fedfa = t566;
    *(uint8_t*)0x7fff001fedf9 = t567;
    *(uint64_t*)0x7fff001fedf8 = v6124;

    // 0x1805c8185: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t568;
    *(uint8_t*)0x7fff001fece6 = t569;
    *(uint8_t*)0x7fff001fece5 = t570;
    *(uint8_t*)0x7fff001fece4 = t571;
    *(uint8_t*)0x7fff001fece3 = t572;
    *(uint8_t*)0x7fff001fece2 = t573;
    *(uint8_t*)0x7fff001fece1 = t574;
    *(uint64_t*)0x7fff001fece0 = v6451;

    // 0x1805c81a8: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6495;

    // 0x1805c81e7: and edi, esi
    *(bytes<0>*)<sym> = t575;

    // 0x1805c81e9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v6575;

    // 0x1805c81f7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t583;
    *(uint8_t*)0x7fff001fecbe = t584;
    *(uint8_t*)0x7fff001fecbd = t585;
    *(uint8_t*)0x7fff001fecbc = t586;
    *(uint8_t*)0x7fff001fecbb = t587;
    *(uint8_t*)0x7fff001fecba = t588;
    *(uint8_t*)0x7fff001fecb9 = t589;
    *(uint64_t*)0x7fff001fecb8 = v6604;

    // 0x1805c821a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t590;
    *(uint8_t*)0x7fff001fecee = t591;
    *(uint8_t*)0x7fff001feced = t592;
    *(uint8_t*)0x7fff001fecec = t593;
    *(uint8_t*)0x7fff001feceb = t594;
    *(uint8_t*)0x7fff001fecea = t595;
    *(uint8_t*)0x7fff001fece9 = t596;
    *(uint64_t*)0x7fff001fece8 = v6646;

    // 0x1805c832c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6953;

    // 0x1805c833f: and eax, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1805c83b5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t598;
    *(uint8_t*)0x7fff001fee06 = t599;
    *(uint8_t*)0x7fff001fee05 = t600;
    *(uint8_t*)0x7fff001fee04 = t601;
    *(uint8_t*)0x7fff001fee03 = t602;
    *(uint8_t*)0x7fff001fee02 = t603;
    *(uint8_t*)0x7fff001fee01 = t604;
    *(uint64_t*)0x7fff001fee00 = v6989;

    // 0x1805c83c3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t605;
    *(uint8_t*)0x7fff001fedbe = t606;
    *(uint8_t*)0x7fff001fedbd = t607;
    *(uint8_t*)0x7fff001fedbc = t608;
    *(uint8_t*)0x7fff001fedbb = t609;
    *(uint8_t*)0x7fff001fedba = t610;
    *(uint8_t*)0x7fff001fedb9 = t611;
    *(uint64_t*)0x7fff001fedb8 = v7156;

    // 0x1805c83db: mov ecx, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1805c83ee: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t613;
    *(uint8_t*)0x7fff001fedc6 = t614;
    *(uint8_t*)0x7fff001fedc5 = t615;
    *(uint8_t*)0x7fff001fedc4 = t616;
    *(uint8_t*)0x7fff001fedc3 = t617;
    *(uint8_t*)0x7fff001fedc2 = t618;
    *(uint8_t*)0x7fff001fedc1 = t619;
    *(uint64_t*)0x7fff001fedc0 = v7223;

    // 0x1805c83f2: movzx ecx, cl
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x1805c83f8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint8_t*)0x7fff001fed83 = t626;
    *(uint8_t*)0x7fff001fed82 = t627;
    *(uint8_t*)0x7fff001fed81 = t628;
    *(uint64_t*)0x7fff001fed80 = v7245;

    // 0x1805c843a: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xffff0040;

    // 0x1805c8442: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x1805c8464: cmp r11d, 0x63
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c8473: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c8485: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c848e: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v7164;

    // 0x1805c8494: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v7275;

    // 0x1805c8518: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t643;
    *(uint8_t*)0x7fff001fedfe = t644;
    *(uint8_t*)0x7fff001fedfd = t645;
    *(uint8_t*)0x7fff001fedfc = t646;
    *(uint8_t*)0x7fff001fedfb = t647;
    *(uint8_t*)0x7fff001fedfa = t648;
    *(uint8_t*)0x7fff001fedf9 = t649;
    *(uint64_t*)0x7fff001fedf8 = v7581;

    // 0x1805c8562: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t650;
    *(uint8_t*)0x7fff001fee7e = t651;
    *(uint8_t*)0x7fff001fee7d = t652;
    *(uint8_t*)0x7fff001fee7c = t653;
    *(uint8_t*)0x7fff001fee7b = t654;
    *(uint8_t*)0x7fff001fee7a = t655;
    *(uint8_t*)0x7fff001fee79 = t656;
    *(uint64_t*)0x7fff001fee78 = v7750;

    // 0x1805c8576: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v4287;

    // 0x1805c8585: and r8d, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1805c85a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7827;

    // 0x1805c85ab: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t658;
    *(uint8_t*)0x7fff001fedee = t659;
    *(uint8_t*)0x7fff001feded = t660;
    *(uint8_t*)0x7fff001fedec = t661;
    *(uint8_t*)0x7fff001fedeb = t662;
    *(uint8_t*)0x7fff001fedea = t663;
    *(uint8_t*)0x7fff001fede9 = t664;
    *(uint64_t*)0x7fff001fede8 = v7840;

    // 0x1805c85b5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t665;
    *(uint8_t*)0x7fff001fee26 = t666;
    *(uint8_t*)0x7fff001fee25 = t667;
    *(uint8_t*)0x7fff001fee24 = t668;
    *(uint8_t*)0x7fff001fee23 = t669;
    *(uint8_t*)0x7fff001fee22 = t670;
    *(uint8_t*)0x7fff001fee21 = t671;
    *(uint64_t*)0x7fff001fee20 = v7858;

    // 0x1805c85c3: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t672;
    *(uint8_t*)0x7fff001fee0e = t673;
    *(uint8_t*)0x7fff001fee0d = t674;
    *(uint8_t*)0x7fff001fee0c = t675;
    *(uint8_t*)0x7fff001fee0b = t676;
    *(uint8_t*)0x7fff001fee0a = t677;
    *(uint8_t*)0x7fff001fee09 = t678;
    *(uint64_t*)0x7fff001fee08 = v7639;

    // 0x1805c85e4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xc3;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0x5c;
    *(uint8_t*)0x7fff001fedd4 = 0xbd;
    *(uint8_t*)0x7fff001fedd3 = 0x21;
    *(uint8_t*)0x7fff001fedd2 = 0x77;
    *(uint8_t*)0x7fff001fedd1 = 0x9e;
    *(uint64_t*)0x7fff001fedd0 = v7810;

    // 0x1805c85ff: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t679;
    *(uint8_t*)0x7fff001feebe = t680;
    *(uint8_t*)0x7fff001feebd = t681;
    *(uint8_t*)0x7fff001feebc = t682;
    *(uint8_t*)0x7fff001feebb = t683;
    *(uint8_t*)0x7fff001feeba = t684;
    *(uint8_t*)0x7fff001feeb9 = t685;
    *(uint64_t*)0x7fff001feeb8 = v8008;

    // 0x1805c8656: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t686;
    *(uint8_t*)0x7fff001feec6 = t687;
    *(uint8_t*)0x7fff001feec5 = t688;
    *(uint8_t*)0x7fff001feec4 = t689;
    *(uint8_t*)0x7fff001feec3 = t690;
    *(uint8_t*)0x7fff001feec2 = t691;
    *(uint8_t*)0x7fff001feec1 = t692;
    *(uint64_t*)0x7fff001feec0 = v8149;

    // 0x1805c8691: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8197;

    // 0x1805c86da: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x8c;
    *(uint8_t*)0x7fff001fed7e = 0xe8;
    *(uint8_t*)0x7fff001fed7d = 0x86;
    *(uint8_t*)0x7fff001fed7c = 0x38;
    *(uint8_t*)0x7fff001fed7b = 0x4a;
    *(uint8_t*)0x7fff001fed7a = 0x12;
    *(uint8_t*)0x7fff001fed79 = 0xe;
    *(uint64_t*)0x7fff001fed78 = v8276;

    // 0x1805c8738: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t693;
    *(uint8_t*)0x7fff001fed9e = t694;
    *(uint8_t*)0x7fff001fed9d = t695;
    *(uint8_t*)0x7fff001fed9c = t696;
    *(uint8_t*)0x7fff001fed9b = t697;
    *(uint8_t*)0x7fff001fed9a = t698;
    *(uint8_t*)0x7fff001fed99 = t699;
    *(uint64_t*)0x7fff001fed98 = v8347;

    // 0x1805c8766: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x3c;
    *(uint8_t*)0x7fff001fed96 = 0x9d;
    *(uint8_t*)0x7fff001fed95 = 0xa3;
    *(uint8_t*)0x7fff001fed94 = 0x42;
    *(uint8_t*)0x7fff001fed93 = 0xde;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0x61;
    *(uint64_t*)0x7fff001fed90 = v8403;

    // 0x1805c879b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t700;
    *(uint8_t*)0x7fff001fedb6 = t701;
    *(uint8_t*)0x7fff001fedb5 = t702;
    *(uint8_t*)0x7fff001fedb4 = t703;
    *(uint8_t*)0x7fff001fedb3 = t704;
    *(uint8_t*)0x7fff001fedb2 = t705;
    *(uint8_t*)0x7fff001fedb1 = t706;
    *(uint64_t*)0x7fff001fedb0 = v8455;

    // 0x1805c87a5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8323;

    // 0x1805c87ba: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t707;
    *(uint8_t*)0x7fff001feda6 = t708;
    *(uint8_t*)0x7fff001feda5 = t709;
    *(uint8_t*)0x7fff001feda4 = t710;
    *(uint8_t*)0x7fff001feda3 = t711;
    *(uint8_t*)0x7fff001feda2 = t712;
    *(uint8_t*)0x7fff001feda1 = t713;
    *(uint64_t*)0x7fff001feda0 = v8509;

    // 0x1805c87da: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t714;
    *(uint8_t*)0x7fff001fedee = t715;
    *(uint8_t*)0x7fff001feded = t716;
    *(uint8_t*)0x7fff001fedec = t717;
    *(uint8_t*)0x7fff001fedeb = t718;
    *(uint8_t*)0x7fff001fedea = t719;
    *(uint8_t*)0x7fff001fede9 = t720;
    *(uint64_t*)0x7fff001fede8 = v8562;

    // 0x1805c87e5: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t721;
    *(uint8_t*)0x7fff001fed56 = t722;
    *(uint8_t*)0x7fff001fed55 = t723;
    *(uint8_t*)0x7fff001fed54 = t724;
    *(uint8_t*)0x7fff001fed53 = t725;
    *(uint8_t*)0x7fff001fed52 = t726;
    *(uint8_t*)0x7fff001fed51 = t727;
    *(uint64_t*)0x7fff001fed50 = v8585;

    // 0x1805c8805: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t728;
    *(uint8_t*)0x7fff001fed66 = t729;
    *(uint8_t*)0x7fff001fed65 = t730;
    *(uint8_t*)0x7fff001fed64 = t731;
    *(uint8_t*)0x7fff001fed63 = t732;
    *(uint8_t*)0x7fff001fed62 = t733;
    *(uint8_t*)0x7fff001fed61 = t734;
    *(uint64_t*)0x7fff001fed60 = v8616;

    // 0x1805c8823: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t735;
    *(uint8_t*)0x7fff001fed6e = t736;
    *(uint8_t*)0x7fff001fed6d = t737;
    *(uint8_t*)0x7fff001fed6c = t738;
    *(uint8_t*)0x7fff001fed6b = t739;
    *(uint8_t*)0x7fff001fed6a = t740;
    *(uint8_t*)0x7fff001fed69 = t741;
    *(uint64_t*)0x7fff001fed68 = v8651;

    // 0x1805c882d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t742;
    *(uint8_t*)0x7fff001fee16 = t743;
    *(uint8_t*)0x7fff001fee15 = t744;
    *(uint8_t*)0x7fff001fee14 = t745;
    *(uint8_t*)0x7fff001fee13 = t746;
    *(uint8_t*)0x7fff001fee12 = t747;
    *(uint8_t*)0x7fff001fee11 = t748;
    *(uint64_t*)0x7fff001fee10 = v8666;

    // 0x1805c8842: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t749;
    *(uint8_t*)0x7fff001fed8e = t750;
    *(uint8_t*)0x7fff001fed8d = t751;
    *(uint8_t*)0x7fff001fed8c = t752;
    *(uint8_t*)0x7fff001fed8b = t753;
    *(uint8_t*)0x7fff001fed8a = t754;
    *(uint8_t*)0x7fff001fed89 = t755;
    *(uint64_t*)0x7fff001fed88 = v8695;

    // 0x1805c8883: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8766;

    // 0x1805c88ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8877;

    // 0x1805c894e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t756;
    *(uint8_t*)0x7fff001fede6 = t757;
    *(uint8_t*)0x7fff001fede5 = t758;
    *(uint8_t*)0x7fff001fede4 = t759;
    *(uint8_t*)0x7fff001fede3 = t760;
    *(uint8_t*)0x7fff001fede2 = t761;
    *(uint8_t*)0x7fff001fede1 = t762;
    *(uint64_t*)0x7fff001fede0 = v8957;

    // 0x1805c896a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8992;

    // 0x1805c89c1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t763;
    *(uint8_t*)0x7fff001fee26 = t764;
    *(uint8_t*)0x7fff001fee25 = t765;
    *(uint8_t*)0x7fff001fee24 = t766;
    *(uint8_t*)0x7fff001fee23 = t767;
    *(uint8_t*)0x7fff001fee22 = t768;
    *(uint8_t*)0x7fff001fee21 = t769;
    *(uint64_t*)0x7fff001fee20 = v9094;

    // 0x1805c89d7: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t770;
    *(uint8_t*)0x7fff001fee2e = t771;
    *(uint8_t*)0x7fff001fee2d = t772;
    *(uint8_t*)0x7fff001fee2c = t773;
    *(uint8_t*)0x7fff001fee2b = t774;
    *(uint8_t*)0x7fff001fee2a = t775;
    *(uint8_t*)0x7fff001fee29 = t776;
    *(uint64_t*)0x7fff001fee28 = v9123;

    // 0x1805c89f4: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t777;
    *(uint8_t*)0x7fff001feee6 = t778;
    *(uint8_t*)0x7fff001feee5 = t779;
    *(uint8_t*)0x7fff001feee4 = t780;
    *(uint8_t*)0x7fff001feee3 = t781;
    *(uint8_t*)0x7fff001feee2 = t782;
    *(uint8_t*)0x7fff001feee1 = t783;
    *(uint64_t*)0x7fff001feee0 = v9155;

    // 0x1805c8a2e: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t784;
    *(uint8_t*)0x7fff001feefe = t785;
    *(uint8_t*)0x7fff001feefd = t786;
    *(uint8_t*)0x7fff001feefc = t787;
    *(uint8_t*)0x7fff001feefb = t788;
    *(uint8_t*)0x7fff001feefa = t789;
    *(uint8_t*)0x7fff001feef9 = t790;
    *(uint64_t*)0x7fff001feef8 = v9228;

    // 0x1805c8a8b: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t791;
    *(uint8_t*)0x7fff001fef0e = t792;
    *(uint8_t*)0x7fff001fef0d = t793;
    *(uint8_t*)0x7fff001fef0c = t794;
    *(uint8_t*)0x7fff001fef0b = t795;
    *(uint8_t*)0x7fff001fef0a = t796;
    *(uint8_t*)0x7fff001fef09 = t797;
    *(uint64_t*)0x7fff001fef08 = v9331;

    // 0x1805c8ab2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t798;
    *(uint8_t*)0x7fff001fef36 = t799;
    *(uint8_t*)0x7fff001fef35 = t800;
    *(uint8_t*)0x7fff001fef34 = t801;
    *(uint8_t*)0x7fff001fef33 = t802;
    *(uint8_t*)0x7fff001fef32 = t803;
    *(uint8_t*)0x7fff001fef31 = t804;
    *(uint64_t*)0x7fff001fef30 = v9392;

    // 0x1805c8ad9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t805;
    *(uint8_t*)0x7fff001fef3e = t806;
    *(uint8_t*)0x7fff001fef3d = t807;
    *(uint8_t*)0x7fff001fef3c = t808;
    *(uint8_t*)0x7fff001fef3b = t809;
    *(uint8_t*)0x7fff001fef3a = t810;
    *(uint8_t*)0x7fff001fef39 = t811;
    *(uint64_t*)0x7fff001fef38 = v9429;

    // 0x1805c8af9: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t812;
    *(uint8_t*)0x7fff001fef66 = t813;
    *(uint8_t*)0x7fff001fef65 = t814;
    *(uint8_t*)0x7fff001fef64 = t815;
    *(uint8_t*)0x7fff001fef63 = t816;
    *(uint8_t*)0x7fff001fef62 = t817;
    *(uint8_t*)0x7fff001fef61 = t818;
    *(uint64_t*)0x7fff001fef60 = v9464;

    // 0x1805c8b19: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t819;
    *(uint8_t*)0x7fff001fef7e = t820;
    *(uint8_t*)0x7fff001fef7d = t821;
    *(uint8_t*)0x7fff001fef7c = t822;
    *(uint8_t*)0x7fff001fef7b = t823;
    *(uint8_t*)0x7fff001fef7a = t824;
    *(uint8_t*)0x7fff001fef79 = t825;
    *(uint64_t*)0x7fff001fef78 = v9499;

    // 0x1805c8b46: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t826;
    *(uint8_t*)0x7fff001fefb6 = t827;
    *(uint8_t*)0x7fff001fefb5 = t828;
    *(uint8_t*)0x7fff001fefb4 = t829;
    *(uint8_t*)0x7fff001fefb3 = t830;
    *(uint8_t*)0x7fff001fefb2 = t831;
    *(uint8_t*)0x7fff001fefb1 = t832;
    *(uint64_t*)0x7fff001fefb0 = v9560;

    // 0x1805c8b66: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t833;
    *(uint8_t*)0x7fff001fefbe = t834;
    *(uint8_t*)0x7fff001fefbd = t835;
    *(uint8_t*)0x7fff001fefbc = t836;
    *(uint8_t*)0x7fff001fefbb = t837;
    *(uint8_t*)0x7fff001fefba = t838;
    *(uint8_t*)0x7fff001fefb9 = t839;
    *(uint64_t*)0x7fff001fefb8 = v9595;

    // 0x1805c8b75: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9614;

    // 0x1805c8b8e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t840;
    *(uint8_t*)0x7fff001fefde = t841;
    *(uint8_t*)0x7fff001fefdd = t842;
    *(uint8_t*)0x7fff001fefdc = t843;
    *(uint8_t*)0x7fff001fefdb = t844;
    *(uint8_t*)0x7fff001fefda = t845;
    *(uint8_t*)0x7fff001fefd9 = t846;
    *(uint64_t*)0x7fff001fefd8 = v9637;

    // 0x1805c8bae: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t847;
    *(uint8_t*)0x7fff001fefe6 = t848;
    *(uint8_t*)0x7fff001fefe5 = t849;
    *(uint8_t*)0x7fff001fefe4 = t850;
    *(uint8_t*)0x7fff001fefe3 = t851;
    *(uint8_t*)0x7fff001fefe2 = t852;
    *(uint8_t*)0x7fff001fefe1 = t853;
    *(uint64_t*)0x7fff001fefe0 = v9668;

    // 0x1805c8bd2: mov qword ptr [r12 + 0x1a8], r14
    *(uint8_t*)0x7fff001fefef = t854;
    *(uint8_t*)0x7fff001fefee = t855;
    *(uint8_t*)0x7fff001fefed = t856;
    *(uint8_t*)0x7fff001fefec = t857;
    *(uint8_t*)0x7fff001fefeb = t858;
    *(uint8_t*)0x7fff001fefea = t859;
    *(uint8_t*)0x7fff001fefe9 = t860;
    *(uint64_t*)0x7fff001fefe8 = v9709;

    // 0x1803ed632: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed637;

    // 0x1803ed63f: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ed644;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t861;
    *(uint8_t*)0x7fff001feff6 = t862;
    *(uint8_t*)0x7fff001feff5 = t863;
    *(uint8_t*)0x7fff001feff4 = t864;
    *(uint8_t*)0x7fff001feff3 = t865;
    *(uint8_t*)0x7fff001feff2 = t866;
    *(uint8_t*)0x7fff001feff1 = t867;
    *(uint64_t*)0x7fff001feff0 = v9862;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t868;
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint8_t*)0x7fff001fefec = t871;
    *(uint8_t*)0x7fff001fefeb = t872;
    *(uint8_t*)0x7fff001fefea = t873;
    *(uint8_t*)0x7fff001fefe9 = t874;
    *(uint64_t*)0x7fff001fefe8 = v9866;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t875;
    *(uint8_t*)0x7fff001fefe6 = t876;
    *(uint8_t*)0x7fff001fefe5 = t877;
    *(uint8_t*)0x7fff001fefe4 = t878;
    *(uint8_t*)0x7fff001fefe3 = t879;
    *(uint8_t*)0x7fff001fefe2 = t880;
    *(uint8_t*)0x7fff001fefe1 = t881;
    *(uint64_t*)0x7fff001fefe0 = v9886;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t882;
    *(uint8_t*)0x7fff001fefde = t883;
    *(uint8_t*)0x7fff001fefdd = t884;
    *(uint8_t*)0x7fff001fefdc = t885;
    *(uint8_t*)0x7fff001fefdb = t886;
    *(uint8_t*)0x7fff001fefda = t887;
    *(uint8_t*)0x7fff001fefd9 = t888;
    *(uint64_t*)0x7fff001fefd8 = v9876;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t889;
    *(uint8_t*)0x7fff001fefd6 = t890;
    *(uint8_t*)0x7fff001fefd5 = t891;
    *(uint8_t*)0x7fff001fefd4 = t892;
    *(uint8_t*)0x7fff001fefd3 = t893;
    *(uint8_t*)0x7fff001fefd2 = t894;
    *(uint8_t*)0x7fff001fefd1 = t895;
    *(uint64_t*)0x7fff001fefd0 = v9882;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t896;
    *(uint8_t*)0x7fff001fefce = t897;
    *(uint8_t*)0x7fff001fefcd = t898;
    *(uint8_t*)0x7fff001fefcc = t899;
    *(uint8_t*)0x7fff001fefcb = t900;
    *(uint8_t*)0x7fff001fefca = t901;
    *(uint8_t*)0x7fff001fefc9 = t902;
    *(uint64_t*)0x7fff001fefc8 = v9840;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t903;
    *(uint8_t*)0x7fff001fefc6 = t904;
    *(uint8_t*)0x7fff001fefc5 = t905;
    *(uint8_t*)0x7fff001fefc4 = t906;
    *(uint8_t*)0x7fff001fefc3 = t907;
    *(uint8_t*)0x7fff001fefc2 = t908;
    *(uint8_t*)0x7fff001fefc1 = t909;
    *(uint64_t*)0x7fff001fefc0 = v9896;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t910;
    *(uint8_t*)0x7fff001fefbe = t911;
    *(uint8_t*)0x7fff001fefbd = t912;
    *(uint8_t*)0x7fff001fefbc = t913;
    *(uint8_t*)0x7fff001fefbb = t914;
    *(uint8_t*)0x7fff001fefba = t915;
    *(uint8_t*)0x7fff001fefb9 = t916;
    *(uint64_t*)0x7fff001fefb8 = v9874;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10028;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10028;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t917;
    *(uint8_t*)0x7fff001fefb6 = t918;
    *(uint8_t*)0x7fff001fefb5 = t919;
    *(uint8_t*)0x7fff001fefb4 = t920;
    *(uint8_t*)0x7fff001fefb3 = t921;
    *(uint8_t*)0x7fff001fefb2 = t922;
    *(uint8_t*)0x7fff001fefb1 = t923;
    *(uint64_t*)0x7fff001fefb0 = v10022;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10127;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t924;
    *(uint8_t*)0x7fff001fef86 = t925;
    *(uint8_t*)0x7fff001fef85 = t926;
    *(uint8_t*)0x7fff001fef84 = t927;
    *(uint8_t*)0x7fff001fef83 = t928;
    *(uint8_t*)0x7fff001fef82 = t929;
    *(uint8_t*)0x7fff001fef81 = t930;
    *(uint64_t*)0x7fff001fef80 = v10024;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t931;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10146;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t933;
    *(uint8_t*)0x7fff001fefa6 = t934;
    *(uint8_t*)0x7fff001fefa5 = t935;
    *(uint8_t*)0x7fff001fefa4 = t936;
    *(uint8_t*)0x7fff001fefa3 = t937;
    *(uint8_t*)0x7fff001fefa2 = t938;
    *(uint8_t*)0x7fff001fefa1 = t939;
    *(uint64_t*)0x7fff001fefa0 = v9868;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;
```
