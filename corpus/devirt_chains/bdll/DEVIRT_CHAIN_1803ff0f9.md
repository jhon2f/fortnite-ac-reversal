# Devirtualized pseudocode — chain bdll_1803ff0f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff0f9` |
| seed | `0x64014b29e78bb6e6` |
| insns_emulated | `4000` |
| expected_insns | `2059` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x91aa1770e58dba5c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1875 |
| raw mem_writes | 6040 |
| stmts after lifting | 4237 |
| constant-only writes before fold | 2285 |
| constant-only writes after fold  | 2285 |
| byte-stores coalesced | 247 |
| stmts killed by DCE | 1648 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.64 |

## Final register state (meta.final_regs)

```
   rax = 0x91aa1770e58dabae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x91aa1770e58dba5e
```

## CSE common sub-expressions

```
    t1 = (v3173 ^ v3171)
    t2 = (v3175 * v3171)
    t3 = (v3186 >> 0x3c)
    t4 = (v3195 >> 0x20)
    t5 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
    t6 = (v3204 ^ v3182)
    t7 = (v3221 * v3171)
    t8 = (v3234 ^ v3232)
    t9 = (v3236 * v3232)
   t10 = (v3247 >> 0x3c)
   t11 = (v3256 >> 0x20)
   t12 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t13 = (v3265 ^ v3243)
   t14 = (v3272 * v3232)
   t15 = (v3279 ^ v3228)
   t16 = (v3290 + v3283)
   t17 = (v3313 ^ v3311)
   t18 = (v3315 * v3311)
   t19 = (v3326 >> 0x3c)
   t20 = (v3335 >> 0x20)
   t21 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t22 = (v3344 ^ v3322)
   t23 = (v3351 * v3311)
   t24 = (v3358 ^ v3228)
   t25 = (v3371 ^ v3369)
   t26 = (v3384 * v3369)
   t27 = (v3395 >> 0x3c)
   t28 = (v3404 >> 0x20)
   t29 = (v3406 >> (zext<64>(extract<7:0>(v3397)) & 0x3f))
   t30 = (v3420 ^ v3362)
   t31 = (v3413 ^ v3391)
   t32 = (v3429 * v3369)
   t33 = (v3436 ^ v3228)
   t34 = (v3447 ^ v3440)
   t35 = (v3449 | v3422)
   t36 = concat(0x0, ((v3646 == 1) ? 0x1 : 0x0))
   t37 = (v3169 ^ v3650)
   t38 = (v3652 * v3650)
   t39 = (v3663 >> 0x3c)
   t40 = (v3672 >> 0x20)
   t41 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t42 = (v3681 ^ v3659)
   t43 = (v3688 * v3650)
   t44 = (v3695 ^ v3228)
   t45 = concat(0x0, ((v3721 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3725)
   t47 = (v3726 * v3292)
   t48 = (v3768 ^ v3766)
   t49 = (v3770 * v3766)
   t50 = (v3781 >> 0x3c)
   t51 = (v3790 >> 0x20)
   t52 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t53 = (v3810 ^ v3806)
   t54 = (v3812 * v3806)
   t55 = (v3823 >> 0x3c)
   t56 = (v3832 >> 0x20)
   t57 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t58 = (v3799 ^ v3777)
   t59 = (v3848 * v3766)
   t60 = (v3841 ^ v3819)
   t61 = (v3859 * v3806)
   t62 = (v3866 ^ v3855)
   t63 = (v3877 ^ v3870)
   t64 = (v3888 ^ v3886)
   t65 = (v3890 * v3886)
   t66 = (v3901 >> 0x3c)
   t67 = (v3910 >> 0x20)
   t68 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t69 = (v3919 ^ v3897)
   t70 = (v3926 * v3886)
   t71 = (v3933 ^ v3855)
   t72 = (v3944 ^ v3937)
   t73 = (v3955 ^ v3953)
   t74 = (v3957 * v3953)
   t75 = (v3968 >> 0x3c)
   t76 = (v3977 >> 0x20)
   t77 = (v3979 >> (zext<64>(extract<7:0>(v3970)) & 0x3f))
   t78 = (v3946 | v3879)
   t79 = (v3986 ^ v3964)
   t80 = (v4000 * v3953)
   t81 = (v4007 ^ v3855)
   t82 = (v4018 ^ v4011)
   t83 = (v4027 - v3733)
   t84 = (v4020 | v3993)
   t85 = concat(0x0, ((v4053 == 1) ? 0x1 : 0x0))
   t86 = (v3764 ^ v4057)
   t87 = (v4059 * v4057)
   t88 = (v4070 >> 0x3c)
   t89 = (v4079 >> 0x20)
   t90 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t91 = zext<?>(v4095)
   t92 = (v4088 ^ v4066)
   t93 = (v4114 * v4057)
   t94 = (v4121 ^ v3855)
   t95 = (v4037 + v3733)
   t96 = (v4125 - v4132)
   t97 = (v4148 + v4140)
   t98 = (v4150 * v4096)
   t99 = (v4158 + v4132)
  t100 = (v4400 - v4225)
  t101 = (v4833 - v4225)
  t102 = (v4835 - v4414)
  t103 = (v4864 + v4843)
  t104 = (v4878 ^ v4874)
  t105 = (v4880 * v4874)
  t106 = (v4891 >> 0x3c)
  t107 = (v4900 >> 0x20)
  t108 = (v4902 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
  t109 = (v4918 ^ v4916)
  t110 = (v4920 * v4916)
  t111 = (v4931 >> 0x3c)
  t112 = (v4940 >> 0x20)
  t113 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t114 = (v4909 ^ v4887)
  t115 = (v4956 * v4874)
  t116 = (v4949 ^ v4927)
  t117 = (v4967 * v4916)
  t118 = (v4974 ^ v4963)
  t119 = (v4985 ^ v4978)
  t120 = (v4996 ^ v4994)
  t121 = (v4998 * v4994)
  t122 = (v5009 >> 0x3c)
  t123 = (v5018 >> 0x20)
  t124 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
  t125 = (v5027 ^ v5005)
  t126 = (v5034 * v4994)
  t127 = (v5041 ^ v4963)
  t128 = (v5052 ^ v5045)
  t129 = (v5063 ^ v5061)
  t130 = (v5065 * v5061)
  t131 = (v5076 >> 0x3c)
  t132 = (v5085 >> 0x20)
  t133 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
  t134 = (v5054 | v4987)
  t135 = (v5094 ^ v5072)
  t136 = (v5108 * v5061)
  t137 = (v5115 ^ v4963)
  t138 = (v5126 ^ v5119)
  t139 = (v5161 + v4225)
  t140 = (v5171 - v5163)
  t141 = (v5128 | v5101)
  t142 = concat(0x0, ((v5210 == 1) ? 0x1 : 0x0))
  t143 = (v5216 ^ v5214)
  t144 = (v5218 * v5214)
  t145 = (v5229 >> 0x3c)
  t146 = (v5238 >> 0x20)
  t147 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
  t148 = (v5247 ^ v5225)
  t149 = (v5272 * v5214)
  t150 = (v5279 ^ v4963)
  t151 = (v5283 - v4225)
  t152 = (v5290 - v4414)
  t153 = (v5322 + v5314)
  t154 = (v5163 + v4425)
  t155 = (v5348 + v5340)
  t156 = (v5407 - v5387)
  t157 = (v5635 * v5643)
  t158 = (v5629 - v5645)
  t159 = (v5657 + v5649)
  t160 = (v5587 | v5643)
  t161 = (v5589 | v5643)
  t162 = (v5750 * v5752)
  t163 = (v5758 * v5752)
  t164 = (v5754 * v5764)
  t165 = (v5760 + v5768)
  t166 = (v5748 * v5809)
  t167 = (v5815 * v5809)
  t168 = (v5811 * v5821)
  t169 = (v5817 + v5825)
  t170 = (v5649 - v5667)
  t171 = (v5886 + v5867)
  t172 = (v5939 - v5911)
  t173 = (v5954 + v5946)
  t174 = (v6017 + v6019)
  t175 = (v6019 - v6029)
  t176 = (v6043 - v6029)
  t177 = (v6029 + v6039)
  t178 = (v6045 - v6039)
  t179 = (v5741 * v6061)
  t180 = (v6069 + v6053)
  t181 = (v6092 - v6094)
  t182 = (v6104 + v6094)
  t183 = (v6131 * v6138)
  t184 = (v5766 * v6144)
  t185 = (v6146 + v6140)
  t186 = (v6138 * v6144)
  t187 = (v6158 + v5768)
  t188 = (v6215 * v6217)
  t189 = (v5802 * v6217)
  t190 = (v6229 * v6227)
  t191 = (v6231 + v6219)
  t192 = (v6252 * v6217)
  t193 = (v6254 + v6245)
  t194 = (v6223 * v6213)
  t195 = (v6270 + v6258)
  t196 = (v6217 * v6227)
  t197 = (v6272 + v6266)
  t198 = (v6280 + v6266)
  t199 = (v5793 * v6021)
  t200 = (v6351 + v6347)
  t201 = (v6409 * v6416)
  t202 = (v5823 * v6422)
  t203 = (v6424 + v6418)
  t204 = (v6416 * v6422)
  t205 = (v6436 + v5825)
  t206 = (v6538 + v6530)
  t207 = (v6562 + v6560)
  t208 = (v5645 + v3506)
  t209 = (v6576 + v5667)
  t210 = (v6616 + v6608)
  t211 = (v6618 + v5362)
  t212 = (v6839 ^ v6837)
  t213 = (v6841 * v6837)
  t214 = (v6852 >> 0x3c)
  t215 = (v6861 >> 0x20)
  t216 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t217 = (v6870 ^ v6848)
  t218 = (v6877 * v6837)
  t219 = (v6890 ^ v6888)
  t220 = (v6892 * v6888)
  t221 = (v6903 >> 0x3c)
  t222 = (v6912 >> 0x20)
  t223 = (v6914 >> (zext<64>(extract<7:0>(v6905)) & 0x3f))
  t224 = (v6921 ^ v6899)
  t225 = (v6928 * v6888)
  t226 = (v6935 ^ v6884)
  t227 = (v6946 ^ v6939)
  t228 = (v6957 ^ v6955)
  t229 = (v6959 * v6955)
  t230 = (v6970 >> 0x3c)
  t231 = (v6979 >> 0x20)
  t232 = (v6981 >> (zext<64>(extract<7:0>(v6972)) & 0x3f))
  t233 = (v6988 ^ v6966)
  t234 = (v6995 * v6955)
  t235 = (v7002 ^ v6884)
  t236 = (v7024 ^ v7006)
  t237 = (v7026 | v6948)
  t238 = concat(0x0, ((v7045 == 1) ? 0x1 : 0x0))
  t239 = (v7051 ^ v7049)
  t240 = (v7053 * v7049)
  t241 = (v7064 >> 0x3c)
  t242 = (v7073 >> 0x20)
  t243 = (v7075 >> (zext<64>(extract<7:0>(v7066)) & 0x3f))
  t244 = (v7082 ^ v7060)
  t245 = (v7089 * v7049)
  t246 = (v7096 ^ v6884)
  t247 = concat(0x0, ((v7122 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7172)
  t249 = (v7471 ^ v7469)
  t250 = (v7473 * v7469)
  t251 = (v7484 >> 0x3c)
  t252 = (v7493 >> 0x20)
  t253 = (v7495 >> (zext<64>(extract<7:0>(v7486)) & 0x3f))
  t254 = (v7513 ^ v7509)
  t255 = (v7515 * v7509)
  t256 = (v7526 >> 0x3c)
  t257 = (v7535 >> 0x20)
  t258 = (v7537 >> (zext<64>(extract<7:0>(v7528)) & 0x3f))
  t259 = (v7502 ^ v7480)
  t260 = (v7551 * v7469)
  t261 = (v7544 ^ v7522)
  t262 = (v7562 * v7509)
  t263 = (v7558 ^ v7569)
  t264 = (v7580 ^ v7573)
  t265 = (v7591 ^ v7589)
  t266 = (v7593 * v7589)
  t267 = (v7604 >> 0x3c)
  t268 = (v7613 >> 0x20)
  t269 = (v7615 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
  t270 = (v7622 ^ v7600)
  t271 = (v7629 * v7589)
  t272 = (v7636 ^ v7569)
  t273 = (v7660 ^ v7640)
  t274 = (v7671 ^ v7669)
  t275 = (v7673 * v7669)
  t276 = (v7684 >> 0x3c)
  t277 = (v7693 >> 0x20)
  t278 = (v7695 >> (zext<64>(extract<7:0>(v7686)) & 0x3f))
  t279 = (v7662 | v7582)
  t280 = (v7702 ^ v7680)
  t281 = (v7716 * v7669)
  t282 = (v7723 ^ v7647)
  t283 = (v7734 ^ v7727)
  t284 = (v7736 | v7709)
  t285 = concat(0x0, ((v7783 == 1) ? 0x1 : 0x0))
  t286 = concat(extract<63:8>(v7727), 0x1)
  t287 = (v7919 * v7173)
  t288 = (v7921 + v2234)
  t289 = zext<?>(v8157)
  t290 = zext<?>(v8162)
  t291 = (v8170 >> 0x17)
  t292 = concat(0x0, ((v8199 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v8207)
  t294 = (v8216 << 0x17)
  t295 = (v8218 | v8163)
  t296 = (v6671 >> 0x2e)
  t297 = concat(0x0, ((v8251 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v8255)
  t299 = zext<?>(v8263)
  t300 = (v8264 << 0x2e)
  t301 = (v8225 & v8279)
  t302 = (v8281 | v8272)
  t303 = (v8334 - v8288)
  t304 = (v8820 - v8332)
  t305 = (v8822 - v8816)
  t306 = (v9226 - v9228)
  t307 = (v9566 - v8139)
  t308 = (v9568 + v9557)
  t309 = (v9576 - v9530)
  t310 = (v9588 - v9584)
  t311 = (v9604 + v9596)
  t312 = (v9564 - v9690)
  t313 = (v9704 + v9692)
  t314 = (v9721 + v9711)
  t315 = (v9744 + v9719)
  t316 = (v9759 + v9751)
  t317 = (v9782 + v9719)
  t318 = (v9797 + v9789)
  t319 = (v9820 + v9719)
  t320 = (v9835 + v9827)
  t321 = (v9858 + v9719)
  t322 = (v9873 + v9865)
  t323 = (v9885 + v9719)
  t324 = (v9900 + v9892)
  t325 = (v9912 + v9719)
  t326 = (v9927 + v9919)
  t327 = (v9941 + v9719)
  t328 = (v9956 + v9948)
  t329 = (v9968 + v9719)
  t330 = (v9983 + v9975)
  t331 = (v9995 + v9719)
  t332 = (v10010 + v10002)
  t333 = (v10022 + v9719)
  t334 = (v10037 + v10029)
  t335 = (v10049 + v9719)
  t336 = (v10064 + v10056)
  t337 = (v10076 + v9719)
  t338 = (v10091 + v10083)
  t339 = (v10103 + v9719)
  t340 = (v10129 + v10121)
  t341 = (v10141 + v9719)
  t342 = (v10156 + v10148)
  t343 = (v10376 ^ v10372)
  t344 = (v10378 * v10372)
  t345 = (v10389 >> 0x3c)
  t346 = (v10398 >> 0x20)
  t347 = (v10400 >> (zext<64>(extract<7:0>(v10391)) & 0x3f))
  t348 = (v10407 ^ v10385)
  t349 = (v10414 * v10372)
  t350 = (v10421 ^ v6884)
  t351 = (v10434 ^ v10432)
  t352 = (v10436 * v10432)
  t353 = (v10447 >> 0x3c)
  t354 = (v10456 >> 0x20)
  t355 = (v10458 >> (zext<64>(extract<7:0>(v10449)) & 0x3f))
  t356 = (v10472 + v10425)
  t357 = (v10465 ^ v10443)
  t358 = (v10482 * v10432)
  t359 = (v10495 ^ v10493)
  t360 = (v10497 * v10493)
  t361 = (v10508 >> 0x3c)
  t362 = (v10517 >> 0x20)
  t363 = (v10519 >> (zext<64>(extract<7:0>(v10510)) & 0x3f))
  t364 = (v10526 ^ v10504)
  t365 = (v10533 * v10493)
  t366 = (v10540 ^ v10489)
  t367 = (v10551 ^ v10544)
  t368 = (v10562 ^ v10560)
  t369 = (v10564 * v10560)
  t370 = (v10575 >> 0x3c)
  t371 = (v10584 >> 0x20)
  t372 = (v10586 >> (zext<64>(extract<7:0>(v10577)) & 0x3f))
  t373 = (v10593 ^ v10571)
  t374 = (v10600 * v10560)
  t375 = (v10607 ^ v10489)
  t376 = (v10620 ^ v10618)
  t377 = (v10622 * v10618)
  t378 = (v10633 >> 0x3c)
  t379 = (v10642 >> 0x20)
  t380 = (v10644 >> (zext<64>(extract<7:0>(v10635)) & 0x3f))
  t381 = (v10658 ^ v10611)
  t382 = (v10660 | v10553)
  t383 = (v10651 ^ v10629)
  t384 = (v10674 * v10618)
  t385 = (v10681 ^ v10489)
  t386 = (v10692 ^ v10685)
  t387 = (v10474 * v7173)
  t388 = (v10729 - v10701)
  t389 = (v10694 | v10667)
  t390 = concat(0x0, ((v10755 == 1) ? 0x1 : 0x0))
  t391 = (v10763 ^ v10761)
  t392 = (v10765 * v10761)
  t393 = (v10776 >> 0x3c)
  t394 = (v10785 >> 0x20)
  t395 = (v10787 >> (zext<64>(extract<7:0>(v10778)) & 0x3f))
  t396 = zext<?>(v10801)
  t397 = (v10794 ^ v10772)
  t398 = (v10809 * v10761)
  t399 = (v10816 ^ v10489)
  t400 = (v10739 + v10701)
  t401 = (v10846 - v10838)
  t402 = (v10856 + v10848)
  t403 = (v10858 * v10802)
  t404 = (v10866 + v10838)
  t405 = (v10891 - v10872)
  t406 = (v11306 - v10872)
  t407 = (v11324 + v11316)
  t408 = (v11336 ^ v11334)
  t409 = (v11338 * v11334)
  t410 = (v11349 >> 0x3c)
  t411 = (v11358 >> 0x20)
  t412 = (v11360 >> (zext<64>(extract<7:0>(v11351)) & 0x3f))
  t413 = (v11367 ^ v11345)
  t414 = (v11374 * v11334)
  t415 = (v11381 ^ v7569)
  t416 = (v11417 - v10872)
  t417 = (v11443 - v11409)
  t418 = (v11467 + v11459)
  t419 = (v11409 + v7946)
  t420 = (v11493 + v11485)
  t421 = (v11528 - v10374)
  t422 = (v11542 - v11530)
  t423 = (v11554 | v11556)
  t424 = (v11558 | v10870)
  t425 = (v11583 * v11532)
  t426 = (v11552 + v11585)
  t427 = (v11544 - v11585)
  t428 = (v11532 - v11585)
  t429 = zext<?>(v11734)
  t430 = zext<?>(v11742)
  t431 = (v11743 * v11724)
  t432 = (v11762 - v11754)
  t433 = (v11724 - v11776)
  t434 = (v11794 - v11754)
  t435 = (v11839 + v11831)
  t436 = (v11919 - v11912)
  t437 = (v11921 + v11929)
  t438 = (v11939 * v11931)
  t439 = (v11945 - v11941)
  t440 = (v11947 - v11912)
  t441 = (v11955 + v11929)
  t442 = (v11975 - v11941)
  t443 = (v11941 + v11912)
  t444 = (v12007 + v11999)
  t445 = (v12042 - v12044)
  t446 = (v11576 * v12046)
  t447 = (v12044 + v12054)
  t448 = (v12060 - v12054)
  t449 = (v12046 - v12054)
  t450 = (v12788 & v12773)
  t451 = (v12797 >> 0x1b)
  t452 = (v12799 & v12773)
  t453 = (v12786 >> 0x36)
  t454 = (v12929 & v12931)
  t455 = (v12933 + v12933)
  t456 = (v12921 + v12931)
  t457 = (v12950 - v12940)
  t458 = (v13000 * v10870)
  t459 = (v13025 + v13019)
  t460 = (v12958 & v13052)
  t461 = (v13068 >> 0x24)
  t462 = (v12931 >> 0x23)
  t463 = zext<?>(v13291)
  t464 = zext<?>(v13307)
  t465 = (v12960 & v13337)
  t466 = zext<?>(v13354)
  t467 = (v13355 << 0x24)
  t468 = (v13363 + v13371)
  t469 = (v13378 - v12983)
  t470 = (v13386 - v13019)
  t471 = (v13402 - v13019)
  t472 = (v13474 - v13472)
  t473 = (v13484 + v13476)
  t474 = (v13506 - v13498)
  t475 = (v13520 - v13498)
  t476 = (v13540 + v13538)
  t477 = (v13498 + v7946)
  t478 = (v13566 + v13558)
  t479 = (v13601 * v7173)
  t480 = (v13607 + v13603)
  t481 = (v13603 - v13617)
  t482 = (v13629 + v13621)
  t483 = (v13631 * v10870)
  t484 = (v13621 - v13639)
  t485 = (v13651 + v13643)
  t486 = (v13673 + v13665)
  t487 = (v13695 + v13687)
  t488 = (v13617 + v7925)
  t489 = (v13709 + v13639)
  t490 = (v13749 + v13741)
  t491 = (v13751 + v13172)
  t492 = extract<63:56>(v2059)
  t493 = extract<55:48>(v2059)
  t494 = extract<47:40>(v2059)
  t495 = extract<39:32>(v2059)
  t496 = extract<31:24>(v2059)
  t497 = extract<23:16>(v2059)
  t498 = extract<15:8>(v2059)
  t499 = extract<63:56>(v2050)
  t500 = extract<55:48>(v2050)
  t501 = extract<47:40>(v2050)
  t502 = extract<39:32>(v2050)
  t503 = extract<31:24>(v2050)
  t504 = extract<23:16>(v2050)
  t505 = extract<15:8>(v2050)
  t506 = extract<63:56>(v2056)
  t507 = extract<55:48>(v2056)
  t508 = extract<47:40>(v2056)
  t509 = extract<39:32>(v2056)
  t510 = extract<31:24>(v2056)
  t511 = extract<23:16>(v2056)
  t512 = extract<15:8>(v2056)
  t513 = extract<63:56>(v2048)
  t514 = extract<55:48>(v2048)
  t515 = extract<47:40>(v2048)
  t516 = extract<39:32>(v2048)
  t517 = extract<31:24>(v2048)
  t518 = extract<23:16>(v2048)
  t519 = extract<15:8>(v2048)
  t520 = extract<63:56>(v2049)
  t521 = extract<55:48>(v2049)
  t522 = extract<47:40>(v2049)
  t523 = extract<39:32>(v2049)
  t524 = extract<31:24>(v2049)
  t525 = extract<23:16>(v2049)
  t526 = extract<15:8>(v2049)
  t527 = extract<63:56>(v2055)
  t528 = extract<55:48>(v2055)
  t529 = extract<47:40>(v2055)
  t530 = extract<39:32>(v2055)
  t531 = extract<31:24>(v2055)
  t532 = extract<23:16>(v2055)
  t533 = extract<15:8>(v2055)
  t534 = extract<63:56>(v2054)
  t535 = extract<55:48>(v2054)
  t536 = extract<47:40>(v2054)
  t537 = extract<39:32>(v2054)
  t538 = extract<31:24>(v2054)
  t539 = extract<23:16>(v2054)
  t540 = extract<15:8>(v2054)
  t541 = extract<63:56>(v2051)
  t542 = extract<55:48>(v2051)
  t543 = extract<47:40>(v2051)
  t544 = extract<39:32>(v2051)
  t545 = extract<31:24>(v2051)
  t546 = extract<23:16>(v2051)
  t547 = extract<15:8>(v2051)
  t548 = extract<63:56>(v2247)
  t549 = extract<55:48>(v2247)
  t550 = extract<47:40>(v2247)
  t551 = extract<39:32>(v2247)
  t552 = extract<31:24>(v2247)
  t553 = extract<23:16>(v2247)
  t554 = extract<15:8>(v2247)
  t555 = extract<63:56>(v2058)
  t556 = extract<55:48>(v2058)
  t557 = extract<47:40>(v2058)
  t558 = extract<39:32>(v2058)
  t559 = extract<31:24>(v2058)
  t560 = extract<23:16>(v2058)
  t561 = extract<15:8>(v2058)
  t562 = extract<63:56>(v2053)
  t563 = extract<55:48>(v2053)
  t564 = extract<47:40>(v2053)
  t565 = extract<39:32>(v2053)
  t566 = extract<31:24>(v2053)
  t567 = extract<23:16>(v2053)
  t568 = extract<15:8>(v2053)
  t569 = extract<63:56>(v2057)
  t570 = extract<55:48>(v2057)
  t571 = extract<47:40>(v2057)
  t572 = extract<39:32>(v2057)
  t573 = extract<31:24>(v2057)
  t574 = extract<23:16>(v2057)
  t575 = extract<15:8>(v2057)
  t576 = extract<63:56>(v3292)
  t577 = extract<55:48>(v3292)
  t578 = extract<47:40>(v3292)
  t579 = extract<39:32>(v3292)
  t580 = extract<31:24>(v3292)
  t581 = extract<23:16>(v3292)
  t582 = extract<15:8>(v3292)
  t583 = extract<63:56>(v3169)
  t584 = extract<55:48>(v3169)
  t585 = extract<47:40>(v3169)
  t586 = extract<39:32>(v3169)
  t587 = extract<31:24>(v3169)
  t588 = extract<23:16>(v3169)
  t589 = extract<15:8>(v3169)
  t590 = (v3699 - v3706)
  t591 = (extract<31:0>(v3723) & extract<31:0>(v3648))
  t592 = (extract<31:0>(v4055) & 0x1)
  t593 = extract<63:56>(v4096)
  t594 = extract<55:48>(v4096)
  t595 = extract<47:40>(v4096)
  t596 = extract<39:32>(v4096)
  t597 = extract<31:24>(v4095)
  t598 = extract<23:16>(v4095)
  t599 = extract<15:8>(v4095)
  t600 = extract<63:56>(v4438)
  t601 = extract<55:48>(v4438)
  t602 = extract<47:40>(v4438)
  t603 = extract<39:32>(v4438)
  t604 = extract<31:24>(v4438)
  t605 = extract<23:16>(v4438)
  t606 = extract<15:8>(v4438)
  t607 = extract<63:56>(v4451)
  t608 = extract<55:48>(v4451)
  t609 = extract<47:40>(v4451)
  t610 = extract<39:32>(v4451)
  t611 = extract<31:24>(v4451)
  t612 = extract<23:16>(v4451)
  t613 = extract<15:8>(v4451)
  t614 = extract<63:56>(v4464)
  t615 = extract<55:48>(v4464)
  t616 = extract<47:40>(v4464)
  t617 = extract<39:32>(v4464)
  t618 = extract<31:24>(v4464)
  t619 = extract<23:16>(v4464)
  t620 = extract<15:8>(v4464)
  t621 = extract<63:56>(v4477)
  t622 = extract<55:48>(v4477)
  t623 = extract<47:40>(v4477)
  t624 = extract<39:32>(v4477)
  t625 = extract<31:24>(v4477)
  t626 = extract<23:16>(v4477)
  t627 = extract<15:8>(v4477)
  t628 = extract<63:56>(v4490)
  t629 = extract<55:48>(v4490)
  t630 = extract<47:40>(v4490)
  t631 = extract<39:32>(v4490)
  t632 = extract<31:24>(v4490)
  t633 = extract<23:16>(v4490)
  t634 = extract<15:8>(v4490)
  t635 = extract<63:56>(v4503)
  t636 = extract<55:48>(v4503)
  t637 = extract<47:40>(v4503)
  t638 = extract<39:32>(v4503)
  t639 = extract<31:24>(v4503)
  t640 = extract<23:16>(v4503)
  t641 = extract<15:8>(v4503)
  t642 = extract<63:56>(v4529)
  t643 = extract<55:48>(v4529)
  t644 = extract<47:40>(v4529)
  t645 = extract<39:32>(v4529)
  t646 = extract<31:24>(v4529)
  t647 = extract<23:16>(v4529)
  t648 = extract<15:8>(v4529)
  t649 = extract<63:56>(v4542)
  t650 = extract<55:48>(v4542)
  t651 = extract<47:40>(v4542)
  t652 = extract<39:32>(v4542)
  t653 = extract<31:24>(v4542)
  t654 = extract<23:16>(v4542)
  t655 = extract<15:8>(v4542)
  t656 = extract<63:56>(v4555)
  t657 = extract<55:48>(v4555)
  t658 = extract<47:40>(v4555)
  t659 = extract<39:32>(v4555)
  t660 = extract<31:24>(v4555)
  t661 = extract<23:16>(v4555)
  t662 = extract<15:8>(v4555)
  t663 = extract<63:56>(v4414)
  t664 = extract<55:48>(v4414)
  t665 = extract<47:40>(v4414)
  t666 = extract<39:32>(v4414)
  t667 = extract<31:24>(v4414)
  t668 = extract<23:16>(v4414)
  t669 = extract<15:8>(v4414)
  t670 = extract<63:56>(v5362)
  t671 = extract<55:48>(v5362)
  t672 = extract<47:40>(v5362)
  t673 = extract<39:32>(v5362)
  t674 = extract<31:24>(v5362)
  t675 = extract<23:16>(v5362)
  t676 = extract<15:8>(v5362)
  t677 = extract<63:56>(v5370)
  t678 = extract<55:48>(v5370)
  t679 = extract<47:40>(v5370)
  t680 = extract<39:32>(v5370)
  t681 = extract<31:24>(v5370)
  t682 = extract<23:16>(v5370)
  t683 = extract<15:8>(v5370)
  t684 = extract<63:56>(v5457)
  t685 = extract<55:48>(v5457)
  t686 = extract<47:40>(v5457)
  t687 = extract<39:32>(v5457)
  t688 = extract<31:24>(v5457)
  t689 = extract<23:16>(v5457)
  t690 = extract<15:8>(v5457)
  t691 = extract<63:56>(v5552)
  t692 = extract<55:48>(v5552)
  t693 = extract<47:40>(v5552)
  t694 = extract<39:32>(v5552)
  t695 = extract<31:24>(v5552)
  t696 = extract<23:16>(v5552)
  t697 = extract<15:8>(v5552)
  t698 = extract<63:56>(v5667)
  t699 = extract<55:48>(v5667)
  t700 = extract<47:40>(v5667)
  t701 = extract<39:32>(v5667)
  t702 = extract<31:24>(v5667)
  t703 = extract<23:16>(v5667)
  t704 = extract<15:8>(v5667)
  t705 = extract<63:56>(v5825)
  t706 = extract<55:48>(v5825)
  t707 = extract<47:40>(v5825)
  t708 = extract<39:32>(v5825)
  t709 = extract<31:24>(v5825)
  t710 = extract<23:16>(v5825)
  t711 = extract<15:8>(v5825)
  t712 = extract<63:56>(v5867)
  t713 = extract<55:48>(v5867)
  t714 = extract<47:40>(v5867)
  t715 = extract<39:32>(v5867)
  t716 = extract<31:24>(v5867)
  t717 = extract<23:16>(v5867)
  t718 = extract<15:8>(v5867)
  t719 = extract<63:56>(v5996)
  t720 = extract<55:48>(v5996)
  t721 = extract<47:40>(v5996)
  t722 = extract<39:32>(v5996)
  t723 = extract<31:24>(v5996)
  t724 = extract<23:16>(v5996)
  t725 = extract<15:8>(v5996)
  t726 = extract<63:56>(v6073)
  t727 = extract<55:48>(v6073)
  t728 = extract<47:40>(v6073)
  t729 = extract<39:32>(v6073)
  t730 = extract<31:24>(v6073)
  t731 = extract<23:16>(v6073)
  t732 = extract<15:8>(v6073)
  t733 = extract<63:56>(v6108)
  t734 = extract<55:48>(v6108)
  t735 = extract<47:40>(v6108)
  t736 = extract<39:32>(v6108)
  t737 = extract<31:24>(v6108)
  t738 = extract<23:16>(v6108)
  t739 = extract<15:8>(v6108)
  t740 = extract<63:56>(v6192)
  t741 = extract<55:48>(v6192)
  t742 = extract<47:40>(v6192)
  t743 = extract<39:32>(v6192)
  t744 = extract<31:24>(v6192)
  t745 = extract<23:16>(v6192)
  t746 = extract<15:8>(v6192)
  t747 = extract<63:56>(v6328)
  t748 = extract<55:48>(v6328)
  t749 = extract<47:40>(v6328)
  t750 = extract<39:32>(v6328)
  t751 = extract<31:24>(v6328)
  t752 = extract<23:16>(v6328)
  t753 = extract<15:8>(v6328)
  t754 = extract<63:56>(v6353)
  t755 = extract<55:48>(v6353)
  t756 = extract<47:40>(v6353)
  t757 = extract<39:32>(v6353)
  t758 = extract<31:24>(v6353)
  t759 = extract<23:16>(v6353)
  t760 = extract<15:8>(v6353)
  t761 = extract<63:56>(v6468)
  t762 = extract<55:48>(v6468)
  t763 = extract<47:40>(v6468)
  t764 = extract<39:32>(v6468)
  t765 = extract<31:24>(v6468)
  t766 = extract<23:16>(v6468)
  t767 = extract<15:8>(v6468)
  t768 = extract<63:56>(v6644)
  t769 = extract<55:48>(v6644)
  t770 = extract<47:40>(v6644)
  t771 = extract<39:32>(v6644)
  t772 = extract<31:24>(v6644)
  t773 = extract<23:16>(v6644)
  t774 = extract<15:8>(v6644)
  t775 = extract<63:56>(v6884)
  t776 = extract<55:48>(v6884)
  t777 = extract<47:40>(v6884)
  t778 = extract<39:32>(v6884)
  t779 = extract<31:24>(v6884)
  t780 = extract<23:16>(v6884)
  t781 = extract<15:8>(v6884)
  t782 = (v7100 - v7107)
  t783 = (extract<31:0>(v7126) & extract<31:0>(v7047))
  t784 = extract<63:56>(v7173)
  t785 = extract<55:48>(v7173)
  t786 = extract<47:40>(v7173)
  t787 = extract<39:32>(v7173)
  t788 = extract<31:24>(v7172)
  t789 = extract<23:16>(v7172)
  t790 = extract<15:8>(v7172)
  t791 = extract<63:56>(v7569)
  t792 = extract<55:48>(v7569)
  t793 = extract<47:40>(v7569)
  t794 = extract<39:32>(v7569)
  t795 = extract<31:24>(v7569)
  t796 = extract<23:16>(v7569)
  t797 = extract<15:8>(v7569)
  t798 = extract<63:56>(v7904)
  t799 = extract<55:48>(v7904)
  t800 = extract<47:40>(v7904)
  t801 = extract<39:32>(v7904)
  t802 = extract<31:24>(v7904)
  t803 = extract<23:16>(v7904)
  t804 = extract<15:8>(v7904)
  t805 = extract<63:56>(v7925)
  t806 = extract<55:48>(v7925)
  t807 = extract<47:40>(v7925)
  t808 = extract<39:32>(v7925)
  t809 = extract<31:24>(v7925)
  t810 = extract<23:16>(v7925)
  t811 = extract<15:8>(v7925)
  t812 = extract<63:56>(v7946)
  t813 = extract<55:48>(v7946)
  t814 = extract<47:40>(v7946)
  t815 = extract<39:32>(v7946)
  t816 = extract<31:24>(v7946)
  t817 = extract<23:16>(v7946)
  t818 = extract<15:8>(v7946)
  t819 = extract<63:56>(v7959)
  t820 = extract<55:48>(v7959)
  t821 = extract<47:40>(v7959)
  t822 = extract<39:32>(v7959)
  t823 = extract<31:24>(v7959)
  t824 = extract<23:16>(v7959)
  t825 = extract<15:8>(v7959)
  t826 = extract<63:56>(v7972)
  t827 = extract<55:48>(v7972)
  t828 = extract<47:40>(v7972)
  t829 = extract<39:32>(v7972)
  t830 = extract<31:24>(v7972)
  t831 = extract<23:16>(v7972)
  t832 = extract<15:8>(v7972)
  t833 = extract<63:56>(v7985)
  t834 = extract<55:48>(v7985)
  t835 = extract<47:40>(v7985)
  t836 = extract<39:32>(v7985)
  t837 = extract<31:24>(v7985)
  t838 = extract<23:16>(v7985)
  t839 = extract<15:8>(v7985)
  t840 = extract<63:56>(v7998)
  t841 = extract<55:48>(v7998)
  t842 = extract<47:40>(v7998)
  t843 = extract<39:32>(v7998)
  t844 = extract<31:24>(v7998)
  t845 = extract<23:16>(v7998)
  t846 = extract<15:8>(v7998)
  t847 = extract<63:56>(v8011)
  t848 = extract<55:48>(v8011)
  t849 = extract<47:40>(v8011)
  t850 = extract<39:32>(v8011)
  t851 = extract<31:24>(v8011)
  t852 = extract<23:16>(v8011)
  t853 = extract<15:8>(v8011)
  t854 = extract<63:56>(v8024)
  t855 = extract<55:48>(v8024)
  t856 = extract<47:40>(v8024)
  t857 = extract<39:32>(v8024)
  t858 = extract<31:24>(v8024)
  t859 = extract<23:16>(v8024)
  t860 = extract<15:8>(v8024)
  t861 = extract<63:56>(v8037)
  t862 = extract<55:48>(v8037)
  t863 = extract<47:40>(v8037)
  t864 = extract<39:32>(v8037)
  t865 = extract<31:24>(v8037)
  t866 = extract<23:16>(v8037)
  t867 = extract<15:8>(v8037)
  t868 = extract<63:56>(v8063)
  t869 = extract<55:48>(v8063)
  t870 = extract<47:40>(v8063)
  t871 = extract<39:32>(v8063)
  t872 = extract<31:24>(v8063)
  t873 = extract<23:16>(v8063)
  t874 = extract<15:8>(v8063)
  t875 = extract<63:56>(v8076)
  t876 = extract<55:48>(v8076)
  t877 = extract<47:40>(v8076)
  t878 = extract<39:32>(v8076)
  t879 = extract<31:24>(v8076)
  t880 = extract<23:16>(v8076)
  t881 = extract<15:8>(v8076)
  t882 = extract<31:0>((0x8 + v6671))
  t883 = (v8157 & 0x7fffff)
  t884 = extract<63:56>(v6671)
  t885 = extract<55:48>(v6671)
  t886 = extract<47:40>(v6671)
  t887 = extract<39:32>(v6671)
  t888 = extract<31:24>(v6671)
  t889 = extract<23:16>(v6671)
  t890 = extract<15:8>(v6671)
  t891 = (v8162 - 0x8)
  t892 = (extract<31:0>(v8183) + extract<31:0>(v8205))
  t893 = (v8207 & 0x7fffff)
  t894 = (extract<31:0>(v8253) & extract<31:0>(v8205))
  t895 = (v8255 + extract<31:0>(v8232))
  t896 = extract<63:56>(v9242)
  t897 = extract<55:48>(v9242)
  t898 = extract<47:40>(v9242)
  t899 = extract<39:32>(v9242)
  t900 = extract<31:24>(v9242)
  t901 = extract<23:16>(v9242)
  t902 = extract<15:8>(v9242)
  t903 = extract<63:56>(v9723)
  t904 = extract<55:48>(v9723)
  t905 = extract<47:40>(v9723)
  t906 = extract<39:32>(v9723)
  t907 = extract<31:24>(v9723)
  t908 = extract<23:16>(v9723)
  t909 = extract<15:8>(v9723)
  t910 = extract<63:56>(v9761)
  t911 = extract<55:48>(v9761)
  t912 = extract<47:40>(v9761)
  t913 = extract<39:32>(v9761)
  t914 = extract<31:24>(v9761)
  t915 = extract<23:16>(v9761)
  t916 = extract<15:8>(v9761)
  t917 = extract<63:56>(v9799)
  t918 = extract<55:48>(v9799)
  t919 = extract<47:40>(v9799)
  t920 = extract<39:32>(v9799)
  t921 = extract<31:24>(v9799)
  t922 = extract<23:16>(v9799)
  t923 = extract<15:8>(v9799)
  t924 = extract<63:56>(v9837)
  t925 = extract<55:48>(v9837)
  t926 = extract<47:40>(v9837)
  t927 = extract<39:32>(v9837)
  t928 = extract<31:24>(v9837)
  t929 = extract<23:16>(v9837)
  t930 = extract<15:8>(v9837)
  t931 = (extract<31:0>(v10759) & 0x1)
  t932 = extract<63:56>(v10820)
  t933 = extract<55:48>(v10820)
  t934 = extract<47:40>(v10820)
  t935 = extract<39:32>(v10820)
  t936 = extract<31:24>(v10820)
  t937 = extract<23:16>(v10820)
  t938 = extract<15:8>(v10820)
  t939 = extract<63:56>(v11385)
  t940 = extract<55:48>(v11385)
  t941 = extract<47:40>(v11385)
  t942 = extract<39:32>(v11385)
  t943 = extract<31:24>(v11385)
  t944 = extract<23:16>(v11385)
  t945 = extract<15:8>(v11385)
  t946 = extract<63:56>(v11509)
  t947 = extract<55:48>(v11509)
  t948 = extract<47:40>(v11509)
  t949 = extract<39:32>(v11509)
  t950 = extract<31:24>(v11509)
  t951 = extract<23:16>(v11509)
  t952 = extract<15:8>(v11509)
  t953 = extract<63:56>(v10870)
  t954 = extract<55:48>(v10870)
  t955 = extract<47:40>(v10870)
  t956 = extract<39:32>(v10870)
  t957 = extract<31:24>(v10801)
  t958 = extract<23:16>(v10801)
  t959 = extract<15:8>(v10801)
  t960 = extract<63:56>(v11692)
  t961 = extract<55:48>(v11692)
  t962 = extract<47:40>(v11692)
  t963 = extract<39:32>(v11692)
  t964 = extract<31:24>(v11692)
  t965 = extract<23:16>(v11692)
  t966 = extract<15:8>(v11692)
  t967 = (0x7e & v7172)
  t968 = (v11734 | v10801)
  t969 = extract<63:56>(v11891)
  t970 = extract<55:48>(v11891)
  t971 = extract<47:40>(v11891)
  t972 = extract<39:32>(v11891)
  t973 = extract<31:24>(v11891)
  t974 = extract<23:16>(v11891)
  t975 = extract<15:8>(v11891)
  t976 = extract<63:56>(v12023)
  t977 = extract<55:48>(v12023)
  t978 = extract<47:40>(v12023)
  t979 = extract<39:32>(v12023)
  t980 = extract<31:24>(v12023)
  t981 = extract<23:16>(v12023)
  t982 = extract<15:8>(v12023)
  t983 = extract<63:56>(v12116)
  t984 = extract<55:48>(v12116)
  t985 = extract<47:40>(v12116)
  t986 = extract<39:32>(v12116)
  t987 = extract<31:24>(v12116)
  t988 = extract<23:16>(v12116)
  t989 = extract<15:8>(v12116)
  t990 = extract<63:56>(v13033)
  t991 = extract<55:48>(v13033)
  t992 = extract<47:40>(v13033)
  t993 = extract<39:32>(v13033)
  t994 = extract<31:24>(v13033)
  t995 = extract<23:16>(v13033)
  t996 = extract<15:8>(v13033)
  t997 = extract<63:56>(v13070)
  t998 = extract<55:48>(v13070)
  t999 = extract<47:40>(v13070)
  t1000 = extract<39:32>(v13070)
  t1001 = extract<31:24>(v13070)
  t1002 = extract<23:16>(v13070)
  t1003 = extract<15:8>(v13070)
  t1004 = extract<63:56>(v13172)
  t1005 = extract<55:48>(v13172)
  t1006 = extract<47:40>(v13172)
  t1007 = extract<39:32>(v13172)
  t1008 = extract<31:24>(v13172)
  t1009 = extract<23:16>(v13172)
  t1010 = extract<15:8>(v13172)
  t1011 = extract<63:56>(v13185)
  t1012 = extract<55:48>(v13185)
  t1013 = extract<47:40>(v13185)
  t1014 = extract<39:32>(v13185)
  t1015 = extract<31:24>(v13185)
  t1016 = extract<23:16>(v13185)
  t1017 = extract<15:8>(v13185)
  t1018 = extract<63:56>(v13198)
  t1019 = extract<55:48>(v13198)
  t1020 = extract<47:40>(v13198)
  t1021 = extract<39:32>(v13198)
  t1022 = extract<31:24>(v13198)
  t1023 = extract<23:16>(v13198)
  t1024 = extract<15:8>(v13198)
  t1025 = extract<63:56>(v13219)
  t1026 = extract<55:48>(v13219)
  t1027 = extract<47:40>(v13219)
  t1028 = extract<39:32>(v13219)
  t1029 = extract<31:24>(v13219)
  t1030 = extract<23:16>(v13219)
  t1031 = extract<15:8>(v13219)
  t1032 = (0x10d59c61 & extract<31:0>(v13246))
  t1033 = (v13061 - v13054)
  t1034 = ((0x86ace30 + extract<31:0>(v13070)) + zext<?>(v13301))
  t1035 = extract<63:56>(v13316)
  t1036 = extract<55:48>(v13316)
  t1037 = extract<47:40>(v13316)
  t1038 = extract<39:32>(v13316)
  t1039 = extract<31:24>(v13316)
  t1040 = extract<23:16>(v13316)
  t1041 = extract<15:8>(v13316)
  t1042 = (v13061 - v13339)
  t1043 = (v13307 - (v13291 + zext<?>(v13348)))
  t1044 = extract<63:56>(v13440)
  t1045 = extract<55:48>(v13440)
  t1046 = extract<47:40>(v13440)
  t1047 = extract<39:32>(v13440)
  t1048 = extract<31:24>(v13440)
  t1049 = extract<23:16>(v13440)
  t1050 = extract<15:8>(v13440)
  t1051 = extract<63:56>(v13459)
  t1052 = extract<55:48>(v13459)
  t1053 = extract<47:40>(v13459)
  t1054 = extract<39:32>(v13459)
  t1055 = extract<31:24>(v13459)
  t1056 = extract<23:16>(v13459)
  t1057 = extract<15:8>(v13459)
  t1058 = extract<63:56>(v13582)
  t1059 = extract<55:48>(v13582)
  t1060 = extract<47:40>(v13582)
  t1061 = extract<39:32>(v13582)
  t1062 = extract<31:24>(v13582)
  t1063 = extract<23:16>(v13582)
  t1064 = extract<15:8>(v13582)
  t1065 = extract<7:0>(v13849)
  t1066 = (0x2 * extract<7:0>(v13849))
  t1067 = (0x3 * extract<7:0>(v13849))
  t1068 = (0x4 * extract<7:0>(v13849))
  t1069 = (0x5 * extract<7:0>(v13849))
  t1070 = (0x6 * extract<7:0>(v13849))
  t1071 = (0x7 * extract<7:0>(v13849))
  t1072 = (0x8 * extract<7:0>(v13849))
  t1073 = (0x9 * extract<7:0>(v13849))
  t1074 = (0xa * extract<7:0>(v13849))
  t1075 = (0xb * extract<7:0>(v13849))
  t1076 = (0xc * extract<7:0>(v13849))
  t1077 = (0xd * extract<7:0>(v13849))
  t1078 = (0xe * extract<7:0>(v13849))
  t1079 = (0xf * extract<7:0>(v13849))
  t1080 = (0x10 * extract<7:0>(v13849))
  t1081 = (0x11 * extract<7:0>(v13849))
  t1082 = (0x12 * extract<7:0>(v13849))
  t1083 = (0x13 * extract<7:0>(v13849))
  t1084 = (0x14 * extract<7:0>(v13849))
  t1085 = (0x15 * extract<7:0>(v13849))
  t1086 = (0x16 * extract<7:0>(v13849))
  t1087 = (0x17 * extract<7:0>(v13849))
  t1088 = (0x18 * extract<7:0>(v13849))
  t1089 = (0x19 * extract<7:0>(v13849))
  t1090 = (0x1a * extract<7:0>(v13849))
  t1091 = (0x1b * extract<7:0>(v13849))
  t1092 = (0x1c * extract<7:0>(v13849))
  t1093 = (0x1d * extract<7:0>(v13849))
  t1094 = (0x1e * extract<7:0>(v13849))
  t1095 = (0x1f * extract<7:0>(v13849))
  t1096 = (0x20 * extract<7:0>(v13849))
  t1097 = (0x21 * extract<7:0>(v13849))
  t1098 = (0x22 * extract<7:0>(v13849))
  t1099 = (0x23 * extract<7:0>(v13849))
  t1100 = (0x24 * extract<7:0>(v13849))
  t1101 = (0x25 * extract<7:0>(v13849))
  t1102 = (0x26 * extract<7:0>(v13849))
  t1103 = (0x27 * extract<7:0>(v13849))
  t1104 = (0x28 * extract<7:0>(v13849))
  t1105 = (0x29 * extract<7:0>(v13849))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180096ee1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18143231f: mov rbp, rsp
    rbp = v2783;

    // 0x181432329: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181432331: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x181432376: mov rsi, rcx
    rsi = v2805;

    // 0x181432457: mov rdx, rdi
    rdx = v2807;

    // 0x18143247e: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x18143248d: mov rbx, r8
    rbx = v3169;

    // 0x181432490: xor rbx, r11
    rbx = t1;

    // 0x181432493: imul rbx, r11
    rbx = t2;

    // 0x181432497: mov rcx, rbx
    rcx = v3182;

    // 0x18143249a: shr rcx, 0x3c
    rcx = t3;

    // 0x18143249e: mov rsi, rbx
    rsi = v3182;

    // 0x1814324a1: shr rsi, 0x20
    rsi = t4;

    // 0x1814324a5: shr rsi, cl
    rsi = t5;

    // 0x1814324b5: xor rsi, rbx
    rsi = t6;

    // 0x1814324b8: imul rsi, r11
    rsi = t7;

    // 0x1814324c6: mov r11, r8
    r11 = v3169;

    // 0x1814324c9: xor r11, rdi
    r11 = t8;

    // 0x1814324cc: imul r11, rdi
    r11 = t9;

    // 0x1814324d0: mov rcx, r11
    rcx = v3243;

    // 0x1814324d3: shr rcx, 0x3c
    rcx = t10;

    // 0x1814324d7: mov rbx, r11
    rbx = v3243;

    // 0x1814324da: shr rbx, 0x20
    rbx = t11;

    // 0x1814324de: shr rbx, cl
    rbx = t12;

    // 0x1814324e1: xor rbx, r11
    rbx = t13;

    // 0x1814324e4: imul rbx, rdi
    rbx = t14;

    // 0x1814324e8: xor rbx, rsi
    rbx = t15;

    // 0x1814324f5: add rax, rbx
    rax = t16;

    // 0x181432506: mov r14, r8
    r14 = v3169;

    // 0x181432509: xor r14, rbx
    r14 = t17;

    // 0x18143250c: imul r14, rbx
    r14 = t18;

    // 0x181432510: mov rcx, r14
    rcx = v3322;

    // 0x181432513: shr rcx, 0x3c
    rcx = t19;

    // 0x181432517: mov r11, r14
    r11 = v3322;

    // 0x18143251a: shr r11, 0x20
    r11 = t20;

    // 0x18143251e: shr r11, cl
    r11 = t21;

    // 0x181432521: xor r11, r14
    r11 = t22;

    // 0x181432524: imul r11, rbx
    r11 = t23;

    // 0x181432528: xor r11, rsi
    r11 = t24;

    // 0x181432535: mov r14, r8
    r14 = v3169;

    // 0x18143253c: xor r14, rbx
    r14 = t25;

    // 0x18143253f: imul r14, rbx
    r14 = t26;

    // 0x181432543: mov rcx, r14
    rcx = v3391;

    // 0x181432546: shr rcx, 0x3c
    rcx = t27;

    // 0x18143254a: mov r15, r14
    r15 = v3391;

    // 0x18143254d: shr r15, 0x20
    r15 = t28;

    // 0x181432551: shr r15, cl
    r15 = t29;

    // 0x18143255e: xor rcx, r11
    rcx = t30;

    // 0x181432561: xor r15, r14
    r15 = t31;

    // 0x181432564: imul r15, rbx
    r15 = t32;

    // 0x181432568: xor r15, rsi
    r15 = t33;

    // 0x181432575: xor r11, r15
    r11 = t34;

    // 0x18143257b: mov rdi, rdx
    rdi = v3121;

    // 0x181432599: imul rbx, rdx
    rbx = v3487;

    // 0x1814325a4: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x1814325c2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2979;

    // 0x1814325ce: mov r10, qword ptr [rbp - 0x20]
    r10 = v3017;

    // 0x1814325da: mov r10, qword ptr [rbp - 8]
    r10 = v3055;

    // 0x1814325e6: mov r10, qword ptr [rbp - 0x18]
    r10 = v3133;

    // 0x1814325fc: or r11, rcx
    r11 = t35;

    // 0x1814325ff: sete bl
    rbx = t36;

    // 0x18143260c: xor r8, r11
    r8 = t37;

    // 0x18143260f: imul r8, r11
    r8 = t38;

    // 0x181432613: mov rcx, r8
    rcx = v3659;

    // 0x181432616: shr rcx, 0x3c
    rcx = t39;

    // 0x18143261a: mov r15, r8
    r15 = v3659;

    // 0x18143261d: shr r15, 0x20
    r15 = t40;

    // 0x181432621: shr r15, cl
    r15 = t41;

    // 0x181432624: xor r15, r8
    r15 = t42;

    // 0x181432627: imul r15, r11
    r15 = t43;

    // 0x18143262b: xor r15, rsi
    r15 = t44;

    // 0x18143263d: sete sil
    rsi = t45;

    // 0x181432641: and esi, ebx
    rsi = t46;

    // 0x181432643: imul rsi, qword ptr [rbp - 0x48]
    rsi = t47;

    // 0x181432655: mov r9, rdi
    r9 = v3458;

    // 0x181432663: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x181432674: mov r14, rdi
    r14 = v3764;

    // 0x181432677: xor r14, rbx
    r14 = t48;

    // 0x18143267a: imul r14, rbx
    r14 = t49;

    // 0x18143267e: mov rcx, r14
    rcx = v3777;

    // 0x181432681: shr rcx, 0x3c
    rcx = t50;

    // 0x181432685: mov r11, r14
    r11 = v3777;

    // 0x181432688: shr r11, 0x20
    r11 = t51;

    // 0x18143268c: shr r11, cl
    r11 = t52;

    // 0x181432699: mov r10, rax
    r10 = v3504;

    // 0x18143269c: mov r12, rdi
    r12 = v3764;

    // 0x18143269f: xor r12, r15
    r12 = t53;

    // 0x1814326a2: imul r12, r15
    r12 = t54;

    // 0x1814326a6: mov rcx, r12
    rcx = v3819;

    // 0x1814326a9: shr rcx, 0x3c
    rcx = t55;

    // 0x1814326ad: mov r13, r12
    r13 = v3819;

    // 0x1814326b0: shr r13, 0x20
    r13 = t56;

    // 0x1814326b4: shr r13, cl
    r13 = t57;

    // 0x1814326b7: xor r11, r14
    r11 = t58;

    // 0x1814326ba: imul r11, rbx
    r11 = t59;

    // 0x1814326be: xor r13, r12
    r13 = t60;

    // 0x1814326c1: imul r13, r15
    r13 = t61;

    // 0x1814326c5: xor r13, r11
    r13 = t62;

    // 0x1814326d2: xor rbx, r13
    rbx = t63;

    // 0x1814326df: mov r15, rdi
    r15 = v3764;

    // 0x1814326e2: xor r15, r14
    r15 = t64;

    // 0x1814326e5: imul r15, r14
    r15 = t65;

    // 0x1814326e9: mov rcx, r15
    rcx = v3897;

    // 0x1814326ec: shr rcx, 0x3c
    rcx = t66;

    // 0x1814326f0: mov r12, r15
    r12 = v3897;

    // 0x1814326f3: shr r12, 0x20
    r12 = t67;

    // 0x1814326f7: shr r12, cl
    r12 = t68;

    // 0x1814326fa: xor r12, r15
    r12 = t69;

    // 0x1814326fd: imul r12, r14
    r12 = t70;

    // 0x181432701: xor r12, r11
    r12 = t71;

    // 0x18143270e: xor r14, r12
    r14 = t72;

    // 0x18143271b: mov r12, rdi
    r12 = v3764;

    // 0x18143271e: xor r12, r15
    r12 = t73;

    // 0x181432721: imul r12, r15
    r12 = t74;

    // 0x181432725: mov rcx, r12
    rcx = v3964;

    // 0x181432728: shr rcx, 0x3c
    rcx = t75;

    // 0x18143272c: mov r13, r12
    r13 = v3964;

    // 0x18143272f: shr r13, 0x20
    r13 = t76;

    // 0x181432733: shr r13, cl
    r13 = t77;

    // 0x181432736: or r14, rbx
    r14 = t78;

    // 0x181432739: xor r13, r12
    r13 = t79;

    // 0x18143273c: imul r13, r15
    r13 = t80;

    // 0x181432740: xor r13, r11
    r13 = t81;

    // 0x18143274d: xor rcx, r13
    rcx = t82;

    // 0x18143275a: sub rbx, rsi
    rbx = t83;

    // 0x18143275d: imul rbx, rdx
    rbx = v4029;

    // 0x181432763: or rcx, r14
    rcx = t84;

    // 0x181432766: sete dl
    rdx = t85;

    // 0x181432773: xor rdi, r14
    rdi = t86;

    // 0x181432776: imul rdi, r14
    rdi = t87;

    // 0x18143277a: mov rcx, rdi
    rcx = v4066;

    // 0x18143277d: shr rcx, 0x3c
    rcx = t88;

    // 0x181432781: mov r15, rdi
    r15 = v4066;

    // 0x181432784: shr r15, 0x20
    r15 = t89;

    // 0x181432788: shr r15, cl
    r15 = t90;

    // 0x18143278b: and edx, dword ptr [rbp - 0x30]
    rdx = t91;

    // 0x181432792: xor r15, rdi
    r15 = t92;

    // 0x181432795: imul r15, r14
    r15 = t93;

    // 0x181432799: xor r15, r11
    r15 = t94;

    // 0x18143279c: add rbx, rsi
    rbx = t95;

    // 0x18143279f: sub r15, rbx
    r15 = t96;

    // 0x1814327ac: add r8, r15
    r8 = t97;

    // 0x1814327af: imul r8, rdx
    r8 = t98;

    // 0x1814327c7: mov rax, qword ptr [r10 + 0x170]
    rax = v2411;

    // 0x1814327d8: mov r11, rax
    r11 = v4181;

    // 0x1814327db: mov rdx, rax
    rdx = v4181;

    // 0x1814327de: xor r11, rdi
    r11 = v4183;

    // 0x1814327e5: mov rcx, r11
    rcx = v4196;

    // 0x1814327ec: mov rax, r11
    rax = v4196;

    // 0x1814327f6: add r8, rbx
    r8 = t99;

    // 0x18143280a: mov rbx, rdx
    rbx = v4187;

    // 0x18143280d: xor rbx, r11
    rbx = v4244;

    // 0x181432814: mov rcx, rbx
    rcx = v4255;

    // 0x18143281b: mov rdi, rbx
    rdi = v4255;

    // 0x181432839: mov rbx, rdx
    rbx = v4187;

    // 0x18143283c: mov r12, rdx
    r12 = v4187;

    // 0x18143283f: xor rbx, r11
    rbx = v4302;

    // 0x181432846: mov rcx, rbx
    rcx = v4315;

    // 0x18143284d: mov r15, rbx
    r15 = v4315;

    // 0x18143287b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3460;

    // 0x181432890: sub rsi, r8
    rsi = t100;

    // 0x181432893: imul rsi, rdx
    rsi = v4402;

    // 0x181432897: mov rdi, rsi
    rdi = v4410;

    // 0x18143289d: mov rdx, r10
    rdx = v3808;

    // 0x1814328a0: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x1814328a7: mov rcx, qword ptr [r10 + 0x38]
    rcx = v2050;

    // 0x1814328b2: mov rcx, qword ptr [r10 + 0x78]
    rcx = v2048;

    // 0x1814328bd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x1814328cb: mov rcx, qword ptr [r10 + 0xa0]
    rcx = v2055;

    // 0x1814328d9: mov rcx, qword ptr [r10 + 0xc8]
    rcx = v2051;

    // 0x1814328e7: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2247;

    // 0x181432903: mov r10, qword ptr [r10 + 0x120]
    r10 = v2058;

    // 0x181432911: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x18143291f: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18143292a: mov rcx, qword ptr [rdx + 0x198]
    rcx = v2729;

    // 0x18143293f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2892;

    // 0x18143294c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3536;

    // 0x181432955: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3553;

    // 0x181432961: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3570;

    // 0x181432976: mov r10, r12
    r10 = v4306;

    // 0x181432980: xor r12, r15
    r12 = v4632;

    // 0x181432987: mov rcx, r12
    rcx = v4654;

    // 0x18143298e: mov r13, r12
    r13 = v4654;

    // 0x181432998: mov rcx, qword ptr [rbp - 8]
    rcx = v3587;

    // 0x18143299c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3093;

    // 0x1814329a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3604;

    // 0x1814329d5: mov r13, rdx
    r13 = v4746;

    // 0x1814329e9: xor r10, rdx
    r10 = v4766;

    // 0x1814329f0: mov rcx, r10
    rcx = v4775;

    // 0x1814329f7: mov rsi, r10
    rsi = v4775;

    // 0x181432a0f: mov rax, rsi
    rax = v4815;

    // 0x181432a12: sub rax, r8
    rax = t101;

    // 0x181432a15: sub rax, rdi
    rax = t102;

    // 0x181432a18: mov r11, rdi
    r11 = v4414;

    // 0x181432a2c: add rsi, rax
    rsi = t103;

    // 0x181432a39: mov r10, qword ptr [rbp - 0x40]
    r10 = v3169;

    // 0x181432a3d: mov rbx, r10
    rbx = v4876;

    // 0x181432a40: xor rbx, r9
    rbx = t104;

    // 0x181432a43: imul rbx, r9
    rbx = t105;

    // 0x181432a47: mov rcx, rbx
    rcx = v4887;

    // 0x181432a4a: shr rcx, 0x3c
    rcx = t106;

    // 0x181432a4e: mov rax, rbx
    rax = v4887;

    // 0x181432a51: shr rax, 0x20
    rax = t107;

    // 0x181432a55: shr rax, cl
    rax = t108;

    // 0x181432a62: mov r15, r10
    r15 = v4876;

    // 0x181432a65: xor r15, r14
    r15 = t109;

    // 0x181432a68: imul r15, r14
    r15 = t110;

    // 0x181432a6c: mov rcx, r15
    rcx = v4927;

    // 0x181432a6f: shr rcx, 0x3c
    rcx = t111;

    // 0x181432a73: mov r12, r15
    r12 = v4927;

    // 0x181432a76: shr r12, 0x20
    r12 = t112;

    // 0x181432a7a: shr r12, cl
    r12 = t113;

    // 0x181432a7d: xor rax, rbx
    rax = t114;

    // 0x181432a80: imul rax, r9
    rax = t115;

    // 0x181432a84: xor r12, r15
    r12 = t116;

    // 0x181432a87: imul r12, r14
    r12 = t117;

    // 0x181432a8b: xor r12, rax
    r12 = t118;

    // 0x181432a98: xor r9, r12
    r9 = t119;

    // 0x181432aa5: mov r14, r10
    r14 = v4876;

    // 0x181432aa8: xor r14, rbx
    r14 = t120;

    // 0x181432aab: imul r14, rbx
    r14 = t121;

    // 0x181432aaf: mov rcx, r14
    rcx = v5005;

    // 0x181432ab2: shr rcx, 0x3c
    rcx = t122;

    // 0x181432ab6: mov r12, r14
    r12 = v5005;

    // 0x181432ab9: shr r12, 0x20
    r12 = t123;

    // 0x181432abd: shr r12, cl
    r12 = t124;

    // 0x181432ac0: xor r12, r14
    r12 = t125;

    // 0x181432ac3: imul r12, rbx
    r12 = t126;

    // 0x181432ac7: xor r12, rax
    r12 = t127;

    // 0x181432ad4: xor r15, r12
    r15 = t128;

    // 0x181432ae1: mov r14, r10
    r14 = v4876;

    // 0x181432ae4: xor r14, rbx
    r14 = t129;

    // 0x181432ae7: imul r14, rbx
    r14 = t130;

    // 0x181432aeb: mov rcx, r14
    rcx = v5072;

    // 0x181432aee: shr rcx, 0x3c
    rcx = t131;

    // 0x181432af2: mov r12, r14
    r12 = v5072;

    // 0x181432af5: shr r12, 0x20
    r12 = t132;

    // 0x181432af9: shr r12, cl
    r12 = t133;

    // 0x181432afc: or r15, r9
    r15 = t134;

    // 0x181432aff: xor r12, r14
    r12 = t135;

    // 0x181432b02: imul r12, rbx
    r12 = t136;

    // 0x181432b06: xor r12, rax
    r12 = t137;

    // 0x181432b13: xor rcx, r12
    rcx = t138;

    // 0x181432b1a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3458;

    // 0x181432b26: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2851;

    // 0x181432b33: lea r9, [r11 + rsi]
    r9 = v4851;

    // 0x181432b37: add r9, r8
    r9 = t139;

    // 0x181432b44: sub r14, r9
    r14 = t140;

    // 0x181432b55: or rcx, r15
    rcx = t141;

    // 0x181432b58: sete dil
    rdi = t142;

    // 0x181432b66: mov r12, r10
    r12 = v4876;

    // 0x181432b69: xor r12, r15
    r12 = t143;

    // 0x181432b6c: imul r12, r15
    r12 = t144;

    // 0x181432b70: mov rcx, r12
    rcx = v5225;

    // 0x181432b73: shr rcx, 0x3c
    rcx = t145;

    // 0x181432b77: mov r13, r12
    r13 = v5225;

    // 0x181432b7a: shr r13, 0x20
    r13 = t146;

    // 0x181432b7e: shr r13, cl
    r13 = t147;

    // 0x181432b81: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4585;

    // 0x181432b85: mov r11, qword ptr [rbp - 0x60]
    r11 = v3619;

    // 0x181432b97: xor r13, r12
    r13 = t148;

    // 0x181432b9a: imul r13, r15
    r13 = t149;

    // 0x181432b9e: xor r13, rax
    r13 = t150;

    // 0x181432ba1: sub r13, r8
    r13 = t151;

    // 0x181432ba4: sub r13, qword ptr [rbp - 0xa8]
    r13 = t152;

    // 0x181432bab: sub r13, rsi
    r13 = v5298;

    // 0x181432bae: sub r13, r14
    r13 = v5306;

    // 0x181432bbb: add rax, r13
    rax = t153;

    // 0x181432bbe: add r9, qword ptr [rbp - 0x30]
    r9 = t154;

    // 0x181432bc2: add r9, r14
    r9 = v5332;

    // 0x181432bcf: add rcx, r9
    rcx = t155;

    // 0x181432bd6: add rcx, rax
    rcx = v5350;

    // 0x181432bd9: mov r8, rcx
    r8 = v5362;

    // 0x181432be0: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4746;

    // 0x181432be7: mov rax, r11
    rax = v5383;

    // 0x181432bea: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4438;

    // 0x181432c03: add rcx, rdx
    rcx = v5387;

    // 0x181432c06: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3169;

    // 0x181432c0a: sub rsi, rdx
    rsi = t156;

    // 0x181432c1b: add rsi, rdx
    rsi = v5409;

    // 0x181432c1e: mov r9, qword ptr [rbp - 8]
    r9 = v5181;

    // 0x181432c26: add rcx, rsi
    rcx = v5399;

    // 0x181432c29: sub rdx, rsi
    rdx = v5419;

    // 0x181432c30: add rdx, rcx
    rdx = v5437;

    // 0x181432c33: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x181432c3e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4451;

    // 0x181432c45: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4604;

    // 0x181432c49: sub rdx, rsi
    rdx = v5489;

    // 0x181432c57: or rax, rdi
    rax = v5512;

    // 0x181432c62: imul rdx, rax
    rdx = v5493;

    // 0x181432c66: add rdx, rsi
    rdx = v5548;

    // 0x181432c78: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4382;

    // 0x181432c7c: or r14, rsi
    r14 = v5587;

    // 0x181432c89: imul rax, rsi
    rax = v5596;

    // 0x181432c9b: imul rax, rsi
    rax = v5613;

    // 0x181432cb0: imul r10, qword ptr [rbp - 0x98]
    r10 = v5621;

    // 0x181432cc5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4096;

    // 0x181432cc9: imul r8, rcx
    r8 = t157;

    // 0x181432ccd: sub r10, r8
    r10 = t158;

    // 0x181432cda: add rdx, r10
    rdx = t159;

    // 0x181432cdd: imul rdx, rsi
    rdx = v5659;

    // 0x181432ce5: or rsi, rcx
    rsi = t160;

    // 0x181432ce8: or r14, rcx
    r14 = t161;

    // 0x181432cfc: or rdi, r9
    rdi = v5431;

    // 0x181432cff: or rsi, rdi
    rsi = v5682;

    // 0x181432d02: mov r9, rdi
    r9 = v5714;

    // 0x181432d09: or rsi, r11
    rsi = v5721;

    // 0x181432d0c: mov rcx, r14
    rcx = v5689;

    // 0x181432d0f: mov r15, r14
    r15 = v5689;

    // 0x181432d12: mov rax, qword ptr [rbp - 0x90]
    rax = v4503;

    // 0x181432d19: imul r15, rax
    r15 = t162;

    // 0x181432d27: imul r13, rax
    r13 = t163;

    // 0x181432d35: mov rdi, r15
    rdi = v5754;

    // 0x181432d38: imul r15, rax
    r15 = t164;

    // 0x181432d3c: add r13, r15
    r13 = t165;

    // 0x181432d43: mov r14, r9
    r14 = v5728;

    // 0x181432d46: or r14, rcx
    r14 = v5748;

    // 0x181432d49: or r14, r11
    r14 = v5786;

    // 0x181432d4c: mov r9, r11
    r9 = v5383;

    // 0x181432d4f: or r9, rcx
    r9 = v5748;

    // 0x181432d52: mov rax, qword ptr [rbp - 0x48]
    rax = v4555;

    // 0x181432d56: imul rcx, rax
    rcx = t166;

    // 0x181432d64: imul rbx, rax
    rbx = t167;

    // 0x181432d72: mov r12, rcx
    r12 = v5811;

    // 0x181432d75: imul rcx, rax
    rcx = t168;

    // 0x181432d7d: add rbx, rcx
    rbx = t169;

    // 0x181432d8c: sub r10, qword ptr [rbp - 0x18]
    r10 = t170;

    // 0x181432d9e: add rax, r10
    rax = t171;

    // 0x181432da9: mov rax, qword ptr [rbp - 0xd0]
    rax = v4464;

    // 0x181432dd0: add rdx, rax
    rdx = v5911;

    // 0x181432de4: sub r11, rax
    r11 = t172;

    // 0x181432df1: add rax, r11
    rax = t173;

    // 0x181432df4: add rax, rcx
    rax = v5956;

    // 0x181432dfc: add rdx, rax
    rdx = v5929;

    // 0x181432dff: sub rcx, rax
    rcx = v5925;

    // 0x181432e07: add rcx, rdx
    rcx = v5976;

    // 0x181432e0a: mov r10, qword ptr [rbp - 0x80]
    r10 = v2673;

    // 0x181432e1f: mov rax, qword ptr [rbp - 0xd8]
    rax = v4542;

    // 0x181432e26: add r11, rax
    r11 = t174;

    // 0x181432e29: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4568;

    // 0x181432e30: sub rax, rcx
    rax = t175;

    // 0x181432e33: imul rax, qword ptr [rbp - 0x98]
    rax = v6031;

    // 0x181432e3b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4477;

    // 0x181432e42: sub rdx, rcx
    rdx = t176;

    // 0x181432e45: add rcx, rax
    rcx = t177;

    // 0x181432e48: sub rdx, rax
    rdx = t178;

    // 0x181432e4b: imul rsi, rdx
    rsi = t179;

    // 0x181432e4f: add rsi, rcx
    rsi = t180;

    // 0x181432e59: mov rax, qword ptr [rbp - 0x100]
    rax = v4490;

    // 0x181432e60: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4516;

    // 0x181432e67: sub rax, rcx
    rax = t181;

    // 0x181432e6a: imul rax, qword ptr [rbp - 0x20]
    rax = v6096;

    // 0x181432e6f: add rax, rcx
    rax = t182;

    // 0x181432e79: mov rsi, r10
    rsi = v6004;

    // 0x181432e89: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4503;

    // 0x181432e90: imul rax, rdx
    rax = t183;

    // 0x181432e9e: imul rdi, rcx
    rdi = t184;

    // 0x181432ea2: add rdi, rax
    rdi = t185;

    // 0x181432ea5: imul rdx, rcx
    rdx = t186;

    // 0x181432ea9: add rdx, r15
    rdx = t187;

    // 0x181432eac: add rdi, r13
    rdi = v6150;

    // 0x181432eaf: sub rdx, r13
    rdx = v6162;

    // 0x181432eb2: mov r10, qword ptr [rbp - 0x28]
    r10 = v5714;

    // 0x181432eba: add rdx, rdi
    rdx = v6170;

    // 0x181432ec4: mov r13, rsi
    r13 = v6127;

    // 0x181432ed5: mov r15, qword ptr [rbp - 0x108]
    r15 = v4529;

    // 0x181432edc: imul rcx, r15
    rcx = t188;

    // 0x181432ee0: imul r9, r15
    r9 = t189;

    // 0x181432eee: mov rsi, r9
    rsi = v6223;

    // 0x181432ef1: imul rsi, rdx
    rsi = t190;

    // 0x181432ef5: add rsi, rcx
    rsi = t191;

    // 0x181432f0d: imul rdi, r15
    rdi = t192;

    // 0x181432f11: add rdi, rcx
    rdi = t193;

    // 0x181432f14: imul r9, rax
    r9 = t194;

    // 0x181432f22: add rax, rdi
    rax = t195;

    // 0x181432f25: imul r15, rdx
    r15 = t196;

    // 0x181432f29: add rax, r9
    rax = t197;

    // 0x181432f2c: add r15, r9
    r15 = t198;

    // 0x181432f2f: mov rdi, qword ptr [rbp - 8]
    rdi = v5181;

    // 0x181432f37: add rsi, rax
    rsi = v6235;

    // 0x181432f3a: sub r15, rax
    r15 = v6292;

    // 0x181432f3d: mov r9, qword ptr [rbp - 0x10]
    r9 = v5265;

    // 0x181432f45: add r15, rsi
    r15 = v6306;

    // 0x181432f4f: imul r14, r11
    r14 = t199;

    // 0x181432f5d: add rax, r14
    rax = t200;

    // 0x181432f67: mov rax, qword ptr [rbp - 0xf0]
    rax = v4306;

    // 0x181432f6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4585;

    // 0x181432f72: sub rax, rcx
    rax = v6372;

    // 0x181432f7a: add rax, rcx
    rax = v6374;

    // 0x181432f91: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4555;

    // 0x181432f95: imul rax, rdx
    rax = t201;

    // 0x181432fa3: imul r12, rcx
    r12 = t202;

    // 0x181432fa7: add r12, rax
    r12 = t203;

    // 0x181432faa: imul rdx, rcx
    rdx = t204;

    // 0x181432fae: add rdx, qword ptr [rbp - 0x68]
    rdx = t205;

    // 0x181432fb2: add r12, rbx
    r12 = v6428;

    // 0x181432fb5: sub rdx, rbx
    rdx = v6440;

    // 0x181432fbc: add rdx, r12
    rdx = v6448;

    // 0x181432fc6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5598;

    // 0x181432fdb: add rax, qword ptr [rbp - 0x38]
    rax = v6499;

    // 0x181432fe6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5867;

    // 0x181432fea: mov r10, qword ptr [rbp - 0x70]
    r10 = v5896;

    // 0x181432fee: sub rcx, r10
    rcx = v6526;

    // 0x181432ffb: add rax, rcx
    rax = t206;

    // 0x181433002: sub rcx, rax
    rcx = v6530;

    // 0x181433005: mov rdx, rcx
    rdx = v6552;

    // 0x181433012: add rcx, rdx
    rcx = t207;

    // 0x181433019: add r8, qword ptr [rbp - 0x110]
    r8 = t208;

    // 0x181433020: add r8, qword ptr [rbp - 0x18]
    r8 = t209;

    // 0x181433024: add r8, r10
    r8 = v6584;

    // 0x181433027: add r8, rax
    r8 = v6592;

    // 0x18143302a: add r8, rcx
    r8 = v6600;

    // 0x181433037: add rax, r8
    rax = t210;

    // 0x18143303a: add rax, qword ptr [rbp - 0x60]
    rax = t211;

    // 0x18143303e: mov r12, r13
    r12 = v6211;

    // 0x181433048: pop rbp
    rbp = v2057;

    // 0x180abcb89: mov rbp, rsp
    rbp = v6649;

    // 0x180abcb93: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180abcb98: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180abcba0: mov r14, qword ptr [r12 + 0x198]
    r14 = v6507;

    // 0x180abcbd8: mov rdi, rcx
    rdi = v6717;

    // 0x180abcbe6: mov rax, rdx
    rax = v6673;

    // 0x180abcc04: imul rdx, rdi
    rdx = v6776;

    // 0x180abcc3b: mov r10, rsi
    r10 = v6671;

    // 0x180abcc3e: xor r10, rdi
    r10 = t212;

    // 0x180abcc41: imul r10, rdi
    r10 = t213;

    // 0x180abcc45: mov rcx, r10
    rcx = v6848;

    // 0x180abcc48: shr rcx, 0x3c
    rcx = t214;

    // 0x180abcc4c: mov rax, r10
    rax = v6848;

    // 0x180abcc4f: shr rax, 0x20
    rax = t215;

    // 0x180abcc53: shr rax, cl
    rax = t216;

    // 0x180abcc56: xor rax, r10
    rax = t217;

    // 0x180abcc59: imul rax, rdi
    rax = t218;

    // 0x180abcc67: mov r10, rsi
    r10 = v6671;

    // 0x180abcc6a: xor r10, rdi
    r10 = t219;

    // 0x180abcc6d: imul r10, rdi
    r10 = t220;

    // 0x180abcc71: mov rcx, r10
    rcx = v6899;

    // 0x180abcc74: shr rcx, 0x3c
    rcx = t221;

    // 0x180abcc78: mov r11, r10
    r11 = v6899;

    // 0x180abcc7b: shr r11, 0x20
    r11 = t222;

    // 0x180abcc7f: shr r11, cl
    r11 = t223;

    // 0x180abcc82: xor r11, r10
    r11 = t224;

    // 0x180abcc85: imul r11, rdi
    r11 = t225;

    // 0x180abcc89: xor r11, rax
    r11 = t226;

    // 0x180abcc96: xor rdi, r11
    rdi = t227;

    // 0x180abcca3: mov r11, rsi
    r11 = v6671;

    // 0x180abcca6: xor r11, r10
    r11 = t228;

    // 0x180abcca9: imul r11, r10
    r11 = t229;

    // 0x180abccad: mov rcx, r11
    rcx = v6966;

    // 0x180abccb0: shr rcx, 0x3c
    rcx = t230;

    // 0x180abccb4: mov rbx, r11
    rbx = v6966;

    // 0x180abccb7: shr rbx, 0x20
    rbx = t231;

    // 0x180abccbb: shr rbx, cl
    rbx = t232;

    // 0x180abccbe: xor rbx, r11
    rbx = t233;

    // 0x180abccc1: imul rbx, r10
    rbx = t234;

    // 0x180abccc5: xor rbx, rax
    rbx = t235;

    // 0x180abccd6: xor rcx, rbx
    rcx = t236;

    // 0x180abccdb: or rcx, rdi
    rcx = t237;

    // 0x180abccde: sete bl
    rbx = t238;

    // 0x180abcceb: mov r10, rsi
    r10 = v6671;

    // 0x180abccee: xor r10, rdi
    r10 = t239;

    // 0x180abccf1: imul r10, rdi
    r10 = t240;

    // 0x180abccf5: mov rcx, r10
    rcx = v7060;

    // 0x180abccf8: shr rcx, 0x3c
    rcx = t241;

    // 0x180abccfc: mov r11, r10
    r11 = v7060;

    // 0x180abccff: shr r11, 0x20
    r11 = t242;

    // 0x180abcd03: shr r11, cl
    r11 = t243;

    // 0x180abcd06: xor r11, r10
    r11 = t244;

    // 0x180abcd09: imul r11, rdi
    r11 = t245;

    // 0x180abcd0d: xor r11, rax
    r11 = t246;

    // 0x180abcd1f: sete dil
    rdi = t247;

    // 0x180abcd23: mov r13, rdi
    r13 = v7124;

    // 0x180abcd26: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6388;

    // 0x180abcd38: mov r11, rcx
    r11 = v7128;

    // 0x180abcd3b: mov r15, rcx
    r15 = v7128;

    // 0x180abcd3e: xor r11, rdi
    r11 = v7130;

    // 0x180abcd45: mov rcx, r11
    rcx = v7143;

    // 0x180abcd4c: mov r10, r11
    r10 = v7143;

    // 0x180abcd56: and r13d, ebx
    r13 = t248;

    // 0x180abcd6e: mov r11, r15
    r11 = v7134;

    // 0x180abcd71: xor r11, rdi
    r11 = v7202;

    // 0x180abcd78: mov rcx, r11
    rcx = v7213;

    // 0x180abcd7f: mov rbx, r11
    rbx = v7213;

    // 0x180abcdae: mov r11, r15
    r11 = v7134;

    // 0x180abcdb5: xor r11, r10
    r11 = v7280;

    // 0x180abcdbc: mov rcx, r11
    rcx = v7302;

    // 0x180abcdc3: mov rdi, r11
    rdi = v7302;

    // 0x180abcdca: shr rdi, cl
    rdi = v7317;

    // 0x180abcdd7: mov r13, rbx
    r13 = v7249;

    // 0x180abcdeb: mov r11, r15
    r11 = v7134;

    // 0x180abcdee: xor r11, r10
    r11 = v7362;

    // 0x180abcdf5: mov rcx, r11
    rcx = v7373;

    // 0x180abcdfc: mov rbx, r11
    rbx = v7373;

    // 0x180abce47: mov rdi, rsi
    rdi = v6671;

    // 0x180abce4a: xor rdi, r11
    rdi = t249;

    // 0x180abce4d: imul rdi, r11
    rdi = t250;

    // 0x180abce51: mov rcx, rdi
    rcx = v7480;

    // 0x180abce54: shr rcx, 0x3c
    rcx = t251;

    // 0x180abce58: mov rbx, rdi
    rbx = v7480;

    // 0x180abce5b: shr rbx, 0x20
    rbx = t252;

    // 0x180abce5f: shr rbx, cl
    rbx = t253;

    // 0x180abce6c: mov r13, r12
    r13 = v6634;

    // 0x180abce6f: mov rax, rsi
    rax = v6671;

    // 0x180abce72: xor rax, r15
    rax = t254;

    // 0x180abce75: imul rax, r15
    rax = t255;

    // 0x180abce79: mov rcx, rax
    rcx = v7522;

    // 0x180abce7c: shr rcx, 0x3c
    rcx = t256;

    // 0x180abce80: mov r12, rax
    r12 = v7522;

    // 0x180abce83: shr r12, 0x20
    r12 = t257;

    // 0x180abce87: shr r12, cl
    r12 = t258;

    // 0x180abce8a: xor rbx, rdi
    rbx = t259;

    // 0x180abce8d: imul rbx, r11
    rbx = t260;

    // 0x180abce91: xor r12, rax
    r12 = t261;

    // 0x180abce94: imul r12, r15
    r12 = t262;

    // 0x180abce98: xor rbx, r12
    rbx = t263;

    // 0x180abcea5: xor r11, rbx
    r11 = t264;

    // 0x180abceb2: mov rbx, rsi
    rbx = v6671;

    // 0x180abceb5: xor rbx, rdi
    rbx = t265;

    // 0x180abceb8: imul rbx, rdi
    rbx = t266;

    // 0x180abcebc: mov rcx, rbx
    rcx = v7600;

    // 0x180abcebf: shr rcx, 0x3c
    rcx = t267;

    // 0x180abcec3: mov r15, rbx
    r15 = v7600;

    // 0x180abcec6: shr r15, 0x20
    r15 = t268;

    // 0x180abceca: shr r15, cl
    r15 = t269;

    // 0x180abcecd: xor r15, rbx
    r15 = t270;

    // 0x180abced0: imul r15, rdi
    r15 = t271;

    // 0x180abced4: xor r15, r12
    r15 = t272;

    // 0x180abced7: mov rax, r12
    rax = v7569;

    // 0x180abceeb: xor rbx, r15
    rbx = t273;

    // 0x180abcef8: mov r15, rsi
    r15 = v6671;

    // 0x180abcefb: xor r15, rdi
    r15 = t274;

    // 0x180abcefe: imul r15, rdi
    r15 = t275;

    // 0x180abcf02: mov rcx, r15
    rcx = v7680;

    // 0x180abcf05: shr rcx, 0x3c
    rcx = t276;

    // 0x180abcf09: mov r12, r15
    r12 = v7680;

    // 0x180abcf0c: shr r12, 0x20
    r12 = t277;

    // 0x180abcf10: shr r12, cl
    r12 = t278;

    // 0x180abcf13: or rbx, r11
    rbx = t279;

    // 0x180abcf16: xor r12, r15
    r12 = t280;

    // 0x180abcf19: imul r12, rdi
    r12 = t281;

    // 0x180abcf1d: xor r12, rax
    r12 = t282;

    // 0x180abcf2a: xor rcx, r12
    rcx = t283;

    // 0x180abcf44: or rcx, rbx
    rcx = t284;

    // 0x180abcf4c: sete cl
    rcx = t285;

    // 0x180abcf63: or rcx, rdi
    rcx = v7807;

    // 0x180abcf68: mov r12b, byte ptr [rbp - 0x38]
    r12 = t286;

    // 0x180abcf84: or rdi, rcx
    rdi = v7868;

    // 0x180abcf91: imul rcx, rdi
    rcx = v7877;

    // 0x180abcfa9: imul rdi, qword ptr [r13 + 0x178]
    rdi = v6468;

    // 0x180abcfc2: imul rcx, qword ptr [rbp - 0x80]
    rcx = t287;

    // 0x180abcfc7: add rcx, qword ptr [r13 + 0x50]
    rcx = t288;

    // 0x180abcfda: mov rcx, qword ptr [r13]
    rcx = v5370;

    // 0x180abcfe5: mov rax, qword ptr [r13 + 0x38]
    rax = v5457;

    // 0x180abcff0: mov rax, qword ptr [r13 + 0x78]
    rax = v5552;

    // 0x180abcffb: mov rcx, qword ptr [r13 + 0x80]
    rcx = v5996;

    // 0x180abd009: mov rax, qword ptr [r13 + 0xa0]
    rax = v6073;

    // 0x180abd017: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180abd025: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v6108;

    // 0x180abd033: mov rax, qword ptr [r13 + 0xf0]
    rax = v6192;

    // 0x180abd04c: mov rax, qword ptr [r13 + 0x120]
    rax = v6328;

    // 0x180abd057: mov rdi, qword ptr [r13 + 0x138]
    rdi = v6353;

    // 0x180abd085: mov r8, qword ptr [rbp - 0x28]
    r8 = v6747;

    // 0x180abd089: mov rdi, r8
    rdi = v8113;

    // 0x180abd09c: imul r10, qword ptr [rbp - 0x30]
    r10 = v8127;

    // 0x180abd0a1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6673;

    // 0x180abd0ab: lea edi, [rsi + 8]
    rdi = t289;

    // 0x180abd0b3: and edi, eax
    rdi = t290;

    // 0x180abd0b5: mov r11, rsi
    r11 = v6671;

    // 0x180abd0bf: shr r11, 0x17
    r11 = t291;

    // 0x180abd0c8: setb bl
    rbx = t292;

    // 0x180abd0cb: add r11d, ebx
    r11 = t293;

    // 0x180abd0ce: mov r10, r11
    r10 = v8208;

    // 0x180abd0d1: shl r10, 0x17
    r10 = t294;

    // 0x180abd0d5: or r10, rdi
    r10 = t295;

    // 0x180abd0d8: shr rsi, 0x2e
    rsi = t296;

    // 0x180abd0e6: sete r15b
    r15 = t297;

    // 0x180abd0ea: and r15d, ebx
    r15 = t298;

    // 0x180abd0ed: add r15d, esi
    r15 = t299;

    // 0x180abd0f0: shl r15, 0x2e
    r15 = t300;

    // 0x180abd0fe: and r10, rax
    r10 = t301;

    // 0x180abd101: or r10, r15
    r10 = t302;

    // 0x180abd135: mov rdi, rsi
    rdi = v8332;

    // 0x180abd138: sub rdi, r10
    rdi = t303;

    // 0x180abd154: mov r9, r8
    r9 = v8113;

    // 0x180abd157: mov r11, r8
    r11 = v8113;

    // 0x180abd16a: mov r13, qword ptr [rbp - 0x48]
    r13 = v6835;

    // 0x180abd16e: or r12b, r13b
    r12 = t286;

    // 0x180abd175: imul rbx, r11
    rbx = v8375;

    // 0x180abd19b: mov r8, r9
    r8 = v8361;

    // 0x180abd1ae: imul rbx, r11
    rbx = v8456;

    // 0x180abd1f1: mov r8, r9
    r8 = v8361;

    // 0x180abd204: imul rbx, r11
    rbx = v8548;

    // 0x180abd243: mov rdi, r9
    rdi = v8361;

    // 0x180abd256: imul rbx, r11
    rbx = v8629;

    // 0x180abd288: mov rbx, r10
    rbx = v8350;

    // 0x180abd29c: mov r11, rbx
    r11 = v8720;

    // 0x180abd2a3: or r11, rdi
    r11 = v8687;

    // 0x180abd2d0: add r11, rdi
    r11 = v8798;

    // 0x180abd2d3: mov rax, qword ptr [rbp - 0x30]
    rax = v6717;

    // 0x180abd2d7: imul r11, rax
    r11 = v8806;

    // 0x180abd2db: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6671;

    // 0x180abd2e2: sub rdi, rsi
    rdi = t304;

    // 0x180abd2e5: sub rdi, r11
    rdi = t305;

    // 0x180abd2ec: add rdi, r11
    rdi = v8816;

    // 0x180abd336: imul r11, rax
    r11 = v8913;

    // 0x180abd344: mov rdi, r12
    rdi = v8872;

    // 0x180abd36a: mov rdi, rbx
    rdi = v8970;

    // 0x180abd37a: add rdi, r12
    rdi = v8996;

    // 0x180abd38d: sub rbx, rdi
    rbx = v9027;

    // 0x180abd390: add r10, rdi
    r10 = v9043;

    // 0x180abd397: add r10, rbx
    r10 = v9063;

    // 0x180abd3b9: mov rdi, r9
    rdi = v8361;

    // 0x180abd3cc: mov rdi, r11
    rdi = v9119;

    // 0x180abd3cf: mov rsi, rax
    rsi = v8814;

    // 0x180abd3d2: imul rdi, rax
    rdi = v9127;

    // 0x180abd403: sub r11, r15
    r11 = v9170;

    // 0x180abd406: add r10, r15
    r10 = v9186;

    // 0x180abd40d: add r10, r11
    r10 = v9206;

    // 0x180abd410: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8495;

    // 0x180abd414: mov rax, qword ptr [rbp - 0x78]
    rax = v8063;

    // 0x180abd418: sub rdi, rax
    rdi = t306;

    // 0x180abd41f: add rdi, rax
    rdi = v9228;

    // 0x180abd43d: mov rdi, r9
    rdi = v8361;

    // 0x180abd450: mov rdi, r11
    rdi = v9284;

    // 0x180abd453: imul rdi, rsi
    rdi = v9292;

    // 0x180abd48b: sub r11, r15
    r11 = v9333;

    // 0x180abd48e: add r10, r15
    r10 = v9349;

    // 0x180abd495: add r10, r11
    r10 = v9380;

    // 0x180abd4c9: add r8, r11
    r8 = v9437;

    // 0x180abd4e7: mov r8, r9
    r8 = v8361;

    // 0x180abd4fa: imul r10, rsi
    r10 = v9491;

    // 0x180abd541: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8037;

    // 0x180abd545: mov r9, rdx
    r9 = v9564;

    // 0x180abd548: sub r9, rcx
    r9 = t307;

    // 0x180abd54b: add r9, rax
    r9 = t308;

    // 0x180abd54e: imul rdi, rsi
    rdi = v9547;

    // 0x180abd552: sub r9, r8
    r9 = t309;

    // 0x180abd555: sub r9, rdi
    r9 = t310;

    // 0x180abd562: add rax, r9
    rax = t311;

    // 0x180abd56b: mov rcx, r13
    rcx = v8383;

    // 0x180abd572: add r8, rax
    r8 = v9622;

    // 0x180abd57d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8091;

    // 0x180abd5a3: sub rdx, rax
    rdx = t312;

    // 0x180abd5b0: mov rsi, r14
    rsi = v6675;

    // 0x180abd5b6: add rax, rdx
    rax = t313;

    // 0x180abd5b9: mov r14, rdx
    r14 = v9692;

    // 0x180abd5c6: add rdx, rax
    rdx = t314;

    // 0x180abd5da: add rax, r14
    rax = t315;

    // 0x180abd5e7: add rcx, rax
    rcx = t316;

    // 0x180abd5fb: add rax, r14
    rax = t317;

    // 0x180abd608: add rcx, rax
    rcx = t318;

    // 0x180abd61c: add rax, r14
    rax = t319;

    // 0x180abd629: add rcx, rax
    rcx = t320;

    // 0x180abd63d: add rax, r14
    rax = t321;

    // 0x180abd64a: add r10, rax
    r10 = t322;

    // 0x180abd65a: add rax, r14
    rax = t323;

    // 0x180abd667: add r11, rax
    r11 = t324;

    // 0x180abd677: add rax, r14
    rax = t325;

    // 0x180abd684: add rbx, rax
    rbx = t326;

    // 0x180abd687: mov r15, rbx
    r15 = v9929;

    // 0x180abd697: add rax, r14
    rax = t327;

    // 0x180abd6a4: add r9, rax
    r9 = t328;

    // 0x180abd6b4: add rax, r14
    rax = t329;

    // 0x180abd6c1: add r12, rax
    r12 = t330;

    // 0x180abd6d1: add rax, r14
    rax = t331;

    // 0x180abd6de: add r13, rax
    r13 = t332;

    // 0x180abd6ee: add rax, r14
    rax = t333;

    // 0x180abd6fb: add r8, rax
    r8 = t334;

    // 0x180abd70b: add rax, r14
    rax = t335;

    // 0x180abd718: add rdi, rax
    rdi = t336;

    // 0x180abd728: add rax, r14
    rax = t337;

    // 0x180abd735: add rbx, rax
    rbx = t338;

    // 0x180abd74c: add rax, r14
    rax = t339;

    // 0x180abd759: add rcx, rax
    rcx = t340;

    // 0x180abd769: add rax, r14
    rax = t341;

    // 0x180abd776: add rdx, rax
    rdx = t342;

    // 0x180abd779: mov rax, qword ptr [rbp - 0x48]
    rax = v6835;

    // 0x180abd77d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9723;

    // 0x180abd789: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9761;

    // 0x180abd795: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9799;

    // 0x180abd7a1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9837;

    // 0x180abd802: mov r12, rbx
    r12 = v10345;

    // 0x180abd809: mov rbx, rcx
    rbx = v10351;

    // 0x180abd821: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6671;

    // 0x180abd828: mov rsi, r15
    rsi = v10374;

    // 0x180abd82b: xor rsi, rdx
    rsi = t343;

    // 0x180abd82e: imul rsi, rdx
    rsi = t344;

    // 0x180abd832: mov rcx, rsi
    rcx = v10385;

    // 0x180abd835: shr rcx, 0x3c
    rcx = t345;

    // 0x180abd839: mov rax, rsi
    rax = v10385;

    // 0x180abd83c: shr rax, 0x20
    rax = t346;

    // 0x180abd840: shr rax, cl
    rax = t347;

    // 0x180abd843: xor rax, rsi
    rax = t348;

    // 0x180abd846: imul rax, rdx
    rax = t349;

    // 0x180abd84a: xor rax, qword ptr [rbp - 0x58]
    rax = t350;

    // 0x180abd858: mov rdx, r15
    rdx = v10374;

    // 0x180abd85b: xor rdx, r8
    rdx = t351;

    // 0x180abd85e: imul rdx, r8
    rdx = t352;

    // 0x180abd862: mov rcx, rdx
    rcx = v10443;

    // 0x180abd865: shr rcx, 0x3c
    rcx = t353;

    // 0x180abd869: mov rsi, rdx
    rsi = v10443;

    // 0x180abd86c: shr rsi, 0x20
    rsi = t354;

    // 0x180abd870: shr rsi, cl
    rsi = t355;

    // 0x180abd87d: add r11, rax
    r11 = t356;

    // 0x180abd880: xor rsi, rdx
    rsi = t357;

    // 0x180abd883: imul rsi, r8
    rsi = t358;

    // 0x180abd891: mov rdx, r15
    rdx = v10374;

    // 0x180abd894: xor rdx, rax
    rdx = t359;

    // 0x180abd897: imul rdx, rax
    rdx = t360;

    // 0x180abd89b: mov rcx, rdx
    rcx = v10504;

    // 0x180abd89e: shr rcx, 0x3c
    rcx = t361;

    // 0x180abd8a2: mov r8, rdx
    r8 = v10504;

    // 0x180abd8a5: shr r8, 0x20
    r8 = t362;

    // 0x180abd8a9: shr r8, cl
    r8 = t363;

    // 0x180abd8ac: xor r8, rdx
    r8 = t364;

    // 0x180abd8af: imul r8, rax
    r8 = t365;

    // 0x180abd8b3: xor r8, rsi
    r8 = t366;

    // 0x180abd8c0: xor rdi, r8
    rdi = t367;

    // 0x180abd8cd: mov rdx, r15
    rdx = v10374;

    // 0x180abd8d0: xor rdx, r8
    rdx = t368;

    // 0x180abd8d3: imul rdx, r8
    rdx = t369;

    // 0x180abd8d7: mov rcx, rdx
    rcx = v10571;

    // 0x180abd8da: shr rcx, 0x3c
    rcx = t370;

    // 0x180abd8de: mov rax, rdx
    rax = v10571;

    // 0x180abd8e1: shr rax, 0x20
    rax = t371;

    // 0x180abd8e5: shr rax, cl
    rax = t372;

    // 0x180abd8e8: xor rax, rdx
    rax = t373;

    // 0x180abd8eb: imul rax, r8
    rax = t374;

    // 0x180abd8ef: xor rax, rsi
    rax = t375;

    // 0x180abd8fc: mov rdx, r15
    rdx = v10374;

    // 0x180abd8ff: xor rdx, r10
    rdx = t376;

    // 0x180abd902: imul rdx, r10
    rdx = t377;

    // 0x180abd906: mov rcx, rdx
    rcx = v10629;

    // 0x180abd909: shr rcx, 0x3c
    rcx = t378;

    // 0x180abd90d: mov r8, rdx
    r8 = v10629;

    // 0x180abd910: shr r8, 0x20
    r8 = t379;

    // 0x180abd914: shr r8, cl
    r8 = t380;

    // 0x180abd921: xor rcx, rax
    rcx = t381;

    // 0x180abd924: or rcx, rdi
    rcx = t382;

    // 0x180abd927: xor r8, rdx
    r8 = t383;

    // 0x180abd92a: imul r8, r10
    r8 = t384;

    // 0x180abd92e: xor r8, rsi
    r8 = t385;

    // 0x180abd93b: xor rdx, r8
    rdx = t386;

    // 0x180abd93e: imul r11, qword ptr [rbp - 0x80]
    r11 = t387;

    // 0x180abd943: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9702;

    // 0x180abd94d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6717;

    // 0x180abd962: sub rax, r11
    rax = t388;

    // 0x180abd965: imul rax, rdi
    rax = v10731;

    // 0x180abd96b: or rdx, rcx
    rdx = t389;

    // 0x180abd96e: sete dil
    rdi = t390;

    // 0x180abd972: mov r8, rdi
    r8 = v10757;

    // 0x180abd97f: mov rdi, r15
    rdi = v10374;

    // 0x180abd982: xor rdi, rdx
    rdi = t391;

    // 0x180abd985: imul rdi, rdx
    rdi = t392;

    // 0x180abd989: mov rcx, rdi
    rcx = v10772;

    // 0x180abd98c: shr rcx, 0x3c
    rcx = t393;

    // 0x180abd990: mov r10, rdi
    r10 = v10772;

    // 0x180abd993: shr r10, 0x20
    r10 = t394;

    // 0x180abd997: shr r10, cl
    r10 = t395;

    // 0x180abd99a: and r8d, r9d
    r8 = t396;

    // 0x180abd99d: xor r10, rdi
    r10 = t397;

    // 0x180abd9a0: imul r10, rdx
    r10 = t398;

    // 0x180abd9a4: xor r10, rsi
    r10 = t399;

    // 0x180abd9ae: add rax, r11
    rax = t400;

    // 0x180abd9b1: mov rcx, r10
    rcx = v10820;

    // 0x180abd9b4: sub rcx, rax
    rcx = t401;

    // 0x180abd9c1: add rsi, rcx
    rsi = t402;

    // 0x180abd9c4: imul rsi, r8
    rsi = t403;

    // 0x180abd9c8: mov r11, r8
    r11 = v10802;

    // 0x180abd9cb: add rsi, rax
    rsi = t404;

    // 0x180abd9d1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8312;

    // 0x180abd9e4: sub rdx, rsi
    rdx = t405;

    // 0x180abd9f5: mov rax, qword ptr [rbp - 0x140]
    rax = v7404;

    // 0x180abda07: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10170;

    // 0x180abda0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10187;

    // 0x180abda17: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10204;

    // 0x180abda1f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10221;

    // 0x180abda27: mov rdi, qword ptr [rbp - 0x118]
    rdi = v10236;

    // 0x180abda32: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10251;

    // 0x180abda3d: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10266;

    // 0x180abda48: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v10281;

    // 0x180abda53: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10296;

    // 0x180abda64: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10315;

    // 0x180abda6f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10330;

    // 0x180abda8b: mov r10, qword ptr [rbp - 0x98]
    r10 = v7456;

    // 0x180abda9f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7134;

    // 0x180abdaa3: xor rdi, rax
    rdi = v11237;

    // 0x180abdaaa: mov rcx, rdi
    rcx = v11248;

    // 0x180abdab1: mov r8, rdi
    r8 = v11248;

    // 0x180abdab8: shr r8, cl
    r8 = v11263;

    // 0x180abdacd: mov rcx, r8
    rcx = v11288;

    // 0x180abdad0: sub rcx, rsi
    rcx = t406;

    // 0x180abdad3: sub rcx, rdx
    rcx = v11308;

    // 0x180abdae0: add rax, rcx
    rax = t407;

    // 0x180abdaed: mov r8, r15
    r8 = v10374;

    // 0x180abdaf0: xor r8, rdi
    r8 = t408;

    // 0x180abdaf3: imul r8, rdi
    r8 = t409;

    // 0x180abdaf7: mov rcx, r8
    rcx = v11345;

    // 0x180abdafa: shr rcx, 0x3c
    rcx = t410;

    // 0x180abdafe: mov rbx, r8
    rbx = v11345;

    // 0x180abdb01: shr rbx, 0x20
    rbx = t411;

    // 0x180abdb05: shr rbx, cl
    rbx = t412;

    // 0x180abdb08: xor rbx, r8
    rbx = t413;

    // 0x180abdb0b: imul rbx, rdi
    rbx = t414;

    // 0x180abdb0f: xor rbx, qword ptr [rbp - 0x148]
    rbx = t415;

    // 0x180abdb22: add rcx, rsi
    rcx = v10872;

    // 0x180abdb25: mov rdi, rbx
    rdi = v11385;

    // 0x180abdb28: sub rdi, rsi
    rdi = t416;

    // 0x180abdb2b: sub rdi, rdx
    rdi = v11419;

    // 0x180abdb2e: sub rdi, rax
    rdi = v11427;

    // 0x180abdb3b: sub rax, rcx
    rax = t417;

    // 0x180abdb3e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7807;

    // 0x180abdb49: sub rdi, rax
    rdi = v11435;

    // 0x180abdb56: add rdx, rdi
    rdx = t418;

    // 0x180abdb59: add rcx, qword ptr [rbp - 0xd8]
    rcx = t419;

    // 0x180abdb60: add rcx, rax
    rcx = v11477;

    // 0x180abdb6d: add rax, rcx
    rax = t420;

    // 0x180abdb70: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7789;

    // 0x180abdb7b: add rax, rdx
    rax = v11495;

    // 0x180abdb82: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7959;

    // 0x180abdb89: mov rcx, r15
    rcx = v10374;

    // 0x180abdb8c: sub rbx, r15
    rbx = t421;

    // 0x180abdb8f: mov r15, qword ptr [rbp - 0x60]
    r15 = v8495;

    // 0x180abdb93: mov rax, r15
    rax = v11540;

    // 0x180abdb96: sub rax, rcx
    rax = t422;

    // 0x180abdb99: mov rsi, rcx
    rsi = v11530;

    // 0x180abdb9c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10711;

    // 0x180abdba0: mov r12, qword ptr [rbp - 0x80]
    r12 = v7173;

    // 0x180abdba4: or rcx, r12
    rcx = t423;

    // 0x180abdbab: or rcx, r11
    rcx = t424;

    // 0x180abdbae: mov rdx, rcx
    rdx = v11576;

    // 0x180abdbb1: imul rdx, rbx
    rdx = t425;

    // 0x180abdbb5: add rsi, rdx
    rsi = t426;

    // 0x180abdbb8: sub rax, rdx
    rax = t427;

    // 0x180abdbbb: sub rbx, rdx
    rbx = t428;

    // 0x180abdbbe: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10901;

    // 0x180abdbc9: add rsi, rax
    rsi = v11589;

    // 0x180abdbcc: mov rdx, rbx
    rdx = v11605;

    // 0x180abdbcf: sub rdx, rax
    rdx = v11627;

    // 0x180abdbd9: mov rax, r10
    rax = v11230;

    // 0x180abdbdc: or rax, r9
    rax = v11453;

    // 0x180abdbe3: or rax, r8
    rax = v11503;

    // 0x180abdbea: mov rbx, r8
    rbx = v11503;

    // 0x180abdbf1: add rdx, rsi
    rdx = v11619;

    // 0x180abdc01: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9085;

    // 0x180abdc05: mov r8, qword ptr [rbp - 0x90]
    r8 = v7972;

    // 0x180abdc0c: sub r8, rdx
    r8 = v11722;

    // 0x180abdc12: and eax, r12d
    rax = t429;

    // 0x180abdc15: or eax, r11d
    rax = t430;

    // 0x180abdc18: imul rax, r8
    rax = t431;

    // 0x180abdc1c: add rdx, rax
    rdx = v11750;

    // 0x180abdc1f: mov rsi, qword ptr [rbp - 0x150]
    rsi = v7998;

    // 0x180abdc26: sub rsi, rdx
    rsi = t432;

    // 0x180abdc2d: add rax, rsi
    rax = v11750;

    // 0x180abdc30: sub r8, rax
    r8 = t433;

    // 0x180abdc40: sub rax, rdx
    rax = t434;

    // 0x180abdc43: add rdx, rsi
    rdx = v11754;

    // 0x180abdc46: sub rax, rsi
    rax = v11801;

    // 0x180abdc49: mov rsi, r8
    rsi = v11784;

    // 0x180abdc50: sub rax, rsi
    rax = v11817;

    // 0x180abdc5d: add rdi, rax
    rdi = t435;

    // 0x180abdc60: add rdx, rsi
    rdx = v11809;

    // 0x180abdc63: mov rax, r8
    rax = v11784;

    // 0x180abdc66: sub rax, rsi
    rax = v11857;

    // 0x180abdc6d: add rdx, rdi
    rdx = v11849;

    // 0x180abdc70: sub rax, rdi
    rax = v11859;

    // 0x180abdc77: add rax, rdx
    rax = v11871;

    // 0x180abdc8e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7985;

    // 0x180abdc95: sub rdi, rax
    rdi = t436;

    // 0x180abdca2: add rdi, rdx
    rdi = t437;

    // 0x180abdca5: mov rsi, rcx
    rsi = v11576;

    // 0x180abdca8: imul rsi, rdi
    rsi = t438;

    // 0x180abdcac: mov r8, qword ptr [rbp - 0x168]
    r8 = v8011;

    // 0x180abdcb3: sub r8, rsi
    r8 = t439;

    // 0x180abdcb6: sub r8, rax
    r8 = t440;

    // 0x180abdcb9: add r8, rdx
    r8 = t441;

    // 0x180abdcc0: sub rdi, r8
    rdi = v11931;

    // 0x180abdcc3: sub rdi, rsi
    rdi = t442;

    // 0x180abdcc6: add rsi, rax
    rsi = t443;

    // 0x180abdcc9: add rsi, r8
    rsi = v11991;

    // 0x180abdcd6: add rax, rsi
    rax = t444;

    // 0x180abdcd9: mov r8, qword ptr [rbp - 0x10]
    r8 = v11668;

    // 0x180abdce1: add rax, rdi
    rax = v12009;

    // 0x180abdce8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8024;

    // 0x180abdcef: mov rax, qword ptr [rbp - 0x170]
    rax = v8050;

    // 0x180abdcf6: sub rdx, rax
    rdx = t445;

    // 0x180abdcf9: imul rcx, rdx
    rcx = t446;

    // 0x180abdcfd: mov rsi, r15
    rsi = v11540;

    // 0x180abdd03: add rax, rcx
    rax = t447;

    // 0x180abdd06: sub rsi, rcx
    rsi = t448;

    // 0x180abdd09: sub rdx, rcx
    rdx = t449;

    // 0x180abdd10: add rax, rsi
    rax = v12068;

    // 0x180abdd13: sub rdx, rsi
    rdx = v12084;

    // 0x180abdd1a: add rdx, rax
    rdx = v12096;

    // 0x180abdd2e: mov rax, qword ptr [rbp - 0x138]
    rax = v8872;

    // 0x180abdd46: mov rsi, rax
    rsi = v12146;

    // 0x180abdd4c: mov rdi, rax
    rdi = v12157;

    // 0x180abdd56: add rsi, rdx
    rsi = v12158;

    // 0x180abdd59: mov r15, qword ptr [rbp - 0x40]
    r15 = v7134;

    // 0x180abdd5d: mov rax, qword ptr [rbp - 0x50]
    rax = v8091;

    // 0x180abdd61: sub r15, rax
    r15 = v12176;

    // 0x180abdd6c: add rax, r15
    rax = v12199;

    // 0x180abdd7d: mov rax, rcx
    rax = v12139;

    // 0x180abdd83: add rax, rdi
    rax = v12162;

    // 0x180abdd89: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10357;

    // 0x180abddd0: mov r10, rax
    r10 = v12231;

    // 0x180abdec1: sub r11, qword ptr [rbp - 0x50]
    r11 = v12707;

    // 0x180abded5: mov r11, qword ptr [rbp - 0x38]
    r11 = v9085;

    // 0x180abded9: mov r8, r11
    r8 = v12775;

    // 0x180abdedf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8063;

    // 0x180abdee3: mov rbx, rcx
    rbx = v12786;

    // 0x180abdee6: and rbx, rax
    rbx = t450;

    // 0x180abdee9: mov r10, rcx
    r10 = v12786;

    // 0x180abdeec: shr r10, 0x1b
    r10 = t451;

    // 0x180abdef0: and r10, rax
    r10 = t452;

    // 0x180abdefa: shr rcx, 0x36
    rcx = t453;

    // 0x180abdf06: mov rcx, r8
    rcx = v12779;

    // 0x180abdf11: mov r9, rcx
    r9 = v12855;

    // 0x180abdf18: add r9, r8
    r9 = v12851;

    // 0x180abdf1f: mov r14, r11
    r14 = v12820;

    // 0x180abdf26: mov rdi, r14
    rdi = v12882;

    // 0x180abdf2d: add rdi, r9
    rdi = v12868;

    // 0x180abdf4a: add rdi, rax
    rdi = v12919;

    // 0x180abdf4d: mov rdx, rdi
    rdx = v12921;

    // 0x180abdf50: mov r15, qword ptr [rbp - 0x178]
    r15 = v8076;

    // 0x180abdf57: and rdx, r15
    rdx = t454;

    // 0x180abdf5a: add rdx, rdx
    rdx = t455;

    // 0x180abdf5d: mov r13, rdi
    r13 = v12921;

    // 0x180abdf60: add rdi, r15
    rdi = t456;

    // 0x180abdf63: mov r12, rdi
    r12 = v12950;

    // 0x180abdf66: sub rdi, rdx
    rdi = t457;

    // 0x180abdf69: mov rax, qword ptr [rbp - 0x38]
    rax = v9085;

    // 0x180abdf74: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12737;

    // 0x180abdf78: imul rdx, qword ptr [rbp - 0x48]
    rdx = v12981;

    // 0x180abdf81: mov r11, qword ptr [rbp - 0x40]
    r11 = v12180;

    // 0x180abdf8c: imul r11, qword ptr [rbp - 0x58]
    r11 = t458;

    // 0x180abdf91: mov rax, qword ptr [rbp - 0x50]
    rax = v12203;

    // 0x180abdf95: add rax, rdx
    rax = v12983;

    // 0x180abdf98: add rax, r11
    rax = t459;

    // 0x180abdfac: and r12, rax
    r12 = t460;

    // 0x180abdfaf: mov rax, r15
    rax = v12931;

    // 0x180abdfb2: shr rax, 0x24
    rax = t461;

    // 0x180abdfba: mov rdx, rsi
    rdx = v12912;

    // 0x180abdfd1: mov r8, qword ptr [rbp - 0x78]
    r8 = v12834;

    // 0x180abdfe4: mov r9, qword ptr [rbp - 0x180]
    r9 = v7511;

    // 0x180abdfeb: mov r10, qword ptr [rbp - 0x68]
    r10 = v11509;

    // 0x180abdff2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11692;

    // 0x180abdffd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11891;

    // 0x180abe00a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12023;

    // 0x180abe01a: shr r15, 0x23
    r15 = t462;

    // 0x180abe01e: mov rcx, r13
    rcx = v13054;

    // 0x180abe03f: and ecx, r15d
    rcx = t463;

    // 0x180abe045: adc eax, dword ptr [rbp - 0x60]
    rax = t464;

    // 0x180abe048: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12116;

    // 0x180abe056: add eax, edx
    rax = t464;

    // 0x180abe062: and rdi, rdx
    rdi = t465;

    // 0x180abe068: sbb eax, ecx
    rax = t466;

    // 0x180abe06a: sub rdi, qword ptr [rbp - 0x50]
    rdi = v13339;

    // 0x180abe06e: shl rax, 0x24
    rax = t467;

    // 0x180abe072: add rdi, rax
    rdi = t468;

    // 0x180abe075: sub rdi, qword ptr [rbp - 0x30]
    rdi = t469;

    // 0x180abe079: sub rdi, r11
    rdi = t470;

    // 0x180abe07c: mov rax, qword ptr [rbp - 0x40]
    rax = v13000;

    // 0x180abe080: sub rax, r11
    rax = t471;

    // 0x180abe083: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10901;

    // 0x180abe08e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13033;

    // 0x180abe092: add rcx, rdi
    rcx = v13418;

    // 0x180abe095: sub rax, rdi
    rax = v13404;

    // 0x180abe09d: add rax, rcx
    rax = v13420;

    // 0x180abe0a7: mov rax, qword ptr [rbp - 0x188]
    rax = v7904;

    // 0x180abe0b5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10820;

    // 0x180abe0bc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11288;

    // 0x180abe0c0: sub rdx, rcx
    rdx = t472;

    // 0x180abe0cd: add rax, rdx
    rax = t473;

    // 0x180abe0d8: add rax, rcx
    rax = v13472;

    // 0x180abe0e5: sub rcx, rax
    rcx = t474;

    // 0x180abe0f0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11385;

    // 0x180abe0f4: sub rdx, rax
    rdx = t475;

    // 0x180abe0f7: sub rdx, rcx
    rdx = v13522;

    // 0x180abe0fa: mov rsi, rdx
    rsi = v13530;

    // 0x180abe107: add rdx, rsi
    rdx = t476;

    // 0x180abe10a: add rax, qword ptr [rbp - 0xd8]
    rax = t477;

    // 0x180abe111: add rax, rcx
    rax = v13550;

    // 0x180abe11e: add rcx, rax
    rcx = t478;

    // 0x180abe121: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7789;

    // 0x180abe12c: add rcx, rdx
    rcx = v13568;

    // 0x180abe140: imul rcx, qword ptr [rbp - 0x80]
    rcx = t479;

    // 0x180abe14f: add rax, rcx
    rax = t480;

    // 0x180abe152: imul rax, qword ptr [rbp - 0x48]
    rax = v13609;

    // 0x180abe157: sub rcx, rax
    rcx = t481;

    // 0x180abe164: add rdx, rcx
    rdx = t482;

    // 0x180abe167: imul rdx, qword ptr [rbp - 0x58]
    rdx = t483;

    // 0x180abe16c: sub rcx, rdx
    rcx = t484;

    // 0x180abe179: add rsi, rcx
    rsi = t485;

    // 0x180abe180: sub rcx, rsi
    rcx = v13643;

    // 0x180abe18d: add rdi, rcx
    rdi = t486;

    // 0x180abe195: sub rcx, rdi
    rcx = v13665;

    // 0x180abe1a2: add r8, rcx
    r8 = t487;

    // 0x180abe1a9: add rax, qword ptr [rbp - 0x190]
    rax = t488;

    // 0x180abe1b0: add rax, rdx
    rax = t489;

    // 0x180abe1b3: add rax, rsi
    rax = v13717;

    // 0x180abe1b6: add rax, rdi
    rax = v13725;

    // 0x180abe1b9: add rax, r8
    rax = v13733;

    // 0x180abe1c6: add rcx, rax
    rcx = t490;

    // 0x180abe1c9: add rcx, r10
    rcx = t491;

    // 0x180abe1cc: mov r12, r9
    r12 = v13170;

    // 0x180abe1d6: pop rbp
    rbp = v6644;

    // 0x1803dea46: mov rsp, r12
    rsp = v13767;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13185;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13198;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13219;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6073;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13316;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6192;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6328;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6353;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13440;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13459;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dea56: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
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
    *(uint8_t*)0x7fff001fee7f = t499;
    *(uint8_t*)0x7fff001fee7e = t500;
    *(uint8_t*)0x7fff001fee7d = t501;
    *(uint8_t*)0x7fff001fee7c = t502;
    *(uint8_t*)0x7fff001fee7b = t503;
    *(uint8_t*)0x7fff001fee7a = t504;
    *(uint8_t*)0x7fff001fee79 = t505;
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
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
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
    *(uint8_t*)0x7fff001feebf = t513;
    *(uint8_t*)0x7fff001feebe = t514;
    *(uint8_t*)0x7fff001feebd = t515;
    *(uint8_t*)0x7fff001feebc = t516;
    *(uint8_t*)0x7fff001feebb = t517;
    *(uint8_t*)0x7fff001feeba = t518;
    *(uint8_t*)0x7fff001feeb9 = t519;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t520;
    *(uint8_t*)0x7fff001feec6 = t521;
    *(uint8_t*)0x7fff001feec5 = t522;
    *(uint8_t*)0x7fff001feec4 = t523;
    *(uint8_t*)0x7fff001feec3 = t524;
    *(uint8_t*)0x7fff001feec2 = t525;
    *(uint8_t*)0x7fff001feec1 = t526;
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
    *(uint8_t*)0x7fff001feee7 = t527;
    *(uint8_t*)0x7fff001feee6 = t528;
    *(uint8_t*)0x7fff001feee5 = t529;
    *(uint8_t*)0x7fff001feee4 = t530;
    *(uint8_t*)0x7fff001feee3 = t531;
    *(uint8_t*)0x7fff001feee2 = t532;
    *(uint8_t*)0x7fff001feee1 = t533;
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
    *(uint8_t*)0x7fff001feeff = t534;
    *(uint8_t*)0x7fff001feefe = t535;
    *(uint8_t*)0x7fff001feefd = t536;
    *(uint8_t*)0x7fff001feefc = t537;
    *(uint8_t*)0x7fff001feefb = t538;
    *(uint8_t*)0x7fff001feefa = t539;
    *(uint8_t*)0x7fff001feef9 = t540;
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
    *(uint8_t*)0x7fff001fef0f = t541;
    *(uint8_t*)0x7fff001fef0e = t542;
    *(uint8_t*)0x7fff001fef0d = t543;
    *(uint8_t*)0x7fff001fef0c = t544;
    *(uint8_t*)0x7fff001fef0b = t545;
    *(uint8_t*)0x7fff001fef0a = t546;
    *(uint8_t*)0x7fff001fef09 = t547;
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
    *(uint8_t*)0x7fff001fef37 = t548;
    *(uint8_t*)0x7fff001fef36 = t549;
    *(uint8_t*)0x7fff001fef35 = t550;
    *(uint8_t*)0x7fff001fef34 = t551;
    *(uint8_t*)0x7fff001fef33 = t552;
    *(uint8_t*)0x7fff001fef32 = t553;
    *(uint8_t*)0x7fff001fef31 = t554;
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
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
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
    *(uint8_t*)0x7fff001fef7f = t562;
    *(uint8_t*)0x7fff001fef7e = t563;
    *(uint8_t*)0x7fff001fef7d = t564;
    *(uint8_t*)0x7fff001fef7c = t565;
    *(uint8_t*)0x7fff001fef7b = t566;
    *(uint8_t*)0x7fff001fef7a = t567;
    *(uint8_t*)0x7fff001fef79 = t568;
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
    *(uint8_t*)0x7fff001fefbf = t569;
    *(uint8_t*)0x7fff001fefbe = t570;
    *(uint8_t*)0x7fff001fefbd = t571;
    *(uint8_t*)0x7fff001fefbc = t572;
    *(uint8_t*)0x7fff001fefbb = t573;
    *(uint8_t*)0x7fff001fefba = t574;
    *(uint8_t*)0x7fff001fefb9 = t575;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ff110: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180096ef2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180096f00: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180096f15: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9a;
    *(uint8_t*)0x7fff001fefe6 = 0x2b;
    *(uint8_t*)0x7fff001fefe5 = 0xdd;
    *(uint8_t*)0x7fff001fefe4 = 0xee;
    *(uint8_t*)0x7fff001fefe3 = 0x9a;
    *(uint8_t*)0x7fff001fefe2 = 0xcd;
    *(uint8_t*)0x7fff001fefe1 = 0xb4;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18143231e: push rbp
    *(uint8_t*)0x7fff001fee37 = t569;
    *(uint8_t*)0x7fff001fee36 = t570;
    *(uint8_t*)0x7fff001fee35 = t571;
    *(uint8_t*)0x7fff001fee34 = t572;
    *(uint8_t*)0x7fff001fee33 = t573;
    *(uint8_t*)0x7fff001fee32 = t574;
    *(uint8_t*)0x7fff001fee31 = t575;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181432339: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x181432347: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdf082b4881c65273;

    // 0x18143235b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdf082b4881c65274;

    // 0x181432390: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x1814323a0: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3be1ded56fbe911a;

    // 0x1814323a6: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1814323e3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2979;

    // 0x181432404: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3017;

    // 0x181432425: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3055;

    // 0x181432446: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3093;

    // 0x18143246a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3133;

    // 0x1814324f8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t576;
    *(uint8_t*)0x7fff001fedee = t577;
    *(uint8_t*)0x7fff001feded = t578;
    *(uint8_t*)0x7fff001fedec = t579;
    *(uint8_t*)0x7fff001fedeb = t580;
    *(uint8_t*)0x7fff001fedea = t581;
    *(uint8_t*)0x7fff001fede9 = t582;
    *(uint64_t*)0x7fff001fede8 = v3292;

    // 0x181432538: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t583;
    *(uint8_t*)0x7fff001fedf6 = t584;
    *(uint8_t*)0x7fff001fedf5 = t585;
    *(uint8_t*)0x7fff001fedf4 = t586;
    *(uint8_t*)0x7fff001fedf3 = t587;
    *(uint8_t*)0x7fff001fedf2 = t588;
    *(uint8_t*)0x7fff001fedf1 = t589;
    *(uint64_t*)0x7fff001fedf0 = v3169;

    // 0x181432585: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3460;

    // 0x18143259d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3480;

    // 0x1814325ac: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3506;

    // 0x1814325b3: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v2851;

    // 0x1814325be: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3536;

    // 0x1814325ca: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3553;

    // 0x1814325d6: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3570;

    // 0x1814325e2: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3587;

    // 0x1814325ee: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3604;

    // 0x1814325f6: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3619;

    // 0x18143263a: cmp r15, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x181432641: and esi, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x181432652: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3be1ded56fbe9119;

    // 0x181432658: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3458;

    // 0x18143278b: and edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t592;

    // 0x18143278e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t593;
    *(uint8_t*)0x7fff001fedc6 = t594;
    *(uint8_t*)0x7fff001fedc5 = t595;
    *(uint8_t*)0x7fff001fedc4 = t596;
    *(uint8_t*)0x7fff001fedc3 = t597;
    *(uint8_t*)0x7fff001fedc2 = t598;
    *(uint8_t*)0x7fff001fedc1 = t599;
    *(uint64_t*)0x7fff001fedc0 = v4096;

    // 0x1814327c0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2c403da61b29af82;

    // 0x181432882: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4382;

    // 0x1814328a3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4425;

    // 0x1814328ab: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t600;
    *(uint8_t*)0x7fff001fed7e = t601;
    *(uint8_t*)0x7fff001fed7d = t602;
    *(uint8_t*)0x7fff001fed7c = t603;
    *(uint8_t*)0x7fff001fed7b = t604;
    *(uint8_t*)0x7fff001fed7a = t605;
    *(uint8_t*)0x7fff001fed79 = t606;
    *(uint64_t*)0x7fff001fed78 = v4438;

    // 0x1814328b6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t607;
    *(uint8_t*)0x7fff001fed76 = t608;
    *(uint8_t*)0x7fff001fed75 = t609;
    *(uint8_t*)0x7fff001fed74 = t610;
    *(uint8_t*)0x7fff001fed73 = t611;
    *(uint8_t*)0x7fff001fed72 = t612;
    *(uint8_t*)0x7fff001fed71 = t613;
    *(uint64_t*)0x7fff001fed70 = v4451;

    // 0x1814328c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t614;
    *(uint8_t*)0x7fff001fed66 = t615;
    *(uint8_t*)0x7fff001fed65 = t616;
    *(uint8_t*)0x7fff001fed64 = t617;
    *(uint8_t*)0x7fff001fed63 = t618;
    *(uint8_t*)0x7fff001fed62 = t619;
    *(uint8_t*)0x7fff001fed61 = t620;
    *(uint64_t*)0x7fff001fed60 = v4464;

    // 0x1814328d2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t621;
    *(uint8_t*)0x7fff001fed4e = t622;
    *(uint8_t*)0x7fff001fed4d = t623;
    *(uint8_t*)0x7fff001fed4c = t624;
    *(uint8_t*)0x7fff001fed4b = t625;
    *(uint8_t*)0x7fff001fed4a = t626;
    *(uint8_t*)0x7fff001fed49 = t627;
    *(uint64_t*)0x7fff001fed48 = v4477;

    // 0x1814328e0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t628;
    *(uint8_t*)0x7fff001fed36 = t629;
    *(uint8_t*)0x7fff001fed35 = t630;
    *(uint8_t*)0x7fff001fed34 = t631;
    *(uint8_t*)0x7fff001fed33 = t632;
    *(uint8_t*)0x7fff001fed32 = t633;
    *(uint8_t*)0x7fff001fed31 = t634;
    *(uint64_t*)0x7fff001fed30 = v4490;

    // 0x1814328ee: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t635;
    *(uint8_t*)0x7fff001feda6 = t636;
    *(uint8_t*)0x7fff001feda5 = t637;
    *(uint8_t*)0x7fff001feda4 = t638;
    *(uint8_t*)0x7fff001feda3 = t639;
    *(uint8_t*)0x7fff001feda2 = t640;
    *(uint8_t*)0x7fff001feda1 = t641;
    *(uint64_t*)0x7fff001feda0 = v4503;

    // 0x1814328fc: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4516;

    // 0x18143290a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t642;
    *(uint8_t*)0x7fff001fed2e = t643;
    *(uint8_t*)0x7fff001fed2d = t644;
    *(uint8_t*)0x7fff001fed2c = t645;
    *(uint8_t*)0x7fff001fed2b = t646;
    *(uint8_t*)0x7fff001fed2a = t647;
    *(uint8_t*)0x7fff001fed29 = t648;
    *(uint64_t*)0x7fff001fed28 = v4529;

    // 0x181432918: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t649;
    *(uint8_t*)0x7fff001fed5e = t650;
    *(uint8_t*)0x7fff001fed5d = t651;
    *(uint8_t*)0x7fff001fed5c = t652;
    *(uint8_t*)0x7fff001fed5b = t653;
    *(uint8_t*)0x7fff001fed5a = t654;
    *(uint8_t*)0x7fff001fed59 = t655;
    *(uint64_t*)0x7fff001fed58 = v4542;

    // 0x181432926: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t656;
    *(uint8_t*)0x7fff001fedee = t657;
    *(uint8_t*)0x7fff001feded = t658;
    *(uint8_t*)0x7fff001fedec = t659;
    *(uint8_t*)0x7fff001fedeb = t660;
    *(uint8_t*)0x7fff001fedea = t661;
    *(uint8_t*)0x7fff001fede9 = t662;
    *(uint64_t*)0x7fff001fede8 = v4555;

    // 0x181432931: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4568;

    // 0x181432948: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4585;

    // 0x18143295d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4604;

    // 0x181432965: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001fed97 = t642;
    *(uint8_t*)0x7fff001fed96 = t643;
    *(uint8_t*)0x7fff001fed95 = t644;
    *(uint8_t*)0x7fff001fed94 = t645;
    *(uint8_t*)0x7fff001fed93 = t646;
    *(uint8_t*)0x7fff001fed92 = t647;
    *(uint8_t*)0x7fff001fed91 = t648;
    *(uint64_t*)0x7fff001fed90 = v4529;

    // 0x181432979: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v4306;

    // 0x1814329a0: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fed90 = v4685;

    // 0x1814329c4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xce8a40fb28f1ecaa;

    // 0x1814329d8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4746;

    // 0x181432a0b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4815;

    // 0x181432a1b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t663;
    *(uint8_t*)0x7fff001fed8e = t664;
    *(uint8_t*)0x7fff001fed8d = t665;
    *(uint8_t*)0x7fff001fed8c = t666;
    *(uint8_t*)0x7fff001fed8b = t667;
    *(uint8_t*)0x7fff001fed8a = t668;
    *(uint8_t*)0x7fff001fed89 = t669;
    *(uint64_t*)0x7fff001fed88 = v4414;

    // 0x181432b4b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5181;

    // 0x181432b90: mov word ptr [r11 + r10], cx
    *(uint16_t*)0x7fff001fed90 = 0x0;

    // 0x181432bdc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t670;
    *(uint8_t*)0x7fff001fedd6 = t671;
    *(uint8_t*)0x7fff001fedd5 = t672;
    *(uint8_t*)0x7fff001fedd4 = t673;
    *(uint8_t*)0x7fff001fedd3 = t674;
    *(uint8_t*)0x7fff001fedd2 = t675;
    *(uint8_t*)0x7fff001fedd1 = t676;
    *(uint64_t*)0x7fff001fedd0 = v5362;

    // 0x181432c37: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v5370;

    // 0x181432c3a: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t684;
    *(uint8_t*)0x7fff001fee7e = t685;
    *(uint8_t*)0x7fff001fee7d = t686;
    *(uint8_t*)0x7fff001fee7c = t687;
    *(uint8_t*)0x7fff001fee7b = t688;
    *(uint8_t*)0x7fff001fee7a = t689;
    *(uint8_t*)0x7fff001fee79 = t690;
    *(uint64_t*)0x7fff001fee78 = v5457;

    // 0x181432c5a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5519;

    // 0x181432c5e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5265;

    // 0x181432c69: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t691;
    *(uint8_t*)0x7fff001feebe = t692;
    *(uint8_t*)0x7fff001feebd = t693;
    *(uint8_t*)0x7fff001feebc = t694;
    *(uint8_t*)0x7fff001feebb = t695;
    *(uint8_t*)0x7fff001feeba = t696;
    *(uint8_t*)0x7fff001feeb9 = t697;
    *(uint64_t*)0x7fff001feeb8 = v5552;

    // 0x181432c8d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5598;

    // 0x181432ce1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t698;
    *(uint8_t*)0x7fff001fee1e = t699;
    *(uint8_t*)0x7fff001fee1d = t700;
    *(uint8_t*)0x7fff001fee1c = t701;
    *(uint8_t*)0x7fff001fee1b = t702;
    *(uint8_t*)0x7fff001fee1a = t703;
    *(uint8_t*)0x7fff001fee19 = t704;
    *(uint64_t*)0x7fff001fee18 = v5667;

    // 0x181432d05: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5714;

    // 0x181432d79: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t705;
    *(uint8_t*)0x7fff001fedce = t706;
    *(uint8_t*)0x7fff001fedcd = t707;
    *(uint8_t*)0x7fff001fedcc = t708;
    *(uint8_t*)0x7fff001fedcb = t709;
    *(uint8_t*)0x7fff001fedca = t710;
    *(uint8_t*)0x7fff001fedc9 = t711;
    *(uint64_t*)0x7fff001fedc8 = v5825;

    // 0x181432d88: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5852;

    // 0x181432d90: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t712;
    *(uint8_t*)0x7fff001fedbe = t713;
    *(uint8_t*)0x7fff001fedbd = t714;
    *(uint8_t*)0x7fff001fedbc = t715;
    *(uint8_t*)0x7fff001fedbb = t716;
    *(uint8_t*)0x7fff001fedba = t717;
    *(uint8_t*)0x7fff001fedb9 = t718;
    *(uint64_t*)0x7fff001fedb8 = v5867;

    // 0x181432da5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5896;

    // 0x181432e0e: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t719;
    *(uint8_t*)0x7fff001feec6 = t720;
    *(uint8_t*)0x7fff001feec5 = t721;
    *(uint8_t*)0x7fff001feec4 = t722;
    *(uint8_t*)0x7fff001feec3 = t723;
    *(uint8_t*)0x7fff001feec2 = t724;
    *(uint8_t*)0x7fff001feec1 = t725;
    *(uint64_t*)0x7fff001feec0 = v5996;

    // 0x181432e52: mov qword ptr [r10 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t726;
    *(uint8_t*)0x7fff001feee6 = t727;
    *(uint8_t*)0x7fff001feee5 = t728;
    *(uint8_t*)0x7fff001feee4 = t729;
    *(uint8_t*)0x7fff001feee3 = t730;
    *(uint8_t*)0x7fff001feee2 = t731;
    *(uint8_t*)0x7fff001feee1 = t732;
    *(uint64_t*)0x7fff001feee0 = v6073;

    // 0x181432e72: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t733;
    *(uint8_t*)0x7fff001fef0e = t734;
    *(uint8_t*)0x7fff001fef0d = t735;
    *(uint8_t*)0x7fff001fef0c = t736;
    *(uint8_t*)0x7fff001fef0b = t737;
    *(uint8_t*)0x7fff001fef0a = t738;
    *(uint8_t*)0x7fff001fef09 = t739;
    *(uint64_t*)0x7fff001fef08 = v6108;

    // 0x181432ebd: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t740;
    *(uint8_t*)0x7fff001fef36 = t741;
    *(uint8_t*)0x7fff001fef35 = t742;
    *(uint8_t*)0x7fff001fef34 = t743;
    *(uint8_t*)0x7fff001fef33 = t744;
    *(uint8_t*)0x7fff001fef32 = t745;
    *(uint8_t*)0x7fff001fef31 = t746;
    *(uint64_t*)0x7fff001fef30 = v6192;

    // 0x181432f48: mov qword ptr [r13 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v6328;

    // 0x181432f60: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t754;
    *(uint8_t*)0x7fff001fef7e = t755;
    *(uint8_t*)0x7fff001fef7d = t756;
    *(uint8_t*)0x7fff001fef7c = t757;
    *(uint8_t*)0x7fff001fef7b = t758;
    *(uint8_t*)0x7fff001fef7a = t759;
    *(uint8_t*)0x7fff001fef79 = t760;
    *(uint64_t*)0x7fff001fef78 = v6353;

    // 0x181432f7d: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6388;

    // 0x181432fbf: mov qword ptr [r13 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t761;
    *(uint8_t*)0x7fff001fefbe = t762;
    *(uint8_t*)0x7fff001fefbd = t763;
    *(uint8_t*)0x7fff001fefbc = t764;
    *(uint8_t*)0x7fff001fefbb = t765;
    *(uint8_t*)0x7fff001fefba = t766;
    *(uint8_t*)0x7fff001fefb9 = t767;
    *(uint64_t*)0x7fff001fefb8 = v6468;

    // 0x181432fdf: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6507;

    // 0x180abcb88: push rbp
    *(uint8_t*)0x7fff001fee37 = t768;
    *(uint8_t*)0x7fff001fee36 = t769;
    *(uint8_t*)0x7fff001fee35 = t770;
    *(uint8_t*)0x7fff001fee34 = t771;
    *(uint8_t*)0x7fff001fee33 = t772;
    *(uint8_t*)0x7fff001fee32 = t773;
    *(uint8_t*)0x7fff001fee31 = t774;
    *(uint64_t*)0x7fff001fee30 = v6644;

    // 0x180abcbbf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x39859db6110b4b2b;

    // 0x180abcbd2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x39859db6110b4b2c;

    // 0x180abcbdb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6717;

    // 0x180abcbe9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6673;

    // 0x180abcbf0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6747;

    // 0x180abcc18: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xedb8e1555c55efd1;

    // 0x180abcc2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaba3dbfc83c2bbe0;

    // 0x180abccc8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t775;
    *(uint8_t*)0x7fff001fedde = t776;
    *(uint8_t*)0x7fff001feddd = t777;
    *(uint8_t*)0x7fff001feddc = t778;
    *(uint8_t*)0x7fff001feddb = t779;
    *(uint8_t*)0x7fff001fedda = t780;
    *(uint8_t*)0x7fff001fedd9 = t781;
    *(uint64_t*)0x7fff001fedd8 = v6884;

    // 0x180abcd1c: cmp r11, rcx
    *(bytes<0>*)<sym> = t782;

    // 0x180abcd56: and r13d, ebx
    *(bytes<0>*)<sym> = t783;

    // 0x180abcd59: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v7173;

    // 0x180abcda0: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7262;

    // 0x180abcdb1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7134;

    // 0x180abcdda: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x16;
    *(uint8_t*)0x7fff001fecde = 0xfd;
    *(uint8_t*)0x7fff001fecdd = 0x2f;
    *(uint8_t*)0x7fff001fecdc = 0x5b;
    *(uint8_t*)0x7fff001fecdb = 0xe2;
    *(uint8_t*)0x7fff001fecda = 0x82;
    *(uint8_t*)0x7fff001fecd9 = 0x18;
    *(uint64_t*)0x7fff001fecd8 = v7249;

    // 0x180abce13: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x55;
    *(uint8_t*)0x7fff001fecf6 = 0x77;
    *(uint8_t*)0x7fff001fecf5 = 0x9a;
    *(uint8_t*)0x7fff001fecf4 = 0x6c;
    *(uint8_t*)0x7fff001fecf3 = 0x35;
    *(uint8_t*)0x7fff001fecf2 = 0x8b;
    *(uint8_t*)0x7fff001fecf1 = 0x72;
    *(uint64_t*)0x7fff001fecf0 = v7404;

    // 0x180abce36: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7456;

    // 0x180abceda: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t791;
    *(uint8_t*)0x7fff001fecee = t792;
    *(uint8_t*)0x7fff001feced = t793;
    *(uint8_t*)0x7fff001fecec = t794;
    *(uint8_t*)0x7fff001feceb = t795;
    *(uint8_t*)0x7fff001fecea = t796;
    *(uint8_t*)0x7fff001fece9 = t797;
    *(uint64_t*)0x7fff001fece8 = v7569;

    // 0x180abcf36: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x180abcf3d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6835;

    // 0x180abcf51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7789;

    // 0x180abcf5c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7807;

    // 0x180abcfa2: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v7511;

    // 0x180abcfb1: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t798;
    *(uint8_t*)0x7fff001fecae = t799;
    *(uint8_t*)0x7fff001fecad = t800;
    *(uint8_t*)0x7fff001fecac = t801;
    *(uint8_t*)0x7fff001fecab = t802;
    *(uint8_t*)0x7fff001fecaa = t803;
    *(uint8_t*)0x7fff001feca9 = t804;
    *(uint64_t*)0x7fff001feca8 = v7904;

    // 0x180abcfcb: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t805;
    *(uint8_t*)0x7fff001feca6 = t806;
    *(uint8_t*)0x7fff001feca5 = t807;
    *(uint8_t*)0x7fff001feca4 = t808;
    *(uint8_t*)0x7fff001feca3 = t809;
    *(uint8_t*)0x7fff001feca2 = t810;
    *(uint8_t*)0x7fff001feca1 = t811;
    *(uint64_t*)0x7fff001feca0 = v7925;

    // 0x180abcfde: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t812;
    *(uint8_t*)0x7fff001fed5e = t813;
    *(uint8_t*)0x7fff001fed5d = t814;
    *(uint8_t*)0x7fff001fed5c = t815;
    *(uint8_t*)0x7fff001fed5b = t816;
    *(uint8_t*)0x7fff001fed5a = t817;
    *(uint8_t*)0x7fff001fed59 = t818;
    *(uint64_t*)0x7fff001fed58 = v7946;

    // 0x180abcfe9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t819;
    *(uint8_t*)0x7fff001fedae = t820;
    *(uint8_t*)0x7fff001fedad = t821;
    *(uint8_t*)0x7fff001fedac = t822;
    *(uint8_t*)0x7fff001fedab = t823;
    *(uint8_t*)0x7fff001fedaa = t824;
    *(uint8_t*)0x7fff001feda9 = t825;
    *(uint64_t*)0x7fff001feda8 = v7959;

    // 0x180abcff4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t826;
    *(uint8_t*)0x7fff001feda6 = t827;
    *(uint8_t*)0x7fff001feda5 = t828;
    *(uint8_t*)0x7fff001feda4 = t829;
    *(uint8_t*)0x7fff001feda3 = t830;
    *(uint8_t*)0x7fff001feda2 = t831;
    *(uint8_t*)0x7fff001feda1 = t832;
    *(uint64_t*)0x7fff001feda0 = v7972;

    // 0x180abd002: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t833;
    *(uint8_t*)0x7fff001fecd6 = t834;
    *(uint8_t*)0x7fff001fecd5 = t835;
    *(uint8_t*)0x7fff001fecd4 = t836;
    *(uint8_t*)0x7fff001fecd3 = t837;
    *(uint8_t*)0x7fff001fecd2 = t838;
    *(uint8_t*)0x7fff001fecd1 = t839;
    *(uint64_t*)0x7fff001fecd0 = v7985;

    // 0x180abd010: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t840;
    *(uint8_t*)0x7fff001fece6 = t841;
    *(uint8_t*)0x7fff001fece5 = t842;
    *(uint8_t*)0x7fff001fece4 = t843;
    *(uint8_t*)0x7fff001fece3 = t844;
    *(uint8_t*)0x7fff001fece2 = t845;
    *(uint8_t*)0x7fff001fece1 = t846;
    *(uint64_t*)0x7fff001fece0 = v7998;

    // 0x180abd01e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t847;
    *(uint8_t*)0x7fff001fecce = t848;
    *(uint8_t*)0x7fff001feccd = t849;
    *(uint8_t*)0x7fff001feccc = t850;
    *(uint8_t*)0x7fff001feccb = t851;
    *(uint8_t*)0x7fff001fecca = t852;
    *(uint8_t*)0x7fff001fecc9 = t853;
    *(uint64_t*)0x7fff001fecc8 = v8011;

    // 0x180abd02c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t854;
    *(uint8_t*)0x7fff001fed96 = t855;
    *(uint8_t*)0x7fff001fed95 = t856;
    *(uint8_t*)0x7fff001fed94 = t857;
    *(uint8_t*)0x7fff001fed93 = t858;
    *(uint8_t*)0x7fff001fed92 = t859;
    *(uint8_t*)0x7fff001fed91 = t860;
    *(uint64_t*)0x7fff001fed90 = v8024;

    // 0x180abd03a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t861;
    *(uint8_t*)0x7fff001fee1e = t862;
    *(uint8_t*)0x7fff001fee1d = t863;
    *(uint8_t*)0x7fff001fee1c = t864;
    *(uint8_t*)0x7fff001fee1b = t865;
    *(uint8_t*)0x7fff001fee1a = t866;
    *(uint8_t*)0x7fff001fee19 = t867;
    *(uint64_t*)0x7fff001fee18 = v8037;

    // 0x180abd045: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v8050;

    // 0x180abd053: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t868;
    *(uint8_t*)0x7fff001fedbe = t869;
    *(uint8_t*)0x7fff001fedbd = t870;
    *(uint8_t*)0x7fff001fedbc = t871;
    *(uint8_t*)0x7fff001fedbb = t872;
    *(uint8_t*)0x7fff001fedba = t873;
    *(uint8_t*)0x7fff001fedb9 = t874;
    *(uint64_t*)0x7fff001fedb8 = v8063;

    // 0x180abd05e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t875;
    *(uint8_t*)0x7fff001fecbe = t876;
    *(uint8_t*)0x7fff001fecbd = t877;
    *(uint8_t*)0x7fff001fecbc = t878;
    *(uint8_t*)0x7fff001fecbb = t879;
    *(uint8_t*)0x7fff001fecba = t880;
    *(uint8_t*)0x7fff001fecb9 = t881;
    *(uint64_t*)0x7fff001fecb8 = v8076;

    // 0x180abd074: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8091;

    // 0x180abd0ab: lea edi, [rsi + 8]
    *(bytes<0>*)<sym> = t882;

    // 0x180abd0b3: and edi, eax
    *(bytes<0>*)<sym> = t883;

    // 0x180abd0b8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t884;
    *(uint8_t*)0x7fff001fed76 = t885;
    *(uint8_t*)0x7fff001fed75 = t886;
    *(uint8_t*)0x7fff001fed74 = t887;
    *(uint8_t*)0x7fff001fed73 = t888;
    *(uint8_t*)0x7fff001fed72 = t889;
    *(uint8_t*)0x7fff001fed71 = t890;
    *(uint64_t*)0x7fff001fed70 = v6671;

    // 0x180abd0c5: cmp edi, 8
    *(bytes<0>*)<sym> = t891;

    // 0x180abd0cb: add r11d, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x180abd0df: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t893;

    // 0x180abd0ea: and r15d, ebx
    *(bytes<0>*)<sym> = t894;

    // 0x180abd0ed: add r15d, esi
    *(bytes<0>*)<sym> = t895;

    // 0x180abd110: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xedb8e1555c55efd2;

    // 0x180abd125: mov word ptr [rbp - 0x20], si
    *(uint16_t*)0x7fff001fee10 = 0x0;

    // 0x180abd1d2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8495;

    // 0x180abd1e0: mov qword ptr [r8 + rdi], rax
    *(uint64_t*)0x7fff001fed80 = v8495;

    // 0x180abd232: mov qword ptr [r8 + rdi], rbx
    *(uint64_t*)0x7fff001fed80 = v8587;

    // 0x180abd279: mov dword ptr [r11 + rbx], edi
    *(uint32_t*)0x7fff001fed80 = 0xe61d2a7e;

    // 0x180abd292: cmp edi, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abd2ac: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abd305: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8872;

    // 0x180abd356: cmp r15, rdi
    *(bytes<0>*)<sym> = v8938;

    // 0x180abd3a8: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9085;

    // 0x180abd42c: mov qword ptr [r11 + r10], rdi
    *(uint8_t*)0x7fff001fed87 = t896;
    *(uint8_t*)0x7fff001fed86 = t897;
    *(uint8_t*)0x7fff001fed85 = t898;
    *(uint8_t*)0x7fff001fed84 = t899;
    *(uint8_t*)0x7fff001fed83 = t900;
    *(uint8_t*)0x7fff001fed82 = t901;
    *(uint8_t*)0x7fff001fed81 = t902;
    *(uint64_t*)0x7fff001fed80 = v9242;

    // 0x180abd480: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8312;

    // 0x180abd4d6: mov qword ptr [rdi + r10], r8
    *(uint64_t*)0x7fff001fed80 = v9449;

    // 0x180abd597: mov word ptr [rsi + r8], ax
    *(uint16_t*)0x7fff001fed80 = 0x0;

    // 0x180abd5c9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t903;
    *(uint8_t*)0x7fff001fee26 = t904;
    *(uint8_t*)0x7fff001fee25 = t905;
    *(uint8_t*)0x7fff001fee24 = t906;
    *(uint8_t*)0x7fff001fee23 = t907;
    *(uint8_t*)0x7fff001fee22 = t908;
    *(uint8_t*)0x7fff001fee21 = t909;
    *(uint64_t*)0x7fff001fee20 = v9723;

    // 0x180abd5ea: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t910;
    *(uint8_t*)0x7fff001fee0e = t911;
    *(uint8_t*)0x7fff001fee0d = t912;
    *(uint8_t*)0x7fff001fee0c = t913;
    *(uint8_t*)0x7fff001fee0b = t914;
    *(uint8_t*)0x7fff001fee0a = t915;
    *(uint8_t*)0x7fff001fee09 = t916;
    *(uint64_t*)0x7fff001fee08 = v9761;

    // 0x180abd60b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t917;
    *(uint8_t*)0x7fff001fee16 = t918;
    *(uint8_t*)0x7fff001fee15 = t919;
    *(uint8_t*)0x7fff001fee14 = t920;
    *(uint8_t*)0x7fff001fee13 = t921;
    *(uint8_t*)0x7fff001fee12 = t922;
    *(uint8_t*)0x7fff001fee11 = t923;
    *(uint64_t*)0x7fff001fee10 = v9799;

    // 0x180abd62c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t924;
    *(uint8_t*)0x7fff001fee1e = t925;
    *(uint8_t*)0x7fff001fee1d = t926;
    *(uint8_t*)0x7fff001fee1c = t927;
    *(uint8_t*)0x7fff001fee1b = t928;
    *(uint8_t*)0x7fff001fee1a = t929;
    *(uint8_t*)0x7fff001fee19 = t930;
    *(uint64_t*)0x7fff001fee18 = v9837;

    // 0x180abd745: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0xf4;
    *(uint8_t*)0x7fff001fed55 = 0xfc;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0x6c;
    *(uint64_t*)0x7fff001fed50 = v9702;

    // 0x180abd785: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10170;

    // 0x180abd791: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10187;

    // 0x180abd79d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10204;

    // 0x180abd7a9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10221;

    // 0x180abd7b1: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10236;

    // 0x180abd7bc: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10251;

    // 0x180abd7c7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10266;

    // 0x180abd7d2: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10281;

    // 0x180abd7dd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10296;

    // 0x180abd7ec: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10315;

    // 0x180abd7f7: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10330;

    // 0x180abd810: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10357;

    // 0x180abd954: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10711;

    // 0x180abd99a: and r8d, r9d
    *(bytes<0>*)<sym> = t931;

    // 0x180abd9a7: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t932;
    *(uint8_t*)0x7fff001fed06 = t933;
    *(uint8_t*)0x7fff001fed05 = t934;
    *(uint8_t*)0x7fff001fed04 = t935;
    *(uint8_t*)0x7fff001fed03 = t936;
    *(uint8_t*)0x7fff001fed02 = t937;
    *(uint8_t*)0x7fff001fed01 = t938;
    *(uint64_t*)0x7fff001fed00 = v10820;

    // 0x180abd9ea: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10901;

    // 0x180abdac9: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xa2;
    *(uint8_t*)0x7fff001fee0e = 0xb8;
    *(uint8_t*)0x7fff001fee0d = 0xdd;
    *(uint8_t*)0x7fff001fee0c = 0x3e;
    *(uint8_t*)0x7fff001fee0b = 0x75;
    *(uint8_t*)0x7fff001fee0a = 0xad;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v11288;

    // 0x180abdb16: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t939;
    *(uint8_t*)0x7fff001fee16 = t940;
    *(uint8_t*)0x7fff001fee15 = t941;
    *(uint8_t*)0x7fff001fee14 = t942;
    *(uint8_t*)0x7fff001fee13 = t943;
    *(uint8_t*)0x7fff001fee12 = t944;
    *(uint8_t*)0x7fff001fee11 = t945;
    *(uint64_t*)0x7fff001fee10 = v11385;

    // 0x180abdb7e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t946;
    *(uint8_t*)0x7fff001fedce = t947;
    *(uint8_t*)0x7fff001fedcd = t948;
    *(uint8_t*)0x7fff001fedcc = t949;
    *(uint8_t*)0x7fff001fedcb = t950;
    *(uint8_t*)0x7fff001fedca = t951;
    *(uint8_t*)0x7fff001fedc9 = t952;
    *(uint64_t*)0x7fff001fedc8 = v11509;

    // 0x180abdba7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t953;
    *(uint8_t*)0x7fff001fedde = t954;
    *(uint8_t*)0x7fff001feddd = t955;
    *(uint8_t*)0x7fff001feddc = t956;
    *(uint8_t*)0x7fff001feddb = t957;
    *(uint8_t*)0x7fff001fedda = t958;
    *(uint8_t*)0x7fff001fedd9 = t959;
    *(uint64_t*)0x7fff001fedd8 = v10870;

    // 0x180abdbd2: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11230;

    // 0x180abdbdf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11650;

    // 0x180abdbe6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11668;

    // 0x180abdbf4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t960;
    *(uint8_t*)0x7fff001fedae = t961;
    *(uint8_t*)0x7fff001fedad = t962;
    *(uint8_t*)0x7fff001fedac = t963;
    *(uint8_t*)0x7fff001fedab = t964;
    *(uint8_t*)0x7fff001fedaa = t965;
    *(uint8_t*)0x7fff001feda9 = t966;
    *(uint64_t*)0x7fff001feda8 = v11692;

    // 0x180abdc12: and eax, r12d
    *(bytes<0>*)<sym> = t967;

    // 0x180abdc15: or eax, r11d
    *(bytes<0>*)<sym> = t968;

    // 0x180abdc7a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t969;
    *(uint8_t*)0x7fff001feda6 = t970;
    *(uint8_t*)0x7fff001feda5 = t971;
    *(uint8_t*)0x7fff001feda4 = t972;
    *(uint8_t*)0x7fff001feda3 = t973;
    *(uint8_t*)0x7fff001feda2 = t974;
    *(uint8_t*)0x7fff001feda1 = t975;
    *(uint64_t*)0x7fff001feda0 = v11891;

    // 0x180abdce4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t976;
    *(uint8_t*)0x7fff001fedc6 = t977;
    *(uint8_t*)0x7fff001fedc5 = t978;
    *(uint8_t*)0x7fff001fedc4 = t979;
    *(uint8_t*)0x7fff001fedc3 = t980;
    *(uint8_t*)0x7fff001fedc2 = t981;
    *(uint8_t*)0x7fff001fedc1 = t982;
    *(uint64_t*)0x7fff001fedc0 = v12023;

    // 0x180abdd1d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t983;
    *(uint8_t*)0x7fff001fed96 = t984;
    *(uint8_t*)0x7fff001fed95 = t985;
    *(uint8_t*)0x7fff001fed94 = t986;
    *(uint8_t*)0x7fff001fed93 = t987;
    *(uint8_t*)0x7fff001fed92 = t988;
    *(uint8_t*)0x7fff001fed91 = t989;
    *(uint64_t*)0x7fff001fed90 = v12116;

    // 0x180abdd64: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v12180;

    // 0x180abdd6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12203;

    // 0x180abdd97: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x180abdde5: cmp r9d, 0x75e911
    *(bytes<0>*)<sym> = 0xfff842bf;

    // 0x180abddf0: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x7842bf;

    // 0x180abde1c: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff9f7fde;

    // 0x180abde4d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x7bd3a0;

    // 0x180abde54: cmp r8d, 0x42c60
    *(bytes<0>*)<sym> = 0xfffbd3a1;

    // 0x180abde64: cmp r13d, 0x55326b
    *(bytes<0>*)<sym> = 0xfffbd3a1;

    // 0x180abde84: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xffdddbbf;

    // 0x180abde92: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x5ddbbf;

    // 0x180abdec8: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v12737;

    // 0x180abdecc: sub qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v12180;

    // 0x180abdf02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12834;

    // 0x180abdf7d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x91;
    *(uint8_t*)0x7fff001fee06 = 0xaa;
    *(uint8_t*)0x7fff001fee05 = 0x17;
    *(uint8_t*)0x7fff001fee04 = 0x70;
    *(uint8_t*)0x7fff001fee03 = 0xe5;
    *(uint8_t*)0x7fff001fee02 = 0x8d;
    *(uint8_t*)0x7fff001fee01 = 0xab;
    *(uint64_t*)0x7fff001fee00 = v12983;

    // 0x180abdf88: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x6e;
    *(uint8_t*)0x7fff001fedf6 = 0x55;
    *(uint8_t*)0x7fff001fedf5 = 0xe8;
    *(uint8_t*)0x7fff001fedf4 = 0x8f;
    *(uint8_t*)0x7fff001fedf3 = 0x1a;
    *(uint8_t*)0x7fff001fedf2 = 0x72;
    *(uint8_t*)0x7fff001fedf1 = 0x54;
    *(uint64_t*)0x7fff001fedf0 = v13000;

    // 0x180abdf9b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t990;
    *(uint8_t*)0x7fff001fedfe = t991;
    *(uint8_t*)0x7fff001fedfd = t992;
    *(uint8_t*)0x7fff001fedfc = t993;
    *(uint8_t*)0x7fff001fedfb = t994;
    *(uint8_t*)0x7fff001fedfa = t995;
    *(uint8_t*)0x7fff001fedf9 = t996;
    *(uint64_t*)0x7fff001fedf8 = v13033;

    // 0x180abdfb6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t997;
    *(uint8_t*)0x7fff001fedd6 = t998;
    *(uint8_t*)0x7fff001fedd5 = t999;
    *(uint8_t*)0x7fff001fedd4 = t1000;
    *(uint8_t*)0x7fff001fedd3 = t1001;
    *(uint8_t*)0x7fff001fedd2 = t1002;
    *(uint8_t*)0x7fff001fedd1 = t1003;
    *(uint64_t*)0x7fff001fedd0 = v13070;

    // 0x180abdfcb: cmp r8, r9
    *(bytes<0>*)<sym> = v12851;

    // 0x180abdfe1: cmp rsi, r9
    *(bytes<0>*)<sym> = v12912;

    // 0x180abdfef: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t1004;
    *(uint8_t*)0x7fff001fee46 = t1005;
    *(uint8_t*)0x7fff001fee45 = t1006;
    *(uint8_t*)0x7fff001fee44 = t1007;
    *(uint8_t*)0x7fff001fee43 = t1008;
    *(uint8_t*)0x7fff001fee42 = t1009;
    *(uint8_t*)0x7fff001fee41 = t1010;
    *(uint64_t*)0x7fff001fee40 = v13172;

    // 0x180abdff9: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t1011;
    *(uint8_t*)0x7fff001fee7e = t1012;
    *(uint8_t*)0x7fff001fee7d = t1013;
    *(uint8_t*)0x7fff001fee7c = t1014;
    *(uint8_t*)0x7fff001fee7b = t1015;
    *(uint8_t*)0x7fff001fee7a = t1016;
    *(uint8_t*)0x7fff001fee79 = t1017;
    *(uint64_t*)0x7fff001fee78 = v13185;

    // 0x180abe004: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t1018;
    *(uint8_t*)0x7fff001feebe = t1019;
    *(uint8_t*)0x7fff001feebd = t1020;
    *(uint8_t*)0x7fff001feebc = t1021;
    *(uint8_t*)0x7fff001feebb = t1022;
    *(uint8_t*)0x7fff001feeba = t1023;
    *(uint8_t*)0x7fff001feeb9 = t1024;
    *(uint64_t*)0x7fff001feeb8 = v13198;

    // 0x180abe00e: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1025;
    *(uint8_t*)0x7fff001feec6 = t1026;
    *(uint8_t*)0x7fff001feec5 = t1027;
    *(uint8_t*)0x7fff001feec4 = t1028;
    *(uint8_t*)0x7fff001feec3 = t1029;
    *(uint8_t*)0x7fff001feec2 = t1030;
    *(uint8_t*)0x7fff001feec1 = t1031;
    *(uint64_t*)0x7fff001feec0 = v13219;

    // 0x180abe031: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180abe03f: and ecx, r15d
    *(bytes<0>*)<sym> = t1032;

    // 0x180abe042: cmp r12, r13
    *(bytes<0>*)<sym> = t1033;

    // 0x180abe045: adc eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1034;

    // 0x180abe04f: mov qword ptr [r9 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1035;
    *(uint8_t*)0x7fff001fef0e = t1036;
    *(uint8_t*)0x7fff001fef0d = t1037;
    *(uint8_t*)0x7fff001fef0c = t1038;
    *(uint8_t*)0x7fff001fef0b = t1039;
    *(uint8_t*)0x7fff001fef0a = t1040;
    *(uint8_t*)0x7fff001fef09 = t1041;
    *(uint64_t*)0x7fff001fef08 = v13316;

    // 0x180abe065: cmp r12, rdi
    *(bytes<0>*)<sym> = t1042;

    // 0x180abe068: sbb eax, ecx
    *(bytes<0>*)<sym> = t1043;

    // 0x180abe0a0: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1044;
    *(uint8_t*)0x7fff001fefb6 = t1045;
    *(uint8_t*)0x7fff001fefb5 = t1046;
    *(uint8_t*)0x7fff001fefb4 = t1047;
    *(uint8_t*)0x7fff001fefb3 = t1048;
    *(uint8_t*)0x7fff001fefb2 = t1049;
    *(uint8_t*)0x7fff001fefb1 = t1050;
    *(uint64_t*)0x7fff001fefb0 = v13440;

    // 0x180abe0ae: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1051;
    *(uint8_t*)0x7fff001fefbe = t1052;
    *(uint8_t*)0x7fff001fefbd = t1053;
    *(uint8_t*)0x7fff001fefbc = t1054;
    *(uint8_t*)0x7fff001fefbb = t1055;
    *(uint8_t*)0x7fff001fefba = t1056;
    *(uint8_t*)0x7fff001fefb9 = t1057;
    *(uint64_t*)0x7fff001fefb8 = v13459;

    // 0x180abe12f: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1058;
    *(uint8_t*)0x7fff001fefde = t1059;
    *(uint8_t*)0x7fff001fefdd = t1060;
    *(uint8_t*)0x7fff001fefdc = t1061;
    *(uint8_t*)0x7fff001fefdb = t1062;
    *(uint8_t*)0x7fff001fefda = t1063;
    *(uint8_t*)0x7fff001fefd9 = t1064;
    *(uint64_t*)0x7fff001fefd8 = v13582;

    // 0x1803dea49: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1803dea4e;

    // 0x1803dea56: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1803dea58;

    // 0x91aa1770e58dabae: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1065;
    *(uint8_t*)0x91aa1770e58dabae = t1065;

    // 0x91aa1770e58dabb0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1066;
    *(uint8_t*)0x91aa1770e58dabae = t1066;

    // 0x91aa1770e58dabb2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1067;
    *(uint8_t*)0x91aa1770e58dabae = t1067;

    // 0x91aa1770e58dabb4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1068;
    *(uint8_t*)0x91aa1770e58dabae = t1068;

    // 0x91aa1770e58dabb6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1069;
    *(uint8_t*)0x91aa1770e58dabae = t1069;

    // 0x91aa1770e58dabb8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1070;
    *(uint8_t*)0x91aa1770e58dabae = t1070;

    // 0x91aa1770e58dabba: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1071;
    *(uint8_t*)0x91aa1770e58dabae = t1071;

    // 0x91aa1770e58dabbc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1072;
    *(uint8_t*)0x91aa1770e58dabae = t1072;

    // 0x91aa1770e58dabbe: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1073;
    *(uint8_t*)0x91aa1770e58dabae = t1073;

    // 0x91aa1770e58dabc0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1074;
    *(uint8_t*)0x91aa1770e58dabae = t1074;

    // 0x91aa1770e58dabc2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1075;
    *(uint8_t*)0x91aa1770e58dabae = t1075;

    // 0x91aa1770e58dabc4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1076;
    *(uint8_t*)0x91aa1770e58dabae = t1076;

    // 0x91aa1770e58dabc6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1077;
    *(uint8_t*)0x91aa1770e58dabae = t1077;

    // 0x91aa1770e58dabc8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1078;
    *(uint8_t*)0x91aa1770e58dabae = t1078;

    // 0x91aa1770e58dabca: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1079;
    *(uint8_t*)0x91aa1770e58dabae = t1079;

    // 0x91aa1770e58dabcc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1080;
    *(uint8_t*)0x91aa1770e58dabae = t1080;

    // 0x91aa1770e58dabce: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1081;
    *(uint8_t*)0x91aa1770e58dabae = t1081;

    // 0x91aa1770e58dabd0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1082;
    *(uint8_t*)0x91aa1770e58dabae = t1082;

    // 0x91aa1770e58dabd2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1083;
    *(uint8_t*)0x91aa1770e58dabae = t1083;

    // 0x91aa1770e58dabd4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1084;
    *(uint8_t*)0x91aa1770e58dabae = t1084;

    // 0x91aa1770e58dabd6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1085;
    *(uint8_t*)0x91aa1770e58dabae = t1085;

    // 0x91aa1770e58dabd8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1086;
    *(uint8_t*)0x91aa1770e58dabae = t1086;

    // 0x91aa1770e58dabda: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1087;
    *(uint8_t*)0x91aa1770e58dabae = t1087;

    // 0x91aa1770e58dabdc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1088;
    *(uint8_t*)0x91aa1770e58dabae = t1088;

    // 0x91aa1770e58dabde: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1089;
    *(uint8_t*)0x91aa1770e58dabae = t1089;

    // 0x91aa1770e58dabe0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1090;
    *(uint8_t*)0x91aa1770e58dabae = t1090;

    // 0x91aa1770e58dabe2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1091;
    *(uint8_t*)0x91aa1770e58dabae = t1091;

    // 0x91aa1770e58dabe4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1092;
    *(uint8_t*)0x91aa1770e58dabae = t1092;

    // 0x91aa1770e58dabe6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1093;
    *(uint8_t*)0x91aa1770e58dabae = t1093;

    // 0x91aa1770e58dabe8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1094;
    *(uint8_t*)0x91aa1770e58dabae = t1094;

    // 0x91aa1770e58dabea: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1095;
    *(uint8_t*)0x91aa1770e58dabae = t1095;

    // 0x91aa1770e58dabec: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1096;
    *(uint8_t*)0x91aa1770e58dabae = t1096;

    // 0x91aa1770e58dabee: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1097;
    *(uint8_t*)0x91aa1770e58dabae = t1097;

    // 0x91aa1770e58dabf0: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1098;
    *(uint8_t*)0x91aa1770e58dabae = t1098;

    // 0x91aa1770e58dabf2: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1099;
    *(uint8_t*)0x91aa1770e58dabae = t1099;

    // 0x91aa1770e58dabf4: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1100;
    *(uint8_t*)0x91aa1770e58dabae = t1100;

    // 0x91aa1770e58dabf6: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1101;
    *(uint8_t*)0x91aa1770e58dabae = t1101;

    // 0x91aa1770e58dabf8: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1102;
    *(uint8_t*)0x91aa1770e58dabae = t1102;

    // 0x91aa1770e58dabfa: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1103;
    *(uint8_t*)0x91aa1770e58dabae = t1103;

    // 0x91aa1770e58dabfc: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1104;
    *(uint8_t*)0x91aa1770e58dabae = t1104;

    // 0x91aa1770e58dabfe: add byte ptr [rax], al
    *(uint8_t*)0x91aa1770e58dabae = t1105;
    *(uint8_t*)0x91aa1770e58dabae = t1105;
```
