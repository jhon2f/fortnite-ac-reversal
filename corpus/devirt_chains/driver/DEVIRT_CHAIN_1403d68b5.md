# Devirtualized pseudocode — chain driver_1403d68b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d68b5` |
| seed | `0xcdb8a9b983fea086` |
| insns_emulated | `4000` |
| expected_insns | `1318` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14027c1aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3452 |
| raw mem_writes | 5802 |
| stmts after lifting | 9254 |
| constant-only writes before fold | 6649 |
| constant-only writes after fold  | 6649 |
| byte-stores coalesced | 481 |
| stmts killed by DCE | 3418 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.27 |

## Final register state (meta.final_regs)

```
   rax = 0x10
   rcx = 0x680
   rdx = 0xfffffffffffffff0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14027c1ad
```

## CSE common sub-expressions

```
    t1 = (v2877 - v2875)
    t2 = (v2887 - v2835)
    t3 = (v2897 + v2889)
    t4 = (v2835 + v2875)
    t5 = (v2924 + v2907)
    t6 = (v2960 * v2048)
    t7 = (v2879 - v3141)
    t8 = (v3156 + v3148)
    t9 = (v3141 + v2875)
   t10 = (v3170 + v3166)
   t11 = (v3858 - v3860)
   t12 = (v3862 + v3870)
   t13 = (v3872 - v3851)
   t14 = (v3862 + v4142)
   t15 = (v4144 - v3851)
   t16 = (v3851 + v3860)
   t17 = (v4152 - v4168)
   t18 = (v4160 + v4168)
   t19 = (v4533 - v4268)
   t20 = (v5250 + v5043)
   t21 = (v5265 + v5257)
   t22 = zext<?>(v5436)
   t23 = (v5570 - v5568)
   t24 = (v5580 - v5561)
   t25 = (v5592 + v5584)
   t26 = (v5582 - v5833)
   t27 = (v5850 + v5842)
   t28 = zext<?>(v7576)
   t29 = (v7577 - v7569)
   t30 = (v7579 + v7587)
   t31 = (v7587 - v7593)
   t32 = (v7633 - v7569)
   t33 = (v7623 + v7635)
   t34 = (v7625 + v7579)
   t35 = (v7593 + v7569)
   t36 = (v7677 - v7667)
   t37 = (v7710 - v7698)
   t38 = (v7726 + v7718)
   t39 = (v7635 + v2962)
   t40 = (v7744 - v7698)
   t41 = (v7752 + v7698)
   t42 = (v7828 + v7820)
   t43 = (v7922 & v7918)
   t44 = (v7924 - v7920)
   t45 = (v7931 + v7939)
   t46 = (v7955 - v7920)
   t47 = (v7957 - v7951)
   t48 = (v7987 * v7920)
   t49 = (v7920 + v7979)
   t50 = (v7941 - v7979)
   t51 = (v7989 - v7979)
   t52 = (v7993 + v8017)
   t53 = (v8009 - v8017)
   t54 = (v8121 - v8125)
   t55 = (v8135 + v8127)
   t56 = (v8125 * v8157)
   t57 = (v8234 - v7876)
   t58 = (v8244 + v8236)
   t59 = (v8294 + v8288)
   t60 = (v8325 - v8323)
   t61 = (v8327 + v7885)
   t62 = -(v8323)
   t63 = (v8335 - v8357)
   t64 = (v8369 + v8361)
   t65 = (v8393 * v8323)
   t66 = (v8323 + v8385)
   t67 = (v8345 - v8385)
   t68 = (v8395 - v8385)
   t69 = (v8399 + v8425)
   t70 = (v8415 - v8425)
   t71 = zext<?>(v8681)
   t72 = (v8682 + v8665)
   t73 = (v8684 - v8710)
   t74 = (v9119 & v9117)
   t75 = (v9121 - v9117)
   t76 = (v9144 - v9117)
   t77 = (v9136 - v9156)
   t78 = (v9146 - v9172)
   t79 = (v9192 * v9117)
   t80 = (v9117 + v9172)
   t81 = (v9194 - v9172)
   t82 = (v9198 + v9188)
   t83 = (v9206 - v9188)
   t84 = zext<?>(v9646)
   t85 = (v9651 * v9649)
   t86 = (v9657 >> 0x20)
   t87 = (v9666 >> 0x3c)
   t88 = (v9659 >> (zext<64>(extract<7:0>(v9668)) & 0x3f))
   t89 = (v10786 * v10519)
   t90 = (v10793 + v9727)
   t91 = (v10972 - v10532)
   t92 = (v10974 + v10965)
   t93 = (v10990 + v10982)
   t94 = (v10959 + v11310)
   t95 = (v12043 ^ v12039)
   t96 = (v12045 * v12039)
   t97 = (v12056 >> 0x3c)
   t98 = (v12065 >> 0x20)
   t99 = (v12067 >> (zext<64>(extract<7:0>(v12058)) & 0x3f))
  t100 = (v12083 ^ v12081)
  t101 = (v12085 * v12081)
  t102 = (v12096 >> 0x3c)
  t103 = (v12105 >> 0x20)
  t104 = (v12107 >> (zext<64>(extract<7:0>(v12098)) & 0x3f))
  t105 = (v12074 ^ v12052)
  t106 = (v12121 * v12039)
  t107 = (v12114 ^ v12092)
  t108 = (v12132 * v12081)
  t109 = (v12139 ^ v12128)
  t110 = (v12150 ^ v12143)
  t111 = (v12161 ^ v12159)
  t112 = (v12163 * v12159)
  t113 = (v12174 >> 0x3c)
  t114 = (v12183 >> 0x20)
  t115 = (v12185 >> (zext<64>(extract<7:0>(v12176)) & 0x3f))
  t116 = (v12192 ^ v12170)
  t117 = (v12199 * v12159)
  t118 = (v12206 ^ v12128)
  t119 = (v12217 ^ v12210)
  t120 = (v12228 ^ v12226)
  t121 = (v12230 * v12226)
  t122 = (v12241 >> 0x3c)
  t123 = (v12250 >> 0x20)
  t124 = (v12252 >> (zext<64>(extract<7:0>(v12243)) & 0x3f))
  t125 = (v12219 | v12152)
  t126 = (v12259 ^ v12237)
  t127 = (v12273 * v12226)
  t128 = (v12280 ^ v12128)
  t129 = (v12291 ^ v12284)
  t130 = (v12293 | v12266)
  t131 = concat(0x0, ((v12345 == 1) ? 0x1 : 0x0))
  t132 = (v12373 ^ v12371)
  t133 = (v12375 * v12371)
  t134 = (v12386 >> 0x3c)
  t135 = (v12395 >> 0x20)
  t136 = (v12397 >> (zext<64>(extract<7:0>(v12388)) & 0x3f))
  t137 = (v12404 ^ v12382)
  t138 = (v12411 * v12371)
  t139 = (v12418 ^ v12128)
  t140 = (v12458 + v12450)
  t141 = zext<?>(v13406)
  t142 = zext<?>(v13423)
  t143 = concat(extract<63:8>(v13424), (extract<7:0>(v13423) + 0x2))
  t144 = zext<?>(v13441)
  t145 = concat(extract<63:8>(v13424), ((extract<7:0>(v13423) + 0x2) << 0x3))
  t146 = concat(extract<63:8>(v13451), (extract<7:0>(v13406) & 0x7))
  t147 = concat(extract<63:8>(v13451), ((extract<7:0>(v13406) & 0x7) | ((extract<7:0>(v13423) + 0x2) << 0x3)))
  t148 = concat(extract<63:8>(v13431), (extract<7:0>(v13423) & 0x7))
  t149 = concat(extract<63:8>(v13442), ((extract<7:0>(v13423) + 0x2) & 0x7))
  t150 = concat(extract<63:8>(v13413), (extract<7:0>(v13406) >> 0x6))
  t151 = concat(extract<63:8>(v13413), ((extract<7:0>(v13406) >> 0x6) + zext<?>(v13490)))
  t152 = concat(extract<63:8>(v13413), (((extract<7:0>(v13406) >> 0x6) + zext<?>(v13490)) << 0x6))
  t153 = concat(extract<63:8>(v13451), (((extract<7:0>(v13406) & 0x7) | ((extract<7:0>(v13423) + 0x2) << 0x3)) & 0x3f))
  t154 = concat(extract<63:8>(v13451), ((((extract<7:0>(v13406) & 0x7) | ((extract<7:0>(v13423) + 0x2) << 0x3)) & 0x3f) | (((extract<7:0>(v13406) >> 0x6) + zext<?>(v13490)) << 0x6)))
  t155 = zext<?>(v13828)
  t156 = zext<?>(v13833)
  t157 = zext<?>(v13846)
  t158 = (v13895 - v13847)
  t159 = (v13905 + v13847)
  t160 = (v13919 * v13921)
  t161 = (v13975 * v13973)
  t162 = (v13977 + v13923)
  t163 = (v13989 * v13921)
  t164 = (v13995 & 0xffffffffffffff00)
  t165 = (v13997 + v13991)
  t166 = (v14027 + v14004)
  t167 = (v13969 * v13917)
  t168 = (v14041 * v13973)
  t169 = (v14029 + v14037)
  t170 = (v14043 + v14037)
  t171 = zext<?>(v14115)
  t172 = zext<?>(v14118)
  t173 = zext<?>(v14126)
  t174 = zext<?>(v14137)
  t175 = zext<?>(v14142)
  t176 = zext<?>(v14150)
  t177 = zext<?>(v14159)
  t178 = zext<?>(v14168)
  t179 = zext<?>(v14177)
  t180 = zext<?>(v14244)
  t181 = zext<?>(v14247)
  t182 = zext<?>(v14255)
  t183 = concat(extract<63:16>(v14256), (extract<15:0>(v14255) + zext<?>(v14265)))
  t184 = concat(extract<63:16>(v14248), (extract<15:0>(v14247) + zext<?>(v14281)))
  t185 = zext<?>(v14345)
  t186 = zext<?>(v14348)
  t187 = zext<?>(v14357)
  t188 = zext<?>(v14362)
  t189 = zext<?>(v14367)
  t190 = (v14376 * v14368)
  t191 = (v14570 * v14562)
  t192 = (v14576 * v14556)
  t193 = (v14583 + v13027)
  t194 = (v14595 * v14556)
  t195 = (v14712 * v14716)
  t196 = (v14735 + v14720)
  t197 = (v14985 * v10894)
  t198 = (v15116 + v10920)
  t199 = (v15159 + v15151)
  t200 = (v15213 + v15151)
  t201 = (v15238 * v15245)
  t202 = (v14718 * v15251)
  t203 = (v15253 + v15247)
  t204 = (v15245 * v15251)
  t205 = (v15265 + v14720)
  t206 = (v15320 + v15318)
  t207 = (v15322 + v15330)
  t208 = (v15352 + v15350)
  t209 = (v16760 - v16712)
  t210 = (v16762 + v16753)
  t211 = (v16778 + v16770)
  t212 = (v16797 - v16712)
  t213 = (v16790 + v16799)
  t214 = (v16815 + v16807)
  t215 = (v17047 + v16799)
  t216 = (v17062 + v17054)
  t217 = (v17761 ^ v17757)
  t218 = (v17763 * v17757)
  t219 = (v17774 >> 0x3c)
  t220 = (v17783 >> 0x20)
  t221 = (v17785 >> (zext<64>(extract<7:0>(v17776)) & 0x3f))
  t222 = (v17792 ^ v17770)
  t223 = (v17803 * v17757)
  t224 = (v17816 ^ v17814)
  t225 = (v17818 * v17814)
  t226 = (v17829 >> 0x3c)
  t227 = (v17838 >> 0x20)
  t228 = (v17840 >> (zext<64>(extract<7:0>(v17831)) & 0x3f))
  t229 = (v17847 ^ v17825)
  t230 = (v17854 * v17814)
  t231 = (v17861 ^ v17810)
  t232 = (v17872 ^ v17865)
  t233 = (v17896 ^ v17894)
  t234 = (v17900 * v17894)
  t235 = (v17911 >> 0x3c)
  t236 = (v17920 >> 0x20)
  t237 = (v17922 >> (zext<64>(extract<7:0>(v17913)) & 0x3f))
  t238 = (v17929 ^ v17907)
  t239 = (v17936 * v17894)
  t240 = (v17943 ^ v17810)
  t241 = (v17954 ^ v17947)
  t242 = (v18009 | v17956)
  t243 = concat(extract<63:8>(v17881), ((v18016 == 1) ? 0x1 : 0x0))
  t244 = (v18022 ^ v18020)
  t245 = (v18024 * v18020)
  t246 = (v18035 >> 0x3c)
  t247 = (v18044 >> 0x20)
  t248 = (v18046 >> (zext<64>(extract<7:0>(v18037)) & 0x3f))
  t249 = (v18053 ^ v18031)
  t250 = (v18060 * v18020)
  t251 = concat(extract<63:8>(v17881), (((v18016 == 1) ? 0x1 : 0x0) & 0x1))
  t252 = (v18067 ^ v17810)
  t253 = (v18085 ^ v18078)
  t254 = concat(0x0, ((v18092 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v18099)
  t256 = zext<?>(v18102)
  t257 = (v18125 ^ v18123)
  t258 = (v18127 * v18123)
  t259 = (v18138 >> 0x3c)
  t260 = (v18147 >> 0x20)
  t261 = (v18149 >> (zext<64>(extract<7:0>(v18140)) & 0x3f))
  t262 = (v18156 ^ v18134)
  t263 = (v18163 * v18123)
  t264 = (v18170 ^ v17810)
  t265 = (v18200 - v18192)
  t266 = (v18210 + v18202)
  t267 = (v18212 * v18110)
  t268 = (v18260 + v18192)
  t269 = (v18301 - v18264)
  t270 = (v18311 + v18303)
  t271 = (v18347 ^ v18343)
  t272 = (v18349 * v18343)
  t273 = (v18360 >> 0x3c)
  t274 = (v18369 >> 0x20)
  t275 = (v18371 >> (zext<64>(extract<7:0>(v18362)) & 0x3f))
  t276 = (v18385 - v18264)
  t277 = (v18378 ^ v18356)
  t278 = (v18403 * v18343)
  t279 = (v18416 ^ v18414)
  t280 = (v18418 * v18414)
  t281 = (v18429 >> 0x3c)
  t282 = (v18438 >> 0x20)
  t283 = (v18440 >> (zext<64>(extract<7:0>(v18431)) & 0x3f))
  t284 = (v18447 ^ v18425)
  t285 = (v18454 * v18414)
  t286 = (v18410 ^ v18461)
  t287 = (v18474 ^ v18472)
  t288 = (v18476 * v18472)
  t289 = (v18487 >> 0x3c)
  t290 = (v18496 >> 0x20)
  t291 = (v18498 >> (zext<64>(extract<7:0>(v18489)) & 0x3f))
  t292 = (v18512 ^ v18465)
  t293 = (v18505 ^ v18483)
  t294 = (v18521 * v18472)
  t295 = (v18528 ^ v18461)
  t296 = (v18539 ^ v18532)
  t297 = (v18541 | v18514)
  t298 = concat(0x0, ((v18581 == 1) ? 0x1 : 0x0))
  t299 = (v18587 ^ v18585)
  t300 = (v18589 * v18585)
  t301 = (v18600 >> 0x3c)
  t302 = (v18609 >> 0x20)
  t303 = (v18611 >> (zext<64>(extract<7:0>(v18602)) & 0x3f))
  t304 = concat(0x0, (((v18581 == 1) ? 0x1 : 0x0) & 0x1))
  t305 = (v18618 ^ v18596)
  t306 = (v18632 * v18585)
  t307 = (v18639 ^ v18461)
  t308 = concat(0x0, ((v18665 == 1) ? 0x1 : 0x0))
  t309 = (v18345 ^ v18671)
  t310 = (v18673 * v18671)
  t311 = (v18684 >> 0x3c)
  t312 = (v18693 >> 0x20)
  t313 = (v18695 >> (zext<64>(extract<7:0>(v18686)) & 0x3f))
  t314 = zext<?>(v18710)
  t315 = zext<?>(v18713)
  t316 = (v18702 ^ v18680)
  t317 = (v18721 * v18671)
  t318 = (v18728 ^ v18461)
  t319 = (v18732 - v18264)
  t320 = (v18747 - v18572)
  t321 = (v18763 + v18755)
  t322 = (v18264 + v15965)
  t323 = (v18781 + v18572)
  t324 = (v18797 + v18789)
  t325 = (v18765 * v18714)
  t326 = (v18807 + v18874)
  t327 = (v18856 - v18905)
  t328 = (v18897 * v18905)
  t329 = (v18905 + v18915)
  t330 = (v18901 - v18923)
  t331 = (v18931 * v18939)
  t332 = (v18915 + v18941)
  t333 = (v18919 - v18945)
  t334 = (v18970 - v18923)
  t335 = (v18972 + v18963)
  t336 = (v18923 + v18941)
  t337 = (v18980 - v18941)
  t338 = (v19020 + v19012)
  t339 = (v18714 | v18559)
  t340 = (v19022 * v19030)
  t341 = (v19037 + v19004)
  t342 = (v18849 - v19068)
  t343 = (v19060 * v19068)
  t344 = (v19068 + v19078)
  t345 = (v19064 - v19097)
  t346 = (v19105 * v18939)
  t347 = (v19078 + v19113)
  t348 = (v19093 - v19117)
  t349 = (v19135 - v19097)
  t350 = (v19097 + v19113)
  t351 = (v19142 - v19113)
  t352 = (v19186 + v19178)
  t353 = (v19188 * v19030)
  t354 = (v19196 + v19170)
  t355 = (v18087 | v17956)
  t356 = concat(extract<63:8>(v19178), 0x0)
  t357 = (v19219 | v17874)
  t358 = concat(extract<63:8>(v19239), ((v19244 == 0) ? 0x1 : 0x0))
  t359 = concat(extract<63:8>(v19239), (((v19244 == 0) ? 0x1 : 0x0) & 0x24))
  t360 = concat(extract<63:8>(v19280), 0x1)
  t361 = zext<?>(v19300)
  t362 = zext<?>(v19303)
  t363 = (v19304 | v19030)
  t364 = (v19318 * v19311)
  t365 = (v19324 + v19320)
  t366 = (v19326 * v16004)
  t367 = (v19393 * v19311)
  t368 = (v19397 + v15783)
  t369 = (v19420 * v19422)
  t370 = (v19424 * v19030)
  t371 = (v19428 + v19422)
  t372 = (v19483 * v18939)
  t373 = (v19533 + v19473)
  t374 = (v19853 - v19537)
  t375 = (v20060 - v19537)
  t376 = (v20078 * v20086)
  t377 = (v20088 + v19537)
  t378 = (v20110 - v20108)
  t379 = (v20120 | v18103)
  t380 = (v20122 | v20086)
  t381 = (v20136 * v20112)
  t382 = (v20143 + v20108)
  t383 = (v20621 - v20636)
  t384 = (v20628 * v20636)
  t385 = (v20636 + v20648)
  t386 = (v20632 - v20656)
  t387 = (v20664 * v20672)
  t388 = (v20648 + v20674)
  t389 = (v20652 - v20678)
  t390 = (v20694 - v20656)
  t391 = (v20656 + v20674)
  t392 = (v20696 - v20674)
  t393 = (v20734 * v19030)
  t394 = (v20742 + v20726)
  t395 = (v20767 - v20765)
  t396 = (v20777 + v20769)
  t397 = (v20765 + v15965)
  t398 = (v20797 + v20795)
  t399 = (v20846 * v20855)
  t400 = (v20842 - v20863)
  t401 = (v20877 + v20867)
  t402 = (v20867 - v20887)
  t403 = (v20901 + v20899)
  t404 = (v20903 * v18714)
  t405 = (v20915 + v20875)
  t406 = (v20923 + v20887)
  t407 = (v20931 + v20453)
  t408 = (v20947 + v20911)
  t409 = (v20949 + v20939)
  t410 = (v21047 + v20997)
  t411 = (v21047 - v20991)
  t412 = (v20991 + v20997)
  t413 = (v21118 - 0x10)
  t414 = (v20997 - 0x10)
  t415 = (v21128 & 0xfffffffffffffff0)
  t416 = (v21184 - v21069)
  t417 = (v21194 >> 0x6)
  t418 = (v21186 & 0x3f)
  t419 = (v21154 - 0x40)
  t420 = (v21196 - 0x1)
  t421 = (v21239 - 0x40)
  t422 = (v21247 - 0x1)
  t423 = (v21341 - 0x40)
  t424 = (v21349 - 0x1)
  t425 = (v21443 - 0x40)
  t426 = (v21451 - 0x1)
  t427 = (v21545 - 0x40)
  t428 = (v21553 - 0x1)
  t429 = (v21647 - 0x40)
  t430 = (v21655 - 0x1)
  t431 = (v21749 - 0x40)
  t432 = (v21757 - 0x1)
  t433 = (v21851 - 0x40)
  t434 = (v21859 - 0x1)
  t435 = (v21953 - 0x40)
  t436 = (v21961 - 0x1)
  t437 = (v22055 - 0x40)
  t438 = (v22063 - 0x1)
  t439 = (v22157 - 0x40)
  t440 = (v22165 - 0x1)
  t441 = (v22259 - 0x40)
  t442 = (v22267 - 0x1)
  t443 = (v22361 - 0x40)
  t444 = (v22369 - 0x1)
  t445 = (v22463 - 0x40)
  t446 = (v22471 - 0x1)
  t447 = (v22565 - 0x40)
  t448 = (v22573 - 0x1)
  t449 = (v22667 - 0x40)
  t450 = (v22675 - 0x1)
  t451 = (v22769 - 0x40)
  t452 = (v22777 - 0x1)
  t453 = (v22871 - 0x40)
  t454 = (v22879 - 0x1)
  t455 = (v22973 - 0x40)
  t456 = (v22981 - 0x1)
  t457 = (v23075 - 0x40)
  t458 = (v23083 - 0x1)
  t459 = (v23177 - 0x40)
  t460 = (v23185 - 0x1)
  t461 = (v23279 - 0x40)
  t462 = (v23287 - 0x1)
  t463 = (v23381 - 0x40)
  t464 = (v23389 - 0x1)
  t465 = (v23483 - 0x40)
  t466 = (v23491 - 0x1)
  t467 = (v23585 - 0x40)
  t468 = (v23593 - 0x1)
  t469 = (v23687 - 0x40)
  t470 = (v23695 - 0x1)
  t471 = (v23789 - 0x40)
  t472 = (v23797 - 0x1)
  t473 = (v23891 - 0x40)
  t474 = (v23899 - 0x1)
  t475 = (v23993 - 0x40)
  t476 = (v24001 - 0x1)
  t477 = (v24095 - 0x40)
  t478 = (v24103 - 0x1)
  t479 = (v24197 - 0x40)
  t480 = (v24205 - 0x1)
  t481 = (v24299 - 0x40)
  t482 = (v24307 - 0x1)
  t483 = (v24401 - 0x40)
  t484 = (v24409 - 0x1)
  t485 = (v24503 - 0x40)
  t486 = (v24511 - 0x1)
  t487 = (v24605 - 0x40)
  t488 = (v24613 - 0x1)
  t489 = (v24707 - 0x40)
  t490 = (v24715 - 0x1)
  t491 = (v24809 - 0x40)
  t492 = (v24817 - 0x1)
  t493 = (v24911 - 0x40)
  t494 = (v24919 - 0x1)
  t495 = extract<63:56>(v2048)
  t496 = extract<55:48>(v2048)
  t497 = extract<47:40>(v2048)
  t498 = extract<39:32>(v2048)
  t499 = extract<31:24>(v2048)
  t500 = extract<23:16>(v2048)
  t501 = extract<15:8>(v2048)
  t502 = extract<63:56>(v2050)
  t503 = extract<55:48>(v2050)
  t504 = extract<47:40>(v2050)
  t505 = extract<39:32>(v2050)
  t506 = extract<31:24>(v2050)
  t507 = extract<23:16>(v2050)
  t508 = extract<15:8>(v2050)
  t509 = extract<63:56>(v2054)
  t510 = extract<55:48>(v2054)
  t511 = extract<47:40>(v2054)
  t512 = extract<39:32>(v2054)
  t513 = extract<31:24>(v2054)
  t514 = extract<23:16>(v2054)
  t515 = extract<15:8>(v2054)
  t516 = extract<63:56>(v2058)
  t517 = extract<55:48>(v2058)
  t518 = extract<47:40>(v2058)
  t519 = extract<39:32>(v2058)
  t520 = extract<31:24>(v2058)
  t521 = extract<23:16>(v2058)
  t522 = extract<15:8>(v2058)
  t523 = extract<63:56>(v2056)
  t524 = extract<55:48>(v2056)
  t525 = extract<47:40>(v2056)
  t526 = extract<39:32>(v2056)
  t527 = extract<31:24>(v2056)
  t528 = extract<23:16>(v2056)
  t529 = extract<15:8>(v2056)
  t530 = extract<63:56>(v2051)
  t531 = extract<55:48>(v2051)
  t532 = extract<47:40>(v2051)
  t533 = extract<39:32>(v2051)
  t534 = extract<31:24>(v2051)
  t535 = extract<23:16>(v2051)
  t536 = extract<15:8>(v2051)
  t537 = extract<63:56>(v2053)
  t538 = extract<55:48>(v2053)
  t539 = extract<47:40>(v2053)
  t540 = extract<39:32>(v2053)
  t541 = extract<31:24>(v2053)
  t542 = extract<23:16>(v2053)
  t543 = extract<15:8>(v2053)
  t544 = extract<63:56>(v2055)
  t545 = extract<55:48>(v2055)
  t546 = extract<47:40>(v2055)
  t547 = extract<39:32>(v2055)
  t548 = extract<31:24>(v2055)
  t549 = extract<23:16>(v2055)
  t550 = extract<15:8>(v2055)
  t551 = extract<63:56>(v2057)
  t552 = extract<55:48>(v2057)
  t553 = extract<47:40>(v2057)
  t554 = extract<39:32>(v2057)
  t555 = extract<31:24>(v2057)
  t556 = extract<23:16>(v2057)
  t557 = extract<15:8>(v2057)
  t558 = extract<63:56>(v2403)
  t559 = extract<55:48>(v2403)
  t560 = extract<47:40>(v2403)
  t561 = extract<39:32>(v2403)
  t562 = extract<31:24>(v2403)
  t563 = extract<23:16>(v2403)
  t564 = extract<15:8>(v2403)
  t565 = extract<63:56>(v2059)
  t566 = extract<55:48>(v2059)
  t567 = extract<47:40>(v2059)
  t568 = extract<39:32>(v2059)
  t569 = extract<31:24>(v2059)
  t570 = extract<23:16>(v2059)
  t571 = extract<15:8>(v2059)
  t572 = extract<63:56>(v2049)
  t573 = extract<55:48>(v2049)
  t574 = extract<47:40>(v2049)
  t575 = extract<39:32>(v2049)
  t576 = extract<31:24>(v2049)
  t577 = extract<23:16>(v2049)
  t578 = extract<15:8>(v2049)
  t579 = extract<63:56>(v2805)
  t580 = extract<55:48>(v2805)
  t581 = extract<47:40>(v2805)
  t582 = extract<39:32>(v2805)
  t583 = extract<31:24>(v2805)
  t584 = extract<23:16>(v2805)
  t585 = extract<15:8>(v2805)
  t586 = extract<63:56>(v2875)
  t587 = extract<55:48>(v2875)
  t588 = extract<47:40>(v2875)
  t589 = extract<39:32>(v2875)
  t590 = extract<31:24>(v2875)
  t591 = extract<23:16>(v2875)
  t592 = extract<15:8>(v2875)
  t593 = extract<63:56>(v2962)
  t594 = extract<55:48>(v2962)
  t595 = extract<47:40>(v2962)
  t596 = extract<39:32>(v2962)
  t597 = extract<31:24>(v2962)
  t598 = extract<23:16>(v2962)
  t599 = extract<15:8>(v2962)
  t600 = extract<63:56>(v2985)
  t601 = extract<55:48>(v2985)
  t602 = extract<47:40>(v2985)
  t603 = extract<39:32>(v2985)
  t604 = extract<31:24>(v2985)
  t605 = extract<23:16>(v2985)
  t606 = extract<15:8>(v2985)
  t607 = extract<63:56>(v2998)
  t608 = extract<55:48>(v2998)
  t609 = extract<47:40>(v2998)
  t610 = extract<39:32>(v2998)
  t611 = extract<31:24>(v2998)
  t612 = extract<23:16>(v2998)
  t613 = extract<15:8>(v2998)
  t614 = extract<63:56>(v3037)
  t615 = extract<55:48>(v3037)
  t616 = extract<47:40>(v3037)
  t617 = extract<39:32>(v3037)
  t618 = extract<31:24>(v3037)
  t619 = extract<23:16>(v3037)
  t620 = extract<15:8>(v3037)
  t621 = extract<63:56>(v3052)
  t622 = extract<55:48>(v3052)
  t623 = extract<47:40>(v3052)
  t624 = extract<39:32>(v3052)
  t625 = extract<31:24>(v3052)
  t626 = extract<23:16>(v3052)
  t627 = extract<15:8>(v3052)
  t628 = extract<63:56>(v3065)
  t629 = extract<55:48>(v3065)
  t630 = extract<47:40>(v3065)
  t631 = extract<39:32>(v3065)
  t632 = extract<31:24>(v3065)
  t633 = extract<23:16>(v3065)
  t634 = extract<15:8>(v3065)
  t635 = extract<63:56>(v3104)
  t636 = extract<55:48>(v3104)
  t637 = extract<47:40>(v3104)
  t638 = extract<39:32>(v3104)
  t639 = extract<31:24>(v3104)
  t640 = extract<23:16>(v3104)
  t641 = extract<15:8>(v3104)
  t642 = extract<63:56>(v3117)
  t643 = extract<55:48>(v3117)
  t644 = extract<47:40>(v3117)
  t645 = extract<39:32>(v3117)
  t646 = extract<31:24>(v3117)
  t647 = extract<23:16>(v3117)
  t648 = extract<15:8>(v3117)
  t649 = zext<?>(v3114)
  t650 = extract<15:8>(v5436)
  t651 = extract<15:0>(v5436)
  t652 = extract<31:0>(v3104)
  t653 = extract<63:56>(v7842)
  t654 = extract<55:48>(v7842)
  t655 = extract<47:40>(v7842)
  t656 = extract<39:32>(v7842)
  t657 = extract<31:24>(v7842)
  t658 = extract<23:16>(v7842)
  t659 = extract<15:8>(v7842)
  t660 = extract<63:56>(v8067)
  t661 = extract<55:48>(v8067)
  t662 = extract<47:40>(v8067)
  t663 = extract<39:32>(v8067)
  t664 = extract<31:24>(v8067)
  t665 = extract<23:16>(v8067)
  t666 = extract<15:8>(v8067)
  t667 = extract<63:56>(v8215)
  t668 = extract<55:48>(v8215)
  t669 = extract<47:40>(v8215)
  t670 = extract<39:32>(v8215)
  t671 = extract<31:24>(v8215)
  t672 = extract<23:16>(v8215)
  t673 = extract<15:8>(v8215)
  t674 = extract<63:56>(v8302)
  t675 = extract<55:48>(v8302)
  t676 = extract<47:40>(v8302)
  t677 = extract<39:32>(v8302)
  t678 = extract<31:24>(v8302)
  t679 = extract<23:16>(v8302)
  t680 = extract<15:8>(v8302)
  t681 = extract<63:56>(v8449)
  t682 = extract<55:48>(v8449)
  t683 = extract<47:40>(v8449)
  t684 = extract<39:32>(v8449)
  t685 = extract<31:24>(v8449)
  t686 = extract<23:16>(v8449)
  t687 = extract<15:8>(v8449)
  t688 = extract<63:56>(v9234)
  t689 = extract<55:48>(v9234)
  t690 = extract<47:40>(v9234)
  t691 = extract<39:32>(v9234)
  t692 = extract<31:24>(v9234)
  t693 = extract<23:16>(v9234)
  t694 = extract<15:8>(v9234)
  t695 = extract<63:56>(v9498)
  t696 = extract<55:48>(v9498)
  t697 = extract<47:40>(v9498)
  t698 = extract<39:32>(v9498)
  t699 = extract<31:24>(v9498)
  t700 = extract<23:16>(v9498)
  t701 = extract<15:8>(v9498)
  t702 = extract<63:56>(v9474)
  t703 = extract<55:48>(v9474)
  t704 = extract<47:40>(v9474)
  t705 = extract<39:32>(v9474)
  t706 = extract<31:24>(v9474)
  t707 = extract<23:16>(v9474)
  t708 = extract<15:8>(v9474)
  t709 = extract<63:56>(v9496)
  t710 = extract<55:48>(v9496)
  t711 = extract<47:40>(v9496)
  t712 = extract<39:32>(v9496)
  t713 = extract<31:24>(v9496)
  t714 = extract<23:16>(v9496)
  t715 = extract<15:8>(v9496)
  t716 = extract<63:56>(v9482)
  t717 = extract<55:48>(v9482)
  t718 = extract<47:40>(v9482)
  t719 = extract<39:32>(v9482)
  t720 = extract<31:24>(v9482)
  t721 = extract<23:16>(v9482)
  t722 = extract<15:8>(v9482)
  t723 = extract<63:56>(v9514)
  t724 = extract<55:48>(v9514)
  t725 = extract<47:40>(v9514)
  t726 = extract<39:32>(v9514)
  t727 = extract<31:24>(v9514)
  t728 = extract<23:16>(v9514)
  t729 = extract<15:8>(v9514)
  t730 = extract<63:56>(v9504)
  t731 = extract<55:48>(v9504)
  t732 = extract<47:40>(v9504)
  t733 = extract<39:32>(v9504)
  t734 = extract<31:24>(v9504)
  t735 = extract<23:16>(v9504)
  t736 = extract<15:8>(v9504)
  t737 = extract<63:56>(v9512)
  t738 = extract<55:48>(v9512)
  t739 = extract<47:40>(v9512)
  t740 = extract<39:32>(v9512)
  t741 = extract<31:24>(v9512)
  t742 = extract<23:16>(v9512)
  t743 = extract<15:8>(v9512)
  t744 = extract<31:0>(v9462)
  t745 = extract<7:0>(v9462)
  t746 = extract<63:56>(v9668)
  t747 = extract<55:48>(v9668)
  t748 = extract<47:40>(v9668)
  t749 = extract<39:32>(v9668)
  t750 = extract<31:24>(v9668)
  t751 = extract<23:16>(v9668)
  t752 = extract<15:8>(v9668)
  t753 = extract<63:56>(v9468)
  t754 = extract<55:48>(v9468)
  t755 = extract<47:40>(v9468)
  t756 = extract<39:32>(v9468)
  t757 = extract<31:24>(v9468)
  t758 = extract<23:16>(v9468)
  t759 = extract<15:8>(v9468)
  t760 = extract<63:56>(v9724)
  t761 = extract<55:48>(v9724)
  t762 = extract<47:40>(v9724)
  t763 = extract<39:32>(v9724)
  t764 = extract<31:24>(v9724)
  t765 = extract<23:16>(v9724)
  t766 = extract<15:8>(v9724)
  t767 = extract<63:56>(v9715)
  t768 = extract<55:48>(v9715)
  t769 = extract<47:40>(v9715)
  t770 = extract<39:32>(v9715)
  t771 = extract<31:24>(v9715)
  t772 = extract<23:16>(v9715)
  t773 = extract<15:8>(v9715)
  t774 = extract<63:56>(v9706)
  t775 = extract<55:48>(v9706)
  t776 = extract<47:40>(v9706)
  t777 = extract<39:32>(v9706)
  t778 = extract<31:24>(v9706)
  t779 = extract<23:16>(v9706)
  t780 = extract<15:8>(v9706)
  t781 = extract<63:56>(v9675)
  t782 = extract<55:48>(v9675)
  t783 = extract<47:40>(v9675)
  t784 = extract<39:32>(v9675)
  t785 = extract<31:24>(v9675)
  t786 = extract<23:16>(v9675)
  t787 = extract<15:8>(v9675)
  t788 = extract<63:56>(v9721)
  t789 = extract<55:48>(v9721)
  t790 = extract<47:40>(v9721)
  t791 = extract<39:32>(v9721)
  t792 = extract<31:24>(v9721)
  t793 = extract<23:16>(v9721)
  t794 = extract<15:8>(v9721)
  t795 = extract<63:56>(v9727)
  t796 = extract<55:48>(v9727)
  t797 = extract<47:40>(v9727)
  t798 = extract<39:32>(v9727)
  t799 = extract<31:24>(v9727)
  t800 = extract<23:16>(v9727)
  t801 = extract<15:8>(v9727)
  t802 = extract<63:56>(v9709)
  t803 = extract<55:48>(v9709)
  t804 = extract<47:40>(v9709)
  t805 = extract<39:32>(v9709)
  t806 = extract<31:24>(v9709)
  t807 = extract<23:16>(v9709)
  t808 = extract<15:8>(v9709)
  t809 = extract<63:56>(v10075)
  t810 = extract<55:48>(v10075)
  t811 = extract<47:40>(v10075)
  t812 = extract<39:32>(v10075)
  t813 = extract<31:24>(v10075)
  t814 = extract<23:16>(v10075)
  t815 = extract<15:8>(v10075)
  t816 = extract<63:56>(v9712)
  t817 = extract<55:48>(v9712)
  t818 = extract<47:40>(v9712)
  t819 = extract<39:32>(v9712)
  t820 = extract<31:24>(v9712)
  t821 = extract<23:16>(v9712)
  t822 = extract<15:8>(v9712)
  t823 = extract<63:56>(v9518)
  t824 = extract<55:48>(v9518)
  t825 = extract<47:40>(v9518)
  t826 = extract<39:32>(v9518)
  t827 = extract<31:24>(v9518)
  t828 = extract<23:16>(v9518)
  t829 = extract<15:8>(v9518)
  t830 = extract<63:56>(v10519)
  t831 = extract<55:48>(v10519)
  t832 = extract<47:40>(v10519)
  t833 = extract<39:32>(v10519)
  t834 = extract<31:24>(v10519)
  t835 = extract<23:16>(v10519)
  t836 = extract<15:8>(v10519)
  t837 = extract<63:56>(v10797)
  t838 = extract<55:48>(v10797)
  t839 = extract<47:40>(v10797)
  t840 = extract<39:32>(v10797)
  t841 = extract<31:24>(v10797)
  t842 = extract<23:16>(v10797)
  t843 = extract<15:8>(v10797)
  t844 = extract<63:56>(v10829)
  t845 = extract<55:48>(v10829)
  t846 = extract<47:40>(v10829)
  t847 = extract<39:32>(v10829)
  t848 = extract<31:24>(v10829)
  t849 = extract<23:16>(v10829)
  t850 = extract<15:8>(v10829)
  t851 = extract<63:56>(v10842)
  t852 = extract<55:48>(v10842)
  t853 = extract<47:40>(v10842)
  t854 = extract<39:32>(v10842)
  t855 = extract<31:24>(v10842)
  t856 = extract<23:16>(v10842)
  t857 = extract<15:8>(v10842)
  t858 = extract<63:56>(v10868)
  t859 = extract<55:48>(v10868)
  t860 = extract<47:40>(v10868)
  t861 = extract<39:32>(v10868)
  t862 = extract<31:24>(v10868)
  t863 = extract<23:16>(v10868)
  t864 = extract<15:8>(v10868)
  t865 = extract<63:56>(v10894)
  t866 = extract<55:48>(v10894)
  t867 = extract<47:40>(v10894)
  t868 = extract<39:32>(v10894)
  t869 = extract<31:24>(v10894)
  t870 = extract<23:16>(v10894)
  t871 = extract<15:8>(v10894)
  t872 = extract<63:56>(v10920)
  t873 = extract<55:48>(v10920)
  t874 = extract<47:40>(v10920)
  t875 = extract<39:32>(v10920)
  t876 = extract<31:24>(v10920)
  t877 = extract<23:16>(v10920)
  t878 = extract<15:8>(v10920)
  t879 = extract<63:56>(v10933)
  t880 = extract<55:48>(v10933)
  t881 = extract<47:40>(v10933)
  t882 = extract<39:32>(v10933)
  t883 = extract<31:24>(v10933)
  t884 = extract<23:16>(v10933)
  t885 = extract<15:8>(v10933)
  t886 = extract<63:56>(v10946)
  t887 = extract<55:48>(v10946)
  t888 = extract<47:40>(v10946)
  t889 = extract<39:32>(v10946)
  t890 = extract<31:24>(v10946)
  t891 = extract<23:16>(v10946)
  t892 = extract<15:8>(v10946)
  t893 = extract<63:56>(v11329)
  t894 = extract<55:48>(v11329)
  t895 = extract<47:40>(v11329)
  t896 = extract<39:32>(v11329)
  t897 = extract<31:24>(v11329)
  t898 = extract<23:16>(v11329)
  t899 = extract<15:8>(v11329)
  t900 = extract<63:56>(v12422)
  t901 = extract<55:48>(v12422)
  t902 = extract<47:40>(v12422)
  t903 = extract<39:32>(v12422)
  t904 = extract<31:24>(v12422)
  t905 = extract<23:16>(v12422)
  t906 = extract<15:8>(v12422)
  t907 = (0xe943ff01 * extract<31:0>(v10920))
  t908 = (v13406 >> 0x3)
  t909 = extract<31:0>(v13433)
  t910 = (((extract<7:0>(v13423) + 0x2) & 0x7) - (extract<7:0>(v13423) & 0x7))
  t911 = ((((extract<7:0>(v13406) & 0x7) | ((extract<7:0>(v13423) + 0x2) << 0x3)) & 0x3f) | (((extract<7:0>(v13406) >> 0x6) + zext<?>(v13490)) << 0x6))
  t912 = zext<?>(v13827)
  t913 = (extract<31:0>(v13831) - v13828)
  t914 = (v13833 + v13828)
  t915 = extract<31:0>(v14113)
  t916 = (v14115 & 0x1d4df)
  t917 = (v14118 + v14118)
  t918 = extract<31:0>((v14113 + v14135))
  t919 = (v14137 & 0x3ffff)
  t920 = -(v14126)
  t921 = (v14150 + extract<31:0>(v14113))
  t922 = (v14159 + 0x3d4df)
  t923 = (v14168 & 0x3ffff)
  t924 = extract<63:56>(v14185)
  t925 = extract<55:48>(v14185)
  t926 = extract<47:40>(v14185)
  t927 = extract<39:32>(v14185)
  t928 = extract<31:24>(v14185)
  t929 = extract<23:16>(v14185)
  t930 = extract<15:8>(v14185)
  t931 = (v14244 >> 0x12)
  t932 = (extract<31:0>(v14113) >> 0x11)
  t933 = (v14142 - v14177)
  t934 = (v14142 - 0x3d4df)
  t935 = extract<63:56>(v13909)
  t936 = extract<55:48>(v13909)
  t937 = extract<47:40>(v13909)
  t938 = extract<39:32>(v13909)
  t939 = extract<31:24>(v13909)
  t940 = extract<23:16>(v13909)
  t941 = extract<15:8>(v13909)
  t942 = extract<63:56>(v14089)
  t943 = extract<55:48>(v14089)
  t944 = extract<47:40>(v14089)
  t945 = extract<39:32>(v14089)
  t946 = extract<31:24>(v14089)
  t947 = extract<23:16>(v14089)
  t948 = extract<15:8>(v14089)
  t949 = ~(extract<31:0>(v14271))
  t950 = (v14345 + extract<31:0>(v14337))
  t951 = (v14348 * 0x6cc40000)
  t952 = (v14177 * 0xffffdb31)
  t953 = (v14362 + v14357)
  t954 = extract<63:56>(v14720)
  t955 = extract<55:48>(v14720)
  t956 = extract<47:40>(v14720)
  t957 = extract<39:32>(v14720)
  t958 = extract<31:24>(v14720)
  t959 = extract<23:16>(v14720)
  t960 = extract<15:8>(v14720)
  t961 = extract<63:56>(v15050)
  t962 = extract<55:48>(v15050)
  t963 = extract<47:40>(v15050)
  t964 = extract<39:32>(v15050)
  t965 = extract<31:24>(v15050)
  t966 = extract<23:16>(v15050)
  t967 = extract<15:8>(v15050)
  t968 = extract<63:56>(v15163)
  t969 = extract<55:48>(v15163)
  t970 = extract<47:40>(v15163)
  t971 = extract<39:32>(v15163)
  t972 = extract<31:24>(v15163)
  t973 = extract<23:16>(v15163)
  t974 = extract<15:8>(v15163)
  t975 = extract<63:56>(v15198)
  t976 = extract<55:48>(v15198)
  t977 = extract<47:40>(v15198)
  t978 = extract<39:32>(v15198)
  t979 = extract<31:24>(v15198)
  t980 = extract<23:16>(v15198)
  t981 = extract<15:8>(v15198)
  t982 = extract<63:56>(v15217)
  t983 = extract<55:48>(v15217)
  t984 = extract<47:40>(v15217)
  t985 = extract<39:32>(v15217)
  t986 = extract<31:24>(v15217)
  t987 = extract<23:16>(v15217)
  t988 = extract<15:8>(v15217)
  t989 = extract<63:56>(v15299)
  t990 = extract<55:48>(v15299)
  t991 = extract<47:40>(v15299)
  t992 = extract<39:32>(v15299)
  t993 = extract<31:24>(v15299)
  t994 = extract<23:16>(v15299)
  t995 = extract<15:8>(v15299)
  t996 = extract<63:56>(v15566)
  t997 = extract<55:48>(v15566)
  t998 = extract<47:40>(v15566)
  t999 = extract<39:32>(v15566)
  t1000 = extract<31:24>(v15566)
  t1001 = extract<23:16>(v15566)
  t1002 = extract<15:8>(v15566)
  t1003 = extract<63:56>(v15978)
  t1004 = extract<55:48>(v15978)
  t1005 = extract<47:40>(v15978)
  t1006 = extract<39:32>(v15978)
  t1007 = extract<31:24>(v15978)
  t1008 = extract<23:16>(v15978)
  t1009 = extract<15:8>(v15978)
  t1010 = extract<63:56>(v15991)
  t1011 = extract<55:48>(v15991)
  t1012 = extract<47:40>(v15991)
  t1013 = extract<39:32>(v15991)
  t1014 = extract<31:24>(v15991)
  t1015 = extract<23:16>(v15991)
  t1016 = extract<15:8>(v15991)
  t1017 = extract<63:56>(v16004)
  t1018 = extract<55:48>(v16004)
  t1019 = extract<47:40>(v16004)
  t1020 = extract<39:32>(v16004)
  t1021 = extract<31:24>(v16004)
  t1022 = extract<23:16>(v16004)
  t1023 = extract<15:8>(v16004)
  t1024 = extract<63:56>(v16030)
  t1025 = extract<55:48>(v16030)
  t1026 = extract<47:40>(v16030)
  t1027 = extract<39:32>(v16030)
  t1028 = extract<31:24>(v16030)
  t1029 = extract<23:16>(v16030)
  t1030 = extract<15:8>(v16030)
  t1031 = extract<63:56>(v16056)
  t1032 = extract<55:48>(v16056)
  t1033 = extract<47:40>(v16056)
  t1034 = extract<39:32>(v16056)
  t1035 = extract<31:24>(v16056)
  t1036 = extract<23:16>(v16056)
  t1037 = extract<15:8>(v16056)
  t1038 = extract<63:56>(v16069)
  t1039 = extract<55:48>(v16069)
  t1040 = extract<47:40>(v16069)
  t1041 = extract<39:32>(v16069)
  t1042 = extract<31:24>(v16069)
  t1043 = extract<23:16>(v16069)
  t1044 = extract<15:8>(v16069)
  t1045 = extract<63:56>(v16095)
  t1046 = extract<55:48>(v16095)
  t1047 = extract<47:40>(v16095)
  t1048 = extract<39:32>(v16095)
  t1049 = extract<31:24>(v16095)
  t1050 = extract<23:16>(v16095)
  t1051 = extract<15:8>(v16095)
  t1052 = extract<63:56>(v16108)
  t1053 = extract<55:48>(v16108)
  t1054 = extract<47:40>(v16108)
  t1055 = extract<39:32>(v16108)
  t1056 = extract<31:24>(v16108)
  t1057 = extract<23:16>(v16108)
  t1058 = extract<15:8>(v16108)
  t1059 = extract<63:56>(v16121)
  t1060 = extract<55:48>(v16121)
  t1061 = extract<47:40>(v16121)
  t1062 = extract<39:32>(v16121)
  t1063 = extract<31:24>(v16121)
  t1064 = extract<23:16>(v16121)
  t1065 = extract<15:8>(v16121)
  t1066 = extract<63:56>(v16874)
  t1067 = extract<55:48>(v16874)
  t1068 = extract<47:40>(v16874)
  t1069 = extract<39:32>(v16874)
  t1070 = extract<31:24>(v16874)
  t1071 = extract<23:16>(v16874)
  t1072 = extract<15:8>(v16874)
  t1073 = extract<63:56>(v17072)
  t1074 = extract<55:48>(v17072)
  t1075 = extract<47:40>(v17072)
  t1076 = extract<39:32>(v17072)
  t1077 = extract<31:24>(v17072)
  t1078 = extract<23:16>(v17072)
  t1079 = extract<15:8>(v17072)
  t1080 = extract<63:56>(v17874)
  t1081 = extract<55:48>(v17874)
  t1082 = extract<47:40>(v17874)
  t1083 = extract<39:32>(v17874)
  t1084 = extract<31:24>(v17874)
  t1085 = extract<23:16>(v17874)
  t1086 = extract<15:8>(v17874)
  t1087 = extract<63:56>(v17956)
  t1088 = extract<55:48>(v17956)
  t1089 = extract<47:40>(v17956)
  t1090 = extract<39:32>(v17956)
  t1091 = extract<31:24>(v17956)
  t1092 = extract<23:16>(v17956)
  t1093 = extract<15:8>(v17956)
  t1094 = (((v18016 == 1) ? 0x1 : 0x0) & 0x1)
  t1095 = zext<?>(v18098)
  t1096 = (extract<31:0>(v18096) & v18099)
  t1097 = extract<63:56>(v18103)
  t1098 = extract<55:48>(v18103)
  t1099 = extract<47:40>(v18103)
  t1100 = extract<39:32>(v18103)
  t1101 = extract<31:24>(v18102)
  t1102 = extract<23:16>(v18102)
  t1103 = extract<15:8>(v18102)
  t1104 = extract<63:56>(v18174)
  t1105 = extract<55:48>(v18174)
  t1106 = extract<47:40>(v18174)
  t1107 = extract<39:32>(v18174)
  t1108 = extract<31:24>(v18174)
  t1109 = extract<23:16>(v18174)
  t1110 = extract<15:8>(v18174)
  t1111 = (v18643 - v18650)
  t1112 = (((v18581 == 1) ? 0x1 : 0x0) & 0x1)
  t1113 = zext<?>(v18709)
  t1114 = (extract<31:0>(v18669) & v18710)
  t1115 = extract<63:56>(v18714)
  t1116 = extract<55:48>(v18714)
  t1117 = extract<47:40>(v18714)
  t1118 = extract<39:32>(v18714)
  t1119 = extract<31:24>(v18713)
  t1120 = extract<23:16>(v18713)
  t1121 = extract<15:8>(v18713)
  t1122 = extract<63:56>(v18878)
  t1123 = extract<55:48>(v18878)
  t1124 = extract<47:40>(v18878)
  t1125 = extract<39:32>(v18878)
  t1126 = extract<31:24>(v18878)
  t1127 = extract<23:16>(v18878)
  t1128 = extract<15:8>(v18878)
  t1129 = extract<63:56>(v19041)
  t1130 = extract<55:48>(v19041)
  t1131 = extract<47:40>(v19041)
  t1132 = extract<39:32>(v19041)
  t1133 = extract<31:24>(v19041)
  t1134 = extract<23:16>(v19041)
  t1135 = extract<15:8>(v19041)
  t1136 = extract<63:56>(v19200)
  t1137 = extract<55:48>(v19200)
  t1138 = extract<47:40>(v19200)
  t1139 = extract<39:32>(v19200)
  t1140 = extract<31:24>(v19200)
  t1141 = extract<23:16>(v19200)
  t1142 = extract<15:8>(v19200)
  t1143 = (((v19244 == 0) ? 0x1 : 0x0) & 0x24)
  t1144 = zext<?>(v19299)
  t1145 = (v19300 & 0x1)
  t1146 = extract<63:56>(v19334)
  t1147 = extract<55:48>(v19334)
  t1148 = extract<47:40>(v19334)
  t1149 = extract<39:32>(v19334)
  t1150 = extract<31:24>(v19334)
  t1151 = extract<23:16>(v19334)
  t1152 = extract<15:8>(v19334)
  t1153 = extract<63:56>(v19030)
  t1154 = extract<55:48>(v19030)
  t1155 = extract<47:40>(v19030)
  t1156 = extract<39:32>(v19030)
  t1157 = extract<31:24>(v19030)
  t1158 = extract<23:16>(v19030)
  t1159 = extract<15:8>(v19030)
  t1160 = extract<63:56>(v19401)
  t1161 = extract<55:48>(v19401)
  t1162 = extract<47:40>(v19401)
  t1163 = extract<39:32>(v19401)
  t1164 = extract<31:24>(v19401)
  t1165 = extract<23:16>(v19401)
  t1166 = extract<15:8>(v19401)
  t1167 = extract<63:56>(v20453)
  t1168 = extract<55:48>(v20453)
  t1169 = extract<47:40>(v20453)
  t1170 = extract<39:32>(v20453)
  t1171 = extract<31:24>(v20453)
  t1172 = extract<23:16>(v20453)
  t1173 = extract<15:8>(v20453)
  t1174 = extract<63:56>(v20466)
  t1175 = extract<55:48>(v20466)
  t1176 = extract<47:40>(v20466)
  t1177 = extract<39:32>(v20466)
  t1178 = extract<31:24>(v20466)
  t1179 = extract<23:16>(v20466)
  t1180 = extract<15:8>(v20466)
  t1181 = extract<63:56>(v20479)
  t1182 = extract<55:48>(v20479)
  t1183 = extract<47:40>(v20479)
  t1184 = extract<39:32>(v20479)
  t1185 = extract<31:24>(v20479)
  t1186 = extract<23:16>(v20479)
  t1187 = extract<15:8>(v20479)
  t1188 = extract<63:56>(v20492)
  t1189 = extract<55:48>(v20492)
  t1190 = extract<47:40>(v20492)
  t1191 = extract<39:32>(v20492)
  t1192 = extract<31:24>(v20492)
  t1193 = extract<23:16>(v20492)
  t1194 = extract<15:8>(v20492)
  t1195 = extract<63:56>(v20518)
  t1196 = extract<55:48>(v20518)
  t1197 = extract<47:40>(v20518)
  t1198 = extract<39:32>(v20518)
  t1199 = extract<31:24>(v20518)
  t1200 = extract<23:16>(v20518)
  t1201 = extract<15:8>(v20518)
  t1202 = extract<63:56>(v19432)
  t1203 = extract<55:48>(v19432)
  t1204 = extract<47:40>(v19432)
  t1205 = extract<39:32>(v19432)
  t1206 = extract<31:24>(v19432)
  t1207 = extract<23:16>(v19432)
  t1208 = extract<15:8>(v19432)
  t1209 = extract<63:56>(v20100)
  t1210 = extract<55:48>(v20100)
  t1211 = extract<47:40>(v20100)
  t1212 = extract<39:32>(v20100)
  t1213 = extract<31:24>(v20100)
  t1214 = extract<23:16>(v20100)
  t1215 = extract<15:8>(v20100)
  t1216 = extract<63:56>(v20147)
  t1217 = extract<55:48>(v20147)
  t1218 = extract<47:40>(v20147)
  t1219 = extract<39:32>(v20147)
  t1220 = extract<31:24>(v20147)
  t1221 = extract<23:16>(v20147)
  t1222 = extract<15:8>(v20147)
  t1223 = extract<63:56>(v20746)
  t1224 = extract<55:48>(v20746)
  t1225 = extract<47:40>(v20746)
  t1226 = extract<39:32>(v20746)
  t1227 = extract<31:24>(v20746)
  t1228 = extract<23:16>(v20746)
  t1229 = extract<15:8>(v20746)
  t1230 = extract<63:56>(v20813)
  t1231 = extract<55:48>(v20813)
  t1232 = extract<47:40>(v20813)
  t1233 = extract<39:32>(v20813)
  t1234 = extract<31:24>(v20813)
  t1235 = extract<23:16>(v20813)
  t1236 = extract<15:8>(v20813)
  t1237 = (v20997 - 0x8)
  t1238 = (v20997 - 0x20)
  t1239 = (v21098 - v20991)
  t1240 = (extract<7:0>(v21128) & 0xf)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e5657: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a99b15: mov rbp, rsp
    rbp = v2770;

    // 0x140a99b1f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a99b2a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a99b42: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140a99b7a: mov r8, rdi
    r8 = v2871;

    // 0x140a99b7d: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140a99b89: sub rsi, r10
    rsi = t1;

    // 0x140a99b8c: mov rdx, rsi
    rdx = v2879;

    // 0x140a99b8f: sub rdx, rcx
    rdx = t2;

    // 0x140a99b9c: add rdi, rdx
    rdi = t3;

    // 0x140a99b9f: imul rdi, r8
    rdi = v2899;

    // 0x140a99ba3: mov rbx, r8
    rbx = v2873;

    // 0x140a99baa: add rcx, r10
    rcx = t4;

    // 0x140a99bb1: add rcx, rdi
    rcx = t5;

    // 0x140a99bc7: imul rdx, qword ptr [r12 + 8]
    rdx = t6;

    // 0x140a99bda: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140a99be6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140a99bf5: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a99c01: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a99c0d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140a99c1c: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140a99c24: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140a99c33: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140a99c5d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140a99c6c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140a99c96: sub rsi, rcx
    rsi = t7;

    // 0x140a99ca3: add rdi, rsi
    rdi = t8;

    // 0x140a99ca6: imul rdi, rbx
    rdi = v3158;

    // 0x140a99caa: add rcx, r10
    rcx = t9;

    // 0x140a99cad: add rcx, rdi
    rcx = t10;

    // 0x140a99cc6: mov rdi, r9
    rdi = v3050;

    // 0x140a99cda: mov rsi, r9
    rsi = v3050;

    // 0x140a99cf2: mov r10, rdi
    r10 = v3209;

    // 0x140a99cf5: mov rbx, rdi
    rbx = v3209;

    // 0x140a99cf8: xor r10, r9
    r10 = v3247;

    // 0x140a99cff: mov rcx, r10
    rcx = v3260;

    // 0x140a99d06: mov rdi, r10
    rdi = v3260;

    // 0x140a99d14: or rsi, r8
    rsi = v3215;

    // 0x140a99d28: mov r9, rbx
    r9 = v3251;

    // 0x140a99d2b: mov r15, rbx
    r15 = v3251;

    // 0x140a99d2e: xor r9, r8
    r9 = v3314;

    // 0x140a99d35: mov rcx, r9
    rcx = v3327;

    // 0x140a99d3c: mov r10, r9
    r10 = v3327;

    // 0x140a99d50: mov rbx, r10
    rbx = v3363;

    // 0x140a99d5d: mov r9, r15
    r9 = v3318;

    // 0x140a99d60: mov rdx, r15
    rdx = v3318;

    // 0x140a99d6a: xor r9, r8
    r9 = v3376;

    // 0x140a99d71: mov rcx, r9
    rcx = v3400;

    // 0x140a99d78: mov r10, r9
    r10 = v3400;

    // 0x140a99d99: mov r15, rbx
    r15 = v3374;

    // 0x140a99dbc: or r8, rcx
    r8 = v3431;

    // 0x140a99dcc: mov r9, rdx
    r9 = v3380;

    // 0x140a99dcf: xor r9, r8
    r9 = v3504;

    // 0x140a99dd6: mov rcx, r9
    rcx = v3515;

    // 0x140a99ddd: mov r10, r9
    r10 = v3515;

    // 0x140a99e0b: imul rdi, r14
    rdi = v3480;

    // 0x140a99e40: mov r9, r11
    r9 = v2831;

    // 0x140a99e83: mov rdi, rcx
    rdi = v3736;

    // 0x140a99e86: mov r8, rcx
    r8 = v3736;

    // 0x140a99e89: xor rdi, rax
    rdi = v3743;

    // 0x140a99e90: mov rcx, rdi
    rcx = v3756;

    // 0x140a99e97: mov rsi, rdi
    rsi = v3756;

    // 0x140a99eb2: mov rdi, r8
    rdi = v3747;

    // 0x140a99eb5: mov r11, r8
    r11 = v3747;

    // 0x140a99eb8: xor rdi, rax
    rdi = v3796;

    // 0x140a99ebf: mov rcx, rdi
    rcx = v3809;

    // 0x140a99ec6: mov rbx, rdi
    rbx = v3809;

    // 0x140a99eee: mov r15, qword ptr [rbp - 0x10]
    r15 = v3065;

    // 0x140a99ef2: sub rdi, r15
    rdi = t11;

    // 0x140a99efc: lea r8, [rdi + rdx]
    r8 = t12;

    // 0x140a99f00: sub r8, rax
    r8 = t13;

    // 0x140a99f28: mov r10, r11
    r10 = v3800;

    // 0x140a99f2b: mov rdx, r11
    rdx = v3800;

    // 0x140a99f32: xor r10, rsi
    r10 = v3918;

    // 0x140a99f39: mov rcx, r10
    rcx = v3942;

    // 0x140a99f40: mov r11, r10
    r11 = v3942;

    // 0x140a99f51: or r9, r14
    r9 = v3916;

    // 0x140a99f57: mov r14, rbx
    r14 = v3845;

    // 0x140a99f86: xor rdx, rsi
    rdx = v4038;

    // 0x140a99f8d: mov rcx, rdx
    rcx = v4047;

    // 0x140a99f94: mov rbx, rdx
    rbx = v4047;

    // 0x140a99fc6: or rcx, r10
    rcx = v4126;

    // 0x140a99fc9: or rcx, r9
    rcx = v4128;

    // 0x140a99fd0: add rdi, r14
    rdi = t14;

    // 0x140a99fd3: sub rdi, rax
    rdi = t15;

    // 0x140a99fd6: add rax, r15
    rax = t16;

    // 0x140a99fd9: imul r8, rcx
    r8 = v3874;

    // 0x140a99fdd: mov r9, rcx
    r9 = v4135;

    // 0x140a99fe0: sub rdi, r8
    rdi = t17;

    // 0x140a99fe3: add rax, r8
    rax = t18;

    // 0x140a99fea: add rax, rdi
    rax = v4182;

    // 0x140a9a00c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2831;

    // 0x140a9a024: mov rsi, rcx
    rsi = v4238;

    // 0x140a9a03f: mov r15, rdi
    r15 = v4268;

    // 0x140a9a042: mov r8, qword ptr [rbp - 0x28]
    r8 = v3011;

    // 0x140a9a049: mov rcx, r15
    rcx = v4274;

    // 0x140a9a05c: mov rcx, r8
    rcx = v4272;

    // 0x140a9a065: mov r8, rcx
    r8 = v4304;

    // 0x140a9a07d: imul rdx, r9
    rdx = v4294;

    // 0x140a9a084: mov rax, rsi
    rax = v4246;

    // 0x140a9a08a: mov rdx, qword ptr [rbp - 8]
    rdx = v3658;

    // 0x140a9a09d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2873;

    // 0x140a9a0a1: imul rcx, r10
    rcx = v4358;

    // 0x140a9a0ae: mov rsi, r14
    rsi = v4142;

    // 0x140a9a0c6: mov rcx, r15
    rcx = v4274;

    // 0x140a9a0e9: imul rdx, r9
    rdx = v4454;

    // 0x140a9a0f0: imul r8, r10
    r8 = v4484;

    // 0x140a9a0f4: mov r13, rdi
    r13 = v4268;

    // 0x140a9a104: mov r11, qword ptr [rbp - 0x20]
    r11 = v2875;

    // 0x140a9a108: sub r11, rdi
    r11 = t19;

    // 0x140a9a115: mov rdx, r14
    rdx = v4431;

    // 0x140a9a131: mov rsi, rdi
    rsi = v4558;

    // 0x140a9a141: mov r12, r14
    r12 = v4431;

    // 0x140a9a144: sub r12, rdi
    r12 = v4590;

    // 0x140a9a147: mov rbx, r14
    rbx = v4431;

    // 0x140a9a14e: mov rax, rdi
    rax = v4558;

    // 0x140a9a16b: or rbx, r12
    rbx = v4642;

    // 0x140a9a178: mov rax, rbx
    rax = v4672;

    // 0x140a9a17b: xor rax, rdx
    rax = v4679;

    // 0x140a9a182: mov rcx, rax
    rcx = v4690;

    // 0x140a9a189: mov rsi, rax
    rsi = v4690;

    // 0x140a9a196: mov r9, rsi
    r9 = v4719;

    // 0x140a9a1a3: mov r10, rbx
    r10 = v4672;

    // 0x140a9a1a6: xor r10, rax
    r10 = v4728;

    // 0x140a9a1ad: mov rcx, r10
    rcx = v4739;

    // 0x140a9a1b4: mov rsi, r10
    rsi = v4739;

    // 0x140a9a1ef: mov rsi, rbx
    rsi = v4672;

    // 0x140a9a1f2: xor rsi, rax
    rsi = v4819;

    // 0x140a9a1f9: mov rcx, rsi
    rcx = v4830;

    // 0x140a9a200: mov r10, rsi
    r10 = v4830;

    // 0x140a9a207: shr r10, cl
    r10 = v4845;

    // 0x140a9a236: or rax, rdx
    rax = v4799;

    // 0x140a9a247: mov rdx, rbx
    rdx = v4672;

    // 0x140a9a24a: xor rdx, rax
    rdx = v4933;

    // 0x140a9a251: mov rcx, rdx
    rcx = v4944;

    // 0x140a9a258: mov r10, rdx
    r10 = v4944;

    // 0x140a9a293: mov r12, r11
    r12 = v4535;

    // 0x140a9a296: imul rax, r11
    rax = v4535;

    // 0x140a9a29a: add rax, r13
    rax = v5045;

    // 0x140a9a29d: sub rdi, r14
    rdi = v4558;

    // 0x140a9a2a0: mov rcx, qword ptr [rbp - 8]
    rcx = v3658;

    // 0x140a9a2a8: add rdi, r14
    rdi = v4431;

    // 0x140a9a2bd: mov r14, qword ptr [rbp - 0x40]
    r14 = v2831;

    // 0x140a9a2d5: mov r9, qword ptr [rbp - 0x60]
    r9 = v4172;

    // 0x140a9a2d9: imul rsi, r9
    rsi = v5115;

    // 0x140a9a2e1: mov rax, r13
    rax = v5123;

    // 0x140a9a2e4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3011;

    // 0x140a9a2f7: mov r11, qword ptr [rbp - 0x38]
    r11 = v3704;

    // 0x140a9a2ff: add rcx, rdx
    rcx = v5161;

    // 0x140a9a30c: mov r10, qword ptr [rdx + rcx]
    r10 = v5071;

    // 0x140a9a31d: mov rcx, r15
    rcx = v4274;

    // 0x140a9a341: imul rsi, r9
    rsi = v5208;

    // 0x140a9a345: mov rdi, r9
    rdi = v5117;

    // 0x140a9a358: add rdx, r12
    rdx = t20;

    // 0x140a9a365: add rsi, rdx
    rsi = t21;

    // 0x140a9a368: mov r9, qword ptr [rbp - 0x18]
    r9 = v2873;

    // 0x140a9a36c: imul rcx, r9
    rcx = v5240;

    // 0x140a9a370: mov r12, qword ptr [rbp - 0x30]
    r12 = v4498;

    // 0x140a9a374: mov rdx, r12
    rdx = v5281;

    // 0x140a9a37a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5267;

    // 0x140a9a37f: add rsi, rdx
    rsi = v5293;

    // 0x140a9a385: mov r13, qword ptr [rbp - 8]
    r13 = v3658;

    // 0x140a9a38d: mov r8, qword ptr [rbp - 0x98]
    r8 = v4382;

    // 0x140a9a394: mov rdx, r8
    rdx = v5319;

    // 0x140a9a39e: sub rdx, r10
    rdx = v5321;

    // 0x140a9a3a5: add rdx, r10
    rdx = v5185;

    // 0x140a9a3cd: imul rsi, rdi
    rsi = v5384;

    // 0x140a9a3d4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3011;

    // 0x140a9a3e2: add rcx, rdx
    rcx = v5416;

    // 0x140a9a3e5: movzx eax, byte ptr [rbp - 0xb0]
    rax = t22;

    // 0x140a9a407: mov r11, r14
    r11 = v5096;

    // 0x140a9a42a: imul rdx, rdi
    rdx = v5467;

    // 0x140a9a42e: mov rcx, rax
    rcx = v5485;

    // 0x140a9a43b: imul rcx, r9
    rcx = v5509;

    // 0x140a9a43f: mov r13, r9
    r13 = v5275;

    // 0x140a9a442: mov rsi, r12
    rsi = v5281;

    // 0x140a9a448: mov rdx, r8
    rdx = v5319;

    // 0x140a9a455: mov r15, qword ptr [rbp - 0x10]
    r15 = v5025;

    // 0x140a9a459: imul rdx, r15
    rdx = v5537;

    // 0x140a9a45d: add rdx, rsi
    rdx = v5547;

    // 0x140a9a46d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3024;

    // 0x140a9a471: mov r8, qword ptr [rbp - 0x20]
    r8 = v2875;

    // 0x140a9a475: sub r8, r9
    r8 = t23;

    // 0x140a9a478: mov rdi, r8
    rdi = v5572;

    // 0x140a9a47b: mov r14, r8
    r14 = v5572;

    // 0x140a9a47e: sub rdi, rsi
    rdi = t24;

    // 0x140a9a48b: add r8, rdi
    r8 = t25;

    // 0x140a9a49e: mov rsi, qword ptr [rbp - 8]
    rsi = v3658;

    // 0x140a9a4a6: add rdi, r8
    rdi = v5612;

    // 0x140a9a4c5: mov rdx, r10
    rdx = v5406;

    // 0x140a9a4db: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4172;

    // 0x140a9a4df: imul rcx, rsi
    rcx = v5688;

    // 0x140a9a4e3: mov rdx, r8
    rdx = v5634;

    // 0x140a9a4f8: imul rax, rsi
    rax = v5735;

    // 0x140a9a4fc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4498;

    // 0x140a9a503: imul rax, r13
    rax = v5749;

    // 0x140a9a51e: mov rax, qword ptr [rbp - 0x48]
    rax = v4238;

    // 0x140a9a525: imul rax, r15
    rax = v5809;

    // 0x140a9a52c: mov r15, rax
    r15 = v5821;

    // 0x140a9a53c: mov r8, r11
    r8 = v5455;

    // 0x140a9a53f: sub r14, rax
    r14 = t26;

    // 0x140a9a54c: add rcx, r14
    rcx = t27;

    // 0x140a9a55f: mov r14, qword ptr [rbp - 8]
    r14 = v3658;

    // 0x140a9a567: add rdx, rcx
    rdx = v5870;

    // 0x140a9a57b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3318;

    // 0x140a9a582: mov rax, r9
    rax = v5905;

    // 0x140a9a585: xor rax, rdx
    rax = v5903;

    // 0x140a9a58c: mov rcx, rax
    rcx = v5916;

    // 0x140a9a593: mov rsi, rax
    rsi = v5916;

    // 0x140a9a5a0: mov r10, rsi
    r10 = v5945;

    // 0x140a9a5ad: mov rdi, r9
    rdi = v5905;

    // 0x140a9a5b0: xor rdi, rsi
    rdi = v5954;

    // 0x140a9a5b7: mov rcx, rdi
    rcx = v5965;

    // 0x140a9a5be: mov rax, rdi
    rax = v5965;

    // 0x140a9a5c5: shr rax, cl
    rax = v5980;

    // 0x140a9a5dd: mov rsi, r9
    rsi = v5905;

    // 0x140a9a5e0: mov r11, r9
    r11 = v5905;

    // 0x140a9a5e3: xor rsi, rdx
    rsi = v6009;

    // 0x140a9a5ea: mov rcx, rsi
    rcx = v6022;

    // 0x140a9a5f1: mov r9, rsi
    r9 = v6022;

    // 0x140a9a61c: mov rsi, r11
    rsi = v6013;

    // 0x140a9a61f: xor rsi, rdx
    rsi = v6078;

    // 0x140a9a626: mov rcx, rsi
    rcx = v6089;

    // 0x140a9a62d: mov r9, rsi
    r9 = v6089;

    // 0x140a9a67d: mov r9, r11
    r9 = v6013;

    // 0x140a9a680: xor r9, rdi
    r9 = v6204;

    // 0x140a9a687: mov rcx, r9
    rcx = v6215;

    // 0x140a9a68e: mov r10, r9
    r10 = v6215;

    // 0x140a9a6d5: sub r9, rdx
    r9 = v6318;

    // 0x140a9a6d8: imul r9, rax
    r9 = v6320;

    // 0x140a9a6dc: mov rax, qword ptr [rbp - 0x100]
    rax = v4018;

    // 0x140a9a6f2: mov r11, qword ptr [rbp - 0x50]
    r11 = v4111;

    // 0x140a9a707: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3800;

    // 0x140a9a70b: xor rsi, rax
    rsi = v6374;

    // 0x140a9a712: mov rcx, rsi
    rcx = v6385;

    // 0x140a9a719: mov rdi, rsi
    rdi = v6385;

    // 0x140a9a731: add r9, rdx
    r9 = v6328;

    // 0x140a9a741: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4204;

    // 0x140a9a748: mov rdx, r10
    rdx = v6450;

    // 0x140a9a74b: xor rdx, rax
    rdx = v6448;

    // 0x140a9a752: mov rcx, rdx
    rcx = v6461;

    // 0x140a9a759: mov rsi, rdx
    rsi = v6461;

    // 0x140a9a760: shr rsi, cl
    rsi = v6476;

    // 0x140a9a770: mov r12, rcx
    r12 = v6492;

    // 0x140a9a784: mov rdi, r10
    rdi = v6450;

    // 0x140a9a787: xor rdi, rax
    rdi = v6513;

    // 0x140a9a78e: mov rcx, rdi
    rcx = v6524;

    // 0x140a9a795: mov rdx, rdi
    rdx = v6524;

    // 0x140a9a7b3: mov rdi, r10
    rdi = v6450;

    // 0x140a9a7b6: mov r15, r10
    r15 = v6450;

    // 0x140a9a7b9: xor rdi, rax
    rdi = v6571;

    // 0x140a9a7c0: mov rcx, rdi
    rcx = v6584;

    // 0x140a9a7c7: mov r10, rdi
    r10 = v6584;

    // 0x140a9a802: mov rdi, r15
    rdi = v6575;

    // 0x140a9a805: xor rdi, rsi
    rdi = v6656;

    // 0x140a9a80c: mov rcx, rdi
    rcx = v6667;

    // 0x140a9a813: mov r10, rdi
    r10 = v6667;

    // 0x140a9a840: mov rdi, rdx
    rdi = v6741;

    // 0x140a9a84d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3318;

    // 0x140a9a854: xor rdx, rax
    rdx = v6745;

    // 0x140a9a85b: mov rcx, rdx
    rcx = v6756;

    // 0x140a9a862: mov rsi, rdx
    rsi = v6756;

    // 0x140a9a86c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3576;

    // 0x140a9a891: sub rsi, r12
    rsi = v6841;

    // 0x140a9a8af: xor rbx, rax
    rbx = v6878;

    // 0x140a9a8b6: mov rcx, rbx
    rcx = v6887;

    // 0x140a9a8bd: mov rsi, rbx
    rsi = v6887;

    // 0x140a9a8d5: mov r11, rsi
    r11 = v6927;

    // 0x140a9a8e6: mov r8, qword ptr [rbp - 8]
    r8 = v3658;

    // 0x140a9a8f1: add rsi, r9
    rsi = v6432;

    // 0x140a9a90f: sub r11, rdi
    r11 = v6999;

    // 0x140a9a91c: mov r15, qword ptr [rbp - 0x98]
    r15 = v4382;

    // 0x140a9a923: mov r14, r15
    r14 = v7017;

    // 0x140a9a92d: mov rcx, r14
    rcx = v7028;

    // 0x140a9a934: mov rax, r14
    rax = v7028;

    // 0x140a9a95c: mov r14, r15
    r14 = v7017;

    // 0x140a9a966: mov rcx, r14
    rcx = v7089;

    // 0x140a9a96d: mov rbx, r14
    rbx = v7089;

    // 0x140a9a97e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5025;

    // 0x140a9a989: mov r12, r8
    r12 = v6953;

    // 0x140a9a9b1: mov r11, r15
    r11 = v7017;

    // 0x140a9a9b4: mov r8, r15
    r8 = v7017;

    // 0x140a9a9be: mov rcx, r11
    rcx = v7194;

    // 0x140a9a9c5: mov r15, r11
    r15 = v7194;

    // 0x140a9a9f8: mov r15, r8
    r15 = v7185;

    // 0x140a9aa02: mov rcx, r15
    rcx = v7278;

    // 0x140a9aa09: mov r12, r15
    r12 = v7278;

    // 0x140a9aa10: shr r12, cl
    r12 = v7293;

    // 0x140a9aa13: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5720;

    // 0x140a9aa17: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5788;

    // 0x140a9aa29: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5761;

    // 0x140a9aa30: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5884;

    // 0x140a9aa37: mov r13, qword ptr [rbp - 0x48]
    r13 = v6145;

    // 0x140a9aa64: mov r9, rcx
    r9 = v7380;

    // 0x140a9aa78: mov rcx, r8
    rcx = v7398;

    // 0x140a9aa7f: mov r15, r8
    r15 = v7398;

    // 0x140a9aa97: sub r15, qword ptr [rbp - 0x80]
    r15 = v7445;

    // 0x140a9aa9b: sub r15, rdx
    r15 = v7453;

    // 0x140a9aa9e: sub r15, rdi
    r15 = v7461;

    // 0x140a9aaa1: sub r15, r10
    r15 = v7469;

    // 0x140a9aab8: add rsi, rdi
    rsi = v7495;

    // 0x140a9aabb: add rsi, r10
    rsi = v7503;

    // 0x140a9aacf: mov r8, r9
    r8 = v7387;

    // 0x140a9aad6: add rcx, rax
    rcx = v7521;

    // 0x140a9aae7: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x140a9aaee: mov r9d, dword ptr [rbp - 0xb0]
    r9 = t28;

    // 0x140a9aaf5: sub r9, r10
    r9 = t29;

    // 0x140a9ab02: lea rax, [r9 + rdx]
    rax = t30;

    // 0x140a9ab06: mov r12, qword ptr [rbp - 0x20]
    r12 = v6300;

    // 0x140a9ab0a: imul rax, r12
    rax = v7589;

    // 0x140a9ab1d: mov r14, qword ptr [rbp - 0x110]
    r14 = v5185;

    // 0x140a9ab2e: sub rdx, rax
    rdx = t31;

    // 0x140a9ab31: mov rsi, rdx
    rsi = v7625;

    // 0x140a9ab34: sub rsi, r10
    rsi = t32;

    // 0x140a9ab37: add rdi, rsi
    rdi = t33;

    // 0x140a9ab3a: add rdi, r14
    rdi = v7643;

    // 0x140a9ab3d: add rdx, r9
    rdx = t34;

    // 0x140a9ab40: add rax, r10
    rax = t35;

    // 0x140a9ab55: sub rdx, rdi
    rdx = v7659;

    // 0x140a9ab58: mov r15, qword ptr [rbp - 0x30]
    r15 = v6794;

    // 0x140a9ab5c: imul rdx, r15
    rdx = v7688;

    // 0x140a9ab60: sub r9, rax
    r9 = t36;

    // 0x140a9ab63: sub r9, rdi
    r9 = v7702;

    // 0x140a9ab66: sub r9, rdx
    r9 = t37;

    // 0x140a9ab73: add r10, r9
    r10 = t38;

    // 0x140a9ab76: add rsi, qword ptr [rbp - 0x130]
    rsi = t39;

    // 0x140a9ab7d: sub rsi, rdi
    rsi = v7736;

    // 0x140a9ab80: add rax, rdi
    rax = v7667;

    // 0x140a9ab83: sub rsi, rdx
    rsi = t40;

    // 0x140a9ab86: add rax, rdx
    rax = t41;

    // 0x140a9ab89: mov rdx, r10
    rdx = v7728;

    // 0x140a9ab91: sub rsi, rdx
    rsi = v7760;

    // 0x140a9ab94: sub r10, rdx
    r10 = v7728;

    // 0x140a9ab97: add rax, rdx
    rax = v7768;

    // 0x140a9ab9a: mov r13, qword ptr [rbp - 0x10]
    r13 = v7131;

    // 0x140a9aba2: sub r10, rsi
    r10 = v7790;

    // 0x140a9aba5: add rax, rsi
    rax = v7798;

    // 0x140a9abb2: add rdx, rax
    rdx = t42;

    // 0x140a9abb9: add rdx, r10
    rdx = v7830;

    // 0x140a9abbc: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x140a9ac01: mov r14, qword ptr [rbp - 0x158]
    r14 = v2805;

    // 0x140a9ac08: mov rdi, r14
    rdi = v7920;

    // 0x140a9ac0b: and rdi, rsi
    rdi = t43;

    // 0x140a9ac0e: sub rdi, r14
    rdi = t44;

    // 0x140a9ac15: add rdi, r9
    rdi = t45;

    // 0x140a9ac18: mov r9, rdi
    r9 = v7941;

    // 0x140a9ac1b: imul r9, r12
    r9 = v7949;

    // 0x140a9ac1f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3052;

    // 0x140a9ac26: sub rbx, r14
    rbx = t46;

    // 0x140a9ac29: sub rbx, r9
    rbx = t47;

    // 0x140a9ac2c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6356;

    // 0x140a9ac34: add rbx, r9
    rbx = v7951;

    // 0x140a9ac41: imul r9, r14
    r9 = t48;

    // 0x140a9ac45: add r14, rbx
    r14 = t49;

    // 0x140a9ac48: sub rdi, rbx
    rdi = t50;

    // 0x140a9ac4b: sub r9, rbx
    r9 = t51;

    // 0x140a9ac4e: imul rdi, r15
    rdi = v8001;

    // 0x140a9ac52: mov r8, r15
    r8 = v7696;

    // 0x140a9ac55: add r14, rdi
    r14 = t52;

    // 0x140a9ac58: sub r9, rdi
    r9 = t53;

    // 0x140a9ac5b: mov r11, qword ptr [rbp - 8]
    r11 = v7387;

    // 0x140a9ac5f: mov rbx, r11
    rbx = v8039;

    // 0x140a9ac62: mov r15, qword ptr [rbp - 0x18]
    r15 = v6982;

    // 0x140a9ac66: or rbx, r15
    rbx = v8043;

    // 0x140a9ac69: mov rdi, r13
    rdi = v7806;

    // 0x140a9ac6c: or rbx, r13
    rbx = v7806;

    // 0x140a9ac73: mov r13, rbx
    r13 = v8054;

    // 0x140a9ac76: add r9, r14
    r9 = v8023;

    // 0x140a9ac79: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x140a9ac8e: mov rbx, qword ptr [rbp - 0x168]
    rbx = v2818;

    // 0x140a9ac9d: add r9, rbx
    r9 = v8090;

    // 0x140a9acb3: mov r12, qword ptr [rbp - 0x148]
    r12 = v2985;

    // 0x140a9acba: sub r9, r12
    r9 = t54;

    // 0x140a9acc7: add rbx, r9
    rbx = t55;

    // 0x140a9acca: mov r9, r15
    r9 = v8043;

    // 0x140a9aced: add r9, r12
    r9 = v8125;

    // 0x140a9acf0: imul r12, r15
    r12 = t56;

    // 0x140a9acf4: add rbx, r14
    rbx = v8137;

    // 0x140a9acf7: add r12, r14
    r12 = v8171;

    // 0x140a9acfe: add r9, rbx
    r9 = v8163;

    // 0x140a9ad01: sub r12, rbx
    r12 = v8183;

    // 0x140a9ad08: add r12, r9
    r12 = v8195;

    // 0x140a9ad0f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2998;

    // 0x140a9ad16: sub rbx, rcx
    rbx = t57;

    // 0x140a9ad23: add r9, rbx
    r9 = t58;

    // 0x140a9ad26: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3615;

    // 0x140a9ad2d: or rdi, r11
    rdi = v8254;

    // 0x140a9ad30: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4904;

    // 0x140a9ad37: or rbx, rdi
    rbx = v8256;

    // 0x140a9ad3a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5008;

    // 0x140a9ad41: or rdi, qword ptr [rbp - 0x128]
    rdi = v4806;

    // 0x140a9ad48: or rdi, rbx
    rdi = v8265;

    // 0x140a9ad4b: imul rdi, r9
    rdi = v8246;

    // 0x140a9ad5c: add r9, rdi
    r9 = t59;

    // 0x140a9ad66: mov r15, rax
    r15 = v8075;

    // 0x140a9ad69: mov r9, qword ptr [rbp - 0x160]
    r9 = v3037;

    // 0x140a9ad70: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3011;

    // 0x140a9ad74: sub rbx, r9
    rbx = t60;

    // 0x140a9ad77: add rbx, rdx
    rbx = t61;

    // 0x140a9ad7a: mov r14, qword ptr [rbp - 0x88]
    r14 = v7311;

    // 0x140a9ad81: sub r14, r9
    r14 = t62;

    // 0x140a9ad84: mov rax, r14
    rax = v8345;

    // 0x140a9ad87: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6300;

    // 0x140a9ad8b: imul rax, rdi
    rax = v8353;

    // 0x140a9ad8f: sub rbx, rax
    rbx = t63;

    // 0x140a9ad9c: add rdx, rbx
    rdx = t64;

    // 0x140a9ada3: mov r11, rsi
    r11 = v7973;

    // 0x140a9ada6: add rdx, rax
    rdx = v8357;

    // 0x140a9adb3: imul rax, r9
    rax = t65;

    // 0x140a9adb7: add r9, rdx
    r9 = t66;

    // 0x140a9adba: sub r14, rdx
    r14 = t67;

    // 0x140a9adbd: sub rax, rdx
    rax = t68;

    // 0x140a9adc0: mov r12, r8
    r12 = v8021;

    // 0x140a9adc3: imul r14, r8
    r14 = v8407;

    // 0x140a9adc7: add r9, r14
    r9 = t69;

    // 0x140a9adca: sub rax, r14
    rax = t70;

    // 0x140a9add1: add rax, r9
    rax = v8429;

    // 0x140a9aded: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3721;

    // 0x140a9ae08: mov rsi, rdx
    rsi = v8509;

    // 0x140a9ae69: sub r10, rax
    r10 = v8663;

    // 0x140a9ae6f: movzx r9d, byte ptr [rbp - 0xb0]
    r9 = t71;

    // 0x140a9ae77: add r9, r10
    r9 = t72;

    // 0x140a9ae7a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3318;

    // 0x140a9ae81: add rcx, r10
    rcx = v8665;

    // 0x140a9ae8b: imul rdx, rdi
    rdx = v8673;

    // 0x140a9ae8f: sub r9, rdx
    r9 = t73;

    // 0x140a9ae98: add rdx, rax
    rdx = v8710;

    // 0x140a9ae9f: sub rcx, r9
    rcx = v8722;

    // 0x140a9aea2: sub r10, r9
    r10 = v8730;

    // 0x140a9aea5: add rdx, r9
    rdx = v8738;

    // 0x140a9aea8: mov rax, rcx
    rax = v8750;

    // 0x140a9aeab: imul rax, r12
    rax = v8774;

    // 0x140a9aeca: add rax, r10
    rax = v8817;

    // 0x140a9aede: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3078;

    // 0x140a9aeed: add rax, rcx
    rax = v8842;

    // 0x140a9af05: mov rax, qword ptr [rbp - 0x38]
    rax = v6276;

    // 0x140a9af1f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3024;

    // 0x140a9af23: add rsi, r8
    rsi = v8904;

    // 0x140a9af26: sub r8, rcx
    r8 = v8904;

    // 0x140a9af44: mov r8, qword ptr [rbp - 0x18]
    r8 = v6982;

    // 0x140a9af56: lea r14, [rbx + r10]
    r14 = v8944;

    // 0x140a9af5a: imul r14, rdi
    r14 = v8946;

    // 0x140a9af72: sub rbx, r15
    rbx = v8952;

    // 0x140a9af7c: sub rbx, r10
    rbx = v8974;

    // 0x140a9af90: mov rax, qword ptr [rbp - 0xc8]
    rax = v3091;

    // 0x140a9afb7: add r8, rax
    r8 = v9016;

    // 0x140a9afcc: add rcx, r9
    rcx = v9024;

    // 0x140a9afcf: add rax, r9
    rax = v9024;

    // 0x140a9afd2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7131;

    // 0x140a9afda: add r8, rcx
    r8 = v9070;

    // 0x140a9afdd: sub rax, rcx
    rax = v9060;

    // 0x140a9afe0: mov r11, qword ptr [rbp - 8]
    r11 = v7387;

    // 0x140a9afe8: add rax, r8
    rax = v9074;

    // 0x140a9afeb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x140a9aff9: mov r8, qword ptr [rbp - 0x178]
    r8 = v3117;

    // 0x140a9b007: and rcx, r8
    rcx = t74;

    // 0x140a9b00a: sub rcx, r8
    rcx = t75;

    // 0x140a9b00d: add rcx, qword ptr [rbp - 0xc0]
    rcx = v9128;

    // 0x140a9b014: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3052;

    // 0x140a9b01b: sub r9, r8
    r9 = t76;

    // 0x140a9b01e: mov rax, qword ptr [rbp - 0x20]
    rax = v6300;

    // 0x140a9b022: imul rax, r9
    rax = v9146;

    // 0x140a9b026: sub rcx, rax
    rcx = t77;

    // 0x140a9b02e: add rcx, rax
    rcx = v9156;

    // 0x140a9b031: sub r9, rcx
    r9 = t78;

    // 0x140a9b034: imul r9, qword ptr [rbp - 0x30]
    r9 = v9180;

    // 0x140a9b043: imul rax, r8
    rax = t79;

    // 0x140a9b047: add r8, rcx
    r8 = t80;

    // 0x140a9b04a: sub rax, rcx
    rax = t81;

    // 0x140a9b04d: add r8, r9
    r8 = t82;

    // 0x140a9b050: sub rax, r9
    rax = t83;

    // 0x140a9b058: add rax, r8
    rax = v9214;

    // 0x140a9b05b: mov r8, rdx
    r8 = v9104;

    // 0x140a9b065: add r13, qword ptr [rbp - 0x28]
    r13 = v8883;

    // 0x140a9b069: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6927;

    // 0x140a9b070: sub rcx, r13
    rcx = v9263;

    // 0x140a9b080: add r13, qword ptr [rbp - 0xd8]
    r13 = v2792;

    // 0x140a9b098: add rdx, rax
    rdx = v9293;

    // 0x140a9b0a2: sub rbx, r12
    rbx = v8994;

    // 0x140a9b0b6: sub rbx, rax
    rbx = v9324;

    // 0x140a9b0cd: add rsi, r15
    rsi = v9368;

    // 0x140a9b0d0: add rsi, r10
    rsi = v9376;

    // 0x140a9b0d3: add rsi, r12
    rsi = v9384;

    // 0x140a9b0d6: add rsi, rax
    rsi = v9392;

    // 0x140a9b0d9: add rsi, rdx
    rsi = v9400;

    // 0x140a9b0ed: mov r12, r8
    r12 = v9242;

    // 0x140a9b0f7: pop rbp
    rbp = v2057;

    // 0x1403a486f: mov rsp, r12
    rsp = v9434;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7842;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8067;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8100;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8215;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8302;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8449;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8821;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8852;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9096;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9234;

    // 0x140082b46: mov rsi, r9
    rsi = v9492;

    // 0x140082b49: mov ebx, ecx
    rbx = t84;

    // 0x140082b55: mov r13, r9
    r13 = v9492;

    // 0x140082b58: imul r13, rax
    r13 = t85;

    // 0x140082b5c: mov r9, r13
    r9 = v9653;

    // 0x140082b5f: shr r9, 0x20
    r9 = t86;

    // 0x140082b63: mov rcx, r13
    rcx = v9653;

    // 0x140082b66: shr rcx, 0x3c
    rcx = t87;

    // 0x140082b6a: shr r9, cl
    r9 = t88;

    // 0x140082dcf: pop rbx
    rbx = v9512;

    // 0x140082dd0: pop rbp
    rbp = v9504;

    // 0x140082dd1: pop rdi
    rdi = v9514;

    // 0x140082dd2: pop rsi
    rsi = v9482;

    // 0x140082dd3: pop r12
    r12 = v9472;

    // 0x140082dd5: pop r13
    r13 = v9496;

    // 0x140082dd7: pop r14
    r14 = v9474;

    // 0x140082dd9: pop r15
    r15 = v9498;

    // 0x14038d0ae: pop rax
    rax = v9690;

    // 0x14038d0c9: pop rax
    rax = v9953;

    // 0x14038d18b: pop rbx
    rbx = v9706;

    // 0x14038d18c: pop rax
    rax = v10000;

    // 0x141a57171: mov rax, qword ptr [r12]
    rax = v10349;

    // 0x14295d255: mov rbp, rsp
    rbp = v10442;

    // 0x14295d25f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v9987;

    // 0x14295d267: mov r15, qword ptr [r12 + 0x198]
    r15 = v10403;

    // 0x14295d29a: mov rdx, rcx
    rdx = v10515;

    // 0x14295d29d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9518;

    // 0x14295d2c3: mov r10, r9
    r10 = v10534;

    // 0x14295d2db: mov r13, rdx
    r13 = v10517;

    // 0x14295d30a: mov r9, rdx
    r9 = v10646;

    // 0x14295d31d: sub rdx, rax
    rdx = v10659;

    // 0x14295d331: mov r14, r9
    r14 = v10648;

    // 0x14295d338: add rcx, rax
    rcx = v10582;

    // 0x14295d384: imul rax, rsi
    rax = t89;

    // 0x14295d388: add rax, qword ptr [r12 + 0x100]
    rax = t90;

    // 0x14295d397: mov rax, qword ptr [r12]
    rax = v10382;

    // 0x14295d39f: mov rax, qword ptr [r12 + 8]
    rax = v9668;

    // 0x14295d3a8: mov rax, qword ptr [r12 + 0x30]
    rax = v9468;

    // 0x14295d3b1: mov r9, qword ptr [r12 + 0x48]
    r9 = v9718;

    // 0x14295d3bd: mov rsi, qword ptr [r12 + 0x88]
    rsi = v9715;

    // 0x14295d3c9: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v10062;

    // 0x14295d3d8: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v9675;

    // 0x14295d3e7: mov r11, qword ptr [r12 + 0xf0]
    r11 = v10078;

    // 0x14295d3f6: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v9721;

    // 0x14295d405: mov r10, qword ptr [r12 + 0x120]
    r10 = v9709;

    // 0x14295d411: mov rsi, qword ptr [r12 + 0x150]
    rsi = v10075;

    // 0x14295d420: mov rbx, qword ptr [r12 + 0x158]
    rbx = v9712;

    // 0x14295d439: mov rcx, r10
    rcx = v10933;

    // 0x14295d43c: sub rcx, r8
    rcx = t91;

    // 0x14295d43f: add rcx, rax
    rcx = t92;

    // 0x14295d44c: add rax, rcx
    rax = t93;

    // 0x14295d45c: mov rsi, rdi
    rsi = v10881;

    // 0x14295d469: sub rsi, rax
    rsi = v11019;

    // 0x14295d47d: add rdi, rax
    rdi = v11027;

    // 0x14295d48c: mov r12, rdx
    r12 = v10961;

    // 0x14295d4a7: mov rsi, rdx
    rsi = v11101;

    // 0x14295d4aa: xor rsi, r8
    rsi = v11103;

    // 0x14295d4b1: mov rcx, rsi
    rcx = v11114;

    // 0x14295d4b8: mov r11, rsi
    r11 = v11114;

    // 0x14295d4cc: mov rax, rdx
    rax = v11101;

    // 0x14295d4cf: xor rax, r13
    rax = v11143;

    // 0x14295d4d6: mov rcx, rax
    rcx = v11154;

    // 0x14295d4dd: mov r10, rax
    r10 = v11154;

    // 0x14295d50f: mov r8, rdx
    r8 = v11101;

    // 0x14295d512: xor r8, rax
    r8 = v11221;

    // 0x14295d519: mov rcx, r8
    rcx = v11232;

    // 0x14295d520: mov r10, r8
    r10 = v11232;

    // 0x14295d569: add rbx, r8
    rbx = t94;

    // 0x14295d573: lea r13, [rdi + rbp]
    r13 = v10454;

    // 0x14295d58d: or rax, rsi
    rax = v11214;

    // 0x14295d59e: xor rdx, rax
    rdx = v11390;

    // 0x14295d5a5: mov rcx, rdx
    rcx = v11399;

    // 0x14295d5ac: mov rsi, rdx
    rsi = v11399;

    // 0x14295d5ff: mov r12, qword ptr [rbp - 0x18]
    r12 = v10648;

    // 0x14295d61b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10534;

    // 0x14295d64c: mov rbx, rcx
    rbx = v11598;

    // 0x14295d67e: mov rsi, r9
    rsi = v10855;

    // 0x14295d688: mov rcx, rsi
    rcx = v11657;

    // 0x14295d68f: mov r10, rsi
    r10 = v11657;

    // 0x14295d6a6: mov rdi, r9
    rdi = v10855;

    // 0x14295d6b0: mov rcx, rdi
    rcx = v11704;

    // 0x14295d6b7: mov r8, rdi
    r8 = v11704;

    // 0x14295d6cc: mov r11, r8
    r11 = v11744;

    // 0x14295d6d9: mov rsi, r9
    rsi = v10855;

    // 0x14295d6e3: mov rcx, rsi
    rcx = v11761;

    // 0x14295d6ea: mov rdi, rsi
    rdi = v11761;

    // 0x14295d715: mov rdi, r9
    rdi = v10855;

    // 0x14295d71f: mov rcx, rdi
    rcx = v11828;

    // 0x14295d726: mov r8, rdi
    r8 = v11828;

    // 0x14295d747: mov rsi, qword ptr [rbp - 8]
    rsi = v10759;

    // 0x14295d785: mov rcx, r9
    rcx = v11958;

    // 0x14295d78c: mov rdi, r9
    rdi = v11958;

    // 0x14295d7b7: mov r14, rax
    r14 = v12019;

    // 0x14295d7c8: mov r13, qword ptr [rbp - 0x20]
    r13 = v10868;

    // 0x14295d7cc: mov rsi, r13
    rsi = v12041;

    // 0x14295d7cf: xor rsi, rax
    rsi = t95;

    // 0x14295d7d2: imul rsi, rax
    rsi = t96;

    // 0x14295d7d6: mov rcx, rsi
    rcx = v12052;

    // 0x14295d7d9: shr rcx, 0x3c
    rcx = t97;

    // 0x14295d7dd: mov r9, rsi
    r9 = v12052;

    // 0x14295d7e0: shr r9, 0x20
    r9 = t98;

    // 0x14295d7e4: shr r9, cl
    r9 = t99;

    // 0x14295d7f1: mov r8, r13
    r8 = v12041;

    // 0x14295d7f4: xor r8, rdi
    r8 = t100;

    // 0x14295d7f7: imul r8, rdi
    r8 = t101;

    // 0x14295d7fb: mov rcx, r8
    rcx = v12092;

    // 0x14295d7fe: shr rcx, 0x3c
    rcx = t102;

    // 0x14295d802: mov r11, r8
    r11 = v12092;

    // 0x14295d805: shr r11, 0x20
    r11 = t103;

    // 0x14295d809: shr r11, cl
    r11 = t104;

    // 0x14295d80c: xor r9, rsi
    r9 = t105;

    // 0x14295d80f: imul r9, rax
    r9 = t106;

    // 0x14295d813: xor r11, r8
    r11 = t107;

    // 0x14295d816: imul r11, rdi
    r11 = t108;

    // 0x14295d81a: xor r11, r9
    r11 = t109;

    // 0x14295d827: xor r10, r11
    r10 = t110;

    // 0x14295d834: mov rsi, r13
    rsi = v12041;

    // 0x14295d837: xor rsi, rax
    rsi = t111;

    // 0x14295d83a: imul rsi, rax
    rsi = t112;

    // 0x14295d83e: mov rcx, rsi
    rcx = v12170;

    // 0x14295d841: shr rcx, 0x3c
    rcx = t113;

    // 0x14295d845: mov rdi, rsi
    rdi = v12170;

    // 0x14295d848: shr rdi, 0x20
    rdi = t114;

    // 0x14295d84c: shr rdi, cl
    rdi = t115;

    // 0x14295d84f: xor rdi, rsi
    rdi = t116;

    // 0x14295d852: imul rdi, rax
    rdi = t117;

    // 0x14295d856: xor rdi, r9
    rdi = t118;

    // 0x14295d863: xor rax, rdi
    rax = t119;

    // 0x14295d870: mov rdi, r13
    rdi = v12041;

    // 0x14295d873: xor rdi, rsi
    rdi = t120;

    // 0x14295d876: imul rdi, rsi
    rdi = t121;

    // 0x14295d87a: mov rcx, rdi
    rcx = v12237;

    // 0x14295d87d: shr rcx, 0x3c
    rcx = t122;

    // 0x14295d881: mov r8, rdi
    r8 = v12237;

    // 0x14295d884: shr r8, 0x20
    r8 = t123;

    // 0x14295d888: shr r8, cl
    r8 = t124;

    // 0x14295d88b: or rax, r10
    rax = t125;

    // 0x14295d88e: xor r8, rdi
    r8 = t126;

    // 0x14295d891: imul r8, rsi
    r8 = t127;

    // 0x14295d895: xor r8, r9
    r8 = t128;

    // 0x14295d8a2: xor rcx, r8
    rcx = t129;

    // 0x14295d8ac: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10517;

    // 0x14295d8c0: sub r10, rbx
    r10 = v12326;

    // 0x14295d8c7: or rcx, rax
    rcx = t130;

    // 0x14295d8cf: sete al
    rax = t131;

    // 0x14295d8d4: mov r11, rax
    r11 = v12351;

    // 0x14295d8e8: mov rsi, r13
    rsi = v12041;

    // 0x14295d8eb: xor rsi, rax
    rsi = t132;

    // 0x14295d8ee: imul rsi, rax
    rsi = t133;

    // 0x14295d8f2: mov rcx, rsi
    rcx = v12382;

    // 0x14295d8f5: shr rcx, 0x3c
    rcx = t134;

    // 0x14295d8f9: mov rdi, rsi
    rdi = v12382;

    // 0x14295d8fc: shr rdi, 0x20
    rdi = t135;

    // 0x14295d900: shr rdi, cl
    rdi = t136;

    // 0x14295d903: xor rdi, rsi
    rdi = t137;

    // 0x14295d906: imul rdi, rax
    rdi = t138;

    // 0x14295d90a: xor rdi, r9
    rdi = t139;

    // 0x14295d914: add r10, rbx
    r10 = v12300;

    // 0x14295d917: mov rax, rdi
    rax = v12422;

    // 0x14295d91a: sub rax, r10
    rax = v12448;

    // 0x14295d927: add r9, rax
    r9 = t140;

    // 0x14295d934: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10961;

    // 0x14295d93b: mov rsi, r8
    rsi = v12470;

    // 0x14295d93e: xor rsi, rax
    rsi = v12468;

    // 0x14295d945: mov rcx, rsi
    rcx = v12481;

    // 0x14295d94c: mov rbx, rsi
    rbx = v12481;

    // 0x14295d95a: add r9, r10
    r9 = v12440;

    // 0x14295d96e: mov rdi, r8
    rdi = v12470;

    // 0x14295d971: xor rdi, rsi
    rdi = v12533;

    // 0x14295d978: mov rcx, rdi
    rcx = v12544;

    // 0x14295d97f: mov rax, rdi
    rax = v12544;

    // 0x14295d99d: mov rdi, r8
    rdi = v12470;

    // 0x14295d9a0: mov r10, r8
    r10 = v12470;

    // 0x14295d9a3: xor rdi, rsi
    rdi = v12591;

    // 0x14295d9aa: mov rcx, rdi
    rcx = v12604;

    // 0x14295d9b1: mov r8, rdi
    r8 = v12604;

    // 0x14295d9df: mov rax, r12
    rax = v11531;

    // 0x14295d9e7: mov r13, r15
    r13 = v10466;

    // 0x14295d9f4: sub r12, r9
    r12 = v12682;

    // 0x14295da17: mov r8, r10
    r8 = v12595;

    // 0x14295da1a: mov r11, r10
    r11 = v12595;

    // 0x14295da1d: xor r8, rdi
    r8 = v12725;

    // 0x14295da24: mov rcx, r8
    rcx = v12738;

    // 0x14295da2b: mov r10, r8
    r10 = v12738;

    // 0x14295da6b: mov rdi, r11
    rdi = v12729;

    // 0x14295da6e: xor rdi, rsi
    rdi = v12819;

    // 0x14295da75: mov rcx, rdi
    rcx = v12830;

    // 0x14295da7c: mov r8, rdi
    r8 = v12830;

    // 0x14295da90: sub r8, r9
    r8 = v12870;

    // 0x14295da93: sub r8, r12
    r8 = v12877;

    // 0x14295dab5: mov r10, rax
    r10 = v12905;

    // 0x14295dabf: mov rcx, r10
    rcx = v12918;

    // 0x14295dac6: mov rsi, r10
    rsi = v12918;

    // 0x14295dacd: shr rsi, cl
    rsi = v12933;

    // 0x14295dada: mov r8, rax
    r8 = v12905;

    // 0x14295dae4: mov rcx, r8
    rcx = v12958;

    // 0x14295daeb: mov r14, r8
    r14 = v12958;

    // 0x14295db1d: mov r14, rax
    r14 = v12905;

    // 0x14295db20: mov rdi, rax
    rdi = v12905;

    // 0x14295db2a: mov rcx, rdi
    rcx = v13038;

    // 0x14295db31: mov r8, rdi
    r8 = v13038;

    // 0x14295db56: mov rdx, qword ptr [rbp - 8]
    rdx = v10759;

    // 0x14295db5c: mov r15, r13
    r15 = v12680;

    // 0x14295db66: add r13, r9
    r13 = v12514;

    // 0x14295db73: sub r10, r13
    r10 = v13121;

    // 0x14295db99: mov r8, r14
    r8 = v13027;

    // 0x14295db9c: mov rax, r14
    rax = v13027;

    // 0x14295dbaa: mov rcx, r8
    rcx = v13188;

    // 0x14295dbb1: mov r14, r8
    r14 = v13188;

    // 0x14295dbe8: mov rcx, rax
    rcx = v13263;

    // 0x14295dbef: mov r14, rax
    r14 = v13263;

    // 0x14295dc09: sub r14, r9
    r14 = v13312;

    // 0x14295dc0c: sub r14, r12
    r14 = v13319;

    // 0x14295dc0f: sub r14, rbx
    r14 = v13327;

    // 0x14295dc12: sub r14, r10
    r14 = v13335;

    // 0x14295dc22: add r13, qword ptr [rbp - 0x38]
    r13 = v10816;

    // 0x14295dc26: add r13, r10
    r13 = v13361;

    // 0x14295dc2d: add r13, rax
    r13 = v13369;

    // 0x14295dc3f: imul esi, dword ptr [rbp - 0xc0]
    rsi = t141;

    // 0x14295dc46: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10907;

    // 0x14295dc4d: add esi, r14d
    rsi = t141;

    // 0x14295dc50: mov ecx, esi
    rcx = t141;

    // 0x14295dc52: shr ecx, 3
    rcx = t142;

    // 0x14295dc55: mov ebx, ecx
    rbx = t142;

    // 0x14295dc57: add cl, 2
    rcx = t143;

    // 0x14295dc5a: mov edi, ecx
    rdi = t144;

    // 0x14295dc5c: shl cl, 3
    rcx = t145;

    // 0x14295dc5f: mov eax, esi
    rax = t141;

    // 0x14295dc61: and al, 7
    rax = t146;

    // 0x14295dc63: or al, cl
    rax = t147;

    // 0x14295dc65: and bl, 7
    rbx = t148;

    // 0x14295dc68: and dil, 7
    rdi = t149;

    // 0x14295dc6c: shr sil, 6
    rsi = t150;

    // 0x14295dc73: adc sil, 0
    rsi = t151;

    // 0x14295dc77: shl sil, 6
    rsi = t152;

    // 0x14295dc7b: and al, 0x3f
    rax = t153;

    // 0x14295dc87: mov r8, r14
    r8 = v13411;

    // 0x14295dc8a: xor r8, rdi
    r8 = v13518;

    // 0x14295dc91: mov rcx, r8
    rcx = v13529;

    // 0x14295dc98: mov r9, r8
    r9 = v13529;

    // 0x14295dca2: or al, sil
    rax = t154;

    // 0x14295dcb6: mov r8, r14
    r8 = v13411;

    // 0x14295dcb9: xor r8, rdi
    r8 = v13576;

    // 0x14295dcc0: mov rcx, r8
    rcx = v13587;

    // 0x14295dcc7: mov rsi, r8
    rsi = v13587;

    // 0x14295dcf2: mov r9, r14
    r9 = v13411;

    // 0x14295dcf5: xor r9, r8
    r9 = v13643;

    // 0x14295dcfc: mov rcx, r9
    rcx = v13654;

    // 0x14295dd03: mov r10, r9
    r10 = v13654;

    // 0x14295dd26: or rcx, rdi
    rcx = v13636;

    // 0x14295dd36: mov r8, r14
    r8 = v13411;

    // 0x14295dd39: xor r8, rdi
    r8 = v13726;

    // 0x14295dd40: mov rcx, r8
    rcx = v13737;

    // 0x14295dd47: mov r9, r8
    r9 = v13737;

    // 0x14295dd55: mov r10, qword ptr [rbp - 0x58]
    r10 = v11627;

    // 0x14295dd59: mov r11, qword ptr [rbp - 0x50]
    r11 = v11890;

    // 0x14295dd80: movzx eax, al
    rax = t155;

    // 0x14295dd83: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10933;

    // 0x14295dd87: sub ecx, eax
    rcx = t156;

    // 0x14295dd89: imul ecx, esi
    rcx = t156;

    // 0x14295dd8c: add ecx, eax
    rcx = t157;

    // 0x14295dd99: mov rax, qword ptr [rbp - 0x88]
    rax = v10727;

    // 0x14295dda0: or rax, rsi
    rax = v13868;

    // 0x14295dda7: or rax, rdx
    rax = v13870;

    // 0x14295ddaa: mov r10, qword ptr [rbp - 0x78]
    r10 = v10829;

    // 0x14295ddae: sub r10, rcx
    r10 = t158;

    // 0x14295ddb1: imul r10, rax
    r10 = v13897;

    // 0x14295ddb5: add r10, rcx
    r10 = t159;

    // 0x14295ddc6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10842;

    // 0x14295ddca: imul rdi, rbx
    rdi = t160;

    // 0x14295ddce: mov r12, qword ptr [rbp - 0x18]
    r12 = v12801;

    // 0x14295ddd2: or rsi, r12
    rsi = v13927;

    // 0x14295dddc: mov rax, qword ptr [rbp - 0x10]
    rax = v10616;

    // 0x14295dde0: or rax, rsi
    rax = v13947;

    // 0x14295dde7: mov rsi, rax
    rsi = v13949;

    // 0x14295ddea: imul rsi, rbx
    rsi = v13921;

    // 0x14295ddf8: mov rax, rsi
    rax = v13969;

    // 0x14295ddfb: imul rax, r9
    rax = t161;

    // 0x14295ddff: add rax, rdi
    rax = t162;

    // 0x14295de06: imul rdi, rbx
    rdi = t163;

    // 0x14295de0a: mov r8, rbx
    r8 = v13921;

    // 0x14295de0d: and r8, 0xffffffffffffff00
    r8 = t164;

    // 0x14295de14: add r8, rdi
    r8 = t165;

    // 0x14295de23: add rdi, r8
    rdi = t166;

    // 0x14295de26: imul rsi, rcx
    rsi = t167;

    // 0x14295de2a: mov r8, rbx
    r8 = v13921;

    // 0x14295de2d: imul r8, r9
    r8 = t168;

    // 0x14295de31: add rdi, rsi
    rdi = t169;

    // 0x14295de34: add r8, rsi
    r8 = t170;

    // 0x14295de37: mov r15, qword ptr [rbp - 0xf8]
    r15 = v13131;

    // 0x14295de42: add rax, rdi
    rax = v13981;

    // 0x14295de45: sub r8, rdi
    r8 = v14055;

    // 0x14295de4c: add r8, rax
    r8 = v14069;

    // 0x14295de60: mov rdx, rax
    rdx = v14101;

    // 0x14295de71: mov r11, qword ptr [rbp - 0x20]
    r11 = v10868;

    // 0x14295de75: mov ecx, r11d
    rcx = t171;

    // 0x14295de78: and ecx, 0x1d4df
    rcx = t172;

    // 0x14295de7e: add ecx, ecx
    rcx = t173;

    // 0x14295de85: lea edi, [r11 + rsi]
    rdi = t174;

    // 0x14295de8e: and edi, ebx
    rdi = t175;

    // 0x14295de90: neg ecx
    rcx = t176;

    // 0x14295de92: add ecx, r11d
    rcx = t177;

    // 0x14295de95: add ecx, 0x3d4df
    rcx = t178;

    // 0x14295de9b: and ecx, ebx
    rcx = t179;

    // 0x14295de9d: lea rbx, [rax + r11]
    rbx = v14113;

    // 0x14295dea5: mov r9, qword ptr [rbp - 0x28]
    r9 = v12019;

    // 0x14295dea9: mov r14, r9
    r14 = v14198;

    // 0x14295deb4: add rdx, r14
    rdx = v14202;

    // 0x14295debb: sub rax, r14
    rax = v14109;

    // 0x14295debe: mov ebx, r11d
    rbx = t180;

    // 0x14295dec1: shr ebx, 0x12
    rbx = t181;

    // 0x14295dec4: shr r11d, 0x11
    r11 = t182;

    // 0x14295deca: adc r11w, 0
    r11 = t183;

    // 0x14295dee7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10345;

    // 0x14295def9: adc bx, 0
    rbx = t184;

    // 0x14295defd: not r11d
    r11 = t185;

    // 0x14295df00: add r11d, ebx
    r11 = t186;

    // 0x14295df03: imul edx, r11d, 0x6cc40000
    rdx = t187;

    // 0x14295df0a: imul ecx, ecx, 0xffffdb31
    rcx = t188;

    // 0x14295df10: add ecx, edx
    rcx = t189;

    // 0x14295df1c: imul rdx, rcx
    rdx = t190;

    // 0x14295df20: add rdx, rax
    rdx = v14378;

    // 0x14295df2d: mov r14, qword ptr [rbp - 0x38]
    r14 = v10816;

    // 0x14295df38: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12308;

    // 0x14295df60: sub r14, rax
    r14 = v14392;

    // 0x14295df94: add rax, r11
    rax = v14513;

    // 0x14295df9b: mov rcx, rax
    rcx = v14523;

    // 0x14295dfa5: or rsi, r9
    rsi = v14198;

    // 0x14295dfa8: mov r10, qword ptr [rbp - 0x100]
    r10 = v12351;

    // 0x14295dfaf: or rsi, r10
    rsi = v14547;

    // 0x14295dfb2: mov rax, qword ptr [rbp - 0xb8]
    rax = v10894;

    // 0x14295dfc7: mov r8, rsi
    r8 = v14558;

    // 0x14295dfce: mov rdi, rax
    rdi = v14556;

    // 0x14295dfd1: imul rdi, rdx
    rdi = t191;

    // 0x14295dfd8: imul rdx, rax
    rdx = t192;

    // 0x14295dfdc: add rdx, qword ptr [rbp - 0x48]
    rdx = t193;

    // 0x14295dfea: imul rbx, rax
    rbx = t194;

    // 0x14295dffc: add rbx, rsi
    rbx = v14597;

    // 0x14295dfff: mov r13, qword ptr [rbp - 0x30]
    r13 = v12692;

    // 0x14295e007: sub rsi, rbx
    rsi = v14603;

    // 0x14295e00a: add rdi, rsi
    rdi = v14572;

    // 0x14295e00d: add rdx, rsi
    rdx = v14587;

    // 0x14295e010: mov r14, r12
    r14 = v13927;

    // 0x14295e017: sub rdx, r14
    rdx = v14637;

    // 0x14295e01a: mov r12, r15
    r12 = v14063;

    // 0x14295e021: mov r9, r15
    r9 = v14063;

    // 0x14295e024: or r9, qword ptr [rbp - 8]
    r9 = v13294;

    // 0x14295e028: mov r15, qword ptr [rbp - 0x10]
    r15 = v13949;

    // 0x14295e02c: or r9, r15
    r9 = v14674;

    // 0x14295e02f: mov rax, qword ptr [rbp - 0x98]
    rax = v10485;

    // 0x14295e036: or rax, r13
    rax = v14683;

    // 0x14295e039: mov rsi, r13
    rsi = v14615;

    // 0x14295e03c: or rax, r12
    rax = v14685;

    // 0x14295e046: imul r15, qword ptr [rbp - 0xd0]
    r15 = v10519;

    // 0x14295e058: mov r13, r15
    r13 = v14712;

    // 0x14295e05b: imul r15, rax
    r15 = t195;

    // 0x14295e063: mov rax, qword ptr [rbp - 0x90]
    rax = v10797;

    // 0x14295e06a: add rax, r15
    rax = t196;

    // 0x14295e078: sub r11, rcx
    r11 = v14509;

    // 0x14295e085: add rax, r11
    rax = v14768;

    // 0x14295e090: mov r15, r10
    r15 = v14547;

    // 0x14295e093: sub r11, rax
    r11 = v14760;

    // 0x14295e0a0: add rax, r11
    rax = v14803;

    // 0x14295e0ab: sub r11, rax
    r11 = v14795;

    // 0x14295e0b8: add rax, r11
    rax = v14836;

    // 0x14295e0bb: mov r10, qword ptr [rbp - 0x18]
    r10 = v12801;

    // 0x14295e0ca: sub r11, rax
    r11 = v14828;

    // 0x14295e0d7: add rax, r11
    rax = v14871;

    // 0x14295e0e5: mov rcx, r12
    rcx = v14659;

    // 0x14295e0e8: or rcx, rsi
    rcx = v14692;

    // 0x14295e0eb: or rcx, r15
    rcx = v14793;

    // 0x14295e0ee: mov r12, qword ptr [rbp - 8]
    r12 = v13294;

    // 0x14295e0f2: or rcx, r12
    rcx = v14912;

    // 0x14295e0f5: or rcx, r10
    rcx = v14846;

    // 0x14295e0f8: mov rax, qword ptr [rbp - 0x78]
    rax = v14185;

    // 0x14295e0fc: sub rax, qword ptr [rbp - 0x70]
    rax = v14928;

    // 0x14295e100: mov r10, qword ptr [rbp - 0x80]
    r10 = v14217;

    // 0x14295e104: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14412;

    // 0x14295e10b: add r10, rsi
    r10 = v14940;

    // 0x14295e10e: sub rax, rsi
    rax = v14930;

    // 0x14295e115: add rax, r10
    rax = v14942;

    // 0x14295e118: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10345;

    // 0x14295e133: imul rax, qword ptr [rbp - 0xb8]
    rax = t197;

    // 0x14295e13b: add r8, rax
    r8 = v14992;

    // 0x14295e13e: add r8, rbx
    r8 = v14996;

    // 0x14295e141: add r8, r14
    r8 = v15004;

    // 0x14295e144: sub rdi, r14
    rdi = v14629;

    // 0x14295e147: add r8, rdx
    r8 = v15012;

    // 0x14295e14a: sub rdi, rdx
    rdi = v15020;

    // 0x14295e14d: mov r10, r12
    r10 = v14912;

    // 0x14295e154: add rdi, r8
    rdi = v15028;

    // 0x14295e157: mov r12, rcx
    r12 = v14970;

    // 0x14295e16b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10961;

    // 0x14295e184: add rcx, qword ptr [rbp - 0xa0]
    rcx = v10907;

    // 0x14295e18f: add r9, rax
    r9 = v15075;

    // 0x14295e19a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11310;

    // 0x14295e1a1: add rcx, qword ptr [rbp - 0xc0]
    rcx = t198;

    // 0x14295e1a8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14694;

    // 0x14295e1af: or rsi, r15
    rsi = v15126;

    // 0x14295e1b2: or rsi, r10
    rsi = v15128;

    // 0x14295e1b5: or rsi, qword ptr [rbp - 0x88]
    rsi = v15135;

    // 0x14295e1cd: imul rcx, rsi
    rcx = v15118;

    // 0x14295e1d1: add rcx, rax
    rcx = t199;

    // 0x14295e1e6: imul rcx, rsi
    rcx = v15182;

    // 0x14295e1f7: imul rdx, qword ptr [rbp - 0x128]
    rdx = v10946;

    // 0x14295e207: imul rsi, qword ptr [rbp - 0x120]
    rsi = v11329;

    // 0x14295e20f: add rsi, rax
    rsi = t200;

    // 0x14295e227: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10519;

    // 0x14295e22e: imul rax, rcx
    rax = t201;

    // 0x14295e23c: imul r13, rdx
    r13 = t202;

    // 0x14295e240: add r13, rax
    r13 = t203;

    // 0x14295e243: imul rcx, rdx
    rcx = t204;

    // 0x14295e247: add rcx, qword ptr [rbp - 0x10]
    rcx = t205;

    // 0x14295e24b: mov rax, qword ptr [rbp - 0x90]
    rax = v14745;

    // 0x14295e252: add r13, rax
    r13 = v15257;

    // 0x14295e255: sub rcx, rax
    rcx = v15269;

    // 0x14295e25c: add rcx, r13
    rcx = v15279;

    // 0x14295e267: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10881;

    // 0x14295e26e: mov rax, qword ptr [rbp - 0x108]
    rax = v12422;

    // 0x14295e275: add rax, rdx
    rax = t206;

    // 0x14295e278: mov r8, qword ptr [rbp - 0x38]
    r8 = v14463;

    // 0x14295e27c: add rax, r8
    rax = t207;

    // 0x14295e27f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v14492;

    // 0x14295e283: sub rax, rsi
    rax = v15332;

    // 0x14295e286: mov rcx, rax
    rcx = v15342;

    // 0x14295e293: add rax, rcx
    rax = t208;

    // 0x14295e29a: sub r8, rsi
    r8 = v15330;

    // 0x14295e29d: sub r8, rax
    r8 = v15366;

    // 0x14295e2b2: add rsi, qword ptr [rbp - 0x58]
    rsi = v14427;

    // 0x14295e2b6: add rsi, rax
    rsi = v15362;

    // 0x14295e2c3: add rax, rsi
    rax = v15412;

    // 0x14295e2c6: add rax, rcx
    rax = v15414;

    // 0x14295e2d1: mov rax, qword ptr [rbp - 0x60]
    rax = v14444;

    // 0x14295e2ec: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v14881;

    // 0x14295e2f3: sub r11, rsi
    r11 = v14863;

    // 0x14295e300: add rax, r11
    rax = v15470;

    // 0x14295e307: add rcx, rdx
    rcx = v15318;

    // 0x14295e30a: add rcx, qword ptr [rbp - 0xe8]
    rcx = v15484;

    // 0x14295e311: add rcx, qword ptr [rbp - 0x68]
    rcx = v15492;

    // 0x14295e315: add rcx, qword ptr [rbp - 0x48]
    rcx = v15500;

    // 0x14295e319: add rcx, qword ptr [rbp - 0xe0]
    rcx = v15508;

    // 0x14295e320: add rcx, rsi
    rcx = v15516;

    // 0x14295e323: add rcx, rax
    rcx = v15524;

    // 0x14295e33e: pop rbp
    rbp = v9709;

    // 0x142b75c2a: mov rbp, rsp
    rbp = v15571;

    // 0x142b75c34: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v9987;

    // 0x142b75c40: mov r11, qword ptr [r12 + 0xc0]
    r11 = v10062;

    // 0x142b75c48: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v15441;

    // 0x142b75cc2: imul rdi, rax
    rdi = v15650;

    // 0x142b75cd3: mov r8, rax
    r8 = v15760;

    // 0x142b75cfc: mov r10, r14
    r10 = v15783;

    // 0x142b75d1f: mov rsi, rdx
    rsi = v15867;

    // 0x142b75d6c: mov rcx, qword ptr [r12]
    rcx = v14289;

    // 0x142b75d77: mov rcx, qword ptr [r12 + 8]
    rcx = v13909;

    // 0x142b75d80: mov rcx, qword ptr [r12 + 0x30]
    rcx = v14089;

    // 0x142b75d89: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9724;

    // 0x142b75d95: mov rcx, qword ptr [r12 + 0x88]
    rcx = v14962;

    // 0x142b75da1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v15050;

    // 0x142b75db0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v15097;

    // 0x142b75dbf: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v15163;

    // 0x142b75dce: mov rcx, qword ptr [r12 + 0x100]
    rcx = v9727;

    // 0x142b75dda: mov rcx, qword ptr [r12 + 0x108]
    rcx = v9500;

    // 0x142b75de6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9709;

    // 0x142b75df2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v15217;

    // 0x142b75e01: mov rcx, qword ptr [r12 + 0x170]
    rcx = v15299;

    // 0x142b75e10: mov rcx, qword ptr [r12 + 0x198]
    rcx = v15422;

    // 0x142b75e1f: mov rsi, qword ptr [rdi + r8]
    rsi = v14217;

    // 0x142b75e48: mov r12, rsi
    r12 = v16147;

    // 0x142b75e4f: mov rcx, rax
    rcx = v16159;

    // 0x142b75ea2: mov rcx, r11
    rcx = v16265;

    // 0x142b75ebf: mov rsi, rcx
    rsi = v16374;

    // 0x142b75ec2: mov rdx, rcx
    rdx = v16374;

    // 0x142b75ecc: mov rcx, rsi
    rcx = v16394;

    // 0x142b75ed3: mov r11, rsi
    r11 = v16394;

    // 0x142b75ee7: mov rbx, rdx
    rbx = v16385;

    // 0x142b75ef1: mov rcx, rbx
    rcx = v16434;

    // 0x142b75ef8: mov r12, rbx
    r12 = v16434;

    // 0x142b75f20: mov rbx, rax
    rbx = v16494;

    // 0x142b75f3b: mov rsi, rdx
    rsi = v16385;

    // 0x142b75f45: mov rcx, rsi
    rcx = v16536;

    // 0x142b75f4c: mov rdi, rsi
    rdi = v16536;

    // 0x142b75f86: mov rdi, rdx
    rdi = v16385;

    // 0x142b75f90: mov rcx, rdi
    rcx = v16630;

    // 0x142b75f97: mov rbx, rdi
    rbx = v16630;

    // 0x142b75fd4: mov rax, rdi
    rax = v16712;

    // 0x142b75fda: lea rcx, [r8 + r15]
    rcx = v15939;

    // 0x142b75fde: sub rax, r8
    rax = v16716;

    // 0x142b75fe1: imul rax, qword ptr [rbp - 0x38]
    rax = v16726;

    // 0x142b75fe6: mov rax, qword ptr [rax + rcx]
    rax = v14217;

    // 0x142b75ffe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16069;

    // 0x142b76002: sub rcx, rdi
    rcx = t209;

    // 0x142b76005: add rcx, rax
    rcx = t210;

    // 0x142b76012: add rsi, rcx
    rsi = t211;

    // 0x142b76022: mov r9, qword ptr [rbp - 8]
    r9 = v16095;

    // 0x142b76026: sub r9, rdi
    r9 = t212;

    // 0x142b76029: add rcx, r9
    rcx = t213;

    // 0x142b76036: add rdx, rcx
    rdx = t214;

    // 0x142b76039: mov rax, qword ptr [rbp - 0x20]
    rax = v15675;

    // 0x142b7603d: imul rsi, rax
    rsi = v16780;

    // 0x142b76065: imul rdx, rax
    rdx = v16817;

    // 0x142b76070: mov rdx, rax
    rdx = v16825;

    // 0x142b760db: add rcx, r9
    rcx = t215;

    // 0x142b760e8: add rax, rcx
    rax = t216;

    // 0x142b760eb: imul rax, rdx
    rax = v17064;

    // 0x142b760ef: mov r8, rdx
    r8 = v16889;

    // 0x142b7610c: mov rax, qword ptr [rbp - 0xa0]
    rax = v15783;

    // 0x142b76165: add rdi, rax
    rdi = v17224;

    // 0x142b76175: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15593;

    // 0x142b7617f: mov r14, qword ptr [rbp - 0x10]
    r14 = v15705;

    // 0x142b76183: imul rdi, r14
    rdi = v17236;

    // 0x142b7619e: mov rdx, rax
    rdx = v17298;

    // 0x142b761dc: mov r10, r8
    r10 = v17076;

    // 0x142b761df: imul rsi, r8
    rsi = v17336;

    // 0x142b761f7: mov r15, qword ptr [rbp - 0x18]
    r15 = v16082;

    // 0x142b761fb: mov r8, r15
    r8 = v17389;

    // 0x142b761fe: xor r8, rax
    r8 = v17387;

    // 0x142b76205: mov rcx, r8
    rcx = v17400;

    // 0x142b7620c: mov rsi, r8
    rsi = v17400;

    // 0x142b76213: shr rsi, cl
    rsi = v17415;

    // 0x142b76220: mov rbx, r15
    rbx = v17389;

    // 0x142b76223: xor rbx, r9
    rbx = v17429;

    // 0x142b7622a: mov rcx, rbx
    rcx = v17440;

    // 0x142b76231: mov rdi, rbx
    rdi = v17440;

    // 0x142b76263: mov r8, r15
    r8 = v17389;

    // 0x142b76266: xor r8, rsi
    r8 = v17508;

    // 0x142b7626d: mov rcx, r8
    rcx = v17519;

    // 0x142b76274: mov r9, r8
    r9 = v17519;

    // 0x142b7629f: mov r9, r15
    r9 = v17389;

    // 0x142b762a2: xor r9, r8
    r9 = v17575;

    // 0x142b762a9: mov rcx, r9
    rcx = v17586;

    // 0x142b762b0: mov rbx, r9
    rbx = v17586;

    // 0x142b762d1: imul rdx, r10
    rdx = v17306;

    // 0x142b762ee: mov rdx, r15
    rdx = v17389;

    // 0x142b762f1: xor rdx, rsi
    rdx = v17673;

    // 0x142b762f8: mov rcx, rdx
    rcx = v17684;

    // 0x142b762ff: mov r8, rdx
    r8 = v17684;

    // 0x142b76332: mov r15, qword ptr [rbp - 0x70]
    r15 = v16069;

    // 0x142b76336: mov r9, r15
    r9 = v17759;

    // 0x142b76339: xor r9, r8
    r9 = t217;

    // 0x142b7633c: imul r9, r8
    r9 = t218;

    // 0x142b76340: mov rcx, r9
    rcx = v17770;

    // 0x142b76343: shr rcx, 0x3c
    rcx = t219;

    // 0x142b76347: mov rdi, r9
    rdi = v17770;

    // 0x142b7634a: shr rdi, 0x20
    rdi = t220;

    // 0x142b7634e: shr rdi, cl
    rdi = t221;

    // 0x142b76355: xor rdi, r9
    rdi = t222;

    // 0x142b76358: imul rdi, r8
    rdi = t223;

    // 0x142b76366: mov r8, r15
    r8 = v17759;

    // 0x142b76369: xor r8, rax
    r8 = t224;

    // 0x142b7636c: imul r8, rax
    r8 = t225;

    // 0x142b76370: mov rcx, r8
    rcx = v17825;

    // 0x142b76373: shr rcx, 0x3c
    rcx = t226;

    // 0x142b76377: mov r9, r8
    r9 = v17825;

    // 0x142b7637a: shr r9, 0x20
    r9 = t227;

    // 0x142b7637e: shr r9, cl
    r9 = t228;

    // 0x142b76381: xor r9, r8
    r9 = t229;

    // 0x142b76384: imul r9, rax
    r9 = t230;

    // 0x142b76388: xor r9, rdi
    r9 = t231;

    // 0x142b76395: xor rax, r9
    rax = t232;

    // 0x142b76398: mov rbx, rax
    rbx = v17874;

    // 0x142b763ac: mov r8, r15
    r8 = v17759;

    // 0x142b763af: mov rdx, r15
    rdx = v17759;

    // 0x142b763b2: xor r8, rax
    r8 = t233;

    // 0x142b763b5: imul r8, rax
    r8 = t234;

    // 0x142b763b9: mov rcx, r8
    rcx = v17907;

    // 0x142b763bc: shr rcx, 0x3c
    rcx = t235;

    // 0x142b763c0: mov r9, r8
    r9 = v17907;

    // 0x142b763c3: shr r9, 0x20
    r9 = t236;

    // 0x142b763c7: shr r9, cl
    r9 = t237;

    // 0x142b763ca: xor r9, r8
    r9 = t238;

    // 0x142b763cd: imul r9, rax
    r9 = t239;

    // 0x142b763d1: xor r9, rdi
    r9 = t240;

    // 0x142b763de: xor rcx, r9
    rcx = t241;

    // 0x142b763f8: sub r10, rsi
    r10 = v17983;

    // 0x142b76405: imul r10, rax
    r10 = v17993;

    // 0x142b76409: mov r15, rax
    r15 = v18001;

    // 0x142b7640c: mov rax, rbx
    rax = v17881;

    // 0x142b7640f: or rax, rcx
    rax = t242;

    // 0x142b76412: sete bl
    rbx = t243;

    // 0x142b7641f: mov r8, rdx
    r8 = v17898;

    // 0x142b76422: xor r8, rax
    r8 = t244;

    // 0x142b76425: imul r8, rax
    r8 = t245;

    // 0x142b76429: mov rcx, r8
    rcx = v18031;

    // 0x142b7642c: shr rcx, 0x3c
    rcx = t246;

    // 0x142b76430: mov r9, r8
    r9 = v18031;

    // 0x142b76433: shr r9, 0x20
    r9 = t247;

    // 0x142b76437: shr r9, cl
    r9 = t248;

    // 0x142b7643a: xor r9, r8
    r9 = t249;

    // 0x142b7643d: imul r9, rax
    r9 = t250;

    // 0x142b76441: and bl, r14b
    rbx = t251;

    // 0x142b76444: xor r9, rdi
    r9 = t252;

    // 0x142b76451: xor rax, r9
    rax = t253;

    // 0x142b7645a: sete r8b
    r8 = t254;

    // 0x142b7645e: movzx ecx, bl
    rcx = t255;

    // 0x142b76461: and r8d, ecx
    r8 = t256;

    // 0x142b76464: mov rbx, r8
    rbx = v18103;

    // 0x142b76475: mov r9, rdx
    r9 = v17898;

    // 0x142b76478: xor r9, r8
    r9 = t257;

    // 0x142b7647b: imul r9, r8
    r9 = t258;

    // 0x142b7647f: mov rcx, r9
    rcx = v18134;

    // 0x142b76482: shr rcx, 0x3c
    rcx = t259;

    // 0x142b76486: mov rdx, r9
    rdx = v18134;

    // 0x142b76489: shr rdx, 0x20
    rdx = t260;

    // 0x142b7648d: shr rdx, cl
    rdx = t261;

    // 0x142b76490: xor rdx, r9
    rdx = t262;

    // 0x142b76493: imul rdx, r8
    rdx = t263;

    // 0x142b76497: xor rdx, rdi
    rdx = t264;

    // 0x142b764a1: add r10, rsi
    r10 = v18003;

    // 0x142b764a4: mov rcx, rdx
    rcx = v18174;

    // 0x142b764a7: sub rcx, r10
    rcx = t265;

    // 0x142b764b4: add rsi, rcx
    rsi = t266;

    // 0x142b764c1: mov r8, qword ptr [rbp - 0x98]
    r8 = v16385;

    // 0x142b764cf: mov rcx, r8
    rcx = v18231;

    // 0x142b764d6: mov rdx, r8
    rdx = v18231;

    // 0x142b764e0: imul rsi, rbx
    rsi = t267;

    // 0x142b764e4: add rsi, r10
    rsi = t268;

    // 0x142b764f8: mov rcx, rdx
    rcx = v18283;

    // 0x142b764fb: sub rcx, rsi
    rcx = t269;

    // 0x142b76508: add rdx, rcx
    rdx = t270;

    // 0x142b76520: mov r11, qword ptr [rbp - 0xc0]
    r11 = v16108;

    // 0x142b76527: mov r9, r11
    r9 = v18345;

    // 0x142b7652a: xor r9, r8
    r9 = t271;

    // 0x142b7652d: imul r9, r8
    r9 = t272;

    // 0x142b76531: mov rcx, r9
    rcx = v18356;

    // 0x142b76534: shr rcx, 0x3c
    rcx = t273;

    // 0x142b76538: mov rbx, r9
    rbx = v18356;

    // 0x142b7653b: shr rbx, 0x20
    rbx = t274;

    // 0x142b7653f: shr rbx, cl
    rbx = t275;

    // 0x142b7654c: sub rdi, rsi
    rdi = t276;

    // 0x142b7654f: sub rdi, rdx
    rdi = v18387;

    // 0x142b76552: xor rbx, r9
    rbx = t277;

    // 0x142b76555: imul rbx, r8
    rbx = t278;

    // 0x142b76563: mov r9, r11
    r9 = v18345;

    // 0x142b76566: xor r9, r8
    r9 = t279;

    // 0x142b76569: imul r9, r8
    r9 = t280;

    // 0x142b7656d: mov rcx, r9
    rcx = v18425;

    // 0x142b76570: shr rcx, 0x3c
    rcx = t281;

    // 0x142b76574: mov r10, r9
    r10 = v18425;

    // 0x142b76577: shr r10, 0x20
    r10 = t282;

    // 0x142b7657b: shr r10, cl
    r10 = t283;

    // 0x142b7657e: xor r10, r9
    r10 = t284;

    // 0x142b76581: imul r10, r8
    r10 = t285;

    // 0x142b76585: xor rbx, r10
    rbx = t286;

    // 0x142b76592: mov r9, r11
    r9 = v18345;

    // 0x142b76595: xor r9, r8
    r9 = t287;

    // 0x142b76598: imul r9, r8
    r9 = t288;

    // 0x142b7659c: mov rcx, r9
    rcx = v18483;

    // 0x142b7659f: shr rcx, 0x3c
    rcx = t289;

    // 0x142b765a3: mov r14, r9
    r14 = v18483;

    // 0x142b765a6: shr r14, 0x20
    r14 = t290;

    // 0x142b765aa: shr r14, cl
    r14 = t291;

    // 0x142b765b7: xor rcx, rbx
    rcx = t292;

    // 0x142b765ba: xor r14, r9
    r14 = t293;

    // 0x142b765bd: imul r14, r8
    r14 = t294;

    // 0x142b765c1: xor r14, r10
    r14 = t295;

    // 0x142b765ce: xor r8, r14
    r8 = t296;

    // 0x142b765d1: mov r12, qword ptr [rbp - 0x20]
    r12 = v15675;

    // 0x142b765e3: imul rdi, r9
    rdi = v18395;

    // 0x142b765e7: or r8, rcx
    r8 = t297;

    // 0x142b765ea: sete bl
    rbx = t298;

    // 0x142b765f7: mov r9, r11
    r9 = v18345;

    // 0x142b765fa: xor r9, r8
    r9 = t299;

    // 0x142b765fd: imul r9, r8
    r9 = t300;

    // 0x142b76601: mov rcx, r9
    rcx = v18596;

    // 0x142b76604: shr rcx, 0x3c
    rcx = t301;

    // 0x142b76608: mov r14, r9
    r14 = v18596;

    // 0x142b7660b: shr r14, 0x20
    r14 = t302;

    // 0x142b7660f: shr r14, cl
    r14 = t303;

    // 0x142b76612: and bl, r12b
    rbx = t304;

    // 0x142b76615: xor r14, r9
    r14 = t305;

    // 0x142b76618: imul r14, r8
    r14 = t306;

    // 0x142b7661c: xor r14, r10
    r14 = t307;

    // 0x142b7662f: sete r8b
    r8 = t308;

    // 0x142b76633: mov r14, r8
    r14 = v18667;

    // 0x142b76640: xor r11, r8
    r11 = t309;

    // 0x142b76643: imul r11, r8
    r11 = t310;

    // 0x142b76647: mov rcx, r11
    rcx = v18680;

    // 0x142b7664a: shr rcx, 0x3c
    rcx = t311;

    // 0x142b7664e: mov r9, r11
    r9 = v18680;

    // 0x142b76651: shr r9, 0x20
    r9 = t312;

    // 0x142b76655: shr r9, cl
    r9 = t313;

    // 0x142b76658: movzx ecx, bl
    rcx = t314;

    // 0x142b7665b: and r14d, ecx
    r14 = t315;

    // 0x142b7665e: xor r9, r11
    r9 = t316;

    // 0x142b76661: imul r9, r8
    r9 = t317;

    // 0x142b76665: xor r9, r10
    r9 = t318;

    // 0x142b76668: sub r9, rsi
    r9 = t319;

    // 0x142b7666b: sub r9, rdx
    r9 = v18739;

    // 0x142b7666e: sub r9, rdi
    r9 = t320;

    // 0x142b7667b: add r8, r9
    r8 = t321;

    // 0x142b7667e: add rsi, qword ptr [rbp - 0xa8]
    rsi = t322;

    // 0x142b76685: add rsi, rdx
    rsi = v18773;

    // 0x142b76688: add rsi, rdi
    rsi = t323;

    // 0x142b76695: add rcx, rsi
    rcx = t324;

    // 0x142b76698: mov rdi, rcx
    rdi = v18799;

    // 0x142b766b8: mov r10, r13
    r10 = v15608;

    // 0x142b766c1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15760;

    // 0x142b766cf: imul r8, r14
    r8 = t325;

    // 0x142b766d3: add rdi, r8
    rdi = t326;

    // 0x142b766ec: mov r8, qword ptr [rbp - 0x50]
    r8 = v15978;

    // 0x142b766f0: sub rsi, r8
    rsi = t327;

    // 0x142b766f3: imul rsi, r15
    rsi = v18907;

    // 0x142b766f7: imul rcx, r8
    rcx = t328;

    // 0x142b766fb: add r8, rsi
    r8 = t329;

    // 0x142b766fe: sub rdi, r8
    rdi = t330;

    // 0x142b76701: mov r12, qword ptr [rbp - 0x18]
    r12 = v18103;

    // 0x142b76705: imul rdi, r12
    rdi = t331;

    // 0x142b76709: add rsi, rdi
    rsi = t332;

    // 0x142b7670c: sub rcx, rsi
    rcx = t333;

    // 0x142b7671c: mov r9, qword ptr [rbp - 8]
    r9 = v16095;

    // 0x142b76720: sub r9, r8
    r9 = t334;

    // 0x142b76723: add r9, rsi
    r9 = t335;

    // 0x142b76726: lea rsi, [r8 + rdi]
    rsi = t336;

    // 0x142b7672a: sub r9, rdi
    r9 = t337;

    // 0x142b7672d: mov r8, qword ptr [rbp - 0x10]
    r8 = v18321;

    // 0x142b76735: add rsi, rcx
    rsi = v18988;

    // 0x142b76738: sub r9, rcx
    r9 = v18990;

    // 0x142b76745: add rcx, r9
    rcx = t338;

    // 0x142b76748: or r14, qword ptr [rbp - 0x30]
    r14 = t339;

    // 0x142b7674c: imul rcx, r14
    rcx = t340;

    // 0x142b76750: add rcx, rsi
    rcx = t341;

    // 0x142b76769: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15991;

    // 0x142b7676d: sub rdx, rdi
    rdx = t342;

    // 0x142b76770: imul rdx, r15
    rdx = v19070;

    // 0x142b76778: imul rcx, rdi
    rcx = t343;

    // 0x142b7677c: add rdi, rdx
    rdi = t344;

    // 0x142b7677f: sub rsi, rdi
    rsi = t345;

    // 0x142b76782: imul rsi, r12
    rsi = t346;

    // 0x142b76786: add rdx, rsi
    rdx = t347;

    // 0x142b76789: sub rcx, rdx
    rcx = t348;

    // 0x142b76799: sub rdx, rdi
    rdx = t349;

    // 0x142b7679c: add rdi, rsi
    rdi = t350;

    // 0x142b7679f: sub rdx, rsi
    rdx = t351;

    // 0x142b767a6: add rdi, rcx
    rdi = v19150;

    // 0x142b767a9: sub rdx, rcx
    rdx = v19158;

    // 0x142b767b6: add rcx, rdx
    rcx = t352;

    // 0x142b767b9: imul rcx, r14
    rcx = t353;

    // 0x142b767bd: add rcx, rdi
    rcx = t354;

    // 0x142b767c4: or rax, qword ptr [rbp - 0xb0]
    rax = t355;

    // 0x142b767d0: mov dl, byte ptr [rbp - 0x68]
    rdx = t356;

    // 0x142b767d5: or rax, qword ptr [rbp - 0xb8]
    rax = t357;

    // 0x142b767dc: setne al
    rax = t358;

    // 0x142b767df: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v16679;

    // 0x142b767ed: or al, dl
    rax = t358;

    // 0x142b767ef: and al, cl
    rax = t359;

    // 0x142b767fc: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v16874;

    // 0x142b7680a: setne cl
    rcx = t360;

    // 0x142b7680d: or cl, dl
    rcx = t360;

    // 0x142b76812: movzx eax, al
    rax = t361;

    // 0x142b76815: and eax, ecx
    rax = t362;

    // 0x142b76817: or rax, r14
    rax = t363;

    // 0x142b76824: imul rcx, rax
    rcx = t364;

    // 0x142b76832: add rdx, rcx
    rdx = t365;

    // 0x142b76835: imul rdx, qword ptr [rbp - 0x118]
    rdx = t366;

    // 0x142b7684b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16017;

    // 0x142b7685b: add rdx, rcx
    rdx = v19351;

    // 0x142b76871: imul rcx, rax
    rcx = t367;

    // 0x142b76875: add rcx, qword ptr [rbp - 0xa0]
    rcx = t368;

    // 0x142b7688a: mov rax, qword ptr [rbp - 0x120]
    rax = v16030;

    // 0x142b76891: imul r13, rax
    r13 = t369;

    // 0x142b76895: imul r13, r14
    r13 = t370;

    // 0x142b76899: add r13, rax
    r13 = t371;

    // 0x142b768a9: mov rdx, qword ptr [rbp - 0x128]
    rdx = v16043;

    // 0x142b768b0: sub rcx, rdx
    rcx = v19442;

    // 0x142b768c0: imul rax, r15
    rax = v19461;

    // 0x142b768c4: add rax, rdx
    rax = v19469;

    // 0x142b768de: mov r9, qword ptr [rbp - 0x98]
    r9 = v16385;

    // 0x142b768e5: mov r8, r9
    r8 = v19493;

    // 0x142b768ef: mov rcx, r8
    rcx = v19504;

    // 0x142b768f6: mov rsi, r8
    rsi = v19504;

    // 0x142b768fd: shr rsi, cl
    rsi = v19519;

    // 0x142b76900: imul r14, r12
    r14 = t372;

    // 0x142b76904: add r14, rax
    r14 = t373;

    // 0x142b76918: mov r8, r9
    r8 = v19493;

    // 0x142b76922: mov rcx, r8
    rcx = v19567;

    // 0x142b76929: mov rdi, r8
    rdi = v19567;

    // 0x142b76957: mov rdx, qword ptr [rbp - 0x78]
    rdx = v15606;

    // 0x142b7696b: mov r9, rdx
    r9 = v19633;

    // 0x142b7697d: mov rdi, rcx
    rdi = v19625;

    // 0x142b7698d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v17072;

    // 0x142b769fd: sub rcx, r14
    rcx = t374;

    // 0x142b76a00: mov r12, qword ptr [rbp - 0x10]
    r12 = v18321;

    // 0x142b76a2b: mov r8, qword ptr [rbp - 0x108]
    r8 = v17273;

    // 0x142b76a3c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v17368;

    // 0x142b76a43: mov r11, qword ptr [rbp - 0xc8]
    r11 = v17642;

    // 0x142b76a59: mov r9, r10
    r9 = v18830;

    // 0x142b76a64: mov r10, r9
    r10 = v19980;

    // 0x142b76a91: sub rdi, r14
    rdi = t375;

    // 0x142b76a94: add rdi, rax
    rdi = v20062;

    // 0x142b76a97: sub rdi, rcx
    rdi = v20070;

    // 0x142b76a9a: mov rsi, qword ptr [rbp - 8]
    rsi = v19030;

    // 0x142b76a9e: imul rdi, rsi
    rdi = t376;

    // 0x142b76aa2: add rdi, r14
    rdi = t377;

    // 0x142b76aa5: add rdi, rcx
    rdi = v20092;

    // 0x142b76aa8: mov rax, qword ptr [rbp - 0x138]
    rax = v16134;

    // 0x142b76aaf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16069;

    // 0x142b76ab3: sub rcx, rax
    rcx = t378;

    // 0x142b76ab6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18007;

    // 0x142b76aba: or rdx, qword ptr [rbp - 0x18]
    rdx = t379;

    // 0x142b76abe: or rdx, rsi
    rdx = t380;

    // 0x142b76ac1: or rdx, r12
    rdx = v20129;

    // 0x142b76ac4: imul rdx, rcx
    rdx = t381;

    // 0x142b76ac8: add rdx, rax
    rdx = t382;

    // 0x142b76acb: mov r14, qword ptr [rbp - 0x130]
    r14 = v16738;

    // 0x142b76af8: mov rax, r14
    rax = v20155;

    // 0x142b76aff: mov r9, r14
    r9 = v20155;

    // 0x142b76b43: mov r8, r14
    r8 = v20155;

    // 0x142b76b87: mov r12, qword ptr [rbp - 0x140]
    r12 = v15058;

    // 0x142b76b8e: mov r11, qword ptr [rbp - 0x48]
    r11 = v18878;

    // 0x142b76b96: mov rbx, qword ptr [rbp - 0x50]
    rbx = v19041;

    // 0x142b76b9f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v19200;

    // 0x142b76ba8: mov rbx, qword ptr [rbp - 0x68]
    rbx = v19334;

    // 0x142b76bb1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v19372;

    // 0x142b76bbd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v19401;

    // 0x142b76c1c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v16121;

    // 0x142b76c23: sub rsi, rdx
    rsi = t383;

    // 0x142b76c26: mov r8, qword ptr [rbp - 0x28]
    r8 = v18007;

    // 0x142b76c2a: imul rsi, r8
    rsi = v20638;

    // 0x142b76c2e: imul rax, rdx
    rax = t384;

    // 0x142b76c32: add rdx, rsi
    rdx = t385;

    // 0x142b76c35: sub rcx, rdx
    rcx = t386;

    // 0x142b76c38: mov r9, qword ptr [rbp - 0x18]
    r9 = v18103;

    // 0x142b76c3c: imul rcx, r9
    rcx = t387;

    // 0x142b76c40: add rsi, rcx
    rsi = t388;

    // 0x142b76c43: sub rax, rsi
    rax = t389;

    // 0x142b76c46: mov rsi, qword ptr [rbp - 0x150]
    rsi = v16056;

    // 0x142b76c4d: sub rsi, rdx
    rsi = t390;

    // 0x142b76c50: add rdx, rcx
    rdx = t391;

    // 0x142b76c53: sub rsi, rcx
    rsi = t392;

    // 0x142b76c56: mov rdi, qword ptr [rbp - 0x10]
    rdi = v18321;

    // 0x142b76c5e: add rdx, rax
    rdx = v20704;

    // 0x142b76c61: sub rsi, rax
    rsi = v20712;

    // 0x142b76c64: imul rsi, qword ptr [rbp - 8]
    rsi = t393;

    // 0x142b76c69: add rsi, rdx
    rsi = t394;

    // 0x142b76c74: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v18174;

    // 0x142b76c7b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18283;

    // 0x142b76c82: sub rdx, rcx
    rdx = t395;

    // 0x142b76c8f: add rax, rdx
    rax = t396;

    // 0x142b76c92: add rcx, qword ptr [rbp - 0xa8]
    rcx = t397;

    // 0x142b76c99: mov rdx, rcx
    rdx = v20787;

    // 0x142b76ca6: add rcx, rdx
    rcx = t398;

    // 0x142b76ca9: mov rsi, rdi
    rsi = v20720;

    // 0x142b76cb0: add rcx, rax
    rcx = v20799;

    // 0x142b76cc5: mov rdx, r8
    rdx = v20646;

    // 0x142b76cc8: imul rax, r8
    rax = v20832;

    // 0x142b76cd6: imul rdx, rcx
    rdx = v20840;

    // 0x142b76cda: or rsi, r9
    rsi = v20672;

    // 0x142b76cea: imul rsi, rcx
    rsi = t399;

    // 0x142b76cee: sub rdx, rsi
    rdx = t400;

    // 0x142b76cf1: mov rdi, rsi
    rdi = v20863;

    // 0x142b76cfe: add rcx, rdx
    rcx = t401;

    // 0x142b76d01: imul rcx, qword ptr [rbp - 0x30]
    rcx = v20879;

    // 0x142b76d06: sub rdx, rcx
    rdx = t402;

    // 0x142b76d09: mov rsi, rdx
    rsi = v20891;

    // 0x142b76d16: add rdx, rsi
    rdx = t403;

    // 0x142b76d19: imul rdx, qword ptr [rbp - 0x20]
    rdx = t404;

    // 0x142b76d22: add rax, rdi
    rax = t405;

    // 0x142b76d25: add rax, rcx
    rax = t406;

    // 0x142b76d28: add rax, r11
    rax = t407;

    // 0x142b76d35: add rcx, rdx
    rcx = t408;

    // 0x142b76d38: add rcx, rax
    rcx = t409;

    // 0x142b76d42: pop rbp
    rbp = v15566;

    // 0x1403d059b: mov rsp, r12
    rsp = v20451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20466;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20479;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9718;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v20492;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20505;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19432;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20100;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15163;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20147;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9500;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9709;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9506;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15198;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15217;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20746;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d05ab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14027bf40: mov rax, rcx
    rax = v20991;

    // 0x14027bfc0: lea r11, [rdx + r8]
    r11 = t410;

    // 0x14027bfc4: sub rdx, rcx
    rdx = t411;

    // 0x14027c140: add rcx, r8
    rcx = t412;

    // 0x14027c148: sub rcx, 0x10
    rcx = t413;

    // 0x14027c14c: sub r8, 0x10
    r8 = t414;

    // 0x14027c155: mov r11, rcx
    r11 = v21128;

    // 0x14027c158: and rcx, 0xfffffffffffffff0
    rcx = t415;

    // 0x14027c167: mov r8, rcx
    r8 = v21154;

    // 0x14027c16a: sub r8, rax
    r8 = t416;

    // 0x14027c16d: mov r9, r8
    r9 = v21186;

    // 0x14027c170: shr r9, 6
    r9 = t417;

    // 0x14027c176: and r8, 0x3f
    r8 = t418;

    // 0x14027c197: sub rcx, 0x40
    rcx = t419;

    // 0x14027c19b: dec r9
    r9 = t420;

    // 0x14027c197: sub rcx, 0x40
    rcx = t421;

    // 0x14027c19b: dec r9
    r9 = t422;

    // 0x14027c197: sub rcx, 0x40
    rcx = t423;

    // 0x14027c19b: dec r9
    r9 = t424;

    // 0x14027c197: sub rcx, 0x40
    rcx = t425;

    // 0x14027c19b: dec r9
    r9 = t426;

    // 0x14027c197: sub rcx, 0x40
    rcx = t427;

    // 0x14027c19b: dec r9
    r9 = t428;

    // 0x14027c197: sub rcx, 0x40
    rcx = t429;

    // 0x14027c19b: dec r9
    r9 = t430;

    // 0x14027c197: sub rcx, 0x40
    rcx = t431;

    // 0x14027c19b: dec r9
    r9 = t432;

    // 0x14027c197: sub rcx, 0x40
    rcx = t433;

    // 0x14027c19b: dec r9
    r9 = t434;

    // 0x14027c197: sub rcx, 0x40
    rcx = t435;

    // 0x14027c19b: dec r9
    r9 = t436;

    // 0x14027c197: sub rcx, 0x40
    rcx = t437;

    // 0x14027c19b: dec r9
    r9 = t438;

    // 0x14027c197: sub rcx, 0x40
    rcx = t439;

    // 0x14027c19b: dec r9
    r9 = t440;

    // 0x14027c197: sub rcx, 0x40
    rcx = t441;

    // 0x14027c19b: dec r9
    r9 = t442;

    // 0x14027c197: sub rcx, 0x40
    rcx = t443;

    // 0x14027c19b: dec r9
    r9 = t444;

    // 0x14027c197: sub rcx, 0x40
    rcx = t445;

    // 0x14027c19b: dec r9
    r9 = t446;

    // 0x14027c197: sub rcx, 0x40
    rcx = t447;

    // 0x14027c19b: dec r9
    r9 = t448;

    // 0x14027c197: sub rcx, 0x40
    rcx = t449;

    // 0x14027c19b: dec r9
    r9 = t450;

    // 0x14027c197: sub rcx, 0x40
    rcx = t451;

    // 0x14027c19b: dec r9
    r9 = t452;

    // 0x14027c197: sub rcx, 0x40
    rcx = t453;

    // 0x14027c19b: dec r9
    r9 = t454;

    // 0x14027c197: sub rcx, 0x40
    rcx = t455;

    // 0x14027c19b: dec r9
    r9 = t456;

    // 0x14027c197: sub rcx, 0x40
    rcx = t457;

    // 0x14027c19b: dec r9
    r9 = t458;

    // 0x14027c197: sub rcx, 0x40
    rcx = t459;

    // 0x14027c19b: dec r9
    r9 = t460;

    // 0x14027c197: sub rcx, 0x40
    rcx = t461;

    // 0x14027c19b: dec r9
    r9 = t462;

    // 0x14027c197: sub rcx, 0x40
    rcx = t463;

    // 0x14027c19b: dec r9
    r9 = t464;

    // 0x14027c197: sub rcx, 0x40
    rcx = t465;

    // 0x14027c19b: dec r9
    r9 = t466;

    // 0x14027c197: sub rcx, 0x40
    rcx = t467;

    // 0x14027c19b: dec r9
    r9 = t468;

    // 0x14027c197: sub rcx, 0x40
    rcx = t469;

    // 0x14027c19b: dec r9
    r9 = t470;

    // 0x14027c197: sub rcx, 0x40
    rcx = t471;

    // 0x14027c19b: dec r9
    r9 = t472;

    // 0x14027c197: sub rcx, 0x40
    rcx = t473;

    // 0x14027c19b: dec r9
    r9 = t474;

    // 0x14027c197: sub rcx, 0x40
    rcx = t475;

    // 0x14027c19b: dec r9
    r9 = t476;

    // 0x14027c197: sub rcx, 0x40
    rcx = t477;

    // 0x14027c19b: dec r9
    r9 = t478;

    // 0x14027c197: sub rcx, 0x40
    rcx = t479;

    // 0x14027c19b: dec r9
    r9 = t480;

    // 0x14027c197: sub rcx, 0x40
    rcx = t481;

    // 0x14027c19b: dec r9
    r9 = t482;

    // 0x14027c197: sub rcx, 0x40
    rcx = t483;

    // 0x14027c19b: dec r9
    r9 = t484;

    // 0x14027c197: sub rcx, 0x40
    rcx = t485;

    // 0x14027c19b: dec r9
    r9 = t486;

    // 0x14027c197: sub rcx, 0x40
    rcx = t487;

    // 0x14027c19b: dec r9
    r9 = t488;

    // 0x14027c197: sub rcx, 0x40
    rcx = t489;

    // 0x14027c19b: dec r9
    r9 = t490;

    // 0x14027c197: sub rcx, 0x40
    rcx = t491;

    // 0x14027c19b: dec r9
    r9 = t492;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = 0x0;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = 0x0;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = 0x0;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = 0x0;

    // 0x14027c197: sub rcx, 0x40
    rcx = t493;

    // 0x14027c19b: dec r9
    r9 = t494;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t530;
    *(uint8_t*)0x7fff001fef2e = t531;
    *(uint8_t*)0x7fff001fef2d = t532;
    *(uint8_t*)0x7fff001fef2c = t533;
    *(uint8_t*)0x7fff001fef2b = t534;
    *(uint8_t*)0x7fff001fef2a = t535;
    *(uint8_t*)0x7fff001fef29 = t536;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t537;
    *(uint8_t*)0x7fff001fef3e = t538;
    *(uint8_t*)0x7fff001fef3d = t539;
    *(uint8_t*)0x7fff001fef3c = t540;
    *(uint8_t*)0x7fff001fef3b = t541;
    *(uint8_t*)0x7fff001fef3a = t542;
    *(uint8_t*)0x7fff001fef39 = t543;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t544;
    *(uint8_t*)0x7fff001fef46 = t545;
    *(uint8_t*)0x7fff001fef45 = t546;
    *(uint8_t*)0x7fff001fef44 = t547;
    *(uint8_t*)0x7fff001fef43 = t548;
    *(uint8_t*)0x7fff001fef42 = t549;
    *(uint8_t*)0x7fff001fef41 = t550;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t558;
    *(uint8_t*)0x7fff001fef96 = t559;
    *(uint8_t*)0x7fff001fef95 = t560;
    *(uint8_t*)0x7fff001fef94 = t561;
    *(uint8_t*)0x7fff001fef93 = t562;
    *(uint8_t*)0x7fff001fef92 = t563;
    *(uint8_t*)0x7fff001fef91 = t564;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t565;
    *(uint8_t*)0x7fff001fef9e = t566;
    *(uint8_t*)0x7fff001fef9d = t567;
    *(uint8_t*)0x7fff001fef9c = t568;
    *(uint8_t*)0x7fff001fef9b = t569;
    *(uint8_t*)0x7fff001fef9a = t570;
    *(uint8_t*)0x7fff001fef99 = t571;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d68cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e5668: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e5679: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a99b14: push rbp
    *(uint8_t*)0x7fff001fee37 = t551;
    *(uint8_t*)0x7fff001fee36 = t552;
    *(uint8_t*)0x7fff001fee35 = t553;
    *(uint8_t*)0x7fff001fee34 = t554;
    *(uint8_t*)0x7fff001fee33 = t555;
    *(uint8_t*)0x7fff001fee32 = t556;
    *(uint8_t*)0x7fff001fee31 = t557;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a99b23: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x140a99b2f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x140a99b3b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x140a99b61: cmp r11, rax
    *(bytes<0>*)<sym> = 0x68087e9a6ecb9b1f;

    // 0x140a99b73: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x68087e9a6ecb9b20;

    // 0x140a99ba6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x140a99bad: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x140a99bcd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t593;
    *(uint8_t*)0x7fff001fed06 = t594;
    *(uint8_t*)0x7fff001fed05 = t595;
    *(uint8_t*)0x7fff001fed04 = t596;
    *(uint8_t*)0x7fff001fed03 = t597;
    *(uint8_t*)0x7fff001fed02 = t598;
    *(uint8_t*)0x7fff001fed01 = t599;
    *(uint64_t*)0x7fff001fed00 = v2962;

    // 0x140a99bdf: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t600;
    *(uint8_t*)0x7fff001fecee = t601;
    *(uint8_t*)0x7fff001feced = t602;
    *(uint8_t*)0x7fff001fecec = t603;
    *(uint8_t*)0x7fff001feceb = t604;
    *(uint8_t*)0x7fff001fecea = t605;
    *(uint8_t*)0x7fff001fece9 = t606;
    *(uint64_t*)0x7fff001fece8 = v2985;

    // 0x140a99bee: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t607;
    *(uint8_t*)0x7fff001fece6 = t608;
    *(uint8_t*)0x7fff001fece5 = t609;
    *(uint8_t*)0x7fff001fece4 = t610;
    *(uint8_t*)0x7fff001fece3 = t611;
    *(uint8_t*)0x7fff001fece2 = t612;
    *(uint8_t*)0x7fff001fece1 = t613;
    *(uint64_t*)0x7fff001fece0 = v2998;

    // 0x140a99bfd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x140a99c09: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x140a99c15: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t614;
    *(uint8_t*)0x7fff001fecd6 = t615;
    *(uint8_t*)0x7fff001fecd5 = t616;
    *(uint8_t*)0x7fff001fecd4 = t617;
    *(uint8_t*)0x7fff001fecd3 = t618;
    *(uint8_t*)0x7fff001fecd2 = t619;
    *(uint8_t*)0x7fff001fecd1 = t620;
    *(uint64_t*)0x7fff001fecd0 = v3037;

    // 0x140a99c2c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t621;
    *(uint8_t*)0x7fff001fed66 = t622;
    *(uint8_t*)0x7fff001fed65 = t623;
    *(uint8_t*)0x7fff001fed64 = t624;
    *(uint8_t*)0x7fff001fed63 = t625;
    *(uint8_t*)0x7fff001fed62 = t626;
    *(uint8_t*)0x7fff001fed61 = t627;
    *(uint64_t*)0x7fff001fed60 = v3052;

    // 0x140a99c3b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v3065;

    // 0x140a99c47: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3078;

    // 0x140a99c56: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3091;

    // 0x140a99c65: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t635;
    *(uint8_t*)0x7fff001fed86 = t636;
    *(uint8_t*)0x7fff001fed85 = t637;
    *(uint8_t*)0x7fff001fed84 = t638;
    *(uint8_t*)0x7fff001fed83 = t639;
    *(uint8_t*)0x7fff001fed82 = t640;
    *(uint8_t*)0x7fff001fed81 = t641;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x140a99c74: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t642;
    *(uint8_t*)0x7fff001fecbe = t643;
    *(uint8_t*)0x7fff001fecbd = t644;
    *(uint8_t*)0x7fff001fecbc = t645;
    *(uint8_t*)0x7fff001fecbb = t646;
    *(uint8_t*)0x7fff001fecba = t647;
    *(uint8_t*)0x7fff001fecb9 = t648;
    *(uint64_t*)0x7fff001fecb8 = v3117;

    // 0x140a99c85: mov dword ptr [r8 + rcx], edi
    *(uint32_t*)0x7fff001fedd8 = 0xb7af990f;

    // 0x140a99ce1: cmp r8, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a99d63: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3318;

    // 0x140a99d9c: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3374;

    // 0x140a99dfb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a99e0f: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3576;

    // 0x140a99e23: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf8cf1d218babb6ad;

    // 0x140a99e2a: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v3615;

    // 0x140a99e3d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf8cf1d218babb6ae;

    // 0x140a99e43: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x140a99e4a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3658;

    // 0x140a99e65: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3704;

    // 0x140a99e6d: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3721;

    // 0x140a99f16: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3898;

    // 0x140a99f2e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3800;

    // 0x140a99f5a: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3845;

    // 0x140a99f71: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4018;

    // 0x140a99fb4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf769db76a5f7898;

    // 0x140a99fba: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4111;

    // 0x140a99ffb: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4204;

    // 0x140a9a027: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4238;

    // 0x140a9a068: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4304;

    // 0x140a9a079: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4172;

    // 0x140a9a096: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4382;

    // 0x140a9a0fa: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4498;

    // 0x140a9a13a: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140a9a155: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140a9a161: cmp r12, rdx
    *(bytes<0>*)<sym> = v4642;

    // 0x140a9a1de: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4806;

    // 0x140a9a214: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4768;

    // 0x140a9a22d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4904;

    // 0x140a9a278: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9a27e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5008;

    // 0x140a9a28f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5025;

    // 0x140a9a2af: mov qword ptr [rax + r8], rdi
    *(uint64_t*)0x7fff001fed78 = v5071;

    // 0x140a9a397: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5185;

    // 0x140a9a3a8: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001fed78 = v5346;

    // 0x140a9a3e5: movzx eax, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t649;

    // 0x140a9a3f6: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x7fff001fed79 = t650;
    *(uint16_t*)0x7fff001fed78 = t651;

    // 0x140a9a4b4: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed78 = v5626;

    // 0x140a9a4f1: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5720;

    // 0x140a9a50a: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5761;

    // 0x140a9a517: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5788;

    // 0x140a9a56a: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5884;

    // 0x140a9a652: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6145;

    // 0x140a9a659: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6160;

    // 0x140a9a6ac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8aa1f5002ec4ffd5;

    // 0x140a9a6b9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6276;

    // 0x140a9a6c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6300;

    // 0x140a9a6f9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6356;

    // 0x140a9a878: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6794;

    // 0x140a9a88a: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6432;

    // 0x140a9a894: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v6723;

    // 0x140a9a8d8: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6927;

    // 0x140a9a904: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6982;

    // 0x140a9a985: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7131;

    // 0x140a9a9a0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x28a7333fd4ddc289;

    // 0x140a9a9e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x894187d1ce3e76c2;

    // 0x140a9aa22: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7311;

    // 0x140a9aa3b: mov qword ptr [r13 + rcx], r9
    *(uint64_t*)0x7fff001ff008 = v7326;

    // 0x140a9aa54: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbafe56b3dbe6dad1;

    // 0x140a9aad2: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7387;

    // 0x140a9aad9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7546;

    // 0x140a9aaee: mov r9d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t652;

    // 0x140a9abc3: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v7546;

    // 0x140a9abc6: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t653;
    *(uint8_t*)0x7fff001fee4e = t654;
    *(uint8_t*)0x7fff001fee4d = t655;
    *(uint8_t*)0x7fff001fee4c = t656;
    *(uint8_t*)0x7fff001fee4b = t657;
    *(uint8_t*)0x7fff001fee4a = t658;
    *(uint8_t*)0x7fff001fee49 = t659;
    *(uint64_t*)0x7fff001fee48 = v7842;

    // 0x140a9ac80: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t660;
    *(uint8_t*)0x7fff001fee76 = t661;
    *(uint8_t*)0x7fff001fee75 = t662;
    *(uint8_t*)0x7fff001fee74 = t663;
    *(uint8_t*)0x7fff001fee73 = t664;
    *(uint8_t*)0x7fff001fee72 = t665;
    *(uint8_t*)0x7fff001fee71 = t666;
    *(uint64_t*)0x7fff001fee70 = v8067;

    // 0x140a9aca0: mov qword ptr [rax + 0x48], r9
    *(uint64_t*)0x7fff001fee88 = v8100;

    // 0x140a9ad0b: mov qword ptr [rax + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t667;
    *(uint8_t*)0x7fff001fee96 = t668;
    *(uint8_t*)0x7fff001fee95 = t669;
    *(uint8_t*)0x7fff001fee94 = t670;
    *(uint8_t*)0x7fff001fee93 = t671;
    *(uint8_t*)0x7fff001fee92 = t672;
    *(uint8_t*)0x7fff001fee91 = t673;
    *(uint64_t*)0x7fff001fee90 = v8215;

    // 0x140a9ad5f: mov qword ptr [rax + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t674;
    *(uint8_t*)0x7fff001feece = t675;
    *(uint8_t*)0x7fff001feecd = t676;
    *(uint8_t*)0x7fff001feecc = t677;
    *(uint8_t*)0x7fff001feecb = t678;
    *(uint8_t*)0x7fff001feeca = t679;
    *(uint8_t*)0x7fff001feec9 = t680;
    *(uint64_t*)0x7fff001feec8 = v8302;

    // 0x140a9add4: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v8449;

    // 0x140a9ae29: test r8w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9ae3a: test r10w, r10w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140a9ae6f: movzx r9d, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t649;

    // 0x140a9aec2: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v8065;

    // 0x140a9aecd: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8821;

    // 0x140a9aef0: mov qword ptr [r15 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v8852;

    // 0x140a9af0d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8883;

    // 0x140a9aff2: mov qword ptr [rdx + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v9096;

    // 0x140a9b05e: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v9234;

    // 0x140a9b09b: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9305;

    // 0x140082b36: push r15
    *(uint8_t*)0x7fff001feff7 = t695;
    *(uint8_t*)0x7fff001feff6 = t696;
    *(uint8_t*)0x7fff001feff5 = t697;
    *(uint8_t*)0x7fff001feff4 = t698;
    *(uint8_t*)0x7fff001feff3 = t699;
    *(uint8_t*)0x7fff001feff2 = t700;
    *(uint8_t*)0x7fff001feff1 = t701;
    *(uint64_t*)0x7fff001feff0 = v9498;

    // 0x140082b38: push r14
    *(uint8_t*)0x7fff001fefef = t702;
    *(uint8_t*)0x7fff001fefee = t703;
    *(uint8_t*)0x7fff001fefed = t704;
    *(uint8_t*)0x7fff001fefec = t705;
    *(uint8_t*)0x7fff001fefeb = t706;
    *(uint8_t*)0x7fff001fefea = t707;
    *(uint8_t*)0x7fff001fefe9 = t708;
    *(uint64_t*)0x7fff001fefe8 = v9474;

    // 0x140082b3a: push r13
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint8_t*)0x7fff001fefe3 = t713;
    *(uint8_t*)0x7fff001fefe2 = t714;
    *(uint8_t*)0x7fff001fefe1 = t715;
    *(uint64_t*)0x7fff001fefe0 = v9496;

    // 0x140082b3c: push r12
    *(uint64_t*)0x7fff001fefd8 = v9472;

    // 0x140082b3e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t716;
    *(uint8_t*)0x7fff001fefd6 = t717;
    *(uint8_t*)0x7fff001fefd5 = t718;
    *(uint8_t*)0x7fff001fefd4 = t719;
    *(uint8_t*)0x7fff001fefd3 = t720;
    *(uint8_t*)0x7fff001fefd2 = t721;
    *(uint8_t*)0x7fff001fefd1 = t722;
    *(uint64_t*)0x7fff001fefd0 = v9482;

    // 0x140082b3f: push rdi
    *(uint8_t*)0x7fff001fefcf = t723;
    *(uint8_t*)0x7fff001fefce = t724;
    *(uint8_t*)0x7fff001fefcd = t725;
    *(uint8_t*)0x7fff001fefcc = t726;
    *(uint8_t*)0x7fff001fefcb = t727;
    *(uint8_t*)0x7fff001fefca = t728;
    *(uint8_t*)0x7fff001fefc9 = t729;
    *(uint64_t*)0x7fff001fefc8 = v9514;

    // 0x140082b40: push rbp
    *(uint8_t*)0x7fff001fefc7 = t730;
    *(uint8_t*)0x7fff001fefc6 = t731;
    *(uint8_t*)0x7fff001fefc5 = t732;
    *(uint8_t*)0x7fff001fefc4 = t733;
    *(uint8_t*)0x7fff001fefc3 = t734;
    *(uint8_t*)0x7fff001fefc2 = t735;
    *(uint8_t*)0x7fff001fefc1 = t736;
    *(uint64_t*)0x7fff001fefc0 = v9504;

    // 0x140082b41: push rbx
    *(uint8_t*)0x7fff001fefbf = t737;
    *(uint8_t*)0x7fff001fefbe = t738;
    *(uint8_t*)0x7fff001fefbd = t739;
    *(uint8_t*)0x7fff001fefbc = t740;
    *(uint8_t*)0x7fff001fefbb = t741;
    *(uint8_t*)0x7fff001fefba = t742;
    *(uint8_t*)0x7fff001fefb9 = t743;
    *(uint64_t*)0x7fff001fefb8 = v9512;

    // 0x140082b49: mov ebx, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x140082b6d: test bl, bl
    *(bytes<0>*)<sym> = t745;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t746;
    *(uint8_t*)0x7fff001fee4e = t747;
    *(uint8_t*)0x7fff001fee4d = t748;
    *(uint8_t*)0x7fff001fee4c = t749;
    *(uint8_t*)0x7fff001fee4b = t750;
    *(uint8_t*)0x7fff001fee4a = t751;
    *(uint8_t*)0x7fff001fee49 = t752;
    *(uint64_t*)0x7fff001fee48 = v9668;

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
    *(uint8_t*)0x7fff001fee77 = t753;
    *(uint8_t*)0x7fff001fee76 = t754;
    *(uint8_t*)0x7fff001fee75 = t755;
    *(uint8_t*)0x7fff001fee74 = t756;
    *(uint8_t*)0x7fff001fee73 = t757;
    *(uint8_t*)0x7fff001fee72 = t758;
    *(uint8_t*)0x7fff001fee71 = t759;
    *(uint64_t*)0x7fff001fee70 = v9468;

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
    *(uint64_t*)0x7fff001fee88 = v9718;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t760;
    *(uint8_t*)0x7fff001fee96 = t761;
    *(uint8_t*)0x7fff001fee95 = t762;
    *(uint8_t*)0x7fff001fee94 = t763;
    *(uint8_t*)0x7fff001fee93 = t764;
    *(uint8_t*)0x7fff001fee92 = t765;
    *(uint8_t*)0x7fff001fee91 = t766;
    *(uint64_t*)0x7fff001fee90 = v9724;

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
    *(uint8_t*)0x7fff001feecf = t767;
    *(uint8_t*)0x7fff001feece = t768;
    *(uint8_t*)0x7fff001feecd = t769;
    *(uint8_t*)0x7fff001feecc = t770;
    *(uint8_t*)0x7fff001feecb = t771;
    *(uint8_t*)0x7fff001feeca = t772;
    *(uint8_t*)0x7fff001feec9 = t773;
    *(uint64_t*)0x7fff001feec8 = v9715;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9690;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9939;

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
    *(uint64_t*)0x7fff001fee30 = v9953;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v9987;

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
    *(uint64_t*)0x7fff001fee28 = v10000;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t774;
    *(uint8_t*)0x7fff001fee26 = t775;
    *(uint8_t*)0x7fff001fee25 = t776;
    *(uint8_t*)0x7fff001fee24 = t777;
    *(uint8_t*)0x7fff001fee23 = t778;
    *(uint8_t*)0x7fff001fee22 = t779;
    *(uint8_t*)0x7fff001fee21 = t780;
    *(uint64_t*)0x7fff001fee20 = v9706;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v10062;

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
    *(uint8_t*)0x7fff001fef2f = t781;
    *(uint8_t*)0x7fff001fef2e = t782;
    *(uint8_t*)0x7fff001fef2d = t783;
    *(uint8_t*)0x7fff001fef2c = t784;
    *(uint8_t*)0x7fff001fef2b = t785;
    *(uint8_t*)0x7fff001fef2a = t786;
    *(uint8_t*)0x7fff001fef29 = t787;
    *(uint64_t*)0x7fff001fef28 = v9675;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v10078;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t788;
    *(uint8_t*)0x7fff001fef3e = t789;
    *(uint8_t*)0x7fff001fef3d = t790;
    *(uint8_t*)0x7fff001fef3c = t791;
    *(uint8_t*)0x7fff001fef3b = t792;
    *(uint8_t*)0x7fff001fef3a = t793;
    *(uint8_t*)0x7fff001fef39 = t794;
    *(uint64_t*)0x7fff001fef38 = v9721;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t795;
    *(uint8_t*)0x7fff001fef46 = t796;
    *(uint8_t*)0x7fff001fef45 = t797;
    *(uint8_t*)0x7fff001fef44 = t798;
    *(uint8_t*)0x7fff001fef43 = t799;
    *(uint8_t*)0x7fff001fef42 = t800;
    *(uint8_t*)0x7fff001fef41 = t801;
    *(uint64_t*)0x7fff001fef40 = v9727;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9500;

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
    *(uint8_t*)0x7fff001fef67 = t802;
    *(uint8_t*)0x7fff001fef66 = t803;
    *(uint8_t*)0x7fff001fef65 = t804;
    *(uint8_t*)0x7fff001fef64 = t805;
    *(uint8_t*)0x7fff001fef63 = t806;
    *(uint8_t*)0x7fff001fef62 = t807;
    *(uint8_t*)0x7fff001fef61 = t808;
    *(uint64_t*)0x7fff001fef60 = v9709;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9506;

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
    *(uint8_t*)0x7fff001fef97 = t809;
    *(uint8_t*)0x7fff001fef96 = t810;
    *(uint8_t*)0x7fff001fef95 = t811;
    *(uint8_t*)0x7fff001fef94 = t812;
    *(uint8_t*)0x7fff001fef93 = t813;
    *(uint8_t*)0x7fff001fef92 = t814;
    *(uint8_t*)0x7fff001fef91 = t815;
    *(uint64_t*)0x7fff001fef90 = v10075;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t816;
    *(uint8_t*)0x7fff001fef9e = t817;
    *(uint8_t*)0x7fff001fef9d = t818;
    *(uint8_t*)0x7fff001fef9c = t819;
    *(uint8_t*)0x7fff001fef9b = t820;
    *(uint8_t*)0x7fff001fef9a = t821;
    *(uint8_t*)0x7fff001fef99 = t822;
    *(uint64_t*)0x7fff001fef98 = v9712;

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
    *(uint8_t*)0x7fff001fefb7 = t823;
    *(uint8_t*)0x7fff001fefb6 = t824;
    *(uint8_t*)0x7fff001fefb5 = t825;
    *(uint8_t*)0x7fff001fefb4 = t826;
    *(uint8_t*)0x7fff001fefb3 = t827;
    *(uint8_t*)0x7fff001fefb2 = t828;
    *(uint8_t*)0x7fff001fefb1 = t829;
    *(uint64_t*)0x7fff001fefb0 = v9518;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a489a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10349;

    // 0x141a57182: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10382;

    // 0x141a57193: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10403;

    // 0x14295d254: push rbp
    *(uint8_t*)0x7fff001fee37 = t802;
    *(uint8_t*)0x7fff001fee36 = t803;
    *(uint8_t*)0x7fff001fee35 = t804;
    *(uint8_t*)0x7fff001fee34 = t805;
    *(uint8_t*)0x7fff001fee33 = t806;
    *(uint8_t*)0x7fff001fee32 = t807;
    *(uint8_t*)0x7fff001fee31 = t808;
    *(uint64_t*)0x7fff001fee30 = v9709;

    // 0x14295d27b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd8d4d30b52d481b;

    // 0x14295d281: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10485;

    // 0x14295d294: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd8d4d30b52d481c;

    // 0x14295d2a5: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t830;
    *(uint8_t*)0x7fff001fed66 = t831;
    *(uint8_t*)0x7fff001fed65 = t832;
    *(uint8_t*)0x7fff001fed64 = t833;
    *(uint8_t*)0x7fff001fed63 = t834;
    *(uint8_t*)0x7fff001fed62 = t835;
    *(uint8_t*)0x7fff001fed61 = t836;
    *(uint64_t*)0x7fff001fed60 = v10519;

    // 0x14295d2c6: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v10534;

    // 0x14295d2de: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10517;

    // 0x14295d2ee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc00e5fcd48267fe7;

    // 0x14295d2f4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10616;

    // 0x14295d304: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc00e5fcd48267fe8;

    // 0x14295d334: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10648;

    // 0x14295d347: cmp r15, rax
    *(bytes<0>*)<sym> = 0x608feaff543a6849;

    // 0x14295d34d: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v10727;

    // 0x14295d360: cmp r15, rax
    *(bytes<0>*)<sym> = 0x608feaff543a684a;

    // 0x14295d36c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10759;

    // 0x14295d390: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t837;
    *(uint8_t*)0x7fff001feda6 = t838;
    *(uint8_t*)0x7fff001feda5 = t839;
    *(uint8_t*)0x7fff001feda4 = t840;
    *(uint8_t*)0x7fff001feda3 = t841;
    *(uint8_t*)0x7fff001feda2 = t842;
    *(uint8_t*)0x7fff001feda1 = t843;
    *(uint64_t*)0x7fff001feda0 = v10797;

    // 0x14295d39b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10816;

    // 0x14295d3a4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t844;
    *(uint8_t*)0x7fff001fedbe = t845;
    *(uint8_t*)0x7fff001fedbd = t846;
    *(uint8_t*)0x7fff001fedbc = t847;
    *(uint8_t*)0x7fff001fedbb = t848;
    *(uint8_t*)0x7fff001fedba = t849;
    *(uint8_t*)0x7fff001fedb9 = t850;
    *(uint64_t*)0x7fff001fedb8 = v10829;

    // 0x14295d3ad: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t851;
    *(uint8_t*)0x7fff001fedb6 = t852;
    *(uint8_t*)0x7fff001fedb5 = t853;
    *(uint8_t*)0x7fff001fedb4 = t854;
    *(uint8_t*)0x7fff001fedb3 = t855;
    *(uint8_t*)0x7fff001fedb2 = t856;
    *(uint8_t*)0x7fff001fedb1 = t857;
    *(uint64_t*)0x7fff001fedb0 = v10842;

    // 0x14295d3b6: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v10345;

    // 0x14295d3c5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t858;
    *(uint8_t*)0x7fff001fee16 = t859;
    *(uint8_t*)0x7fff001fee15 = t860;
    *(uint8_t*)0x7fff001fee14 = t861;
    *(uint8_t*)0x7fff001fee13 = t862;
    *(uint8_t*)0x7fff001fee12 = t863;
    *(uint8_t*)0x7fff001fee11 = t864;
    *(uint64_t*)0x7fff001fee10 = v10868;

    // 0x14295d3d1: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10881;

    // 0x14295d3e0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t865;
    *(uint8_t*)0x7fff001fed7e = t866;
    *(uint8_t*)0x7fff001fed7d = t867;
    *(uint8_t*)0x7fff001fed7c = t868;
    *(uint8_t*)0x7fff001fed7b = t869;
    *(uint8_t*)0x7fff001fed7a = t870;
    *(uint8_t*)0x7fff001fed79 = t871;
    *(uint64_t*)0x7fff001fed78 = v10894;

    // 0x14295d3ef: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v10907;

    // 0x14295d3fe: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t872;
    *(uint8_t*)0x7fff001fed76 = t873;
    *(uint8_t*)0x7fff001fed75 = t874;
    *(uint8_t*)0x7fff001fed74 = t875;
    *(uint8_t*)0x7fff001fed73 = t876;
    *(uint8_t*)0x7fff001fed72 = t877;
    *(uint8_t*)0x7fff001fed71 = t878;
    *(uint64_t*)0x7fff001fed70 = v10920;

    // 0x14295d40d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t879;
    *(uint8_t*)0x7fff001fedc6 = t880;
    *(uint8_t*)0x7fff001fedc5 = t881;
    *(uint8_t*)0x7fff001fedc4 = t882;
    *(uint8_t*)0x7fff001fedc3 = t883;
    *(uint8_t*)0x7fff001fedc2 = t884;
    *(uint8_t*)0x7fff001fedc1 = t885;
    *(uint64_t*)0x7fff001fedc0 = v10933;

    // 0x14295d419: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t886;
    *(uint8_t*)0x7fff001fed0e = t887;
    *(uint8_t*)0x7fff001fed0d = t888;
    *(uint8_t*)0x7fff001fed0c = t889;
    *(uint8_t*)0x7fff001fed0b = t890;
    *(uint8_t*)0x7fff001fed0a = t891;
    *(uint8_t*)0x7fff001fed09 = t892;
    *(uint64_t*)0x7fff001fed08 = v10946;

    // 0x14295d48f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v10961;

    // 0x14295d54e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v11290;

    // 0x14295d562: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v11310;

    // 0x14295d56c: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t893;
    *(uint8_t*)0x7fff001fed16 = t894;
    *(uint8_t*)0x7fff001fed15 = t895;
    *(uint8_t*)0x7fff001fed14 = t896;
    *(uint8_t*)0x7fff001fed13 = t897;
    *(uint8_t*)0x7fff001fed12 = t898;
    *(uint8_t*)0x7fff001fed11 = t899;
    *(uint64_t*)0x7fff001fed10 = v11329;

    // 0x14295d5cc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295d609: mov word ptr [rdi + r13], cx
    *(uint16_t*)0x7fff001fedf0 = 0x75d4;

    // 0x14295d670: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11627;

    // 0x14295d753: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v11890;

    // 0x14295d75a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v11905;

    // 0x14295d7aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x655be96186f3efa;

    // 0x14295d7ba: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12019;

    // 0x14295d8b2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12308;

    // 0x14295d8d7: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v12351;

    // 0x14295d90d: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t900;
    *(uint8_t*)0x7fff001fed2e = t901;
    *(uint8_t*)0x7fff001fed2d = t902;
    *(uint8_t*)0x7fff001fed2c = t903;
    *(uint8_t*)0x7fff001fed2b = t904;
    *(uint8_t*)0x7fff001fed2a = t905;
    *(uint8_t*)0x7fff001fed29 = t906;
    *(uint64_t*)0x7fff001fed28 = v12422;

    // 0x14295d9fb: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12692;

    // 0x14295da49: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x848b3fbe3f3dc8c0;

    // 0x14295da5d: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v12801;

    // 0x14295db7a: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v13131;

    // 0x14295db9f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v13027;

    // 0x14295dbd1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc5612c78f6c795a1;

    // 0x14295dc3f: imul esi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t907;

    // 0x14295dc52: shr ecx, 3
    *(bytes<0>*)<sym> = t908;

    // 0x14295dc5a: mov edi, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x14295dc70: cmp dil, bl
    *(bytes<0>*)<sym> = t910;

    // 0x14295dd5d: mov qword ptr [r11 + rcx], r10
    *(uint64_t*)0x7fff001fedf0 = v13768;

    // 0x14295dd77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295dd80: movzx eax, al
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x14295dd87: sub ecx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x14295dd8c: add ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x14295dda3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13294;

    // 0x14295ddd5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v13929;

    // 0x14295dde3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13949;

    // 0x14295de75: mov ecx, r11d
    *(bytes<0>*)<sym> = t915;

    // 0x14295de78: and ecx, 0x1d4df
    *(bytes<0>*)<sym> = t916;

    // 0x14295de7e: add ecx, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x14295de85: lea edi, [r11 + rsi]
    *(bytes<0>*)<sym> = t918;

    // 0x14295de8e: and edi, ebx
    *(bytes<0>*)<sym> = t919;

    // 0x14295de90: neg ecx
    *(bytes<0>*)<sym> = t920;

    // 0x14295de92: add ecx, r11d
    *(bytes<0>*)<sym> = t921;

    // 0x14295de95: add ecx, 0x3d4df
    *(bytes<0>*)<sym> = t922;

    // 0x14295de9b: and ecx, ebx
    *(bytes<0>*)<sym> = t923;

    // 0x14295dea1: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t924;
    *(uint8_t*)0x7fff001fedbe = t925;
    *(uint8_t*)0x7fff001fedbd = t926;
    *(uint8_t*)0x7fff001fedbc = t927;
    *(uint8_t*)0x7fff001fedbb = t928;
    *(uint8_t*)0x7fff001fedba = t929;
    *(uint8_t*)0x7fff001fedb9 = t930;
    *(uint64_t*)0x7fff001fedb8 = v14185;

    // 0x14295deb0: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v14202;

    // 0x14295deb7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14217;

    // 0x14295debe: mov ebx, r11d
    *(bytes<0>*)<sym> = t915;

    // 0x14295dec1: shr ebx, 0x12
    *(bytes<0>*)<sym> = t931;

    // 0x14295dec4: shr r11d, 0x11
    *(bytes<0>*)<sym> = t932;

    // 0x14295dec8: cmp edi, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x14295decf: cmp edi, esi
    *(bytes<0>*)<sym> = t934;

    // 0x14295dee3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14289;

    // 0x14295deee: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v14289;

    // 0x14295def1: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t935;
    *(uint8_t*)0x7fff001fee4e = t936;
    *(uint8_t*)0x7fff001fee4d = t937;
    *(uint8_t*)0x7fff001fee4c = t938;
    *(uint8_t*)0x7fff001fee4b = t939;
    *(uint8_t*)0x7fff001fee4a = t940;
    *(uint8_t*)0x7fff001fee49 = t941;
    *(uint64_t*)0x7fff001fee48 = v13909;

    // 0x14295def5: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t942;
    *(uint8_t*)0x7fff001fee76 = t943;
    *(uint8_t*)0x7fff001fee75 = t944;
    *(uint8_t*)0x7fff001fee74 = t945;
    *(uint8_t*)0x7fff001fee73 = t946;
    *(uint8_t*)0x7fff001fee72 = t947;
    *(uint8_t*)0x7fff001fee71 = t948;
    *(uint64_t*)0x7fff001fee70 = v14089;

    // 0x14295defd: not r11d
    *(bytes<0>*)<sym> = t949;

    // 0x14295df00: add r11d, ebx
    *(bytes<0>*)<sym> = t950;

    // 0x14295df03: imul edx, r11d, 0x6cc40000
    *(bytes<0>*)<sym> = t951;

    // 0x14295df0a: imul ecx, ecx, 0xffffdb31
    *(bytes<0>*)<sym> = t952;

    // 0x14295df10: add ecx, edx
    *(bytes<0>*)<sym> = t953;

    // 0x14295df40: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v14412;

    // 0x14295df4b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14427;

    // 0x14295df5c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14444;

    // 0x14295df63: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v14463;

    // 0x14295df78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14492;

    // 0x14295df9e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v14523;

    // 0x14295e03f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v14694;

    // 0x14295e05f: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t954;
    *(uint8_t*)0x7fff001fee26 = t955;
    *(uint8_t*)0x7fff001fee25 = t956;
    *(uint8_t*)0x7fff001fee24 = t957;
    *(uint8_t*)0x7fff001fee23 = t958;
    *(uint8_t*)0x7fff001fee22 = t959;
    *(uint8_t*)0x7fff001fee21 = t960;
    *(uint64_t*)0x7fff001fee20 = v14720;

    // 0x14295e071: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v14745;

    // 0x14295e08c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v14778;

    // 0x14295e0a7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14813;

    // 0x14295e0c3: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v14848;

    // 0x14295e0de: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v14881;

    // 0x14295e11f: mov qword ptr [rcx + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v14962;

    // 0x14295e15a: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t961;
    *(uint8_t*)0x7fff001fef2e = t962;
    *(uint8_t*)0x7fff001fef2d = t963;
    *(uint8_t*)0x7fff001fef2c = t964;
    *(uint8_t*)0x7fff001fef2b = t965;
    *(uint8_t*)0x7fff001fef2a = t966;
    *(uint8_t*)0x7fff001fef29 = t967;
    *(uint64_t*)0x7fff001fef28 = v15050;

    // 0x14295e192: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v15097;

    // 0x14295e1d4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t968;
    *(uint8_t*)0x7fff001fef3e = t969;
    *(uint8_t*)0x7fff001fef3d = t970;
    *(uint8_t*)0x7fff001fef3c = t971;
    *(uint8_t*)0x7fff001fef3b = t972;
    *(uint8_t*)0x7fff001fef3a = t973;
    *(uint8_t*)0x7fff001fef39 = t974;
    *(uint64_t*)0x7fff001fef38 = v15163;

    // 0x14295e1ff: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t975;
    *(uint8_t*)0x7fff001fef96 = t976;
    *(uint8_t*)0x7fff001fef95 = t977;
    *(uint8_t*)0x7fff001fef94 = t978;
    *(uint8_t*)0x7fff001fef93 = t979;
    *(uint8_t*)0x7fff001fef92 = t980;
    *(uint8_t*)0x7fff001fef91 = t981;
    *(uint64_t*)0x7fff001fef90 = v15198;

    // 0x14295e212: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t982;
    *(uint8_t*)0x7fff001fef9e = t983;
    *(uint8_t*)0x7fff001fef9d = t984;
    *(uint8_t*)0x7fff001fef9c = t985;
    *(uint8_t*)0x7fff001fef9b = t986;
    *(uint8_t*)0x7fff001fef9a = t987;
    *(uint8_t*)0x7fff001fef99 = t988;
    *(uint64_t*)0x7fff001fef98 = v15217;

    // 0x14295e25f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t989;
    *(uint8_t*)0x7fff001fefb6 = t990;
    *(uint8_t*)0x7fff001fefb5 = t991;
    *(uint8_t*)0x7fff001fefb4 = t992;
    *(uint8_t*)0x7fff001fefb3 = t993;
    *(uint8_t*)0x7fff001fefb2 = t994;
    *(uint8_t*)0x7fff001fefb1 = t995;
    *(uint64_t*)0x7fff001fefb0 = v15299;

    // 0x14295e2c9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15422;

    // 0x14295e2d5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xe5;
    *(uint8_t*)0x7fff001fefe6 = 0x99;
    *(uint8_t*)0x7fff001fefe5 = 0x78;
    *(uint8_t*)0x7fff001fefe4 = 0xeb;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0x24;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v15441;

    // 0x142b75c29: push rbp
    *(uint8_t*)0x7fff001fee37 = t996;
    *(uint8_t*)0x7fff001fee36 = t997;
    *(uint8_t*)0x7fff001fee35 = t998;
    *(uint8_t*)0x7fff001fee34 = t999;
    *(uint8_t*)0x7fff001fee33 = t1000;
    *(uint8_t*)0x7fff001fee32 = t1001;
    *(uint8_t*)0x7fff001fee31 = t1002;
    *(uint64_t*)0x7fff001fee30 = v15566;

    // 0x142b75c3c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v15593;

    // 0x142b75c60: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v15606;

    // 0x142b75c84: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6f00afc1d3b962;

    // 0x142b75c8a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15675;

    // 0x142b75c9b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8f8ea2ad5bc5480a;

    // 0x142b75ca2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v15705;

    // 0x142b75cb0: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8f8ea2ad5bc54809;

    // 0x142b75cbe: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15741;

    // 0x142b75cd6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15760;

    // 0x142b75cf2: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x84d000;

    // 0x142b75cff: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x8a;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0xef;
    *(uint8_t*)0x7fff001fed94 = 0xd8;
    *(uint8_t*)0x7fff001fed93 = 0xe4;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0xd0;
    *(uint64_t*)0x7fff001fed90 = v15783;

    // 0x142b75d0f: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x7bf639;

    // 0x142b75d14: cmp r15d, 0x68
    *(bytes<0>*)<sym> = 0x84d000;

    // 0x142b75d2f: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x7bf639;

    // 0x142b75d70: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x9b;
    *(uint8_t*)0x7fff001fed8e = 0x40;
    *(uint8_t*)0x7fff001fed8d = 0x2f;
    *(uint8_t*)0x7fff001fed8c = 0xf2;
    *(uint8_t*)0x7fff001fed8b = 0xcf;
    *(uint8_t*)0x7fff001fed8a = 0xd9;
    *(uint8_t*)0x7fff001fed89 = 0x1a;
    *(uint64_t*)0x7fff001fed88 = v15965;

    // 0x142b75d7c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1003;
    *(uint8_t*)0x7fff001fede6 = t1004;
    *(uint8_t*)0x7fff001fede5 = t1005;
    *(uint8_t*)0x7fff001fede4 = t1006;
    *(uint8_t*)0x7fff001fede3 = t1007;
    *(uint8_t*)0x7fff001fede2 = t1008;
    *(uint8_t*)0x7fff001fede1 = t1009;
    *(uint64_t*)0x7fff001fede0 = v15978;

    // 0x142b75d85: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1010;
    *(uint8_t*)0x7fff001fedde = t1011;
    *(uint8_t*)0x7fff001feddd = t1012;
    *(uint8_t*)0x7fff001feddc = t1013;
    *(uint8_t*)0x7fff001feddb = t1014;
    *(uint8_t*)0x7fff001fedda = t1015;
    *(uint8_t*)0x7fff001fedd9 = t1016;
    *(uint64_t*)0x7fff001fedd8 = v15991;

    // 0x142b75d8e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t1017;
    *(uint8_t*)0x7fff001fed1e = t1018;
    *(uint8_t*)0x7fff001fed1d = t1019;
    *(uint8_t*)0x7fff001fed1c = t1020;
    *(uint8_t*)0x7fff001fed1b = t1021;
    *(uint8_t*)0x7fff001fed1a = t1022;
    *(uint8_t*)0x7fff001fed19 = t1023;
    *(uint64_t*)0x7fff001fed18 = v16004;

    // 0x142b75d9d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16017;

    // 0x142b75da9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1024;
    *(uint8_t*)0x7fff001fed16 = t1025;
    *(uint8_t*)0x7fff001fed15 = t1026;
    *(uint8_t*)0x7fff001fed14 = t1027;
    *(uint8_t*)0x7fff001fed13 = t1028;
    *(uint8_t*)0x7fff001fed12 = t1029;
    *(uint8_t*)0x7fff001fed11 = t1030;
    *(uint64_t*)0x7fff001fed10 = v16030;

    // 0x142b75db8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16043;

    // 0x142b75dc7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t1031;
    *(uint8_t*)0x7fff001fece6 = t1032;
    *(uint8_t*)0x7fff001fece5 = t1033;
    *(uint8_t*)0x7fff001fece4 = t1034;
    *(uint8_t*)0x7fff001fece3 = t1035;
    *(uint8_t*)0x7fff001fece2 = t1036;
    *(uint8_t*)0x7fff001fece1 = t1037;
    *(uint64_t*)0x7fff001fece0 = v16056;

    // 0x142b75dd6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1038;
    *(uint8_t*)0x7fff001fedc6 = t1039;
    *(uint8_t*)0x7fff001fedc5 = t1040;
    *(uint8_t*)0x7fff001fedc4 = t1041;
    *(uint8_t*)0x7fff001fedc3 = t1042;
    *(uint8_t*)0x7fff001fedc2 = t1043;
    *(uint8_t*)0x7fff001fedc1 = t1044;
    *(uint64_t*)0x7fff001fedc0 = v16069;

    // 0x142b75de2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16082;

    // 0x142b75dee: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1045;
    *(uint8_t*)0x7fff001fee2e = t1046;
    *(uint8_t*)0x7fff001fee2d = t1047;
    *(uint8_t*)0x7fff001fee2c = t1048;
    *(uint8_t*)0x7fff001fee2b = t1049;
    *(uint8_t*)0x7fff001fee2a = t1050;
    *(uint8_t*)0x7fff001fee29 = t1051;
    *(uint64_t*)0x7fff001fee28 = v16095;

    // 0x142b75dfa: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1052;
    *(uint8_t*)0x7fff001fed76 = t1053;
    *(uint8_t*)0x7fff001fed75 = t1054;
    *(uint8_t*)0x7fff001fed74 = t1055;
    *(uint8_t*)0x7fff001fed73 = t1056;
    *(uint8_t*)0x7fff001fed72 = t1057;
    *(uint8_t*)0x7fff001fed71 = t1058;
    *(uint64_t*)0x7fff001fed70 = v16108;

    // 0x142b75e09: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t1059;
    *(uint8_t*)0x7fff001fecee = t1060;
    *(uint8_t*)0x7fff001feced = t1061;
    *(uint8_t*)0x7fff001fecec = t1062;
    *(uint8_t*)0x7fff001feceb = t1063;
    *(uint8_t*)0x7fff001fecea = t1064;
    *(uint8_t*)0x7fff001fece9 = t1065;
    *(uint64_t*)0x7fff001fece8 = v16121;

    // 0x142b75e18: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x60;
    *(uint8_t*)0x7fff001fecfe = 0x2d;
    *(uint8_t*)0x7fff001fecfd = 0xcb;
    *(uint8_t*)0x7fff001fecfc = 0xb5;
    *(uint8_t*)0x7fff001fecfb = 0xce;
    *(uint8_t*)0x7fff001fecfa = 0xa6;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v16134;

    // 0x142b75e41: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v15058;

    // 0x142b75e62: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b75e87: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b75e8e: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b75f23: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf6;
    *(uint8_t*)0x7fff001fed36 = 0x32;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0xc5;
    *(uint8_t*)0x7fff001fed32 = 0x91;
    *(uint8_t*)0x7fff001fed31 = 0xda;
    *(uint64_t*)0x7fff001fed30 = v16494;

    // 0x142b75f34: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0x17;
    *(uint8_t*)0x7fff001fed9d = 0x6d;
    *(uint8_t*)0x7fff001fed9c = 0xa5;
    *(uint8_t*)0x7fff001fed9b = 0x81;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x11;
    *(uint64_t*)0x7fff001fed98 = v16385;

    // 0x142b75f6d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xc5;
    *(uint8_t*)0x7fff001fed26 = 0x43;
    *(uint8_t*)0x7fff001fed25 = 0x86;
    *(uint8_t*)0x7fff001fed24 = 0xf2;
    *(uint8_t*)0x7fff001fed23 = 0x98;
    *(uint8_t*)0x7fff001fed22 = 0x67;
    *(uint8_t*)0x7fff001fed21 = 0xf;
    *(uint64_t*)0x7fff001fed20 = v16585;

    // 0x142b75fb8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xbb;
    *(uint8_t*)0x7fff001fed4e = 0xe6;
    *(uint8_t*)0x7fff001fed4d = 0x3d;
    *(uint8_t*)0x7fff001fed4c = 0x53;
    *(uint8_t*)0x7fff001fed4b = 0xd4;
    *(uint8_t*)0x7fff001fed4a = 0x65;
    *(uint8_t*)0x7fff001fed49 = 0xb9;
    *(uint64_t*)0x7fff001fed48 = v16679;

    // 0x142b75fea: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16738;

    // 0x142b76069: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t1066;
    *(uint8_t*)0x7fff001fed66 = t1067;
    *(uint8_t*)0x7fff001fed65 = t1068;
    *(uint8_t*)0x7fff001fed64 = t1069;
    *(uint8_t*)0x7fff001fed63 = t1070;
    *(uint8_t*)0x7fff001fed62 = t1071;
    *(uint8_t*)0x7fff001fed61 = t1072;
    *(uint64_t*)0x7fff001fed60 = v16874;

    // 0x142b76076: mov dword ptr [rbp - 0x8c], r15d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142b76086: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142b76094: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142b760a4: cmp r8b, 0x17
    *(bytes<0>*)<sym> = 0xf1;

    // 0x142b760b5: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x142b760ba: cmp bl, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b760f2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1073;
    *(uint8_t*)0x7fff001fed3e = t1074;
    *(uint8_t*)0x7fff001fed3d = t1075;
    *(uint8_t*)0x7fff001fed3c = t1076;
    *(uint8_t*)0x7fff001fed3b = t1077;
    *(uint8_t*)0x7fff001fed3a = t1078;
    *(uint8_t*)0x7fff001fed39 = t1079;
    *(uint64_t*)0x7fff001fed38 = v17072;

    // 0x142b76106: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x142b7611d: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x8;

    // 0x142b76130: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76187: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0x51;
    *(uint8_t*)0x7fff001fed2d = 0x6f;
    *(uint8_t*)0x7fff001fed2c = 0xd9;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x64;
    *(uint8_t*)0x7fff001fed29 = 0xe2;
    *(uint64_t*)0x7fff001fed28 = v17273;

    // 0x142b761e6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x27;
    *(uint8_t*)0x7fff001fed41 = 0xbf;
    *(uint64_t*)0x7fff001fed40 = v17368;

    // 0x142b762d5: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x75;
    *(uint8_t*)0x7fff001fed6e = 0xae;
    *(uint8_t*)0x7fff001fed6d = 0x90;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0x1b;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x20;
    *(uint64_t*)0x7fff001fed68 = v17642;

    // 0x142b7631f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7cbcf51994faa004;

    // 0x142b7639b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1080;
    *(uint8_t*)0x7fff001fed7e = t1081;
    *(uint8_t*)0x7fff001fed7d = t1082;
    *(uint8_t*)0x7fff001fed7c = t1083;
    *(uint8_t*)0x7fff001fed7b = t1084;
    *(uint8_t*)0x7fff001fed7a = t1085;
    *(uint8_t*)0x7fff001fed79 = t1086;
    *(uint64_t*)0x7fff001fed78 = v17874;

    // 0x142b763e1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1087;
    *(uint8_t*)0x7fff001fed86 = t1088;
    *(uint8_t*)0x7fff001fed85 = t1089;
    *(uint8_t*)0x7fff001fed84 = t1090;
    *(uint8_t*)0x7fff001fed83 = t1091;
    *(uint8_t*)0x7fff001fed82 = t1092;
    *(uint8_t*)0x7fff001fed81 = t1093;
    *(uint64_t*)0x7fff001fed80 = v17956;

    // 0x142b7645e: movzx ecx, bl
    *(bytes<0>*)<sym> = t1094;
    *(bytes<0>*)<sym> = t1095;

    // 0x142b76461: and r8d, ecx
    *(bytes<0>*)<sym> = t1096;

    // 0x142b76467: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t1097;
    *(uint8_t*)0x7fff001fee1e = t1098;
    *(uint8_t*)0x7fff001fee1d = t1099;
    *(uint8_t*)0x7fff001fee1c = t1100;
    *(uint8_t*)0x7fff001fee1b = t1101;
    *(uint8_t*)0x7fff001fee1a = t1102;
    *(uint8_t*)0x7fff001fee19 = t1103;
    *(uint64_t*)0x7fff001fee18 = v18103;

    // 0x142b7649a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1104;
    *(uint8_t*)0x7fff001fed56 = t1105;
    *(uint8_t*)0x7fff001fed55 = t1106;
    *(uint8_t*)0x7fff001fed54 = t1107;
    *(uint8_t*)0x7fff001fed53 = t1108;
    *(uint8_t*)0x7fff001fed52 = t1109;
    *(uint8_t*)0x7fff001fed51 = t1110;
    *(uint64_t*)0x7fff001fed50 = v18174;

    // 0x142b764f1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x84;
    *(uint8_t*)0x7fff001fed5e = 0xdd;
    *(uint8_t*)0x7fff001fed5d = 0xb9;
    *(uint8_t*)0x7fff001fed5c = 0x7f;
    *(uint8_t*)0x7fff001fed5b = 0x92;
    *(uint8_t*)0x7fff001fed5a = 0x2d;
    *(uint8_t*)0x7fff001fed59 = 0x4b;
    *(uint64_t*)0x7fff001fed58 = v18283;

    // 0x142b7650e: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18321;

    // 0x142b765df: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18559;

    // 0x142b7662c: cmp r14, rcx
    *(bytes<0>*)<sym> = t1111;

    // 0x142b76658: movzx ecx, bl
    *(bytes<0>*)<sym> = t1112;
    *(bytes<0>*)<sym> = t1113;

    // 0x142b7665b: and r14d, ecx
    *(bytes<0>*)<sym> = t1114;

    // 0x142b766cb: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t1115;
    *(uint8_t*)0x7fff001fee16 = t1116;
    *(uint8_t*)0x7fff001fee15 = t1117;
    *(uint8_t*)0x7fff001fee14 = t1118;
    *(uint8_t*)0x7fff001fee13 = t1119;
    *(uint8_t*)0x7fff001fee12 = t1120;
    *(uint8_t*)0x7fff001fee11 = t1121;
    *(uint64_t*)0x7fff001fee10 = v18714;

    // 0x142b766d6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1122;
    *(uint8_t*)0x7fff001fedee = t1123;
    *(uint8_t*)0x7fff001feded = t1124;
    *(uint8_t*)0x7fff001fedec = t1125;
    *(uint8_t*)0x7fff001fedeb = t1126;
    *(uint8_t*)0x7fff001fedea = t1127;
    *(uint8_t*)0x7fff001fede9 = t1128;
    *(uint64_t*)0x7fff001fede8 = v18878;

    // 0x142b76753: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1129;
    *(uint8_t*)0x7fff001fede6 = t1130;
    *(uint8_t*)0x7fff001fede5 = t1131;
    *(uint8_t*)0x7fff001fede4 = t1132;
    *(uint8_t*)0x7fff001fede3 = t1133;
    *(uint8_t*)0x7fff001fede2 = t1134;
    *(uint8_t*)0x7fff001fede1 = t1135;
    *(uint64_t*)0x7fff001fede0 = v19041;

    // 0x142b76774: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18007;

    // 0x142b767c0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1136;
    *(uint8_t*)0x7fff001fedde = t1137;
    *(uint8_t*)0x7fff001feddd = t1138;
    *(uint8_t*)0x7fff001feddc = t1139;
    *(uint8_t*)0x7fff001feddb = t1140;
    *(uint8_t*)0x7fff001fedda = t1141;
    *(uint8_t*)0x7fff001fedd9 = t1142;
    *(uint64_t*)0x7fff001fedd8 = v19200;

    // 0x142b76806: mov byte ptr [rcx + r11], bl
    *(uint8_t*)0x1024 = 0xe6;

    // 0x142b76812: movzx eax, al
    *(bytes<0>*)<sym> = t1143;
    *(bytes<0>*)<sym> = t1144;

    // 0x142b76815: and eax, ecx
    *(bytes<0>*)<sym> = t1145;

    // 0x142b7683d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t1146;
    *(uint8_t*)0x7fff001fedce = t1147;
    *(uint8_t*)0x7fff001fedcd = t1148;
    *(uint8_t*)0x7fff001fedcc = t1149;
    *(uint8_t*)0x7fff001fedcb = t1150;
    *(uint8_t*)0x7fff001fedca = t1151;
    *(uint8_t*)0x7fff001fedc9 = t1152;
    *(uint64_t*)0x7fff001fedc8 = v19334;

    // 0x142b76857: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t1153;
    *(uint8_t*)0x7fff001fee2e = t1154;
    *(uint8_t*)0x7fff001fee2d = t1155;
    *(uint8_t*)0x7fff001fee2c = t1156;
    *(uint8_t*)0x7fff001fee2b = t1157;
    *(uint8_t*)0x7fff001fee2a = t1158;
    *(uint8_t*)0x7fff001fee29 = t1159;
    *(uint64_t*)0x7fff001fee28 = v19030;

    // 0x142b7685e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19372;

    // 0x142b7687c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1160;
    *(uint8_t*)0x7fff001fedf6 = t1161;
    *(uint8_t*)0x7fff001fedf5 = t1162;
    *(uint8_t*)0x7fff001fedf4 = t1163;
    *(uint8_t*)0x7fff001fedf3 = t1164;
    *(uint8_t*)0x7fff001fedf2 = t1165;
    *(uint8_t*)0x7fff001fedf1 = t1166;
    *(uint64_t*)0x7fff001fedf0 = v19401;

    // 0x142b76986: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfe6fbaf0;

    // 0x142b7699b: mov dword ptr [r8 + r11], r12d
    *(uint8_t*)0x102b = 0x0;
    *(uint8_t*)0x102a = 0x0;
    *(uint8_t*)0x1029 = 0x0;
    *(uint8_t*)0x1028 = 0x1;
    *(uint32_t*)0x1028 = 0x1;

    // 0x142b769be: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xff7015f7;

    // 0x142b769c8: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x8fea09;

    // 0x142b76a15: cmp word ptr [rbp - 0x8c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76a24: cmp bx, word ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76a4a: mov qword ptr [r11 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbf;
    *(uint64_t*)0x7fff001ff008 = v19931;

    // 0x142b76a67: test di, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76a79: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b10: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b1a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b57: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b64: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b74: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b84: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b76b92: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t1167;
    *(uint8_t*)0x7fff001fee46 = t1168;
    *(uint8_t*)0x7fff001fee45 = t1169;
    *(uint8_t*)0x7fff001fee44 = t1170;
    *(uint8_t*)0x7fff001fee43 = t1171;
    *(uint8_t*)0x7fff001fee42 = t1172;
    *(uint8_t*)0x7fff001fee41 = t1173;
    *(uint64_t*)0x7fff001fee40 = v20453;

    // 0x142b76b9a: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t1174;
    *(uint8_t*)0x7fff001fee4e = t1175;
    *(uint8_t*)0x7fff001fee4d = t1176;
    *(uint8_t*)0x7fff001fee4c = t1177;
    *(uint8_t*)0x7fff001fee4b = t1178;
    *(uint8_t*)0x7fff001fee4a = t1179;
    *(uint8_t*)0x7fff001fee49 = t1180;
    *(uint64_t*)0x7fff001fee48 = v20466;

    // 0x142b76ba3: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t1181;
    *(uint8_t*)0x7fff001fee76 = t1182;
    *(uint8_t*)0x7fff001fee75 = t1183;
    *(uint8_t*)0x7fff001fee74 = t1184;
    *(uint8_t*)0x7fff001fee73 = t1185;
    *(uint8_t*)0x7fff001fee72 = t1186;
    *(uint8_t*)0x7fff001fee71 = t1187;
    *(uint64_t*)0x7fff001fee70 = v20479;

    // 0x142b76bac: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t1188;
    *(uint8_t*)0x7fff001fee96 = t1189;
    *(uint8_t*)0x7fff001fee95 = t1190;
    *(uint8_t*)0x7fff001fee94 = t1191;
    *(uint8_t*)0x7fff001fee93 = t1192;
    *(uint8_t*)0x7fff001fee92 = t1193;
    *(uint8_t*)0x7fff001fee91 = t1194;
    *(uint64_t*)0x7fff001fee90 = v20492;

    // 0x142b76bb5: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20505;

    // 0x142b76bc1: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t1195;
    *(uint8_t*)0x7fff001feeee = t1196;
    *(uint8_t*)0x7fff001feeed = t1197;
    *(uint8_t*)0x7fff001feeec = t1198;
    *(uint8_t*)0x7fff001feeeb = t1199;
    *(uint8_t*)0x7fff001feeea = t1200;
    *(uint8_t*)0x7fff001feee9 = t1201;
    *(uint64_t*)0x7fff001feee8 = v20518;

    // 0x142b76bc9: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t1202;
    *(uint8_t*)0x7fff001fef2e = t1203;
    *(uint8_t*)0x7fff001fef2d = t1204;
    *(uint8_t*)0x7fff001fef2c = t1205;
    *(uint8_t*)0x7fff001fef2b = t1206;
    *(uint8_t*)0x7fff001fef2a = t1207;
    *(uint8_t*)0x7fff001fef29 = t1208;
    *(uint64_t*)0x7fff001fef28 = v19432;

    // 0x142b76bd1: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t1209;
    *(uint8_t*)0x7fff001fef36 = t1210;
    *(uint8_t*)0x7fff001fef35 = t1211;
    *(uint8_t*)0x7fff001fef34 = t1212;
    *(uint8_t*)0x7fff001fef33 = t1213;
    *(uint8_t*)0x7fff001fef32 = t1214;
    *(uint8_t*)0x7fff001fef31 = t1215;
    *(uint64_t*)0x7fff001fef30 = v20100;

    // 0x142b76bd9: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1216;
    *(uint8_t*)0x7fff001fef46 = t1217;
    *(uint8_t*)0x7fff001fef45 = t1218;
    *(uint8_t*)0x7fff001fef44 = t1219;
    *(uint8_t*)0x7fff001fef43 = t1220;
    *(uint8_t*)0x7fff001fef42 = t1221;
    *(uint8_t*)0x7fff001fef41 = t1222;
    *(uint64_t*)0x7fff001fef40 = v20147;

    // 0x142b76c6c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1223;
    *(uint8_t*)0x7fff001fefb6 = t1224;
    *(uint8_t*)0x7fff001fefb5 = t1225;
    *(uint8_t*)0x7fff001fefb4 = t1226;
    *(uint8_t*)0x7fff001fefb3 = t1227;
    *(uint8_t*)0x7fff001fefb2 = t1228;
    *(uint8_t*)0x7fff001fefb1 = t1229;
    *(uint64_t*)0x7fff001fefb0 = v20746;

    // 0x142b76cb3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1230;
    *(uint8_t*)0x7fff001fefde = t1231;
    *(uint8_t*)0x7fff001fefdd = t1232;
    *(uint8_t*)0x7fff001fefdc = t1233;
    *(uint8_t*)0x7fff001fefdb = t1234;
    *(uint8_t*)0x7fff001fefda = t1235;
    *(uint8_t*)0x7fff001fefd9 = t1236;
    *(uint64_t*)0x7fff001fefd8 = v20813;

    // 0x1403d059e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403d05a3;

    // 0x1403d05ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403d05af;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = t1237;

    // 0x14027bf49: cmp r8, 0x10
    *(bytes<0>*)<sym> = t414;

    // 0x14027bf60: cmp r8, 0x20
    *(bytes<0>*)<sym> = t1238;

    // 0x14027bfc9: cmp r11, rcx
    *(bytes<0>*)<sym> = t1239;

    // 0x14027c150: test cl, 0xf
    *(bytes<0>*)<sym> = t1240;

    // 0x14027c160: movups xmmword ptr [r11], xmm0
    *(uint8_t*)0x1017 = 0x0;
    *(uint8_t*)0x1016 = 0x0;
    *(uint8_t*)0x1015 = 0x0;
    *(uint8_t*)0x1014 = 0x0;
    *(uint8_t*)0x1013 = 0x0;
    *(uint8_t*)0x1012 = 0x0;
    *(uint8_t*)0x1011 = 0x0;
    *(uint8_t*)0x1010 = 0x0;
    *(uint128_t*)0x1008 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x100f = 0x0;
    *(uint8_t*)0x100e = 0x0;
    *(uint8_t*)0x100d = 0x0;
    *(uint8_t*)0x100c = 0x0;
    *(uint8_t*)0x100b = 0x0;
    *(uint8_t*)0x100a = 0x0;
    *(uint8_t*)0x1009 = 0x0;
    *(uint8_t*)0x1007 = 0x0;
    *(uint8_t*)0x1006 = 0x0;
    *(uint8_t*)0x1005 = 0x0;
    *(uint8_t*)0x1004 = 0x0;
    *(uint8_t*)0x1003 = 0x0;
    *(uint8_t*)0x1002 = 0x0;
    *(uint8_t*)0x1001 = 0x0;
    *(uint128_t*)0x1000 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xfff = 0x0;
    *(uint8_t*)0xffe = 0x0;
    *(uint8_t*)0xffd = 0x0;
    *(uint8_t*)0xffc = 0x0;
    *(uint8_t*)0xffb = 0x0;
    *(uint8_t*)0xffa = 0x0;
    *(uint8_t*)0xff9 = 0x0;
    *(uint8_t*)0xff8 = 0x0;
    *(uint8_t*)0xff7 = 0x0;
    *(uint8_t*)0xff6 = 0x0;
    *(uint8_t*)0xff5 = 0x0;
    *(uint8_t*)0xff4 = 0x0;
    *(uint8_t*)0xff3 = 0x0;
    *(uint8_t*)0xff2 = 0x0;
    *(uint8_t*)0xff1 = 0x0;
    *(uint128_t*)0xff0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xfef = 0x0;
    *(uint8_t*)0xfee = 0x0;
    *(uint8_t*)0xfed = 0x0;
    *(uint8_t*)0xfec = 0x0;
    *(uint8_t*)0xfeb = 0x0;
    *(uint8_t*)0xfea = 0x0;
    *(uint8_t*)0xfe9 = 0x0;
    *(uint8_t*)0xfe8 = 0x0;
    *(uint8_t*)0xfe7 = 0x0;
    *(uint8_t*)0xfe6 = 0x0;
    *(uint8_t*)0xfe5 = 0x0;
    *(uint8_t*)0xfe4 = 0x0;
    *(uint8_t*)0xfe3 = 0x0;
    *(uint8_t*)0xfe2 = 0x0;
    *(uint8_t*)0xfe1 = 0x0;
    *(uint128_t*)0xfe0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xfdf = 0x0;
    *(uint8_t*)0xfde = 0x0;
    *(uint8_t*)0xfdd = 0x0;
    *(uint8_t*)0xfdc = 0x0;
    *(uint8_t*)0xfdb = 0x0;
    *(uint8_t*)0xfda = 0x0;
    *(uint8_t*)0xfd9 = 0x0;
    *(uint8_t*)0xfd8 = 0x0;
    *(uint8_t*)0xfd7 = 0x0;
    *(uint8_t*)0xfd6 = 0x0;
    *(uint8_t*)0xfd5 = 0x0;
    *(uint8_t*)0xfd4 = 0x0;
    *(uint8_t*)0xfd3 = 0x0;
    *(uint8_t*)0xfd2 = 0x0;
    *(uint8_t*)0xfd1 = 0x0;
    *(uint128_t*)0xfd0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xfcf = 0x0;
    *(uint8_t*)0xfce = 0x0;
    *(uint8_t*)0xfcd = 0x0;
    *(uint8_t*)0xfcc = 0x0;
    *(uint8_t*)0xfcb = 0x0;
    *(uint8_t*)0xfca = 0x0;
    *(uint8_t*)0xfc9 = 0x0;
    *(uint8_t*)0xfc8 = 0x0;
    *(uint8_t*)0xfc7 = 0x0;
    *(uint8_t*)0xfc6 = 0x0;
    *(uint8_t*)0xfc5 = 0x0;
    *(uint8_t*)0xfc4 = 0x0;
    *(uint8_t*)0xfc3 = 0x0;
    *(uint8_t*)0xfc2 = 0x0;
    *(uint8_t*)0xfc1 = 0x0;
    *(uint128_t*)0xfc0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xfbf = 0x0;
    *(uint8_t*)0xfbe = 0x0;
    *(uint8_t*)0xfbd = 0x0;
    *(uint8_t*)0xfbc = 0x0;
    *(uint8_t*)0xfbb = 0x0;
    *(uint8_t*)0xfba = 0x0;
    *(uint8_t*)0xfb9 = 0x0;
    *(uint8_t*)0xfb8 = 0x0;
    *(uint8_t*)0xfb7 = 0x0;
    *(uint8_t*)0xfb6 = 0x0;
    *(uint8_t*)0xfb5 = 0x0;
    *(uint8_t*)0xfb4 = 0x0;
    *(uint8_t*)0xfb3 = 0x0;
    *(uint8_t*)0xfb2 = 0x0;
    *(uint8_t*)0xfb1 = 0x0;
    *(uint128_t*)0xfb0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xfaf = 0x0;
    *(uint8_t*)0xfae = 0x0;
    *(uint8_t*)0xfad = 0x0;
    *(uint8_t*)0xfac = 0x0;
    *(uint8_t*)0xfab = 0x0;
    *(uint8_t*)0xfaa = 0x0;
    *(uint8_t*)0xfa9 = 0x0;
    *(uint8_t*)0xfa8 = 0x0;
    *(uint8_t*)0xfa7 = 0x0;
    *(uint8_t*)0xfa6 = 0x0;
    *(uint8_t*)0xfa5 = 0x0;
    *(uint8_t*)0xfa4 = 0x0;
    *(uint8_t*)0xfa3 = 0x0;
    *(uint8_t*)0xfa2 = 0x0;
    *(uint8_t*)0xfa1 = 0x0;
    *(uint128_t*)0xfa0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xf9f = 0x0;
    *(uint8_t*)0xf9e = 0x0;
    *(uint8_t*)0xf9d = 0x0;
    *(uint8_t*)0xf9c = 0x0;
    *(uint8_t*)0xf9b = 0x0;
    *(uint8_t*)0xf9a = 0x0;
    *(uint8_t*)0xf99 = 0x0;
    *(uint8_t*)0xf98 = 0x0;
    *(uint8_t*)0xf97 = 0x0;
    *(uint8_t*)0xf96 = 0x0;
    *(uint8_t*)0xf95 = 0x0;
    *(uint8_t*)0xf94 = 0x0;
    *(uint8_t*)0xf93 = 0x0;
    *(uint8_t*)0xf92 = 0x0;
    *(uint8_t*)0xf91 = 0x0;
    *(uint128_t*)0xf90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xf8f = 0x0;
    *(uint8_t*)0xf8e = 0x0;
    *(uint8_t*)0xf8d = 0x0;
    *(uint8_t*)0xf8c = 0x0;
    *(uint8_t*)0xf8b = 0x0;
    *(uint8_t*)0xf8a = 0x0;
    *(uint8_t*)0xf89 = 0x0;
    *(uint8_t*)0xf88 = 0x0;
    *(uint8_t*)0xf87 = 0x0;
    *(uint8_t*)0xf86 = 0x0;
    *(uint8_t*)0xf85 = 0x0;
    *(uint8_t*)0xf84 = 0x0;
    *(uint8_t*)0xf83 = 0x0;
    *(uint8_t*)0xf82 = 0x0;
    *(uint8_t*)0xf81 = 0x0;
    *(uint128_t*)0xf80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xf7f = 0x0;
    *(uint8_t*)0xf7e = 0x0;
    *(uint8_t*)0xf7d = 0x0;
    *(uint8_t*)0xf7c = 0x0;
    *(uint8_t*)0xf7b = 0x0;
    *(uint8_t*)0xf7a = 0x0;
    *(uint8_t*)0xf79 = 0x0;
    *(uint8_t*)0xf78 = 0x0;
    *(uint8_t*)0xf77 = 0x0;
    *(uint8_t*)0xf76 = 0x0;
    *(uint8_t*)0xf75 = 0x0;
    *(uint8_t*)0xf74 = 0x0;
    *(uint8_t*)0xf73 = 0x0;
    *(uint8_t*)0xf72 = 0x0;
    *(uint8_t*)0xf71 = 0x0;
    *(uint128_t*)0xf70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xf6f = 0x0;
    *(uint8_t*)0xf6e = 0x0;
    *(uint8_t*)0xf6d = 0x0;
    *(uint8_t*)0xf6c = 0x0;
    *(uint8_t*)0xf6b = 0x0;
    *(uint8_t*)0xf6a = 0x0;
    *(uint8_t*)0xf69 = 0x0;
    *(uint8_t*)0xf68 = 0x0;
    *(uint8_t*)0xf67 = 0x0;
    *(uint8_t*)0xf66 = 0x0;
    *(uint8_t*)0xf65 = 0x0;
    *(uint8_t*)0xf64 = 0x0;
    *(uint8_t*)0xf63 = 0x0;
    *(uint8_t*)0xf62 = 0x0;
    *(uint8_t*)0xf61 = 0x0;
    *(uint128_t*)0xf60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xf5f = 0x0;
    *(uint8_t*)0xf5e = 0x0;
    *(uint8_t*)0xf5d = 0x0;
    *(uint8_t*)0xf5c = 0x0;
    *(uint8_t*)0xf5b = 0x0;
    *(uint8_t*)0xf5a = 0x0;
    *(uint8_t*)0xf59 = 0x0;
    *(uint8_t*)0xf58 = 0x0;
    *(uint8_t*)0xf57 = 0x0;
    *(uint8_t*)0xf56 = 0x0;
    *(uint8_t*)0xf55 = 0x0;
    *(uint8_t*)0xf54 = 0x0;
    *(uint8_t*)0xf53 = 0x0;
    *(uint8_t*)0xf52 = 0x0;
    *(uint8_t*)0xf51 = 0x0;
    *(uint128_t*)0xf50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xf4f = 0x0;
    *(uint8_t*)0xf4e = 0x0;
    *(uint8_t*)0xf4d = 0x0;
    *(uint8_t*)0xf4c = 0x0;
    *(uint8_t*)0xf4b = 0x0;
    *(uint8_t*)0xf4a = 0x0;
    *(uint8_t*)0xf49 = 0x0;
    *(uint8_t*)0xf48 = 0x0;
    *(uint8_t*)0xf47 = 0x0;
    *(uint8_t*)0xf46 = 0x0;
    *(uint8_t*)0xf45 = 0x0;
    *(uint8_t*)0xf44 = 0x0;
    *(uint8_t*)0xf43 = 0x0;
    *(uint8_t*)0xf42 = 0x0;
    *(uint8_t*)0xf41 = 0x0;
    *(uint128_t*)0xf40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xf3f = 0x0;
    *(uint8_t*)0xf3e = 0x0;
    *(uint8_t*)0xf3d = 0x0;
    *(uint8_t*)0xf3c = 0x0;
    *(uint8_t*)0xf3b = 0x0;
    *(uint8_t*)0xf3a = 0x0;
    *(uint8_t*)0xf39 = 0x0;
    *(uint8_t*)0xf38 = 0x0;
    *(uint8_t*)0xf37 = 0x0;
    *(uint8_t*)0xf36 = 0x0;
    *(uint8_t*)0xf35 = 0x0;
    *(uint8_t*)0xf34 = 0x0;
    *(uint8_t*)0xf33 = 0x0;
    *(uint8_t*)0xf32 = 0x0;
    *(uint8_t*)0xf31 = 0x0;
    *(uint128_t*)0xf30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xf2f = 0x0;
    *(uint8_t*)0xf2e = 0x0;
    *(uint8_t*)0xf2d = 0x0;
    *(uint8_t*)0xf2c = 0x0;
    *(uint8_t*)0xf2b = 0x0;
    *(uint8_t*)0xf2a = 0x0;
    *(uint8_t*)0xf29 = 0x0;
    *(uint8_t*)0xf28 = 0x0;
    *(uint8_t*)0xf27 = 0x0;
    *(uint8_t*)0xf26 = 0x0;
    *(uint8_t*)0xf25 = 0x0;
    *(uint8_t*)0xf24 = 0x0;
    *(uint8_t*)0xf23 = 0x0;
    *(uint8_t*)0xf22 = 0x0;
    *(uint8_t*)0xf21 = 0x0;
    *(uint128_t*)0xf20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xf1f = 0x0;
    *(uint8_t*)0xf1e = 0x0;
    *(uint8_t*)0xf1d = 0x0;
    *(uint8_t*)0xf1c = 0x0;
    *(uint8_t*)0xf1b = 0x0;
    *(uint8_t*)0xf1a = 0x0;
    *(uint8_t*)0xf19 = 0x0;
    *(uint8_t*)0xf18 = 0x0;
    *(uint8_t*)0xf17 = 0x0;
    *(uint8_t*)0xf16 = 0x0;
    *(uint8_t*)0xf15 = 0x0;
    *(uint8_t*)0xf14 = 0x0;
    *(uint8_t*)0xf13 = 0x0;
    *(uint8_t*)0xf12 = 0x0;
    *(uint8_t*)0xf11 = 0x0;
    *(uint128_t*)0xf10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xf0f = 0x0;
    *(uint8_t*)0xf0e = 0x0;
    *(uint8_t*)0xf0d = 0x0;
    *(uint8_t*)0xf0c = 0x0;
    *(uint8_t*)0xf0b = 0x0;
    *(uint8_t*)0xf0a = 0x0;
    *(uint8_t*)0xf09 = 0x0;
    *(uint8_t*)0xf08 = 0x0;
    *(uint8_t*)0xf07 = 0x0;
    *(uint8_t*)0xf06 = 0x0;
    *(uint8_t*)0xf05 = 0x0;
    *(uint8_t*)0xf04 = 0x0;
    *(uint8_t*)0xf03 = 0x0;
    *(uint8_t*)0xf02 = 0x0;
    *(uint8_t*)0xf01 = 0x0;
    *(uint128_t*)0xf00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xeff = 0x0;
    *(uint8_t*)0xefe = 0x0;
    *(uint8_t*)0xefd = 0x0;
    *(uint8_t*)0xefc = 0x0;
    *(uint8_t*)0xefb = 0x0;
    *(uint8_t*)0xefa = 0x0;
    *(uint8_t*)0xef9 = 0x0;
    *(uint8_t*)0xef8 = 0x0;
    *(uint8_t*)0xef7 = 0x0;
    *(uint8_t*)0xef6 = 0x0;
    *(uint8_t*)0xef5 = 0x0;
    *(uint8_t*)0xef4 = 0x0;
    *(uint8_t*)0xef3 = 0x0;
    *(uint8_t*)0xef2 = 0x0;
    *(uint8_t*)0xef1 = 0x0;
    *(uint128_t*)0xef0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xeef = 0x0;
    *(uint8_t*)0xeee = 0x0;
    *(uint8_t*)0xeed = 0x0;
    *(uint8_t*)0xeec = 0x0;
    *(uint8_t*)0xeeb = 0x0;
    *(uint8_t*)0xeea = 0x0;
    *(uint8_t*)0xee9 = 0x0;
    *(uint8_t*)0xee8 = 0x0;
    *(uint8_t*)0xee7 = 0x0;
    *(uint8_t*)0xee6 = 0x0;
    *(uint8_t*)0xee5 = 0x0;
    *(uint8_t*)0xee4 = 0x0;
    *(uint8_t*)0xee3 = 0x0;
    *(uint8_t*)0xee2 = 0x0;
    *(uint8_t*)0xee1 = 0x0;
    *(uint128_t*)0xee0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xedf = 0x0;
    *(uint8_t*)0xede = 0x0;
    *(uint8_t*)0xedd = 0x0;
    *(uint8_t*)0xedc = 0x0;
    *(uint8_t*)0xedb = 0x0;
    *(uint8_t*)0xeda = 0x0;
    *(uint8_t*)0xed9 = 0x0;
    *(uint8_t*)0xed8 = 0x0;
    *(uint8_t*)0xed7 = 0x0;
    *(uint8_t*)0xed6 = 0x0;
    *(uint8_t*)0xed5 = 0x0;
    *(uint8_t*)0xed4 = 0x0;
    *(uint8_t*)0xed3 = 0x0;
    *(uint8_t*)0xed2 = 0x0;
    *(uint8_t*)0xed1 = 0x0;
    *(uint128_t*)0xed0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xecf = 0x0;
    *(uint8_t*)0xece = 0x0;
    *(uint8_t*)0xecd = 0x0;
    *(uint8_t*)0xecc = 0x0;
    *(uint8_t*)0xecb = 0x0;
    *(uint8_t*)0xeca = 0x0;
    *(uint8_t*)0xec9 = 0x0;
    *(uint8_t*)0xec8 = 0x0;
    *(uint8_t*)0xec7 = 0x0;
    *(uint8_t*)0xec6 = 0x0;
    *(uint8_t*)0xec5 = 0x0;
    *(uint8_t*)0xec4 = 0x0;
    *(uint8_t*)0xec3 = 0x0;
    *(uint8_t*)0xec2 = 0x0;
    *(uint8_t*)0xec1 = 0x0;
    *(uint128_t*)0xec0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xebf = 0x0;
    *(uint8_t*)0xebe = 0x0;
    *(uint8_t*)0xebd = 0x0;
    *(uint8_t*)0xebc = 0x0;
    *(uint8_t*)0xebb = 0x0;
    *(uint8_t*)0xeba = 0x0;
    *(uint8_t*)0xeb9 = 0x0;
    *(uint8_t*)0xeb8 = 0x0;
    *(uint8_t*)0xeb7 = 0x0;
    *(uint8_t*)0xeb6 = 0x0;
    *(uint8_t*)0xeb5 = 0x0;
    *(uint8_t*)0xeb4 = 0x0;
    *(uint8_t*)0xeb3 = 0x0;
    *(uint8_t*)0xeb2 = 0x0;
    *(uint8_t*)0xeb1 = 0x0;
    *(uint128_t*)0xeb0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xeaf = 0x0;
    *(uint8_t*)0xeae = 0x0;
    *(uint8_t*)0xead = 0x0;
    *(uint8_t*)0xeac = 0x0;
    *(uint8_t*)0xeab = 0x0;
    *(uint8_t*)0xeaa = 0x0;
    *(uint8_t*)0xea9 = 0x0;
    *(uint8_t*)0xea8 = 0x0;
    *(uint8_t*)0xea7 = 0x0;
    *(uint8_t*)0xea6 = 0x0;
    *(uint8_t*)0xea5 = 0x0;
    *(uint8_t*)0xea4 = 0x0;
    *(uint8_t*)0xea3 = 0x0;
    *(uint8_t*)0xea2 = 0x0;
    *(uint8_t*)0xea1 = 0x0;
    *(uint128_t*)0xea0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xe9f = 0x0;
    *(uint8_t*)0xe9e = 0x0;
    *(uint8_t*)0xe9d = 0x0;
    *(uint8_t*)0xe9c = 0x0;
    *(uint8_t*)0xe9b = 0x0;
    *(uint8_t*)0xe9a = 0x0;
    *(uint8_t*)0xe99 = 0x0;
    *(uint8_t*)0xe98 = 0x0;
    *(uint8_t*)0xe97 = 0x0;
    *(uint8_t*)0xe96 = 0x0;
    *(uint8_t*)0xe95 = 0x0;
    *(uint8_t*)0xe94 = 0x0;
    *(uint8_t*)0xe93 = 0x0;
    *(uint8_t*)0xe92 = 0x0;
    *(uint8_t*)0xe91 = 0x0;
    *(uint128_t*)0xe90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xe8f = 0x0;
    *(uint8_t*)0xe8e = 0x0;
    *(uint8_t*)0xe8d = 0x0;
    *(uint8_t*)0xe8c = 0x0;
    *(uint8_t*)0xe8b = 0x0;
    *(uint8_t*)0xe8a = 0x0;
    *(uint8_t*)0xe89 = 0x0;
    *(uint8_t*)0xe88 = 0x0;
    *(uint8_t*)0xe87 = 0x0;
    *(uint8_t*)0xe86 = 0x0;
    *(uint8_t*)0xe85 = 0x0;
    *(uint8_t*)0xe84 = 0x0;
    *(uint8_t*)0xe83 = 0x0;
    *(uint8_t*)0xe82 = 0x0;
    *(uint8_t*)0xe81 = 0x0;
    *(uint128_t*)0xe80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xe7f = 0x0;
    *(uint8_t*)0xe7e = 0x0;
    *(uint8_t*)0xe7d = 0x0;
    *(uint8_t*)0xe7c = 0x0;
    *(uint8_t*)0xe7b = 0x0;
    *(uint8_t*)0xe7a = 0x0;
    *(uint8_t*)0xe79 = 0x0;
    *(uint8_t*)0xe78 = 0x0;
    *(uint8_t*)0xe77 = 0x0;
    *(uint8_t*)0xe76 = 0x0;
    *(uint8_t*)0xe75 = 0x0;
    *(uint8_t*)0xe74 = 0x0;
    *(uint8_t*)0xe73 = 0x0;
    *(uint8_t*)0xe72 = 0x0;
    *(uint8_t*)0xe71 = 0x0;
    *(uint128_t*)0xe70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xe6f = 0x0;
    *(uint8_t*)0xe6e = 0x0;
    *(uint8_t*)0xe6d = 0x0;
    *(uint8_t*)0xe6c = 0x0;
    *(uint8_t*)0xe6b = 0x0;
    *(uint8_t*)0xe6a = 0x0;
    *(uint8_t*)0xe69 = 0x0;
    *(uint8_t*)0xe68 = 0x0;
    *(uint8_t*)0xe67 = 0x0;
    *(uint8_t*)0xe66 = 0x0;
    *(uint8_t*)0xe65 = 0x0;
    *(uint8_t*)0xe64 = 0x0;
    *(uint8_t*)0xe63 = 0x0;
    *(uint8_t*)0xe62 = 0x0;
    *(uint8_t*)0xe61 = 0x0;
    *(uint128_t*)0xe60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xe5f = 0x0;
    *(uint8_t*)0xe5e = 0x0;
    *(uint8_t*)0xe5d = 0x0;
    *(uint8_t*)0xe5c = 0x0;
    *(uint8_t*)0xe5b = 0x0;
    *(uint8_t*)0xe5a = 0x0;
    *(uint8_t*)0xe59 = 0x0;
    *(uint8_t*)0xe58 = 0x0;
    *(uint8_t*)0xe57 = 0x0;
    *(uint8_t*)0xe56 = 0x0;
    *(uint8_t*)0xe55 = 0x0;
    *(uint8_t*)0xe54 = 0x0;
    *(uint8_t*)0xe53 = 0x0;
    *(uint8_t*)0xe52 = 0x0;
    *(uint8_t*)0xe51 = 0x0;
    *(uint128_t*)0xe50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xe4f = 0x0;
    *(uint8_t*)0xe4e = 0x0;
    *(uint8_t*)0xe4d = 0x0;
    *(uint8_t*)0xe4c = 0x0;
    *(uint8_t*)0xe4b = 0x0;
    *(uint8_t*)0xe4a = 0x0;
    *(uint8_t*)0xe49 = 0x0;
    *(uint8_t*)0xe48 = 0x0;
    *(uint8_t*)0xe47 = 0x0;
    *(uint8_t*)0xe46 = 0x0;
    *(uint8_t*)0xe45 = 0x0;
    *(uint8_t*)0xe44 = 0x0;
    *(uint8_t*)0xe43 = 0x0;
    *(uint8_t*)0xe42 = 0x0;
    *(uint8_t*)0xe41 = 0x0;
    *(uint128_t*)0xe40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xe3f = 0x0;
    *(uint8_t*)0xe3e = 0x0;
    *(uint8_t*)0xe3d = 0x0;
    *(uint8_t*)0xe3c = 0x0;
    *(uint8_t*)0xe3b = 0x0;
    *(uint8_t*)0xe3a = 0x0;
    *(uint8_t*)0xe39 = 0x0;
    *(uint8_t*)0xe38 = 0x0;
    *(uint8_t*)0xe37 = 0x0;
    *(uint8_t*)0xe36 = 0x0;
    *(uint8_t*)0xe35 = 0x0;
    *(uint8_t*)0xe34 = 0x0;
    *(uint8_t*)0xe33 = 0x0;
    *(uint8_t*)0xe32 = 0x0;
    *(uint8_t*)0xe31 = 0x0;
    *(uint128_t*)0xe30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xe2f = 0x0;
    *(uint8_t*)0xe2e = 0x0;
    *(uint8_t*)0xe2d = 0x0;
    *(uint8_t*)0xe2c = 0x0;
    *(uint8_t*)0xe2b = 0x0;
    *(uint8_t*)0xe2a = 0x0;
    *(uint8_t*)0xe29 = 0x0;
    *(uint8_t*)0xe28 = 0x0;
    *(uint8_t*)0xe27 = 0x0;
    *(uint8_t*)0xe26 = 0x0;
    *(uint8_t*)0xe25 = 0x0;
    *(uint8_t*)0xe24 = 0x0;
    *(uint8_t*)0xe23 = 0x0;
    *(uint8_t*)0xe22 = 0x0;
    *(uint8_t*)0xe21 = 0x0;
    *(uint128_t*)0xe20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xe1f = 0x0;
    *(uint8_t*)0xe1e = 0x0;
    *(uint8_t*)0xe1d = 0x0;
    *(uint8_t*)0xe1c = 0x0;
    *(uint8_t*)0xe1b = 0x0;
    *(uint8_t*)0xe1a = 0x0;
    *(uint8_t*)0xe19 = 0x0;
    *(uint8_t*)0xe18 = 0x0;
    *(uint8_t*)0xe17 = 0x0;
    *(uint8_t*)0xe16 = 0x0;
    *(uint8_t*)0xe15 = 0x0;
    *(uint8_t*)0xe14 = 0x0;
    *(uint8_t*)0xe13 = 0x0;
    *(uint8_t*)0xe12 = 0x0;
    *(uint8_t*)0xe11 = 0x0;
    *(uint128_t*)0xe10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xe0f = 0x0;
    *(uint8_t*)0xe0e = 0x0;
    *(uint8_t*)0xe0d = 0x0;
    *(uint8_t*)0xe0c = 0x0;
    *(uint8_t*)0xe0b = 0x0;
    *(uint8_t*)0xe0a = 0x0;
    *(uint8_t*)0xe09 = 0x0;
    *(uint8_t*)0xe08 = 0x0;
    *(uint8_t*)0xe07 = 0x0;
    *(uint8_t*)0xe06 = 0x0;
    *(uint8_t*)0xe05 = 0x0;
    *(uint8_t*)0xe04 = 0x0;
    *(uint8_t*)0xe03 = 0x0;
    *(uint8_t*)0xe02 = 0x0;
    *(uint8_t*)0xe01 = 0x0;
    *(uint128_t*)0xe00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xdff = 0x0;
    *(uint8_t*)0xdfe = 0x0;
    *(uint8_t*)0xdfd = 0x0;
    *(uint8_t*)0xdfc = 0x0;
    *(uint8_t*)0xdfb = 0x0;
    *(uint8_t*)0xdfa = 0x0;
    *(uint8_t*)0xdf9 = 0x0;
    *(uint8_t*)0xdf8 = 0x0;
    *(uint8_t*)0xdf7 = 0x0;
    *(uint8_t*)0xdf6 = 0x0;
    *(uint8_t*)0xdf5 = 0x0;
    *(uint8_t*)0xdf4 = 0x0;
    *(uint8_t*)0xdf3 = 0x0;
    *(uint8_t*)0xdf2 = 0x0;
    *(uint8_t*)0xdf1 = 0x0;
    *(uint128_t*)0xdf0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xdef = 0x0;
    *(uint8_t*)0xdee = 0x0;
    *(uint8_t*)0xded = 0x0;
    *(uint8_t*)0xdec = 0x0;
    *(uint8_t*)0xdeb = 0x0;
    *(uint8_t*)0xdea = 0x0;
    *(uint8_t*)0xde9 = 0x0;
    *(uint8_t*)0xde8 = 0x0;
    *(uint8_t*)0xde7 = 0x0;
    *(uint8_t*)0xde6 = 0x0;
    *(uint8_t*)0xde5 = 0x0;
    *(uint8_t*)0xde4 = 0x0;
    *(uint8_t*)0xde3 = 0x0;
    *(uint8_t*)0xde2 = 0x0;
    *(uint8_t*)0xde1 = 0x0;
    *(uint128_t*)0xde0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xddf = 0x0;
    *(uint8_t*)0xdde = 0x0;
    *(uint8_t*)0xddd = 0x0;
    *(uint8_t*)0xddc = 0x0;
    *(uint8_t*)0xddb = 0x0;
    *(uint8_t*)0xdda = 0x0;
    *(uint8_t*)0xdd9 = 0x0;
    *(uint8_t*)0xdd8 = 0x0;
    *(uint8_t*)0xdd7 = 0x0;
    *(uint8_t*)0xdd6 = 0x0;
    *(uint8_t*)0xdd5 = 0x0;
    *(uint8_t*)0xdd4 = 0x0;
    *(uint8_t*)0xdd3 = 0x0;
    *(uint8_t*)0xdd2 = 0x0;
    *(uint8_t*)0xdd1 = 0x0;
    *(uint128_t*)0xdd0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xdcf = 0x0;
    *(uint8_t*)0xdce = 0x0;
    *(uint8_t*)0xdcd = 0x0;
    *(uint8_t*)0xdcc = 0x0;
    *(uint8_t*)0xdcb = 0x0;
    *(uint8_t*)0xdca = 0x0;
    *(uint8_t*)0xdc9 = 0x0;
    *(uint8_t*)0xdc8 = 0x0;
    *(uint8_t*)0xdc7 = 0x0;
    *(uint8_t*)0xdc6 = 0x0;
    *(uint8_t*)0xdc5 = 0x0;
    *(uint8_t*)0xdc4 = 0x0;
    *(uint8_t*)0xdc3 = 0x0;
    *(uint8_t*)0xdc2 = 0x0;
    *(uint8_t*)0xdc1 = 0x0;
    *(uint128_t*)0xdc0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xdbf = 0x0;
    *(uint8_t*)0xdbe = 0x0;
    *(uint8_t*)0xdbd = 0x0;
    *(uint8_t*)0xdbc = 0x0;
    *(uint8_t*)0xdbb = 0x0;
    *(uint8_t*)0xdba = 0x0;
    *(uint8_t*)0xdb9 = 0x0;
    *(uint8_t*)0xdb8 = 0x0;
    *(uint8_t*)0xdb7 = 0x0;
    *(uint8_t*)0xdb6 = 0x0;
    *(uint8_t*)0xdb5 = 0x0;
    *(uint8_t*)0xdb4 = 0x0;
    *(uint8_t*)0xdb3 = 0x0;
    *(uint8_t*)0xdb2 = 0x0;
    *(uint8_t*)0xdb1 = 0x0;
    *(uint128_t*)0xdb0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xdaf = 0x0;
    *(uint8_t*)0xdae = 0x0;
    *(uint8_t*)0xdad = 0x0;
    *(uint8_t*)0xdac = 0x0;
    *(uint8_t*)0xdab = 0x0;
    *(uint8_t*)0xdaa = 0x0;
    *(uint8_t*)0xda9 = 0x0;
    *(uint8_t*)0xda8 = 0x0;
    *(uint8_t*)0xda7 = 0x0;
    *(uint8_t*)0xda6 = 0x0;
    *(uint8_t*)0xda5 = 0x0;
    *(uint8_t*)0xda4 = 0x0;
    *(uint8_t*)0xda3 = 0x0;
    *(uint8_t*)0xda2 = 0x0;
    *(uint8_t*)0xda1 = 0x0;
    *(uint128_t*)0xda0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xd9f = 0x0;
    *(uint8_t*)0xd9e = 0x0;
    *(uint8_t*)0xd9d = 0x0;
    *(uint8_t*)0xd9c = 0x0;
    *(uint8_t*)0xd9b = 0x0;
    *(uint8_t*)0xd9a = 0x0;
    *(uint8_t*)0xd99 = 0x0;
    *(uint8_t*)0xd98 = 0x0;
    *(uint8_t*)0xd97 = 0x0;
    *(uint8_t*)0xd96 = 0x0;
    *(uint8_t*)0xd95 = 0x0;
    *(uint8_t*)0xd94 = 0x0;
    *(uint8_t*)0xd93 = 0x0;
    *(uint8_t*)0xd92 = 0x0;
    *(uint8_t*)0xd91 = 0x0;
    *(uint128_t*)0xd90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xd8f = 0x0;
    *(uint8_t*)0xd8e = 0x0;
    *(uint8_t*)0xd8d = 0x0;
    *(uint8_t*)0xd8c = 0x0;
    *(uint8_t*)0xd8b = 0x0;
    *(uint8_t*)0xd8a = 0x0;
    *(uint8_t*)0xd89 = 0x0;
    *(uint8_t*)0xd88 = 0x0;
    *(uint8_t*)0xd87 = 0x0;
    *(uint8_t*)0xd86 = 0x0;
    *(uint8_t*)0xd85 = 0x0;
    *(uint8_t*)0xd84 = 0x0;
    *(uint8_t*)0xd83 = 0x0;
    *(uint8_t*)0xd82 = 0x0;
    *(uint8_t*)0xd81 = 0x0;
    *(uint128_t*)0xd80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xd7f = 0x0;
    *(uint8_t*)0xd7e = 0x0;
    *(uint8_t*)0xd7d = 0x0;
    *(uint8_t*)0xd7c = 0x0;
    *(uint8_t*)0xd7b = 0x0;
    *(uint8_t*)0xd7a = 0x0;
    *(uint8_t*)0xd79 = 0x0;
    *(uint8_t*)0xd78 = 0x0;
    *(uint8_t*)0xd77 = 0x0;
    *(uint8_t*)0xd76 = 0x0;
    *(uint8_t*)0xd75 = 0x0;
    *(uint8_t*)0xd74 = 0x0;
    *(uint8_t*)0xd73 = 0x0;
    *(uint8_t*)0xd72 = 0x0;
    *(uint8_t*)0xd71 = 0x0;
    *(uint128_t*)0xd70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xd6f = 0x0;
    *(uint8_t*)0xd6e = 0x0;
    *(uint8_t*)0xd6d = 0x0;
    *(uint8_t*)0xd6c = 0x0;
    *(uint8_t*)0xd6b = 0x0;
    *(uint8_t*)0xd6a = 0x0;
    *(uint8_t*)0xd69 = 0x0;
    *(uint8_t*)0xd68 = 0x0;
    *(uint8_t*)0xd67 = 0x0;
    *(uint8_t*)0xd66 = 0x0;
    *(uint8_t*)0xd65 = 0x0;
    *(uint8_t*)0xd64 = 0x0;
    *(uint8_t*)0xd63 = 0x0;
    *(uint8_t*)0xd62 = 0x0;
    *(uint8_t*)0xd61 = 0x0;
    *(uint128_t*)0xd60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xd5f = 0x0;
    *(uint8_t*)0xd5e = 0x0;
    *(uint8_t*)0xd5d = 0x0;
    *(uint8_t*)0xd5c = 0x0;
    *(uint8_t*)0xd5b = 0x0;
    *(uint8_t*)0xd5a = 0x0;
    *(uint8_t*)0xd59 = 0x0;
    *(uint8_t*)0xd58 = 0x0;
    *(uint8_t*)0xd57 = 0x0;
    *(uint8_t*)0xd56 = 0x0;
    *(uint8_t*)0xd55 = 0x0;
    *(uint8_t*)0xd54 = 0x0;
    *(uint8_t*)0xd53 = 0x0;
    *(uint8_t*)0xd52 = 0x0;
    *(uint8_t*)0xd51 = 0x0;
    *(uint128_t*)0xd50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xd4f = 0x0;
    *(uint8_t*)0xd4e = 0x0;
    *(uint8_t*)0xd4d = 0x0;
    *(uint8_t*)0xd4c = 0x0;
    *(uint8_t*)0xd4b = 0x0;
    *(uint8_t*)0xd4a = 0x0;
    *(uint8_t*)0xd49 = 0x0;
    *(uint8_t*)0xd48 = 0x0;
    *(uint8_t*)0xd47 = 0x0;
    *(uint8_t*)0xd46 = 0x0;
    *(uint8_t*)0xd45 = 0x0;
    *(uint8_t*)0xd44 = 0x0;
    *(uint8_t*)0xd43 = 0x0;
    *(uint8_t*)0xd42 = 0x0;
    *(uint8_t*)0xd41 = 0x0;
    *(uint128_t*)0xd40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xd3f = 0x0;
    *(uint8_t*)0xd3e = 0x0;
    *(uint8_t*)0xd3d = 0x0;
    *(uint8_t*)0xd3c = 0x0;
    *(uint8_t*)0xd3b = 0x0;
    *(uint8_t*)0xd3a = 0x0;
    *(uint8_t*)0xd39 = 0x0;
    *(uint8_t*)0xd38 = 0x0;
    *(uint8_t*)0xd37 = 0x0;
    *(uint8_t*)0xd36 = 0x0;
    *(uint8_t*)0xd35 = 0x0;
    *(uint8_t*)0xd34 = 0x0;
    *(uint8_t*)0xd33 = 0x0;
    *(uint8_t*)0xd32 = 0x0;
    *(uint8_t*)0xd31 = 0x0;
    *(uint128_t*)0xd30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xd2f = 0x0;
    *(uint8_t*)0xd2e = 0x0;
    *(uint8_t*)0xd2d = 0x0;
    *(uint8_t*)0xd2c = 0x0;
    *(uint8_t*)0xd2b = 0x0;
    *(uint8_t*)0xd2a = 0x0;
    *(uint8_t*)0xd29 = 0x0;
    *(uint8_t*)0xd28 = 0x0;
    *(uint8_t*)0xd27 = 0x0;
    *(uint8_t*)0xd26 = 0x0;
    *(uint8_t*)0xd25 = 0x0;
    *(uint8_t*)0xd24 = 0x0;
    *(uint8_t*)0xd23 = 0x0;
    *(uint8_t*)0xd22 = 0x0;
    *(uint8_t*)0xd21 = 0x0;
    *(uint128_t*)0xd20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xd1f = 0x0;
    *(uint8_t*)0xd1e = 0x0;
    *(uint8_t*)0xd1d = 0x0;
    *(uint8_t*)0xd1c = 0x0;
    *(uint8_t*)0xd1b = 0x0;
    *(uint8_t*)0xd1a = 0x0;
    *(uint8_t*)0xd19 = 0x0;
    *(uint8_t*)0xd18 = 0x0;
    *(uint8_t*)0xd17 = 0x0;
    *(uint8_t*)0xd16 = 0x0;
    *(uint8_t*)0xd15 = 0x0;
    *(uint8_t*)0xd14 = 0x0;
    *(uint8_t*)0xd13 = 0x0;
    *(uint8_t*)0xd12 = 0x0;
    *(uint8_t*)0xd11 = 0x0;
    *(uint128_t*)0xd10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xd0f = 0x0;
    *(uint8_t*)0xd0e = 0x0;
    *(uint8_t*)0xd0d = 0x0;
    *(uint8_t*)0xd0c = 0x0;
    *(uint8_t*)0xd0b = 0x0;
    *(uint8_t*)0xd0a = 0x0;
    *(uint8_t*)0xd09 = 0x0;
    *(uint8_t*)0xd08 = 0x0;
    *(uint8_t*)0xd07 = 0x0;
    *(uint8_t*)0xd06 = 0x0;
    *(uint8_t*)0xd05 = 0x0;
    *(uint8_t*)0xd04 = 0x0;
    *(uint8_t*)0xd03 = 0x0;
    *(uint8_t*)0xd02 = 0x0;
    *(uint8_t*)0xd01 = 0x0;
    *(uint128_t*)0xd00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xcff = 0x0;
    *(uint8_t*)0xcfe = 0x0;
    *(uint8_t*)0xcfd = 0x0;
    *(uint8_t*)0xcfc = 0x0;
    *(uint8_t*)0xcfb = 0x0;
    *(uint8_t*)0xcfa = 0x0;
    *(uint8_t*)0xcf9 = 0x0;
    *(uint8_t*)0xcf8 = 0x0;
    *(uint8_t*)0xcf7 = 0x0;
    *(uint8_t*)0xcf6 = 0x0;
    *(uint8_t*)0xcf5 = 0x0;
    *(uint8_t*)0xcf4 = 0x0;
    *(uint8_t*)0xcf3 = 0x0;
    *(uint8_t*)0xcf2 = 0x0;
    *(uint8_t*)0xcf1 = 0x0;
    *(uint128_t*)0xcf0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xcef = 0x0;
    *(uint8_t*)0xcee = 0x0;
    *(uint8_t*)0xced = 0x0;
    *(uint8_t*)0xcec = 0x0;
    *(uint8_t*)0xceb = 0x0;
    *(uint8_t*)0xcea = 0x0;
    *(uint8_t*)0xce9 = 0x0;
    *(uint8_t*)0xce8 = 0x0;
    *(uint8_t*)0xce7 = 0x0;
    *(uint8_t*)0xce6 = 0x0;
    *(uint8_t*)0xce5 = 0x0;
    *(uint8_t*)0xce4 = 0x0;
    *(uint8_t*)0xce3 = 0x0;
    *(uint8_t*)0xce2 = 0x0;
    *(uint8_t*)0xce1 = 0x0;
    *(uint128_t*)0xce0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xcdf = 0x0;
    *(uint8_t*)0xcde = 0x0;
    *(uint8_t*)0xcdd = 0x0;
    *(uint8_t*)0xcdc = 0x0;
    *(uint8_t*)0xcdb = 0x0;
    *(uint8_t*)0xcda = 0x0;
    *(uint8_t*)0xcd9 = 0x0;
    *(uint8_t*)0xcd8 = 0x0;
    *(uint8_t*)0xcd7 = 0x0;
    *(uint8_t*)0xcd6 = 0x0;
    *(uint8_t*)0xcd5 = 0x0;
    *(uint8_t*)0xcd4 = 0x0;
    *(uint8_t*)0xcd3 = 0x0;
    *(uint8_t*)0xcd2 = 0x0;
    *(uint8_t*)0xcd1 = 0x0;
    *(uint128_t*)0xcd0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xccf = 0x0;
    *(uint8_t*)0xcce = 0x0;
    *(uint8_t*)0xccd = 0x0;
    *(uint8_t*)0xccc = 0x0;
    *(uint8_t*)0xccb = 0x0;
    *(uint8_t*)0xcca = 0x0;
    *(uint8_t*)0xcc9 = 0x0;
    *(uint8_t*)0xcc8 = 0x0;
    *(uint8_t*)0xcc7 = 0x0;
    *(uint8_t*)0xcc6 = 0x0;
    *(uint8_t*)0xcc5 = 0x0;
    *(uint8_t*)0xcc4 = 0x0;
    *(uint8_t*)0xcc3 = 0x0;
    *(uint8_t*)0xcc2 = 0x0;
    *(uint8_t*)0xcc1 = 0x0;
    *(uint128_t*)0xcc0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xcbf = 0x0;
    *(uint8_t*)0xcbe = 0x0;
    *(uint8_t*)0xcbd = 0x0;
    *(uint8_t*)0xcbc = 0x0;
    *(uint8_t*)0xcbb = 0x0;
    *(uint8_t*)0xcba = 0x0;
    *(uint8_t*)0xcb9 = 0x0;
    *(uint8_t*)0xcb8 = 0x0;
    *(uint8_t*)0xcb7 = 0x0;
    *(uint8_t*)0xcb6 = 0x0;
    *(uint8_t*)0xcb5 = 0x0;
    *(uint8_t*)0xcb4 = 0x0;
    *(uint8_t*)0xcb3 = 0x0;
    *(uint8_t*)0xcb2 = 0x0;
    *(uint8_t*)0xcb1 = 0x0;
    *(uint128_t*)0xcb0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xcaf = 0x0;
    *(uint8_t*)0xcae = 0x0;
    *(uint8_t*)0xcad = 0x0;
    *(uint8_t*)0xcac = 0x0;
    *(uint8_t*)0xcab = 0x0;
    *(uint8_t*)0xcaa = 0x0;
    *(uint8_t*)0xca9 = 0x0;
    *(uint8_t*)0xca8 = 0x0;
    *(uint8_t*)0xca7 = 0x0;
    *(uint8_t*)0xca6 = 0x0;
    *(uint8_t*)0xca5 = 0x0;
    *(uint8_t*)0xca4 = 0x0;
    *(uint8_t*)0xca3 = 0x0;
    *(uint8_t*)0xca2 = 0x0;
    *(uint8_t*)0xca1 = 0x0;
    *(uint128_t*)0xca0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xc9f = 0x0;
    *(uint8_t*)0xc9e = 0x0;
    *(uint8_t*)0xc9d = 0x0;
    *(uint8_t*)0xc9c = 0x0;
    *(uint8_t*)0xc9b = 0x0;
    *(uint8_t*)0xc9a = 0x0;
    *(uint8_t*)0xc99 = 0x0;
    *(uint8_t*)0xc98 = 0x0;
    *(uint8_t*)0xc97 = 0x0;
    *(uint8_t*)0xc96 = 0x0;
    *(uint8_t*)0xc95 = 0x0;
    *(uint8_t*)0xc94 = 0x0;
    *(uint8_t*)0xc93 = 0x0;
    *(uint8_t*)0xc92 = 0x0;
    *(uint8_t*)0xc91 = 0x0;
    *(uint128_t*)0xc90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xc8f = 0x0;
    *(uint8_t*)0xc8e = 0x0;
    *(uint8_t*)0xc8d = 0x0;
    *(uint8_t*)0xc8c = 0x0;
    *(uint8_t*)0xc8b = 0x0;
    *(uint8_t*)0xc8a = 0x0;
    *(uint8_t*)0xc89 = 0x0;
    *(uint8_t*)0xc88 = 0x0;
    *(uint8_t*)0xc87 = 0x0;
    *(uint8_t*)0xc86 = 0x0;
    *(uint8_t*)0xc85 = 0x0;
    *(uint8_t*)0xc84 = 0x0;
    *(uint8_t*)0xc83 = 0x0;
    *(uint8_t*)0xc82 = 0x0;
    *(uint8_t*)0xc81 = 0x0;
    *(uint128_t*)0xc80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xc7f = 0x0;
    *(uint8_t*)0xc7e = 0x0;
    *(uint8_t*)0xc7d = 0x0;
    *(uint8_t*)0xc7c = 0x0;
    *(uint8_t*)0xc7b = 0x0;
    *(uint8_t*)0xc7a = 0x0;
    *(uint8_t*)0xc79 = 0x0;
    *(uint8_t*)0xc78 = 0x0;
    *(uint8_t*)0xc77 = 0x0;
    *(uint8_t*)0xc76 = 0x0;
    *(uint8_t*)0xc75 = 0x0;
    *(uint8_t*)0xc74 = 0x0;
    *(uint8_t*)0xc73 = 0x0;
    *(uint8_t*)0xc72 = 0x0;
    *(uint8_t*)0xc71 = 0x0;
    *(uint128_t*)0xc70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xc6f = 0x0;
    *(uint8_t*)0xc6e = 0x0;
    *(uint8_t*)0xc6d = 0x0;
    *(uint8_t*)0xc6c = 0x0;
    *(uint8_t*)0xc6b = 0x0;
    *(uint8_t*)0xc6a = 0x0;
    *(uint8_t*)0xc69 = 0x0;
    *(uint8_t*)0xc68 = 0x0;
    *(uint8_t*)0xc67 = 0x0;
    *(uint8_t*)0xc66 = 0x0;
    *(uint8_t*)0xc65 = 0x0;
    *(uint8_t*)0xc64 = 0x0;
    *(uint8_t*)0xc63 = 0x0;
    *(uint8_t*)0xc62 = 0x0;
    *(uint8_t*)0xc61 = 0x0;
    *(uint128_t*)0xc60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xc5f = 0x0;
    *(uint8_t*)0xc5e = 0x0;
    *(uint8_t*)0xc5d = 0x0;
    *(uint8_t*)0xc5c = 0x0;
    *(uint8_t*)0xc5b = 0x0;
    *(uint8_t*)0xc5a = 0x0;
    *(uint8_t*)0xc59 = 0x0;
    *(uint8_t*)0xc58 = 0x0;
    *(uint8_t*)0xc57 = 0x0;
    *(uint8_t*)0xc56 = 0x0;
    *(uint8_t*)0xc55 = 0x0;
    *(uint8_t*)0xc54 = 0x0;
    *(uint8_t*)0xc53 = 0x0;
    *(uint8_t*)0xc52 = 0x0;
    *(uint8_t*)0xc51 = 0x0;
    *(uint128_t*)0xc50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xc4f = 0x0;
    *(uint8_t*)0xc4e = 0x0;
    *(uint8_t*)0xc4d = 0x0;
    *(uint8_t*)0xc4c = 0x0;
    *(uint8_t*)0xc4b = 0x0;
    *(uint8_t*)0xc4a = 0x0;
    *(uint8_t*)0xc49 = 0x0;
    *(uint8_t*)0xc48 = 0x0;
    *(uint8_t*)0xc47 = 0x0;
    *(uint8_t*)0xc46 = 0x0;
    *(uint8_t*)0xc45 = 0x0;
    *(uint8_t*)0xc44 = 0x0;
    *(uint8_t*)0xc43 = 0x0;
    *(uint8_t*)0xc42 = 0x0;
    *(uint8_t*)0xc41 = 0x0;
    *(uint128_t*)0xc40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xc3f = 0x0;
    *(uint8_t*)0xc3e = 0x0;
    *(uint8_t*)0xc3d = 0x0;
    *(uint8_t*)0xc3c = 0x0;
    *(uint8_t*)0xc3b = 0x0;
    *(uint8_t*)0xc3a = 0x0;
    *(uint8_t*)0xc39 = 0x0;
    *(uint8_t*)0xc38 = 0x0;
    *(uint8_t*)0xc37 = 0x0;
    *(uint8_t*)0xc36 = 0x0;
    *(uint8_t*)0xc35 = 0x0;
    *(uint8_t*)0xc34 = 0x0;
    *(uint8_t*)0xc33 = 0x0;
    *(uint8_t*)0xc32 = 0x0;
    *(uint8_t*)0xc31 = 0x0;
    *(uint128_t*)0xc30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xc2f = 0x0;
    *(uint8_t*)0xc2e = 0x0;
    *(uint8_t*)0xc2d = 0x0;
    *(uint8_t*)0xc2c = 0x0;
    *(uint8_t*)0xc2b = 0x0;
    *(uint8_t*)0xc2a = 0x0;
    *(uint8_t*)0xc29 = 0x0;
    *(uint8_t*)0xc28 = 0x0;
    *(uint8_t*)0xc27 = 0x0;
    *(uint8_t*)0xc26 = 0x0;
    *(uint8_t*)0xc25 = 0x0;
    *(uint8_t*)0xc24 = 0x0;
    *(uint8_t*)0xc23 = 0x0;
    *(uint8_t*)0xc22 = 0x0;
    *(uint8_t*)0xc21 = 0x0;
    *(uint128_t*)0xc20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xc1f = 0x0;
    *(uint8_t*)0xc1e = 0x0;
    *(uint8_t*)0xc1d = 0x0;
    *(uint8_t*)0xc1c = 0x0;
    *(uint8_t*)0xc1b = 0x0;
    *(uint8_t*)0xc1a = 0x0;
    *(uint8_t*)0xc19 = 0x0;
    *(uint8_t*)0xc18 = 0x0;
    *(uint8_t*)0xc17 = 0x0;
    *(uint8_t*)0xc16 = 0x0;
    *(uint8_t*)0xc15 = 0x0;
    *(uint8_t*)0xc14 = 0x0;
    *(uint8_t*)0xc13 = 0x0;
    *(uint8_t*)0xc12 = 0x0;
    *(uint8_t*)0xc11 = 0x0;
    *(uint128_t*)0xc10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xc0f = 0x0;
    *(uint8_t*)0xc0e = 0x0;
    *(uint8_t*)0xc0d = 0x0;
    *(uint8_t*)0xc0c = 0x0;
    *(uint8_t*)0xc0b = 0x0;
    *(uint8_t*)0xc0a = 0x0;
    *(uint8_t*)0xc09 = 0x0;
    *(uint8_t*)0xc08 = 0x0;
    *(uint8_t*)0xc07 = 0x0;
    *(uint8_t*)0xc06 = 0x0;
    *(uint8_t*)0xc05 = 0x0;
    *(uint8_t*)0xc04 = 0x0;
    *(uint8_t*)0xc03 = 0x0;
    *(uint8_t*)0xc02 = 0x0;
    *(uint8_t*)0xc01 = 0x0;
    *(uint128_t*)0xc00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xbff = 0x0;
    *(uint8_t*)0xbfe = 0x0;
    *(uint8_t*)0xbfd = 0x0;
    *(uint8_t*)0xbfc = 0x0;
    *(uint8_t*)0xbfb = 0x0;
    *(uint8_t*)0xbfa = 0x0;
    *(uint8_t*)0xbf9 = 0x0;
    *(uint8_t*)0xbf8 = 0x0;
    *(uint8_t*)0xbf7 = 0x0;
    *(uint8_t*)0xbf6 = 0x0;
    *(uint8_t*)0xbf5 = 0x0;
    *(uint8_t*)0xbf4 = 0x0;
    *(uint8_t*)0xbf3 = 0x0;
    *(uint8_t*)0xbf2 = 0x0;
    *(uint8_t*)0xbf1 = 0x0;
    *(uint128_t*)0xbf0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xbef = 0x0;
    *(uint8_t*)0xbee = 0x0;
    *(uint8_t*)0xbed = 0x0;
    *(uint8_t*)0xbec = 0x0;
    *(uint8_t*)0xbeb = 0x0;
    *(uint8_t*)0xbea = 0x0;
    *(uint8_t*)0xbe9 = 0x0;
    *(uint8_t*)0xbe8 = 0x0;
    *(uint8_t*)0xbe7 = 0x0;
    *(uint8_t*)0xbe6 = 0x0;
    *(uint8_t*)0xbe5 = 0x0;
    *(uint8_t*)0xbe4 = 0x0;
    *(uint8_t*)0xbe3 = 0x0;
    *(uint8_t*)0xbe2 = 0x0;
    *(uint8_t*)0xbe1 = 0x0;
    *(uint128_t*)0xbe0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xbdf = 0x0;
    *(uint8_t*)0xbde = 0x0;
    *(uint8_t*)0xbdd = 0x0;
    *(uint8_t*)0xbdc = 0x0;
    *(uint8_t*)0xbdb = 0x0;
    *(uint8_t*)0xbda = 0x0;
    *(uint8_t*)0xbd9 = 0x0;
    *(uint8_t*)0xbd8 = 0x0;
    *(uint8_t*)0xbd7 = 0x0;
    *(uint8_t*)0xbd6 = 0x0;
    *(uint8_t*)0xbd5 = 0x0;
    *(uint8_t*)0xbd4 = 0x0;
    *(uint8_t*)0xbd3 = 0x0;
    *(uint8_t*)0xbd2 = 0x0;
    *(uint8_t*)0xbd1 = 0x0;
    *(uint128_t*)0xbd0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xbcf = 0x0;
    *(uint8_t*)0xbce = 0x0;
    *(uint8_t*)0xbcd = 0x0;
    *(uint8_t*)0xbcc = 0x0;
    *(uint8_t*)0xbcb = 0x0;
    *(uint8_t*)0xbca = 0x0;
    *(uint8_t*)0xbc9 = 0x0;
    *(uint8_t*)0xbc8 = 0x0;
    *(uint8_t*)0xbc7 = 0x0;
    *(uint8_t*)0xbc6 = 0x0;
    *(uint8_t*)0xbc5 = 0x0;
    *(uint8_t*)0xbc4 = 0x0;
    *(uint8_t*)0xbc3 = 0x0;
    *(uint8_t*)0xbc2 = 0x0;
    *(uint8_t*)0xbc1 = 0x0;
    *(uint128_t*)0xbc0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xbbf = 0x0;
    *(uint8_t*)0xbbe = 0x0;
    *(uint8_t*)0xbbd = 0x0;
    *(uint8_t*)0xbbc = 0x0;
    *(uint8_t*)0xbbb = 0x0;
    *(uint8_t*)0xbba = 0x0;
    *(uint8_t*)0xbb9 = 0x0;
    *(uint8_t*)0xbb8 = 0x0;
    *(uint8_t*)0xbb7 = 0x0;
    *(uint8_t*)0xbb6 = 0x0;
    *(uint8_t*)0xbb5 = 0x0;
    *(uint8_t*)0xbb4 = 0x0;
    *(uint8_t*)0xbb3 = 0x0;
    *(uint8_t*)0xbb2 = 0x0;
    *(uint8_t*)0xbb1 = 0x0;
    *(uint128_t*)0xbb0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xbaf = 0x0;
    *(uint8_t*)0xbae = 0x0;
    *(uint8_t*)0xbad = 0x0;
    *(uint8_t*)0xbac = 0x0;
    *(uint8_t*)0xbab = 0x0;
    *(uint8_t*)0xbaa = 0x0;
    *(uint8_t*)0xba9 = 0x0;
    *(uint8_t*)0xba8 = 0x0;
    *(uint8_t*)0xba7 = 0x0;
    *(uint8_t*)0xba6 = 0x0;
    *(uint8_t*)0xba5 = 0x0;
    *(uint8_t*)0xba4 = 0x0;
    *(uint8_t*)0xba3 = 0x0;
    *(uint8_t*)0xba2 = 0x0;
    *(uint8_t*)0xba1 = 0x0;
    *(uint128_t*)0xba0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xb9f = 0x0;
    *(uint8_t*)0xb9e = 0x0;
    *(uint8_t*)0xb9d = 0x0;
    *(uint8_t*)0xb9c = 0x0;
    *(uint8_t*)0xb9b = 0x0;
    *(uint8_t*)0xb9a = 0x0;
    *(uint8_t*)0xb99 = 0x0;
    *(uint8_t*)0xb98 = 0x0;
    *(uint8_t*)0xb97 = 0x0;
    *(uint8_t*)0xb96 = 0x0;
    *(uint8_t*)0xb95 = 0x0;
    *(uint8_t*)0xb94 = 0x0;
    *(uint8_t*)0xb93 = 0x0;
    *(uint8_t*)0xb92 = 0x0;
    *(uint8_t*)0xb91 = 0x0;
    *(uint128_t*)0xb90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xb8f = 0x0;
    *(uint8_t*)0xb8e = 0x0;
    *(uint8_t*)0xb8d = 0x0;
    *(uint8_t*)0xb8c = 0x0;
    *(uint8_t*)0xb8b = 0x0;
    *(uint8_t*)0xb8a = 0x0;
    *(uint8_t*)0xb89 = 0x0;
    *(uint8_t*)0xb88 = 0x0;
    *(uint8_t*)0xb87 = 0x0;
    *(uint8_t*)0xb86 = 0x0;
    *(uint8_t*)0xb85 = 0x0;
    *(uint8_t*)0xb84 = 0x0;
    *(uint8_t*)0xb83 = 0x0;
    *(uint8_t*)0xb82 = 0x0;
    *(uint8_t*)0xb81 = 0x0;
    *(uint128_t*)0xb80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xb7f = 0x0;
    *(uint8_t*)0xb7e = 0x0;
    *(uint8_t*)0xb7d = 0x0;
    *(uint8_t*)0xb7c = 0x0;
    *(uint8_t*)0xb7b = 0x0;
    *(uint8_t*)0xb7a = 0x0;
    *(uint8_t*)0xb79 = 0x0;
    *(uint8_t*)0xb78 = 0x0;
    *(uint8_t*)0xb77 = 0x0;
    *(uint8_t*)0xb76 = 0x0;
    *(uint8_t*)0xb75 = 0x0;
    *(uint8_t*)0xb74 = 0x0;
    *(uint8_t*)0xb73 = 0x0;
    *(uint8_t*)0xb72 = 0x0;
    *(uint8_t*)0xb71 = 0x0;
    *(uint128_t*)0xb70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xb6f = 0x0;
    *(uint8_t*)0xb6e = 0x0;
    *(uint8_t*)0xb6d = 0x0;
    *(uint8_t*)0xb6c = 0x0;
    *(uint8_t*)0xb6b = 0x0;
    *(uint8_t*)0xb6a = 0x0;
    *(uint8_t*)0xb69 = 0x0;
    *(uint8_t*)0xb68 = 0x0;
    *(uint8_t*)0xb67 = 0x0;
    *(uint8_t*)0xb66 = 0x0;
    *(uint8_t*)0xb65 = 0x0;
    *(uint8_t*)0xb64 = 0x0;
    *(uint8_t*)0xb63 = 0x0;
    *(uint8_t*)0xb62 = 0x0;
    *(uint8_t*)0xb61 = 0x0;
    *(uint128_t*)0xb60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xb5f = 0x0;
    *(uint8_t*)0xb5e = 0x0;
    *(uint8_t*)0xb5d = 0x0;
    *(uint8_t*)0xb5c = 0x0;
    *(uint8_t*)0xb5b = 0x0;
    *(uint8_t*)0xb5a = 0x0;
    *(uint8_t*)0xb59 = 0x0;
    *(uint8_t*)0xb58 = 0x0;
    *(uint8_t*)0xb57 = 0x0;
    *(uint8_t*)0xb56 = 0x0;
    *(uint8_t*)0xb55 = 0x0;
    *(uint8_t*)0xb54 = 0x0;
    *(uint8_t*)0xb53 = 0x0;
    *(uint8_t*)0xb52 = 0x0;
    *(uint8_t*)0xb51 = 0x0;
    *(uint128_t*)0xb50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xb4f = 0x0;
    *(uint8_t*)0xb4e = 0x0;
    *(uint8_t*)0xb4d = 0x0;
    *(uint8_t*)0xb4c = 0x0;
    *(uint8_t*)0xb4b = 0x0;
    *(uint8_t*)0xb4a = 0x0;
    *(uint8_t*)0xb49 = 0x0;
    *(uint8_t*)0xb48 = 0x0;
    *(uint8_t*)0xb47 = 0x0;
    *(uint8_t*)0xb46 = 0x0;
    *(uint8_t*)0xb45 = 0x0;
    *(uint8_t*)0xb44 = 0x0;
    *(uint8_t*)0xb43 = 0x0;
    *(uint8_t*)0xb42 = 0x0;
    *(uint8_t*)0xb41 = 0x0;
    *(uint128_t*)0xb40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xb3f = 0x0;
    *(uint8_t*)0xb3e = 0x0;
    *(uint8_t*)0xb3d = 0x0;
    *(uint8_t*)0xb3c = 0x0;
    *(uint8_t*)0xb3b = 0x0;
    *(uint8_t*)0xb3a = 0x0;
    *(uint8_t*)0xb39 = 0x0;
    *(uint8_t*)0xb38 = 0x0;
    *(uint8_t*)0xb37 = 0x0;
    *(uint8_t*)0xb36 = 0x0;
    *(uint8_t*)0xb35 = 0x0;
    *(uint8_t*)0xb34 = 0x0;
    *(uint8_t*)0xb33 = 0x0;
    *(uint8_t*)0xb32 = 0x0;
    *(uint8_t*)0xb31 = 0x0;
    *(uint128_t*)0xb30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xb2f = 0x0;
    *(uint8_t*)0xb2e = 0x0;
    *(uint8_t*)0xb2d = 0x0;
    *(uint8_t*)0xb2c = 0x0;
    *(uint8_t*)0xb2b = 0x0;
    *(uint8_t*)0xb2a = 0x0;
    *(uint8_t*)0xb29 = 0x0;
    *(uint8_t*)0xb28 = 0x0;
    *(uint8_t*)0xb27 = 0x0;
    *(uint8_t*)0xb26 = 0x0;
    *(uint8_t*)0xb25 = 0x0;
    *(uint8_t*)0xb24 = 0x0;
    *(uint8_t*)0xb23 = 0x0;
    *(uint8_t*)0xb22 = 0x0;
    *(uint8_t*)0xb21 = 0x0;
    *(uint128_t*)0xb20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xb1f = 0x0;
    *(uint8_t*)0xb1e = 0x0;
    *(uint8_t*)0xb1d = 0x0;
    *(uint8_t*)0xb1c = 0x0;
    *(uint8_t*)0xb1b = 0x0;
    *(uint8_t*)0xb1a = 0x0;
    *(uint8_t*)0xb19 = 0x0;
    *(uint8_t*)0xb18 = 0x0;
    *(uint8_t*)0xb17 = 0x0;
    *(uint8_t*)0xb16 = 0x0;
    *(uint8_t*)0xb15 = 0x0;
    *(uint8_t*)0xb14 = 0x0;
    *(uint8_t*)0xb13 = 0x0;
    *(uint8_t*)0xb12 = 0x0;
    *(uint8_t*)0xb11 = 0x0;
    *(uint128_t*)0xb10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xb0f = 0x0;
    *(uint8_t*)0xb0e = 0x0;
    *(uint8_t*)0xb0d = 0x0;
    *(uint8_t*)0xb0c = 0x0;
    *(uint8_t*)0xb0b = 0x0;
    *(uint8_t*)0xb0a = 0x0;
    *(uint8_t*)0xb09 = 0x0;
    *(uint8_t*)0xb08 = 0x0;
    *(uint8_t*)0xb07 = 0x0;
    *(uint8_t*)0xb06 = 0x0;
    *(uint8_t*)0xb05 = 0x0;
    *(uint8_t*)0xb04 = 0x0;
    *(uint8_t*)0xb03 = 0x0;
    *(uint8_t*)0xb02 = 0x0;
    *(uint8_t*)0xb01 = 0x0;
    *(uint128_t*)0xb00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xaff = 0x0;
    *(uint8_t*)0xafe = 0x0;
    *(uint8_t*)0xafd = 0x0;
    *(uint8_t*)0xafc = 0x0;
    *(uint8_t*)0xafb = 0x0;
    *(uint8_t*)0xafa = 0x0;
    *(uint8_t*)0xaf9 = 0x0;
    *(uint8_t*)0xaf8 = 0x0;
    *(uint8_t*)0xaf7 = 0x0;
    *(uint8_t*)0xaf6 = 0x0;
    *(uint8_t*)0xaf5 = 0x0;
    *(uint8_t*)0xaf4 = 0x0;
    *(uint8_t*)0xaf3 = 0x0;
    *(uint8_t*)0xaf2 = 0x0;
    *(uint8_t*)0xaf1 = 0x0;
    *(uint128_t*)0xaf0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xaef = 0x0;
    *(uint8_t*)0xaee = 0x0;
    *(uint8_t*)0xaed = 0x0;
    *(uint8_t*)0xaec = 0x0;
    *(uint8_t*)0xaeb = 0x0;
    *(uint8_t*)0xaea = 0x0;
    *(uint8_t*)0xae9 = 0x0;
    *(uint8_t*)0xae8 = 0x0;
    *(uint8_t*)0xae7 = 0x0;
    *(uint8_t*)0xae6 = 0x0;
    *(uint8_t*)0xae5 = 0x0;
    *(uint8_t*)0xae4 = 0x0;
    *(uint8_t*)0xae3 = 0x0;
    *(uint8_t*)0xae2 = 0x0;
    *(uint8_t*)0xae1 = 0x0;
    *(uint128_t*)0xae0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xadf = 0x0;
    *(uint8_t*)0xade = 0x0;
    *(uint8_t*)0xadd = 0x0;
    *(uint8_t*)0xadc = 0x0;
    *(uint8_t*)0xadb = 0x0;
    *(uint8_t*)0xada = 0x0;
    *(uint8_t*)0xad9 = 0x0;
    *(uint8_t*)0xad8 = 0x0;
    *(uint8_t*)0xad7 = 0x0;
    *(uint8_t*)0xad6 = 0x0;
    *(uint8_t*)0xad5 = 0x0;
    *(uint8_t*)0xad4 = 0x0;
    *(uint8_t*)0xad3 = 0x0;
    *(uint8_t*)0xad2 = 0x0;
    *(uint8_t*)0xad1 = 0x0;
    *(uint128_t*)0xad0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xacf = 0x0;
    *(uint8_t*)0xace = 0x0;
    *(uint8_t*)0xacd = 0x0;
    *(uint8_t*)0xacc = 0x0;
    *(uint8_t*)0xacb = 0x0;
    *(uint8_t*)0xaca = 0x0;
    *(uint8_t*)0xac9 = 0x0;
    *(uint8_t*)0xac8 = 0x0;
    *(uint8_t*)0xac7 = 0x0;
    *(uint8_t*)0xac6 = 0x0;
    *(uint8_t*)0xac5 = 0x0;
    *(uint8_t*)0xac4 = 0x0;
    *(uint8_t*)0xac3 = 0x0;
    *(uint8_t*)0xac2 = 0x0;
    *(uint8_t*)0xac1 = 0x0;
    *(uint128_t*)0xac0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xabf = 0x0;
    *(uint8_t*)0xabe = 0x0;
    *(uint8_t*)0xabd = 0x0;
    *(uint8_t*)0xabc = 0x0;
    *(uint8_t*)0xabb = 0x0;
    *(uint8_t*)0xaba = 0x0;
    *(uint8_t*)0xab9 = 0x0;
    *(uint8_t*)0xab8 = 0x0;
    *(uint8_t*)0xab7 = 0x0;
    *(uint8_t*)0xab6 = 0x0;
    *(uint8_t*)0xab5 = 0x0;
    *(uint8_t*)0xab4 = 0x0;
    *(uint8_t*)0xab3 = 0x0;
    *(uint8_t*)0xab2 = 0x0;
    *(uint8_t*)0xab1 = 0x0;
    *(uint128_t*)0xab0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xaaf = 0x0;
    *(uint8_t*)0xaae = 0x0;
    *(uint8_t*)0xaad = 0x0;
    *(uint8_t*)0xaac = 0x0;
    *(uint8_t*)0xaab = 0x0;
    *(uint8_t*)0xaaa = 0x0;
    *(uint8_t*)0xaa9 = 0x0;
    *(uint8_t*)0xaa8 = 0x0;
    *(uint8_t*)0xaa7 = 0x0;
    *(uint8_t*)0xaa6 = 0x0;
    *(uint8_t*)0xaa5 = 0x0;
    *(uint8_t*)0xaa4 = 0x0;
    *(uint8_t*)0xaa3 = 0x0;
    *(uint8_t*)0xaa2 = 0x0;
    *(uint8_t*)0xaa1 = 0x0;
    *(uint128_t*)0xaa0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xa9f = 0x0;
    *(uint8_t*)0xa9e = 0x0;
    *(uint8_t*)0xa9d = 0x0;
    *(uint8_t*)0xa9c = 0x0;
    *(uint8_t*)0xa9b = 0x0;
    *(uint8_t*)0xa9a = 0x0;
    *(uint8_t*)0xa99 = 0x0;
    *(uint8_t*)0xa98 = 0x0;
    *(uint8_t*)0xa97 = 0x0;
    *(uint8_t*)0xa96 = 0x0;
    *(uint8_t*)0xa95 = 0x0;
    *(uint8_t*)0xa94 = 0x0;
    *(uint8_t*)0xa93 = 0x0;
    *(uint8_t*)0xa92 = 0x0;
    *(uint8_t*)0xa91 = 0x0;
    *(uint128_t*)0xa90 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xa8f = 0x0;
    *(uint8_t*)0xa8e = 0x0;
    *(uint8_t*)0xa8d = 0x0;
    *(uint8_t*)0xa8c = 0x0;
    *(uint8_t*)0xa8b = 0x0;
    *(uint8_t*)0xa8a = 0x0;
    *(uint8_t*)0xa89 = 0x0;
    *(uint8_t*)0xa88 = 0x0;
    *(uint8_t*)0xa87 = 0x0;
    *(uint8_t*)0xa86 = 0x0;
    *(uint8_t*)0xa85 = 0x0;
    *(uint8_t*)0xa84 = 0x0;
    *(uint8_t*)0xa83 = 0x0;
    *(uint8_t*)0xa82 = 0x0;
    *(uint8_t*)0xa81 = 0x0;
    *(uint128_t*)0xa80 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xa7f = 0x0;
    *(uint8_t*)0xa7e = 0x0;
    *(uint8_t*)0xa7d = 0x0;
    *(uint8_t*)0xa7c = 0x0;
    *(uint8_t*)0xa7b = 0x0;
    *(uint8_t*)0xa7a = 0x0;
    *(uint8_t*)0xa79 = 0x0;
    *(uint8_t*)0xa78 = 0x0;
    *(uint8_t*)0xa77 = 0x0;
    *(uint8_t*)0xa76 = 0x0;
    *(uint8_t*)0xa75 = 0x0;
    *(uint8_t*)0xa74 = 0x0;
    *(uint8_t*)0xa73 = 0x0;
    *(uint8_t*)0xa72 = 0x0;
    *(uint8_t*)0xa71 = 0x0;
    *(uint128_t*)0xa70 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xa6f = 0x0;
    *(uint8_t*)0xa6e = 0x0;
    *(uint8_t*)0xa6d = 0x0;
    *(uint8_t*)0xa6c = 0x0;
    *(uint8_t*)0xa6b = 0x0;
    *(uint8_t*)0xa6a = 0x0;
    *(uint8_t*)0xa69 = 0x0;
    *(uint8_t*)0xa68 = 0x0;
    *(uint8_t*)0xa67 = 0x0;
    *(uint8_t*)0xa66 = 0x0;
    *(uint8_t*)0xa65 = 0x0;
    *(uint8_t*)0xa64 = 0x0;
    *(uint8_t*)0xa63 = 0x0;
    *(uint8_t*)0xa62 = 0x0;
    *(uint8_t*)0xa61 = 0x0;
    *(uint128_t*)0xa60 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xa5f = 0x0;
    *(uint8_t*)0xa5e = 0x0;
    *(uint8_t*)0xa5d = 0x0;
    *(uint8_t*)0xa5c = 0x0;
    *(uint8_t*)0xa5b = 0x0;
    *(uint8_t*)0xa5a = 0x0;
    *(uint8_t*)0xa59 = 0x0;
    *(uint8_t*)0xa58 = 0x0;
    *(uint8_t*)0xa57 = 0x0;
    *(uint8_t*)0xa56 = 0x0;
    *(uint8_t*)0xa55 = 0x0;
    *(uint8_t*)0xa54 = 0x0;
    *(uint8_t*)0xa53 = 0x0;
    *(uint8_t*)0xa52 = 0x0;
    *(uint8_t*)0xa51 = 0x0;
    *(uint128_t*)0xa50 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xa4f = 0x0;
    *(uint8_t*)0xa4e = 0x0;
    *(uint8_t*)0xa4d = 0x0;
    *(uint8_t*)0xa4c = 0x0;
    *(uint8_t*)0xa4b = 0x0;
    *(uint8_t*)0xa4a = 0x0;
    *(uint8_t*)0xa49 = 0x0;
    *(uint8_t*)0xa48 = 0x0;
    *(uint8_t*)0xa47 = 0x0;
    *(uint8_t*)0xa46 = 0x0;
    *(uint8_t*)0xa45 = 0x0;
    *(uint8_t*)0xa44 = 0x0;
    *(uint8_t*)0xa43 = 0x0;
    *(uint8_t*)0xa42 = 0x0;
    *(uint8_t*)0xa41 = 0x0;
    *(uint128_t*)0xa40 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0xa3f = 0x0;
    *(uint8_t*)0xa3e = 0x0;
    *(uint8_t*)0xa3d = 0x0;
    *(uint8_t*)0xa3c = 0x0;
    *(uint8_t*)0xa3b = 0x0;
    *(uint8_t*)0xa3a = 0x0;
    *(uint8_t*)0xa39 = 0x0;
    *(uint8_t*)0xa38 = 0x0;
    *(uint8_t*)0xa37 = 0x0;
    *(uint8_t*)0xa36 = 0x0;
    *(uint8_t*)0xa35 = 0x0;
    *(uint8_t*)0xa34 = 0x0;
    *(uint8_t*)0xa33 = 0x0;
    *(uint8_t*)0xa32 = 0x0;
    *(uint8_t*)0xa31 = 0x0;
    *(uint128_t*)0xa30 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0xa2f = 0x0;
    *(uint8_t*)0xa2e = 0x0;
    *(uint8_t*)0xa2d = 0x0;
    *(uint8_t*)0xa2c = 0x0;
    *(uint8_t*)0xa2b = 0x0;
    *(uint8_t*)0xa2a = 0x0;
    *(uint8_t*)0xa29 = 0x0;
    *(uint8_t*)0xa28 = 0x0;
    *(uint8_t*)0xa27 = 0x0;
    *(uint8_t*)0xa26 = 0x0;
    *(uint8_t*)0xa25 = 0x0;
    *(uint8_t*)0xa24 = 0x0;
    *(uint8_t*)0xa23 = 0x0;
    *(uint8_t*)0xa22 = 0x0;
    *(uint8_t*)0xa21 = 0x0;
    *(uint128_t*)0xa20 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0xa1f = 0x0;
    *(uint8_t*)0xa1e = 0x0;
    *(uint8_t*)0xa1d = 0x0;
    *(uint8_t*)0xa1c = 0x0;
    *(uint8_t*)0xa1b = 0x0;
    *(uint8_t*)0xa1a = 0x0;
    *(uint8_t*)0xa19 = 0x0;
    *(uint8_t*)0xa18 = 0x0;
    *(uint8_t*)0xa17 = 0x0;
    *(uint8_t*)0xa16 = 0x0;
    *(uint8_t*)0xa15 = 0x0;
    *(uint8_t*)0xa14 = 0x0;
    *(uint8_t*)0xa13 = 0x0;
    *(uint8_t*)0xa12 = 0x0;
    *(uint8_t*)0xa11 = 0x0;
    *(uint128_t*)0xa10 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0xa0f = 0x0;
    *(uint8_t*)0xa0e = 0x0;
    *(uint8_t*)0xa0d = 0x0;
    *(uint8_t*)0xa0c = 0x0;
    *(uint8_t*)0xa0b = 0x0;
    *(uint8_t*)0xa0a = 0x0;
    *(uint8_t*)0xa09 = 0x0;
    *(uint8_t*)0xa08 = 0x0;
    *(uint8_t*)0xa07 = 0x0;
    *(uint8_t*)0xa06 = 0x0;
    *(uint8_t*)0xa05 = 0x0;
    *(uint8_t*)0xa04 = 0x0;
    *(uint8_t*)0xa03 = 0x0;
    *(uint8_t*)0xa02 = 0x0;
    *(uint8_t*)0xa01 = 0x0;
    *(uint128_t*)0xa00 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x9ff = 0x0;
    *(uint8_t*)0x9fe = 0x0;
    *(uint8_t*)0x9fd = 0x0;
    *(uint8_t*)0x9fc = 0x0;
    *(uint8_t*)0x9fb = 0x0;
    *(uint8_t*)0x9fa = 0x0;
    *(uint8_t*)0x9f9 = 0x0;
    *(uint8_t*)0x9f8 = 0x0;
    *(uint8_t*)0x9f7 = 0x0;
    *(uint8_t*)0x9f6 = 0x0;
    *(uint8_t*)0x9f5 = 0x0;
    *(uint8_t*)0x9f4 = 0x0;
    *(uint8_t*)0x9f3 = 0x0;
    *(uint8_t*)0x9f2 = 0x0;
    *(uint8_t*)0x9f1 = 0x0;
    *(uint128_t*)0x9f0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x9ef = 0x0;
    *(uint8_t*)0x9ee = 0x0;
    *(uint8_t*)0x9ed = 0x0;
    *(uint8_t*)0x9ec = 0x0;
    *(uint8_t*)0x9eb = 0x0;
    *(uint8_t*)0x9ea = 0x0;
    *(uint8_t*)0x9e9 = 0x0;
    *(uint8_t*)0x9e8 = 0x0;
    *(uint8_t*)0x9e7 = 0x0;
    *(uint8_t*)0x9e6 = 0x0;
    *(uint8_t*)0x9e5 = 0x0;
    *(uint8_t*)0x9e4 = 0x0;
    *(uint8_t*)0x9e3 = 0x0;
    *(uint8_t*)0x9e2 = 0x0;
    *(uint8_t*)0x9e1 = 0x0;
    *(uint128_t*)0x9e0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x9df = 0x0;
    *(uint8_t*)0x9de = 0x0;
    *(uint8_t*)0x9dd = 0x0;
    *(uint8_t*)0x9dc = 0x0;
    *(uint8_t*)0x9db = 0x0;
    *(uint8_t*)0x9da = 0x0;
    *(uint8_t*)0x9d9 = 0x0;
    *(uint8_t*)0x9d8 = 0x0;
    *(uint8_t*)0x9d7 = 0x0;
    *(uint8_t*)0x9d6 = 0x0;
    *(uint8_t*)0x9d5 = 0x0;
    *(uint8_t*)0x9d4 = 0x0;
    *(uint8_t*)0x9d3 = 0x0;
    *(uint8_t*)0x9d2 = 0x0;
    *(uint8_t*)0x9d1 = 0x0;
    *(uint128_t*)0x9d0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x9cf = 0x0;
    *(uint8_t*)0x9ce = 0x0;
    *(uint8_t*)0x9cd = 0x0;
    *(uint8_t*)0x9cc = 0x0;
    *(uint8_t*)0x9cb = 0x0;
    *(uint8_t*)0x9ca = 0x0;
    *(uint8_t*)0x9c9 = 0x0;
    *(uint8_t*)0x9c8 = 0x0;
    *(uint8_t*)0x9c7 = 0x0;
    *(uint8_t*)0x9c6 = 0x0;
    *(uint8_t*)0x9c5 = 0x0;
    *(uint8_t*)0x9c4 = 0x0;
    *(uint8_t*)0x9c3 = 0x0;
    *(uint8_t*)0x9c2 = 0x0;
    *(uint8_t*)0x9c1 = 0x0;
    *(uint128_t*)0x9c0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x9bf = 0x0;
    *(uint8_t*)0x9be = 0x0;
    *(uint8_t*)0x9bd = 0x0;
    *(uint8_t*)0x9bc = 0x0;
    *(uint8_t*)0x9bb = 0x0;
    *(uint8_t*)0x9ba = 0x0;
    *(uint8_t*)0x9b9 = 0x0;
    *(uint8_t*)0x9b8 = 0x0;
    *(uint8_t*)0x9b7 = 0x0;
    *(uint8_t*)0x9b6 = 0x0;
    *(uint8_t*)0x9b5 = 0x0;
    *(uint8_t*)0x9b4 = 0x0;
    *(uint8_t*)0x9b3 = 0x0;
    *(uint8_t*)0x9b2 = 0x0;
    *(uint8_t*)0x9b1 = 0x0;
    *(uint128_t*)0x9b0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x9af = 0x0;
    *(uint8_t*)0x9ae = 0x0;
    *(uint8_t*)0x9ad = 0x0;
    *(uint8_t*)0x9ac = 0x0;
    *(uint8_t*)0x9ab = 0x0;
    *(uint8_t*)0x9aa = 0x0;
    *(uint8_t*)0x9a9 = 0x0;
    *(uint8_t*)0x9a8 = 0x0;
    *(uint8_t*)0x9a7 = 0x0;
    *(uint8_t*)0x9a6 = 0x0;
    *(uint8_t*)0x9a5 = 0x0;
    *(uint8_t*)0x9a4 = 0x0;
    *(uint8_t*)0x9a3 = 0x0;
    *(uint8_t*)0x9a2 = 0x0;
    *(uint8_t*)0x9a1 = 0x0;
    *(uint128_t*)0x9a0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x99f = 0x0;
    *(uint8_t*)0x99e = 0x0;
    *(uint8_t*)0x99d = 0x0;
    *(uint8_t*)0x99c = 0x0;
    *(uint8_t*)0x99b = 0x0;
    *(uint8_t*)0x99a = 0x0;
    *(uint8_t*)0x999 = 0x0;
    *(uint8_t*)0x998 = 0x0;
    *(uint8_t*)0x997 = 0x0;
    *(uint8_t*)0x996 = 0x0;
    *(uint8_t*)0x995 = 0x0;
    *(uint8_t*)0x994 = 0x0;
    *(uint8_t*)0x993 = 0x0;
    *(uint8_t*)0x992 = 0x0;
    *(uint8_t*)0x991 = 0x0;
    *(uint128_t*)0x990 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x98f = 0x0;
    *(uint8_t*)0x98e = 0x0;
    *(uint8_t*)0x98d = 0x0;
    *(uint8_t*)0x98c = 0x0;
    *(uint8_t*)0x98b = 0x0;
    *(uint8_t*)0x98a = 0x0;
    *(uint8_t*)0x989 = 0x0;
    *(uint8_t*)0x988 = 0x0;
    *(uint8_t*)0x987 = 0x0;
    *(uint8_t*)0x986 = 0x0;
    *(uint8_t*)0x985 = 0x0;
    *(uint8_t*)0x984 = 0x0;
    *(uint8_t*)0x983 = 0x0;
    *(uint8_t*)0x982 = 0x0;
    *(uint8_t*)0x981 = 0x0;
    *(uint128_t*)0x980 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x97f = 0x0;
    *(uint8_t*)0x97e = 0x0;
    *(uint8_t*)0x97d = 0x0;
    *(uint8_t*)0x97c = 0x0;
    *(uint8_t*)0x97b = 0x0;
    *(uint8_t*)0x97a = 0x0;
    *(uint8_t*)0x979 = 0x0;
    *(uint8_t*)0x978 = 0x0;
    *(uint8_t*)0x977 = 0x0;
    *(uint8_t*)0x976 = 0x0;
    *(uint8_t*)0x975 = 0x0;
    *(uint8_t*)0x974 = 0x0;
    *(uint8_t*)0x973 = 0x0;
    *(uint8_t*)0x972 = 0x0;
    *(uint8_t*)0x971 = 0x0;
    *(uint128_t*)0x970 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x96f = 0x0;
    *(uint8_t*)0x96e = 0x0;
    *(uint8_t*)0x96d = 0x0;
    *(uint8_t*)0x96c = 0x0;
    *(uint8_t*)0x96b = 0x0;
    *(uint8_t*)0x96a = 0x0;
    *(uint8_t*)0x969 = 0x0;
    *(uint8_t*)0x968 = 0x0;
    *(uint8_t*)0x967 = 0x0;
    *(uint8_t*)0x966 = 0x0;
    *(uint8_t*)0x965 = 0x0;
    *(uint8_t*)0x964 = 0x0;
    *(uint8_t*)0x963 = 0x0;
    *(uint8_t*)0x962 = 0x0;
    *(uint8_t*)0x961 = 0x0;
    *(uint128_t*)0x960 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x95f = 0x0;
    *(uint8_t*)0x95e = 0x0;
    *(uint8_t*)0x95d = 0x0;
    *(uint8_t*)0x95c = 0x0;
    *(uint8_t*)0x95b = 0x0;
    *(uint8_t*)0x95a = 0x0;
    *(uint8_t*)0x959 = 0x0;
    *(uint8_t*)0x958 = 0x0;
    *(uint8_t*)0x957 = 0x0;
    *(uint8_t*)0x956 = 0x0;
    *(uint8_t*)0x955 = 0x0;
    *(uint8_t*)0x954 = 0x0;
    *(uint8_t*)0x953 = 0x0;
    *(uint8_t*)0x952 = 0x0;
    *(uint8_t*)0x951 = 0x0;
    *(uint128_t*)0x950 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x94f = 0x0;
    *(uint8_t*)0x94e = 0x0;
    *(uint8_t*)0x94d = 0x0;
    *(uint8_t*)0x94c = 0x0;
    *(uint8_t*)0x94b = 0x0;
    *(uint8_t*)0x94a = 0x0;
    *(uint8_t*)0x949 = 0x0;
    *(uint8_t*)0x948 = 0x0;
    *(uint8_t*)0x947 = 0x0;
    *(uint8_t*)0x946 = 0x0;
    *(uint8_t*)0x945 = 0x0;
    *(uint8_t*)0x944 = 0x0;
    *(uint8_t*)0x943 = 0x0;
    *(uint8_t*)0x942 = 0x0;
    *(uint8_t*)0x941 = 0x0;
    *(uint128_t*)0x940 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x93f = 0x0;
    *(uint8_t*)0x93e = 0x0;
    *(uint8_t*)0x93d = 0x0;
    *(uint8_t*)0x93c = 0x0;
    *(uint8_t*)0x93b = 0x0;
    *(uint8_t*)0x93a = 0x0;
    *(uint8_t*)0x939 = 0x0;
    *(uint8_t*)0x938 = 0x0;
    *(uint8_t*)0x937 = 0x0;
    *(uint8_t*)0x936 = 0x0;
    *(uint8_t*)0x935 = 0x0;
    *(uint8_t*)0x934 = 0x0;
    *(uint8_t*)0x933 = 0x0;
    *(uint8_t*)0x932 = 0x0;
    *(uint8_t*)0x931 = 0x0;
    *(uint128_t*)0x930 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x92f = 0x0;
    *(uint8_t*)0x92e = 0x0;
    *(uint8_t*)0x92d = 0x0;
    *(uint8_t*)0x92c = 0x0;
    *(uint8_t*)0x92b = 0x0;
    *(uint8_t*)0x92a = 0x0;
    *(uint8_t*)0x929 = 0x0;
    *(uint8_t*)0x928 = 0x0;
    *(uint8_t*)0x927 = 0x0;
    *(uint8_t*)0x926 = 0x0;
    *(uint8_t*)0x925 = 0x0;
    *(uint8_t*)0x924 = 0x0;
    *(uint8_t*)0x923 = 0x0;
    *(uint8_t*)0x922 = 0x0;
    *(uint8_t*)0x921 = 0x0;
    *(uint128_t*)0x920 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x91f = 0x0;
    *(uint8_t*)0x91e = 0x0;
    *(uint8_t*)0x91d = 0x0;
    *(uint8_t*)0x91c = 0x0;
    *(uint8_t*)0x91b = 0x0;
    *(uint8_t*)0x91a = 0x0;
    *(uint8_t*)0x919 = 0x0;
    *(uint8_t*)0x918 = 0x0;
    *(uint8_t*)0x917 = 0x0;
    *(uint8_t*)0x916 = 0x0;
    *(uint8_t*)0x915 = 0x0;
    *(uint8_t*)0x914 = 0x0;
    *(uint8_t*)0x913 = 0x0;
    *(uint8_t*)0x912 = 0x0;
    *(uint8_t*)0x911 = 0x0;
    *(uint128_t*)0x910 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x90f = 0x0;
    *(uint8_t*)0x90e = 0x0;
    *(uint8_t*)0x90d = 0x0;
    *(uint8_t*)0x90c = 0x0;
    *(uint8_t*)0x90b = 0x0;
    *(uint8_t*)0x90a = 0x0;
    *(uint8_t*)0x909 = 0x0;
    *(uint8_t*)0x908 = 0x0;
    *(uint8_t*)0x907 = 0x0;
    *(uint8_t*)0x906 = 0x0;
    *(uint8_t*)0x905 = 0x0;
    *(uint8_t*)0x904 = 0x0;
    *(uint8_t*)0x903 = 0x0;
    *(uint8_t*)0x902 = 0x0;
    *(uint8_t*)0x901 = 0x0;
    *(uint128_t*)0x900 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x8ff = 0x0;
    *(uint8_t*)0x8fe = 0x0;
    *(uint8_t*)0x8fd = 0x0;
    *(uint8_t*)0x8fc = 0x0;
    *(uint8_t*)0x8fb = 0x0;
    *(uint8_t*)0x8fa = 0x0;
    *(uint8_t*)0x8f9 = 0x0;
    *(uint8_t*)0x8f8 = 0x0;
    *(uint8_t*)0x8f7 = 0x0;
    *(uint8_t*)0x8f6 = 0x0;
    *(uint8_t*)0x8f5 = 0x0;
    *(uint8_t*)0x8f4 = 0x0;
    *(uint8_t*)0x8f3 = 0x0;
    *(uint8_t*)0x8f2 = 0x0;
    *(uint8_t*)0x8f1 = 0x0;
    *(uint128_t*)0x8f0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x8ef = 0x0;
    *(uint8_t*)0x8ee = 0x0;
    *(uint8_t*)0x8ed = 0x0;
    *(uint8_t*)0x8ec = 0x0;
    *(uint8_t*)0x8eb = 0x0;
    *(uint8_t*)0x8ea = 0x0;
    *(uint8_t*)0x8e9 = 0x0;
    *(uint8_t*)0x8e8 = 0x0;
    *(uint8_t*)0x8e7 = 0x0;
    *(uint8_t*)0x8e6 = 0x0;
    *(uint8_t*)0x8e5 = 0x0;
    *(uint8_t*)0x8e4 = 0x0;
    *(uint8_t*)0x8e3 = 0x0;
    *(uint8_t*)0x8e2 = 0x0;
    *(uint8_t*)0x8e1 = 0x0;
    *(uint128_t*)0x8e0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x8df = 0x0;
    *(uint8_t*)0x8de = 0x0;
    *(uint8_t*)0x8dd = 0x0;
    *(uint8_t*)0x8dc = 0x0;
    *(uint8_t*)0x8db = 0x0;
    *(uint8_t*)0x8da = 0x0;
    *(uint8_t*)0x8d9 = 0x0;
    *(uint8_t*)0x8d8 = 0x0;
    *(uint8_t*)0x8d7 = 0x0;
    *(uint8_t*)0x8d6 = 0x0;
    *(uint8_t*)0x8d5 = 0x0;
    *(uint8_t*)0x8d4 = 0x0;
    *(uint8_t*)0x8d3 = 0x0;
    *(uint8_t*)0x8d2 = 0x0;
    *(uint8_t*)0x8d1 = 0x0;
    *(uint128_t*)0x8d0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x8cf = 0x0;
    *(uint8_t*)0x8ce = 0x0;
    *(uint8_t*)0x8cd = 0x0;
    *(uint8_t*)0x8cc = 0x0;
    *(uint8_t*)0x8cb = 0x0;
    *(uint8_t*)0x8ca = 0x0;
    *(uint8_t*)0x8c9 = 0x0;
    *(uint8_t*)0x8c8 = 0x0;
    *(uint8_t*)0x8c7 = 0x0;
    *(uint8_t*)0x8c6 = 0x0;
    *(uint8_t*)0x8c5 = 0x0;
    *(uint8_t*)0x8c4 = 0x0;
    *(uint8_t*)0x8c3 = 0x0;
    *(uint8_t*)0x8c2 = 0x0;
    *(uint8_t*)0x8c1 = 0x0;
    *(uint128_t*)0x8c0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x8bf = 0x0;
    *(uint8_t*)0x8be = 0x0;
    *(uint8_t*)0x8bd = 0x0;
    *(uint8_t*)0x8bc = 0x0;
    *(uint8_t*)0x8bb = 0x0;
    *(uint8_t*)0x8ba = 0x0;
    *(uint8_t*)0x8b9 = 0x0;
    *(uint8_t*)0x8b8 = 0x0;
    *(uint8_t*)0x8b7 = 0x0;
    *(uint8_t*)0x8b6 = 0x0;
    *(uint8_t*)0x8b5 = 0x0;
    *(uint8_t*)0x8b4 = 0x0;
    *(uint8_t*)0x8b3 = 0x0;
    *(uint8_t*)0x8b2 = 0x0;
    *(uint8_t*)0x8b1 = 0x0;
    *(uint128_t*)0x8b0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x8af = 0x0;
    *(uint8_t*)0x8ae = 0x0;
    *(uint8_t*)0x8ad = 0x0;
    *(uint8_t*)0x8ac = 0x0;
    *(uint8_t*)0x8ab = 0x0;
    *(uint8_t*)0x8aa = 0x0;
    *(uint8_t*)0x8a9 = 0x0;
    *(uint8_t*)0x8a8 = 0x0;
    *(uint8_t*)0x8a7 = 0x0;
    *(uint8_t*)0x8a6 = 0x0;
    *(uint8_t*)0x8a5 = 0x0;
    *(uint8_t*)0x8a4 = 0x0;
    *(uint8_t*)0x8a3 = 0x0;
    *(uint8_t*)0x8a2 = 0x0;
    *(uint8_t*)0x8a1 = 0x0;
    *(uint128_t*)0x8a0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x89f = 0x0;
    *(uint8_t*)0x89e = 0x0;
    *(uint8_t*)0x89d = 0x0;
    *(uint8_t*)0x89c = 0x0;
    *(uint8_t*)0x89b = 0x0;
    *(uint8_t*)0x89a = 0x0;
    *(uint8_t*)0x899 = 0x0;
    *(uint8_t*)0x898 = 0x0;
    *(uint8_t*)0x897 = 0x0;
    *(uint8_t*)0x896 = 0x0;
    *(uint8_t*)0x895 = 0x0;
    *(uint8_t*)0x894 = 0x0;
    *(uint8_t*)0x893 = 0x0;
    *(uint8_t*)0x892 = 0x0;
    *(uint8_t*)0x891 = 0x0;
    *(uint128_t*)0x890 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x88f = 0x0;
    *(uint8_t*)0x88e = 0x0;
    *(uint8_t*)0x88d = 0x0;
    *(uint8_t*)0x88c = 0x0;
    *(uint8_t*)0x88b = 0x0;
    *(uint8_t*)0x88a = 0x0;
    *(uint8_t*)0x889 = 0x0;
    *(uint8_t*)0x888 = 0x0;
    *(uint8_t*)0x887 = 0x0;
    *(uint8_t*)0x886 = 0x0;
    *(uint8_t*)0x885 = 0x0;
    *(uint8_t*)0x884 = 0x0;
    *(uint8_t*)0x883 = 0x0;
    *(uint8_t*)0x882 = 0x0;
    *(uint8_t*)0x881 = 0x0;
    *(uint128_t*)0x880 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x87f = 0x0;
    *(uint8_t*)0x87e = 0x0;
    *(uint8_t*)0x87d = 0x0;
    *(uint8_t*)0x87c = 0x0;
    *(uint8_t*)0x87b = 0x0;
    *(uint8_t*)0x87a = 0x0;
    *(uint8_t*)0x879 = 0x0;
    *(uint8_t*)0x878 = 0x0;
    *(uint8_t*)0x877 = 0x0;
    *(uint8_t*)0x876 = 0x0;
    *(uint8_t*)0x875 = 0x0;
    *(uint8_t*)0x874 = 0x0;
    *(uint8_t*)0x873 = 0x0;
    *(uint8_t*)0x872 = 0x0;
    *(uint8_t*)0x871 = 0x0;
    *(uint128_t*)0x870 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x86f = 0x0;
    *(uint8_t*)0x86e = 0x0;
    *(uint8_t*)0x86d = 0x0;
    *(uint8_t*)0x86c = 0x0;
    *(uint8_t*)0x86b = 0x0;
    *(uint8_t*)0x86a = 0x0;
    *(uint8_t*)0x869 = 0x0;
    *(uint8_t*)0x868 = 0x0;
    *(uint8_t*)0x867 = 0x0;
    *(uint8_t*)0x866 = 0x0;
    *(uint8_t*)0x865 = 0x0;
    *(uint8_t*)0x864 = 0x0;
    *(uint8_t*)0x863 = 0x0;
    *(uint8_t*)0x862 = 0x0;
    *(uint8_t*)0x861 = 0x0;
    *(uint128_t*)0x860 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x85f = 0x0;
    *(uint8_t*)0x85e = 0x0;
    *(uint8_t*)0x85d = 0x0;
    *(uint8_t*)0x85c = 0x0;
    *(uint8_t*)0x85b = 0x0;
    *(uint8_t*)0x85a = 0x0;
    *(uint8_t*)0x859 = 0x0;
    *(uint8_t*)0x858 = 0x0;
    *(uint8_t*)0x857 = 0x0;
    *(uint8_t*)0x856 = 0x0;
    *(uint8_t*)0x855 = 0x0;
    *(uint8_t*)0x854 = 0x0;
    *(uint8_t*)0x853 = 0x0;
    *(uint8_t*)0x852 = 0x0;
    *(uint8_t*)0x851 = 0x0;
    *(uint128_t*)0x850 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x84f = 0x0;
    *(uint8_t*)0x84e = 0x0;
    *(uint8_t*)0x84d = 0x0;
    *(uint8_t*)0x84c = 0x0;
    *(uint8_t*)0x84b = 0x0;
    *(uint8_t*)0x84a = 0x0;
    *(uint8_t*)0x849 = 0x0;
    *(uint8_t*)0x848 = 0x0;
    *(uint8_t*)0x847 = 0x0;
    *(uint8_t*)0x846 = 0x0;
    *(uint8_t*)0x845 = 0x0;
    *(uint8_t*)0x844 = 0x0;
    *(uint8_t*)0x843 = 0x0;
    *(uint8_t*)0x842 = 0x0;
    *(uint8_t*)0x841 = 0x0;
    *(uint128_t*)0x840 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x83f = 0x0;
    *(uint8_t*)0x83e = 0x0;
    *(uint8_t*)0x83d = 0x0;
    *(uint8_t*)0x83c = 0x0;
    *(uint8_t*)0x83b = 0x0;
    *(uint8_t*)0x83a = 0x0;
    *(uint8_t*)0x839 = 0x0;
    *(uint8_t*)0x838 = 0x0;
    *(uint8_t*)0x837 = 0x0;
    *(uint8_t*)0x836 = 0x0;
    *(uint8_t*)0x835 = 0x0;
    *(uint8_t*)0x834 = 0x0;
    *(uint8_t*)0x833 = 0x0;
    *(uint8_t*)0x832 = 0x0;
    *(uint8_t*)0x831 = 0x0;
    *(uint128_t*)0x830 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x82f = 0x0;
    *(uint8_t*)0x82e = 0x0;
    *(uint8_t*)0x82d = 0x0;
    *(uint8_t*)0x82c = 0x0;
    *(uint8_t*)0x82b = 0x0;
    *(uint8_t*)0x82a = 0x0;
    *(uint8_t*)0x829 = 0x0;
    *(uint8_t*)0x828 = 0x0;
    *(uint8_t*)0x827 = 0x0;
    *(uint8_t*)0x826 = 0x0;
    *(uint8_t*)0x825 = 0x0;
    *(uint8_t*)0x824 = 0x0;
    *(uint8_t*)0x823 = 0x0;
    *(uint8_t*)0x822 = 0x0;
    *(uint8_t*)0x821 = 0x0;
    *(uint128_t*)0x820 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x81f = 0x0;
    *(uint8_t*)0x81e = 0x0;
    *(uint8_t*)0x81d = 0x0;
    *(uint8_t*)0x81c = 0x0;
    *(uint8_t*)0x81b = 0x0;
    *(uint8_t*)0x81a = 0x0;
    *(uint8_t*)0x819 = 0x0;
    *(uint8_t*)0x818 = 0x0;
    *(uint8_t*)0x817 = 0x0;
    *(uint8_t*)0x816 = 0x0;
    *(uint8_t*)0x815 = 0x0;
    *(uint8_t*)0x814 = 0x0;
    *(uint8_t*)0x813 = 0x0;
    *(uint8_t*)0x812 = 0x0;
    *(uint8_t*)0x811 = 0x0;
    *(uint128_t*)0x810 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x80f = 0x0;
    *(uint8_t*)0x80e = 0x0;
    *(uint8_t*)0x80d = 0x0;
    *(uint8_t*)0x80c = 0x0;
    *(uint8_t*)0x80b = 0x0;
    *(uint8_t*)0x80a = 0x0;
    *(uint8_t*)0x809 = 0x0;
    *(uint8_t*)0x808 = 0x0;
    *(uint8_t*)0x807 = 0x0;
    *(uint8_t*)0x806 = 0x0;
    *(uint8_t*)0x805 = 0x0;
    *(uint8_t*)0x804 = 0x0;
    *(uint8_t*)0x803 = 0x0;
    *(uint8_t*)0x802 = 0x0;
    *(uint8_t*)0x801 = 0x0;
    *(uint128_t*)0x800 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x7ff = 0x0;
    *(uint8_t*)0x7fe = 0x0;
    *(uint8_t*)0x7fd = 0x0;
    *(uint8_t*)0x7fc = 0x0;
    *(uint8_t*)0x7fb = 0x0;
    *(uint8_t*)0x7fa = 0x0;
    *(uint8_t*)0x7f9 = 0x0;
    *(uint8_t*)0x7f8 = 0x0;
    *(uint8_t*)0x7f7 = 0x0;
    *(uint8_t*)0x7f6 = 0x0;
    *(uint8_t*)0x7f5 = 0x0;
    *(uint8_t*)0x7f4 = 0x0;
    *(uint8_t*)0x7f3 = 0x0;
    *(uint8_t*)0x7f2 = 0x0;
    *(uint8_t*)0x7f1 = 0x0;
    *(uint128_t*)0x7f0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x7ef = 0x0;
    *(uint8_t*)0x7ee = 0x0;
    *(uint8_t*)0x7ed = 0x0;
    *(uint8_t*)0x7ec = 0x0;
    *(uint8_t*)0x7eb = 0x0;
    *(uint8_t*)0x7ea = 0x0;
    *(uint8_t*)0x7e9 = 0x0;
    *(uint8_t*)0x7e8 = 0x0;
    *(uint8_t*)0x7e7 = 0x0;
    *(uint8_t*)0x7e6 = 0x0;
    *(uint8_t*)0x7e5 = 0x0;
    *(uint8_t*)0x7e4 = 0x0;
    *(uint8_t*)0x7e3 = 0x0;
    *(uint8_t*)0x7e2 = 0x0;
    *(uint8_t*)0x7e1 = 0x0;
    *(uint128_t*)0x7e0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x7df = 0x0;
    *(uint8_t*)0x7de = 0x0;
    *(uint8_t*)0x7dd = 0x0;
    *(uint8_t*)0x7dc = 0x0;
    *(uint8_t*)0x7db = 0x0;
    *(uint8_t*)0x7da = 0x0;
    *(uint8_t*)0x7d9 = 0x0;
    *(uint8_t*)0x7d8 = 0x0;
    *(uint8_t*)0x7d7 = 0x0;
    *(uint8_t*)0x7d6 = 0x0;
    *(uint8_t*)0x7d5 = 0x0;
    *(uint8_t*)0x7d4 = 0x0;
    *(uint8_t*)0x7d3 = 0x0;
    *(uint8_t*)0x7d2 = 0x0;
    *(uint8_t*)0x7d1 = 0x0;
    *(uint128_t*)0x7d0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7cf = 0x0;
    *(uint8_t*)0x7ce = 0x0;
    *(uint8_t*)0x7cd = 0x0;
    *(uint8_t*)0x7cc = 0x0;
    *(uint8_t*)0x7cb = 0x0;
    *(uint8_t*)0x7ca = 0x0;
    *(uint8_t*)0x7c9 = 0x0;
    *(uint8_t*)0x7c8 = 0x0;
    *(uint8_t*)0x7c7 = 0x0;
    *(uint8_t*)0x7c6 = 0x0;
    *(uint8_t*)0x7c5 = 0x0;
    *(uint8_t*)0x7c4 = 0x0;
    *(uint8_t*)0x7c3 = 0x0;
    *(uint8_t*)0x7c2 = 0x0;
    *(uint8_t*)0x7c1 = 0x0;
    *(uint128_t*)0x7c0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x7bf = 0x0;
    *(uint8_t*)0x7be = 0x0;
    *(uint8_t*)0x7bd = 0x0;
    *(uint8_t*)0x7bc = 0x0;
    *(uint8_t*)0x7bb = 0x0;
    *(uint8_t*)0x7ba = 0x0;
    *(uint8_t*)0x7b9 = 0x0;
    *(uint8_t*)0x7b8 = 0x0;
    *(uint8_t*)0x7b7 = 0x0;
    *(uint8_t*)0x7b6 = 0x0;
    *(uint8_t*)0x7b5 = 0x0;
    *(uint8_t*)0x7b4 = 0x0;
    *(uint8_t*)0x7b3 = 0x0;
    *(uint8_t*)0x7b2 = 0x0;
    *(uint8_t*)0x7b1 = 0x0;
    *(uint128_t*)0x7b0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x7af = 0x0;
    *(uint8_t*)0x7ae = 0x0;
    *(uint8_t*)0x7ad = 0x0;
    *(uint8_t*)0x7ac = 0x0;
    *(uint8_t*)0x7ab = 0x0;
    *(uint8_t*)0x7aa = 0x0;
    *(uint8_t*)0x7a9 = 0x0;
    *(uint8_t*)0x7a8 = 0x0;
    *(uint8_t*)0x7a7 = 0x0;
    *(uint8_t*)0x7a6 = 0x0;
    *(uint8_t*)0x7a5 = 0x0;
    *(uint8_t*)0x7a4 = 0x0;
    *(uint8_t*)0x7a3 = 0x0;
    *(uint8_t*)0x7a2 = 0x0;
    *(uint8_t*)0x7a1 = 0x0;
    *(uint128_t*)0x7a0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x79f = 0x0;
    *(uint8_t*)0x79e = 0x0;
    *(uint8_t*)0x79d = 0x0;
    *(uint8_t*)0x79c = 0x0;
    *(uint8_t*)0x79b = 0x0;
    *(uint8_t*)0x79a = 0x0;
    *(uint8_t*)0x799 = 0x0;
    *(uint8_t*)0x798 = 0x0;
    *(uint8_t*)0x797 = 0x0;
    *(uint8_t*)0x796 = 0x0;
    *(uint8_t*)0x795 = 0x0;
    *(uint8_t*)0x794 = 0x0;
    *(uint8_t*)0x793 = 0x0;
    *(uint8_t*)0x792 = 0x0;
    *(uint8_t*)0x791 = 0x0;
    *(uint128_t*)0x790 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x78f = 0x0;
    *(uint8_t*)0x78e = 0x0;
    *(uint8_t*)0x78d = 0x0;
    *(uint8_t*)0x78c = 0x0;
    *(uint8_t*)0x78b = 0x0;
    *(uint8_t*)0x78a = 0x0;
    *(uint8_t*)0x789 = 0x0;
    *(uint8_t*)0x788 = 0x0;
    *(uint8_t*)0x787 = 0x0;
    *(uint8_t*)0x786 = 0x0;
    *(uint8_t*)0x785 = 0x0;
    *(uint8_t*)0x784 = 0x0;
    *(uint8_t*)0x783 = 0x0;
    *(uint8_t*)0x782 = 0x0;
    *(uint8_t*)0x781 = 0x0;
    *(uint128_t*)0x780 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x77f = 0x0;
    *(uint8_t*)0x77e = 0x0;
    *(uint8_t*)0x77d = 0x0;
    *(uint8_t*)0x77c = 0x0;
    *(uint8_t*)0x77b = 0x0;
    *(uint8_t*)0x77a = 0x0;
    *(uint8_t*)0x779 = 0x0;
    *(uint8_t*)0x778 = 0x0;
    *(uint8_t*)0x777 = 0x0;
    *(uint8_t*)0x776 = 0x0;
    *(uint8_t*)0x775 = 0x0;
    *(uint8_t*)0x774 = 0x0;
    *(uint8_t*)0x773 = 0x0;
    *(uint8_t*)0x772 = 0x0;
    *(uint8_t*)0x771 = 0x0;
    *(uint128_t*)0x770 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x76f = 0x0;
    *(uint8_t*)0x76e = 0x0;
    *(uint8_t*)0x76d = 0x0;
    *(uint8_t*)0x76c = 0x0;
    *(uint8_t*)0x76b = 0x0;
    *(uint8_t*)0x76a = 0x0;
    *(uint8_t*)0x769 = 0x0;
    *(uint8_t*)0x768 = 0x0;
    *(uint8_t*)0x767 = 0x0;
    *(uint8_t*)0x766 = 0x0;
    *(uint8_t*)0x765 = 0x0;
    *(uint8_t*)0x764 = 0x0;
    *(uint8_t*)0x763 = 0x0;
    *(uint8_t*)0x762 = 0x0;
    *(uint8_t*)0x761 = 0x0;
    *(uint128_t*)0x760 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x75f = 0x0;
    *(uint8_t*)0x75e = 0x0;
    *(uint8_t*)0x75d = 0x0;
    *(uint8_t*)0x75c = 0x0;
    *(uint8_t*)0x75b = 0x0;
    *(uint8_t*)0x75a = 0x0;
    *(uint8_t*)0x759 = 0x0;
    *(uint8_t*)0x758 = 0x0;
    *(uint8_t*)0x757 = 0x0;
    *(uint8_t*)0x756 = 0x0;
    *(uint8_t*)0x755 = 0x0;
    *(uint8_t*)0x754 = 0x0;
    *(uint8_t*)0x753 = 0x0;
    *(uint8_t*)0x752 = 0x0;
    *(uint8_t*)0x751 = 0x0;
    *(uint128_t*)0x750 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x74f = 0x0;
    *(uint8_t*)0x74e = 0x0;
    *(uint8_t*)0x74d = 0x0;
    *(uint8_t*)0x74c = 0x0;
    *(uint8_t*)0x74b = 0x0;
    *(uint8_t*)0x74a = 0x0;
    *(uint8_t*)0x749 = 0x0;
    *(uint8_t*)0x748 = 0x0;
    *(uint8_t*)0x747 = 0x0;
    *(uint8_t*)0x746 = 0x0;
    *(uint8_t*)0x745 = 0x0;
    *(uint8_t*)0x744 = 0x0;
    *(uint8_t*)0x743 = 0x0;
    *(uint8_t*)0x742 = 0x0;
    *(uint8_t*)0x741 = 0x0;
    *(uint128_t*)0x740 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x73f = 0x0;
    *(uint8_t*)0x73e = 0x0;
    *(uint8_t*)0x73d = 0x0;
    *(uint8_t*)0x73c = 0x0;
    *(uint8_t*)0x73b = 0x0;
    *(uint8_t*)0x73a = 0x0;
    *(uint8_t*)0x739 = 0x0;
    *(uint8_t*)0x738 = 0x0;
    *(uint8_t*)0x737 = 0x0;
    *(uint8_t*)0x736 = 0x0;
    *(uint8_t*)0x735 = 0x0;
    *(uint8_t*)0x734 = 0x0;
    *(uint8_t*)0x733 = 0x0;
    *(uint8_t*)0x732 = 0x0;
    *(uint8_t*)0x731 = 0x0;
    *(uint128_t*)0x730 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x72f = 0x0;
    *(uint8_t*)0x72e = 0x0;
    *(uint8_t*)0x72d = 0x0;
    *(uint8_t*)0x72c = 0x0;
    *(uint8_t*)0x72b = 0x0;
    *(uint8_t*)0x72a = 0x0;
    *(uint8_t*)0x729 = 0x0;
    *(uint8_t*)0x728 = 0x0;
    *(uint8_t*)0x727 = 0x0;
    *(uint8_t*)0x726 = 0x0;
    *(uint8_t*)0x725 = 0x0;
    *(uint8_t*)0x724 = 0x0;
    *(uint8_t*)0x723 = 0x0;
    *(uint8_t*)0x722 = 0x0;
    *(uint8_t*)0x721 = 0x0;
    *(uint128_t*)0x720 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x71f = 0x0;
    *(uint8_t*)0x71e = 0x0;
    *(uint8_t*)0x71d = 0x0;
    *(uint8_t*)0x71c = 0x0;
    *(uint8_t*)0x71b = 0x0;
    *(uint8_t*)0x71a = 0x0;
    *(uint8_t*)0x719 = 0x0;
    *(uint8_t*)0x718 = 0x0;
    *(uint8_t*)0x717 = 0x0;
    *(uint8_t*)0x716 = 0x0;
    *(uint8_t*)0x715 = 0x0;
    *(uint8_t*)0x714 = 0x0;
    *(uint8_t*)0x713 = 0x0;
    *(uint8_t*)0x712 = 0x0;
    *(uint8_t*)0x711 = 0x0;
    *(uint128_t*)0x710 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x70f = 0x0;
    *(uint8_t*)0x70e = 0x0;
    *(uint8_t*)0x70d = 0x0;
    *(uint8_t*)0x70c = 0x0;
    *(uint8_t*)0x70b = 0x0;
    *(uint8_t*)0x70a = 0x0;
    *(uint8_t*)0x709 = 0x0;
    *(uint8_t*)0x708 = 0x0;
    *(uint8_t*)0x707 = 0x0;
    *(uint8_t*)0x706 = 0x0;
    *(uint8_t*)0x705 = 0x0;
    *(uint8_t*)0x704 = 0x0;
    *(uint8_t*)0x703 = 0x0;
    *(uint8_t*)0x702 = 0x0;
    *(uint8_t*)0x701 = 0x0;
    *(uint128_t*)0x700 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6ff = 0x0;
    *(uint8_t*)0x6fe = 0x0;
    *(uint8_t*)0x6fd = 0x0;
    *(uint8_t*)0x6fc = 0x0;
    *(uint8_t*)0x6fb = 0x0;
    *(uint8_t*)0x6fa = 0x0;
    *(uint8_t*)0x6f9 = 0x0;
    *(uint8_t*)0x6f8 = 0x0;
    *(uint8_t*)0x6f7 = 0x0;
    *(uint8_t*)0x6f6 = 0x0;
    *(uint8_t*)0x6f5 = 0x0;
    *(uint8_t*)0x6f4 = 0x0;
    *(uint8_t*)0x6f3 = 0x0;
    *(uint8_t*)0x6f2 = 0x0;
    *(uint8_t*)0x6f1 = 0x0;
    *(uint128_t*)0x6f0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6ef = 0x0;
    *(uint8_t*)0x6ee = 0x0;
    *(uint8_t*)0x6ed = 0x0;
    *(uint8_t*)0x6ec = 0x0;
    *(uint8_t*)0x6eb = 0x0;
    *(uint8_t*)0x6ea = 0x0;
    *(uint8_t*)0x6e9 = 0x0;
    *(uint8_t*)0x6e8 = 0x0;
    *(uint8_t*)0x6e7 = 0x0;
    *(uint8_t*)0x6e6 = 0x0;
    *(uint8_t*)0x6e5 = 0x0;
    *(uint8_t*)0x6e4 = 0x0;
    *(uint8_t*)0x6e3 = 0x0;
    *(uint8_t*)0x6e2 = 0x0;
    *(uint8_t*)0x6e1 = 0x0;
    *(uint128_t*)0x6e0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x6df = 0x0;
    *(uint8_t*)0x6de = 0x0;
    *(uint8_t*)0x6dd = 0x0;
    *(uint8_t*)0x6dc = 0x0;
    *(uint8_t*)0x6db = 0x0;
    *(uint8_t*)0x6da = 0x0;
    *(uint8_t*)0x6d9 = 0x0;
    *(uint8_t*)0x6d8 = 0x0;
    *(uint8_t*)0x6d7 = 0x0;
    *(uint8_t*)0x6d6 = 0x0;
    *(uint8_t*)0x6d5 = 0x0;
    *(uint8_t*)0x6d4 = 0x0;
    *(uint8_t*)0x6d3 = 0x0;
    *(uint8_t*)0x6d2 = 0x0;
    *(uint8_t*)0x6d1 = 0x0;
    *(uint128_t*)0x6d0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6cf = 0x0;
    *(uint8_t*)0x6ce = 0x0;
    *(uint8_t*)0x6cd = 0x0;
    *(uint8_t*)0x6cc = 0x0;
    *(uint8_t*)0x6cb = 0x0;
    *(uint8_t*)0x6ca = 0x0;
    *(uint8_t*)0x6c9 = 0x0;
    *(uint8_t*)0x6c8 = 0x0;
    *(uint8_t*)0x6c7 = 0x0;
    *(uint8_t*)0x6c6 = 0x0;
    *(uint8_t*)0x6c5 = 0x0;
    *(uint8_t*)0x6c4 = 0x0;
    *(uint8_t*)0x6c3 = 0x0;
    *(uint8_t*)0x6c2 = 0x0;
    *(uint8_t*)0x6c1 = 0x0;
    *(uint128_t*)0x6c0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6bf = 0x0;
    *(uint8_t*)0x6be = 0x0;
    *(uint8_t*)0x6bd = 0x0;
    *(uint8_t*)0x6bc = 0x0;
    *(uint8_t*)0x6bb = 0x0;
    *(uint8_t*)0x6ba = 0x0;
    *(uint8_t*)0x6b9 = 0x0;
    *(uint8_t*)0x6b8 = 0x0;
    *(uint8_t*)0x6b7 = 0x0;
    *(uint8_t*)0x6b6 = 0x0;
    *(uint8_t*)0x6b5 = 0x0;
    *(uint8_t*)0x6b4 = 0x0;
    *(uint8_t*)0x6b3 = 0x0;
    *(uint8_t*)0x6b2 = 0x0;
    *(uint8_t*)0x6b1 = 0x0;
    *(uint128_t*)0x6b0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6af = 0x0;
    *(uint8_t*)0x6ae = 0x0;
    *(uint8_t*)0x6ad = 0x0;
    *(uint8_t*)0x6ac = 0x0;
    *(uint8_t*)0x6ab = 0x0;
    *(uint8_t*)0x6aa = 0x0;
    *(uint8_t*)0x6a9 = 0x0;
    *(uint8_t*)0x6a8 = 0x0;
    *(uint8_t*)0x6a7 = 0x0;
    *(uint8_t*)0x6a6 = 0x0;
    *(uint8_t*)0x6a5 = 0x0;
    *(uint8_t*)0x6a4 = 0x0;
    *(uint8_t*)0x6a3 = 0x0;
    *(uint8_t*)0x6a2 = 0x0;
    *(uint8_t*)0x6a1 = 0x0;
    *(uint128_t*)0x6a0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x69f = 0x0;
    *(uint8_t*)0x69e = 0x0;
    *(uint8_t*)0x69d = 0x0;
    *(uint8_t*)0x69c = 0x0;
    *(uint8_t*)0x69b = 0x0;
    *(uint8_t*)0x69a = 0x0;
    *(uint8_t*)0x699 = 0x0;
    *(uint8_t*)0x698 = 0x0;
    *(uint8_t*)0x697 = 0x0;
    *(uint8_t*)0x696 = 0x0;
    *(uint8_t*)0x695 = 0x0;
    *(uint8_t*)0x694 = 0x0;
    *(uint8_t*)0x693 = 0x0;
    *(uint8_t*)0x692 = 0x0;
    *(uint8_t*)0x691 = 0x0;
    *(uint128_t*)0x690 = 0x0;
```
