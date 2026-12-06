# Devirtualized pseudocode — chain bdll_1803dbfb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dbfb8` |
| seed | `0x2b69cd577bcf4331` |
| insns_emulated | `4000` |
| expected_insns | `1479` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802923e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2677 |
| raw mem_writes | 17128 |
| stmts after lifting | 19805 |
| constant-only writes before fold | 18056 |
| constant-only writes after fold  | 18056 |
| byte-stores coalesced | 1059 |
| stmts killed by DCE | 1886 |
| CSE duplicate RHS avoided | 141 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.44 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000420
   rcx = 0x600000003cb0
   rdx = 0x7fff002029b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1802923eb
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = zext<?>(v2820)
    t6 = zext<?>(v2823)
    t7 = zext<?>(v2832)
    t8 = (v2840 >> 0x1b)
    t9 = (v2862 >> 0x1b)
   t10 = zext<?>(v2873)
   t11 = zext<?>(v2876)
   t12 = concat(0x0, (((~(v2893) & ~(v2897)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v2901)
   t14 = zext<?>(v2910)
   t15 = zext<?>(v2915)
   t16 = zext<?>(v2931)
   t17 = zext<?>(v2942)
   t18 = (v2932 << 0x1b)
   t19 = (v2833 | v2950)
   t20 = (v2964 >> 0x36)
   t21 = (v2995 >> 0x36)
   t22 = zext<?>(v3015)
   t23 = concat(0x0, (((~(v3033) & ~(v3037)) == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v3053 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3057)
   t26 = zext<?>(v3065)
   t27 = concat(extract<63:16>(v3081), ((extract<15:0>(v3065) + extract<15:0>(v3015)) + zext<?>(v3075)))
   t28 = zext<?>(v3092)
   t29 = (v3093 << 0x36)
   t30 = (v2957 & v3102)
   t31 = (v3104 | v3095)
   t32 = (v3180 - v3111)
   t33 = zext<?>(v3423)
   t34 = zext<?>(v3426)
   t35 = zext<?>(v3435)
   t36 = concat(0x0, ((v3452 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3460)
   t38 = (v3469 << 0x1b)
   t39 = (v3436 | v3471)
   t40 = concat(0x0, ((v3497 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3501)
   t42 = zext<?>(v3509)
   t43 = zext<?>(v3518)
   t44 = (v3519 << 0x36)
   t45 = (v3478 & v3534)
   t46 = (v3536 | v3527)
   t47 = (v3550 - v3543)
   t48 = zext<?>(v4069)
   t49 = zext<?>(v4072)
   t50 = zext<?>(v4080)
   t51 = zext<?>(v4083)
   t52 = zext<?>(v4092)
   t53 = concat(0x0, (((~(v4129) & ~(v4133)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4152)
   t55 = zext<?>(v4155)
   t56 = zext<?>(v4158)
   t57 = zext<?>(v4183)
   t58 = (v4184 << 0x1b)
   t59 = (v4093 | v4205)
   t60 = zext<?>(v4219)
   t61 = zext<?>(v4236)
   t62 = concat(0x0, (((~(v4254) & ~(v4258)) == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4304)
   t65 = zext<?>(v4312)
   t66 = concat(extract<63:16>(v4335), ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v4322)))
   t67 = zext<?>(v4366)
   t68 = (v4367 << 0x36)
   t69 = (v4212 & v4376)
   t70 = (v4378 | v4369)
   t71 = (v4422 - v4385)
   t72 = (v4414 + v4424)
   t73 = (v4442 + v4424)
   t74 = (v4477 + v4469)
   t75 = zext<?>(v4493)
   t76 = zext<?>(v4502)
   t77 = zext<?>(v4515)
   t78 = zext<?>(v4535)
   t79 = (v4536 << 0x1b)
   t80 = (v4531 | v4546)
   t81 = zext<?>(v4560)
   t82 = concat(extract<63:16>(v4578), ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v4572)))
   t83 = zext<?>(v4591)
   t84 = (v4592 << 0x36)
   t85 = (v4553 & v4601)
   t86 = (v4603 | v4594)
   t87 = (v4891 - v4657)
   t88 = (v5684 - v5686)
   t89 = (v5161 + v5688)
   t90 = (v5704 - v5500)
   t91 = (v5720 + v5712)
   t92 = (v5732 + v5688)
   t93 = (v5739 - v5500)
   t94 = (v5500 + v5686)
   t95 = (v5777 + v5769)
   t96 = zext<?>(v5793)
   t97 = zext<?>(v5802)
   t98 = zext<?>(v5813)
   t99 = zext<?>(v5833)
  t100 = (v5834 << 0x1b)
  t101 = (v5829 | v5844)
  t102 = zext<?>(v5858)
  t103 = concat(extract<63:16>(v5887), ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v5868)))
  t104 = zext<?>(v5898)
  t105 = (v5899 << 0x36)
  t106 = (v5851 & v5908)
  t107 = (v5910 | v5901)
  t108 = (v6000 - v5924)
  t109 = (v6992 - v7006)
  t110 = (v7032 + v7024)
  t111 = (v7872 ^ v7868)
  t112 = (v7874 * v7868)
  t113 = (v7885 >> 0x3c)
  t114 = (v7894 >> 0x20)
  t115 = (v7896 >> (zext<64>(extract<7:0>(v7887)) & 0x3f))
  t116 = (v7903 ^ v7881)
  t117 = (v7919 ^ v7917)
  t118 = (v7921 * v7917)
  t119 = (v7932 >> 0x3c)
  t120 = (v7941 >> 0x20)
  t121 = (v7943 >> (zext<64>(extract<7:0>(v7934)) & 0x3f))
  t122 = (v7910 * v7868)
  t123 = (v7950 ^ v7928)
  t124 = (v7961 * v7917)
  t125 = (v7957 ^ v7968)
  t126 = (v7981 ^ v7979)
  t127 = (v7983 * v7979)
  t128 = (v7994 >> 0x3c)
  t129 = (v8003 >> 0x20)
  t130 = (v8005 >> (zext<64>(extract<7:0>(v7996)) & 0x3f))
  t131 = (v8019 ^ v7972)
  t132 = (v8012 ^ v7990)
  t133 = (v8028 * v7979)
  t134 = (v8035 ^ v7968)
  t135 = (v8046 ^ v8039)
  t136 = (v8048 | v8021)
  t137 = (v8064 ^ v8062)
  t138 = (v8066 * v8062)
  t139 = (v8077 >> 0x3c)
  t140 = (v8086 >> 0x20)
  t141 = (v8088 >> (zext<64>(extract<7:0>(v8079)) & 0x3f))
  t142 = (v8095 ^ v8073)
  t143 = (v8102 * v8062)
  t144 = (v8109 ^ v7968)
  t145 = (v8120 ^ v8113)
  t146 = (v8122 | v8055)
  t147 = concat(0x0, ((v8158 == 1) ? 0x1 : 0x0))
  t148 = (v7870 ^ v8175)
  t149 = (v8177 * v8175)
  t150 = (v8188 >> 0x3c)
  t151 = (v8197 >> 0x20)
  t152 = (v8199 >> (zext<64>(extract<7:0>(v8190)) & 0x3f))
  t153 = (v8206 ^ v8184)
  t154 = (v8213 * v8175)
  t155 = (v8220 ^ v7968)
  t156 = (v8268 + v8260)
  t157 = zext<?>(v8312)
  t158 = (v8380 * v8362)
  t159 = (v8394 - v8362)
  t160 = (v8481 - v8362)
  t161 = -(v8591)
  t162 = zext<?>(v8818)
  t163 = zext<?>(v8821)
  t164 = zext<?>(v8829)
  t165 = zext<?>(v8832)
  t166 = zext<?>(v8841)
  t167 = concat(0x0, (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v8888)
  t169 = zext<?>(v8897)
  t170 = zext<?>(v8906)
  t171 = concat(0x0, ((v8923 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v8931)
  t173 = (v8940 << 0x1b)
  t174 = (v8842 | v8942)
  t175 = zext<?>(v8965)
  t176 = concat(0x0, (((~(v8983) & ~(v8987)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v9003 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v9007)
  t179 = zext<?>(v9015)
  t180 = concat(0x0, ((v9035 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v9039)
  t182 = zext<?>(v9047)
  t183 = zext<?>(v9056)
  t184 = (v8949 & v9065)
  t185 = (v9057 << 0x36)
  t186 = (v9067 | v9074)
  t187 = (v9109 - v9081)
  t188 = (v9127 ^ v3287)
  t189 = (v9136 - v9081)
  t190 = (v9607 - v9129)
  t191 = -(v9129)
  t192 = (v9129 + v9626)
  t193 = (v9634 - v9626)
  t194 = (v9703 - v9695)
  t195 = -(v9695)
  t196 = (v9875 - v9881)
  t197 = (v9877 - v9897)
  t198 = (v9919 - v9897)
  t199 = (v10007 - v10014)
  t200 = (v10024 + v10016)
  t201 = (v10049 - v10014)
  t202 = -(v10098)
  t203 = zext<?>(v10161)
  t204 = zext<?>(v10242)
  t205 = (v10322 - v10320)
  t206 = (v10438 + v8224)
  t207 = (v10809 * v10807)
  t208 = (v10815 >> 0x20)
  t209 = (v10824 >> 0x3c)
  t210 = (v10817 >> (zext<64>(extract<7:0>(v10826)) & 0x3f))
  t211 = (v10833 ^ v10811)
  t212 = (v10840 * v10807)
  t213 = (v10847 ^ v10645)
  t214 = (v10858 * v10851)
  t215 = (v10864 ^ v10860)
  t216 = (v10805 * v10851)
  t217 = (v10893 ^ v10803)
  t218 = (v10915 * v10851)
  t219 = (v10921 ^ v10917)
  t220 = (v10933 + v10923)
  t221 = (((v10988 | v10992) == 1) ? v10930 : v10984)
  t222 = (v11044 & 0xf)
  t223 = (v11046 - 0x10)
  t224 = (v10930 - v11053)
  t225 = (v10933 - v11053)
  t226 = (v10923 + v11053)
  t227 = (v11061 + 0x80)
  t228 = (v11069 + 0x80)
  t229 = (v11077 - 0x80)
  t230 = (v11263 + 0x80)
  t231 = (v11271 + 0x80)
  t232 = (v11279 - 0x80)
  t233 = (v11464 + 0x80)
  t234 = (v11472 + 0x80)
  t235 = (v11480 - 0x80)
  t236 = (v11665 + 0x80)
  t237 = (v11673 + 0x80)
  t238 = (v11681 - 0x80)
  t239 = (v11866 + 0x80)
  t240 = (v11874 + 0x80)
  t241 = (v11882 - 0x80)
  t242 = (v12067 + 0x80)
  t243 = (v12075 + 0x80)
  t244 = (v12083 - 0x80)
  t245 = (v12268 + 0x80)
  t246 = (v12276 + 0x80)
  t247 = (v12284 - 0x80)
  t248 = (v12469 + 0x80)
  t249 = (v12477 + 0x80)
  t250 = (v12485 - 0x80)
  t251 = (v12670 + 0x80)
  t252 = (v12678 + 0x80)
  t253 = (v12686 - 0x80)
  t254 = (v12871 + 0x80)
  t255 = (v12879 + 0x80)
  t256 = (v12887 - 0x80)
  t257 = (v13072 + 0x80)
  t258 = (v13080 + 0x80)
  t259 = (v13088 - 0x80)
  t260 = (v13273 + 0x80)
  t261 = (v13281 + 0x80)
  t262 = (v13289 - 0x80)
  t263 = (v13474 + 0x80)
  t264 = (v13482 + 0x80)
  t265 = (v13490 - 0x80)
  t266 = (v13675 + 0x80)
  t267 = (v13683 + 0x80)
  t268 = (v13691 - 0x80)
  t269 = (v13876 + 0x80)
  t270 = (v13884 + 0x80)
  t271 = (v13892 - 0x80)
  t272 = (v14077 + 0x80)
  t273 = (v14085 + 0x80)
  t274 = (v14093 - 0x80)
  t275 = (v14278 + 0x80)
  t276 = (v14286 + 0x80)
  t277 = (v14294 - 0x80)
  t278 = (v14479 + 0x80)
  t279 = (v14487 + 0x80)
  t280 = (v14495 - 0x80)
  t281 = (v14680 + 0x80)
  t282 = (v14688 + 0x80)
  t283 = (v14696 - 0x80)
  t284 = (v14881 + 0x80)
  t285 = (v14889 + 0x80)
  t286 = (v14897 - 0x80)
  t287 = (v15082 + 0x80)
  t288 = (v15090 + 0x80)
  t289 = (v15098 - 0x80)
  t290 = (v15283 + 0x80)
  t291 = (v15291 + 0x80)
  t292 = (v15299 - 0x80)
  t293 = (v15484 + 0x80)
  t294 = (v15492 + 0x80)
  t295 = (v15500 - 0x80)
  t296 = (v15685 + 0x80)
  t297 = (v15693 + 0x80)
  t298 = (v15701 - 0x80)
  t299 = (v15886 + 0x80)
  t300 = (v15894 + 0x80)
  t301 = (v15902 - 0x80)
  t302 = (v16087 + 0x80)
  t303 = (v16095 + 0x80)
  t304 = (v16103 - 0x80)
  t305 = (v16288 + 0x80)
  t306 = (v16296 + 0x80)
  t307 = (v16304 - 0x80)
  t308 = (v16489 + 0x80)
  t309 = (v16497 + 0x80)
  t310 = (v16505 - 0x80)
  t311 = (v16690 + 0x80)
  t312 = (v16698 + 0x80)
  t313 = (v16706 - 0x80)
  t314 = (v16891 + 0x80)
  t315 = (v16899 + 0x80)
  t316 = (v16907 - 0x80)
  t317 = (v17092 + 0x80)
  t318 = (v17100 + 0x80)
  t319 = (v17108 - 0x80)
  t320 = (v17293 + 0x80)
  t321 = (v17301 + 0x80)
  t322 = (v17309 - 0x80)
  t323 = (v17494 + 0x80)
  t324 = (v17502 + 0x80)
  t325 = (v17510 - 0x80)
  t326 = (v17695 + 0x80)
  t327 = (v17703 + 0x80)
  t328 = (v17711 - 0x80)
  t329 = (v17896 + 0x80)
  t330 = (v17904 + 0x80)
  t331 = (v17912 - 0x80)
  t332 = (v18097 + 0x80)
  t333 = (v18105 + 0x80)
  t334 = (v18113 - 0x80)
  t335 = (v18298 + 0x80)
  t336 = (v18306 + 0x80)
  t337 = (v18314 - 0x80)
  t338 = (v18499 + 0x80)
  t339 = (v18507 + 0x80)
  t340 = (v18515 - 0x80)
  t341 = (v18700 + 0x80)
  t342 = (v18708 + 0x80)
  t343 = (v18716 - 0x80)
  t344 = (v18901 + 0x80)
  t345 = (v18909 + 0x80)
  t346 = (v18917 - 0x80)
  t347 = (v19102 + 0x80)
  t348 = (v19110 + 0x80)
  t349 = (v19118 - 0x80)
  t350 = (v19303 + 0x80)
  t351 = (v19311 + 0x80)
  t352 = (v19319 - 0x80)
  t353 = (v19504 + 0x80)
  t354 = (v19512 + 0x80)
  t355 = (v19520 - 0x80)
  t356 = (v19705 + 0x80)
  t357 = (v19713 + 0x80)
  t358 = (v19721 - 0x80)
  t359 = (v19906 + 0x80)
  t360 = (v19914 + 0x80)
  t361 = (v19922 - 0x80)
  t362 = (v20107 + 0x80)
  t363 = (v20115 + 0x80)
  t364 = (v20123 - 0x80)
  t365 = (v20308 + 0x80)
  t366 = (v20316 + 0x80)
  t367 = (v20324 - 0x80)
  t368 = (v20509 + 0x80)
  t369 = (v20517 + 0x80)
  t370 = (v20525 - 0x80)
  t371 = (v20710 + 0x80)
  t372 = (v20718 + 0x80)
  t373 = (v20726 - 0x80)
  t374 = (v20911 + 0x80)
  t375 = (v20919 + 0x80)
  t376 = (v20927 - 0x80)
  t377 = (v21112 + 0x80)
  t378 = (v21120 + 0x80)
  t379 = (v21128 - 0x80)
  t380 = (v21313 + 0x80)
  t381 = (v21321 + 0x80)
  t382 = (v21329 - 0x80)
  t383 = (v21514 + 0x80)
  t384 = (v21522 + 0x80)
  t385 = (v21530 - 0x80)
  t386 = (v21715 + 0x80)
  t387 = (v21723 + 0x80)
  t388 = (v21731 - 0x80)
  t389 = (v21916 + 0x80)
  t390 = (v21924 + 0x80)
  t391 = (v21932 - 0x80)
  t392 = (v22117 + 0x80)
  t393 = (v22125 + 0x80)
  t394 = (v22133 - 0x80)
  t395 = (v22318 + 0x80)
  t396 = (v22326 + 0x80)
  t397 = (v22334 - 0x80)
  t398 = (v22519 + 0x80)
  t399 = (v22527 + 0x80)
  t400 = (v22535 - 0x80)
  t401 = (v22720 + 0x80)
  t402 = (v22728 + 0x80)
  t403 = (v22736 - 0x80)
  t404 = (v22921 + 0x80)
  t405 = (v22929 + 0x80)
  t406 = (v22937 - 0x80)
  t407 = (v23122 + 0x80)
  t408 = (v23130 + 0x80)
  t409 = (v23138 - 0x80)
  t410 = (v23323 + 0x80)
  t411 = (v23331 + 0x80)
  t412 = (v23339 - 0x80)
  t413 = (v23524 + 0x80)
  t414 = (v23532 + 0x80)
  t415 = (v23540 - 0x80)
  t416 = (v23725 + 0x80)
  t417 = (v23733 + 0x80)
  t418 = (v23741 - 0x80)
  t419 = (v23926 + 0x80)
  t420 = (v23934 + 0x80)
  t421 = (v23942 - 0x80)
  t422 = (v24127 + 0x80)
  t423 = (v24135 + 0x80)
  t424 = (v24143 - 0x80)
  t425 = (v24328 + 0x80)
  t426 = (v24336 + 0x80)
  t427 = (v24344 - 0x80)
  t428 = (v24529 + 0x80)
  t429 = (v24537 + 0x80)
  t430 = (v24545 - 0x80)
  t431 = (v24730 + 0x80)
  t432 = (v24738 + 0x80)
  t433 = (v24746 - 0x80)
  t434 = (v24931 + 0x80)
  t435 = (v24939 + 0x80)
  t436 = (v24947 - 0x80)
  t437 = (v25132 + 0x80)
  t438 = (v25140 + 0x80)
  t439 = (v25148 - 0x80)
  t440 = (v25333 + 0x80)
  t441 = (v25341 + 0x80)
  t442 = (v25349 - 0x80)
  t443 = (v25534 + 0x80)
  t444 = (v25542 + 0x80)
  t445 = (v25550 - 0x80)
  t446 = (v25735 + 0x80)
  t447 = (v25743 + 0x80)
  t448 = (v25751 - 0x80)
  t449 = (v25936 + 0x80)
  t450 = (v25944 + 0x80)
  t451 = (v25952 - 0x80)
  t452 = (v26137 + 0x80)
  t453 = (v26145 + 0x80)
  t454 = (v26153 - 0x80)
  t455 = (v26338 + 0x80)
  t456 = (v26346 + 0x80)
  t457 = (v26354 - 0x80)
  t458 = (v26539 + 0x80)
  t459 = (v26547 + 0x80)
  t460 = (v26555 - 0x80)
  t461 = (v26740 + 0x80)
  t462 = (v26748 + 0x80)
  t463 = (v26756 - 0x80)
  t464 = (v26941 + 0x80)
  t465 = (v26949 + 0x80)
  t466 = (v26957 - 0x80)
  t467 = (v27142 + 0x80)
  t468 = (v27150 + 0x80)
  t469 = (v27158 - 0x80)
  t470 = (v27343 + 0x80)
  t471 = (v27351 + 0x80)
  t472 = (v27359 - 0x80)
  t473 = (v27544 + 0x80)
  t474 = (v27552 + 0x80)
  t475 = (v27560 - 0x80)
  t476 = (v27745 + 0x80)
  t477 = (v27753 + 0x80)
  t478 = (v27761 - 0x80)
  t479 = (v27946 + 0x80)
  t480 = (v27954 + 0x80)
  t481 = (v27962 - 0x80)
  t482 = (v28147 + 0x80)
  t483 = (v28155 + 0x80)
  t484 = (v28163 - 0x80)
  t485 = (v28348 + 0x80)
  t486 = (v28356 + 0x80)
  t487 = (v28364 - 0x80)
  t488 = (v28549 + 0x80)
  t489 = (v28557 + 0x80)
  t490 = (v28565 - 0x80)
  t491 = (v28750 + 0x80)
  t492 = (v28758 + 0x80)
  t493 = (v28766 - 0x80)
  t494 = (v28951 + 0x80)
  t495 = (v28959 + 0x80)
  t496 = (v28967 - 0x80)
  t497 = (v29152 + 0x80)
  t498 = (v29160 + 0x80)
  t499 = (v29168 - 0x80)
  t500 = (v29353 + 0x80)
  t501 = (v29361 + 0x80)
  t502 = (v29369 - 0x80)
  t503 = (v29554 + 0x80)
  t504 = (v29562 + 0x80)
  t505 = (v29570 - 0x80)
  t506 = (v29755 + 0x80)
  t507 = (v29763 + 0x80)
  t508 = (v29771 - 0x80)
  t509 = (v29956 + 0x80)
  t510 = (v29964 + 0x80)
  t511 = (v29972 - 0x80)
  t512 = (v30157 + 0x80)
  t513 = (v30165 + 0x80)
  t514 = (v30173 - 0x80)
  t515 = (v30358 + 0x80)
  t516 = (v30366 + 0x80)
  t517 = (v30374 - 0x80)
  t518 = (v30559 + 0x80)
  t519 = (v30567 + 0x80)
  t520 = (v30575 - 0x80)
  t521 = (v30760 + 0x80)
  t522 = (v30768 + 0x80)
  t523 = (v30776 - 0x80)
  t524 = (v30961 + 0x80)
  t525 = (v30969 + 0x80)
  t526 = (v30977 - 0x80)
  t527 = (v31162 + 0x80)
  t528 = (v31170 + 0x80)
  t529 = (v31178 - 0x80)
  t530 = (v31363 + 0x80)
  t531 = (v31371 + 0x80)
  t532 = (v31379 - 0x80)
  t533 = (v31564 + 0x80)
  t534 = (v31572 + 0x80)
  t535 = (v31580 - 0x80)
  t536 = (v31765 + 0x80)
  t537 = (v31773 + 0x80)
  t538 = (v31781 - 0x80)
  t539 = (v31966 + 0x80)
  t540 = (v31974 + 0x80)
  t541 = (v31982 - 0x80)
  t542 = (v32167 + 0x80)
  t543 = (v32175 + 0x80)
  t544 = (v32183 - 0x80)
  t545 = (v32368 + 0x80)
  t546 = (v32376 + 0x80)
  t547 = (v32384 - 0x80)
  t548 = (v32569 + 0x80)
  t549 = (v32577 + 0x80)
  t550 = (v32585 - 0x80)
  t551 = (v32770 + 0x80)
  t552 = (v32778 + 0x80)
  t553 = (v32786 - 0x80)
  t554 = (v32971 + 0x80)
  t555 = (v32979 + 0x80)
  t556 = (v32987 - 0x80)
  t557 = (v33172 + 0x80)
  t558 = (v33180 + 0x80)
  t559 = (v33188 - 0x80)
  t560 = (v33373 + 0x80)
  t561 = (v33381 + 0x80)
  t562 = (v33389 - 0x80)
  t563 = (v33574 + 0x80)
  t564 = (v33582 + 0x80)
  t565 = (v33590 - 0x80)
  t566 = extract<63:56>(v2059)
  t567 = extract<55:48>(v2059)
  t568 = extract<47:40>(v2059)
  t569 = extract<39:32>(v2059)
  t570 = extract<31:24>(v2059)
  t571 = extract<23:16>(v2059)
  t572 = extract<15:8>(v2059)
  t573 = extract<63:56>(v2050)
  t574 = extract<55:48>(v2050)
  t575 = extract<47:40>(v2050)
  t576 = extract<39:32>(v2050)
  t577 = extract<31:24>(v2050)
  t578 = extract<23:16>(v2050)
  t579 = extract<15:8>(v2050)
  t580 = extract<63:56>(v2056)
  t581 = extract<55:48>(v2056)
  t582 = extract<47:40>(v2056)
  t583 = extract<39:32>(v2056)
  t584 = extract<31:24>(v2056)
  t585 = extract<23:16>(v2056)
  t586 = extract<15:8>(v2056)
  t587 = extract<63:56>(v2048)
  t588 = extract<55:48>(v2048)
  t589 = extract<47:40>(v2048)
  t590 = extract<39:32>(v2048)
  t591 = extract<31:24>(v2048)
  t592 = extract<23:16>(v2048)
  t593 = extract<15:8>(v2048)
  t594 = extract<63:56>(v2049)
  t595 = extract<55:48>(v2049)
  t596 = extract<47:40>(v2049)
  t597 = extract<39:32>(v2049)
  t598 = extract<31:24>(v2049)
  t599 = extract<23:16>(v2049)
  t600 = extract<15:8>(v2049)
  t601 = extract<63:56>(v2055)
  t602 = extract<55:48>(v2055)
  t603 = extract<47:40>(v2055)
  t604 = extract<39:32>(v2055)
  t605 = extract<31:24>(v2055)
  t606 = extract<23:16>(v2055)
  t607 = extract<15:8>(v2055)
  t608 = extract<63:56>(v2054)
  t609 = extract<55:48>(v2054)
  t610 = extract<47:40>(v2054)
  t611 = extract<39:32>(v2054)
  t612 = extract<31:24>(v2054)
  t613 = extract<23:16>(v2054)
  t614 = extract<15:8>(v2054)
  t615 = extract<63:56>(v2051)
  t616 = extract<55:48>(v2051)
  t617 = extract<47:40>(v2051)
  t618 = extract<39:32>(v2051)
  t619 = extract<31:24>(v2051)
  t620 = extract<23:16>(v2051)
  t621 = extract<15:8>(v2051)
  t622 = extract<63:56>(v2247)
  t623 = extract<55:48>(v2247)
  t624 = extract<47:40>(v2247)
  t625 = extract<39:32>(v2247)
  t626 = extract<31:24>(v2247)
  t627 = extract<23:16>(v2247)
  t628 = extract<15:8>(v2247)
  t629 = extract<63:56>(v2058)
  t630 = extract<55:48>(v2058)
  t631 = extract<47:40>(v2058)
  t632 = extract<39:32>(v2058)
  t633 = extract<31:24>(v2058)
  t634 = extract<23:16>(v2058)
  t635 = extract<15:8>(v2058)
  t636 = extract<63:56>(v2053)
  t637 = extract<55:48>(v2053)
  t638 = extract<47:40>(v2053)
  t639 = extract<39:32>(v2053)
  t640 = extract<31:24>(v2053)
  t641 = extract<23:16>(v2053)
  t642 = extract<15:8>(v2053)
  t643 = extract<63:56>(v2057)
  t644 = extract<55:48>(v2057)
  t645 = extract<47:40>(v2057)
  t646 = extract<39:32>(v2057)
  t647 = extract<31:24>(v2057)
  t648 = extract<23:16>(v2057)
  t649 = extract<15:8>(v2057)
  t650 = extract<31:0>(v2794)
  t651 = (v2798 & 0x7ffffff)
  t652 = extract<31:0>((v2794 + v2792))
  t653 = (v2809 & 0x7ffffff)
  t654 = (v2820 + 0x30)
  t655 = (v2823 & 0x7ffffff)
  t656 = extract<63:56>(v2842)
  t657 = extract<55:48>(v2842)
  t658 = extract<47:40>(v2842)
  t659 = extract<39:32>(v2842)
  t660 = extract<31:24>(v2842)
  t661 = extract<23:16>(v2842)
  t662 = extract<15:8>(v2842)
  t663 = extract<31:0>(v2866)
  t664 = (v2873 & 0x7ffffff)
  t665 = (v2801 - v2812)
  t666 = (extract<31:0>(v2849) + extract<31:0>(v2899))
  t667 = extract<31:0>((v2902 + v2866))
  t668 = (v2910 & 0x7ffffff)
  t669 = (v2832 - v2812)
  t670 = ((extract<31:0>(v2866) + v2901) + zext<?>(v2925))
  t671 = (v2931 & 0x7ffffff)
  t672 = extract<63:56>(v2792)
  t673 = extract<55:48>(v2792)
  t674 = extract<47:40>(v2792)
  t675 = extract<39:32>(v2792)
  t676 = extract<31:24>(v2792)
  t677 = extract<23:16>(v2792)
  t678 = extract<15:8>(v2792)
  t679 = extract<63:56>(v2977)
  t680 = extract<55:48>(v2977)
  t681 = extract<47:40>(v2977)
  t682 = extract<39:32>(v2977)
  t683 = extract<31:24>(v2977)
  t684 = extract<23:16>(v2977)
  t685 = extract<15:8>(v2977)
  t686 = extract<63:56>(v2864)
  t687 = extract<55:48>(v2864)
  t688 = extract<47:40>(v2864)
  t689 = extract<39:32>(v2864)
  t690 = extract<31:24>(v2864)
  t691 = extract<23:16>(v2864)
  t692 = extract<15:8>(v2864)
  t693 = (extract<31:0>(v3008) + extract<31:0>(v2977))
  t694 = (v2876 - v2915)
  t695 = (v2901 & 0x7ffffff)
  t696 = (extract<31:0>(v3055) & extract<31:0>(v2899))
  t697 = (v3057 | extract<31:0>(v3039))
  t698 = (v2942 - v2915)
  t699 = ((extract<15:0>(v3065) + extract<15:0>(v3015)) + zext<?>(v3075))
  t700 = zext<?>(v3091)
  t701 = extract<63:56>(v3209)
  t702 = extract<55:48>(v3209)
  t703 = extract<47:40>(v3209)
  t704 = extract<39:32>(v3209)
  t705 = extract<31:24>(v3209)
  t706 = extract<23:16>(v3209)
  t707 = extract<15:8>(v3209)
  t708 = extract<63:56>(v3222)
  t709 = extract<55:48>(v3222)
  t710 = extract<47:40>(v3222)
  t711 = extract<39:32>(v3222)
  t712 = extract<31:24>(v3222)
  t713 = extract<23:16>(v3222)
  t714 = extract<15:8>(v3222)
  t715 = extract<63:56>(v3248)
  t716 = extract<55:48>(v3248)
  t717 = extract<47:40>(v3248)
  t718 = extract<39:32>(v3248)
  t719 = extract<31:24>(v3248)
  t720 = extract<23:16>(v3248)
  t721 = extract<15:8>(v3248)
  t722 = extract<63:56>(v3261)
  t723 = extract<55:48>(v3261)
  t724 = extract<47:40>(v3261)
  t725 = extract<39:32>(v3261)
  t726 = extract<31:24>(v3261)
  t727 = extract<23:16>(v3261)
  t728 = extract<15:8>(v3261)
  t729 = extract<63:56>(v3274)
  t730 = extract<55:48>(v3274)
  t731 = extract<47:40>(v3274)
  t732 = extract<39:32>(v3274)
  t733 = extract<31:24>(v3274)
  t734 = extract<23:16>(v3274)
  t735 = extract<15:8>(v3274)
  t736 = extract<63:56>(v3287)
  t737 = extract<55:48>(v3287)
  t738 = extract<47:40>(v3287)
  t739 = extract<39:32>(v3287)
  t740 = extract<31:24>(v3287)
  t741 = extract<23:16>(v3287)
  t742 = extract<15:8>(v3287)
  t743 = extract<63:56>(v3313)
  t744 = extract<55:48>(v3313)
  t745 = extract<47:40>(v3313)
  t746 = extract<39:32>(v3313)
  t747 = extract<31:24>(v3313)
  t748 = extract<23:16>(v3313)
  t749 = extract<15:8>(v3313)
  t750 = extract<63:56>(v3326)
  t751 = extract<55:48>(v3326)
  t752 = extract<47:40>(v3326)
  t753 = extract<39:32>(v3326)
  t754 = extract<31:24>(v3326)
  t755 = extract<23:16>(v3326)
  t756 = extract<15:8>(v3326)
  t757 = extract<63:56>(v3391)
  t758 = extract<55:48>(v3391)
  t759 = extract<47:40>(v3391)
  t760 = extract<39:32>(v3391)
  t761 = extract<31:24>(v3391)
  t762 = extract<23:16>(v3391)
  t763 = extract<15:8>(v3391)
  t764 = extract<31:0>((v2864 + v2792))
  t765 = (v3423 + 0x20)
  t766 = (v3426 & 0x7ffffff)
  t767 = (v3435 - 0x20)
  t768 = (v2910 + extract<31:0>(v3458))
  t769 = (v3460 & 0x7ffffff)
  t770 = (extract<31:0>(v3499) & extract<31:0>(v3458))
  t771 = (v3501 + v3015)
  t772 = (v3509 + v3065)
  t773 = extract<31:0>((v4067 + v3626))
  t774 = (v4069 & 0x7ffffff)
  t775 = (v4080 + 0x138)
  t776 = (v4083 & 0x7ffffff)
  t777 = (0x1ff000 - v4072)
  t778 = extract<31:0>((v4135 + v4150))
  t779 = extract<31:0>((v4153 + v4102))
  t780 = (v4155 & 0x7ffffff)
  t781 = (v4092 - v4072)
  t782 = extract<31:24>(v4072)
  t783 = extract<23:16>(v4072)
  t784 = extract<15:8>(v4072)
  t785 = ((v4152 + 0xfffe0) + zext<?>(v4168))
  t786 = (v4183 & 0x7ffffff)
  t787 = extract<31:0>(v2977)
  t788 = (0xfffe0 - v4158)
  t789 = (v4152 & 0x7ffffff)
  t790 = extract<63:56>(v4153)
  t791 = extract<55:48>(v4153)
  t792 = extract<47:40>(v4153)
  t793 = extract<39:32>(v4153)
  t794 = extract<31:24>((v4135 + v4150))
  t795 = extract<23:16>((v4135 + v4150))
  t796 = extract<15:8>((v4135 + v4150))
  t797 = (extract<31:0>(v4302) & extract<31:0>(v4135))
  t798 = (v4304 | extract<31:0>(v4260))
  t799 = (v4219 - v4158)
  t800 = extract<31:24>(v4158)
  t801 = extract<23:16>(v4158)
  t802 = extract<15:8>(v4158)
  t803 = extract<31:24>(v4312)
  t804 = extract<23:16>(v4312)
  t805 = extract<15:8>(v4312)
  t806 = extract<63:56>(v4237)
  t807 = extract<55:48>(v4237)
  t808 = extract<47:40>(v4237)
  t809 = extract<39:32>(v4237)
  t810 = ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v4322))
  t811 = zext<?>(v4365)
  t812 = (extract<31:0>(v4491) + 0x1ff000)
  t813 = (v4493 + 0x120)
  t814 = (v4502 & 0x7ffffff)
  t815 = (v4515 - v4072)
  t816 = ((v4152 + 0xfffe0) + zext<?>(v4525))
  t817 = (v4535 & 0x7ffffff)
  t818 = (v4560 - v4158)
  t819 = ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v4572))
  t820 = zext<?>(v4590)
  t821 = extract<63:56>(v4650)
  t822 = extract<55:48>(v4650)
  t823 = extract<47:40>(v4650)
  t824 = extract<39:32>(v4650)
  t825 = extract<31:24>(v4650)
  t826 = extract<23:16>(v4650)
  t827 = extract<15:8>(v4650)
  t828 = (extract<31:0>(v5791) + 0x1ff000)
  t829 = (v5793 + 0x130)
  t830 = (v5802 & 0x7ffffff)
  t831 = (v5813 - v4072)
  t832 = ((v4152 + 0xfffe0) + zext<?>(v5823))
  t833 = (v5833 & 0x7ffffff)
  t834 = (v5858 - v4158)
  t835 = ((extract<15:0>(v4312) + extract<15:0>(v2977)) + zext<?>(v5868))
  t836 = zext<?>(v5897)
  t837 = extract<63:56>(v5917)
  t838 = extract<55:48>(v5917)
  t839 = extract<47:40>(v5917)
  t840 = extract<39:32>(v5917)
  t841 = extract<31:24>(v5917)
  t842 = extract<23:16>(v5917)
  t843 = extract<15:8>(v5917)
  t844 = extract<63:56>(v6126)
  t845 = extract<55:48>(v6126)
  t846 = extract<47:40>(v6126)
  t847 = extract<39:32>(v6126)
  t848 = extract<31:24>(v6126)
  t849 = extract<23:16>(v6126)
  t850 = extract<15:8>(v6126)
  t851 = extract<63:56>(v8224)
  t852 = extract<55:48>(v8224)
  t853 = extract<47:40>(v8224)
  t854 = extract<39:32>(v8224)
  t855 = extract<31:24>(v8224)
  t856 = extract<23:16>(v8224)
  t857 = extract<15:8>(v8224)
  t858 = extract<31:0>(v8162)
  t859 = extract<63:56>(v8462)
  t860 = extract<55:48>(v8462)
  t861 = extract<47:40>(v8462)
  t862 = extract<39:32>(v8462)
  t863 = extract<31:24>(v8462)
  t864 = extract<23:16>(v8462)
  t865 = extract<15:8>(v8462)
  t866 = extract<63:56>(v8784)
  t867 = extract<55:48>(v8784)
  t868 = extract<47:40>(v8784)
  t869 = extract<39:32>(v8784)
  t870 = extract<31:24>(v8784)
  t871 = extract<23:16>(v8784)
  t872 = extract<15:8>(v8784)
  t873 = extract<31:0>((v8816 + v8803))
  t874 = (v8818 & 0x7ffffff)
  t875 = (v8829 + 0x20)
  t876 = (v8832 & 0x7ffffff)
  t877 = (0x400 - v8821)
  t878 = (extract<31:0>(v8886) + extract<31:0>(v8884))
  t879 = (0xc0000 + v8888)
  t880 = (0x7ffffff & v8897)
  t881 = (v8841 - 0x20)
  t882 = (v8897 + extract<31:0>(v8929))
  t883 = (0xc0000 - v8906)
  t884 = (v8888 & 0x7ffffff)
  t885 = (extract<31:0>(v9005) & extract<31:0>(v8884))
  t886 = (v9007 | extract<31:0>(v8989))
  t887 = (v8931 & 0x7ffffff)
  t888 = (extract<31:0>(v9037) & extract<31:0>(v8929))
  t889 = (v9039 + v8965)
  t890 = (v9047 + v9015)
  t891 = extract<63:56>(v9194)
  t892 = extract<55:48>(v9194)
  t893 = extract<47:40>(v9194)
  t894 = extract<39:32>(v9194)
  t895 = extract<31:24>(v9194)
  t896 = extract<23:16>(v9194)
  t897 = extract<15:8>(v9194)
  t898 = extract<63:56>(v9457)
  t899 = extract<55:48>(v9457)
  t900 = extract<47:40>(v9457)
  t901 = extract<39:32>(v9457)
  t902 = extract<31:24>(v9457)
  t903 = extract<23:16>(v9457)
  t904 = extract<15:8>(v9457)
  t905 = extract<63:56>(v9470)
  t906 = extract<55:48>(v9470)
  t907 = extract<47:40>(v9470)
  t908 = extract<39:32>(v9470)
  t909 = extract<31:24>(v9470)
  t910 = extract<23:16>(v9470)
  t911 = extract<15:8>(v9470)
  t912 = extract<63:56>(v9483)
  t913 = extract<55:48>(v9483)
  t914 = extract<47:40>(v9483)
  t915 = extract<39:32>(v9483)
  t916 = extract<31:24>(v9483)
  t917 = extract<23:16>(v9483)
  t918 = extract<15:8>(v9483)
  t919 = extract<63:56>(v9588)
  t920 = extract<55:48>(v9588)
  t921 = extract<47:40>(v9588)
  t922 = extract<39:32>(v9588)
  t923 = extract<31:24>(v9588)
  t924 = extract<23:16>(v9588)
  t925 = extract<15:8>(v9588)
  t926 = extract<63:56>(v9662)
  t927 = extract<55:48>(v9662)
  t928 = extract<47:40>(v9662)
  t929 = extract<39:32>(v9662)
  t930 = extract<31:24>(v9662)
  t931 = extract<23:16>(v9662)
  t932 = extract<15:8>(v9662)
  t933 = extract<63:56>(v9854)
  t934 = extract<55:48>(v9854)
  t935 = extract<47:40>(v9854)
  t936 = extract<39:32>(v9854)
  t937 = extract<31:24>(v9854)
  t938 = extract<23:16>(v9854)
  t939 = extract<15:8>(v9854)
  t940 = extract<63:56>(v9949)
  t941 = extract<55:48>(v9949)
  t942 = extract<47:40>(v9949)
  t943 = extract<39:32>(v9949)
  t944 = extract<31:24>(v9949)
  t945 = extract<23:16>(v9949)
  t946 = extract<15:8>(v9949)
  t947 = extract<63:56>(v10079)
  t948 = extract<55:48>(v10079)
  t949 = extract<47:40>(v10079)
  t950 = extract<39:32>(v10079)
  t951 = extract<31:24>(v10079)
  t952 = extract<23:16>(v10079)
  t953 = extract<15:8>(v10079)
  t954 = extract<63:56>(v10114)
  t955 = extract<55:48>(v10114)
  t956 = extract<47:40>(v10114)
  t957 = extract<39:32>(v10114)
  t958 = extract<31:24>(v10114)
  t959 = extract<23:16>(v10114)
  t960 = extract<15:8>(v10114)
  t961 = (extract<31:0>(v10159) | 0xab33c239)
  t962 = extract<31:0>(v3209)
  t963 = extract<63:56>(v10336)
  t964 = extract<55:48>(v10336)
  t965 = extract<47:40>(v10336)
  t966 = extract<39:32>(v10336)
  t967 = extract<31:24>(v10336)
  t968 = extract<23:16>(v10336)
  t969 = extract<15:8>(v10336)
  t970 = extract<63:56>(v10661)
  t971 = extract<55:48>(v10661)
  t972 = extract<47:40>(v10661)
  t973 = extract<39:32>(v10661)
  t974 = extract<31:24>(v10661)
  t975 = extract<23:16>(v10661)
  t976 = extract<15:8>(v10661)
  t977 = extract<63:56>(v10665)
  t978 = extract<55:48>(v10665)
  t979 = extract<47:40>(v10665)
  t980 = extract<39:32>(v10665)
  t981 = extract<31:24>(v10665)
  t982 = extract<23:16>(v10665)
  t983 = extract<15:8>(v10665)
  t984 = extract<63:56>(v10681)
  t985 = extract<55:48>(v10681)
  t986 = extract<47:40>(v10681)
  t987 = extract<39:32>(v10681)
  t988 = extract<31:24>(v10681)
  t989 = extract<23:16>(v10681)
  t990 = extract<15:8>(v10681)
  t991 = extract<63:56>(v10639)
  t992 = extract<55:48>(v10639)
  t993 = extract<47:40>(v10639)
  t994 = extract<39:32>(v10639)
  t995 = extract<31:24>(v10639)
  t996 = extract<23:16>(v10639)
  t997 = extract<15:8>(v10639)
  t998 = extract<63:56>(v10673)
  t999 = extract<55:48>(v10673)
  t1000 = extract<47:40>(v10673)
  t1001 = extract<39:32>(v10673)
  t1002 = extract<31:24>(v10673)
  t1003 = extract<23:16>(v10673)
  t1004 = extract<15:8>(v10673)
  t1005 = -(v10866)
  t1006 = extract<63:56>(v10897)
  t1007 = extract<55:48>(v10897)
  t1008 = extract<47:40>(v10897)
  t1009 = extract<39:32>(v10897)
  t1010 = extract<31:24>(v10897)
  t1011 = extract<23:16>(v10897)
  t1012 = extract<15:8>(v10897)
  t1013 = (v10923 - 0xf)
  t1014 = (v10923 - 0x20)
  t1015 = (v10930 - v10933)
  t1016 = (v10930 - v10994)
  t1017 = (v10923 - 0x800)
  t1018 = (v10923 - 0x80)
  t1019 = (v33791 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fdb52f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180593f23: mov rbp, rsp
    rbp = v2770;

    // 0x180593f2d: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180593f35: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180593f43: mov edx, eax
    rdx = t1;

    // 0x180593f45: and edx, r13d
    rdx = t2;

    // 0x180593f48: lea esi, [rax + r15]
    rsi = t3;

    // 0x180593f4c: and esi, r13d
    rsi = t4;

    // 0x180593f4f: lea ecx, [rax + r15]
    rcx = t5;

    // 0x180593f53: add ecx, 0x30
    rcx = t6;

    // 0x180593f56: and ecx, r13d
    rcx = t7;

    // 0x180593f59: mov rdi, r15
    rdi = v2792;

    // 0x180593f5c: shr rdi, 0x1b
    rdi = t8;

    // 0x180593f60: mov r8, rdi
    r8 = v2842;

    // 0x180593f6a: mov r10, rax
    r10 = v2794;

    // 0x180593f6d: mov r11, rax
    r11 = v2794;

    // 0x180593f70: shr r10, 0x1b
    r10 = t9;

    // 0x180593f74: mov edi, r10d
    rdi = t10;

    // 0x180593f77: and edi, r13d
    rdi = t11;

    // 0x180593f7e: seta al
    rax = t12;

    // 0x180593f81: add r8d, eax
    r8 = t13;

    // 0x180593f84: lea edx, [r8 + r10]
    rdx = t14;

    // 0x180593f88: mov ebx, edx
    rbx = t14;

    // 0x180593f8a: and ebx, r13d
    rbx = t15;

    // 0x180593f8f: adc r10d, r8d
    r10 = t16;

    // 0x180593f92: mov r9d, r10d
    r9 = t16;

    // 0x180593f95: and r9d, r13d
    r9 = t17;

    // 0x180593f98: shl r10, 0x1b
    r10 = t18;

    // 0x180593f9c: or rcx, r10
    rcx = t19;

    // 0x180593f9f: mov r10, r15
    r10 = v2792;

    // 0x180593fa6: shr r10, 0x36
    r10 = t20;

    // 0x180593fb1: mov rsi, r11
    rsi = v2864;

    // 0x180593fbb: shr rsi, 0x36
    rsi = t21;

    // 0x180593fbf: add esi, r10d
    rsi = t22;

    // 0x180593fc7: seta r10b
    r10 = t23;

    // 0x180593fd4: sete dil
    rdi = t24;

    // 0x180593fd8: and edi, eax
    rdi = t25;

    // 0x180593fda: or edi, r10d
    rdi = t26;

    // 0x180593fe0: mov eax, edi
    rax = t26;

    // 0x180593fe2: adc ax, si
    rax = t27;

    // 0x180593fe5: movzx eax, ax
    rax = t28;

    // 0x180593fe8: shl rax, 0x36
    rax = t29;

    // 0x180593ff6: and rcx, r8
    rcx = t30;

    // 0x180593ff9: or rcx, rax
    rcx = t31;

    // 0x180593ffc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180594044: mov r8, rax
    r8 = v3178;

    // 0x180594047: sub r8, rcx
    r8 = t32;

    // 0x18059404e: mov r14, r10
    r14 = v3176;

    // 0x180594051: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x18059405c: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x180594068: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x180594074: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180594080: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x18059408c: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x18059409b: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1805940aa: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x1805940b6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805940c2: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1805940d1: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x18059410d: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18059411c: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180594130: lea ecx, [r11 + r15]
    rcx = t33;

    // 0x180594134: add ecx, 0x20
    rcx = t34;

    // 0x180594137: and ecx, r13d
    rcx = t35;

    // 0x18059413f: setb bl
    rbx = t36;

    // 0x180594142: add edx, ebx
    rdx = t37;

    // 0x180594144: mov r8, rdx
    r8 = v3461;

    // 0x180594147: shl r8, 0x1b
    r8 = t38;

    // 0x18059414b: or rcx, r8
    rcx = t39;

    // 0x180594157: sete r8b
    r8 = t40;

    // 0x18059415b: and r8d, ebx
    r8 = t41;

    // 0x18059415e: add r8d, esi
    r8 = t42;

    // 0x180594161: add r8d, edi
    r8 = t43;

    // 0x180594164: shl r8, 0x36
    r8 = t44;

    // 0x180594172: and rcx, rdx
    rcx = t45;

    // 0x180594175: or rcx, r8
    rcx = t46;

    // 0x180594178: mov rdx, rax
    rdx = v3178;

    // 0x18059417b: sub rdx, rcx
    rdx = t47;

    // 0x180594182: mov r15, r14
    r15 = v3194;

    // 0x18059419a: mov r12, r9
    r12 = v3118;

    // 0x1805941b1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3300;

    // 0x1805941b5: mov rcx, rbx
    rcx = v3626;

    // 0x1805942b8: sub r11, rdx
    r11 = v3867;

    // 0x1805942cc: mov rcx, qword ptr [rdi + rax]
    rcx = v3667;

    // 0x1805942db: mov rcx, qword ptr [r8 + rax]
    rcx = v3667;

    // 0x1805942ea: mov rcx, qword ptr [r9 + rax]
    rcx = v3667;

    // 0x1805942f6: mov rcx, qword ptr [r10 + rax]
    rcx = v3667;

    // 0x180594301: add rdx, rax
    rdx = v3178;

    // 0x180594311: mov r15, rbx
    r15 = v3626;

    // 0x180594334: imul rdi, rax
    rdi = v4002;

    // 0x18059434d: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180594351: lea r11d, [r9 + rbx]
    r11 = t48;

    // 0x180594355: and r11d, edi
    r11 = t49;

    // 0x180594358: lea eax, [r9 + rbx]
    rax = t50;

    // 0x18059435c: add eax, 0x138
    rax = t51;

    // 0x180594361: and eax, edi
    rax = t52;

    // 0x180594363: mov r13, rbx
    r13 = v3626;

    // 0x18059437b: seta dil
    rdi = t53;

    // 0x18059437f: mov rdx, qword ptr [rsi + rdx]
    rdx = v3667;

    // 0x18059438a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2842;

    // 0x180594391: lea r8d, [rdi + rdx]
    r8 = t54;

    // 0x180594395: lea r10d, [r8 + r13]
    r10 = t55;

    // 0x180594399: and r10d, r14d
    r10 = t56;

    // 0x1805943a3: mov esi, r8d
    rsi = t54;

    // 0x1805943a6: adc esi, r13d
    rsi = t57;

    // 0x1805943ad: mov edx, esi
    rdx = t57;

    // 0x1805943af: shl rsi, 0x1b
    rsi = t58;

    // 0x1805943b3: or rax, rsi
    rax = t59;

    // 0x1805943b6: and edx, r14d
    rdx = t60;

    // 0x1805943b9: mov r14, rbx
    r14 = v3626;

    // 0x1805943c0: add r14d, dword ptr [rbp - 0xc8]
    r14 = t61;

    // 0x1805943cc: seta sil
    rsi = t62;

    // 0x1805943f3: sete r9b
    r9 = t63;

    // 0x1805943f7: and r9d, edi
    r9 = t64;

    // 0x1805943fa: or r9d, esi
    r9 = t65;

    // 0x180594404: mov ecx, r9d
    rcx = t65;

    // 0x180594407: mov edi, r9d
    rdi = t65;

    // 0x18059440e: adc cx, r14w
    rcx = t66;

    // 0x180594416: movzx ecx, cx
    rcx = t67;

    // 0x180594419: shl rcx, 0x36
    rcx = t68;

    // 0x180594427: and rax, rdx
    rax = t69;

    // 0x18059442a: or rax, rcx
    rax = t70;

    // 0x18059444b: mov rcx, rbx
    rcx = v3626;

    // 0x18059444e: sub rcx, rax
    rcx = t71;

    // 0x180594451: add rdx, rcx
    rdx = t72;

    // 0x180594461: add rsi, rcx
    rsi = t73;

    // 0x180594469: add rax, rdx
    rax = v4385;

    // 0x18059446c: sub rsi, rdx
    rsi = v4449;

    // 0x180594479: add rcx, rsi
    rcx = t74;

    // 0x180594481: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x180594485: add edx, ebx
    rdx = t75;

    // 0x180594487: add edx, 0x120
    rdx = t76;

    // 0x18059448d: mov r12, rbx
    r12 = v3626;

    // 0x180594495: and edx, ebx
    rdx = t77;

    // 0x18059449a: mov r9, rdx
    r9 = v4516;

    // 0x18059449d: mov edx, r8d
    rdx = t54;

    // 0x1805944a0: adc edx, r13d
    rdx = t78;

    // 0x1805944a3: mov esi, edx
    rsi = t78;

    // 0x1805944a5: shl rdx, 0x1b
    rdx = t79;

    // 0x1805944a9: or r9, rdx
    r9 = t80;

    // 0x1805944ac: and esi, ebx
    rsi = t81;

    // 0x1805944b7: mov edx, edi
    rdx = t65;

    // 0x1805944b9: adc dx, r14w
    rdx = t82;

    // 0x1805944c1: movzx eax, dx
    rax = t83;

    // 0x1805944c4: shl rax, 0x36
    rax = t84;

    // 0x1805944d2: and r9, rcx
    r9 = t85;

    // 0x1805944df: mov rdi, rbx
    rdi = v4588;

    // 0x1805944e2: xor rdi, rdx
    rdi = v4610;

    // 0x1805944e9: mov rcx, rdi
    rcx = v4621;

    // 0x1805944f0: mov rsi, rdi
    rsi = v4621;

    // 0x1805944fa: or r9, rax
    r9 = t86;

    // 0x1805944fd: mov r8, r9
    r8 = v4650;

    // 0x180594518: mov rdi, rbx
    rdi = v4588;

    // 0x18059451b: xor rdi, rdx
    rdi = v4681;

    // 0x180594522: mov rcx, rdi
    rcx = v4692;

    // 0x180594529: mov rax, rdi
    rax = v4692;

    // 0x180594554: mov r9, rbx
    r9 = v4588;

    // 0x180594557: xor r9, rdi
    r9 = v4748;

    // 0x18059455e: mov rcx, r9
    rcx = v4759;

    // 0x180594565: mov rsi, r9
    rsi = v4759;

    // 0x180594583: mov r9, rbx
    r9 = v4588;

    // 0x180594586: xor r9, rdi
    r9 = v4806;

    // 0x18059458d: mov rcx, r9
    rcx = v4817;

    // 0x180594594: mov r14, r9
    r14 = v4817;

    // 0x1805945cc: mov rdi, rdx
    rdi = v4889;

    // 0x1805945cf: mov r13, rdx
    r13 = v4889;

    // 0x1805945d6: sub rdi, r8
    rdi = t87;

    // 0x1805945e0: mov rax, rbx
    rax = v4588;

    // 0x1805945e7: mov rcx, rbx
    rcx = v4588;

    // 0x180594658: mov rsi, rbx
    rsi = v4588;

    // 0x180594671: mov r11, qword ptr [rbp - 0x70]
    r11 = v3605;

    // 0x180594678: mov r9, r13
    r9 = v4893;

    // 0x18059467e: mov r8, r12
    r8 = v4511;

    // 0x18059468e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4137;

    // 0x180594695: mov r12, r10
    r12 = v5190;

    // 0x18059469f: mov rcx, r12
    rcx = v5201;

    // 0x1805946a6: mov rdx, r12
    rdx = v5201;

    // 0x1805946ce: mov r12, r10
    r12 = v5190;

    // 0x1805946d8: mov rcx, r12
    rcx = v5262;

    // 0x1805946df: mov r9, r12
    r9 = v5262;

    // 0x1805946fd: mov rax, r10
    rax = v5190;

    // 0x180594707: mov rcx, rax
    rcx = v5320;

    // 0x18059470e: mov r12, rax
    r12 = v5320;

    // 0x180594749: mov r14, r10
    r14 = v5190;

    // 0x180594753: mov rcx, r14
    rcx = v5403;

    // 0x18059475a: mov r12, r14
    r12 = v5403;

    // 0x180594792: imul rdi, rcx
    rdi = v4906;

    // 0x18059479c: mov r9, r10
    r9 = v5190;

    // 0x18059479f: mov rcx, r10
    rcx = v5190;

    // 0x1805947a6: mov rdx, r10
    rdx = v5190;

    // 0x1805947da: mov rdx, r10
    rdx = v5190;

    // 0x1805947fb: mov rax, r8
    rax = v5178;

    // 0x1805947fe: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4650;

    // 0x180594805: sub rax, rsi
    rax = t88;

    // 0x180594808: add r15, rax
    r15 = t89;

    // 0x18059480b: add r15, r13
    r15 = v5696;

    // 0x18059480e: sub r15, rdi
    r15 = t90;

    // 0x18059481b: add rcx, r15
    rcx = t91;

    // 0x18059482b: add rdx, rax
    rdx = t92;

    // 0x18059482e: sub rdx, rdi
    rdx = t93;

    // 0x180594831: lea rax, [rdi + rsi]
    rax = t94;

    // 0x18059483a: add rax, rcx
    rax = v5755;

    // 0x18059483d: sub rdx, rcx
    rdx = v5747;

    // 0x18059484a: add rcx, rdx
    rcx = t95;

    // 0x180594852: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x180594856: add edx, r8d
    rdx = t96;

    // 0x180594859: add edx, 0x130
    rdx = t97;

    // 0x180594864: and edx, edi
    rdx = t98;

    // 0x180594869: mov r8, rdx
    r8 = v5814;

    // 0x18059486c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4153;

    // 0x180594870: adc esi, dword ptr [rbp - 0x58]
    rsi = t99;

    // 0x180594873: mov edx, esi
    rdx = t99;

    // 0x180594875: shl rsi, 0x1b
    rsi = t100;

    // 0x180594879: or r8, rsi
    r8 = t101;

    // 0x18059487c: and edx, edi
    rdx = t102;

    // 0x180594889: mov eax, dword ptr [rbp - 0x38]
    rax = t65;

    // 0x18059488c: adc ax, word ptr [rbp - 8]
    rax = t103;

    // 0x180594890: movzx eax, ax
    rax = t104;

    // 0x180594893: shl rax, 0x36
    rax = t105;

    // 0x1805948a1: and r8, rcx
    r8 = t106;

    // 0x1805948a4: or r8, rax
    r8 = t107;

    // 0x1805948a7: mov r10, r8
    r10 = v5917;

    // 0x1805948ae: mov rax, rdx
    rax = v5874;

    // 0x1805948be: add rcx, rdx
    rcx = v5946;

    // 0x1805948d5: mov r11, rdx
    r11 = v5993;

    // 0x1805948e2: mov r15, r9
    r15 = v5513;

    // 0x1805948ec: mov rcx, rax
    rcx = v6006;

    // 0x180594900: mov r8, rdi
    r8 = v6035;

    // 0x180594903: mov r14, rcx
    r14 = v6026;

    // 0x180594919: mov rbx, rdx
    rbx = v6075;

    // 0x180594920: mov rsi, rbx
    rsi = v6084;

    // 0x18059492d: sub r11, r10
    r11 = t108;

    // 0x18059493a: mov r9, rsi
    r9 = v6145;

    // 0x180594941: mov r11, r15
    r11 = v6004;

    // 0x18059494f: mov rcx, rdi
    rcx = v6065;

    // 0x180594956: mov r10, r8
    r10 = v6153;

    // 0x18059495d: mov rax, rsi
    rax = v6145;

    // 0x180594971: mov r13, rax
    r13 = v6213;

    // 0x18059499e: mov rsi, r15
    rsi = v6004;

    // 0x1805949a1: mov r12, r15
    r12 = v6004;

    // 0x1805949f5: mov rax, qword ptr [rbp - 0x20]
    rax = v6006;

    // 0x180594a01: mov rcx, rsi
    rcx = v6319;

    // 0x180594a08: mov rax, qword ptr [rbp - 0x38]
    rax = v6026;

    // 0x180594a56: mov rax, r9
    rax = v6513;

    // 0x180594a87: mov rdi, r10
    rdi = v6378;

    // 0x180594a91: mov rcx, rdi
    rcx = v6664;

    // 0x180594a98: mov rax, rdi
    rax = v6664;

    // 0x180594ab6: mov r8, r10
    r8 = v6378;

    // 0x180594ac0: mov rcx, r8
    rcx = v6722;

    // 0x180594ac7: mov rdi, r8
    rdi = v6722;

    // 0x180594af2: mov rsi, r10
    rsi = v6378;

    // 0x180594afc: mov rcx, rsi
    rcx = v6789;

    // 0x180594b03: mov r9, rsi
    r9 = v6789;

    // 0x180594b35: mov rcx, r10
    rcx = v6854;

    // 0x180594b3c: mov r9, r10
    r9 = v6854;

    // 0x180594b77: mov r13, qword ptr [rbp - 0x60]
    r13 = v5667;

    // 0x180594b86: add rax, qword ptr [rbp - 0x18]
    rax = v6126;

    // 0x180594b94: mov r14, qword ptr [rbp - 0x70]
    r14 = v3605;

    // 0x180594b9f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3194;

    // 0x180594ba7: mov rdx, qword ptr [rbp - 8]
    rdx = v5917;

    // 0x180594bab: sub rcx, rdx
    rcx = t109;

    // 0x180594bae: add rdx, rax
    rdx = v7006;

    // 0x180594bb1: sub rcx, rax
    rcx = v7008;

    // 0x180594bbe: add rax, rcx
    rax = t110;

    // 0x180594bd4: mov rdi, rcx
    rdi = v7046;

    // 0x180594bd7: mov r10, rcx
    r10 = v7046;

    // 0x180594bda: xor rdi, rax
    rdi = v7048;

    // 0x180594be1: mov rcx, rdi
    rcx = v7061;

    // 0x180594be8: mov rsi, rdi
    rsi = v7061;

    // 0x180594bfc: mov r9, r10
    r9 = v7052;

    // 0x180594bff: xor r9, r8
    r9 = v7090;

    // 0x180594c06: mov rcx, r9
    rcx = v7101;

    // 0x180594c0d: mov rdx, r9
    rdx = v7101;

    // 0x180594c3f: mov rdi, r10
    rdi = v7052;

    // 0x180594c42: xor rdi, rsi
    rdi = v7169;

    // 0x180594c49: mov rcx, rdi
    rcx = v7180;

    // 0x180594c50: mov r8, rdi
    r8 = v7180;

    // 0x180594c7b: mov r8, r10
    r8 = v7052;

    // 0x180594c82: xor r8, rsi
    r8 = v7236;

    // 0x180594c89: mov rcx, r8
    rcx = v7258;

    // 0x180594c90: mov r9, r8
    r9 = v7258;

    // 0x180594cc4: mov r8, r10
    r8 = v7052;

    // 0x180594cc7: xor r8, rdi
    r8 = v7330;

    // 0x180594cce: mov rcx, r8
    rcx = v7341;

    // 0x180594cd5: mov r9, r8
    r9 = v7341;

    // 0x180594d0e: mov r11, r12
    r11 = v6310;

    // 0x180594d11: mov rdi, r12
    rdi = v6310;

    // 0x180594d1b: mov rcx, rdi
    rcx = v7433;

    // 0x180594d22: mov r8, rdi
    r8 = v7433;

    // 0x180594d36: mov r10, r12
    r10 = v6310;

    // 0x180594d40: mov rcx, r10
    rcx = v7473;

    // 0x180594d47: mov rsi, r10
    rsi = v7473;

    // 0x180594d6d: sub rdx, rbx
    rdx = v7528;

    // 0x180594d73: mov r12, r14
    r12 = v6983;

    // 0x180594d8c: mov rax, rcx
    rax = v7571;

    // 0x180594d8f: or rax, rdi
    rax = v7542;

    // 0x180594dbf: mov r10, r11
    r10 = v7422;

    // 0x180594dc9: mov rcx, r10
    rcx = v7651;

    // 0x180594dd0: mov r8, r10
    r8 = v7651;

    // 0x180594df5: mov rcx, r11
    rcx = v7707;

    // 0x180594dfc: mov r14, r11
    r14 = v7707;

    // 0x180594e44: add rdx, rbx
    rdx = v7524;

    // 0x180594e57: sub rsi, rdx
    rsi = v7834;

    // 0x180594e5e: mov r13, rax
    r13 = v7827;

    // 0x180594e6b: sub rdi, rdx
    rdi = v7850;

    // 0x180594e6e: sub rdi, rsi
    rdi = v7852;

    // 0x180594e7b: mov r15, qword ptr [rbp - 0x78]
    r15 = v3287;

    // 0x180594e7f: mov rax, r15
    rax = v7870;

    // 0x180594e82: xor rax, r9
    rax = t111;

    // 0x180594e85: imul rax, r9
    rax = t112;

    // 0x180594e89: mov rcx, rax
    rcx = v7881;

    // 0x180594e8c: shr rcx, 0x3c
    rcx = t113;

    // 0x180594e90: mov r8, rax
    r8 = v7881;

    // 0x180594e93: shr r8, 0x20
    r8 = t114;

    // 0x180594e97: shr r8, cl
    r8 = t115;

    // 0x180594e9a: xor r8, rax
    r8 = t116;

    // 0x180594ea7: mov r14, r15
    r14 = v7870;

    // 0x180594eaa: xor r14, r10
    r14 = t117;

    // 0x180594ead: imul r14, r10
    r14 = t118;

    // 0x180594eb1: mov rcx, r14
    rcx = v7928;

    // 0x180594eb4: shr rcx, 0x3c
    rcx = t119;

    // 0x180594eb8: mov rax, r14
    rax = v7928;

    // 0x180594ebb: shr rax, 0x20
    rax = t120;

    // 0x180594ebf: shr rax, cl
    rax = t121;

    // 0x180594ec2: imul r8, r9
    r8 = t122;

    // 0x180594ec6: xor rax, r14
    rax = t123;

    // 0x180594ec9: imul rax, r10
    rax = t124;

    // 0x180594ecd: xor r8, rax
    r8 = t125;

    // 0x180594eda: mov r10, r15
    r10 = v7870;

    // 0x180594edd: xor r10, r9
    r10 = t126;

    // 0x180594ee0: imul r10, r9
    r10 = t127;

    // 0x180594ee4: mov rcx, r10
    rcx = v7990;

    // 0x180594ee7: shr rcx, 0x3c
    rcx = t128;

    // 0x180594eeb: mov r14, r10
    r14 = v7990;

    // 0x180594eee: shr r14, 0x20
    r14 = t129;

    // 0x180594ef2: shr r14, cl
    r14 = t130;

    // 0x180594eff: xor rcx, r8
    rcx = t131;

    // 0x180594f02: xor r14, r10
    r14 = t132;

    // 0x180594f05: imul r14, r9
    r14 = t133;

    // 0x180594f09: xor r14, rax
    r14 = t134;

    // 0x180594f16: xor r9, r14
    r9 = t135;

    // 0x180594f19: or r9, rcx
    r9 = t136;

    // 0x180594f26: mov r10, r15
    r10 = v7870;

    // 0x180594f29: xor r10, r8
    r10 = t137;

    // 0x180594f2c: imul r10, r8
    r10 = t138;

    // 0x180594f30: mov rcx, r10
    rcx = v8073;

    // 0x180594f33: shr rcx, 0x3c
    rcx = t139;

    // 0x180594f37: mov r14, r10
    r14 = v8073;

    // 0x180594f3a: shr r14, 0x20
    r14 = t140;

    // 0x180594f3e: shr r14, cl
    r14 = t141;

    // 0x180594f41: xor r14, r10
    r14 = t142;

    // 0x180594f44: imul r14, r8
    r14 = t143;

    // 0x180594f48: xor r14, rax
    r14 = t144;

    // 0x180594f55: xor rcx, r14
    rcx = t145;

    // 0x180594f5b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3615;

    // 0x180594f6d: or rcx, r9
    rcx = t146;

    // 0x180594f70: sete r8b
    r8 = t147;

    // 0x180594f74: mov r9, r8
    r9 = v8160;

    // 0x180594f88: xor r15, r14
    r15 = t148;

    // 0x180594f8b: imul r15, r14
    r15 = t149;

    // 0x180594f8f: mov rcx, r15
    rcx = v8184;

    // 0x180594f92: shr rcx, 0x3c
    rcx = t150;

    // 0x180594f96: mov r8, r15
    r8 = v8184;

    // 0x180594f99: shr r8, 0x20
    r8 = t151;

    // 0x180594f9d: shr r8, cl
    r8 = t152;

    // 0x180594fa0: xor r8, r15
    r8 = t153;

    // 0x180594fa3: imul r8, r14
    r8 = t154;

    // 0x180594fa7: xor r8, rax
    r8 = t155;

    // 0x180594fb1: mov rax, r8
    rax = v8224;

    // 0x180594fb4: sub rax, rdx
    rax = v8242;

    // 0x180594fb7: sub rax, rsi
    rax = v8244;

    // 0x180594fba: sub rax, rdi
    rax = v8252;

    // 0x180594fc7: add rcx, rax
    rcx = t156;

    // 0x180594fca: add rdx, qword ptr [rbp - 0xd8]
    rdx = v3196;

    // 0x180594fd1: add rdx, rsi
    rdx = v8278;

    // 0x180594fd4: add rdx, rdi
    rdx = v8286;

    // 0x180594fe4: mov edx, r9d
    rdx = t157;

    // 0x180594fee: mov r8, rdx
    r8 = v8315;

    // 0x180594ff8: add rax, rcx
    rax = v8304;

    // 0x180594fff: mov r11, qword ptr [rbp - 0x58]
    r11 = v7586;

    // 0x180595003: mov rcx, r11
    rcx = v8358;

    // 0x180595006: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3209;

    // 0x180595037: imul rcx, rbx
    rcx = t158;

    // 0x18059503b: add rcx, rdx
    rcx = v8382;

    // 0x18059503e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3935;

    // 0x180595042: sub rdi, rbx
    rdi = t159;

    // 0x180595045: add rdi, rdx
    rdi = v8396;

    // 0x180595048: add rax, rbx
    rax = v8362;

    // 0x180595056: add rax, rcx
    rax = v8412;

    // 0x180595059: sub rdi, rcx
    rdi = v8404;

    // 0x18059505c: or r10, r8
    r10 = v8326;

    // 0x180595063: add rdi, rax
    rdi = v8435;

    // 0x18059506a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3222;

    // 0x180595071: sub r8, rbx
    r8 = t160;

    // 0x180595074: mov rax, qword ptr [rbp - 0x10]
    rax = v7402;

    // 0x180595084: mov rcx, rsi
    rcx = v8497;

    // 0x180595087: or rcx, rdx
    rcx = v8499;

    // 0x18059508d: add rcx, rsi
    rcx = v8510;

    // 0x180595097: add rsi, rdx
    rsi = v8499;

    // 0x1805950ba: lea rsi, [rax + rbx]
    rsi = v8362;

    // 0x1805950be: sub rcx, rsi
    rcx = t161;

    // 0x1805950c1: add rcx, rdi
    rcx = v8593;

    // 0x1805950cd: mov rdi, r14
    rdi = v8613;

    // 0x1805950d0: or rdi, rdx
    rdi = v8499;

    // 0x1805950d3: add rdx, r14
    rdx = v8499;

    // 0x1805950d9: add rdi, r14
    rdi = v8632;

    // 0x1805950fb: sub rdi, rsi
    rdi = t161;

    // 0x1805950fe: add rdi, r15
    rdi = v8703;

    // 0x180595101: add rsi, rcx
    rsi = v8591;

    // 0x180595104: sub rdi, rcx
    rdi = v8711;

    // 0x180595107: add rcx, rax
    rcx = v8493;

    // 0x18059510a: mov rax, r8
    rax = v8483;

    // 0x18059510d: sub rax, rcx
    rax = v8743;

    // 0x180595115: add rsi, rdi
    rsi = v8719;

    // 0x180595118: sub rax, rdi
    rax = v8745;

    // 0x18059511b: or r13, r10
    r13 = v8451;

    // 0x180595122: add rax, rsi
    rax = v8757;

    // 0x18059512c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3339;

    // 0x18059513c: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x180595140: lea r15d, [rax + rsi]
    r15 = t162;

    // 0x180595144: and r15d, edx
    r15 = t163;

    // 0x180595147: lea ecx, [rax + rsi]
    rcx = t164;

    // 0x18059514a: add ecx, 0x20
    rcx = t165;

    // 0x18059514d: and ecx, edx
    rcx = t166;

    // 0x18059514f: mov rax, rsi
    rax = v8803;

    // 0x180595152: mov rbx, rsi
    rbx = v8803;

    // 0x180595164: seta sil
    rsi = t167;

    // 0x180595168: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2842;

    // 0x18059516f: add r8d, esi
    r8 = t168;

    // 0x180595172: add eax, r8d
    rax = t169;

    // 0x180595175: and edx, eax
    rdx = t170;

    // 0x18059517c: setb dil
    rdi = t171;

    // 0x180595180: add eax, edi
    rax = t172;

    // 0x180595182: mov r15, rax
    r15 = v8932;

    // 0x180595185: shl r15, 0x1b
    r15 = t173;

    // 0x180595189: or rcx, r15
    rcx = t174;

    // 0x18059518c: mov r15, rbx
    r15 = v8851;

    // 0x180595193: add r15d, dword ptr [rbp - 0xc8]
    r15 = t175;

    // 0x1805951a0: seta r12b
    r12 = t176;

    // 0x1805951ae: sete r14b
    r14 = t177;

    // 0x1805951b2: and r14d, esi
    r14 = t178;

    // 0x1805951b5: or r14d, r12d
    r14 = t179;

    // 0x1805951bf: sete sil
    rsi = t180;

    // 0x1805951c3: and esi, edi
    rsi = t181;

    // 0x1805951c5: add esi, r15d
    rsi = t182;

    // 0x1805951c8: add esi, r14d
    rsi = t183;

    // 0x1805951d5: and rcx, rax
    rcx = t184;

    // 0x1805951d8: shl rsi, 0x36
    rsi = t185;

    // 0x1805951dc: or rcx, rsi
    rcx = t186;

    // 0x1805951e9: mov r8, qword ptr [rbp - 0x70]
    r8 = v3605;

    // 0x1805951fd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3248;

    // 0x180595204: sub rdx, rcx
    rdx = t187;

    // 0x180595207: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7402;

    // 0x18059520b: mov rsi, rbx
    rsi = v9119;

    // 0x180595212: mov rax, r14
    rax = v9101;

    // 0x180595215: xor rax, qword ptr [rbp - 0x78]
    rax = t188;

    // 0x180595219: mov rdi, rax
    rdi = v9129;

    // 0x18059521c: sub rdi, rcx
    rdi = t189;

    // 0x18059521f: add rcx, rsi
    rcx = v9081;

    // 0x180595222: sub rdi, rsi
    rdi = v9138;

    // 0x180595225: sub rdx, rsi
    rdx = v9111;

    // 0x18059522c: add rcx, rdi
    rcx = v9146;

    // 0x18059522f: sub rdx, rdi
    rdx = v9162;

    // 0x180595236: add rdx, rcx
    rdx = v9174;

    // 0x180595240: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6515;

    // 0x180595247: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6465;

    // 0x180595256: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3261;

    // 0x18059525d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7052;

    // 0x180595261: sub rdi, rdx
    rdi = v9234;

    // 0x180595264: mov rcx, rbx
    rcx = v9119;

    // 0x180595272: mov r11, qword ptr [rbp - 0x100]
    r11 = v6583;

    // 0x180595284: mov rbx, r11
    rbx = v9277;

    // 0x180595287: mov r11, qword ptr [rbp - 0x118]
    r11 = v6609;

    // 0x180595299: mov rsi, rdi
    rsi = v9238;

    // 0x18059529c: sub rsi, rcx
    rsi = v9303;

    // 0x18059529f: add rcx, rdx
    rcx = v9236;

    // 0x1805952a2: sub rbx, rcx
    rbx = v9284;

    // 0x1805952a5: mov r15, qword ptr [rbp - 0x18]
    r15 = v7542;

    // 0x1805952ad: sub r11, rcx
    r11 = v9295;

    // 0x1805952b0: add rcx, rbx
    rcx = v9331;

    // 0x1805952b3: sub r11, rbx
    r11 = v9335;

    // 0x1805952b6: sub rsi, rbx
    rsi = v9305;

    // 0x1805952be: add rcx, r11
    rcx = v9367;

    // 0x1805952c1: sub rsi, r11
    rsi = v9359;

    // 0x1805952c8: add rsi, rcx
    rsi = v9371;

    // 0x1805952cb: mov rbx, rsi
    rbx = v9391;

    // 0x1805952ce: mov r11, qword ptr [rbp - 0x160]
    r11 = v3274;

    // 0x1805952d5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4588;

    // 0x1805952dc: sub r11, rdx
    r11 = v9401;

    // 0x1805952ec: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7776;

    // 0x1805952fa: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x180595301: mov r8, qword ptr [rbp - 0x30]
    r8 = v8339;

    // 0x180595309: mov r8, qword ptr [rbp - 0x80]
    r8 = v8462;

    // 0x180595312: mov r8, qword ptr [rbp - 0x88]
    r8 = v8784;

    // 0x18059531e: mov r8, qword ptr [rbp - 0x90]
    r8 = v9194;

    // 0x180595340: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5667;

    // 0x180595362: or rsi, r10
    rsi = v9570;

    // 0x180595365: imul rsi, r11
    rsi = v9405;

    // 0x180595369: add rsi, rdx
    rsi = v9584;

    // 0x180595374: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3287;

    // 0x180595378: sub rsi, rax
    rsi = t190;

    // 0x18059537b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7848;

    // 0x180595385: imul rcx, rsi
    rcx = v9609;

    // 0x180595389: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5874;

    // 0x18059538d: mov rsi, rbx
    rsi = v9630;

    // 0x180595390: sub rsi, rax
    rsi = t191;

    // 0x180595393: add rax, rcx
    rax = t192;

    // 0x180595396: sub rsi, rcx
    rsi = t193;

    // 0x18059539d: add rsi, rax
    rsi = v9642;

    // 0x1805953a8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4650;

    // 0x1805953af: sub rdx, rbx
    rdx = v9681;

    // 0x1805953b2: imul rdx, qword ptr [rbp - 0x138]
    rdx = v9683;

    // 0x1805953ba: add rdx, rbx
    rdx = v9691;

    // 0x1805953bd: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3313;

    // 0x1805953c4: sub rdi, rdx
    rdi = t194;

    // 0x1805953c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7402;

    // 0x1805953cf: mov r8, qword ptr [rbp - 0x70]
    r8 = v3605;

    // 0x1805953dc: mov r11, qword ptr [rbp - 0x28]
    r11 = v7052;

    // 0x1805953e0: mov rax, r11
    rax = v9738;

    // 0x1805953e6: sub rax, rdx
    rax = t195;

    // 0x1805953ec: sub rax, rsi
    rax = v9749;

    // 0x1805953f3: mov rcx, rbx
    rcx = v9757;

    // 0x1805953f6: sub rcx, rdx
    rcx = t195;

    // 0x1805953f9: sub rcx, rsi
    rcx = v9778;

    // 0x1805953fc: sub rcx, rax
    rcx = v9786;

    // 0x180595404: mov rbx, rcx
    rbx = v9802;

    // 0x180595407: add rax, rsi
    rax = v9715;

    // 0x18059540a: mov rcx, rdi
    rcx = v9705;

    // 0x18059540d: sub rcx, rax
    rcx = v9816;

    // 0x180595410: sub rcx, rbx
    rcx = v9818;

    // 0x180595417: add rax, rdx
    rax = v9695;

    // 0x18059541a: add rax, rbx
    rax = v9838;

    // 0x18059541d: add rax, rcx
    rax = v9846;

    // 0x180595432: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4264;

    // 0x18059543d: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3326;

    // 0x180595444: sub rcx, rdx
    rcx = t196;

    // 0x180595447: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7586;

    // 0x18059544f: add rcx, rdx
    rcx = v9881;

    // 0x180595452: sub rax, rcx
    rax = t197;

    // 0x180595455: mov rbx, r9
    rbx = v9617;

    // 0x18059545c: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3901;

    // 0x180595463: sub rdx, rcx
    rdx = t198;

    // 0x180595466: sub rdx, rax
    rdx = v9921;

    // 0x180595469: add rax, rcx
    rax = v9897;

    // 0x180595470: add rax, rdx
    rax = v9937;

    // 0x18059547b: mov rax, qword ptr [rbp - 0xa0]
    rax = v4137;

    // 0x180595482: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3339;

    // 0x180595490: add rax, rcx
    rax = v9970;

    // 0x1805954a5: mov rdi, r8
    rdi = v9719;

    // 0x1805954ab: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x1805954af: sub rax, r9
    rax = t199;

    // 0x1805954bc: add rcx, rax
    rcx = t200;

    // 0x1805954bf: mov rax, rsi
    rax = v9891;

    // 0x1805954c2: mov r8, rsi
    r8 = v9891;

    // 0x1805954c5: or rax, rbx
    rax = v9913;

    // 0x1805954cc: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3952;

    // 0x1805954d3: sub rdx, r9
    rdx = t201;

    // 0x1805954d6: sub rdx, rax
    rdx = v10051;

    // 0x1805954dd: add rdx, rax
    rdx = v10045;

    // 0x1805954e0: add rdx, r9
    rdx = v10014;

    // 0x1805954eb: mov rax, qword ptr [rbp - 0x188]
    rax = v2864;

    // 0x1805954f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4588;

    // 0x1805954f9: sub rcx, rax
    rcx = t202;

    // 0x180595500: add rcx, rax
    rcx = v10098;

    // 0x180595515: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3352;

    // 0x18059551c: sub rax, rsi
    rax = v10135;

    // 0x180595524: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3365;

    // 0x18059552b: sbb rcx, rdx
    rcx = v10147;

    // 0x18059552e: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8160;

    // 0x180595535: or r9d, edi
    r9 = t203;

    // 0x180595544: add rax, rsi
    rax = v10137;

    // 0x18059555a: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3378;

    // 0x180595561: sub r14, rdx
    r14 = v9101;

    // 0x180595576: mov ecx, dword ptr [rbp - 0xb8]
    rcx = t204;

    // 0x18059557c: sub rcx, rdx
    rcx = v10243;

    // 0x18059557f: add rdx, r14
    rdx = v10232;

    // 0x180595582: sub rax, r14
    rax = v10238;

    // 0x180595585: sub rcx, r14
    rcx = v10245;

    // 0x18059558c: add rdx, rax
    rdx = v10277;

    // 0x18059558f: sub rcx, rax
    rcx = v10269;

    // 0x180595596: add rcx, rdx
    rcx = v10281;

    // 0x1805955a1: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3391;

    // 0x1805955a8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3918;

    // 0x1805955af: sub rcx, rax
    rcx = t205;

    // 0x1805955b6: add rcx, rax
    rcx = v10320;

    // 0x1805955c1: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3196;

    // 0x1805955e9: add rcx, rax
    rcx = v10381;

    // 0x180595620: add rax, qword ptr [rbp - 0x110]
    rax = t206;

    // 0x18059562f: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3235;

    // 0x180595646: add rcx, rax
    rcx = v10464;

    // 0x18059565b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7402;

    // 0x18059567b: add rdx, rcx
    rdx = v10505;

    // 0x180595682: sub rcx, rdx
    rcx = v10501;

    // 0x18059568f: add rsi, rcx
    rsi = v10527;

    // 0x180595696: sub rcx, rsi
    rcx = v10519;

    // 0x1805956a3: add rdi, rcx
    rdi = v10549;

    // 0x1805956aa: add rax, r9
    rax = v10452;

    // 0x1805956ad: add rax, rdx
    rax = v10563;

    // 0x1805956b0: add rax, rsi
    rax = v10571;

    // 0x1805956b3: add rax, rdi
    rax = v10579;

    // 0x1805956ce: pop rbp
    rbp = v2057;

    // 0x1803e5fdd: mov rsp, r12
    rsp = v9442;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9457;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9470;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9483;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9399;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9588;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9662;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9854;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9949;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9984;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10079;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10114;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10301;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10336;

    // 0x18000b569: mov rsi, r9
    rsi = v10667;

    // 0x18000b56c: mov rbx, rdx
    rbx = v10655;

    // 0x18000b56f: mov rdi, rcx
    rdi = v10653;

    // 0x18000b590: mov r10, r8
    r10 = v10645;

    // 0x18000b593: imul r10, r9
    r10 = t207;

    // 0x18000b597: mov r15, r10
    r15 = v10811;

    // 0x18000b59a: shr r15, 0x20
    r15 = t208;

    // 0x18000b59e: mov rcx, r10
    rcx = v10811;

    // 0x18000b5a1: shr rcx, 0x3c
    rcx = t209;

    // 0x18000b5a5: shr r15, cl
    r15 = t210;

    // 0x18000b5a8: xor r15, r10
    r15 = t211;

    // 0x18000b5ab: imul r15, r9
    r15 = t212;

    // 0x18000b5af: xor r15, r8
    r15 = t213;

    // 0x18000b5bc: imul rcx, r15
    rcx = t214;

    // 0x18000b5ca: xor r9, rcx
    r9 = t215;

    // 0x18000b5d6: imul rax, r15
    rax = t216;

    // 0x18000b5da: xor rax, rdx
    rax = t217;

    // 0x18000b5eb: imul rax, r15
    rax = t218;

    // 0x18000b5f9: xor r8, rax
    r8 = t219;

    // 0x18000b5fc: mov rcx, rdi
    rcx = v10801;

    // 0x18000b6e5: mov rdx, rsi
    rdx = v10797;

    // 0x18000b6ec: pop rbx
    rbx = v10673;

    // 0x18000b6ed: pop rdi
    rdi = v10639;

    // 0x18000b6ee: pop rsi
    rsi = v10681;

    // 0x18000b6ef: pop r12
    r12 = v10675;

    // 0x18000b6f1: pop r14
    r14 = v10665;

    // 0x18000b6f3: pop r15
    r15 = v10661;
    rsp = 0x7fff001feff8;

    // 0x180291f30: mov rax, rcx
    rax = v10930;

    // 0x180291f33: lea r10, [rip - 0x291f3a]
    r10 = 0x180000000;

    // 0x18029206d: lea r9, [rdx + r8]
    r9 = t220;

    // 0x180292074: cmovbe r9, rcx
    r9 = t221;

    // 0x180292386: movdqu xmm0, xmmword ptr [rdx]
    zmm0 = 0x0;

    // 0x18029238a: movdqu xmm5, xmmword ptr [rdx + r8 - 0x10]
    zmm5 = 0x0;

    // 0x18029239e: mov r9, rcx
    r9 = v10930;

    // 0x1802923a1: and r9, 0xf
    r9 = t222;

    // 0x1802923a5: sub r9, 0x10
    r9 = t223;

    // 0x1802923a9: sub rcx, r9
    rcx = t224;

    // 0x1802923ac: sub rdx, r9
    rdx = t225;

    // 0x1802923af: add r8, r9
    r8 = t226;

    // 0x18029240e: add rcx, 0x80
    rcx = t227;

    // 0x180292415: add rdx, 0x80
    rdx = t228;

    // 0x18029241c: sub r8, 0x80
    r8 = t229;

    // 0x18029240e: add rcx, 0x80
    rcx = t230;

    // 0x180292415: add rdx, 0x80
    rdx = t231;

    // 0x18029241c: sub r8, 0x80
    r8 = t232;

    // 0x18029240e: add rcx, 0x80
    rcx = t233;

    // 0x180292415: add rdx, 0x80
    rdx = t234;

    // 0x18029241c: sub r8, 0x80
    r8 = t235;

    // 0x18029240e: add rcx, 0x80
    rcx = t236;

    // 0x180292415: add rdx, 0x80
    rdx = t237;

    // 0x18029241c: sub r8, 0x80
    r8 = t238;

    // 0x18029240e: add rcx, 0x80
    rcx = t239;

    // 0x180292415: add rdx, 0x80
    rdx = t240;

    // 0x18029241c: sub r8, 0x80
    r8 = t241;

    // 0x18029240e: add rcx, 0x80
    rcx = t242;

    // 0x180292415: add rdx, 0x80
    rdx = t243;

    // 0x18029241c: sub r8, 0x80
    r8 = t244;

    // 0x18029240e: add rcx, 0x80
    rcx = t245;

    // 0x180292415: add rdx, 0x80
    rdx = t246;

    // 0x18029241c: sub r8, 0x80
    r8 = t247;

    // 0x18029240e: add rcx, 0x80
    rcx = t248;

    // 0x180292415: add rdx, 0x80
    rdx = t249;

    // 0x18029241c: sub r8, 0x80
    r8 = t250;

    // 0x18029240e: add rcx, 0x80
    rcx = t251;

    // 0x180292415: add rdx, 0x80
    rdx = t252;

    // 0x18029241c: sub r8, 0x80
    r8 = t253;

    // 0x18029240e: add rcx, 0x80
    rcx = t254;

    // 0x180292415: add rdx, 0x80
    rdx = t255;

    // 0x18029241c: sub r8, 0x80
    r8 = t256;

    // 0x18029240e: add rcx, 0x80
    rcx = t257;

    // 0x180292415: add rdx, 0x80
    rdx = t258;

    // 0x18029241c: sub r8, 0x80
    r8 = t259;

    // 0x18029240e: add rcx, 0x80
    rcx = t260;

    // 0x180292415: add rdx, 0x80
    rdx = t261;

    // 0x18029241c: sub r8, 0x80
    r8 = t262;

    // 0x18029240e: add rcx, 0x80
    rcx = t263;

    // 0x180292415: add rdx, 0x80
    rdx = t264;

    // 0x18029241c: sub r8, 0x80
    r8 = t265;

    // 0x18029240e: add rcx, 0x80
    rcx = t266;

    // 0x180292415: add rdx, 0x80
    rdx = t267;

    // 0x18029241c: sub r8, 0x80
    r8 = t268;

    // 0x18029240e: add rcx, 0x80
    rcx = t269;

    // 0x180292415: add rdx, 0x80
    rdx = t270;

    // 0x18029241c: sub r8, 0x80
    r8 = t271;

    // 0x18029240e: add rcx, 0x80
    rcx = t272;

    // 0x180292415: add rdx, 0x80
    rdx = t273;

    // 0x18029241c: sub r8, 0x80
    r8 = t274;

    // 0x18029240e: add rcx, 0x80
    rcx = t275;

    // 0x180292415: add rdx, 0x80
    rdx = t276;

    // 0x18029241c: sub r8, 0x80
    r8 = t277;

    // 0x18029240e: add rcx, 0x80
    rcx = t278;

    // 0x180292415: add rdx, 0x80
    rdx = t279;

    // 0x18029241c: sub r8, 0x80
    r8 = t280;

    // 0x18029240e: add rcx, 0x80
    rcx = t281;

    // 0x180292415: add rdx, 0x80
    rdx = t282;

    // 0x18029241c: sub r8, 0x80
    r8 = t283;

    // 0x18029240e: add rcx, 0x80
    rcx = t284;

    // 0x180292415: add rdx, 0x80
    rdx = t285;

    // 0x18029241c: sub r8, 0x80
    r8 = t286;

    // 0x18029240e: add rcx, 0x80
    rcx = t287;

    // 0x180292415: add rdx, 0x80
    rdx = t288;

    // 0x18029241c: sub r8, 0x80
    r8 = t289;

    // 0x18029240e: add rcx, 0x80
    rcx = t290;

    // 0x180292415: add rdx, 0x80
    rdx = t291;

    // 0x18029241c: sub r8, 0x80
    r8 = t292;

    // 0x18029240e: add rcx, 0x80
    rcx = t293;

    // 0x180292415: add rdx, 0x80
    rdx = t294;

    // 0x18029241c: sub r8, 0x80
    r8 = t295;

    // 0x18029240e: add rcx, 0x80
    rcx = t296;

    // 0x180292415: add rdx, 0x80
    rdx = t297;

    // 0x18029241c: sub r8, 0x80
    r8 = t298;

    // 0x18029240e: add rcx, 0x80
    rcx = t299;

    // 0x180292415: add rdx, 0x80
    rdx = t300;

    // 0x18029241c: sub r8, 0x80
    r8 = t301;

    // 0x18029240e: add rcx, 0x80
    rcx = t302;

    // 0x180292415: add rdx, 0x80
    rdx = t303;

    // 0x18029241c: sub r8, 0x80
    r8 = t304;

    // 0x18029240e: add rcx, 0x80
    rcx = t305;

    // 0x180292415: add rdx, 0x80
    rdx = t306;

    // 0x18029241c: sub r8, 0x80
    r8 = t307;

    // 0x18029240e: add rcx, 0x80
    rcx = t308;

    // 0x180292415: add rdx, 0x80
    rdx = t309;

    // 0x18029241c: sub r8, 0x80
    r8 = t310;

    // 0x18029240e: add rcx, 0x80
    rcx = t311;

    // 0x180292415: add rdx, 0x80
    rdx = t312;

    // 0x18029241c: sub r8, 0x80
    r8 = t313;

    // 0x18029240e: add rcx, 0x80
    rcx = t314;

    // 0x180292415: add rdx, 0x80
    rdx = t315;

    // 0x18029241c: sub r8, 0x80
    r8 = t316;

    // 0x18029240e: add rcx, 0x80
    rcx = t317;

    // 0x180292415: add rdx, 0x80
    rdx = t318;

    // 0x18029241c: sub r8, 0x80
    r8 = t319;

    // 0x18029240e: add rcx, 0x80
    rcx = t320;

    // 0x180292415: add rdx, 0x80
    rdx = t321;

    // 0x18029241c: sub r8, 0x80
    r8 = t322;

    // 0x18029240e: add rcx, 0x80
    rcx = t323;

    // 0x180292415: add rdx, 0x80
    rdx = t324;

    // 0x18029241c: sub r8, 0x80
    r8 = t325;

    // 0x18029240e: add rcx, 0x80
    rcx = t326;

    // 0x180292415: add rdx, 0x80
    rdx = t327;

    // 0x18029241c: sub r8, 0x80
    r8 = t328;

    // 0x18029240e: add rcx, 0x80
    rcx = t329;

    // 0x180292415: add rdx, 0x80
    rdx = t330;

    // 0x18029241c: sub r8, 0x80
    r8 = t331;

    // 0x18029240e: add rcx, 0x80
    rcx = t332;

    // 0x180292415: add rdx, 0x80
    rdx = t333;

    // 0x18029241c: sub r8, 0x80
    r8 = t334;

    // 0x18029240e: add rcx, 0x80
    rcx = t335;

    // 0x180292415: add rdx, 0x80
    rdx = t336;

    // 0x18029241c: sub r8, 0x80
    r8 = t337;

    // 0x18029240e: add rcx, 0x80
    rcx = t338;

    // 0x180292415: add rdx, 0x80
    rdx = t339;

    // 0x18029241c: sub r8, 0x80
    r8 = t340;

    // 0x18029240e: add rcx, 0x80
    rcx = t341;

    // 0x180292415: add rdx, 0x80
    rdx = t342;

    // 0x18029241c: sub r8, 0x80
    r8 = t343;

    // 0x18029240e: add rcx, 0x80
    rcx = t344;

    // 0x180292415: add rdx, 0x80
    rdx = t345;

    // 0x18029241c: sub r8, 0x80
    r8 = t346;

    // 0x18029240e: add rcx, 0x80
    rcx = t347;

    // 0x180292415: add rdx, 0x80
    rdx = t348;

    // 0x18029241c: sub r8, 0x80
    r8 = t349;

    // 0x18029240e: add rcx, 0x80
    rcx = t350;

    // 0x180292415: add rdx, 0x80
    rdx = t351;

    // 0x18029241c: sub r8, 0x80
    r8 = t352;

    // 0x18029240e: add rcx, 0x80
    rcx = t353;

    // 0x180292415: add rdx, 0x80
    rdx = t354;

    // 0x18029241c: sub r8, 0x80
    r8 = t355;

    // 0x18029240e: add rcx, 0x80
    rcx = t356;

    // 0x180292415: add rdx, 0x80
    rdx = t357;

    // 0x18029241c: sub r8, 0x80
    r8 = t358;

    // 0x18029240e: add rcx, 0x80
    rcx = t359;

    // 0x180292415: add rdx, 0x80
    rdx = t360;

    // 0x18029241c: sub r8, 0x80
    r8 = t361;

    // 0x18029240e: add rcx, 0x80
    rcx = t362;

    // 0x180292415: add rdx, 0x80
    rdx = t363;

    // 0x18029241c: sub r8, 0x80
    r8 = t364;

    // 0x18029240e: add rcx, 0x80
    rcx = t365;

    // 0x180292415: add rdx, 0x80
    rdx = t366;

    // 0x18029241c: sub r8, 0x80
    r8 = t367;

    // 0x18029240e: add rcx, 0x80
    rcx = t368;

    // 0x180292415: add rdx, 0x80
    rdx = t369;

    // 0x18029241c: sub r8, 0x80
    r8 = t370;

    // 0x18029240e: add rcx, 0x80
    rcx = t371;

    // 0x180292415: add rdx, 0x80
    rdx = t372;

    // 0x18029241c: sub r8, 0x80
    r8 = t373;

    // 0x18029240e: add rcx, 0x80
    rcx = t374;

    // 0x180292415: add rdx, 0x80
    rdx = t375;

    // 0x18029241c: sub r8, 0x80
    r8 = t376;

    // 0x18029240e: add rcx, 0x80
    rcx = t377;

    // 0x180292415: add rdx, 0x80
    rdx = t378;

    // 0x18029241c: sub r8, 0x80
    r8 = t379;

    // 0x18029240e: add rcx, 0x80
    rcx = t380;

    // 0x180292415: add rdx, 0x80
    rdx = t381;

    // 0x18029241c: sub r8, 0x80
    r8 = t382;

    // 0x18029240e: add rcx, 0x80
    rcx = t383;

    // 0x180292415: add rdx, 0x80
    rdx = t384;

    // 0x18029241c: sub r8, 0x80
    r8 = t385;

    // 0x18029240e: add rcx, 0x80
    rcx = t386;

    // 0x180292415: add rdx, 0x80
    rdx = t387;

    // 0x18029241c: sub r8, 0x80
    r8 = t388;

    // 0x18029240e: add rcx, 0x80
    rcx = t389;

    // 0x180292415: add rdx, 0x80
    rdx = t390;

    // 0x18029241c: sub r8, 0x80
    r8 = t391;

    // 0x18029240e: add rcx, 0x80
    rcx = t392;

    // 0x180292415: add rdx, 0x80
    rdx = t393;

    // 0x18029241c: sub r8, 0x80
    r8 = t394;

    // 0x18029240e: add rcx, 0x80
    rcx = t395;

    // 0x180292415: add rdx, 0x80
    rdx = t396;

    // 0x18029241c: sub r8, 0x80
    r8 = t397;

    // 0x18029240e: add rcx, 0x80
    rcx = t398;

    // 0x180292415: add rdx, 0x80
    rdx = t399;

    // 0x18029241c: sub r8, 0x80
    r8 = t400;

    // 0x18029240e: add rcx, 0x80
    rcx = t401;

    // 0x180292415: add rdx, 0x80
    rdx = t402;

    // 0x18029241c: sub r8, 0x80
    r8 = t403;

    // 0x18029240e: add rcx, 0x80
    rcx = t404;

    // 0x180292415: add rdx, 0x80
    rdx = t405;

    // 0x18029241c: sub r8, 0x80
    r8 = t406;

    // 0x18029240e: add rcx, 0x80
    rcx = t407;

    // 0x180292415: add rdx, 0x80
    rdx = t408;

    // 0x18029241c: sub r8, 0x80
    r8 = t409;

    // 0x18029240e: add rcx, 0x80
    rcx = t410;

    // 0x180292415: add rdx, 0x80
    rdx = t411;

    // 0x18029241c: sub r8, 0x80
    r8 = t412;

    // 0x18029240e: add rcx, 0x80
    rcx = t413;

    // 0x180292415: add rdx, 0x80
    rdx = t414;

    // 0x18029241c: sub r8, 0x80
    r8 = t415;

    // 0x18029240e: add rcx, 0x80
    rcx = t416;

    // 0x180292415: add rdx, 0x80
    rdx = t417;

    // 0x18029241c: sub r8, 0x80
    r8 = t418;

    // 0x18029240e: add rcx, 0x80
    rcx = t419;

    // 0x180292415: add rdx, 0x80
    rdx = t420;

    // 0x18029241c: sub r8, 0x80
    r8 = t421;

    // 0x18029240e: add rcx, 0x80
    rcx = t422;

    // 0x180292415: add rdx, 0x80
    rdx = t423;

    // 0x18029241c: sub r8, 0x80
    r8 = t424;

    // 0x18029240e: add rcx, 0x80
    rcx = t425;

    // 0x180292415: add rdx, 0x80
    rdx = t426;

    // 0x18029241c: sub r8, 0x80
    r8 = t427;

    // 0x18029240e: add rcx, 0x80
    rcx = t428;

    // 0x180292415: add rdx, 0x80
    rdx = t429;

    // 0x18029241c: sub r8, 0x80
    r8 = t430;

    // 0x18029240e: add rcx, 0x80
    rcx = t431;

    // 0x180292415: add rdx, 0x80
    rdx = t432;

    // 0x18029241c: sub r8, 0x80
    r8 = t433;

    // 0x18029240e: add rcx, 0x80
    rcx = t434;

    // 0x180292415: add rdx, 0x80
    rdx = t435;

    // 0x18029241c: sub r8, 0x80
    r8 = t436;

    // 0x18029240e: add rcx, 0x80
    rcx = t437;

    // 0x180292415: add rdx, 0x80
    rdx = t438;

    // 0x18029241c: sub r8, 0x80
    r8 = t439;

    // 0x18029240e: add rcx, 0x80
    rcx = t440;

    // 0x180292415: add rdx, 0x80
    rdx = t441;

    // 0x18029241c: sub r8, 0x80
    r8 = t442;

    // 0x18029240e: add rcx, 0x80
    rcx = t443;

    // 0x180292415: add rdx, 0x80
    rdx = t444;

    // 0x18029241c: sub r8, 0x80
    r8 = t445;

    // 0x18029240e: add rcx, 0x80
    rcx = t446;

    // 0x180292415: add rdx, 0x80
    rdx = t447;

    // 0x18029241c: sub r8, 0x80
    r8 = t448;

    // 0x18029240e: add rcx, 0x80
    rcx = t449;

    // 0x180292415: add rdx, 0x80
    rdx = t450;

    // 0x18029241c: sub r8, 0x80
    r8 = t451;

    // 0x18029240e: add rcx, 0x80
    rcx = t452;

    // 0x180292415: add rdx, 0x80
    rdx = t453;

    // 0x18029241c: sub r8, 0x80
    r8 = t454;

    // 0x18029240e: add rcx, 0x80
    rcx = t455;

    // 0x180292415: add rdx, 0x80
    rdx = t456;

    // 0x18029241c: sub r8, 0x80
    r8 = t457;

    // 0x18029240e: add rcx, 0x80
    rcx = t458;

    // 0x180292415: add rdx, 0x80
    rdx = t459;

    // 0x18029241c: sub r8, 0x80
    r8 = t460;

    // 0x18029240e: add rcx, 0x80
    rcx = t461;

    // 0x180292415: add rdx, 0x80
    rdx = t462;

    // 0x18029241c: sub r8, 0x80
    r8 = t463;

    // 0x18029240e: add rcx, 0x80
    rcx = t464;

    // 0x180292415: add rdx, 0x80
    rdx = t465;

    // 0x18029241c: sub r8, 0x80
    r8 = t466;

    // 0x18029240e: add rcx, 0x80
    rcx = t467;

    // 0x180292415: add rdx, 0x80
    rdx = t468;

    // 0x18029241c: sub r8, 0x80
    r8 = t469;

    // 0x18029240e: add rcx, 0x80
    rcx = t470;

    // 0x180292415: add rdx, 0x80
    rdx = t471;

    // 0x18029241c: sub r8, 0x80
    r8 = t472;

    // 0x18029240e: add rcx, 0x80
    rcx = t473;

    // 0x180292415: add rdx, 0x80
    rdx = t474;

    // 0x18029241c: sub r8, 0x80
    r8 = t475;

    // 0x18029240e: add rcx, 0x80
    rcx = t476;

    // 0x180292415: add rdx, 0x80
    rdx = t477;

    // 0x18029241c: sub r8, 0x80
    r8 = t478;

    // 0x18029240e: add rcx, 0x80
    rcx = t479;

    // 0x180292415: add rdx, 0x80
    rdx = t480;

    // 0x18029241c: sub r8, 0x80
    r8 = t481;

    // 0x18029240e: add rcx, 0x80
    rcx = t482;

    // 0x180292415: add rdx, 0x80
    rdx = t483;

    // 0x18029241c: sub r8, 0x80
    r8 = t484;

    // 0x18029240e: add rcx, 0x80
    rcx = t485;

    // 0x180292415: add rdx, 0x80
    rdx = t486;

    // 0x18029241c: sub r8, 0x80
    r8 = t487;

    // 0x18029240e: add rcx, 0x80
    rcx = t488;

    // 0x180292415: add rdx, 0x80
    rdx = t489;

    // 0x18029241c: sub r8, 0x80
    r8 = t490;

    // 0x18029240e: add rcx, 0x80
    rcx = t491;

    // 0x180292415: add rdx, 0x80
    rdx = t492;

    // 0x18029241c: sub r8, 0x80
    r8 = t493;

    // 0x18029240e: add rcx, 0x80
    rcx = t494;

    // 0x180292415: add rdx, 0x80
    rdx = t495;

    // 0x18029241c: sub r8, 0x80
    r8 = t496;

    // 0x18029240e: add rcx, 0x80
    rcx = t497;

    // 0x180292415: add rdx, 0x80
    rdx = t498;

    // 0x18029241c: sub r8, 0x80
    r8 = t499;

    // 0x18029240e: add rcx, 0x80
    rcx = t500;

    // 0x180292415: add rdx, 0x80
    rdx = t501;

    // 0x18029241c: sub r8, 0x80
    r8 = t502;

    // 0x18029240e: add rcx, 0x80
    rcx = t503;

    // 0x180292415: add rdx, 0x80
    rdx = t504;

    // 0x18029241c: sub r8, 0x80
    r8 = t505;

    // 0x18029240e: add rcx, 0x80
    rcx = t506;

    // 0x180292415: add rdx, 0x80
    rdx = t507;

    // 0x18029241c: sub r8, 0x80
    r8 = t508;

    // 0x18029240e: add rcx, 0x80
    rcx = t509;

    // 0x180292415: add rdx, 0x80
    rdx = t510;

    // 0x18029241c: sub r8, 0x80
    r8 = t511;

    // 0x18029240e: add rcx, 0x80
    rcx = t512;

    // 0x180292415: add rdx, 0x80
    rdx = t513;

    // 0x18029241c: sub r8, 0x80
    r8 = t514;

    // 0x18029240e: add rcx, 0x80
    rcx = t515;

    // 0x180292415: add rdx, 0x80
    rdx = t516;

    // 0x18029241c: sub r8, 0x80
    r8 = t517;

    // 0x18029240e: add rcx, 0x80
    rcx = t518;

    // 0x180292415: add rdx, 0x80
    rdx = t519;

    // 0x18029241c: sub r8, 0x80
    r8 = t520;

    // 0x18029240e: add rcx, 0x80
    rcx = t521;

    // 0x180292415: add rdx, 0x80
    rdx = t522;

    // 0x18029241c: sub r8, 0x80
    r8 = t523;

    // 0x18029240e: add rcx, 0x80
    rcx = t524;

    // 0x180292415: add rdx, 0x80
    rdx = t525;

    // 0x18029241c: sub r8, 0x80
    r8 = t526;

    // 0x18029240e: add rcx, 0x80
    rcx = t527;

    // 0x180292415: add rdx, 0x80
    rdx = t528;

    // 0x18029241c: sub r8, 0x80
    r8 = t529;

    // 0x18029240e: add rcx, 0x80
    rcx = t530;

    // 0x180292415: add rdx, 0x80
    rdx = t531;

    // 0x18029241c: sub r8, 0x80
    r8 = t532;

    // 0x18029240e: add rcx, 0x80
    rcx = t533;

    // 0x180292415: add rdx, 0x80
    rdx = t534;

    // 0x18029241c: sub r8, 0x80
    r8 = t535;

    // 0x18029240e: add rcx, 0x80
    rcx = t536;

    // 0x180292415: add rdx, 0x80
    rdx = t537;

    // 0x18029241c: sub r8, 0x80
    r8 = t538;

    // 0x18029240e: add rcx, 0x80
    rcx = t539;

    // 0x180292415: add rdx, 0x80
    rdx = t540;

    // 0x18029241c: sub r8, 0x80
    r8 = t541;

    // 0x18029240e: add rcx, 0x80
    rcx = t542;

    // 0x180292415: add rdx, 0x80
    rdx = t543;

    // 0x18029241c: sub r8, 0x80
    r8 = t544;

    // 0x18029240e: add rcx, 0x80
    rcx = t545;

    // 0x180292415: add rdx, 0x80
    rdx = t546;

    // 0x18029241c: sub r8, 0x80
    r8 = t547;

    // 0x18029240e: add rcx, 0x80
    rcx = t548;

    // 0x180292415: add rdx, 0x80
    rdx = t549;

    // 0x18029241c: sub r8, 0x80
    r8 = t550;

    // 0x18029240e: add rcx, 0x80
    rcx = t551;

    // 0x180292415: add rdx, 0x80
    rdx = t552;

    // 0x18029241c: sub r8, 0x80
    r8 = t553;

    // 0x18029240e: add rcx, 0x80
    rcx = t554;

    // 0x180292415: add rdx, 0x80
    rdx = t555;

    // 0x18029241c: sub r8, 0x80
    r8 = t556;

    // 0x18029240e: add rcx, 0x80
    rcx = t557;

    // 0x180292415: add rdx, 0x80
    rdx = t558;

    // 0x18029241c: sub r8, 0x80
    r8 = t559;

    // 0x18029240e: add rcx, 0x80
    rcx = t560;

    // 0x180292415: add rdx, 0x80
    rdx = t561;

    // 0x18029241c: sub r8, 0x80
    r8 = t562;

    // 0x18029240e: add rcx, 0x80
    rcx = t563;

    // 0x180292415: add rdx, 0x80
    rdx = t564;

    // 0x18029241c: sub r8, 0x80
    r8 = t565;

    // 0x1802923c4: movdqu xmm2, xmmword ptr [rdx + 0x10]
    zmm2 = 0x0;

    // 0x1802923c9: movdqu xmm3, xmmword ptr [rdx + 0x20]
    zmm3 = 0x0;

    // 0x1802923ce: movdqu xmm4, xmmword ptr [rdx + 0x30]
    zmm4 = 0x0;

    // 0x1802923e6: movdqu xmm1, xmmword ptr [rdx + 0x40]
    zmm1 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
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
    *(uint8_t*)0x7fff001fee7f = t573;
    *(uint8_t*)0x7fff001fee7e = t574;
    *(uint8_t*)0x7fff001fee7d = t575;
    *(uint8_t*)0x7fff001fee7c = t576;
    *(uint8_t*)0x7fff001fee7b = t577;
    *(uint8_t*)0x7fff001fee7a = t578;
    *(uint8_t*)0x7fff001fee79 = t579;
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
    *(uint8_t*)0x7fff001fee27 = t580;
    *(uint8_t*)0x7fff001fee26 = t581;
    *(uint8_t*)0x7fff001fee25 = t582;
    *(uint8_t*)0x7fff001fee24 = t583;
    *(uint8_t*)0x7fff001fee23 = t584;
    *(uint8_t*)0x7fff001fee22 = t585;
    *(uint8_t*)0x7fff001fee21 = t586;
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
    *(uint8_t*)0x7fff001feebf = t587;
    *(uint8_t*)0x7fff001feebe = t588;
    *(uint8_t*)0x7fff001feebd = t589;
    *(uint8_t*)0x7fff001feebc = t590;
    *(uint8_t*)0x7fff001feebb = t591;
    *(uint8_t*)0x7fff001feeba = t592;
    *(uint8_t*)0x7fff001feeb9 = t593;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t594;
    *(uint8_t*)0x7fff001feec6 = t595;
    *(uint8_t*)0x7fff001feec5 = t596;
    *(uint8_t*)0x7fff001feec4 = t597;
    *(uint8_t*)0x7fff001feec3 = t598;
    *(uint8_t*)0x7fff001feec2 = t599;
    *(uint8_t*)0x7fff001feec1 = t600;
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
    *(uint8_t*)0x7fff001feee7 = t601;
    *(uint8_t*)0x7fff001feee6 = t602;
    *(uint8_t*)0x7fff001feee5 = t603;
    *(uint8_t*)0x7fff001feee4 = t604;
    *(uint8_t*)0x7fff001feee3 = t605;
    *(uint8_t*)0x7fff001feee2 = t606;
    *(uint8_t*)0x7fff001feee1 = t607;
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
    *(uint8_t*)0x7fff001feeff = t608;
    *(uint8_t*)0x7fff001feefe = t609;
    *(uint8_t*)0x7fff001feefd = t610;
    *(uint8_t*)0x7fff001feefc = t611;
    *(uint8_t*)0x7fff001feefb = t612;
    *(uint8_t*)0x7fff001feefa = t613;
    *(uint8_t*)0x7fff001feef9 = t614;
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
    *(uint8_t*)0x7fff001fef0f = t615;
    *(uint8_t*)0x7fff001fef0e = t616;
    *(uint8_t*)0x7fff001fef0d = t617;
    *(uint8_t*)0x7fff001fef0c = t618;
    *(uint8_t*)0x7fff001fef0b = t619;
    *(uint8_t*)0x7fff001fef0a = t620;
    *(uint8_t*)0x7fff001fef09 = t621;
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
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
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
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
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
    *(uint8_t*)0x7fff001fef7f = t636;
    *(uint8_t*)0x7fff001fef7e = t637;
    *(uint8_t*)0x7fff001fef7d = t638;
    *(uint8_t*)0x7fff001fef7c = t639;
    *(uint8_t*)0x7fff001fef7b = t640;
    *(uint8_t*)0x7fff001fef7a = t641;
    *(uint8_t*)0x7fff001fef79 = t642;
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
    *(uint8_t*)0x7fff001fefbf = t643;
    *(uint8_t*)0x7fff001fefbe = t644;
    *(uint8_t*)0x7fff001fefbd = t645;
    *(uint8_t*)0x7fff001fefbc = t646;
    *(uint8_t*)0x7fff001fefbb = t647;
    *(uint8_t*)0x7fff001fefba = t648;
    *(uint8_t*)0x7fff001fefb9 = t649;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dbfcf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fdb540: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fdb551: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180593f22: push rbp
    *(uint8_t*)0x7fff001fee37 = t643;
    *(uint8_t*)0x7fff001fee36 = t644;
    *(uint8_t*)0x7fff001fee35 = t645;
    *(uint8_t*)0x7fff001fee34 = t646;
    *(uint8_t*)0x7fff001fee33 = t647;
    *(uint8_t*)0x7fff001fee32 = t648;
    *(uint8_t*)0x7fff001fee31 = t649;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180593f43: mov edx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x180593f45: and edx, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x180593f48: lea esi, [rax + r15]
    *(bytes<0>*)<sym> = t652;

    // 0x180593f4c: and esi, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x180593f4f: lea ecx, [rax + r15]
    *(bytes<0>*)<sym> = t652;

    // 0x180593f53: add ecx, 0x30
    *(bytes<0>*)<sym> = t654;

    // 0x180593f56: and ecx, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x180593f63: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t656;
    *(uint8_t*)0x7fff001fed66 = t657;
    *(uint8_t*)0x7fff001fed65 = t658;
    *(uint8_t*)0x7fff001fed64 = t659;
    *(uint8_t*)0x7fff001fed63 = t660;
    *(uint8_t*)0x7fff001fed62 = t661;
    *(uint8_t*)0x7fff001fed61 = t662;
    *(uint64_t*)0x7fff001fed60 = v2842;

    // 0x180593f74: mov edi, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x180593f77: and edi, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x180593f7c: cmp edx, esi
    *(bytes<0>*)<sym> = t665;

    // 0x180593f81: add r8d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x180593f84: lea edx, [r8 + r10]
    *(bytes<0>*)<sym> = t667;

    // 0x180593f8a: and ebx, r13d
    *(bytes<0>*)<sym> = t668;

    // 0x180593f8d: cmp ecx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x180593f8f: adc r10d, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x180593f95: and r9d, r13d
    *(bytes<0>*)<sym> = t671;

    // 0x180593fa2: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t672;
    *(uint8_t*)0x7fff001fedee = t673;
    *(uint8_t*)0x7fff001feded = t674;
    *(uint8_t*)0x7fff001fedec = t675;
    *(uint8_t*)0x7fff001fedeb = t676;
    *(uint8_t*)0x7fff001fedea = t677;
    *(uint8_t*)0x7fff001fede9 = t678;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180593faa: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t679;
    *(uint8_t*)0x7fff001fed6e = t680;
    *(uint8_t*)0x7fff001fed6d = t681;
    *(uint8_t*)0x7fff001fed6c = t682;
    *(uint8_t*)0x7fff001fed6b = t683;
    *(uint8_t*)0x7fff001fed6a = t684;
    *(uint8_t*)0x7fff001fed69 = t685;
    *(uint64_t*)0x7fff001fed68 = v2977;

    // 0x180593fb4: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t686;
    *(uint8_t*)0x7fff001fecae = t687;
    *(uint8_t*)0x7fff001fecad = t688;
    *(uint8_t*)0x7fff001fecac = t689;
    *(uint8_t*)0x7fff001fecab = t690;
    *(uint8_t*)0x7fff001fecaa = t691;
    *(uint8_t*)0x7fff001feca9 = t692;
    *(uint64_t*)0x7fff001feca8 = v2864;

    // 0x180593fbf: add esi, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x180593fc5: cmp edi, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x180593fcd: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t695;

    // 0x180593fd8: and edi, eax
    *(bytes<0>*)<sym> = t696;

    // 0x180593fda: or edi, r10d
    *(bytes<0>*)<sym> = t697;

    // 0x180593fdd: cmp r9d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x180593fe5: movzx eax, ax
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x180594010: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb8eaab4c1b45f0b;

    // 0x180594016: mov dword ptr [rbp - 0x4c], ebx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x180594026: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb8eaab4c1b45f0c;

    // 0x180594029: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180594055: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x31;
    *(uint8_t*)0x7fff001fed5e = 0x55;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0xbb;
    *(uint8_t*)0x7fff001fed5b = 0x90;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0xea;
    *(uint64_t*)0x7fff001fed58 = v3196;

    // 0x180594061: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t701;
    *(uint8_t*)0x7fff001fed7e = t702;
    *(uint8_t*)0x7fff001fed7d = t703;
    *(uint8_t*)0x7fff001fed7c = t704;
    *(uint8_t*)0x7fff001fed7b = t705;
    *(uint8_t*)0x7fff001fed7a = t706;
    *(uint8_t*)0x7fff001fed79 = t707;
    *(uint64_t*)0x7fff001fed78 = v3209;

    // 0x18059406d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t708;
    *(uint8_t*)0x7fff001fedae = t709;
    *(uint8_t*)0x7fff001fedad = t710;
    *(uint8_t*)0x7fff001fedac = t711;
    *(uint8_t*)0x7fff001fedab = t712;
    *(uint8_t*)0x7fff001fedaa = t713;
    *(uint8_t*)0x7fff001feda9 = t714;
    *(uint64_t*)0x7fff001feda8 = v3222;

    // 0x180594079: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xb6;
    *(uint64_t*)0x7fff001fec80 = v3235;

    // 0x180594085: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t715;
    *(uint8_t*)0x7fff001feda6 = t716;
    *(uint8_t*)0x7fff001feda5 = t717;
    *(uint8_t*)0x7fff001feda4 = t718;
    *(uint8_t*)0x7fff001feda3 = t719;
    *(uint8_t*)0x7fff001feda2 = t720;
    *(uint8_t*)0x7fff001feda1 = t721;
    *(uint64_t*)0x7fff001feda0 = v3248;

    // 0x180594094: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t722;
    *(uint8_t*)0x7fff001fece6 = t723;
    *(uint8_t*)0x7fff001fece5 = t724;
    *(uint8_t*)0x7fff001fece4 = t725;
    *(uint8_t*)0x7fff001fece3 = t726;
    *(uint8_t*)0x7fff001fece2 = t727;
    *(uint8_t*)0x7fff001fece1 = t728;
    *(uint64_t*)0x7fff001fece0 = v3261;

    // 0x1805940a3: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t729;
    *(uint8_t*)0x7fff001fecd6 = t730;
    *(uint8_t*)0x7fff001fecd5 = t731;
    *(uint8_t*)0x7fff001fecd4 = t732;
    *(uint8_t*)0x7fff001fecd3 = t733;
    *(uint8_t*)0x7fff001fecd2 = t734;
    *(uint8_t*)0x7fff001fecd1 = t735;
    *(uint64_t*)0x7fff001fecd0 = v3274;

    // 0x1805940b2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t736;
    *(uint8_t*)0x7fff001fedbe = t737;
    *(uint8_t*)0x7fff001fedbd = t738;
    *(uint8_t*)0x7fff001fedbc = t739;
    *(uint8_t*)0x7fff001fedbb = t740;
    *(uint8_t*)0x7fff001fedba = t741;
    *(uint8_t*)0x7fff001fedb9 = t742;
    *(uint64_t*)0x7fff001fedb8 = v3287;

    // 0x1805940be: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3300;

    // 0x1805940ca: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t743;
    *(uint8_t*)0x7fff001fecc6 = t744;
    *(uint8_t*)0x7fff001fecc5 = t745;
    *(uint8_t*)0x7fff001fecc4 = t746;
    *(uint8_t*)0x7fff001fecc3 = t747;
    *(uint8_t*)0x7fff001fecc2 = t748;
    *(uint8_t*)0x7fff001fecc1 = t749;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805940d9: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t750;
    *(uint8_t*)0x7fff001fecb6 = t751;
    *(uint8_t*)0x7fff001fecb5 = t752;
    *(uint8_t*)0x7fff001fecb4 = t753;
    *(uint8_t*)0x7fff001fecb3 = t754;
    *(uint8_t*)0x7fff001fecb2 = t755;
    *(uint8_t*)0x7fff001fecb1 = t756;
    *(uint64_t*)0x7fff001fecb0 = v3326;

    // 0x1805940e8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3339;

    // 0x1805940f7: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3352;

    // 0x180594106: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3365;

    // 0x180594115: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3378;

    // 0x180594124: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t757;
    *(uint8_t*)0x7fff001fec8e = t758;
    *(uint8_t*)0x7fff001fec8d = t759;
    *(uint8_t*)0x7fff001fec8c = t760;
    *(uint8_t*)0x7fff001fec8b = t761;
    *(uint8_t*)0x7fff001fec8a = t762;
    *(uint8_t*)0x7fff001fec89 = t763;
    *(uint64_t*)0x7fff001fec88 = v3391;

    // 0x18059412b: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x180594130: lea ecx, [r11 + r15]
    *(bytes<0>*)<sym> = t764;

    // 0x180594134: add ecx, 0x20
    *(bytes<0>*)<sym> = t765;

    // 0x180594137: and ecx, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x18059413c: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t767;

    // 0x180594142: add edx, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x180594151: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t769;

    // 0x18059415b: and r8d, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x18059415e: add r8d, esi
    *(bytes<0>*)<sym> = t771;

    // 0x180594161: add r8d, edi
    *(bytes<0>*)<sym> = t772;

    // 0x180594185: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3194;

    // 0x180594189: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x18059419d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9263bd5024b781a6;

    // 0x1805941e9: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fec67 = 0xb5;
    *(uint8_t*)0x7fff001fec66 = 0x61;
    *(uint8_t*)0x7fff001fec65 = 0x32;
    *(uint8_t*)0x7fff001fec64 = 0x5a;
    *(uint8_t*)0x7fff001fec63 = 0xb9;
    *(uint8_t*)0x7fff001fec62 = 0xbd;
    *(uint8_t*)0x7fff001fec61 = 0xd5;
    *(uint64_t*)0x7fff001fec60 = v3667;

    // 0x1805942d0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xb5;
    *(uint8_t*)0x7fff001fecde = 0x61;
    *(uint8_t*)0x7fff001fecdd = 0x32;
    *(uint8_t*)0x7fff001fecdc = 0x5a;
    *(uint8_t*)0x7fff001fecdb = 0xb9;
    *(uint8_t*)0x7fff001fecda = 0xbd;
    *(uint8_t*)0x7fff001fecd9 = 0xd5;
    *(uint64_t*)0x7fff001fecd8 = v3901;

    // 0x1805942df: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xb5;
    *(uint8_t*)0x7fff001fecbe = 0x61;
    *(uint8_t*)0x7fff001fecbd = 0x32;
    *(uint8_t*)0x7fff001fecbc = 0x5a;
    *(uint8_t*)0x7fff001fecbb = 0xb9;
    *(uint8_t*)0x7fff001fecba = 0xbd;
    *(uint8_t*)0x7fff001fecb9 = 0xd5;
    *(uint64_t*)0x7fff001fecb8 = v3918;

    // 0x1805942ee: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3935;

    // 0x1805942fa: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xb5;
    *(uint8_t*)0x7fff001fecce = 0x61;
    *(uint8_t*)0x7fff001feccd = 0x32;
    *(uint8_t*)0x7fff001feccc = 0x5a;
    *(uint8_t*)0x7fff001feccb = 0xb9;
    *(uint8_t*)0x7fff001fecca = 0xbd;
    *(uint8_t*)0x7fff001fecc9 = 0xd5;
    *(uint64_t*)0x7fff001fecc8 = v3952;

    // 0x18059432a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3615;

    // 0x180594351: lea r11d, [r9 + rbx]
    *(bytes<0>*)<sym> = t773;

    // 0x180594355: and r11d, edi
    *(bytes<0>*)<sym> = t774;

    // 0x180594358: lea eax, [r9 + rbx]
    *(bytes<0>*)<sym> = t773;

    // 0x18059435c: add eax, 0x138
    *(bytes<0>*)<sym> = t775;

    // 0x180594361: and eax, edi
    *(bytes<0>*)<sym> = t776;

    // 0x180594378: cmp r8d, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x180594383: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb5;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0x32;
    *(uint8_t*)0x7fff001fed94 = 0x5a;
    *(uint8_t*)0x7fff001fed93 = 0xb9;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0xd5;
    *(uint64_t*)0x7fff001fed90 = v4137;

    // 0x180594391: lea r8d, [rdi + rdx]
    *(bytes<0>*)<sym> = t778;

    // 0x180594395: lea r10d, [r8 + r13]
    *(bytes<0>*)<sym> = t779;

    // 0x180594399: and r10d, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x18059439c: cmp eax, r11d
    *(bytes<0>*)<sym> = t781;

    // 0x18059439f: mov dword ptr [rbp - 0x20], r11d
    *(uint8_t*)0x7fff001fee13 = t782;
    *(uint8_t*)0x7fff001fee12 = t783;
    *(uint8_t*)0x7fff001fee11 = t784;
    *(uint32_t*)0x7fff001fee10 = v4072;

    // 0x1805943a6: adc esi, r13d
    *(bytes<0>*)<sym> = t785;

    // 0x1805943a9: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4102;

    // 0x1805943b6: and edx, r14d
    *(bytes<0>*)<sym> = t786;

    // 0x1805943c0: add r14d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t787;

    // 0x1805943c9: cmp r9d, r10d
    *(bytes<0>*)<sym> = t788;

    // 0x1805943de: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xb9;
    *(uint8_t*)0x7fff001fecea = 0xbd;
    *(uint8_t*)0x7fff001fece9 = 0xd5;
    *(uint64_t*)0x7fff001fece8 = v4264;

    // 0x1805943e8: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t789;

    // 0x1805943ef: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t790;
    *(uint8_t*)0x7fff001fedce = t791;
    *(uint8_t*)0x7fff001fedcd = t792;
    *(uint8_t*)0x7fff001fedcc = t793;
    *(uint8_t*)0x7fff001fedcb = t794;
    *(uint8_t*)0x7fff001fedca = t795;
    *(uint8_t*)0x7fff001fedc9 = t796;
    *(uint64_t*)0x7fff001fedc8 = v4153;

    // 0x1805943f7: and r9d, edi
    *(bytes<0>*)<sym> = t797;

    // 0x1805943fa: or r9d, esi
    *(bytes<0>*)<sym> = t798;

    // 0x1805943fd: cmp edx, r10d
    *(bytes<0>*)<sym> = t799;

    // 0x180594400: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = t800;
    *(uint8_t*)0x7fff001fee1a = t801;
    *(uint8_t*)0x7fff001fee19 = t802;
    *(uint32_t*)0x7fff001fee18 = v4158;

    // 0x18059440a: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = t803;
    *(uint8_t*)0x7fff001fedfa = t804;
    *(uint8_t*)0x7fff001fedf9 = t805;
    *(uint32_t*)0x7fff001fedf8 = v4312;

    // 0x180594412: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2e = t807;
    *(uint8_t*)0x7fff001fee2d = t808;
    *(uint8_t*)0x7fff001fee2c = t809;
    *(uint8_t*)0x7fff001fee2b = t683;
    *(uint8_t*)0x7fff001fee2a = t684;
    *(uint8_t*)0x7fff001fee29 = t685;
    *(uint64_t*)0x7fff001fee28 = v4237;

    // 0x180594416: movzx ecx, cx
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x180594437: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x58;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0xdb;
    *(uint8_t*)0x7fff001fedc4 = 0xb7;
    *(uint8_t*)0x7fff001fedc3 = 0xab;
    *(uint8_t*)0x7fff001fedc2 = 0x33;
    *(uint8_t*)0x7fff001fedc1 = 0xc2;
    *(uint64_t*)0x7fff001fedc0 = v3605;

    // 0x180594485: add edx, ebx
    *(bytes<0>*)<sym> = t812;

    // 0x180594487: add edx, 0x120
    *(bytes<0>*)<sym> = t813;

    // 0x180594495: and edx, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x180594497: cmp edx, r11d
    *(bytes<0>*)<sym> = t815;

    // 0x1805944a0: adc edx, r13d
    *(bytes<0>*)<sym> = t816;

    // 0x1805944ac: and esi, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x1805944b4: cmp esi, r10d
    *(bytes<0>*)<sym> = t818;

    // 0x1805944c1: movzx eax, dx
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x180594500: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t821;
    *(uint8_t*)0x7fff001fed8e = t822;
    *(uint8_t*)0x7fff001fed8d = t823;
    *(uint8_t*)0x7fff001fed8c = t824;
    *(uint8_t*)0x7fff001fed8b = t825;
    *(uint8_t*)0x7fff001fed8a = t826;
    *(uint8_t*)0x7fff001fed89 = t827;
    *(uint64_t*)0x7fff001fed88 = v4650;

    // 0x1805945d2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4889;

    // 0x1805945f7: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4588;

    // 0x180594606: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059460f: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180594624: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180594636: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059478b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5487;

    // 0x1805947c4: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x1a546422a57;

    // 0x1805947cb: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x1a546422a58;

    // 0x1805947f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5667;

    // 0x180594856: add edx, r8d
    *(bytes<0>*)<sym> = t828;

    // 0x180594859: add edx, 0x130
    *(bytes<0>*)<sym> = t829;

    // 0x180594864: and edx, edi
    *(bytes<0>*)<sym> = t830;

    // 0x180594866: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t831;

    // 0x180594870: adc esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t832;

    // 0x18059487c: and edx, edi
    *(bytes<0>*)<sym> = t833;

    // 0x18059487e: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t834;

    // 0x180594885: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5874;

    // 0x180594890: movzx eax, ax
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1805948aa: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t837;
    *(uint8_t*)0x7fff001fee2e = t838;
    *(uint8_t*)0x7fff001fee2d = t839;
    *(uint8_t*)0x7fff001fee2c = t840;
    *(uint8_t*)0x7fff001fee2b = t841;
    *(uint8_t*)0x7fff001fee2a = t842;
    *(uint8_t*)0x7fff001fee29 = t843;
    *(uint64_t*)0x7fff001fee28 = v5917;

    // 0x1805948c8: cmp rcx, rax
    *(bytes<0>*)<sym> = v5956;

    // 0x1805948e8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x5a;
    *(uint64_t*)0x7fff001fee10 = v6006;

    // 0x180594906: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6026;

    // 0x180594930: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t844;
    *(uint8_t*)0x7fff001fee1e = t845;
    *(uint8_t*)0x7fff001fee1d = t846;
    *(uint8_t*)0x7fff001fee1c = t847;
    *(uint8_t*)0x7fff001fee1b = t848;
    *(uint8_t*)0x7fff001fee1a = t849;
    *(uint8_t*)0x7fff001fee19 = t850;
    *(uint64_t*)0x7fff001fee18 = v6126;

    // 0x180594981: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xffffffdd5a800000;

    // 0x1805949c5: cmp rdi, r13
    *(bytes<0>*)<sym> = 0xffffff4a8ca00000;

    // 0x1805949ee: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x14a8c8454b0;

    // 0x180594a16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0xb5;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0x7b;
    *(uint8_t*)0x7fff001fedf9 = 0xab;
    *(uint64_t*)0x7fff001fedf8 = v6465;

    // 0x180594a22: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xb573600000;

    // 0x180594a2f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x6a;
    *(uint8_t*)0x7fff001fed16 = 0xc2;
    *(uint8_t*)0x7fff001fed15 = 0x64;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6515;

    // 0x180594a3d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0xb5;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x7b;
    *(uint8_t*)0x7fff001fed09 = 0xab;
    *(uint64_t*)0x7fff001fed08 = v6535;

    // 0x180594a4f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0xb5;
    *(uint8_t*)0x7fff001fed03 = 0x73;
    *(uint8_t*)0x7fff001fed02 = 0x7b;
    *(uint8_t*)0x7fff001fed01 = 0xab;
    *(uint64_t*)0x7fff001fed00 = v6563;

    // 0x180594a5b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0xb5;
    *(uint8_t*)0x7fff001fed31 = 0x61;
    *(uint64_t*)0x7fff001fed30 = v6583;

    // 0x180594a62: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x2;

    // 0x180594a68: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0xb5;
    *(uint8_t*)0x7fff001fed19 = 0x61;
    *(uint64_t*)0x7fff001fed18 = v6609;

    // 0x180594b70: mov dword ptr [rbp - 0x20], r14d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180594c7e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7052;

    // 0x180594cf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe02a9874f037d3b9;

    // 0x180594d00: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7402;

    // 0x180594d79: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7542;

    // 0x180594d88: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7571;

    // 0x180594d92: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7586;

    // 0x180594daf: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180594e13: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x1c;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0xb9;
    *(uint8_t*)0x7fff001fed44 = 0xb9;
    *(uint8_t*)0x7fff001fed43 = 0x11;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x77;
    *(uint64_t*)0x7fff001fed40 = v7738;

    // 0x180594e31: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x90;
    *(uint8_t*)0x7fff001fed4e = 0x20;
    *(uint8_t*)0x7fff001fed4d = 0x39;
    *(uint8_t*)0x7fff001fed4c = 0x17;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0xec;
    *(uint8_t*)0x7fff001fed49 = 0xcf;
    *(uint64_t*)0x7fff001fed48 = v7776;

    // 0x180594f77: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8160;

    // 0x180594faa: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t851;
    *(uint8_t*)0x7fff001fed26 = t852;
    *(uint8_t*)0x7fff001fed25 = t853;
    *(uint8_t*)0x7fff001fed24 = t854;
    *(uint8_t*)0x7fff001fed23 = t855;
    *(uint8_t*)0x7fff001fed22 = t856;
    *(uint8_t*)0x7fff001fed21 = t857;
    *(uint64_t*)0x7fff001fed20 = v8224;

    // 0x180594fe4: mov edx, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x180594ff1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8315;

    // 0x180594ffb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0xcd;
    *(uint8_t*)0x7fff001fee05 = 0x41;
    *(uint8_t*)0x7fff001fee04 = 0x10;
    *(uint8_t*)0x7fff001fee03 = 0xfe;
    *(uint8_t*)0x7fff001fee02 = 0x7c;
    *(uint8_t*)0x7fff001fee01 = 0x9f;
    *(uint64_t*)0x7fff001fee00 = v8339;

    // 0x18059504b: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7848;

    // 0x180595066: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t859;
    *(uint8_t*)0x7fff001fedb6 = t860;
    *(uint8_t*)0x7fff001fedb5 = t861;
    *(uint8_t*)0x7fff001fedb4 = t862;
    *(uint8_t*)0x7fff001fedb3 = t863;
    *(uint8_t*)0x7fff001fedb2 = t864;
    *(uint8_t*)0x7fff001fedb1 = t865;
    *(uint64_t*)0x7fff001fedb0 = v8462;

    // 0x18059509c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805950a3: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8534;

    // 0x1805950e6: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1805950ed: cmp rdx, rdi
    *(bytes<0>*)<sym> = v8624;

    // 0x180595125: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t866;
    *(uint8_t*)0x7fff001fedae = t867;
    *(uint8_t*)0x7fff001fedad = t868;
    *(uint8_t*)0x7fff001fedac = t869;
    *(uint8_t*)0x7fff001fedab = t870;
    *(uint8_t*)0x7fff001fedaa = t871;
    *(uint8_t*)0x7fff001feda9 = t872;
    *(uint64_t*)0x7fff001feda8 = v8784;

    // 0x180595140: lea r15d, [rax + rsi]
    *(bytes<0>*)<sym> = t873;

    // 0x180595144: and r15d, edx
    *(bytes<0>*)<sym> = t874;

    // 0x180595147: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t873;

    // 0x18059514a: add ecx, 0x20
    *(bytes<0>*)<sym> = t875;

    // 0x18059514d: and ecx, edx
    *(bytes<0>*)<sym> = t876;

    // 0x180595161: cmp edi, r15d
    *(bytes<0>*)<sym> = t877;

    // 0x18059516f: add r8d, esi
    *(bytes<0>*)<sym> = t878;

    // 0x180595172: add eax, r8d
    *(bytes<0>*)<sym> = t879;

    // 0x180595175: and edx, eax
    *(bytes<0>*)<sym> = t880;

    // 0x180595179: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t881;

    // 0x180595180: add eax, edi
    *(bytes<0>*)<sym> = t882;

    // 0x180595193: add r15d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t787;

    // 0x18059519d: cmp r14d, edx
    *(bytes<0>*)<sym> = t883;

    // 0x1805951a7: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t884;

    // 0x1805951b2: and r14d, esi
    *(bytes<0>*)<sym> = t885;

    // 0x1805951b5: or r14d, r12d
    *(bytes<0>*)<sym> = t886;

    // 0x1805951ba: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t887;

    // 0x1805951c3: and esi, edi
    *(bytes<0>*)<sym> = t888;

    // 0x1805951c5: add esi, r15d
    *(bytes<0>*)<sym> = t889;

    // 0x1805951c8: add esi, r14d
    *(bytes<0>*)<sym> = t890;

    // 0x180595239: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t891;
    *(uint8_t*)0x7fff001feda6 = t892;
    *(uint8_t*)0x7fff001feda5 = t893;
    *(uint8_t*)0x7fff001feda4 = t894;
    *(uint8_t*)0x7fff001feda3 = t895;
    *(uint8_t*)0x7fff001feda2 = t896;
    *(uint8_t*)0x7fff001feda1 = t897;
    *(uint64_t*)0x7fff001feda0 = v9194;

    // 0x18059526b: cmp rsi, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = 0x29;

    // 0x180595305: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xda;
    *(uint8_t*)0x7fff001fee46 = 0xcd;
    *(uint8_t*)0x7fff001fee45 = 0x41;
    *(uint8_t*)0x7fff001fee44 = 0x10;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v9444;

    // 0x18059530d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t898;
    *(uint8_t*)0x7fff001fee4e = t899;
    *(uint8_t*)0x7fff001fee4d = t900;
    *(uint8_t*)0x7fff001fee4c = t901;
    *(uint8_t*)0x7fff001fee4b = t902;
    *(uint8_t*)0x7fff001fee4a = t903;
    *(uint8_t*)0x7fff001fee49 = t904;
    *(uint64_t*)0x7fff001fee48 = v9457;

    // 0x180595319: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t905;
    *(uint8_t*)0x7fff001fee7e = t906;
    *(uint8_t*)0x7fff001fee7d = t907;
    *(uint8_t*)0x7fff001fee7c = t908;
    *(uint8_t*)0x7fff001fee7b = t909;
    *(uint8_t*)0x7fff001fee7a = t910;
    *(uint8_t*)0x7fff001fee79 = t911;
    *(uint64_t*)0x7fff001fee78 = v9470;

    // 0x180595325: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t912;
    *(uint8_t*)0x7fff001feebe = t913;
    *(uint8_t*)0x7fff001feebd = t914;
    *(uint8_t*)0x7fff001feebc = t915;
    *(uint8_t*)0x7fff001feebb = t916;
    *(uint8_t*)0x7fff001feeba = t917;
    *(uint8_t*)0x7fff001feeb9 = t918;
    *(uint64_t*)0x7fff001feeb8 = v9483;

    // 0x18059532a: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9399;

    // 0x18059536c: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t919;
    *(uint8_t*)0x7fff001feee6 = t920;
    *(uint8_t*)0x7fff001feee5 = t921;
    *(uint8_t*)0x7fff001feee4 = t922;
    *(uint8_t*)0x7fff001feee3 = t923;
    *(uint8_t*)0x7fff001feee2 = t924;
    *(uint8_t*)0x7fff001feee1 = t925;
    *(uint64_t*)0x7fff001feee0 = v9588;

    // 0x1805953a0: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t926;
    *(uint8_t*)0x7fff001feefe = t927;
    *(uint8_t*)0x7fff001feefd = t928;
    *(uint8_t*)0x7fff001feefc = t929;
    *(uint8_t*)0x7fff001feefb = t930;
    *(uint8_t*)0x7fff001feefa = t931;
    *(uint8_t*)0x7fff001feef9 = t932;
    *(uint64_t*)0x7fff001feef8 = v9662;

    // 0x180595420: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t933;
    *(uint8_t*)0x7fff001fef0e = t934;
    *(uint8_t*)0x7fff001fef0d = t935;
    *(uint8_t*)0x7fff001fef0c = t936;
    *(uint8_t*)0x7fff001fef0b = t937;
    *(uint8_t*)0x7fff001fef0a = t938;
    *(uint8_t*)0x7fff001fef09 = t939;
    *(uint64_t*)0x7fff001fef08 = v9854;

    // 0x180595473: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t940;
    *(uint8_t*)0x7fff001fef36 = t941;
    *(uint8_t*)0x7fff001fef35 = t942;
    *(uint8_t*)0x7fff001fef34 = t943;
    *(uint8_t*)0x7fff001fef33 = t944;
    *(uint8_t*)0x7fff001fef32 = t945;
    *(uint8_t*)0x7fff001fef31 = t946;
    *(uint64_t*)0x7fff001fef30 = v9949;

    // 0x180595493: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9984;

    // 0x1805954e3: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t947;
    *(uint8_t*)0x7fff001fef66 = t948;
    *(uint8_t*)0x7fff001fef65 = t949;
    *(uint8_t*)0x7fff001fef64 = t950;
    *(uint8_t*)0x7fff001fef63 = t951;
    *(uint8_t*)0x7fff001fef62 = t952;
    *(uint8_t*)0x7fff001fef61 = t953;
    *(uint64_t*)0x7fff001fef60 = v10079;

    // 0x180595503: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t954;
    *(uint8_t*)0x7fff001fef7e = t955;
    *(uint8_t*)0x7fff001fef7d = t956;
    *(uint8_t*)0x7fff001fef7c = t957;
    *(uint8_t*)0x7fff001fef7b = t958;
    *(uint8_t*)0x7fff001fef7a = t959;
    *(uint8_t*)0x7fff001fef79 = t960;
    *(uint64_t*)0x7fff001fef78 = v10114;

    // 0x180595535: or r9d, edi
    *(bytes<0>*)<sym> = t961;

    // 0x18059554a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10192;

    // 0x180595552: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10184;

    // 0x180595576: mov ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t962;

    // 0x180595599: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10301;

    // 0x1805955b9: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t963;
    *(uint8_t*)0x7fff001fefbe = t964;
    *(uint8_t*)0x7fff001fefbd = t965;
    *(uint8_t*)0x7fff001fefbc = t966;
    *(uint8_t*)0x7fff001fefbb = t967;
    *(uint8_t*)0x7fff001fefba = t968;
    *(uint8_t*)0x7fff001fefb9 = t969;
    *(uint64_t*)0x7fff001fefb8 = v10336;

    // 0x1805955ec: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10389;

    // 0x18059560e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10419;

    // 0x180595649: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10472;

    // 0x1803e5fe0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x1803e5fe5;

    // 0x1803e5fed: call 0x18000b55c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x1803e5ff2;

    // 0x18000b55c: push r15
    *(uint8_t*)0x7fff001feff7 = t970;
    *(uint8_t*)0x7fff001feff6 = t971;
    *(uint8_t*)0x7fff001feff5 = t972;
    *(uint8_t*)0x7fff001feff4 = t973;
    *(uint8_t*)0x7fff001feff3 = t974;
    *(uint8_t*)0x7fff001feff2 = t975;
    *(uint8_t*)0x7fff001feff1 = t976;
    *(uint64_t*)0x7fff001feff0 = v10661;

    // 0x18000b55e: push r14
    *(uint8_t*)0x7fff001fefef = t977;
    *(uint8_t*)0x7fff001fefee = t978;
    *(uint8_t*)0x7fff001fefed = t979;
    *(uint8_t*)0x7fff001fefec = t980;
    *(uint8_t*)0x7fff001fefeb = t981;
    *(uint8_t*)0x7fff001fefea = t982;
    *(uint8_t*)0x7fff001fefe9 = t983;
    *(uint64_t*)0x7fff001fefe8 = v10665;

    // 0x18000b560: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10675;

    // 0x18000b562: push rsi
    *(uint8_t*)0x7fff001fefdf = t984;
    *(uint8_t*)0x7fff001fefde = t985;
    *(uint8_t*)0x7fff001fefdd = t986;
    *(uint8_t*)0x7fff001fefdc = t987;
    *(uint8_t*)0x7fff001fefdb = t988;
    *(uint8_t*)0x7fff001fefda = t989;
    *(uint8_t*)0x7fff001fefd9 = t990;
    *(uint64_t*)0x7fff001fefd8 = v10681;

    // 0x18000b563: push rdi
    *(uint8_t*)0x7fff001fefd7 = t991;
    *(uint8_t*)0x7fff001fefd6 = t992;
    *(uint8_t*)0x7fff001fefd5 = t993;
    *(uint8_t*)0x7fff001fefd4 = t994;
    *(uint8_t*)0x7fff001fefd3 = t995;
    *(uint8_t*)0x7fff001fefd2 = t996;
    *(uint8_t*)0x7fff001fefd1 = t997;
    *(uint64_t*)0x7fff001fefd0 = v10639;

    // 0x18000b564: push rbx
    *(uint8_t*)0x7fff001fefcf = t998;
    *(uint8_t*)0x7fff001fefce = t999;
    *(uint8_t*)0x7fff001fefcd = t1000;
    *(uint8_t*)0x7fff001fefcc = t1001;
    *(uint8_t*)0x7fff001fefcb = t1002;
    *(uint8_t*)0x7fff001fefca = t1003;
    *(uint8_t*)0x7fff001fefc9 = t1004;
    *(uint64_t*)0x7fff001fefc8 = v10673;

    // 0x18000b5cd: cmp rbx, r9
    *(bytes<0>*)<sym> = t1005;

    // 0x18000b5d2: mov qword ptr [rdi + 0x10], rbx
    *(uint64_t*)0x600000000430 = v10799;

    // 0x18000b5dd: mov qword ptr [rdi + 0x18], rax
    *(uint8_t*)0x60000000043f = t1006;
    *(uint8_t*)0x60000000043e = t1007;
    *(uint8_t*)0x60000000043d = t1008;
    *(uint8_t*)0x60000000043c = t1009;
    *(uint8_t*)0x60000000043b = t1010;
    *(uint8_t*)0x60000000043a = t1011;
    *(uint8_t*)0x600000000439 = t1012;
    *(uint64_t*)0x600000000438 = v10897;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t1013;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = t1014;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1015;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = t1016;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = t1017;

    // 0x180292379: test byte ptr [rip + 0x77e54], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = t1018;

    // 0x1802923b2: cmp r8, 0x80
    *(bytes<0>*)<sym> = t229;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000043f = 0x0;
    *(uint8_t*)0x60000000043e = 0x0;
    *(uint8_t*)0x60000000043d = 0x0;
    *(uint8_t*)0x60000000043c = 0x0;
    *(uint8_t*)0x60000000043b = 0x0;
    *(uint8_t*)0x60000000043a = 0x0;
    *(uint8_t*)0x600000000439 = 0x0;
    *(uint8_t*)0x600000000437 = 0x0;
    *(uint8_t*)0x600000000436 = 0x0;
    *(uint8_t*)0x600000000435 = 0x0;
    *(uint8_t*)0x600000000434 = 0x0;
    *(uint8_t*)0x600000000433 = 0x0;
    *(uint8_t*)0x600000000432 = 0x0;
    *(uint8_t*)0x600000000431 = 0x0;
    *(uint128_t*)0x600000000430 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000044f = 0x0;
    *(uint8_t*)0x60000000044e = 0x0;
    *(uint8_t*)0x60000000044d = 0x0;
    *(uint8_t*)0x60000000044c = 0x0;
    *(uint8_t*)0x60000000044b = 0x0;
    *(uint8_t*)0x60000000044a = 0x0;
    *(uint8_t*)0x600000000449 = 0x0;
    *(uint8_t*)0x600000000448 = 0x0;
    *(uint8_t*)0x600000000447 = 0x0;
    *(uint8_t*)0x600000000446 = 0x0;
    *(uint8_t*)0x600000000445 = 0x0;
    *(uint8_t*)0x600000000444 = 0x0;
    *(uint8_t*)0x600000000443 = 0x0;
    *(uint8_t*)0x600000000442 = 0x0;
    *(uint8_t*)0x600000000441 = 0x0;
    *(uint128_t*)0x600000000440 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000045f = 0x0;
    *(uint8_t*)0x60000000045e = 0x0;
    *(uint8_t*)0x60000000045d = 0x0;
    *(uint8_t*)0x60000000045c = 0x0;
    *(uint8_t*)0x60000000045b = 0x0;
    *(uint8_t*)0x60000000045a = 0x0;
    *(uint8_t*)0x600000000459 = 0x0;
    *(uint8_t*)0x600000000458 = 0x0;
    *(uint8_t*)0x600000000457 = 0x0;
    *(uint8_t*)0x600000000456 = 0x0;
    *(uint8_t*)0x600000000455 = 0x0;
    *(uint8_t*)0x600000000454 = 0x0;
    *(uint8_t*)0x600000000453 = 0x0;
    *(uint8_t*)0x600000000452 = 0x0;
    *(uint8_t*)0x600000000451 = 0x0;
    *(uint128_t*)0x600000000450 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000046f = 0x0;
    *(uint8_t*)0x60000000046e = 0x0;
    *(uint8_t*)0x60000000046d = 0x0;
    *(uint8_t*)0x60000000046c = 0x0;
    *(uint8_t*)0x60000000046b = 0x0;
    *(uint8_t*)0x60000000046a = 0x0;
    *(uint8_t*)0x600000000469 = 0x0;
    *(uint8_t*)0x600000000468 = 0x0;
    *(uint8_t*)0x600000000467 = 0x0;
    *(uint8_t*)0x600000000466 = 0x0;
    *(uint8_t*)0x600000000465 = 0x0;
    *(uint8_t*)0x600000000464 = 0x0;
    *(uint8_t*)0x600000000463 = 0x0;
    *(uint8_t*)0x600000000462 = 0x0;
    *(uint8_t*)0x600000000461 = 0x0;
    *(uint128_t*)0x600000000460 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000047f = 0x0;
    *(uint8_t*)0x60000000047e = 0x0;
    *(uint8_t*)0x60000000047d = 0x0;
    *(uint8_t*)0x60000000047c = 0x0;
    *(uint8_t*)0x60000000047b = 0x0;
    *(uint8_t*)0x60000000047a = 0x0;
    *(uint8_t*)0x600000000479 = 0x0;
    *(uint8_t*)0x600000000478 = 0x0;
    *(uint8_t*)0x600000000477 = 0x0;
    *(uint8_t*)0x600000000476 = 0x0;
    *(uint8_t*)0x600000000475 = 0x0;
    *(uint8_t*)0x600000000474 = 0x0;
    *(uint8_t*)0x600000000473 = 0x0;
    *(uint8_t*)0x600000000472 = 0x0;
    *(uint8_t*)0x600000000471 = 0x0;
    *(uint128_t*)0x600000000470 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000048f = 0x0;
    *(uint8_t*)0x60000000048e = 0x0;
    *(uint8_t*)0x60000000048d = 0x0;
    *(uint8_t*)0x60000000048c = 0x0;
    *(uint8_t*)0x60000000048b = 0x0;
    *(uint8_t*)0x60000000048a = 0x0;
    *(uint8_t*)0x600000000489 = 0x0;
    *(uint8_t*)0x600000000488 = 0x0;
    *(uint8_t*)0x600000000487 = 0x0;
    *(uint8_t*)0x600000000486 = 0x0;
    *(uint8_t*)0x600000000485 = 0x0;
    *(uint8_t*)0x600000000484 = 0x0;
    *(uint8_t*)0x600000000483 = 0x0;
    *(uint8_t*)0x600000000482 = 0x0;
    *(uint8_t*)0x600000000481 = 0x0;
    *(uint128_t*)0x600000000480 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000049f = 0x0;
    *(uint8_t*)0x60000000049e = 0x0;
    *(uint8_t*)0x60000000049d = 0x0;
    *(uint8_t*)0x60000000049c = 0x0;
    *(uint8_t*)0x60000000049b = 0x0;
    *(uint8_t*)0x60000000049a = 0x0;
    *(uint8_t*)0x600000000499 = 0x0;
    *(uint8_t*)0x600000000498 = 0x0;
    *(uint8_t*)0x600000000497 = 0x0;
    *(uint8_t*)0x600000000496 = 0x0;
    *(uint8_t*)0x600000000495 = 0x0;
    *(uint8_t*)0x600000000494 = 0x0;
    *(uint8_t*)0x600000000493 = 0x0;
    *(uint8_t*)0x600000000492 = 0x0;
    *(uint8_t*)0x600000000491 = 0x0;
    *(uint128_t*)0x600000000490 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000004af = 0x0;
    *(uint8_t*)0x6000000004ae = 0x0;
    *(uint8_t*)0x6000000004ad = 0x0;
    *(uint8_t*)0x6000000004ac = 0x0;
    *(uint8_t*)0x6000000004ab = 0x0;
    *(uint8_t*)0x6000000004aa = 0x0;
    *(uint8_t*)0x6000000004a9 = 0x0;
    *(uint8_t*)0x6000000004a8 = 0x0;
    *(uint8_t*)0x6000000004a7 = 0x0;
    *(uint8_t*)0x6000000004a6 = 0x0;
    *(uint8_t*)0x6000000004a5 = 0x0;
    *(uint8_t*)0x6000000004a4 = 0x0;
    *(uint8_t*)0x6000000004a3 = 0x0;
    *(uint8_t*)0x6000000004a2 = 0x0;
    *(uint8_t*)0x6000000004a1 = 0x0;
    *(uint128_t*)0x6000000004a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t232;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000004bf = 0x0;
    *(uint8_t*)0x6000000004be = 0x0;
    *(uint8_t*)0x6000000004bd = 0x0;
    *(uint8_t*)0x6000000004bc = 0x0;
    *(uint8_t*)0x6000000004bb = 0x0;
    *(uint8_t*)0x6000000004ba = 0x0;
    *(uint8_t*)0x6000000004b9 = 0x0;
    *(uint8_t*)0x6000000004b8 = 0x0;
    *(uint8_t*)0x6000000004b7 = 0x0;
    *(uint8_t*)0x6000000004b6 = 0x0;
    *(uint8_t*)0x6000000004b5 = 0x0;
    *(uint8_t*)0x6000000004b4 = 0x0;
    *(uint8_t*)0x6000000004b3 = 0x0;
    *(uint8_t*)0x6000000004b2 = 0x0;
    *(uint8_t*)0x6000000004b1 = 0x0;
    *(uint128_t*)0x6000000004b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000004cf = 0x0;
    *(uint8_t*)0x6000000004ce = 0x0;
    *(uint8_t*)0x6000000004cd = 0x0;
    *(uint8_t*)0x6000000004cc = 0x0;
    *(uint8_t*)0x6000000004cb = 0x0;
    *(uint8_t*)0x6000000004ca = 0x0;
    *(uint8_t*)0x6000000004c9 = 0x0;
    *(uint8_t*)0x6000000004c8 = 0x0;
    *(uint8_t*)0x6000000004c7 = 0x0;
    *(uint8_t*)0x6000000004c6 = 0x0;
    *(uint8_t*)0x6000000004c5 = 0x0;
    *(uint8_t*)0x6000000004c4 = 0x0;
    *(uint8_t*)0x6000000004c3 = 0x0;
    *(uint8_t*)0x6000000004c2 = 0x0;
    *(uint8_t*)0x6000000004c1 = 0x0;
    *(uint128_t*)0x6000000004c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000004df = 0x0;
    *(uint8_t*)0x6000000004de = 0x0;
    *(uint8_t*)0x6000000004dd = 0x0;
    *(uint8_t*)0x6000000004dc = 0x0;
    *(uint8_t*)0x6000000004db = 0x0;
    *(uint8_t*)0x6000000004da = 0x0;
    *(uint8_t*)0x6000000004d9 = 0x0;
    *(uint8_t*)0x6000000004d8 = 0x0;
    *(uint8_t*)0x6000000004d7 = 0x0;
    *(uint8_t*)0x6000000004d6 = 0x0;
    *(uint8_t*)0x6000000004d5 = 0x0;
    *(uint8_t*)0x6000000004d4 = 0x0;
    *(uint8_t*)0x6000000004d3 = 0x0;
    *(uint8_t*)0x6000000004d2 = 0x0;
    *(uint8_t*)0x6000000004d1 = 0x0;
    *(uint128_t*)0x6000000004d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000004ef = 0x0;
    *(uint8_t*)0x6000000004ee = 0x0;
    *(uint8_t*)0x6000000004ed = 0x0;
    *(uint8_t*)0x6000000004ec = 0x0;
    *(uint8_t*)0x6000000004eb = 0x0;
    *(uint8_t*)0x6000000004ea = 0x0;
    *(uint8_t*)0x6000000004e9 = 0x0;
    *(uint8_t*)0x6000000004e8 = 0x0;
    *(uint8_t*)0x6000000004e7 = 0x0;
    *(uint8_t*)0x6000000004e6 = 0x0;
    *(uint8_t*)0x6000000004e5 = 0x0;
    *(uint8_t*)0x6000000004e4 = 0x0;
    *(uint8_t*)0x6000000004e3 = 0x0;
    *(uint8_t*)0x6000000004e2 = 0x0;
    *(uint8_t*)0x6000000004e1 = 0x0;
    *(uint128_t*)0x6000000004e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000004ff = 0x0;
    *(uint8_t*)0x6000000004fe = 0x0;
    *(uint8_t*)0x6000000004fd = 0x0;
    *(uint8_t*)0x6000000004fc = 0x0;
    *(uint8_t*)0x6000000004fb = 0x0;
    *(uint8_t*)0x6000000004fa = 0x0;
    *(uint8_t*)0x6000000004f9 = 0x0;
    *(uint8_t*)0x6000000004f8 = 0x0;
    *(uint8_t*)0x6000000004f7 = 0x0;
    *(uint8_t*)0x6000000004f6 = 0x0;
    *(uint8_t*)0x6000000004f5 = 0x0;
    *(uint8_t*)0x6000000004f4 = 0x0;
    *(uint8_t*)0x6000000004f3 = 0x0;
    *(uint8_t*)0x6000000004f2 = 0x0;
    *(uint8_t*)0x6000000004f1 = 0x0;
    *(uint128_t*)0x6000000004f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000050f = 0x0;
    *(uint8_t*)0x60000000050e = 0x0;
    *(uint8_t*)0x60000000050d = 0x0;
    *(uint8_t*)0x60000000050c = 0x0;
    *(uint8_t*)0x60000000050b = 0x0;
    *(uint8_t*)0x60000000050a = 0x0;
    *(uint8_t*)0x600000000509 = 0x0;
    *(uint8_t*)0x600000000508 = 0x0;
    *(uint8_t*)0x600000000507 = 0x0;
    *(uint8_t*)0x600000000506 = 0x0;
    *(uint8_t*)0x600000000505 = 0x0;
    *(uint8_t*)0x600000000504 = 0x0;
    *(uint8_t*)0x600000000503 = 0x0;
    *(uint8_t*)0x600000000502 = 0x0;
    *(uint8_t*)0x600000000501 = 0x0;
    *(uint128_t*)0x600000000500 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000051f = 0x0;
    *(uint8_t*)0x60000000051e = 0x0;
    *(uint8_t*)0x60000000051d = 0x0;
    *(uint8_t*)0x60000000051c = 0x0;
    *(uint8_t*)0x60000000051b = 0x0;
    *(uint8_t*)0x60000000051a = 0x0;
    *(uint8_t*)0x600000000519 = 0x0;
    *(uint8_t*)0x600000000518 = 0x0;
    *(uint8_t*)0x600000000517 = 0x0;
    *(uint8_t*)0x600000000516 = 0x0;
    *(uint8_t*)0x600000000515 = 0x0;
    *(uint8_t*)0x600000000514 = 0x0;
    *(uint8_t*)0x600000000513 = 0x0;
    *(uint8_t*)0x600000000512 = 0x0;
    *(uint8_t*)0x600000000511 = 0x0;
    *(uint128_t*)0x600000000510 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000052f = 0x0;
    *(uint8_t*)0x60000000052e = 0x0;
    *(uint8_t*)0x60000000052d = 0x0;
    *(uint8_t*)0x60000000052c = 0x0;
    *(uint8_t*)0x60000000052b = 0x0;
    *(uint8_t*)0x60000000052a = 0x0;
    *(uint8_t*)0x600000000529 = 0x0;
    *(uint8_t*)0x600000000528 = 0x0;
    *(uint8_t*)0x600000000527 = 0x0;
    *(uint8_t*)0x600000000526 = 0x0;
    *(uint8_t*)0x600000000525 = 0x0;
    *(uint8_t*)0x600000000524 = 0x0;
    *(uint8_t*)0x600000000523 = 0x0;
    *(uint8_t*)0x600000000522 = 0x0;
    *(uint8_t*)0x600000000521 = 0x0;
    *(uint128_t*)0x600000000520 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t235;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000053f = 0x0;
    *(uint8_t*)0x60000000053e = 0x0;
    *(uint8_t*)0x60000000053d = 0x0;
    *(uint8_t*)0x60000000053c = 0x0;
    *(uint8_t*)0x60000000053b = 0x0;
    *(uint8_t*)0x60000000053a = 0x0;
    *(uint8_t*)0x600000000539 = 0x0;
    *(uint8_t*)0x600000000538 = 0x0;
    *(uint8_t*)0x600000000537 = 0x0;
    *(uint8_t*)0x600000000536 = 0x0;
    *(uint8_t*)0x600000000535 = 0x0;
    *(uint8_t*)0x600000000534 = 0x0;
    *(uint8_t*)0x600000000533 = 0x0;
    *(uint8_t*)0x600000000532 = 0x0;
    *(uint8_t*)0x600000000531 = 0x0;
    *(uint128_t*)0x600000000530 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000054f = 0x0;
    *(uint8_t*)0x60000000054e = 0x0;
    *(uint8_t*)0x60000000054d = 0x0;
    *(uint8_t*)0x60000000054c = 0x0;
    *(uint8_t*)0x60000000054b = 0x0;
    *(uint8_t*)0x60000000054a = 0x0;
    *(uint8_t*)0x600000000549 = 0x0;
    *(uint8_t*)0x600000000548 = 0x0;
    *(uint8_t*)0x600000000547 = 0x0;
    *(uint8_t*)0x600000000546 = 0x0;
    *(uint8_t*)0x600000000545 = 0x0;
    *(uint8_t*)0x600000000544 = 0x0;
    *(uint8_t*)0x600000000543 = 0x0;
    *(uint8_t*)0x600000000542 = 0x0;
    *(uint8_t*)0x600000000541 = 0x0;
    *(uint128_t*)0x600000000540 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000055f = 0x0;
    *(uint8_t*)0x60000000055e = 0x0;
    *(uint8_t*)0x60000000055d = 0x0;
    *(uint8_t*)0x60000000055c = 0x0;
    *(uint8_t*)0x60000000055b = 0x0;
    *(uint8_t*)0x60000000055a = 0x0;
    *(uint8_t*)0x600000000559 = 0x0;
    *(uint8_t*)0x600000000558 = 0x0;
    *(uint8_t*)0x600000000557 = 0x0;
    *(uint8_t*)0x600000000556 = 0x0;
    *(uint8_t*)0x600000000555 = 0x0;
    *(uint8_t*)0x600000000554 = 0x0;
    *(uint8_t*)0x600000000553 = 0x0;
    *(uint8_t*)0x600000000552 = 0x0;
    *(uint8_t*)0x600000000551 = 0x0;
    *(uint128_t*)0x600000000550 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000056f = 0x0;
    *(uint8_t*)0x60000000056e = 0x0;
    *(uint8_t*)0x60000000056d = 0x0;
    *(uint8_t*)0x60000000056c = 0x0;
    *(uint8_t*)0x60000000056b = 0x0;
    *(uint8_t*)0x60000000056a = 0x0;
    *(uint8_t*)0x600000000569 = 0x0;
    *(uint8_t*)0x600000000568 = 0x0;
    *(uint8_t*)0x600000000567 = 0x0;
    *(uint8_t*)0x600000000566 = 0x0;
    *(uint8_t*)0x600000000565 = 0x0;
    *(uint8_t*)0x600000000564 = 0x0;
    *(uint8_t*)0x600000000563 = 0x0;
    *(uint8_t*)0x600000000562 = 0x0;
    *(uint8_t*)0x600000000561 = 0x0;
    *(uint128_t*)0x600000000560 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000057f = 0x0;
    *(uint8_t*)0x60000000057e = 0x0;
    *(uint8_t*)0x60000000057d = 0x0;
    *(uint8_t*)0x60000000057c = 0x0;
    *(uint8_t*)0x60000000057b = 0x0;
    *(uint8_t*)0x60000000057a = 0x0;
    *(uint8_t*)0x600000000579 = 0x0;
    *(uint8_t*)0x600000000578 = 0x0;
    *(uint8_t*)0x600000000577 = 0x0;
    *(uint8_t*)0x600000000576 = 0x0;
    *(uint8_t*)0x600000000575 = 0x0;
    *(uint8_t*)0x600000000574 = 0x0;
    *(uint8_t*)0x600000000573 = 0x0;
    *(uint8_t*)0x600000000572 = 0x0;
    *(uint8_t*)0x600000000571 = 0x0;
    *(uint128_t*)0x600000000570 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000058f = 0x0;
    *(uint8_t*)0x60000000058e = 0x0;
    *(uint8_t*)0x60000000058d = 0x0;
    *(uint8_t*)0x60000000058c = 0x0;
    *(uint8_t*)0x60000000058b = 0x0;
    *(uint8_t*)0x60000000058a = 0x0;
    *(uint8_t*)0x600000000589 = 0x0;
    *(uint8_t*)0x600000000588 = 0x0;
    *(uint8_t*)0x600000000587 = 0x0;
    *(uint8_t*)0x600000000586 = 0x0;
    *(uint8_t*)0x600000000585 = 0x0;
    *(uint8_t*)0x600000000584 = 0x0;
    *(uint8_t*)0x600000000583 = 0x0;
    *(uint8_t*)0x600000000582 = 0x0;
    *(uint8_t*)0x600000000581 = 0x0;
    *(uint128_t*)0x600000000580 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000059f = 0x0;
    *(uint8_t*)0x60000000059e = 0x0;
    *(uint8_t*)0x60000000059d = 0x0;
    *(uint8_t*)0x60000000059c = 0x0;
    *(uint8_t*)0x60000000059b = 0x0;
    *(uint8_t*)0x60000000059a = 0x0;
    *(uint8_t*)0x600000000599 = 0x0;
    *(uint8_t*)0x600000000598 = 0x0;
    *(uint8_t*)0x600000000597 = 0x0;
    *(uint8_t*)0x600000000596 = 0x0;
    *(uint8_t*)0x600000000595 = 0x0;
    *(uint8_t*)0x600000000594 = 0x0;
    *(uint8_t*)0x600000000593 = 0x0;
    *(uint8_t*)0x600000000592 = 0x0;
    *(uint8_t*)0x600000000591 = 0x0;
    *(uint128_t*)0x600000000590 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000005af = 0x0;
    *(uint8_t*)0x6000000005ae = 0x0;
    *(uint8_t*)0x6000000005ad = 0x0;
    *(uint8_t*)0x6000000005ac = 0x0;
    *(uint8_t*)0x6000000005ab = 0x0;
    *(uint8_t*)0x6000000005aa = 0x0;
    *(uint8_t*)0x6000000005a9 = 0x0;
    *(uint8_t*)0x6000000005a8 = 0x0;
    *(uint8_t*)0x6000000005a7 = 0x0;
    *(uint8_t*)0x6000000005a6 = 0x0;
    *(uint8_t*)0x6000000005a5 = 0x0;
    *(uint8_t*)0x6000000005a4 = 0x0;
    *(uint8_t*)0x6000000005a3 = 0x0;
    *(uint8_t*)0x6000000005a2 = 0x0;
    *(uint8_t*)0x6000000005a1 = 0x0;
    *(uint128_t*)0x6000000005a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t238;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000005bf = 0x0;
    *(uint8_t*)0x6000000005be = 0x0;
    *(uint8_t*)0x6000000005bd = 0x0;
    *(uint8_t*)0x6000000005bc = 0x0;
    *(uint8_t*)0x6000000005bb = 0x0;
    *(uint8_t*)0x6000000005ba = 0x0;
    *(uint8_t*)0x6000000005b9 = 0x0;
    *(uint8_t*)0x6000000005b8 = 0x0;
    *(uint8_t*)0x6000000005b7 = 0x0;
    *(uint8_t*)0x6000000005b6 = 0x0;
    *(uint8_t*)0x6000000005b5 = 0x0;
    *(uint8_t*)0x6000000005b4 = 0x0;
    *(uint8_t*)0x6000000005b3 = 0x0;
    *(uint8_t*)0x6000000005b2 = 0x0;
    *(uint8_t*)0x6000000005b1 = 0x0;
    *(uint128_t*)0x6000000005b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000005cf = 0x0;
    *(uint8_t*)0x6000000005ce = 0x0;
    *(uint8_t*)0x6000000005cd = 0x0;
    *(uint8_t*)0x6000000005cc = 0x0;
    *(uint8_t*)0x6000000005cb = 0x0;
    *(uint8_t*)0x6000000005ca = 0x0;
    *(uint8_t*)0x6000000005c9 = 0x0;
    *(uint8_t*)0x6000000005c8 = 0x0;
    *(uint8_t*)0x6000000005c7 = 0x0;
    *(uint8_t*)0x6000000005c6 = 0x0;
    *(uint8_t*)0x6000000005c5 = 0x0;
    *(uint8_t*)0x6000000005c4 = 0x0;
    *(uint8_t*)0x6000000005c3 = 0x0;
    *(uint8_t*)0x6000000005c2 = 0x0;
    *(uint8_t*)0x6000000005c1 = 0x0;
    *(uint128_t*)0x6000000005c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000005df = 0x0;
    *(uint8_t*)0x6000000005de = 0x0;
    *(uint8_t*)0x6000000005dd = 0x0;
    *(uint8_t*)0x6000000005dc = 0x0;
    *(uint8_t*)0x6000000005db = 0x0;
    *(uint8_t*)0x6000000005da = 0x0;
    *(uint8_t*)0x6000000005d9 = 0x0;
    *(uint8_t*)0x6000000005d8 = 0x0;
    *(uint8_t*)0x6000000005d7 = 0x0;
    *(uint8_t*)0x6000000005d6 = 0x0;
    *(uint8_t*)0x6000000005d5 = 0x0;
    *(uint8_t*)0x6000000005d4 = 0x0;
    *(uint8_t*)0x6000000005d3 = 0x0;
    *(uint8_t*)0x6000000005d2 = 0x0;
    *(uint8_t*)0x6000000005d1 = 0x0;
    *(uint128_t*)0x6000000005d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000005ef = 0x0;
    *(uint8_t*)0x6000000005ee = 0x0;
    *(uint8_t*)0x6000000005ed = 0x0;
    *(uint8_t*)0x6000000005ec = 0x0;
    *(uint8_t*)0x6000000005eb = 0x0;
    *(uint8_t*)0x6000000005ea = 0x0;
    *(uint8_t*)0x6000000005e9 = 0x0;
    *(uint8_t*)0x6000000005e8 = 0x0;
    *(uint8_t*)0x6000000005e7 = 0x0;
    *(uint8_t*)0x6000000005e6 = 0x0;
    *(uint8_t*)0x6000000005e5 = 0x0;
    *(uint8_t*)0x6000000005e4 = 0x0;
    *(uint8_t*)0x6000000005e3 = 0x0;
    *(uint8_t*)0x6000000005e2 = 0x0;
    *(uint8_t*)0x6000000005e1 = 0x0;
    *(uint128_t*)0x6000000005e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000005ff = 0x0;
    *(uint8_t*)0x6000000005fe = 0x0;
    *(uint8_t*)0x6000000005fd = 0x0;
    *(uint8_t*)0x6000000005fc = 0x0;
    *(uint8_t*)0x6000000005fb = 0x0;
    *(uint8_t*)0x6000000005fa = 0x0;
    *(uint8_t*)0x6000000005f9 = 0x0;
    *(uint8_t*)0x6000000005f8 = 0x0;
    *(uint8_t*)0x6000000005f7 = 0x0;
    *(uint8_t*)0x6000000005f6 = 0x0;
    *(uint8_t*)0x6000000005f5 = 0x0;
    *(uint8_t*)0x6000000005f4 = 0x0;
    *(uint8_t*)0x6000000005f3 = 0x0;
    *(uint8_t*)0x6000000005f2 = 0x0;
    *(uint8_t*)0x6000000005f1 = 0x0;
    *(uint128_t*)0x6000000005f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000060f = 0x0;
    *(uint8_t*)0x60000000060e = 0x0;
    *(uint8_t*)0x60000000060d = 0x0;
    *(uint8_t*)0x60000000060c = 0x0;
    *(uint8_t*)0x60000000060b = 0x0;
    *(uint8_t*)0x60000000060a = 0x0;
    *(uint8_t*)0x600000000609 = 0x0;
    *(uint8_t*)0x600000000608 = 0x0;
    *(uint8_t*)0x600000000607 = 0x0;
    *(uint8_t*)0x600000000606 = 0x0;
    *(uint8_t*)0x600000000605 = 0x0;
    *(uint8_t*)0x600000000604 = 0x0;
    *(uint8_t*)0x600000000603 = 0x0;
    *(uint8_t*)0x600000000602 = 0x0;
    *(uint8_t*)0x600000000601 = 0x0;
    *(uint128_t*)0x600000000600 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000061f = 0x0;
    *(uint8_t*)0x60000000061e = 0x0;
    *(uint8_t*)0x60000000061d = 0x0;
    *(uint8_t*)0x60000000061c = 0x0;
    *(uint8_t*)0x60000000061b = 0x0;
    *(uint8_t*)0x60000000061a = 0x0;
    *(uint8_t*)0x600000000619 = 0x0;
    *(uint8_t*)0x600000000618 = 0x0;
    *(uint8_t*)0x600000000617 = 0x0;
    *(uint8_t*)0x600000000616 = 0x0;
    *(uint8_t*)0x600000000615 = 0x0;
    *(uint8_t*)0x600000000614 = 0x0;
    *(uint8_t*)0x600000000613 = 0x0;
    *(uint8_t*)0x600000000612 = 0x0;
    *(uint8_t*)0x600000000611 = 0x0;
    *(uint128_t*)0x600000000610 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000062f = 0x0;
    *(uint8_t*)0x60000000062e = 0x0;
    *(uint8_t*)0x60000000062d = 0x0;
    *(uint8_t*)0x60000000062c = 0x0;
    *(uint8_t*)0x60000000062b = 0x0;
    *(uint8_t*)0x60000000062a = 0x0;
    *(uint8_t*)0x600000000629 = 0x0;
    *(uint8_t*)0x600000000628 = 0x0;
    *(uint8_t*)0x600000000627 = 0x0;
    *(uint8_t*)0x600000000626 = 0x0;
    *(uint8_t*)0x600000000625 = 0x0;
    *(uint8_t*)0x600000000624 = 0x0;
    *(uint8_t*)0x600000000623 = 0x0;
    *(uint8_t*)0x600000000622 = 0x0;
    *(uint8_t*)0x600000000621 = 0x0;
    *(uint128_t*)0x600000000620 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t241;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000063f = 0x0;
    *(uint8_t*)0x60000000063e = 0x0;
    *(uint8_t*)0x60000000063d = 0x0;
    *(uint8_t*)0x60000000063c = 0x0;
    *(uint8_t*)0x60000000063b = 0x0;
    *(uint8_t*)0x60000000063a = 0x0;
    *(uint8_t*)0x600000000639 = 0x0;
    *(uint8_t*)0x600000000638 = 0x0;
    *(uint8_t*)0x600000000637 = 0x0;
    *(uint8_t*)0x600000000636 = 0x0;
    *(uint8_t*)0x600000000635 = 0x0;
    *(uint8_t*)0x600000000634 = 0x0;
    *(uint8_t*)0x600000000633 = 0x0;
    *(uint8_t*)0x600000000632 = 0x0;
    *(uint8_t*)0x600000000631 = 0x0;
    *(uint128_t*)0x600000000630 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000064f = 0x0;
    *(uint8_t*)0x60000000064e = 0x0;
    *(uint8_t*)0x60000000064d = 0x0;
    *(uint8_t*)0x60000000064c = 0x0;
    *(uint8_t*)0x60000000064b = 0x0;
    *(uint8_t*)0x60000000064a = 0x0;
    *(uint8_t*)0x600000000649 = 0x0;
    *(uint8_t*)0x600000000648 = 0x0;
    *(uint8_t*)0x600000000647 = 0x0;
    *(uint8_t*)0x600000000646 = 0x0;
    *(uint8_t*)0x600000000645 = 0x0;
    *(uint8_t*)0x600000000644 = 0x0;
    *(uint8_t*)0x600000000643 = 0x0;
    *(uint8_t*)0x600000000642 = 0x0;
    *(uint8_t*)0x600000000641 = 0x0;
    *(uint128_t*)0x600000000640 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000065f = 0x0;
    *(uint8_t*)0x60000000065e = 0x0;
    *(uint8_t*)0x60000000065d = 0x0;
    *(uint8_t*)0x60000000065c = 0x0;
    *(uint8_t*)0x60000000065b = 0x0;
    *(uint8_t*)0x60000000065a = 0x0;
    *(uint8_t*)0x600000000659 = 0x0;
    *(uint8_t*)0x600000000658 = 0x0;
    *(uint8_t*)0x600000000657 = 0x0;
    *(uint8_t*)0x600000000656 = 0x0;
    *(uint8_t*)0x600000000655 = 0x0;
    *(uint8_t*)0x600000000654 = 0x0;
    *(uint8_t*)0x600000000653 = 0x0;
    *(uint8_t*)0x600000000652 = 0x0;
    *(uint8_t*)0x600000000651 = 0x0;
    *(uint128_t*)0x600000000650 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000066f = 0x0;
    *(uint8_t*)0x60000000066e = 0x0;
    *(uint8_t*)0x60000000066d = 0x0;
    *(uint8_t*)0x60000000066c = 0x0;
    *(uint8_t*)0x60000000066b = 0x0;
    *(uint8_t*)0x60000000066a = 0x0;
    *(uint8_t*)0x600000000669 = 0x0;
    *(uint8_t*)0x600000000668 = 0x0;
    *(uint8_t*)0x600000000667 = 0x0;
    *(uint8_t*)0x600000000666 = 0x0;
    *(uint8_t*)0x600000000665 = 0x0;
    *(uint8_t*)0x600000000664 = 0x0;
    *(uint8_t*)0x600000000663 = 0x0;
    *(uint8_t*)0x600000000662 = 0x0;
    *(uint8_t*)0x600000000661 = 0x0;
    *(uint128_t*)0x600000000660 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000067f = 0x0;
    *(uint8_t*)0x60000000067e = 0x0;
    *(uint8_t*)0x60000000067d = 0x0;
    *(uint8_t*)0x60000000067c = 0x0;
    *(uint8_t*)0x60000000067b = 0x0;
    *(uint8_t*)0x60000000067a = 0x0;
    *(uint8_t*)0x600000000679 = 0x0;
    *(uint8_t*)0x600000000678 = 0x0;
    *(uint8_t*)0x600000000677 = 0x0;
    *(uint8_t*)0x600000000676 = 0x0;
    *(uint8_t*)0x600000000675 = 0x0;
    *(uint8_t*)0x600000000674 = 0x0;
    *(uint8_t*)0x600000000673 = 0x0;
    *(uint8_t*)0x600000000672 = 0x0;
    *(uint8_t*)0x600000000671 = 0x0;
    *(uint128_t*)0x600000000670 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000068f = 0x0;
    *(uint8_t*)0x60000000068e = 0x0;
    *(uint8_t*)0x60000000068d = 0x0;
    *(uint8_t*)0x60000000068c = 0x0;
    *(uint8_t*)0x60000000068b = 0x0;
    *(uint8_t*)0x60000000068a = 0x0;
    *(uint8_t*)0x600000000689 = 0x0;
    *(uint8_t*)0x600000000688 = 0x0;
    *(uint8_t*)0x600000000687 = 0x0;
    *(uint8_t*)0x600000000686 = 0x0;
    *(uint8_t*)0x600000000685 = 0x0;
    *(uint8_t*)0x600000000684 = 0x0;
    *(uint8_t*)0x600000000683 = 0x0;
    *(uint8_t*)0x600000000682 = 0x0;
    *(uint8_t*)0x600000000681 = 0x0;
    *(uint128_t*)0x600000000680 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000069f = 0x0;
    *(uint8_t*)0x60000000069e = 0x0;
    *(uint8_t*)0x60000000069d = 0x0;
    *(uint8_t*)0x60000000069c = 0x0;
    *(uint8_t*)0x60000000069b = 0x0;
    *(uint8_t*)0x60000000069a = 0x0;
    *(uint8_t*)0x600000000699 = 0x0;
    *(uint8_t*)0x600000000698 = 0x0;
    *(uint8_t*)0x600000000697 = 0x0;
    *(uint8_t*)0x600000000696 = 0x0;
    *(uint8_t*)0x600000000695 = 0x0;
    *(uint8_t*)0x600000000694 = 0x0;
    *(uint8_t*)0x600000000693 = 0x0;
    *(uint8_t*)0x600000000692 = 0x0;
    *(uint8_t*)0x600000000691 = 0x0;
    *(uint128_t*)0x600000000690 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000006af = 0x0;
    *(uint8_t*)0x6000000006ae = 0x0;
    *(uint8_t*)0x6000000006ad = 0x0;
    *(uint8_t*)0x6000000006ac = 0x0;
    *(uint8_t*)0x6000000006ab = 0x0;
    *(uint8_t*)0x6000000006aa = 0x0;
    *(uint8_t*)0x6000000006a9 = 0x0;
    *(uint8_t*)0x6000000006a8 = 0x0;
    *(uint8_t*)0x6000000006a7 = 0x0;
    *(uint8_t*)0x6000000006a6 = 0x0;
    *(uint8_t*)0x6000000006a5 = 0x0;
    *(uint8_t*)0x6000000006a4 = 0x0;
    *(uint8_t*)0x6000000006a3 = 0x0;
    *(uint8_t*)0x6000000006a2 = 0x0;
    *(uint8_t*)0x6000000006a1 = 0x0;
    *(uint128_t*)0x6000000006a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t244;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000006bf = 0x0;
    *(uint8_t*)0x6000000006be = 0x0;
    *(uint8_t*)0x6000000006bd = 0x0;
    *(uint8_t*)0x6000000006bc = 0x0;
    *(uint8_t*)0x6000000006bb = 0x0;
    *(uint8_t*)0x6000000006ba = 0x0;
    *(uint8_t*)0x6000000006b9 = 0x0;
    *(uint8_t*)0x6000000006b8 = 0x0;
    *(uint8_t*)0x6000000006b7 = 0x0;
    *(uint8_t*)0x6000000006b6 = 0x0;
    *(uint8_t*)0x6000000006b5 = 0x0;
    *(uint8_t*)0x6000000006b4 = 0x0;
    *(uint8_t*)0x6000000006b3 = 0x0;
    *(uint8_t*)0x6000000006b2 = 0x0;
    *(uint8_t*)0x6000000006b1 = 0x0;
    *(uint128_t*)0x6000000006b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000006cf = 0x0;
    *(uint8_t*)0x6000000006ce = 0x0;
    *(uint8_t*)0x6000000006cd = 0x0;
    *(uint8_t*)0x6000000006cc = 0x0;
    *(uint8_t*)0x6000000006cb = 0x0;
    *(uint8_t*)0x6000000006ca = 0x0;
    *(uint8_t*)0x6000000006c9 = 0x0;
    *(uint8_t*)0x6000000006c8 = 0x0;
    *(uint8_t*)0x6000000006c7 = 0x0;
    *(uint8_t*)0x6000000006c6 = 0x0;
    *(uint8_t*)0x6000000006c5 = 0x0;
    *(uint8_t*)0x6000000006c4 = 0x0;
    *(uint8_t*)0x6000000006c3 = 0x0;
    *(uint8_t*)0x6000000006c2 = 0x0;
    *(uint8_t*)0x6000000006c1 = 0x0;
    *(uint128_t*)0x6000000006c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000006df = 0x0;
    *(uint8_t*)0x6000000006de = 0x0;
    *(uint8_t*)0x6000000006dd = 0x0;
    *(uint8_t*)0x6000000006dc = 0x0;
    *(uint8_t*)0x6000000006db = 0x0;
    *(uint8_t*)0x6000000006da = 0x0;
    *(uint8_t*)0x6000000006d9 = 0x0;
    *(uint8_t*)0x6000000006d8 = 0x0;
    *(uint8_t*)0x6000000006d7 = 0x0;
    *(uint8_t*)0x6000000006d6 = 0x0;
    *(uint8_t*)0x6000000006d5 = 0x0;
    *(uint8_t*)0x6000000006d4 = 0x0;
    *(uint8_t*)0x6000000006d3 = 0x0;
    *(uint8_t*)0x6000000006d2 = 0x0;
    *(uint8_t*)0x6000000006d1 = 0x0;
    *(uint128_t*)0x6000000006d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000006ef = 0x0;
    *(uint8_t*)0x6000000006ee = 0x0;
    *(uint8_t*)0x6000000006ed = 0x0;
    *(uint8_t*)0x6000000006ec = 0x0;
    *(uint8_t*)0x6000000006eb = 0x0;
    *(uint8_t*)0x6000000006ea = 0x0;
    *(uint8_t*)0x6000000006e9 = 0x0;
    *(uint8_t*)0x6000000006e8 = 0x0;
    *(uint8_t*)0x6000000006e7 = 0x0;
    *(uint8_t*)0x6000000006e6 = 0x0;
    *(uint8_t*)0x6000000006e5 = 0x0;
    *(uint8_t*)0x6000000006e4 = 0x0;
    *(uint8_t*)0x6000000006e3 = 0x0;
    *(uint8_t*)0x6000000006e2 = 0x0;
    *(uint8_t*)0x6000000006e1 = 0x0;
    *(uint128_t*)0x6000000006e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000006ff = 0x0;
    *(uint8_t*)0x6000000006fe = 0x0;
    *(uint8_t*)0x6000000006fd = 0x0;
    *(uint8_t*)0x6000000006fc = 0x0;
    *(uint8_t*)0x6000000006fb = 0x0;
    *(uint8_t*)0x6000000006fa = 0x0;
    *(uint8_t*)0x6000000006f9 = 0x0;
    *(uint8_t*)0x6000000006f8 = 0x0;
    *(uint8_t*)0x6000000006f7 = 0x0;
    *(uint8_t*)0x6000000006f6 = 0x0;
    *(uint8_t*)0x6000000006f5 = 0x0;
    *(uint8_t*)0x6000000006f4 = 0x0;
    *(uint8_t*)0x6000000006f3 = 0x0;
    *(uint8_t*)0x6000000006f2 = 0x0;
    *(uint8_t*)0x6000000006f1 = 0x0;
    *(uint128_t*)0x6000000006f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000070f = 0x0;
    *(uint8_t*)0x60000000070e = 0x0;
    *(uint8_t*)0x60000000070d = 0x0;
    *(uint8_t*)0x60000000070c = 0x0;
    *(uint8_t*)0x60000000070b = 0x0;
    *(uint8_t*)0x60000000070a = 0x0;
    *(uint8_t*)0x600000000709 = 0x0;
    *(uint8_t*)0x600000000708 = 0x0;
    *(uint8_t*)0x600000000707 = 0x0;
    *(uint8_t*)0x600000000706 = 0x0;
    *(uint8_t*)0x600000000705 = 0x0;
    *(uint8_t*)0x600000000704 = 0x0;
    *(uint8_t*)0x600000000703 = 0x0;
    *(uint8_t*)0x600000000702 = 0x0;
    *(uint8_t*)0x600000000701 = 0x0;
    *(uint128_t*)0x600000000700 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000071f = 0x0;
    *(uint8_t*)0x60000000071e = 0x0;
    *(uint8_t*)0x60000000071d = 0x0;
    *(uint8_t*)0x60000000071c = 0x0;
    *(uint8_t*)0x60000000071b = 0x0;
    *(uint8_t*)0x60000000071a = 0x0;
    *(uint8_t*)0x600000000719 = 0x0;
    *(uint8_t*)0x600000000718 = 0x0;
    *(uint8_t*)0x600000000717 = 0x0;
    *(uint8_t*)0x600000000716 = 0x0;
    *(uint8_t*)0x600000000715 = 0x0;
    *(uint8_t*)0x600000000714 = 0x0;
    *(uint8_t*)0x600000000713 = 0x0;
    *(uint8_t*)0x600000000712 = 0x0;
    *(uint8_t*)0x600000000711 = 0x0;
    *(uint128_t*)0x600000000710 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000072f = 0x0;
    *(uint8_t*)0x60000000072e = 0x0;
    *(uint8_t*)0x60000000072d = 0x0;
    *(uint8_t*)0x60000000072c = 0x0;
    *(uint8_t*)0x60000000072b = 0x0;
    *(uint8_t*)0x60000000072a = 0x0;
    *(uint8_t*)0x600000000729 = 0x0;
    *(uint8_t*)0x600000000728 = 0x0;
    *(uint8_t*)0x600000000727 = 0x0;
    *(uint8_t*)0x600000000726 = 0x0;
    *(uint8_t*)0x600000000725 = 0x0;
    *(uint8_t*)0x600000000724 = 0x0;
    *(uint8_t*)0x600000000723 = 0x0;
    *(uint8_t*)0x600000000722 = 0x0;
    *(uint8_t*)0x600000000721 = 0x0;
    *(uint128_t*)0x600000000720 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t247;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000073f = 0x0;
    *(uint8_t*)0x60000000073e = 0x0;
    *(uint8_t*)0x60000000073d = 0x0;
    *(uint8_t*)0x60000000073c = 0x0;
    *(uint8_t*)0x60000000073b = 0x0;
    *(uint8_t*)0x60000000073a = 0x0;
    *(uint8_t*)0x600000000739 = 0x0;
    *(uint8_t*)0x600000000738 = 0x0;
    *(uint8_t*)0x600000000737 = 0x0;
    *(uint8_t*)0x600000000736 = 0x0;
    *(uint8_t*)0x600000000735 = 0x0;
    *(uint8_t*)0x600000000734 = 0x0;
    *(uint8_t*)0x600000000733 = 0x0;
    *(uint8_t*)0x600000000732 = 0x0;
    *(uint8_t*)0x600000000731 = 0x0;
    *(uint128_t*)0x600000000730 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000074f = 0x0;
    *(uint8_t*)0x60000000074e = 0x0;
    *(uint8_t*)0x60000000074d = 0x0;
    *(uint8_t*)0x60000000074c = 0x0;
    *(uint8_t*)0x60000000074b = 0x0;
    *(uint8_t*)0x60000000074a = 0x0;
    *(uint8_t*)0x600000000749 = 0x0;
    *(uint8_t*)0x600000000748 = 0x0;
    *(uint8_t*)0x600000000747 = 0x0;
    *(uint8_t*)0x600000000746 = 0x0;
    *(uint8_t*)0x600000000745 = 0x0;
    *(uint8_t*)0x600000000744 = 0x0;
    *(uint8_t*)0x600000000743 = 0x0;
    *(uint8_t*)0x600000000742 = 0x0;
    *(uint8_t*)0x600000000741 = 0x0;
    *(uint128_t*)0x600000000740 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000075f = 0x0;
    *(uint8_t*)0x60000000075e = 0x0;
    *(uint8_t*)0x60000000075d = 0x0;
    *(uint8_t*)0x60000000075c = 0x0;
    *(uint8_t*)0x60000000075b = 0x0;
    *(uint8_t*)0x60000000075a = 0x0;
    *(uint8_t*)0x600000000759 = 0x0;
    *(uint8_t*)0x600000000758 = 0x0;
    *(uint8_t*)0x600000000757 = 0x0;
    *(uint8_t*)0x600000000756 = 0x0;
    *(uint8_t*)0x600000000755 = 0x0;
    *(uint8_t*)0x600000000754 = 0x0;
    *(uint8_t*)0x600000000753 = 0x0;
    *(uint8_t*)0x600000000752 = 0x0;
    *(uint8_t*)0x600000000751 = 0x0;
    *(uint128_t*)0x600000000750 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000076f = 0x0;
    *(uint8_t*)0x60000000076e = 0x0;
    *(uint8_t*)0x60000000076d = 0x0;
    *(uint8_t*)0x60000000076c = 0x0;
    *(uint8_t*)0x60000000076b = 0x0;
    *(uint8_t*)0x60000000076a = 0x0;
    *(uint8_t*)0x600000000769 = 0x0;
    *(uint8_t*)0x600000000768 = 0x0;
    *(uint8_t*)0x600000000767 = 0x0;
    *(uint8_t*)0x600000000766 = 0x0;
    *(uint8_t*)0x600000000765 = 0x0;
    *(uint8_t*)0x600000000764 = 0x0;
    *(uint8_t*)0x600000000763 = 0x0;
    *(uint8_t*)0x600000000762 = 0x0;
    *(uint8_t*)0x600000000761 = 0x0;
    *(uint128_t*)0x600000000760 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000077f = 0x0;
    *(uint8_t*)0x60000000077e = 0x0;
    *(uint8_t*)0x60000000077d = 0x0;
    *(uint8_t*)0x60000000077c = 0x0;
    *(uint8_t*)0x60000000077b = 0x0;
    *(uint8_t*)0x60000000077a = 0x0;
    *(uint8_t*)0x600000000779 = 0x0;
    *(uint8_t*)0x600000000778 = 0x0;
    *(uint8_t*)0x600000000777 = 0x0;
    *(uint8_t*)0x600000000776 = 0x0;
    *(uint8_t*)0x600000000775 = 0x0;
    *(uint8_t*)0x600000000774 = 0x0;
    *(uint8_t*)0x600000000773 = 0x0;
    *(uint8_t*)0x600000000772 = 0x0;
    *(uint8_t*)0x600000000771 = 0x0;
    *(uint128_t*)0x600000000770 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000078f = 0x0;
    *(uint8_t*)0x60000000078e = 0x0;
    *(uint8_t*)0x60000000078d = 0x0;
    *(uint8_t*)0x60000000078c = 0x0;
    *(uint8_t*)0x60000000078b = 0x0;
    *(uint8_t*)0x60000000078a = 0x0;
    *(uint8_t*)0x600000000789 = 0x0;
    *(uint8_t*)0x600000000788 = 0x0;
    *(uint8_t*)0x600000000787 = 0x0;
    *(uint8_t*)0x600000000786 = 0x0;
    *(uint8_t*)0x600000000785 = 0x0;
    *(uint8_t*)0x600000000784 = 0x0;
    *(uint8_t*)0x600000000783 = 0x0;
    *(uint8_t*)0x600000000782 = 0x0;
    *(uint8_t*)0x600000000781 = 0x0;
    *(uint128_t*)0x600000000780 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000079f = 0x0;
    *(uint8_t*)0x60000000079e = 0x0;
    *(uint8_t*)0x60000000079d = 0x0;
    *(uint8_t*)0x60000000079c = 0x0;
    *(uint8_t*)0x60000000079b = 0x0;
    *(uint8_t*)0x60000000079a = 0x0;
    *(uint8_t*)0x600000000799 = 0x0;
    *(uint8_t*)0x600000000798 = 0x0;
    *(uint8_t*)0x600000000797 = 0x0;
    *(uint8_t*)0x600000000796 = 0x0;
    *(uint8_t*)0x600000000795 = 0x0;
    *(uint8_t*)0x600000000794 = 0x0;
    *(uint8_t*)0x600000000793 = 0x0;
    *(uint8_t*)0x600000000792 = 0x0;
    *(uint8_t*)0x600000000791 = 0x0;
    *(uint128_t*)0x600000000790 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000007af = 0x0;
    *(uint8_t*)0x6000000007ae = 0x0;
    *(uint8_t*)0x6000000007ad = 0x0;
    *(uint8_t*)0x6000000007ac = 0x0;
    *(uint8_t*)0x6000000007ab = 0x0;
    *(uint8_t*)0x6000000007aa = 0x0;
    *(uint8_t*)0x6000000007a9 = 0x0;
    *(uint8_t*)0x6000000007a8 = 0x0;
    *(uint8_t*)0x6000000007a7 = 0x0;
    *(uint8_t*)0x6000000007a6 = 0x0;
    *(uint8_t*)0x6000000007a5 = 0x0;
    *(uint8_t*)0x6000000007a4 = 0x0;
    *(uint8_t*)0x6000000007a3 = 0x0;
    *(uint8_t*)0x6000000007a2 = 0x0;
    *(uint8_t*)0x6000000007a1 = 0x0;
    *(uint128_t*)0x6000000007a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000007bf = 0x0;
    *(uint8_t*)0x6000000007be = 0x0;
    *(uint8_t*)0x6000000007bd = 0x0;
    *(uint8_t*)0x6000000007bc = 0x0;
    *(uint8_t*)0x6000000007bb = 0x0;
    *(uint8_t*)0x6000000007ba = 0x0;
    *(uint8_t*)0x6000000007b9 = 0x0;
    *(uint8_t*)0x6000000007b8 = 0x0;
    *(uint8_t*)0x6000000007b7 = 0x0;
    *(uint8_t*)0x6000000007b6 = 0x0;
    *(uint8_t*)0x6000000007b5 = 0x0;
    *(uint8_t*)0x6000000007b4 = 0x0;
    *(uint8_t*)0x6000000007b3 = 0x0;
    *(uint8_t*)0x6000000007b2 = 0x0;
    *(uint8_t*)0x6000000007b1 = 0x0;
    *(uint128_t*)0x6000000007b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000007cf = 0x0;
    *(uint8_t*)0x6000000007ce = 0x0;
    *(uint8_t*)0x6000000007cd = 0x0;
    *(uint8_t*)0x6000000007cc = 0x0;
    *(uint8_t*)0x6000000007cb = 0x0;
    *(uint8_t*)0x6000000007ca = 0x0;
    *(uint8_t*)0x6000000007c9 = 0x0;
    *(uint8_t*)0x6000000007c8 = 0x0;
    *(uint8_t*)0x6000000007c7 = 0x0;
    *(uint8_t*)0x6000000007c6 = 0x0;
    *(uint8_t*)0x6000000007c5 = 0x0;
    *(uint8_t*)0x6000000007c4 = 0x0;
    *(uint8_t*)0x6000000007c3 = 0x0;
    *(uint8_t*)0x6000000007c2 = 0x0;
    *(uint8_t*)0x6000000007c1 = 0x0;
    *(uint128_t*)0x6000000007c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000007df = 0x0;
    *(uint8_t*)0x6000000007de = 0x0;
    *(uint8_t*)0x6000000007dd = 0x0;
    *(uint8_t*)0x6000000007dc = 0x0;
    *(uint8_t*)0x6000000007db = 0x0;
    *(uint8_t*)0x6000000007da = 0x0;
    *(uint8_t*)0x6000000007d9 = 0x0;
    *(uint8_t*)0x6000000007d8 = 0x0;
    *(uint8_t*)0x6000000007d7 = 0x0;
    *(uint8_t*)0x6000000007d6 = 0x0;
    *(uint8_t*)0x6000000007d5 = 0x0;
    *(uint8_t*)0x6000000007d4 = 0x0;
    *(uint8_t*)0x6000000007d3 = 0x0;
    *(uint8_t*)0x6000000007d2 = 0x0;
    *(uint8_t*)0x6000000007d1 = 0x0;
    *(uint128_t*)0x6000000007d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000007ef = 0x0;
    *(uint8_t*)0x6000000007ee = 0x0;
    *(uint8_t*)0x6000000007ed = 0x0;
    *(uint8_t*)0x6000000007ec = 0x0;
    *(uint8_t*)0x6000000007eb = 0x0;
    *(uint8_t*)0x6000000007ea = 0x0;
    *(uint8_t*)0x6000000007e9 = 0x0;
    *(uint8_t*)0x6000000007e8 = 0x0;
    *(uint8_t*)0x6000000007e7 = 0x0;
    *(uint8_t*)0x6000000007e6 = 0x0;
    *(uint8_t*)0x6000000007e5 = 0x0;
    *(uint8_t*)0x6000000007e4 = 0x0;
    *(uint8_t*)0x6000000007e3 = 0x0;
    *(uint8_t*)0x6000000007e2 = 0x0;
    *(uint8_t*)0x6000000007e1 = 0x0;
    *(uint128_t*)0x6000000007e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000007ff = 0x0;
    *(uint8_t*)0x6000000007fe = 0x0;
    *(uint8_t*)0x6000000007fd = 0x0;
    *(uint8_t*)0x6000000007fc = 0x0;
    *(uint8_t*)0x6000000007fb = 0x0;
    *(uint8_t*)0x6000000007fa = 0x0;
    *(uint8_t*)0x6000000007f9 = 0x0;
    *(uint8_t*)0x6000000007f8 = 0x0;
    *(uint8_t*)0x6000000007f7 = 0x0;
    *(uint8_t*)0x6000000007f6 = 0x0;
    *(uint8_t*)0x6000000007f5 = 0x0;
    *(uint8_t*)0x6000000007f4 = 0x0;
    *(uint8_t*)0x6000000007f3 = 0x0;
    *(uint8_t*)0x6000000007f2 = 0x0;
    *(uint8_t*)0x6000000007f1 = 0x0;
    *(uint128_t*)0x6000000007f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000080f = 0x0;
    *(uint8_t*)0x60000000080e = 0x0;
    *(uint8_t*)0x60000000080d = 0x0;
    *(uint8_t*)0x60000000080c = 0x0;
    *(uint8_t*)0x60000000080b = 0x0;
    *(uint8_t*)0x60000000080a = 0x0;
    *(uint8_t*)0x600000000809 = 0x0;
    *(uint8_t*)0x600000000808 = 0x0;
    *(uint8_t*)0x600000000807 = 0x0;
    *(uint8_t*)0x600000000806 = 0x0;
    *(uint8_t*)0x600000000805 = 0x0;
    *(uint8_t*)0x600000000804 = 0x0;
    *(uint8_t*)0x600000000803 = 0x0;
    *(uint8_t*)0x600000000802 = 0x0;
    *(uint8_t*)0x600000000801 = 0x0;
    *(uint128_t*)0x600000000800 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000081f = 0x0;
    *(uint8_t*)0x60000000081e = 0x0;
    *(uint8_t*)0x60000000081d = 0x0;
    *(uint8_t*)0x60000000081c = 0x0;
    *(uint8_t*)0x60000000081b = 0x0;
    *(uint8_t*)0x60000000081a = 0x0;
    *(uint8_t*)0x600000000819 = 0x0;
    *(uint8_t*)0x600000000818 = 0x0;
    *(uint8_t*)0x600000000817 = 0x0;
    *(uint8_t*)0x600000000816 = 0x0;
    *(uint8_t*)0x600000000815 = 0x0;
    *(uint8_t*)0x600000000814 = 0x0;
    *(uint8_t*)0x600000000813 = 0x0;
    *(uint8_t*)0x600000000812 = 0x0;
    *(uint8_t*)0x600000000811 = 0x0;
    *(uint128_t*)0x600000000810 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000082f = 0x0;
    *(uint8_t*)0x60000000082e = 0x0;
    *(uint8_t*)0x60000000082d = 0x0;
    *(uint8_t*)0x60000000082c = 0x0;
    *(uint8_t*)0x60000000082b = 0x0;
    *(uint8_t*)0x60000000082a = 0x0;
    *(uint8_t*)0x600000000829 = 0x0;
    *(uint8_t*)0x600000000828 = 0x0;
    *(uint8_t*)0x600000000827 = 0x0;
    *(uint8_t*)0x600000000826 = 0x0;
    *(uint8_t*)0x600000000825 = 0x0;
    *(uint8_t*)0x600000000824 = 0x0;
    *(uint8_t*)0x600000000823 = 0x0;
    *(uint8_t*)0x600000000822 = 0x0;
    *(uint8_t*)0x600000000821 = 0x0;
    *(uint128_t*)0x600000000820 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t253;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000083f = 0x0;
    *(uint8_t*)0x60000000083e = 0x0;
    *(uint8_t*)0x60000000083d = 0x0;
    *(uint8_t*)0x60000000083c = 0x0;
    *(uint8_t*)0x60000000083b = 0x0;
    *(uint8_t*)0x60000000083a = 0x0;
    *(uint8_t*)0x600000000839 = 0x0;
    *(uint8_t*)0x600000000838 = 0x0;
    *(uint8_t*)0x600000000837 = 0x0;
    *(uint8_t*)0x600000000836 = 0x0;
    *(uint8_t*)0x600000000835 = 0x0;
    *(uint8_t*)0x600000000834 = 0x0;
    *(uint8_t*)0x600000000833 = 0x0;
    *(uint8_t*)0x600000000832 = 0x0;
    *(uint8_t*)0x600000000831 = 0x0;
    *(uint128_t*)0x600000000830 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000084f = 0x0;
    *(uint8_t*)0x60000000084e = 0x0;
    *(uint8_t*)0x60000000084d = 0x0;
    *(uint8_t*)0x60000000084c = 0x0;
    *(uint8_t*)0x60000000084b = 0x0;
    *(uint8_t*)0x60000000084a = 0x0;
    *(uint8_t*)0x600000000849 = 0x0;
    *(uint8_t*)0x600000000848 = 0x0;
    *(uint8_t*)0x600000000847 = 0x0;
    *(uint8_t*)0x600000000846 = 0x0;
    *(uint8_t*)0x600000000845 = 0x0;
    *(uint8_t*)0x600000000844 = 0x0;
    *(uint8_t*)0x600000000843 = 0x0;
    *(uint8_t*)0x600000000842 = 0x0;
    *(uint8_t*)0x600000000841 = 0x0;
    *(uint128_t*)0x600000000840 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000085f = 0x0;
    *(uint8_t*)0x60000000085e = 0x0;
    *(uint8_t*)0x60000000085d = 0x0;
    *(uint8_t*)0x60000000085c = 0x0;
    *(uint8_t*)0x60000000085b = 0x0;
    *(uint8_t*)0x60000000085a = 0x0;
    *(uint8_t*)0x600000000859 = 0x0;
    *(uint8_t*)0x600000000858 = 0x0;
    *(uint8_t*)0x600000000857 = 0x0;
    *(uint8_t*)0x600000000856 = 0x0;
    *(uint8_t*)0x600000000855 = 0x0;
    *(uint8_t*)0x600000000854 = 0x0;
    *(uint8_t*)0x600000000853 = 0x0;
    *(uint8_t*)0x600000000852 = 0x0;
    *(uint8_t*)0x600000000851 = 0x0;
    *(uint128_t*)0x600000000850 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000086f = 0x0;
    *(uint8_t*)0x60000000086e = 0x0;
    *(uint8_t*)0x60000000086d = 0x0;
    *(uint8_t*)0x60000000086c = 0x0;
    *(uint8_t*)0x60000000086b = 0x0;
    *(uint8_t*)0x60000000086a = 0x0;
    *(uint8_t*)0x600000000869 = 0x0;
    *(uint8_t*)0x600000000868 = 0x0;
    *(uint8_t*)0x600000000867 = 0x0;
    *(uint8_t*)0x600000000866 = 0x0;
    *(uint8_t*)0x600000000865 = 0x0;
    *(uint8_t*)0x600000000864 = 0x0;
    *(uint8_t*)0x600000000863 = 0x0;
    *(uint8_t*)0x600000000862 = 0x0;
    *(uint8_t*)0x600000000861 = 0x0;
    *(uint128_t*)0x600000000860 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000087f = 0x0;
    *(uint8_t*)0x60000000087e = 0x0;
    *(uint8_t*)0x60000000087d = 0x0;
    *(uint8_t*)0x60000000087c = 0x0;
    *(uint8_t*)0x60000000087b = 0x0;
    *(uint8_t*)0x60000000087a = 0x0;
    *(uint8_t*)0x600000000879 = 0x0;
    *(uint8_t*)0x600000000878 = 0x0;
    *(uint8_t*)0x600000000877 = 0x0;
    *(uint8_t*)0x600000000876 = 0x0;
    *(uint8_t*)0x600000000875 = 0x0;
    *(uint8_t*)0x600000000874 = 0x0;
    *(uint8_t*)0x600000000873 = 0x0;
    *(uint8_t*)0x600000000872 = 0x0;
    *(uint8_t*)0x600000000871 = 0x0;
    *(uint128_t*)0x600000000870 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000088f = 0x0;
    *(uint8_t*)0x60000000088e = 0x0;
    *(uint8_t*)0x60000000088d = 0x0;
    *(uint8_t*)0x60000000088c = 0x0;
    *(uint8_t*)0x60000000088b = 0x0;
    *(uint8_t*)0x60000000088a = 0x0;
    *(uint8_t*)0x600000000889 = 0x0;
    *(uint8_t*)0x600000000888 = 0x0;
    *(uint8_t*)0x600000000887 = 0x0;
    *(uint8_t*)0x600000000886 = 0x0;
    *(uint8_t*)0x600000000885 = 0x0;
    *(uint8_t*)0x600000000884 = 0x0;
    *(uint8_t*)0x600000000883 = 0x0;
    *(uint8_t*)0x600000000882 = 0x0;
    *(uint8_t*)0x600000000881 = 0x0;
    *(uint128_t*)0x600000000880 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000089f = 0x0;
    *(uint8_t*)0x60000000089e = 0x0;
    *(uint8_t*)0x60000000089d = 0x0;
    *(uint8_t*)0x60000000089c = 0x0;
    *(uint8_t*)0x60000000089b = 0x0;
    *(uint8_t*)0x60000000089a = 0x0;
    *(uint8_t*)0x600000000899 = 0x0;
    *(uint8_t*)0x600000000898 = 0x0;
    *(uint8_t*)0x600000000897 = 0x0;
    *(uint8_t*)0x600000000896 = 0x0;
    *(uint8_t*)0x600000000895 = 0x0;
    *(uint8_t*)0x600000000894 = 0x0;
    *(uint8_t*)0x600000000893 = 0x0;
    *(uint8_t*)0x600000000892 = 0x0;
    *(uint8_t*)0x600000000891 = 0x0;
    *(uint128_t*)0x600000000890 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000008af = 0x0;
    *(uint8_t*)0x6000000008ae = 0x0;
    *(uint8_t*)0x6000000008ad = 0x0;
    *(uint8_t*)0x6000000008ac = 0x0;
    *(uint8_t*)0x6000000008ab = 0x0;
    *(uint8_t*)0x6000000008aa = 0x0;
    *(uint8_t*)0x6000000008a9 = 0x0;
    *(uint8_t*)0x6000000008a8 = 0x0;
    *(uint8_t*)0x6000000008a7 = 0x0;
    *(uint8_t*)0x6000000008a6 = 0x0;
    *(uint8_t*)0x6000000008a5 = 0x0;
    *(uint8_t*)0x6000000008a4 = 0x0;
    *(uint8_t*)0x6000000008a3 = 0x0;
    *(uint8_t*)0x6000000008a2 = 0x0;
    *(uint8_t*)0x6000000008a1 = 0x0;
    *(uint128_t*)0x6000000008a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t256;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000008bf = 0x0;
    *(uint8_t*)0x6000000008be = 0x0;
    *(uint8_t*)0x6000000008bd = 0x0;
    *(uint8_t*)0x6000000008bc = 0x0;
    *(uint8_t*)0x6000000008bb = 0x0;
    *(uint8_t*)0x6000000008ba = 0x0;
    *(uint8_t*)0x6000000008b9 = 0x0;
    *(uint8_t*)0x6000000008b8 = 0x0;
    *(uint8_t*)0x6000000008b7 = 0x0;
    *(uint8_t*)0x6000000008b6 = 0x0;
    *(uint8_t*)0x6000000008b5 = 0x0;
    *(uint8_t*)0x6000000008b4 = 0x0;
    *(uint8_t*)0x6000000008b3 = 0x0;
    *(uint8_t*)0x6000000008b2 = 0x0;
    *(uint8_t*)0x6000000008b1 = 0x0;
    *(uint128_t*)0x6000000008b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000008cf = 0x0;
    *(uint8_t*)0x6000000008ce = 0x0;
    *(uint8_t*)0x6000000008cd = 0x0;
    *(uint8_t*)0x6000000008cc = 0x0;
    *(uint8_t*)0x6000000008cb = 0x0;
    *(uint8_t*)0x6000000008ca = 0x0;
    *(uint8_t*)0x6000000008c9 = 0x0;
    *(uint8_t*)0x6000000008c8 = 0x0;
    *(uint8_t*)0x6000000008c7 = 0x0;
    *(uint8_t*)0x6000000008c6 = 0x0;
    *(uint8_t*)0x6000000008c5 = 0x0;
    *(uint8_t*)0x6000000008c4 = 0x0;
    *(uint8_t*)0x6000000008c3 = 0x0;
    *(uint8_t*)0x6000000008c2 = 0x0;
    *(uint8_t*)0x6000000008c1 = 0x0;
    *(uint128_t*)0x6000000008c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000008df = 0x0;
    *(uint8_t*)0x6000000008de = 0x0;
    *(uint8_t*)0x6000000008dd = 0x0;
    *(uint8_t*)0x6000000008dc = 0x0;
    *(uint8_t*)0x6000000008db = 0x0;
    *(uint8_t*)0x6000000008da = 0x0;
    *(uint8_t*)0x6000000008d9 = 0x0;
    *(uint8_t*)0x6000000008d8 = 0x0;
    *(uint8_t*)0x6000000008d7 = 0x0;
    *(uint8_t*)0x6000000008d6 = 0x0;
    *(uint8_t*)0x6000000008d5 = 0x0;
    *(uint8_t*)0x6000000008d4 = 0x0;
    *(uint8_t*)0x6000000008d3 = 0x0;
    *(uint8_t*)0x6000000008d2 = 0x0;
    *(uint8_t*)0x6000000008d1 = 0x0;
    *(uint128_t*)0x6000000008d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000008ef = 0x0;
    *(uint8_t*)0x6000000008ee = 0x0;
    *(uint8_t*)0x6000000008ed = 0x0;
    *(uint8_t*)0x6000000008ec = 0x0;
    *(uint8_t*)0x6000000008eb = 0x0;
    *(uint8_t*)0x6000000008ea = 0x0;
    *(uint8_t*)0x6000000008e9 = 0x0;
    *(uint8_t*)0x6000000008e8 = 0x0;
    *(uint8_t*)0x6000000008e7 = 0x0;
    *(uint8_t*)0x6000000008e6 = 0x0;
    *(uint8_t*)0x6000000008e5 = 0x0;
    *(uint8_t*)0x6000000008e4 = 0x0;
    *(uint8_t*)0x6000000008e3 = 0x0;
    *(uint8_t*)0x6000000008e2 = 0x0;
    *(uint8_t*)0x6000000008e1 = 0x0;
    *(uint128_t*)0x6000000008e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000008ff = 0x0;
    *(uint8_t*)0x6000000008fe = 0x0;
    *(uint8_t*)0x6000000008fd = 0x0;
    *(uint8_t*)0x6000000008fc = 0x0;
    *(uint8_t*)0x6000000008fb = 0x0;
    *(uint8_t*)0x6000000008fa = 0x0;
    *(uint8_t*)0x6000000008f9 = 0x0;
    *(uint8_t*)0x6000000008f8 = 0x0;
    *(uint8_t*)0x6000000008f7 = 0x0;
    *(uint8_t*)0x6000000008f6 = 0x0;
    *(uint8_t*)0x6000000008f5 = 0x0;
    *(uint8_t*)0x6000000008f4 = 0x0;
    *(uint8_t*)0x6000000008f3 = 0x0;
    *(uint8_t*)0x6000000008f2 = 0x0;
    *(uint8_t*)0x6000000008f1 = 0x0;
    *(uint128_t*)0x6000000008f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000090f = 0x0;
    *(uint8_t*)0x60000000090e = 0x0;
    *(uint8_t*)0x60000000090d = 0x0;
    *(uint8_t*)0x60000000090c = 0x0;
    *(uint8_t*)0x60000000090b = 0x0;
    *(uint8_t*)0x60000000090a = 0x0;
    *(uint8_t*)0x600000000909 = 0x0;
    *(uint8_t*)0x600000000908 = 0x0;
    *(uint8_t*)0x600000000907 = 0x0;
    *(uint8_t*)0x600000000906 = 0x0;
    *(uint8_t*)0x600000000905 = 0x0;
    *(uint8_t*)0x600000000904 = 0x0;
    *(uint8_t*)0x600000000903 = 0x0;
    *(uint8_t*)0x600000000902 = 0x0;
    *(uint8_t*)0x600000000901 = 0x0;
    *(uint128_t*)0x600000000900 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000091f = 0x0;
    *(uint8_t*)0x60000000091e = 0x0;
    *(uint8_t*)0x60000000091d = 0x0;
    *(uint8_t*)0x60000000091c = 0x0;
    *(uint8_t*)0x60000000091b = 0x0;
    *(uint8_t*)0x60000000091a = 0x0;
    *(uint8_t*)0x600000000919 = 0x0;
    *(uint8_t*)0x600000000918 = 0x0;
    *(uint8_t*)0x600000000917 = 0x0;
    *(uint8_t*)0x600000000916 = 0x0;
    *(uint8_t*)0x600000000915 = 0x0;
    *(uint8_t*)0x600000000914 = 0x0;
    *(uint8_t*)0x600000000913 = 0x0;
    *(uint8_t*)0x600000000912 = 0x0;
    *(uint8_t*)0x600000000911 = 0x0;
    *(uint128_t*)0x600000000910 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000092f = 0x0;
    *(uint8_t*)0x60000000092e = 0x0;
    *(uint8_t*)0x60000000092d = 0x0;
    *(uint8_t*)0x60000000092c = 0x0;
    *(uint8_t*)0x60000000092b = 0x0;
    *(uint8_t*)0x60000000092a = 0x0;
    *(uint8_t*)0x600000000929 = 0x0;
    *(uint8_t*)0x600000000928 = 0x0;
    *(uint8_t*)0x600000000927 = 0x0;
    *(uint8_t*)0x600000000926 = 0x0;
    *(uint8_t*)0x600000000925 = 0x0;
    *(uint8_t*)0x600000000924 = 0x0;
    *(uint8_t*)0x600000000923 = 0x0;
    *(uint8_t*)0x600000000922 = 0x0;
    *(uint8_t*)0x600000000921 = 0x0;
    *(uint128_t*)0x600000000920 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t259;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000093f = 0x0;
    *(uint8_t*)0x60000000093e = 0x0;
    *(uint8_t*)0x60000000093d = 0x0;
    *(uint8_t*)0x60000000093c = 0x0;
    *(uint8_t*)0x60000000093b = 0x0;
    *(uint8_t*)0x60000000093a = 0x0;
    *(uint8_t*)0x600000000939 = 0x0;
    *(uint8_t*)0x600000000938 = 0x0;
    *(uint8_t*)0x600000000937 = 0x0;
    *(uint8_t*)0x600000000936 = 0x0;
    *(uint8_t*)0x600000000935 = 0x0;
    *(uint8_t*)0x600000000934 = 0x0;
    *(uint8_t*)0x600000000933 = 0x0;
    *(uint8_t*)0x600000000932 = 0x0;
    *(uint8_t*)0x600000000931 = 0x0;
    *(uint128_t*)0x600000000930 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000094f = 0x0;
    *(uint8_t*)0x60000000094e = 0x0;
    *(uint8_t*)0x60000000094d = 0x0;
    *(uint8_t*)0x60000000094c = 0x0;
    *(uint8_t*)0x60000000094b = 0x0;
    *(uint8_t*)0x60000000094a = 0x0;
    *(uint8_t*)0x600000000949 = 0x0;
    *(uint8_t*)0x600000000948 = 0x0;
    *(uint8_t*)0x600000000947 = 0x0;
    *(uint8_t*)0x600000000946 = 0x0;
    *(uint8_t*)0x600000000945 = 0x0;
    *(uint8_t*)0x600000000944 = 0x0;
    *(uint8_t*)0x600000000943 = 0x0;
    *(uint8_t*)0x600000000942 = 0x0;
    *(uint8_t*)0x600000000941 = 0x0;
    *(uint128_t*)0x600000000940 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000095f = 0x0;
    *(uint8_t*)0x60000000095e = 0x0;
    *(uint8_t*)0x60000000095d = 0x0;
    *(uint8_t*)0x60000000095c = 0x0;
    *(uint8_t*)0x60000000095b = 0x0;
    *(uint8_t*)0x60000000095a = 0x0;
    *(uint8_t*)0x600000000959 = 0x0;
    *(uint8_t*)0x600000000958 = 0x0;
    *(uint8_t*)0x600000000957 = 0x0;
    *(uint8_t*)0x600000000956 = 0x0;
    *(uint8_t*)0x600000000955 = 0x0;
    *(uint8_t*)0x600000000954 = 0x0;
    *(uint8_t*)0x600000000953 = 0x0;
    *(uint8_t*)0x600000000952 = 0x0;
    *(uint8_t*)0x600000000951 = 0x0;
    *(uint128_t*)0x600000000950 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000096f = 0x0;
    *(uint8_t*)0x60000000096e = 0x0;
    *(uint8_t*)0x60000000096d = 0x0;
    *(uint8_t*)0x60000000096c = 0x0;
    *(uint8_t*)0x60000000096b = 0x0;
    *(uint8_t*)0x60000000096a = 0x0;
    *(uint8_t*)0x600000000969 = 0x0;
    *(uint8_t*)0x600000000968 = 0x0;
    *(uint8_t*)0x600000000967 = 0x0;
    *(uint8_t*)0x600000000966 = 0x0;
    *(uint8_t*)0x600000000965 = 0x0;
    *(uint8_t*)0x600000000964 = 0x0;
    *(uint8_t*)0x600000000963 = 0x0;
    *(uint8_t*)0x600000000962 = 0x0;
    *(uint8_t*)0x600000000961 = 0x0;
    *(uint128_t*)0x600000000960 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000097f = 0x0;
    *(uint8_t*)0x60000000097e = 0x0;
    *(uint8_t*)0x60000000097d = 0x0;
    *(uint8_t*)0x60000000097c = 0x0;
    *(uint8_t*)0x60000000097b = 0x0;
    *(uint8_t*)0x60000000097a = 0x0;
    *(uint8_t*)0x600000000979 = 0x0;
    *(uint8_t*)0x600000000978 = 0x0;
    *(uint8_t*)0x600000000977 = 0x0;
    *(uint8_t*)0x600000000976 = 0x0;
    *(uint8_t*)0x600000000975 = 0x0;
    *(uint8_t*)0x600000000974 = 0x0;
    *(uint8_t*)0x600000000973 = 0x0;
    *(uint8_t*)0x600000000972 = 0x0;
    *(uint8_t*)0x600000000971 = 0x0;
    *(uint128_t*)0x600000000970 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000098f = 0x0;
    *(uint8_t*)0x60000000098e = 0x0;
    *(uint8_t*)0x60000000098d = 0x0;
    *(uint8_t*)0x60000000098c = 0x0;
    *(uint8_t*)0x60000000098b = 0x0;
    *(uint8_t*)0x60000000098a = 0x0;
    *(uint8_t*)0x600000000989 = 0x0;
    *(uint8_t*)0x600000000988 = 0x0;
    *(uint8_t*)0x600000000987 = 0x0;
    *(uint8_t*)0x600000000986 = 0x0;
    *(uint8_t*)0x600000000985 = 0x0;
    *(uint8_t*)0x600000000984 = 0x0;
    *(uint8_t*)0x600000000983 = 0x0;
    *(uint8_t*)0x600000000982 = 0x0;
    *(uint8_t*)0x600000000981 = 0x0;
    *(uint128_t*)0x600000000980 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000099f = 0x0;
    *(uint8_t*)0x60000000099e = 0x0;
    *(uint8_t*)0x60000000099d = 0x0;
    *(uint8_t*)0x60000000099c = 0x0;
    *(uint8_t*)0x60000000099b = 0x0;
    *(uint8_t*)0x60000000099a = 0x0;
    *(uint8_t*)0x600000000999 = 0x0;
    *(uint8_t*)0x600000000998 = 0x0;
    *(uint8_t*)0x600000000997 = 0x0;
    *(uint8_t*)0x600000000996 = 0x0;
    *(uint8_t*)0x600000000995 = 0x0;
    *(uint8_t*)0x600000000994 = 0x0;
    *(uint8_t*)0x600000000993 = 0x0;
    *(uint8_t*)0x600000000992 = 0x0;
    *(uint8_t*)0x600000000991 = 0x0;
    *(uint128_t*)0x600000000990 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000009af = 0x0;
    *(uint8_t*)0x6000000009ae = 0x0;
    *(uint8_t*)0x6000000009ad = 0x0;
    *(uint8_t*)0x6000000009ac = 0x0;
    *(uint8_t*)0x6000000009ab = 0x0;
    *(uint8_t*)0x6000000009aa = 0x0;
    *(uint8_t*)0x6000000009a9 = 0x0;
    *(uint8_t*)0x6000000009a8 = 0x0;
    *(uint8_t*)0x6000000009a7 = 0x0;
    *(uint8_t*)0x6000000009a6 = 0x0;
    *(uint8_t*)0x6000000009a5 = 0x0;
    *(uint8_t*)0x6000000009a4 = 0x0;
    *(uint8_t*)0x6000000009a3 = 0x0;
    *(uint8_t*)0x6000000009a2 = 0x0;
    *(uint8_t*)0x6000000009a1 = 0x0;
    *(uint128_t*)0x6000000009a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t262;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000009bf = 0x0;
    *(uint8_t*)0x6000000009be = 0x0;
    *(uint8_t*)0x6000000009bd = 0x0;
    *(uint8_t*)0x6000000009bc = 0x0;
    *(uint8_t*)0x6000000009bb = 0x0;
    *(uint8_t*)0x6000000009ba = 0x0;
    *(uint8_t*)0x6000000009b9 = 0x0;
    *(uint8_t*)0x6000000009b8 = 0x0;
    *(uint8_t*)0x6000000009b7 = 0x0;
    *(uint8_t*)0x6000000009b6 = 0x0;
    *(uint8_t*)0x6000000009b5 = 0x0;
    *(uint8_t*)0x6000000009b4 = 0x0;
    *(uint8_t*)0x6000000009b3 = 0x0;
    *(uint8_t*)0x6000000009b2 = 0x0;
    *(uint8_t*)0x6000000009b1 = 0x0;
    *(uint128_t*)0x6000000009b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000009cf = 0x0;
    *(uint8_t*)0x6000000009ce = 0x0;
    *(uint8_t*)0x6000000009cd = 0x0;
    *(uint8_t*)0x6000000009cc = 0x0;
    *(uint8_t*)0x6000000009cb = 0x0;
    *(uint8_t*)0x6000000009ca = 0x0;
    *(uint8_t*)0x6000000009c9 = 0x0;
    *(uint8_t*)0x6000000009c8 = 0x0;
    *(uint8_t*)0x6000000009c7 = 0x0;
    *(uint8_t*)0x6000000009c6 = 0x0;
    *(uint8_t*)0x6000000009c5 = 0x0;
    *(uint8_t*)0x6000000009c4 = 0x0;
    *(uint8_t*)0x6000000009c3 = 0x0;
    *(uint8_t*)0x6000000009c2 = 0x0;
    *(uint8_t*)0x6000000009c1 = 0x0;
    *(uint128_t*)0x6000000009c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000009df = 0x0;
    *(uint8_t*)0x6000000009de = 0x0;
    *(uint8_t*)0x6000000009dd = 0x0;
    *(uint8_t*)0x6000000009dc = 0x0;
    *(uint8_t*)0x6000000009db = 0x0;
    *(uint8_t*)0x6000000009da = 0x0;
    *(uint8_t*)0x6000000009d9 = 0x0;
    *(uint8_t*)0x6000000009d8 = 0x0;
    *(uint8_t*)0x6000000009d7 = 0x0;
    *(uint8_t*)0x6000000009d6 = 0x0;
    *(uint8_t*)0x6000000009d5 = 0x0;
    *(uint8_t*)0x6000000009d4 = 0x0;
    *(uint8_t*)0x6000000009d3 = 0x0;
    *(uint8_t*)0x6000000009d2 = 0x0;
    *(uint8_t*)0x6000000009d1 = 0x0;
    *(uint128_t*)0x6000000009d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000009ef = 0x0;
    *(uint8_t*)0x6000000009ee = 0x0;
    *(uint8_t*)0x6000000009ed = 0x0;
    *(uint8_t*)0x6000000009ec = 0x0;
    *(uint8_t*)0x6000000009eb = 0x0;
    *(uint8_t*)0x6000000009ea = 0x0;
    *(uint8_t*)0x6000000009e9 = 0x0;
    *(uint8_t*)0x6000000009e8 = 0x0;
    *(uint8_t*)0x6000000009e7 = 0x0;
    *(uint8_t*)0x6000000009e6 = 0x0;
    *(uint8_t*)0x6000000009e5 = 0x0;
    *(uint8_t*)0x6000000009e4 = 0x0;
    *(uint8_t*)0x6000000009e3 = 0x0;
    *(uint8_t*)0x6000000009e2 = 0x0;
    *(uint8_t*)0x6000000009e1 = 0x0;
    *(uint128_t*)0x6000000009e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000009ff = 0x0;
    *(uint8_t*)0x6000000009fe = 0x0;
    *(uint8_t*)0x6000000009fd = 0x0;
    *(uint8_t*)0x6000000009fc = 0x0;
    *(uint8_t*)0x6000000009fb = 0x0;
    *(uint8_t*)0x6000000009fa = 0x0;
    *(uint8_t*)0x6000000009f9 = 0x0;
    *(uint8_t*)0x6000000009f8 = 0x0;
    *(uint8_t*)0x6000000009f7 = 0x0;
    *(uint8_t*)0x6000000009f6 = 0x0;
    *(uint8_t*)0x6000000009f5 = 0x0;
    *(uint8_t*)0x6000000009f4 = 0x0;
    *(uint8_t*)0x6000000009f3 = 0x0;
    *(uint8_t*)0x6000000009f2 = 0x0;
    *(uint8_t*)0x6000000009f1 = 0x0;
    *(uint128_t*)0x6000000009f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000a0f = 0x0;
    *(uint8_t*)0x600000000a0e = 0x0;
    *(uint8_t*)0x600000000a0d = 0x0;
    *(uint8_t*)0x600000000a0c = 0x0;
    *(uint8_t*)0x600000000a0b = 0x0;
    *(uint8_t*)0x600000000a0a = 0x0;
    *(uint8_t*)0x600000000a09 = 0x0;
    *(uint8_t*)0x600000000a08 = 0x0;
    *(uint8_t*)0x600000000a07 = 0x0;
    *(uint8_t*)0x600000000a06 = 0x0;
    *(uint8_t*)0x600000000a05 = 0x0;
    *(uint8_t*)0x600000000a04 = 0x0;
    *(uint8_t*)0x600000000a03 = 0x0;
    *(uint8_t*)0x600000000a02 = 0x0;
    *(uint8_t*)0x600000000a01 = 0x0;
    *(uint128_t*)0x600000000a00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000a1f = 0x0;
    *(uint8_t*)0x600000000a1e = 0x0;
    *(uint8_t*)0x600000000a1d = 0x0;
    *(uint8_t*)0x600000000a1c = 0x0;
    *(uint8_t*)0x600000000a1b = 0x0;
    *(uint8_t*)0x600000000a1a = 0x0;
    *(uint8_t*)0x600000000a19 = 0x0;
    *(uint8_t*)0x600000000a18 = 0x0;
    *(uint8_t*)0x600000000a17 = 0x0;
    *(uint8_t*)0x600000000a16 = 0x0;
    *(uint8_t*)0x600000000a15 = 0x0;
    *(uint8_t*)0x600000000a14 = 0x0;
    *(uint8_t*)0x600000000a13 = 0x0;
    *(uint8_t*)0x600000000a12 = 0x0;
    *(uint8_t*)0x600000000a11 = 0x0;
    *(uint128_t*)0x600000000a10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000a2f = 0x0;
    *(uint8_t*)0x600000000a2e = 0x0;
    *(uint8_t*)0x600000000a2d = 0x0;
    *(uint8_t*)0x600000000a2c = 0x0;
    *(uint8_t*)0x600000000a2b = 0x0;
    *(uint8_t*)0x600000000a2a = 0x0;
    *(uint8_t*)0x600000000a29 = 0x0;
    *(uint8_t*)0x600000000a28 = 0x0;
    *(uint8_t*)0x600000000a27 = 0x0;
    *(uint8_t*)0x600000000a26 = 0x0;
    *(uint8_t*)0x600000000a25 = 0x0;
    *(uint8_t*)0x600000000a24 = 0x0;
    *(uint8_t*)0x600000000a23 = 0x0;
    *(uint8_t*)0x600000000a22 = 0x0;
    *(uint8_t*)0x600000000a21 = 0x0;
    *(uint128_t*)0x600000000a20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t265;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000a3f = 0x0;
    *(uint8_t*)0x600000000a3e = 0x0;
    *(uint8_t*)0x600000000a3d = 0x0;
    *(uint8_t*)0x600000000a3c = 0x0;
    *(uint8_t*)0x600000000a3b = 0x0;
    *(uint8_t*)0x600000000a3a = 0x0;
    *(uint8_t*)0x600000000a39 = 0x0;
    *(uint8_t*)0x600000000a38 = 0x0;
    *(uint8_t*)0x600000000a37 = 0x0;
    *(uint8_t*)0x600000000a36 = 0x0;
    *(uint8_t*)0x600000000a35 = 0x0;
    *(uint8_t*)0x600000000a34 = 0x0;
    *(uint8_t*)0x600000000a33 = 0x0;
    *(uint8_t*)0x600000000a32 = 0x0;
    *(uint8_t*)0x600000000a31 = 0x0;
    *(uint128_t*)0x600000000a30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000a4f = 0x0;
    *(uint8_t*)0x600000000a4e = 0x0;
    *(uint8_t*)0x600000000a4d = 0x0;
    *(uint8_t*)0x600000000a4c = 0x0;
    *(uint8_t*)0x600000000a4b = 0x0;
    *(uint8_t*)0x600000000a4a = 0x0;
    *(uint8_t*)0x600000000a49 = 0x0;
    *(uint8_t*)0x600000000a48 = 0x0;
    *(uint8_t*)0x600000000a47 = 0x0;
    *(uint8_t*)0x600000000a46 = 0x0;
    *(uint8_t*)0x600000000a45 = 0x0;
    *(uint8_t*)0x600000000a44 = 0x0;
    *(uint8_t*)0x600000000a43 = 0x0;
    *(uint8_t*)0x600000000a42 = 0x0;
    *(uint8_t*)0x600000000a41 = 0x0;
    *(uint128_t*)0x600000000a40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000a5f = 0x0;
    *(uint8_t*)0x600000000a5e = 0x0;
    *(uint8_t*)0x600000000a5d = 0x0;
    *(uint8_t*)0x600000000a5c = 0x0;
    *(uint8_t*)0x600000000a5b = 0x0;
    *(uint8_t*)0x600000000a5a = 0x0;
    *(uint8_t*)0x600000000a59 = 0x0;
    *(uint8_t*)0x600000000a58 = 0x0;
    *(uint8_t*)0x600000000a57 = 0x0;
    *(uint8_t*)0x600000000a56 = 0x0;
    *(uint8_t*)0x600000000a55 = 0x0;
    *(uint8_t*)0x600000000a54 = 0x0;
    *(uint8_t*)0x600000000a53 = 0x0;
    *(uint8_t*)0x600000000a52 = 0x0;
    *(uint8_t*)0x600000000a51 = 0x0;
    *(uint128_t*)0x600000000a50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000a6f = 0x0;
    *(uint8_t*)0x600000000a6e = 0x0;
    *(uint8_t*)0x600000000a6d = 0x0;
    *(uint8_t*)0x600000000a6c = 0x0;
    *(uint8_t*)0x600000000a6b = 0x0;
    *(uint8_t*)0x600000000a6a = 0x0;
    *(uint8_t*)0x600000000a69 = 0x0;
    *(uint8_t*)0x600000000a68 = 0x0;
    *(uint8_t*)0x600000000a67 = 0x0;
    *(uint8_t*)0x600000000a66 = 0x0;
    *(uint8_t*)0x600000000a65 = 0x0;
    *(uint8_t*)0x600000000a64 = 0x0;
    *(uint8_t*)0x600000000a63 = 0x0;
    *(uint8_t*)0x600000000a62 = 0x0;
    *(uint8_t*)0x600000000a61 = 0x0;
    *(uint128_t*)0x600000000a60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000a7f = 0x0;
    *(uint8_t*)0x600000000a7e = 0x0;
    *(uint8_t*)0x600000000a7d = 0x0;
    *(uint8_t*)0x600000000a7c = 0x0;
    *(uint8_t*)0x600000000a7b = 0x0;
    *(uint8_t*)0x600000000a7a = 0x0;
    *(uint8_t*)0x600000000a79 = 0x0;
    *(uint8_t*)0x600000000a78 = 0x0;
    *(uint8_t*)0x600000000a77 = 0x0;
    *(uint8_t*)0x600000000a76 = 0x0;
    *(uint8_t*)0x600000000a75 = 0x0;
    *(uint8_t*)0x600000000a74 = 0x0;
    *(uint8_t*)0x600000000a73 = 0x0;
    *(uint8_t*)0x600000000a72 = 0x0;
    *(uint8_t*)0x600000000a71 = 0x0;
    *(uint128_t*)0x600000000a70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000a8f = 0x0;
    *(uint8_t*)0x600000000a8e = 0x0;
    *(uint8_t*)0x600000000a8d = 0x0;
    *(uint8_t*)0x600000000a8c = 0x0;
    *(uint8_t*)0x600000000a8b = 0x0;
    *(uint8_t*)0x600000000a8a = 0x0;
    *(uint8_t*)0x600000000a89 = 0x0;
    *(uint8_t*)0x600000000a88 = 0x0;
    *(uint8_t*)0x600000000a87 = 0x0;
    *(uint8_t*)0x600000000a86 = 0x0;
    *(uint8_t*)0x600000000a85 = 0x0;
    *(uint8_t*)0x600000000a84 = 0x0;
    *(uint8_t*)0x600000000a83 = 0x0;
    *(uint8_t*)0x600000000a82 = 0x0;
    *(uint8_t*)0x600000000a81 = 0x0;
    *(uint128_t*)0x600000000a80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000a9f = 0x0;
    *(uint8_t*)0x600000000a9e = 0x0;
    *(uint8_t*)0x600000000a9d = 0x0;
    *(uint8_t*)0x600000000a9c = 0x0;
    *(uint8_t*)0x600000000a9b = 0x0;
    *(uint8_t*)0x600000000a9a = 0x0;
    *(uint8_t*)0x600000000a99 = 0x0;
    *(uint8_t*)0x600000000a98 = 0x0;
    *(uint8_t*)0x600000000a97 = 0x0;
    *(uint8_t*)0x600000000a96 = 0x0;
    *(uint8_t*)0x600000000a95 = 0x0;
    *(uint8_t*)0x600000000a94 = 0x0;
    *(uint8_t*)0x600000000a93 = 0x0;
    *(uint8_t*)0x600000000a92 = 0x0;
    *(uint8_t*)0x600000000a91 = 0x0;
    *(uint128_t*)0x600000000a90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000aaf = 0x0;
    *(uint8_t*)0x600000000aae = 0x0;
    *(uint8_t*)0x600000000aad = 0x0;
    *(uint8_t*)0x600000000aac = 0x0;
    *(uint8_t*)0x600000000aab = 0x0;
    *(uint8_t*)0x600000000aaa = 0x0;
    *(uint8_t*)0x600000000aa9 = 0x0;
    *(uint8_t*)0x600000000aa8 = 0x0;
    *(uint8_t*)0x600000000aa7 = 0x0;
    *(uint8_t*)0x600000000aa6 = 0x0;
    *(uint8_t*)0x600000000aa5 = 0x0;
    *(uint8_t*)0x600000000aa4 = 0x0;
    *(uint8_t*)0x600000000aa3 = 0x0;
    *(uint8_t*)0x600000000aa2 = 0x0;
    *(uint8_t*)0x600000000aa1 = 0x0;
    *(uint128_t*)0x600000000aa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t268;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000abf = 0x0;
    *(uint8_t*)0x600000000abe = 0x0;
    *(uint8_t*)0x600000000abd = 0x0;
    *(uint8_t*)0x600000000abc = 0x0;
    *(uint8_t*)0x600000000abb = 0x0;
    *(uint8_t*)0x600000000aba = 0x0;
    *(uint8_t*)0x600000000ab9 = 0x0;
    *(uint8_t*)0x600000000ab8 = 0x0;
    *(uint8_t*)0x600000000ab7 = 0x0;
    *(uint8_t*)0x600000000ab6 = 0x0;
    *(uint8_t*)0x600000000ab5 = 0x0;
    *(uint8_t*)0x600000000ab4 = 0x0;
    *(uint8_t*)0x600000000ab3 = 0x0;
    *(uint8_t*)0x600000000ab2 = 0x0;
    *(uint8_t*)0x600000000ab1 = 0x0;
    *(uint128_t*)0x600000000ab0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000acf = 0x0;
    *(uint8_t*)0x600000000ace = 0x0;
    *(uint8_t*)0x600000000acd = 0x0;
    *(uint8_t*)0x600000000acc = 0x0;
    *(uint8_t*)0x600000000acb = 0x0;
    *(uint8_t*)0x600000000aca = 0x0;
    *(uint8_t*)0x600000000ac9 = 0x0;
    *(uint8_t*)0x600000000ac8 = 0x0;
    *(uint8_t*)0x600000000ac7 = 0x0;
    *(uint8_t*)0x600000000ac6 = 0x0;
    *(uint8_t*)0x600000000ac5 = 0x0;
    *(uint8_t*)0x600000000ac4 = 0x0;
    *(uint8_t*)0x600000000ac3 = 0x0;
    *(uint8_t*)0x600000000ac2 = 0x0;
    *(uint8_t*)0x600000000ac1 = 0x0;
    *(uint128_t*)0x600000000ac0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000adf = 0x0;
    *(uint8_t*)0x600000000ade = 0x0;
    *(uint8_t*)0x600000000add = 0x0;
    *(uint8_t*)0x600000000adc = 0x0;
    *(uint8_t*)0x600000000adb = 0x0;
    *(uint8_t*)0x600000000ada = 0x0;
    *(uint8_t*)0x600000000ad9 = 0x0;
    *(uint8_t*)0x600000000ad8 = 0x0;
    *(uint8_t*)0x600000000ad7 = 0x0;
    *(uint8_t*)0x600000000ad6 = 0x0;
    *(uint8_t*)0x600000000ad5 = 0x0;
    *(uint8_t*)0x600000000ad4 = 0x0;
    *(uint8_t*)0x600000000ad3 = 0x0;
    *(uint8_t*)0x600000000ad2 = 0x0;
    *(uint8_t*)0x600000000ad1 = 0x0;
    *(uint128_t*)0x600000000ad0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000aef = 0x0;
    *(uint8_t*)0x600000000aee = 0x0;
    *(uint8_t*)0x600000000aed = 0x0;
    *(uint8_t*)0x600000000aec = 0x0;
    *(uint8_t*)0x600000000aeb = 0x0;
    *(uint8_t*)0x600000000aea = 0x0;
    *(uint8_t*)0x600000000ae9 = 0x0;
    *(uint8_t*)0x600000000ae8 = 0x0;
    *(uint8_t*)0x600000000ae7 = 0x0;
    *(uint8_t*)0x600000000ae6 = 0x0;
    *(uint8_t*)0x600000000ae5 = 0x0;
    *(uint8_t*)0x600000000ae4 = 0x0;
    *(uint8_t*)0x600000000ae3 = 0x0;
    *(uint8_t*)0x600000000ae2 = 0x0;
    *(uint8_t*)0x600000000ae1 = 0x0;
    *(uint128_t*)0x600000000ae0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000aff = 0x0;
    *(uint8_t*)0x600000000afe = 0x0;
    *(uint8_t*)0x600000000afd = 0x0;
    *(uint8_t*)0x600000000afc = 0x0;
    *(uint8_t*)0x600000000afb = 0x0;
    *(uint8_t*)0x600000000afa = 0x0;
    *(uint8_t*)0x600000000af9 = 0x0;
    *(uint8_t*)0x600000000af8 = 0x0;
    *(uint8_t*)0x600000000af7 = 0x0;
    *(uint8_t*)0x600000000af6 = 0x0;
    *(uint8_t*)0x600000000af5 = 0x0;
    *(uint8_t*)0x600000000af4 = 0x0;
    *(uint8_t*)0x600000000af3 = 0x0;
    *(uint8_t*)0x600000000af2 = 0x0;
    *(uint8_t*)0x600000000af1 = 0x0;
    *(uint128_t*)0x600000000af0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000b0f = 0x0;
    *(uint8_t*)0x600000000b0e = 0x0;
    *(uint8_t*)0x600000000b0d = 0x0;
    *(uint8_t*)0x600000000b0c = 0x0;
    *(uint8_t*)0x600000000b0b = 0x0;
    *(uint8_t*)0x600000000b0a = 0x0;
    *(uint8_t*)0x600000000b09 = 0x0;
    *(uint8_t*)0x600000000b08 = 0x0;
    *(uint8_t*)0x600000000b07 = 0x0;
    *(uint8_t*)0x600000000b06 = 0x0;
    *(uint8_t*)0x600000000b05 = 0x0;
    *(uint8_t*)0x600000000b04 = 0x0;
    *(uint8_t*)0x600000000b03 = 0x0;
    *(uint8_t*)0x600000000b02 = 0x0;
    *(uint8_t*)0x600000000b01 = 0x0;
    *(uint128_t*)0x600000000b00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000b1f = 0x0;
    *(uint8_t*)0x600000000b1e = 0x0;
    *(uint8_t*)0x600000000b1d = 0x0;
    *(uint8_t*)0x600000000b1c = 0x0;
    *(uint8_t*)0x600000000b1b = 0x0;
    *(uint8_t*)0x600000000b1a = 0x0;
    *(uint8_t*)0x600000000b19 = 0x0;
    *(uint8_t*)0x600000000b18 = 0x0;
    *(uint8_t*)0x600000000b17 = 0x0;
    *(uint8_t*)0x600000000b16 = 0x0;
    *(uint8_t*)0x600000000b15 = 0x0;
    *(uint8_t*)0x600000000b14 = 0x0;
    *(uint8_t*)0x600000000b13 = 0x0;
    *(uint8_t*)0x600000000b12 = 0x0;
    *(uint8_t*)0x600000000b11 = 0x0;
    *(uint128_t*)0x600000000b10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000b2f = 0x0;
    *(uint8_t*)0x600000000b2e = 0x0;
    *(uint8_t*)0x600000000b2d = 0x0;
    *(uint8_t*)0x600000000b2c = 0x0;
    *(uint8_t*)0x600000000b2b = 0x0;
    *(uint8_t*)0x600000000b2a = 0x0;
    *(uint8_t*)0x600000000b29 = 0x0;
    *(uint8_t*)0x600000000b28 = 0x0;
    *(uint8_t*)0x600000000b27 = 0x0;
    *(uint8_t*)0x600000000b26 = 0x0;
    *(uint8_t*)0x600000000b25 = 0x0;
    *(uint8_t*)0x600000000b24 = 0x0;
    *(uint8_t*)0x600000000b23 = 0x0;
    *(uint8_t*)0x600000000b22 = 0x0;
    *(uint8_t*)0x600000000b21 = 0x0;
    *(uint128_t*)0x600000000b20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t271;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000b3f = 0x0;
    *(uint8_t*)0x600000000b3e = 0x0;
    *(uint8_t*)0x600000000b3d = 0x0;
    *(uint8_t*)0x600000000b3c = 0x0;
    *(uint8_t*)0x600000000b3b = 0x0;
    *(uint8_t*)0x600000000b3a = 0x0;
    *(uint8_t*)0x600000000b39 = 0x0;
    *(uint8_t*)0x600000000b38 = 0x0;
    *(uint8_t*)0x600000000b37 = 0x0;
    *(uint8_t*)0x600000000b36 = 0x0;
    *(uint8_t*)0x600000000b35 = 0x0;
    *(uint8_t*)0x600000000b34 = 0x0;
    *(uint8_t*)0x600000000b33 = 0x0;
    *(uint8_t*)0x600000000b32 = 0x0;
    *(uint8_t*)0x600000000b31 = 0x0;
    *(uint128_t*)0x600000000b30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000b4f = 0x0;
    *(uint8_t*)0x600000000b4e = 0x0;
    *(uint8_t*)0x600000000b4d = 0x0;
    *(uint8_t*)0x600000000b4c = 0x0;
    *(uint8_t*)0x600000000b4b = 0x0;
    *(uint8_t*)0x600000000b4a = 0x0;
    *(uint8_t*)0x600000000b49 = 0x0;
    *(uint8_t*)0x600000000b48 = 0x0;
    *(uint8_t*)0x600000000b47 = 0x0;
    *(uint8_t*)0x600000000b46 = 0x0;
    *(uint8_t*)0x600000000b45 = 0x0;
    *(uint8_t*)0x600000000b44 = 0x0;
    *(uint8_t*)0x600000000b43 = 0x0;
    *(uint8_t*)0x600000000b42 = 0x0;
    *(uint8_t*)0x600000000b41 = 0x0;
    *(uint128_t*)0x600000000b40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000b5f = 0x0;
    *(uint8_t*)0x600000000b5e = 0x0;
    *(uint8_t*)0x600000000b5d = 0x0;
    *(uint8_t*)0x600000000b5c = 0x0;
    *(uint8_t*)0x600000000b5b = 0x0;
    *(uint8_t*)0x600000000b5a = 0x0;
    *(uint8_t*)0x600000000b59 = 0x0;
    *(uint8_t*)0x600000000b58 = 0x0;
    *(uint8_t*)0x600000000b57 = 0x0;
    *(uint8_t*)0x600000000b56 = 0x0;
    *(uint8_t*)0x600000000b55 = 0x0;
    *(uint8_t*)0x600000000b54 = 0x0;
    *(uint8_t*)0x600000000b53 = 0x0;
    *(uint8_t*)0x600000000b52 = 0x0;
    *(uint8_t*)0x600000000b51 = 0x0;
    *(uint128_t*)0x600000000b50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000b6f = 0x0;
    *(uint8_t*)0x600000000b6e = 0x0;
    *(uint8_t*)0x600000000b6d = 0x0;
    *(uint8_t*)0x600000000b6c = 0x0;
    *(uint8_t*)0x600000000b6b = 0x0;
    *(uint8_t*)0x600000000b6a = 0x0;
    *(uint8_t*)0x600000000b69 = 0x0;
    *(uint8_t*)0x600000000b68 = 0x0;
    *(uint8_t*)0x600000000b67 = 0x0;
    *(uint8_t*)0x600000000b66 = 0x0;
    *(uint8_t*)0x600000000b65 = 0x0;
    *(uint8_t*)0x600000000b64 = 0x0;
    *(uint8_t*)0x600000000b63 = 0x0;
    *(uint8_t*)0x600000000b62 = 0x0;
    *(uint8_t*)0x600000000b61 = 0x0;
    *(uint128_t*)0x600000000b60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000b7f = 0x0;
    *(uint8_t*)0x600000000b7e = 0x0;
    *(uint8_t*)0x600000000b7d = 0x0;
    *(uint8_t*)0x600000000b7c = 0x0;
    *(uint8_t*)0x600000000b7b = 0x0;
    *(uint8_t*)0x600000000b7a = 0x0;
    *(uint8_t*)0x600000000b79 = 0x0;
    *(uint8_t*)0x600000000b78 = 0x0;
    *(uint8_t*)0x600000000b77 = 0x0;
    *(uint8_t*)0x600000000b76 = 0x0;
    *(uint8_t*)0x600000000b75 = 0x0;
    *(uint8_t*)0x600000000b74 = 0x0;
    *(uint8_t*)0x600000000b73 = 0x0;
    *(uint8_t*)0x600000000b72 = 0x0;
    *(uint8_t*)0x600000000b71 = 0x0;
    *(uint128_t*)0x600000000b70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000b8f = 0x0;
    *(uint8_t*)0x600000000b8e = 0x0;
    *(uint8_t*)0x600000000b8d = 0x0;
    *(uint8_t*)0x600000000b8c = 0x0;
    *(uint8_t*)0x600000000b8b = 0x0;
    *(uint8_t*)0x600000000b8a = 0x0;
    *(uint8_t*)0x600000000b89 = 0x0;
    *(uint8_t*)0x600000000b88 = 0x0;
    *(uint8_t*)0x600000000b87 = 0x0;
    *(uint8_t*)0x600000000b86 = 0x0;
    *(uint8_t*)0x600000000b85 = 0x0;
    *(uint8_t*)0x600000000b84 = 0x0;
    *(uint8_t*)0x600000000b83 = 0x0;
    *(uint8_t*)0x600000000b82 = 0x0;
    *(uint8_t*)0x600000000b81 = 0x0;
    *(uint128_t*)0x600000000b80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000b9f = 0x0;
    *(uint8_t*)0x600000000b9e = 0x0;
    *(uint8_t*)0x600000000b9d = 0x0;
    *(uint8_t*)0x600000000b9c = 0x0;
    *(uint8_t*)0x600000000b9b = 0x0;
    *(uint8_t*)0x600000000b9a = 0x0;
    *(uint8_t*)0x600000000b99 = 0x0;
    *(uint8_t*)0x600000000b98 = 0x0;
    *(uint8_t*)0x600000000b97 = 0x0;
    *(uint8_t*)0x600000000b96 = 0x0;
    *(uint8_t*)0x600000000b95 = 0x0;
    *(uint8_t*)0x600000000b94 = 0x0;
    *(uint8_t*)0x600000000b93 = 0x0;
    *(uint8_t*)0x600000000b92 = 0x0;
    *(uint8_t*)0x600000000b91 = 0x0;
    *(uint128_t*)0x600000000b90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000baf = 0x0;
    *(uint8_t*)0x600000000bae = 0x0;
    *(uint8_t*)0x600000000bad = 0x0;
    *(uint8_t*)0x600000000bac = 0x0;
    *(uint8_t*)0x600000000bab = 0x0;
    *(uint8_t*)0x600000000baa = 0x0;
    *(uint8_t*)0x600000000ba9 = 0x0;
    *(uint8_t*)0x600000000ba8 = 0x0;
    *(uint8_t*)0x600000000ba7 = 0x0;
    *(uint8_t*)0x600000000ba6 = 0x0;
    *(uint8_t*)0x600000000ba5 = 0x0;
    *(uint8_t*)0x600000000ba4 = 0x0;
    *(uint8_t*)0x600000000ba3 = 0x0;
    *(uint8_t*)0x600000000ba2 = 0x0;
    *(uint8_t*)0x600000000ba1 = 0x0;
    *(uint128_t*)0x600000000ba0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t274;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000bbf = 0x0;
    *(uint8_t*)0x600000000bbe = 0x0;
    *(uint8_t*)0x600000000bbd = 0x0;
    *(uint8_t*)0x600000000bbc = 0x0;
    *(uint8_t*)0x600000000bbb = 0x0;
    *(uint8_t*)0x600000000bba = 0x0;
    *(uint8_t*)0x600000000bb9 = 0x0;
    *(uint8_t*)0x600000000bb8 = 0x0;
    *(uint8_t*)0x600000000bb7 = 0x0;
    *(uint8_t*)0x600000000bb6 = 0x0;
    *(uint8_t*)0x600000000bb5 = 0x0;
    *(uint8_t*)0x600000000bb4 = 0x0;
    *(uint8_t*)0x600000000bb3 = 0x0;
    *(uint8_t*)0x600000000bb2 = 0x0;
    *(uint8_t*)0x600000000bb1 = 0x0;
    *(uint128_t*)0x600000000bb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000bcf = 0x0;
    *(uint8_t*)0x600000000bce = 0x0;
    *(uint8_t*)0x600000000bcd = 0x0;
    *(uint8_t*)0x600000000bcc = 0x0;
    *(uint8_t*)0x600000000bcb = 0x0;
    *(uint8_t*)0x600000000bca = 0x0;
    *(uint8_t*)0x600000000bc9 = 0x0;
    *(uint8_t*)0x600000000bc8 = 0x0;
    *(uint8_t*)0x600000000bc7 = 0x0;
    *(uint8_t*)0x600000000bc6 = 0x0;
    *(uint8_t*)0x600000000bc5 = 0x0;
    *(uint8_t*)0x600000000bc4 = 0x0;
    *(uint8_t*)0x600000000bc3 = 0x0;
    *(uint8_t*)0x600000000bc2 = 0x0;
    *(uint8_t*)0x600000000bc1 = 0x0;
    *(uint128_t*)0x600000000bc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000bdf = 0x0;
    *(uint8_t*)0x600000000bde = 0x0;
    *(uint8_t*)0x600000000bdd = 0x0;
    *(uint8_t*)0x600000000bdc = 0x0;
    *(uint8_t*)0x600000000bdb = 0x0;
    *(uint8_t*)0x600000000bda = 0x0;
    *(uint8_t*)0x600000000bd9 = 0x0;
    *(uint8_t*)0x600000000bd8 = 0x0;
    *(uint8_t*)0x600000000bd7 = 0x0;
    *(uint8_t*)0x600000000bd6 = 0x0;
    *(uint8_t*)0x600000000bd5 = 0x0;
    *(uint8_t*)0x600000000bd4 = 0x0;
    *(uint8_t*)0x600000000bd3 = 0x0;
    *(uint8_t*)0x600000000bd2 = 0x0;
    *(uint8_t*)0x600000000bd1 = 0x0;
    *(uint128_t*)0x600000000bd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000bef = 0x0;
    *(uint8_t*)0x600000000bee = 0x0;
    *(uint8_t*)0x600000000bed = 0x0;
    *(uint8_t*)0x600000000bec = 0x0;
    *(uint8_t*)0x600000000beb = 0x0;
    *(uint8_t*)0x600000000bea = 0x0;
    *(uint8_t*)0x600000000be9 = 0x0;
    *(uint8_t*)0x600000000be8 = 0x0;
    *(uint8_t*)0x600000000be7 = 0x0;
    *(uint8_t*)0x600000000be6 = 0x0;
    *(uint8_t*)0x600000000be5 = 0x0;
    *(uint8_t*)0x600000000be4 = 0x0;
    *(uint8_t*)0x600000000be3 = 0x0;
    *(uint8_t*)0x600000000be2 = 0x0;
    *(uint8_t*)0x600000000be1 = 0x0;
    *(uint128_t*)0x600000000be0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000bff = 0x0;
    *(uint8_t*)0x600000000bfe = 0x0;
    *(uint8_t*)0x600000000bfd = 0x0;
    *(uint8_t*)0x600000000bfc = 0x0;
    *(uint8_t*)0x600000000bfb = 0x0;
    *(uint8_t*)0x600000000bfa = 0x0;
    *(uint8_t*)0x600000000bf9 = 0x0;
    *(uint8_t*)0x600000000bf8 = 0x0;
    *(uint8_t*)0x600000000bf7 = 0x0;
    *(uint8_t*)0x600000000bf6 = 0x0;
    *(uint8_t*)0x600000000bf5 = 0x0;
    *(uint8_t*)0x600000000bf4 = 0x0;
    *(uint8_t*)0x600000000bf3 = 0x0;
    *(uint8_t*)0x600000000bf2 = 0x0;
    *(uint8_t*)0x600000000bf1 = 0x0;
    *(uint128_t*)0x600000000bf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000c0f = 0x0;
    *(uint8_t*)0x600000000c0e = 0x0;
    *(uint8_t*)0x600000000c0d = 0x0;
    *(uint8_t*)0x600000000c0c = 0x0;
    *(uint8_t*)0x600000000c0b = 0x0;
    *(uint8_t*)0x600000000c0a = 0x0;
    *(uint8_t*)0x600000000c09 = 0x0;
    *(uint8_t*)0x600000000c08 = 0x0;
    *(uint8_t*)0x600000000c07 = 0x0;
    *(uint8_t*)0x600000000c06 = 0x0;
    *(uint8_t*)0x600000000c05 = 0x0;
    *(uint8_t*)0x600000000c04 = 0x0;
    *(uint8_t*)0x600000000c03 = 0x0;
    *(uint8_t*)0x600000000c02 = 0x0;
    *(uint8_t*)0x600000000c01 = 0x0;
    *(uint128_t*)0x600000000c00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000c1f = 0x0;
    *(uint8_t*)0x600000000c1e = 0x0;
    *(uint8_t*)0x600000000c1d = 0x0;
    *(uint8_t*)0x600000000c1c = 0x0;
    *(uint8_t*)0x600000000c1b = 0x0;
    *(uint8_t*)0x600000000c1a = 0x0;
    *(uint8_t*)0x600000000c19 = 0x0;
    *(uint8_t*)0x600000000c18 = 0x0;
    *(uint8_t*)0x600000000c17 = 0x0;
    *(uint8_t*)0x600000000c16 = 0x0;
    *(uint8_t*)0x600000000c15 = 0x0;
    *(uint8_t*)0x600000000c14 = 0x0;
    *(uint8_t*)0x600000000c13 = 0x0;
    *(uint8_t*)0x600000000c12 = 0x0;
    *(uint8_t*)0x600000000c11 = 0x0;
    *(uint128_t*)0x600000000c10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000c2f = 0x0;
    *(uint8_t*)0x600000000c2e = 0x0;
    *(uint8_t*)0x600000000c2d = 0x0;
    *(uint8_t*)0x600000000c2c = 0x0;
    *(uint8_t*)0x600000000c2b = 0x0;
    *(uint8_t*)0x600000000c2a = 0x0;
    *(uint8_t*)0x600000000c29 = 0x0;
    *(uint8_t*)0x600000000c28 = 0x0;
    *(uint8_t*)0x600000000c27 = 0x0;
    *(uint8_t*)0x600000000c26 = 0x0;
    *(uint8_t*)0x600000000c25 = 0x0;
    *(uint8_t*)0x600000000c24 = 0x0;
    *(uint8_t*)0x600000000c23 = 0x0;
    *(uint8_t*)0x600000000c22 = 0x0;
    *(uint8_t*)0x600000000c21 = 0x0;
    *(uint128_t*)0x600000000c20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t277;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000c3f = 0x0;
    *(uint8_t*)0x600000000c3e = 0x0;
    *(uint8_t*)0x600000000c3d = 0x0;
    *(uint8_t*)0x600000000c3c = 0x0;
    *(uint8_t*)0x600000000c3b = 0x0;
    *(uint8_t*)0x600000000c3a = 0x0;
    *(uint8_t*)0x600000000c39 = 0x0;
    *(uint8_t*)0x600000000c38 = 0x0;
    *(uint8_t*)0x600000000c37 = 0x0;
    *(uint8_t*)0x600000000c36 = 0x0;
    *(uint8_t*)0x600000000c35 = 0x0;
    *(uint8_t*)0x600000000c34 = 0x0;
    *(uint8_t*)0x600000000c33 = 0x0;
    *(uint8_t*)0x600000000c32 = 0x0;
    *(uint8_t*)0x600000000c31 = 0x0;
    *(uint128_t*)0x600000000c30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000c4f = 0x0;
    *(uint8_t*)0x600000000c4e = 0x0;
    *(uint8_t*)0x600000000c4d = 0x0;
    *(uint8_t*)0x600000000c4c = 0x0;
    *(uint8_t*)0x600000000c4b = 0x0;
    *(uint8_t*)0x600000000c4a = 0x0;
    *(uint8_t*)0x600000000c49 = 0x0;
    *(uint8_t*)0x600000000c48 = 0x0;
    *(uint8_t*)0x600000000c47 = 0x0;
    *(uint8_t*)0x600000000c46 = 0x0;
    *(uint8_t*)0x600000000c45 = 0x0;
    *(uint8_t*)0x600000000c44 = 0x0;
    *(uint8_t*)0x600000000c43 = 0x0;
    *(uint8_t*)0x600000000c42 = 0x0;
    *(uint8_t*)0x600000000c41 = 0x0;
    *(uint128_t*)0x600000000c40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000c5f = 0x0;
    *(uint8_t*)0x600000000c5e = 0x0;
    *(uint8_t*)0x600000000c5d = 0x0;
    *(uint8_t*)0x600000000c5c = 0x0;
    *(uint8_t*)0x600000000c5b = 0x0;
    *(uint8_t*)0x600000000c5a = 0x0;
    *(uint8_t*)0x600000000c59 = 0x0;
    *(uint8_t*)0x600000000c58 = 0x0;
    *(uint8_t*)0x600000000c57 = 0x0;
    *(uint8_t*)0x600000000c56 = 0x0;
    *(uint8_t*)0x600000000c55 = 0x0;
    *(uint8_t*)0x600000000c54 = 0x0;
    *(uint8_t*)0x600000000c53 = 0x0;
    *(uint8_t*)0x600000000c52 = 0x0;
    *(uint8_t*)0x600000000c51 = 0x0;
    *(uint128_t*)0x600000000c50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000c6f = 0x0;
    *(uint8_t*)0x600000000c6e = 0x0;
    *(uint8_t*)0x600000000c6d = 0x0;
    *(uint8_t*)0x600000000c6c = 0x0;
    *(uint8_t*)0x600000000c6b = 0x0;
    *(uint8_t*)0x600000000c6a = 0x0;
    *(uint8_t*)0x600000000c69 = 0x0;
    *(uint8_t*)0x600000000c68 = 0x0;
    *(uint8_t*)0x600000000c67 = 0x0;
    *(uint8_t*)0x600000000c66 = 0x0;
    *(uint8_t*)0x600000000c65 = 0x0;
    *(uint8_t*)0x600000000c64 = 0x0;
    *(uint8_t*)0x600000000c63 = 0x0;
    *(uint8_t*)0x600000000c62 = 0x0;
    *(uint8_t*)0x600000000c61 = 0x0;
    *(uint128_t*)0x600000000c60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000c7f = 0x0;
    *(uint8_t*)0x600000000c7e = 0x0;
    *(uint8_t*)0x600000000c7d = 0x0;
    *(uint8_t*)0x600000000c7c = 0x0;
    *(uint8_t*)0x600000000c7b = 0x0;
    *(uint8_t*)0x600000000c7a = 0x0;
    *(uint8_t*)0x600000000c79 = 0x0;
    *(uint8_t*)0x600000000c78 = 0x0;
    *(uint8_t*)0x600000000c77 = 0x0;
    *(uint8_t*)0x600000000c76 = 0x0;
    *(uint8_t*)0x600000000c75 = 0x0;
    *(uint8_t*)0x600000000c74 = 0x0;
    *(uint8_t*)0x600000000c73 = 0x0;
    *(uint8_t*)0x600000000c72 = 0x0;
    *(uint8_t*)0x600000000c71 = 0x0;
    *(uint128_t*)0x600000000c70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000c8f = 0x0;
    *(uint8_t*)0x600000000c8e = 0x0;
    *(uint8_t*)0x600000000c8d = 0x0;
    *(uint8_t*)0x600000000c8c = 0x0;
    *(uint8_t*)0x600000000c8b = 0x0;
    *(uint8_t*)0x600000000c8a = 0x0;
    *(uint8_t*)0x600000000c89 = 0x0;
    *(uint8_t*)0x600000000c88 = 0x0;
    *(uint8_t*)0x600000000c87 = 0x0;
    *(uint8_t*)0x600000000c86 = 0x0;
    *(uint8_t*)0x600000000c85 = 0x0;
    *(uint8_t*)0x600000000c84 = 0x0;
    *(uint8_t*)0x600000000c83 = 0x0;
    *(uint8_t*)0x600000000c82 = 0x0;
    *(uint8_t*)0x600000000c81 = 0x0;
    *(uint128_t*)0x600000000c80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000c9f = 0x0;
    *(uint8_t*)0x600000000c9e = 0x0;
    *(uint8_t*)0x600000000c9d = 0x0;
    *(uint8_t*)0x600000000c9c = 0x0;
    *(uint8_t*)0x600000000c9b = 0x0;
    *(uint8_t*)0x600000000c9a = 0x0;
    *(uint8_t*)0x600000000c99 = 0x0;
    *(uint8_t*)0x600000000c98 = 0x0;
    *(uint8_t*)0x600000000c97 = 0x0;
    *(uint8_t*)0x600000000c96 = 0x0;
    *(uint8_t*)0x600000000c95 = 0x0;
    *(uint8_t*)0x600000000c94 = 0x0;
    *(uint8_t*)0x600000000c93 = 0x0;
    *(uint8_t*)0x600000000c92 = 0x0;
    *(uint8_t*)0x600000000c91 = 0x0;
    *(uint128_t*)0x600000000c90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000caf = 0x0;
    *(uint8_t*)0x600000000cae = 0x0;
    *(uint8_t*)0x600000000cad = 0x0;
    *(uint8_t*)0x600000000cac = 0x0;
    *(uint8_t*)0x600000000cab = 0x0;
    *(uint8_t*)0x600000000caa = 0x0;
    *(uint8_t*)0x600000000ca9 = 0x0;
    *(uint8_t*)0x600000000ca8 = 0x0;
    *(uint8_t*)0x600000000ca7 = 0x0;
    *(uint8_t*)0x600000000ca6 = 0x0;
    *(uint8_t*)0x600000000ca5 = 0x0;
    *(uint8_t*)0x600000000ca4 = 0x0;
    *(uint8_t*)0x600000000ca3 = 0x0;
    *(uint8_t*)0x600000000ca2 = 0x0;
    *(uint8_t*)0x600000000ca1 = 0x0;
    *(uint128_t*)0x600000000ca0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t280;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000cbf = 0x0;
    *(uint8_t*)0x600000000cbe = 0x0;
    *(uint8_t*)0x600000000cbd = 0x0;
    *(uint8_t*)0x600000000cbc = 0x0;
    *(uint8_t*)0x600000000cbb = 0x0;
    *(uint8_t*)0x600000000cba = 0x0;
    *(uint8_t*)0x600000000cb9 = 0x0;
    *(uint8_t*)0x600000000cb8 = 0x0;
    *(uint8_t*)0x600000000cb7 = 0x0;
    *(uint8_t*)0x600000000cb6 = 0x0;
    *(uint8_t*)0x600000000cb5 = 0x0;
    *(uint8_t*)0x600000000cb4 = 0x0;
    *(uint8_t*)0x600000000cb3 = 0x0;
    *(uint8_t*)0x600000000cb2 = 0x0;
    *(uint8_t*)0x600000000cb1 = 0x0;
    *(uint128_t*)0x600000000cb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000ccf = 0x0;
    *(uint8_t*)0x600000000cce = 0x0;
    *(uint8_t*)0x600000000ccd = 0x0;
    *(uint8_t*)0x600000000ccc = 0x0;
    *(uint8_t*)0x600000000ccb = 0x0;
    *(uint8_t*)0x600000000cca = 0x0;
    *(uint8_t*)0x600000000cc9 = 0x0;
    *(uint8_t*)0x600000000cc8 = 0x0;
    *(uint8_t*)0x600000000cc7 = 0x0;
    *(uint8_t*)0x600000000cc6 = 0x0;
    *(uint8_t*)0x600000000cc5 = 0x0;
    *(uint8_t*)0x600000000cc4 = 0x0;
    *(uint8_t*)0x600000000cc3 = 0x0;
    *(uint8_t*)0x600000000cc2 = 0x0;
    *(uint8_t*)0x600000000cc1 = 0x0;
    *(uint128_t*)0x600000000cc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000cdf = 0x0;
    *(uint8_t*)0x600000000cde = 0x0;
    *(uint8_t*)0x600000000cdd = 0x0;
    *(uint8_t*)0x600000000cdc = 0x0;
    *(uint8_t*)0x600000000cdb = 0x0;
    *(uint8_t*)0x600000000cda = 0x0;
    *(uint8_t*)0x600000000cd9 = 0x0;
    *(uint8_t*)0x600000000cd8 = 0x0;
    *(uint8_t*)0x600000000cd7 = 0x0;
    *(uint8_t*)0x600000000cd6 = 0x0;
    *(uint8_t*)0x600000000cd5 = 0x0;
    *(uint8_t*)0x600000000cd4 = 0x0;
    *(uint8_t*)0x600000000cd3 = 0x0;
    *(uint8_t*)0x600000000cd2 = 0x0;
    *(uint8_t*)0x600000000cd1 = 0x0;
    *(uint128_t*)0x600000000cd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000cef = 0x0;
    *(uint8_t*)0x600000000cee = 0x0;
    *(uint8_t*)0x600000000ced = 0x0;
    *(uint8_t*)0x600000000cec = 0x0;
    *(uint8_t*)0x600000000ceb = 0x0;
    *(uint8_t*)0x600000000cea = 0x0;
    *(uint8_t*)0x600000000ce9 = 0x0;
    *(uint8_t*)0x600000000ce8 = 0x0;
    *(uint8_t*)0x600000000ce7 = 0x0;
    *(uint8_t*)0x600000000ce6 = 0x0;
    *(uint8_t*)0x600000000ce5 = 0x0;
    *(uint8_t*)0x600000000ce4 = 0x0;
    *(uint8_t*)0x600000000ce3 = 0x0;
    *(uint8_t*)0x600000000ce2 = 0x0;
    *(uint8_t*)0x600000000ce1 = 0x0;
    *(uint128_t*)0x600000000ce0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000cff = 0x0;
    *(uint8_t*)0x600000000cfe = 0x0;
    *(uint8_t*)0x600000000cfd = 0x0;
    *(uint8_t*)0x600000000cfc = 0x0;
    *(uint8_t*)0x600000000cfb = 0x0;
    *(uint8_t*)0x600000000cfa = 0x0;
    *(uint8_t*)0x600000000cf9 = 0x0;
    *(uint8_t*)0x600000000cf8 = 0x0;
    *(uint8_t*)0x600000000cf7 = 0x0;
    *(uint8_t*)0x600000000cf6 = 0x0;
    *(uint8_t*)0x600000000cf5 = 0x0;
    *(uint8_t*)0x600000000cf4 = 0x0;
    *(uint8_t*)0x600000000cf3 = 0x0;
    *(uint8_t*)0x600000000cf2 = 0x0;
    *(uint8_t*)0x600000000cf1 = 0x0;
    *(uint128_t*)0x600000000cf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000d0f = 0x0;
    *(uint8_t*)0x600000000d0e = 0x0;
    *(uint8_t*)0x600000000d0d = 0x0;
    *(uint8_t*)0x600000000d0c = 0x0;
    *(uint8_t*)0x600000000d0b = 0x0;
    *(uint8_t*)0x600000000d0a = 0x0;
    *(uint8_t*)0x600000000d09 = 0x0;
    *(uint8_t*)0x600000000d08 = 0x0;
    *(uint8_t*)0x600000000d07 = 0x0;
    *(uint8_t*)0x600000000d06 = 0x0;
    *(uint8_t*)0x600000000d05 = 0x0;
    *(uint8_t*)0x600000000d04 = 0x0;
    *(uint8_t*)0x600000000d03 = 0x0;
    *(uint8_t*)0x600000000d02 = 0x0;
    *(uint8_t*)0x600000000d01 = 0x0;
    *(uint128_t*)0x600000000d00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000d1f = 0x0;
    *(uint8_t*)0x600000000d1e = 0x0;
    *(uint8_t*)0x600000000d1d = 0x0;
    *(uint8_t*)0x600000000d1c = 0x0;
    *(uint8_t*)0x600000000d1b = 0x0;
    *(uint8_t*)0x600000000d1a = 0x0;
    *(uint8_t*)0x600000000d19 = 0x0;
    *(uint8_t*)0x600000000d18 = 0x0;
    *(uint8_t*)0x600000000d17 = 0x0;
    *(uint8_t*)0x600000000d16 = 0x0;
    *(uint8_t*)0x600000000d15 = 0x0;
    *(uint8_t*)0x600000000d14 = 0x0;
    *(uint8_t*)0x600000000d13 = 0x0;
    *(uint8_t*)0x600000000d12 = 0x0;
    *(uint8_t*)0x600000000d11 = 0x0;
    *(uint128_t*)0x600000000d10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000d2f = 0x0;
    *(uint8_t*)0x600000000d2e = 0x0;
    *(uint8_t*)0x600000000d2d = 0x0;
    *(uint8_t*)0x600000000d2c = 0x0;
    *(uint8_t*)0x600000000d2b = 0x0;
    *(uint8_t*)0x600000000d2a = 0x0;
    *(uint8_t*)0x600000000d29 = 0x0;
    *(uint8_t*)0x600000000d28 = 0x0;
    *(uint8_t*)0x600000000d27 = 0x0;
    *(uint8_t*)0x600000000d26 = 0x0;
    *(uint8_t*)0x600000000d25 = 0x0;
    *(uint8_t*)0x600000000d24 = 0x0;
    *(uint8_t*)0x600000000d23 = 0x0;
    *(uint8_t*)0x600000000d22 = 0x0;
    *(uint8_t*)0x600000000d21 = 0x0;
    *(uint128_t*)0x600000000d20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t283;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000d3f = 0x0;
    *(uint8_t*)0x600000000d3e = 0x0;
    *(uint8_t*)0x600000000d3d = 0x0;
    *(uint8_t*)0x600000000d3c = 0x0;
    *(uint8_t*)0x600000000d3b = 0x0;
    *(uint8_t*)0x600000000d3a = 0x0;
    *(uint8_t*)0x600000000d39 = 0x0;
    *(uint8_t*)0x600000000d38 = 0x0;
    *(uint8_t*)0x600000000d37 = 0x0;
    *(uint8_t*)0x600000000d36 = 0x0;
    *(uint8_t*)0x600000000d35 = 0x0;
    *(uint8_t*)0x600000000d34 = 0x0;
    *(uint8_t*)0x600000000d33 = 0x0;
    *(uint8_t*)0x600000000d32 = 0x0;
    *(uint8_t*)0x600000000d31 = 0x0;
    *(uint128_t*)0x600000000d30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000d4f = 0x0;
    *(uint8_t*)0x600000000d4e = 0x0;
    *(uint8_t*)0x600000000d4d = 0x0;
    *(uint8_t*)0x600000000d4c = 0x0;
    *(uint8_t*)0x600000000d4b = 0x0;
    *(uint8_t*)0x600000000d4a = 0x0;
    *(uint8_t*)0x600000000d49 = 0x0;
    *(uint8_t*)0x600000000d48 = 0x0;
    *(uint8_t*)0x600000000d47 = 0x0;
    *(uint8_t*)0x600000000d46 = 0x0;
    *(uint8_t*)0x600000000d45 = 0x0;
    *(uint8_t*)0x600000000d44 = 0x0;
    *(uint8_t*)0x600000000d43 = 0x0;
    *(uint8_t*)0x600000000d42 = 0x0;
    *(uint8_t*)0x600000000d41 = 0x0;
    *(uint128_t*)0x600000000d40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000d5f = 0x0;
    *(uint8_t*)0x600000000d5e = 0x0;
    *(uint8_t*)0x600000000d5d = 0x0;
    *(uint8_t*)0x600000000d5c = 0x0;
    *(uint8_t*)0x600000000d5b = 0x0;
    *(uint8_t*)0x600000000d5a = 0x0;
    *(uint8_t*)0x600000000d59 = 0x0;
    *(uint8_t*)0x600000000d58 = 0x0;
    *(uint8_t*)0x600000000d57 = 0x0;
    *(uint8_t*)0x600000000d56 = 0x0;
    *(uint8_t*)0x600000000d55 = 0x0;
    *(uint8_t*)0x600000000d54 = 0x0;
    *(uint8_t*)0x600000000d53 = 0x0;
    *(uint8_t*)0x600000000d52 = 0x0;
    *(uint8_t*)0x600000000d51 = 0x0;
    *(uint128_t*)0x600000000d50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000d6f = 0x0;
    *(uint8_t*)0x600000000d6e = 0x0;
    *(uint8_t*)0x600000000d6d = 0x0;
    *(uint8_t*)0x600000000d6c = 0x0;
    *(uint8_t*)0x600000000d6b = 0x0;
    *(uint8_t*)0x600000000d6a = 0x0;
    *(uint8_t*)0x600000000d69 = 0x0;
    *(uint8_t*)0x600000000d68 = 0x0;
    *(uint8_t*)0x600000000d67 = 0x0;
    *(uint8_t*)0x600000000d66 = 0x0;
    *(uint8_t*)0x600000000d65 = 0x0;
    *(uint8_t*)0x600000000d64 = 0x0;
    *(uint8_t*)0x600000000d63 = 0x0;
    *(uint8_t*)0x600000000d62 = 0x0;
    *(uint8_t*)0x600000000d61 = 0x0;
    *(uint128_t*)0x600000000d60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000d7f = 0x0;
    *(uint8_t*)0x600000000d7e = 0x0;
    *(uint8_t*)0x600000000d7d = 0x0;
    *(uint8_t*)0x600000000d7c = 0x0;
    *(uint8_t*)0x600000000d7b = 0x0;
    *(uint8_t*)0x600000000d7a = 0x0;
    *(uint8_t*)0x600000000d79 = 0x0;
    *(uint8_t*)0x600000000d78 = 0x0;
    *(uint8_t*)0x600000000d77 = 0x0;
    *(uint8_t*)0x600000000d76 = 0x0;
    *(uint8_t*)0x600000000d75 = 0x0;
    *(uint8_t*)0x600000000d74 = 0x0;
    *(uint8_t*)0x600000000d73 = 0x0;
    *(uint8_t*)0x600000000d72 = 0x0;
    *(uint8_t*)0x600000000d71 = 0x0;
    *(uint128_t*)0x600000000d70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000d8f = 0x0;
    *(uint8_t*)0x600000000d8e = 0x0;
    *(uint8_t*)0x600000000d8d = 0x0;
    *(uint8_t*)0x600000000d8c = 0x0;
    *(uint8_t*)0x600000000d8b = 0x0;
    *(uint8_t*)0x600000000d8a = 0x0;
    *(uint8_t*)0x600000000d89 = 0x0;
    *(uint8_t*)0x600000000d88 = 0x0;
    *(uint8_t*)0x600000000d87 = 0x0;
    *(uint8_t*)0x600000000d86 = 0x0;
    *(uint8_t*)0x600000000d85 = 0x0;
    *(uint8_t*)0x600000000d84 = 0x0;
    *(uint8_t*)0x600000000d83 = 0x0;
    *(uint8_t*)0x600000000d82 = 0x0;
    *(uint8_t*)0x600000000d81 = 0x0;
    *(uint128_t*)0x600000000d80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000d9f = 0x0;
    *(uint8_t*)0x600000000d9e = 0x0;
    *(uint8_t*)0x600000000d9d = 0x0;
    *(uint8_t*)0x600000000d9c = 0x0;
    *(uint8_t*)0x600000000d9b = 0x0;
    *(uint8_t*)0x600000000d9a = 0x0;
    *(uint8_t*)0x600000000d99 = 0x0;
    *(uint8_t*)0x600000000d98 = 0x0;
    *(uint8_t*)0x600000000d97 = 0x0;
    *(uint8_t*)0x600000000d96 = 0x0;
    *(uint8_t*)0x600000000d95 = 0x0;
    *(uint8_t*)0x600000000d94 = 0x0;
    *(uint8_t*)0x600000000d93 = 0x0;
    *(uint8_t*)0x600000000d92 = 0x0;
    *(uint8_t*)0x600000000d91 = 0x0;
    *(uint128_t*)0x600000000d90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000daf = 0x0;
    *(uint8_t*)0x600000000dae = 0x0;
    *(uint8_t*)0x600000000dad = 0x0;
    *(uint8_t*)0x600000000dac = 0x0;
    *(uint8_t*)0x600000000dab = 0x0;
    *(uint8_t*)0x600000000daa = 0x0;
    *(uint8_t*)0x600000000da9 = 0x0;
    *(uint8_t*)0x600000000da8 = 0x0;
    *(uint8_t*)0x600000000da7 = 0x0;
    *(uint8_t*)0x600000000da6 = 0x0;
    *(uint8_t*)0x600000000da5 = 0x0;
    *(uint8_t*)0x600000000da4 = 0x0;
    *(uint8_t*)0x600000000da3 = 0x0;
    *(uint8_t*)0x600000000da2 = 0x0;
    *(uint8_t*)0x600000000da1 = 0x0;
    *(uint128_t*)0x600000000da0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t286;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000dbf = 0x0;
    *(uint8_t*)0x600000000dbe = 0x0;
    *(uint8_t*)0x600000000dbd = 0x0;
    *(uint8_t*)0x600000000dbc = 0x0;
    *(uint8_t*)0x600000000dbb = 0x0;
    *(uint8_t*)0x600000000dba = 0x0;
    *(uint8_t*)0x600000000db9 = 0x0;
    *(uint8_t*)0x600000000db8 = 0x0;
    *(uint8_t*)0x600000000db7 = 0x0;
    *(uint8_t*)0x600000000db6 = 0x0;
    *(uint8_t*)0x600000000db5 = 0x0;
    *(uint8_t*)0x600000000db4 = 0x0;
    *(uint8_t*)0x600000000db3 = 0x0;
    *(uint8_t*)0x600000000db2 = 0x0;
    *(uint8_t*)0x600000000db1 = 0x0;
    *(uint128_t*)0x600000000db0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000dcf = 0x0;
    *(uint8_t*)0x600000000dce = 0x0;
    *(uint8_t*)0x600000000dcd = 0x0;
    *(uint8_t*)0x600000000dcc = 0x0;
    *(uint8_t*)0x600000000dcb = 0x0;
    *(uint8_t*)0x600000000dca = 0x0;
    *(uint8_t*)0x600000000dc9 = 0x0;
    *(uint8_t*)0x600000000dc8 = 0x0;
    *(uint8_t*)0x600000000dc7 = 0x0;
    *(uint8_t*)0x600000000dc6 = 0x0;
    *(uint8_t*)0x600000000dc5 = 0x0;
    *(uint8_t*)0x600000000dc4 = 0x0;
    *(uint8_t*)0x600000000dc3 = 0x0;
    *(uint8_t*)0x600000000dc2 = 0x0;
    *(uint8_t*)0x600000000dc1 = 0x0;
    *(uint128_t*)0x600000000dc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000ddf = 0x0;
    *(uint8_t*)0x600000000dde = 0x0;
    *(uint8_t*)0x600000000ddd = 0x0;
    *(uint8_t*)0x600000000ddc = 0x0;
    *(uint8_t*)0x600000000ddb = 0x0;
    *(uint8_t*)0x600000000dda = 0x0;
    *(uint8_t*)0x600000000dd9 = 0x0;
    *(uint8_t*)0x600000000dd8 = 0x0;
    *(uint8_t*)0x600000000dd7 = 0x0;
    *(uint8_t*)0x600000000dd6 = 0x0;
    *(uint8_t*)0x600000000dd5 = 0x0;
    *(uint8_t*)0x600000000dd4 = 0x0;
    *(uint8_t*)0x600000000dd3 = 0x0;
    *(uint8_t*)0x600000000dd2 = 0x0;
    *(uint8_t*)0x600000000dd1 = 0x0;
    *(uint128_t*)0x600000000dd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000def = 0x0;
    *(uint8_t*)0x600000000dee = 0x0;
    *(uint8_t*)0x600000000ded = 0x0;
    *(uint8_t*)0x600000000dec = 0x0;
    *(uint8_t*)0x600000000deb = 0x0;
    *(uint8_t*)0x600000000dea = 0x0;
    *(uint8_t*)0x600000000de9 = 0x0;
    *(uint8_t*)0x600000000de8 = 0x0;
    *(uint8_t*)0x600000000de7 = 0x0;
    *(uint8_t*)0x600000000de6 = 0x0;
    *(uint8_t*)0x600000000de5 = 0x0;
    *(uint8_t*)0x600000000de4 = 0x0;
    *(uint8_t*)0x600000000de3 = 0x0;
    *(uint8_t*)0x600000000de2 = 0x0;
    *(uint8_t*)0x600000000de1 = 0x0;
    *(uint128_t*)0x600000000de0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000dff = 0x0;
    *(uint8_t*)0x600000000dfe = 0x0;
    *(uint8_t*)0x600000000dfd = 0x0;
    *(uint8_t*)0x600000000dfc = 0x0;
    *(uint8_t*)0x600000000dfb = 0x0;
    *(uint8_t*)0x600000000dfa = 0x0;
    *(uint8_t*)0x600000000df9 = 0x0;
    *(uint8_t*)0x600000000df8 = 0x0;
    *(uint8_t*)0x600000000df7 = 0x0;
    *(uint8_t*)0x600000000df6 = 0x0;
    *(uint8_t*)0x600000000df5 = 0x0;
    *(uint8_t*)0x600000000df4 = 0x0;
    *(uint8_t*)0x600000000df3 = 0x0;
    *(uint8_t*)0x600000000df2 = 0x0;
    *(uint8_t*)0x600000000df1 = 0x0;
    *(uint128_t*)0x600000000df0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000e0f = 0x0;
    *(uint8_t*)0x600000000e0e = 0x0;
    *(uint8_t*)0x600000000e0d = 0x0;
    *(uint8_t*)0x600000000e0c = 0x0;
    *(uint8_t*)0x600000000e0b = 0x0;
    *(uint8_t*)0x600000000e0a = 0x0;
    *(uint8_t*)0x600000000e09 = 0x0;
    *(uint8_t*)0x600000000e08 = 0x0;
    *(uint8_t*)0x600000000e07 = 0x0;
    *(uint8_t*)0x600000000e06 = 0x0;
    *(uint8_t*)0x600000000e05 = 0x0;
    *(uint8_t*)0x600000000e04 = 0x0;
    *(uint8_t*)0x600000000e03 = 0x0;
    *(uint8_t*)0x600000000e02 = 0x0;
    *(uint8_t*)0x600000000e01 = 0x0;
    *(uint128_t*)0x600000000e00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000e1f = 0x0;
    *(uint8_t*)0x600000000e1e = 0x0;
    *(uint8_t*)0x600000000e1d = 0x0;
    *(uint8_t*)0x600000000e1c = 0x0;
    *(uint8_t*)0x600000000e1b = 0x0;
    *(uint8_t*)0x600000000e1a = 0x0;
    *(uint8_t*)0x600000000e19 = 0x0;
    *(uint8_t*)0x600000000e18 = 0x0;
    *(uint8_t*)0x600000000e17 = 0x0;
    *(uint8_t*)0x600000000e16 = 0x0;
    *(uint8_t*)0x600000000e15 = 0x0;
    *(uint8_t*)0x600000000e14 = 0x0;
    *(uint8_t*)0x600000000e13 = 0x0;
    *(uint8_t*)0x600000000e12 = 0x0;
    *(uint8_t*)0x600000000e11 = 0x0;
    *(uint128_t*)0x600000000e10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000e2f = 0x0;
    *(uint8_t*)0x600000000e2e = 0x0;
    *(uint8_t*)0x600000000e2d = 0x0;
    *(uint8_t*)0x600000000e2c = 0x0;
    *(uint8_t*)0x600000000e2b = 0x0;
    *(uint8_t*)0x600000000e2a = 0x0;
    *(uint8_t*)0x600000000e29 = 0x0;
    *(uint8_t*)0x600000000e28 = 0x0;
    *(uint8_t*)0x600000000e27 = 0x0;
    *(uint8_t*)0x600000000e26 = 0x0;
    *(uint8_t*)0x600000000e25 = 0x0;
    *(uint8_t*)0x600000000e24 = 0x0;
    *(uint8_t*)0x600000000e23 = 0x0;
    *(uint8_t*)0x600000000e22 = 0x0;
    *(uint8_t*)0x600000000e21 = 0x0;
    *(uint128_t*)0x600000000e20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t289;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000e3f = 0x0;
    *(uint8_t*)0x600000000e3e = 0x0;
    *(uint8_t*)0x600000000e3d = 0x0;
    *(uint8_t*)0x600000000e3c = 0x0;
    *(uint8_t*)0x600000000e3b = 0x0;
    *(uint8_t*)0x600000000e3a = 0x0;
    *(uint8_t*)0x600000000e39 = 0x0;
    *(uint8_t*)0x600000000e38 = 0x0;
    *(uint8_t*)0x600000000e37 = 0x0;
    *(uint8_t*)0x600000000e36 = 0x0;
    *(uint8_t*)0x600000000e35 = 0x0;
    *(uint8_t*)0x600000000e34 = 0x0;
    *(uint8_t*)0x600000000e33 = 0x0;
    *(uint8_t*)0x600000000e32 = 0x0;
    *(uint8_t*)0x600000000e31 = 0x0;
    *(uint128_t*)0x600000000e30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000e4f = 0x0;
    *(uint8_t*)0x600000000e4e = 0x0;
    *(uint8_t*)0x600000000e4d = 0x0;
    *(uint8_t*)0x600000000e4c = 0x0;
    *(uint8_t*)0x600000000e4b = 0x0;
    *(uint8_t*)0x600000000e4a = 0x0;
    *(uint8_t*)0x600000000e49 = 0x0;
    *(uint8_t*)0x600000000e48 = 0x0;
    *(uint8_t*)0x600000000e47 = 0x0;
    *(uint8_t*)0x600000000e46 = 0x0;
    *(uint8_t*)0x600000000e45 = 0x0;
    *(uint8_t*)0x600000000e44 = 0x0;
    *(uint8_t*)0x600000000e43 = 0x0;
    *(uint8_t*)0x600000000e42 = 0x0;
    *(uint8_t*)0x600000000e41 = 0x0;
    *(uint128_t*)0x600000000e40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000e5f = 0x0;
    *(uint8_t*)0x600000000e5e = 0x0;
    *(uint8_t*)0x600000000e5d = 0x0;
    *(uint8_t*)0x600000000e5c = 0x0;
    *(uint8_t*)0x600000000e5b = 0x0;
    *(uint8_t*)0x600000000e5a = 0x0;
    *(uint8_t*)0x600000000e59 = 0x0;
    *(uint8_t*)0x600000000e58 = 0x0;
    *(uint8_t*)0x600000000e57 = 0x0;
    *(uint8_t*)0x600000000e56 = 0x0;
    *(uint8_t*)0x600000000e55 = 0x0;
    *(uint8_t*)0x600000000e54 = 0x0;
    *(uint8_t*)0x600000000e53 = 0x0;
    *(uint8_t*)0x600000000e52 = 0x0;
    *(uint8_t*)0x600000000e51 = 0x0;
    *(uint128_t*)0x600000000e50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000e6f = 0x0;
    *(uint8_t*)0x600000000e6e = 0x0;
    *(uint8_t*)0x600000000e6d = 0x0;
    *(uint8_t*)0x600000000e6c = 0x0;
    *(uint8_t*)0x600000000e6b = 0x0;
    *(uint8_t*)0x600000000e6a = 0x0;
    *(uint8_t*)0x600000000e69 = 0x0;
    *(uint8_t*)0x600000000e68 = 0x0;
    *(uint8_t*)0x600000000e67 = 0x0;
    *(uint8_t*)0x600000000e66 = 0x0;
    *(uint8_t*)0x600000000e65 = 0x0;
    *(uint8_t*)0x600000000e64 = 0x0;
    *(uint8_t*)0x600000000e63 = 0x0;
    *(uint8_t*)0x600000000e62 = 0x0;
    *(uint8_t*)0x600000000e61 = 0x0;
    *(uint128_t*)0x600000000e60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000e7f = 0x0;
    *(uint8_t*)0x600000000e7e = 0x0;
    *(uint8_t*)0x600000000e7d = 0x0;
    *(uint8_t*)0x600000000e7c = 0x0;
    *(uint8_t*)0x600000000e7b = 0x0;
    *(uint8_t*)0x600000000e7a = 0x0;
    *(uint8_t*)0x600000000e79 = 0x0;
    *(uint8_t*)0x600000000e78 = 0x0;
    *(uint8_t*)0x600000000e77 = 0x0;
    *(uint8_t*)0x600000000e76 = 0x0;
    *(uint8_t*)0x600000000e75 = 0x0;
    *(uint8_t*)0x600000000e74 = 0x0;
    *(uint8_t*)0x600000000e73 = 0x0;
    *(uint8_t*)0x600000000e72 = 0x0;
    *(uint8_t*)0x600000000e71 = 0x0;
    *(uint128_t*)0x600000000e70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000e8f = 0x0;
    *(uint8_t*)0x600000000e8e = 0x0;
    *(uint8_t*)0x600000000e8d = 0x0;
    *(uint8_t*)0x600000000e8c = 0x0;
    *(uint8_t*)0x600000000e8b = 0x0;
    *(uint8_t*)0x600000000e8a = 0x0;
    *(uint8_t*)0x600000000e89 = 0x0;
    *(uint8_t*)0x600000000e88 = 0x0;
    *(uint8_t*)0x600000000e87 = 0x0;
    *(uint8_t*)0x600000000e86 = 0x0;
    *(uint8_t*)0x600000000e85 = 0x0;
    *(uint8_t*)0x600000000e84 = 0x0;
    *(uint8_t*)0x600000000e83 = 0x0;
    *(uint8_t*)0x600000000e82 = 0x0;
    *(uint8_t*)0x600000000e81 = 0x0;
    *(uint128_t*)0x600000000e80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000e9f = 0x0;
    *(uint8_t*)0x600000000e9e = 0x0;
    *(uint8_t*)0x600000000e9d = 0x0;
    *(uint8_t*)0x600000000e9c = 0x0;
    *(uint8_t*)0x600000000e9b = 0x0;
    *(uint8_t*)0x600000000e9a = 0x0;
    *(uint8_t*)0x600000000e99 = 0x0;
    *(uint8_t*)0x600000000e98 = 0x0;
    *(uint8_t*)0x600000000e97 = 0x0;
    *(uint8_t*)0x600000000e96 = 0x0;
    *(uint8_t*)0x600000000e95 = 0x0;
    *(uint8_t*)0x600000000e94 = 0x0;
    *(uint8_t*)0x600000000e93 = 0x0;
    *(uint8_t*)0x600000000e92 = 0x0;
    *(uint8_t*)0x600000000e91 = 0x0;
    *(uint128_t*)0x600000000e90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000eaf = 0x0;
    *(uint8_t*)0x600000000eae = 0x0;
    *(uint8_t*)0x600000000ead = 0x0;
    *(uint8_t*)0x600000000eac = 0x0;
    *(uint8_t*)0x600000000eab = 0x0;
    *(uint8_t*)0x600000000eaa = 0x0;
    *(uint8_t*)0x600000000ea9 = 0x0;
    *(uint8_t*)0x600000000ea8 = 0x0;
    *(uint8_t*)0x600000000ea7 = 0x0;
    *(uint8_t*)0x600000000ea6 = 0x0;
    *(uint8_t*)0x600000000ea5 = 0x0;
    *(uint8_t*)0x600000000ea4 = 0x0;
    *(uint8_t*)0x600000000ea3 = 0x0;
    *(uint8_t*)0x600000000ea2 = 0x0;
    *(uint8_t*)0x600000000ea1 = 0x0;
    *(uint128_t*)0x600000000ea0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t292;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000ebf = 0x0;
    *(uint8_t*)0x600000000ebe = 0x0;
    *(uint8_t*)0x600000000ebd = 0x0;
    *(uint8_t*)0x600000000ebc = 0x0;
    *(uint8_t*)0x600000000ebb = 0x0;
    *(uint8_t*)0x600000000eba = 0x0;
    *(uint8_t*)0x600000000eb9 = 0x0;
    *(uint8_t*)0x600000000eb8 = 0x0;
    *(uint8_t*)0x600000000eb7 = 0x0;
    *(uint8_t*)0x600000000eb6 = 0x0;
    *(uint8_t*)0x600000000eb5 = 0x0;
    *(uint8_t*)0x600000000eb4 = 0x0;
    *(uint8_t*)0x600000000eb3 = 0x0;
    *(uint8_t*)0x600000000eb2 = 0x0;
    *(uint8_t*)0x600000000eb1 = 0x0;
    *(uint128_t*)0x600000000eb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000ecf = 0x0;
    *(uint8_t*)0x600000000ece = 0x0;
    *(uint8_t*)0x600000000ecd = 0x0;
    *(uint8_t*)0x600000000ecc = 0x0;
    *(uint8_t*)0x600000000ecb = 0x0;
    *(uint8_t*)0x600000000eca = 0x0;
    *(uint8_t*)0x600000000ec9 = 0x0;
    *(uint8_t*)0x600000000ec8 = 0x0;
    *(uint8_t*)0x600000000ec7 = 0x0;
    *(uint8_t*)0x600000000ec6 = 0x0;
    *(uint8_t*)0x600000000ec5 = 0x0;
    *(uint8_t*)0x600000000ec4 = 0x0;
    *(uint8_t*)0x600000000ec3 = 0x0;
    *(uint8_t*)0x600000000ec2 = 0x0;
    *(uint8_t*)0x600000000ec1 = 0x0;
    *(uint128_t*)0x600000000ec0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000edf = 0x0;
    *(uint8_t*)0x600000000ede = 0x0;
    *(uint8_t*)0x600000000edd = 0x0;
    *(uint8_t*)0x600000000edc = 0x0;
    *(uint8_t*)0x600000000edb = 0x0;
    *(uint8_t*)0x600000000eda = 0x0;
    *(uint8_t*)0x600000000ed9 = 0x0;
    *(uint8_t*)0x600000000ed8 = 0x0;
    *(uint8_t*)0x600000000ed7 = 0x0;
    *(uint8_t*)0x600000000ed6 = 0x0;
    *(uint8_t*)0x600000000ed5 = 0x0;
    *(uint8_t*)0x600000000ed4 = 0x0;
    *(uint8_t*)0x600000000ed3 = 0x0;
    *(uint8_t*)0x600000000ed2 = 0x0;
    *(uint8_t*)0x600000000ed1 = 0x0;
    *(uint128_t*)0x600000000ed0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000eef = 0x0;
    *(uint8_t*)0x600000000eee = 0x0;
    *(uint8_t*)0x600000000eed = 0x0;
    *(uint8_t*)0x600000000eec = 0x0;
    *(uint8_t*)0x600000000eeb = 0x0;
    *(uint8_t*)0x600000000eea = 0x0;
    *(uint8_t*)0x600000000ee9 = 0x0;
    *(uint8_t*)0x600000000ee8 = 0x0;
    *(uint8_t*)0x600000000ee7 = 0x0;
    *(uint8_t*)0x600000000ee6 = 0x0;
    *(uint8_t*)0x600000000ee5 = 0x0;
    *(uint8_t*)0x600000000ee4 = 0x0;
    *(uint8_t*)0x600000000ee3 = 0x0;
    *(uint8_t*)0x600000000ee2 = 0x0;
    *(uint8_t*)0x600000000ee1 = 0x0;
    *(uint128_t*)0x600000000ee0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000eff = 0x0;
    *(uint8_t*)0x600000000efe = 0x0;
    *(uint8_t*)0x600000000efd = 0x0;
    *(uint8_t*)0x600000000efc = 0x0;
    *(uint8_t*)0x600000000efb = 0x0;
    *(uint8_t*)0x600000000efa = 0x0;
    *(uint8_t*)0x600000000ef9 = 0x0;
    *(uint8_t*)0x600000000ef8 = 0x0;
    *(uint8_t*)0x600000000ef7 = 0x0;
    *(uint8_t*)0x600000000ef6 = 0x0;
    *(uint8_t*)0x600000000ef5 = 0x0;
    *(uint8_t*)0x600000000ef4 = 0x0;
    *(uint8_t*)0x600000000ef3 = 0x0;
    *(uint8_t*)0x600000000ef2 = 0x0;
    *(uint8_t*)0x600000000ef1 = 0x0;
    *(uint128_t*)0x600000000ef0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000f0f = 0x0;
    *(uint8_t*)0x600000000f0e = 0x0;
    *(uint8_t*)0x600000000f0d = 0x0;
    *(uint8_t*)0x600000000f0c = 0x0;
    *(uint8_t*)0x600000000f0b = 0x0;
    *(uint8_t*)0x600000000f0a = 0x0;
    *(uint8_t*)0x600000000f09 = 0x0;
    *(uint8_t*)0x600000000f08 = 0x0;
    *(uint8_t*)0x600000000f07 = 0x0;
    *(uint8_t*)0x600000000f06 = 0x0;
    *(uint8_t*)0x600000000f05 = 0x0;
    *(uint8_t*)0x600000000f04 = 0x0;
    *(uint8_t*)0x600000000f03 = 0x0;
    *(uint8_t*)0x600000000f02 = 0x0;
    *(uint8_t*)0x600000000f01 = 0x0;
    *(uint128_t*)0x600000000f00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000f1f = 0x0;
    *(uint8_t*)0x600000000f1e = 0x0;
    *(uint8_t*)0x600000000f1d = 0x0;
    *(uint8_t*)0x600000000f1c = 0x0;
    *(uint8_t*)0x600000000f1b = 0x0;
    *(uint8_t*)0x600000000f1a = 0x0;
    *(uint8_t*)0x600000000f19 = 0x0;
    *(uint8_t*)0x600000000f18 = 0x0;
    *(uint8_t*)0x600000000f17 = 0x0;
    *(uint8_t*)0x600000000f16 = 0x0;
    *(uint8_t*)0x600000000f15 = 0x0;
    *(uint8_t*)0x600000000f14 = 0x0;
    *(uint8_t*)0x600000000f13 = 0x0;
    *(uint8_t*)0x600000000f12 = 0x0;
    *(uint8_t*)0x600000000f11 = 0x0;
    *(uint128_t*)0x600000000f10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000f2f = 0x0;
    *(uint8_t*)0x600000000f2e = 0x0;
    *(uint8_t*)0x600000000f2d = 0x0;
    *(uint8_t*)0x600000000f2c = 0x0;
    *(uint8_t*)0x600000000f2b = 0x0;
    *(uint8_t*)0x600000000f2a = 0x0;
    *(uint8_t*)0x600000000f29 = 0x0;
    *(uint8_t*)0x600000000f28 = 0x0;
    *(uint8_t*)0x600000000f27 = 0x0;
    *(uint8_t*)0x600000000f26 = 0x0;
    *(uint8_t*)0x600000000f25 = 0x0;
    *(uint8_t*)0x600000000f24 = 0x0;
    *(uint8_t*)0x600000000f23 = 0x0;
    *(uint8_t*)0x600000000f22 = 0x0;
    *(uint8_t*)0x600000000f21 = 0x0;
    *(uint128_t*)0x600000000f20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t295;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000f3f = 0x0;
    *(uint8_t*)0x600000000f3e = 0x0;
    *(uint8_t*)0x600000000f3d = 0x0;
    *(uint8_t*)0x600000000f3c = 0x0;
    *(uint8_t*)0x600000000f3b = 0x0;
    *(uint8_t*)0x600000000f3a = 0x0;
    *(uint8_t*)0x600000000f39 = 0x0;
    *(uint8_t*)0x600000000f38 = 0x0;
    *(uint8_t*)0x600000000f37 = 0x0;
    *(uint8_t*)0x600000000f36 = 0x0;
    *(uint8_t*)0x600000000f35 = 0x0;
    *(uint8_t*)0x600000000f34 = 0x0;
    *(uint8_t*)0x600000000f33 = 0x0;
    *(uint8_t*)0x600000000f32 = 0x0;
    *(uint8_t*)0x600000000f31 = 0x0;
    *(uint128_t*)0x600000000f30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000f4f = 0x0;
    *(uint8_t*)0x600000000f4e = 0x0;
    *(uint8_t*)0x600000000f4d = 0x0;
    *(uint8_t*)0x600000000f4c = 0x0;
    *(uint8_t*)0x600000000f4b = 0x0;
    *(uint8_t*)0x600000000f4a = 0x0;
    *(uint8_t*)0x600000000f49 = 0x0;
    *(uint8_t*)0x600000000f48 = 0x0;
    *(uint8_t*)0x600000000f47 = 0x0;
    *(uint8_t*)0x600000000f46 = 0x0;
    *(uint8_t*)0x600000000f45 = 0x0;
    *(uint8_t*)0x600000000f44 = 0x0;
    *(uint8_t*)0x600000000f43 = 0x0;
    *(uint8_t*)0x600000000f42 = 0x0;
    *(uint8_t*)0x600000000f41 = 0x0;
    *(uint128_t*)0x600000000f40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000f5f = 0x0;
    *(uint8_t*)0x600000000f5e = 0x0;
    *(uint8_t*)0x600000000f5d = 0x0;
    *(uint8_t*)0x600000000f5c = 0x0;
    *(uint8_t*)0x600000000f5b = 0x0;
    *(uint8_t*)0x600000000f5a = 0x0;
    *(uint8_t*)0x600000000f59 = 0x0;
    *(uint8_t*)0x600000000f58 = 0x0;
    *(uint8_t*)0x600000000f57 = 0x0;
    *(uint8_t*)0x600000000f56 = 0x0;
    *(uint8_t*)0x600000000f55 = 0x0;
    *(uint8_t*)0x600000000f54 = 0x0;
    *(uint8_t*)0x600000000f53 = 0x0;
    *(uint8_t*)0x600000000f52 = 0x0;
    *(uint8_t*)0x600000000f51 = 0x0;
    *(uint128_t*)0x600000000f50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000f6f = 0x0;
    *(uint8_t*)0x600000000f6e = 0x0;
    *(uint8_t*)0x600000000f6d = 0x0;
    *(uint8_t*)0x600000000f6c = 0x0;
    *(uint8_t*)0x600000000f6b = 0x0;
    *(uint8_t*)0x600000000f6a = 0x0;
    *(uint8_t*)0x600000000f69 = 0x0;
    *(uint8_t*)0x600000000f68 = 0x0;
    *(uint8_t*)0x600000000f67 = 0x0;
    *(uint8_t*)0x600000000f66 = 0x0;
    *(uint8_t*)0x600000000f65 = 0x0;
    *(uint8_t*)0x600000000f64 = 0x0;
    *(uint8_t*)0x600000000f63 = 0x0;
    *(uint8_t*)0x600000000f62 = 0x0;
    *(uint8_t*)0x600000000f61 = 0x0;
    *(uint128_t*)0x600000000f60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000f7f = 0x0;
    *(uint8_t*)0x600000000f7e = 0x0;
    *(uint8_t*)0x600000000f7d = 0x0;
    *(uint8_t*)0x600000000f7c = 0x0;
    *(uint8_t*)0x600000000f7b = 0x0;
    *(uint8_t*)0x600000000f7a = 0x0;
    *(uint8_t*)0x600000000f79 = 0x0;
    *(uint8_t*)0x600000000f78 = 0x0;
    *(uint8_t*)0x600000000f77 = 0x0;
    *(uint8_t*)0x600000000f76 = 0x0;
    *(uint8_t*)0x600000000f75 = 0x0;
    *(uint8_t*)0x600000000f74 = 0x0;
    *(uint8_t*)0x600000000f73 = 0x0;
    *(uint8_t*)0x600000000f72 = 0x0;
    *(uint8_t*)0x600000000f71 = 0x0;
    *(uint128_t*)0x600000000f70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000f8f = 0x0;
    *(uint8_t*)0x600000000f8e = 0x0;
    *(uint8_t*)0x600000000f8d = 0x0;
    *(uint8_t*)0x600000000f8c = 0x0;
    *(uint8_t*)0x600000000f8b = 0x0;
    *(uint8_t*)0x600000000f8a = 0x0;
    *(uint8_t*)0x600000000f89 = 0x0;
    *(uint8_t*)0x600000000f88 = 0x0;
    *(uint8_t*)0x600000000f87 = 0x0;
    *(uint8_t*)0x600000000f86 = 0x0;
    *(uint8_t*)0x600000000f85 = 0x0;
    *(uint8_t*)0x600000000f84 = 0x0;
    *(uint8_t*)0x600000000f83 = 0x0;
    *(uint8_t*)0x600000000f82 = 0x0;
    *(uint8_t*)0x600000000f81 = 0x0;
    *(uint128_t*)0x600000000f80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000f9f = 0x0;
    *(uint8_t*)0x600000000f9e = 0x0;
    *(uint8_t*)0x600000000f9d = 0x0;
    *(uint8_t*)0x600000000f9c = 0x0;
    *(uint8_t*)0x600000000f9b = 0x0;
    *(uint8_t*)0x600000000f9a = 0x0;
    *(uint8_t*)0x600000000f99 = 0x0;
    *(uint8_t*)0x600000000f98 = 0x0;
    *(uint8_t*)0x600000000f97 = 0x0;
    *(uint8_t*)0x600000000f96 = 0x0;
    *(uint8_t*)0x600000000f95 = 0x0;
    *(uint8_t*)0x600000000f94 = 0x0;
    *(uint8_t*)0x600000000f93 = 0x0;
    *(uint8_t*)0x600000000f92 = 0x0;
    *(uint8_t*)0x600000000f91 = 0x0;
    *(uint128_t*)0x600000000f90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000faf = 0x0;
    *(uint8_t*)0x600000000fae = 0x0;
    *(uint8_t*)0x600000000fad = 0x0;
    *(uint8_t*)0x600000000fac = 0x0;
    *(uint8_t*)0x600000000fab = 0x0;
    *(uint8_t*)0x600000000faa = 0x0;
    *(uint8_t*)0x600000000fa9 = 0x0;
    *(uint8_t*)0x600000000fa8 = 0x0;
    *(uint8_t*)0x600000000fa7 = 0x0;
    *(uint8_t*)0x600000000fa6 = 0x0;
    *(uint8_t*)0x600000000fa5 = 0x0;
    *(uint8_t*)0x600000000fa4 = 0x0;
    *(uint8_t*)0x600000000fa3 = 0x0;
    *(uint8_t*)0x600000000fa2 = 0x0;
    *(uint8_t*)0x600000000fa1 = 0x0;
    *(uint128_t*)0x600000000fa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t298;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000fbf = 0x0;
    *(uint8_t*)0x600000000fbe = 0x0;
    *(uint8_t*)0x600000000fbd = 0x0;
    *(uint8_t*)0x600000000fbc = 0x0;
    *(uint8_t*)0x600000000fbb = 0x0;
    *(uint8_t*)0x600000000fba = 0x0;
    *(uint8_t*)0x600000000fb9 = 0x0;
    *(uint8_t*)0x600000000fb8 = 0x0;
    *(uint8_t*)0x600000000fb7 = 0x0;
    *(uint8_t*)0x600000000fb6 = 0x0;
    *(uint8_t*)0x600000000fb5 = 0x0;
    *(uint8_t*)0x600000000fb4 = 0x0;
    *(uint8_t*)0x600000000fb3 = 0x0;
    *(uint8_t*)0x600000000fb2 = 0x0;
    *(uint8_t*)0x600000000fb1 = 0x0;
    *(uint128_t*)0x600000000fb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000fcf = 0x0;
    *(uint8_t*)0x600000000fce = 0x0;
    *(uint8_t*)0x600000000fcd = 0x0;
    *(uint8_t*)0x600000000fcc = 0x0;
    *(uint8_t*)0x600000000fcb = 0x0;
    *(uint8_t*)0x600000000fca = 0x0;
    *(uint8_t*)0x600000000fc9 = 0x0;
    *(uint8_t*)0x600000000fc8 = 0x0;
    *(uint8_t*)0x600000000fc7 = 0x0;
    *(uint8_t*)0x600000000fc6 = 0x0;
    *(uint8_t*)0x600000000fc5 = 0x0;
    *(uint8_t*)0x600000000fc4 = 0x0;
    *(uint8_t*)0x600000000fc3 = 0x0;
    *(uint8_t*)0x600000000fc2 = 0x0;
    *(uint8_t*)0x600000000fc1 = 0x0;
    *(uint128_t*)0x600000000fc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000fdf = 0x0;
    *(uint8_t*)0x600000000fde = 0x0;
    *(uint8_t*)0x600000000fdd = 0x0;
    *(uint8_t*)0x600000000fdc = 0x0;
    *(uint8_t*)0x600000000fdb = 0x0;
    *(uint8_t*)0x600000000fda = 0x0;
    *(uint8_t*)0x600000000fd9 = 0x0;
    *(uint8_t*)0x600000000fd8 = 0x0;
    *(uint8_t*)0x600000000fd7 = 0x0;
    *(uint8_t*)0x600000000fd6 = 0x0;
    *(uint8_t*)0x600000000fd5 = 0x0;
    *(uint8_t*)0x600000000fd4 = 0x0;
    *(uint8_t*)0x600000000fd3 = 0x0;
    *(uint8_t*)0x600000000fd2 = 0x0;
    *(uint8_t*)0x600000000fd1 = 0x0;
    *(uint128_t*)0x600000000fd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000fef = 0x0;
    *(uint8_t*)0x600000000fee = 0x0;
    *(uint8_t*)0x600000000fed = 0x0;
    *(uint8_t*)0x600000000fec = 0x0;
    *(uint8_t*)0x600000000feb = 0x0;
    *(uint8_t*)0x600000000fea = 0x0;
    *(uint8_t*)0x600000000fe9 = 0x0;
    *(uint8_t*)0x600000000fe8 = 0x0;
    *(uint8_t*)0x600000000fe7 = 0x0;
    *(uint8_t*)0x600000000fe6 = 0x0;
    *(uint8_t*)0x600000000fe5 = 0x0;
    *(uint8_t*)0x600000000fe4 = 0x0;
    *(uint8_t*)0x600000000fe3 = 0x0;
    *(uint8_t*)0x600000000fe2 = 0x0;
    *(uint8_t*)0x600000000fe1 = 0x0;
    *(uint128_t*)0x600000000fe0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000fff = 0x0;
    *(uint8_t*)0x600000000ffe = 0x0;
    *(uint8_t*)0x600000000ffd = 0x0;
    *(uint8_t*)0x600000000ffc = 0x0;
    *(uint8_t*)0x600000000ffb = 0x0;
    *(uint8_t*)0x600000000ffa = 0x0;
    *(uint8_t*)0x600000000ff9 = 0x0;
    *(uint8_t*)0x600000000ff8 = 0x0;
    *(uint8_t*)0x600000000ff7 = 0x0;
    *(uint8_t*)0x600000000ff6 = 0x0;
    *(uint8_t*)0x600000000ff5 = 0x0;
    *(uint8_t*)0x600000000ff4 = 0x0;
    *(uint8_t*)0x600000000ff3 = 0x0;
    *(uint8_t*)0x600000000ff2 = 0x0;
    *(uint8_t*)0x600000000ff1 = 0x0;
    *(uint128_t*)0x600000000ff0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000100f = 0x0;
    *(uint8_t*)0x60000000100e = 0x0;
    *(uint8_t*)0x60000000100d = 0x0;
    *(uint8_t*)0x60000000100c = 0x0;
    *(uint8_t*)0x60000000100b = 0x0;
    *(uint8_t*)0x60000000100a = 0x0;
    *(uint8_t*)0x600000001009 = 0x0;
    *(uint8_t*)0x600000001008 = 0x0;
    *(uint8_t*)0x600000001007 = 0x0;
    *(uint8_t*)0x600000001006 = 0x0;
    *(uint8_t*)0x600000001005 = 0x0;
    *(uint8_t*)0x600000001004 = 0x0;
    *(uint8_t*)0x600000001003 = 0x0;
    *(uint8_t*)0x600000001002 = 0x0;
    *(uint8_t*)0x600000001001 = 0x0;
    *(uint128_t*)0x600000001000 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000101f = 0x0;
    *(uint8_t*)0x60000000101e = 0x0;
    *(uint8_t*)0x60000000101d = 0x0;
    *(uint8_t*)0x60000000101c = 0x0;
    *(uint8_t*)0x60000000101b = 0x0;
    *(uint8_t*)0x60000000101a = 0x0;
    *(uint8_t*)0x600000001019 = 0x0;
    *(uint8_t*)0x600000001018 = 0x0;
    *(uint8_t*)0x600000001017 = 0x0;
    *(uint8_t*)0x600000001016 = 0x0;
    *(uint8_t*)0x600000001015 = 0x0;
    *(uint8_t*)0x600000001014 = 0x0;
    *(uint8_t*)0x600000001013 = 0x0;
    *(uint8_t*)0x600000001012 = 0x0;
    *(uint8_t*)0x600000001011 = 0x0;
    *(uint128_t*)0x600000001010 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000102f = 0x0;
    *(uint8_t*)0x60000000102e = 0x0;
    *(uint8_t*)0x60000000102d = 0x0;
    *(uint8_t*)0x60000000102c = 0x0;
    *(uint8_t*)0x60000000102b = 0x0;
    *(uint8_t*)0x60000000102a = 0x0;
    *(uint8_t*)0x600000001029 = 0x0;
    *(uint8_t*)0x600000001028 = 0x0;
    *(uint8_t*)0x600000001027 = 0x0;
    *(uint8_t*)0x600000001026 = 0x0;
    *(uint8_t*)0x600000001025 = 0x0;
    *(uint8_t*)0x600000001024 = 0x0;
    *(uint8_t*)0x600000001023 = 0x0;
    *(uint8_t*)0x600000001022 = 0x0;
    *(uint8_t*)0x600000001021 = 0x0;
    *(uint128_t*)0x600000001020 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t301;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000103f = 0x0;
    *(uint8_t*)0x60000000103e = 0x0;
    *(uint8_t*)0x60000000103d = 0x0;
    *(uint8_t*)0x60000000103c = 0x0;
    *(uint8_t*)0x60000000103b = 0x0;
    *(uint8_t*)0x60000000103a = 0x0;
    *(uint8_t*)0x600000001039 = 0x0;
    *(uint8_t*)0x600000001038 = 0x0;
    *(uint8_t*)0x600000001037 = 0x0;
    *(uint8_t*)0x600000001036 = 0x0;
    *(uint8_t*)0x600000001035 = 0x0;
    *(uint8_t*)0x600000001034 = 0x0;
    *(uint8_t*)0x600000001033 = 0x0;
    *(uint8_t*)0x600000001032 = 0x0;
    *(uint8_t*)0x600000001031 = 0x0;
    *(uint128_t*)0x600000001030 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000104f = 0x0;
    *(uint8_t*)0x60000000104e = 0x0;
    *(uint8_t*)0x60000000104d = 0x0;
    *(uint8_t*)0x60000000104c = 0x0;
    *(uint8_t*)0x60000000104b = 0x0;
    *(uint8_t*)0x60000000104a = 0x0;
    *(uint8_t*)0x600000001049 = 0x0;
    *(uint8_t*)0x600000001048 = 0x0;
    *(uint8_t*)0x600000001047 = 0x0;
    *(uint8_t*)0x600000001046 = 0x0;
    *(uint8_t*)0x600000001045 = 0x0;
    *(uint8_t*)0x600000001044 = 0x0;
    *(uint8_t*)0x600000001043 = 0x0;
    *(uint8_t*)0x600000001042 = 0x0;
    *(uint8_t*)0x600000001041 = 0x0;
    *(uint128_t*)0x600000001040 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000105f = 0x0;
    *(uint8_t*)0x60000000105e = 0x0;
    *(uint8_t*)0x60000000105d = 0x0;
    *(uint8_t*)0x60000000105c = 0x0;
    *(uint8_t*)0x60000000105b = 0x0;
    *(uint8_t*)0x60000000105a = 0x0;
    *(uint8_t*)0x600000001059 = 0x0;
    *(uint8_t*)0x600000001058 = 0x0;
    *(uint8_t*)0x600000001057 = 0x0;
    *(uint8_t*)0x600000001056 = 0x0;
    *(uint8_t*)0x600000001055 = 0x0;
    *(uint8_t*)0x600000001054 = 0x0;
    *(uint8_t*)0x600000001053 = 0x0;
    *(uint8_t*)0x600000001052 = 0x0;
    *(uint8_t*)0x600000001051 = 0x0;
    *(uint128_t*)0x600000001050 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000106f = 0x0;
    *(uint8_t*)0x60000000106e = 0x0;
    *(uint8_t*)0x60000000106d = 0x0;
    *(uint8_t*)0x60000000106c = 0x0;
    *(uint8_t*)0x60000000106b = 0x0;
    *(uint8_t*)0x60000000106a = 0x0;
    *(uint8_t*)0x600000001069 = 0x0;
    *(uint8_t*)0x600000001068 = 0x0;
    *(uint8_t*)0x600000001067 = 0x0;
    *(uint8_t*)0x600000001066 = 0x0;
    *(uint8_t*)0x600000001065 = 0x0;
    *(uint8_t*)0x600000001064 = 0x0;
    *(uint8_t*)0x600000001063 = 0x0;
    *(uint8_t*)0x600000001062 = 0x0;
    *(uint8_t*)0x600000001061 = 0x0;
    *(uint128_t*)0x600000001060 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000107f = 0x0;
    *(uint8_t*)0x60000000107e = 0x0;
    *(uint8_t*)0x60000000107d = 0x0;
    *(uint8_t*)0x60000000107c = 0x0;
    *(uint8_t*)0x60000000107b = 0x0;
    *(uint8_t*)0x60000000107a = 0x0;
    *(uint8_t*)0x600000001079 = 0x0;
    *(uint8_t*)0x600000001078 = 0x0;
    *(uint8_t*)0x600000001077 = 0x0;
    *(uint8_t*)0x600000001076 = 0x0;
    *(uint8_t*)0x600000001075 = 0x0;
    *(uint8_t*)0x600000001074 = 0x0;
    *(uint8_t*)0x600000001073 = 0x0;
    *(uint8_t*)0x600000001072 = 0x0;
    *(uint8_t*)0x600000001071 = 0x0;
    *(uint128_t*)0x600000001070 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000108f = 0x0;
    *(uint8_t*)0x60000000108e = 0x0;
    *(uint8_t*)0x60000000108d = 0x0;
    *(uint8_t*)0x60000000108c = 0x0;
    *(uint8_t*)0x60000000108b = 0x0;
    *(uint8_t*)0x60000000108a = 0x0;
    *(uint8_t*)0x600000001089 = 0x0;
    *(uint8_t*)0x600000001088 = 0x0;
    *(uint8_t*)0x600000001087 = 0x0;
    *(uint8_t*)0x600000001086 = 0x0;
    *(uint8_t*)0x600000001085 = 0x0;
    *(uint8_t*)0x600000001084 = 0x0;
    *(uint8_t*)0x600000001083 = 0x0;
    *(uint8_t*)0x600000001082 = 0x0;
    *(uint8_t*)0x600000001081 = 0x0;
    *(uint128_t*)0x600000001080 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000109f = 0x0;
    *(uint8_t*)0x60000000109e = 0x0;
    *(uint8_t*)0x60000000109d = 0x0;
    *(uint8_t*)0x60000000109c = 0x0;
    *(uint8_t*)0x60000000109b = 0x0;
    *(uint8_t*)0x60000000109a = 0x0;
    *(uint8_t*)0x600000001099 = 0x0;
    *(uint8_t*)0x600000001098 = 0x0;
    *(uint8_t*)0x600000001097 = 0x0;
    *(uint8_t*)0x600000001096 = 0x0;
    *(uint8_t*)0x600000001095 = 0x0;
    *(uint8_t*)0x600000001094 = 0x0;
    *(uint8_t*)0x600000001093 = 0x0;
    *(uint8_t*)0x600000001092 = 0x0;
    *(uint8_t*)0x600000001091 = 0x0;
    *(uint128_t*)0x600000001090 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000010af = 0x0;
    *(uint8_t*)0x6000000010ae = 0x0;
    *(uint8_t*)0x6000000010ad = 0x0;
    *(uint8_t*)0x6000000010ac = 0x0;
    *(uint8_t*)0x6000000010ab = 0x0;
    *(uint8_t*)0x6000000010aa = 0x0;
    *(uint8_t*)0x6000000010a9 = 0x0;
    *(uint8_t*)0x6000000010a8 = 0x0;
    *(uint8_t*)0x6000000010a7 = 0x0;
    *(uint8_t*)0x6000000010a6 = 0x0;
    *(uint8_t*)0x6000000010a5 = 0x0;
    *(uint8_t*)0x6000000010a4 = 0x0;
    *(uint8_t*)0x6000000010a3 = 0x0;
    *(uint8_t*)0x6000000010a2 = 0x0;
    *(uint8_t*)0x6000000010a1 = 0x0;
    *(uint128_t*)0x6000000010a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t304;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000010bf = 0x0;
    *(uint8_t*)0x6000000010be = 0x0;
    *(uint8_t*)0x6000000010bd = 0x0;
    *(uint8_t*)0x6000000010bc = 0x0;
    *(uint8_t*)0x6000000010bb = 0x0;
    *(uint8_t*)0x6000000010ba = 0x0;
    *(uint8_t*)0x6000000010b9 = 0x0;
    *(uint8_t*)0x6000000010b8 = 0x0;
    *(uint8_t*)0x6000000010b7 = 0x0;
    *(uint8_t*)0x6000000010b6 = 0x0;
    *(uint8_t*)0x6000000010b5 = 0x0;
    *(uint8_t*)0x6000000010b4 = 0x0;
    *(uint8_t*)0x6000000010b3 = 0x0;
    *(uint8_t*)0x6000000010b2 = 0x0;
    *(uint8_t*)0x6000000010b1 = 0x0;
    *(uint128_t*)0x6000000010b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000010cf = 0x0;
    *(uint8_t*)0x6000000010ce = 0x0;
    *(uint8_t*)0x6000000010cd = 0x0;
    *(uint8_t*)0x6000000010cc = 0x0;
    *(uint8_t*)0x6000000010cb = 0x0;
    *(uint8_t*)0x6000000010ca = 0x0;
    *(uint8_t*)0x6000000010c9 = 0x0;
    *(uint8_t*)0x6000000010c8 = 0x0;
    *(uint8_t*)0x6000000010c7 = 0x0;
    *(uint8_t*)0x6000000010c6 = 0x0;
    *(uint8_t*)0x6000000010c5 = 0x0;
    *(uint8_t*)0x6000000010c4 = 0x0;
    *(uint8_t*)0x6000000010c3 = 0x0;
    *(uint8_t*)0x6000000010c2 = 0x0;
    *(uint8_t*)0x6000000010c1 = 0x0;
    *(uint128_t*)0x6000000010c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000010df = 0x0;
    *(uint8_t*)0x6000000010de = 0x0;
    *(uint8_t*)0x6000000010dd = 0x0;
    *(uint8_t*)0x6000000010dc = 0x0;
    *(uint8_t*)0x6000000010db = 0x0;
    *(uint8_t*)0x6000000010da = 0x0;
    *(uint8_t*)0x6000000010d9 = 0x0;
    *(uint8_t*)0x6000000010d8 = 0x0;
    *(uint8_t*)0x6000000010d7 = 0x0;
    *(uint8_t*)0x6000000010d6 = 0x0;
    *(uint8_t*)0x6000000010d5 = 0x0;
    *(uint8_t*)0x6000000010d4 = 0x0;
    *(uint8_t*)0x6000000010d3 = 0x0;
    *(uint8_t*)0x6000000010d2 = 0x0;
    *(uint8_t*)0x6000000010d1 = 0x0;
    *(uint128_t*)0x6000000010d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000010ef = 0x0;
    *(uint8_t*)0x6000000010ee = 0x0;
    *(uint8_t*)0x6000000010ed = 0x0;
    *(uint8_t*)0x6000000010ec = 0x0;
    *(uint8_t*)0x6000000010eb = 0x0;
    *(uint8_t*)0x6000000010ea = 0x0;
    *(uint8_t*)0x6000000010e9 = 0x0;
    *(uint8_t*)0x6000000010e8 = 0x0;
    *(uint8_t*)0x6000000010e7 = 0x0;
    *(uint8_t*)0x6000000010e6 = 0x0;
    *(uint8_t*)0x6000000010e5 = 0x0;
    *(uint8_t*)0x6000000010e4 = 0x0;
    *(uint8_t*)0x6000000010e3 = 0x0;
    *(uint8_t*)0x6000000010e2 = 0x0;
    *(uint8_t*)0x6000000010e1 = 0x0;
    *(uint128_t*)0x6000000010e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000010ff = 0x0;
    *(uint8_t*)0x6000000010fe = 0x0;
    *(uint8_t*)0x6000000010fd = 0x0;
    *(uint8_t*)0x6000000010fc = 0x0;
    *(uint8_t*)0x6000000010fb = 0x0;
    *(uint8_t*)0x6000000010fa = 0x0;
    *(uint8_t*)0x6000000010f9 = 0x0;
    *(uint8_t*)0x6000000010f8 = 0x0;
    *(uint8_t*)0x6000000010f7 = 0x0;
    *(uint8_t*)0x6000000010f6 = 0x0;
    *(uint8_t*)0x6000000010f5 = 0x0;
    *(uint8_t*)0x6000000010f4 = 0x0;
    *(uint8_t*)0x6000000010f3 = 0x0;
    *(uint8_t*)0x6000000010f2 = 0x0;
    *(uint8_t*)0x6000000010f1 = 0x0;
    *(uint128_t*)0x6000000010f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000110f = 0x0;
    *(uint8_t*)0x60000000110e = 0x0;
    *(uint8_t*)0x60000000110d = 0x0;
    *(uint8_t*)0x60000000110c = 0x0;
    *(uint8_t*)0x60000000110b = 0x0;
    *(uint8_t*)0x60000000110a = 0x0;
    *(uint8_t*)0x600000001109 = 0x0;
    *(uint8_t*)0x600000001108 = 0x0;
    *(uint8_t*)0x600000001107 = 0x0;
    *(uint8_t*)0x600000001106 = 0x0;
    *(uint8_t*)0x600000001105 = 0x0;
    *(uint8_t*)0x600000001104 = 0x0;
    *(uint8_t*)0x600000001103 = 0x0;
    *(uint8_t*)0x600000001102 = 0x0;
    *(uint8_t*)0x600000001101 = 0x0;
    *(uint128_t*)0x600000001100 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000111f = 0x0;
    *(uint8_t*)0x60000000111e = 0x0;
    *(uint8_t*)0x60000000111d = 0x0;
    *(uint8_t*)0x60000000111c = 0x0;
    *(uint8_t*)0x60000000111b = 0x0;
    *(uint8_t*)0x60000000111a = 0x0;
    *(uint8_t*)0x600000001119 = 0x0;
    *(uint8_t*)0x600000001118 = 0x0;
    *(uint8_t*)0x600000001117 = 0x0;
    *(uint8_t*)0x600000001116 = 0x0;
    *(uint8_t*)0x600000001115 = 0x0;
    *(uint8_t*)0x600000001114 = 0x0;
    *(uint8_t*)0x600000001113 = 0x0;
    *(uint8_t*)0x600000001112 = 0x0;
    *(uint8_t*)0x600000001111 = 0x0;
    *(uint128_t*)0x600000001110 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000112f = 0x0;
    *(uint8_t*)0x60000000112e = 0x0;
    *(uint8_t*)0x60000000112d = 0x0;
    *(uint8_t*)0x60000000112c = 0x0;
    *(uint8_t*)0x60000000112b = 0x0;
    *(uint8_t*)0x60000000112a = 0x0;
    *(uint8_t*)0x600000001129 = 0x0;
    *(uint8_t*)0x600000001128 = 0x0;
    *(uint8_t*)0x600000001127 = 0x0;
    *(uint8_t*)0x600000001126 = 0x0;
    *(uint8_t*)0x600000001125 = 0x0;
    *(uint8_t*)0x600000001124 = 0x0;
    *(uint8_t*)0x600000001123 = 0x0;
    *(uint8_t*)0x600000001122 = 0x0;
    *(uint8_t*)0x600000001121 = 0x0;
    *(uint128_t*)0x600000001120 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t307;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000113f = 0x0;
    *(uint8_t*)0x60000000113e = 0x0;
    *(uint8_t*)0x60000000113d = 0x0;
    *(uint8_t*)0x60000000113c = 0x0;
    *(uint8_t*)0x60000000113b = 0x0;
    *(uint8_t*)0x60000000113a = 0x0;
    *(uint8_t*)0x600000001139 = 0x0;
    *(uint8_t*)0x600000001138 = 0x0;
    *(uint8_t*)0x600000001137 = 0x0;
    *(uint8_t*)0x600000001136 = 0x0;
    *(uint8_t*)0x600000001135 = 0x0;
    *(uint8_t*)0x600000001134 = 0x0;
    *(uint8_t*)0x600000001133 = 0x0;
    *(uint8_t*)0x600000001132 = 0x0;
    *(uint8_t*)0x600000001131 = 0x0;
    *(uint128_t*)0x600000001130 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000114f = 0x0;
    *(uint8_t*)0x60000000114e = 0x0;
    *(uint8_t*)0x60000000114d = 0x0;
    *(uint8_t*)0x60000000114c = 0x0;
    *(uint8_t*)0x60000000114b = 0x0;
    *(uint8_t*)0x60000000114a = 0x0;
    *(uint8_t*)0x600000001149 = 0x0;
    *(uint8_t*)0x600000001148 = 0x0;
    *(uint8_t*)0x600000001147 = 0x0;
    *(uint8_t*)0x600000001146 = 0x0;
    *(uint8_t*)0x600000001145 = 0x0;
    *(uint8_t*)0x600000001144 = 0x0;
    *(uint8_t*)0x600000001143 = 0x0;
    *(uint8_t*)0x600000001142 = 0x0;
    *(uint8_t*)0x600000001141 = 0x0;
    *(uint128_t*)0x600000001140 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000115f = 0x0;
    *(uint8_t*)0x60000000115e = 0x0;
    *(uint8_t*)0x60000000115d = 0x0;
    *(uint8_t*)0x60000000115c = 0x0;
    *(uint8_t*)0x60000000115b = 0x0;
    *(uint8_t*)0x60000000115a = 0x0;
    *(uint8_t*)0x600000001159 = 0x0;
    *(uint8_t*)0x600000001158 = 0x0;
    *(uint8_t*)0x600000001157 = 0x0;
    *(uint8_t*)0x600000001156 = 0x0;
    *(uint8_t*)0x600000001155 = 0x0;
    *(uint8_t*)0x600000001154 = 0x0;
    *(uint8_t*)0x600000001153 = 0x0;
    *(uint8_t*)0x600000001152 = 0x0;
    *(uint8_t*)0x600000001151 = 0x0;
    *(uint128_t*)0x600000001150 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000116f = 0x0;
    *(uint8_t*)0x60000000116e = 0x0;
    *(uint8_t*)0x60000000116d = 0x0;
    *(uint8_t*)0x60000000116c = 0x0;
    *(uint8_t*)0x60000000116b = 0x0;
    *(uint8_t*)0x60000000116a = 0x0;
    *(uint8_t*)0x600000001169 = 0x0;
    *(uint8_t*)0x600000001168 = 0x0;
    *(uint8_t*)0x600000001167 = 0x0;
    *(uint8_t*)0x600000001166 = 0x0;
    *(uint8_t*)0x600000001165 = 0x0;
    *(uint8_t*)0x600000001164 = 0x0;
    *(uint8_t*)0x600000001163 = 0x0;
    *(uint8_t*)0x600000001162 = 0x0;
    *(uint8_t*)0x600000001161 = 0x0;
    *(uint128_t*)0x600000001160 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000117f = 0x0;
    *(uint8_t*)0x60000000117e = 0x0;
    *(uint8_t*)0x60000000117d = 0x0;
    *(uint8_t*)0x60000000117c = 0x0;
    *(uint8_t*)0x60000000117b = 0x0;
    *(uint8_t*)0x60000000117a = 0x0;
    *(uint8_t*)0x600000001179 = 0x0;
    *(uint8_t*)0x600000001178 = 0x0;
    *(uint8_t*)0x600000001177 = 0x0;
    *(uint8_t*)0x600000001176 = 0x0;
    *(uint8_t*)0x600000001175 = 0x0;
    *(uint8_t*)0x600000001174 = 0x0;
    *(uint8_t*)0x600000001173 = 0x0;
    *(uint8_t*)0x600000001172 = 0x0;
    *(uint8_t*)0x600000001171 = 0x0;
    *(uint128_t*)0x600000001170 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000118f = 0x0;
    *(uint8_t*)0x60000000118e = 0x0;
    *(uint8_t*)0x60000000118d = 0x0;
    *(uint8_t*)0x60000000118c = 0x0;
    *(uint8_t*)0x60000000118b = 0x0;
    *(uint8_t*)0x60000000118a = 0x0;
    *(uint8_t*)0x600000001189 = 0x0;
    *(uint8_t*)0x600000001188 = 0x0;
    *(uint8_t*)0x600000001187 = 0x0;
    *(uint8_t*)0x600000001186 = 0x0;
    *(uint8_t*)0x600000001185 = 0x0;
    *(uint8_t*)0x600000001184 = 0x0;
    *(uint8_t*)0x600000001183 = 0x0;
    *(uint8_t*)0x600000001182 = 0x0;
    *(uint8_t*)0x600000001181 = 0x0;
    *(uint128_t*)0x600000001180 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000119f = 0x0;
    *(uint8_t*)0x60000000119e = 0x0;
    *(uint8_t*)0x60000000119d = 0x0;
    *(uint8_t*)0x60000000119c = 0x0;
    *(uint8_t*)0x60000000119b = 0x0;
    *(uint8_t*)0x60000000119a = 0x0;
    *(uint8_t*)0x600000001199 = 0x0;
    *(uint8_t*)0x600000001198 = 0x0;
    *(uint8_t*)0x600000001197 = 0x0;
    *(uint8_t*)0x600000001196 = 0x0;
    *(uint8_t*)0x600000001195 = 0x0;
    *(uint8_t*)0x600000001194 = 0x0;
    *(uint8_t*)0x600000001193 = 0x0;
    *(uint8_t*)0x600000001192 = 0x0;
    *(uint8_t*)0x600000001191 = 0x0;
    *(uint128_t*)0x600000001190 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000011af = 0x0;
    *(uint8_t*)0x6000000011ae = 0x0;
    *(uint8_t*)0x6000000011ad = 0x0;
    *(uint8_t*)0x6000000011ac = 0x0;
    *(uint8_t*)0x6000000011ab = 0x0;
    *(uint8_t*)0x6000000011aa = 0x0;
    *(uint8_t*)0x6000000011a9 = 0x0;
    *(uint8_t*)0x6000000011a8 = 0x0;
    *(uint8_t*)0x6000000011a7 = 0x0;
    *(uint8_t*)0x6000000011a6 = 0x0;
    *(uint8_t*)0x6000000011a5 = 0x0;
    *(uint8_t*)0x6000000011a4 = 0x0;
    *(uint8_t*)0x6000000011a3 = 0x0;
    *(uint8_t*)0x6000000011a2 = 0x0;
    *(uint8_t*)0x6000000011a1 = 0x0;
    *(uint128_t*)0x6000000011a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t310;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000011bf = 0x0;
    *(uint8_t*)0x6000000011be = 0x0;
    *(uint8_t*)0x6000000011bd = 0x0;
    *(uint8_t*)0x6000000011bc = 0x0;
    *(uint8_t*)0x6000000011bb = 0x0;
    *(uint8_t*)0x6000000011ba = 0x0;
    *(uint8_t*)0x6000000011b9 = 0x0;
    *(uint8_t*)0x6000000011b8 = 0x0;
    *(uint8_t*)0x6000000011b7 = 0x0;
    *(uint8_t*)0x6000000011b6 = 0x0;
    *(uint8_t*)0x6000000011b5 = 0x0;
    *(uint8_t*)0x6000000011b4 = 0x0;
    *(uint8_t*)0x6000000011b3 = 0x0;
    *(uint8_t*)0x6000000011b2 = 0x0;
    *(uint8_t*)0x6000000011b1 = 0x0;
    *(uint128_t*)0x6000000011b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000011cf = 0x0;
    *(uint8_t*)0x6000000011ce = 0x0;
    *(uint8_t*)0x6000000011cd = 0x0;
    *(uint8_t*)0x6000000011cc = 0x0;
    *(uint8_t*)0x6000000011cb = 0x0;
    *(uint8_t*)0x6000000011ca = 0x0;
    *(uint8_t*)0x6000000011c9 = 0x0;
    *(uint8_t*)0x6000000011c8 = 0x0;
    *(uint8_t*)0x6000000011c7 = 0x0;
    *(uint8_t*)0x6000000011c6 = 0x0;
    *(uint8_t*)0x6000000011c5 = 0x0;
    *(uint8_t*)0x6000000011c4 = 0x0;
    *(uint8_t*)0x6000000011c3 = 0x0;
    *(uint8_t*)0x6000000011c2 = 0x0;
    *(uint8_t*)0x6000000011c1 = 0x0;
    *(uint128_t*)0x6000000011c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000011df = 0x0;
    *(uint8_t*)0x6000000011de = 0x0;
    *(uint8_t*)0x6000000011dd = 0x0;
    *(uint8_t*)0x6000000011dc = 0x0;
    *(uint8_t*)0x6000000011db = 0x0;
    *(uint8_t*)0x6000000011da = 0x0;
    *(uint8_t*)0x6000000011d9 = 0x0;
    *(uint8_t*)0x6000000011d8 = 0x0;
    *(uint8_t*)0x6000000011d7 = 0x0;
    *(uint8_t*)0x6000000011d6 = 0x0;
    *(uint8_t*)0x6000000011d5 = 0x0;
    *(uint8_t*)0x6000000011d4 = 0x0;
    *(uint8_t*)0x6000000011d3 = 0x0;
    *(uint8_t*)0x6000000011d2 = 0x0;
    *(uint8_t*)0x6000000011d1 = 0x0;
    *(uint128_t*)0x6000000011d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000011ef = 0x0;
    *(uint8_t*)0x6000000011ee = 0x0;
    *(uint8_t*)0x6000000011ed = 0x0;
    *(uint8_t*)0x6000000011ec = 0x0;
    *(uint8_t*)0x6000000011eb = 0x0;
    *(uint8_t*)0x6000000011ea = 0x0;
    *(uint8_t*)0x6000000011e9 = 0x0;
    *(uint8_t*)0x6000000011e8 = 0x0;
    *(uint8_t*)0x6000000011e7 = 0x0;
    *(uint8_t*)0x6000000011e6 = 0x0;
    *(uint8_t*)0x6000000011e5 = 0x0;
    *(uint8_t*)0x6000000011e4 = 0x0;
    *(uint8_t*)0x6000000011e3 = 0x0;
    *(uint8_t*)0x6000000011e2 = 0x0;
    *(uint8_t*)0x6000000011e1 = 0x0;
    *(uint128_t*)0x6000000011e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000011ff = 0x0;
    *(uint8_t*)0x6000000011fe = 0x0;
    *(uint8_t*)0x6000000011fd = 0x0;
    *(uint8_t*)0x6000000011fc = 0x0;
    *(uint8_t*)0x6000000011fb = 0x0;
    *(uint8_t*)0x6000000011fa = 0x0;
    *(uint8_t*)0x6000000011f9 = 0x0;
    *(uint8_t*)0x6000000011f8 = 0x0;
    *(uint8_t*)0x6000000011f7 = 0x0;
    *(uint8_t*)0x6000000011f6 = 0x0;
    *(uint8_t*)0x6000000011f5 = 0x0;
    *(uint8_t*)0x6000000011f4 = 0x0;
    *(uint8_t*)0x6000000011f3 = 0x0;
    *(uint8_t*)0x6000000011f2 = 0x0;
    *(uint8_t*)0x6000000011f1 = 0x0;
    *(uint128_t*)0x6000000011f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000120f = 0x0;
    *(uint8_t*)0x60000000120e = 0x0;
    *(uint8_t*)0x60000000120d = 0x0;
    *(uint8_t*)0x60000000120c = 0x0;
    *(uint8_t*)0x60000000120b = 0x0;
    *(uint8_t*)0x60000000120a = 0x0;
    *(uint8_t*)0x600000001209 = 0x0;
    *(uint8_t*)0x600000001208 = 0x0;
    *(uint8_t*)0x600000001207 = 0x0;
    *(uint8_t*)0x600000001206 = 0x0;
    *(uint8_t*)0x600000001205 = 0x0;
    *(uint8_t*)0x600000001204 = 0x0;
    *(uint8_t*)0x600000001203 = 0x0;
    *(uint8_t*)0x600000001202 = 0x0;
    *(uint8_t*)0x600000001201 = 0x0;
    *(uint128_t*)0x600000001200 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000121f = 0x0;
    *(uint8_t*)0x60000000121e = 0x0;
    *(uint8_t*)0x60000000121d = 0x0;
    *(uint8_t*)0x60000000121c = 0x0;
    *(uint8_t*)0x60000000121b = 0x0;
    *(uint8_t*)0x60000000121a = 0x0;
    *(uint8_t*)0x600000001219 = 0x0;
    *(uint8_t*)0x600000001218 = 0x0;
    *(uint8_t*)0x600000001217 = 0x0;
    *(uint8_t*)0x600000001216 = 0x0;
    *(uint8_t*)0x600000001215 = 0x0;
    *(uint8_t*)0x600000001214 = 0x0;
    *(uint8_t*)0x600000001213 = 0x0;
    *(uint8_t*)0x600000001212 = 0x0;
    *(uint8_t*)0x600000001211 = 0x0;
    *(uint128_t*)0x600000001210 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000122f = 0x0;
    *(uint8_t*)0x60000000122e = 0x0;
    *(uint8_t*)0x60000000122d = 0x0;
    *(uint8_t*)0x60000000122c = 0x0;
    *(uint8_t*)0x60000000122b = 0x0;
    *(uint8_t*)0x60000000122a = 0x0;
    *(uint8_t*)0x600000001229 = 0x0;
    *(uint8_t*)0x600000001228 = 0x0;
    *(uint8_t*)0x600000001227 = 0x0;
    *(uint8_t*)0x600000001226 = 0x0;
    *(uint8_t*)0x600000001225 = 0x0;
    *(uint8_t*)0x600000001224 = 0x0;
    *(uint8_t*)0x600000001223 = 0x0;
    *(uint8_t*)0x600000001222 = 0x0;
    *(uint8_t*)0x600000001221 = 0x0;
    *(uint128_t*)0x600000001220 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t313;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000123f = 0x0;
    *(uint8_t*)0x60000000123e = 0x0;
    *(uint8_t*)0x60000000123d = 0x0;
    *(uint8_t*)0x60000000123c = 0x0;
    *(uint8_t*)0x60000000123b = 0x0;
    *(uint8_t*)0x60000000123a = 0x0;
    *(uint8_t*)0x600000001239 = 0x0;
    *(uint8_t*)0x600000001238 = 0x0;
    *(uint8_t*)0x600000001237 = 0x0;
    *(uint8_t*)0x600000001236 = 0x0;
    *(uint8_t*)0x600000001235 = 0x0;
    *(uint8_t*)0x600000001234 = 0x0;
    *(uint8_t*)0x600000001233 = 0x0;
    *(uint8_t*)0x600000001232 = 0x0;
    *(uint8_t*)0x600000001231 = 0x0;
    *(uint128_t*)0x600000001230 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000124f = 0x0;
    *(uint8_t*)0x60000000124e = 0x0;
    *(uint8_t*)0x60000000124d = 0x0;
    *(uint8_t*)0x60000000124c = 0x0;
    *(uint8_t*)0x60000000124b = 0x0;
    *(uint8_t*)0x60000000124a = 0x0;
    *(uint8_t*)0x600000001249 = 0x0;
    *(uint8_t*)0x600000001248 = 0x0;
    *(uint8_t*)0x600000001247 = 0x0;
    *(uint8_t*)0x600000001246 = 0x0;
    *(uint8_t*)0x600000001245 = 0x0;
    *(uint8_t*)0x600000001244 = 0x0;
    *(uint8_t*)0x600000001243 = 0x0;
    *(uint8_t*)0x600000001242 = 0x0;
    *(uint8_t*)0x600000001241 = 0x0;
    *(uint128_t*)0x600000001240 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000125f = 0x0;
    *(uint8_t*)0x60000000125e = 0x0;
    *(uint8_t*)0x60000000125d = 0x0;
    *(uint8_t*)0x60000000125c = 0x0;
    *(uint8_t*)0x60000000125b = 0x0;
    *(uint8_t*)0x60000000125a = 0x0;
    *(uint8_t*)0x600000001259 = 0x0;
    *(uint8_t*)0x600000001258 = 0x0;
    *(uint8_t*)0x600000001257 = 0x0;
    *(uint8_t*)0x600000001256 = 0x0;
    *(uint8_t*)0x600000001255 = 0x0;
    *(uint8_t*)0x600000001254 = 0x0;
    *(uint8_t*)0x600000001253 = 0x0;
    *(uint8_t*)0x600000001252 = 0x0;
    *(uint8_t*)0x600000001251 = 0x0;
    *(uint128_t*)0x600000001250 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000126f = 0x0;
    *(uint8_t*)0x60000000126e = 0x0;
    *(uint8_t*)0x60000000126d = 0x0;
    *(uint8_t*)0x60000000126c = 0x0;
    *(uint8_t*)0x60000000126b = 0x0;
    *(uint8_t*)0x60000000126a = 0x0;
    *(uint8_t*)0x600000001269 = 0x0;
    *(uint8_t*)0x600000001268 = 0x0;
    *(uint8_t*)0x600000001267 = 0x0;
    *(uint8_t*)0x600000001266 = 0x0;
    *(uint8_t*)0x600000001265 = 0x0;
    *(uint8_t*)0x600000001264 = 0x0;
    *(uint8_t*)0x600000001263 = 0x0;
    *(uint8_t*)0x600000001262 = 0x0;
    *(uint8_t*)0x600000001261 = 0x0;
    *(uint128_t*)0x600000001260 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000127f = 0x0;
    *(uint8_t*)0x60000000127e = 0x0;
    *(uint8_t*)0x60000000127d = 0x0;
    *(uint8_t*)0x60000000127c = 0x0;
    *(uint8_t*)0x60000000127b = 0x0;
    *(uint8_t*)0x60000000127a = 0x0;
    *(uint8_t*)0x600000001279 = 0x0;
    *(uint8_t*)0x600000001278 = 0x0;
    *(uint8_t*)0x600000001277 = 0x0;
    *(uint8_t*)0x600000001276 = 0x0;
    *(uint8_t*)0x600000001275 = 0x0;
    *(uint8_t*)0x600000001274 = 0x0;
    *(uint8_t*)0x600000001273 = 0x0;
    *(uint8_t*)0x600000001272 = 0x0;
    *(uint8_t*)0x600000001271 = 0x0;
    *(uint128_t*)0x600000001270 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000128f = 0x0;
    *(uint8_t*)0x60000000128e = 0x0;
    *(uint8_t*)0x60000000128d = 0x0;
    *(uint8_t*)0x60000000128c = 0x0;
    *(uint8_t*)0x60000000128b = 0x0;
    *(uint8_t*)0x60000000128a = 0x0;
    *(uint8_t*)0x600000001289 = 0x0;
    *(uint8_t*)0x600000001288 = 0x0;
    *(uint8_t*)0x600000001287 = 0x0;
    *(uint8_t*)0x600000001286 = 0x0;
    *(uint8_t*)0x600000001285 = 0x0;
    *(uint8_t*)0x600000001284 = 0x0;
    *(uint8_t*)0x600000001283 = 0x0;
    *(uint8_t*)0x600000001282 = 0x0;
    *(uint8_t*)0x600000001281 = 0x0;
    *(uint128_t*)0x600000001280 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000129f = 0x0;
    *(uint8_t*)0x60000000129e = 0x0;
    *(uint8_t*)0x60000000129d = 0x0;
    *(uint8_t*)0x60000000129c = 0x0;
    *(uint8_t*)0x60000000129b = 0x0;
    *(uint8_t*)0x60000000129a = 0x0;
    *(uint8_t*)0x600000001299 = 0x0;
    *(uint8_t*)0x600000001298 = 0x0;
    *(uint8_t*)0x600000001297 = 0x0;
    *(uint8_t*)0x600000001296 = 0x0;
    *(uint8_t*)0x600000001295 = 0x0;
    *(uint8_t*)0x600000001294 = 0x0;
    *(uint8_t*)0x600000001293 = 0x0;
    *(uint8_t*)0x600000001292 = 0x0;
    *(uint8_t*)0x600000001291 = 0x0;
    *(uint128_t*)0x600000001290 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000012af = 0x0;
    *(uint8_t*)0x6000000012ae = 0x0;
    *(uint8_t*)0x6000000012ad = 0x0;
    *(uint8_t*)0x6000000012ac = 0x0;
    *(uint8_t*)0x6000000012ab = 0x0;
    *(uint8_t*)0x6000000012aa = 0x0;
    *(uint8_t*)0x6000000012a9 = 0x0;
    *(uint8_t*)0x6000000012a8 = 0x0;
    *(uint8_t*)0x6000000012a7 = 0x0;
    *(uint8_t*)0x6000000012a6 = 0x0;
    *(uint8_t*)0x6000000012a5 = 0x0;
    *(uint8_t*)0x6000000012a4 = 0x0;
    *(uint8_t*)0x6000000012a3 = 0x0;
    *(uint8_t*)0x6000000012a2 = 0x0;
    *(uint8_t*)0x6000000012a1 = 0x0;
    *(uint128_t*)0x6000000012a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t316;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000012bf = 0x0;
    *(uint8_t*)0x6000000012be = 0x0;
    *(uint8_t*)0x6000000012bd = 0x0;
    *(uint8_t*)0x6000000012bc = 0x0;
    *(uint8_t*)0x6000000012bb = 0x0;
    *(uint8_t*)0x6000000012ba = 0x0;
    *(uint8_t*)0x6000000012b9 = 0x0;
    *(uint8_t*)0x6000000012b8 = 0x0;
    *(uint8_t*)0x6000000012b7 = 0x0;
    *(uint8_t*)0x6000000012b6 = 0x0;
    *(uint8_t*)0x6000000012b5 = 0x0;
    *(uint8_t*)0x6000000012b4 = 0x0;
    *(uint8_t*)0x6000000012b3 = 0x0;
    *(uint8_t*)0x6000000012b2 = 0x0;
    *(uint8_t*)0x6000000012b1 = 0x0;
    *(uint128_t*)0x6000000012b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000012cf = 0x0;
    *(uint8_t*)0x6000000012ce = 0x0;
    *(uint8_t*)0x6000000012cd = 0x0;
    *(uint8_t*)0x6000000012cc = 0x0;
    *(uint8_t*)0x6000000012cb = 0x0;
    *(uint8_t*)0x6000000012ca = 0x0;
    *(uint8_t*)0x6000000012c9 = 0x0;
    *(uint8_t*)0x6000000012c8 = 0x0;
    *(uint8_t*)0x6000000012c7 = 0x0;
    *(uint8_t*)0x6000000012c6 = 0x0;
    *(uint8_t*)0x6000000012c5 = 0x0;
    *(uint8_t*)0x6000000012c4 = 0x0;
    *(uint8_t*)0x6000000012c3 = 0x0;
    *(uint8_t*)0x6000000012c2 = 0x0;
    *(uint8_t*)0x6000000012c1 = 0x0;
    *(uint128_t*)0x6000000012c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000012df = 0x0;
    *(uint8_t*)0x6000000012de = 0x0;
    *(uint8_t*)0x6000000012dd = 0x0;
    *(uint8_t*)0x6000000012dc = 0x0;
    *(uint8_t*)0x6000000012db = 0x0;
    *(uint8_t*)0x6000000012da = 0x0;
    *(uint8_t*)0x6000000012d9 = 0x0;
    *(uint8_t*)0x6000000012d8 = 0x0;
    *(uint8_t*)0x6000000012d7 = 0x0;
    *(uint8_t*)0x6000000012d6 = 0x0;
    *(uint8_t*)0x6000000012d5 = 0x0;
    *(uint8_t*)0x6000000012d4 = 0x0;
    *(uint8_t*)0x6000000012d3 = 0x0;
    *(uint8_t*)0x6000000012d2 = 0x0;
    *(uint8_t*)0x6000000012d1 = 0x0;
    *(uint128_t*)0x6000000012d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000012ef = 0x0;
    *(uint8_t*)0x6000000012ee = 0x0;
    *(uint8_t*)0x6000000012ed = 0x0;
    *(uint8_t*)0x6000000012ec = 0x0;
    *(uint8_t*)0x6000000012eb = 0x0;
    *(uint8_t*)0x6000000012ea = 0x0;
    *(uint8_t*)0x6000000012e9 = 0x0;
    *(uint8_t*)0x6000000012e8 = 0x0;
    *(uint8_t*)0x6000000012e7 = 0x0;
    *(uint8_t*)0x6000000012e6 = 0x0;
    *(uint8_t*)0x6000000012e5 = 0x0;
    *(uint8_t*)0x6000000012e4 = 0x0;
    *(uint8_t*)0x6000000012e3 = 0x0;
    *(uint8_t*)0x6000000012e2 = 0x0;
    *(uint8_t*)0x6000000012e1 = 0x0;
    *(uint128_t*)0x6000000012e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000012ff = 0x0;
    *(uint8_t*)0x6000000012fe = 0x0;
    *(uint8_t*)0x6000000012fd = 0x0;
    *(uint8_t*)0x6000000012fc = 0x0;
    *(uint8_t*)0x6000000012fb = 0x0;
    *(uint8_t*)0x6000000012fa = 0x0;
    *(uint8_t*)0x6000000012f9 = 0x0;
    *(uint8_t*)0x6000000012f8 = 0x0;
    *(uint8_t*)0x6000000012f7 = 0x0;
    *(uint8_t*)0x6000000012f6 = 0x0;
    *(uint8_t*)0x6000000012f5 = 0x0;
    *(uint8_t*)0x6000000012f4 = 0x0;
    *(uint8_t*)0x6000000012f3 = 0x0;
    *(uint8_t*)0x6000000012f2 = 0x0;
    *(uint8_t*)0x6000000012f1 = 0x0;
    *(uint128_t*)0x6000000012f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000130f = 0x0;
    *(uint8_t*)0x60000000130e = 0x0;
    *(uint8_t*)0x60000000130d = 0x0;
    *(uint8_t*)0x60000000130c = 0x0;
    *(uint8_t*)0x60000000130b = 0x0;
    *(uint8_t*)0x60000000130a = 0x0;
    *(uint8_t*)0x600000001309 = 0x0;
    *(uint8_t*)0x600000001308 = 0x0;
    *(uint8_t*)0x600000001307 = 0x0;
    *(uint8_t*)0x600000001306 = 0x0;
    *(uint8_t*)0x600000001305 = 0x0;
    *(uint8_t*)0x600000001304 = 0x0;
    *(uint8_t*)0x600000001303 = 0x0;
    *(uint8_t*)0x600000001302 = 0x0;
    *(uint8_t*)0x600000001301 = 0x0;
    *(uint128_t*)0x600000001300 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000131f = 0x0;
    *(uint8_t*)0x60000000131e = 0x0;
    *(uint8_t*)0x60000000131d = 0x0;
    *(uint8_t*)0x60000000131c = 0x0;
    *(uint8_t*)0x60000000131b = 0x0;
    *(uint8_t*)0x60000000131a = 0x0;
    *(uint8_t*)0x600000001319 = 0x0;
    *(uint8_t*)0x600000001318 = 0x0;
    *(uint8_t*)0x600000001317 = 0x0;
    *(uint8_t*)0x600000001316 = 0x0;
    *(uint8_t*)0x600000001315 = 0x0;
    *(uint8_t*)0x600000001314 = 0x0;
    *(uint8_t*)0x600000001313 = 0x0;
    *(uint8_t*)0x600000001312 = 0x0;
    *(uint8_t*)0x600000001311 = 0x0;
    *(uint128_t*)0x600000001310 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000132f = 0x0;
    *(uint8_t*)0x60000000132e = 0x0;
    *(uint8_t*)0x60000000132d = 0x0;
    *(uint8_t*)0x60000000132c = 0x0;
    *(uint8_t*)0x60000000132b = 0x0;
    *(uint8_t*)0x60000000132a = 0x0;
    *(uint8_t*)0x600000001329 = 0x0;
    *(uint8_t*)0x600000001328 = 0x0;
    *(uint8_t*)0x600000001327 = 0x0;
    *(uint8_t*)0x600000001326 = 0x0;
    *(uint8_t*)0x600000001325 = 0x0;
    *(uint8_t*)0x600000001324 = 0x0;
    *(uint8_t*)0x600000001323 = 0x0;
    *(uint8_t*)0x600000001322 = 0x0;
    *(uint8_t*)0x600000001321 = 0x0;
    *(uint128_t*)0x600000001320 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t319;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000133f = 0x0;
    *(uint8_t*)0x60000000133e = 0x0;
    *(uint8_t*)0x60000000133d = 0x0;
    *(uint8_t*)0x60000000133c = 0x0;
    *(uint8_t*)0x60000000133b = 0x0;
    *(uint8_t*)0x60000000133a = 0x0;
    *(uint8_t*)0x600000001339 = 0x0;
    *(uint8_t*)0x600000001338 = 0x0;
    *(uint8_t*)0x600000001337 = 0x0;
    *(uint8_t*)0x600000001336 = 0x0;
    *(uint8_t*)0x600000001335 = 0x0;
    *(uint8_t*)0x600000001334 = 0x0;
    *(uint8_t*)0x600000001333 = 0x0;
    *(uint8_t*)0x600000001332 = 0x0;
    *(uint8_t*)0x600000001331 = 0x0;
    *(uint128_t*)0x600000001330 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000134f = 0x0;
    *(uint8_t*)0x60000000134e = 0x0;
    *(uint8_t*)0x60000000134d = 0x0;
    *(uint8_t*)0x60000000134c = 0x0;
    *(uint8_t*)0x60000000134b = 0x0;
    *(uint8_t*)0x60000000134a = 0x0;
    *(uint8_t*)0x600000001349 = 0x0;
    *(uint8_t*)0x600000001348 = 0x0;
    *(uint8_t*)0x600000001347 = 0x0;
    *(uint8_t*)0x600000001346 = 0x0;
    *(uint8_t*)0x600000001345 = 0x0;
    *(uint8_t*)0x600000001344 = 0x0;
    *(uint8_t*)0x600000001343 = 0x0;
    *(uint8_t*)0x600000001342 = 0x0;
    *(uint8_t*)0x600000001341 = 0x0;
    *(uint128_t*)0x600000001340 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000135f = 0x0;
    *(uint8_t*)0x60000000135e = 0x0;
    *(uint8_t*)0x60000000135d = 0x0;
    *(uint8_t*)0x60000000135c = 0x0;
    *(uint8_t*)0x60000000135b = 0x0;
    *(uint8_t*)0x60000000135a = 0x0;
    *(uint8_t*)0x600000001359 = 0x0;
    *(uint8_t*)0x600000001358 = 0x0;
    *(uint8_t*)0x600000001357 = 0x0;
    *(uint8_t*)0x600000001356 = 0x0;
    *(uint8_t*)0x600000001355 = 0x0;
    *(uint8_t*)0x600000001354 = 0x0;
    *(uint8_t*)0x600000001353 = 0x0;
    *(uint8_t*)0x600000001352 = 0x0;
    *(uint8_t*)0x600000001351 = 0x0;
    *(uint128_t*)0x600000001350 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000136f = 0x0;
    *(uint8_t*)0x60000000136e = 0x0;
    *(uint8_t*)0x60000000136d = 0x0;
    *(uint8_t*)0x60000000136c = 0x0;
    *(uint8_t*)0x60000000136b = 0x0;
    *(uint8_t*)0x60000000136a = 0x0;
    *(uint8_t*)0x600000001369 = 0x0;
    *(uint8_t*)0x600000001368 = 0x0;
    *(uint8_t*)0x600000001367 = 0x0;
    *(uint8_t*)0x600000001366 = 0x0;
    *(uint8_t*)0x600000001365 = 0x0;
    *(uint8_t*)0x600000001364 = 0x0;
    *(uint8_t*)0x600000001363 = 0x0;
    *(uint8_t*)0x600000001362 = 0x0;
    *(uint8_t*)0x600000001361 = 0x0;
    *(uint128_t*)0x600000001360 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000137f = 0x0;
    *(uint8_t*)0x60000000137e = 0x0;
    *(uint8_t*)0x60000000137d = 0x0;
    *(uint8_t*)0x60000000137c = 0x0;
    *(uint8_t*)0x60000000137b = 0x0;
    *(uint8_t*)0x60000000137a = 0x0;
    *(uint8_t*)0x600000001379 = 0x0;
    *(uint8_t*)0x600000001378 = 0x0;
    *(uint8_t*)0x600000001377 = 0x0;
    *(uint8_t*)0x600000001376 = 0x0;
    *(uint8_t*)0x600000001375 = 0x0;
    *(uint8_t*)0x600000001374 = 0x0;
    *(uint8_t*)0x600000001373 = 0x0;
    *(uint8_t*)0x600000001372 = 0x0;
    *(uint8_t*)0x600000001371 = 0x0;
    *(uint128_t*)0x600000001370 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000138f = 0x0;
    *(uint8_t*)0x60000000138e = 0x0;
    *(uint8_t*)0x60000000138d = 0x0;
    *(uint8_t*)0x60000000138c = 0x0;
    *(uint8_t*)0x60000000138b = 0x0;
    *(uint8_t*)0x60000000138a = 0x0;
    *(uint8_t*)0x600000001389 = 0x0;
    *(uint8_t*)0x600000001388 = 0x0;
    *(uint8_t*)0x600000001387 = 0x0;
    *(uint8_t*)0x600000001386 = 0x0;
    *(uint8_t*)0x600000001385 = 0x0;
    *(uint8_t*)0x600000001384 = 0x0;
    *(uint8_t*)0x600000001383 = 0x0;
    *(uint8_t*)0x600000001382 = 0x0;
    *(uint8_t*)0x600000001381 = 0x0;
    *(uint128_t*)0x600000001380 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000139f = 0x0;
    *(uint8_t*)0x60000000139e = 0x0;
    *(uint8_t*)0x60000000139d = 0x0;
    *(uint8_t*)0x60000000139c = 0x0;
    *(uint8_t*)0x60000000139b = 0x0;
    *(uint8_t*)0x60000000139a = 0x0;
    *(uint8_t*)0x600000001399 = 0x0;
    *(uint8_t*)0x600000001398 = 0x0;
    *(uint8_t*)0x600000001397 = 0x0;
    *(uint8_t*)0x600000001396 = 0x0;
    *(uint8_t*)0x600000001395 = 0x0;
    *(uint8_t*)0x600000001394 = 0x0;
    *(uint8_t*)0x600000001393 = 0x0;
    *(uint8_t*)0x600000001392 = 0x0;
    *(uint8_t*)0x600000001391 = 0x0;
    *(uint128_t*)0x600000001390 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000013af = 0x0;
    *(uint8_t*)0x6000000013ae = 0x0;
    *(uint8_t*)0x6000000013ad = 0x0;
    *(uint8_t*)0x6000000013ac = 0x0;
    *(uint8_t*)0x6000000013ab = 0x0;
    *(uint8_t*)0x6000000013aa = 0x0;
    *(uint8_t*)0x6000000013a9 = 0x0;
    *(uint8_t*)0x6000000013a8 = 0x0;
    *(uint8_t*)0x6000000013a7 = 0x0;
    *(uint8_t*)0x6000000013a6 = 0x0;
    *(uint8_t*)0x6000000013a5 = 0x0;
    *(uint8_t*)0x6000000013a4 = 0x0;
    *(uint8_t*)0x6000000013a3 = 0x0;
    *(uint8_t*)0x6000000013a2 = 0x0;
    *(uint8_t*)0x6000000013a1 = 0x0;
    *(uint128_t*)0x6000000013a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t322;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000013bf = 0x0;
    *(uint8_t*)0x6000000013be = 0x0;
    *(uint8_t*)0x6000000013bd = 0x0;
    *(uint8_t*)0x6000000013bc = 0x0;
    *(uint8_t*)0x6000000013bb = 0x0;
    *(uint8_t*)0x6000000013ba = 0x0;
    *(uint8_t*)0x6000000013b9 = 0x0;
    *(uint8_t*)0x6000000013b8 = 0x0;
    *(uint8_t*)0x6000000013b7 = 0x0;
    *(uint8_t*)0x6000000013b6 = 0x0;
    *(uint8_t*)0x6000000013b5 = 0x0;
    *(uint8_t*)0x6000000013b4 = 0x0;
    *(uint8_t*)0x6000000013b3 = 0x0;
    *(uint8_t*)0x6000000013b2 = 0x0;
    *(uint8_t*)0x6000000013b1 = 0x0;
    *(uint128_t*)0x6000000013b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000013cf = 0x0;
    *(uint8_t*)0x6000000013ce = 0x0;
    *(uint8_t*)0x6000000013cd = 0x0;
    *(uint8_t*)0x6000000013cc = 0x0;
    *(uint8_t*)0x6000000013cb = 0x0;
    *(uint8_t*)0x6000000013ca = 0x0;
    *(uint8_t*)0x6000000013c9 = 0x0;
    *(uint8_t*)0x6000000013c8 = 0x0;
    *(uint8_t*)0x6000000013c7 = 0x0;
    *(uint8_t*)0x6000000013c6 = 0x0;
    *(uint8_t*)0x6000000013c5 = 0x0;
    *(uint8_t*)0x6000000013c4 = 0x0;
    *(uint8_t*)0x6000000013c3 = 0x0;
    *(uint8_t*)0x6000000013c2 = 0x0;
    *(uint8_t*)0x6000000013c1 = 0x0;
    *(uint128_t*)0x6000000013c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000013df = 0x0;
    *(uint8_t*)0x6000000013de = 0x0;
    *(uint8_t*)0x6000000013dd = 0x0;
    *(uint8_t*)0x6000000013dc = 0x0;
    *(uint8_t*)0x6000000013db = 0x0;
    *(uint8_t*)0x6000000013da = 0x0;
    *(uint8_t*)0x6000000013d9 = 0x0;
    *(uint8_t*)0x6000000013d8 = 0x0;
    *(uint8_t*)0x6000000013d7 = 0x0;
    *(uint8_t*)0x6000000013d6 = 0x0;
    *(uint8_t*)0x6000000013d5 = 0x0;
    *(uint8_t*)0x6000000013d4 = 0x0;
    *(uint8_t*)0x6000000013d3 = 0x0;
    *(uint8_t*)0x6000000013d2 = 0x0;
    *(uint8_t*)0x6000000013d1 = 0x0;
    *(uint128_t*)0x6000000013d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000013ef = 0x0;
    *(uint8_t*)0x6000000013ee = 0x0;
    *(uint8_t*)0x6000000013ed = 0x0;
    *(uint8_t*)0x6000000013ec = 0x0;
    *(uint8_t*)0x6000000013eb = 0x0;
    *(uint8_t*)0x6000000013ea = 0x0;
    *(uint8_t*)0x6000000013e9 = 0x0;
    *(uint8_t*)0x6000000013e8 = 0x0;
    *(uint8_t*)0x6000000013e7 = 0x0;
    *(uint8_t*)0x6000000013e6 = 0x0;
    *(uint8_t*)0x6000000013e5 = 0x0;
    *(uint8_t*)0x6000000013e4 = 0x0;
    *(uint8_t*)0x6000000013e3 = 0x0;
    *(uint8_t*)0x6000000013e2 = 0x0;
    *(uint8_t*)0x6000000013e1 = 0x0;
    *(uint128_t*)0x6000000013e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000013ff = 0x0;
    *(uint8_t*)0x6000000013fe = 0x0;
    *(uint8_t*)0x6000000013fd = 0x0;
    *(uint8_t*)0x6000000013fc = 0x0;
    *(uint8_t*)0x6000000013fb = 0x0;
    *(uint8_t*)0x6000000013fa = 0x0;
    *(uint8_t*)0x6000000013f9 = 0x0;
    *(uint8_t*)0x6000000013f8 = 0x0;
    *(uint8_t*)0x6000000013f7 = 0x0;
    *(uint8_t*)0x6000000013f6 = 0x0;
    *(uint8_t*)0x6000000013f5 = 0x0;
    *(uint8_t*)0x6000000013f4 = 0x0;
    *(uint8_t*)0x6000000013f3 = 0x0;
    *(uint8_t*)0x6000000013f2 = 0x0;
    *(uint8_t*)0x6000000013f1 = 0x0;
    *(uint128_t*)0x6000000013f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000140f = 0x0;
    *(uint8_t*)0x60000000140e = 0x0;
    *(uint8_t*)0x60000000140d = 0x0;
    *(uint8_t*)0x60000000140c = 0x0;
    *(uint8_t*)0x60000000140b = 0x0;
    *(uint8_t*)0x60000000140a = 0x0;
    *(uint8_t*)0x600000001409 = 0x0;
    *(uint8_t*)0x600000001408 = 0x0;
    *(uint8_t*)0x600000001407 = 0x0;
    *(uint8_t*)0x600000001406 = 0x0;
    *(uint8_t*)0x600000001405 = 0x0;
    *(uint8_t*)0x600000001404 = 0x0;
    *(uint8_t*)0x600000001403 = 0x0;
    *(uint8_t*)0x600000001402 = 0x0;
    *(uint8_t*)0x600000001401 = 0x0;
    *(uint128_t*)0x600000001400 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000141f = 0x0;
    *(uint8_t*)0x60000000141e = 0x0;
    *(uint8_t*)0x60000000141d = 0x0;
    *(uint8_t*)0x60000000141c = 0x0;
    *(uint8_t*)0x60000000141b = 0x0;
    *(uint8_t*)0x60000000141a = 0x0;
    *(uint8_t*)0x600000001419 = 0x0;
    *(uint8_t*)0x600000001418 = 0x0;
    *(uint8_t*)0x600000001417 = 0x0;
    *(uint8_t*)0x600000001416 = 0x0;
    *(uint8_t*)0x600000001415 = 0x0;
    *(uint8_t*)0x600000001414 = 0x0;
    *(uint8_t*)0x600000001413 = 0x0;
    *(uint8_t*)0x600000001412 = 0x0;
    *(uint8_t*)0x600000001411 = 0x0;
    *(uint128_t*)0x600000001410 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000142f = 0x0;
    *(uint8_t*)0x60000000142e = 0x0;
    *(uint8_t*)0x60000000142d = 0x0;
    *(uint8_t*)0x60000000142c = 0x0;
    *(uint8_t*)0x60000000142b = 0x0;
    *(uint8_t*)0x60000000142a = 0x0;
    *(uint8_t*)0x600000001429 = 0x0;
    *(uint8_t*)0x600000001428 = 0x0;
    *(uint8_t*)0x600000001427 = 0x0;
    *(uint8_t*)0x600000001426 = 0x0;
    *(uint8_t*)0x600000001425 = 0x0;
    *(uint8_t*)0x600000001424 = 0x0;
    *(uint8_t*)0x600000001423 = 0x0;
    *(uint8_t*)0x600000001422 = 0x0;
    *(uint8_t*)0x600000001421 = 0x0;
    *(uint128_t*)0x600000001420 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t325;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000143f = 0x0;
    *(uint8_t*)0x60000000143e = 0x0;
    *(uint8_t*)0x60000000143d = 0x0;
    *(uint8_t*)0x60000000143c = 0x0;
    *(uint8_t*)0x60000000143b = 0x0;
    *(uint8_t*)0x60000000143a = 0x0;
    *(uint8_t*)0x600000001439 = 0x0;
    *(uint8_t*)0x600000001438 = 0x0;
    *(uint8_t*)0x600000001437 = 0x0;
    *(uint8_t*)0x600000001436 = 0x0;
    *(uint8_t*)0x600000001435 = 0x0;
    *(uint8_t*)0x600000001434 = 0x0;
    *(uint8_t*)0x600000001433 = 0x0;
    *(uint8_t*)0x600000001432 = 0x0;
    *(uint8_t*)0x600000001431 = 0x0;
    *(uint128_t*)0x600000001430 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000144f = 0x0;
    *(uint8_t*)0x60000000144e = 0x0;
    *(uint8_t*)0x60000000144d = 0x0;
    *(uint8_t*)0x60000000144c = 0x0;
    *(uint8_t*)0x60000000144b = 0x0;
    *(uint8_t*)0x60000000144a = 0x0;
    *(uint8_t*)0x600000001449 = 0x0;
    *(uint8_t*)0x600000001448 = 0x0;
    *(uint8_t*)0x600000001447 = 0x0;
    *(uint8_t*)0x600000001446 = 0x0;
    *(uint8_t*)0x600000001445 = 0x0;
    *(uint8_t*)0x600000001444 = 0x0;
    *(uint8_t*)0x600000001443 = 0x0;
    *(uint8_t*)0x600000001442 = 0x0;
    *(uint8_t*)0x600000001441 = 0x0;
    *(uint128_t*)0x600000001440 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000145f = 0x0;
    *(uint8_t*)0x60000000145e = 0x0;
    *(uint8_t*)0x60000000145d = 0x0;
    *(uint8_t*)0x60000000145c = 0x0;
    *(uint8_t*)0x60000000145b = 0x0;
    *(uint8_t*)0x60000000145a = 0x0;
    *(uint8_t*)0x600000001459 = 0x0;
    *(uint8_t*)0x600000001458 = 0x0;
    *(uint8_t*)0x600000001457 = 0x0;
    *(uint8_t*)0x600000001456 = 0x0;
    *(uint8_t*)0x600000001455 = 0x0;
    *(uint8_t*)0x600000001454 = 0x0;
    *(uint8_t*)0x600000001453 = 0x0;
    *(uint8_t*)0x600000001452 = 0x0;
    *(uint8_t*)0x600000001451 = 0x0;
    *(uint128_t*)0x600000001450 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000146f = 0x0;
    *(uint8_t*)0x60000000146e = 0x0;
    *(uint8_t*)0x60000000146d = 0x0;
    *(uint8_t*)0x60000000146c = 0x0;
    *(uint8_t*)0x60000000146b = 0x0;
    *(uint8_t*)0x60000000146a = 0x0;
    *(uint8_t*)0x600000001469 = 0x0;
    *(uint8_t*)0x600000001468 = 0x0;
    *(uint8_t*)0x600000001467 = 0x0;
    *(uint8_t*)0x600000001466 = 0x0;
    *(uint8_t*)0x600000001465 = 0x0;
    *(uint8_t*)0x600000001464 = 0x0;
    *(uint8_t*)0x600000001463 = 0x0;
    *(uint8_t*)0x600000001462 = 0x0;
    *(uint8_t*)0x600000001461 = 0x0;
    *(uint128_t*)0x600000001460 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000147f = 0x0;
    *(uint8_t*)0x60000000147e = 0x0;
    *(uint8_t*)0x60000000147d = 0x0;
    *(uint8_t*)0x60000000147c = 0x0;
    *(uint8_t*)0x60000000147b = 0x0;
    *(uint8_t*)0x60000000147a = 0x0;
    *(uint8_t*)0x600000001479 = 0x0;
    *(uint8_t*)0x600000001478 = 0x0;
    *(uint8_t*)0x600000001477 = 0x0;
    *(uint8_t*)0x600000001476 = 0x0;
    *(uint8_t*)0x600000001475 = 0x0;
    *(uint8_t*)0x600000001474 = 0x0;
    *(uint8_t*)0x600000001473 = 0x0;
    *(uint8_t*)0x600000001472 = 0x0;
    *(uint8_t*)0x600000001471 = 0x0;
    *(uint128_t*)0x600000001470 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000148f = 0x0;
    *(uint8_t*)0x60000000148e = 0x0;
    *(uint8_t*)0x60000000148d = 0x0;
    *(uint8_t*)0x60000000148c = 0x0;
    *(uint8_t*)0x60000000148b = 0x0;
    *(uint8_t*)0x60000000148a = 0x0;
    *(uint8_t*)0x600000001489 = 0x0;
    *(uint8_t*)0x600000001488 = 0x0;
    *(uint8_t*)0x600000001487 = 0x0;
    *(uint8_t*)0x600000001486 = 0x0;
    *(uint8_t*)0x600000001485 = 0x0;
    *(uint8_t*)0x600000001484 = 0x0;
    *(uint8_t*)0x600000001483 = 0x0;
    *(uint8_t*)0x600000001482 = 0x0;
    *(uint8_t*)0x600000001481 = 0x0;
    *(uint128_t*)0x600000001480 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000149f = 0x0;
    *(uint8_t*)0x60000000149e = 0x0;
    *(uint8_t*)0x60000000149d = 0x0;
    *(uint8_t*)0x60000000149c = 0x0;
    *(uint8_t*)0x60000000149b = 0x0;
    *(uint8_t*)0x60000000149a = 0x0;
    *(uint8_t*)0x600000001499 = 0x0;
    *(uint8_t*)0x600000001498 = 0x0;
    *(uint8_t*)0x600000001497 = 0x0;
    *(uint8_t*)0x600000001496 = 0x0;
    *(uint8_t*)0x600000001495 = 0x0;
    *(uint8_t*)0x600000001494 = 0x0;
    *(uint8_t*)0x600000001493 = 0x0;
    *(uint8_t*)0x600000001492 = 0x0;
    *(uint8_t*)0x600000001491 = 0x0;
    *(uint128_t*)0x600000001490 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000014af = 0x0;
    *(uint8_t*)0x6000000014ae = 0x0;
    *(uint8_t*)0x6000000014ad = 0x0;
    *(uint8_t*)0x6000000014ac = 0x0;
    *(uint8_t*)0x6000000014ab = 0x0;
    *(uint8_t*)0x6000000014aa = 0x0;
    *(uint8_t*)0x6000000014a9 = 0x0;
    *(uint8_t*)0x6000000014a8 = 0x0;
    *(uint8_t*)0x6000000014a7 = 0x0;
    *(uint8_t*)0x6000000014a6 = 0x0;
    *(uint8_t*)0x6000000014a5 = 0x0;
    *(uint8_t*)0x6000000014a4 = 0x0;
    *(uint8_t*)0x6000000014a3 = 0x0;
    *(uint8_t*)0x6000000014a2 = 0x0;
    *(uint8_t*)0x6000000014a1 = 0x0;
    *(uint128_t*)0x6000000014a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t328;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000014bf = 0x0;
    *(uint8_t*)0x6000000014be = 0x0;
    *(uint8_t*)0x6000000014bd = 0x0;
    *(uint8_t*)0x6000000014bc = 0x0;
    *(uint8_t*)0x6000000014bb = 0x0;
    *(uint8_t*)0x6000000014ba = 0x0;
    *(uint8_t*)0x6000000014b9 = 0x0;
    *(uint8_t*)0x6000000014b8 = 0x0;
    *(uint8_t*)0x6000000014b7 = 0x0;
    *(uint8_t*)0x6000000014b6 = 0x0;
    *(uint8_t*)0x6000000014b5 = 0x0;
    *(uint8_t*)0x6000000014b4 = 0x0;
    *(uint8_t*)0x6000000014b3 = 0x0;
    *(uint8_t*)0x6000000014b2 = 0x0;
    *(uint8_t*)0x6000000014b1 = 0x0;
    *(uint128_t*)0x6000000014b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000014cf = 0x0;
    *(uint8_t*)0x6000000014ce = 0x0;
    *(uint8_t*)0x6000000014cd = 0x0;
    *(uint8_t*)0x6000000014cc = 0x0;
    *(uint8_t*)0x6000000014cb = 0x0;
    *(uint8_t*)0x6000000014ca = 0x0;
    *(uint8_t*)0x6000000014c9 = 0x0;
    *(uint8_t*)0x6000000014c8 = 0x0;
    *(uint8_t*)0x6000000014c7 = 0x0;
    *(uint8_t*)0x6000000014c6 = 0x0;
    *(uint8_t*)0x6000000014c5 = 0x0;
    *(uint8_t*)0x6000000014c4 = 0x0;
    *(uint8_t*)0x6000000014c3 = 0x0;
    *(uint8_t*)0x6000000014c2 = 0x0;
    *(uint8_t*)0x6000000014c1 = 0x0;
    *(uint128_t*)0x6000000014c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000014df = 0x0;
    *(uint8_t*)0x6000000014de = 0x0;
    *(uint8_t*)0x6000000014dd = 0x0;
    *(uint8_t*)0x6000000014dc = 0x0;
    *(uint8_t*)0x6000000014db = 0x0;
    *(uint8_t*)0x6000000014da = 0x0;
    *(uint8_t*)0x6000000014d9 = 0x0;
    *(uint8_t*)0x6000000014d8 = 0x0;
    *(uint8_t*)0x6000000014d7 = 0x0;
    *(uint8_t*)0x6000000014d6 = 0x0;
    *(uint8_t*)0x6000000014d5 = 0x0;
    *(uint8_t*)0x6000000014d4 = 0x0;
    *(uint8_t*)0x6000000014d3 = 0x0;
    *(uint8_t*)0x6000000014d2 = 0x0;
    *(uint8_t*)0x6000000014d1 = 0x0;
    *(uint128_t*)0x6000000014d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000014ef = 0x0;
    *(uint8_t*)0x6000000014ee = 0x0;
    *(uint8_t*)0x6000000014ed = 0x0;
    *(uint8_t*)0x6000000014ec = 0x0;
    *(uint8_t*)0x6000000014eb = 0x0;
    *(uint8_t*)0x6000000014ea = 0x0;
    *(uint8_t*)0x6000000014e9 = 0x0;
    *(uint8_t*)0x6000000014e8 = 0x0;
    *(uint8_t*)0x6000000014e7 = 0x0;
    *(uint8_t*)0x6000000014e6 = 0x0;
    *(uint8_t*)0x6000000014e5 = 0x0;
    *(uint8_t*)0x6000000014e4 = 0x0;
    *(uint8_t*)0x6000000014e3 = 0x0;
    *(uint8_t*)0x6000000014e2 = 0x0;
    *(uint8_t*)0x6000000014e1 = 0x0;
    *(uint128_t*)0x6000000014e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000014ff = 0x0;
    *(uint8_t*)0x6000000014fe = 0x0;
    *(uint8_t*)0x6000000014fd = 0x0;
    *(uint8_t*)0x6000000014fc = 0x0;
    *(uint8_t*)0x6000000014fb = 0x0;
    *(uint8_t*)0x6000000014fa = 0x0;
    *(uint8_t*)0x6000000014f9 = 0x0;
    *(uint8_t*)0x6000000014f8 = 0x0;
    *(uint8_t*)0x6000000014f7 = 0x0;
    *(uint8_t*)0x6000000014f6 = 0x0;
    *(uint8_t*)0x6000000014f5 = 0x0;
    *(uint8_t*)0x6000000014f4 = 0x0;
    *(uint8_t*)0x6000000014f3 = 0x0;
    *(uint8_t*)0x6000000014f2 = 0x0;
    *(uint8_t*)0x6000000014f1 = 0x0;
    *(uint128_t*)0x6000000014f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000150f = 0x0;
    *(uint8_t*)0x60000000150e = 0x0;
    *(uint8_t*)0x60000000150d = 0x0;
    *(uint8_t*)0x60000000150c = 0x0;
    *(uint8_t*)0x60000000150b = 0x0;
    *(uint8_t*)0x60000000150a = 0x0;
    *(uint8_t*)0x600000001509 = 0x0;
    *(uint8_t*)0x600000001508 = 0x0;
    *(uint8_t*)0x600000001507 = 0x0;
    *(uint8_t*)0x600000001506 = 0x0;
    *(uint8_t*)0x600000001505 = 0x0;
    *(uint8_t*)0x600000001504 = 0x0;
    *(uint8_t*)0x600000001503 = 0x0;
    *(uint8_t*)0x600000001502 = 0x0;
    *(uint8_t*)0x600000001501 = 0x0;
    *(uint128_t*)0x600000001500 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000151f = 0x0;
    *(uint8_t*)0x60000000151e = 0x0;
    *(uint8_t*)0x60000000151d = 0x0;
    *(uint8_t*)0x60000000151c = 0x0;
    *(uint8_t*)0x60000000151b = 0x0;
    *(uint8_t*)0x60000000151a = 0x0;
    *(uint8_t*)0x600000001519 = 0x0;
    *(uint8_t*)0x600000001518 = 0x0;
    *(uint8_t*)0x600000001517 = 0x0;
    *(uint8_t*)0x600000001516 = 0x0;
    *(uint8_t*)0x600000001515 = 0x0;
    *(uint8_t*)0x600000001514 = 0x0;
    *(uint8_t*)0x600000001513 = 0x0;
    *(uint8_t*)0x600000001512 = 0x0;
    *(uint8_t*)0x600000001511 = 0x0;
    *(uint128_t*)0x600000001510 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000152f = 0x0;
    *(uint8_t*)0x60000000152e = 0x0;
    *(uint8_t*)0x60000000152d = 0x0;
    *(uint8_t*)0x60000000152c = 0x0;
    *(uint8_t*)0x60000000152b = 0x0;
    *(uint8_t*)0x60000000152a = 0x0;
    *(uint8_t*)0x600000001529 = 0x0;
    *(uint8_t*)0x600000001528 = 0x0;
    *(uint8_t*)0x600000001527 = 0x0;
    *(uint8_t*)0x600000001526 = 0x0;
    *(uint8_t*)0x600000001525 = 0x0;
    *(uint8_t*)0x600000001524 = 0x0;
    *(uint8_t*)0x600000001523 = 0x0;
    *(uint8_t*)0x600000001522 = 0x0;
    *(uint8_t*)0x600000001521 = 0x0;
    *(uint128_t*)0x600000001520 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t331;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000153f = 0x0;
    *(uint8_t*)0x60000000153e = 0x0;
    *(uint8_t*)0x60000000153d = 0x0;
    *(uint8_t*)0x60000000153c = 0x0;
    *(uint8_t*)0x60000000153b = 0x0;
    *(uint8_t*)0x60000000153a = 0x0;
    *(uint8_t*)0x600000001539 = 0x0;
    *(uint8_t*)0x600000001538 = 0x0;
    *(uint8_t*)0x600000001537 = 0x0;
    *(uint8_t*)0x600000001536 = 0x0;
    *(uint8_t*)0x600000001535 = 0x0;
    *(uint8_t*)0x600000001534 = 0x0;
    *(uint8_t*)0x600000001533 = 0x0;
    *(uint8_t*)0x600000001532 = 0x0;
    *(uint8_t*)0x600000001531 = 0x0;
    *(uint128_t*)0x600000001530 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000154f = 0x0;
    *(uint8_t*)0x60000000154e = 0x0;
    *(uint8_t*)0x60000000154d = 0x0;
    *(uint8_t*)0x60000000154c = 0x0;
    *(uint8_t*)0x60000000154b = 0x0;
    *(uint8_t*)0x60000000154a = 0x0;
    *(uint8_t*)0x600000001549 = 0x0;
    *(uint8_t*)0x600000001548 = 0x0;
    *(uint8_t*)0x600000001547 = 0x0;
    *(uint8_t*)0x600000001546 = 0x0;
    *(uint8_t*)0x600000001545 = 0x0;
    *(uint8_t*)0x600000001544 = 0x0;
    *(uint8_t*)0x600000001543 = 0x0;
    *(uint8_t*)0x600000001542 = 0x0;
    *(uint8_t*)0x600000001541 = 0x0;
    *(uint128_t*)0x600000001540 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000155f = 0x0;
    *(uint8_t*)0x60000000155e = 0x0;
    *(uint8_t*)0x60000000155d = 0x0;
    *(uint8_t*)0x60000000155c = 0x0;
    *(uint8_t*)0x60000000155b = 0x0;
    *(uint8_t*)0x60000000155a = 0x0;
    *(uint8_t*)0x600000001559 = 0x0;
    *(uint8_t*)0x600000001558 = 0x0;
    *(uint8_t*)0x600000001557 = 0x0;
    *(uint8_t*)0x600000001556 = 0x0;
    *(uint8_t*)0x600000001555 = 0x0;
    *(uint8_t*)0x600000001554 = 0x0;
    *(uint8_t*)0x600000001553 = 0x0;
    *(uint8_t*)0x600000001552 = 0x0;
    *(uint8_t*)0x600000001551 = 0x0;
    *(uint128_t*)0x600000001550 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000156f = 0x0;
    *(uint8_t*)0x60000000156e = 0x0;
    *(uint8_t*)0x60000000156d = 0x0;
    *(uint8_t*)0x60000000156c = 0x0;
    *(uint8_t*)0x60000000156b = 0x0;
    *(uint8_t*)0x60000000156a = 0x0;
    *(uint8_t*)0x600000001569 = 0x0;
    *(uint8_t*)0x600000001568 = 0x0;
    *(uint8_t*)0x600000001567 = 0x0;
    *(uint8_t*)0x600000001566 = 0x0;
    *(uint8_t*)0x600000001565 = 0x0;
    *(uint8_t*)0x600000001564 = 0x0;
    *(uint8_t*)0x600000001563 = 0x0;
    *(uint8_t*)0x600000001562 = 0x0;
    *(uint8_t*)0x600000001561 = 0x0;
    *(uint128_t*)0x600000001560 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000157f = 0x0;
    *(uint8_t*)0x60000000157e = 0x0;
    *(uint8_t*)0x60000000157d = 0x0;
    *(uint8_t*)0x60000000157c = 0x0;
    *(uint8_t*)0x60000000157b = 0x0;
    *(uint8_t*)0x60000000157a = 0x0;
    *(uint8_t*)0x600000001579 = 0x0;
    *(uint8_t*)0x600000001578 = 0x0;
    *(uint8_t*)0x600000001577 = 0x0;
    *(uint8_t*)0x600000001576 = 0x0;
    *(uint8_t*)0x600000001575 = 0x0;
    *(uint8_t*)0x600000001574 = 0x0;
    *(uint8_t*)0x600000001573 = 0x0;
    *(uint8_t*)0x600000001572 = 0x0;
    *(uint8_t*)0x600000001571 = 0x0;
    *(uint128_t*)0x600000001570 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000158f = 0x0;
    *(uint8_t*)0x60000000158e = 0x0;
    *(uint8_t*)0x60000000158d = 0x0;
    *(uint8_t*)0x60000000158c = 0x0;
    *(uint8_t*)0x60000000158b = 0x0;
    *(uint8_t*)0x60000000158a = 0x0;
    *(uint8_t*)0x600000001589 = 0x0;
    *(uint8_t*)0x600000001588 = 0x0;
    *(uint8_t*)0x600000001587 = 0x0;
    *(uint8_t*)0x600000001586 = 0x0;
    *(uint8_t*)0x600000001585 = 0x0;
    *(uint8_t*)0x600000001584 = 0x0;
    *(uint8_t*)0x600000001583 = 0x0;
    *(uint8_t*)0x600000001582 = 0x0;
    *(uint8_t*)0x600000001581 = 0x0;
    *(uint128_t*)0x600000001580 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000159f = 0x0;
    *(uint8_t*)0x60000000159e = 0x0;
    *(uint8_t*)0x60000000159d = 0x0;
    *(uint8_t*)0x60000000159c = 0x0;
    *(uint8_t*)0x60000000159b = 0x0;
    *(uint8_t*)0x60000000159a = 0x0;
    *(uint8_t*)0x600000001599 = 0x0;
    *(uint8_t*)0x600000001598 = 0x0;
    *(uint8_t*)0x600000001597 = 0x0;
    *(uint8_t*)0x600000001596 = 0x0;
    *(uint8_t*)0x600000001595 = 0x0;
    *(uint8_t*)0x600000001594 = 0x0;
    *(uint8_t*)0x600000001593 = 0x0;
    *(uint8_t*)0x600000001592 = 0x0;
    *(uint8_t*)0x600000001591 = 0x0;
    *(uint128_t*)0x600000001590 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000015af = 0x0;
    *(uint8_t*)0x6000000015ae = 0x0;
    *(uint8_t*)0x6000000015ad = 0x0;
    *(uint8_t*)0x6000000015ac = 0x0;
    *(uint8_t*)0x6000000015ab = 0x0;
    *(uint8_t*)0x6000000015aa = 0x0;
    *(uint8_t*)0x6000000015a9 = 0x0;
    *(uint8_t*)0x6000000015a8 = 0x0;
    *(uint8_t*)0x6000000015a7 = 0x0;
    *(uint8_t*)0x6000000015a6 = 0x0;
    *(uint8_t*)0x6000000015a5 = 0x0;
    *(uint8_t*)0x6000000015a4 = 0x0;
    *(uint8_t*)0x6000000015a3 = 0x0;
    *(uint8_t*)0x6000000015a2 = 0x0;
    *(uint8_t*)0x6000000015a1 = 0x0;
    *(uint128_t*)0x6000000015a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t334;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000015bf = 0x0;
    *(uint8_t*)0x6000000015be = 0x0;
    *(uint8_t*)0x6000000015bd = 0x0;
    *(uint8_t*)0x6000000015bc = 0x0;
    *(uint8_t*)0x6000000015bb = 0x0;
    *(uint8_t*)0x6000000015ba = 0x0;
    *(uint8_t*)0x6000000015b9 = 0x0;
    *(uint8_t*)0x6000000015b8 = 0x0;
    *(uint8_t*)0x6000000015b7 = 0x0;
    *(uint8_t*)0x6000000015b6 = 0x0;
    *(uint8_t*)0x6000000015b5 = 0x0;
    *(uint8_t*)0x6000000015b4 = 0x0;
    *(uint8_t*)0x6000000015b3 = 0x0;
    *(uint8_t*)0x6000000015b2 = 0x0;
    *(uint8_t*)0x6000000015b1 = 0x0;
    *(uint128_t*)0x6000000015b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000015cf = 0x0;
    *(uint8_t*)0x6000000015ce = 0x0;
    *(uint8_t*)0x6000000015cd = 0x0;
    *(uint8_t*)0x6000000015cc = 0x0;
    *(uint8_t*)0x6000000015cb = 0x0;
    *(uint8_t*)0x6000000015ca = 0x0;
    *(uint8_t*)0x6000000015c9 = 0x0;
    *(uint8_t*)0x6000000015c8 = 0x0;
    *(uint8_t*)0x6000000015c7 = 0x0;
    *(uint8_t*)0x6000000015c6 = 0x0;
    *(uint8_t*)0x6000000015c5 = 0x0;
    *(uint8_t*)0x6000000015c4 = 0x0;
    *(uint8_t*)0x6000000015c3 = 0x0;
    *(uint8_t*)0x6000000015c2 = 0x0;
    *(uint8_t*)0x6000000015c1 = 0x0;
    *(uint128_t*)0x6000000015c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000015df = 0x0;
    *(uint8_t*)0x6000000015de = 0x0;
    *(uint8_t*)0x6000000015dd = 0x0;
    *(uint8_t*)0x6000000015dc = 0x0;
    *(uint8_t*)0x6000000015db = 0x0;
    *(uint8_t*)0x6000000015da = 0x0;
    *(uint8_t*)0x6000000015d9 = 0x0;
    *(uint8_t*)0x6000000015d8 = 0x0;
    *(uint8_t*)0x6000000015d7 = 0x0;
    *(uint8_t*)0x6000000015d6 = 0x0;
    *(uint8_t*)0x6000000015d5 = 0x0;
    *(uint8_t*)0x6000000015d4 = 0x0;
    *(uint8_t*)0x6000000015d3 = 0x0;
    *(uint8_t*)0x6000000015d2 = 0x0;
    *(uint8_t*)0x6000000015d1 = 0x0;
    *(uint128_t*)0x6000000015d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000015ef = 0x0;
    *(uint8_t*)0x6000000015ee = 0x0;
    *(uint8_t*)0x6000000015ed = 0x0;
    *(uint8_t*)0x6000000015ec = 0x0;
    *(uint8_t*)0x6000000015eb = 0x0;
    *(uint8_t*)0x6000000015ea = 0x0;
    *(uint8_t*)0x6000000015e9 = 0x0;
    *(uint8_t*)0x6000000015e8 = 0x0;
    *(uint8_t*)0x6000000015e7 = 0x0;
    *(uint8_t*)0x6000000015e6 = 0x0;
    *(uint8_t*)0x6000000015e5 = 0x0;
    *(uint8_t*)0x6000000015e4 = 0x0;
    *(uint8_t*)0x6000000015e3 = 0x0;
    *(uint8_t*)0x6000000015e2 = 0x0;
    *(uint8_t*)0x6000000015e1 = 0x0;
    *(uint128_t*)0x6000000015e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000015ff = 0x0;
    *(uint8_t*)0x6000000015fe = 0x0;
    *(uint8_t*)0x6000000015fd = 0x0;
    *(uint8_t*)0x6000000015fc = 0x0;
    *(uint8_t*)0x6000000015fb = 0x0;
    *(uint8_t*)0x6000000015fa = 0x0;
    *(uint8_t*)0x6000000015f9 = 0x0;
    *(uint8_t*)0x6000000015f8 = 0x0;
    *(uint8_t*)0x6000000015f7 = 0x0;
    *(uint8_t*)0x6000000015f6 = 0x0;
    *(uint8_t*)0x6000000015f5 = 0x0;
    *(uint8_t*)0x6000000015f4 = 0x0;
    *(uint8_t*)0x6000000015f3 = 0x0;
    *(uint8_t*)0x6000000015f2 = 0x0;
    *(uint8_t*)0x6000000015f1 = 0x0;
    *(uint128_t*)0x6000000015f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000160f = 0x0;
    *(uint8_t*)0x60000000160e = 0x0;
    *(uint8_t*)0x60000000160d = 0x0;
    *(uint8_t*)0x60000000160c = 0x0;
    *(uint8_t*)0x60000000160b = 0x0;
    *(uint8_t*)0x60000000160a = 0x0;
    *(uint8_t*)0x600000001609 = 0x0;
    *(uint8_t*)0x600000001608 = 0x0;
    *(uint8_t*)0x600000001607 = 0x0;
    *(uint8_t*)0x600000001606 = 0x0;
    *(uint8_t*)0x600000001605 = 0x0;
    *(uint8_t*)0x600000001604 = 0x0;
    *(uint8_t*)0x600000001603 = 0x0;
    *(uint8_t*)0x600000001602 = 0x0;
    *(uint8_t*)0x600000001601 = 0x0;
    *(uint128_t*)0x600000001600 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000161f = 0x0;
    *(uint8_t*)0x60000000161e = 0x0;
    *(uint8_t*)0x60000000161d = 0x0;
    *(uint8_t*)0x60000000161c = 0x0;
    *(uint8_t*)0x60000000161b = 0x0;
    *(uint8_t*)0x60000000161a = 0x0;
    *(uint8_t*)0x600000001619 = 0x0;
    *(uint8_t*)0x600000001618 = 0x0;
    *(uint8_t*)0x600000001617 = 0x0;
    *(uint8_t*)0x600000001616 = 0x0;
    *(uint8_t*)0x600000001615 = 0x0;
    *(uint8_t*)0x600000001614 = 0x0;
    *(uint8_t*)0x600000001613 = 0x0;
    *(uint8_t*)0x600000001612 = 0x0;
    *(uint8_t*)0x600000001611 = 0x0;
    *(uint128_t*)0x600000001610 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000162f = 0x0;
    *(uint8_t*)0x60000000162e = 0x0;
    *(uint8_t*)0x60000000162d = 0x0;
    *(uint8_t*)0x60000000162c = 0x0;
    *(uint8_t*)0x60000000162b = 0x0;
    *(uint8_t*)0x60000000162a = 0x0;
    *(uint8_t*)0x600000001629 = 0x0;
    *(uint8_t*)0x600000001628 = 0x0;
    *(uint8_t*)0x600000001627 = 0x0;
    *(uint8_t*)0x600000001626 = 0x0;
    *(uint8_t*)0x600000001625 = 0x0;
    *(uint8_t*)0x600000001624 = 0x0;
    *(uint8_t*)0x600000001623 = 0x0;
    *(uint8_t*)0x600000001622 = 0x0;
    *(uint8_t*)0x600000001621 = 0x0;
    *(uint128_t*)0x600000001620 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t337;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000163f = 0x0;
    *(uint8_t*)0x60000000163e = 0x0;
    *(uint8_t*)0x60000000163d = 0x0;
    *(uint8_t*)0x60000000163c = 0x0;
    *(uint8_t*)0x60000000163b = 0x0;
    *(uint8_t*)0x60000000163a = 0x0;
    *(uint8_t*)0x600000001639 = 0x0;
    *(uint8_t*)0x600000001638 = 0x0;
    *(uint8_t*)0x600000001637 = 0x0;
    *(uint8_t*)0x600000001636 = 0x0;
    *(uint8_t*)0x600000001635 = 0x0;
    *(uint8_t*)0x600000001634 = 0x0;
    *(uint8_t*)0x600000001633 = 0x0;
    *(uint8_t*)0x600000001632 = 0x0;
    *(uint8_t*)0x600000001631 = 0x0;
    *(uint128_t*)0x600000001630 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000164f = 0x0;
    *(uint8_t*)0x60000000164e = 0x0;
    *(uint8_t*)0x60000000164d = 0x0;
    *(uint8_t*)0x60000000164c = 0x0;
    *(uint8_t*)0x60000000164b = 0x0;
    *(uint8_t*)0x60000000164a = 0x0;
    *(uint8_t*)0x600000001649 = 0x0;
    *(uint8_t*)0x600000001648 = 0x0;
    *(uint8_t*)0x600000001647 = 0x0;
    *(uint8_t*)0x600000001646 = 0x0;
    *(uint8_t*)0x600000001645 = 0x0;
    *(uint8_t*)0x600000001644 = 0x0;
    *(uint8_t*)0x600000001643 = 0x0;
    *(uint8_t*)0x600000001642 = 0x0;
    *(uint8_t*)0x600000001641 = 0x0;
    *(uint128_t*)0x600000001640 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000165f = 0x0;
    *(uint8_t*)0x60000000165e = 0x0;
    *(uint8_t*)0x60000000165d = 0x0;
    *(uint8_t*)0x60000000165c = 0x0;
    *(uint8_t*)0x60000000165b = 0x0;
    *(uint8_t*)0x60000000165a = 0x0;
    *(uint8_t*)0x600000001659 = 0x0;
    *(uint8_t*)0x600000001658 = 0x0;
    *(uint8_t*)0x600000001657 = 0x0;
    *(uint8_t*)0x600000001656 = 0x0;
    *(uint8_t*)0x600000001655 = 0x0;
    *(uint8_t*)0x600000001654 = 0x0;
    *(uint8_t*)0x600000001653 = 0x0;
    *(uint8_t*)0x600000001652 = 0x0;
    *(uint8_t*)0x600000001651 = 0x0;
    *(uint128_t*)0x600000001650 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000166f = 0x0;
    *(uint8_t*)0x60000000166e = 0x0;
    *(uint8_t*)0x60000000166d = 0x0;
    *(uint8_t*)0x60000000166c = 0x0;
    *(uint8_t*)0x60000000166b = 0x0;
    *(uint8_t*)0x60000000166a = 0x0;
    *(uint8_t*)0x600000001669 = 0x0;
    *(uint8_t*)0x600000001668 = 0x0;
    *(uint8_t*)0x600000001667 = 0x0;
    *(uint8_t*)0x600000001666 = 0x0;
    *(uint8_t*)0x600000001665 = 0x0;
    *(uint8_t*)0x600000001664 = 0x0;
    *(uint8_t*)0x600000001663 = 0x0;
    *(uint8_t*)0x600000001662 = 0x0;
    *(uint8_t*)0x600000001661 = 0x0;
    *(uint128_t*)0x600000001660 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000167f = 0x0;
    *(uint8_t*)0x60000000167e = 0x0;
    *(uint8_t*)0x60000000167d = 0x0;
    *(uint8_t*)0x60000000167c = 0x0;
    *(uint8_t*)0x60000000167b = 0x0;
    *(uint8_t*)0x60000000167a = 0x0;
    *(uint8_t*)0x600000001679 = 0x0;
    *(uint8_t*)0x600000001678 = 0x0;
    *(uint8_t*)0x600000001677 = 0x0;
    *(uint8_t*)0x600000001676 = 0x0;
    *(uint8_t*)0x600000001675 = 0x0;
    *(uint8_t*)0x600000001674 = 0x0;
    *(uint8_t*)0x600000001673 = 0x0;
    *(uint8_t*)0x600000001672 = 0x0;
    *(uint8_t*)0x600000001671 = 0x0;
    *(uint128_t*)0x600000001670 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000168f = 0x0;
    *(uint8_t*)0x60000000168e = 0x0;
    *(uint8_t*)0x60000000168d = 0x0;
    *(uint8_t*)0x60000000168c = 0x0;
    *(uint8_t*)0x60000000168b = 0x0;
    *(uint8_t*)0x60000000168a = 0x0;
    *(uint8_t*)0x600000001689 = 0x0;
    *(uint8_t*)0x600000001688 = 0x0;
    *(uint8_t*)0x600000001687 = 0x0;
    *(uint8_t*)0x600000001686 = 0x0;
    *(uint8_t*)0x600000001685 = 0x0;
    *(uint8_t*)0x600000001684 = 0x0;
    *(uint8_t*)0x600000001683 = 0x0;
    *(uint8_t*)0x600000001682 = 0x0;
    *(uint8_t*)0x600000001681 = 0x0;
    *(uint128_t*)0x600000001680 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000169f = 0x0;
    *(uint8_t*)0x60000000169e = 0x0;
    *(uint8_t*)0x60000000169d = 0x0;
    *(uint8_t*)0x60000000169c = 0x0;
    *(uint8_t*)0x60000000169b = 0x0;
    *(uint8_t*)0x60000000169a = 0x0;
    *(uint8_t*)0x600000001699 = 0x0;
    *(uint8_t*)0x600000001698 = 0x0;
    *(uint8_t*)0x600000001697 = 0x0;
    *(uint8_t*)0x600000001696 = 0x0;
    *(uint8_t*)0x600000001695 = 0x0;
    *(uint8_t*)0x600000001694 = 0x0;
    *(uint8_t*)0x600000001693 = 0x0;
    *(uint8_t*)0x600000001692 = 0x0;
    *(uint8_t*)0x600000001691 = 0x0;
    *(uint128_t*)0x600000001690 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000016af = 0x0;
    *(uint8_t*)0x6000000016ae = 0x0;
    *(uint8_t*)0x6000000016ad = 0x0;
    *(uint8_t*)0x6000000016ac = 0x0;
    *(uint8_t*)0x6000000016ab = 0x0;
    *(uint8_t*)0x6000000016aa = 0x0;
    *(uint8_t*)0x6000000016a9 = 0x0;
    *(uint8_t*)0x6000000016a8 = 0x0;
    *(uint8_t*)0x6000000016a7 = 0x0;
    *(uint8_t*)0x6000000016a6 = 0x0;
    *(uint8_t*)0x6000000016a5 = 0x0;
    *(uint8_t*)0x6000000016a4 = 0x0;
    *(uint8_t*)0x6000000016a3 = 0x0;
    *(uint8_t*)0x6000000016a2 = 0x0;
    *(uint8_t*)0x6000000016a1 = 0x0;
    *(uint128_t*)0x6000000016a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t340;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000016bf = 0x0;
    *(uint8_t*)0x6000000016be = 0x0;
    *(uint8_t*)0x6000000016bd = 0x0;
    *(uint8_t*)0x6000000016bc = 0x0;
    *(uint8_t*)0x6000000016bb = 0x0;
    *(uint8_t*)0x6000000016ba = 0x0;
    *(uint8_t*)0x6000000016b9 = 0x0;
    *(uint8_t*)0x6000000016b8 = 0x0;
    *(uint8_t*)0x6000000016b7 = 0x0;
    *(uint8_t*)0x6000000016b6 = 0x0;
    *(uint8_t*)0x6000000016b5 = 0x0;
    *(uint8_t*)0x6000000016b4 = 0x0;
    *(uint8_t*)0x6000000016b3 = 0x0;
    *(uint8_t*)0x6000000016b2 = 0x0;
    *(uint8_t*)0x6000000016b1 = 0x0;
    *(uint128_t*)0x6000000016b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000016cf = 0x0;
    *(uint8_t*)0x6000000016ce = 0x0;
    *(uint8_t*)0x6000000016cd = 0x0;
    *(uint8_t*)0x6000000016cc = 0x0;
    *(uint8_t*)0x6000000016cb = 0x0;
    *(uint8_t*)0x6000000016ca = 0x0;
    *(uint8_t*)0x6000000016c9 = 0x0;
    *(uint8_t*)0x6000000016c8 = 0x0;
    *(uint8_t*)0x6000000016c7 = 0x0;
    *(uint8_t*)0x6000000016c6 = 0x0;
    *(uint8_t*)0x6000000016c5 = 0x0;
    *(uint8_t*)0x6000000016c4 = 0x0;
    *(uint8_t*)0x6000000016c3 = 0x0;
    *(uint8_t*)0x6000000016c2 = 0x0;
    *(uint8_t*)0x6000000016c1 = 0x0;
    *(uint128_t*)0x6000000016c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000016df = 0x0;
    *(uint8_t*)0x6000000016de = 0x0;
    *(uint8_t*)0x6000000016dd = 0x0;
    *(uint8_t*)0x6000000016dc = 0x0;
    *(uint8_t*)0x6000000016db = 0x0;
    *(uint8_t*)0x6000000016da = 0x0;
    *(uint8_t*)0x6000000016d9 = 0x0;
    *(uint8_t*)0x6000000016d8 = 0x0;
    *(uint8_t*)0x6000000016d7 = 0x0;
    *(uint8_t*)0x6000000016d6 = 0x0;
    *(uint8_t*)0x6000000016d5 = 0x0;
    *(uint8_t*)0x6000000016d4 = 0x0;
    *(uint8_t*)0x6000000016d3 = 0x0;
    *(uint8_t*)0x6000000016d2 = 0x0;
    *(uint8_t*)0x6000000016d1 = 0x0;
    *(uint128_t*)0x6000000016d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000016ef = 0x0;
    *(uint8_t*)0x6000000016ee = 0x0;
    *(uint8_t*)0x6000000016ed = 0x0;
    *(uint8_t*)0x6000000016ec = 0x0;
    *(uint8_t*)0x6000000016eb = 0x0;
    *(uint8_t*)0x6000000016ea = 0x0;
    *(uint8_t*)0x6000000016e9 = 0x0;
    *(uint8_t*)0x6000000016e8 = 0x0;
    *(uint8_t*)0x6000000016e7 = 0x0;
    *(uint8_t*)0x6000000016e6 = 0x0;
    *(uint8_t*)0x6000000016e5 = 0x0;
    *(uint8_t*)0x6000000016e4 = 0x0;
    *(uint8_t*)0x6000000016e3 = 0x0;
    *(uint8_t*)0x6000000016e2 = 0x0;
    *(uint8_t*)0x6000000016e1 = 0x0;
    *(uint128_t*)0x6000000016e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000016ff = 0x0;
    *(uint8_t*)0x6000000016fe = 0x0;
    *(uint8_t*)0x6000000016fd = 0x0;
    *(uint8_t*)0x6000000016fc = 0x0;
    *(uint8_t*)0x6000000016fb = 0x0;
    *(uint8_t*)0x6000000016fa = 0x0;
    *(uint8_t*)0x6000000016f9 = 0x0;
    *(uint8_t*)0x6000000016f8 = 0x0;
    *(uint8_t*)0x6000000016f7 = 0x0;
    *(uint8_t*)0x6000000016f6 = 0x0;
    *(uint8_t*)0x6000000016f5 = 0x0;
    *(uint8_t*)0x6000000016f4 = 0x0;
    *(uint8_t*)0x6000000016f3 = 0x0;
    *(uint8_t*)0x6000000016f2 = 0x0;
    *(uint8_t*)0x6000000016f1 = 0x0;
    *(uint128_t*)0x6000000016f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000170f = 0x0;
    *(uint8_t*)0x60000000170e = 0x0;
    *(uint8_t*)0x60000000170d = 0x0;
    *(uint8_t*)0x60000000170c = 0x0;
    *(uint8_t*)0x60000000170b = 0x0;
    *(uint8_t*)0x60000000170a = 0x0;
    *(uint8_t*)0x600000001709 = 0x0;
    *(uint8_t*)0x600000001708 = 0x0;
    *(uint8_t*)0x600000001707 = 0x0;
    *(uint8_t*)0x600000001706 = 0x0;
    *(uint8_t*)0x600000001705 = 0x0;
    *(uint8_t*)0x600000001704 = 0x0;
    *(uint8_t*)0x600000001703 = 0x0;
    *(uint8_t*)0x600000001702 = 0x0;
    *(uint8_t*)0x600000001701 = 0x0;
    *(uint128_t*)0x600000001700 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000171f = 0x0;
    *(uint8_t*)0x60000000171e = 0x0;
    *(uint8_t*)0x60000000171d = 0x0;
    *(uint8_t*)0x60000000171c = 0x0;
    *(uint8_t*)0x60000000171b = 0x0;
    *(uint8_t*)0x60000000171a = 0x0;
    *(uint8_t*)0x600000001719 = 0x0;
    *(uint8_t*)0x600000001718 = 0x0;
    *(uint8_t*)0x600000001717 = 0x0;
    *(uint8_t*)0x600000001716 = 0x0;
    *(uint8_t*)0x600000001715 = 0x0;
    *(uint8_t*)0x600000001714 = 0x0;
    *(uint8_t*)0x600000001713 = 0x0;
    *(uint8_t*)0x600000001712 = 0x0;
    *(uint8_t*)0x600000001711 = 0x0;
    *(uint128_t*)0x600000001710 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000172f = 0x0;
    *(uint8_t*)0x60000000172e = 0x0;
    *(uint8_t*)0x60000000172d = 0x0;
    *(uint8_t*)0x60000000172c = 0x0;
    *(uint8_t*)0x60000000172b = 0x0;
    *(uint8_t*)0x60000000172a = 0x0;
    *(uint8_t*)0x600000001729 = 0x0;
    *(uint8_t*)0x600000001728 = 0x0;
    *(uint8_t*)0x600000001727 = 0x0;
    *(uint8_t*)0x600000001726 = 0x0;
    *(uint8_t*)0x600000001725 = 0x0;
    *(uint8_t*)0x600000001724 = 0x0;
    *(uint8_t*)0x600000001723 = 0x0;
    *(uint8_t*)0x600000001722 = 0x0;
    *(uint8_t*)0x600000001721 = 0x0;
    *(uint128_t*)0x600000001720 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t343;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000173f = 0x0;
    *(uint8_t*)0x60000000173e = 0x0;
    *(uint8_t*)0x60000000173d = 0x0;
    *(uint8_t*)0x60000000173c = 0x0;
    *(uint8_t*)0x60000000173b = 0x0;
    *(uint8_t*)0x60000000173a = 0x0;
    *(uint8_t*)0x600000001739 = 0x0;
    *(uint8_t*)0x600000001738 = 0x0;
    *(uint8_t*)0x600000001737 = 0x0;
    *(uint8_t*)0x600000001736 = 0x0;
    *(uint8_t*)0x600000001735 = 0x0;
    *(uint8_t*)0x600000001734 = 0x0;
    *(uint8_t*)0x600000001733 = 0x0;
    *(uint8_t*)0x600000001732 = 0x0;
    *(uint8_t*)0x600000001731 = 0x0;
    *(uint128_t*)0x600000001730 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000174f = 0x0;
    *(uint8_t*)0x60000000174e = 0x0;
    *(uint8_t*)0x60000000174d = 0x0;
    *(uint8_t*)0x60000000174c = 0x0;
    *(uint8_t*)0x60000000174b = 0x0;
    *(uint8_t*)0x60000000174a = 0x0;
    *(uint8_t*)0x600000001749 = 0x0;
    *(uint8_t*)0x600000001748 = 0x0;
    *(uint8_t*)0x600000001747 = 0x0;
    *(uint8_t*)0x600000001746 = 0x0;
    *(uint8_t*)0x600000001745 = 0x0;
    *(uint8_t*)0x600000001744 = 0x0;
    *(uint8_t*)0x600000001743 = 0x0;
    *(uint8_t*)0x600000001742 = 0x0;
    *(uint8_t*)0x600000001741 = 0x0;
    *(uint128_t*)0x600000001740 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000175f = 0x0;
    *(uint8_t*)0x60000000175e = 0x0;
    *(uint8_t*)0x60000000175d = 0x0;
    *(uint8_t*)0x60000000175c = 0x0;
    *(uint8_t*)0x60000000175b = 0x0;
    *(uint8_t*)0x60000000175a = 0x0;
    *(uint8_t*)0x600000001759 = 0x0;
    *(uint8_t*)0x600000001758 = 0x0;
    *(uint8_t*)0x600000001757 = 0x0;
    *(uint8_t*)0x600000001756 = 0x0;
    *(uint8_t*)0x600000001755 = 0x0;
    *(uint8_t*)0x600000001754 = 0x0;
    *(uint8_t*)0x600000001753 = 0x0;
    *(uint8_t*)0x600000001752 = 0x0;
    *(uint8_t*)0x600000001751 = 0x0;
    *(uint128_t*)0x600000001750 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000176f = 0x0;
    *(uint8_t*)0x60000000176e = 0x0;
    *(uint8_t*)0x60000000176d = 0x0;
    *(uint8_t*)0x60000000176c = 0x0;
    *(uint8_t*)0x60000000176b = 0x0;
    *(uint8_t*)0x60000000176a = 0x0;
    *(uint8_t*)0x600000001769 = 0x0;
    *(uint8_t*)0x600000001768 = 0x0;
    *(uint8_t*)0x600000001767 = 0x0;
    *(uint8_t*)0x600000001766 = 0x0;
    *(uint8_t*)0x600000001765 = 0x0;
    *(uint8_t*)0x600000001764 = 0x0;
    *(uint8_t*)0x600000001763 = 0x0;
    *(uint8_t*)0x600000001762 = 0x0;
    *(uint8_t*)0x600000001761 = 0x0;
    *(uint128_t*)0x600000001760 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000177f = 0x0;
    *(uint8_t*)0x60000000177e = 0x0;
    *(uint8_t*)0x60000000177d = 0x0;
    *(uint8_t*)0x60000000177c = 0x0;
    *(uint8_t*)0x60000000177b = 0x0;
    *(uint8_t*)0x60000000177a = 0x0;
    *(uint8_t*)0x600000001779 = 0x0;
    *(uint8_t*)0x600000001778 = 0x0;
    *(uint8_t*)0x600000001777 = 0x0;
    *(uint8_t*)0x600000001776 = 0x0;
    *(uint8_t*)0x600000001775 = 0x0;
    *(uint8_t*)0x600000001774 = 0x0;
    *(uint8_t*)0x600000001773 = 0x0;
    *(uint8_t*)0x600000001772 = 0x0;
    *(uint8_t*)0x600000001771 = 0x0;
    *(uint128_t*)0x600000001770 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000178f = 0x0;
    *(uint8_t*)0x60000000178e = 0x0;
    *(uint8_t*)0x60000000178d = 0x0;
    *(uint8_t*)0x60000000178c = 0x0;
    *(uint8_t*)0x60000000178b = 0x0;
    *(uint8_t*)0x60000000178a = 0x0;
    *(uint8_t*)0x600000001789 = 0x0;
    *(uint8_t*)0x600000001788 = 0x0;
    *(uint8_t*)0x600000001787 = 0x0;
    *(uint8_t*)0x600000001786 = 0x0;
    *(uint8_t*)0x600000001785 = 0x0;
    *(uint8_t*)0x600000001784 = 0x0;
    *(uint8_t*)0x600000001783 = 0x0;
    *(uint8_t*)0x600000001782 = 0x0;
    *(uint8_t*)0x600000001781 = 0x0;
    *(uint128_t*)0x600000001780 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000179f = 0x0;
    *(uint8_t*)0x60000000179e = 0x0;
    *(uint8_t*)0x60000000179d = 0x0;
    *(uint8_t*)0x60000000179c = 0x0;
    *(uint8_t*)0x60000000179b = 0x0;
    *(uint8_t*)0x60000000179a = 0x0;
    *(uint8_t*)0x600000001799 = 0x0;
    *(uint8_t*)0x600000001798 = 0x0;
    *(uint8_t*)0x600000001797 = 0x0;
    *(uint8_t*)0x600000001796 = 0x0;
    *(uint8_t*)0x600000001795 = 0x0;
    *(uint8_t*)0x600000001794 = 0x0;
    *(uint8_t*)0x600000001793 = 0x0;
    *(uint8_t*)0x600000001792 = 0x0;
    *(uint8_t*)0x600000001791 = 0x0;
    *(uint128_t*)0x600000001790 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000017af = 0x0;
    *(uint8_t*)0x6000000017ae = 0x0;
    *(uint8_t*)0x6000000017ad = 0x0;
    *(uint8_t*)0x6000000017ac = 0x0;
    *(uint8_t*)0x6000000017ab = 0x0;
    *(uint8_t*)0x6000000017aa = 0x0;
    *(uint8_t*)0x6000000017a9 = 0x0;
    *(uint8_t*)0x6000000017a8 = 0x0;
    *(uint8_t*)0x6000000017a7 = 0x0;
    *(uint8_t*)0x6000000017a6 = 0x0;
    *(uint8_t*)0x6000000017a5 = 0x0;
    *(uint8_t*)0x6000000017a4 = 0x0;
    *(uint8_t*)0x6000000017a3 = 0x0;
    *(uint8_t*)0x6000000017a2 = 0x0;
    *(uint8_t*)0x6000000017a1 = 0x0;
    *(uint128_t*)0x6000000017a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t346;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000017bf = 0x0;
    *(uint8_t*)0x6000000017be = 0x0;
    *(uint8_t*)0x6000000017bd = 0x0;
    *(uint8_t*)0x6000000017bc = 0x0;
    *(uint8_t*)0x6000000017bb = 0x0;
    *(uint8_t*)0x6000000017ba = 0x0;
    *(uint8_t*)0x6000000017b9 = 0x0;
    *(uint8_t*)0x6000000017b8 = 0x0;
    *(uint8_t*)0x6000000017b7 = 0x0;
    *(uint8_t*)0x6000000017b6 = 0x0;
    *(uint8_t*)0x6000000017b5 = 0x0;
    *(uint8_t*)0x6000000017b4 = 0x0;
    *(uint8_t*)0x6000000017b3 = 0x0;
    *(uint8_t*)0x6000000017b2 = 0x0;
    *(uint8_t*)0x6000000017b1 = 0x0;
    *(uint128_t*)0x6000000017b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000017cf = 0x0;
    *(uint8_t*)0x6000000017ce = 0x0;
    *(uint8_t*)0x6000000017cd = 0x0;
    *(uint8_t*)0x6000000017cc = 0x0;
    *(uint8_t*)0x6000000017cb = 0x0;
    *(uint8_t*)0x6000000017ca = 0x0;
    *(uint8_t*)0x6000000017c9 = 0x0;
    *(uint8_t*)0x6000000017c8 = 0x0;
    *(uint8_t*)0x6000000017c7 = 0x0;
    *(uint8_t*)0x6000000017c6 = 0x0;
    *(uint8_t*)0x6000000017c5 = 0x0;
    *(uint8_t*)0x6000000017c4 = 0x0;
    *(uint8_t*)0x6000000017c3 = 0x0;
    *(uint8_t*)0x6000000017c2 = 0x0;
    *(uint8_t*)0x6000000017c1 = 0x0;
    *(uint128_t*)0x6000000017c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000017df = 0x0;
    *(uint8_t*)0x6000000017de = 0x0;
    *(uint8_t*)0x6000000017dd = 0x0;
    *(uint8_t*)0x6000000017dc = 0x0;
    *(uint8_t*)0x6000000017db = 0x0;
    *(uint8_t*)0x6000000017da = 0x0;
    *(uint8_t*)0x6000000017d9 = 0x0;
    *(uint8_t*)0x6000000017d8 = 0x0;
    *(uint8_t*)0x6000000017d7 = 0x0;
    *(uint8_t*)0x6000000017d6 = 0x0;
    *(uint8_t*)0x6000000017d5 = 0x0;
    *(uint8_t*)0x6000000017d4 = 0x0;
    *(uint8_t*)0x6000000017d3 = 0x0;
    *(uint8_t*)0x6000000017d2 = 0x0;
    *(uint8_t*)0x6000000017d1 = 0x0;
    *(uint128_t*)0x6000000017d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000017ef = 0x0;
    *(uint8_t*)0x6000000017ee = 0x0;
    *(uint8_t*)0x6000000017ed = 0x0;
    *(uint8_t*)0x6000000017ec = 0x0;
    *(uint8_t*)0x6000000017eb = 0x0;
    *(uint8_t*)0x6000000017ea = 0x0;
    *(uint8_t*)0x6000000017e9 = 0x0;
    *(uint8_t*)0x6000000017e8 = 0x0;
    *(uint8_t*)0x6000000017e7 = 0x0;
    *(uint8_t*)0x6000000017e6 = 0x0;
    *(uint8_t*)0x6000000017e5 = 0x0;
    *(uint8_t*)0x6000000017e4 = 0x0;
    *(uint8_t*)0x6000000017e3 = 0x0;
    *(uint8_t*)0x6000000017e2 = 0x0;
    *(uint8_t*)0x6000000017e1 = 0x0;
    *(uint128_t*)0x6000000017e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000017ff = 0x0;
    *(uint8_t*)0x6000000017fe = 0x0;
    *(uint8_t*)0x6000000017fd = 0x0;
    *(uint8_t*)0x6000000017fc = 0x0;
    *(uint8_t*)0x6000000017fb = 0x0;
    *(uint8_t*)0x6000000017fa = 0x0;
    *(uint8_t*)0x6000000017f9 = 0x0;
    *(uint8_t*)0x6000000017f8 = 0x0;
    *(uint8_t*)0x6000000017f7 = 0x0;
    *(uint8_t*)0x6000000017f6 = 0x0;
    *(uint8_t*)0x6000000017f5 = 0x0;
    *(uint8_t*)0x6000000017f4 = 0x0;
    *(uint8_t*)0x6000000017f3 = 0x0;
    *(uint8_t*)0x6000000017f2 = 0x0;
    *(uint8_t*)0x6000000017f1 = 0x0;
    *(uint128_t*)0x6000000017f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000180f = 0x0;
    *(uint8_t*)0x60000000180e = 0x0;
    *(uint8_t*)0x60000000180d = 0x0;
    *(uint8_t*)0x60000000180c = 0x0;
    *(uint8_t*)0x60000000180b = 0x0;
    *(uint8_t*)0x60000000180a = 0x0;
    *(uint8_t*)0x600000001809 = 0x0;
    *(uint8_t*)0x600000001808 = 0x0;
    *(uint8_t*)0x600000001807 = 0x0;
    *(uint8_t*)0x600000001806 = 0x0;
    *(uint8_t*)0x600000001805 = 0x0;
    *(uint8_t*)0x600000001804 = 0x0;
    *(uint8_t*)0x600000001803 = 0x0;
    *(uint8_t*)0x600000001802 = 0x0;
    *(uint8_t*)0x600000001801 = 0x0;
    *(uint128_t*)0x600000001800 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000181f = 0x0;
    *(uint8_t*)0x60000000181e = 0x0;
    *(uint8_t*)0x60000000181d = 0x0;
    *(uint8_t*)0x60000000181c = 0x0;
    *(uint8_t*)0x60000000181b = 0x0;
    *(uint8_t*)0x60000000181a = 0x0;
    *(uint8_t*)0x600000001819 = 0x0;
    *(uint8_t*)0x600000001818 = 0x0;
    *(uint8_t*)0x600000001817 = 0x0;
    *(uint8_t*)0x600000001816 = 0x0;
    *(uint8_t*)0x600000001815 = 0x0;
    *(uint8_t*)0x600000001814 = 0x0;
    *(uint8_t*)0x600000001813 = 0x0;
    *(uint8_t*)0x600000001812 = 0x0;
    *(uint8_t*)0x600000001811 = 0x0;
    *(uint128_t*)0x600000001810 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000182f = 0x0;
    *(uint8_t*)0x60000000182e = 0x0;
    *(uint8_t*)0x60000000182d = 0x0;
    *(uint8_t*)0x60000000182c = 0x0;
    *(uint8_t*)0x60000000182b = 0x0;
    *(uint8_t*)0x60000000182a = 0x0;
    *(uint8_t*)0x600000001829 = 0x0;
    *(uint8_t*)0x600000001828 = 0x0;
    *(uint8_t*)0x600000001827 = 0x0;
    *(uint8_t*)0x600000001826 = 0x0;
    *(uint8_t*)0x600000001825 = 0x0;
    *(uint8_t*)0x600000001824 = 0x0;
    *(uint8_t*)0x600000001823 = 0x0;
    *(uint8_t*)0x600000001822 = 0x0;
    *(uint8_t*)0x600000001821 = 0x0;
    *(uint128_t*)0x600000001820 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t349;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000183f = 0x0;
    *(uint8_t*)0x60000000183e = 0x0;
    *(uint8_t*)0x60000000183d = 0x0;
    *(uint8_t*)0x60000000183c = 0x0;
    *(uint8_t*)0x60000000183b = 0x0;
    *(uint8_t*)0x60000000183a = 0x0;
    *(uint8_t*)0x600000001839 = 0x0;
    *(uint8_t*)0x600000001838 = 0x0;
    *(uint8_t*)0x600000001837 = 0x0;
    *(uint8_t*)0x600000001836 = 0x0;
    *(uint8_t*)0x600000001835 = 0x0;
    *(uint8_t*)0x600000001834 = 0x0;
    *(uint8_t*)0x600000001833 = 0x0;
    *(uint8_t*)0x600000001832 = 0x0;
    *(uint8_t*)0x600000001831 = 0x0;
    *(uint128_t*)0x600000001830 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000184f = 0x0;
    *(uint8_t*)0x60000000184e = 0x0;
    *(uint8_t*)0x60000000184d = 0x0;
    *(uint8_t*)0x60000000184c = 0x0;
    *(uint8_t*)0x60000000184b = 0x0;
    *(uint8_t*)0x60000000184a = 0x0;
    *(uint8_t*)0x600000001849 = 0x0;
    *(uint8_t*)0x600000001848 = 0x0;
    *(uint8_t*)0x600000001847 = 0x0;
    *(uint8_t*)0x600000001846 = 0x0;
    *(uint8_t*)0x600000001845 = 0x0;
    *(uint8_t*)0x600000001844 = 0x0;
    *(uint8_t*)0x600000001843 = 0x0;
    *(uint8_t*)0x600000001842 = 0x0;
    *(uint8_t*)0x600000001841 = 0x0;
    *(uint128_t*)0x600000001840 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000185f = 0x0;
    *(uint8_t*)0x60000000185e = 0x0;
    *(uint8_t*)0x60000000185d = 0x0;
    *(uint8_t*)0x60000000185c = 0x0;
    *(uint8_t*)0x60000000185b = 0x0;
    *(uint8_t*)0x60000000185a = 0x0;
    *(uint8_t*)0x600000001859 = 0x0;
    *(uint8_t*)0x600000001858 = 0x0;
    *(uint8_t*)0x600000001857 = 0x0;
    *(uint8_t*)0x600000001856 = 0x0;
    *(uint8_t*)0x600000001855 = 0x0;
    *(uint8_t*)0x600000001854 = 0x0;
    *(uint8_t*)0x600000001853 = 0x0;
    *(uint8_t*)0x600000001852 = 0x0;
    *(uint8_t*)0x600000001851 = 0x0;
    *(uint128_t*)0x600000001850 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000186f = 0x0;
    *(uint8_t*)0x60000000186e = 0x0;
    *(uint8_t*)0x60000000186d = 0x0;
    *(uint8_t*)0x60000000186c = 0x0;
    *(uint8_t*)0x60000000186b = 0x0;
    *(uint8_t*)0x60000000186a = 0x0;
    *(uint8_t*)0x600000001869 = 0x0;
    *(uint8_t*)0x600000001868 = 0x0;
    *(uint8_t*)0x600000001867 = 0x0;
    *(uint8_t*)0x600000001866 = 0x0;
    *(uint8_t*)0x600000001865 = 0x0;
    *(uint8_t*)0x600000001864 = 0x0;
    *(uint8_t*)0x600000001863 = 0x0;
    *(uint8_t*)0x600000001862 = 0x0;
    *(uint8_t*)0x600000001861 = 0x0;
    *(uint128_t*)0x600000001860 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000187f = 0x0;
    *(uint8_t*)0x60000000187e = 0x0;
    *(uint8_t*)0x60000000187d = 0x0;
    *(uint8_t*)0x60000000187c = 0x0;
    *(uint8_t*)0x60000000187b = 0x0;
    *(uint8_t*)0x60000000187a = 0x0;
    *(uint8_t*)0x600000001879 = 0x0;
    *(uint8_t*)0x600000001878 = 0x0;
    *(uint8_t*)0x600000001877 = 0x0;
    *(uint8_t*)0x600000001876 = 0x0;
    *(uint8_t*)0x600000001875 = 0x0;
    *(uint8_t*)0x600000001874 = 0x0;
    *(uint8_t*)0x600000001873 = 0x0;
    *(uint8_t*)0x600000001872 = 0x0;
    *(uint8_t*)0x600000001871 = 0x0;
    *(uint128_t*)0x600000001870 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000188f = 0x0;
    *(uint8_t*)0x60000000188e = 0x0;
    *(uint8_t*)0x60000000188d = 0x0;
    *(uint8_t*)0x60000000188c = 0x0;
    *(uint8_t*)0x60000000188b = 0x0;
    *(uint8_t*)0x60000000188a = 0x0;
    *(uint8_t*)0x600000001889 = 0x0;
    *(uint8_t*)0x600000001888 = 0x0;
    *(uint8_t*)0x600000001887 = 0x0;
    *(uint8_t*)0x600000001886 = 0x0;
    *(uint8_t*)0x600000001885 = 0x0;
    *(uint8_t*)0x600000001884 = 0x0;
    *(uint8_t*)0x600000001883 = 0x0;
    *(uint8_t*)0x600000001882 = 0x0;
    *(uint8_t*)0x600000001881 = 0x0;
    *(uint128_t*)0x600000001880 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000189f = 0x0;
    *(uint8_t*)0x60000000189e = 0x0;
    *(uint8_t*)0x60000000189d = 0x0;
    *(uint8_t*)0x60000000189c = 0x0;
    *(uint8_t*)0x60000000189b = 0x0;
    *(uint8_t*)0x60000000189a = 0x0;
    *(uint8_t*)0x600000001899 = 0x0;
    *(uint8_t*)0x600000001898 = 0x0;
    *(uint8_t*)0x600000001897 = 0x0;
    *(uint8_t*)0x600000001896 = 0x0;
    *(uint8_t*)0x600000001895 = 0x0;
    *(uint8_t*)0x600000001894 = 0x0;
    *(uint8_t*)0x600000001893 = 0x0;
    *(uint8_t*)0x600000001892 = 0x0;
    *(uint8_t*)0x600000001891 = 0x0;
    *(uint128_t*)0x600000001890 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000018af = 0x0;
    *(uint8_t*)0x6000000018ae = 0x0;
    *(uint8_t*)0x6000000018ad = 0x0;
    *(uint8_t*)0x6000000018ac = 0x0;
    *(uint8_t*)0x6000000018ab = 0x0;
    *(uint8_t*)0x6000000018aa = 0x0;
    *(uint8_t*)0x6000000018a9 = 0x0;
    *(uint8_t*)0x6000000018a8 = 0x0;
    *(uint8_t*)0x6000000018a7 = 0x0;
    *(uint8_t*)0x6000000018a6 = 0x0;
    *(uint8_t*)0x6000000018a5 = 0x0;
    *(uint8_t*)0x6000000018a4 = 0x0;
    *(uint8_t*)0x6000000018a3 = 0x0;
    *(uint8_t*)0x6000000018a2 = 0x0;
    *(uint8_t*)0x6000000018a1 = 0x0;
    *(uint128_t*)0x6000000018a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t352;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000018bf = 0x0;
    *(uint8_t*)0x6000000018be = 0x0;
    *(uint8_t*)0x6000000018bd = 0x0;
    *(uint8_t*)0x6000000018bc = 0x0;
    *(uint8_t*)0x6000000018bb = 0x0;
    *(uint8_t*)0x6000000018ba = 0x0;
    *(uint8_t*)0x6000000018b9 = 0x0;
    *(uint8_t*)0x6000000018b8 = 0x0;
    *(uint8_t*)0x6000000018b7 = 0x0;
    *(uint8_t*)0x6000000018b6 = 0x0;
    *(uint8_t*)0x6000000018b5 = 0x0;
    *(uint8_t*)0x6000000018b4 = 0x0;
    *(uint8_t*)0x6000000018b3 = 0x0;
    *(uint8_t*)0x6000000018b2 = 0x0;
    *(uint8_t*)0x6000000018b1 = 0x0;
    *(uint128_t*)0x6000000018b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000018cf = 0x0;
    *(uint8_t*)0x6000000018ce = 0x0;
    *(uint8_t*)0x6000000018cd = 0x0;
    *(uint8_t*)0x6000000018cc = 0x0;
    *(uint8_t*)0x6000000018cb = 0x0;
    *(uint8_t*)0x6000000018ca = 0x0;
    *(uint8_t*)0x6000000018c9 = 0x0;
    *(uint8_t*)0x6000000018c8 = 0x0;
    *(uint8_t*)0x6000000018c7 = 0x0;
    *(uint8_t*)0x6000000018c6 = 0x0;
    *(uint8_t*)0x6000000018c5 = 0x0;
    *(uint8_t*)0x6000000018c4 = 0x0;
    *(uint8_t*)0x6000000018c3 = 0x0;
    *(uint8_t*)0x6000000018c2 = 0x0;
    *(uint8_t*)0x6000000018c1 = 0x0;
    *(uint128_t*)0x6000000018c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000018df = 0x0;
    *(uint8_t*)0x6000000018de = 0x0;
    *(uint8_t*)0x6000000018dd = 0x0;
    *(uint8_t*)0x6000000018dc = 0x0;
    *(uint8_t*)0x6000000018db = 0x0;
    *(uint8_t*)0x6000000018da = 0x0;
    *(uint8_t*)0x6000000018d9 = 0x0;
    *(uint8_t*)0x6000000018d8 = 0x0;
    *(uint8_t*)0x6000000018d7 = 0x0;
    *(uint8_t*)0x6000000018d6 = 0x0;
    *(uint8_t*)0x6000000018d5 = 0x0;
    *(uint8_t*)0x6000000018d4 = 0x0;
    *(uint8_t*)0x6000000018d3 = 0x0;
    *(uint8_t*)0x6000000018d2 = 0x0;
    *(uint8_t*)0x6000000018d1 = 0x0;
    *(uint128_t*)0x6000000018d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000018ef = 0x0;
    *(uint8_t*)0x6000000018ee = 0x0;
    *(uint8_t*)0x6000000018ed = 0x0;
    *(uint8_t*)0x6000000018ec = 0x0;
    *(uint8_t*)0x6000000018eb = 0x0;
    *(uint8_t*)0x6000000018ea = 0x0;
    *(uint8_t*)0x6000000018e9 = 0x0;
    *(uint8_t*)0x6000000018e8 = 0x0;
    *(uint8_t*)0x6000000018e7 = 0x0;
    *(uint8_t*)0x6000000018e6 = 0x0;
    *(uint8_t*)0x6000000018e5 = 0x0;
    *(uint8_t*)0x6000000018e4 = 0x0;
    *(uint8_t*)0x6000000018e3 = 0x0;
    *(uint8_t*)0x6000000018e2 = 0x0;
    *(uint8_t*)0x6000000018e1 = 0x0;
    *(uint128_t*)0x6000000018e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000018ff = 0x0;
    *(uint8_t*)0x6000000018fe = 0x0;
    *(uint8_t*)0x6000000018fd = 0x0;
    *(uint8_t*)0x6000000018fc = 0x0;
    *(uint8_t*)0x6000000018fb = 0x0;
    *(uint8_t*)0x6000000018fa = 0x0;
    *(uint8_t*)0x6000000018f9 = 0x0;
    *(uint8_t*)0x6000000018f8 = 0x0;
    *(uint8_t*)0x6000000018f7 = 0x0;
    *(uint8_t*)0x6000000018f6 = 0x0;
    *(uint8_t*)0x6000000018f5 = 0x0;
    *(uint8_t*)0x6000000018f4 = 0x0;
    *(uint8_t*)0x6000000018f3 = 0x0;
    *(uint8_t*)0x6000000018f2 = 0x0;
    *(uint8_t*)0x6000000018f1 = 0x0;
    *(uint128_t*)0x6000000018f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000190f = 0x0;
    *(uint8_t*)0x60000000190e = 0x0;
    *(uint8_t*)0x60000000190d = 0x0;
    *(uint8_t*)0x60000000190c = 0x0;
    *(uint8_t*)0x60000000190b = 0x0;
    *(uint8_t*)0x60000000190a = 0x0;
    *(uint8_t*)0x600000001909 = 0x0;
    *(uint8_t*)0x600000001908 = 0x0;
    *(uint8_t*)0x600000001907 = 0x0;
    *(uint8_t*)0x600000001906 = 0x0;
    *(uint8_t*)0x600000001905 = 0x0;
    *(uint8_t*)0x600000001904 = 0x0;
    *(uint8_t*)0x600000001903 = 0x0;
    *(uint8_t*)0x600000001902 = 0x0;
    *(uint8_t*)0x600000001901 = 0x0;
    *(uint128_t*)0x600000001900 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000191f = 0x0;
    *(uint8_t*)0x60000000191e = 0x0;
    *(uint8_t*)0x60000000191d = 0x0;
    *(uint8_t*)0x60000000191c = 0x0;
    *(uint8_t*)0x60000000191b = 0x0;
    *(uint8_t*)0x60000000191a = 0x0;
    *(uint8_t*)0x600000001919 = 0x0;
    *(uint8_t*)0x600000001918 = 0x0;
    *(uint8_t*)0x600000001917 = 0x0;
    *(uint8_t*)0x600000001916 = 0x0;
    *(uint8_t*)0x600000001915 = 0x0;
    *(uint8_t*)0x600000001914 = 0x0;
    *(uint8_t*)0x600000001913 = 0x0;
    *(uint8_t*)0x600000001912 = 0x0;
    *(uint8_t*)0x600000001911 = 0x0;
    *(uint128_t*)0x600000001910 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000192f = 0x0;
    *(uint8_t*)0x60000000192e = 0x0;
    *(uint8_t*)0x60000000192d = 0x0;
    *(uint8_t*)0x60000000192c = 0x0;
    *(uint8_t*)0x60000000192b = 0x0;
    *(uint8_t*)0x60000000192a = 0x0;
    *(uint8_t*)0x600000001929 = 0x0;
    *(uint8_t*)0x600000001928 = 0x0;
    *(uint8_t*)0x600000001927 = 0x0;
    *(uint8_t*)0x600000001926 = 0x0;
    *(uint8_t*)0x600000001925 = 0x0;
    *(uint8_t*)0x600000001924 = 0x0;
    *(uint8_t*)0x600000001923 = 0x0;
    *(uint8_t*)0x600000001922 = 0x0;
    *(uint8_t*)0x600000001921 = 0x0;
    *(uint128_t*)0x600000001920 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t355;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000193f = 0x0;
    *(uint8_t*)0x60000000193e = 0x0;
    *(uint8_t*)0x60000000193d = 0x0;
    *(uint8_t*)0x60000000193c = 0x0;
    *(uint8_t*)0x60000000193b = 0x0;
    *(uint8_t*)0x60000000193a = 0x0;
    *(uint8_t*)0x600000001939 = 0x0;
    *(uint8_t*)0x600000001938 = 0x0;
    *(uint8_t*)0x600000001937 = 0x0;
    *(uint8_t*)0x600000001936 = 0x0;
    *(uint8_t*)0x600000001935 = 0x0;
    *(uint8_t*)0x600000001934 = 0x0;
    *(uint8_t*)0x600000001933 = 0x0;
    *(uint8_t*)0x600000001932 = 0x0;
    *(uint8_t*)0x600000001931 = 0x0;
    *(uint128_t*)0x600000001930 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000194f = 0x0;
    *(uint8_t*)0x60000000194e = 0x0;
    *(uint8_t*)0x60000000194d = 0x0;
    *(uint8_t*)0x60000000194c = 0x0;
    *(uint8_t*)0x60000000194b = 0x0;
    *(uint8_t*)0x60000000194a = 0x0;
    *(uint8_t*)0x600000001949 = 0x0;
    *(uint8_t*)0x600000001948 = 0x0;
    *(uint8_t*)0x600000001947 = 0x0;
    *(uint8_t*)0x600000001946 = 0x0;
    *(uint8_t*)0x600000001945 = 0x0;
    *(uint8_t*)0x600000001944 = 0x0;
    *(uint8_t*)0x600000001943 = 0x0;
    *(uint8_t*)0x600000001942 = 0x0;
    *(uint8_t*)0x600000001941 = 0x0;
    *(uint128_t*)0x600000001940 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000195f = 0x0;
    *(uint8_t*)0x60000000195e = 0x0;
    *(uint8_t*)0x60000000195d = 0x0;
    *(uint8_t*)0x60000000195c = 0x0;
    *(uint8_t*)0x60000000195b = 0x0;
    *(uint8_t*)0x60000000195a = 0x0;
    *(uint8_t*)0x600000001959 = 0x0;
    *(uint8_t*)0x600000001958 = 0x0;
    *(uint8_t*)0x600000001957 = 0x0;
    *(uint8_t*)0x600000001956 = 0x0;
    *(uint8_t*)0x600000001955 = 0x0;
    *(uint8_t*)0x600000001954 = 0x0;
    *(uint8_t*)0x600000001953 = 0x0;
    *(uint8_t*)0x600000001952 = 0x0;
    *(uint8_t*)0x600000001951 = 0x0;
    *(uint128_t*)0x600000001950 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000196f = 0x0;
    *(uint8_t*)0x60000000196e = 0x0;
    *(uint8_t*)0x60000000196d = 0x0;
    *(uint8_t*)0x60000000196c = 0x0;
    *(uint8_t*)0x60000000196b = 0x0;
    *(uint8_t*)0x60000000196a = 0x0;
    *(uint8_t*)0x600000001969 = 0x0;
    *(uint8_t*)0x600000001968 = 0x0;
    *(uint8_t*)0x600000001967 = 0x0;
    *(uint8_t*)0x600000001966 = 0x0;
    *(uint8_t*)0x600000001965 = 0x0;
    *(uint8_t*)0x600000001964 = 0x0;
    *(uint8_t*)0x600000001963 = 0x0;
    *(uint8_t*)0x600000001962 = 0x0;
    *(uint8_t*)0x600000001961 = 0x0;
    *(uint128_t*)0x600000001960 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000197f = 0x0;
    *(uint8_t*)0x60000000197e = 0x0;
    *(uint8_t*)0x60000000197d = 0x0;
    *(uint8_t*)0x60000000197c = 0x0;
    *(uint8_t*)0x60000000197b = 0x0;
    *(uint8_t*)0x60000000197a = 0x0;
    *(uint8_t*)0x600000001979 = 0x0;
    *(uint8_t*)0x600000001978 = 0x0;
    *(uint8_t*)0x600000001977 = 0x0;
    *(uint8_t*)0x600000001976 = 0x0;
    *(uint8_t*)0x600000001975 = 0x0;
    *(uint8_t*)0x600000001974 = 0x0;
    *(uint8_t*)0x600000001973 = 0x0;
    *(uint8_t*)0x600000001972 = 0x0;
    *(uint8_t*)0x600000001971 = 0x0;
    *(uint128_t*)0x600000001970 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000198f = 0x0;
    *(uint8_t*)0x60000000198e = 0x0;
    *(uint8_t*)0x60000000198d = 0x0;
    *(uint8_t*)0x60000000198c = 0x0;
    *(uint8_t*)0x60000000198b = 0x0;
    *(uint8_t*)0x60000000198a = 0x0;
    *(uint8_t*)0x600000001989 = 0x0;
    *(uint8_t*)0x600000001988 = 0x0;
    *(uint8_t*)0x600000001987 = 0x0;
    *(uint8_t*)0x600000001986 = 0x0;
    *(uint8_t*)0x600000001985 = 0x0;
    *(uint8_t*)0x600000001984 = 0x0;
    *(uint8_t*)0x600000001983 = 0x0;
    *(uint8_t*)0x600000001982 = 0x0;
    *(uint8_t*)0x600000001981 = 0x0;
    *(uint128_t*)0x600000001980 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000199f = 0x0;
    *(uint8_t*)0x60000000199e = 0x0;
    *(uint8_t*)0x60000000199d = 0x0;
    *(uint8_t*)0x60000000199c = 0x0;
    *(uint8_t*)0x60000000199b = 0x0;
    *(uint8_t*)0x60000000199a = 0x0;
    *(uint8_t*)0x600000001999 = 0x0;
    *(uint8_t*)0x600000001998 = 0x0;
    *(uint8_t*)0x600000001997 = 0x0;
    *(uint8_t*)0x600000001996 = 0x0;
    *(uint8_t*)0x600000001995 = 0x0;
    *(uint8_t*)0x600000001994 = 0x0;
    *(uint8_t*)0x600000001993 = 0x0;
    *(uint8_t*)0x600000001992 = 0x0;
    *(uint8_t*)0x600000001991 = 0x0;
    *(uint128_t*)0x600000001990 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000019af = 0x0;
    *(uint8_t*)0x6000000019ae = 0x0;
    *(uint8_t*)0x6000000019ad = 0x0;
    *(uint8_t*)0x6000000019ac = 0x0;
    *(uint8_t*)0x6000000019ab = 0x0;
    *(uint8_t*)0x6000000019aa = 0x0;
    *(uint8_t*)0x6000000019a9 = 0x0;
    *(uint8_t*)0x6000000019a8 = 0x0;
    *(uint8_t*)0x6000000019a7 = 0x0;
    *(uint8_t*)0x6000000019a6 = 0x0;
    *(uint8_t*)0x6000000019a5 = 0x0;
    *(uint8_t*)0x6000000019a4 = 0x0;
    *(uint8_t*)0x6000000019a3 = 0x0;
    *(uint8_t*)0x6000000019a2 = 0x0;
    *(uint8_t*)0x6000000019a1 = 0x0;
    *(uint128_t*)0x6000000019a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t358;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000019bf = 0x0;
    *(uint8_t*)0x6000000019be = 0x0;
    *(uint8_t*)0x6000000019bd = 0x0;
    *(uint8_t*)0x6000000019bc = 0x0;
    *(uint8_t*)0x6000000019bb = 0x0;
    *(uint8_t*)0x6000000019ba = 0x0;
    *(uint8_t*)0x6000000019b9 = 0x0;
    *(uint8_t*)0x6000000019b8 = 0x0;
    *(uint8_t*)0x6000000019b7 = 0x0;
    *(uint8_t*)0x6000000019b6 = 0x0;
    *(uint8_t*)0x6000000019b5 = 0x0;
    *(uint8_t*)0x6000000019b4 = 0x0;
    *(uint8_t*)0x6000000019b3 = 0x0;
    *(uint8_t*)0x6000000019b2 = 0x0;
    *(uint8_t*)0x6000000019b1 = 0x0;
    *(uint128_t*)0x6000000019b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000019cf = 0x0;
    *(uint8_t*)0x6000000019ce = 0x0;
    *(uint8_t*)0x6000000019cd = 0x0;
    *(uint8_t*)0x6000000019cc = 0x0;
    *(uint8_t*)0x6000000019cb = 0x0;
    *(uint8_t*)0x6000000019ca = 0x0;
    *(uint8_t*)0x6000000019c9 = 0x0;
    *(uint8_t*)0x6000000019c8 = 0x0;
    *(uint8_t*)0x6000000019c7 = 0x0;
    *(uint8_t*)0x6000000019c6 = 0x0;
    *(uint8_t*)0x6000000019c5 = 0x0;
    *(uint8_t*)0x6000000019c4 = 0x0;
    *(uint8_t*)0x6000000019c3 = 0x0;
    *(uint8_t*)0x6000000019c2 = 0x0;
    *(uint8_t*)0x6000000019c1 = 0x0;
    *(uint128_t*)0x6000000019c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000019df = 0x0;
    *(uint8_t*)0x6000000019de = 0x0;
    *(uint8_t*)0x6000000019dd = 0x0;
    *(uint8_t*)0x6000000019dc = 0x0;
    *(uint8_t*)0x6000000019db = 0x0;
    *(uint8_t*)0x6000000019da = 0x0;
    *(uint8_t*)0x6000000019d9 = 0x0;
    *(uint8_t*)0x6000000019d8 = 0x0;
    *(uint8_t*)0x6000000019d7 = 0x0;
    *(uint8_t*)0x6000000019d6 = 0x0;
    *(uint8_t*)0x6000000019d5 = 0x0;
    *(uint8_t*)0x6000000019d4 = 0x0;
    *(uint8_t*)0x6000000019d3 = 0x0;
    *(uint8_t*)0x6000000019d2 = 0x0;
    *(uint8_t*)0x6000000019d1 = 0x0;
    *(uint128_t*)0x6000000019d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000019ef = 0x0;
    *(uint8_t*)0x6000000019ee = 0x0;
    *(uint8_t*)0x6000000019ed = 0x0;
    *(uint8_t*)0x6000000019ec = 0x0;
    *(uint8_t*)0x6000000019eb = 0x0;
    *(uint8_t*)0x6000000019ea = 0x0;
    *(uint8_t*)0x6000000019e9 = 0x0;
    *(uint8_t*)0x6000000019e8 = 0x0;
    *(uint8_t*)0x6000000019e7 = 0x0;
    *(uint8_t*)0x6000000019e6 = 0x0;
    *(uint8_t*)0x6000000019e5 = 0x0;
    *(uint8_t*)0x6000000019e4 = 0x0;
    *(uint8_t*)0x6000000019e3 = 0x0;
    *(uint8_t*)0x6000000019e2 = 0x0;
    *(uint8_t*)0x6000000019e1 = 0x0;
    *(uint128_t*)0x6000000019e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000019ff = 0x0;
    *(uint8_t*)0x6000000019fe = 0x0;
    *(uint8_t*)0x6000000019fd = 0x0;
    *(uint8_t*)0x6000000019fc = 0x0;
    *(uint8_t*)0x6000000019fb = 0x0;
    *(uint8_t*)0x6000000019fa = 0x0;
    *(uint8_t*)0x6000000019f9 = 0x0;
    *(uint8_t*)0x6000000019f8 = 0x0;
    *(uint8_t*)0x6000000019f7 = 0x0;
    *(uint8_t*)0x6000000019f6 = 0x0;
    *(uint8_t*)0x6000000019f5 = 0x0;
    *(uint8_t*)0x6000000019f4 = 0x0;
    *(uint8_t*)0x6000000019f3 = 0x0;
    *(uint8_t*)0x6000000019f2 = 0x0;
    *(uint8_t*)0x6000000019f1 = 0x0;
    *(uint128_t*)0x6000000019f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001a0f = 0x0;
    *(uint8_t*)0x600000001a0e = 0x0;
    *(uint8_t*)0x600000001a0d = 0x0;
    *(uint8_t*)0x600000001a0c = 0x0;
    *(uint8_t*)0x600000001a0b = 0x0;
    *(uint8_t*)0x600000001a0a = 0x0;
    *(uint8_t*)0x600000001a09 = 0x0;
    *(uint8_t*)0x600000001a08 = 0x0;
    *(uint8_t*)0x600000001a07 = 0x0;
    *(uint8_t*)0x600000001a06 = 0x0;
    *(uint8_t*)0x600000001a05 = 0x0;
    *(uint8_t*)0x600000001a04 = 0x0;
    *(uint8_t*)0x600000001a03 = 0x0;
    *(uint8_t*)0x600000001a02 = 0x0;
    *(uint8_t*)0x600000001a01 = 0x0;
    *(uint128_t*)0x600000001a00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001a1f = 0x0;
    *(uint8_t*)0x600000001a1e = 0x0;
    *(uint8_t*)0x600000001a1d = 0x0;
    *(uint8_t*)0x600000001a1c = 0x0;
    *(uint8_t*)0x600000001a1b = 0x0;
    *(uint8_t*)0x600000001a1a = 0x0;
    *(uint8_t*)0x600000001a19 = 0x0;
    *(uint8_t*)0x600000001a18 = 0x0;
    *(uint8_t*)0x600000001a17 = 0x0;
    *(uint8_t*)0x600000001a16 = 0x0;
    *(uint8_t*)0x600000001a15 = 0x0;
    *(uint8_t*)0x600000001a14 = 0x0;
    *(uint8_t*)0x600000001a13 = 0x0;
    *(uint8_t*)0x600000001a12 = 0x0;
    *(uint8_t*)0x600000001a11 = 0x0;
    *(uint128_t*)0x600000001a10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001a2f = 0x0;
    *(uint8_t*)0x600000001a2e = 0x0;
    *(uint8_t*)0x600000001a2d = 0x0;
    *(uint8_t*)0x600000001a2c = 0x0;
    *(uint8_t*)0x600000001a2b = 0x0;
    *(uint8_t*)0x600000001a2a = 0x0;
    *(uint8_t*)0x600000001a29 = 0x0;
    *(uint8_t*)0x600000001a28 = 0x0;
    *(uint8_t*)0x600000001a27 = 0x0;
    *(uint8_t*)0x600000001a26 = 0x0;
    *(uint8_t*)0x600000001a25 = 0x0;
    *(uint8_t*)0x600000001a24 = 0x0;
    *(uint8_t*)0x600000001a23 = 0x0;
    *(uint8_t*)0x600000001a22 = 0x0;
    *(uint8_t*)0x600000001a21 = 0x0;
    *(uint128_t*)0x600000001a20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t361;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001a3f = 0x0;
    *(uint8_t*)0x600000001a3e = 0x0;
    *(uint8_t*)0x600000001a3d = 0x0;
    *(uint8_t*)0x600000001a3c = 0x0;
    *(uint8_t*)0x600000001a3b = 0x0;
    *(uint8_t*)0x600000001a3a = 0x0;
    *(uint8_t*)0x600000001a39 = 0x0;
    *(uint8_t*)0x600000001a38 = 0x0;
    *(uint8_t*)0x600000001a37 = 0x0;
    *(uint8_t*)0x600000001a36 = 0x0;
    *(uint8_t*)0x600000001a35 = 0x0;
    *(uint8_t*)0x600000001a34 = 0x0;
    *(uint8_t*)0x600000001a33 = 0x0;
    *(uint8_t*)0x600000001a32 = 0x0;
    *(uint8_t*)0x600000001a31 = 0x0;
    *(uint128_t*)0x600000001a30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001a4f = 0x0;
    *(uint8_t*)0x600000001a4e = 0x0;
    *(uint8_t*)0x600000001a4d = 0x0;
    *(uint8_t*)0x600000001a4c = 0x0;
    *(uint8_t*)0x600000001a4b = 0x0;
    *(uint8_t*)0x600000001a4a = 0x0;
    *(uint8_t*)0x600000001a49 = 0x0;
    *(uint8_t*)0x600000001a48 = 0x0;
    *(uint8_t*)0x600000001a47 = 0x0;
    *(uint8_t*)0x600000001a46 = 0x0;
    *(uint8_t*)0x600000001a45 = 0x0;
    *(uint8_t*)0x600000001a44 = 0x0;
    *(uint8_t*)0x600000001a43 = 0x0;
    *(uint8_t*)0x600000001a42 = 0x0;
    *(uint8_t*)0x600000001a41 = 0x0;
    *(uint128_t*)0x600000001a40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001a5f = 0x0;
    *(uint8_t*)0x600000001a5e = 0x0;
    *(uint8_t*)0x600000001a5d = 0x0;
    *(uint8_t*)0x600000001a5c = 0x0;
    *(uint8_t*)0x600000001a5b = 0x0;
    *(uint8_t*)0x600000001a5a = 0x0;
    *(uint8_t*)0x600000001a59 = 0x0;
    *(uint8_t*)0x600000001a58 = 0x0;
    *(uint8_t*)0x600000001a57 = 0x0;
    *(uint8_t*)0x600000001a56 = 0x0;
    *(uint8_t*)0x600000001a55 = 0x0;
    *(uint8_t*)0x600000001a54 = 0x0;
    *(uint8_t*)0x600000001a53 = 0x0;
    *(uint8_t*)0x600000001a52 = 0x0;
    *(uint8_t*)0x600000001a51 = 0x0;
    *(uint128_t*)0x600000001a50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001a6f = 0x0;
    *(uint8_t*)0x600000001a6e = 0x0;
    *(uint8_t*)0x600000001a6d = 0x0;
    *(uint8_t*)0x600000001a6c = 0x0;
    *(uint8_t*)0x600000001a6b = 0x0;
    *(uint8_t*)0x600000001a6a = 0x0;
    *(uint8_t*)0x600000001a69 = 0x0;
    *(uint8_t*)0x600000001a68 = 0x0;
    *(uint8_t*)0x600000001a67 = 0x0;
    *(uint8_t*)0x600000001a66 = 0x0;
    *(uint8_t*)0x600000001a65 = 0x0;
    *(uint8_t*)0x600000001a64 = 0x0;
    *(uint8_t*)0x600000001a63 = 0x0;
    *(uint8_t*)0x600000001a62 = 0x0;
    *(uint8_t*)0x600000001a61 = 0x0;
    *(uint128_t*)0x600000001a60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001a7f = 0x0;
    *(uint8_t*)0x600000001a7e = 0x0;
    *(uint8_t*)0x600000001a7d = 0x0;
    *(uint8_t*)0x600000001a7c = 0x0;
    *(uint8_t*)0x600000001a7b = 0x0;
    *(uint8_t*)0x600000001a7a = 0x0;
    *(uint8_t*)0x600000001a79 = 0x0;
    *(uint8_t*)0x600000001a78 = 0x0;
    *(uint8_t*)0x600000001a77 = 0x0;
    *(uint8_t*)0x600000001a76 = 0x0;
    *(uint8_t*)0x600000001a75 = 0x0;
    *(uint8_t*)0x600000001a74 = 0x0;
    *(uint8_t*)0x600000001a73 = 0x0;
    *(uint8_t*)0x600000001a72 = 0x0;
    *(uint8_t*)0x600000001a71 = 0x0;
    *(uint128_t*)0x600000001a70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001a8f = 0x0;
    *(uint8_t*)0x600000001a8e = 0x0;
    *(uint8_t*)0x600000001a8d = 0x0;
    *(uint8_t*)0x600000001a8c = 0x0;
    *(uint8_t*)0x600000001a8b = 0x0;
    *(uint8_t*)0x600000001a8a = 0x0;
    *(uint8_t*)0x600000001a89 = 0x0;
    *(uint8_t*)0x600000001a88 = 0x0;
    *(uint8_t*)0x600000001a87 = 0x0;
    *(uint8_t*)0x600000001a86 = 0x0;
    *(uint8_t*)0x600000001a85 = 0x0;
    *(uint8_t*)0x600000001a84 = 0x0;
    *(uint8_t*)0x600000001a83 = 0x0;
    *(uint8_t*)0x600000001a82 = 0x0;
    *(uint8_t*)0x600000001a81 = 0x0;
    *(uint128_t*)0x600000001a80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001a9f = 0x0;
    *(uint8_t*)0x600000001a9e = 0x0;
    *(uint8_t*)0x600000001a9d = 0x0;
    *(uint8_t*)0x600000001a9c = 0x0;
    *(uint8_t*)0x600000001a9b = 0x0;
    *(uint8_t*)0x600000001a9a = 0x0;
    *(uint8_t*)0x600000001a99 = 0x0;
    *(uint8_t*)0x600000001a98 = 0x0;
    *(uint8_t*)0x600000001a97 = 0x0;
    *(uint8_t*)0x600000001a96 = 0x0;
    *(uint8_t*)0x600000001a95 = 0x0;
    *(uint8_t*)0x600000001a94 = 0x0;
    *(uint8_t*)0x600000001a93 = 0x0;
    *(uint8_t*)0x600000001a92 = 0x0;
    *(uint8_t*)0x600000001a91 = 0x0;
    *(uint128_t*)0x600000001a90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001aaf = 0x0;
    *(uint8_t*)0x600000001aae = 0x0;
    *(uint8_t*)0x600000001aad = 0x0;
    *(uint8_t*)0x600000001aac = 0x0;
    *(uint8_t*)0x600000001aab = 0x0;
    *(uint8_t*)0x600000001aaa = 0x0;
    *(uint8_t*)0x600000001aa9 = 0x0;
    *(uint8_t*)0x600000001aa8 = 0x0;
    *(uint8_t*)0x600000001aa7 = 0x0;
    *(uint8_t*)0x600000001aa6 = 0x0;
    *(uint8_t*)0x600000001aa5 = 0x0;
    *(uint8_t*)0x600000001aa4 = 0x0;
    *(uint8_t*)0x600000001aa3 = 0x0;
    *(uint8_t*)0x600000001aa2 = 0x0;
    *(uint8_t*)0x600000001aa1 = 0x0;
    *(uint128_t*)0x600000001aa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t364;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001abf = 0x0;
    *(uint8_t*)0x600000001abe = 0x0;
    *(uint8_t*)0x600000001abd = 0x0;
    *(uint8_t*)0x600000001abc = 0x0;
    *(uint8_t*)0x600000001abb = 0x0;
    *(uint8_t*)0x600000001aba = 0x0;
    *(uint8_t*)0x600000001ab9 = 0x0;
    *(uint8_t*)0x600000001ab8 = 0x0;
    *(uint8_t*)0x600000001ab7 = 0x0;
    *(uint8_t*)0x600000001ab6 = 0x0;
    *(uint8_t*)0x600000001ab5 = 0x0;
    *(uint8_t*)0x600000001ab4 = 0x0;
    *(uint8_t*)0x600000001ab3 = 0x0;
    *(uint8_t*)0x600000001ab2 = 0x0;
    *(uint8_t*)0x600000001ab1 = 0x0;
    *(uint128_t*)0x600000001ab0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001acf = 0x0;
    *(uint8_t*)0x600000001ace = 0x0;
    *(uint8_t*)0x600000001acd = 0x0;
    *(uint8_t*)0x600000001acc = 0x0;
    *(uint8_t*)0x600000001acb = 0x0;
    *(uint8_t*)0x600000001aca = 0x0;
    *(uint8_t*)0x600000001ac9 = 0x0;
    *(uint8_t*)0x600000001ac8 = 0x0;
    *(uint8_t*)0x600000001ac7 = 0x0;
    *(uint8_t*)0x600000001ac6 = 0x0;
    *(uint8_t*)0x600000001ac5 = 0x0;
    *(uint8_t*)0x600000001ac4 = 0x0;
    *(uint8_t*)0x600000001ac3 = 0x0;
    *(uint8_t*)0x600000001ac2 = 0x0;
    *(uint8_t*)0x600000001ac1 = 0x0;
    *(uint128_t*)0x600000001ac0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001adf = 0x0;
    *(uint8_t*)0x600000001ade = 0x0;
    *(uint8_t*)0x600000001add = 0x0;
    *(uint8_t*)0x600000001adc = 0x0;
    *(uint8_t*)0x600000001adb = 0x0;
    *(uint8_t*)0x600000001ada = 0x0;
    *(uint8_t*)0x600000001ad9 = 0x0;
    *(uint8_t*)0x600000001ad8 = 0x0;
    *(uint8_t*)0x600000001ad7 = 0x0;
    *(uint8_t*)0x600000001ad6 = 0x0;
    *(uint8_t*)0x600000001ad5 = 0x0;
    *(uint8_t*)0x600000001ad4 = 0x0;
    *(uint8_t*)0x600000001ad3 = 0x0;
    *(uint8_t*)0x600000001ad2 = 0x0;
    *(uint8_t*)0x600000001ad1 = 0x0;
    *(uint128_t*)0x600000001ad0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001aef = 0x0;
    *(uint8_t*)0x600000001aee = 0x0;
    *(uint8_t*)0x600000001aed = 0x0;
    *(uint8_t*)0x600000001aec = 0x0;
    *(uint8_t*)0x600000001aeb = 0x0;
    *(uint8_t*)0x600000001aea = 0x0;
    *(uint8_t*)0x600000001ae9 = 0x0;
    *(uint8_t*)0x600000001ae8 = 0x0;
    *(uint8_t*)0x600000001ae7 = 0x0;
    *(uint8_t*)0x600000001ae6 = 0x0;
    *(uint8_t*)0x600000001ae5 = 0x0;
    *(uint8_t*)0x600000001ae4 = 0x0;
    *(uint8_t*)0x600000001ae3 = 0x0;
    *(uint8_t*)0x600000001ae2 = 0x0;
    *(uint8_t*)0x600000001ae1 = 0x0;
    *(uint128_t*)0x600000001ae0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001aff = 0x0;
    *(uint8_t*)0x600000001afe = 0x0;
    *(uint8_t*)0x600000001afd = 0x0;
    *(uint8_t*)0x600000001afc = 0x0;
    *(uint8_t*)0x600000001afb = 0x0;
    *(uint8_t*)0x600000001afa = 0x0;
    *(uint8_t*)0x600000001af9 = 0x0;
    *(uint8_t*)0x600000001af8 = 0x0;
    *(uint8_t*)0x600000001af7 = 0x0;
    *(uint8_t*)0x600000001af6 = 0x0;
    *(uint8_t*)0x600000001af5 = 0x0;
    *(uint8_t*)0x600000001af4 = 0x0;
    *(uint8_t*)0x600000001af3 = 0x0;
    *(uint8_t*)0x600000001af2 = 0x0;
    *(uint8_t*)0x600000001af1 = 0x0;
    *(uint128_t*)0x600000001af0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001b0f = 0x0;
    *(uint8_t*)0x600000001b0e = 0x0;
    *(uint8_t*)0x600000001b0d = 0x0;
    *(uint8_t*)0x600000001b0c = 0x0;
    *(uint8_t*)0x600000001b0b = 0x0;
    *(uint8_t*)0x600000001b0a = 0x0;
    *(uint8_t*)0x600000001b09 = 0x0;
    *(uint8_t*)0x600000001b08 = 0x0;
    *(uint8_t*)0x600000001b07 = 0x0;
    *(uint8_t*)0x600000001b06 = 0x0;
    *(uint8_t*)0x600000001b05 = 0x0;
    *(uint8_t*)0x600000001b04 = 0x0;
    *(uint8_t*)0x600000001b03 = 0x0;
    *(uint8_t*)0x600000001b02 = 0x0;
    *(uint8_t*)0x600000001b01 = 0x0;
    *(uint128_t*)0x600000001b00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001b1f = 0x0;
    *(uint8_t*)0x600000001b1e = 0x0;
    *(uint8_t*)0x600000001b1d = 0x0;
    *(uint8_t*)0x600000001b1c = 0x0;
    *(uint8_t*)0x600000001b1b = 0x0;
    *(uint8_t*)0x600000001b1a = 0x0;
    *(uint8_t*)0x600000001b19 = 0x0;
    *(uint8_t*)0x600000001b18 = 0x0;
    *(uint8_t*)0x600000001b17 = 0x0;
    *(uint8_t*)0x600000001b16 = 0x0;
    *(uint8_t*)0x600000001b15 = 0x0;
    *(uint8_t*)0x600000001b14 = 0x0;
    *(uint8_t*)0x600000001b13 = 0x0;
    *(uint8_t*)0x600000001b12 = 0x0;
    *(uint8_t*)0x600000001b11 = 0x0;
    *(uint128_t*)0x600000001b10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001b2f = 0x0;
    *(uint8_t*)0x600000001b2e = 0x0;
    *(uint8_t*)0x600000001b2d = 0x0;
    *(uint8_t*)0x600000001b2c = 0x0;
    *(uint8_t*)0x600000001b2b = 0x0;
    *(uint8_t*)0x600000001b2a = 0x0;
    *(uint8_t*)0x600000001b29 = 0x0;
    *(uint8_t*)0x600000001b28 = 0x0;
    *(uint8_t*)0x600000001b27 = 0x0;
    *(uint8_t*)0x600000001b26 = 0x0;
    *(uint8_t*)0x600000001b25 = 0x0;
    *(uint8_t*)0x600000001b24 = 0x0;
    *(uint8_t*)0x600000001b23 = 0x0;
    *(uint8_t*)0x600000001b22 = 0x0;
    *(uint8_t*)0x600000001b21 = 0x0;
    *(uint128_t*)0x600000001b20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t367;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001b3f = 0x0;
    *(uint8_t*)0x600000001b3e = 0x0;
    *(uint8_t*)0x600000001b3d = 0x0;
    *(uint8_t*)0x600000001b3c = 0x0;
    *(uint8_t*)0x600000001b3b = 0x0;
    *(uint8_t*)0x600000001b3a = 0x0;
    *(uint8_t*)0x600000001b39 = 0x0;
    *(uint8_t*)0x600000001b38 = 0x0;
    *(uint8_t*)0x600000001b37 = 0x0;
    *(uint8_t*)0x600000001b36 = 0x0;
    *(uint8_t*)0x600000001b35 = 0x0;
    *(uint8_t*)0x600000001b34 = 0x0;
    *(uint8_t*)0x600000001b33 = 0x0;
    *(uint8_t*)0x600000001b32 = 0x0;
    *(uint8_t*)0x600000001b31 = 0x0;
    *(uint128_t*)0x600000001b30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001b4f = 0x0;
    *(uint8_t*)0x600000001b4e = 0x0;
    *(uint8_t*)0x600000001b4d = 0x0;
    *(uint8_t*)0x600000001b4c = 0x0;
    *(uint8_t*)0x600000001b4b = 0x0;
    *(uint8_t*)0x600000001b4a = 0x0;
    *(uint8_t*)0x600000001b49 = 0x0;
    *(uint8_t*)0x600000001b48 = 0x0;
    *(uint8_t*)0x600000001b47 = 0x0;
    *(uint8_t*)0x600000001b46 = 0x0;
    *(uint8_t*)0x600000001b45 = 0x0;
    *(uint8_t*)0x600000001b44 = 0x0;
    *(uint8_t*)0x600000001b43 = 0x0;
    *(uint8_t*)0x600000001b42 = 0x0;
    *(uint8_t*)0x600000001b41 = 0x0;
    *(uint128_t*)0x600000001b40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001b5f = 0x0;
    *(uint8_t*)0x600000001b5e = 0x0;
    *(uint8_t*)0x600000001b5d = 0x0;
    *(uint8_t*)0x600000001b5c = 0x0;
    *(uint8_t*)0x600000001b5b = 0x0;
    *(uint8_t*)0x600000001b5a = 0x0;
    *(uint8_t*)0x600000001b59 = 0x0;
    *(uint8_t*)0x600000001b58 = 0x0;
    *(uint8_t*)0x600000001b57 = 0x0;
    *(uint8_t*)0x600000001b56 = 0x0;
    *(uint8_t*)0x600000001b55 = 0x0;
    *(uint8_t*)0x600000001b54 = 0x0;
    *(uint8_t*)0x600000001b53 = 0x0;
    *(uint8_t*)0x600000001b52 = 0x0;
    *(uint8_t*)0x600000001b51 = 0x0;
    *(uint128_t*)0x600000001b50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001b6f = 0x0;
    *(uint8_t*)0x600000001b6e = 0x0;
    *(uint8_t*)0x600000001b6d = 0x0;
    *(uint8_t*)0x600000001b6c = 0x0;
    *(uint8_t*)0x600000001b6b = 0x0;
    *(uint8_t*)0x600000001b6a = 0x0;
    *(uint8_t*)0x600000001b69 = 0x0;
    *(uint8_t*)0x600000001b68 = 0x0;
    *(uint8_t*)0x600000001b67 = 0x0;
    *(uint8_t*)0x600000001b66 = 0x0;
    *(uint8_t*)0x600000001b65 = 0x0;
    *(uint8_t*)0x600000001b64 = 0x0;
    *(uint8_t*)0x600000001b63 = 0x0;
    *(uint8_t*)0x600000001b62 = 0x0;
    *(uint8_t*)0x600000001b61 = 0x0;
    *(uint128_t*)0x600000001b60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001b7f = 0x0;
    *(uint8_t*)0x600000001b7e = 0x0;
    *(uint8_t*)0x600000001b7d = 0x0;
    *(uint8_t*)0x600000001b7c = 0x0;
    *(uint8_t*)0x600000001b7b = 0x0;
    *(uint8_t*)0x600000001b7a = 0x0;
    *(uint8_t*)0x600000001b79 = 0x0;
    *(uint8_t*)0x600000001b78 = 0x0;
    *(uint8_t*)0x600000001b77 = 0x0;
    *(uint8_t*)0x600000001b76 = 0x0;
    *(uint8_t*)0x600000001b75 = 0x0;
    *(uint8_t*)0x600000001b74 = 0x0;
    *(uint8_t*)0x600000001b73 = 0x0;
    *(uint8_t*)0x600000001b72 = 0x0;
    *(uint8_t*)0x600000001b71 = 0x0;
    *(uint128_t*)0x600000001b70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001b8f = 0x0;
    *(uint8_t*)0x600000001b8e = 0x0;
    *(uint8_t*)0x600000001b8d = 0x0;
    *(uint8_t*)0x600000001b8c = 0x0;
    *(uint8_t*)0x600000001b8b = 0x0;
    *(uint8_t*)0x600000001b8a = 0x0;
    *(uint8_t*)0x600000001b89 = 0x0;
    *(uint8_t*)0x600000001b88 = 0x0;
    *(uint8_t*)0x600000001b87 = 0x0;
    *(uint8_t*)0x600000001b86 = 0x0;
    *(uint8_t*)0x600000001b85 = 0x0;
    *(uint8_t*)0x600000001b84 = 0x0;
    *(uint8_t*)0x600000001b83 = 0x0;
    *(uint8_t*)0x600000001b82 = 0x0;
    *(uint8_t*)0x600000001b81 = 0x0;
    *(uint128_t*)0x600000001b80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001b9f = 0x0;
    *(uint8_t*)0x600000001b9e = 0x0;
    *(uint8_t*)0x600000001b9d = 0x0;
    *(uint8_t*)0x600000001b9c = 0x0;
    *(uint8_t*)0x600000001b9b = 0x0;
    *(uint8_t*)0x600000001b9a = 0x0;
    *(uint8_t*)0x600000001b99 = 0x0;
    *(uint8_t*)0x600000001b98 = 0x0;
    *(uint8_t*)0x600000001b97 = 0x0;
    *(uint8_t*)0x600000001b96 = 0x0;
    *(uint8_t*)0x600000001b95 = 0x0;
    *(uint8_t*)0x600000001b94 = 0x0;
    *(uint8_t*)0x600000001b93 = 0x0;
    *(uint8_t*)0x600000001b92 = 0x0;
    *(uint8_t*)0x600000001b91 = 0x0;
    *(uint128_t*)0x600000001b90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001baf = 0x0;
    *(uint8_t*)0x600000001bae = 0x0;
    *(uint8_t*)0x600000001bad = 0x0;
    *(uint8_t*)0x600000001bac = 0x0;
    *(uint8_t*)0x600000001bab = 0x0;
    *(uint8_t*)0x600000001baa = 0x0;
    *(uint8_t*)0x600000001ba9 = 0x0;
    *(uint8_t*)0x600000001ba8 = 0x0;
    *(uint8_t*)0x600000001ba7 = 0x0;
    *(uint8_t*)0x600000001ba6 = 0x0;
    *(uint8_t*)0x600000001ba5 = 0x0;
    *(uint8_t*)0x600000001ba4 = 0x0;
    *(uint8_t*)0x600000001ba3 = 0x0;
    *(uint8_t*)0x600000001ba2 = 0x0;
    *(uint8_t*)0x600000001ba1 = 0x0;
    *(uint128_t*)0x600000001ba0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t370;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001bbf = 0x0;
    *(uint8_t*)0x600000001bbe = 0x0;
    *(uint8_t*)0x600000001bbd = 0x0;
    *(uint8_t*)0x600000001bbc = 0x0;
    *(uint8_t*)0x600000001bbb = 0x0;
    *(uint8_t*)0x600000001bba = 0x0;
    *(uint8_t*)0x600000001bb9 = 0x0;
    *(uint8_t*)0x600000001bb8 = 0x0;
    *(uint8_t*)0x600000001bb7 = 0x0;
    *(uint8_t*)0x600000001bb6 = 0x0;
    *(uint8_t*)0x600000001bb5 = 0x0;
    *(uint8_t*)0x600000001bb4 = 0x0;
    *(uint8_t*)0x600000001bb3 = 0x0;
    *(uint8_t*)0x600000001bb2 = 0x0;
    *(uint8_t*)0x600000001bb1 = 0x0;
    *(uint128_t*)0x600000001bb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001bcf = 0x0;
    *(uint8_t*)0x600000001bce = 0x0;
    *(uint8_t*)0x600000001bcd = 0x0;
    *(uint8_t*)0x600000001bcc = 0x0;
    *(uint8_t*)0x600000001bcb = 0x0;
    *(uint8_t*)0x600000001bca = 0x0;
    *(uint8_t*)0x600000001bc9 = 0x0;
    *(uint8_t*)0x600000001bc8 = 0x0;
    *(uint8_t*)0x600000001bc7 = 0x0;
    *(uint8_t*)0x600000001bc6 = 0x0;
    *(uint8_t*)0x600000001bc5 = 0x0;
    *(uint8_t*)0x600000001bc4 = 0x0;
    *(uint8_t*)0x600000001bc3 = 0x0;
    *(uint8_t*)0x600000001bc2 = 0x0;
    *(uint8_t*)0x600000001bc1 = 0x0;
    *(uint128_t*)0x600000001bc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001bdf = 0x0;
    *(uint8_t*)0x600000001bde = 0x0;
    *(uint8_t*)0x600000001bdd = 0x0;
    *(uint8_t*)0x600000001bdc = 0x0;
    *(uint8_t*)0x600000001bdb = 0x0;
    *(uint8_t*)0x600000001bda = 0x0;
    *(uint8_t*)0x600000001bd9 = 0x0;
    *(uint8_t*)0x600000001bd8 = 0x0;
    *(uint8_t*)0x600000001bd7 = 0x0;
    *(uint8_t*)0x600000001bd6 = 0x0;
    *(uint8_t*)0x600000001bd5 = 0x0;
    *(uint8_t*)0x600000001bd4 = 0x0;
    *(uint8_t*)0x600000001bd3 = 0x0;
    *(uint8_t*)0x600000001bd2 = 0x0;
    *(uint8_t*)0x600000001bd1 = 0x0;
    *(uint128_t*)0x600000001bd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001bef = 0x0;
    *(uint8_t*)0x600000001bee = 0x0;
    *(uint8_t*)0x600000001bed = 0x0;
    *(uint8_t*)0x600000001bec = 0x0;
    *(uint8_t*)0x600000001beb = 0x0;
    *(uint8_t*)0x600000001bea = 0x0;
    *(uint8_t*)0x600000001be9 = 0x0;
    *(uint8_t*)0x600000001be8 = 0x0;
    *(uint8_t*)0x600000001be7 = 0x0;
    *(uint8_t*)0x600000001be6 = 0x0;
    *(uint8_t*)0x600000001be5 = 0x0;
    *(uint8_t*)0x600000001be4 = 0x0;
    *(uint8_t*)0x600000001be3 = 0x0;
    *(uint8_t*)0x600000001be2 = 0x0;
    *(uint8_t*)0x600000001be1 = 0x0;
    *(uint128_t*)0x600000001be0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001bff = 0x0;
    *(uint8_t*)0x600000001bfe = 0x0;
    *(uint8_t*)0x600000001bfd = 0x0;
    *(uint8_t*)0x600000001bfc = 0x0;
    *(uint8_t*)0x600000001bfb = 0x0;
    *(uint8_t*)0x600000001bfa = 0x0;
    *(uint8_t*)0x600000001bf9 = 0x0;
    *(uint8_t*)0x600000001bf8 = 0x0;
    *(uint8_t*)0x600000001bf7 = 0x0;
    *(uint8_t*)0x600000001bf6 = 0x0;
    *(uint8_t*)0x600000001bf5 = 0x0;
    *(uint8_t*)0x600000001bf4 = 0x0;
    *(uint8_t*)0x600000001bf3 = 0x0;
    *(uint8_t*)0x600000001bf2 = 0x0;
    *(uint8_t*)0x600000001bf1 = 0x0;
    *(uint128_t*)0x600000001bf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001c0f = 0x0;
    *(uint8_t*)0x600000001c0e = 0x0;
    *(uint8_t*)0x600000001c0d = 0x0;
    *(uint8_t*)0x600000001c0c = 0x0;
    *(uint8_t*)0x600000001c0b = 0x0;
    *(uint8_t*)0x600000001c0a = 0x0;
    *(uint8_t*)0x600000001c09 = 0x0;
    *(uint8_t*)0x600000001c08 = 0x0;
    *(uint8_t*)0x600000001c07 = 0x0;
    *(uint8_t*)0x600000001c06 = 0x0;
    *(uint8_t*)0x600000001c05 = 0x0;
    *(uint8_t*)0x600000001c04 = 0x0;
    *(uint8_t*)0x600000001c03 = 0x0;
    *(uint8_t*)0x600000001c02 = 0x0;
    *(uint8_t*)0x600000001c01 = 0x0;
    *(uint128_t*)0x600000001c00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001c1f = 0x0;
    *(uint8_t*)0x600000001c1e = 0x0;
    *(uint8_t*)0x600000001c1d = 0x0;
    *(uint8_t*)0x600000001c1c = 0x0;
    *(uint8_t*)0x600000001c1b = 0x0;
    *(uint8_t*)0x600000001c1a = 0x0;
    *(uint8_t*)0x600000001c19 = 0x0;
    *(uint8_t*)0x600000001c18 = 0x0;
    *(uint8_t*)0x600000001c17 = 0x0;
    *(uint8_t*)0x600000001c16 = 0x0;
    *(uint8_t*)0x600000001c15 = 0x0;
    *(uint8_t*)0x600000001c14 = 0x0;
    *(uint8_t*)0x600000001c13 = 0x0;
    *(uint8_t*)0x600000001c12 = 0x0;
    *(uint8_t*)0x600000001c11 = 0x0;
    *(uint128_t*)0x600000001c10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001c2f = 0x0;
    *(uint8_t*)0x600000001c2e = 0x0;
    *(uint8_t*)0x600000001c2d = 0x0;
    *(uint8_t*)0x600000001c2c = 0x0;
    *(uint8_t*)0x600000001c2b = 0x0;
    *(uint8_t*)0x600000001c2a = 0x0;
    *(uint8_t*)0x600000001c29 = 0x0;
    *(uint8_t*)0x600000001c28 = 0x0;
    *(uint8_t*)0x600000001c27 = 0x0;
    *(uint8_t*)0x600000001c26 = 0x0;
    *(uint8_t*)0x600000001c25 = 0x0;
    *(uint8_t*)0x600000001c24 = 0x0;
    *(uint8_t*)0x600000001c23 = 0x0;
    *(uint8_t*)0x600000001c22 = 0x0;
    *(uint8_t*)0x600000001c21 = 0x0;
    *(uint128_t*)0x600000001c20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t373;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001c3f = 0x0;
    *(uint8_t*)0x600000001c3e = 0x0;
    *(uint8_t*)0x600000001c3d = 0x0;
    *(uint8_t*)0x600000001c3c = 0x0;
    *(uint8_t*)0x600000001c3b = 0x0;
    *(uint8_t*)0x600000001c3a = 0x0;
    *(uint8_t*)0x600000001c39 = 0x0;
    *(uint8_t*)0x600000001c38 = 0x0;
    *(uint8_t*)0x600000001c37 = 0x0;
    *(uint8_t*)0x600000001c36 = 0x0;
    *(uint8_t*)0x600000001c35 = 0x0;
    *(uint8_t*)0x600000001c34 = 0x0;
    *(uint8_t*)0x600000001c33 = 0x0;
    *(uint8_t*)0x600000001c32 = 0x0;
    *(uint8_t*)0x600000001c31 = 0x0;
    *(uint128_t*)0x600000001c30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001c4f = 0x0;
    *(uint8_t*)0x600000001c4e = 0x0;
    *(uint8_t*)0x600000001c4d = 0x0;
    *(uint8_t*)0x600000001c4c = 0x0;
    *(uint8_t*)0x600000001c4b = 0x0;
    *(uint8_t*)0x600000001c4a = 0x0;
    *(uint8_t*)0x600000001c49 = 0x0;
    *(uint8_t*)0x600000001c48 = 0x0;
    *(uint8_t*)0x600000001c47 = 0x0;
    *(uint8_t*)0x600000001c46 = 0x0;
    *(uint8_t*)0x600000001c45 = 0x0;
    *(uint8_t*)0x600000001c44 = 0x0;
    *(uint8_t*)0x600000001c43 = 0x0;
    *(uint8_t*)0x600000001c42 = 0x0;
    *(uint8_t*)0x600000001c41 = 0x0;
    *(uint128_t*)0x600000001c40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001c5f = 0x0;
    *(uint8_t*)0x600000001c5e = 0x0;
    *(uint8_t*)0x600000001c5d = 0x0;
    *(uint8_t*)0x600000001c5c = 0x0;
    *(uint8_t*)0x600000001c5b = 0x0;
    *(uint8_t*)0x600000001c5a = 0x0;
    *(uint8_t*)0x600000001c59 = 0x0;
    *(uint8_t*)0x600000001c58 = 0x0;
    *(uint8_t*)0x600000001c57 = 0x0;
    *(uint8_t*)0x600000001c56 = 0x0;
    *(uint8_t*)0x600000001c55 = 0x0;
    *(uint8_t*)0x600000001c54 = 0x0;
    *(uint8_t*)0x600000001c53 = 0x0;
    *(uint8_t*)0x600000001c52 = 0x0;
    *(uint8_t*)0x600000001c51 = 0x0;
    *(uint128_t*)0x600000001c50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001c6f = 0x0;
    *(uint8_t*)0x600000001c6e = 0x0;
    *(uint8_t*)0x600000001c6d = 0x0;
    *(uint8_t*)0x600000001c6c = 0x0;
    *(uint8_t*)0x600000001c6b = 0x0;
    *(uint8_t*)0x600000001c6a = 0x0;
    *(uint8_t*)0x600000001c69 = 0x0;
    *(uint8_t*)0x600000001c68 = 0x0;
    *(uint8_t*)0x600000001c67 = 0x0;
    *(uint8_t*)0x600000001c66 = 0x0;
    *(uint8_t*)0x600000001c65 = 0x0;
    *(uint8_t*)0x600000001c64 = 0x0;
    *(uint8_t*)0x600000001c63 = 0x0;
    *(uint8_t*)0x600000001c62 = 0x0;
    *(uint8_t*)0x600000001c61 = 0x0;
    *(uint128_t*)0x600000001c60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001c7f = 0x0;
    *(uint8_t*)0x600000001c7e = 0x0;
    *(uint8_t*)0x600000001c7d = 0x0;
    *(uint8_t*)0x600000001c7c = 0x0;
    *(uint8_t*)0x600000001c7b = 0x0;
    *(uint8_t*)0x600000001c7a = 0x0;
    *(uint8_t*)0x600000001c79 = 0x0;
    *(uint8_t*)0x600000001c78 = 0x0;
    *(uint8_t*)0x600000001c77 = 0x0;
    *(uint8_t*)0x600000001c76 = 0x0;
    *(uint8_t*)0x600000001c75 = 0x0;
    *(uint8_t*)0x600000001c74 = 0x0;
    *(uint8_t*)0x600000001c73 = 0x0;
    *(uint8_t*)0x600000001c72 = 0x0;
    *(uint8_t*)0x600000001c71 = 0x0;
    *(uint128_t*)0x600000001c70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001c8f = 0x0;
    *(uint8_t*)0x600000001c8e = 0x0;
    *(uint8_t*)0x600000001c8d = 0x0;
    *(uint8_t*)0x600000001c8c = 0x0;
    *(uint8_t*)0x600000001c8b = 0x0;
    *(uint8_t*)0x600000001c8a = 0x0;
    *(uint8_t*)0x600000001c89 = 0x0;
    *(uint8_t*)0x600000001c88 = 0x0;
    *(uint8_t*)0x600000001c87 = 0x0;
    *(uint8_t*)0x600000001c86 = 0x0;
    *(uint8_t*)0x600000001c85 = 0x0;
    *(uint8_t*)0x600000001c84 = 0x0;
    *(uint8_t*)0x600000001c83 = 0x0;
    *(uint8_t*)0x600000001c82 = 0x0;
    *(uint8_t*)0x600000001c81 = 0x0;
    *(uint128_t*)0x600000001c80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001c9f = 0x0;
    *(uint8_t*)0x600000001c9e = 0x0;
    *(uint8_t*)0x600000001c9d = 0x0;
    *(uint8_t*)0x600000001c9c = 0x0;
    *(uint8_t*)0x600000001c9b = 0x0;
    *(uint8_t*)0x600000001c9a = 0x0;
    *(uint8_t*)0x600000001c99 = 0x0;
    *(uint8_t*)0x600000001c98 = 0x0;
    *(uint8_t*)0x600000001c97 = 0x0;
    *(uint8_t*)0x600000001c96 = 0x0;
    *(uint8_t*)0x600000001c95 = 0x0;
    *(uint8_t*)0x600000001c94 = 0x0;
    *(uint8_t*)0x600000001c93 = 0x0;
    *(uint8_t*)0x600000001c92 = 0x0;
    *(uint8_t*)0x600000001c91 = 0x0;
    *(uint128_t*)0x600000001c90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001caf = 0x0;
    *(uint8_t*)0x600000001cae = 0x0;
    *(uint8_t*)0x600000001cad = 0x0;
    *(uint8_t*)0x600000001cac = 0x0;
    *(uint8_t*)0x600000001cab = 0x0;
    *(uint8_t*)0x600000001caa = 0x0;
    *(uint8_t*)0x600000001ca9 = 0x0;
    *(uint8_t*)0x600000001ca8 = 0x0;
    *(uint8_t*)0x600000001ca7 = 0x0;
    *(uint8_t*)0x600000001ca6 = 0x0;
    *(uint8_t*)0x600000001ca5 = 0x0;
    *(uint8_t*)0x600000001ca4 = 0x0;
    *(uint8_t*)0x600000001ca3 = 0x0;
    *(uint8_t*)0x600000001ca2 = 0x0;
    *(uint8_t*)0x600000001ca1 = 0x0;
    *(uint128_t*)0x600000001ca0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t376;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001cbf = 0x0;
    *(uint8_t*)0x600000001cbe = 0x0;
    *(uint8_t*)0x600000001cbd = 0x0;
    *(uint8_t*)0x600000001cbc = 0x0;
    *(uint8_t*)0x600000001cbb = 0x0;
    *(uint8_t*)0x600000001cba = 0x0;
    *(uint8_t*)0x600000001cb9 = 0x0;
    *(uint8_t*)0x600000001cb8 = 0x0;
    *(uint8_t*)0x600000001cb7 = 0x0;
    *(uint8_t*)0x600000001cb6 = 0x0;
    *(uint8_t*)0x600000001cb5 = 0x0;
    *(uint8_t*)0x600000001cb4 = 0x0;
    *(uint8_t*)0x600000001cb3 = 0x0;
    *(uint8_t*)0x600000001cb2 = 0x0;
    *(uint8_t*)0x600000001cb1 = 0x0;
    *(uint128_t*)0x600000001cb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001ccf = 0x0;
    *(uint8_t*)0x600000001cce = 0x0;
    *(uint8_t*)0x600000001ccd = 0x0;
    *(uint8_t*)0x600000001ccc = 0x0;
    *(uint8_t*)0x600000001ccb = 0x0;
    *(uint8_t*)0x600000001cca = 0x0;
    *(uint8_t*)0x600000001cc9 = 0x0;
    *(uint8_t*)0x600000001cc8 = 0x0;
    *(uint8_t*)0x600000001cc7 = 0x0;
    *(uint8_t*)0x600000001cc6 = 0x0;
    *(uint8_t*)0x600000001cc5 = 0x0;
    *(uint8_t*)0x600000001cc4 = 0x0;
    *(uint8_t*)0x600000001cc3 = 0x0;
    *(uint8_t*)0x600000001cc2 = 0x0;
    *(uint8_t*)0x600000001cc1 = 0x0;
    *(uint128_t*)0x600000001cc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001cdf = 0x0;
    *(uint8_t*)0x600000001cde = 0x0;
    *(uint8_t*)0x600000001cdd = 0x0;
    *(uint8_t*)0x600000001cdc = 0x0;
    *(uint8_t*)0x600000001cdb = 0x0;
    *(uint8_t*)0x600000001cda = 0x0;
    *(uint8_t*)0x600000001cd9 = 0x0;
    *(uint8_t*)0x600000001cd8 = 0x0;
    *(uint8_t*)0x600000001cd7 = 0x0;
    *(uint8_t*)0x600000001cd6 = 0x0;
    *(uint8_t*)0x600000001cd5 = 0x0;
    *(uint8_t*)0x600000001cd4 = 0x0;
    *(uint8_t*)0x600000001cd3 = 0x0;
    *(uint8_t*)0x600000001cd2 = 0x0;
    *(uint8_t*)0x600000001cd1 = 0x0;
    *(uint128_t*)0x600000001cd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001cef = 0x0;
    *(uint8_t*)0x600000001cee = 0x0;
    *(uint8_t*)0x600000001ced = 0x0;
    *(uint8_t*)0x600000001cec = 0x0;
    *(uint8_t*)0x600000001ceb = 0x0;
    *(uint8_t*)0x600000001cea = 0x0;
    *(uint8_t*)0x600000001ce9 = 0x0;
    *(uint8_t*)0x600000001ce8 = 0x0;
    *(uint8_t*)0x600000001ce7 = 0x0;
    *(uint8_t*)0x600000001ce6 = 0x0;
    *(uint8_t*)0x600000001ce5 = 0x0;
    *(uint8_t*)0x600000001ce4 = 0x0;
    *(uint8_t*)0x600000001ce3 = 0x0;
    *(uint8_t*)0x600000001ce2 = 0x0;
    *(uint8_t*)0x600000001ce1 = 0x0;
    *(uint128_t*)0x600000001ce0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001cff = 0x0;
    *(uint8_t*)0x600000001cfe = 0x0;
    *(uint8_t*)0x600000001cfd = 0x0;
    *(uint8_t*)0x600000001cfc = 0x0;
    *(uint8_t*)0x600000001cfb = 0x0;
    *(uint8_t*)0x600000001cfa = 0x0;
    *(uint8_t*)0x600000001cf9 = 0x0;
    *(uint8_t*)0x600000001cf8 = 0x0;
    *(uint8_t*)0x600000001cf7 = 0x0;
    *(uint8_t*)0x600000001cf6 = 0x0;
    *(uint8_t*)0x600000001cf5 = 0x0;
    *(uint8_t*)0x600000001cf4 = 0x0;
    *(uint8_t*)0x600000001cf3 = 0x0;
    *(uint8_t*)0x600000001cf2 = 0x0;
    *(uint8_t*)0x600000001cf1 = 0x0;
    *(uint128_t*)0x600000001cf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001d0f = 0x0;
    *(uint8_t*)0x600000001d0e = 0x0;
    *(uint8_t*)0x600000001d0d = 0x0;
    *(uint8_t*)0x600000001d0c = 0x0;
    *(uint8_t*)0x600000001d0b = 0x0;
    *(uint8_t*)0x600000001d0a = 0x0;
    *(uint8_t*)0x600000001d09 = 0x0;
    *(uint8_t*)0x600000001d08 = 0x0;
    *(uint8_t*)0x600000001d07 = 0x0;
    *(uint8_t*)0x600000001d06 = 0x0;
    *(uint8_t*)0x600000001d05 = 0x0;
    *(uint8_t*)0x600000001d04 = 0x0;
    *(uint8_t*)0x600000001d03 = 0x0;
    *(uint8_t*)0x600000001d02 = 0x0;
    *(uint8_t*)0x600000001d01 = 0x0;
    *(uint128_t*)0x600000001d00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001d1f = 0x0;
    *(uint8_t*)0x600000001d1e = 0x0;
    *(uint8_t*)0x600000001d1d = 0x0;
    *(uint8_t*)0x600000001d1c = 0x0;
    *(uint8_t*)0x600000001d1b = 0x0;
    *(uint8_t*)0x600000001d1a = 0x0;
    *(uint8_t*)0x600000001d19 = 0x0;
    *(uint8_t*)0x600000001d18 = 0x0;
    *(uint8_t*)0x600000001d17 = 0x0;
    *(uint8_t*)0x600000001d16 = 0x0;
    *(uint8_t*)0x600000001d15 = 0x0;
    *(uint8_t*)0x600000001d14 = 0x0;
    *(uint8_t*)0x600000001d13 = 0x0;
    *(uint8_t*)0x600000001d12 = 0x0;
    *(uint8_t*)0x600000001d11 = 0x0;
    *(uint128_t*)0x600000001d10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001d2f = 0x0;
    *(uint8_t*)0x600000001d2e = 0x0;
    *(uint8_t*)0x600000001d2d = 0x0;
    *(uint8_t*)0x600000001d2c = 0x0;
    *(uint8_t*)0x600000001d2b = 0x0;
    *(uint8_t*)0x600000001d2a = 0x0;
    *(uint8_t*)0x600000001d29 = 0x0;
    *(uint8_t*)0x600000001d28 = 0x0;
    *(uint8_t*)0x600000001d27 = 0x0;
    *(uint8_t*)0x600000001d26 = 0x0;
    *(uint8_t*)0x600000001d25 = 0x0;
    *(uint8_t*)0x600000001d24 = 0x0;
    *(uint8_t*)0x600000001d23 = 0x0;
    *(uint8_t*)0x600000001d22 = 0x0;
    *(uint8_t*)0x600000001d21 = 0x0;
    *(uint128_t*)0x600000001d20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t379;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001d3f = 0x0;
    *(uint8_t*)0x600000001d3e = 0x0;
    *(uint8_t*)0x600000001d3d = 0x0;
    *(uint8_t*)0x600000001d3c = 0x0;
    *(uint8_t*)0x600000001d3b = 0x0;
    *(uint8_t*)0x600000001d3a = 0x0;
    *(uint8_t*)0x600000001d39 = 0x0;
    *(uint8_t*)0x600000001d38 = 0x0;
    *(uint8_t*)0x600000001d37 = 0x0;
    *(uint8_t*)0x600000001d36 = 0x0;
    *(uint8_t*)0x600000001d35 = 0x0;
    *(uint8_t*)0x600000001d34 = 0x0;
    *(uint8_t*)0x600000001d33 = 0x0;
    *(uint8_t*)0x600000001d32 = 0x0;
    *(uint8_t*)0x600000001d31 = 0x0;
    *(uint128_t*)0x600000001d30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001d4f = 0x0;
    *(uint8_t*)0x600000001d4e = 0x0;
    *(uint8_t*)0x600000001d4d = 0x0;
    *(uint8_t*)0x600000001d4c = 0x0;
    *(uint8_t*)0x600000001d4b = 0x0;
    *(uint8_t*)0x600000001d4a = 0x0;
    *(uint8_t*)0x600000001d49 = 0x0;
    *(uint8_t*)0x600000001d48 = 0x0;
    *(uint8_t*)0x600000001d47 = 0x0;
    *(uint8_t*)0x600000001d46 = 0x0;
    *(uint8_t*)0x600000001d45 = 0x0;
    *(uint8_t*)0x600000001d44 = 0x0;
    *(uint8_t*)0x600000001d43 = 0x0;
    *(uint8_t*)0x600000001d42 = 0x0;
    *(uint8_t*)0x600000001d41 = 0x0;
    *(uint128_t*)0x600000001d40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001d5f = 0x0;
    *(uint8_t*)0x600000001d5e = 0x0;
    *(uint8_t*)0x600000001d5d = 0x0;
    *(uint8_t*)0x600000001d5c = 0x0;
    *(uint8_t*)0x600000001d5b = 0x0;
    *(uint8_t*)0x600000001d5a = 0x0;
    *(uint8_t*)0x600000001d59 = 0x0;
    *(uint8_t*)0x600000001d58 = 0x0;
    *(uint8_t*)0x600000001d57 = 0x0;
    *(uint8_t*)0x600000001d56 = 0x0;
    *(uint8_t*)0x600000001d55 = 0x0;
    *(uint8_t*)0x600000001d54 = 0x0;
    *(uint8_t*)0x600000001d53 = 0x0;
    *(uint8_t*)0x600000001d52 = 0x0;
    *(uint8_t*)0x600000001d51 = 0x0;
    *(uint128_t*)0x600000001d50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001d6f = 0x0;
    *(uint8_t*)0x600000001d6e = 0x0;
    *(uint8_t*)0x600000001d6d = 0x0;
    *(uint8_t*)0x600000001d6c = 0x0;
    *(uint8_t*)0x600000001d6b = 0x0;
    *(uint8_t*)0x600000001d6a = 0x0;
    *(uint8_t*)0x600000001d69 = 0x0;
    *(uint8_t*)0x600000001d68 = 0x0;
    *(uint8_t*)0x600000001d67 = 0x0;
    *(uint8_t*)0x600000001d66 = 0x0;
    *(uint8_t*)0x600000001d65 = 0x0;
    *(uint8_t*)0x600000001d64 = 0x0;
    *(uint8_t*)0x600000001d63 = 0x0;
    *(uint8_t*)0x600000001d62 = 0x0;
    *(uint8_t*)0x600000001d61 = 0x0;
    *(uint128_t*)0x600000001d60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001d7f = 0x0;
    *(uint8_t*)0x600000001d7e = 0x0;
    *(uint8_t*)0x600000001d7d = 0x0;
    *(uint8_t*)0x600000001d7c = 0x0;
    *(uint8_t*)0x600000001d7b = 0x0;
    *(uint8_t*)0x600000001d7a = 0x0;
    *(uint8_t*)0x600000001d79 = 0x0;
    *(uint8_t*)0x600000001d78 = 0x0;
    *(uint8_t*)0x600000001d77 = 0x0;
    *(uint8_t*)0x600000001d76 = 0x0;
    *(uint8_t*)0x600000001d75 = 0x0;
    *(uint8_t*)0x600000001d74 = 0x0;
    *(uint8_t*)0x600000001d73 = 0x0;
    *(uint8_t*)0x600000001d72 = 0x0;
    *(uint8_t*)0x600000001d71 = 0x0;
    *(uint128_t*)0x600000001d70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001d8f = 0x0;
    *(uint8_t*)0x600000001d8e = 0x0;
    *(uint8_t*)0x600000001d8d = 0x0;
    *(uint8_t*)0x600000001d8c = 0x0;
    *(uint8_t*)0x600000001d8b = 0x0;
    *(uint8_t*)0x600000001d8a = 0x0;
    *(uint8_t*)0x600000001d89 = 0x0;
    *(uint8_t*)0x600000001d88 = 0x0;
    *(uint8_t*)0x600000001d87 = 0x0;
    *(uint8_t*)0x600000001d86 = 0x0;
    *(uint8_t*)0x600000001d85 = 0x0;
    *(uint8_t*)0x600000001d84 = 0x0;
    *(uint8_t*)0x600000001d83 = 0x0;
    *(uint8_t*)0x600000001d82 = 0x0;
    *(uint8_t*)0x600000001d81 = 0x0;
    *(uint128_t*)0x600000001d80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001d9f = 0x0;
    *(uint8_t*)0x600000001d9e = 0x0;
    *(uint8_t*)0x600000001d9d = 0x0;
    *(uint8_t*)0x600000001d9c = 0x0;
    *(uint8_t*)0x600000001d9b = 0x0;
    *(uint8_t*)0x600000001d9a = 0x0;
    *(uint8_t*)0x600000001d99 = 0x0;
    *(uint8_t*)0x600000001d98 = 0x0;
    *(uint8_t*)0x600000001d97 = 0x0;
    *(uint8_t*)0x600000001d96 = 0x0;
    *(uint8_t*)0x600000001d95 = 0x0;
    *(uint8_t*)0x600000001d94 = 0x0;
    *(uint8_t*)0x600000001d93 = 0x0;
    *(uint8_t*)0x600000001d92 = 0x0;
    *(uint8_t*)0x600000001d91 = 0x0;
    *(uint128_t*)0x600000001d90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001daf = 0x0;
    *(uint8_t*)0x600000001dae = 0x0;
    *(uint8_t*)0x600000001dad = 0x0;
    *(uint8_t*)0x600000001dac = 0x0;
    *(uint8_t*)0x600000001dab = 0x0;
    *(uint8_t*)0x600000001daa = 0x0;
    *(uint8_t*)0x600000001da9 = 0x0;
    *(uint8_t*)0x600000001da8 = 0x0;
    *(uint8_t*)0x600000001da7 = 0x0;
    *(uint8_t*)0x600000001da6 = 0x0;
    *(uint8_t*)0x600000001da5 = 0x0;
    *(uint8_t*)0x600000001da4 = 0x0;
    *(uint8_t*)0x600000001da3 = 0x0;
    *(uint8_t*)0x600000001da2 = 0x0;
    *(uint8_t*)0x600000001da1 = 0x0;
    *(uint128_t*)0x600000001da0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t382;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001dbf = 0x0;
    *(uint8_t*)0x600000001dbe = 0x0;
    *(uint8_t*)0x600000001dbd = 0x0;
    *(uint8_t*)0x600000001dbc = 0x0;
    *(uint8_t*)0x600000001dbb = 0x0;
    *(uint8_t*)0x600000001dba = 0x0;
    *(uint8_t*)0x600000001db9 = 0x0;
    *(uint8_t*)0x600000001db8 = 0x0;
    *(uint8_t*)0x600000001db7 = 0x0;
    *(uint8_t*)0x600000001db6 = 0x0;
    *(uint8_t*)0x600000001db5 = 0x0;
    *(uint8_t*)0x600000001db4 = 0x0;
    *(uint8_t*)0x600000001db3 = 0x0;
    *(uint8_t*)0x600000001db2 = 0x0;
    *(uint8_t*)0x600000001db1 = 0x0;
    *(uint128_t*)0x600000001db0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001dcf = 0x0;
    *(uint8_t*)0x600000001dce = 0x0;
    *(uint8_t*)0x600000001dcd = 0x0;
    *(uint8_t*)0x600000001dcc = 0x0;
    *(uint8_t*)0x600000001dcb = 0x0;
    *(uint8_t*)0x600000001dca = 0x0;
    *(uint8_t*)0x600000001dc9 = 0x0;
    *(uint8_t*)0x600000001dc8 = 0x0;
    *(uint8_t*)0x600000001dc7 = 0x0;
    *(uint8_t*)0x600000001dc6 = 0x0;
    *(uint8_t*)0x600000001dc5 = 0x0;
    *(uint8_t*)0x600000001dc4 = 0x0;
    *(uint8_t*)0x600000001dc3 = 0x0;
    *(uint8_t*)0x600000001dc2 = 0x0;
    *(uint8_t*)0x600000001dc1 = 0x0;
    *(uint128_t*)0x600000001dc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001ddf = 0x0;
    *(uint8_t*)0x600000001dde = 0x0;
    *(uint8_t*)0x600000001ddd = 0x0;
    *(uint8_t*)0x600000001ddc = 0x0;
    *(uint8_t*)0x600000001ddb = 0x0;
    *(uint8_t*)0x600000001dda = 0x0;
    *(uint8_t*)0x600000001dd9 = 0x0;
    *(uint8_t*)0x600000001dd8 = 0x0;
    *(uint8_t*)0x600000001dd7 = 0x0;
    *(uint8_t*)0x600000001dd6 = 0x0;
    *(uint8_t*)0x600000001dd5 = 0x0;
    *(uint8_t*)0x600000001dd4 = 0x0;
    *(uint8_t*)0x600000001dd3 = 0x0;
    *(uint8_t*)0x600000001dd2 = 0x0;
    *(uint8_t*)0x600000001dd1 = 0x0;
    *(uint128_t*)0x600000001dd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001def = 0x0;
    *(uint8_t*)0x600000001dee = 0x0;
    *(uint8_t*)0x600000001ded = 0x0;
    *(uint8_t*)0x600000001dec = 0x0;
    *(uint8_t*)0x600000001deb = 0x0;
    *(uint8_t*)0x600000001dea = 0x0;
    *(uint8_t*)0x600000001de9 = 0x0;
    *(uint8_t*)0x600000001de8 = 0x0;
    *(uint8_t*)0x600000001de7 = 0x0;
    *(uint8_t*)0x600000001de6 = 0x0;
    *(uint8_t*)0x600000001de5 = 0x0;
    *(uint8_t*)0x600000001de4 = 0x0;
    *(uint8_t*)0x600000001de3 = 0x0;
    *(uint8_t*)0x600000001de2 = 0x0;
    *(uint8_t*)0x600000001de1 = 0x0;
    *(uint128_t*)0x600000001de0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001dff = 0x0;
    *(uint8_t*)0x600000001dfe = 0x0;
    *(uint8_t*)0x600000001dfd = 0x0;
    *(uint8_t*)0x600000001dfc = 0x0;
    *(uint8_t*)0x600000001dfb = 0x0;
    *(uint8_t*)0x600000001dfa = 0x0;
    *(uint8_t*)0x600000001df9 = 0x0;
    *(uint8_t*)0x600000001df8 = 0x0;
    *(uint8_t*)0x600000001df7 = 0x0;
    *(uint8_t*)0x600000001df6 = 0x0;
    *(uint8_t*)0x600000001df5 = 0x0;
    *(uint8_t*)0x600000001df4 = 0x0;
    *(uint8_t*)0x600000001df3 = 0x0;
    *(uint8_t*)0x600000001df2 = 0x0;
    *(uint8_t*)0x600000001df1 = 0x0;
    *(uint128_t*)0x600000001df0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001e0f = 0x0;
    *(uint8_t*)0x600000001e0e = 0x0;
    *(uint8_t*)0x600000001e0d = 0x0;
    *(uint8_t*)0x600000001e0c = 0x0;
    *(uint8_t*)0x600000001e0b = 0x0;
    *(uint8_t*)0x600000001e0a = 0x0;
    *(uint8_t*)0x600000001e09 = 0x0;
    *(uint8_t*)0x600000001e08 = 0x0;
    *(uint8_t*)0x600000001e07 = 0x0;
    *(uint8_t*)0x600000001e06 = 0x0;
    *(uint8_t*)0x600000001e05 = 0x0;
    *(uint8_t*)0x600000001e04 = 0x0;
    *(uint8_t*)0x600000001e03 = 0x0;
    *(uint8_t*)0x600000001e02 = 0x0;
    *(uint8_t*)0x600000001e01 = 0x0;
    *(uint128_t*)0x600000001e00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001e1f = 0x0;
    *(uint8_t*)0x600000001e1e = 0x0;
    *(uint8_t*)0x600000001e1d = 0x0;
    *(uint8_t*)0x600000001e1c = 0x0;
    *(uint8_t*)0x600000001e1b = 0x0;
    *(uint8_t*)0x600000001e1a = 0x0;
    *(uint8_t*)0x600000001e19 = 0x0;
    *(uint8_t*)0x600000001e18 = 0x0;
    *(uint8_t*)0x600000001e17 = 0x0;
    *(uint8_t*)0x600000001e16 = 0x0;
    *(uint8_t*)0x600000001e15 = 0x0;
    *(uint8_t*)0x600000001e14 = 0x0;
    *(uint8_t*)0x600000001e13 = 0x0;
    *(uint8_t*)0x600000001e12 = 0x0;
    *(uint8_t*)0x600000001e11 = 0x0;
    *(uint128_t*)0x600000001e10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001e2f = 0x0;
    *(uint8_t*)0x600000001e2e = 0x0;
    *(uint8_t*)0x600000001e2d = 0x0;
    *(uint8_t*)0x600000001e2c = 0x0;
    *(uint8_t*)0x600000001e2b = 0x0;
    *(uint8_t*)0x600000001e2a = 0x0;
    *(uint8_t*)0x600000001e29 = 0x0;
    *(uint8_t*)0x600000001e28 = 0x0;
    *(uint8_t*)0x600000001e27 = 0x0;
    *(uint8_t*)0x600000001e26 = 0x0;
    *(uint8_t*)0x600000001e25 = 0x0;
    *(uint8_t*)0x600000001e24 = 0x0;
    *(uint8_t*)0x600000001e23 = 0x0;
    *(uint8_t*)0x600000001e22 = 0x0;
    *(uint8_t*)0x600000001e21 = 0x0;
    *(uint128_t*)0x600000001e20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t385;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001e3f = 0x0;
    *(uint8_t*)0x600000001e3e = 0x0;
    *(uint8_t*)0x600000001e3d = 0x0;
    *(uint8_t*)0x600000001e3c = 0x0;
    *(uint8_t*)0x600000001e3b = 0x0;
    *(uint8_t*)0x600000001e3a = 0x0;
    *(uint8_t*)0x600000001e39 = 0x0;
    *(uint8_t*)0x600000001e38 = 0x0;
    *(uint8_t*)0x600000001e37 = 0x0;
    *(uint8_t*)0x600000001e36 = 0x0;
    *(uint8_t*)0x600000001e35 = 0x0;
    *(uint8_t*)0x600000001e34 = 0x0;
    *(uint8_t*)0x600000001e33 = 0x0;
    *(uint8_t*)0x600000001e32 = 0x0;
    *(uint8_t*)0x600000001e31 = 0x0;
    *(uint128_t*)0x600000001e30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001e4f = 0x0;
    *(uint8_t*)0x600000001e4e = 0x0;
    *(uint8_t*)0x600000001e4d = 0x0;
    *(uint8_t*)0x600000001e4c = 0x0;
    *(uint8_t*)0x600000001e4b = 0x0;
    *(uint8_t*)0x600000001e4a = 0x0;
    *(uint8_t*)0x600000001e49 = 0x0;
    *(uint8_t*)0x600000001e48 = 0x0;
    *(uint8_t*)0x600000001e47 = 0x0;
    *(uint8_t*)0x600000001e46 = 0x0;
    *(uint8_t*)0x600000001e45 = 0x0;
    *(uint8_t*)0x600000001e44 = 0x0;
    *(uint8_t*)0x600000001e43 = 0x0;
    *(uint8_t*)0x600000001e42 = 0x0;
    *(uint8_t*)0x600000001e41 = 0x0;
    *(uint128_t*)0x600000001e40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001e5f = 0x0;
    *(uint8_t*)0x600000001e5e = 0x0;
    *(uint8_t*)0x600000001e5d = 0x0;
    *(uint8_t*)0x600000001e5c = 0x0;
    *(uint8_t*)0x600000001e5b = 0x0;
    *(uint8_t*)0x600000001e5a = 0x0;
    *(uint8_t*)0x600000001e59 = 0x0;
    *(uint8_t*)0x600000001e58 = 0x0;
    *(uint8_t*)0x600000001e57 = 0x0;
    *(uint8_t*)0x600000001e56 = 0x0;
    *(uint8_t*)0x600000001e55 = 0x0;
    *(uint8_t*)0x600000001e54 = 0x0;
    *(uint8_t*)0x600000001e53 = 0x0;
    *(uint8_t*)0x600000001e52 = 0x0;
    *(uint8_t*)0x600000001e51 = 0x0;
    *(uint128_t*)0x600000001e50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001e6f = 0x0;
    *(uint8_t*)0x600000001e6e = 0x0;
    *(uint8_t*)0x600000001e6d = 0x0;
    *(uint8_t*)0x600000001e6c = 0x0;
    *(uint8_t*)0x600000001e6b = 0x0;
    *(uint8_t*)0x600000001e6a = 0x0;
    *(uint8_t*)0x600000001e69 = 0x0;
    *(uint8_t*)0x600000001e68 = 0x0;
    *(uint8_t*)0x600000001e67 = 0x0;
    *(uint8_t*)0x600000001e66 = 0x0;
    *(uint8_t*)0x600000001e65 = 0x0;
    *(uint8_t*)0x600000001e64 = 0x0;
    *(uint8_t*)0x600000001e63 = 0x0;
    *(uint8_t*)0x600000001e62 = 0x0;
    *(uint8_t*)0x600000001e61 = 0x0;
    *(uint128_t*)0x600000001e60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001e7f = 0x0;
    *(uint8_t*)0x600000001e7e = 0x0;
    *(uint8_t*)0x600000001e7d = 0x0;
    *(uint8_t*)0x600000001e7c = 0x0;
    *(uint8_t*)0x600000001e7b = 0x0;
    *(uint8_t*)0x600000001e7a = 0x0;
    *(uint8_t*)0x600000001e79 = 0x0;
    *(uint8_t*)0x600000001e78 = 0x0;
    *(uint8_t*)0x600000001e77 = 0x0;
    *(uint8_t*)0x600000001e76 = 0x0;
    *(uint8_t*)0x600000001e75 = 0x0;
    *(uint8_t*)0x600000001e74 = 0x0;
    *(uint8_t*)0x600000001e73 = 0x0;
    *(uint8_t*)0x600000001e72 = 0x0;
    *(uint8_t*)0x600000001e71 = 0x0;
    *(uint128_t*)0x600000001e70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001e8f = 0x0;
    *(uint8_t*)0x600000001e8e = 0x0;
    *(uint8_t*)0x600000001e8d = 0x0;
    *(uint8_t*)0x600000001e8c = 0x0;
    *(uint8_t*)0x600000001e8b = 0x0;
    *(uint8_t*)0x600000001e8a = 0x0;
    *(uint8_t*)0x600000001e89 = 0x0;
    *(uint8_t*)0x600000001e88 = 0x0;
    *(uint8_t*)0x600000001e87 = 0x0;
    *(uint8_t*)0x600000001e86 = 0x0;
    *(uint8_t*)0x600000001e85 = 0x0;
    *(uint8_t*)0x600000001e84 = 0x0;
    *(uint8_t*)0x600000001e83 = 0x0;
    *(uint8_t*)0x600000001e82 = 0x0;
    *(uint8_t*)0x600000001e81 = 0x0;
    *(uint128_t*)0x600000001e80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001e9f = 0x0;
    *(uint8_t*)0x600000001e9e = 0x0;
    *(uint8_t*)0x600000001e9d = 0x0;
    *(uint8_t*)0x600000001e9c = 0x0;
    *(uint8_t*)0x600000001e9b = 0x0;
    *(uint8_t*)0x600000001e9a = 0x0;
    *(uint8_t*)0x600000001e99 = 0x0;
    *(uint8_t*)0x600000001e98 = 0x0;
    *(uint8_t*)0x600000001e97 = 0x0;
    *(uint8_t*)0x600000001e96 = 0x0;
    *(uint8_t*)0x600000001e95 = 0x0;
    *(uint8_t*)0x600000001e94 = 0x0;
    *(uint8_t*)0x600000001e93 = 0x0;
    *(uint8_t*)0x600000001e92 = 0x0;
    *(uint8_t*)0x600000001e91 = 0x0;
    *(uint128_t*)0x600000001e90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001eaf = 0x0;
    *(uint8_t*)0x600000001eae = 0x0;
    *(uint8_t*)0x600000001ead = 0x0;
    *(uint8_t*)0x600000001eac = 0x0;
    *(uint8_t*)0x600000001eab = 0x0;
    *(uint8_t*)0x600000001eaa = 0x0;
    *(uint8_t*)0x600000001ea9 = 0x0;
    *(uint8_t*)0x600000001ea8 = 0x0;
    *(uint8_t*)0x600000001ea7 = 0x0;
    *(uint8_t*)0x600000001ea6 = 0x0;
    *(uint8_t*)0x600000001ea5 = 0x0;
    *(uint8_t*)0x600000001ea4 = 0x0;
    *(uint8_t*)0x600000001ea3 = 0x0;
    *(uint8_t*)0x600000001ea2 = 0x0;
    *(uint8_t*)0x600000001ea1 = 0x0;
    *(uint128_t*)0x600000001ea0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t388;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001ebf = 0x0;
    *(uint8_t*)0x600000001ebe = 0x0;
    *(uint8_t*)0x600000001ebd = 0x0;
    *(uint8_t*)0x600000001ebc = 0x0;
    *(uint8_t*)0x600000001ebb = 0x0;
    *(uint8_t*)0x600000001eba = 0x0;
    *(uint8_t*)0x600000001eb9 = 0x0;
    *(uint8_t*)0x600000001eb8 = 0x0;
    *(uint8_t*)0x600000001eb7 = 0x0;
    *(uint8_t*)0x600000001eb6 = 0x0;
    *(uint8_t*)0x600000001eb5 = 0x0;
    *(uint8_t*)0x600000001eb4 = 0x0;
    *(uint8_t*)0x600000001eb3 = 0x0;
    *(uint8_t*)0x600000001eb2 = 0x0;
    *(uint8_t*)0x600000001eb1 = 0x0;
    *(uint128_t*)0x600000001eb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001ecf = 0x0;
    *(uint8_t*)0x600000001ece = 0x0;
    *(uint8_t*)0x600000001ecd = 0x0;
    *(uint8_t*)0x600000001ecc = 0x0;
    *(uint8_t*)0x600000001ecb = 0x0;
    *(uint8_t*)0x600000001eca = 0x0;
    *(uint8_t*)0x600000001ec9 = 0x0;
    *(uint8_t*)0x600000001ec8 = 0x0;
    *(uint8_t*)0x600000001ec7 = 0x0;
    *(uint8_t*)0x600000001ec6 = 0x0;
    *(uint8_t*)0x600000001ec5 = 0x0;
    *(uint8_t*)0x600000001ec4 = 0x0;
    *(uint8_t*)0x600000001ec3 = 0x0;
    *(uint8_t*)0x600000001ec2 = 0x0;
    *(uint8_t*)0x600000001ec1 = 0x0;
    *(uint128_t*)0x600000001ec0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001edf = 0x0;
    *(uint8_t*)0x600000001ede = 0x0;
    *(uint8_t*)0x600000001edd = 0x0;
    *(uint8_t*)0x600000001edc = 0x0;
    *(uint8_t*)0x600000001edb = 0x0;
    *(uint8_t*)0x600000001eda = 0x0;
    *(uint8_t*)0x600000001ed9 = 0x0;
    *(uint8_t*)0x600000001ed8 = 0x0;
    *(uint8_t*)0x600000001ed7 = 0x0;
    *(uint8_t*)0x600000001ed6 = 0x0;
    *(uint8_t*)0x600000001ed5 = 0x0;
    *(uint8_t*)0x600000001ed4 = 0x0;
    *(uint8_t*)0x600000001ed3 = 0x0;
    *(uint8_t*)0x600000001ed2 = 0x0;
    *(uint8_t*)0x600000001ed1 = 0x0;
    *(uint128_t*)0x600000001ed0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001eef = 0x0;
    *(uint8_t*)0x600000001eee = 0x0;
    *(uint8_t*)0x600000001eed = 0x0;
    *(uint8_t*)0x600000001eec = 0x0;
    *(uint8_t*)0x600000001eeb = 0x0;
    *(uint8_t*)0x600000001eea = 0x0;
    *(uint8_t*)0x600000001ee9 = 0x0;
    *(uint8_t*)0x600000001ee8 = 0x0;
    *(uint8_t*)0x600000001ee7 = 0x0;
    *(uint8_t*)0x600000001ee6 = 0x0;
    *(uint8_t*)0x600000001ee5 = 0x0;
    *(uint8_t*)0x600000001ee4 = 0x0;
    *(uint8_t*)0x600000001ee3 = 0x0;
    *(uint8_t*)0x600000001ee2 = 0x0;
    *(uint8_t*)0x600000001ee1 = 0x0;
    *(uint128_t*)0x600000001ee0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001eff = 0x0;
    *(uint8_t*)0x600000001efe = 0x0;
    *(uint8_t*)0x600000001efd = 0x0;
    *(uint8_t*)0x600000001efc = 0x0;
    *(uint8_t*)0x600000001efb = 0x0;
    *(uint8_t*)0x600000001efa = 0x0;
    *(uint8_t*)0x600000001ef9 = 0x0;
    *(uint8_t*)0x600000001ef8 = 0x0;
    *(uint8_t*)0x600000001ef7 = 0x0;
    *(uint8_t*)0x600000001ef6 = 0x0;
    *(uint8_t*)0x600000001ef5 = 0x0;
    *(uint8_t*)0x600000001ef4 = 0x0;
    *(uint8_t*)0x600000001ef3 = 0x0;
    *(uint8_t*)0x600000001ef2 = 0x0;
    *(uint8_t*)0x600000001ef1 = 0x0;
    *(uint128_t*)0x600000001ef0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001f0f = 0x0;
    *(uint8_t*)0x600000001f0e = 0x0;
    *(uint8_t*)0x600000001f0d = 0x0;
    *(uint8_t*)0x600000001f0c = 0x0;
    *(uint8_t*)0x600000001f0b = 0x0;
    *(uint8_t*)0x600000001f0a = 0x0;
    *(uint8_t*)0x600000001f09 = 0x0;
    *(uint8_t*)0x600000001f08 = 0x0;
    *(uint8_t*)0x600000001f07 = 0x0;
    *(uint8_t*)0x600000001f06 = 0x0;
    *(uint8_t*)0x600000001f05 = 0x0;
    *(uint8_t*)0x600000001f04 = 0x0;
    *(uint8_t*)0x600000001f03 = 0x0;
    *(uint8_t*)0x600000001f02 = 0x0;
    *(uint8_t*)0x600000001f01 = 0x0;
    *(uint128_t*)0x600000001f00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001f1f = 0x0;
    *(uint8_t*)0x600000001f1e = 0x0;
    *(uint8_t*)0x600000001f1d = 0x0;
    *(uint8_t*)0x600000001f1c = 0x0;
    *(uint8_t*)0x600000001f1b = 0x0;
    *(uint8_t*)0x600000001f1a = 0x0;
    *(uint8_t*)0x600000001f19 = 0x0;
    *(uint8_t*)0x600000001f18 = 0x0;
    *(uint8_t*)0x600000001f17 = 0x0;
    *(uint8_t*)0x600000001f16 = 0x0;
    *(uint8_t*)0x600000001f15 = 0x0;
    *(uint8_t*)0x600000001f14 = 0x0;
    *(uint8_t*)0x600000001f13 = 0x0;
    *(uint8_t*)0x600000001f12 = 0x0;
    *(uint8_t*)0x600000001f11 = 0x0;
    *(uint128_t*)0x600000001f10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001f2f = 0x0;
    *(uint8_t*)0x600000001f2e = 0x0;
    *(uint8_t*)0x600000001f2d = 0x0;
    *(uint8_t*)0x600000001f2c = 0x0;
    *(uint8_t*)0x600000001f2b = 0x0;
    *(uint8_t*)0x600000001f2a = 0x0;
    *(uint8_t*)0x600000001f29 = 0x0;
    *(uint8_t*)0x600000001f28 = 0x0;
    *(uint8_t*)0x600000001f27 = 0x0;
    *(uint8_t*)0x600000001f26 = 0x0;
    *(uint8_t*)0x600000001f25 = 0x0;
    *(uint8_t*)0x600000001f24 = 0x0;
    *(uint8_t*)0x600000001f23 = 0x0;
    *(uint8_t*)0x600000001f22 = 0x0;
    *(uint8_t*)0x600000001f21 = 0x0;
    *(uint128_t*)0x600000001f20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t391;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001f3f = 0x0;
    *(uint8_t*)0x600000001f3e = 0x0;
    *(uint8_t*)0x600000001f3d = 0x0;
    *(uint8_t*)0x600000001f3c = 0x0;
    *(uint8_t*)0x600000001f3b = 0x0;
    *(uint8_t*)0x600000001f3a = 0x0;
    *(uint8_t*)0x600000001f39 = 0x0;
    *(uint8_t*)0x600000001f38 = 0x0;
    *(uint8_t*)0x600000001f37 = 0x0;
    *(uint8_t*)0x600000001f36 = 0x0;
    *(uint8_t*)0x600000001f35 = 0x0;
    *(uint8_t*)0x600000001f34 = 0x0;
    *(uint8_t*)0x600000001f33 = 0x0;
    *(uint8_t*)0x600000001f32 = 0x0;
    *(uint8_t*)0x600000001f31 = 0x0;
    *(uint128_t*)0x600000001f30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001f4f = 0x0;
    *(uint8_t*)0x600000001f4e = 0x0;
    *(uint8_t*)0x600000001f4d = 0x0;
    *(uint8_t*)0x600000001f4c = 0x0;
    *(uint8_t*)0x600000001f4b = 0x0;
    *(uint8_t*)0x600000001f4a = 0x0;
    *(uint8_t*)0x600000001f49 = 0x0;
    *(uint8_t*)0x600000001f48 = 0x0;
    *(uint8_t*)0x600000001f47 = 0x0;
    *(uint8_t*)0x600000001f46 = 0x0;
    *(uint8_t*)0x600000001f45 = 0x0;
    *(uint8_t*)0x600000001f44 = 0x0;
    *(uint8_t*)0x600000001f43 = 0x0;
    *(uint8_t*)0x600000001f42 = 0x0;
    *(uint8_t*)0x600000001f41 = 0x0;
    *(uint128_t*)0x600000001f40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001f5f = 0x0;
    *(uint8_t*)0x600000001f5e = 0x0;
    *(uint8_t*)0x600000001f5d = 0x0;
    *(uint8_t*)0x600000001f5c = 0x0;
    *(uint8_t*)0x600000001f5b = 0x0;
    *(uint8_t*)0x600000001f5a = 0x0;
    *(uint8_t*)0x600000001f59 = 0x0;
    *(uint8_t*)0x600000001f58 = 0x0;
    *(uint8_t*)0x600000001f57 = 0x0;
    *(uint8_t*)0x600000001f56 = 0x0;
    *(uint8_t*)0x600000001f55 = 0x0;
    *(uint8_t*)0x600000001f54 = 0x0;
    *(uint8_t*)0x600000001f53 = 0x0;
    *(uint8_t*)0x600000001f52 = 0x0;
    *(uint8_t*)0x600000001f51 = 0x0;
    *(uint128_t*)0x600000001f50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001f6f = 0x0;
    *(uint8_t*)0x600000001f6e = 0x0;
    *(uint8_t*)0x600000001f6d = 0x0;
    *(uint8_t*)0x600000001f6c = 0x0;
    *(uint8_t*)0x600000001f6b = 0x0;
    *(uint8_t*)0x600000001f6a = 0x0;
    *(uint8_t*)0x600000001f69 = 0x0;
    *(uint8_t*)0x600000001f68 = 0x0;
    *(uint8_t*)0x600000001f67 = 0x0;
    *(uint8_t*)0x600000001f66 = 0x0;
    *(uint8_t*)0x600000001f65 = 0x0;
    *(uint8_t*)0x600000001f64 = 0x0;
    *(uint8_t*)0x600000001f63 = 0x0;
    *(uint8_t*)0x600000001f62 = 0x0;
    *(uint8_t*)0x600000001f61 = 0x0;
    *(uint128_t*)0x600000001f60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001f7f = 0x0;
    *(uint8_t*)0x600000001f7e = 0x0;
    *(uint8_t*)0x600000001f7d = 0x0;
    *(uint8_t*)0x600000001f7c = 0x0;
    *(uint8_t*)0x600000001f7b = 0x0;
    *(uint8_t*)0x600000001f7a = 0x0;
    *(uint8_t*)0x600000001f79 = 0x0;
    *(uint8_t*)0x600000001f78 = 0x0;
    *(uint8_t*)0x600000001f77 = 0x0;
    *(uint8_t*)0x600000001f76 = 0x0;
    *(uint8_t*)0x600000001f75 = 0x0;
    *(uint8_t*)0x600000001f74 = 0x0;
    *(uint8_t*)0x600000001f73 = 0x0;
    *(uint8_t*)0x600000001f72 = 0x0;
    *(uint8_t*)0x600000001f71 = 0x0;
    *(uint128_t*)0x600000001f70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001f8f = 0x0;
    *(uint8_t*)0x600000001f8e = 0x0;
    *(uint8_t*)0x600000001f8d = 0x0;
    *(uint8_t*)0x600000001f8c = 0x0;
    *(uint8_t*)0x600000001f8b = 0x0;
    *(uint8_t*)0x600000001f8a = 0x0;
    *(uint8_t*)0x600000001f89 = 0x0;
    *(uint8_t*)0x600000001f88 = 0x0;
    *(uint8_t*)0x600000001f87 = 0x0;
    *(uint8_t*)0x600000001f86 = 0x0;
    *(uint8_t*)0x600000001f85 = 0x0;
    *(uint8_t*)0x600000001f84 = 0x0;
    *(uint8_t*)0x600000001f83 = 0x0;
    *(uint8_t*)0x600000001f82 = 0x0;
    *(uint8_t*)0x600000001f81 = 0x0;
    *(uint128_t*)0x600000001f80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001f9f = 0x0;
    *(uint8_t*)0x600000001f9e = 0x0;
    *(uint8_t*)0x600000001f9d = 0x0;
    *(uint8_t*)0x600000001f9c = 0x0;
    *(uint8_t*)0x600000001f9b = 0x0;
    *(uint8_t*)0x600000001f9a = 0x0;
    *(uint8_t*)0x600000001f99 = 0x0;
    *(uint8_t*)0x600000001f98 = 0x0;
    *(uint8_t*)0x600000001f97 = 0x0;
    *(uint8_t*)0x600000001f96 = 0x0;
    *(uint8_t*)0x600000001f95 = 0x0;
    *(uint8_t*)0x600000001f94 = 0x0;
    *(uint8_t*)0x600000001f93 = 0x0;
    *(uint8_t*)0x600000001f92 = 0x0;
    *(uint8_t*)0x600000001f91 = 0x0;
    *(uint128_t*)0x600000001f90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001faf = 0x0;
    *(uint8_t*)0x600000001fae = 0x0;
    *(uint8_t*)0x600000001fad = 0x0;
    *(uint8_t*)0x600000001fac = 0x0;
    *(uint8_t*)0x600000001fab = 0x0;
    *(uint8_t*)0x600000001faa = 0x0;
    *(uint8_t*)0x600000001fa9 = 0x0;
    *(uint8_t*)0x600000001fa8 = 0x0;
    *(uint8_t*)0x600000001fa7 = 0x0;
    *(uint8_t*)0x600000001fa6 = 0x0;
    *(uint8_t*)0x600000001fa5 = 0x0;
    *(uint8_t*)0x600000001fa4 = 0x0;
    *(uint8_t*)0x600000001fa3 = 0x0;
    *(uint8_t*)0x600000001fa2 = 0x0;
    *(uint8_t*)0x600000001fa1 = 0x0;
    *(uint128_t*)0x600000001fa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t394;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001fbf = 0x0;
    *(uint8_t*)0x600000001fbe = 0x0;
    *(uint8_t*)0x600000001fbd = 0x0;
    *(uint8_t*)0x600000001fbc = 0x0;
    *(uint8_t*)0x600000001fbb = 0x0;
    *(uint8_t*)0x600000001fba = 0x0;
    *(uint8_t*)0x600000001fb9 = 0x0;
    *(uint8_t*)0x600000001fb8 = 0x0;
    *(uint8_t*)0x600000001fb7 = 0x0;
    *(uint8_t*)0x600000001fb6 = 0x0;
    *(uint8_t*)0x600000001fb5 = 0x0;
    *(uint8_t*)0x600000001fb4 = 0x0;
    *(uint8_t*)0x600000001fb3 = 0x0;
    *(uint8_t*)0x600000001fb2 = 0x0;
    *(uint8_t*)0x600000001fb1 = 0x0;
    *(uint128_t*)0x600000001fb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001fcf = 0x0;
    *(uint8_t*)0x600000001fce = 0x0;
    *(uint8_t*)0x600000001fcd = 0x0;
    *(uint8_t*)0x600000001fcc = 0x0;
    *(uint8_t*)0x600000001fcb = 0x0;
    *(uint8_t*)0x600000001fca = 0x0;
    *(uint8_t*)0x600000001fc9 = 0x0;
    *(uint8_t*)0x600000001fc8 = 0x0;
    *(uint8_t*)0x600000001fc7 = 0x0;
    *(uint8_t*)0x600000001fc6 = 0x0;
    *(uint8_t*)0x600000001fc5 = 0x0;
    *(uint8_t*)0x600000001fc4 = 0x0;
    *(uint8_t*)0x600000001fc3 = 0x0;
    *(uint8_t*)0x600000001fc2 = 0x0;
    *(uint8_t*)0x600000001fc1 = 0x0;
    *(uint128_t*)0x600000001fc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001fdf = 0x0;
    *(uint8_t*)0x600000001fde = 0x0;
    *(uint8_t*)0x600000001fdd = 0x0;
    *(uint8_t*)0x600000001fdc = 0x0;
    *(uint8_t*)0x600000001fdb = 0x0;
    *(uint8_t*)0x600000001fda = 0x0;
    *(uint8_t*)0x600000001fd9 = 0x0;
    *(uint8_t*)0x600000001fd8 = 0x0;
    *(uint8_t*)0x600000001fd7 = 0x0;
    *(uint8_t*)0x600000001fd6 = 0x0;
    *(uint8_t*)0x600000001fd5 = 0x0;
    *(uint8_t*)0x600000001fd4 = 0x0;
    *(uint8_t*)0x600000001fd3 = 0x0;
    *(uint8_t*)0x600000001fd2 = 0x0;
    *(uint8_t*)0x600000001fd1 = 0x0;
    *(uint128_t*)0x600000001fd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001fef = 0x0;
    *(uint8_t*)0x600000001fee = 0x0;
    *(uint8_t*)0x600000001fed = 0x0;
    *(uint8_t*)0x600000001fec = 0x0;
    *(uint8_t*)0x600000001feb = 0x0;
    *(uint8_t*)0x600000001fea = 0x0;
    *(uint8_t*)0x600000001fe9 = 0x0;
    *(uint8_t*)0x600000001fe8 = 0x0;
    *(uint8_t*)0x600000001fe7 = 0x0;
    *(uint8_t*)0x600000001fe6 = 0x0;
    *(uint8_t*)0x600000001fe5 = 0x0;
    *(uint8_t*)0x600000001fe4 = 0x0;
    *(uint8_t*)0x600000001fe3 = 0x0;
    *(uint8_t*)0x600000001fe2 = 0x0;
    *(uint8_t*)0x600000001fe1 = 0x0;
    *(uint128_t*)0x600000001fe0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001fff = 0x0;
    *(uint8_t*)0x600000001ffe = 0x0;
    *(uint8_t*)0x600000001ffd = 0x0;
    *(uint8_t*)0x600000001ffc = 0x0;
    *(uint8_t*)0x600000001ffb = 0x0;
    *(uint8_t*)0x600000001ffa = 0x0;
    *(uint8_t*)0x600000001ff9 = 0x0;
    *(uint8_t*)0x600000001ff8 = 0x0;
    *(uint8_t*)0x600000001ff7 = 0x0;
    *(uint8_t*)0x600000001ff6 = 0x0;
    *(uint8_t*)0x600000001ff5 = 0x0;
    *(uint8_t*)0x600000001ff4 = 0x0;
    *(uint8_t*)0x600000001ff3 = 0x0;
    *(uint8_t*)0x600000001ff2 = 0x0;
    *(uint8_t*)0x600000001ff1 = 0x0;
    *(uint128_t*)0x600000001ff0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000200f = 0x0;
    *(uint8_t*)0x60000000200e = 0x0;
    *(uint8_t*)0x60000000200d = 0x0;
    *(uint8_t*)0x60000000200c = 0x0;
    *(uint8_t*)0x60000000200b = 0x0;
    *(uint8_t*)0x60000000200a = 0x0;
    *(uint8_t*)0x600000002009 = 0x0;
    *(uint8_t*)0x600000002008 = 0x0;
    *(uint8_t*)0x600000002007 = 0x0;
    *(uint8_t*)0x600000002006 = 0x0;
    *(uint8_t*)0x600000002005 = 0x0;
    *(uint8_t*)0x600000002004 = 0x0;
    *(uint8_t*)0x600000002003 = 0x0;
    *(uint8_t*)0x600000002002 = 0x0;
    *(uint8_t*)0x600000002001 = 0x0;
    *(uint128_t*)0x600000002000 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000201f = 0x0;
    *(uint8_t*)0x60000000201e = 0x0;
    *(uint8_t*)0x60000000201d = 0x0;
    *(uint8_t*)0x60000000201c = 0x0;
    *(uint8_t*)0x60000000201b = 0x0;
    *(uint8_t*)0x60000000201a = 0x0;
    *(uint8_t*)0x600000002019 = 0x0;
    *(uint8_t*)0x600000002018 = 0x0;
    *(uint8_t*)0x600000002017 = 0x0;
    *(uint8_t*)0x600000002016 = 0x0;
    *(uint8_t*)0x600000002015 = 0x0;
    *(uint8_t*)0x600000002014 = 0x0;
    *(uint8_t*)0x600000002013 = 0x0;
    *(uint8_t*)0x600000002012 = 0x0;
    *(uint8_t*)0x600000002011 = 0x0;
    *(uint128_t*)0x600000002010 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000202f = 0x0;
    *(uint8_t*)0x60000000202e = 0x0;
    *(uint8_t*)0x60000000202d = 0x0;
    *(uint8_t*)0x60000000202c = 0x0;
    *(uint8_t*)0x60000000202b = 0x0;
    *(uint8_t*)0x60000000202a = 0x0;
    *(uint8_t*)0x600000002029 = 0x0;
    *(uint8_t*)0x600000002028 = 0x0;
    *(uint8_t*)0x600000002027 = 0x0;
    *(uint8_t*)0x600000002026 = 0x0;
    *(uint8_t*)0x600000002025 = 0x0;
    *(uint8_t*)0x600000002024 = 0x0;
    *(uint8_t*)0x600000002023 = 0x0;
    *(uint8_t*)0x600000002022 = 0x0;
    *(uint8_t*)0x600000002021 = 0x0;
    *(uint128_t*)0x600000002020 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t397;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000203f = 0x0;
    *(uint8_t*)0x60000000203e = 0x0;
    *(uint8_t*)0x60000000203d = 0x0;
    *(uint8_t*)0x60000000203c = 0x0;
    *(uint8_t*)0x60000000203b = 0x0;
    *(uint8_t*)0x60000000203a = 0x0;
    *(uint8_t*)0x600000002039 = 0x0;
    *(uint8_t*)0x600000002038 = 0x0;
    *(uint8_t*)0x600000002037 = 0x0;
    *(uint8_t*)0x600000002036 = 0x0;
    *(uint8_t*)0x600000002035 = 0x0;
    *(uint8_t*)0x600000002034 = 0x0;
    *(uint8_t*)0x600000002033 = 0x0;
    *(uint8_t*)0x600000002032 = 0x0;
    *(uint8_t*)0x600000002031 = 0x0;
    *(uint128_t*)0x600000002030 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000204f = 0x0;
    *(uint8_t*)0x60000000204e = 0x0;
    *(uint8_t*)0x60000000204d = 0x0;
    *(uint8_t*)0x60000000204c = 0x0;
    *(uint8_t*)0x60000000204b = 0x0;
    *(uint8_t*)0x60000000204a = 0x0;
    *(uint8_t*)0x600000002049 = 0x0;
    *(uint8_t*)0x600000002048 = 0x0;
    *(uint8_t*)0x600000002047 = 0x0;
    *(uint8_t*)0x600000002046 = 0x0;
    *(uint8_t*)0x600000002045 = 0x0;
    *(uint8_t*)0x600000002044 = 0x0;
    *(uint8_t*)0x600000002043 = 0x0;
    *(uint8_t*)0x600000002042 = 0x0;
    *(uint8_t*)0x600000002041 = 0x0;
    *(uint128_t*)0x600000002040 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000205f = 0x0;
    *(uint8_t*)0x60000000205e = 0x0;
    *(uint8_t*)0x60000000205d = 0x0;
    *(uint8_t*)0x60000000205c = 0x0;
    *(uint8_t*)0x60000000205b = 0x0;
    *(uint8_t*)0x60000000205a = 0x0;
    *(uint8_t*)0x600000002059 = 0x0;
    *(uint8_t*)0x600000002058 = 0x0;
    *(uint8_t*)0x600000002057 = 0x0;
    *(uint8_t*)0x600000002056 = 0x0;
    *(uint8_t*)0x600000002055 = 0x0;
    *(uint8_t*)0x600000002054 = 0x0;
    *(uint8_t*)0x600000002053 = 0x0;
    *(uint8_t*)0x600000002052 = 0x0;
    *(uint8_t*)0x600000002051 = 0x0;
    *(uint128_t*)0x600000002050 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000206f = 0x0;
    *(uint8_t*)0x60000000206e = 0x0;
    *(uint8_t*)0x60000000206d = 0x0;
    *(uint8_t*)0x60000000206c = 0x0;
    *(uint8_t*)0x60000000206b = 0x0;
    *(uint8_t*)0x60000000206a = 0x0;
    *(uint8_t*)0x600000002069 = 0x0;
    *(uint8_t*)0x600000002068 = 0x0;
    *(uint8_t*)0x600000002067 = 0x0;
    *(uint8_t*)0x600000002066 = 0x0;
    *(uint8_t*)0x600000002065 = 0x0;
    *(uint8_t*)0x600000002064 = 0x0;
    *(uint8_t*)0x600000002063 = 0x0;
    *(uint8_t*)0x600000002062 = 0x0;
    *(uint8_t*)0x600000002061 = 0x0;
    *(uint128_t*)0x600000002060 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000207f = 0x0;
    *(uint8_t*)0x60000000207e = 0x0;
    *(uint8_t*)0x60000000207d = 0x0;
    *(uint8_t*)0x60000000207c = 0x0;
    *(uint8_t*)0x60000000207b = 0x0;
    *(uint8_t*)0x60000000207a = 0x0;
    *(uint8_t*)0x600000002079 = 0x0;
    *(uint8_t*)0x600000002078 = 0x0;
    *(uint8_t*)0x600000002077 = 0x0;
    *(uint8_t*)0x600000002076 = 0x0;
    *(uint8_t*)0x600000002075 = 0x0;
    *(uint8_t*)0x600000002074 = 0x0;
    *(uint8_t*)0x600000002073 = 0x0;
    *(uint8_t*)0x600000002072 = 0x0;
    *(uint8_t*)0x600000002071 = 0x0;
    *(uint128_t*)0x600000002070 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000208f = 0x0;
    *(uint8_t*)0x60000000208e = 0x0;
    *(uint8_t*)0x60000000208d = 0x0;
    *(uint8_t*)0x60000000208c = 0x0;
    *(uint8_t*)0x60000000208b = 0x0;
    *(uint8_t*)0x60000000208a = 0x0;
    *(uint8_t*)0x600000002089 = 0x0;
    *(uint8_t*)0x600000002088 = 0x0;
    *(uint8_t*)0x600000002087 = 0x0;
    *(uint8_t*)0x600000002086 = 0x0;
    *(uint8_t*)0x600000002085 = 0x0;
    *(uint8_t*)0x600000002084 = 0x0;
    *(uint8_t*)0x600000002083 = 0x0;
    *(uint8_t*)0x600000002082 = 0x0;
    *(uint8_t*)0x600000002081 = 0x0;
    *(uint128_t*)0x600000002080 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000209f = 0x0;
    *(uint8_t*)0x60000000209e = 0x0;
    *(uint8_t*)0x60000000209d = 0x0;
    *(uint8_t*)0x60000000209c = 0x0;
    *(uint8_t*)0x60000000209b = 0x0;
    *(uint8_t*)0x60000000209a = 0x0;
    *(uint8_t*)0x600000002099 = 0x0;
    *(uint8_t*)0x600000002098 = 0x0;
    *(uint8_t*)0x600000002097 = 0x0;
    *(uint8_t*)0x600000002096 = 0x0;
    *(uint8_t*)0x600000002095 = 0x0;
    *(uint8_t*)0x600000002094 = 0x0;
    *(uint8_t*)0x600000002093 = 0x0;
    *(uint8_t*)0x600000002092 = 0x0;
    *(uint8_t*)0x600000002091 = 0x0;
    *(uint128_t*)0x600000002090 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000020af = 0x0;
    *(uint8_t*)0x6000000020ae = 0x0;
    *(uint8_t*)0x6000000020ad = 0x0;
    *(uint8_t*)0x6000000020ac = 0x0;
    *(uint8_t*)0x6000000020ab = 0x0;
    *(uint8_t*)0x6000000020aa = 0x0;
    *(uint8_t*)0x6000000020a9 = 0x0;
    *(uint8_t*)0x6000000020a8 = 0x0;
    *(uint8_t*)0x6000000020a7 = 0x0;
    *(uint8_t*)0x6000000020a6 = 0x0;
    *(uint8_t*)0x6000000020a5 = 0x0;
    *(uint8_t*)0x6000000020a4 = 0x0;
    *(uint8_t*)0x6000000020a3 = 0x0;
    *(uint8_t*)0x6000000020a2 = 0x0;
    *(uint8_t*)0x6000000020a1 = 0x0;
    *(uint128_t*)0x6000000020a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t400;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000020bf = 0x0;
    *(uint8_t*)0x6000000020be = 0x0;
    *(uint8_t*)0x6000000020bd = 0x0;
    *(uint8_t*)0x6000000020bc = 0x0;
    *(uint8_t*)0x6000000020bb = 0x0;
    *(uint8_t*)0x6000000020ba = 0x0;
    *(uint8_t*)0x6000000020b9 = 0x0;
    *(uint8_t*)0x6000000020b8 = 0x0;
    *(uint8_t*)0x6000000020b7 = 0x0;
    *(uint8_t*)0x6000000020b6 = 0x0;
    *(uint8_t*)0x6000000020b5 = 0x0;
    *(uint8_t*)0x6000000020b4 = 0x0;
    *(uint8_t*)0x6000000020b3 = 0x0;
    *(uint8_t*)0x6000000020b2 = 0x0;
    *(uint8_t*)0x6000000020b1 = 0x0;
    *(uint128_t*)0x6000000020b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000020cf = 0x0;
    *(uint8_t*)0x6000000020ce = 0x0;
    *(uint8_t*)0x6000000020cd = 0x0;
    *(uint8_t*)0x6000000020cc = 0x0;
    *(uint8_t*)0x6000000020cb = 0x0;
    *(uint8_t*)0x6000000020ca = 0x0;
    *(uint8_t*)0x6000000020c9 = 0x0;
    *(uint8_t*)0x6000000020c8 = 0x0;
    *(uint8_t*)0x6000000020c7 = 0x0;
    *(uint8_t*)0x6000000020c6 = 0x0;
    *(uint8_t*)0x6000000020c5 = 0x0;
    *(uint8_t*)0x6000000020c4 = 0x0;
    *(uint8_t*)0x6000000020c3 = 0x0;
    *(uint8_t*)0x6000000020c2 = 0x0;
    *(uint8_t*)0x6000000020c1 = 0x0;
    *(uint128_t*)0x6000000020c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000020df = 0x0;
    *(uint8_t*)0x6000000020de = 0x0;
    *(uint8_t*)0x6000000020dd = 0x0;
    *(uint8_t*)0x6000000020dc = 0x0;
    *(uint8_t*)0x6000000020db = 0x0;
    *(uint8_t*)0x6000000020da = 0x0;
    *(uint8_t*)0x6000000020d9 = 0x0;
    *(uint8_t*)0x6000000020d8 = 0x0;
    *(uint8_t*)0x6000000020d7 = 0x0;
    *(uint8_t*)0x6000000020d6 = 0x0;
    *(uint8_t*)0x6000000020d5 = 0x0;
    *(uint8_t*)0x6000000020d4 = 0x0;
    *(uint8_t*)0x6000000020d3 = 0x0;
    *(uint8_t*)0x6000000020d2 = 0x0;
    *(uint8_t*)0x6000000020d1 = 0x0;
    *(uint128_t*)0x6000000020d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000020ef = 0x0;
    *(uint8_t*)0x6000000020ee = 0x0;
    *(uint8_t*)0x6000000020ed = 0x0;
    *(uint8_t*)0x6000000020ec = 0x0;
    *(uint8_t*)0x6000000020eb = 0x0;
    *(uint8_t*)0x6000000020ea = 0x0;
    *(uint8_t*)0x6000000020e9 = 0x0;
    *(uint8_t*)0x6000000020e8 = 0x0;
    *(uint8_t*)0x6000000020e7 = 0x0;
    *(uint8_t*)0x6000000020e6 = 0x0;
    *(uint8_t*)0x6000000020e5 = 0x0;
    *(uint8_t*)0x6000000020e4 = 0x0;
    *(uint8_t*)0x6000000020e3 = 0x0;
    *(uint8_t*)0x6000000020e2 = 0x0;
    *(uint8_t*)0x6000000020e1 = 0x0;
    *(uint128_t*)0x6000000020e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000020ff = 0x0;
    *(uint8_t*)0x6000000020fe = 0x0;
    *(uint8_t*)0x6000000020fd = 0x0;
    *(uint8_t*)0x6000000020fc = 0x0;
    *(uint8_t*)0x6000000020fb = 0x0;
    *(uint8_t*)0x6000000020fa = 0x0;
    *(uint8_t*)0x6000000020f9 = 0x0;
    *(uint8_t*)0x6000000020f8 = 0x0;
    *(uint8_t*)0x6000000020f7 = 0x0;
    *(uint8_t*)0x6000000020f6 = 0x0;
    *(uint8_t*)0x6000000020f5 = 0x0;
    *(uint8_t*)0x6000000020f4 = 0x0;
    *(uint8_t*)0x6000000020f3 = 0x0;
    *(uint8_t*)0x6000000020f2 = 0x0;
    *(uint8_t*)0x6000000020f1 = 0x0;
    *(uint128_t*)0x6000000020f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000210f = 0x0;
    *(uint8_t*)0x60000000210e = 0x0;
    *(uint8_t*)0x60000000210d = 0x0;
    *(uint8_t*)0x60000000210c = 0x0;
    *(uint8_t*)0x60000000210b = 0x0;
    *(uint8_t*)0x60000000210a = 0x0;
    *(uint8_t*)0x600000002109 = 0x0;
    *(uint8_t*)0x600000002108 = 0x0;
    *(uint8_t*)0x600000002107 = 0x0;
    *(uint8_t*)0x600000002106 = 0x0;
    *(uint8_t*)0x600000002105 = 0x0;
    *(uint8_t*)0x600000002104 = 0x0;
    *(uint8_t*)0x600000002103 = 0x0;
    *(uint8_t*)0x600000002102 = 0x0;
    *(uint8_t*)0x600000002101 = 0x0;
    *(uint128_t*)0x600000002100 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000211f = 0x0;
    *(uint8_t*)0x60000000211e = 0x0;
    *(uint8_t*)0x60000000211d = 0x0;
    *(uint8_t*)0x60000000211c = 0x0;
    *(uint8_t*)0x60000000211b = 0x0;
    *(uint8_t*)0x60000000211a = 0x0;
    *(uint8_t*)0x600000002119 = 0x0;
    *(uint8_t*)0x600000002118 = 0x0;
    *(uint8_t*)0x600000002117 = 0x0;
    *(uint8_t*)0x600000002116 = 0x0;
    *(uint8_t*)0x600000002115 = 0x0;
    *(uint8_t*)0x600000002114 = 0x0;
    *(uint8_t*)0x600000002113 = 0x0;
    *(uint8_t*)0x600000002112 = 0x0;
    *(uint8_t*)0x600000002111 = 0x0;
    *(uint128_t*)0x600000002110 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000212f = 0x0;
    *(uint8_t*)0x60000000212e = 0x0;
    *(uint8_t*)0x60000000212d = 0x0;
    *(uint8_t*)0x60000000212c = 0x0;
    *(uint8_t*)0x60000000212b = 0x0;
    *(uint8_t*)0x60000000212a = 0x0;
    *(uint8_t*)0x600000002129 = 0x0;
    *(uint8_t*)0x600000002128 = 0x0;
    *(uint8_t*)0x600000002127 = 0x0;
    *(uint8_t*)0x600000002126 = 0x0;
    *(uint8_t*)0x600000002125 = 0x0;
    *(uint8_t*)0x600000002124 = 0x0;
    *(uint8_t*)0x600000002123 = 0x0;
    *(uint8_t*)0x600000002122 = 0x0;
    *(uint8_t*)0x600000002121 = 0x0;
    *(uint128_t*)0x600000002120 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t403;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000213f = 0x0;
    *(uint8_t*)0x60000000213e = 0x0;
    *(uint8_t*)0x60000000213d = 0x0;
    *(uint8_t*)0x60000000213c = 0x0;
    *(uint8_t*)0x60000000213b = 0x0;
    *(uint8_t*)0x60000000213a = 0x0;
    *(uint8_t*)0x600000002139 = 0x0;
    *(uint8_t*)0x600000002138 = 0x0;
    *(uint8_t*)0x600000002137 = 0x0;
    *(uint8_t*)0x600000002136 = 0x0;
    *(uint8_t*)0x600000002135 = 0x0;
    *(uint8_t*)0x600000002134 = 0x0;
    *(uint8_t*)0x600000002133 = 0x0;
    *(uint8_t*)0x600000002132 = 0x0;
    *(uint8_t*)0x600000002131 = 0x0;
    *(uint128_t*)0x600000002130 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000214f = 0x0;
    *(uint8_t*)0x60000000214e = 0x0;
    *(uint8_t*)0x60000000214d = 0x0;
    *(uint8_t*)0x60000000214c = 0x0;
    *(uint8_t*)0x60000000214b = 0x0;
    *(uint8_t*)0x60000000214a = 0x0;
    *(uint8_t*)0x600000002149 = 0x0;
    *(uint8_t*)0x600000002148 = 0x0;
    *(uint8_t*)0x600000002147 = 0x0;
    *(uint8_t*)0x600000002146 = 0x0;
    *(uint8_t*)0x600000002145 = 0x0;
    *(uint8_t*)0x600000002144 = 0x0;
    *(uint8_t*)0x600000002143 = 0x0;
    *(uint8_t*)0x600000002142 = 0x0;
    *(uint8_t*)0x600000002141 = 0x0;
    *(uint128_t*)0x600000002140 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000215f = 0x0;
    *(uint8_t*)0x60000000215e = 0x0;
    *(uint8_t*)0x60000000215d = 0x0;
    *(uint8_t*)0x60000000215c = 0x0;
    *(uint8_t*)0x60000000215b = 0x0;
    *(uint8_t*)0x60000000215a = 0x0;
    *(uint8_t*)0x600000002159 = 0x0;
    *(uint8_t*)0x600000002158 = 0x0;
    *(uint8_t*)0x600000002157 = 0x0;
    *(uint8_t*)0x600000002156 = 0x0;
    *(uint8_t*)0x600000002155 = 0x0;
    *(uint8_t*)0x600000002154 = 0x0;
    *(uint8_t*)0x600000002153 = 0x0;
    *(uint8_t*)0x600000002152 = 0x0;
    *(uint8_t*)0x600000002151 = 0x0;
    *(uint128_t*)0x600000002150 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000216f = 0x0;
    *(uint8_t*)0x60000000216e = 0x0;
    *(uint8_t*)0x60000000216d = 0x0;
    *(uint8_t*)0x60000000216c = 0x0;
    *(uint8_t*)0x60000000216b = 0x0;
    *(uint8_t*)0x60000000216a = 0x0;
    *(uint8_t*)0x600000002169 = 0x0;
    *(uint8_t*)0x600000002168 = 0x0;
    *(uint8_t*)0x600000002167 = 0x0;
    *(uint8_t*)0x600000002166 = 0x0;
    *(uint8_t*)0x600000002165 = 0x0;
    *(uint8_t*)0x600000002164 = 0x0;
    *(uint8_t*)0x600000002163 = 0x0;
    *(uint8_t*)0x600000002162 = 0x0;
    *(uint8_t*)0x600000002161 = 0x0;
    *(uint128_t*)0x600000002160 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000217f = 0x0;
    *(uint8_t*)0x60000000217e = 0x0;
    *(uint8_t*)0x60000000217d = 0x0;
    *(uint8_t*)0x60000000217c = 0x0;
    *(uint8_t*)0x60000000217b = 0x0;
    *(uint8_t*)0x60000000217a = 0x0;
    *(uint8_t*)0x600000002179 = 0x0;
    *(uint8_t*)0x600000002178 = 0x0;
    *(uint8_t*)0x600000002177 = 0x0;
    *(uint8_t*)0x600000002176 = 0x0;
    *(uint8_t*)0x600000002175 = 0x0;
    *(uint8_t*)0x600000002174 = 0x0;
    *(uint8_t*)0x600000002173 = 0x0;
    *(uint8_t*)0x600000002172 = 0x0;
    *(uint8_t*)0x600000002171 = 0x0;
    *(uint128_t*)0x600000002170 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000218f = 0x0;
    *(uint8_t*)0x60000000218e = 0x0;
    *(uint8_t*)0x60000000218d = 0x0;
    *(uint8_t*)0x60000000218c = 0x0;
    *(uint8_t*)0x60000000218b = 0x0;
    *(uint8_t*)0x60000000218a = 0x0;
    *(uint8_t*)0x600000002189 = 0x0;
    *(uint8_t*)0x600000002188 = 0x0;
    *(uint8_t*)0x600000002187 = 0x0;
    *(uint8_t*)0x600000002186 = 0x0;
    *(uint8_t*)0x600000002185 = 0x0;
    *(uint8_t*)0x600000002184 = 0x0;
    *(uint8_t*)0x600000002183 = 0x0;
    *(uint8_t*)0x600000002182 = 0x0;
    *(uint8_t*)0x600000002181 = 0x0;
    *(uint128_t*)0x600000002180 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000219f = 0x0;
    *(uint8_t*)0x60000000219e = 0x0;
    *(uint8_t*)0x60000000219d = 0x0;
    *(uint8_t*)0x60000000219c = 0x0;
    *(uint8_t*)0x60000000219b = 0x0;
    *(uint8_t*)0x60000000219a = 0x0;
    *(uint8_t*)0x600000002199 = 0x0;
    *(uint8_t*)0x600000002198 = 0x0;
    *(uint8_t*)0x600000002197 = 0x0;
    *(uint8_t*)0x600000002196 = 0x0;
    *(uint8_t*)0x600000002195 = 0x0;
    *(uint8_t*)0x600000002194 = 0x0;
    *(uint8_t*)0x600000002193 = 0x0;
    *(uint8_t*)0x600000002192 = 0x0;
    *(uint8_t*)0x600000002191 = 0x0;
    *(uint128_t*)0x600000002190 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000021af = 0x0;
    *(uint8_t*)0x6000000021ae = 0x0;
    *(uint8_t*)0x6000000021ad = 0x0;
    *(uint8_t*)0x6000000021ac = 0x0;
    *(uint8_t*)0x6000000021ab = 0x0;
    *(uint8_t*)0x6000000021aa = 0x0;
    *(uint8_t*)0x6000000021a9 = 0x0;
    *(uint8_t*)0x6000000021a8 = 0x0;
    *(uint8_t*)0x6000000021a7 = 0x0;
    *(uint8_t*)0x6000000021a6 = 0x0;
    *(uint8_t*)0x6000000021a5 = 0x0;
    *(uint8_t*)0x6000000021a4 = 0x0;
    *(uint8_t*)0x6000000021a3 = 0x0;
    *(uint8_t*)0x6000000021a2 = 0x0;
    *(uint8_t*)0x6000000021a1 = 0x0;
    *(uint128_t*)0x6000000021a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t406;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000021bf = 0x0;
    *(uint8_t*)0x6000000021be = 0x0;
    *(uint8_t*)0x6000000021bd = 0x0;
    *(uint8_t*)0x6000000021bc = 0x0;
    *(uint8_t*)0x6000000021bb = 0x0;
    *(uint8_t*)0x6000000021ba = 0x0;
    *(uint8_t*)0x6000000021b9 = 0x0;
    *(uint8_t*)0x6000000021b8 = 0x0;
    *(uint8_t*)0x6000000021b7 = 0x0;
    *(uint8_t*)0x6000000021b6 = 0x0;
    *(uint8_t*)0x6000000021b5 = 0x0;
    *(uint8_t*)0x6000000021b4 = 0x0;
    *(uint8_t*)0x6000000021b3 = 0x0;
    *(uint8_t*)0x6000000021b2 = 0x0;
    *(uint8_t*)0x6000000021b1 = 0x0;
    *(uint128_t*)0x6000000021b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000021cf = 0x0;
    *(uint8_t*)0x6000000021ce = 0x0;
    *(uint8_t*)0x6000000021cd = 0x0;
    *(uint8_t*)0x6000000021cc = 0x0;
    *(uint8_t*)0x6000000021cb = 0x0;
    *(uint8_t*)0x6000000021ca = 0x0;
    *(uint8_t*)0x6000000021c9 = 0x0;
    *(uint8_t*)0x6000000021c8 = 0x0;
    *(uint8_t*)0x6000000021c7 = 0x0;
    *(uint8_t*)0x6000000021c6 = 0x0;
    *(uint8_t*)0x6000000021c5 = 0x0;
    *(uint8_t*)0x6000000021c4 = 0x0;
    *(uint8_t*)0x6000000021c3 = 0x0;
    *(uint8_t*)0x6000000021c2 = 0x0;
    *(uint8_t*)0x6000000021c1 = 0x0;
    *(uint128_t*)0x6000000021c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000021df = 0x0;
    *(uint8_t*)0x6000000021de = 0x0;
    *(uint8_t*)0x6000000021dd = 0x0;
    *(uint8_t*)0x6000000021dc = 0x0;
    *(uint8_t*)0x6000000021db = 0x0;
    *(uint8_t*)0x6000000021da = 0x0;
    *(uint8_t*)0x6000000021d9 = 0x0;
    *(uint8_t*)0x6000000021d8 = 0x0;
    *(uint8_t*)0x6000000021d7 = 0x0;
    *(uint8_t*)0x6000000021d6 = 0x0;
    *(uint8_t*)0x6000000021d5 = 0x0;
    *(uint8_t*)0x6000000021d4 = 0x0;
    *(uint8_t*)0x6000000021d3 = 0x0;
    *(uint8_t*)0x6000000021d2 = 0x0;
    *(uint8_t*)0x6000000021d1 = 0x0;
    *(uint128_t*)0x6000000021d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000021ef = 0x0;
    *(uint8_t*)0x6000000021ee = 0x0;
    *(uint8_t*)0x6000000021ed = 0x0;
    *(uint8_t*)0x6000000021ec = 0x0;
    *(uint8_t*)0x6000000021eb = 0x0;
    *(uint8_t*)0x6000000021ea = 0x0;
    *(uint8_t*)0x6000000021e9 = 0x0;
    *(uint8_t*)0x6000000021e8 = 0x0;
    *(uint8_t*)0x6000000021e7 = 0x0;
    *(uint8_t*)0x6000000021e6 = 0x0;
    *(uint8_t*)0x6000000021e5 = 0x0;
    *(uint8_t*)0x6000000021e4 = 0x0;
    *(uint8_t*)0x6000000021e3 = 0x0;
    *(uint8_t*)0x6000000021e2 = 0x0;
    *(uint8_t*)0x6000000021e1 = 0x0;
    *(uint128_t*)0x6000000021e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000021ff = 0x0;
    *(uint8_t*)0x6000000021fe = 0x0;
    *(uint8_t*)0x6000000021fd = 0x0;
    *(uint8_t*)0x6000000021fc = 0x0;
    *(uint8_t*)0x6000000021fb = 0x0;
    *(uint8_t*)0x6000000021fa = 0x0;
    *(uint8_t*)0x6000000021f9 = 0x0;
    *(uint8_t*)0x6000000021f8 = 0x0;
    *(uint8_t*)0x6000000021f7 = 0x0;
    *(uint8_t*)0x6000000021f6 = 0x0;
    *(uint8_t*)0x6000000021f5 = 0x0;
    *(uint8_t*)0x6000000021f4 = 0x0;
    *(uint8_t*)0x6000000021f3 = 0x0;
    *(uint8_t*)0x6000000021f2 = 0x0;
    *(uint8_t*)0x6000000021f1 = 0x0;
    *(uint128_t*)0x6000000021f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000220f = 0x0;
    *(uint8_t*)0x60000000220e = 0x0;
    *(uint8_t*)0x60000000220d = 0x0;
    *(uint8_t*)0x60000000220c = 0x0;
    *(uint8_t*)0x60000000220b = 0x0;
    *(uint8_t*)0x60000000220a = 0x0;
    *(uint8_t*)0x600000002209 = 0x0;
    *(uint8_t*)0x600000002208 = 0x0;
    *(uint8_t*)0x600000002207 = 0x0;
    *(uint8_t*)0x600000002206 = 0x0;
    *(uint8_t*)0x600000002205 = 0x0;
    *(uint8_t*)0x600000002204 = 0x0;
    *(uint8_t*)0x600000002203 = 0x0;
    *(uint8_t*)0x600000002202 = 0x0;
    *(uint8_t*)0x600000002201 = 0x0;
    *(uint128_t*)0x600000002200 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000221f = 0x0;
    *(uint8_t*)0x60000000221e = 0x0;
    *(uint8_t*)0x60000000221d = 0x0;
    *(uint8_t*)0x60000000221c = 0x0;
    *(uint8_t*)0x60000000221b = 0x0;
    *(uint8_t*)0x60000000221a = 0x0;
    *(uint8_t*)0x600000002219 = 0x0;
    *(uint8_t*)0x600000002218 = 0x0;
    *(uint8_t*)0x600000002217 = 0x0;
    *(uint8_t*)0x600000002216 = 0x0;
    *(uint8_t*)0x600000002215 = 0x0;
    *(uint8_t*)0x600000002214 = 0x0;
    *(uint8_t*)0x600000002213 = 0x0;
    *(uint8_t*)0x600000002212 = 0x0;
    *(uint8_t*)0x600000002211 = 0x0;
    *(uint128_t*)0x600000002210 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000222f = 0x0;
    *(uint8_t*)0x60000000222e = 0x0;
    *(uint8_t*)0x60000000222d = 0x0;
    *(uint8_t*)0x60000000222c = 0x0;
    *(uint8_t*)0x60000000222b = 0x0;
    *(uint8_t*)0x60000000222a = 0x0;
    *(uint8_t*)0x600000002229 = 0x0;
    *(uint8_t*)0x600000002228 = 0x0;
    *(uint8_t*)0x600000002227 = 0x0;
    *(uint8_t*)0x600000002226 = 0x0;
    *(uint8_t*)0x600000002225 = 0x0;
    *(uint8_t*)0x600000002224 = 0x0;
    *(uint8_t*)0x600000002223 = 0x0;
    *(uint8_t*)0x600000002222 = 0x0;
    *(uint8_t*)0x600000002221 = 0x0;
    *(uint128_t*)0x600000002220 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t409;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000223f = 0x0;
    *(uint8_t*)0x60000000223e = 0x0;
    *(uint8_t*)0x60000000223d = 0x0;
    *(uint8_t*)0x60000000223c = 0x0;
    *(uint8_t*)0x60000000223b = 0x0;
    *(uint8_t*)0x60000000223a = 0x0;
    *(uint8_t*)0x600000002239 = 0x0;
    *(uint8_t*)0x600000002238 = 0x0;
    *(uint8_t*)0x600000002237 = 0x0;
    *(uint8_t*)0x600000002236 = 0x0;
    *(uint8_t*)0x600000002235 = 0x0;
    *(uint8_t*)0x600000002234 = 0x0;
    *(uint8_t*)0x600000002233 = 0x0;
    *(uint8_t*)0x600000002232 = 0x0;
    *(uint8_t*)0x600000002231 = 0x0;
    *(uint128_t*)0x600000002230 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000224f = 0x0;
    *(uint8_t*)0x60000000224e = 0x0;
    *(uint8_t*)0x60000000224d = 0x0;
    *(uint8_t*)0x60000000224c = 0x0;
    *(uint8_t*)0x60000000224b = 0x0;
    *(uint8_t*)0x60000000224a = 0x0;
    *(uint8_t*)0x600000002249 = 0x0;
    *(uint8_t*)0x600000002248 = 0x0;
    *(uint8_t*)0x600000002247 = 0x0;
    *(uint8_t*)0x600000002246 = 0x0;
    *(uint8_t*)0x600000002245 = 0x0;
    *(uint8_t*)0x600000002244 = 0x0;
    *(uint8_t*)0x600000002243 = 0x0;
    *(uint8_t*)0x600000002242 = 0x0;
    *(uint8_t*)0x600000002241 = 0x0;
    *(uint128_t*)0x600000002240 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000225f = 0x0;
    *(uint8_t*)0x60000000225e = 0x0;
    *(uint8_t*)0x60000000225d = 0x0;
    *(uint8_t*)0x60000000225c = 0x0;
    *(uint8_t*)0x60000000225b = 0x0;
    *(uint8_t*)0x60000000225a = 0x0;
    *(uint8_t*)0x600000002259 = 0x0;
    *(uint8_t*)0x600000002258 = 0x0;
    *(uint8_t*)0x600000002257 = 0x0;
    *(uint8_t*)0x600000002256 = 0x0;
    *(uint8_t*)0x600000002255 = 0x0;
    *(uint8_t*)0x600000002254 = 0x0;
    *(uint8_t*)0x600000002253 = 0x0;
    *(uint8_t*)0x600000002252 = 0x0;
    *(uint8_t*)0x600000002251 = 0x0;
    *(uint128_t*)0x600000002250 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000226f = 0x0;
    *(uint8_t*)0x60000000226e = 0x0;
    *(uint8_t*)0x60000000226d = 0x0;
    *(uint8_t*)0x60000000226c = 0x0;
    *(uint8_t*)0x60000000226b = 0x0;
    *(uint8_t*)0x60000000226a = 0x0;
    *(uint8_t*)0x600000002269 = 0x0;
    *(uint8_t*)0x600000002268 = 0x0;
    *(uint8_t*)0x600000002267 = 0x0;
    *(uint8_t*)0x600000002266 = 0x0;
    *(uint8_t*)0x600000002265 = 0x0;
    *(uint8_t*)0x600000002264 = 0x0;
    *(uint8_t*)0x600000002263 = 0x0;
    *(uint8_t*)0x600000002262 = 0x0;
    *(uint8_t*)0x600000002261 = 0x0;
    *(uint128_t*)0x600000002260 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000227f = 0x0;
    *(uint8_t*)0x60000000227e = 0x0;
    *(uint8_t*)0x60000000227d = 0x0;
    *(uint8_t*)0x60000000227c = 0x0;
    *(uint8_t*)0x60000000227b = 0x0;
    *(uint8_t*)0x60000000227a = 0x0;
    *(uint8_t*)0x600000002279 = 0x0;
    *(uint8_t*)0x600000002278 = 0x0;
    *(uint8_t*)0x600000002277 = 0x0;
    *(uint8_t*)0x600000002276 = 0x0;
    *(uint8_t*)0x600000002275 = 0x0;
    *(uint8_t*)0x600000002274 = 0x0;
    *(uint8_t*)0x600000002273 = 0x0;
    *(uint8_t*)0x600000002272 = 0x0;
    *(uint8_t*)0x600000002271 = 0x0;
    *(uint128_t*)0x600000002270 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000228f = 0x0;
    *(uint8_t*)0x60000000228e = 0x0;
    *(uint8_t*)0x60000000228d = 0x0;
    *(uint8_t*)0x60000000228c = 0x0;
    *(uint8_t*)0x60000000228b = 0x0;
    *(uint8_t*)0x60000000228a = 0x0;
    *(uint8_t*)0x600000002289 = 0x0;
    *(uint8_t*)0x600000002288 = 0x0;
    *(uint8_t*)0x600000002287 = 0x0;
    *(uint8_t*)0x600000002286 = 0x0;
    *(uint8_t*)0x600000002285 = 0x0;
    *(uint8_t*)0x600000002284 = 0x0;
    *(uint8_t*)0x600000002283 = 0x0;
    *(uint8_t*)0x600000002282 = 0x0;
    *(uint8_t*)0x600000002281 = 0x0;
    *(uint128_t*)0x600000002280 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000229f = 0x0;
    *(uint8_t*)0x60000000229e = 0x0;
    *(uint8_t*)0x60000000229d = 0x0;
    *(uint8_t*)0x60000000229c = 0x0;
    *(uint8_t*)0x60000000229b = 0x0;
    *(uint8_t*)0x60000000229a = 0x0;
    *(uint8_t*)0x600000002299 = 0x0;
    *(uint8_t*)0x600000002298 = 0x0;
    *(uint8_t*)0x600000002297 = 0x0;
    *(uint8_t*)0x600000002296 = 0x0;
    *(uint8_t*)0x600000002295 = 0x0;
    *(uint8_t*)0x600000002294 = 0x0;
    *(uint8_t*)0x600000002293 = 0x0;
    *(uint8_t*)0x600000002292 = 0x0;
    *(uint8_t*)0x600000002291 = 0x0;
    *(uint128_t*)0x600000002290 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000022af = 0x0;
    *(uint8_t*)0x6000000022ae = 0x0;
    *(uint8_t*)0x6000000022ad = 0x0;
    *(uint8_t*)0x6000000022ac = 0x0;
    *(uint8_t*)0x6000000022ab = 0x0;
    *(uint8_t*)0x6000000022aa = 0x0;
    *(uint8_t*)0x6000000022a9 = 0x0;
    *(uint8_t*)0x6000000022a8 = 0x0;
    *(uint8_t*)0x6000000022a7 = 0x0;
    *(uint8_t*)0x6000000022a6 = 0x0;
    *(uint8_t*)0x6000000022a5 = 0x0;
    *(uint8_t*)0x6000000022a4 = 0x0;
    *(uint8_t*)0x6000000022a3 = 0x0;
    *(uint8_t*)0x6000000022a2 = 0x0;
    *(uint8_t*)0x6000000022a1 = 0x0;
    *(uint128_t*)0x6000000022a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t412;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000022bf = 0x0;
    *(uint8_t*)0x6000000022be = 0x0;
    *(uint8_t*)0x6000000022bd = 0x0;
    *(uint8_t*)0x6000000022bc = 0x0;
    *(uint8_t*)0x6000000022bb = 0x0;
    *(uint8_t*)0x6000000022ba = 0x0;
    *(uint8_t*)0x6000000022b9 = 0x0;
    *(uint8_t*)0x6000000022b8 = 0x0;
    *(uint8_t*)0x6000000022b7 = 0x0;
    *(uint8_t*)0x6000000022b6 = 0x0;
    *(uint8_t*)0x6000000022b5 = 0x0;
    *(uint8_t*)0x6000000022b4 = 0x0;
    *(uint8_t*)0x6000000022b3 = 0x0;
    *(uint8_t*)0x6000000022b2 = 0x0;
    *(uint8_t*)0x6000000022b1 = 0x0;
    *(uint128_t*)0x6000000022b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000022cf = 0x0;
    *(uint8_t*)0x6000000022ce = 0x0;
    *(uint8_t*)0x6000000022cd = 0x0;
    *(uint8_t*)0x6000000022cc = 0x0;
    *(uint8_t*)0x6000000022cb = 0x0;
    *(uint8_t*)0x6000000022ca = 0x0;
    *(uint8_t*)0x6000000022c9 = 0x0;
    *(uint8_t*)0x6000000022c8 = 0x0;
    *(uint8_t*)0x6000000022c7 = 0x0;
    *(uint8_t*)0x6000000022c6 = 0x0;
    *(uint8_t*)0x6000000022c5 = 0x0;
    *(uint8_t*)0x6000000022c4 = 0x0;
    *(uint8_t*)0x6000000022c3 = 0x0;
    *(uint8_t*)0x6000000022c2 = 0x0;
    *(uint8_t*)0x6000000022c1 = 0x0;
    *(uint128_t*)0x6000000022c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000022df = 0x0;
    *(uint8_t*)0x6000000022de = 0x0;
    *(uint8_t*)0x6000000022dd = 0x0;
    *(uint8_t*)0x6000000022dc = 0x0;
    *(uint8_t*)0x6000000022db = 0x0;
    *(uint8_t*)0x6000000022da = 0x0;
    *(uint8_t*)0x6000000022d9 = 0x0;
    *(uint8_t*)0x6000000022d8 = 0x0;
    *(uint8_t*)0x6000000022d7 = 0x0;
    *(uint8_t*)0x6000000022d6 = 0x0;
    *(uint8_t*)0x6000000022d5 = 0x0;
    *(uint8_t*)0x6000000022d4 = 0x0;
    *(uint8_t*)0x6000000022d3 = 0x0;
    *(uint8_t*)0x6000000022d2 = 0x0;
    *(uint8_t*)0x6000000022d1 = 0x0;
    *(uint128_t*)0x6000000022d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000022ef = 0x0;
    *(uint8_t*)0x6000000022ee = 0x0;
    *(uint8_t*)0x6000000022ed = 0x0;
    *(uint8_t*)0x6000000022ec = 0x0;
    *(uint8_t*)0x6000000022eb = 0x0;
    *(uint8_t*)0x6000000022ea = 0x0;
    *(uint8_t*)0x6000000022e9 = 0x0;
    *(uint8_t*)0x6000000022e8 = 0x0;
    *(uint8_t*)0x6000000022e7 = 0x0;
    *(uint8_t*)0x6000000022e6 = 0x0;
    *(uint8_t*)0x6000000022e5 = 0x0;
    *(uint8_t*)0x6000000022e4 = 0x0;
    *(uint8_t*)0x6000000022e3 = 0x0;
    *(uint8_t*)0x6000000022e2 = 0x0;
    *(uint8_t*)0x6000000022e1 = 0x0;
    *(uint128_t*)0x6000000022e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000022ff = 0x0;
    *(uint8_t*)0x6000000022fe = 0x0;
    *(uint8_t*)0x6000000022fd = 0x0;
    *(uint8_t*)0x6000000022fc = 0x0;
    *(uint8_t*)0x6000000022fb = 0x0;
    *(uint8_t*)0x6000000022fa = 0x0;
    *(uint8_t*)0x6000000022f9 = 0x0;
    *(uint8_t*)0x6000000022f8 = 0x0;
    *(uint8_t*)0x6000000022f7 = 0x0;
    *(uint8_t*)0x6000000022f6 = 0x0;
    *(uint8_t*)0x6000000022f5 = 0x0;
    *(uint8_t*)0x6000000022f4 = 0x0;
    *(uint8_t*)0x6000000022f3 = 0x0;
    *(uint8_t*)0x6000000022f2 = 0x0;
    *(uint8_t*)0x6000000022f1 = 0x0;
    *(uint128_t*)0x6000000022f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000230f = 0x0;
    *(uint8_t*)0x60000000230e = 0x0;
    *(uint8_t*)0x60000000230d = 0x0;
    *(uint8_t*)0x60000000230c = 0x0;
    *(uint8_t*)0x60000000230b = 0x0;
    *(uint8_t*)0x60000000230a = 0x0;
    *(uint8_t*)0x600000002309 = 0x0;
    *(uint8_t*)0x600000002308 = 0x0;
    *(uint8_t*)0x600000002307 = 0x0;
    *(uint8_t*)0x600000002306 = 0x0;
    *(uint8_t*)0x600000002305 = 0x0;
    *(uint8_t*)0x600000002304 = 0x0;
    *(uint8_t*)0x600000002303 = 0x0;
    *(uint8_t*)0x600000002302 = 0x0;
    *(uint8_t*)0x600000002301 = 0x0;
    *(uint128_t*)0x600000002300 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000231f = 0x0;
    *(uint8_t*)0x60000000231e = 0x0;
    *(uint8_t*)0x60000000231d = 0x0;
    *(uint8_t*)0x60000000231c = 0x0;
    *(uint8_t*)0x60000000231b = 0x0;
    *(uint8_t*)0x60000000231a = 0x0;
    *(uint8_t*)0x600000002319 = 0x0;
    *(uint8_t*)0x600000002318 = 0x0;
    *(uint8_t*)0x600000002317 = 0x0;
    *(uint8_t*)0x600000002316 = 0x0;
    *(uint8_t*)0x600000002315 = 0x0;
    *(uint8_t*)0x600000002314 = 0x0;
    *(uint8_t*)0x600000002313 = 0x0;
    *(uint8_t*)0x600000002312 = 0x0;
    *(uint8_t*)0x600000002311 = 0x0;
    *(uint128_t*)0x600000002310 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000232f = 0x0;
    *(uint8_t*)0x60000000232e = 0x0;
    *(uint8_t*)0x60000000232d = 0x0;
    *(uint8_t*)0x60000000232c = 0x0;
    *(uint8_t*)0x60000000232b = 0x0;
    *(uint8_t*)0x60000000232a = 0x0;
    *(uint8_t*)0x600000002329 = 0x0;
    *(uint8_t*)0x600000002328 = 0x0;
    *(uint8_t*)0x600000002327 = 0x0;
    *(uint8_t*)0x600000002326 = 0x0;
    *(uint8_t*)0x600000002325 = 0x0;
    *(uint8_t*)0x600000002324 = 0x0;
    *(uint8_t*)0x600000002323 = 0x0;
    *(uint8_t*)0x600000002322 = 0x0;
    *(uint8_t*)0x600000002321 = 0x0;
    *(uint128_t*)0x600000002320 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t415;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000233f = 0x0;
    *(uint8_t*)0x60000000233e = 0x0;
    *(uint8_t*)0x60000000233d = 0x0;
    *(uint8_t*)0x60000000233c = 0x0;
    *(uint8_t*)0x60000000233b = 0x0;
    *(uint8_t*)0x60000000233a = 0x0;
    *(uint8_t*)0x600000002339 = 0x0;
    *(uint8_t*)0x600000002338 = 0x0;
    *(uint8_t*)0x600000002337 = 0x0;
    *(uint8_t*)0x600000002336 = 0x0;
    *(uint8_t*)0x600000002335 = 0x0;
    *(uint8_t*)0x600000002334 = 0x0;
    *(uint8_t*)0x600000002333 = 0x0;
    *(uint8_t*)0x600000002332 = 0x0;
    *(uint8_t*)0x600000002331 = 0x0;
    *(uint128_t*)0x600000002330 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000234f = 0x0;
    *(uint8_t*)0x60000000234e = 0x0;
    *(uint8_t*)0x60000000234d = 0x0;
    *(uint8_t*)0x60000000234c = 0x0;
    *(uint8_t*)0x60000000234b = 0x0;
    *(uint8_t*)0x60000000234a = 0x0;
    *(uint8_t*)0x600000002349 = 0x0;
    *(uint8_t*)0x600000002348 = 0x0;
    *(uint8_t*)0x600000002347 = 0x0;
    *(uint8_t*)0x600000002346 = 0x0;
    *(uint8_t*)0x600000002345 = 0x0;
    *(uint8_t*)0x600000002344 = 0x0;
    *(uint8_t*)0x600000002343 = 0x0;
    *(uint8_t*)0x600000002342 = 0x0;
    *(uint8_t*)0x600000002341 = 0x0;
    *(uint128_t*)0x600000002340 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000235f = 0x0;
    *(uint8_t*)0x60000000235e = 0x0;
    *(uint8_t*)0x60000000235d = 0x0;
    *(uint8_t*)0x60000000235c = 0x0;
    *(uint8_t*)0x60000000235b = 0x0;
    *(uint8_t*)0x60000000235a = 0x0;
    *(uint8_t*)0x600000002359 = 0x0;
    *(uint8_t*)0x600000002358 = 0x0;
    *(uint8_t*)0x600000002357 = 0x0;
    *(uint8_t*)0x600000002356 = 0x0;
    *(uint8_t*)0x600000002355 = 0x0;
    *(uint8_t*)0x600000002354 = 0x0;
    *(uint8_t*)0x600000002353 = 0x0;
    *(uint8_t*)0x600000002352 = 0x0;
    *(uint8_t*)0x600000002351 = 0x0;
    *(uint128_t*)0x600000002350 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000236f = 0x0;
    *(uint8_t*)0x60000000236e = 0x0;
    *(uint8_t*)0x60000000236d = 0x0;
    *(uint8_t*)0x60000000236c = 0x0;
    *(uint8_t*)0x60000000236b = 0x0;
    *(uint8_t*)0x60000000236a = 0x0;
    *(uint8_t*)0x600000002369 = 0x0;
    *(uint8_t*)0x600000002368 = 0x0;
    *(uint8_t*)0x600000002367 = 0x0;
    *(uint8_t*)0x600000002366 = 0x0;
    *(uint8_t*)0x600000002365 = 0x0;
    *(uint8_t*)0x600000002364 = 0x0;
    *(uint8_t*)0x600000002363 = 0x0;
    *(uint8_t*)0x600000002362 = 0x0;
    *(uint8_t*)0x600000002361 = 0x0;
    *(uint128_t*)0x600000002360 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000237f = 0x0;
    *(uint8_t*)0x60000000237e = 0x0;
    *(uint8_t*)0x60000000237d = 0x0;
    *(uint8_t*)0x60000000237c = 0x0;
    *(uint8_t*)0x60000000237b = 0x0;
    *(uint8_t*)0x60000000237a = 0x0;
    *(uint8_t*)0x600000002379 = 0x0;
    *(uint8_t*)0x600000002378 = 0x0;
    *(uint8_t*)0x600000002377 = 0x0;
    *(uint8_t*)0x600000002376 = 0x0;
    *(uint8_t*)0x600000002375 = 0x0;
    *(uint8_t*)0x600000002374 = 0x0;
    *(uint8_t*)0x600000002373 = 0x0;
    *(uint8_t*)0x600000002372 = 0x0;
    *(uint8_t*)0x600000002371 = 0x0;
    *(uint128_t*)0x600000002370 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000238f = 0x0;
    *(uint8_t*)0x60000000238e = 0x0;
    *(uint8_t*)0x60000000238d = 0x0;
    *(uint8_t*)0x60000000238c = 0x0;
    *(uint8_t*)0x60000000238b = 0x0;
    *(uint8_t*)0x60000000238a = 0x0;
    *(uint8_t*)0x600000002389 = 0x0;
    *(uint8_t*)0x600000002388 = 0x0;
    *(uint8_t*)0x600000002387 = 0x0;
    *(uint8_t*)0x600000002386 = 0x0;
    *(uint8_t*)0x600000002385 = 0x0;
    *(uint8_t*)0x600000002384 = 0x0;
    *(uint8_t*)0x600000002383 = 0x0;
    *(uint8_t*)0x600000002382 = 0x0;
    *(uint8_t*)0x600000002381 = 0x0;
    *(uint128_t*)0x600000002380 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000239f = 0x0;
    *(uint8_t*)0x60000000239e = 0x0;
    *(uint8_t*)0x60000000239d = 0x0;
    *(uint8_t*)0x60000000239c = 0x0;
    *(uint8_t*)0x60000000239b = 0x0;
    *(uint8_t*)0x60000000239a = 0x0;
    *(uint8_t*)0x600000002399 = 0x0;
    *(uint8_t*)0x600000002398 = 0x0;
    *(uint8_t*)0x600000002397 = 0x0;
    *(uint8_t*)0x600000002396 = 0x0;
    *(uint8_t*)0x600000002395 = 0x0;
    *(uint8_t*)0x600000002394 = 0x0;
    *(uint8_t*)0x600000002393 = 0x0;
    *(uint8_t*)0x600000002392 = 0x0;
    *(uint8_t*)0x600000002391 = 0x0;
    *(uint128_t*)0x600000002390 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000023af = 0x0;
    *(uint8_t*)0x6000000023ae = 0x0;
    *(uint8_t*)0x6000000023ad = 0x0;
    *(uint8_t*)0x6000000023ac = 0x0;
    *(uint8_t*)0x6000000023ab = 0x0;
    *(uint8_t*)0x6000000023aa = 0x0;
    *(uint8_t*)0x6000000023a9 = 0x0;
    *(uint8_t*)0x6000000023a8 = 0x0;
    *(uint8_t*)0x6000000023a7 = 0x0;
    *(uint8_t*)0x6000000023a6 = 0x0;
    *(uint8_t*)0x6000000023a5 = 0x0;
    *(uint8_t*)0x6000000023a4 = 0x0;
    *(uint8_t*)0x6000000023a3 = 0x0;
    *(uint8_t*)0x6000000023a2 = 0x0;
    *(uint8_t*)0x6000000023a1 = 0x0;
    *(uint128_t*)0x6000000023a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t418;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000023bf = 0x0;
    *(uint8_t*)0x6000000023be = 0x0;
    *(uint8_t*)0x6000000023bd = 0x0;
    *(uint8_t*)0x6000000023bc = 0x0;
    *(uint8_t*)0x6000000023bb = 0x0;
    *(uint8_t*)0x6000000023ba = 0x0;
    *(uint8_t*)0x6000000023b9 = 0x0;
    *(uint8_t*)0x6000000023b8 = 0x0;
    *(uint8_t*)0x6000000023b7 = 0x0;
    *(uint8_t*)0x6000000023b6 = 0x0;
    *(uint8_t*)0x6000000023b5 = 0x0;
    *(uint8_t*)0x6000000023b4 = 0x0;
    *(uint8_t*)0x6000000023b3 = 0x0;
    *(uint8_t*)0x6000000023b2 = 0x0;
    *(uint8_t*)0x6000000023b1 = 0x0;
    *(uint128_t*)0x6000000023b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000023cf = 0x0;
    *(uint8_t*)0x6000000023ce = 0x0;
    *(uint8_t*)0x6000000023cd = 0x0;
    *(uint8_t*)0x6000000023cc = 0x0;
    *(uint8_t*)0x6000000023cb = 0x0;
    *(uint8_t*)0x6000000023ca = 0x0;
    *(uint8_t*)0x6000000023c9 = 0x0;
    *(uint8_t*)0x6000000023c8 = 0x0;
    *(uint8_t*)0x6000000023c7 = 0x0;
    *(uint8_t*)0x6000000023c6 = 0x0;
    *(uint8_t*)0x6000000023c5 = 0x0;
    *(uint8_t*)0x6000000023c4 = 0x0;
    *(uint8_t*)0x6000000023c3 = 0x0;
    *(uint8_t*)0x6000000023c2 = 0x0;
    *(uint8_t*)0x6000000023c1 = 0x0;
    *(uint128_t*)0x6000000023c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000023df = 0x0;
    *(uint8_t*)0x6000000023de = 0x0;
    *(uint8_t*)0x6000000023dd = 0x0;
    *(uint8_t*)0x6000000023dc = 0x0;
    *(uint8_t*)0x6000000023db = 0x0;
    *(uint8_t*)0x6000000023da = 0x0;
    *(uint8_t*)0x6000000023d9 = 0x0;
    *(uint8_t*)0x6000000023d8 = 0x0;
    *(uint8_t*)0x6000000023d7 = 0x0;
    *(uint8_t*)0x6000000023d6 = 0x0;
    *(uint8_t*)0x6000000023d5 = 0x0;
    *(uint8_t*)0x6000000023d4 = 0x0;
    *(uint8_t*)0x6000000023d3 = 0x0;
    *(uint8_t*)0x6000000023d2 = 0x0;
    *(uint8_t*)0x6000000023d1 = 0x0;
    *(uint128_t*)0x6000000023d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000023ef = 0x0;
    *(uint8_t*)0x6000000023ee = 0x0;
    *(uint8_t*)0x6000000023ed = 0x0;
    *(uint8_t*)0x6000000023ec = 0x0;
    *(uint8_t*)0x6000000023eb = 0x0;
    *(uint8_t*)0x6000000023ea = 0x0;
    *(uint8_t*)0x6000000023e9 = 0x0;
    *(uint8_t*)0x6000000023e8 = 0x0;
    *(uint8_t*)0x6000000023e7 = 0x0;
    *(uint8_t*)0x6000000023e6 = 0x0;
    *(uint8_t*)0x6000000023e5 = 0x0;
    *(uint8_t*)0x6000000023e4 = 0x0;
    *(uint8_t*)0x6000000023e3 = 0x0;
    *(uint8_t*)0x6000000023e2 = 0x0;
    *(uint8_t*)0x6000000023e1 = 0x0;
    *(uint128_t*)0x6000000023e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000023ff = 0x0;
    *(uint8_t*)0x6000000023fe = 0x0;
    *(uint8_t*)0x6000000023fd = 0x0;
    *(uint8_t*)0x6000000023fc = 0x0;
    *(uint8_t*)0x6000000023fb = 0x0;
    *(uint8_t*)0x6000000023fa = 0x0;
    *(uint8_t*)0x6000000023f9 = 0x0;
    *(uint8_t*)0x6000000023f8 = 0x0;
    *(uint8_t*)0x6000000023f7 = 0x0;
    *(uint8_t*)0x6000000023f6 = 0x0;
    *(uint8_t*)0x6000000023f5 = 0x0;
    *(uint8_t*)0x6000000023f4 = 0x0;
    *(uint8_t*)0x6000000023f3 = 0x0;
    *(uint8_t*)0x6000000023f2 = 0x0;
    *(uint8_t*)0x6000000023f1 = 0x0;
    *(uint128_t*)0x6000000023f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000240f = 0x0;
    *(uint8_t*)0x60000000240e = 0x0;
    *(uint8_t*)0x60000000240d = 0x0;
    *(uint8_t*)0x60000000240c = 0x0;
    *(uint8_t*)0x60000000240b = 0x0;
    *(uint8_t*)0x60000000240a = 0x0;
    *(uint8_t*)0x600000002409 = 0x0;
    *(uint8_t*)0x600000002408 = 0x0;
    *(uint8_t*)0x600000002407 = 0x0;
    *(uint8_t*)0x600000002406 = 0x0;
    *(uint8_t*)0x600000002405 = 0x0;
    *(uint8_t*)0x600000002404 = 0x0;
    *(uint8_t*)0x600000002403 = 0x0;
    *(uint8_t*)0x600000002402 = 0x0;
    *(uint8_t*)0x600000002401 = 0x0;
    *(uint128_t*)0x600000002400 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000241f = 0x0;
    *(uint8_t*)0x60000000241e = 0x0;
    *(uint8_t*)0x60000000241d = 0x0;
    *(uint8_t*)0x60000000241c = 0x0;
    *(uint8_t*)0x60000000241b = 0x0;
    *(uint8_t*)0x60000000241a = 0x0;
    *(uint8_t*)0x600000002419 = 0x0;
    *(uint8_t*)0x600000002418 = 0x0;
    *(uint8_t*)0x600000002417 = 0x0;
    *(uint8_t*)0x600000002416 = 0x0;
    *(uint8_t*)0x600000002415 = 0x0;
    *(uint8_t*)0x600000002414 = 0x0;
    *(uint8_t*)0x600000002413 = 0x0;
    *(uint8_t*)0x600000002412 = 0x0;
    *(uint8_t*)0x600000002411 = 0x0;
    *(uint128_t*)0x600000002410 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000242f = 0x0;
    *(uint8_t*)0x60000000242e = 0x0;
    *(uint8_t*)0x60000000242d = 0x0;
    *(uint8_t*)0x60000000242c = 0x0;
    *(uint8_t*)0x60000000242b = 0x0;
    *(uint8_t*)0x60000000242a = 0x0;
    *(uint8_t*)0x600000002429 = 0x0;
    *(uint8_t*)0x600000002428 = 0x0;
    *(uint8_t*)0x600000002427 = 0x0;
    *(uint8_t*)0x600000002426 = 0x0;
    *(uint8_t*)0x600000002425 = 0x0;
    *(uint8_t*)0x600000002424 = 0x0;
    *(uint8_t*)0x600000002423 = 0x0;
    *(uint8_t*)0x600000002422 = 0x0;
    *(uint8_t*)0x600000002421 = 0x0;
    *(uint128_t*)0x600000002420 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t421;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000243f = 0x0;
    *(uint8_t*)0x60000000243e = 0x0;
    *(uint8_t*)0x60000000243d = 0x0;
    *(uint8_t*)0x60000000243c = 0x0;
    *(uint8_t*)0x60000000243b = 0x0;
    *(uint8_t*)0x60000000243a = 0x0;
    *(uint8_t*)0x600000002439 = 0x0;
    *(uint8_t*)0x600000002438 = 0x0;
    *(uint8_t*)0x600000002437 = 0x0;
    *(uint8_t*)0x600000002436 = 0x0;
    *(uint8_t*)0x600000002435 = 0x0;
    *(uint8_t*)0x600000002434 = 0x0;
    *(uint8_t*)0x600000002433 = 0x0;
    *(uint8_t*)0x600000002432 = 0x0;
    *(uint8_t*)0x600000002431 = 0x0;
    *(uint128_t*)0x600000002430 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000244f = 0x0;
    *(uint8_t*)0x60000000244e = 0x0;
    *(uint8_t*)0x60000000244d = 0x0;
    *(uint8_t*)0x60000000244c = 0x0;
    *(uint8_t*)0x60000000244b = 0x0;
    *(uint8_t*)0x60000000244a = 0x0;
    *(uint8_t*)0x600000002449 = 0x0;
    *(uint8_t*)0x600000002448 = 0x0;
    *(uint8_t*)0x600000002447 = 0x0;
    *(uint8_t*)0x600000002446 = 0x0;
    *(uint8_t*)0x600000002445 = 0x0;
    *(uint8_t*)0x600000002444 = 0x0;
    *(uint8_t*)0x600000002443 = 0x0;
    *(uint8_t*)0x600000002442 = 0x0;
    *(uint8_t*)0x600000002441 = 0x0;
    *(uint128_t*)0x600000002440 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000245f = 0x0;
    *(uint8_t*)0x60000000245e = 0x0;
    *(uint8_t*)0x60000000245d = 0x0;
    *(uint8_t*)0x60000000245c = 0x0;
    *(uint8_t*)0x60000000245b = 0x0;
    *(uint8_t*)0x60000000245a = 0x0;
    *(uint8_t*)0x600000002459 = 0x0;
    *(uint8_t*)0x600000002458 = 0x0;
    *(uint8_t*)0x600000002457 = 0x0;
    *(uint8_t*)0x600000002456 = 0x0;
    *(uint8_t*)0x600000002455 = 0x0;
    *(uint8_t*)0x600000002454 = 0x0;
    *(uint8_t*)0x600000002453 = 0x0;
    *(uint8_t*)0x600000002452 = 0x0;
    *(uint8_t*)0x600000002451 = 0x0;
    *(uint128_t*)0x600000002450 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000246f = 0x0;
    *(uint8_t*)0x60000000246e = 0x0;
    *(uint8_t*)0x60000000246d = 0x0;
    *(uint8_t*)0x60000000246c = 0x0;
    *(uint8_t*)0x60000000246b = 0x0;
    *(uint8_t*)0x60000000246a = 0x0;
    *(uint8_t*)0x600000002469 = 0x0;
    *(uint8_t*)0x600000002468 = 0x0;
    *(uint8_t*)0x600000002467 = 0x0;
    *(uint8_t*)0x600000002466 = 0x0;
    *(uint8_t*)0x600000002465 = 0x0;
    *(uint8_t*)0x600000002464 = 0x0;
    *(uint8_t*)0x600000002463 = 0x0;
    *(uint8_t*)0x600000002462 = 0x0;
    *(uint8_t*)0x600000002461 = 0x0;
    *(uint128_t*)0x600000002460 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000247f = 0x0;
    *(uint8_t*)0x60000000247e = 0x0;
    *(uint8_t*)0x60000000247d = 0x0;
    *(uint8_t*)0x60000000247c = 0x0;
    *(uint8_t*)0x60000000247b = 0x0;
    *(uint8_t*)0x60000000247a = 0x0;
    *(uint8_t*)0x600000002479 = 0x0;
    *(uint8_t*)0x600000002478 = 0x0;
    *(uint8_t*)0x600000002477 = 0x0;
    *(uint8_t*)0x600000002476 = 0x0;
    *(uint8_t*)0x600000002475 = 0x0;
    *(uint8_t*)0x600000002474 = 0x0;
    *(uint8_t*)0x600000002473 = 0x0;
    *(uint8_t*)0x600000002472 = 0x0;
    *(uint8_t*)0x600000002471 = 0x0;
    *(uint128_t*)0x600000002470 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000248f = 0x0;
    *(uint8_t*)0x60000000248e = 0x0;
    *(uint8_t*)0x60000000248d = 0x0;
    *(uint8_t*)0x60000000248c = 0x0;
    *(uint8_t*)0x60000000248b = 0x0;
    *(uint8_t*)0x60000000248a = 0x0;
    *(uint8_t*)0x600000002489 = 0x0;
    *(uint8_t*)0x600000002488 = 0x0;
    *(uint8_t*)0x600000002487 = 0x0;
    *(uint8_t*)0x600000002486 = 0x0;
    *(uint8_t*)0x600000002485 = 0x0;
    *(uint8_t*)0x600000002484 = 0x0;
    *(uint8_t*)0x600000002483 = 0x0;
    *(uint8_t*)0x600000002482 = 0x0;
    *(uint8_t*)0x600000002481 = 0x0;
    *(uint128_t*)0x600000002480 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000249f = 0x0;
    *(uint8_t*)0x60000000249e = 0x0;
    *(uint8_t*)0x60000000249d = 0x0;
    *(uint8_t*)0x60000000249c = 0x0;
    *(uint8_t*)0x60000000249b = 0x0;
    *(uint8_t*)0x60000000249a = 0x0;
    *(uint8_t*)0x600000002499 = 0x0;
    *(uint8_t*)0x600000002498 = 0x0;
    *(uint8_t*)0x600000002497 = 0x0;
    *(uint8_t*)0x600000002496 = 0x0;
    *(uint8_t*)0x600000002495 = 0x0;
    *(uint8_t*)0x600000002494 = 0x0;
    *(uint8_t*)0x600000002493 = 0x0;
    *(uint8_t*)0x600000002492 = 0x0;
    *(uint8_t*)0x600000002491 = 0x0;
    *(uint128_t*)0x600000002490 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000024af = 0x0;
    *(uint8_t*)0x6000000024ae = 0x0;
    *(uint8_t*)0x6000000024ad = 0x0;
    *(uint8_t*)0x6000000024ac = 0x0;
    *(uint8_t*)0x6000000024ab = 0x0;
    *(uint8_t*)0x6000000024aa = 0x0;
    *(uint8_t*)0x6000000024a9 = 0x0;
    *(uint8_t*)0x6000000024a8 = 0x0;
    *(uint8_t*)0x6000000024a7 = 0x0;
    *(uint8_t*)0x6000000024a6 = 0x0;
    *(uint8_t*)0x6000000024a5 = 0x0;
    *(uint8_t*)0x6000000024a4 = 0x0;
    *(uint8_t*)0x6000000024a3 = 0x0;
    *(uint8_t*)0x6000000024a2 = 0x0;
    *(uint8_t*)0x6000000024a1 = 0x0;
    *(uint128_t*)0x6000000024a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t424;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000024bf = 0x0;
    *(uint8_t*)0x6000000024be = 0x0;
    *(uint8_t*)0x6000000024bd = 0x0;
    *(uint8_t*)0x6000000024bc = 0x0;
    *(uint8_t*)0x6000000024bb = 0x0;
    *(uint8_t*)0x6000000024ba = 0x0;
    *(uint8_t*)0x6000000024b9 = 0x0;
    *(uint8_t*)0x6000000024b8 = 0x0;
    *(uint8_t*)0x6000000024b7 = 0x0;
    *(uint8_t*)0x6000000024b6 = 0x0;
    *(uint8_t*)0x6000000024b5 = 0x0;
    *(uint8_t*)0x6000000024b4 = 0x0;
    *(uint8_t*)0x6000000024b3 = 0x0;
    *(uint8_t*)0x6000000024b2 = 0x0;
    *(uint8_t*)0x6000000024b1 = 0x0;
    *(uint128_t*)0x6000000024b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000024cf = 0x0;
    *(uint8_t*)0x6000000024ce = 0x0;
    *(uint8_t*)0x6000000024cd = 0x0;
    *(uint8_t*)0x6000000024cc = 0x0;
    *(uint8_t*)0x6000000024cb = 0x0;
    *(uint8_t*)0x6000000024ca = 0x0;
    *(uint8_t*)0x6000000024c9 = 0x0;
    *(uint8_t*)0x6000000024c8 = 0x0;
    *(uint8_t*)0x6000000024c7 = 0x0;
    *(uint8_t*)0x6000000024c6 = 0x0;
    *(uint8_t*)0x6000000024c5 = 0x0;
    *(uint8_t*)0x6000000024c4 = 0x0;
    *(uint8_t*)0x6000000024c3 = 0x0;
    *(uint8_t*)0x6000000024c2 = 0x0;
    *(uint8_t*)0x6000000024c1 = 0x0;
    *(uint128_t*)0x6000000024c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000024df = 0x0;
    *(uint8_t*)0x6000000024de = 0x0;
    *(uint8_t*)0x6000000024dd = 0x0;
    *(uint8_t*)0x6000000024dc = 0x0;
    *(uint8_t*)0x6000000024db = 0x0;
    *(uint8_t*)0x6000000024da = 0x0;
    *(uint8_t*)0x6000000024d9 = 0x0;
    *(uint8_t*)0x6000000024d8 = 0x0;
    *(uint8_t*)0x6000000024d7 = 0x0;
    *(uint8_t*)0x6000000024d6 = 0x0;
    *(uint8_t*)0x6000000024d5 = 0x0;
    *(uint8_t*)0x6000000024d4 = 0x0;
    *(uint8_t*)0x6000000024d3 = 0x0;
    *(uint8_t*)0x6000000024d2 = 0x0;
    *(uint8_t*)0x6000000024d1 = 0x0;
    *(uint128_t*)0x6000000024d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000024ef = 0x0;
    *(uint8_t*)0x6000000024ee = 0x0;
    *(uint8_t*)0x6000000024ed = 0x0;
    *(uint8_t*)0x6000000024ec = 0x0;
    *(uint8_t*)0x6000000024eb = 0x0;
    *(uint8_t*)0x6000000024ea = 0x0;
    *(uint8_t*)0x6000000024e9 = 0x0;
    *(uint8_t*)0x6000000024e8 = 0x0;
    *(uint8_t*)0x6000000024e7 = 0x0;
    *(uint8_t*)0x6000000024e6 = 0x0;
    *(uint8_t*)0x6000000024e5 = 0x0;
    *(uint8_t*)0x6000000024e4 = 0x0;
    *(uint8_t*)0x6000000024e3 = 0x0;
    *(uint8_t*)0x6000000024e2 = 0x0;
    *(uint8_t*)0x6000000024e1 = 0x0;
    *(uint128_t*)0x6000000024e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000024ff = 0x0;
    *(uint8_t*)0x6000000024fe = 0x0;
    *(uint8_t*)0x6000000024fd = 0x0;
    *(uint8_t*)0x6000000024fc = 0x0;
    *(uint8_t*)0x6000000024fb = 0x0;
    *(uint8_t*)0x6000000024fa = 0x0;
    *(uint8_t*)0x6000000024f9 = 0x0;
    *(uint8_t*)0x6000000024f8 = 0x0;
    *(uint8_t*)0x6000000024f7 = 0x0;
    *(uint8_t*)0x6000000024f6 = 0x0;
    *(uint8_t*)0x6000000024f5 = 0x0;
    *(uint8_t*)0x6000000024f4 = 0x0;
    *(uint8_t*)0x6000000024f3 = 0x0;
    *(uint8_t*)0x6000000024f2 = 0x0;
    *(uint8_t*)0x6000000024f1 = 0x0;
    *(uint128_t*)0x6000000024f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000250f = 0x0;
    *(uint8_t*)0x60000000250e = 0x0;
    *(uint8_t*)0x60000000250d = 0x0;
    *(uint8_t*)0x60000000250c = 0x0;
    *(uint8_t*)0x60000000250b = 0x0;
    *(uint8_t*)0x60000000250a = 0x0;
    *(uint8_t*)0x600000002509 = 0x0;
    *(uint8_t*)0x600000002508 = 0x0;
    *(uint8_t*)0x600000002507 = 0x0;
    *(uint8_t*)0x600000002506 = 0x0;
    *(uint8_t*)0x600000002505 = 0x0;
    *(uint8_t*)0x600000002504 = 0x0;
    *(uint8_t*)0x600000002503 = 0x0;
    *(uint8_t*)0x600000002502 = 0x0;
    *(uint8_t*)0x600000002501 = 0x0;
    *(uint128_t*)0x600000002500 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000251f = 0x0;
    *(uint8_t*)0x60000000251e = 0x0;
    *(uint8_t*)0x60000000251d = 0x0;
    *(uint8_t*)0x60000000251c = 0x0;
    *(uint8_t*)0x60000000251b = 0x0;
    *(uint8_t*)0x60000000251a = 0x0;
    *(uint8_t*)0x600000002519 = 0x0;
    *(uint8_t*)0x600000002518 = 0x0;
    *(uint8_t*)0x600000002517 = 0x0;
    *(uint8_t*)0x600000002516 = 0x0;
    *(uint8_t*)0x600000002515 = 0x0;
    *(uint8_t*)0x600000002514 = 0x0;
    *(uint8_t*)0x600000002513 = 0x0;
    *(uint8_t*)0x600000002512 = 0x0;
    *(uint8_t*)0x600000002511 = 0x0;
    *(uint128_t*)0x600000002510 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000252f = 0x0;
    *(uint8_t*)0x60000000252e = 0x0;
    *(uint8_t*)0x60000000252d = 0x0;
    *(uint8_t*)0x60000000252c = 0x0;
    *(uint8_t*)0x60000000252b = 0x0;
    *(uint8_t*)0x60000000252a = 0x0;
    *(uint8_t*)0x600000002529 = 0x0;
    *(uint8_t*)0x600000002528 = 0x0;
    *(uint8_t*)0x600000002527 = 0x0;
    *(uint8_t*)0x600000002526 = 0x0;
    *(uint8_t*)0x600000002525 = 0x0;
    *(uint8_t*)0x600000002524 = 0x0;
    *(uint8_t*)0x600000002523 = 0x0;
    *(uint8_t*)0x600000002522 = 0x0;
    *(uint8_t*)0x600000002521 = 0x0;
    *(uint128_t*)0x600000002520 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t427;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000253f = 0x0;
    *(uint8_t*)0x60000000253e = 0x0;
    *(uint8_t*)0x60000000253d = 0x0;
    *(uint8_t*)0x60000000253c = 0x0;
    *(uint8_t*)0x60000000253b = 0x0;
    *(uint8_t*)0x60000000253a = 0x0;
    *(uint8_t*)0x600000002539 = 0x0;
    *(uint8_t*)0x600000002538 = 0x0;
    *(uint8_t*)0x600000002537 = 0x0;
    *(uint8_t*)0x600000002536 = 0x0;
    *(uint8_t*)0x600000002535 = 0x0;
    *(uint8_t*)0x600000002534 = 0x0;
    *(uint8_t*)0x600000002533 = 0x0;
    *(uint8_t*)0x600000002532 = 0x0;
    *(uint8_t*)0x600000002531 = 0x0;
    *(uint128_t*)0x600000002530 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000254f = 0x0;
    *(uint8_t*)0x60000000254e = 0x0;
    *(uint8_t*)0x60000000254d = 0x0;
    *(uint8_t*)0x60000000254c = 0x0;
    *(uint8_t*)0x60000000254b = 0x0;
    *(uint8_t*)0x60000000254a = 0x0;
    *(uint8_t*)0x600000002549 = 0x0;
    *(uint8_t*)0x600000002548 = 0x0;
    *(uint8_t*)0x600000002547 = 0x0;
    *(uint8_t*)0x600000002546 = 0x0;
    *(uint8_t*)0x600000002545 = 0x0;
    *(uint8_t*)0x600000002544 = 0x0;
    *(uint8_t*)0x600000002543 = 0x0;
    *(uint8_t*)0x600000002542 = 0x0;
    *(uint8_t*)0x600000002541 = 0x0;
    *(uint128_t*)0x600000002540 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000255f = 0x0;
    *(uint8_t*)0x60000000255e = 0x0;
    *(uint8_t*)0x60000000255d = 0x0;
    *(uint8_t*)0x60000000255c = 0x0;
    *(uint8_t*)0x60000000255b = 0x0;
    *(uint8_t*)0x60000000255a = 0x0;
    *(uint8_t*)0x600000002559 = 0x0;
    *(uint8_t*)0x600000002558 = 0x0;
    *(uint8_t*)0x600000002557 = 0x0;
    *(uint8_t*)0x600000002556 = 0x0;
    *(uint8_t*)0x600000002555 = 0x0;
    *(uint8_t*)0x600000002554 = 0x0;
    *(uint8_t*)0x600000002553 = 0x0;
    *(uint8_t*)0x600000002552 = 0x0;
    *(uint8_t*)0x600000002551 = 0x0;
    *(uint128_t*)0x600000002550 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000256f = 0x0;
    *(uint8_t*)0x60000000256e = 0x0;
    *(uint8_t*)0x60000000256d = 0x0;
    *(uint8_t*)0x60000000256c = 0x0;
    *(uint8_t*)0x60000000256b = 0x0;
    *(uint8_t*)0x60000000256a = 0x0;
    *(uint8_t*)0x600000002569 = 0x0;
    *(uint8_t*)0x600000002568 = 0x0;
    *(uint8_t*)0x600000002567 = 0x0;
    *(uint8_t*)0x600000002566 = 0x0;
    *(uint8_t*)0x600000002565 = 0x0;
    *(uint8_t*)0x600000002564 = 0x0;
    *(uint8_t*)0x600000002563 = 0x0;
    *(uint8_t*)0x600000002562 = 0x0;
    *(uint8_t*)0x600000002561 = 0x0;
    *(uint128_t*)0x600000002560 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000257f = 0x0;
    *(uint8_t*)0x60000000257e = 0x0;
    *(uint8_t*)0x60000000257d = 0x0;
    *(uint8_t*)0x60000000257c = 0x0;
    *(uint8_t*)0x60000000257b = 0x0;
    *(uint8_t*)0x60000000257a = 0x0;
    *(uint8_t*)0x600000002579 = 0x0;
    *(uint8_t*)0x600000002578 = 0x0;
    *(uint8_t*)0x600000002577 = 0x0;
    *(uint8_t*)0x600000002576 = 0x0;
    *(uint8_t*)0x600000002575 = 0x0;
    *(uint8_t*)0x600000002574 = 0x0;
    *(uint8_t*)0x600000002573 = 0x0;
    *(uint8_t*)0x600000002572 = 0x0;
    *(uint8_t*)0x600000002571 = 0x0;
    *(uint128_t*)0x600000002570 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000258f = 0x0;
    *(uint8_t*)0x60000000258e = 0x0;
    *(uint8_t*)0x60000000258d = 0x0;
    *(uint8_t*)0x60000000258c = 0x0;
    *(uint8_t*)0x60000000258b = 0x0;
    *(uint8_t*)0x60000000258a = 0x0;
    *(uint8_t*)0x600000002589 = 0x0;
    *(uint8_t*)0x600000002588 = 0x0;
    *(uint8_t*)0x600000002587 = 0x0;
    *(uint8_t*)0x600000002586 = 0x0;
    *(uint8_t*)0x600000002585 = 0x0;
    *(uint8_t*)0x600000002584 = 0x0;
    *(uint8_t*)0x600000002583 = 0x0;
    *(uint8_t*)0x600000002582 = 0x0;
    *(uint8_t*)0x600000002581 = 0x0;
    *(uint128_t*)0x600000002580 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000259f = 0x0;
    *(uint8_t*)0x60000000259e = 0x0;
    *(uint8_t*)0x60000000259d = 0x0;
    *(uint8_t*)0x60000000259c = 0x0;
    *(uint8_t*)0x60000000259b = 0x0;
    *(uint8_t*)0x60000000259a = 0x0;
    *(uint8_t*)0x600000002599 = 0x0;
    *(uint8_t*)0x600000002598 = 0x0;
    *(uint8_t*)0x600000002597 = 0x0;
    *(uint8_t*)0x600000002596 = 0x0;
    *(uint8_t*)0x600000002595 = 0x0;
    *(uint8_t*)0x600000002594 = 0x0;
    *(uint8_t*)0x600000002593 = 0x0;
    *(uint8_t*)0x600000002592 = 0x0;
    *(uint8_t*)0x600000002591 = 0x0;
    *(uint128_t*)0x600000002590 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000025af = 0x0;
    *(uint8_t*)0x6000000025ae = 0x0;
    *(uint8_t*)0x6000000025ad = 0x0;
    *(uint8_t*)0x6000000025ac = 0x0;
    *(uint8_t*)0x6000000025ab = 0x0;
    *(uint8_t*)0x6000000025aa = 0x0;
    *(uint8_t*)0x6000000025a9 = 0x0;
    *(uint8_t*)0x6000000025a8 = 0x0;
    *(uint8_t*)0x6000000025a7 = 0x0;
    *(uint8_t*)0x6000000025a6 = 0x0;
    *(uint8_t*)0x6000000025a5 = 0x0;
    *(uint8_t*)0x6000000025a4 = 0x0;
    *(uint8_t*)0x6000000025a3 = 0x0;
    *(uint8_t*)0x6000000025a2 = 0x0;
    *(uint8_t*)0x6000000025a1 = 0x0;
    *(uint128_t*)0x6000000025a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t430;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000025bf = 0x0;
    *(uint8_t*)0x6000000025be = 0x0;
    *(uint8_t*)0x6000000025bd = 0x0;
    *(uint8_t*)0x6000000025bc = 0x0;
    *(uint8_t*)0x6000000025bb = 0x0;
    *(uint8_t*)0x6000000025ba = 0x0;
    *(uint8_t*)0x6000000025b9 = 0x0;
    *(uint8_t*)0x6000000025b8 = 0x0;
    *(uint8_t*)0x6000000025b7 = 0x0;
    *(uint8_t*)0x6000000025b6 = 0x0;
    *(uint8_t*)0x6000000025b5 = 0x0;
    *(uint8_t*)0x6000000025b4 = 0x0;
    *(uint8_t*)0x6000000025b3 = 0x0;
    *(uint8_t*)0x6000000025b2 = 0x0;
    *(uint8_t*)0x6000000025b1 = 0x0;
    *(uint128_t*)0x6000000025b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000025cf = 0x0;
    *(uint8_t*)0x6000000025ce = 0x0;
    *(uint8_t*)0x6000000025cd = 0x0;
    *(uint8_t*)0x6000000025cc = 0x0;
    *(uint8_t*)0x6000000025cb = 0x0;
    *(uint8_t*)0x6000000025ca = 0x0;
    *(uint8_t*)0x6000000025c9 = 0x0;
    *(uint8_t*)0x6000000025c8 = 0x0;
    *(uint8_t*)0x6000000025c7 = 0x0;
    *(uint8_t*)0x6000000025c6 = 0x0;
    *(uint8_t*)0x6000000025c5 = 0x0;
    *(uint8_t*)0x6000000025c4 = 0x0;
    *(uint8_t*)0x6000000025c3 = 0x0;
    *(uint8_t*)0x6000000025c2 = 0x0;
    *(uint8_t*)0x6000000025c1 = 0x0;
    *(uint128_t*)0x6000000025c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000025df = 0x0;
    *(uint8_t*)0x6000000025de = 0x0;
    *(uint8_t*)0x6000000025dd = 0x0;
    *(uint8_t*)0x6000000025dc = 0x0;
    *(uint8_t*)0x6000000025db = 0x0;
    *(uint8_t*)0x6000000025da = 0x0;
    *(uint8_t*)0x6000000025d9 = 0x0;
    *(uint8_t*)0x6000000025d8 = 0x0;
    *(uint8_t*)0x6000000025d7 = 0x0;
    *(uint8_t*)0x6000000025d6 = 0x0;
    *(uint8_t*)0x6000000025d5 = 0x0;
    *(uint8_t*)0x6000000025d4 = 0x0;
    *(uint8_t*)0x6000000025d3 = 0x0;
    *(uint8_t*)0x6000000025d2 = 0x0;
    *(uint8_t*)0x6000000025d1 = 0x0;
    *(uint128_t*)0x6000000025d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000025ef = 0x0;
    *(uint8_t*)0x6000000025ee = 0x0;
    *(uint8_t*)0x6000000025ed = 0x0;
    *(uint8_t*)0x6000000025ec = 0x0;
    *(uint8_t*)0x6000000025eb = 0x0;
    *(uint8_t*)0x6000000025ea = 0x0;
    *(uint8_t*)0x6000000025e9 = 0x0;
    *(uint8_t*)0x6000000025e8 = 0x0;
    *(uint8_t*)0x6000000025e7 = 0x0;
    *(uint8_t*)0x6000000025e6 = 0x0;
    *(uint8_t*)0x6000000025e5 = 0x0;
    *(uint8_t*)0x6000000025e4 = 0x0;
    *(uint8_t*)0x6000000025e3 = 0x0;
    *(uint8_t*)0x6000000025e2 = 0x0;
    *(uint8_t*)0x6000000025e1 = 0x0;
    *(uint128_t*)0x6000000025e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000025ff = 0x0;
    *(uint8_t*)0x6000000025fe = 0x0;
    *(uint8_t*)0x6000000025fd = 0x0;
    *(uint8_t*)0x6000000025fc = 0x0;
    *(uint8_t*)0x6000000025fb = 0x0;
    *(uint8_t*)0x6000000025fa = 0x0;
    *(uint8_t*)0x6000000025f9 = 0x0;
    *(uint8_t*)0x6000000025f8 = 0x0;
    *(uint8_t*)0x6000000025f7 = 0x0;
    *(uint8_t*)0x6000000025f6 = 0x0;
    *(uint8_t*)0x6000000025f5 = 0x0;
    *(uint8_t*)0x6000000025f4 = 0x0;
    *(uint8_t*)0x6000000025f3 = 0x0;
    *(uint8_t*)0x6000000025f2 = 0x0;
    *(uint8_t*)0x6000000025f1 = 0x0;
    *(uint128_t*)0x6000000025f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000260f = 0x0;
    *(uint8_t*)0x60000000260e = 0x0;
    *(uint8_t*)0x60000000260d = 0x0;
    *(uint8_t*)0x60000000260c = 0x0;
    *(uint8_t*)0x60000000260b = 0x0;
    *(uint8_t*)0x60000000260a = 0x0;
    *(uint8_t*)0x600000002609 = 0x0;
    *(uint8_t*)0x600000002608 = 0x0;
    *(uint8_t*)0x600000002607 = 0x0;
    *(uint8_t*)0x600000002606 = 0x0;
    *(uint8_t*)0x600000002605 = 0x0;
    *(uint8_t*)0x600000002604 = 0x0;
    *(uint8_t*)0x600000002603 = 0x0;
    *(uint8_t*)0x600000002602 = 0x0;
    *(uint8_t*)0x600000002601 = 0x0;
    *(uint128_t*)0x600000002600 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000261f = 0x0;
    *(uint8_t*)0x60000000261e = 0x0;
    *(uint8_t*)0x60000000261d = 0x0;
    *(uint8_t*)0x60000000261c = 0x0;
    *(uint8_t*)0x60000000261b = 0x0;
    *(uint8_t*)0x60000000261a = 0x0;
    *(uint8_t*)0x600000002619 = 0x0;
    *(uint8_t*)0x600000002618 = 0x0;
    *(uint8_t*)0x600000002617 = 0x0;
    *(uint8_t*)0x600000002616 = 0x0;
    *(uint8_t*)0x600000002615 = 0x0;
    *(uint8_t*)0x600000002614 = 0x0;
    *(uint8_t*)0x600000002613 = 0x0;
    *(uint8_t*)0x600000002612 = 0x0;
    *(uint8_t*)0x600000002611 = 0x0;
    *(uint128_t*)0x600000002610 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000262f = 0x0;
    *(uint8_t*)0x60000000262e = 0x0;
    *(uint8_t*)0x60000000262d = 0x0;
    *(uint8_t*)0x60000000262c = 0x0;
    *(uint8_t*)0x60000000262b = 0x0;
    *(uint8_t*)0x60000000262a = 0x0;
    *(uint8_t*)0x600000002629 = 0x0;
    *(uint8_t*)0x600000002628 = 0x0;
    *(uint8_t*)0x600000002627 = 0x0;
    *(uint8_t*)0x600000002626 = 0x0;
    *(uint8_t*)0x600000002625 = 0x0;
    *(uint8_t*)0x600000002624 = 0x0;
    *(uint8_t*)0x600000002623 = 0x0;
    *(uint8_t*)0x600000002622 = 0x0;
    *(uint8_t*)0x600000002621 = 0x0;
    *(uint128_t*)0x600000002620 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t433;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000263f = 0x0;
    *(uint8_t*)0x60000000263e = 0x0;
    *(uint8_t*)0x60000000263d = 0x0;
    *(uint8_t*)0x60000000263c = 0x0;
    *(uint8_t*)0x60000000263b = 0x0;
    *(uint8_t*)0x60000000263a = 0x0;
    *(uint8_t*)0x600000002639 = 0x0;
    *(uint8_t*)0x600000002638 = 0x0;
    *(uint8_t*)0x600000002637 = 0x0;
    *(uint8_t*)0x600000002636 = 0x0;
    *(uint8_t*)0x600000002635 = 0x0;
    *(uint8_t*)0x600000002634 = 0x0;
    *(uint8_t*)0x600000002633 = 0x0;
    *(uint8_t*)0x600000002632 = 0x0;
    *(uint8_t*)0x600000002631 = 0x0;
    *(uint128_t*)0x600000002630 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000264f = 0x0;
    *(uint8_t*)0x60000000264e = 0x0;
    *(uint8_t*)0x60000000264d = 0x0;
    *(uint8_t*)0x60000000264c = 0x0;
    *(uint8_t*)0x60000000264b = 0x0;
    *(uint8_t*)0x60000000264a = 0x0;
    *(uint8_t*)0x600000002649 = 0x0;
    *(uint8_t*)0x600000002648 = 0x0;
    *(uint8_t*)0x600000002647 = 0x0;
    *(uint8_t*)0x600000002646 = 0x0;
    *(uint8_t*)0x600000002645 = 0x0;
    *(uint8_t*)0x600000002644 = 0x0;
    *(uint8_t*)0x600000002643 = 0x0;
    *(uint8_t*)0x600000002642 = 0x0;
    *(uint8_t*)0x600000002641 = 0x0;
    *(uint128_t*)0x600000002640 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000265f = 0x0;
    *(uint8_t*)0x60000000265e = 0x0;
    *(uint8_t*)0x60000000265d = 0x0;
    *(uint8_t*)0x60000000265c = 0x0;
    *(uint8_t*)0x60000000265b = 0x0;
    *(uint8_t*)0x60000000265a = 0x0;
    *(uint8_t*)0x600000002659 = 0x0;
    *(uint8_t*)0x600000002658 = 0x0;
    *(uint8_t*)0x600000002657 = 0x0;
    *(uint8_t*)0x600000002656 = 0x0;
    *(uint8_t*)0x600000002655 = 0x0;
    *(uint8_t*)0x600000002654 = 0x0;
    *(uint8_t*)0x600000002653 = 0x0;
    *(uint8_t*)0x600000002652 = 0x0;
    *(uint8_t*)0x600000002651 = 0x0;
    *(uint128_t*)0x600000002650 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000266f = 0x0;
    *(uint8_t*)0x60000000266e = 0x0;
    *(uint8_t*)0x60000000266d = 0x0;
    *(uint8_t*)0x60000000266c = 0x0;
    *(uint8_t*)0x60000000266b = 0x0;
    *(uint8_t*)0x60000000266a = 0x0;
    *(uint8_t*)0x600000002669 = 0x0;
    *(uint8_t*)0x600000002668 = 0x0;
    *(uint8_t*)0x600000002667 = 0x0;
    *(uint8_t*)0x600000002666 = 0x0;
    *(uint8_t*)0x600000002665 = 0x0;
    *(uint8_t*)0x600000002664 = 0x0;
    *(uint8_t*)0x600000002663 = 0x0;
    *(uint8_t*)0x600000002662 = 0x0;
    *(uint8_t*)0x600000002661 = 0x0;
    *(uint128_t*)0x600000002660 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000267f = 0x0;
    *(uint8_t*)0x60000000267e = 0x0;
    *(uint8_t*)0x60000000267d = 0x0;
    *(uint8_t*)0x60000000267c = 0x0;
    *(uint8_t*)0x60000000267b = 0x0;
    *(uint8_t*)0x60000000267a = 0x0;
    *(uint8_t*)0x600000002679 = 0x0;
    *(uint8_t*)0x600000002678 = 0x0;
    *(uint8_t*)0x600000002677 = 0x0;
    *(uint8_t*)0x600000002676 = 0x0;
    *(uint8_t*)0x600000002675 = 0x0;
    *(uint8_t*)0x600000002674 = 0x0;
    *(uint8_t*)0x600000002673 = 0x0;
    *(uint8_t*)0x600000002672 = 0x0;
    *(uint8_t*)0x600000002671 = 0x0;
    *(uint128_t*)0x600000002670 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000268f = 0x0;
    *(uint8_t*)0x60000000268e = 0x0;
    *(uint8_t*)0x60000000268d = 0x0;
    *(uint8_t*)0x60000000268c = 0x0;
    *(uint8_t*)0x60000000268b = 0x0;
    *(uint8_t*)0x60000000268a = 0x0;
    *(uint8_t*)0x600000002689 = 0x0;
    *(uint8_t*)0x600000002688 = 0x0;
    *(uint8_t*)0x600000002687 = 0x0;
    *(uint8_t*)0x600000002686 = 0x0;
    *(uint8_t*)0x600000002685 = 0x0;
    *(uint8_t*)0x600000002684 = 0x0;
    *(uint8_t*)0x600000002683 = 0x0;
    *(uint8_t*)0x600000002682 = 0x0;
    *(uint8_t*)0x600000002681 = 0x0;
    *(uint128_t*)0x600000002680 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000269f = 0x0;
    *(uint8_t*)0x60000000269e = 0x0;
    *(uint8_t*)0x60000000269d = 0x0;
    *(uint8_t*)0x60000000269c = 0x0;
    *(uint8_t*)0x60000000269b = 0x0;
    *(uint8_t*)0x60000000269a = 0x0;
    *(uint8_t*)0x600000002699 = 0x0;
    *(uint8_t*)0x600000002698 = 0x0;
    *(uint8_t*)0x600000002697 = 0x0;
    *(uint8_t*)0x600000002696 = 0x0;
    *(uint8_t*)0x600000002695 = 0x0;
    *(uint8_t*)0x600000002694 = 0x0;
    *(uint8_t*)0x600000002693 = 0x0;
    *(uint8_t*)0x600000002692 = 0x0;
    *(uint8_t*)0x600000002691 = 0x0;
    *(uint128_t*)0x600000002690 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000026af = 0x0;
    *(uint8_t*)0x6000000026ae = 0x0;
    *(uint8_t*)0x6000000026ad = 0x0;
    *(uint8_t*)0x6000000026ac = 0x0;
    *(uint8_t*)0x6000000026ab = 0x0;
    *(uint8_t*)0x6000000026aa = 0x0;
    *(uint8_t*)0x6000000026a9 = 0x0;
    *(uint8_t*)0x6000000026a8 = 0x0;
    *(uint8_t*)0x6000000026a7 = 0x0;
    *(uint8_t*)0x6000000026a6 = 0x0;
    *(uint8_t*)0x6000000026a5 = 0x0;
    *(uint8_t*)0x6000000026a4 = 0x0;
    *(uint8_t*)0x6000000026a3 = 0x0;
    *(uint8_t*)0x6000000026a2 = 0x0;
    *(uint8_t*)0x6000000026a1 = 0x0;
    *(uint128_t*)0x6000000026a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t436;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000026bf = 0x0;
    *(uint8_t*)0x6000000026be = 0x0;
    *(uint8_t*)0x6000000026bd = 0x0;
    *(uint8_t*)0x6000000026bc = 0x0;
    *(uint8_t*)0x6000000026bb = 0x0;
    *(uint8_t*)0x6000000026ba = 0x0;
    *(uint8_t*)0x6000000026b9 = 0x0;
    *(uint8_t*)0x6000000026b8 = 0x0;
    *(uint8_t*)0x6000000026b7 = 0x0;
    *(uint8_t*)0x6000000026b6 = 0x0;
    *(uint8_t*)0x6000000026b5 = 0x0;
    *(uint8_t*)0x6000000026b4 = 0x0;
    *(uint8_t*)0x6000000026b3 = 0x0;
    *(uint8_t*)0x6000000026b2 = 0x0;
    *(uint8_t*)0x6000000026b1 = 0x0;
    *(uint128_t*)0x6000000026b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000026cf = 0x0;
    *(uint8_t*)0x6000000026ce = 0x0;
    *(uint8_t*)0x6000000026cd = 0x0;
    *(uint8_t*)0x6000000026cc = 0x0;
    *(uint8_t*)0x6000000026cb = 0x0;
    *(uint8_t*)0x6000000026ca = 0x0;
    *(uint8_t*)0x6000000026c9 = 0x0;
    *(uint8_t*)0x6000000026c8 = 0x0;
    *(uint8_t*)0x6000000026c7 = 0x0;
    *(uint8_t*)0x6000000026c6 = 0x0;
    *(uint8_t*)0x6000000026c5 = 0x0;
    *(uint8_t*)0x6000000026c4 = 0x0;
    *(uint8_t*)0x6000000026c3 = 0x0;
    *(uint8_t*)0x6000000026c2 = 0x0;
    *(uint8_t*)0x6000000026c1 = 0x0;
    *(uint128_t*)0x6000000026c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000026df = 0x0;
    *(uint8_t*)0x6000000026de = 0x0;
    *(uint8_t*)0x6000000026dd = 0x0;
    *(uint8_t*)0x6000000026dc = 0x0;
    *(uint8_t*)0x6000000026db = 0x0;
    *(uint8_t*)0x6000000026da = 0x0;
    *(uint8_t*)0x6000000026d9 = 0x0;
    *(uint8_t*)0x6000000026d8 = 0x0;
    *(uint8_t*)0x6000000026d7 = 0x0;
    *(uint8_t*)0x6000000026d6 = 0x0;
    *(uint8_t*)0x6000000026d5 = 0x0;
    *(uint8_t*)0x6000000026d4 = 0x0;
    *(uint8_t*)0x6000000026d3 = 0x0;
    *(uint8_t*)0x6000000026d2 = 0x0;
    *(uint8_t*)0x6000000026d1 = 0x0;
    *(uint128_t*)0x6000000026d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000026ef = 0x0;
    *(uint8_t*)0x6000000026ee = 0x0;
    *(uint8_t*)0x6000000026ed = 0x0;
    *(uint8_t*)0x6000000026ec = 0x0;
    *(uint8_t*)0x6000000026eb = 0x0;
    *(uint8_t*)0x6000000026ea = 0x0;
    *(uint8_t*)0x6000000026e9 = 0x0;
    *(uint8_t*)0x6000000026e8 = 0x0;
    *(uint8_t*)0x6000000026e7 = 0x0;
    *(uint8_t*)0x6000000026e6 = 0x0;
    *(uint8_t*)0x6000000026e5 = 0x0;
    *(uint8_t*)0x6000000026e4 = 0x0;
    *(uint8_t*)0x6000000026e3 = 0x0;
    *(uint8_t*)0x6000000026e2 = 0x0;
    *(uint8_t*)0x6000000026e1 = 0x0;
    *(uint128_t*)0x6000000026e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000026ff = 0x0;
    *(uint8_t*)0x6000000026fe = 0x0;
    *(uint8_t*)0x6000000026fd = 0x0;
    *(uint8_t*)0x6000000026fc = 0x0;
    *(uint8_t*)0x6000000026fb = 0x0;
    *(uint8_t*)0x6000000026fa = 0x0;
    *(uint8_t*)0x6000000026f9 = 0x0;
    *(uint8_t*)0x6000000026f8 = 0x0;
    *(uint8_t*)0x6000000026f7 = 0x0;
    *(uint8_t*)0x6000000026f6 = 0x0;
    *(uint8_t*)0x6000000026f5 = 0x0;
    *(uint8_t*)0x6000000026f4 = 0x0;
    *(uint8_t*)0x6000000026f3 = 0x0;
    *(uint8_t*)0x6000000026f2 = 0x0;
    *(uint8_t*)0x6000000026f1 = 0x0;
    *(uint128_t*)0x6000000026f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000270f = 0x0;
    *(uint8_t*)0x60000000270e = 0x0;
    *(uint8_t*)0x60000000270d = 0x0;
    *(uint8_t*)0x60000000270c = 0x0;
    *(uint8_t*)0x60000000270b = 0x0;
    *(uint8_t*)0x60000000270a = 0x0;
    *(uint8_t*)0x600000002709 = 0x0;
    *(uint8_t*)0x600000002708 = 0x0;
    *(uint8_t*)0x600000002707 = 0x0;
    *(uint8_t*)0x600000002706 = 0x0;
    *(uint8_t*)0x600000002705 = 0x0;
    *(uint8_t*)0x600000002704 = 0x0;
    *(uint8_t*)0x600000002703 = 0x0;
    *(uint8_t*)0x600000002702 = 0x0;
    *(uint8_t*)0x600000002701 = 0x0;
    *(uint128_t*)0x600000002700 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000271f = 0x0;
    *(uint8_t*)0x60000000271e = 0x0;
    *(uint8_t*)0x60000000271d = 0x0;
    *(uint8_t*)0x60000000271c = 0x0;
    *(uint8_t*)0x60000000271b = 0x0;
    *(uint8_t*)0x60000000271a = 0x0;
    *(uint8_t*)0x600000002719 = 0x0;
    *(uint8_t*)0x600000002718 = 0x0;
    *(uint8_t*)0x600000002717 = 0x0;
    *(uint8_t*)0x600000002716 = 0x0;
    *(uint8_t*)0x600000002715 = 0x0;
    *(uint8_t*)0x600000002714 = 0x0;
    *(uint8_t*)0x600000002713 = 0x0;
    *(uint8_t*)0x600000002712 = 0x0;
    *(uint8_t*)0x600000002711 = 0x0;
    *(uint128_t*)0x600000002710 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000272f = 0x0;
    *(uint8_t*)0x60000000272e = 0x0;
    *(uint8_t*)0x60000000272d = 0x0;
    *(uint8_t*)0x60000000272c = 0x0;
    *(uint8_t*)0x60000000272b = 0x0;
    *(uint8_t*)0x60000000272a = 0x0;
    *(uint8_t*)0x600000002729 = 0x0;
    *(uint8_t*)0x600000002728 = 0x0;
    *(uint8_t*)0x600000002727 = 0x0;
    *(uint8_t*)0x600000002726 = 0x0;
    *(uint8_t*)0x600000002725 = 0x0;
    *(uint8_t*)0x600000002724 = 0x0;
    *(uint8_t*)0x600000002723 = 0x0;
    *(uint8_t*)0x600000002722 = 0x0;
    *(uint8_t*)0x600000002721 = 0x0;
    *(uint128_t*)0x600000002720 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t439;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000273f = 0x0;
    *(uint8_t*)0x60000000273e = 0x0;
    *(uint8_t*)0x60000000273d = 0x0;
    *(uint8_t*)0x60000000273c = 0x0;
    *(uint8_t*)0x60000000273b = 0x0;
    *(uint8_t*)0x60000000273a = 0x0;
    *(uint8_t*)0x600000002739 = 0x0;
    *(uint8_t*)0x600000002738 = 0x0;
    *(uint8_t*)0x600000002737 = 0x0;
    *(uint8_t*)0x600000002736 = 0x0;
    *(uint8_t*)0x600000002735 = 0x0;
    *(uint8_t*)0x600000002734 = 0x0;
    *(uint8_t*)0x600000002733 = 0x0;
    *(uint8_t*)0x600000002732 = 0x0;
    *(uint8_t*)0x600000002731 = 0x0;
    *(uint128_t*)0x600000002730 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000274f = 0x0;
    *(uint8_t*)0x60000000274e = 0x0;
    *(uint8_t*)0x60000000274d = 0x0;
    *(uint8_t*)0x60000000274c = 0x0;
    *(uint8_t*)0x60000000274b = 0x0;
    *(uint8_t*)0x60000000274a = 0x0;
    *(uint8_t*)0x600000002749 = 0x0;
    *(uint8_t*)0x600000002748 = 0x0;
    *(uint8_t*)0x600000002747 = 0x0;
    *(uint8_t*)0x600000002746 = 0x0;
    *(uint8_t*)0x600000002745 = 0x0;
    *(uint8_t*)0x600000002744 = 0x0;
    *(uint8_t*)0x600000002743 = 0x0;
    *(uint8_t*)0x600000002742 = 0x0;
    *(uint8_t*)0x600000002741 = 0x0;
    *(uint128_t*)0x600000002740 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000275f = 0x0;
    *(uint8_t*)0x60000000275e = 0x0;
    *(uint8_t*)0x60000000275d = 0x0;
    *(uint8_t*)0x60000000275c = 0x0;
    *(uint8_t*)0x60000000275b = 0x0;
    *(uint8_t*)0x60000000275a = 0x0;
    *(uint8_t*)0x600000002759 = 0x0;
    *(uint8_t*)0x600000002758 = 0x0;
    *(uint8_t*)0x600000002757 = 0x0;
    *(uint8_t*)0x600000002756 = 0x0;
    *(uint8_t*)0x600000002755 = 0x0;
    *(uint8_t*)0x600000002754 = 0x0;
    *(uint8_t*)0x600000002753 = 0x0;
    *(uint8_t*)0x600000002752 = 0x0;
    *(uint8_t*)0x600000002751 = 0x0;
    *(uint128_t*)0x600000002750 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000276f = 0x0;
    *(uint8_t*)0x60000000276e = 0x0;
    *(uint8_t*)0x60000000276d = 0x0;
    *(uint8_t*)0x60000000276c = 0x0;
    *(uint8_t*)0x60000000276b = 0x0;
    *(uint8_t*)0x60000000276a = 0x0;
    *(uint8_t*)0x600000002769 = 0x0;
    *(uint8_t*)0x600000002768 = 0x0;
    *(uint8_t*)0x600000002767 = 0x0;
    *(uint8_t*)0x600000002766 = 0x0;
    *(uint8_t*)0x600000002765 = 0x0;
    *(uint8_t*)0x600000002764 = 0x0;
    *(uint8_t*)0x600000002763 = 0x0;
    *(uint8_t*)0x600000002762 = 0x0;
    *(uint8_t*)0x600000002761 = 0x0;
    *(uint128_t*)0x600000002760 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000277f = 0x0;
    *(uint8_t*)0x60000000277e = 0x0;
    *(uint8_t*)0x60000000277d = 0x0;
    *(uint8_t*)0x60000000277c = 0x0;
    *(uint8_t*)0x60000000277b = 0x0;
    *(uint8_t*)0x60000000277a = 0x0;
    *(uint8_t*)0x600000002779 = 0x0;
    *(uint8_t*)0x600000002778 = 0x0;
    *(uint8_t*)0x600000002777 = 0x0;
    *(uint8_t*)0x600000002776 = 0x0;
    *(uint8_t*)0x600000002775 = 0x0;
    *(uint8_t*)0x600000002774 = 0x0;
    *(uint8_t*)0x600000002773 = 0x0;
    *(uint8_t*)0x600000002772 = 0x0;
    *(uint8_t*)0x600000002771 = 0x0;
    *(uint128_t*)0x600000002770 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000278f = 0x0;
    *(uint8_t*)0x60000000278e = 0x0;
    *(uint8_t*)0x60000000278d = 0x0;
    *(uint8_t*)0x60000000278c = 0x0;
    *(uint8_t*)0x60000000278b = 0x0;
    *(uint8_t*)0x60000000278a = 0x0;
    *(uint8_t*)0x600000002789 = 0x0;
    *(uint8_t*)0x600000002788 = 0x0;
    *(uint8_t*)0x600000002787 = 0x0;
    *(uint8_t*)0x600000002786 = 0x0;
    *(uint8_t*)0x600000002785 = 0x0;
    *(uint8_t*)0x600000002784 = 0x0;
    *(uint8_t*)0x600000002783 = 0x0;
    *(uint8_t*)0x600000002782 = 0x0;
    *(uint8_t*)0x600000002781 = 0x0;
    *(uint128_t*)0x600000002780 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000279f = 0x0;
    *(uint8_t*)0x60000000279e = 0x0;
    *(uint8_t*)0x60000000279d = 0x0;
    *(uint8_t*)0x60000000279c = 0x0;
    *(uint8_t*)0x60000000279b = 0x0;
    *(uint8_t*)0x60000000279a = 0x0;
    *(uint8_t*)0x600000002799 = 0x0;
    *(uint8_t*)0x600000002798 = 0x0;
    *(uint8_t*)0x600000002797 = 0x0;
    *(uint8_t*)0x600000002796 = 0x0;
    *(uint8_t*)0x600000002795 = 0x0;
    *(uint8_t*)0x600000002794 = 0x0;
    *(uint8_t*)0x600000002793 = 0x0;
    *(uint8_t*)0x600000002792 = 0x0;
    *(uint8_t*)0x600000002791 = 0x0;
    *(uint128_t*)0x600000002790 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000027af = 0x0;
    *(uint8_t*)0x6000000027ae = 0x0;
    *(uint8_t*)0x6000000027ad = 0x0;
    *(uint8_t*)0x6000000027ac = 0x0;
    *(uint8_t*)0x6000000027ab = 0x0;
    *(uint8_t*)0x6000000027aa = 0x0;
    *(uint8_t*)0x6000000027a9 = 0x0;
    *(uint8_t*)0x6000000027a8 = 0x0;
    *(uint8_t*)0x6000000027a7 = 0x0;
    *(uint8_t*)0x6000000027a6 = 0x0;
    *(uint8_t*)0x6000000027a5 = 0x0;
    *(uint8_t*)0x6000000027a4 = 0x0;
    *(uint8_t*)0x6000000027a3 = 0x0;
    *(uint8_t*)0x6000000027a2 = 0x0;
    *(uint8_t*)0x6000000027a1 = 0x0;
    *(uint128_t*)0x6000000027a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t442;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000027bf = 0x0;
    *(uint8_t*)0x6000000027be = 0x0;
    *(uint8_t*)0x6000000027bd = 0x0;
    *(uint8_t*)0x6000000027bc = 0x0;
    *(uint8_t*)0x6000000027bb = 0x0;
    *(uint8_t*)0x6000000027ba = 0x0;
    *(uint8_t*)0x6000000027b9 = 0x0;
    *(uint8_t*)0x6000000027b8 = 0x0;
    *(uint8_t*)0x6000000027b7 = 0x0;
    *(uint8_t*)0x6000000027b6 = 0x0;
    *(uint8_t*)0x6000000027b5 = 0x0;
    *(uint8_t*)0x6000000027b4 = 0x0;
    *(uint8_t*)0x6000000027b3 = 0x0;
    *(uint8_t*)0x6000000027b2 = 0x0;
    *(uint8_t*)0x6000000027b1 = 0x0;
    *(uint128_t*)0x6000000027b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000027cf = 0x0;
    *(uint8_t*)0x6000000027ce = 0x0;
    *(uint8_t*)0x6000000027cd = 0x0;
    *(uint8_t*)0x6000000027cc = 0x0;
    *(uint8_t*)0x6000000027cb = 0x0;
    *(uint8_t*)0x6000000027ca = 0x0;
    *(uint8_t*)0x6000000027c9 = 0x0;
    *(uint8_t*)0x6000000027c8 = 0x0;
    *(uint8_t*)0x6000000027c7 = 0x0;
    *(uint8_t*)0x6000000027c6 = 0x0;
    *(uint8_t*)0x6000000027c5 = 0x0;
    *(uint8_t*)0x6000000027c4 = 0x0;
    *(uint8_t*)0x6000000027c3 = 0x0;
    *(uint8_t*)0x6000000027c2 = 0x0;
    *(uint8_t*)0x6000000027c1 = 0x0;
    *(uint128_t*)0x6000000027c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000027df = 0x0;
    *(uint8_t*)0x6000000027de = 0x0;
    *(uint8_t*)0x6000000027dd = 0x0;
    *(uint8_t*)0x6000000027dc = 0x0;
    *(uint8_t*)0x6000000027db = 0x0;
    *(uint8_t*)0x6000000027da = 0x0;
    *(uint8_t*)0x6000000027d9 = 0x0;
    *(uint8_t*)0x6000000027d8 = 0x0;
    *(uint8_t*)0x6000000027d7 = 0x0;
    *(uint8_t*)0x6000000027d6 = 0x0;
    *(uint8_t*)0x6000000027d5 = 0x0;
    *(uint8_t*)0x6000000027d4 = 0x0;
    *(uint8_t*)0x6000000027d3 = 0x0;
    *(uint8_t*)0x6000000027d2 = 0x0;
    *(uint8_t*)0x6000000027d1 = 0x0;
    *(uint128_t*)0x6000000027d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000027ef = 0x0;
    *(uint8_t*)0x6000000027ee = 0x0;
    *(uint8_t*)0x6000000027ed = 0x0;
    *(uint8_t*)0x6000000027ec = 0x0;
    *(uint8_t*)0x6000000027eb = 0x0;
    *(uint8_t*)0x6000000027ea = 0x0;
    *(uint8_t*)0x6000000027e9 = 0x0;
    *(uint8_t*)0x6000000027e8 = 0x0;
    *(uint8_t*)0x6000000027e7 = 0x0;
    *(uint8_t*)0x6000000027e6 = 0x0;
    *(uint8_t*)0x6000000027e5 = 0x0;
    *(uint8_t*)0x6000000027e4 = 0x0;
    *(uint8_t*)0x6000000027e3 = 0x0;
    *(uint8_t*)0x6000000027e2 = 0x0;
    *(uint8_t*)0x6000000027e1 = 0x0;
    *(uint128_t*)0x6000000027e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000027ff = 0x0;
    *(uint8_t*)0x6000000027fe = 0x0;
    *(uint8_t*)0x6000000027fd = 0x0;
    *(uint8_t*)0x6000000027fc = 0x0;
    *(uint8_t*)0x6000000027fb = 0x0;
    *(uint8_t*)0x6000000027fa = 0x0;
    *(uint8_t*)0x6000000027f9 = 0x0;
    *(uint8_t*)0x6000000027f8 = 0x0;
    *(uint8_t*)0x6000000027f7 = 0x0;
    *(uint8_t*)0x6000000027f6 = 0x0;
    *(uint8_t*)0x6000000027f5 = 0x0;
    *(uint8_t*)0x6000000027f4 = 0x0;
    *(uint8_t*)0x6000000027f3 = 0x0;
    *(uint8_t*)0x6000000027f2 = 0x0;
    *(uint8_t*)0x6000000027f1 = 0x0;
    *(uint128_t*)0x6000000027f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000280f = 0x0;
    *(uint8_t*)0x60000000280e = 0x0;
    *(uint8_t*)0x60000000280d = 0x0;
    *(uint8_t*)0x60000000280c = 0x0;
    *(uint8_t*)0x60000000280b = 0x0;
    *(uint8_t*)0x60000000280a = 0x0;
    *(uint8_t*)0x600000002809 = 0x0;
    *(uint8_t*)0x600000002808 = 0x0;
    *(uint8_t*)0x600000002807 = 0x0;
    *(uint8_t*)0x600000002806 = 0x0;
    *(uint8_t*)0x600000002805 = 0x0;
    *(uint8_t*)0x600000002804 = 0x0;
    *(uint8_t*)0x600000002803 = 0x0;
    *(uint8_t*)0x600000002802 = 0x0;
    *(uint8_t*)0x600000002801 = 0x0;
    *(uint128_t*)0x600000002800 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000281f = 0x0;
    *(uint8_t*)0x60000000281e = 0x0;
    *(uint8_t*)0x60000000281d = 0x0;
    *(uint8_t*)0x60000000281c = 0x0;
    *(uint8_t*)0x60000000281b = 0x0;
    *(uint8_t*)0x60000000281a = 0x0;
    *(uint8_t*)0x600000002819 = 0x0;
    *(uint8_t*)0x600000002818 = 0x0;
    *(uint8_t*)0x600000002817 = 0x0;
    *(uint8_t*)0x600000002816 = 0x0;
    *(uint8_t*)0x600000002815 = 0x0;
    *(uint8_t*)0x600000002814 = 0x0;
    *(uint8_t*)0x600000002813 = 0x0;
    *(uint8_t*)0x600000002812 = 0x0;
    *(uint8_t*)0x600000002811 = 0x0;
    *(uint128_t*)0x600000002810 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000282f = 0x0;
    *(uint8_t*)0x60000000282e = 0x0;
    *(uint8_t*)0x60000000282d = 0x0;
    *(uint8_t*)0x60000000282c = 0x0;
    *(uint8_t*)0x60000000282b = 0x0;
    *(uint8_t*)0x60000000282a = 0x0;
    *(uint8_t*)0x600000002829 = 0x0;
    *(uint8_t*)0x600000002828 = 0x0;
    *(uint8_t*)0x600000002827 = 0x0;
    *(uint8_t*)0x600000002826 = 0x0;
    *(uint8_t*)0x600000002825 = 0x0;
    *(uint8_t*)0x600000002824 = 0x0;
    *(uint8_t*)0x600000002823 = 0x0;
    *(uint8_t*)0x600000002822 = 0x0;
    *(uint8_t*)0x600000002821 = 0x0;
    *(uint128_t*)0x600000002820 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t445;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000283f = 0x0;
    *(uint8_t*)0x60000000283e = 0x0;
    *(uint8_t*)0x60000000283d = 0x0;
    *(uint8_t*)0x60000000283c = 0x0;
    *(uint8_t*)0x60000000283b = 0x0;
    *(uint8_t*)0x60000000283a = 0x0;
    *(uint8_t*)0x600000002839 = 0x0;
    *(uint8_t*)0x600000002838 = 0x0;
    *(uint8_t*)0x600000002837 = 0x0;
    *(uint8_t*)0x600000002836 = 0x0;
    *(uint8_t*)0x600000002835 = 0x0;
    *(uint8_t*)0x600000002834 = 0x0;
    *(uint8_t*)0x600000002833 = 0x0;
    *(uint8_t*)0x600000002832 = 0x0;
    *(uint8_t*)0x600000002831 = 0x0;
    *(uint128_t*)0x600000002830 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000284f = 0x0;
    *(uint8_t*)0x60000000284e = 0x0;
    *(uint8_t*)0x60000000284d = 0x0;
    *(uint8_t*)0x60000000284c = 0x0;
    *(uint8_t*)0x60000000284b = 0x0;
    *(uint8_t*)0x60000000284a = 0x0;
    *(uint8_t*)0x600000002849 = 0x0;
    *(uint8_t*)0x600000002848 = 0x0;
    *(uint8_t*)0x600000002847 = 0x0;
    *(uint8_t*)0x600000002846 = 0x0;
    *(uint8_t*)0x600000002845 = 0x0;
    *(uint8_t*)0x600000002844 = 0x0;
    *(uint8_t*)0x600000002843 = 0x0;
    *(uint8_t*)0x600000002842 = 0x0;
    *(uint8_t*)0x600000002841 = 0x0;
    *(uint128_t*)0x600000002840 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000285f = 0x0;
    *(uint8_t*)0x60000000285e = 0x0;
    *(uint8_t*)0x60000000285d = 0x0;
    *(uint8_t*)0x60000000285c = 0x0;
    *(uint8_t*)0x60000000285b = 0x0;
    *(uint8_t*)0x60000000285a = 0x0;
    *(uint8_t*)0x600000002859 = 0x0;
    *(uint8_t*)0x600000002858 = 0x0;
    *(uint8_t*)0x600000002857 = 0x0;
    *(uint8_t*)0x600000002856 = 0x0;
    *(uint8_t*)0x600000002855 = 0x0;
    *(uint8_t*)0x600000002854 = 0x0;
    *(uint8_t*)0x600000002853 = 0x0;
    *(uint8_t*)0x600000002852 = 0x0;
    *(uint8_t*)0x600000002851 = 0x0;
    *(uint128_t*)0x600000002850 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000286f = 0x0;
    *(uint8_t*)0x60000000286e = 0x0;
    *(uint8_t*)0x60000000286d = 0x0;
    *(uint8_t*)0x60000000286c = 0x0;
    *(uint8_t*)0x60000000286b = 0x0;
    *(uint8_t*)0x60000000286a = 0x0;
    *(uint8_t*)0x600000002869 = 0x0;
    *(uint8_t*)0x600000002868 = 0x0;
    *(uint8_t*)0x600000002867 = 0x0;
    *(uint8_t*)0x600000002866 = 0x0;
    *(uint8_t*)0x600000002865 = 0x0;
    *(uint8_t*)0x600000002864 = 0x0;
    *(uint8_t*)0x600000002863 = 0x0;
    *(uint8_t*)0x600000002862 = 0x0;
    *(uint8_t*)0x600000002861 = 0x0;
    *(uint128_t*)0x600000002860 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000287f = 0x0;
    *(uint8_t*)0x60000000287e = 0x0;
    *(uint8_t*)0x60000000287d = 0x0;
    *(uint8_t*)0x60000000287c = 0x0;
    *(uint8_t*)0x60000000287b = 0x0;
    *(uint8_t*)0x60000000287a = 0x0;
    *(uint8_t*)0x600000002879 = 0x0;
    *(uint8_t*)0x600000002878 = 0x0;
    *(uint8_t*)0x600000002877 = 0x0;
    *(uint8_t*)0x600000002876 = 0x0;
    *(uint8_t*)0x600000002875 = 0x0;
    *(uint8_t*)0x600000002874 = 0x0;
    *(uint8_t*)0x600000002873 = 0x0;
    *(uint8_t*)0x600000002872 = 0x0;
    *(uint8_t*)0x600000002871 = 0x0;
    *(uint128_t*)0x600000002870 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000288f = 0x0;
    *(uint8_t*)0x60000000288e = 0x0;
    *(uint8_t*)0x60000000288d = 0x0;
    *(uint8_t*)0x60000000288c = 0x0;
    *(uint8_t*)0x60000000288b = 0x0;
    *(uint8_t*)0x60000000288a = 0x0;
    *(uint8_t*)0x600000002889 = 0x0;
    *(uint8_t*)0x600000002888 = 0x0;
    *(uint8_t*)0x600000002887 = 0x0;
    *(uint8_t*)0x600000002886 = 0x0;
    *(uint8_t*)0x600000002885 = 0x0;
    *(uint8_t*)0x600000002884 = 0x0;
    *(uint8_t*)0x600000002883 = 0x0;
    *(uint8_t*)0x600000002882 = 0x0;
    *(uint8_t*)0x600000002881 = 0x0;
    *(uint128_t*)0x600000002880 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000289f = 0x0;
    *(uint8_t*)0x60000000289e = 0x0;
    *(uint8_t*)0x60000000289d = 0x0;
    *(uint8_t*)0x60000000289c = 0x0;
    *(uint8_t*)0x60000000289b = 0x0;
    *(uint8_t*)0x60000000289a = 0x0;
    *(uint8_t*)0x600000002899 = 0x0;
    *(uint8_t*)0x600000002898 = 0x0;
    *(uint8_t*)0x600000002897 = 0x0;
    *(uint8_t*)0x600000002896 = 0x0;
    *(uint8_t*)0x600000002895 = 0x0;
    *(uint8_t*)0x600000002894 = 0x0;
    *(uint8_t*)0x600000002893 = 0x0;
    *(uint8_t*)0x600000002892 = 0x0;
    *(uint8_t*)0x600000002891 = 0x0;
    *(uint128_t*)0x600000002890 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000028af = 0x0;
    *(uint8_t*)0x6000000028ae = 0x0;
    *(uint8_t*)0x6000000028ad = 0x0;
    *(uint8_t*)0x6000000028ac = 0x0;
    *(uint8_t*)0x6000000028ab = 0x0;
    *(uint8_t*)0x6000000028aa = 0x0;
    *(uint8_t*)0x6000000028a9 = 0x0;
    *(uint8_t*)0x6000000028a8 = 0x0;
    *(uint8_t*)0x6000000028a7 = 0x0;
    *(uint8_t*)0x6000000028a6 = 0x0;
    *(uint8_t*)0x6000000028a5 = 0x0;
    *(uint8_t*)0x6000000028a4 = 0x0;
    *(uint8_t*)0x6000000028a3 = 0x0;
    *(uint8_t*)0x6000000028a2 = 0x0;
    *(uint8_t*)0x6000000028a1 = 0x0;
    *(uint128_t*)0x6000000028a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t448;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000028bf = 0x0;
    *(uint8_t*)0x6000000028be = 0x0;
    *(uint8_t*)0x6000000028bd = 0x0;
    *(uint8_t*)0x6000000028bc = 0x0;
    *(uint8_t*)0x6000000028bb = 0x0;
    *(uint8_t*)0x6000000028ba = 0x0;
    *(uint8_t*)0x6000000028b9 = 0x0;
    *(uint8_t*)0x6000000028b8 = 0x0;
    *(uint8_t*)0x6000000028b7 = 0x0;
    *(uint8_t*)0x6000000028b6 = 0x0;
    *(uint8_t*)0x6000000028b5 = 0x0;
    *(uint8_t*)0x6000000028b4 = 0x0;
    *(uint8_t*)0x6000000028b3 = 0x0;
    *(uint8_t*)0x6000000028b2 = 0x0;
    *(uint8_t*)0x6000000028b1 = 0x0;
    *(uint128_t*)0x6000000028b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000028cf = 0x0;
    *(uint8_t*)0x6000000028ce = 0x0;
    *(uint8_t*)0x6000000028cd = 0x0;
    *(uint8_t*)0x6000000028cc = 0x0;
    *(uint8_t*)0x6000000028cb = 0x0;
    *(uint8_t*)0x6000000028ca = 0x0;
    *(uint8_t*)0x6000000028c9 = 0x0;
    *(uint8_t*)0x6000000028c8 = 0x0;
    *(uint8_t*)0x6000000028c7 = 0x0;
    *(uint8_t*)0x6000000028c6 = 0x0;
    *(uint8_t*)0x6000000028c5 = 0x0;
    *(uint8_t*)0x6000000028c4 = 0x0;
    *(uint8_t*)0x6000000028c3 = 0x0;
    *(uint8_t*)0x6000000028c2 = 0x0;
    *(uint8_t*)0x6000000028c1 = 0x0;
    *(uint128_t*)0x6000000028c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000028df = 0x0;
    *(uint8_t*)0x6000000028de = 0x0;
    *(uint8_t*)0x6000000028dd = 0x0;
    *(uint8_t*)0x6000000028dc = 0x0;
    *(uint8_t*)0x6000000028db = 0x0;
    *(uint8_t*)0x6000000028da = 0x0;
    *(uint8_t*)0x6000000028d9 = 0x0;
    *(uint8_t*)0x6000000028d8 = 0x0;
    *(uint8_t*)0x6000000028d7 = 0x0;
    *(uint8_t*)0x6000000028d6 = 0x0;
    *(uint8_t*)0x6000000028d5 = 0x0;
    *(uint8_t*)0x6000000028d4 = 0x0;
    *(uint8_t*)0x6000000028d3 = 0x0;
    *(uint8_t*)0x6000000028d2 = 0x0;
    *(uint8_t*)0x6000000028d1 = 0x0;
    *(uint128_t*)0x6000000028d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000028ef = 0x0;
    *(uint8_t*)0x6000000028ee = 0x0;
    *(uint8_t*)0x6000000028ed = 0x0;
    *(uint8_t*)0x6000000028ec = 0x0;
    *(uint8_t*)0x6000000028eb = 0x0;
    *(uint8_t*)0x6000000028ea = 0x0;
    *(uint8_t*)0x6000000028e9 = 0x0;
    *(uint8_t*)0x6000000028e8 = 0x0;
    *(uint8_t*)0x6000000028e7 = 0x0;
    *(uint8_t*)0x6000000028e6 = 0x0;
    *(uint8_t*)0x6000000028e5 = 0x0;
    *(uint8_t*)0x6000000028e4 = 0x0;
    *(uint8_t*)0x6000000028e3 = 0x0;
    *(uint8_t*)0x6000000028e2 = 0x0;
    *(uint8_t*)0x6000000028e1 = 0x0;
    *(uint128_t*)0x6000000028e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000028ff = 0x0;
    *(uint8_t*)0x6000000028fe = 0x0;
    *(uint8_t*)0x6000000028fd = 0x0;
    *(uint8_t*)0x6000000028fc = 0x0;
    *(uint8_t*)0x6000000028fb = 0x0;
    *(uint8_t*)0x6000000028fa = 0x0;
    *(uint8_t*)0x6000000028f9 = 0x0;
    *(uint8_t*)0x6000000028f8 = 0x0;
    *(uint8_t*)0x6000000028f7 = 0x0;
    *(uint8_t*)0x6000000028f6 = 0x0;
    *(uint8_t*)0x6000000028f5 = 0x0;
    *(uint8_t*)0x6000000028f4 = 0x0;
    *(uint8_t*)0x6000000028f3 = 0x0;
    *(uint8_t*)0x6000000028f2 = 0x0;
    *(uint8_t*)0x6000000028f1 = 0x0;
    *(uint128_t*)0x6000000028f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000290f = 0x0;
    *(uint8_t*)0x60000000290e = 0x0;
    *(uint8_t*)0x60000000290d = 0x0;
    *(uint8_t*)0x60000000290c = 0x0;
    *(uint8_t*)0x60000000290b = 0x0;
    *(uint8_t*)0x60000000290a = 0x0;
    *(uint8_t*)0x600000002909 = 0x0;
    *(uint8_t*)0x600000002908 = 0x0;
    *(uint8_t*)0x600000002907 = 0x0;
    *(uint8_t*)0x600000002906 = 0x0;
    *(uint8_t*)0x600000002905 = 0x0;
    *(uint8_t*)0x600000002904 = 0x0;
    *(uint8_t*)0x600000002903 = 0x0;
    *(uint8_t*)0x600000002902 = 0x0;
    *(uint8_t*)0x600000002901 = 0x0;
    *(uint128_t*)0x600000002900 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000291f = 0x0;
    *(uint8_t*)0x60000000291e = 0x0;
    *(uint8_t*)0x60000000291d = 0x0;
    *(uint8_t*)0x60000000291c = 0x0;
    *(uint8_t*)0x60000000291b = 0x0;
    *(uint8_t*)0x60000000291a = 0x0;
    *(uint8_t*)0x600000002919 = 0x0;
    *(uint8_t*)0x600000002918 = 0x0;
    *(uint8_t*)0x600000002917 = 0x0;
    *(uint8_t*)0x600000002916 = 0x0;
    *(uint8_t*)0x600000002915 = 0x0;
    *(uint8_t*)0x600000002914 = 0x0;
    *(uint8_t*)0x600000002913 = 0x0;
    *(uint8_t*)0x600000002912 = 0x0;
    *(uint8_t*)0x600000002911 = 0x0;
    *(uint128_t*)0x600000002910 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000292f = 0x0;
    *(uint8_t*)0x60000000292e = 0x0;
    *(uint8_t*)0x60000000292d = 0x0;
    *(uint8_t*)0x60000000292c = 0x0;
    *(uint8_t*)0x60000000292b = 0x0;
    *(uint8_t*)0x60000000292a = 0x0;
    *(uint8_t*)0x600000002929 = 0x0;
    *(uint8_t*)0x600000002928 = 0x0;
    *(uint8_t*)0x600000002927 = 0x0;
    *(uint8_t*)0x600000002926 = 0x0;
    *(uint8_t*)0x600000002925 = 0x0;
    *(uint8_t*)0x600000002924 = 0x0;
    *(uint8_t*)0x600000002923 = 0x0;
    *(uint8_t*)0x600000002922 = 0x0;
    *(uint8_t*)0x600000002921 = 0x0;
    *(uint128_t*)0x600000002920 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t451;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000293f = 0x0;
    *(uint8_t*)0x60000000293e = 0x0;
    *(uint8_t*)0x60000000293d = 0x0;
    *(uint8_t*)0x60000000293c = 0x0;
    *(uint8_t*)0x60000000293b = 0x0;
    *(uint8_t*)0x60000000293a = 0x0;
    *(uint8_t*)0x600000002939 = 0x0;
    *(uint8_t*)0x600000002938 = 0x0;
    *(uint8_t*)0x600000002937 = 0x0;
    *(uint8_t*)0x600000002936 = 0x0;
    *(uint8_t*)0x600000002935 = 0x0;
    *(uint8_t*)0x600000002934 = 0x0;
    *(uint8_t*)0x600000002933 = 0x0;
    *(uint8_t*)0x600000002932 = 0x0;
    *(uint8_t*)0x600000002931 = 0x0;
    *(uint128_t*)0x600000002930 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000294f = 0x0;
    *(uint8_t*)0x60000000294e = 0x0;
    *(uint8_t*)0x60000000294d = 0x0;
    *(uint8_t*)0x60000000294c = 0x0;
    *(uint8_t*)0x60000000294b = 0x0;
    *(uint8_t*)0x60000000294a = 0x0;
    *(uint8_t*)0x600000002949 = 0x0;
    *(uint8_t*)0x600000002948 = 0x0;
    *(uint8_t*)0x600000002947 = 0x0;
    *(uint8_t*)0x600000002946 = 0x0;
    *(uint8_t*)0x600000002945 = 0x0;
    *(uint8_t*)0x600000002944 = 0x0;
    *(uint8_t*)0x600000002943 = 0x0;
    *(uint8_t*)0x600000002942 = 0x0;
    *(uint8_t*)0x600000002941 = 0x0;
    *(uint128_t*)0x600000002940 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000295f = 0x0;
    *(uint8_t*)0x60000000295e = 0x0;
    *(uint8_t*)0x60000000295d = 0x0;
    *(uint8_t*)0x60000000295c = 0x0;
    *(uint8_t*)0x60000000295b = 0x0;
    *(uint8_t*)0x60000000295a = 0x0;
    *(uint8_t*)0x600000002959 = 0x0;
    *(uint8_t*)0x600000002958 = 0x0;
    *(uint8_t*)0x600000002957 = 0x0;
    *(uint8_t*)0x600000002956 = 0x0;
    *(uint8_t*)0x600000002955 = 0x0;
    *(uint8_t*)0x600000002954 = 0x0;
    *(uint8_t*)0x600000002953 = 0x0;
    *(uint8_t*)0x600000002952 = 0x0;
    *(uint8_t*)0x600000002951 = 0x0;
    *(uint128_t*)0x600000002950 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000296f = 0x0;
    *(uint8_t*)0x60000000296e = 0x0;
    *(uint8_t*)0x60000000296d = 0x0;
    *(uint8_t*)0x60000000296c = 0x0;
    *(uint8_t*)0x60000000296b = 0x0;
    *(uint8_t*)0x60000000296a = 0x0;
    *(uint8_t*)0x600000002969 = 0x0;
    *(uint8_t*)0x600000002968 = 0x0;
    *(uint8_t*)0x600000002967 = 0x0;
    *(uint8_t*)0x600000002966 = 0x0;
    *(uint8_t*)0x600000002965 = 0x0;
    *(uint8_t*)0x600000002964 = 0x0;
    *(uint8_t*)0x600000002963 = 0x0;
    *(uint8_t*)0x600000002962 = 0x0;
    *(uint8_t*)0x600000002961 = 0x0;
    *(uint128_t*)0x600000002960 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000297f = 0x0;
    *(uint8_t*)0x60000000297e = 0x0;
    *(uint8_t*)0x60000000297d = 0x0;
    *(uint8_t*)0x60000000297c = 0x0;
    *(uint8_t*)0x60000000297b = 0x0;
    *(uint8_t*)0x60000000297a = 0x0;
    *(uint8_t*)0x600000002979 = 0x0;
    *(uint8_t*)0x600000002978 = 0x0;
    *(uint8_t*)0x600000002977 = 0x0;
    *(uint8_t*)0x600000002976 = 0x0;
    *(uint8_t*)0x600000002975 = 0x0;
    *(uint8_t*)0x600000002974 = 0x0;
    *(uint8_t*)0x600000002973 = 0x0;
    *(uint8_t*)0x600000002972 = 0x0;
    *(uint8_t*)0x600000002971 = 0x0;
    *(uint128_t*)0x600000002970 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000298f = 0x0;
    *(uint8_t*)0x60000000298e = 0x0;
    *(uint8_t*)0x60000000298d = 0x0;
    *(uint8_t*)0x60000000298c = 0x0;
    *(uint8_t*)0x60000000298b = 0x0;
    *(uint8_t*)0x60000000298a = 0x0;
    *(uint8_t*)0x600000002989 = 0x0;
    *(uint8_t*)0x600000002988 = 0x0;
    *(uint8_t*)0x600000002987 = 0x0;
    *(uint8_t*)0x600000002986 = 0x0;
    *(uint8_t*)0x600000002985 = 0x0;
    *(uint8_t*)0x600000002984 = 0x0;
    *(uint8_t*)0x600000002983 = 0x0;
    *(uint8_t*)0x600000002982 = 0x0;
    *(uint8_t*)0x600000002981 = 0x0;
    *(uint128_t*)0x600000002980 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000299f = 0x0;
    *(uint8_t*)0x60000000299e = 0x0;
    *(uint8_t*)0x60000000299d = 0x0;
    *(uint8_t*)0x60000000299c = 0x0;
    *(uint8_t*)0x60000000299b = 0x0;
    *(uint8_t*)0x60000000299a = 0x0;
    *(uint8_t*)0x600000002999 = 0x0;
    *(uint8_t*)0x600000002998 = 0x0;
    *(uint8_t*)0x600000002997 = 0x0;
    *(uint8_t*)0x600000002996 = 0x0;
    *(uint8_t*)0x600000002995 = 0x0;
    *(uint8_t*)0x600000002994 = 0x0;
    *(uint8_t*)0x600000002993 = 0x0;
    *(uint8_t*)0x600000002992 = 0x0;
    *(uint8_t*)0x600000002991 = 0x0;
    *(uint128_t*)0x600000002990 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000029af = 0x0;
    *(uint8_t*)0x6000000029ae = 0x0;
    *(uint8_t*)0x6000000029ad = 0x0;
    *(uint8_t*)0x6000000029ac = 0x0;
    *(uint8_t*)0x6000000029ab = 0x0;
    *(uint8_t*)0x6000000029aa = 0x0;
    *(uint8_t*)0x6000000029a9 = 0x0;
    *(uint8_t*)0x6000000029a8 = 0x0;
    *(uint8_t*)0x6000000029a7 = 0x0;
    *(uint8_t*)0x6000000029a6 = 0x0;
    *(uint8_t*)0x6000000029a5 = 0x0;
    *(uint8_t*)0x6000000029a4 = 0x0;
    *(uint8_t*)0x6000000029a3 = 0x0;
    *(uint8_t*)0x6000000029a2 = 0x0;
    *(uint8_t*)0x6000000029a1 = 0x0;
    *(uint128_t*)0x6000000029a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t454;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000029bf = 0x0;
    *(uint8_t*)0x6000000029be = 0x0;
    *(uint8_t*)0x6000000029bd = 0x0;
    *(uint8_t*)0x6000000029bc = 0x0;
    *(uint8_t*)0x6000000029bb = 0x0;
    *(uint8_t*)0x6000000029ba = 0x0;
    *(uint8_t*)0x6000000029b9 = 0x0;
    *(uint8_t*)0x6000000029b8 = 0x0;
    *(uint8_t*)0x6000000029b7 = 0x0;
    *(uint8_t*)0x6000000029b6 = 0x0;
    *(uint8_t*)0x6000000029b5 = 0x0;
    *(uint8_t*)0x6000000029b4 = 0x0;
    *(uint8_t*)0x6000000029b3 = 0x0;
    *(uint8_t*)0x6000000029b2 = 0x0;
    *(uint8_t*)0x6000000029b1 = 0x0;
    *(uint128_t*)0x6000000029b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000029cf = 0x0;
    *(uint8_t*)0x6000000029ce = 0x0;
    *(uint8_t*)0x6000000029cd = 0x0;
    *(uint8_t*)0x6000000029cc = 0x0;
    *(uint8_t*)0x6000000029cb = 0x0;
    *(uint8_t*)0x6000000029ca = 0x0;
    *(uint8_t*)0x6000000029c9 = 0x0;
    *(uint8_t*)0x6000000029c8 = 0x0;
    *(uint8_t*)0x6000000029c7 = 0x0;
    *(uint8_t*)0x6000000029c6 = 0x0;
    *(uint8_t*)0x6000000029c5 = 0x0;
    *(uint8_t*)0x6000000029c4 = 0x0;
    *(uint8_t*)0x6000000029c3 = 0x0;
    *(uint8_t*)0x6000000029c2 = 0x0;
    *(uint8_t*)0x6000000029c1 = 0x0;
    *(uint128_t*)0x6000000029c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000029df = 0x0;
    *(uint8_t*)0x6000000029de = 0x0;
    *(uint8_t*)0x6000000029dd = 0x0;
    *(uint8_t*)0x6000000029dc = 0x0;
    *(uint8_t*)0x6000000029db = 0x0;
    *(uint8_t*)0x6000000029da = 0x0;
    *(uint8_t*)0x6000000029d9 = 0x0;
    *(uint8_t*)0x6000000029d8 = 0x0;
    *(uint8_t*)0x6000000029d7 = 0x0;
    *(uint8_t*)0x6000000029d6 = 0x0;
    *(uint8_t*)0x6000000029d5 = 0x0;
    *(uint8_t*)0x6000000029d4 = 0x0;
    *(uint8_t*)0x6000000029d3 = 0x0;
    *(uint8_t*)0x6000000029d2 = 0x0;
    *(uint8_t*)0x6000000029d1 = 0x0;
    *(uint128_t*)0x6000000029d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000029ef = 0x0;
    *(uint8_t*)0x6000000029ee = 0x0;
    *(uint8_t*)0x6000000029ed = 0x0;
    *(uint8_t*)0x6000000029ec = 0x0;
    *(uint8_t*)0x6000000029eb = 0x0;
    *(uint8_t*)0x6000000029ea = 0x0;
    *(uint8_t*)0x6000000029e9 = 0x0;
    *(uint8_t*)0x6000000029e8 = 0x0;
    *(uint8_t*)0x6000000029e7 = 0x0;
    *(uint8_t*)0x6000000029e6 = 0x0;
    *(uint8_t*)0x6000000029e5 = 0x0;
    *(uint8_t*)0x6000000029e4 = 0x0;
    *(uint8_t*)0x6000000029e3 = 0x0;
    *(uint8_t*)0x6000000029e2 = 0x0;
    *(uint8_t*)0x6000000029e1 = 0x0;
    *(uint128_t*)0x6000000029e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000029ff = 0x0;
    *(uint8_t*)0x6000000029fe = 0x0;
    *(uint8_t*)0x6000000029fd = 0x0;
    *(uint8_t*)0x6000000029fc = 0x0;
    *(uint8_t*)0x6000000029fb = 0x0;
    *(uint8_t*)0x6000000029fa = 0x0;
    *(uint8_t*)0x6000000029f9 = 0x0;
    *(uint8_t*)0x6000000029f8 = 0x0;
    *(uint8_t*)0x6000000029f7 = 0x0;
    *(uint8_t*)0x6000000029f6 = 0x0;
    *(uint8_t*)0x6000000029f5 = 0x0;
    *(uint8_t*)0x6000000029f4 = 0x0;
    *(uint8_t*)0x6000000029f3 = 0x0;
    *(uint8_t*)0x6000000029f2 = 0x0;
    *(uint8_t*)0x6000000029f1 = 0x0;
    *(uint128_t*)0x6000000029f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002a0f = 0x0;
    *(uint8_t*)0x600000002a0e = 0x0;
    *(uint8_t*)0x600000002a0d = 0x0;
    *(uint8_t*)0x600000002a0c = 0x0;
    *(uint8_t*)0x600000002a0b = 0x0;
    *(uint8_t*)0x600000002a0a = 0x0;
    *(uint8_t*)0x600000002a09 = 0x0;
    *(uint8_t*)0x600000002a08 = 0x0;
    *(uint8_t*)0x600000002a07 = 0x0;
    *(uint8_t*)0x600000002a06 = 0x0;
    *(uint8_t*)0x600000002a05 = 0x0;
    *(uint8_t*)0x600000002a04 = 0x0;
    *(uint8_t*)0x600000002a03 = 0x0;
    *(uint8_t*)0x600000002a02 = 0x0;
    *(uint8_t*)0x600000002a01 = 0x0;
    *(uint128_t*)0x600000002a00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002a1f = 0x0;
    *(uint8_t*)0x600000002a1e = 0x0;
    *(uint8_t*)0x600000002a1d = 0x0;
    *(uint8_t*)0x600000002a1c = 0x0;
    *(uint8_t*)0x600000002a1b = 0x0;
    *(uint8_t*)0x600000002a1a = 0x0;
    *(uint8_t*)0x600000002a19 = 0x0;
    *(uint8_t*)0x600000002a18 = 0x0;
    *(uint8_t*)0x600000002a17 = 0x0;
    *(uint8_t*)0x600000002a16 = 0x0;
    *(uint8_t*)0x600000002a15 = 0x0;
    *(uint8_t*)0x600000002a14 = 0x0;
    *(uint8_t*)0x600000002a13 = 0x0;
    *(uint8_t*)0x600000002a12 = 0x0;
    *(uint8_t*)0x600000002a11 = 0x0;
    *(uint128_t*)0x600000002a10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002a2f = 0x0;
    *(uint8_t*)0x600000002a2e = 0x0;
    *(uint8_t*)0x600000002a2d = 0x0;
    *(uint8_t*)0x600000002a2c = 0x0;
    *(uint8_t*)0x600000002a2b = 0x0;
    *(uint8_t*)0x600000002a2a = 0x0;
    *(uint8_t*)0x600000002a29 = 0x0;
    *(uint8_t*)0x600000002a28 = 0x0;
    *(uint8_t*)0x600000002a27 = 0x0;
    *(uint8_t*)0x600000002a26 = 0x0;
    *(uint8_t*)0x600000002a25 = 0x0;
    *(uint8_t*)0x600000002a24 = 0x0;
    *(uint8_t*)0x600000002a23 = 0x0;
    *(uint8_t*)0x600000002a22 = 0x0;
    *(uint8_t*)0x600000002a21 = 0x0;
    *(uint128_t*)0x600000002a20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t457;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002a3f = 0x0;
    *(uint8_t*)0x600000002a3e = 0x0;
    *(uint8_t*)0x600000002a3d = 0x0;
    *(uint8_t*)0x600000002a3c = 0x0;
    *(uint8_t*)0x600000002a3b = 0x0;
    *(uint8_t*)0x600000002a3a = 0x0;
    *(uint8_t*)0x600000002a39 = 0x0;
    *(uint8_t*)0x600000002a38 = 0x0;
    *(uint8_t*)0x600000002a37 = 0x0;
    *(uint8_t*)0x600000002a36 = 0x0;
    *(uint8_t*)0x600000002a35 = 0x0;
    *(uint8_t*)0x600000002a34 = 0x0;
    *(uint8_t*)0x600000002a33 = 0x0;
    *(uint8_t*)0x600000002a32 = 0x0;
    *(uint8_t*)0x600000002a31 = 0x0;
    *(uint128_t*)0x600000002a30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002a4f = 0x0;
    *(uint8_t*)0x600000002a4e = 0x0;
    *(uint8_t*)0x600000002a4d = 0x0;
    *(uint8_t*)0x600000002a4c = 0x0;
    *(uint8_t*)0x600000002a4b = 0x0;
    *(uint8_t*)0x600000002a4a = 0x0;
    *(uint8_t*)0x600000002a49 = 0x0;
    *(uint8_t*)0x600000002a48 = 0x0;
    *(uint8_t*)0x600000002a47 = 0x0;
    *(uint8_t*)0x600000002a46 = 0x0;
    *(uint8_t*)0x600000002a45 = 0x0;
    *(uint8_t*)0x600000002a44 = 0x0;
    *(uint8_t*)0x600000002a43 = 0x0;
    *(uint8_t*)0x600000002a42 = 0x0;
    *(uint8_t*)0x600000002a41 = 0x0;
    *(uint128_t*)0x600000002a40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002a5f = 0x0;
    *(uint8_t*)0x600000002a5e = 0x0;
    *(uint8_t*)0x600000002a5d = 0x0;
    *(uint8_t*)0x600000002a5c = 0x0;
    *(uint8_t*)0x600000002a5b = 0x0;
    *(uint8_t*)0x600000002a5a = 0x0;
    *(uint8_t*)0x600000002a59 = 0x0;
    *(uint8_t*)0x600000002a58 = 0x0;
    *(uint8_t*)0x600000002a57 = 0x0;
    *(uint8_t*)0x600000002a56 = 0x0;
    *(uint8_t*)0x600000002a55 = 0x0;
    *(uint8_t*)0x600000002a54 = 0x0;
    *(uint8_t*)0x600000002a53 = 0x0;
    *(uint8_t*)0x600000002a52 = 0x0;
    *(uint8_t*)0x600000002a51 = 0x0;
    *(uint128_t*)0x600000002a50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002a6f = 0x0;
    *(uint8_t*)0x600000002a6e = 0x0;
    *(uint8_t*)0x600000002a6d = 0x0;
    *(uint8_t*)0x600000002a6c = 0x0;
    *(uint8_t*)0x600000002a6b = 0x0;
    *(uint8_t*)0x600000002a6a = 0x0;
    *(uint8_t*)0x600000002a69 = 0x0;
    *(uint8_t*)0x600000002a68 = 0x0;
    *(uint8_t*)0x600000002a67 = 0x0;
    *(uint8_t*)0x600000002a66 = 0x0;
    *(uint8_t*)0x600000002a65 = 0x0;
    *(uint8_t*)0x600000002a64 = 0x0;
    *(uint8_t*)0x600000002a63 = 0x0;
    *(uint8_t*)0x600000002a62 = 0x0;
    *(uint8_t*)0x600000002a61 = 0x0;
    *(uint128_t*)0x600000002a60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002a7f = 0x0;
    *(uint8_t*)0x600000002a7e = 0x0;
    *(uint8_t*)0x600000002a7d = 0x0;
    *(uint8_t*)0x600000002a7c = 0x0;
    *(uint8_t*)0x600000002a7b = 0x0;
    *(uint8_t*)0x600000002a7a = 0x0;
    *(uint8_t*)0x600000002a79 = 0x0;
    *(uint8_t*)0x600000002a78 = 0x0;
    *(uint8_t*)0x600000002a77 = 0x0;
    *(uint8_t*)0x600000002a76 = 0x0;
    *(uint8_t*)0x600000002a75 = 0x0;
    *(uint8_t*)0x600000002a74 = 0x0;
    *(uint8_t*)0x600000002a73 = 0x0;
    *(uint8_t*)0x600000002a72 = 0x0;
    *(uint8_t*)0x600000002a71 = 0x0;
    *(uint128_t*)0x600000002a70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002a8f = 0x0;
    *(uint8_t*)0x600000002a8e = 0x0;
    *(uint8_t*)0x600000002a8d = 0x0;
    *(uint8_t*)0x600000002a8c = 0x0;
    *(uint8_t*)0x600000002a8b = 0x0;
    *(uint8_t*)0x600000002a8a = 0x0;
    *(uint8_t*)0x600000002a89 = 0x0;
    *(uint8_t*)0x600000002a88 = 0x0;
    *(uint8_t*)0x600000002a87 = 0x0;
    *(uint8_t*)0x600000002a86 = 0x0;
    *(uint8_t*)0x600000002a85 = 0x0;
    *(uint8_t*)0x600000002a84 = 0x0;
    *(uint8_t*)0x600000002a83 = 0x0;
    *(uint8_t*)0x600000002a82 = 0x0;
    *(uint8_t*)0x600000002a81 = 0x0;
    *(uint128_t*)0x600000002a80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002a9f = 0x0;
    *(uint8_t*)0x600000002a9e = 0x0;
    *(uint8_t*)0x600000002a9d = 0x0;
    *(uint8_t*)0x600000002a9c = 0x0;
    *(uint8_t*)0x600000002a9b = 0x0;
    *(uint8_t*)0x600000002a9a = 0x0;
    *(uint8_t*)0x600000002a99 = 0x0;
    *(uint8_t*)0x600000002a98 = 0x0;
    *(uint8_t*)0x600000002a97 = 0x0;
    *(uint8_t*)0x600000002a96 = 0x0;
    *(uint8_t*)0x600000002a95 = 0x0;
    *(uint8_t*)0x600000002a94 = 0x0;
    *(uint8_t*)0x600000002a93 = 0x0;
    *(uint8_t*)0x600000002a92 = 0x0;
    *(uint8_t*)0x600000002a91 = 0x0;
    *(uint128_t*)0x600000002a90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002aaf = 0x0;
    *(uint8_t*)0x600000002aae = 0x0;
    *(uint8_t*)0x600000002aad = 0x0;
    *(uint8_t*)0x600000002aac = 0x0;
    *(uint8_t*)0x600000002aab = 0x0;
    *(uint8_t*)0x600000002aaa = 0x0;
    *(uint8_t*)0x600000002aa9 = 0x0;
    *(uint8_t*)0x600000002aa8 = 0x0;
    *(uint8_t*)0x600000002aa7 = 0x0;
    *(uint8_t*)0x600000002aa6 = 0x0;
    *(uint8_t*)0x600000002aa5 = 0x0;
    *(uint8_t*)0x600000002aa4 = 0x0;
    *(uint8_t*)0x600000002aa3 = 0x0;
    *(uint8_t*)0x600000002aa2 = 0x0;
    *(uint8_t*)0x600000002aa1 = 0x0;
    *(uint128_t*)0x600000002aa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t460;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002abf = 0x0;
    *(uint8_t*)0x600000002abe = 0x0;
    *(uint8_t*)0x600000002abd = 0x0;
    *(uint8_t*)0x600000002abc = 0x0;
    *(uint8_t*)0x600000002abb = 0x0;
    *(uint8_t*)0x600000002aba = 0x0;
    *(uint8_t*)0x600000002ab9 = 0x0;
    *(uint8_t*)0x600000002ab8 = 0x0;
    *(uint8_t*)0x600000002ab7 = 0x0;
    *(uint8_t*)0x600000002ab6 = 0x0;
    *(uint8_t*)0x600000002ab5 = 0x0;
    *(uint8_t*)0x600000002ab4 = 0x0;
    *(uint8_t*)0x600000002ab3 = 0x0;
    *(uint8_t*)0x600000002ab2 = 0x0;
    *(uint8_t*)0x600000002ab1 = 0x0;
    *(uint128_t*)0x600000002ab0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002acf = 0x0;
    *(uint8_t*)0x600000002ace = 0x0;
    *(uint8_t*)0x600000002acd = 0x0;
    *(uint8_t*)0x600000002acc = 0x0;
    *(uint8_t*)0x600000002acb = 0x0;
    *(uint8_t*)0x600000002aca = 0x0;
    *(uint8_t*)0x600000002ac9 = 0x0;
    *(uint8_t*)0x600000002ac8 = 0x0;
    *(uint8_t*)0x600000002ac7 = 0x0;
    *(uint8_t*)0x600000002ac6 = 0x0;
    *(uint8_t*)0x600000002ac5 = 0x0;
    *(uint8_t*)0x600000002ac4 = 0x0;
    *(uint8_t*)0x600000002ac3 = 0x0;
    *(uint8_t*)0x600000002ac2 = 0x0;
    *(uint8_t*)0x600000002ac1 = 0x0;
    *(uint128_t*)0x600000002ac0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002adf = 0x0;
    *(uint8_t*)0x600000002ade = 0x0;
    *(uint8_t*)0x600000002add = 0x0;
    *(uint8_t*)0x600000002adc = 0x0;
    *(uint8_t*)0x600000002adb = 0x0;
    *(uint8_t*)0x600000002ada = 0x0;
    *(uint8_t*)0x600000002ad9 = 0x0;
    *(uint8_t*)0x600000002ad8 = 0x0;
    *(uint8_t*)0x600000002ad7 = 0x0;
    *(uint8_t*)0x600000002ad6 = 0x0;
    *(uint8_t*)0x600000002ad5 = 0x0;
    *(uint8_t*)0x600000002ad4 = 0x0;
    *(uint8_t*)0x600000002ad3 = 0x0;
    *(uint8_t*)0x600000002ad2 = 0x0;
    *(uint8_t*)0x600000002ad1 = 0x0;
    *(uint128_t*)0x600000002ad0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002aef = 0x0;
    *(uint8_t*)0x600000002aee = 0x0;
    *(uint8_t*)0x600000002aed = 0x0;
    *(uint8_t*)0x600000002aec = 0x0;
    *(uint8_t*)0x600000002aeb = 0x0;
    *(uint8_t*)0x600000002aea = 0x0;
    *(uint8_t*)0x600000002ae9 = 0x0;
    *(uint8_t*)0x600000002ae8 = 0x0;
    *(uint8_t*)0x600000002ae7 = 0x0;
    *(uint8_t*)0x600000002ae6 = 0x0;
    *(uint8_t*)0x600000002ae5 = 0x0;
    *(uint8_t*)0x600000002ae4 = 0x0;
    *(uint8_t*)0x600000002ae3 = 0x0;
    *(uint8_t*)0x600000002ae2 = 0x0;
    *(uint8_t*)0x600000002ae1 = 0x0;
    *(uint128_t*)0x600000002ae0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002aff = 0x0;
    *(uint8_t*)0x600000002afe = 0x0;
    *(uint8_t*)0x600000002afd = 0x0;
    *(uint8_t*)0x600000002afc = 0x0;
    *(uint8_t*)0x600000002afb = 0x0;
    *(uint8_t*)0x600000002afa = 0x0;
    *(uint8_t*)0x600000002af9 = 0x0;
    *(uint8_t*)0x600000002af8 = 0x0;
    *(uint8_t*)0x600000002af7 = 0x0;
    *(uint8_t*)0x600000002af6 = 0x0;
    *(uint8_t*)0x600000002af5 = 0x0;
    *(uint8_t*)0x600000002af4 = 0x0;
    *(uint8_t*)0x600000002af3 = 0x0;
    *(uint8_t*)0x600000002af2 = 0x0;
    *(uint8_t*)0x600000002af1 = 0x0;
    *(uint128_t*)0x600000002af0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002b0f = 0x0;
    *(uint8_t*)0x600000002b0e = 0x0;
    *(uint8_t*)0x600000002b0d = 0x0;
    *(uint8_t*)0x600000002b0c = 0x0;
    *(uint8_t*)0x600000002b0b = 0x0;
    *(uint8_t*)0x600000002b0a = 0x0;
    *(uint8_t*)0x600000002b09 = 0x0;
    *(uint8_t*)0x600000002b08 = 0x0;
    *(uint8_t*)0x600000002b07 = 0x0;
    *(uint8_t*)0x600000002b06 = 0x0;
    *(uint8_t*)0x600000002b05 = 0x0;
    *(uint8_t*)0x600000002b04 = 0x0;
    *(uint8_t*)0x600000002b03 = 0x0;
    *(uint8_t*)0x600000002b02 = 0x0;
    *(uint8_t*)0x600000002b01 = 0x0;
    *(uint128_t*)0x600000002b00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002b1f = 0x0;
    *(uint8_t*)0x600000002b1e = 0x0;
    *(uint8_t*)0x600000002b1d = 0x0;
    *(uint8_t*)0x600000002b1c = 0x0;
    *(uint8_t*)0x600000002b1b = 0x0;
    *(uint8_t*)0x600000002b1a = 0x0;
    *(uint8_t*)0x600000002b19 = 0x0;
    *(uint8_t*)0x600000002b18 = 0x0;
    *(uint8_t*)0x600000002b17 = 0x0;
    *(uint8_t*)0x600000002b16 = 0x0;
    *(uint8_t*)0x600000002b15 = 0x0;
    *(uint8_t*)0x600000002b14 = 0x0;
    *(uint8_t*)0x600000002b13 = 0x0;
    *(uint8_t*)0x600000002b12 = 0x0;
    *(uint8_t*)0x600000002b11 = 0x0;
    *(uint128_t*)0x600000002b10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002b2f = 0x0;
    *(uint8_t*)0x600000002b2e = 0x0;
    *(uint8_t*)0x600000002b2d = 0x0;
    *(uint8_t*)0x600000002b2c = 0x0;
    *(uint8_t*)0x600000002b2b = 0x0;
    *(uint8_t*)0x600000002b2a = 0x0;
    *(uint8_t*)0x600000002b29 = 0x0;
    *(uint8_t*)0x600000002b28 = 0x0;
    *(uint8_t*)0x600000002b27 = 0x0;
    *(uint8_t*)0x600000002b26 = 0x0;
    *(uint8_t*)0x600000002b25 = 0x0;
    *(uint8_t*)0x600000002b24 = 0x0;
    *(uint8_t*)0x600000002b23 = 0x0;
    *(uint8_t*)0x600000002b22 = 0x0;
    *(uint8_t*)0x600000002b21 = 0x0;
    *(uint128_t*)0x600000002b20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t463;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002b3f = 0x0;
    *(uint8_t*)0x600000002b3e = 0x0;
    *(uint8_t*)0x600000002b3d = 0x0;
    *(uint8_t*)0x600000002b3c = 0x0;
    *(uint8_t*)0x600000002b3b = 0x0;
    *(uint8_t*)0x600000002b3a = 0x0;
    *(uint8_t*)0x600000002b39 = 0x0;
    *(uint8_t*)0x600000002b38 = 0x0;
    *(uint8_t*)0x600000002b37 = 0x0;
    *(uint8_t*)0x600000002b36 = 0x0;
    *(uint8_t*)0x600000002b35 = 0x0;
    *(uint8_t*)0x600000002b34 = 0x0;
    *(uint8_t*)0x600000002b33 = 0x0;
    *(uint8_t*)0x600000002b32 = 0x0;
    *(uint8_t*)0x600000002b31 = 0x0;
    *(uint128_t*)0x600000002b30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002b4f = 0x0;
    *(uint8_t*)0x600000002b4e = 0x0;
    *(uint8_t*)0x600000002b4d = 0x0;
    *(uint8_t*)0x600000002b4c = 0x0;
    *(uint8_t*)0x600000002b4b = 0x0;
    *(uint8_t*)0x600000002b4a = 0x0;
    *(uint8_t*)0x600000002b49 = 0x0;
    *(uint8_t*)0x600000002b48 = 0x0;
    *(uint8_t*)0x600000002b47 = 0x0;
    *(uint8_t*)0x600000002b46 = 0x0;
    *(uint8_t*)0x600000002b45 = 0x0;
    *(uint8_t*)0x600000002b44 = 0x0;
    *(uint8_t*)0x600000002b43 = 0x0;
    *(uint8_t*)0x600000002b42 = 0x0;
    *(uint8_t*)0x600000002b41 = 0x0;
    *(uint128_t*)0x600000002b40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002b5f = 0x0;
    *(uint8_t*)0x600000002b5e = 0x0;
    *(uint8_t*)0x600000002b5d = 0x0;
    *(uint8_t*)0x600000002b5c = 0x0;
    *(uint8_t*)0x600000002b5b = 0x0;
    *(uint8_t*)0x600000002b5a = 0x0;
    *(uint8_t*)0x600000002b59 = 0x0;
    *(uint8_t*)0x600000002b58 = 0x0;
    *(uint8_t*)0x600000002b57 = 0x0;
    *(uint8_t*)0x600000002b56 = 0x0;
    *(uint8_t*)0x600000002b55 = 0x0;
    *(uint8_t*)0x600000002b54 = 0x0;
    *(uint8_t*)0x600000002b53 = 0x0;
    *(uint8_t*)0x600000002b52 = 0x0;
    *(uint8_t*)0x600000002b51 = 0x0;
    *(uint128_t*)0x600000002b50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002b6f = 0x0;
    *(uint8_t*)0x600000002b6e = 0x0;
    *(uint8_t*)0x600000002b6d = 0x0;
    *(uint8_t*)0x600000002b6c = 0x0;
    *(uint8_t*)0x600000002b6b = 0x0;
    *(uint8_t*)0x600000002b6a = 0x0;
    *(uint8_t*)0x600000002b69 = 0x0;
    *(uint8_t*)0x600000002b68 = 0x0;
    *(uint8_t*)0x600000002b67 = 0x0;
    *(uint8_t*)0x600000002b66 = 0x0;
    *(uint8_t*)0x600000002b65 = 0x0;
    *(uint8_t*)0x600000002b64 = 0x0;
    *(uint8_t*)0x600000002b63 = 0x0;
    *(uint8_t*)0x600000002b62 = 0x0;
    *(uint8_t*)0x600000002b61 = 0x0;
    *(uint128_t*)0x600000002b60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002b7f = 0x0;
    *(uint8_t*)0x600000002b7e = 0x0;
    *(uint8_t*)0x600000002b7d = 0x0;
    *(uint8_t*)0x600000002b7c = 0x0;
    *(uint8_t*)0x600000002b7b = 0x0;
    *(uint8_t*)0x600000002b7a = 0x0;
    *(uint8_t*)0x600000002b79 = 0x0;
    *(uint8_t*)0x600000002b78 = 0x0;
    *(uint8_t*)0x600000002b77 = 0x0;
    *(uint8_t*)0x600000002b76 = 0x0;
    *(uint8_t*)0x600000002b75 = 0x0;
    *(uint8_t*)0x600000002b74 = 0x0;
    *(uint8_t*)0x600000002b73 = 0x0;
    *(uint8_t*)0x600000002b72 = 0x0;
    *(uint8_t*)0x600000002b71 = 0x0;
    *(uint128_t*)0x600000002b70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002b8f = 0x0;
    *(uint8_t*)0x600000002b8e = 0x0;
    *(uint8_t*)0x600000002b8d = 0x0;
    *(uint8_t*)0x600000002b8c = 0x0;
    *(uint8_t*)0x600000002b8b = 0x0;
    *(uint8_t*)0x600000002b8a = 0x0;
    *(uint8_t*)0x600000002b89 = 0x0;
    *(uint8_t*)0x600000002b88 = 0x0;
    *(uint8_t*)0x600000002b87 = 0x0;
    *(uint8_t*)0x600000002b86 = 0x0;
    *(uint8_t*)0x600000002b85 = 0x0;
    *(uint8_t*)0x600000002b84 = 0x0;
    *(uint8_t*)0x600000002b83 = 0x0;
    *(uint8_t*)0x600000002b82 = 0x0;
    *(uint8_t*)0x600000002b81 = 0x0;
    *(uint128_t*)0x600000002b80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002b9f = 0x0;
    *(uint8_t*)0x600000002b9e = 0x0;
    *(uint8_t*)0x600000002b9d = 0x0;
    *(uint8_t*)0x600000002b9c = 0x0;
    *(uint8_t*)0x600000002b9b = 0x0;
    *(uint8_t*)0x600000002b9a = 0x0;
    *(uint8_t*)0x600000002b99 = 0x0;
    *(uint8_t*)0x600000002b98 = 0x0;
    *(uint8_t*)0x600000002b97 = 0x0;
    *(uint8_t*)0x600000002b96 = 0x0;
    *(uint8_t*)0x600000002b95 = 0x0;
    *(uint8_t*)0x600000002b94 = 0x0;
    *(uint8_t*)0x600000002b93 = 0x0;
    *(uint8_t*)0x600000002b92 = 0x0;
    *(uint8_t*)0x600000002b91 = 0x0;
    *(uint128_t*)0x600000002b90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002baf = 0x0;
    *(uint8_t*)0x600000002bae = 0x0;
    *(uint8_t*)0x600000002bad = 0x0;
    *(uint8_t*)0x600000002bac = 0x0;
    *(uint8_t*)0x600000002bab = 0x0;
    *(uint8_t*)0x600000002baa = 0x0;
    *(uint8_t*)0x600000002ba9 = 0x0;
    *(uint8_t*)0x600000002ba8 = 0x0;
    *(uint8_t*)0x600000002ba7 = 0x0;
    *(uint8_t*)0x600000002ba6 = 0x0;
    *(uint8_t*)0x600000002ba5 = 0x0;
    *(uint8_t*)0x600000002ba4 = 0x0;
    *(uint8_t*)0x600000002ba3 = 0x0;
    *(uint8_t*)0x600000002ba2 = 0x0;
    *(uint8_t*)0x600000002ba1 = 0x0;
    *(uint128_t*)0x600000002ba0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t466;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002bbf = 0x0;
    *(uint8_t*)0x600000002bbe = 0x0;
    *(uint8_t*)0x600000002bbd = 0x0;
    *(uint8_t*)0x600000002bbc = 0x0;
    *(uint8_t*)0x600000002bbb = 0x0;
    *(uint8_t*)0x600000002bba = 0x0;
    *(uint8_t*)0x600000002bb9 = 0x0;
    *(uint8_t*)0x600000002bb8 = 0x0;
    *(uint8_t*)0x600000002bb7 = 0x0;
    *(uint8_t*)0x600000002bb6 = 0x0;
    *(uint8_t*)0x600000002bb5 = 0x0;
    *(uint8_t*)0x600000002bb4 = 0x0;
    *(uint8_t*)0x600000002bb3 = 0x0;
    *(uint8_t*)0x600000002bb2 = 0x0;
    *(uint8_t*)0x600000002bb1 = 0x0;
    *(uint128_t*)0x600000002bb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002bcf = 0x0;
    *(uint8_t*)0x600000002bce = 0x0;
    *(uint8_t*)0x600000002bcd = 0x0;
    *(uint8_t*)0x600000002bcc = 0x0;
    *(uint8_t*)0x600000002bcb = 0x0;
    *(uint8_t*)0x600000002bca = 0x0;
    *(uint8_t*)0x600000002bc9 = 0x0;
    *(uint8_t*)0x600000002bc8 = 0x0;
    *(uint8_t*)0x600000002bc7 = 0x0;
    *(uint8_t*)0x600000002bc6 = 0x0;
    *(uint8_t*)0x600000002bc5 = 0x0;
    *(uint8_t*)0x600000002bc4 = 0x0;
    *(uint8_t*)0x600000002bc3 = 0x0;
    *(uint8_t*)0x600000002bc2 = 0x0;
    *(uint8_t*)0x600000002bc1 = 0x0;
    *(uint128_t*)0x600000002bc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002bdf = 0x0;
    *(uint8_t*)0x600000002bde = 0x0;
    *(uint8_t*)0x600000002bdd = 0x0;
    *(uint8_t*)0x600000002bdc = 0x0;
    *(uint8_t*)0x600000002bdb = 0x0;
    *(uint8_t*)0x600000002bda = 0x0;
    *(uint8_t*)0x600000002bd9 = 0x0;
    *(uint8_t*)0x600000002bd8 = 0x0;
    *(uint8_t*)0x600000002bd7 = 0x0;
    *(uint8_t*)0x600000002bd6 = 0x0;
    *(uint8_t*)0x600000002bd5 = 0x0;
    *(uint8_t*)0x600000002bd4 = 0x0;
    *(uint8_t*)0x600000002bd3 = 0x0;
    *(uint8_t*)0x600000002bd2 = 0x0;
    *(uint8_t*)0x600000002bd1 = 0x0;
    *(uint128_t*)0x600000002bd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002bef = 0x0;
    *(uint8_t*)0x600000002bee = 0x0;
    *(uint8_t*)0x600000002bed = 0x0;
    *(uint8_t*)0x600000002bec = 0x0;
    *(uint8_t*)0x600000002beb = 0x0;
    *(uint8_t*)0x600000002bea = 0x0;
    *(uint8_t*)0x600000002be9 = 0x0;
    *(uint8_t*)0x600000002be8 = 0x0;
    *(uint8_t*)0x600000002be7 = 0x0;
    *(uint8_t*)0x600000002be6 = 0x0;
    *(uint8_t*)0x600000002be5 = 0x0;
    *(uint8_t*)0x600000002be4 = 0x0;
    *(uint8_t*)0x600000002be3 = 0x0;
    *(uint8_t*)0x600000002be2 = 0x0;
    *(uint8_t*)0x600000002be1 = 0x0;
    *(uint128_t*)0x600000002be0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002bff = 0x0;
    *(uint8_t*)0x600000002bfe = 0x0;
    *(uint8_t*)0x600000002bfd = 0x0;
    *(uint8_t*)0x600000002bfc = 0x0;
    *(uint8_t*)0x600000002bfb = 0x0;
    *(uint8_t*)0x600000002bfa = 0x0;
    *(uint8_t*)0x600000002bf9 = 0x0;
    *(uint8_t*)0x600000002bf8 = 0x0;
    *(uint8_t*)0x600000002bf7 = 0x0;
    *(uint8_t*)0x600000002bf6 = 0x0;
    *(uint8_t*)0x600000002bf5 = 0x0;
    *(uint8_t*)0x600000002bf4 = 0x0;
    *(uint8_t*)0x600000002bf3 = 0x0;
    *(uint8_t*)0x600000002bf2 = 0x0;
    *(uint8_t*)0x600000002bf1 = 0x0;
    *(uint128_t*)0x600000002bf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002c0f = 0x0;
    *(uint8_t*)0x600000002c0e = 0x0;
    *(uint8_t*)0x600000002c0d = 0x0;
    *(uint8_t*)0x600000002c0c = 0x0;
    *(uint8_t*)0x600000002c0b = 0x0;
    *(uint8_t*)0x600000002c0a = 0x0;
    *(uint8_t*)0x600000002c09 = 0x0;
    *(uint8_t*)0x600000002c08 = 0x0;
    *(uint8_t*)0x600000002c07 = 0x0;
    *(uint8_t*)0x600000002c06 = 0x0;
    *(uint8_t*)0x600000002c05 = 0x0;
    *(uint8_t*)0x600000002c04 = 0x0;
    *(uint8_t*)0x600000002c03 = 0x0;
    *(uint8_t*)0x600000002c02 = 0x0;
    *(uint8_t*)0x600000002c01 = 0x0;
    *(uint128_t*)0x600000002c00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002c1f = 0x0;
    *(uint8_t*)0x600000002c1e = 0x0;
    *(uint8_t*)0x600000002c1d = 0x0;
    *(uint8_t*)0x600000002c1c = 0x0;
    *(uint8_t*)0x600000002c1b = 0x0;
    *(uint8_t*)0x600000002c1a = 0x0;
    *(uint8_t*)0x600000002c19 = 0x0;
    *(uint8_t*)0x600000002c18 = 0x0;
    *(uint8_t*)0x600000002c17 = 0x0;
    *(uint8_t*)0x600000002c16 = 0x0;
    *(uint8_t*)0x600000002c15 = 0x0;
    *(uint8_t*)0x600000002c14 = 0x0;
    *(uint8_t*)0x600000002c13 = 0x0;
    *(uint8_t*)0x600000002c12 = 0x0;
    *(uint8_t*)0x600000002c11 = 0x0;
    *(uint128_t*)0x600000002c10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002c2f = 0x0;
    *(uint8_t*)0x600000002c2e = 0x0;
    *(uint8_t*)0x600000002c2d = 0x0;
    *(uint8_t*)0x600000002c2c = 0x0;
    *(uint8_t*)0x600000002c2b = 0x0;
    *(uint8_t*)0x600000002c2a = 0x0;
    *(uint8_t*)0x600000002c29 = 0x0;
    *(uint8_t*)0x600000002c28 = 0x0;
    *(uint8_t*)0x600000002c27 = 0x0;
    *(uint8_t*)0x600000002c26 = 0x0;
    *(uint8_t*)0x600000002c25 = 0x0;
    *(uint8_t*)0x600000002c24 = 0x0;
    *(uint8_t*)0x600000002c23 = 0x0;
    *(uint8_t*)0x600000002c22 = 0x0;
    *(uint8_t*)0x600000002c21 = 0x0;
    *(uint128_t*)0x600000002c20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t469;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002c3f = 0x0;
    *(uint8_t*)0x600000002c3e = 0x0;
    *(uint8_t*)0x600000002c3d = 0x0;
    *(uint8_t*)0x600000002c3c = 0x0;
    *(uint8_t*)0x600000002c3b = 0x0;
    *(uint8_t*)0x600000002c3a = 0x0;
    *(uint8_t*)0x600000002c39 = 0x0;
    *(uint8_t*)0x600000002c38 = 0x0;
    *(uint8_t*)0x600000002c37 = 0x0;
    *(uint8_t*)0x600000002c36 = 0x0;
    *(uint8_t*)0x600000002c35 = 0x0;
    *(uint8_t*)0x600000002c34 = 0x0;
    *(uint8_t*)0x600000002c33 = 0x0;
    *(uint8_t*)0x600000002c32 = 0x0;
    *(uint8_t*)0x600000002c31 = 0x0;
    *(uint128_t*)0x600000002c30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002c4f = 0x0;
    *(uint8_t*)0x600000002c4e = 0x0;
    *(uint8_t*)0x600000002c4d = 0x0;
    *(uint8_t*)0x600000002c4c = 0x0;
    *(uint8_t*)0x600000002c4b = 0x0;
    *(uint8_t*)0x600000002c4a = 0x0;
    *(uint8_t*)0x600000002c49 = 0x0;
    *(uint8_t*)0x600000002c48 = 0x0;
    *(uint8_t*)0x600000002c47 = 0x0;
    *(uint8_t*)0x600000002c46 = 0x0;
    *(uint8_t*)0x600000002c45 = 0x0;
    *(uint8_t*)0x600000002c44 = 0x0;
    *(uint8_t*)0x600000002c43 = 0x0;
    *(uint8_t*)0x600000002c42 = 0x0;
    *(uint8_t*)0x600000002c41 = 0x0;
    *(uint128_t*)0x600000002c40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002c5f = 0x0;
    *(uint8_t*)0x600000002c5e = 0x0;
    *(uint8_t*)0x600000002c5d = 0x0;
    *(uint8_t*)0x600000002c5c = 0x0;
    *(uint8_t*)0x600000002c5b = 0x0;
    *(uint8_t*)0x600000002c5a = 0x0;
    *(uint8_t*)0x600000002c59 = 0x0;
    *(uint8_t*)0x600000002c58 = 0x0;
    *(uint8_t*)0x600000002c57 = 0x0;
    *(uint8_t*)0x600000002c56 = 0x0;
    *(uint8_t*)0x600000002c55 = 0x0;
    *(uint8_t*)0x600000002c54 = 0x0;
    *(uint8_t*)0x600000002c53 = 0x0;
    *(uint8_t*)0x600000002c52 = 0x0;
    *(uint8_t*)0x600000002c51 = 0x0;
    *(uint128_t*)0x600000002c50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002c6f = 0x0;
    *(uint8_t*)0x600000002c6e = 0x0;
    *(uint8_t*)0x600000002c6d = 0x0;
    *(uint8_t*)0x600000002c6c = 0x0;
    *(uint8_t*)0x600000002c6b = 0x0;
    *(uint8_t*)0x600000002c6a = 0x0;
    *(uint8_t*)0x600000002c69 = 0x0;
    *(uint8_t*)0x600000002c68 = 0x0;
    *(uint8_t*)0x600000002c67 = 0x0;
    *(uint8_t*)0x600000002c66 = 0x0;
    *(uint8_t*)0x600000002c65 = 0x0;
    *(uint8_t*)0x600000002c64 = 0x0;
    *(uint8_t*)0x600000002c63 = 0x0;
    *(uint8_t*)0x600000002c62 = 0x0;
    *(uint8_t*)0x600000002c61 = 0x0;
    *(uint128_t*)0x600000002c60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002c7f = 0x0;
    *(uint8_t*)0x600000002c7e = 0x0;
    *(uint8_t*)0x600000002c7d = 0x0;
    *(uint8_t*)0x600000002c7c = 0x0;
    *(uint8_t*)0x600000002c7b = 0x0;
    *(uint8_t*)0x600000002c7a = 0x0;
    *(uint8_t*)0x600000002c79 = 0x0;
    *(uint8_t*)0x600000002c78 = 0x0;
    *(uint8_t*)0x600000002c77 = 0x0;
    *(uint8_t*)0x600000002c76 = 0x0;
    *(uint8_t*)0x600000002c75 = 0x0;
    *(uint8_t*)0x600000002c74 = 0x0;
    *(uint8_t*)0x600000002c73 = 0x0;
    *(uint8_t*)0x600000002c72 = 0x0;
    *(uint8_t*)0x600000002c71 = 0x0;
    *(uint128_t*)0x600000002c70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002c8f = 0x0;
    *(uint8_t*)0x600000002c8e = 0x0;
    *(uint8_t*)0x600000002c8d = 0x0;
    *(uint8_t*)0x600000002c8c = 0x0;
    *(uint8_t*)0x600000002c8b = 0x0;
    *(uint8_t*)0x600000002c8a = 0x0;
    *(uint8_t*)0x600000002c89 = 0x0;
    *(uint8_t*)0x600000002c88 = 0x0;
    *(uint8_t*)0x600000002c87 = 0x0;
    *(uint8_t*)0x600000002c86 = 0x0;
    *(uint8_t*)0x600000002c85 = 0x0;
    *(uint8_t*)0x600000002c84 = 0x0;
    *(uint8_t*)0x600000002c83 = 0x0;
    *(uint8_t*)0x600000002c82 = 0x0;
    *(uint8_t*)0x600000002c81 = 0x0;
    *(uint128_t*)0x600000002c80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002c9f = 0x0;
    *(uint8_t*)0x600000002c9e = 0x0;
    *(uint8_t*)0x600000002c9d = 0x0;
    *(uint8_t*)0x600000002c9c = 0x0;
    *(uint8_t*)0x600000002c9b = 0x0;
    *(uint8_t*)0x600000002c9a = 0x0;
    *(uint8_t*)0x600000002c99 = 0x0;
    *(uint8_t*)0x600000002c98 = 0x0;
    *(uint8_t*)0x600000002c97 = 0x0;
    *(uint8_t*)0x600000002c96 = 0x0;
    *(uint8_t*)0x600000002c95 = 0x0;
    *(uint8_t*)0x600000002c94 = 0x0;
    *(uint8_t*)0x600000002c93 = 0x0;
    *(uint8_t*)0x600000002c92 = 0x0;
    *(uint8_t*)0x600000002c91 = 0x0;
    *(uint128_t*)0x600000002c90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002caf = 0x0;
    *(uint8_t*)0x600000002cae = 0x0;
    *(uint8_t*)0x600000002cad = 0x0;
    *(uint8_t*)0x600000002cac = 0x0;
    *(uint8_t*)0x600000002cab = 0x0;
    *(uint8_t*)0x600000002caa = 0x0;
    *(uint8_t*)0x600000002ca9 = 0x0;
    *(uint8_t*)0x600000002ca8 = 0x0;
    *(uint8_t*)0x600000002ca7 = 0x0;
    *(uint8_t*)0x600000002ca6 = 0x0;
    *(uint8_t*)0x600000002ca5 = 0x0;
    *(uint8_t*)0x600000002ca4 = 0x0;
    *(uint8_t*)0x600000002ca3 = 0x0;
    *(uint8_t*)0x600000002ca2 = 0x0;
    *(uint8_t*)0x600000002ca1 = 0x0;
    *(uint128_t*)0x600000002ca0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t472;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002cbf = 0x0;
    *(uint8_t*)0x600000002cbe = 0x0;
    *(uint8_t*)0x600000002cbd = 0x0;
    *(uint8_t*)0x600000002cbc = 0x0;
    *(uint8_t*)0x600000002cbb = 0x0;
    *(uint8_t*)0x600000002cba = 0x0;
    *(uint8_t*)0x600000002cb9 = 0x0;
    *(uint8_t*)0x600000002cb8 = 0x0;
    *(uint8_t*)0x600000002cb7 = 0x0;
    *(uint8_t*)0x600000002cb6 = 0x0;
    *(uint8_t*)0x600000002cb5 = 0x0;
    *(uint8_t*)0x600000002cb4 = 0x0;
    *(uint8_t*)0x600000002cb3 = 0x0;
    *(uint8_t*)0x600000002cb2 = 0x0;
    *(uint8_t*)0x600000002cb1 = 0x0;
    *(uint128_t*)0x600000002cb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002ccf = 0x0;
    *(uint8_t*)0x600000002cce = 0x0;
    *(uint8_t*)0x600000002ccd = 0x0;
    *(uint8_t*)0x600000002ccc = 0x0;
    *(uint8_t*)0x600000002ccb = 0x0;
    *(uint8_t*)0x600000002cca = 0x0;
    *(uint8_t*)0x600000002cc9 = 0x0;
    *(uint8_t*)0x600000002cc8 = 0x0;
    *(uint8_t*)0x600000002cc7 = 0x0;
    *(uint8_t*)0x600000002cc6 = 0x0;
    *(uint8_t*)0x600000002cc5 = 0x0;
    *(uint8_t*)0x600000002cc4 = 0x0;
    *(uint8_t*)0x600000002cc3 = 0x0;
    *(uint8_t*)0x600000002cc2 = 0x0;
    *(uint8_t*)0x600000002cc1 = 0x0;
    *(uint128_t*)0x600000002cc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002cdf = 0x0;
    *(uint8_t*)0x600000002cde = 0x0;
    *(uint8_t*)0x600000002cdd = 0x0;
    *(uint8_t*)0x600000002cdc = 0x0;
    *(uint8_t*)0x600000002cdb = 0x0;
    *(uint8_t*)0x600000002cda = 0x0;
    *(uint8_t*)0x600000002cd9 = 0x0;
    *(uint8_t*)0x600000002cd8 = 0x0;
    *(uint8_t*)0x600000002cd7 = 0x0;
    *(uint8_t*)0x600000002cd6 = 0x0;
    *(uint8_t*)0x600000002cd5 = 0x0;
    *(uint8_t*)0x600000002cd4 = 0x0;
    *(uint8_t*)0x600000002cd3 = 0x0;
    *(uint8_t*)0x600000002cd2 = 0x0;
    *(uint8_t*)0x600000002cd1 = 0x0;
    *(uint128_t*)0x600000002cd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002cef = 0x0;
    *(uint8_t*)0x600000002cee = 0x0;
    *(uint8_t*)0x600000002ced = 0x0;
    *(uint8_t*)0x600000002cec = 0x0;
    *(uint8_t*)0x600000002ceb = 0x0;
    *(uint8_t*)0x600000002cea = 0x0;
    *(uint8_t*)0x600000002ce9 = 0x0;
    *(uint8_t*)0x600000002ce8 = 0x0;
    *(uint8_t*)0x600000002ce7 = 0x0;
    *(uint8_t*)0x600000002ce6 = 0x0;
    *(uint8_t*)0x600000002ce5 = 0x0;
    *(uint8_t*)0x600000002ce4 = 0x0;
    *(uint8_t*)0x600000002ce3 = 0x0;
    *(uint8_t*)0x600000002ce2 = 0x0;
    *(uint8_t*)0x600000002ce1 = 0x0;
    *(uint128_t*)0x600000002ce0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002cff = 0x0;
    *(uint8_t*)0x600000002cfe = 0x0;
    *(uint8_t*)0x600000002cfd = 0x0;
    *(uint8_t*)0x600000002cfc = 0x0;
    *(uint8_t*)0x600000002cfb = 0x0;
    *(uint8_t*)0x600000002cfa = 0x0;
    *(uint8_t*)0x600000002cf9 = 0x0;
    *(uint8_t*)0x600000002cf8 = 0x0;
    *(uint8_t*)0x600000002cf7 = 0x0;
    *(uint8_t*)0x600000002cf6 = 0x0;
    *(uint8_t*)0x600000002cf5 = 0x0;
    *(uint8_t*)0x600000002cf4 = 0x0;
    *(uint8_t*)0x600000002cf3 = 0x0;
    *(uint8_t*)0x600000002cf2 = 0x0;
    *(uint8_t*)0x600000002cf1 = 0x0;
    *(uint128_t*)0x600000002cf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002d0f = 0x0;
    *(uint8_t*)0x600000002d0e = 0x0;
    *(uint8_t*)0x600000002d0d = 0x0;
    *(uint8_t*)0x600000002d0c = 0x0;
    *(uint8_t*)0x600000002d0b = 0x0;
    *(uint8_t*)0x600000002d0a = 0x0;
    *(uint8_t*)0x600000002d09 = 0x0;
    *(uint8_t*)0x600000002d08 = 0x0;
    *(uint8_t*)0x600000002d07 = 0x0;
    *(uint8_t*)0x600000002d06 = 0x0;
    *(uint8_t*)0x600000002d05 = 0x0;
    *(uint8_t*)0x600000002d04 = 0x0;
    *(uint8_t*)0x600000002d03 = 0x0;
    *(uint8_t*)0x600000002d02 = 0x0;
    *(uint8_t*)0x600000002d01 = 0x0;
    *(uint128_t*)0x600000002d00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002d1f = 0x0;
    *(uint8_t*)0x600000002d1e = 0x0;
    *(uint8_t*)0x600000002d1d = 0x0;
    *(uint8_t*)0x600000002d1c = 0x0;
    *(uint8_t*)0x600000002d1b = 0x0;
    *(uint8_t*)0x600000002d1a = 0x0;
    *(uint8_t*)0x600000002d19 = 0x0;
    *(uint8_t*)0x600000002d18 = 0x0;
    *(uint8_t*)0x600000002d17 = 0x0;
    *(uint8_t*)0x600000002d16 = 0x0;
    *(uint8_t*)0x600000002d15 = 0x0;
    *(uint8_t*)0x600000002d14 = 0x0;
    *(uint8_t*)0x600000002d13 = 0x0;
    *(uint8_t*)0x600000002d12 = 0x0;
    *(uint8_t*)0x600000002d11 = 0x0;
    *(uint128_t*)0x600000002d10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002d2f = 0x0;
    *(uint8_t*)0x600000002d2e = 0x0;
    *(uint8_t*)0x600000002d2d = 0x0;
    *(uint8_t*)0x600000002d2c = 0x0;
    *(uint8_t*)0x600000002d2b = 0x0;
    *(uint8_t*)0x600000002d2a = 0x0;
    *(uint8_t*)0x600000002d29 = 0x0;
    *(uint8_t*)0x600000002d28 = 0x0;
    *(uint8_t*)0x600000002d27 = 0x0;
    *(uint8_t*)0x600000002d26 = 0x0;
    *(uint8_t*)0x600000002d25 = 0x0;
    *(uint8_t*)0x600000002d24 = 0x0;
    *(uint8_t*)0x600000002d23 = 0x0;
    *(uint8_t*)0x600000002d22 = 0x0;
    *(uint8_t*)0x600000002d21 = 0x0;
    *(uint128_t*)0x600000002d20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t475;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002d3f = 0x0;
    *(uint8_t*)0x600000002d3e = 0x0;
    *(uint8_t*)0x600000002d3d = 0x0;
    *(uint8_t*)0x600000002d3c = 0x0;
    *(uint8_t*)0x600000002d3b = 0x0;
    *(uint8_t*)0x600000002d3a = 0x0;
    *(uint8_t*)0x600000002d39 = 0x0;
    *(uint8_t*)0x600000002d38 = 0x0;
    *(uint8_t*)0x600000002d37 = 0x0;
    *(uint8_t*)0x600000002d36 = 0x0;
    *(uint8_t*)0x600000002d35 = 0x0;
    *(uint8_t*)0x600000002d34 = 0x0;
    *(uint8_t*)0x600000002d33 = 0x0;
    *(uint8_t*)0x600000002d32 = 0x0;
    *(uint8_t*)0x600000002d31 = 0x0;
    *(uint128_t*)0x600000002d30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002d4f = 0x0;
    *(uint8_t*)0x600000002d4e = 0x0;
    *(uint8_t*)0x600000002d4d = 0x0;
    *(uint8_t*)0x600000002d4c = 0x0;
    *(uint8_t*)0x600000002d4b = 0x0;
    *(uint8_t*)0x600000002d4a = 0x0;
    *(uint8_t*)0x600000002d49 = 0x0;
    *(uint8_t*)0x600000002d48 = 0x0;
    *(uint8_t*)0x600000002d47 = 0x0;
    *(uint8_t*)0x600000002d46 = 0x0;
    *(uint8_t*)0x600000002d45 = 0x0;
    *(uint8_t*)0x600000002d44 = 0x0;
    *(uint8_t*)0x600000002d43 = 0x0;
    *(uint8_t*)0x600000002d42 = 0x0;
    *(uint8_t*)0x600000002d41 = 0x0;
    *(uint128_t*)0x600000002d40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002d5f = 0x0;
    *(uint8_t*)0x600000002d5e = 0x0;
    *(uint8_t*)0x600000002d5d = 0x0;
    *(uint8_t*)0x600000002d5c = 0x0;
    *(uint8_t*)0x600000002d5b = 0x0;
    *(uint8_t*)0x600000002d5a = 0x0;
    *(uint8_t*)0x600000002d59 = 0x0;
    *(uint8_t*)0x600000002d58 = 0x0;
    *(uint8_t*)0x600000002d57 = 0x0;
    *(uint8_t*)0x600000002d56 = 0x0;
    *(uint8_t*)0x600000002d55 = 0x0;
    *(uint8_t*)0x600000002d54 = 0x0;
    *(uint8_t*)0x600000002d53 = 0x0;
    *(uint8_t*)0x600000002d52 = 0x0;
    *(uint8_t*)0x600000002d51 = 0x0;
    *(uint128_t*)0x600000002d50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002d6f = 0x0;
    *(uint8_t*)0x600000002d6e = 0x0;
    *(uint8_t*)0x600000002d6d = 0x0;
    *(uint8_t*)0x600000002d6c = 0x0;
    *(uint8_t*)0x600000002d6b = 0x0;
    *(uint8_t*)0x600000002d6a = 0x0;
    *(uint8_t*)0x600000002d69 = 0x0;
    *(uint8_t*)0x600000002d68 = 0x0;
    *(uint8_t*)0x600000002d67 = 0x0;
    *(uint8_t*)0x600000002d66 = 0x0;
    *(uint8_t*)0x600000002d65 = 0x0;
    *(uint8_t*)0x600000002d64 = 0x0;
    *(uint8_t*)0x600000002d63 = 0x0;
    *(uint8_t*)0x600000002d62 = 0x0;
    *(uint8_t*)0x600000002d61 = 0x0;
    *(uint128_t*)0x600000002d60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002d7f = 0x0;
    *(uint8_t*)0x600000002d7e = 0x0;
    *(uint8_t*)0x600000002d7d = 0x0;
    *(uint8_t*)0x600000002d7c = 0x0;
    *(uint8_t*)0x600000002d7b = 0x0;
    *(uint8_t*)0x600000002d7a = 0x0;
    *(uint8_t*)0x600000002d79 = 0x0;
    *(uint8_t*)0x600000002d78 = 0x0;
    *(uint8_t*)0x600000002d77 = 0x0;
    *(uint8_t*)0x600000002d76 = 0x0;
    *(uint8_t*)0x600000002d75 = 0x0;
    *(uint8_t*)0x600000002d74 = 0x0;
    *(uint8_t*)0x600000002d73 = 0x0;
    *(uint8_t*)0x600000002d72 = 0x0;
    *(uint8_t*)0x600000002d71 = 0x0;
    *(uint128_t*)0x600000002d70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002d8f = 0x0;
    *(uint8_t*)0x600000002d8e = 0x0;
    *(uint8_t*)0x600000002d8d = 0x0;
    *(uint8_t*)0x600000002d8c = 0x0;
    *(uint8_t*)0x600000002d8b = 0x0;
    *(uint8_t*)0x600000002d8a = 0x0;
    *(uint8_t*)0x600000002d89 = 0x0;
    *(uint8_t*)0x600000002d88 = 0x0;
    *(uint8_t*)0x600000002d87 = 0x0;
    *(uint8_t*)0x600000002d86 = 0x0;
    *(uint8_t*)0x600000002d85 = 0x0;
    *(uint8_t*)0x600000002d84 = 0x0;
    *(uint8_t*)0x600000002d83 = 0x0;
    *(uint8_t*)0x600000002d82 = 0x0;
    *(uint8_t*)0x600000002d81 = 0x0;
    *(uint128_t*)0x600000002d80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002d9f = 0x0;
    *(uint8_t*)0x600000002d9e = 0x0;
    *(uint8_t*)0x600000002d9d = 0x0;
    *(uint8_t*)0x600000002d9c = 0x0;
    *(uint8_t*)0x600000002d9b = 0x0;
    *(uint8_t*)0x600000002d9a = 0x0;
    *(uint8_t*)0x600000002d99 = 0x0;
    *(uint8_t*)0x600000002d98 = 0x0;
    *(uint8_t*)0x600000002d97 = 0x0;
    *(uint8_t*)0x600000002d96 = 0x0;
    *(uint8_t*)0x600000002d95 = 0x0;
    *(uint8_t*)0x600000002d94 = 0x0;
    *(uint8_t*)0x600000002d93 = 0x0;
    *(uint8_t*)0x600000002d92 = 0x0;
    *(uint8_t*)0x600000002d91 = 0x0;
    *(uint128_t*)0x600000002d90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002daf = 0x0;
    *(uint8_t*)0x600000002dae = 0x0;
    *(uint8_t*)0x600000002dad = 0x0;
    *(uint8_t*)0x600000002dac = 0x0;
    *(uint8_t*)0x600000002dab = 0x0;
    *(uint8_t*)0x600000002daa = 0x0;
    *(uint8_t*)0x600000002da9 = 0x0;
    *(uint8_t*)0x600000002da8 = 0x0;
    *(uint8_t*)0x600000002da7 = 0x0;
    *(uint8_t*)0x600000002da6 = 0x0;
    *(uint8_t*)0x600000002da5 = 0x0;
    *(uint8_t*)0x600000002da4 = 0x0;
    *(uint8_t*)0x600000002da3 = 0x0;
    *(uint8_t*)0x600000002da2 = 0x0;
    *(uint8_t*)0x600000002da1 = 0x0;
    *(uint128_t*)0x600000002da0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t478;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002dbf = 0x0;
    *(uint8_t*)0x600000002dbe = 0x0;
    *(uint8_t*)0x600000002dbd = 0x0;
    *(uint8_t*)0x600000002dbc = 0x0;
    *(uint8_t*)0x600000002dbb = 0x0;
    *(uint8_t*)0x600000002dba = 0x0;
    *(uint8_t*)0x600000002db9 = 0x0;
    *(uint8_t*)0x600000002db8 = 0x0;
    *(uint8_t*)0x600000002db7 = 0x0;
    *(uint8_t*)0x600000002db6 = 0x0;
    *(uint8_t*)0x600000002db5 = 0x0;
    *(uint8_t*)0x600000002db4 = 0x0;
    *(uint8_t*)0x600000002db3 = 0x0;
    *(uint8_t*)0x600000002db2 = 0x0;
    *(uint8_t*)0x600000002db1 = 0x0;
    *(uint128_t*)0x600000002db0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002dcf = 0x0;
    *(uint8_t*)0x600000002dce = 0x0;
    *(uint8_t*)0x600000002dcd = 0x0;
    *(uint8_t*)0x600000002dcc = 0x0;
    *(uint8_t*)0x600000002dcb = 0x0;
    *(uint8_t*)0x600000002dca = 0x0;
    *(uint8_t*)0x600000002dc9 = 0x0;
    *(uint8_t*)0x600000002dc8 = 0x0;
    *(uint8_t*)0x600000002dc7 = 0x0;
    *(uint8_t*)0x600000002dc6 = 0x0;
    *(uint8_t*)0x600000002dc5 = 0x0;
    *(uint8_t*)0x600000002dc4 = 0x0;
    *(uint8_t*)0x600000002dc3 = 0x0;
    *(uint8_t*)0x600000002dc2 = 0x0;
    *(uint8_t*)0x600000002dc1 = 0x0;
    *(uint128_t*)0x600000002dc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002ddf = 0x0;
    *(uint8_t*)0x600000002dde = 0x0;
    *(uint8_t*)0x600000002ddd = 0x0;
    *(uint8_t*)0x600000002ddc = 0x0;
    *(uint8_t*)0x600000002ddb = 0x0;
    *(uint8_t*)0x600000002dda = 0x0;
    *(uint8_t*)0x600000002dd9 = 0x0;
    *(uint8_t*)0x600000002dd8 = 0x0;
    *(uint8_t*)0x600000002dd7 = 0x0;
    *(uint8_t*)0x600000002dd6 = 0x0;
    *(uint8_t*)0x600000002dd5 = 0x0;
    *(uint8_t*)0x600000002dd4 = 0x0;
    *(uint8_t*)0x600000002dd3 = 0x0;
    *(uint8_t*)0x600000002dd2 = 0x0;
    *(uint8_t*)0x600000002dd1 = 0x0;
    *(uint128_t*)0x600000002dd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002def = 0x0;
    *(uint8_t*)0x600000002dee = 0x0;
    *(uint8_t*)0x600000002ded = 0x0;
    *(uint8_t*)0x600000002dec = 0x0;
    *(uint8_t*)0x600000002deb = 0x0;
    *(uint8_t*)0x600000002dea = 0x0;
    *(uint8_t*)0x600000002de9 = 0x0;
    *(uint8_t*)0x600000002de8 = 0x0;
    *(uint8_t*)0x600000002de7 = 0x0;
    *(uint8_t*)0x600000002de6 = 0x0;
    *(uint8_t*)0x600000002de5 = 0x0;
    *(uint8_t*)0x600000002de4 = 0x0;
    *(uint8_t*)0x600000002de3 = 0x0;
    *(uint8_t*)0x600000002de2 = 0x0;
    *(uint8_t*)0x600000002de1 = 0x0;
    *(uint128_t*)0x600000002de0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002dff = 0x0;
    *(uint8_t*)0x600000002dfe = 0x0;
    *(uint8_t*)0x600000002dfd = 0x0;
    *(uint8_t*)0x600000002dfc = 0x0;
    *(uint8_t*)0x600000002dfb = 0x0;
    *(uint8_t*)0x600000002dfa = 0x0;
    *(uint8_t*)0x600000002df9 = 0x0;
    *(uint8_t*)0x600000002df8 = 0x0;
    *(uint8_t*)0x600000002df7 = 0x0;
    *(uint8_t*)0x600000002df6 = 0x0;
    *(uint8_t*)0x600000002df5 = 0x0;
    *(uint8_t*)0x600000002df4 = 0x0;
    *(uint8_t*)0x600000002df3 = 0x0;
    *(uint8_t*)0x600000002df2 = 0x0;
    *(uint8_t*)0x600000002df1 = 0x0;
    *(uint128_t*)0x600000002df0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002e0f = 0x0;
    *(uint8_t*)0x600000002e0e = 0x0;
    *(uint8_t*)0x600000002e0d = 0x0;
    *(uint8_t*)0x600000002e0c = 0x0;
    *(uint8_t*)0x600000002e0b = 0x0;
    *(uint8_t*)0x600000002e0a = 0x0;
    *(uint8_t*)0x600000002e09 = 0x0;
    *(uint8_t*)0x600000002e08 = 0x0;
    *(uint8_t*)0x600000002e07 = 0x0;
    *(uint8_t*)0x600000002e06 = 0x0;
    *(uint8_t*)0x600000002e05 = 0x0;
    *(uint8_t*)0x600000002e04 = 0x0;
    *(uint8_t*)0x600000002e03 = 0x0;
    *(uint8_t*)0x600000002e02 = 0x0;
    *(uint8_t*)0x600000002e01 = 0x0;
    *(uint128_t*)0x600000002e00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002e1f = 0x0;
    *(uint8_t*)0x600000002e1e = 0x0;
    *(uint8_t*)0x600000002e1d = 0x0;
    *(uint8_t*)0x600000002e1c = 0x0;
    *(uint8_t*)0x600000002e1b = 0x0;
    *(uint8_t*)0x600000002e1a = 0x0;
    *(uint8_t*)0x600000002e19 = 0x0;
    *(uint8_t*)0x600000002e18 = 0x0;
    *(uint8_t*)0x600000002e17 = 0x0;
    *(uint8_t*)0x600000002e16 = 0x0;
    *(uint8_t*)0x600000002e15 = 0x0;
    *(uint8_t*)0x600000002e14 = 0x0;
    *(uint8_t*)0x600000002e13 = 0x0;
    *(uint8_t*)0x600000002e12 = 0x0;
    *(uint8_t*)0x600000002e11 = 0x0;
    *(uint128_t*)0x600000002e10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002e2f = 0x0;
    *(uint8_t*)0x600000002e2e = 0x0;
    *(uint8_t*)0x600000002e2d = 0x0;
    *(uint8_t*)0x600000002e2c = 0x0;
    *(uint8_t*)0x600000002e2b = 0x0;
    *(uint8_t*)0x600000002e2a = 0x0;
    *(uint8_t*)0x600000002e29 = 0x0;
    *(uint8_t*)0x600000002e28 = 0x0;
    *(uint8_t*)0x600000002e27 = 0x0;
    *(uint8_t*)0x600000002e26 = 0x0;
    *(uint8_t*)0x600000002e25 = 0x0;
    *(uint8_t*)0x600000002e24 = 0x0;
    *(uint8_t*)0x600000002e23 = 0x0;
    *(uint8_t*)0x600000002e22 = 0x0;
    *(uint8_t*)0x600000002e21 = 0x0;
    *(uint128_t*)0x600000002e20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t481;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002e3f = 0x0;
    *(uint8_t*)0x600000002e3e = 0x0;
    *(uint8_t*)0x600000002e3d = 0x0;
    *(uint8_t*)0x600000002e3c = 0x0;
    *(uint8_t*)0x600000002e3b = 0x0;
    *(uint8_t*)0x600000002e3a = 0x0;
    *(uint8_t*)0x600000002e39 = 0x0;
    *(uint8_t*)0x600000002e38 = 0x0;
    *(uint8_t*)0x600000002e37 = 0x0;
    *(uint8_t*)0x600000002e36 = 0x0;
    *(uint8_t*)0x600000002e35 = 0x0;
    *(uint8_t*)0x600000002e34 = 0x0;
    *(uint8_t*)0x600000002e33 = 0x0;
    *(uint8_t*)0x600000002e32 = 0x0;
    *(uint8_t*)0x600000002e31 = 0x0;
    *(uint128_t*)0x600000002e30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002e4f = 0x0;
    *(uint8_t*)0x600000002e4e = 0x0;
    *(uint8_t*)0x600000002e4d = 0x0;
    *(uint8_t*)0x600000002e4c = 0x0;
    *(uint8_t*)0x600000002e4b = 0x0;
    *(uint8_t*)0x600000002e4a = 0x0;
    *(uint8_t*)0x600000002e49 = 0x0;
    *(uint8_t*)0x600000002e48 = 0x0;
    *(uint8_t*)0x600000002e47 = 0x0;
    *(uint8_t*)0x600000002e46 = 0x0;
    *(uint8_t*)0x600000002e45 = 0x0;
    *(uint8_t*)0x600000002e44 = 0x0;
    *(uint8_t*)0x600000002e43 = 0x0;
    *(uint8_t*)0x600000002e42 = 0x0;
    *(uint8_t*)0x600000002e41 = 0x0;
    *(uint128_t*)0x600000002e40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002e5f = 0x0;
    *(uint8_t*)0x600000002e5e = 0x0;
    *(uint8_t*)0x600000002e5d = 0x0;
    *(uint8_t*)0x600000002e5c = 0x0;
    *(uint8_t*)0x600000002e5b = 0x0;
    *(uint8_t*)0x600000002e5a = 0x0;
    *(uint8_t*)0x600000002e59 = 0x0;
    *(uint8_t*)0x600000002e58 = 0x0;
    *(uint8_t*)0x600000002e57 = 0x0;
    *(uint8_t*)0x600000002e56 = 0x0;
    *(uint8_t*)0x600000002e55 = 0x0;
    *(uint8_t*)0x600000002e54 = 0x0;
    *(uint8_t*)0x600000002e53 = 0x0;
    *(uint8_t*)0x600000002e52 = 0x0;
    *(uint8_t*)0x600000002e51 = 0x0;
    *(uint128_t*)0x600000002e50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002e6f = 0x0;
    *(uint8_t*)0x600000002e6e = 0x0;
    *(uint8_t*)0x600000002e6d = 0x0;
    *(uint8_t*)0x600000002e6c = 0x0;
    *(uint8_t*)0x600000002e6b = 0x0;
    *(uint8_t*)0x600000002e6a = 0x0;
    *(uint8_t*)0x600000002e69 = 0x0;
    *(uint8_t*)0x600000002e68 = 0x0;
    *(uint8_t*)0x600000002e67 = 0x0;
    *(uint8_t*)0x600000002e66 = 0x0;
    *(uint8_t*)0x600000002e65 = 0x0;
    *(uint8_t*)0x600000002e64 = 0x0;
    *(uint8_t*)0x600000002e63 = 0x0;
    *(uint8_t*)0x600000002e62 = 0x0;
    *(uint8_t*)0x600000002e61 = 0x0;
    *(uint128_t*)0x600000002e60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002e7f = 0x0;
    *(uint8_t*)0x600000002e7e = 0x0;
    *(uint8_t*)0x600000002e7d = 0x0;
    *(uint8_t*)0x600000002e7c = 0x0;
    *(uint8_t*)0x600000002e7b = 0x0;
    *(uint8_t*)0x600000002e7a = 0x0;
    *(uint8_t*)0x600000002e79 = 0x0;
    *(uint8_t*)0x600000002e78 = 0x0;
    *(uint8_t*)0x600000002e77 = 0x0;
    *(uint8_t*)0x600000002e76 = 0x0;
    *(uint8_t*)0x600000002e75 = 0x0;
    *(uint8_t*)0x600000002e74 = 0x0;
    *(uint8_t*)0x600000002e73 = 0x0;
    *(uint8_t*)0x600000002e72 = 0x0;
    *(uint8_t*)0x600000002e71 = 0x0;
    *(uint128_t*)0x600000002e70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002e8f = 0x0;
    *(uint8_t*)0x600000002e8e = 0x0;
    *(uint8_t*)0x600000002e8d = 0x0;
    *(uint8_t*)0x600000002e8c = 0x0;
    *(uint8_t*)0x600000002e8b = 0x0;
    *(uint8_t*)0x600000002e8a = 0x0;
    *(uint8_t*)0x600000002e89 = 0x0;
    *(uint8_t*)0x600000002e88 = 0x0;
    *(uint8_t*)0x600000002e87 = 0x0;
    *(uint8_t*)0x600000002e86 = 0x0;
    *(uint8_t*)0x600000002e85 = 0x0;
    *(uint8_t*)0x600000002e84 = 0x0;
    *(uint8_t*)0x600000002e83 = 0x0;
    *(uint8_t*)0x600000002e82 = 0x0;
    *(uint8_t*)0x600000002e81 = 0x0;
    *(uint128_t*)0x600000002e80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002e9f = 0x0;
    *(uint8_t*)0x600000002e9e = 0x0;
    *(uint8_t*)0x600000002e9d = 0x0;
    *(uint8_t*)0x600000002e9c = 0x0;
    *(uint8_t*)0x600000002e9b = 0x0;
    *(uint8_t*)0x600000002e9a = 0x0;
    *(uint8_t*)0x600000002e99 = 0x0;
    *(uint8_t*)0x600000002e98 = 0x0;
    *(uint8_t*)0x600000002e97 = 0x0;
    *(uint8_t*)0x600000002e96 = 0x0;
    *(uint8_t*)0x600000002e95 = 0x0;
    *(uint8_t*)0x600000002e94 = 0x0;
    *(uint8_t*)0x600000002e93 = 0x0;
    *(uint8_t*)0x600000002e92 = 0x0;
    *(uint8_t*)0x600000002e91 = 0x0;
    *(uint128_t*)0x600000002e90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002eaf = 0x0;
    *(uint8_t*)0x600000002eae = 0x0;
    *(uint8_t*)0x600000002ead = 0x0;
    *(uint8_t*)0x600000002eac = 0x0;
    *(uint8_t*)0x600000002eab = 0x0;
    *(uint8_t*)0x600000002eaa = 0x0;
    *(uint8_t*)0x600000002ea9 = 0x0;
    *(uint8_t*)0x600000002ea8 = 0x0;
    *(uint8_t*)0x600000002ea7 = 0x0;
    *(uint8_t*)0x600000002ea6 = 0x0;
    *(uint8_t*)0x600000002ea5 = 0x0;
    *(uint8_t*)0x600000002ea4 = 0x0;
    *(uint8_t*)0x600000002ea3 = 0x0;
    *(uint8_t*)0x600000002ea2 = 0x0;
    *(uint8_t*)0x600000002ea1 = 0x0;
    *(uint128_t*)0x600000002ea0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t484;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002ebf = 0x0;
    *(uint8_t*)0x600000002ebe = 0x0;
    *(uint8_t*)0x600000002ebd = 0x0;
    *(uint8_t*)0x600000002ebc = 0x0;
    *(uint8_t*)0x600000002ebb = 0x0;
    *(uint8_t*)0x600000002eba = 0x0;
    *(uint8_t*)0x600000002eb9 = 0x0;
    *(uint8_t*)0x600000002eb8 = 0x0;
    *(uint8_t*)0x600000002eb7 = 0x0;
    *(uint8_t*)0x600000002eb6 = 0x0;
    *(uint8_t*)0x600000002eb5 = 0x0;
    *(uint8_t*)0x600000002eb4 = 0x0;
    *(uint8_t*)0x600000002eb3 = 0x0;
    *(uint8_t*)0x600000002eb2 = 0x0;
    *(uint8_t*)0x600000002eb1 = 0x0;
    *(uint128_t*)0x600000002eb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002ecf = 0x0;
    *(uint8_t*)0x600000002ece = 0x0;
    *(uint8_t*)0x600000002ecd = 0x0;
    *(uint8_t*)0x600000002ecc = 0x0;
    *(uint8_t*)0x600000002ecb = 0x0;
    *(uint8_t*)0x600000002eca = 0x0;
    *(uint8_t*)0x600000002ec9 = 0x0;
    *(uint8_t*)0x600000002ec8 = 0x0;
    *(uint8_t*)0x600000002ec7 = 0x0;
    *(uint8_t*)0x600000002ec6 = 0x0;
    *(uint8_t*)0x600000002ec5 = 0x0;
    *(uint8_t*)0x600000002ec4 = 0x0;
    *(uint8_t*)0x600000002ec3 = 0x0;
    *(uint8_t*)0x600000002ec2 = 0x0;
    *(uint8_t*)0x600000002ec1 = 0x0;
    *(uint128_t*)0x600000002ec0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002edf = 0x0;
    *(uint8_t*)0x600000002ede = 0x0;
    *(uint8_t*)0x600000002edd = 0x0;
    *(uint8_t*)0x600000002edc = 0x0;
    *(uint8_t*)0x600000002edb = 0x0;
    *(uint8_t*)0x600000002eda = 0x0;
    *(uint8_t*)0x600000002ed9 = 0x0;
    *(uint8_t*)0x600000002ed8 = 0x0;
    *(uint8_t*)0x600000002ed7 = 0x0;
    *(uint8_t*)0x600000002ed6 = 0x0;
    *(uint8_t*)0x600000002ed5 = 0x0;
    *(uint8_t*)0x600000002ed4 = 0x0;
    *(uint8_t*)0x600000002ed3 = 0x0;
    *(uint8_t*)0x600000002ed2 = 0x0;
    *(uint8_t*)0x600000002ed1 = 0x0;
    *(uint128_t*)0x600000002ed0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002eef = 0x0;
    *(uint8_t*)0x600000002eee = 0x0;
    *(uint8_t*)0x600000002eed = 0x0;
    *(uint8_t*)0x600000002eec = 0x0;
    *(uint8_t*)0x600000002eeb = 0x0;
    *(uint8_t*)0x600000002eea = 0x0;
    *(uint8_t*)0x600000002ee9 = 0x0;
    *(uint8_t*)0x600000002ee8 = 0x0;
    *(uint8_t*)0x600000002ee7 = 0x0;
    *(uint8_t*)0x600000002ee6 = 0x0;
    *(uint8_t*)0x600000002ee5 = 0x0;
    *(uint8_t*)0x600000002ee4 = 0x0;
    *(uint8_t*)0x600000002ee3 = 0x0;
    *(uint8_t*)0x600000002ee2 = 0x0;
    *(uint8_t*)0x600000002ee1 = 0x0;
    *(uint128_t*)0x600000002ee0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002eff = 0x0;
    *(uint8_t*)0x600000002efe = 0x0;
    *(uint8_t*)0x600000002efd = 0x0;
    *(uint8_t*)0x600000002efc = 0x0;
    *(uint8_t*)0x600000002efb = 0x0;
    *(uint8_t*)0x600000002efa = 0x0;
    *(uint8_t*)0x600000002ef9 = 0x0;
    *(uint8_t*)0x600000002ef8 = 0x0;
    *(uint8_t*)0x600000002ef7 = 0x0;
    *(uint8_t*)0x600000002ef6 = 0x0;
    *(uint8_t*)0x600000002ef5 = 0x0;
    *(uint8_t*)0x600000002ef4 = 0x0;
    *(uint8_t*)0x600000002ef3 = 0x0;
    *(uint8_t*)0x600000002ef2 = 0x0;
    *(uint8_t*)0x600000002ef1 = 0x0;
    *(uint128_t*)0x600000002ef0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002f0f = 0x0;
    *(uint8_t*)0x600000002f0e = 0x0;
    *(uint8_t*)0x600000002f0d = 0x0;
    *(uint8_t*)0x600000002f0c = 0x0;
    *(uint8_t*)0x600000002f0b = 0x0;
    *(uint8_t*)0x600000002f0a = 0x0;
    *(uint8_t*)0x600000002f09 = 0x0;
    *(uint8_t*)0x600000002f08 = 0x0;
    *(uint8_t*)0x600000002f07 = 0x0;
    *(uint8_t*)0x600000002f06 = 0x0;
    *(uint8_t*)0x600000002f05 = 0x0;
    *(uint8_t*)0x600000002f04 = 0x0;
    *(uint8_t*)0x600000002f03 = 0x0;
    *(uint8_t*)0x600000002f02 = 0x0;
    *(uint8_t*)0x600000002f01 = 0x0;
    *(uint128_t*)0x600000002f00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002f1f = 0x0;
    *(uint8_t*)0x600000002f1e = 0x0;
    *(uint8_t*)0x600000002f1d = 0x0;
    *(uint8_t*)0x600000002f1c = 0x0;
    *(uint8_t*)0x600000002f1b = 0x0;
    *(uint8_t*)0x600000002f1a = 0x0;
    *(uint8_t*)0x600000002f19 = 0x0;
    *(uint8_t*)0x600000002f18 = 0x0;
    *(uint8_t*)0x600000002f17 = 0x0;
    *(uint8_t*)0x600000002f16 = 0x0;
    *(uint8_t*)0x600000002f15 = 0x0;
    *(uint8_t*)0x600000002f14 = 0x0;
    *(uint8_t*)0x600000002f13 = 0x0;
    *(uint8_t*)0x600000002f12 = 0x0;
    *(uint8_t*)0x600000002f11 = 0x0;
    *(uint128_t*)0x600000002f10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002f2f = 0x0;
    *(uint8_t*)0x600000002f2e = 0x0;
    *(uint8_t*)0x600000002f2d = 0x0;
    *(uint8_t*)0x600000002f2c = 0x0;
    *(uint8_t*)0x600000002f2b = 0x0;
    *(uint8_t*)0x600000002f2a = 0x0;
    *(uint8_t*)0x600000002f29 = 0x0;
    *(uint8_t*)0x600000002f28 = 0x0;
    *(uint8_t*)0x600000002f27 = 0x0;
    *(uint8_t*)0x600000002f26 = 0x0;
    *(uint8_t*)0x600000002f25 = 0x0;
    *(uint8_t*)0x600000002f24 = 0x0;
    *(uint8_t*)0x600000002f23 = 0x0;
    *(uint8_t*)0x600000002f22 = 0x0;
    *(uint8_t*)0x600000002f21 = 0x0;
    *(uint128_t*)0x600000002f20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t487;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002f3f = 0x0;
    *(uint8_t*)0x600000002f3e = 0x0;
    *(uint8_t*)0x600000002f3d = 0x0;
    *(uint8_t*)0x600000002f3c = 0x0;
    *(uint8_t*)0x600000002f3b = 0x0;
    *(uint8_t*)0x600000002f3a = 0x0;
    *(uint8_t*)0x600000002f39 = 0x0;
    *(uint8_t*)0x600000002f38 = 0x0;
    *(uint8_t*)0x600000002f37 = 0x0;
    *(uint8_t*)0x600000002f36 = 0x0;
    *(uint8_t*)0x600000002f35 = 0x0;
    *(uint8_t*)0x600000002f34 = 0x0;
    *(uint8_t*)0x600000002f33 = 0x0;
    *(uint8_t*)0x600000002f32 = 0x0;
    *(uint8_t*)0x600000002f31 = 0x0;
    *(uint128_t*)0x600000002f30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002f4f = 0x0;
    *(uint8_t*)0x600000002f4e = 0x0;
    *(uint8_t*)0x600000002f4d = 0x0;
    *(uint8_t*)0x600000002f4c = 0x0;
    *(uint8_t*)0x600000002f4b = 0x0;
    *(uint8_t*)0x600000002f4a = 0x0;
    *(uint8_t*)0x600000002f49 = 0x0;
    *(uint8_t*)0x600000002f48 = 0x0;
    *(uint8_t*)0x600000002f47 = 0x0;
    *(uint8_t*)0x600000002f46 = 0x0;
    *(uint8_t*)0x600000002f45 = 0x0;
    *(uint8_t*)0x600000002f44 = 0x0;
    *(uint8_t*)0x600000002f43 = 0x0;
    *(uint8_t*)0x600000002f42 = 0x0;
    *(uint8_t*)0x600000002f41 = 0x0;
    *(uint128_t*)0x600000002f40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002f5f = 0x0;
    *(uint8_t*)0x600000002f5e = 0x0;
    *(uint8_t*)0x600000002f5d = 0x0;
    *(uint8_t*)0x600000002f5c = 0x0;
    *(uint8_t*)0x600000002f5b = 0x0;
    *(uint8_t*)0x600000002f5a = 0x0;
    *(uint8_t*)0x600000002f59 = 0x0;
    *(uint8_t*)0x600000002f58 = 0x0;
    *(uint8_t*)0x600000002f57 = 0x0;
    *(uint8_t*)0x600000002f56 = 0x0;
    *(uint8_t*)0x600000002f55 = 0x0;
    *(uint8_t*)0x600000002f54 = 0x0;
    *(uint8_t*)0x600000002f53 = 0x0;
    *(uint8_t*)0x600000002f52 = 0x0;
    *(uint8_t*)0x600000002f51 = 0x0;
    *(uint128_t*)0x600000002f50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002f6f = 0x0;
    *(uint8_t*)0x600000002f6e = 0x0;
    *(uint8_t*)0x600000002f6d = 0x0;
    *(uint8_t*)0x600000002f6c = 0x0;
    *(uint8_t*)0x600000002f6b = 0x0;
    *(uint8_t*)0x600000002f6a = 0x0;
    *(uint8_t*)0x600000002f69 = 0x0;
    *(uint8_t*)0x600000002f68 = 0x0;
    *(uint8_t*)0x600000002f67 = 0x0;
    *(uint8_t*)0x600000002f66 = 0x0;
    *(uint8_t*)0x600000002f65 = 0x0;
    *(uint8_t*)0x600000002f64 = 0x0;
    *(uint8_t*)0x600000002f63 = 0x0;
    *(uint8_t*)0x600000002f62 = 0x0;
    *(uint8_t*)0x600000002f61 = 0x0;
    *(uint128_t*)0x600000002f60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002f7f = 0x0;
    *(uint8_t*)0x600000002f7e = 0x0;
    *(uint8_t*)0x600000002f7d = 0x0;
    *(uint8_t*)0x600000002f7c = 0x0;
    *(uint8_t*)0x600000002f7b = 0x0;
    *(uint8_t*)0x600000002f7a = 0x0;
    *(uint8_t*)0x600000002f79 = 0x0;
    *(uint8_t*)0x600000002f78 = 0x0;
    *(uint8_t*)0x600000002f77 = 0x0;
    *(uint8_t*)0x600000002f76 = 0x0;
    *(uint8_t*)0x600000002f75 = 0x0;
    *(uint8_t*)0x600000002f74 = 0x0;
    *(uint8_t*)0x600000002f73 = 0x0;
    *(uint8_t*)0x600000002f72 = 0x0;
    *(uint8_t*)0x600000002f71 = 0x0;
    *(uint128_t*)0x600000002f70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002f8f = 0x0;
    *(uint8_t*)0x600000002f8e = 0x0;
    *(uint8_t*)0x600000002f8d = 0x0;
    *(uint8_t*)0x600000002f8c = 0x0;
    *(uint8_t*)0x600000002f8b = 0x0;
    *(uint8_t*)0x600000002f8a = 0x0;
    *(uint8_t*)0x600000002f89 = 0x0;
    *(uint8_t*)0x600000002f88 = 0x0;
    *(uint8_t*)0x600000002f87 = 0x0;
    *(uint8_t*)0x600000002f86 = 0x0;
    *(uint8_t*)0x600000002f85 = 0x0;
    *(uint8_t*)0x600000002f84 = 0x0;
    *(uint8_t*)0x600000002f83 = 0x0;
    *(uint8_t*)0x600000002f82 = 0x0;
    *(uint8_t*)0x600000002f81 = 0x0;
    *(uint128_t*)0x600000002f80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002f9f = 0x0;
    *(uint8_t*)0x600000002f9e = 0x0;
    *(uint8_t*)0x600000002f9d = 0x0;
    *(uint8_t*)0x600000002f9c = 0x0;
    *(uint8_t*)0x600000002f9b = 0x0;
    *(uint8_t*)0x600000002f9a = 0x0;
    *(uint8_t*)0x600000002f99 = 0x0;
    *(uint8_t*)0x600000002f98 = 0x0;
    *(uint8_t*)0x600000002f97 = 0x0;
    *(uint8_t*)0x600000002f96 = 0x0;
    *(uint8_t*)0x600000002f95 = 0x0;
    *(uint8_t*)0x600000002f94 = 0x0;
    *(uint8_t*)0x600000002f93 = 0x0;
    *(uint8_t*)0x600000002f92 = 0x0;
    *(uint8_t*)0x600000002f91 = 0x0;
    *(uint128_t*)0x600000002f90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002faf = 0x0;
    *(uint8_t*)0x600000002fae = 0x0;
    *(uint8_t*)0x600000002fad = 0x0;
    *(uint8_t*)0x600000002fac = 0x0;
    *(uint8_t*)0x600000002fab = 0x0;
    *(uint8_t*)0x600000002faa = 0x0;
    *(uint8_t*)0x600000002fa9 = 0x0;
    *(uint8_t*)0x600000002fa8 = 0x0;
    *(uint8_t*)0x600000002fa7 = 0x0;
    *(uint8_t*)0x600000002fa6 = 0x0;
    *(uint8_t*)0x600000002fa5 = 0x0;
    *(uint8_t*)0x600000002fa4 = 0x0;
    *(uint8_t*)0x600000002fa3 = 0x0;
    *(uint8_t*)0x600000002fa2 = 0x0;
    *(uint8_t*)0x600000002fa1 = 0x0;
    *(uint128_t*)0x600000002fa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t490;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002fbf = 0x0;
    *(uint8_t*)0x600000002fbe = 0x0;
    *(uint8_t*)0x600000002fbd = 0x0;
    *(uint8_t*)0x600000002fbc = 0x0;
    *(uint8_t*)0x600000002fbb = 0x0;
    *(uint8_t*)0x600000002fba = 0x0;
    *(uint8_t*)0x600000002fb9 = 0x0;
    *(uint8_t*)0x600000002fb8 = 0x0;
    *(uint8_t*)0x600000002fb7 = 0x0;
    *(uint8_t*)0x600000002fb6 = 0x0;
    *(uint8_t*)0x600000002fb5 = 0x0;
    *(uint8_t*)0x600000002fb4 = 0x0;
    *(uint8_t*)0x600000002fb3 = 0x0;
    *(uint8_t*)0x600000002fb2 = 0x0;
    *(uint8_t*)0x600000002fb1 = 0x0;
    *(uint128_t*)0x600000002fb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002fcf = 0x0;
    *(uint8_t*)0x600000002fce = 0x0;
    *(uint8_t*)0x600000002fcd = 0x0;
    *(uint8_t*)0x600000002fcc = 0x0;
    *(uint8_t*)0x600000002fcb = 0x0;
    *(uint8_t*)0x600000002fca = 0x0;
    *(uint8_t*)0x600000002fc9 = 0x0;
    *(uint8_t*)0x600000002fc8 = 0x0;
    *(uint8_t*)0x600000002fc7 = 0x0;
    *(uint8_t*)0x600000002fc6 = 0x0;
    *(uint8_t*)0x600000002fc5 = 0x0;
    *(uint8_t*)0x600000002fc4 = 0x0;
    *(uint8_t*)0x600000002fc3 = 0x0;
    *(uint8_t*)0x600000002fc2 = 0x0;
    *(uint8_t*)0x600000002fc1 = 0x0;
    *(uint128_t*)0x600000002fc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002fdf = 0x0;
    *(uint8_t*)0x600000002fde = 0x0;
    *(uint8_t*)0x600000002fdd = 0x0;
    *(uint8_t*)0x600000002fdc = 0x0;
    *(uint8_t*)0x600000002fdb = 0x0;
    *(uint8_t*)0x600000002fda = 0x0;
    *(uint8_t*)0x600000002fd9 = 0x0;
    *(uint8_t*)0x600000002fd8 = 0x0;
    *(uint8_t*)0x600000002fd7 = 0x0;
    *(uint8_t*)0x600000002fd6 = 0x0;
    *(uint8_t*)0x600000002fd5 = 0x0;
    *(uint8_t*)0x600000002fd4 = 0x0;
    *(uint8_t*)0x600000002fd3 = 0x0;
    *(uint8_t*)0x600000002fd2 = 0x0;
    *(uint8_t*)0x600000002fd1 = 0x0;
    *(uint128_t*)0x600000002fd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002fef = 0x0;
    *(uint8_t*)0x600000002fee = 0x0;
    *(uint8_t*)0x600000002fed = 0x0;
    *(uint8_t*)0x600000002fec = 0x0;
    *(uint8_t*)0x600000002feb = 0x0;
    *(uint8_t*)0x600000002fea = 0x0;
    *(uint8_t*)0x600000002fe9 = 0x0;
    *(uint8_t*)0x600000002fe8 = 0x0;
    *(uint8_t*)0x600000002fe7 = 0x0;
    *(uint8_t*)0x600000002fe6 = 0x0;
    *(uint8_t*)0x600000002fe5 = 0x0;
    *(uint8_t*)0x600000002fe4 = 0x0;
    *(uint8_t*)0x600000002fe3 = 0x0;
    *(uint8_t*)0x600000002fe2 = 0x0;
    *(uint8_t*)0x600000002fe1 = 0x0;
    *(uint128_t*)0x600000002fe0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002fff = 0x0;
    *(uint8_t*)0x600000002ffe = 0x0;
    *(uint8_t*)0x600000002ffd = 0x0;
    *(uint8_t*)0x600000002ffc = 0x0;
    *(uint8_t*)0x600000002ffb = 0x0;
    *(uint8_t*)0x600000002ffa = 0x0;
    *(uint8_t*)0x600000002ff9 = 0x0;
    *(uint8_t*)0x600000002ff8 = 0x0;
    *(uint8_t*)0x600000002ff7 = 0x0;
    *(uint8_t*)0x600000002ff6 = 0x0;
    *(uint8_t*)0x600000002ff5 = 0x0;
    *(uint8_t*)0x600000002ff4 = 0x0;
    *(uint8_t*)0x600000002ff3 = 0x0;
    *(uint8_t*)0x600000002ff2 = 0x0;
    *(uint8_t*)0x600000002ff1 = 0x0;
    *(uint128_t*)0x600000002ff0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000300f = 0x0;
    *(uint8_t*)0x60000000300e = 0x0;
    *(uint8_t*)0x60000000300d = 0x0;
    *(uint8_t*)0x60000000300c = 0x0;
    *(uint8_t*)0x60000000300b = 0x0;
    *(uint8_t*)0x60000000300a = 0x0;
    *(uint8_t*)0x600000003009 = 0x0;
    *(uint8_t*)0x600000003008 = 0x0;
    *(uint8_t*)0x600000003007 = 0x0;
    *(uint8_t*)0x600000003006 = 0x0;
    *(uint8_t*)0x600000003005 = 0x0;
    *(uint8_t*)0x600000003004 = 0x0;
    *(uint8_t*)0x600000003003 = 0x0;
    *(uint8_t*)0x600000003002 = 0x0;
    *(uint8_t*)0x600000003001 = 0x0;
    *(uint128_t*)0x600000003000 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000301f = 0x0;
    *(uint8_t*)0x60000000301e = 0x0;
    *(uint8_t*)0x60000000301d = 0x0;
    *(uint8_t*)0x60000000301c = 0x0;
    *(uint8_t*)0x60000000301b = 0x0;
    *(uint8_t*)0x60000000301a = 0x0;
    *(uint8_t*)0x600000003019 = 0x0;
    *(uint8_t*)0x600000003018 = 0x0;
    *(uint8_t*)0x600000003017 = 0x0;
    *(uint8_t*)0x600000003016 = 0x0;
    *(uint8_t*)0x600000003015 = 0x0;
    *(uint8_t*)0x600000003014 = 0x0;
    *(uint8_t*)0x600000003013 = 0x0;
    *(uint8_t*)0x600000003012 = 0x0;
    *(uint8_t*)0x600000003011 = 0x0;
    *(uint128_t*)0x600000003010 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000302f = 0x0;
    *(uint8_t*)0x60000000302e = 0x0;
    *(uint8_t*)0x60000000302d = 0x0;
    *(uint8_t*)0x60000000302c = 0x0;
    *(uint8_t*)0x60000000302b = 0x0;
    *(uint8_t*)0x60000000302a = 0x0;
    *(uint8_t*)0x600000003029 = 0x0;
    *(uint8_t*)0x600000003028 = 0x0;
    *(uint8_t*)0x600000003027 = 0x0;
    *(uint8_t*)0x600000003026 = 0x0;
    *(uint8_t*)0x600000003025 = 0x0;
    *(uint8_t*)0x600000003024 = 0x0;
    *(uint8_t*)0x600000003023 = 0x0;
    *(uint8_t*)0x600000003022 = 0x0;
    *(uint8_t*)0x600000003021 = 0x0;
    *(uint128_t*)0x600000003020 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t493;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000303f = 0x0;
    *(uint8_t*)0x60000000303e = 0x0;
    *(uint8_t*)0x60000000303d = 0x0;
    *(uint8_t*)0x60000000303c = 0x0;
    *(uint8_t*)0x60000000303b = 0x0;
    *(uint8_t*)0x60000000303a = 0x0;
    *(uint8_t*)0x600000003039 = 0x0;
    *(uint8_t*)0x600000003038 = 0x0;
    *(uint8_t*)0x600000003037 = 0x0;
    *(uint8_t*)0x600000003036 = 0x0;
    *(uint8_t*)0x600000003035 = 0x0;
    *(uint8_t*)0x600000003034 = 0x0;
    *(uint8_t*)0x600000003033 = 0x0;
    *(uint8_t*)0x600000003032 = 0x0;
    *(uint8_t*)0x600000003031 = 0x0;
    *(uint128_t*)0x600000003030 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000304f = 0x0;
    *(uint8_t*)0x60000000304e = 0x0;
    *(uint8_t*)0x60000000304d = 0x0;
    *(uint8_t*)0x60000000304c = 0x0;
    *(uint8_t*)0x60000000304b = 0x0;
    *(uint8_t*)0x60000000304a = 0x0;
    *(uint8_t*)0x600000003049 = 0x0;
    *(uint8_t*)0x600000003048 = 0x0;
    *(uint8_t*)0x600000003047 = 0x0;
    *(uint8_t*)0x600000003046 = 0x0;
    *(uint8_t*)0x600000003045 = 0x0;
    *(uint8_t*)0x600000003044 = 0x0;
    *(uint8_t*)0x600000003043 = 0x0;
    *(uint8_t*)0x600000003042 = 0x0;
    *(uint8_t*)0x600000003041 = 0x0;
    *(uint128_t*)0x600000003040 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000305f = 0x0;
    *(uint8_t*)0x60000000305e = 0x0;
    *(uint8_t*)0x60000000305d = 0x0;
    *(uint8_t*)0x60000000305c = 0x0;
    *(uint8_t*)0x60000000305b = 0x0;
    *(uint8_t*)0x60000000305a = 0x0;
    *(uint8_t*)0x600000003059 = 0x0;
    *(uint8_t*)0x600000003058 = 0x0;
    *(uint8_t*)0x600000003057 = 0x0;
    *(uint8_t*)0x600000003056 = 0x0;
    *(uint8_t*)0x600000003055 = 0x0;
    *(uint8_t*)0x600000003054 = 0x0;
    *(uint8_t*)0x600000003053 = 0x0;
    *(uint8_t*)0x600000003052 = 0x0;
    *(uint8_t*)0x600000003051 = 0x0;
    *(uint128_t*)0x600000003050 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000306f = 0x0;
    *(uint8_t*)0x60000000306e = 0x0;
    *(uint8_t*)0x60000000306d = 0x0;
    *(uint8_t*)0x60000000306c = 0x0;
    *(uint8_t*)0x60000000306b = 0x0;
    *(uint8_t*)0x60000000306a = 0x0;
    *(uint8_t*)0x600000003069 = 0x0;
    *(uint8_t*)0x600000003068 = 0x0;
    *(uint8_t*)0x600000003067 = 0x0;
    *(uint8_t*)0x600000003066 = 0x0;
    *(uint8_t*)0x600000003065 = 0x0;
    *(uint8_t*)0x600000003064 = 0x0;
    *(uint8_t*)0x600000003063 = 0x0;
    *(uint8_t*)0x600000003062 = 0x0;
    *(uint8_t*)0x600000003061 = 0x0;
    *(uint128_t*)0x600000003060 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000307f = 0x0;
    *(uint8_t*)0x60000000307e = 0x0;
    *(uint8_t*)0x60000000307d = 0x0;
    *(uint8_t*)0x60000000307c = 0x0;
    *(uint8_t*)0x60000000307b = 0x0;
    *(uint8_t*)0x60000000307a = 0x0;
    *(uint8_t*)0x600000003079 = 0x0;
    *(uint8_t*)0x600000003078 = 0x0;
    *(uint8_t*)0x600000003077 = 0x0;
    *(uint8_t*)0x600000003076 = 0x0;
    *(uint8_t*)0x600000003075 = 0x0;
    *(uint8_t*)0x600000003074 = 0x0;
    *(uint8_t*)0x600000003073 = 0x0;
    *(uint8_t*)0x600000003072 = 0x0;
    *(uint8_t*)0x600000003071 = 0x0;
    *(uint128_t*)0x600000003070 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000308f = 0x0;
    *(uint8_t*)0x60000000308e = 0x0;
    *(uint8_t*)0x60000000308d = 0x0;
    *(uint8_t*)0x60000000308c = 0x0;
    *(uint8_t*)0x60000000308b = 0x0;
    *(uint8_t*)0x60000000308a = 0x0;
    *(uint8_t*)0x600000003089 = 0x0;
    *(uint8_t*)0x600000003088 = 0x0;
    *(uint8_t*)0x600000003087 = 0x0;
    *(uint8_t*)0x600000003086 = 0x0;
    *(uint8_t*)0x600000003085 = 0x0;
    *(uint8_t*)0x600000003084 = 0x0;
    *(uint8_t*)0x600000003083 = 0x0;
    *(uint8_t*)0x600000003082 = 0x0;
    *(uint8_t*)0x600000003081 = 0x0;
    *(uint128_t*)0x600000003080 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000309f = 0x0;
    *(uint8_t*)0x60000000309e = 0x0;
    *(uint8_t*)0x60000000309d = 0x0;
    *(uint8_t*)0x60000000309c = 0x0;
    *(uint8_t*)0x60000000309b = 0x0;
    *(uint8_t*)0x60000000309a = 0x0;
    *(uint8_t*)0x600000003099 = 0x0;
    *(uint8_t*)0x600000003098 = 0x0;
    *(uint8_t*)0x600000003097 = 0x0;
    *(uint8_t*)0x600000003096 = 0x0;
    *(uint8_t*)0x600000003095 = 0x0;
    *(uint8_t*)0x600000003094 = 0x0;
    *(uint8_t*)0x600000003093 = 0x0;
    *(uint8_t*)0x600000003092 = 0x0;
    *(uint8_t*)0x600000003091 = 0x0;
    *(uint128_t*)0x600000003090 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000030af = 0x0;
    *(uint8_t*)0x6000000030ae = 0x0;
    *(uint8_t*)0x6000000030ad = 0x0;
    *(uint8_t*)0x6000000030ac = 0x0;
    *(uint8_t*)0x6000000030ab = 0x0;
    *(uint8_t*)0x6000000030aa = 0x0;
    *(uint8_t*)0x6000000030a9 = 0x0;
    *(uint8_t*)0x6000000030a8 = 0x0;
    *(uint8_t*)0x6000000030a7 = 0x0;
    *(uint8_t*)0x6000000030a6 = 0x0;
    *(uint8_t*)0x6000000030a5 = 0x0;
    *(uint8_t*)0x6000000030a4 = 0x0;
    *(uint8_t*)0x6000000030a3 = 0x0;
    *(uint8_t*)0x6000000030a2 = 0x0;
    *(uint8_t*)0x6000000030a1 = 0x0;
    *(uint128_t*)0x6000000030a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t496;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000030bf = 0x0;
    *(uint8_t*)0x6000000030be = 0x0;
    *(uint8_t*)0x6000000030bd = 0x0;
    *(uint8_t*)0x6000000030bc = 0x0;
    *(uint8_t*)0x6000000030bb = 0x0;
    *(uint8_t*)0x6000000030ba = 0x0;
    *(uint8_t*)0x6000000030b9 = 0x0;
    *(uint8_t*)0x6000000030b8 = 0x0;
    *(uint8_t*)0x6000000030b7 = 0x0;
    *(uint8_t*)0x6000000030b6 = 0x0;
    *(uint8_t*)0x6000000030b5 = 0x0;
    *(uint8_t*)0x6000000030b4 = 0x0;
    *(uint8_t*)0x6000000030b3 = 0x0;
    *(uint8_t*)0x6000000030b2 = 0x0;
    *(uint8_t*)0x6000000030b1 = 0x0;
    *(uint128_t*)0x6000000030b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000030cf = 0x0;
    *(uint8_t*)0x6000000030ce = 0x0;
    *(uint8_t*)0x6000000030cd = 0x0;
    *(uint8_t*)0x6000000030cc = 0x0;
    *(uint8_t*)0x6000000030cb = 0x0;
    *(uint8_t*)0x6000000030ca = 0x0;
    *(uint8_t*)0x6000000030c9 = 0x0;
    *(uint8_t*)0x6000000030c8 = 0x0;
    *(uint8_t*)0x6000000030c7 = 0x0;
    *(uint8_t*)0x6000000030c6 = 0x0;
    *(uint8_t*)0x6000000030c5 = 0x0;
    *(uint8_t*)0x6000000030c4 = 0x0;
    *(uint8_t*)0x6000000030c3 = 0x0;
    *(uint8_t*)0x6000000030c2 = 0x0;
    *(uint8_t*)0x6000000030c1 = 0x0;
    *(uint128_t*)0x6000000030c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000030df = 0x0;
    *(uint8_t*)0x6000000030de = 0x0;
    *(uint8_t*)0x6000000030dd = 0x0;
    *(uint8_t*)0x6000000030dc = 0x0;
    *(uint8_t*)0x6000000030db = 0x0;
    *(uint8_t*)0x6000000030da = 0x0;
    *(uint8_t*)0x6000000030d9 = 0x0;
    *(uint8_t*)0x6000000030d8 = 0x0;
    *(uint8_t*)0x6000000030d7 = 0x0;
    *(uint8_t*)0x6000000030d6 = 0x0;
    *(uint8_t*)0x6000000030d5 = 0x0;
    *(uint8_t*)0x6000000030d4 = 0x0;
    *(uint8_t*)0x6000000030d3 = 0x0;
    *(uint8_t*)0x6000000030d2 = 0x0;
    *(uint8_t*)0x6000000030d1 = 0x0;
    *(uint128_t*)0x6000000030d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000030ef = 0x0;
    *(uint8_t*)0x6000000030ee = 0x0;
    *(uint8_t*)0x6000000030ed = 0x0;
    *(uint8_t*)0x6000000030ec = 0x0;
    *(uint8_t*)0x6000000030eb = 0x0;
    *(uint8_t*)0x6000000030ea = 0x0;
    *(uint8_t*)0x6000000030e9 = 0x0;
    *(uint8_t*)0x6000000030e8 = 0x0;
    *(uint8_t*)0x6000000030e7 = 0x0;
    *(uint8_t*)0x6000000030e6 = 0x0;
    *(uint8_t*)0x6000000030e5 = 0x0;
    *(uint8_t*)0x6000000030e4 = 0x0;
    *(uint8_t*)0x6000000030e3 = 0x0;
    *(uint8_t*)0x6000000030e2 = 0x0;
    *(uint8_t*)0x6000000030e1 = 0x0;
    *(uint128_t*)0x6000000030e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000030ff = 0x0;
    *(uint8_t*)0x6000000030fe = 0x0;
    *(uint8_t*)0x6000000030fd = 0x0;
    *(uint8_t*)0x6000000030fc = 0x0;
    *(uint8_t*)0x6000000030fb = 0x0;
    *(uint8_t*)0x6000000030fa = 0x0;
    *(uint8_t*)0x6000000030f9 = 0x0;
    *(uint8_t*)0x6000000030f8 = 0x0;
    *(uint8_t*)0x6000000030f7 = 0x0;
    *(uint8_t*)0x6000000030f6 = 0x0;
    *(uint8_t*)0x6000000030f5 = 0x0;
    *(uint8_t*)0x6000000030f4 = 0x0;
    *(uint8_t*)0x6000000030f3 = 0x0;
    *(uint8_t*)0x6000000030f2 = 0x0;
    *(uint8_t*)0x6000000030f1 = 0x0;
    *(uint128_t*)0x6000000030f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000310f = 0x0;
    *(uint8_t*)0x60000000310e = 0x0;
    *(uint8_t*)0x60000000310d = 0x0;
    *(uint8_t*)0x60000000310c = 0x0;
    *(uint8_t*)0x60000000310b = 0x0;
    *(uint8_t*)0x60000000310a = 0x0;
    *(uint8_t*)0x600000003109 = 0x0;
    *(uint8_t*)0x600000003108 = 0x0;
    *(uint8_t*)0x600000003107 = 0x0;
    *(uint8_t*)0x600000003106 = 0x0;
    *(uint8_t*)0x600000003105 = 0x0;
    *(uint8_t*)0x600000003104 = 0x0;
    *(uint8_t*)0x600000003103 = 0x0;
    *(uint8_t*)0x600000003102 = 0x0;
    *(uint8_t*)0x600000003101 = 0x0;
    *(uint128_t*)0x600000003100 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000311f = 0x0;
    *(uint8_t*)0x60000000311e = 0x0;
    *(uint8_t*)0x60000000311d = 0x0;
    *(uint8_t*)0x60000000311c = 0x0;
    *(uint8_t*)0x60000000311b = 0x0;
    *(uint8_t*)0x60000000311a = 0x0;
    *(uint8_t*)0x600000003119 = 0x0;
    *(uint8_t*)0x600000003118 = 0x0;
    *(uint8_t*)0x600000003117 = 0x0;
    *(uint8_t*)0x600000003116 = 0x0;
    *(uint8_t*)0x600000003115 = 0x0;
    *(uint8_t*)0x600000003114 = 0x0;
    *(uint8_t*)0x600000003113 = 0x0;
    *(uint8_t*)0x600000003112 = 0x0;
    *(uint8_t*)0x600000003111 = 0x0;
    *(uint128_t*)0x600000003110 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000312f = 0x0;
    *(uint8_t*)0x60000000312e = 0x0;
    *(uint8_t*)0x60000000312d = 0x0;
    *(uint8_t*)0x60000000312c = 0x0;
    *(uint8_t*)0x60000000312b = 0x0;
    *(uint8_t*)0x60000000312a = 0x0;
    *(uint8_t*)0x600000003129 = 0x0;
    *(uint8_t*)0x600000003128 = 0x0;
    *(uint8_t*)0x600000003127 = 0x0;
    *(uint8_t*)0x600000003126 = 0x0;
    *(uint8_t*)0x600000003125 = 0x0;
    *(uint8_t*)0x600000003124 = 0x0;
    *(uint8_t*)0x600000003123 = 0x0;
    *(uint8_t*)0x600000003122 = 0x0;
    *(uint8_t*)0x600000003121 = 0x0;
    *(uint128_t*)0x600000003120 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t499;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000313f = 0x0;
    *(uint8_t*)0x60000000313e = 0x0;
    *(uint8_t*)0x60000000313d = 0x0;
    *(uint8_t*)0x60000000313c = 0x0;
    *(uint8_t*)0x60000000313b = 0x0;
    *(uint8_t*)0x60000000313a = 0x0;
    *(uint8_t*)0x600000003139 = 0x0;
    *(uint8_t*)0x600000003138 = 0x0;
    *(uint8_t*)0x600000003137 = 0x0;
    *(uint8_t*)0x600000003136 = 0x0;
    *(uint8_t*)0x600000003135 = 0x0;
    *(uint8_t*)0x600000003134 = 0x0;
    *(uint8_t*)0x600000003133 = 0x0;
    *(uint8_t*)0x600000003132 = 0x0;
    *(uint8_t*)0x600000003131 = 0x0;
    *(uint128_t*)0x600000003130 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000314f = 0x0;
    *(uint8_t*)0x60000000314e = 0x0;
    *(uint8_t*)0x60000000314d = 0x0;
    *(uint8_t*)0x60000000314c = 0x0;
    *(uint8_t*)0x60000000314b = 0x0;
    *(uint8_t*)0x60000000314a = 0x0;
    *(uint8_t*)0x600000003149 = 0x0;
    *(uint8_t*)0x600000003148 = 0x0;
    *(uint8_t*)0x600000003147 = 0x0;
    *(uint8_t*)0x600000003146 = 0x0;
    *(uint8_t*)0x600000003145 = 0x0;
    *(uint8_t*)0x600000003144 = 0x0;
    *(uint8_t*)0x600000003143 = 0x0;
    *(uint8_t*)0x600000003142 = 0x0;
    *(uint8_t*)0x600000003141 = 0x0;
    *(uint128_t*)0x600000003140 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000315f = 0x0;
    *(uint8_t*)0x60000000315e = 0x0;
    *(uint8_t*)0x60000000315d = 0x0;
    *(uint8_t*)0x60000000315c = 0x0;
    *(uint8_t*)0x60000000315b = 0x0;
    *(uint8_t*)0x60000000315a = 0x0;
    *(uint8_t*)0x600000003159 = 0x0;
    *(uint8_t*)0x600000003158 = 0x0;
    *(uint8_t*)0x600000003157 = 0x0;
    *(uint8_t*)0x600000003156 = 0x0;
    *(uint8_t*)0x600000003155 = 0x0;
    *(uint8_t*)0x600000003154 = 0x0;
    *(uint8_t*)0x600000003153 = 0x0;
    *(uint8_t*)0x600000003152 = 0x0;
    *(uint8_t*)0x600000003151 = 0x0;
    *(uint128_t*)0x600000003150 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000316f = 0x0;
    *(uint8_t*)0x60000000316e = 0x0;
    *(uint8_t*)0x60000000316d = 0x0;
    *(uint8_t*)0x60000000316c = 0x0;
    *(uint8_t*)0x60000000316b = 0x0;
    *(uint8_t*)0x60000000316a = 0x0;
    *(uint8_t*)0x600000003169 = 0x0;
    *(uint8_t*)0x600000003168 = 0x0;
    *(uint8_t*)0x600000003167 = 0x0;
    *(uint8_t*)0x600000003166 = 0x0;
    *(uint8_t*)0x600000003165 = 0x0;
    *(uint8_t*)0x600000003164 = 0x0;
    *(uint8_t*)0x600000003163 = 0x0;
    *(uint8_t*)0x600000003162 = 0x0;
    *(uint8_t*)0x600000003161 = 0x0;
    *(uint128_t*)0x600000003160 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000317f = 0x0;
    *(uint8_t*)0x60000000317e = 0x0;
    *(uint8_t*)0x60000000317d = 0x0;
    *(uint8_t*)0x60000000317c = 0x0;
    *(uint8_t*)0x60000000317b = 0x0;
    *(uint8_t*)0x60000000317a = 0x0;
    *(uint8_t*)0x600000003179 = 0x0;
    *(uint8_t*)0x600000003178 = 0x0;
    *(uint8_t*)0x600000003177 = 0x0;
    *(uint8_t*)0x600000003176 = 0x0;
    *(uint8_t*)0x600000003175 = 0x0;
    *(uint8_t*)0x600000003174 = 0x0;
    *(uint8_t*)0x600000003173 = 0x0;
    *(uint8_t*)0x600000003172 = 0x0;
    *(uint8_t*)0x600000003171 = 0x0;
    *(uint128_t*)0x600000003170 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000318f = 0x0;
    *(uint8_t*)0x60000000318e = 0x0;
    *(uint8_t*)0x60000000318d = 0x0;
    *(uint8_t*)0x60000000318c = 0x0;
    *(uint8_t*)0x60000000318b = 0x0;
    *(uint8_t*)0x60000000318a = 0x0;
    *(uint8_t*)0x600000003189 = 0x0;
    *(uint8_t*)0x600000003188 = 0x0;
    *(uint8_t*)0x600000003187 = 0x0;
    *(uint8_t*)0x600000003186 = 0x0;
    *(uint8_t*)0x600000003185 = 0x0;
    *(uint8_t*)0x600000003184 = 0x0;
    *(uint8_t*)0x600000003183 = 0x0;
    *(uint8_t*)0x600000003182 = 0x0;
    *(uint8_t*)0x600000003181 = 0x0;
    *(uint128_t*)0x600000003180 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000319f = 0x0;
    *(uint8_t*)0x60000000319e = 0x0;
    *(uint8_t*)0x60000000319d = 0x0;
    *(uint8_t*)0x60000000319c = 0x0;
    *(uint8_t*)0x60000000319b = 0x0;
    *(uint8_t*)0x60000000319a = 0x0;
    *(uint8_t*)0x600000003199 = 0x0;
    *(uint8_t*)0x600000003198 = 0x0;
    *(uint8_t*)0x600000003197 = 0x0;
    *(uint8_t*)0x600000003196 = 0x0;
    *(uint8_t*)0x600000003195 = 0x0;
    *(uint8_t*)0x600000003194 = 0x0;
    *(uint8_t*)0x600000003193 = 0x0;
    *(uint8_t*)0x600000003192 = 0x0;
    *(uint8_t*)0x600000003191 = 0x0;
    *(uint128_t*)0x600000003190 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000031af = 0x0;
    *(uint8_t*)0x6000000031ae = 0x0;
    *(uint8_t*)0x6000000031ad = 0x0;
    *(uint8_t*)0x6000000031ac = 0x0;
    *(uint8_t*)0x6000000031ab = 0x0;
    *(uint8_t*)0x6000000031aa = 0x0;
    *(uint8_t*)0x6000000031a9 = 0x0;
    *(uint8_t*)0x6000000031a8 = 0x0;
    *(uint8_t*)0x6000000031a7 = 0x0;
    *(uint8_t*)0x6000000031a6 = 0x0;
    *(uint8_t*)0x6000000031a5 = 0x0;
    *(uint8_t*)0x6000000031a4 = 0x0;
    *(uint8_t*)0x6000000031a3 = 0x0;
    *(uint8_t*)0x6000000031a2 = 0x0;
    *(uint8_t*)0x6000000031a1 = 0x0;
    *(uint128_t*)0x6000000031a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t502;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000031bf = 0x0;
    *(uint8_t*)0x6000000031be = 0x0;
    *(uint8_t*)0x6000000031bd = 0x0;
    *(uint8_t*)0x6000000031bc = 0x0;
    *(uint8_t*)0x6000000031bb = 0x0;
    *(uint8_t*)0x6000000031ba = 0x0;
    *(uint8_t*)0x6000000031b9 = 0x0;
    *(uint8_t*)0x6000000031b8 = 0x0;
    *(uint8_t*)0x6000000031b7 = 0x0;
    *(uint8_t*)0x6000000031b6 = 0x0;
    *(uint8_t*)0x6000000031b5 = 0x0;
    *(uint8_t*)0x6000000031b4 = 0x0;
    *(uint8_t*)0x6000000031b3 = 0x0;
    *(uint8_t*)0x6000000031b2 = 0x0;
    *(uint8_t*)0x6000000031b1 = 0x0;
    *(uint128_t*)0x6000000031b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000031cf = 0x0;
    *(uint8_t*)0x6000000031ce = 0x0;
    *(uint8_t*)0x6000000031cd = 0x0;
    *(uint8_t*)0x6000000031cc = 0x0;
    *(uint8_t*)0x6000000031cb = 0x0;
    *(uint8_t*)0x6000000031ca = 0x0;
    *(uint8_t*)0x6000000031c9 = 0x0;
    *(uint8_t*)0x6000000031c8 = 0x0;
    *(uint8_t*)0x6000000031c7 = 0x0;
    *(uint8_t*)0x6000000031c6 = 0x0;
    *(uint8_t*)0x6000000031c5 = 0x0;
    *(uint8_t*)0x6000000031c4 = 0x0;
    *(uint8_t*)0x6000000031c3 = 0x0;
    *(uint8_t*)0x6000000031c2 = 0x0;
    *(uint8_t*)0x6000000031c1 = 0x0;
    *(uint128_t*)0x6000000031c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000031df = 0x0;
    *(uint8_t*)0x6000000031de = 0x0;
    *(uint8_t*)0x6000000031dd = 0x0;
    *(uint8_t*)0x6000000031dc = 0x0;
    *(uint8_t*)0x6000000031db = 0x0;
    *(uint8_t*)0x6000000031da = 0x0;
    *(uint8_t*)0x6000000031d9 = 0x0;
    *(uint8_t*)0x6000000031d8 = 0x0;
    *(uint8_t*)0x6000000031d7 = 0x0;
    *(uint8_t*)0x6000000031d6 = 0x0;
    *(uint8_t*)0x6000000031d5 = 0x0;
    *(uint8_t*)0x6000000031d4 = 0x0;
    *(uint8_t*)0x6000000031d3 = 0x0;
    *(uint8_t*)0x6000000031d2 = 0x0;
    *(uint8_t*)0x6000000031d1 = 0x0;
    *(uint128_t*)0x6000000031d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000031ef = 0x0;
    *(uint8_t*)0x6000000031ee = 0x0;
    *(uint8_t*)0x6000000031ed = 0x0;
    *(uint8_t*)0x6000000031ec = 0x0;
    *(uint8_t*)0x6000000031eb = 0x0;
    *(uint8_t*)0x6000000031ea = 0x0;
    *(uint8_t*)0x6000000031e9 = 0x0;
    *(uint8_t*)0x6000000031e8 = 0x0;
    *(uint8_t*)0x6000000031e7 = 0x0;
    *(uint8_t*)0x6000000031e6 = 0x0;
    *(uint8_t*)0x6000000031e5 = 0x0;
    *(uint8_t*)0x6000000031e4 = 0x0;
    *(uint8_t*)0x6000000031e3 = 0x0;
    *(uint8_t*)0x6000000031e2 = 0x0;
    *(uint8_t*)0x6000000031e1 = 0x0;
    *(uint128_t*)0x6000000031e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000031ff = 0x0;
    *(uint8_t*)0x6000000031fe = 0x0;
    *(uint8_t*)0x6000000031fd = 0x0;
    *(uint8_t*)0x6000000031fc = 0x0;
    *(uint8_t*)0x6000000031fb = 0x0;
    *(uint8_t*)0x6000000031fa = 0x0;
    *(uint8_t*)0x6000000031f9 = 0x0;
    *(uint8_t*)0x6000000031f8 = 0x0;
    *(uint8_t*)0x6000000031f7 = 0x0;
    *(uint8_t*)0x6000000031f6 = 0x0;
    *(uint8_t*)0x6000000031f5 = 0x0;
    *(uint8_t*)0x6000000031f4 = 0x0;
    *(uint8_t*)0x6000000031f3 = 0x0;
    *(uint8_t*)0x6000000031f2 = 0x0;
    *(uint8_t*)0x6000000031f1 = 0x0;
    *(uint128_t*)0x6000000031f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000320f = 0x0;
    *(uint8_t*)0x60000000320e = 0x0;
    *(uint8_t*)0x60000000320d = 0x0;
    *(uint8_t*)0x60000000320c = 0x0;
    *(uint8_t*)0x60000000320b = 0x0;
    *(uint8_t*)0x60000000320a = 0x0;
    *(uint8_t*)0x600000003209 = 0x0;
    *(uint8_t*)0x600000003208 = 0x0;
    *(uint8_t*)0x600000003207 = 0x0;
    *(uint8_t*)0x600000003206 = 0x0;
    *(uint8_t*)0x600000003205 = 0x0;
    *(uint8_t*)0x600000003204 = 0x0;
    *(uint8_t*)0x600000003203 = 0x0;
    *(uint8_t*)0x600000003202 = 0x0;
    *(uint8_t*)0x600000003201 = 0x0;
    *(uint128_t*)0x600000003200 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000321f = 0x0;
    *(uint8_t*)0x60000000321e = 0x0;
    *(uint8_t*)0x60000000321d = 0x0;
    *(uint8_t*)0x60000000321c = 0x0;
    *(uint8_t*)0x60000000321b = 0x0;
    *(uint8_t*)0x60000000321a = 0x0;
    *(uint8_t*)0x600000003219 = 0x0;
    *(uint8_t*)0x600000003218 = 0x0;
    *(uint8_t*)0x600000003217 = 0x0;
    *(uint8_t*)0x600000003216 = 0x0;
    *(uint8_t*)0x600000003215 = 0x0;
    *(uint8_t*)0x600000003214 = 0x0;
    *(uint8_t*)0x600000003213 = 0x0;
    *(uint8_t*)0x600000003212 = 0x0;
    *(uint8_t*)0x600000003211 = 0x0;
    *(uint128_t*)0x600000003210 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000322f = 0x0;
    *(uint8_t*)0x60000000322e = 0x0;
    *(uint8_t*)0x60000000322d = 0x0;
    *(uint8_t*)0x60000000322c = 0x0;
    *(uint8_t*)0x60000000322b = 0x0;
    *(uint8_t*)0x60000000322a = 0x0;
    *(uint8_t*)0x600000003229 = 0x0;
    *(uint8_t*)0x600000003228 = 0x0;
    *(uint8_t*)0x600000003227 = 0x0;
    *(uint8_t*)0x600000003226 = 0x0;
    *(uint8_t*)0x600000003225 = 0x0;
    *(uint8_t*)0x600000003224 = 0x0;
    *(uint8_t*)0x600000003223 = 0x0;
    *(uint8_t*)0x600000003222 = 0x0;
    *(uint8_t*)0x600000003221 = 0x0;
    *(uint128_t*)0x600000003220 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t505;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000323f = 0x0;
    *(uint8_t*)0x60000000323e = 0x0;
    *(uint8_t*)0x60000000323d = 0x0;
    *(uint8_t*)0x60000000323c = 0x0;
    *(uint8_t*)0x60000000323b = 0x0;
    *(uint8_t*)0x60000000323a = 0x0;
    *(uint8_t*)0x600000003239 = 0x0;
    *(uint8_t*)0x600000003238 = 0x0;
    *(uint8_t*)0x600000003237 = 0x0;
    *(uint8_t*)0x600000003236 = 0x0;
    *(uint8_t*)0x600000003235 = 0x0;
    *(uint8_t*)0x600000003234 = 0x0;
    *(uint8_t*)0x600000003233 = 0x0;
    *(uint8_t*)0x600000003232 = 0x0;
    *(uint8_t*)0x600000003231 = 0x0;
    *(uint128_t*)0x600000003230 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000324f = 0x0;
    *(uint8_t*)0x60000000324e = 0x0;
    *(uint8_t*)0x60000000324d = 0x0;
    *(uint8_t*)0x60000000324c = 0x0;
    *(uint8_t*)0x60000000324b = 0x0;
    *(uint8_t*)0x60000000324a = 0x0;
    *(uint8_t*)0x600000003249 = 0x0;
    *(uint8_t*)0x600000003248 = 0x0;
    *(uint8_t*)0x600000003247 = 0x0;
    *(uint8_t*)0x600000003246 = 0x0;
    *(uint8_t*)0x600000003245 = 0x0;
    *(uint8_t*)0x600000003244 = 0x0;
    *(uint8_t*)0x600000003243 = 0x0;
    *(uint8_t*)0x600000003242 = 0x0;
    *(uint8_t*)0x600000003241 = 0x0;
    *(uint128_t*)0x600000003240 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000325f = 0x0;
    *(uint8_t*)0x60000000325e = 0x0;
    *(uint8_t*)0x60000000325d = 0x0;
    *(uint8_t*)0x60000000325c = 0x0;
    *(uint8_t*)0x60000000325b = 0x0;
    *(uint8_t*)0x60000000325a = 0x0;
    *(uint8_t*)0x600000003259 = 0x0;
    *(uint8_t*)0x600000003258 = 0x0;
    *(uint8_t*)0x600000003257 = 0x0;
    *(uint8_t*)0x600000003256 = 0x0;
    *(uint8_t*)0x600000003255 = 0x0;
    *(uint8_t*)0x600000003254 = 0x0;
    *(uint8_t*)0x600000003253 = 0x0;
    *(uint8_t*)0x600000003252 = 0x0;
    *(uint8_t*)0x600000003251 = 0x0;
    *(uint128_t*)0x600000003250 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000326f = 0x0;
    *(uint8_t*)0x60000000326e = 0x0;
    *(uint8_t*)0x60000000326d = 0x0;
    *(uint8_t*)0x60000000326c = 0x0;
    *(uint8_t*)0x60000000326b = 0x0;
    *(uint8_t*)0x60000000326a = 0x0;
    *(uint8_t*)0x600000003269 = 0x0;
    *(uint8_t*)0x600000003268 = 0x0;
    *(uint8_t*)0x600000003267 = 0x0;
    *(uint8_t*)0x600000003266 = 0x0;
    *(uint8_t*)0x600000003265 = 0x0;
    *(uint8_t*)0x600000003264 = 0x0;
    *(uint8_t*)0x600000003263 = 0x0;
    *(uint8_t*)0x600000003262 = 0x0;
    *(uint8_t*)0x600000003261 = 0x0;
    *(uint128_t*)0x600000003260 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000327f = 0x0;
    *(uint8_t*)0x60000000327e = 0x0;
    *(uint8_t*)0x60000000327d = 0x0;
    *(uint8_t*)0x60000000327c = 0x0;
    *(uint8_t*)0x60000000327b = 0x0;
    *(uint8_t*)0x60000000327a = 0x0;
    *(uint8_t*)0x600000003279 = 0x0;
    *(uint8_t*)0x600000003278 = 0x0;
    *(uint8_t*)0x600000003277 = 0x0;
    *(uint8_t*)0x600000003276 = 0x0;
    *(uint8_t*)0x600000003275 = 0x0;
    *(uint8_t*)0x600000003274 = 0x0;
    *(uint8_t*)0x600000003273 = 0x0;
    *(uint8_t*)0x600000003272 = 0x0;
    *(uint8_t*)0x600000003271 = 0x0;
    *(uint128_t*)0x600000003270 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000328f = 0x0;
    *(uint8_t*)0x60000000328e = 0x0;
    *(uint8_t*)0x60000000328d = 0x0;
    *(uint8_t*)0x60000000328c = 0x0;
    *(uint8_t*)0x60000000328b = 0x0;
    *(uint8_t*)0x60000000328a = 0x0;
    *(uint8_t*)0x600000003289 = 0x0;
    *(uint8_t*)0x600000003288 = 0x0;
    *(uint8_t*)0x600000003287 = 0x0;
    *(uint8_t*)0x600000003286 = 0x0;
    *(uint8_t*)0x600000003285 = 0x0;
    *(uint8_t*)0x600000003284 = 0x0;
    *(uint8_t*)0x600000003283 = 0x0;
    *(uint8_t*)0x600000003282 = 0x0;
    *(uint8_t*)0x600000003281 = 0x0;
    *(uint128_t*)0x600000003280 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000329f = 0x0;
    *(uint8_t*)0x60000000329e = 0x0;
    *(uint8_t*)0x60000000329d = 0x0;
    *(uint8_t*)0x60000000329c = 0x0;
    *(uint8_t*)0x60000000329b = 0x0;
    *(uint8_t*)0x60000000329a = 0x0;
    *(uint8_t*)0x600000003299 = 0x0;
    *(uint8_t*)0x600000003298 = 0x0;
    *(uint8_t*)0x600000003297 = 0x0;
    *(uint8_t*)0x600000003296 = 0x0;
    *(uint8_t*)0x600000003295 = 0x0;
    *(uint8_t*)0x600000003294 = 0x0;
    *(uint8_t*)0x600000003293 = 0x0;
    *(uint8_t*)0x600000003292 = 0x0;
    *(uint8_t*)0x600000003291 = 0x0;
    *(uint128_t*)0x600000003290 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000032af = 0x0;
    *(uint8_t*)0x6000000032ae = 0x0;
    *(uint8_t*)0x6000000032ad = 0x0;
    *(uint8_t*)0x6000000032ac = 0x0;
    *(uint8_t*)0x6000000032ab = 0x0;
    *(uint8_t*)0x6000000032aa = 0x0;
    *(uint8_t*)0x6000000032a9 = 0x0;
    *(uint8_t*)0x6000000032a8 = 0x0;
    *(uint8_t*)0x6000000032a7 = 0x0;
    *(uint8_t*)0x6000000032a6 = 0x0;
    *(uint8_t*)0x6000000032a5 = 0x0;
    *(uint8_t*)0x6000000032a4 = 0x0;
    *(uint8_t*)0x6000000032a3 = 0x0;
    *(uint8_t*)0x6000000032a2 = 0x0;
    *(uint8_t*)0x6000000032a1 = 0x0;
    *(uint128_t*)0x6000000032a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t508;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000032bf = 0x0;
    *(uint8_t*)0x6000000032be = 0x0;
    *(uint8_t*)0x6000000032bd = 0x0;
    *(uint8_t*)0x6000000032bc = 0x0;
    *(uint8_t*)0x6000000032bb = 0x0;
    *(uint8_t*)0x6000000032ba = 0x0;
    *(uint8_t*)0x6000000032b9 = 0x0;
    *(uint8_t*)0x6000000032b8 = 0x0;
    *(uint8_t*)0x6000000032b7 = 0x0;
    *(uint8_t*)0x6000000032b6 = 0x0;
    *(uint8_t*)0x6000000032b5 = 0x0;
    *(uint8_t*)0x6000000032b4 = 0x0;
    *(uint8_t*)0x6000000032b3 = 0x0;
    *(uint8_t*)0x6000000032b2 = 0x0;
    *(uint8_t*)0x6000000032b1 = 0x0;
    *(uint128_t*)0x6000000032b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000032cf = 0x0;
    *(uint8_t*)0x6000000032ce = 0x0;
    *(uint8_t*)0x6000000032cd = 0x0;
    *(uint8_t*)0x6000000032cc = 0x0;
    *(uint8_t*)0x6000000032cb = 0x0;
    *(uint8_t*)0x6000000032ca = 0x0;
    *(uint8_t*)0x6000000032c9 = 0x0;
    *(uint8_t*)0x6000000032c8 = 0x0;
    *(uint8_t*)0x6000000032c7 = 0x0;
    *(uint8_t*)0x6000000032c6 = 0x0;
    *(uint8_t*)0x6000000032c5 = 0x0;
    *(uint8_t*)0x6000000032c4 = 0x0;
    *(uint8_t*)0x6000000032c3 = 0x0;
    *(uint8_t*)0x6000000032c2 = 0x0;
    *(uint8_t*)0x6000000032c1 = 0x0;
    *(uint128_t*)0x6000000032c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000032df = 0x0;
    *(uint8_t*)0x6000000032de = 0x0;
    *(uint8_t*)0x6000000032dd = 0x0;
    *(uint8_t*)0x6000000032dc = 0x0;
    *(uint8_t*)0x6000000032db = 0x0;
    *(uint8_t*)0x6000000032da = 0x0;
    *(uint8_t*)0x6000000032d9 = 0x0;
    *(uint8_t*)0x6000000032d8 = 0x0;
    *(uint8_t*)0x6000000032d7 = 0x0;
    *(uint8_t*)0x6000000032d6 = 0x0;
    *(uint8_t*)0x6000000032d5 = 0x0;
    *(uint8_t*)0x6000000032d4 = 0x0;
    *(uint8_t*)0x6000000032d3 = 0x0;
    *(uint8_t*)0x6000000032d2 = 0x0;
    *(uint8_t*)0x6000000032d1 = 0x0;
    *(uint128_t*)0x6000000032d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000032ef = 0x0;
    *(uint8_t*)0x6000000032ee = 0x0;
    *(uint8_t*)0x6000000032ed = 0x0;
    *(uint8_t*)0x6000000032ec = 0x0;
    *(uint8_t*)0x6000000032eb = 0x0;
    *(uint8_t*)0x6000000032ea = 0x0;
    *(uint8_t*)0x6000000032e9 = 0x0;
    *(uint8_t*)0x6000000032e8 = 0x0;
    *(uint8_t*)0x6000000032e7 = 0x0;
    *(uint8_t*)0x6000000032e6 = 0x0;
    *(uint8_t*)0x6000000032e5 = 0x0;
    *(uint8_t*)0x6000000032e4 = 0x0;
    *(uint8_t*)0x6000000032e3 = 0x0;
    *(uint8_t*)0x6000000032e2 = 0x0;
    *(uint8_t*)0x6000000032e1 = 0x0;
    *(uint128_t*)0x6000000032e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000032ff = 0x0;
    *(uint8_t*)0x6000000032fe = 0x0;
    *(uint8_t*)0x6000000032fd = 0x0;
    *(uint8_t*)0x6000000032fc = 0x0;
    *(uint8_t*)0x6000000032fb = 0x0;
    *(uint8_t*)0x6000000032fa = 0x0;
    *(uint8_t*)0x6000000032f9 = 0x0;
    *(uint8_t*)0x6000000032f8 = 0x0;
    *(uint8_t*)0x6000000032f7 = 0x0;
    *(uint8_t*)0x6000000032f6 = 0x0;
    *(uint8_t*)0x6000000032f5 = 0x0;
    *(uint8_t*)0x6000000032f4 = 0x0;
    *(uint8_t*)0x6000000032f3 = 0x0;
    *(uint8_t*)0x6000000032f2 = 0x0;
    *(uint8_t*)0x6000000032f1 = 0x0;
    *(uint128_t*)0x6000000032f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000330f = 0x0;
    *(uint8_t*)0x60000000330e = 0x0;
    *(uint8_t*)0x60000000330d = 0x0;
    *(uint8_t*)0x60000000330c = 0x0;
    *(uint8_t*)0x60000000330b = 0x0;
    *(uint8_t*)0x60000000330a = 0x0;
    *(uint8_t*)0x600000003309 = 0x0;
    *(uint8_t*)0x600000003308 = 0x0;
    *(uint8_t*)0x600000003307 = 0x0;
    *(uint8_t*)0x600000003306 = 0x0;
    *(uint8_t*)0x600000003305 = 0x0;
    *(uint8_t*)0x600000003304 = 0x0;
    *(uint8_t*)0x600000003303 = 0x0;
    *(uint8_t*)0x600000003302 = 0x0;
    *(uint8_t*)0x600000003301 = 0x0;
    *(uint128_t*)0x600000003300 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000331f = 0x0;
    *(uint8_t*)0x60000000331e = 0x0;
    *(uint8_t*)0x60000000331d = 0x0;
    *(uint8_t*)0x60000000331c = 0x0;
    *(uint8_t*)0x60000000331b = 0x0;
    *(uint8_t*)0x60000000331a = 0x0;
    *(uint8_t*)0x600000003319 = 0x0;
    *(uint8_t*)0x600000003318 = 0x0;
    *(uint8_t*)0x600000003317 = 0x0;
    *(uint8_t*)0x600000003316 = 0x0;
    *(uint8_t*)0x600000003315 = 0x0;
    *(uint8_t*)0x600000003314 = 0x0;
    *(uint8_t*)0x600000003313 = 0x0;
    *(uint8_t*)0x600000003312 = 0x0;
    *(uint8_t*)0x600000003311 = 0x0;
    *(uint128_t*)0x600000003310 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000332f = 0x0;
    *(uint8_t*)0x60000000332e = 0x0;
    *(uint8_t*)0x60000000332d = 0x0;
    *(uint8_t*)0x60000000332c = 0x0;
    *(uint8_t*)0x60000000332b = 0x0;
    *(uint8_t*)0x60000000332a = 0x0;
    *(uint8_t*)0x600000003329 = 0x0;
    *(uint8_t*)0x600000003328 = 0x0;
    *(uint8_t*)0x600000003327 = 0x0;
    *(uint8_t*)0x600000003326 = 0x0;
    *(uint8_t*)0x600000003325 = 0x0;
    *(uint8_t*)0x600000003324 = 0x0;
    *(uint8_t*)0x600000003323 = 0x0;
    *(uint8_t*)0x600000003322 = 0x0;
    *(uint8_t*)0x600000003321 = 0x0;
    *(uint128_t*)0x600000003320 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t511;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000333f = 0x0;
    *(uint8_t*)0x60000000333e = 0x0;
    *(uint8_t*)0x60000000333d = 0x0;
    *(uint8_t*)0x60000000333c = 0x0;
    *(uint8_t*)0x60000000333b = 0x0;
    *(uint8_t*)0x60000000333a = 0x0;
    *(uint8_t*)0x600000003339 = 0x0;
    *(uint8_t*)0x600000003338 = 0x0;
    *(uint8_t*)0x600000003337 = 0x0;
    *(uint8_t*)0x600000003336 = 0x0;
    *(uint8_t*)0x600000003335 = 0x0;
    *(uint8_t*)0x600000003334 = 0x0;
    *(uint8_t*)0x600000003333 = 0x0;
    *(uint8_t*)0x600000003332 = 0x0;
    *(uint8_t*)0x600000003331 = 0x0;
    *(uint128_t*)0x600000003330 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000334f = 0x0;
    *(uint8_t*)0x60000000334e = 0x0;
    *(uint8_t*)0x60000000334d = 0x0;
    *(uint8_t*)0x60000000334c = 0x0;
    *(uint8_t*)0x60000000334b = 0x0;
    *(uint8_t*)0x60000000334a = 0x0;
    *(uint8_t*)0x600000003349 = 0x0;
    *(uint8_t*)0x600000003348 = 0x0;
    *(uint8_t*)0x600000003347 = 0x0;
    *(uint8_t*)0x600000003346 = 0x0;
    *(uint8_t*)0x600000003345 = 0x0;
    *(uint8_t*)0x600000003344 = 0x0;
    *(uint8_t*)0x600000003343 = 0x0;
    *(uint8_t*)0x600000003342 = 0x0;
    *(uint8_t*)0x600000003341 = 0x0;
    *(uint128_t*)0x600000003340 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000335f = 0x0;
    *(uint8_t*)0x60000000335e = 0x0;
    *(uint8_t*)0x60000000335d = 0x0;
    *(uint8_t*)0x60000000335c = 0x0;
    *(uint8_t*)0x60000000335b = 0x0;
    *(uint8_t*)0x60000000335a = 0x0;
    *(uint8_t*)0x600000003359 = 0x0;
    *(uint8_t*)0x600000003358 = 0x0;
    *(uint8_t*)0x600000003357 = 0x0;
    *(uint8_t*)0x600000003356 = 0x0;
    *(uint8_t*)0x600000003355 = 0x0;
    *(uint8_t*)0x600000003354 = 0x0;
    *(uint8_t*)0x600000003353 = 0x0;
    *(uint8_t*)0x600000003352 = 0x0;
    *(uint8_t*)0x600000003351 = 0x0;
    *(uint128_t*)0x600000003350 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000336f = 0x0;
    *(uint8_t*)0x60000000336e = 0x0;
    *(uint8_t*)0x60000000336d = 0x0;
    *(uint8_t*)0x60000000336c = 0x0;
    *(uint8_t*)0x60000000336b = 0x0;
    *(uint8_t*)0x60000000336a = 0x0;
    *(uint8_t*)0x600000003369 = 0x0;
    *(uint8_t*)0x600000003368 = 0x0;
    *(uint8_t*)0x600000003367 = 0x0;
    *(uint8_t*)0x600000003366 = 0x0;
    *(uint8_t*)0x600000003365 = 0x0;
    *(uint8_t*)0x600000003364 = 0x0;
    *(uint8_t*)0x600000003363 = 0x0;
    *(uint8_t*)0x600000003362 = 0x0;
    *(uint8_t*)0x600000003361 = 0x0;
    *(uint128_t*)0x600000003360 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000337f = 0x0;
    *(uint8_t*)0x60000000337e = 0x0;
    *(uint8_t*)0x60000000337d = 0x0;
    *(uint8_t*)0x60000000337c = 0x0;
    *(uint8_t*)0x60000000337b = 0x0;
    *(uint8_t*)0x60000000337a = 0x0;
    *(uint8_t*)0x600000003379 = 0x0;
    *(uint8_t*)0x600000003378 = 0x0;
    *(uint8_t*)0x600000003377 = 0x0;
    *(uint8_t*)0x600000003376 = 0x0;
    *(uint8_t*)0x600000003375 = 0x0;
    *(uint8_t*)0x600000003374 = 0x0;
    *(uint8_t*)0x600000003373 = 0x0;
    *(uint8_t*)0x600000003372 = 0x0;
    *(uint8_t*)0x600000003371 = 0x0;
    *(uint128_t*)0x600000003370 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000338f = 0x0;
    *(uint8_t*)0x60000000338e = 0x0;
    *(uint8_t*)0x60000000338d = 0x0;
    *(uint8_t*)0x60000000338c = 0x0;
    *(uint8_t*)0x60000000338b = 0x0;
    *(uint8_t*)0x60000000338a = 0x0;
    *(uint8_t*)0x600000003389 = 0x0;
    *(uint8_t*)0x600000003388 = 0x0;
    *(uint8_t*)0x600000003387 = 0x0;
    *(uint8_t*)0x600000003386 = 0x0;
    *(uint8_t*)0x600000003385 = 0x0;
    *(uint8_t*)0x600000003384 = 0x0;
    *(uint8_t*)0x600000003383 = 0x0;
    *(uint8_t*)0x600000003382 = 0x0;
    *(uint8_t*)0x600000003381 = 0x0;
    *(uint128_t*)0x600000003380 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000339f = 0x0;
    *(uint8_t*)0x60000000339e = 0x0;
    *(uint8_t*)0x60000000339d = 0x0;
    *(uint8_t*)0x60000000339c = 0x0;
    *(uint8_t*)0x60000000339b = 0x0;
    *(uint8_t*)0x60000000339a = 0x0;
    *(uint8_t*)0x600000003399 = 0x0;
    *(uint8_t*)0x600000003398 = 0x0;
    *(uint8_t*)0x600000003397 = 0x0;
    *(uint8_t*)0x600000003396 = 0x0;
    *(uint8_t*)0x600000003395 = 0x0;
    *(uint8_t*)0x600000003394 = 0x0;
    *(uint8_t*)0x600000003393 = 0x0;
    *(uint8_t*)0x600000003392 = 0x0;
    *(uint8_t*)0x600000003391 = 0x0;
    *(uint128_t*)0x600000003390 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000033af = 0x0;
    *(uint8_t*)0x6000000033ae = 0x0;
    *(uint8_t*)0x6000000033ad = 0x0;
    *(uint8_t*)0x6000000033ac = 0x0;
    *(uint8_t*)0x6000000033ab = 0x0;
    *(uint8_t*)0x6000000033aa = 0x0;
    *(uint8_t*)0x6000000033a9 = 0x0;
    *(uint8_t*)0x6000000033a8 = 0x0;
    *(uint8_t*)0x6000000033a7 = 0x0;
    *(uint8_t*)0x6000000033a6 = 0x0;
    *(uint8_t*)0x6000000033a5 = 0x0;
    *(uint8_t*)0x6000000033a4 = 0x0;
    *(uint8_t*)0x6000000033a3 = 0x0;
    *(uint8_t*)0x6000000033a2 = 0x0;
    *(uint8_t*)0x6000000033a1 = 0x0;
    *(uint128_t*)0x6000000033a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t514;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000033bf = 0x0;
    *(uint8_t*)0x6000000033be = 0x0;
    *(uint8_t*)0x6000000033bd = 0x0;
    *(uint8_t*)0x6000000033bc = 0x0;
    *(uint8_t*)0x6000000033bb = 0x0;
    *(uint8_t*)0x6000000033ba = 0x0;
    *(uint8_t*)0x6000000033b9 = 0x0;
    *(uint8_t*)0x6000000033b8 = 0x0;
    *(uint8_t*)0x6000000033b7 = 0x0;
    *(uint8_t*)0x6000000033b6 = 0x0;
    *(uint8_t*)0x6000000033b5 = 0x0;
    *(uint8_t*)0x6000000033b4 = 0x0;
    *(uint8_t*)0x6000000033b3 = 0x0;
    *(uint8_t*)0x6000000033b2 = 0x0;
    *(uint8_t*)0x6000000033b1 = 0x0;
    *(uint128_t*)0x6000000033b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000033cf = 0x0;
    *(uint8_t*)0x6000000033ce = 0x0;
    *(uint8_t*)0x6000000033cd = 0x0;
    *(uint8_t*)0x6000000033cc = 0x0;
    *(uint8_t*)0x6000000033cb = 0x0;
    *(uint8_t*)0x6000000033ca = 0x0;
    *(uint8_t*)0x6000000033c9 = 0x0;
    *(uint8_t*)0x6000000033c8 = 0x0;
    *(uint8_t*)0x6000000033c7 = 0x0;
    *(uint8_t*)0x6000000033c6 = 0x0;
    *(uint8_t*)0x6000000033c5 = 0x0;
    *(uint8_t*)0x6000000033c4 = 0x0;
    *(uint8_t*)0x6000000033c3 = 0x0;
    *(uint8_t*)0x6000000033c2 = 0x0;
    *(uint8_t*)0x6000000033c1 = 0x0;
    *(uint128_t*)0x6000000033c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000033df = 0x0;
    *(uint8_t*)0x6000000033de = 0x0;
    *(uint8_t*)0x6000000033dd = 0x0;
    *(uint8_t*)0x6000000033dc = 0x0;
    *(uint8_t*)0x6000000033db = 0x0;
    *(uint8_t*)0x6000000033da = 0x0;
    *(uint8_t*)0x6000000033d9 = 0x0;
    *(uint8_t*)0x6000000033d8 = 0x0;
    *(uint8_t*)0x6000000033d7 = 0x0;
    *(uint8_t*)0x6000000033d6 = 0x0;
    *(uint8_t*)0x6000000033d5 = 0x0;
    *(uint8_t*)0x6000000033d4 = 0x0;
    *(uint8_t*)0x6000000033d3 = 0x0;
    *(uint8_t*)0x6000000033d2 = 0x0;
    *(uint8_t*)0x6000000033d1 = 0x0;
    *(uint128_t*)0x6000000033d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000033ef = 0x0;
    *(uint8_t*)0x6000000033ee = 0x0;
    *(uint8_t*)0x6000000033ed = 0x0;
    *(uint8_t*)0x6000000033ec = 0x0;
    *(uint8_t*)0x6000000033eb = 0x0;
    *(uint8_t*)0x6000000033ea = 0x0;
    *(uint8_t*)0x6000000033e9 = 0x0;
    *(uint8_t*)0x6000000033e8 = 0x0;
    *(uint8_t*)0x6000000033e7 = 0x0;
    *(uint8_t*)0x6000000033e6 = 0x0;
    *(uint8_t*)0x6000000033e5 = 0x0;
    *(uint8_t*)0x6000000033e4 = 0x0;
    *(uint8_t*)0x6000000033e3 = 0x0;
    *(uint8_t*)0x6000000033e2 = 0x0;
    *(uint8_t*)0x6000000033e1 = 0x0;
    *(uint128_t*)0x6000000033e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000033ff = 0x0;
    *(uint8_t*)0x6000000033fe = 0x0;
    *(uint8_t*)0x6000000033fd = 0x0;
    *(uint8_t*)0x6000000033fc = 0x0;
    *(uint8_t*)0x6000000033fb = 0x0;
    *(uint8_t*)0x6000000033fa = 0x0;
    *(uint8_t*)0x6000000033f9 = 0x0;
    *(uint8_t*)0x6000000033f8 = 0x0;
    *(uint8_t*)0x6000000033f7 = 0x0;
    *(uint8_t*)0x6000000033f6 = 0x0;
    *(uint8_t*)0x6000000033f5 = 0x0;
    *(uint8_t*)0x6000000033f4 = 0x0;
    *(uint8_t*)0x6000000033f3 = 0x0;
    *(uint8_t*)0x6000000033f2 = 0x0;
    *(uint8_t*)0x6000000033f1 = 0x0;
    *(uint128_t*)0x6000000033f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000340f = 0x0;
    *(uint8_t*)0x60000000340e = 0x0;
    *(uint8_t*)0x60000000340d = 0x0;
    *(uint8_t*)0x60000000340c = 0x0;
    *(uint8_t*)0x60000000340b = 0x0;
    *(uint8_t*)0x60000000340a = 0x0;
    *(uint8_t*)0x600000003409 = 0x0;
    *(uint8_t*)0x600000003408 = 0x0;
    *(uint8_t*)0x600000003407 = 0x0;
    *(uint8_t*)0x600000003406 = 0x0;
    *(uint8_t*)0x600000003405 = 0x0;
    *(uint8_t*)0x600000003404 = 0x0;
    *(uint8_t*)0x600000003403 = 0x0;
    *(uint8_t*)0x600000003402 = 0x0;
    *(uint8_t*)0x600000003401 = 0x0;
    *(uint128_t*)0x600000003400 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000341f = 0x0;
    *(uint8_t*)0x60000000341e = 0x0;
    *(uint8_t*)0x60000000341d = 0x0;
    *(uint8_t*)0x60000000341c = 0x0;
    *(uint8_t*)0x60000000341b = 0x0;
    *(uint8_t*)0x60000000341a = 0x0;
    *(uint8_t*)0x600000003419 = 0x0;
    *(uint8_t*)0x600000003418 = 0x0;
    *(uint8_t*)0x600000003417 = 0x0;
    *(uint8_t*)0x600000003416 = 0x0;
    *(uint8_t*)0x600000003415 = 0x0;
    *(uint8_t*)0x600000003414 = 0x0;
    *(uint8_t*)0x600000003413 = 0x0;
    *(uint8_t*)0x600000003412 = 0x0;
    *(uint8_t*)0x600000003411 = 0x0;
    *(uint128_t*)0x600000003410 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000342f = 0x0;
    *(uint8_t*)0x60000000342e = 0x0;
    *(uint8_t*)0x60000000342d = 0x0;
    *(uint8_t*)0x60000000342c = 0x0;
    *(uint8_t*)0x60000000342b = 0x0;
    *(uint8_t*)0x60000000342a = 0x0;
    *(uint8_t*)0x600000003429 = 0x0;
    *(uint8_t*)0x600000003428 = 0x0;
    *(uint8_t*)0x600000003427 = 0x0;
    *(uint8_t*)0x600000003426 = 0x0;
    *(uint8_t*)0x600000003425 = 0x0;
    *(uint8_t*)0x600000003424 = 0x0;
    *(uint8_t*)0x600000003423 = 0x0;
    *(uint8_t*)0x600000003422 = 0x0;
    *(uint8_t*)0x600000003421 = 0x0;
    *(uint128_t*)0x600000003420 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t517;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000343f = 0x0;
    *(uint8_t*)0x60000000343e = 0x0;
    *(uint8_t*)0x60000000343d = 0x0;
    *(uint8_t*)0x60000000343c = 0x0;
    *(uint8_t*)0x60000000343b = 0x0;
    *(uint8_t*)0x60000000343a = 0x0;
    *(uint8_t*)0x600000003439 = 0x0;
    *(uint8_t*)0x600000003438 = 0x0;
    *(uint8_t*)0x600000003437 = 0x0;
    *(uint8_t*)0x600000003436 = 0x0;
    *(uint8_t*)0x600000003435 = 0x0;
    *(uint8_t*)0x600000003434 = 0x0;
    *(uint8_t*)0x600000003433 = 0x0;
    *(uint8_t*)0x600000003432 = 0x0;
    *(uint8_t*)0x600000003431 = 0x0;
    *(uint128_t*)0x600000003430 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000344f = 0x0;
    *(uint8_t*)0x60000000344e = 0x0;
    *(uint8_t*)0x60000000344d = 0x0;
    *(uint8_t*)0x60000000344c = 0x0;
    *(uint8_t*)0x60000000344b = 0x0;
    *(uint8_t*)0x60000000344a = 0x0;
    *(uint8_t*)0x600000003449 = 0x0;
    *(uint8_t*)0x600000003448 = 0x0;
    *(uint8_t*)0x600000003447 = 0x0;
    *(uint8_t*)0x600000003446 = 0x0;
    *(uint8_t*)0x600000003445 = 0x0;
    *(uint8_t*)0x600000003444 = 0x0;
    *(uint8_t*)0x600000003443 = 0x0;
    *(uint8_t*)0x600000003442 = 0x0;
    *(uint8_t*)0x600000003441 = 0x0;
    *(uint128_t*)0x600000003440 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000345f = 0x0;
    *(uint8_t*)0x60000000345e = 0x0;
    *(uint8_t*)0x60000000345d = 0x0;
    *(uint8_t*)0x60000000345c = 0x0;
    *(uint8_t*)0x60000000345b = 0x0;
    *(uint8_t*)0x60000000345a = 0x0;
    *(uint8_t*)0x600000003459 = 0x0;
    *(uint8_t*)0x600000003458 = 0x0;
    *(uint8_t*)0x600000003457 = 0x0;
    *(uint8_t*)0x600000003456 = 0x0;
    *(uint8_t*)0x600000003455 = 0x0;
    *(uint8_t*)0x600000003454 = 0x0;
    *(uint8_t*)0x600000003453 = 0x0;
    *(uint8_t*)0x600000003452 = 0x0;
    *(uint8_t*)0x600000003451 = 0x0;
    *(uint128_t*)0x600000003450 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000346f = 0x0;
    *(uint8_t*)0x60000000346e = 0x0;
    *(uint8_t*)0x60000000346d = 0x0;
    *(uint8_t*)0x60000000346c = 0x0;
    *(uint8_t*)0x60000000346b = 0x0;
    *(uint8_t*)0x60000000346a = 0x0;
    *(uint8_t*)0x600000003469 = 0x0;
    *(uint8_t*)0x600000003468 = 0x0;
    *(uint8_t*)0x600000003467 = 0x0;
    *(uint8_t*)0x600000003466 = 0x0;
    *(uint8_t*)0x600000003465 = 0x0;
    *(uint8_t*)0x600000003464 = 0x0;
    *(uint8_t*)0x600000003463 = 0x0;
    *(uint8_t*)0x600000003462 = 0x0;
    *(uint8_t*)0x600000003461 = 0x0;
    *(uint128_t*)0x600000003460 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000347f = 0x0;
    *(uint8_t*)0x60000000347e = 0x0;
    *(uint8_t*)0x60000000347d = 0x0;
    *(uint8_t*)0x60000000347c = 0x0;
    *(uint8_t*)0x60000000347b = 0x0;
    *(uint8_t*)0x60000000347a = 0x0;
    *(uint8_t*)0x600000003479 = 0x0;
    *(uint8_t*)0x600000003478 = 0x0;
    *(uint8_t*)0x600000003477 = 0x0;
    *(uint8_t*)0x600000003476 = 0x0;
    *(uint8_t*)0x600000003475 = 0x0;
    *(uint8_t*)0x600000003474 = 0x0;
    *(uint8_t*)0x600000003473 = 0x0;
    *(uint8_t*)0x600000003472 = 0x0;
    *(uint8_t*)0x600000003471 = 0x0;
    *(uint128_t*)0x600000003470 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000348f = 0x0;
    *(uint8_t*)0x60000000348e = 0x0;
    *(uint8_t*)0x60000000348d = 0x0;
    *(uint8_t*)0x60000000348c = 0x0;
    *(uint8_t*)0x60000000348b = 0x0;
    *(uint8_t*)0x60000000348a = 0x0;
    *(uint8_t*)0x600000003489 = 0x0;
    *(uint8_t*)0x600000003488 = 0x0;
    *(uint8_t*)0x600000003487 = 0x0;
    *(uint8_t*)0x600000003486 = 0x0;
    *(uint8_t*)0x600000003485 = 0x0;
    *(uint8_t*)0x600000003484 = 0x0;
    *(uint8_t*)0x600000003483 = 0x0;
    *(uint8_t*)0x600000003482 = 0x0;
    *(uint8_t*)0x600000003481 = 0x0;
    *(uint128_t*)0x600000003480 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000349f = 0x0;
    *(uint8_t*)0x60000000349e = 0x0;
    *(uint8_t*)0x60000000349d = 0x0;
    *(uint8_t*)0x60000000349c = 0x0;
    *(uint8_t*)0x60000000349b = 0x0;
    *(uint8_t*)0x60000000349a = 0x0;
    *(uint8_t*)0x600000003499 = 0x0;
    *(uint8_t*)0x600000003498 = 0x0;
    *(uint8_t*)0x600000003497 = 0x0;
    *(uint8_t*)0x600000003496 = 0x0;
    *(uint8_t*)0x600000003495 = 0x0;
    *(uint8_t*)0x600000003494 = 0x0;
    *(uint8_t*)0x600000003493 = 0x0;
    *(uint8_t*)0x600000003492 = 0x0;
    *(uint8_t*)0x600000003491 = 0x0;
    *(uint128_t*)0x600000003490 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000034af = 0x0;
    *(uint8_t*)0x6000000034ae = 0x0;
    *(uint8_t*)0x6000000034ad = 0x0;
    *(uint8_t*)0x6000000034ac = 0x0;
    *(uint8_t*)0x6000000034ab = 0x0;
    *(uint8_t*)0x6000000034aa = 0x0;
    *(uint8_t*)0x6000000034a9 = 0x0;
    *(uint8_t*)0x6000000034a8 = 0x0;
    *(uint8_t*)0x6000000034a7 = 0x0;
    *(uint8_t*)0x6000000034a6 = 0x0;
    *(uint8_t*)0x6000000034a5 = 0x0;
    *(uint8_t*)0x6000000034a4 = 0x0;
    *(uint8_t*)0x6000000034a3 = 0x0;
    *(uint8_t*)0x6000000034a2 = 0x0;
    *(uint8_t*)0x6000000034a1 = 0x0;
    *(uint128_t*)0x6000000034a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t520;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000034bf = 0x0;
    *(uint8_t*)0x6000000034be = 0x0;
    *(uint8_t*)0x6000000034bd = 0x0;
    *(uint8_t*)0x6000000034bc = 0x0;
    *(uint8_t*)0x6000000034bb = 0x0;
    *(uint8_t*)0x6000000034ba = 0x0;
    *(uint8_t*)0x6000000034b9 = 0x0;
    *(uint8_t*)0x6000000034b8 = 0x0;
    *(uint8_t*)0x6000000034b7 = 0x0;
    *(uint8_t*)0x6000000034b6 = 0x0;
    *(uint8_t*)0x6000000034b5 = 0x0;
    *(uint8_t*)0x6000000034b4 = 0x0;
    *(uint8_t*)0x6000000034b3 = 0x0;
    *(uint8_t*)0x6000000034b2 = 0x0;
    *(uint8_t*)0x6000000034b1 = 0x0;
    *(uint128_t*)0x6000000034b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000034cf = 0x0;
    *(uint8_t*)0x6000000034ce = 0x0;
    *(uint8_t*)0x6000000034cd = 0x0;
    *(uint8_t*)0x6000000034cc = 0x0;
    *(uint8_t*)0x6000000034cb = 0x0;
    *(uint8_t*)0x6000000034ca = 0x0;
    *(uint8_t*)0x6000000034c9 = 0x0;
    *(uint8_t*)0x6000000034c8 = 0x0;
    *(uint8_t*)0x6000000034c7 = 0x0;
    *(uint8_t*)0x6000000034c6 = 0x0;
    *(uint8_t*)0x6000000034c5 = 0x0;
    *(uint8_t*)0x6000000034c4 = 0x0;
    *(uint8_t*)0x6000000034c3 = 0x0;
    *(uint8_t*)0x6000000034c2 = 0x0;
    *(uint8_t*)0x6000000034c1 = 0x0;
    *(uint128_t*)0x6000000034c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000034df = 0x0;
    *(uint8_t*)0x6000000034de = 0x0;
    *(uint8_t*)0x6000000034dd = 0x0;
    *(uint8_t*)0x6000000034dc = 0x0;
    *(uint8_t*)0x6000000034db = 0x0;
    *(uint8_t*)0x6000000034da = 0x0;
    *(uint8_t*)0x6000000034d9 = 0x0;
    *(uint8_t*)0x6000000034d8 = 0x0;
    *(uint8_t*)0x6000000034d7 = 0x0;
    *(uint8_t*)0x6000000034d6 = 0x0;
    *(uint8_t*)0x6000000034d5 = 0x0;
    *(uint8_t*)0x6000000034d4 = 0x0;
    *(uint8_t*)0x6000000034d3 = 0x0;
    *(uint8_t*)0x6000000034d2 = 0x0;
    *(uint8_t*)0x6000000034d1 = 0x0;
    *(uint128_t*)0x6000000034d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000034ef = 0x0;
    *(uint8_t*)0x6000000034ee = 0x0;
    *(uint8_t*)0x6000000034ed = 0x0;
    *(uint8_t*)0x6000000034ec = 0x0;
    *(uint8_t*)0x6000000034eb = 0x0;
    *(uint8_t*)0x6000000034ea = 0x0;
    *(uint8_t*)0x6000000034e9 = 0x0;
    *(uint8_t*)0x6000000034e8 = 0x0;
    *(uint8_t*)0x6000000034e7 = 0x0;
    *(uint8_t*)0x6000000034e6 = 0x0;
    *(uint8_t*)0x6000000034e5 = 0x0;
    *(uint8_t*)0x6000000034e4 = 0x0;
    *(uint8_t*)0x6000000034e3 = 0x0;
    *(uint8_t*)0x6000000034e2 = 0x0;
    *(uint8_t*)0x6000000034e1 = 0x0;
    *(uint128_t*)0x6000000034e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000034ff = 0x0;
    *(uint8_t*)0x6000000034fe = 0x0;
    *(uint8_t*)0x6000000034fd = 0x0;
    *(uint8_t*)0x6000000034fc = 0x0;
    *(uint8_t*)0x6000000034fb = 0x0;
    *(uint8_t*)0x6000000034fa = 0x0;
    *(uint8_t*)0x6000000034f9 = 0x0;
    *(uint8_t*)0x6000000034f8 = 0x0;
    *(uint8_t*)0x6000000034f7 = 0x0;
    *(uint8_t*)0x6000000034f6 = 0x0;
    *(uint8_t*)0x6000000034f5 = 0x0;
    *(uint8_t*)0x6000000034f4 = 0x0;
    *(uint8_t*)0x6000000034f3 = 0x0;
    *(uint8_t*)0x6000000034f2 = 0x0;
    *(uint8_t*)0x6000000034f1 = 0x0;
    *(uint128_t*)0x6000000034f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000350f = 0x0;
    *(uint8_t*)0x60000000350e = 0x0;
    *(uint8_t*)0x60000000350d = 0x0;
    *(uint8_t*)0x60000000350c = 0x0;
    *(uint8_t*)0x60000000350b = 0x0;
    *(uint8_t*)0x60000000350a = 0x0;
    *(uint8_t*)0x600000003509 = 0x0;
    *(uint8_t*)0x600000003508 = 0x0;
    *(uint8_t*)0x600000003507 = 0x0;
    *(uint8_t*)0x600000003506 = 0x0;
    *(uint8_t*)0x600000003505 = 0x0;
    *(uint8_t*)0x600000003504 = 0x0;
    *(uint8_t*)0x600000003503 = 0x0;
    *(uint8_t*)0x600000003502 = 0x0;
    *(uint8_t*)0x600000003501 = 0x0;
    *(uint128_t*)0x600000003500 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000351f = 0x0;
    *(uint8_t*)0x60000000351e = 0x0;
    *(uint8_t*)0x60000000351d = 0x0;
    *(uint8_t*)0x60000000351c = 0x0;
    *(uint8_t*)0x60000000351b = 0x0;
    *(uint8_t*)0x60000000351a = 0x0;
    *(uint8_t*)0x600000003519 = 0x0;
    *(uint8_t*)0x600000003518 = 0x0;
    *(uint8_t*)0x600000003517 = 0x0;
    *(uint8_t*)0x600000003516 = 0x0;
    *(uint8_t*)0x600000003515 = 0x0;
    *(uint8_t*)0x600000003514 = 0x0;
    *(uint8_t*)0x600000003513 = 0x0;
    *(uint8_t*)0x600000003512 = 0x0;
    *(uint8_t*)0x600000003511 = 0x0;
    *(uint128_t*)0x600000003510 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000352f = 0x0;
    *(uint8_t*)0x60000000352e = 0x0;
    *(uint8_t*)0x60000000352d = 0x0;
    *(uint8_t*)0x60000000352c = 0x0;
    *(uint8_t*)0x60000000352b = 0x0;
    *(uint8_t*)0x60000000352a = 0x0;
    *(uint8_t*)0x600000003529 = 0x0;
    *(uint8_t*)0x600000003528 = 0x0;
    *(uint8_t*)0x600000003527 = 0x0;
    *(uint8_t*)0x600000003526 = 0x0;
    *(uint8_t*)0x600000003525 = 0x0;
    *(uint8_t*)0x600000003524 = 0x0;
    *(uint8_t*)0x600000003523 = 0x0;
    *(uint8_t*)0x600000003522 = 0x0;
    *(uint8_t*)0x600000003521 = 0x0;
    *(uint128_t*)0x600000003520 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t523;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000353f = 0x0;
    *(uint8_t*)0x60000000353e = 0x0;
    *(uint8_t*)0x60000000353d = 0x0;
    *(uint8_t*)0x60000000353c = 0x0;
    *(uint8_t*)0x60000000353b = 0x0;
    *(uint8_t*)0x60000000353a = 0x0;
    *(uint8_t*)0x600000003539 = 0x0;
    *(uint8_t*)0x600000003538 = 0x0;
    *(uint8_t*)0x600000003537 = 0x0;
    *(uint8_t*)0x600000003536 = 0x0;
    *(uint8_t*)0x600000003535 = 0x0;
    *(uint8_t*)0x600000003534 = 0x0;
    *(uint8_t*)0x600000003533 = 0x0;
    *(uint8_t*)0x600000003532 = 0x0;
    *(uint8_t*)0x600000003531 = 0x0;
    *(uint128_t*)0x600000003530 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000354f = 0x0;
    *(uint8_t*)0x60000000354e = 0x0;
    *(uint8_t*)0x60000000354d = 0x0;
    *(uint8_t*)0x60000000354c = 0x0;
    *(uint8_t*)0x60000000354b = 0x0;
    *(uint8_t*)0x60000000354a = 0x0;
    *(uint8_t*)0x600000003549 = 0x0;
    *(uint8_t*)0x600000003548 = 0x0;
    *(uint8_t*)0x600000003547 = 0x0;
    *(uint8_t*)0x600000003546 = 0x0;
    *(uint8_t*)0x600000003545 = 0x0;
    *(uint8_t*)0x600000003544 = 0x0;
    *(uint8_t*)0x600000003543 = 0x0;
    *(uint8_t*)0x600000003542 = 0x0;
    *(uint8_t*)0x600000003541 = 0x0;
    *(uint128_t*)0x600000003540 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000355f = 0x0;
    *(uint8_t*)0x60000000355e = 0x0;
    *(uint8_t*)0x60000000355d = 0x0;
    *(uint8_t*)0x60000000355c = 0x0;
    *(uint8_t*)0x60000000355b = 0x0;
    *(uint8_t*)0x60000000355a = 0x0;
    *(uint8_t*)0x600000003559 = 0x0;
    *(uint8_t*)0x600000003558 = 0x0;
    *(uint8_t*)0x600000003557 = 0x0;
    *(uint8_t*)0x600000003556 = 0x0;
    *(uint8_t*)0x600000003555 = 0x0;
    *(uint8_t*)0x600000003554 = 0x0;
    *(uint8_t*)0x600000003553 = 0x0;
    *(uint8_t*)0x600000003552 = 0x0;
    *(uint8_t*)0x600000003551 = 0x0;
    *(uint128_t*)0x600000003550 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000356f = 0x0;
    *(uint8_t*)0x60000000356e = 0x0;
    *(uint8_t*)0x60000000356d = 0x0;
    *(uint8_t*)0x60000000356c = 0x0;
    *(uint8_t*)0x60000000356b = 0x0;
    *(uint8_t*)0x60000000356a = 0x0;
    *(uint8_t*)0x600000003569 = 0x0;
    *(uint8_t*)0x600000003568 = 0x0;
    *(uint8_t*)0x600000003567 = 0x0;
    *(uint8_t*)0x600000003566 = 0x0;
    *(uint8_t*)0x600000003565 = 0x0;
    *(uint8_t*)0x600000003564 = 0x0;
    *(uint8_t*)0x600000003563 = 0x0;
    *(uint8_t*)0x600000003562 = 0x0;
    *(uint8_t*)0x600000003561 = 0x0;
    *(uint128_t*)0x600000003560 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000357f = 0x0;
    *(uint8_t*)0x60000000357e = 0x0;
    *(uint8_t*)0x60000000357d = 0x0;
    *(uint8_t*)0x60000000357c = 0x0;
    *(uint8_t*)0x60000000357b = 0x0;
    *(uint8_t*)0x60000000357a = 0x0;
    *(uint8_t*)0x600000003579 = 0x0;
    *(uint8_t*)0x600000003578 = 0x0;
    *(uint8_t*)0x600000003577 = 0x0;
    *(uint8_t*)0x600000003576 = 0x0;
    *(uint8_t*)0x600000003575 = 0x0;
    *(uint8_t*)0x600000003574 = 0x0;
    *(uint8_t*)0x600000003573 = 0x0;
    *(uint8_t*)0x600000003572 = 0x0;
    *(uint8_t*)0x600000003571 = 0x0;
    *(uint128_t*)0x600000003570 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000358f = 0x0;
    *(uint8_t*)0x60000000358e = 0x0;
    *(uint8_t*)0x60000000358d = 0x0;
    *(uint8_t*)0x60000000358c = 0x0;
    *(uint8_t*)0x60000000358b = 0x0;
    *(uint8_t*)0x60000000358a = 0x0;
    *(uint8_t*)0x600000003589 = 0x0;
    *(uint8_t*)0x600000003588 = 0x0;
    *(uint8_t*)0x600000003587 = 0x0;
    *(uint8_t*)0x600000003586 = 0x0;
    *(uint8_t*)0x600000003585 = 0x0;
    *(uint8_t*)0x600000003584 = 0x0;
    *(uint8_t*)0x600000003583 = 0x0;
    *(uint8_t*)0x600000003582 = 0x0;
    *(uint8_t*)0x600000003581 = 0x0;
    *(uint128_t*)0x600000003580 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000359f = 0x0;
    *(uint8_t*)0x60000000359e = 0x0;
    *(uint8_t*)0x60000000359d = 0x0;
    *(uint8_t*)0x60000000359c = 0x0;
    *(uint8_t*)0x60000000359b = 0x0;
    *(uint8_t*)0x60000000359a = 0x0;
    *(uint8_t*)0x600000003599 = 0x0;
    *(uint8_t*)0x600000003598 = 0x0;
    *(uint8_t*)0x600000003597 = 0x0;
    *(uint8_t*)0x600000003596 = 0x0;
    *(uint8_t*)0x600000003595 = 0x0;
    *(uint8_t*)0x600000003594 = 0x0;
    *(uint8_t*)0x600000003593 = 0x0;
    *(uint8_t*)0x600000003592 = 0x0;
    *(uint8_t*)0x600000003591 = 0x0;
    *(uint128_t*)0x600000003590 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000035af = 0x0;
    *(uint8_t*)0x6000000035ae = 0x0;
    *(uint8_t*)0x6000000035ad = 0x0;
    *(uint8_t*)0x6000000035ac = 0x0;
    *(uint8_t*)0x6000000035ab = 0x0;
    *(uint8_t*)0x6000000035aa = 0x0;
    *(uint8_t*)0x6000000035a9 = 0x0;
    *(uint8_t*)0x6000000035a8 = 0x0;
    *(uint8_t*)0x6000000035a7 = 0x0;
    *(uint8_t*)0x6000000035a6 = 0x0;
    *(uint8_t*)0x6000000035a5 = 0x0;
    *(uint8_t*)0x6000000035a4 = 0x0;
    *(uint8_t*)0x6000000035a3 = 0x0;
    *(uint8_t*)0x6000000035a2 = 0x0;
    *(uint8_t*)0x6000000035a1 = 0x0;
    *(uint128_t*)0x6000000035a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t526;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000035bf = 0x0;
    *(uint8_t*)0x6000000035be = 0x0;
    *(uint8_t*)0x6000000035bd = 0x0;
    *(uint8_t*)0x6000000035bc = 0x0;
    *(uint8_t*)0x6000000035bb = 0x0;
    *(uint8_t*)0x6000000035ba = 0x0;
    *(uint8_t*)0x6000000035b9 = 0x0;
    *(uint8_t*)0x6000000035b8 = 0x0;
    *(uint8_t*)0x6000000035b7 = 0x0;
    *(uint8_t*)0x6000000035b6 = 0x0;
    *(uint8_t*)0x6000000035b5 = 0x0;
    *(uint8_t*)0x6000000035b4 = 0x0;
    *(uint8_t*)0x6000000035b3 = 0x0;
    *(uint8_t*)0x6000000035b2 = 0x0;
    *(uint8_t*)0x6000000035b1 = 0x0;
    *(uint128_t*)0x6000000035b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000035cf = 0x0;
    *(uint8_t*)0x6000000035ce = 0x0;
    *(uint8_t*)0x6000000035cd = 0x0;
    *(uint8_t*)0x6000000035cc = 0x0;
    *(uint8_t*)0x6000000035cb = 0x0;
    *(uint8_t*)0x6000000035ca = 0x0;
    *(uint8_t*)0x6000000035c9 = 0x0;
    *(uint8_t*)0x6000000035c8 = 0x0;
    *(uint8_t*)0x6000000035c7 = 0x0;
    *(uint8_t*)0x6000000035c6 = 0x0;
    *(uint8_t*)0x6000000035c5 = 0x0;
    *(uint8_t*)0x6000000035c4 = 0x0;
    *(uint8_t*)0x6000000035c3 = 0x0;
    *(uint8_t*)0x6000000035c2 = 0x0;
    *(uint8_t*)0x6000000035c1 = 0x0;
    *(uint128_t*)0x6000000035c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000035df = 0x0;
    *(uint8_t*)0x6000000035de = 0x0;
    *(uint8_t*)0x6000000035dd = 0x0;
    *(uint8_t*)0x6000000035dc = 0x0;
    *(uint8_t*)0x6000000035db = 0x0;
    *(uint8_t*)0x6000000035da = 0x0;
    *(uint8_t*)0x6000000035d9 = 0x0;
    *(uint8_t*)0x6000000035d8 = 0x0;
    *(uint8_t*)0x6000000035d7 = 0x0;
    *(uint8_t*)0x6000000035d6 = 0x0;
    *(uint8_t*)0x6000000035d5 = 0x0;
    *(uint8_t*)0x6000000035d4 = 0x0;
    *(uint8_t*)0x6000000035d3 = 0x0;
    *(uint8_t*)0x6000000035d2 = 0x0;
    *(uint8_t*)0x6000000035d1 = 0x0;
    *(uint128_t*)0x6000000035d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000035ef = 0x0;
    *(uint8_t*)0x6000000035ee = 0x0;
    *(uint8_t*)0x6000000035ed = 0x0;
    *(uint8_t*)0x6000000035ec = 0x0;
    *(uint8_t*)0x6000000035eb = 0x0;
    *(uint8_t*)0x6000000035ea = 0x0;
    *(uint8_t*)0x6000000035e9 = 0x0;
    *(uint8_t*)0x6000000035e8 = 0x0;
    *(uint8_t*)0x6000000035e7 = 0x0;
    *(uint8_t*)0x6000000035e6 = 0x0;
    *(uint8_t*)0x6000000035e5 = 0x0;
    *(uint8_t*)0x6000000035e4 = 0x0;
    *(uint8_t*)0x6000000035e3 = 0x0;
    *(uint8_t*)0x6000000035e2 = 0x0;
    *(uint8_t*)0x6000000035e1 = 0x0;
    *(uint128_t*)0x6000000035e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000035ff = 0x0;
    *(uint8_t*)0x6000000035fe = 0x0;
    *(uint8_t*)0x6000000035fd = 0x0;
    *(uint8_t*)0x6000000035fc = 0x0;
    *(uint8_t*)0x6000000035fb = 0x0;
    *(uint8_t*)0x6000000035fa = 0x0;
    *(uint8_t*)0x6000000035f9 = 0x0;
    *(uint8_t*)0x6000000035f8 = 0x0;
    *(uint8_t*)0x6000000035f7 = 0x0;
    *(uint8_t*)0x6000000035f6 = 0x0;
    *(uint8_t*)0x6000000035f5 = 0x0;
    *(uint8_t*)0x6000000035f4 = 0x0;
    *(uint8_t*)0x6000000035f3 = 0x0;
    *(uint8_t*)0x6000000035f2 = 0x0;
    *(uint8_t*)0x6000000035f1 = 0x0;
    *(uint128_t*)0x6000000035f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000360f = 0x0;
    *(uint8_t*)0x60000000360e = 0x0;
    *(uint8_t*)0x60000000360d = 0x0;
    *(uint8_t*)0x60000000360c = 0x0;
    *(uint8_t*)0x60000000360b = 0x0;
    *(uint8_t*)0x60000000360a = 0x0;
    *(uint8_t*)0x600000003609 = 0x0;
    *(uint8_t*)0x600000003608 = 0x0;
    *(uint8_t*)0x600000003607 = 0x0;
    *(uint8_t*)0x600000003606 = 0x0;
    *(uint8_t*)0x600000003605 = 0x0;
    *(uint8_t*)0x600000003604 = 0x0;
    *(uint8_t*)0x600000003603 = 0x0;
    *(uint8_t*)0x600000003602 = 0x0;
    *(uint8_t*)0x600000003601 = 0x0;
    *(uint128_t*)0x600000003600 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000361f = 0x0;
    *(uint8_t*)0x60000000361e = 0x0;
    *(uint8_t*)0x60000000361d = 0x0;
    *(uint8_t*)0x60000000361c = 0x0;
    *(uint8_t*)0x60000000361b = 0x0;
    *(uint8_t*)0x60000000361a = 0x0;
    *(uint8_t*)0x600000003619 = 0x0;
    *(uint8_t*)0x600000003618 = 0x0;
    *(uint8_t*)0x600000003617 = 0x0;
    *(uint8_t*)0x600000003616 = 0x0;
    *(uint8_t*)0x600000003615 = 0x0;
    *(uint8_t*)0x600000003614 = 0x0;
    *(uint8_t*)0x600000003613 = 0x0;
    *(uint8_t*)0x600000003612 = 0x0;
    *(uint8_t*)0x600000003611 = 0x0;
    *(uint128_t*)0x600000003610 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000362f = 0x0;
    *(uint8_t*)0x60000000362e = 0x0;
    *(uint8_t*)0x60000000362d = 0x0;
    *(uint8_t*)0x60000000362c = 0x0;
    *(uint8_t*)0x60000000362b = 0x0;
    *(uint8_t*)0x60000000362a = 0x0;
    *(uint8_t*)0x600000003629 = 0x0;
    *(uint8_t*)0x600000003628 = 0x0;
    *(uint8_t*)0x600000003627 = 0x0;
    *(uint8_t*)0x600000003626 = 0x0;
    *(uint8_t*)0x600000003625 = 0x0;
    *(uint8_t*)0x600000003624 = 0x0;
    *(uint8_t*)0x600000003623 = 0x0;
    *(uint8_t*)0x600000003622 = 0x0;
    *(uint8_t*)0x600000003621 = 0x0;
    *(uint128_t*)0x600000003620 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t529;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000363f = 0x0;
    *(uint8_t*)0x60000000363e = 0x0;
    *(uint8_t*)0x60000000363d = 0x0;
    *(uint8_t*)0x60000000363c = 0x0;
    *(uint8_t*)0x60000000363b = 0x0;
    *(uint8_t*)0x60000000363a = 0x0;
    *(uint8_t*)0x600000003639 = 0x0;
    *(uint8_t*)0x600000003638 = 0x0;
    *(uint8_t*)0x600000003637 = 0x0;
    *(uint8_t*)0x600000003636 = 0x0;
    *(uint8_t*)0x600000003635 = 0x0;
    *(uint8_t*)0x600000003634 = 0x0;
    *(uint8_t*)0x600000003633 = 0x0;
    *(uint8_t*)0x600000003632 = 0x0;
    *(uint8_t*)0x600000003631 = 0x0;
    *(uint128_t*)0x600000003630 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000364f = 0x0;
    *(uint8_t*)0x60000000364e = 0x0;
    *(uint8_t*)0x60000000364d = 0x0;
    *(uint8_t*)0x60000000364c = 0x0;
    *(uint8_t*)0x60000000364b = 0x0;
    *(uint8_t*)0x60000000364a = 0x0;
    *(uint8_t*)0x600000003649 = 0x0;
    *(uint8_t*)0x600000003648 = 0x0;
    *(uint8_t*)0x600000003647 = 0x0;
    *(uint8_t*)0x600000003646 = 0x0;
    *(uint8_t*)0x600000003645 = 0x0;
    *(uint8_t*)0x600000003644 = 0x0;
    *(uint8_t*)0x600000003643 = 0x0;
    *(uint8_t*)0x600000003642 = 0x0;
    *(uint8_t*)0x600000003641 = 0x0;
    *(uint128_t*)0x600000003640 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000365f = 0x0;
    *(uint8_t*)0x60000000365e = 0x0;
    *(uint8_t*)0x60000000365d = 0x0;
    *(uint8_t*)0x60000000365c = 0x0;
    *(uint8_t*)0x60000000365b = 0x0;
    *(uint8_t*)0x60000000365a = 0x0;
    *(uint8_t*)0x600000003659 = 0x0;
    *(uint8_t*)0x600000003658 = 0x0;
    *(uint8_t*)0x600000003657 = 0x0;
    *(uint8_t*)0x600000003656 = 0x0;
    *(uint8_t*)0x600000003655 = 0x0;
    *(uint8_t*)0x600000003654 = 0x0;
    *(uint8_t*)0x600000003653 = 0x0;
    *(uint8_t*)0x600000003652 = 0x0;
    *(uint8_t*)0x600000003651 = 0x0;
    *(uint128_t*)0x600000003650 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000366f = 0x0;
    *(uint8_t*)0x60000000366e = 0x0;
    *(uint8_t*)0x60000000366d = 0x0;
    *(uint8_t*)0x60000000366c = 0x0;
    *(uint8_t*)0x60000000366b = 0x0;
    *(uint8_t*)0x60000000366a = 0x0;
    *(uint8_t*)0x600000003669 = 0x0;
    *(uint8_t*)0x600000003668 = 0x0;
    *(uint8_t*)0x600000003667 = 0x0;
    *(uint8_t*)0x600000003666 = 0x0;
    *(uint8_t*)0x600000003665 = 0x0;
    *(uint8_t*)0x600000003664 = 0x0;
    *(uint8_t*)0x600000003663 = 0x0;
    *(uint8_t*)0x600000003662 = 0x0;
    *(uint8_t*)0x600000003661 = 0x0;
    *(uint128_t*)0x600000003660 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000367f = 0x0;
    *(uint8_t*)0x60000000367e = 0x0;
    *(uint8_t*)0x60000000367d = 0x0;
    *(uint8_t*)0x60000000367c = 0x0;
    *(uint8_t*)0x60000000367b = 0x0;
    *(uint8_t*)0x60000000367a = 0x0;
    *(uint8_t*)0x600000003679 = 0x0;
    *(uint8_t*)0x600000003678 = 0x0;
    *(uint8_t*)0x600000003677 = 0x0;
    *(uint8_t*)0x600000003676 = 0x0;
    *(uint8_t*)0x600000003675 = 0x0;
    *(uint8_t*)0x600000003674 = 0x0;
    *(uint8_t*)0x600000003673 = 0x0;
    *(uint8_t*)0x600000003672 = 0x0;
    *(uint8_t*)0x600000003671 = 0x0;
    *(uint128_t*)0x600000003670 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000368f = 0x0;
    *(uint8_t*)0x60000000368e = 0x0;
    *(uint8_t*)0x60000000368d = 0x0;
    *(uint8_t*)0x60000000368c = 0x0;
    *(uint8_t*)0x60000000368b = 0x0;
    *(uint8_t*)0x60000000368a = 0x0;
    *(uint8_t*)0x600000003689 = 0x0;
    *(uint8_t*)0x600000003688 = 0x0;
    *(uint8_t*)0x600000003687 = 0x0;
    *(uint8_t*)0x600000003686 = 0x0;
    *(uint8_t*)0x600000003685 = 0x0;
    *(uint8_t*)0x600000003684 = 0x0;
    *(uint8_t*)0x600000003683 = 0x0;
    *(uint8_t*)0x600000003682 = 0x0;
    *(uint8_t*)0x600000003681 = 0x0;
    *(uint128_t*)0x600000003680 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000369f = 0x0;
    *(uint8_t*)0x60000000369e = 0x0;
    *(uint8_t*)0x60000000369d = 0x0;
    *(uint8_t*)0x60000000369c = 0x0;
    *(uint8_t*)0x60000000369b = 0x0;
    *(uint8_t*)0x60000000369a = 0x0;
    *(uint8_t*)0x600000003699 = 0x0;
    *(uint8_t*)0x600000003698 = 0x0;
    *(uint8_t*)0x600000003697 = 0x0;
    *(uint8_t*)0x600000003696 = 0x0;
    *(uint8_t*)0x600000003695 = 0x0;
    *(uint8_t*)0x600000003694 = 0x0;
    *(uint8_t*)0x600000003693 = 0x0;
    *(uint8_t*)0x600000003692 = 0x0;
    *(uint8_t*)0x600000003691 = 0x0;
    *(uint128_t*)0x600000003690 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000036af = 0x0;
    *(uint8_t*)0x6000000036ae = 0x0;
    *(uint8_t*)0x6000000036ad = 0x0;
    *(uint8_t*)0x6000000036ac = 0x0;
    *(uint8_t*)0x6000000036ab = 0x0;
    *(uint8_t*)0x6000000036aa = 0x0;
    *(uint8_t*)0x6000000036a9 = 0x0;
    *(uint8_t*)0x6000000036a8 = 0x0;
    *(uint8_t*)0x6000000036a7 = 0x0;
    *(uint8_t*)0x6000000036a6 = 0x0;
    *(uint8_t*)0x6000000036a5 = 0x0;
    *(uint8_t*)0x6000000036a4 = 0x0;
    *(uint8_t*)0x6000000036a3 = 0x0;
    *(uint8_t*)0x6000000036a2 = 0x0;
    *(uint8_t*)0x6000000036a1 = 0x0;
    *(uint128_t*)0x6000000036a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t532;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000036bf = 0x0;
    *(uint8_t*)0x6000000036be = 0x0;
    *(uint8_t*)0x6000000036bd = 0x0;
    *(uint8_t*)0x6000000036bc = 0x0;
    *(uint8_t*)0x6000000036bb = 0x0;
    *(uint8_t*)0x6000000036ba = 0x0;
    *(uint8_t*)0x6000000036b9 = 0x0;
    *(uint8_t*)0x6000000036b8 = 0x0;
    *(uint8_t*)0x6000000036b7 = 0x0;
    *(uint8_t*)0x6000000036b6 = 0x0;
    *(uint8_t*)0x6000000036b5 = 0x0;
    *(uint8_t*)0x6000000036b4 = 0x0;
    *(uint8_t*)0x6000000036b3 = 0x0;
    *(uint8_t*)0x6000000036b2 = 0x0;
    *(uint8_t*)0x6000000036b1 = 0x0;
    *(uint128_t*)0x6000000036b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000036cf = 0x0;
    *(uint8_t*)0x6000000036ce = 0x0;
    *(uint8_t*)0x6000000036cd = 0x0;
    *(uint8_t*)0x6000000036cc = 0x0;
    *(uint8_t*)0x6000000036cb = 0x0;
    *(uint8_t*)0x6000000036ca = 0x0;
    *(uint8_t*)0x6000000036c9 = 0x0;
    *(uint8_t*)0x6000000036c8 = 0x0;
    *(uint8_t*)0x6000000036c7 = 0x0;
    *(uint8_t*)0x6000000036c6 = 0x0;
    *(uint8_t*)0x6000000036c5 = 0x0;
    *(uint8_t*)0x6000000036c4 = 0x0;
    *(uint8_t*)0x6000000036c3 = 0x0;
    *(uint8_t*)0x6000000036c2 = 0x0;
    *(uint8_t*)0x6000000036c1 = 0x0;
    *(uint128_t*)0x6000000036c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000036df = 0x0;
    *(uint8_t*)0x6000000036de = 0x0;
    *(uint8_t*)0x6000000036dd = 0x0;
    *(uint8_t*)0x6000000036dc = 0x0;
    *(uint8_t*)0x6000000036db = 0x0;
    *(uint8_t*)0x6000000036da = 0x0;
    *(uint8_t*)0x6000000036d9 = 0x0;
    *(uint8_t*)0x6000000036d8 = 0x0;
    *(uint8_t*)0x6000000036d7 = 0x0;
    *(uint8_t*)0x6000000036d6 = 0x0;
    *(uint8_t*)0x6000000036d5 = 0x0;
    *(uint8_t*)0x6000000036d4 = 0x0;
    *(uint8_t*)0x6000000036d3 = 0x0;
    *(uint8_t*)0x6000000036d2 = 0x0;
    *(uint8_t*)0x6000000036d1 = 0x0;
    *(uint128_t*)0x6000000036d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000036ef = 0x0;
    *(uint8_t*)0x6000000036ee = 0x0;
    *(uint8_t*)0x6000000036ed = 0x0;
    *(uint8_t*)0x6000000036ec = 0x0;
    *(uint8_t*)0x6000000036eb = 0x0;
    *(uint8_t*)0x6000000036ea = 0x0;
    *(uint8_t*)0x6000000036e9 = 0x0;
    *(uint8_t*)0x6000000036e8 = 0x0;
    *(uint8_t*)0x6000000036e7 = 0x0;
    *(uint8_t*)0x6000000036e6 = 0x0;
    *(uint8_t*)0x6000000036e5 = 0x0;
    *(uint8_t*)0x6000000036e4 = 0x0;
    *(uint8_t*)0x6000000036e3 = 0x0;
    *(uint8_t*)0x6000000036e2 = 0x0;
    *(uint8_t*)0x6000000036e1 = 0x0;
    *(uint128_t*)0x6000000036e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000036ff = 0x0;
    *(uint8_t*)0x6000000036fe = 0x0;
    *(uint8_t*)0x6000000036fd = 0x0;
    *(uint8_t*)0x6000000036fc = 0x0;
    *(uint8_t*)0x6000000036fb = 0x0;
    *(uint8_t*)0x6000000036fa = 0x0;
    *(uint8_t*)0x6000000036f9 = 0x0;
    *(uint8_t*)0x6000000036f8 = 0x0;
    *(uint8_t*)0x6000000036f7 = 0x0;
    *(uint8_t*)0x6000000036f6 = 0x0;
    *(uint8_t*)0x6000000036f5 = 0x0;
    *(uint8_t*)0x6000000036f4 = 0x0;
    *(uint8_t*)0x6000000036f3 = 0x0;
    *(uint8_t*)0x6000000036f2 = 0x0;
    *(uint8_t*)0x6000000036f1 = 0x0;
    *(uint128_t*)0x6000000036f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000370f = 0x0;
    *(uint8_t*)0x60000000370e = 0x0;
    *(uint8_t*)0x60000000370d = 0x0;
    *(uint8_t*)0x60000000370c = 0x0;
    *(uint8_t*)0x60000000370b = 0x0;
    *(uint8_t*)0x60000000370a = 0x0;
    *(uint8_t*)0x600000003709 = 0x0;
    *(uint8_t*)0x600000003708 = 0x0;
    *(uint8_t*)0x600000003707 = 0x0;
    *(uint8_t*)0x600000003706 = 0x0;
    *(uint8_t*)0x600000003705 = 0x0;
    *(uint8_t*)0x600000003704 = 0x0;
    *(uint8_t*)0x600000003703 = 0x0;
    *(uint8_t*)0x600000003702 = 0x0;
    *(uint8_t*)0x600000003701 = 0x0;
    *(uint128_t*)0x600000003700 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000371f = 0x0;
    *(uint8_t*)0x60000000371e = 0x0;
    *(uint8_t*)0x60000000371d = 0x0;
    *(uint8_t*)0x60000000371c = 0x0;
    *(uint8_t*)0x60000000371b = 0x0;
    *(uint8_t*)0x60000000371a = 0x0;
    *(uint8_t*)0x600000003719 = 0x0;
    *(uint8_t*)0x600000003718 = 0x0;
    *(uint8_t*)0x600000003717 = 0x0;
    *(uint8_t*)0x600000003716 = 0x0;
    *(uint8_t*)0x600000003715 = 0x0;
    *(uint8_t*)0x600000003714 = 0x0;
    *(uint8_t*)0x600000003713 = 0x0;
    *(uint8_t*)0x600000003712 = 0x0;
    *(uint8_t*)0x600000003711 = 0x0;
    *(uint128_t*)0x600000003710 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000372f = 0x0;
    *(uint8_t*)0x60000000372e = 0x0;
    *(uint8_t*)0x60000000372d = 0x0;
    *(uint8_t*)0x60000000372c = 0x0;
    *(uint8_t*)0x60000000372b = 0x0;
    *(uint8_t*)0x60000000372a = 0x0;
    *(uint8_t*)0x600000003729 = 0x0;
    *(uint8_t*)0x600000003728 = 0x0;
    *(uint8_t*)0x600000003727 = 0x0;
    *(uint8_t*)0x600000003726 = 0x0;
    *(uint8_t*)0x600000003725 = 0x0;
    *(uint8_t*)0x600000003724 = 0x0;
    *(uint8_t*)0x600000003723 = 0x0;
    *(uint8_t*)0x600000003722 = 0x0;
    *(uint8_t*)0x600000003721 = 0x0;
    *(uint128_t*)0x600000003720 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t535;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000373f = 0x0;
    *(uint8_t*)0x60000000373e = 0x0;
    *(uint8_t*)0x60000000373d = 0x0;
    *(uint8_t*)0x60000000373c = 0x0;
    *(uint8_t*)0x60000000373b = 0x0;
    *(uint8_t*)0x60000000373a = 0x0;
    *(uint8_t*)0x600000003739 = 0x0;
    *(uint8_t*)0x600000003738 = 0x0;
    *(uint8_t*)0x600000003737 = 0x0;
    *(uint8_t*)0x600000003736 = 0x0;
    *(uint8_t*)0x600000003735 = 0x0;
    *(uint8_t*)0x600000003734 = 0x0;
    *(uint8_t*)0x600000003733 = 0x0;
    *(uint8_t*)0x600000003732 = 0x0;
    *(uint8_t*)0x600000003731 = 0x0;
    *(uint128_t*)0x600000003730 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000374f = 0x0;
    *(uint8_t*)0x60000000374e = 0x0;
    *(uint8_t*)0x60000000374d = 0x0;
    *(uint8_t*)0x60000000374c = 0x0;
    *(uint8_t*)0x60000000374b = 0x0;
    *(uint8_t*)0x60000000374a = 0x0;
    *(uint8_t*)0x600000003749 = 0x0;
    *(uint8_t*)0x600000003748 = 0x0;
    *(uint8_t*)0x600000003747 = 0x0;
    *(uint8_t*)0x600000003746 = 0x0;
    *(uint8_t*)0x600000003745 = 0x0;
    *(uint8_t*)0x600000003744 = 0x0;
    *(uint8_t*)0x600000003743 = 0x0;
    *(uint8_t*)0x600000003742 = 0x0;
    *(uint8_t*)0x600000003741 = 0x0;
    *(uint128_t*)0x600000003740 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000375f = 0x0;
    *(uint8_t*)0x60000000375e = 0x0;
    *(uint8_t*)0x60000000375d = 0x0;
    *(uint8_t*)0x60000000375c = 0x0;
    *(uint8_t*)0x60000000375b = 0x0;
    *(uint8_t*)0x60000000375a = 0x0;
    *(uint8_t*)0x600000003759 = 0x0;
    *(uint8_t*)0x600000003758 = 0x0;
    *(uint8_t*)0x600000003757 = 0x0;
    *(uint8_t*)0x600000003756 = 0x0;
    *(uint8_t*)0x600000003755 = 0x0;
    *(uint8_t*)0x600000003754 = 0x0;
    *(uint8_t*)0x600000003753 = 0x0;
    *(uint8_t*)0x600000003752 = 0x0;
    *(uint8_t*)0x600000003751 = 0x0;
    *(uint128_t*)0x600000003750 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000376f = 0x0;
    *(uint8_t*)0x60000000376e = 0x0;
    *(uint8_t*)0x60000000376d = 0x0;
    *(uint8_t*)0x60000000376c = 0x0;
    *(uint8_t*)0x60000000376b = 0x0;
    *(uint8_t*)0x60000000376a = 0x0;
    *(uint8_t*)0x600000003769 = 0x0;
    *(uint8_t*)0x600000003768 = 0x0;
    *(uint8_t*)0x600000003767 = 0x0;
    *(uint8_t*)0x600000003766 = 0x0;
    *(uint8_t*)0x600000003765 = 0x0;
    *(uint8_t*)0x600000003764 = 0x0;
    *(uint8_t*)0x600000003763 = 0x0;
    *(uint8_t*)0x600000003762 = 0x0;
    *(uint8_t*)0x600000003761 = 0x0;
    *(uint128_t*)0x600000003760 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000377f = 0x0;
    *(uint8_t*)0x60000000377e = 0x0;
    *(uint8_t*)0x60000000377d = 0x0;
    *(uint8_t*)0x60000000377c = 0x0;
    *(uint8_t*)0x60000000377b = 0x0;
    *(uint8_t*)0x60000000377a = 0x0;
    *(uint8_t*)0x600000003779 = 0x0;
    *(uint8_t*)0x600000003778 = 0x0;
    *(uint8_t*)0x600000003777 = 0x0;
    *(uint8_t*)0x600000003776 = 0x0;
    *(uint8_t*)0x600000003775 = 0x0;
    *(uint8_t*)0x600000003774 = 0x0;
    *(uint8_t*)0x600000003773 = 0x0;
    *(uint8_t*)0x600000003772 = 0x0;
    *(uint8_t*)0x600000003771 = 0x0;
    *(uint128_t*)0x600000003770 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000378f = 0x0;
    *(uint8_t*)0x60000000378e = 0x0;
    *(uint8_t*)0x60000000378d = 0x0;
    *(uint8_t*)0x60000000378c = 0x0;
    *(uint8_t*)0x60000000378b = 0x0;
    *(uint8_t*)0x60000000378a = 0x0;
    *(uint8_t*)0x600000003789 = 0x0;
    *(uint8_t*)0x600000003788 = 0x0;
    *(uint8_t*)0x600000003787 = 0x0;
    *(uint8_t*)0x600000003786 = 0x0;
    *(uint8_t*)0x600000003785 = 0x0;
    *(uint8_t*)0x600000003784 = 0x0;
    *(uint8_t*)0x600000003783 = 0x0;
    *(uint8_t*)0x600000003782 = 0x0;
    *(uint8_t*)0x600000003781 = 0x0;
    *(uint128_t*)0x600000003780 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000379f = 0x0;
    *(uint8_t*)0x60000000379e = 0x0;
    *(uint8_t*)0x60000000379d = 0x0;
    *(uint8_t*)0x60000000379c = 0x0;
    *(uint8_t*)0x60000000379b = 0x0;
    *(uint8_t*)0x60000000379a = 0x0;
    *(uint8_t*)0x600000003799 = 0x0;
    *(uint8_t*)0x600000003798 = 0x0;
    *(uint8_t*)0x600000003797 = 0x0;
    *(uint8_t*)0x600000003796 = 0x0;
    *(uint8_t*)0x600000003795 = 0x0;
    *(uint8_t*)0x600000003794 = 0x0;
    *(uint8_t*)0x600000003793 = 0x0;
    *(uint8_t*)0x600000003792 = 0x0;
    *(uint8_t*)0x600000003791 = 0x0;
    *(uint128_t*)0x600000003790 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000037af = 0x0;
    *(uint8_t*)0x6000000037ae = 0x0;
    *(uint8_t*)0x6000000037ad = 0x0;
    *(uint8_t*)0x6000000037ac = 0x0;
    *(uint8_t*)0x6000000037ab = 0x0;
    *(uint8_t*)0x6000000037aa = 0x0;
    *(uint8_t*)0x6000000037a9 = 0x0;
    *(uint8_t*)0x6000000037a8 = 0x0;
    *(uint8_t*)0x6000000037a7 = 0x0;
    *(uint8_t*)0x6000000037a6 = 0x0;
    *(uint8_t*)0x6000000037a5 = 0x0;
    *(uint8_t*)0x6000000037a4 = 0x0;
    *(uint8_t*)0x6000000037a3 = 0x0;
    *(uint8_t*)0x6000000037a2 = 0x0;
    *(uint8_t*)0x6000000037a1 = 0x0;
    *(uint128_t*)0x6000000037a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t538;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000037bf = 0x0;
    *(uint8_t*)0x6000000037be = 0x0;
    *(uint8_t*)0x6000000037bd = 0x0;
    *(uint8_t*)0x6000000037bc = 0x0;
    *(uint8_t*)0x6000000037bb = 0x0;
    *(uint8_t*)0x6000000037ba = 0x0;
    *(uint8_t*)0x6000000037b9 = 0x0;
    *(uint8_t*)0x6000000037b8 = 0x0;
    *(uint8_t*)0x6000000037b7 = 0x0;
    *(uint8_t*)0x6000000037b6 = 0x0;
    *(uint8_t*)0x6000000037b5 = 0x0;
    *(uint8_t*)0x6000000037b4 = 0x0;
    *(uint8_t*)0x6000000037b3 = 0x0;
    *(uint8_t*)0x6000000037b2 = 0x0;
    *(uint8_t*)0x6000000037b1 = 0x0;
    *(uint128_t*)0x6000000037b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000037cf = 0x0;
    *(uint8_t*)0x6000000037ce = 0x0;
    *(uint8_t*)0x6000000037cd = 0x0;
    *(uint8_t*)0x6000000037cc = 0x0;
    *(uint8_t*)0x6000000037cb = 0x0;
    *(uint8_t*)0x6000000037ca = 0x0;
    *(uint8_t*)0x6000000037c9 = 0x0;
    *(uint8_t*)0x6000000037c8 = 0x0;
    *(uint8_t*)0x6000000037c7 = 0x0;
    *(uint8_t*)0x6000000037c6 = 0x0;
    *(uint8_t*)0x6000000037c5 = 0x0;
    *(uint8_t*)0x6000000037c4 = 0x0;
    *(uint8_t*)0x6000000037c3 = 0x0;
    *(uint8_t*)0x6000000037c2 = 0x0;
    *(uint8_t*)0x6000000037c1 = 0x0;
    *(uint128_t*)0x6000000037c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000037df = 0x0;
    *(uint8_t*)0x6000000037de = 0x0;
    *(uint8_t*)0x6000000037dd = 0x0;
    *(uint8_t*)0x6000000037dc = 0x0;
    *(uint8_t*)0x6000000037db = 0x0;
    *(uint8_t*)0x6000000037da = 0x0;
    *(uint8_t*)0x6000000037d9 = 0x0;
    *(uint8_t*)0x6000000037d8 = 0x0;
    *(uint8_t*)0x6000000037d7 = 0x0;
    *(uint8_t*)0x6000000037d6 = 0x0;
    *(uint8_t*)0x6000000037d5 = 0x0;
    *(uint8_t*)0x6000000037d4 = 0x0;
    *(uint8_t*)0x6000000037d3 = 0x0;
    *(uint8_t*)0x6000000037d2 = 0x0;
    *(uint8_t*)0x6000000037d1 = 0x0;
    *(uint128_t*)0x6000000037d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000037ef = 0x0;
    *(uint8_t*)0x6000000037ee = 0x0;
    *(uint8_t*)0x6000000037ed = 0x0;
    *(uint8_t*)0x6000000037ec = 0x0;
    *(uint8_t*)0x6000000037eb = 0x0;
    *(uint8_t*)0x6000000037ea = 0x0;
    *(uint8_t*)0x6000000037e9 = 0x0;
    *(uint8_t*)0x6000000037e8 = 0x0;
    *(uint8_t*)0x6000000037e7 = 0x0;
    *(uint8_t*)0x6000000037e6 = 0x0;
    *(uint8_t*)0x6000000037e5 = 0x0;
    *(uint8_t*)0x6000000037e4 = 0x0;
    *(uint8_t*)0x6000000037e3 = 0x0;
    *(uint8_t*)0x6000000037e2 = 0x0;
    *(uint8_t*)0x6000000037e1 = 0x0;
    *(uint128_t*)0x6000000037e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000037ff = 0x0;
    *(uint8_t*)0x6000000037fe = 0x0;
    *(uint8_t*)0x6000000037fd = 0x0;
    *(uint8_t*)0x6000000037fc = 0x0;
    *(uint8_t*)0x6000000037fb = 0x0;
    *(uint8_t*)0x6000000037fa = 0x0;
    *(uint8_t*)0x6000000037f9 = 0x0;
    *(uint8_t*)0x6000000037f8 = 0x0;
    *(uint8_t*)0x6000000037f7 = 0x0;
    *(uint8_t*)0x6000000037f6 = 0x0;
    *(uint8_t*)0x6000000037f5 = 0x0;
    *(uint8_t*)0x6000000037f4 = 0x0;
    *(uint8_t*)0x6000000037f3 = 0x0;
    *(uint8_t*)0x6000000037f2 = 0x0;
    *(uint8_t*)0x6000000037f1 = 0x0;
    *(uint128_t*)0x6000000037f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000380f = 0x0;
    *(uint8_t*)0x60000000380e = 0x0;
    *(uint8_t*)0x60000000380d = 0x0;
    *(uint8_t*)0x60000000380c = 0x0;
    *(uint8_t*)0x60000000380b = 0x0;
    *(uint8_t*)0x60000000380a = 0x0;
    *(uint8_t*)0x600000003809 = 0x0;
    *(uint8_t*)0x600000003808 = 0x0;
    *(uint8_t*)0x600000003807 = 0x0;
    *(uint8_t*)0x600000003806 = 0x0;
    *(uint8_t*)0x600000003805 = 0x0;
    *(uint8_t*)0x600000003804 = 0x0;
    *(uint8_t*)0x600000003803 = 0x0;
    *(uint8_t*)0x600000003802 = 0x0;
    *(uint8_t*)0x600000003801 = 0x0;
    *(uint128_t*)0x600000003800 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000381f = 0x0;
    *(uint8_t*)0x60000000381e = 0x0;
    *(uint8_t*)0x60000000381d = 0x0;
    *(uint8_t*)0x60000000381c = 0x0;
    *(uint8_t*)0x60000000381b = 0x0;
    *(uint8_t*)0x60000000381a = 0x0;
    *(uint8_t*)0x600000003819 = 0x0;
    *(uint8_t*)0x600000003818 = 0x0;
    *(uint8_t*)0x600000003817 = 0x0;
    *(uint8_t*)0x600000003816 = 0x0;
    *(uint8_t*)0x600000003815 = 0x0;
    *(uint8_t*)0x600000003814 = 0x0;
    *(uint8_t*)0x600000003813 = 0x0;
    *(uint8_t*)0x600000003812 = 0x0;
    *(uint8_t*)0x600000003811 = 0x0;
    *(uint128_t*)0x600000003810 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000382f = 0x0;
    *(uint8_t*)0x60000000382e = 0x0;
    *(uint8_t*)0x60000000382d = 0x0;
    *(uint8_t*)0x60000000382c = 0x0;
    *(uint8_t*)0x60000000382b = 0x0;
    *(uint8_t*)0x60000000382a = 0x0;
    *(uint8_t*)0x600000003829 = 0x0;
    *(uint8_t*)0x600000003828 = 0x0;
    *(uint8_t*)0x600000003827 = 0x0;
    *(uint8_t*)0x600000003826 = 0x0;
    *(uint8_t*)0x600000003825 = 0x0;
    *(uint8_t*)0x600000003824 = 0x0;
    *(uint8_t*)0x600000003823 = 0x0;
    *(uint8_t*)0x600000003822 = 0x0;
    *(uint8_t*)0x600000003821 = 0x0;
    *(uint128_t*)0x600000003820 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t541;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000383f = 0x0;
    *(uint8_t*)0x60000000383e = 0x0;
    *(uint8_t*)0x60000000383d = 0x0;
    *(uint8_t*)0x60000000383c = 0x0;
    *(uint8_t*)0x60000000383b = 0x0;
    *(uint8_t*)0x60000000383a = 0x0;
    *(uint8_t*)0x600000003839 = 0x0;
    *(uint8_t*)0x600000003838 = 0x0;
    *(uint8_t*)0x600000003837 = 0x0;
    *(uint8_t*)0x600000003836 = 0x0;
    *(uint8_t*)0x600000003835 = 0x0;
    *(uint8_t*)0x600000003834 = 0x0;
    *(uint8_t*)0x600000003833 = 0x0;
    *(uint8_t*)0x600000003832 = 0x0;
    *(uint8_t*)0x600000003831 = 0x0;
    *(uint128_t*)0x600000003830 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000384f = 0x0;
    *(uint8_t*)0x60000000384e = 0x0;
    *(uint8_t*)0x60000000384d = 0x0;
    *(uint8_t*)0x60000000384c = 0x0;
    *(uint8_t*)0x60000000384b = 0x0;
    *(uint8_t*)0x60000000384a = 0x0;
    *(uint8_t*)0x600000003849 = 0x0;
    *(uint8_t*)0x600000003848 = 0x0;
    *(uint8_t*)0x600000003847 = 0x0;
    *(uint8_t*)0x600000003846 = 0x0;
    *(uint8_t*)0x600000003845 = 0x0;
    *(uint8_t*)0x600000003844 = 0x0;
    *(uint8_t*)0x600000003843 = 0x0;
    *(uint8_t*)0x600000003842 = 0x0;
    *(uint8_t*)0x600000003841 = 0x0;
    *(uint128_t*)0x600000003840 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000385f = 0x0;
    *(uint8_t*)0x60000000385e = 0x0;
    *(uint8_t*)0x60000000385d = 0x0;
    *(uint8_t*)0x60000000385c = 0x0;
    *(uint8_t*)0x60000000385b = 0x0;
    *(uint8_t*)0x60000000385a = 0x0;
    *(uint8_t*)0x600000003859 = 0x0;
    *(uint8_t*)0x600000003858 = 0x0;
    *(uint8_t*)0x600000003857 = 0x0;
    *(uint8_t*)0x600000003856 = 0x0;
    *(uint8_t*)0x600000003855 = 0x0;
    *(uint8_t*)0x600000003854 = 0x0;
    *(uint8_t*)0x600000003853 = 0x0;
    *(uint8_t*)0x600000003852 = 0x0;
    *(uint8_t*)0x600000003851 = 0x0;
    *(uint128_t*)0x600000003850 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000386f = 0x0;
    *(uint8_t*)0x60000000386e = 0x0;
    *(uint8_t*)0x60000000386d = 0x0;
    *(uint8_t*)0x60000000386c = 0x0;
    *(uint8_t*)0x60000000386b = 0x0;
    *(uint8_t*)0x60000000386a = 0x0;
    *(uint8_t*)0x600000003869 = 0x0;
    *(uint8_t*)0x600000003868 = 0x0;
    *(uint8_t*)0x600000003867 = 0x0;
    *(uint8_t*)0x600000003866 = 0x0;
    *(uint8_t*)0x600000003865 = 0x0;
    *(uint8_t*)0x600000003864 = 0x0;
    *(uint8_t*)0x600000003863 = 0x0;
    *(uint8_t*)0x600000003862 = 0x0;
    *(uint8_t*)0x600000003861 = 0x0;
    *(uint128_t*)0x600000003860 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000387f = 0x0;
    *(uint8_t*)0x60000000387e = 0x0;
    *(uint8_t*)0x60000000387d = 0x0;
    *(uint8_t*)0x60000000387c = 0x0;
    *(uint8_t*)0x60000000387b = 0x0;
    *(uint8_t*)0x60000000387a = 0x0;
    *(uint8_t*)0x600000003879 = 0x0;
    *(uint8_t*)0x600000003878 = 0x0;
    *(uint8_t*)0x600000003877 = 0x0;
    *(uint8_t*)0x600000003876 = 0x0;
    *(uint8_t*)0x600000003875 = 0x0;
    *(uint8_t*)0x600000003874 = 0x0;
    *(uint8_t*)0x600000003873 = 0x0;
    *(uint8_t*)0x600000003872 = 0x0;
    *(uint8_t*)0x600000003871 = 0x0;
    *(uint128_t*)0x600000003870 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000388f = 0x0;
    *(uint8_t*)0x60000000388e = 0x0;
    *(uint8_t*)0x60000000388d = 0x0;
    *(uint8_t*)0x60000000388c = 0x0;
    *(uint8_t*)0x60000000388b = 0x0;
    *(uint8_t*)0x60000000388a = 0x0;
    *(uint8_t*)0x600000003889 = 0x0;
    *(uint8_t*)0x600000003888 = 0x0;
    *(uint8_t*)0x600000003887 = 0x0;
    *(uint8_t*)0x600000003886 = 0x0;
    *(uint8_t*)0x600000003885 = 0x0;
    *(uint8_t*)0x600000003884 = 0x0;
    *(uint8_t*)0x600000003883 = 0x0;
    *(uint8_t*)0x600000003882 = 0x0;
    *(uint8_t*)0x600000003881 = 0x0;
    *(uint128_t*)0x600000003880 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000389f = 0x0;
    *(uint8_t*)0x60000000389e = 0x0;
    *(uint8_t*)0x60000000389d = 0x0;
    *(uint8_t*)0x60000000389c = 0x0;
    *(uint8_t*)0x60000000389b = 0x0;
    *(uint8_t*)0x60000000389a = 0x0;
    *(uint8_t*)0x600000003899 = 0x0;
    *(uint8_t*)0x600000003898 = 0x0;
    *(uint8_t*)0x600000003897 = 0x0;
    *(uint8_t*)0x600000003896 = 0x0;
    *(uint8_t*)0x600000003895 = 0x0;
    *(uint8_t*)0x600000003894 = 0x0;
    *(uint8_t*)0x600000003893 = 0x0;
    *(uint8_t*)0x600000003892 = 0x0;
    *(uint8_t*)0x600000003891 = 0x0;
    *(uint128_t*)0x600000003890 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000038af = 0x0;
    *(uint8_t*)0x6000000038ae = 0x0;
    *(uint8_t*)0x6000000038ad = 0x0;
    *(uint8_t*)0x6000000038ac = 0x0;
    *(uint8_t*)0x6000000038ab = 0x0;
    *(uint8_t*)0x6000000038aa = 0x0;
    *(uint8_t*)0x6000000038a9 = 0x0;
    *(uint8_t*)0x6000000038a8 = 0x0;
    *(uint8_t*)0x6000000038a7 = 0x0;
    *(uint8_t*)0x6000000038a6 = 0x0;
    *(uint8_t*)0x6000000038a5 = 0x0;
    *(uint8_t*)0x6000000038a4 = 0x0;
    *(uint8_t*)0x6000000038a3 = 0x0;
    *(uint8_t*)0x6000000038a2 = 0x0;
    *(uint8_t*)0x6000000038a1 = 0x0;
    *(uint128_t*)0x6000000038a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t544;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000038bf = 0x0;
    *(uint8_t*)0x6000000038be = 0x0;
    *(uint8_t*)0x6000000038bd = 0x0;
    *(uint8_t*)0x6000000038bc = 0x0;
    *(uint8_t*)0x6000000038bb = 0x0;
    *(uint8_t*)0x6000000038ba = 0x0;
    *(uint8_t*)0x6000000038b9 = 0x0;
    *(uint8_t*)0x6000000038b8 = 0x0;
    *(uint8_t*)0x6000000038b7 = 0x0;
    *(uint8_t*)0x6000000038b6 = 0x0;
    *(uint8_t*)0x6000000038b5 = 0x0;
    *(uint8_t*)0x6000000038b4 = 0x0;
    *(uint8_t*)0x6000000038b3 = 0x0;
    *(uint8_t*)0x6000000038b2 = 0x0;
    *(uint8_t*)0x6000000038b1 = 0x0;
    *(uint128_t*)0x6000000038b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000038cf = 0x0;
    *(uint8_t*)0x6000000038ce = 0x0;
    *(uint8_t*)0x6000000038cd = 0x0;
    *(uint8_t*)0x6000000038cc = 0x0;
    *(uint8_t*)0x6000000038cb = 0x0;
    *(uint8_t*)0x6000000038ca = 0x0;
    *(uint8_t*)0x6000000038c9 = 0x0;
    *(uint8_t*)0x6000000038c8 = 0x0;
    *(uint8_t*)0x6000000038c7 = 0x0;
    *(uint8_t*)0x6000000038c6 = 0x0;
    *(uint8_t*)0x6000000038c5 = 0x0;
    *(uint8_t*)0x6000000038c4 = 0x0;
    *(uint8_t*)0x6000000038c3 = 0x0;
    *(uint8_t*)0x6000000038c2 = 0x0;
    *(uint8_t*)0x6000000038c1 = 0x0;
    *(uint128_t*)0x6000000038c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000038df = 0x0;
    *(uint8_t*)0x6000000038de = 0x0;
    *(uint8_t*)0x6000000038dd = 0x0;
    *(uint8_t*)0x6000000038dc = 0x0;
    *(uint8_t*)0x6000000038db = 0x0;
    *(uint8_t*)0x6000000038da = 0x0;
    *(uint8_t*)0x6000000038d9 = 0x0;
    *(uint8_t*)0x6000000038d8 = 0x0;
    *(uint8_t*)0x6000000038d7 = 0x0;
    *(uint8_t*)0x6000000038d6 = 0x0;
    *(uint8_t*)0x6000000038d5 = 0x0;
    *(uint8_t*)0x6000000038d4 = 0x0;
    *(uint8_t*)0x6000000038d3 = 0x0;
    *(uint8_t*)0x6000000038d2 = 0x0;
    *(uint8_t*)0x6000000038d1 = 0x0;
    *(uint128_t*)0x6000000038d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000038ef = 0x0;
    *(uint8_t*)0x6000000038ee = 0x0;
    *(uint8_t*)0x6000000038ed = 0x0;
    *(uint8_t*)0x6000000038ec = 0x0;
    *(uint8_t*)0x6000000038eb = 0x0;
    *(uint8_t*)0x6000000038ea = 0x0;
    *(uint8_t*)0x6000000038e9 = 0x0;
    *(uint8_t*)0x6000000038e8 = 0x0;
    *(uint8_t*)0x6000000038e7 = 0x0;
    *(uint8_t*)0x6000000038e6 = 0x0;
    *(uint8_t*)0x6000000038e5 = 0x0;
    *(uint8_t*)0x6000000038e4 = 0x0;
    *(uint8_t*)0x6000000038e3 = 0x0;
    *(uint8_t*)0x6000000038e2 = 0x0;
    *(uint8_t*)0x6000000038e1 = 0x0;
    *(uint128_t*)0x6000000038e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000038ff = 0x0;
    *(uint8_t*)0x6000000038fe = 0x0;
    *(uint8_t*)0x6000000038fd = 0x0;
    *(uint8_t*)0x6000000038fc = 0x0;
    *(uint8_t*)0x6000000038fb = 0x0;
    *(uint8_t*)0x6000000038fa = 0x0;
    *(uint8_t*)0x6000000038f9 = 0x0;
    *(uint8_t*)0x6000000038f8 = 0x0;
    *(uint8_t*)0x6000000038f7 = 0x0;
    *(uint8_t*)0x6000000038f6 = 0x0;
    *(uint8_t*)0x6000000038f5 = 0x0;
    *(uint8_t*)0x6000000038f4 = 0x0;
    *(uint8_t*)0x6000000038f3 = 0x0;
    *(uint8_t*)0x6000000038f2 = 0x0;
    *(uint8_t*)0x6000000038f1 = 0x0;
    *(uint128_t*)0x6000000038f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000390f = 0x0;
    *(uint8_t*)0x60000000390e = 0x0;
    *(uint8_t*)0x60000000390d = 0x0;
    *(uint8_t*)0x60000000390c = 0x0;
    *(uint8_t*)0x60000000390b = 0x0;
    *(uint8_t*)0x60000000390a = 0x0;
    *(uint8_t*)0x600000003909 = 0x0;
    *(uint8_t*)0x600000003908 = 0x0;
    *(uint8_t*)0x600000003907 = 0x0;
    *(uint8_t*)0x600000003906 = 0x0;
    *(uint8_t*)0x600000003905 = 0x0;
    *(uint8_t*)0x600000003904 = 0x0;
    *(uint8_t*)0x600000003903 = 0x0;
    *(uint8_t*)0x600000003902 = 0x0;
    *(uint8_t*)0x600000003901 = 0x0;
    *(uint128_t*)0x600000003900 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000391f = 0x0;
    *(uint8_t*)0x60000000391e = 0x0;
    *(uint8_t*)0x60000000391d = 0x0;
    *(uint8_t*)0x60000000391c = 0x0;
    *(uint8_t*)0x60000000391b = 0x0;
    *(uint8_t*)0x60000000391a = 0x0;
    *(uint8_t*)0x600000003919 = 0x0;
    *(uint8_t*)0x600000003918 = 0x0;
    *(uint8_t*)0x600000003917 = 0x0;
    *(uint8_t*)0x600000003916 = 0x0;
    *(uint8_t*)0x600000003915 = 0x0;
    *(uint8_t*)0x600000003914 = 0x0;
    *(uint8_t*)0x600000003913 = 0x0;
    *(uint8_t*)0x600000003912 = 0x0;
    *(uint8_t*)0x600000003911 = 0x0;
    *(uint128_t*)0x600000003910 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000392f = 0x0;
    *(uint8_t*)0x60000000392e = 0x0;
    *(uint8_t*)0x60000000392d = 0x0;
    *(uint8_t*)0x60000000392c = 0x0;
    *(uint8_t*)0x60000000392b = 0x0;
    *(uint8_t*)0x60000000392a = 0x0;
    *(uint8_t*)0x600000003929 = 0x0;
    *(uint8_t*)0x600000003928 = 0x0;
    *(uint8_t*)0x600000003927 = 0x0;
    *(uint8_t*)0x600000003926 = 0x0;
    *(uint8_t*)0x600000003925 = 0x0;
    *(uint8_t*)0x600000003924 = 0x0;
    *(uint8_t*)0x600000003923 = 0x0;
    *(uint8_t*)0x600000003922 = 0x0;
    *(uint8_t*)0x600000003921 = 0x0;
    *(uint128_t*)0x600000003920 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t547;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000393f = 0x0;
    *(uint8_t*)0x60000000393e = 0x0;
    *(uint8_t*)0x60000000393d = 0x0;
    *(uint8_t*)0x60000000393c = 0x0;
    *(uint8_t*)0x60000000393b = 0x0;
    *(uint8_t*)0x60000000393a = 0x0;
    *(uint8_t*)0x600000003939 = 0x0;
    *(uint8_t*)0x600000003938 = 0x0;
    *(uint8_t*)0x600000003937 = 0x0;
    *(uint8_t*)0x600000003936 = 0x0;
    *(uint8_t*)0x600000003935 = 0x0;
    *(uint8_t*)0x600000003934 = 0x0;
    *(uint8_t*)0x600000003933 = 0x0;
    *(uint8_t*)0x600000003932 = 0x0;
    *(uint8_t*)0x600000003931 = 0x0;
    *(uint128_t*)0x600000003930 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000394f = 0x0;
    *(uint8_t*)0x60000000394e = 0x0;
    *(uint8_t*)0x60000000394d = 0x0;
    *(uint8_t*)0x60000000394c = 0x0;
    *(uint8_t*)0x60000000394b = 0x0;
    *(uint8_t*)0x60000000394a = 0x0;
    *(uint8_t*)0x600000003949 = 0x0;
    *(uint8_t*)0x600000003948 = 0x0;
    *(uint8_t*)0x600000003947 = 0x0;
    *(uint8_t*)0x600000003946 = 0x0;
    *(uint8_t*)0x600000003945 = 0x0;
    *(uint8_t*)0x600000003944 = 0x0;
    *(uint8_t*)0x600000003943 = 0x0;
    *(uint8_t*)0x600000003942 = 0x0;
    *(uint8_t*)0x600000003941 = 0x0;
    *(uint128_t*)0x600000003940 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000395f = 0x0;
    *(uint8_t*)0x60000000395e = 0x0;
    *(uint8_t*)0x60000000395d = 0x0;
    *(uint8_t*)0x60000000395c = 0x0;
    *(uint8_t*)0x60000000395b = 0x0;
    *(uint8_t*)0x60000000395a = 0x0;
    *(uint8_t*)0x600000003959 = 0x0;
    *(uint8_t*)0x600000003958 = 0x0;
    *(uint8_t*)0x600000003957 = 0x0;
    *(uint8_t*)0x600000003956 = 0x0;
    *(uint8_t*)0x600000003955 = 0x0;
    *(uint8_t*)0x600000003954 = 0x0;
    *(uint8_t*)0x600000003953 = 0x0;
    *(uint8_t*)0x600000003952 = 0x0;
    *(uint8_t*)0x600000003951 = 0x0;
    *(uint128_t*)0x600000003950 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000396f = 0x0;
    *(uint8_t*)0x60000000396e = 0x0;
    *(uint8_t*)0x60000000396d = 0x0;
    *(uint8_t*)0x60000000396c = 0x0;
    *(uint8_t*)0x60000000396b = 0x0;
    *(uint8_t*)0x60000000396a = 0x0;
    *(uint8_t*)0x600000003969 = 0x0;
    *(uint8_t*)0x600000003968 = 0x0;
    *(uint8_t*)0x600000003967 = 0x0;
    *(uint8_t*)0x600000003966 = 0x0;
    *(uint8_t*)0x600000003965 = 0x0;
    *(uint8_t*)0x600000003964 = 0x0;
    *(uint8_t*)0x600000003963 = 0x0;
    *(uint8_t*)0x600000003962 = 0x0;
    *(uint8_t*)0x600000003961 = 0x0;
    *(uint128_t*)0x600000003960 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000397f = 0x0;
    *(uint8_t*)0x60000000397e = 0x0;
    *(uint8_t*)0x60000000397d = 0x0;
    *(uint8_t*)0x60000000397c = 0x0;
    *(uint8_t*)0x60000000397b = 0x0;
    *(uint8_t*)0x60000000397a = 0x0;
    *(uint8_t*)0x600000003979 = 0x0;
    *(uint8_t*)0x600000003978 = 0x0;
    *(uint8_t*)0x600000003977 = 0x0;
    *(uint8_t*)0x600000003976 = 0x0;
    *(uint8_t*)0x600000003975 = 0x0;
    *(uint8_t*)0x600000003974 = 0x0;
    *(uint8_t*)0x600000003973 = 0x0;
    *(uint8_t*)0x600000003972 = 0x0;
    *(uint8_t*)0x600000003971 = 0x0;
    *(uint128_t*)0x600000003970 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000398f = 0x0;
    *(uint8_t*)0x60000000398e = 0x0;
    *(uint8_t*)0x60000000398d = 0x0;
    *(uint8_t*)0x60000000398c = 0x0;
    *(uint8_t*)0x60000000398b = 0x0;
    *(uint8_t*)0x60000000398a = 0x0;
    *(uint8_t*)0x600000003989 = 0x0;
    *(uint8_t*)0x600000003988 = 0x0;
    *(uint8_t*)0x600000003987 = 0x0;
    *(uint8_t*)0x600000003986 = 0x0;
    *(uint8_t*)0x600000003985 = 0x0;
    *(uint8_t*)0x600000003984 = 0x0;
    *(uint8_t*)0x600000003983 = 0x0;
    *(uint8_t*)0x600000003982 = 0x0;
    *(uint8_t*)0x600000003981 = 0x0;
    *(uint128_t*)0x600000003980 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000399f = 0x0;
    *(uint8_t*)0x60000000399e = 0x0;
    *(uint8_t*)0x60000000399d = 0x0;
    *(uint8_t*)0x60000000399c = 0x0;
    *(uint8_t*)0x60000000399b = 0x0;
    *(uint8_t*)0x60000000399a = 0x0;
    *(uint8_t*)0x600000003999 = 0x0;
    *(uint8_t*)0x600000003998 = 0x0;
    *(uint8_t*)0x600000003997 = 0x0;
    *(uint8_t*)0x600000003996 = 0x0;
    *(uint8_t*)0x600000003995 = 0x0;
    *(uint8_t*)0x600000003994 = 0x0;
    *(uint8_t*)0x600000003993 = 0x0;
    *(uint8_t*)0x600000003992 = 0x0;
    *(uint8_t*)0x600000003991 = 0x0;
    *(uint128_t*)0x600000003990 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000039af = 0x0;
    *(uint8_t*)0x6000000039ae = 0x0;
    *(uint8_t*)0x6000000039ad = 0x0;
    *(uint8_t*)0x6000000039ac = 0x0;
    *(uint8_t*)0x6000000039ab = 0x0;
    *(uint8_t*)0x6000000039aa = 0x0;
    *(uint8_t*)0x6000000039a9 = 0x0;
    *(uint8_t*)0x6000000039a8 = 0x0;
    *(uint8_t*)0x6000000039a7 = 0x0;
    *(uint8_t*)0x6000000039a6 = 0x0;
    *(uint8_t*)0x6000000039a5 = 0x0;
    *(uint8_t*)0x6000000039a4 = 0x0;
    *(uint8_t*)0x6000000039a3 = 0x0;
    *(uint8_t*)0x6000000039a2 = 0x0;
    *(uint8_t*)0x6000000039a1 = 0x0;
    *(uint128_t*)0x6000000039a0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000039bf = 0x0;
    *(uint8_t*)0x6000000039be = 0x0;
    *(uint8_t*)0x6000000039bd = 0x0;
    *(uint8_t*)0x6000000039bc = 0x0;
    *(uint8_t*)0x6000000039bb = 0x0;
    *(uint8_t*)0x6000000039ba = 0x0;
    *(uint8_t*)0x6000000039b9 = 0x0;
    *(uint8_t*)0x6000000039b8 = 0x0;
    *(uint8_t*)0x6000000039b7 = 0x0;
    *(uint8_t*)0x6000000039b6 = 0x0;
    *(uint8_t*)0x6000000039b5 = 0x0;
    *(uint8_t*)0x6000000039b4 = 0x0;
    *(uint8_t*)0x6000000039b3 = 0x0;
    *(uint8_t*)0x6000000039b2 = 0x0;
    *(uint8_t*)0x6000000039b1 = 0x0;
    *(uint128_t*)0x6000000039b0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000039cf = 0x0;
    *(uint8_t*)0x6000000039ce = 0x0;
    *(uint8_t*)0x6000000039cd = 0x0;
    *(uint8_t*)0x6000000039cc = 0x0;
    *(uint8_t*)0x6000000039cb = 0x0;
    *(uint8_t*)0x6000000039ca = 0x0;
    *(uint8_t*)0x6000000039c9 = 0x0;
    *(uint8_t*)0x6000000039c8 = 0x0;
    *(uint8_t*)0x6000000039c7 = 0x0;
    *(uint8_t*)0x6000000039c6 = 0x0;
    *(uint8_t*)0x6000000039c5 = 0x0;
    *(uint8_t*)0x6000000039c4 = 0x0;
    *(uint8_t*)0x6000000039c3 = 0x0;
    *(uint8_t*)0x6000000039c2 = 0x0;
    *(uint8_t*)0x6000000039c1 = 0x0;
    *(uint128_t*)0x6000000039c0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000039df = 0x0;
    *(uint8_t*)0x6000000039de = 0x0;
    *(uint8_t*)0x6000000039dd = 0x0;
    *(uint8_t*)0x6000000039dc = 0x0;
    *(uint8_t*)0x6000000039db = 0x0;
    *(uint8_t*)0x6000000039da = 0x0;
    *(uint8_t*)0x6000000039d9 = 0x0;
    *(uint8_t*)0x6000000039d8 = 0x0;
    *(uint8_t*)0x6000000039d7 = 0x0;
    *(uint8_t*)0x6000000039d6 = 0x0;
    *(uint8_t*)0x6000000039d5 = 0x0;
    *(uint8_t*)0x6000000039d4 = 0x0;
    *(uint8_t*)0x6000000039d3 = 0x0;
    *(uint8_t*)0x6000000039d2 = 0x0;
    *(uint8_t*)0x6000000039d1 = 0x0;
    *(uint128_t*)0x6000000039d0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x6000000039ef = 0x0;
    *(uint8_t*)0x6000000039ee = 0x0;
    *(uint8_t*)0x6000000039ed = 0x0;
    *(uint8_t*)0x6000000039ec = 0x0;
    *(uint8_t*)0x6000000039eb = 0x0;
    *(uint8_t*)0x6000000039ea = 0x0;
    *(uint8_t*)0x6000000039e9 = 0x0;
    *(uint8_t*)0x6000000039e8 = 0x0;
    *(uint8_t*)0x6000000039e7 = 0x0;
    *(uint8_t*)0x6000000039e6 = 0x0;
    *(uint8_t*)0x6000000039e5 = 0x0;
    *(uint8_t*)0x6000000039e4 = 0x0;
    *(uint8_t*)0x6000000039e3 = 0x0;
    *(uint8_t*)0x6000000039e2 = 0x0;
    *(uint8_t*)0x6000000039e1 = 0x0;
    *(uint128_t*)0x6000000039e0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6000000039ff = 0x0;
    *(uint8_t*)0x6000000039fe = 0x0;
    *(uint8_t*)0x6000000039fd = 0x0;
    *(uint8_t*)0x6000000039fc = 0x0;
    *(uint8_t*)0x6000000039fb = 0x0;
    *(uint8_t*)0x6000000039fa = 0x0;
    *(uint8_t*)0x6000000039f9 = 0x0;
    *(uint8_t*)0x6000000039f8 = 0x0;
    *(uint8_t*)0x6000000039f7 = 0x0;
    *(uint8_t*)0x6000000039f6 = 0x0;
    *(uint8_t*)0x6000000039f5 = 0x0;
    *(uint8_t*)0x6000000039f4 = 0x0;
    *(uint8_t*)0x6000000039f3 = 0x0;
    *(uint8_t*)0x6000000039f2 = 0x0;
    *(uint8_t*)0x6000000039f1 = 0x0;
    *(uint128_t*)0x6000000039f0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003a0f = 0x0;
    *(uint8_t*)0x600000003a0e = 0x0;
    *(uint8_t*)0x600000003a0d = 0x0;
    *(uint8_t*)0x600000003a0c = 0x0;
    *(uint8_t*)0x600000003a0b = 0x0;
    *(uint8_t*)0x600000003a0a = 0x0;
    *(uint8_t*)0x600000003a09 = 0x0;
    *(uint8_t*)0x600000003a08 = 0x0;
    *(uint8_t*)0x600000003a07 = 0x0;
    *(uint8_t*)0x600000003a06 = 0x0;
    *(uint8_t*)0x600000003a05 = 0x0;
    *(uint8_t*)0x600000003a04 = 0x0;
    *(uint8_t*)0x600000003a03 = 0x0;
    *(uint8_t*)0x600000003a02 = 0x0;
    *(uint8_t*)0x600000003a01 = 0x0;
    *(uint128_t*)0x600000003a00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003a1f = 0x0;
    *(uint8_t*)0x600000003a1e = 0x0;
    *(uint8_t*)0x600000003a1d = 0x0;
    *(uint8_t*)0x600000003a1c = 0x0;
    *(uint8_t*)0x600000003a1b = 0x0;
    *(uint8_t*)0x600000003a1a = 0x0;
    *(uint8_t*)0x600000003a19 = 0x0;
    *(uint8_t*)0x600000003a18 = 0x0;
    *(uint8_t*)0x600000003a17 = 0x0;
    *(uint8_t*)0x600000003a16 = 0x0;
    *(uint8_t*)0x600000003a15 = 0x0;
    *(uint8_t*)0x600000003a14 = 0x0;
    *(uint8_t*)0x600000003a13 = 0x0;
    *(uint8_t*)0x600000003a12 = 0x0;
    *(uint8_t*)0x600000003a11 = 0x0;
    *(uint128_t*)0x600000003a10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003a2f = 0x0;
    *(uint8_t*)0x600000003a2e = 0x0;
    *(uint8_t*)0x600000003a2d = 0x0;
    *(uint8_t*)0x600000003a2c = 0x0;
    *(uint8_t*)0x600000003a2b = 0x0;
    *(uint8_t*)0x600000003a2a = 0x0;
    *(uint8_t*)0x600000003a29 = 0x0;
    *(uint8_t*)0x600000003a28 = 0x0;
    *(uint8_t*)0x600000003a27 = 0x0;
    *(uint8_t*)0x600000003a26 = 0x0;
    *(uint8_t*)0x600000003a25 = 0x0;
    *(uint8_t*)0x600000003a24 = 0x0;
    *(uint8_t*)0x600000003a23 = 0x0;
    *(uint8_t*)0x600000003a22 = 0x0;
    *(uint8_t*)0x600000003a21 = 0x0;
    *(uint128_t*)0x600000003a20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t553;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003a3f = 0x0;
    *(uint8_t*)0x600000003a3e = 0x0;
    *(uint8_t*)0x600000003a3d = 0x0;
    *(uint8_t*)0x600000003a3c = 0x0;
    *(uint8_t*)0x600000003a3b = 0x0;
    *(uint8_t*)0x600000003a3a = 0x0;
    *(uint8_t*)0x600000003a39 = 0x0;
    *(uint8_t*)0x600000003a38 = 0x0;
    *(uint8_t*)0x600000003a37 = 0x0;
    *(uint8_t*)0x600000003a36 = 0x0;
    *(uint8_t*)0x600000003a35 = 0x0;
    *(uint8_t*)0x600000003a34 = 0x0;
    *(uint8_t*)0x600000003a33 = 0x0;
    *(uint8_t*)0x600000003a32 = 0x0;
    *(uint8_t*)0x600000003a31 = 0x0;
    *(uint128_t*)0x600000003a30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003a4f = 0x0;
    *(uint8_t*)0x600000003a4e = 0x0;
    *(uint8_t*)0x600000003a4d = 0x0;
    *(uint8_t*)0x600000003a4c = 0x0;
    *(uint8_t*)0x600000003a4b = 0x0;
    *(uint8_t*)0x600000003a4a = 0x0;
    *(uint8_t*)0x600000003a49 = 0x0;
    *(uint8_t*)0x600000003a48 = 0x0;
    *(uint8_t*)0x600000003a47 = 0x0;
    *(uint8_t*)0x600000003a46 = 0x0;
    *(uint8_t*)0x600000003a45 = 0x0;
    *(uint8_t*)0x600000003a44 = 0x0;
    *(uint8_t*)0x600000003a43 = 0x0;
    *(uint8_t*)0x600000003a42 = 0x0;
    *(uint8_t*)0x600000003a41 = 0x0;
    *(uint128_t*)0x600000003a40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003a5f = 0x0;
    *(uint8_t*)0x600000003a5e = 0x0;
    *(uint8_t*)0x600000003a5d = 0x0;
    *(uint8_t*)0x600000003a5c = 0x0;
    *(uint8_t*)0x600000003a5b = 0x0;
    *(uint8_t*)0x600000003a5a = 0x0;
    *(uint8_t*)0x600000003a59 = 0x0;
    *(uint8_t*)0x600000003a58 = 0x0;
    *(uint8_t*)0x600000003a57 = 0x0;
    *(uint8_t*)0x600000003a56 = 0x0;
    *(uint8_t*)0x600000003a55 = 0x0;
    *(uint8_t*)0x600000003a54 = 0x0;
    *(uint8_t*)0x600000003a53 = 0x0;
    *(uint8_t*)0x600000003a52 = 0x0;
    *(uint8_t*)0x600000003a51 = 0x0;
    *(uint128_t*)0x600000003a50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003a6f = 0x0;
    *(uint8_t*)0x600000003a6e = 0x0;
    *(uint8_t*)0x600000003a6d = 0x0;
    *(uint8_t*)0x600000003a6c = 0x0;
    *(uint8_t*)0x600000003a6b = 0x0;
    *(uint8_t*)0x600000003a6a = 0x0;
    *(uint8_t*)0x600000003a69 = 0x0;
    *(uint8_t*)0x600000003a68 = 0x0;
    *(uint8_t*)0x600000003a67 = 0x0;
    *(uint8_t*)0x600000003a66 = 0x0;
    *(uint8_t*)0x600000003a65 = 0x0;
    *(uint8_t*)0x600000003a64 = 0x0;
    *(uint8_t*)0x600000003a63 = 0x0;
    *(uint8_t*)0x600000003a62 = 0x0;
    *(uint8_t*)0x600000003a61 = 0x0;
    *(uint128_t*)0x600000003a60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003a7f = 0x0;
    *(uint8_t*)0x600000003a7e = 0x0;
    *(uint8_t*)0x600000003a7d = 0x0;
    *(uint8_t*)0x600000003a7c = 0x0;
    *(uint8_t*)0x600000003a7b = 0x0;
    *(uint8_t*)0x600000003a7a = 0x0;
    *(uint8_t*)0x600000003a79 = 0x0;
    *(uint8_t*)0x600000003a78 = 0x0;
    *(uint8_t*)0x600000003a77 = 0x0;
    *(uint8_t*)0x600000003a76 = 0x0;
    *(uint8_t*)0x600000003a75 = 0x0;
    *(uint8_t*)0x600000003a74 = 0x0;
    *(uint8_t*)0x600000003a73 = 0x0;
    *(uint8_t*)0x600000003a72 = 0x0;
    *(uint8_t*)0x600000003a71 = 0x0;
    *(uint128_t*)0x600000003a70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003a8f = 0x0;
    *(uint8_t*)0x600000003a8e = 0x0;
    *(uint8_t*)0x600000003a8d = 0x0;
    *(uint8_t*)0x600000003a8c = 0x0;
    *(uint8_t*)0x600000003a8b = 0x0;
    *(uint8_t*)0x600000003a8a = 0x0;
    *(uint8_t*)0x600000003a89 = 0x0;
    *(uint8_t*)0x600000003a88 = 0x0;
    *(uint8_t*)0x600000003a87 = 0x0;
    *(uint8_t*)0x600000003a86 = 0x0;
    *(uint8_t*)0x600000003a85 = 0x0;
    *(uint8_t*)0x600000003a84 = 0x0;
    *(uint8_t*)0x600000003a83 = 0x0;
    *(uint8_t*)0x600000003a82 = 0x0;
    *(uint8_t*)0x600000003a81 = 0x0;
    *(uint128_t*)0x600000003a80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003a9f = 0x0;
    *(uint8_t*)0x600000003a9e = 0x0;
    *(uint8_t*)0x600000003a9d = 0x0;
    *(uint8_t*)0x600000003a9c = 0x0;
    *(uint8_t*)0x600000003a9b = 0x0;
    *(uint8_t*)0x600000003a9a = 0x0;
    *(uint8_t*)0x600000003a99 = 0x0;
    *(uint8_t*)0x600000003a98 = 0x0;
    *(uint8_t*)0x600000003a97 = 0x0;
    *(uint8_t*)0x600000003a96 = 0x0;
    *(uint8_t*)0x600000003a95 = 0x0;
    *(uint8_t*)0x600000003a94 = 0x0;
    *(uint8_t*)0x600000003a93 = 0x0;
    *(uint8_t*)0x600000003a92 = 0x0;
    *(uint8_t*)0x600000003a91 = 0x0;
    *(uint128_t*)0x600000003a90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003aaf = 0x0;
    *(uint8_t*)0x600000003aae = 0x0;
    *(uint8_t*)0x600000003aad = 0x0;
    *(uint8_t*)0x600000003aac = 0x0;
    *(uint8_t*)0x600000003aab = 0x0;
    *(uint8_t*)0x600000003aaa = 0x0;
    *(uint8_t*)0x600000003aa9 = 0x0;
    *(uint8_t*)0x600000003aa8 = 0x0;
    *(uint8_t*)0x600000003aa7 = 0x0;
    *(uint8_t*)0x600000003aa6 = 0x0;
    *(uint8_t*)0x600000003aa5 = 0x0;
    *(uint8_t*)0x600000003aa4 = 0x0;
    *(uint8_t*)0x600000003aa3 = 0x0;
    *(uint8_t*)0x600000003aa2 = 0x0;
    *(uint8_t*)0x600000003aa1 = 0x0;
    *(uint128_t*)0x600000003aa0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t556;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003abf = 0x0;
    *(uint8_t*)0x600000003abe = 0x0;
    *(uint8_t*)0x600000003abd = 0x0;
    *(uint8_t*)0x600000003abc = 0x0;
    *(uint8_t*)0x600000003abb = 0x0;
    *(uint8_t*)0x600000003aba = 0x0;
    *(uint8_t*)0x600000003ab9 = 0x0;
    *(uint8_t*)0x600000003ab8 = 0x0;
    *(uint8_t*)0x600000003ab7 = 0x0;
    *(uint8_t*)0x600000003ab6 = 0x0;
    *(uint8_t*)0x600000003ab5 = 0x0;
    *(uint8_t*)0x600000003ab4 = 0x0;
    *(uint8_t*)0x600000003ab3 = 0x0;
    *(uint8_t*)0x600000003ab2 = 0x0;
    *(uint8_t*)0x600000003ab1 = 0x0;
    *(uint128_t*)0x600000003ab0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003acf = 0x0;
    *(uint8_t*)0x600000003ace = 0x0;
    *(uint8_t*)0x600000003acd = 0x0;
    *(uint8_t*)0x600000003acc = 0x0;
    *(uint8_t*)0x600000003acb = 0x0;
    *(uint8_t*)0x600000003aca = 0x0;
    *(uint8_t*)0x600000003ac9 = 0x0;
    *(uint8_t*)0x600000003ac8 = 0x0;
    *(uint8_t*)0x600000003ac7 = 0x0;
    *(uint8_t*)0x600000003ac6 = 0x0;
    *(uint8_t*)0x600000003ac5 = 0x0;
    *(uint8_t*)0x600000003ac4 = 0x0;
    *(uint8_t*)0x600000003ac3 = 0x0;
    *(uint8_t*)0x600000003ac2 = 0x0;
    *(uint8_t*)0x600000003ac1 = 0x0;
    *(uint128_t*)0x600000003ac0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003adf = 0x0;
    *(uint8_t*)0x600000003ade = 0x0;
    *(uint8_t*)0x600000003add = 0x0;
    *(uint8_t*)0x600000003adc = 0x0;
    *(uint8_t*)0x600000003adb = 0x0;
    *(uint8_t*)0x600000003ada = 0x0;
    *(uint8_t*)0x600000003ad9 = 0x0;
    *(uint8_t*)0x600000003ad8 = 0x0;
    *(uint8_t*)0x600000003ad7 = 0x0;
    *(uint8_t*)0x600000003ad6 = 0x0;
    *(uint8_t*)0x600000003ad5 = 0x0;
    *(uint8_t*)0x600000003ad4 = 0x0;
    *(uint8_t*)0x600000003ad3 = 0x0;
    *(uint8_t*)0x600000003ad2 = 0x0;
    *(uint8_t*)0x600000003ad1 = 0x0;
    *(uint128_t*)0x600000003ad0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003aef = 0x0;
    *(uint8_t*)0x600000003aee = 0x0;
    *(uint8_t*)0x600000003aed = 0x0;
    *(uint8_t*)0x600000003aec = 0x0;
    *(uint8_t*)0x600000003aeb = 0x0;
    *(uint8_t*)0x600000003aea = 0x0;
    *(uint8_t*)0x600000003ae9 = 0x0;
    *(uint8_t*)0x600000003ae8 = 0x0;
    *(uint8_t*)0x600000003ae7 = 0x0;
    *(uint8_t*)0x600000003ae6 = 0x0;
    *(uint8_t*)0x600000003ae5 = 0x0;
    *(uint8_t*)0x600000003ae4 = 0x0;
    *(uint8_t*)0x600000003ae3 = 0x0;
    *(uint8_t*)0x600000003ae2 = 0x0;
    *(uint8_t*)0x600000003ae1 = 0x0;
    *(uint128_t*)0x600000003ae0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003aff = 0x0;
    *(uint8_t*)0x600000003afe = 0x0;
    *(uint8_t*)0x600000003afd = 0x0;
    *(uint8_t*)0x600000003afc = 0x0;
    *(uint8_t*)0x600000003afb = 0x0;
    *(uint8_t*)0x600000003afa = 0x0;
    *(uint8_t*)0x600000003af9 = 0x0;
    *(uint8_t*)0x600000003af8 = 0x0;
    *(uint8_t*)0x600000003af7 = 0x0;
    *(uint8_t*)0x600000003af6 = 0x0;
    *(uint8_t*)0x600000003af5 = 0x0;
    *(uint8_t*)0x600000003af4 = 0x0;
    *(uint8_t*)0x600000003af3 = 0x0;
    *(uint8_t*)0x600000003af2 = 0x0;
    *(uint8_t*)0x600000003af1 = 0x0;
    *(uint128_t*)0x600000003af0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003b0f = 0x0;
    *(uint8_t*)0x600000003b0e = 0x0;
    *(uint8_t*)0x600000003b0d = 0x0;
    *(uint8_t*)0x600000003b0c = 0x0;
    *(uint8_t*)0x600000003b0b = 0x0;
    *(uint8_t*)0x600000003b0a = 0x0;
    *(uint8_t*)0x600000003b09 = 0x0;
    *(uint8_t*)0x600000003b08 = 0x0;
    *(uint8_t*)0x600000003b07 = 0x0;
    *(uint8_t*)0x600000003b06 = 0x0;
    *(uint8_t*)0x600000003b05 = 0x0;
    *(uint8_t*)0x600000003b04 = 0x0;
    *(uint8_t*)0x600000003b03 = 0x0;
    *(uint8_t*)0x600000003b02 = 0x0;
    *(uint8_t*)0x600000003b01 = 0x0;
    *(uint128_t*)0x600000003b00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003b1f = 0x0;
    *(uint8_t*)0x600000003b1e = 0x0;
    *(uint8_t*)0x600000003b1d = 0x0;
    *(uint8_t*)0x600000003b1c = 0x0;
    *(uint8_t*)0x600000003b1b = 0x0;
    *(uint8_t*)0x600000003b1a = 0x0;
    *(uint8_t*)0x600000003b19 = 0x0;
    *(uint8_t*)0x600000003b18 = 0x0;
    *(uint8_t*)0x600000003b17 = 0x0;
    *(uint8_t*)0x600000003b16 = 0x0;
    *(uint8_t*)0x600000003b15 = 0x0;
    *(uint8_t*)0x600000003b14 = 0x0;
    *(uint8_t*)0x600000003b13 = 0x0;
    *(uint8_t*)0x600000003b12 = 0x0;
    *(uint8_t*)0x600000003b11 = 0x0;
    *(uint128_t*)0x600000003b10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003b2f = 0x0;
    *(uint8_t*)0x600000003b2e = 0x0;
    *(uint8_t*)0x600000003b2d = 0x0;
    *(uint8_t*)0x600000003b2c = 0x0;
    *(uint8_t*)0x600000003b2b = 0x0;
    *(uint8_t*)0x600000003b2a = 0x0;
    *(uint8_t*)0x600000003b29 = 0x0;
    *(uint8_t*)0x600000003b28 = 0x0;
    *(uint8_t*)0x600000003b27 = 0x0;
    *(uint8_t*)0x600000003b26 = 0x0;
    *(uint8_t*)0x600000003b25 = 0x0;
    *(uint8_t*)0x600000003b24 = 0x0;
    *(uint8_t*)0x600000003b23 = 0x0;
    *(uint8_t*)0x600000003b22 = 0x0;
    *(uint8_t*)0x600000003b21 = 0x0;
    *(uint128_t*)0x600000003b20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t559;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003b3f = 0x0;
    *(uint8_t*)0x600000003b3e = 0x0;
    *(uint8_t*)0x600000003b3d = 0x0;
    *(uint8_t*)0x600000003b3c = 0x0;
    *(uint8_t*)0x600000003b3b = 0x0;
    *(uint8_t*)0x600000003b3a = 0x0;
    *(uint8_t*)0x600000003b39 = 0x0;
    *(uint8_t*)0x600000003b38 = 0x0;
    *(uint8_t*)0x600000003b37 = 0x0;
    *(uint8_t*)0x600000003b36 = 0x0;
    *(uint8_t*)0x600000003b35 = 0x0;
    *(uint8_t*)0x600000003b34 = 0x0;
    *(uint8_t*)0x600000003b33 = 0x0;
    *(uint8_t*)0x600000003b32 = 0x0;
    *(uint8_t*)0x600000003b31 = 0x0;
    *(uint128_t*)0x600000003b30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003b4f = 0x0;
    *(uint8_t*)0x600000003b4e = 0x0;
    *(uint8_t*)0x600000003b4d = 0x0;
    *(uint8_t*)0x600000003b4c = 0x0;
    *(uint8_t*)0x600000003b4b = 0x0;
    *(uint8_t*)0x600000003b4a = 0x0;
    *(uint8_t*)0x600000003b49 = 0x0;
    *(uint8_t*)0x600000003b48 = 0x0;
    *(uint8_t*)0x600000003b47 = 0x0;
    *(uint8_t*)0x600000003b46 = 0x0;
    *(uint8_t*)0x600000003b45 = 0x0;
    *(uint8_t*)0x600000003b44 = 0x0;
    *(uint8_t*)0x600000003b43 = 0x0;
    *(uint8_t*)0x600000003b42 = 0x0;
    *(uint8_t*)0x600000003b41 = 0x0;
    *(uint128_t*)0x600000003b40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003b5f = 0x0;
    *(uint8_t*)0x600000003b5e = 0x0;
    *(uint8_t*)0x600000003b5d = 0x0;
    *(uint8_t*)0x600000003b5c = 0x0;
    *(uint8_t*)0x600000003b5b = 0x0;
    *(uint8_t*)0x600000003b5a = 0x0;
    *(uint8_t*)0x600000003b59 = 0x0;
    *(uint8_t*)0x600000003b58 = 0x0;
    *(uint8_t*)0x600000003b57 = 0x0;
    *(uint8_t*)0x600000003b56 = 0x0;
    *(uint8_t*)0x600000003b55 = 0x0;
    *(uint8_t*)0x600000003b54 = 0x0;
    *(uint8_t*)0x600000003b53 = 0x0;
    *(uint8_t*)0x600000003b52 = 0x0;
    *(uint8_t*)0x600000003b51 = 0x0;
    *(uint128_t*)0x600000003b50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003b6f = 0x0;
    *(uint8_t*)0x600000003b6e = 0x0;
    *(uint8_t*)0x600000003b6d = 0x0;
    *(uint8_t*)0x600000003b6c = 0x0;
    *(uint8_t*)0x600000003b6b = 0x0;
    *(uint8_t*)0x600000003b6a = 0x0;
    *(uint8_t*)0x600000003b69 = 0x0;
    *(uint8_t*)0x600000003b68 = 0x0;
    *(uint8_t*)0x600000003b67 = 0x0;
    *(uint8_t*)0x600000003b66 = 0x0;
    *(uint8_t*)0x600000003b65 = 0x0;
    *(uint8_t*)0x600000003b64 = 0x0;
    *(uint8_t*)0x600000003b63 = 0x0;
    *(uint8_t*)0x600000003b62 = 0x0;
    *(uint8_t*)0x600000003b61 = 0x0;
    *(uint128_t*)0x600000003b60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003b7f = 0x0;
    *(uint8_t*)0x600000003b7e = 0x0;
    *(uint8_t*)0x600000003b7d = 0x0;
    *(uint8_t*)0x600000003b7c = 0x0;
    *(uint8_t*)0x600000003b7b = 0x0;
    *(uint8_t*)0x600000003b7a = 0x0;
    *(uint8_t*)0x600000003b79 = 0x0;
    *(uint8_t*)0x600000003b78 = 0x0;
    *(uint8_t*)0x600000003b77 = 0x0;
    *(uint8_t*)0x600000003b76 = 0x0;
    *(uint8_t*)0x600000003b75 = 0x0;
    *(uint8_t*)0x600000003b74 = 0x0;
    *(uint8_t*)0x600000003b73 = 0x0;
    *(uint8_t*)0x600000003b72 = 0x0;
    *(uint8_t*)0x600000003b71 = 0x0;
    *(uint128_t*)0x600000003b70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003b8f = 0x0;
    *(uint8_t*)0x600000003b8e = 0x0;
    *(uint8_t*)0x600000003b8d = 0x0;
    *(uint8_t*)0x600000003b8c = 0x0;
    *(uint8_t*)0x600000003b8b = 0x0;
    *(uint8_t*)0x600000003b8a = 0x0;
    *(uint8_t*)0x600000003b89 = 0x0;
    *(uint8_t*)0x600000003b88 = 0x0;
    *(uint8_t*)0x600000003b87 = 0x0;
    *(uint8_t*)0x600000003b86 = 0x0;
    *(uint8_t*)0x600000003b85 = 0x0;
    *(uint8_t*)0x600000003b84 = 0x0;
    *(uint8_t*)0x600000003b83 = 0x0;
    *(uint8_t*)0x600000003b82 = 0x0;
    *(uint8_t*)0x600000003b81 = 0x0;
    *(uint128_t*)0x600000003b80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003b9f = 0x0;
    *(uint8_t*)0x600000003b9e = 0x0;
    *(uint8_t*)0x600000003b9d = 0x0;
    *(uint8_t*)0x600000003b9c = 0x0;
    *(uint8_t*)0x600000003b9b = 0x0;
    *(uint8_t*)0x600000003b9a = 0x0;
    *(uint8_t*)0x600000003b99 = 0x0;
    *(uint8_t*)0x600000003b98 = 0x0;
    *(uint8_t*)0x600000003b97 = 0x0;
    *(uint8_t*)0x600000003b96 = 0x0;
    *(uint8_t*)0x600000003b95 = 0x0;
    *(uint8_t*)0x600000003b94 = 0x0;
    *(uint8_t*)0x600000003b93 = 0x0;
    *(uint8_t*)0x600000003b92 = 0x0;
    *(uint8_t*)0x600000003b91 = 0x0;
    *(uint128_t*)0x600000003b90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003baf = 0x0;
    *(uint8_t*)0x600000003bae = 0x0;
    *(uint8_t*)0x600000003bad = 0x0;
    *(uint8_t*)0x600000003bac = 0x0;
    *(uint8_t*)0x600000003bab = 0x0;
    *(uint8_t*)0x600000003baa = 0x0;
    *(uint8_t*)0x600000003ba9 = 0x0;
    *(uint8_t*)0x600000003ba8 = 0x0;
    *(uint8_t*)0x600000003ba7 = 0x0;
    *(uint8_t*)0x600000003ba6 = 0x0;
    *(uint8_t*)0x600000003ba5 = 0x0;
    *(uint8_t*)0x600000003ba4 = 0x0;
    *(uint8_t*)0x600000003ba3 = 0x0;
    *(uint8_t*)0x600000003ba2 = 0x0;
    *(uint8_t*)0x600000003ba1 = 0x0;
    *(uint128_t*)0x600000003ba0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t562;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003bbf = 0x0;
    *(uint8_t*)0x600000003bbe = 0x0;
    *(uint8_t*)0x600000003bbd = 0x0;
    *(uint8_t*)0x600000003bbc = 0x0;
    *(uint8_t*)0x600000003bbb = 0x0;
    *(uint8_t*)0x600000003bba = 0x0;
    *(uint8_t*)0x600000003bb9 = 0x0;
    *(uint8_t*)0x600000003bb8 = 0x0;
    *(uint8_t*)0x600000003bb7 = 0x0;
    *(uint8_t*)0x600000003bb6 = 0x0;
    *(uint8_t*)0x600000003bb5 = 0x0;
    *(uint8_t*)0x600000003bb4 = 0x0;
    *(uint8_t*)0x600000003bb3 = 0x0;
    *(uint8_t*)0x600000003bb2 = 0x0;
    *(uint8_t*)0x600000003bb1 = 0x0;
    *(uint128_t*)0x600000003bb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003bcf = 0x0;
    *(uint8_t*)0x600000003bce = 0x0;
    *(uint8_t*)0x600000003bcd = 0x0;
    *(uint8_t*)0x600000003bcc = 0x0;
    *(uint8_t*)0x600000003bcb = 0x0;
    *(uint8_t*)0x600000003bca = 0x0;
    *(uint8_t*)0x600000003bc9 = 0x0;
    *(uint8_t*)0x600000003bc8 = 0x0;
    *(uint8_t*)0x600000003bc7 = 0x0;
    *(uint8_t*)0x600000003bc6 = 0x0;
    *(uint8_t*)0x600000003bc5 = 0x0;
    *(uint8_t*)0x600000003bc4 = 0x0;
    *(uint8_t*)0x600000003bc3 = 0x0;
    *(uint8_t*)0x600000003bc2 = 0x0;
    *(uint8_t*)0x600000003bc1 = 0x0;
    *(uint128_t*)0x600000003bc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003bdf = 0x0;
    *(uint8_t*)0x600000003bde = 0x0;
    *(uint8_t*)0x600000003bdd = 0x0;
    *(uint8_t*)0x600000003bdc = 0x0;
    *(uint8_t*)0x600000003bdb = 0x0;
    *(uint8_t*)0x600000003bda = 0x0;
    *(uint8_t*)0x600000003bd9 = 0x0;
    *(uint8_t*)0x600000003bd8 = 0x0;
    *(uint8_t*)0x600000003bd7 = 0x0;
    *(uint8_t*)0x600000003bd6 = 0x0;
    *(uint8_t*)0x600000003bd5 = 0x0;
    *(uint8_t*)0x600000003bd4 = 0x0;
    *(uint8_t*)0x600000003bd3 = 0x0;
    *(uint8_t*)0x600000003bd2 = 0x0;
    *(uint8_t*)0x600000003bd1 = 0x0;
    *(uint128_t*)0x600000003bd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003bef = 0x0;
    *(uint8_t*)0x600000003bee = 0x0;
    *(uint8_t*)0x600000003bed = 0x0;
    *(uint8_t*)0x600000003bec = 0x0;
    *(uint8_t*)0x600000003beb = 0x0;
    *(uint8_t*)0x600000003bea = 0x0;
    *(uint8_t*)0x600000003be9 = 0x0;
    *(uint8_t*)0x600000003be8 = 0x0;
    *(uint8_t*)0x600000003be7 = 0x0;
    *(uint8_t*)0x600000003be6 = 0x0;
    *(uint8_t*)0x600000003be5 = 0x0;
    *(uint8_t*)0x600000003be4 = 0x0;
    *(uint8_t*)0x600000003be3 = 0x0;
    *(uint8_t*)0x600000003be2 = 0x0;
    *(uint8_t*)0x600000003be1 = 0x0;
    *(uint128_t*)0x600000003be0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003bff = 0x0;
    *(uint8_t*)0x600000003bfe = 0x0;
    *(uint8_t*)0x600000003bfd = 0x0;
    *(uint8_t*)0x600000003bfc = 0x0;
    *(uint8_t*)0x600000003bfb = 0x0;
    *(uint8_t*)0x600000003bfa = 0x0;
    *(uint8_t*)0x600000003bf9 = 0x0;
    *(uint8_t*)0x600000003bf8 = 0x0;
    *(uint8_t*)0x600000003bf7 = 0x0;
    *(uint8_t*)0x600000003bf6 = 0x0;
    *(uint8_t*)0x600000003bf5 = 0x0;
    *(uint8_t*)0x600000003bf4 = 0x0;
    *(uint8_t*)0x600000003bf3 = 0x0;
    *(uint8_t*)0x600000003bf2 = 0x0;
    *(uint8_t*)0x600000003bf1 = 0x0;
    *(uint128_t*)0x600000003bf0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003c0f = 0x0;
    *(uint8_t*)0x600000003c0e = 0x0;
    *(uint8_t*)0x600000003c0d = 0x0;
    *(uint8_t*)0x600000003c0c = 0x0;
    *(uint8_t*)0x600000003c0b = 0x0;
    *(uint8_t*)0x600000003c0a = 0x0;
    *(uint8_t*)0x600000003c09 = 0x0;
    *(uint8_t*)0x600000003c08 = 0x0;
    *(uint8_t*)0x600000003c07 = 0x0;
    *(uint8_t*)0x600000003c06 = 0x0;
    *(uint8_t*)0x600000003c05 = 0x0;
    *(uint8_t*)0x600000003c04 = 0x0;
    *(uint8_t*)0x600000003c03 = 0x0;
    *(uint8_t*)0x600000003c02 = 0x0;
    *(uint8_t*)0x600000003c01 = 0x0;
    *(uint128_t*)0x600000003c00 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003c1f = 0x0;
    *(uint8_t*)0x600000003c1e = 0x0;
    *(uint8_t*)0x600000003c1d = 0x0;
    *(uint8_t*)0x600000003c1c = 0x0;
    *(uint8_t*)0x600000003c1b = 0x0;
    *(uint8_t*)0x600000003c1a = 0x0;
    *(uint8_t*)0x600000003c19 = 0x0;
    *(uint8_t*)0x600000003c18 = 0x0;
    *(uint8_t*)0x600000003c17 = 0x0;
    *(uint8_t*)0x600000003c16 = 0x0;
    *(uint8_t*)0x600000003c15 = 0x0;
    *(uint8_t*)0x600000003c14 = 0x0;
    *(uint8_t*)0x600000003c13 = 0x0;
    *(uint8_t*)0x600000003c12 = 0x0;
    *(uint8_t*)0x600000003c11 = 0x0;
    *(uint128_t*)0x600000003c10 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003c2f = 0x0;
    *(uint8_t*)0x600000003c2e = 0x0;
    *(uint8_t*)0x600000003c2d = 0x0;
    *(uint8_t*)0x600000003c2c = 0x0;
    *(uint8_t*)0x600000003c2b = 0x0;
    *(uint8_t*)0x600000003c2a = 0x0;
    *(uint8_t*)0x600000003c29 = 0x0;
    *(uint8_t*)0x600000003c28 = 0x0;
    *(uint8_t*)0x600000003c27 = 0x0;
    *(uint8_t*)0x600000003c26 = 0x0;
    *(uint8_t*)0x600000003c25 = 0x0;
    *(uint8_t*)0x600000003c24 = 0x0;
    *(uint8_t*)0x600000003c23 = 0x0;
    *(uint8_t*)0x600000003c22 = 0x0;
    *(uint8_t*)0x600000003c21 = 0x0;
    *(uint128_t*)0x600000003c20 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t565;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003c3f = 0x0;
    *(uint8_t*)0x600000003c3e = 0x0;
    *(uint8_t*)0x600000003c3d = 0x0;
    *(uint8_t*)0x600000003c3c = 0x0;
    *(uint8_t*)0x600000003c3b = 0x0;
    *(uint8_t*)0x600000003c3a = 0x0;
    *(uint8_t*)0x600000003c39 = 0x0;
    *(uint8_t*)0x600000003c38 = 0x0;
    *(uint8_t*)0x600000003c37 = 0x0;
    *(uint8_t*)0x600000003c36 = 0x0;
    *(uint8_t*)0x600000003c35 = 0x0;
    *(uint8_t*)0x600000003c34 = 0x0;
    *(uint8_t*)0x600000003c33 = 0x0;
    *(uint8_t*)0x600000003c32 = 0x0;
    *(uint8_t*)0x600000003c31 = 0x0;
    *(uint128_t*)0x600000003c30 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003c4f = 0x0;
    *(uint8_t*)0x600000003c4e = 0x0;
    *(uint8_t*)0x600000003c4d = 0x0;
    *(uint8_t*)0x600000003c4c = 0x0;
    *(uint8_t*)0x600000003c4b = 0x0;
    *(uint8_t*)0x600000003c4a = 0x0;
    *(uint8_t*)0x600000003c49 = 0x0;
    *(uint8_t*)0x600000003c48 = 0x0;
    *(uint8_t*)0x600000003c47 = 0x0;
    *(uint8_t*)0x600000003c46 = 0x0;
    *(uint8_t*)0x600000003c45 = 0x0;
    *(uint8_t*)0x600000003c44 = 0x0;
    *(uint8_t*)0x600000003c43 = 0x0;
    *(uint8_t*)0x600000003c42 = 0x0;
    *(uint8_t*)0x600000003c41 = 0x0;
    *(uint128_t*)0x600000003c40 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003c5f = 0x0;
    *(uint8_t*)0x600000003c5e = 0x0;
    *(uint8_t*)0x600000003c5d = 0x0;
    *(uint8_t*)0x600000003c5c = 0x0;
    *(uint8_t*)0x600000003c5b = 0x0;
    *(uint8_t*)0x600000003c5a = 0x0;
    *(uint8_t*)0x600000003c59 = 0x0;
    *(uint8_t*)0x600000003c58 = 0x0;
    *(uint8_t*)0x600000003c57 = 0x0;
    *(uint8_t*)0x600000003c56 = 0x0;
    *(uint8_t*)0x600000003c55 = 0x0;
    *(uint8_t*)0x600000003c54 = 0x0;
    *(uint8_t*)0x600000003c53 = 0x0;
    *(uint8_t*)0x600000003c52 = 0x0;
    *(uint8_t*)0x600000003c51 = 0x0;
    *(uint128_t*)0x600000003c50 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003c6f = 0x0;
    *(uint8_t*)0x600000003c6e = 0x0;
    *(uint8_t*)0x600000003c6d = 0x0;
    *(uint8_t*)0x600000003c6c = 0x0;
    *(uint8_t*)0x600000003c6b = 0x0;
    *(uint8_t*)0x600000003c6a = 0x0;
    *(uint8_t*)0x600000003c69 = 0x0;
    *(uint8_t*)0x600000003c68 = 0x0;
    *(uint8_t*)0x600000003c67 = 0x0;
    *(uint8_t*)0x600000003c66 = 0x0;
    *(uint8_t*)0x600000003c65 = 0x0;
    *(uint8_t*)0x600000003c64 = 0x0;
    *(uint8_t*)0x600000003c63 = 0x0;
    *(uint8_t*)0x600000003c62 = 0x0;
    *(uint8_t*)0x600000003c61 = 0x0;
    *(uint128_t*)0x600000003c60 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003c7f = 0x0;
    *(uint8_t*)0x600000003c7e = 0x0;
    *(uint8_t*)0x600000003c7d = 0x0;
    *(uint8_t*)0x600000003c7c = 0x0;
    *(uint8_t*)0x600000003c7b = 0x0;
    *(uint8_t*)0x600000003c7a = 0x0;
    *(uint8_t*)0x600000003c79 = 0x0;
    *(uint8_t*)0x600000003c78 = 0x0;
    *(uint8_t*)0x600000003c77 = 0x0;
    *(uint8_t*)0x600000003c76 = 0x0;
    *(uint8_t*)0x600000003c75 = 0x0;
    *(uint8_t*)0x600000003c74 = 0x0;
    *(uint8_t*)0x600000003c73 = 0x0;
    *(uint8_t*)0x600000003c72 = 0x0;
    *(uint8_t*)0x600000003c71 = 0x0;
    *(uint128_t*)0x600000003c70 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003c8f = 0x0;
    *(uint8_t*)0x600000003c8e = 0x0;
    *(uint8_t*)0x600000003c8d = 0x0;
    *(uint8_t*)0x600000003c8c = 0x0;
    *(uint8_t*)0x600000003c8b = 0x0;
    *(uint8_t*)0x600000003c8a = 0x0;
    *(uint8_t*)0x600000003c89 = 0x0;
    *(uint8_t*)0x600000003c88 = 0x0;
    *(uint8_t*)0x600000003c87 = 0x0;
    *(uint8_t*)0x600000003c86 = 0x0;
    *(uint8_t*)0x600000003c85 = 0x0;
    *(uint8_t*)0x600000003c84 = 0x0;
    *(uint8_t*)0x600000003c83 = 0x0;
    *(uint8_t*)0x600000003c82 = 0x0;
    *(uint8_t*)0x600000003c81 = 0x0;
    *(uint128_t*)0x600000003c80 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003c9f = 0x0;
    *(uint8_t*)0x600000003c9e = 0x0;
    *(uint8_t*)0x600000003c9d = 0x0;
    *(uint8_t*)0x600000003c9c = 0x0;
    *(uint8_t*)0x600000003c9b = 0x0;
    *(uint8_t*)0x600000003c9a = 0x0;
    *(uint8_t*)0x600000003c99 = 0x0;
    *(uint8_t*)0x600000003c98 = 0x0;
    *(uint8_t*)0x600000003c97 = 0x0;
    *(uint8_t*)0x600000003c96 = 0x0;
    *(uint8_t*)0x600000003c95 = 0x0;
    *(uint8_t*)0x600000003c94 = 0x0;
    *(uint8_t*)0x600000003c93 = 0x0;
    *(uint8_t*)0x600000003c92 = 0x0;
    *(uint8_t*)0x600000003c91 = 0x0;
    *(uint128_t*)0x600000003c90 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003caf = 0x0;
    *(uint8_t*)0x600000003cae = 0x0;
    *(uint8_t*)0x600000003cad = 0x0;
    *(uint8_t*)0x600000003cac = 0x0;
    *(uint8_t*)0x600000003cab = 0x0;
    *(uint8_t*)0x600000003caa = 0x0;
    *(uint8_t*)0x600000003ca9 = 0x0;
    *(uint8_t*)0x600000003ca8 = 0x0;
    *(uint8_t*)0x600000003ca7 = 0x0;
    *(uint8_t*)0x600000003ca6 = 0x0;
    *(uint8_t*)0x600000003ca5 = 0x0;
    *(uint8_t*)0x600000003ca4 = 0x0;
    *(uint8_t*)0x600000003ca3 = 0x0;
    *(uint8_t*)0x600000003ca2 = 0x0;
    *(uint8_t*)0x600000003ca1 = 0x0;
    *(uint128_t*)0x600000003ca0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t1019;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003cbf = 0x0;
    *(uint8_t*)0x600000003cbe = 0x0;
    *(uint8_t*)0x600000003cbd = 0x0;
    *(uint8_t*)0x600000003cbc = 0x0;
    *(uint8_t*)0x600000003cbb = 0x0;
    *(uint8_t*)0x600000003cba = 0x0;
    *(uint8_t*)0x600000003cb9 = 0x0;
    *(uint8_t*)0x600000003cb8 = 0x0;
    *(uint8_t*)0x600000003cb7 = 0x0;
    *(uint8_t*)0x600000003cb6 = 0x0;
    *(uint8_t*)0x600000003cb5 = 0x0;
    *(uint8_t*)0x600000003cb4 = 0x0;
    *(uint8_t*)0x600000003cb3 = 0x0;
    *(uint8_t*)0x600000003cb2 = 0x0;
    *(uint8_t*)0x600000003cb1 = 0x0;
    *(uint128_t*)0x600000003cb0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003ccf = 0x0;
    *(uint8_t*)0x600000003cce = 0x0;
    *(uint8_t*)0x600000003ccd = 0x0;
    *(uint8_t*)0x600000003ccc = 0x0;
    *(uint8_t*)0x600000003ccb = 0x0;
    *(uint8_t*)0x600000003cca = 0x0;
    *(uint8_t*)0x600000003cc9 = 0x0;
    *(uint8_t*)0x600000003cc8 = 0x0;
    *(uint8_t*)0x600000003cc7 = 0x0;
    *(uint8_t*)0x600000003cc6 = 0x0;
    *(uint8_t*)0x600000003cc5 = 0x0;
    *(uint8_t*)0x600000003cc4 = 0x0;
    *(uint8_t*)0x600000003cc3 = 0x0;
    *(uint8_t*)0x600000003cc2 = 0x0;
    *(uint8_t*)0x600000003cc1 = 0x0;
    *(uint128_t*)0x600000003cc0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003cdf = 0x0;
    *(uint8_t*)0x600000003cde = 0x0;
    *(uint8_t*)0x600000003cdd = 0x0;
    *(uint8_t*)0x600000003cdc = 0x0;
    *(uint8_t*)0x600000003cdb = 0x0;
    *(uint8_t*)0x600000003cda = 0x0;
    *(uint8_t*)0x600000003cd9 = 0x0;
    *(uint8_t*)0x600000003cd8 = 0x0;
    *(uint8_t*)0x600000003cd7 = 0x0;
    *(uint8_t*)0x600000003cd6 = 0x0;
    *(uint8_t*)0x600000003cd5 = 0x0;
    *(uint8_t*)0x600000003cd4 = 0x0;
    *(uint8_t*)0x600000003cd3 = 0x0;
    *(uint8_t*)0x600000003cd2 = 0x0;
    *(uint8_t*)0x600000003cd1 = 0x0;
    *(uint128_t*)0x600000003cd0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003cef = 0x0;
    *(uint8_t*)0x600000003cee = 0x0;
    *(uint8_t*)0x600000003ced = 0x0;
    *(uint8_t*)0x600000003cec = 0x0;
    *(uint8_t*)0x600000003ceb = 0x0;
    *(uint8_t*)0x600000003cea = 0x0;
    *(uint8_t*)0x600000003ce9 = 0x0;
    *(uint8_t*)0x600000003ce8 = 0x0;
    *(uint8_t*)0x600000003ce7 = 0x0;
    *(uint8_t*)0x600000003ce6 = 0x0;
    *(uint8_t*)0x600000003ce5 = 0x0;
    *(uint8_t*)0x600000003ce4 = 0x0;
    *(uint8_t*)0x600000003ce3 = 0x0;
    *(uint8_t*)0x600000003ce2 = 0x0;
    *(uint8_t*)0x600000003ce1 = 0x0;
    *(uint128_t*)0x600000003ce0 = 0x0;
```
