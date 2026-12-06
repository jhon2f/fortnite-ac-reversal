# Devirtualized pseudocode — chain driver_140437c8f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437c8f` |
| seed | `0xb9c3344980b62743` |
| insns_emulated | `1715` |
| expected_insns | `1654` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a2c59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1456 |
| raw mem_writes | 2364 |
| stmts after lifting | 3820 |
| constant-only writes before fold | 1586 |
| constant-only writes after fold  | 1586 |
| byte-stores coalesced | 246 |
| stmts killed by DCE | 1176 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2971 * v2792)
    t2 = (v2979 ^ v2977)
    t3 = (v2981 * v2977)
    t4 = (v2992 >> 0x3c)
    t5 = (v3001 >> 0x20)
    t6 = (v3003 >> (zext<64>(extract<7:0>(v2994)) & 0x3f))
    t7 = (v3019 ^ v3017)
    t8 = (v3021 * v3017)
    t9 = (v3032 >> 0x3c)
   t10 = (v3041 >> 0x20)
   t11 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t12 = (v3010 ^ v2988)
   t13 = (v3057 * v2977)
   t14 = (v3050 ^ v3028)
   t15 = (v3068 * v3017)
   t16 = (v3075 ^ v3064)
   t17 = (v3086 ^ v3079)
   t18 = (v3119 ^ v3106)
   t19 = (v3121 * v3106)
   t20 = (v3132 >> 0x3c)
   t21 = (v3141 >> 0x20)
   t22 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t23 = (v3150 ^ v3128)
   t24 = (v3157 * v3106)
   t25 = (v3164 ^ v3064)
   t26 = (v3186 ^ v3179)
   t27 = (v3208 ^ v3206)
   t28 = (v3210 * v3206)
   t29 = (v3221 >> 0x3c)
   t30 = (v3230 >> 0x20)
   t31 = (v3232 >> (zext<64>(extract<7:0>(v3223)) & 0x3f))
   t32 = (v3239 ^ v3217)
   t33 = (v3246 * v3206)
   t34 = (v3253 ^ v3064)
   t35 = (v3306 ^ v3257)
   t36 = (v3671 | v3308)
   t37 = (v3673 | v3088)
   t38 = concat(extract<63:8>(v3680), ((v3685 == 0) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v3680), (((v3685 == 0) ? 0x1 : 0x0) | 0x1))
   t40 = concat(extract<63:8>(v3680), ((((v3685 == 0) ? 0x1 : 0x0) | 0x1) & 0x2f))
   t41 = zext<?>(v3704)
   t42 = (v3725 * v3707)
   t43 = (v3731 + v3727)
   t44 = (v3741 * v3707)
   t45 = (v3747 + v3743)
   t46 = (v3733 * v2054)
   t47 = (v3749 * v2051)
   t48 = (v3891 | v3865)
   t49 = zext<?>(v4060)
   t50 = zext<?>(v4063)
   t51 = zext<?>(v4071)
   t52 = zext<?>(v4074)
   t53 = (v4082 >> 0x1c)
   t54 = zext<?>(v4093)
   t55 = zext<?>(v4096)
   t56 = zext<?>(v4112)
   t57 = zext<?>(v4121)
   t58 = (v4113 << 0x1c)
   t59 = (v4075 | v4129)
   t60 = (v4143 >> 0x38)
   t61 = concat(extract<63:8>(v4145), (extract<7:0>(v4145) + zext<?>(v4154)))
   t62 = (v4168 & v4136)
   t63 = zext<?>(v4178)
   t64 = (v4179 << 0x38)
   t65 = (v4170 - v4006)
   t66 = (v4190 + v4181)
   t67 = (v4367 ^ v4365)
   t68 = (v4369 * v4365)
   t69 = (v4380 >> 0x3c)
   t70 = (v4389 >> 0x20)
   t71 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t72 = (v4407 ^ v4405)
   t73 = (v4409 * v4405)
   t74 = (v4420 >> 0x3c)
   t75 = (v4429 >> 0x20)
   t76 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t77 = (v4398 ^ v4376)
   t78 = (v4445 * v4365)
   t79 = (v4438 ^ v4416)
   t80 = (v4456 * v4405)
   t81 = (v4452 ^ v4463)
   t82 = (v4474 + v4467)
   t83 = (v4486 ^ v4484)
   t84 = (v4488 * v4484)
   t85 = (v4499 >> 0x3c)
   t86 = (v4508 >> 0x20)
   t87 = (v4510 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
   t88 = (v4517 ^ v4495)
   t89 = (v4524 * v4484)
   t90 = (v4531 ^ v4463)
   t91 = (v4542 ^ v4535)
   t92 = (v4553 ^ v4551)
   t93 = (v4555 * v4551)
   t94 = (v4566 >> 0x3c)
   t95 = (v4575 >> 0x20)
   t96 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t97 = (v4584 ^ v4562)
   t98 = (v4591 * v4551)
   t99 = (v4598 ^ v4463)
  t100 = (v4609 ^ v4602)
  t101 = (v4611 | v4544)
  t102 = concat(0x0, ((v4630 == 1) ? 0x1 : 0x0))
  t103 = (v4636 ^ v4634)
  t104 = (v4638 * v4634)
  t105 = (v4649 >> 0x3c)
  t106 = (v4658 >> 0x20)
  t107 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
  t108 = (v4667 ^ v4645)
  t109 = (v4674 * v4634)
  t110 = (v4681 ^ v4463)
  t111 = concat(0x0, ((v4707 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4711)
  t113 = (v4712 * v4476)
  t114 = (v5023 - v4719)
  t115 = (v5033 + v4719)
  t116 = -(v4719)
  t117 = (v5025 + 0x106c52)
  t118 = (v5161 | v3088)
  t119 = (v5170 - v5070)
  t120 = (v5182 + v5172)
  t121 = (v5234 + v5226)
  t122 = (v5163 | v3308)
  t123 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
  t124 = (v5268 ^ v5266)
  t125 = (v5270 * v5266)
  t126 = (v5281 >> 0x3c)
  t127 = (v5290 >> 0x20)
  t128 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t129 = (v5299 ^ v5277)
  t130 = (v5324 * v5266)
  t131 = (v5331 ^ v3064)
  t132 = (v5335 + v5226)
  t133 = (v5358 + v5350)
  t134 = (v5384 + v5376)
  t135 = (v5226 + v5445)
  t136 = (v5499 + v5491)
  t137 = (v5070 + v5035)
  t138 = (v5533 + v5545)
  t139 = zext<?>(v5580)
  t140 = zext<?>(v5583)
  t141 = zext<?>(v5593)
  t142 = zext<?>(v5596)
  t143 = zext<?>(v5604)
  t144 = zext<?>(v5613)
  t145 = zext<?>(v5622)
  t146 = zext<?>(v5630)
  t147 = zext<?>(v5639)
  t148 = zext<?>(v5648)
  t149 = zext<?>(v5657)
  t150 = (v5665 >> 0x19)
  t151 = zext<?>(v5674)
  t152 = zext<?>(v5677)
  t153 = (v5685 >> 0x18)
  t154 = zext<?>(v5694)
  t155 = concat(0x0, (((~(v5711) & ~(v5715)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5727)
  t157 = zext<?>(v5738)
  t158 = zext<?>(v5747)
  t159 = (v5748 << 0x19)
  t160 = (v5658 | v5758)
  t161 = zext<?>(v5772)
  t162 = zext<?>(v5780)
  t163 = (v5788 >> 0x32)
  t164 = (v5578 >> 0x31)
  t165 = zext<?>(v5804)
  t166 = concat(0x0, (((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5829)
  t168 = zext<?>(v5837)
  t169 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5862)
  t171 = zext<?>(v5870)
  t172 = zext<?>(v5878)
  t173 = concat(extract<63:16>(v5790), (extract<15:0>(v5790) + zext<?>(v5888)))
  t174 = zext<?>(v5915)
  t175 = (v5924 & v5765)
  t176 = zext<?>(v5933)
  t177 = (v5934 << 0x32)
  t178 = (v5926 | v5942)
  t179 = (v5992 - v5949)
  t180 = (v6002 + v5949)
  t181 = (v6038 * v2792)
  t182 = (v6040 * v3707)
  t183 = (v6044 + v2973)
  t184 = (v5054 - v3839)
  t185 = (v6114 + v6106)
  t186 = (v6106 + v5154)
  t187 = (v6124 - v6134)
  t188 = (v6146 + v6138)
  t189 = (v6372 * v3707)
  t190 = (v6378 + v6374)
  t191 = (v6403 - v6405)
  t192 = (v6415 + v6405)
  t193 = (v6467 * v6447)
  t194 = (v6589 + v6587)
  t195 = (v6591 + v6134)
  t196 = (v6609 + v6607)
  t197 = (v6710 + v5555)
  t198 = concat(0x0, (((~(v6778) & ~(v6782)) == 1) ? 0x1 : 0x0))
  t199 = (v6786 ^ v6765)
  t200 = (v6788 + v6808)
  t201 = (v6824 + v6816)
  t202 = (v6834 ^ v6765)
  t203 = (v6843 + v6836)
  t204 = (v6864 ^ v6765)
  t205 = (v6866 + v6808)
  t206 = (v6881 + v6873)
  t207 = (v6902 ^ v6765)
  t208 = (v6904 + v6808)
  t209 = (v6919 + v6911)
  t210 = (v6940 ^ v6765)
  t211 = (v6942 + v6808)
  t212 = (v6957 + v6949)
  t213 = (v6967 ^ v6765)
  t214 = (v6969 + v6808)
  t215 = (v6984 + v6976)
  t216 = (v7005 ^ v6765)
  t217 = (v7007 + v6808)
  t218 = (v7022 + v7014)
  t219 = (v7043 ^ v6765)
  t220 = (v7045 + v6808)
  t221 = (v7060 + v7052)
  t222 = (v7081 ^ v6765)
  t223 = (v7083 + v6808)
  t224 = (v7098 + v7090)
  t225 = (v7119 ^ v6765)
  t226 = (v7121 + v6808)
  t227 = (v7180 + v7128)
  t228 = (v6826 * v6784)
  t229 = (v7433 * v6784)
  t230 = (v7450 * v6784)
  t231 = (v6959 * v6784)
  t232 = (v7482 * v6784)
  t233 = (v7488 * v6784)
  t234 = (v7505 * v6784)
  t235 = (v7522 * v6784)
  t236 = (v7182 * v6784)
  t237 = (v7794 ^ v7792)
  t238 = (v7796 * v7792)
  t239 = (v7807 >> 0x3c)
  t240 = (v7816 >> 0x20)
  t241 = (v7818 >> (zext<64>(extract<7:0>(v7809)) & 0x3f))
  t242 = (v7825 ^ v7803)
  t243 = (v7841 ^ v7839)
  t244 = (v7843 * v7839)
  t245 = (v7854 >> 0x3c)
  t246 = (v7863 >> 0x20)
  t247 = (v7865 >> (zext<64>(extract<7:0>(v7856)) & 0x3f))
  t248 = (v7832 * v7792)
  t249 = (v7872 ^ v7850)
  t250 = (v7883 * v7839)
  t251 = (v7879 ^ v7890)
  t252 = (v7903 ^ v7901)
  t253 = (v7916 * v7901)
  t254 = (v7927 >> 0x3c)
  t255 = (v7936 >> 0x20)
  t256 = (v7938 >> (zext<64>(extract<7:0>(v7929)) & 0x3f))
  t257 = (v7952 ^ v7894)
  t258 = (v7945 ^ v7923)
  t259 = (v7961 * v7901)
  t260 = (v7968 ^ v7890)
  t261 = (v7979 ^ v7972)
  t262 = (v7981 | v7954)
  t263 = (v7997 ^ v7995)
  t264 = (v7999 * v7995)
  t265 = (v8010 >> 0x3c)
  t266 = (v8019 >> 0x20)
  t267 = (v8021 >> (zext<64>(extract<7:0>(v8012)) & 0x3f))
  t268 = (v8028 ^ v8006)
  t269 = (v8035 * v7995)
  t270 = (v8042 ^ v7890)
  t271 = (v8053 ^ v8046)
  t272 = zext<?>(v8064)
  t273 = concat(extract<63:8>(v8065), ((((~(v6778) & ~(v6782)) == 1) ? 0x1 : 0x0) & v6803))
  t274 = zext<?>(v8085)
  t275 = (v8076 * v8086)
  t276 = (v8055 | v7988)
  t277 = concat(0x0, ((v8108 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8168)
  t279 = (v8086 | v8169)
  t280 = -(v8194)
  t281 = (v8196 * v8187)
  t282 = (v8204 + v8194)
  t283 = (v8194 ^ v8216)
  t284 = (v8218 * v8216)
  t285 = (v8229 >> 0x3c)
  t286 = (v8238 >> 0x20)
  t287 = (v8240 >> (zext<64>(extract<7:0>(v8231)) & 0x3f))
  t288 = (v8247 ^ v8225)
  t289 = (v8254 * v8216)
  t290 = (v8261 ^ v7890)
  t291 = (v8272 + v8265)
  t292 = (v8282 - v8290)
  t293 = (v8300 + v8292)
  t294 = (v8312 + v8290)
  t295 = (v8328 + v8320)
  t296 = (v8302 * v8338)
  t297 = (v8330 + v8340)
  t298 = (v8354 * v8187)
  t299 = (v8362 + v8352)
  t300 = -(v8396)
  t301 = (v8398 * v8187)
  t302 = (v8406 + v8396)
  t303 = -(v8440)
  t304 = (v8442 * v8187)
  t305 = (v8450 + v8440)
  t306 = (v8475 - v8473)
  t307 = (v8477 * v8187)
  t308 = (v8485 + v8473)
  t309 = -(v8508)
  t310 = (v8510 * v8187)
  t311 = (v8518 + v8508)
  t312 = -(v8541)
  t313 = (v8543 * v8187)
  t314 = (v8551 + v8541)
  t315 = -(v8574)
  t316 = (v8578 * v8187)
  t317 = (v8586 + v8574)
  t318 = (v8622 ^ v6765)
  t319 = (v8631 + v8624)
  t320 = (v8274 * v8338)
  t321 = (v8310 + v8656)
  t322 = (v8666 + v8658)
  t323 = (v8668 + v8652)
  t324 = (v8695 * v8187)
  t325 = (v8697 + v8656)
  t326 = (v8709 + v8701)
  t327 = (v8711 + v8344)
  t328 = (v6726 + v8739)
  t329 = zext<?>(v8825)
  t330 = zext<?>(v8886)
  t331 = zext<?>(v8977)
  t332 = zext<?>(v9038)
  t333 = zext<?>(v9069)
  t334 = zext<?>(v9100)
  t335 = zext<?>(v9281)
  t336 = zext<?>(v9372)
  t337 = zext<?>(v9403)
  t338 = zext<?>(v9434)
  t339 = zext<?>(v9525)
  t340 = (v8745 + v8739)
  t341 = (v9548 & 0xfffffffffffffff0)
  t342 = (v9559 - 0x8)
  t343 = (v9578 + v9576)
  t344 = (v9599 + v9576)
  t345 = (v9580 + 0x140003dc3)
  t346 = (v9628 + v9620)
  t347 = (v9566 - 0x8)
  t348 = (v9640 - 0xb0)
  t349 = concat(0x0, (((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0))
  t350 = (v9685 ^ v9664)
  t351 = (0xffffffffffffff50 + v9652)
  t352 = (v9662 - v9705)
  t353 = (v9687 + v9707)
  t354 = (v9723 + v9715)
  t355 = (v9733 ^ v9664)
  t356 = (v9742 + v9735)
  t357 = (v9763 ^ v9664)
  t358 = (v9765 + v9707)
  t359 = (v9780 + v9772)
  t360 = (v9801 ^ v9664)
  t361 = (v9803 + v9707)
  t362 = (v9818 + v9810)
  t363 = (v9839 ^ v9664)
  t364 = (v9841 + v9707)
  t365 = (v9856 + v9848)
  t366 = (v9866 ^ v9664)
  t367 = (v9868 + v9707)
  t368 = (v9883 + v9875)
  t369 = (v9904 ^ v9664)
  t370 = (v9906 + v9707)
  t371 = (v9921 + v9913)
  t372 = (v9942 ^ v9664)
  t373 = (v9944 + v9707)
  t374 = (v9959 + v9951)
  t375 = (v9980 ^ v9664)
  t376 = (v9982 + v9707)
  t377 = (v9997 + v9989)
  t378 = (v10018 ^ v9664)
  t379 = (v10020 + v9707)
  t380 = (v10079 + v10027)
  t381 = (v9725 * v9683)
  t382 = (v10332 * v9683)
  t383 = (v10349 * v9683)
  t384 = (v9858 * v9683)
  t385 = (v10381 * v9683)
  t386 = (v10387 * v9683)
  t387 = (v10404 * v9683)
  t388 = (v10421 * v9683)
  t389 = (v10081 * v9683)
  t390 = (v10693 ^ v10691)
  t391 = (v10695 * v10691)
  t392 = (v10706 >> 0x3c)
  t393 = (v10715 >> 0x20)
  t394 = (v10717 >> (zext<64>(extract<7:0>(v10708)) & 0x3f))
  t395 = (v10724 ^ v10702)
  t396 = (v10740 ^ v10738)
  t397 = (v10742 * v10738)
  t398 = (v10753 >> 0x3c)
  t399 = (v10762 >> 0x20)
  t400 = (v10764 >> (zext<64>(extract<7:0>(v10755)) & 0x3f))
  t401 = (v10731 * v10691)
  t402 = (v10771 ^ v10749)
  t403 = (v10782 * v10738)
  t404 = (v10778 ^ v10789)
  t405 = (v10802 ^ v10800)
  t406 = (v10815 * v10800)
  t407 = (v10826 >> 0x3c)
  t408 = (v10835 >> 0x20)
  t409 = (v10837 >> (zext<64>(extract<7:0>(v10828)) & 0x3f))
  t410 = (v10851 ^ v10793)
  t411 = (v10844 ^ v10822)
  t412 = (v10860 * v10800)
  t413 = (v10867 ^ v10789)
  t414 = (v10878 ^ v10871)
  t415 = (v10880 | v10853)
  t416 = (v10896 ^ v10894)
  t417 = (v10898 * v10894)
  t418 = (v10909 >> 0x3c)
  t419 = (v10918 >> 0x20)
  t420 = (v10920 >> (zext<64>(extract<7:0>(v10911)) & 0x3f))
  t421 = (v10927 ^ v10905)
  t422 = (v10934 * v10894)
  t423 = (v10941 ^ v10789)
  t424 = (v10952 ^ v10945)
  t425 = zext<?>(v10963)
  t426 = concat(extract<63:8>(v10964), ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & v9702))
  t427 = zext<?>(v10984)
  t428 = (v10975 * v10985)
  t429 = (v10954 | v10887)
  t430 = concat(0x0, ((v11007 == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v11067)
  t432 = (v10985 | v11068)
  t433 = (v11034 - v11093)
  t434 = (v11095 * v11086)
  t435 = (v11103 + v11093)
  t436 = (v11093 ^ v11115)
  t437 = (v11117 * v11115)
  t438 = (v11128 >> 0x3c)
  t439 = (v11137 >> 0x20)
  t440 = (v11139 >> (zext<64>(extract<7:0>(v11130)) & 0x3f))
  t441 = (v11146 ^ v11124)
  t442 = (v11153 * v11115)
  t443 = (v11160 ^ v10789)
  t444 = (v11171 + v11164)
  t445 = (v11181 - v11189)
  t446 = (v11199 + v11191)
  t447 = (v11211 + v11189)
  t448 = (v11227 + v11219)
  t449 = (v11201 * v11237)
  t450 = (v11229 + v11239)
  t451 = (v11038 - v11251)
  t452 = (v11253 * v11086)
  t453 = (v11261 + v11251)
  t454 = (v11046 - v11295)
  t455 = (v11297 * v11086)
  t456 = (v11305 + v11295)
  t457 = (v11042 - v11339)
  t458 = (v11341 * v11086)
  t459 = (v11349 + v11339)
  t460 = (v11376 * v11086)
  t461 = (v11017 - v11407)
  t462 = (v11409 * v11086)
  t463 = (v11417 + v11407)
  t464 = (v11013 - v11440)
  t465 = (v11442 * v11086)
  t466 = (v11450 + v11440)
  t467 = (v11475 - v11473)
  t468 = (v11477 * v11086)
  t469 = (v11485 + v11473)
  t470 = (v11521 ^ v9664)
  t471 = (v11530 + v11523)
  t472 = (v11173 * v11237)
  t473 = (v11209 + v11555)
  t474 = (v11565 + v11557)
  t475 = (v11567 + v11551)
  t476 = (v11594 * v11086)
  t477 = (v11596 + v11555)
  t478 = (v11608 + v11600)
  t479 = (v11610 + v11243)
  t480 = (v9654 + 0xb0)
  t481 = (v11626 + 0x8)
  t482 = (v11638 - 0x8)
  t483 = (v11640 + 0x8)
  t484 = (0x1c0 + v11715)
  t485 = (v11716 + 0x8)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2050)
  t494 = extract<55:48>(v2050)
  t495 = extract<47:40>(v2050)
  t496 = extract<39:32>(v2050)
  t497 = extract<31:24>(v2050)
  t498 = extract<23:16>(v2050)
  t499 = extract<15:8>(v2050)
  t500 = extract<63:56>(v2054)
  t501 = extract<55:48>(v2054)
  t502 = extract<47:40>(v2054)
  t503 = extract<39:32>(v2054)
  t504 = extract<31:24>(v2054)
  t505 = extract<23:16>(v2054)
  t506 = extract<15:8>(v2054)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2056)
  t515 = extract<55:48>(v2056)
  t516 = extract<47:40>(v2056)
  t517 = extract<39:32>(v2056)
  t518 = extract<31:24>(v2056)
  t519 = extract<23:16>(v2056)
  t520 = extract<15:8>(v2056)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2053)
  t529 = extract<55:48>(v2053)
  t530 = extract<47:40>(v2053)
  t531 = extract<39:32>(v2053)
  t532 = extract<31:24>(v2053)
  t533 = extract<23:16>(v2053)
  t534 = extract<15:8>(v2053)
  t535 = extract<63:56>(v2055)
  t536 = extract<55:48>(v2055)
  t537 = extract<47:40>(v2055)
  t538 = extract<39:32>(v2055)
  t539 = extract<31:24>(v2055)
  t540 = extract<23:16>(v2055)
  t541 = extract<15:8>(v2055)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = extract<63:56>(v2403)
  t550 = extract<55:48>(v2403)
  t551 = extract<47:40>(v2403)
  t552 = extract<39:32>(v2403)
  t553 = extract<31:24>(v2403)
  t554 = extract<23:16>(v2403)
  t555 = extract<15:8>(v2403)
  t556 = extract<63:56>(v2059)
  t557 = extract<55:48>(v2059)
  t558 = extract<47:40>(v2059)
  t559 = extract<39:32>(v2059)
  t560 = extract<31:24>(v2059)
  t561 = extract<23:16>(v2059)
  t562 = extract<15:8>(v2059)
  t563 = extract<63:56>(v2049)
  t564 = extract<55:48>(v2049)
  t565 = extract<47:40>(v2049)
  t566 = extract<39:32>(v2049)
  t567 = extract<31:24>(v2049)
  t568 = extract<23:16>(v2049)
  t569 = extract<15:8>(v2049)
  t570 = extract<63:56>(v2792)
  t571 = extract<55:48>(v2792)
  t572 = extract<47:40>(v2792)
  t573 = extract<39:32>(v2792)
  t574 = extract<31:24>(v2792)
  t575 = extract<23:16>(v2792)
  t576 = extract<15:8>(v2792)
  t577 = extract<63:56>(v3088)
  t578 = extract<55:48>(v3088)
  t579 = extract<47:40>(v3088)
  t580 = extract<39:32>(v3088)
  t581 = extract<31:24>(v3088)
  t582 = extract<23:16>(v3088)
  t583 = extract<15:8>(v3088)
  t584 = extract<63:56>(v2973)
  t585 = extract<55:48>(v2973)
  t586 = extract<47:40>(v2973)
  t587 = extract<39:32>(v2973)
  t588 = extract<31:24>(v2973)
  t589 = extract<23:16>(v2973)
  t590 = extract<15:8>(v2973)
  t591 = extract<63:56>(v3064)
  t592 = extract<55:48>(v3064)
  t593 = extract<47:40>(v3064)
  t594 = extract<39:32>(v3064)
  t595 = extract<31:24>(v3064)
  t596 = extract<23:16>(v3064)
  t597 = extract<15:8>(v3064)
  t598 = extract<63:56>(v3188)
  t599 = extract<55:48>(v3188)
  t600 = extract<47:40>(v3188)
  t601 = extract<39:32>(v3188)
  t602 = extract<31:24>(v3188)
  t603 = extract<23:16>(v3188)
  t604 = extract<15:8>(v3188)
  t605 = extract<63:56>(v3308)
  t606 = extract<55:48>(v3308)
  t607 = extract<47:40>(v3308)
  t608 = extract<39:32>(v3308)
  t609 = extract<31:24>(v3308)
  t610 = extract<23:16>(v3308)
  t611 = extract<15:8>(v3308)
  t612 = ((((v3685 == 0) ? 0x1 : 0x0) | 0x1) & 0x2f)
  t613 = zext<?>(v3703)
  t614 = extract<63:56>(v3707)
  t615 = extract<55:48>(v3707)
  t616 = extract<47:40>(v3707)
  t617 = extract<39:32>(v3707)
  t618 = extract<31:24>(v3704)
  t619 = extract<23:16>(v3704)
  t620 = extract<15:8>(v3704)
  t621 = extract<63:56>(v3768)
  t622 = extract<55:48>(v3768)
  t623 = extract<47:40>(v3768)
  t624 = extract<39:32>(v3768)
  t625 = extract<31:24>(v3768)
  t626 = extract<23:16>(v3768)
  t627 = extract<15:8>(v3768)
  t628 = extract<63:56>(v3783)
  t629 = extract<55:48>(v3783)
  t630 = extract<47:40>(v3783)
  t631 = extract<39:32>(v3783)
  t632 = extract<31:24>(v3783)
  t633 = extract<23:16>(v3783)
  t634 = extract<15:8>(v3783)
  t635 = extract<63:56>(v3811)
  t636 = extract<55:48>(v3811)
  t637 = extract<47:40>(v3811)
  t638 = extract<39:32>(v3811)
  t639 = extract<31:24>(v3811)
  t640 = extract<23:16>(v3811)
  t641 = extract<15:8>(v3811)
  t642 = extract<63:56>(v3826)
  t643 = extract<55:48>(v3826)
  t644 = extract<47:40>(v3826)
  t645 = extract<39:32>(v3826)
  t646 = extract<31:24>(v3826)
  t647 = extract<23:16>(v3826)
  t648 = extract<15:8>(v3826)
  t649 = extract<63:56>(v3865)
  t650 = extract<55:48>(v3865)
  t651 = extract<47:40>(v3865)
  t652 = extract<39:32>(v3865)
  t653 = extract<31:24>(v3865)
  t654 = extract<23:16>(v3865)
  t655 = extract<15:8>(v3865)
  t656 = extract<63:56>(v3878)
  t657 = extract<55:48>(v3878)
  t658 = extract<47:40>(v3878)
  t659 = extract<39:32>(v3878)
  t660 = extract<31:24>(v3878)
  t661 = extract<23:16>(v3878)
  t662 = extract<15:8>(v3878)
  t663 = extract<63:56>(v4034)
  t664 = extract<55:48>(v4034)
  t665 = extract<47:40>(v4034)
  t666 = extract<39:32>(v4034)
  t667 = extract<31:24>(v4034)
  t668 = extract<23:16>(v4034)
  t669 = extract<15:8>(v4034)
  t670 = extract<31:0>(v4058)
  t671 = (v4060 & 0xfffffff)
  t672 = extract<31:0>((0x1c + v4058))
  t673 = (v4071 & 0xfffffff)
  t674 = extract<31:0>(v4086)
  t675 = (v4093 & 0xfffffff)
  t676 = (v4074 - v4063)
  t677 = (extract<31:0>(v4086) + zext<?>(v4106))
  t678 = (0xfffffff & v4112)
  t679 = (v4121 - v4096)
  t680 = (extract<7:0>(v4145) + zext<?>(v4154))
  t681 = zext<?>(v4177)
  t682 = (v4685 - v4692)
  t683 = (extract<31:0>(v4709) & extract<31:0>(v4632))
  t684 = extract<63:56>(v5035)
  t685 = extract<55:48>(v5035)
  t686 = extract<47:40>(v5035)
  t687 = extract<39:32>(v5035)
  t688 = extract<31:24>(v5035)
  t689 = extract<23:16>(v5035)
  t690 = extract<15:8>(v5035)
  t691 = extract<63:56>(v5555)
  t692 = extract<55:48>(v5555)
  t693 = extract<47:40>(v5555)
  t694 = extract<39:32>(v5555)
  t695 = extract<31:24>(v5555)
  t696 = extract<23:16>(v5555)
  t697 = extract<15:8>(v5555)
  t698 = extract<31:0>(v5578)
  t699 = (v5580 & 0x1ffffff)
  t700 = (v5593 & 0xacb412)
  t701 = (v5596 + v5596)
  t702 = (0xacb412 + extract<31:0>(v5578))
  t703 = (v5613 & 0x1ffffff)
  t704 = -(v5604)
  t705 = (v5630 + extract<31:0>(v5578))
  t706 = (v5639 + 0xacb412)
  t707 = (v5648 & 0x1ffffff)
  t708 = extract<31:0>(v5667)
  t709 = (v5674 & 0x1ffffff)
  t710 = (extract<31:0>(v5687) & 0x16ea9a2)
  t711 = (v5657 - v5622)
  t712 = (v5622 - v5583)
  t713 = ((extract<31:0>(v5667) + 0xb754d1) + zext<?>(v5721))
  t714 = (v5727 - v5694)
  t715 = (v5738 - extract<31:0>(v5717))
  t716 = (v5747 & 0x1ffffff)
  t717 = (v5727 & 0x1ffffff)
  t718 = (extract<31:0>(v5797) & 0x3ff8)
  t719 = (v5772 - v5780)
  t720 = (v5694 | extract<31:0>(v5717))
  t721 = -(v5829)
  t722 = (v5837 & 0x1ffffff)
  t723 = (extract<31:0>(v5860) & extract<31:0>(v5717))
  t724 = (v5862 | extract<31:0>(v5827))
  t725 = (v5870 | v5804)
  t726 = (v5780 - v5677)
  t727 = (extract<31:0>(v5894) - v5878)
  t728 = (v5915 + 0x1ffc)
  t729 = extract<63:56>(v5563)
  t730 = extract<55:48>(v5563)
  t731 = extract<47:40>(v5563)
  t732 = extract<39:32>(v5563)
  t733 = extract<31:24>(v5563)
  t734 = extract<23:16>(v5563)
  t735 = extract<15:8>(v5563)
  t736 = extract<63:56>(v6006)
  t737 = extract<55:48>(v6006)
  t738 = extract<47:40>(v6006)
  t739 = extract<39:32>(v6006)
  t740 = extract<31:24>(v6006)
  t741 = extract<23:16>(v6006)
  t742 = extract<15:8>(v6006)
  t743 = extract<63:56>(v6048)
  t744 = extract<55:48>(v6048)
  t745 = extract<47:40>(v6048)
  t746 = extract<39:32>(v6048)
  t747 = extract<31:24>(v6048)
  t748 = extract<23:16>(v6048)
  t749 = extract<15:8>(v6048)
  t750 = extract<63:56>(v6067)
  t751 = extract<55:48>(v6067)
  t752 = extract<47:40>(v6067)
  t753 = extract<39:32>(v6067)
  t754 = extract<31:24>(v6067)
  t755 = extract<23:16>(v6067)
  t756 = extract<15:8>(v6067)
  t757 = extract<63:56>(v6080)
  t758 = extract<55:48>(v6080)
  t759 = extract<47:40>(v6080)
  t760 = extract<39:32>(v6080)
  t761 = extract<31:24>(v6080)
  t762 = extract<23:16>(v6080)
  t763 = extract<15:8>(v6080)
  t764 = extract<63:56>(v6419)
  t765 = extract<55:48>(v6419)
  t766 = extract<47:40>(v6419)
  t767 = extract<39:32>(v6419)
  t768 = extract<31:24>(v6419)
  t769 = extract<23:16>(v6419)
  t770 = extract<15:8>(v6419)
  t771 = extract<63:56>(v6491)
  t772 = extract<55:48>(v6491)
  t773 = extract<47:40>(v6491)
  t774 = extract<39:32>(v6491)
  t775 = extract<31:24>(v6491)
  t776 = extract<23:16>(v6491)
  t777 = extract<15:8>(v6491)
  t778 = extract<63:56>(v6619)
  t779 = extract<55:48>(v6619)
  t780 = extract<47:40>(v6619)
  t781 = extract<39:32>(v6619)
  t782 = extract<31:24>(v6619)
  t783 = extract<23:16>(v6619)
  t784 = extract<15:8>(v6619)
  t785 = extract<63:56>(v6736)
  t786 = extract<55:48>(v6736)
  t787 = extract<47:40>(v6736)
  t788 = extract<39:32>(v6736)
  t789 = extract<31:24>(v6736)
  t790 = extract<23:16>(v6736)
  t791 = extract<15:8>(v6736)
  t792 = (v6765 - v6767)
  t793 = extract<63:56>(v6765)
  t794 = extract<55:48>(v6765)
  t795 = extract<47:40>(v6765)
  t796 = extract<39:32>(v6765)
  t797 = extract<31:24>(v6765)
  t798 = extract<23:16>(v6765)
  t799 = extract<15:8>(v6765)
  t800 = extract<63:56>(v6845)
  t801 = extract<55:48>(v6845)
  t802 = extract<47:40>(v6845)
  t803 = extract<39:32>(v6845)
  t804 = extract<31:24>(v6845)
  t805 = extract<23:16>(v6845)
  t806 = extract<15:8>(v6845)
  t807 = extract<63:56>(v6883)
  t808 = extract<55:48>(v6883)
  t809 = extract<47:40>(v6883)
  t810 = extract<39:32>(v6883)
  t811 = extract<31:24>(v6883)
  t812 = extract<23:16>(v6883)
  t813 = extract<15:8>(v6883)
  t814 = extract<63:56>(v6921)
  t815 = extract<55:48>(v6921)
  t816 = extract<47:40>(v6921)
  t817 = extract<39:32>(v6921)
  t818 = extract<31:24>(v6921)
  t819 = extract<23:16>(v6921)
  t820 = extract<15:8>(v6921)
  t821 = extract<63:56>(v6986)
  t822 = extract<55:48>(v6986)
  t823 = extract<47:40>(v6986)
  t824 = extract<39:32>(v6986)
  t825 = extract<31:24>(v6986)
  t826 = extract<23:16>(v6986)
  t827 = extract<15:8>(v6986)
  t828 = extract<63:56>(v7024)
  t829 = extract<55:48>(v7024)
  t830 = extract<47:40>(v7024)
  t831 = extract<39:32>(v7024)
  t832 = extract<31:24>(v7024)
  t833 = extract<23:16>(v7024)
  t834 = extract<15:8>(v7024)
  t835 = extract<63:56>(v7062)
  t836 = extract<55:48>(v7062)
  t837 = extract<47:40>(v7062)
  t838 = extract<39:32>(v7062)
  t839 = extract<31:24>(v7062)
  t840 = extract<23:16>(v7062)
  t841 = extract<15:8>(v7062)
  t842 = extract<63:56>(v7100)
  t843 = extract<55:48>(v7100)
  t844 = extract<47:40>(v7100)
  t845 = extract<39:32>(v7100)
  t846 = extract<31:24>(v7100)
  t847 = extract<23:16>(v7100)
  t848 = extract<15:8>(v7100)
  t849 = extract<63:56>(v7435)
  t850 = extract<55:48>(v7435)
  t851 = extract<47:40>(v7435)
  t852 = extract<39:32>(v7435)
  t853 = extract<31:24>(v7435)
  t854 = extract<23:16>(v7435)
  t855 = extract<15:8>(v7435)
  t856 = extract<63:56>(v7452)
  t857 = extract<55:48>(v7452)
  t858 = extract<47:40>(v7452)
  t859 = extract<39:32>(v7452)
  t860 = extract<31:24>(v7452)
  t861 = extract<23:16>(v7452)
  t862 = extract<15:8>(v7452)
  t863 = extract<63:56>(v7467)
  t864 = extract<55:48>(v7467)
  t865 = extract<47:40>(v7467)
  t866 = extract<39:32>(v7467)
  t867 = extract<31:24>(v7467)
  t868 = extract<23:16>(v7467)
  t869 = extract<15:8>(v7467)
  t870 = extract<63:56>(v7490)
  t871 = extract<55:48>(v7490)
  t872 = extract<47:40>(v7490)
  t873 = extract<39:32>(v7490)
  t874 = extract<31:24>(v7490)
  t875 = extract<23:16>(v7490)
  t876 = extract<15:8>(v7490)
  t877 = extract<63:56>(v7507)
  t878 = extract<55:48>(v7507)
  t879 = extract<47:40>(v7507)
  t880 = extract<39:32>(v7507)
  t881 = extract<31:24>(v7507)
  t882 = extract<23:16>(v7507)
  t883 = extract<15:8>(v7507)
  t884 = extract<63:56>(v7524)
  t885 = extract<55:48>(v7524)
  t886 = extract<47:40>(v7524)
  t887 = extract<39:32>(v7524)
  t888 = extract<31:24>(v7524)
  t889 = extract<23:16>(v7524)
  t890 = extract<15:8>(v7524)
  t891 = extract<63:56>(v7539)
  t892 = extract<55:48>(v7539)
  t893 = extract<47:40>(v7539)
  t894 = extract<39:32>(v7539)
  t895 = extract<31:24>(v7539)
  t896 = extract<23:16>(v7539)
  t897 = extract<15:8>(v7539)
  t898 = extract<63:56>(v7610)
  t899 = extract<55:48>(v7610)
  t900 = extract<47:40>(v7610)
  t901 = extract<39:32>(v7610)
  t902 = extract<31:24>(v7610)
  t903 = extract<23:16>(v7610)
  t904 = extract<15:8>(v7610)
  t905 = extract<63:56>(v7636)
  t906 = extract<55:48>(v7636)
  t907 = extract<47:40>(v7636)
  t908 = extract<39:32>(v7636)
  t909 = extract<31:24>(v7636)
  t910 = extract<23:16>(v7636)
  t911 = extract<15:8>(v7636)
  t912 = extract<63:56>(v7664)
  t913 = extract<55:48>(v7664)
  t914 = extract<47:40>(v7664)
  t915 = extract<39:32>(v7664)
  t916 = extract<31:24>(v7664)
  t917 = extract<23:16>(v7664)
  t918 = extract<15:8>(v7664)
  t919 = extract<63:56>(v7677)
  t920 = extract<55:48>(v7677)
  t921 = extract<47:40>(v7677)
  t922 = extract<39:32>(v7677)
  t923 = extract<31:24>(v7677)
  t924 = extract<23:16>(v7677)
  t925 = extract<15:8>(v7677)
  t926 = extract<63:56>(v7690)
  t927 = extract<55:48>(v7690)
  t928 = extract<47:40>(v7690)
  t929 = extract<39:32>(v7690)
  t930 = extract<31:24>(v7690)
  t931 = extract<23:16>(v7690)
  t932 = extract<15:8>(v7690)
  t933 = extract<63:56>(v7703)
  t934 = extract<55:48>(v7703)
  t935 = extract<47:40>(v7703)
  t936 = extract<39:32>(v7703)
  t937 = extract<31:24>(v7703)
  t938 = extract<23:16>(v7703)
  t939 = extract<15:8>(v7703)
  t940 = extract<63:56>(v7716)
  t941 = extract<55:48>(v7716)
  t942 = extract<47:40>(v7716)
  t943 = extract<39:32>(v7716)
  t944 = extract<31:24>(v7716)
  t945 = extract<23:16>(v7716)
  t946 = extract<15:8>(v7716)
  t947 = extract<63:56>(v7731)
  t948 = extract<55:48>(v7731)
  t949 = extract<47:40>(v7731)
  t950 = extract<39:32>(v7731)
  t951 = extract<31:24>(v7731)
  t952 = extract<23:16>(v7731)
  t953 = extract<15:8>(v7731)
  t954 = extract<63:56>(v7649)
  t955 = extract<55:48>(v7649)
  t956 = extract<47:40>(v7649)
  t957 = extract<39:32>(v7649)
  t958 = extract<31:24>(v7649)
  t959 = extract<23:16>(v7649)
  t960 = extract<15:8>(v7649)
  t961 = extract<31:0>(v8062)
  t962 = ((((~(v6778) & ~(v6782)) == 1) ? 0x1 : 0x0) & v6803)
  t963 = zext<?>(v8084)
  t964 = extract<63:56>(v8088)
  t965 = extract<55:48>(v8088)
  t966 = extract<47:40>(v8088)
  t967 = extract<39:32>(v8088)
  t968 = extract<31:24>(v8088)
  t969 = extract<23:16>(v8088)
  t970 = extract<15:8>(v8088)
  t971 = (extract<31:0>(v8166) & extract<31:0>(v8062))
  t972 = extract<63:56>(v8169)
  t973 = extract<55:48>(v8169)
  t974 = extract<47:40>(v8169)
  t975 = extract<39:32>(v8169)
  t976 = extract<31:24>(v8168)
  t977 = extract<23:16>(v8168)
  t978 = extract<15:8>(v8168)
  t979 = extract<63:56>(v8344)
  t980 = extract<55:48>(v8344)
  t981 = extract<47:40>(v8344)
  t982 = extract<39:32>(v8344)
  t983 = extract<31:24>(v8344)
  t984 = extract<23:16>(v8344)
  t985 = extract<15:8>(v8344)
  t986 = extract<63:56>(v8366)
  t987 = extract<55:48>(v8366)
  t988 = extract<47:40>(v8366)
  t989 = extract<39:32>(v8366)
  t990 = extract<31:24>(v8366)
  t991 = extract<23:16>(v8366)
  t992 = extract<15:8>(v8366)
  t993 = extract<63:56>(v8410)
  t994 = extract<55:48>(v8410)
  t995 = extract<47:40>(v8410)
  t996 = extract<39:32>(v8410)
  t997 = extract<31:24>(v8410)
  t998 = extract<23:16>(v8410)
  t999 = extract<15:8>(v8410)
  t1000 = extract<63:56>(v8208)
  t1001 = extract<55:48>(v8208)
  t1002 = extract<47:40>(v8208)
  t1003 = extract<39:32>(v8208)
  t1004 = extract<31:24>(v8208)
  t1005 = extract<23:16>(v8208)
  t1006 = extract<15:8>(v8208)
  t1007 = extract<63:56>(v8454)
  t1008 = extract<55:48>(v8454)
  t1009 = extract<47:40>(v8454)
  t1010 = extract<39:32>(v8454)
  t1011 = extract<31:24>(v8454)
  t1012 = extract<23:16>(v8454)
  t1013 = extract<15:8>(v8454)
  t1014 = extract<63:56>(v8489)
  t1015 = extract<55:48>(v8489)
  t1016 = extract<47:40>(v8489)
  t1017 = extract<39:32>(v8489)
  t1018 = extract<31:24>(v8489)
  t1019 = extract<23:16>(v8489)
  t1020 = extract<15:8>(v8489)
  t1021 = extract<63:56>(v8522)
  t1022 = extract<55:48>(v8522)
  t1023 = extract<47:40>(v8522)
  t1024 = extract<39:32>(v8522)
  t1025 = extract<31:24>(v8522)
  t1026 = extract<23:16>(v8522)
  t1027 = extract<15:8>(v8522)
  t1028 = extract<63:56>(v8555)
  t1029 = extract<55:48>(v8555)
  t1030 = extract<47:40>(v8555)
  t1031 = extract<39:32>(v8555)
  t1032 = extract<31:24>(v8555)
  t1033 = extract<23:16>(v8555)
  t1034 = extract<15:8>(v8555)
  t1035 = extract<63:56>(v8590)
  t1036 = extract<55:48>(v8590)
  t1037 = extract<47:40>(v8590)
  t1038 = extract<39:32>(v8590)
  t1039 = extract<31:24>(v8590)
  t1040 = extract<23:16>(v8590)
  t1041 = extract<15:8>(v8590)
  t1042 = extract<63:56>(v8633)
  t1043 = extract<55:48>(v8633)
  t1044 = extract<47:40>(v8633)
  t1045 = extract<39:32>(v8633)
  t1046 = extract<31:24>(v8633)
  t1047 = extract<23:16>(v8633)
  t1048 = extract<15:8>(v8633)
  t1049 = extract<63:56>(v8676)
  t1050 = extract<55:48>(v8676)
  t1051 = extract<47:40>(v8676)
  t1052 = extract<39:32>(v8676)
  t1053 = extract<31:24>(v8676)
  t1054 = extract<23:16>(v8676)
  t1055 = extract<15:8>(v8676)
  t1056 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6500, v6501, v6502, v6503, v6504, v6505, v6506, v6507)
  t1057 = concat(v8599, v8600, v8601, v8602, v8603, v8604, v8605, v8606, v8564, v8565, v8566, v8567, v8568, v8569, v8570, v8571)
  t1058 = concat(v6393, v6394, v6395, v6396, v6397, v6398, v6399, v6400, v8531, v8532, v8533, v8534, v8535, v8536, v8537, v8538)
  t1059 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v8498, v8499, v8500, v8501, v8502, v8503, v8504, v8505)
  t1060 = concat(v8463, v8464, v8465, v8466, v8467, v8468, v8469, v8470, v6362, v6363, v6364, v6365, v6366, v6367, v6368, v6369)
  t1061 = concat(v6083, v6084, v6085, v6086, v6087, v6088, v6089, v6090, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t1062 = concat(v8430, v8431, v8432, v8433, v8434, v8435, v8436, v8437, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t1063 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v8419, v8420, v8421, v8422, v8423, v8424, v8425, v8426)
  t1064 = concat(v8386, v8387, v8388, v8389, v8390, v8391, v8392, v8393, v2135, v2136, v2137, v2138, v2139, v2140, v2141, v2142)
  t1065 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6057, v6058, v6059, v6060, v6061, v6062, v6063, v6064)
  t1066 = concat(v6028, v6029, v6030, v6031, v6032, v6033, v6034, v6035, v8375, v8376, v8377, v8378, v8379, v8380, v8381, v8382)
  t1067 = extract<63:56>(v9580)
  t1068 = extract<55:48>(v9580)
  t1069 = extract<47:40>(v9580)
  t1070 = extract<39:32>(v9580)
  t1071 = extract<31:24>(v9580)
  t1072 = extract<23:16>(v9580)
  t1073 = extract<15:8>(v9580)
  t1074 = extract<63:56>(v9601)
  t1075 = extract<55:48>(v9601)
  t1076 = extract<47:40>(v9601)
  t1077 = extract<39:32>(v9601)
  t1078 = extract<31:24>(v9601)
  t1079 = extract<23:16>(v9601)
  t1080 = extract<15:8>(v9601)
  t1081 = extract<63:56>(v8735)
  t1082 = extract<55:48>(v8735)
  t1083 = extract<47:40>(v8735)
  t1084 = extract<39:32>(v8735)
  t1085 = extract<31:24>(v8735)
  t1086 = extract<23:16>(v8735)
  t1087 = extract<15:8>(v8735)
  t1088 = (v9664 - v9666)
  t1089 = extract<63:56>(v9664)
  t1090 = extract<55:48>(v9664)
  t1091 = extract<47:40>(v9664)
  t1092 = extract<39:32>(v9664)
  t1093 = extract<31:24>(v9664)
  t1094 = extract<23:16>(v9664)
  t1095 = extract<15:8>(v9664)
  t1096 = extract<63:56>(v9744)
  t1097 = extract<55:48>(v9744)
  t1098 = extract<47:40>(v9744)
  t1099 = extract<39:32>(v9744)
  t1100 = extract<31:24>(v9744)
  t1101 = extract<23:16>(v9744)
  t1102 = extract<15:8>(v9744)
  t1103 = extract<63:56>(v9782)
  t1104 = extract<55:48>(v9782)
  t1105 = extract<47:40>(v9782)
  t1106 = extract<39:32>(v9782)
  t1107 = extract<31:24>(v9782)
  t1108 = extract<23:16>(v9782)
  t1109 = extract<15:8>(v9782)
  t1110 = extract<63:56>(v9820)
  t1111 = extract<55:48>(v9820)
  t1112 = extract<47:40>(v9820)
  t1113 = extract<39:32>(v9820)
  t1114 = extract<31:24>(v9820)
  t1115 = extract<23:16>(v9820)
  t1116 = extract<15:8>(v9820)
  t1117 = extract<63:56>(v9885)
  t1118 = extract<55:48>(v9885)
  t1119 = extract<47:40>(v9885)
  t1120 = extract<39:32>(v9885)
  t1121 = extract<31:24>(v9885)
  t1122 = extract<23:16>(v9885)
  t1123 = extract<15:8>(v9885)
  t1124 = extract<63:56>(v9923)
  t1125 = extract<55:48>(v9923)
  t1126 = extract<47:40>(v9923)
  t1127 = extract<39:32>(v9923)
  t1128 = extract<31:24>(v9923)
  t1129 = extract<23:16>(v9923)
  t1130 = extract<15:8>(v9923)
  t1131 = extract<63:56>(v9961)
  t1132 = extract<55:48>(v9961)
  t1133 = extract<47:40>(v9961)
  t1134 = extract<39:32>(v9961)
  t1135 = extract<31:24>(v9961)
  t1136 = extract<23:16>(v9961)
  t1137 = extract<15:8>(v9961)
  t1138 = extract<63:56>(v9999)
  t1139 = extract<55:48>(v9999)
  t1140 = extract<47:40>(v9999)
  t1141 = extract<39:32>(v9999)
  t1142 = extract<31:24>(v9999)
  t1143 = extract<23:16>(v9999)
  t1144 = extract<15:8>(v9999)
  t1145 = extract<63:56>(v10334)
  t1146 = extract<55:48>(v10334)
  t1147 = extract<47:40>(v10334)
  t1148 = extract<39:32>(v10334)
  t1149 = extract<31:24>(v10334)
  t1150 = extract<23:16>(v10334)
  t1151 = extract<15:8>(v10334)
  t1152 = extract<63:56>(v10351)
  t1153 = extract<55:48>(v10351)
  t1154 = extract<47:40>(v10351)
  t1155 = extract<39:32>(v10351)
  t1156 = extract<31:24>(v10351)
  t1157 = extract<23:16>(v10351)
  t1158 = extract<15:8>(v10351)
  t1159 = extract<63:56>(v10366)
  t1160 = extract<55:48>(v10366)
  t1161 = extract<47:40>(v10366)
  t1162 = extract<39:32>(v10366)
  t1163 = extract<31:24>(v10366)
  t1164 = extract<23:16>(v10366)
  t1165 = extract<15:8>(v10366)
  t1166 = extract<63:56>(v10389)
  t1167 = extract<55:48>(v10389)
  t1168 = extract<47:40>(v10389)
  t1169 = extract<39:32>(v10389)
  t1170 = extract<31:24>(v10389)
  t1171 = extract<23:16>(v10389)
  t1172 = extract<15:8>(v10389)
  t1173 = extract<63:56>(v10406)
  t1174 = extract<55:48>(v10406)
  t1175 = extract<47:40>(v10406)
  t1176 = extract<39:32>(v10406)
  t1177 = extract<31:24>(v10406)
  t1178 = extract<23:16>(v10406)
  t1179 = extract<15:8>(v10406)
  t1180 = extract<63:56>(v10423)
  t1181 = extract<55:48>(v10423)
  t1182 = extract<47:40>(v10423)
  t1183 = extract<39:32>(v10423)
  t1184 = extract<31:24>(v10423)
  t1185 = extract<23:16>(v10423)
  t1186 = extract<15:8>(v10423)
  t1187 = extract<63:56>(v10438)
  t1188 = extract<55:48>(v10438)
  t1189 = extract<47:40>(v10438)
  t1190 = extract<39:32>(v10438)
  t1191 = extract<31:24>(v10438)
  t1192 = extract<23:16>(v10438)
  t1193 = extract<15:8>(v10438)
  t1194 = extract<63:56>(v10509)
  t1195 = extract<55:48>(v10509)
  t1196 = extract<47:40>(v10509)
  t1197 = extract<39:32>(v10509)
  t1198 = extract<31:24>(v10509)
  t1199 = extract<23:16>(v10509)
  t1200 = extract<15:8>(v10509)
  t1201 = extract<63:56>(v10522)
  t1202 = extract<55:48>(v10522)
  t1203 = extract<47:40>(v10522)
  t1204 = extract<39:32>(v10522)
  t1205 = extract<31:24>(v10522)
  t1206 = extract<23:16>(v10522)
  t1207 = extract<15:8>(v10522)
  t1208 = extract<63:56>(v10535)
  t1209 = extract<55:48>(v10535)
  t1210 = extract<47:40>(v10535)
  t1211 = extract<39:32>(v10535)
  t1212 = extract<31:24>(v10535)
  t1213 = extract<23:16>(v10535)
  t1214 = extract<15:8>(v10535)
  t1215 = extract<63:56>(v10563)
  t1216 = extract<55:48>(v10563)
  t1217 = extract<47:40>(v10563)
  t1218 = extract<39:32>(v10563)
  t1219 = extract<31:24>(v10563)
  t1220 = extract<23:16>(v10563)
  t1221 = extract<15:8>(v10563)
  t1222 = extract<63:56>(v10576)
  t1223 = extract<55:48>(v10576)
  t1224 = extract<47:40>(v10576)
  t1225 = extract<39:32>(v10576)
  t1226 = extract<31:24>(v10576)
  t1227 = extract<23:16>(v10576)
  t1228 = extract<15:8>(v10576)
  t1229 = extract<63:56>(v10589)
  t1230 = extract<55:48>(v10589)
  t1231 = extract<47:40>(v10589)
  t1232 = extract<39:32>(v10589)
  t1233 = extract<31:24>(v10589)
  t1234 = extract<23:16>(v10589)
  t1235 = extract<15:8>(v10589)
  t1236 = extract<63:56>(v10602)
  t1237 = extract<55:48>(v10602)
  t1238 = extract<47:40>(v10602)
  t1239 = extract<39:32>(v10602)
  t1240 = extract<31:24>(v10602)
  t1241 = extract<23:16>(v10602)
  t1242 = extract<15:8>(v10602)
  t1243 = extract<63:56>(v10615)
  t1244 = extract<55:48>(v10615)
  t1245 = extract<47:40>(v10615)
  t1246 = extract<39:32>(v10615)
  t1247 = extract<31:24>(v10615)
  t1248 = extract<23:16>(v10615)
  t1249 = extract<15:8>(v10615)
  t1250 = extract<63:56>(v10630)
  t1251 = extract<55:48>(v10630)
  t1252 = extract<47:40>(v10630)
  t1253 = extract<39:32>(v10630)
  t1254 = extract<31:24>(v10630)
  t1255 = extract<23:16>(v10630)
  t1256 = extract<15:8>(v10630)
  t1257 = extract<63:56>(v10548)
  t1258 = extract<55:48>(v10548)
  t1259 = extract<47:40>(v10548)
  t1260 = extract<39:32>(v10548)
  t1261 = extract<31:24>(v10548)
  t1262 = extract<23:16>(v10548)
  t1263 = extract<15:8>(v10548)
  t1264 = extract<31:0>(v10961)
  t1265 = ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & v9702)
  t1266 = zext<?>(v10983)
  t1267 = extract<63:56>(v10987)
  t1268 = extract<55:48>(v10987)
  t1269 = extract<47:40>(v10987)
  t1270 = extract<39:32>(v10987)
  t1271 = extract<31:24>(v10987)
  t1272 = extract<23:16>(v10987)
  t1273 = extract<15:8>(v10987)
  t1274 = extract<63:56>(v11021)
  t1275 = extract<55:48>(v11021)
  t1276 = extract<47:40>(v11021)
  t1277 = extract<39:32>(v11021)
  t1278 = extract<31:24>(v11021)
  t1279 = extract<23:16>(v11021)
  t1280 = extract<15:8>(v11021)
  t1281 = extract<63:56>(v11050)
  t1282 = extract<55:48>(v11050)
  t1283 = extract<47:40>(v11050)
  t1284 = extract<39:32>(v11050)
  t1285 = extract<31:24>(v11050)
  t1286 = extract<23:16>(v11050)
  t1287 = extract<15:8>(v11050)
  t1288 = (extract<31:0>(v11065) & extract<31:0>(v10961))
  t1289 = extract<63:56>(v11068)
  t1290 = extract<55:48>(v11068)
  t1291 = extract<47:40>(v11068)
  t1292 = extract<39:32>(v11068)
  t1293 = extract<31:24>(v11067)
  t1294 = extract<23:16>(v11067)
  t1295 = extract<15:8>(v11067)
  t1296 = extract<63:56>(v11243)
  t1297 = extract<55:48>(v11243)
  t1298 = extract<47:40>(v11243)
  t1299 = extract<39:32>(v11243)
  t1300 = extract<31:24>(v11243)
  t1301 = extract<23:16>(v11243)
  t1302 = extract<15:8>(v11243)
  t1303 = extract<63:56>(v11265)
  t1304 = extract<55:48>(v11265)
  t1305 = extract<47:40>(v11265)
  t1306 = extract<39:32>(v11265)
  t1307 = extract<31:24>(v11265)
  t1308 = extract<23:16>(v11265)
  t1309 = extract<15:8>(v11265)
  t1310 = extract<63:56>(v11309)
  t1311 = extract<55:48>(v11309)
  t1312 = extract<47:40>(v11309)
  t1313 = extract<39:32>(v11309)
  t1314 = extract<31:24>(v11309)
  t1315 = extract<23:16>(v11309)
  t1316 = extract<15:8>(v11309)
  t1317 = extract<63:56>(v11107)
  t1318 = extract<55:48>(v11107)
  t1319 = extract<47:40>(v11107)
  t1320 = extract<39:32>(v11107)
  t1321 = extract<31:24>(v11107)
  t1322 = extract<23:16>(v11107)
  t1323 = extract<15:8>(v11107)
  t1324 = extract<63:56>(v11353)
  t1325 = extract<55:48>(v11353)
  t1326 = extract<47:40>(v11353)
  t1327 = extract<39:32>(v11353)
  t1328 = extract<31:24>(v11353)
  t1329 = extract<23:16>(v11353)
  t1330 = extract<15:8>(v11353)
  t1331 = extract<63:56>(v11388)
  t1332 = extract<55:48>(v11388)
  t1333 = extract<47:40>(v11388)
  t1334 = extract<39:32>(v11388)
  t1335 = extract<31:24>(v11388)
  t1336 = extract<23:16>(v11388)
  t1337 = extract<15:8>(v11388)
  t1338 = extract<63:56>(v11421)
  t1339 = extract<55:48>(v11421)
  t1340 = extract<47:40>(v11421)
  t1341 = extract<39:32>(v11421)
  t1342 = extract<31:24>(v11421)
  t1343 = extract<23:16>(v11421)
  t1344 = extract<15:8>(v11421)
  t1345 = extract<63:56>(v11454)
  t1346 = extract<55:48>(v11454)
  t1347 = extract<47:40>(v11454)
  t1348 = extract<39:32>(v11454)
  t1349 = extract<31:24>(v11454)
  t1350 = extract<23:16>(v11454)
  t1351 = extract<15:8>(v11454)
  t1352 = extract<63:56>(v11489)
  t1353 = extract<55:48>(v11489)
  t1354 = extract<47:40>(v11489)
  t1355 = extract<39:32>(v11489)
  t1356 = extract<31:24>(v11489)
  t1357 = extract<23:16>(v11489)
  t1358 = extract<15:8>(v11489)
  t1359 = extract<63:56>(v11508)
  t1360 = extract<55:48>(v11508)
  t1361 = extract<47:40>(v11508)
  t1362 = extract<39:32>(v11508)
  t1363 = extract<31:24>(v11508)
  t1364 = extract<23:16>(v11508)
  t1365 = extract<15:8>(v11508)
  t1366 = extract<63:56>(v11532)
  t1367 = extract<55:48>(v11532)
  t1368 = extract<47:40>(v11532)
  t1369 = extract<39:32>(v11532)
  t1370 = extract<31:24>(v11532)
  t1371 = extract<23:16>(v11532)
  t1372 = extract<15:8>(v11532)
  t1373 = extract<63:56>(v11575)
  t1374 = extract<55:48>(v11575)
  t1375 = extract<47:40>(v11575)
  t1376 = extract<39:32>(v11575)
  t1377 = extract<31:24>(v11575)
  t1378 = extract<23:16>(v11575)
  t1379 = extract<15:8>(v11575)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230c0b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a160f: mov rbp, rsp
    rbp = v2770;

    // 0x1422a1619: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1422a1622: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1422a1649: mov rdx, rax
    rdx = v2833;

    // 0x1422a1650: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1422a16a7: imul r9, rdx
    r9 = v2943;

    // 0x1422a16bb: imul rax, rsi
    rax = t1;

    // 0x1422a16c9: mov r10, rax
    r10 = v2973;

    // 0x1422a16cc: xor r10, r9
    r10 = t2;

    // 0x1422a16cf: imul r10, r9
    r10 = t3;

    // 0x1422a16d3: mov rcx, r10
    rcx = v2988;

    // 0x1422a16d6: shr rcx, 0x3c
    rcx = t4;

    // 0x1422a16da: mov rdx, r10
    rdx = v2988;

    // 0x1422a16dd: shr rdx, 0x20
    rdx = t5;

    // 0x1422a16e1: shr rdx, cl
    rdx = t6;

    // 0x1422a16ee: mov r14, rax
    r14 = v2973;

    // 0x1422a16f1: xor r14, rbx
    r14 = t7;

    // 0x1422a16f4: imul r14, rbx
    r14 = t8;

    // 0x1422a16f8: mov rcx, r14
    rcx = v3028;

    // 0x1422a16fb: shr rcx, 0x3c
    rcx = t9;

    // 0x1422a16ff: mov r15, r14
    r15 = v3028;

    // 0x1422a1702: shr r15, 0x20
    r15 = t10;

    // 0x1422a1706: shr r15, cl
    r15 = t11;

    // 0x1422a1709: xor rdx, r10
    rdx = t12;

    // 0x1422a170c: imul rdx, r9
    rdx = t13;

    // 0x1422a1710: xor r15, r14
    r15 = t14;

    // 0x1422a1713: imul r15, rbx
    r15 = t15;

    // 0x1422a1717: xor r15, rdx
    r15 = t16;

    // 0x1422a1724: xor rcx, r15
    rcx = t17;

    // 0x1422a1739: mov r10, rax
    r10 = v2973;

    // 0x1422a173c: xor r10, r9
    r10 = t18;

    // 0x1422a173f: imul r10, r9
    r10 = t19;

    // 0x1422a1743: mov rcx, r10
    rcx = v3128;

    // 0x1422a1746: shr rcx, 0x3c
    rcx = t20;

    // 0x1422a174a: mov rbx, r10
    rbx = v3128;

    // 0x1422a174d: shr rbx, 0x20
    rbx = t21;

    // 0x1422a1751: shr rbx, cl
    rbx = t22;

    // 0x1422a1754: xor rbx, r10
    rbx = t23;

    // 0x1422a1757: imul rbx, r9
    rbx = t24;

    // 0x1422a175f: xor rbx, rdx
    rbx = t25;

    // 0x1422a176c: xor rcx, rbx
    rcx = t26;

    // 0x1422a177d: mov rbx, rax
    rbx = v2973;

    // 0x1422a1780: xor rbx, r9
    rbx = t27;

    // 0x1422a1783: imul rbx, r9
    rbx = t28;

    // 0x1422a1787: mov rcx, rbx
    rcx = v3217;

    // 0x1422a178a: shr rcx, 0x3c
    rcx = t29;

    // 0x1422a178e: mov r10, rbx
    r10 = v3217;

    // 0x1422a1791: shr r10, 0x20
    r10 = t30;

    // 0x1422a1795: shr r10, cl
    r10 = t31;

    // 0x1422a1798: xor r10, rbx
    r10 = t32;

    // 0x1422a179b: imul r10, r9
    r10 = t33;

    // 0x1422a179f: xor r10, rdx
    r10 = t34;

    // 0x1422a17b4: mov r14, rdx
    r14 = v3264;

    // 0x1422a17b7: xor r14, rbx
    r14 = v3266;

    // 0x1422a17be: mov rcx, r14
    rcx = v3277;

    // 0x1422a17c5: mov r9, r14
    r9 = v3277;

    // 0x1422a17d9: xor rdi, r10
    rdi = t35;

    // 0x1422a17f4: mov rbx, rdx
    rbx = v3264;

    // 0x1422a17f7: xor rbx, r10
    rbx = v3337;

    // 0x1422a17fe: mov rcx, rbx
    rcx = v3348;

    // 0x1422a1805: mov r15, rbx
    r15 = v3348;

    // 0x1422a1823: mov rbx, rdx
    rbx = v3264;

    // 0x1422a182d: xor rbx, r10
    rbx = v3395;

    // 0x1422a1834: mov rcx, rbx
    rcx = v3417;

    // 0x1422a183b: mov r14, rbx
    r14 = v3417;

    // 0x1422a1877: mov r14, qword ptr [rbp - 0x38]
    r14 = v2833;

    // 0x1422a188f: xor rdx, r10
    rdx = v3522;

    // 0x1422a1896: mov rcx, rdx
    rcx = v3531;

    // 0x1422a189d: mov r13, r12
    r13 = v2673;

    // 0x1422a18a0: mov r12, rdx
    r12 = v3531;

    // 0x1422a18ea: mov rcx, rax
    rcx = v3603;

    // 0x1422a18ed: or rcx, r9
    rcx = v3636;

    // 0x1422a18f0: mov rax, rcx
    rax = v3651;

    // 0x1422a18fa: mov rcx, qword ptr [rbp - 8]
    rcx = v3188;

    // 0x1422a18fe: or rcx, rdi
    rcx = t36;

    // 0x1422a1901: or rcx, qword ptr [rbp - 0x10]
    rcx = t37;

    // 0x1422a1905: setne cl
    rcx = t38;

    // 0x1422a1908: or cl, sil
    rcx = t39;

    // 0x1422a190b: and cl, dl
    rcx = t40;

    // 0x1422a190d: movzx edi, cl
    rdi = t41;

    // 0x1422a1910: or rdi, rax
    rdi = v3705;

    // 0x1422a1921: imul rcx, rdi
    rcx = t42;

    // 0x1422a192f: add rax, rcx
    rax = t43;

    // 0x1422a193c: imul rcx, rdi
    rcx = t44;

    // 0x1422a194a: add rdx, rcx
    rdx = t45;

    // 0x1422a1954: imul rax, qword ptr [r13 + 0x50]
    rax = t46;

    // 0x1422a1960: imul rdx, qword ptr [r13 + 0xe8]
    rdx = t47;

    // 0x1422a196f: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1422a1977: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1422a1986: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x1422a1994: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1422a199f: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x1422a19ad: mov r9, qword ptr [r13 + 0x158]
    r9 = v2059;

    // 0x1422a19bb: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x1422a19c9: mov r10, qword ptr [r13 + 0x150]
    r10 = v2403;

    // 0x1422a19e8: mov r13, qword ptr [rbp - 0x68]
    r13 = v2805;

    // 0x1422a19ef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2914;

    // 0x1422a1a03: imul rsi, qword ptr [rbp - 0x58]
    rsi = v3929;

    // 0x1422a1a60: or r10, r9
    r10 = t48;

    // 0x1422a1a70: mov r9, qword ptr [rbp - 0x18]
    r9 = v2792;

    // 0x1422a1a74: mov ebx, r9d
    rbx = t49;

    // 0x1422a1a77: and ebx, esi
    rbx = t50;

    // 0x1422a1a79: lea edx, [r9 + 0x1c]
    rdx = t51;

    // 0x1422a1a7d: and edx, esi
    rdx = t52;

    // 0x1422a1a7f: mov r8, r9
    r8 = v4058;

    // 0x1422a1a82: mov r10, r9
    r10 = v4058;

    // 0x1422a1a85: shr r8, 0x1c
    r8 = t53;

    // 0x1422a1a89: mov r9d, r8d
    r9 = t54;

    // 0x1422a1a8c: and r9d, esi
    r9 = t55;

    // 0x1422a1a91: adc r8d, 0
    r8 = t56;

    // 0x1422a1a95: and esi, r8d
    rsi = t57;

    // 0x1422a1a98: shl r8, 0x1c
    r8 = t58;

    // 0x1422a1a9c: or rdx, r8
    rdx = t59;

    // 0x1422a1a9f: mov r8, r10
    r8 = v4084;

    // 0x1422a1aa2: shr r8, 0x38
    r8 = t60;

    // 0x1422a1aa9: adc r8b, 0
    r8 = t61;

    // 0x1422a1ab7: and r9, rdx
    r9 = t62;

    // 0x1422a1aba: movzx edx, r8b
    rdx = t63;

    // 0x1422a1abe: shl rdx, 0x38
    rdx = t64;

    // 0x1422a1ac2: mov rsi, rax
    rsi = v4006;

    // 0x1422a1ac5: sub r9, rax
    r9 = t65;

    // 0x1422a1ac8: add r9, rdx
    r9 = t66;

    // 0x1422a1b2a: mov r8, r10
    r8 = v4084;

    // 0x1422a1b2d: xor r8, rdx
    r8 = t67;

    // 0x1422a1b30: imul r8, rdx
    r8 = t68;

    // 0x1422a1b34: mov rcx, r8
    rcx = v4376;

    // 0x1422a1b37: shr rcx, 0x3c
    rcx = t69;

    // 0x1422a1b3b: mov rsi, r8
    rsi = v4376;

    // 0x1422a1b3e: shr rsi, 0x20
    rsi = t70;

    // 0x1422a1b42: shr rsi, cl
    rsi = t71;

    // 0x1422a1b4f: mov r11, r10
    r11 = v4084;

    // 0x1422a1b52: xor r11, r9
    r11 = t72;

    // 0x1422a1b55: imul r11, r9
    r11 = t73;

    // 0x1422a1b59: mov rcx, r11
    rcx = v4416;

    // 0x1422a1b5c: shr rcx, 0x3c
    rcx = t74;

    // 0x1422a1b60: mov rax, r11
    rax = v4416;

    // 0x1422a1b63: shr rax, 0x20
    rax = t75;

    // 0x1422a1b67: shr rax, cl
    rax = t76;

    // 0x1422a1b6a: xor rsi, r8
    rsi = t77;

    // 0x1422a1b6d: imul rsi, rdx
    rsi = t78;

    // 0x1422a1b71: xor rax, r11
    rax = t79;

    // 0x1422a1b74: imul rax, r9
    rax = t80;

    // 0x1422a1b78: xor rsi, rax
    rsi = t81;

    // 0x1422a1b85: add rdx, rsi
    rdx = t82;

    // 0x1422a1b92: mov r8, r10
    r8 = v4084;

    // 0x1422a1b95: xor r8, rsi
    r8 = t83;

    // 0x1422a1b98: imul r8, rsi
    r8 = t84;

    // 0x1422a1b9c: mov rcx, r8
    rcx = v4495;

    // 0x1422a1b9f: shr rcx, 0x3c
    rcx = t85;

    // 0x1422a1ba3: mov r9, r8
    r9 = v4495;

    // 0x1422a1ba6: shr r9, 0x20
    r9 = t86;

    // 0x1422a1baa: shr r9, cl
    r9 = t87;

    // 0x1422a1bad: xor r9, r8
    r9 = t88;

    // 0x1422a1bb0: imul r9, rsi
    r9 = t89;

    // 0x1422a1bb4: xor r9, rax
    r9 = t90;

    // 0x1422a1bc1: xor r8, r9
    r8 = t91;

    // 0x1422a1bce: mov r9, r10
    r9 = v4084;

    // 0x1422a1bd1: xor r9, rsi
    r9 = t92;

    // 0x1422a1bd4: imul r9, rsi
    r9 = t93;

    // 0x1422a1bd8: mov rcx, r9
    rcx = v4562;

    // 0x1422a1bdb: shr rcx, 0x3c
    rcx = t94;

    // 0x1422a1bdf: mov r11, r9
    r11 = v4562;

    // 0x1422a1be2: shr r11, 0x20
    r11 = t95;

    // 0x1422a1be6: shr r11, cl
    r11 = t96;

    // 0x1422a1be9: xor r11, r9
    r11 = t97;

    // 0x1422a1bec: imul r11, rsi
    r11 = t98;

    // 0x1422a1bf0: xor r11, rax
    r11 = t99;

    // 0x1422a1bfd: xor rcx, r11
    rcx = t100;

    // 0x1422a1c02: or rcx, r8
    rcx = t101;

    // 0x1422a1c05: sete sil
    rsi = t102;

    // 0x1422a1c13: mov r9, r10
    r9 = v4084;

    // 0x1422a1c16: xor r9, r8
    r9 = t103;

    // 0x1422a1c19: imul r9, r8
    r9 = t104;

    // 0x1422a1c1d: mov rcx, r9
    rcx = v4645;

    // 0x1422a1c20: shr rcx, 0x3c
    rcx = t105;

    // 0x1422a1c24: mov r11, r9
    r11 = v4645;

    // 0x1422a1c27: shr r11, 0x20
    r11 = t106;

    // 0x1422a1c2b: shr r11, cl
    r11 = t107;

    // 0x1422a1c2e: xor r11, r9
    r11 = t108;

    // 0x1422a1c31: imul r11, r8
    r11 = t109;

    // 0x1422a1c35: xor r11, rax
    r11 = t110;

    // 0x1422a1c48: sete r12b
    r12 = t111;

    // 0x1422a1c4c: and r12d, esi
    r12 = t112;

    // 0x1422a1c4f: imul r12, rdx
    r12 = t113;

    // 0x1422a1c71: mov rsi, rdi
    rsi = v3824;

    // 0x1422a1c7b: mov rcx, rsi
    rcx = v4753;

    // 0x1422a1c82: mov rax, rsi
    rax = v4753;

    // 0x1422a1c89: shr rax, cl
    rax = v4768;

    // 0x1422a1c9d: mov r11, rdi
    r11 = v3824;

    // 0x1422a1ca7: mov rcx, r11
    rcx = v4804;

    // 0x1422a1cae: mov rdx, r11
    rdx = v4804;

    // 0x1422a1ccc: mov r11, rdi
    r11 = v3824;

    // 0x1422a1cd6: mov rcx, r11
    rcx = v4862;

    // 0x1422a1cdd: mov rbx, r11
    rbx = v4862;

    // 0x1422a1d18: mov r11, rdi
    r11 = v3824;

    // 0x1422a1d22: mov rcx, r11
    rcx = v4945;

    // 0x1422a1d29: mov rbx, r11
    rbx = v4945;

    // 0x1422a1d4a: mov r10, r13
    r10 = v3908;

    // 0x1422a1d64: sub r14, r12
    r14 = t114;

    // 0x1422a1d67: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3798;

    // 0x1422a1d6b: add rsi, r12
    rsi = t115;

    // 0x1422a1d72: neg r12
    r12 = t116;

    // 0x1422a1d75: add r14, 0x106c52
    r14 = t117;

    // 0x1422a1d7c: imul r14, r9
    r14 = v5062;

    // 0x1422a1d8e: mov rsi, rcx
    rsi = v5085;

    // 0x1422a1da9: mov rcx, rdi
    rcx = v5114;

    // 0x1422a1db0: mov r13, rdi
    r13 = v5114;

    // 0x1422a1dc4: mov rcx, qword ptr [rbp - 8]
    rcx = v3188;

    // 0x1422a1dc8: or rcx, qword ptr [rbp - 0x10]
    rcx = t118;

    // 0x1422a1dcc: mov rdi, r12
    rdi = v5054;

    // 0x1422a1dcf: sub rdi, r14
    rdi = t119;

    // 0x1422a1ddf: add rbx, rdi
    rbx = t120;

    // 0x1422a1df5: sub rdi, rbx
    rdi = v5172;

    // 0x1422a1e02: add r9, rdi
    r9 = t121;

    // 0x1422a1e0b: or rcx, qword ptr [rbp - 0xb8]
    rcx = t122;

    // 0x1422a1e12: sete al
    rax = t123;

    // 0x1422a1e15: mov r10, rax
    r10 = v5262;

    // 0x1422a1e22: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2973;

    // 0x1422a1e26: xor rdx, rax
    rdx = t124;

    // 0x1422a1e29: imul rdx, rax
    rdx = t125;

    // 0x1422a1e2d: mov rcx, rdx
    rcx = v5277;

    // 0x1422a1e30: shr rcx, 0x3c
    rcx = t126;

    // 0x1422a1e34: mov r11, rdx
    r11 = v5277;

    // 0x1422a1e37: shr r11, 0x20
    r11 = t127;

    // 0x1422a1e3b: shr r11, cl
    r11 = t128;

    // 0x1422a1e45: xor r11, rdx
    r11 = t129;

    // 0x1422a1e48: imul r11, rax
    r11 = t130;

    // 0x1422a1e4c: xor r11, qword ptr [rbp - 0x40]
    r11 = t131;

    // 0x1422a1e50: add r11, rdi
    r11 = t132;

    // 0x1422a1e53: sub r11, r9
    r11 = v5342;

    // 0x1422a1e60: add rsi, r11
    rsi = t133;

    // 0x1422a1e6b: mov rcx, rdi
    rcx = v5226;

    // 0x1422a1e6e: sub rcx, r11
    rcx = v5374;

    // 0x1422a1e7b: add r8, rcx
    r8 = t134;

    // 0x1422a1e88: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3264;

    // 0x1422a1e8f: xor rdx, r10
    rdx = v5394;

    // 0x1422a1e96: mov rcx, rdx
    rcx = v5405;

    // 0x1422a1e9d: mov rax, rdx
    rax = v5405;

    // 0x1422a1eb5: add rdi, rax
    rdi = t135;

    // 0x1422a1eb8: sub rdi, r9
    rdi = v5463;

    // 0x1422a1ebb: sub rdi, rsi
    rdi = v5471;

    // 0x1422a1ec3: sub rdi, r8
    rdi = v5479;

    // 0x1422a1ed0: add rax, rdi
    rax = t136;

    // 0x1422a1ed3: add r14, qword ptr [rbp - 0x20]
    r14 = t137;

    // 0x1422a1ed7: add r14, rbx
    r14 = v5509;

    // 0x1422a1eda: add r14, r11
    r14 = v5517;

    // 0x1422a1edd: add r14, r8
    r14 = v5525;

    // 0x1422a1eef: add r14, rcx
    r14 = t138;

    // 0x1422a1ef2: add r14, rax
    r14 = v5547;

    // 0x1422a1ef5: mov r10, r14
    r10 = v5555;

    // 0x1422a1f01: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3826;

    // 0x1422a1f08: mov esi, r9d
    rsi = t139;

    // 0x1422a1f0b: and esi, edi
    rsi = t140;

    // 0x1422a1f13: mov eax, r9d
    rax = t141;

    // 0x1422a1f16: and eax, r8d
    rax = t142;

    // 0x1422a1f19: add eax, eax
    rax = t143;

    // 0x1422a1f1b: add r8d, r9d
    r8 = t144;

    // 0x1422a1f1e: and r8d, edi
    r8 = t145;

    // 0x1422a1f21: neg eax
    rax = t146;

    // 0x1422a1f23: add eax, r9d
    rax = t147;

    // 0x1422a1f26: add eax, 0xacb412
    rax = t148;

    // 0x1422a1f2b: and eax, edi
    rax = t149;

    // 0x1422a1f2d: mov rcx, r9
    rcx = v5578;

    // 0x1422a1f30: shr rcx, 0x19
    rcx = t150;

    // 0x1422a1f34: mov edx, ecx
    rdx = t151;

    // 0x1422a1f36: and edx, edi
    rdx = t152;

    // 0x1422a1f38: mov r11, r9
    r11 = v5578;

    // 0x1422a1f3b: shr r11, 0x18
    r11 = t153;

    // 0x1422a1f3f: and r11d, 0x16ea9a2
    r11 = t154;

    // 0x1422a1f4c: seta r15b
    r15 = t155;

    // 0x1422a1f53: adc ecx, 0xb754d1
    rcx = t156;

    // 0x1422a1f59: mov esi, ecx
    rsi = t156;

    // 0x1422a1f5b: sub esi, r11d
    rsi = t157;

    // 0x1422a1f5e: sub esi, r15d
    rsi = t158;

    // 0x1422a1f61: mov r8d, esi
    r8 = t158;

    // 0x1422a1f64: shl rsi, 0x19
    rsi = t159;

    // 0x1422a1f68: or rax, rsi
    rax = t160;

    // 0x1422a1f6b: and r8d, edi
    r8 = t161;

    // 0x1422a1f6e: and ecx, edi
    rcx = t162;

    // 0x1422a1f70: mov rsi, r9
    rsi = v5578;

    // 0x1422a1f73: shr rsi, 0x32
    rsi = t163;

    // 0x1422a1f77: shr r9, 0x31
    r9 = t164;

    // 0x1422a1f7b: and r9d, 0x3ff8
    r9 = t165;

    // 0x1422a1f87: seta dil
    rdi = t166;

    // 0x1422a1f8b: or r11d, r15d
    r11 = t167;

    // 0x1422a1f8e: neg r11d
    r11 = t168;

    // 0x1422a1f9b: sete r8b
    r8 = t169;

    // 0x1422a1f9f: and r8d, r15d
    r8 = t170;

    // 0x1422a1fa2: or r8d, edi
    r8 = t171;

    // 0x1422a1fa5: or r8d, r9d
    r8 = t172;

    // 0x1422a1faa: adc si, 0
    rsi = t173;

    // 0x1422a1fae: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4206;

    // 0x1422a1fb9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4347;

    // 0x1422a1fc3: sub esi, r8d
    rsi = t174;

    // 0x1422a1fd0: and rcx, rax
    rcx = t175;

    // 0x1422a1fd3: add esi, 0x1ffc
    rsi = t176;

    // 0x1422a1fd9: shl rsi, 0x32
    rsi = t177;

    // 0x1422a1fdd: or rcx, rsi
    rcx = t178;

    // 0x1422a1fe7: or rsi, qword ptr [rbp - 0x88]
    rsi = v5958;

    // 0x1422a1fee: mov rdx, qword ptr [rbp - 8]
    rdx = v5306;

    // 0x1422a1ff2: or rsi, rdx
    rsi = v5965;

    // 0x1422a1ff9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3811;

    // 0x1422a2000: sub rax, rcx
    rax = t179;

    // 0x1422a2003: imul rax, rsi
    rax = v5994;

    // 0x1422a2007: add rax, rcx
    rax = t180;

    // 0x1422a200a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3544;

    // 0x1422a2022: imul rax, qword ptr [rbp - 0x18]
    rax = t181;

    // 0x1422a2027: imul rax, qword ptr [rbp - 0x30]
    rax = t182;

    // 0x1422a202c: add rax, qword ptr [rbp - 0x28]
    rax = t183;

    // 0x1422a2034: mov rax, qword ptr [rbp - 0xe0]
    rax = v3768;

    // 0x1422a203f: mov rax, qword ptr [rbp - 0xd8]
    rax = v3783;

    // 0x1422a204d: mov r10, r14
    r10 = v6014;

    // 0x1422a205e: mov rcx, rax
    rcx = v6097;

    // 0x1422a2061: sub r12, qword ptr [rbp - 0x80]
    r12 = t184;

    // 0x1422a206f: add r14, r12
    r14 = t185;

    // 0x1422a2072: add r12, r13
    r12 = t186;

    // 0x1422a2075: mov rax, qword ptr [rbp - 0xb0]
    rax = v5005;

    // 0x1422a207c: imul r14, rax
    r14 = v6116;

    // 0x1422a2080: sub r12, r14
    r12 = t187;

    // 0x1422a208d: add rsi, r12
    rsi = t188;

    // 0x1422a2090: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5085;

    // 0x1422a209f: or r15, rax
    r15 = v6132;

    // 0x1422a20b3: imul r9, r15
    r9 = v6193;

    // 0x1422a20c1: imul rdi, r15
    rdi = v6205;

    // 0x1422a20cf: imul r15, rax
    r15 = v6211;

    // 0x1422a20d3: mov r8, qword ptr [rbp - 0x70]
    r8 = v3798;

    // 0x1422a20ea: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3636;

    // 0x1422a2104: sub r15, rbx
    r15 = v6213;

    // 0x1422a2118: sub r15, r13
    r15 = v6265;

    // 0x1422a212c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3852;

    // 0x1422a2145: add r12, r11
    r12 = v6309;

    // 0x1422a2164: add r11, rax
    r11 = v6331;

    // 0x1422a216c: add r11, r12
    r11 = v6321;

    // 0x1422a2180: imul rax, qword ptr [rbp - 0x30]
    rax = t189;

    // 0x1422a218f: add rsi, rax
    rsi = t190;

    // 0x1422a21a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3865;

    // 0x1422a21a8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4034;

    // 0x1422a21ac: sub rax, rsi
    rax = t191;

    // 0x1422a21af: imul rax, qword ptr [rbp - 0x48]
    rax = v6407;

    // 0x1422a21b4: add rax, rsi
    rax = t192;

    // 0x1422a21be: mov rax, qword ptr [rbp - 8]
    rax = v5306;

    // 0x1422a21c2: or rax, qword ptr [rbp - 0x10]
    rax = v5213;

    // 0x1422a21c6: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3878;

    // 0x1422a21df: add rsi, r12
    rsi = v6447;

    // 0x1422a21ec: imul r11, r12
    r11 = t193;

    // 0x1422a21fe: add r12, r11
    r12 = v6469;

    // 0x1422a2209: add r12, rsi
    r12 = v6459;

    // 0x1422a2217: sub r8, rcx
    r8 = v6510;

    // 0x1422a222b: add r9, rcx
    r9 = v6536;

    // 0x1422a223b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3603;

    // 0x1422a2243: add rcx, rax
    rcx = v6554;

    // 0x1422a224d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3839;

    // 0x1422a2251: mov rax, qword ptr [rbp - 0x20]
    rax = v5035;

    // 0x1422a2255: add rax, rcx
    rax = t194;

    // 0x1422a2258: add rax, r14
    rax = t195;

    // 0x1422a225b: mov r8, rax
    r8 = v6599;

    // 0x1422a2268: add rax, r8
    rax = t196;

    // 0x1422a226b: add rax, qword ptr [rbp - 0x28]
    rax = v6611;

    // 0x1422a2276: sub r15, rdx
    r15 = v6287;

    // 0x1422a2293: add rdi, rbx
    rdi = v6668;

    // 0x1422a2296: add rdi, r13
    rdi = v6676;

    // 0x1422a2299: add rdi, rdx
    rdi = v6684;

    // 0x1422a229c: add rdi, rax
    rdi = v6692;

    // 0x1422a22ac: add rax, qword ptr [rbp - 0x40]
    rax = t197;

    // 0x1422a22b0: mov r12, r10
    r12 = v6093;

    // 0x1422a22ba: pop rbp
    rbp = v2057;

    // 0x142a2dce9: mov rbp, rsp
    rbp = v6741;

    // 0x142a2dcf3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a2dcfb: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v6619;

    // 0x142a2dd13: seta r14b
    r14 = t198;

    // 0x142a2dd21: xor rdx, rsi
    rdx = t199;

    // 0x142a2dd32: add rdx, rcx
    rdx = t200;

    // 0x142a2dd3f: add r15, rdx
    r15 = t201;

    // 0x142a2dd4c: xor rdx, rsi
    rdx = t202;

    // 0x142a2dd59: add rax, rdx
    rax = t203;

    // 0x142a2dd6a: xor rdx, rsi
    rdx = t204;

    // 0x142a2dd6d: add rdx, rcx
    rdx = t205;

    // 0x142a2dd7a: add rax, rdx
    rax = t206;

    // 0x142a2dd8b: xor rdx, rsi
    rdx = t207;

    // 0x142a2dd8e: add rdx, rcx
    rdx = t208;

    // 0x142a2dd9b: add rdi, rdx
    rdi = t209;

    // 0x142a2ddac: xor rdx, rsi
    rdx = t210;

    // 0x142a2ddaf: add rdx, rcx
    rdx = t211;

    // 0x142a2ddbc: add r11, rdx
    r11 = t212;

    // 0x142a2ddc9: xor rdx, rsi
    rdx = t213;

    // 0x142a2ddcc: add rdx, rcx
    rdx = t214;

    // 0x142a2ddd9: add rax, rdx
    rax = t215;

    // 0x142a2ddea: xor rdx, rsi
    rdx = t216;

    // 0x142a2dded: add rdx, rcx
    rdx = t217;

    // 0x142a2ddfa: add rdi, rdx
    rdi = t218;

    // 0x142a2de0b: xor rdx, rsi
    rdx = t219;

    // 0x142a2de0e: add rdx, rcx
    rdx = t220;

    // 0x142a2de1b: add rdi, rdx
    rdi = t221;

    // 0x142a2de2c: xor rdx, rsi
    rdx = t222;

    // 0x142a2de2f: add rdx, rcx
    rdx = t223;

    // 0x142a2de3c: add rdi, rdx
    rdi = t224;

    // 0x142a2de4d: xor rdx, rsi
    rdx = t225;

    // 0x142a2de50: add rdx, rcx
    rdx = t226;

    // 0x142a2de53: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6568;

    // 0x142a2de65: mov r8, rcx
    r8 = v7136;

    // 0x142a2de68: mov r9, rcx
    r9 = v7136;

    // 0x142a2de72: mov rcx, r8
    rcx = v7151;

    // 0x142a2de79: mov rdi, r8
    rdi = v7151;

    // 0x142a2de8d: add rax, rdx
    rax = t227;

    // 0x142a2dea1: mov r8, r9
    r8 = v7142;

    // 0x142a2dea4: mov rbx, r9
    rbx = v7142;

    // 0x142a2deae: mov rcx, r8
    rcx = v7214;

    // 0x142a2deb5: mov rdx, r8
    rdx = v7214;

    // 0x142a2ded3: mov r10, rbx
    r10 = v7205;

    // 0x142a2dedd: mov rcx, r10
    rcx = v7272;

    // 0x142a2dee4: mov r8, r10
    r8 = v7272;

    // 0x142a2df0f: mov r9, rbx
    r9 = v7205;

    // 0x142a2df12: mov r13, rbx
    r13 = v7205;

    // 0x142a2df23: mov rcx, r9
    rcx = v7353;

    // 0x142a2df2a: mov r10, r9
    r10 = v7353;

    // 0x142a2df5c: imul r15, r14
    r15 = t228;

    // 0x142a2df60: mov r8, qword ptr [rbp - 0x30]
    r8 = v6883;

    // 0x142a2df64: imul r8, r14
    r8 = t229;

    // 0x142a2df6c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6921;

    // 0x142a2df70: imul r8, r14
    r8 = t230;

    // 0x142a2df78: imul r11, r14
    r11 = t231;

    // 0x142a2df80: mov r11, qword ptr [rbp - 0x28]
    r11 = v6986;

    // 0x142a2df84: imul r11, r14
    r11 = t232;

    // 0x142a2df88: mov r8, qword ptr [rbp - 0x10]
    r8 = v7024;

    // 0x142a2df8c: imul r8, r14
    r8 = t233;

    // 0x142a2df94: mov r8, qword ptr [rbp - 8]
    r8 = v7062;

    // 0x142a2df98: imul r8, r14
    r8 = t234;

    // 0x142a2dfa0: mov r8, qword ptr [rbp - 0x38]
    r8 = v7100;

    // 0x142a2dfa4: imul r8, r14
    r8 = t235;

    // 0x142a2dfac: imul rax, r14
    rax = t236;

    // 0x142a2dfc6: mov r8, r13
    r8 = v7333;

    // 0x142a2dfd0: mov rcx, r8
    rcx = v7581;

    // 0x142a2dfd7: mov r9, r8
    r9 = v7581;

    // 0x142a2dfe1: mov rcx, qword ptr [r12]
    rcx = v5563;

    // 0x142a2dff2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6067;

    // 0x142a2dffb: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142a2e003: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a2e00f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142a2e01b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a2e02a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a2e039: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142a2e048: mov rcx, qword ptr [r12 + 0x158]
    rcx = v6419;

    // 0x142a2e05e: mov rax, qword ptr [rbp - 0x20]
    rax = v6845;

    // 0x142a2e095: mov rdx, r13
    rdx = v7649;

    // 0x142a2e098: xor rdx, rdi
    rdx = t237;

    // 0x142a2e09b: imul rdx, rdi
    rdx = t238;

    // 0x142a2e09f: mov rcx, rdx
    rcx = v7803;

    // 0x142a2e0a2: shr rcx, 0x3c
    rcx = t239;

    // 0x142a2e0a6: mov rax, rdx
    rax = v7803;

    // 0x142a2e0a9: shr rax, 0x20
    rax = t240;

    // 0x142a2e0ad: shr rax, cl
    rax = t241;

    // 0x142a2e0b0: xor rax, rdx
    rax = t242;

    // 0x142a2e0bd: mov r9, r13
    r9 = v7649;

    // 0x142a2e0c0: xor r9, r8
    r9 = t243;

    // 0x142a2e0c3: imul r9, r8
    r9 = t244;

    // 0x142a2e0c7: mov rcx, r9
    rcx = v7850;

    // 0x142a2e0ca: shr rcx, 0x3c
    rcx = t245;

    // 0x142a2e0ce: mov rsi, r9
    rsi = v7850;

    // 0x142a2e0d1: shr rsi, 0x20
    rsi = t246;

    // 0x142a2e0d5: shr rsi, cl
    rsi = t247;

    // 0x142a2e0d8: imul rax, rdi
    rax = t248;

    // 0x142a2e0dc: xor rsi, r9
    rsi = t249;

    // 0x142a2e0df: imul rsi, r8
    rsi = t250;

    // 0x142a2e0e3: xor rax, rsi
    rax = t251;

    // 0x142a2e0f0: mov r8, r13
    r8 = v7649;

    // 0x142a2e0f7: xor r8, rdx
    r8 = t252;

    // 0x142a2e0fa: imul r8, rdx
    r8 = t253;

    // 0x142a2e0fe: mov rcx, r8
    rcx = v7923;

    // 0x142a2e101: shr rcx, 0x3c
    rcx = t254;

    // 0x142a2e105: mov r9, r8
    r9 = v7923;

    // 0x142a2e108: shr r9, 0x20
    r9 = t255;

    // 0x142a2e10c: shr r9, cl
    r9 = t256;

    // 0x142a2e119: xor rcx, rax
    rcx = t257;

    // 0x142a2e11c: xor r9, r8
    r9 = t258;

    // 0x142a2e11f: imul r9, rdx
    r9 = t259;

    // 0x142a2e123: xor r9, rsi
    r9 = t260;

    // 0x142a2e130: xor rax, r9
    rax = t261;

    // 0x142a2e133: or rax, rcx
    rax = t262;

    // 0x142a2e140: mov r8, r13
    r8 = v7649;

    // 0x142a2e143: xor r8, rdx
    r8 = t263;

    // 0x142a2e146: imul r8, rdx
    r8 = t264;

    // 0x142a2e14a: mov rcx, r8
    rcx = v8006;

    // 0x142a2e14d: shr rcx, 0x3c
    rcx = t265;

    // 0x142a2e151: mov r9, r8
    r9 = v8006;

    // 0x142a2e154: shr r9, 0x20
    r9 = t266;

    // 0x142a2e158: shr r9, cl
    r9 = t267;

    // 0x142a2e15b: xor r9, r8
    r9 = t268;

    // 0x142a2e15e: imul r9, rdx
    r9 = t269;

    // 0x142a2e162: xor r9, rsi
    r9 = t270;

    // 0x142a2e16f: xor rcx, r9
    rcx = t271;

    // 0x142a2e172: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6784;

    // 0x142a2e176: mov ebx, edx
    rbx = t272;

    // 0x142a2e178: and bl, byte ptr [rbp - 0x40]
    rbx = t273;

    // 0x142a2e185: sub r8, r10
    r8 = v8074;

    // 0x142a2e188: movzx edi, bl
    rdi = t274;

    // 0x142a2e18b: imul r8, rdi
    r8 = t275;

    // 0x142a2e193: or rcx, rax
    rcx = t276;

    // 0x142a2e196: mov rax, r14
    rax = v7729;

    // 0x142a2e199: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7435;

    // 0x142a2e1a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7452;

    // 0x142a2e1a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7467;

    // 0x142a2e1b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7490;

    // 0x142a2e1c1: mov rcx, qword ptr [rbp - 8]
    rcx = v7507;

    // 0x142a2e1c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7524;

    // 0x142a2e1d1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7539;

    // 0x142a2e1e2: sete al
    rax = t277;

    // 0x142a2e1e5: and eax, edx
    rax = t278;

    // 0x142a2e1eb: or rdi, rax
    rdi = t279;

    // 0x142a2e1ee: mov rax, qword ptr [rbp - 0x48]
    rax = v7649;

    // 0x142a2e1f2: sub rbx, rax
    rbx = t280;

    // 0x142a2e1f5: imul rbx, rdi
    rbx = t281;

    // 0x142a2e1f9: add rbx, rax
    rbx = t282;

    // 0x142a2e206: xor rax, r8
    rax = t283;

    // 0x142a2e209: imul rax, r8
    rax = t284;

    // 0x142a2e20d: mov rcx, rax
    rcx = v8225;

    // 0x142a2e210: shr rcx, 0x3c
    rcx = t285;

    // 0x142a2e214: mov rdx, rax
    rdx = v8225;

    // 0x142a2e217: shr rdx, 0x20
    rdx = t286;

    // 0x142a2e21b: shr rdx, cl
    rdx = t287;

    // 0x142a2e21e: xor rdx, rax
    rdx = t288;

    // 0x142a2e221: imul rdx, r8
    rdx = t289;

    // 0x142a2e225: xor rdx, rsi
    rdx = t290;

    // 0x142a2e232: add rcx, rdx
    rcx = t291;

    // 0x142a2e235: sub rdx, r10
    rdx = v8265;

    // 0x142a2e238: mov rax, qword ptr [rbp - 0x20]
    rax = v8088;

    // 0x142a2e23c: sub rdx, rax
    rdx = t292;

    // 0x142a2e249: add rsi, rdx
    rsi = t293;

    // 0x142a2e24c: mov r8, qword ptr [rbp - 0x68]
    r8 = v7610;

    // 0x142a2e250: add r10, r8
    r10 = v8310;

    // 0x142a2e253: add r10, rax
    r10 = t294;

    // 0x142a2e260: add rax, r10
    rax = t295;

    // 0x142a2e263: mov r10, qword ptr [rbp - 8]
    r10 = v8169;

    // 0x142a2e267: imul rsi, r10
    rsi = t296;

    // 0x142a2e26b: add rax, rsi
    rax = t297;

    // 0x142a2e26e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7623;

    // 0x142a2e275: imul r9, rdi
    r9 = t298;

    // 0x142a2e279: add r9, rdx
    r9 = t299;

    // 0x142a2e285: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7636;

    // 0x142a2e289: sub r11, rdx
    r11 = t300;

    // 0x142a2e28c: imul r11, rdi
    r11 = t301;

    // 0x142a2e290: add r11, rdx
    r11 = t302;

    // 0x142a2e2a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7664;

    // 0x142a2e2a4: sub r14, rdx
    r14 = t303;

    // 0x142a2e2a7: imul r14, rdi
    r14 = t304;

    // 0x142a2e2ab: add r14, rdx
    r14 = t305;

    // 0x142a2e2b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7205;

    // 0x142a2e2bd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7677;

    // 0x142a2e2c4: sub rsi, rdx
    rsi = t306;

    // 0x142a2e2c7: imul rsi, rdi
    rsi = t307;

    // 0x142a2e2cb: add rsi, rdx
    rsi = t308;

    // 0x142a2e2d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7690;

    // 0x142a2e2dd: sub r15, rdx
    r15 = t309;

    // 0x142a2e2e0: imul r15, rdi
    r15 = t310;

    // 0x142a2e2e4: add r15, rdx
    r15 = t311;

    // 0x142a2e2ef: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7703;

    // 0x142a2e2f6: sub r13, rdx
    r13 = t312;

    // 0x142a2e2f9: imul r13, rdi
    r13 = t313;

    // 0x142a2e2fd: add r13, rdx
    r13 = t314;

    // 0x142a2e308: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7716;

    // 0x142a2e30f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8122;

    // 0x142a2e313: sub rsi, rdx
    rsi = t315;

    // 0x142a2e316: imul rsi, rdi
    rsi = t316;

    // 0x142a2e31a: add rsi, rdx
    rsi = t317;

    // 0x142a2e325: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8151;

    // 0x142a2e33b: xor rdx, qword ptr [rbp - 0x40]
    rdx = t318;

    // 0x142a2e349: add rsi, rdx
    rsi = t319;

    // 0x142a2e354: imul rcx, r10
    rcx = t320;

    // 0x142a2e358: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7651;

    // 0x142a2e35c: add r8, rsi
    r8 = t321;

    // 0x142a2e369: add rdx, r8
    rdx = t322;

    // 0x142a2e36c: add rdx, rcx
    rdx = t323;

    // 0x142a2e381: imul rcx, rdi
    rcx = t324;

    // 0x142a2e385: add rcx, rsi
    rcx = t325;

    // 0x142a2e392: add rdx, rcx
    rdx = t326;

    // 0x142a2e395: add rdx, rax
    rdx = t327;

    // 0x142a2e39f: pop rbp
    rbp = v6736;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8633;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8676;

    // 0x14038d65a: mov rsp, r12
    rsp = v6726;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t328;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t329;
    zmm0 = t330;
    zmm0 = t331;
    zmm0 = t332;
    zmm0 = t333;
    zmm0 = t334;
    zmm0 = t335;
    zmm0 = t336;
    zmm0 = t337;
    zmm0 = t338;
    zmm0 = t339;

    // 0x14038d675: add rsp, rax
    rsp = t340;

    // 0x14038d691: mov r12, rsp
    r12 = v9548;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t341;

    // 0x14038d698: sub rsp, 8
    rsp = t342;

    // 0x14190f732: mov rax, qword ptr [r12]
    rax = v8344;

    // 0x14190f740: add rcx, rax
    rcx = t343;

    // 0x14190f751: add rdx, rax
    rdx = t344;

    // 0x14190f75c: add rcx, qword ptr [r12 + 0xc0]
    rcx = t345;

    // 0x14190f76e: add rax, rcx
    rax = t346;

    // 0x142a2dce8: push rbp
    rsp = t347;

    // 0x142a2dce9: mov rbp, rsp
    rbp = v9640;

    // 0x142a2dcec: sub rsp, 0xb0
    rsp = t348;

    // 0x142a2dcfb: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v9601;

    // 0x142a2dd13: seta r14b
    r14 = t349;

    // 0x142a2dd21: xor rdx, rsi
    rdx = t350;

    // 0x142a2dd28: lea rax, [rbp - 0xb0]
    rax = t351;

    // 0x142a2dd2f: sub rcx, rax
    rcx = t352;

    // 0x142a2dd32: add rdx, rcx
    rdx = t353;

    // 0x142a2dd3f: add r15, rdx
    r15 = t354;

    // 0x142a2dd4c: xor rdx, rsi
    rdx = t355;

    // 0x142a2dd59: add rax, rdx
    rax = t356;

    // 0x142a2dd6a: xor rdx, rsi
    rdx = t357;

    // 0x142a2dd6d: add rdx, rcx
    rdx = t358;

    // 0x142a2dd7a: add rax, rdx
    rax = t359;

    // 0x142a2dd8b: xor rdx, rsi
    rdx = t360;

    // 0x142a2dd8e: add rdx, rcx
    rdx = t361;

    // 0x142a2dd9b: add rdi, rdx
    rdi = t362;

    // 0x142a2ddac: xor rdx, rsi
    rdx = t363;

    // 0x142a2ddaf: add rdx, rcx
    rdx = t364;

    // 0x142a2ddbc: add r11, rdx
    r11 = t365;

    // 0x142a2ddc9: xor rdx, rsi
    rdx = t366;

    // 0x142a2ddcc: add rdx, rcx
    rdx = t367;

    // 0x142a2ddd9: add rax, rdx
    rax = t368;

    // 0x142a2ddea: xor rdx, rsi
    rdx = t369;

    // 0x142a2dded: add rdx, rcx
    rdx = t370;

    // 0x142a2ddfa: add rdi, rdx
    rdi = t371;

    // 0x142a2de0b: xor rdx, rsi
    rdx = t372;

    // 0x142a2de0e: add rdx, rcx
    rdx = t373;

    // 0x142a2de1b: add rdi, rdx
    rdi = t374;

    // 0x142a2de2c: xor rdx, rsi
    rdx = t375;

    // 0x142a2de2f: add rdx, rcx
    rdx = t376;

    // 0x142a2de3c: add rdi, rdx
    rdi = t377;

    // 0x142a2de4d: xor rdx, rsi
    rdx = t378;

    // 0x142a2de50: add rdx, rcx
    rdx = t379;

    // 0x142a2de65: mov r8, rcx
    r8 = v10035;

    // 0x142a2de68: mov r9, rcx
    r9 = v10035;

    // 0x142a2de6b: xor r8, rsi
    r8 = v10037;

    // 0x142a2de72: mov rcx, r8
    rcx = v10050;

    // 0x142a2de79: mov rdi, r8
    rdi = v10050;

    // 0x142a2de8d: add rax, rdx
    rax = t380;

    // 0x142a2dea1: mov r8, r9
    r8 = v10041;

    // 0x142a2dea4: mov rbx, r9
    rbx = v10041;

    // 0x142a2dea7: xor r8, rsi
    r8 = v10100;

    // 0x142a2deae: mov rcx, r8
    rcx = v10113;

    // 0x142a2deb5: mov rdx, r8
    rdx = v10113;

    // 0x142a2ded3: mov r10, rbx
    r10 = v10104;

    // 0x142a2ded6: xor r10, r9
    r10 = v10160;

    // 0x142a2dedd: mov rcx, r10
    rcx = v10171;

    // 0x142a2dee4: mov r8, r10
    r8 = v10171;

    // 0x142a2df0f: mov r9, rbx
    r9 = v10104;

    // 0x142a2df12: mov r13, rbx
    r13 = v10104;

    // 0x142a2df1c: xor r9, rdi
    r9 = v10228;

    // 0x142a2df23: mov rcx, r9
    rcx = v10252;

    // 0x142a2df2a: mov r10, r9
    r10 = v10252;

    // 0x142a2df5c: imul r15, r14
    r15 = t381;

    // 0x142a2df60: mov r8, qword ptr [rbp - 0x30]
    r8 = v9782;

    // 0x142a2df64: imul r8, r14
    r8 = t382;

    // 0x142a2df6c: mov r8, qword ptr [rbp - 0x18]
    r8 = v9820;

    // 0x142a2df70: imul r8, r14
    r8 = t383;

    // 0x142a2df78: imul r11, r14
    r11 = t384;

    // 0x142a2df80: mov r11, qword ptr [rbp - 0x28]
    r11 = v9885;

    // 0x142a2df84: imul r11, r14
    r11 = t385;

    // 0x142a2df88: mov r8, qword ptr [rbp - 0x10]
    r8 = v9923;

    // 0x142a2df8c: imul r8, r14
    r8 = t386;

    // 0x142a2df94: mov r8, qword ptr [rbp - 8]
    r8 = v9961;

    // 0x142a2df98: imul r8, r14
    r8 = t387;

    // 0x142a2dfa0: mov r8, qword ptr [rbp - 0x38]
    r8 = v9999;

    // 0x142a2dfa4: imul r8, r14
    r8 = t388;

    // 0x142a2dfac: imul rax, r14
    rax = t389;

    // 0x142a2dfc6: mov r8, r13
    r8 = v10232;

    // 0x142a2dfc9: xor r8, rdi
    r8 = v10469;

    // 0x142a2dfd0: mov rcx, r8
    rcx = v10480;

    // 0x142a2dfd7: mov r9, r8
    r9 = v10480;

    // 0x142a2dfe1: mov rcx, qword ptr [r12]
    rcx = v9580;

    // 0x142a2dfe9: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8366;

    // 0x142a2dff2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8410;

    // 0x142a2dffb: mov r13, qword ptr [r12 + 0x88]
    r13 = v8208;

    // 0x142a2e00f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8454;

    // 0x142a2e01b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v8489;

    // 0x142a2e02a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8522;

    // 0x142a2e039: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8555;

    // 0x142a2e048: mov rcx, qword ptr [r12 + 0x158]
    rcx = v8590;

    // 0x142a2e057: lea r14, [rbp - 0xb0]
    r14 = t351;

    // 0x142a2e05e: mov rax, qword ptr [rbp - 0x20]
    rax = v9744;

    // 0x142a2e095: mov rdx, r13
    rdx = v10548;

    // 0x142a2e098: xor rdx, rdi
    rdx = t390;

    // 0x142a2e09b: imul rdx, rdi
    rdx = t391;

    // 0x142a2e09f: mov rcx, rdx
    rcx = v10702;

    // 0x142a2e0a2: shr rcx, 0x3c
    rcx = t392;

    // 0x142a2e0a6: mov rax, rdx
    rax = v10702;

    // 0x142a2e0a9: shr rax, 0x20
    rax = t393;

    // 0x142a2e0ad: shr rax, cl
    rax = t394;

    // 0x142a2e0b0: xor rax, rdx
    rax = t395;

    // 0x142a2e0bd: mov r9, r13
    r9 = v10548;

    // 0x142a2e0c0: xor r9, r8
    r9 = t396;

    // 0x142a2e0c3: imul r9, r8
    r9 = t397;

    // 0x142a2e0c7: mov rcx, r9
    rcx = v10749;

    // 0x142a2e0ca: shr rcx, 0x3c
    rcx = t398;

    // 0x142a2e0ce: mov rsi, r9
    rsi = v10749;

    // 0x142a2e0d1: shr rsi, 0x20
    rsi = t399;

    // 0x142a2e0d5: shr rsi, cl
    rsi = t400;

    // 0x142a2e0d8: imul rax, rdi
    rax = t401;

    // 0x142a2e0dc: xor rsi, r9
    rsi = t402;

    // 0x142a2e0df: imul rsi, r8
    rsi = t403;

    // 0x142a2e0e3: xor rax, rsi
    rax = t404;

    // 0x142a2e0f0: mov r8, r13
    r8 = v10548;

    // 0x142a2e0f7: xor r8, rdx
    r8 = t405;

    // 0x142a2e0fa: imul r8, rdx
    r8 = t406;

    // 0x142a2e0fe: mov rcx, r8
    rcx = v10822;

    // 0x142a2e101: shr rcx, 0x3c
    rcx = t407;

    // 0x142a2e105: mov r9, r8
    r9 = v10822;

    // 0x142a2e108: shr r9, 0x20
    r9 = t408;

    // 0x142a2e10c: shr r9, cl
    r9 = t409;

    // 0x142a2e119: xor rcx, rax
    rcx = t410;

    // 0x142a2e11c: xor r9, r8
    r9 = t411;

    // 0x142a2e11f: imul r9, rdx
    r9 = t412;

    // 0x142a2e123: xor r9, rsi
    r9 = t413;

    // 0x142a2e130: xor rax, r9
    rax = t414;

    // 0x142a2e133: or rax, rcx
    rax = t415;

    // 0x142a2e140: mov r8, r13
    r8 = v10548;

    // 0x142a2e143: xor r8, rdx
    r8 = t416;

    // 0x142a2e146: imul r8, rdx
    r8 = t417;

    // 0x142a2e14a: mov rcx, r8
    rcx = v10905;

    // 0x142a2e14d: shr rcx, 0x3c
    rcx = t418;

    // 0x142a2e151: mov r9, r8
    r9 = v10905;

    // 0x142a2e154: shr r9, 0x20
    r9 = t419;

    // 0x142a2e158: shr r9, cl
    r9 = t420;

    // 0x142a2e15b: xor r9, r8
    r9 = t421;

    // 0x142a2e15e: imul r9, rdx
    r9 = t422;

    // 0x142a2e162: xor r9, rsi
    r9 = t423;

    // 0x142a2e16f: xor rcx, r9
    rcx = t424;

    // 0x142a2e172: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9683;

    // 0x142a2e176: mov ebx, edx
    rbx = t425;

    // 0x142a2e178: and bl, byte ptr [rbp - 0x40]
    rbx = t426;

    // 0x142a2e185: sub r8, r10
    r8 = v10973;

    // 0x142a2e188: movzx edi, bl
    rdi = t427;

    // 0x142a2e18b: imul r8, rdi
    r8 = t428;

    // 0x142a2e193: or rcx, rax
    rcx = t429;

    // 0x142a2e196: mov rax, r14
    rax = v10628;

    // 0x142a2e199: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10334;

    // 0x142a2e19d: mov r13, qword ptr [rcx + r14]
    r13 = v10630;

    // 0x142a2e1a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10351;

    // 0x142a2e1a5: mov r15, qword ptr [rcx + r14]
    r15 = v10630;

    // 0x142a2e1a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10366;

    // 0x142a2e1ad: mov rcx, qword ptr [rcx + r14]
    rcx = v10630;

    // 0x142a2e1b5: mov rbx, qword ptr [r11 + r14]
    rbx = v10630;

    // 0x142a2e1b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10389;

    // 0x142a2e1bd: mov r9, qword ptr [rcx + r14]
    r9 = v10630;

    // 0x142a2e1c1: mov rcx, qword ptr [rbp - 8]
    rcx = v10406;

    // 0x142a2e1c5: mov r14, qword ptr [rcx + r14]
    r14 = v10630;

    // 0x142a2e1c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10423;

    // 0x142a2e1cd: mov r11, qword ptr [rcx + rax]
    r11 = v10630;

    // 0x142a2e1d1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10438;

    // 0x142a2e1d5: mov rax, qword ptr [rcx + rax]
    rax = v10630;

    // 0x142a2e1e2: sete al
    rax = t430;

    // 0x142a2e1e5: and eax, edx
    rax = t431;

    // 0x142a2e1eb: or rdi, rax
    rdi = t432;

    // 0x142a2e1ee: mov rax, qword ptr [rbp - 0x48]
    rax = v10548;

    // 0x142a2e1f2: sub rbx, rax
    rbx = t433;

    // 0x142a2e1f5: imul rbx, rdi
    rbx = t434;

    // 0x142a2e1f9: add rbx, rax
    rbx = t435;

    // 0x142a2e206: xor rax, r8
    rax = t436;

    // 0x142a2e209: imul rax, r8
    rax = t437;

    // 0x142a2e20d: mov rcx, rax
    rcx = v11124;

    // 0x142a2e210: shr rcx, 0x3c
    rcx = t438;

    // 0x142a2e214: mov rdx, rax
    rdx = v11124;

    // 0x142a2e217: shr rdx, 0x20
    rdx = t439;

    // 0x142a2e21b: shr rdx, cl
    rdx = t440;

    // 0x142a2e21e: xor rdx, rax
    rdx = t441;

    // 0x142a2e221: imul rdx, r8
    rdx = t442;

    // 0x142a2e225: xor rdx, rsi
    rdx = t443;

    // 0x142a2e232: add rcx, rdx
    rcx = t444;

    // 0x142a2e235: sub rdx, r10
    rdx = v11164;

    // 0x142a2e238: mov rax, qword ptr [rbp - 0x20]
    rax = v10987;

    // 0x142a2e23c: sub rdx, rax
    rdx = t445;

    // 0x142a2e249: add rsi, rdx
    rsi = t446;

    // 0x142a2e24c: mov r8, qword ptr [rbp - 0x68]
    r8 = v10509;

    // 0x142a2e250: add r10, r8
    r10 = v11209;

    // 0x142a2e253: add r10, rax
    r10 = t447;

    // 0x142a2e260: add rax, r10
    rax = t448;

    // 0x142a2e263: mov r10, qword ptr [rbp - 8]
    r10 = v11068;

    // 0x142a2e267: imul rsi, r10
    rsi = t449;

    // 0x142a2e26b: add rax, rsi
    rax = t450;

    // 0x142a2e26e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10522;

    // 0x142a2e272: sub r9, rdx
    r9 = t451;

    // 0x142a2e275: imul r9, rdi
    r9 = t452;

    // 0x142a2e279: add r9, rdx
    r9 = t453;

    // 0x142a2e285: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10535;

    // 0x142a2e289: sub r11, rdx
    r11 = t454;

    // 0x142a2e28c: imul r11, rdi
    r11 = t455;

    // 0x142a2e290: add r11, rdx
    r11 = t456;

    // 0x142a2e2a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10563;

    // 0x142a2e2a4: sub r14, rdx
    r14 = t457;

    // 0x142a2e2a7: imul r14, rdi
    r14 = t458;

    // 0x142a2e2ab: add r14, rdx
    r14 = t459;

    // 0x142a2e2b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10104;

    // 0x142a2e2bd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10576;

    // 0x142a2e2c4: sub rsi, rdx
    rsi = v11374;

    // 0x142a2e2c7: imul rsi, rdi
    rsi = t460;

    // 0x142a2e2cb: add rsi, rdx
    rsi = v11384;

    // 0x142a2e2d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10589;

    // 0x142a2e2dd: sub r15, rdx
    r15 = t461;

    // 0x142a2e2e0: imul r15, rdi
    r15 = t462;

    // 0x142a2e2e4: add r15, rdx
    r15 = t463;

    // 0x142a2e2ef: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10602;

    // 0x142a2e2f6: sub r13, rdx
    r13 = t464;

    // 0x142a2e2f9: imul r13, rdi
    r13 = t465;

    // 0x142a2e2fd: add r13, rdx
    r13 = t466;

    // 0x142a2e308: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10615;

    // 0x142a2e30f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11021;

    // 0x142a2e313: sub rsi, rdx
    rsi = t467;

    // 0x142a2e316: imul rsi, rdi
    rsi = t468;

    // 0x142a2e31a: add rsi, rdx
    rsi = t469;

    // 0x142a2e325: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11050;

    // 0x142a2e33b: xor rdx, qword ptr [rbp - 0x40]
    rdx = t470;

    // 0x142a2e349: add rsi, rdx
    rsi = t471;

    // 0x142a2e354: imul rcx, r10
    rcx = t472;

    // 0x142a2e358: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10550;

    // 0x142a2e35c: add r8, rsi
    r8 = t473;

    // 0x142a2e369: add rdx, r8
    rdx = t474;

    // 0x142a2e36c: add rdx, rcx
    rdx = t475;

    // 0x142a2e381: imul rcx, rdi
    rcx = t476;

    // 0x142a2e385: add rcx, rsi
    rcx = t477;

    // 0x142a2e392: add rdx, rcx
    rdx = t478;

    // 0x142a2e395: add rdx, rax
    rdx = t479;

    // 0x142a2e398: add rsp, 0xb0
    rsp = t480;

    // 0x142a2e39f: pop rbp
    rbp = v8735;
    rsp = t481;

    // 0x1403a2c49: mov rsp, r12
    rsp = v9557;

    // 0x1403a2c4c: call 0x14038d18e
    rsp = t482;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6006;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11265;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11309;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11107;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6080;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11353;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11388;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11421;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11454;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11489;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6491;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t483;

    // 0x1403a2c51: lea rsp, [rsp + 0x1c0]
    rsp = t484;

    // 0x1403a2c59: ret
    rsp = t485;

    // 0x140437c97: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x140437c9c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t507;
    *(uint8_t*)0x7fff001feece = t508;
    *(uint8_t*)0x7fff001feecd = t509;
    *(uint8_t*)0x7fff001feecc = t510;
    *(uint8_t*)0x7fff001feecb = t511;
    *(uint8_t*)0x7fff001feeca = t512;
    *(uint8_t*)0x7fff001feec9 = t513;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t514;
    *(uint8_t*)0x7fff001fee26 = t515;
    *(uint8_t*)0x7fff001fee25 = t516;
    *(uint8_t*)0x7fff001fee24 = t517;
    *(uint8_t*)0x7fff001fee23 = t518;
    *(uint8_t*)0x7fff001fee22 = t519;
    *(uint8_t*)0x7fff001fee21 = t520;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t549;
    *(uint8_t*)0x7fff001fef96 = t550;
    *(uint8_t*)0x7fff001fef95 = t551;
    *(uint8_t*)0x7fff001fef94 = t552;
    *(uint8_t*)0x7fff001fef93 = t553;
    *(uint8_t*)0x7fff001fef92 = t554;
    *(uint8_t*)0x7fff001fef91 = t555;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140437ca6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230c0c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230c0d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422a160e: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a161e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1422a1643: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2697647cd2397d6;

    // 0x1422a164c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x1422a1664: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa2fea0fa067ca96;

    // 0x1422a166a: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1422a1677: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa2fea0fa067ca95;

    // 0x1422a1685: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2899;

    // 0x1422a1693: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x1422a1727: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t577;
    *(uint8_t*)0x7fff001fee26 = t578;
    *(uint8_t*)0x7fff001fee25 = t579;
    *(uint8_t*)0x7fff001fee24 = t580;
    *(uint8_t*)0x7fff001fee23 = t581;
    *(uint8_t*)0x7fff001fee22 = t582;
    *(uint8_t*)0x7fff001fee21 = t583;
    *(uint64_t*)0x7fff001fee20 = v3088;

    // 0x1422a1735: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v2973;

    // 0x1422a175b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t591;
    *(uint8_t*)0x7fff001fedf6 = t592;
    *(uint8_t*)0x7fff001fedf5 = t593;
    *(uint8_t*)0x7fff001fedf4 = t594;
    *(uint8_t*)0x7fff001fedf3 = t595;
    *(uint8_t*)0x7fff001fedf2 = t596;
    *(uint8_t*)0x7fff001fedf1 = t597;
    *(uint64_t*)0x7fff001fedf0 = v3064;

    // 0x1422a176f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t598;
    *(uint8_t*)0x7fff001fee2e = t599;
    *(uint8_t*)0x7fff001fee2d = t600;
    *(uint8_t*)0x7fff001fee2c = t601;
    *(uint8_t*)0x7fff001fee2b = t602;
    *(uint8_t*)0x7fff001fee2a = t603;
    *(uint8_t*)0x7fff001fee29 = t604;
    *(uint64_t*)0x7fff001fee28 = v3188;

    // 0x1422a17dc: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t605;
    *(uint8_t*)0x7fff001fed7e = t606;
    *(uint8_t*)0x7fff001fed7d = t607;
    *(uint8_t*)0x7fff001fed7c = t608;
    *(uint8_t*)0x7fff001fed7b = t609;
    *(uint8_t*)0x7fff001fed7a = t610;
    *(uint8_t*)0x7fff001fed79 = t611;
    *(uint64_t*)0x7fff001fed78 = v3308;

    // 0x1422a1826: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3264;

    // 0x1422a1869: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1422a18c1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x96d94c8385e849a8;

    // 0x1422a18d2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3603;

    // 0x1422a18e6: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3636;

    // 0x1422a18f3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3651;

    // 0x1422a190d: movzx edi, cl
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x1422a1913: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t614;
    *(uint8_t*)0x7fff001fee06 = t615;
    *(uint8_t*)0x7fff001fee05 = t616;
    *(uint8_t*)0x7fff001fee04 = t617;
    *(uint8_t*)0x7fff001fee03 = t618;
    *(uint8_t*)0x7fff001fee02 = t619;
    *(uint8_t*)0x7fff001fee01 = t620;
    *(uint64_t*)0x7fff001fee00 = v3707;

    // 0x1422a194d: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3544;

    // 0x1422a1959: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t621;
    *(uint8_t*)0x7fff001fed56 = t622;
    *(uint8_t*)0x7fff001fed55 = t623;
    *(uint8_t*)0x7fff001fed54 = t624;
    *(uint8_t*)0x7fff001fed53 = t625;
    *(uint8_t*)0x7fff001fed52 = t626;
    *(uint8_t*)0x7fff001fed51 = t627;
    *(uint64_t*)0x7fff001fed50 = v3768;

    // 0x1422a1968: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t628;
    *(uint8_t*)0x7fff001fed5e = t629;
    *(uint8_t*)0x7fff001fed5d = t630;
    *(uint8_t*)0x7fff001fed5c = t631;
    *(uint8_t*)0x7fff001fed5b = t632;
    *(uint8_t*)0x7fff001fed5a = t633;
    *(uint8_t*)0x7fff001fed59 = t634;
    *(uint64_t*)0x7fff001fed58 = v3783;

    // 0x1422a1973: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3798;

    // 0x1422a197b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t635;
    *(uint8_t*)0x7fff001fed66 = t636;
    *(uint8_t*)0x7fff001fed65 = t637;
    *(uint8_t*)0x7fff001fed64 = t638;
    *(uint8_t*)0x7fff001fed63 = t639;
    *(uint8_t*)0x7fff001fed62 = t640;
    *(uint8_t*)0x7fff001fed61 = t641;
    *(uint64_t*)0x7fff001fed60 = v3811;

    // 0x1422a198d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t642;
    *(uint8_t*)0x7fff001fed76 = t643;
    *(uint8_t*)0x7fff001fed75 = t644;
    *(uint8_t*)0x7fff001fed74 = t645;
    *(uint8_t*)0x7fff001fed73 = t646;
    *(uint8_t*)0x7fff001fed72 = t647;
    *(uint8_t*)0x7fff001fed71 = t648;
    *(uint64_t*)0x7fff001fed70 = v3826;

    // 0x1422a199b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3839;

    // 0x1422a19a6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3852;

    // 0x1422a19b4: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t649;
    *(uint8_t*)0x7fff001fed4e = t650;
    *(uint8_t*)0x7fff001fed4d = t651;
    *(uint8_t*)0x7fff001fed4c = t652;
    *(uint8_t*)0x7fff001fed4b = t653;
    *(uint8_t*)0x7fff001fed4a = t654;
    *(uint8_t*)0x7fff001fed49 = t655;
    *(uint64_t*)0x7fff001fed48 = v3865;

    // 0x1422a19c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t656;
    *(uint8_t*)0x7fff001fed3e = t657;
    *(uint8_t*)0x7fff001fed3d = t658;
    *(uint8_t*)0x7fff001fed3c = t659;
    *(uint8_t*)0x7fff001fed3b = t660;
    *(uint8_t*)0x7fff001fed3a = t661;
    *(uint8_t*)0x7fff001fed39 = t662;
    *(uint64_t*)0x7fff001fed38 = v3878;

    // 0x1422a19da: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fed9f = t642;
    *(uint8_t*)0x7fff001fed9e = t643;
    *(uint8_t*)0x7fff001fed9d = t644;
    *(uint8_t*)0x7fff001fed9c = t645;
    *(uint8_t*)0x7fff001fed9b = t646;
    *(uint8_t*)0x7fff001fed9a = t647;
    *(uint8_t*)0x7fff001fed99 = t648;
    *(uint64_t*)0x7fff001fed98 = v3826;

    // 0x1422a1a35: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fed98 = v3976;

    // 0x1422a1a63: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t663;
    *(uint8_t*)0x7fff001fedde = t664;
    *(uint8_t*)0x7fff001feddd = t665;
    *(uint8_t*)0x7fff001feddc = t666;
    *(uint8_t*)0x7fff001feddb = t667;
    *(uint8_t*)0x7fff001fedda = t668;
    *(uint8_t*)0x7fff001fedd9 = t669;
    *(uint64_t*)0x7fff001fedd8 = v4034;

    // 0x1422a1a74: mov ebx, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x1422a1a77: and ebx, esi
    *(bytes<0>*)<sym> = t671;

    // 0x1422a1a79: lea edx, [r9 + 0x1c]
    *(bytes<0>*)<sym> = t672;

    // 0x1422a1a7d: and edx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x1422a1a89: mov r9d, r8d
    *(bytes<0>*)<sym> = t674;

    // 0x1422a1a8c: and r9d, esi
    *(bytes<0>*)<sym> = t675;

    // 0x1422a1a8f: cmp edx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x1422a1a91: adc r8d, 0
    *(bytes<0>*)<sym> = t677;

    // 0x1422a1a95: and esi, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x1422a1aa6: cmp esi, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1422a1aba: movzx edx, r8b
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1422a1acf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4206;

    // 0x1422a1b02: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x4d68e;

    // 0x1422a1b08: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffe6b47;

    // 0x1422a1b19: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4347;

    // 0x1422a1c45: cmp r11, rax
    *(bytes<0>*)<sym> = t682;

    // 0x1422a1c4c: and r12d, esi
    *(bytes<0>*)<sym> = t683;

    // 0x1422a1c60: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8b3810f937205bc;

    // 0x1422a1d53: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5005;

    // 0x1422a1d6e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t684;
    *(uint8_t*)0x7fff001fee16 = t685;
    *(uint8_t*)0x7fff001fee15 = t686;
    *(uint8_t*)0x7fff001fee14 = t687;
    *(uint8_t*)0x7fff001fee13 = t688;
    *(uint8_t*)0x7fff001fee12 = t689;
    *(uint8_t*)0x7fff001fee11 = t690;
    *(uint64_t*)0x7fff001fee10 = v5035;

    // 0x1422a1d91: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5085;

    // 0x1422a1df1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5213;

    // 0x1422a1e41: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5306;

    // 0x1422a1eb1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5445;

    // 0x1422a1ef8: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t691;
    *(uint8_t*)0x7fff001fedf6 = t692;
    *(uint8_t*)0x7fff001fedf5 = t693;
    *(uint8_t*)0x7fff001fedf4 = t694;
    *(uint8_t*)0x7fff001fedf3 = t695;
    *(uint8_t*)0x7fff001fedf2 = t696;
    *(uint8_t*)0x7fff001fedf1 = t697;
    *(uint64_t*)0x7fff001fedf0 = v5555;

    // 0x1422a1f08: mov esi, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x1422a1f0b: and esi, edi
    *(bytes<0>*)<sym> = t699;

    // 0x1422a1f13: mov eax, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x1422a1f16: and eax, r8d
    *(bytes<0>*)<sym> = t700;

    // 0x1422a1f19: add eax, eax
    *(bytes<0>*)<sym> = t701;

    // 0x1422a1f1b: add r8d, r9d
    *(bytes<0>*)<sym> = t702;

    // 0x1422a1f1e: and r8d, edi
    *(bytes<0>*)<sym> = t703;

    // 0x1422a1f21: neg eax
    *(bytes<0>*)<sym> = t704;

    // 0x1422a1f23: add eax, r9d
    *(bytes<0>*)<sym> = t705;

    // 0x1422a1f26: add eax, 0xacb412
    *(bytes<0>*)<sym> = t706;

    // 0x1422a1f2b: and eax, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1422a1f34: mov edx, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x1422a1f36: and edx, edi
    *(bytes<0>*)<sym> = t709;

    // 0x1422a1f3f: and r11d, 0x16ea9a2
    *(bytes<0>*)<sym> = t710;

    // 0x1422a1f49: cmp eax, r8d
    *(bytes<0>*)<sym> = t711;

    // 0x1422a1f50: cmp r8d, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1422a1f53: adc ecx, 0xb754d1
    *(bytes<0>*)<sym> = t713;

    // 0x1422a1f5b: sub esi, r11d
    *(bytes<0>*)<sym> = t714;

    // 0x1422a1f5e: sub esi, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x1422a1f6b: and r8d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x1422a1f6e: and ecx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x1422a1f7b: and r9d, 0x3ff8
    *(bytes<0>*)<sym> = t718;

    // 0x1422a1f84: cmp r8d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x1422a1f8b: or r11d, r15d
    *(bytes<0>*)<sym> = t720;

    // 0x1422a1f8e: neg r11d
    *(bytes<0>*)<sym> = t721;

    // 0x1422a1f94: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t722;

    // 0x1422a1f9f: and r8d, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x1422a1fa2: or r8d, edi
    *(bytes<0>*)<sym> = t724;

    // 0x1422a1fa5: or r8d, r9d
    *(bytes<0>*)<sym> = t725;

    // 0x1422a1fa8: cmp ecx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x1422a1fc0: mov dword ptr [rcx + rdx], edi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1422a1fc3: sub esi, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x1422a1fd3: add esi, 0x1ffc
    *(bytes<0>*)<sym> = t728;

    // 0x1422a1ff5: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5974;

    // 0x1422a2011: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = t729;
    *(uint8_t*)0x7fff001fee46 = t730;
    *(uint8_t*)0x7fff001fee45 = t731;
    *(uint8_t*)0x7fff001fee44 = t732;
    *(uint8_t*)0x7fff001fee43 = t733;
    *(uint8_t*)0x7fff001fee42 = t734;
    *(uint8_t*)0x7fff001fee41 = t735;
    *(uint64_t*)0x7fff001fee40 = v5563;

    // 0x1422a2014: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t736;
    *(uint8_t*)0x7fff001fee4e = t737;
    *(uint8_t*)0x7fff001fee4d = t738;
    *(uint8_t*)0x7fff001fee4c = t739;
    *(uint8_t*)0x7fff001fee4b = t740;
    *(uint8_t*)0x7fff001fee4a = t741;
    *(uint8_t*)0x7fff001fee49 = t742;
    *(uint64_t*)0x7fff001fee48 = v6006;

    // 0x1422a2030: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t743;
    *(uint8_t*)0x7fff001fee76 = t744;
    *(uint8_t*)0x7fff001fee75 = t745;
    *(uint8_t*)0x7fff001fee74 = t746;
    *(uint8_t*)0x7fff001fee73 = t747;
    *(uint8_t*)0x7fff001fee72 = t748;
    *(uint8_t*)0x7fff001fee71 = t749;
    *(uint64_t*)0x7fff001fee70 = v6048;

    // 0x1422a203b: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t750;
    *(uint8_t*)0x7fff001fee96 = t751;
    *(uint8_t*)0x7fff001fee95 = t752;
    *(uint8_t*)0x7fff001fee94 = t753;
    *(uint8_t*)0x7fff001fee93 = t754;
    *(uint8_t*)0x7fff001fee92 = t755;
    *(uint8_t*)0x7fff001fee91 = t756;
    *(uint64_t*)0x7fff001fee90 = v6067;

    // 0x1422a2046: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v6080;

    // 0x1422a209b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6158;

    // 0x1422a20ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6104;

    // 0x1422a216f: mov qword ptr [r10 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v6353;

    // 0x1422a219a: mov qword ptr [r10 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v6388;

    // 0x1422a21b7: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t764;
    *(uint8_t*)0x7fff001fef9e = t765;
    *(uint8_t*)0x7fff001fef9d = t766;
    *(uint8_t*)0x7fff001fef9c = t767;
    *(uint8_t*)0x7fff001fef9b = t768;
    *(uint8_t*)0x7fff001fef9a = t769;
    *(uint8_t*)0x7fff001fef99 = t770;
    *(uint64_t*)0x7fff001fef98 = v6419;

    // 0x1422a220c: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t771;
    *(uint8_t*)0x7fff001fefb6 = t772;
    *(uint8_t*)0x7fff001fefb5 = t773;
    *(uint8_t*)0x7fff001fefb4 = t774;
    *(uint8_t*)0x7fff001fefb3 = t775;
    *(uint8_t*)0x7fff001fefb2 = t776;
    *(uint8_t*)0x7fff001fefb1 = t777;
    *(uint64_t*)0x7fff001fefb0 = v6491;

    // 0x1422a2246: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6568;

    // 0x1422a226f: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t778;
    *(uint8_t*)0x7fff001fefe6 = t779;
    *(uint8_t*)0x7fff001fefe5 = t780;
    *(uint8_t*)0x7fff001fefe4 = t781;
    *(uint8_t*)0x7fff001fefe3 = t782;
    *(uint8_t*)0x7fff001fefe2 = t783;
    *(uint8_t*)0x7fff001fefe1 = t784;
    *(uint64_t*)0x7fff001fefe0 = v6619;

    // 0x142a2dce8: push rbp
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v6736;

    // 0x142a2dd10: cmp rsi, rax
    *(bytes<0>*)<sym> = t792;

    // 0x142a2dd24: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t793;
    *(uint8_t*)0x7fff001fedf6 = t794;
    *(uint8_t*)0x7fff001fedf5 = t795;
    *(uint8_t*)0x7fff001fedf4 = t796;
    *(uint8_t*)0x7fff001fedf3 = t797;
    *(uint8_t*)0x7fff001fedf2 = t798;
    *(uint8_t*)0x7fff001fedf1 = t799;
    *(uint64_t*)0x7fff001fedf0 = v6765;

    // 0x142a2dd5c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t800;
    *(uint8_t*)0x7fff001fee16 = t801;
    *(uint8_t*)0x7fff001fee15 = t802;
    *(uint8_t*)0x7fff001fee14 = t803;
    *(uint8_t*)0x7fff001fee13 = t804;
    *(uint8_t*)0x7fff001fee12 = t805;
    *(uint8_t*)0x7fff001fee11 = t806;
    *(uint64_t*)0x7fff001fee10 = v6845;

    // 0x142a2dd7d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t807;
    *(uint8_t*)0x7fff001fee06 = t808;
    *(uint8_t*)0x7fff001fee05 = t809;
    *(uint8_t*)0x7fff001fee04 = t810;
    *(uint8_t*)0x7fff001fee03 = t811;
    *(uint8_t*)0x7fff001fee02 = t812;
    *(uint8_t*)0x7fff001fee01 = t813;
    *(uint64_t*)0x7fff001fee00 = v6883;

    // 0x142a2dd9e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v6921;

    // 0x142a2dddc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t821;
    *(uint8_t*)0x7fff001fee0e = t822;
    *(uint8_t*)0x7fff001fee0d = t823;
    *(uint8_t*)0x7fff001fee0c = t824;
    *(uint8_t*)0x7fff001fee0b = t825;
    *(uint8_t*)0x7fff001fee0a = t826;
    *(uint8_t*)0x7fff001fee09 = t827;
    *(uint64_t*)0x7fff001fee08 = v6986;

    // 0x142a2ddfd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t828;
    *(uint8_t*)0x7fff001fee26 = t829;
    *(uint8_t*)0x7fff001fee25 = t830;
    *(uint8_t*)0x7fff001fee24 = t831;
    *(uint8_t*)0x7fff001fee23 = t832;
    *(uint8_t*)0x7fff001fee22 = t833;
    *(uint8_t*)0x7fff001fee21 = t834;
    *(uint64_t*)0x7fff001fee20 = v7024;

    // 0x142a2de1e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t835;
    *(uint8_t*)0x7fff001fee2e = t836;
    *(uint8_t*)0x7fff001fee2d = t837;
    *(uint8_t*)0x7fff001fee2c = t838;
    *(uint8_t*)0x7fff001fee2b = t839;
    *(uint8_t*)0x7fff001fee2a = t840;
    *(uint8_t*)0x7fff001fee29 = t841;
    *(uint64_t*)0x7fff001fee28 = v7062;

    // 0x142a2de3f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t842;
    *(uint8_t*)0x7fff001fedfe = t843;
    *(uint8_t*)0x7fff001fedfd = t844;
    *(uint8_t*)0x7fff001fedfc = t845;
    *(uint8_t*)0x7fff001fedfb = t846;
    *(uint8_t*)0x7fff001fedfa = t847;
    *(uint8_t*)0x7fff001fedf9 = t848;
    *(uint64_t*)0x7fff001fedf8 = v7100;

    // 0x142a2df15: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xde;
    *(uint8_t*)0x7fff001fed8e = 0xef;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0x42;
    *(uint8_t*)0x7fff001fed8a = 0x6b;
    *(uint8_t*)0x7fff001fed89 = 0x5c;
    *(uint64_t*)0x7fff001fed88 = v7205;

    // 0x142a2df58: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6784;

    // 0x142a2df68: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t849;
    *(uint8_t*)0x7fff001fee06 = t850;
    *(uint8_t*)0x7fff001fee05 = t851;
    *(uint8_t*)0x7fff001fee04 = t852;
    *(uint8_t*)0x7fff001fee03 = t853;
    *(uint8_t*)0x7fff001fee02 = t854;
    *(uint8_t*)0x7fff001fee01 = t855;
    *(uint64_t*)0x7fff001fee00 = v7435;

    // 0x142a2df74: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t856;
    *(uint8_t*)0x7fff001fee1e = t857;
    *(uint8_t*)0x7fff001fee1d = t858;
    *(uint8_t*)0x7fff001fee1c = t859;
    *(uint8_t*)0x7fff001fee1b = t860;
    *(uint8_t*)0x7fff001fee1a = t861;
    *(uint8_t*)0x7fff001fee19 = t862;
    *(uint64_t*)0x7fff001fee18 = v7452;

    // 0x142a2df7c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t863;
    *(uint8_t*)0x7fff001fedde = t864;
    *(uint8_t*)0x7fff001feddd = t865;
    *(uint8_t*)0x7fff001feddc = t866;
    *(uint8_t*)0x7fff001feddb = t867;
    *(uint8_t*)0x7fff001fedda = t868;
    *(uint8_t*)0x7fff001fedd9 = t869;
    *(uint64_t*)0x7fff001fedd8 = v7467;

    // 0x142a2df90: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t870;
    *(uint8_t*)0x7fff001fee26 = t871;
    *(uint8_t*)0x7fff001fee25 = t872;
    *(uint8_t*)0x7fff001fee24 = t873;
    *(uint8_t*)0x7fff001fee23 = t874;
    *(uint8_t*)0x7fff001fee22 = t875;
    *(uint8_t*)0x7fff001fee21 = t876;
    *(uint64_t*)0x7fff001fee20 = v7490;

    // 0x142a2df9c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t877;
    *(uint8_t*)0x7fff001fee2e = t878;
    *(uint8_t*)0x7fff001fee2d = t879;
    *(uint8_t*)0x7fff001fee2c = t880;
    *(uint8_t*)0x7fff001fee2b = t881;
    *(uint8_t*)0x7fff001fee2a = t882;
    *(uint8_t*)0x7fff001fee29 = t883;
    *(uint64_t*)0x7fff001fee28 = v7507;

    // 0x142a2dfa8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t884;
    *(uint8_t*)0x7fff001fedfe = t885;
    *(uint8_t*)0x7fff001fedfd = t886;
    *(uint8_t*)0x7fff001fedfc = t887;
    *(uint8_t*)0x7fff001fedfb = t888;
    *(uint8_t*)0x7fff001fedfa = t889;
    *(uint8_t*)0x7fff001fedf9 = t890;
    *(uint64_t*)0x7fff001fedf8 = v7524;

    // 0x142a2dfb0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t891;
    *(uint8_t*)0x7fff001fedd6 = t892;
    *(uint8_t*)0x7fff001fedd5 = t893;
    *(uint8_t*)0x7fff001fedd4 = t894;
    *(uint8_t*)0x7fff001fedd3 = t895;
    *(uint8_t*)0x7fff001fedd2 = t896;
    *(uint8_t*)0x7fff001fedd1 = t897;
    *(uint64_t*)0x7fff001fedd0 = v7539;

    // 0x142a2dfe5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t898;
    *(uint8_t*)0x7fff001fedce = t899;
    *(uint8_t*)0x7fff001fedcd = t900;
    *(uint8_t*)0x7fff001fedcc = t901;
    *(uint8_t*)0x7fff001fedcb = t902;
    *(uint8_t*)0x7fff001fedca = t903;
    *(uint8_t*)0x7fff001fedc9 = t904;
    *(uint64_t*)0x7fff001fedc8 = v7610;

    // 0x142a2dfee: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v7623;

    // 0x142a2dff7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t905;
    *(uint8_t*)0x7fff001fedbe = t906;
    *(uint8_t*)0x7fff001fedbd = t907;
    *(uint8_t*)0x7fff001fedbc = t908;
    *(uint8_t*)0x7fff001fedbb = t909;
    *(uint8_t*)0x7fff001fedba = t910;
    *(uint8_t*)0x7fff001fedb9 = t911;
    *(uint64_t*)0x7fff001fedb8 = v7636;

    // 0x142a2e00b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v7651;

    // 0x142a2e017: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t912;
    *(uint8_t*)0x7fff001fedb6 = t913;
    *(uint8_t*)0x7fff001fedb5 = t914;
    *(uint8_t*)0x7fff001fedb4 = t915;
    *(uint8_t*)0x7fff001fedb3 = t916;
    *(uint8_t*)0x7fff001fedb2 = t917;
    *(uint8_t*)0x7fff001fedb1 = t918;
    *(uint64_t*)0x7fff001fedb0 = v7664;

    // 0x142a2e023: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t919;
    *(uint8_t*)0x7fff001fedae = t920;
    *(uint8_t*)0x7fff001fedad = t921;
    *(uint8_t*)0x7fff001fedac = t922;
    *(uint8_t*)0x7fff001fedab = t923;
    *(uint8_t*)0x7fff001fedaa = t924;
    *(uint8_t*)0x7fff001feda9 = t925;
    *(uint64_t*)0x7fff001feda8 = v7677;

    // 0x142a2e032: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t926;
    *(uint8_t*)0x7fff001feda6 = t927;
    *(uint8_t*)0x7fff001feda5 = t928;
    *(uint8_t*)0x7fff001feda4 = t929;
    *(uint8_t*)0x7fff001feda3 = t930;
    *(uint8_t*)0x7fff001feda2 = t931;
    *(uint8_t*)0x7fff001feda1 = t932;
    *(uint64_t*)0x7fff001feda0 = v7690;

    // 0x142a2e041: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t933;
    *(uint8_t*)0x7fff001fed9e = t934;
    *(uint8_t*)0x7fff001fed9d = t935;
    *(uint8_t*)0x7fff001fed9c = t936;
    *(uint8_t*)0x7fff001fed9b = t937;
    *(uint8_t*)0x7fff001fed9a = t938;
    *(uint8_t*)0x7fff001fed99 = t939;
    *(uint64_t*)0x7fff001fed98 = v7703;

    // 0x142a2e050: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t940;
    *(uint8_t*)0x7fff001fed96 = t941;
    *(uint8_t*)0x7fff001fed95 = t942;
    *(uint8_t*)0x7fff001fed94 = t943;
    *(uint8_t*)0x7fff001fed93 = t944;
    *(uint8_t*)0x7fff001fed92 = t945;
    *(uint8_t*)0x7fff001fed91 = t946;
    *(uint64_t*)0x7fff001fed90 = v7716;

    // 0x142a2e062: mov qword ptr [r15 + r14], rax
    *(uint8_t*)0x7fff001ff087 = t947;
    *(uint8_t*)0x7fff001ff086 = t948;
    *(uint8_t*)0x7fff001ff085 = t949;
    *(uint8_t*)0x7fff001ff084 = t950;
    *(uint8_t*)0x7fff001ff083 = t951;
    *(uint8_t*)0x7fff001ff082 = t952;
    *(uint8_t*)0x7fff001ff081 = t953;
    *(uint64_t*)0x7fff001ff080 = v7731;

    // 0x142a2e07d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfc4756f9a4428ed4;

    // 0x142a2e0f3: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t954;
    *(uint8_t*)0x7fff001fedee = t955;
    *(uint8_t*)0x7fff001feded = t956;
    *(uint8_t*)0x7fff001fedec = t957;
    *(uint8_t*)0x7fff001fedeb = t958;
    *(uint8_t*)0x7fff001fedea = t959;
    *(uint8_t*)0x7fff001fede9 = t960;
    *(uint64_t*)0x7fff001fede8 = v7649;

    // 0x142a2e176: mov ebx, edx
    *(bytes<0>*)<sym> = t961;

    // 0x142a2e188: movzx edi, bl
    *(bytes<0>*)<sym> = t962;
    *(bytes<0>*)<sym> = t963;

    // 0x142a2e18f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t964;
    *(uint8_t*)0x7fff001fee16 = t965;
    *(uint8_t*)0x7fff001fee15 = t966;
    *(uint8_t*)0x7fff001fee14 = t967;
    *(uint8_t*)0x7fff001fee13 = t968;
    *(uint8_t*)0x7fff001fee12 = t969;
    *(uint8_t*)0x7fff001fee11 = t970;
    *(uint64_t*)0x7fff001fee10 = v8088;

    // 0x142a2e1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8122;

    // 0x142a2e1d9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8151;

    // 0x142a2e1e5: and eax, edx
    *(bytes<0>*)<sym> = t971;

    // 0x142a2e1e7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t972;
    *(uint8_t*)0x7fff001fee2e = t973;
    *(uint8_t*)0x7fff001fee2d = t974;
    *(uint8_t*)0x7fff001fee2c = t975;
    *(uint8_t*)0x7fff001fee2b = t976;
    *(uint8_t*)0x7fff001fee2a = t977;
    *(uint8_t*)0x7fff001fee29 = t978;
    *(uint64_t*)0x7fff001fee28 = v8169;

    // 0x142a2e27c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t979;
    *(uint8_t*)0x7fff001fee46 = t980;
    *(uint8_t*)0x7fff001fee45 = t981;
    *(uint8_t*)0x7fff001fee44 = t982;
    *(uint8_t*)0x7fff001fee43 = t983;
    *(uint8_t*)0x7fff001fee42 = t984;
    *(uint8_t*)0x7fff001fee41 = t985;
    *(uint64_t*)0x7fff001fee40 = v8344;

    // 0x142a2e280: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t986;
    *(uint8_t*)0x7fff001fee8e = t987;
    *(uint8_t*)0x7fff001fee8d = t988;
    *(uint8_t*)0x7fff001fee8c = t989;
    *(uint8_t*)0x7fff001fee8b = t990;
    *(uint8_t*)0x7fff001fee8a = t991;
    *(uint8_t*)0x7fff001fee89 = t992;
    *(uint64_t*)0x7fff001fee88 = v8366;

    // 0x142a2e293: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t993;
    *(uint8_t*)0x7fff001fee96 = t994;
    *(uint8_t*)0x7fff001fee95 = t995;
    *(uint8_t*)0x7fff001fee94 = t996;
    *(uint8_t*)0x7fff001fee93 = t997;
    *(uint8_t*)0x7fff001fee92 = t998;
    *(uint8_t*)0x7fff001fee91 = t999;
    *(uint64_t*)0x7fff001fee90 = v8410;

    // 0x142a2e298: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t1000;
    *(uint8_t*)0x7fff001feece = t1001;
    *(uint8_t*)0x7fff001feecd = t1002;
    *(uint8_t*)0x7fff001feecc = t1003;
    *(uint8_t*)0x7fff001feecb = t1004;
    *(uint8_t*)0x7fff001feeca = t1005;
    *(uint8_t*)0x7fff001feec9 = t1006;
    *(uint64_t*)0x7fff001feec8 = v8208;

    // 0x142a2e2ae: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t1007;
    *(uint8_t*)0x7fff001fef3e = t1008;
    *(uint8_t*)0x7fff001fef3d = t1009;
    *(uint8_t*)0x7fff001fef3c = t1010;
    *(uint8_t*)0x7fff001fef3b = t1011;
    *(uint8_t*)0x7fff001fef3a = t1012;
    *(uint8_t*)0x7fff001fef39 = t1013;
    *(uint64_t*)0x7fff001fef38 = v8454;

    // 0x142a2e2ce: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1014;
    *(uint8_t*)0x7fff001fef46 = t1015;
    *(uint8_t*)0x7fff001fef45 = t1016;
    *(uint8_t*)0x7fff001fef44 = t1017;
    *(uint8_t*)0x7fff001fef43 = t1018;
    *(uint8_t*)0x7fff001fef42 = t1019;
    *(uint8_t*)0x7fff001fef41 = t1020;
    *(uint64_t*)0x7fff001fef40 = v8489;

    // 0x142a2e2e7: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t1021;
    *(uint8_t*)0x7fff001fef66 = t1022;
    *(uint8_t*)0x7fff001fef65 = t1023;
    *(uint8_t*)0x7fff001fef64 = t1024;
    *(uint8_t*)0x7fff001fef63 = t1025;
    *(uint8_t*)0x7fff001fef62 = t1026;
    *(uint8_t*)0x7fff001fef61 = t1027;
    *(uint64_t*)0x7fff001fef60 = v8522;

    // 0x142a2e300: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t1028;
    *(uint8_t*)0x7fff001fef96 = t1029;
    *(uint8_t*)0x7fff001fef95 = t1030;
    *(uint8_t*)0x7fff001fef94 = t1031;
    *(uint8_t*)0x7fff001fef93 = t1032;
    *(uint8_t*)0x7fff001fef92 = t1033;
    *(uint8_t*)0x7fff001fef91 = t1034;
    *(uint64_t*)0x7fff001fef90 = v8555;

    // 0x142a2e31d: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1035;
    *(uint8_t*)0x7fff001fef9e = t1036;
    *(uint8_t*)0x7fff001fef9d = t1037;
    *(uint8_t*)0x7fff001fef9c = t1038;
    *(uint8_t*)0x7fff001fef9b = t1039;
    *(uint8_t*)0x7fff001fef9a = t1040;
    *(uint8_t*)0x7fff001fef99 = t1041;
    *(uint64_t*)0x7fff001fef98 = v8590;

    // 0x142a2e329: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8609;

    // 0x142a2e34c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1042;
    *(uint8_t*)0x7fff001fefe6 = t1043;
    *(uint8_t*)0x7fff001fefe5 = t1044;
    *(uint8_t*)0x7fff001fefe4 = t1045;
    *(uint8_t*)0x7fff001fefe3 = t1046;
    *(uint8_t*)0x7fff001fefe2 = t1047;
    *(uint8_t*)0x7fff001fefe1 = t1048;
    *(uint64_t*)0x7fff001fefe0 = v8633;

    // 0x142a2e36f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1049;
    *(uint8_t*)0x7fff001fefee = t1050;
    *(uint8_t*)0x7fff001fefed = t1051;
    *(uint8_t*)0x7fff001fefec = t1052;
    *(uint8_t*)0x7fff001fefeb = t1053;
    *(uint8_t*)0x7fff001fefea = t1054;
    *(uint8_t*)0x7fff001fefe9 = t1055;
    *(uint64_t*)0x7fff001fefe8 = v8676;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8739;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1056;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2644;
    *(uint8_t*)0x7fff001ff086 = v2645;
    *(uint8_t*)0x7fff001ff085 = v2646;
    *(uint8_t*)0x7fff001ff084 = v2647;
    *(uint8_t*)0x7fff001ff083 = v2648;
    *(uint8_t*)0x7fff001ff082 = v2649;
    *(uint8_t*)0x7fff001ff081 = v2650;
    *(uint8_t*)0x7fff001ff07f = v6500;
    *(uint8_t*)0x7fff001ff07e = v6501;
    *(uint8_t*)0x7fff001ff07d = v6502;
    *(uint8_t*)0x7fff001ff07c = v6503;
    *(uint8_t*)0x7fff001ff07b = v6504;
    *(uint8_t*)0x7fff001ff07a = v6505;
    *(uint8_t*)0x7fff001ff079 = v6506;
    *(uint128_t*)0x7fff001ff078 = v8825;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1057;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v8599;
    *(uint8_t*)0x7fff001ff066 = v8600;
    *(uint8_t*)0x7fff001ff065 = v8601;
    *(uint8_t*)0x7fff001ff064 = v8602;
    *(uint8_t*)0x7fff001ff063 = v8603;
    *(uint8_t*)0x7fff001ff062 = v8604;
    *(uint8_t*)0x7fff001ff061 = v8605;
    *(uint8_t*)0x7fff001ff05f = v8564;
    *(uint8_t*)0x7fff001ff05e = v8565;
    *(uint8_t*)0x7fff001ff05d = v8566;
    *(uint8_t*)0x7fff001ff05c = v8567;
    *(uint8_t*)0x7fff001ff05b = v8568;
    *(uint8_t*)0x7fff001ff05a = v8569;
    *(uint8_t*)0x7fff001ff059 = v8570;
    *(uint128_t*)0x7fff001ff058 = v8886;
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
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1058;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v6393;
    *(uint8_t*)0x7fff001ff036 = v6394;
    *(uint8_t*)0x7fff001ff035 = v6395;
    *(uint8_t*)0x7fff001ff034 = v6396;
    *(uint8_t*)0x7fff001ff033 = v6397;
    *(uint8_t*)0x7fff001ff032 = v6398;
    *(uint8_t*)0x7fff001ff031 = v6399;
    *(uint8_t*)0x7fff001ff030 = v6400;
    *(uint8_t*)0x7fff001ff02f = v8531;
    *(uint8_t*)0x7fff001ff02e = v8532;
    *(uint8_t*)0x7fff001ff02d = v8533;
    *(uint8_t*)0x7fff001ff02c = v8534;
    *(uint8_t*)0x7fff001ff02b = v8535;
    *(uint8_t*)0x7fff001ff02a = v8536;
    *(uint8_t*)0x7fff001ff029 = v8537;
    *(uint128_t*)0x7fff001ff028 = v8977;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1059;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2494;
    *(uint8_t*)0x7fff001ff016 = v2495;
    *(uint8_t*)0x7fff001ff015 = v2496;
    *(uint8_t*)0x7fff001ff014 = v2497;
    *(uint8_t*)0x7fff001ff013 = v2498;
    *(uint8_t*)0x7fff001ff012 = v2499;
    *(uint8_t*)0x7fff001ff011 = v2500;
    *(uint8_t*)0x7fff001ff010 = v2501;
    *(uint8_t*)0x7fff001ff00f = v8498;
    *(uint8_t*)0x7fff001ff00e = v8499;
    *(uint8_t*)0x7fff001ff00d = v8500;
    *(uint8_t*)0x7fff001ff00c = v8501;
    *(uint8_t*)0x7fff001ff00b = v8502;
    *(uint8_t*)0x7fff001ff00a = v8503;
    *(uint8_t*)0x7fff001ff009 = v8504;
    *(uint128_t*)0x7fff001ff008 = v9038;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1060;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v8463;
    *(uint8_t*)0x7fff001ff006 = v8464;
    *(uint8_t*)0x7fff001ff005 = v8465;
    *(uint8_t*)0x7fff001ff004 = v8466;
    *(uint8_t*)0x7fff001ff003 = v8467;
    *(uint8_t*)0x7fff001ff002 = v8468;
    *(uint8_t*)0x7fff001ff001 = v8469;
    *(uint8_t*)0x7fff001fefff = v6362;
    *(uint8_t*)0x7fff001feffe = v6363;
    *(uint8_t*)0x7fff001feffd = v6364;
    *(uint8_t*)0x7fff001feffc = v6365;
    *(uint8_t*)0x7fff001feffb = v6366;
    *(uint8_t*)0x7fff001feffa = v6367;
    *(uint8_t*)0x7fff001feff9 = v6368;
    *(uint128_t*)0x7fff001feff8 = v9069;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1061;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v6083;
    *(uint8_t*)0x7fff001feff6 = v6084;
    *(uint8_t*)0x7fff001feff5 = v6085;
    *(uint8_t*)0x7fff001feff4 = v6086;
    *(uint8_t*)0x7fff001feff3 = v6087;
    *(uint8_t*)0x7fff001feff2 = v6088;
    *(uint8_t*)0x7fff001feff1 = v6089;
    *(uint8_t*)0x7fff001feff0 = v6090;
    *(uint8_t*)0x7fff001fefef = v2431;
    *(uint8_t*)0x7fff001fefee = v2432;
    *(uint8_t*)0x7fff001fefed = v2433;
    *(uint8_t*)0x7fff001fefec = v2434;
    *(uint8_t*)0x7fff001fefeb = v2435;
    *(uint8_t*)0x7fff001fefea = v2436;
    *(uint8_t*)0x7fff001fefe9 = v2437;
    *(uint128_t*)0x7fff001fefe8 = v9100;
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
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x40;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x3d;
    *(uint128_t*)0x7fff001fefc8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef98 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1062;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v8430;
    *(uint8_t*)0x7fff001fef96 = v8431;
    *(uint8_t*)0x7fff001fef95 = v8432;
    *(uint8_t*)0x7fff001fef94 = v8433;
    *(uint8_t*)0x7fff001fef93 = v8434;
    *(uint8_t*)0x7fff001fef92 = v8435;
    *(uint8_t*)0x7fff001fef91 = v8436;
    *(uint8_t*)0x7fff001fef8f = v2214;
    *(uint8_t*)0x7fff001fef8e = v2215;
    *(uint8_t*)0x7fff001fef8d = v2216;
    *(uint8_t*)0x7fff001fef8c = v2217;
    *(uint8_t*)0x7fff001fef8b = v2218;
    *(uint8_t*)0x7fff001fef8a = v2219;
    *(uint8_t*)0x7fff001fef89 = v2220;
    *(uint128_t*)0x7fff001fef88 = v9281;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1063;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2184;
    *(uint8_t*)0x7fff001fef66 = v2185;
    *(uint8_t*)0x7fff001fef65 = v2186;
    *(uint8_t*)0x7fff001fef64 = v2187;
    *(uint8_t*)0x7fff001fef63 = v2188;
    *(uint8_t*)0x7fff001fef62 = v2189;
    *(uint8_t*)0x7fff001fef61 = v2190;
    *(uint8_t*)0x7fff001fef5f = v8419;
    *(uint8_t*)0x7fff001fef5e = v8420;
    *(uint8_t*)0x7fff001fef5d = v8421;
    *(uint8_t*)0x7fff001fef5c = v8422;
    *(uint8_t*)0x7fff001fef5b = v8423;
    *(uint8_t*)0x7fff001fef5a = v8424;
    *(uint8_t*)0x7fff001fef59 = v8425;
    *(uint128_t*)0x7fff001fef58 = v9372;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1064;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v8386;
    *(uint8_t*)0x7fff001fef56 = v8387;
    *(uint8_t*)0x7fff001fef55 = v8388;
    *(uint8_t*)0x7fff001fef54 = v8389;
    *(uint8_t*)0x7fff001fef53 = v8390;
    *(uint8_t*)0x7fff001fef52 = v8391;
    *(uint8_t*)0x7fff001fef51 = v8392;
    *(uint8_t*)0x7fff001fef4f = v2135;
    *(uint8_t*)0x7fff001fef4e = v2136;
    *(uint8_t*)0x7fff001fef4d = v2137;
    *(uint8_t*)0x7fff001fef4c = v2138;
    *(uint8_t*)0x7fff001fef4b = v2139;
    *(uint8_t*)0x7fff001fef4a = v2140;
    *(uint8_t*)0x7fff001fef49 = v2141;
    *(uint128_t*)0x7fff001fef48 = v9403;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1065;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2143;
    *(uint8_t*)0x7fff001fef46 = v2144;
    *(uint8_t*)0x7fff001fef45 = v2145;
    *(uint8_t*)0x7fff001fef44 = v2146;
    *(uint8_t*)0x7fff001fef43 = v2147;
    *(uint8_t*)0x7fff001fef42 = v2148;
    *(uint8_t*)0x7fff001fef41 = v2149;
    *(uint8_t*)0x7fff001fef3f = v6057;
    *(uint8_t*)0x7fff001fef3e = v6058;
    *(uint8_t*)0x7fff001fef3d = v6059;
    *(uint8_t*)0x7fff001fef3c = v6060;
    *(uint8_t*)0x7fff001fef3b = v6061;
    *(uint8_t*)0x7fff001fef3a = v6062;
    *(uint8_t*)0x7fff001fef39 = v6063;
    *(uint128_t*)0x7fff001fef38 = v9434;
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
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1066;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v6028;
    *(uint8_t*)0x7fff001fef16 = v6029;
    *(uint8_t*)0x7fff001fef15 = v6030;
    *(uint8_t*)0x7fff001fef14 = v6031;
    *(uint8_t*)0x7fff001fef13 = v6032;
    *(uint8_t*)0x7fff001fef12 = v6033;
    *(uint8_t*)0x7fff001fef11 = v6034;
    *(uint8_t*)0x7fff001fef10 = v6035;
    *(uint8_t*)0x7fff001fef0f = v8375;
    *(uint8_t*)0x7fff001fef0e = v8376;
    *(uint8_t*)0x7fff001fef0d = v8377;
    *(uint8_t*)0x7fff001fef0c = v8378;
    *(uint8_t*)0x7fff001fef0b = v8379;
    *(uint8_t*)0x7fff001fef0a = v8380;
    *(uint8_t*)0x7fff001fef09 = v8381;
    *(uint128_t*)0x7fff001fef08 = v9525;

    // 0x14190f743: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef0f = t1067;
    *(uint8_t*)0x7fff001fef0e = t1068;
    *(uint8_t*)0x7fff001fef0d = t1069;
    *(uint8_t*)0x7fff001fef0c = t1070;
    *(uint8_t*)0x7fff001fef0b = t1071;
    *(uint8_t*)0x7fff001fef0a = t1072;
    *(uint8_t*)0x7fff001fef09 = t1073;
    *(uint64_t*)0x7fff001fef08 = v9580;

    // 0x14190f754: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0af = t1074;
    *(uint8_t*)0x7fff001ff0ae = t1075;
    *(uint8_t*)0x7fff001ff0ad = t1076;
    *(uint8_t*)0x7fff001ff0ac = t1077;
    *(uint8_t*)0x7fff001ff0ab = t1078;
    *(uint8_t*)0x7fff001ff0aa = t1079;
    *(uint8_t*)0x7fff001ff0a9 = t1080;
    *(uint64_t*)0x7fff001ff0a8 = v9601;

    // 0x142a2dce8: push rbp
    *(uint8_t*)0x7fff001feef7 = t1081;
    *(uint8_t*)0x7fff001feef6 = t1082;
    *(uint8_t*)0x7fff001feef5 = t1083;
    *(uint8_t*)0x7fff001feef4 = t1084;
    *(uint8_t*)0x7fff001feef3 = t1085;
    *(uint8_t*)0x7fff001feef2 = t1086;
    *(uint8_t*)0x7fff001feef1 = t1087;
    *(uint64_t*)0x7fff001feef0 = v8735;

    // 0x142a2dd10: cmp rsi, rax
    *(bytes<0>*)<sym> = t1088;

    // 0x142a2dd24: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001feeb7 = t1089;
    *(uint8_t*)0x7fff001feeb6 = t1090;
    *(uint8_t*)0x7fff001feeb5 = t1091;
    *(uint8_t*)0x7fff001feeb4 = t1092;
    *(uint8_t*)0x7fff001feeb3 = t1093;
    *(uint8_t*)0x7fff001feeb2 = t1094;
    *(uint8_t*)0x7fff001feeb1 = t1095;
    *(uint64_t*)0x7fff001feeb0 = v9664;

    // 0x142a2dd5c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feed7 = t1096;
    *(uint8_t*)0x7fff001feed6 = t1097;
    *(uint8_t*)0x7fff001feed5 = t1098;
    *(uint8_t*)0x7fff001feed4 = t1099;
    *(uint8_t*)0x7fff001feed3 = t1100;
    *(uint8_t*)0x7fff001feed2 = t1101;
    *(uint8_t*)0x7fff001feed1 = t1102;
    *(uint64_t*)0x7fff001feed0 = v9744;

    // 0x142a2dd7d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001feec7 = t1103;
    *(uint8_t*)0x7fff001feec6 = t1104;
    *(uint8_t*)0x7fff001feec5 = t1105;
    *(uint8_t*)0x7fff001feec4 = t1106;
    *(uint8_t*)0x7fff001feec3 = t1107;
    *(uint8_t*)0x7fff001feec2 = t1108;
    *(uint8_t*)0x7fff001feec1 = t1109;
    *(uint64_t*)0x7fff001feec0 = v9782;

    // 0x142a2dd9e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feedf = t1110;
    *(uint8_t*)0x7fff001feede = t1111;
    *(uint8_t*)0x7fff001feedd = t1112;
    *(uint8_t*)0x7fff001feedc = t1113;
    *(uint8_t*)0x7fff001feedb = t1114;
    *(uint8_t*)0x7fff001feeda = t1115;
    *(uint8_t*)0x7fff001feed9 = t1116;
    *(uint64_t*)0x7fff001feed8 = v9820;

    // 0x142a2dddc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feecf = t1117;
    *(uint8_t*)0x7fff001feece = t1118;
    *(uint8_t*)0x7fff001feecd = t1119;
    *(uint8_t*)0x7fff001feecc = t1120;
    *(uint8_t*)0x7fff001feecb = t1121;
    *(uint8_t*)0x7fff001feeca = t1122;
    *(uint8_t*)0x7fff001feec9 = t1123;
    *(uint64_t*)0x7fff001feec8 = v9885;

    // 0x142a2ddfd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001feee7 = t1124;
    *(uint8_t*)0x7fff001feee6 = t1125;
    *(uint8_t*)0x7fff001feee5 = t1126;
    *(uint8_t*)0x7fff001feee4 = t1127;
    *(uint8_t*)0x7fff001feee3 = t1128;
    *(uint8_t*)0x7fff001feee2 = t1129;
    *(uint8_t*)0x7fff001feee1 = t1130;
    *(uint64_t*)0x7fff001feee0 = v9923;

    // 0x142a2de1e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001feeef = t1131;
    *(uint8_t*)0x7fff001feeee = t1132;
    *(uint8_t*)0x7fff001feeed = t1133;
    *(uint8_t*)0x7fff001feeec = t1134;
    *(uint8_t*)0x7fff001feeeb = t1135;
    *(uint8_t*)0x7fff001feeea = t1136;
    *(uint8_t*)0x7fff001feee9 = t1137;
    *(uint64_t*)0x7fff001feee8 = v9961;

    // 0x142a2de3f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001feebf = t1138;
    *(uint8_t*)0x7fff001feebe = t1139;
    *(uint8_t*)0x7fff001feebd = t1140;
    *(uint8_t*)0x7fff001feebc = t1141;
    *(uint8_t*)0x7fff001feebb = t1142;
    *(uint8_t*)0x7fff001feeba = t1143;
    *(uint8_t*)0x7fff001feeb9 = t1144;
    *(uint64_t*)0x7fff001feeb8 = v9999;

    // 0x142a2df15: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10104;

    // 0x142a2df58: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9683;

    // 0x142a2df68: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feec7 = t1145;
    *(uint8_t*)0x7fff001feec6 = t1146;
    *(uint8_t*)0x7fff001feec5 = t1147;
    *(uint8_t*)0x7fff001feec4 = t1148;
    *(uint8_t*)0x7fff001feec3 = t1149;
    *(uint8_t*)0x7fff001feec2 = t1150;
    *(uint8_t*)0x7fff001feec1 = t1151;
    *(uint64_t*)0x7fff001feec0 = v10334;

    // 0x142a2df74: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001feedf = t1152;
    *(uint8_t*)0x7fff001feede = t1153;
    *(uint8_t*)0x7fff001feedd = t1154;
    *(uint8_t*)0x7fff001feedc = t1155;
    *(uint8_t*)0x7fff001feedb = t1156;
    *(uint8_t*)0x7fff001feeda = t1157;
    *(uint8_t*)0x7fff001feed9 = t1158;
    *(uint64_t*)0x7fff001feed8 = v10351;

    // 0x142a2df7c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee9f = t1159;
    *(uint8_t*)0x7fff001fee9e = t1160;
    *(uint8_t*)0x7fff001fee9d = t1161;
    *(uint8_t*)0x7fff001fee9c = t1162;
    *(uint8_t*)0x7fff001fee9b = t1163;
    *(uint8_t*)0x7fff001fee9a = t1164;
    *(uint8_t*)0x7fff001fee99 = t1165;
    *(uint64_t*)0x7fff001fee98 = v10366;

    // 0x142a2df90: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001feee7 = t1166;
    *(uint8_t*)0x7fff001feee6 = t1167;
    *(uint8_t*)0x7fff001feee5 = t1168;
    *(uint8_t*)0x7fff001feee4 = t1169;
    *(uint8_t*)0x7fff001feee3 = t1170;
    *(uint8_t*)0x7fff001feee2 = t1171;
    *(uint8_t*)0x7fff001feee1 = t1172;
    *(uint64_t*)0x7fff001feee0 = v10389;

    // 0x142a2df9c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001feeef = t1173;
    *(uint8_t*)0x7fff001feeee = t1174;
    *(uint8_t*)0x7fff001feeed = t1175;
    *(uint8_t*)0x7fff001feeec = t1176;
    *(uint8_t*)0x7fff001feeeb = t1177;
    *(uint8_t*)0x7fff001feeea = t1178;
    *(uint8_t*)0x7fff001feee9 = t1179;
    *(uint64_t*)0x7fff001feee8 = v10406;

    // 0x142a2dfa8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001feebf = t1180;
    *(uint8_t*)0x7fff001feebe = t1181;
    *(uint8_t*)0x7fff001feebd = t1182;
    *(uint8_t*)0x7fff001feebc = t1183;
    *(uint8_t*)0x7fff001feebb = t1184;
    *(uint8_t*)0x7fff001feeba = t1185;
    *(uint8_t*)0x7fff001feeb9 = t1186;
    *(uint64_t*)0x7fff001feeb8 = v10423;

    // 0x142a2dfb0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee97 = t1187;
    *(uint8_t*)0x7fff001fee96 = t1188;
    *(uint8_t*)0x7fff001fee95 = t1189;
    *(uint8_t*)0x7fff001fee94 = t1190;
    *(uint8_t*)0x7fff001fee93 = t1191;
    *(uint8_t*)0x7fff001fee92 = t1192;
    *(uint8_t*)0x7fff001fee91 = t1193;
    *(uint64_t*)0x7fff001fee90 = v10438;

    // 0x142a2dfe5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee8f = t1194;
    *(uint8_t*)0x7fff001fee8e = t1195;
    *(uint8_t*)0x7fff001fee8d = t1196;
    *(uint8_t*)0x7fff001fee8c = t1197;
    *(uint8_t*)0x7fff001fee8b = t1198;
    *(uint8_t*)0x7fff001fee8a = t1199;
    *(uint8_t*)0x7fff001fee89 = t1200;
    *(uint64_t*)0x7fff001fee88 = v10509;

    // 0x142a2dfee: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee87 = t1201;
    *(uint8_t*)0x7fff001fee86 = t1202;
    *(uint8_t*)0x7fff001fee85 = t1203;
    *(uint8_t*)0x7fff001fee84 = t1204;
    *(uint8_t*)0x7fff001fee83 = t1205;
    *(uint8_t*)0x7fff001fee82 = t1206;
    *(uint8_t*)0x7fff001fee81 = t1207;
    *(uint64_t*)0x7fff001fee80 = v10522;

    // 0x142a2dff7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee7f = t1208;
    *(uint8_t*)0x7fff001fee7e = t1209;
    *(uint8_t*)0x7fff001fee7d = t1210;
    *(uint8_t*)0x7fff001fee7c = t1211;
    *(uint8_t*)0x7fff001fee7b = t1212;
    *(uint8_t*)0x7fff001fee7a = t1213;
    *(uint8_t*)0x7fff001fee79 = t1214;
    *(uint64_t*)0x7fff001fee78 = v10535;

    // 0x142a2e00b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x3d;
    *(uint64_t*)0x7fff001feec8 = v10550;

    // 0x142a2e017: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee77 = t1215;
    *(uint8_t*)0x7fff001fee76 = t1216;
    *(uint8_t*)0x7fff001fee75 = t1217;
    *(uint8_t*)0x7fff001fee74 = t1218;
    *(uint8_t*)0x7fff001fee73 = t1219;
    *(uint8_t*)0x7fff001fee72 = t1220;
    *(uint8_t*)0x7fff001fee71 = t1221;
    *(uint64_t*)0x7fff001fee70 = v10563;

    // 0x142a2e023: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee6f = t1222;
    *(uint8_t*)0x7fff001fee6e = t1223;
    *(uint8_t*)0x7fff001fee6d = t1224;
    *(uint8_t*)0x7fff001fee6c = t1225;
    *(uint8_t*)0x7fff001fee6b = t1226;
    *(uint8_t*)0x7fff001fee6a = t1227;
    *(uint8_t*)0x7fff001fee69 = t1228;
    *(uint64_t*)0x7fff001fee68 = v10576;

    // 0x142a2e032: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee67 = t1229;
    *(uint8_t*)0x7fff001fee66 = t1230;
    *(uint8_t*)0x7fff001fee65 = t1231;
    *(uint8_t*)0x7fff001fee64 = t1232;
    *(uint8_t*)0x7fff001fee63 = t1233;
    *(uint8_t*)0x7fff001fee62 = t1234;
    *(uint8_t*)0x7fff001fee61 = t1235;
    *(uint64_t*)0x7fff001fee60 = v10589;

    // 0x142a2e041: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee5f = t1236;
    *(uint8_t*)0x7fff001fee5e = t1237;
    *(uint8_t*)0x7fff001fee5d = t1238;
    *(uint8_t*)0x7fff001fee5c = t1239;
    *(uint8_t*)0x7fff001fee5b = t1240;
    *(uint8_t*)0x7fff001fee5a = t1241;
    *(uint8_t*)0x7fff001fee59 = t1242;
    *(uint64_t*)0x7fff001fee58 = v10602;

    // 0x142a2e050: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee57 = t1243;
    *(uint8_t*)0x7fff001fee56 = t1244;
    *(uint8_t*)0x7fff001fee55 = t1245;
    *(uint8_t*)0x7fff001fee54 = t1246;
    *(uint8_t*)0x7fff001fee53 = t1247;
    *(uint8_t*)0x7fff001fee52 = t1248;
    *(uint8_t*)0x7fff001fee51 = t1249;
    *(uint64_t*)0x7fff001fee50 = v10615;

    // 0x142a2e062: mov qword ptr [r15 + r14], rax
    *(uint8_t*)0x7fff001fee47 = t1250;
    *(uint8_t*)0x7fff001fee46 = t1251;
    *(uint8_t*)0x7fff001fee45 = t1252;
    *(uint8_t*)0x7fff001fee44 = t1253;
    *(uint8_t*)0x7fff001fee43 = t1254;
    *(uint8_t*)0x7fff001fee42 = t1255;
    *(uint8_t*)0x7fff001fee41 = t1256;
    *(uint64_t*)0x7fff001fee40 = v10630;

    // 0x142a2e07d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8d25ba8f5a31a6d;

    // 0x142a2e0f3: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001feeaf = t1257;
    *(uint8_t*)0x7fff001feeae = t1258;
    *(uint8_t*)0x7fff001feead = t1259;
    *(uint8_t*)0x7fff001feeac = t1260;
    *(uint8_t*)0x7fff001feeab = t1261;
    *(uint8_t*)0x7fff001feeaa = t1262;
    *(uint8_t*)0x7fff001feea9 = t1263;
    *(uint64_t*)0x7fff001feea8 = v10548;

    // 0x142a2e176: mov ebx, edx
    *(bytes<0>*)<sym> = t1264;

    // 0x142a2e188: movzx edi, bl
    *(bytes<0>*)<sym> = t1265;
    *(bytes<0>*)<sym> = t1266;

    // 0x142a2e18f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feed7 = t1267;
    *(uint8_t*)0x7fff001feed6 = t1268;
    *(uint8_t*)0x7fff001feed5 = t1269;
    *(uint8_t*)0x7fff001feed4 = t1270;
    *(uint8_t*)0x7fff001feed3 = t1271;
    *(uint8_t*)0x7fff001feed2 = t1272;
    *(uint8_t*)0x7fff001feed1 = t1273;
    *(uint64_t*)0x7fff001feed0 = v10987;

    // 0x142a2e1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feedf = t1274;
    *(uint8_t*)0x7fff001feede = t1275;
    *(uint8_t*)0x7fff001feedd = t1276;
    *(uint8_t*)0x7fff001feedc = t1277;
    *(uint8_t*)0x7fff001feedb = t1278;
    *(uint8_t*)0x7fff001feeda = t1279;
    *(uint8_t*)0x7fff001feed9 = t1280;
    *(uint64_t*)0x7fff001feed8 = v11021;

    // 0x142a2e1d9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feee7 = t1281;
    *(uint8_t*)0x7fff001feee6 = t1282;
    *(uint8_t*)0x7fff001feee5 = t1283;
    *(uint8_t*)0x7fff001feee4 = t1284;
    *(uint8_t*)0x7fff001feee3 = t1285;
    *(uint8_t*)0x7fff001feee2 = t1286;
    *(uint8_t*)0x7fff001feee1 = t1287;
    *(uint64_t*)0x7fff001feee0 = v11050;

    // 0x142a2e1e5: and eax, edx
    *(bytes<0>*)<sym> = t1288;

    // 0x142a2e1e7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001feeef = t1289;
    *(uint8_t*)0x7fff001feeee = t1290;
    *(uint8_t*)0x7fff001feeed = t1291;
    *(uint8_t*)0x7fff001feeec = t1292;
    *(uint8_t*)0x7fff001feeeb = t1293;
    *(uint8_t*)0x7fff001feeea = t1294;
    *(uint8_t*)0x7fff001feee9 = t1295;
    *(uint64_t*)0x7fff001feee8 = v11068;

    // 0x142a2e27c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fef0f = t1296;
    *(uint8_t*)0x7fff001fef0e = t1297;
    *(uint8_t*)0x7fff001fef0d = t1298;
    *(uint8_t*)0x7fff001fef0c = t1299;
    *(uint8_t*)0x7fff001fef0b = t1300;
    *(uint8_t*)0x7fff001fef0a = t1301;
    *(uint8_t*)0x7fff001fef09 = t1302;
    *(uint64_t*)0x7fff001fef08 = v11243;

    // 0x142a2e280: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fef57 = t1303;
    *(uint8_t*)0x7fff001fef56 = t1304;
    *(uint8_t*)0x7fff001fef55 = t1305;
    *(uint8_t*)0x7fff001fef54 = t1306;
    *(uint8_t*)0x7fff001fef53 = t1307;
    *(uint8_t*)0x7fff001fef52 = t1308;
    *(uint8_t*)0x7fff001fef51 = t1309;
    *(uint64_t*)0x7fff001fef50 = v11265;

    // 0x142a2e293: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fef5f = t1310;
    *(uint8_t*)0x7fff001fef5e = t1311;
    *(uint8_t*)0x7fff001fef5d = t1312;
    *(uint8_t*)0x7fff001fef5c = t1313;
    *(uint8_t*)0x7fff001fef5b = t1314;
    *(uint8_t*)0x7fff001fef5a = t1315;
    *(uint8_t*)0x7fff001fef59 = t1316;
    *(uint64_t*)0x7fff001fef58 = v11309;

    // 0x142a2e298: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001fef97 = t1317;
    *(uint8_t*)0x7fff001fef96 = t1318;
    *(uint8_t*)0x7fff001fef95 = t1319;
    *(uint8_t*)0x7fff001fef94 = t1320;
    *(uint8_t*)0x7fff001fef93 = t1321;
    *(uint8_t*)0x7fff001fef92 = t1322;
    *(uint8_t*)0x7fff001fef91 = t1323;
    *(uint64_t*)0x7fff001fef90 = v11107;

    // 0x142a2e2ae: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001ff007 = t1324;
    *(uint8_t*)0x7fff001ff006 = t1325;
    *(uint8_t*)0x7fff001ff005 = t1326;
    *(uint8_t*)0x7fff001ff004 = t1327;
    *(uint8_t*)0x7fff001ff003 = t1328;
    *(uint8_t*)0x7fff001ff002 = t1329;
    *(uint8_t*)0x7fff001ff001 = t1330;
    *(uint64_t*)0x7fff001ff000 = v11353;

    // 0x142a2e2ce: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001ff00f = t1331;
    *(uint8_t*)0x7fff001ff00e = t1332;
    *(uint8_t*)0x7fff001ff00d = t1333;
    *(uint8_t*)0x7fff001ff00c = t1334;
    *(uint8_t*)0x7fff001ff00b = t1335;
    *(uint8_t*)0x7fff001ff00a = t1336;
    *(uint8_t*)0x7fff001ff009 = t1337;
    *(uint64_t*)0x7fff001ff008 = v11388;

    // 0x142a2e2e7: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001ff02f = t1338;
    *(uint8_t*)0x7fff001ff02e = t1339;
    *(uint8_t*)0x7fff001ff02d = t1340;
    *(uint8_t*)0x7fff001ff02c = t1341;
    *(uint8_t*)0x7fff001ff02b = t1342;
    *(uint8_t*)0x7fff001ff02a = t1343;
    *(uint8_t*)0x7fff001ff029 = t1344;
    *(uint64_t*)0x7fff001ff028 = v11421;

    // 0x142a2e300: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001ff05f = t1345;
    *(uint8_t*)0x7fff001ff05e = t1346;
    *(uint8_t*)0x7fff001ff05d = t1347;
    *(uint8_t*)0x7fff001ff05c = t1348;
    *(uint8_t*)0x7fff001ff05b = t1349;
    *(uint8_t*)0x7fff001ff05a = t1350;
    *(uint8_t*)0x7fff001ff059 = t1351;
    *(uint64_t*)0x7fff001ff058 = v11454;

    // 0x142a2e31d: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001ff067 = t1352;
    *(uint8_t*)0x7fff001ff066 = t1353;
    *(uint8_t*)0x7fff001ff065 = t1354;
    *(uint8_t*)0x7fff001ff064 = t1355;
    *(uint8_t*)0x7fff001ff063 = t1356;
    *(uint8_t*)0x7fff001ff062 = t1357;
    *(uint8_t*)0x7fff001ff061 = t1358;
    *(uint64_t*)0x7fff001ff060 = v11489;

    // 0x142a2e329: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff0a7 = t1359;
    *(uint8_t*)0x7fff001ff0a6 = t1360;
    *(uint8_t*)0x7fff001ff0a5 = t1361;
    *(uint8_t*)0x7fff001ff0a4 = t1362;
    *(uint8_t*)0x7fff001ff0a3 = t1363;
    *(uint8_t*)0x7fff001ff0a2 = t1364;
    *(uint8_t*)0x7fff001ff0a1 = t1365;
    *(uint64_t*)0x7fff001ff0a0 = v11508;

    // 0x142a2e34c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff0af = t1366;
    *(uint8_t*)0x7fff001ff0ae = t1367;
    *(uint8_t*)0x7fff001ff0ad = t1368;
    *(uint8_t*)0x7fff001ff0ac = t1369;
    *(uint8_t*)0x7fff001ff0ab = t1370;
    *(uint8_t*)0x7fff001ff0aa = t1371;
    *(uint8_t*)0x7fff001ff0a9 = t1372;
    *(uint64_t*)0x7fff001ff0a8 = v11532;

    // 0x142a2e36f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff0b7 = t1373;
    *(uint8_t*)0x7fff001ff0b6 = t1374;
    *(uint8_t*)0x7fff001ff0b5 = t1375;
    *(uint8_t*)0x7fff001ff0b4 = t1376;
    *(uint8_t*)0x7fff001ff0b3 = t1377;
    *(uint8_t*)0x7fff001ff0b2 = t1378;
    *(uint8_t*)0x7fff001ff0b1 = t1379;
    *(uint64_t*)0x7fff001ff0b0 = v11575;

    // 0x1403a2c4c: call 0x14038d18e
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x3a;
    *(uint8_t*)0x7fff001fef01 = 0x2c;
    *(uint64_t*)0x7fff001fef00 = 0x1403a2c51;
```
