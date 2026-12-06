# Devirtualized pseudocode — chain bdll_1803be3ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be3ed` |
| seed | `0x62aede22b59c92d2` |
| insns_emulated | `4000` |
| expected_insns | `9442` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180b94a11` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3442 |
| raw mem_writes | 3491 |
| stmts after lifting | 6933 |
| constant-only writes before fold | 4821 |
| constant-only writes after fold  | 4821 |
| byte-stores coalesced | 383 |
| stmts killed by DCE | 3649 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xe2daf61b00543d64
   rcx = 0x0
   rdx = 0xbb4e844e
   r12 = 0x0
   r13 = 0x4baa46f2e76fc7f9
   rsp = 0x7fff001fec70
   rip = 0x180b94a14
```

## CSE common sub-expressions

```
    t1 = (v2912 ^ v2910)
    t2 = (v2914 * v2910)
    t3 = (v2925 >> 0x3c)
    t4 = (v2951 >> 0x12)
    t5 = zext<?>(v2962)
    t6 = (v2955 >> (zext<64>(extract<7:0>(v2927)) & 0x3f))
    t7 = (v2974 ^ v2972)
    t8 = (v2976 * v2972)
    t9 = (v2987 >> 0x3c)
   t10 = (v2996 >> 0x12)
   t11 = zext<?>(v3007)
   t12 = (v3000 >> (zext<64>(extract<7:0>(v2989)) & 0x3f))
   t13 = (v2965 ^ v2921)
   t14 = (v3017 * v2910)
   t15 = (v3010 ^ v2983)
   t16 = (v3028 * v2972)
   t17 = (v3052 ^ v3039)
   t18 = (v3054 * v3039)
   t19 = (v3065 >> 0x3c)
   t20 = (v3074 >> 0x12)
   t21 = zext<?>(v3089)
   t22 = (v3082 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
   t23 = (v3092 ^ v3061)
   t24 = (v3099 * v3039)
   t25 = (v3112 ^ v3110)
   t26 = (v3114 * v3110)
   t27 = (v3125 >> 0x3c)
   t28 = (v3134 >> 0x12)
   t29 = zext<?>(v3145)
   t30 = (v3138 >> (zext<64>(extract<7:0>(v3127)) & 0x3f))
   t31 = (v3148 ^ v3121)
   t32 = (v3035 ^ v3024)
   t33 = (v3106 ^ v3024)
   t34 = (v3155 * v3110)
   t35 = (v3187 ^ v3024)
   t36 = (v3198 ^ v3191)
   t37 = concat(0x0, ((v3212 == 1) ? 0x1 : 0x0))
   t38 = (v3223 ^ v3180)
   t39 = (v3247 ^ v3173)
   t40 = concat(0x0, ((v3261 == 1) ? 0x1 : 0x0))
   t41 = (v3256 | v3207)
   t42 = (v3666 | v3225)
   t43 = concat(0x0, ((v3735 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v3735 == 0) ? 0x1 : 0x0) | 0x1))
   t45 = concat(0x20fbb0, (0xbf & (((v3735 == 0) ? 0x1 : 0x0) | 0x1)))
   t46 = zext<?>(v3754)
   t47 = (v3764 * v3757)
   t48 = (v3770 + v3766)
   t49 = (v3782 * v3757)
   t50 = (v3788 + v3784)
   t51 = zext<?>(v3810)
   t52 = (v3820 * v3813)
   t53 = (v3826 + v3822)
   t54 = (v3780 * v2109)
   t55 = (v3986 + v2048)
   t56 = (v3798 * v2054)
   t57 = (v3836 * 0x600000000400)
   t58 = (v4114 & v4112)
   t59 = (0x10c8 + v4110)
   t60 = (v4134 & v4112)
   t61 = (v4143 >> 0x24)
   t62 = zext<?>(v4171)
   t63 = (v4172 << 0x24)
   t64 = (v4136 - v3907)
   t65 = (v4187 + v4180)
   t66 = (v3907 - v4110)
   t67 = (v4271 + v4250)
   t68 = (v4287 - v4110)
   t69 = (v4295 - v4281)
   t70 = (v4211 + v4110)
   t71 = (v4311 + v4281)
   t72 = (v4581 - v4574)
   t73 = (v4591 + v4583)
   t74 = (v4601 + v4248)
   t75 = (v4603 + v4574)
   t76 = (v7998 + 0x10cc)
   t77 = (v8000 & v8008)
   t78 = zext<?>(v8027)
   t79 = (v8028 << 0x24)
   t80 = (v8010 - v7862)
   t81 = (v8043 + v8036)
   t82 = (v8629 - v4110)
   t83 = (v8621 + v4250)
   t84 = (v9220 + v8631)
   t85 = (v9203 - v9224)
   t86 = (v9267 + v8631)
   t87 = (v9307 - v9224)
   t88 = (v9323 + v9325)
   t89 = (v9327 + v9224)
   t90 = (v9315 - v9251)
   t91 = (v9335 + v9251)
   t92 = (v9477 - v9220)
   t93 = (v9487 + v2782)
   t94 = (v9491 + 0xfffffffffffffc90)
   t95 = (v9505 - v9493)
   t96 = (v9553 - v9220)
   t97 = (v9555 + v9565)
   t98 = (v9572 - v9517)
   t99 = (v9580 - v9501)
  t100 = (v9596 + v9588)
  t101 = (v9517 + v9493)
  t102 = (v9670 + v9668)
  t103 = (v9672 & v9265)
  t104 = zext<?>(v9697)
  t105 = (v9698 << 0x24)
  t106 = (v9680 - v9503)
  t107 = (v9713 + v9706)
  t108 = (v15548 ^ v15544)
  t109 = (v15550 * v15544)
  t110 = (v15561 >> 0x3c)
  t111 = (v15589 >> 0x20)
  t112 = zext<?>(v15600)
  t113 = (v15593 >> (zext<64>(extract<7:0>(v15563)) & 0x3f))
  t114 = (v15603 ^ v15557)
  t115 = (v15610 * v15544)
  t116 = (v15623 ^ v15621)
  t117 = (v15625 * v15621)
  t118 = (v15636 >> 0x3c)
  t119 = (v15645 >> 0x20)
  t120 = zext<?>(v15656)
  t121 = (v15649 >> (zext<64>(extract<7:0>(v15638)) & 0x3f))
  t122 = (v15659 ^ v15632)
  t123 = (v15666 * v15621)
  t124 = (v15617 ^ v15673)
  t125 = concat(0x0, ((v15784 == 1) ? 0x1 : 0x0))
  t126 = (v15803 ^ v15801)
  t127 = (v15805 * v15801)
  t128 = (v15816 >> 0x3c)
  t129 = (v15825 >> 0x20)
  t130 = zext<?>(v15836)
  t131 = (v15829 >> (zext<64>(extract<7:0>(v15818)) & 0x3f))
  t132 = (v15839 ^ v15812)
  t133 = (v15846 * v15801)
  t134 = (v15853 ^ v15673)
  t135 = concat(0x68925ba35569c9, ((v15872 == 1) ? 0x1 : 0x0))
  t136 = (v15882 ^ v15880)
  t137 = (v15884 * v15880)
  t138 = (v15895 >> 0x3c)
  t139 = (v15904 >> 0x20)
  t140 = zext<?>(v15915)
  t141 = (v15908 >> (zext<64>(extract<7:0>(v15897)) & 0x3f))
  t142 = (v15918 ^ v15891)
  t143 = (v15925 * v15880)
  t144 = zext<?>(v15936)
  t145 = concat(extract<63:8>(v15937), (((v15784 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v15937), ((((v15784 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)) & 0x1))
  t147 = (v15932 ^ v15673)
  t148 = concat(0x0, ((v15975 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v15979)
  t150 = (v15991 ^ v15989)
  t151 = (v15993 * v15989)
  t152 = (v16004 >> 0x3c)
  t153 = (v16013 >> 0x20)
  t154 = zext<?>(v16024)
  t155 = (v16017 >> (zext<64>(extract<7:0>(v16006)) & 0x3f))
  t156 = (v16027 ^ v16000)
  t157 = (v16043 ^ v16041)
  t158 = (v16045 * v16041)
  t159 = (v16056 >> 0x3c)
  t160 = concat(extract<63:8>(v16052), 0x92)
  t161 = (v16065 >> 0x12)
  t162 = zext<?>(v16078)
  t163 = (v16071 >> (zext<64>(extract<7:0>(v16058)) & 0x3f))
  t164 = (v16034 * v15989)
  t165 = (v16088 ^ v15673)
  t166 = (v16081 ^ v16067)
  t167 = (v16110 * v16041)
  t168 = (v16117 ^ v3024)
  t169 = zext<?>(v16140)
  t170 = zext<?>(v16143)
  t171 = (v16170 + v16092)
  t172 = (v16172 + v16162)
  t173 = (v16180 * v16144)
  t174 = (v16162 - v16188)
  t175 = (v16211 + v16203)
  t176 = (v16203 + v16121)
  t177 = (v16248 + v16240)
  t178 = zext<?>(v16258)
  t179 = concat(extract<63:8>(v16259), (((v3261 == 1) ? 0x1 : 0x0) & ((v3230 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v16259), 0x0)
  t181 = (v16357 + v16305)
  t182 = (v16203 + v16378)
  t183 = (v16434 + v16426)
  t184 = (v16452 + v16188)
  t185 = (v16484 + v16476)
  t186 = (v16546 | v16539)
  t187 = (v16573 | v16553)
  t188 = (v16582 * v16575)
  t189 = (v16588 + v16584)
  t190 = (v16590 * v4390)
  t191 = (v16613 + v3990)
  t192 = (v16615 * v16575)
  t193 = (v16635 + v16623)
  t194 = (v16539 | v16521)
  t195 = (v16671 * v16673)
  t196 = (v16662 | v16571)
  t197 = (v16679 * v16673)
  t198 = (v16692 * v16686)
  t199 = (v16694 + v16675)
  t200 = (v16673 * v16690)
  t201 = (v16686 * v16669)
  t202 = (v16721 + v16717)
  t203 = (v17729 + v17739)
  t204 = (v17735 + v17739)
  t205 = (v17803 * v17848)
  t206 = (v17868 - v17870)
  t207 = (v17861 * v17872)
  t208 = (v17850 + v9439)
  t209 = zext<?>(v17903)
  t210 = concat(extract<63:8>(v17904), (((v3212 == 1) ? 0x1 : 0x0) & ((v3230 == 1) ? 0x1 : 0x0)))
  t211 = concat(extract<63:8>(v17904), 0x0)
  t212 = zext<?>(v17922)
  t213 = zext<?>(v17974)
  t214 = zext<?>(v18018)
  t215 = concat(extract<63:8>(v18019), (((v15975 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v18019), ((((v15975 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)) & 0x1))
  t217 = zext<?>(v18036)
  t218 = zext<?>(v18041)
  t219 = zext<?>(v18056)
  t220 = (v18078 * v18071)
  t221 = (v18084 * v18086)
  t222 = extract<127:64>((zext<?>(v18084) * 0xc4245f3c5f701fd2))
  t223 = (v18089 + v18080)
  t224 = (v17880 + v17870)
  t225 = (v18088 + v18109)
  t226 = ((v18119 + v18093) + zext<?>(v18113))
  t227 = (v18598 + v18596)
  t228 = (v18608 + v18600)
  t229 = (v18610 + v18652)
  t230 = (v18678 * v18686)
  t231 = (v18670 - v18688)
  t232 = (v18700 + v18692)
  t233 = (v18652 + v16121)
  t234 = (v18710 - v18688)
  t235 = (v18740 + v18732)
  t236 = (v18688 + v18648)
  t237 = (v18630 - v18750)
  t238 = (v18786 + v18778)
  t239 = (v18808 + v18800)
  t240 = (v18824 + v18750)
  t241 = (v18864 + v18856)
  t242 = (v18941 * v18686)
  t243 = (v18931 - v18949)
  t244 = (v18981 + v18973)
  t245 = (v19198 + v19190)
  t246 = (v19220 + v19212)
  t247 = (v19242 + v19234)
  t248 = (v19264 + v18949)
  t249 = (v19312 + v19304)
  t250 = (v19314 + v16500)
  t251 = (v19455 - v19453)
  t252 = (v19446 + v19457)
  t253 = (v19473 + v19465)
  t254 = (v19651 + v19457)
  t255 = (v19666 + v19658)
  t256 = (v19706 + v19457)
  t257 = (v19721 + v19713)
  t258 = (v19748 + v19457)
  t259 = (v19763 + v19755)
  t260 = (v19798 + v19457)
  t261 = (v19813 + v19805)
  t262 = (v19848 + v19457)
  t263 = (v19863 + v19855)
  t264 = -(v19918)
  t265 = (v19928 - v19898)
  t266 = (v19636 + v19930)
  t267 = (v20001 + v19905)
  t268 = (v20003 + v19898)
  t269 = (v20019 - v19453)
  t270 = (v20048 + v19457)
  t271 = (v20055 - v20042)
  t272 = (v20071 + v20063)
  t273 = (v20042 + v20032)
  t274 = (v20114 + v19457)
  t275 = (v20129 + v20121)
  t276 = (v20145 + v19457)
  t277 = (v20152 - v20139)
  t278 = (v20168 + v20160)
  t279 = (v20139 + v20032)
  t280 = (v20274 + v19457)
  t281 = (v20289 + v20281)
  t282 = (v20305 + v19457)
  t283 = (v20312 - v20299)
  t284 = (v20328 + v20320)
  t285 = (v20299 + v20032)
  t286 = (v20340 + v19930)
  t287 = (v20403 + v19457)
  t288 = (v20418 + v20410)
  t289 = (v20453 + v19457)
  t290 = (v20468 + v20460)
  t291 = (v20497 + v19457)
  t292 = (v20504 - v20478)
  t293 = (v20520 + v20512)
  t294 = (v19920 - v20532)
  t295 = (v20547 + v20549)
  t296 = (v20551 + v20532)
  t297 = (v20478 + v20032)
  t298 = (v20393 + v20539)
  t299 = (v20612 + v20539)
  t300 = concat(extract<63:8>(v20539), 0x0)
  t301 = (v20671 + v19457)
  t302 = (v20686 + v20678)
  t303 = (v20702 + v19457)
  t304 = (v20709 - v20696)
  t305 = (v20725 + v20717)
  t306 = (v20696 + v20620)
  t307 = (v20749 - v20549)
  t308 = (v20751 - v20761)
  t309 = (v20776 + v20768)
  t310 = (v20761 + v19457)
  t311 = (v21447 + v21439)
  t312 = (v21449 + v21475)
  t313 = (v21489 + v19457)
  t314 = (v21496 - v21504)
  t315 = (v21533 + v21525)
  t316 = (v21549 ^ v21545)
  t317 = (v21551 * v21545)
  t318 = (v21562 >> 0x3c)
  t319 = (v21588 >> 0x1a)
  t320 = zext<?>(v21599)
  t321 = (v21592 >> (zext<64>(extract<7:0>(v21564)) & 0x3f))
  t322 = (v21602 ^ v21558)
  t323 = (v21609 * v21545)
  t324 = (v21624 ^ v21622)
  t325 = (v21628 * v21622)
  t326 = (v21639 >> 0x3c)
  t327 = (v21648 >> 0x1a)
  t328 = zext<?>(v21659)
  t329 = (v21652 >> (zext<64>(extract<7:0>(v21641)) & 0x3f))
  t330 = (v21662 ^ v21635)
  t331 = (v21678 ^ v21676)
  t332 = (v21680 * v21676)
  t333 = (v21691 >> 0x3c)
  t334 = (v21700 >> 0x1a)
  t335 = zext<?>(v21711)
  t336 = (v21704 >> (zext<64>(extract<7:0>(v21693)) & 0x3f))
  t337 = (v21669 * v21622)
  t338 = (v21714 ^ v21687)
  t339 = (v21725 * v21676)
  t340 = (v21732 ^ v21721)
  t341 = (v21745 ^ v21743)
  t342 = (v21747 * v21743)
  t343 = (v21758 >> 0x3c)
  t344 = (v21767 >> 0x1a)
  t345 = zext<?>(v21778)
  t346 = (v21771 >> (zext<64>(extract<7:0>(v21760)) & 0x3f))
  t347 = (v21788 ^ v21736)
  t348 = (v21781 ^ v21754)
  t349 = (v21797 * v21743)
  t350 = (v21804 ^ v21721)
  t351 = (v21815 ^ v21808)
  t352 = (v21620 ^ v21721)
  t353 = (v21857 + v21839)
  t354 = (v21817 | v21790)
  t355 = concat(0x0, ((v21879 == 1) ? 0x1 : 0x0))
  t356 = (v21885 ^ v21883)
  t357 = (v21887 * v21883)
  t358 = (v21898 >> 0x3c)
  t359 = (v21907 >> 0x1a)
  t360 = zext<?>(v21918)
  t361 = (v21911 >> (zext<64>(extract<7:0>(v21900)) & 0x3f))
  t362 = (v21921 ^ v21894)
  t363 = (v21928 * v21883)
  t364 = (v21935 ^ v21721)
  t365 = concat(0x0, ((v21961 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v22013)
  t367 = (v21859 * v22014)
  t368 = (v22150 - v22100)
  t369 = (v20032 + v21504)
  t370 = (v22160 + v22100)
  t371 = (v22465 - v22472)
  t372 = (v22488 + v22480)
  t373 = (v22608 - v22571)
  t374 = (v22618 + v22610)
  t375 = (v22648 + v22571)
  t376 = (v22671 - v22652)
  t377 = (v22711 >> 0x30)
  t378 = (v22744 >> 0x18)
  t379 = zext<?>(v22817)
  t380 = zext<?>(v22839)
  t381 = concat(0x0, (((~(v22867) & ~(v22871)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v22875)
  t383 = zext<?>(v22907)
  t384 = concat(0x0, (((~(v22948) & ~(v22952)) == 1) ? 0x1 : 0x0))
  t385 = concat(0x0, ((v22968 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v22972)
  t387 = zext<?>(v22980)
  t388 = zext<?>(v23039)
  t389 = (v23071 - v23069)
  t390 = zext<?>(v23083)
  t391 = zext<?>(v23117)
  t392 = zext<?>(v23126)
  t393 = zext<?>(v23129)
  t394 = zext<?>(v23138)
  t395 = concat(0x0, ((v23158 == 0) ? 0x1 : 0x0))
  t396 = concat(0x0, (((~(v23171) & ~(v23175)) == 1) ? 0x1 : 0x0))
  t397 = zext<?>(v23179)
  t398 = zext<?>(v23188)
  t399 = zext<?>(v23191)
  t400 = (v23200 << 0x18)
  t401 = (v23139 | v23210)
  t402 = zext<?>(v23224)
  t403 = zext<?>(v23233)
  t404 = concat(0x0, (((~(v23250) & ~(v23254)) == 1) ? 0x1 : 0x0))
  t405 = concat(0x0, ((v23270 == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v23274)
  t407 = zext<?>(v23282)
  t408 = concat(0x0, ((v23309 == 0) ? 0x1 : 0x0))
  t409 = concat(0x0, ((v23309 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v23315)
  t411 = zext<?>(v23323)
  t412 = zext<?>(v23331)
  t413 = zext<?>(v23348)
  t414 = (v23349 << 0x30)
  t415 = (v23217 & v23364)
  t416 = (v23366 | v23357)
  t417 = (v23382 ^ v23380)
  t418 = (v23384 * v23380)
  t419 = (v23395 >> 0x3c)
  t420 = (v23423 >> 0xe)
  t421 = zext<?>(v23434)
  t422 = (v23427 >> (zext<64>(extract<7:0>(v23397)) & 0x3f))
  t423 = (v23437 ^ v23391)
  t424 = (v23453 ^ v23451)
  t425 = (v23455 * v23451)
  t426 = (v23466 >> 0x3c)
  t427 = (v23475 >> 0xe)
  t428 = zext<?>(v23486)
  t429 = (v23479 >> (zext<64>(extract<7:0>(v23468)) & 0x3f))
  t430 = (v23444 * v23380)
  t431 = (v23489 ^ v23462)
  t432 = (v23500 * v23451)
  t433 = (v23507 ^ v23496)
  t434 = concat(0x0, ((v23533 == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v23537)
  t436 = (v23549 ^ v23547)
  t437 = (v23551 * v23547)
  t438 = (v23562 >> 0x3c)
  t439 = (v23571 >> 0xe)
  t440 = zext<?>(v23582)
  t441 = (v23575 >> (zext<64>(extract<7:0>(v23564)) & 0x3f))
  t442 = (v23585 ^ v23558)
  t443 = (v23592 * v23547)
  t444 = (v23599 ^ v23496)
  t445 = concat(0x0, ((v23634 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v23638)
  t447 = (v23650 ^ v23648)
  t448 = (v23652 * v23648)
  t449 = (v23663 >> 0x3c)
  t450 = (v23672 >> 0xe)
  t451 = zext<?>(v23683)
  t452 = (v23676 >> (zext<64>(extract<7:0>(v23665)) & 0x3f))
  t453 = (v23686 ^ v23659)
  t454 = (v23693 * v23648)
  t455 = (v23700 ^ v23496)
  t456 = concat(0x0, ((v23719 == 1) ? 0x1 : 0x0))
  t457 = zext<?>(v23734)
  t458 = (v23373 ^ v23751)
  t459 = (v23753 * v23751)
  t460 = (v23764 >> 0x3c)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2049)
  t490 = extract<55:48>(v2049)
  t491 = extract<47:40>(v2049)
  t492 = extract<39:32>(v2049)
  t493 = extract<31:24>(v2049)
  t494 = extract<23:16>(v2049)
  t495 = extract<15:8>(v2049)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2051)
  t511 = extract<55:48>(v2051)
  t512 = extract<47:40>(v2051)
  t513 = extract<39:32>(v2051)
  t514 = extract<31:24>(v2051)
  t515 = extract<23:16>(v2051)
  t516 = extract<15:8>(v2051)
  t517 = extract<63:56>(v2247)
  t518 = extract<55:48>(v2247)
  t519 = extract<47:40>(v2247)
  t520 = extract<39:32>(v2247)
  t521 = extract<31:24>(v2247)
  t522 = extract<23:16>(v2247)
  t523 = extract<15:8>(v2247)
  t524 = extract<63:56>(v2058)
  t525 = extract<55:48>(v2058)
  t526 = extract<47:40>(v2058)
  t527 = extract<39:32>(v2058)
  t528 = extract<31:24>(v2058)
  t529 = extract<23:16>(v2058)
  t530 = extract<15:8>(v2058)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<31:0>(v2927)
  t546 = extract<31:0>(v2989)
  t547 = extract<63:56>(v2792)
  t548 = extract<55:48>(v2792)
  t549 = extract<47:40>(v2792)
  t550 = extract<39:32>(v2792)
  t551 = extract<31:24>(v2792)
  t552 = extract<23:16>(v2792)
  t553 = extract<15:8>(v2792)
  t554 = extract<31:0>(v3067)
  t555 = extract<31:0>(v3127)
  t556 = extract<63:56>(v3024)
  t557 = extract<55:48>(v3024)
  t558 = extract<47:40>(v3024)
  t559 = extract<39:32>(v3024)
  t560 = extract<31:24>(v3024)
  t561 = extract<23:16>(v3024)
  t562 = extract<15:8>(v3024)
  t563 = ((v3212 == 1) ? 0x1 : 0x0)
  t564 = extract<31:0>(v3214)
  t565 = extract<63:56>(v3225)
  t566 = extract<55:48>(v3225)
  t567 = extract<47:40>(v3225)
  t568 = extract<39:32>(v3225)
  t569 = extract<31:24>(v3225)
  t570 = extract<23:16>(v3225)
  t571 = extract<15:8>(v3225)
  t572 = ((v3230 == 1) ? 0x1 : 0x0)
  t573 = ((v3261 == 1) ? 0x1 : 0x0)
  t574 = extract<31:0>(v3263)
  t575 = (0xbf & (((v3735 == 0) ? 0x1 : 0x0) | 0x1))
  t576 = zext<?>(v3753)
  t577 = (((v3735 == 0) ? 0x1 : 0x0) | 0x1)
  t578 = zext<?>(v3809)
  t579 = extract<63:56>(v3929)
  t580 = extract<55:48>(v3929)
  t581 = extract<47:40>(v3929)
  t582 = extract<39:32>(v3929)
  t583 = extract<31:24>(v3929)
  t584 = extract<23:16>(v3929)
  t585 = extract<15:8>(v3929)
  t586 = extract<63:56>(v3990)
  t587 = extract<55:48>(v3990)
  t588 = extract<47:40>(v3990)
  t589 = extract<39:32>(v3990)
  t590 = extract<31:24>(v3990)
  t591 = extract<23:16>(v3990)
  t592 = extract<15:8>(v3990)
  t593 = extract<63:56>(v4009)
  t594 = extract<55:48>(v4009)
  t595 = extract<47:40>(v4009)
  t596 = extract<39:32>(v4009)
  t597 = extract<31:24>(v4009)
  t598 = extract<23:16>(v4009)
  t599 = extract<15:8>(v4009)
  t600 = extract<63:56>(v4051)
  t601 = extract<55:48>(v4051)
  t602 = extract<47:40>(v4051)
  t603 = extract<39:32>(v4051)
  t604 = extract<31:24>(v4051)
  t605 = extract<23:16>(v4051)
  t606 = extract<15:8>(v4051)
  t607 = extract<63:56>(v4116)
  t608 = extract<55:48>(v4116)
  t609 = extract<47:40>(v4116)
  t610 = extract<39:32>(v4116)
  t611 = extract<31:24>(v4116)
  t612 = extract<23:16>(v4116)
  t613 = extract<15:8>(v4116)
  t614 = extract<63:56>(v4145)
  t615 = extract<55:48>(v4145)
  t616 = extract<47:40>(v4145)
  t617 = extract<39:32>(v4145)
  t618 = extract<31:24>(v4145)
  t619 = extract<23:16>(v4145)
  t620 = extract<15:8>(v4145)
  t621 = (v4136 - v4116)
  t622 = (extract<31:0>(v4145) + zext<?>(v4165))
  t623 = extract<63:56>(v4250)
  t624 = extract<55:48>(v4250)
  t625 = extract<47:40>(v4250)
  t626 = extract<39:32>(v4250)
  t627 = extract<31:24>(v4250)
  t628 = extract<23:16>(v4250)
  t629 = extract<15:8>(v4250)
  t630 = extract<63:56>(v4110)
  t631 = extract<55:48>(v4110)
  t632 = extract<47:40>(v4110)
  t633 = extract<39:32>(v4110)
  t634 = extract<31:24>(v4110)
  t635 = extract<23:16>(v4110)
  t636 = extract<15:8>(v4110)
  t637 = extract<63:56>(v4390)
  t638 = extract<55:48>(v4390)
  t639 = extract<47:40>(v4390)
  t640 = extract<39:32>(v4390)
  t641 = extract<31:24>(v4390)
  t642 = extract<23:16>(v4390)
  t643 = extract<15:8>(v4390)
  t644 = extract<63:56>(v4403)
  t645 = extract<55:48>(v4403)
  t646 = extract<47:40>(v4403)
  t647 = extract<39:32>(v4403)
  t648 = extract<31:24>(v4403)
  t649 = extract<23:16>(v4403)
  t650 = extract<15:8>(v4403)
  t651 = extract<63:56>(v4416)
  t652 = extract<55:48>(v4416)
  t653 = extract<47:40>(v4416)
  t654 = extract<39:32>(v4416)
  t655 = extract<31:24>(v4416)
  t656 = extract<23:16>(v4416)
  t657 = extract<15:8>(v4416)
  t658 = extract<63:56>(v4611)
  t659 = extract<55:48>(v4611)
  t660 = extract<47:40>(v4611)
  t661 = extract<39:32>(v4611)
  t662 = extract<31:24>(v4611)
  t663 = extract<23:16>(v4611)
  t664 = extract<15:8>(v4611)
  t665 = extract<63:56>(v4630)
  t666 = extract<55:48>(v4630)
  t667 = extract<47:40>(v4630)
  t668 = extract<39:32>(v4630)
  t669 = extract<31:24>(v4630)
  t670 = extract<23:16>(v4630)
  t671 = extract<15:8>(v4630)
  t672 = (v8010 - v4116)
  t673 = (extract<31:0>(v8025) + zext<?>(v8019))
  t674 = extract<63:56>(v9365)
  t675 = extract<55:48>(v9365)
  t676 = extract<47:40>(v9365)
  t677 = extract<39:32>(v9365)
  t678 = extract<31:24>(v9365)
  t679 = extract<23:16>(v9365)
  t680 = extract<15:8>(v9365)
  t681 = extract<63:56>(v9634)
  t682 = extract<55:48>(v9634)
  t683 = extract<47:40>(v9634)
  t684 = extract<39:32>(v9634)
  t685 = extract<31:24>(v9634)
  t686 = extract<23:16>(v9634)
  t687 = extract<15:8>(v9634)
  t688 = (v9680 - v9668)
  t689 = (extract<31:0>(v9695) + zext<?>(v9689))
  t690 = extract<63:56>(v9721)
  t691 = extract<55:48>(v9721)
  t692 = extract<47:40>(v9721)
  t693 = extract<39:32>(v9721)
  t694 = extract<31:24>(v9721)
  t695 = extract<23:16>(v9721)
  t696 = extract<15:8>(v9721)
  t697 = extract<31:0>(v15563)
  t698 = extract<31:0>(v15638)
  t699 = (v15762 - v15769)
  t700 = extract<31:0>(v15818)
  t701 = (v15857 - v15864)
  t702 = extract<31:0>(v15897)
  t703 = extract<31:0>(v15788)
  t704 = (v15953 - v15960)
  t705 = extract<31:0>(v15977)
  t706 = ((v15975 == 1) ? 0x1 : 0x0)
  t707 = extract<31:0>(v16006)
  t708 = extract<31:0>(v16058)
  t709 = extract<63:56>(v16092)
  t710 = extract<55:48>(v16092)
  t711 = extract<47:40>(v16092)
  t712 = extract<39:32>(v16092)
  t713 = extract<31:24>(v16092)
  t714 = extract<23:16>(v16092)
  t715 = extract<15:8>(v16092)
  t716 = extract<63:56>(v16121)
  t717 = extract<55:48>(v16121)
  t718 = extract<47:40>(v16121)
  t719 = extract<39:32>(v16121)
  t720 = extract<31:24>(v16121)
  t721 = extract<23:16>(v16121)
  t722 = extract<15:8>(v16121)
  t723 = ((((v15784 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)) & 0x1)
  t724 = zext<?>(v16139)
  t725 = (v16140 & v15979)
  t726 = extract<63:56>(v16144)
  t727 = extract<55:48>(v16144)
  t728 = extract<47:40>(v16144)
  t729 = extract<39:32>(v16144)
  t730 = extract<31:24>(v16143)
  t731 = extract<23:16>(v16143)
  t732 = extract<15:8>(v16143)
  t733 = extract<63:56>(v16500)
  t734 = extract<55:48>(v16500)
  t735 = extract<47:40>(v16500)
  t736 = extract<39:32>(v16500)
  t737 = extract<31:24>(v16500)
  t738 = extract<23:16>(v16500)
  t739 = extract<15:8>(v16500)
  t740 = extract<63:56>(v16553)
  t741 = extract<55:48>(v16553)
  t742 = extract<47:40>(v16553)
  t743 = extract<39:32>(v16553)
  t744 = extract<31:24>(v16553)
  t745 = extract<23:16>(v16553)
  t746 = extract<15:8>(v16553)
  t747 = extract<63:56>(v16598)
  t748 = extract<55:48>(v16598)
  t749 = extract<47:40>(v16598)
  t750 = extract<39:32>(v16598)
  t751 = extract<31:24>(v16598)
  t752 = extract<23:16>(v16598)
  t753 = extract<15:8>(v16598)
  t754 = extract<63:56>(v16643)
  t755 = extract<55:48>(v16643)
  t756 = extract<47:40>(v16643)
  t757 = extract<39:32>(v16643)
  t758 = extract<31:24>(v16643)
  t759 = extract<23:16>(v16643)
  t760 = extract<15:8>(v16643)
  t761 = extract<63:56>(v16698)
  t762 = extract<55:48>(v16698)
  t763 = extract<47:40>(v16698)
  t764 = extract<39:32>(v16698)
  t765 = extract<31:24>(v16698)
  t766 = extract<23:16>(v16698)
  t767 = extract<15:8>(v16698)
  t768 = extract<63:56>(v16725)
  t769 = extract<55:48>(v16725)
  t770 = extract<47:40>(v16725)
  t771 = extract<39:32>(v16725)
  t772 = extract<31:24>(v16725)
  t773 = extract<23:16>(v16725)
  t774 = extract<15:8>(v16725)
  t775 = extract<63:56>(v17884)
  t776 = extract<55:48>(v17884)
  t777 = extract<47:40>(v17884)
  t778 = extract<39:32>(v17884)
  t779 = extract<31:24>(v17884)
  t780 = extract<23:16>(v17884)
  t781 = extract<15:8>(v17884)
  t782 = extract<31:0>(v17915)
  t783 = ((((v15975 == 1) ? 0x1 : 0x0) & ((v15872 == 1) ? 0x1 : 0x0)) & 0x1)
  t784 = zext<?>(v18035)
  t785 = (extract<31:0>(v18039) & v18036)
  t786 = (v18041 | 0x1)
  t787 = extract<63:56>(v18362)
  t788 = extract<55:48>(v18362)
  t789 = extract<47:40>(v18362)
  t790 = extract<39:32>(v18362)
  t791 = extract<31:24>(v18362)
  t792 = extract<23:16>(v18362)
  t793 = extract<15:8>(v18362)
  t794 = extract<63:56>(v18375)
  t795 = extract<55:48>(v18375)
  t796 = extract<47:40>(v18375)
  t797 = extract<39:32>(v18375)
  t798 = extract<31:24>(v18375)
  t799 = extract<23:16>(v18375)
  t800 = extract<15:8>(v18375)
  t801 = extract<63:56>(v18388)
  t802 = extract<55:48>(v18388)
  t803 = extract<47:40>(v18388)
  t804 = extract<39:32>(v18388)
  t805 = extract<31:24>(v18388)
  t806 = extract<23:16>(v18388)
  t807 = extract<15:8>(v18388)
  t808 = extract<63:56>(v18401)
  t809 = extract<55:48>(v18401)
  t810 = extract<47:40>(v18401)
  t811 = extract<39:32>(v18401)
  t812 = extract<31:24>(v18401)
  t813 = extract<23:16>(v18401)
  t814 = extract<15:8>(v18401)
  t815 = extract<63:56>(v17783)
  t816 = extract<55:48>(v17783)
  t817 = extract<47:40>(v17783)
  t818 = extract<39:32>(v17783)
  t819 = extract<31:24>(v17783)
  t820 = extract<23:16>(v17783)
  t821 = extract<15:8>(v17783)
  t822 = extract<63:56>(v18425)
  t823 = extract<55:48>(v18425)
  t824 = extract<47:40>(v18425)
  t825 = extract<39:32>(v18425)
  t826 = extract<31:24>(v18425)
  t827 = extract<23:16>(v18425)
  t828 = extract<15:8>(v18425)
  t829 = extract<63:56>(v18101)
  t830 = extract<55:48>(v18101)
  t831 = extract<47:40>(v18101)
  t832 = extract<39:32>(v18101)
  t833 = extract<31:24>(v18101)
  t834 = extract<23:16>(v18101)
  t835 = extract<15:8>(v18101)
  t836 = extract<63:56>(v18449)
  t837 = extract<55:48>(v18449)
  t838 = extract<47:40>(v18449)
  t839 = extract<39:32>(v18449)
  t840 = extract<31:24>(v18449)
  t841 = extract<23:16>(v18449)
  t842 = extract<15:8>(v18449)
  t843 = extract<63:56>(v18462)
  t844 = extract<55:48>(v18462)
  t845 = extract<47:40>(v18462)
  t846 = extract<39:32>(v18462)
  t847 = extract<31:24>(v18462)
  t848 = extract<23:16>(v18462)
  t849 = extract<15:8>(v18462)
  t850 = extract<63:56>(v18880)
  t851 = extract<55:48>(v18880)
  t852 = extract<47:40>(v18880)
  t853 = extract<39:32>(v18880)
  t854 = extract<31:24>(v18880)
  t855 = extract<23:16>(v18880)
  t856 = extract<15:8>(v18880)
  t857 = extract<63:56>(v19338)
  t858 = extract<55:48>(v19338)
  t859 = extract<47:40>(v19338)
  t860 = extract<39:32>(v19338)
  t861 = extract<31:24>(v19338)
  t862 = extract<23:16>(v19338)
  t863 = extract<15:8>(v19338)
  t864 = extract<63:56>(v19367)
  t865 = extract<55:48>(v19367)
  t866 = extract<47:40>(v19367)
  t867 = extract<39:32>(v19367)
  t868 = extract<31:24>(v19367)
  t869 = extract<23:16>(v19367)
  t870 = extract<15:8>(v19367)
  t871 = extract<63:56>(v19393)
  t872 = extract<55:48>(v19393)
  t873 = extract<47:40>(v19393)
  t874 = extract<39:32>(v19393)
  t875 = extract<31:24>(v19393)
  t876 = extract<23:16>(v19393)
  t877 = extract<15:8>(v19393)
  t878 = extract<63:56>(v19406)
  t879 = extract<55:48>(v19406)
  t880 = extract<47:40>(v19406)
  t881 = extract<39:32>(v19406)
  t882 = extract<31:24>(v19406)
  t883 = extract<23:16>(v19406)
  t884 = extract<15:8>(v19406)
  t885 = extract<63:56>(v19534)
  t886 = extract<55:48>(v19534)
  t887 = extract<47:40>(v19534)
  t888 = extract<39:32>(v19534)
  t889 = extract<31:24>(v19534)
  t890 = extract<23:16>(v19534)
  t891 = extract<15:8>(v19534)
  t892 = extract<63:56>(v19573)
  t893 = extract<55:48>(v19573)
  t894 = extract<47:40>(v19573)
  t895 = extract<39:32>(v19573)
  t896 = extract<31:24>(v19573)
  t897 = extract<23:16>(v19573)
  t898 = extract<15:8>(v19573)
  t899 = extract<63:56>(v19612)
  t900 = extract<55:48>(v19612)
  t901 = extract<47:40>(v19612)
  t902 = extract<39:32>(v19612)
  t903 = extract<31:24>(v19612)
  t904 = extract<23:16>(v19612)
  t905 = extract<15:8>(v19612)
  t906 = extract<63:56>(v19442)
  t907 = extract<55:48>(v19442)
  t908 = extract<47:40>(v19442)
  t909 = extract<39:32>(v19442)
  t910 = extract<31:24>(v19442)
  t911 = extract<23:16>(v19442)
  t912 = extract<15:8>(v19442)
  t913 = extract<63:56>(v19930)
  t914 = extract<55:48>(v19930)
  t915 = extract<47:40>(v19930)
  t916 = extract<39:32>(v19930)
  t917 = extract<31:24>(v19930)
  t918 = extract<23:16>(v19930)
  t919 = extract<15:8>(v19930)
  t920 = extract<63:56>(v19949)
  t921 = extract<55:48>(v19949)
  t922 = extract<47:40>(v19949)
  t923 = extract<39:32>(v19949)
  t924 = extract<31:24>(v19949)
  t925 = extract<23:16>(v19949)
  t926 = extract<15:8>(v19949)
  t927 = extract<63:56>(v20011)
  t928 = extract<55:48>(v20011)
  t929 = extract<47:40>(v20011)
  t930 = extract<39:32>(v20011)
  t931 = extract<31:24>(v20011)
  t932 = extract<23:16>(v20011)
  t933 = extract<15:8>(v20011)
  t934 = extract<63:56>(v20372)
  t935 = extract<55:48>(v20372)
  t936 = extract<47:40>(v20372)
  t937 = extract<39:32>(v20372)
  t938 = extract<31:24>(v20372)
  t939 = extract<23:16>(v20372)
  t940 = extract<15:8>(v20372)
  t941 = extract<63:56>(v20591)
  t942 = extract<55:48>(v20591)
  t943 = extract<47:40>(v20591)
  t944 = extract<39:32>(v20591)
  t945 = extract<31:24>(v20591)
  t946 = extract<23:16>(v20591)
  t947 = extract<15:8>(v20591)
  t948 = extract<63:56>((v20032 + v21504))
  t949 = extract<55:48>((v20032 + v21504))
  t950 = extract<47:40>((v20032 + v21504))
  t951 = extract<39:32>((v20032 + v21504))
  t952 = extract<31:24>((v20032 + v21504))
  t953 = extract<23:16>((v20032 + v21504))
  t954 = extract<15:8>((v20032 + v21504))
  t955 = extract<31:0>(v21564)
  t956 = extract<31:0>(v21641)
  t957 = extract<31:0>(v21693)
  t958 = extract<31:0>(v21760)
  t959 = extract<63:56>(v21839)
  t960 = extract<55:48>(v21839)
  t961 = extract<47:40>(v21839)
  t962 = extract<39:32>(v21839)
  t963 = extract<31:24>(v21839)
  t964 = extract<23:16>(v21839)
  t965 = extract<15:8>(v21839)
  t966 = extract<31:0>(v21900)
  t967 = (v21939 - v21946)
  t968 = (extract<31:0>(v21963) & extract<31:0>(v21881))
  t969 = extract<63:56>(v22014)
  t970 = extract<55:48>(v22014)
  t971 = extract<47:40>(v22014)
  t972 = extract<39:32>(v22014)
  t973 = extract<31:24>(v22013)
  t974 = extract<23:16>(v22013)
  t975 = extract<15:8>(v22013)
  t976 = extract<63:56>(v22250)
  t977 = extract<55:48>(v22250)
  t978 = extract<47:40>(v22250)
  t979 = extract<39:32>(v22250)
  t980 = extract<31:24>(v22250)
  t981 = extract<23:16>(v22250)
  t982 = extract<15:8>(v22250)
  t983 = extract<63:56>(v22713)
  t984 = extract<55:48>(v22713)
  t985 = extract<47:40>(v22713)
  t986 = extract<39:32>(v22713)
  t987 = extract<31:24>(v22713)
  t988 = extract<23:16>(v22713)
  t989 = extract<15:8>(v22713)
  t990 = extract<31:0>(v22746)
  t991 = extract<63:56>(v22818)
  t992 = extract<55:48>(v22818)
  t993 = extract<47:40>(v22818)
  t994 = extract<39:32>(v22818)
  t995 = extract<31:24>(v22746)
  t996 = extract<23:16>(v22746)
  t997 = extract<15:8>(v22746)
  t998 = (v22817 & 0xffffff)
  t999 = extract<63:56>(v22840)
  t1000 = extract<55:48>(v22840)
  t1001 = extract<47:40>(v22840)
  t1002 = extract<39:32>(v22840)
  t1003 = extract<31:24>(v22839)
  t1004 = extract<23:16>(v22839)
  t1005 = extract<15:8>(v22839)
  t1006 = -(v22839)
  t1007 = extract<31:0>((v22873 + v22748))
  t1008 = extract<63:56>(v22888)
  t1009 = extract<55:48>(v22888)
  t1010 = extract<47:40>(v22888)
  t1011 = extract<39:32>(v22888)
  t1012 = extract<31:24>((v22873 + v22748))
  t1013 = extract<23:16>((v22873 + v22748))
  t1014 = extract<15:8>((v22873 + v22748))
  t1015 = (v22875 & 0xffffff)
  t1016 = extract<31:24>(v22907)
  t1017 = extract<23:16>(v22907)
  t1018 = extract<15:8>(v22907)
  t1019 = -(v22907)
  t1020 = (extract<31:0>(v22970) & extract<31:0>(v22873))
  t1021 = (v22972 | extract<31:0>(v22954))
  t1022 = (v22980 + extract<31:0>(v23037))
  t1023 = extract<63:56>(v23048)
  t1024 = extract<55:48>(v23048)
  t1025 = extract<47:40>(v23048)
  t1026 = extract<39:32>(v23048)
  t1027 = extract<31:24>(v23039)
  t1028 = extract<23:16>(v23039)
  t1029 = extract<15:8>(v23039)
  t1030 = (v23039 >> 0xf)
  t1031 = -(extract<31:0>(v23115))
  t1032 = extract<31:0>(v23115)
  t1033 = -(v23126)
  t1034 = (v23117 & 0xffffff)
  t1035 = (v23129 & 0xffffff)
  t1036 = -(v23138)
  t1037 = (extract<31:0>(v22748) + extract<31:0>(v23160))
  t1038 = extract<31:0>(v23177)
  t1039 = (v23188 - v23179)
  t1040 = -(v23179)
  t1041 = (v23191 & 0xffffff)
  t1042 = -(v23233)
  t1043 = (extract<31:0>(v23272) & extract<31:0>(v23177))
  t1044 = (v23274 | extract<31:0>(v23256))
  t1045 = (v23224 & 0xffffff)
  t1046 = (extract<31:0>(v23313) & extract<31:0>(v23160))
  t1047 = (v23315 | extract<31:0>(v23311))
  t1048 = (v23323 + extract<31:0>(v23037))
  t1049 = (v23282 - v23331)
  t1050 = extract<31:0>(v23397)
  t1051 = extract<31:0>(v23468)
  t1052 = (v23511 - v23518)
  t1053 = extract<31:0>(v23535)
  t1054 = extract<31:0>(v23564)
  t1055 = (v23612 - v23619)
  t1056 = extract<31:0>(v23636)
  t1057 = ((v23634 == 1) ? 0x1 : 0x0)
  t1058 = extract<31:0>(v23665)
  t1059 = (v23704 - v23711)
  t1060 = ((v23719 == 1) ? 0x1 : 0x0)
  t1061 = extract<31:0>(v23723)
  t1062 = (v23638 & extract<31:0>(v23723))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e156b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c3ca43: mov rbp, rsp
    rbp = v2770;

    // 0x180c3ca4d: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180c3ca52: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180c3ca73: mov rdi, rcx
    rdi = v2824;

    // 0x180c3cace: mov r8, rdx
    r8 = v2792;

    // 0x180c3cad1: xor r8, rdi
    r8 = t1;

    // 0x180c3cad4: imul r8, rdi
    r8 = t2;

    // 0x180c3cad8: mov rax, r8
    rax = v2921;

    // 0x180c3cadb: shr rax, 0x3c
    rax = t3;

    // 0x180c3caea: mov rsi, r8
    rsi = v2921;

    // 0x180c3caf0: shr rsi, cl
    rsi = t4;

    // 0x180c3caf3: mov ecx, eax
    rcx = t5;

    // 0x180c3caf5: shr rsi, cl
    rsi = t6;

    // 0x180c3cb02: mov r11, rdx
    r11 = v2792;

    // 0x180c3cb05: xor r11, r9
    r11 = t7;

    // 0x180c3cb08: imul r11, r9
    r11 = t8;

    // 0x180c3cb0c: mov rax, r11
    rax = v2983;

    // 0x180c3cb0f: shr rax, 0x3c
    rax = t9;

    // 0x180c3cb13: mov r10, r11
    r10 = v2983;

    // 0x180c3cb19: shr r10, cl
    r10 = t10;

    // 0x180c3cb1c: mov ecx, eax
    rcx = t11;

    // 0x180c3cb1e: shr r10, cl
    r10 = t12;

    // 0x180c3cb21: xor rsi, r8
    rsi = t13;

    // 0x180c3cb24: imul rsi, rdi
    rsi = t14;

    // 0x180c3cb28: xor r10, r11
    r10 = t15;

    // 0x180c3cb2b: imul r10, r9
    r10 = t16;

    // 0x180c3cb40: mov r9, rdx
    r9 = v2792;

    // 0x180c3cb43: xor r9, rdi
    r9 = t17;

    // 0x180c3cb46: imul r9, rdi
    r9 = t18;

    // 0x180c3cb4a: mov rax, r9
    rax = v3061;

    // 0x180c3cb4d: shr rax, 0x3c
    rax = t19;

    // 0x180c3cb51: mov r8, r9
    r8 = v3061;

    // 0x180c3cb5b: shr r8, cl
    r8 = t20;

    // 0x180c3cb5e: mov ecx, eax
    rcx = t21;

    // 0x180c3cb60: shr r8, cl
    r8 = t22;

    // 0x180c3cb63: xor r8, r9
    r8 = t23;

    // 0x180c3cb66: imul r8, rdi
    r8 = t24;

    // 0x180c3cb74: mov r9, rdx
    r9 = v2792;

    // 0x180c3cb77: xor r9, rdi
    r9 = t25;

    // 0x180c3cb7a: imul r9, rdi
    r9 = t26;

    // 0x180c3cb7e: mov rax, r9
    rax = v3121;

    // 0x180c3cb81: shr rax, 0x3c
    rax = t27;

    // 0x180c3cb85: mov r11, r9
    r11 = v3121;

    // 0x180c3cb8b: shr r11, cl
    r11 = t28;

    // 0x180c3cb8e: mov ecx, eax
    rcx = t29;

    // 0x180c3cb90: shr r11, cl
    r11 = t30;

    // 0x180c3cb93: xor r11, r9
    r11 = t31;

    // 0x180c3cb9d: xor r10, rsi
    r10 = t32;

    // 0x180c3cba0: xor r8, rsi
    r8 = t33;

    // 0x180c3cba3: imul r11, rdi
    r11 = t34;

    // 0x180c3cba7: xor r11, rsi
    r11 = t35;

    // 0x180c3cbb6: xor r13, r11
    r13 = t36;

    // 0x180c3cbb9: sete al
    rax = t37;

    // 0x180c3cbcc: xor rax, r8
    rax = t38;

    // 0x180c3cbe3: xor r8, r10
    r8 = t39;

    // 0x180c3cbe6: sete al
    rax = t40;

    // 0x180c3cbef: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180c3cc01: mov r14, r9
    r14 = v3272;

    // 0x180c3cc04: xor r14, r10
    r14 = v3274;

    // 0x180c3cc0b: mov rax, r14
    rax = v3285;

    // 0x180c3cc21: mov r11, r14
    r11 = v3285;

    // 0x180c3cc3f: mov r14, r9
    r14 = v3272;

    // 0x180c3cc42: xor r14, r10
    r14 = v3357;

    // 0x180c3cc49: mov rax, r14
    rax = v3368;

    // 0x180c3cc50: mov rsi, r14
    rsi = v3368;

    // 0x180c3cc67: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2824;

    // 0x180c3cc99: mov r14, r9
    r14 = v3272;

    // 0x180c3cca3: xor r14, r11
    r14 = v3456;

    // 0x180c3ccaa: mov rax, r14
    rax = v3478;

    // 0x180c3ccb1: mov r15, r14
    r15 = v3478;

    // 0x180c3ccf1: xor r9, r11
    r9 = v3562;

    // 0x180c3ccf8: mov rax, r9
    rax = v3571;

    // 0x180c3ccff: mov r15, r9
    r15 = v3571;

    // 0x180c3cd1b: mov r14, rdi
    r14 = v3414;

    // 0x180c3cd39: or r8, r13
    r8 = t41;

    // 0x180c3cd45: mov rcx, rax
    rcx = v3675;

    // 0x180c3cd48: mov rdx, rax
    rdx = v3675;

    // 0x180c3cd52: or rcx, r9
    rcx = v3682;

    // 0x180c3cd55: mov r11, r9
    r11 = v3682;

    // 0x180c3cd6c: or r8, qword ptr [rbp - 0x10]
    r8 = t42;

    // 0x180c3cd70: setne al
    rax = t43;

    // 0x180c3cd73: or al, bl
    rax = t44;

    // 0x180c3cd75: and r9b, al
    r9 = t45;

    // 0x180c3cd78: movzx edi, r9b
    rdi = t46;

    // 0x180c3cd7c: or rdi, rcx
    rdi = v3755;

    // 0x180c3cd89: imul rcx, rdi
    rcx = t47;

    // 0x180c3cd97: add r8, rcx
    r8 = t48;

    // 0x180c3cd9a: mov rsi, r8
    rsi = v3772;

    // 0x180c3cda7: imul rcx, rdi
    rcx = t49;

    // 0x180c3cdb5: add rdi, rcx
    rdi = t50;

    // 0x180c3cdb8: mov r10, rdi
    r10 = v3790;

    // 0x180c3cdbe: or cl, al
    rcx = t44;

    // 0x180c3cdc0: movzx eax, cl
    rax = t51;

    // 0x180c3cdc3: or rax, rdx
    rax = v3811;

    // 0x180c3cdd0: imul rcx, rax
    rcx = t52;

    // 0x180c3cdde: add rax, rcx
    rax = t53;

    // 0x180c3cde1: mov rdx, rax
    rdx = v3828;

    // 0x180c3cdee: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2794;

    // 0x180c3ce0f: mov r11, rdi
    r11 = v3861;

    // 0x180c3ce3c: mov rdi, rax
    rdi = v3849;

    // 0x180c3ce4f: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v2673;

    // 0x180c3ce56: imul rsi, qword ptr [r13 + 0x10]
    rsi = t54;

    // 0x180c3ce7f: mov r9, qword ptr [r13 + 0x50]
    r9 = v2234;

    // 0x180c3ce98: add rsi, qword ptr [r13 + 0x78]
    rsi = t55;

    // 0x180c3cea3: imul r10, qword ptr [r13 + 0xb8]
    r10 = t56;

    // 0x180c3cecf: imul rdx, qword ptr [r13 + 0xf8]
    rdx = t57;

    // 0x180c3cefd: mov r15, r14
    r15 = v3631;

    // 0x180c3cf00: mov rsi, qword ptr [r13 + 0x178]
    rsi = v2057;

    // 0x180c3cf11: mov r12, rsi
    r12 = v4110;

    // 0x180c3cf14: and r12, rdx
    r12 = t58;

    // 0x180c3cf1e: lea r10, [rsi + 0x10c8]
    r10 = t59;

    // 0x180c3cf25: and r10, rdx
    r10 = t60;

    // 0x180c3cf28: mov r11, rsi
    r11 = v4110;

    // 0x180c3cf2b: shr r11, 0x24
    r11 = t61;

    // 0x180c3cf39: adc r11d, 0
    r11 = t62;

    // 0x180c3cf3d: shl r11, 0x24
    r11 = t63;

    // 0x180c3cf41: sub r10, rdi
    r10 = t64;

    // 0x180c3cf44: add r10, r11
    r10 = t65;

    // 0x180c3cf55: mov rax, rbx
    rax = v3840;

    // 0x180c3cf74: mov r12, rsi
    r12 = v4110;

    // 0x180c3cf77: sub rdi, rsi
    rdi = t66;

    // 0x180c3cf8b: lea r14, [rbx + rdi]
    r14 = t67;

    // 0x180c3cf8f: imul r14, rdx
    r14 = v4279;

    // 0x180c3cf93: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3272;

    // 0x180c3cf9a: add rbx, rdi
    rbx = v4271;

    // 0x180c3cf9d: sub rbx, rsi
    rbx = t68;

    // 0x180c3cfa0: sub rbx, r14
    rbx = t69;

    // 0x180c3cfa3: add r11, rsi
    r11 = t70;

    // 0x180c3cfad: add r11, r14
    r11 = t71;

    // 0x180c3cfb4: add r11, rbx
    r11 = v4330;

    // 0x180c3cfc4: sub rbx, rdi
    rbx = v4352;

    // 0x180c3cfd4: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x180c3cfdf: mov rdx, qword ptr [r13 + 0x38]
    rdx = v2050;

    // 0x180c3cfea: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x180c3cff8: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180c3d037: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2868;

    // 0x180c3d03f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4066;

    // 0x180c3d052: mov rax, qword ptr [rbp - 0x140]
    rax = v4085;

    // 0x180c3d089: add r14, rdi
    r14 = v4285;

    // 0x180c3d0a4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2794;

    // 0x180c3d0ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4250;

    // 0x180c3d0b2: sub rsi, rcx
    rsi = t72;

    // 0x180c3d0bf: add r8, rsi
    r8 = t73;

    // 0x180c3d0cc: add rax, r12
    rax = t74;

    // 0x180c3d0cf: add rax, rcx
    rax = t75;

    // 0x180c3d0d9: imul r8, qword ptr [rbp - 0x208]
    r8 = v4593;

    // 0x180c3d0e5: mov rax, rdi
    rax = v4285;

    // 0x180c3d0f9: mov rax, rdi
    rax = v4285;

    // 0x180c3d104: mov rsi, rdi
    rsi = v4285;

    // 0x180c3d11e: add r10, rcx
    r10 = v4723;

    // 0x180c3d121: mov rdi, r15
    rdi = v4108;

    // 0x180c3d154: add rsi, rcx
    rsi = v4809;

    // 0x180c3d157: mov rax, rsi
    rax = v4817;

    // 0x180c3d207: mov rdi, r8
    rdi = v5064;

    // 0x180c3d25b: mov rax, qword ptr [rbp - 0x90]
    rax = v4611;

    // 0x180c3d262: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4630;

    // 0x180c3d266: mov rax, qword ptr [rcx + rax]
    rax = v4549;

    // 0x180c3d2cb: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4476;

    // 0x180c3d2dd: mov rcx, qword ptr [rbp - 0x220]
    rcx = v4472;

    // 0x180c3d2f5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2794;

    // 0x180c3d360: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5064;

    // 0x180c3d418: mov rax, qword ptr [rbp - 0xf8]
    rax = v3272;

    // 0x180c3d434: mov rax, qword ptr [rbp - 0x18]
    rax = v4669;

    // 0x180c3d449: add rdx, rax
    rdx = v5898;

    // 0x180c3d44c: mov r8, rdx
    r8 = v5906;

    // 0x180c3d44f: mov rax, qword ptr [rbp - 0x68]
    rax = v4649;

    // 0x180c3d47e: add rsi, rdx
    rsi = v5936;

    // 0x180c3d481: mov rdx, qword ptr [rbp - 0x210]
    rdx = v4478;

    // 0x180c3d48c: mov r10, qword ptr [rbp - 0x10]
    r10 = v4860;

    // 0x180c3d4ac: mov r8, rdx
    r8 = v5961;

    // 0x180c3d4be: mov r9, rsi
    r9 = v5953;

    // 0x180c3d501: mov r15, r10
    r15 = v6116;

    // 0x180c3d5cc: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6025;

    // 0x180c3d628: mov rax, qword ptr [rbp - 0x48]
    rax = v6116;

    // 0x180c3d70d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3272;

    // 0x180c3d729: mov rax, qword ptr [rbp - 0x18]
    rax = v4669;

    // 0x180c3d73e: add rdx, rax
    rdx = v6970;

    // 0x180c3d741: mov rdi, rdx
    rdi = v6978;

    // 0x180c3d744: mov r15, qword ptr [rbp - 0x178]
    r15 = v4506;

    // 0x180c3d74e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4493;

    // 0x180c3d757: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4860;

    // 0x180c3d762: mov r9, r15
    r9 = v6988;

    // 0x180c3d77e: mov r15, rcx
    r15 = v6992;

    // 0x180c3d7cd: mov r10, rdx
    r10 = v7136;

    // 0x180c3d8a3: mov rax, qword ptr [rbp - 0x178]
    rax = v4506;

    // 0x180c3d8e5: mov rax, qword ptr [rbp - 0x78]
    rax = v4892;

    // 0x180c3d8f1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7174;

    // 0x180c3d955: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7484;

    // 0x180c3d95c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7462;

    // 0x180c3d9ce: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v5988;

    // 0x180c3da1b: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7030;

    // 0x180c3da26: mov rax, qword ptr [rbp - 0xf0]
    rax = v4110;

    // 0x180c3da2d: add rax, 0x10cc
    rax = t76;

    // 0x180c3da3d: and rax, rdi
    rax = t77;

    // 0x180c3da47: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4145;

    // 0x180c3da4e: adc ecx, 0
    rcx = t78;

    // 0x180c3da51: shl rcx, 0x24
    rcx = t79;

    // 0x180c3da55: sub rax, r9
    rax = t80;

    // 0x180c3da58: add rax, rcx
    rax = t81;

    // 0x180c3da5b: mov r8, qword ptr [rbp - 0x158]
    r8 = v2824;

    // 0x180c3da66: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3272;

    // 0x180c3da78: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4669;

    // 0x180c3da86: add rdx, rcx
    rdx = v8101;

    // 0x180c3da89: mov rdi, rdx
    rdi = v8109;

    // 0x180c3da92: mov rcx, qword ptr [rbp - 0x218]
    rcx = v4519;

    // 0x180c3da9b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4860;

    // 0x180c3dad6: mov r10, rsi
    r10 = v8201;

    // 0x180c3dae6: mov r14, rcx
    r14 = v8123;

    // 0x180c3dbc4: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2794;

    // 0x180c3dbe2: mov r13, rsi
    r13 = v8621;

    // 0x180c3dbe5: sub r13, qword ptr [rbp - 0xf0]
    r13 = t82;

    // 0x180c3dbec: mov rax, qword ptr [rbp - 0x228]
    rax = v3971;

    // 0x180c3dbf3: mov r8, rax
    r8 = v8639;

    // 0x180c3dbfa: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5213;

    // 0x180c3dbfe: mov rcx, rbx
    rcx = v8650;

    // 0x180c3dc05: mov rdx, rbx
    rdx = v8650;

    // 0x180c3dc18: mov r9, rax
    r9 = v8639;

    // 0x180c3dc1b: mov r11, rax
    r11 = v8639;

    // 0x180c3dc1e: sub r9, rbx
    r9 = v8680;

    // 0x180c3dc21: mov rax, r9
    rax = v8684;

    // 0x180c3dc8b: or r8, rax
    r8 = v8694;

    // 0x180c3dc98: mov r14, r8
    r14 = v8870;

    // 0x180c3dca2: mov rax, r14
    rax = v8888;

    // 0x180c3dcb2: mov r11, r14
    r11 = v8888;

    // 0x180c3dcd0: mov r15, r8
    r15 = v8870;

    // 0x180c3dcda: mov rax, r15
    rax = v8960;

    // 0x180c3dce1: mov r10, r15
    r10 = v8960;

    // 0x180c3dd0f: mov r15, r8
    r15 = v8870;

    // 0x180c3dd19: mov rax, r15
    rax = v9031;

    // 0x180c3dd20: mov r12, r15
    r12 = v9031;

    // 0x180c3dd5b: mov rax, r8
    rax = v9111;

    // 0x180c3dd62: mov r15, r8
    r15 = v9111;

    // 0x180c3dd96: add rsi, qword ptr [rbp - 0x40]
    rsi = t83;

    // 0x180c3dda8: lea rcx, [rax + r13]
    rcx = t84;

    // 0x180c3ddac: imul rcx, rdx
    rcx = v9222;

    // 0x180c3ddb0: mov r10, rdx
    r10 = v9218;

    // 0x180c3ddba: sub rsi, rcx
    rsi = t85;

    // 0x180c3ddbd: mov r8, qword ptr [rbp - 0x208]
    r8 = v4235;

    // 0x180c3ddc4: imul rsi, r8
    rsi = v9241;

    // 0x180c3ddc8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3272;

    // 0x180c3dde4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4669;

    // 0x180c3ddeb: add rdx, r13
    rdx = t86;

    // 0x180c3ddf2: add rdx, rdi
    rdx = v9292;

    // 0x180c3ddf5: sub rdx, rcx
    rdx = t87;

    // 0x180c3ddf8: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v8601;

    // 0x180c3ddff: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4110;

    // 0x180c3de06: add rdi, r15
    rdi = t88;

    // 0x180c3de09: add rdi, rcx
    rdi = t89;

    // 0x180c3de0c: sub rdx, rsi
    rdx = t90;

    // 0x180c3de0f: add rdi, rsi
    rdi = t91;

    // 0x180c3de12: mov r11, qword ptr [rbp - 0x158]
    r11 = v2824;

    // 0x180c3de1d: add rdi, rdx
    rdi = v9351;

    // 0x180c3de31: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2794;

    // 0x180c3de77: add rdx, rcx
    rdx = v9439;

    // 0x180c3de81: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4611;

    // 0x180c3de88: sub rdx, rax
    rdx = t92;

    // 0x180c3de8b: imul rdx, r10
    rdx = v9479;

    // 0x180c3de8f: lea rcx, [rdx + rbp]
    rcx = t93;

    // 0x180c3de93: add rcx, -0x370
    rcx = t94;

    // 0x180c3de9a: mov r12, rdx
    r12 = v9487;

    // 0x180c3dea4: mov rdx, rsi
    rdx = v9503;

    // 0x180c3dea7: sub rdx, rcx
    rdx = t95;

    // 0x180c3deaa: mov rbx, r8
    rbx = v9249;

    // 0x180c3dead: imul rbx, rdx
    rbx = v9507;

    // 0x180c3deb1: mov r14, rdx
    r14 = v9507;

    // 0x180c3decf: mov rdx, r15
    rdx = v9325;

    // 0x180c3ded2: sub rdx, rax
    rdx = t96;

    // 0x180c3dee2: add rdx, rax
    rdx = t97;

    // 0x180c3dee5: sub rdx, rbx
    rdx = t98;

    // 0x180c3dee8: sub rdx, r12
    rdx = t99;

    // 0x180c3def5: add rax, rdx
    rax = t100;

    // 0x180c3defb: add rbx, rcx
    rbx = t101;

    // 0x180c3df02: sub r14, rax
    r14 = v9606;

    // 0x180c3df05: add rbx, rax
    rbx = v9614;

    // 0x180c3df1f: mov rcx, r15
    rcx = v9325;

    // 0x180c3df22: add rcx, rax
    rcx = t102;

    // 0x180c3df25: and rcx, r9
    rcx = t103;

    // 0x180c3df2b: mov rax, qword ptr [rbp - 0x98]
    rax = v4145;

    // 0x180c3df32: adc eax, 0
    rax = t104;

    // 0x180c3df35: shl rax, 0x24
    rax = t105;

    // 0x180c3df39: sub rcx, rsi
    rcx = t106;

    // 0x180c3df3c: add rcx, rax
    rcx = t107;

    // 0x180c3df46: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4532;

    // 0x180c3df4f: mov rcx, qword ptr [rbp - 0x220]
    rcx = v4472;

    // 0x180c3df58: mov r12, qword ptr [rbp - 0x10]
    r12 = v4860;

    // 0x180c3df6f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4493;

    // 0x180c3df80: mov r15, rsi
    r15 = v9782;

    // 0x180c3df83: mov r14, qword ptr [rbp - 0x210]
    r14 = v4478;

    // 0x180c3df8a: mov rbx, qword ptr [rbp - 0x178]
    rbx = v4506;

    // 0x180c3dfa6: mov rax, rbx
    rax = v9799;

    // 0x180c3dfad: mov r9, qword ptr [rbp - 0x28]
    r9 = v7005;

    // 0x180c3dfcc: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v4476;

    // 0x180c3dfe7: mov rax, qword ptr [rbp - 0x218]
    rax = v4519;

    // 0x180c3dffc: mov rdx, r12
    rdx = v9753;

    // 0x180c3e02b: mov rax, rdx
    rax = v10023;

    // 0x180c3e02e: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v6025;

    // 0x180c3e063: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4532;

    // 0x180c3e075: mov rax, qword ptr [rbp - 0xf0]
    rax = v9721;

    // 0x180c3e095: mov r13, qword ptr [rbp - 0x18]
    r13 = v9769;

    // 0x180c3e0a1: mov r10, qword ptr [rbp - 0x40]
    r10 = v9834;

    // 0x180c3e0b2: mov r10, qword ptr [rbp - 0x78]
    r10 = v10003;

    // 0x180c3e0c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v10058;

    // 0x180c3e113: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5064;

    // 0x180c3e11a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7136;

    // 0x180c3e125: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6116;

    // 0x180c3e12f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5015;

    // 0x180c3e146: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7174;

    // 0x180c3e15b: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v8201;

    // 0x180c3e17d: mov rsi, rcx
    rsi = v10601;

    // 0x180c3e199: mov r8, r13
    r8 = v10242;

    // 0x180c3e1ab: mov rdi, rsi
    rdi = v10603;

    // 0x180c3e1b5: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v6165;

    // 0x180c3e1cc: mov r13, qword ptr [rbp - 0x40]
    r13 = v10260;

    // 0x180c3e1f4: mov r14, r8
    r14 = v10761;

    // 0x180c3e1f7: mov rax, r10
    rax = v10460;

    // 0x180c3e256: mov r14, qword ptr [rbp - 0x78]
    r14 = v10292;

    // 0x180c3e26d: mov r15, qword ptr [rbp - 0x58]
    r15 = v10464;

    // 0x180c3e274: mov r10, qword ptr [rbp - 0x18]
    r10 = v10654;

    // 0x180c3e288: mov rdx, rdi
    rdx = v10844;

    // 0x180c3e28b: mov r12, qword ptr [rbp - 0x10]
    r12 = v10748;

    // 0x180c3e2db: mov r11, qword ptr [rbp - 0x28]
    r11 = v10324;

    // 0x180c3e30b: mov r13, rdx
    r13 = v10966;

    // 0x180c3e317: mov r10, r12
    r10 = v10968;

    // 0x180c3e31c: mov rdx, r8
    rdx = v10989;

    // 0x180c3e323: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10912;

    // 0x180c3e361: mov rax, qword ptr [rbp - 0x188]
    rax = v10354;

    // 0x180c3e392: mov rax, qword ptr [rbp - 0x48]
    rax = v10485;

    // 0x180c3e396: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7174;

    // 0x180c3e3b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10654;

    // 0x180c3e3c2: mov r15, r13
    r15 = v11137;

    // 0x180c3e3dc: mov r13, rbx
    r13 = v11172;

    // 0x180c3e3e3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v11071;

    // 0x180c3e3f4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11297;

    // 0x180c3e434: mov rax, qword ptr [rbp - 0x180]
    rax = v10400;

    // 0x180c3e44c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10506;

    // 0x180c3e456: mov r11, qword ptr [rbp - 0x188]
    r11 = v10354;

    // 0x180c3e476: mov r10, r15
    r10 = v11370;

    // 0x180c3e47f: mov r15, qword ptr [rbp - 0x10]
    r15 = v10748;

    // 0x180c3e48e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10989;

    // 0x180c3e49b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v11193;

    // 0x180c3e4a6: mov r12, qword ptr [rbp - 0x198]
    r12 = v11284;

    // 0x180c3e4e7: mov r13, qword ptr [rbp - 0x150]
    r13 = v10686;

    // 0x180c3e507: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10912;

    // 0x180c3e51a: mov r15, qword ptr [rbp - 0x80]
    r15 = v11071;

    // 0x180c3e521: mov r11, rbx
    r11 = v11685;

    // 0x180c3e53a: mov r8, qword ptr [rbp - 0x120]
    r8 = v11539;

    // 0x180c3e590: mov rbx, qword ptr [rbp - 0x180]
    rbx = v10400;

    // 0x180c3e62f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11995;

    // 0x180c3e661: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4532;

    // 0x180c3e696: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7462;

    // 0x180c3e6ae: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5449;

    // 0x180c3e6b7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6474;

    // 0x180c3e6e4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v6494;

    // 0x180c3e6ee: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10779;

    // 0x180c3e6f5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10603;

    // 0x180c3e70c: mov r12, r14
    r12 = v12525;

    // 0x180c3e744: mov r14, rsi
    r14 = v12592;

    // 0x180c3e758: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10654;

    // 0x180c3e782: mov r15, qword ptr [rbp - 0x118]
    r15 = v10622;

    // 0x180c3e7ca: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v7583;

    // 0x180c3e7fb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5429;

    // 0x180c3e808: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12343;

    // 0x180c3e823: mov rax, rcx
    rax = v12898;

    // 0x180c3e863: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10748;

    // 0x180c3e88a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11084;

    // 0x180c3e89d: mov r15, qword ptr [rbp - 0x190]
    r15 = v11611;

    // 0x180c3e8b3: mov r13, qword ptr [rbp - 0x88]
    r13 = v10912;

    // 0x180c3e90f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12407;

    // 0x180c3e989: mov r9, qword ptr [rbp - 0x80]
    r9 = v11071;

    // 0x180c3e9f2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7484;

    // 0x180c3e9fb: mov r13, qword ptr [rbp - 0xe8]
    r13 = v12343;

    // 0x180c3ea05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12592;

    // 0x180c3ea69: mov rax, qword ptr [rbp - 0x2a8]
    rax = v8201;

    // 0x180c3eac8: mov r11, qword ptr [rbp - 0x198]
    r11 = v11284;

    // 0x180c3ead7: mov r8, qword ptr [rbp - 0x128]
    r8 = v12438;

    // 0x180c3eb48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12645;

    // 0x180c3eb99: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11539;

    // 0x180c3ebfb: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v12599;

    // 0x180c3ec7b: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v12465;

    // 0x180c3ecf5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13950;

    // 0x180c3ed57: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11995;

    // 0x180c3edad: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12592;

    // 0x180c3ede6: mov r14, qword ptr [rbp - 0x2e8]
    r14 = v8148;

    // 0x180c3ee02: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v9365;

    // 0x180c3ee09: mov r14, qword ptr [rbp - 0x2d0]
    r14 = v9458;

    // 0x180c3eea4: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v9634;

    // 0x180c3eeab: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v9653;

    // 0x180c3eeb2: mov r14, qword ptr [rdi + rsi]
    r14 = v14892;

    // 0x180c3eece: mov r8, qword ptr [rbp - 0x150]
    r8 = v12305;

    // 0x180c3eeed: mov rdi, r14
    rdi = v15113;

    // 0x180c3eef7: mov rax, rdi
    rax = v15197;

    // 0x180c3eefe: mov rdx, rdi
    rdx = v15197;

    // 0x180c3ef24: mov r9, r14
    r9 = v15113;

    // 0x180c3ef2e: mov rax, r9
    rax = v15261;

    // 0x180c3ef35: mov r10, r9
    r10 = v15261;

    // 0x180c3ef7d: mov r8, r14
    r8 = v15113;

    // 0x180c3ef87: mov rax, r8
    rax = v15370;

    // 0x180c3ef8e: mov r9, r8
    r9 = v15370;

    // 0x180c3efc8: mov r8, r14
    r8 = v15113;

    // 0x180c3efd2: mov rax, r8
    rax = v15464;

    // 0x180c3efd9: mov r9, r8
    r9 = v15464;

    // 0x180c3f019: mov r14, qword ptr [rbp - 0x310]
    r14 = v2792;

    // 0x180c3f020: mov r8, r14
    r8 = v15546;

    // 0x180c3f023: xor r8, rdi
    r8 = t108;

    // 0x180c3f026: imul r8, rdi
    r8 = t109;

    // 0x180c3f02a: mov rax, r8
    rax = v15557;

    // 0x180c3f02d: shr rax, 0x3c
    rax = t110;

    // 0x180c3f031: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2794;

    // 0x180c3f041: mov rsi, r8
    rsi = v15557;

    // 0x180c3f046: shr rsi, cl
    rsi = t111;

    // 0x180c3f049: mov ecx, eax
    rcx = t112;

    // 0x180c3f04b: shr rsi, cl
    rsi = t113;

    // 0x180c3f04e: xor rsi, r8
    rsi = t114;

    // 0x180c3f051: imul rsi, rdi
    rsi = t115;

    // 0x180c3f05f: mov r8, r14
    r8 = v15546;

    // 0x180c3f062: xor r8, rdi
    r8 = t116;

    // 0x180c3f065: imul r8, rdi
    r8 = t117;

    // 0x180c3f069: mov rax, r8
    rax = v15632;

    // 0x180c3f06c: shr rax, 0x3c
    rax = t118;

    // 0x180c3f070: mov r9, r8
    r9 = v15632;

    // 0x180c3f075: shr r9, cl
    r9 = t119;

    // 0x180c3f078: mov ecx, eax
    rcx = t120;

    // 0x180c3f07a: shr r9, cl
    r9 = t121;

    // 0x180c3f07d: xor r9, r8
    r9 = t122;

    // 0x180c3f080: imul r9, rdi
    r9 = t123;

    // 0x180c3f09c: mov rbx, r11
    rbx = v15677;

    // 0x180c3f09f: imul rbx, rax
    rbx = v15695;

    // 0x180c3f0a3: mov r12, qword ptr [rbp - 0x208]
    r12 = v4235;

    // 0x180c3f0c4: imul rdi, r11
    rdi = v15718;

    // 0x180c3f0dc: imul r13, rax
    r13 = v15726;

    // 0x180c3f0e4: xor rsi, r9
    rsi = t124;

    // 0x180c3f0f6: sete al
    rax = t125;

    // 0x180c3f0f9: mov r15, rax
    r15 = v15786;

    // 0x180c3f10a: mov r10, r14
    r10 = v15546;

    // 0x180c3f10d: xor r10, r8
    r10 = t126;

    // 0x180c3f110: imul r10, r8
    r10 = t127;

    // 0x180c3f114: mov rsi, r10
    rsi = v15812;

    // 0x180c3f117: shr rsi, 0x3c
    rsi = t128;

    // 0x180c3f11b: mov r11, r10
    r11 = v15812;

    // 0x180c3f120: shr r11, cl
    r11 = t129;

    // 0x180c3f123: mov ecx, esi
    rcx = t130;

    // 0x180c3f125: shr r11, cl
    r11 = t131;

    // 0x180c3f128: xor r11, r10
    r11 = t132;

    // 0x180c3f12b: imul r11, r8
    r11 = t133;

    // 0x180c3f12f: xor r11, r9
    r11 = t134;

    // 0x180c3f13f: sete r8b
    r8 = t135;

    // 0x180c3f154: mov r10, r14
    r10 = v15546;

    // 0x180c3f157: xor r10, rax
    r10 = t136;

    // 0x180c3f15a: imul r10, rax
    r10 = t137;

    // 0x180c3f15e: mov rsi, r10
    rsi = v15891;

    // 0x180c3f161: shr rsi, 0x3c
    rsi = t138;

    // 0x180c3f165: mov r11, r10
    r11 = v15891;

    // 0x180c3f16a: shr r11, cl
    r11 = t139;

    // 0x180c3f16d: mov ecx, esi
    rcx = t140;

    // 0x180c3f16f: shr r11, cl
    r11 = t141;

    // 0x180c3f172: xor r11, r10
    r11 = t142;

    // 0x180c3f175: imul r11, rax
    r11 = t143;

    // 0x180c3f179: mov eax, r15d
    rax = t144;

    // 0x180c3f17c: and al, r8b
    rax = t145;

    // 0x180c3f17f: and al, r12b
    rax = t146;

    // 0x180c3f182: xor r11, r9
    r11 = t147;

    // 0x180c3f194: sete sil
    rsi = t148;

    // 0x180c3f198: mov r15d, esi
    r15 = t149;

    // 0x180c3f1a8: mov r10, r14
    r10 = v15546;

    // 0x180c3f1ab: xor r10, r8
    r10 = t150;

    // 0x180c3f1ae: imul r10, r8
    r10 = t151;

    // 0x180c3f1b2: mov rsi, r10
    rsi = v16000;

    // 0x180c3f1b5: shr rsi, 0x3c
    rsi = t152;

    // 0x180c3f1b9: mov r11, r10
    r11 = v16000;

    // 0x180c3f1be: shr r11, cl
    r11 = t153;

    // 0x180c3f1c1: mov ecx, esi
    rcx = t154;

    // 0x180c3f1c3: shr r11, cl
    r11 = t155;

    // 0x180c3f1c6: xor r11, r10
    r11 = t156;

    // 0x180c3f1d3: mov rcx, r14
    rcx = v15546;

    // 0x180c3f1d6: xor rcx, rsi
    rcx = t157;

    // 0x180c3f1d9: imul rcx, rsi
    rcx = t158;

    // 0x180c3f1dd: mov rdx, rcx
    rdx = v16052;

    // 0x180c3f1e0: shr rdx, 0x3c
    rdx = t159;

    // 0x180c3f1e4: mov r14, rcx
    r14 = v16052;

    // 0x180c3f1e7: mov r10, rcx
    r10 = v16052;

    // 0x180c3f1ea: mov cl, byte ptr [rbp - 0x5b]
    rcx = t160;

    // 0x180c3f1ed: shr r14, cl
    r14 = t161;

    // 0x180c3f1f0: mov ecx, edx
    rcx = t162;

    // 0x180c3f1f2: shr r14, cl
    r14 = t163;

    // 0x180c3f1f5: imul r11, r8
    r11 = t164;

    // 0x180c3f1f9: xor r11, r9
    r11 = t165;

    // 0x180c3f203: xor r14, r10
    r14 = t166;

    // 0x180c3f206: imul r14, rsi
    r14 = t167;

    // 0x180c3f20a: xor r14, qword ptr [rbp - 0x328]
    r14 = t168;

    // 0x180c3f215: movzx eax, al
    rax = t169;

    // 0x180c3f218: and eax, r15d
    rax = t170;

    // 0x180c3f22c: add rsi, r11
    rsi = t171;

    // 0x180c3f22f: add rsi, rdi
    rsi = t172;

    // 0x180c3f232: imul rsi, rax
    rsi = t173;

    // 0x180c3f236: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v9540;

    // 0x180c3f245: sub rdi, rsi
    rdi = t174;

    // 0x180c3f252: add r9, rdi
    r9 = t175;

    // 0x180c3f264: lea rcx, [rdi + r14]
    rcx = t176;

    // 0x180c3f268: sub rcx, r9
    rcx = v16238;

    // 0x180c3f275: add r10, rcx
    r10 = t177;

    // 0x180c3f278: mov ecx, dword ptr [rbp - 0x1f0]
    rcx = t178;

    // 0x180c3f27e: and cl, byte ptr [rbp - 1]
    rcx = t179;

    // 0x180c3f281: and cl, dl
    rcx = t180;

    // 0x180c3f290: mov r12, rcx
    r12 = v16277;

    // 0x180c3f29b: mov r11, rdi
    r11 = v16203;

    // 0x180c3f29e: sub r11, r15
    r11 = v16303;

    // 0x180c3f2ab: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3272;

    // 0x180c3f2b2: xor rdx, r8
    rdx = v16313;

    // 0x180c3f2b9: mov rax, rdx
    rax = v16324;

    // 0x180c3f2c0: mov r14, rdx
    r14 = v16324;

    // 0x180c3f2d8: add rcx, r11
    rcx = t181;

    // 0x180c3f2ed: add rdi, r14
    rdi = t182;

    // 0x180c3f2f0: sub rdi, r9
    rdi = v16396;

    // 0x180c3f2f3: sub rdi, r10
    rdi = v16404;

    // 0x180c3f2f6: mov r8, qword ptr [rbp - 0x230]
    r8 = v3682;

    // 0x180c3f301: sub rdi, rcx
    rdi = v16412;

    // 0x180c3f30e: add rdx, rdi
    rdx = t183;

    // 0x180c3f31c: add rbx, rsi
    rbx = t184;

    // 0x180c3f31f: add rbx, r15
    rbx = v16460;

    // 0x180c3f322: add rbx, rcx
    rbx = v16468;

    // 0x180c3f32f: add rax, rbx
    rax = t185;

    // 0x180c3f332: mov rcx, qword ptr [rbp - 0x240]
    rcx = v3675;

    // 0x180c3f33d: add rax, rdx
    rax = v16486;

    // 0x180c3f344: mov rax, qword ptr [rbp - 0x50]
    rax = v15734;

    // 0x180c3f348: or rax, r13
    rax = v16519;

    // 0x180c3f34b: mov rdx, rax
    rdx = v16521;

    // 0x180c3f34e: or rdx, r8
    rdx = v16528;

    // 0x180c3f351: mov r8, qword ptr [rbp - 0x30]
    r8 = v16144;

    // 0x180c3f355: or r8, r12
    r8 = v16537;

    // 0x180c3f358: or rdx, rcx
    rdx = v16530;

    // 0x180c3f35b: or rdx, r8
    rdx = t186;

    // 0x180c3f365: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15677;

    // 0x180c3f36c: mov rcx, rdi
    rcx = v16571;

    // 0x180c3f36f: or rcx, rdx
    rcx = t187;

    // 0x180c3f37c: imul rdx, rcx
    rdx = t188;

    // 0x180c3f38a: add rsi, rdx
    rsi = t189;

    // 0x180c3f38d: imul rsi, qword ptr [rbp - 0x300]
    rsi = t190;

    // 0x180c3f3a6: add rdx, qword ptr [rbp - 0x318]
    rdx = t191;

    // 0x180c3f3ad: imul rdx, rcx
    rdx = t192;

    // 0x180c3f3d0: add rsi, rdx
    rsi = t193;

    // 0x180c3f3da: or r8, rax
    r8 = t194;

    // 0x180c3f3eb: mov rsi, qword ptr [rbp - 0x308]
    rsi = v4403;

    // 0x180c3f3f2: imul rcx, rsi
    rcx = t195;

    // 0x180c3f3f6: or r8, rdi
    r8 = t196;

    // 0x180c3f3f9: imul r8, rsi
    r8 = t197;

    // 0x180c3f40b: imul rdi, r8
    rdi = t198;

    // 0x180c3f40f: add rdi, rcx
    rdi = t199;

    // 0x180c3f419: imul rsi, rdx
    rsi = t200;

    // 0x180c3f41d: imul r8, rax
    r8 = t201;

    // 0x180c3f421: add r8, rsi
    r8 = t202;

    // 0x180c3f42b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4532;

    // 0x180c3f434: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4476;

    // 0x180c3f43d: mov rcx, qword ptr [rbp - 0x238]
    rcx = v4847;

    // 0x180c3f44b: mov r12, rcx
    r12 = v16759;

    // 0x180c3f44e: mov rdx, rsi
    rdx = v16744;

    // 0x180c3f451: sub rdx, rax
    rdx = v16770;

    // 0x180c3f454: mov rcx, rdi
    rcx = v16748;

    // 0x180c3f457: add rsi, rdi
    rsi = v16748;

    // 0x180c3f461: sub rsi, rax
    rsi = v16782;

    // 0x180c3f468: mov r15, qword ptr [rbp - 0x210]
    r15 = v4478;

    // 0x180c3f46f: add rdi, r15
    rdi = v16820;

    // 0x180c3f472: mov r8, qword ptr [rbp - 0x148]
    r8 = v4493;

    // 0x180c3f479: add rdi, r8
    rdi = v16830;

    // 0x180c3f47c: mov r10, qword ptr [rbp - 0x178]
    r10 = v4506;

    // 0x180c3f483: add rdi, r10
    rdi = v16840;

    // 0x180c3f493: add r9, rdx
    r9 = v16772;

    // 0x180c3f496: mov rsi, r9
    rsi = v16863;

    // 0x180c3f499: mov rbx, r9
    rbx = v16863;

    // 0x180c3f49c: sub rsi, rax
    rsi = v16871;

    // 0x180c3f4a3: mov r9, qword ptr [rbp - 0x218]
    r9 = v4519;

    // 0x180c3f4b5: mov r13, rbx
    r13 = v16873;

    // 0x180c3f4b8: sub rsi, rax
    rsi = v16905;

    // 0x180c3f4c2: sub rsi, r11
    rsi = v16909;

    // 0x180c3f4cc: add r10, rcx
    r10 = v16780;

    // 0x180c3f4cf: add r10, r8
    r10 = v16830;

    // 0x180c3f4d2: add rdi, r9
    rdi = v16894;

    // 0x180c3f4d5: mov rbx, qword ptr [rbp - 0x220]
    rbx = v4472;

    // 0x180c3f4e0: add rdi, rcx
    rdi = v16980;

    // 0x180c3f4e3: add r10, r9
    r10 = v16894;

    // 0x180c3f4e6: add rdx, r10
    rdx = v16990;

    // 0x180c3f4e9: mov r8, r10
    r8 = v16990;

    // 0x180c3f4ec: add r8, rcx
    r8 = v16980;

    // 0x180c3f4ef: sub rdx, rax
    rdx = v16998;

    // 0x180c3f4f2: sub rdx, r11
    rdx = v17016;

    // 0x180c3f4f5: sub r8, rax
    r8 = v17008;

    // 0x180c3f4f8: sub r8, r11
    r8 = v17032;

    // 0x180c3f4fb: add rax, r11
    rax = v16903;

    // 0x180c3f4fe: sub rdi, rax
    rdi = v16982;

    // 0x180c3f505: mov r14, rdx
    r14 = v17024;

    // 0x180c3f508: sub rdx, rax
    rdx = v17024;

    // 0x180c3f50b: sub r8, rax
    r8 = v17040;

    // 0x180c3f50e: sub rdi, rax
    rdi = v17056;

    // 0x180c3f51e: mov rcx, r8
    rcx = v17076;

    // 0x180c3f521: mov rdx, r8
    rdx = v17076;

    // 0x180c3f524: sub rcx, rax
    rcx = v17112;

    // 0x180c3f527: sub rdi, rax
    rdi = v17084;

    // 0x180c3f535: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6025;

    // 0x180c3f53e: add rax, rdi
    rax = v17124;

    // 0x180c3f541: sub rax, rsi
    rax = v17156;

    // 0x180c3f544: mov r15, rdi
    r15 = v17124;

    // 0x180c3f547: sub r15, rsi
    r15 = v17172;

    // 0x180c3f55a: mov r9, rax
    r9 = v17164;

    // 0x180c3f55d: sub r9, rsi
    r9 = v17204;

    // 0x180c3f560: mov r10, r9
    r10 = v17206;

    // 0x180c3f57c: mov r9, rcx
    r9 = v17235;

    // 0x180c3f57f: sub rcx, rbx
    rcx = v17235;

    // 0x180c3f589: mov r12, r13
    r12 = v16907;

    // 0x180c3f599: mov rbx, qword ptr [rbp - 0x20]
    rbx = v16875;

    // 0x180c3f5a0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v16909;

    // 0x180c3f5aa: mov r11, qword ptr [rbp - 0x10]
    r11 = v16928;

    // 0x180c3f5bf: mov r8, qword ptr [rbp - 0x148]
    r8 = v17068;

    // 0x180c3f5d7: mov rdx, rax
    rdx = v17164;

    // 0x180c3f619: mov rcx, r8
    rcx = v17333;

    // 0x180c3f61c: mov r8, qword ptr [rbp - 0x148]
    r8 = v17340;

    // 0x180c3f649: mov rdx, qword ptr [rbp - 0x140]
    rdx = v16782;

    // 0x180c3f658: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v17313;

    // 0x180c3f675: mov rsi, qword ptr [rbp - 0x178]
    rsi = v17245;

    // 0x180c3f6ae: or rax, rsi
    rax = v17618;

    // 0x180c3f6cd: mov rax, qword ptr [rbp - 0x130]
    rax = v16725;

    // 0x180c3f6d4: add rdx, rax
    rdx = t203;

    // 0x180c3f6d7: add rcx, rax
    rcx = t204;

    // 0x180c3f6e2: mov rax, qword ptr [rbp - 0x1b0]
    rax = v16698;

    // 0x180c3f6e9: add rax, rdx
    rax = v17761;

    // 0x180c3f6ec: sub rcx, rdx
    rcx = v17749;

    // 0x180c3f6f7: add rcx, rax
    rcx = v17763;

    // 0x180c3f6fa: mov rax, qword ptr [rbp - 0xf8]
    rax = v3272;

    // 0x180c3f733: mov rax, qword ptr [rbp - 0x200]
    rax = v9218;

    // 0x180c3f742: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v16553;

    // 0x180c3f749: imul rsi, r9
    rsi = t205;

    // 0x180c3f74d: or r9, rax
    r9 = v17848;

    // 0x180c3f750: or r9, rdx
    r9 = v17854;

    // 0x180c3f753: mov rdx, qword ptr [rbp - 0x330]
    rdx = v4416;

    // 0x180c3f75a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15113;

    // 0x180c3f761: sub rdx, rdi
    rdx = t206;

    // 0x180c3f764: imul r9, rdx
    r9 = t207;

    // 0x180c3f768: add rsi, qword ptr [rbp - 0x2f8]
    rsi = t208;

    // 0x180c3f776: mov edx, dword ptr [rbp - 0x1ec]
    rdx = t209;

    // 0x180c3f77c: and dl, byte ptr [rbp - 1]
    rdx = t210;

    // 0x180c3f77f: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v9540;

    // 0x180c3f786: and dl, sil
    rdx = t211;

    // 0x180c3f789: mov ebx, edx
    rbx = t212;

    // 0x180c3f78d: mov r8, qword ptr [rbp - 0x208]
    r8 = v4235;

    // 0x180c3f797: mov r10, qword ptr [rbp - 0x158]
    r10 = v2824;

    // 0x180c3f7ba: mov ebx, dword ptr [rbp - 0x1f0]
    rbx = t213;

    // 0x180c3f7db: mov edx, dword ptr [rbp - 0x34]
    rdx = t214;

    // 0x180c3f7de: and dl, byte ptr [rbp - 0x138]
    rdx = t215;

    // 0x180c3f7e4: and dl, r8b
    rdx = t216;

    // 0x180c3f7e7: movzx edx, dl
    rdx = t217;

    // 0x180c3f7ea: mov r8, qword ptr [rbp - 0x78]
    r8 = v15786;

    // 0x180c3f7ee: and r8d, edx
    r8 = t218;

    // 0x180c3f7f1: or r8d, esi
    r8 = t218;

    // 0x180c3f7f4: or r8d, ebx
    r8 = t219;

    // 0x180c3f7f7: or r8d, r14d
    r8 = t219;

    // 0x180c3f7fa: or r8, rax
    r8 = v18064;

    // 0x180c3f807: imul rsi, r8
    rsi = t220;

    // 0x180c3f80b: mov rax, r8
    rax = v18071;

    // 0x180c3f818: mul rdx
    rax = t221;
    rdx = t222;

    // 0x180c3f81b: add rdx, rsi
    rdx = t223;

    // 0x180c3f81e: add r9, rdi
    r9 = t224;

    // 0x180c3f82b: add rax, rsi
    rax = t225;

    // 0x180c3f838: adc rsi, rdx
    rsi = t226;

    // 0x180c3f842: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10214;

    // 0x180c3f849: mov r10, qword ptr [rbp - 0x150]
    r10 = v15232;

    // 0x180c3f854: mov rdx, qword ptr [rbp - 0x340]
    rdx = v4442;

    // 0x180c3f85f: mov r8, qword ptr [rbp - 0x348]
    r8 = v4429;

    // 0x180c3f874: add rdx, r8
    rdx = v18150;

    // 0x180c3f877: add rdx, rsi
    rdx = v18144;

    // 0x180c3f87a: mov r10, qword ptr [rbp - 0x18]
    r10 = v16277;

    // 0x180c3f87e: or r10, qword ptr [rbp - 0x98]
    r10 = v16221;

    // 0x180c3f885: mov r11, qword ptr [rbp - 0x350]
    r11 = v4455;

    // 0x180c3f8ac: add rsi, r11
    rsi = v18195;

    // 0x180c3f8af: sub r8, r11
    r8 = v18209;

    // 0x180c3f8b2: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v4476;

    // 0x180c3f8b9: mov rax, qword ptr [rbp - 0x220]
    rax = v4472;

    // 0x180c3f8c0: add r11, rax
    r11 = v18231;

    // 0x180c3f8c3: mov r10, qword ptr [rbp - 0x338]
    r10 = v4829;

    // 0x180c3f8ca: mov r14, qword ptr [rbp - 0x238]
    r14 = v16768;

    // 0x180c3f8d5: mov rbx, r11
    rbx = v18233;

    // 0x180c3f8d8: mov r13, r11
    r13 = v18233;

    // 0x180c3f8db: sub rbx, r10
    rbx = v18247;

    // 0x180c3f8f2: lea r15, [rbx + r14]
    r15 = v18270;

    // 0x180c3f8f6: mov r12, r15
    r12 = v18272;

    // 0x180c3f932: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v2673;

    // 0x180c3f939: mov rbx, qword ptr [rbp - 0x48]
    rbx = v16500;

    // 0x180c3f941: mov rbx, qword ptr [rbp - 0x368]
    rbx = v3929;

    // 0x180c3f94d: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v16598;

    // 0x180c3f959: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v16643;

    // 0x180c3f96d: mov rcx, qword ptr [rbp - 0x360]
    rcx = v4009;

    // 0x180c3f984: mov rcx, qword ptr [rbp - 0x358]
    rcx = v4051;

    // 0x180c3f993: mov rax, qword ptr [rbp - 0xf8]
    rax = v17884;

    // 0x180c3f9a2: mov rax, qword ptr [rbp - 0xd0]
    rax = v18154;

    // 0x180c3f9c0: or r10, r11
    r10 = v18312;

    // 0x180c3f9df: add rax, r8
    rax = v18523;

    // 0x180c3f9e2: add rcx, r8
    rcx = v18529;

    // 0x180c3f9e5: mov r15, qword ptr [rbp - 0x230]
    r15 = v3682;

    // 0x180c3f9f0: add rsi, rax
    rsi = v18551;

    // 0x180c3f9f3: sub rcx, rax
    rcx = v18541;

    // 0x180c3f9f6: mov r13, qword ptr [rbp - 0x240]
    r13 = v3675;

    // 0x180c3fa01: add rcx, rsi
    rcx = v18555;

    // 0x180c3fa0c: mov r9, qword ptr [rbp - 0x228]
    r9 = v3971;

    // 0x180c3fa13: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v16092;

    // 0x180c3fa1a: add rcx, r9
    rcx = t227;

    // 0x180c3fa27: add rax, rcx
    rax = t228;

    // 0x180c3fa34: mov r14, qword ptr [rbp - 0x90]
    r14 = v15677;

    // 0x180c3fa3b: imul r8, r14
    r8 = v18618;

    // 0x180c3fa3f: mov rcx, r8
    rcx = v18622;

    // 0x180c3fa42: mov rbx, qword ptr [rbp - 0x248]
    rbx = v4377;

    // 0x180c3fa59: imul rdi, qword ptr [rbp - 0x50]
    rdi = v18640;

    // 0x180c3fa61: mov rsi, r8
    rsi = v18652;

    // 0x180c3fa6e: add rax, r8
    rax = t229;

    // 0x180c3fa71: mov r11, qword ptr [rbp - 0x30]
    r11 = v16144;

    // 0x180c3fa75: imul rax, r11
    rax = t230;

    // 0x180c3fa79: sub rsi, rax
    rsi = t231;

    // 0x180c3fa86: add rdx, rsi
    rdx = t232;

    // 0x180c3fa89: add r8, qword ptr [rbp - 0x28]
    r8 = t233;

    // 0x180c3fa8d: mov r10, qword ptr [rbp - 0x98]
    r10 = v16221;

    // 0x180c3fa98: sub r8, rax
    r8 = t234;

    // 0x180c3fa9b: sub r8, rdx
    r8 = v18724;

    // 0x180c3faa8: add rsi, r8
    rsi = t235;

    // 0x180c3faab: add rax, rdi
    rax = t236;

    // 0x180c3fab3: sub rcx, rax
    rcx = t237;

    // 0x180c3fab6: sub rcx, rdx
    rcx = v18762;

    // 0x180c3fab9: sub rcx, rsi
    rcx = v18770;

    // 0x180c3fac6: add rdi, rcx
    rdi = t238;

    // 0x180c3facd: sub rcx, rdi
    rcx = v18778;

    // 0x180c3fada: add r8, rcx
    r8 = t239;

    // 0x180c3fae7: imul rcx, r14
    rcx = v18818;

    // 0x180c3faee: add rcx, rax
    rcx = t240;

    // 0x180c3faf1: add rcx, rdx
    rcx = v18832;

    // 0x180c3faf4: add rcx, rsi
    rcx = v18840;

    // 0x180c3faf7: add rcx, rdi
    rcx = v18848;

    // 0x180c3fb04: add rax, rcx
    rax = t241;

    // 0x180c3fb0b: mov rcx, r13
    rcx = v18571;

    // 0x180c3fb0e: add rax, r8
    rax = v18866;

    // 0x180c3fb2b: imul r15, r14
    r15 = v18903;

    // 0x180c3fb2f: mov r13, r14
    r13 = v18620;

    // 0x180c3fb3f: imul r14, qword ptr [rbp - 0x50]
    r14 = v18919;

    // 0x180c3fb54: imul rbx, r11
    rbx = t242;

    // 0x180c3fb77: sub r15, rbx
    r15 = t243;

    // 0x180c3fb84: add rdx, r15
    rdx = t244;

    // 0x180c3fb8b: mov r8, r10
    r8 = v18718;

    // 0x180c3fba6: add r10, r8
    r10 = v19003;

    // 0x180c3fba9: mov rax, qword ptr [rbp - 0x230]
    rax = v3682;

    // 0x180c3fbb4: sub r8, r10
    r8 = v18999;

    // 0x180c3fbc1: add r11, r8
    r11 = v19027;

    // 0x180c3fbc4: add r10, rdi
    r10 = v18955;

    // 0x180c3fbc7: add r10, r9
    r10 = v18997;

    // 0x180c3fbce: add r10, r11
    r10 = v19045;

    // 0x180c3fbd9: mov r11, qword ptr [rbp - 0x248]
    r11 = v4377;

    // 0x180c3fbe0: lea rdi, [r11 + rsi]
    rdi = v19076;

    // 0x180c3fbf5: add rsi, r8
    rsi = v19090;

    // 0x180c3fbf8: mov r9, qword ptr [rbp - 0x58]
    r9 = v16378;

    // 0x180c3fbfc: sub r9, rsi
    r9 = v19102;

    // 0x180c3fc0c: add r8, rdi
    r8 = v19078;

    // 0x180c3fc20: add rdi, rsi
    rdi = v19132;

    // 0x180c3fc4a: imul r9, r13
    r9 = v19184;

    // 0x180c3fc4e: sub r15, rdx
    r15 = v18973;

    // 0x180c3fc5b: add rsi, r15
    rsi = t245;

    // 0x180c3fc63: sub r15, rsi
    r15 = v19190;

    // 0x180c3fc70: add rdi, r15
    rdi = t246;

    // 0x180c3fc77: sub r15, rdi
    r15 = v19212;

    // 0x180c3fc84: add r8, r15
    r8 = t247;

    // 0x180c3fc95: add r9, rbx
    r9 = t248;

    // 0x180c3fc98: add r9, rdx
    r9 = v19272;

    // 0x180c3fc9b: add r9, rsi
    r9 = v19280;

    // 0x180c3fc9e: add r9, rdi
    r9 = v19288;

    // 0x180c3fca1: add r9, r8
    r9 = v19296;

    // 0x180c3fcae: add rax, r9
    rax = t249;

    // 0x180c3fcb1: add rax, qword ptr [rbp - 0x48]
    rax = t250;

    // 0x180c3fcbc: pop rbp
    rbp = v2057;

    // 0x180b93c56: mov rbp, rsp
    rbp = v19343;

    // 0x180b93c59: sub rsp, 0x1c0
    rsp = 0x7fff001fec70;

    // 0x180b93c60: mov r8, r12
    r8 = v18360;

    // 0x180b93c63: mov rax, qword ptr [r12]
    rax = v18362;

    // 0x180b93c6e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b93c7a: mov rax, qword ptr [r12 + 0x78]
    rax = v18401;

    // 0x180b93c83: mov rax, qword ptr [r12 + 0x80]
    rax = v17783;

    // 0x180b93c92: movups xmm0, xmmword ptr [r12 + 0x150]
    zmm0 = 0x0;

    // 0x180b93c9b: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v19144;

    // 0x180b93cb7: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180b93cd3: mov r12, rsi
    r12 = v19442;

    // 0x180b93cd6: sub r12, r9
    r12 = t251;

    // 0x180b93cd9: add rdx, r12
    rdx = t252;

    // 0x180b93ce6: add rdi, rdx
    rdi = t253;

    // 0x180b93d07: mov rax, r8
    rax = v19365;

    // 0x180b93d26: mov r8, qword ptr [rax + 0xc8]
    r8 = v18101;

    // 0x180b93d50: mov r8, qword ptr [rax + 0x170]
    r8 = v18462;

    // 0x180b93d5e: mov r8, qword ptr [rax + 0x188]
    r8 = v18178;

    // 0x180b93d6c: mov r8, qword ptr [rax + 0x180]
    r8 = v18475;

    // 0x180b93d7a: mov r8, qword ptr [rax + 0x198]
    r8 = v18880;

    // 0x180b93d8f: mov rcx, qword ptr [rax + 0x38]
    rcx = v18388;

    // 0x180b93da4: add rdi, r12
    rdi = t254;

    // 0x180b93db1: add r8, rdi
    r8 = t255;

    // 0x180b93dd8: add rdi, r12
    rdi = t256;

    // 0x180b93de5: add r8, rdi
    r8 = t257;

    // 0x180b93dfd: add rdx, r12
    rdx = t258;

    // 0x180b93e0a: add rdi, rdx
    rdi = t259;

    // 0x180b93e23: add rdx, r12
    rdx = t260;

    // 0x180b93e30: add rdi, rdx
    rdi = t261;

    // 0x180b93e49: add rdx, r12
    rdx = t262;

    // 0x180b93e56: add rdi, rdx
    rdi = t263;

    // 0x180b93e6f: mov rax, rsi
    rax = v19442;

    // 0x180b93e76: mov rdx, rsi
    rdx = v19442;

    // 0x180b93e79: neg rdx
    rdx = t264;

    // 0x180b93e7c: mov rsi, rdx
    rsi = v19920;

    // 0x180b93e7f: sub rsi, rdi
    rsi = t265;

    // 0x180b93e86: add rcx, rsi
    rcx = t266;

    // 0x180b93ebd: add rsi, rax
    rsi = t267;

    // 0x180b93ec0: add rsi, rdi
    rsi = t268;

    // 0x180b93ec3: mov rdi, rsi
    rdi = v20011;

    // 0x180b93ecd: mov rax, r9
    rax = v19453;

    // 0x180b93ed0: sub rdi, r9
    rdi = t269;

    // 0x180b93ed3: imul rdi, rcx
    rdi = v20034;

    // 0x180b93ee4: add r8, r12
    r8 = t270;

    // 0x180b93ee7: sub r8, rdi
    r8 = t271;

    // 0x180b93ef4: add r9, r8
    r9 = t272;

    // 0x180b93ef7: add rdi, rax
    rdi = t273;

    // 0x180b93f10: add rdi, r12
    rdi = t274;

    // 0x180b93f1d: add r8, rdi
    r8 = t275;

    // 0x180b93f20: imul r8, rcx
    r8 = v20131;

    // 0x180b93f31: add rdi, r12
    rdi = t276;

    // 0x180b93f34: sub rdi, r8
    rdi = t277;

    // 0x180b93f41: add r9, rdi
    r9 = t278;

    // 0x180b93f5e: mov rbx, rdi
    rbx = v20189;

    // 0x180b93f85: add r8, rax
    r8 = t279;

    // 0x180b93f90: add r14, rbx
    r14 = v20218;

    // 0x180b93fa4: add r9, r12
    r9 = t280;

    // 0x180b93fb1: add r8, r9
    r8 = t281;

    // 0x180b93fb4: imul r8, rcx
    r8 = v20291;

    // 0x180b93fc5: add r9, r12
    r9 = t282;

    // 0x180b93fc8: sub r9, r8
    r9 = t283;

    // 0x180b93fd5: add r11, r9
    r11 = t284;

    // 0x180b93fe5: add r8, rax
    r8 = t285;

    // 0x180b93fec: add r9, qword ptr [rbp - 0x70]
    r9 = t286;

    // 0x180b93ff4: add r9, rsi
    r9 = v20011;

    // 0x180b94015: add rdi, r12
    rdi = t287;

    // 0x180b94022: add r8, rdi
    r8 = t288;

    // 0x180b9403b: add rdi, r12
    rdi = t289;

    // 0x180b94048: add r8, rdi
    r8 = t290;

    // 0x180b9404b: imul r8, rcx
    r8 = v20470;

    // 0x180b9404f: mov r10, rcx
    r10 = v19999;

    // 0x180b94066: add rdi, r12
    rdi = t291;

    // 0x180b94069: sub rdi, r8
    rdi = t292;

    // 0x180b94076: add r9, rdi
    r9 = t293;

    // 0x180b94086: sub rdx, rdi
    rdx = t294;

    // 0x180b94093: mov r14, qword ptr [rbp - 0x10]
    r14 = v19442;

    // 0x180b94097: add r11, r14
    r11 = t295;

    // 0x180b9409a: add r11, rdi
    r11 = t296;

    // 0x180b9409d: add r8, rax
    r8 = t297;

    // 0x180b940a4: add rsi, rdx
    rsi = t298;

    // 0x180b940ab: add rsi, r11
    rsi = v20559;

    // 0x180b940bf: mov rcx, rax
    rcx = v20032;

    // 0x180b940c6: add rsi, rdx
    rsi = t299;

    // 0x180b940c9: mov dl, byte ptr [rbp - 0x18]
    rdx = t300;

    // 0x180b940cc: or dl, r15b
    rdx = t300;

    // 0x180b940eb: add rdx, r12
    rdx = t301;

    // 0x180b940f8: add rsi, rdx
    rsi = t302;

    // 0x180b940fb: imul rsi, r10
    rsi = v20688;

    // 0x180b9410c: add rdx, r12
    rdx = t303;

    // 0x180b9410f: sub rdx, rsi
    rdx = t304;

    // 0x180b9411c: add rdi, rdx
    rdi = t305;

    // 0x180b9411f: add rsi, rcx
    rsi = t306;

    // 0x180b94131: sub rdx, r14
    rdx = t307;

    // 0x180b94141: sub rdx, r11
    rdx = t308;

    // 0x180b9414e: add rsi, rdx
    rsi = t309;

    // 0x180b9415b: mov r8, rbx
    r8 = v20747;

    // 0x180b94161: mov rdx, rax
    rdx = v20667;

    // 0x180b9416a: mov r10, rbx
    r10 = v20747;

    // 0x180b9416d: mov r14, rbx
    r14 = v20747;

    // 0x180b94174: sub r10, rax
    r10 = v20814;

    // 0x180b9419b: or r10, r9
    r10 = v20880;

    // 0x180b9419e: mov r15, r10
    r15 = v20887;

    // 0x180b941a1: mov rbx, rdi
    rbx = v20848;

    // 0x180b941a8: mov r10, r14
    r10 = v20816;

    // 0x180b941e7: add r10, rcx
    r10 = v21005;

    // 0x180b941f1: mov rcx, r10
    rcx = v21027;

    // 0x180b941f8: or rcx, r15
    rcx = v20894;

    // 0x180b94205: mov r9, rcx
    r9 = v21055;

    // 0x180b94208: mov rdi, rcx
    rdi = v21055;

    // 0x180b9420b: xor r9, r8
    r9 = v21062;

    // 0x180b94212: mov rdx, r9
    rdx = v21075;

    // 0x180b94220: mov r10, r9
    r10 = v21075;

    // 0x180b94237: mov r14, rdi
    r14 = v21066;

    // 0x180b9423a: xor r14, rbx
    r14 = v21125;

    // 0x180b94241: mov rdx, r14
    rdx = v21136;

    // 0x180b94248: mov r15, r14
    r15 = v21136;

    // 0x180b9428f: mov r9, rdi
    r9 = v21066;

    // 0x180b94292: xor r9, r8
    r9 = v21226;

    // 0x180b94299: mov rdx, r9
    rdx = v21248;

    // 0x180b942a0: mov rbx, r9
    rbx = v21248;

    // 0x180b942b4: mov r15, r10
    r15 = v21176;

    // 0x180b942e3: mov r9, rdi
    r9 = v21066;

    // 0x180b942e6: xor r9, r8
    r9 = v21340;

    // 0x180b942ed: mov rdx, r9
    rdx = v21351;

    // 0x180b942f4: mov rbx, r9
    rbx = v21351;

    // 0x180b9432e: add r11, r12
    r11 = t310;

    // 0x180b9433b: add rcx, r11
    rcx = t311;

    // 0x180b94345: imul rsi, rdx
    rsi = v20778;

    // 0x180b94349: add rcx, rsi
    rcx = t312;

    // 0x180b94359: add rdx, r12
    rdx = t313;

    // 0x180b9435c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v21479;

    // 0x180b94368: sub rdx, rcx
    rdx = t314;

    // 0x180b94375: add rax, rdx
    rax = t315;

    // 0x180b94378: mov r10, rax
    r10 = v21535;

    // 0x180b94385: mov rbx, qword ptr [rbp - 0x60]
    rbx = v19393;

    // 0x180b94389: mov r9, rbx
    r9 = v21547;

    // 0x180b9438c: xor r9, r8
    r9 = t316;

    // 0x180b9438f: imul r9, r8
    r9 = t317;

    // 0x180b94393: mov rsi, r9
    rsi = v21558;

    // 0x180b94396: shr rsi, 0x3c
    rsi = t318;

    // 0x180b943a3: mov r11, r9
    r11 = v21558;

    // 0x180b943a8: shr r11, cl
    r11 = t319;

    // 0x180b943ab: mov ecx, esi
    rcx = t320;

    // 0x180b943ad: shr r11, cl
    r11 = t321;

    // 0x180b943b0: xor r11, r9
    r11 = t322;

    // 0x180b943b3: imul r11, r8
    r11 = t323;

    // 0x180b943b7: mov r15, r11
    r15 = v21616;

    // 0x180b943c4: mov r11, rbx
    r11 = v21547;

    // 0x180b943c7: mov rax, rbx
    rax = v21547;

    // 0x180b943ca: xor r11, r9
    r11 = t324;

    // 0x180b943cd: imul r11, r9
    r11 = t325;

    // 0x180b943d1: mov rsi, r11
    rsi = v21635;

    // 0x180b943d4: shr rsi, 0x3c
    rsi = t326;

    // 0x180b943d8: mov r8, r11
    r8 = v21635;

    // 0x180b943dd: shr r8, cl
    r8 = t327;

    // 0x180b943e0: mov ecx, esi
    rcx = t328;

    // 0x180b943e2: shr r8, cl
    r8 = t329;

    // 0x180b943e5: xor r8, r11
    r8 = t330;

    // 0x180b943f2: mov r14, rax
    r14 = v21626;

    // 0x180b943f5: xor r14, rbx
    r14 = t331;

    // 0x180b943f8: imul r14, rbx
    r14 = t332;

    // 0x180b943fc: mov rsi, r14
    rsi = v21687;

    // 0x180b943ff: shr rsi, 0x3c
    rsi = t333;

    // 0x180b94403: mov r11, r14
    r11 = v21687;

    // 0x180b94408: shr r11, cl
    r11 = t334;

    // 0x180b9440b: mov ecx, esi
    rcx = t335;

    // 0x180b9440d: shr r11, cl
    r11 = t336;

    // 0x180b94410: imul r8, r9
    r8 = t337;

    // 0x180b94414: xor r11, r14
    r11 = t338;

    // 0x180b94417: imul r11, rbx
    r11 = t339;

    // 0x180b9441b: xor r11, r8
    r11 = t340;

    // 0x180b94428: mov rbx, rax
    rbx = v21626;

    // 0x180b9442b: xor rbx, r9
    rbx = t341;

    // 0x180b9442e: imul rbx, r9
    rbx = t342;

    // 0x180b94432: mov rsi, rbx
    rsi = v21754;

    // 0x180b94435: shr rsi, 0x3c
    rsi = t343;

    // 0x180b94439: mov r14, rbx
    r14 = v21754;

    // 0x180b9443e: shr r14, cl
    r14 = t344;

    // 0x180b94441: mov ecx, esi
    rcx = t345;

    // 0x180b94443: shr r14, cl
    r14 = t346;

    // 0x180b94450: xor rcx, r11
    rcx = t347;

    // 0x180b94453: xor r14, rbx
    r14 = t348;

    // 0x180b94456: imul r14, r9
    r14 = t349;

    // 0x180b9445a: xor r14, r8
    r14 = t350;

    // 0x180b94467: xor rsi, r14
    rsi = t351;

    // 0x180b94473: xor r15, r8
    r15 = t352;

    // 0x180b94487: add r11, r15
    r11 = t353;

    // 0x180b9448c: or rsi, rcx
    rsi = t354;

    // 0x180b9448f: sete bl
    rbx = t355;

    // 0x180b9449c: mov r14, rax
    r14 = v21626;

    // 0x180b9449f: xor r14, r9
    r14 = t356;

    // 0x180b944a2: imul r14, r9
    r14 = t357;

    // 0x180b944a6: mov rsi, r14
    rsi = v21894;

    // 0x180b944a9: shr rsi, 0x3c
    rsi = t358;

    // 0x180b944ad: mov r15, r14
    r15 = v21894;

    // 0x180b944b2: shr r15, cl
    r15 = t359;

    // 0x180b944b5: mov ecx, esi
    rcx = t360;

    // 0x180b944b7: shr r15, cl
    r15 = t361;

    // 0x180b944ba: xor r15, r14
    r15 = t362;

    // 0x180b944bd: imul r15, r9
    r15 = t363;

    // 0x180b944c1: xor r15, r8
    r15 = t364;

    // 0x180b944d3: sete al
    rax = t365;

    // 0x180b944e0: mov r15, qword ptr [rbp - 0x108]
    r15 = v20667;

    // 0x180b944e7: mov r9, r15
    r9 = v21967;

    // 0x180b944ea: xor r9, r8
    r9 = v21965;

    // 0x180b944f1: mov rdx, r9
    rdx = v21978;

    // 0x180b944f8: mov rsi, r9
    rsi = v21978;

    // 0x180b94508: and eax, ebx
    rax = t366;

    // 0x180b9451b: mov r14, r15
    r14 = v21967;

    // 0x180b9451e: mov rdi, r15
    rdi = v21967;

    // 0x180b94521: xor r14, rbx
    r14 = v22032;

    // 0x180b94528: mov rdx, r14
    rdx = v22045;

    // 0x180b9452f: mov r12, r14
    r12 = v22045;

    // 0x180b9454b: imul r11, rax
    r11 = t367;

    // 0x180b94561: mov r13, qword ptr [rbp - 0xc0]
    r13 = v19999;

    // 0x180b9457c: sub r15, r11
    r15 = t368;

    // 0x180b9457f: imul r15, rcx
    r15 = v22152;

    // 0x180b945ab: mov r9, rdi
    r9 = v22036;

    // 0x180b945ae: xor r9, r8
    r9 = v22200;

    // 0x180b945b5: mov rdx, r9
    rdx = v22211;

    // 0x180b945bc: mov rbx, r9
    rbx = v22211;

    // 0x180b945cd: mov rax, qword ptr [rbp - 0x20]
    rax = t369;

    // 0x180b945d1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21824;

    // 0x180b945d5: mov rax, qword ptr [rcx + rax]
    rax = v16698;

    // 0x180b9460a: mov r9, rdi
    r9 = v22036;

    // 0x180b9460d: xor r9, r8
    r9 = v22310;

    // 0x180b94614: mov rdx, r9
    rdx = v22321;

    // 0x180b9461b: mov r10, r9
    r10 = v22321;

    // 0x180b94658: xor rdi, rax
    rdi = v22408;

    // 0x180b9465f: mov rdx, rdi
    rdx = v22417;

    // 0x180b94666: mov r9, rdi
    r9 = v22417;

    // 0x180b94682: add r15, r11
    r15 = t370;

    // 0x180b94685: sub r9, r15
    r9 = t371;

    // 0x180b94692: add rax, r9
    rax = t372;

    // 0x180b946ad: mov r8, qword ptr [rbp - 0x68]
    r8 = v21066;

    // 0x180b946b1: xor r8, rsi
    r8 = v22527;

    // 0x180b946b8: mov rdx, r8
    rdx = v22538;

    // 0x180b946bf: mov r10, r8
    r10 = v22538;

    // 0x180b946cd: add rax, r15
    rax = v22472;

    // 0x180b946e2: mov rcx, r10
    rcx = v22590;

    // 0x180b946e5: sub rcx, rax
    rcx = t373;

    // 0x180b946f2: add r10, rcx
    r10 = t374;

    // 0x180b946f5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21457;

    // 0x180b94700: imul r10, rcx
    r10 = v22620;

    // 0x180b94704: add r10, rax
    r10 = t375;

    // 0x180b94707: mov rax, qword ptr [rbp - 0xb0]
    rax = v19421;

    // 0x180b9470e: mov r13, qword ptr [rbp - 0x48]
    r13 = v19440;

    // 0x180b9471f: sub rcx, r10
    rcx = t376;

    // 0x180b94734: mov rax, qword ptr [rbp - 0x40]
    rax = v22250;

    // 0x180b94738: mov rcx, rax
    rcx = v22709;

    // 0x180b9473b: shr rcx, 0x30
    rcx = t377;

    // 0x180b94743: mov rdx, qword ptr [rbp - 0x78]
    rdx = v20747;

    // 0x180b94747: mov rcx, rdx
    rcx = v22731;

    // 0x180b9474e: mov r11, rcx
    r11 = v22735;

    // 0x180b94751: mov rsi, rax
    rsi = v22709;

    // 0x180b94754: mov r15, rax
    r15 = v22709;

    // 0x180b94757: shr rsi, 0x18
    rsi = t378;

    // 0x180b9475b: mov r8, rdx
    r8 = v22731;

    // 0x180b94783: sub r15d, edx
    r15 = t379;

    // 0x180b9478d: mov eax, r15d
    rax = t379;

    // 0x180b94790: and eax, edi
    rax = t380;

    // 0x180b9479e: seta bl
    rbx = t381;

    // 0x180b947a1: lea r14d, [rbx + rsi]
    r14 = t382;

    // 0x180b947a5: mov eax, r14d
    rax = t382;

    // 0x180b947a8: sub eax, r8d
    rax = t382;

    // 0x180b947ab: sub eax, r9d
    rax = t382;

    // 0x180b947b5: and eax, edi
    rax = t383;

    // 0x180b947cd: seta r12b
    r12 = t384;

    // 0x180b947da: sete al
    rax = t385;

    // 0x180b947dd: and eax, ebx
    rax = t386;

    // 0x180b947df: or eax, r12d
    rax = t387;

    // 0x180b947fa: mov r12, r11
    r12 = v22742;

    // 0x180b947fd: mov r11, qword ptr [rbp - 0x58]
    r11 = v22713;

    // 0x180b94801: add eax, r11d
    rax = t388;

    // 0x180b94804: sub eax, r14d
    rax = t388;

    // 0x180b9480e: mov r9, qword ptr [rbp - 0x28]
    r9 = v22694;

    // 0x180b94812: lea rbx, [r10 + r9]
    rbx = v22652;

    // 0x180b94820: sub r9, rbx
    r9 = t389;

    // 0x180b94823: mov ebx, eax
    rbx = t388;

    // 0x180b94825: shr ebx, 0xf
    rbx = t390;

    // 0x180b9482f: imul r9, rbx
    r9 = 0x0;

    // 0x180b94836: mov rax, qword ptr [rbp - 0x40]
    rax = v22250;

    // 0x180b9483a: sub r13d, eax
    r13 = t391;

    // 0x180b9483d: mov r14d, eax
    r14 = t392;

    // 0x180b94840: neg r14d
    r14 = t393;

    // 0x180b94843: and r13d, edi
    r13 = t394;

    // 0x180b9484f: setne bl
    rbx = t395;

    // 0x180b94858: seta r14b
    r14 = t396;

    // 0x180b9485c: add esi, ebx
    rsi = t397;

    // 0x180b9485e: mov r15d, r14d
    r15 = t398;

    // 0x180b94861: sub r15d, esi
    r15 = t399;

    // 0x180b94864: add r8d, r15d
    r8 = t399;

    // 0x180b94867: mov eax, r8d
    rax = t399;

    // 0x180b9486a: shl r8, 0x18
    r8 = t400;

    // 0x180b9486e: or r13, r8
    r13 = t401;

    // 0x180b94871: neg esi
    rsi = t402;

    // 0x180b94873: and eax, edi
    rax = t403;

    // 0x180b9487b: seta r8b
    r8 = t404;

    // 0x180b94888: sete al
    rax = t405;

    // 0x180b9488b: and eax, r14d
    rax = t406;

    // 0x180b9488e: or eax, r8d
    rax = t407;

    // 0x180b9489c: setne cl
    rcx = t408;

    // 0x180b9489f: sete r8b
    r8 = t409;

    // 0x180b948a3: and r8d, ebx
    r8 = t410;

    // 0x180b948a6: or r8d, ecx
    r8 = t411;

    // 0x180b948a9: add r8d, r11d
    r8 = t412;

    // 0x180b948ac: add eax, r12d
    rax = t407;

    // 0x180b948af: sub eax, r8d
    rax = t413;

    // 0x180b948b2: shl rax, 0x30
    rax = t414;

    // 0x180b948c0: and r13, rcx
    r13 = t415;

    // 0x180b948c3: or r13, rax
    r13 = t416;

    // 0x180b948d0: mov r8, r13
    r8 = v23373;

    // 0x180b948d3: xor r8, rdi
    r8 = t417;

    // 0x180b948d6: imul r8, rdi
    r8 = t418;

    // 0x180b948da: mov rsi, r8
    rsi = v23391;

    // 0x180b948dd: shr rsi, 0x3c
    rsi = t419;

    // 0x180b948e1: mov r15, qword ptr [rbp - 0xb0]
    r15 = v19421;

    // 0x180b948ee: add dl, 0x16
    rdx = 0xbb4e844e;

    // 0x180b948f1: mov rax, r8
    rax = v23391;

    // 0x180b948f6: shr rax, cl
    rax = t420;

    // 0x180b948f9: mov ecx, esi
    rcx = t421;

    // 0x180b948fb: shr rax, cl
    rax = t422;

    // 0x180b948fe: xor rax, r8
    rax = t423;

    // 0x180b9490b: mov rbx, r13
    rbx = v23373;

    // 0x180b9490e: xor rbx, r8
    rbx = t424;

    // 0x180b94911: imul rbx, r8
    rbx = t425;

    // 0x180b94915: mov rsi, rbx
    rsi = v23462;

    // 0x180b94918: shr rsi, 0x3c
    rsi = t426;

    // 0x180b9491c: mov r14, rbx
    r14 = v23462;

    // 0x180b94921: shr r14, cl
    r14 = t427;

    // 0x180b94924: mov ecx, esi
    rcx = t428;

    // 0x180b94926: shr r14, cl
    r14 = t429;

    // 0x180b94929: imul rax, rdi
    rax = t430;

    // 0x180b9492d: xor r14, rbx
    r14 = t431;

    // 0x180b94930: imul r14, r8
    r14 = t432;

    // 0x180b94934: xor r14, rax
    r14 = t433;

    // 0x180b94946: sete sil
    rsi = t434;

    // 0x180b9494a: mov r11d, esi
    r11 = t435;

    // 0x180b9495a: mov r8, r13
    r8 = v23373;

    // 0x180b9495d: xor r8, rdi
    r8 = t436;

    // 0x180b94960: imul r8, rdi
    r8 = t437;

    // 0x180b94964: mov rsi, r8
    rsi = v23558;

    // 0x180b94967: shr rsi, 0x3c
    rsi = t438;

    // 0x180b9496b: mov rbx, r8
    rbx = v23558;

    // 0x180b94970: shr rbx, cl
    rbx = t439;

    // 0x180b94973: mov ecx, esi
    rcx = t440;

    // 0x180b94975: shr rbx, cl
    rbx = t441;

    // 0x180b94978: xor rbx, r8
    rbx = t442;

    // 0x180b9497b: imul rbx, rdi
    rbx = t443;

    // 0x180b9497f: mov edi, r11d
    rdi = t435;

    // 0x180b94985: xor rbx, rax
    rbx = t444;

    // 0x180b94997: sete sil
    rsi = t445;

    // 0x180b9499b: mov r11d, esi
    r11 = t446;

    // 0x180b949ab: mov rbx, r13
    rbx = v23373;

    // 0x180b949ae: xor rbx, r8
    rbx = t447;

    // 0x180b949b1: imul rbx, r8
    rbx = t448;

    // 0x180b949b5: mov rsi, rbx
    rsi = v23659;

    // 0x180b949b8: shr rsi, 0x3c
    rsi = t449;

    // 0x180b949bc: mov r14, rbx
    r14 = v23659;

    // 0x180b949c1: shr r14, cl
    r14 = t450;

    // 0x180b949c4: mov ecx, esi
    rcx = t451;

    // 0x180b949c6: shr r14, cl
    r14 = t452;

    // 0x180b949c9: xor r14, rbx
    r14 = t453;

    // 0x180b949cc: imul r14, r8
    r14 = t454;

    // 0x180b949d0: xor r14, rax
    r14 = t455;

    // 0x180b949e5: sete sil
    rsi = t456;

    // 0x180b949ef: mov ecx, r11d
    rcx = t446;

    // 0x180b949f2: and ecx, esi
    rcx = t457;

    // 0x180b949f4: and ecx, edi
    rcx = 0x0;

    // 0x180b949f6: mov r11, rcx
    r11 = v23742;

    // 0x180b949f9: movabs rdi, 0x5729b96a89cb94b5
    rdi = 0x5729b96a89cb94b5;

    // 0x180b94a03: xor r13, rdi
    r13 = t458;

    // 0x180b94a06: imul r13, rdi
    r13 = t459;

    // 0x180b94a0a: mov rsi, r13
    rsi = v23760;

    // 0x180b94a0d: shr rsi, 0x3c
    rsi = t460;

    // 0x180b94a11: mov r8, r13
    r8 = v23760;

    // 0x1803be3f5: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x1803be3fa;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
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
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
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
    *(uint8_t*)0x7fff001feebf = t482;
    *(uint8_t*)0x7fff001feebe = t483;
    *(uint8_t*)0x7fff001feebd = t484;
    *(uint8_t*)0x7fff001feebc = t485;
    *(uint8_t*)0x7fff001feebb = t486;
    *(uint8_t*)0x7fff001feeba = t487;
    *(uint8_t*)0x7fff001feeb9 = t488;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t489;
    *(uint8_t*)0x7fff001feec6 = t490;
    *(uint8_t*)0x7fff001feec5 = t491;
    *(uint8_t*)0x7fff001feec4 = t492;
    *(uint8_t*)0x7fff001feec3 = t493;
    *(uint8_t*)0x7fff001feec2 = t494;
    *(uint8_t*)0x7fff001feec1 = t495;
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
    *(uint8_t*)0x7fff001feee7 = t496;
    *(uint8_t*)0x7fff001feee6 = t497;
    *(uint8_t*)0x7fff001feee5 = t498;
    *(uint8_t*)0x7fff001feee4 = t499;
    *(uint8_t*)0x7fff001feee3 = t500;
    *(uint8_t*)0x7fff001feee2 = t501;
    *(uint8_t*)0x7fff001feee1 = t502;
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
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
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
    *(uint8_t*)0x7fff001fef0f = t510;
    *(uint8_t*)0x7fff001fef0e = t511;
    *(uint8_t*)0x7fff001fef0d = t512;
    *(uint8_t*)0x7fff001fef0c = t513;
    *(uint8_t*)0x7fff001fef0b = t514;
    *(uint8_t*)0x7fff001fef0a = t515;
    *(uint8_t*)0x7fff001fef09 = t516;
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
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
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
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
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
    *(uint8_t*)0x7fff001fef7f = t531;
    *(uint8_t*)0x7fff001fef7e = t532;
    *(uint8_t*)0x7fff001fef7d = t533;
    *(uint8_t*)0x7fff001fef7c = t534;
    *(uint8_t*)0x7fff001fef7b = t535;
    *(uint8_t*)0x7fff001fef7a = t536;
    *(uint8_t*)0x7fff001fef79 = t537;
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
    *(uint8_t*)0x7fff001fefbf = t538;
    *(uint8_t*)0x7fff001fefbe = t539;
    *(uint8_t*)0x7fff001fefbd = t540;
    *(uint8_t*)0x7fff001fefbc = t541;
    *(uint8_t*)0x7fff001fefbb = t542;
    *(uint8_t*)0x7fff001fefba = t543;
    *(uint8_t*)0x7fff001fefb9 = t544;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803be404: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e157c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e158d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c3ca42: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c3ca5a: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xee;
    *(uint64_t*)0x7fff001feb78 = v2673;

    // 0x180c3ca6d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x66a2b94c845d309a;

    // 0x180c3ca76: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v2824;

    // 0x180c3caa5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2868;

    // 0x180c3caba: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb4f0594dd5240bf7;

    // 0x180c3caf3: mov ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x180c3cb1c: mov ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x180c3cb39: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = t547;
    *(uint8_t*)0x7fff001feb26 = t548;
    *(uint8_t*)0x7fff001feb25 = t549;
    *(uint8_t*)0x7fff001feb24 = t550;
    *(uint8_t*)0x7fff001feb23 = t551;
    *(uint8_t*)0x7fff001feb22 = t552;
    *(uint8_t*)0x7fff001feb21 = t553;
    *(uint64_t*)0x7fff001feb20 = v2792;

    // 0x180c3cb5e: mov ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x180c3cb8e: mov ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x180c3cb96: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = t556;
    *(uint8_t*)0x7fff001feb0e = t557;
    *(uint8_t*)0x7fff001feb0d = t558;
    *(uint8_t*)0x7fff001feb0c = t559;
    *(uint8_t*)0x7fff001feb0b = t560;
    *(uint8_t*)0x7fff001feb0a = t561;
    *(uint8_t*)0x7fff001feb09 = t562;
    *(uint64_t*)0x7fff001feb08 = v3024;

    // 0x180c3cbbc: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = t563;
    *(uint32_t*)0x7fff001fec44 = t564;

    // 0x180c3cbcf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v3225;

    // 0x180c3cbd3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t572;
    *(uint8_t*)0x7fff001fee2f = t572;

    // 0x180c3cbe9: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = t573;
    *(uint32_t*)0x7fff001fec40 = t574;

    // 0x180c3cc12: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x180c3cc81: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56b2bda86acea5d;

    // 0x180c3cc88: mov dword ptr [rbp - 0x29c], r10d
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x180c3cc9c: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3272;

    // 0x180c3cccd: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0xca;
    *(uint8_t*)0x7fff001feb16 = 0xdf;
    *(uint8_t*)0x7fff001feb15 = 0x6b;
    *(uint8_t*)0x7fff001feb14 = 0xfd;
    *(uint8_t*)0x7fff001feb13 = 0xd2;
    *(uint8_t*)0x7fff001feb12 = 0x1a;
    *(uint8_t*)0x7fff001feb11 = 0x3;
    *(uint64_t*)0x7fff001feb10 = v3408;

    // 0x180c3ccde: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb01948a4ca2c1987;

    // 0x180c3cd2d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e0b7ac0145bae3b;

    // 0x180c3cd33: mov dword ptr [rbp - 0x298], edx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x180c3cd4b: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3675;

    // 0x180c3cd58: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3682;

    // 0x180c3cd78: movzx edi, r9b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x180c3cdc0: movzx eax, cl
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x180c3ce5b: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = t579;
    *(uint8_t*)0x7fff001feace = t580;
    *(uint8_t*)0x7fff001feacd = t581;
    *(uint8_t*)0x7fff001feacc = t582;
    *(uint8_t*)0x7fff001feacb = t583;
    *(uint8_t*)0x7fff001feaca = t584;
    *(uint8_t*)0x7fff001feac9 = t585;
    *(uint64_t*)0x7fff001feac8 = v3929;

    // 0x180c3ce83: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x7f;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xb6;
    *(uint64_t*)0x7fff001fec08 = v3971;

    // 0x180c3ce9c: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = t586;
    *(uint8_t*)0x7fff001feb1e = t587;
    *(uint8_t*)0x7fff001feb1d = t588;
    *(uint8_t*)0x7fff001feb1c = t589;
    *(uint8_t*)0x7fff001feb1b = t590;
    *(uint8_t*)0x7fff001feb1a = t591;
    *(uint8_t*)0x7fff001feb19 = t592;
    *(uint64_t*)0x7fff001feb18 = v3990;

    // 0x180c3ceab: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = t593;
    *(uint8_t*)0x7fff001fead6 = t594;
    *(uint8_t*)0x7fff001fead5 = t595;
    *(uint8_t*)0x7fff001fead4 = t596;
    *(uint8_t*)0x7fff001fead3 = t597;
    *(uint8_t*)0x7fff001fead2 = t598;
    *(uint8_t*)0x7fff001fead1 = t599;
    *(uint64_t*)0x7fff001fead0 = v4009;

    // 0x180c3ced7: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t600;
    *(uint8_t*)0x7fff001feade = t601;
    *(uint8_t*)0x7fff001feadd = t602;
    *(uint8_t*)0x7fff001feadc = t603;
    *(uint8_t*)0x7fff001feadb = t604;
    *(uint8_t*)0x7fff001feada = t605;
    *(uint8_t*)0x7fff001fead9 = t606;
    *(uint64_t*)0x7fff001fead8 = v4051;

    // 0x180c3cee2: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4066;

    // 0x180c3ceee: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4085;

    // 0x180c3cf17: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v4116;

    // 0x180c3cf2f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t614;
    *(uint8_t*)0x7fff001fed9e = t615;
    *(uint8_t*)0x7fff001fed9d = t616;
    *(uint8_t*)0x7fff001fed9c = t617;
    *(uint8_t*)0x7fff001fed9b = t618;
    *(uint8_t*)0x7fff001fed9a = t619;
    *(uint8_t*)0x7fff001fed99 = t620;
    *(uint64_t*)0x7fff001fed98 = v4145;

    // 0x180c3cf36: cmp r10, r12
    *(bytes<0>*)<sym> = t621;

    // 0x180c3cf39: adc r11d, 0
    *(bytes<0>*)<sym> = t622;

    // 0x180c3cf67: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x1139f9255191ae20;

    // 0x180c3cf6d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4235;

    // 0x180c3cf7a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v4250;

    // 0x180c3cfa6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v4110;

    // 0x180c3cfd8: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x3a;
    *(uint8_t*)0x7fff001febee = 0x34;
    *(uint8_t*)0x7fff001febed = 0xe5;
    *(uint8_t*)0x7fff001febec = 0xdb;
    *(uint8_t*)0x7fff001febeb = 0x63;
    *(uint8_t*)0x7fff001febea = 0x89;
    *(uint8_t*)0x7fff001febe9 = 0xfa;
    *(uint64_t*)0x7fff001febe8 = v4377;

    // 0x180c3cfe3: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t637;
    *(uint8_t*)0x7fff001feb36 = t638;
    *(uint8_t*)0x7fff001feb35 = t639;
    *(uint8_t*)0x7fff001feb34 = t640;
    *(uint8_t*)0x7fff001feb33 = t641;
    *(uint8_t*)0x7fff001feb32 = t642;
    *(uint8_t*)0x7fff001feb31 = t643;
    *(uint64_t*)0x7fff001feb30 = v4390;

    // 0x180c3cff1: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = t644;
    *(uint8_t*)0x7fff001feb2e = t645;
    *(uint8_t*)0x7fff001feb2d = t646;
    *(uint8_t*)0x7fff001feb2c = t647;
    *(uint8_t*)0x7fff001feb2b = t648;
    *(uint8_t*)0x7fff001feb2a = t649;
    *(uint8_t*)0x7fff001feb29 = t650;
    *(uint64_t*)0x7fff001feb28 = v4403;

    // 0x180c3cfff: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = t651;
    *(uint8_t*)0x7fff001feb06 = t652;
    *(uint8_t*)0x7fff001feb05 = t653;
    *(uint8_t*)0x7fff001feb04 = t654;
    *(uint8_t*)0x7fff001feb03 = t655;
    *(uint8_t*)0x7fff001feb02 = t656;
    *(uint8_t*)0x7fff001feb01 = t657;
    *(uint64_t*)0x7fff001feb00 = v4416;

    // 0x180c3d00d: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v4429;

    // 0x180c3d01b: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v4442;

    // 0x180c3d029: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v4455;

    // 0x180c3d04b: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4478;

    // 0x180c3d05d: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4493;

    // 0x180c3d068: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4506;

    // 0x180c3d073: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4519;

    // 0x180c3d07e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4532;

    // 0x180c3d096: mov qword ptr [rax + r11], r14
    *(uint64_t*)0x7fff001fed58 = v4549;

    // 0x180c3d0d2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t658;
    *(uint8_t*)0x7fff001feda6 = t659;
    *(uint8_t*)0x7fff001feda5 = t660;
    *(uint8_t*)0x7fff001feda4 = t661;
    *(uint8_t*)0x7fff001feda3 = t662;
    *(uint8_t*)0x7fff001feda2 = t663;
    *(uint8_t*)0x7fff001feda1 = t664;
    *(uint64_t*)0x7fff001feda0 = v4611;

    // 0x180c3d0e1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t665;
    *(uint8_t*)0x7fff001fedee = t666;
    *(uint8_t*)0x7fff001feded = t667;
    *(uint8_t*)0x7fff001fedec = t668;
    *(uint8_t*)0x7fff001fedeb = t669;
    *(uint8_t*)0x7fff001fedea = t670;
    *(uint8_t*)0x7fff001fede9 = t671;
    *(uint64_t*)0x7fff001fede8 = v4630;

    // 0x180c3d0f5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4649;

    // 0x180c3d10a: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d110: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4669;

    // 0x180c3d144: cmp rsi, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d15e: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v4829;

    // 0x180c3d169: mov qword ptr [rbp - 0x238], rsi
    *(uint64_t*)0x7fff001febf8 = v4847;

    // 0x180c3d17d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x180c3d188: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4892;

    // 0x180c3d198: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180c3d1a2: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180c3d1d4: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4476;

    // 0x180c3d1e2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5015;

    // 0x180c3d1f0: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180c3d1f6: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4472;

    // 0x180c3d20a: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5064;

    // 0x180c3d219: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x180c3d236: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d253: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d26a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5213;

    // 0x180c3d277: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180c3d27a: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0xb8d;

    // 0x180c3d2a8: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d2d7: mov dword ptr [rbp - 0x294], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x180c3d311: mov qword ptr [rbp - 0x170], r9
    *(uint64_t*)0x7fff001fecc0 = v5429;

    // 0x180c3d31f: mov qword ptr [rbp - 0x1c0], r8
    *(uint64_t*)0x7fff001fec70 = v5449;

    // 0x180c3d33e: cmp word ptr [rbp - 0xbc], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d359: mov dword ptr [rbp - 0x1d0], r12d
    *(uint32_t*)0x7fff001fec60 = 0xdf0440ac;

    // 0x180c3d382: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d396: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d39f: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x20fbbf54;

    // 0x180c3d3ae: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d3d9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d3e5: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d3f4: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x374;

    // 0x180c3d430: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d4a3: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v5988;

    // 0x180c3d4c6: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180c3d504: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6116;

    // 0x180c3d50a: mov dword ptr [rbp - 0x284], edi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x180c3d510: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v6025;

    // 0x180c3d520: mov qword ptr [rbp - 0x1c8], rdi
    *(uint64_t*)0x7fff001fec68 = v6165;

    // 0x180c3d52a: mov dword ptr [rbp - 0x10c], r10d
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180c3d538: mov dword ptr [rbp - 0x198], r11d
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x180c3d553: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d567: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180c3d570: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d579: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d59c: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d5c6: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180c3d5d8: mov dword ptr [rbp - 0x290], edx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x180c3d5eb: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v6474;

    // 0x180c3d5f7: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v6494;

    // 0x180c3d610: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0xbfe;

    // 0x180c3d61d: cmp word ptr [rbp - 0x10c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d644: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d668: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d676: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d683: cmp r15w, word ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d69c: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3d6ca: cmp word ptr [rbp - 0x28], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d6e1: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3d725: cmp rdx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v6936;

    // 0x180c3d765: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7005;

    // 0x180c3d775: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v7030;

    // 0x180c3d78b: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180c3d7d0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7136;

    // 0x180c3d7d7: mov dword ptr [rbp - 0x6c], eax
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180c3d7e0: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v7174;

    // 0x180c3d814: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d822: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d82c: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d843: mov dword ptr [rbp - 0x200], eax
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180c3d858: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d883: mov dword ptr [rbp - 0x190], edi
    *(uint32_t*)0x7fff001feca0 = 0xca4;

    // 0x180c3d89f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7462;

    // 0x180c3d8af: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v7484;

    // 0x180c3d8bb: mov dword ptr [rbp - 0x278], edi
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x180c3d8c7: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x180c3d8d6: cmp word ptr [rbp - 0x6c], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d902: mov qword ptr [rbp - 0x2c8], r15
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0xdf;
    *(uint8_t*)0x7fff001feb6a = 0x4;
    *(uint8_t*)0x7fff001feb69 = 0x40;
    *(uint64_t*)0x7fff001feb68 = v7583;

    // 0x180c3d919: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d92d: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d950: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d991: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3d9a6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d9bb: cmp word ptr [rbp - 0xe0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d9f0: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3da40: cmp rax, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t672;

    // 0x180c3da4e: adc ecx, 0
    *(bytes<0>*)<sym> = t673;

    // 0x180c3da74: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3daae: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8148;

    // 0x180c3dad9: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8201;

    // 0x180c3dafe: cmp ax, r9w
    *(bytes<0>*)<sym> = 0xf185;

    // 0x180c3db07: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3db34: mov dword ptr [rbp - 0x27c], r11d
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x180c3db52: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xf35c;

    // 0x180c3db6a: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x582;

    // 0x180c3db76: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3db8a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3dbb3: mov dword ptr [rbp - 0x280], r12d
    *(uint8_t*)0x7fff001febb3 = 0x47;
    *(uint8_t*)0x7fff001febb2 = 0xca;
    *(uint8_t*)0x7fff001febb1 = 0x4e;
    *(uint8_t*)0x7fff001febb0 = 0x7b;
    *(uint32_t*)0x7fff001febb0 = 0x47ca4e7b;

    // 0x180c3dbce: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v8601;

    // 0x180c3dc27: cmp rax, rdx
    *(bytes<0>*)<sym> = v8694;

    // 0x180c3dc2e: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c3dc44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180c3ddb3: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9218;

    // 0x180c3dde0: cmp rdx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3de20: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t674;
    *(uint8_t*)0x7fff001fec8e = t675;
    *(uint8_t*)0x7fff001fec8d = t676;
    *(uint8_t*)0x7fff001fec8c = t677;
    *(uint8_t*)0x7fff001fec8b = t678;
    *(uint8_t*)0x7fff001fec8a = t679;
    *(uint8_t*)0x7fff001fec89 = t680;
    *(uint64_t*)0x7fff001fec88 = v9365;

    // 0x180c3de3b: mov qword ptr [rbp - 0x2f0], rbx
    *(uint8_t*)0x7fff001feb47 = 0xcf;
    *(uint8_t*)0x7fff001feb46 = 0xe4;
    *(uint8_t*)0x7fff001feb45 = 0x66;
    *(uint8_t*)0x7fff001feb44 = 0xc8;
    *(uint8_t*)0x7fff001feb43 = 0x4;
    *(uint8_t*)0x7fff001feb42 = 0xdb;
    *(uint8_t*)0x7fff001feb41 = 0x52;
    *(uint64_t*)0x7fff001feb40 = v9388;

    // 0x180c3de70: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0xf6;
    *(uint8_t*)0x7fff001feb3e = 0x5a;
    *(uint8_t*)0x7fff001feb3d = 0x66;
    *(uint8_t*)0x7fff001feb3c = 0xa8;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x27;
    *(uint8_t*)0x7fff001feb39 = 0x7;
    *(uint64_t*)0x7fff001feb38 = v9439;

    // 0x180c3de7a: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0xf6;
    *(uint8_t*)0x7fff001feb66 = 0x5a;
    *(uint8_t*)0x7fff001feb65 = 0x66;
    *(uint8_t*)0x7fff001feb64 = 0xa8;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x27;
    *(uint8_t*)0x7fff001feb61 = 0x7;
    *(uint64_t*)0x7fff001feb60 = v9458;

    // 0x180c3dec1: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xb4f0594dd5240bf8;

    // 0x180c3dec8: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v9540;

    // 0x180c3df08: mov qword ptr [rbp - 0x2e0], rbx
    *(uint8_t*)0x7fff001feb57 = t681;
    *(uint8_t*)0x7fff001feb56 = t682;
    *(uint8_t*)0x7fff001feb55 = t683;
    *(uint8_t*)0x7fff001feb54 = t684;
    *(uint8_t*)0x7fff001feb53 = t685;
    *(uint8_t*)0x7fff001feb52 = t686;
    *(uint8_t*)0x7fff001feb51 = t687;
    *(uint64_t*)0x7fff001feb50 = v9634;

    // 0x180c3df13: mov qword ptr [rbp - 0x2d8], r14
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v9653;

    // 0x180c3df28: cmp rcx, rax
    *(bytes<0>*)<sym> = t688;

    // 0x180c3df32: adc eax, 0
    *(bytes<0>*)<sym> = t689;

    // 0x180c3df3f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t690;
    *(uint8_t*)0x7fff001fed46 = t691;
    *(uint8_t*)0x7fff001fed45 = t692;
    *(uint8_t*)0x7fff001fed44 = t693;
    *(uint8_t*)0x7fff001fed43 = t694;
    *(uint8_t*)0x7fff001fed42 = t695;
    *(uint8_t*)0x7fff001fed41 = t696;
    *(uint64_t*)0x7fff001fed40 = v9721;

    // 0x180c3df6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9769;

    // 0x180c3dfa0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9834;

    // 0x180c3dff5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10003;

    // 0x180c3e00e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10058;

    // 0x180c3e084: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10214;

    // 0x180c3e0a8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10260;

    // 0x180c3e0b9: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v10292;

    // 0x180c3e0c7: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v10324;

    // 0x180c3e0d4: mov qword ptr [rbp - 0x188], r12
    *(uint64_t*)0x7fff001feca8 = v10354;

    // 0x180c3e0e8: mov dword ptr [rbp - 0x120], r15d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180c3e0f2: mov qword ptr [rbp - 0x180], r14
    *(uint64_t*)0x7fff001fecb0 = v10400;

    // 0x180c3e105: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x109;

    // 0x180c3e121: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10464;

    // 0x180c3e12b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v10485;

    // 0x180c3e138: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v10506;

    // 0x180c3e16a: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v10567;

    // 0x180c3e173: cmp word ptr [rbp - 0x150], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e182: cmp word ptr [rbp - 0x118], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e18f: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v10622;

    // 0x180c3e19c: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e1a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10654;

    // 0x180c3e1ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10603;

    // 0x180c3e1c3: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10686;

    // 0x180c3e1d6: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e1dd: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180c3e1e5: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e1ec: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10748;

    // 0x180c3e1fa: mov dword ptr [rbp - 0x1dc], r9d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180c3e204: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10779;

    // 0x180c3e20e: mov dword ptr [rbp - 0xac], r11d
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180c3e218: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x180c3e23b: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180c3e246: cmp word ptr [rbp - 0x108], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e251: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180c3e25a: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e262: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10912;

    // 0x180c3e293: mov dword ptr [rbp - 0x254], r9d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x180c3e2b2: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180c3e2be: mov dword ptr [rbp - 0x1e4], edi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x180c3e2cc: cmp word ptr [rbp - 0x138], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e2df: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e2e7: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v11071;

    // 0x180c3e2f2: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v11084;

    // 0x180c3e303: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180c3e31f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v10989;

    // 0x180c3e32e: mov dword ptr [rbp - 0x258], esi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180c3e341: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v11193;

    // 0x180c3e34f: mov dword ptr [rbp - 0xb4], eax
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180c3e359: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180c3e368: cmp ax, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e373: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180c3e378: cmp ax, word ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e383: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v11284;

    // 0x180c3e38e: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v11297;

    // 0x180c3e3b4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11339;

    // 0x180c3e3ea: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x180c3e40a: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180c3e414: mov dword ptr [rbp - 0x104], eax
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180c3e422: cmp word ptr [rbp - 0x1f8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e42c: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180c3e43b: cmp ax, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e445: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v11539;

    // 0x180c3e4ad: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v11457;

    // 0x180c3e4b8: mov dword ptr [rbp - 0x260], r9d
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180c3e4d6: mov dword ptr [rbp - 0xfc], eax
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180c3e4e1: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180c3e4f1: mov qword ptr [rbp - 0x190], r10
    *(uint64_t*)0x7fff001feca0 = v11611;

    // 0x180c3e544: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v11729;

    // 0x180c3e558: mov dword ptr [rbp - 0x188], edx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x180c3e566: cmp bx, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e570: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x180c3e580: cmp dword ptr [rbp - 0xb0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e589: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v11995;

    // 0x180c3e5ca: mov dword ptr [rbp - 0x264], edx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x180c3e5db: mov dword ptr [rbp - 0x268], edx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x180c3e5e8: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180c3e5f7: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180c3e605: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x180c3e613: cmp cx, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e61f: mov dword ptr [rbp - 0x164], eax
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x180c3e641: mov dword ptr [rbp - 0x160], edi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180c3e65a: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v12305;

    // 0x180c3e67a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12343;

    // 0x180c3e688: mov dword ptr [rbp - 0x15c], esi
    *(uint32_t*)0x7fff001fecd4 = 0x171;

    // 0x180c3e690: mov dword ptr [rbp - 0x168], edx
    *(uint32_t*)0x7fff001fecc8 = 0x171;

    // 0x180c3e6aa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12407;

    // 0x180c3e6c4: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v12438;

    // 0x180c3e6cf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v12465;

    // 0x180c3e6de: mov dword ptr [rbp - 0x1a0], edx
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180c3e704: cmp word ptr [rbp - 0x28c], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e72e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e73d: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v12599;

    // 0x180c3e747: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12592;

    // 0x180c3e751: cmp word ptr [rbp - 0x6c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e75f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12645;

    // 0x180c3e77c: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e79c: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e7b9: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e7dd: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e7f0: cmp r13w, word ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e838: cmp r13w, word ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e85d: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3e880: cmp word ptr [rbp - 0x284], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e8ce: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e8e6: cmp ax, word ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e900: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3e95c: cmp word ptr [rbp - 0xbc], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e9a2: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3e9ba: cmp ax, word ptr [rbp - 0x1e8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e9db: cmp eax, esi
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3ea86: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3ea93: cmp bx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eaa2: cmp bx, word ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eac1: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3eb3e: cmp word ptr [rbp - 0x10c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eb52: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13950;

    // 0x180c3ebb5: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3ebcd: cmp word ptr [rbp - 0xb8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3ebe7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3ecee: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3ed75: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3ed80: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v14734;

    // 0x180c3ed8d: cmp cx, word ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eda8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffff8de;

    // 0x180c3ee10: mov qword ptr [r11 + r8], r14
    *(uint64_t*)0x7fff001fed58 = v14892;

    // 0x180c3ee77: cmp word ptr [rbp - 0x168], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eea2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x722;

    // 0x180c3ef13: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v15232;

    // 0x180c3ef66: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c3ef76: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v15113;

    // 0x180c3efb8: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c3f049: mov ecx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x180c3f078: mov ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x180c3f08b: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v15677;

    // 0x180c3f0d8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15734;

    // 0x180c3f0e0: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v15747;

    // 0x180c3f0f3: cmp rsi, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x180c3f0fc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v15786;

    // 0x180c3f123: mov ecx, esi
    *(bytes<0>*)<sym> = t700;

    // 0x180c3f13c: cmp r11, rcx
    *(bytes<0>*)<sym> = t701;

    // 0x180c3f16d: mov ecx, esi
    *(bytes<0>*)<sym> = t702;

    // 0x180c3f179: mov eax, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x180c3f191: cmp r11, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x180c3f198: mov r15d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x180c3f19b: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedfc = t706;
    *(uint32_t*)0x7fff001fedfc = t705;

    // 0x180c3f1c1: mov ecx, esi
    *(bytes<0>*)<sym> = t707;

    // 0x180c3f1f0: mov ecx, edx
    *(bytes<0>*)<sym> = t708;

    // 0x180c3f1fc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t709;
    *(uint8_t*)0x7fff001fed6e = t710;
    *(uint8_t*)0x7fff001fed6d = t711;
    *(uint8_t*)0x7fff001fed6c = t712;
    *(uint8_t*)0x7fff001fed6b = t713;
    *(uint8_t*)0x7fff001fed6a = t714;
    *(uint8_t*)0x7fff001fed69 = t715;
    *(uint64_t*)0x7fff001fed68 = v16092;

    // 0x180c3f211: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t716;
    *(uint8_t*)0x7fff001fee0e = t717;
    *(uint8_t*)0x7fff001fee0d = t718;
    *(uint8_t*)0x7fff001fee0c = t719;
    *(uint8_t*)0x7fff001fee0b = t720;
    *(uint8_t*)0x7fff001fee0a = t721;
    *(uint8_t*)0x7fff001fee09 = t722;
    *(uint64_t*)0x7fff001fee08 = v16121;

    // 0x180c3f215: movzx eax, al
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x180c3f218: and eax, r15d
    *(bytes<0>*)<sym> = t725;

    // 0x180c3f21b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t726;
    *(uint8_t*)0x7fff001fee06 = t727;
    *(uint8_t*)0x7fff001fee05 = t728;
    *(uint8_t*)0x7fff001fee04 = t729;
    *(uint8_t*)0x7fff001fee03 = t730;
    *(uint8_t*)0x7fff001fee02 = t731;
    *(uint8_t*)0x7fff001fee01 = t732;
    *(uint64_t*)0x7fff001fee00 = v16144;

    // 0x180c3f25d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v16221;

    // 0x180c3f278: mov ecx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t574;

    // 0x180c3f293: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16277;

    // 0x180c3f2e9: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v16378;

    // 0x180c3f340: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t733;
    *(uint8_t*)0x7fff001fedee = t734;
    *(uint8_t*)0x7fff001feded = t735;
    *(uint8_t*)0x7fff001fedec = t736;
    *(uint8_t*)0x7fff001fedeb = t737;
    *(uint8_t*)0x7fff001fedea = t738;
    *(uint8_t*)0x7fff001fede9 = t739;
    *(uint64_t*)0x7fff001fede8 = v16500;

    // 0x180c3f35e: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t740;
    *(uint8_t*)0x7fff001fec76 = t741;
    *(uint8_t*)0x7fff001fec75 = t742;
    *(uint8_t*)0x7fff001fec74 = t743;
    *(uint8_t*)0x7fff001fec73 = t744;
    *(uint8_t*)0x7fff001fec72 = t745;
    *(uint8_t*)0x7fff001fec71 = t746;
    *(uint64_t*)0x7fff001fec70 = v16553;

    // 0x180c3f395: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t747;
    *(uint8_t*)0x7fff001fec66 = t748;
    *(uint8_t*)0x7fff001fec65 = t749;
    *(uint8_t*)0x7fff001fec64 = t750;
    *(uint8_t*)0x7fff001fec63 = t751;
    *(uint8_t*)0x7fff001fec62 = t752;
    *(uint8_t*)0x7fff001fec61 = t753;
    *(uint64_t*)0x7fff001fec60 = v16598;

    // 0x180c3f3d3: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t754;
    *(uint8_t*)0x7fff001fec6e = t755;
    *(uint8_t*)0x7fff001fec6d = t756;
    *(uint8_t*)0x7fff001fec6c = t757;
    *(uint8_t*)0x7fff001fec6b = t758;
    *(uint8_t*)0x7fff001fec6a = t759;
    *(uint8_t*)0x7fff001fec69 = t760;
    *(uint64_t*)0x7fff001fec68 = v16643;

    // 0x180c3f412: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t761;
    *(uint8_t*)0x7fff001fec86 = t762;
    *(uint8_t*)0x7fff001fec85 = t763;
    *(uint8_t*)0x7fff001fec84 = t764;
    *(uint8_t*)0x7fff001fec83 = t765;
    *(uint8_t*)0x7fff001fec82 = t766;
    *(uint8_t*)0x7fff001fec81 = t767;
    *(uint64_t*)0x7fff001fec80 = v16698;

    // 0x180c3f424: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t768;
    *(uint8_t*)0x7fff001fed06 = t769;
    *(uint8_t*)0x7fff001fed05 = t770;
    *(uint8_t*)0x7fff001fed04 = t771;
    *(uint8_t*)0x7fff001fed03 = t772;
    *(uint8_t*)0x7fff001fed02 = t773;
    *(uint8_t*)0x7fff001fed01 = t774;
    *(uint64_t*)0x7fff001fed00 = v16725;

    // 0x180c3f45a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16782;

    // 0x180c3f464: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v16801;

    // 0x180c3f49f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v16875;

    // 0x180c3f4bb: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v16909;

    // 0x180c3f4c5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v16928;

    // 0x180c3f511: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v17068;

    // 0x180c3f52a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v17116;

    // 0x180c3f54f: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v16768;

    // 0x180c3f582: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v17245;

    // 0x180c3f5b1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v17295;

    // 0x180c3f5b8: mov qword ptr [rbp - 0x1b8], r14
    *(uint64_t*)0x7fff001fec78 = v17313;

    // 0x180c3f5cc: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v17340;

    // 0x180c3f5e6: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v17397;

    // 0x180c3f5ef: cmp qword ptr [rbp - 0x40], r12
    *(bytes<0>*)<sym> = v16801;

    // 0x180c3f5f9: cmp qword ptr [rbp - 0x218], rcx
    *(bytes<0>*)<sym> = v4519;

    // 0x180c3f607: cmp rbx, r13
    *(bytes<0>*)<sym> = v17277;

    // 0x180c3f610: cmp r11, rcx
    *(bytes<0>*)<sym> = v17295;

    // 0x180c3f623: cmp rcx, r8
    *(bytes<0>*)<sym> = v17497;

    // 0x180c3f62c: cmp qword ptr [rbp - 0x68], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f637: cmp r15, rdx
    *(bytes<0>*)<sym> = v17390;

    // 0x180c3f641: cmp qword ptr [rbp - 0x20], rdx
    *(bytes<0>*)<sym> = v17397;

    // 0x180c3f650: cmp rdx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v17562;

    // 0x180c3f65f: cmp r8, rcx
    *(bytes<0>*)<sym> = v17580;

    // 0x180c3f665: cmp rdi, r15
    *(bytes<0>*)<sym> = v17383;

    // 0x180c3f67f: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f685: cmp rdx, qword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = v17562;

    // 0x180c3f68f: cmp r8, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v17580;

    // 0x180c3f696: cmp rdi, qword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = v17383;

    // 0x180c3f6a0: cmp r9, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v17415;

    // 0x180c3f76f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t775;
    *(uint8_t*)0x7fff001fed3e = t776;
    *(uint8_t*)0x7fff001fed3d = t777;
    *(uint8_t*)0x7fff001fed3c = t778;
    *(uint8_t*)0x7fff001fed3b = t779;
    *(uint8_t*)0x7fff001fed3a = t780;
    *(uint8_t*)0x7fff001fed39 = t781;
    *(uint64_t*)0x7fff001fed38 = v17884;

    // 0x180c3f776: mov edx, dword ptr [rbp - 0x1ec]
    *(bytes<0>*)<sym> = t564;

    // 0x180c3f789: mov ebx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x180c3f7ba: mov ebx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t574;

    // 0x180c3f7db: mov edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t705;

    // 0x180c3f7e7: movzx edx, dl
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x180c3f7ee: and r8d, edx
    *(bytes<0>*)<sym> = t785;

    // 0x180c3f7f4: or r8d, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x180c3f86d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v18154;

    // 0x180c3f90c: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f921: cmp r11, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f928: cmp r13, rax
    *(bytes<0>*)<sym> = v18249;

    // 0x180c3f92f: cmp r13, rbx
    *(bytes<0>*)<sym> = v18249;

    // 0x180c3f93d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t787;
    *(uint8_t*)0x7fff001fee46 = t788;
    *(uint8_t*)0x7fff001fee45 = t789;
    *(uint8_t*)0x7fff001fee44 = t790;
    *(uint8_t*)0x7fff001fee43 = t791;
    *(uint8_t*)0x7fff001fee42 = t792;
    *(uint8_t*)0x7fff001fee41 = t793;
    *(uint64_t*)0x7fff001fee40 = v18362;

    // 0x180c3f948: mov qword ptr [r12 + 0x10], rbx
    *(uint8_t*)0x7fff001fee57 = t794;
    *(uint8_t*)0x7fff001fee56 = t795;
    *(uint8_t*)0x7fff001fee55 = t796;
    *(uint8_t*)0x7fff001fee54 = t797;
    *(uint8_t*)0x7fff001fee53 = t798;
    *(uint8_t*)0x7fff001fee52 = t799;
    *(uint8_t*)0x7fff001fee51 = t800;
    *(uint64_t*)0x7fff001fee50 = v18375;

    // 0x180c3f954: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t801;
    *(uint8_t*)0x7fff001fee7e = t802;
    *(uint8_t*)0x7fff001fee7d = t803;
    *(uint8_t*)0x7fff001fee7c = t804;
    *(uint8_t*)0x7fff001fee7b = t805;
    *(uint8_t*)0x7fff001fee7a = t806;
    *(uint8_t*)0x7fff001fee79 = t807;
    *(uint64_t*)0x7fff001fee78 = v18388;

    // 0x180c3f960: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t808;
    *(uint8_t*)0x7fff001feebe = t809;
    *(uint8_t*)0x7fff001feebd = t810;
    *(uint8_t*)0x7fff001feebc = t811;
    *(uint8_t*)0x7fff001feebb = t812;
    *(uint8_t*)0x7fff001feeba = t813;
    *(uint8_t*)0x7fff001feeb9 = t814;
    *(uint64_t*)0x7fff001feeb8 = v18401;

    // 0x180c3f965: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t815;
    *(uint8_t*)0x7fff001feec6 = t816;
    *(uint8_t*)0x7fff001feec5 = t817;
    *(uint8_t*)0x7fff001feec4 = t818;
    *(uint8_t*)0x7fff001feec3 = t819;
    *(uint8_t*)0x7fff001feec2 = t820;
    *(uint8_t*)0x7fff001feec1 = t821;
    *(uint64_t*)0x7fff001feec0 = v17783;

    // 0x180c3f974: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t822;
    *(uint8_t*)0x7fff001feefe = t823;
    *(uint8_t*)0x7fff001feefd = t824;
    *(uint8_t*)0x7fff001feefc = t825;
    *(uint8_t*)0x7fff001feefb = t826;
    *(uint8_t*)0x7fff001feefa = t827;
    *(uint8_t*)0x7fff001feef9 = t828;
    *(uint64_t*)0x7fff001feef8 = v18425;

    // 0x180c3f97c: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t829;
    *(uint8_t*)0x7fff001fef0e = t830;
    *(uint8_t*)0x7fff001fef0d = t831;
    *(uint8_t*)0x7fff001fef0c = t832;
    *(uint8_t*)0x7fff001fef0b = t833;
    *(uint8_t*)0x7fff001fef0a = t834;
    *(uint8_t*)0x7fff001fef09 = t835;
    *(uint64_t*)0x7fff001fef08 = v18101;

    // 0x180c3f98b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t836;
    *(uint8_t*)0x7fff001fef3e = t837;
    *(uint8_t*)0x7fff001fef3d = t838;
    *(uint8_t*)0x7fff001fef3c = t839;
    *(uint8_t*)0x7fff001fef3b = t840;
    *(uint8_t*)0x7fff001fef3a = t841;
    *(uint8_t*)0x7fff001fef39 = t842;
    *(uint64_t*)0x7fff001fef38 = v18449;

    // 0x180c3f99a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v18462;

    // 0x180c3f9a9: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v18475;

    // 0x180c3f9b4: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v18178;

    // 0x180c3fa04: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v18577;

    // 0x180c3fb11: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t850;
    *(uint8_t*)0x7fff001fefde = t851;
    *(uint8_t*)0x7fff001fefdd = t852;
    *(uint8_t*)0x7fff001fefdc = t853;
    *(uint8_t*)0x7fff001fefdb = t854;
    *(uint8_t*)0x7fff001fefda = t855;
    *(uint8_t*)0x7fff001fefd9 = t856;
    *(uint64_t*)0x7fff001fefd8 = v18880;

    // 0x180c3fbd1: mov qword ptr [r12 + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = 0x86;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0x51;
    *(uint8_t*)0x7fff001fefe4 = 0x3e;
    *(uint8_t*)0x7fff001fefe3 = 0xb4;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xc6;
    *(uint64_t*)0x7fff001fefe0 = v19057;

    // 0x180c3fc23: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x6e;
    *(uint8_t*)0x7fff001fefee = 0x8e;
    *(uint8_t*)0x7fff001fefed = 0x6;
    *(uint8_t*)0x7fff001fefec = 0xd9;
    *(uint8_t*)0x7fff001fefeb = 0xbb;
    *(uint8_t*)0x7fff001fefea = 0x4e;
    *(uint8_t*)0x7fff001fefe9 = 0x84;
    *(uint64_t*)0x7fff001fefe8 = v19144;

    // 0x180c3fc38: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0xe2;
    *(uint8_t*)0x7fff001feff6 = 0x32;
    *(uint8_t*)0x7fff001feff5 = 0x8c;
    *(uint8_t*)0x7fff001feff4 = 0xc0;
    *(uint8_t*)0x7fff001feff3 = 0x59;
    *(uint8_t*)0x7fff001feff2 = 0x4a;
    *(uint8_t*)0x7fff001feff1 = 0x3f;
    *(uint64_t*)0x7fff001feff0 = v19165;

    // 0x180b93c55: push rbp
    *(uint8_t*)0x7fff001fee37 = t857;
    *(uint8_t*)0x7fff001fee36 = t858;
    *(uint8_t*)0x7fff001fee35 = t859;
    *(uint8_t*)0x7fff001fee34 = t860;
    *(uint8_t*)0x7fff001fee33 = t861;
    *(uint8_t*)0x7fff001fee32 = t862;
    *(uint8_t*)0x7fff001fee31 = t863;
    *(uint64_t*)0x7fff001fee30 = v19338;

    // 0x180b93c67: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t864;
    *(uint8_t*)0x7fff001fed1e = t865;
    *(uint8_t*)0x7fff001fed1d = t866;
    *(uint8_t*)0x7fff001fed1c = t867;
    *(uint8_t*)0x7fff001fed1b = t868;
    *(uint8_t*)0x7fff001fed1a = t869;
    *(uint8_t*)0x7fff001fed19 = t870;
    *(uint64_t*)0x7fff001fed18 = v19367;

    // 0x180b93c73: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v19380;

    // 0x180b93c7f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t871;
    *(uint8_t*)0x7fff001fedd6 = t872;
    *(uint8_t*)0x7fff001fedd5 = t873;
    *(uint8_t*)0x7fff001fedd4 = t874;
    *(uint8_t*)0x7fff001fedd3 = t875;
    *(uint8_t*)0x7fff001fedd2 = t876;
    *(uint8_t*)0x7fff001fedd1 = t877;
    *(uint64_t*)0x7fff001fedd0 = v19393;

    // 0x180b93c8b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t878;
    *(uint8_t*)0x7fff001fed66 = t879;
    *(uint8_t*)0x7fff001fed65 = t880;
    *(uint8_t*)0x7fff001fed64 = t881;
    *(uint8_t*)0x7fff001fed63 = t882;
    *(uint8_t*)0x7fff001fed62 = t883;
    *(uint8_t*)0x7fff001fed61 = t884;
    *(uint64_t*)0x7fff001fed60 = v19406;

    // 0x180b93cb0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd6595dae250be0a;

    // 0x180b93d11: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19508;

    // 0x180b93d1f: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19521;

    // 0x180b93d2d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t885;
    *(uint8_t*)0x7fff001fecce = t886;
    *(uint8_t*)0x7fff001feccd = t887;
    *(uint8_t*)0x7fff001feccc = t888;
    *(uint8_t*)0x7fff001feccb = t889;
    *(uint8_t*)0x7fff001fecca = t890;
    *(uint8_t*)0x7fff001fecc9 = t891;
    *(uint64_t*)0x7fff001fecc8 = v19534;

    // 0x180b93d3b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19547;

    // 0x180b93d49: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19560;

    // 0x180b93d57: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t892;
    *(uint8_t*)0x7fff001feca6 = t893;
    *(uint8_t*)0x7fff001feca5 = t894;
    *(uint8_t*)0x7fff001feca4 = t895;
    *(uint8_t*)0x7fff001feca3 = t896;
    *(uint8_t*)0x7fff001feca2 = t897;
    *(uint8_t*)0x7fff001feca1 = t898;
    *(uint64_t*)0x7fff001feca0 = v19573;

    // 0x180b93d65: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v19586;

    // 0x180b93d73: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v19599;

    // 0x180b93d81: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v19506;

    // 0x180b93d88: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t899;
    *(uint8_t*)0x7fff001fec96 = t900;
    *(uint8_t*)0x7fff001fec95 = t901;
    *(uint8_t*)0x7fff001fec94 = t902;
    *(uint8_t*)0x7fff001fec93 = t903;
    *(uint8_t*)0x7fff001fec92 = t904;
    *(uint8_t*)0x7fff001fec91 = t905;
    *(uint64_t*)0x7fff001fec90 = v19612;

    // 0x180b93d93: mov qword ptr [rdi + r9], rdx
    *(uint64_t*)0x7fff001fec70 = v19498;

    // 0x180b93dc7: mov dword ptr [r8 + r9], edi
    *(uint32_t*)0x7fff001fec70 = 0x5f90e9f2;

    // 0x180b93dec: mov qword ptr [r8 + r9], rdx
    *(uint64_t*)0x7fff001fec70 = v19498;

    // 0x180b93e72: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t906;
    *(uint8_t*)0x7fff001fee26 = t907;
    *(uint8_t*)0x7fff001fee25 = t908;
    *(uint8_t*)0x7fff001fee24 = t909;
    *(uint8_t*)0x7fff001fee23 = t910;
    *(uint8_t*)0x7fff001fee22 = t911;
    *(uint8_t*)0x7fff001fee21 = t912;
    *(uint64_t*)0x7fff001fee20 = v19442;

    // 0x180b93e82: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t913;
    *(uint8_t*)0x7fff001fedc6 = t914;
    *(uint8_t*)0x7fff001fedc5 = t915;
    *(uint8_t*)0x7fff001fedc4 = t916;
    *(uint8_t*)0x7fff001fedc3 = t917;
    *(uint8_t*)0x7fff001fedc2 = t918;
    *(uint8_t*)0x7fff001fedc1 = t919;
    *(uint64_t*)0x7fff001fedc0 = v19930;

    // 0x180b93e89: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t920;
    *(uint8_t*)0x7fff001fed8e = t921;
    *(uint8_t*)0x7fff001fed8d = t922;
    *(uint8_t*)0x7fff001fed8c = t923;
    *(uint8_t*)0x7fff001fed8b = t924;
    *(uint8_t*)0x7fff001fed8a = t925;
    *(uint8_t*)0x7fff001fed89 = t926;
    *(uint64_t*)0x7fff001fed88 = v19949;

    // 0x180b93e9a: cmp r13, r8
    *(bytes<0>*)<sym> = 0xd7ab06f05ee6e41;

    // 0x180b93ead: cmp r13, r8
    *(bytes<0>*)<sym> = 0xd7ab06f05ee6e42;

    // 0x180b93ec6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t927;
    *(uint8_t*)0x7fff001fed9e = t928;
    *(uint8_t*)0x7fff001fed9d = t929;
    *(uint8_t*)0x7fff001fed9c = t930;
    *(uint8_t*)0x7fff001fed9b = t931;
    *(uint8_t*)0x7fff001fed9a = t932;
    *(uint8_t*)0x7fff001fed99 = t933;
    *(uint64_t*)0x7fff001fed98 = v20011;

    // 0x180b93efe: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x121f = 0x0;
    *(uint8_t*)0x121e = 0x0;
    *(uint8_t*)0x121d = 0x0;
    *(uint8_t*)0x121c = 0x0;
    *(uint8_t*)0x121b = 0x0;
    *(uint8_t*)0x121a = 0x0;
    *(uint8_t*)0x1219 = 0x0;
    *(uint8_t*)0x1218 = 0x0;
    *(uint8_t*)0x1217 = 0x0;
    *(uint8_t*)0x1216 = 0x0;
    *(uint8_t*)0x1215 = 0x0;
    *(uint8_t*)0x1214 = 0x0;
    *(uint8_t*)0x1213 = 0x0;
    *(uint8_t*)0x1212 = 0x0;
    *(uint8_t*)0x1211 = 0x0;
    *(uint128_t*)0x1210 = 0x0;

    // 0x180b93f7e: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20218;

    // 0x180b93f93: mov qword ptr [r9 + r8], r14
    *(uint8_t*)0x1227 = 0x0;
    *(uint8_t*)0x1226 = 0x0;
    *(uint8_t*)0x1225 = 0x0;
    *(uint8_t*)0x1224 = 0x0;
    *(uint8_t*)0x1223 = 0x0;
    *(uint8_t*)0x1222 = 0x0;
    *(uint8_t*)0x1221 = 0x0;
    *(uint64_t*)0x1220 = v20253;

    // 0x180b93ff7: mov qword ptr [r11 + r8], r9
    *(uint8_t*)0xffffffffffffffb7 = t934;
    *(uint8_t*)0xffffffffffffffb6 = t935;
    *(uint8_t*)0xffffffffffffffb5 = t936;
    *(uint8_t*)0xffffffffffffffb4 = t937;
    *(uint8_t*)0xffffffffffffffb3 = t938;
    *(uint8_t*)0xffffffffffffffb2 = t939;
    *(uint8_t*)0xffffffffffffffb1 = t940;
    *(uint64_t*)0xffffffffffffffb0 = v20372;

    // 0x180b94029: movups xmmword ptr [r8 + rax], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180b94052: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19999;

    // 0x180b940ae: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x1127 = t941;
    *(uint8_t*)0x1126 = t942;
    *(uint8_t*)0x1125 = t943;
    *(uint8_t*)0x1124 = t944;
    *(uint8_t*)0x1123 = t945;
    *(uint8_t*)0x1122 = t946;
    *(uint8_t*)0x1121 = t947;
    *(uint64_t*)0x1120 = v20591;

    // 0x180b940c2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v20032;

    // 0x180b940cf: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19440;

    // 0x180b94170: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20747;

    // 0x180b94177: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v20667;

    // 0x180b941b3: cmp rdi, r8
    *(bytes<0>*)<sym> = v20848;

    // 0x180b941ba: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b941c8: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20953;

    // 0x180b941d2: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20894;

    // 0x180b941d6: cmp r15, r9
    *(bytes<0>*)<sym> = v20894;

    // 0x180b941ea: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21027;

    // 0x180b94272: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9427b: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180b9428b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21066;

    // 0x180b942b7: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v21176;

    // 0x180b942ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b942d3: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180b94320: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b94327: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x180b94341: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v21457;

    // 0x180b94364: add qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t948;
    *(uint8_t*)0x7fff001fee16 = t949;
    *(uint8_t*)0x7fff001fee15 = t950;
    *(uint8_t*)0x7fff001fee14 = t951;
    *(uint8_t*)0x7fff001fee13 = t952;
    *(uint8_t*)0x7fff001fee12 = t953;
    *(uint8_t*)0x7fff001fee11 = t954;
    *(uint64_t*)0x7fff001fee10 = t369;

    // 0x180b943ab: mov ecx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x180b943e0: mov ecx, esi
    *(bytes<0>*)<sym> = t956;

    // 0x180b9440b: mov ecx, esi
    *(bytes<0>*)<sym> = t957;

    // 0x180b94441: mov ecx, esi
    *(bytes<0>*)<sym> = t958;

    // 0x180b9446f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v21824;

    // 0x180b94476: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t959;
    *(uint8_t*)0x7fff001fecd6 = t960;
    *(uint8_t*)0x7fff001fecd5 = t961;
    *(uint8_t*)0x7fff001fecd4 = t962;
    *(uint8_t*)0x7fff001fecd3 = t963;
    *(uint8_t*)0x7fff001fecd2 = t964;
    *(uint8_t*)0x7fff001fecd1 = t965;
    *(uint64_t*)0x7fff001fecd0 = v21839;

    // 0x180b944b5: mov ecx, esi
    *(bytes<0>*)<sym> = t966;

    // 0x180b944d0: cmp r15, rcx
    *(bytes<0>*)<sym> = t967;

    // 0x180b94508: and eax, ebx
    *(bytes<0>*)<sym> = t968;

    // 0x180b9450a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t969;
    *(uint8_t*)0x7fff001fecde = t970;
    *(uint8_t*)0x7fff001fecdd = t971;
    *(uint8_t*)0x7fff001fecdc = t972;
    *(uint8_t*)0x7fff001fecdb = t973;
    *(uint8_t*)0x7fff001fecda = t974;
    *(uint8_t*)0x7fff001fecd9 = t975;
    *(uint64_t*)0x7fff001fecd8 = v22014;

    // 0x180b9454f: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x6e;
    *(uint8_t*)0x7fff001fed86 = 0x8e;
    *(uint8_t*)0x7fff001fed85 = 0x6;
    *(uint8_t*)0x7fff001fed84 = 0xd9;
    *(uint8_t*)0x7fff001fed83 = 0xbb;
    *(uint8_t*)0x7fff001fed82 = 0x4e;
    *(uint8_t*)0x7fff001fed81 = 0x84;
    *(uint64_t*)0x7fff001fed80 = v19421;

    // 0x180b9456b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22132;

    // 0x180b94596: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x88;
    *(uint8_t*)0x7fff001fed06 = 0xef;
    *(uint8_t*)0x7fff001fed05 = 0x72;
    *(uint8_t*)0x7fff001fed04 = 0xbe;
    *(uint8_t*)0x7fff001fed03 = 0x86;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x97;
    *(uint64_t*)0x7fff001fed00 = v22180;

    // 0x180b945d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t976;
    *(uint8_t*)0x7fff001fedf6 = t977;
    *(uint8_t*)0x7fff001fedf5 = t978;
    *(uint8_t*)0x7fff001fedf4 = t979;
    *(uint8_t*)0x7fff001fedf3 = t980;
    *(uint8_t*)0x7fff001fedf2 = t981;
    *(uint8_t*)0x7fff001fedf1 = t982;
    *(uint64_t*)0x7fff001fedf0 = v22250;

    // 0x180b945f6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x48;
    *(uint8_t*)0x7fff001fed0e = 0xe7;
    *(uint8_t*)0x7fff001fed0d = 0x2d;
    *(uint8_t*)0x7fff001fed0c = 0xe6;
    *(uint8_t*)0x7fff001fed0b = 0x95;
    *(uint8_t*)0x7fff001fed0a = 0xa8;
    *(uint8_t*)0x7fff001fed09 = 0xbe;
    *(uint64_t*)0x7fff001fed08 = v22290;

    // 0x180b94642: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x92;
    *(uint8_t*)0x7fff001fed16 = 0x60;
    *(uint8_t*)0x7fff001fed15 = 0x27;
    *(uint8_t*)0x7fff001fed14 = 0x40;
    *(uint8_t*)0x7fff001fed13 = 0x5f;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0x7d;
    *(uint64_t*)0x7fff001fed10 = v22381;

    // 0x180b9466c: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180b9469b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22505;

    // 0x180b946db: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x16;
    *(uint8_t*)0x7fff001fece6 = 0xb2;
    *(uint8_t*)0x7fff001fece5 = 0x74;
    *(uint8_t*)0x7fff001fece4 = 0xd9;
    *(uint8_t*)0x7fff001fece3 = 0x66;
    *(uint8_t*)0x7fff001fece2 = 0x8e;
    *(uint8_t*)0x7fff001fece1 = 0x3a;
    *(uint64_t*)0x7fff001fece0 = v22590;

    // 0x180b946fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22630;

    // 0x180b94725: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22681;

    // 0x180b94730: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22694;

    // 0x180b9473f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t983;
    *(uint8_t*)0x7fff001fedde = t984;
    *(uint8_t*)0x7fff001feddd = t985;
    *(uint8_t*)0x7fff001feddc = t986;
    *(uint8_t*)0x7fff001feddb = t987;
    *(uint8_t*)0x7fff001fedda = t988;
    *(uint8_t*)0x7fff001fedd9 = t989;
    *(uint64_t*)0x7fff001fedd8 = v22713;

    // 0x180b9476c: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180b94783: sub r15d, edx
    *(bytes<0>*)<sym> = t990;

    // 0x180b94786: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t991;
    *(uint8_t*)0x7fff001fecfe = t992;
    *(uint8_t*)0x7fff001fecfd = t993;
    *(uint8_t*)0x7fff001fecfc = t994;
    *(uint8_t*)0x7fff001fecfb = t995;
    *(uint8_t*)0x7fff001fecfa = t996;
    *(uint8_t*)0x7fff001fecf9 = t997;
    *(uint64_t*)0x7fff001fecf8 = v22818;

    // 0x180b94790: and eax, edi
    *(bytes<0>*)<sym> = t998;

    // 0x180b94792: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t999;
    *(uint8_t*)0x7fff001fed3e = t1000;
    *(uint8_t*)0x7fff001fed3d = t1001;
    *(uint8_t*)0x7fff001fed3c = t1002;
    *(uint8_t*)0x7fff001fed3b = t1003;
    *(uint8_t*)0x7fff001fed3a = t1004;
    *(uint8_t*)0x7fff001fed39 = t1005;
    *(uint64_t*)0x7fff001fed38 = v22840;

    // 0x180b9479b: cmp r14d, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x180b947a1: lea r14d, [rbx + rsi]
    *(bytes<0>*)<sym> = t1007;

    // 0x180b947ae: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1008;
    *(uint8_t*)0x7fff001fed46 = t1009;
    *(uint8_t*)0x7fff001fed45 = t1010;
    *(uint8_t*)0x7fff001fed44 = t1011;
    *(uint8_t*)0x7fff001fed43 = t1012;
    *(uint8_t*)0x7fff001fed42 = t1013;
    *(uint8_t*)0x7fff001fed41 = t1014;
    *(uint64_t*)0x7fff001fed40 = v22888;

    // 0x180b947b5: and eax, edi
    *(bytes<0>*)<sym> = t1015;

    // 0x180b947b7: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = t1016;
    *(uint8_t*)0x7fff001fed5a = t1017;
    *(uint8_t*)0x7fff001fed59 = t1018;
    *(uint32_t*)0x7fff001fed58 = v22907;

    // 0x180b947ca: cmp r15d, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x180b947d3: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t1015;

    // 0x180b947dd: and eax, ebx
    *(bytes<0>*)<sym> = t1020;

    // 0x180b947df: or eax, r12d
    *(bytes<0>*)<sym> = t1021;

    // 0x180b947e7: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b94801: add eax, r11d
    *(bytes<0>*)<sym> = t1022;

    // 0x180b94807: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1023;
    *(uint8_t*)0x7fff001fed36 = t1024;
    *(uint8_t*)0x7fff001fed35 = t1025;
    *(uint8_t*)0x7fff001fed34 = t1026;
    *(uint8_t*)0x7fff001fed33 = t1027;
    *(uint8_t*)0x7fff001fed32 = t1028;
    *(uint8_t*)0x7fff001fed31 = t1029;
    *(uint64_t*)0x7fff001fed30 = v23048;

    // 0x180b94825: shr ebx, 0xf
    *(bytes<0>*)<sym> = t1030;

    // 0x180b9482b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23091;

    // 0x180b9483a: sub r13d, eax
    *(bytes<0>*)<sym> = t1031;

    // 0x180b9483d: mov r14d, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x180b94840: neg r14d
    *(bytes<0>*)<sym> = t1033;

    // 0x180b94843: and r13d, edi
    *(bytes<0>*)<sym> = t1034;

    // 0x180b94848: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t1035;

    // 0x180b94855: cmp ecx, r13d
    *(bytes<0>*)<sym> = t1036;

    // 0x180b9485c: add esi, ebx
    *(bytes<0>*)<sym> = t1037;

    // 0x180b9485e: mov r15d, r14d
    *(bytes<0>*)<sym> = t1038;

    // 0x180b94861: sub r15d, esi
    *(bytes<0>*)<sym> = t1039;

    // 0x180b94871: neg esi
    *(bytes<0>*)<sym> = t1040;

    // 0x180b94873: and eax, edi
    *(bytes<0>*)<sym> = t1041;

    // 0x180b94878: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = t1042;

    // 0x180b94881: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t1041;

    // 0x180b9488b: and eax, r14d
    *(bytes<0>*)<sym> = t1043;

    // 0x180b9488e: or eax, r8d
    *(bytes<0>*)<sym> = t1044;

    // 0x180b94896: test esi, 0xffffff
    *(bytes<0>*)<sym> = t1045;

    // 0x180b948a3: and r8d, ebx
    *(bytes<0>*)<sym> = t1046;

    // 0x180b948a6: or r8d, ecx
    *(bytes<0>*)<sym> = t1047;

    // 0x180b948a9: add r8d, r11d
    *(bytes<0>*)<sym> = t1048;

    // 0x180b948af: sub eax, r8d
    *(bytes<0>*)<sym> = t1049;

    // 0x180b948f9: mov ecx, esi
    *(bytes<0>*)<sym> = t1050;

    // 0x180b94924: mov ecx, esi
    *(bytes<0>*)<sym> = t1051;

    // 0x180b94943: cmp r14, rcx
    *(bytes<0>*)<sym> = t1052;

    // 0x180b9494a: mov r11d, esi
    *(bytes<0>*)<sym> = t1053;

    // 0x180b9494d: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t1053;

    // 0x180b94973: mov ecx, esi
    *(bytes<0>*)<sym> = t1054;

    // 0x180b94994: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1055;

    // 0x180b9499b: mov r11d, esi
    *(bytes<0>*)<sym> = t1056;

    // 0x180b9499e: mov dword ptr [rbp - 0x4c], esi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t1057;
    *(uint32_t*)0x7fff001fede4 = t1056;

    // 0x180b949c4: mov ecx, esi
    *(bytes<0>*)<sym> = t1058;

    // 0x180b949dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t1059;

    // 0x180b949e9: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t1060;
    *(uint32_t*)0x7fff001fed5c = t1061;

    // 0x180b949f2: and ecx, esi
    *(bytes<0>*)<sym> = t1062;
```
