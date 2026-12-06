# Devirtualized pseudocode — chain bdll_1803e9bd0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e9bd0` |
| seed | `0x6e86298d12473452` |
| insns_emulated | `1809` |
| expected_insns | `1671` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1630 |
| raw mem_writes | 1724 |
| stmts after lifting | 3354 |
| constant-only writes before fold | 1735 |
| constant-only writes after fold  | 1735 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1111 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2800)
    t2 = zext<?>(v2803)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x1c)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2854)
    t8 = concat(0x0, ((v2878 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2886)
   t10 = (v2889 << 0x1c)
   t11 = (v2824 | v2891)
   t12 = (v2905 >> 0x38)
   t13 = concat(extract<63:8>(v2887), ((v2930 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2878 == 1) ? 0x1 : 0x0) & ((v2930 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2878 == 1) ? 0x1 : 0x0) & ((v2930 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2907)))
   t16 = zext<?>(v2950)
   t17 = (v2951 << 0x38)
   t18 = (v2898 & v2960)
   t19 = (v2962 | v2953)
   t20 = (v3055 - v2969)
   t21 = zext<?>(v3450)
   t22 = zext<?>(v3453)
   t23 = zext<?>(v3461)
   t24 = zext<?>(v3464)
   t25 = (v3472 >> 0x1d)
   t26 = zext<?>(v3481)
   t27 = zext<?>(v3484)
   t28 = zext<?>(v3500)
   t29 = zext<?>(v3509)
   t30 = (v3501 << 0x1d)
   t31 = (v3465 | v3517)
   t32 = (v3531 >> 0x3a)
   t33 = concat(extract<63:8>(v3533), (extract<7:0>(v3533) + zext<?>(v3542)))
   t34 = (v3556 & v3524)
   t35 = zext<?>(v3566)
   t36 = (v3567 << 0x3a)
   t37 = (v3558 | v3569)
   t38 = -(v3576)
   t39 = (v3700 + v3670)
   t40 = (v3742 + v3723)
   t41 = zext<?>(v3765)
   t42 = zext<?>(v3768)
   t43 = zext<?>(v3776)
   t44 = zext<?>(v3779)
   t45 = (v3787 >> 0x19)
   t46 = zext<?>(v3796)
   t47 = zext<?>(v3799)
   t48 = zext<?>(v3815)
   t49 = (v3816 << 0x19)
   t50 = (v3826 | v3780)
   t51 = zext<?>(v3840)
   t52 = (v3848 >> 0x32)
   t53 = concat(extract<63:16>(v3850), (extract<15:0>(v3850) + zext<?>(v3859)))
   t54 = zext<?>(v3874)
   t55 = (v3875 << 0x32)
   t56 = (v3833 & v3884)
   t57 = (v3886 - v3893)
   t58 = (v3895 + v3877)
   t59 = (v3960 & v3947)
   t60 = (0x8a0 + v2792)
   t61 = (v3969 & v3947)
   t62 = (v2792 >> 0x28)
   t63 = zext<?>(v4004)
   t64 = zext<?>(v4007)
   t65 = (v4008 << 0x28)
   t66 = (v3971 - v3893)
   t67 = (v4023 + v4016)
   t68 = (v4031 - v3911)
   t69 = (v4829 + v3911)
   t70 = (v5015 ^ v5011)
   t71 = (v5017 * v5011)
   t72 = (v5028 >> 0x3c)
   t73 = (v5037 >> 0x20)
   t74 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
   t75 = (v5046 ^ v5024)
   t76 = (v5061 * v5011)
   t77 = (v5074 ^ v5072)
   t78 = (v5076 * v5072)
   t79 = (v5087 >> 0x3c)
   t80 = (v5096 >> 0x20)
   t81 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t82 = (v5105 ^ v5083)
   t83 = (v5112 * v5072)
   t84 = (v5119 ^ v5068)
   t85 = (v5130 ^ v5123)
   t86 = (v5141 ^ v5139)
   t87 = (v5143 * v5139)
   t88 = (v5154 >> 0x3c)
   t89 = (v5163 >> 0x20)
   t90 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t91 = (v5172 ^ v5150)
   t92 = (v5179 * v5139)
   t93 = (v5186 ^ v5068)
   t94 = (v5199 ^ v5197)
   t95 = (v5201 * v5197)
   t96 = (v5212 >> 0x3c)
   t97 = (v5221 >> 0x20)
   t98 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t99 = (v5237 ^ v5190)
  t100 = (v5239 | v5132)
  t101 = (v5230 ^ v5208)
  t102 = (v5253 * v5197)
  t103 = (v5260 ^ v5068)
  t104 = (v5271 ^ v5264)
  t105 = (v5273 | v5246)
  t106 = concat(0x0, ((v5330 == 1) ? 0x1 : 0x0))
  t107 = (v5338 ^ v5336)
  t108 = (v5340 * v5336)
  t109 = (v5351 >> 0x3c)
  t110 = (v5360 >> 0x20)
  t111 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t112 = zext<?>(v5376)
  t113 = (v5369 ^ v5347)
  t114 = (v5397 * v5336)
  t115 = (v5404 ^ v5068)
  t116 = (v5408 - v5053)
  t117 = (v5415 - v5314)
  t118 = (v5431 + v5423)
  t119 = (v5443 ^ v5441)
  t120 = (v5445 * v5441)
  t121 = (v5456 >> 0x3c)
  t122 = (v5465 >> 0x20)
  t123 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
  t124 = (v5483 ^ v5481)
  t125 = (v5485 * v5481)
  t126 = (v5496 >> 0x3c)
  t127 = (v5505 >> 0x20)
  t128 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
  t129 = (v5474 ^ v5452)
  t130 = (v5521 * v5441)
  t131 = (v5514 ^ v5492)
  t132 = (v5532 * v5481)
  t133 = (v5539 ^ v5528)
  t134 = (v5550 ^ v5543)
  t135 = (v5561 ^ v5559)
  t136 = (v5563 * v5559)
  t137 = (v5574 >> 0x3c)
  t138 = (v5583 >> 0x20)
  t139 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
  t140 = (v5592 ^ v5570)
  t141 = (v5599 * v5559)
  t142 = (v5606 ^ v5528)
  t143 = (v5617 ^ v5610)
  t144 = (v5628 ^ v5626)
  t145 = (v5630 * v5626)
  t146 = (v5641 >> 0x3c)
  t147 = (v5650 >> 0x20)
  t148 = (v5652 >> (zext<64>(extract<7:0>(v5643)) & 0x3f))
  t149 = (v5619 | v5552)
  t150 = (v5659 ^ v5637)
  t151 = (v5673 * v5626)
  t152 = (v5680 ^ v5528)
  t153 = (v5691 ^ v5684)
  t154 = (v5433 * v5384)
  t155 = (v5314 + v5700)
  t156 = (v5717 + v5053)
  t157 = (v5727 - v5719)
  t158 = (v5693 | v5666)
  t159 = concat(0x0, ((v5759 == 1) ? 0x1 : 0x0))
  t160 = (v5774 ^ v5772)
  t161 = (v5776 * v5772)
  t162 = (v5787 >> 0x3c)
  t163 = (v5796 >> 0x20)
  t164 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t165 = (v5805 ^ v5783)
  t166 = (v5812 * v5772)
  t167 = (v5819 ^ v5528)
  t168 = (v5823 - v5053)
  t169 = (v5830 - v5314)
  t170 = (v5838 - v5700)
  t171 = (v5862 + v5854)
  t172 = (v5719 + v4342)
  t173 = (v5888 + v5880)
  t174 = (v5941 - v5934)
  t175 = (v5951 + v5943)
  t176 = (v5974 | v5301)
  t177 = concat(extract<63:8>(v5528), 0x1)
  t178 = concat(extract<63:8>(v5528), 0x0)
  t179 = (v6017 * v5953)
  t180 = (v6039 - v6024)
  t181 = (v6055 + v6047)
  t182 = (v6024 + v5934)
  t183 = (v6073 + v6065)
  t184 = zext<?>(v6129)
  t185 = zext<?>(v6134)
  t186 = zext<?>(v6152)
  t187 = zext<?>(v6161)
  t188 = (v6153 << 0x1c)
  t189 = (v6135 | v6169)
  t190 = concat(extract<63:8>(v6217), (extract<7:0>(v6217) + zext<?>(v6185)))
  t191 = (v6176 & v6227)
  t192 = zext<?>(v6237)
  t193 = (v6238 << 0x38)
  t194 = (v6229 + v6240)
  t195 = (v6247 + v6255)
  t196 = (v6274 + v6255)
  t197 = (v6110 + v6290)
  t198 = (v6302 - v6290)
  t199 = (v6282 - v6290)
  t200 = (v6304 * v5976)
  t201 = (v6294 + v6320)
  t202 = (v6312 - v6320)
  t203 = (v6340 + v6332)
  t204 = (v6127 + v6402)
  t205 = (v6404 & v6412)
  t206 = (v6425 - v6421)
  t207 = (v6427 * v5976)
  t208 = zext<?>(v6451)
  t209 = (v6452 << 0x28)
  t210 = (v6460 | v6414)
  t211 = (v6474 + v6467)
  t212 = (v6476 - v6421)
  t213 = (v6484 - v6439)
  t214 = (v6492 + v6439)
  t215 = (v6516 + v6508)
  t216 = (v6569 * v6571)
  t217 = (v5976 | v6120)
  t218 = (v6577 | v6560)
  t219 = (v6584 * v6571)
  t220 = (v6597 * v6591)
  t221 = (v6599 + v6573)
  t222 = (v6571 * v6595)
  t223 = (v6611 + v6467)
  t224 = (v6591 * v6567)
  t225 = (v6623 + v6615)
  t226 = (v6660 - v6667)
  t227 = (v6677 + v6669)
  t228 = -(v6724)
  t229 = (v6742 * v6744)
  t230 = (v6734 + v6744)
  t231 = (v6746 + v6734)
  t232 = (v6726 + v6769)
  t233 = (v6752 - v6769)
  t234 = (v6750 - v6769)
  t235 = (v6773 + v6799)
  t236 = (v6789 - v6799)
  t237 = (v6811 * v6951)
  t238 = (v6958 + v6803)
  t239 = (v7207 * v6925)
  t240 = (v7197 - v7209)
  t241 = (v7221 + v7213)
  t242 = (v7235 + v7205)
  t243 = (v7279 + v7209)
  t244 = (v7311 + v7303)
  t245 = (v7313 + v5913)
  t246 = (v7670 ^ v7668)
  t247 = (v7674 * v7668)
  t248 = (v7685 >> 0x3c)
  t249 = (v7694 >> 0x20)
  t250 = (v7696 >> (zext<64>(extract<7:0>(v7687)) & 0x3f))
  t251 = (v7703 ^ v7681)
  t252 = (v7737 * v7668)
  t253 = (v7750 ^ v7748)
  t254 = (v7752 * v7748)
  t255 = (v7763 >> 0x3c)
  t256 = (v7772 >> 0x20)
  t257 = (v7774 >> (zext<64>(extract<7:0>(v7765)) & 0x3f))
  t258 = (v7781 ^ v7759)
  t259 = (v7788 * v7748)
  t260 = (v7795 ^ v7744)
  t261 = (v7808 ^ v7806)
  t262 = (v7810 * v7806)
  t263 = (v7821 >> 0x3c)
  t264 = (v7830 >> 0x20)
  t265 = (v7832 >> (zext<64>(extract<7:0>(v7823)) & 0x3f))
  t266 = (v7846 + v7799)
  t267 = (v7839 ^ v7817)
  t268 = (v7856 * v7806)
  t269 = (v7863 ^ v7744)
  t270 = (v7876 ^ v7874)
  t271 = (v7889 * v7874)
  t272 = (v7900 >> 0x3c)
  t273 = (v7909 >> 0x20)
  t274 = (v7911 >> (zext<64>(extract<7:0>(v7902)) & 0x3f))
  t275 = (v7925 ^ v7867)
  t276 = (v7918 ^ v7896)
  t277 = (v7934 * v7874)
  t278 = (v7941 ^ v7744)
  t279 = (v7952 ^ v7945)
  t280 = (v7954 | v7927)
  t281 = concat(0x0, ((v8016 == 1) ? 0x1 : 0x0))
  t282 = (v8022 ^ v8020)
  t283 = (v8024 * v8020)
  t284 = (v8035 >> 0x3c)
  t285 = (v8044 >> 0x20)
  t286 = (v8046 >> (zext<64>(extract<7:0>(v8037)) & 0x3f))
  t287 = (v8053 ^ v8031)
  t288 = (v8060 * v8020)
  t289 = (v8067 ^ v7744)
  t290 = concat(0x0, ((v8093 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v8097)
  t292 = (v8098 * v7848)
  t293 = (v8140 ^ v8138)
  t294 = (v8144 * v8138)
  t295 = (v8155 >> 0x3c)
  t296 = (v8164 >> 0x20)
  t297 = (v8166 >> (zext<64>(extract<7:0>(v8157)) & 0x3f))
  t298 = (v8173 ^ v8151)
  t299 = (v8357 * v8138)
  t300 = (v8370 ^ v8368)
  t301 = (v8372 * v8368)
  t302 = (v8383 >> 0x3c)
  t303 = (v8392 >> 0x20)
  t304 = (v8394 >> (zext<64>(extract<7:0>(v8385)) & 0x3f))
  t305 = (v8401 ^ v8379)
  t306 = (v8408 * v8368)
  t307 = (v8415 ^ v8364)
  t308 = (v8426 ^ v8419)
  t309 = (v8437 ^ v8435)
  t310 = (v8441 * v8435)
  t311 = (v8452 >> 0x3c)
  t312 = (v8461 >> 0x20)
  t313 = (v8463 >> (zext<64>(extract<7:0>(v8454)) & 0x3f))
  t314 = (v8470 ^ v8448)
  t315 = (v8477 * v8435)
  t316 = (v8484 ^ v8364)
  t317 = (v8497 ^ v8495)
  t318 = (v8510 * v8495)
  t319 = (v8521 >> 0x3c)
  t320 = (v8530 >> 0x20)
  t321 = (v8532 >> (zext<64>(extract<7:0>(v8523)) & 0x3f))
  t322 = (v8546 ^ v8488)
  t323 = (v8548 | v8428)
  t324 = (v8539 ^ v8517)
  t325 = (v8562 * v8495)
  t326 = (v8569 ^ v8364)
  t327 = (v8580 ^ v8573)
  t328 = (v8620 - v8105)
  t329 = (v8582 | v8555)
  t330 = concat(0x0, ((v8646 == 1) ? 0x1 : 0x0))
  t331 = (v8654 ^ v8652)
  t332 = (v8656 * v8652)
  t333 = (v8667 >> 0x3c)
  t334 = (v8676 >> 0x20)
  t335 = (v8678 >> (zext<64>(extract<7:0>(v8669)) & 0x3f))
  t336 = zext<?>(v8692)
  t337 = (v8685 ^ v8663)
  t338 = (v8711 * v8652)
  t339 = (v8718 ^ v8364)
  t340 = (v8630 + v8105)
  t341 = (v8748 - v8740)
  t342 = (v8758 + v8750)
  t343 = (v8760 * v8693)
  t344 = (v8768 + v8740)
  t345 = concat(extract<63:8>(v8722), 0x1)
  t346 = (v8901 - v8820)
  t347 = (v9255 - v8820)
  t348 = (v9262 - v8924)
  t349 = (v9278 + v9270)
  t350 = (v9523 + v8820)
  t351 = (v9533 - v9525)
  t352 = (v9706 - v8820)
  t353 = (v9713 - v8924)
  t354 = (v9745 + v9737)
  t355 = (v9525 + v8180)
  t356 = (v9780 + v9772)
  t357 = (v9826 - v9819)
  t358 = (v9836 + v9828)
  t359 = (v9848 + v9905)
  t360 = (v9951 - v9944)
  t361 = (v9953 + v9961)
  t362 = zext<?>(v9992)
  t363 = zext<?>(v9995)
  t364 = (v10003 >> 0x18)
  t365 = concat(0x0, ((v10023 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v10031)
  t367 = (v10040 << 0x18)
  t368 = (v9996 | v10042)
  t369 = (v10005 >> 0x30)
  t370 = concat(0x0, ((v10075 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v10079)
  t372 = zext<?>(v10087)
  t373 = (v10096 & v10049)
  t374 = (v10088 << 0x30)
  t375 = (v10098 | v10105)
  t376 = (v10119 - v10112)
  t377 = (v10129 + v10112)
  t378 = (v10152 - v9944)
  t379 = (v10160 + v10168)
  t380 = (v10251 - v10253)
  t381 = (v10269 - v10253)
  t382 = (v10292 + v10284)
  t383 = (v10355 - v10357)
  t384 = (v10367 | v8693)
  t385 = (v10396 | v10369)
  t386 = (v10410 * v10359)
  t387 = (v10419 + v10357)
  t388 = (v10433 * v10435)
  t389 = zext<?>(v10441)
  t390 = (v10446 ^ v10444)
  t391 = (v10448 * v10444)
  t392 = (v10459 >> 0x3c)
  t393 = (v10468 >> 0x20)
  t394 = (v10470 >> (zext<64>(extract<7:0>(v10461)) & 0x3f))
  t395 = (v10477 ^ v10455)
  t396 = (v10493 ^ v10491)
  t397 = (v10495 * v10491)
  t398 = (v10506 >> 0x3c)
  t399 = (v10515 >> 0x20)
  t400 = (v10517 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t401 = (v10484 * v10444)
  t402 = (v10524 ^ v10502)
  t403 = (v10535 * v10491)
  t404 = (v10542 ^ v10531)
  t405 = (v10555 ^ v10553)
  t406 = (v10557 * v10553)
  t407 = (v10568 >> 0x3c)
  t408 = (v10577 >> 0x20)
  t409 = (v10579 >> (zext<64>(extract<7:0>(v10570)) & 0x3f))
  t410 = (v10593 ^ v10546)
  t411 = (v10586 ^ v10564)
  t412 = (v10602 * v10553)
  t413 = (v10609 ^ v10531)
  t414 = (v10620 ^ v10613)
  t415 = (v10622 | v10595)
  t416 = (v10442 ^ v10636)
  t417 = (v10638 * v10636)
  t418 = (v10649 >> 0x3c)
  t419 = (v10658 >> 0x20)
  t420 = (v10660 >> (zext<64>(extract<7:0>(v10651)) & 0x3f))
  t421 = (v10667 ^ v10645)
  t422 = (v10674 * v10636)
  t423 = (v10681 ^ v10531)
  t424 = (v10692 ^ v10685)
  t425 = (v10694 | v10629)
  t426 = concat(0x0, ((v10713 == 1) ? 0x1 : 0x0))
  t427 = (v10437 & 0xffffffffffffff00)
  t428 = (v10717 - v10435)
  t429 = (v10724 + v10715)
  t430 = (v10431 * v10435)
  t431 = (v10746 - v10742)
  t432 = (v10435 + v10762)
  t433 = -(v10762)
  t434 = concat(extract<63:8>(v10892), 0x1)
  t435 = (v11174 + v8722)
  t436 = (v11176 * v8693)
  t437 = (v11190 + v11188)
  t438 = (v11200 + v11192)
  t439 = (v11202 + v11184)
  t440 = (v11238 * v11240)
  t441 = (v11248 * v11240)
  t442 = (v11260 + v11256)
  t443 = (v11256 - v11270)
  t444 = (v11282 + v11274)
  t445 = (v11306 + v11304)
  t446 = (v11242 + v11188)
  t447 = (v11320 + v11270)
  t448 = (v11352 + v11344)
  t449 = (v11354 + v10829)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2056)
  t465 = extract<55:48>(v2056)
  t466 = extract<47:40>(v2056)
  t467 = extract<39:32>(v2056)
  t468 = extract<31:24>(v2056)
  t469 = extract<23:16>(v2056)
  t470 = extract<15:8>(v2056)
  t471 = extract<63:56>(v2048)
  t472 = extract<55:48>(v2048)
  t473 = extract<47:40>(v2048)
  t474 = extract<39:32>(v2048)
  t475 = extract<31:24>(v2048)
  t476 = extract<23:16>(v2048)
  t477 = extract<15:8>(v2048)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<63:56>(v2055)
  t486 = extract<55:48>(v2055)
  t487 = extract<47:40>(v2055)
  t488 = extract<39:32>(v2055)
  t489 = extract<31:24>(v2055)
  t490 = extract<23:16>(v2055)
  t491 = extract<15:8>(v2055)
  t492 = extract<63:56>(v2054)
  t493 = extract<55:48>(v2054)
  t494 = extract<47:40>(v2054)
  t495 = extract<39:32>(v2054)
  t496 = extract<31:24>(v2054)
  t497 = extract<23:16>(v2054)
  t498 = extract<15:8>(v2054)
  t499 = extract<63:56>(v2051)
  t500 = extract<55:48>(v2051)
  t501 = extract<47:40>(v2051)
  t502 = extract<39:32>(v2051)
  t503 = extract<31:24>(v2051)
  t504 = extract<23:16>(v2051)
  t505 = extract<15:8>(v2051)
  t506 = extract<63:56>(v2247)
  t507 = extract<55:48>(v2247)
  t508 = extract<47:40>(v2247)
  t509 = extract<39:32>(v2247)
  t510 = extract<31:24>(v2247)
  t511 = extract<23:16>(v2247)
  t512 = extract<15:8>(v2247)
  t513 = extract<63:56>(v2058)
  t514 = extract<55:48>(v2058)
  t515 = extract<47:40>(v2058)
  t516 = extract<39:32>(v2058)
  t517 = extract<31:24>(v2058)
  t518 = extract<23:16>(v2058)
  t519 = extract<15:8>(v2058)
  t520 = extract<63:56>(v2053)
  t521 = extract<55:48>(v2053)
  t522 = extract<47:40>(v2053)
  t523 = extract<39:32>(v2053)
  t524 = extract<31:24>(v2053)
  t525 = extract<23:16>(v2053)
  t526 = extract<15:8>(v2053)
  t527 = extract<63:56>(v2057)
  t528 = extract<55:48>(v2057)
  t529 = extract<47:40>(v2057)
  t530 = extract<39:32>(v2057)
  t531 = extract<31:24>(v2057)
  t532 = extract<23:16>(v2057)
  t533 = extract<15:8>(v2057)
  t534 = extract<31:0>(v2792)
  t535 = (v2800 & 0xfffffff)
  t536 = extract<31:24>(v2803)
  t537 = extract<23:16>(v2803)
  t538 = extract<15:8>(v2803)
  t539 = extract<7:0>(v2803)
  t540 = extract<31:0>((v2792 + v2818))
  t541 = (v2820 & 0xfffffff)
  t542 = extract<31:0>(v2833)
  t543 = extract<63:56>(v2833)
  t544 = extract<55:48>(v2833)
  t545 = extract<47:40>(v2833)
  t546 = extract<39:32>(v2833)
  t547 = extract<31:24>(v2833)
  t548 = extract<23:16>(v2833)
  t549 = extract<15:8>(v2833)
  t550 = (v2840 & 0xfffffff)
  t551 = extract<31:24>(v2854)
  t552 = extract<23:16>(v2854)
  t553 = extract<15:8>(v2854)
  t554 = (v2823 - 0x89c)
  t555 = extract<31:0>((v2884 + v2833))
  t556 = extract<63:56>(v2907)
  t557 = extract<55:48>(v2907)
  t558 = extract<47:40>(v2907)
  t559 = extract<39:32>(v2907)
  t560 = extract<31:24>(v2907)
  t561 = extract<23:16>(v2907)
  t562 = extract<15:8>(v2907)
  t563 = (v2886 & 0xfffffff)
  t564 = ((((v2878 == 1) ? 0x1 : 0x0) & ((v2930 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2907))
  t565 = zext<?>(v2949)
  t566 = extract<63:56>(v3067)
  t567 = extract<55:48>(v3067)
  t568 = extract<47:40>(v3067)
  t569 = extract<39:32>(v3067)
  t570 = extract<31:24>(v3067)
  t571 = extract<23:16>(v3067)
  t572 = extract<15:8>(v3067)
  t573 = (v3450 & 0x1fffffff)
  t574 = extract<31:0>((0x1f8 + v2792))
  t575 = (v3461 & 0x1fffffff)
  t576 = extract<31:0>(v3474)
  t577 = (v3481 & 0x1fffffff)
  t578 = (v3464 - v3453)
  t579 = (extract<31:0>(v3474) + zext<?>(v3494))
  t580 = (0x1fffffff & v3500)
  t581 = (v3509 - v3484)
  t582 = (extract<7:0>(v3533) + zext<?>(v3542))
  t583 = zext<?>(v3565)
  t584 = extract<63:56>(v3576)
  t585 = extract<55:48>(v3576)
  t586 = extract<47:40>(v3576)
  t587 = extract<39:32>(v3576)
  t588 = extract<31:24>(v3576)
  t589 = extract<23:16>(v3576)
  t590 = extract<15:8>(v3576)
  t591 = extract<63:56>(v3670)
  t592 = extract<55:48>(v3670)
  t593 = extract<47:40>(v3670)
  t594 = extract<39:32>(v3670)
  t595 = extract<31:24>(v3670)
  t596 = extract<23:16>(v3670)
  t597 = extract<15:8>(v3670)
  t598 = extract<63:56>(v3702)
  t599 = extract<55:48>(v3702)
  t600 = extract<47:40>(v3702)
  t601 = extract<39:32>(v3702)
  t602 = extract<31:24>(v3702)
  t603 = extract<23:16>(v3702)
  t604 = extract<15:8>(v3702)
  t605 = extract<63:56>(v3744)
  t606 = extract<55:48>(v3744)
  t607 = extract<47:40>(v3744)
  t608 = extract<39:32>(v3744)
  t609 = extract<31:24>(v3744)
  t610 = extract<23:16>(v3744)
  t611 = extract<15:8>(v3744)
  t612 = (v3765 & 0x1ffffff)
  t613 = extract<31:0>((0x758 + v2792))
  t614 = (v3776 & 0x1ffffff)
  t615 = extract<31:0>(v3789)
  t616 = (v3796 & 0x1ffffff)
  t617 = (v3779 - v3768)
  t618 = (extract<31:0>(v3789) + zext<?>(v3809))
  t619 = (v3815 & 0x1ffffff)
  t620 = (v3840 - v3799)
  t621 = (extract<15:0>(v3850) + zext<?>(v3859))
  t622 = zext<?>(v3873)
  t623 = extract<63:56>(v2792)
  t624 = extract<55:48>(v2792)
  t625 = extract<47:40>(v2792)
  t626 = extract<39:32>(v2792)
  t627 = extract<31:24>(v2792)
  t628 = extract<23:16>(v2792)
  t629 = extract<15:8>(v2792)
  t630 = extract<63:56>(v3978)
  t631 = extract<55:48>(v3978)
  t632 = extract<47:40>(v3978)
  t633 = extract<39:32>(v3978)
  t634 = extract<31:24>(v3978)
  t635 = extract<23:16>(v3978)
  t636 = extract<15:8>(v3978)
  t637 = (v3971 - v3962)
  t638 = extract<31:0>(v3978)
  t639 = (v4004 + zext<?>(v3998))
  t640 = extract<63:56>(v4355)
  t641 = extract<55:48>(v4355)
  t642 = extract<47:40>(v4355)
  t643 = extract<39:32>(v4355)
  t644 = extract<31:24>(v4355)
  t645 = extract<23:16>(v4355)
  t646 = extract<15:8>(v4355)
  t647 = extract<63:56>(v4381)
  t648 = extract<55:48>(v4381)
  t649 = extract<47:40>(v4381)
  t650 = extract<39:32>(v4381)
  t651 = extract<31:24>(v4381)
  t652 = extract<23:16>(v4381)
  t653 = extract<15:8>(v4381)
  t654 = extract<63:56>(v4394)
  t655 = extract<55:48>(v4394)
  t656 = extract<47:40>(v4394)
  t657 = extract<39:32>(v4394)
  t658 = extract<31:24>(v4394)
  t659 = extract<23:16>(v4394)
  t660 = extract<15:8>(v4394)
  t661 = extract<63:56>(v4407)
  t662 = extract<55:48>(v4407)
  t663 = extract<47:40>(v4407)
  t664 = extract<39:32>(v4407)
  t665 = extract<31:24>(v4407)
  t666 = extract<23:16>(v4407)
  t667 = extract<15:8>(v4407)
  t668 = (extract<31:0>(v5334) & 0x1)
  t669 = extract<63:56>(v5377)
  t670 = extract<55:48>(v5377)
  t671 = extract<47:40>(v5377)
  t672 = extract<39:32>(v5377)
  t673 = extract<31:24>(v5376)
  t674 = extract<23:16>(v5376)
  t675 = extract<15:8>(v5376)
  t676 = extract<63:56>(v5913)
  t677 = extract<55:48>(v5913)
  t678 = extract<47:40>(v5913)
  t679 = extract<39:32>(v5913)
  t680 = extract<31:24>(v5913)
  t681 = extract<23:16>(v5913)
  t682 = extract<15:8>(v5913)
  t683 = extract<31:0>((0x8a0 + v5013))
  t684 = (v6129 & 0xfffffff)
  t685 = (v6134 - v2803)
  t686 = (extract<31:0>(v6150) + zext<?>(v6144))
  t687 = (0xfffffff & v6152)
  t688 = (v6161 - v2854)
  t689 = extract<63:56>(v6193)
  t690 = extract<55:48>(v6193)
  t691 = extract<47:40>(v6193)
  t692 = extract<39:32>(v6193)
  t693 = extract<31:24>(v6193)
  t694 = extract<23:16>(v6193)
  t695 = extract<15:8>(v6193)
  t696 = extract<63:56>(v6096)
  t697 = extract<55:48>(v6096)
  t698 = extract<47:40>(v6096)
  t699 = extract<39:32>(v6096)
  t700 = extract<31:24>(v6096)
  t701 = extract<23:16>(v6096)
  t702 = extract<15:8>(v6096)
  t703 = (extract<7:0>(v6217) + zext<?>(v6185))
  t704 = zext<?>(v6236)
  t705 = extract<63:56>(v6354)
  t706 = extract<55:48>(v6354)
  t707 = extract<47:40>(v6354)
  t708 = extract<39:32>(v6354)
  t709 = extract<31:24>(v6354)
  t710 = extract<23:16>(v6354)
  t711 = extract<15:8>(v6354)
  t712 = (v6414 - v6402)
  t713 = (extract<31:0>(v6449) + zext<?>(v6443))
  t714 = extract<63:56>(v6530)
  t715 = extract<55:48>(v6530)
  t716 = extract<47:40>(v6530)
  t717 = extract<39:32>(v6530)
  t718 = extract<31:24>(v6530)
  t719 = extract<23:16>(v6530)
  t720 = extract<15:8>(v6530)
  t721 = extract<63:56>(v6639)
  t722 = extract<55:48>(v6639)
  t723 = extract<47:40>(v6639)
  t724 = extract<39:32>(v6639)
  t725 = extract<31:24>(v6639)
  t726 = extract<23:16>(v6639)
  t727 = extract<15:8>(v6639)
  t728 = extract<63:56>(v6691)
  t729 = extract<55:48>(v6691)
  t730 = extract<47:40>(v6691)
  t731 = extract<39:32>(v6691)
  t732 = extract<31:24>(v6691)
  t733 = extract<23:16>(v6691)
  t734 = extract<15:8>(v6691)
  t735 = extract<63:56>(v6962)
  t736 = extract<55:48>(v6962)
  t737 = extract<47:40>(v6962)
  t738 = extract<39:32>(v6962)
  t739 = extract<31:24>(v6962)
  t740 = extract<23:16>(v6962)
  t741 = extract<15:8>(v6962)
  t742 = extract<63:56>(v7337)
  t743 = extract<55:48>(v7337)
  t744 = extract<47:40>(v7337)
  t745 = extract<39:32>(v7337)
  t746 = extract<31:24>(v7337)
  t747 = extract<23:16>(v7337)
  t748 = extract<15:8>(v7337)
  t749 = extract<63:56>(v7672)
  t750 = extract<55:48>(v7672)
  t751 = extract<47:40>(v7672)
  t752 = extract<39:32>(v7672)
  t753 = extract<31:24>(v7672)
  t754 = extract<23:16>(v7672)
  t755 = extract<15:8>(v7672)
  t756 = (v8071 - v8078)
  t757 = (extract<31:0>(v8095) & extract<31:0>(v8018))
  t758 = extract<63:56>(v8180)
  t759 = extract<55:48>(v8180)
  t760 = extract<47:40>(v8180)
  t761 = extract<39:32>(v8180)
  t762 = extract<31:24>(v8180)
  t763 = extract<23:16>(v8180)
  t764 = extract<15:8>(v8180)
  t765 = extract<63:56>(v8193)
  t766 = extract<55:48>(v8193)
  t767 = extract<47:40>(v8193)
  t768 = extract<39:32>(v8193)
  t769 = extract<31:24>(v8193)
  t770 = extract<23:16>(v8193)
  t771 = extract<15:8>(v8193)
  t772 = extract<63:56>(v8219)
  t773 = extract<55:48>(v8219)
  t774 = extract<47:40>(v8219)
  t775 = extract<39:32>(v8219)
  t776 = extract<31:24>(v8219)
  t777 = extract<23:16>(v8219)
  t778 = extract<15:8>(v8219)
  t779 = extract<63:56>(v8232)
  t780 = extract<55:48>(v8232)
  t781 = extract<47:40>(v8232)
  t782 = extract<39:32>(v8232)
  t783 = extract<31:24>(v8232)
  t784 = extract<23:16>(v8232)
  t785 = extract<15:8>(v8232)
  t786 = extract<63:56>(v8245)
  t787 = extract<55:48>(v8245)
  t788 = extract<47:40>(v8245)
  t789 = extract<39:32>(v8245)
  t790 = extract<31:24>(v8245)
  t791 = extract<23:16>(v8245)
  t792 = extract<15:8>(v8245)
  t793 = extract<63:56>(v8258)
  t794 = extract<55:48>(v8258)
  t795 = extract<47:40>(v8258)
  t796 = extract<39:32>(v8258)
  t797 = extract<31:24>(v8258)
  t798 = extract<23:16>(v8258)
  t799 = extract<15:8>(v8258)
  t800 = extract<63:56>(v8271)
  t801 = extract<55:48>(v8271)
  t802 = extract<47:40>(v8271)
  t803 = extract<39:32>(v8271)
  t804 = extract<31:24>(v8271)
  t805 = extract<23:16>(v8271)
  t806 = extract<15:8>(v8271)
  t807 = extract<63:56>(v8439)
  t808 = extract<55:48>(v8439)
  t809 = extract<47:40>(v8439)
  t810 = extract<39:32>(v8439)
  t811 = extract<31:24>(v8439)
  t812 = extract<23:16>(v8439)
  t813 = extract<15:8>(v8439)
  t814 = (extract<31:0>(v8650) & 0x1)
  t815 = extract<63:56>(v8693)
  t816 = extract<55:48>(v8693)
  t817 = extract<47:40>(v8693)
  t818 = extract<39:32>(v8693)
  t819 = extract<31:24>(v8692)
  t820 = extract<23:16>(v8692)
  t821 = extract<15:8>(v8692)
  t822 = extract<63:56>(v8722)
  t823 = extract<55:48>(v8722)
  t824 = extract<47:40>(v8722)
  t825 = extract<39:32>(v8722)
  t826 = extract<31:24>(v8722)
  t827 = extract<23:16>(v8722)
  t828 = extract<15:8>(v8722)
  t829 = extract<63:56>(v9796)
  t830 = extract<55:48>(v9796)
  t831 = extract<47:40>(v9796)
  t832 = extract<39:32>(v9796)
  t833 = extract<31:24>(v9796)
  t834 = extract<23:16>(v9796)
  t835 = extract<15:8>(v9796)
  t836 = extract<63:56>(v9909)
  t837 = extract<55:48>(v9909)
  t838 = extract<47:40>(v9909)
  t839 = extract<39:32>(v9909)
  t840 = extract<31:24>(v9909)
  t841 = extract<23:16>(v9909)
  t842 = extract<15:8>(v9909)
  t843 = extract<31:0>((v9990 + v9988))
  t844 = (v9992 & 0xffffff)
  t845 = (v9995 - 0x5f8)
  t846 = (extract<31:0>(v10007) + extract<31:0>(v10029))
  t847 = (v10031 & 0xffffff)
  t848 = (extract<31:0>(v10077) & extract<31:0>(v10029))
  t849 = (v10079 + extract<31:0>(v10056))
  t850 = extract<63:56>(v10133)
  t851 = extract<55:48>(v10133)
  t852 = extract<47:40>(v10133)
  t853 = extract<39:32>(v10133)
  t854 = extract<31:24>(v10133)
  t855 = extract<23:16>(v10133)
  t856 = extract<15:8>(v10133)
  t857 = extract<63:56>(v10336)
  t858 = extract<55:48>(v10336)
  t859 = extract<47:40>(v10336)
  t860 = extract<39:32>(v10336)
  t861 = extract<31:24>(v10336)
  t862 = extract<23:16>(v10336)
  t863 = extract<15:8>(v10336)
  t864 = extract<63:56>(v10369)
  t865 = extract<55:48>(v10369)
  t866 = extract<47:40>(v10369)
  t867 = extract<39:32>(v10369)
  t868 = extract<31:24>(v10369)
  t869 = extract<23:16>(v10369)
  t870 = extract<15:8>(v10369)
  t871 = extract<31:0>(v10437)
  t872 = extract<63:56>(v10829)
  t873 = extract<55:48>(v10829)
  t874 = extract<47:40>(v10829)
  t875 = extract<39:32>(v10829)
  t876 = extract<31:24>(v10829)
  t877 = extract<23:16>(v10829)
  t878 = extract<15:8>(v10829)
  t879 = extract<63:56>(v10844)
  t880 = extract<55:48>(v10844)
  t881 = extract<47:40>(v10844)
  t882 = extract<39:32>(v10844)
  t883 = extract<31:24>(v10844)
  t884 = extract<23:16>(v10844)
  t885 = extract<15:8>(v10844)
  t886 = extract<63:56>(v10868)
  t887 = extract<55:48>(v10868)
  t888 = extract<47:40>(v10868)
  t889 = extract<39:32>(v10868)
  t890 = extract<31:24>(v10868)
  t891 = extract<23:16>(v10868)
  t892 = extract<15:8>(v10868)
  t893 = extract<63:56>(v10423)
  t894 = extract<55:48>(v10423)
  t895 = extract<47:40>(v10423)
  t896 = extract<39:32>(v10423)
  t897 = extract<31:24>(v10423)
  t898 = extract<23:16>(v10423)
  t899 = extract<15:8>(v10423)
  t900 = extract<63:56>(v10892)
  t901 = extract<55:48>(v10892)
  t902 = extract<47:40>(v10892)
  t903 = extract<39:32>(v10892)
  t904 = extract<31:24>(v10892)
  t905 = extract<23:16>(v10892)
  t906 = extract<15:8>(v10892)
  t907 = extract<63:56>(v10805)
  t908 = extract<55:48>(v10805)
  t909 = extract<47:40>(v10805)
  t910 = extract<39:32>(v10805)
  t911 = extract<31:24>(v10805)
  t912 = extract<23:16>(v10805)
  t913 = extract<15:8>(v10805)
  t914 = extract<63:56>(v11210)
  t915 = extract<55:48>(v11210)
  t916 = extract<47:40>(v11210)
  t917 = extract<39:32>(v11210)
  t918 = extract<31:24>(v11210)
  t919 = extract<23:16>(v11210)
  t920 = extract<15:8>(v11210)
  t921 = extract<63:56>(v11418)
  t922 = extract<55:48>(v11418)
  t923 = extract<47:40>(v11418)
  t924 = extract<39:32>(v11418)
  t925 = extract<31:24>(v11418)
  t926 = extract<23:16>(v11418)
  t927 = extract<15:8>(v11418)
  t928 = extract<63:56>(v11422)
  t929 = extract<55:48>(v11422)
  t930 = extract<47:40>(v11422)
  t931 = extract<39:32>(v11422)
  t932 = extract<31:24>(v11422)
  t933 = extract<23:16>(v11422)
  t934 = extract<15:8>(v11422)
  t935 = extract<63:56>(v11438)
  t936 = extract<55:48>(v11438)
  t937 = extract<47:40>(v11438)
  t938 = extract<39:32>(v11438)
  t939 = extract<31:24>(v11438)
  t940 = extract<23:16>(v11438)
  t941 = extract<15:8>(v11438)
  t942 = extract<63:56>(v11396)
  t943 = extract<55:48>(v11396)
  t944 = extract<47:40>(v11396)
  t945 = extract<39:32>(v11396)
  t946 = extract<31:24>(v11396)
  t947 = extract<23:16>(v11396)
  t948 = extract<15:8>(v11396)
  t949 = extract<63:56>(v11430)
  t950 = extract<55:48>(v11430)
  t951 = extract<47:40>(v11430)
  t952 = extract<39:32>(v11430)
  t953 = extract<31:24>(v11430)
  t954 = extract<23:16>(v11430)
  t955 = extract<15:8>(v11430)
  t956 = extract<63:56>(v11577)
  t957 = extract<55:48>(v11577)
  t958 = extract<47:40>(v11577)
  t959 = extract<39:32>(v11577)
  t960 = extract<31:24>(v11577)
  t961 = extract<23:16>(v11577)
  t962 = extract<15:8>(v11577)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813fbbc2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18086068e: mov rbp, rsp
    rbp = v2770;

    // 0x180860698: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x18086069d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1808606a5: mov r8, r12
    r8 = v2673;

    // 0x1808606ad: mov eax, r10d
    rax = t1;

    // 0x1808606b0: and eax, ecx
    rax = t2;

    // 0x1808606ba: lea r12d, [r10 + rax]
    r12 = t3;

    // 0x1808606be: and r12d, ecx
    r12 = t4;

    // 0x1808606c1: mov rdi, r10
    rdi = v2792;

    // 0x1808606c4: shr rdi, 0x1c
    rdi = t5;

    // 0x1808606c8: mov edx, edi
    rdx = t6;

    // 0x1808606d1: and edx, ecx
    rdx = t7;

    // 0x1808606db: setb cl
    rcx = t8;

    // 0x1808606de: lea eax, [rcx + rdi]
    rax = t9;

    // 0x1808606e1: mov rdx, rax
    rdx = v2887;

    // 0x1808606e4: shl rdx, 0x1c
    rdx = t10;

    // 0x1808606e8: or r12, rdx
    r12 = t11;

    // 0x1808606eb: mov rdx, r10
    rdx = v2792;

    // 0x1808606ee: shr rdx, 0x38
    rdx = t12;

    // 0x1808606fe: sete al
    rax = t13;

    // 0x180860701: and cl, al
    rcx = t14;

    // 0x180860703: add cl, dl
    rcx = t15;

    // 0x180860705: movzx eax, cl
    rax = t16;

    // 0x180860708: shl rax, 0x38
    rax = t17;

    // 0x180860716: and r12, rcx
    r12 = t18;

    // 0x180860719: or r12, rax
    r12 = t19;

    // 0x180860760: sub rsi, r12
    rsi = t20;

    // 0x180860766: imul rsi, rax
    rsi = v3057;

    // 0x18086076e: mov r14, qword ptr [r8 + 0x170]
    r14 = v2411;

    // 0x180860775: mov rdx, r8
    rdx = v2796;

    // 0x180860782: mov rdi, r14
    rdi = v3082;

    // 0x180860785: xor rdi, rsi
    rdi = v3086;

    // 0x18086078c: mov rcx, rdi
    rcx = v3097;

    // 0x180860793: mov r15, rdi
    r15 = v3097;

    // 0x1808607a7: mov r9, r14
    r9 = v3082;

    // 0x1808607aa: xor r9, r8
    r9 = v3126;

    // 0x1808607b1: mov rcx, r9
    rcx = v3137;

    // 0x1808607b8: mov rax, r9
    rax = v3137;

    // 0x1808607da: mov r8, r14
    r8 = v3082;

    // 0x1808607dd: xor r8, rsi
    r8 = v3188;

    // 0x1808607e4: mov rcx, r8
    rcx = v3199;

    // 0x1808607eb: mov rdi, r8
    rdi = v3199;

    // 0x1808607ff: mov r11, r14
    r11 = v3082;

    // 0x180860802: xor r11, r9
    r11 = v3228;

    // 0x180860809: mov rcx, r11
    rcx = v3239;

    // 0x180860810: mov rbx, r11
    rbx = v3239;

    // 0x180860828: mov rsi, r13
    rsi = v2794;

    // 0x1808608aa: mov edi, r10d
    rdi = t21;

    // 0x1808608ad: and edi, ecx
    rdi = t22;

    // 0x1808608af: lea eax, [r10 + 0x1f8]
    rax = t23;

    // 0x1808608b6: and eax, ecx
    rax = t24;

    // 0x1808608b8: mov r8, r10
    r8 = v2792;

    // 0x1808608bb: shr r8, 0x1d
    r8 = t25;

    // 0x1808608bf: mov ebx, r8d
    rbx = t26;

    // 0x1808608c2: and ebx, ecx
    rbx = t27;

    // 0x1808608c6: adc r8d, 0
    r8 = t28;

    // 0x1808608ca: and ecx, r8d
    rcx = t29;

    // 0x1808608cd: shl r8, 0x1d
    r8 = t30;

    // 0x1808608d1: or rax, r8
    rax = t31;

    // 0x1808608d4: mov rdi, r10
    rdi = v2792;

    // 0x1808608d7: shr rdi, 0x3a
    rdi = t32;

    // 0x1808608dd: adc dil, 0
    rdi = t33;

    // 0x1808608eb: and rcx, rax
    rcx = t34;

    // 0x1808608ee: movzx eax, dil
    rax = t35;

    // 0x1808608f2: shl rax, 0x3a
    rax = t36;

    // 0x1808608f6: or rcx, rax
    rcx = t37;

    // 0x180860906: mov r8, rsi
    r8 = v3290;

    // 0x18086091e: add rdi, rax
    rdi = v3585;

    // 0x180860942: sub rax, rcx
    rax = t38;

    // 0x180860950: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x180860954: add rcx, rax
    rcx = t39;

    // 0x180860972: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x180860979: add rcx, rax
    rcx = t40;

    // 0x180860988: mov eax, r10d
    rax = t41;

    // 0x18086098b: and eax, ebx
    rax = t42;

    // 0x18086098d: lea ecx, [r10 + 0x758]
    rcx = t43;

    // 0x180860994: and ecx, ebx
    rcx = t44;

    // 0x180860996: mov r11, r10
    r11 = v2792;

    // 0x180860999: shr r11, 0x19
    r11 = t45;

    // 0x18086099d: mov edi, r11d
    rdi = t46;

    // 0x1808609a0: and edi, ebx
    rdi = t47;

    // 0x1808609a4: adc r11d, 0
    r11 = t48;

    // 0x1808609a8: mov eax, r11d
    rax = t48;

    // 0x1808609ab: shl r11, 0x19
    r11 = t49;

    // 0x1808609af: or r11, rcx
    r11 = t50;

    // 0x1808609b2: and eax, ebx
    rax = t51;

    // 0x1808609b4: mov rcx, r10
    rcx = v2792;

    // 0x1808609b7: shr rcx, 0x32
    rcx = t52;

    // 0x1808609bd: adc cx, 0
    rcx = t53;

    // 0x1808609c1: movzx eax, cx
    rax = t54;

    // 0x1808609c4: shl rax, 0x32
    rax = t55;

    // 0x1808609d2: and r11, rcx
    r11 = t56;

    // 0x1808609d9: sub r11, rsi
    r11 = t57;

    // 0x1808609dc: add r11, rax
    r11 = t58;

    // 0x1808609df: imul r11, qword ptr [rbp - 0x10]
    r11 = v3903;

    // 0x1808609f6: mov rdx, rcx
    rdx = v3932;

    // 0x180860a0e: mov rcx, r10
    rcx = v2792;

    // 0x180860a11: and rcx, r9
    rcx = t59;

    // 0x180860a14: lea rax, [r10 + 0x8a0]
    rax = t60;

    // 0x180860a1b: and rax, r9
    rax = t61;

    // 0x180860a1e: shr r10, 0x28
    r10 = t62;

    // 0x180860a2c: mov ecx, r10d
    rcx = t63;

    // 0x180860a2f: adc ecx, 0
    rcx = t64;

    // 0x180860a32: shl rcx, 0x28
    rcx = t65;

    // 0x180860a36: sub rax, rsi
    rax = t66;

    // 0x180860a39: add rax, rcx
    rax = t67;

    // 0x180860a3c: sub rax, r11
    rax = t68;

    // 0x180860a46: mov rdx, r8
    rdx = v3592;

    // 0x180860a5f: mov r10, r14
    r10 = v3082;

    // 0x180860a7c: or r10, r8
    r10 = v4092;

    // 0x180860a7f: mov r8, r14
    r8 = v3082;

    // 0x180860aa3: or r10, rdi
    r10 = v4183;

    // 0x180860ab1: mov r8, r14
    r8 = v3082;

    // 0x180860ad5: or r8, rdi
    r8 = v4243;

    // 0x180860adb: mov r9, r8
    r9 = v4280;

    // 0x180860aef: mov r8, r14
    r8 = v3082;

    // 0x180860af2: xor r8, rdi
    r8 = v4300;

    // 0x180860af9: mov rcx, r8
    rcx = v4311;

    // 0x180860b00: mov rbx, r8
    rbx = v4311;

    // 0x180860b0a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3084;

    // 0x180860b0e: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x180860b15: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x180860b20: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x180860b28: mov rcx, qword ptr [rdx + 0xa0]
    rcx = v2055;

    // 0x180860b36: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x180860b44: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x180860b60: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3067;

    // 0x180860b79: mov r8, r14
    r8 = v3082;

    // 0x180860b7c: xor r8, rdi
    r8 = v4453;

    // 0x180860b83: mov rcx, r8
    rcx = v4464;

    // 0x180860b8a: mov rsi, r8
    rsi = v4464;

    // 0x180860baf: mov r8, r14
    r8 = v3082;

    // 0x180860bb2: xor r8, rdi
    r8 = v4522;

    // 0x180860bb9: mov rcx, r8
    rcx = v4533;

    // 0x180860bc0: mov rdx, r8
    rdx = v4533;

    // 0x180860be1: mov r13, rcx
    r13 = v4582;

    // 0x180860bf5: mov rdi, r14
    rdi = v3082;

    // 0x180860bf8: xor rdi, rsi
    rdi = v4602;

    // 0x180860bff: mov rcx, rdi
    rcx = v4613;

    // 0x180860c06: mov r8, rdi
    r8 = v4613;

    // 0x180860c27: mov r8, rcx
    r8 = v4662;

    // 0x180860c31: mov rdi, r9
    rdi = v4287;

    // 0x180860c3b: sub rdi, r10
    rdi = v4682;

    // 0x180860c43: add rdi, r10
    rdi = v4206;

    // 0x180860c58: mov r12, qword ptr [rbp - 0x80]
    r12 = v3592;

    // 0x180860c72: sub r15, rsi
    r15 = v4753;

    // 0x180860c75: imul r15, rcx
    r15 = v4755;

    // 0x180860c79: mov rcx, r13
    rcx = v4589;

    // 0x180860c8d: mov r10, r14
    r10 = v3082;

    // 0x180860c97: xor r10, r9
    r10 = v4778;

    // 0x180860c9e: mov rcx, r10
    rcx = v4800;

    // 0x180860ca5: mov r13, r10
    r13 = v4800;

    // 0x180860cb3: add rcx, r11
    rcx = t69;

    // 0x180860cea: mov r11, rcx
    r11 = v4903;

    // 0x180860cfb: mov rdi, r14
    rdi = v3082;

    // 0x180860cfe: xor rdi, rax
    rdi = v4923;

    // 0x180860d05: mov rcx, rdi
    rcx = v4934;

    // 0x180860d0c: mov r8, rdi
    r8 = v4934;

    // 0x180860d20: add r15, rsi
    r15 = v4763;

    // 0x180860d41: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2792;

    // 0x180860d48: mov rsi, rbx
    rsi = v5013;

    // 0x180860d4b: xor rsi, rdx
    rsi = t70;

    // 0x180860d4e: imul rsi, rdx
    rsi = t71;

    // 0x180860d52: mov rcx, rsi
    rcx = v5024;

    // 0x180860d55: shr rcx, 0x3c
    rcx = t72;

    // 0x180860d59: mov rax, rsi
    rax = v5024;

    // 0x180860d5c: shr rax, 0x20
    rax = t73;

    // 0x180860d60: shr rax, cl
    rax = t74;

    // 0x180860d63: add r9, r15
    r9 = v4981;

    // 0x180860d66: xor rax, rsi
    rax = t75;

    // 0x180860d69: imul rax, rdx
    rax = t76;

    // 0x180860d77: mov rsi, rbx
    rsi = v5013;

    // 0x180860d7a: xor rsi, rdx
    rsi = t77;

    // 0x180860d7d: imul rsi, rdx
    rsi = t78;

    // 0x180860d81: mov rcx, rsi
    rcx = v5083;

    // 0x180860d84: shr rcx, 0x3c
    rcx = t79;

    // 0x180860d88: mov rdi, rsi
    rdi = v5083;

    // 0x180860d8b: shr rdi, 0x20
    rdi = t80;

    // 0x180860d8f: shr rdi, cl
    rdi = t81;

    // 0x180860d92: xor rdi, rsi
    rdi = t82;

    // 0x180860d95: imul rdi, rdx
    rdi = t83;

    // 0x180860d99: xor rdi, rax
    rdi = t84;

    // 0x180860da6: xor rdx, rdi
    rdx = t85;

    // 0x180860db3: mov r8, rbx
    r8 = v5013;

    // 0x180860db6: xor r8, rdi
    r8 = t86;

    // 0x180860db9: imul r8, rdi
    r8 = t87;

    // 0x180860dbd: mov rcx, r8
    rcx = v5150;

    // 0x180860dc0: shr rcx, 0x3c
    rcx = t88;

    // 0x180860dc4: mov rsi, r8
    rsi = v5150;

    // 0x180860dc7: shr rsi, 0x20
    rsi = t89;

    // 0x180860dcb: shr rsi, cl
    rsi = t90;

    // 0x180860dce: xor rsi, r8
    rsi = t91;

    // 0x180860dd1: imul rsi, rdi
    rsi = t92;

    // 0x180860dd5: xor rsi, rax
    rsi = t93;

    // 0x180860de2: mov r8, rbx
    r8 = v5013;

    // 0x180860de5: xor r8, rdi
    r8 = t94;

    // 0x180860de8: imul r8, rdi
    r8 = t95;

    // 0x180860dec: mov rcx, r8
    rcx = v5208;

    // 0x180860def: shr rcx, 0x3c
    rcx = t96;

    // 0x180860df3: mov r11, r8
    r11 = v5208;

    // 0x180860df6: shr r11, 0x20
    r11 = t97;

    // 0x180860dfa: shr r11, cl
    r11 = t98;

    // 0x180860e07: xor rcx, rsi
    rcx = t99;

    // 0x180860e0a: or rcx, rdx
    rcx = t100;

    // 0x180860e0d: xor r11, r8
    r11 = t101;

    // 0x180860e10: imul r11, rdi
    r11 = t102;

    // 0x180860e14: xor r11, rax
    r11 = t103;

    // 0x180860e21: xor rdx, r11
    rdx = t104;

    // 0x180860e27: mov r11, qword ptr [rbp - 0x10]
    r11 = v2993;

    // 0x180860e43: imul r8, rsi
    r8 = v5293;

    // 0x180860e49: or rdx, rcx
    rdx = t105;

    // 0x180860e4c: sete sil
    rsi = t106;

    // 0x180860e50: mov r14, rsi
    r14 = v5332;

    // 0x180860e5d: mov rsi, rbx
    rsi = v5013;

    // 0x180860e60: xor rsi, rdx
    rsi = t107;

    // 0x180860e63: imul rsi, rdx
    rsi = t108;

    // 0x180860e67: mov rcx, rsi
    rcx = v5347;

    // 0x180860e6a: shr rcx, 0x3c
    rcx = t109;

    // 0x180860e6e: mov rdi, rsi
    rdi = v5347;

    // 0x180860e71: shr rdi, 0x20
    rdi = t110;

    // 0x180860e75: shr rdi, cl
    rdi = t111;

    // 0x180860e78: and r14d, r11d
    r14 = t112;

    // 0x180860e7b: mov r15, r14
    r15 = v5377;

    // 0x180860e82: xor rdi, rsi
    rdi = t113;

    // 0x180860e85: imul rdi, rdx
    rdi = t114;

    // 0x180860e89: xor rdi, rax
    rdi = t115;

    // 0x180860e8c: sub rdi, r9
    rdi = t116;

    // 0x180860e8f: sub rdi, r8
    rdi = t117;

    // 0x180860e9c: add r13, rdi
    r13 = t118;

    // 0x180860ea9: mov rdx, rbx
    rdx = v5013;

    // 0x180860eac: xor rdx, rax
    rdx = t119;

    // 0x180860eaf: imul rdx, rax
    rdx = t120;

    // 0x180860eb3: mov rcx, rdx
    rcx = v5452;

    // 0x180860eb6: shr rcx, 0x3c
    rcx = t121;

    // 0x180860eba: mov rdi, rdx
    rdi = v5452;

    // 0x180860ebd: shr rdi, 0x20
    rdi = t122;

    // 0x180860ec1: shr rdi, cl
    rdi = t123;

    // 0x180860ece: mov r14, rbx
    r14 = v5013;

    // 0x180860ed1: xor r14, rsi
    r14 = t124;

    // 0x180860ed4: imul r14, rsi
    r14 = t125;

    // 0x180860ed8: mov rcx, r14
    rcx = v5492;

    // 0x180860edb: shr rcx, 0x3c
    rcx = t126;

    // 0x180860edf: mov r11, r14
    r11 = v5492;

    // 0x180860ee2: shr r11, 0x20
    r11 = t127;

    // 0x180860ee6: shr r11, cl
    r11 = t128;

    // 0x180860ee9: xor rdi, rdx
    rdi = t129;

    // 0x180860eec: imul rdi, rax
    rdi = t130;

    // 0x180860ef0: xor r11, r14
    r11 = t131;

    // 0x180860ef3: imul r11, rsi
    r11 = t132;

    // 0x180860ef7: xor r11, rdi
    r11 = t133;

    // 0x180860f04: xor rax, r11
    rax = t134;

    // 0x180860f11: mov rsi, rbx
    rsi = v5013;

    // 0x180860f14: xor rsi, rdx
    rsi = t135;

    // 0x180860f17: imul rsi, rdx
    rsi = t136;

    // 0x180860f1b: mov rcx, rsi
    rcx = v5570;

    // 0x180860f1e: shr rcx, 0x3c
    rcx = t137;

    // 0x180860f22: mov r11, rsi
    r11 = v5570;

    // 0x180860f25: shr r11, 0x20
    r11 = t138;

    // 0x180860f29: shr r11, cl
    r11 = t139;

    // 0x180860f2c: xor r11, rsi
    r11 = t140;

    // 0x180860f2f: imul r11, rdx
    r11 = t141;

    // 0x180860f33: xor r11, rdi
    r11 = t142;

    // 0x180860f40: xor rsi, r11
    rsi = t143;

    // 0x180860f4d: mov r11, rbx
    r11 = v5013;

    // 0x180860f50: xor r11, rdx
    r11 = t144;

    // 0x180860f53: imul r11, rdx
    r11 = t145;

    // 0x180860f57: mov rcx, r11
    rcx = v5637;

    // 0x180860f5a: shr rcx, 0x3c
    rcx = t146;

    // 0x180860f5e: mov r14, r11
    r14 = v5637;

    // 0x180860f61: shr r14, 0x20
    r14 = t147;

    // 0x180860f65: shr r14, cl
    r14 = t148;

    // 0x180860f68: or rsi, rax
    rsi = t149;

    // 0x180860f6b: xor r14, r11
    r14 = t150;

    // 0x180860f6e: imul r14, rdx
    r14 = t151;

    // 0x180860f72: xor r14, rdi
    r14 = t152;

    // 0x180860f7f: xor rcx, r14
    rcx = t153;

    // 0x180860f82: imul r13, r15
    r13 = t154;

    // 0x180860f86: mov r14, qword ptr [rbp - 0x18]
    r14 = v3932;

    // 0x180860f8d: mov r15, r12
    r15 = v4729;

    // 0x180860f93: lea rax, [r8 + r13]
    rax = t155;

    // 0x180860f97: add rax, r9
    rax = t156;

    // 0x180860fa4: sub rdx, rax
    rdx = t157;

    // 0x180860fb6: or rcx, rsi
    rcx = t158;

    // 0x180860fbf: sete r10b
    r10 = t159;

    // 0x180860fd0: mov r12, rbx
    r12 = v5013;

    // 0x180860fd3: xor r12, rsi
    r12 = t160;

    // 0x180860fd6: imul r12, rsi
    r12 = t161;

    // 0x180860fda: mov rcx, r12
    rcx = v5783;

    // 0x180860fdd: shr rcx, 0x3c
    rcx = t162;

    // 0x180860fe1: mov r14, r12
    r14 = v5783;

    // 0x180860fe4: shr r14, 0x20
    r14 = t163;

    // 0x180860fe8: shr r14, cl
    r14 = t164;

    // 0x180860feb: xor r14, r12
    r14 = t165;

    // 0x180860fee: imul r14, rsi
    r14 = t166;

    // 0x180860ff2: xor r14, rdi
    r14 = t167;

    // 0x180860ff5: sub r14, r9
    r14 = t168;

    // 0x180860ff8: sub r14, r8
    r14 = t169;

    // 0x180860ffb: sub r14, r13
    r14 = t170;

    // 0x180860ffe: sub r14, rdx
    r14 = v5846;

    // 0x18086100b: add rsi, r14
    rsi = t171;

    // 0x18086100e: add rax, qword ptr [rbp - 0x50]
    rax = t172;

    // 0x180861012: add rax, rdx
    rax = v5872;

    // 0x18086101f: add rcx, rax
    rcx = t173;

    // 0x18086102a: add rcx, rsi
    rcx = v5890;

    // 0x18086103e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4355;

    // 0x180861045: sub rcx, rax
    rcx = t174;

    // 0x180861052: add rdx, rcx
    rdx = t175;

    // 0x180861055: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4879;

    // 0x180861069: mov r13, qword ptr [rbp - 0x48]
    r13 = v5377;

    // 0x18086106d: or r13, qword ptr [rbp - 0x40]
    r13 = t176;

    // 0x18086107f: setne dil
    rdi = t177;

    // 0x180861083: or dil, r8b
    rdi = t177;

    // 0x180861086: and dil, sil
    rdi = t178;

    // 0x18086108d: or rdi, r13
    rdi = v5976;

    // 0x180861090: imul rdi, rdx
    rdi = t179;

    // 0x1808610a1: mov rdx, r14
    rdx = v6030;

    // 0x1808610a7: sub rdx, rdi
    rdx = t180;

    // 0x1808610b4: add r9, rdx
    r9 = t181;

    // 0x1808610b7: add rdi, rax
    rdi = t182;

    // 0x1808610c4: add r8, rdi
    r8 = t183;

    // 0x1808610c7: mov rax, r10
    rax = v5765;

    // 0x1808610ca: or rax, r11
    rax = v5737;

    // 0x1808610d1: add r8, r9
    r8 = v6075;

    // 0x1808610e3: add r10, qword ptr [rbp - 0x60]
    r10 = v3576;

    // 0x1808610e7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4903;

    // 0x1808610eb: or rdx, qword ptr [rbp - 0x28]
    rdx = v4735;

    // 0x1808610ef: mov rsi, rbx
    rsi = v5013;

    // 0x1808610f2: lea edi, [rbx + 0x8a0]
    rdi = t184;

    // 0x1808610fe: and edi, r12d
    rdi = t185;

    // 0x180861104: mov r9, qword ptr [rbp - 0x148]
    r9 = v2833;

    // 0x18086110b: adc r9d, 0
    r9 = t186;

    // 0x18086110f: and r12d, r9d
    r12 = t187;

    // 0x180861112: shl r9, 0x1c
    r9 = t188;

    // 0x180861116: or rdi, r9
    rdi = t189;

    // 0x18086111d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3084;

    // 0x180861121: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5913;

    // 0x18086112c: mov r8, qword ptr [rbp - 0x140]
    r8 = v2907;

    // 0x180861133: adc r8b, 0
    r8 = t190;

    // 0x180861141: and rdi, r9
    rdi = t191;

    // 0x180861144: movzx r8d, r8b
    r8 = t192;

    // 0x180861148: shl r8, 0x38
    r8 = t193;

    // 0x18086114c: add rdi, r8
    rdi = t194;

    // 0x18086114f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3670;

    // 0x180861156: add rdi, rcx
    rdi = t195;

    // 0x18086116a: add r8, rcx
    r8 = t196;

    // 0x18086116d: imul rdi, rdx
    rdi = v6257;

    // 0x180861171: add r10, rdi
    r10 = t197;

    // 0x180861174: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3702;

    // 0x18086117b: sub rcx, rdi
    rcx = t198;

    // 0x18086117e: sub r8, rdi
    r8 = t199;

    // 0x180861181: imul rcx, r13
    rcx = t200;

    // 0x180861185: add r10, rcx
    r10 = t201;

    // 0x180861188: sub r8, rcx
    r8 = t202;

    // 0x180861195: add rdi, r8
    rdi = t203;

    // 0x18086119c: add rdi, r10
    rdi = v6324;

    // 0x1808611b0: mov r10, qword ptr [rbp - 0x110]
    r10 = v3619;

    // 0x1808611cd: add rsi, r8
    rsi = t204;

    // 0x1808611da: and rsi, rcx
    rsi = t205;

    // 0x1808611dd: imul rdi, rdx
    rdi = v6394;

    // 0x1808611e1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3744;

    // 0x1808611e8: sub rcx, rdi
    rcx = t206;

    // 0x1808611eb: imul rcx, r13
    rcx = t207;

    // 0x1808611ef: mov r9, rcx
    r9 = v6435;

    // 0x1808611f5: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3978;

    // 0x1808611fc: adc r11d, 0
    r11 = t208;

    // 0x180861200: shl r11, 0x28
    r11 = t209;

    // 0x180861204: or r11, rsi
    r11 = t210;

    // 0x180861207: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3723;

    // 0x18086120e: add rcx, r11
    rcx = t211;

    // 0x180861211: sub rcx, rdi
    rcx = t212;

    // 0x180861217: sub rcx, r9
    rcx = t213;

    // 0x18086121a: add rdi, r9
    rdi = t214;

    // 0x180861227: add r8, rdi
    r8 = t215;

    // 0x18086122e: add r8, rcx
    r8 = v6518;

    // 0x180861238: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3383;

    // 0x180861246: mov r12, qword ptr [rbp - 0x138]
    r12 = v3352;

    // 0x18086125e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4381;

    // 0x180861265: imul r8, rcx
    r8 = t216;

    // 0x180861269: or r13, rdx
    r13 = t217;

    // 0x18086126c: or r13, r12
    r13 = t218;

    // 0x18086126f: imul r13, rcx
    r13 = t219;

    // 0x180861281: imul r10, r13
    r10 = t220;

    // 0x180861285: add r10, r8
    r10 = t221;

    // 0x180861288: imul rcx, r9
    rcx = t222;

    // 0x18086128c: add rcx, r11
    rcx = t223;

    // 0x18086128f: imul r13, rdi
    r13 = t224;

    // 0x180861293: add r13, rcx
    r13 = t225;

    // 0x18086129a: add r13, r10
    r13 = v6603;

    // 0x1808612b1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4394;

    // 0x1808612b8: sub rdi, rcx
    rdi = t226;

    // 0x1808612c5: add r8, rdi
    r8 = t227;

    // 0x1808612cc: add r8, rcx
    r8 = v6667;

    // 0x1808612e0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3649;

    // 0x1808612f6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3576;

    // 0x1808612fa: add r8, rdi
    r8 = v6724;

    // 0x1808612fd: sub r9, rdi
    r9 = t228;

    // 0x18086130a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4407;

    // 0x180861311: imul rdi, rcx
    rdi = t229;

    // 0x180861315: lea r10, [r9 + rcx]
    r10 = t230;

    // 0x180861319: add rdi, r9
    rdi = t231;

    // 0x18086131c: mov r13, r12
    r13 = v6560;

    // 0x18086131f: or r13, rdx
    r13 = v6760;

    // 0x180861322: imul rdx, r10
    rdx = v6750;

    // 0x180861326: add r8, rdx
    r8 = t232;

    // 0x180861329: sub rdi, rdx
    rdi = t233;

    // 0x18086132c: sub r10, rdx
    r10 = t234;

    // 0x18086132f: mov r15, qword ptr [rbp - 0x40]
    r15 = v5301;

    // 0x180861333: imul rdi, r15
    rdi = v6781;

    // 0x180861337: add r8, rdi
    r8 = t235;

    // 0x18086133a: sub r10, rdi
    r10 = t236;

    // 0x18086133d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4420;

    // 0x180861366: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3082;

    // 0x18086137b: mov rdi, r13
    rdi = v6847;

    // 0x18086139c: add r9, r13
    r9 = v6855;

    // 0x18086139f: add rsi, r9
    rsi = v6873;

    // 0x1808613aa: sub r13, rsi
    r13 = v6855;

    // 0x1808613ad: add r13, r12
    r13 = v6893;

    // 0x1808613b0: add r9, qword ptr [rbp - 0xe8]
    r9 = v4280;

    // 0x1808613bb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5377;

    // 0x1808613c3: sub r9, rsi
    r9 = v6913;

    // 0x1808613c6: sub r9, r13
    r9 = v6931;

    // 0x1808613cd: or rax, rbx
    rax = v6925;

    // 0x1808613d0: imul r10, rax
    r10 = t237;

    // 0x1808613d4: add r10, r8
    r10 = t238;

    // 0x1808613d7: mov r12, qword ptr [rbp - 0x30]
    r12 = v3084;

    // 0x1808613e3: add rdx, rcx
    rdx = v6819;

    // 0x1808613f2: add rdi, r14
    rdi = v6861;

    // 0x1808613f5: add rdi, rsi
    rdi = v6889;

    // 0x1808613f8: add rdi, r13
    rdi = v6927;

    // 0x1808613fb: add r9, rdi
    r9 = v7022;

    // 0x180861406: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4342;

    // 0x18086140a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4493;

    // 0x18086142e: imul rax, r15
    rax = v7063;

    // 0x18086145c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3441;

    // 0x18086147c: add rsi, rdx
    rsi = v7139;

    // 0x18086147f: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7141;

    // 0x180861499: sub rdx, rdi
    rdx = v7153;

    // 0x1808614a9: imul r8, r15
    r8 = v7185;

    // 0x1808614be: imul r10, rbx
    r10 = t239;

    // 0x1808614c2: sub rdx, r10
    rdx = t240;

    // 0x1808614cf: add rbx, rdx
    rbx = t241;

    // 0x1808614da: sub rdx, rbx
    rdx = v7213;

    // 0x1808614dd: add rdx, r9
    rdx = t242;

    // 0x1808614e5: add rax, qword ptr [rbp - 0x68]
    rax = v4368;

    // 0x1808614ec: add rax, rdi
    rax = v7263;

    // 0x1808614f2: add rax, r10
    rax = t243;

    // 0x1808614f5: add rax, rbx
    rax = v7287;

    // 0x1808614f8: add rax, rdx
    rax = v7295;

    // 0x180861505: add rdx, rax
    rdx = t244;

    // 0x180861508: add rdx, qword ptr [rbp - 0x10]
    rdx = t245;

    // 0x180861513: pop rbp
    rbp = v2057;

    // 0x1805b1472: mov rbp, rsp
    rbp = v7342;

    // 0x1805b147c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805b1484: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7106;

    // 0x1805b14a3: mov rdx, rcx
    rdx = v7379;

    // 0x1805b1516: add r10, rsi
    r10 = v7503;

    // 0x1805b155b: mov rsi, rcx
    rsi = v7379;

    // 0x1805b1575: add r15, rdi
    r15 = v7619;

    // 0x1805b1599: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805b15ab: mov r11, rcx
    r11 = v7666;

    // 0x1805b15ae: mov rsi, rcx
    rsi = v7666;

    // 0x1805b15b1: xor r11, rdx
    r11 = t246;

    // 0x1805b15b4: imul r11, rdx
    r11 = t247;

    // 0x1805b15b8: mov rcx, r11
    rcx = v7681;

    // 0x1805b15bb: shr rcx, 0x3c
    rcx = t248;

    // 0x1805b15bf: mov rdi, r11
    rdi = v7681;

    // 0x1805b15c2: shr rdi, 0x20
    rdi = t249;

    // 0x1805b15c6: shr rdi, cl
    rdi = t250;

    // 0x1805b15cc: add r8, r9
    r8 = v7710;

    // 0x1805b15d3: xor rdi, r11
    rdi = t251;

    // 0x1805b15d6: imul rdi, rdx
    rdi = t252;

    // 0x1805b15e4: mov r9, rsi
    r9 = v7672;

    // 0x1805b15e7: xor r9, rax
    r9 = t253;

    // 0x1805b15ea: imul r9, rax
    r9 = t254;

    // 0x1805b15ee: mov rcx, r9
    rcx = v7759;

    // 0x1805b15f1: shr rcx, 0x3c
    rcx = t255;

    // 0x1805b15f5: mov rdx, r9
    rdx = v7759;

    // 0x1805b15f8: shr rdx, 0x20
    rdx = t256;

    // 0x1805b15fc: shr rdx, cl
    rdx = t257;

    // 0x1805b15ff: xor rdx, r9
    rdx = t258;

    // 0x1805b1602: imul rdx, rax
    rdx = t259;

    // 0x1805b1606: xor rdx, rdi
    rdx = t260;

    // 0x1805b1613: mov rbx, rsi
    rbx = v7672;

    // 0x1805b1616: xor rbx, r11
    rbx = t261;

    // 0x1805b1619: imul rbx, r11
    rbx = t262;

    // 0x1805b161d: mov rcx, rbx
    rcx = v7817;

    // 0x1805b1620: shr rcx, 0x3c
    rcx = t263;

    // 0x1805b1624: mov rax, rbx
    rax = v7817;

    // 0x1805b1627: shr rax, 0x20
    rax = t264;

    // 0x1805b162b: shr rax, cl
    rax = t265;

    // 0x1805b1638: add r9, rdx
    r9 = t266;

    // 0x1805b163b: xor rax, rbx
    rax = t267;

    // 0x1805b163e: imul rax, r11
    rax = t268;

    // 0x1805b1642: xor rax, rdi
    rax = t269;

    // 0x1805b164f: mov r11, rsi
    r11 = v7672;

    // 0x1805b1656: xor r11, rdx
    r11 = t270;

    // 0x1805b1659: imul r11, rdx
    r11 = t271;

    // 0x1805b165d: mov rcx, r11
    rcx = v7896;

    // 0x1805b1660: shr rcx, 0x3c
    rcx = t272;

    // 0x1805b1664: mov rbx, r11
    rbx = v7896;

    // 0x1805b1667: shr rbx, 0x20
    rbx = t273;

    // 0x1805b166b: shr rbx, cl
    rbx = t274;

    // 0x1805b1678: xor rcx, rax
    rcx = t275;

    // 0x1805b167b: xor rbx, r11
    rbx = t276;

    // 0x1805b167e: imul rbx, rdx
    rbx = t277;

    // 0x1805b1682: xor rbx, rdi
    rbx = t278;

    // 0x1805b168f: xor rax, rbx
    rax = t279;

    // 0x1805b1692: mov r8, r14
    r8 = v7366;

    // 0x1805b16ba: or rax, rcx
    rax = t280;

    // 0x1805b16bd: sete bl
    rbx = t281;

    // 0x1805b16ca: mov r11, rsi
    r11 = v7672;

    // 0x1805b16cd: xor r11, rax
    r11 = t282;

    // 0x1805b16d0: imul r11, rax
    r11 = t283;

    // 0x1805b16d4: mov rcx, r11
    rcx = v8031;

    // 0x1805b16d7: shr rcx, 0x3c
    rcx = t284;

    // 0x1805b16db: mov r14, r11
    r14 = v8031;

    // 0x1805b16de: shr r14, 0x20
    r14 = t285;

    // 0x1805b16e2: shr r14, cl
    r14 = t286;

    // 0x1805b16e5: xor r14, r11
    r14 = t287;

    // 0x1805b16e8: imul r14, rax
    r14 = t288;

    // 0x1805b16ec: xor r14, rdi
    r14 = t289;

    // 0x1805b16fe: sete dl
    rdx = t290;

    // 0x1805b1701: and edx, ebx
    rdx = t291;

    // 0x1805b1703: imul rdx, r9
    rdx = t292;

    // 0x1805b1714: mov rdi, r8
    rdi = v7961;

    // 0x1805b1731: mov rax, qword ptr [r12 + 0x38]
    rax = v6096;

    // 0x1805b1740: mov r14, rax
    r14 = v8136;

    // 0x1805b1743: mov rsi, rax
    rsi = v8136;

    // 0x1805b1746: xor r14, r9
    r14 = t293;

    // 0x1805b1749: imul r14, r9
    r14 = t294;

    // 0x1805b174d: mov rcx, r14
    rcx = v8151;

    // 0x1805b1750: shr rcx, 0x3c
    rcx = t295;

    // 0x1805b1754: mov rbx, r14
    rbx = v8151;

    // 0x1805b1757: shr rbx, 0x20
    rbx = t296;

    // 0x1805b175b: shr rbx, cl
    rbx = t297;

    // 0x1805b175e: mov rax, qword ptr [r12]
    rax = v6193;

    // 0x1805b1766: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805b1772: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805b177e: mov rax, qword ptr [r12 + 0x78]
    rax = v6354;

    // 0x1805b178a: mov rax, qword ptr [r12 + 0x80]
    rax = v6530;

    // 0x1805b1796: mov rax, qword ptr [r12 + 0xa0]
    rax = v6639;

    // 0x1805b17a5: mov rax, qword ptr [r12 + 0xf0]
    rax = v6962;

    // 0x1805b17b4: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1805b17c3: mov rax, qword ptr [r12 + 0x170]
    rax = v7030;

    // 0x1805b17ed: mov rax, qword ptr [r12 + 0x198]
    rax = v7085;

    // 0x1805b180b: xor rbx, r14
    rbx = t298;

    // 0x1805b180e: imul rbx, r9
    rbx = t299;

    // 0x1805b181c: mov r10, rsi
    r10 = v8142;

    // 0x1805b181f: xor r10, r9
    r10 = t300;

    // 0x1805b1822: imul r10, r9
    r10 = t301;

    // 0x1805b1826: mov rcx, r10
    rcx = v8379;

    // 0x1805b1829: shr rcx, 0x3c
    rcx = t302;

    // 0x1805b182d: mov r14, r10
    r14 = v8379;

    // 0x1805b1830: shr r14, 0x20
    r14 = t303;

    // 0x1805b1834: shr r14, cl
    r14 = t304;

    // 0x1805b1837: xor r14, r10
    r14 = t305;

    // 0x1805b183a: imul r14, r9
    r14 = t306;

    // 0x1805b183e: xor r14, rbx
    r14 = t307;

    // 0x1805b184b: xor r9, r14
    r9 = t308;

    // 0x1805b1858: mov rax, rsi
    rax = v8142;

    // 0x1805b185b: mov r8, rsi
    r8 = v8142;

    // 0x1805b185e: xor rax, r14
    rax = t309;

    // 0x1805b1861: imul rax, r14
    rax = t310;

    // 0x1805b1865: mov rcx, rax
    rcx = v8448;

    // 0x1805b1868: shr rcx, 0x3c
    rcx = t311;

    // 0x1805b186c: mov r10, rax
    r10 = v8448;

    // 0x1805b186f: shr r10, 0x20
    r10 = t312;

    // 0x1805b1873: shr r10, cl
    r10 = t313;

    // 0x1805b1876: xor r10, rax
    r10 = t314;

    // 0x1805b1879: imul r10, r14
    r10 = t315;

    // 0x1805b187d: xor r10, rbx
    r10 = t316;

    // 0x1805b188a: mov rax, r8
    rax = v8439;

    // 0x1805b1891: xor rax, rsi
    rax = t317;

    // 0x1805b1894: imul rax, rsi
    rax = t318;

    // 0x1805b1898: mov rcx, rax
    rcx = v8517;

    // 0x1805b189b: shr rcx, 0x3c
    rcx = t319;

    // 0x1805b189f: mov r14, rax
    r14 = v8517;

    // 0x1805b18a2: shr r14, 0x20
    r14 = t320;

    // 0x1805b18a6: shr r14, cl
    r14 = t321;

    // 0x1805b18b3: xor rcx, r10
    rcx = t322;

    // 0x1805b18b6: or rcx, r9
    rcx = t323;

    // 0x1805b18b9: xor r14, rax
    r14 = t324;

    // 0x1805b18bc: imul r14, rsi
    r14 = t325;

    // 0x1805b18c0: xor r14, rbx
    r14 = t326;

    // 0x1805b18cd: xor rax, r14
    rax = t327;

    // 0x1805b18e7: sub r9, rdx
    r9 = t328;

    // 0x1805b18ea: imul r9, rsi
    r9 = v8622;

    // 0x1805b18f0: or rax, rcx
    rax = t329;

    // 0x1805b18f3: sete sil
    rsi = t330;

    // 0x1805b18f7: mov r10, rsi
    r10 = v8648;

    // 0x1805b1904: mov rsi, r8
    rsi = v8439;

    // 0x1805b1907: xor rsi, rax
    rsi = t331;

    // 0x1805b190a: imul rsi, rax
    rsi = t332;

    // 0x1805b190e: mov rcx, rsi
    rcx = v8663;

    // 0x1805b1911: shr rcx, 0x3c
    rcx = t333;

    // 0x1805b1915: mov r14, rsi
    r14 = v8663;

    // 0x1805b1918: shr r14, 0x20
    r14 = t334;

    // 0x1805b191c: shr r14, cl
    r14 = t335;

    // 0x1805b191f: and r10d, r11d
    r10 = t336;

    // 0x1805b1926: xor r14, rsi
    r14 = t337;

    // 0x1805b1929: imul r14, rax
    r14 = t338;

    // 0x1805b192d: xor r14, rbx
    r14 = t339;

    // 0x1805b1937: add r9, rdx
    r9 = t340;

    // 0x1805b193a: mov rax, r14
    rax = v8722;

    // 0x1805b193d: sub rax, r9
    rax = t341;

    // 0x1805b194a: add r11, rax
    r11 = t342;

    // 0x1805b194d: imul r11, r10
    r11 = t343;

    // 0x1805b196a: mov rdx, rcx
    rdx = v8774;

    // 0x1805b196d: mov rsi, rcx
    rsi = v8774;

    // 0x1805b1970: xor rdx, rax
    rdx = v8778;

    // 0x1805b1977: mov rcx, rdx
    rcx = v8791;

    // 0x1805b197e: mov rbx, rdx
    rbx = v8791;

    // 0x1805b1988: add r11, r9
    r11 = t344;

    // 0x1805b199c: mov rdx, rsi
    rdx = v8782;

    // 0x1805b199f: xor rdx, rax
    rdx = v8839;

    // 0x1805b19a6: mov rcx, rdx
    rcx = v8850;

    // 0x1805b19ad: mov r10, rdx
    r10 = v8850;

    // 0x1805b19c0: mov r14b, byte ptr [rbp - 1]
    r14 = t345;

    // 0x1805b19d1: sub rdi, r11
    rdi = t346;

    // 0x1805b19db: imul rdi, rax
    rdi = v8903;

    // 0x1805b19fb: mov rax, rcx
    rax = v8962;

    // 0x1805b1a0f: mov rbx, rsi
    rbx = v8782;

    // 0x1805b1a12: xor rsi, rdx
    rsi = v8977;

    // 0x1805b1a19: mov rcx, rsi
    rcx = v8988;

    // 0x1805b1a20: mov r9, rsi
    r9 = v8988;

    // 0x1805b1a69: mov rsi, rbx
    rsi = v8979;

    // 0x1805b1a6c: mov r13, rbx
    r13 = v8979;

    // 0x1805b1a76: xor rsi, rdx
    rsi = v9068;

    // 0x1805b1a7d: mov rcx, rsi
    rcx = v9092;

    // 0x1805b1a84: mov r8, rsi
    r8 = v9092;

    // 0x1805b1a98: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7718;

    // 0x1805b1adc: mov rsi, r13
    rsi = v9072;

    // 0x1805b1adf: xor rsi, rdx
    rsi = v9204;

    // 0x1805b1ae6: mov rcx, rsi
    rcx = v9215;

    // 0x1805b1aed: mov r8, rsi
    r8 = v9215;

    // 0x1805b1b01: sub r8, r11
    r8 = t347;

    // 0x1805b1b04: sub r8, rdi
    r8 = t348;

    // 0x1805b1b11: add rdx, r8
    rdx = t349;

    // 0x1805b1b1e: mov r15, qword ptr [rbp - 0x38]
    r15 = v8284;

    // 0x1805b1b22: mov r8, r15
    r8 = v9290;

    // 0x1805b1b25: xor r8, r9
    r8 = v9288;

    // 0x1805b1b2c: mov rcx, r8
    rcx = v9301;

    // 0x1805b1b33: mov rsi, r8
    rsi = v9301;

    // 0x1805b1b4a: mov r14, r15
    r14 = v9290;

    // 0x1805b1b4d: xor r14, r10
    r14 = v9337;

    // 0x1805b1b54: mov rcx, r14
    rcx = v9348;

    // 0x1805b1b5b: mov r8, r14
    r8 = v9348;

    // 0x1805b1b7d: mov r10, r15
    r10 = v9290;

    // 0x1805b1b80: xor r10, r9
    r10 = v9399;

    // 0x1805b1b87: mov rcx, r10
    rcx = v9410;

    // 0x1805b1b8e: mov r14, r10
    r14 = v9410;

    // 0x1805b1b95: shr r14, cl
    r14 = v9425;

    // 0x1805b1bd0: mov r12, qword ptr [rbp - 0x30]
    r12 = v8118;

    // 0x1805b1bd7: mov rax, qword ptr [rbp - 0x68]
    rax = v7438;

    // 0x1805b1bdd: lea rsi, [rdi + rdx]
    rsi = v8924;

    // 0x1805b1be1: add rsi, r11
    rsi = t350;

    // 0x1805b1bee: sub r10, rsi
    r10 = t351;

    // 0x1805b1c0c: mov r14, r15
    r14 = v9290;

    // 0x1805b1c0f: mov r13, r15
    r13 = v9290;

    // 0x1805b1c12: xor r14, r9
    r14 = v9569;

    // 0x1805b1c19: mov rcx, r14
    rcx = v9582;

    // 0x1805b1c20: mov r15, r14
    r15 = v9582;

    // 0x1805b1c54: mov r15, r13
    r15 = v9573;

    // 0x1805b1c57: xor r15, r9
    r15 = v9655;

    // 0x1805b1c5e: mov rcx, r15
    rcx = v9666;

    // 0x1805b1c65: mov r13, r15
    r13 = v9666;

    // 0x1805b1c79: sub r13, r11
    r13 = t352;

    // 0x1805b1c7c: sub r13, rdi
    r13 = t353;

    // 0x1805b1c7f: sub r13, rdx
    r13 = v9721;

    // 0x1805b1c82: sub r13, r10
    r13 = v9729;

    // 0x1805b1c8f: add rax, r13
    rax = t354;

    // 0x1805b1c98: add rsi, qword ptr [rbp - 0x78]
    rsi = t355;

    // 0x1805b1c9c: add rsi, r10
    rsi = v9764;

    // 0x1805b1ca9: add rcx, rsi
    rcx = t356;

    // 0x1805b1cb0: mov rdi, r14
    rdi = v9757;

    // 0x1805b1cb3: add rcx, rax
    rcx = v9782;

    // 0x1805b1cc7: mov rsi, r12
    rsi = v9510;

    // 0x1805b1ccd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8439;

    // 0x1805b1cd1: sub rdx, rax
    rdx = t357;

    // 0x1805b1cde: add rcx, rdx
    rcx = t358;

    // 0x1805b1d06: or rax, rdi
    rax = v9889;

    // 0x1805b1d09: mov r12, rdi
    r12 = v9794;

    // 0x1805b1d0c: imul rcx, rax
    rcx = v9838;

    // 0x1805b1d10: add rdx, rcx
    rdx = t359;

    // 0x1805b1d1b: or r14, qword ptr [rbp - 0x80]
    r14 = v7477;

    // 0x1805b1d2c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8219;

    // 0x1805b1d33: sub rdi, rdx
    rdi = t360;

    // 0x1805b1d40: add rdi, rcx
    rdi = t361;

    // 0x1805b1d43: mov r13, qword ptr [rbp - 0x10]
    r13 = v9477;

    // 0x1805b1d47: mov r10, r13
    r10 = v9971;

    // 0x1805b1d4a: or r10, r14
    r10 = v9935;

    // 0x1805b1d4d: mov rcx, r10
    rcx = v9975;

    // 0x1805b1d59: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8193;

    // 0x1805b1d60: lea r8d, [r11 + rsi]
    r8 = t362;

    // 0x1805b1d64: and r8d, 0xffffff
    r8 = t363;

    // 0x1805b1d6b: mov r9, r11
    r9 = v9990;

    // 0x1805b1d6e: mov rbx, r11
    rbx = v9990;

    // 0x1805b1d71: shr r9, 0x18
    r9 = t364;

    // 0x1805b1d7b: setb r11b
    r11 = t365;

    // 0x1805b1d7f: add r9d, r11d
    r9 = t366;

    // 0x1805b1d82: mov rsi, r9
    rsi = v10032;

    // 0x1805b1d85: shl rsi, 0x18
    rsi = t367;

    // 0x1805b1d89: or r8, rsi
    r8 = t368;

    // 0x1805b1d8c: shr rbx, 0x30
    rbx = t369;

    // 0x1805b1d9a: sete r15b
    r15 = t370;

    // 0x1805b1d9e: and r15d, r11d
    r15 = t371;

    // 0x1805b1da1: add r15d, ebx
    r15 = t372;

    // 0x1805b1dae: and rsi, r8
    rsi = t373;

    // 0x1805b1db1: shl r15, 0x30
    r15 = t374;

    // 0x1805b1db5: or rsi, r15
    rsi = t375;

    // 0x1805b1db8: mov r8, qword ptr [rbp - 0x50]
    r8 = v7672;

    // 0x1805b1dbc: sub r8, rsi
    r8 = t376;

    // 0x1805b1dbf: imul r8, rax
    r8 = v10121;

    // 0x1805b1dc3: add r8, rsi
    r8 = t377;

    // 0x1805b1dca: sub rsi, rcx
    rsi = v10112;

    // 0x1805b1dcd: sub rsi, rdx
    rsi = t378;

    // 0x1805b1dda: add rsi, rax
    rsi = t379;

    // 0x1805b1ddd: mov r8, qword ptr [rbp - 0x18]
    r8 = v9543;

    // 0x1805b1de5: mov rax, rdi
    rax = v9963;

    // 0x1805b1de8: sub rax, rsi
    rax = v10184;

    // 0x1805b1deb: sub rax, rcx
    rax = v10186;

    // 0x1805b1dee: add rcx, rdx
    rcx = v9944;

    // 0x1805b1df1: add rcx, rsi
    rcx = v10202;

    // 0x1805b1e0c: add rbx, rax
    rbx = v10220;

    // 0x1805b1e0f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8232;

    // 0x1805b1e13: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8271;

    // 0x1805b1e1a: sub rdx, rsi
    rdx = t380;

    // 0x1805b1e2f: sub rax, rsi
    rax = t381;

    // 0x1805b1e32: sub rax, r10
    rax = v10276;

    // 0x1805b1e3f: add rcx, rax
    rcx = t382;

    // 0x1805b1e42: lea rax, [r10 + rsi]
    rax = v10253;

    // 0x1805b1e46: sub rdx, r10
    rdx = v10255;

    // 0x1805b1e4d: add rax, rcx
    rax = v10302;

    // 0x1805b1e50: sub rdx, rcx
    rdx = v10304;

    // 0x1805b1e57: add rdx, rax
    rdx = v10316;

    // 0x1805b1e5e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8245;

    // 0x1805b1e65: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8323;

    // 0x1805b1e6c: sub rcx, rdx
    rcx = t383;

    // 0x1805b1e6f: mov rax, qword ptr [rbp - 0x40]
    rax = v8602;

    // 0x1805b1e73: or rax, qword ptr [rbp - 0x70]
    rax = t384;

    // 0x1805b1e7b: mov r9, qword ptr [rbp - 0x60]
    r9 = v8911;

    // 0x1805b1e7f: or r9, r8
    r9 = v10387;

    // 0x1805b1e82: or r9, r12
    r9 = v10389;

    // 0x1805b1e85: or r9, rax
    r9 = t385;

    // 0x1805b1e88: or r9, r13
    r9 = v10403;

    // 0x1805b1e8b: mov r12, r13
    r12 = v9971;

    // 0x1805b1e8e: imul r9, rcx
    r9 = t386;

    // 0x1805b1e92: add r9, rdx
    r9 = t387;

    // 0x1805b1ea3: mov r13, qword ptr [rbp - 0x100]
    r13 = v8258;

    // 0x1805b1eaa: imul r10, r13
    r10 = t388;

    // 0x1805b1eae: mov r8d, r10d
    r8 = t389;

    // 0x1805b1ebb: mov rax, r8
    rax = v10442;

    // 0x1805b1ebe: xor rax, r11
    rax = t390;

    // 0x1805b1ec1: imul rax, r11
    rax = t391;

    // 0x1805b1ec5: mov rcx, rax
    rcx = v10455;

    // 0x1805b1ec8: shr rcx, 0x3c
    rcx = t392;

    // 0x1805b1ecc: mov rdx, rax
    rdx = v10455;

    // 0x1805b1ecf: shr rdx, 0x20
    rdx = t393;

    // 0x1805b1ed3: shr rdx, cl
    rdx = t394;

    // 0x1805b1ed6: xor rdx, rax
    rdx = t395;

    // 0x1805b1ee3: mov rdi, r8
    rdi = v10442;

    // 0x1805b1ee6: xor rdi, r15
    rdi = t396;

    // 0x1805b1ee9: imul rdi, r15
    rdi = t397;

    // 0x1805b1eed: mov rcx, rdi
    rcx = v10502;

    // 0x1805b1ef0: shr rcx, 0x3c
    rcx = t398;

    // 0x1805b1ef4: mov rax, rdi
    rax = v10502;

    // 0x1805b1ef7: shr rax, 0x20
    rax = t399;

    // 0x1805b1efb: shr rax, cl
    rax = t400;

    // 0x1805b1efe: imul rdx, r11
    rdx = t401;

    // 0x1805b1f02: xor rax, rdi
    rax = t402;

    // 0x1805b1f05: imul rax, r15
    rax = t403;

    // 0x1805b1f09: xor rax, rdx
    rax = t404;

    // 0x1805b1f16: mov r11, r8
    r11 = v10442;

    // 0x1805b1f19: xor r11, rdi
    r11 = t405;

    // 0x1805b1f1c: imul r11, rdi
    r11 = t406;

    // 0x1805b1f20: mov rcx, r11
    rcx = v10564;

    // 0x1805b1f23: shr rcx, 0x3c
    rcx = t407;

    // 0x1805b1f27: mov r15, r11
    r15 = v10564;

    // 0x1805b1f2a: shr r15, 0x20
    r15 = t408;

    // 0x1805b1f2e: shr r15, cl
    r15 = t409;

    // 0x1805b1f3b: xor rcx, rax
    rcx = t410;

    // 0x1805b1f3e: xor r15, r11
    r15 = t411;

    // 0x1805b1f41: imul r15, rdi
    r15 = t412;

    // 0x1805b1f45: xor r15, rdx
    r15 = t413;

    // 0x1805b1f52: xor rax, r15
    rax = t414;

    // 0x1805b1f55: or rax, rcx
    rax = t415;

    // 0x1805b1f62: xor r8, rdi
    r8 = t416;

    // 0x1805b1f65: imul r8, rdi
    r8 = t417;

    // 0x1805b1f69: mov rcx, r8
    rcx = v10645;

    // 0x1805b1f6c: shr rcx, 0x3c
    rcx = t418;

    // 0x1805b1f70: mov r11, r8
    r11 = v10645;

    // 0x1805b1f73: shr r11, 0x20
    r11 = t419;

    // 0x1805b1f77: shr r11, cl
    r11 = t420;

    // 0x1805b1f7a: xor r11, r8
    r11 = t421;

    // 0x1805b1f7d: imul r11, rdi
    r11 = t422;

    // 0x1805b1f81: xor r11, rdx
    r11 = t423;

    // 0x1805b1f8e: xor rcx, r11
    rcx = t424;

    // 0x1805b1f93: or rcx, rax
    rcx = t425;

    // 0x1805b1f96: sete dl
    rdx = t426;

    // 0x1805b1f99: and r10, 0xffffffffffffff00
    r10 = t427;

    // 0x1805b1fa0: sub r10, r13
    r10 = t428;

    // 0x1805b1fa3: add r10, rdx
    r10 = t429;

    // 0x1805b1fa6: mov r11, qword ptr [rbp - 0x60]
    r11 = v8911;

    // 0x1805b1faa: imul r10, r11
    r10 = v10732;

    // 0x1805b1fae: imul rsi, r13
    rsi = t430;

    // 0x1805b1fb2: sub rsi, r10
    rsi = t431;

    // 0x1805b1fb9: add rsi, r10
    rsi = v10742;

    // 0x1805b1fbc: add r13, rsi
    r13 = t432;

    // 0x1805b1fbf: mov rcx, r13
    rcx = v10770;

    // 0x1805b1fc2: mov r15, qword ptr [rbp - 0x98]
    r15 = v9903;

    // 0x1805b1fc9: mov rax, r15
    rax = v10780;

    // 0x1805b1fcc: mov r13, qword ptr [rbp - 0x18]
    r13 = v9543;

    // 0x1805b1fd0: or rax, r13
    rax = v10784;

    // 0x1805b1fd3: neg rsi
    rsi = t433;

    // 0x1805b1fda: add rsi, rcx
    rsi = v10778;

    // 0x1805b1fdd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9044;

    // 0x1805b1ff2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9796;

    // 0x1805b1ff9: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6970;

    // 0x1805b2004: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9909;

    // 0x1805b2012: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10336;

    // 0x1805b2026: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10133;

    // 0x1805b203a: setne cl
    rcx = t434;

    // 0x1805b203d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7477;

    // 0x1805b2041: or cl, sil
    rcx = t434;

    // 0x1805b204a: or r14, rax
    r14 = v10786;

    // 0x1805b2060: add rcx, qword ptr [rbp - 0xc8]
    rcx = v8979;

    // 0x1805b2067: mov r8, qword ptr [rbp - 0x110]
    r8 = v8310;

    // 0x1805b207f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8297;

    // 0x1805b2099: mov rax, qword ptr [rbp - 0x20]
    rax = v9865;

    // 0x1805b20a6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7438;

    // 0x1805b20aa: mov r8, qword ptr [rbp - 0x30]
    r8 = v8118;

    // 0x1805b20b1: or rsi, rax
    rsi = v11012;

    // 0x1805b20c0: mov rax, qword ptr [rbp - 0xe0]
    rax = v8962;

    // 0x1805b20c9: or rsi, r15
    rsi = v10780;

    // 0x1805b20cc: or rax, rsi
    rax = v11064;

    // 0x1805b20d6: add rdx, rdi
    rdx = v11078;

    // 0x1805b20d9: add rax, qword ptr [rbp - 0x90]
    rax = v7548;

    // 0x1805b212b: add rax, qword ptr [rbp - 0x108]
    rax = t435;

    // 0x1805b2132: imul rax, qword ptr [rbp - 0x70]
    rax = t436;

    // 0x1805b2137: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8206;

    // 0x1805b213e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8180;

    // 0x1805b2142: add rdx, rdi
    rdx = t437;

    // 0x1805b214f: add rcx, rdx
    rcx = t438;

    // 0x1805b2152: add rcx, rax
    rcx = t439;

    // 0x1805b215d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9477;

    // 0x1805b2161: or rdx, r11
    rdx = v10740;

    // 0x1805b216e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10369;

    // 0x1805b2172: imul rax, rcx
    rax = t440;

    // 0x1805b2187: imul rsi, rcx
    rsi = t441;

    // 0x1805b2195: add rcx, rsi
    rcx = t442;

    // 0x1805b2198: imul rcx, rdx
    rcx = v11262;

    // 0x1805b219c: sub rsi, rcx
    rsi = t443;

    // 0x1805b21a9: add rdx, rsi
    rdx = t444;

    // 0x1805b21b0: sub rsi, rdx
    rsi = v11274;

    // 0x1805b21b3: mov r8, rsi
    r8 = v11296;

    // 0x1805b21c0: add rsi, r8
    rsi = t445;

    // 0x1805b21c7: add rax, rdi
    rax = t446;

    // 0x1805b21ca: add rax, rcx
    rax = t447;

    // 0x1805b21cd: add rax, rdx
    rax = v11328;

    // 0x1805b21d0: add rax, rsi
    rax = v11336;

    // 0x1805b21dd: add rcx, rax
    rcx = t448;

    // 0x1805b21e0: add rcx, r10
    rcx = t449;

    // 0x1805b21ea: pop rbp
    rbp = v7337;

    // 0x1803b1658: mov rsp, r12
    rsp = v10831;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10844;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10243;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10868;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10423;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10892;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6691;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10805;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6983;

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
    rax = v10953;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v11410;

    // 0x180198970: mov r8, rcx
    r8 = v11410;

    // 0x180198977: mov r14, r8
    r14 = v11548;

    // 0x18019897e: mov rcx, r8
    rcx = v11548;

    // 0x180198988: mov rsi, rdx
    rsi = v11412;

    // 0x180198992: xor r14, rdi
    r14 = 0x913ce946f7ef323c;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v11649;

    // 0x18000fb7c: mov r9, rcx
    r9 = v11613;

    // 0x18000fb89: mov rdx, r8
    rdx = v11666;

    // 0x18000fb90: mov r10, rdx
    r10 = v11745;

    // 0x18000fb97: mov rcx, rdx
    rcx = v11745;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v11800;

    // 0x18000fc04: mov rax, r10
    rax = v11837;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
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
    *(uint8_t*)0x7fff001fee7f = t457;
    *(uint8_t*)0x7fff001fee7e = t458;
    *(uint8_t*)0x7fff001fee7d = t459;
    *(uint8_t*)0x7fff001fee7c = t460;
    *(uint8_t*)0x7fff001fee7b = t461;
    *(uint8_t*)0x7fff001fee7a = t462;
    *(uint8_t*)0x7fff001fee79 = t463;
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
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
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
    *(uint8_t*)0x7fff001feebf = t471;
    *(uint8_t*)0x7fff001feebe = t472;
    *(uint8_t*)0x7fff001feebd = t473;
    *(uint8_t*)0x7fff001feebc = t474;
    *(uint8_t*)0x7fff001feebb = t475;
    *(uint8_t*)0x7fff001feeba = t476;
    *(uint8_t*)0x7fff001feeb9 = t477;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t478;
    *(uint8_t*)0x7fff001feec6 = t479;
    *(uint8_t*)0x7fff001feec5 = t480;
    *(uint8_t*)0x7fff001feec4 = t481;
    *(uint8_t*)0x7fff001feec3 = t482;
    *(uint8_t*)0x7fff001feec2 = t483;
    *(uint8_t*)0x7fff001feec1 = t484;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t485;
    *(uint8_t*)0x7fff001feee6 = t486;
    *(uint8_t*)0x7fff001feee5 = t487;
    *(uint8_t*)0x7fff001feee4 = t488;
    *(uint8_t*)0x7fff001feee3 = t489;
    *(uint8_t*)0x7fff001feee2 = t490;
    *(uint8_t*)0x7fff001feee1 = t491;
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
    *(uint8_t*)0x7fff001feeff = t492;
    *(uint8_t*)0x7fff001feefe = t493;
    *(uint8_t*)0x7fff001feefd = t494;
    *(uint8_t*)0x7fff001feefc = t495;
    *(uint8_t*)0x7fff001feefb = t496;
    *(uint8_t*)0x7fff001feefa = t497;
    *(uint8_t*)0x7fff001feef9 = t498;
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
    *(uint8_t*)0x7fff001fef0f = t499;
    *(uint8_t*)0x7fff001fef0e = t500;
    *(uint8_t*)0x7fff001fef0d = t501;
    *(uint8_t*)0x7fff001fef0c = t502;
    *(uint8_t*)0x7fff001fef0b = t503;
    *(uint8_t*)0x7fff001fef0a = t504;
    *(uint8_t*)0x7fff001fef09 = t505;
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
    *(uint8_t*)0x7fff001fef37 = t506;
    *(uint8_t*)0x7fff001fef36 = t507;
    *(uint8_t*)0x7fff001fef35 = t508;
    *(uint8_t*)0x7fff001fef34 = t509;
    *(uint8_t*)0x7fff001fef33 = t510;
    *(uint8_t*)0x7fff001fef32 = t511;
    *(uint8_t*)0x7fff001fef31 = t512;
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
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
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
    *(uint8_t*)0x7fff001fef7f = t520;
    *(uint8_t*)0x7fff001fef7e = t521;
    *(uint8_t*)0x7fff001fef7d = t522;
    *(uint8_t*)0x7fff001fef7c = t523;
    *(uint8_t*)0x7fff001fef7b = t524;
    *(uint8_t*)0x7fff001fef7a = t525;
    *(uint8_t*)0x7fff001fef79 = t526;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t527;
    *(uint8_t*)0x7fff001fefbe = t528;
    *(uint8_t*)0x7fff001fefbd = t529;
    *(uint8_t*)0x7fff001fefbc = t530;
    *(uint8_t*)0x7fff001fefbb = t531;
    *(uint8_t*)0x7fff001fefba = t532;
    *(uint8_t*)0x7fff001fefb9 = t533;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e9be7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813fbbd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813fbbe4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18086068d: push rbp
    *(uint8_t*)0x7fff001fee37 = t527;
    *(uint8_t*)0x7fff001fee36 = t528;
    *(uint8_t*)0x7fff001fee35 = t529;
    *(uint8_t*)0x7fff001fee34 = t530;
    *(uint8_t*)0x7fff001fee33 = t531;
    *(uint8_t*)0x7fff001fee32 = t532;
    *(uint8_t*)0x7fff001fee31 = t533;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808606ad: mov eax, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1808606b0: and eax, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1808606b2: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = t536;
    *(uint8_t*)0x7fff001fedfe = t537;
    *(uint8_t*)0x7fff001fedfd = t538;
    *(uint8_t*)0x7fff001fedfc = t539;
    *(uint32_t*)0x7fff001fedfc = v2803;

    // 0x1808606ba: lea r12d, [r10 + rax]
    *(bytes<0>*)<sym> = t540;

    // 0x1808606be: and r12d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1808606c8: mov edx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1808606ca: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t543;
    *(uint8_t*)0x7fff001fecee = t544;
    *(uint8_t*)0x7fff001feced = t545;
    *(uint8_t*)0x7fff001fecec = t546;
    *(uint8_t*)0x7fff001feceb = t547;
    *(uint8_t*)0x7fff001fecea = t548;
    *(uint8_t*)0x7fff001fece9 = t549;
    *(uint64_t*)0x7fff001fece8 = v2833;

    // 0x1808606d1: and edx, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x1808606d3: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint32_t*)0x7fff001fedf8 = v2854;

    // 0x1808606d8: cmp r12d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1808606de: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t555;

    // 0x1808606f2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t556;
    *(uint8_t*)0x7fff001fecf6 = t557;
    *(uint8_t*)0x7fff001fecf5 = t558;
    *(uint8_t*)0x7fff001fecf4 = t559;
    *(uint8_t*)0x7fff001fecf3 = t560;
    *(uint8_t*)0x7fff001fecf2 = t561;
    *(uint8_t*)0x7fff001fecf1 = t562;
    *(uint64_t*)0x7fff001fecf0 = v2907;

    // 0x1808606f9: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t563;

    // 0x180860705: movzx eax, cl
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x180860728: cmp r13, rax
    *(bytes<0>*)<sym> = 0x46220f6306046fe;

    // 0x18086072e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2993;

    // 0x18086073e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6c8807205965cfd2;

    // 0x180860744: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180860751: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6c8807205965cfd1;

    // 0x18086076a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t566;
    *(uint8_t*)0x7fff001fee0e = t567;
    *(uint8_t*)0x7fff001fee0d = t568;
    *(uint8_t*)0x7fff001fee0c = t569;
    *(uint8_t*)0x7fff001fee0b = t570;
    *(uint8_t*)0x7fff001fee0a = t571;
    *(uint8_t*)0x7fff001fee09 = t572;
    *(uint64_t*)0x7fff001fee08 = v3067;

    // 0x180860852: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfb58333d2e95d338;

    // 0x180860859: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3352;

    // 0x180860878: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3383;

    // 0x180860893: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v3412;

    // 0x1808608aa: mov edi, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1808608ad: and edi, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1808608af: lea eax, [r10 + 0x1f8]
    *(bytes<0>*)<sym> = t574;

    // 0x1808608b6: and eax, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1808608bf: mov ebx, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x1808608c2: and ebx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1808608c4: cmp eax, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1808608c6: adc r8d, 0
    *(bytes<0>*)<sym> = t579;

    // 0x1808608ca: and ecx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1808608db: cmp ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1808608ee: movzx eax, dil
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x180860916: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3441;

    // 0x180860921: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3619;

    // 0x180860928: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t584;
    *(uint8_t*)0x7fff001fedd6 = t585;
    *(uint8_t*)0x7fff001fedd5 = t586;
    *(uint8_t*)0x7fff001fedd4 = t587;
    *(uint8_t*)0x7fff001fedd3 = t588;
    *(uint8_t*)0x7fff001fedd2 = t589;
    *(uint8_t*)0x7fff001fedd1 = t590;
    *(uint64_t*)0x7fff001fedd0 = v3576;

    // 0x180860930: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3649;

    // 0x180860945: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t591;
    *(uint8_t*)0x7fff001fed3e = t592;
    *(uint8_t*)0x7fff001fed3d = t593;
    *(uint8_t*)0x7fff001fed3c = t594;
    *(uint8_t*)0x7fff001fed3b = t595;
    *(uint8_t*)0x7fff001fed3a = t596;
    *(uint8_t*)0x7fff001fed39 = t597;
    *(uint64_t*)0x7fff001fed38 = v3670;

    // 0x18086094c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3084;

    // 0x180860957: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t598;
    *(uint8_t*)0x7fff001fed36 = t599;
    *(uint8_t*)0x7fff001fed35 = t600;
    *(uint8_t*)0x7fff001fed34 = t601;
    *(uint8_t*)0x7fff001fed33 = t602;
    *(uint8_t*)0x7fff001fed32 = t603;
    *(uint8_t*)0x7fff001fed31 = t604;
    *(uint64_t*)0x7fff001fed30 = v3702;

    // 0x18086096b: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3723;

    // 0x18086097c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t605;
    *(uint8_t*)0x7fff001fed1e = t606;
    *(uint8_t*)0x7fff001fed1d = t607;
    *(uint8_t*)0x7fff001fed1c = t608;
    *(uint8_t*)0x7fff001fed1b = t609;
    *(uint8_t*)0x7fff001fed1a = t610;
    *(uint8_t*)0x7fff001fed19 = t611;
    *(uint64_t*)0x7fff001fed18 = v3744;

    // 0x180860988: mov eax, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x18086098b: and eax, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x18086098d: lea ecx, [r10 + 0x758]
    *(bytes<0>*)<sym> = t613;

    // 0x180860994: and ecx, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x18086099d: mov edi, r11d
    *(bytes<0>*)<sym> = t615;

    // 0x1808609a0: and edi, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1808609a2: cmp ecx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x1808609a4: adc r11d, 0
    *(bytes<0>*)<sym> = t618;

    // 0x1808609b2: and eax, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x1808609bb: cmp eax, edi
    *(bytes<0>*)<sym> = t620;

    // 0x1808609c1: movzx eax, cx
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1808609f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb589b0d431d5ae2;

    // 0x1808609f9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3932;

    // 0x180860a07: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t623;
    *(uint8_t*)0x7fff001fedae = t624;
    *(uint8_t*)0x7fff001fedad = t625;
    *(uint8_t*)0x7fff001fedac = t626;
    *(uint8_t*)0x7fff001fedab = t627;
    *(uint8_t*)0x7fff001fedaa = t628;
    *(uint8_t*)0x7fff001feda9 = t629;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180860a22: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v3978;

    // 0x180860a29: cmp rax, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x180860a2c: mov ecx, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x180860a2f: adc ecx, 0
    *(bytes<0>*)<sym> = t639;

    // 0x180860a49: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3592;

    // 0x180860a6c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x7;

    // 0x180860a86: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180860ac9: cmp rdi, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180860ade: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4280;

    // 0x180860b11: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4342;

    // 0x180860b19: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t640;
    *(uint8_t*)0x7fff001fed86 = t641;
    *(uint8_t*)0x7fff001fed85 = t642;
    *(uint8_t*)0x7fff001fed84 = t643;
    *(uint8_t*)0x7fff001fed83 = t644;
    *(uint8_t*)0x7fff001fed82 = t645;
    *(uint8_t*)0x7fff001fed81 = t646;
    *(uint64_t*)0x7fff001fed80 = v4355;

    // 0x180860b24: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4368;

    // 0x180860b2f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t647;
    *(uint8_t*)0x7fff001fed76 = t648;
    *(uint8_t*)0x7fff001fed75 = t649;
    *(uint8_t*)0x7fff001fed74 = t650;
    *(uint8_t*)0x7fff001fed73 = t651;
    *(uint8_t*)0x7fff001fed72 = t652;
    *(uint8_t*)0x7fff001fed71 = t653;
    *(uint64_t*)0x7fff001fed70 = v4381;

    // 0x180860b3d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t654;
    *(uint8_t*)0x7fff001fed66 = t655;
    *(uint8_t*)0x7fff001fed65 = t656;
    *(uint8_t*)0x7fff001fed64 = t657;
    *(uint8_t*)0x7fff001fed63 = t658;
    *(uint8_t*)0x7fff001fed62 = t659;
    *(uint8_t*)0x7fff001fed61 = t660;
    *(uint64_t*)0x7fff001fed60 = v4394;

    // 0x180860b4b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t661;
    *(uint8_t*)0x7fff001fed5e = t662;
    *(uint8_t*)0x7fff001fed5d = t663;
    *(uint8_t*)0x7fff001fed5c = t664;
    *(uint8_t*)0x7fff001fed5b = t665;
    *(uint8_t*)0x7fff001fed5a = t666;
    *(uint8_t*)0x7fff001fed59 = t667;
    *(uint64_t*)0x7fff001fed58 = v4407;

    // 0x180860b59: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4420;

    // 0x180860b64: mov dword ptr [rcx + r12], r13d
    *(uint32_t*)0x7fff001fedb8 = 0x5215cdac;

    // 0x180860b97: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4493;

    // 0x180860be4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4582;

    // 0x180860c2a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4662;

    // 0x180860c34: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v4206;

    // 0x180860c64: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4735;

    // 0x180860c90: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3082;

    // 0x180860cb6: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x75f = 0x0;
    *(uint8_t*)0x75e = 0x0;
    *(uint8_t*)0x75d = 0x0;
    *(uint8_t*)0x75c = 0x0;
    *(uint8_t*)0x75b = 0x0;
    *(uint8_t*)0x75a = 0x0;
    *(uint8_t*)0x759 = 0x0;
    *(uint64_t*)0x758 = v4707;

    // 0x180860cd6: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4879;

    // 0x180860ced: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4903;

    // 0x180860e3f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5301;

    // 0x180860e78: and r14d, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x180860e7e: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t669;
    *(uint8_t*)0x7fff001fedee = t670;
    *(uint8_t*)0x7fff001feded = t671;
    *(uint8_t*)0x7fff001fedec = t672;
    *(uint8_t*)0x7fff001fedeb = t673;
    *(uint8_t*)0x7fff001fedea = t674;
    *(uint8_t*)0x7fff001fede9 = t675;
    *(uint64_t*)0x7fff001fede8 = v5377;

    // 0x180860faf: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5737;

    // 0x180861022: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5765;

    // 0x18086102d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t676;
    *(uint8_t*)0x7fff001fee26 = t677;
    *(uint8_t*)0x7fff001fee25 = t678;
    *(uint8_t*)0x7fff001fee24 = t679;
    *(uint8_t*)0x7fff001fee23 = t680;
    *(uint8_t*)0x7fff001fee22 = t681;
    *(uint8_t*)0x7fff001fee21 = t682;
    *(uint64_t*)0x7fff001fee20 = v5913;

    // 0x1808610f2: lea edi, [rbx + 0x8a0]
    *(bytes<0>*)<sym> = t683;

    // 0x1808610fe: and edi, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180861101: cmp edi, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t685;

    // 0x18086110b: adc r9d, 0
    *(bytes<0>*)<sym> = t686;

    // 0x18086110f: and r12d, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x180861119: cmp r12d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t688;

    // 0x180861125: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t689;
    *(uint8_t*)0x7fff001fee46 = t690;
    *(uint8_t*)0x7fff001fee45 = t691;
    *(uint8_t*)0x7fff001fee44 = t692;
    *(uint8_t*)0x7fff001fee43 = t693;
    *(uint8_t*)0x7fff001fee42 = t694;
    *(uint8_t*)0x7fff001fee41 = t695;
    *(uint64_t*)0x7fff001fee40 = v6193;

    // 0x180861128: mov qword ptr [rbx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t696;
    *(uint8_t*)0x7fff001fee7e = t697;
    *(uint8_t*)0x7fff001fee7d = t698;
    *(uint8_t*)0x7fff001fee7c = t699;
    *(uint8_t*)0x7fff001fee7b = t700;
    *(uint8_t*)0x7fff001fee7a = t701;
    *(uint8_t*)0x7fff001fee79 = t702;
    *(uint64_t*)0x7fff001fee78 = v6096;

    // 0x180861144: movzx r8d, r8b
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x18086119f: mov qword ptr [rbx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t705;
    *(uint8_t*)0x7fff001feebe = t706;
    *(uint8_t*)0x7fff001feebd = t707;
    *(uint8_t*)0x7fff001feebc = t708;
    *(uint8_t*)0x7fff001feebb = t709;
    *(uint8_t*)0x7fff001feeba = t710;
    *(uint8_t*)0x7fff001feeb9 = t711;
    *(uint64_t*)0x7fff001feeb8 = v6354;

    // 0x1808611f2: cmp rsi, r8
    *(bytes<0>*)<sym> = t712;

    // 0x1808611fc: adc r11d, 0
    *(bytes<0>*)<sym> = t713;

    // 0x180861231: mov qword ptr [rbx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t714;
    *(uint8_t*)0x7fff001feec6 = t715;
    *(uint8_t*)0x7fff001feec5 = t716;
    *(uint8_t*)0x7fff001feec4 = t717;
    *(uint8_t*)0x7fff001feec3 = t718;
    *(uint8_t*)0x7fff001feec2 = t719;
    *(uint8_t*)0x7fff001feec1 = t720;
    *(uint64_t*)0x7fff001feec0 = v6530;

    // 0x18086129d: mov qword ptr [rbx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t721;
    *(uint8_t*)0x7fff001feee6 = t722;
    *(uint8_t*)0x7fff001feee5 = t723;
    *(uint8_t*)0x7fff001feee4 = t724;
    *(uint8_t*)0x7fff001feee3 = t725;
    *(uint8_t*)0x7fff001feee2 = t726;
    *(uint8_t*)0x7fff001feee1 = t727;
    *(uint64_t*)0x7fff001feee0 = v6639;

    // 0x1808612cf: mov qword ptr [rbx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t728;
    *(uint8_t*)0x7fff001fef0e = t729;
    *(uint8_t*)0x7fff001fef0d = t730;
    *(uint8_t*)0x7fff001fef0c = t731;
    *(uint8_t*)0x7fff001fef0b = t732;
    *(uint8_t*)0x7fff001fef0a = t733;
    *(uint8_t*)0x7fff001fef09 = t734;
    *(uint64_t*)0x7fff001fef08 = v6691;

    // 0x1808613db: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t735;
    *(uint8_t*)0x7fff001fef36 = t736;
    *(uint8_t*)0x7fff001fef35 = t737;
    *(uint8_t*)0x7fff001fef34 = t738;
    *(uint8_t*)0x7fff001fef33 = t739;
    *(uint8_t*)0x7fff001fef32 = t740;
    *(uint8_t*)0x7fff001fef31 = t741;
    *(uint64_t*)0x7fff001fef30 = v6962;

    // 0x1808613e6: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6983;

    // 0x1808613fe: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v7030;

    // 0x180861435: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7085;

    // 0x18086144a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7106;

    // 0x1805b1471: push rbp
    *(uint8_t*)0x7fff001fee37 = t742;
    *(uint8_t*)0x7fff001fee36 = t743;
    *(uint8_t*)0x7fff001fee35 = t744;
    *(uint8_t*)0x7fff001fee34 = t745;
    *(uint8_t*)0x7fff001fee33 = t746;
    *(uint8_t*)0x7fff001fee32 = t747;
    *(uint8_t*)0x7fff001fee31 = t748;
    *(uint64_t*)0x7fff001fee30 = v7337;

    // 0x1805b14c0: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfcd9a6df8f48512b;

    // 0x1805b14d4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfcd9a6df8f48512c;

    // 0x1805b14db: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7438;

    // 0x1805b14e9: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x52b27851b4c18168;

    // 0x1805b14ec: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1805b14fa: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x52b27851b4c18167;

    // 0x1805b1505: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7477;

    // 0x1805b1526: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x87;
    *(uint8_t*)0x7fff001fed0e = 0xb6;
    *(uint8_t*)0x7fff001fed0d = 0xd2;
    *(uint8_t*)0x7fff001fed0c = 0x5e;
    *(uint8_t*)0x7fff001fed0b = 0xcd;
    *(uint8_t*)0x7fff001fed0a = 0xd5;
    *(uint8_t*)0x7fff001fed09 = 0xf6;
    *(uint64_t*)0x7fff001fed08 = v7521;

    // 0x1805b153c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7548;

    // 0x1805b1547: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7567;

    // 0x1805b15cf: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7718;

    // 0x1805b1652: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t749;
    *(uint8_t*)0x7fff001fede6 = t750;
    *(uint8_t*)0x7fff001fede5 = t751;
    *(uint8_t*)0x7fff001fede4 = t752;
    *(uint8_t*)0x7fff001fede3 = t753;
    *(uint8_t*)0x7fff001fede2 = t754;
    *(uint8_t*)0x7fff001fede1 = t755;
    *(uint64_t*)0x7fff001fede0 = v7672;

    // 0x1805b16b5: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1805b16fb: cmp r14, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x1805b1701: and edx, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x1805b1717: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x894d73f93ac8e8e4;

    // 0x1805b1762: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t758;
    *(uint8_t*)0x7fff001fedbe = t759;
    *(uint8_t*)0x7fff001fedbd = t760;
    *(uint8_t*)0x7fff001fedbc = t761;
    *(uint8_t*)0x7fff001fedbb = t762;
    *(uint8_t*)0x7fff001fedba = t763;
    *(uint8_t*)0x7fff001fedb9 = t764;
    *(uint64_t*)0x7fff001fedb8 = v8180;

    // 0x1805b176b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t765;
    *(uint8_t*)0x7fff001fed7e = t766;
    *(uint8_t*)0x7fff001fed7d = t767;
    *(uint8_t*)0x7fff001fed7c = t768;
    *(uint8_t*)0x7fff001fed7b = t769;
    *(uint8_t*)0x7fff001fed7a = t770;
    *(uint8_t*)0x7fff001fed79 = t771;
    *(uint64_t*)0x7fff001fed78 = v8193;

    // 0x1805b1777: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v8206;

    // 0x1805b1783: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t772;
    *(uint8_t*)0x7fff001fed86 = t773;
    *(uint8_t*)0x7fff001fed85 = t774;
    *(uint8_t*)0x7fff001fed84 = t775;
    *(uint8_t*)0x7fff001fed83 = t776;
    *(uint8_t*)0x7fff001fed82 = t777;
    *(uint8_t*)0x7fff001fed81 = t778;
    *(uint64_t*)0x7fff001fed80 = v8219;

    // 0x1805b1792: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t779;
    *(uint8_t*)0x7fff001fedee = t780;
    *(uint8_t*)0x7fff001feded = t781;
    *(uint8_t*)0x7fff001fedec = t782;
    *(uint8_t*)0x7fff001fedeb = t783;
    *(uint8_t*)0x7fff001fedea = t784;
    *(uint8_t*)0x7fff001fede9 = t785;
    *(uint64_t*)0x7fff001fede8 = v8232;

    // 0x1805b179e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t786;
    *(uint8_t*)0x7fff001fed3e = t787;
    *(uint8_t*)0x7fff001fed3d = t788;
    *(uint8_t*)0x7fff001fed3c = t789;
    *(uint8_t*)0x7fff001fed3b = t790;
    *(uint8_t*)0x7fff001fed3a = t791;
    *(uint8_t*)0x7fff001fed39 = t792;
    *(uint64_t*)0x7fff001fed38 = v8245;

    // 0x1805b17ad: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t793;
    *(uint8_t*)0x7fff001fed36 = t794;
    *(uint8_t*)0x7fff001fed35 = t795;
    *(uint8_t*)0x7fff001fed34 = t796;
    *(uint8_t*)0x7fff001fed33 = t797;
    *(uint8_t*)0x7fff001fed32 = t798;
    *(uint8_t*)0x7fff001fed31 = t799;
    *(uint64_t*)0x7fff001fed30 = v8258;

    // 0x1805b17bc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t800;
    *(uint8_t*)0x7fff001fed4e = t801;
    *(uint8_t*)0x7fff001fed4d = t802;
    *(uint8_t*)0x7fff001fed4c = t803;
    *(uint8_t*)0x7fff001fed4b = t804;
    *(uint8_t*)0x7fff001fed4a = t805;
    *(uint8_t*)0x7fff001fed49 = t806;
    *(uint64_t*)0x7fff001fed48 = v8271;

    // 0x1805b17cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8284;

    // 0x1805b17d7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8297;

    // 0x1805b17e6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8310;

    // 0x1805b17f5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x9;
    *(uint8_t*)0x7fff001fed46 = 0xf8;
    *(uint8_t*)0x7fff001fed45 = 0x90;
    *(uint8_t*)0x7fff001fed44 = 0x86;
    *(uint8_t*)0x7fff001fed43 = 0xd4;
    *(uint8_t*)0x7fff001fed42 = 0xef;
    *(uint8_t*)0x7fff001fed41 = 0x84;
    *(uint64_t*)0x7fff001fed40 = v8323;

    // 0x1805b1806: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1805b188d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t807;
    *(uint8_t*)0x7fff001fee16 = t808;
    *(uint8_t*)0x7fff001fee15 = t809;
    *(uint8_t*)0x7fff001fee14 = t810;
    *(uint8_t*)0x7fff001fee13 = t811;
    *(uint8_t*)0x7fff001fee12 = t812;
    *(uint8_t*)0x7fff001fee11 = t813;
    *(uint64_t*)0x7fff001fee10 = v8439;

    // 0x1805b18d2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xc8;
    *(uint8_t*)0x7fff001fee06 = 0xfb;
    *(uint8_t*)0x7fff001fee05 = 0x43;
    *(uint8_t*)0x7fff001fee04 = 0x87;
    *(uint8_t*)0x7fff001fee03 = 0x35;
    *(uint8_t*)0x7fff001fee02 = 0x1b;
    *(uint8_t*)0x7fff001fee01 = 0x4d;
    *(uint64_t*)0x7fff001fee00 = v8118;

    // 0x1805b18d9: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8602;

    // 0x1805b191f: and r10d, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x1805b1922: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t815;
    *(uint8_t*)0x7fff001fedc6 = t816;
    *(uint8_t*)0x7fff001fedc5 = t817;
    *(uint8_t*)0x7fff001fedc4 = t818;
    *(uint8_t*)0x7fff001fedc3 = t819;
    *(uint8_t*)0x7fff001fedc2 = t820;
    *(uint8_t*)0x7fff001fedc1 = t821;
    *(uint64_t*)0x7fff001fedc0 = v8693;

    // 0x1805b1930: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t822;
    *(uint8_t*)0x7fff001fed2e = t823;
    *(uint8_t*)0x7fff001fed2d = t824;
    *(uint8_t*)0x7fff001fed2c = t825;
    *(uint8_t*)0x7fff001fed2b = t826;
    *(uint8_t*)0x7fff001fed2a = t827;
    *(uint8_t*)0x7fff001fed29 = t828;
    *(uint64_t*)0x7fff001fed28 = v8722;

    // 0x1805b19d7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8911;

    // 0x1805b19f1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4b;
    *(uint8_t*)0x7fff001fed5e = 0x18;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0x8f;
    *(uint8_t*)0x7fff001fed5b = 0xd6;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0x83;
    *(uint64_t*)0x7fff001fed58 = v8944;

    // 0x1805b19fe: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8962;

    // 0x1805b1a34: mov word ptr [rcx + r15], r13w
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint16_t*)0x7fff001ff074 = 0x0;

    // 0x1805b1a50: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xea;
    *(uint8_t*)0x7fff001fed66 = 0x93;
    *(uint8_t*)0x7fff001fed65 = 0x4f;
    *(uint8_t*)0x7fff001fed64 = 0x6d;
    *(uint8_t*)0x7fff001fed63 = 0x3e;
    *(uint8_t*)0x7fff001fed62 = 0xc1;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v9044;

    // 0x1805b1a5b: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805b1a6f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8979;

    // 0x1805b1aa0: mov dword ptr [rcx + rbx], r15d
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint32_t*)0x7fff001ff070 = 0x0;

    // 0x1805b1ac5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe7;
    *(uint8_t*)0x7fff001fed76 = 0xd0;
    *(uint8_t*)0x7fff001fed75 = 0x7c;
    *(uint8_t*)0x7fff001fed74 = 0xa3;
    *(uint8_t*)0x7fff001fed73 = 0x94;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0xdf;
    *(uint64_t*)0x7fff001fed70 = v9177;

    // 0x1805b1acf: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1805b1bc1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9477;

    // 0x1805b1bc9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v6970;

    // 0x1805b1bf4: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9543;

    // 0x1805b1c43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x16dde442740c2e2a;

    // 0x1805b1cb6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t829;
    *(uint8_t*)0x7fff001fed8e = t830;
    *(uint8_t*)0x7fff001fed8d = t831;
    *(uint8_t*)0x7fff001fed8c = t832;
    *(uint8_t*)0x7fff001fed8b = t833;
    *(uint8_t*)0x7fff001fed8a = t834;
    *(uint8_t*)0x7fff001fed89 = t835;
    *(uint64_t*)0x7fff001fed88 = v9796;

    // 0x1805b1cf6: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9865;

    // 0x1805b1d13: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t836;
    *(uint8_t*)0x7fff001fee0e = t837;
    *(uint8_t*)0x7fff001fee0d = t838;
    *(uint8_t*)0x7fff001fee0c = t839;
    *(uint8_t*)0x7fff001fee0b = t840;
    *(uint8_t*)0x7fff001fee0a = t841;
    *(uint8_t*)0x7fff001fee09 = t842;
    *(uint64_t*)0x7fff001fee08 = v9909;

    // 0x1805b1d60: lea r8d, [r11 + rsi]
    *(bytes<0>*)<sym> = t843;

    // 0x1805b1d64: and r8d, 0xffffff
    *(bytes<0>*)<sym> = t844;

    // 0x1805b1d78: cmp r8d, esi
    *(bytes<0>*)<sym> = t845;

    // 0x1805b1d7f: add r9d, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x1805b1d93: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t847;

    // 0x1805b1d9e: and r15d, r11d
    *(bytes<0>*)<sym> = t848;

    // 0x1805b1da1: add r15d, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x1805b1dc6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t850;
    *(uint8_t*)0x7fff001fede6 = t851;
    *(uint8_t*)0x7fff001fede5 = t852;
    *(uint8_t*)0x7fff001fede4 = t853;
    *(uint8_t*)0x7fff001fede3 = t854;
    *(uint8_t*)0x7fff001fede2 = t855;
    *(uint8_t*)0x7fff001fede1 = t856;
    *(uint64_t*)0x7fff001fede0 = v10133;

    // 0x1805b1e01: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9903;

    // 0x1805b1e5a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t857;
    *(uint8_t*)0x7fff001fedee = t858;
    *(uint8_t*)0x7fff001feded = t859;
    *(uint8_t*)0x7fff001fedec = t860;
    *(uint8_t*)0x7fff001fedeb = t861;
    *(uint8_t*)0x7fff001fedea = t862;
    *(uint8_t*)0x7fff001fede9 = t863;
    *(uint64_t*)0x7fff001fede8 = v10336;

    // 0x1805b1e77: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t864;
    *(uint8_t*)0x7fff001fedf6 = t865;
    *(uint8_t*)0x7fff001fedf5 = t866;
    *(uint8_t*)0x7fff001fedf4 = t867;
    *(uint8_t*)0x7fff001fedf3 = t868;
    *(uint8_t*)0x7fff001fedf2 = t869;
    *(uint8_t*)0x7fff001fedf1 = t870;
    *(uint64_t*)0x7fff001fedf0 = v10369;

    // 0x1805b1eae: mov r8d, r10d
    *(bytes<0>*)<sym> = t871;

    // 0x1805b2000: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t872;
    *(uint8_t*)0x7fff001fee46 = t873;
    *(uint8_t*)0x7fff001fee45 = t874;
    *(uint8_t*)0x7fff001fee44 = t875;
    *(uint8_t*)0x7fff001fee43 = t876;
    *(uint8_t*)0x7fff001fee42 = t877;
    *(uint8_t*)0x7fff001fee41 = t878;
    *(uint64_t*)0x7fff001fee40 = v10829;

    // 0x1805b2008: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t879;
    *(uint8_t*)0x7fff001fee7e = t880;
    *(uint8_t*)0x7fff001fee7d = t881;
    *(uint8_t*)0x7fff001fee7c = t882;
    *(uint8_t*)0x7fff001fee7b = t883;
    *(uint8_t*)0x7fff001fee7a = t884;
    *(uint8_t*)0x7fff001fee79 = t885;
    *(uint64_t*)0x7fff001fee78 = v10844;

    // 0x1805b200d: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x1e;
    *(uint8_t*)0x7fff001feebe = 0x8f;
    *(uint8_t*)0x7fff001feebd = 0xc7;
    *(uint8_t*)0x7fff001feebc = 0xa7;
    *(uint8_t*)0x7fff001feebb = 0x1;
    *(uint8_t*)0x7fff001feeba = 0x69;
    *(uint8_t*)0x7fff001feeb9 = 0x83;
    *(uint64_t*)0x7fff001feeb8 = v10243;

    // 0x1805b2016: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t886;
    *(uint8_t*)0x7fff001feec6 = t887;
    *(uint8_t*)0x7fff001feec5 = t888;
    *(uint8_t*)0x7fff001feec4 = t889;
    *(uint8_t*)0x7fff001feec3 = t890;
    *(uint8_t*)0x7fff001feec2 = t891;
    *(uint8_t*)0x7fff001feec1 = t892;
    *(uint64_t*)0x7fff001feec0 = v10868;

    // 0x1805b201e: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t893;
    *(uint8_t*)0x7fff001feee6 = t894;
    *(uint8_t*)0x7fff001feee5 = t895;
    *(uint8_t*)0x7fff001feee4 = t896;
    *(uint8_t*)0x7fff001feee3 = t897;
    *(uint8_t*)0x7fff001feee2 = t898;
    *(uint8_t*)0x7fff001feee1 = t899;
    *(uint64_t*)0x7fff001feee0 = v10423;

    // 0x1805b202a: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t900;
    *(uint8_t*)0x7fff001feefe = t901;
    *(uint8_t*)0x7fff001feefd = t902;
    *(uint8_t*)0x7fff001feefc = t903;
    *(uint8_t*)0x7fff001feefb = t904;
    *(uint8_t*)0x7fff001feefa = t905;
    *(uint8_t*)0x7fff001feef9 = t906;
    *(uint64_t*)0x7fff001feef8 = v10892;

    // 0x1805b2032: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t907;
    *(uint8_t*)0x7fff001fef36 = t908;
    *(uint8_t*)0x7fff001fef35 = t909;
    *(uint8_t*)0x7fff001fef34 = t910;
    *(uint8_t*)0x7fff001fef33 = t911;
    *(uint8_t*)0x7fff001fef32 = t912;
    *(uint8_t*)0x7fff001fef31 = t913;
    *(uint64_t*)0x7fff001fef30 = v10805;

    // 0x1805b20e7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10953;

    // 0x1805b20ef: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11095;

    // 0x1805b20f7: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11103;

    // 0x1805b2119: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11155;

    // 0x1805b2155: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t914;
    *(uint8_t*)0x7fff001fefe6 = t915;
    *(uint8_t*)0x7fff001fefe5 = t916;
    *(uint8_t*)0x7fff001fefe4 = t917;
    *(uint8_t*)0x7fff001fefe3 = t918;
    *(uint8_t*)0x7fff001fefe2 = t919;
    *(uint8_t*)0x7fff001fefe1 = t920;
    *(uint64_t*)0x7fff001fefe0 = v11210;

    // 0x1803b165b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1660;

    // 0x1803b1668: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1803b166d;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t921;
    *(uint8_t*)0x7fff001feff6 = t922;
    *(uint8_t*)0x7fff001feff5 = t923;
    *(uint8_t*)0x7fff001feff4 = t924;
    *(uint8_t*)0x7fff001feff3 = t925;
    *(uint8_t*)0x7fff001feff2 = t926;
    *(uint8_t*)0x7fff001feff1 = t927;
    *(uint64_t*)0x7fff001feff0 = v11418;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t928;
    *(uint8_t*)0x7fff001fefee = t929;
    *(uint8_t*)0x7fff001fefed = t930;
    *(uint8_t*)0x7fff001fefec = t931;
    *(uint8_t*)0x7fff001fefeb = t932;
    *(uint8_t*)0x7fff001fefea = t933;
    *(uint8_t*)0x7fff001fefe9 = t934;
    *(uint64_t*)0x7fff001fefe8 = v11422;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t935;
    *(uint8_t*)0x7fff001fefe6 = t936;
    *(uint8_t*)0x7fff001fefe5 = t937;
    *(uint8_t*)0x7fff001fefe4 = t938;
    *(uint8_t*)0x7fff001fefe3 = t939;
    *(uint8_t*)0x7fff001fefe2 = t940;
    *(uint8_t*)0x7fff001fefe1 = t941;
    *(uint64_t*)0x7fff001fefe0 = v11438;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t942;
    *(uint8_t*)0x7fff001fefde = t943;
    *(uint8_t*)0x7fff001fefdd = t944;
    *(uint8_t*)0x7fff001fefdc = t945;
    *(uint8_t*)0x7fff001fefdb = t946;
    *(uint8_t*)0x7fff001fefda = t947;
    *(uint8_t*)0x7fff001fefd9 = t948;
    *(uint64_t*)0x7fff001fefd8 = v11396;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t949;
    *(uint8_t*)0x7fff001fefd6 = t950;
    *(uint8_t*)0x7fff001fefd5 = t951;
    *(uint8_t*)0x7fff001fefd4 = t952;
    *(uint8_t*)0x7fff001fefd3 = t953;
    *(uint8_t*)0x7fff001fefd2 = t954;
    *(uint8_t*)0x7fff001fefd1 = t955;
    *(uint64_t*)0x7fff001fefd0 = v11430;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t956;
    *(uint8_t*)0x7fff001fefa6 = t957;
    *(uint8_t*)0x7fff001fefa5 = t958;
    *(uint8_t*)0x7fff001fefa4 = t959;
    *(uint8_t*)0x7fff001fefa3 = t960;
    *(uint8_t*)0x7fff001fefa2 = t961;
    *(uint8_t*)0x7fff001fefa1 = t962;
    *(uint64_t*)0x7fff001fefa0 = v11577;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x1e;
    *(uint8_t*)0x7fff001fef9e = 0x8f;
    *(uint8_t*)0x7fff001fef9d = 0xc7;
    *(uint8_t*)0x7fff001fef9c = 0xa7;
    *(uint8_t*)0x7fff001fef9b = 0x1;
    *(uint8_t*)0x7fff001fef9a = 0x69;
    *(uint8_t*)0x7fff001fef99 = 0x83;
    *(uint64_t*)0x7fff001fef98 = v11542;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11631;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
