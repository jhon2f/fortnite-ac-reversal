# Devirtualized pseudocode — chain bdll_1803d1502

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1502` |
| seed | `0xb03c9667e69f37ba` |
| insns_emulated | `3241` |
| expected_insns | `3180` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dfaf3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2853 |
| raw mem_writes | 3100 |
| stmts after lifting | 5953 |
| constant-only writes before fold | 3558 |
| constant-only writes after fold  | 3558 |
| byte-stores coalesced | 318 |
| stmts killed by DCE | 2485 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff230
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2898)
    t2 = (v2910 - v2900)
    t3 = (v2920 + v2912)
    t4 = zext<?>(v3002)
    t5 = (v3123 - v2908)
    t6 = (v3152 >> 0x28)
    t7 = (0x8 + v2987)
    t8 = (v3161 & v3163)
    t9 = zext<?>(v3180)
   t10 = zext<?>(v3183)
   t11 = (v3184 << 0x28)
   t12 = (v3165 - v2908)
   t13 = (v3210 + v3203)
   t14 = (v2898 - v3508)
   t15 = (v3510 + v3501)
   t16 = (v3526 + v3518)
   t17 = (v2987 + 0x10)
   t18 = (v4018 & v4026)
   t19 = zext<?>(v4043)
   t20 = (v4044 << 0x28)
   t21 = (v4028 - v3731)
   t22 = (v4061 + v4052)
   t23 = (v4789 ^ v4785)
   t24 = (v4791 * v4785)
   t25 = (v4802 >> 0x3c)
   t26 = (v4811 >> 0x20)
   t27 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t28 = (v4829 ^ v4827)
   t29 = (v4831 * v4827)
   t30 = (v4842 >> 0x3c)
   t31 = (v4851 >> 0x20)
   t32 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t33 = (v4820 ^ v4798)
   t34 = (v4867 * v4785)
   t35 = (v4860 ^ v4838)
   t36 = (v4878 * v4827)
   t37 = (v4885 ^ v4874)
   t38 = (v4896 ^ v4889)
   t39 = (v4907 ^ v4905)
   t40 = (v4909 * v4905)
   t41 = (v4920 >> 0x3c)
   t42 = (v4929 >> 0x20)
   t43 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t44 = (v4938 ^ v4916)
   t45 = (v4945 * v4905)
   t46 = (v4952 ^ v4874)
   t47 = (v4963 ^ v4956)
   t48 = (v4974 ^ v4972)
   t49 = (v4976 * v4972)
   t50 = (v4987 >> 0x3c)
   t51 = (v4996 >> 0x20)
   t52 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
   t53 = (v4965 | v4898)
   t54 = (v5005 ^ v4983)
   t55 = (v5019 * v4972)
   t56 = (v5026 ^ v4874)
   t57 = (v5037 ^ v5030)
   t58 = (v5039 | v5012)
   t59 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
   t60 = (v5119 ^ v5117)
   t61 = (v5121 * v5117)
   t62 = (v5132 >> 0x3c)
   t63 = (v5141 >> 0x20)
   t64 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t65 = (v5150 ^ v5128)
   t66 = (v5157 * v5117)
   t67 = (v5164 ^ v4874)
   t68 = (v5204 + v5196)
   t69 = (v4787 - v5703)
   t70 = -(v5703)
   t71 = (v5838 - v5840)
   t72 = (v5868 + v5840)
   t73 = (v5944 * v2974)
   t74 = (v6941 + v6933)
   t75 = (v8340 + v7775)
   t76 = (v8342 + v8333)
   t77 = (v8372 - v8324)
   t78 = (v8350 - v7853)
   t79 = (v8960 ^ v8956)
   t80 = (v8962 * v8956)
   t81 = (v8973 >> 0x3c)
   t82 = (v8982 >> 0x20)
   t83 = (v8984 >> (zext<64>(extract<7:0>(v8975)) & 0x3f))
   t84 = (v9000 ^ v8998)
   t85 = (v9002 * v8998)
   t86 = (v9013 >> 0x3c)
   t87 = (v9022 >> 0x20)
   t88 = (v9024 >> (zext<64>(extract<7:0>(v9015)) & 0x3f))
   t89 = (v8991 ^ v8969)
   t90 = (v9038 * v8956)
   t91 = (v9031 ^ v9009)
   t92 = (v9049 * v8998)
   t93 = (v9056 ^ v9045)
   t94 = (v9067 ^ v9060)
   t95 = (v9078 ^ v9076)
   t96 = (v9080 * v9076)
   t97 = (v9091 >> 0x3c)
   t98 = (v9100 >> 0x20)
   t99 = (v9102 >> (zext<64>(extract<7:0>(v9093)) & 0x3f))
  t100 = (v9109 ^ v9087)
  t101 = (v9116 * v9076)
  t102 = (v9123 ^ v9045)
  t103 = (v9134 ^ v9127)
  t104 = (v9136 | v9069)
  t105 = concat(extract<63:8>(v9069), ((v9194 == 1) ? 0x1 : 0x0))
  t106 = concat(extract<63:8>(v9069), 0x0)
  t107 = (v9207 ^ v9205)
  t108 = (v9209 * v9205)
  t109 = (v9220 >> 0x3c)
  t110 = (v9229 >> 0x20)
  t111 = (v9231 >> (zext<64>(extract<7:0>(v9222)) & 0x3f))
  t112 = (v9238 ^ v9216)
  t113 = (v9245 * v9205)
  t114 = (v9252 ^ v9045)
  t115 = concat(0x0, ((v9271 == 1) ? 0x1 : 0x0))
  t116 = (v9301 ^ v9299)
  t117 = (v9303 * v9299)
  t118 = (v9314 >> 0x3c)
  t119 = (v9323 >> 0x20)
  t120 = (v9325 >> (zext<64>(extract<7:0>(v9316)) & 0x3f))
  t121 = (v9332 ^ v9310)
  t122 = (v9339 * v9299)
  t123 = (v9346 ^ v9045)
  t124 = (v9451 + v9399)
  t125 = (v10625 - v10623)
  t126 = (v10704 + v10623)
  t127 = (v10771 - v10764)
  t128 = (v10781 + v10773)
  t129 = (v10791 + v10797)
  t130 = (v10980 * v10924)
  t131 = zext<?>(v11158)
  t132 = -(v11159)
  t133 = (v11275 + v9350)
  t134 = (v11277 + v11267)
  t135 = zext<?>(v11699)
  t136 = zext<?>(v12030)
  t137 = zext<?>(v12091)
  t138 = zext<?>(v12152)
  t139 = zext<?>(v12183)
  t140 = zext<?>(v12304)
  t141 = concat(v11711, v11712, v11713, v11714, v11715, v11716, v11717, v11718)
  t142 = zext<?>(v12596)
  t143 = (v12601 ^ v12599)
  t144 = (v12605 * v12599)
  t145 = (v12616 >> 0x3c)
  t146 = (v12625 >> 0x20)
  t147 = (v12627 >> (zext<64>(extract<7:0>(v12618)) & 0x3f))
  t148 = (v12634 ^ v12612)
  t149 = (v12652 ^ v12650)
  t150 = (v12656 * v12650)
  t151 = (v12667 >> 0x3c)
  t152 = (v12676 >> 0x20)
  t153 = (v12678 >> (zext<64>(extract<7:0>(v12669)) & 0x3f))
  t154 = (v12648 * v12599)
  t155 = (v12685 ^ v12663)
  t156 = (v12696 * v12650)
  t157 = (v12703 ^ v12692)
  t158 = (v12718 ^ v12716)
  t159 = (v12731 * v12716)
  t160 = (v12742 >> 0x3c)
  t161 = (v12751 >> 0x20)
  t162 = (v12753 >> (zext<64>(extract<7:0>(v12744)) & 0x3f))
  t163 = (v12767 ^ v12707)
  t164 = (v12760 ^ v12738)
  t165 = (v12776 * v12716)
  t166 = (v12783 ^ v12714)
  t167 = (v12805 ^ v12787)
  t168 = (v12816 ^ v12814)
  t169 = (v12818 * v12814)
  t170 = (v12829 >> 0x3c)
  t171 = (v12838 >> 0x20)
  t172 = (v12840 >> (zext<64>(extract<7:0>(v12831)) & 0x3f))
  t173 = (v12847 ^ v12825)
  t174 = (v12854 * v12814)
  t175 = (v12861 ^ v12714)
  t176 = concat(0x0, ((v12887 == 0) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v12887 == 1) ? 0x1 : 0x0))
  t178 = (v12807 | v12769)
  t179 = concat(0x0, ((v12925 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((v12925 == 0) ? 0x1 : 0x0))
  t181 = zext<?>(v12942)
  t182 = (v12588 * v12943)
  t183 = (v13015 - v12961)
  t184 = (v12961 + v12568)
  t185 = (v13917 & v13913)
  t186 = zext<?>(v13926)
  t187 = zext<?>(v13929)
  t188 = (v13937 >> 0x12)
  t189 = (v13941 & v13913)
  t190 = (v13955 << 0x17)
  t191 = (v13957 | v13930)
  t192 = (v13973 >> 0x25)
  t193 = (v13964 >> 0x1)
  t194 = zext<?>(v14000)
  t195 = zext<?>(v14003)
  t196 = zext<?>(v14011)
  t197 = (v14022 & v14020)
  t198 = (0x40 + v13971)
  t199 = (v14042 & v14020)
  t200 = zext<?>(v14059)
  t201 = (v14060 << 0x25)
  t202 = (v14044 - v13011)
  t203 = (v14075 + v14068)
  t204 = (v14711 >> 0x24)
  t205 = (v14720 & v14691)
  t206 = (v14768 * v13919)
  t207 = (v14774 << 0x12)
  t208 = (v14761 * v14713)
  t209 = zext<?>(v14807)
  t210 = (v14808 * v14682)
  t211 = (v14832 * v13919)
  t212 = (v14801 * v13948)
  t213 = (v14847 * v13948)
  t214 = (v14791 & v14862)
  t215 = (v14793 & v14862)
  t216 = (v14770 >> 0x12)
  t217 = (v14892 * v13108)
  t218 = concat(0x0, (((~(v14912) & ~(v14916)) == 1) ? 0x1 : 0x0))
  t219 = (v14849 + v14815)
  t220 = (v14920 + v14803)
  t221 = (v14928 + v14899)
  t222 = (v14944 + v14878)
  t223 = (v14960 + v14952)
  t224 = (v14936 << 0x12)
  t225 = (v14968 + v14918)
  t226 = (v14991 + v14976)
  t227 = (v15007 << 0x24)
  t228 = (v15009 | v14871)
  t229 = (v15016 + v15023)
  t230 = (v15016 & v15023)
  t231 = (v15025 - v15027)
  t232 = (v14999 >> 0x1)
  t233 = zext<?>(v15053)
  t234 = zext<?>(v15056)
  t235 = zext<?>(v15064)
  t236 = (v15034 & v15073)
  t237 = zext<?>(v15090)
  t238 = (0x48 + v15036)
  t239 = (v15036 & v15073)
  t240 = zext<?>(v15116)
  t241 = (v15099 & v15073)
  t242 = zext<?>(v15142)
  t243 = (v15143 << 0x25)
  t244 = (v15125 - v15158)
  t245 = (v15160 + v15151)
  t246 = (v15117 << 0x25)
  t247 = (v15188 | v15101)
  t248 = (v15324 - v15210)
  t249 = (v15616 - v15326)
  t250 = (v15628 ^ v15626)
  t251 = (v15630 * v15626)
  t252 = (v15641 >> 0x3c)
  t253 = (v15650 >> 0x20)
  t254 = (v15652 >> (zext<64>(extract<7:0>(v15643)) & 0x3f))
  t255 = (v15668 + v15339)
  t256 = (v15659 ^ v15637)
  t257 = (v15682 * v15626)
  t258 = (v15689 ^ v12714)
  t259 = (v15700 + v15693)
  t260 = (v15702 * v15723)
  t261 = (v15710 - v15725)
  t262 = (v15737 + v15729)
  t263 = (v15787 ^ v15783)
  t264 = (v15789 * v15783)
  t265 = (v15800 >> 0x3c)
  t266 = (v15809 >> 0x20)
  t267 = (v15811 >> (zext<64>(extract<7:0>(v15802)) & 0x3f))
  t268 = (v15818 ^ v15796)
  t269 = (v15837 * v15783)
  t270 = (v15850 ^ v15848)
  t271 = (v15852 * v15848)
  t272 = (v15863 >> 0x3c)
  t273 = (v15872 >> 0x20)
  t274 = (v15874 >> (zext<64>(extract<7:0>(v15865)) & 0x3f))
  t275 = (v15881 ^ v15859)
  t276 = (v15888 * v15848)
  t277 = (v15844 ^ v15895)
  t278 = (v15785 ^ v15906)
  t279 = (v15910 * v15906)
  t280 = (v15921 >> 0x3c)
  t281 = (v15930 >> 0x20)
  t282 = (v15932 >> (zext<64>(extract<7:0>(v15923)) & 0x3f))
  t283 = (v15946 ^ v15899)
  t284 = (v15939 ^ v15917)
  t285 = (v15968 * v15906)
  t286 = (v15975 ^ v15895)
  t287 = (v15988 ^ v15986)
  t288 = (v15992 * v15986)
  t289 = (v16003 >> 0x3c)
  t290 = (v16012 >> 0x20)
  t291 = (v16014 >> (zext<64>(extract<7:0>(v16005)) & 0x3f))
  t292 = (v16028 ^ v15979)
  t293 = (v16021 ^ v15999)
  t294 = (v16050 * v15986)
  t295 = (v16057 ^ v15895)
  t296 = (v16068 ^ v16061)
  t297 = (v16131 - v15829)
  t298 = (v16147 | v15955)
  t299 = (v16149 | v16077)
  t300 = concat(0x0, ((v16161 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v16167)
  t302 = (v16190 ^ v16188)
  t303 = (v16192 * v16188)
  t304 = (v16203 >> 0x3c)
  t305 = (v16212 >> 0x20)
  t306 = (v16214 >> (zext<64>(extract<7:0>(v16205)) & 0x3f))
  t307 = (v16221 ^ v16199)
  t308 = (v16228 * v16188)
  t309 = (v16235 ^ v15895)
  t310 = (v15829 + v16145)
  t311 = (v16239 - v16246)
  t312 = (v16296 + v16248)
  t313 = (v16298 * v16175)
  t314 = (v16145 + v16335)
  t315 = (v16335 + v16246)
  t316 = (v16339 + v15829)
  t317 = -(v16377)
  t318 = (v16423 - v16415)
  t319 = (v16437 ^ v16433)
  t320 = (v16439 * v16433)
  t321 = (v16450 >> 0x3c)
  t322 = (v16459 >> 0x20)
  t323 = (v16461 >> (zext<64>(extract<7:0>(v16452)) & 0x3f))
  t324 = (v16475 + v16425)
  t325 = (v16468 ^ v16446)
  t326 = (v16485 * v16433)
  t327 = (v16498 ^ v16496)
  t328 = (v16500 * v16496)
  t329 = (v16511 >> 0x3c)
  t330 = (v16520 >> 0x20)
  t331 = (v16522 >> (zext<64>(extract<7:0>(v16513)) & 0x3f))
  t332 = (v16529 ^ v16507)
  t333 = (v16536 * v16496)
  t334 = (v16543 ^ v16492)
  t335 = (v16556 ^ v16554)
  t336 = (v16558 * v16554)
  t337 = (v16569 >> 0x3c)
  t338 = (v16578 >> 0x20)
  t339 = (v16580 >> (zext<64>(extract<7:0>(v16571)) & 0x3f))
  t340 = (v16594 ^ v16547)
  t341 = (v16587 ^ v16565)
  t342 = (v16603 * v16554)
  t343 = (v16610 ^ v16492)
  t344 = (v16621 ^ v16614)
  t345 = (v16623 | v16596)
  t346 = (v16639 ^ v16637)
  t347 = (v16641 * v16637)
  t348 = (v16652 >> 0x3c)
  t349 = (v16661 >> 0x20)
  t350 = (v16663 >> (zext<64>(extract<7:0>(v16654)) & 0x3f))
  t351 = (v16670 ^ v16648)
  t352 = (v16677 * v16637)
  t353 = (v16684 ^ v16492)
  t354 = (v16695 ^ v16688)
  t355 = (v16697 | v16630)
  t356 = concat(0x0, ((v16753 == 1) ? 0x1 : 0x0))
  t357 = (v16435 ^ v16763)
  t358 = (v16765 * v16763)
  t359 = (v16776 >> 0x3c)
  t360 = (v16785 >> 0x20)
  t361 = (v16787 >> (zext<64>(extract<7:0>(v16778)) & 0x3f))
  t362 = (v16794 ^ v16772)
  t363 = (v16810 * v16763)
  t364 = (v16817 ^ v16492)
  t365 = (v16821 - v16415)
  t366 = (v16855 + v16847)
  t367 = (v16986 - v16415)
  t368 = (v17029 + v17021)
  t369 = (v15829 + v13043)
  t370 = (v17039 + v16339)
  t371 = (v17079 + v17071)
  t372 = (v17182 | v16113)
  t373 = (v17246 | v12929)
  t374 = (v17253 | v17184)
  t375 = (v17609 - v17560)
  t376 = (v17619 + v17560)
  t377 = (v17869 - v17862)
  t378 = (v17879 * v17881)
  t379 = (v17906 - v17883)
  t380 = (v17922 + v17914)
  t381 = (v17862 + v17883)
  t382 = (v17871 - v17883)
  t383 = (v18026 * v18018)
  t384 = (v18034 - v18028)
  t385 = (v18018 - v18028)
  t386 = (v18111 | v15948)
  t387 = (v18113 | v16030)
  t388 = concat(extract<63:8>(v17972), ((v18152 == 0) ? 0x1 : 0x0))
  t389 = concat(extract<63:8>(v17972), (((v18152 == 0) ? 0x1 : 0x0) & 0x3a))
  t390 = zext<?>(v18232)
  t391 = (v18251 * v18130)
  t392 = (v18363 | v12889)
  t393 = (v18402 | v18365)
  t394 = zext<?>(v18424)
  t395 = (v18425 | v17184)
  t396 = (v18439 * v18385)
  t397 = (v18445 * v18441)
  t398 = (v18441 * v18451)
  t399 = (v18453 + v18389)
  t400 = (v18465 + v18447)
  t401 = (v18504 + v18487)
  t402 = (v18626 + v18622)
  t403 = (v18432 * v18686)
  t404 = (v18667 + v18694)
  t405 = (v18728 - v18709)
  t406 = (v18738 + v18730)
  t407 = (v18787 * v18769)
  t408 = (v18793 + v18789)
  t409 = (v18795 * v17184)
  t410 = (v18841 * v18888)
  t411 = (v18930 - v18922)
  t412 = (v18789 - v18803)
  t413 = (v18955 + v18963)
  t414 = (v18981 + v18973)
  t415 = (v18686 - v18694)
  t416 = (v19134 - v19152)
  t417 = (v19178 + v19170)
  t418 = (v19204 + v19196)
  t419 = -(v19306)
  t420 = (v19316 + v19306)
  t421 = (v19339 - v18907)
  t422 = (v19436 - v19438)
  t423 = (v19429 * v19440)
  t424 = (v19438 + v19448)
  t425 = -(v19452)
  t426 = (v19464 - v19466)
  t427 = (v19476 + v19468)
  t428 = (v19498 + v19490)
  t429 = (v19500 + v16967)
  t430 = (v19516 + v19466)
  t431 = (v19518 + v19454)
  t432 = (v19544 + v19542)
  t433 = (v19579 + v16821)
  t434 = (v19614 + v19606)
  t435 = (v19628 * v19630)
  t436 = (v19636 + v19630)
  t437 = (v19632 + v13082)
  t438 = (v19656 + v18803)
  t439 = (v19696 + v17106)
  t440 = (v19712 + v19704)
  t441 = extract<63:56>(v2059)
  t442 = extract<55:48>(v2059)
  t443 = extract<47:40>(v2059)
  t444 = extract<39:32>(v2059)
  t445 = extract<31:24>(v2059)
  t446 = extract<23:16>(v2059)
  t447 = extract<15:8>(v2059)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2056)
  t456 = extract<55:48>(v2056)
  t457 = extract<47:40>(v2056)
  t458 = extract<39:32>(v2056)
  t459 = extract<31:24>(v2056)
  t460 = extract<23:16>(v2056)
  t461 = extract<15:8>(v2056)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2049)
  t470 = extract<55:48>(v2049)
  t471 = extract<47:40>(v2049)
  t472 = extract<39:32>(v2049)
  t473 = extract<31:24>(v2049)
  t474 = extract<23:16>(v2049)
  t475 = extract<15:8>(v2049)
  t476 = extract<63:56>(v2055)
  t477 = extract<55:48>(v2055)
  t478 = extract<47:40>(v2055)
  t479 = extract<39:32>(v2055)
  t480 = extract<31:24>(v2055)
  t481 = extract<23:16>(v2055)
  t482 = extract<15:8>(v2055)
  t483 = extract<63:56>(v2054)
  t484 = extract<55:48>(v2054)
  t485 = extract<47:40>(v2054)
  t486 = extract<39:32>(v2054)
  t487 = extract<31:24>(v2054)
  t488 = extract<23:16>(v2054)
  t489 = extract<15:8>(v2054)
  t490 = extract<63:56>(v2051)
  t491 = extract<55:48>(v2051)
  t492 = extract<47:40>(v2051)
  t493 = extract<39:32>(v2051)
  t494 = extract<31:24>(v2051)
  t495 = extract<23:16>(v2051)
  t496 = extract<15:8>(v2051)
  t497 = extract<63:56>(v2247)
  t498 = extract<55:48>(v2247)
  t499 = extract<47:40>(v2247)
  t500 = extract<39:32>(v2247)
  t501 = extract<31:24>(v2247)
  t502 = extract<23:16>(v2247)
  t503 = extract<15:8>(v2247)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2053)
  t512 = extract<55:48>(v2053)
  t513 = extract<47:40>(v2053)
  t514 = extract<39:32>(v2053)
  t515 = extract<31:24>(v2053)
  t516 = extract<23:16>(v2053)
  t517 = extract<15:8>(v2053)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2805)
  t526 = extract<55:48>(v2805)
  t527 = extract<47:40>(v2805)
  t528 = extract<39:32>(v2805)
  t529 = extract<31:24>(v2805)
  t530 = extract<23:16>(v2805)
  t531 = extract<15:8>(v2805)
  t532 = extract<63:56>(v2831)
  t533 = extract<55:48>(v2831)
  t534 = extract<47:40>(v2831)
  t535 = extract<39:32>(v2831)
  t536 = extract<31:24>(v2831)
  t537 = extract<23:16>(v2831)
  t538 = extract<15:8>(v2831)
  t539 = extract<63:56>(v2844)
  t540 = extract<55:48>(v2844)
  t541 = extract<47:40>(v2844)
  t542 = extract<39:32>(v2844)
  t543 = extract<31:24>(v2844)
  t544 = extract<23:16>(v2844)
  t545 = extract<15:8>(v2844)
  t546 = extract<63:56>(v2974)
  t547 = extract<55:48>(v2974)
  t548 = extract<47:40>(v2974)
  t549 = extract<39:32>(v2974)
  t550 = extract<31:24>(v2974)
  t551 = extract<23:16>(v2974)
  t552 = extract<15:8>(v2974)
  t553 = extract<31:0>(v2057)
  t554 = extract<63:56>(v3003)
  t555 = extract<55:48>(v3003)
  t556 = extract<47:40>(v3003)
  t557 = extract<39:32>(v3003)
  t558 = (v3165 - 0x8)
  t559 = extract<31:0>(v3154)
  t560 = (v3180 + zext<?>(v3174))
  t561 = (v4028 - 0x10)
  t562 = (extract<31:0>(v3154) + zext<?>(v4037))
  t563 = extract<63:56>(v5168)
  t564 = extract<55:48>(v5168)
  t565 = extract<47:40>(v5168)
  t566 = extract<39:32>(v5168)
  t567 = extract<31:24>(v5168)
  t568 = extract<23:16>(v5168)
  t569 = extract<15:8>(v5168)
  t570 = extract<63:56>(v5872)
  t571 = extract<55:48>(v5872)
  t572 = extract<47:40>(v5872)
  t573 = extract<39:32>(v5872)
  t574 = extract<31:24>(v5872)
  t575 = extract<23:16>(v5872)
  t576 = extract<15:8>(v5872)
  t577 = extract<63:56>(v5952)
  t578 = extract<55:48>(v5952)
  t579 = extract<47:40>(v5952)
  t580 = extract<39:32>(v5952)
  t581 = extract<31:24>(v5952)
  t582 = extract<23:16>(v5952)
  t583 = extract<15:8>(v5952)
  t584 = extract<63:56>(v5812)
  t585 = extract<55:48>(v5812)
  t586 = extract<47:40>(v5812)
  t587 = extract<39:32>(v5812)
  t588 = extract<31:24>(v5812)
  t589 = extract<23:16>(v5812)
  t590 = extract<15:8>(v5812)
  t591 = extract<63:56>(v6764)
  t592 = extract<55:48>(v6764)
  t593 = extract<47:40>(v6764)
  t594 = extract<39:32>(v6764)
  t595 = extract<31:24>(v6764)
  t596 = extract<23:16>(v6764)
  t597 = extract<15:8>(v6764)
  t598 = extract<63:56>(v6790)
  t599 = extract<55:48>(v6790)
  t600 = extract<47:40>(v6790)
  t601 = extract<39:32>(v6790)
  t602 = extract<31:24>(v6790)
  t603 = extract<23:16>(v6790)
  t604 = extract<15:8>(v6790)
  t605 = extract<63:56>(v7276)
  t606 = extract<55:48>(v7276)
  t607 = extract<47:40>(v7276)
  t608 = extract<39:32>(v7276)
  t609 = extract<31:24>(v7276)
  t610 = extract<23:16>(v7276)
  t611 = extract<15:8>(v7276)
  t612 = extract<63:56>(v7658)
  t613 = extract<55:48>(v7658)
  t614 = extract<47:40>(v7658)
  t615 = extract<39:32>(v7658)
  t616 = extract<31:24>(v7658)
  t617 = extract<23:16>(v7658)
  t618 = extract<15:8>(v7658)
  t619 = extract<63:56>(v7671)
  t620 = extract<55:48>(v7671)
  t621 = extract<47:40>(v7671)
  t622 = extract<39:32>(v7671)
  t623 = extract<31:24>(v7671)
  t624 = extract<23:16>(v7671)
  t625 = extract<15:8>(v7671)
  t626 = extract<63:56>(v7697)
  t627 = extract<55:48>(v7697)
  t628 = extract<47:40>(v7697)
  t629 = extract<39:32>(v7697)
  t630 = extract<31:24>(v7697)
  t631 = extract<23:16>(v7697)
  t632 = extract<15:8>(v7697)
  t633 = extract<63:56>(v7710)
  t634 = extract<55:48>(v7710)
  t635 = extract<47:40>(v7710)
  t636 = extract<39:32>(v7710)
  t637 = extract<31:24>(v7710)
  t638 = extract<23:16>(v7710)
  t639 = extract<15:8>(v7710)
  t640 = extract<63:56>(v7723)
  t641 = extract<55:48>(v7723)
  t642 = extract<47:40>(v7723)
  t643 = extract<39:32>(v7723)
  t644 = extract<31:24>(v7723)
  t645 = extract<23:16>(v7723)
  t646 = extract<15:8>(v7723)
  t647 = extract<63:56>(v7736)
  t648 = extract<55:48>(v7736)
  t649 = extract<47:40>(v7736)
  t650 = extract<39:32>(v7736)
  t651 = extract<31:24>(v7736)
  t652 = extract<23:16>(v7736)
  t653 = extract<15:8>(v7736)
  t654 = extract<63:56>(v7762)
  t655 = extract<55:48>(v7762)
  t656 = extract<47:40>(v7762)
  t657 = extract<39:32>(v7762)
  t658 = extract<31:24>(v7762)
  t659 = extract<23:16>(v7762)
  t660 = extract<15:8>(v7762)
  t661 = extract<63:56>(v7775)
  t662 = extract<55:48>(v7775)
  t663 = extract<47:40>(v7775)
  t664 = extract<39:32>(v7775)
  t665 = extract<31:24>(v7775)
  t666 = extract<23:16>(v7775)
  t667 = extract<15:8>(v7775)
  t668 = extract<63:56>(v7788)
  t669 = extract<55:48>(v7788)
  t670 = extract<47:40>(v7788)
  t671 = extract<39:32>(v7788)
  t672 = extract<31:24>(v7788)
  t673 = extract<23:16>(v7788)
  t674 = extract<15:8>(v7788)
  t675 = (v9256 - v9263)
  t676 = extract<63:56>(v9350)
  t677 = extract<55:48>(v9350)
  t678 = extract<47:40>(v9350)
  t679 = extract<39:32>(v9350)
  t680 = extract<31:24>(v9350)
  t681 = extract<23:16>(v9350)
  t682 = extract<15:8>(v9350)
  t683 = extract<63:56>(v10708)
  t684 = extract<55:48>(v10708)
  t685 = extract<47:40>(v10708)
  t686 = extract<39:32>(v10708)
  t687 = extract<31:24>(v10708)
  t688 = extract<23:16>(v10708)
  t689 = extract<15:8>(v10708)
  t690 = extract<63:56>(v10743)
  t691 = extract<55:48>(v10743)
  t692 = extract<47:40>(v10743)
  t693 = extract<39:32>(v10743)
  t694 = extract<31:24>(v10743)
  t695 = extract<23:16>(v10743)
  t696 = extract<15:8>(v10743)
  t697 = extract<63:56>(v10805)
  t698 = extract<55:48>(v10805)
  t699 = extract<47:40>(v10805)
  t700 = extract<39:32>(v10805)
  t701 = extract<31:24>(v10805)
  t702 = extract<23:16>(v10805)
  t703 = extract<15:8>(v10805)
  t704 = (extract<31:0>(v10924) * 0xbdbabe3f)
  t705 = extract<63:56>(v11177)
  t706 = extract<55:48>(v11177)
  t707 = extract<47:40>(v11177)
  t708 = extract<39:32>(v11177)
  t709 = extract<31:24>(v11158)
  t710 = extract<23:16>(v11158)
  t711 = extract<15:8>(v11158)
  t712 = concat(v11221, v11222, v11223, v11224, v11225, v11226, v11227, v11228, v11186, v11187, v11188, v11189, v11190, v11191, v11192, v11193)
  t713 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v10914, v10915, v10916, v10917, v10918, v10919, v10920, v10921)
  t714 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t715 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v10814, v10815, v10816, v10817, v10818, v10819, v10820, v10821)
  t716 = concat(v10752, v10753, v10754, v10755, v10756, v10757, v10758, v10759, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t717 = concat(v10717, v10718, v10719, v10720, v10721, v10722, v10723, v10724, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t718 = extract<63:56>(v11609)
  t719 = extract<55:48>(v11609)
  t720 = extract<47:40>(v11609)
  t721 = extract<39:32>(v11609)
  t722 = extract<31:24>(v11609)
  t723 = extract<23:16>(v11609)
  t724 = extract<15:8>(v11609)
  t725 = extract<31:0>(v12544)
  t726 = extract<63:56>(v12654)
  t727 = extract<55:48>(v12654)
  t728 = extract<47:40>(v12654)
  t729 = extract<39:32>(v12654)
  t730 = extract<63:56>(v12714)
  t731 = extract<55:48>(v12714)
  t732 = extract<47:40>(v12714)
  t733 = extract<39:32>(v12714)
  t734 = extract<31:24>(v12714)
  t735 = extract<23:16>(v12714)
  t736 = extract<15:8>(v12714)
  t737 = (v12865 - v12872)
  t738 = (extract<31:0>(v12904) & extract<31:0>(v12927))
  t739 = extract<63:56>(v12943)
  t740 = extract<55:48>(v12943)
  t741 = extract<47:40>(v12943)
  t742 = extract<39:32>(v12943)
  t743 = extract<31:24>(v12942)
  t744 = extract<23:16>(v12942)
  t745 = extract<15:8>(v12942)
  t746 = extract<63:56>(v13069)
  t747 = extract<55:48>(v13069)
  t748 = extract<47:40>(v13069)
  t749 = extract<39:32>(v13069)
  t750 = extract<31:24>(v13069)
  t751 = extract<23:16>(v13069)
  t752 = extract<15:8>(v13069)
  t753 = extract<63:56>(v13095)
  t754 = extract<55:48>(v13095)
  t755 = extract<47:40>(v13095)
  t756 = extract<39:32>(v13095)
  t757 = extract<31:24>(v13095)
  t758 = extract<23:16>(v13095)
  t759 = extract<15:8>(v13095)
  t760 = extract<63:56>(v13108)
  t761 = extract<55:48>(v13108)
  t762 = extract<47:40>(v13108)
  t763 = extract<39:32>(v13108)
  t764 = extract<31:24>(v13108)
  t765 = extract<23:16>(v13108)
  t766 = extract<15:8>(v13108)
  t767 = extract<63:56>(v13121)
  t768 = extract<55:48>(v13121)
  t769 = extract<47:40>(v13121)
  t770 = extract<39:32>(v13121)
  t771 = extract<31:24>(v13121)
  t772 = extract<23:16>(v13121)
  t773 = extract<15:8>(v13121)
  t774 = extract<63:56>(v13147)
  t775 = extract<55:48>(v13147)
  t776 = extract<47:40>(v13147)
  t777 = extract<39:32>(v13147)
  t778 = extract<31:24>(v13147)
  t779 = extract<23:16>(v13147)
  t780 = extract<15:8>(v13147)
  t781 = extract<31:0>(v13919)
  t782 = (v13926 << 0x5)
  t783 = extract<63:56>(v13975)
  t784 = extract<55:48>(v13975)
  t785 = extract<47:40>(v13975)
  t786 = extract<39:32>(v13975)
  t787 = extract<31:24>(v13975)
  t788 = extract<23:16>(v13975)
  t789 = extract<15:8>(v13975)
  t790 = extract<31:0>((v13993 + v13975))
  t791 = (extract<31:0>(v13993) & extract<31:0>(v13975))
  t792 = (v14000 - v14003)
  t793 = extract<63:56>(v14024)
  t794 = extract<55:48>(v14024)
  t795 = extract<47:40>(v14024)
  t796 = extract<39:32>(v14024)
  t797 = extract<31:24>(v14024)
  t798 = extract<23:16>(v14024)
  t799 = extract<15:8>(v14024)
  t800 = (v14044 - 0x40)
  t801 = (v14011 + zext<?>(v14053))
  t802 = (extract<31:0>(v14713) >> 0x12)
  t803 = -(v14864)
  t804 = extract<31:0>((v15044 + v15051))
  t805 = (extract<31:0>(v15044) & extract<31:0>(v15051))
  t806 = (v15053 - v15056)
  t807 = (v15075 - v14024)
  t808 = (v15064 + zext<?>(v15084))
  t809 = (v15075 - v15101)
  t810 = (v15090 - zext<?>(v15110))
  t811 = (v15125 - 0x48)
  t812 = (v15116 + zext<?>(v15134))
  t813 = extract<63:56>(v15202)
  t814 = extract<55:48>(v15202)
  t815 = extract<47:40>(v15202)
  t816 = extract<39:32>(v15202)
  t817 = extract<31:24>(v15202)
  t818 = extract<23:16>(v15202)
  t819 = extract<15:8>(v15202)
  t820 = extract<63:56>(v15693)
  t821 = extract<55:48>(v15693)
  t822 = extract<47:40>(v15693)
  t823 = extract<39:32>(v15693)
  t824 = extract<31:24>(v15693)
  t825 = extract<23:16>(v15693)
  t826 = extract<15:8>(v15693)
  t827 = extract<63:56>(v15948)
  t828 = extract<55:48>(v15948)
  t829 = extract<47:40>(v15948)
  t830 = extract<39:32>(v15948)
  t831 = extract<31:24>(v15948)
  t832 = extract<23:16>(v15948)
  t833 = extract<15:8>(v15948)
  t834 = extract<63:56>(v16030)
  t835 = extract<55:48>(v16030)
  t836 = extract<47:40>(v16030)
  t837 = extract<39:32>(v16030)
  t838 = extract<31:24>(v16030)
  t839 = extract<23:16>(v16030)
  t840 = extract<15:8>(v16030)
  t841 = extract<63:56>(v16070)
  t842 = extract<55:48>(v16070)
  t843 = extract<47:40>(v16070)
  t844 = extract<39:32>(v16070)
  t845 = extract<31:24>(v16070)
  t846 = extract<23:16>(v16070)
  t847 = extract<15:8>(v16070)
  t848 = (extract<31:0>(v16165) & 0x1)
  t849 = extract<63:56>(v16168)
  t850 = extract<55:48>(v16168)
  t851 = extract<47:40>(v16168)
  t852 = extract<39:32>(v16168)
  t853 = extract<31:24>(v16167)
  t854 = extract<23:16>(v16167)
  t855 = extract<15:8>(v16167)
  t856 = extract<63:56>(v16339)
  t857 = extract<55:48>(v16339)
  t858 = extract<47:40>(v16339)
  t859 = extract<39:32>(v16339)
  t860 = extract<31:24>(v16339)
  t861 = extract<23:16>(v16339)
  t862 = extract<15:8>(v16339)
  t863 = extract<63:56>(v16821)
  t864 = extract<55:48>(v16821)
  t865 = extract<47:40>(v16821)
  t866 = extract<39:32>(v16821)
  t867 = extract<31:24>(v16821)
  t868 = extract<23:16>(v16821)
  t869 = extract<15:8>(v16821)
  t870 = extract<63:56>(v17106)
  t871 = extract<55:48>(v17106)
  t872 = extract<47:40>(v17106)
  t873 = extract<39:32>(v17106)
  t874 = extract<31:24>(v17106)
  t875 = extract<23:16>(v17106)
  t876 = extract<15:8>(v17106)
  t877 = extract<63:56>(v17184)
  t878 = extract<55:48>(v17184)
  t879 = extract<47:40>(v17184)
  t880 = extract<39:32>(v17184)
  t881 = extract<31:24>(v17184)
  t882 = extract<23:16>(v17184)
  t883 = extract<15:8>(v17184)
  t884 = extract<63:56>(v17267)
  t885 = extract<55:48>(v17267)
  t886 = extract<47:40>(v17267)
  t887 = extract<39:32>(v17267)
  t888 = extract<31:24>(v17267)
  t889 = extract<23:16>(v17267)
  t890 = extract<15:8>(v17267)
  t891 = extract<63:56>(v18156)
  t892 = extract<55:48>(v18156)
  t893 = extract<47:40>(v18156)
  t894 = extract<39:32>(v18156)
  t895 = extract<31:24>(v18156)
  t896 = extract<23:16>(v18156)
  t897 = extract<15:8>(v18156)
  t898 = extract<63:56>(v17623)
  t899 = extract<55:48>(v17623)
  t900 = extract<47:40>(v17623)
  t901 = extract<39:32>(v17623)
  t902 = extract<31:24>(v17623)
  t903 = extract<23:16>(v17623)
  t904 = extract<15:8>(v17623)
  t905 = extract<63:56>(v17972)
  t906 = extract<55:48>(v17972)
  t907 = extract<47:40>(v17972)
  t908 = extract<39:32>(v17972)
  t909 = extract<31:24>(v17972)
  t910 = extract<23:16>(v17972)
  t911 = extract<15:8>(v17972)
  t912 = extract<63:56>(v18109)
  t913 = extract<55:48>(v18109)
  t914 = extract<47:40>(v18109)
  t915 = extract<39:32>(v18109)
  t916 = extract<31:24>(v18109)
  t917 = extract<23:16>(v18109)
  t918 = extract<15:8>(v18109)
  t919 = (((v18152 == 0) ? 0x1 : 0x0) & 0x3a)
  t920 = zext<?>(v18231)
  t921 = extract<63:56>(v18262)
  t922 = extract<55:48>(v18262)
  t923 = extract<47:40>(v18262)
  t924 = extract<39:32>(v18262)
  t925 = extract<31:24>(v18262)
  t926 = extract<23:16>(v18262)
  t927 = extract<15:8>(v18262)
  t928 = extract<63:56>(v18320)
  t929 = extract<55:48>(v18320)
  t930 = extract<47:40>(v18320)
  t931 = extract<39:32>(v18320)
  t932 = extract<31:24>(v18320)
  t933 = extract<23:16>(v18320)
  t934 = extract<15:8>(v18320)
  t935 = extract<63:56>(v18365)
  t936 = extract<55:48>(v18365)
  t937 = extract<47:40>(v18365)
  t938 = extract<39:32>(v18365)
  t939 = extract<31:24>(v18365)
  t940 = extract<23:16>(v18365)
  t941 = extract<15:8>(v18365)
  t942 = extract<63:56>(v18404)
  t943 = extract<55:48>(v18404)
  t944 = extract<47:40>(v18404)
  t945 = extract<39:32>(v18404)
  t946 = extract<31:24>(v18404)
  t947 = extract<23:16>(v18404)
  t948 = extract<15:8>(v18404)
  t949 = (v12942 & extract<31:0>(v18404))
  t950 = extract<63:56>(v18646)
  t951 = extract<55:48>(v18646)
  t952 = extract<47:40>(v18646)
  t953 = extract<39:32>(v18646)
  t954 = extract<31:24>(v18646)
  t955 = extract<23:16>(v18646)
  t956 = extract<15:8>(v18646)
  t957 = extract<63:56>(v18694)
  t958 = extract<55:48>(v18694)
  t959 = extract<47:40>(v18694)
  t960 = extract<39:32>(v18694)
  t961 = extract<31:24>(v18694)
  t962 = extract<23:16>(v18694)
  t963 = extract<15:8>(v18694)
  t964 = extract<63:56>(v18709)
  t965 = extract<55:48>(v18709)
  t966 = extract<47:40>(v18709)
  t967 = extract<39:32>(v18709)
  t968 = extract<31:24>(v18709)
  t969 = extract<23:16>(v18709)
  t970 = extract<15:8>(v18709)
  t971 = extract<63:56>(v18769)
  t972 = extract<55:48>(v18769)
  t973 = extract<47:40>(v18769)
  t974 = extract<39:32>(v18769)
  t975 = extract<31:24>(v18769)
  t976 = extract<23:16>(v18769)
  t977 = extract<15:8>(v18769)
  t978 = extract<63:56>(v18907)
  t979 = extract<55:48>(v18907)
  t980 = extract<47:40>(v18907)
  t981 = extract<39:32>(v18907)
  t982 = extract<31:24>(v18907)
  t983 = extract<23:16>(v18907)
  t984 = extract<15:8>(v18907)
  t985 = extract<63:56>(v19220)
  t986 = extract<55:48>(v19220)
  t987 = extract<47:40>(v19220)
  t988 = extract<39:32>(v19220)
  t989 = extract<31:24>(v19220)
  t990 = extract<23:16>(v19220)
  t991 = extract<15:8>(v19220)
  t992 = extract<63:56>(v19320)
  t993 = extract<55:48>(v19320)
  t994 = extract<47:40>(v19320)
  t995 = extract<39:32>(v19320)
  t996 = extract<31:24>(v19320)
  t997 = extract<23:16>(v19320)
  t998 = extract<15:8>(v19320)
  t999 = extract<63:56>(v19371)
  t1000 = extract<55:48>(v19371)
  t1001 = extract<47:40>(v19371)
  t1002 = extract<39:32>(v19371)
  t1003 = extract<31:24>(v19371)
  t1004 = extract<23:16>(v19371)
  t1005 = extract<15:8>(v19371)
  t1006 = extract<63:56>(v19558)
  t1007 = extract<55:48>(v19558)
  t1008 = extract<47:40>(v19558)
  t1009 = extract<39:32>(v19558)
  t1010 = extract<31:24>(v19558)
  t1011 = extract<23:16>(v19558)
  t1012 = extract<15:8>(v19558)
  t1013 = extract<63:56>(v19587)
  t1014 = extract<55:48>(v19587)
  t1015 = extract<47:40>(v19587)
  t1016 = extract<39:32>(v19587)
  t1017 = extract<31:24>(v19587)
  t1018 = extract<23:16>(v19587)
  t1019 = extract<15:8>(v19587)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180da9aef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180850ed4: mov rbp, rsp
    rbp = v2770;

    // 0x180850ede: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180850ee6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180850ef2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180850efe: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180850f07: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180850f13: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180850f3f: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180850f47: add rax, r11
    rax = t1;

    // 0x180850f51: mov rcx, rbx
    rcx = v2908;

    // 0x180850f54: sub rcx, rax
    rcx = t2;

    // 0x180850f61: add rdx, rcx
    rdx = t3;

    // 0x180850f68: add rdx, rax
    rdx = v2900;

    // 0x180850f7a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180850f8a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180850f96: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x180850f9e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180850fad: mov eax, dword ptr [r12 + 0x178]
    rax = t4;

    // 0x180850fd2: mov rax, rcx
    rax = v2959;

    // 0x18085101e: mov rcx, r10
    rcx = v2987;

    // 0x180851021: sub rcx, rbx
    rcx = t5;

    // 0x180851030: mov r12, r10
    r12 = v2987;

    // 0x180851033: shr r12, 0x28
    r12 = t6;

    // 0x180851037: lea r8, [r10 + 8]
    r8 = t7;

    // 0x180851045: and r8, r15
    r8 = t8;

    // 0x18085104c: mov edx, r12d
    rdx = t9;

    // 0x18085104f: adc edx, 0
    rdx = t10;

    // 0x180851056: shl rdx, 0x28
    rdx = t11;

    // 0x18085105a: sub r8, rbx
    r8 = t12;

    // 0x18085105d: add r8, rdx
    r8 = t13;

    // 0x180851060: mov rdi, qword ptr [rax + rbx]
    rdi = v3121;

    // 0x180851068: mov rax, r14
    rax = v3121;

    // 0x180851077: mov rax, rdi
    rax = v3226;

    // 0x180851081: mov rax, rdi
    rax = v3226;

    // 0x18085108f: mov rax, r13
    rax = v3281;

    // 0x180851096: add rax, rbx
    rax = v3263;

    // 0x180851099: mov rsi, rax
    rsi = v3292;

    // 0x1808510b5: or rax, rcx
    rax = v3320;

    // 0x1808510c2: mov rdx, rax
    rdx = v3341;

    // 0x1808510cc: add rax, r14
    rax = v3121;

    // 0x1808510da: mov r9, rsi
    r9 = v3302;

    // 0x180851105: or r9, rax
    r9 = v3378;

    // 0x180851112: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x180851120: sub r11, r15
    r11 = t14;

    // 0x180851123: add r11, rax
    r11 = t15;

    // 0x180851130: add rax, r11
    rax = t16;

    // 0x18085113d: mov rbx, qword ptr [rbp - 8]
    rbx = v3029;

    // 0x180851141: mov rdi, rbx
    rdi = v3538;

    // 0x180851144: xor rdi, rsi
    rdi = v3536;

    // 0x18085114b: mov rcx, rdi
    rcx = v3549;

    // 0x180851152: mov rdx, rdi
    rdx = v3549;

    // 0x180851159: shr rdx, cl
    rdx = v3564;

    // 0x180851169: mov r11, rbx
    r11 = v3538;

    // 0x18085116c: mov r14, rbx
    r14 = v3538;

    // 0x18085116f: xor r11, rdi
    r11 = v3585;

    // 0x180851176: mov rcx, r11
    rcx = v3598;

    // 0x18085117d: mov rbx, r11
    rbx = v3598;

    // 0x1808511b8: mov rdi, r14
    rdi = v3589;

    // 0x1808511bb: xor rdi, rdx
    rdi = v3678;

    // 0x1808511c2: mov rcx, rdi
    rcx = v3689;

    // 0x1808511c9: mov r11, rdi
    r11 = v3689;

    // 0x1808511de: mov r9, rcx
    r9 = v3718;

    // 0x180851216: mov rdi, r14
    rdi = v3589;

    // 0x180851219: xor rdi, rsi
    rdi = v3796;

    // 0x180851220: mov rcx, rdi
    rcx = v3807;

    // 0x180851227: mov r8, rdi
    r8 = v3807;

    // 0x180851281: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2959;

    // 0x180851288: sub rcx, rax
    rcx = v3931;

    // 0x1808512a3: sub rsi, rdx
    rsi = v3964;

    // 0x1808512b3: add rax, r15
    rax = v3508;

    // 0x1808512b6: add rax, rdx
    rax = v3994;

    // 0x1808512b9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2972;

    // 0x1808512c5: add r10, 0x10
    r10 = t17;

    // 0x1808512d3: and r10, r8
    r10 = t18;

    // 0x1808512da: adc r12d, 0
    r12 = t19;

    // 0x1808512de: shl r12, 0x28
    r12 = t20;

    // 0x1808512e2: mov r13, r9
    r13 = v3731;

    // 0x1808512e5: sub r10, r9
    r10 = t21;

    // 0x1808512e8: add r10, r12
    r10 = t22;

    // 0x1808512eb: mov rax, rdx
    rax = v4016;

    // 0x1808512f6: mov rcx, rdx
    rcx = v4016;

    // 0x1808512f9: mov r14, rdx
    r14 = v4016;

    // 0x18085130b: mov rax, rcx
    rax = v4108;

    // 0x180851312: add rax, rdx
    rax = v4106;

    // 0x180851315: mov rdi, rax
    rdi = v4119;

    // 0x180851332: or rax, r9
    rax = v4145;

    // 0x180851335: mov r15, r9
    r15 = v4145;

    // 0x180851345: add rax, qword ptr [rbp - 0x28]
    rax = v3121;

    // 0x180851350: mov r8, rdi
    r8 = v4129;

    // 0x18085135a: mov r9, r14
    r9 = v4090;

    // 0x18085137f: or r8, rax
    r8 = v4192;

    // 0x180851390: mov rdi, r14
    rdi = v4090;

    // 0x180851393: xor rdi, rdx
    rdi = v4310;

    // 0x18085139a: mov rcx, rdi
    rcx = v4321;

    // 0x1808513a1: mov rax, rdi
    rax = v4321;

    // 0x1808513b5: mov r9, r14
    r9 = v4090;

    // 0x1808513b8: xor r9, r8
    r9 = v4350;

    // 0x1808513bf: mov rcx, r9
    rcx = v4361;

    // 0x1808513c6: mov r10, r9
    r10 = v4361;

    // 0x1808513e8: mov r8, r14
    r8 = v4090;

    // 0x1808513eb: xor r8, rdi
    r8 = v4412;

    // 0x1808513f2: mov rcx, r8
    rcx = v4423;

    // 0x1808513f9: mov rdx, r8
    rdx = v4423;

    // 0x180851417: mov r8, r14
    r8 = v4090;

    // 0x180851421: xor r8, rdi
    r8 = v4470;

    // 0x180851428: mov rcx, r8
    rcx = v4492;

    // 0x18085142f: mov r9, r8
    r9 = v4492;

    // 0x180851484: mov r9, r14
    r9 = v4090;

    // 0x180851487: xor r9, r8
    r9 = v4601;

    // 0x18085148e: mov rcx, r9
    rcx = v4612;

    // 0x180851495: mov r10, r9
    r10 = v4612;

    // 0x1808514c0: mov rsi, rax
    rsi = v4673;

    // 0x1808514d1: mov r8, qword ptr [rbp - 8]
    r8 = v3029;

    // 0x1808514d5: xor r8, rax
    r8 = v4693;

    // 0x1808514dc: mov rcx, r8
    rcx = v4704;

    // 0x1808514e3: mov rdi, r8
    rdi = v4704;

    // 0x1808514fb: sub rdi, rdx
    rdi = v4744;

    // 0x18085150f: add r12, rdx
    r12 = v4751;

    // 0x18085151c: mov r13, qword ptr [rbp - 0x98]
    r13 = v2805;

    // 0x180851523: mov rdi, r13
    rdi = v4787;

    // 0x180851526: xor rdi, rdx
    rdi = t23;

    // 0x180851529: imul rdi, rdx
    rdi = t24;

    // 0x18085152d: mov rcx, rdi
    rcx = v4798;

    // 0x180851530: shr rcx, 0x3c
    rcx = t25;

    // 0x180851534: mov rax, rdi
    rax = v4798;

    // 0x180851537: shr rax, 0x20
    rax = t26;

    // 0x18085153b: shr rax, cl
    rax = t27;

    // 0x180851548: mov r9, r13
    r9 = v4787;

    // 0x18085154b: xor r9, r8
    r9 = t28;

    // 0x18085154e: imul r9, r8
    r9 = t29;

    // 0x180851552: mov rcx, r9
    rcx = v4838;

    // 0x180851555: shr rcx, 0x3c
    rcx = t30;

    // 0x180851559: mov r10, r9
    r10 = v4838;

    // 0x18085155c: shr r10, 0x20
    r10 = t31;

    // 0x180851560: shr r10, cl
    r10 = t32;

    // 0x180851563: xor rax, rdi
    rax = t33;

    // 0x180851566: imul rax, rdx
    rax = t34;

    // 0x18085156a: xor r10, r9
    r10 = t35;

    // 0x18085156d: imul r10, r8
    r10 = t36;

    // 0x180851571: xor r10, rax
    r10 = t37;

    // 0x18085157e: xor rdx, r10
    rdx = t38;

    // 0x18085158b: mov r8, r13
    r8 = v4787;

    // 0x18085158e: xor r8, rdi
    r8 = t39;

    // 0x180851591: imul r8, rdi
    r8 = t40;

    // 0x180851595: mov rcx, r8
    rcx = v4916;

    // 0x180851598: shr rcx, 0x3c
    rcx = t41;

    // 0x18085159c: mov r9, r8
    r9 = v4916;

    // 0x18085159f: shr r9, 0x20
    r9 = t42;

    // 0x1808515a3: shr r9, cl
    r9 = t43;

    // 0x1808515a6: xor r9, r8
    r9 = t44;

    // 0x1808515a9: imul r9, rdi
    r9 = t45;

    // 0x1808515ad: xor r9, rax
    r9 = t46;

    // 0x1808515ba: xor rdi, r9
    rdi = t47;

    // 0x1808515c7: mov r9, r13
    r9 = v4787;

    // 0x1808515ca: xor r9, r8
    r9 = t48;

    // 0x1808515cd: imul r9, r8
    r9 = t49;

    // 0x1808515d1: mov rcx, r9
    rcx = v4983;

    // 0x1808515d4: shr rcx, 0x3c
    rcx = t50;

    // 0x1808515d8: mov r10, r9
    r10 = v4983;

    // 0x1808515db: shr r10, 0x20
    r10 = t51;

    // 0x1808515df: shr r10, cl
    r10 = t52;

    // 0x1808515e2: or rdi, rdx
    rdi = t53;

    // 0x1808515e5: xor r10, r9
    r10 = t54;

    // 0x1808515e8: imul r10, r8
    r10 = t55;

    // 0x1808515ec: xor r10, rax
    r10 = t56;

    // 0x1808515f9: xor rcx, r10
    rcx = t57;

    // 0x1808515fc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2885;

    // 0x180851602: mov r14, qword ptr [rbp - 0x18]
    r14 = v2857;

    // 0x180851613: sub rdx, r12
    rdx = v5059;

    // 0x180851622: or rcx, rdi
    rcx = t58;

    // 0x18085162a: sete cl
    rcx = t59;

    // 0x18085162f: mov r10, rcx
    r10 = v5097;

    // 0x180851640: mov r8, r13
    r8 = v4787;

    // 0x180851643: xor r8, rdi
    r8 = t60;

    // 0x180851646: imul r8, rdi
    r8 = t61;

    // 0x18085164a: mov rcx, r8
    rcx = v5128;

    // 0x18085164d: shr rcx, 0x3c
    rcx = t62;

    // 0x180851651: mov rsi, r8
    rsi = v5128;

    // 0x180851654: shr rsi, 0x20
    rsi = t63;

    // 0x180851658: shr rsi, cl
    rsi = t64;

    // 0x18085165b: xor rsi, r8
    rsi = t65;

    // 0x18085165e: imul rsi, rdi
    rsi = t66;

    // 0x180851662: xor rsi, rax
    rsi = t67;

    // 0x18085166c: mov rax, rsi
    rax = v5168;

    // 0x18085166f: sub rax, r12
    rax = v5186;

    // 0x180851672: sub rax, rdx
    rax = v5188;

    // 0x18085167f: add rdi, rax
    rdi = t68;

    // 0x18085168c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3121;

    // 0x180851690: mov r9, rsi
    r9 = v5216;

    // 0x180851693: xor r9, r8
    r9 = v5214;

    // 0x18085169a: mov rcx, r9
    rcx = v5227;

    // 0x1808516a1: mov r15, r9
    r15 = v5227;

    // 0x1808516bd: sub rax, r10
    rax = v5262;

    // 0x1808516c0: sub rax, r12
    rax = v5264;

    // 0x1808516d4: mov r9, rsi
    r9 = v5216;

    // 0x1808516d7: xor r9, r8
    r9 = v5291;

    // 0x1808516de: mov rcx, r9
    rcx = v5302;

    // 0x1808516e5: mov r11, r9
    r11 = v5302;

    // 0x180851710: mov r11, rsi
    r11 = v5216;

    // 0x180851713: xor r11, r9
    r11 = v5358;

    // 0x18085171a: mov rcx, r11
    rcx = v5369;

    // 0x180851721: mov rbx, r11
    rbx = v5369;

    // 0x180851742: mov r11, qword ptr [rbp - 0x20]
    r11 = v2972;

    // 0x180851751: mov r14, r9
    r14 = v5434;

    // 0x180851767: mov r9, rsi
    r9 = v5216;

    // 0x18085176a: xor r9, r8
    r9 = v5458;

    // 0x180851771: mov rcx, r9
    rcx = v5469;

    // 0x180851778: mov r11, r9
    r11 = v5469;

    // 0x1808517a9: mov rbx, r8
    rbx = v5532;

    // 0x1808517b6: mov r9, rsi
    r9 = v5216;

    // 0x1808517b9: xor r9, r8
    r9 = v5541;

    // 0x1808517c0: mov rcx, r9
    rcx = v5552;

    // 0x1808517c7: mov rsi, r9
    rsi = v5552;

    // 0x1808517df: mov rcx, rsi
    rcx = v5592;

    // 0x1808517e2: sub rcx, r12
    rcx = v5610;

    // 0x1808517e5: sub rcx, rdx
    rcx = v5612;

    // 0x1808517e8: sub rcx, rdi
    rcx = v5620;

    // 0x1808517eb: sub rcx, rax
    rcx = v5628;

    // 0x1808517fb: add r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x1808517ff: add r12, r10
    r12 = v5654;

    // 0x180851802: add r12, rax
    r12 = v5662;

    // 0x180851805: mov rcx, rbx
    rcx = v5539;

    // 0x180851810: add r12, rdx
    r12 = v5670;

    // 0x180851813: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x180851817: sub r13, rdx
    r13 = t69;

    // 0x18085181a: mov r10, qword ptr [rbp - 0x70]
    r10 = v3888;

    // 0x180851822: mov r9, qword ptr [rbp - 0x88]
    r9 = v4090;

    // 0x180851829: mov r11, r9
    r11 = v5719;

    // 0x18085182c: sub r11, rdx
    r11 = t70;

    // 0x18085182f: sub r11, r13
    r11 = v5723;

    // 0x180851832: mov rax, qword ptr [rbp - 8]
    rax = v5069;

    // 0x18085183a: add r11, r13
    r11 = v5715;

    // 0x18085183d: add rdx, r11
    rdx = v5703;

    // 0x180851840: or rcx, qword ptr [rbp - 0x10]
    rcx = v5097;

    // 0x180851848: or rax, r14
    rax = v5440;

    // 0x18085184b: or rax, rcx
    rax = v5761;

    // 0x18085184e: or rcx, r14
    rcx = v5440;

    // 0x180851858: add r11, rdx
    r11 = v5753;

    // 0x18085185b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3767;

    // 0x180851869: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3871;

    // 0x180851870: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2844;

    // 0x180851874: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3003;

    // 0x180851878: sub rcx, rdi
    rcx = t71;

    // 0x18085187b: or rdx, rax
    rdx = v5831;

    // 0x180851882: imul rcx, rdx
    rcx = v5842;

    // 0x180851886: add rcx, rdi
    rcx = t72;

    // 0x18085188d: or rax, r10
    rax = v5713;

    // 0x180851890: or rax, qword ptr [rbp - 0x30]
    rax = v4673;

    // 0x1808518ac: add rdx, rcx
    rdx = v5911;

    // 0x1808518d0: add rax, rcx
    rax = v5942;

    // 0x1808518d3: imul rax, qword ptr [rbp - 0x58]
    rax = t73;

    // 0x180851902: mov rsi, r9
    rsi = v5719;

    // 0x180851924: mov rdi, rsi
    rdi = v6011;

    // 0x18085192b: mov rcx, rsi
    rcx = v6011;

    // 0x180851975: mov r9, rsi
    r9 = v6011;

    // 0x1808519cc: mov rcx, r14
    rcx = v6349;

    // 0x1808519e8: mov rcx, rdx
    rcx = v6375;

    // 0x1808519fc: mov rdi, r8
    rdi = v6407;

    // 0x180851a0a: mov r12, rsi
    r12 = v6420;

    // 0x180851a1b: mov r9, r12
    r9 = v6437;

    // 0x180851a94: mov rax, rdi
    rax = v6464;

    // 0x180851acb: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x180851ad2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5971;

    // 0x180851adf: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5872;

    // 0x180851aeb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5921;

    // 0x180851af7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5952;

    // 0x180851b26: mov rax, qword ptr [rbp - 0xb8]
    rax = v2989;

    // 0x180851b30: imul rax, qword ptr [rbp - 0x60]
    rax = v6860;

    // 0x180851b4e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4673;

    // 0x180851b60: sub rax, rcx
    rax = v6907;

    // 0x180851b63: mov r10, qword ptr [rbp - 8]
    r10 = v5069;

    // 0x180851b6b: add rax, rcx
    rax = v6903;

    // 0x180851b6e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5168;

    // 0x180851b75: sub rdx, rax
    rdx = v6931;

    // 0x180851b82: add rcx, rdx
    rcx = t74;

    // 0x180851b85: mov r8, qword ptr [rbp - 0x10]
    r8 = v5097;

    // 0x180851b97: sub rsi, rax
    rsi = v6957;

    // 0x180851b9a: sub rsi, rcx
    rsi = v6959;

    // 0x180851b9d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5440;

    // 0x180851ba5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5592;

    // 0x180851ba9: sub rdx, rax
    rdx = v6981;

    // 0x180851bac: sub rdx, rcx
    rdx = v6983;

    // 0x180851baf: sub rdx, rsi
    rdx = v6991;

    // 0x180851bb2: mov r9, rdx
    r9 = v6999;

    // 0x180851bc2: add rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x180851bc6: add rax, rcx
    rax = v7019;

    // 0x180851bc9: add rax, rsi
    rax = v7027;

    // 0x180851bd9: mov r9, qword ptr [rbp - 0x20]
    r9 = v5539;

    // 0x180851be1: add rcx, rdx
    rcx = v7045;

    // 0x180851c04: add rax, rcx
    rax = v7084;

    // 0x180851c0c: sub rcx, rax
    rcx = v7080;

    // 0x180851c19: add rdx, rcx
    rdx = v7106;

    // 0x180851c2e: sub rcx, rdx
    rcx = v7098;

    // 0x180851c31: add rsi, rcx
    rsi = v7120;

    // 0x180851c38: sub rcx, rsi
    rcx = v7126;

    // 0x180851c45: add r8, rcx
    r8 = v7154;

    // 0x180851c4c: sub rcx, r8
    rcx = v7146;

    // 0x180851c59: add rcx, r10
    rcx = v7176;

    // 0x180851c60: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2818;

    // 0x180851c67: mov r10, qword ptr [rbp - 0x38]
    r10 = v5990;

    // 0x180851c75: add rax, rdi
    rax = v7122;

    // 0x180851c78: add rax, rdx
    rax = v7116;

    // 0x180851c7b: add rax, rsi
    rax = v7142;

    // 0x180851c7e: add rax, r8
    rax = v7164;

    // 0x180851c81: add rax, rcx
    rax = v7186;

    // 0x180851c8e: add rcx, rax
    rcx = v7250;

    // 0x180851c9b: pop rbp
    rbp = v2057;

    // 0x18115c639: mov rbp, rsp
    rbp = v7281;

    // 0x18115c643: mov r14, qword ptr [r12 + 0xc0]
    r14 = v6777;

    // 0x18115c64b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7059;

    // 0x18115c668: mov r13, r12
    r13 = v6738;

    // 0x18115c675: mov rdx, r8
    rdx = v7309;

    // 0x18115c684: mov rax, r8
    rax = v7309;

    // 0x18115c687: mov r15, r8
    r15 = v7309;

    // 0x18115c6bc: mov r9, rdi
    r9 = v7412;

    // 0x18115c6f9: sub r10, r9
    r10 = v7476;

    // 0x18115c709: add r8, r9
    r8 = v7384;

    // 0x18115c714: add r8, r11
    r8 = v7502;

    // 0x18115c72b: sub rdi, r9
    rdi = v7412;

    // 0x18115c72e: sub rdi, r11
    rdi = v7552;

    // 0x18115c73e: mov r10, qword ptr [r13 + 0x170]
    r10 = v6872;

    // 0x18115c76a: add r10, r11
    r10 = v7618;

    // 0x18115c778: mov r9, qword ptr [r13]
    r9 = v6740;

    // 0x18115c780: mov r9, qword ptr [r13 + 8]
    r9 = v2059;

    // 0x18115c788: mov r9, qword ptr [r13 + 0x38]
    r9 = v2050;

    // 0x18115c793: mov r9, qword ptr [r13 + 0x50]
    r9 = v2234;

    // 0x18115c79e: mov r9, qword ptr [r13 + 0x78]
    r9 = v5812;

    // 0x18115c7a9: mov r9, qword ptr [r13 + 0x80]
    r9 = v6764;

    // 0x18115c7b7: mov r9, qword ptr [r13 + 0xb8]
    r9 = v2054;

    // 0x18115c7c5: mov r9, qword ptr [r13 + 0xf0]
    r9 = v6790;

    // 0x18115c7e1: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x18115c7ec: mov r11, qword ptr [r13 + 0x138]
    r11 = v2053;

    // 0x18115c7fa: mov r9, qword ptr [r13 + 0x178]
    r9 = v2057;

    // 0x18115c82b: mov rdi, r9
    rdi = v7853;

    // 0x18115c85b: mov rdi, r9
    rdi = v7853;

    // 0x18115c88b: mov rdi, r9
    rdi = v7853;

    // 0x18115c8b4: mov rdi, r9
    rdi = v7853;

    // 0x18115c8e4: mov r8, r9
    r8 = v7853;

    // 0x18115c914: mov rdi, r9
    rdi = v7853;

    // 0x18115c94b: mov rdi, r9
    rdi = v7853;

    // 0x18115c98e: add r8, r11
    r8 = t75;

    // 0x18115c991: add r8, rcx
    r8 = t76;

    // 0x18115c994: mov rcx, r9
    rcx = v7853;

    // 0x18115c99e: mov rdx, r8
    rdx = v8350;

    // 0x18115c9a1: sub rdx, rax
    rdx = t77;

    // 0x18115c9a4: add rax, rcx
    rax = v8324;

    // 0x18115c9a7: sub rdx, rcx
    rdx = v8374;

    // 0x18115c9b6: sub r8, r9
    r8 = t78;

    // 0x18115c9ce: mov rdx, rdi
    rdx = v8413;

    // 0x18115c9d1: mov r8, rdi
    r8 = v8413;

    // 0x18115c9e6: mov rcx, rdx
    rcx = v8488;

    // 0x18115c9ed: or rax, rcx
    rax = v8442;

    // 0x18115c9f0: mov rcx, r8
    rcx = v8451;

    // 0x18115ca1b: or rcx, r8
    rcx = v8554;

    // 0x18115ca2f: mov rdi, r10
    rdi = v8005;

    // 0x18115ca32: xor rdi, rdx
    rdi = v8586;

    // 0x18115ca39: mov rcx, rdi
    rcx = v8597;

    // 0x18115ca40: mov rax, rdi
    rax = v8597;

    // 0x18115ca57: mov r9, r10
    r9 = v8005;

    // 0x18115ca5a: xor r9, r8
    r9 = v8633;

    // 0x18115ca61: mov rcx, r9
    rcx = v8644;

    // 0x18115ca68: mov rdi, r9
    rdi = v8644;

    // 0x18115ca8a: mov r9, r10
    r9 = v8005;

    // 0x18115ca8d: mov r11, r10
    r11 = v8005;

    // 0x18115ca90: xor r9, r8
    r9 = v8695;

    // 0x18115ca97: mov rcx, r9
    rcx = v8708;

    // 0x18115ca9e: mov r10, r9
    r10 = v8708;

    // 0x18115cad6: mov r9, r11
    r9 = v8699;

    // 0x18115cae0: xor r9, rdi
    r9 = v8774;

    // 0x18115cae7: mov rcx, r9
    rcx = v8796;

    // 0x18115caee: mov r10, r9
    r10 = v8796;

    // 0x18115cb22: mov r9, r11
    r9 = v8699;

    // 0x18115cb25: xor r9, r8
    r9 = v8868;

    // 0x18115cb2c: mov rcx, r9
    rcx = v8879;

    // 0x18115cb33: mov r10, r9
    r10 = v8879;

    // 0x18115cb3a: shr r10, cl
    r10 = v8894;

    // 0x18115cb6c: mov r9, qword ptr [rbp - 0x60]
    r9 = v7762;

    // 0x18115cb70: mov rdi, r9
    rdi = v8958;

    // 0x18115cb73: xor rdi, rdx
    rdi = t79;

    // 0x18115cb76: imul rdi, rdx
    rdi = t80;

    // 0x18115cb7a: mov rcx, rdi
    rcx = v8969;

    // 0x18115cb7d: shr rcx, 0x3c
    rcx = t81;

    // 0x18115cb81: mov rax, rdi
    rax = v8969;

    // 0x18115cb84: shr rax, 0x20
    rax = t82;

    // 0x18115cb88: shr rax, cl
    rax = t83;

    // 0x18115cb95: mov r10, r9
    r10 = v8958;

    // 0x18115cb98: xor r10, r8
    r10 = t84;

    // 0x18115cb9b: imul r10, r8
    r10 = t85;

    // 0x18115cb9f: mov rcx, r10
    rcx = v9009;

    // 0x18115cba2: shr rcx, 0x3c
    rcx = t86;

    // 0x18115cba6: mov r11, r10
    r11 = v9009;

    // 0x18115cba9: shr r11, 0x20
    r11 = t87;

    // 0x18115cbad: shr r11, cl
    r11 = t88;

    // 0x18115cbb0: xor rax, rdi
    rax = t89;

    // 0x18115cbb3: imul rax, rdx
    rax = t90;

    // 0x18115cbb7: xor r11, r10
    r11 = t91;

    // 0x18115cbba: imul r11, r8
    r11 = t92;

    // 0x18115cbbe: xor r11, rax
    r11 = t93;

    // 0x18115cbcb: xor rdx, r11
    rdx = t94;

    // 0x18115cbd8: mov r8, r9
    r8 = v8958;

    // 0x18115cbdb: xor r8, rdi
    r8 = t95;

    // 0x18115cbde: imul r8, rdi
    r8 = t96;

    // 0x18115cbe2: mov rcx, r8
    rcx = v9087;

    // 0x18115cbe5: shr rcx, 0x3c
    rcx = t97;

    // 0x18115cbe9: mov r10, r8
    r10 = v9087;

    // 0x18115cbec: shr r10, 0x20
    r10 = t98;

    // 0x18115cbf0: shr r10, cl
    r10 = t99;

    // 0x18115cbf3: xor r10, r8
    r10 = t100;

    // 0x18115cbf6: imul r10, rdi
    r10 = t101;

    // 0x18115cbfa: xor r10, rax
    r10 = t102;

    // 0x18115cc07: xor rcx, r10
    rcx = t103;

    // 0x18115cc0c: mov r13, rbx
    r13 = v7305;

    // 0x18115cc1c: sub r15, r12
    r15 = v9154;

    // 0x18115cc32: or rcx, rdx
    rcx = t104;

    // 0x18115cc35: sete dl
    rdx = t105;

    // 0x18115cc38: and dl, sil
    rdx = t106;

    // 0x18115cc45: mov rdi, r9
    rdi = v8958;

    // 0x18115cc48: xor rdi, rsi
    rdi = t107;

    // 0x18115cc4b: imul rdi, rsi
    rdi = t108;

    // 0x18115cc4f: mov rcx, rdi
    rcx = v9216;

    // 0x18115cc52: shr rcx, 0x3c
    rcx = t109;

    // 0x18115cc56: mov r10, rdi
    r10 = v9216;

    // 0x18115cc59: shr r10, 0x20
    r10 = t110;

    // 0x18115cc5d: shr r10, cl
    r10 = t111;

    // 0x18115cc60: xor r10, rdi
    r10 = t112;

    // 0x18115cc63: imul r10, rsi
    r10 = t113;

    // 0x18115cc67: xor r10, rax
    r10 = t114;

    // 0x18115cc7c: sete sil
    rsi = t115;

    // 0x18115cc85: mov r10, rsi
    r10 = v9279;

    // 0x18115cc96: mov rsi, r9
    rsi = v8958;

    // 0x18115cc99: xor rsi, rdx
    rsi = t116;

    // 0x18115cc9c: imul rsi, rdx
    rsi = t117;

    // 0x18115cca0: mov rcx, rsi
    rcx = v9310;

    // 0x18115cca3: shr rcx, 0x3c
    rcx = t118;

    // 0x18115cca7: mov rdi, rsi
    rdi = v9310;

    // 0x18115ccaa: shr rdi, 0x20
    rdi = t119;

    // 0x18115ccae: shr rdi, cl
    rdi = t120;

    // 0x18115ccb1: xor rdi, rsi
    rdi = t121;

    // 0x18115ccb4: imul rdi, rdx
    rdi = t122;

    // 0x18115ccb8: xor rdi, rax
    rdi = t123;

    // 0x18115ccc2: mov rax, qword ptr [rbp - 0x70]
    rax = v7645;

    // 0x18115ccc6: add rax, r12
    rax = v9368;

    // 0x18115cccd: add r12, r15
    r12 = v9185;

    // 0x18115ccd0: mov rax, rdi
    rax = v9350;

    // 0x18115ccd3: sub rax, r12
    rax = v9397;

    // 0x18115ccd6: mov rbx, r12
    rbx = v9389;

    // 0x18115cce3: mov r8, qword ptr [rbp - 0x30]
    r8 = v7577;

    // 0x18115cce7: mov rdi, r8
    rdi = v9411;

    // 0x18115ccea: xor rdi, rsi
    rdi = v9409;

    // 0x18115ccf1: mov rcx, rdi
    rcx = v9422;

    // 0x18115ccf8: mov rdx, rdi
    rdx = v9422;

    // 0x18115ccff: shr rdx, cl
    rdx = v9437;

    // 0x18115cd0c: add r12, rax
    r12 = t124;

    // 0x18115cd20: mov rdi, r8
    rdi = v9411;

    // 0x18115cd23: mov rax, r8
    rax = v9411;

    // 0x18115cd26: xor rdi, rsi
    rdi = v9472;

    // 0x18115cd2d: mov rcx, rdi
    rcx = v9485;

    // 0x18115cd34: mov r8, rdi
    r8 = v9485;

    // 0x18115cd55: mov r14, rcx
    r14 = v9534;

    // 0x18115cd69: mov rsi, rax
    rsi = v9476;

    // 0x18115cd6c: mov r11, rax
    r11 = v9476;

    // 0x18115cd6f: xor rsi, rdx
    rsi = v9554;

    // 0x18115cd76: mov rcx, rsi
    rcx = v9567;

    // 0x18115cd7d: mov rdi, rsi
    rdi = v9567;

    // 0x18115cd9e: mov rdx, rax
    rdx = v9616;

    // 0x18115cdba: mov rax, qword ptr [rbp - 0x10]
    rax = v7457;

    // 0x18115cdc0: add rbx, r12
    rbx = v9636;

    // 0x18115cdcd: sub r12, rbx
    r12 = v9681;

    // 0x18115cddb: mov rcx, r14
    rcx = v9541;

    // 0x18115cdee: mov r14, r11
    r14 = v9558;

    // 0x18115cdf1: xor r14, rsi
    r14 = v9719;

    // 0x18115cdf8: mov rcx, r14
    rcx = v9730;

    // 0x18115cdff: mov rdi, r14
    rdi = v9730;

    // 0x18115ce2e: mov r9, rax
    r9 = v9811;

    // 0x18115ce3b: mov rax, r11
    rax = v9558;

    // 0x18115ce3e: xor rax, rdi
    rax = v9815;

    // 0x18115ce45: mov rcx, rax
    rcx = v9826;

    // 0x18115ce4c: mov rsi, rax
    rsi = v9826;

    // 0x18115ce5c: mov r10, r9
    r10 = v9857;

    // 0x18115ce74: sub rsi, rbx
    rsi = v9888;

    // 0x18115ce77: sub rsi, r12
    rsi = v9906;

    // 0x18115ce84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8413;

    // 0x18115ce88: mov r8, rdx
    r8 = v9924;

    // 0x18115ce8b: xor r8, rax
    r8 = v9922;

    // 0x18115ce92: mov rcx, r8
    rcx = v9935;

    // 0x18115ce99: mov rdi, r8
    rdi = v9935;

    // 0x18115cebf: add rcx, rbx
    rcx = v9673;

    // 0x18115cecc: sub rbx, rcx
    rbx = v9999;

    // 0x18115cee0: mov r11, rdx
    r11 = v9924;

    // 0x18115cee3: mov rsi, rdx
    rsi = v9924;

    // 0x18115cee6: xor r11, r8
    r11 = v10020;

    // 0x18115ceed: mov rcx, r11
    rcx = v10033;

    // 0x18115cef4: mov rdx, r11
    rdx = v10033;

    // 0x18115cf12: mov rax, rsi
    rax = v10024;

    // 0x18115cf15: mov r14, rsi
    r14 = v10024;

    // 0x18115cf18: xor rax, r8
    rax = v10080;

    // 0x18115cf1f: mov rcx, rax
    rcx = v10093;

    // 0x18115cf26: mov r11, rax
    r11 = v10093;

    // 0x18115cf54: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7550;

    // 0x18115cf79: mov r11, r14
    r11 = v10084;

    // 0x18115cf7c: mov rdi, r14
    rdi = v10084;

    // 0x18115cf7f: xor r11, r10
    r11 = v10195;

    // 0x18115cf86: mov rcx, r11
    rcx = v10208;

    // 0x18115cf8d: mov r8, r11
    r8 = v10208;

    // 0x18115cf94: shr r8, cl
    r8 = v10223;

    // 0x18115cf9b: mov r14, qword ptr [rbp - 0x20]
    r14 = v8423;

    // 0x18115cf9f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8568;

    // 0x18115cfd1: mov rsi, rcx
    rsi = v10295;

    // 0x18115cfde: mov r8, rdi
    r8 = v10199;

    // 0x18115cfe1: xor r8, rax
    r8 = v10304;

    // 0x18115cfe8: mov rcx, r8
    rcx = v10315;

    // 0x18115cfef: mov rdi, r8
    rdi = v10315;

    // 0x18115d003: mov rax, rdi
    rax = v10355;

    // 0x18115d006: sub rax, qword ptr [rbp - 0x80]
    rax = v10362;

    // 0x18115d00a: sub rax, r12
    rax = v10364;

    // 0x18115d00d: sub rax, r9
    rax = v10372;

    // 0x18115d010: sub rax, rbx
    rax = v10380;

    // 0x18115d020: add r15, qword ptr [rbp - 0x68]
    r15 = v9370;

    // 0x18115d024: add r15, qword ptr [rbp - 0x98]
    r15 = v10406;

    // 0x18115d02b: add r15, qword ptr [rbp - 0x88]
    r15 = v10414;

    // 0x18115d032: add r15, rbx
    r15 = v10422;

    // 0x18115d042: mov r10, rsi
    r10 = v10302;

    // 0x18115d04d: add r13, rdx
    r13 = v10440;

    // 0x18115d054: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7658;

    // 0x18115d058: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8699;

    // 0x18115d05f: sub rcx, rdx
    rcx = v10484;

    // 0x18115d062: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9279;

    // 0x18115d066: or rsi, qword ptr [rbp - 0x50]
    rsi = v9172;

    // 0x18115d06a: mov rax, rsi
    rax = v10498;

    // 0x18115d071: mov r8, qword ptr [rbp - 0x30]
    r8 = v7577;

    // 0x18115d075: sub r8, rdx
    r8 = v10511;

    // 0x18115d07c: sub r8, rax
    r8 = v10513;

    // 0x18115d07f: sub rcx, rax
    rcx = v10488;

    // 0x18115d082: mov r14, qword ptr [rbp - 0x90]
    r14 = v9857;

    // 0x18115d089: mov rax, r14
    rax = v10539;

    // 0x18115d08c: mov r11, qword ptr [rbp - 0x40]
    r11 = v9691;

    // 0x18115d090: or rax, r11
    rax = v10543;

    // 0x18115d09b: add r9, r8
    r9 = v10563;

    // 0x18115d09e: mov rax, rcx
    rax = v10531;

    // 0x18115d0a1: sub rax, r8
    rax = v10575;

    // 0x18115d0a4: mov rdx, r10
    rdx = v10448;

    // 0x18115d0a7: or rdx, qword ptr [rbp - 0x10]
    rdx = v10169;

    // 0x18115d0af: add rax, r9
    rax = v10567;

    // 0x18115d0b2: mov r8, rax
    r8 = v10598;

    // 0x18115d0b5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9793;

    // 0x18115d0c3: mov r9, qword ptr [rbp - 0x38]
    r9 = v9145;

    // 0x18115d0cc: mov rax, qword ptr [rbp - 0xf0]
    rax = v7723;

    // 0x18115d0d3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7671;

    // 0x18115d0da: sub r15, rax
    r15 = t125;

    // 0x18115d0eb: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7324;

    // 0x18115d109: or r8, rdx
    r8 = v10691;

    // 0x18115d10c: mov r13, rdx
    r13 = v10587;

    // 0x18115d10f: mov r10, r15
    r10 = v10627;

    // 0x18115d112: imul r10, r8
    r10 = v10702;

    // 0x18115d116: add r10, rax
    r10 = t126;

    // 0x18115d11e: mov r15, qword ptr [rbp - 0x30]
    r15 = v7577;

    // 0x18115d122: mov r10, qword ptr [rbp - 0x110]
    r10 = v7697;

    // 0x18115d129: sub r10, r15
    r10 = v10729;

    // 0x18115d12c: imul r10, r8
    r10 = v10731;

    // 0x18115d130: add r10, r15
    r10 = v10739;

    // 0x18115d145: mov r9, qword ptr [rbp - 0x118]
    r9 = v7710;

    // 0x18115d14c: sub r9, r10
    r9 = t127;

    // 0x18115d159: add rbx, r9
    rbx = t128;

    // 0x18115d15c: imul rbx, r8
    rbx = v10783;

    // 0x18115d16d: add rbx, r9
    rbx = t129;

    // 0x18115d178: mov r10, rax
    r10 = v10623;

    // 0x18115d17b: mov rax, qword ptr [rbp - 0xd8]
    rax = v8279;

    // 0x18115d182: sub r10, rax
    r10 = v10824;

    // 0x18115d185: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10169;

    // 0x18115d189: mov r8, rcx
    r8 = v10836;

    // 0x18115d18c: or r8, r11
    r8 = v10543;

    // 0x18115d18f: or r8, r14
    r8 = v10539;

    // 0x18115d192: mov r11, r14
    r11 = v10539;

    // 0x18115d195: or r8, rsi
    r8 = v10498;

    // 0x18115d198: mov r14, qword ptr [rbp - 0x18]
    r14 = v10302;

    // 0x18115d19c: or r8, r14
    r8 = v10863;

    // 0x18115d1a3: add r10, rax
    r10 = v10826;

    // 0x18115d1c4: add r10, qword ptr [rbp - 0xe0]
    r10 = v7343;

    // 0x18115d1d3: mov rbx, qword ptr [rbp - 0x130]
    rbx = v7736;

    // 0x18115d1da: mov r10, rbx
    r10 = v10924;

    // 0x18115d1dd: mov rax, qword ptr [rbp - 0x128]
    rax = v7869;

    // 0x18115d1e4: sub r10, rax
    r10 = v10926;

    // 0x18115d1eb: sub r9, rax
    r9 = v10797;

    // 0x18115d1ee: sub r9, rsi
    r9 = v10942;

    // 0x18115d1fa: add rsi, r9
    rsi = v10958;

    // 0x18115d1fd: sub r10, rsi
    r10 = v10930;

    // 0x18115d20a: imul rsi, rbx
    rsi = t130;

    // 0x18115d20e: sub rsi, rdx
    rsi = v10982;

    // 0x18115d211: add rdx, r9
    rdx = v10958;

    // 0x18115d214: sub rsi, r9
    rsi = v10986;

    // 0x18115d21b: add rdx, r10
    rdx = v11010;

    // 0x18115d21e: sub rsi, r10
    rsi = v11002;

    // 0x18115d225: add rsi, rdx
    rsi = v11014;

    // 0x18115d230: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7749;

    // 0x18115d237: mov rax, qword ptr [rbp - 0x108]
    rax = v8132;

    // 0x18115d23e: sub rdx, rax
    rdx = v11053;

    // 0x18115d245: add rdx, rax
    rdx = v11055;

    // 0x18115d250: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7762;

    // 0x18115d254: mov rax, qword ptr [rbp - 0x120]
    rax = v8062;

    // 0x18115d25b: sub rdx, rax
    rdx = v11088;

    // 0x18115d262: add rdx, rax
    rdx = v11090;

    // 0x18115d26d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7775;

    // 0x18115d274: mov rax, qword ptr [rbp - 0x100]
    rax = v8200;

    // 0x18115d27b: sub rdx, rax
    rdx = v11123;

    // 0x18115d282: add rdx, rax
    rdx = v11125;

    // 0x18115d28d: imul edx, ebx, 0xbdbabe3f
    rdx = t131;

    // 0x18115d293: mov rsi, r15
    rsi = v10727;

    // 0x18115d296: sub rsi, rdx
    rsi = t132;

    // 0x18115d29d: add rsi, rdx
    rsi = v11159;

    // 0x18115d2a8: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7788;

    // 0x18115d2af: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7937;

    // 0x18115d2b6: sub rdx, rsi
    rdx = v11196;

    // 0x18115d2bd: add rdx, rsi
    rdx = v11198;

    // 0x18115d2c8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7645;

    // 0x18115d2cc: mov rax, qword ptr [rbp - 0x48]
    rax = v8413;

    // 0x18115d2d0: sub rsi, rax
    rsi = v11231;

    // 0x18115d2e0: mov r9, qword ptr [rbp - 0x50]
    r9 = v9172;

    // 0x18115d2e8: add rax, rdx
    rax = v11255;

    // 0x18115d2eb: sub rsi, rdx
    rsi = v11235;

    // 0x18115d2f8: add rdx, qword ptr [rbp - 0xc0]
    rdx = t133;

    // 0x18115d2ff: add rdx, rsi
    rdx = t134;

    // 0x18115d302: mov r8, qword ptr [rbp - 0x58]
    r8 = v9279;

    // 0x18115d30a: add rax, rdx
    rax = v11295;

    // 0x18115d30d: sub rsi, rdx
    rsi = v11267;

    // 0x18115d324: add rax, rdx
    rax = v11325;

    // 0x18115d327: sub rsi, rdx
    rsi = v11329;

    // 0x18115d33b: add rdx, rax
    rdx = v11337;

    // 0x18115d373: mov r10, qword ptr [rbp - 0x158]
    r10 = v7684;

    // 0x18115d393: mov rsi, r9
    rsi = v11253;

    // 0x18115d3a8: mov rax, rsi
    rax = v11457;

    // 0x18115d3b5: add rsi, rax
    rsi = v11463;

    // 0x18115d3bc: sub rax, rsi
    rax = v11461;

    // 0x18115d3c9: add rdi, rax
    rdi = v11485;

    // 0x18115d3d1: sub rax, rdi
    rax = v11477;

    // 0x18115d3de: add r8, rax
    r8 = v11507;

    // 0x18115d3e5: sub rax, r8
    rax = v11499;

    // 0x18115d3f2: add r9, rax
    r9 = v11529;

    // 0x18115d3f9: add rdx, r10
    rdx = v11418;

    // 0x18115d3fc: add rdx, rsi
    rdx = v11543;

    // 0x18115d3ff: add rdx, rdi
    rdx = v11551;

    // 0x18115d402: add rdx, r8
    rdx = v11559;

    // 0x18115d405: add rdx, r9
    rdx = v11567;

    // 0x18115d420: pop rbp
    rbp = v7276;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11397;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11428;

    // 0x180390c4e: mov rsp, r12
    rsp = v10651;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;

    // 0x180390c85: mov r12, rsp
    r12 = v12417;

    // 0x180baa50a: mov rbp, rsp
    rbp = v12509;

    // 0x180baa523: mov rdx, qword ptr [r12 + 0x170]
    rdx = t141;

    // 0x180baa532: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v12470;

    // 0x180baa561: mov ecx, edx
    rcx = t142;

    // 0x180baa56d: mov rsi, rcx
    rsi = v12597;

    // 0x180baa570: mov rbx, rcx
    rbx = v12597;

    // 0x180baa573: xor rsi, rdx
    rsi = t143;

    // 0x180baa576: imul rsi, rdx
    rsi = t144;

    // 0x180baa57a: mov rcx, rsi
    rcx = v12612;

    // 0x180baa57d: shr rcx, 0x3c
    rcx = t145;

    // 0x180baa581: mov rdi, rsi
    rdi = v12612;

    // 0x180baa584: shr rdi, 0x20
    rdi = t146;

    // 0x180baa588: shr rdi, cl
    rdi = t147;

    // 0x180baa58b: xor rdi, rsi
    rdi = t148;

    // 0x180baa58e: mov r9, rdi
    r9 = v12641;

    // 0x180baa59b: mov r8, rbx
    r8 = v12603;

    // 0x180baa59e: mov r14, rbx
    r14 = v12603;

    // 0x180baa5a1: xor r8, rdi
    r8 = t149;

    // 0x180baa5a4: imul r8, rdi
    r8 = t150;

    // 0x180baa5a8: mov rcx, r8
    rcx = v12663;

    // 0x180baa5ab: shr rcx, 0x3c
    rcx = t151;

    // 0x180baa5af: mov rsi, r8
    rsi = v12663;

    // 0x180baa5b2: shr rsi, 0x20
    rsi = t152;

    // 0x180baa5b6: shr rsi, cl
    rsi = t153;

    // 0x180baa5b9: imul r9, rdx
    r9 = t154;

    // 0x180baa5bd: xor rsi, r8
    rsi = t155;

    // 0x180baa5c0: imul rsi, rdi
    rsi = t156;

    // 0x180baa5c4: xor rsi, r9
    rsi = t157;

    // 0x180baa5c7: mov rbx, r9
    rbx = v12692;

    // 0x180baa5d4: mov r8, r14
    r8 = v12654;

    // 0x180baa5db: xor r8, rdi
    r8 = t158;

    // 0x180baa5de: imul r8, rdi
    r8 = t159;

    // 0x180baa5e2: mov rcx, r8
    rcx = v12738;

    // 0x180baa5e5: shr rcx, 0x3c
    rcx = t160;

    // 0x180baa5e9: mov r9, r8
    r9 = v12738;

    // 0x180baa5ec: shr r9, 0x20
    r9 = t161;

    // 0x180baa5f0: shr r9, cl
    r9 = t162;

    // 0x180baa5fd: xor rdx, rsi
    rdx = t163;

    // 0x180baa600: xor r9, r8
    r9 = t164;

    // 0x180baa603: imul r9, rdi
    r9 = t165;

    // 0x180baa607: xor r9, rbx
    r9 = t166;

    // 0x180baa618: xor rsi, r9
    rsi = t167;

    // 0x180baa625: mov r8, r14
    r8 = v12654;

    // 0x180baa628: xor r8, rdi
    r8 = t168;

    // 0x180baa62b: imul r8, rdi
    r8 = t169;

    // 0x180baa62f: mov rcx, r8
    rcx = v12825;

    // 0x180baa632: shr rcx, 0x3c
    rcx = t170;

    // 0x180baa636: mov r9, r8
    r9 = v12825;

    // 0x180baa639: shr r9, 0x20
    r9 = t171;

    // 0x180baa63d: shr r9, cl
    r9 = t172;

    // 0x180baa640: xor r9, r8
    r9 = t173;

    // 0x180baa643: imul r9, rdi
    r9 = t174;

    // 0x180baa647: xor r9, rbx
    r9 = t175;

    // 0x180baa659: setne dil
    rdi = t176;

    // 0x180baa669: sete dil
    rdi = t177;

    // 0x180baa672: or rsi, rdx
    rsi = t178;

    // 0x180baa675: sete cl
    rcx = t179;

    // 0x180baa678: setne r8b
    r8 = t180;

    // 0x180baa680: and edi, ecx
    rdi = t181;

    // 0x180baa689: imul rax, rdi
    rax = t182;

    // 0x180baa6b0: mov rsi, rdx
    rsi = v12996;

    // 0x180baa6be: mov rdx, r8
    rdx = v13011;

    // 0x180baa6c4: sub rdx, rax
    rdx = t183;

    // 0x180baa6c7: add rax, r11
    rax = t184;

    // 0x180baa6ca: imul rdx, rsi
    rdx = v13023;

    // 0x180baa6ce: mov rcx, qword ptr [r12]
    rcx = v12449;

    // 0x180baa6e2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v10708;

    // 0x180baa6f7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10743;

    // 0x180baa703: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10805;

    // 0x180baa70f: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x180baa72d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180baa7c1: mov rbx, qword ptr [rbp - 0x120]
    rbx = v12531;

    // 0x180baa7c8: mov rdi, rbx
    rdi = v13289;

    // 0x180baa883: mov rsi, rax
    rsi = v13287;

    // 0x180baa8ab: mov rax, qword ptr [rbp - 0x48]
    rax = v13056;

    // 0x180baa8f9: mov rax, rsi
    rax = v13500;

    // 0x180baa8fc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13160;

    // 0x180baa954: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13082;

    // 0x180baa99a: mov r9, rax
    r9 = v13630;

    // 0x180baa9ed: mov r11, r10
    r11 = v12557;

    // 0x180baaa0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13108;

    // 0x180baaa10: mov r13, rcx
    r13 = v13915;

    // 0x180baaa13: and r13, rdx
    r13 = t185;

    // 0x180baaa16: mov eax, r13d
    rax = t186;

    // 0x180baaa19: shl eax, 5
    rax = t187;

    // 0x180baaa1c: mov r15, rcx
    r15 = v13915;

    // 0x180baaa1f: mov r10, rcx
    r10 = v13915;

    // 0x180baaa22: shr r15, 0x12
    r15 = t188;

    // 0x180baaa26: and r15, rdx
    r15 = t189;

    // 0x180baaa29: mov rcx, r15
    rcx = v13948;

    // 0x180baaa2c: shl rcx, 0x17
    rcx = t190;

    // 0x180baaa30: or rcx, rax
    rcx = t191;

    // 0x180baaa33: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13069;

    // 0x180baaa37: mov rsi, rdx
    rsi = v13971;

    // 0x180baaa3a: shr rsi, 0x25
    rsi = t192;

    // 0x180baaa45: shr rcx, 1
    rcx = t193;

    // 0x180baaa48: lea eax, [rcx + rsi]
    rax = t194;

    // 0x180baaa4b: and ecx, esi
    rcx = t195;

    // 0x180baaa4d: sub eax, ecx
    rax = t196;

    // 0x180baaa59: mov rcx, rdx
    rcx = v13971;

    // 0x180baaa5c: and rcx, rsi
    rcx = t197;

    // 0x180baaa63: lea rcx, [rdx + 0x40]
    rcx = t198;

    // 0x180baaa67: and rcx, rsi
    rcx = t199;

    // 0x180baaa6e: adc eax, 0
    rax = t200;

    // 0x180baaa71: shl rax, 0x25
    rax = t201;

    // 0x180baaa75: sub rcx, r8
    rcx = t202;

    // 0x180baaa78: add rcx, rax
    rcx = t203;

    // 0x180baaa84: mov r9, r8
    r9 = v13011;

    // 0x180baaa91: mov rdx, rcx
    rdx = v14095;

    // 0x180baaa94: mov r8, rcx
    r8 = v14095;

    // 0x180baaa9e: mov rcx, rdx
    rcx = v14112;

    // 0x180baaaa5: mov rsi, rdx
    rsi = v14112;

    // 0x180baaab6: mov rdi, rsi
    rdi = v14148;

    // 0x180baaac3: mov rdx, r8
    rdx = v14103;

    // 0x180baaacd: mov rcx, rdx
    rcx = v14165;

    // 0x180baaad4: mov rsi, rdx
    rsi = v14165;

    // 0x180baaaf6: mov r9, rdi
    r9 = v14152;

    // 0x180baab23: mov rdx, r8
    rdx = v14103;

    // 0x180baab2d: mov rcx, rdx
    rcx = v14287;

    // 0x180baab34: mov rsi, rdx
    rsi = v14287;

    // 0x180baab71: mov rsi, r8
    rsi = v14103;

    // 0x180baab7b: mov rcx, rsi
    rcx = v14395;

    // 0x180baab82: mov rdi, rsi
    rdi = v14395;

    // 0x180baabc6: mov rdi, r8
    rdi = v14103;

    // 0x180baabcd: mov rdx, r8
    rdx = v14103;

    // 0x180baabd7: mov rcx, rdx
    rcx = v14526;

    // 0x180baabde: mov rsi, rdx
    rsi = v14526;

    // 0x180baabfc: mov rcx, rdi
    rcx = v14571;

    // 0x180baac03: mov r8, rdi
    r8 = v14571;

    // 0x180baac4c: mov r8, rdx
    r8 = v14644;

    // 0x180baac52: mov r11, r8
    r11 = v14682;

    // 0x180baac64: mov r12, r10
    r12 = v13939;

    // 0x180baac67: shr r12, 0x24
    r12 = t204;

    // 0x180baac6b: mov r10, r12
    r10 = v14713;

    // 0x180baac6e: and r10, rax
    r10 = t205;

    // 0x180baac75: mov rcx, r11
    rcx = v14693;

    // 0x180baac80: mov rdx, rcx
    rdx = v14739;

    // 0x180baac87: mov rdi, r8
    rdi = v14682;

    // 0x180baac91: mov r9, rdi
    r9 = v14761;

    // 0x180baac94: imul r9, r13
    r9 = t206;

    // 0x180baac98: mov rax, r9
    rax = v14770;

    // 0x180baac9b: shl rax, 0x12
    rax = t207;

    // 0x180baac9f: add rax, r11
    rax = v14776;

    // 0x180baaca2: mov rbx, rax
    rbx = v14783;

    // 0x180baaca5: add rax, rdx
    rax = v14783;

    // 0x180baaca8: mov r14, rdi
    r14 = v14761;

    // 0x180baacab: imul rdi, r12
    rdi = t208;

    // 0x180baacaf: shr r12d, 0x12
    r12 = t209;

    // 0x180baacb3: imul r12, r8
    r12 = t210;

    // 0x180baacb7: mov rdx, r8
    rdx = v14682;

    // 0x180baacbe: mov rsi, rdx
    rsi = v14821;

    // 0x180baacca: imul rsi, r13
    rsi = t211;

    // 0x180baacce: imul r14, r15
    r14 = t212;

    // 0x180baacd2: mov r8, rdx
    r8 = v14821;

    // 0x180baacd5: imul r8, r15
    r8 = t213;

    // 0x180baaceb: and rbx, r13
    rbx = t214;

    // 0x180baacee: and rax, r13
    rax = t215;

    // 0x180baacf1: shr r9, 0x12
    r9 = t216;

    // 0x180baacfc: imul rdx, qword ptr [rbp - 0x40]
    rdx = t217;

    // 0x180baad07: seta r13b
    r13 = t218;

    // 0x180baad0b: add r8, r12
    r8 = t219;

    // 0x180baad0e: add r8, rdi
    r8 = t220;

    // 0x180baad11: add r8, rdx
    r8 = t221;

    // 0x180baad14: add r10, r14
    r10 = v14843;

    // 0x180baad17: add r10, r9
    r10 = t222;

    // 0x180baad1a: add rcx, rsi
    rcx = v14839;

    // 0x180baad1d: add rcx, r10
    rcx = t223;

    // 0x180baad20: shl r8, 0x12
    r8 = t224;

    // 0x180baad27: adc rcx, r13
    rcx = t225;

    // 0x180baad2a: add rcx, r8
    rcx = t226;

    // 0x180baad2d: mov rdx, rcx
    rdx = v14999;

    // 0x180baad30: shl rdx, 0x24
    rdx = t227;

    // 0x180baad34: or rdx, rax
    rdx = t228;

    // 0x180baad37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13069;

    // 0x180baad3b: lea rax, [rdx + rsi]
    rax = t229;

    // 0x180baad3f: and rdx, rsi
    rdx = t230;

    // 0x180baad42: mov rsi, rax
    rsi = v15025;

    // 0x180baad45: sub rax, rdx
    rax = t231;

    // 0x180baad48: shr rcx, 1
    rcx = t232;

    // 0x180baad4b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13975;

    // 0x180baad52: lea edi, [rcx + rdx]
    rdi = t233;

    // 0x180baad55: and ecx, edx
    rcx = t234;

    // 0x180baad57: sub edi, ecx
    rdi = t235;

    // 0x180baad63: and rsi, rdx
    rsi = t236;

    // 0x180baad6a: adc edi, 0
    rdi = t237;

    // 0x180baad6d: lea rcx, [rax + 0x48]
    rcx = t238;

    // 0x180baad71: and rax, rdx
    rax = t239;

    // 0x180baad77: sbb edi, 0
    rdi = t240;

    // 0x180baad7a: and rcx, rdx
    rcx = t241;

    // 0x180baad81: mov edx, edi
    rdx = t240;

    // 0x180baad83: adc edx, 0
    rdx = t242;

    // 0x180baad86: shl rdx, 0x25
    rdx = t243;

    // 0x180baad91: sub rcx, rbx
    rcx = t244;

    // 0x180baad94: add rcx, rdx
    rcx = t245;

    // 0x180baad9b: add rcx, qword ptr [rbp - 0x80]
    rcx = v14207;

    // 0x180baad9f: shl rdi, 0x25
    rdi = t246;

    // 0x180baada3: or rdi, rax
    rdi = t247;

    // 0x180baada6: mov r8, rdi
    r8 = v15195;

    // 0x180baada9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v13791;

    // 0x180baadc9: mov rdx, rcx
    rdx = v15212;

    // 0x180baadcc: mov rdi, rcx
    rdi = v15212;

    // 0x180baadd6: mov rcx, rdx
    rcx = v15227;

    // 0x180baaddd: mov rsi, rdx
    rsi = v15227;

    // 0x180baadea: mov r9, rsi
    r9 = v15256;

    // 0x180baadf7: mov rsi, rdi
    rsi = v15218;

    // 0x180baadfa: mov r10, rdi
    r10 = v15218;

    // 0x180baae04: mov rcx, rsi
    rcx = v15278;

    // 0x180baae0b: mov rdi, rsi
    rdi = v15278;

    // 0x180baae15: mov rcx, r9
    rcx = v15263;

    // 0x180baae23: mov rax, r8
    rax = v15202;

    // 0x180baae26: mov r9, r8
    r9 = v15202;

    // 0x180baae30: sub rax, r11
    rax = t248;

    // 0x180baae33: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14369;

    // 0x180baae41: mov r11, rcx
    r11 = v15309;

    // 0x180baae6a: mov rdi, r10
    rdi = v15269;

    // 0x180baae7b: mov rcx, rdi
    rcx = v15415;

    // 0x180baae82: mov r8, rdi
    r8 = v15415;

    // 0x180baaeb0: mov r12, rsi
    r12 = v15490;

    // 0x180baaec1: mov rdi, r10
    rdi = v15269;

    // 0x180baaecb: mov rcx, rdi
    rcx = v15516;

    // 0x180baaed2: mov r8, rdi
    r8 = v15516;

    // 0x180baaf0d: or rdx, qword ptr [rbp - 0x88]
    rdx = v15349;

    // 0x180baaf14: or rdx, rcx
    rdx = v15602;

    // 0x180baaf17: mov r10, rbx
    r10 = v15158;

    // 0x180baaf1a: sub r10, r9
    r10 = t249;

    // 0x180baaf27: mov r8, qword ptr [rbp - 0x60]
    r8 = v12654;

    // 0x180baaf2b: xor r8, rsi
    r8 = t250;

    // 0x180baaf2e: imul r8, rsi
    r8 = t251;

    // 0x180baaf32: mov rcx, r8
    rcx = v15637;

    // 0x180baaf35: shr rcx, 0x3c
    rcx = t252;

    // 0x180baaf39: mov rdi, r8
    rdi = v15637;

    // 0x180baaf3c: shr rdi, 0x20
    rdi = t253;

    // 0x180baaf40: shr rdi, cl
    rdi = t254;

    // 0x180baaf43: mov rcx, r10
    rcx = v15618;

    // 0x180baaf46: imul rcx, rdx
    rcx = v15666;

    // 0x180baaf4a: add rcx, rax
    rcx = t255;

    // 0x180baaf4d: mov r12, rcx
    r12 = v15672;

    // 0x180baaf50: xor rdi, r8
    rdi = t256;

    // 0x180baaf53: imul rdi, rsi
    rdi = t257;

    // 0x180baaf57: xor rdi, qword ptr [rbp - 0x28]
    rdi = t258;

    // 0x180baaf65: add rax, rdi
    rax = t259;

    // 0x180baaf68: mov rcx, rdi
    rcx = v15693;

    // 0x180baaf72: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12943;

    // 0x180baaf79: imul rax, rdx
    rax = t260;

    // 0x180baaf7d: sub rcx, rax
    rcx = t261;

    // 0x180baaf8a: add r14, rcx
    r14 = t262;

    // 0x180baaf8d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v13227;

    // 0x180baaf9f: mov r10, rcx
    r10 = v15763;

    // 0x180baafb0: mov r9, qword ptr [rbp - 0x20]
    r9 = v13147;

    // 0x180baafb4: mov r8, r9
    r8 = v15785;

    // 0x180baafb7: xor r8, rdi
    r8 = t263;

    // 0x180baafba: imul r8, rdi
    r8 = t264;

    // 0x180baafbe: mov rcx, r8
    rcx = v15796;

    // 0x180baafc1: shr rcx, 0x3c
    rcx = t265;

    // 0x180baafc5: mov rdx, r8
    rdx = v15796;

    // 0x180baafc8: shr rdx, 0x20
    rdx = t266;

    // 0x180baafcc: shr rdx, cl
    rdx = t267;

    // 0x180baafd3: add r14, rax
    r14 = v15725;

    // 0x180baafd6: xor rdx, r8
    rdx = t268;

    // 0x180baafd9: imul rdx, rdi
    rdx = t269;

    // 0x180baafe7: mov r8, r9
    r8 = v15785;

    // 0x180baafea: xor r8, rdi
    r8 = t270;

    // 0x180baafed: imul r8, rdi
    r8 = t271;

    // 0x180baaff1: mov rcx, r8
    rcx = v15859;

    // 0x180baaff4: shr rcx, 0x3c
    rcx = t272;

    // 0x180baaff8: mov rax, r8
    rax = v15859;

    // 0x180baaffb: shr rax, 0x20
    rax = t273;

    // 0x180baafff: shr rax, cl
    rax = t274;

    // 0x180bab002: xor rax, r8
    rax = t275;

    // 0x180bab005: imul rax, rdi
    rax = t276;

    // 0x180bab009: xor rdx, rax
    rdx = t277;

    // 0x180bab016: mov r10, r9
    r10 = v15785;

    // 0x180bab019: xor r9, r8
    r9 = t278;

    // 0x180bab01c: imul r9, r8
    r9 = t279;

    // 0x180bab020: mov rcx, r9
    rcx = v15917;

    // 0x180bab023: shr rcx, 0x3c
    rcx = t280;

    // 0x180bab027: mov rdi, r9
    rdi = v15917;

    // 0x180bab02a: shr rdi, 0x20
    rdi = t281;

    // 0x180bab02e: shr rdi, cl
    rdi = t282;

    // 0x180bab03b: xor rcx, rdx
    rcx = t283;

    // 0x180bab03e: mov rsi, rcx
    rsi = v15948;

    // 0x180bab048: xor rdi, r9
    rdi = t284;

    // 0x180bab04b: imul rdi, r8
    rdi = t285;

    // 0x180bab04f: xor rdi, rax
    rdi = t286;

    // 0x180bab05c: mov r8, r10
    r8 = v15908;

    // 0x180bab05f: mov rbx, r10
    rbx = v15908;

    // 0x180bab062: xor r8, rdx
    r8 = t287;

    // 0x180bab065: imul r8, rdx
    r8 = t288;

    // 0x180bab069: mov rcx, r8
    rcx = v15999;

    // 0x180bab06c: shr rcx, 0x3c
    rcx = t289;

    // 0x180bab070: mov r9, r8
    r9 = v15999;

    // 0x180bab073: shr r9, 0x20
    r9 = t290;

    // 0x180bab077: shr r9, cl
    r9 = t291;

    // 0x180bab084: xor rcx, rdi
    rcx = t292;

    // 0x180bab087: mov r11, rcx
    r11 = v16030;

    // 0x180bab091: xor r9, r8
    r9 = t293;

    // 0x180bab094: imul r9, rdx
    r9 = t294;

    // 0x180bab098: xor r9, rax
    r9 = t295;

    // 0x180bab0a5: xor rcx, r9
    rcx = t296;

    // 0x180bab0a8: mov r8, rcx
    r8 = v16070;

    // 0x180bab0b2: mov rdi, r15
    rdi = v15204;

    // 0x180bab0c0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12557;

    // 0x180bab0ca: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12996;

    // 0x180bab0e1: sub r9, r14
    r9 = t297;

    // 0x180bab0e4: imul r9, rcx
    r9 = v16133;

    // 0x180bab0e8: mov r12, r9
    r12 = v16141;

    // 0x180bab0eb: mov rcx, r11
    rcx = v16037;

    // 0x180bab0ee: or rcx, rsi
    rcx = t298;

    // 0x180bab0f1: or rcx, r8
    rcx = t299;

    // 0x180bab0f9: sete cl
    rcx = t300;

    // 0x180bab0fc: and ecx, edx
    rcx = t301;

    // 0x180bab0fe: mov r15, rcx
    r15 = v16168;

    // 0x180bab10f: mov r9, rbx
    r9 = v15990;

    // 0x180bab112: xor r9, r8
    r9 = t302;

    // 0x180bab115: imul r9, r8
    r9 = t303;

    // 0x180bab119: mov rcx, r9
    rcx = v16199;

    // 0x180bab11c: shr rcx, 0x3c
    rcx = t304;

    // 0x180bab120: mov rdx, r9
    rdx = v16199;

    // 0x180bab123: shr rdx, 0x20
    rdx = t305;

    // 0x180bab127: shr rdx, cl
    rdx = t306;

    // 0x180bab12a: xor rdx, r9
    rdx = t307;

    // 0x180bab12d: imul rdx, r8
    rdx = t308;

    // 0x180bab131: xor rdx, rax
    rdx = t309;

    // 0x180bab134: lea r8, [r14 + r12]
    r8 = t310;

    // 0x180bab138: sub rdx, r8
    rdx = t311;

    // 0x180bab145: mov rax, qword ptr [rbp - 0x68]
    rax = v14103;

    // 0x180bab150: mov rcx, rax
    rcx = v16267;

    // 0x180bab157: mov r11, rax
    r11 = v16267;

    // 0x180bab16b: add rsi, rdx
    rsi = t312;

    // 0x180bab17d: imul rsi, r15
    rsi = t313;

    // 0x180bab181: add r12, rsi
    r12 = t314;

    // 0x180bab18b: add rsi, r8
    rsi = t315;

    // 0x180bab190: mov rax, rdi
    rax = v16090;

    // 0x180bab196: lea rdx, [r12 + r14]
    rdx = t316;

    // 0x180bab19a: neg rdx
    rdx = t317;

    // 0x180bab1af: add rsi, rdx
    rsi = v16358;

    // 0x180bab1b2: mov r8, r11
    r8 = v16317;

    // 0x180bab1b5: sub r8, rsi
    r8 = t318;

    // 0x180bab1c2: mov r13, qword ptr [rbp - 0x40]
    r13 = v13108;

    // 0x180bab1c6: mov rbx, r13
    rbx = v16435;

    // 0x180bab1c9: xor rbx, r11
    rbx = t319;

    // 0x180bab1cc: imul rbx, r11
    rbx = t320;

    // 0x180bab1d0: mov rcx, rbx
    rcx = v16446;

    // 0x180bab1d3: shr rcx, 0x3c
    rcx = t321;

    // 0x180bab1d7: mov r10, rbx
    r10 = v16446;

    // 0x180bab1da: shr r10, 0x20
    r10 = t322;

    // 0x180bab1de: shr r10, cl
    r10 = t323;

    // 0x180bab1eb: add rdi, r8
    rdi = t324;

    // 0x180bab1ee: xor r10, rbx
    r10 = t325;

    // 0x180bab1f1: imul r10, r11
    r10 = t326;

    // 0x180bab1ff: mov r11, r13
    r11 = v16435;

    // 0x180bab202: xor r11, r8
    r11 = t327;

    // 0x180bab205: imul r11, r8
    r11 = t328;

    // 0x180bab209: mov rcx, r11
    rcx = v16507;

    // 0x180bab20c: shr rcx, 0x3c
    rcx = t329;

    // 0x180bab210: mov rbx, r11
    rbx = v16507;

    // 0x180bab213: shr rbx, 0x20
    rbx = t330;

    // 0x180bab217: shr rbx, cl
    rbx = t331;

    // 0x180bab21a: xor rbx, r11
    rbx = t332;

    // 0x180bab21d: imul rbx, r8
    rbx = t333;

    // 0x180bab221: xor rbx, r10
    rbx = t334;

    // 0x180bab22e: mov r11, r13
    r11 = v16435;

    // 0x180bab231: xor r11, r8
    r11 = t335;

    // 0x180bab234: imul r11, r8
    r11 = t336;

    // 0x180bab238: mov rcx, r11
    rcx = v16565;

    // 0x180bab23b: shr rcx, 0x3c
    rcx = t337;

    // 0x180bab23f: mov r12, r11
    r12 = v16565;

    // 0x180bab242: shr r12, 0x20
    r12 = t338;

    // 0x180bab246: shr r12, cl
    r12 = t339;

    // 0x180bab253: xor rcx, rbx
    rcx = t340;

    // 0x180bab256: xor r12, r11
    r12 = t341;

    // 0x180bab259: imul r12, r8
    r12 = t342;

    // 0x180bab25d: xor r12, r10
    r12 = t343;

    // 0x180bab26a: xor r8, r12
    r8 = t344;

    // 0x180bab26d: or r8, rcx
    r8 = t345;

    // 0x180bab27a: mov rbx, r13
    rbx = v16435;

    // 0x180bab27d: xor rbx, r11
    rbx = t346;

    // 0x180bab280: imul rbx, r11
    rbx = t347;

    // 0x180bab284: mov rcx, rbx
    rcx = v16648;

    // 0x180bab287: shr rcx, 0x3c
    rcx = t348;

    // 0x180bab28b: mov r12, rbx
    r12 = v16648;

    // 0x180bab28e: shr r12, 0x20
    r12 = t349;

    // 0x180bab292: shr r12, cl
    r12 = t350;

    // 0x180bab295: xor r12, rbx
    r12 = t351;

    // 0x180bab298: imul r12, r11
    r12 = t352;

    // 0x180bab29c: xor r12, r10
    r12 = t353;

    // 0x180bab2a9: xor rcx, r12
    rcx = t354;

    // 0x180bab2ac: mov r12, rax
    r12 = v16368;

    // 0x180bab2cb: or rcx, r8
    rcx = t355;

    // 0x180bab2d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16092;

    // 0x180bab2e0: sete r11b
    r11 = t356;

    // 0x180bab2ee: xor r13, rdx
    r13 = t357;

    // 0x180bab2f1: imul r13, rdx
    r13 = t358;

    // 0x180bab2f5: mov rcx, r13
    rcx = v16772;

    // 0x180bab2f8: shr rcx, 0x3c
    rcx = t359;

    // 0x180bab2fc: mov rbx, r13
    rbx = v16772;

    // 0x180bab2ff: shr rbx, 0x20
    rbx = t360;

    // 0x180bab303: shr rbx, cl
    rbx = t361;

    // 0x180bab309: mov r12, r11
    r12 = v16801;

    // 0x180bab30c: xor rbx, r13
    rbx = t362;

    // 0x180bab30f: imul rbx, rdx
    rbx = t363;

    // 0x180bab313: xor rbx, r10
    rbx = t364;

    // 0x180bab31d: sub rbx, rsi
    rbx = t365;

    // 0x180bab320: sub rbx, rdi
    rbx = v16839;

    // 0x180bab32d: add r10, rbx
    r10 = t366;

    // 0x180bab339: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15490;

    // 0x180bab345: mov rax, rcx
    rax = v16883;

    // 0x180bab352: mov rbx, qword ptr [rbp - 0x90]
    rbx = v15269;

    // 0x180bab360: mov rcx, rbx
    rcx = v16903;

    // 0x180bab367: mov r15, rbx
    r15 = v16903;

    // 0x180bab374: mov rdx, rax
    rdx = v16932;

    // 0x180bab385: mov rcx, qword ptr [rbp - 0x108]
    rcx = v14644;

    // 0x180bab38c: mov rax, qword ptr [rbp - 0x60]
    rax = v16317;

    // 0x180bab39a: mov rcx, rax
    rcx = v16967;

    // 0x180bab39d: sub rcx, rsi
    rcx = t367;

    // 0x180bab3a4: mov r11, r12
    r11 = v16808;

    // 0x180bab3ab: sub rcx, rdi
    rcx = v16988;

    // 0x180bab3ae: sub rcx, r10
    rcx = v17013;

    // 0x180bab3bb: add rax, rcx
    rax = t368;

    // 0x180bab3be: add r14, qword ptr [rbp - 0x128]
    r14 = t369;

    // 0x180bab3c5: add r14, qword ptr [rbp - 0x150]
    r14 = t370;

    // 0x180bab3cc: add r14, qword ptr [rbp - 0x140]
    r14 = v17047;

    // 0x180bab3d3: add r14, rdi
    r14 = v17055;

    // 0x180bab3d6: add r14, r10
    r14 = v17063;

    // 0x180bab3e3: add rcx, r14
    rcx = t371;

    // 0x180bab3ea: mov r15, rdx
    r15 = v16939;

    // 0x180bab3f1: add rcx, rax
    rcx = v17081;

    // 0x180bab3f8: mov r12, qword ptr [rbp - 0x48]
    r12 = v13056;

    // 0x180bab3fc: mov rax, r12
    rax = v17125;

    // 0x180bab414: or rdx, rcx
    rdx = v17138;

    // 0x180bab41d: or rax, rdx
    rax = v17161;

    // 0x180bab420: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16168;

    // 0x180bab424: or rsi, qword ptr [rbp - 0x158]
    rsi = t372;

    // 0x180bab42f: mov rdi, r12
    rdi = v17125;

    // 0x180bab436: mov rcx, rax
    rcx = v17175;

    // 0x180bab44a: or rcx, rdx
    rcx = v17222;

    // 0x180bab44d: sub r12, rcx
    r12 = v17125;

    // 0x180bab450: mov r9, qword ptr [rbp - 0x38]
    r9 = v16387;

    // 0x180bab454: or r9, qword ptr [rbp - 0x118]
    r9 = v12889;

    // 0x180bab45b: or r9, qword ptr [rbp - 0x50]
    r9 = t373;

    // 0x180bab45f: or r9, rsi
    r9 = t374;

    // 0x180bab462: or r9, qword ptr [rbp - 0x80]
    r9 = v17260;

    // 0x180bab46a: mov rsi, r9
    rsi = v17267;

    // 0x180bab471: mov r9, qword ptr [rbp - 0x20]
    r9 = v13147;

    // 0x180bab475: sub r9, rcx
    r9 = v17291;

    // 0x180bab478: add rcx, rsi
    rcx = v17287;

    // 0x180bab47b: sub r9, rsi
    r9 = v17293;

    // 0x180bab47e: sub r12, rsi
    r12 = v17236;

    // 0x180bab481: mov r13, qword ptr [rbp - 0x68]
    r13 = v16719;

    // 0x180bab489: add rcx, r9
    rcx = v17327;

    // 0x180bab48c: mov rbx, r12
    rbx = v17317;

    // 0x180bab48f: sub rbx, r9
    rbx = v17339;

    // 0x180bab492: or r15, r11
    r15 = v17000;

    // 0x180bab499: add rbx, rcx
    rbx = v17331;

    // 0x180bab4aa: mov r9, r8
    r9 = v16759;

    // 0x180bab4b7: mov r11, rcx
    r11 = v17398;

    // 0x180bab4ca: mov r10, r8
    r10 = v16759;

    // 0x180bab502: mov rcx, r10
    rcx = v17512;

    // 0x180bab539: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13257;

    // 0x180bab547: or rcx, qword ptr [rbp - 0x78]
    rcx = v17570;

    // 0x180bab552: or rcx, r15
    rcx = v17584;

    // 0x180bab55c: mov r12, qword ptr [rbp - 0x10]
    r12 = v13069;

    // 0x180bab560: sub r12, r8
    r12 = t375;

    // 0x180bab563: imul r12, rcx
    r12 = v17611;

    // 0x180bab567: add r12, r8
    r12 = t376;

    // 0x180bab56a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13173;

    // 0x180bab578: mov r9, rcx
    r9 = v17633;

    // 0x180bab57b: sub rcx, rdi
    rcx = v17633;

    // 0x180bab58b: add r8, r8
    r8 = v17654;

    // 0x180bab598: add rsi, rcx
    rsi = v17669;

    // 0x180bab59b: mov rdi, rsi
    rdi = v17671;

    // 0x180bab59e: sub rsi, r8
    rsi = v17671;

    // 0x180bab5d4: mov rax, rcx
    rax = v17730;

    // 0x180bab5fe: mov rax, qword ptr [rbp - 0xb0]
    rax = v13095;

    // 0x180bab605: sub rax, rdx
    rax = t377;

    // 0x180bab608: mov rsi, rax
    rsi = v17871;

    // 0x180bab60b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17267;

    // 0x180bab60f: imul rsi, rcx
    rsi = t378;

    // 0x180bab61d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12557;

    // 0x180bab631: sub rdi, rsi
    rdi = t379;

    // 0x180bab63e: add r9, rdi
    r9 = t380;

    // 0x180bab641: add rdx, rsi
    rdx = t381;

    // 0x180bab644: sub rax, rsi
    rax = t382;

    // 0x180bab64b: add rdx, r9
    rdx = v17932;

    // 0x180bab64e: sub rax, r9
    rax = v17940;

    // 0x180bab655: add rax, rdx
    rax = v17952;

    // 0x180bab658: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v13227;

    // 0x180bab678: add rsi, rdx
    rsi = v17991;

    // 0x180bab67e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13108;

    // 0x180bab682: sub rsi, r10
    rsi = v18016;

    // 0x180bab685: mov rdx, rcx
    rdx = v17881;

    // 0x180bab688: imul rdx, rsi
    rdx = t383;

    // 0x180bab68c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v14644;

    // 0x180bab693: sub rdi, r10
    rdi = v18032;

    // 0x180bab696: sub rdi, rdx
    rdi = t384;

    // 0x180bab699: sub rsi, rdx
    rsi = t385;

    // 0x180bab69c: add rdx, r10
    rdx = v18028;

    // 0x180bab6a3: add rdx, rdi
    rdx = v18058;

    // 0x180bab6a6: sub rsi, rdi
    rsi = v18050;

    // 0x180bab6b4: add rsi, rdx
    rsi = v18070;

    // 0x180bab6b7: mov r11, rsi
    r11 = v18101;

    // 0x180bab6ba: mov rsi, qword ptr [rbp - 0x160]
    rsi = v16070;

    // 0x180bab6c1: or rsi, qword ptr [rbp - 0x168]
    rsi = t386;

    // 0x180bab6cb: mov rbx, r8
    rbx = v17889;

    // 0x180bab6d0: mov r8, qword ptr [rbp - 0x190]
    r8 = v13121;

    // 0x180bab6d7: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v13214;

    // 0x180bab6de: sub r8, r9
    r8 = v18126;

    // 0x180bab6e8: or rsi, qword ptr [rbp - 0x170]
    rsi = t387;

    // 0x180bab6ef: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12426;

    // 0x180bab6f6: mov r14, qword ptr [rbp - 0x58]
    r14 = v17106;

    // 0x180bab6fd: mov r14, qword ptr [rbp - 0x48]
    r14 = v17360;

    // 0x180bab714: setne al
    rax = t388;

    // 0x180bab717: or al, dil
    rax = t388;

    // 0x180bab71a: and al, dl
    rax = t389;

    // 0x180bab71c: movzx eax, al
    rax = t390;

    // 0x180bab71f: mov r11, qword ptr [rbp - 0x38]
    r11 = v16387;

    // 0x180bab723: or rax, r11
    rax = v18233;

    // 0x180bab726: or rax, r13
    rax = v18237;

    // 0x180bab729: or rax, r15
    rax = v18244;

    // 0x180bab72c: imul rax, r8
    rax = t391;

    // 0x180bab730: add rax, r9
    rax = v18258;

    // 0x180bab73a: mov rax, qword ptr [rbp - 0x198]
    rax = v13134;

    // 0x180bab748: sub rax, r10
    rax = v18281;

    // 0x180bab74b: mov r14, qword ptr [rbp - 0x70]
    r14 = v16808;

    // 0x180bab74f: or rcx, r14
    rcx = v17881;

    // 0x180bab752: or rcx, r13
    rcx = v18304;

    // 0x180bab755: mov r12, qword ptr [rbp - 0x30]
    r12 = v16939;

    // 0x180bab759: or rcx, r12
    rcx = v18311;

    // 0x180bab764: add rax, r10
    rax = v18014;

    // 0x180bab76e: mov rcx, rsi
    rcx = v18154;

    // 0x180bab771: mov rdi, qword ptr [rbp - 0x50]
    rdi = v12929;

    // 0x180bab775: or rdi, qword ptr [rbp - 0x118]
    rdi = t392;

    // 0x180bab78a: mov r10, qword ptr [rbp - 0x120]
    r10 = v12531;

    // 0x180bab791: mov r9, r10
    r9 = v18385;

    // 0x180bab7a4: or rsi, rdi
    rsi = t393;

    // 0x180bab7ab: mov r8, qword ptr [rbp - 0xa0]
    r8 = v12943;

    // 0x180bab7b2: and r8d, esi
    r8 = t394;

    // 0x180bab7b5: or r8, qword ptr [rbp - 0x28]
    r8 = t395;

    // 0x180bab7b9: mov rsi, r8
    rsi = v18432;

    // 0x180bab7bc: imul rsi, r10
    rsi = t396;

    // 0x180bab7c4: imul rdx, rsi
    rdx = t397;

    // 0x180bab7d2: imul rsi, rdi
    rsi = t398;

    // 0x180bab7d6: add rsi, r9
    rsi = t399;

    // 0x180bab7e3: add r9, rdx
    r9 = t400;

    // 0x180bab7ea: add rsi, r9
    rsi = v18457;

    // 0x180bab7ed: sub rdx, r9
    rdx = v18447;

    // 0x180bab7f0: mov r9, r13
    r9 = v17325;

    // 0x180bab7f3: or r9, r14
    r9 = v18302;

    // 0x180bab7fa: add rdi, rdx
    rdi = t401;

    // 0x180bab81f: mov r9, r10
    r9 = v18385;

    // 0x180bab836: add rsi, rdi
    rsi = v18479;

    // 0x180bab839: mov r13, r10
    r13 = v18385;

    // 0x180bab858: sub rdx, rdi
    rdx = v18487;

    // 0x180bab85b: add rdx, r15
    rdx = t402;

    // 0x180bab862: add rdx, rsi
    rdx = v18559;

    // 0x180bab879: mov rax, qword ptr [rbp - 0x98]
    rax = v13160;

    // 0x180bab890: imul r8, r13
    r8 = t403;

    // 0x180bab89b: add rcx, r8
    rcx = t404;

    // 0x180bab8a5: mov rax, qword ptr [rbp - 0x1a8]
    rax = v13795;

    // 0x180bab8ac: sub rax, rcx
    rax = t405;

    // 0x180bab8b9: add r11, rax
    r11 = t406;

    // 0x180bab8bc: mov rax, qword ptr [rbp - 0x10]
    rax = v17760;

    // 0x180bab8c4: add rax, qword ptr [rbp - 0x78]
    rax = v17730;

    // 0x180bab8c8: mov rcx, rax
    rcx = v18757;

    // 0x180bab8cb: mov rax, qword ptr [rbp - 0x50]
    rax = v18365;

    // 0x180bab8cf: or rax, qword ptr [rbp - 0x80]
    rax = v18767;

    // 0x180bab8e1: imul r9, rax
    r9 = t407;

    // 0x180bab8ef: add r14, r9
    r14 = t408;

    // 0x180bab8f2: imul r14, qword ptr [rbp - 0x28]
    r14 = t409;

    // 0x180bab8f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v13173;

    // 0x180bab8fe: mov rdx, rcx
    rdx = v18765;

    // 0x180bab905: sub rax, rcx
    rax = v18807;

    // 0x180bab90f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17267;

    // 0x180bab913: mov r15, rcx
    r15 = v18841;

    // 0x180bab91a: mov rax, qword ptr [rbp - 0xb0]
    rax = v13095;

    // 0x180bab921: sub rax, rdx
    rax = v18849;

    // 0x180bab924: sub rax, r15
    rax = v18851;

    // 0x180bab927: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16719;

    // 0x180bab936: mov rax, qword ptr [rbp - 0xe0]
    rax = v12544;

    // 0x180bab93d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v13227;

    // 0x180bab944: sub rax, rbx
    rax = v18884;

    // 0x180bab94e: imul rcx, rax
    rcx = t410;

    // 0x180bab956: add rbx, rcx
    rbx = v18907;

    // 0x180bab959: mov rax, qword ptr [rbp - 0x20]
    rax = v17512;

    // 0x180bab95d: sub rax, rbx
    rax = t411;

    // 0x180bab968: sub r9, r14
    r9 = t412;

    // 0x180bab975: lea r12, [r9 + rax]
    r12 = t413;

    // 0x180bab979: mov rax, qword ptr [rbp - 0x38]
    rax = v16387;

    // 0x180bab981: sub r9, r12
    r9 = v18955;

    // 0x180bab98e: add r10, r9
    r10 = t414;

    // 0x180bab995: or rsi, rax
    rsi = v18967;

    // 0x180bab9a2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15269;

    // 0x180bab9a9: mov rdx, rdi
    rdx = v19004;

    // 0x180bab9b3: mov rcx, rdx
    rcx = v19015;

    // 0x180bab9ba: mov rax, rdx
    rax = v19015;

    // 0x180bab9c8: sub r13, qword ptr [rbp - 0xa0]
    r13 = t415;

    // 0x180bab9e7: mov rcx, rdi
    rcx = v19076;

    // 0x180bab9ee: mov rsi, rdi
    rsi = v19076;

    // 0x180baba1d: sub r13, r11
    r13 = v19048;

    // 0x180baba20: mov r8, qword ptr [rbp - 0x70]
    r8 = v16808;

    // 0x180baba28: mov rdx, qword ptr [rbp - 0x98]
    rdx = v18709;

    // 0x180baba2f: sub rcx, rdx
    rcx = t416;

    // 0x180baba32: sub rcx, r11
    rcx = v19154;

    // 0x180baba35: sub rcx, r13
    rcx = v19162;

    // 0x180baba42: add rax, rcx
    rax = t417;

    // 0x180baba45: add r11, rdx
    r11 = v19152;

    // 0x180baba48: add r11, r13
    r11 = v19188;

    // 0x180baba55: add rcx, r11
    rcx = t418;

    // 0x180baba58: mov r11, qword ptr [rbp - 0x30]
    r11 = v16939;

    // 0x180baba60: add rcx, rax
    rcx = v19206;

    // 0x180baba63: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12426;

    // 0x180baba71: mov rax, qword ptr [rbp - 0x10]
    rax = v18765;

    // 0x180baba75: add rax, r15
    rax = v18845;

    // 0x180baba78: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v18822;

    // 0x180baba7f: sub rcx, r15
    rcx = v19251;

    // 0x180baba82: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v18869;

    // 0x180baba89: add rax, rdx
    rax = v19261;

    // 0x180baba8c: sub rcx, rdx
    rcx = v19253;

    // 0x180baba8f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v17349;

    // 0x180baba9a: add rcx, rax
    rcx = v19263;

    // 0x180babaa4: mov rax, qword ptr [rbp - 0x1b8]
    rax = v13186;

    // 0x180babaab: mov rcx, qword ptr [rbp - 0x188]
    rcx = v15202;

    // 0x180babab2: sub rax, rcx
    rax = t419;

    // 0x180babab5: imul rax, qword ptr [rbp - 0xc8]
    rax = v19308;

    // 0x180bababd: add rax, rcx
    rax = t420;

    // 0x180babac7: mov rax, qword ptr [rbp - 0xe0]
    rax = v18888;

    // 0x180babace: sub rax, qword ptr [rbp - 0x18]
    rax = t421;

    // 0x180babad2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18940;

    // 0x180babad6: add rbx, rcx
    rbx = v18922;

    // 0x180babad9: sub rax, rcx
    rax = v19341;

    // 0x180babae0: add rax, rbx
    rax = v19351;

    // 0x180babaf0: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v13201;

    // 0x180babaf7: sub rcx, rax
    rcx = v19392;

    // 0x180babaff: add rcx, rax
    rcx = v19390;

    // 0x180babb09: mov rbx, rsi
    rbx = v19228;

    // 0x180babb0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18404;

    // 0x180babb10: or rcx, qword ptr [rbp - 0x38]
    rcx = v19427;

    // 0x180babb1e: mov rdi, qword ptr [rbp - 0x178]
    rdi = v15693;

    // 0x180babb25: sub rax, rdi
    rax = t422;

    // 0x180babb28: imul rcx, rax
    rcx = t423;

    // 0x180babb2c: lea rax, [rdi + rcx]
    rax = t424;

    // 0x180babb30: mov r15, rcx
    r15 = v19448;

    // 0x180babb33: neg rax
    rax = t425;

    // 0x180babb36: mov rcx, rax
    rcx = v19456;

    // 0x180babb39: mov rsi, qword ptr [rbp - 0x128]
    rsi = v13043;

    // 0x180babb40: sub rcx, rsi
    rcx = t426;

    // 0x180babb4d: add rdx, rcx
    rdx = t427;

    // 0x180babb54: sub rax, rdx
    rax = v19456;

    // 0x180babb61: add rcx, rax
    rcx = t428;

    // 0x180babb64: add rcx, qword ptr [rbp - 0x60]
    rcx = t429;

    // 0x180babb68: mov rax, rdi
    rax = v19438;

    // 0x180babb6b: add rax, rsi
    rax = t430;

    // 0x180babb6e: add rax, r15
    rax = t431;

    // 0x180babb71: add rax, rdx
    rax = v19526;

    // 0x180babb74: mov rdx, rax
    rdx = v19534;

    // 0x180babb81: add rax, rdx
    rax = t432;

    // 0x180babb88: add rax, rcx
    rax = v19546;

    // 0x180babb9f: add rax, qword ptr [rbp - 0xc0]
    rax = t433;

    // 0x180babbad: sub r9, r10
    r9 = v18973;

    // 0x180babbba: add rax, r9
    rax = t434;

    // 0x180babbc1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18769;

    // 0x180babbcf: imul rcx, rsi
    rcx = t435;

    // 0x180babbd3: sub r9, rax
    r9 = v19606;

    // 0x180babbd6: add r9, rsi
    r9 = t436;

    // 0x180babbdd: add rcx, qword ptr [rbp - 0xd8]
    rcx = t437;

    // 0x180babbe4: add rcx, r14
    rcx = t438;

    // 0x180babbe7: add rcx, r12
    rcx = v19664;

    // 0x180babbea: add rcx, r10
    rcx = v19672;

    // 0x180babbed: add rcx, rax
    rcx = v19680;

    // 0x180babbf0: add rcx, r9
    rcx = v19688;

    // 0x180babbf3: add rcx, qword ptr [rbp - 0x58]
    rcx = t439;

    // 0x180babc01: add rax, rcx
    rax = t440;

    // 0x180babc04: mov r12, rbx
    r12 = v19425;

    // 0x180babc0e: pop rbp
    rbp = v11609;

    // 0x1803dfae3: mov rsp, r12
    rsp = v19722;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18169;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17623;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17972;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18109;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18262;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18342;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19220;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19285;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v19320;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19371;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v19406;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dfaf3: ret
    rsp = 0x7fff001ff230;

    // 0x1803d150a: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803d150f;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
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
    *(uint8_t*)0x7fff001fee7f = t448;
    *(uint8_t*)0x7fff001fee7e = t449;
    *(uint8_t*)0x7fff001fee7d = t450;
    *(uint8_t*)0x7fff001fee7c = t451;
    *(uint8_t*)0x7fff001fee7b = t452;
    *(uint8_t*)0x7fff001fee7a = t453;
    *(uint8_t*)0x7fff001fee79 = t454;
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
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t469;
    *(uint8_t*)0x7fff001feec6 = t470;
    *(uint8_t*)0x7fff001feec5 = t471;
    *(uint8_t*)0x7fff001feec4 = t472;
    *(uint8_t*)0x7fff001feec3 = t473;
    *(uint8_t*)0x7fff001feec2 = t474;
    *(uint8_t*)0x7fff001feec1 = t475;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t476;
    *(uint8_t*)0x7fff001feee6 = t477;
    *(uint8_t*)0x7fff001feee5 = t478;
    *(uint8_t*)0x7fff001feee4 = t479;
    *(uint8_t*)0x7fff001feee3 = t480;
    *(uint8_t*)0x7fff001feee2 = t481;
    *(uint8_t*)0x7fff001feee1 = t482;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t483;
    *(uint8_t*)0x7fff001feefe = t484;
    *(uint8_t*)0x7fff001feefd = t485;
    *(uint8_t*)0x7fff001feefc = t486;
    *(uint8_t*)0x7fff001feefb = t487;
    *(uint8_t*)0x7fff001feefa = t488;
    *(uint8_t*)0x7fff001feef9 = t489;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t490;
    *(uint8_t*)0x7fff001fef0e = t491;
    *(uint8_t*)0x7fff001fef0d = t492;
    *(uint8_t*)0x7fff001fef0c = t493;
    *(uint8_t*)0x7fff001fef0b = t494;
    *(uint8_t*)0x7fff001fef0a = t495;
    *(uint8_t*)0x7fff001fef09 = t496;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t511;
    *(uint8_t*)0x7fff001fef7e = t512;
    *(uint8_t*)0x7fff001fef7d = t513;
    *(uint8_t*)0x7fff001fef7c = t514;
    *(uint8_t*)0x7fff001fef7b = t515;
    *(uint8_t*)0x7fff001fef7a = t516;
    *(uint8_t*)0x7fff001fef79 = t517;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t518;
    *(uint8_t*)0x7fff001fefbe = t519;
    *(uint8_t*)0x7fff001fefbd = t520;
    *(uint8_t*)0x7fff001fefbc = t521;
    *(uint8_t*)0x7fff001fefbb = t522;
    *(uint8_t*)0x7fff001fefba = t523;
    *(uint8_t*)0x7fff001fefb9 = t524;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1519: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180da9b00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180da9b11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180850ed3: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180850ee2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x180850eeb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t525;
    *(uint8_t*)0x7fff001fed9e = t526;
    *(uint8_t*)0x7fff001fed9d = t527;
    *(uint8_t*)0x7fff001fed9c = t528;
    *(uint8_t*)0x7fff001fed9b = t529;
    *(uint8_t*)0x7fff001fed9a = t530;
    *(uint8_t*)0x7fff001fed99 = t531;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x180850ef7: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x180850f03: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x180850f0f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t539;
    *(uint8_t*)0x7fff001fedce = t540;
    *(uint8_t*)0x7fff001fedcd = t541;
    *(uint8_t*)0x7fff001fedcc = t542;
    *(uint8_t*)0x7fff001fedcb = t543;
    *(uint8_t*)0x7fff001fedca = t544;
    *(uint8_t*)0x7fff001fedc9 = t545;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x180850f34: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe66b31f778339c90;

    // 0x180850f3b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x180850f77: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5ec48274010c0e18;

    // 0x180850f82: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2959;

    // 0x180850f92: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t546;
    *(uint8_t*)0x7fff001fedde = t547;
    *(uint8_t*)0x7fff001feddd = t548;
    *(uint8_t*)0x7fff001feddc = t549;
    *(uint8_t*)0x7fff001feddb = t550;
    *(uint8_t*)0x7fff001fedda = t551;
    *(uint8_t*)0x7fff001fedd9 = t552;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x180850fa6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2989;

    // 0x180850fad: mov eax, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t553;

    // 0x180850fb5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t554;
    *(uint8_t*)0x7fff001fede6 = t555;
    *(uint8_t*)0x7fff001fede5 = t556;
    *(uint8_t*)0x7fff001fede4 = t557;
    *(uint8_t*)0x7fff001fede3 = t522;
    *(uint8_t*)0x7fff001fede2 = t523;
    *(uint8_t*)0x7fff001fede1 = t524;
    *(uint64_t*)0x7fff001fede0 = v3003;

    // 0x180850fc3: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180850fce: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3029;

    // 0x180850fe2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x18085102c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x180851048: cmp r8, 8
    *(bytes<0>*)<sym> = t558;

    // 0x18085104c: mov edx, r12d
    *(bytes<0>*)<sym> = t559;

    // 0x18085104f: adc edx, 0
    *(bytes<0>*)<sym> = t560;

    // 0x180851052: mov qword ptr [rcx + rbx], r14
    *(uint64_t*)0x7fff001fed68 = v3121;

    // 0x18085106e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3234;

    // 0x1808510c8: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3121;

    // 0x1808510d6: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3385;

    // 0x1808510e9: cmp rsi, rbx
    *(bytes<0>*)<sym> = v3302;

    // 0x1808510f5: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3352;

    // 0x1808510fb: cmp rax, rdx
    *(bytes<0>*)<sym> = v3378;

    // 0x1808511a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3665;

    // 0x1808511da: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fed68 = v3490;

    // 0x1808511fd: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3767;

    // 0x180851247: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdb47137bae42ba37;

    // 0x18085124e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3871;

    // 0x18085127d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3888;

    // 0x1808512d6: cmp r10, 0x10
    *(bytes<0>*)<sym> = t561;

    // 0x1808512da: adc r12d, 0
    *(bytes<0>*)<sym> = t562;

    // 0x180851361: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4129;

    // 0x18085136d: cmp r12, r15
    *(bytes<0>*)<sym> = v4177;

    // 0x180851373: cmp rax, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v4192;

    // 0x180851382: mov qword ptr [r10 + r13], r8
    *(uint64_t*)0x7fff001fed68 = v4292;

    // 0x18085141a: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4090;

    // 0x180851460: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4557;

    // 0x1808514b3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x708424ca958b12a5;

    // 0x1808514c3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4673;

    // 0x18085161a: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5069;

    // 0x180851632: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5097;

    // 0x180851665: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t563;
    *(uint8_t*)0x7fff001feda6 = t564;
    *(uint8_t*)0x7fff001feda5 = t565;
    *(uint8_t*)0x7fff001feda4 = t566;
    *(uint8_t*)0x7fff001feda3 = t567;
    *(uint8_t*)0x7fff001feda2 = t568;
    *(uint8_t*)0x7fff001feda1 = t569;
    *(uint64_t*)0x7fff001feda0 = v5168;

    // 0x180851796: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x54ae8920dff77635;

    // 0x1808517db: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5592;

    // 0x180851808: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5539;

    // 0x180851844: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5440;

    // 0x18085187e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5850;

    // 0x180851889: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t570;
    *(uint8_t*)0x7fff001fedce = t571;
    *(uint8_t*)0x7fff001fedcd = t572;
    *(uint8_t*)0x7fff001fedcc = t573;
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint64_t*)0x7fff001fedc8 = v5872;

    // 0x1808518b4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5921;

    // 0x1808518d8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v5952;

    // 0x1808518f1: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5971;

    // 0x1808518f8: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5990;

    // 0x18085193b: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180851944: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180851988: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180851997: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808519a3: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808519b0: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180851a49: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x399d3c;

    // 0x180851a5e: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0xd09c22;

    // 0x180851a9d: cmp r13, r9
    *(bytes<0>*)<sym> = 0xf4b76f3840000000;

    // 0x180851aa8: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1b033900000000;

    // 0x180851ab5: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1eaeca7;

    // 0x180851ac8: cmp dword ptr [rbp - 0x48], edi
    *(bytes<0>*)<sym> = 0xffeaeca7;

    // 0x180851ad6: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v6740;

    // 0x180851ada: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t584;
    *(uint8_t*)0x7fff001feebe = t585;
    *(uint8_t*)0x7fff001feebd = t586;
    *(uint8_t*)0x7fff001feebc = t587;
    *(uint8_t*)0x7fff001feebb = t588;
    *(uint8_t*)0x7fff001feeba = t589;
    *(uint8_t*)0x7fff001feeb9 = t590;
    *(uint64_t*)0x7fff001feeb8 = v5812;

    // 0x180851ae3: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v6764;

    // 0x180851aef: mov qword ptr [r12 + 0xc0], rdi
    *(uint64_t*)0x7fff001fef00 = v6777;

    // 0x180851afb: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t598;
    *(uint8_t*)0x7fff001fef36 = t599;
    *(uint8_t*)0x7fff001fef35 = t600;
    *(uint8_t*)0x7fff001fef34 = t601;
    *(uint8_t*)0x7fff001fef33 = t602;
    *(uint8_t*)0x7fff001fef32 = t603;
    *(uint8_t*)0x7fff001fef31 = t604;
    *(uint64_t*)0x7fff001fef30 = v6790;

    // 0x180851b38: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6872;

    // 0x180851be4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7059;

    // 0x18115c638: push rbp
    *(uint8_t*)0x7fff001fee37 = t605;
    *(uint8_t*)0x7fff001fee36 = t606;
    *(uint8_t*)0x7fff001fee35 = t607;
    *(uint8_t*)0x7fff001fee34 = t608;
    *(uint8_t*)0x7fff001fee33 = t609;
    *(uint8_t*)0x7fff001fee32 = t610;
    *(uint8_t*)0x7fff001fee31 = t611;
    *(uint64_t*)0x7fff001fee30 = v7276;

    // 0x18115c661: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0xae;
    *(uint8_t*)0x7fff001fecee = 0x2e;
    *(uint8_t*)0x7fff001feced = 0x6d;
    *(uint8_t*)0x7fff001fecec = 0xcc;
    *(uint8_t*)0x7fff001feceb = 0x85;
    *(uint8_t*)0x7fff001fecea = 0x4b;
    *(uint8_t*)0x7fff001fece9 = 0x90;
    *(uint64_t*)0x7fff001fece8 = v7303;

    // 0x18115c691: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18115c6ae: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf2197fa571a66714;

    // 0x18115c6cd: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xc37cfe76ca2c5195;

    // 0x18115c6d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18115c6e0: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xc37cfe76ca2c5196;

    // 0x18115c710: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7457;

    // 0x18115c724: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x68d97d38d5cd4a96;

    // 0x18115c745: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7577;

    // 0x18115c771: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v7324;

    // 0x18115c77c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x78;
    *(uint8_t*)0x7fff001fedc6 = 0x94;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x6c;
    *(uint8_t*)0x7fff001fedc1 = 0x5d;
    *(uint64_t*)0x7fff001fedc0 = v7645;

    // 0x18115c784: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t612;
    *(uint8_t*)0x7fff001fee0e = t613;
    *(uint8_t*)0x7fff001fee0d = t614;
    *(uint8_t*)0x7fff001fee0c = t615;
    *(uint8_t*)0x7fff001fee0b = t616;
    *(uint8_t*)0x7fff001fee0a = t617;
    *(uint8_t*)0x7fff001fee09 = t618;
    *(uint64_t*)0x7fff001fee08 = v7658;

    // 0x18115c78c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t619;
    *(uint8_t*)0x7fff001fed3e = t620;
    *(uint8_t*)0x7fff001fed3d = t621;
    *(uint8_t*)0x7fff001fed3c = t622;
    *(uint8_t*)0x7fff001fed3b = t623;
    *(uint8_t*)0x7fff001fed3a = t624;
    *(uint8_t*)0x7fff001fed39 = t625;
    *(uint64_t*)0x7fff001fed38 = v7671;

    // 0x18115c797: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v7684;

    // 0x18115c7a2: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t626;
    *(uint8_t*)0x7fff001fed26 = t627;
    *(uint8_t*)0x7fff001fed25 = t628;
    *(uint8_t*)0x7fff001fed24 = t629;
    *(uint8_t*)0x7fff001fed23 = t630;
    *(uint8_t*)0x7fff001fed22 = t631;
    *(uint8_t*)0x7fff001fed21 = t632;
    *(uint64_t*)0x7fff001fed20 = v7697;

    // 0x18115c7b0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t633;
    *(uint8_t*)0x7fff001fed1e = t634;
    *(uint8_t*)0x7fff001fed1d = t635;
    *(uint8_t*)0x7fff001fed1c = t636;
    *(uint8_t*)0x7fff001fed1b = t637;
    *(uint8_t*)0x7fff001fed1a = t638;
    *(uint8_t*)0x7fff001fed19 = t639;
    *(uint64_t*)0x7fff001fed18 = v7710;

    // 0x18115c7be: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t640;
    *(uint8_t*)0x7fff001fed46 = t641;
    *(uint8_t*)0x7fff001fed45 = t642;
    *(uint8_t*)0x7fff001fed44 = t643;
    *(uint8_t*)0x7fff001fed43 = t644;
    *(uint8_t*)0x7fff001fed42 = t645;
    *(uint8_t*)0x7fff001fed41 = t646;
    *(uint64_t*)0x7fff001fed40 = v7723;

    // 0x18115c7cc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t647;
    *(uint8_t*)0x7fff001fed06 = t648;
    *(uint8_t*)0x7fff001fed05 = t649;
    *(uint8_t*)0x7fff001fed04 = t650;
    *(uint8_t*)0x7fff001fed03 = t651;
    *(uint8_t*)0x7fff001fed02 = t652;
    *(uint8_t*)0x7fff001fed01 = t653;
    *(uint64_t*)0x7fff001fed00 = v7736;

    // 0x18115c7da: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v7749;

    // 0x18115c7e8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t654;
    *(uint8_t*)0x7fff001fedd6 = t655;
    *(uint8_t*)0x7fff001fedd5 = t656;
    *(uint8_t*)0x7fff001fedd4 = t657;
    *(uint8_t*)0x7fff001fedd3 = t658;
    *(uint8_t*)0x7fff001fedd2 = t659;
    *(uint8_t*)0x7fff001fedd1 = t660;
    *(uint64_t*)0x7fff001fedd0 = v7762;

    // 0x18115c7f3: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t661;
    *(uint8_t*)0x7fff001fed4e = t662;
    *(uint8_t*)0x7fff001fed4d = t663;
    *(uint8_t*)0x7fff001fed4c = t664;
    *(uint8_t*)0x7fff001fed4b = t665;
    *(uint8_t*)0x7fff001fed4a = t666;
    *(uint8_t*)0x7fff001fed49 = t667;
    *(uint64_t*)0x7fff001fed48 = v7775;

    // 0x18115c801: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t668;
    *(uint8_t*)0x7fff001fece6 = t669;
    *(uint8_t*)0x7fff001fece5 = t670;
    *(uint8_t*)0x7fff001fece4 = t671;
    *(uint8_t*)0x7fff001fece3 = t672;
    *(uint8_t*)0x7fff001fece2 = t673;
    *(uint8_t*)0x7fff001fece1 = t674;
    *(uint64_t*)0x7fff001fece0 = v7788;

    // 0x18115c808: mov qword ptr [rdi + r8], r10
    *(uint64_t*)0x7fff001ff0c0 = v7622;

    // 0x18115c816: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x18115c839: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7869;

    // 0x18115c84a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1f0;

    // 0x18115c869: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7937;

    // 0x18115c87a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x1f8;

    // 0x18115c8a3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x200;

    // 0x18115c8c2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8062;

    // 0x18115c8d5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18115c8f2: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8132;

    // 0x18115c903: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x210;

    // 0x18115c922: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8200;

    // 0x18115c930: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v7343;

    // 0x18115c93a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x218;

    // 0x18115c959: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8279;

    // 0x18115c96a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x220;

    // 0x18115c9aa: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7550;

    // 0x18115c9bd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8423;

    // 0x18115c9d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8413;

    // 0x18115c9de: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115c9fa: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115ca1e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v8568;

    // 0x18115cad9: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8699;

    // 0x18115cb54: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9b0df1bc40e7330f;

    // 0x18115cc2a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9172;

    // 0x18115cc74: cmp r10, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x18115cc88: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9279;

    // 0x18115ccbb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t676;
    *(uint8_t*)0x7fff001fed76 = t677;
    *(uint8_t*)0x7fff001fed75 = t678;
    *(uint8_t*)0x7fff001fed74 = t679;
    *(uint8_t*)0x7fff001fed73 = t680;
    *(uint8_t*)0x7fff001fed72 = t681;
    *(uint8_t*)0x7fff001fed71 = t682;
    *(uint64_t*)0x7fff001fed70 = v9350;

    // 0x18115ccc9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x78;
    *(uint8_t*)0x7fff001fedce = 0x94;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x93;
    *(uint8_t*)0x7fff001fedcb = 0x52;
    *(uint8_t*)0x7fff001fedca = 0x6c;
    *(uint8_t*)0x7fff001fedc9 = 0x5d;
    *(uint64_t*)0x7fff001fedc8 = v9370;

    // 0x18115cd58: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0xa7;
    *(uint8_t*)0x7fff001fed85 = 0x95;
    *(uint8_t*)0x7fff001fed84 = 0x66;
    *(uint8_t*)0x7fff001fed83 = 0xf2;
    *(uint8_t*)0x7fff001fed82 = 0x30;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v9534;

    // 0x18115cda1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x77;
    *(uint8_t*)0x7fff001fed8e = 0x15;
    *(uint8_t*)0x7fff001fed8d = 0x1;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0xe3;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0xbe;
    *(uint64_t*)0x7fff001fed88 = v9616;

    // 0x18115cdac: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9636;

    // 0x18115cdb6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x47;
    *(uint8_t*)0x7fff001fedfe = 0xde;
    *(uint8_t*)0x7fff001fedfd = 0xe0;
    *(uint8_t*)0x7fff001fedfc = 0xfd;
    *(uint8_t*)0x7fff001fedfb = 0xee;
    *(uint8_t*)0x7fff001fedfa = 0x59;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v9145;

    // 0x18115cdd3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9691;

    // 0x18115ce24: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb6;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0x7;
    *(uint8_t*)0x7fff001fed94 = 0x76;
    *(uint8_t*)0x7fff001fed93 = 0xeb;
    *(uint8_t*)0x7fff001fed92 = 0x41;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v9793;

    // 0x18115ce5f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9857;

    // 0x18115ce70: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9673;

    // 0x18115ceb8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9978;

    // 0x18115cf61: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10169;

    // 0x18115cfa6: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v10241;

    // 0x18115cfc1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa265d8abbbcbd8bd;

    // 0x18115d045: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10302;

    // 0x18115d050: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x6;
    *(uint8_t*)0x7fff001fee16 = 0xc1;
    *(uint8_t*)0x7fff001fee15 = 0xc0;
    *(uint8_t*)0x7fff001fee14 = 0x5;
    *(uint8_t*)0x7fff001fee13 = 0x7f;
    *(uint8_t*)0x7fff001fee12 = 0x98;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v10465;

    // 0x18115d093: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10545;

    // 0x18115d0f2: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x6;
    *(uint8_t*)0x7fff001fee46 = 0xc1;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0x5;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x98;
    *(uint8_t*)0x7fff001fee41 = 0x2b;
    *(uint64_t*)0x7fff001fee40 = v10465;

    // 0x18115d0f6: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10606;

    // 0x18115d119: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v10708;

    // 0x18115d133: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t690;
    *(uint8_t*)0x7fff001feebe = t691;
    *(uint8_t*)0x7fff001feebd = t692;
    *(uint8_t*)0x7fff001feebc = t693;
    *(uint8_t*)0x7fff001feebb = t694;
    *(uint8_t*)0x7fff001feeba = t695;
    *(uint8_t*)0x7fff001feeb9 = t696;
    *(uint64_t*)0x7fff001feeb8 = v10743;

    // 0x18115d170: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t697;
    *(uint8_t*)0x7fff001feec6 = t698;
    *(uint8_t*)0x7fff001feec5 = t699;
    *(uint8_t*)0x7fff001feec4 = t700;
    *(uint8_t*)0x7fff001feec3 = t701;
    *(uint8_t*)0x7fff001feec2 = t702;
    *(uint8_t*)0x7fff001feec1 = t703;
    *(uint64_t*)0x7fff001feec0 = v10805;

    // 0x18115d1a6: mov qword ptr [r12 + 0xb8], r10
    *(uint64_t*)0x7fff001feef8 = v10876;

    // 0x18115d1cb: mov qword ptr [r12 + 0xc0], r10
    *(uint64_t*)0x7fff001fef00 = v10905;

    // 0x18115d228: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v11034;

    // 0x18115d248: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v11069;

    // 0x18115d265: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11104;

    // 0x18115d285: mov qword ptr [r12 + 0x138], rdx
    *(uint64_t*)0x7fff001fef78 = v11139;

    // 0x18115d28d: imul edx, ebx, 0xbdbabe3f
    *(bytes<0>*)<sym> = t704;

    // 0x18115d2a0: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v11177;

    // 0x18115d2c0: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v11212;

    // 0x18115d33e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11367;

    // 0x18115d361: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11397;

    // 0x18115d381: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11428;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v11613;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1e7 = v11221;
    *(uint8_t*)0x7fff001ff1e6 = v11222;
    *(uint8_t*)0x7fff001ff1e5 = v11223;
    *(uint8_t*)0x7fff001ff1e4 = v11224;
    *(uint8_t*)0x7fff001ff1e3 = v11225;
    *(uint8_t*)0x7fff001ff1e2 = v11226;
    *(uint8_t*)0x7fff001ff1e1 = v11227;
    *(uint8_t*)0x7fff001ff1df = v11186;
    *(uint8_t*)0x7fff001ff1de = v11187;
    *(uint8_t*)0x7fff001ff1dd = v11188;
    *(uint8_t*)0x7fff001ff1dc = v11189;
    *(uint8_t*)0x7fff001ff1db = v11190;
    *(uint8_t*)0x7fff001ff1da = v11191;
    *(uint8_t*)0x7fff001ff1d9 = v11192;
    *(uint128_t*)0x7fff001ff1d8 = v11699;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t713;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2415;
    *(uint8_t*)0x7fff001ff136 = v2416;
    *(uint8_t*)0x7fff001ff135 = v2417;
    *(uint8_t*)0x7fff001ff134 = v2418;
    *(uint8_t*)0x7fff001ff133 = v2419;
    *(uint8_t*)0x7fff001ff132 = v2420;
    *(uint8_t*)0x7fff001ff131 = v2421;
    *(uint8_t*)0x7fff001ff130 = v2422;
    *(uint8_t*)0x7fff001ff12f = v10914;
    *(uint8_t*)0x7fff001ff12e = v10915;
    *(uint8_t*)0x7fff001ff12d = v10916;
    *(uint8_t*)0x7fff001ff12c = v10917;
    *(uint8_t*)0x7fff001ff12b = v10918;
    *(uint8_t*)0x7fff001ff12a = v10919;
    *(uint8_t*)0x7fff001ff129 = v10920;
    *(uint128_t*)0x7fff001ff128 = v12030;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v2365;
    *(uint8_t*)0x7fff001ff116 = v2366;
    *(uint8_t*)0x7fff001ff115 = v2367;
    *(uint8_t*)0x7fff001ff114 = v2368;
    *(uint8_t*)0x7fff001ff113 = v2369;
    *(uint8_t*)0x7fff001ff112 = v2370;
    *(uint8_t*)0x7fff001ff111 = v2371;
    *(uint8_t*)0x7fff001ff110 = v2372;
    *(uint8_t*)0x7fff001ff10f = v2346;
    *(uint8_t*)0x7fff001ff10e = v2347;
    *(uint8_t*)0x7fff001ff10d = v2348;
    *(uint8_t*)0x7fff001ff10c = v2349;
    *(uint8_t*)0x7fff001ff10b = v2350;
    *(uint8_t*)0x7fff001ff10a = v2351;
    *(uint8_t*)0x7fff001ff109 = v2352;
    *(uint128_t*)0x7fff001ff108 = v12091;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2316;
    *(uint8_t*)0x7fff001ff0f6 = v2317;
    *(uint8_t*)0x7fff001ff0f5 = v2318;
    *(uint8_t*)0x7fff001ff0f4 = v2319;
    *(uint8_t*)0x7fff001ff0f3 = v2320;
    *(uint8_t*)0x7fff001ff0f2 = v2321;
    *(uint8_t*)0x7fff001ff0f1 = v2322;
    *(uint8_t*)0x7fff001ff0f0 = v2323;
    *(uint8_t*)0x7fff001ff0ef = v10814;
    *(uint8_t*)0x7fff001ff0ee = v10815;
    *(uint8_t*)0x7fff001ff0ed = v10816;
    *(uint8_t*)0x7fff001ff0ec = v10817;
    *(uint8_t*)0x7fff001ff0eb = v10818;
    *(uint8_t*)0x7fff001ff0ea = v10819;
    *(uint8_t*)0x7fff001ff0e9 = v10820;
    *(uint128_t*)0x7fff001ff0e8 = v12152;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v10752;
    *(uint8_t*)0x7fff001ff0e6 = v10753;
    *(uint8_t*)0x7fff001ff0e5 = v10754;
    *(uint8_t*)0x7fff001ff0e4 = v10755;
    *(uint8_t*)0x7fff001ff0e3 = v10756;
    *(uint8_t*)0x7fff001ff0e2 = v10757;
    *(uint8_t*)0x7fff001ff0e1 = v10758;
    *(uint8_t*)0x7fff001ff0df = v2275;
    *(uint8_t*)0x7fff001ff0de = v2276;
    *(uint8_t*)0x7fff001ff0dd = v2277;
    *(uint8_t*)0x7fff001ff0dc = v2278;
    *(uint8_t*)0x7fff001ff0db = v2279;
    *(uint8_t*)0x7fff001ff0da = v2280;
    *(uint8_t*)0x7fff001ff0d9 = v2281;
    *(uint128_t*)0x7fff001ff0d8 = v12183;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x7f;
    *(uint8_t*)0x7fff001ff0ba = 0xff;
    *(uint8_t*)0x7fff001ff0b9 = 0xb6;
    *(uint128_t*)0x7fff001ff0b8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v10717;
    *(uint8_t*)0x7fff001ff0a6 = v10718;
    *(uint8_t*)0x7fff001ff0a5 = v10719;
    *(uint8_t*)0x7fff001ff0a4 = v10720;
    *(uint8_t*)0x7fff001ff0a3 = v10721;
    *(uint8_t*)0x7fff001ff0a2 = v10722;
    *(uint8_t*)0x7fff001ff0a1 = v10723;
    *(uint8_t*)0x7fff001ff09f = v2146;
    *(uint8_t*)0x7fff001ff09e = v2147;
    *(uint8_t*)0x7fff001ff09d = v2148;
    *(uint8_t*)0x7fff001ff09c = v2149;
    *(uint8_t*)0x7fff001ff09b = v2150;
    *(uint8_t*)0x7fff001ff09a = v2151;
    *(uint8_t*)0x7fff001ff099 = v2152;
    *(uint128_t*)0x7fff001ff098 = v12304;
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
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x2;
    *(uint128_t*)0x7fff001ff068 = 0x6c1c0057f982bfa;

    // 0x180b85ad3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff068 = v12449;

    // 0x180b85ae4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff208 = v12470;

    // 0x180baa509: push rbp
    *(uint8_t*)0x7fff001ff057 = t718;
    *(uint8_t*)0x7fff001ff056 = t719;
    *(uint8_t*)0x7fff001ff055 = t720;
    *(uint8_t*)0x7fff001ff054 = t721;
    *(uint8_t*)0x7fff001ff053 = t722;
    *(uint8_t*)0x7fff001ff052 = t723;
    *(uint8_t*)0x7fff001ff051 = t724;
    *(uint64_t*)0x7fff001ff050 = v11609;

    // 0x180baa51c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v12531;

    // 0x180baa52b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fef77 = v11711;
    *(uint8_t*)0x7fff001fef76 = v11712;
    *(uint8_t*)0x7fff001fef75 = v11713;
    *(uint8_t*)0x7fff001fef74 = v11714;
    *(uint8_t*)0x7fff001fef73 = v11715;
    *(uint8_t*)0x7fff001fef72 = v11716;
    *(uint8_t*)0x7fff001fef71 = v11717;
    *(uint64_t*)0x7fff001fef70 = v12544;

    // 0x180baa561: mov ecx, edx
    *(bytes<0>*)<sym> = t725;

    // 0x180baa5d7: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001feff7 = t726;
    *(uint8_t*)0x7fff001feff6 = t727;
    *(uint8_t*)0x7fff001feff5 = t728;
    *(uint8_t*)0x7fff001feff4 = t729;
    *(uint8_t*)0x7fff001feff3 = v11715;
    *(uint8_t*)0x7fff001feff2 = v11716;
    *(uint8_t*)0x7fff001feff1 = v11717;
    *(uint64_t*)0x7fff001feff0 = v12654;

    // 0x180baa60a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001ff02f = t730;
    *(uint8_t*)0x7fff001ff02e = t731;
    *(uint8_t*)0x7fff001ff02d = t732;
    *(uint8_t*)0x7fff001ff02c = t733;
    *(uint8_t*)0x7fff001ff02b = t734;
    *(uint8_t*)0x7fff001ff02a = t735;
    *(uint8_t*)0x7fff001ff029 = t736;
    *(uint64_t*)0x7fff001ff028 = v12714;

    // 0x180baa656: cmp r9, rcx
    *(bytes<0>*)<sym> = t737;

    // 0x180baa65d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12889;

    // 0x180baa67c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001ff000 = v12929;

    // 0x180baa680: and edi, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x180baa682: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fefb7 = t739;
    *(uint8_t*)0x7fff001fefb6 = t740;
    *(uint8_t*)0x7fff001fefb5 = t741;
    *(uint8_t*)0x7fff001fefb4 = t742;
    *(uint8_t*)0x7fff001fefb3 = t743;
    *(uint8_t*)0x7fff001fefb2 = t744;
    *(uint8_t*)0x7fff001fefb1 = t745;
    *(uint64_t*)0x7fff001fefb0 = v12943;

    // 0x180baa697: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29108fde3e964c31;

    // 0x180baa69a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff04f = 0x0;

    // 0x180baa6aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29108fde3e964c32;

    // 0x180baa6b3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001ff018 = v12996;

    // 0x180baa6d2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fef2f = 0x33;
    *(uint8_t*)0x7fff001fef2e = 0x98;
    *(uint8_t*)0x7fff001fef2d = 0x30;
    *(uint8_t*)0x7fff001fef2c = 0x68;
    *(uint8_t*)0x7fff001fef2b = 0x52;
    *(uint8_t*)0x7fff001fef2a = 0x22;
    *(uint8_t*)0x7fff001fef29 = 0x38;
    *(uint64_t*)0x7fff001fef28 = v13043;

    // 0x180baa6de: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001ff008 = v13056;

    // 0x180baa6e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff047 = t746;
    *(uint8_t*)0x7fff001ff046 = t747;
    *(uint8_t*)0x7fff001ff045 = t748;
    *(uint8_t*)0x7fff001ff044 = t749;
    *(uint8_t*)0x7fff001ff043 = t750;
    *(uint8_t*)0x7fff001ff042 = t751;
    *(uint8_t*)0x7fff001ff041 = t752;
    *(uint64_t*)0x7fff001ff040 = v13069;

    // 0x180baa6f0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint64_t*)0x7fff001fef78 = v13082;

    // 0x180baa6fc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fefa7 = t753;
    *(uint8_t*)0x7fff001fefa6 = t754;
    *(uint8_t*)0x7fff001fefa5 = t755;
    *(uint8_t*)0x7fff001fefa4 = t756;
    *(uint8_t*)0x7fff001fefa3 = t757;
    *(uint8_t*)0x7fff001fefa2 = t758;
    *(uint8_t*)0x7fff001fefa1 = t759;
    *(uint64_t*)0x7fff001fefa0 = v13095;

    // 0x180baa70b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff017 = t760;
    *(uint8_t*)0x7fff001ff016 = t761;
    *(uint8_t*)0x7fff001ff015 = t762;
    *(uint8_t*)0x7fff001ff014 = t763;
    *(uint8_t*)0x7fff001ff013 = t764;
    *(uint8_t*)0x7fff001ff012 = t765;
    *(uint8_t*)0x7fff001ff011 = t766;
    *(uint64_t*)0x7fff001ff010 = v13108;

    // 0x180baa717: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feec7 = t767;
    *(uint8_t*)0x7fff001feec6 = t768;
    *(uint8_t*)0x7fff001feec5 = t769;
    *(uint8_t*)0x7fff001feec4 = t770;
    *(uint8_t*)0x7fff001feec3 = t771;
    *(uint8_t*)0x7fff001feec2 = t772;
    *(uint8_t*)0x7fff001feec1 = t773;
    *(uint64_t*)0x7fff001feec0 = v13121;

    // 0x180baa726: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13134;

    // 0x180baa735: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff037 = t774;
    *(uint8_t*)0x7fff001ff036 = t775;
    *(uint8_t*)0x7fff001ff035 = t776;
    *(uint8_t*)0x7fff001ff034 = t777;
    *(uint8_t*)0x7fff001ff033 = t778;
    *(uint8_t*)0x7fff001ff032 = t779;
    *(uint8_t*)0x7fff001ff031 = t780;
    *(uint64_t*)0x7fff001ff030 = v13147;

    // 0x180baa741: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fefb8 = v13160;

    // 0x180baa750: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fefa8 = v13173;

    // 0x180baa75f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v13186;

    // 0x180baa776: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13201;

    // 0x180baa785: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13214;

    // 0x180baa78f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13227;

    // 0x180baa7a2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd4369e2a9e66caf7;

    // 0x180baa7a8: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fef88 = v13257;

    // 0x180baa7bb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd4369e2a9e66caf8;

    // 0x180baa7ef: mov qword ptr [rsi + r8], r15
    *(uint8_t*)0x7fff001fef1f = t767;
    *(uint8_t*)0x7fff001fef1e = t768;
    *(uint8_t*)0x7fff001fef1d = t769;
    *(uint8_t*)0x7fff001fef1c = t770;
    *(uint8_t*)0x7fff001fef1b = t771;
    *(uint8_t*)0x7fff001fef1a = t772;
    *(uint8_t*)0x7fff001fef19 = t773;
    *(uint64_t*)0x7fff001fef18 = v13121;

    // 0x180baa814: mov qword ptr [rsi + r8], r14
    *(uint64_t*)0x7fff001fef18 = v13134;

    // 0x180baa839: mov qword ptr [rsi + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v13199;

    // 0x180baa85e: mov qword ptr [rdx + r8], r9
    *(uint64_t*)0x7fff001fef18 = v13173;

    // 0x180baa886: mov qword ptr [rdx + r8], r11
    *(uint64_t*)0x7fff001fef18 = v13186;

    // 0x180baa8af: mov qword ptr [rdx + r8], rax
    *(uint64_t*)0x7fff001fef18 = v13544;

    // 0x180baa8d4: mov qword ptr [rdx + r8], r13
    *(uint64_t*)0x7fff001fef18 = v13201;

    // 0x180baa903: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v13632;

    // 0x180baa943: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fef18 = v13675;

    // 0x180baa975: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fef18 = v13741;

    // 0x180baa9aa: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001feeaf = 0xb3;
    *(uint8_t*)0x7fff001feeae = 0x88;
    *(uint8_t*)0x7fff001feead = 0xc0;
    *(uint8_t*)0x7fff001feeac = 0x8c;
    *(uint8_t*)0x7fff001feeab = 0xbb;
    *(uint8_t*)0x7fff001feeaa = 0x49;
    *(uint8_t*)0x7fff001feea9 = 0xcb;
    *(uint64_t*)0x7fff001feea8 = v13795;

    // 0x180baa9be: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x4d;
    *(uint8_t*)0x7fff001fef1e = 0x34;
    *(uint8_t*)0x7fff001fef1d = 0x76;
    *(uint8_t*)0x7fff001fef1c = 0x36;
    *(uint64_t*)0x7fff001fef18 = v13815;

    // 0x180baa9e3: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fef90 = v13791;

    // 0x180baa9f0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fef5f = 0x79;
    *(uint8_t*)0x7fff001fef5e = 0xcf;
    *(uint8_t*)0x7fff001fef5d = 0xd5;
    *(uint8_t*)0x7fff001fef5c = 0x4;
    *(uint8_t*)0x7fff001fef5b = 0xa;
    *(uint8_t*)0x7fff001fef5a = 0xbd;
    *(uint8_t*)0x7fff001fef59 = 0x32;
    *(uint64_t*)0x7fff001fef58 = v12557;

    // 0x180baaa03: mov dword ptr [rax + r8], ecx
    *(uint8_t*)0x7fff001fef1b = 0x4b;
    *(uint8_t*)0x7fff001fef1a = 0x8b;
    *(uint8_t*)0x7fff001fef19 = 0xfe;
    *(uint32_t*)0x7fff001fef18 = 0x4b8bfee8;

    // 0x180baaa16: mov eax, r13d
    *(bytes<0>*)<sym> = t781;

    // 0x180baaa19: shl eax, 5
    *(bytes<0>*)<sym> = t782;

    // 0x180baaa3e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fefc7 = t783;
    *(uint8_t*)0x7fff001fefc6 = t784;
    *(uint8_t*)0x7fff001fefc5 = t785;
    *(uint8_t*)0x7fff001fefc4 = t786;
    *(uint8_t*)0x7fff001fefc3 = t787;
    *(uint8_t*)0x7fff001fefc2 = t788;
    *(uint8_t*)0x7fff001fefc1 = t789;
    *(uint64_t*)0x7fff001fefc0 = v13975;

    // 0x180baaa48: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t790;

    // 0x180baaa4b: and ecx, esi
    *(bytes<0>*)<sym> = t791;

    // 0x180baaa4d: sub eax, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x180baaa5f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff027 = t793;
    *(uint8_t*)0x7fff001ff026 = t794;
    *(uint8_t*)0x7fff001ff025 = t795;
    *(uint8_t*)0x7fff001ff024 = t796;
    *(uint8_t*)0x7fff001ff023 = t797;
    *(uint8_t*)0x7fff001ff022 = t798;
    *(uint8_t*)0x7fff001ff021 = t799;
    *(uint64_t*)0x7fff001ff020 = v14024;

    // 0x180baaa6a: cmp rcx, 0x40
    *(bytes<0>*)<sym> = t800;

    // 0x180baaa6e: adc eax, 0
    *(bytes<0>*)<sym> = t801;

    // 0x180baaaef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fefd0 = v14207;

    // 0x180baab07: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x33dde75d33f926e5;

    // 0x180baab0d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001fefc8 = v14259;

    // 0x180baab48: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fefe0 = v14152;

    // 0x180baab5a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4754e1cc58dcc0de;

    // 0x180baab60: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fefd8 = v14369;

    // 0x180baab8e: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x180baaba9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x48b413cbdb0d234d;

    // 0x180baabaf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v14480;

    // 0x180baabb9: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001feff8 = 0x0;

    // 0x180baabc9: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fefe8 = v14103;

    // 0x180baac1b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001feed7 = 0x7c;
    *(uint8_t*)0x7fff001feed6 = 0xea;
    *(uint8_t*)0x7fff001feed5 = 0x7d;
    *(uint8_t*)0x7fff001feed4 = 0x79;
    *(uint8_t*)0x7fff001feed3 = 0x79;
    *(uint8_t*)0x7fff001feed2 = 0xa2;
    *(uint8_t*)0x7fff001feed1 = 0xc3;
    *(uint64_t*)0x7fff001feed0 = v14615;

    // 0x180baac3c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x2c;
    *(uint8_t*)0x7fff001fef4e = 0xb4;
    *(uint8_t*)0x7fff001fef4d = 0x86;
    *(uint8_t*)0x7fff001fef4c = 0x45;
    *(uint8_t*)0x7fff001fef4b = 0x93;
    *(uint8_t*)0x7fff001fef4a = 0x7c;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14644;

    // 0x180baac5d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v12426;

    // 0x180baacaf: shr r12d, 0x12
    *(bytes<0>*)<sym> = t802;

    // 0x180baad04: cmp r11, rbx
    *(bytes<0>*)<sym> = t803;

    // 0x180baad24: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180baad52: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t804;

    // 0x180baad55: and ecx, edx
    *(bytes<0>*)<sym> = t805;

    // 0x180baad57: sub edi, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x180baad66: cmp rsi, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t807;

    // 0x180baad6a: adc edi, 0
    *(bytes<0>*)<sym> = t808;

    // 0x180baad74: cmp rsi, rax
    *(bytes<0>*)<sym> = t809;

    // 0x180baad77: sbb edi, 0
    *(bytes<0>*)<sym> = t810;

    // 0x180baad7d: cmp rcx, 0x48
    *(bytes<0>*)<sym> = t811;

    // 0x180baad83: adc edx, 0
    *(bytes<0>*)<sym> = t812;

    // 0x180baae29: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001feecf = t813;
    *(uint8_t*)0x7fff001feece = t814;
    *(uint8_t*)0x7fff001feecd = t815;
    *(uint8_t*)0x7fff001feecc = t816;
    *(uint8_t*)0x7fff001feecb = t817;
    *(uint8_t*)0x7fff001feeca = t818;
    *(uint8_t*)0x7fff001feec9 = t819;
    *(uint64_t*)0x7fff001feec8 = v15202;

    // 0x180baae50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd98398948396699f;

    // 0x180baae5a: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint32_t*)0x7fff001fef68 = 0x0;

    // 0x180baae6d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fefc7 = 0x4d;
    *(uint8_t*)0x7fff001fefc6 = 0x34;
    *(uint8_t*)0x7fff001fefc5 = 0x76;
    *(uint8_t*)0x7fff001fefc4 = 0x36;
    *(uint8_t*)0x7fff001fefc3 = 0x4b;
    *(uint8_t*)0x7fff001fefc2 = 0x8b;
    *(uint8_t*)0x7fff001fefc1 = 0xfe;
    *(uint64_t*)0x7fff001fefc0 = v15269;

    // 0x180baae96: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fef98 = v15363;

    // 0x180baaea9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd18fcb58d72219f3;

    // 0x180baaeb3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001ff020 = v15490;

    // 0x180baaef6: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x234a1b533309a711;

    // 0x180baaf02: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint32_t*)0x7fff001fef6c = 0x0;

    // 0x180baaf6b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001feedf = t820;
    *(uint8_t*)0x7fff001feede = t821;
    *(uint8_t*)0x7fff001feedd = t822;
    *(uint8_t*)0x7fff001feedc = t823;
    *(uint8_t*)0x7fff001feedb = t824;
    *(uint8_t*)0x7fff001feeda = t825;
    *(uint8_t*)0x7fff001feed9 = t826;
    *(uint64_t*)0x7fff001feed8 = v15693;

    // 0x180baaf97: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint32_t*)0x7fff001fef64 = 0x0;

    // 0x180baafa2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v15763;

    // 0x180bab041: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feeef = t827;
    *(uint8_t*)0x7fff001feeee = t828;
    *(uint8_t*)0x7fff001feeed = t829;
    *(uint8_t*)0x7fff001feeec = t830;
    *(uint8_t*)0x7fff001feeeb = t831;
    *(uint8_t*)0x7fff001feeea = t832;
    *(uint8_t*)0x7fff001feee9 = t833;
    *(uint64_t*)0x7fff001feee8 = v15948;

    // 0x180bab08a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001feee7 = t834;
    *(uint8_t*)0x7fff001feee6 = t835;
    *(uint8_t*)0x7fff001feee5 = t836;
    *(uint8_t*)0x7fff001feee4 = t837;
    *(uint8_t*)0x7fff001feee3 = t838;
    *(uint8_t*)0x7fff001feee2 = t839;
    *(uint8_t*)0x7fff001feee1 = t840;
    *(uint64_t*)0x7fff001feee0 = v16030;

    // 0x180bab0ab: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001feef7 = t841;
    *(uint8_t*)0x7fff001feef6 = t842;
    *(uint8_t*)0x7fff001feef5 = t843;
    *(uint8_t*)0x7fff001feef4 = t844;
    *(uint8_t*)0x7fff001feef3 = t845;
    *(uint8_t*)0x7fff001feef2 = t846;
    *(uint8_t*)0x7fff001feef1 = t847;
    *(uint64_t*)0x7fff001feef0 = v16070;

    // 0x180bab0b9: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16092;

    // 0x180bab0d0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v16113;

    // 0x180bab0fc: and ecx, edx
    *(bytes<0>*)<sym> = t848;

    // 0x180bab101: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff02f = t849;
    *(uint8_t*)0x7fff001ff02e = t850;
    *(uint8_t*)0x7fff001ff02d = t851;
    *(uint8_t*)0x7fff001ff02c = t852;
    *(uint8_t*)0x7fff001ff02b = t853;
    *(uint8_t*)0x7fff001ff02a = t854;
    *(uint8_t*)0x7fff001ff029 = t855;
    *(uint64_t*)0x7fff001ff028 = v16168;

    // 0x180bab179: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001feff0 = v16317;

    // 0x180bab184: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fef07 = t856;
    *(uint8_t*)0x7fff001fef06 = t857;
    *(uint8_t*)0x7fff001fef05 = t858;
    *(uint8_t*)0x7fff001fef04 = t859;
    *(uint8_t*)0x7fff001fef03 = t860;
    *(uint8_t*)0x7fff001fef02 = t861;
    *(uint8_t*)0x7fff001fef01 = t862;
    *(uint64_t*)0x7fff001fef00 = v16339;

    // 0x180bab1a0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v16387;

    // 0x180bab1a8: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v16400;

    // 0x180bab2c0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v16719;

    // 0x180bab316: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fef97 = t863;
    *(uint8_t*)0x7fff001fef96 = t864;
    *(uint8_t*)0x7fff001fef95 = t865;
    *(uint8_t*)0x7fff001fef94 = t866;
    *(uint8_t*)0x7fff001fef93 = t867;
    *(uint8_t*)0x7fff001fef92 = t868;
    *(uint8_t*)0x7fff001fef91 = t869;
    *(uint64_t*)0x7fff001fef90 = v16821;

    // 0x180bab396: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feff7 = 0x48;
    *(uint8_t*)0x7fff001feff6 = 0x2b;
    *(uint8_t*)0x7fff001feff5 = 0x42;
    *(uint8_t*)0x7fff001feff4 = 0x6e;
    *(uint8_t*)0x7fff001feff3 = 0x44;
    *(uint8_t*)0x7fff001feff2 = 0x73;
    *(uint8_t*)0x7fff001feff1 = 0x95;
    *(uint64_t*)0x7fff001feff0 = v16967;

    // 0x180bab3a7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v16808;

    // 0x180bab3ed: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v16939;

    // 0x180bab3f4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fefff = t870;
    *(uint8_t*)0x7fff001feffe = t871;
    *(uint8_t*)0x7fff001feffd = t872;
    *(uint8_t*)0x7fff001feffc = t873;
    *(uint8_t*)0x7fff001feffb = t874;
    *(uint8_t*)0x7fff001feffa = t875;
    *(uint8_t*)0x7fff001feff9 = t876;
    *(uint64_t*)0x7fff001feff8 = v17106;

    // 0x180bab42b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff02f = t877;
    *(uint8_t*)0x7fff001ff02e = t878;
    *(uint8_t*)0x7fff001ff02d = t879;
    *(uint8_t*)0x7fff001ff02c = t880;
    *(uint8_t*)0x7fff001ff02b = t881;
    *(uint8_t*)0x7fff001ff02a = t882;
    *(uint8_t*)0x7fff001ff029 = t883;
    *(uint64_t*)0x7fff001ff028 = v17184;

    // 0x180bab466: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001ff03f = t884;
    *(uint8_t*)0x7fff001ff03e = t885;
    *(uint8_t*)0x7fff001ff03d = t886;
    *(uint8_t*)0x7fff001ff03c = t887;
    *(uint8_t*)0x7fff001ff03b = t888;
    *(uint8_t*)0x7fff001ff03a = t889;
    *(uint8_t*)0x7fff001ff039 = t890;
    *(uint64_t*)0x7fff001ff038 = v17267;

    // 0x180bab49c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001ff008 = v17360;

    // 0x180bab4e1: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x1b68f9cab0;

    // 0x180bab4ea: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfffffff64b8bfee8;

    // 0x180bab505: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001ff030 = v17512;

    // 0x180bab555: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17591;

    // 0x180bab5b5: cmp r9, rdx
    *(bytes<0>*)<sym> = v17691;

    // 0x180bab5c0: cmp r9, rcx
    *(bytes<0>*)<sym> = v17691;

    // 0x180bab5cc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001ff040 = v17760;

    // 0x180bab5d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v17730;

    // 0x180bab5e3: cmp rdi, rcx
    *(bytes<0>*)<sym> = v17698;

    // 0x180bab5ec: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bab6ad: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v17349;

    // 0x180bab6fa: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001ff06f = t891;
    *(uint8_t*)0x7fff001ff06e = t892;
    *(uint8_t*)0x7fff001ff06d = t893;
    *(uint8_t*)0x7fff001ff06c = t894;
    *(uint8_t*)0x7fff001ff06b = t895;
    *(uint8_t*)0x7fff001ff06a = t896;
    *(uint8_t*)0x7fff001ff069 = t897;
    *(uint64_t*)0x7fff001ff068 = v18156;

    // 0x180bab701: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v18169;

    // 0x180bab705: mov qword ptr [rsi + 0x38], r12
    *(uint8_t*)0x7fff001ff0a7 = t898;
    *(uint8_t*)0x7fff001ff0a6 = t899;
    *(uint8_t*)0x7fff001ff0a5 = t900;
    *(uint8_t*)0x7fff001ff0a4 = t901;
    *(uint8_t*)0x7fff001ff0a3 = t902;
    *(uint8_t*)0x7fff001ff0a2 = t903;
    *(uint8_t*)0x7fff001ff0a1 = t904;
    *(uint64_t*)0x7fff001ff0a0 = v17623;

    // 0x180bab709: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001ff0e7 = t905;
    *(uint8_t*)0x7fff001ff0e6 = t906;
    *(uint8_t*)0x7fff001ff0e5 = t907;
    *(uint8_t*)0x7fff001ff0e4 = t908;
    *(uint8_t*)0x7fff001ff0e3 = t909;
    *(uint8_t*)0x7fff001ff0e2 = t910;
    *(uint8_t*)0x7fff001ff0e1 = t911;
    *(uint64_t*)0x7fff001ff0e0 = v17972;

    // 0x180bab70d: mov qword ptr [rsi + 0x80], r11
    *(uint8_t*)0x7fff001ff0ef = t912;
    *(uint8_t*)0x7fff001ff0ee = t913;
    *(uint8_t*)0x7fff001ff0ed = t914;
    *(uint8_t*)0x7fff001ff0ec = t915;
    *(uint8_t*)0x7fff001ff0eb = t916;
    *(uint8_t*)0x7fff001ff0ea = t917;
    *(uint8_t*)0x7fff001ff0e9 = t918;
    *(uint64_t*)0x7fff001ff0e8 = v18109;

    // 0x180bab71c: movzx eax, al
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x180bab733: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001ff10f = t921;
    *(uint8_t*)0x7fff001ff10e = t922;
    *(uint8_t*)0x7fff001ff10d = t923;
    *(uint8_t*)0x7fff001ff10c = t924;
    *(uint8_t*)0x7fff001ff10b = t925;
    *(uint8_t*)0x7fff001ff10a = t926;
    *(uint8_t*)0x7fff001ff109 = t927;
    *(uint64_t*)0x7fff001ff108 = v18262;

    // 0x180bab741: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v18014;

    // 0x180bab75c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff00f = t928;
    *(uint8_t*)0x7fff001ff00e = t929;
    *(uint8_t*)0x7fff001ff00d = t930;
    *(uint8_t*)0x7fff001ff00c = t931;
    *(uint8_t*)0x7fff001ff00b = t932;
    *(uint8_t*)0x7fff001ff00a = t933;
    *(uint8_t*)0x7fff001ff009 = t934;
    *(uint64_t*)0x7fff001ff008 = v18320;

    // 0x180bab767: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v18342;

    // 0x180bab77c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001ff007 = t935;
    *(uint8_t*)0x7fff001ff006 = t936;
    *(uint8_t*)0x7fff001ff005 = t937;
    *(uint8_t*)0x7fff001ff004 = t938;
    *(uint8_t*)0x7fff001ff003 = t939;
    *(uint8_t*)0x7fff001ff002 = t940;
    *(uint8_t*)0x7fff001ff001 = t941;
    *(uint64_t*)0x7fff001ff000 = v18365;

    // 0x180bab7a7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001ff017 = t942;
    *(uint8_t*)0x7fff001ff016 = t943;
    *(uint8_t*)0x7fff001ff015 = t944;
    *(uint8_t*)0x7fff001ff014 = t945;
    *(uint8_t*)0x7fff001ff013 = t946;
    *(uint8_t*)0x7fff001ff012 = t947;
    *(uint8_t*)0x7fff001ff011 = t948;
    *(uint64_t*)0x7fff001ff010 = v18404;

    // 0x180bab7b2: and r8d, esi
    *(bytes<0>*)<sym> = t949;

    // 0x180bab844: cmp r15, r9
    *(bytes<0>*)<sym> = 0xfffffff7247e807c;

    // 0x180bab865: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001ff12f = t950;
    *(uint8_t*)0x7fff001ff12e = t951;
    *(uint8_t*)0x7fff001ff12d = t952;
    *(uint8_t*)0x7fff001ff12c = t953;
    *(uint8_t*)0x7fff001ff12b = t954;
    *(uint8_t*)0x7fff001ff12a = t955;
    *(uint8_t*)0x7fff001ff129 = t956;
    *(uint64_t*)0x7fff001ff128 = v18646;

    // 0x180bab894: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v18694;

    // 0x180bab89e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fefbf = t964;
    *(uint8_t*)0x7fff001fefbe = t965;
    *(uint8_t*)0x7fff001fefbd = t966;
    *(uint8_t*)0x7fff001fefbc = t967;
    *(uint8_t*)0x7fff001fefbb = t968;
    *(uint8_t*)0x7fff001fefba = t969;
    *(uint8_t*)0x7fff001fefb9 = t970;
    *(uint64_t*)0x7fff001fefb8 = v18709;

    // 0x180bab8d3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff007 = t971;
    *(uint8_t*)0x7fff001ff006 = t972;
    *(uint8_t*)0x7fff001ff005 = t973;
    *(uint8_t*)0x7fff001ff004 = t974;
    *(uint8_t*)0x7fff001ff003 = t975;
    *(uint8_t*)0x7fff001ff002 = t976;
    *(uint8_t*)0x7fff001ff001 = t977;
    *(uint64_t*)0x7fff001ff000 = v18769;

    // 0x180bab901: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v18765;

    // 0x180bab908: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v18822;

    // 0x180bab92f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v18869;

    // 0x180bab947: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef77 = v11711;
    *(uint8_t*)0x7fff001fef76 = v11712;
    *(uint8_t*)0x7fff001fef75 = v11713;
    *(uint8_t*)0x7fff001fef74 = v11714;
    *(uint8_t*)0x7fff001fef73 = v11715;
    *(uint8_t*)0x7fff001fef72 = v11716;
    *(uint8_t*)0x7fff001fef71 = v11717;
    *(uint64_t*)0x7fff001fef70 = v18888;

    // 0x180bab952: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff03f = t978;
    *(uint8_t*)0x7fff001ff03e = t979;
    *(uint8_t*)0x7fff001ff03d = t980;
    *(uint8_t*)0x7fff001ff03c = t981;
    *(uint8_t*)0x7fff001ff03b = t982;
    *(uint8_t*)0x7fff001ff03a = t983;
    *(uint8_t*)0x7fff001ff039 = t984;
    *(uint64_t*)0x7fff001ff038 = v18907;

    // 0x180bab964: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v18940;

    // 0x180baba6a: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001ff15f = t985;
    *(uint8_t*)0x7fff001ff15e = t986;
    *(uint8_t*)0x7fff001ff15d = t987;
    *(uint8_t*)0x7fff001ff15c = t988;
    *(uint8_t*)0x7fff001ff15b = t989;
    *(uint8_t*)0x7fff001ff15a = t990;
    *(uint8_t*)0x7fff001ff159 = t991;
    *(uint64_t*)0x7fff001ff158 = v19220;

    // 0x180baba9d: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v19285;

    // 0x180babac0: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001ff18f = t992;
    *(uint8_t*)0x7fff001ff18e = t993;
    *(uint8_t*)0x7fff001ff18d = t994;
    *(uint8_t*)0x7fff001ff18c = t995;
    *(uint8_t*)0x7fff001ff18b = t996;
    *(uint8_t*)0x7fff001ff18a = t997;
    *(uint8_t*)0x7fff001ff189 = t998;
    *(uint64_t*)0x7fff001ff188 = v19320;

    // 0x180babae3: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff1df = t999;
    *(uint8_t*)0x7fff001ff1de = t1000;
    *(uint8_t*)0x7fff001ff1dd = t1001;
    *(uint8_t*)0x7fff001ff1dc = t1002;
    *(uint8_t*)0x7fff001ff1db = t1003;
    *(uint8_t*)0x7fff001ff1da = t1004;
    *(uint8_t*)0x7fff001ff1d9 = t1005;
    *(uint64_t*)0x7fff001ff1d8 = v19371;

    // 0x180babb02: mov qword ptr [rsi + 0x178], rcx
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v19406;

    // 0x180babb8b: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001ff207 = t1006;
    *(uint8_t*)0x7fff001ff206 = t1007;
    *(uint8_t*)0x7fff001ff205 = t1008;
    *(uint8_t*)0x7fff001ff204 = t1009;
    *(uint8_t*)0x7fff001ff203 = t1010;
    *(uint8_t*)0x7fff001ff202 = t1011;
    *(uint8_t*)0x7fff001ff201 = t1012;
    *(uint64_t*)0x7fff001ff200 = v19558;

    // 0x180babba6: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001ff20f = t1013;
    *(uint8_t*)0x7fff001ff20e = t1014;
    *(uint8_t*)0x7fff001ff20d = t1015;
    *(uint8_t*)0x7fff001ff20c = t1016;
    *(uint8_t*)0x7fff001ff20b = t1017;
    *(uint8_t*)0x7fff001ff20a = t1018;
    *(uint8_t*)0x7fff001ff209 = t1019;
    *(uint64_t*)0x7fff001ff208 = v19587;

    // 0x1803dfae6: call 0x180390039
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x1;
    *(uint8_t*)0x7fff001ff063 = 0x80;
    *(uint8_t*)0x7fff001ff062 = 0x3d;
    *(uint8_t*)0x7fff001ff061 = 0xfa;
    *(uint64_t*)0x7fff001ff060 = 0x1803dfaeb;
```
