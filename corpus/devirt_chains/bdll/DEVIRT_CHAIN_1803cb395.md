# Devirtualized pseudocode — chain bdll_1803cb395

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb395` |
| seed | `0x99f7f2cdf023b13f` |
| insns_emulated | `4000` |
| expected_insns | `806` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180292404` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2440 |
| raw mem_writes | 20711 |
| stmts after lifting | 23151 |
| constant-only writes before fold | 21501 |
| constant-only writes after fold  | 21501 |
| byte-stores coalesced | 1286 |
| stmts killed by DCE | 1968 |
| CSE duplicate RHS avoided | 149 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fef38
   rcx = 0x7fff00203540
   rdx = 0x31318a4ff7065748
   r12 = 0xa9898c527fb8308a
   r13 = 0x0
   rsp = 0x7fff001feea8
   rip = 0x180292409
```

## CSE common sub-expressions

```
    t1 = (v2925 * v2796)
    t2 = (v3006 * v2978)
    t3 = (v3014 ^ v3012)
    t4 = (v3016 * v3012)
    t5 = (v3027 >> 0x3c)
    t6 = (v3036 >> 0x20)
    t7 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
    t8 = (v3045 ^ v3023)
    t9 = (v3052 * v3012)
   t10 = (v3065 ^ v3063)
   t11 = (v3067 * v3063)
   t12 = (v3078 >> 0x3c)
   t13 = (v3087 >> 0x20)
   t14 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t15 = (v3096 ^ v3074)
   t16 = (v3103 * v3063)
   t17 = (v3110 ^ v3059)
   t18 = (v3121 ^ v3114)
   t19 = (v3132 ^ v3130)
   t20 = (v3145 * v3130)
   t21 = (v3156 >> 0x3c)
   t22 = (v3165 >> 0x20)
   t23 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t24 = (v3174 ^ v3152)
   t25 = (v3181 * v3130)
   t26 = (v3188 ^ v3059)
   t27 = (v3210 ^ v3192)
   t28 = (v3212 | v3123)
   t29 = concat(0x0, ((v3231 == 1) ? 0x1 : 0x0))
   t30 = (v3237 ^ v3235)
   t31 = (v3239 * v3235)
   t32 = (v3250 >> 0x3c)
   t33 = (v3259 >> 0x20)
   t34 = (v3261 >> (zext<64>(extract<7:0>(v3252)) & 0x3f))
   t35 = (v3268 ^ v3246)
   t36 = (v3275 * v3235)
   t37 = (v3282 ^ v3059)
   t38 = concat(0x0, ((v3301 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3307)
   t40 = (v3328 ^ v3326)
   t41 = (v3330 * v3326)
   t42 = (v3341 >> 0x3c)
   t43 = (v3350 >> 0x20)
   t44 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t45 = (v3368 ^ v3366)
   t46 = (v3370 * v3366)
   t47 = (v3381 >> 0x3c)
   t48 = (v3390 >> 0x20)
   t49 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t50 = (v3359 ^ v3337)
   t51 = (v3406 * v3326)
   t52 = (v3399 ^ v3377)
   t53 = (v3417 * v3366)
   t54 = (v3413 ^ v3424)
   t55 = (v3435 ^ v3428)
   t56 = (v3446 ^ v3444)
   t57 = (v3448 * v3444)
   t58 = (v3459 >> 0x3c)
   t59 = (v3468 >> 0x20)
   t60 = (v3470 >> (zext<64>(extract<7:0>(v3461)) & 0x3f))
   t61 = (v3477 ^ v3455)
   t62 = (v3484 * v3444)
   t63 = (v3491 ^ v3424)
   t64 = (v3515 ^ v3495)
   t65 = (v3517 | v3437)
   t66 = concat(extract<63:8>(v3455), ((v3542 == 1) ? 0x1 : 0x0))
   t67 = (v3548 ^ v3546)
   t68 = (v3550 * v3546)
   t69 = (v3561 >> 0x3c)
   t70 = (v3570 >> 0x20)
   t71 = (v3572 >> (zext<64>(extract<7:0>(v3563)) & 0x3f))
   t72 = (v3579 ^ v3557)
   t73 = (v3586 * v3546)
   t74 = concat(extract<63:8>(v3455), 0x0)
   t75 = (v3593 ^ v3502)
   t76 = concat(0x0, ((v3619 == 1) ? 0x1 : 0x0))
   t77 = (v3708 - v3706)
   t78 = (v3718 - v3699)
   t79 = (v3728 + v3720)
   t80 = (v3753 * v3308)
   t81 = (v3755 + v2234)
   t82 = concat(extract<63:8>(v3738), 0x0)
   t83 = (v3699 + v3706)
   t84 = zext<?>(v3843)
   t85 = zext<?>(v3846)
   t86 = zext<?>(v3854)
   t87 = zext<?>(v3857)
   t88 = (v2796 >> 0x1a)
   t89 = zext<?>(v3883)
   t90 = zext<?>(v3886)
   t91 = zext<?>(v3902)
   t92 = zext<?>(v4041)
   t93 = (v3903 << 0x1a)
   t94 = (v3858 | v4049)
   t95 = (v3841 >> 0x34)
   t96 = concat(extract<63:16>(v4063), (extract<15:0>(v4063) + zext<?>(v4072)))
   t97 = (v4090 & v4056)
   t98 = zext<?>(v4100)
   t99 = (v4101 << 0x34)
  t100 = (v4092 - v4110)
  t101 = (v4112 + v4103)
  t102 = (v3710 - v4159)
  t103 = (v4174 + v4166)
  t104 = (v4233 - v3706)
  t105 = (v4243 + v4190)
  t106 = (v4251 - v4159)
  t107 = (v4275 + v4267)
  t108 = (v4159 + v3706)
  t109 = (v4382 - v3706)
  t110 = (v4403 + v3706)
  t111 = (v4417 ^ v4415)
  t112 = (v4419 * v4415)
  t113 = (v4430 >> 0x3c)
  t114 = (v4439 >> 0x20)
  t115 = (v4441 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
  t116 = (v4448 ^ v4426)
  t117 = (v4468 * v4415)
  t118 = (v4475 ^ v3059)
  t119 = (v4526 + v4479)
  t120 = (v4528 * v3308)
  t121 = (v4720 - v4707)
  t122 = (v4730 + v4707)
  t123 = (v4951 - v4943)
  t124 = (v4961 + v4953)
  t125 = (v4998 ^ v4994)
  t126 = (v5000 * v4994)
  t127 = (v5011 >> 0x3c)
  t128 = (v5020 >> 0x20)
  t129 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t130 = (v5029 ^ v5007)
  t131 = (v5045 ^ v5043)
  t132 = (v5047 * v5043)
  t133 = (v5058 >> 0x3c)
  t134 = (v5067 >> 0x20)
  t135 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
  t136 = (v5036 * v4994)
  t137 = (v5076 ^ v5054)
  t138 = (v5087 * v5043)
  t139 = (v5094 ^ v5083)
  t140 = (v5107 ^ v5105)
  t141 = (v5109 * v5105)
  t142 = (v5120 >> 0x3c)
  t143 = (v5129 >> 0x20)
  t144 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t145 = (v5145 ^ v5098)
  t146 = (v5138 ^ v5116)
  t147 = (v5154 * v5105)
  t148 = (v5161 ^ v5083)
  t149 = (v5172 ^ v5165)
  t150 = (v5174 | v5147)
  t151 = (v5190 ^ v5188)
  t152 = (v5192 * v5188)
  t153 = (v5203 >> 0x3c)
  t154 = (v5212 >> 0x20)
  t155 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
  t156 = (v5221 ^ v5199)
  t157 = (v5228 * v5188)
  t158 = (v5235 ^ v5083)
  t159 = (v5246 ^ v5239)
  t160 = (v5279 - v4986)
  t161 = (v5248 | v5181)
  t162 = concat(0x0, ((v5300 == 1) ? 0x1 : 0x0))
  t163 = (v5438 ^ v5444)
  t164 = (v5446 * v5444)
  t165 = (v5457 >> 0x3c)
  t166 = (v5466 >> 0x20)
  t167 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
  t168 = (v5475 ^ v5453)
  t169 = (v5482 * v5444)
  t170 = (v5489 ^ v5083)
  t171 = (v5493 - v4986)
  t172 = (v5518 ^ v5516)
  t173 = (v5520 * v5516)
  t174 = (v5531 >> 0x3c)
  t175 = (v5540 >> 0x20)
  t176 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t177 = (v5556 + v5508)
  t178 = (v5549 ^ v5527)
  t179 = (v5566 * v5516)
  t180 = (v5573 ^ v3424)
  t181 = (v5611 - v4986)
  t182 = (v5637 - v5603)
  t183 = (v5670 + v5662)
  t184 = (v5603 + v3922)
  t185 = (v5696 + v5688)
  t186 = (v5742 ^ v3974)
  t187 = (v5768 - v5750)
  t188 = concat(extract<63:8>(v5527), 0x1)
  t189 = concat(extract<63:8>(v5527), 0x0)
  t190 = (v5836 * v5766)
  t191 = (v5838 - v5750)
  t192 = (v6104 * v6100)
  t193 = (v6124 * v6102)
  t194 = (v6131 - v6120)
  t195 = (v6149 * v6135)
  t196 = (v6155 + v6120)
  t197 = (v6151 - v6120)
  t198 = (v6279 * v6273)
  t199 = (v6281 + v2932)
  t200 = (v6271 * v6277)
  t201 = (v6273 * v6305)
  t202 = (v6307 + v6297)
  t203 = (v6408 | v6406)
  t204 = (v6417 * v6410)
  t205 = (v6423 + v6419)
  t206 = (v6425 * v4013)
  t207 = (v6520 + v6512)
  t208 = (v6579 * v6406)
  t209 = (v6585 + v6581)
  t210 = (v6581 - v6595)
  t211 = (v6607 + v6599)
  t212 = (v6629 + v6621)
  t213 = (v6651 + v6643)
  t214 = (v6673 + v6665)
  t215 = (v6695 + v6687)
  t216 = (v6595 + v3759)
  t217 = (v6757 + v6749)
  t218 = (v6759 + v5712)
  t219 = (v6807 * v6996)
  t220 = (v7002 >> 0x20)
  t221 = (v7011 >> 0x3c)
  t222 = (v7004 >> (zext<64>(extract<7:0>(v7013)) & 0x3f))
  t223 = (v7020 ^ v6998)
  t224 = (v7031 * v6996)
  t225 = (v7038 ^ v6983)
  t226 = -(v6817)
  t227 = (v7059 * v7042)
  t228 = (v7065 ^ v7061)
  t229 = (v7105 * v7042)
  t230 = (v7111 ^ v7107)
  t231 = (v7120 * v7042)
  t232 = (v7126 ^ v7122)
  t233 = (v7146 * v7042)
  t234 = (v7152 ^ v7148)
  t235 = (v7161 * v7042)
  t236 = (v7167 ^ v7163)
  t237 = (v7187 * v7042)
  t238 = (v7193 ^ v6983)
  t239 = (v7195 ^ v7189)
  t240 = (v7209 * v7042)
  t241 = (v7215 ^ v7211)
  t242 = (v7235 * v7042)
  t243 = (v7241 ^ v7237)
  t244 = (v7250 * v7042)
  t245 = (v7256 ^ v7252)
  t246 = (v7276 * v7042)
  t247 = (v7282 - v7278)
  t248 = (v7303 - v7278)
  t249 = (v7324 - v7278)
  t250 = (v7345 - v7278)
  t251 = (v7366 - v7278)
  t252 = (v7387 * v7042)
  t253 = (v7393 - v7389)
  t254 = (v7414 - v7389)
  t255 = zext<?>(v7437)
  t256 = zext<?>(v7440)
  t257 = (v7202 >> 0x12)
  t258 = zext<?>(v7536)
  t259 = (v7534 >> (zext<64>(extract<7:0>(v7154)) & 0x3f))
  t260 = (v7051 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
  t261 = (v7568 * v7570)
  t262 = (v7576 ^ v7572)
  t263 = (v7585 * v7570)
  t264 = (v6983 ^ v7591)
  t265 = (v7593 ^ v7587)
  t266 = (v7607 & v7600)
  t267 = (v7600 >> 0x3a)
  t268 = (v7566 * v7570)
  t269 = (v7649 - v7645)
  t270 = (v7578 + v7559)
  t271 = (v7559 - v7578)
  t272 = (v7691 << 0x5)
  t273 = (v7693 + v7477)
  t274 = (v7708 << 0x5)
  t275 = (v7721 + v7723)
  t276 = (((v7763 | v7767) == 1) ? v7719 : v7759)
  t277 = (v7721 - v7828)
  t278 = (v7723 + v7828)
  t279 = (v7844 + 0x80)
  t280 = (v7852 - 0x80)
  t281 = (v8046 + 0x80)
  t282 = (v8054 - 0x80)
  t283 = (v8247 + 0x80)
  t284 = (v8255 - 0x80)
  t285 = (v8448 + 0x80)
  t286 = (v8456 - 0x80)
  t287 = (v8649 + 0x80)
  t288 = (v8657 - 0x80)
  t289 = (v8850 + 0x80)
  t290 = (v8858 - 0x80)
  t291 = (v9051 + 0x80)
  t292 = (v9059 - 0x80)
  t293 = (v9252 + 0x80)
  t294 = (v9260 - 0x80)
  t295 = (v9453 + 0x80)
  t296 = (v9461 - 0x80)
  t297 = (v9654 + 0x80)
  t298 = (v9662 - 0x80)
  t299 = (v9855 + 0x80)
  t300 = (v9863 - 0x80)
  t301 = (v10056 + 0x80)
  t302 = (v10064 - 0x80)
  t303 = (v10257 + 0x80)
  t304 = (v10265 - 0x80)
  t305 = (v10458 + 0x80)
  t306 = (v10466 - 0x80)
  t307 = (v10659 + 0x80)
  t308 = (v10667 - 0x80)
  t309 = (v10860 + 0x80)
  t310 = (v10868 - 0x80)
  t311 = (v11061 + 0x80)
  t312 = (v11069 - 0x80)
  t313 = (v11262 + 0x80)
  t314 = (v11270 - 0x80)
  t315 = (v11463 + 0x80)
  t316 = (v11471 - 0x80)
  t317 = (v11664 + 0x80)
  t318 = (v11672 - 0x80)
  t319 = (v11865 + 0x80)
  t320 = (v11873 - 0x80)
  t321 = (v12066 + 0x80)
  t322 = (v12074 - 0x80)
  t323 = (v12267 + 0x80)
  t324 = (v12275 - 0x80)
  t325 = (v12468 + 0x80)
  t326 = (v12476 - 0x80)
  t327 = (v12669 + 0x80)
  t328 = (v12677 - 0x80)
  t329 = (v12870 + 0x80)
  t330 = (v12878 - 0x80)
  t331 = (v13071 + 0x80)
  t332 = (v13079 - 0x80)
  t333 = (v13272 + 0x80)
  t334 = (v13280 - 0x80)
  t335 = (v13473 + 0x80)
  t336 = (v13481 - 0x80)
  t337 = (v13674 + 0x80)
  t338 = (v13682 - 0x80)
  t339 = (v13875 + 0x80)
  t340 = (v13883 - 0x80)
  t341 = (v14076 + 0x80)
  t342 = (v14084 - 0x80)
  t343 = (v14277 + 0x80)
  t344 = (v14285 - 0x80)
  t345 = (v14478 + 0x80)
  t346 = (v14486 - 0x80)
  t347 = (v14679 + 0x80)
  t348 = (v14687 - 0x80)
  t349 = (v14880 + 0x80)
  t350 = (v14888 - 0x80)
  t351 = (v15081 + 0x80)
  t352 = (v15089 - 0x80)
  t353 = (v15282 + 0x80)
  t354 = (v15290 - 0x80)
  t355 = (v15483 + 0x80)
  t356 = (v15491 - 0x80)
  t357 = (v15684 + 0x80)
  t358 = (v15692 - 0x80)
  t359 = (v15885 + 0x80)
  t360 = (v15893 - 0x80)
  t361 = (v16086 + 0x80)
  t362 = (v16094 - 0x80)
  t363 = (v16287 + 0x80)
  t364 = (v16295 - 0x80)
  t365 = (v16488 + 0x80)
  t366 = (v16496 - 0x80)
  t367 = (v16689 + 0x80)
  t368 = (v16697 - 0x80)
  t369 = (v16890 + 0x80)
  t370 = (v16898 - 0x80)
  t371 = (v17091 + 0x80)
  t372 = (v17099 - 0x80)
  t373 = (v17292 + 0x80)
  t374 = (v17300 - 0x80)
  t375 = (v17493 + 0x80)
  t376 = (v17501 - 0x80)
  t377 = (v17694 + 0x80)
  t378 = (v17702 - 0x80)
  t379 = (v17895 + 0x80)
  t380 = (v17903 - 0x80)
  t381 = (v18096 + 0x80)
  t382 = (v18104 - 0x80)
  t383 = (v18297 + 0x80)
  t384 = (v18305 - 0x80)
  t385 = (v18498 + 0x80)
  t386 = (v18506 - 0x80)
  t387 = (v18699 + 0x80)
  t388 = (v18707 - 0x80)
  t389 = (v18900 + 0x80)
  t390 = (v18908 - 0x80)
  t391 = (v19101 + 0x80)
  t392 = (v19109 - 0x80)
  t393 = (v19302 + 0x80)
  t394 = (v19310 - 0x80)
  t395 = (v19503 + 0x80)
  t396 = (v19511 - 0x80)
  t397 = (v19704 + 0x80)
  t398 = (v19712 - 0x80)
  t399 = (v19905 + 0x80)
  t400 = (v19913 - 0x80)
  t401 = (v20106 + 0x80)
  t402 = (v20114 - 0x80)
  t403 = (v20307 + 0x80)
  t404 = (v20315 - 0x80)
  t405 = (v20508 + 0x80)
  t406 = (v20516 - 0x80)
  t407 = (v20709 + 0x80)
  t408 = (v20717 - 0x80)
  t409 = (v20910 + 0x80)
  t410 = (v20918 - 0x80)
  t411 = (v21111 + 0x80)
  t412 = (v21119 - 0x80)
  t413 = (v21312 + 0x80)
  t414 = (v21320 - 0x80)
  t415 = (v21513 + 0x80)
  t416 = (v21521 - 0x80)
  t417 = (v21714 + 0x80)
  t418 = (v21722 - 0x80)
  t419 = (v21915 + 0x80)
  t420 = (v21923 - 0x80)
  t421 = (v22116 + 0x80)
  t422 = (v22124 - 0x80)
  t423 = (v22317 + 0x80)
  t424 = (v22325 - 0x80)
  t425 = (v22518 + 0x80)
  t426 = (v22526 - 0x80)
  t427 = (v22719 + 0x80)
  t428 = (v22727 - 0x80)
  t429 = (v22920 + 0x80)
  t430 = (v22928 - 0x80)
  t431 = (v23121 + 0x80)
  t432 = (v23129 - 0x80)
  t433 = (v23322 + 0x80)
  t434 = (v23330 - 0x80)
  t435 = (v23523 + 0x80)
  t436 = (v23531 - 0x80)
  t437 = (v23724 + 0x80)
  t438 = (v23732 - 0x80)
  t439 = (v23925 + 0x80)
  t440 = (v23933 - 0x80)
  t441 = (v24126 + 0x80)
  t442 = (v24134 - 0x80)
  t443 = (v24327 + 0x80)
  t444 = (v24335 - 0x80)
  t445 = (v24528 + 0x80)
  t446 = (v24536 - 0x80)
  t447 = (v24729 + 0x80)
  t448 = (v24737 - 0x80)
  t449 = (v24930 + 0x80)
  t450 = (v24938 - 0x80)
  t451 = (v25131 + 0x80)
  t452 = (v25139 - 0x80)
  t453 = (v25332 + 0x80)
  t454 = (v25340 - 0x80)
  t455 = (v25533 + 0x80)
  t456 = (v25541 - 0x80)
  t457 = (v25734 + 0x80)
  t458 = (v25742 - 0x80)
  t459 = (v25935 + 0x80)
  t460 = (v25943 - 0x80)
  t461 = (v26136 + 0x80)
  t462 = (v26144 - 0x80)
  t463 = (v26337 + 0x80)
  t464 = (v26345 - 0x80)
  t465 = (v26538 + 0x80)
  t466 = (v26546 - 0x80)
  t467 = (v26739 + 0x80)
  t468 = (v26747 - 0x80)
  t469 = (v26940 + 0x80)
  t470 = (v26948 - 0x80)
  t471 = (v27141 + 0x80)
  t472 = (v27149 - 0x80)
  t473 = (v27342 + 0x80)
  t474 = (v27350 - 0x80)
  t475 = (v27543 + 0x80)
  t476 = (v27551 - 0x80)
  t477 = (v27744 + 0x80)
  t478 = (v27752 - 0x80)
  t479 = (v27945 + 0x80)
  t480 = (v27953 - 0x80)
  t481 = (v28146 + 0x80)
  t482 = (v28154 - 0x80)
  t483 = (v28347 + 0x80)
  t484 = (v28355 - 0x80)
  t485 = (v28548 + 0x80)
  t486 = (v28556 - 0x80)
  t487 = (v28749 + 0x80)
  t488 = (v28757 - 0x80)
  t489 = (v28950 + 0x80)
  t490 = (v28958 - 0x80)
  t491 = (v29151 + 0x80)
  t492 = (v29159 - 0x80)
  t493 = (v29352 + 0x80)
  t494 = (v29360 - 0x80)
  t495 = (v29553 + 0x80)
  t496 = (v29561 - 0x80)
  t497 = (v29754 + 0x80)
  t498 = (v29762 - 0x80)
  t499 = (v29955 + 0x80)
  t500 = (v29963 - 0x80)
  t501 = (v30156 + 0x80)
  t502 = (v30164 - 0x80)
  t503 = (v30357 + 0x80)
  t504 = (v30365 - 0x80)
  t505 = (v30558 + 0x80)
  t506 = (v30566 - 0x80)
  t507 = (v30759 + 0x80)
  t508 = (v30767 - 0x80)
  t509 = (v30960 + 0x80)
  t510 = (v30968 - 0x80)
  t511 = (v31161 + 0x80)
  t512 = (v31169 - 0x80)
  t513 = (v31362 + 0x80)
  t514 = (v31370 - 0x80)
  t515 = (v31563 + 0x80)
  t516 = (v31571 - 0x80)
  t517 = (v31764 + 0x80)
  t518 = (v31772 - 0x80)
  t519 = (v31965 + 0x80)
  t520 = (v31973 - 0x80)
  t521 = (v32166 + 0x80)
  t522 = (v32174 - 0x80)
  t523 = (v32367 + 0x80)
  t524 = (v32375 - 0x80)
  t525 = (v32568 + 0x80)
  t526 = (v32576 - 0x80)
  t527 = (v32769 + 0x80)
  t528 = (v32777 - 0x80)
  t529 = (v32970 + 0x80)
  t530 = (v32978 - 0x80)
  t531 = (v33171 + 0x80)
  t532 = (v33179 - 0x80)
  t533 = (v33372 + 0x80)
  t534 = (v33380 - 0x80)
  t535 = (v33573 + 0x80)
  t536 = (v33581 - 0x80)
  t537 = (v33774 + 0x80)
  t538 = (v33782 - 0x80)
  t539 = (v33975 + 0x80)
  t540 = (v33983 - 0x80)
  t541 = (v34176 + 0x80)
  t542 = (v34184 - 0x80)
  t543 = (v34377 + 0x80)
  t544 = (v34385 - 0x80)
  t545 = (v34578 + 0x80)
  t546 = (v34586 - 0x80)
  t547 = (v34779 + 0x80)
  t548 = (v34787 - 0x80)
  t549 = (v34980 + 0x80)
  t550 = (v34988 - 0x80)
  t551 = (v35181 + 0x80)
  t552 = (v35189 - 0x80)
  t553 = (v35382 + 0x80)
  t554 = (v35390 - 0x80)
  t555 = (v35583 + 0x80)
  t556 = (v35591 - 0x80)
  t557 = (v35784 + 0x80)
  t558 = (v35792 - 0x80)
  t559 = extract<63:56>(v2059)
  t560 = extract<55:48>(v2059)
  t561 = extract<47:40>(v2059)
  t562 = extract<39:32>(v2059)
  t563 = extract<31:24>(v2059)
  t564 = extract<23:16>(v2059)
  t565 = extract<15:8>(v2059)
  t566 = extract<63:56>(v2050)
  t567 = extract<55:48>(v2050)
  t568 = extract<47:40>(v2050)
  t569 = extract<39:32>(v2050)
  t570 = extract<31:24>(v2050)
  t571 = extract<23:16>(v2050)
  t572 = extract<15:8>(v2050)
  t573 = extract<63:56>(v2056)
  t574 = extract<55:48>(v2056)
  t575 = extract<47:40>(v2056)
  t576 = extract<39:32>(v2056)
  t577 = extract<31:24>(v2056)
  t578 = extract<23:16>(v2056)
  t579 = extract<15:8>(v2056)
  t580 = extract<63:56>(v2048)
  t581 = extract<55:48>(v2048)
  t582 = extract<47:40>(v2048)
  t583 = extract<39:32>(v2048)
  t584 = extract<31:24>(v2048)
  t585 = extract<23:16>(v2048)
  t586 = extract<15:8>(v2048)
  t587 = extract<63:56>(v2049)
  t588 = extract<55:48>(v2049)
  t589 = extract<47:40>(v2049)
  t590 = extract<39:32>(v2049)
  t591 = extract<31:24>(v2049)
  t592 = extract<23:16>(v2049)
  t593 = extract<15:8>(v2049)
  t594 = extract<63:56>(v2055)
  t595 = extract<55:48>(v2055)
  t596 = extract<47:40>(v2055)
  t597 = extract<39:32>(v2055)
  t598 = extract<31:24>(v2055)
  t599 = extract<23:16>(v2055)
  t600 = extract<15:8>(v2055)
  t601 = extract<63:56>(v2054)
  t602 = extract<55:48>(v2054)
  t603 = extract<47:40>(v2054)
  t604 = extract<39:32>(v2054)
  t605 = extract<31:24>(v2054)
  t606 = extract<23:16>(v2054)
  t607 = extract<15:8>(v2054)
  t608 = extract<63:56>(v2051)
  t609 = extract<55:48>(v2051)
  t610 = extract<47:40>(v2051)
  t611 = extract<39:32>(v2051)
  t612 = extract<31:24>(v2051)
  t613 = extract<23:16>(v2051)
  t614 = extract<15:8>(v2051)
  t615 = extract<63:56>(v2247)
  t616 = extract<55:48>(v2247)
  t617 = extract<47:40>(v2247)
  t618 = extract<39:32>(v2247)
  t619 = extract<31:24>(v2247)
  t620 = extract<23:16>(v2247)
  t621 = extract<15:8>(v2247)
  t622 = extract<63:56>(v2058)
  t623 = extract<55:48>(v2058)
  t624 = extract<47:40>(v2058)
  t625 = extract<39:32>(v2058)
  t626 = extract<31:24>(v2058)
  t627 = extract<23:16>(v2058)
  t628 = extract<15:8>(v2058)
  t629 = extract<63:56>(v2053)
  t630 = extract<55:48>(v2053)
  t631 = extract<47:40>(v2053)
  t632 = extract<39:32>(v2053)
  t633 = extract<31:24>(v2053)
  t634 = extract<23:16>(v2053)
  t635 = extract<15:8>(v2053)
  t636 = extract<63:56>(v2057)
  t637 = extract<55:48>(v2057)
  t638 = extract<47:40>(v2057)
  t639 = extract<39:32>(v2057)
  t640 = extract<31:24>(v2057)
  t641 = extract<23:16>(v2057)
  t642 = extract<15:8>(v2057)
  t643 = extract<63:56>(v2932)
  t644 = extract<55:48>(v2932)
  t645 = extract<47:40>(v2932)
  t646 = extract<39:32>(v2932)
  t647 = extract<31:24>(v2932)
  t648 = extract<23:16>(v2932)
  t649 = extract<15:8>(v2932)
  t650 = extract<63:56>(v2978)
  t651 = extract<55:48>(v2978)
  t652 = extract<47:40>(v2978)
  t653 = extract<39:32>(v2978)
  t654 = extract<31:24>(v2978)
  t655 = extract<23:16>(v2978)
  t656 = extract<15:8>(v2978)
  t657 = extract<63:56>(v3008)
  t658 = extract<55:48>(v3008)
  t659 = extract<47:40>(v3008)
  t660 = extract<39:32>(v3008)
  t661 = extract<31:24>(v3008)
  t662 = extract<23:16>(v3008)
  t663 = extract<15:8>(v3008)
  t664 = extract<63:56>(v3059)
  t665 = extract<55:48>(v3059)
  t666 = extract<47:40>(v3059)
  t667 = extract<39:32>(v3059)
  t668 = extract<31:24>(v3059)
  t669 = extract<23:16>(v3059)
  t670 = extract<15:8>(v3059)
  t671 = (v3286 - v3293)
  t672 = (extract<31:0>(v3305) & extract<31:0>(v3233))
  t673 = extract<63:56>(v3308)
  t674 = extract<55:48>(v3308)
  t675 = extract<47:40>(v3308)
  t676 = extract<39:32>(v3308)
  t677 = extract<31:24>(v3307)
  t678 = extract<23:16>(v3307)
  t679 = extract<15:8>(v3307)
  t680 = extract<63:56>(v3424)
  t681 = extract<55:48>(v3424)
  t682 = extract<47:40>(v3424)
  t683 = extract<39:32>(v3424)
  t684 = extract<31:24>(v3424)
  t685 = extract<23:16>(v3424)
  t686 = extract<15:8>(v3424)
  t687 = (v3604 - v3611)
  t688 = extract<63:56>(v3738)
  t689 = extract<55:48>(v3738)
  t690 = extract<47:40>(v3738)
  t691 = extract<39:32>(v3738)
  t692 = extract<31:24>(v3738)
  t693 = extract<23:16>(v3738)
  t694 = extract<15:8>(v3738)
  t695 = extract<63:56>(v3759)
  t696 = extract<55:48>(v3759)
  t697 = extract<47:40>(v3759)
  t698 = extract<39:32>(v3759)
  t699 = extract<31:24>(v3759)
  t700 = extract<23:16>(v3759)
  t701 = extract<15:8>(v3759)
  t702 = extract<31:0>(v3841)
  t703 = (v3843 & 0x3ffffff)
  t704 = extract<31:0>((0x18 + v2796))
  t705 = (v3854 & 0x3ffffff)
  t706 = extract<63:56>(v2796)
  t707 = extract<55:48>(v2796)
  t708 = extract<47:40>(v2796)
  t709 = extract<39:32>(v2796)
  t710 = extract<31:24>(v2796)
  t711 = extract<23:16>(v2796)
  t712 = extract<15:8>(v2796)
  t713 = extract<31:0>(v3876)
  t714 = (v3883 & 0x3ffffff)
  t715 = (v3857 - v3846)
  t716 = (extract<31:0>(v3876) + zext<?>(v3896))
  t717 = extract<63:56>(v3935)
  t718 = extract<55:48>(v3935)
  t719 = extract<47:40>(v3935)
  t720 = extract<39:32>(v3935)
  t721 = extract<31:24>(v3935)
  t722 = extract<23:16>(v3935)
  t723 = extract<15:8>(v3935)
  t724 = extract<63:56>(v3948)
  t725 = extract<55:48>(v3948)
  t726 = extract<47:40>(v3948)
  t727 = extract<39:32>(v3948)
  t728 = extract<31:24>(v3948)
  t729 = extract<23:16>(v3948)
  t730 = extract<15:8>(v3948)
  t731 = extract<63:56>(v3961)
  t732 = extract<55:48>(v3961)
  t733 = extract<47:40>(v3961)
  t734 = extract<39:32>(v3961)
  t735 = extract<31:24>(v3961)
  t736 = extract<23:16>(v3961)
  t737 = extract<15:8>(v3961)
  t738 = extract<63:56>(v3974)
  t739 = extract<55:48>(v3974)
  t740 = extract<47:40>(v3974)
  t741 = extract<39:32>(v3974)
  t742 = extract<31:24>(v3974)
  t743 = extract<23:16>(v3974)
  t744 = extract<15:8>(v3974)
  t745 = extract<63:56>(v3987)
  t746 = extract<55:48>(v3987)
  t747 = extract<47:40>(v3987)
  t748 = extract<39:32>(v3987)
  t749 = extract<31:24>(v3987)
  t750 = extract<23:16>(v3987)
  t751 = extract<15:8>(v3987)
  t752 = extract<63:56>(v4013)
  t753 = extract<55:48>(v4013)
  t754 = extract<47:40>(v4013)
  t755 = extract<39:32>(v4013)
  t756 = extract<31:24>(v4013)
  t757 = extract<23:16>(v4013)
  t758 = extract<15:8>(v4013)
  t759 = extract<63:56>(v4028)
  t760 = extract<55:48>(v4028)
  t761 = extract<47:40>(v4028)
  t762 = extract<39:32>(v4028)
  t763 = extract<31:24>(v4028)
  t764 = extract<23:16>(v4028)
  t765 = extract<15:8>(v4028)
  t766 = (0x3ffffff & v3902)
  t767 = (v4041 - v3886)
  t768 = (extract<15:0>(v4063) + zext<?>(v4072))
  t769 = zext<?>(v4099)
  t770 = extract<63:56>(v3706)
  t771 = extract<55:48>(v3706)
  t772 = extract<47:40>(v3706)
  t773 = extract<39:32>(v3706)
  t774 = extract<31:24>(v3706)
  t775 = extract<23:16>(v3706)
  t776 = extract<15:8>(v3706)
  t777 = extract<63:56>(v4407)
  t778 = extract<55:48>(v4407)
  t779 = extract<47:40>(v4407)
  t780 = extract<39:32>(v4407)
  t781 = extract<31:24>(v4407)
  t782 = extract<23:16>(v4407)
  t783 = extract<15:8>(v4407)
  t784 = extract<63:56>(v5712)
  t785 = extract<55:48>(v5712)
  t786 = extract<47:40>(v5712)
  t787 = extract<39:32>(v5712)
  t788 = extract<31:24>(v5712)
  t789 = extract<23:16>(v5712)
  t790 = extract<15:8>(v5712)
  t791 = extract<63:56>(v5984)
  t792 = extract<55:48>(v5984)
  t793 = extract<47:40>(v5984)
  t794 = extract<39:32>(v5984)
  t795 = extract<31:24>(v5984)
  t796 = extract<23:16>(v5984)
  t797 = extract<15:8>(v5984)
  t798 = extract<63:56>(v5440)
  t799 = extract<55:48>(v5440)
  t800 = extract<47:40>(v5440)
  t801 = extract<39:32>(v5440)
  t802 = extract<31:24>(v5440)
  t803 = extract<23:16>(v5440)
  t804 = extract<15:8>(v5440)
  t805 = extract<63:56>(v5877)
  t806 = extract<55:48>(v5877)
  t807 = extract<47:40>(v5877)
  t808 = extract<39:32>(v5877)
  t809 = extract<31:24>(v5877)
  t810 = extract<23:16>(v5877)
  t811 = extract<15:8>(v5877)
  t812 = extract<63:56>(v6195)
  t813 = extract<55:48>(v6195)
  t814 = extract<47:40>(v6195)
  t815 = extract<39:32>(v6195)
  t816 = extract<31:24>(v6195)
  t817 = extract<23:16>(v6195)
  t818 = extract<15:8>(v6195)
  t819 = extract<63:56>(v6214)
  t820 = extract<55:48>(v6214)
  t821 = extract<47:40>(v6214)
  t822 = extract<39:32>(v6214)
  t823 = extract<31:24>(v6214)
  t824 = extract<23:16>(v6214)
  t825 = extract<15:8>(v6214)
  t826 = extract<63:56>(v6323)
  t827 = extract<55:48>(v6323)
  t828 = extract<47:40>(v6323)
  t829 = extract<39:32>(v6323)
  t830 = extract<31:24>(v6323)
  t831 = extract<23:16>(v6323)
  t832 = extract<15:8>(v6323)
  t833 = extract<63:56>(v6358)
  t834 = extract<55:48>(v6358)
  t835 = extract<47:40>(v6358)
  t836 = extract<39:32>(v6358)
  t837 = extract<31:24>(v6358)
  t838 = extract<23:16>(v6358)
  t839 = extract<15:8>(v6358)
  t840 = extract<63:56>(v6433)
  t841 = extract<55:48>(v6433)
  t842 = extract<47:40>(v6433)
  t843 = extract<39:32>(v6433)
  t844 = extract<31:24>(v6433)
  t845 = extract<23:16>(v6433)
  t846 = extract<15:8>(v6433)
  t847 = extract<63:56>(v6823)
  t848 = extract<55:48>(v6823)
  t849 = extract<47:40>(v6823)
  t850 = extract<39:32>(v6823)
  t851 = extract<31:24>(v6823)
  t852 = extract<23:16>(v6823)
  t853 = extract<15:8>(v6823)
  t854 = extract<63:56>(v6827)
  t855 = extract<55:48>(v6827)
  t856 = extract<47:40>(v6827)
  t857 = extract<39:32>(v6827)
  t858 = extract<31:24>(v6827)
  t859 = extract<23:16>(v6827)
  t860 = extract<15:8>(v6827)
  t861 = extract<63:56>(v6847)
  t862 = extract<55:48>(v6847)
  t863 = extract<47:40>(v6847)
  t864 = extract<39:32>(v6847)
  t865 = extract<31:24>(v6847)
  t866 = extract<23:16>(v6847)
  t867 = extract<15:8>(v6847)
  t868 = extract<63:56>(v6843)
  t869 = extract<55:48>(v6843)
  t870 = extract<47:40>(v6843)
  t871 = extract<39:32>(v6843)
  t872 = extract<31:24>(v6843)
  t873 = extract<23:16>(v6843)
  t874 = extract<15:8>(v6843)
  t875 = extract<63:56>(v6801)
  t876 = extract<55:48>(v6801)
  t877 = extract<47:40>(v6801)
  t878 = extract<39:32>(v6801)
  t879 = extract<31:24>(v6801)
  t880 = extract<23:16>(v6801)
  t881 = extract<15:8>(v6801)
  t882 = extract<63:56>(v6857)
  t883 = extract<55:48>(v6857)
  t884 = extract<47:40>(v6857)
  t885 = extract<39:32>(v6857)
  t886 = extract<31:24>(v6857)
  t887 = extract<23:16>(v6857)
  t888 = extract<15:8>(v6857)
  t889 = extract<63:56>(v6835)
  t890 = extract<55:48>(v6835)
  t891 = extract<47:40>(v6835)
  t892 = extract<39:32>(v6835)
  t893 = extract<31:24>(v6835)
  t894 = extract<23:16>(v6835)
  t895 = extract<15:8>(v6835)
  t896 = extract<63:56>(v7067)
  t897 = extract<55:48>(v7067)
  t898 = extract<47:40>(v7067)
  t899 = extract<39:32>(v7067)
  t900 = extract<31:24>(v7067)
  t901 = extract<23:16>(v7067)
  t902 = extract<15:8>(v7067)
  t903 = (v7051 - v7067)
  t904 = extract<63:56>(v7042)
  t905 = extract<55:48>(v7042)
  t906 = extract<47:40>(v7042)
  t907 = extract<39:32>(v7042)
  t908 = extract<31:24>(v7042)
  t909 = extract<23:16>(v7042)
  t910 = extract<15:8>(v7042)
  t911 = extract<63:56>(v7128)
  t912 = extract<55:48>(v7128)
  t913 = extract<47:40>(v7128)
  t914 = extract<39:32>(v7128)
  t915 = extract<31:24>(v7128)
  t916 = extract<23:16>(v7128)
  t917 = extract<15:8>(v7128)
  t918 = extract<63:56>(v7169)
  t919 = extract<55:48>(v7169)
  t920 = extract<47:40>(v7169)
  t921 = extract<39:32>(v7169)
  t922 = extract<31:24>(v7169)
  t923 = extract<23:16>(v7169)
  t924 = extract<15:8>(v7169)
  t925 = extract<63:56>(v7217)
  t926 = extract<55:48>(v7217)
  t927 = extract<47:40>(v7217)
  t928 = extract<39:32>(v7217)
  t929 = extract<31:24>(v7217)
  t930 = extract<23:16>(v7217)
  t931 = extract<15:8>(v7217)
  t932 = extract<63:56>(v7258)
  t933 = extract<55:48>(v7258)
  t934 = extract<47:40>(v7258)
  t935 = extract<39:32>(v7258)
  t936 = extract<31:24>(v7258)
  t937 = extract<23:16>(v7258)
  t938 = extract<15:8>(v7258)
  t939 = extract<63:56>(v7284)
  t940 = extract<55:48>(v7284)
  t941 = extract<47:40>(v7284)
  t942 = extract<39:32>(v7284)
  t943 = extract<31:24>(v7284)
  t944 = extract<23:16>(v7284)
  t945 = extract<15:8>(v7284)
  t946 = extract<63:56>(v7305)
  t947 = extract<55:48>(v7305)
  t948 = extract<47:40>(v7305)
  t949 = extract<39:32>(v7305)
  t950 = extract<31:24>(v7305)
  t951 = extract<23:16>(v7305)
  t952 = extract<15:8>(v7305)
  t953 = extract<63:56>(v7326)
  t954 = extract<55:48>(v7326)
  t955 = extract<47:40>(v7326)
  t956 = extract<39:32>(v7326)
  t957 = extract<31:24>(v7326)
  t958 = extract<23:16>(v7326)
  t959 = extract<15:8>(v7326)
  t960 = extract<63:56>(v7347)
  t961 = extract<55:48>(v7347)
  t962 = extract<47:40>(v7347)
  t963 = extract<39:32>(v7347)
  t964 = extract<31:24>(v7347)
  t965 = extract<23:16>(v7347)
  t966 = extract<15:8>(v7347)
  t967 = extract<63:56>(v7368)
  t968 = extract<55:48>(v7368)
  t969 = extract<47:40>(v7368)
  t970 = extract<39:32>(v7368)
  t971 = extract<31:24>(v7368)
  t972 = extract<23:16>(v7368)
  t973 = extract<15:8>(v7368)
  t974 = extract<63:56>(v7395)
  t975 = extract<55:48>(v7395)
  t976 = extract<47:40>(v7395)
  t977 = extract<39:32>(v7395)
  t978 = extract<31:24>(v7395)
  t979 = extract<23:16>(v7395)
  t980 = extract<15:8>(v7395)
  t981 = extract<63:56>(v7416)
  t982 = extract<55:48>(v7416)
  t983 = extract<47:40>(v7416)
  t984 = extract<39:32>(v7416)
  t985 = extract<31:24>(v7416)
  t986 = extract<23:16>(v7416)
  t987 = extract<15:8>(v7416)
  t988 = extract<31:0>(v7202)
  t989 = (v7437 & 0x3ffff)
  t990 = extract<63:56>(v7441)
  t991 = extract<55:48>(v7441)
  t992 = extract<47:40>(v7441)
  t993 = extract<39:32>(v7441)
  t994 = extract<31:24>(v7440)
  t995 = extract<23:16>(v7440)
  t996 = extract<15:8>(v7440)
  t997 = extract<63:56>(v7459)
  t998 = extract<55:48>(v7459)
  t999 = extract<47:40>(v7459)
  t1000 = extract<39:32>(v7459)
  t1001 = extract<31:24>(v7459)
  t1002 = extract<23:16>(v7459)
  t1003 = extract<15:8>(v7459)
  t1004 = extract<63:56>(v6983)
  t1005 = extract<55:48>(v6983)
  t1006 = extract<47:40>(v6983)
  t1007 = extract<39:32>(v6983)
  t1008 = extract<31:24>(v6983)
  t1009 = extract<23:16>(v6983)
  t1010 = extract<15:8>(v6983)
  t1011 = extract<63:56>(v7154)
  t1012 = extract<55:48>(v7154)
  t1013 = extract<47:40>(v7154)
  t1014 = extract<39:32>(v7154)
  t1015 = extract<31:24>(v7154)
  t1016 = extract<23:16>(v7154)
  t1017 = extract<15:8>(v7154)
  t1018 = extract<63:56>(v7435)
  t1019 = extract<55:48>(v7435)
  t1020 = extract<47:40>(v7435)
  t1021 = extract<39:32>(v7435)
  t1022 = extract<31:24>(v7435)
  t1023 = extract<23:16>(v7435)
  t1024 = extract<15:8>(v7435)
  t1025 = -(v7435)
  t1026 = extract<31:0>(v7154)
  t1027 = extract<63:56>(v7539)
  t1028 = extract<55:48>(v7539)
  t1029 = extract<47:40>(v7539)
  t1030 = extract<39:32>(v7539)
  t1031 = extract<31:24>(v7539)
  t1032 = extract<23:16>(v7539)
  t1033 = extract<15:8>(v7539)
  t1034 = extract<63:56>(v7609)
  t1035 = extract<55:48>(v7609)
  t1036 = extract<47:40>(v7609)
  t1037 = extract<39:32>(v7609)
  t1038 = extract<31:24>(v7609)
  t1039 = extract<23:16>(v7609)
  t1040 = extract<15:8>(v7609)
  t1041 = extract<63:56>(v7627)
  t1042 = extract<55:48>(v7627)
  t1043 = extract<47:40>(v7627)
  t1044 = extract<39:32>(v7627)
  t1045 = extract<31:24>(v7627)
  t1046 = extract<23:16>(v7627)
  t1047 = extract<15:8>(v7627)
  t1048 = extract<63:56>(v7645)
  t1049 = extract<55:48>(v7645)
  t1050 = extract<47:40>(v7645)
  t1051 = extract<39:32>(v7645)
  t1052 = extract<31:24>(v7645)
  t1053 = extract<23:16>(v7645)
  t1054 = extract<15:8>(v7645)
  t1055 = extract<63:56>(v7662)
  t1056 = extract<55:48>(v7662)
  t1057 = extract<47:40>(v7662)
  t1058 = extract<39:32>(v7662)
  t1059 = extract<31:24>(v7662)
  t1060 = extract<23:16>(v7662)
  t1061 = extract<15:8>(v7662)
  t1062 = (v7723 - 0xf)
  t1063 = (v7723 - 0x20)
  t1064 = (v7719 - v7721)
  t1065 = (v7719 - v7769)
  t1066 = (v7723 - 0x800)
  t1067 = (v7723 - 0x80)
  t1068 = (v35993 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810f111b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057ddf2: mov rbp, rsp
    rbp = v2770;

    // 0x18057ddfc: mov rsi, r12
    rsi = v2673;

    // 0x18057ddff: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18057de07: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x18057de0f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18057de6b: imul rcx, rdi
    rcx = v2895;

    // 0x18057de82: imul rax, r13
    rax = t1;

    // 0x18057de94: mov r8, rdx
    r8 = v2798;

    // 0x18057deae: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18057dec1: mov r12, r9
    r12 = v2991;

    // 0x18057ded2: imul rax, rcx
    rax = t2;

    // 0x18057dee0: mov r11, rax
    r11 = v3008;

    // 0x18057dee3: xor r11, r9
    r11 = t3;

    // 0x18057dee6: imul r11, r9
    r11 = t4;

    // 0x18057deea: mov rcx, r11
    rcx = v3023;

    // 0x18057deed: shr rcx, 0x3c
    rcx = t5;

    // 0x18057def1: mov rdx, r11
    rdx = v3023;

    // 0x18057def4: shr rdx, 0x20
    rdx = t6;

    // 0x18057def8: shr rdx, cl
    rdx = t7;

    // 0x18057defb: xor rdx, r11
    rdx = t8;

    // 0x18057defe: imul rdx, r9
    rdx = t9;

    // 0x18057df0c: mov r11, rax
    r11 = v3008;

    // 0x18057df0f: xor r11, r9
    r11 = t10;

    // 0x18057df12: imul r11, r9
    r11 = t11;

    // 0x18057df16: mov rcx, r11
    rcx = v3074;

    // 0x18057df19: shr rcx, 0x3c
    rcx = t12;

    // 0x18057df1d: mov rbx, r11
    rbx = v3074;

    // 0x18057df20: shr rbx, 0x20
    rbx = t13;

    // 0x18057df24: shr rbx, cl
    rbx = t14;

    // 0x18057df27: xor rbx, r11
    rbx = t15;

    // 0x18057df2a: imul rbx, r9
    rbx = t16;

    // 0x18057df2e: xor rbx, rdx
    rbx = t17;

    // 0x18057df3b: xor r9, rbx
    r9 = t18;

    // 0x18057df48: mov rbx, rax
    rbx = v3008;

    // 0x18057df4f: xor rbx, r11
    rbx = t19;

    // 0x18057df52: imul rbx, r11
    rbx = t20;

    // 0x18057df56: mov rcx, rbx
    rcx = v3152;

    // 0x18057df59: shr rcx, 0x3c
    rcx = t21;

    // 0x18057df5d: mov r14, rbx
    r14 = v3152;

    // 0x18057df60: shr r14, 0x20
    r14 = t22;

    // 0x18057df64: shr r14, cl
    r14 = t23;

    // 0x18057df67: xor r14, rbx
    r14 = t24;

    // 0x18057df6a: imul r14, r11
    r14 = t25;

    // 0x18057df6e: xor r14, rdx
    r14 = t26;

    // 0x18057df7f: xor rcx, r14
    rcx = t27;

    // 0x18057df84: or rcx, r9
    rcx = t28;

    // 0x18057df87: sete bl
    rbx = t29;

    // 0x18057df94: mov r11, rax
    r11 = v3008;

    // 0x18057df97: xor r11, r9
    r11 = t30;

    // 0x18057df9a: imul r11, r9
    r11 = t31;

    // 0x18057df9e: mov rcx, r11
    rcx = v3246;

    // 0x18057dfa1: shr rcx, 0x3c
    rcx = t32;

    // 0x18057dfa5: mov r14, r11
    r14 = v3246;

    // 0x18057dfa8: shr r14, 0x20
    r14 = t33;

    // 0x18057dfac: shr r14, cl
    r14 = t34;

    // 0x18057dfaf: xor r14, r11
    r14 = t35;

    // 0x18057dfb2: imul r14, r9
    r14 = t36;

    // 0x18057dfb6: xor r14, rdx
    r14 = t37;

    // 0x18057dfcb: sete al
    rax = t38;

    // 0x18057dfce: and eax, ebx
    rax = t39;

    // 0x18057dfde: mov r11, r13
    r11 = v2796;

    // 0x18057dfe1: xor r11, rbx
    r11 = t40;

    // 0x18057dfe4: imul r11, rbx
    r11 = t41;

    // 0x18057dfe8: mov rcx, r11
    rcx = v3337;

    // 0x18057dfeb: shr rcx, 0x3c
    rcx = t42;

    // 0x18057dfef: mov r9, r11
    r9 = v3337;

    // 0x18057dff2: shr r9, 0x20
    r9 = t43;

    // 0x18057dff6: shr r9, cl
    r9 = t44;

    // 0x18057e003: mov r15, r13
    r15 = v2796;

    // 0x18057e006: xor r15, r14
    r15 = t45;

    // 0x18057e009: imul r15, r14
    r15 = t46;

    // 0x18057e00d: mov rcx, r15
    rcx = v3377;

    // 0x18057e010: shr rcx, 0x3c
    rcx = t47;

    // 0x18057e014: mov rdx, r15
    rdx = v3377;

    // 0x18057e017: shr rdx, 0x20
    rdx = t48;

    // 0x18057e01b: shr rdx, cl
    rdx = t49;

    // 0x18057e01e: xor r9, r11
    r9 = t50;

    // 0x18057e021: imul r9, rbx
    r9 = t51;

    // 0x18057e025: xor rdx, r15
    rdx = t52;

    // 0x18057e028: imul rdx, r14
    rdx = t53;

    // 0x18057e02c: xor r9, rdx
    r9 = t54;

    // 0x18057e039: xor r11, r9
    r11 = t55;

    // 0x18057e046: mov rbx, r13
    rbx = v2796;

    // 0x18057e049: xor rbx, r9
    rbx = t56;

    // 0x18057e04c: imul rbx, r9
    rbx = t57;

    // 0x18057e050: mov rcx, rbx
    rcx = v3455;

    // 0x18057e053: shr rcx, 0x3c
    rcx = t58;

    // 0x18057e057: mov r14, rbx
    r14 = v3455;

    // 0x18057e05a: shr r14, 0x20
    r14 = t59;

    // 0x18057e05e: shr r14, cl
    r14 = t60;

    // 0x18057e061: xor r14, rbx
    r14 = t61;

    // 0x18057e064: imul r14, r9
    r14 = t62;

    // 0x18057e068: xor r14, rdx
    r14 = t63;

    // 0x18057e06b: mov r15, rdx
    r15 = v3424;

    // 0x18057e07f: xor rcx, r14
    rcx = t64;

    // 0x18057e08b: or rcx, r11
    rcx = t65;

    // 0x18057e08e: sete bl
    rbx = t66;

    // 0x18057e09b: mov r11, r13
    r11 = v2796;

    // 0x18057e09e: xor r11, r9
    r11 = t67;

    // 0x18057e0a1: imul r11, r9
    r11 = t68;

    // 0x18057e0a5: mov rcx, r11
    rcx = v3557;

    // 0x18057e0a8: shr rcx, 0x3c
    rcx = t69;

    // 0x18057e0ac: mov r14, r11
    r14 = v3557;

    // 0x18057e0af: shr r14, 0x20
    r14 = t70;

    // 0x18057e0b3: shr r14, cl
    r14 = t71;

    // 0x18057e0b6: xor r14, r11
    r14 = t72;

    // 0x18057e0b9: imul r14, r9
    r14 = t73;

    // 0x18057e0bd: and bl, r12b
    rbx = t74;

    // 0x18057e0c0: xor r14, r15
    r14 = t75;

    // 0x18057e0d6: sete r9b
    r9 = t76;

    // 0x18057e0ee: or rdi, r9
    rdi = v3654;

    // 0x18057e102: imul rcx, rdi
    rcx = v3679;

    // 0x18057e113: mov rbx, rdx
    rbx = v3687;

    // 0x18057e123: mov r12, qword ptr [rsi + 0x138]
    r12 = v2053;

    // 0x18057e12e: sub rdx, r12
    rdx = t77;

    // 0x18057e131: mov rdi, rdx
    rdi = v3710;

    // 0x18057e134: sub rdi, r9
    rdi = t78;

    // 0x18057e141: add r11, rdi
    r11 = t79;

    // 0x18057e144: imul rbx, qword ptr [rsi + 0xa0]
    rbx = v2055;

    // 0x18057e15d: imul rdi, rax
    rdi = t80;

    // 0x18057e161: add rdi, qword ptr [rsi + 0x50]
    rdi = t81;

    // 0x18057e182: mov bl, byte ptr [rbp - 1]
    rbx = t82;

    // 0x18057e185: or bl, al
    rbx = t82;

    // 0x18057e18e: add r9, r12
    r9 = t83;

    // 0x18057e191: add r9, r11
    r9 = v3823;

    // 0x18057e19a: mov rcx, r13
    rcx = v2796;

    // 0x18057e19d: mov r11d, ecx
    r11 = t84;

    // 0x18057e1a0: and r11d, r15d
    r11 = t85;

    // 0x18057e1a3: lea ebx, [r13 + 0x18]
    rbx = t86;

    // 0x18057e1a7: and ebx, r15d
    rbx = t87;

    // 0x18057e1ae: shr r13, 0x1a
    r13 = t88;

    // 0x18057e1b2: mov eax, r13d
    rax = t89;

    // 0x18057e1b5: and eax, r15d
    rax = t90;

    // 0x18057e1bb: adc r13d, 0
    r13 = t91;

    // 0x18057e1c6: mov r11, qword ptr [rsi]
    r11 = v2710;

    // 0x18057e1cd: mov r11, qword ptr [rsi + 8]
    r11 = v2059;

    // 0x18057e1d8: mov r11, qword ptr [rsi + 0x38]
    r11 = v2050;

    // 0x18057e1e3: mov r11, qword ptr [rsi + 0x78]
    r11 = v2048;

    // 0x18057e1ee: mov r11, qword ptr [rsi + 0xb8]
    r11 = v2054;

    // 0x18057e1f9: mov r11, qword ptr [rsi + 0xc8]
    r11 = v2051;

    // 0x18057e207: mov r11, qword ptr [rsi + 0x170]
    r11 = v2411;

    // 0x18057e215: mov r11, qword ptr [rsi + 0x178]
    r11 = v2057;

    // 0x18057e22d: mov r14, qword ptr [rbp - 0x78]
    r14 = v2932;

    // 0x18057e235: and r15d, r13d
    r15 = t92;

    // 0x18057e238: shl r13, 0x1a
    r13 = t93;

    // 0x18057e23c: or rbx, r13
    rbx = t94;

    // 0x18057e23f: shr rcx, 0x34
    rcx = t95;

    // 0x18057e254: adc cx, 0
    rcx = t96;

    // 0x18057e262: and rax, rbx
    rax = t97;

    // 0x18057e265: movzx r9d, cx
    r9 = t98;

    // 0x18057e269: shl r9, 0x34
    r9 = t99;

    // 0x18057e271: sub rax, rcx
    rax = t100;

    // 0x18057e274: add rax, r9
    rax = t101;

    // 0x18057e277: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2991;

    // 0x18057e27f: mov r15, r8
    r15 = v2949;

    // 0x18057e29b: sub rdx, r8
    rdx = t102;

    // 0x18057e2a8: add r9, rdx
    r9 = t103;

    // 0x18057e2d9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2866;

    // 0x18057e2e0: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x18057e2e7: sub rax, r12
    rax = t104;

    // 0x18057e2ea: add rax, rcx
    rax = t105;

    // 0x18057e2ed: sub rax, r8
    rax = t106;

    // 0x18057e2f0: sub rax, r9
    rax = v4259;

    // 0x18057e2fd: add rcx, rax
    rcx = t107;

    // 0x18057e300: add r8, r12
    r8 = t108;

    // 0x18057e303: add r8, r9
    r8 = v4285;

    // 0x18057e30a: add r8, rcx
    r8 = v4293;

    // 0x18057e32c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2840;

    // 0x18057e330: imul rax, rbx
    rax = v4330;

    // 0x18057e34c: add rdi, rcx
    rdi = v4362;

    // 0x18057e34f: mov rax, qword ptr [rbp - 0x48]
    rax = v3974;

    // 0x18057e35a: sub rax, r12
    rax = t109;

    // 0x18057e35d: imul rax, rbx
    rax = v4395;

    // 0x18057e361: add rax, r12
    rax = t110;

    // 0x18057e36e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3008;

    // 0x18057e372: xor r9, r8
    r9 = t111;

    // 0x18057e375: imul r9, r8
    r9 = t112;

    // 0x18057e379: mov rcx, r9
    rcx = v4426;

    // 0x18057e37c: shr rcx, 0x3c
    rcx = t113;

    // 0x18057e380: mov rsi, r9
    rsi = v4426;

    // 0x18057e383: shr rsi, 0x20
    rsi = t114;

    // 0x18057e387: shr rsi, cl
    rsi = t115;

    // 0x18057e398: xor rsi, r9
    rsi = t116;

    // 0x18057e39b: imul rsi, r8
    rsi = t117;

    // 0x18057e39f: xor rsi, qword ptr [rbp - 0x28]
    rsi = t118;

    // 0x18057e3ad: mov r8, r11
    r8 = v4080;

    // 0x18057e3b0: xor r8, rdx
    r8 = v4486;

    // 0x18057e3b7: mov rcx, r8
    rcx = v4497;

    // 0x18057e3be: mov rdi, r8
    rdi = v4497;

    // 0x18057e3d2: add rax, rsi
    rax = t119;

    // 0x18057e3e6: mov r8, r11
    r8 = v4080;

    // 0x18057e3e9: xor r8, rdx
    r8 = v4547;

    // 0x18057e3f0: mov rcx, r8
    rcx = v4558;

    // 0x18057e3f7: mov rsi, r8
    rsi = v4558;

    // 0x18057e415: mov r8, r11
    r8 = v4080;

    // 0x18057e418: mov r10, r11
    r10 = v4080;

    // 0x18057e41b: xor r8, rdx
    r8 = v4605;

    // 0x18057e422: mov rcx, r8
    rcx = v4618;

    // 0x18057e429: mov r9, r8
    r9 = v4618;

    // 0x18057e440: mov r11, rcx
    r11 = v4649;

    // 0x18057e462: imul rax, qword ptr [rbp - 0x68]
    rax = t120;

    // 0x18057e476: sub rdi, rax
    rdi = t121;

    // 0x18057e479: imul rdi, rcx
    rdi = v4722;

    // 0x18057e47d: mov r12, rcx
    r12 = v4713;

    // 0x18057e487: mov rcx, r11
    rcx = v4656;

    // 0x18057e49a: mov r9, r10
    r9 = v4609;

    // 0x18057e49d: mov r11, r10
    r11 = v4609;

    // 0x18057e4a7: xor r9, r8
    r9 = v4758;

    // 0x18057e4ae: mov rcx, r9
    rcx = v4782;

    // 0x18057e4b5: mov r10, r9
    r10 = v4782;

    // 0x18057e4f3: mov r9, r11
    r9 = v4762;

    // 0x18057e4f6: xor r9, r8
    r9 = v4867;

    // 0x18057e4fd: mov rcx, r9
    rcx = v4878;

    // 0x18057e504: mov r11, r9
    r11 = v4878;

    // 0x18057e51f: add rdi, rax
    rdi = t122;

    // 0x18057e522: mov rax, r11
    rax = v4925;

    // 0x18057e525: sub rax, rdi
    rax = t123;

    // 0x18057e532: add r11, rax
    r11 = t124;

    // 0x18057e540: add r11, rdi
    r11 = v4943;

    // 0x18057e54d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3935;

    // 0x18057e554: mov rdi, r10
    rdi = v4996;

    // 0x18057e557: xor rdi, rax
    rdi = t125;

    // 0x18057e55a: imul rdi, rax
    rdi = t126;

    // 0x18057e55e: mov rcx, rdi
    rcx = v5007;

    // 0x18057e561: shr rcx, 0x3c
    rcx = t127;

    // 0x18057e565: mov rdx, rdi
    rdx = v5007;

    // 0x18057e568: shr rdx, 0x20
    rdx = t128;

    // 0x18057e56c: shr rdx, cl
    rdx = t129;

    // 0x18057e56f: xor rdx, rdi
    rdx = t130;

    // 0x18057e57c: mov r9, r10
    r9 = v4996;

    // 0x18057e57f: xor r9, r8
    r9 = t131;

    // 0x18057e582: imul r9, r8
    r9 = t132;

    // 0x18057e586: mov rcx, r9
    rcx = v5054;

    // 0x18057e589: shr rcx, 0x3c
    rcx = t133;

    // 0x18057e58d: mov rdi, r9
    rdi = v5054;

    // 0x18057e590: shr rdi, 0x20
    rdi = t134;

    // 0x18057e594: shr rdi, cl
    rdi = t135;

    // 0x18057e597: imul rdx, rax
    rdx = t136;

    // 0x18057e59b: xor rdi, r9
    rdi = t137;

    // 0x18057e59e: imul rdi, r8
    rdi = t138;

    // 0x18057e5a2: xor rdi, rdx
    rdi = t139;

    // 0x18057e5af: mov r8, r10
    r8 = v4996;

    // 0x18057e5b2: xor r8, rax
    r8 = t140;

    // 0x18057e5b5: imul r8, rax
    r8 = t141;

    // 0x18057e5b9: mov rcx, r8
    rcx = v5116;

    // 0x18057e5bc: shr rcx, 0x3c
    rcx = t142;

    // 0x18057e5c0: mov r9, r8
    r9 = v5116;

    // 0x18057e5c3: shr r9, 0x20
    r9 = t143;

    // 0x18057e5c7: shr r9, cl
    r9 = t144;

    // 0x18057e5d4: xor rcx, rdi
    rcx = t145;

    // 0x18057e5d7: xor r9, r8
    r9 = t146;

    // 0x18057e5da: imul r9, rax
    r9 = t147;

    // 0x18057e5de: xor r9, rdx
    r9 = t148;

    // 0x18057e5eb: xor rdi, r9
    rdi = t149;

    // 0x18057e5ee: or rdi, rcx
    rdi = t150;

    // 0x18057e5fb: mov r8, r10
    r8 = v4996;

    // 0x18057e5fe: xor r8, rax
    r8 = t151;

    // 0x18057e601: imul r8, rax
    r8 = t152;

    // 0x18057e605: mov rcx, r8
    rcx = v5199;

    // 0x18057e608: shr rcx, 0x3c
    rcx = t153;

    // 0x18057e60c: mov r9, r8
    r9 = v5199;

    // 0x18057e60f: shr r9, 0x20
    r9 = t154;

    // 0x18057e613: shr r9, cl
    r9 = t155;

    // 0x18057e616: xor r9, r8
    r9 = t156;

    // 0x18057e619: imul r9, rax
    r9 = t157;

    // 0x18057e61d: xor r9, rdx
    r9 = t158;

    // 0x18057e62a: xor rcx, r9
    rcx = t159;

    // 0x18057e62d: mov rax, qword ptr [rbp - 0x18]
    rax = v3795;

    // 0x18057e633: mov r9, r15
    r9 = v4134;

    // 0x18057e647: sub rsi, r11
    rsi = t160;

    // 0x18057e652: or rcx, rdi
    rcx = t161;

    // 0x18057e65a: sete cl
    rcx = t162;

    // 0x18057e65f: mov r15, rcx
    r15 = v5306;

    // 0x18057e662: mov rax, qword ptr [rbp - 0x10]
    rax = v2991;

    // 0x18057e674: mov rcx, r13
    rcx = v5289;

    // 0x18057e677: or rcx, r9
    rcx = v5324;

    // 0x18057e67a: or r14, r12
    r14 = v4734;

    // 0x18057e684: or rcx, r15
    rcx = v5313;

    // 0x18057e68e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3627;

    // 0x18057e692: or rcx, r8
    rcx = v5382;

    // 0x18057e69c: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2792;

    // 0x18057e6a3: or r14, rcx
    r14 = v5346;

    // 0x18057e6b7: imul rcx, r14
    rcx = v5422;

    // 0x18057e6c8: mov rax, r10
    rax = v4996;

    // 0x18057e6cb: imul r14, r10
    r14 = v4996;

    // 0x18057e6d9: xor rax, rbx
    rax = t163;

    // 0x18057e6dc: imul rax, rbx
    rax = t164;

    // 0x18057e6e0: mov rcx, rax
    rcx = v5453;

    // 0x18057e6e3: shr rcx, 0x3c
    rcx = t165;

    // 0x18057e6e7: mov r10, rax
    r10 = v5453;

    // 0x18057e6ea: shr r10, 0x20
    r10 = t166;

    // 0x18057e6ee: shr r10, cl
    r10 = t167;

    // 0x18057e6f1: xor r10, rax
    r10 = t168;

    // 0x18057e6f4: imul r10, rbx
    r10 = t169;

    // 0x18057e6f8: xor r10, rdx
    r10 = t170;

    // 0x18057e6fb: sub r10, r11
    r10 = t171;

    // 0x18057e6fe: sub r10, rsi
    r10 = v5500;

    // 0x18057e70b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2796;

    // 0x18057e70f: xor rbx, rdx
    rbx = t172;

    // 0x18057e712: imul rbx, rdx
    rbx = t173;

    // 0x18057e716: mov rcx, rbx
    rcx = v5527;

    // 0x18057e719: shr rcx, 0x3c
    rcx = t174;

    // 0x18057e71d: mov rdi, rbx
    rdi = v5527;

    // 0x18057e720: shr rdi, 0x20
    rdi = t175;

    // 0x18057e724: shr rdi, cl
    rdi = t176;

    // 0x18057e731: add rcx, r10
    rcx = t177;

    // 0x18057e734: xor rdi, rbx
    rdi = t178;

    // 0x18057e737: imul rdi, rdx
    rdi = t179;

    // 0x18057e73b: xor rdi, qword ptr [rbp - 0xf8]
    rdi = t180;

    // 0x18057e742: mov rax, r15
    rax = v5313;

    // 0x18057e751: add rdx, r11
    rdx = v4986;

    // 0x18057e754: mov r10, rdi
    r10 = v5577;

    // 0x18057e757: sub r10, r11
    r10 = t181;

    // 0x18057e75a: sub r10, rsi
    r10 = v5613;

    // 0x18057e75d: sub r10, rcx
    r10 = v5621;

    // 0x18057e76a: sub rcx, rdx
    rcx = t182;

    // 0x18057e778: sub r10, rcx
    r10 = v5629;

    // 0x18057e785: add rsi, r10
    rsi = t183;

    // 0x18057e788: add rdx, qword ptr [rbp - 0x60]
    rdx = t184;

    // 0x18057e78c: add rdx, rcx
    rdx = v5680;

    // 0x18057e799: add rcx, rdx
    rcx = t185;

    // 0x18057e7a0: mov r15, r8
    r15 = v5382;

    // 0x18057e7a3: add rcx, rsi
    rcx = v5698;

    // 0x18057e7c5: xor rcx, qword ptr [rbp - 0x48]
    rcx = t186;

    // 0x18057e7c9: mov r11, qword ptr [rbp - 0x88]
    r11 = v4845;

    // 0x18057e7d4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3948;

    // 0x18057e7db: mov rsi, r10
    rsi = v5766;

    // 0x18057e7de: sub rsi, rcx
    rsi = t187;

    // 0x18057e7e1: mov rdx, rax
    rdx = v5584;

    // 0x18057e7e4: or rdx, r13
    rdx = v5289;

    // 0x18057e7f5: setne bl
    rbx = t188;

    // 0x18057e7f8: or bl, al
    rbx = t188;

    // 0x18057e7fa: and bl, r8b
    rbx = t189;

    // 0x18057e801: mov r11, rdx
    r11 = v5780;

    // 0x18057e804: or r11, r8
    r11 = v5821;

    // 0x18057e815: imul rbx, r10
    rbx = t190;

    // 0x18057e819: sub rbx, rcx
    rbx = t191;

    // 0x18057e81c: add rcx, r11
    rcx = v5750;

    // 0x18057e81f: sub rbx, r11
    rbx = v5842;

    // 0x18057e822: or r15, r9
    r15 = v5324;

    // 0x18057e829: add rbx, rcx
    rbx = v5850;

    // 0x18057e82c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4609;

    // 0x18057e833: mov r11, r10
    r11 = v5885;

    // 0x18057e846: mov rax, qword ptr [rbp - 0x20]
    rax = v4315;

    // 0x18057e84a: mov rcx, rax
    rcx = v5906;

    // 0x18057e84d: sub rcx, r10
    rcx = v5908;

    // 0x18057e853: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4134;

    // 0x18057e85f: mov r13, rax
    r13 = v5906;

    // 0x18057e866: mov rax, r10
    rax = v5885;

    // 0x18057e878: mov r11, qword ptr [rbp - 0x10]
    r11 = v5712;

    // 0x18057e890: or r13, rcx
    r13 = v5918;

    // 0x18057e89d: mov r9, qword ptr [rbp - 0x90]
    r9 = v5384;

    // 0x18057e8a4: or r9, r8
    r9 = v5821;

    // 0x18057e8a7: mov rax, qword ptr [rbp - 0x100]
    rax = v3961;

    // 0x18057e8ae: sub rax, r13
    rax = v6067;

    // 0x18057e8b5: add rax, r13
    rax = v6040;

    // 0x18057e8c7: mov r8, qword ptr [rbp - 0x138]
    r8 = v2978;

    // 0x18057e8ce: mov rcx, r8
    rcx = v6102;

    // 0x18057e8d1: imul rcx, rax
    rcx = t192;

    // 0x18057e8d5: add rcx, r10
    rcx = v6106;

    // 0x18057e8d8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5346;

    // 0x18057e8df: imul rcx, rsi
    rcx = v6110;

    // 0x18057e8e6: imul rax, r8
    rax = t193;

    // 0x18057e8ea: mov r10, r8
    r10 = v6102;

    // 0x18057e8ed: sub rax, rcx
    rax = t194;

    // 0x18057e902: imul r8, r10
    r8 = t195;

    // 0x18057e906: mov r10, qword ptr [rbp - 0x70]
    r10 = v3008;

    // 0x18057e90a: add r10, rcx
    r10 = t196;

    // 0x18057e90d: sub r8, rcx
    r8 = t197;

    // 0x18057e910: add r10, rax
    r10 = v6157;

    // 0x18057e913: sub r8, rax
    r8 = v6165;

    // 0x18057e916: mov r11, qword ptr [rbp - 0x50]
    r11 = v3627;

    // 0x18057e91e: add r8, r10
    r8 = v6173;

    // 0x18057e929: mov rax, qword ptr [rbp - 0x118]
    rax = v3738;

    // 0x18057e938: mov rax, qword ptr [rbp - 0x108]
    rax = v3987;

    // 0x18057e93f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4315;

    // 0x18057e943: sub rax, rcx
    rax = v6227;

    // 0x18057e94a: add rax, rcx
    rax = v6229;

    // 0x18057e94d: mov r9, rcx
    r9 = v6229;

    // 0x18057e958: or rdx, rsi
    rdx = v6118;

    // 0x18057e95b: mov r8, qword ptr [rbp - 0x58]
    r8 = v2796;

    // 0x18057e95f: imul rdx, r8
    rdx = v6271;

    // 0x18057e971: imul rcx, rdx
    rcx = t198;

    // 0x18057e975: add rcx, qword ptr [rbp - 0x78]
    rcx = t199;

    // 0x18057e979: imul r8, rax
    r8 = t200;

    // 0x18057e97d: add r8, r9
    r8 = v6293;

    // 0x18057e98a: imul rdx, rax
    rdx = t201;

    // 0x18057e98e: add rdx, r8
    rdx = t202;

    // 0x18057e995: add rdx, rcx
    rdx = v6285;

    // 0x18057e9aa: imul rax, qword ptr [rbp - 0x128]
    rax = v6342;

    // 0x18057e9bf: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v3706;

    // 0x18057e9d9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4000;

    // 0x18057e9e8: mov r10, r11
    r10 = v6189;

    // 0x18057e9eb: add rax, rcx
    rax = v6375;

    // 0x18057e9f6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3308;

    // 0x18057e9fa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5404;

    // 0x18057ea01: or rcx, rsi
    rcx = t203;

    // 0x18057ea0e: imul rax, rcx
    rax = t204;

    // 0x18057ea1c: add rcx, rax
    rcx = t205;

    // 0x18057ea1f: imul rcx, qword ptr [rbp - 0x120]
    rcx = t206;

    // 0x18057ea3d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4907;

    // 0x18057ea52: sub rcx, rax
    rcx = v6464;

    // 0x18057ea55: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5289;

    // 0x18057ea60: add rcx, rax
    rcx = v6460;

    // 0x18057ea6d: sub rax, rcx
    rax = v6488;

    // 0x18057ea70: mov r11, qword ptr [rbp - 0x98]
    r11 = v5324;

    // 0x18057ea7b: sub rdi, rcx
    rdi = v5577;

    // 0x18057ea7e: sub rdi, rax
    rdi = v6504;

    // 0x18057ea8b: add rdx, rdi
    rdx = t207;

    // 0x18057ea8e: add rcx, qword ptr [rbp - 0x60]
    rcx = v3922;

    // 0x18057ea92: add rcx, rax
    rcx = v6530;

    // 0x18057eaa6: add rax, rdx
    rax = v6548;

    // 0x18057eabb: imul rcx, rsi
    rcx = t208;

    // 0x18057eac9: add rax, rcx
    rax = t209;

    // 0x18057eacc: imul rax, qword ptr [rbp - 0xc8]
    rax = v6587;

    // 0x18057ead4: sub rcx, rax
    rcx = t210;

    // 0x18057eae1: add rdx, rcx
    rdx = t211;

    // 0x18057eae8: sub rcx, rdx
    rcx = v6599;

    // 0x18057eaf5: add rsi, rcx
    rsi = t212;

    // 0x18057eafc: sub rcx, rsi
    rcx = v6621;

    // 0x18057eb09: add rdi, rcx
    rdi = t213;

    // 0x18057eb11: sub rcx, rdi
    rcx = v6643;

    // 0x18057eb1e: add r8, rcx
    r8 = t214;

    // 0x18057eb25: sub rcx, r8
    rcx = v6665;

    // 0x18057eb32: add r9, rcx
    r9 = t215;

    // 0x18057eb39: add rax, qword ptr [rbp - 0x130]
    rax = t216;

    // 0x18057eb40: add rax, rdx
    rax = v6709;

    // 0x18057eb43: add rax, rsi
    rax = v6717;

    // 0x18057eb46: add rax, rdi
    rax = v6725;

    // 0x18057eb49: add rax, r8
    rax = v6733;

    // 0x18057eb4c: add rax, r9
    rax = v6741;

    // 0x18057eb59: add rcx, rax
    rcx = t217;

    // 0x18057eb5c: add rcx, qword ptr [rbp - 0x10]
    rcx = t218;

    // 0x18057eb67: pop rbp
    rbp = v2057;

    // 0x1803d54e6: mov rsp, r12
    rsp = v5402;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5440;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5877;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6081;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6195;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6214;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6243;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6323;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6358;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6387;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6433;

    // 0x180055e65: mov rdi, r8
    rdi = v6807;

    // 0x180055e77: imul r8, rax
    r8 = t219;

    // 0x180055e7b: mov r10, r8
    r10 = v6998;

    // 0x180055e7e: shr r10, 0x20
    r10 = t220;

    // 0x180055e82: mov rcx, r8
    rcx = v6998;

    // 0x180055e85: shr rcx, 0x3c
    rcx = t221;

    // 0x180055e89: shr r10, cl
    r10 = t222;

    // 0x180055e8c: mov r14, r9
    r14 = v6829;

    // 0x180055e8f: mov rbp, rdx
    rbp = v6817;

    // 0x180055e92: xor r10, r8
    r10 = t223;

    // 0x180055e95: imul r10, rax
    r10 = t224;

    // 0x180055e99: xor r10, rdi
    r10 = t225;

    // 0x180055e9c: mov rbx, r9
    rbx = v6829;

    // 0x180055e9f: sub rbx, rdx
    rbx = t226;

    // 0x180055eac: imul rax, r10
    rax = t227;

    // 0x180055eba: xor rcx, rax
    rcx = t228;

    // 0x180055ee1: imul rax, r10
    rax = t229;

    // 0x180055eef: xor rcx, rax
    rcx = t230;

    // 0x180055efc: imul rax, r10
    rax = t231;

    // 0x180055f0a: xor rdx, rax
    rdx = t232;

    // 0x180055f1c: imul rax, r10
    rax = t233;

    // 0x180055f2a: xor r12, rax
    r12 = t234;

    // 0x180055f37: imul rax, r10
    rax = t235;

    // 0x180055f45: xor rdx, rax
    rdx = t236;

    // 0x180055f5a: imul rax, r10
    rax = t237;

    // 0x180055f68: xor rdx, rdi
    rdx = t238;

    // 0x180055f6b: xor rdx, rax
    rdx = t239;

    // 0x180055f78: imul rax, r10
    rax = t240;

    // 0x180055f86: xor r8, rax
    r8 = t241;

    // 0x180055f9b: imul rax, r10
    rax = t242;

    // 0x180055fa9: xor r15, rax
    r15 = t243;

    // 0x180055fb6: imul rax, r10
    rax = t244;

    // 0x180055fc4: xor r8, rax
    r8 = t245;

    // 0x180055fd9: imul rax, r10
    rax = t246;

    // 0x180055fe4: sub r8, rax
    r8 = t247;

    // 0x180055ff6: sub r8, rax
    r8 = t248;

    // 0x180056008: sub r8, rax
    r8 = t249;

    // 0x18005601a: sub r8, rax
    r8 = t250;

    // 0x18005602c: sub r8, rax
    r8 = t251;

    // 0x180056041: imul rax, r10
    rax = t252;

    // 0x18005604c: sub r8, rax
    r8 = t253;

    // 0x18005605e: sub r8, rax
    r8 = t254;

    // 0x180056069: mov rax, rcx
    rax = v7113;

    // 0x18005606c: mov ecx, edx
    rcx = t255;

    // 0x18005606e: and ecx, 0x3ffff
    rcx = t256;

    // 0x180056079: shr rdx, 0x12
    rdx = t257;

    // 0x180056082: mov r13, rbp
    r13 = v7029;

    // 0x180056085: mov rcx, r14
    rcx = v7027;

    // 0x1800565c9: mov rdx, rbx
    rdx = v7051;

    // 0x1800565cc: mov ecx, r12d
    rcx = t258;

    // 0x1800565cf: shr rdx, cl
    rdx = t259;

    // 0x1800565d7: mov rcx, qword ptr [rsp + 0x78]
    rcx = v7128;

    // 0x1800565dc: shr rbx, cl
    rbx = t260;

    // 0x1800565f3: mov rdx, qword ptr [rsp + 0x70]
    rdx = v7042;

    // 0x1800565f8: imul rax, rdx
    rax = t261;

    // 0x180056606: xor r12, rax
    r12 = t262;

    // 0x180056613: imul rax, rdx
    rax = t263;

    // 0x180056621: xor rdi, rcx
    rdi = t264;

    // 0x180056624: xor rdi, rax
    rdi = t265;

    // 0x180056631: and rax, rdi
    rax = t266;

    // 0x180056639: shr rdi, 0x3a
    rdi = t267;

    // 0x180056642: imul r8, rdx
    r8 = t268;

    // 0x180056652: sub rax, r8
    rax = t269;

    // 0x18005665a: lea rbp, [r12 + rbx]
    rbp = t270;

    // 0x18005665e: sub rbx, r12
    rbx = t271;

    // 0x180056661: mov rdi, rbp
    rdi = v7681;

    // 0x180056664: shl rdi, 5
    rdi = t272;

    // 0x180056668: add rdi, r13
    rdi = t273;

    // 0x18005666b: mov rsi, r12
    rsi = v7578;

    // 0x18005666e: shl rsi, 5
    rsi = t274;

    // 0x180056672: lea r14, [rsp + 0x88]
    r14 = 0x7fff001fef38;

    // 0x18005667a: mov rcx, r14
    rcx = v7717;

    // 0x18005667d: mov rdx, rdi
    rdx = v7700;

    // 0x180056680: mov r8, r15
    r8 = v7243;

    // 0x180056683: call 0x180291f30
    rsp = 0x7fff001feea8;

    // 0x180291f30: mov rax, rcx
    rax = v7719;

    // 0x180291f33: lea r10, [rip - 0x291f3a]
    r10 = 0x180000000;

    // 0x18029206d: lea r9, [rdx + r8]
    r9 = t275;

    // 0x180292074: cmovbe r9, rcx
    r9 = t276;

    // 0x180292386: movdqu xmm0, xmmword ptr [rdx]
    zmm0 = 0x0;

    // 0x18029238a: movdqu xmm5, xmmword ptr [rdx + r8 - 0x10]
    zmm5 = 0x0;

    // 0x18029239e: mov r9, rcx
    r9 = v7719;

    // 0x1802923a5: sub r9, 0x10
    r9 = 0xfffffffffffffff8;

    // 0x1802923ac: sub rdx, r9
    rdx = t277;

    // 0x1802923af: add r8, r9
    r8 = t278;

    // 0x180292415: add rdx, 0x80
    rdx = t279;

    // 0x18029241c: sub r8, 0x80
    r8 = t280;

    // 0x180292415: add rdx, 0x80
    rdx = t281;

    // 0x18029241c: sub r8, 0x80
    r8 = t282;

    // 0x180292415: add rdx, 0x80
    rdx = t283;

    // 0x18029241c: sub r8, 0x80
    r8 = t284;

    // 0x180292415: add rdx, 0x80
    rdx = t285;

    // 0x18029241c: sub r8, 0x80
    r8 = t286;

    // 0x180292415: add rdx, 0x80
    rdx = t287;

    // 0x18029241c: sub r8, 0x80
    r8 = t288;

    // 0x180292415: add rdx, 0x80
    rdx = t289;

    // 0x18029241c: sub r8, 0x80
    r8 = t290;

    // 0x180292415: add rdx, 0x80
    rdx = t291;

    // 0x18029241c: sub r8, 0x80
    r8 = t292;

    // 0x180292415: add rdx, 0x80
    rdx = t293;

    // 0x18029241c: sub r8, 0x80
    r8 = t294;

    // 0x180292415: add rdx, 0x80
    rdx = t295;

    // 0x18029241c: sub r8, 0x80
    r8 = t296;

    // 0x180292415: add rdx, 0x80
    rdx = t297;

    // 0x18029241c: sub r8, 0x80
    r8 = t298;

    // 0x180292415: add rdx, 0x80
    rdx = t299;

    // 0x18029241c: sub r8, 0x80
    r8 = t300;

    // 0x180292415: add rdx, 0x80
    rdx = t301;

    // 0x18029241c: sub r8, 0x80
    r8 = t302;

    // 0x180292415: add rdx, 0x80
    rdx = t303;

    // 0x18029241c: sub r8, 0x80
    r8 = t304;

    // 0x180292415: add rdx, 0x80
    rdx = t305;

    // 0x18029241c: sub r8, 0x80
    r8 = t306;

    // 0x180292415: add rdx, 0x80
    rdx = t307;

    // 0x18029241c: sub r8, 0x80
    r8 = t308;

    // 0x180292415: add rdx, 0x80
    rdx = t309;

    // 0x18029241c: sub r8, 0x80
    r8 = t310;

    // 0x180292415: add rdx, 0x80
    rdx = t311;

    // 0x18029241c: sub r8, 0x80
    r8 = t312;

    // 0x180292415: add rdx, 0x80
    rdx = t313;

    // 0x18029241c: sub r8, 0x80
    r8 = t314;

    // 0x180292415: add rdx, 0x80
    rdx = t315;

    // 0x18029241c: sub r8, 0x80
    r8 = t316;

    // 0x180292415: add rdx, 0x80
    rdx = t317;

    // 0x18029241c: sub r8, 0x80
    r8 = t318;

    // 0x180292415: add rdx, 0x80
    rdx = t319;

    // 0x18029241c: sub r8, 0x80
    r8 = t320;

    // 0x180292415: add rdx, 0x80
    rdx = t321;

    // 0x18029241c: sub r8, 0x80
    r8 = t322;

    // 0x180292415: add rdx, 0x80
    rdx = t323;

    // 0x18029241c: sub r8, 0x80
    r8 = t324;

    // 0x180292415: add rdx, 0x80
    rdx = t325;

    // 0x18029241c: sub r8, 0x80
    r8 = t326;

    // 0x180292415: add rdx, 0x80
    rdx = t327;

    // 0x18029241c: sub r8, 0x80
    r8 = t328;

    // 0x180292415: add rdx, 0x80
    rdx = t329;

    // 0x18029241c: sub r8, 0x80
    r8 = t330;

    // 0x180292415: add rdx, 0x80
    rdx = t331;

    // 0x18029241c: sub r8, 0x80
    r8 = t332;

    // 0x180292415: add rdx, 0x80
    rdx = t333;

    // 0x18029241c: sub r8, 0x80
    r8 = t334;

    // 0x180292415: add rdx, 0x80
    rdx = t335;

    // 0x18029241c: sub r8, 0x80
    r8 = t336;

    // 0x180292415: add rdx, 0x80
    rdx = t337;

    // 0x18029241c: sub r8, 0x80
    r8 = t338;

    // 0x180292415: add rdx, 0x80
    rdx = t339;

    // 0x18029241c: sub r8, 0x80
    r8 = t340;

    // 0x180292415: add rdx, 0x80
    rdx = t341;

    // 0x18029241c: sub r8, 0x80
    r8 = t342;

    // 0x180292415: add rdx, 0x80
    rdx = t343;

    // 0x18029241c: sub r8, 0x80
    r8 = t344;

    // 0x180292415: add rdx, 0x80
    rdx = t345;

    // 0x18029241c: sub r8, 0x80
    r8 = t346;

    // 0x180292415: add rdx, 0x80
    rdx = t347;

    // 0x18029241c: sub r8, 0x80
    r8 = t348;

    // 0x180292415: add rdx, 0x80
    rdx = t349;

    // 0x18029241c: sub r8, 0x80
    r8 = t350;

    // 0x180292415: add rdx, 0x80
    rdx = t351;

    // 0x18029241c: sub r8, 0x80
    r8 = t352;

    // 0x180292415: add rdx, 0x80
    rdx = t353;

    // 0x18029241c: sub r8, 0x80
    r8 = t354;

    // 0x180292415: add rdx, 0x80
    rdx = t355;

    // 0x18029241c: sub r8, 0x80
    r8 = t356;

    // 0x180292415: add rdx, 0x80
    rdx = t357;

    // 0x18029241c: sub r8, 0x80
    r8 = t358;

    // 0x180292415: add rdx, 0x80
    rdx = t359;

    // 0x18029241c: sub r8, 0x80
    r8 = t360;

    // 0x180292415: add rdx, 0x80
    rdx = t361;

    // 0x18029241c: sub r8, 0x80
    r8 = t362;

    // 0x180292415: add rdx, 0x80
    rdx = t363;

    // 0x18029241c: sub r8, 0x80
    r8 = t364;

    // 0x180292415: add rdx, 0x80
    rdx = t365;

    // 0x18029241c: sub r8, 0x80
    r8 = t366;

    // 0x180292415: add rdx, 0x80
    rdx = t367;

    // 0x18029241c: sub r8, 0x80
    r8 = t368;

    // 0x180292415: add rdx, 0x80
    rdx = t369;

    // 0x18029241c: sub r8, 0x80
    r8 = t370;

    // 0x180292415: add rdx, 0x80
    rdx = t371;

    // 0x18029241c: sub r8, 0x80
    r8 = t372;

    // 0x180292415: add rdx, 0x80
    rdx = t373;

    // 0x18029241c: sub r8, 0x80
    r8 = t374;

    // 0x180292415: add rdx, 0x80
    rdx = t375;

    // 0x18029241c: sub r8, 0x80
    r8 = t376;

    // 0x180292415: add rdx, 0x80
    rdx = t377;

    // 0x18029241c: sub r8, 0x80
    r8 = t378;

    // 0x180292415: add rdx, 0x80
    rdx = t379;

    // 0x18029241c: sub r8, 0x80
    r8 = t380;

    // 0x180292415: add rdx, 0x80
    rdx = t381;

    // 0x18029241c: sub r8, 0x80
    r8 = t382;

    // 0x180292415: add rdx, 0x80
    rdx = t383;

    // 0x18029241c: sub r8, 0x80
    r8 = t384;

    // 0x180292415: add rdx, 0x80
    rdx = t385;

    // 0x18029241c: sub r8, 0x80
    r8 = t386;

    // 0x180292415: add rdx, 0x80
    rdx = t387;

    // 0x18029241c: sub r8, 0x80
    r8 = t388;

    // 0x180292415: add rdx, 0x80
    rdx = t389;

    // 0x18029241c: sub r8, 0x80
    r8 = t390;

    // 0x180292415: add rdx, 0x80
    rdx = t391;

    // 0x18029241c: sub r8, 0x80
    r8 = t392;

    // 0x180292415: add rdx, 0x80
    rdx = t393;

    // 0x18029241c: sub r8, 0x80
    r8 = t394;

    // 0x180292415: add rdx, 0x80
    rdx = t395;

    // 0x18029241c: sub r8, 0x80
    r8 = t396;

    // 0x180292415: add rdx, 0x80
    rdx = t397;

    // 0x18029241c: sub r8, 0x80
    r8 = t398;

    // 0x180292415: add rdx, 0x80
    rdx = t399;

    // 0x18029241c: sub r8, 0x80
    r8 = t400;

    // 0x180292415: add rdx, 0x80
    rdx = t401;

    // 0x18029241c: sub r8, 0x80
    r8 = t402;

    // 0x180292415: add rdx, 0x80
    rdx = t403;

    // 0x18029241c: sub r8, 0x80
    r8 = t404;

    // 0x180292415: add rdx, 0x80
    rdx = t405;

    // 0x18029241c: sub r8, 0x80
    r8 = t406;

    // 0x180292415: add rdx, 0x80
    rdx = t407;

    // 0x18029241c: sub r8, 0x80
    r8 = t408;

    // 0x180292415: add rdx, 0x80
    rdx = t409;

    // 0x18029241c: sub r8, 0x80
    r8 = t410;

    // 0x180292415: add rdx, 0x80
    rdx = t411;

    // 0x18029241c: sub r8, 0x80
    r8 = t412;

    // 0x180292415: add rdx, 0x80
    rdx = t413;

    // 0x18029241c: sub r8, 0x80
    r8 = t414;

    // 0x180292415: add rdx, 0x80
    rdx = t415;

    // 0x18029241c: sub r8, 0x80
    r8 = t416;

    // 0x180292415: add rdx, 0x80
    rdx = t417;

    // 0x18029241c: sub r8, 0x80
    r8 = t418;

    // 0x180292415: add rdx, 0x80
    rdx = t419;

    // 0x18029241c: sub r8, 0x80
    r8 = t420;

    // 0x180292415: add rdx, 0x80
    rdx = t421;

    // 0x18029241c: sub r8, 0x80
    r8 = t422;

    // 0x180292415: add rdx, 0x80
    rdx = t423;

    // 0x18029241c: sub r8, 0x80
    r8 = t424;

    // 0x180292415: add rdx, 0x80
    rdx = t425;

    // 0x18029241c: sub r8, 0x80
    r8 = t426;

    // 0x180292415: add rdx, 0x80
    rdx = t427;

    // 0x18029241c: sub r8, 0x80
    r8 = t428;

    // 0x180292415: add rdx, 0x80
    rdx = t429;

    // 0x18029241c: sub r8, 0x80
    r8 = t430;

    // 0x180292415: add rdx, 0x80
    rdx = t431;

    // 0x18029241c: sub r8, 0x80
    r8 = t432;

    // 0x180292415: add rdx, 0x80
    rdx = t433;

    // 0x18029241c: sub r8, 0x80
    r8 = t434;

    // 0x180292415: add rdx, 0x80
    rdx = t435;

    // 0x18029241c: sub r8, 0x80
    r8 = t436;

    // 0x180292415: add rdx, 0x80
    rdx = t437;

    // 0x18029241c: sub r8, 0x80
    r8 = t438;

    // 0x180292415: add rdx, 0x80
    rdx = t439;

    // 0x18029241c: sub r8, 0x80
    r8 = t440;

    // 0x180292415: add rdx, 0x80
    rdx = t441;

    // 0x18029241c: sub r8, 0x80
    r8 = t442;

    // 0x180292415: add rdx, 0x80
    rdx = t443;

    // 0x18029241c: sub r8, 0x80
    r8 = t444;

    // 0x180292415: add rdx, 0x80
    rdx = t445;

    // 0x18029241c: sub r8, 0x80
    r8 = t446;

    // 0x180292415: add rdx, 0x80
    rdx = t447;

    // 0x18029241c: sub r8, 0x80
    r8 = t448;

    // 0x180292415: add rdx, 0x80
    rdx = t449;

    // 0x18029241c: sub r8, 0x80
    r8 = t450;

    // 0x180292415: add rdx, 0x80
    rdx = t451;

    // 0x18029241c: sub r8, 0x80
    r8 = t452;

    // 0x180292415: add rdx, 0x80
    rdx = t453;

    // 0x18029241c: sub r8, 0x80
    r8 = t454;

    // 0x180292415: add rdx, 0x80
    rdx = t455;

    // 0x18029241c: sub r8, 0x80
    r8 = t456;

    // 0x180292415: add rdx, 0x80
    rdx = t457;

    // 0x18029241c: sub r8, 0x80
    r8 = t458;

    // 0x180292415: add rdx, 0x80
    rdx = t459;

    // 0x18029241c: sub r8, 0x80
    r8 = t460;

    // 0x180292415: add rdx, 0x80
    rdx = t461;

    // 0x18029241c: sub r8, 0x80
    r8 = t462;

    // 0x180292415: add rdx, 0x80
    rdx = t463;

    // 0x18029241c: sub r8, 0x80
    r8 = t464;

    // 0x180292415: add rdx, 0x80
    rdx = t465;

    // 0x18029241c: sub r8, 0x80
    r8 = t466;

    // 0x180292415: add rdx, 0x80
    rdx = t467;

    // 0x18029241c: sub r8, 0x80
    r8 = t468;

    // 0x180292415: add rdx, 0x80
    rdx = t469;

    // 0x18029241c: sub r8, 0x80
    r8 = t470;

    // 0x180292415: add rdx, 0x80
    rdx = t471;

    // 0x18029241c: sub r8, 0x80
    r8 = t472;

    // 0x180292415: add rdx, 0x80
    rdx = t473;

    // 0x18029241c: sub r8, 0x80
    r8 = t474;

    // 0x180292415: add rdx, 0x80
    rdx = t475;

    // 0x18029241c: sub r8, 0x80
    r8 = t476;

    // 0x180292415: add rdx, 0x80
    rdx = t477;

    // 0x18029241c: sub r8, 0x80
    r8 = t478;

    // 0x180292415: add rdx, 0x80
    rdx = t479;

    // 0x18029241c: sub r8, 0x80
    r8 = t480;

    // 0x180292415: add rdx, 0x80
    rdx = t481;

    // 0x18029241c: sub r8, 0x80
    r8 = t482;

    // 0x180292415: add rdx, 0x80
    rdx = t483;

    // 0x18029241c: sub r8, 0x80
    r8 = t484;

    // 0x180292415: add rdx, 0x80
    rdx = t485;

    // 0x18029241c: sub r8, 0x80
    r8 = t486;

    // 0x180292415: add rdx, 0x80
    rdx = t487;

    // 0x18029241c: sub r8, 0x80
    r8 = t488;

    // 0x180292415: add rdx, 0x80
    rdx = t489;

    // 0x18029241c: sub r8, 0x80
    r8 = t490;

    // 0x180292415: add rdx, 0x80
    rdx = t491;

    // 0x18029241c: sub r8, 0x80
    r8 = t492;

    // 0x180292415: add rdx, 0x80
    rdx = t493;

    // 0x18029241c: sub r8, 0x80
    r8 = t494;

    // 0x180292415: add rdx, 0x80
    rdx = t495;

    // 0x18029241c: sub r8, 0x80
    r8 = t496;

    // 0x180292415: add rdx, 0x80
    rdx = t497;

    // 0x18029241c: sub r8, 0x80
    r8 = t498;

    // 0x180292415: add rdx, 0x80
    rdx = t499;

    // 0x18029241c: sub r8, 0x80
    r8 = t500;

    // 0x180292415: add rdx, 0x80
    rdx = t501;

    // 0x18029241c: sub r8, 0x80
    r8 = t502;

    // 0x180292415: add rdx, 0x80
    rdx = t503;

    // 0x18029241c: sub r8, 0x80
    r8 = t504;

    // 0x180292415: add rdx, 0x80
    rdx = t505;

    // 0x18029241c: sub r8, 0x80
    r8 = t506;

    // 0x180292415: add rdx, 0x80
    rdx = t507;

    // 0x18029241c: sub r8, 0x80
    r8 = t508;

    // 0x180292415: add rdx, 0x80
    rdx = t509;

    // 0x18029241c: sub r8, 0x80
    r8 = t510;

    // 0x180292415: add rdx, 0x80
    rdx = t511;

    // 0x18029241c: sub r8, 0x80
    r8 = t512;

    // 0x180292415: add rdx, 0x80
    rdx = t513;

    // 0x18029241c: sub r8, 0x80
    r8 = t514;

    // 0x180292415: add rdx, 0x80
    rdx = t515;

    // 0x18029241c: sub r8, 0x80
    r8 = t516;

    // 0x180292415: add rdx, 0x80
    rdx = t517;

    // 0x18029241c: sub r8, 0x80
    r8 = t518;

    // 0x180292415: add rdx, 0x80
    rdx = t519;

    // 0x18029241c: sub r8, 0x80
    r8 = t520;

    // 0x180292415: add rdx, 0x80
    rdx = t521;

    // 0x18029241c: sub r8, 0x80
    r8 = t522;

    // 0x180292415: add rdx, 0x80
    rdx = t523;

    // 0x18029241c: sub r8, 0x80
    r8 = t524;

    // 0x180292415: add rdx, 0x80
    rdx = t525;

    // 0x18029241c: sub r8, 0x80
    r8 = t526;

    // 0x180292415: add rdx, 0x80
    rdx = t527;

    // 0x18029241c: sub r8, 0x80
    r8 = t528;

    // 0x180292415: add rdx, 0x80
    rdx = t529;

    // 0x18029241c: sub r8, 0x80
    r8 = t530;

    // 0x180292415: add rdx, 0x80
    rdx = t531;

    // 0x18029241c: sub r8, 0x80
    r8 = t532;

    // 0x180292415: add rdx, 0x80
    rdx = t533;

    // 0x18029241c: sub r8, 0x80
    r8 = t534;

    // 0x180292415: add rdx, 0x80
    rdx = t535;

    // 0x18029241c: sub r8, 0x80
    r8 = t536;

    // 0x180292415: add rdx, 0x80
    rdx = t537;

    // 0x18029241c: sub r8, 0x80
    r8 = t538;

    // 0x180292415: add rdx, 0x80
    rdx = t539;

    // 0x18029241c: sub r8, 0x80
    r8 = t540;

    // 0x180292415: add rdx, 0x80
    rdx = t541;

    // 0x18029241c: sub r8, 0x80
    r8 = t542;

    // 0x180292415: add rdx, 0x80
    rdx = t543;

    // 0x18029241c: sub r8, 0x80
    r8 = t544;

    // 0x180292415: add rdx, 0x80
    rdx = t545;

    // 0x18029241c: sub r8, 0x80
    r8 = t546;

    // 0x180292415: add rdx, 0x80
    rdx = t547;

    // 0x18029241c: sub r8, 0x80
    r8 = t548;

    // 0x180292415: add rdx, 0x80
    rdx = t549;

    // 0x18029241c: sub r8, 0x80
    r8 = t550;

    // 0x180292415: add rdx, 0x80
    rdx = t551;

    // 0x18029241c: sub r8, 0x80
    r8 = t552;

    // 0x180292415: add rdx, 0x80
    rdx = t553;

    // 0x18029241c: sub r8, 0x80
    r8 = t554;

    // 0x180292415: add rdx, 0x80
    rdx = t555;

    // 0x18029241c: sub r8, 0x80
    r8 = t556;

    // 0x18029240e: add rcx, 0x80
    rcx = 0x7fff00203540;

    // 0x180292415: add rdx, 0x80
    rdx = t557;

    // 0x18029241c: sub r8, 0x80
    r8 = t558;

    // 0x1802923e6: movdqu xmm1, xmmword ptr [rdx + 0x40]
    zmm1 = 0x0;

    // 0x1802923eb: movdqu xmm2, xmmword ptr [rdx + 0x50]
    zmm2 = 0x0;

    // 0x1802923f0: movdqu xmm3, xmmword ptr [rdx + 0x60]
    zmm3 = 0x0;

    // 0x1802923f5: movdqu xmm4, xmmword ptr [rdx + 0x70]
    zmm4 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t559;
    *(uint8_t*)0x7fff001fee4e = t560;
    *(uint8_t*)0x7fff001fee4d = t561;
    *(uint8_t*)0x7fff001fee4c = t562;
    *(uint8_t*)0x7fff001fee4b = t563;
    *(uint8_t*)0x7fff001fee4a = t564;
    *(uint8_t*)0x7fff001fee49 = t565;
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
    *(uint8_t*)0x7fff001fee7f = t566;
    *(uint8_t*)0x7fff001fee7e = t567;
    *(uint8_t*)0x7fff001fee7d = t568;
    *(uint8_t*)0x7fff001fee7c = t569;
    *(uint8_t*)0x7fff001fee7b = t570;
    *(uint8_t*)0x7fff001fee7a = t571;
    *(uint8_t*)0x7fff001fee79 = t572;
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
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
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
    *(uint8_t*)0x7fff001feee7 = t594;
    *(uint8_t*)0x7fff001feee6 = t595;
    *(uint8_t*)0x7fff001feee5 = t596;
    *(uint8_t*)0x7fff001feee4 = t597;
    *(uint8_t*)0x7fff001feee3 = t598;
    *(uint8_t*)0x7fff001feee2 = t599;
    *(uint8_t*)0x7fff001feee1 = t600;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t601;
    *(uint8_t*)0x7fff001feefe = t602;
    *(uint8_t*)0x7fff001feefd = t603;
    *(uint8_t*)0x7fff001feefc = t604;
    *(uint8_t*)0x7fff001feefb = t605;
    *(uint8_t*)0x7fff001feefa = t606;
    *(uint8_t*)0x7fff001feef9 = t607;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t608;
    *(uint8_t*)0x7fff001fef0e = t609;
    *(uint8_t*)0x7fff001fef0d = t610;
    *(uint8_t*)0x7fff001fef0c = t611;
    *(uint8_t*)0x7fff001fef0b = t612;
    *(uint8_t*)0x7fff001fef0a = t613;
    *(uint8_t*)0x7fff001fef09 = t614;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t629;
    *(uint8_t*)0x7fff001fef7e = t630;
    *(uint8_t*)0x7fff001fef7d = t631;
    *(uint8_t*)0x7fff001fef7c = t632;
    *(uint8_t*)0x7fff001fef7b = t633;
    *(uint8_t*)0x7fff001fef7a = t634;
    *(uint8_t*)0x7fff001fef79 = t635;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t636;
    *(uint8_t*)0x7fff001fefbe = t637;
    *(uint8_t*)0x7fff001fefbd = t638;
    *(uint8_t*)0x7fff001fefbc = t639;
    *(uint8_t*)0x7fff001fefbb = t640;
    *(uint8_t*)0x7fff001fefba = t641;
    *(uint8_t*)0x7fff001fefb9 = t642;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803cb3ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810f112c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810f113d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057ddf1: push rbp
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18057de2e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x962ecc229768f95;

    // 0x18057de31: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18057de41: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x962ecc229768f96;

    // 0x18057de48: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2840;

    // 0x18057de50: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x18057de57: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x18057de86: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t643;
    *(uint8_t*)0x7fff001fedbe = t644;
    *(uint8_t*)0x7fff001fedbd = t645;
    *(uint8_t*)0x7fff001fedbc = t646;
    *(uint8_t*)0x7fff001fedbb = t647;
    *(uint8_t*)0x7fff001fedba = t648;
    *(uint8_t*)0x7fff001fedb9 = t649;
    *(uint64_t*)0x7fff001fedb8 = v2932;

    // 0x18057de97: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x297467b221cc0b35;

    // 0x18057deab: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x297467b221cc0b36;

    // 0x18057deb6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t650;
    *(uint8_t*)0x7fff001fecfe = t651;
    *(uint8_t*)0x7fff001fecfd = t652;
    *(uint8_t*)0x7fff001fecfc = t653;
    *(uint8_t*)0x7fff001fecfb = t654;
    *(uint8_t*)0x7fff001fecfa = t655;
    *(uint8_t*)0x7fff001fecf9 = t656;
    *(uint64_t*)0x7fff001fecf8 = v2978;

    // 0x18057dec4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2991;

    // 0x18057df4b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t657;
    *(uint8_t*)0x7fff001fedc6 = t658;
    *(uint8_t*)0x7fff001fedc5 = t659;
    *(uint8_t*)0x7fff001fedc4 = t660;
    *(uint8_t*)0x7fff001fedc3 = t661;
    *(uint8_t*)0x7fff001fedc2 = t662;
    *(uint8_t*)0x7fff001fedc1 = t663;
    *(uint64_t*)0x7fff001fedc0 = v3008;

    // 0x18057df71: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t664;
    *(uint8_t*)0x7fff001fee0e = t665;
    *(uint8_t*)0x7fff001fee0d = t666;
    *(uint8_t*)0x7fff001fee0c = t667;
    *(uint8_t*)0x7fff001fee0b = t668;
    *(uint8_t*)0x7fff001fee0a = t669;
    *(uint8_t*)0x7fff001fee09 = t670;
    *(uint64_t*)0x7fff001fee08 = v3059;

    // 0x18057dfc3: cmp r14, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x18057dfce: and eax, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x18057dfd0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t673;
    *(uint8_t*)0x7fff001fedce = t674;
    *(uint8_t*)0x7fff001fedcd = t675;
    *(uint8_t*)0x7fff001fedcc = t676;
    *(uint8_t*)0x7fff001fedcb = t677;
    *(uint8_t*)0x7fff001fedca = t678;
    *(uint8_t*)0x7fff001fedc9 = t679;
    *(uint64_t*)0x7fff001fedc8 = v3308;

    // 0x18057e06e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t680;
    *(uint8_t*)0x7fff001fed3e = t681;
    *(uint8_t*)0x7fff001fed3d = t682;
    *(uint8_t*)0x7fff001fed3c = t683;
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint64_t*)0x7fff001fed38 = v3424;

    // 0x18057e088: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x6e;

    // 0x18057e0cd: cmp r14, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x18057e0e0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3627;

    // 0x18057e0f1: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3661;

    // 0x18057e14c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t688;
    *(uint8_t*)0x7fff001fed1e = t689;
    *(uint8_t*)0x7fff001fed1d = t690;
    *(uint8_t*)0x7fff001fed1c = t691;
    *(uint8_t*)0x7fff001fed1b = t692;
    *(uint8_t*)0x7fff001fed1a = t693;
    *(uint8_t*)0x7fff001fed19 = t694;
    *(uint64_t*)0x7fff001fed18 = v3738;

    // 0x18057e165: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t695;
    *(uint8_t*)0x7fff001fed06 = t696;
    *(uint8_t*)0x7fff001fed05 = t697;
    *(uint8_t*)0x7fff001fed04 = t698;
    *(uint8_t*)0x7fff001fed03 = t699;
    *(uint8_t*)0x7fff001fed02 = t700;
    *(uint8_t*)0x7fff001fed01 = t701;
    *(uint64_t*)0x7fff001fed00 = v3759;

    // 0x18057e178: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfaefcb387d93c57e;

    // 0x18057e17e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3795;

    // 0x18057e19d: mov r11d, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x18057e1a0: and r11d, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x18057e1a3: lea ebx, [r13 + 0x18]
    *(bytes<0>*)<sym> = t704;

    // 0x18057e1a7: and ebx, r15d
    *(bytes<0>*)<sym> = t705;

    // 0x18057e1aa: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t706;
    *(uint8_t*)0x7fff001fedde = t707;
    *(uint8_t*)0x7fff001feddd = t708;
    *(uint8_t*)0x7fff001feddc = t709;
    *(uint8_t*)0x7fff001feddb = t710;
    *(uint8_t*)0x7fff001fedda = t711;
    *(uint8_t*)0x7fff001fedd9 = t712;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x18057e1b2: mov eax, r13d
    *(bytes<0>*)<sym> = t713;

    // 0x18057e1b5: and eax, r15d
    *(bytes<0>*)<sym> = t714;

    // 0x18057e1b8: cmp ebx, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x18057e1bb: adc r13d, 0
    *(bytes<0>*)<sym> = t716;

    // 0x18057e1bf: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18057e1c9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xe3;
    *(uint8_t*)0x7fff001fedd6 = 0xad;
    *(uint8_t*)0x7fff001fedd5 = 0x4d;
    *(uint8_t*)0x7fff001fedd4 = 0x51;
    *(uint8_t*)0x7fff001fedd3 = 0xa3;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v3922;

    // 0x18057e1d1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t717;
    *(uint8_t*)0x7fff001fed66 = t718;
    *(uint8_t*)0x7fff001fed65 = t719;
    *(uint8_t*)0x7fff001fed64 = t720;
    *(uint8_t*)0x7fff001fed63 = t721;
    *(uint8_t*)0x7fff001fed62 = t722;
    *(uint8_t*)0x7fff001fed61 = t723;
    *(uint64_t*)0x7fff001fed60 = v3935;

    // 0x18057e1dc: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t724;
    *(uint8_t*)0x7fff001fed4e = t725;
    *(uint8_t*)0x7fff001fed4d = t726;
    *(uint8_t*)0x7fff001fed4c = t727;
    *(uint8_t*)0x7fff001fed4b = t728;
    *(uint8_t*)0x7fff001fed4a = t729;
    *(uint8_t*)0x7fff001fed49 = t730;
    *(uint64_t*)0x7fff001fed48 = v3948;

    // 0x18057e1e7: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t731;
    *(uint8_t*)0x7fff001fed36 = t732;
    *(uint8_t*)0x7fff001fed35 = t733;
    *(uint8_t*)0x7fff001fed34 = t734;
    *(uint8_t*)0x7fff001fed33 = t735;
    *(uint8_t*)0x7fff001fed32 = t736;
    *(uint8_t*)0x7fff001fed31 = t737;
    *(uint64_t*)0x7fff001fed30 = v3961;

    // 0x18057e1f5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t738;
    *(uint8_t*)0x7fff001fedee = t739;
    *(uint8_t*)0x7fff001feded = t740;
    *(uint8_t*)0x7fff001fedec = t741;
    *(uint8_t*)0x7fff001fedeb = t742;
    *(uint8_t*)0x7fff001fedea = t743;
    *(uint8_t*)0x7fff001fede9 = t744;
    *(uint64_t*)0x7fff001fede8 = v3974;

    // 0x18057e200: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t745;
    *(uint8_t*)0x7fff001fed2e = t746;
    *(uint8_t*)0x7fff001fed2d = t747;
    *(uint8_t*)0x7fff001fed2c = t748;
    *(uint8_t*)0x7fff001fed2b = t749;
    *(uint8_t*)0x7fff001fed2a = t750;
    *(uint8_t*)0x7fff001fed29 = t751;
    *(uint64_t*)0x7fff001fed28 = v3987;

    // 0x18057e20e: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4000;

    // 0x18057e21c: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t752;
    *(uint8_t*)0x7fff001fed16 = t753;
    *(uint8_t*)0x7fff001fed15 = t754;
    *(uint8_t*)0x7fff001fed14 = t755;
    *(uint8_t*)0x7fff001fed13 = t756;
    *(uint8_t*)0x7fff001fed12 = t757;
    *(uint8_t*)0x7fff001fed11 = t758;
    *(uint64_t*)0x7fff001fed10 = v4013;

    // 0x18057e231: mov qword ptr [r11 + r10], r14
    *(uint8_t*)0x7fff001fedb7 = t759;
    *(uint8_t*)0x7fff001fedb6 = t760;
    *(uint8_t*)0x7fff001fedb5 = t761;
    *(uint8_t*)0x7fff001fedb4 = t762;
    *(uint8_t*)0x7fff001fedb3 = t763;
    *(uint8_t*)0x7fff001fedb2 = t764;
    *(uint8_t*)0x7fff001fedb1 = t765;
    *(uint64_t*)0x7fff001fedb0 = v4028;

    // 0x18057e235: and r15d, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x18057e243: cmp r15d, eax
    *(bytes<0>*)<sym> = t767;

    // 0x18057e265: movzx r9d, cx
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x18057e31b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4315;

    // 0x18057e353: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t770;
    *(uint8_t*)0x7fff001fed46 = t771;
    *(uint8_t*)0x7fff001fed45 = t772;
    *(uint8_t*)0x7fff001fed44 = t773;
    *(uint8_t*)0x7fff001fed43 = t774;
    *(uint8_t*)0x7fff001fed42 = t775;
    *(uint8_t*)0x7fff001fed41 = t776;
    *(uint64_t*)0x7fff001fed40 = v3706;

    // 0x18057e394: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff08f = t777;
    *(uint8_t*)0x7fff001ff08e = t778;
    *(uint8_t*)0x7fff001ff08d = t779;
    *(uint8_t*)0x7fff001ff08c = t780;
    *(uint8_t*)0x7fff001ff08b = t781;
    *(uint8_t*)0x7fff001ff08a = t782;
    *(uint8_t*)0x7fff001ff089 = t783;
    *(uint64_t*)0x7fff001ff088 = v4407;

    // 0x18057e443: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xc2;
    *(uint8_t*)0x7fff001fee06 = 0x68;
    *(uint8_t*)0x7fff001fee05 = 0x49;
    *(uint8_t*)0x7fff001fee04 = 0x83;
    *(uint8_t*)0x7fff001fee03 = 0xeb;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x7e;
    *(uint64_t*)0x7fff001fee00 = v4649;

    // 0x18057e45e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0x2f;
    *(uint8_t*)0x7fff001fee0d = 0x52;
    *(uint8_t*)0x7fff001fee0c = 0x2e;
    *(uint8_t*)0x7fff001fee0b = 0x61;
    *(uint8_t*)0x7fff001fee0a = 0x6f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v4689;

    // 0x18057e480: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4713;

    // 0x18057e4a0: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4609;

    // 0x18057e4db: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xed;
    *(uint8_t*)0x7fff001fedae = 0xb6;
    *(uint8_t*)0x7fff001fedad = 0x3;
    *(uint8_t*)0x7fff001fedac = 0x4e;
    *(uint8_t*)0x7fff001fedab = 0x8c;
    *(uint8_t*)0x7fff001fedaa = 0xb0;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v4845;

    // 0x18057e51b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x50;
    *(uint8_t*)0x7fff001fedfe = 0xb3;
    *(uint8_t*)0x7fff001fedfd = 0x71;
    *(uint8_t*)0x7fff001fedfc = 0xda;
    *(uint8_t*)0x7fff001fedfb = 0x7e;
    *(uint8_t*)0x7fff001fedfa = 0xcc;
    *(uint8_t*)0x7fff001fedf9 = 0x9e;
    *(uint64_t*)0x7fff001fedf8 = v4925;

    // 0x18057e539: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4907;

    // 0x18057e636: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x16;
    *(uint8_t*)0x7fff001fedf6 = 0x4d;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x7a;
    *(uint8_t*)0x7fff001fedf2 = 0x10;
    *(uint8_t*)0x7fff001fedf1 = 0xb5;
    *(uint64_t*)0x7fff001fedf0 = v4134;

    // 0x18057e66d: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5289;

    // 0x18057e67d: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5346;

    // 0x18057e687: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5364;

    // 0x18057e695: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5384;

    // 0x18057e6a6: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5404;

    // 0x18057e745: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5313;

    // 0x18057e771: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5324;

    // 0x18057e7a6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t784;
    *(uint8_t*)0x7fff001fee26 = t785;
    *(uint8_t*)0x7fff001fee25 = t786;
    *(uint8_t*)0x7fff001fee24 = t787;
    *(uint8_t*)0x7fff001fee23 = t788;
    *(uint8_t*)0x7fff001fee22 = t789;
    *(uint8_t*)0x7fff001fee21 = t790;
    *(uint64_t*)0x7fff001fee20 = v5712;

    // 0x18057e86d: cmp rcx, r11
    *(bytes<0>*)<sym> = v5918;

    // 0x18057e874: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18057e87c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t791;
    *(uint8_t*)0x7fff001fee46 = t792;
    *(uint8_t*)0x7fff001fee45 = t793;
    *(uint8_t*)0x7fff001fee44 = t794;
    *(uint8_t*)0x7fff001fee43 = t795;
    *(uint8_t*)0x7fff001fee42 = t796;
    *(uint8_t*)0x7fff001fee41 = t797;
    *(uint64_t*)0x7fff001fee40 = v5984;

    // 0x18057e884: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t798;
    *(uint8_t*)0x7fff001fee4e = t799;
    *(uint8_t*)0x7fff001fee4d = t800;
    *(uint8_t*)0x7fff001fee4c = t801;
    *(uint8_t*)0x7fff001fee4b = t802;
    *(uint8_t*)0x7fff001fee4a = t803;
    *(uint8_t*)0x7fff001fee49 = t804;
    *(uint64_t*)0x7fff001fee48 = v5440;

    // 0x18057e898: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t805;
    *(uint8_t*)0x7fff001fee7e = t806;
    *(uint8_t*)0x7fff001fee7d = t807;
    *(uint8_t*)0x7fff001fee7c = t808;
    *(uint8_t*)0x7fff001fee7b = t809;
    *(uint8_t*)0x7fff001fee7a = t810;
    *(uint8_t*)0x7fff001fee79 = t811;
    *(uint64_t*)0x7fff001fee78 = v5877;

    // 0x18057e8b8: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6081;

    // 0x18057e921: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t812;
    *(uint8_t*)0x7fff001feec6 = t813;
    *(uint8_t*)0x7fff001feec5 = t814;
    *(uint8_t*)0x7fff001feec4 = t815;
    *(uint8_t*)0x7fff001feec3 = t816;
    *(uint8_t*)0x7fff001feec2 = t817;
    *(uint8_t*)0x7fff001feec1 = t818;
    *(uint64_t*)0x7fff001feec0 = v6195;

    // 0x18057e930: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t819;
    *(uint8_t*)0x7fff001feee6 = t820;
    *(uint8_t*)0x7fff001feee5 = t821;
    *(uint8_t*)0x7fff001feee4 = t822;
    *(uint8_t*)0x7fff001feee3 = t823;
    *(uint8_t*)0x7fff001feee2 = t824;
    *(uint8_t*)0x7fff001feee1 = t825;
    *(uint64_t*)0x7fff001feee0 = v6214;

    // 0x18057e950: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v6243;

    // 0x18057e998: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t826;
    *(uint8_t*)0x7fff001fef66 = t827;
    *(uint8_t*)0x7fff001fef65 = t828;
    *(uint8_t*)0x7fff001fef64 = t829;
    *(uint8_t*)0x7fff001fef63 = t830;
    *(uint8_t*)0x7fff001fef62 = t831;
    *(uint8_t*)0x7fff001fef61 = t832;
    *(uint64_t*)0x7fff001fef60 = v6323;

    // 0x18057e9c7: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t833;
    *(uint8_t*)0x7fff001fef7e = t834;
    *(uint8_t*)0x7fff001fef7d = t835;
    *(uint8_t*)0x7fff001fef7c = t836;
    *(uint8_t*)0x7fff001fef7b = t837;
    *(uint8_t*)0x7fff001fef7a = t838;
    *(uint8_t*)0x7fff001fef79 = t839;
    *(uint64_t*)0x7fff001fef78 = v6358;

    // 0x18057e9ee: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6387;

    // 0x18057ea27: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t840;
    *(uint8_t*)0x7fff001fefbe = t841;
    *(uint8_t*)0x7fff001fefbd = t842;
    *(uint8_t*)0x7fff001fefbc = t843;
    *(uint8_t*)0x7fff001fefbb = t844;
    *(uint8_t*)0x7fff001fefba = t845;
    *(uint8_t*)0x7fff001fefb9 = t846;
    *(uint64_t*)0x7fff001fefb8 = v6433;

    // 0x18057eaa9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6560;

    // 0x1803d54e9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x1803d54ee;

    // 0x1803d54f6: call 0x180055e52
    *(uint64_t*)0x7fff001feff8 = 0x1803d54fb;

    // 0x180055e52: push r15
    *(uint8_t*)0x7fff001feff7 = t847;
    *(uint8_t*)0x7fff001feff6 = t848;
    *(uint8_t*)0x7fff001feff5 = t849;
    *(uint8_t*)0x7fff001feff4 = t850;
    *(uint8_t*)0x7fff001feff3 = t851;
    *(uint8_t*)0x7fff001feff2 = t852;
    *(uint8_t*)0x7fff001feff1 = t853;
    *(uint64_t*)0x7fff001feff0 = v6823;

    // 0x180055e54: push r14
    *(uint8_t*)0x7fff001fefef = t854;
    *(uint8_t*)0x7fff001fefee = t855;
    *(uint8_t*)0x7fff001fefed = t856;
    *(uint8_t*)0x7fff001fefec = t857;
    *(uint8_t*)0x7fff001fefeb = t858;
    *(uint8_t*)0x7fff001fefea = t859;
    *(uint8_t*)0x7fff001fefe9 = t860;
    *(uint64_t*)0x7fff001fefe8 = v6827;

    // 0x180055e56: push r13
    *(uint8_t*)0x7fff001fefe7 = t861;
    *(uint8_t*)0x7fff001fefe6 = t862;
    *(uint8_t*)0x7fff001fefe5 = t863;
    *(uint8_t*)0x7fff001fefe4 = t864;
    *(uint8_t*)0x7fff001fefe3 = t865;
    *(uint8_t*)0x7fff001fefe2 = t866;
    *(uint8_t*)0x7fff001fefe1 = t867;
    *(uint64_t*)0x7fff001fefe0 = v6847;

    // 0x180055e58: push r12
    *(uint64_t*)0x7fff001fefd8 = v6837;

    // 0x180055e5a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t868;
    *(uint8_t*)0x7fff001fefd6 = t869;
    *(uint8_t*)0x7fff001fefd5 = t870;
    *(uint8_t*)0x7fff001fefd4 = t871;
    *(uint8_t*)0x7fff001fefd3 = t872;
    *(uint8_t*)0x7fff001fefd2 = t873;
    *(uint8_t*)0x7fff001fefd1 = t874;
    *(uint64_t*)0x7fff001fefd0 = v6843;

    // 0x180055e5b: push rdi
    *(uint8_t*)0x7fff001fefcf = t875;
    *(uint8_t*)0x7fff001fefce = t876;
    *(uint8_t*)0x7fff001fefcd = t877;
    *(uint8_t*)0x7fff001fefcc = t878;
    *(uint8_t*)0x7fff001fefcb = t879;
    *(uint8_t*)0x7fff001fefca = t880;
    *(uint8_t*)0x7fff001fefc9 = t881;
    *(uint64_t*)0x7fff001fefc8 = v6801;

    // 0x180055e5c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t882;
    *(uint8_t*)0x7fff001fefc6 = t883;
    *(uint8_t*)0x7fff001fefc5 = t884;
    *(uint8_t*)0x7fff001fefc4 = t885;
    *(uint8_t*)0x7fff001fefc3 = t886;
    *(uint8_t*)0x7fff001fefc2 = t887;
    *(uint8_t*)0x7fff001fefc1 = t888;
    *(uint64_t*)0x7fff001fefc0 = v6857;

    // 0x180055e5d: push rbx
    *(uint8_t*)0x7fff001fefbf = t889;
    *(uint8_t*)0x7fff001fefbe = t890;
    *(uint8_t*)0x7fff001fefbd = t891;
    *(uint8_t*)0x7fff001fefbc = t892;
    *(uint8_t*)0x7fff001fefbb = t893;
    *(uint8_t*)0x7fff001fefba = t894;
    *(uint8_t*)0x7fff001fefb9 = t895;
    *(uint64_t*)0x7fff001fefb8 = v6835;

    // 0x180055e68: mov qword ptr [rsp + 0x40], rcx
    *(uint64_t*)0x7fff001feef0 = v6815;

    // 0x180055ebd: mov qword ptr [rsp + 0x100], rcx
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint8_t*)0x7fff001fefb3 = t900;
    *(uint8_t*)0x7fff001fefb2 = t901;
    *(uint8_t*)0x7fff001fefb1 = t902;
    *(uint64_t*)0x7fff001fefb0 = v7067;

    // 0x180055ec5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t903;

    // 0x180055ec8: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fef27 = t904;
    *(uint8_t*)0x7fff001fef26 = t905;
    *(uint8_t*)0x7fff001fef25 = t906;
    *(uint8_t*)0x7fff001fef24 = t907;
    *(uint8_t*)0x7fff001fef23 = t908;
    *(uint8_t*)0x7fff001fef22 = t909;
    *(uint8_t*)0x7fff001fef21 = t910;
    *(uint64_t*)0x7fff001fef20 = v7042;

    // 0x180055f0d: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef2f = t911;
    *(uint8_t*)0x7fff001fef2e = t912;
    *(uint8_t*)0x7fff001fef2d = t913;
    *(uint8_t*)0x7fff001fef2c = t914;
    *(uint8_t*)0x7fff001fef2b = t915;
    *(uint8_t*)0x7fff001fef2a = t916;
    *(uint8_t*)0x7fff001fef29 = t917;
    *(uint64_t*)0x7fff001fef28 = v7128;

    // 0x180055f48: mov qword ptr [rsp + 0xf8], rdx
    *(uint8_t*)0x7fff001fefaf = t918;
    *(uint8_t*)0x7fff001fefae = t919;
    *(uint8_t*)0x7fff001fefad = t920;
    *(uint8_t*)0x7fff001fefac = t921;
    *(uint8_t*)0x7fff001fefab = t922;
    *(uint8_t*)0x7fff001fefaa = t923;
    *(uint8_t*)0x7fff001fefa9 = t924;
    *(uint64_t*)0x7fff001fefa8 = v7169;

    // 0x180055f89: mov qword ptr [rsp + 0xe0], r8
    *(uint8_t*)0x7fff001fef97 = t925;
    *(uint8_t*)0x7fff001fef96 = t926;
    *(uint8_t*)0x7fff001fef95 = t927;
    *(uint8_t*)0x7fff001fef94 = t928;
    *(uint8_t*)0x7fff001fef93 = t929;
    *(uint8_t*)0x7fff001fef92 = t930;
    *(uint8_t*)0x7fff001fef91 = t931;
    *(uint64_t*)0x7fff001fef90 = v7217;

    // 0x180055fc7: mov qword ptr [rsp + 0xf0], r8
    *(uint8_t*)0x7fff001fefa7 = t932;
    *(uint8_t*)0x7fff001fefa6 = t933;
    *(uint8_t*)0x7fff001fefa5 = t934;
    *(uint8_t*)0x7fff001fefa4 = t935;
    *(uint8_t*)0x7fff001fefa3 = t936;
    *(uint8_t*)0x7fff001fefa2 = t937;
    *(uint8_t*)0x7fff001fefa1 = t938;
    *(uint64_t*)0x7fff001fefa0 = v7258;

    // 0x180055fe7: mov qword ptr [rsp + 0xd8], r8
    *(uint8_t*)0x7fff001fef8f = t939;
    *(uint8_t*)0x7fff001fef8e = t940;
    *(uint8_t*)0x7fff001fef8d = t941;
    *(uint8_t*)0x7fff001fef8c = t942;
    *(uint8_t*)0x7fff001fef8b = t943;
    *(uint8_t*)0x7fff001fef8a = t944;
    *(uint8_t*)0x7fff001fef89 = t945;
    *(uint64_t*)0x7fff001fef88 = v7284;

    // 0x180055ff9: mov qword ptr [rsp + 0xd0], r8
    *(uint8_t*)0x7fff001fef87 = t946;
    *(uint8_t*)0x7fff001fef86 = t947;
    *(uint8_t*)0x7fff001fef85 = t948;
    *(uint8_t*)0x7fff001fef84 = t949;
    *(uint8_t*)0x7fff001fef83 = t950;
    *(uint8_t*)0x7fff001fef82 = t951;
    *(uint8_t*)0x7fff001fef81 = t952;
    *(uint64_t*)0x7fff001fef80 = v7305;

    // 0x18005600b: mov qword ptr [rsp + 0xc8], r8
    *(uint8_t*)0x7fff001fef7f = t953;
    *(uint8_t*)0x7fff001fef7e = t954;
    *(uint8_t*)0x7fff001fef7d = t955;
    *(uint8_t*)0x7fff001fef7c = t956;
    *(uint8_t*)0x7fff001fef7b = t957;
    *(uint8_t*)0x7fff001fef7a = t958;
    *(uint8_t*)0x7fff001fef79 = t959;
    *(uint64_t*)0x7fff001fef78 = v7326;

    // 0x18005601d: mov qword ptr [rsp + 0xc0], r8
    *(uint8_t*)0x7fff001fef77 = t960;
    *(uint8_t*)0x7fff001fef76 = t961;
    *(uint8_t*)0x7fff001fef75 = t962;
    *(uint8_t*)0x7fff001fef74 = t963;
    *(uint8_t*)0x7fff001fef73 = t964;
    *(uint8_t*)0x7fff001fef72 = t965;
    *(uint8_t*)0x7fff001fef71 = t966;
    *(uint64_t*)0x7fff001fef70 = v7347;

    // 0x18005602f: mov qword ptr [rsp + 0xb8], r8
    *(uint8_t*)0x7fff001fef6f = t967;
    *(uint8_t*)0x7fff001fef6e = t968;
    *(uint8_t*)0x7fff001fef6d = t969;
    *(uint8_t*)0x7fff001fef6c = t970;
    *(uint8_t*)0x7fff001fef6b = t971;
    *(uint8_t*)0x7fff001fef6a = t972;
    *(uint8_t*)0x7fff001fef69 = t973;
    *(uint64_t*)0x7fff001fef68 = v7368;

    // 0x18005604f: mov qword ptr [rsp + 0xb0], r8
    *(uint8_t*)0x7fff001fef67 = t974;
    *(uint8_t*)0x7fff001fef66 = t975;
    *(uint8_t*)0x7fff001fef65 = t976;
    *(uint8_t*)0x7fff001fef64 = t977;
    *(uint8_t*)0x7fff001fef63 = t978;
    *(uint8_t*)0x7fff001fef62 = t979;
    *(uint8_t*)0x7fff001fef61 = t980;
    *(uint64_t*)0x7fff001fef60 = v7395;

    // 0x180056061: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fef5f = t981;
    *(uint8_t*)0x7fff001fef5e = t982;
    *(uint8_t*)0x7fff001fef5d = t983;
    *(uint8_t*)0x7fff001fef5c = t984;
    *(uint8_t*)0x7fff001fef5b = t985;
    *(uint8_t*)0x7fff001fef5a = t986;
    *(uint8_t*)0x7fff001fef59 = t987;
    *(uint64_t*)0x7fff001fef58 = v7416;

    // 0x18005606c: mov ecx, edx
    *(bytes<0>*)<sym> = t988;

    // 0x18005606e: and ecx, 0x3ffff
    *(bytes<0>*)<sym> = t989;

    // 0x180056074: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001feeff = t990;
    *(uint8_t*)0x7fff001feefe = t991;
    *(uint8_t*)0x7fff001feefd = t992;
    *(uint8_t*)0x7fff001feefc = t993;
    *(uint8_t*)0x7fff001feefb = t994;
    *(uint8_t*)0x7fff001feefa = t995;
    *(uint8_t*)0x7fff001feef9 = t996;
    *(uint64_t*)0x7fff001feef8 = v7441;

    // 0x18005607d: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fef07 = t997;
    *(uint8_t*)0x7fff001fef06 = t998;
    *(uint8_t*)0x7fff001fef05 = t999;
    *(uint8_t*)0x7fff001fef04 = t1000;
    *(uint8_t*)0x7fff001fef03 = t1001;
    *(uint8_t*)0x7fff001fef02 = t1002;
    *(uint8_t*)0x7fff001fef01 = t1003;
    *(uint64_t*)0x7fff001fef00 = v7459;

    // 0x180056088: mov qword ptr [rsp + 0x60], rdi
    *(uint8_t*)0x7fff001fef17 = t1004;
    *(uint8_t*)0x7fff001fef16 = t1005;
    *(uint8_t*)0x7fff001fef15 = t1006;
    *(uint8_t*)0x7fff001fef14 = t1007;
    *(uint8_t*)0x7fff001fef13 = t1008;
    *(uint8_t*)0x7fff001fef12 = t1009;
    *(uint8_t*)0x7fff001fef11 = t1010;
    *(uint64_t*)0x7fff001fef10 = v6983;

    // 0x18005608d: mov qword ptr [rsp + 0x80], r12
    *(uint8_t*)0x7fff001fef37 = t1011;
    *(uint8_t*)0x7fff001fef36 = t1012;
    *(uint8_t*)0x7fff001fef35 = t1013;
    *(uint8_t*)0x7fff001fef34 = t1014;
    *(uint8_t*)0x7fff001fef33 = t1015;
    *(uint8_t*)0x7fff001fef32 = t1016;
    *(uint8_t*)0x7fff001fef31 = t1017;
    *(uint64_t*)0x7fff001fef30 = v7154;

    // 0x180056095: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fef0f = t1018;
    *(uint8_t*)0x7fff001fef0e = t1019;
    *(uint8_t*)0x7fff001fef0d = t1020;
    *(uint8_t*)0x7fff001fef0c = t1021;
    *(uint8_t*)0x7fff001fef0b = t1022;
    *(uint8_t*)0x7fff001fef0a = t1023;
    *(uint8_t*)0x7fff001fef09 = t1024;
    *(uint64_t*)0x7fff001fef08 = v7435;

    // 0x18005609a: cmp qword ptr [rsp + 0x40], rax
    *(bytes<0>*)<sym> = t1025;

    // 0x18005609f: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v7027;

    // 0x1800565cc: mov ecx, r12d
    *(bytes<0>*)<sym> = t1026;

    // 0x1800565d2: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001feeff = t1027;
    *(uint8_t*)0x7fff001feefe = t1028;
    *(uint8_t*)0x7fff001feefd = t1029;
    *(uint8_t*)0x7fff001feefc = t1030;
    *(uint8_t*)0x7fff001feefb = t1031;
    *(uint8_t*)0x7fff001feefa = t1032;
    *(uint8_t*)0x7fff001feef9 = t1033;
    *(uint64_t*)0x7fff001feef8 = v7539;

    // 0x180056634: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001feef7 = t1034;
    *(uint8_t*)0x7fff001feef6 = t1035;
    *(uint8_t*)0x7fff001feef5 = t1036;
    *(uint8_t*)0x7fff001feef4 = t1037;
    *(uint8_t*)0x7fff001feef3 = t1038;
    *(uint8_t*)0x7fff001feef2 = t1039;
    *(uint8_t*)0x7fff001feef1 = t1040;
    *(uint64_t*)0x7fff001feef0 = v7609;

    // 0x18005663d: mov qword ptr [rsp + 0x60], rdi
    *(uint8_t*)0x7fff001fef17 = t1041;
    *(uint8_t*)0x7fff001fef16 = t1042;
    *(uint8_t*)0x7fff001fef15 = t1043;
    *(uint8_t*)0x7fff001fef14 = t1044;
    *(uint8_t*)0x7fff001fef13 = t1045;
    *(uint8_t*)0x7fff001fef12 = t1046;
    *(uint8_t*)0x7fff001fef11 = t1047;
    *(uint64_t*)0x7fff001fef10 = v7627;

    // 0x18005664d: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fef07 = t1048;
    *(uint8_t*)0x7fff001fef06 = t1049;
    *(uint8_t*)0x7fff001fef05 = t1050;
    *(uint8_t*)0x7fff001fef04 = t1051;
    *(uint8_t*)0x7fff001fef03 = t1052;
    *(uint8_t*)0x7fff001fef02 = t1053;
    *(uint8_t*)0x7fff001fef01 = t1054;
    *(uint64_t*)0x7fff001fef00 = v7645;

    // 0x180056655: mov qword ptr [rsp + 0x68], rax
    *(uint8_t*)0x7fff001fef1f = t1055;
    *(uint8_t*)0x7fff001fef1e = t1056;
    *(uint8_t*)0x7fff001fef1d = t1057;
    *(uint8_t*)0x7fff001fef1c = t1058;
    *(uint8_t*)0x7fff001fef1b = t1059;
    *(uint8_t*)0x7fff001fef1a = t1060;
    *(uint8_t*)0x7fff001fef19 = t1061;
    *(uint64_t*)0x7fff001fef18 = v7662;

    // 0x180056683: call 0x180291f30
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x80;
    *(uint8_t*)0x7fff001feeaa = 0x5;
    *(uint8_t*)0x7fff001feea9 = 0x66;
    *(uint64_t*)0x7fff001feea8 = 0x180056688;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t1062;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = t1063;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1064;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = t1065;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = t1066;

    // 0x180292379: test byte ptr [rip + 0x77e54], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = t1067;

    // 0x1802923b2: cmp r8, 0x80
    *(bytes<0>*)<sym> = t280;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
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

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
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

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t282;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint128_t*)0x7fff001fefd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint128_t*)0x7fff001fefe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint128_t*)0x7fff001feff0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint8_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint128_t*)0x7fff001ff000 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint8_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint128_t*)0x7fff001ff010 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t284;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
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

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t286;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t288;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint8_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint128_t*)0x7fff001ff160 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint128_t*)0x7fff001ff170 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint128_t*)0x7fff001ff190 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t290;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint8_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint128_t*)0x7fff001ff1c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint128_t*)0x7fff001ff1d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint8_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint128_t*)0x7fff001ff220 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint128_t*)0x7fff001ff230 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t292;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint8_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint128_t*)0x7fff001ff240 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint8_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint128_t*)0x7fff001ff250 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint8_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint128_t*)0x7fff001ff260 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint8_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint128_t*)0x7fff001ff270 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint8_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint128_t*)0x7fff001ff280 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint8_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint128_t*)0x7fff001ff290 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint8_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint128_t*)0x7fff001ff2a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint8_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint128_t*)0x7fff001ff2b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t294;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint8_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint128_t*)0x7fff001ff2c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint8_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint128_t*)0x7fff001ff2d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint8_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint128_t*)0x7fff001ff2e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint8_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint128_t*)0x7fff001ff2f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint8_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint128_t*)0x7fff001ff300 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint8_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint128_t*)0x7fff001ff320 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint8_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint128_t*)0x7fff001ff330 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t296;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint8_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint128_t*)0x7fff001ff340 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint8_t*)0x7fff001ff358 = 0x0;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint128_t*)0x7fff001ff350 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint8_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint128_t*)0x7fff001ff360 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff37f = 0x0;
    *(uint8_t*)0x7fff001ff37e = 0x0;
    *(uint8_t*)0x7fff001ff37d = 0x0;
    *(uint8_t*)0x7fff001ff37c = 0x0;
    *(uint8_t*)0x7fff001ff37b = 0x0;
    *(uint8_t*)0x7fff001ff37a = 0x0;
    *(uint8_t*)0x7fff001ff379 = 0x0;
    *(uint8_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint128_t*)0x7fff001ff370 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint8_t*)0x7fff001ff388 = 0x0;
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint128_t*)0x7fff001ff380 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint8_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint128_t*)0x7fff001ff390 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint8_t*)0x7fff001ff3a8 = 0x0;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint128_t*)0x7fff001ff3a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint8_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint128_t*)0x7fff001ff3b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t298;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint8_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint128_t*)0x7fff001ff3c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint8_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint128_t*)0x7fff001ff3d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint8_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint128_t*)0x7fff001ff3e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint8_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint128_t*)0x7fff001ff3f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint8_t*)0x7fff001ff408 = 0x0;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint128_t*)0x7fff001ff400 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint8_t*)0x7fff001ff418 = 0x0;
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint128_t*)0x7fff001ff410 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint8_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint128_t*)0x7fff001ff420 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint8_t*)0x7fff001ff438 = 0x0;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint128_t*)0x7fff001ff430 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t300;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint8_t*)0x7fff001ff448 = 0x0;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint128_t*)0x7fff001ff440 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff45f = 0x0;
    *(uint8_t*)0x7fff001ff45e = 0x0;
    *(uint8_t*)0x7fff001ff45d = 0x0;
    *(uint8_t*)0x7fff001ff45c = 0x0;
    *(uint8_t*)0x7fff001ff45b = 0x0;
    *(uint8_t*)0x7fff001ff45a = 0x0;
    *(uint8_t*)0x7fff001ff459 = 0x0;
    *(uint8_t*)0x7fff001ff458 = 0x0;
    *(uint8_t*)0x7fff001ff457 = 0x0;
    *(uint8_t*)0x7fff001ff456 = 0x0;
    *(uint8_t*)0x7fff001ff455 = 0x0;
    *(uint8_t*)0x7fff001ff454 = 0x0;
    *(uint8_t*)0x7fff001ff453 = 0x0;
    *(uint8_t*)0x7fff001ff452 = 0x0;
    *(uint8_t*)0x7fff001ff451 = 0x0;
    *(uint128_t*)0x7fff001ff450 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff46f = 0x0;
    *(uint8_t*)0x7fff001ff46e = 0x0;
    *(uint8_t*)0x7fff001ff46d = 0x0;
    *(uint8_t*)0x7fff001ff46c = 0x0;
    *(uint8_t*)0x7fff001ff46b = 0x0;
    *(uint8_t*)0x7fff001ff46a = 0x0;
    *(uint8_t*)0x7fff001ff469 = 0x0;
    *(uint8_t*)0x7fff001ff468 = 0x0;
    *(uint8_t*)0x7fff001ff467 = 0x0;
    *(uint8_t*)0x7fff001ff466 = 0x0;
    *(uint8_t*)0x7fff001ff465 = 0x0;
    *(uint8_t*)0x7fff001ff464 = 0x0;
    *(uint8_t*)0x7fff001ff463 = 0x0;
    *(uint8_t*)0x7fff001ff462 = 0x0;
    *(uint8_t*)0x7fff001ff461 = 0x0;
    *(uint128_t*)0x7fff001ff460 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint8_t*)0x7fff001ff478 = 0x0;
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint128_t*)0x7fff001ff470 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff48f = 0x0;
    *(uint8_t*)0x7fff001ff48e = 0x0;
    *(uint8_t*)0x7fff001ff48d = 0x0;
    *(uint8_t*)0x7fff001ff48c = 0x0;
    *(uint8_t*)0x7fff001ff48b = 0x0;
    *(uint8_t*)0x7fff001ff48a = 0x0;
    *(uint8_t*)0x7fff001ff489 = 0x0;
    *(uint8_t*)0x7fff001ff488 = 0x0;
    *(uint8_t*)0x7fff001ff487 = 0x0;
    *(uint8_t*)0x7fff001ff486 = 0x0;
    *(uint8_t*)0x7fff001ff485 = 0x0;
    *(uint8_t*)0x7fff001ff484 = 0x0;
    *(uint8_t*)0x7fff001ff483 = 0x0;
    *(uint8_t*)0x7fff001ff482 = 0x0;
    *(uint8_t*)0x7fff001ff481 = 0x0;
    *(uint128_t*)0x7fff001ff480 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff49f = 0x0;
    *(uint8_t*)0x7fff001ff49e = 0x0;
    *(uint8_t*)0x7fff001ff49d = 0x0;
    *(uint8_t*)0x7fff001ff49c = 0x0;
    *(uint8_t*)0x7fff001ff49b = 0x0;
    *(uint8_t*)0x7fff001ff49a = 0x0;
    *(uint8_t*)0x7fff001ff499 = 0x0;
    *(uint8_t*)0x7fff001ff498 = 0x0;
    *(uint8_t*)0x7fff001ff497 = 0x0;
    *(uint8_t*)0x7fff001ff496 = 0x0;
    *(uint8_t*)0x7fff001ff495 = 0x0;
    *(uint8_t*)0x7fff001ff494 = 0x0;
    *(uint8_t*)0x7fff001ff493 = 0x0;
    *(uint8_t*)0x7fff001ff492 = 0x0;
    *(uint8_t*)0x7fff001ff491 = 0x0;
    *(uint128_t*)0x7fff001ff490 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff4af = 0x0;
    *(uint8_t*)0x7fff001ff4ae = 0x0;
    *(uint8_t*)0x7fff001ff4ad = 0x0;
    *(uint8_t*)0x7fff001ff4ac = 0x0;
    *(uint8_t*)0x7fff001ff4ab = 0x0;
    *(uint8_t*)0x7fff001ff4aa = 0x0;
    *(uint8_t*)0x7fff001ff4a9 = 0x0;
    *(uint8_t*)0x7fff001ff4a8 = 0x0;
    *(uint8_t*)0x7fff001ff4a7 = 0x0;
    *(uint8_t*)0x7fff001ff4a6 = 0x0;
    *(uint8_t*)0x7fff001ff4a5 = 0x0;
    *(uint8_t*)0x7fff001ff4a4 = 0x0;
    *(uint8_t*)0x7fff001ff4a3 = 0x0;
    *(uint8_t*)0x7fff001ff4a2 = 0x0;
    *(uint8_t*)0x7fff001ff4a1 = 0x0;
    *(uint128_t*)0x7fff001ff4a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff4bf = 0x0;
    *(uint8_t*)0x7fff001ff4be = 0x0;
    *(uint8_t*)0x7fff001ff4bd = 0x0;
    *(uint8_t*)0x7fff001ff4bc = 0x0;
    *(uint8_t*)0x7fff001ff4bb = 0x0;
    *(uint8_t*)0x7fff001ff4ba = 0x0;
    *(uint8_t*)0x7fff001ff4b9 = 0x0;
    *(uint8_t*)0x7fff001ff4b8 = 0x0;
    *(uint8_t*)0x7fff001ff4b7 = 0x0;
    *(uint8_t*)0x7fff001ff4b6 = 0x0;
    *(uint8_t*)0x7fff001ff4b5 = 0x0;
    *(uint8_t*)0x7fff001ff4b4 = 0x0;
    *(uint8_t*)0x7fff001ff4b3 = 0x0;
    *(uint8_t*)0x7fff001ff4b2 = 0x0;
    *(uint8_t*)0x7fff001ff4b1 = 0x0;
    *(uint128_t*)0x7fff001ff4b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t302;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff4cf = 0x0;
    *(uint8_t*)0x7fff001ff4ce = 0x0;
    *(uint8_t*)0x7fff001ff4cd = 0x0;
    *(uint8_t*)0x7fff001ff4cc = 0x0;
    *(uint8_t*)0x7fff001ff4cb = 0x0;
    *(uint8_t*)0x7fff001ff4ca = 0x0;
    *(uint8_t*)0x7fff001ff4c9 = 0x0;
    *(uint8_t*)0x7fff001ff4c8 = 0x0;
    *(uint8_t*)0x7fff001ff4c7 = 0x0;
    *(uint8_t*)0x7fff001ff4c6 = 0x0;
    *(uint8_t*)0x7fff001ff4c5 = 0x0;
    *(uint8_t*)0x7fff001ff4c4 = 0x0;
    *(uint8_t*)0x7fff001ff4c3 = 0x0;
    *(uint8_t*)0x7fff001ff4c2 = 0x0;
    *(uint8_t*)0x7fff001ff4c1 = 0x0;
    *(uint128_t*)0x7fff001ff4c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff4df = 0x0;
    *(uint8_t*)0x7fff001ff4de = 0x0;
    *(uint8_t*)0x7fff001ff4dd = 0x0;
    *(uint8_t*)0x7fff001ff4dc = 0x0;
    *(uint8_t*)0x7fff001ff4db = 0x0;
    *(uint8_t*)0x7fff001ff4da = 0x0;
    *(uint8_t*)0x7fff001ff4d9 = 0x0;
    *(uint8_t*)0x7fff001ff4d8 = 0x0;
    *(uint8_t*)0x7fff001ff4d7 = 0x0;
    *(uint8_t*)0x7fff001ff4d6 = 0x0;
    *(uint8_t*)0x7fff001ff4d5 = 0x0;
    *(uint8_t*)0x7fff001ff4d4 = 0x0;
    *(uint8_t*)0x7fff001ff4d3 = 0x0;
    *(uint8_t*)0x7fff001ff4d2 = 0x0;
    *(uint8_t*)0x7fff001ff4d1 = 0x0;
    *(uint128_t*)0x7fff001ff4d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff4ef = 0x0;
    *(uint8_t*)0x7fff001ff4ee = 0x0;
    *(uint8_t*)0x7fff001ff4ed = 0x0;
    *(uint8_t*)0x7fff001ff4ec = 0x0;
    *(uint8_t*)0x7fff001ff4eb = 0x0;
    *(uint8_t*)0x7fff001ff4ea = 0x0;
    *(uint8_t*)0x7fff001ff4e9 = 0x0;
    *(uint8_t*)0x7fff001ff4e8 = 0x0;
    *(uint8_t*)0x7fff001ff4e7 = 0x0;
    *(uint8_t*)0x7fff001ff4e6 = 0x0;
    *(uint8_t*)0x7fff001ff4e5 = 0x0;
    *(uint8_t*)0x7fff001ff4e4 = 0x0;
    *(uint8_t*)0x7fff001ff4e3 = 0x0;
    *(uint8_t*)0x7fff001ff4e2 = 0x0;
    *(uint8_t*)0x7fff001ff4e1 = 0x0;
    *(uint128_t*)0x7fff001ff4e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff4ff = 0x0;
    *(uint8_t*)0x7fff001ff4fe = 0x0;
    *(uint8_t*)0x7fff001ff4fd = 0x0;
    *(uint8_t*)0x7fff001ff4fc = 0x0;
    *(uint8_t*)0x7fff001ff4fb = 0x0;
    *(uint8_t*)0x7fff001ff4fa = 0x0;
    *(uint8_t*)0x7fff001ff4f9 = 0x0;
    *(uint8_t*)0x7fff001ff4f8 = 0x0;
    *(uint8_t*)0x7fff001ff4f7 = 0x0;
    *(uint8_t*)0x7fff001ff4f6 = 0x0;
    *(uint8_t*)0x7fff001ff4f5 = 0x0;
    *(uint8_t*)0x7fff001ff4f4 = 0x0;
    *(uint8_t*)0x7fff001ff4f3 = 0x0;
    *(uint8_t*)0x7fff001ff4f2 = 0x0;
    *(uint8_t*)0x7fff001ff4f1 = 0x0;
    *(uint128_t*)0x7fff001ff4f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff50f = 0x0;
    *(uint8_t*)0x7fff001ff50e = 0x0;
    *(uint8_t*)0x7fff001ff50d = 0x0;
    *(uint8_t*)0x7fff001ff50c = 0x0;
    *(uint8_t*)0x7fff001ff50b = 0x0;
    *(uint8_t*)0x7fff001ff50a = 0x0;
    *(uint8_t*)0x7fff001ff509 = 0x0;
    *(uint8_t*)0x7fff001ff508 = 0x0;
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint128_t*)0x7fff001ff500 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff51f = 0x0;
    *(uint8_t*)0x7fff001ff51e = 0x0;
    *(uint8_t*)0x7fff001ff51d = 0x0;
    *(uint8_t*)0x7fff001ff51c = 0x0;
    *(uint8_t*)0x7fff001ff51b = 0x0;
    *(uint8_t*)0x7fff001ff51a = 0x0;
    *(uint8_t*)0x7fff001ff519 = 0x0;
    *(uint8_t*)0x7fff001ff518 = 0x0;
    *(uint8_t*)0x7fff001ff517 = 0x0;
    *(uint8_t*)0x7fff001ff516 = 0x0;
    *(uint8_t*)0x7fff001ff515 = 0x0;
    *(uint8_t*)0x7fff001ff514 = 0x0;
    *(uint8_t*)0x7fff001ff513 = 0x0;
    *(uint8_t*)0x7fff001ff512 = 0x0;
    *(uint8_t*)0x7fff001ff511 = 0x0;
    *(uint128_t*)0x7fff001ff510 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff52f = 0x0;
    *(uint8_t*)0x7fff001ff52e = 0x0;
    *(uint8_t*)0x7fff001ff52d = 0x0;
    *(uint8_t*)0x7fff001ff52c = 0x0;
    *(uint8_t*)0x7fff001ff52b = 0x0;
    *(uint8_t*)0x7fff001ff52a = 0x0;
    *(uint8_t*)0x7fff001ff529 = 0x0;
    *(uint8_t*)0x7fff001ff528 = 0x0;
    *(uint8_t*)0x7fff001ff527 = 0x0;
    *(uint8_t*)0x7fff001ff526 = 0x0;
    *(uint8_t*)0x7fff001ff525 = 0x0;
    *(uint8_t*)0x7fff001ff524 = 0x0;
    *(uint8_t*)0x7fff001ff523 = 0x0;
    *(uint8_t*)0x7fff001ff522 = 0x0;
    *(uint8_t*)0x7fff001ff521 = 0x0;
    *(uint128_t*)0x7fff001ff520 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff53f = 0x0;
    *(uint8_t*)0x7fff001ff53e = 0x0;
    *(uint8_t*)0x7fff001ff53d = 0x0;
    *(uint8_t*)0x7fff001ff53c = 0x0;
    *(uint8_t*)0x7fff001ff53b = 0x0;
    *(uint8_t*)0x7fff001ff53a = 0x0;
    *(uint8_t*)0x7fff001ff539 = 0x0;
    *(uint8_t*)0x7fff001ff538 = 0x0;
    *(uint8_t*)0x7fff001ff537 = 0x0;
    *(uint8_t*)0x7fff001ff536 = 0x0;
    *(uint8_t*)0x7fff001ff535 = 0x0;
    *(uint8_t*)0x7fff001ff534 = 0x0;
    *(uint8_t*)0x7fff001ff533 = 0x0;
    *(uint8_t*)0x7fff001ff532 = 0x0;
    *(uint8_t*)0x7fff001ff531 = 0x0;
    *(uint128_t*)0x7fff001ff530 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t304;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff54f = 0x0;
    *(uint8_t*)0x7fff001ff54e = 0x0;
    *(uint8_t*)0x7fff001ff54d = 0x0;
    *(uint8_t*)0x7fff001ff54c = 0x0;
    *(uint8_t*)0x7fff001ff54b = 0x0;
    *(uint8_t*)0x7fff001ff54a = 0x0;
    *(uint8_t*)0x7fff001ff549 = 0x0;
    *(uint8_t*)0x7fff001ff548 = 0x0;
    *(uint8_t*)0x7fff001ff547 = 0x0;
    *(uint8_t*)0x7fff001ff546 = 0x0;
    *(uint8_t*)0x7fff001ff545 = 0x0;
    *(uint8_t*)0x7fff001ff544 = 0x0;
    *(uint8_t*)0x7fff001ff543 = 0x0;
    *(uint8_t*)0x7fff001ff542 = 0x0;
    *(uint8_t*)0x7fff001ff541 = 0x0;
    *(uint128_t*)0x7fff001ff540 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff55f = 0x0;
    *(uint8_t*)0x7fff001ff55e = 0x0;
    *(uint8_t*)0x7fff001ff55d = 0x0;
    *(uint8_t*)0x7fff001ff55c = 0x0;
    *(uint8_t*)0x7fff001ff55b = 0x0;
    *(uint8_t*)0x7fff001ff55a = 0x0;
    *(uint8_t*)0x7fff001ff559 = 0x0;
    *(uint8_t*)0x7fff001ff558 = 0x0;
    *(uint8_t*)0x7fff001ff557 = 0x0;
    *(uint8_t*)0x7fff001ff556 = 0x0;
    *(uint8_t*)0x7fff001ff555 = 0x0;
    *(uint8_t*)0x7fff001ff554 = 0x0;
    *(uint8_t*)0x7fff001ff553 = 0x0;
    *(uint8_t*)0x7fff001ff552 = 0x0;
    *(uint8_t*)0x7fff001ff551 = 0x0;
    *(uint128_t*)0x7fff001ff550 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff56f = 0x0;
    *(uint8_t*)0x7fff001ff56e = 0x0;
    *(uint8_t*)0x7fff001ff56d = 0x0;
    *(uint8_t*)0x7fff001ff56c = 0x0;
    *(uint8_t*)0x7fff001ff56b = 0x0;
    *(uint8_t*)0x7fff001ff56a = 0x0;
    *(uint8_t*)0x7fff001ff569 = 0x0;
    *(uint8_t*)0x7fff001ff568 = 0x0;
    *(uint8_t*)0x7fff001ff567 = 0x0;
    *(uint8_t*)0x7fff001ff566 = 0x0;
    *(uint8_t*)0x7fff001ff565 = 0x0;
    *(uint8_t*)0x7fff001ff564 = 0x0;
    *(uint8_t*)0x7fff001ff563 = 0x0;
    *(uint8_t*)0x7fff001ff562 = 0x0;
    *(uint8_t*)0x7fff001ff561 = 0x0;
    *(uint128_t*)0x7fff001ff560 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff57f = 0x0;
    *(uint8_t*)0x7fff001ff57e = 0x0;
    *(uint8_t*)0x7fff001ff57d = 0x0;
    *(uint8_t*)0x7fff001ff57c = 0x0;
    *(uint8_t*)0x7fff001ff57b = 0x0;
    *(uint8_t*)0x7fff001ff57a = 0x0;
    *(uint8_t*)0x7fff001ff579 = 0x0;
    *(uint8_t*)0x7fff001ff578 = 0x0;
    *(uint8_t*)0x7fff001ff577 = 0x0;
    *(uint8_t*)0x7fff001ff576 = 0x0;
    *(uint8_t*)0x7fff001ff575 = 0x0;
    *(uint8_t*)0x7fff001ff574 = 0x0;
    *(uint8_t*)0x7fff001ff573 = 0x0;
    *(uint8_t*)0x7fff001ff572 = 0x0;
    *(uint8_t*)0x7fff001ff571 = 0x0;
    *(uint128_t*)0x7fff001ff570 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff58f = 0x0;
    *(uint8_t*)0x7fff001ff58e = 0x0;
    *(uint8_t*)0x7fff001ff58d = 0x0;
    *(uint8_t*)0x7fff001ff58c = 0x0;
    *(uint8_t*)0x7fff001ff58b = 0x0;
    *(uint8_t*)0x7fff001ff58a = 0x0;
    *(uint8_t*)0x7fff001ff589 = 0x0;
    *(uint8_t*)0x7fff001ff588 = 0x0;
    *(uint8_t*)0x7fff001ff587 = 0x0;
    *(uint8_t*)0x7fff001ff586 = 0x0;
    *(uint8_t*)0x7fff001ff585 = 0x0;
    *(uint8_t*)0x7fff001ff584 = 0x0;
    *(uint8_t*)0x7fff001ff583 = 0x0;
    *(uint8_t*)0x7fff001ff582 = 0x0;
    *(uint8_t*)0x7fff001ff581 = 0x0;
    *(uint128_t*)0x7fff001ff580 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff59f = 0x0;
    *(uint8_t*)0x7fff001ff59e = 0x0;
    *(uint8_t*)0x7fff001ff59d = 0x0;
    *(uint8_t*)0x7fff001ff59c = 0x0;
    *(uint8_t*)0x7fff001ff59b = 0x0;
    *(uint8_t*)0x7fff001ff59a = 0x0;
    *(uint8_t*)0x7fff001ff599 = 0x0;
    *(uint8_t*)0x7fff001ff598 = 0x0;
    *(uint8_t*)0x7fff001ff597 = 0x0;
    *(uint8_t*)0x7fff001ff596 = 0x0;
    *(uint8_t*)0x7fff001ff595 = 0x0;
    *(uint8_t*)0x7fff001ff594 = 0x0;
    *(uint8_t*)0x7fff001ff593 = 0x0;
    *(uint8_t*)0x7fff001ff592 = 0x0;
    *(uint8_t*)0x7fff001ff591 = 0x0;
    *(uint128_t*)0x7fff001ff590 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff5af = 0x0;
    *(uint8_t*)0x7fff001ff5ae = 0x0;
    *(uint8_t*)0x7fff001ff5ad = 0x0;
    *(uint8_t*)0x7fff001ff5ac = 0x0;
    *(uint8_t*)0x7fff001ff5ab = 0x0;
    *(uint8_t*)0x7fff001ff5aa = 0x0;
    *(uint8_t*)0x7fff001ff5a9 = 0x0;
    *(uint8_t*)0x7fff001ff5a8 = 0x0;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint128_t*)0x7fff001ff5a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff5bf = 0x0;
    *(uint8_t*)0x7fff001ff5be = 0x0;
    *(uint8_t*)0x7fff001ff5bd = 0x0;
    *(uint8_t*)0x7fff001ff5bc = 0x0;
    *(uint8_t*)0x7fff001ff5bb = 0x0;
    *(uint8_t*)0x7fff001ff5ba = 0x0;
    *(uint8_t*)0x7fff001ff5b9 = 0x0;
    *(uint8_t*)0x7fff001ff5b8 = 0x0;
    *(uint8_t*)0x7fff001ff5b7 = 0x0;
    *(uint8_t*)0x7fff001ff5b6 = 0x0;
    *(uint8_t*)0x7fff001ff5b5 = 0x0;
    *(uint8_t*)0x7fff001ff5b4 = 0x0;
    *(uint8_t*)0x7fff001ff5b3 = 0x0;
    *(uint8_t*)0x7fff001ff5b2 = 0x0;
    *(uint8_t*)0x7fff001ff5b1 = 0x0;
    *(uint128_t*)0x7fff001ff5b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t306;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff5cf = 0x0;
    *(uint8_t*)0x7fff001ff5ce = 0x0;
    *(uint8_t*)0x7fff001ff5cd = 0x0;
    *(uint8_t*)0x7fff001ff5cc = 0x0;
    *(uint8_t*)0x7fff001ff5cb = 0x0;
    *(uint8_t*)0x7fff001ff5ca = 0x0;
    *(uint8_t*)0x7fff001ff5c9 = 0x0;
    *(uint8_t*)0x7fff001ff5c8 = 0x0;
    *(uint8_t*)0x7fff001ff5c7 = 0x0;
    *(uint8_t*)0x7fff001ff5c6 = 0x0;
    *(uint8_t*)0x7fff001ff5c5 = 0x0;
    *(uint8_t*)0x7fff001ff5c4 = 0x0;
    *(uint8_t*)0x7fff001ff5c3 = 0x0;
    *(uint8_t*)0x7fff001ff5c2 = 0x0;
    *(uint8_t*)0x7fff001ff5c1 = 0x0;
    *(uint128_t*)0x7fff001ff5c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff5df = 0x0;
    *(uint8_t*)0x7fff001ff5de = 0x0;
    *(uint8_t*)0x7fff001ff5dd = 0x0;
    *(uint8_t*)0x7fff001ff5dc = 0x0;
    *(uint8_t*)0x7fff001ff5db = 0x0;
    *(uint8_t*)0x7fff001ff5da = 0x0;
    *(uint8_t*)0x7fff001ff5d9 = 0x0;
    *(uint8_t*)0x7fff001ff5d8 = 0x0;
    *(uint8_t*)0x7fff001ff5d7 = 0x0;
    *(uint8_t*)0x7fff001ff5d6 = 0x0;
    *(uint8_t*)0x7fff001ff5d5 = 0x0;
    *(uint8_t*)0x7fff001ff5d4 = 0x0;
    *(uint8_t*)0x7fff001ff5d3 = 0x0;
    *(uint8_t*)0x7fff001ff5d2 = 0x0;
    *(uint8_t*)0x7fff001ff5d1 = 0x0;
    *(uint128_t*)0x7fff001ff5d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint8_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint128_t*)0x7fff001ff5e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff5ff = 0x0;
    *(uint8_t*)0x7fff001ff5fe = 0x0;
    *(uint8_t*)0x7fff001ff5fd = 0x0;
    *(uint8_t*)0x7fff001ff5fc = 0x0;
    *(uint8_t*)0x7fff001ff5fb = 0x0;
    *(uint8_t*)0x7fff001ff5fa = 0x0;
    *(uint8_t*)0x7fff001ff5f9 = 0x0;
    *(uint8_t*)0x7fff001ff5f8 = 0x0;
    *(uint8_t*)0x7fff001ff5f7 = 0x0;
    *(uint8_t*)0x7fff001ff5f6 = 0x0;
    *(uint8_t*)0x7fff001ff5f5 = 0x0;
    *(uint8_t*)0x7fff001ff5f4 = 0x0;
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint128_t*)0x7fff001ff5f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff60f = 0x0;
    *(uint8_t*)0x7fff001ff60e = 0x0;
    *(uint8_t*)0x7fff001ff60d = 0x0;
    *(uint8_t*)0x7fff001ff60c = 0x0;
    *(uint8_t*)0x7fff001ff60b = 0x0;
    *(uint8_t*)0x7fff001ff60a = 0x0;
    *(uint8_t*)0x7fff001ff609 = 0x0;
    *(uint8_t*)0x7fff001ff608 = 0x0;
    *(uint8_t*)0x7fff001ff607 = 0x0;
    *(uint8_t*)0x7fff001ff606 = 0x0;
    *(uint8_t*)0x7fff001ff605 = 0x0;
    *(uint8_t*)0x7fff001ff604 = 0x0;
    *(uint8_t*)0x7fff001ff603 = 0x0;
    *(uint8_t*)0x7fff001ff602 = 0x0;
    *(uint8_t*)0x7fff001ff601 = 0x0;
    *(uint128_t*)0x7fff001ff600 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff61f = 0x0;
    *(uint8_t*)0x7fff001ff61e = 0x0;
    *(uint8_t*)0x7fff001ff61d = 0x0;
    *(uint8_t*)0x7fff001ff61c = 0x0;
    *(uint8_t*)0x7fff001ff61b = 0x0;
    *(uint8_t*)0x7fff001ff61a = 0x0;
    *(uint8_t*)0x7fff001ff619 = 0x0;
    *(uint8_t*)0x7fff001ff618 = 0x0;
    *(uint8_t*)0x7fff001ff617 = 0x0;
    *(uint8_t*)0x7fff001ff616 = 0x0;
    *(uint8_t*)0x7fff001ff615 = 0x0;
    *(uint8_t*)0x7fff001ff614 = 0x0;
    *(uint8_t*)0x7fff001ff613 = 0x0;
    *(uint8_t*)0x7fff001ff612 = 0x0;
    *(uint8_t*)0x7fff001ff611 = 0x0;
    *(uint128_t*)0x7fff001ff610 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff62f = 0x0;
    *(uint8_t*)0x7fff001ff62e = 0x0;
    *(uint8_t*)0x7fff001ff62d = 0x0;
    *(uint8_t*)0x7fff001ff62c = 0x0;
    *(uint8_t*)0x7fff001ff62b = 0x0;
    *(uint8_t*)0x7fff001ff62a = 0x0;
    *(uint8_t*)0x7fff001ff629 = 0x0;
    *(uint8_t*)0x7fff001ff628 = 0x0;
    *(uint8_t*)0x7fff001ff627 = 0x0;
    *(uint8_t*)0x7fff001ff626 = 0x0;
    *(uint8_t*)0x7fff001ff625 = 0x0;
    *(uint8_t*)0x7fff001ff624 = 0x0;
    *(uint8_t*)0x7fff001ff623 = 0x0;
    *(uint8_t*)0x7fff001ff622 = 0x0;
    *(uint8_t*)0x7fff001ff621 = 0x0;
    *(uint128_t*)0x7fff001ff620 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff63f = 0x0;
    *(uint8_t*)0x7fff001ff63e = 0x0;
    *(uint8_t*)0x7fff001ff63d = 0x0;
    *(uint8_t*)0x7fff001ff63c = 0x0;
    *(uint8_t*)0x7fff001ff63b = 0x0;
    *(uint8_t*)0x7fff001ff63a = 0x0;
    *(uint8_t*)0x7fff001ff639 = 0x0;
    *(uint8_t*)0x7fff001ff638 = 0x0;
    *(uint8_t*)0x7fff001ff637 = 0x0;
    *(uint8_t*)0x7fff001ff636 = 0x0;
    *(uint8_t*)0x7fff001ff635 = 0x0;
    *(uint8_t*)0x7fff001ff634 = 0x0;
    *(uint8_t*)0x7fff001ff633 = 0x0;
    *(uint8_t*)0x7fff001ff632 = 0x0;
    *(uint8_t*)0x7fff001ff631 = 0x0;
    *(uint128_t*)0x7fff001ff630 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t308;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff64f = 0x0;
    *(uint8_t*)0x7fff001ff64e = 0x0;
    *(uint8_t*)0x7fff001ff64d = 0x0;
    *(uint8_t*)0x7fff001ff64c = 0x0;
    *(uint8_t*)0x7fff001ff64b = 0x0;
    *(uint8_t*)0x7fff001ff64a = 0x0;
    *(uint8_t*)0x7fff001ff649 = 0x0;
    *(uint8_t*)0x7fff001ff648 = 0x0;
    *(uint8_t*)0x7fff001ff647 = 0x0;
    *(uint8_t*)0x7fff001ff646 = 0x0;
    *(uint8_t*)0x7fff001ff645 = 0x0;
    *(uint8_t*)0x7fff001ff644 = 0x0;
    *(uint8_t*)0x7fff001ff643 = 0x0;
    *(uint8_t*)0x7fff001ff642 = 0x0;
    *(uint8_t*)0x7fff001ff641 = 0x0;
    *(uint128_t*)0x7fff001ff640 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff65f = 0x0;
    *(uint8_t*)0x7fff001ff65e = 0x0;
    *(uint8_t*)0x7fff001ff65d = 0x0;
    *(uint8_t*)0x7fff001ff65c = 0x0;
    *(uint8_t*)0x7fff001ff65b = 0x0;
    *(uint8_t*)0x7fff001ff65a = 0x0;
    *(uint8_t*)0x7fff001ff659 = 0x0;
    *(uint8_t*)0x7fff001ff658 = 0x0;
    *(uint8_t*)0x7fff001ff657 = 0x0;
    *(uint8_t*)0x7fff001ff656 = 0x0;
    *(uint8_t*)0x7fff001ff655 = 0x0;
    *(uint8_t*)0x7fff001ff654 = 0x0;
    *(uint8_t*)0x7fff001ff653 = 0x0;
    *(uint8_t*)0x7fff001ff652 = 0x0;
    *(uint8_t*)0x7fff001ff651 = 0x0;
    *(uint128_t*)0x7fff001ff650 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff66f = 0x0;
    *(uint8_t*)0x7fff001ff66e = 0x0;
    *(uint8_t*)0x7fff001ff66d = 0x0;
    *(uint8_t*)0x7fff001ff66c = 0x0;
    *(uint8_t*)0x7fff001ff66b = 0x0;
    *(uint8_t*)0x7fff001ff66a = 0x0;
    *(uint8_t*)0x7fff001ff669 = 0x0;
    *(uint8_t*)0x7fff001ff668 = 0x0;
    *(uint8_t*)0x7fff001ff667 = 0x0;
    *(uint8_t*)0x7fff001ff666 = 0x0;
    *(uint8_t*)0x7fff001ff665 = 0x0;
    *(uint8_t*)0x7fff001ff664 = 0x0;
    *(uint8_t*)0x7fff001ff663 = 0x0;
    *(uint8_t*)0x7fff001ff662 = 0x0;
    *(uint8_t*)0x7fff001ff661 = 0x0;
    *(uint128_t*)0x7fff001ff660 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff67f = 0x0;
    *(uint8_t*)0x7fff001ff67e = 0x0;
    *(uint8_t*)0x7fff001ff67d = 0x0;
    *(uint8_t*)0x7fff001ff67c = 0x0;
    *(uint8_t*)0x7fff001ff67b = 0x0;
    *(uint8_t*)0x7fff001ff67a = 0x0;
    *(uint8_t*)0x7fff001ff679 = 0x0;
    *(uint8_t*)0x7fff001ff678 = 0x0;
    *(uint8_t*)0x7fff001ff677 = 0x0;
    *(uint8_t*)0x7fff001ff676 = 0x0;
    *(uint8_t*)0x7fff001ff675 = 0x0;
    *(uint8_t*)0x7fff001ff674 = 0x0;
    *(uint8_t*)0x7fff001ff673 = 0x0;
    *(uint8_t*)0x7fff001ff672 = 0x0;
    *(uint8_t*)0x7fff001ff671 = 0x0;
    *(uint128_t*)0x7fff001ff670 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff68f = 0x0;
    *(uint8_t*)0x7fff001ff68e = 0x0;
    *(uint8_t*)0x7fff001ff68d = 0x0;
    *(uint8_t*)0x7fff001ff68c = 0x0;
    *(uint8_t*)0x7fff001ff68b = 0x0;
    *(uint8_t*)0x7fff001ff68a = 0x0;
    *(uint8_t*)0x7fff001ff689 = 0x0;
    *(uint8_t*)0x7fff001ff688 = 0x0;
    *(uint8_t*)0x7fff001ff687 = 0x0;
    *(uint8_t*)0x7fff001ff686 = 0x0;
    *(uint8_t*)0x7fff001ff685 = 0x0;
    *(uint8_t*)0x7fff001ff684 = 0x0;
    *(uint8_t*)0x7fff001ff683 = 0x0;
    *(uint8_t*)0x7fff001ff682 = 0x0;
    *(uint8_t*)0x7fff001ff681 = 0x0;
    *(uint128_t*)0x7fff001ff680 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff69f = 0x0;
    *(uint8_t*)0x7fff001ff69e = 0x0;
    *(uint8_t*)0x7fff001ff69d = 0x0;
    *(uint8_t*)0x7fff001ff69c = 0x0;
    *(uint8_t*)0x7fff001ff69b = 0x0;
    *(uint8_t*)0x7fff001ff69a = 0x0;
    *(uint8_t*)0x7fff001ff699 = 0x0;
    *(uint8_t*)0x7fff001ff698 = 0x0;
    *(uint8_t*)0x7fff001ff697 = 0x0;
    *(uint8_t*)0x7fff001ff696 = 0x0;
    *(uint8_t*)0x7fff001ff695 = 0x0;
    *(uint8_t*)0x7fff001ff694 = 0x0;
    *(uint8_t*)0x7fff001ff693 = 0x0;
    *(uint8_t*)0x7fff001ff692 = 0x0;
    *(uint8_t*)0x7fff001ff691 = 0x0;
    *(uint128_t*)0x7fff001ff690 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff6af = 0x0;
    *(uint8_t*)0x7fff001ff6ae = 0x0;
    *(uint8_t*)0x7fff001ff6ad = 0x0;
    *(uint8_t*)0x7fff001ff6ac = 0x0;
    *(uint8_t*)0x7fff001ff6ab = 0x0;
    *(uint8_t*)0x7fff001ff6aa = 0x0;
    *(uint8_t*)0x7fff001ff6a9 = 0x0;
    *(uint8_t*)0x7fff001ff6a8 = 0x0;
    *(uint8_t*)0x7fff001ff6a7 = 0x0;
    *(uint8_t*)0x7fff001ff6a6 = 0x0;
    *(uint8_t*)0x7fff001ff6a5 = 0x0;
    *(uint8_t*)0x7fff001ff6a4 = 0x0;
    *(uint8_t*)0x7fff001ff6a3 = 0x0;
    *(uint8_t*)0x7fff001ff6a2 = 0x0;
    *(uint8_t*)0x7fff001ff6a1 = 0x0;
    *(uint128_t*)0x7fff001ff6a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff6bf = 0x0;
    *(uint8_t*)0x7fff001ff6be = 0x0;
    *(uint8_t*)0x7fff001ff6bd = 0x0;
    *(uint8_t*)0x7fff001ff6bc = 0x0;
    *(uint8_t*)0x7fff001ff6bb = 0x0;
    *(uint8_t*)0x7fff001ff6ba = 0x0;
    *(uint8_t*)0x7fff001ff6b9 = 0x0;
    *(uint8_t*)0x7fff001ff6b8 = 0x0;
    *(uint8_t*)0x7fff001ff6b7 = 0x0;
    *(uint8_t*)0x7fff001ff6b6 = 0x0;
    *(uint8_t*)0x7fff001ff6b5 = 0x0;
    *(uint8_t*)0x7fff001ff6b4 = 0x0;
    *(uint8_t*)0x7fff001ff6b3 = 0x0;
    *(uint8_t*)0x7fff001ff6b2 = 0x0;
    *(uint8_t*)0x7fff001ff6b1 = 0x0;
    *(uint128_t*)0x7fff001ff6b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t310;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff6cf = 0x0;
    *(uint8_t*)0x7fff001ff6ce = 0x0;
    *(uint8_t*)0x7fff001ff6cd = 0x0;
    *(uint8_t*)0x7fff001ff6cc = 0x0;
    *(uint8_t*)0x7fff001ff6cb = 0x0;
    *(uint8_t*)0x7fff001ff6ca = 0x0;
    *(uint8_t*)0x7fff001ff6c9 = 0x0;
    *(uint8_t*)0x7fff001ff6c8 = 0x0;
    *(uint8_t*)0x7fff001ff6c7 = 0x0;
    *(uint8_t*)0x7fff001ff6c6 = 0x0;
    *(uint8_t*)0x7fff001ff6c5 = 0x0;
    *(uint8_t*)0x7fff001ff6c4 = 0x0;
    *(uint8_t*)0x7fff001ff6c3 = 0x0;
    *(uint8_t*)0x7fff001ff6c2 = 0x0;
    *(uint8_t*)0x7fff001ff6c1 = 0x0;
    *(uint128_t*)0x7fff001ff6c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff6df = 0x0;
    *(uint8_t*)0x7fff001ff6de = 0x0;
    *(uint8_t*)0x7fff001ff6dd = 0x0;
    *(uint8_t*)0x7fff001ff6dc = 0x0;
    *(uint8_t*)0x7fff001ff6db = 0x0;
    *(uint8_t*)0x7fff001ff6da = 0x0;
    *(uint8_t*)0x7fff001ff6d9 = 0x0;
    *(uint8_t*)0x7fff001ff6d8 = 0x0;
    *(uint8_t*)0x7fff001ff6d7 = 0x0;
    *(uint8_t*)0x7fff001ff6d6 = 0x0;
    *(uint8_t*)0x7fff001ff6d5 = 0x0;
    *(uint8_t*)0x7fff001ff6d4 = 0x0;
    *(uint8_t*)0x7fff001ff6d3 = 0x0;
    *(uint8_t*)0x7fff001ff6d2 = 0x0;
    *(uint8_t*)0x7fff001ff6d1 = 0x0;
    *(uint128_t*)0x7fff001ff6d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff6ef = 0x0;
    *(uint8_t*)0x7fff001ff6ee = 0x0;
    *(uint8_t*)0x7fff001ff6ed = 0x0;
    *(uint8_t*)0x7fff001ff6ec = 0x0;
    *(uint8_t*)0x7fff001ff6eb = 0x0;
    *(uint8_t*)0x7fff001ff6ea = 0x0;
    *(uint8_t*)0x7fff001ff6e9 = 0x0;
    *(uint8_t*)0x7fff001ff6e8 = 0x0;
    *(uint8_t*)0x7fff001ff6e7 = 0x0;
    *(uint8_t*)0x7fff001ff6e6 = 0x0;
    *(uint8_t*)0x7fff001ff6e5 = 0x0;
    *(uint8_t*)0x7fff001ff6e4 = 0x0;
    *(uint8_t*)0x7fff001ff6e3 = 0x0;
    *(uint8_t*)0x7fff001ff6e2 = 0x0;
    *(uint8_t*)0x7fff001ff6e1 = 0x0;
    *(uint128_t*)0x7fff001ff6e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff6ff = 0x0;
    *(uint8_t*)0x7fff001ff6fe = 0x0;
    *(uint8_t*)0x7fff001ff6fd = 0x0;
    *(uint8_t*)0x7fff001ff6fc = 0x0;
    *(uint8_t*)0x7fff001ff6fb = 0x0;
    *(uint8_t*)0x7fff001ff6fa = 0x0;
    *(uint8_t*)0x7fff001ff6f9 = 0x0;
    *(uint8_t*)0x7fff001ff6f8 = 0x0;
    *(uint8_t*)0x7fff001ff6f7 = 0x0;
    *(uint8_t*)0x7fff001ff6f6 = 0x0;
    *(uint8_t*)0x7fff001ff6f5 = 0x0;
    *(uint8_t*)0x7fff001ff6f4 = 0x0;
    *(uint8_t*)0x7fff001ff6f3 = 0x0;
    *(uint8_t*)0x7fff001ff6f2 = 0x0;
    *(uint8_t*)0x7fff001ff6f1 = 0x0;
    *(uint128_t*)0x7fff001ff6f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff70f = 0x0;
    *(uint8_t*)0x7fff001ff70e = 0x0;
    *(uint8_t*)0x7fff001ff70d = 0x0;
    *(uint8_t*)0x7fff001ff70c = 0x0;
    *(uint8_t*)0x7fff001ff70b = 0x0;
    *(uint8_t*)0x7fff001ff70a = 0x0;
    *(uint8_t*)0x7fff001ff709 = 0x0;
    *(uint8_t*)0x7fff001ff708 = 0x0;
    *(uint8_t*)0x7fff001ff707 = 0x0;
    *(uint8_t*)0x7fff001ff706 = 0x0;
    *(uint8_t*)0x7fff001ff705 = 0x0;
    *(uint8_t*)0x7fff001ff704 = 0x0;
    *(uint8_t*)0x7fff001ff703 = 0x0;
    *(uint8_t*)0x7fff001ff702 = 0x0;
    *(uint8_t*)0x7fff001ff701 = 0x0;
    *(uint128_t*)0x7fff001ff700 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff71f = 0x0;
    *(uint8_t*)0x7fff001ff71e = 0x0;
    *(uint8_t*)0x7fff001ff71d = 0x0;
    *(uint8_t*)0x7fff001ff71c = 0x0;
    *(uint8_t*)0x7fff001ff71b = 0x0;
    *(uint8_t*)0x7fff001ff71a = 0x0;
    *(uint8_t*)0x7fff001ff719 = 0x0;
    *(uint8_t*)0x7fff001ff718 = 0x0;
    *(uint8_t*)0x7fff001ff717 = 0x0;
    *(uint8_t*)0x7fff001ff716 = 0x0;
    *(uint8_t*)0x7fff001ff715 = 0x0;
    *(uint8_t*)0x7fff001ff714 = 0x0;
    *(uint8_t*)0x7fff001ff713 = 0x0;
    *(uint8_t*)0x7fff001ff712 = 0x0;
    *(uint8_t*)0x7fff001ff711 = 0x0;
    *(uint128_t*)0x7fff001ff710 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff72f = 0x0;
    *(uint8_t*)0x7fff001ff72e = 0x0;
    *(uint8_t*)0x7fff001ff72d = 0x0;
    *(uint8_t*)0x7fff001ff72c = 0x0;
    *(uint8_t*)0x7fff001ff72b = 0x0;
    *(uint8_t*)0x7fff001ff72a = 0x0;
    *(uint8_t*)0x7fff001ff729 = 0x0;
    *(uint8_t*)0x7fff001ff728 = 0x0;
    *(uint8_t*)0x7fff001ff727 = 0x0;
    *(uint8_t*)0x7fff001ff726 = 0x0;
    *(uint8_t*)0x7fff001ff725 = 0x0;
    *(uint8_t*)0x7fff001ff724 = 0x0;
    *(uint8_t*)0x7fff001ff723 = 0x0;
    *(uint8_t*)0x7fff001ff722 = 0x0;
    *(uint8_t*)0x7fff001ff721 = 0x0;
    *(uint128_t*)0x7fff001ff720 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff73f = 0x0;
    *(uint8_t*)0x7fff001ff73e = 0x0;
    *(uint8_t*)0x7fff001ff73d = 0x0;
    *(uint8_t*)0x7fff001ff73c = 0x0;
    *(uint8_t*)0x7fff001ff73b = 0x0;
    *(uint8_t*)0x7fff001ff73a = 0x0;
    *(uint8_t*)0x7fff001ff739 = 0x0;
    *(uint8_t*)0x7fff001ff738 = 0x0;
    *(uint8_t*)0x7fff001ff737 = 0x0;
    *(uint8_t*)0x7fff001ff736 = 0x0;
    *(uint8_t*)0x7fff001ff735 = 0x0;
    *(uint8_t*)0x7fff001ff734 = 0x0;
    *(uint8_t*)0x7fff001ff733 = 0x0;
    *(uint8_t*)0x7fff001ff732 = 0x0;
    *(uint8_t*)0x7fff001ff731 = 0x0;
    *(uint128_t*)0x7fff001ff730 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t312;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff74f = 0x0;
    *(uint8_t*)0x7fff001ff74e = 0x0;
    *(uint8_t*)0x7fff001ff74d = 0x0;
    *(uint8_t*)0x7fff001ff74c = 0x0;
    *(uint8_t*)0x7fff001ff74b = 0x0;
    *(uint8_t*)0x7fff001ff74a = 0x0;
    *(uint8_t*)0x7fff001ff749 = 0x0;
    *(uint8_t*)0x7fff001ff748 = 0x0;
    *(uint8_t*)0x7fff001ff747 = 0x0;
    *(uint8_t*)0x7fff001ff746 = 0x0;
    *(uint8_t*)0x7fff001ff745 = 0x0;
    *(uint8_t*)0x7fff001ff744 = 0x0;
    *(uint8_t*)0x7fff001ff743 = 0x0;
    *(uint8_t*)0x7fff001ff742 = 0x0;
    *(uint8_t*)0x7fff001ff741 = 0x0;
    *(uint128_t*)0x7fff001ff740 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff75f = 0x0;
    *(uint8_t*)0x7fff001ff75e = 0x0;
    *(uint8_t*)0x7fff001ff75d = 0x0;
    *(uint8_t*)0x7fff001ff75c = 0x0;
    *(uint8_t*)0x7fff001ff75b = 0x0;
    *(uint8_t*)0x7fff001ff75a = 0x0;
    *(uint8_t*)0x7fff001ff759 = 0x0;
    *(uint8_t*)0x7fff001ff758 = 0x0;
    *(uint8_t*)0x7fff001ff757 = 0x0;
    *(uint8_t*)0x7fff001ff756 = 0x0;
    *(uint8_t*)0x7fff001ff755 = 0x0;
    *(uint8_t*)0x7fff001ff754 = 0x0;
    *(uint8_t*)0x7fff001ff753 = 0x0;
    *(uint8_t*)0x7fff001ff752 = 0x0;
    *(uint8_t*)0x7fff001ff751 = 0x0;
    *(uint128_t*)0x7fff001ff750 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff76f = 0x0;
    *(uint8_t*)0x7fff001ff76e = 0x0;
    *(uint8_t*)0x7fff001ff76d = 0x0;
    *(uint8_t*)0x7fff001ff76c = 0x0;
    *(uint8_t*)0x7fff001ff76b = 0x0;
    *(uint8_t*)0x7fff001ff76a = 0x0;
    *(uint8_t*)0x7fff001ff769 = 0x0;
    *(uint8_t*)0x7fff001ff768 = 0x0;
    *(uint8_t*)0x7fff001ff767 = 0x0;
    *(uint8_t*)0x7fff001ff766 = 0x0;
    *(uint8_t*)0x7fff001ff765 = 0x0;
    *(uint8_t*)0x7fff001ff764 = 0x0;
    *(uint8_t*)0x7fff001ff763 = 0x0;
    *(uint8_t*)0x7fff001ff762 = 0x0;
    *(uint8_t*)0x7fff001ff761 = 0x0;
    *(uint128_t*)0x7fff001ff760 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff77f = 0x0;
    *(uint8_t*)0x7fff001ff77e = 0x0;
    *(uint8_t*)0x7fff001ff77d = 0x0;
    *(uint8_t*)0x7fff001ff77c = 0x0;
    *(uint8_t*)0x7fff001ff77b = 0x0;
    *(uint8_t*)0x7fff001ff77a = 0x0;
    *(uint8_t*)0x7fff001ff779 = 0x0;
    *(uint8_t*)0x7fff001ff778 = 0x0;
    *(uint8_t*)0x7fff001ff777 = 0x0;
    *(uint8_t*)0x7fff001ff776 = 0x0;
    *(uint8_t*)0x7fff001ff775 = 0x0;
    *(uint8_t*)0x7fff001ff774 = 0x0;
    *(uint8_t*)0x7fff001ff773 = 0x0;
    *(uint8_t*)0x7fff001ff772 = 0x0;
    *(uint8_t*)0x7fff001ff771 = 0x0;
    *(uint128_t*)0x7fff001ff770 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff78f = 0x0;
    *(uint8_t*)0x7fff001ff78e = 0x0;
    *(uint8_t*)0x7fff001ff78d = 0x0;
    *(uint8_t*)0x7fff001ff78c = 0x0;
    *(uint8_t*)0x7fff001ff78b = 0x0;
    *(uint8_t*)0x7fff001ff78a = 0x0;
    *(uint8_t*)0x7fff001ff789 = 0x0;
    *(uint8_t*)0x7fff001ff788 = 0x0;
    *(uint8_t*)0x7fff001ff787 = 0x0;
    *(uint8_t*)0x7fff001ff786 = 0x0;
    *(uint8_t*)0x7fff001ff785 = 0x0;
    *(uint8_t*)0x7fff001ff784 = 0x0;
    *(uint8_t*)0x7fff001ff783 = 0x0;
    *(uint8_t*)0x7fff001ff782 = 0x0;
    *(uint8_t*)0x7fff001ff781 = 0x0;
    *(uint128_t*)0x7fff001ff780 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff79f = 0x0;
    *(uint8_t*)0x7fff001ff79e = 0x0;
    *(uint8_t*)0x7fff001ff79d = 0x0;
    *(uint8_t*)0x7fff001ff79c = 0x0;
    *(uint8_t*)0x7fff001ff79b = 0x0;
    *(uint8_t*)0x7fff001ff79a = 0x0;
    *(uint8_t*)0x7fff001ff799 = 0x0;
    *(uint8_t*)0x7fff001ff798 = 0x0;
    *(uint8_t*)0x7fff001ff797 = 0x0;
    *(uint8_t*)0x7fff001ff796 = 0x0;
    *(uint8_t*)0x7fff001ff795 = 0x0;
    *(uint8_t*)0x7fff001ff794 = 0x0;
    *(uint8_t*)0x7fff001ff793 = 0x0;
    *(uint8_t*)0x7fff001ff792 = 0x0;
    *(uint8_t*)0x7fff001ff791 = 0x0;
    *(uint128_t*)0x7fff001ff790 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff7af = 0x0;
    *(uint8_t*)0x7fff001ff7ae = 0x0;
    *(uint8_t*)0x7fff001ff7ad = 0x0;
    *(uint8_t*)0x7fff001ff7ac = 0x0;
    *(uint8_t*)0x7fff001ff7ab = 0x0;
    *(uint8_t*)0x7fff001ff7aa = 0x0;
    *(uint8_t*)0x7fff001ff7a9 = 0x0;
    *(uint8_t*)0x7fff001ff7a8 = 0x0;
    *(uint8_t*)0x7fff001ff7a7 = 0x0;
    *(uint8_t*)0x7fff001ff7a6 = 0x0;
    *(uint8_t*)0x7fff001ff7a5 = 0x0;
    *(uint8_t*)0x7fff001ff7a4 = 0x0;
    *(uint8_t*)0x7fff001ff7a3 = 0x0;
    *(uint8_t*)0x7fff001ff7a2 = 0x0;
    *(uint8_t*)0x7fff001ff7a1 = 0x0;
    *(uint128_t*)0x7fff001ff7a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff7bf = 0x0;
    *(uint8_t*)0x7fff001ff7be = 0x0;
    *(uint8_t*)0x7fff001ff7bd = 0x0;
    *(uint8_t*)0x7fff001ff7bc = 0x0;
    *(uint8_t*)0x7fff001ff7bb = 0x0;
    *(uint8_t*)0x7fff001ff7ba = 0x0;
    *(uint8_t*)0x7fff001ff7b9 = 0x0;
    *(uint8_t*)0x7fff001ff7b8 = 0x0;
    *(uint8_t*)0x7fff001ff7b7 = 0x0;
    *(uint8_t*)0x7fff001ff7b6 = 0x0;
    *(uint8_t*)0x7fff001ff7b5 = 0x0;
    *(uint8_t*)0x7fff001ff7b4 = 0x0;
    *(uint8_t*)0x7fff001ff7b3 = 0x0;
    *(uint8_t*)0x7fff001ff7b2 = 0x0;
    *(uint8_t*)0x7fff001ff7b1 = 0x0;
    *(uint128_t*)0x7fff001ff7b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t314;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff7cf = 0x0;
    *(uint8_t*)0x7fff001ff7ce = 0x0;
    *(uint8_t*)0x7fff001ff7cd = 0x0;
    *(uint8_t*)0x7fff001ff7cc = 0x0;
    *(uint8_t*)0x7fff001ff7cb = 0x0;
    *(uint8_t*)0x7fff001ff7ca = 0x0;
    *(uint8_t*)0x7fff001ff7c9 = 0x0;
    *(uint8_t*)0x7fff001ff7c8 = 0x0;
    *(uint8_t*)0x7fff001ff7c7 = 0x0;
    *(uint8_t*)0x7fff001ff7c6 = 0x0;
    *(uint8_t*)0x7fff001ff7c5 = 0x0;
    *(uint8_t*)0x7fff001ff7c4 = 0x0;
    *(uint8_t*)0x7fff001ff7c3 = 0x0;
    *(uint8_t*)0x7fff001ff7c2 = 0x0;
    *(uint8_t*)0x7fff001ff7c1 = 0x0;
    *(uint128_t*)0x7fff001ff7c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff7df = 0x0;
    *(uint8_t*)0x7fff001ff7de = 0x0;
    *(uint8_t*)0x7fff001ff7dd = 0x0;
    *(uint8_t*)0x7fff001ff7dc = 0x0;
    *(uint8_t*)0x7fff001ff7db = 0x0;
    *(uint8_t*)0x7fff001ff7da = 0x0;
    *(uint8_t*)0x7fff001ff7d9 = 0x0;
    *(uint8_t*)0x7fff001ff7d8 = 0x0;
    *(uint8_t*)0x7fff001ff7d7 = 0x0;
    *(uint8_t*)0x7fff001ff7d6 = 0x0;
    *(uint8_t*)0x7fff001ff7d5 = 0x0;
    *(uint8_t*)0x7fff001ff7d4 = 0x0;
    *(uint8_t*)0x7fff001ff7d3 = 0x0;
    *(uint8_t*)0x7fff001ff7d2 = 0x0;
    *(uint8_t*)0x7fff001ff7d1 = 0x0;
    *(uint128_t*)0x7fff001ff7d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff7ef = 0x0;
    *(uint8_t*)0x7fff001ff7ee = 0x0;
    *(uint8_t*)0x7fff001ff7ed = 0x0;
    *(uint8_t*)0x7fff001ff7ec = 0x0;
    *(uint8_t*)0x7fff001ff7eb = 0x0;
    *(uint8_t*)0x7fff001ff7ea = 0x0;
    *(uint8_t*)0x7fff001ff7e9 = 0x0;
    *(uint8_t*)0x7fff001ff7e8 = 0x0;
    *(uint8_t*)0x7fff001ff7e7 = 0x0;
    *(uint8_t*)0x7fff001ff7e6 = 0x0;
    *(uint8_t*)0x7fff001ff7e5 = 0x0;
    *(uint8_t*)0x7fff001ff7e4 = 0x0;
    *(uint8_t*)0x7fff001ff7e3 = 0x0;
    *(uint8_t*)0x7fff001ff7e2 = 0x0;
    *(uint8_t*)0x7fff001ff7e1 = 0x0;
    *(uint128_t*)0x7fff001ff7e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff7ff = 0x0;
    *(uint8_t*)0x7fff001ff7fe = 0x0;
    *(uint8_t*)0x7fff001ff7fd = 0x0;
    *(uint8_t*)0x7fff001ff7fc = 0x0;
    *(uint8_t*)0x7fff001ff7fb = 0x0;
    *(uint8_t*)0x7fff001ff7fa = 0x0;
    *(uint8_t*)0x7fff001ff7f9 = 0x0;
    *(uint8_t*)0x7fff001ff7f8 = 0x0;
    *(uint8_t*)0x7fff001ff7f7 = 0x0;
    *(uint8_t*)0x7fff001ff7f6 = 0x0;
    *(uint8_t*)0x7fff001ff7f5 = 0x0;
    *(uint8_t*)0x7fff001ff7f4 = 0x0;
    *(uint8_t*)0x7fff001ff7f3 = 0x0;
    *(uint8_t*)0x7fff001ff7f2 = 0x0;
    *(uint8_t*)0x7fff001ff7f1 = 0x0;
    *(uint128_t*)0x7fff001ff7f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff80f = 0x0;
    *(uint8_t*)0x7fff001ff80e = 0x0;
    *(uint8_t*)0x7fff001ff80d = 0x0;
    *(uint8_t*)0x7fff001ff80c = 0x0;
    *(uint8_t*)0x7fff001ff80b = 0x0;
    *(uint8_t*)0x7fff001ff80a = 0x0;
    *(uint8_t*)0x7fff001ff809 = 0x0;
    *(uint8_t*)0x7fff001ff808 = 0x0;
    *(uint8_t*)0x7fff001ff807 = 0x0;
    *(uint8_t*)0x7fff001ff806 = 0x0;
    *(uint8_t*)0x7fff001ff805 = 0x0;
    *(uint8_t*)0x7fff001ff804 = 0x0;
    *(uint8_t*)0x7fff001ff803 = 0x0;
    *(uint8_t*)0x7fff001ff802 = 0x0;
    *(uint8_t*)0x7fff001ff801 = 0x0;
    *(uint128_t*)0x7fff001ff800 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff81f = 0x0;
    *(uint8_t*)0x7fff001ff81e = 0x0;
    *(uint8_t*)0x7fff001ff81d = 0x0;
    *(uint8_t*)0x7fff001ff81c = 0x0;
    *(uint8_t*)0x7fff001ff81b = 0x0;
    *(uint8_t*)0x7fff001ff81a = 0x0;
    *(uint8_t*)0x7fff001ff819 = 0x0;
    *(uint8_t*)0x7fff001ff818 = 0x0;
    *(uint8_t*)0x7fff001ff817 = 0x0;
    *(uint8_t*)0x7fff001ff816 = 0x0;
    *(uint8_t*)0x7fff001ff815 = 0x0;
    *(uint8_t*)0x7fff001ff814 = 0x0;
    *(uint8_t*)0x7fff001ff813 = 0x0;
    *(uint8_t*)0x7fff001ff812 = 0x0;
    *(uint8_t*)0x7fff001ff811 = 0x0;
    *(uint128_t*)0x7fff001ff810 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff82f = 0x0;
    *(uint8_t*)0x7fff001ff82e = 0x0;
    *(uint8_t*)0x7fff001ff82d = 0x0;
    *(uint8_t*)0x7fff001ff82c = 0x0;
    *(uint8_t*)0x7fff001ff82b = 0x0;
    *(uint8_t*)0x7fff001ff82a = 0x0;
    *(uint8_t*)0x7fff001ff829 = 0x0;
    *(uint8_t*)0x7fff001ff828 = 0x0;
    *(uint8_t*)0x7fff001ff827 = 0x0;
    *(uint8_t*)0x7fff001ff826 = 0x0;
    *(uint8_t*)0x7fff001ff825 = 0x0;
    *(uint8_t*)0x7fff001ff824 = 0x0;
    *(uint8_t*)0x7fff001ff823 = 0x0;
    *(uint8_t*)0x7fff001ff822 = 0x0;
    *(uint8_t*)0x7fff001ff821 = 0x0;
    *(uint128_t*)0x7fff001ff820 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff83f = 0x0;
    *(uint8_t*)0x7fff001ff83e = 0x0;
    *(uint8_t*)0x7fff001ff83d = 0x0;
    *(uint8_t*)0x7fff001ff83c = 0x0;
    *(uint8_t*)0x7fff001ff83b = 0x0;
    *(uint8_t*)0x7fff001ff83a = 0x0;
    *(uint8_t*)0x7fff001ff839 = 0x0;
    *(uint8_t*)0x7fff001ff838 = 0x0;
    *(uint8_t*)0x7fff001ff837 = 0x0;
    *(uint8_t*)0x7fff001ff836 = 0x0;
    *(uint8_t*)0x7fff001ff835 = 0x0;
    *(uint8_t*)0x7fff001ff834 = 0x0;
    *(uint8_t*)0x7fff001ff833 = 0x0;
    *(uint8_t*)0x7fff001ff832 = 0x0;
    *(uint8_t*)0x7fff001ff831 = 0x0;
    *(uint128_t*)0x7fff001ff830 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t316;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff84f = 0x0;
    *(uint8_t*)0x7fff001ff84e = 0x0;
    *(uint8_t*)0x7fff001ff84d = 0x0;
    *(uint8_t*)0x7fff001ff84c = 0x0;
    *(uint8_t*)0x7fff001ff84b = 0x0;
    *(uint8_t*)0x7fff001ff84a = 0x0;
    *(uint8_t*)0x7fff001ff849 = 0x0;
    *(uint8_t*)0x7fff001ff848 = 0x0;
    *(uint8_t*)0x7fff001ff847 = 0x0;
    *(uint8_t*)0x7fff001ff846 = 0x0;
    *(uint8_t*)0x7fff001ff845 = 0x0;
    *(uint8_t*)0x7fff001ff844 = 0x0;
    *(uint8_t*)0x7fff001ff843 = 0x0;
    *(uint8_t*)0x7fff001ff842 = 0x0;
    *(uint8_t*)0x7fff001ff841 = 0x0;
    *(uint128_t*)0x7fff001ff840 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff85f = 0x0;
    *(uint8_t*)0x7fff001ff85e = 0x0;
    *(uint8_t*)0x7fff001ff85d = 0x0;
    *(uint8_t*)0x7fff001ff85c = 0x0;
    *(uint8_t*)0x7fff001ff85b = 0x0;
    *(uint8_t*)0x7fff001ff85a = 0x0;
    *(uint8_t*)0x7fff001ff859 = 0x0;
    *(uint8_t*)0x7fff001ff858 = 0x0;
    *(uint8_t*)0x7fff001ff857 = 0x0;
    *(uint8_t*)0x7fff001ff856 = 0x0;
    *(uint8_t*)0x7fff001ff855 = 0x0;
    *(uint8_t*)0x7fff001ff854 = 0x0;
    *(uint8_t*)0x7fff001ff853 = 0x0;
    *(uint8_t*)0x7fff001ff852 = 0x0;
    *(uint8_t*)0x7fff001ff851 = 0x0;
    *(uint128_t*)0x7fff001ff850 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff86f = 0x0;
    *(uint8_t*)0x7fff001ff86e = 0x0;
    *(uint8_t*)0x7fff001ff86d = 0x0;
    *(uint8_t*)0x7fff001ff86c = 0x0;
    *(uint8_t*)0x7fff001ff86b = 0x0;
    *(uint8_t*)0x7fff001ff86a = 0x0;
    *(uint8_t*)0x7fff001ff869 = 0x0;
    *(uint8_t*)0x7fff001ff868 = 0x0;
    *(uint8_t*)0x7fff001ff867 = 0x0;
    *(uint8_t*)0x7fff001ff866 = 0x0;
    *(uint8_t*)0x7fff001ff865 = 0x0;
    *(uint8_t*)0x7fff001ff864 = 0x0;
    *(uint8_t*)0x7fff001ff863 = 0x0;
    *(uint8_t*)0x7fff001ff862 = 0x0;
    *(uint8_t*)0x7fff001ff861 = 0x0;
    *(uint128_t*)0x7fff001ff860 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff87f = 0x0;
    *(uint8_t*)0x7fff001ff87e = 0x0;
    *(uint8_t*)0x7fff001ff87d = 0x0;
    *(uint8_t*)0x7fff001ff87c = 0x0;
    *(uint8_t*)0x7fff001ff87b = 0x0;
    *(uint8_t*)0x7fff001ff87a = 0x0;
    *(uint8_t*)0x7fff001ff879 = 0x0;
    *(uint8_t*)0x7fff001ff878 = 0x0;
    *(uint8_t*)0x7fff001ff877 = 0x0;
    *(uint8_t*)0x7fff001ff876 = 0x0;
    *(uint8_t*)0x7fff001ff875 = 0x0;
    *(uint8_t*)0x7fff001ff874 = 0x0;
    *(uint8_t*)0x7fff001ff873 = 0x0;
    *(uint8_t*)0x7fff001ff872 = 0x0;
    *(uint8_t*)0x7fff001ff871 = 0x0;
    *(uint128_t*)0x7fff001ff870 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff88f = 0x0;
    *(uint8_t*)0x7fff001ff88e = 0x0;
    *(uint8_t*)0x7fff001ff88d = 0x0;
    *(uint8_t*)0x7fff001ff88c = 0x0;
    *(uint8_t*)0x7fff001ff88b = 0x0;
    *(uint8_t*)0x7fff001ff88a = 0x0;
    *(uint8_t*)0x7fff001ff889 = 0x0;
    *(uint8_t*)0x7fff001ff888 = 0x0;
    *(uint8_t*)0x7fff001ff887 = 0x0;
    *(uint8_t*)0x7fff001ff886 = 0x0;
    *(uint8_t*)0x7fff001ff885 = 0x0;
    *(uint8_t*)0x7fff001ff884 = 0x0;
    *(uint8_t*)0x7fff001ff883 = 0x0;
    *(uint8_t*)0x7fff001ff882 = 0x0;
    *(uint8_t*)0x7fff001ff881 = 0x0;
    *(uint128_t*)0x7fff001ff880 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff89f = 0x0;
    *(uint8_t*)0x7fff001ff89e = 0x0;
    *(uint8_t*)0x7fff001ff89d = 0x0;
    *(uint8_t*)0x7fff001ff89c = 0x0;
    *(uint8_t*)0x7fff001ff89b = 0x0;
    *(uint8_t*)0x7fff001ff89a = 0x0;
    *(uint8_t*)0x7fff001ff899 = 0x0;
    *(uint8_t*)0x7fff001ff898 = 0x0;
    *(uint8_t*)0x7fff001ff897 = 0x0;
    *(uint8_t*)0x7fff001ff896 = 0x0;
    *(uint8_t*)0x7fff001ff895 = 0x0;
    *(uint8_t*)0x7fff001ff894 = 0x0;
    *(uint8_t*)0x7fff001ff893 = 0x0;
    *(uint8_t*)0x7fff001ff892 = 0x0;
    *(uint8_t*)0x7fff001ff891 = 0x0;
    *(uint128_t*)0x7fff001ff890 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff8af = 0x0;
    *(uint8_t*)0x7fff001ff8ae = 0x0;
    *(uint8_t*)0x7fff001ff8ad = 0x0;
    *(uint8_t*)0x7fff001ff8ac = 0x0;
    *(uint8_t*)0x7fff001ff8ab = 0x0;
    *(uint8_t*)0x7fff001ff8aa = 0x0;
    *(uint8_t*)0x7fff001ff8a9 = 0x0;
    *(uint8_t*)0x7fff001ff8a8 = 0x0;
    *(uint8_t*)0x7fff001ff8a7 = 0x0;
    *(uint8_t*)0x7fff001ff8a6 = 0x0;
    *(uint8_t*)0x7fff001ff8a5 = 0x0;
    *(uint8_t*)0x7fff001ff8a4 = 0x0;
    *(uint8_t*)0x7fff001ff8a3 = 0x0;
    *(uint8_t*)0x7fff001ff8a2 = 0x0;
    *(uint8_t*)0x7fff001ff8a1 = 0x0;
    *(uint128_t*)0x7fff001ff8a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff8bf = 0x0;
    *(uint8_t*)0x7fff001ff8be = 0x0;
    *(uint8_t*)0x7fff001ff8bd = 0x0;
    *(uint8_t*)0x7fff001ff8bc = 0x0;
    *(uint8_t*)0x7fff001ff8bb = 0x0;
    *(uint8_t*)0x7fff001ff8ba = 0x0;
    *(uint8_t*)0x7fff001ff8b9 = 0x0;
    *(uint8_t*)0x7fff001ff8b8 = 0x0;
    *(uint8_t*)0x7fff001ff8b7 = 0x0;
    *(uint8_t*)0x7fff001ff8b6 = 0x0;
    *(uint8_t*)0x7fff001ff8b5 = 0x0;
    *(uint8_t*)0x7fff001ff8b4 = 0x0;
    *(uint8_t*)0x7fff001ff8b3 = 0x0;
    *(uint8_t*)0x7fff001ff8b2 = 0x0;
    *(uint8_t*)0x7fff001ff8b1 = 0x0;
    *(uint128_t*)0x7fff001ff8b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t318;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff8cf = 0x0;
    *(uint8_t*)0x7fff001ff8ce = 0x0;
    *(uint8_t*)0x7fff001ff8cd = 0x0;
    *(uint8_t*)0x7fff001ff8cc = 0x0;
    *(uint8_t*)0x7fff001ff8cb = 0x0;
    *(uint8_t*)0x7fff001ff8ca = 0x0;
    *(uint8_t*)0x7fff001ff8c9 = 0x0;
    *(uint8_t*)0x7fff001ff8c8 = 0x0;
    *(uint8_t*)0x7fff001ff8c7 = 0x0;
    *(uint8_t*)0x7fff001ff8c6 = 0x0;
    *(uint8_t*)0x7fff001ff8c5 = 0x0;
    *(uint8_t*)0x7fff001ff8c4 = 0x0;
    *(uint8_t*)0x7fff001ff8c3 = 0x0;
    *(uint8_t*)0x7fff001ff8c2 = 0x0;
    *(uint8_t*)0x7fff001ff8c1 = 0x0;
    *(uint128_t*)0x7fff001ff8c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff8df = 0x0;
    *(uint8_t*)0x7fff001ff8de = 0x0;
    *(uint8_t*)0x7fff001ff8dd = 0x0;
    *(uint8_t*)0x7fff001ff8dc = 0x0;
    *(uint8_t*)0x7fff001ff8db = 0x0;
    *(uint8_t*)0x7fff001ff8da = 0x0;
    *(uint8_t*)0x7fff001ff8d9 = 0x0;
    *(uint8_t*)0x7fff001ff8d8 = 0x0;
    *(uint8_t*)0x7fff001ff8d7 = 0x0;
    *(uint8_t*)0x7fff001ff8d6 = 0x0;
    *(uint8_t*)0x7fff001ff8d5 = 0x0;
    *(uint8_t*)0x7fff001ff8d4 = 0x0;
    *(uint8_t*)0x7fff001ff8d3 = 0x0;
    *(uint8_t*)0x7fff001ff8d2 = 0x0;
    *(uint8_t*)0x7fff001ff8d1 = 0x0;
    *(uint128_t*)0x7fff001ff8d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff8ef = 0x0;
    *(uint8_t*)0x7fff001ff8ee = 0x0;
    *(uint8_t*)0x7fff001ff8ed = 0x0;
    *(uint8_t*)0x7fff001ff8ec = 0x0;
    *(uint8_t*)0x7fff001ff8eb = 0x0;
    *(uint8_t*)0x7fff001ff8ea = 0x0;
    *(uint8_t*)0x7fff001ff8e9 = 0x0;
    *(uint8_t*)0x7fff001ff8e8 = 0x0;
    *(uint8_t*)0x7fff001ff8e7 = 0x0;
    *(uint8_t*)0x7fff001ff8e6 = 0x0;
    *(uint8_t*)0x7fff001ff8e5 = 0x0;
    *(uint8_t*)0x7fff001ff8e4 = 0x0;
    *(uint8_t*)0x7fff001ff8e3 = 0x0;
    *(uint8_t*)0x7fff001ff8e2 = 0x0;
    *(uint8_t*)0x7fff001ff8e1 = 0x0;
    *(uint128_t*)0x7fff001ff8e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff8ff = 0x0;
    *(uint8_t*)0x7fff001ff8fe = 0x0;
    *(uint8_t*)0x7fff001ff8fd = 0x0;
    *(uint8_t*)0x7fff001ff8fc = 0x0;
    *(uint8_t*)0x7fff001ff8fb = 0x0;
    *(uint8_t*)0x7fff001ff8fa = 0x0;
    *(uint8_t*)0x7fff001ff8f9 = 0x0;
    *(uint8_t*)0x7fff001ff8f8 = 0x0;
    *(uint8_t*)0x7fff001ff8f7 = 0x0;
    *(uint8_t*)0x7fff001ff8f6 = 0x0;
    *(uint8_t*)0x7fff001ff8f5 = 0x0;
    *(uint8_t*)0x7fff001ff8f4 = 0x0;
    *(uint8_t*)0x7fff001ff8f3 = 0x0;
    *(uint8_t*)0x7fff001ff8f2 = 0x0;
    *(uint8_t*)0x7fff001ff8f1 = 0x0;
    *(uint128_t*)0x7fff001ff8f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff90f = 0x0;
    *(uint8_t*)0x7fff001ff90e = 0x0;
    *(uint8_t*)0x7fff001ff90d = 0x0;
    *(uint8_t*)0x7fff001ff90c = 0x0;
    *(uint8_t*)0x7fff001ff90b = 0x0;
    *(uint8_t*)0x7fff001ff90a = 0x0;
    *(uint8_t*)0x7fff001ff909 = 0x0;
    *(uint8_t*)0x7fff001ff908 = 0x0;
    *(uint8_t*)0x7fff001ff907 = 0x0;
    *(uint8_t*)0x7fff001ff906 = 0x0;
    *(uint8_t*)0x7fff001ff905 = 0x0;
    *(uint8_t*)0x7fff001ff904 = 0x0;
    *(uint8_t*)0x7fff001ff903 = 0x0;
    *(uint8_t*)0x7fff001ff902 = 0x0;
    *(uint8_t*)0x7fff001ff901 = 0x0;
    *(uint128_t*)0x7fff001ff900 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff91f = 0x0;
    *(uint8_t*)0x7fff001ff91e = 0x0;
    *(uint8_t*)0x7fff001ff91d = 0x0;
    *(uint8_t*)0x7fff001ff91c = 0x0;
    *(uint8_t*)0x7fff001ff91b = 0x0;
    *(uint8_t*)0x7fff001ff91a = 0x0;
    *(uint8_t*)0x7fff001ff919 = 0x0;
    *(uint8_t*)0x7fff001ff918 = 0x0;
    *(uint8_t*)0x7fff001ff917 = 0x0;
    *(uint8_t*)0x7fff001ff916 = 0x0;
    *(uint8_t*)0x7fff001ff915 = 0x0;
    *(uint8_t*)0x7fff001ff914 = 0x0;
    *(uint8_t*)0x7fff001ff913 = 0x0;
    *(uint8_t*)0x7fff001ff912 = 0x0;
    *(uint8_t*)0x7fff001ff911 = 0x0;
    *(uint128_t*)0x7fff001ff910 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff92f = 0x0;
    *(uint8_t*)0x7fff001ff92e = 0x0;
    *(uint8_t*)0x7fff001ff92d = 0x0;
    *(uint8_t*)0x7fff001ff92c = 0x0;
    *(uint8_t*)0x7fff001ff92b = 0x0;
    *(uint8_t*)0x7fff001ff92a = 0x0;
    *(uint8_t*)0x7fff001ff929 = 0x0;
    *(uint8_t*)0x7fff001ff928 = 0x0;
    *(uint8_t*)0x7fff001ff927 = 0x0;
    *(uint8_t*)0x7fff001ff926 = 0x0;
    *(uint8_t*)0x7fff001ff925 = 0x0;
    *(uint8_t*)0x7fff001ff924 = 0x0;
    *(uint8_t*)0x7fff001ff923 = 0x0;
    *(uint8_t*)0x7fff001ff922 = 0x0;
    *(uint8_t*)0x7fff001ff921 = 0x0;
    *(uint128_t*)0x7fff001ff920 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff93f = 0x0;
    *(uint8_t*)0x7fff001ff93e = 0x0;
    *(uint8_t*)0x7fff001ff93d = 0x0;
    *(uint8_t*)0x7fff001ff93c = 0x0;
    *(uint8_t*)0x7fff001ff93b = 0x0;
    *(uint8_t*)0x7fff001ff93a = 0x0;
    *(uint8_t*)0x7fff001ff939 = 0x0;
    *(uint8_t*)0x7fff001ff938 = 0x0;
    *(uint8_t*)0x7fff001ff937 = 0x0;
    *(uint8_t*)0x7fff001ff936 = 0x0;
    *(uint8_t*)0x7fff001ff935 = 0x0;
    *(uint8_t*)0x7fff001ff934 = 0x0;
    *(uint8_t*)0x7fff001ff933 = 0x0;
    *(uint8_t*)0x7fff001ff932 = 0x0;
    *(uint8_t*)0x7fff001ff931 = 0x0;
    *(uint128_t*)0x7fff001ff930 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t320;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff94f = 0x0;
    *(uint8_t*)0x7fff001ff94e = 0x0;
    *(uint8_t*)0x7fff001ff94d = 0x0;
    *(uint8_t*)0x7fff001ff94c = 0x0;
    *(uint8_t*)0x7fff001ff94b = 0x0;
    *(uint8_t*)0x7fff001ff94a = 0x0;
    *(uint8_t*)0x7fff001ff949 = 0x0;
    *(uint8_t*)0x7fff001ff948 = 0x0;
    *(uint8_t*)0x7fff001ff947 = 0x0;
    *(uint8_t*)0x7fff001ff946 = 0x0;
    *(uint8_t*)0x7fff001ff945 = 0x0;
    *(uint8_t*)0x7fff001ff944 = 0x0;
    *(uint8_t*)0x7fff001ff943 = 0x0;
    *(uint8_t*)0x7fff001ff942 = 0x0;
    *(uint8_t*)0x7fff001ff941 = 0x0;
    *(uint128_t*)0x7fff001ff940 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff95f = 0x0;
    *(uint8_t*)0x7fff001ff95e = 0x0;
    *(uint8_t*)0x7fff001ff95d = 0x0;
    *(uint8_t*)0x7fff001ff95c = 0x0;
    *(uint8_t*)0x7fff001ff95b = 0x0;
    *(uint8_t*)0x7fff001ff95a = 0x0;
    *(uint8_t*)0x7fff001ff959 = 0x0;
    *(uint8_t*)0x7fff001ff958 = 0x0;
    *(uint8_t*)0x7fff001ff957 = 0x0;
    *(uint8_t*)0x7fff001ff956 = 0x0;
    *(uint8_t*)0x7fff001ff955 = 0x0;
    *(uint8_t*)0x7fff001ff954 = 0x0;
    *(uint8_t*)0x7fff001ff953 = 0x0;
    *(uint8_t*)0x7fff001ff952 = 0x0;
    *(uint8_t*)0x7fff001ff951 = 0x0;
    *(uint128_t*)0x7fff001ff950 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff96f = 0x0;
    *(uint8_t*)0x7fff001ff96e = 0x0;
    *(uint8_t*)0x7fff001ff96d = 0x0;
    *(uint8_t*)0x7fff001ff96c = 0x0;
    *(uint8_t*)0x7fff001ff96b = 0x0;
    *(uint8_t*)0x7fff001ff96a = 0x0;
    *(uint8_t*)0x7fff001ff969 = 0x0;
    *(uint8_t*)0x7fff001ff968 = 0x0;
    *(uint8_t*)0x7fff001ff967 = 0x0;
    *(uint8_t*)0x7fff001ff966 = 0x0;
    *(uint8_t*)0x7fff001ff965 = 0x0;
    *(uint8_t*)0x7fff001ff964 = 0x0;
    *(uint8_t*)0x7fff001ff963 = 0x0;
    *(uint8_t*)0x7fff001ff962 = 0x0;
    *(uint8_t*)0x7fff001ff961 = 0x0;
    *(uint128_t*)0x7fff001ff960 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff97f = 0x0;
    *(uint8_t*)0x7fff001ff97e = 0x0;
    *(uint8_t*)0x7fff001ff97d = 0x0;
    *(uint8_t*)0x7fff001ff97c = 0x0;
    *(uint8_t*)0x7fff001ff97b = 0x0;
    *(uint8_t*)0x7fff001ff97a = 0x0;
    *(uint8_t*)0x7fff001ff979 = 0x0;
    *(uint8_t*)0x7fff001ff978 = 0x0;
    *(uint8_t*)0x7fff001ff977 = 0x0;
    *(uint8_t*)0x7fff001ff976 = 0x0;
    *(uint8_t*)0x7fff001ff975 = 0x0;
    *(uint8_t*)0x7fff001ff974 = 0x0;
    *(uint8_t*)0x7fff001ff973 = 0x0;
    *(uint8_t*)0x7fff001ff972 = 0x0;
    *(uint8_t*)0x7fff001ff971 = 0x0;
    *(uint128_t*)0x7fff001ff970 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ff98f = 0x0;
    *(uint8_t*)0x7fff001ff98e = 0x0;
    *(uint8_t*)0x7fff001ff98d = 0x0;
    *(uint8_t*)0x7fff001ff98c = 0x0;
    *(uint8_t*)0x7fff001ff98b = 0x0;
    *(uint8_t*)0x7fff001ff98a = 0x0;
    *(uint8_t*)0x7fff001ff989 = 0x0;
    *(uint8_t*)0x7fff001ff988 = 0x0;
    *(uint8_t*)0x7fff001ff987 = 0x0;
    *(uint8_t*)0x7fff001ff986 = 0x0;
    *(uint8_t*)0x7fff001ff985 = 0x0;
    *(uint8_t*)0x7fff001ff984 = 0x0;
    *(uint8_t*)0x7fff001ff983 = 0x0;
    *(uint8_t*)0x7fff001ff982 = 0x0;
    *(uint8_t*)0x7fff001ff981 = 0x0;
    *(uint128_t*)0x7fff001ff980 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ff99f = 0x0;
    *(uint8_t*)0x7fff001ff99e = 0x0;
    *(uint8_t*)0x7fff001ff99d = 0x0;
    *(uint8_t*)0x7fff001ff99c = 0x0;
    *(uint8_t*)0x7fff001ff99b = 0x0;
    *(uint8_t*)0x7fff001ff99a = 0x0;
    *(uint8_t*)0x7fff001ff999 = 0x0;
    *(uint8_t*)0x7fff001ff998 = 0x0;
    *(uint8_t*)0x7fff001ff997 = 0x0;
    *(uint8_t*)0x7fff001ff996 = 0x0;
    *(uint8_t*)0x7fff001ff995 = 0x0;
    *(uint8_t*)0x7fff001ff994 = 0x0;
    *(uint8_t*)0x7fff001ff993 = 0x0;
    *(uint8_t*)0x7fff001ff992 = 0x0;
    *(uint8_t*)0x7fff001ff991 = 0x0;
    *(uint128_t*)0x7fff001ff990 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ff9af = 0x0;
    *(uint8_t*)0x7fff001ff9ae = 0x0;
    *(uint8_t*)0x7fff001ff9ad = 0x0;
    *(uint8_t*)0x7fff001ff9ac = 0x0;
    *(uint8_t*)0x7fff001ff9ab = 0x0;
    *(uint8_t*)0x7fff001ff9aa = 0x0;
    *(uint8_t*)0x7fff001ff9a9 = 0x0;
    *(uint8_t*)0x7fff001ff9a8 = 0x0;
    *(uint8_t*)0x7fff001ff9a7 = 0x0;
    *(uint8_t*)0x7fff001ff9a6 = 0x0;
    *(uint8_t*)0x7fff001ff9a5 = 0x0;
    *(uint8_t*)0x7fff001ff9a4 = 0x0;
    *(uint8_t*)0x7fff001ff9a3 = 0x0;
    *(uint8_t*)0x7fff001ff9a2 = 0x0;
    *(uint8_t*)0x7fff001ff9a1 = 0x0;
    *(uint128_t*)0x7fff001ff9a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ff9bf = 0x0;
    *(uint8_t*)0x7fff001ff9be = 0x0;
    *(uint8_t*)0x7fff001ff9bd = 0x0;
    *(uint8_t*)0x7fff001ff9bc = 0x0;
    *(uint8_t*)0x7fff001ff9bb = 0x0;
    *(uint8_t*)0x7fff001ff9ba = 0x0;
    *(uint8_t*)0x7fff001ff9b9 = 0x0;
    *(uint8_t*)0x7fff001ff9b8 = 0x0;
    *(uint8_t*)0x7fff001ff9b7 = 0x0;
    *(uint8_t*)0x7fff001ff9b6 = 0x0;
    *(uint8_t*)0x7fff001ff9b5 = 0x0;
    *(uint8_t*)0x7fff001ff9b4 = 0x0;
    *(uint8_t*)0x7fff001ff9b3 = 0x0;
    *(uint8_t*)0x7fff001ff9b2 = 0x0;
    *(uint8_t*)0x7fff001ff9b1 = 0x0;
    *(uint128_t*)0x7fff001ff9b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t322;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ff9cf = 0x0;
    *(uint8_t*)0x7fff001ff9ce = 0x0;
    *(uint8_t*)0x7fff001ff9cd = 0x0;
    *(uint8_t*)0x7fff001ff9cc = 0x0;
    *(uint8_t*)0x7fff001ff9cb = 0x0;
    *(uint8_t*)0x7fff001ff9ca = 0x0;
    *(uint8_t*)0x7fff001ff9c9 = 0x0;
    *(uint8_t*)0x7fff001ff9c8 = 0x0;
    *(uint8_t*)0x7fff001ff9c7 = 0x0;
    *(uint8_t*)0x7fff001ff9c6 = 0x0;
    *(uint8_t*)0x7fff001ff9c5 = 0x0;
    *(uint8_t*)0x7fff001ff9c4 = 0x0;
    *(uint8_t*)0x7fff001ff9c3 = 0x0;
    *(uint8_t*)0x7fff001ff9c2 = 0x0;
    *(uint8_t*)0x7fff001ff9c1 = 0x0;
    *(uint128_t*)0x7fff001ff9c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ff9df = 0x0;
    *(uint8_t*)0x7fff001ff9de = 0x0;
    *(uint8_t*)0x7fff001ff9dd = 0x0;
    *(uint8_t*)0x7fff001ff9dc = 0x0;
    *(uint8_t*)0x7fff001ff9db = 0x0;
    *(uint8_t*)0x7fff001ff9da = 0x0;
    *(uint8_t*)0x7fff001ff9d9 = 0x0;
    *(uint8_t*)0x7fff001ff9d8 = 0x0;
    *(uint8_t*)0x7fff001ff9d7 = 0x0;
    *(uint8_t*)0x7fff001ff9d6 = 0x0;
    *(uint8_t*)0x7fff001ff9d5 = 0x0;
    *(uint8_t*)0x7fff001ff9d4 = 0x0;
    *(uint8_t*)0x7fff001ff9d3 = 0x0;
    *(uint8_t*)0x7fff001ff9d2 = 0x0;
    *(uint8_t*)0x7fff001ff9d1 = 0x0;
    *(uint128_t*)0x7fff001ff9d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ff9ef = 0x0;
    *(uint8_t*)0x7fff001ff9ee = 0x0;
    *(uint8_t*)0x7fff001ff9ed = 0x0;
    *(uint8_t*)0x7fff001ff9ec = 0x0;
    *(uint8_t*)0x7fff001ff9eb = 0x0;
    *(uint8_t*)0x7fff001ff9ea = 0x0;
    *(uint8_t*)0x7fff001ff9e9 = 0x0;
    *(uint8_t*)0x7fff001ff9e8 = 0x0;
    *(uint8_t*)0x7fff001ff9e7 = 0x0;
    *(uint8_t*)0x7fff001ff9e6 = 0x0;
    *(uint8_t*)0x7fff001ff9e5 = 0x0;
    *(uint8_t*)0x7fff001ff9e4 = 0x0;
    *(uint8_t*)0x7fff001ff9e3 = 0x0;
    *(uint8_t*)0x7fff001ff9e2 = 0x0;
    *(uint8_t*)0x7fff001ff9e1 = 0x0;
    *(uint128_t*)0x7fff001ff9e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ff9ff = 0x0;
    *(uint8_t*)0x7fff001ff9fe = 0x0;
    *(uint8_t*)0x7fff001ff9fd = 0x0;
    *(uint8_t*)0x7fff001ff9fc = 0x0;
    *(uint8_t*)0x7fff001ff9fb = 0x0;
    *(uint8_t*)0x7fff001ff9fa = 0x0;
    *(uint8_t*)0x7fff001ff9f9 = 0x0;
    *(uint8_t*)0x7fff001ff9f8 = 0x0;
    *(uint8_t*)0x7fff001ff9f7 = 0x0;
    *(uint8_t*)0x7fff001ff9f6 = 0x0;
    *(uint8_t*)0x7fff001ff9f5 = 0x0;
    *(uint8_t*)0x7fff001ff9f4 = 0x0;
    *(uint8_t*)0x7fff001ff9f3 = 0x0;
    *(uint8_t*)0x7fff001ff9f2 = 0x0;
    *(uint8_t*)0x7fff001ff9f1 = 0x0;
    *(uint128_t*)0x7fff001ff9f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffa0f = 0x0;
    *(uint8_t*)0x7fff001ffa0e = 0x0;
    *(uint8_t*)0x7fff001ffa0d = 0x0;
    *(uint8_t*)0x7fff001ffa0c = 0x0;
    *(uint8_t*)0x7fff001ffa0b = 0x0;
    *(uint8_t*)0x7fff001ffa0a = 0x0;
    *(uint8_t*)0x7fff001ffa09 = 0x0;
    *(uint8_t*)0x7fff001ffa08 = 0x0;
    *(uint8_t*)0x7fff001ffa07 = 0x0;
    *(uint8_t*)0x7fff001ffa06 = 0x0;
    *(uint8_t*)0x7fff001ffa05 = 0x0;
    *(uint8_t*)0x7fff001ffa04 = 0x0;
    *(uint8_t*)0x7fff001ffa03 = 0x0;
    *(uint8_t*)0x7fff001ffa02 = 0x0;
    *(uint8_t*)0x7fff001ffa01 = 0x0;
    *(uint128_t*)0x7fff001ffa00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffa1f = 0x0;
    *(uint8_t*)0x7fff001ffa1e = 0x0;
    *(uint8_t*)0x7fff001ffa1d = 0x0;
    *(uint8_t*)0x7fff001ffa1c = 0x0;
    *(uint8_t*)0x7fff001ffa1b = 0x0;
    *(uint8_t*)0x7fff001ffa1a = 0x0;
    *(uint8_t*)0x7fff001ffa19 = 0x0;
    *(uint8_t*)0x7fff001ffa18 = 0x0;
    *(uint8_t*)0x7fff001ffa17 = 0x0;
    *(uint8_t*)0x7fff001ffa16 = 0x0;
    *(uint8_t*)0x7fff001ffa15 = 0x0;
    *(uint8_t*)0x7fff001ffa14 = 0x0;
    *(uint8_t*)0x7fff001ffa13 = 0x0;
    *(uint8_t*)0x7fff001ffa12 = 0x0;
    *(uint8_t*)0x7fff001ffa11 = 0x0;
    *(uint128_t*)0x7fff001ffa10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffa2f = 0x0;
    *(uint8_t*)0x7fff001ffa2e = 0x0;
    *(uint8_t*)0x7fff001ffa2d = 0x0;
    *(uint8_t*)0x7fff001ffa2c = 0x0;
    *(uint8_t*)0x7fff001ffa2b = 0x0;
    *(uint8_t*)0x7fff001ffa2a = 0x0;
    *(uint8_t*)0x7fff001ffa29 = 0x0;
    *(uint8_t*)0x7fff001ffa28 = 0x0;
    *(uint8_t*)0x7fff001ffa27 = 0x0;
    *(uint8_t*)0x7fff001ffa26 = 0x0;
    *(uint8_t*)0x7fff001ffa25 = 0x0;
    *(uint8_t*)0x7fff001ffa24 = 0x0;
    *(uint8_t*)0x7fff001ffa23 = 0x0;
    *(uint8_t*)0x7fff001ffa22 = 0x0;
    *(uint8_t*)0x7fff001ffa21 = 0x0;
    *(uint128_t*)0x7fff001ffa20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffa3f = 0x0;
    *(uint8_t*)0x7fff001ffa3e = 0x0;
    *(uint8_t*)0x7fff001ffa3d = 0x0;
    *(uint8_t*)0x7fff001ffa3c = 0x0;
    *(uint8_t*)0x7fff001ffa3b = 0x0;
    *(uint8_t*)0x7fff001ffa3a = 0x0;
    *(uint8_t*)0x7fff001ffa39 = 0x0;
    *(uint8_t*)0x7fff001ffa38 = 0x0;
    *(uint8_t*)0x7fff001ffa37 = 0x0;
    *(uint8_t*)0x7fff001ffa36 = 0x0;
    *(uint8_t*)0x7fff001ffa35 = 0x0;
    *(uint8_t*)0x7fff001ffa34 = 0x0;
    *(uint8_t*)0x7fff001ffa33 = 0x0;
    *(uint8_t*)0x7fff001ffa32 = 0x0;
    *(uint8_t*)0x7fff001ffa31 = 0x0;
    *(uint128_t*)0x7fff001ffa30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t324;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffa4f = 0x0;
    *(uint8_t*)0x7fff001ffa4e = 0x0;
    *(uint8_t*)0x7fff001ffa4d = 0x0;
    *(uint8_t*)0x7fff001ffa4c = 0x0;
    *(uint8_t*)0x7fff001ffa4b = 0x0;
    *(uint8_t*)0x7fff001ffa4a = 0x0;
    *(uint8_t*)0x7fff001ffa49 = 0x0;
    *(uint8_t*)0x7fff001ffa48 = 0x0;
    *(uint8_t*)0x7fff001ffa47 = 0x0;
    *(uint8_t*)0x7fff001ffa46 = 0x0;
    *(uint8_t*)0x7fff001ffa45 = 0x0;
    *(uint8_t*)0x7fff001ffa44 = 0x0;
    *(uint8_t*)0x7fff001ffa43 = 0x0;
    *(uint8_t*)0x7fff001ffa42 = 0x0;
    *(uint8_t*)0x7fff001ffa41 = 0x0;
    *(uint128_t*)0x7fff001ffa40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffa5f = 0x0;
    *(uint8_t*)0x7fff001ffa5e = 0x0;
    *(uint8_t*)0x7fff001ffa5d = 0x0;
    *(uint8_t*)0x7fff001ffa5c = 0x0;
    *(uint8_t*)0x7fff001ffa5b = 0x0;
    *(uint8_t*)0x7fff001ffa5a = 0x0;
    *(uint8_t*)0x7fff001ffa59 = 0x0;
    *(uint8_t*)0x7fff001ffa58 = 0x0;
    *(uint8_t*)0x7fff001ffa57 = 0x0;
    *(uint8_t*)0x7fff001ffa56 = 0x0;
    *(uint8_t*)0x7fff001ffa55 = 0x0;
    *(uint8_t*)0x7fff001ffa54 = 0x0;
    *(uint8_t*)0x7fff001ffa53 = 0x0;
    *(uint8_t*)0x7fff001ffa52 = 0x0;
    *(uint8_t*)0x7fff001ffa51 = 0x0;
    *(uint128_t*)0x7fff001ffa50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffa6f = 0x0;
    *(uint8_t*)0x7fff001ffa6e = 0x0;
    *(uint8_t*)0x7fff001ffa6d = 0x0;
    *(uint8_t*)0x7fff001ffa6c = 0x0;
    *(uint8_t*)0x7fff001ffa6b = 0x0;
    *(uint8_t*)0x7fff001ffa6a = 0x0;
    *(uint8_t*)0x7fff001ffa69 = 0x0;
    *(uint8_t*)0x7fff001ffa68 = 0x0;
    *(uint8_t*)0x7fff001ffa67 = 0x0;
    *(uint8_t*)0x7fff001ffa66 = 0x0;
    *(uint8_t*)0x7fff001ffa65 = 0x0;
    *(uint8_t*)0x7fff001ffa64 = 0x0;
    *(uint8_t*)0x7fff001ffa63 = 0x0;
    *(uint8_t*)0x7fff001ffa62 = 0x0;
    *(uint8_t*)0x7fff001ffa61 = 0x0;
    *(uint128_t*)0x7fff001ffa60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffa7f = 0x0;
    *(uint8_t*)0x7fff001ffa7e = 0x0;
    *(uint8_t*)0x7fff001ffa7d = 0x0;
    *(uint8_t*)0x7fff001ffa7c = 0x0;
    *(uint8_t*)0x7fff001ffa7b = 0x0;
    *(uint8_t*)0x7fff001ffa7a = 0x0;
    *(uint8_t*)0x7fff001ffa79 = 0x0;
    *(uint8_t*)0x7fff001ffa78 = 0x0;
    *(uint8_t*)0x7fff001ffa77 = 0x0;
    *(uint8_t*)0x7fff001ffa76 = 0x0;
    *(uint8_t*)0x7fff001ffa75 = 0x0;
    *(uint8_t*)0x7fff001ffa74 = 0x0;
    *(uint8_t*)0x7fff001ffa73 = 0x0;
    *(uint8_t*)0x7fff001ffa72 = 0x0;
    *(uint8_t*)0x7fff001ffa71 = 0x0;
    *(uint128_t*)0x7fff001ffa70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffa8f = 0x0;
    *(uint8_t*)0x7fff001ffa8e = 0x0;
    *(uint8_t*)0x7fff001ffa8d = 0x0;
    *(uint8_t*)0x7fff001ffa8c = 0x0;
    *(uint8_t*)0x7fff001ffa8b = 0x0;
    *(uint8_t*)0x7fff001ffa8a = 0x0;
    *(uint8_t*)0x7fff001ffa89 = 0x0;
    *(uint8_t*)0x7fff001ffa88 = 0x0;
    *(uint8_t*)0x7fff001ffa87 = 0x0;
    *(uint8_t*)0x7fff001ffa86 = 0x0;
    *(uint8_t*)0x7fff001ffa85 = 0x0;
    *(uint8_t*)0x7fff001ffa84 = 0x0;
    *(uint8_t*)0x7fff001ffa83 = 0x0;
    *(uint8_t*)0x7fff001ffa82 = 0x0;
    *(uint8_t*)0x7fff001ffa81 = 0x0;
    *(uint128_t*)0x7fff001ffa80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffa9f = 0x0;
    *(uint8_t*)0x7fff001ffa9e = 0x0;
    *(uint8_t*)0x7fff001ffa9d = 0x0;
    *(uint8_t*)0x7fff001ffa9c = 0x0;
    *(uint8_t*)0x7fff001ffa9b = 0x0;
    *(uint8_t*)0x7fff001ffa9a = 0x0;
    *(uint8_t*)0x7fff001ffa99 = 0x0;
    *(uint8_t*)0x7fff001ffa98 = 0x0;
    *(uint8_t*)0x7fff001ffa97 = 0x0;
    *(uint8_t*)0x7fff001ffa96 = 0x0;
    *(uint8_t*)0x7fff001ffa95 = 0x0;
    *(uint8_t*)0x7fff001ffa94 = 0x0;
    *(uint8_t*)0x7fff001ffa93 = 0x0;
    *(uint8_t*)0x7fff001ffa92 = 0x0;
    *(uint8_t*)0x7fff001ffa91 = 0x0;
    *(uint128_t*)0x7fff001ffa90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffaaf = 0x0;
    *(uint8_t*)0x7fff001ffaae = 0x0;
    *(uint8_t*)0x7fff001ffaad = 0x0;
    *(uint8_t*)0x7fff001ffaac = 0x0;
    *(uint8_t*)0x7fff001ffaab = 0x0;
    *(uint8_t*)0x7fff001ffaaa = 0x0;
    *(uint8_t*)0x7fff001ffaa9 = 0x0;
    *(uint8_t*)0x7fff001ffaa8 = 0x0;
    *(uint8_t*)0x7fff001ffaa7 = 0x0;
    *(uint8_t*)0x7fff001ffaa6 = 0x0;
    *(uint8_t*)0x7fff001ffaa5 = 0x0;
    *(uint8_t*)0x7fff001ffaa4 = 0x0;
    *(uint8_t*)0x7fff001ffaa3 = 0x0;
    *(uint8_t*)0x7fff001ffaa2 = 0x0;
    *(uint8_t*)0x7fff001ffaa1 = 0x0;
    *(uint128_t*)0x7fff001ffaa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffabf = 0x0;
    *(uint8_t*)0x7fff001ffabe = 0x0;
    *(uint8_t*)0x7fff001ffabd = 0x0;
    *(uint8_t*)0x7fff001ffabc = 0x0;
    *(uint8_t*)0x7fff001ffabb = 0x0;
    *(uint8_t*)0x7fff001ffaba = 0x0;
    *(uint8_t*)0x7fff001ffab9 = 0x0;
    *(uint8_t*)0x7fff001ffab8 = 0x0;
    *(uint8_t*)0x7fff001ffab7 = 0x0;
    *(uint8_t*)0x7fff001ffab6 = 0x0;
    *(uint8_t*)0x7fff001ffab5 = 0x0;
    *(uint8_t*)0x7fff001ffab4 = 0x0;
    *(uint8_t*)0x7fff001ffab3 = 0x0;
    *(uint8_t*)0x7fff001ffab2 = 0x0;
    *(uint8_t*)0x7fff001ffab1 = 0x0;
    *(uint128_t*)0x7fff001ffab0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t326;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffacf = 0x0;
    *(uint8_t*)0x7fff001fface = 0x0;
    *(uint8_t*)0x7fff001ffacd = 0x0;
    *(uint8_t*)0x7fff001ffacc = 0x0;
    *(uint8_t*)0x7fff001ffacb = 0x0;
    *(uint8_t*)0x7fff001ffaca = 0x0;
    *(uint8_t*)0x7fff001ffac9 = 0x0;
    *(uint8_t*)0x7fff001ffac8 = 0x0;
    *(uint8_t*)0x7fff001ffac7 = 0x0;
    *(uint8_t*)0x7fff001ffac6 = 0x0;
    *(uint8_t*)0x7fff001ffac5 = 0x0;
    *(uint8_t*)0x7fff001ffac4 = 0x0;
    *(uint8_t*)0x7fff001ffac3 = 0x0;
    *(uint8_t*)0x7fff001ffac2 = 0x0;
    *(uint8_t*)0x7fff001ffac1 = 0x0;
    *(uint128_t*)0x7fff001ffac0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffadf = 0x0;
    *(uint8_t*)0x7fff001ffade = 0x0;
    *(uint8_t*)0x7fff001ffadd = 0x0;
    *(uint8_t*)0x7fff001ffadc = 0x0;
    *(uint8_t*)0x7fff001ffadb = 0x0;
    *(uint8_t*)0x7fff001ffada = 0x0;
    *(uint8_t*)0x7fff001ffad9 = 0x0;
    *(uint8_t*)0x7fff001ffad8 = 0x0;
    *(uint8_t*)0x7fff001ffad7 = 0x0;
    *(uint8_t*)0x7fff001ffad6 = 0x0;
    *(uint8_t*)0x7fff001ffad5 = 0x0;
    *(uint8_t*)0x7fff001ffad4 = 0x0;
    *(uint8_t*)0x7fff001ffad3 = 0x0;
    *(uint8_t*)0x7fff001ffad2 = 0x0;
    *(uint8_t*)0x7fff001ffad1 = 0x0;
    *(uint128_t*)0x7fff001ffad0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffaef = 0x0;
    *(uint8_t*)0x7fff001ffaee = 0x0;
    *(uint8_t*)0x7fff001ffaed = 0x0;
    *(uint8_t*)0x7fff001ffaec = 0x0;
    *(uint8_t*)0x7fff001ffaeb = 0x0;
    *(uint8_t*)0x7fff001ffaea = 0x0;
    *(uint8_t*)0x7fff001ffae9 = 0x0;
    *(uint8_t*)0x7fff001ffae8 = 0x0;
    *(uint8_t*)0x7fff001ffae7 = 0x0;
    *(uint8_t*)0x7fff001ffae6 = 0x0;
    *(uint8_t*)0x7fff001ffae5 = 0x0;
    *(uint8_t*)0x7fff001ffae4 = 0x0;
    *(uint8_t*)0x7fff001ffae3 = 0x0;
    *(uint8_t*)0x7fff001ffae2 = 0x0;
    *(uint8_t*)0x7fff001ffae1 = 0x0;
    *(uint128_t*)0x7fff001ffae0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffaff = 0x0;
    *(uint8_t*)0x7fff001ffafe = 0x0;
    *(uint8_t*)0x7fff001ffafd = 0x0;
    *(uint8_t*)0x7fff001ffafc = 0x0;
    *(uint8_t*)0x7fff001ffafb = 0x0;
    *(uint8_t*)0x7fff001ffafa = 0x0;
    *(uint8_t*)0x7fff001ffaf9 = 0x0;
    *(uint8_t*)0x7fff001ffaf8 = 0x0;
    *(uint8_t*)0x7fff001ffaf7 = 0x0;
    *(uint8_t*)0x7fff001ffaf6 = 0x0;
    *(uint8_t*)0x7fff001ffaf5 = 0x0;
    *(uint8_t*)0x7fff001ffaf4 = 0x0;
    *(uint8_t*)0x7fff001ffaf3 = 0x0;
    *(uint8_t*)0x7fff001ffaf2 = 0x0;
    *(uint8_t*)0x7fff001ffaf1 = 0x0;
    *(uint128_t*)0x7fff001ffaf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffb0f = 0x0;
    *(uint8_t*)0x7fff001ffb0e = 0x0;
    *(uint8_t*)0x7fff001ffb0d = 0x0;
    *(uint8_t*)0x7fff001ffb0c = 0x0;
    *(uint8_t*)0x7fff001ffb0b = 0x0;
    *(uint8_t*)0x7fff001ffb0a = 0x0;
    *(uint8_t*)0x7fff001ffb09 = 0x0;
    *(uint8_t*)0x7fff001ffb08 = 0x0;
    *(uint8_t*)0x7fff001ffb07 = 0x0;
    *(uint8_t*)0x7fff001ffb06 = 0x0;
    *(uint8_t*)0x7fff001ffb05 = 0x0;
    *(uint8_t*)0x7fff001ffb04 = 0x0;
    *(uint8_t*)0x7fff001ffb03 = 0x0;
    *(uint8_t*)0x7fff001ffb02 = 0x0;
    *(uint8_t*)0x7fff001ffb01 = 0x0;
    *(uint128_t*)0x7fff001ffb00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffb1f = 0x0;
    *(uint8_t*)0x7fff001ffb1e = 0x0;
    *(uint8_t*)0x7fff001ffb1d = 0x0;
    *(uint8_t*)0x7fff001ffb1c = 0x0;
    *(uint8_t*)0x7fff001ffb1b = 0x0;
    *(uint8_t*)0x7fff001ffb1a = 0x0;
    *(uint8_t*)0x7fff001ffb19 = 0x0;
    *(uint8_t*)0x7fff001ffb18 = 0x0;
    *(uint8_t*)0x7fff001ffb17 = 0x0;
    *(uint8_t*)0x7fff001ffb16 = 0x0;
    *(uint8_t*)0x7fff001ffb15 = 0x0;
    *(uint8_t*)0x7fff001ffb14 = 0x0;
    *(uint8_t*)0x7fff001ffb13 = 0x0;
    *(uint8_t*)0x7fff001ffb12 = 0x0;
    *(uint8_t*)0x7fff001ffb11 = 0x0;
    *(uint128_t*)0x7fff001ffb10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffb2f = 0x0;
    *(uint8_t*)0x7fff001ffb2e = 0x0;
    *(uint8_t*)0x7fff001ffb2d = 0x0;
    *(uint8_t*)0x7fff001ffb2c = 0x0;
    *(uint8_t*)0x7fff001ffb2b = 0x0;
    *(uint8_t*)0x7fff001ffb2a = 0x0;
    *(uint8_t*)0x7fff001ffb29 = 0x0;
    *(uint8_t*)0x7fff001ffb28 = 0x0;
    *(uint8_t*)0x7fff001ffb27 = 0x0;
    *(uint8_t*)0x7fff001ffb26 = 0x0;
    *(uint8_t*)0x7fff001ffb25 = 0x0;
    *(uint8_t*)0x7fff001ffb24 = 0x0;
    *(uint8_t*)0x7fff001ffb23 = 0x0;
    *(uint8_t*)0x7fff001ffb22 = 0x0;
    *(uint8_t*)0x7fff001ffb21 = 0x0;
    *(uint128_t*)0x7fff001ffb20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffb3f = 0x0;
    *(uint8_t*)0x7fff001ffb3e = 0x0;
    *(uint8_t*)0x7fff001ffb3d = 0x0;
    *(uint8_t*)0x7fff001ffb3c = 0x0;
    *(uint8_t*)0x7fff001ffb3b = 0x0;
    *(uint8_t*)0x7fff001ffb3a = 0x0;
    *(uint8_t*)0x7fff001ffb39 = 0x0;
    *(uint8_t*)0x7fff001ffb38 = 0x0;
    *(uint8_t*)0x7fff001ffb37 = 0x0;
    *(uint8_t*)0x7fff001ffb36 = 0x0;
    *(uint8_t*)0x7fff001ffb35 = 0x0;
    *(uint8_t*)0x7fff001ffb34 = 0x0;
    *(uint8_t*)0x7fff001ffb33 = 0x0;
    *(uint8_t*)0x7fff001ffb32 = 0x0;
    *(uint8_t*)0x7fff001ffb31 = 0x0;
    *(uint128_t*)0x7fff001ffb30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t328;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffb4f = 0x0;
    *(uint8_t*)0x7fff001ffb4e = 0x0;
    *(uint8_t*)0x7fff001ffb4d = 0x0;
    *(uint8_t*)0x7fff001ffb4c = 0x0;
    *(uint8_t*)0x7fff001ffb4b = 0x0;
    *(uint8_t*)0x7fff001ffb4a = 0x0;
    *(uint8_t*)0x7fff001ffb49 = 0x0;
    *(uint8_t*)0x7fff001ffb48 = 0x0;
    *(uint8_t*)0x7fff001ffb47 = 0x0;
    *(uint8_t*)0x7fff001ffb46 = 0x0;
    *(uint8_t*)0x7fff001ffb45 = 0x0;
    *(uint8_t*)0x7fff001ffb44 = 0x0;
    *(uint8_t*)0x7fff001ffb43 = 0x0;
    *(uint8_t*)0x7fff001ffb42 = 0x0;
    *(uint8_t*)0x7fff001ffb41 = 0x0;
    *(uint128_t*)0x7fff001ffb40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffb5f = 0x0;
    *(uint8_t*)0x7fff001ffb5e = 0x0;
    *(uint8_t*)0x7fff001ffb5d = 0x0;
    *(uint8_t*)0x7fff001ffb5c = 0x0;
    *(uint8_t*)0x7fff001ffb5b = 0x0;
    *(uint8_t*)0x7fff001ffb5a = 0x0;
    *(uint8_t*)0x7fff001ffb59 = 0x0;
    *(uint8_t*)0x7fff001ffb58 = 0x0;
    *(uint8_t*)0x7fff001ffb57 = 0x0;
    *(uint8_t*)0x7fff001ffb56 = 0x0;
    *(uint8_t*)0x7fff001ffb55 = 0x0;
    *(uint8_t*)0x7fff001ffb54 = 0x0;
    *(uint8_t*)0x7fff001ffb53 = 0x0;
    *(uint8_t*)0x7fff001ffb52 = 0x0;
    *(uint8_t*)0x7fff001ffb51 = 0x0;
    *(uint128_t*)0x7fff001ffb50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffb6f = 0x0;
    *(uint8_t*)0x7fff001ffb6e = 0x0;
    *(uint8_t*)0x7fff001ffb6d = 0x0;
    *(uint8_t*)0x7fff001ffb6c = 0x0;
    *(uint8_t*)0x7fff001ffb6b = 0x0;
    *(uint8_t*)0x7fff001ffb6a = 0x0;
    *(uint8_t*)0x7fff001ffb69 = 0x0;
    *(uint8_t*)0x7fff001ffb68 = 0x0;
    *(uint8_t*)0x7fff001ffb67 = 0x0;
    *(uint8_t*)0x7fff001ffb66 = 0x0;
    *(uint8_t*)0x7fff001ffb65 = 0x0;
    *(uint8_t*)0x7fff001ffb64 = 0x0;
    *(uint8_t*)0x7fff001ffb63 = 0x0;
    *(uint8_t*)0x7fff001ffb62 = 0x0;
    *(uint8_t*)0x7fff001ffb61 = 0x0;
    *(uint128_t*)0x7fff001ffb60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffb7f = 0x0;
    *(uint8_t*)0x7fff001ffb7e = 0x0;
    *(uint8_t*)0x7fff001ffb7d = 0x0;
    *(uint8_t*)0x7fff001ffb7c = 0x0;
    *(uint8_t*)0x7fff001ffb7b = 0x0;
    *(uint8_t*)0x7fff001ffb7a = 0x0;
    *(uint8_t*)0x7fff001ffb79 = 0x0;
    *(uint8_t*)0x7fff001ffb78 = 0x0;
    *(uint8_t*)0x7fff001ffb77 = 0x0;
    *(uint8_t*)0x7fff001ffb76 = 0x0;
    *(uint8_t*)0x7fff001ffb75 = 0x0;
    *(uint8_t*)0x7fff001ffb74 = 0x0;
    *(uint8_t*)0x7fff001ffb73 = 0x0;
    *(uint8_t*)0x7fff001ffb72 = 0x0;
    *(uint8_t*)0x7fff001ffb71 = 0x0;
    *(uint128_t*)0x7fff001ffb70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffb8f = 0x0;
    *(uint8_t*)0x7fff001ffb8e = 0x0;
    *(uint8_t*)0x7fff001ffb8d = 0x0;
    *(uint8_t*)0x7fff001ffb8c = 0x0;
    *(uint8_t*)0x7fff001ffb8b = 0x0;
    *(uint8_t*)0x7fff001ffb8a = 0x0;
    *(uint8_t*)0x7fff001ffb89 = 0x0;
    *(uint8_t*)0x7fff001ffb88 = 0x0;
    *(uint8_t*)0x7fff001ffb87 = 0x0;
    *(uint8_t*)0x7fff001ffb86 = 0x0;
    *(uint8_t*)0x7fff001ffb85 = 0x0;
    *(uint8_t*)0x7fff001ffb84 = 0x0;
    *(uint8_t*)0x7fff001ffb83 = 0x0;
    *(uint8_t*)0x7fff001ffb82 = 0x0;
    *(uint8_t*)0x7fff001ffb81 = 0x0;
    *(uint128_t*)0x7fff001ffb80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffb9f = 0x0;
    *(uint8_t*)0x7fff001ffb9e = 0x0;
    *(uint8_t*)0x7fff001ffb9d = 0x0;
    *(uint8_t*)0x7fff001ffb9c = 0x0;
    *(uint8_t*)0x7fff001ffb9b = 0x0;
    *(uint8_t*)0x7fff001ffb9a = 0x0;
    *(uint8_t*)0x7fff001ffb99 = 0x0;
    *(uint8_t*)0x7fff001ffb98 = 0x0;
    *(uint8_t*)0x7fff001ffb97 = 0x0;
    *(uint8_t*)0x7fff001ffb96 = 0x0;
    *(uint8_t*)0x7fff001ffb95 = 0x0;
    *(uint8_t*)0x7fff001ffb94 = 0x0;
    *(uint8_t*)0x7fff001ffb93 = 0x0;
    *(uint8_t*)0x7fff001ffb92 = 0x0;
    *(uint8_t*)0x7fff001ffb91 = 0x0;
    *(uint128_t*)0x7fff001ffb90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffbaf = 0x0;
    *(uint8_t*)0x7fff001ffbae = 0x0;
    *(uint8_t*)0x7fff001ffbad = 0x0;
    *(uint8_t*)0x7fff001ffbac = 0x0;
    *(uint8_t*)0x7fff001ffbab = 0x0;
    *(uint8_t*)0x7fff001ffbaa = 0x0;
    *(uint8_t*)0x7fff001ffba9 = 0x0;
    *(uint8_t*)0x7fff001ffba8 = 0x0;
    *(uint8_t*)0x7fff001ffba7 = 0x0;
    *(uint8_t*)0x7fff001ffba6 = 0x0;
    *(uint8_t*)0x7fff001ffba5 = 0x0;
    *(uint8_t*)0x7fff001ffba4 = 0x0;
    *(uint8_t*)0x7fff001ffba3 = 0x0;
    *(uint8_t*)0x7fff001ffba2 = 0x0;
    *(uint8_t*)0x7fff001ffba1 = 0x0;
    *(uint128_t*)0x7fff001ffba0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffbbf = 0x0;
    *(uint8_t*)0x7fff001ffbbe = 0x0;
    *(uint8_t*)0x7fff001ffbbd = 0x0;
    *(uint8_t*)0x7fff001ffbbc = 0x0;
    *(uint8_t*)0x7fff001ffbbb = 0x0;
    *(uint8_t*)0x7fff001ffbba = 0x0;
    *(uint8_t*)0x7fff001ffbb9 = 0x0;
    *(uint8_t*)0x7fff001ffbb8 = 0x0;
    *(uint8_t*)0x7fff001ffbb7 = 0x0;
    *(uint8_t*)0x7fff001ffbb6 = 0x0;
    *(uint8_t*)0x7fff001ffbb5 = 0x0;
    *(uint8_t*)0x7fff001ffbb4 = 0x0;
    *(uint8_t*)0x7fff001ffbb3 = 0x0;
    *(uint8_t*)0x7fff001ffbb2 = 0x0;
    *(uint8_t*)0x7fff001ffbb1 = 0x0;
    *(uint128_t*)0x7fff001ffbb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t330;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffbcf = 0x0;
    *(uint8_t*)0x7fff001ffbce = 0x0;
    *(uint8_t*)0x7fff001ffbcd = 0x0;
    *(uint8_t*)0x7fff001ffbcc = 0x0;
    *(uint8_t*)0x7fff001ffbcb = 0x0;
    *(uint8_t*)0x7fff001ffbca = 0x0;
    *(uint8_t*)0x7fff001ffbc9 = 0x0;
    *(uint8_t*)0x7fff001ffbc8 = 0x0;
    *(uint8_t*)0x7fff001ffbc7 = 0x0;
    *(uint8_t*)0x7fff001ffbc6 = 0x0;
    *(uint8_t*)0x7fff001ffbc5 = 0x0;
    *(uint8_t*)0x7fff001ffbc4 = 0x0;
    *(uint8_t*)0x7fff001ffbc3 = 0x0;
    *(uint8_t*)0x7fff001ffbc2 = 0x0;
    *(uint8_t*)0x7fff001ffbc1 = 0x0;
    *(uint128_t*)0x7fff001ffbc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffbdf = 0x0;
    *(uint8_t*)0x7fff001ffbde = 0x0;
    *(uint8_t*)0x7fff001ffbdd = 0x0;
    *(uint8_t*)0x7fff001ffbdc = 0x0;
    *(uint8_t*)0x7fff001ffbdb = 0x0;
    *(uint8_t*)0x7fff001ffbda = 0x0;
    *(uint8_t*)0x7fff001ffbd9 = 0x0;
    *(uint8_t*)0x7fff001ffbd8 = 0x0;
    *(uint8_t*)0x7fff001ffbd7 = 0x0;
    *(uint8_t*)0x7fff001ffbd6 = 0x0;
    *(uint8_t*)0x7fff001ffbd5 = 0x0;
    *(uint8_t*)0x7fff001ffbd4 = 0x0;
    *(uint8_t*)0x7fff001ffbd3 = 0x0;
    *(uint8_t*)0x7fff001ffbd2 = 0x0;
    *(uint8_t*)0x7fff001ffbd1 = 0x0;
    *(uint128_t*)0x7fff001ffbd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffbef = 0x0;
    *(uint8_t*)0x7fff001ffbee = 0x0;
    *(uint8_t*)0x7fff001ffbed = 0x0;
    *(uint8_t*)0x7fff001ffbec = 0x0;
    *(uint8_t*)0x7fff001ffbeb = 0x0;
    *(uint8_t*)0x7fff001ffbea = 0x0;
    *(uint8_t*)0x7fff001ffbe9 = 0x0;
    *(uint8_t*)0x7fff001ffbe8 = 0x0;
    *(uint8_t*)0x7fff001ffbe7 = 0x0;
    *(uint8_t*)0x7fff001ffbe6 = 0x0;
    *(uint8_t*)0x7fff001ffbe5 = 0x0;
    *(uint8_t*)0x7fff001ffbe4 = 0x0;
    *(uint8_t*)0x7fff001ffbe3 = 0x0;
    *(uint8_t*)0x7fff001ffbe2 = 0x0;
    *(uint8_t*)0x7fff001ffbe1 = 0x0;
    *(uint128_t*)0x7fff001ffbe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffbff = 0x0;
    *(uint8_t*)0x7fff001ffbfe = 0x0;
    *(uint8_t*)0x7fff001ffbfd = 0x0;
    *(uint8_t*)0x7fff001ffbfc = 0x0;
    *(uint8_t*)0x7fff001ffbfb = 0x0;
    *(uint8_t*)0x7fff001ffbfa = 0x0;
    *(uint8_t*)0x7fff001ffbf9 = 0x0;
    *(uint8_t*)0x7fff001ffbf8 = 0x0;
    *(uint8_t*)0x7fff001ffbf7 = 0x0;
    *(uint8_t*)0x7fff001ffbf6 = 0x0;
    *(uint8_t*)0x7fff001ffbf5 = 0x0;
    *(uint8_t*)0x7fff001ffbf4 = 0x0;
    *(uint8_t*)0x7fff001ffbf3 = 0x0;
    *(uint8_t*)0x7fff001ffbf2 = 0x0;
    *(uint8_t*)0x7fff001ffbf1 = 0x0;
    *(uint128_t*)0x7fff001ffbf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffc0f = 0x0;
    *(uint8_t*)0x7fff001ffc0e = 0x0;
    *(uint8_t*)0x7fff001ffc0d = 0x0;
    *(uint8_t*)0x7fff001ffc0c = 0x0;
    *(uint8_t*)0x7fff001ffc0b = 0x0;
    *(uint8_t*)0x7fff001ffc0a = 0x0;
    *(uint8_t*)0x7fff001ffc09 = 0x0;
    *(uint8_t*)0x7fff001ffc08 = 0x0;
    *(uint8_t*)0x7fff001ffc07 = 0x0;
    *(uint8_t*)0x7fff001ffc06 = 0x0;
    *(uint8_t*)0x7fff001ffc05 = 0x0;
    *(uint8_t*)0x7fff001ffc04 = 0x0;
    *(uint8_t*)0x7fff001ffc03 = 0x0;
    *(uint8_t*)0x7fff001ffc02 = 0x0;
    *(uint8_t*)0x7fff001ffc01 = 0x0;
    *(uint128_t*)0x7fff001ffc00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffc1f = 0x0;
    *(uint8_t*)0x7fff001ffc1e = 0x0;
    *(uint8_t*)0x7fff001ffc1d = 0x0;
    *(uint8_t*)0x7fff001ffc1c = 0x0;
    *(uint8_t*)0x7fff001ffc1b = 0x0;
    *(uint8_t*)0x7fff001ffc1a = 0x0;
    *(uint8_t*)0x7fff001ffc19 = 0x0;
    *(uint8_t*)0x7fff001ffc18 = 0x0;
    *(uint8_t*)0x7fff001ffc17 = 0x0;
    *(uint8_t*)0x7fff001ffc16 = 0x0;
    *(uint8_t*)0x7fff001ffc15 = 0x0;
    *(uint8_t*)0x7fff001ffc14 = 0x0;
    *(uint8_t*)0x7fff001ffc13 = 0x0;
    *(uint8_t*)0x7fff001ffc12 = 0x0;
    *(uint8_t*)0x7fff001ffc11 = 0x0;
    *(uint128_t*)0x7fff001ffc10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffc2f = 0x0;
    *(uint8_t*)0x7fff001ffc2e = 0x0;
    *(uint8_t*)0x7fff001ffc2d = 0x0;
    *(uint8_t*)0x7fff001ffc2c = 0x0;
    *(uint8_t*)0x7fff001ffc2b = 0x0;
    *(uint8_t*)0x7fff001ffc2a = 0x0;
    *(uint8_t*)0x7fff001ffc29 = 0x0;
    *(uint8_t*)0x7fff001ffc28 = 0x0;
    *(uint8_t*)0x7fff001ffc27 = 0x0;
    *(uint8_t*)0x7fff001ffc26 = 0x0;
    *(uint8_t*)0x7fff001ffc25 = 0x0;
    *(uint8_t*)0x7fff001ffc24 = 0x0;
    *(uint8_t*)0x7fff001ffc23 = 0x0;
    *(uint8_t*)0x7fff001ffc22 = 0x0;
    *(uint8_t*)0x7fff001ffc21 = 0x0;
    *(uint128_t*)0x7fff001ffc20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffc3f = 0x0;
    *(uint8_t*)0x7fff001ffc3e = 0x0;
    *(uint8_t*)0x7fff001ffc3d = 0x0;
    *(uint8_t*)0x7fff001ffc3c = 0x0;
    *(uint8_t*)0x7fff001ffc3b = 0x0;
    *(uint8_t*)0x7fff001ffc3a = 0x0;
    *(uint8_t*)0x7fff001ffc39 = 0x0;
    *(uint8_t*)0x7fff001ffc38 = 0x0;
    *(uint8_t*)0x7fff001ffc37 = 0x0;
    *(uint8_t*)0x7fff001ffc36 = 0x0;
    *(uint8_t*)0x7fff001ffc35 = 0x0;
    *(uint8_t*)0x7fff001ffc34 = 0x0;
    *(uint8_t*)0x7fff001ffc33 = 0x0;
    *(uint8_t*)0x7fff001ffc32 = 0x0;
    *(uint8_t*)0x7fff001ffc31 = 0x0;
    *(uint128_t*)0x7fff001ffc30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t332;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffc4f = 0x0;
    *(uint8_t*)0x7fff001ffc4e = 0x0;
    *(uint8_t*)0x7fff001ffc4d = 0x0;
    *(uint8_t*)0x7fff001ffc4c = 0x0;
    *(uint8_t*)0x7fff001ffc4b = 0x0;
    *(uint8_t*)0x7fff001ffc4a = 0x0;
    *(uint8_t*)0x7fff001ffc49 = 0x0;
    *(uint8_t*)0x7fff001ffc48 = 0x0;
    *(uint8_t*)0x7fff001ffc47 = 0x0;
    *(uint8_t*)0x7fff001ffc46 = 0x0;
    *(uint8_t*)0x7fff001ffc45 = 0x0;
    *(uint8_t*)0x7fff001ffc44 = 0x0;
    *(uint8_t*)0x7fff001ffc43 = 0x0;
    *(uint8_t*)0x7fff001ffc42 = 0x0;
    *(uint8_t*)0x7fff001ffc41 = 0x0;
    *(uint128_t*)0x7fff001ffc40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffc5f = 0x0;
    *(uint8_t*)0x7fff001ffc5e = 0x0;
    *(uint8_t*)0x7fff001ffc5d = 0x0;
    *(uint8_t*)0x7fff001ffc5c = 0x0;
    *(uint8_t*)0x7fff001ffc5b = 0x0;
    *(uint8_t*)0x7fff001ffc5a = 0x0;
    *(uint8_t*)0x7fff001ffc59 = 0x0;
    *(uint8_t*)0x7fff001ffc58 = 0x0;
    *(uint8_t*)0x7fff001ffc57 = 0x0;
    *(uint8_t*)0x7fff001ffc56 = 0x0;
    *(uint8_t*)0x7fff001ffc55 = 0x0;
    *(uint8_t*)0x7fff001ffc54 = 0x0;
    *(uint8_t*)0x7fff001ffc53 = 0x0;
    *(uint8_t*)0x7fff001ffc52 = 0x0;
    *(uint8_t*)0x7fff001ffc51 = 0x0;
    *(uint128_t*)0x7fff001ffc50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffc6f = 0x0;
    *(uint8_t*)0x7fff001ffc6e = 0x0;
    *(uint8_t*)0x7fff001ffc6d = 0x0;
    *(uint8_t*)0x7fff001ffc6c = 0x0;
    *(uint8_t*)0x7fff001ffc6b = 0x0;
    *(uint8_t*)0x7fff001ffc6a = 0x0;
    *(uint8_t*)0x7fff001ffc69 = 0x0;
    *(uint8_t*)0x7fff001ffc68 = 0x0;
    *(uint8_t*)0x7fff001ffc67 = 0x0;
    *(uint8_t*)0x7fff001ffc66 = 0x0;
    *(uint8_t*)0x7fff001ffc65 = 0x0;
    *(uint8_t*)0x7fff001ffc64 = 0x0;
    *(uint8_t*)0x7fff001ffc63 = 0x0;
    *(uint8_t*)0x7fff001ffc62 = 0x0;
    *(uint8_t*)0x7fff001ffc61 = 0x0;
    *(uint128_t*)0x7fff001ffc60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffc7f = 0x0;
    *(uint8_t*)0x7fff001ffc7e = 0x0;
    *(uint8_t*)0x7fff001ffc7d = 0x0;
    *(uint8_t*)0x7fff001ffc7c = 0x0;
    *(uint8_t*)0x7fff001ffc7b = 0x0;
    *(uint8_t*)0x7fff001ffc7a = 0x0;
    *(uint8_t*)0x7fff001ffc79 = 0x0;
    *(uint8_t*)0x7fff001ffc78 = 0x0;
    *(uint8_t*)0x7fff001ffc77 = 0x0;
    *(uint8_t*)0x7fff001ffc76 = 0x0;
    *(uint8_t*)0x7fff001ffc75 = 0x0;
    *(uint8_t*)0x7fff001ffc74 = 0x0;
    *(uint8_t*)0x7fff001ffc73 = 0x0;
    *(uint8_t*)0x7fff001ffc72 = 0x0;
    *(uint8_t*)0x7fff001ffc71 = 0x0;
    *(uint128_t*)0x7fff001ffc70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffc8f = 0x0;
    *(uint8_t*)0x7fff001ffc8e = 0x0;
    *(uint8_t*)0x7fff001ffc8d = 0x0;
    *(uint8_t*)0x7fff001ffc8c = 0x0;
    *(uint8_t*)0x7fff001ffc8b = 0x0;
    *(uint8_t*)0x7fff001ffc8a = 0x0;
    *(uint8_t*)0x7fff001ffc89 = 0x0;
    *(uint8_t*)0x7fff001ffc88 = 0x0;
    *(uint8_t*)0x7fff001ffc87 = 0x0;
    *(uint8_t*)0x7fff001ffc86 = 0x0;
    *(uint8_t*)0x7fff001ffc85 = 0x0;
    *(uint8_t*)0x7fff001ffc84 = 0x0;
    *(uint8_t*)0x7fff001ffc83 = 0x0;
    *(uint8_t*)0x7fff001ffc82 = 0x0;
    *(uint8_t*)0x7fff001ffc81 = 0x0;
    *(uint128_t*)0x7fff001ffc80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffc9f = 0x0;
    *(uint8_t*)0x7fff001ffc9e = 0x0;
    *(uint8_t*)0x7fff001ffc9d = 0x0;
    *(uint8_t*)0x7fff001ffc9c = 0x0;
    *(uint8_t*)0x7fff001ffc9b = 0x0;
    *(uint8_t*)0x7fff001ffc9a = 0x0;
    *(uint8_t*)0x7fff001ffc99 = 0x0;
    *(uint8_t*)0x7fff001ffc98 = 0x0;
    *(uint8_t*)0x7fff001ffc97 = 0x0;
    *(uint8_t*)0x7fff001ffc96 = 0x0;
    *(uint8_t*)0x7fff001ffc95 = 0x0;
    *(uint8_t*)0x7fff001ffc94 = 0x0;
    *(uint8_t*)0x7fff001ffc93 = 0x0;
    *(uint8_t*)0x7fff001ffc92 = 0x0;
    *(uint8_t*)0x7fff001ffc91 = 0x0;
    *(uint128_t*)0x7fff001ffc90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffcaf = 0x0;
    *(uint8_t*)0x7fff001ffcae = 0x0;
    *(uint8_t*)0x7fff001ffcad = 0x0;
    *(uint8_t*)0x7fff001ffcac = 0x0;
    *(uint8_t*)0x7fff001ffcab = 0x0;
    *(uint8_t*)0x7fff001ffcaa = 0x0;
    *(uint8_t*)0x7fff001ffca9 = 0x0;
    *(uint8_t*)0x7fff001ffca8 = 0x0;
    *(uint8_t*)0x7fff001ffca7 = 0x0;
    *(uint8_t*)0x7fff001ffca6 = 0x0;
    *(uint8_t*)0x7fff001ffca5 = 0x0;
    *(uint8_t*)0x7fff001ffca4 = 0x0;
    *(uint8_t*)0x7fff001ffca3 = 0x0;
    *(uint8_t*)0x7fff001ffca2 = 0x0;
    *(uint8_t*)0x7fff001ffca1 = 0x0;
    *(uint128_t*)0x7fff001ffca0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffcbf = 0x0;
    *(uint8_t*)0x7fff001ffcbe = 0x0;
    *(uint8_t*)0x7fff001ffcbd = 0x0;
    *(uint8_t*)0x7fff001ffcbc = 0x0;
    *(uint8_t*)0x7fff001ffcbb = 0x0;
    *(uint8_t*)0x7fff001ffcba = 0x0;
    *(uint8_t*)0x7fff001ffcb9 = 0x0;
    *(uint8_t*)0x7fff001ffcb8 = 0x0;
    *(uint8_t*)0x7fff001ffcb7 = 0x0;
    *(uint8_t*)0x7fff001ffcb6 = 0x0;
    *(uint8_t*)0x7fff001ffcb5 = 0x0;
    *(uint8_t*)0x7fff001ffcb4 = 0x0;
    *(uint8_t*)0x7fff001ffcb3 = 0x0;
    *(uint8_t*)0x7fff001ffcb2 = 0x0;
    *(uint8_t*)0x7fff001ffcb1 = 0x0;
    *(uint128_t*)0x7fff001ffcb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t334;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffccf = 0x0;
    *(uint8_t*)0x7fff001ffcce = 0x0;
    *(uint8_t*)0x7fff001ffccd = 0x0;
    *(uint8_t*)0x7fff001ffccc = 0x0;
    *(uint8_t*)0x7fff001ffccb = 0x0;
    *(uint8_t*)0x7fff001ffcca = 0x0;
    *(uint8_t*)0x7fff001ffcc9 = 0x0;
    *(uint8_t*)0x7fff001ffcc8 = 0x0;
    *(uint8_t*)0x7fff001ffcc7 = 0x0;
    *(uint8_t*)0x7fff001ffcc6 = 0x0;
    *(uint8_t*)0x7fff001ffcc5 = 0x0;
    *(uint8_t*)0x7fff001ffcc4 = 0x0;
    *(uint8_t*)0x7fff001ffcc3 = 0x0;
    *(uint8_t*)0x7fff001ffcc2 = 0x0;
    *(uint8_t*)0x7fff001ffcc1 = 0x0;
    *(uint128_t*)0x7fff001ffcc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffcdf = 0x0;
    *(uint8_t*)0x7fff001ffcde = 0x0;
    *(uint8_t*)0x7fff001ffcdd = 0x0;
    *(uint8_t*)0x7fff001ffcdc = 0x0;
    *(uint8_t*)0x7fff001ffcdb = 0x0;
    *(uint8_t*)0x7fff001ffcda = 0x0;
    *(uint8_t*)0x7fff001ffcd9 = 0x0;
    *(uint8_t*)0x7fff001ffcd8 = 0x0;
    *(uint8_t*)0x7fff001ffcd7 = 0x0;
    *(uint8_t*)0x7fff001ffcd6 = 0x0;
    *(uint8_t*)0x7fff001ffcd5 = 0x0;
    *(uint8_t*)0x7fff001ffcd4 = 0x0;
    *(uint8_t*)0x7fff001ffcd3 = 0x0;
    *(uint8_t*)0x7fff001ffcd2 = 0x0;
    *(uint8_t*)0x7fff001ffcd1 = 0x0;
    *(uint128_t*)0x7fff001ffcd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffcef = 0x0;
    *(uint8_t*)0x7fff001ffcee = 0x0;
    *(uint8_t*)0x7fff001ffced = 0x0;
    *(uint8_t*)0x7fff001ffcec = 0x0;
    *(uint8_t*)0x7fff001ffceb = 0x0;
    *(uint8_t*)0x7fff001ffcea = 0x0;
    *(uint8_t*)0x7fff001ffce9 = 0x0;
    *(uint8_t*)0x7fff001ffce8 = 0x0;
    *(uint8_t*)0x7fff001ffce7 = 0x0;
    *(uint8_t*)0x7fff001ffce6 = 0x0;
    *(uint8_t*)0x7fff001ffce5 = 0x0;
    *(uint8_t*)0x7fff001ffce4 = 0x0;
    *(uint8_t*)0x7fff001ffce3 = 0x0;
    *(uint8_t*)0x7fff001ffce2 = 0x0;
    *(uint8_t*)0x7fff001ffce1 = 0x0;
    *(uint128_t*)0x7fff001ffce0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffcff = 0x0;
    *(uint8_t*)0x7fff001ffcfe = 0x0;
    *(uint8_t*)0x7fff001ffcfd = 0x0;
    *(uint8_t*)0x7fff001ffcfc = 0x0;
    *(uint8_t*)0x7fff001ffcfb = 0x0;
    *(uint8_t*)0x7fff001ffcfa = 0x0;
    *(uint8_t*)0x7fff001ffcf9 = 0x0;
    *(uint8_t*)0x7fff001ffcf8 = 0x0;
    *(uint8_t*)0x7fff001ffcf7 = 0x0;
    *(uint8_t*)0x7fff001ffcf6 = 0x0;
    *(uint8_t*)0x7fff001ffcf5 = 0x0;
    *(uint8_t*)0x7fff001ffcf4 = 0x0;
    *(uint8_t*)0x7fff001ffcf3 = 0x0;
    *(uint8_t*)0x7fff001ffcf2 = 0x0;
    *(uint8_t*)0x7fff001ffcf1 = 0x0;
    *(uint128_t*)0x7fff001ffcf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffd0f = 0x0;
    *(uint8_t*)0x7fff001ffd0e = 0x0;
    *(uint8_t*)0x7fff001ffd0d = 0x0;
    *(uint8_t*)0x7fff001ffd0c = 0x0;
    *(uint8_t*)0x7fff001ffd0b = 0x0;
    *(uint8_t*)0x7fff001ffd0a = 0x0;
    *(uint8_t*)0x7fff001ffd09 = 0x0;
    *(uint8_t*)0x7fff001ffd08 = 0x0;
    *(uint8_t*)0x7fff001ffd07 = 0x0;
    *(uint8_t*)0x7fff001ffd06 = 0x0;
    *(uint8_t*)0x7fff001ffd05 = 0x0;
    *(uint8_t*)0x7fff001ffd04 = 0x0;
    *(uint8_t*)0x7fff001ffd03 = 0x0;
    *(uint8_t*)0x7fff001ffd02 = 0x0;
    *(uint8_t*)0x7fff001ffd01 = 0x0;
    *(uint128_t*)0x7fff001ffd00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffd1f = 0x0;
    *(uint8_t*)0x7fff001ffd1e = 0x0;
    *(uint8_t*)0x7fff001ffd1d = 0x0;
    *(uint8_t*)0x7fff001ffd1c = 0x0;
    *(uint8_t*)0x7fff001ffd1b = 0x0;
    *(uint8_t*)0x7fff001ffd1a = 0x0;
    *(uint8_t*)0x7fff001ffd19 = 0x0;
    *(uint8_t*)0x7fff001ffd18 = 0x0;
    *(uint8_t*)0x7fff001ffd17 = 0x0;
    *(uint8_t*)0x7fff001ffd16 = 0x0;
    *(uint8_t*)0x7fff001ffd15 = 0x0;
    *(uint8_t*)0x7fff001ffd14 = 0x0;
    *(uint8_t*)0x7fff001ffd13 = 0x0;
    *(uint8_t*)0x7fff001ffd12 = 0x0;
    *(uint8_t*)0x7fff001ffd11 = 0x0;
    *(uint128_t*)0x7fff001ffd10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffd2f = 0x0;
    *(uint8_t*)0x7fff001ffd2e = 0x0;
    *(uint8_t*)0x7fff001ffd2d = 0x0;
    *(uint8_t*)0x7fff001ffd2c = 0x0;
    *(uint8_t*)0x7fff001ffd2b = 0x0;
    *(uint8_t*)0x7fff001ffd2a = 0x0;
    *(uint8_t*)0x7fff001ffd29 = 0x0;
    *(uint8_t*)0x7fff001ffd28 = 0x0;
    *(uint8_t*)0x7fff001ffd27 = 0x0;
    *(uint8_t*)0x7fff001ffd26 = 0x0;
    *(uint8_t*)0x7fff001ffd25 = 0x0;
    *(uint8_t*)0x7fff001ffd24 = 0x0;
    *(uint8_t*)0x7fff001ffd23 = 0x0;
    *(uint8_t*)0x7fff001ffd22 = 0x0;
    *(uint8_t*)0x7fff001ffd21 = 0x0;
    *(uint128_t*)0x7fff001ffd20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffd3f = 0x0;
    *(uint8_t*)0x7fff001ffd3e = 0x0;
    *(uint8_t*)0x7fff001ffd3d = 0x0;
    *(uint8_t*)0x7fff001ffd3c = 0x0;
    *(uint8_t*)0x7fff001ffd3b = 0x0;
    *(uint8_t*)0x7fff001ffd3a = 0x0;
    *(uint8_t*)0x7fff001ffd39 = 0x0;
    *(uint8_t*)0x7fff001ffd38 = 0x0;
    *(uint8_t*)0x7fff001ffd37 = 0x0;
    *(uint8_t*)0x7fff001ffd36 = 0x0;
    *(uint8_t*)0x7fff001ffd35 = 0x0;
    *(uint8_t*)0x7fff001ffd34 = 0x0;
    *(uint8_t*)0x7fff001ffd33 = 0x0;
    *(uint8_t*)0x7fff001ffd32 = 0x0;
    *(uint8_t*)0x7fff001ffd31 = 0x0;
    *(uint128_t*)0x7fff001ffd30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t336;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffd4f = 0x0;
    *(uint8_t*)0x7fff001ffd4e = 0x0;
    *(uint8_t*)0x7fff001ffd4d = 0x0;
    *(uint8_t*)0x7fff001ffd4c = 0x0;
    *(uint8_t*)0x7fff001ffd4b = 0x0;
    *(uint8_t*)0x7fff001ffd4a = 0x0;
    *(uint8_t*)0x7fff001ffd49 = 0x0;
    *(uint8_t*)0x7fff001ffd48 = 0x0;
    *(uint8_t*)0x7fff001ffd47 = 0x0;
    *(uint8_t*)0x7fff001ffd46 = 0x0;
    *(uint8_t*)0x7fff001ffd45 = 0x0;
    *(uint8_t*)0x7fff001ffd44 = 0x0;
    *(uint8_t*)0x7fff001ffd43 = 0x0;
    *(uint8_t*)0x7fff001ffd42 = 0x0;
    *(uint8_t*)0x7fff001ffd41 = 0x0;
    *(uint128_t*)0x7fff001ffd40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffd5f = 0x0;
    *(uint8_t*)0x7fff001ffd5e = 0x0;
    *(uint8_t*)0x7fff001ffd5d = 0x0;
    *(uint8_t*)0x7fff001ffd5c = 0x0;
    *(uint8_t*)0x7fff001ffd5b = 0x0;
    *(uint8_t*)0x7fff001ffd5a = 0x0;
    *(uint8_t*)0x7fff001ffd59 = 0x0;
    *(uint8_t*)0x7fff001ffd58 = 0x0;
    *(uint8_t*)0x7fff001ffd57 = 0x0;
    *(uint8_t*)0x7fff001ffd56 = 0x0;
    *(uint8_t*)0x7fff001ffd55 = 0x0;
    *(uint8_t*)0x7fff001ffd54 = 0x0;
    *(uint8_t*)0x7fff001ffd53 = 0x0;
    *(uint8_t*)0x7fff001ffd52 = 0x0;
    *(uint8_t*)0x7fff001ffd51 = 0x0;
    *(uint128_t*)0x7fff001ffd50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffd6f = 0x0;
    *(uint8_t*)0x7fff001ffd6e = 0x0;
    *(uint8_t*)0x7fff001ffd6d = 0x0;
    *(uint8_t*)0x7fff001ffd6c = 0x0;
    *(uint8_t*)0x7fff001ffd6b = 0x0;
    *(uint8_t*)0x7fff001ffd6a = 0x0;
    *(uint8_t*)0x7fff001ffd69 = 0x0;
    *(uint8_t*)0x7fff001ffd68 = 0x0;
    *(uint8_t*)0x7fff001ffd67 = 0x0;
    *(uint8_t*)0x7fff001ffd66 = 0x0;
    *(uint8_t*)0x7fff001ffd65 = 0x0;
    *(uint8_t*)0x7fff001ffd64 = 0x0;
    *(uint8_t*)0x7fff001ffd63 = 0x0;
    *(uint8_t*)0x7fff001ffd62 = 0x0;
    *(uint8_t*)0x7fff001ffd61 = 0x0;
    *(uint128_t*)0x7fff001ffd60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffd7f = 0x0;
    *(uint8_t*)0x7fff001ffd7e = 0x0;
    *(uint8_t*)0x7fff001ffd7d = 0x0;
    *(uint8_t*)0x7fff001ffd7c = 0x0;
    *(uint8_t*)0x7fff001ffd7b = 0x0;
    *(uint8_t*)0x7fff001ffd7a = 0x0;
    *(uint8_t*)0x7fff001ffd79 = 0x0;
    *(uint8_t*)0x7fff001ffd78 = 0x0;
    *(uint8_t*)0x7fff001ffd77 = 0x0;
    *(uint8_t*)0x7fff001ffd76 = 0x0;
    *(uint8_t*)0x7fff001ffd75 = 0x0;
    *(uint8_t*)0x7fff001ffd74 = 0x0;
    *(uint8_t*)0x7fff001ffd73 = 0x0;
    *(uint8_t*)0x7fff001ffd72 = 0x0;
    *(uint8_t*)0x7fff001ffd71 = 0x0;
    *(uint128_t*)0x7fff001ffd70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffd8f = 0x0;
    *(uint8_t*)0x7fff001ffd8e = 0x0;
    *(uint8_t*)0x7fff001ffd8d = 0x0;
    *(uint8_t*)0x7fff001ffd8c = 0x0;
    *(uint8_t*)0x7fff001ffd8b = 0x0;
    *(uint8_t*)0x7fff001ffd8a = 0x0;
    *(uint8_t*)0x7fff001ffd89 = 0x0;
    *(uint8_t*)0x7fff001ffd88 = 0x0;
    *(uint8_t*)0x7fff001ffd87 = 0x0;
    *(uint8_t*)0x7fff001ffd86 = 0x0;
    *(uint8_t*)0x7fff001ffd85 = 0x0;
    *(uint8_t*)0x7fff001ffd84 = 0x0;
    *(uint8_t*)0x7fff001ffd83 = 0x0;
    *(uint8_t*)0x7fff001ffd82 = 0x0;
    *(uint8_t*)0x7fff001ffd81 = 0x0;
    *(uint128_t*)0x7fff001ffd80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffd9f = 0x0;
    *(uint8_t*)0x7fff001ffd9e = 0x0;
    *(uint8_t*)0x7fff001ffd9d = 0x0;
    *(uint8_t*)0x7fff001ffd9c = 0x0;
    *(uint8_t*)0x7fff001ffd9b = 0x0;
    *(uint8_t*)0x7fff001ffd9a = 0x0;
    *(uint8_t*)0x7fff001ffd99 = 0x0;
    *(uint8_t*)0x7fff001ffd98 = 0x0;
    *(uint8_t*)0x7fff001ffd97 = 0x0;
    *(uint8_t*)0x7fff001ffd96 = 0x0;
    *(uint8_t*)0x7fff001ffd95 = 0x0;
    *(uint8_t*)0x7fff001ffd94 = 0x0;
    *(uint8_t*)0x7fff001ffd93 = 0x0;
    *(uint8_t*)0x7fff001ffd92 = 0x0;
    *(uint8_t*)0x7fff001ffd91 = 0x0;
    *(uint128_t*)0x7fff001ffd90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffdaf = 0x0;
    *(uint8_t*)0x7fff001ffdae = 0x0;
    *(uint8_t*)0x7fff001ffdad = 0x0;
    *(uint8_t*)0x7fff001ffdac = 0x0;
    *(uint8_t*)0x7fff001ffdab = 0x0;
    *(uint8_t*)0x7fff001ffdaa = 0x0;
    *(uint8_t*)0x7fff001ffda9 = 0x0;
    *(uint8_t*)0x7fff001ffda8 = 0x0;
    *(uint8_t*)0x7fff001ffda7 = 0x0;
    *(uint8_t*)0x7fff001ffda6 = 0x0;
    *(uint8_t*)0x7fff001ffda5 = 0x0;
    *(uint8_t*)0x7fff001ffda4 = 0x0;
    *(uint8_t*)0x7fff001ffda3 = 0x0;
    *(uint8_t*)0x7fff001ffda2 = 0x0;
    *(uint8_t*)0x7fff001ffda1 = 0x0;
    *(uint128_t*)0x7fff001ffda0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffdbf = 0x0;
    *(uint8_t*)0x7fff001ffdbe = 0x0;
    *(uint8_t*)0x7fff001ffdbd = 0x0;
    *(uint8_t*)0x7fff001ffdbc = 0x0;
    *(uint8_t*)0x7fff001ffdbb = 0x0;
    *(uint8_t*)0x7fff001ffdba = 0x0;
    *(uint8_t*)0x7fff001ffdb9 = 0x0;
    *(uint8_t*)0x7fff001ffdb8 = 0x0;
    *(uint8_t*)0x7fff001ffdb7 = 0x0;
    *(uint8_t*)0x7fff001ffdb6 = 0x0;
    *(uint8_t*)0x7fff001ffdb5 = 0x0;
    *(uint8_t*)0x7fff001ffdb4 = 0x0;
    *(uint8_t*)0x7fff001ffdb3 = 0x0;
    *(uint8_t*)0x7fff001ffdb2 = 0x0;
    *(uint8_t*)0x7fff001ffdb1 = 0x0;
    *(uint128_t*)0x7fff001ffdb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t338;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffdcf = 0x0;
    *(uint8_t*)0x7fff001ffdce = 0x0;
    *(uint8_t*)0x7fff001ffdcd = 0x0;
    *(uint8_t*)0x7fff001ffdcc = 0x0;
    *(uint8_t*)0x7fff001ffdcb = 0x0;
    *(uint8_t*)0x7fff001ffdca = 0x0;
    *(uint8_t*)0x7fff001ffdc9 = 0x0;
    *(uint8_t*)0x7fff001ffdc8 = 0x0;
    *(uint8_t*)0x7fff001ffdc7 = 0x0;
    *(uint8_t*)0x7fff001ffdc6 = 0x0;
    *(uint8_t*)0x7fff001ffdc5 = 0x0;
    *(uint8_t*)0x7fff001ffdc4 = 0x0;
    *(uint8_t*)0x7fff001ffdc3 = 0x0;
    *(uint8_t*)0x7fff001ffdc2 = 0x0;
    *(uint8_t*)0x7fff001ffdc1 = 0x0;
    *(uint128_t*)0x7fff001ffdc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffddf = 0x0;
    *(uint8_t*)0x7fff001ffdde = 0x0;
    *(uint8_t*)0x7fff001ffddd = 0x0;
    *(uint8_t*)0x7fff001ffddc = 0x0;
    *(uint8_t*)0x7fff001ffddb = 0x0;
    *(uint8_t*)0x7fff001ffdda = 0x0;
    *(uint8_t*)0x7fff001ffdd9 = 0x0;
    *(uint8_t*)0x7fff001ffdd8 = 0x0;
    *(uint8_t*)0x7fff001ffdd7 = 0x0;
    *(uint8_t*)0x7fff001ffdd6 = 0x0;
    *(uint8_t*)0x7fff001ffdd5 = 0x0;
    *(uint8_t*)0x7fff001ffdd4 = 0x0;
    *(uint8_t*)0x7fff001ffdd3 = 0x0;
    *(uint8_t*)0x7fff001ffdd2 = 0x0;
    *(uint8_t*)0x7fff001ffdd1 = 0x0;
    *(uint128_t*)0x7fff001ffdd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffdef = 0x0;
    *(uint8_t*)0x7fff001ffdee = 0x0;
    *(uint8_t*)0x7fff001ffded = 0x0;
    *(uint8_t*)0x7fff001ffdec = 0x0;
    *(uint8_t*)0x7fff001ffdeb = 0x0;
    *(uint8_t*)0x7fff001ffdea = 0x0;
    *(uint8_t*)0x7fff001ffde9 = 0x0;
    *(uint8_t*)0x7fff001ffde8 = 0x0;
    *(uint8_t*)0x7fff001ffde7 = 0x0;
    *(uint8_t*)0x7fff001ffde6 = 0x0;
    *(uint8_t*)0x7fff001ffde5 = 0x0;
    *(uint8_t*)0x7fff001ffde4 = 0x0;
    *(uint8_t*)0x7fff001ffde3 = 0x0;
    *(uint8_t*)0x7fff001ffde2 = 0x0;
    *(uint8_t*)0x7fff001ffde1 = 0x0;
    *(uint128_t*)0x7fff001ffde0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffdff = 0x0;
    *(uint8_t*)0x7fff001ffdfe = 0x0;
    *(uint8_t*)0x7fff001ffdfd = 0x0;
    *(uint8_t*)0x7fff001ffdfc = 0x0;
    *(uint8_t*)0x7fff001ffdfb = 0x0;
    *(uint8_t*)0x7fff001ffdfa = 0x0;
    *(uint8_t*)0x7fff001ffdf9 = 0x0;
    *(uint8_t*)0x7fff001ffdf8 = 0x0;
    *(uint8_t*)0x7fff001ffdf7 = 0x0;
    *(uint8_t*)0x7fff001ffdf6 = 0x0;
    *(uint8_t*)0x7fff001ffdf5 = 0x0;
    *(uint8_t*)0x7fff001ffdf4 = 0x0;
    *(uint8_t*)0x7fff001ffdf3 = 0x0;
    *(uint8_t*)0x7fff001ffdf2 = 0x0;
    *(uint8_t*)0x7fff001ffdf1 = 0x0;
    *(uint128_t*)0x7fff001ffdf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffe0f = 0x0;
    *(uint8_t*)0x7fff001ffe0e = 0x0;
    *(uint8_t*)0x7fff001ffe0d = 0x0;
    *(uint8_t*)0x7fff001ffe0c = 0x0;
    *(uint8_t*)0x7fff001ffe0b = 0x0;
    *(uint8_t*)0x7fff001ffe0a = 0x0;
    *(uint8_t*)0x7fff001ffe09 = 0x0;
    *(uint8_t*)0x7fff001ffe08 = 0x0;
    *(uint8_t*)0x7fff001ffe07 = 0x0;
    *(uint8_t*)0x7fff001ffe06 = 0x0;
    *(uint8_t*)0x7fff001ffe05 = 0x0;
    *(uint8_t*)0x7fff001ffe04 = 0x0;
    *(uint8_t*)0x7fff001ffe03 = 0x0;
    *(uint8_t*)0x7fff001ffe02 = 0x0;
    *(uint8_t*)0x7fff001ffe01 = 0x0;
    *(uint128_t*)0x7fff001ffe00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffe1f = 0x0;
    *(uint8_t*)0x7fff001ffe1e = 0x0;
    *(uint8_t*)0x7fff001ffe1d = 0x0;
    *(uint8_t*)0x7fff001ffe1c = 0x0;
    *(uint8_t*)0x7fff001ffe1b = 0x0;
    *(uint8_t*)0x7fff001ffe1a = 0x0;
    *(uint8_t*)0x7fff001ffe19 = 0x0;
    *(uint8_t*)0x7fff001ffe18 = 0x0;
    *(uint8_t*)0x7fff001ffe17 = 0x0;
    *(uint8_t*)0x7fff001ffe16 = 0x0;
    *(uint8_t*)0x7fff001ffe15 = 0x0;
    *(uint8_t*)0x7fff001ffe14 = 0x0;
    *(uint8_t*)0x7fff001ffe13 = 0x0;
    *(uint8_t*)0x7fff001ffe12 = 0x0;
    *(uint8_t*)0x7fff001ffe11 = 0x0;
    *(uint128_t*)0x7fff001ffe10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffe2f = 0x0;
    *(uint8_t*)0x7fff001ffe2e = 0x0;
    *(uint8_t*)0x7fff001ffe2d = 0x0;
    *(uint8_t*)0x7fff001ffe2c = 0x0;
    *(uint8_t*)0x7fff001ffe2b = 0x0;
    *(uint8_t*)0x7fff001ffe2a = 0x0;
    *(uint8_t*)0x7fff001ffe29 = 0x0;
    *(uint8_t*)0x7fff001ffe28 = 0x0;
    *(uint8_t*)0x7fff001ffe27 = 0x0;
    *(uint8_t*)0x7fff001ffe26 = 0x0;
    *(uint8_t*)0x7fff001ffe25 = 0x0;
    *(uint8_t*)0x7fff001ffe24 = 0x0;
    *(uint8_t*)0x7fff001ffe23 = 0x0;
    *(uint8_t*)0x7fff001ffe22 = 0x0;
    *(uint8_t*)0x7fff001ffe21 = 0x0;
    *(uint128_t*)0x7fff001ffe20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffe3f = 0x0;
    *(uint8_t*)0x7fff001ffe3e = 0x0;
    *(uint8_t*)0x7fff001ffe3d = 0x0;
    *(uint8_t*)0x7fff001ffe3c = 0x0;
    *(uint8_t*)0x7fff001ffe3b = 0x0;
    *(uint8_t*)0x7fff001ffe3a = 0x0;
    *(uint8_t*)0x7fff001ffe39 = 0x0;
    *(uint8_t*)0x7fff001ffe38 = 0x0;
    *(uint8_t*)0x7fff001ffe37 = 0x0;
    *(uint8_t*)0x7fff001ffe36 = 0x0;
    *(uint8_t*)0x7fff001ffe35 = 0x0;
    *(uint8_t*)0x7fff001ffe34 = 0x0;
    *(uint8_t*)0x7fff001ffe33 = 0x0;
    *(uint8_t*)0x7fff001ffe32 = 0x0;
    *(uint8_t*)0x7fff001ffe31 = 0x0;
    *(uint128_t*)0x7fff001ffe30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t340;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffe4f = 0x0;
    *(uint8_t*)0x7fff001ffe4e = 0x0;
    *(uint8_t*)0x7fff001ffe4d = 0x0;
    *(uint8_t*)0x7fff001ffe4c = 0x0;
    *(uint8_t*)0x7fff001ffe4b = 0x0;
    *(uint8_t*)0x7fff001ffe4a = 0x0;
    *(uint8_t*)0x7fff001ffe49 = 0x0;
    *(uint8_t*)0x7fff001ffe48 = 0x0;
    *(uint8_t*)0x7fff001ffe47 = 0x0;
    *(uint8_t*)0x7fff001ffe46 = 0x0;
    *(uint8_t*)0x7fff001ffe45 = 0x0;
    *(uint8_t*)0x7fff001ffe44 = 0x0;
    *(uint8_t*)0x7fff001ffe43 = 0x0;
    *(uint8_t*)0x7fff001ffe42 = 0x0;
    *(uint8_t*)0x7fff001ffe41 = 0x0;
    *(uint128_t*)0x7fff001ffe40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffe5f = 0x0;
    *(uint8_t*)0x7fff001ffe5e = 0x0;
    *(uint8_t*)0x7fff001ffe5d = 0x0;
    *(uint8_t*)0x7fff001ffe5c = 0x0;
    *(uint8_t*)0x7fff001ffe5b = 0x0;
    *(uint8_t*)0x7fff001ffe5a = 0x0;
    *(uint8_t*)0x7fff001ffe59 = 0x0;
    *(uint8_t*)0x7fff001ffe58 = 0x0;
    *(uint8_t*)0x7fff001ffe57 = 0x0;
    *(uint8_t*)0x7fff001ffe56 = 0x0;
    *(uint8_t*)0x7fff001ffe55 = 0x0;
    *(uint8_t*)0x7fff001ffe54 = 0x0;
    *(uint8_t*)0x7fff001ffe53 = 0x0;
    *(uint8_t*)0x7fff001ffe52 = 0x0;
    *(uint8_t*)0x7fff001ffe51 = 0x0;
    *(uint128_t*)0x7fff001ffe50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffe6f = 0x0;
    *(uint8_t*)0x7fff001ffe6e = 0x0;
    *(uint8_t*)0x7fff001ffe6d = 0x0;
    *(uint8_t*)0x7fff001ffe6c = 0x0;
    *(uint8_t*)0x7fff001ffe6b = 0x0;
    *(uint8_t*)0x7fff001ffe6a = 0x0;
    *(uint8_t*)0x7fff001ffe69 = 0x0;
    *(uint8_t*)0x7fff001ffe68 = 0x0;
    *(uint8_t*)0x7fff001ffe67 = 0x0;
    *(uint8_t*)0x7fff001ffe66 = 0x0;
    *(uint8_t*)0x7fff001ffe65 = 0x0;
    *(uint8_t*)0x7fff001ffe64 = 0x0;
    *(uint8_t*)0x7fff001ffe63 = 0x0;
    *(uint8_t*)0x7fff001ffe62 = 0x0;
    *(uint8_t*)0x7fff001ffe61 = 0x0;
    *(uint128_t*)0x7fff001ffe60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffe7f = 0x0;
    *(uint8_t*)0x7fff001ffe7e = 0x0;
    *(uint8_t*)0x7fff001ffe7d = 0x0;
    *(uint8_t*)0x7fff001ffe7c = 0x0;
    *(uint8_t*)0x7fff001ffe7b = 0x0;
    *(uint8_t*)0x7fff001ffe7a = 0x0;
    *(uint8_t*)0x7fff001ffe79 = 0x0;
    *(uint8_t*)0x7fff001ffe78 = 0x0;
    *(uint8_t*)0x7fff001ffe77 = 0x0;
    *(uint8_t*)0x7fff001ffe76 = 0x0;
    *(uint8_t*)0x7fff001ffe75 = 0x0;
    *(uint8_t*)0x7fff001ffe74 = 0x0;
    *(uint8_t*)0x7fff001ffe73 = 0x0;
    *(uint8_t*)0x7fff001ffe72 = 0x0;
    *(uint8_t*)0x7fff001ffe71 = 0x0;
    *(uint128_t*)0x7fff001ffe70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001ffe8f = 0x0;
    *(uint8_t*)0x7fff001ffe8e = 0x0;
    *(uint8_t*)0x7fff001ffe8d = 0x0;
    *(uint8_t*)0x7fff001ffe8c = 0x0;
    *(uint8_t*)0x7fff001ffe8b = 0x0;
    *(uint8_t*)0x7fff001ffe8a = 0x0;
    *(uint8_t*)0x7fff001ffe89 = 0x0;
    *(uint8_t*)0x7fff001ffe88 = 0x0;
    *(uint8_t*)0x7fff001ffe87 = 0x0;
    *(uint8_t*)0x7fff001ffe86 = 0x0;
    *(uint8_t*)0x7fff001ffe85 = 0x0;
    *(uint8_t*)0x7fff001ffe84 = 0x0;
    *(uint8_t*)0x7fff001ffe83 = 0x0;
    *(uint8_t*)0x7fff001ffe82 = 0x0;
    *(uint8_t*)0x7fff001ffe81 = 0x0;
    *(uint128_t*)0x7fff001ffe80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001ffe9f = 0x0;
    *(uint8_t*)0x7fff001ffe9e = 0x0;
    *(uint8_t*)0x7fff001ffe9d = 0x0;
    *(uint8_t*)0x7fff001ffe9c = 0x0;
    *(uint8_t*)0x7fff001ffe9b = 0x0;
    *(uint8_t*)0x7fff001ffe9a = 0x0;
    *(uint8_t*)0x7fff001ffe99 = 0x0;
    *(uint8_t*)0x7fff001ffe98 = 0x0;
    *(uint8_t*)0x7fff001ffe97 = 0x0;
    *(uint8_t*)0x7fff001ffe96 = 0x0;
    *(uint8_t*)0x7fff001ffe95 = 0x0;
    *(uint8_t*)0x7fff001ffe94 = 0x0;
    *(uint8_t*)0x7fff001ffe93 = 0x0;
    *(uint8_t*)0x7fff001ffe92 = 0x0;
    *(uint8_t*)0x7fff001ffe91 = 0x0;
    *(uint128_t*)0x7fff001ffe90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001ffeaf = 0x0;
    *(uint8_t*)0x7fff001ffeae = 0x0;
    *(uint8_t*)0x7fff001ffead = 0x0;
    *(uint8_t*)0x7fff001ffeac = 0x0;
    *(uint8_t*)0x7fff001ffeab = 0x0;
    *(uint8_t*)0x7fff001ffeaa = 0x0;
    *(uint8_t*)0x7fff001ffea9 = 0x0;
    *(uint8_t*)0x7fff001ffea8 = 0x0;
    *(uint8_t*)0x7fff001ffea7 = 0x0;
    *(uint8_t*)0x7fff001ffea6 = 0x0;
    *(uint8_t*)0x7fff001ffea5 = 0x0;
    *(uint8_t*)0x7fff001ffea4 = 0x0;
    *(uint8_t*)0x7fff001ffea3 = 0x0;
    *(uint8_t*)0x7fff001ffea2 = 0x0;
    *(uint8_t*)0x7fff001ffea1 = 0x0;
    *(uint128_t*)0x7fff001ffea0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001ffebf = 0x0;
    *(uint8_t*)0x7fff001ffebe = 0x0;
    *(uint8_t*)0x7fff001ffebd = 0x0;
    *(uint8_t*)0x7fff001ffebc = 0x0;
    *(uint8_t*)0x7fff001ffebb = 0x0;
    *(uint8_t*)0x7fff001ffeba = 0x0;
    *(uint8_t*)0x7fff001ffeb9 = 0x0;
    *(uint8_t*)0x7fff001ffeb8 = 0x0;
    *(uint8_t*)0x7fff001ffeb7 = 0x0;
    *(uint8_t*)0x7fff001ffeb6 = 0x0;
    *(uint8_t*)0x7fff001ffeb5 = 0x0;
    *(uint8_t*)0x7fff001ffeb4 = 0x0;
    *(uint8_t*)0x7fff001ffeb3 = 0x0;
    *(uint8_t*)0x7fff001ffeb2 = 0x0;
    *(uint8_t*)0x7fff001ffeb1 = 0x0;
    *(uint128_t*)0x7fff001ffeb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t342;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001ffecf = 0x0;
    *(uint8_t*)0x7fff001ffece = 0x0;
    *(uint8_t*)0x7fff001ffecd = 0x0;
    *(uint8_t*)0x7fff001ffecc = 0x0;
    *(uint8_t*)0x7fff001ffecb = 0x0;
    *(uint8_t*)0x7fff001ffeca = 0x0;
    *(uint8_t*)0x7fff001ffec9 = 0x0;
    *(uint8_t*)0x7fff001ffec8 = 0x0;
    *(uint8_t*)0x7fff001ffec7 = 0x0;
    *(uint8_t*)0x7fff001ffec6 = 0x0;
    *(uint8_t*)0x7fff001ffec5 = 0x0;
    *(uint8_t*)0x7fff001ffec4 = 0x0;
    *(uint8_t*)0x7fff001ffec3 = 0x0;
    *(uint8_t*)0x7fff001ffec2 = 0x0;
    *(uint8_t*)0x7fff001ffec1 = 0x0;
    *(uint128_t*)0x7fff001ffec0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001ffedf = 0x0;
    *(uint8_t*)0x7fff001ffede = 0x0;
    *(uint8_t*)0x7fff001ffedd = 0x0;
    *(uint8_t*)0x7fff001ffedc = 0x0;
    *(uint8_t*)0x7fff001ffedb = 0x0;
    *(uint8_t*)0x7fff001ffeda = 0x0;
    *(uint8_t*)0x7fff001ffed9 = 0x0;
    *(uint8_t*)0x7fff001ffed8 = 0x0;
    *(uint8_t*)0x7fff001ffed7 = 0x0;
    *(uint8_t*)0x7fff001ffed6 = 0x0;
    *(uint8_t*)0x7fff001ffed5 = 0x0;
    *(uint8_t*)0x7fff001ffed4 = 0x0;
    *(uint8_t*)0x7fff001ffed3 = 0x0;
    *(uint8_t*)0x7fff001ffed2 = 0x0;
    *(uint8_t*)0x7fff001ffed1 = 0x0;
    *(uint128_t*)0x7fff001ffed0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001ffeef = 0x0;
    *(uint8_t*)0x7fff001ffeee = 0x0;
    *(uint8_t*)0x7fff001ffeed = 0x0;
    *(uint8_t*)0x7fff001ffeec = 0x0;
    *(uint8_t*)0x7fff001ffeeb = 0x0;
    *(uint8_t*)0x7fff001ffeea = 0x0;
    *(uint8_t*)0x7fff001ffee9 = 0x0;
    *(uint8_t*)0x7fff001ffee8 = 0x0;
    *(uint8_t*)0x7fff001ffee7 = 0x0;
    *(uint8_t*)0x7fff001ffee6 = 0x0;
    *(uint8_t*)0x7fff001ffee5 = 0x0;
    *(uint8_t*)0x7fff001ffee4 = 0x0;
    *(uint8_t*)0x7fff001ffee3 = 0x0;
    *(uint8_t*)0x7fff001ffee2 = 0x0;
    *(uint8_t*)0x7fff001ffee1 = 0x0;
    *(uint128_t*)0x7fff001ffee0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001ffeff = 0x0;
    *(uint8_t*)0x7fff001ffefe = 0x0;
    *(uint8_t*)0x7fff001ffefd = 0x0;
    *(uint8_t*)0x7fff001ffefc = 0x0;
    *(uint8_t*)0x7fff001ffefb = 0x0;
    *(uint8_t*)0x7fff001ffefa = 0x0;
    *(uint8_t*)0x7fff001ffef9 = 0x0;
    *(uint8_t*)0x7fff001ffef8 = 0x0;
    *(uint8_t*)0x7fff001ffef7 = 0x0;
    *(uint8_t*)0x7fff001ffef6 = 0x0;
    *(uint8_t*)0x7fff001ffef5 = 0x0;
    *(uint8_t*)0x7fff001ffef4 = 0x0;
    *(uint8_t*)0x7fff001ffef3 = 0x0;
    *(uint8_t*)0x7fff001ffef2 = 0x0;
    *(uint8_t*)0x7fff001ffef1 = 0x0;
    *(uint128_t*)0x7fff001ffef0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001fff0f = 0x0;
    *(uint8_t*)0x7fff001fff0e = 0x0;
    *(uint8_t*)0x7fff001fff0d = 0x0;
    *(uint8_t*)0x7fff001fff0c = 0x0;
    *(uint8_t*)0x7fff001fff0b = 0x0;
    *(uint8_t*)0x7fff001fff0a = 0x0;
    *(uint8_t*)0x7fff001fff09 = 0x0;
    *(uint8_t*)0x7fff001fff08 = 0x0;
    *(uint8_t*)0x7fff001fff07 = 0x0;
    *(uint8_t*)0x7fff001fff06 = 0x0;
    *(uint8_t*)0x7fff001fff05 = 0x0;
    *(uint8_t*)0x7fff001fff04 = 0x0;
    *(uint8_t*)0x7fff001fff03 = 0x0;
    *(uint8_t*)0x7fff001fff02 = 0x0;
    *(uint8_t*)0x7fff001fff01 = 0x0;
    *(uint128_t*)0x7fff001fff00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001fff1f = 0x0;
    *(uint8_t*)0x7fff001fff1e = 0x0;
    *(uint8_t*)0x7fff001fff1d = 0x0;
    *(uint8_t*)0x7fff001fff1c = 0x0;
    *(uint8_t*)0x7fff001fff1b = 0x0;
    *(uint8_t*)0x7fff001fff1a = 0x0;
    *(uint8_t*)0x7fff001fff19 = 0x0;
    *(uint8_t*)0x7fff001fff18 = 0x0;
    *(uint8_t*)0x7fff001fff17 = 0x0;
    *(uint8_t*)0x7fff001fff16 = 0x0;
    *(uint8_t*)0x7fff001fff15 = 0x0;
    *(uint8_t*)0x7fff001fff14 = 0x0;
    *(uint8_t*)0x7fff001fff13 = 0x0;
    *(uint8_t*)0x7fff001fff12 = 0x0;
    *(uint8_t*)0x7fff001fff11 = 0x0;
    *(uint128_t*)0x7fff001fff10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001fff2f = 0x0;
    *(uint8_t*)0x7fff001fff2e = 0x0;
    *(uint8_t*)0x7fff001fff2d = 0x0;
    *(uint8_t*)0x7fff001fff2c = 0x0;
    *(uint8_t*)0x7fff001fff2b = 0x0;
    *(uint8_t*)0x7fff001fff2a = 0x0;
    *(uint8_t*)0x7fff001fff29 = 0x0;
    *(uint8_t*)0x7fff001fff28 = 0x0;
    *(uint8_t*)0x7fff001fff27 = 0x0;
    *(uint8_t*)0x7fff001fff26 = 0x0;
    *(uint8_t*)0x7fff001fff25 = 0x0;
    *(uint8_t*)0x7fff001fff24 = 0x0;
    *(uint8_t*)0x7fff001fff23 = 0x0;
    *(uint8_t*)0x7fff001fff22 = 0x0;
    *(uint8_t*)0x7fff001fff21 = 0x0;
    *(uint128_t*)0x7fff001fff20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001fff3f = 0x0;
    *(uint8_t*)0x7fff001fff3e = 0x0;
    *(uint8_t*)0x7fff001fff3d = 0x0;
    *(uint8_t*)0x7fff001fff3c = 0x0;
    *(uint8_t*)0x7fff001fff3b = 0x0;
    *(uint8_t*)0x7fff001fff3a = 0x0;
    *(uint8_t*)0x7fff001fff39 = 0x0;
    *(uint8_t*)0x7fff001fff38 = 0x0;
    *(uint8_t*)0x7fff001fff37 = 0x0;
    *(uint8_t*)0x7fff001fff36 = 0x0;
    *(uint8_t*)0x7fff001fff35 = 0x0;
    *(uint8_t*)0x7fff001fff34 = 0x0;
    *(uint8_t*)0x7fff001fff33 = 0x0;
    *(uint8_t*)0x7fff001fff32 = 0x0;
    *(uint8_t*)0x7fff001fff31 = 0x0;
    *(uint128_t*)0x7fff001fff30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t344;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001fff4f = 0x0;
    *(uint8_t*)0x7fff001fff4e = 0x0;
    *(uint8_t*)0x7fff001fff4d = 0x0;
    *(uint8_t*)0x7fff001fff4c = 0x0;
    *(uint8_t*)0x7fff001fff4b = 0x0;
    *(uint8_t*)0x7fff001fff4a = 0x0;
    *(uint8_t*)0x7fff001fff49 = 0x0;
    *(uint8_t*)0x7fff001fff48 = 0x0;
    *(uint8_t*)0x7fff001fff47 = 0x0;
    *(uint8_t*)0x7fff001fff46 = 0x0;
    *(uint8_t*)0x7fff001fff45 = 0x0;
    *(uint8_t*)0x7fff001fff44 = 0x0;
    *(uint8_t*)0x7fff001fff43 = 0x0;
    *(uint8_t*)0x7fff001fff42 = 0x0;
    *(uint8_t*)0x7fff001fff41 = 0x0;
    *(uint128_t*)0x7fff001fff40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001fff5f = 0x0;
    *(uint8_t*)0x7fff001fff5e = 0x0;
    *(uint8_t*)0x7fff001fff5d = 0x0;
    *(uint8_t*)0x7fff001fff5c = 0x0;
    *(uint8_t*)0x7fff001fff5b = 0x0;
    *(uint8_t*)0x7fff001fff5a = 0x0;
    *(uint8_t*)0x7fff001fff59 = 0x0;
    *(uint8_t*)0x7fff001fff58 = 0x0;
    *(uint8_t*)0x7fff001fff57 = 0x0;
    *(uint8_t*)0x7fff001fff56 = 0x0;
    *(uint8_t*)0x7fff001fff55 = 0x0;
    *(uint8_t*)0x7fff001fff54 = 0x0;
    *(uint8_t*)0x7fff001fff53 = 0x0;
    *(uint8_t*)0x7fff001fff52 = 0x0;
    *(uint8_t*)0x7fff001fff51 = 0x0;
    *(uint128_t*)0x7fff001fff50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001fff6f = 0x0;
    *(uint8_t*)0x7fff001fff6e = 0x0;
    *(uint8_t*)0x7fff001fff6d = 0x0;
    *(uint8_t*)0x7fff001fff6c = 0x0;
    *(uint8_t*)0x7fff001fff6b = 0x0;
    *(uint8_t*)0x7fff001fff6a = 0x0;
    *(uint8_t*)0x7fff001fff69 = 0x0;
    *(uint8_t*)0x7fff001fff68 = 0x0;
    *(uint8_t*)0x7fff001fff67 = 0x0;
    *(uint8_t*)0x7fff001fff66 = 0x0;
    *(uint8_t*)0x7fff001fff65 = 0x0;
    *(uint8_t*)0x7fff001fff64 = 0x0;
    *(uint8_t*)0x7fff001fff63 = 0x0;
    *(uint8_t*)0x7fff001fff62 = 0x0;
    *(uint8_t*)0x7fff001fff61 = 0x0;
    *(uint128_t*)0x7fff001fff60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001fff7f = 0x0;
    *(uint8_t*)0x7fff001fff7e = 0x0;
    *(uint8_t*)0x7fff001fff7d = 0x0;
    *(uint8_t*)0x7fff001fff7c = 0x0;
    *(uint8_t*)0x7fff001fff7b = 0x0;
    *(uint8_t*)0x7fff001fff7a = 0x0;
    *(uint8_t*)0x7fff001fff79 = 0x0;
    *(uint8_t*)0x7fff001fff78 = 0x0;
    *(uint8_t*)0x7fff001fff77 = 0x0;
    *(uint8_t*)0x7fff001fff76 = 0x0;
    *(uint8_t*)0x7fff001fff75 = 0x0;
    *(uint8_t*)0x7fff001fff74 = 0x0;
    *(uint8_t*)0x7fff001fff73 = 0x0;
    *(uint8_t*)0x7fff001fff72 = 0x0;
    *(uint8_t*)0x7fff001fff71 = 0x0;
    *(uint128_t*)0x7fff001fff70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff001fff8f = 0x0;
    *(uint8_t*)0x7fff001fff8e = 0x0;
    *(uint8_t*)0x7fff001fff8d = 0x0;
    *(uint8_t*)0x7fff001fff8c = 0x0;
    *(uint8_t*)0x7fff001fff8b = 0x0;
    *(uint8_t*)0x7fff001fff8a = 0x0;
    *(uint8_t*)0x7fff001fff89 = 0x0;
    *(uint8_t*)0x7fff001fff88 = 0x0;
    *(uint8_t*)0x7fff001fff87 = 0x0;
    *(uint8_t*)0x7fff001fff86 = 0x0;
    *(uint8_t*)0x7fff001fff85 = 0x0;
    *(uint8_t*)0x7fff001fff84 = 0x0;
    *(uint8_t*)0x7fff001fff83 = 0x0;
    *(uint8_t*)0x7fff001fff82 = 0x0;
    *(uint8_t*)0x7fff001fff81 = 0x0;
    *(uint128_t*)0x7fff001fff80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff001fff9f = 0x0;
    *(uint8_t*)0x7fff001fff9e = 0x0;
    *(uint8_t*)0x7fff001fff9d = 0x0;
    *(uint8_t*)0x7fff001fff9c = 0x0;
    *(uint8_t*)0x7fff001fff9b = 0x0;
    *(uint8_t*)0x7fff001fff9a = 0x0;
    *(uint8_t*)0x7fff001fff99 = 0x0;
    *(uint8_t*)0x7fff001fff98 = 0x0;
    *(uint8_t*)0x7fff001fff97 = 0x0;
    *(uint8_t*)0x7fff001fff96 = 0x0;
    *(uint8_t*)0x7fff001fff95 = 0x0;
    *(uint8_t*)0x7fff001fff94 = 0x0;
    *(uint8_t*)0x7fff001fff93 = 0x0;
    *(uint8_t*)0x7fff001fff92 = 0x0;
    *(uint8_t*)0x7fff001fff91 = 0x0;
    *(uint128_t*)0x7fff001fff90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff001fffaf = 0x0;
    *(uint8_t*)0x7fff001fffae = 0x0;
    *(uint8_t*)0x7fff001fffad = 0x0;
    *(uint8_t*)0x7fff001fffac = 0x0;
    *(uint8_t*)0x7fff001fffab = 0x0;
    *(uint8_t*)0x7fff001fffaa = 0x0;
    *(uint8_t*)0x7fff001fffa9 = 0x0;
    *(uint8_t*)0x7fff001fffa8 = 0x0;
    *(uint8_t*)0x7fff001fffa7 = 0x0;
    *(uint8_t*)0x7fff001fffa6 = 0x0;
    *(uint8_t*)0x7fff001fffa5 = 0x0;
    *(uint8_t*)0x7fff001fffa4 = 0x0;
    *(uint8_t*)0x7fff001fffa3 = 0x0;
    *(uint8_t*)0x7fff001fffa2 = 0x0;
    *(uint8_t*)0x7fff001fffa1 = 0x0;
    *(uint128_t*)0x7fff001fffa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff001fffbf = 0x0;
    *(uint8_t*)0x7fff001fffbe = 0x0;
    *(uint8_t*)0x7fff001fffbd = 0x0;
    *(uint8_t*)0x7fff001fffbc = 0x0;
    *(uint8_t*)0x7fff001fffbb = 0x0;
    *(uint8_t*)0x7fff001fffba = 0x0;
    *(uint8_t*)0x7fff001fffb9 = 0x0;
    *(uint8_t*)0x7fff001fffb8 = 0x0;
    *(uint8_t*)0x7fff001fffb7 = 0x0;
    *(uint8_t*)0x7fff001fffb6 = 0x0;
    *(uint8_t*)0x7fff001fffb5 = 0x0;
    *(uint8_t*)0x7fff001fffb4 = 0x0;
    *(uint8_t*)0x7fff001fffb3 = 0x0;
    *(uint8_t*)0x7fff001fffb2 = 0x0;
    *(uint8_t*)0x7fff001fffb1 = 0x0;
    *(uint128_t*)0x7fff001fffb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t346;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff001fffcf = 0x0;
    *(uint8_t*)0x7fff001fffce = 0x0;
    *(uint8_t*)0x7fff001fffcd = 0x0;
    *(uint8_t*)0x7fff001fffcc = 0x0;
    *(uint8_t*)0x7fff001fffcb = 0x0;
    *(uint8_t*)0x7fff001fffca = 0x0;
    *(uint8_t*)0x7fff001fffc9 = 0x0;
    *(uint8_t*)0x7fff001fffc8 = 0x0;
    *(uint8_t*)0x7fff001fffc7 = 0x0;
    *(uint8_t*)0x7fff001fffc6 = 0x0;
    *(uint8_t*)0x7fff001fffc5 = 0x0;
    *(uint8_t*)0x7fff001fffc4 = 0x0;
    *(uint8_t*)0x7fff001fffc3 = 0x0;
    *(uint8_t*)0x7fff001fffc2 = 0x0;
    *(uint8_t*)0x7fff001fffc1 = 0x0;
    *(uint128_t*)0x7fff001fffc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff001fffdf = 0x0;
    *(uint8_t*)0x7fff001fffde = 0x0;
    *(uint8_t*)0x7fff001fffdd = 0x0;
    *(uint8_t*)0x7fff001fffdc = 0x0;
    *(uint8_t*)0x7fff001fffdb = 0x0;
    *(uint8_t*)0x7fff001fffda = 0x0;
    *(uint8_t*)0x7fff001fffd9 = 0x0;
    *(uint8_t*)0x7fff001fffd8 = 0x0;
    *(uint8_t*)0x7fff001fffd7 = 0x0;
    *(uint8_t*)0x7fff001fffd6 = 0x0;
    *(uint8_t*)0x7fff001fffd5 = 0x0;
    *(uint8_t*)0x7fff001fffd4 = 0x0;
    *(uint8_t*)0x7fff001fffd3 = 0x0;
    *(uint8_t*)0x7fff001fffd2 = 0x0;
    *(uint8_t*)0x7fff001fffd1 = 0x0;
    *(uint128_t*)0x7fff001fffd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff001fffef = 0x0;
    *(uint8_t*)0x7fff001fffee = 0x0;
    *(uint8_t*)0x7fff001fffed = 0x0;
    *(uint8_t*)0x7fff001fffec = 0x0;
    *(uint8_t*)0x7fff001fffeb = 0x0;
    *(uint8_t*)0x7fff001fffea = 0x0;
    *(uint8_t*)0x7fff001fffe9 = 0x0;
    *(uint8_t*)0x7fff001fffe8 = 0x0;
    *(uint8_t*)0x7fff001fffe7 = 0x0;
    *(uint8_t*)0x7fff001fffe6 = 0x0;
    *(uint8_t*)0x7fff001fffe5 = 0x0;
    *(uint8_t*)0x7fff001fffe4 = 0x0;
    *(uint8_t*)0x7fff001fffe3 = 0x0;
    *(uint8_t*)0x7fff001fffe2 = 0x0;
    *(uint8_t*)0x7fff001fffe1 = 0x0;
    *(uint128_t*)0x7fff001fffe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff001fffff = 0x0;
    *(uint8_t*)0x7fff001ffffe = 0x0;
    *(uint8_t*)0x7fff001ffffd = 0x0;
    *(uint8_t*)0x7fff001ffffc = 0x0;
    *(uint8_t*)0x7fff001ffffb = 0x0;
    *(uint8_t*)0x7fff001ffffa = 0x0;
    *(uint8_t*)0x7fff001ffff9 = 0x0;
    *(uint8_t*)0x7fff001ffff8 = 0x0;
    *(uint8_t*)0x7fff001ffff7 = 0x0;
    *(uint8_t*)0x7fff001ffff6 = 0x0;
    *(uint8_t*)0x7fff001ffff5 = 0x0;
    *(uint8_t*)0x7fff001ffff4 = 0x0;
    *(uint8_t*)0x7fff001ffff3 = 0x0;
    *(uint8_t*)0x7fff001ffff2 = 0x0;
    *(uint8_t*)0x7fff001ffff1 = 0x0;
    *(uint128_t*)0x7fff001ffff0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020000f = 0x0;
    *(uint8_t*)0x7fff0020000e = 0x0;
    *(uint8_t*)0x7fff0020000d = 0x0;
    *(uint8_t*)0x7fff0020000c = 0x0;
    *(uint8_t*)0x7fff0020000b = 0x0;
    *(uint8_t*)0x7fff0020000a = 0x0;
    *(uint8_t*)0x7fff00200009 = 0x0;
    *(uint8_t*)0x7fff00200008 = 0x0;
    *(uint8_t*)0x7fff00200007 = 0x0;
    *(uint8_t*)0x7fff00200006 = 0x0;
    *(uint8_t*)0x7fff00200005 = 0x0;
    *(uint8_t*)0x7fff00200004 = 0x0;
    *(uint8_t*)0x7fff00200003 = 0x0;
    *(uint8_t*)0x7fff00200002 = 0x0;
    *(uint8_t*)0x7fff00200001 = 0x0;
    *(uint128_t*)0x7fff00200000 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020001f = 0x0;
    *(uint8_t*)0x7fff0020001e = 0x0;
    *(uint8_t*)0x7fff0020001d = 0x0;
    *(uint8_t*)0x7fff0020001c = 0x0;
    *(uint8_t*)0x7fff0020001b = 0x0;
    *(uint8_t*)0x7fff0020001a = 0x0;
    *(uint8_t*)0x7fff00200019 = 0x0;
    *(uint8_t*)0x7fff00200018 = 0x0;
    *(uint8_t*)0x7fff00200017 = 0x0;
    *(uint8_t*)0x7fff00200016 = 0x0;
    *(uint8_t*)0x7fff00200015 = 0x0;
    *(uint8_t*)0x7fff00200014 = 0x0;
    *(uint8_t*)0x7fff00200013 = 0x0;
    *(uint8_t*)0x7fff00200012 = 0x0;
    *(uint8_t*)0x7fff00200011 = 0x0;
    *(uint128_t*)0x7fff00200010 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020002f = 0x0;
    *(uint8_t*)0x7fff0020002e = 0x0;
    *(uint8_t*)0x7fff0020002d = 0x0;
    *(uint8_t*)0x7fff0020002c = 0x0;
    *(uint8_t*)0x7fff0020002b = 0x0;
    *(uint8_t*)0x7fff0020002a = 0x0;
    *(uint8_t*)0x7fff00200029 = 0x0;
    *(uint8_t*)0x7fff00200028 = 0x0;
    *(uint8_t*)0x7fff00200027 = 0x0;
    *(uint8_t*)0x7fff00200026 = 0x0;
    *(uint8_t*)0x7fff00200025 = 0x0;
    *(uint8_t*)0x7fff00200024 = 0x0;
    *(uint8_t*)0x7fff00200023 = 0x0;
    *(uint8_t*)0x7fff00200022 = 0x0;
    *(uint8_t*)0x7fff00200021 = 0x0;
    *(uint128_t*)0x7fff00200020 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020003f = 0x0;
    *(uint8_t*)0x7fff0020003e = 0x0;
    *(uint8_t*)0x7fff0020003d = 0x0;
    *(uint8_t*)0x7fff0020003c = 0x0;
    *(uint8_t*)0x7fff0020003b = 0x0;
    *(uint8_t*)0x7fff0020003a = 0x0;
    *(uint8_t*)0x7fff00200039 = 0x0;
    *(uint8_t*)0x7fff00200038 = 0x0;
    *(uint8_t*)0x7fff00200037 = 0x0;
    *(uint8_t*)0x7fff00200036 = 0x0;
    *(uint8_t*)0x7fff00200035 = 0x0;
    *(uint8_t*)0x7fff00200034 = 0x0;
    *(uint8_t*)0x7fff00200033 = 0x0;
    *(uint8_t*)0x7fff00200032 = 0x0;
    *(uint8_t*)0x7fff00200031 = 0x0;
    *(uint128_t*)0x7fff00200030 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t348;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020004f = 0x0;
    *(uint8_t*)0x7fff0020004e = 0x0;
    *(uint8_t*)0x7fff0020004d = 0x0;
    *(uint8_t*)0x7fff0020004c = 0x0;
    *(uint8_t*)0x7fff0020004b = 0x0;
    *(uint8_t*)0x7fff0020004a = 0x0;
    *(uint8_t*)0x7fff00200049 = 0x0;
    *(uint8_t*)0x7fff00200048 = 0x0;
    *(uint8_t*)0x7fff00200047 = 0x0;
    *(uint8_t*)0x7fff00200046 = 0x0;
    *(uint8_t*)0x7fff00200045 = 0x0;
    *(uint8_t*)0x7fff00200044 = 0x0;
    *(uint8_t*)0x7fff00200043 = 0x0;
    *(uint8_t*)0x7fff00200042 = 0x0;
    *(uint8_t*)0x7fff00200041 = 0x0;
    *(uint128_t*)0x7fff00200040 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020005f = 0x0;
    *(uint8_t*)0x7fff0020005e = 0x0;
    *(uint8_t*)0x7fff0020005d = 0x0;
    *(uint8_t*)0x7fff0020005c = 0x0;
    *(uint8_t*)0x7fff0020005b = 0x0;
    *(uint8_t*)0x7fff0020005a = 0x0;
    *(uint8_t*)0x7fff00200059 = 0x0;
    *(uint8_t*)0x7fff00200058 = 0x0;
    *(uint8_t*)0x7fff00200057 = 0x0;
    *(uint8_t*)0x7fff00200056 = 0x0;
    *(uint8_t*)0x7fff00200055 = 0x0;
    *(uint8_t*)0x7fff00200054 = 0x0;
    *(uint8_t*)0x7fff00200053 = 0x0;
    *(uint8_t*)0x7fff00200052 = 0x0;
    *(uint8_t*)0x7fff00200051 = 0x0;
    *(uint128_t*)0x7fff00200050 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020006f = 0x0;
    *(uint8_t*)0x7fff0020006e = 0x0;
    *(uint8_t*)0x7fff0020006d = 0x0;
    *(uint8_t*)0x7fff0020006c = 0x0;
    *(uint8_t*)0x7fff0020006b = 0x0;
    *(uint8_t*)0x7fff0020006a = 0x0;
    *(uint8_t*)0x7fff00200069 = 0x0;
    *(uint8_t*)0x7fff00200068 = 0x0;
    *(uint8_t*)0x7fff00200067 = 0x0;
    *(uint8_t*)0x7fff00200066 = 0x0;
    *(uint8_t*)0x7fff00200065 = 0x0;
    *(uint8_t*)0x7fff00200064 = 0x0;
    *(uint8_t*)0x7fff00200063 = 0x0;
    *(uint8_t*)0x7fff00200062 = 0x0;
    *(uint8_t*)0x7fff00200061 = 0x0;
    *(uint128_t*)0x7fff00200060 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020007f = 0x0;
    *(uint8_t*)0x7fff0020007e = 0x0;
    *(uint8_t*)0x7fff0020007d = 0x0;
    *(uint8_t*)0x7fff0020007c = 0x0;
    *(uint8_t*)0x7fff0020007b = 0x0;
    *(uint8_t*)0x7fff0020007a = 0x0;
    *(uint8_t*)0x7fff00200079 = 0x0;
    *(uint8_t*)0x7fff00200078 = 0x0;
    *(uint8_t*)0x7fff00200077 = 0x0;
    *(uint8_t*)0x7fff00200076 = 0x0;
    *(uint8_t*)0x7fff00200075 = 0x0;
    *(uint8_t*)0x7fff00200074 = 0x0;
    *(uint8_t*)0x7fff00200073 = 0x0;
    *(uint8_t*)0x7fff00200072 = 0x0;
    *(uint8_t*)0x7fff00200071 = 0x0;
    *(uint128_t*)0x7fff00200070 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020008f = 0x0;
    *(uint8_t*)0x7fff0020008e = 0x0;
    *(uint8_t*)0x7fff0020008d = 0x0;
    *(uint8_t*)0x7fff0020008c = 0x0;
    *(uint8_t*)0x7fff0020008b = 0x0;
    *(uint8_t*)0x7fff0020008a = 0x0;
    *(uint8_t*)0x7fff00200089 = 0x0;
    *(uint8_t*)0x7fff00200088 = 0x0;
    *(uint8_t*)0x7fff00200087 = 0x0;
    *(uint8_t*)0x7fff00200086 = 0x0;
    *(uint8_t*)0x7fff00200085 = 0x0;
    *(uint8_t*)0x7fff00200084 = 0x0;
    *(uint8_t*)0x7fff00200083 = 0x0;
    *(uint8_t*)0x7fff00200082 = 0x0;
    *(uint8_t*)0x7fff00200081 = 0x0;
    *(uint128_t*)0x7fff00200080 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020009f = 0x0;
    *(uint8_t*)0x7fff0020009e = 0x0;
    *(uint8_t*)0x7fff0020009d = 0x0;
    *(uint8_t*)0x7fff0020009c = 0x0;
    *(uint8_t*)0x7fff0020009b = 0x0;
    *(uint8_t*)0x7fff0020009a = 0x0;
    *(uint8_t*)0x7fff00200099 = 0x0;
    *(uint8_t*)0x7fff00200098 = 0x0;
    *(uint8_t*)0x7fff00200097 = 0x0;
    *(uint8_t*)0x7fff00200096 = 0x0;
    *(uint8_t*)0x7fff00200095 = 0x0;
    *(uint8_t*)0x7fff00200094 = 0x0;
    *(uint8_t*)0x7fff00200093 = 0x0;
    *(uint8_t*)0x7fff00200092 = 0x0;
    *(uint8_t*)0x7fff00200091 = 0x0;
    *(uint128_t*)0x7fff00200090 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002000af = 0x0;
    *(uint8_t*)0x7fff002000ae = 0x0;
    *(uint8_t*)0x7fff002000ad = 0x0;
    *(uint8_t*)0x7fff002000ac = 0x0;
    *(uint8_t*)0x7fff002000ab = 0x0;
    *(uint8_t*)0x7fff002000aa = 0x0;
    *(uint8_t*)0x7fff002000a9 = 0x0;
    *(uint8_t*)0x7fff002000a8 = 0x0;
    *(uint8_t*)0x7fff002000a7 = 0x0;
    *(uint8_t*)0x7fff002000a6 = 0x0;
    *(uint8_t*)0x7fff002000a5 = 0x0;
    *(uint8_t*)0x7fff002000a4 = 0x0;
    *(uint8_t*)0x7fff002000a3 = 0x0;
    *(uint8_t*)0x7fff002000a2 = 0x0;
    *(uint8_t*)0x7fff002000a1 = 0x0;
    *(uint128_t*)0x7fff002000a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002000bf = 0x0;
    *(uint8_t*)0x7fff002000be = 0x0;
    *(uint8_t*)0x7fff002000bd = 0x0;
    *(uint8_t*)0x7fff002000bc = 0x0;
    *(uint8_t*)0x7fff002000bb = 0x0;
    *(uint8_t*)0x7fff002000ba = 0x0;
    *(uint8_t*)0x7fff002000b9 = 0x0;
    *(uint8_t*)0x7fff002000b8 = 0x0;
    *(uint8_t*)0x7fff002000b7 = 0x0;
    *(uint8_t*)0x7fff002000b6 = 0x0;
    *(uint8_t*)0x7fff002000b5 = 0x0;
    *(uint8_t*)0x7fff002000b4 = 0x0;
    *(uint8_t*)0x7fff002000b3 = 0x0;
    *(uint8_t*)0x7fff002000b2 = 0x0;
    *(uint8_t*)0x7fff002000b1 = 0x0;
    *(uint128_t*)0x7fff002000b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002000cf = 0x0;
    *(uint8_t*)0x7fff002000ce = 0x0;
    *(uint8_t*)0x7fff002000cd = 0x0;
    *(uint8_t*)0x7fff002000cc = 0x0;
    *(uint8_t*)0x7fff002000cb = 0x0;
    *(uint8_t*)0x7fff002000ca = 0x0;
    *(uint8_t*)0x7fff002000c9 = 0x0;
    *(uint8_t*)0x7fff002000c8 = 0x0;
    *(uint8_t*)0x7fff002000c7 = 0x0;
    *(uint8_t*)0x7fff002000c6 = 0x0;
    *(uint8_t*)0x7fff002000c5 = 0x0;
    *(uint8_t*)0x7fff002000c4 = 0x0;
    *(uint8_t*)0x7fff002000c3 = 0x0;
    *(uint8_t*)0x7fff002000c2 = 0x0;
    *(uint8_t*)0x7fff002000c1 = 0x0;
    *(uint128_t*)0x7fff002000c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002000df = 0x0;
    *(uint8_t*)0x7fff002000de = 0x0;
    *(uint8_t*)0x7fff002000dd = 0x0;
    *(uint8_t*)0x7fff002000dc = 0x0;
    *(uint8_t*)0x7fff002000db = 0x0;
    *(uint8_t*)0x7fff002000da = 0x0;
    *(uint8_t*)0x7fff002000d9 = 0x0;
    *(uint8_t*)0x7fff002000d8 = 0x0;
    *(uint8_t*)0x7fff002000d7 = 0x0;
    *(uint8_t*)0x7fff002000d6 = 0x0;
    *(uint8_t*)0x7fff002000d5 = 0x0;
    *(uint8_t*)0x7fff002000d4 = 0x0;
    *(uint8_t*)0x7fff002000d3 = 0x0;
    *(uint8_t*)0x7fff002000d2 = 0x0;
    *(uint8_t*)0x7fff002000d1 = 0x0;
    *(uint128_t*)0x7fff002000d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002000ef = 0x0;
    *(uint8_t*)0x7fff002000ee = 0x0;
    *(uint8_t*)0x7fff002000ed = 0x0;
    *(uint8_t*)0x7fff002000ec = 0x0;
    *(uint8_t*)0x7fff002000eb = 0x0;
    *(uint8_t*)0x7fff002000ea = 0x0;
    *(uint8_t*)0x7fff002000e9 = 0x0;
    *(uint8_t*)0x7fff002000e8 = 0x0;
    *(uint8_t*)0x7fff002000e7 = 0x0;
    *(uint8_t*)0x7fff002000e6 = 0x0;
    *(uint8_t*)0x7fff002000e5 = 0x0;
    *(uint8_t*)0x7fff002000e4 = 0x0;
    *(uint8_t*)0x7fff002000e3 = 0x0;
    *(uint8_t*)0x7fff002000e2 = 0x0;
    *(uint8_t*)0x7fff002000e1 = 0x0;
    *(uint128_t*)0x7fff002000e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002000ff = 0x0;
    *(uint8_t*)0x7fff002000fe = 0x0;
    *(uint8_t*)0x7fff002000fd = 0x0;
    *(uint8_t*)0x7fff002000fc = 0x0;
    *(uint8_t*)0x7fff002000fb = 0x0;
    *(uint8_t*)0x7fff002000fa = 0x0;
    *(uint8_t*)0x7fff002000f9 = 0x0;
    *(uint8_t*)0x7fff002000f8 = 0x0;
    *(uint8_t*)0x7fff002000f7 = 0x0;
    *(uint8_t*)0x7fff002000f6 = 0x0;
    *(uint8_t*)0x7fff002000f5 = 0x0;
    *(uint8_t*)0x7fff002000f4 = 0x0;
    *(uint8_t*)0x7fff002000f3 = 0x0;
    *(uint8_t*)0x7fff002000f2 = 0x0;
    *(uint8_t*)0x7fff002000f1 = 0x0;
    *(uint128_t*)0x7fff002000f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020010f = 0x0;
    *(uint8_t*)0x7fff0020010e = 0x0;
    *(uint8_t*)0x7fff0020010d = 0x0;
    *(uint8_t*)0x7fff0020010c = 0x0;
    *(uint8_t*)0x7fff0020010b = 0x0;
    *(uint8_t*)0x7fff0020010a = 0x0;
    *(uint8_t*)0x7fff00200109 = 0x0;
    *(uint8_t*)0x7fff00200108 = 0x0;
    *(uint8_t*)0x7fff00200107 = 0x0;
    *(uint8_t*)0x7fff00200106 = 0x0;
    *(uint8_t*)0x7fff00200105 = 0x0;
    *(uint8_t*)0x7fff00200104 = 0x0;
    *(uint8_t*)0x7fff00200103 = 0x0;
    *(uint8_t*)0x7fff00200102 = 0x0;
    *(uint8_t*)0x7fff00200101 = 0x0;
    *(uint128_t*)0x7fff00200100 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020011f = 0x0;
    *(uint8_t*)0x7fff0020011e = 0x0;
    *(uint8_t*)0x7fff0020011d = 0x0;
    *(uint8_t*)0x7fff0020011c = 0x0;
    *(uint8_t*)0x7fff0020011b = 0x0;
    *(uint8_t*)0x7fff0020011a = 0x0;
    *(uint8_t*)0x7fff00200119 = 0x0;
    *(uint8_t*)0x7fff00200118 = 0x0;
    *(uint8_t*)0x7fff00200117 = 0x0;
    *(uint8_t*)0x7fff00200116 = 0x0;
    *(uint8_t*)0x7fff00200115 = 0x0;
    *(uint8_t*)0x7fff00200114 = 0x0;
    *(uint8_t*)0x7fff00200113 = 0x0;
    *(uint8_t*)0x7fff00200112 = 0x0;
    *(uint8_t*)0x7fff00200111 = 0x0;
    *(uint128_t*)0x7fff00200110 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020012f = 0x0;
    *(uint8_t*)0x7fff0020012e = 0x0;
    *(uint8_t*)0x7fff0020012d = 0x0;
    *(uint8_t*)0x7fff0020012c = 0x0;
    *(uint8_t*)0x7fff0020012b = 0x0;
    *(uint8_t*)0x7fff0020012a = 0x0;
    *(uint8_t*)0x7fff00200129 = 0x0;
    *(uint8_t*)0x7fff00200128 = 0x0;
    *(uint8_t*)0x7fff00200127 = 0x0;
    *(uint8_t*)0x7fff00200126 = 0x0;
    *(uint8_t*)0x7fff00200125 = 0x0;
    *(uint8_t*)0x7fff00200124 = 0x0;
    *(uint8_t*)0x7fff00200123 = 0x0;
    *(uint8_t*)0x7fff00200122 = 0x0;
    *(uint8_t*)0x7fff00200121 = 0x0;
    *(uint128_t*)0x7fff00200120 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020013f = 0x0;
    *(uint8_t*)0x7fff0020013e = 0x0;
    *(uint8_t*)0x7fff0020013d = 0x0;
    *(uint8_t*)0x7fff0020013c = 0x0;
    *(uint8_t*)0x7fff0020013b = 0x0;
    *(uint8_t*)0x7fff0020013a = 0x0;
    *(uint8_t*)0x7fff00200139 = 0x0;
    *(uint8_t*)0x7fff00200138 = 0x0;
    *(uint8_t*)0x7fff00200137 = 0x0;
    *(uint8_t*)0x7fff00200136 = 0x0;
    *(uint8_t*)0x7fff00200135 = 0x0;
    *(uint8_t*)0x7fff00200134 = 0x0;
    *(uint8_t*)0x7fff00200133 = 0x0;
    *(uint8_t*)0x7fff00200132 = 0x0;
    *(uint8_t*)0x7fff00200131 = 0x0;
    *(uint128_t*)0x7fff00200130 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t352;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020014f = 0x0;
    *(uint8_t*)0x7fff0020014e = 0x0;
    *(uint8_t*)0x7fff0020014d = 0x0;
    *(uint8_t*)0x7fff0020014c = 0x0;
    *(uint8_t*)0x7fff0020014b = 0x0;
    *(uint8_t*)0x7fff0020014a = 0x0;
    *(uint8_t*)0x7fff00200149 = 0x0;
    *(uint8_t*)0x7fff00200148 = 0x0;
    *(uint8_t*)0x7fff00200147 = 0x0;
    *(uint8_t*)0x7fff00200146 = 0x0;
    *(uint8_t*)0x7fff00200145 = 0x0;
    *(uint8_t*)0x7fff00200144 = 0x0;
    *(uint8_t*)0x7fff00200143 = 0x0;
    *(uint8_t*)0x7fff00200142 = 0x0;
    *(uint8_t*)0x7fff00200141 = 0x0;
    *(uint128_t*)0x7fff00200140 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020015f = 0x0;
    *(uint8_t*)0x7fff0020015e = 0x0;
    *(uint8_t*)0x7fff0020015d = 0x0;
    *(uint8_t*)0x7fff0020015c = 0x0;
    *(uint8_t*)0x7fff0020015b = 0x0;
    *(uint8_t*)0x7fff0020015a = 0x0;
    *(uint8_t*)0x7fff00200159 = 0x0;
    *(uint8_t*)0x7fff00200158 = 0x0;
    *(uint8_t*)0x7fff00200157 = 0x0;
    *(uint8_t*)0x7fff00200156 = 0x0;
    *(uint8_t*)0x7fff00200155 = 0x0;
    *(uint8_t*)0x7fff00200154 = 0x0;
    *(uint8_t*)0x7fff00200153 = 0x0;
    *(uint8_t*)0x7fff00200152 = 0x0;
    *(uint8_t*)0x7fff00200151 = 0x0;
    *(uint128_t*)0x7fff00200150 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020016f = 0x0;
    *(uint8_t*)0x7fff0020016e = 0x0;
    *(uint8_t*)0x7fff0020016d = 0x0;
    *(uint8_t*)0x7fff0020016c = 0x0;
    *(uint8_t*)0x7fff0020016b = 0x0;
    *(uint8_t*)0x7fff0020016a = 0x0;
    *(uint8_t*)0x7fff00200169 = 0x0;
    *(uint8_t*)0x7fff00200168 = 0x0;
    *(uint8_t*)0x7fff00200167 = 0x0;
    *(uint8_t*)0x7fff00200166 = 0x0;
    *(uint8_t*)0x7fff00200165 = 0x0;
    *(uint8_t*)0x7fff00200164 = 0x0;
    *(uint8_t*)0x7fff00200163 = 0x0;
    *(uint8_t*)0x7fff00200162 = 0x0;
    *(uint8_t*)0x7fff00200161 = 0x0;
    *(uint128_t*)0x7fff00200160 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020017f = 0x0;
    *(uint8_t*)0x7fff0020017e = 0x0;
    *(uint8_t*)0x7fff0020017d = 0x0;
    *(uint8_t*)0x7fff0020017c = 0x0;
    *(uint8_t*)0x7fff0020017b = 0x0;
    *(uint8_t*)0x7fff0020017a = 0x0;
    *(uint8_t*)0x7fff00200179 = 0x0;
    *(uint8_t*)0x7fff00200178 = 0x0;
    *(uint8_t*)0x7fff00200177 = 0x0;
    *(uint8_t*)0x7fff00200176 = 0x0;
    *(uint8_t*)0x7fff00200175 = 0x0;
    *(uint8_t*)0x7fff00200174 = 0x0;
    *(uint8_t*)0x7fff00200173 = 0x0;
    *(uint8_t*)0x7fff00200172 = 0x0;
    *(uint8_t*)0x7fff00200171 = 0x0;
    *(uint128_t*)0x7fff00200170 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020018f = 0x0;
    *(uint8_t*)0x7fff0020018e = 0x0;
    *(uint8_t*)0x7fff0020018d = 0x0;
    *(uint8_t*)0x7fff0020018c = 0x0;
    *(uint8_t*)0x7fff0020018b = 0x0;
    *(uint8_t*)0x7fff0020018a = 0x0;
    *(uint8_t*)0x7fff00200189 = 0x0;
    *(uint8_t*)0x7fff00200188 = 0x0;
    *(uint8_t*)0x7fff00200187 = 0x0;
    *(uint8_t*)0x7fff00200186 = 0x0;
    *(uint8_t*)0x7fff00200185 = 0x0;
    *(uint8_t*)0x7fff00200184 = 0x0;
    *(uint8_t*)0x7fff00200183 = 0x0;
    *(uint8_t*)0x7fff00200182 = 0x0;
    *(uint8_t*)0x7fff00200181 = 0x0;
    *(uint128_t*)0x7fff00200180 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020019f = 0x0;
    *(uint8_t*)0x7fff0020019e = 0x0;
    *(uint8_t*)0x7fff0020019d = 0x0;
    *(uint8_t*)0x7fff0020019c = 0x0;
    *(uint8_t*)0x7fff0020019b = 0x0;
    *(uint8_t*)0x7fff0020019a = 0x0;
    *(uint8_t*)0x7fff00200199 = 0x0;
    *(uint8_t*)0x7fff00200198 = 0x0;
    *(uint8_t*)0x7fff00200197 = 0x0;
    *(uint8_t*)0x7fff00200196 = 0x0;
    *(uint8_t*)0x7fff00200195 = 0x0;
    *(uint8_t*)0x7fff00200194 = 0x0;
    *(uint8_t*)0x7fff00200193 = 0x0;
    *(uint8_t*)0x7fff00200192 = 0x0;
    *(uint8_t*)0x7fff00200191 = 0x0;
    *(uint128_t*)0x7fff00200190 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002001af = 0x0;
    *(uint8_t*)0x7fff002001ae = 0x0;
    *(uint8_t*)0x7fff002001ad = 0x0;
    *(uint8_t*)0x7fff002001ac = 0x0;
    *(uint8_t*)0x7fff002001ab = 0x0;
    *(uint8_t*)0x7fff002001aa = 0x0;
    *(uint8_t*)0x7fff002001a9 = 0x0;
    *(uint8_t*)0x7fff002001a8 = 0x0;
    *(uint8_t*)0x7fff002001a7 = 0x0;
    *(uint8_t*)0x7fff002001a6 = 0x0;
    *(uint8_t*)0x7fff002001a5 = 0x0;
    *(uint8_t*)0x7fff002001a4 = 0x0;
    *(uint8_t*)0x7fff002001a3 = 0x0;
    *(uint8_t*)0x7fff002001a2 = 0x0;
    *(uint8_t*)0x7fff002001a1 = 0x0;
    *(uint128_t*)0x7fff002001a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002001bf = 0x0;
    *(uint8_t*)0x7fff002001be = 0x0;
    *(uint8_t*)0x7fff002001bd = 0x0;
    *(uint8_t*)0x7fff002001bc = 0x0;
    *(uint8_t*)0x7fff002001bb = 0x0;
    *(uint8_t*)0x7fff002001ba = 0x0;
    *(uint8_t*)0x7fff002001b9 = 0x0;
    *(uint8_t*)0x7fff002001b8 = 0x0;
    *(uint8_t*)0x7fff002001b7 = 0x0;
    *(uint8_t*)0x7fff002001b6 = 0x0;
    *(uint8_t*)0x7fff002001b5 = 0x0;
    *(uint8_t*)0x7fff002001b4 = 0x0;
    *(uint8_t*)0x7fff002001b3 = 0x0;
    *(uint8_t*)0x7fff002001b2 = 0x0;
    *(uint8_t*)0x7fff002001b1 = 0x0;
    *(uint128_t*)0x7fff002001b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t354;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002001cf = 0x0;
    *(uint8_t*)0x7fff002001ce = 0x0;
    *(uint8_t*)0x7fff002001cd = 0x0;
    *(uint8_t*)0x7fff002001cc = 0x0;
    *(uint8_t*)0x7fff002001cb = 0x0;
    *(uint8_t*)0x7fff002001ca = 0x0;
    *(uint8_t*)0x7fff002001c9 = 0x0;
    *(uint8_t*)0x7fff002001c8 = 0x0;
    *(uint8_t*)0x7fff002001c7 = 0x0;
    *(uint8_t*)0x7fff002001c6 = 0x0;
    *(uint8_t*)0x7fff002001c5 = 0x0;
    *(uint8_t*)0x7fff002001c4 = 0x0;
    *(uint8_t*)0x7fff002001c3 = 0x0;
    *(uint8_t*)0x7fff002001c2 = 0x0;
    *(uint8_t*)0x7fff002001c1 = 0x0;
    *(uint128_t*)0x7fff002001c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002001df = 0x0;
    *(uint8_t*)0x7fff002001de = 0x0;
    *(uint8_t*)0x7fff002001dd = 0x0;
    *(uint8_t*)0x7fff002001dc = 0x0;
    *(uint8_t*)0x7fff002001db = 0x0;
    *(uint8_t*)0x7fff002001da = 0x0;
    *(uint8_t*)0x7fff002001d9 = 0x0;
    *(uint8_t*)0x7fff002001d8 = 0x0;
    *(uint8_t*)0x7fff002001d7 = 0x0;
    *(uint8_t*)0x7fff002001d6 = 0x0;
    *(uint8_t*)0x7fff002001d5 = 0x0;
    *(uint8_t*)0x7fff002001d4 = 0x0;
    *(uint8_t*)0x7fff002001d3 = 0x0;
    *(uint8_t*)0x7fff002001d2 = 0x0;
    *(uint8_t*)0x7fff002001d1 = 0x0;
    *(uint128_t*)0x7fff002001d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002001ef = 0x0;
    *(uint8_t*)0x7fff002001ee = 0x0;
    *(uint8_t*)0x7fff002001ed = 0x0;
    *(uint8_t*)0x7fff002001ec = 0x0;
    *(uint8_t*)0x7fff002001eb = 0x0;
    *(uint8_t*)0x7fff002001ea = 0x0;
    *(uint8_t*)0x7fff002001e9 = 0x0;
    *(uint8_t*)0x7fff002001e8 = 0x0;
    *(uint8_t*)0x7fff002001e7 = 0x0;
    *(uint8_t*)0x7fff002001e6 = 0x0;
    *(uint8_t*)0x7fff002001e5 = 0x0;
    *(uint8_t*)0x7fff002001e4 = 0x0;
    *(uint8_t*)0x7fff002001e3 = 0x0;
    *(uint8_t*)0x7fff002001e2 = 0x0;
    *(uint8_t*)0x7fff002001e1 = 0x0;
    *(uint128_t*)0x7fff002001e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002001ff = 0x0;
    *(uint8_t*)0x7fff002001fe = 0x0;
    *(uint8_t*)0x7fff002001fd = 0x0;
    *(uint8_t*)0x7fff002001fc = 0x0;
    *(uint8_t*)0x7fff002001fb = 0x0;
    *(uint8_t*)0x7fff002001fa = 0x0;
    *(uint8_t*)0x7fff002001f9 = 0x0;
    *(uint8_t*)0x7fff002001f8 = 0x0;
    *(uint8_t*)0x7fff002001f7 = 0x0;
    *(uint8_t*)0x7fff002001f6 = 0x0;
    *(uint8_t*)0x7fff002001f5 = 0x0;
    *(uint8_t*)0x7fff002001f4 = 0x0;
    *(uint8_t*)0x7fff002001f3 = 0x0;
    *(uint8_t*)0x7fff002001f2 = 0x0;
    *(uint8_t*)0x7fff002001f1 = 0x0;
    *(uint128_t*)0x7fff002001f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020020f = 0x0;
    *(uint8_t*)0x7fff0020020e = 0x0;
    *(uint8_t*)0x7fff0020020d = 0x0;
    *(uint8_t*)0x7fff0020020c = 0x0;
    *(uint8_t*)0x7fff0020020b = 0x0;
    *(uint8_t*)0x7fff0020020a = 0x0;
    *(uint8_t*)0x7fff00200209 = 0x0;
    *(uint8_t*)0x7fff00200208 = 0x0;
    *(uint8_t*)0x7fff00200207 = 0x0;
    *(uint8_t*)0x7fff00200206 = 0x0;
    *(uint8_t*)0x7fff00200205 = 0x0;
    *(uint8_t*)0x7fff00200204 = 0x0;
    *(uint8_t*)0x7fff00200203 = 0x0;
    *(uint8_t*)0x7fff00200202 = 0x0;
    *(uint8_t*)0x7fff00200201 = 0x0;
    *(uint128_t*)0x7fff00200200 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020021f = 0x0;
    *(uint8_t*)0x7fff0020021e = 0x0;
    *(uint8_t*)0x7fff0020021d = 0x0;
    *(uint8_t*)0x7fff0020021c = 0x0;
    *(uint8_t*)0x7fff0020021b = 0x0;
    *(uint8_t*)0x7fff0020021a = 0x0;
    *(uint8_t*)0x7fff00200219 = 0x0;
    *(uint8_t*)0x7fff00200218 = 0x0;
    *(uint8_t*)0x7fff00200217 = 0x0;
    *(uint8_t*)0x7fff00200216 = 0x0;
    *(uint8_t*)0x7fff00200215 = 0x0;
    *(uint8_t*)0x7fff00200214 = 0x0;
    *(uint8_t*)0x7fff00200213 = 0x0;
    *(uint8_t*)0x7fff00200212 = 0x0;
    *(uint8_t*)0x7fff00200211 = 0x0;
    *(uint128_t*)0x7fff00200210 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020022f = 0x0;
    *(uint8_t*)0x7fff0020022e = 0x0;
    *(uint8_t*)0x7fff0020022d = 0x0;
    *(uint8_t*)0x7fff0020022c = 0x0;
    *(uint8_t*)0x7fff0020022b = 0x0;
    *(uint8_t*)0x7fff0020022a = 0x0;
    *(uint8_t*)0x7fff00200229 = 0x0;
    *(uint8_t*)0x7fff00200228 = 0x0;
    *(uint8_t*)0x7fff00200227 = 0x0;
    *(uint8_t*)0x7fff00200226 = 0x0;
    *(uint8_t*)0x7fff00200225 = 0x0;
    *(uint8_t*)0x7fff00200224 = 0x0;
    *(uint8_t*)0x7fff00200223 = 0x0;
    *(uint8_t*)0x7fff00200222 = 0x0;
    *(uint8_t*)0x7fff00200221 = 0x0;
    *(uint128_t*)0x7fff00200220 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020023f = 0x0;
    *(uint8_t*)0x7fff0020023e = 0x0;
    *(uint8_t*)0x7fff0020023d = 0x0;
    *(uint8_t*)0x7fff0020023c = 0x0;
    *(uint8_t*)0x7fff0020023b = 0x0;
    *(uint8_t*)0x7fff0020023a = 0x0;
    *(uint8_t*)0x7fff00200239 = 0x0;
    *(uint8_t*)0x7fff00200238 = 0x0;
    *(uint8_t*)0x7fff00200237 = 0x0;
    *(uint8_t*)0x7fff00200236 = 0x0;
    *(uint8_t*)0x7fff00200235 = 0x0;
    *(uint8_t*)0x7fff00200234 = 0x0;
    *(uint8_t*)0x7fff00200233 = 0x0;
    *(uint8_t*)0x7fff00200232 = 0x0;
    *(uint8_t*)0x7fff00200231 = 0x0;
    *(uint128_t*)0x7fff00200230 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t356;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020024f = 0x0;
    *(uint8_t*)0x7fff0020024e = 0x0;
    *(uint8_t*)0x7fff0020024d = 0x0;
    *(uint8_t*)0x7fff0020024c = 0x0;
    *(uint8_t*)0x7fff0020024b = 0x0;
    *(uint8_t*)0x7fff0020024a = 0x0;
    *(uint8_t*)0x7fff00200249 = 0x0;
    *(uint8_t*)0x7fff00200248 = 0x0;
    *(uint8_t*)0x7fff00200247 = 0x0;
    *(uint8_t*)0x7fff00200246 = 0x0;
    *(uint8_t*)0x7fff00200245 = 0x0;
    *(uint8_t*)0x7fff00200244 = 0x0;
    *(uint8_t*)0x7fff00200243 = 0x0;
    *(uint8_t*)0x7fff00200242 = 0x0;
    *(uint8_t*)0x7fff00200241 = 0x0;
    *(uint128_t*)0x7fff00200240 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020025f = 0x0;
    *(uint8_t*)0x7fff0020025e = 0x0;
    *(uint8_t*)0x7fff0020025d = 0x0;
    *(uint8_t*)0x7fff0020025c = 0x0;
    *(uint8_t*)0x7fff0020025b = 0x0;
    *(uint8_t*)0x7fff0020025a = 0x0;
    *(uint8_t*)0x7fff00200259 = 0x0;
    *(uint8_t*)0x7fff00200258 = 0x0;
    *(uint8_t*)0x7fff00200257 = 0x0;
    *(uint8_t*)0x7fff00200256 = 0x0;
    *(uint8_t*)0x7fff00200255 = 0x0;
    *(uint8_t*)0x7fff00200254 = 0x0;
    *(uint8_t*)0x7fff00200253 = 0x0;
    *(uint8_t*)0x7fff00200252 = 0x0;
    *(uint8_t*)0x7fff00200251 = 0x0;
    *(uint128_t*)0x7fff00200250 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020026f = 0x0;
    *(uint8_t*)0x7fff0020026e = 0x0;
    *(uint8_t*)0x7fff0020026d = 0x0;
    *(uint8_t*)0x7fff0020026c = 0x0;
    *(uint8_t*)0x7fff0020026b = 0x0;
    *(uint8_t*)0x7fff0020026a = 0x0;
    *(uint8_t*)0x7fff00200269 = 0x0;
    *(uint8_t*)0x7fff00200268 = 0x0;
    *(uint8_t*)0x7fff00200267 = 0x0;
    *(uint8_t*)0x7fff00200266 = 0x0;
    *(uint8_t*)0x7fff00200265 = 0x0;
    *(uint8_t*)0x7fff00200264 = 0x0;
    *(uint8_t*)0x7fff00200263 = 0x0;
    *(uint8_t*)0x7fff00200262 = 0x0;
    *(uint8_t*)0x7fff00200261 = 0x0;
    *(uint128_t*)0x7fff00200260 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020027f = 0x0;
    *(uint8_t*)0x7fff0020027e = 0x0;
    *(uint8_t*)0x7fff0020027d = 0x0;
    *(uint8_t*)0x7fff0020027c = 0x0;
    *(uint8_t*)0x7fff0020027b = 0x0;
    *(uint8_t*)0x7fff0020027a = 0x0;
    *(uint8_t*)0x7fff00200279 = 0x0;
    *(uint8_t*)0x7fff00200278 = 0x0;
    *(uint8_t*)0x7fff00200277 = 0x0;
    *(uint8_t*)0x7fff00200276 = 0x0;
    *(uint8_t*)0x7fff00200275 = 0x0;
    *(uint8_t*)0x7fff00200274 = 0x0;
    *(uint8_t*)0x7fff00200273 = 0x0;
    *(uint8_t*)0x7fff00200272 = 0x0;
    *(uint8_t*)0x7fff00200271 = 0x0;
    *(uint128_t*)0x7fff00200270 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020028f = 0x0;
    *(uint8_t*)0x7fff0020028e = 0x0;
    *(uint8_t*)0x7fff0020028d = 0x0;
    *(uint8_t*)0x7fff0020028c = 0x0;
    *(uint8_t*)0x7fff0020028b = 0x0;
    *(uint8_t*)0x7fff0020028a = 0x0;
    *(uint8_t*)0x7fff00200289 = 0x0;
    *(uint8_t*)0x7fff00200288 = 0x0;
    *(uint8_t*)0x7fff00200287 = 0x0;
    *(uint8_t*)0x7fff00200286 = 0x0;
    *(uint8_t*)0x7fff00200285 = 0x0;
    *(uint8_t*)0x7fff00200284 = 0x0;
    *(uint8_t*)0x7fff00200283 = 0x0;
    *(uint8_t*)0x7fff00200282 = 0x0;
    *(uint8_t*)0x7fff00200281 = 0x0;
    *(uint128_t*)0x7fff00200280 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020029f = 0x0;
    *(uint8_t*)0x7fff0020029e = 0x0;
    *(uint8_t*)0x7fff0020029d = 0x0;
    *(uint8_t*)0x7fff0020029c = 0x0;
    *(uint8_t*)0x7fff0020029b = 0x0;
    *(uint8_t*)0x7fff0020029a = 0x0;
    *(uint8_t*)0x7fff00200299 = 0x0;
    *(uint8_t*)0x7fff00200298 = 0x0;
    *(uint8_t*)0x7fff00200297 = 0x0;
    *(uint8_t*)0x7fff00200296 = 0x0;
    *(uint8_t*)0x7fff00200295 = 0x0;
    *(uint8_t*)0x7fff00200294 = 0x0;
    *(uint8_t*)0x7fff00200293 = 0x0;
    *(uint8_t*)0x7fff00200292 = 0x0;
    *(uint8_t*)0x7fff00200291 = 0x0;
    *(uint128_t*)0x7fff00200290 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002002af = 0x0;
    *(uint8_t*)0x7fff002002ae = 0x0;
    *(uint8_t*)0x7fff002002ad = 0x0;
    *(uint8_t*)0x7fff002002ac = 0x0;
    *(uint8_t*)0x7fff002002ab = 0x0;
    *(uint8_t*)0x7fff002002aa = 0x0;
    *(uint8_t*)0x7fff002002a9 = 0x0;
    *(uint8_t*)0x7fff002002a8 = 0x0;
    *(uint8_t*)0x7fff002002a7 = 0x0;
    *(uint8_t*)0x7fff002002a6 = 0x0;
    *(uint8_t*)0x7fff002002a5 = 0x0;
    *(uint8_t*)0x7fff002002a4 = 0x0;
    *(uint8_t*)0x7fff002002a3 = 0x0;
    *(uint8_t*)0x7fff002002a2 = 0x0;
    *(uint8_t*)0x7fff002002a1 = 0x0;
    *(uint128_t*)0x7fff002002a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002002bf = 0x0;
    *(uint8_t*)0x7fff002002be = 0x0;
    *(uint8_t*)0x7fff002002bd = 0x0;
    *(uint8_t*)0x7fff002002bc = 0x0;
    *(uint8_t*)0x7fff002002bb = 0x0;
    *(uint8_t*)0x7fff002002ba = 0x0;
    *(uint8_t*)0x7fff002002b9 = 0x0;
    *(uint8_t*)0x7fff002002b8 = 0x0;
    *(uint8_t*)0x7fff002002b7 = 0x0;
    *(uint8_t*)0x7fff002002b6 = 0x0;
    *(uint8_t*)0x7fff002002b5 = 0x0;
    *(uint8_t*)0x7fff002002b4 = 0x0;
    *(uint8_t*)0x7fff002002b3 = 0x0;
    *(uint8_t*)0x7fff002002b2 = 0x0;
    *(uint8_t*)0x7fff002002b1 = 0x0;
    *(uint128_t*)0x7fff002002b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t358;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002002cf = 0x0;
    *(uint8_t*)0x7fff002002ce = 0x0;
    *(uint8_t*)0x7fff002002cd = 0x0;
    *(uint8_t*)0x7fff002002cc = 0x0;
    *(uint8_t*)0x7fff002002cb = 0x0;
    *(uint8_t*)0x7fff002002ca = 0x0;
    *(uint8_t*)0x7fff002002c9 = 0x0;
    *(uint8_t*)0x7fff002002c8 = 0x0;
    *(uint8_t*)0x7fff002002c7 = 0x0;
    *(uint8_t*)0x7fff002002c6 = 0x0;
    *(uint8_t*)0x7fff002002c5 = 0x0;
    *(uint8_t*)0x7fff002002c4 = 0x0;
    *(uint8_t*)0x7fff002002c3 = 0x0;
    *(uint8_t*)0x7fff002002c2 = 0x0;
    *(uint8_t*)0x7fff002002c1 = 0x0;
    *(uint128_t*)0x7fff002002c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002002df = 0x0;
    *(uint8_t*)0x7fff002002de = 0x0;
    *(uint8_t*)0x7fff002002dd = 0x0;
    *(uint8_t*)0x7fff002002dc = 0x0;
    *(uint8_t*)0x7fff002002db = 0x0;
    *(uint8_t*)0x7fff002002da = 0x0;
    *(uint8_t*)0x7fff002002d9 = 0x0;
    *(uint8_t*)0x7fff002002d8 = 0x0;
    *(uint8_t*)0x7fff002002d7 = 0x0;
    *(uint8_t*)0x7fff002002d6 = 0x0;
    *(uint8_t*)0x7fff002002d5 = 0x0;
    *(uint8_t*)0x7fff002002d4 = 0x0;
    *(uint8_t*)0x7fff002002d3 = 0x0;
    *(uint8_t*)0x7fff002002d2 = 0x0;
    *(uint8_t*)0x7fff002002d1 = 0x0;
    *(uint128_t*)0x7fff002002d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002002ef = 0x0;
    *(uint8_t*)0x7fff002002ee = 0x0;
    *(uint8_t*)0x7fff002002ed = 0x0;
    *(uint8_t*)0x7fff002002ec = 0x0;
    *(uint8_t*)0x7fff002002eb = 0x0;
    *(uint8_t*)0x7fff002002ea = 0x0;
    *(uint8_t*)0x7fff002002e9 = 0x0;
    *(uint8_t*)0x7fff002002e8 = 0x0;
    *(uint8_t*)0x7fff002002e7 = 0x0;
    *(uint8_t*)0x7fff002002e6 = 0x0;
    *(uint8_t*)0x7fff002002e5 = 0x0;
    *(uint8_t*)0x7fff002002e4 = 0x0;
    *(uint8_t*)0x7fff002002e3 = 0x0;
    *(uint8_t*)0x7fff002002e2 = 0x0;
    *(uint8_t*)0x7fff002002e1 = 0x0;
    *(uint128_t*)0x7fff002002e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002002ff = 0x0;
    *(uint8_t*)0x7fff002002fe = 0x0;
    *(uint8_t*)0x7fff002002fd = 0x0;
    *(uint8_t*)0x7fff002002fc = 0x0;
    *(uint8_t*)0x7fff002002fb = 0x0;
    *(uint8_t*)0x7fff002002fa = 0x0;
    *(uint8_t*)0x7fff002002f9 = 0x0;
    *(uint8_t*)0x7fff002002f8 = 0x0;
    *(uint8_t*)0x7fff002002f7 = 0x0;
    *(uint8_t*)0x7fff002002f6 = 0x0;
    *(uint8_t*)0x7fff002002f5 = 0x0;
    *(uint8_t*)0x7fff002002f4 = 0x0;
    *(uint8_t*)0x7fff002002f3 = 0x0;
    *(uint8_t*)0x7fff002002f2 = 0x0;
    *(uint8_t*)0x7fff002002f1 = 0x0;
    *(uint128_t*)0x7fff002002f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020030f = 0x0;
    *(uint8_t*)0x7fff0020030e = 0x0;
    *(uint8_t*)0x7fff0020030d = 0x0;
    *(uint8_t*)0x7fff0020030c = 0x0;
    *(uint8_t*)0x7fff0020030b = 0x0;
    *(uint8_t*)0x7fff0020030a = 0x0;
    *(uint8_t*)0x7fff00200309 = 0x0;
    *(uint8_t*)0x7fff00200308 = 0x0;
    *(uint8_t*)0x7fff00200307 = 0x0;
    *(uint8_t*)0x7fff00200306 = 0x0;
    *(uint8_t*)0x7fff00200305 = 0x0;
    *(uint8_t*)0x7fff00200304 = 0x0;
    *(uint8_t*)0x7fff00200303 = 0x0;
    *(uint8_t*)0x7fff00200302 = 0x0;
    *(uint8_t*)0x7fff00200301 = 0x0;
    *(uint128_t*)0x7fff00200300 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020031f = 0x0;
    *(uint8_t*)0x7fff0020031e = 0x0;
    *(uint8_t*)0x7fff0020031d = 0x0;
    *(uint8_t*)0x7fff0020031c = 0x0;
    *(uint8_t*)0x7fff0020031b = 0x0;
    *(uint8_t*)0x7fff0020031a = 0x0;
    *(uint8_t*)0x7fff00200319 = 0x0;
    *(uint8_t*)0x7fff00200318 = 0x0;
    *(uint8_t*)0x7fff00200317 = 0x0;
    *(uint8_t*)0x7fff00200316 = 0x0;
    *(uint8_t*)0x7fff00200315 = 0x0;
    *(uint8_t*)0x7fff00200314 = 0x0;
    *(uint8_t*)0x7fff00200313 = 0x0;
    *(uint8_t*)0x7fff00200312 = 0x0;
    *(uint8_t*)0x7fff00200311 = 0x0;
    *(uint128_t*)0x7fff00200310 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020032f = 0x0;
    *(uint8_t*)0x7fff0020032e = 0x0;
    *(uint8_t*)0x7fff0020032d = 0x0;
    *(uint8_t*)0x7fff0020032c = 0x0;
    *(uint8_t*)0x7fff0020032b = 0x0;
    *(uint8_t*)0x7fff0020032a = 0x0;
    *(uint8_t*)0x7fff00200329 = 0x0;
    *(uint8_t*)0x7fff00200328 = 0x0;
    *(uint8_t*)0x7fff00200327 = 0x0;
    *(uint8_t*)0x7fff00200326 = 0x0;
    *(uint8_t*)0x7fff00200325 = 0x0;
    *(uint8_t*)0x7fff00200324 = 0x0;
    *(uint8_t*)0x7fff00200323 = 0x0;
    *(uint8_t*)0x7fff00200322 = 0x0;
    *(uint8_t*)0x7fff00200321 = 0x0;
    *(uint128_t*)0x7fff00200320 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020033f = 0x0;
    *(uint8_t*)0x7fff0020033e = 0x0;
    *(uint8_t*)0x7fff0020033d = 0x0;
    *(uint8_t*)0x7fff0020033c = 0x0;
    *(uint8_t*)0x7fff0020033b = 0x0;
    *(uint8_t*)0x7fff0020033a = 0x0;
    *(uint8_t*)0x7fff00200339 = 0x0;
    *(uint8_t*)0x7fff00200338 = 0x0;
    *(uint8_t*)0x7fff00200337 = 0x0;
    *(uint8_t*)0x7fff00200336 = 0x0;
    *(uint8_t*)0x7fff00200335 = 0x0;
    *(uint8_t*)0x7fff00200334 = 0x0;
    *(uint8_t*)0x7fff00200333 = 0x0;
    *(uint8_t*)0x7fff00200332 = 0x0;
    *(uint8_t*)0x7fff00200331 = 0x0;
    *(uint128_t*)0x7fff00200330 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t360;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020034f = 0x0;
    *(uint8_t*)0x7fff0020034e = 0x0;
    *(uint8_t*)0x7fff0020034d = 0x0;
    *(uint8_t*)0x7fff0020034c = 0x0;
    *(uint8_t*)0x7fff0020034b = 0x0;
    *(uint8_t*)0x7fff0020034a = 0x0;
    *(uint8_t*)0x7fff00200349 = 0x0;
    *(uint8_t*)0x7fff00200348 = 0x0;
    *(uint8_t*)0x7fff00200347 = 0x0;
    *(uint8_t*)0x7fff00200346 = 0x0;
    *(uint8_t*)0x7fff00200345 = 0x0;
    *(uint8_t*)0x7fff00200344 = 0x0;
    *(uint8_t*)0x7fff00200343 = 0x0;
    *(uint8_t*)0x7fff00200342 = 0x0;
    *(uint8_t*)0x7fff00200341 = 0x0;
    *(uint128_t*)0x7fff00200340 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020035f = 0x0;
    *(uint8_t*)0x7fff0020035e = 0x0;
    *(uint8_t*)0x7fff0020035d = 0x0;
    *(uint8_t*)0x7fff0020035c = 0x0;
    *(uint8_t*)0x7fff0020035b = 0x0;
    *(uint8_t*)0x7fff0020035a = 0x0;
    *(uint8_t*)0x7fff00200359 = 0x0;
    *(uint8_t*)0x7fff00200358 = 0x0;
    *(uint8_t*)0x7fff00200357 = 0x0;
    *(uint8_t*)0x7fff00200356 = 0x0;
    *(uint8_t*)0x7fff00200355 = 0x0;
    *(uint8_t*)0x7fff00200354 = 0x0;
    *(uint8_t*)0x7fff00200353 = 0x0;
    *(uint8_t*)0x7fff00200352 = 0x0;
    *(uint8_t*)0x7fff00200351 = 0x0;
    *(uint128_t*)0x7fff00200350 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020036f = 0x0;
    *(uint8_t*)0x7fff0020036e = 0x0;
    *(uint8_t*)0x7fff0020036d = 0x0;
    *(uint8_t*)0x7fff0020036c = 0x0;
    *(uint8_t*)0x7fff0020036b = 0x0;
    *(uint8_t*)0x7fff0020036a = 0x0;
    *(uint8_t*)0x7fff00200369 = 0x0;
    *(uint8_t*)0x7fff00200368 = 0x0;
    *(uint8_t*)0x7fff00200367 = 0x0;
    *(uint8_t*)0x7fff00200366 = 0x0;
    *(uint8_t*)0x7fff00200365 = 0x0;
    *(uint8_t*)0x7fff00200364 = 0x0;
    *(uint8_t*)0x7fff00200363 = 0x0;
    *(uint8_t*)0x7fff00200362 = 0x0;
    *(uint8_t*)0x7fff00200361 = 0x0;
    *(uint128_t*)0x7fff00200360 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020037f = 0x0;
    *(uint8_t*)0x7fff0020037e = 0x0;
    *(uint8_t*)0x7fff0020037d = 0x0;
    *(uint8_t*)0x7fff0020037c = 0x0;
    *(uint8_t*)0x7fff0020037b = 0x0;
    *(uint8_t*)0x7fff0020037a = 0x0;
    *(uint8_t*)0x7fff00200379 = 0x0;
    *(uint8_t*)0x7fff00200378 = 0x0;
    *(uint8_t*)0x7fff00200377 = 0x0;
    *(uint8_t*)0x7fff00200376 = 0x0;
    *(uint8_t*)0x7fff00200375 = 0x0;
    *(uint8_t*)0x7fff00200374 = 0x0;
    *(uint8_t*)0x7fff00200373 = 0x0;
    *(uint8_t*)0x7fff00200372 = 0x0;
    *(uint8_t*)0x7fff00200371 = 0x0;
    *(uint128_t*)0x7fff00200370 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020038f = 0x0;
    *(uint8_t*)0x7fff0020038e = 0x0;
    *(uint8_t*)0x7fff0020038d = 0x0;
    *(uint8_t*)0x7fff0020038c = 0x0;
    *(uint8_t*)0x7fff0020038b = 0x0;
    *(uint8_t*)0x7fff0020038a = 0x0;
    *(uint8_t*)0x7fff00200389 = 0x0;
    *(uint8_t*)0x7fff00200388 = 0x0;
    *(uint8_t*)0x7fff00200387 = 0x0;
    *(uint8_t*)0x7fff00200386 = 0x0;
    *(uint8_t*)0x7fff00200385 = 0x0;
    *(uint8_t*)0x7fff00200384 = 0x0;
    *(uint8_t*)0x7fff00200383 = 0x0;
    *(uint8_t*)0x7fff00200382 = 0x0;
    *(uint8_t*)0x7fff00200381 = 0x0;
    *(uint128_t*)0x7fff00200380 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020039f = 0x0;
    *(uint8_t*)0x7fff0020039e = 0x0;
    *(uint8_t*)0x7fff0020039d = 0x0;
    *(uint8_t*)0x7fff0020039c = 0x0;
    *(uint8_t*)0x7fff0020039b = 0x0;
    *(uint8_t*)0x7fff0020039a = 0x0;
    *(uint8_t*)0x7fff00200399 = 0x0;
    *(uint8_t*)0x7fff00200398 = 0x0;
    *(uint8_t*)0x7fff00200397 = 0x0;
    *(uint8_t*)0x7fff00200396 = 0x0;
    *(uint8_t*)0x7fff00200395 = 0x0;
    *(uint8_t*)0x7fff00200394 = 0x0;
    *(uint8_t*)0x7fff00200393 = 0x0;
    *(uint8_t*)0x7fff00200392 = 0x0;
    *(uint8_t*)0x7fff00200391 = 0x0;
    *(uint128_t*)0x7fff00200390 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002003af = 0x0;
    *(uint8_t*)0x7fff002003ae = 0x0;
    *(uint8_t*)0x7fff002003ad = 0x0;
    *(uint8_t*)0x7fff002003ac = 0x0;
    *(uint8_t*)0x7fff002003ab = 0x0;
    *(uint8_t*)0x7fff002003aa = 0x0;
    *(uint8_t*)0x7fff002003a9 = 0x0;
    *(uint8_t*)0x7fff002003a8 = 0x0;
    *(uint8_t*)0x7fff002003a7 = 0x0;
    *(uint8_t*)0x7fff002003a6 = 0x0;
    *(uint8_t*)0x7fff002003a5 = 0x0;
    *(uint8_t*)0x7fff002003a4 = 0x0;
    *(uint8_t*)0x7fff002003a3 = 0x0;
    *(uint8_t*)0x7fff002003a2 = 0x0;
    *(uint8_t*)0x7fff002003a1 = 0x0;
    *(uint128_t*)0x7fff002003a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002003bf = 0x0;
    *(uint8_t*)0x7fff002003be = 0x0;
    *(uint8_t*)0x7fff002003bd = 0x0;
    *(uint8_t*)0x7fff002003bc = 0x0;
    *(uint8_t*)0x7fff002003bb = 0x0;
    *(uint8_t*)0x7fff002003ba = 0x0;
    *(uint8_t*)0x7fff002003b9 = 0x0;
    *(uint8_t*)0x7fff002003b8 = 0x0;
    *(uint8_t*)0x7fff002003b7 = 0x0;
    *(uint8_t*)0x7fff002003b6 = 0x0;
    *(uint8_t*)0x7fff002003b5 = 0x0;
    *(uint8_t*)0x7fff002003b4 = 0x0;
    *(uint8_t*)0x7fff002003b3 = 0x0;
    *(uint8_t*)0x7fff002003b2 = 0x0;
    *(uint8_t*)0x7fff002003b1 = 0x0;
    *(uint128_t*)0x7fff002003b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t362;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002003cf = 0x0;
    *(uint8_t*)0x7fff002003ce = 0x0;
    *(uint8_t*)0x7fff002003cd = 0x0;
    *(uint8_t*)0x7fff002003cc = 0x0;
    *(uint8_t*)0x7fff002003cb = 0x0;
    *(uint8_t*)0x7fff002003ca = 0x0;
    *(uint8_t*)0x7fff002003c9 = 0x0;
    *(uint8_t*)0x7fff002003c8 = 0x0;
    *(uint8_t*)0x7fff002003c7 = 0x0;
    *(uint8_t*)0x7fff002003c6 = 0x0;
    *(uint8_t*)0x7fff002003c5 = 0x0;
    *(uint8_t*)0x7fff002003c4 = 0x0;
    *(uint8_t*)0x7fff002003c3 = 0x0;
    *(uint8_t*)0x7fff002003c2 = 0x0;
    *(uint8_t*)0x7fff002003c1 = 0x0;
    *(uint128_t*)0x7fff002003c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002003df = 0x0;
    *(uint8_t*)0x7fff002003de = 0x0;
    *(uint8_t*)0x7fff002003dd = 0x0;
    *(uint8_t*)0x7fff002003dc = 0x0;
    *(uint8_t*)0x7fff002003db = 0x0;
    *(uint8_t*)0x7fff002003da = 0x0;
    *(uint8_t*)0x7fff002003d9 = 0x0;
    *(uint8_t*)0x7fff002003d8 = 0x0;
    *(uint8_t*)0x7fff002003d7 = 0x0;
    *(uint8_t*)0x7fff002003d6 = 0x0;
    *(uint8_t*)0x7fff002003d5 = 0x0;
    *(uint8_t*)0x7fff002003d4 = 0x0;
    *(uint8_t*)0x7fff002003d3 = 0x0;
    *(uint8_t*)0x7fff002003d2 = 0x0;
    *(uint8_t*)0x7fff002003d1 = 0x0;
    *(uint128_t*)0x7fff002003d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002003ef = 0x0;
    *(uint8_t*)0x7fff002003ee = 0x0;
    *(uint8_t*)0x7fff002003ed = 0x0;
    *(uint8_t*)0x7fff002003ec = 0x0;
    *(uint8_t*)0x7fff002003eb = 0x0;
    *(uint8_t*)0x7fff002003ea = 0x0;
    *(uint8_t*)0x7fff002003e9 = 0x0;
    *(uint8_t*)0x7fff002003e8 = 0x0;
    *(uint8_t*)0x7fff002003e7 = 0x0;
    *(uint8_t*)0x7fff002003e6 = 0x0;
    *(uint8_t*)0x7fff002003e5 = 0x0;
    *(uint8_t*)0x7fff002003e4 = 0x0;
    *(uint8_t*)0x7fff002003e3 = 0x0;
    *(uint8_t*)0x7fff002003e2 = 0x0;
    *(uint8_t*)0x7fff002003e1 = 0x0;
    *(uint128_t*)0x7fff002003e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002003ff = 0x0;
    *(uint8_t*)0x7fff002003fe = 0x0;
    *(uint8_t*)0x7fff002003fd = 0x0;
    *(uint8_t*)0x7fff002003fc = 0x0;
    *(uint8_t*)0x7fff002003fb = 0x0;
    *(uint8_t*)0x7fff002003fa = 0x0;
    *(uint8_t*)0x7fff002003f9 = 0x0;
    *(uint8_t*)0x7fff002003f8 = 0x0;
    *(uint8_t*)0x7fff002003f7 = 0x0;
    *(uint8_t*)0x7fff002003f6 = 0x0;
    *(uint8_t*)0x7fff002003f5 = 0x0;
    *(uint8_t*)0x7fff002003f4 = 0x0;
    *(uint8_t*)0x7fff002003f3 = 0x0;
    *(uint8_t*)0x7fff002003f2 = 0x0;
    *(uint8_t*)0x7fff002003f1 = 0x0;
    *(uint128_t*)0x7fff002003f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020040f = 0x0;
    *(uint8_t*)0x7fff0020040e = 0x0;
    *(uint8_t*)0x7fff0020040d = 0x0;
    *(uint8_t*)0x7fff0020040c = 0x0;
    *(uint8_t*)0x7fff0020040b = 0x0;
    *(uint8_t*)0x7fff0020040a = 0x0;
    *(uint8_t*)0x7fff00200409 = 0x0;
    *(uint8_t*)0x7fff00200408 = 0x0;
    *(uint8_t*)0x7fff00200407 = 0x0;
    *(uint8_t*)0x7fff00200406 = 0x0;
    *(uint8_t*)0x7fff00200405 = 0x0;
    *(uint8_t*)0x7fff00200404 = 0x0;
    *(uint8_t*)0x7fff00200403 = 0x0;
    *(uint8_t*)0x7fff00200402 = 0x0;
    *(uint8_t*)0x7fff00200401 = 0x0;
    *(uint128_t*)0x7fff00200400 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020041f = 0x0;
    *(uint8_t*)0x7fff0020041e = 0x0;
    *(uint8_t*)0x7fff0020041d = 0x0;
    *(uint8_t*)0x7fff0020041c = 0x0;
    *(uint8_t*)0x7fff0020041b = 0x0;
    *(uint8_t*)0x7fff0020041a = 0x0;
    *(uint8_t*)0x7fff00200419 = 0x0;
    *(uint8_t*)0x7fff00200418 = 0x0;
    *(uint8_t*)0x7fff00200417 = 0x0;
    *(uint8_t*)0x7fff00200416 = 0x0;
    *(uint8_t*)0x7fff00200415 = 0x0;
    *(uint8_t*)0x7fff00200414 = 0x0;
    *(uint8_t*)0x7fff00200413 = 0x0;
    *(uint8_t*)0x7fff00200412 = 0x0;
    *(uint8_t*)0x7fff00200411 = 0x0;
    *(uint128_t*)0x7fff00200410 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020042f = 0x0;
    *(uint8_t*)0x7fff0020042e = 0x0;
    *(uint8_t*)0x7fff0020042d = 0x0;
    *(uint8_t*)0x7fff0020042c = 0x0;
    *(uint8_t*)0x7fff0020042b = 0x0;
    *(uint8_t*)0x7fff0020042a = 0x0;
    *(uint8_t*)0x7fff00200429 = 0x0;
    *(uint8_t*)0x7fff00200428 = 0x0;
    *(uint8_t*)0x7fff00200427 = 0x0;
    *(uint8_t*)0x7fff00200426 = 0x0;
    *(uint8_t*)0x7fff00200425 = 0x0;
    *(uint8_t*)0x7fff00200424 = 0x0;
    *(uint8_t*)0x7fff00200423 = 0x0;
    *(uint8_t*)0x7fff00200422 = 0x0;
    *(uint8_t*)0x7fff00200421 = 0x0;
    *(uint128_t*)0x7fff00200420 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020043f = 0x0;
    *(uint8_t*)0x7fff0020043e = 0x0;
    *(uint8_t*)0x7fff0020043d = 0x0;
    *(uint8_t*)0x7fff0020043c = 0x0;
    *(uint8_t*)0x7fff0020043b = 0x0;
    *(uint8_t*)0x7fff0020043a = 0x0;
    *(uint8_t*)0x7fff00200439 = 0x0;
    *(uint8_t*)0x7fff00200438 = 0x0;
    *(uint8_t*)0x7fff00200437 = 0x0;
    *(uint8_t*)0x7fff00200436 = 0x0;
    *(uint8_t*)0x7fff00200435 = 0x0;
    *(uint8_t*)0x7fff00200434 = 0x0;
    *(uint8_t*)0x7fff00200433 = 0x0;
    *(uint8_t*)0x7fff00200432 = 0x0;
    *(uint8_t*)0x7fff00200431 = 0x0;
    *(uint128_t*)0x7fff00200430 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t364;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020044f = 0x0;
    *(uint8_t*)0x7fff0020044e = 0x0;
    *(uint8_t*)0x7fff0020044d = 0x0;
    *(uint8_t*)0x7fff0020044c = 0x0;
    *(uint8_t*)0x7fff0020044b = 0x0;
    *(uint8_t*)0x7fff0020044a = 0x0;
    *(uint8_t*)0x7fff00200449 = 0x0;
    *(uint8_t*)0x7fff00200448 = 0x0;
    *(uint8_t*)0x7fff00200447 = 0x0;
    *(uint8_t*)0x7fff00200446 = 0x0;
    *(uint8_t*)0x7fff00200445 = 0x0;
    *(uint8_t*)0x7fff00200444 = 0x0;
    *(uint8_t*)0x7fff00200443 = 0x0;
    *(uint8_t*)0x7fff00200442 = 0x0;
    *(uint8_t*)0x7fff00200441 = 0x0;
    *(uint128_t*)0x7fff00200440 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020045f = 0x0;
    *(uint8_t*)0x7fff0020045e = 0x0;
    *(uint8_t*)0x7fff0020045d = 0x0;
    *(uint8_t*)0x7fff0020045c = 0x0;
    *(uint8_t*)0x7fff0020045b = 0x0;
    *(uint8_t*)0x7fff0020045a = 0x0;
    *(uint8_t*)0x7fff00200459 = 0x0;
    *(uint8_t*)0x7fff00200458 = 0x0;
    *(uint8_t*)0x7fff00200457 = 0x0;
    *(uint8_t*)0x7fff00200456 = 0x0;
    *(uint8_t*)0x7fff00200455 = 0x0;
    *(uint8_t*)0x7fff00200454 = 0x0;
    *(uint8_t*)0x7fff00200453 = 0x0;
    *(uint8_t*)0x7fff00200452 = 0x0;
    *(uint8_t*)0x7fff00200451 = 0x0;
    *(uint128_t*)0x7fff00200450 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020046f = 0x0;
    *(uint8_t*)0x7fff0020046e = 0x0;
    *(uint8_t*)0x7fff0020046d = 0x0;
    *(uint8_t*)0x7fff0020046c = 0x0;
    *(uint8_t*)0x7fff0020046b = 0x0;
    *(uint8_t*)0x7fff0020046a = 0x0;
    *(uint8_t*)0x7fff00200469 = 0x0;
    *(uint8_t*)0x7fff00200468 = 0x0;
    *(uint8_t*)0x7fff00200467 = 0x0;
    *(uint8_t*)0x7fff00200466 = 0x0;
    *(uint8_t*)0x7fff00200465 = 0x0;
    *(uint8_t*)0x7fff00200464 = 0x0;
    *(uint8_t*)0x7fff00200463 = 0x0;
    *(uint8_t*)0x7fff00200462 = 0x0;
    *(uint8_t*)0x7fff00200461 = 0x0;
    *(uint128_t*)0x7fff00200460 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020047f = 0x0;
    *(uint8_t*)0x7fff0020047e = 0x0;
    *(uint8_t*)0x7fff0020047d = 0x0;
    *(uint8_t*)0x7fff0020047c = 0x0;
    *(uint8_t*)0x7fff0020047b = 0x0;
    *(uint8_t*)0x7fff0020047a = 0x0;
    *(uint8_t*)0x7fff00200479 = 0x0;
    *(uint8_t*)0x7fff00200478 = 0x0;
    *(uint8_t*)0x7fff00200477 = 0x0;
    *(uint8_t*)0x7fff00200476 = 0x0;
    *(uint8_t*)0x7fff00200475 = 0x0;
    *(uint8_t*)0x7fff00200474 = 0x0;
    *(uint8_t*)0x7fff00200473 = 0x0;
    *(uint8_t*)0x7fff00200472 = 0x0;
    *(uint8_t*)0x7fff00200471 = 0x0;
    *(uint128_t*)0x7fff00200470 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020048f = 0x0;
    *(uint8_t*)0x7fff0020048e = 0x0;
    *(uint8_t*)0x7fff0020048d = 0x0;
    *(uint8_t*)0x7fff0020048c = 0x0;
    *(uint8_t*)0x7fff0020048b = 0x0;
    *(uint8_t*)0x7fff0020048a = 0x0;
    *(uint8_t*)0x7fff00200489 = 0x0;
    *(uint8_t*)0x7fff00200488 = 0x0;
    *(uint8_t*)0x7fff00200487 = 0x0;
    *(uint8_t*)0x7fff00200486 = 0x0;
    *(uint8_t*)0x7fff00200485 = 0x0;
    *(uint8_t*)0x7fff00200484 = 0x0;
    *(uint8_t*)0x7fff00200483 = 0x0;
    *(uint8_t*)0x7fff00200482 = 0x0;
    *(uint8_t*)0x7fff00200481 = 0x0;
    *(uint128_t*)0x7fff00200480 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020049f = 0x0;
    *(uint8_t*)0x7fff0020049e = 0x0;
    *(uint8_t*)0x7fff0020049d = 0x0;
    *(uint8_t*)0x7fff0020049c = 0x0;
    *(uint8_t*)0x7fff0020049b = 0x0;
    *(uint8_t*)0x7fff0020049a = 0x0;
    *(uint8_t*)0x7fff00200499 = 0x0;
    *(uint8_t*)0x7fff00200498 = 0x0;
    *(uint8_t*)0x7fff00200497 = 0x0;
    *(uint8_t*)0x7fff00200496 = 0x0;
    *(uint8_t*)0x7fff00200495 = 0x0;
    *(uint8_t*)0x7fff00200494 = 0x0;
    *(uint8_t*)0x7fff00200493 = 0x0;
    *(uint8_t*)0x7fff00200492 = 0x0;
    *(uint8_t*)0x7fff00200491 = 0x0;
    *(uint128_t*)0x7fff00200490 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002004af = 0x0;
    *(uint8_t*)0x7fff002004ae = 0x0;
    *(uint8_t*)0x7fff002004ad = 0x0;
    *(uint8_t*)0x7fff002004ac = 0x0;
    *(uint8_t*)0x7fff002004ab = 0x0;
    *(uint8_t*)0x7fff002004aa = 0x0;
    *(uint8_t*)0x7fff002004a9 = 0x0;
    *(uint8_t*)0x7fff002004a8 = 0x0;
    *(uint8_t*)0x7fff002004a7 = 0x0;
    *(uint8_t*)0x7fff002004a6 = 0x0;
    *(uint8_t*)0x7fff002004a5 = 0x0;
    *(uint8_t*)0x7fff002004a4 = 0x0;
    *(uint8_t*)0x7fff002004a3 = 0x0;
    *(uint8_t*)0x7fff002004a2 = 0x0;
    *(uint8_t*)0x7fff002004a1 = 0x0;
    *(uint128_t*)0x7fff002004a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002004bf = 0x0;
    *(uint8_t*)0x7fff002004be = 0x0;
    *(uint8_t*)0x7fff002004bd = 0x0;
    *(uint8_t*)0x7fff002004bc = 0x0;
    *(uint8_t*)0x7fff002004bb = 0x0;
    *(uint8_t*)0x7fff002004ba = 0x0;
    *(uint8_t*)0x7fff002004b9 = 0x0;
    *(uint8_t*)0x7fff002004b8 = 0x0;
    *(uint8_t*)0x7fff002004b7 = 0x0;
    *(uint8_t*)0x7fff002004b6 = 0x0;
    *(uint8_t*)0x7fff002004b5 = 0x0;
    *(uint8_t*)0x7fff002004b4 = 0x0;
    *(uint8_t*)0x7fff002004b3 = 0x0;
    *(uint8_t*)0x7fff002004b2 = 0x0;
    *(uint8_t*)0x7fff002004b1 = 0x0;
    *(uint128_t*)0x7fff002004b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t366;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002004cf = 0x0;
    *(uint8_t*)0x7fff002004ce = 0x0;
    *(uint8_t*)0x7fff002004cd = 0x0;
    *(uint8_t*)0x7fff002004cc = 0x0;
    *(uint8_t*)0x7fff002004cb = 0x0;
    *(uint8_t*)0x7fff002004ca = 0x0;
    *(uint8_t*)0x7fff002004c9 = 0x0;
    *(uint8_t*)0x7fff002004c8 = 0x0;
    *(uint8_t*)0x7fff002004c7 = 0x0;
    *(uint8_t*)0x7fff002004c6 = 0x0;
    *(uint8_t*)0x7fff002004c5 = 0x0;
    *(uint8_t*)0x7fff002004c4 = 0x0;
    *(uint8_t*)0x7fff002004c3 = 0x0;
    *(uint8_t*)0x7fff002004c2 = 0x0;
    *(uint8_t*)0x7fff002004c1 = 0x0;
    *(uint128_t*)0x7fff002004c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002004df = 0x0;
    *(uint8_t*)0x7fff002004de = 0x0;
    *(uint8_t*)0x7fff002004dd = 0x0;
    *(uint8_t*)0x7fff002004dc = 0x0;
    *(uint8_t*)0x7fff002004db = 0x0;
    *(uint8_t*)0x7fff002004da = 0x0;
    *(uint8_t*)0x7fff002004d9 = 0x0;
    *(uint8_t*)0x7fff002004d8 = 0x0;
    *(uint8_t*)0x7fff002004d7 = 0x0;
    *(uint8_t*)0x7fff002004d6 = 0x0;
    *(uint8_t*)0x7fff002004d5 = 0x0;
    *(uint8_t*)0x7fff002004d4 = 0x0;
    *(uint8_t*)0x7fff002004d3 = 0x0;
    *(uint8_t*)0x7fff002004d2 = 0x0;
    *(uint8_t*)0x7fff002004d1 = 0x0;
    *(uint128_t*)0x7fff002004d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002004ef = 0x0;
    *(uint8_t*)0x7fff002004ee = 0x0;
    *(uint8_t*)0x7fff002004ed = 0x0;
    *(uint8_t*)0x7fff002004ec = 0x0;
    *(uint8_t*)0x7fff002004eb = 0x0;
    *(uint8_t*)0x7fff002004ea = 0x0;
    *(uint8_t*)0x7fff002004e9 = 0x0;
    *(uint8_t*)0x7fff002004e8 = 0x0;
    *(uint8_t*)0x7fff002004e7 = 0x0;
    *(uint8_t*)0x7fff002004e6 = 0x0;
    *(uint8_t*)0x7fff002004e5 = 0x0;
    *(uint8_t*)0x7fff002004e4 = 0x0;
    *(uint8_t*)0x7fff002004e3 = 0x0;
    *(uint8_t*)0x7fff002004e2 = 0x0;
    *(uint8_t*)0x7fff002004e1 = 0x0;
    *(uint128_t*)0x7fff002004e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002004ff = 0x0;
    *(uint8_t*)0x7fff002004fe = 0x0;
    *(uint8_t*)0x7fff002004fd = 0x0;
    *(uint8_t*)0x7fff002004fc = 0x0;
    *(uint8_t*)0x7fff002004fb = 0x0;
    *(uint8_t*)0x7fff002004fa = 0x0;
    *(uint8_t*)0x7fff002004f9 = 0x0;
    *(uint8_t*)0x7fff002004f8 = 0x0;
    *(uint8_t*)0x7fff002004f7 = 0x0;
    *(uint8_t*)0x7fff002004f6 = 0x0;
    *(uint8_t*)0x7fff002004f5 = 0x0;
    *(uint8_t*)0x7fff002004f4 = 0x0;
    *(uint8_t*)0x7fff002004f3 = 0x0;
    *(uint8_t*)0x7fff002004f2 = 0x0;
    *(uint8_t*)0x7fff002004f1 = 0x0;
    *(uint128_t*)0x7fff002004f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020050f = 0x0;
    *(uint8_t*)0x7fff0020050e = 0x0;
    *(uint8_t*)0x7fff0020050d = 0x0;
    *(uint8_t*)0x7fff0020050c = 0x0;
    *(uint8_t*)0x7fff0020050b = 0x0;
    *(uint8_t*)0x7fff0020050a = 0x0;
    *(uint8_t*)0x7fff00200509 = 0x0;
    *(uint8_t*)0x7fff00200508 = 0x0;
    *(uint8_t*)0x7fff00200507 = 0x0;
    *(uint8_t*)0x7fff00200506 = 0x0;
    *(uint8_t*)0x7fff00200505 = 0x0;
    *(uint8_t*)0x7fff00200504 = 0x0;
    *(uint8_t*)0x7fff00200503 = 0x0;
    *(uint8_t*)0x7fff00200502 = 0x0;
    *(uint8_t*)0x7fff00200501 = 0x0;
    *(uint128_t*)0x7fff00200500 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020051f = 0x0;
    *(uint8_t*)0x7fff0020051e = 0x0;
    *(uint8_t*)0x7fff0020051d = 0x0;
    *(uint8_t*)0x7fff0020051c = 0x0;
    *(uint8_t*)0x7fff0020051b = 0x0;
    *(uint8_t*)0x7fff0020051a = 0x0;
    *(uint8_t*)0x7fff00200519 = 0x0;
    *(uint8_t*)0x7fff00200518 = 0x0;
    *(uint8_t*)0x7fff00200517 = 0x0;
    *(uint8_t*)0x7fff00200516 = 0x0;
    *(uint8_t*)0x7fff00200515 = 0x0;
    *(uint8_t*)0x7fff00200514 = 0x0;
    *(uint8_t*)0x7fff00200513 = 0x0;
    *(uint8_t*)0x7fff00200512 = 0x0;
    *(uint8_t*)0x7fff00200511 = 0x0;
    *(uint128_t*)0x7fff00200510 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020052f = 0x0;
    *(uint8_t*)0x7fff0020052e = 0x0;
    *(uint8_t*)0x7fff0020052d = 0x0;
    *(uint8_t*)0x7fff0020052c = 0x0;
    *(uint8_t*)0x7fff0020052b = 0x0;
    *(uint8_t*)0x7fff0020052a = 0x0;
    *(uint8_t*)0x7fff00200529 = 0x0;
    *(uint8_t*)0x7fff00200528 = 0x0;
    *(uint8_t*)0x7fff00200527 = 0x0;
    *(uint8_t*)0x7fff00200526 = 0x0;
    *(uint8_t*)0x7fff00200525 = 0x0;
    *(uint8_t*)0x7fff00200524 = 0x0;
    *(uint8_t*)0x7fff00200523 = 0x0;
    *(uint8_t*)0x7fff00200522 = 0x0;
    *(uint8_t*)0x7fff00200521 = 0x0;
    *(uint128_t*)0x7fff00200520 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020053f = 0x0;
    *(uint8_t*)0x7fff0020053e = 0x0;
    *(uint8_t*)0x7fff0020053d = 0x0;
    *(uint8_t*)0x7fff0020053c = 0x0;
    *(uint8_t*)0x7fff0020053b = 0x0;
    *(uint8_t*)0x7fff0020053a = 0x0;
    *(uint8_t*)0x7fff00200539 = 0x0;
    *(uint8_t*)0x7fff00200538 = 0x0;
    *(uint8_t*)0x7fff00200537 = 0x0;
    *(uint8_t*)0x7fff00200536 = 0x0;
    *(uint8_t*)0x7fff00200535 = 0x0;
    *(uint8_t*)0x7fff00200534 = 0x0;
    *(uint8_t*)0x7fff00200533 = 0x0;
    *(uint8_t*)0x7fff00200532 = 0x0;
    *(uint8_t*)0x7fff00200531 = 0x0;
    *(uint128_t*)0x7fff00200530 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t368;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020054f = 0x0;
    *(uint8_t*)0x7fff0020054e = 0x0;
    *(uint8_t*)0x7fff0020054d = 0x0;
    *(uint8_t*)0x7fff0020054c = 0x0;
    *(uint8_t*)0x7fff0020054b = 0x0;
    *(uint8_t*)0x7fff0020054a = 0x0;
    *(uint8_t*)0x7fff00200549 = 0x0;
    *(uint8_t*)0x7fff00200548 = 0x0;
    *(uint8_t*)0x7fff00200547 = 0x0;
    *(uint8_t*)0x7fff00200546 = 0x0;
    *(uint8_t*)0x7fff00200545 = 0x0;
    *(uint8_t*)0x7fff00200544 = 0x0;
    *(uint8_t*)0x7fff00200543 = 0x0;
    *(uint8_t*)0x7fff00200542 = 0x0;
    *(uint8_t*)0x7fff00200541 = 0x0;
    *(uint128_t*)0x7fff00200540 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020055f = 0x0;
    *(uint8_t*)0x7fff0020055e = 0x0;
    *(uint8_t*)0x7fff0020055d = 0x0;
    *(uint8_t*)0x7fff0020055c = 0x0;
    *(uint8_t*)0x7fff0020055b = 0x0;
    *(uint8_t*)0x7fff0020055a = 0x0;
    *(uint8_t*)0x7fff00200559 = 0x0;
    *(uint8_t*)0x7fff00200558 = 0x0;
    *(uint8_t*)0x7fff00200557 = 0x0;
    *(uint8_t*)0x7fff00200556 = 0x0;
    *(uint8_t*)0x7fff00200555 = 0x0;
    *(uint8_t*)0x7fff00200554 = 0x0;
    *(uint8_t*)0x7fff00200553 = 0x0;
    *(uint8_t*)0x7fff00200552 = 0x0;
    *(uint8_t*)0x7fff00200551 = 0x0;
    *(uint128_t*)0x7fff00200550 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020056f = 0x0;
    *(uint8_t*)0x7fff0020056e = 0x0;
    *(uint8_t*)0x7fff0020056d = 0x0;
    *(uint8_t*)0x7fff0020056c = 0x0;
    *(uint8_t*)0x7fff0020056b = 0x0;
    *(uint8_t*)0x7fff0020056a = 0x0;
    *(uint8_t*)0x7fff00200569 = 0x0;
    *(uint8_t*)0x7fff00200568 = 0x0;
    *(uint8_t*)0x7fff00200567 = 0x0;
    *(uint8_t*)0x7fff00200566 = 0x0;
    *(uint8_t*)0x7fff00200565 = 0x0;
    *(uint8_t*)0x7fff00200564 = 0x0;
    *(uint8_t*)0x7fff00200563 = 0x0;
    *(uint8_t*)0x7fff00200562 = 0x0;
    *(uint8_t*)0x7fff00200561 = 0x0;
    *(uint128_t*)0x7fff00200560 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020057f = 0x0;
    *(uint8_t*)0x7fff0020057e = 0x0;
    *(uint8_t*)0x7fff0020057d = 0x0;
    *(uint8_t*)0x7fff0020057c = 0x0;
    *(uint8_t*)0x7fff0020057b = 0x0;
    *(uint8_t*)0x7fff0020057a = 0x0;
    *(uint8_t*)0x7fff00200579 = 0x0;
    *(uint8_t*)0x7fff00200578 = 0x0;
    *(uint8_t*)0x7fff00200577 = 0x0;
    *(uint8_t*)0x7fff00200576 = 0x0;
    *(uint8_t*)0x7fff00200575 = 0x0;
    *(uint8_t*)0x7fff00200574 = 0x0;
    *(uint8_t*)0x7fff00200573 = 0x0;
    *(uint8_t*)0x7fff00200572 = 0x0;
    *(uint8_t*)0x7fff00200571 = 0x0;
    *(uint128_t*)0x7fff00200570 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020058f = 0x0;
    *(uint8_t*)0x7fff0020058e = 0x0;
    *(uint8_t*)0x7fff0020058d = 0x0;
    *(uint8_t*)0x7fff0020058c = 0x0;
    *(uint8_t*)0x7fff0020058b = 0x0;
    *(uint8_t*)0x7fff0020058a = 0x0;
    *(uint8_t*)0x7fff00200589 = 0x0;
    *(uint8_t*)0x7fff00200588 = 0x0;
    *(uint8_t*)0x7fff00200587 = 0x0;
    *(uint8_t*)0x7fff00200586 = 0x0;
    *(uint8_t*)0x7fff00200585 = 0x0;
    *(uint8_t*)0x7fff00200584 = 0x0;
    *(uint8_t*)0x7fff00200583 = 0x0;
    *(uint8_t*)0x7fff00200582 = 0x0;
    *(uint8_t*)0x7fff00200581 = 0x0;
    *(uint128_t*)0x7fff00200580 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020059f = 0x0;
    *(uint8_t*)0x7fff0020059e = 0x0;
    *(uint8_t*)0x7fff0020059d = 0x0;
    *(uint8_t*)0x7fff0020059c = 0x0;
    *(uint8_t*)0x7fff0020059b = 0x0;
    *(uint8_t*)0x7fff0020059a = 0x0;
    *(uint8_t*)0x7fff00200599 = 0x0;
    *(uint8_t*)0x7fff00200598 = 0x0;
    *(uint8_t*)0x7fff00200597 = 0x0;
    *(uint8_t*)0x7fff00200596 = 0x0;
    *(uint8_t*)0x7fff00200595 = 0x0;
    *(uint8_t*)0x7fff00200594 = 0x0;
    *(uint8_t*)0x7fff00200593 = 0x0;
    *(uint8_t*)0x7fff00200592 = 0x0;
    *(uint8_t*)0x7fff00200591 = 0x0;
    *(uint128_t*)0x7fff00200590 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002005af = 0x0;
    *(uint8_t*)0x7fff002005ae = 0x0;
    *(uint8_t*)0x7fff002005ad = 0x0;
    *(uint8_t*)0x7fff002005ac = 0x0;
    *(uint8_t*)0x7fff002005ab = 0x0;
    *(uint8_t*)0x7fff002005aa = 0x0;
    *(uint8_t*)0x7fff002005a9 = 0x0;
    *(uint8_t*)0x7fff002005a8 = 0x0;
    *(uint8_t*)0x7fff002005a7 = 0x0;
    *(uint8_t*)0x7fff002005a6 = 0x0;
    *(uint8_t*)0x7fff002005a5 = 0x0;
    *(uint8_t*)0x7fff002005a4 = 0x0;
    *(uint8_t*)0x7fff002005a3 = 0x0;
    *(uint8_t*)0x7fff002005a2 = 0x0;
    *(uint8_t*)0x7fff002005a1 = 0x0;
    *(uint128_t*)0x7fff002005a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002005bf = 0x0;
    *(uint8_t*)0x7fff002005be = 0x0;
    *(uint8_t*)0x7fff002005bd = 0x0;
    *(uint8_t*)0x7fff002005bc = 0x0;
    *(uint8_t*)0x7fff002005bb = 0x0;
    *(uint8_t*)0x7fff002005ba = 0x0;
    *(uint8_t*)0x7fff002005b9 = 0x0;
    *(uint8_t*)0x7fff002005b8 = 0x0;
    *(uint8_t*)0x7fff002005b7 = 0x0;
    *(uint8_t*)0x7fff002005b6 = 0x0;
    *(uint8_t*)0x7fff002005b5 = 0x0;
    *(uint8_t*)0x7fff002005b4 = 0x0;
    *(uint8_t*)0x7fff002005b3 = 0x0;
    *(uint8_t*)0x7fff002005b2 = 0x0;
    *(uint8_t*)0x7fff002005b1 = 0x0;
    *(uint128_t*)0x7fff002005b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t370;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002005cf = 0x0;
    *(uint8_t*)0x7fff002005ce = 0x0;
    *(uint8_t*)0x7fff002005cd = 0x0;
    *(uint8_t*)0x7fff002005cc = 0x0;
    *(uint8_t*)0x7fff002005cb = 0x0;
    *(uint8_t*)0x7fff002005ca = 0x0;
    *(uint8_t*)0x7fff002005c9 = 0x0;
    *(uint8_t*)0x7fff002005c8 = 0x0;
    *(uint8_t*)0x7fff002005c7 = 0x0;
    *(uint8_t*)0x7fff002005c6 = 0x0;
    *(uint8_t*)0x7fff002005c5 = 0x0;
    *(uint8_t*)0x7fff002005c4 = 0x0;
    *(uint8_t*)0x7fff002005c3 = 0x0;
    *(uint8_t*)0x7fff002005c2 = 0x0;
    *(uint8_t*)0x7fff002005c1 = 0x0;
    *(uint128_t*)0x7fff002005c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002005df = 0x0;
    *(uint8_t*)0x7fff002005de = 0x0;
    *(uint8_t*)0x7fff002005dd = 0x0;
    *(uint8_t*)0x7fff002005dc = 0x0;
    *(uint8_t*)0x7fff002005db = 0x0;
    *(uint8_t*)0x7fff002005da = 0x0;
    *(uint8_t*)0x7fff002005d9 = 0x0;
    *(uint8_t*)0x7fff002005d8 = 0x0;
    *(uint8_t*)0x7fff002005d7 = 0x0;
    *(uint8_t*)0x7fff002005d6 = 0x0;
    *(uint8_t*)0x7fff002005d5 = 0x0;
    *(uint8_t*)0x7fff002005d4 = 0x0;
    *(uint8_t*)0x7fff002005d3 = 0x0;
    *(uint8_t*)0x7fff002005d2 = 0x0;
    *(uint8_t*)0x7fff002005d1 = 0x0;
    *(uint128_t*)0x7fff002005d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002005ef = 0x0;
    *(uint8_t*)0x7fff002005ee = 0x0;
    *(uint8_t*)0x7fff002005ed = 0x0;
    *(uint8_t*)0x7fff002005ec = 0x0;
    *(uint8_t*)0x7fff002005eb = 0x0;
    *(uint8_t*)0x7fff002005ea = 0x0;
    *(uint8_t*)0x7fff002005e9 = 0x0;
    *(uint8_t*)0x7fff002005e8 = 0x0;
    *(uint8_t*)0x7fff002005e7 = 0x0;
    *(uint8_t*)0x7fff002005e6 = 0x0;
    *(uint8_t*)0x7fff002005e5 = 0x0;
    *(uint8_t*)0x7fff002005e4 = 0x0;
    *(uint8_t*)0x7fff002005e3 = 0x0;
    *(uint8_t*)0x7fff002005e2 = 0x0;
    *(uint8_t*)0x7fff002005e1 = 0x0;
    *(uint128_t*)0x7fff002005e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002005ff = 0x0;
    *(uint8_t*)0x7fff002005fe = 0x0;
    *(uint8_t*)0x7fff002005fd = 0x0;
    *(uint8_t*)0x7fff002005fc = 0x0;
    *(uint8_t*)0x7fff002005fb = 0x0;
    *(uint8_t*)0x7fff002005fa = 0x0;
    *(uint8_t*)0x7fff002005f9 = 0x0;
    *(uint8_t*)0x7fff002005f8 = 0x0;
    *(uint8_t*)0x7fff002005f7 = 0x0;
    *(uint8_t*)0x7fff002005f6 = 0x0;
    *(uint8_t*)0x7fff002005f5 = 0x0;
    *(uint8_t*)0x7fff002005f4 = 0x0;
    *(uint8_t*)0x7fff002005f3 = 0x0;
    *(uint8_t*)0x7fff002005f2 = 0x0;
    *(uint8_t*)0x7fff002005f1 = 0x0;
    *(uint128_t*)0x7fff002005f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020060f = 0x0;
    *(uint8_t*)0x7fff0020060e = 0x0;
    *(uint8_t*)0x7fff0020060d = 0x0;
    *(uint8_t*)0x7fff0020060c = 0x0;
    *(uint8_t*)0x7fff0020060b = 0x0;
    *(uint8_t*)0x7fff0020060a = 0x0;
    *(uint8_t*)0x7fff00200609 = 0x0;
    *(uint8_t*)0x7fff00200608 = 0x0;
    *(uint8_t*)0x7fff00200607 = 0x0;
    *(uint8_t*)0x7fff00200606 = 0x0;
    *(uint8_t*)0x7fff00200605 = 0x0;
    *(uint8_t*)0x7fff00200604 = 0x0;
    *(uint8_t*)0x7fff00200603 = 0x0;
    *(uint8_t*)0x7fff00200602 = 0x0;
    *(uint8_t*)0x7fff00200601 = 0x0;
    *(uint128_t*)0x7fff00200600 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020061f = 0x0;
    *(uint8_t*)0x7fff0020061e = 0x0;
    *(uint8_t*)0x7fff0020061d = 0x0;
    *(uint8_t*)0x7fff0020061c = 0x0;
    *(uint8_t*)0x7fff0020061b = 0x0;
    *(uint8_t*)0x7fff0020061a = 0x0;
    *(uint8_t*)0x7fff00200619 = 0x0;
    *(uint8_t*)0x7fff00200618 = 0x0;
    *(uint8_t*)0x7fff00200617 = 0x0;
    *(uint8_t*)0x7fff00200616 = 0x0;
    *(uint8_t*)0x7fff00200615 = 0x0;
    *(uint8_t*)0x7fff00200614 = 0x0;
    *(uint8_t*)0x7fff00200613 = 0x0;
    *(uint8_t*)0x7fff00200612 = 0x0;
    *(uint8_t*)0x7fff00200611 = 0x0;
    *(uint128_t*)0x7fff00200610 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020062f = 0x0;
    *(uint8_t*)0x7fff0020062e = 0x0;
    *(uint8_t*)0x7fff0020062d = 0x0;
    *(uint8_t*)0x7fff0020062c = 0x0;
    *(uint8_t*)0x7fff0020062b = 0x0;
    *(uint8_t*)0x7fff0020062a = 0x0;
    *(uint8_t*)0x7fff00200629 = 0x0;
    *(uint8_t*)0x7fff00200628 = 0x0;
    *(uint8_t*)0x7fff00200627 = 0x0;
    *(uint8_t*)0x7fff00200626 = 0x0;
    *(uint8_t*)0x7fff00200625 = 0x0;
    *(uint8_t*)0x7fff00200624 = 0x0;
    *(uint8_t*)0x7fff00200623 = 0x0;
    *(uint8_t*)0x7fff00200622 = 0x0;
    *(uint8_t*)0x7fff00200621 = 0x0;
    *(uint128_t*)0x7fff00200620 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020063f = 0x0;
    *(uint8_t*)0x7fff0020063e = 0x0;
    *(uint8_t*)0x7fff0020063d = 0x0;
    *(uint8_t*)0x7fff0020063c = 0x0;
    *(uint8_t*)0x7fff0020063b = 0x0;
    *(uint8_t*)0x7fff0020063a = 0x0;
    *(uint8_t*)0x7fff00200639 = 0x0;
    *(uint8_t*)0x7fff00200638 = 0x0;
    *(uint8_t*)0x7fff00200637 = 0x0;
    *(uint8_t*)0x7fff00200636 = 0x0;
    *(uint8_t*)0x7fff00200635 = 0x0;
    *(uint8_t*)0x7fff00200634 = 0x0;
    *(uint8_t*)0x7fff00200633 = 0x0;
    *(uint8_t*)0x7fff00200632 = 0x0;
    *(uint8_t*)0x7fff00200631 = 0x0;
    *(uint128_t*)0x7fff00200630 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t372;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020064f = 0x0;
    *(uint8_t*)0x7fff0020064e = 0x0;
    *(uint8_t*)0x7fff0020064d = 0x0;
    *(uint8_t*)0x7fff0020064c = 0x0;
    *(uint8_t*)0x7fff0020064b = 0x0;
    *(uint8_t*)0x7fff0020064a = 0x0;
    *(uint8_t*)0x7fff00200649 = 0x0;
    *(uint8_t*)0x7fff00200648 = 0x0;
    *(uint8_t*)0x7fff00200647 = 0x0;
    *(uint8_t*)0x7fff00200646 = 0x0;
    *(uint8_t*)0x7fff00200645 = 0x0;
    *(uint8_t*)0x7fff00200644 = 0x0;
    *(uint8_t*)0x7fff00200643 = 0x0;
    *(uint8_t*)0x7fff00200642 = 0x0;
    *(uint8_t*)0x7fff00200641 = 0x0;
    *(uint128_t*)0x7fff00200640 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020065f = 0x0;
    *(uint8_t*)0x7fff0020065e = 0x0;
    *(uint8_t*)0x7fff0020065d = 0x0;
    *(uint8_t*)0x7fff0020065c = 0x0;
    *(uint8_t*)0x7fff0020065b = 0x0;
    *(uint8_t*)0x7fff0020065a = 0x0;
    *(uint8_t*)0x7fff00200659 = 0x0;
    *(uint8_t*)0x7fff00200658 = 0x0;
    *(uint8_t*)0x7fff00200657 = 0x0;
    *(uint8_t*)0x7fff00200656 = 0x0;
    *(uint8_t*)0x7fff00200655 = 0x0;
    *(uint8_t*)0x7fff00200654 = 0x0;
    *(uint8_t*)0x7fff00200653 = 0x0;
    *(uint8_t*)0x7fff00200652 = 0x0;
    *(uint8_t*)0x7fff00200651 = 0x0;
    *(uint128_t*)0x7fff00200650 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020066f = 0x0;
    *(uint8_t*)0x7fff0020066e = 0x0;
    *(uint8_t*)0x7fff0020066d = 0x0;
    *(uint8_t*)0x7fff0020066c = 0x0;
    *(uint8_t*)0x7fff0020066b = 0x0;
    *(uint8_t*)0x7fff0020066a = 0x0;
    *(uint8_t*)0x7fff00200669 = 0x0;
    *(uint8_t*)0x7fff00200668 = 0x0;
    *(uint8_t*)0x7fff00200667 = 0x0;
    *(uint8_t*)0x7fff00200666 = 0x0;
    *(uint8_t*)0x7fff00200665 = 0x0;
    *(uint8_t*)0x7fff00200664 = 0x0;
    *(uint8_t*)0x7fff00200663 = 0x0;
    *(uint8_t*)0x7fff00200662 = 0x0;
    *(uint8_t*)0x7fff00200661 = 0x0;
    *(uint128_t*)0x7fff00200660 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020067f = 0x0;
    *(uint8_t*)0x7fff0020067e = 0x0;
    *(uint8_t*)0x7fff0020067d = 0x0;
    *(uint8_t*)0x7fff0020067c = 0x0;
    *(uint8_t*)0x7fff0020067b = 0x0;
    *(uint8_t*)0x7fff0020067a = 0x0;
    *(uint8_t*)0x7fff00200679 = 0x0;
    *(uint8_t*)0x7fff00200678 = 0x0;
    *(uint8_t*)0x7fff00200677 = 0x0;
    *(uint8_t*)0x7fff00200676 = 0x0;
    *(uint8_t*)0x7fff00200675 = 0x0;
    *(uint8_t*)0x7fff00200674 = 0x0;
    *(uint8_t*)0x7fff00200673 = 0x0;
    *(uint8_t*)0x7fff00200672 = 0x0;
    *(uint8_t*)0x7fff00200671 = 0x0;
    *(uint128_t*)0x7fff00200670 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020068f = 0x0;
    *(uint8_t*)0x7fff0020068e = 0x0;
    *(uint8_t*)0x7fff0020068d = 0x0;
    *(uint8_t*)0x7fff0020068c = 0x0;
    *(uint8_t*)0x7fff0020068b = 0x0;
    *(uint8_t*)0x7fff0020068a = 0x0;
    *(uint8_t*)0x7fff00200689 = 0x0;
    *(uint8_t*)0x7fff00200688 = 0x0;
    *(uint8_t*)0x7fff00200687 = 0x0;
    *(uint8_t*)0x7fff00200686 = 0x0;
    *(uint8_t*)0x7fff00200685 = 0x0;
    *(uint8_t*)0x7fff00200684 = 0x0;
    *(uint8_t*)0x7fff00200683 = 0x0;
    *(uint8_t*)0x7fff00200682 = 0x0;
    *(uint8_t*)0x7fff00200681 = 0x0;
    *(uint128_t*)0x7fff00200680 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020069f = 0x0;
    *(uint8_t*)0x7fff0020069e = 0x0;
    *(uint8_t*)0x7fff0020069d = 0x0;
    *(uint8_t*)0x7fff0020069c = 0x0;
    *(uint8_t*)0x7fff0020069b = 0x0;
    *(uint8_t*)0x7fff0020069a = 0x0;
    *(uint8_t*)0x7fff00200699 = 0x0;
    *(uint8_t*)0x7fff00200698 = 0x0;
    *(uint8_t*)0x7fff00200697 = 0x0;
    *(uint8_t*)0x7fff00200696 = 0x0;
    *(uint8_t*)0x7fff00200695 = 0x0;
    *(uint8_t*)0x7fff00200694 = 0x0;
    *(uint8_t*)0x7fff00200693 = 0x0;
    *(uint8_t*)0x7fff00200692 = 0x0;
    *(uint8_t*)0x7fff00200691 = 0x0;
    *(uint128_t*)0x7fff00200690 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002006af = 0x0;
    *(uint8_t*)0x7fff002006ae = 0x0;
    *(uint8_t*)0x7fff002006ad = 0x0;
    *(uint8_t*)0x7fff002006ac = 0x0;
    *(uint8_t*)0x7fff002006ab = 0x0;
    *(uint8_t*)0x7fff002006aa = 0x0;
    *(uint8_t*)0x7fff002006a9 = 0x0;
    *(uint8_t*)0x7fff002006a8 = 0x0;
    *(uint8_t*)0x7fff002006a7 = 0x0;
    *(uint8_t*)0x7fff002006a6 = 0x0;
    *(uint8_t*)0x7fff002006a5 = 0x0;
    *(uint8_t*)0x7fff002006a4 = 0x0;
    *(uint8_t*)0x7fff002006a3 = 0x0;
    *(uint8_t*)0x7fff002006a2 = 0x0;
    *(uint8_t*)0x7fff002006a1 = 0x0;
    *(uint128_t*)0x7fff002006a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002006bf = 0x0;
    *(uint8_t*)0x7fff002006be = 0x0;
    *(uint8_t*)0x7fff002006bd = 0x0;
    *(uint8_t*)0x7fff002006bc = 0x0;
    *(uint8_t*)0x7fff002006bb = 0x0;
    *(uint8_t*)0x7fff002006ba = 0x0;
    *(uint8_t*)0x7fff002006b9 = 0x0;
    *(uint8_t*)0x7fff002006b8 = 0x0;
    *(uint8_t*)0x7fff002006b7 = 0x0;
    *(uint8_t*)0x7fff002006b6 = 0x0;
    *(uint8_t*)0x7fff002006b5 = 0x0;
    *(uint8_t*)0x7fff002006b4 = 0x0;
    *(uint8_t*)0x7fff002006b3 = 0x0;
    *(uint8_t*)0x7fff002006b2 = 0x0;
    *(uint8_t*)0x7fff002006b1 = 0x0;
    *(uint128_t*)0x7fff002006b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t374;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002006cf = 0x0;
    *(uint8_t*)0x7fff002006ce = 0x0;
    *(uint8_t*)0x7fff002006cd = 0x0;
    *(uint8_t*)0x7fff002006cc = 0x0;
    *(uint8_t*)0x7fff002006cb = 0x0;
    *(uint8_t*)0x7fff002006ca = 0x0;
    *(uint8_t*)0x7fff002006c9 = 0x0;
    *(uint8_t*)0x7fff002006c8 = 0x0;
    *(uint8_t*)0x7fff002006c7 = 0x0;
    *(uint8_t*)0x7fff002006c6 = 0x0;
    *(uint8_t*)0x7fff002006c5 = 0x0;
    *(uint8_t*)0x7fff002006c4 = 0x0;
    *(uint8_t*)0x7fff002006c3 = 0x0;
    *(uint8_t*)0x7fff002006c2 = 0x0;
    *(uint8_t*)0x7fff002006c1 = 0x0;
    *(uint128_t*)0x7fff002006c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002006df = 0x0;
    *(uint8_t*)0x7fff002006de = 0x0;
    *(uint8_t*)0x7fff002006dd = 0x0;
    *(uint8_t*)0x7fff002006dc = 0x0;
    *(uint8_t*)0x7fff002006db = 0x0;
    *(uint8_t*)0x7fff002006da = 0x0;
    *(uint8_t*)0x7fff002006d9 = 0x0;
    *(uint8_t*)0x7fff002006d8 = 0x0;
    *(uint8_t*)0x7fff002006d7 = 0x0;
    *(uint8_t*)0x7fff002006d6 = 0x0;
    *(uint8_t*)0x7fff002006d5 = 0x0;
    *(uint8_t*)0x7fff002006d4 = 0x0;
    *(uint8_t*)0x7fff002006d3 = 0x0;
    *(uint8_t*)0x7fff002006d2 = 0x0;
    *(uint8_t*)0x7fff002006d1 = 0x0;
    *(uint128_t*)0x7fff002006d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002006ef = 0x0;
    *(uint8_t*)0x7fff002006ee = 0x0;
    *(uint8_t*)0x7fff002006ed = 0x0;
    *(uint8_t*)0x7fff002006ec = 0x0;
    *(uint8_t*)0x7fff002006eb = 0x0;
    *(uint8_t*)0x7fff002006ea = 0x0;
    *(uint8_t*)0x7fff002006e9 = 0x0;
    *(uint8_t*)0x7fff002006e8 = 0x0;
    *(uint8_t*)0x7fff002006e7 = 0x0;
    *(uint8_t*)0x7fff002006e6 = 0x0;
    *(uint8_t*)0x7fff002006e5 = 0x0;
    *(uint8_t*)0x7fff002006e4 = 0x0;
    *(uint8_t*)0x7fff002006e3 = 0x0;
    *(uint8_t*)0x7fff002006e2 = 0x0;
    *(uint8_t*)0x7fff002006e1 = 0x0;
    *(uint128_t*)0x7fff002006e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002006ff = 0x0;
    *(uint8_t*)0x7fff002006fe = 0x0;
    *(uint8_t*)0x7fff002006fd = 0x0;
    *(uint8_t*)0x7fff002006fc = 0x0;
    *(uint8_t*)0x7fff002006fb = 0x0;
    *(uint8_t*)0x7fff002006fa = 0x0;
    *(uint8_t*)0x7fff002006f9 = 0x0;
    *(uint8_t*)0x7fff002006f8 = 0x0;
    *(uint8_t*)0x7fff002006f7 = 0x0;
    *(uint8_t*)0x7fff002006f6 = 0x0;
    *(uint8_t*)0x7fff002006f5 = 0x0;
    *(uint8_t*)0x7fff002006f4 = 0x0;
    *(uint8_t*)0x7fff002006f3 = 0x0;
    *(uint8_t*)0x7fff002006f2 = 0x0;
    *(uint8_t*)0x7fff002006f1 = 0x0;
    *(uint128_t*)0x7fff002006f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020070f = 0x0;
    *(uint8_t*)0x7fff0020070e = 0x0;
    *(uint8_t*)0x7fff0020070d = 0x0;
    *(uint8_t*)0x7fff0020070c = 0x0;
    *(uint8_t*)0x7fff0020070b = 0x0;
    *(uint8_t*)0x7fff0020070a = 0x0;
    *(uint8_t*)0x7fff00200709 = 0x0;
    *(uint8_t*)0x7fff00200708 = 0x0;
    *(uint8_t*)0x7fff00200707 = 0x0;
    *(uint8_t*)0x7fff00200706 = 0x0;
    *(uint8_t*)0x7fff00200705 = 0x0;
    *(uint8_t*)0x7fff00200704 = 0x0;
    *(uint8_t*)0x7fff00200703 = 0x0;
    *(uint8_t*)0x7fff00200702 = 0x0;
    *(uint8_t*)0x7fff00200701 = 0x0;
    *(uint128_t*)0x7fff00200700 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020071f = 0x0;
    *(uint8_t*)0x7fff0020071e = 0x0;
    *(uint8_t*)0x7fff0020071d = 0x0;
    *(uint8_t*)0x7fff0020071c = 0x0;
    *(uint8_t*)0x7fff0020071b = 0x0;
    *(uint8_t*)0x7fff0020071a = 0x0;
    *(uint8_t*)0x7fff00200719 = 0x0;
    *(uint8_t*)0x7fff00200718 = 0x0;
    *(uint8_t*)0x7fff00200717 = 0x0;
    *(uint8_t*)0x7fff00200716 = 0x0;
    *(uint8_t*)0x7fff00200715 = 0x0;
    *(uint8_t*)0x7fff00200714 = 0x0;
    *(uint8_t*)0x7fff00200713 = 0x0;
    *(uint8_t*)0x7fff00200712 = 0x0;
    *(uint8_t*)0x7fff00200711 = 0x0;
    *(uint128_t*)0x7fff00200710 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020072f = 0x0;
    *(uint8_t*)0x7fff0020072e = 0x0;
    *(uint8_t*)0x7fff0020072d = 0x0;
    *(uint8_t*)0x7fff0020072c = 0x0;
    *(uint8_t*)0x7fff0020072b = 0x0;
    *(uint8_t*)0x7fff0020072a = 0x0;
    *(uint8_t*)0x7fff00200729 = 0x0;
    *(uint8_t*)0x7fff00200728 = 0x0;
    *(uint8_t*)0x7fff00200727 = 0x0;
    *(uint8_t*)0x7fff00200726 = 0x0;
    *(uint8_t*)0x7fff00200725 = 0x0;
    *(uint8_t*)0x7fff00200724 = 0x0;
    *(uint8_t*)0x7fff00200723 = 0x0;
    *(uint8_t*)0x7fff00200722 = 0x0;
    *(uint8_t*)0x7fff00200721 = 0x0;
    *(uint128_t*)0x7fff00200720 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020073f = 0x0;
    *(uint8_t*)0x7fff0020073e = 0x0;
    *(uint8_t*)0x7fff0020073d = 0x0;
    *(uint8_t*)0x7fff0020073c = 0x0;
    *(uint8_t*)0x7fff0020073b = 0x0;
    *(uint8_t*)0x7fff0020073a = 0x0;
    *(uint8_t*)0x7fff00200739 = 0x0;
    *(uint8_t*)0x7fff00200738 = 0x0;
    *(uint8_t*)0x7fff00200737 = 0x0;
    *(uint8_t*)0x7fff00200736 = 0x0;
    *(uint8_t*)0x7fff00200735 = 0x0;
    *(uint8_t*)0x7fff00200734 = 0x0;
    *(uint8_t*)0x7fff00200733 = 0x0;
    *(uint8_t*)0x7fff00200732 = 0x0;
    *(uint8_t*)0x7fff00200731 = 0x0;
    *(uint128_t*)0x7fff00200730 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t376;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020074f = 0x0;
    *(uint8_t*)0x7fff0020074e = 0x0;
    *(uint8_t*)0x7fff0020074d = 0x0;
    *(uint8_t*)0x7fff0020074c = 0x0;
    *(uint8_t*)0x7fff0020074b = 0x0;
    *(uint8_t*)0x7fff0020074a = 0x0;
    *(uint8_t*)0x7fff00200749 = 0x0;
    *(uint8_t*)0x7fff00200748 = 0x0;
    *(uint8_t*)0x7fff00200747 = 0x0;
    *(uint8_t*)0x7fff00200746 = 0x0;
    *(uint8_t*)0x7fff00200745 = 0x0;
    *(uint8_t*)0x7fff00200744 = 0x0;
    *(uint8_t*)0x7fff00200743 = 0x0;
    *(uint8_t*)0x7fff00200742 = 0x0;
    *(uint8_t*)0x7fff00200741 = 0x0;
    *(uint128_t*)0x7fff00200740 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020075f = 0x0;
    *(uint8_t*)0x7fff0020075e = 0x0;
    *(uint8_t*)0x7fff0020075d = 0x0;
    *(uint8_t*)0x7fff0020075c = 0x0;
    *(uint8_t*)0x7fff0020075b = 0x0;
    *(uint8_t*)0x7fff0020075a = 0x0;
    *(uint8_t*)0x7fff00200759 = 0x0;
    *(uint8_t*)0x7fff00200758 = 0x0;
    *(uint8_t*)0x7fff00200757 = 0x0;
    *(uint8_t*)0x7fff00200756 = 0x0;
    *(uint8_t*)0x7fff00200755 = 0x0;
    *(uint8_t*)0x7fff00200754 = 0x0;
    *(uint8_t*)0x7fff00200753 = 0x0;
    *(uint8_t*)0x7fff00200752 = 0x0;
    *(uint8_t*)0x7fff00200751 = 0x0;
    *(uint128_t*)0x7fff00200750 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020076f = 0x0;
    *(uint8_t*)0x7fff0020076e = 0x0;
    *(uint8_t*)0x7fff0020076d = 0x0;
    *(uint8_t*)0x7fff0020076c = 0x0;
    *(uint8_t*)0x7fff0020076b = 0x0;
    *(uint8_t*)0x7fff0020076a = 0x0;
    *(uint8_t*)0x7fff00200769 = 0x0;
    *(uint8_t*)0x7fff00200768 = 0x0;
    *(uint8_t*)0x7fff00200767 = 0x0;
    *(uint8_t*)0x7fff00200766 = 0x0;
    *(uint8_t*)0x7fff00200765 = 0x0;
    *(uint8_t*)0x7fff00200764 = 0x0;
    *(uint8_t*)0x7fff00200763 = 0x0;
    *(uint8_t*)0x7fff00200762 = 0x0;
    *(uint8_t*)0x7fff00200761 = 0x0;
    *(uint128_t*)0x7fff00200760 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020077f = 0x0;
    *(uint8_t*)0x7fff0020077e = 0x0;
    *(uint8_t*)0x7fff0020077d = 0x0;
    *(uint8_t*)0x7fff0020077c = 0x0;
    *(uint8_t*)0x7fff0020077b = 0x0;
    *(uint8_t*)0x7fff0020077a = 0x0;
    *(uint8_t*)0x7fff00200779 = 0x0;
    *(uint8_t*)0x7fff00200778 = 0x0;
    *(uint8_t*)0x7fff00200777 = 0x0;
    *(uint8_t*)0x7fff00200776 = 0x0;
    *(uint8_t*)0x7fff00200775 = 0x0;
    *(uint8_t*)0x7fff00200774 = 0x0;
    *(uint8_t*)0x7fff00200773 = 0x0;
    *(uint8_t*)0x7fff00200772 = 0x0;
    *(uint8_t*)0x7fff00200771 = 0x0;
    *(uint128_t*)0x7fff00200770 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020078f = 0x0;
    *(uint8_t*)0x7fff0020078e = 0x0;
    *(uint8_t*)0x7fff0020078d = 0x0;
    *(uint8_t*)0x7fff0020078c = 0x0;
    *(uint8_t*)0x7fff0020078b = 0x0;
    *(uint8_t*)0x7fff0020078a = 0x0;
    *(uint8_t*)0x7fff00200789 = 0x0;
    *(uint8_t*)0x7fff00200788 = 0x0;
    *(uint8_t*)0x7fff00200787 = 0x0;
    *(uint8_t*)0x7fff00200786 = 0x0;
    *(uint8_t*)0x7fff00200785 = 0x0;
    *(uint8_t*)0x7fff00200784 = 0x0;
    *(uint8_t*)0x7fff00200783 = 0x0;
    *(uint8_t*)0x7fff00200782 = 0x0;
    *(uint8_t*)0x7fff00200781 = 0x0;
    *(uint128_t*)0x7fff00200780 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020079f = 0x0;
    *(uint8_t*)0x7fff0020079e = 0x0;
    *(uint8_t*)0x7fff0020079d = 0x0;
    *(uint8_t*)0x7fff0020079c = 0x0;
    *(uint8_t*)0x7fff0020079b = 0x0;
    *(uint8_t*)0x7fff0020079a = 0x0;
    *(uint8_t*)0x7fff00200799 = 0x0;
    *(uint8_t*)0x7fff00200798 = 0x0;
    *(uint8_t*)0x7fff00200797 = 0x0;
    *(uint8_t*)0x7fff00200796 = 0x0;
    *(uint8_t*)0x7fff00200795 = 0x0;
    *(uint8_t*)0x7fff00200794 = 0x0;
    *(uint8_t*)0x7fff00200793 = 0x0;
    *(uint8_t*)0x7fff00200792 = 0x0;
    *(uint8_t*)0x7fff00200791 = 0x0;
    *(uint128_t*)0x7fff00200790 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002007af = 0x0;
    *(uint8_t*)0x7fff002007ae = 0x0;
    *(uint8_t*)0x7fff002007ad = 0x0;
    *(uint8_t*)0x7fff002007ac = 0x0;
    *(uint8_t*)0x7fff002007ab = 0x0;
    *(uint8_t*)0x7fff002007aa = 0x0;
    *(uint8_t*)0x7fff002007a9 = 0x0;
    *(uint8_t*)0x7fff002007a8 = 0x0;
    *(uint8_t*)0x7fff002007a7 = 0x0;
    *(uint8_t*)0x7fff002007a6 = 0x0;
    *(uint8_t*)0x7fff002007a5 = 0x0;
    *(uint8_t*)0x7fff002007a4 = 0x0;
    *(uint8_t*)0x7fff002007a3 = 0x0;
    *(uint8_t*)0x7fff002007a2 = 0x0;
    *(uint8_t*)0x7fff002007a1 = 0x0;
    *(uint128_t*)0x7fff002007a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002007bf = 0x0;
    *(uint8_t*)0x7fff002007be = 0x0;
    *(uint8_t*)0x7fff002007bd = 0x0;
    *(uint8_t*)0x7fff002007bc = 0x0;
    *(uint8_t*)0x7fff002007bb = 0x0;
    *(uint8_t*)0x7fff002007ba = 0x0;
    *(uint8_t*)0x7fff002007b9 = 0x0;
    *(uint8_t*)0x7fff002007b8 = 0x0;
    *(uint8_t*)0x7fff002007b7 = 0x0;
    *(uint8_t*)0x7fff002007b6 = 0x0;
    *(uint8_t*)0x7fff002007b5 = 0x0;
    *(uint8_t*)0x7fff002007b4 = 0x0;
    *(uint8_t*)0x7fff002007b3 = 0x0;
    *(uint8_t*)0x7fff002007b2 = 0x0;
    *(uint8_t*)0x7fff002007b1 = 0x0;
    *(uint128_t*)0x7fff002007b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t378;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002007cf = 0x0;
    *(uint8_t*)0x7fff002007ce = 0x0;
    *(uint8_t*)0x7fff002007cd = 0x0;
    *(uint8_t*)0x7fff002007cc = 0x0;
    *(uint8_t*)0x7fff002007cb = 0x0;
    *(uint8_t*)0x7fff002007ca = 0x0;
    *(uint8_t*)0x7fff002007c9 = 0x0;
    *(uint8_t*)0x7fff002007c8 = 0x0;
    *(uint8_t*)0x7fff002007c7 = 0x0;
    *(uint8_t*)0x7fff002007c6 = 0x0;
    *(uint8_t*)0x7fff002007c5 = 0x0;
    *(uint8_t*)0x7fff002007c4 = 0x0;
    *(uint8_t*)0x7fff002007c3 = 0x0;
    *(uint8_t*)0x7fff002007c2 = 0x0;
    *(uint8_t*)0x7fff002007c1 = 0x0;
    *(uint128_t*)0x7fff002007c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002007df = 0x0;
    *(uint8_t*)0x7fff002007de = 0x0;
    *(uint8_t*)0x7fff002007dd = 0x0;
    *(uint8_t*)0x7fff002007dc = 0x0;
    *(uint8_t*)0x7fff002007db = 0x0;
    *(uint8_t*)0x7fff002007da = 0x0;
    *(uint8_t*)0x7fff002007d9 = 0x0;
    *(uint8_t*)0x7fff002007d8 = 0x0;
    *(uint8_t*)0x7fff002007d7 = 0x0;
    *(uint8_t*)0x7fff002007d6 = 0x0;
    *(uint8_t*)0x7fff002007d5 = 0x0;
    *(uint8_t*)0x7fff002007d4 = 0x0;
    *(uint8_t*)0x7fff002007d3 = 0x0;
    *(uint8_t*)0x7fff002007d2 = 0x0;
    *(uint8_t*)0x7fff002007d1 = 0x0;
    *(uint128_t*)0x7fff002007d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002007ef = 0x0;
    *(uint8_t*)0x7fff002007ee = 0x0;
    *(uint8_t*)0x7fff002007ed = 0x0;
    *(uint8_t*)0x7fff002007ec = 0x0;
    *(uint8_t*)0x7fff002007eb = 0x0;
    *(uint8_t*)0x7fff002007ea = 0x0;
    *(uint8_t*)0x7fff002007e9 = 0x0;
    *(uint8_t*)0x7fff002007e8 = 0x0;
    *(uint8_t*)0x7fff002007e7 = 0x0;
    *(uint8_t*)0x7fff002007e6 = 0x0;
    *(uint8_t*)0x7fff002007e5 = 0x0;
    *(uint8_t*)0x7fff002007e4 = 0x0;
    *(uint8_t*)0x7fff002007e3 = 0x0;
    *(uint8_t*)0x7fff002007e2 = 0x0;
    *(uint8_t*)0x7fff002007e1 = 0x0;
    *(uint128_t*)0x7fff002007e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002007ff = 0x0;
    *(uint8_t*)0x7fff002007fe = 0x0;
    *(uint8_t*)0x7fff002007fd = 0x0;
    *(uint8_t*)0x7fff002007fc = 0x0;
    *(uint8_t*)0x7fff002007fb = 0x0;
    *(uint8_t*)0x7fff002007fa = 0x0;
    *(uint8_t*)0x7fff002007f9 = 0x0;
    *(uint8_t*)0x7fff002007f8 = 0x0;
    *(uint8_t*)0x7fff002007f7 = 0x0;
    *(uint8_t*)0x7fff002007f6 = 0x0;
    *(uint8_t*)0x7fff002007f5 = 0x0;
    *(uint8_t*)0x7fff002007f4 = 0x0;
    *(uint8_t*)0x7fff002007f3 = 0x0;
    *(uint8_t*)0x7fff002007f2 = 0x0;
    *(uint8_t*)0x7fff002007f1 = 0x0;
    *(uint128_t*)0x7fff002007f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020080f = 0x0;
    *(uint8_t*)0x7fff0020080e = 0x0;
    *(uint8_t*)0x7fff0020080d = 0x0;
    *(uint8_t*)0x7fff0020080c = 0x0;
    *(uint8_t*)0x7fff0020080b = 0x0;
    *(uint8_t*)0x7fff0020080a = 0x0;
    *(uint8_t*)0x7fff00200809 = 0x0;
    *(uint8_t*)0x7fff00200808 = 0x0;
    *(uint8_t*)0x7fff00200807 = 0x0;
    *(uint8_t*)0x7fff00200806 = 0x0;
    *(uint8_t*)0x7fff00200805 = 0x0;
    *(uint8_t*)0x7fff00200804 = 0x0;
    *(uint8_t*)0x7fff00200803 = 0x0;
    *(uint8_t*)0x7fff00200802 = 0x0;
    *(uint8_t*)0x7fff00200801 = 0x0;
    *(uint128_t*)0x7fff00200800 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020081f = 0x0;
    *(uint8_t*)0x7fff0020081e = 0x0;
    *(uint8_t*)0x7fff0020081d = 0x0;
    *(uint8_t*)0x7fff0020081c = 0x0;
    *(uint8_t*)0x7fff0020081b = 0x0;
    *(uint8_t*)0x7fff0020081a = 0x0;
    *(uint8_t*)0x7fff00200819 = 0x0;
    *(uint8_t*)0x7fff00200818 = 0x0;
    *(uint8_t*)0x7fff00200817 = 0x0;
    *(uint8_t*)0x7fff00200816 = 0x0;
    *(uint8_t*)0x7fff00200815 = 0x0;
    *(uint8_t*)0x7fff00200814 = 0x0;
    *(uint8_t*)0x7fff00200813 = 0x0;
    *(uint8_t*)0x7fff00200812 = 0x0;
    *(uint8_t*)0x7fff00200811 = 0x0;
    *(uint128_t*)0x7fff00200810 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020082f = 0x0;
    *(uint8_t*)0x7fff0020082e = 0x0;
    *(uint8_t*)0x7fff0020082d = 0x0;
    *(uint8_t*)0x7fff0020082c = 0x0;
    *(uint8_t*)0x7fff0020082b = 0x0;
    *(uint8_t*)0x7fff0020082a = 0x0;
    *(uint8_t*)0x7fff00200829 = 0x0;
    *(uint8_t*)0x7fff00200828 = 0x0;
    *(uint8_t*)0x7fff00200827 = 0x0;
    *(uint8_t*)0x7fff00200826 = 0x0;
    *(uint8_t*)0x7fff00200825 = 0x0;
    *(uint8_t*)0x7fff00200824 = 0x0;
    *(uint8_t*)0x7fff00200823 = 0x0;
    *(uint8_t*)0x7fff00200822 = 0x0;
    *(uint8_t*)0x7fff00200821 = 0x0;
    *(uint128_t*)0x7fff00200820 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020083f = 0x0;
    *(uint8_t*)0x7fff0020083e = 0x0;
    *(uint8_t*)0x7fff0020083d = 0x0;
    *(uint8_t*)0x7fff0020083c = 0x0;
    *(uint8_t*)0x7fff0020083b = 0x0;
    *(uint8_t*)0x7fff0020083a = 0x0;
    *(uint8_t*)0x7fff00200839 = 0x0;
    *(uint8_t*)0x7fff00200838 = 0x0;
    *(uint8_t*)0x7fff00200837 = 0x0;
    *(uint8_t*)0x7fff00200836 = 0x0;
    *(uint8_t*)0x7fff00200835 = 0x0;
    *(uint8_t*)0x7fff00200834 = 0x0;
    *(uint8_t*)0x7fff00200833 = 0x0;
    *(uint8_t*)0x7fff00200832 = 0x0;
    *(uint8_t*)0x7fff00200831 = 0x0;
    *(uint128_t*)0x7fff00200830 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t380;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020084f = 0x0;
    *(uint8_t*)0x7fff0020084e = 0x0;
    *(uint8_t*)0x7fff0020084d = 0x0;
    *(uint8_t*)0x7fff0020084c = 0x0;
    *(uint8_t*)0x7fff0020084b = 0x0;
    *(uint8_t*)0x7fff0020084a = 0x0;
    *(uint8_t*)0x7fff00200849 = 0x0;
    *(uint8_t*)0x7fff00200848 = 0x0;
    *(uint8_t*)0x7fff00200847 = 0x0;
    *(uint8_t*)0x7fff00200846 = 0x0;
    *(uint8_t*)0x7fff00200845 = 0x0;
    *(uint8_t*)0x7fff00200844 = 0x0;
    *(uint8_t*)0x7fff00200843 = 0x0;
    *(uint8_t*)0x7fff00200842 = 0x0;
    *(uint8_t*)0x7fff00200841 = 0x0;
    *(uint128_t*)0x7fff00200840 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020085f = 0x0;
    *(uint8_t*)0x7fff0020085e = 0x0;
    *(uint8_t*)0x7fff0020085d = 0x0;
    *(uint8_t*)0x7fff0020085c = 0x0;
    *(uint8_t*)0x7fff0020085b = 0x0;
    *(uint8_t*)0x7fff0020085a = 0x0;
    *(uint8_t*)0x7fff00200859 = 0x0;
    *(uint8_t*)0x7fff00200858 = 0x0;
    *(uint8_t*)0x7fff00200857 = 0x0;
    *(uint8_t*)0x7fff00200856 = 0x0;
    *(uint8_t*)0x7fff00200855 = 0x0;
    *(uint8_t*)0x7fff00200854 = 0x0;
    *(uint8_t*)0x7fff00200853 = 0x0;
    *(uint8_t*)0x7fff00200852 = 0x0;
    *(uint8_t*)0x7fff00200851 = 0x0;
    *(uint128_t*)0x7fff00200850 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020086f = 0x0;
    *(uint8_t*)0x7fff0020086e = 0x0;
    *(uint8_t*)0x7fff0020086d = 0x0;
    *(uint8_t*)0x7fff0020086c = 0x0;
    *(uint8_t*)0x7fff0020086b = 0x0;
    *(uint8_t*)0x7fff0020086a = 0x0;
    *(uint8_t*)0x7fff00200869 = 0x0;
    *(uint8_t*)0x7fff00200868 = 0x0;
    *(uint8_t*)0x7fff00200867 = 0x0;
    *(uint8_t*)0x7fff00200866 = 0x0;
    *(uint8_t*)0x7fff00200865 = 0x0;
    *(uint8_t*)0x7fff00200864 = 0x0;
    *(uint8_t*)0x7fff00200863 = 0x0;
    *(uint8_t*)0x7fff00200862 = 0x0;
    *(uint8_t*)0x7fff00200861 = 0x0;
    *(uint128_t*)0x7fff00200860 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020087f = 0x0;
    *(uint8_t*)0x7fff0020087e = 0x0;
    *(uint8_t*)0x7fff0020087d = 0x0;
    *(uint8_t*)0x7fff0020087c = 0x0;
    *(uint8_t*)0x7fff0020087b = 0x0;
    *(uint8_t*)0x7fff0020087a = 0x0;
    *(uint8_t*)0x7fff00200879 = 0x0;
    *(uint8_t*)0x7fff00200878 = 0x0;
    *(uint8_t*)0x7fff00200877 = 0x0;
    *(uint8_t*)0x7fff00200876 = 0x0;
    *(uint8_t*)0x7fff00200875 = 0x0;
    *(uint8_t*)0x7fff00200874 = 0x0;
    *(uint8_t*)0x7fff00200873 = 0x0;
    *(uint8_t*)0x7fff00200872 = 0x0;
    *(uint8_t*)0x7fff00200871 = 0x0;
    *(uint128_t*)0x7fff00200870 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020088f = 0x0;
    *(uint8_t*)0x7fff0020088e = 0x0;
    *(uint8_t*)0x7fff0020088d = 0x0;
    *(uint8_t*)0x7fff0020088c = 0x0;
    *(uint8_t*)0x7fff0020088b = 0x0;
    *(uint8_t*)0x7fff0020088a = 0x0;
    *(uint8_t*)0x7fff00200889 = 0x0;
    *(uint8_t*)0x7fff00200888 = 0x0;
    *(uint8_t*)0x7fff00200887 = 0x0;
    *(uint8_t*)0x7fff00200886 = 0x0;
    *(uint8_t*)0x7fff00200885 = 0x0;
    *(uint8_t*)0x7fff00200884 = 0x0;
    *(uint8_t*)0x7fff00200883 = 0x0;
    *(uint8_t*)0x7fff00200882 = 0x0;
    *(uint8_t*)0x7fff00200881 = 0x0;
    *(uint128_t*)0x7fff00200880 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020089f = 0x0;
    *(uint8_t*)0x7fff0020089e = 0x0;
    *(uint8_t*)0x7fff0020089d = 0x0;
    *(uint8_t*)0x7fff0020089c = 0x0;
    *(uint8_t*)0x7fff0020089b = 0x0;
    *(uint8_t*)0x7fff0020089a = 0x0;
    *(uint8_t*)0x7fff00200899 = 0x0;
    *(uint8_t*)0x7fff00200898 = 0x0;
    *(uint8_t*)0x7fff00200897 = 0x0;
    *(uint8_t*)0x7fff00200896 = 0x0;
    *(uint8_t*)0x7fff00200895 = 0x0;
    *(uint8_t*)0x7fff00200894 = 0x0;
    *(uint8_t*)0x7fff00200893 = 0x0;
    *(uint8_t*)0x7fff00200892 = 0x0;
    *(uint8_t*)0x7fff00200891 = 0x0;
    *(uint128_t*)0x7fff00200890 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002008af = 0x0;
    *(uint8_t*)0x7fff002008ae = 0x0;
    *(uint8_t*)0x7fff002008ad = 0x0;
    *(uint8_t*)0x7fff002008ac = 0x0;
    *(uint8_t*)0x7fff002008ab = 0x0;
    *(uint8_t*)0x7fff002008aa = 0x0;
    *(uint8_t*)0x7fff002008a9 = 0x0;
    *(uint8_t*)0x7fff002008a8 = 0x0;
    *(uint8_t*)0x7fff002008a7 = 0x0;
    *(uint8_t*)0x7fff002008a6 = 0x0;
    *(uint8_t*)0x7fff002008a5 = 0x0;
    *(uint8_t*)0x7fff002008a4 = 0x0;
    *(uint8_t*)0x7fff002008a3 = 0x0;
    *(uint8_t*)0x7fff002008a2 = 0x0;
    *(uint8_t*)0x7fff002008a1 = 0x0;
    *(uint128_t*)0x7fff002008a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002008bf = 0x0;
    *(uint8_t*)0x7fff002008be = 0x0;
    *(uint8_t*)0x7fff002008bd = 0x0;
    *(uint8_t*)0x7fff002008bc = 0x0;
    *(uint8_t*)0x7fff002008bb = 0x0;
    *(uint8_t*)0x7fff002008ba = 0x0;
    *(uint8_t*)0x7fff002008b9 = 0x0;
    *(uint8_t*)0x7fff002008b8 = 0x0;
    *(uint8_t*)0x7fff002008b7 = 0x0;
    *(uint8_t*)0x7fff002008b6 = 0x0;
    *(uint8_t*)0x7fff002008b5 = 0x0;
    *(uint8_t*)0x7fff002008b4 = 0x0;
    *(uint8_t*)0x7fff002008b3 = 0x0;
    *(uint8_t*)0x7fff002008b2 = 0x0;
    *(uint8_t*)0x7fff002008b1 = 0x0;
    *(uint128_t*)0x7fff002008b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t382;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002008cf = 0x0;
    *(uint8_t*)0x7fff002008ce = 0x0;
    *(uint8_t*)0x7fff002008cd = 0x0;
    *(uint8_t*)0x7fff002008cc = 0x0;
    *(uint8_t*)0x7fff002008cb = 0x0;
    *(uint8_t*)0x7fff002008ca = 0x0;
    *(uint8_t*)0x7fff002008c9 = 0x0;
    *(uint8_t*)0x7fff002008c8 = 0x0;
    *(uint8_t*)0x7fff002008c7 = 0x0;
    *(uint8_t*)0x7fff002008c6 = 0x0;
    *(uint8_t*)0x7fff002008c5 = 0x0;
    *(uint8_t*)0x7fff002008c4 = 0x0;
    *(uint8_t*)0x7fff002008c3 = 0x0;
    *(uint8_t*)0x7fff002008c2 = 0x0;
    *(uint8_t*)0x7fff002008c1 = 0x0;
    *(uint128_t*)0x7fff002008c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002008df = 0x0;
    *(uint8_t*)0x7fff002008de = 0x0;
    *(uint8_t*)0x7fff002008dd = 0x0;
    *(uint8_t*)0x7fff002008dc = 0x0;
    *(uint8_t*)0x7fff002008db = 0x0;
    *(uint8_t*)0x7fff002008da = 0x0;
    *(uint8_t*)0x7fff002008d9 = 0x0;
    *(uint8_t*)0x7fff002008d8 = 0x0;
    *(uint8_t*)0x7fff002008d7 = 0x0;
    *(uint8_t*)0x7fff002008d6 = 0x0;
    *(uint8_t*)0x7fff002008d5 = 0x0;
    *(uint8_t*)0x7fff002008d4 = 0x0;
    *(uint8_t*)0x7fff002008d3 = 0x0;
    *(uint8_t*)0x7fff002008d2 = 0x0;
    *(uint8_t*)0x7fff002008d1 = 0x0;
    *(uint128_t*)0x7fff002008d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002008ef = 0x0;
    *(uint8_t*)0x7fff002008ee = 0x0;
    *(uint8_t*)0x7fff002008ed = 0x0;
    *(uint8_t*)0x7fff002008ec = 0x0;
    *(uint8_t*)0x7fff002008eb = 0x0;
    *(uint8_t*)0x7fff002008ea = 0x0;
    *(uint8_t*)0x7fff002008e9 = 0x0;
    *(uint8_t*)0x7fff002008e8 = 0x0;
    *(uint8_t*)0x7fff002008e7 = 0x0;
    *(uint8_t*)0x7fff002008e6 = 0x0;
    *(uint8_t*)0x7fff002008e5 = 0x0;
    *(uint8_t*)0x7fff002008e4 = 0x0;
    *(uint8_t*)0x7fff002008e3 = 0x0;
    *(uint8_t*)0x7fff002008e2 = 0x0;
    *(uint8_t*)0x7fff002008e1 = 0x0;
    *(uint128_t*)0x7fff002008e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002008ff = 0x0;
    *(uint8_t*)0x7fff002008fe = 0x0;
    *(uint8_t*)0x7fff002008fd = 0x0;
    *(uint8_t*)0x7fff002008fc = 0x0;
    *(uint8_t*)0x7fff002008fb = 0x0;
    *(uint8_t*)0x7fff002008fa = 0x0;
    *(uint8_t*)0x7fff002008f9 = 0x0;
    *(uint8_t*)0x7fff002008f8 = 0x0;
    *(uint8_t*)0x7fff002008f7 = 0x0;
    *(uint8_t*)0x7fff002008f6 = 0x0;
    *(uint8_t*)0x7fff002008f5 = 0x0;
    *(uint8_t*)0x7fff002008f4 = 0x0;
    *(uint8_t*)0x7fff002008f3 = 0x0;
    *(uint8_t*)0x7fff002008f2 = 0x0;
    *(uint8_t*)0x7fff002008f1 = 0x0;
    *(uint128_t*)0x7fff002008f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020090f = 0x0;
    *(uint8_t*)0x7fff0020090e = 0x0;
    *(uint8_t*)0x7fff0020090d = 0x0;
    *(uint8_t*)0x7fff0020090c = 0x0;
    *(uint8_t*)0x7fff0020090b = 0x0;
    *(uint8_t*)0x7fff0020090a = 0x0;
    *(uint8_t*)0x7fff00200909 = 0x0;
    *(uint8_t*)0x7fff00200908 = 0x0;
    *(uint8_t*)0x7fff00200907 = 0x0;
    *(uint8_t*)0x7fff00200906 = 0x0;
    *(uint8_t*)0x7fff00200905 = 0x0;
    *(uint8_t*)0x7fff00200904 = 0x0;
    *(uint8_t*)0x7fff00200903 = 0x0;
    *(uint8_t*)0x7fff00200902 = 0x0;
    *(uint8_t*)0x7fff00200901 = 0x0;
    *(uint128_t*)0x7fff00200900 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020091f = 0x0;
    *(uint8_t*)0x7fff0020091e = 0x0;
    *(uint8_t*)0x7fff0020091d = 0x0;
    *(uint8_t*)0x7fff0020091c = 0x0;
    *(uint8_t*)0x7fff0020091b = 0x0;
    *(uint8_t*)0x7fff0020091a = 0x0;
    *(uint8_t*)0x7fff00200919 = 0x0;
    *(uint8_t*)0x7fff00200918 = 0x0;
    *(uint8_t*)0x7fff00200917 = 0x0;
    *(uint8_t*)0x7fff00200916 = 0x0;
    *(uint8_t*)0x7fff00200915 = 0x0;
    *(uint8_t*)0x7fff00200914 = 0x0;
    *(uint8_t*)0x7fff00200913 = 0x0;
    *(uint8_t*)0x7fff00200912 = 0x0;
    *(uint8_t*)0x7fff00200911 = 0x0;
    *(uint128_t*)0x7fff00200910 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020092f = 0x0;
    *(uint8_t*)0x7fff0020092e = 0x0;
    *(uint8_t*)0x7fff0020092d = 0x0;
    *(uint8_t*)0x7fff0020092c = 0x0;
    *(uint8_t*)0x7fff0020092b = 0x0;
    *(uint8_t*)0x7fff0020092a = 0x0;
    *(uint8_t*)0x7fff00200929 = 0x0;
    *(uint8_t*)0x7fff00200928 = 0x0;
    *(uint8_t*)0x7fff00200927 = 0x0;
    *(uint8_t*)0x7fff00200926 = 0x0;
    *(uint8_t*)0x7fff00200925 = 0x0;
    *(uint8_t*)0x7fff00200924 = 0x0;
    *(uint8_t*)0x7fff00200923 = 0x0;
    *(uint8_t*)0x7fff00200922 = 0x0;
    *(uint8_t*)0x7fff00200921 = 0x0;
    *(uint128_t*)0x7fff00200920 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020093f = 0x0;
    *(uint8_t*)0x7fff0020093e = 0x0;
    *(uint8_t*)0x7fff0020093d = 0x0;
    *(uint8_t*)0x7fff0020093c = 0x0;
    *(uint8_t*)0x7fff0020093b = 0x0;
    *(uint8_t*)0x7fff0020093a = 0x0;
    *(uint8_t*)0x7fff00200939 = 0x0;
    *(uint8_t*)0x7fff00200938 = 0x0;
    *(uint8_t*)0x7fff00200937 = 0x0;
    *(uint8_t*)0x7fff00200936 = 0x0;
    *(uint8_t*)0x7fff00200935 = 0x0;
    *(uint8_t*)0x7fff00200934 = 0x0;
    *(uint8_t*)0x7fff00200933 = 0x0;
    *(uint8_t*)0x7fff00200932 = 0x0;
    *(uint8_t*)0x7fff00200931 = 0x0;
    *(uint128_t*)0x7fff00200930 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t384;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020094f = 0x0;
    *(uint8_t*)0x7fff0020094e = 0x0;
    *(uint8_t*)0x7fff0020094d = 0x0;
    *(uint8_t*)0x7fff0020094c = 0x0;
    *(uint8_t*)0x7fff0020094b = 0x0;
    *(uint8_t*)0x7fff0020094a = 0x0;
    *(uint8_t*)0x7fff00200949 = 0x0;
    *(uint8_t*)0x7fff00200948 = 0x0;
    *(uint8_t*)0x7fff00200947 = 0x0;
    *(uint8_t*)0x7fff00200946 = 0x0;
    *(uint8_t*)0x7fff00200945 = 0x0;
    *(uint8_t*)0x7fff00200944 = 0x0;
    *(uint8_t*)0x7fff00200943 = 0x0;
    *(uint8_t*)0x7fff00200942 = 0x0;
    *(uint8_t*)0x7fff00200941 = 0x0;
    *(uint128_t*)0x7fff00200940 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020095f = 0x0;
    *(uint8_t*)0x7fff0020095e = 0x0;
    *(uint8_t*)0x7fff0020095d = 0x0;
    *(uint8_t*)0x7fff0020095c = 0x0;
    *(uint8_t*)0x7fff0020095b = 0x0;
    *(uint8_t*)0x7fff0020095a = 0x0;
    *(uint8_t*)0x7fff00200959 = 0x0;
    *(uint8_t*)0x7fff00200958 = 0x0;
    *(uint8_t*)0x7fff00200957 = 0x0;
    *(uint8_t*)0x7fff00200956 = 0x0;
    *(uint8_t*)0x7fff00200955 = 0x0;
    *(uint8_t*)0x7fff00200954 = 0x0;
    *(uint8_t*)0x7fff00200953 = 0x0;
    *(uint8_t*)0x7fff00200952 = 0x0;
    *(uint8_t*)0x7fff00200951 = 0x0;
    *(uint128_t*)0x7fff00200950 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020096f = 0x0;
    *(uint8_t*)0x7fff0020096e = 0x0;
    *(uint8_t*)0x7fff0020096d = 0x0;
    *(uint8_t*)0x7fff0020096c = 0x0;
    *(uint8_t*)0x7fff0020096b = 0x0;
    *(uint8_t*)0x7fff0020096a = 0x0;
    *(uint8_t*)0x7fff00200969 = 0x0;
    *(uint8_t*)0x7fff00200968 = 0x0;
    *(uint8_t*)0x7fff00200967 = 0x0;
    *(uint8_t*)0x7fff00200966 = 0x0;
    *(uint8_t*)0x7fff00200965 = 0x0;
    *(uint8_t*)0x7fff00200964 = 0x0;
    *(uint8_t*)0x7fff00200963 = 0x0;
    *(uint8_t*)0x7fff00200962 = 0x0;
    *(uint8_t*)0x7fff00200961 = 0x0;
    *(uint128_t*)0x7fff00200960 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020097f = 0x0;
    *(uint8_t*)0x7fff0020097e = 0x0;
    *(uint8_t*)0x7fff0020097d = 0x0;
    *(uint8_t*)0x7fff0020097c = 0x0;
    *(uint8_t*)0x7fff0020097b = 0x0;
    *(uint8_t*)0x7fff0020097a = 0x0;
    *(uint8_t*)0x7fff00200979 = 0x0;
    *(uint8_t*)0x7fff00200978 = 0x0;
    *(uint8_t*)0x7fff00200977 = 0x0;
    *(uint8_t*)0x7fff00200976 = 0x0;
    *(uint8_t*)0x7fff00200975 = 0x0;
    *(uint8_t*)0x7fff00200974 = 0x0;
    *(uint8_t*)0x7fff00200973 = 0x0;
    *(uint8_t*)0x7fff00200972 = 0x0;
    *(uint8_t*)0x7fff00200971 = 0x0;
    *(uint128_t*)0x7fff00200970 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020098f = 0x0;
    *(uint8_t*)0x7fff0020098e = 0x0;
    *(uint8_t*)0x7fff0020098d = 0x0;
    *(uint8_t*)0x7fff0020098c = 0x0;
    *(uint8_t*)0x7fff0020098b = 0x0;
    *(uint8_t*)0x7fff0020098a = 0x0;
    *(uint8_t*)0x7fff00200989 = 0x0;
    *(uint8_t*)0x7fff00200988 = 0x0;
    *(uint8_t*)0x7fff00200987 = 0x0;
    *(uint8_t*)0x7fff00200986 = 0x0;
    *(uint8_t*)0x7fff00200985 = 0x0;
    *(uint8_t*)0x7fff00200984 = 0x0;
    *(uint8_t*)0x7fff00200983 = 0x0;
    *(uint8_t*)0x7fff00200982 = 0x0;
    *(uint8_t*)0x7fff00200981 = 0x0;
    *(uint128_t*)0x7fff00200980 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020099f = 0x0;
    *(uint8_t*)0x7fff0020099e = 0x0;
    *(uint8_t*)0x7fff0020099d = 0x0;
    *(uint8_t*)0x7fff0020099c = 0x0;
    *(uint8_t*)0x7fff0020099b = 0x0;
    *(uint8_t*)0x7fff0020099a = 0x0;
    *(uint8_t*)0x7fff00200999 = 0x0;
    *(uint8_t*)0x7fff00200998 = 0x0;
    *(uint8_t*)0x7fff00200997 = 0x0;
    *(uint8_t*)0x7fff00200996 = 0x0;
    *(uint8_t*)0x7fff00200995 = 0x0;
    *(uint8_t*)0x7fff00200994 = 0x0;
    *(uint8_t*)0x7fff00200993 = 0x0;
    *(uint8_t*)0x7fff00200992 = 0x0;
    *(uint8_t*)0x7fff00200991 = 0x0;
    *(uint128_t*)0x7fff00200990 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002009af = 0x0;
    *(uint8_t*)0x7fff002009ae = 0x0;
    *(uint8_t*)0x7fff002009ad = 0x0;
    *(uint8_t*)0x7fff002009ac = 0x0;
    *(uint8_t*)0x7fff002009ab = 0x0;
    *(uint8_t*)0x7fff002009aa = 0x0;
    *(uint8_t*)0x7fff002009a9 = 0x0;
    *(uint8_t*)0x7fff002009a8 = 0x0;
    *(uint8_t*)0x7fff002009a7 = 0x0;
    *(uint8_t*)0x7fff002009a6 = 0x0;
    *(uint8_t*)0x7fff002009a5 = 0x0;
    *(uint8_t*)0x7fff002009a4 = 0x0;
    *(uint8_t*)0x7fff002009a3 = 0x0;
    *(uint8_t*)0x7fff002009a2 = 0x0;
    *(uint8_t*)0x7fff002009a1 = 0x0;
    *(uint128_t*)0x7fff002009a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002009bf = 0x0;
    *(uint8_t*)0x7fff002009be = 0x0;
    *(uint8_t*)0x7fff002009bd = 0x0;
    *(uint8_t*)0x7fff002009bc = 0x0;
    *(uint8_t*)0x7fff002009bb = 0x0;
    *(uint8_t*)0x7fff002009ba = 0x0;
    *(uint8_t*)0x7fff002009b9 = 0x0;
    *(uint8_t*)0x7fff002009b8 = 0x0;
    *(uint8_t*)0x7fff002009b7 = 0x0;
    *(uint8_t*)0x7fff002009b6 = 0x0;
    *(uint8_t*)0x7fff002009b5 = 0x0;
    *(uint8_t*)0x7fff002009b4 = 0x0;
    *(uint8_t*)0x7fff002009b3 = 0x0;
    *(uint8_t*)0x7fff002009b2 = 0x0;
    *(uint8_t*)0x7fff002009b1 = 0x0;
    *(uint128_t*)0x7fff002009b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t386;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002009cf = 0x0;
    *(uint8_t*)0x7fff002009ce = 0x0;
    *(uint8_t*)0x7fff002009cd = 0x0;
    *(uint8_t*)0x7fff002009cc = 0x0;
    *(uint8_t*)0x7fff002009cb = 0x0;
    *(uint8_t*)0x7fff002009ca = 0x0;
    *(uint8_t*)0x7fff002009c9 = 0x0;
    *(uint8_t*)0x7fff002009c8 = 0x0;
    *(uint8_t*)0x7fff002009c7 = 0x0;
    *(uint8_t*)0x7fff002009c6 = 0x0;
    *(uint8_t*)0x7fff002009c5 = 0x0;
    *(uint8_t*)0x7fff002009c4 = 0x0;
    *(uint8_t*)0x7fff002009c3 = 0x0;
    *(uint8_t*)0x7fff002009c2 = 0x0;
    *(uint8_t*)0x7fff002009c1 = 0x0;
    *(uint128_t*)0x7fff002009c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002009df = 0x0;
    *(uint8_t*)0x7fff002009de = 0x0;
    *(uint8_t*)0x7fff002009dd = 0x0;
    *(uint8_t*)0x7fff002009dc = 0x0;
    *(uint8_t*)0x7fff002009db = 0x0;
    *(uint8_t*)0x7fff002009da = 0x0;
    *(uint8_t*)0x7fff002009d9 = 0x0;
    *(uint8_t*)0x7fff002009d8 = 0x0;
    *(uint8_t*)0x7fff002009d7 = 0x0;
    *(uint8_t*)0x7fff002009d6 = 0x0;
    *(uint8_t*)0x7fff002009d5 = 0x0;
    *(uint8_t*)0x7fff002009d4 = 0x0;
    *(uint8_t*)0x7fff002009d3 = 0x0;
    *(uint8_t*)0x7fff002009d2 = 0x0;
    *(uint8_t*)0x7fff002009d1 = 0x0;
    *(uint128_t*)0x7fff002009d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002009ef = 0x0;
    *(uint8_t*)0x7fff002009ee = 0x0;
    *(uint8_t*)0x7fff002009ed = 0x0;
    *(uint8_t*)0x7fff002009ec = 0x0;
    *(uint8_t*)0x7fff002009eb = 0x0;
    *(uint8_t*)0x7fff002009ea = 0x0;
    *(uint8_t*)0x7fff002009e9 = 0x0;
    *(uint8_t*)0x7fff002009e8 = 0x0;
    *(uint8_t*)0x7fff002009e7 = 0x0;
    *(uint8_t*)0x7fff002009e6 = 0x0;
    *(uint8_t*)0x7fff002009e5 = 0x0;
    *(uint8_t*)0x7fff002009e4 = 0x0;
    *(uint8_t*)0x7fff002009e3 = 0x0;
    *(uint8_t*)0x7fff002009e2 = 0x0;
    *(uint8_t*)0x7fff002009e1 = 0x0;
    *(uint128_t*)0x7fff002009e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002009ff = 0x0;
    *(uint8_t*)0x7fff002009fe = 0x0;
    *(uint8_t*)0x7fff002009fd = 0x0;
    *(uint8_t*)0x7fff002009fc = 0x0;
    *(uint8_t*)0x7fff002009fb = 0x0;
    *(uint8_t*)0x7fff002009fa = 0x0;
    *(uint8_t*)0x7fff002009f9 = 0x0;
    *(uint8_t*)0x7fff002009f8 = 0x0;
    *(uint8_t*)0x7fff002009f7 = 0x0;
    *(uint8_t*)0x7fff002009f6 = 0x0;
    *(uint8_t*)0x7fff002009f5 = 0x0;
    *(uint8_t*)0x7fff002009f4 = 0x0;
    *(uint8_t*)0x7fff002009f3 = 0x0;
    *(uint8_t*)0x7fff002009f2 = 0x0;
    *(uint8_t*)0x7fff002009f1 = 0x0;
    *(uint128_t*)0x7fff002009f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200a0f = 0x0;
    *(uint8_t*)0x7fff00200a0e = 0x0;
    *(uint8_t*)0x7fff00200a0d = 0x0;
    *(uint8_t*)0x7fff00200a0c = 0x0;
    *(uint8_t*)0x7fff00200a0b = 0x0;
    *(uint8_t*)0x7fff00200a0a = 0x0;
    *(uint8_t*)0x7fff00200a09 = 0x0;
    *(uint8_t*)0x7fff00200a08 = 0x0;
    *(uint8_t*)0x7fff00200a07 = 0x0;
    *(uint8_t*)0x7fff00200a06 = 0x0;
    *(uint8_t*)0x7fff00200a05 = 0x0;
    *(uint8_t*)0x7fff00200a04 = 0x0;
    *(uint8_t*)0x7fff00200a03 = 0x0;
    *(uint8_t*)0x7fff00200a02 = 0x0;
    *(uint8_t*)0x7fff00200a01 = 0x0;
    *(uint128_t*)0x7fff00200a00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200a1f = 0x0;
    *(uint8_t*)0x7fff00200a1e = 0x0;
    *(uint8_t*)0x7fff00200a1d = 0x0;
    *(uint8_t*)0x7fff00200a1c = 0x0;
    *(uint8_t*)0x7fff00200a1b = 0x0;
    *(uint8_t*)0x7fff00200a1a = 0x0;
    *(uint8_t*)0x7fff00200a19 = 0x0;
    *(uint8_t*)0x7fff00200a18 = 0x0;
    *(uint8_t*)0x7fff00200a17 = 0x0;
    *(uint8_t*)0x7fff00200a16 = 0x0;
    *(uint8_t*)0x7fff00200a15 = 0x0;
    *(uint8_t*)0x7fff00200a14 = 0x0;
    *(uint8_t*)0x7fff00200a13 = 0x0;
    *(uint8_t*)0x7fff00200a12 = 0x0;
    *(uint8_t*)0x7fff00200a11 = 0x0;
    *(uint128_t*)0x7fff00200a10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200a2f = 0x0;
    *(uint8_t*)0x7fff00200a2e = 0x0;
    *(uint8_t*)0x7fff00200a2d = 0x0;
    *(uint8_t*)0x7fff00200a2c = 0x0;
    *(uint8_t*)0x7fff00200a2b = 0x0;
    *(uint8_t*)0x7fff00200a2a = 0x0;
    *(uint8_t*)0x7fff00200a29 = 0x0;
    *(uint8_t*)0x7fff00200a28 = 0x0;
    *(uint8_t*)0x7fff00200a27 = 0x0;
    *(uint8_t*)0x7fff00200a26 = 0x0;
    *(uint8_t*)0x7fff00200a25 = 0x0;
    *(uint8_t*)0x7fff00200a24 = 0x0;
    *(uint8_t*)0x7fff00200a23 = 0x0;
    *(uint8_t*)0x7fff00200a22 = 0x0;
    *(uint8_t*)0x7fff00200a21 = 0x0;
    *(uint128_t*)0x7fff00200a20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200a3f = 0x0;
    *(uint8_t*)0x7fff00200a3e = 0x0;
    *(uint8_t*)0x7fff00200a3d = 0x0;
    *(uint8_t*)0x7fff00200a3c = 0x0;
    *(uint8_t*)0x7fff00200a3b = 0x0;
    *(uint8_t*)0x7fff00200a3a = 0x0;
    *(uint8_t*)0x7fff00200a39 = 0x0;
    *(uint8_t*)0x7fff00200a38 = 0x0;
    *(uint8_t*)0x7fff00200a37 = 0x0;
    *(uint8_t*)0x7fff00200a36 = 0x0;
    *(uint8_t*)0x7fff00200a35 = 0x0;
    *(uint8_t*)0x7fff00200a34 = 0x0;
    *(uint8_t*)0x7fff00200a33 = 0x0;
    *(uint8_t*)0x7fff00200a32 = 0x0;
    *(uint8_t*)0x7fff00200a31 = 0x0;
    *(uint128_t*)0x7fff00200a30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t388;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200a4f = 0x0;
    *(uint8_t*)0x7fff00200a4e = 0x0;
    *(uint8_t*)0x7fff00200a4d = 0x0;
    *(uint8_t*)0x7fff00200a4c = 0x0;
    *(uint8_t*)0x7fff00200a4b = 0x0;
    *(uint8_t*)0x7fff00200a4a = 0x0;
    *(uint8_t*)0x7fff00200a49 = 0x0;
    *(uint8_t*)0x7fff00200a48 = 0x0;
    *(uint8_t*)0x7fff00200a47 = 0x0;
    *(uint8_t*)0x7fff00200a46 = 0x0;
    *(uint8_t*)0x7fff00200a45 = 0x0;
    *(uint8_t*)0x7fff00200a44 = 0x0;
    *(uint8_t*)0x7fff00200a43 = 0x0;
    *(uint8_t*)0x7fff00200a42 = 0x0;
    *(uint8_t*)0x7fff00200a41 = 0x0;
    *(uint128_t*)0x7fff00200a40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200a5f = 0x0;
    *(uint8_t*)0x7fff00200a5e = 0x0;
    *(uint8_t*)0x7fff00200a5d = 0x0;
    *(uint8_t*)0x7fff00200a5c = 0x0;
    *(uint8_t*)0x7fff00200a5b = 0x0;
    *(uint8_t*)0x7fff00200a5a = 0x0;
    *(uint8_t*)0x7fff00200a59 = 0x0;
    *(uint8_t*)0x7fff00200a58 = 0x0;
    *(uint8_t*)0x7fff00200a57 = 0x0;
    *(uint8_t*)0x7fff00200a56 = 0x0;
    *(uint8_t*)0x7fff00200a55 = 0x0;
    *(uint8_t*)0x7fff00200a54 = 0x0;
    *(uint8_t*)0x7fff00200a53 = 0x0;
    *(uint8_t*)0x7fff00200a52 = 0x0;
    *(uint8_t*)0x7fff00200a51 = 0x0;
    *(uint128_t*)0x7fff00200a50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200a6f = 0x0;
    *(uint8_t*)0x7fff00200a6e = 0x0;
    *(uint8_t*)0x7fff00200a6d = 0x0;
    *(uint8_t*)0x7fff00200a6c = 0x0;
    *(uint8_t*)0x7fff00200a6b = 0x0;
    *(uint8_t*)0x7fff00200a6a = 0x0;
    *(uint8_t*)0x7fff00200a69 = 0x0;
    *(uint8_t*)0x7fff00200a68 = 0x0;
    *(uint8_t*)0x7fff00200a67 = 0x0;
    *(uint8_t*)0x7fff00200a66 = 0x0;
    *(uint8_t*)0x7fff00200a65 = 0x0;
    *(uint8_t*)0x7fff00200a64 = 0x0;
    *(uint8_t*)0x7fff00200a63 = 0x0;
    *(uint8_t*)0x7fff00200a62 = 0x0;
    *(uint8_t*)0x7fff00200a61 = 0x0;
    *(uint128_t*)0x7fff00200a60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200a7f = 0x0;
    *(uint8_t*)0x7fff00200a7e = 0x0;
    *(uint8_t*)0x7fff00200a7d = 0x0;
    *(uint8_t*)0x7fff00200a7c = 0x0;
    *(uint8_t*)0x7fff00200a7b = 0x0;
    *(uint8_t*)0x7fff00200a7a = 0x0;
    *(uint8_t*)0x7fff00200a79 = 0x0;
    *(uint8_t*)0x7fff00200a78 = 0x0;
    *(uint8_t*)0x7fff00200a77 = 0x0;
    *(uint8_t*)0x7fff00200a76 = 0x0;
    *(uint8_t*)0x7fff00200a75 = 0x0;
    *(uint8_t*)0x7fff00200a74 = 0x0;
    *(uint8_t*)0x7fff00200a73 = 0x0;
    *(uint8_t*)0x7fff00200a72 = 0x0;
    *(uint8_t*)0x7fff00200a71 = 0x0;
    *(uint128_t*)0x7fff00200a70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200a8f = 0x0;
    *(uint8_t*)0x7fff00200a8e = 0x0;
    *(uint8_t*)0x7fff00200a8d = 0x0;
    *(uint8_t*)0x7fff00200a8c = 0x0;
    *(uint8_t*)0x7fff00200a8b = 0x0;
    *(uint8_t*)0x7fff00200a8a = 0x0;
    *(uint8_t*)0x7fff00200a89 = 0x0;
    *(uint8_t*)0x7fff00200a88 = 0x0;
    *(uint8_t*)0x7fff00200a87 = 0x0;
    *(uint8_t*)0x7fff00200a86 = 0x0;
    *(uint8_t*)0x7fff00200a85 = 0x0;
    *(uint8_t*)0x7fff00200a84 = 0x0;
    *(uint8_t*)0x7fff00200a83 = 0x0;
    *(uint8_t*)0x7fff00200a82 = 0x0;
    *(uint8_t*)0x7fff00200a81 = 0x0;
    *(uint128_t*)0x7fff00200a80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200a9f = 0x0;
    *(uint8_t*)0x7fff00200a9e = 0x0;
    *(uint8_t*)0x7fff00200a9d = 0x0;
    *(uint8_t*)0x7fff00200a9c = 0x0;
    *(uint8_t*)0x7fff00200a9b = 0x0;
    *(uint8_t*)0x7fff00200a9a = 0x0;
    *(uint8_t*)0x7fff00200a99 = 0x0;
    *(uint8_t*)0x7fff00200a98 = 0x0;
    *(uint8_t*)0x7fff00200a97 = 0x0;
    *(uint8_t*)0x7fff00200a96 = 0x0;
    *(uint8_t*)0x7fff00200a95 = 0x0;
    *(uint8_t*)0x7fff00200a94 = 0x0;
    *(uint8_t*)0x7fff00200a93 = 0x0;
    *(uint8_t*)0x7fff00200a92 = 0x0;
    *(uint8_t*)0x7fff00200a91 = 0x0;
    *(uint128_t*)0x7fff00200a90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200aaf = 0x0;
    *(uint8_t*)0x7fff00200aae = 0x0;
    *(uint8_t*)0x7fff00200aad = 0x0;
    *(uint8_t*)0x7fff00200aac = 0x0;
    *(uint8_t*)0x7fff00200aab = 0x0;
    *(uint8_t*)0x7fff00200aaa = 0x0;
    *(uint8_t*)0x7fff00200aa9 = 0x0;
    *(uint8_t*)0x7fff00200aa8 = 0x0;
    *(uint8_t*)0x7fff00200aa7 = 0x0;
    *(uint8_t*)0x7fff00200aa6 = 0x0;
    *(uint8_t*)0x7fff00200aa5 = 0x0;
    *(uint8_t*)0x7fff00200aa4 = 0x0;
    *(uint8_t*)0x7fff00200aa3 = 0x0;
    *(uint8_t*)0x7fff00200aa2 = 0x0;
    *(uint8_t*)0x7fff00200aa1 = 0x0;
    *(uint128_t*)0x7fff00200aa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200abf = 0x0;
    *(uint8_t*)0x7fff00200abe = 0x0;
    *(uint8_t*)0x7fff00200abd = 0x0;
    *(uint8_t*)0x7fff00200abc = 0x0;
    *(uint8_t*)0x7fff00200abb = 0x0;
    *(uint8_t*)0x7fff00200aba = 0x0;
    *(uint8_t*)0x7fff00200ab9 = 0x0;
    *(uint8_t*)0x7fff00200ab8 = 0x0;
    *(uint8_t*)0x7fff00200ab7 = 0x0;
    *(uint8_t*)0x7fff00200ab6 = 0x0;
    *(uint8_t*)0x7fff00200ab5 = 0x0;
    *(uint8_t*)0x7fff00200ab4 = 0x0;
    *(uint8_t*)0x7fff00200ab3 = 0x0;
    *(uint8_t*)0x7fff00200ab2 = 0x0;
    *(uint8_t*)0x7fff00200ab1 = 0x0;
    *(uint128_t*)0x7fff00200ab0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t390;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200acf = 0x0;
    *(uint8_t*)0x7fff00200ace = 0x0;
    *(uint8_t*)0x7fff00200acd = 0x0;
    *(uint8_t*)0x7fff00200acc = 0x0;
    *(uint8_t*)0x7fff00200acb = 0x0;
    *(uint8_t*)0x7fff00200aca = 0x0;
    *(uint8_t*)0x7fff00200ac9 = 0x0;
    *(uint8_t*)0x7fff00200ac8 = 0x0;
    *(uint8_t*)0x7fff00200ac7 = 0x0;
    *(uint8_t*)0x7fff00200ac6 = 0x0;
    *(uint8_t*)0x7fff00200ac5 = 0x0;
    *(uint8_t*)0x7fff00200ac4 = 0x0;
    *(uint8_t*)0x7fff00200ac3 = 0x0;
    *(uint8_t*)0x7fff00200ac2 = 0x0;
    *(uint8_t*)0x7fff00200ac1 = 0x0;
    *(uint128_t*)0x7fff00200ac0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200adf = 0x0;
    *(uint8_t*)0x7fff00200ade = 0x0;
    *(uint8_t*)0x7fff00200add = 0x0;
    *(uint8_t*)0x7fff00200adc = 0x0;
    *(uint8_t*)0x7fff00200adb = 0x0;
    *(uint8_t*)0x7fff00200ada = 0x0;
    *(uint8_t*)0x7fff00200ad9 = 0x0;
    *(uint8_t*)0x7fff00200ad8 = 0x0;
    *(uint8_t*)0x7fff00200ad7 = 0x0;
    *(uint8_t*)0x7fff00200ad6 = 0x0;
    *(uint8_t*)0x7fff00200ad5 = 0x0;
    *(uint8_t*)0x7fff00200ad4 = 0x0;
    *(uint8_t*)0x7fff00200ad3 = 0x0;
    *(uint8_t*)0x7fff00200ad2 = 0x0;
    *(uint8_t*)0x7fff00200ad1 = 0x0;
    *(uint128_t*)0x7fff00200ad0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200aef = 0x0;
    *(uint8_t*)0x7fff00200aee = 0x0;
    *(uint8_t*)0x7fff00200aed = 0x0;
    *(uint8_t*)0x7fff00200aec = 0x0;
    *(uint8_t*)0x7fff00200aeb = 0x0;
    *(uint8_t*)0x7fff00200aea = 0x0;
    *(uint8_t*)0x7fff00200ae9 = 0x0;
    *(uint8_t*)0x7fff00200ae8 = 0x0;
    *(uint8_t*)0x7fff00200ae7 = 0x0;
    *(uint8_t*)0x7fff00200ae6 = 0x0;
    *(uint8_t*)0x7fff00200ae5 = 0x0;
    *(uint8_t*)0x7fff00200ae4 = 0x0;
    *(uint8_t*)0x7fff00200ae3 = 0x0;
    *(uint8_t*)0x7fff00200ae2 = 0x0;
    *(uint8_t*)0x7fff00200ae1 = 0x0;
    *(uint128_t*)0x7fff00200ae0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200aff = 0x0;
    *(uint8_t*)0x7fff00200afe = 0x0;
    *(uint8_t*)0x7fff00200afd = 0x0;
    *(uint8_t*)0x7fff00200afc = 0x0;
    *(uint8_t*)0x7fff00200afb = 0x0;
    *(uint8_t*)0x7fff00200afa = 0x0;
    *(uint8_t*)0x7fff00200af9 = 0x0;
    *(uint8_t*)0x7fff00200af8 = 0x0;
    *(uint8_t*)0x7fff00200af7 = 0x0;
    *(uint8_t*)0x7fff00200af6 = 0x0;
    *(uint8_t*)0x7fff00200af5 = 0x0;
    *(uint8_t*)0x7fff00200af4 = 0x0;
    *(uint8_t*)0x7fff00200af3 = 0x0;
    *(uint8_t*)0x7fff00200af2 = 0x0;
    *(uint8_t*)0x7fff00200af1 = 0x0;
    *(uint128_t*)0x7fff00200af0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200b0f = 0x0;
    *(uint8_t*)0x7fff00200b0e = 0x0;
    *(uint8_t*)0x7fff00200b0d = 0x0;
    *(uint8_t*)0x7fff00200b0c = 0x0;
    *(uint8_t*)0x7fff00200b0b = 0x0;
    *(uint8_t*)0x7fff00200b0a = 0x0;
    *(uint8_t*)0x7fff00200b09 = 0x0;
    *(uint8_t*)0x7fff00200b08 = 0x0;
    *(uint8_t*)0x7fff00200b07 = 0x0;
    *(uint8_t*)0x7fff00200b06 = 0x0;
    *(uint8_t*)0x7fff00200b05 = 0x0;
    *(uint8_t*)0x7fff00200b04 = 0x0;
    *(uint8_t*)0x7fff00200b03 = 0x0;
    *(uint8_t*)0x7fff00200b02 = 0x0;
    *(uint8_t*)0x7fff00200b01 = 0x0;
    *(uint128_t*)0x7fff00200b00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200b1f = 0x0;
    *(uint8_t*)0x7fff00200b1e = 0x0;
    *(uint8_t*)0x7fff00200b1d = 0x0;
    *(uint8_t*)0x7fff00200b1c = 0x0;
    *(uint8_t*)0x7fff00200b1b = 0x0;
    *(uint8_t*)0x7fff00200b1a = 0x0;
    *(uint8_t*)0x7fff00200b19 = 0x0;
    *(uint8_t*)0x7fff00200b18 = 0x0;
    *(uint8_t*)0x7fff00200b17 = 0x0;
    *(uint8_t*)0x7fff00200b16 = 0x0;
    *(uint8_t*)0x7fff00200b15 = 0x0;
    *(uint8_t*)0x7fff00200b14 = 0x0;
    *(uint8_t*)0x7fff00200b13 = 0x0;
    *(uint8_t*)0x7fff00200b12 = 0x0;
    *(uint8_t*)0x7fff00200b11 = 0x0;
    *(uint128_t*)0x7fff00200b10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200b2f = 0x0;
    *(uint8_t*)0x7fff00200b2e = 0x0;
    *(uint8_t*)0x7fff00200b2d = 0x0;
    *(uint8_t*)0x7fff00200b2c = 0x0;
    *(uint8_t*)0x7fff00200b2b = 0x0;
    *(uint8_t*)0x7fff00200b2a = 0x0;
    *(uint8_t*)0x7fff00200b29 = 0x0;
    *(uint8_t*)0x7fff00200b28 = 0x0;
    *(uint8_t*)0x7fff00200b27 = 0x0;
    *(uint8_t*)0x7fff00200b26 = 0x0;
    *(uint8_t*)0x7fff00200b25 = 0x0;
    *(uint8_t*)0x7fff00200b24 = 0x0;
    *(uint8_t*)0x7fff00200b23 = 0x0;
    *(uint8_t*)0x7fff00200b22 = 0x0;
    *(uint8_t*)0x7fff00200b21 = 0x0;
    *(uint128_t*)0x7fff00200b20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200b3f = 0x0;
    *(uint8_t*)0x7fff00200b3e = 0x0;
    *(uint8_t*)0x7fff00200b3d = 0x0;
    *(uint8_t*)0x7fff00200b3c = 0x0;
    *(uint8_t*)0x7fff00200b3b = 0x0;
    *(uint8_t*)0x7fff00200b3a = 0x0;
    *(uint8_t*)0x7fff00200b39 = 0x0;
    *(uint8_t*)0x7fff00200b38 = 0x0;
    *(uint8_t*)0x7fff00200b37 = 0x0;
    *(uint8_t*)0x7fff00200b36 = 0x0;
    *(uint8_t*)0x7fff00200b35 = 0x0;
    *(uint8_t*)0x7fff00200b34 = 0x0;
    *(uint8_t*)0x7fff00200b33 = 0x0;
    *(uint8_t*)0x7fff00200b32 = 0x0;
    *(uint8_t*)0x7fff00200b31 = 0x0;
    *(uint128_t*)0x7fff00200b30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t392;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200b4f = 0x0;
    *(uint8_t*)0x7fff00200b4e = 0x0;
    *(uint8_t*)0x7fff00200b4d = 0x0;
    *(uint8_t*)0x7fff00200b4c = 0x0;
    *(uint8_t*)0x7fff00200b4b = 0x0;
    *(uint8_t*)0x7fff00200b4a = 0x0;
    *(uint8_t*)0x7fff00200b49 = 0x0;
    *(uint8_t*)0x7fff00200b48 = 0x0;
    *(uint8_t*)0x7fff00200b47 = 0x0;
    *(uint8_t*)0x7fff00200b46 = 0x0;
    *(uint8_t*)0x7fff00200b45 = 0x0;
    *(uint8_t*)0x7fff00200b44 = 0x0;
    *(uint8_t*)0x7fff00200b43 = 0x0;
    *(uint8_t*)0x7fff00200b42 = 0x0;
    *(uint8_t*)0x7fff00200b41 = 0x0;
    *(uint128_t*)0x7fff00200b40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200b5f = 0x0;
    *(uint8_t*)0x7fff00200b5e = 0x0;
    *(uint8_t*)0x7fff00200b5d = 0x0;
    *(uint8_t*)0x7fff00200b5c = 0x0;
    *(uint8_t*)0x7fff00200b5b = 0x0;
    *(uint8_t*)0x7fff00200b5a = 0x0;
    *(uint8_t*)0x7fff00200b59 = 0x0;
    *(uint8_t*)0x7fff00200b58 = 0x0;
    *(uint8_t*)0x7fff00200b57 = 0x0;
    *(uint8_t*)0x7fff00200b56 = 0x0;
    *(uint8_t*)0x7fff00200b55 = 0x0;
    *(uint8_t*)0x7fff00200b54 = 0x0;
    *(uint8_t*)0x7fff00200b53 = 0x0;
    *(uint8_t*)0x7fff00200b52 = 0x0;
    *(uint8_t*)0x7fff00200b51 = 0x0;
    *(uint128_t*)0x7fff00200b50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200b6f = 0x0;
    *(uint8_t*)0x7fff00200b6e = 0x0;
    *(uint8_t*)0x7fff00200b6d = 0x0;
    *(uint8_t*)0x7fff00200b6c = 0x0;
    *(uint8_t*)0x7fff00200b6b = 0x0;
    *(uint8_t*)0x7fff00200b6a = 0x0;
    *(uint8_t*)0x7fff00200b69 = 0x0;
    *(uint8_t*)0x7fff00200b68 = 0x0;
    *(uint8_t*)0x7fff00200b67 = 0x0;
    *(uint8_t*)0x7fff00200b66 = 0x0;
    *(uint8_t*)0x7fff00200b65 = 0x0;
    *(uint8_t*)0x7fff00200b64 = 0x0;
    *(uint8_t*)0x7fff00200b63 = 0x0;
    *(uint8_t*)0x7fff00200b62 = 0x0;
    *(uint8_t*)0x7fff00200b61 = 0x0;
    *(uint128_t*)0x7fff00200b60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200b7f = 0x0;
    *(uint8_t*)0x7fff00200b7e = 0x0;
    *(uint8_t*)0x7fff00200b7d = 0x0;
    *(uint8_t*)0x7fff00200b7c = 0x0;
    *(uint8_t*)0x7fff00200b7b = 0x0;
    *(uint8_t*)0x7fff00200b7a = 0x0;
    *(uint8_t*)0x7fff00200b79 = 0x0;
    *(uint8_t*)0x7fff00200b78 = 0x0;
    *(uint8_t*)0x7fff00200b77 = 0x0;
    *(uint8_t*)0x7fff00200b76 = 0x0;
    *(uint8_t*)0x7fff00200b75 = 0x0;
    *(uint8_t*)0x7fff00200b74 = 0x0;
    *(uint8_t*)0x7fff00200b73 = 0x0;
    *(uint8_t*)0x7fff00200b72 = 0x0;
    *(uint8_t*)0x7fff00200b71 = 0x0;
    *(uint128_t*)0x7fff00200b70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200b8f = 0x0;
    *(uint8_t*)0x7fff00200b8e = 0x0;
    *(uint8_t*)0x7fff00200b8d = 0x0;
    *(uint8_t*)0x7fff00200b8c = 0x0;
    *(uint8_t*)0x7fff00200b8b = 0x0;
    *(uint8_t*)0x7fff00200b8a = 0x0;
    *(uint8_t*)0x7fff00200b89 = 0x0;
    *(uint8_t*)0x7fff00200b88 = 0x0;
    *(uint8_t*)0x7fff00200b87 = 0x0;
    *(uint8_t*)0x7fff00200b86 = 0x0;
    *(uint8_t*)0x7fff00200b85 = 0x0;
    *(uint8_t*)0x7fff00200b84 = 0x0;
    *(uint8_t*)0x7fff00200b83 = 0x0;
    *(uint8_t*)0x7fff00200b82 = 0x0;
    *(uint8_t*)0x7fff00200b81 = 0x0;
    *(uint128_t*)0x7fff00200b80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200b9f = 0x0;
    *(uint8_t*)0x7fff00200b9e = 0x0;
    *(uint8_t*)0x7fff00200b9d = 0x0;
    *(uint8_t*)0x7fff00200b9c = 0x0;
    *(uint8_t*)0x7fff00200b9b = 0x0;
    *(uint8_t*)0x7fff00200b9a = 0x0;
    *(uint8_t*)0x7fff00200b99 = 0x0;
    *(uint8_t*)0x7fff00200b98 = 0x0;
    *(uint8_t*)0x7fff00200b97 = 0x0;
    *(uint8_t*)0x7fff00200b96 = 0x0;
    *(uint8_t*)0x7fff00200b95 = 0x0;
    *(uint8_t*)0x7fff00200b94 = 0x0;
    *(uint8_t*)0x7fff00200b93 = 0x0;
    *(uint8_t*)0x7fff00200b92 = 0x0;
    *(uint8_t*)0x7fff00200b91 = 0x0;
    *(uint128_t*)0x7fff00200b90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200baf = 0x0;
    *(uint8_t*)0x7fff00200bae = 0x0;
    *(uint8_t*)0x7fff00200bad = 0x0;
    *(uint8_t*)0x7fff00200bac = 0x0;
    *(uint8_t*)0x7fff00200bab = 0x0;
    *(uint8_t*)0x7fff00200baa = 0x0;
    *(uint8_t*)0x7fff00200ba9 = 0x0;
    *(uint8_t*)0x7fff00200ba8 = 0x0;
    *(uint8_t*)0x7fff00200ba7 = 0x0;
    *(uint8_t*)0x7fff00200ba6 = 0x0;
    *(uint8_t*)0x7fff00200ba5 = 0x0;
    *(uint8_t*)0x7fff00200ba4 = 0x0;
    *(uint8_t*)0x7fff00200ba3 = 0x0;
    *(uint8_t*)0x7fff00200ba2 = 0x0;
    *(uint8_t*)0x7fff00200ba1 = 0x0;
    *(uint128_t*)0x7fff00200ba0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200bbf = 0x0;
    *(uint8_t*)0x7fff00200bbe = 0x0;
    *(uint8_t*)0x7fff00200bbd = 0x0;
    *(uint8_t*)0x7fff00200bbc = 0x0;
    *(uint8_t*)0x7fff00200bbb = 0x0;
    *(uint8_t*)0x7fff00200bba = 0x0;
    *(uint8_t*)0x7fff00200bb9 = 0x0;
    *(uint8_t*)0x7fff00200bb8 = 0x0;
    *(uint8_t*)0x7fff00200bb7 = 0x0;
    *(uint8_t*)0x7fff00200bb6 = 0x0;
    *(uint8_t*)0x7fff00200bb5 = 0x0;
    *(uint8_t*)0x7fff00200bb4 = 0x0;
    *(uint8_t*)0x7fff00200bb3 = 0x0;
    *(uint8_t*)0x7fff00200bb2 = 0x0;
    *(uint8_t*)0x7fff00200bb1 = 0x0;
    *(uint128_t*)0x7fff00200bb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t394;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200bcf = 0x0;
    *(uint8_t*)0x7fff00200bce = 0x0;
    *(uint8_t*)0x7fff00200bcd = 0x0;
    *(uint8_t*)0x7fff00200bcc = 0x0;
    *(uint8_t*)0x7fff00200bcb = 0x0;
    *(uint8_t*)0x7fff00200bca = 0x0;
    *(uint8_t*)0x7fff00200bc9 = 0x0;
    *(uint8_t*)0x7fff00200bc8 = 0x0;
    *(uint8_t*)0x7fff00200bc7 = 0x0;
    *(uint8_t*)0x7fff00200bc6 = 0x0;
    *(uint8_t*)0x7fff00200bc5 = 0x0;
    *(uint8_t*)0x7fff00200bc4 = 0x0;
    *(uint8_t*)0x7fff00200bc3 = 0x0;
    *(uint8_t*)0x7fff00200bc2 = 0x0;
    *(uint8_t*)0x7fff00200bc1 = 0x0;
    *(uint128_t*)0x7fff00200bc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200bdf = 0x0;
    *(uint8_t*)0x7fff00200bde = 0x0;
    *(uint8_t*)0x7fff00200bdd = 0x0;
    *(uint8_t*)0x7fff00200bdc = 0x0;
    *(uint8_t*)0x7fff00200bdb = 0x0;
    *(uint8_t*)0x7fff00200bda = 0x0;
    *(uint8_t*)0x7fff00200bd9 = 0x0;
    *(uint8_t*)0x7fff00200bd8 = 0x0;
    *(uint8_t*)0x7fff00200bd7 = 0x0;
    *(uint8_t*)0x7fff00200bd6 = 0x0;
    *(uint8_t*)0x7fff00200bd5 = 0x0;
    *(uint8_t*)0x7fff00200bd4 = 0x0;
    *(uint8_t*)0x7fff00200bd3 = 0x0;
    *(uint8_t*)0x7fff00200bd2 = 0x0;
    *(uint8_t*)0x7fff00200bd1 = 0x0;
    *(uint128_t*)0x7fff00200bd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200bef = 0x0;
    *(uint8_t*)0x7fff00200bee = 0x0;
    *(uint8_t*)0x7fff00200bed = 0x0;
    *(uint8_t*)0x7fff00200bec = 0x0;
    *(uint8_t*)0x7fff00200beb = 0x0;
    *(uint8_t*)0x7fff00200bea = 0x0;
    *(uint8_t*)0x7fff00200be9 = 0x0;
    *(uint8_t*)0x7fff00200be8 = 0x0;
    *(uint8_t*)0x7fff00200be7 = 0x0;
    *(uint8_t*)0x7fff00200be6 = 0x0;
    *(uint8_t*)0x7fff00200be5 = 0x0;
    *(uint8_t*)0x7fff00200be4 = 0x0;
    *(uint8_t*)0x7fff00200be3 = 0x0;
    *(uint8_t*)0x7fff00200be2 = 0x0;
    *(uint8_t*)0x7fff00200be1 = 0x0;
    *(uint128_t*)0x7fff00200be0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200bff = 0x0;
    *(uint8_t*)0x7fff00200bfe = 0x0;
    *(uint8_t*)0x7fff00200bfd = 0x0;
    *(uint8_t*)0x7fff00200bfc = 0x0;
    *(uint8_t*)0x7fff00200bfb = 0x0;
    *(uint8_t*)0x7fff00200bfa = 0x0;
    *(uint8_t*)0x7fff00200bf9 = 0x0;
    *(uint8_t*)0x7fff00200bf8 = 0x0;
    *(uint8_t*)0x7fff00200bf7 = 0x0;
    *(uint8_t*)0x7fff00200bf6 = 0x0;
    *(uint8_t*)0x7fff00200bf5 = 0x0;
    *(uint8_t*)0x7fff00200bf4 = 0x0;
    *(uint8_t*)0x7fff00200bf3 = 0x0;
    *(uint8_t*)0x7fff00200bf2 = 0x0;
    *(uint8_t*)0x7fff00200bf1 = 0x0;
    *(uint128_t*)0x7fff00200bf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200c0f = 0x0;
    *(uint8_t*)0x7fff00200c0e = 0x0;
    *(uint8_t*)0x7fff00200c0d = 0x0;
    *(uint8_t*)0x7fff00200c0c = 0x0;
    *(uint8_t*)0x7fff00200c0b = 0x0;
    *(uint8_t*)0x7fff00200c0a = 0x0;
    *(uint8_t*)0x7fff00200c09 = 0x0;
    *(uint8_t*)0x7fff00200c08 = 0x0;
    *(uint8_t*)0x7fff00200c07 = 0x0;
    *(uint8_t*)0x7fff00200c06 = 0x0;
    *(uint8_t*)0x7fff00200c05 = 0x0;
    *(uint8_t*)0x7fff00200c04 = 0x0;
    *(uint8_t*)0x7fff00200c03 = 0x0;
    *(uint8_t*)0x7fff00200c02 = 0x0;
    *(uint8_t*)0x7fff00200c01 = 0x0;
    *(uint128_t*)0x7fff00200c00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200c1f = 0x0;
    *(uint8_t*)0x7fff00200c1e = 0x0;
    *(uint8_t*)0x7fff00200c1d = 0x0;
    *(uint8_t*)0x7fff00200c1c = 0x0;
    *(uint8_t*)0x7fff00200c1b = 0x0;
    *(uint8_t*)0x7fff00200c1a = 0x0;
    *(uint8_t*)0x7fff00200c19 = 0x0;
    *(uint8_t*)0x7fff00200c18 = 0x0;
    *(uint8_t*)0x7fff00200c17 = 0x0;
    *(uint8_t*)0x7fff00200c16 = 0x0;
    *(uint8_t*)0x7fff00200c15 = 0x0;
    *(uint8_t*)0x7fff00200c14 = 0x0;
    *(uint8_t*)0x7fff00200c13 = 0x0;
    *(uint8_t*)0x7fff00200c12 = 0x0;
    *(uint8_t*)0x7fff00200c11 = 0x0;
    *(uint128_t*)0x7fff00200c10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200c2f = 0x0;
    *(uint8_t*)0x7fff00200c2e = 0x0;
    *(uint8_t*)0x7fff00200c2d = 0x0;
    *(uint8_t*)0x7fff00200c2c = 0x0;
    *(uint8_t*)0x7fff00200c2b = 0x0;
    *(uint8_t*)0x7fff00200c2a = 0x0;
    *(uint8_t*)0x7fff00200c29 = 0x0;
    *(uint8_t*)0x7fff00200c28 = 0x0;
    *(uint8_t*)0x7fff00200c27 = 0x0;
    *(uint8_t*)0x7fff00200c26 = 0x0;
    *(uint8_t*)0x7fff00200c25 = 0x0;
    *(uint8_t*)0x7fff00200c24 = 0x0;
    *(uint8_t*)0x7fff00200c23 = 0x0;
    *(uint8_t*)0x7fff00200c22 = 0x0;
    *(uint8_t*)0x7fff00200c21 = 0x0;
    *(uint128_t*)0x7fff00200c20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200c3f = 0x0;
    *(uint8_t*)0x7fff00200c3e = 0x0;
    *(uint8_t*)0x7fff00200c3d = 0x0;
    *(uint8_t*)0x7fff00200c3c = 0x0;
    *(uint8_t*)0x7fff00200c3b = 0x0;
    *(uint8_t*)0x7fff00200c3a = 0x0;
    *(uint8_t*)0x7fff00200c39 = 0x0;
    *(uint8_t*)0x7fff00200c38 = 0x0;
    *(uint8_t*)0x7fff00200c37 = 0x0;
    *(uint8_t*)0x7fff00200c36 = 0x0;
    *(uint8_t*)0x7fff00200c35 = 0x0;
    *(uint8_t*)0x7fff00200c34 = 0x0;
    *(uint8_t*)0x7fff00200c33 = 0x0;
    *(uint8_t*)0x7fff00200c32 = 0x0;
    *(uint8_t*)0x7fff00200c31 = 0x0;
    *(uint128_t*)0x7fff00200c30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t396;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200c4f = 0x0;
    *(uint8_t*)0x7fff00200c4e = 0x0;
    *(uint8_t*)0x7fff00200c4d = 0x0;
    *(uint8_t*)0x7fff00200c4c = 0x0;
    *(uint8_t*)0x7fff00200c4b = 0x0;
    *(uint8_t*)0x7fff00200c4a = 0x0;
    *(uint8_t*)0x7fff00200c49 = 0x0;
    *(uint8_t*)0x7fff00200c48 = 0x0;
    *(uint8_t*)0x7fff00200c47 = 0x0;
    *(uint8_t*)0x7fff00200c46 = 0x0;
    *(uint8_t*)0x7fff00200c45 = 0x0;
    *(uint8_t*)0x7fff00200c44 = 0x0;
    *(uint8_t*)0x7fff00200c43 = 0x0;
    *(uint8_t*)0x7fff00200c42 = 0x0;
    *(uint8_t*)0x7fff00200c41 = 0x0;
    *(uint128_t*)0x7fff00200c40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200c5f = 0x0;
    *(uint8_t*)0x7fff00200c5e = 0x0;
    *(uint8_t*)0x7fff00200c5d = 0x0;
    *(uint8_t*)0x7fff00200c5c = 0x0;
    *(uint8_t*)0x7fff00200c5b = 0x0;
    *(uint8_t*)0x7fff00200c5a = 0x0;
    *(uint8_t*)0x7fff00200c59 = 0x0;
    *(uint8_t*)0x7fff00200c58 = 0x0;
    *(uint8_t*)0x7fff00200c57 = 0x0;
    *(uint8_t*)0x7fff00200c56 = 0x0;
    *(uint8_t*)0x7fff00200c55 = 0x0;
    *(uint8_t*)0x7fff00200c54 = 0x0;
    *(uint8_t*)0x7fff00200c53 = 0x0;
    *(uint8_t*)0x7fff00200c52 = 0x0;
    *(uint8_t*)0x7fff00200c51 = 0x0;
    *(uint128_t*)0x7fff00200c50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200c6f = 0x0;
    *(uint8_t*)0x7fff00200c6e = 0x0;
    *(uint8_t*)0x7fff00200c6d = 0x0;
    *(uint8_t*)0x7fff00200c6c = 0x0;
    *(uint8_t*)0x7fff00200c6b = 0x0;
    *(uint8_t*)0x7fff00200c6a = 0x0;
    *(uint8_t*)0x7fff00200c69 = 0x0;
    *(uint8_t*)0x7fff00200c68 = 0x0;
    *(uint8_t*)0x7fff00200c67 = 0x0;
    *(uint8_t*)0x7fff00200c66 = 0x0;
    *(uint8_t*)0x7fff00200c65 = 0x0;
    *(uint8_t*)0x7fff00200c64 = 0x0;
    *(uint8_t*)0x7fff00200c63 = 0x0;
    *(uint8_t*)0x7fff00200c62 = 0x0;
    *(uint8_t*)0x7fff00200c61 = 0x0;
    *(uint128_t*)0x7fff00200c60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200c7f = 0x0;
    *(uint8_t*)0x7fff00200c7e = 0x0;
    *(uint8_t*)0x7fff00200c7d = 0x0;
    *(uint8_t*)0x7fff00200c7c = 0x0;
    *(uint8_t*)0x7fff00200c7b = 0x0;
    *(uint8_t*)0x7fff00200c7a = 0x0;
    *(uint8_t*)0x7fff00200c79 = 0x0;
    *(uint8_t*)0x7fff00200c78 = 0x0;
    *(uint8_t*)0x7fff00200c77 = 0x0;
    *(uint8_t*)0x7fff00200c76 = 0x0;
    *(uint8_t*)0x7fff00200c75 = 0x0;
    *(uint8_t*)0x7fff00200c74 = 0x0;
    *(uint8_t*)0x7fff00200c73 = 0x0;
    *(uint8_t*)0x7fff00200c72 = 0x0;
    *(uint8_t*)0x7fff00200c71 = 0x0;
    *(uint128_t*)0x7fff00200c70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200c8f = 0x0;
    *(uint8_t*)0x7fff00200c8e = 0x0;
    *(uint8_t*)0x7fff00200c8d = 0x0;
    *(uint8_t*)0x7fff00200c8c = 0x0;
    *(uint8_t*)0x7fff00200c8b = 0x0;
    *(uint8_t*)0x7fff00200c8a = 0x0;
    *(uint8_t*)0x7fff00200c89 = 0x0;
    *(uint8_t*)0x7fff00200c88 = 0x0;
    *(uint8_t*)0x7fff00200c87 = 0x0;
    *(uint8_t*)0x7fff00200c86 = 0x0;
    *(uint8_t*)0x7fff00200c85 = 0x0;
    *(uint8_t*)0x7fff00200c84 = 0x0;
    *(uint8_t*)0x7fff00200c83 = 0x0;
    *(uint8_t*)0x7fff00200c82 = 0x0;
    *(uint8_t*)0x7fff00200c81 = 0x0;
    *(uint128_t*)0x7fff00200c80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200c9f = 0x0;
    *(uint8_t*)0x7fff00200c9e = 0x0;
    *(uint8_t*)0x7fff00200c9d = 0x0;
    *(uint8_t*)0x7fff00200c9c = 0x0;
    *(uint8_t*)0x7fff00200c9b = 0x0;
    *(uint8_t*)0x7fff00200c9a = 0x0;
    *(uint8_t*)0x7fff00200c99 = 0x0;
    *(uint8_t*)0x7fff00200c98 = 0x0;
    *(uint8_t*)0x7fff00200c97 = 0x0;
    *(uint8_t*)0x7fff00200c96 = 0x0;
    *(uint8_t*)0x7fff00200c95 = 0x0;
    *(uint8_t*)0x7fff00200c94 = 0x0;
    *(uint8_t*)0x7fff00200c93 = 0x0;
    *(uint8_t*)0x7fff00200c92 = 0x0;
    *(uint8_t*)0x7fff00200c91 = 0x0;
    *(uint128_t*)0x7fff00200c90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200caf = 0x0;
    *(uint8_t*)0x7fff00200cae = 0x0;
    *(uint8_t*)0x7fff00200cad = 0x0;
    *(uint8_t*)0x7fff00200cac = 0x0;
    *(uint8_t*)0x7fff00200cab = 0x0;
    *(uint8_t*)0x7fff00200caa = 0x0;
    *(uint8_t*)0x7fff00200ca9 = 0x0;
    *(uint8_t*)0x7fff00200ca8 = 0x0;
    *(uint8_t*)0x7fff00200ca7 = 0x0;
    *(uint8_t*)0x7fff00200ca6 = 0x0;
    *(uint8_t*)0x7fff00200ca5 = 0x0;
    *(uint8_t*)0x7fff00200ca4 = 0x0;
    *(uint8_t*)0x7fff00200ca3 = 0x0;
    *(uint8_t*)0x7fff00200ca2 = 0x0;
    *(uint8_t*)0x7fff00200ca1 = 0x0;
    *(uint128_t*)0x7fff00200ca0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200cbf = 0x0;
    *(uint8_t*)0x7fff00200cbe = 0x0;
    *(uint8_t*)0x7fff00200cbd = 0x0;
    *(uint8_t*)0x7fff00200cbc = 0x0;
    *(uint8_t*)0x7fff00200cbb = 0x0;
    *(uint8_t*)0x7fff00200cba = 0x0;
    *(uint8_t*)0x7fff00200cb9 = 0x0;
    *(uint8_t*)0x7fff00200cb8 = 0x0;
    *(uint8_t*)0x7fff00200cb7 = 0x0;
    *(uint8_t*)0x7fff00200cb6 = 0x0;
    *(uint8_t*)0x7fff00200cb5 = 0x0;
    *(uint8_t*)0x7fff00200cb4 = 0x0;
    *(uint8_t*)0x7fff00200cb3 = 0x0;
    *(uint8_t*)0x7fff00200cb2 = 0x0;
    *(uint8_t*)0x7fff00200cb1 = 0x0;
    *(uint128_t*)0x7fff00200cb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t398;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200ccf = 0x0;
    *(uint8_t*)0x7fff00200cce = 0x0;
    *(uint8_t*)0x7fff00200ccd = 0x0;
    *(uint8_t*)0x7fff00200ccc = 0x0;
    *(uint8_t*)0x7fff00200ccb = 0x0;
    *(uint8_t*)0x7fff00200cca = 0x0;
    *(uint8_t*)0x7fff00200cc9 = 0x0;
    *(uint8_t*)0x7fff00200cc8 = 0x0;
    *(uint8_t*)0x7fff00200cc7 = 0x0;
    *(uint8_t*)0x7fff00200cc6 = 0x0;
    *(uint8_t*)0x7fff00200cc5 = 0x0;
    *(uint8_t*)0x7fff00200cc4 = 0x0;
    *(uint8_t*)0x7fff00200cc3 = 0x0;
    *(uint8_t*)0x7fff00200cc2 = 0x0;
    *(uint8_t*)0x7fff00200cc1 = 0x0;
    *(uint128_t*)0x7fff00200cc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200cdf = 0x0;
    *(uint8_t*)0x7fff00200cde = 0x0;
    *(uint8_t*)0x7fff00200cdd = 0x0;
    *(uint8_t*)0x7fff00200cdc = 0x0;
    *(uint8_t*)0x7fff00200cdb = 0x0;
    *(uint8_t*)0x7fff00200cda = 0x0;
    *(uint8_t*)0x7fff00200cd9 = 0x0;
    *(uint8_t*)0x7fff00200cd8 = 0x0;
    *(uint8_t*)0x7fff00200cd7 = 0x0;
    *(uint8_t*)0x7fff00200cd6 = 0x0;
    *(uint8_t*)0x7fff00200cd5 = 0x0;
    *(uint8_t*)0x7fff00200cd4 = 0x0;
    *(uint8_t*)0x7fff00200cd3 = 0x0;
    *(uint8_t*)0x7fff00200cd2 = 0x0;
    *(uint8_t*)0x7fff00200cd1 = 0x0;
    *(uint128_t*)0x7fff00200cd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200cef = 0x0;
    *(uint8_t*)0x7fff00200cee = 0x0;
    *(uint8_t*)0x7fff00200ced = 0x0;
    *(uint8_t*)0x7fff00200cec = 0x0;
    *(uint8_t*)0x7fff00200ceb = 0x0;
    *(uint8_t*)0x7fff00200cea = 0x0;
    *(uint8_t*)0x7fff00200ce9 = 0x0;
    *(uint8_t*)0x7fff00200ce8 = 0x0;
    *(uint8_t*)0x7fff00200ce7 = 0x0;
    *(uint8_t*)0x7fff00200ce6 = 0x0;
    *(uint8_t*)0x7fff00200ce5 = 0x0;
    *(uint8_t*)0x7fff00200ce4 = 0x0;
    *(uint8_t*)0x7fff00200ce3 = 0x0;
    *(uint8_t*)0x7fff00200ce2 = 0x0;
    *(uint8_t*)0x7fff00200ce1 = 0x0;
    *(uint128_t*)0x7fff00200ce0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200cff = 0x0;
    *(uint8_t*)0x7fff00200cfe = 0x0;
    *(uint8_t*)0x7fff00200cfd = 0x0;
    *(uint8_t*)0x7fff00200cfc = 0x0;
    *(uint8_t*)0x7fff00200cfb = 0x0;
    *(uint8_t*)0x7fff00200cfa = 0x0;
    *(uint8_t*)0x7fff00200cf9 = 0x0;
    *(uint8_t*)0x7fff00200cf8 = 0x0;
    *(uint8_t*)0x7fff00200cf7 = 0x0;
    *(uint8_t*)0x7fff00200cf6 = 0x0;
    *(uint8_t*)0x7fff00200cf5 = 0x0;
    *(uint8_t*)0x7fff00200cf4 = 0x0;
    *(uint8_t*)0x7fff00200cf3 = 0x0;
    *(uint8_t*)0x7fff00200cf2 = 0x0;
    *(uint8_t*)0x7fff00200cf1 = 0x0;
    *(uint128_t*)0x7fff00200cf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200d0f = 0x0;
    *(uint8_t*)0x7fff00200d0e = 0x0;
    *(uint8_t*)0x7fff00200d0d = 0x0;
    *(uint8_t*)0x7fff00200d0c = 0x0;
    *(uint8_t*)0x7fff00200d0b = 0x0;
    *(uint8_t*)0x7fff00200d0a = 0x0;
    *(uint8_t*)0x7fff00200d09 = 0x0;
    *(uint8_t*)0x7fff00200d08 = 0x0;
    *(uint8_t*)0x7fff00200d07 = 0x0;
    *(uint8_t*)0x7fff00200d06 = 0x0;
    *(uint8_t*)0x7fff00200d05 = 0x0;
    *(uint8_t*)0x7fff00200d04 = 0x0;
    *(uint8_t*)0x7fff00200d03 = 0x0;
    *(uint8_t*)0x7fff00200d02 = 0x0;
    *(uint8_t*)0x7fff00200d01 = 0x0;
    *(uint128_t*)0x7fff00200d00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200d1f = 0x0;
    *(uint8_t*)0x7fff00200d1e = 0x0;
    *(uint8_t*)0x7fff00200d1d = 0x0;
    *(uint8_t*)0x7fff00200d1c = 0x0;
    *(uint8_t*)0x7fff00200d1b = 0x0;
    *(uint8_t*)0x7fff00200d1a = 0x0;
    *(uint8_t*)0x7fff00200d19 = 0x0;
    *(uint8_t*)0x7fff00200d18 = 0x0;
    *(uint8_t*)0x7fff00200d17 = 0x0;
    *(uint8_t*)0x7fff00200d16 = 0x0;
    *(uint8_t*)0x7fff00200d15 = 0x0;
    *(uint8_t*)0x7fff00200d14 = 0x0;
    *(uint8_t*)0x7fff00200d13 = 0x0;
    *(uint8_t*)0x7fff00200d12 = 0x0;
    *(uint8_t*)0x7fff00200d11 = 0x0;
    *(uint128_t*)0x7fff00200d10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200d2f = 0x0;
    *(uint8_t*)0x7fff00200d2e = 0x0;
    *(uint8_t*)0x7fff00200d2d = 0x0;
    *(uint8_t*)0x7fff00200d2c = 0x0;
    *(uint8_t*)0x7fff00200d2b = 0x0;
    *(uint8_t*)0x7fff00200d2a = 0x0;
    *(uint8_t*)0x7fff00200d29 = 0x0;
    *(uint8_t*)0x7fff00200d28 = 0x0;
    *(uint8_t*)0x7fff00200d27 = 0x0;
    *(uint8_t*)0x7fff00200d26 = 0x0;
    *(uint8_t*)0x7fff00200d25 = 0x0;
    *(uint8_t*)0x7fff00200d24 = 0x0;
    *(uint8_t*)0x7fff00200d23 = 0x0;
    *(uint8_t*)0x7fff00200d22 = 0x0;
    *(uint8_t*)0x7fff00200d21 = 0x0;
    *(uint128_t*)0x7fff00200d20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200d3f = 0x0;
    *(uint8_t*)0x7fff00200d3e = 0x0;
    *(uint8_t*)0x7fff00200d3d = 0x0;
    *(uint8_t*)0x7fff00200d3c = 0x0;
    *(uint8_t*)0x7fff00200d3b = 0x0;
    *(uint8_t*)0x7fff00200d3a = 0x0;
    *(uint8_t*)0x7fff00200d39 = 0x0;
    *(uint8_t*)0x7fff00200d38 = 0x0;
    *(uint8_t*)0x7fff00200d37 = 0x0;
    *(uint8_t*)0x7fff00200d36 = 0x0;
    *(uint8_t*)0x7fff00200d35 = 0x0;
    *(uint8_t*)0x7fff00200d34 = 0x0;
    *(uint8_t*)0x7fff00200d33 = 0x0;
    *(uint8_t*)0x7fff00200d32 = 0x0;
    *(uint8_t*)0x7fff00200d31 = 0x0;
    *(uint128_t*)0x7fff00200d30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t400;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200d4f = 0x0;
    *(uint8_t*)0x7fff00200d4e = 0x0;
    *(uint8_t*)0x7fff00200d4d = 0x0;
    *(uint8_t*)0x7fff00200d4c = 0x0;
    *(uint8_t*)0x7fff00200d4b = 0x0;
    *(uint8_t*)0x7fff00200d4a = 0x0;
    *(uint8_t*)0x7fff00200d49 = 0x0;
    *(uint8_t*)0x7fff00200d48 = 0x0;
    *(uint8_t*)0x7fff00200d47 = 0x0;
    *(uint8_t*)0x7fff00200d46 = 0x0;
    *(uint8_t*)0x7fff00200d45 = 0x0;
    *(uint8_t*)0x7fff00200d44 = 0x0;
    *(uint8_t*)0x7fff00200d43 = 0x0;
    *(uint8_t*)0x7fff00200d42 = 0x0;
    *(uint8_t*)0x7fff00200d41 = 0x0;
    *(uint128_t*)0x7fff00200d40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200d5f = 0x0;
    *(uint8_t*)0x7fff00200d5e = 0x0;
    *(uint8_t*)0x7fff00200d5d = 0x0;
    *(uint8_t*)0x7fff00200d5c = 0x0;
    *(uint8_t*)0x7fff00200d5b = 0x0;
    *(uint8_t*)0x7fff00200d5a = 0x0;
    *(uint8_t*)0x7fff00200d59 = 0x0;
    *(uint8_t*)0x7fff00200d58 = 0x0;
    *(uint8_t*)0x7fff00200d57 = 0x0;
    *(uint8_t*)0x7fff00200d56 = 0x0;
    *(uint8_t*)0x7fff00200d55 = 0x0;
    *(uint8_t*)0x7fff00200d54 = 0x0;
    *(uint8_t*)0x7fff00200d53 = 0x0;
    *(uint8_t*)0x7fff00200d52 = 0x0;
    *(uint8_t*)0x7fff00200d51 = 0x0;
    *(uint128_t*)0x7fff00200d50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200d6f = 0x0;
    *(uint8_t*)0x7fff00200d6e = 0x0;
    *(uint8_t*)0x7fff00200d6d = 0x0;
    *(uint8_t*)0x7fff00200d6c = 0x0;
    *(uint8_t*)0x7fff00200d6b = 0x0;
    *(uint8_t*)0x7fff00200d6a = 0x0;
    *(uint8_t*)0x7fff00200d69 = 0x0;
    *(uint8_t*)0x7fff00200d68 = 0x0;
    *(uint8_t*)0x7fff00200d67 = 0x0;
    *(uint8_t*)0x7fff00200d66 = 0x0;
    *(uint8_t*)0x7fff00200d65 = 0x0;
    *(uint8_t*)0x7fff00200d64 = 0x0;
    *(uint8_t*)0x7fff00200d63 = 0x0;
    *(uint8_t*)0x7fff00200d62 = 0x0;
    *(uint8_t*)0x7fff00200d61 = 0x0;
    *(uint128_t*)0x7fff00200d60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200d7f = 0x0;
    *(uint8_t*)0x7fff00200d7e = 0x0;
    *(uint8_t*)0x7fff00200d7d = 0x0;
    *(uint8_t*)0x7fff00200d7c = 0x0;
    *(uint8_t*)0x7fff00200d7b = 0x0;
    *(uint8_t*)0x7fff00200d7a = 0x0;
    *(uint8_t*)0x7fff00200d79 = 0x0;
    *(uint8_t*)0x7fff00200d78 = 0x0;
    *(uint8_t*)0x7fff00200d77 = 0x0;
    *(uint8_t*)0x7fff00200d76 = 0x0;
    *(uint8_t*)0x7fff00200d75 = 0x0;
    *(uint8_t*)0x7fff00200d74 = 0x0;
    *(uint8_t*)0x7fff00200d73 = 0x0;
    *(uint8_t*)0x7fff00200d72 = 0x0;
    *(uint8_t*)0x7fff00200d71 = 0x0;
    *(uint128_t*)0x7fff00200d70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200d8f = 0x0;
    *(uint8_t*)0x7fff00200d8e = 0x0;
    *(uint8_t*)0x7fff00200d8d = 0x0;
    *(uint8_t*)0x7fff00200d8c = 0x0;
    *(uint8_t*)0x7fff00200d8b = 0x0;
    *(uint8_t*)0x7fff00200d8a = 0x0;
    *(uint8_t*)0x7fff00200d89 = 0x0;
    *(uint8_t*)0x7fff00200d88 = 0x0;
    *(uint8_t*)0x7fff00200d87 = 0x0;
    *(uint8_t*)0x7fff00200d86 = 0x0;
    *(uint8_t*)0x7fff00200d85 = 0x0;
    *(uint8_t*)0x7fff00200d84 = 0x0;
    *(uint8_t*)0x7fff00200d83 = 0x0;
    *(uint8_t*)0x7fff00200d82 = 0x0;
    *(uint8_t*)0x7fff00200d81 = 0x0;
    *(uint128_t*)0x7fff00200d80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200d9f = 0x0;
    *(uint8_t*)0x7fff00200d9e = 0x0;
    *(uint8_t*)0x7fff00200d9d = 0x0;
    *(uint8_t*)0x7fff00200d9c = 0x0;
    *(uint8_t*)0x7fff00200d9b = 0x0;
    *(uint8_t*)0x7fff00200d9a = 0x0;
    *(uint8_t*)0x7fff00200d99 = 0x0;
    *(uint8_t*)0x7fff00200d98 = 0x0;
    *(uint8_t*)0x7fff00200d97 = 0x0;
    *(uint8_t*)0x7fff00200d96 = 0x0;
    *(uint8_t*)0x7fff00200d95 = 0x0;
    *(uint8_t*)0x7fff00200d94 = 0x0;
    *(uint8_t*)0x7fff00200d93 = 0x0;
    *(uint8_t*)0x7fff00200d92 = 0x0;
    *(uint8_t*)0x7fff00200d91 = 0x0;
    *(uint128_t*)0x7fff00200d90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200daf = 0x0;
    *(uint8_t*)0x7fff00200dae = 0x0;
    *(uint8_t*)0x7fff00200dad = 0x0;
    *(uint8_t*)0x7fff00200dac = 0x0;
    *(uint8_t*)0x7fff00200dab = 0x0;
    *(uint8_t*)0x7fff00200daa = 0x0;
    *(uint8_t*)0x7fff00200da9 = 0x0;
    *(uint8_t*)0x7fff00200da8 = 0x0;
    *(uint8_t*)0x7fff00200da7 = 0x0;
    *(uint8_t*)0x7fff00200da6 = 0x0;
    *(uint8_t*)0x7fff00200da5 = 0x0;
    *(uint8_t*)0x7fff00200da4 = 0x0;
    *(uint8_t*)0x7fff00200da3 = 0x0;
    *(uint8_t*)0x7fff00200da2 = 0x0;
    *(uint8_t*)0x7fff00200da1 = 0x0;
    *(uint128_t*)0x7fff00200da0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200dbf = 0x0;
    *(uint8_t*)0x7fff00200dbe = 0x0;
    *(uint8_t*)0x7fff00200dbd = 0x0;
    *(uint8_t*)0x7fff00200dbc = 0x0;
    *(uint8_t*)0x7fff00200dbb = 0x0;
    *(uint8_t*)0x7fff00200dba = 0x0;
    *(uint8_t*)0x7fff00200db9 = 0x0;
    *(uint8_t*)0x7fff00200db8 = 0x0;
    *(uint8_t*)0x7fff00200db7 = 0x0;
    *(uint8_t*)0x7fff00200db6 = 0x0;
    *(uint8_t*)0x7fff00200db5 = 0x0;
    *(uint8_t*)0x7fff00200db4 = 0x0;
    *(uint8_t*)0x7fff00200db3 = 0x0;
    *(uint8_t*)0x7fff00200db2 = 0x0;
    *(uint8_t*)0x7fff00200db1 = 0x0;
    *(uint128_t*)0x7fff00200db0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t402;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200dcf = 0x0;
    *(uint8_t*)0x7fff00200dce = 0x0;
    *(uint8_t*)0x7fff00200dcd = 0x0;
    *(uint8_t*)0x7fff00200dcc = 0x0;
    *(uint8_t*)0x7fff00200dcb = 0x0;
    *(uint8_t*)0x7fff00200dca = 0x0;
    *(uint8_t*)0x7fff00200dc9 = 0x0;
    *(uint8_t*)0x7fff00200dc8 = 0x0;
    *(uint8_t*)0x7fff00200dc7 = 0x0;
    *(uint8_t*)0x7fff00200dc6 = 0x0;
    *(uint8_t*)0x7fff00200dc5 = 0x0;
    *(uint8_t*)0x7fff00200dc4 = 0x0;
    *(uint8_t*)0x7fff00200dc3 = 0x0;
    *(uint8_t*)0x7fff00200dc2 = 0x0;
    *(uint8_t*)0x7fff00200dc1 = 0x0;
    *(uint128_t*)0x7fff00200dc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200ddf = 0x0;
    *(uint8_t*)0x7fff00200dde = 0x0;
    *(uint8_t*)0x7fff00200ddd = 0x0;
    *(uint8_t*)0x7fff00200ddc = 0x0;
    *(uint8_t*)0x7fff00200ddb = 0x0;
    *(uint8_t*)0x7fff00200dda = 0x0;
    *(uint8_t*)0x7fff00200dd9 = 0x0;
    *(uint8_t*)0x7fff00200dd8 = 0x0;
    *(uint8_t*)0x7fff00200dd7 = 0x0;
    *(uint8_t*)0x7fff00200dd6 = 0x0;
    *(uint8_t*)0x7fff00200dd5 = 0x0;
    *(uint8_t*)0x7fff00200dd4 = 0x0;
    *(uint8_t*)0x7fff00200dd3 = 0x0;
    *(uint8_t*)0x7fff00200dd2 = 0x0;
    *(uint8_t*)0x7fff00200dd1 = 0x0;
    *(uint128_t*)0x7fff00200dd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200def = 0x0;
    *(uint8_t*)0x7fff00200dee = 0x0;
    *(uint8_t*)0x7fff00200ded = 0x0;
    *(uint8_t*)0x7fff00200dec = 0x0;
    *(uint8_t*)0x7fff00200deb = 0x0;
    *(uint8_t*)0x7fff00200dea = 0x0;
    *(uint8_t*)0x7fff00200de9 = 0x0;
    *(uint8_t*)0x7fff00200de8 = 0x0;
    *(uint8_t*)0x7fff00200de7 = 0x0;
    *(uint8_t*)0x7fff00200de6 = 0x0;
    *(uint8_t*)0x7fff00200de5 = 0x0;
    *(uint8_t*)0x7fff00200de4 = 0x0;
    *(uint8_t*)0x7fff00200de3 = 0x0;
    *(uint8_t*)0x7fff00200de2 = 0x0;
    *(uint8_t*)0x7fff00200de1 = 0x0;
    *(uint128_t*)0x7fff00200de0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200dff = 0x0;
    *(uint8_t*)0x7fff00200dfe = 0x0;
    *(uint8_t*)0x7fff00200dfd = 0x0;
    *(uint8_t*)0x7fff00200dfc = 0x0;
    *(uint8_t*)0x7fff00200dfb = 0x0;
    *(uint8_t*)0x7fff00200dfa = 0x0;
    *(uint8_t*)0x7fff00200df9 = 0x0;
    *(uint8_t*)0x7fff00200df8 = 0x0;
    *(uint8_t*)0x7fff00200df7 = 0x0;
    *(uint8_t*)0x7fff00200df6 = 0x0;
    *(uint8_t*)0x7fff00200df5 = 0x0;
    *(uint8_t*)0x7fff00200df4 = 0x0;
    *(uint8_t*)0x7fff00200df3 = 0x0;
    *(uint8_t*)0x7fff00200df2 = 0x0;
    *(uint8_t*)0x7fff00200df1 = 0x0;
    *(uint128_t*)0x7fff00200df0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200e0f = 0x0;
    *(uint8_t*)0x7fff00200e0e = 0x0;
    *(uint8_t*)0x7fff00200e0d = 0x0;
    *(uint8_t*)0x7fff00200e0c = 0x0;
    *(uint8_t*)0x7fff00200e0b = 0x0;
    *(uint8_t*)0x7fff00200e0a = 0x0;
    *(uint8_t*)0x7fff00200e09 = 0x0;
    *(uint8_t*)0x7fff00200e08 = 0x0;
    *(uint8_t*)0x7fff00200e07 = 0x0;
    *(uint8_t*)0x7fff00200e06 = 0x0;
    *(uint8_t*)0x7fff00200e05 = 0x0;
    *(uint8_t*)0x7fff00200e04 = 0x0;
    *(uint8_t*)0x7fff00200e03 = 0x0;
    *(uint8_t*)0x7fff00200e02 = 0x0;
    *(uint8_t*)0x7fff00200e01 = 0x0;
    *(uint128_t*)0x7fff00200e00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200e1f = 0x0;
    *(uint8_t*)0x7fff00200e1e = 0x0;
    *(uint8_t*)0x7fff00200e1d = 0x0;
    *(uint8_t*)0x7fff00200e1c = 0x0;
    *(uint8_t*)0x7fff00200e1b = 0x0;
    *(uint8_t*)0x7fff00200e1a = 0x0;
    *(uint8_t*)0x7fff00200e19 = 0x0;
    *(uint8_t*)0x7fff00200e18 = 0x0;
    *(uint8_t*)0x7fff00200e17 = 0x0;
    *(uint8_t*)0x7fff00200e16 = 0x0;
    *(uint8_t*)0x7fff00200e15 = 0x0;
    *(uint8_t*)0x7fff00200e14 = 0x0;
    *(uint8_t*)0x7fff00200e13 = 0x0;
    *(uint8_t*)0x7fff00200e12 = 0x0;
    *(uint8_t*)0x7fff00200e11 = 0x0;
    *(uint128_t*)0x7fff00200e10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200e2f = 0x0;
    *(uint8_t*)0x7fff00200e2e = 0x0;
    *(uint8_t*)0x7fff00200e2d = 0x0;
    *(uint8_t*)0x7fff00200e2c = 0x0;
    *(uint8_t*)0x7fff00200e2b = 0x0;
    *(uint8_t*)0x7fff00200e2a = 0x0;
    *(uint8_t*)0x7fff00200e29 = 0x0;
    *(uint8_t*)0x7fff00200e28 = 0x0;
    *(uint8_t*)0x7fff00200e27 = 0x0;
    *(uint8_t*)0x7fff00200e26 = 0x0;
    *(uint8_t*)0x7fff00200e25 = 0x0;
    *(uint8_t*)0x7fff00200e24 = 0x0;
    *(uint8_t*)0x7fff00200e23 = 0x0;
    *(uint8_t*)0x7fff00200e22 = 0x0;
    *(uint8_t*)0x7fff00200e21 = 0x0;
    *(uint128_t*)0x7fff00200e20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200e3f = 0x0;
    *(uint8_t*)0x7fff00200e3e = 0x0;
    *(uint8_t*)0x7fff00200e3d = 0x0;
    *(uint8_t*)0x7fff00200e3c = 0x0;
    *(uint8_t*)0x7fff00200e3b = 0x0;
    *(uint8_t*)0x7fff00200e3a = 0x0;
    *(uint8_t*)0x7fff00200e39 = 0x0;
    *(uint8_t*)0x7fff00200e38 = 0x0;
    *(uint8_t*)0x7fff00200e37 = 0x0;
    *(uint8_t*)0x7fff00200e36 = 0x0;
    *(uint8_t*)0x7fff00200e35 = 0x0;
    *(uint8_t*)0x7fff00200e34 = 0x0;
    *(uint8_t*)0x7fff00200e33 = 0x0;
    *(uint8_t*)0x7fff00200e32 = 0x0;
    *(uint8_t*)0x7fff00200e31 = 0x0;
    *(uint128_t*)0x7fff00200e30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t404;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200e4f = 0x0;
    *(uint8_t*)0x7fff00200e4e = 0x0;
    *(uint8_t*)0x7fff00200e4d = 0x0;
    *(uint8_t*)0x7fff00200e4c = 0x0;
    *(uint8_t*)0x7fff00200e4b = 0x0;
    *(uint8_t*)0x7fff00200e4a = 0x0;
    *(uint8_t*)0x7fff00200e49 = 0x0;
    *(uint8_t*)0x7fff00200e48 = 0x0;
    *(uint8_t*)0x7fff00200e47 = 0x0;
    *(uint8_t*)0x7fff00200e46 = 0x0;
    *(uint8_t*)0x7fff00200e45 = 0x0;
    *(uint8_t*)0x7fff00200e44 = 0x0;
    *(uint8_t*)0x7fff00200e43 = 0x0;
    *(uint8_t*)0x7fff00200e42 = 0x0;
    *(uint8_t*)0x7fff00200e41 = 0x0;
    *(uint128_t*)0x7fff00200e40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200e5f = 0x0;
    *(uint8_t*)0x7fff00200e5e = 0x0;
    *(uint8_t*)0x7fff00200e5d = 0x0;
    *(uint8_t*)0x7fff00200e5c = 0x0;
    *(uint8_t*)0x7fff00200e5b = 0x0;
    *(uint8_t*)0x7fff00200e5a = 0x0;
    *(uint8_t*)0x7fff00200e59 = 0x0;
    *(uint8_t*)0x7fff00200e58 = 0x0;
    *(uint8_t*)0x7fff00200e57 = 0x0;
    *(uint8_t*)0x7fff00200e56 = 0x0;
    *(uint8_t*)0x7fff00200e55 = 0x0;
    *(uint8_t*)0x7fff00200e54 = 0x0;
    *(uint8_t*)0x7fff00200e53 = 0x0;
    *(uint8_t*)0x7fff00200e52 = 0x0;
    *(uint8_t*)0x7fff00200e51 = 0x0;
    *(uint128_t*)0x7fff00200e50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200e6f = 0x0;
    *(uint8_t*)0x7fff00200e6e = 0x0;
    *(uint8_t*)0x7fff00200e6d = 0x0;
    *(uint8_t*)0x7fff00200e6c = 0x0;
    *(uint8_t*)0x7fff00200e6b = 0x0;
    *(uint8_t*)0x7fff00200e6a = 0x0;
    *(uint8_t*)0x7fff00200e69 = 0x0;
    *(uint8_t*)0x7fff00200e68 = 0x0;
    *(uint8_t*)0x7fff00200e67 = 0x0;
    *(uint8_t*)0x7fff00200e66 = 0x0;
    *(uint8_t*)0x7fff00200e65 = 0x0;
    *(uint8_t*)0x7fff00200e64 = 0x0;
    *(uint8_t*)0x7fff00200e63 = 0x0;
    *(uint8_t*)0x7fff00200e62 = 0x0;
    *(uint8_t*)0x7fff00200e61 = 0x0;
    *(uint128_t*)0x7fff00200e60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200e7f = 0x0;
    *(uint8_t*)0x7fff00200e7e = 0x0;
    *(uint8_t*)0x7fff00200e7d = 0x0;
    *(uint8_t*)0x7fff00200e7c = 0x0;
    *(uint8_t*)0x7fff00200e7b = 0x0;
    *(uint8_t*)0x7fff00200e7a = 0x0;
    *(uint8_t*)0x7fff00200e79 = 0x0;
    *(uint8_t*)0x7fff00200e78 = 0x0;
    *(uint8_t*)0x7fff00200e77 = 0x0;
    *(uint8_t*)0x7fff00200e76 = 0x0;
    *(uint8_t*)0x7fff00200e75 = 0x0;
    *(uint8_t*)0x7fff00200e74 = 0x0;
    *(uint8_t*)0x7fff00200e73 = 0x0;
    *(uint8_t*)0x7fff00200e72 = 0x0;
    *(uint8_t*)0x7fff00200e71 = 0x0;
    *(uint128_t*)0x7fff00200e70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200e8f = 0x0;
    *(uint8_t*)0x7fff00200e8e = 0x0;
    *(uint8_t*)0x7fff00200e8d = 0x0;
    *(uint8_t*)0x7fff00200e8c = 0x0;
    *(uint8_t*)0x7fff00200e8b = 0x0;
    *(uint8_t*)0x7fff00200e8a = 0x0;
    *(uint8_t*)0x7fff00200e89 = 0x0;
    *(uint8_t*)0x7fff00200e88 = 0x0;
    *(uint8_t*)0x7fff00200e87 = 0x0;
    *(uint8_t*)0x7fff00200e86 = 0x0;
    *(uint8_t*)0x7fff00200e85 = 0x0;
    *(uint8_t*)0x7fff00200e84 = 0x0;
    *(uint8_t*)0x7fff00200e83 = 0x0;
    *(uint8_t*)0x7fff00200e82 = 0x0;
    *(uint8_t*)0x7fff00200e81 = 0x0;
    *(uint128_t*)0x7fff00200e80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200e9f = 0x0;
    *(uint8_t*)0x7fff00200e9e = 0x0;
    *(uint8_t*)0x7fff00200e9d = 0x0;
    *(uint8_t*)0x7fff00200e9c = 0x0;
    *(uint8_t*)0x7fff00200e9b = 0x0;
    *(uint8_t*)0x7fff00200e9a = 0x0;
    *(uint8_t*)0x7fff00200e99 = 0x0;
    *(uint8_t*)0x7fff00200e98 = 0x0;
    *(uint8_t*)0x7fff00200e97 = 0x0;
    *(uint8_t*)0x7fff00200e96 = 0x0;
    *(uint8_t*)0x7fff00200e95 = 0x0;
    *(uint8_t*)0x7fff00200e94 = 0x0;
    *(uint8_t*)0x7fff00200e93 = 0x0;
    *(uint8_t*)0x7fff00200e92 = 0x0;
    *(uint8_t*)0x7fff00200e91 = 0x0;
    *(uint128_t*)0x7fff00200e90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200eaf = 0x0;
    *(uint8_t*)0x7fff00200eae = 0x0;
    *(uint8_t*)0x7fff00200ead = 0x0;
    *(uint8_t*)0x7fff00200eac = 0x0;
    *(uint8_t*)0x7fff00200eab = 0x0;
    *(uint8_t*)0x7fff00200eaa = 0x0;
    *(uint8_t*)0x7fff00200ea9 = 0x0;
    *(uint8_t*)0x7fff00200ea8 = 0x0;
    *(uint8_t*)0x7fff00200ea7 = 0x0;
    *(uint8_t*)0x7fff00200ea6 = 0x0;
    *(uint8_t*)0x7fff00200ea5 = 0x0;
    *(uint8_t*)0x7fff00200ea4 = 0x0;
    *(uint8_t*)0x7fff00200ea3 = 0x0;
    *(uint8_t*)0x7fff00200ea2 = 0x0;
    *(uint8_t*)0x7fff00200ea1 = 0x0;
    *(uint128_t*)0x7fff00200ea0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200ebf = 0x0;
    *(uint8_t*)0x7fff00200ebe = 0x0;
    *(uint8_t*)0x7fff00200ebd = 0x0;
    *(uint8_t*)0x7fff00200ebc = 0x0;
    *(uint8_t*)0x7fff00200ebb = 0x0;
    *(uint8_t*)0x7fff00200eba = 0x0;
    *(uint8_t*)0x7fff00200eb9 = 0x0;
    *(uint8_t*)0x7fff00200eb8 = 0x0;
    *(uint8_t*)0x7fff00200eb7 = 0x0;
    *(uint8_t*)0x7fff00200eb6 = 0x0;
    *(uint8_t*)0x7fff00200eb5 = 0x0;
    *(uint8_t*)0x7fff00200eb4 = 0x0;
    *(uint8_t*)0x7fff00200eb3 = 0x0;
    *(uint8_t*)0x7fff00200eb2 = 0x0;
    *(uint8_t*)0x7fff00200eb1 = 0x0;
    *(uint128_t*)0x7fff00200eb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t406;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200ecf = 0x0;
    *(uint8_t*)0x7fff00200ece = 0x0;
    *(uint8_t*)0x7fff00200ecd = 0x0;
    *(uint8_t*)0x7fff00200ecc = 0x0;
    *(uint8_t*)0x7fff00200ecb = 0x0;
    *(uint8_t*)0x7fff00200eca = 0x0;
    *(uint8_t*)0x7fff00200ec9 = 0x0;
    *(uint8_t*)0x7fff00200ec8 = 0x0;
    *(uint8_t*)0x7fff00200ec7 = 0x0;
    *(uint8_t*)0x7fff00200ec6 = 0x0;
    *(uint8_t*)0x7fff00200ec5 = 0x0;
    *(uint8_t*)0x7fff00200ec4 = 0x0;
    *(uint8_t*)0x7fff00200ec3 = 0x0;
    *(uint8_t*)0x7fff00200ec2 = 0x0;
    *(uint8_t*)0x7fff00200ec1 = 0x0;
    *(uint128_t*)0x7fff00200ec0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200edf = 0x0;
    *(uint8_t*)0x7fff00200ede = 0x0;
    *(uint8_t*)0x7fff00200edd = 0x0;
    *(uint8_t*)0x7fff00200edc = 0x0;
    *(uint8_t*)0x7fff00200edb = 0x0;
    *(uint8_t*)0x7fff00200eda = 0x0;
    *(uint8_t*)0x7fff00200ed9 = 0x0;
    *(uint8_t*)0x7fff00200ed8 = 0x0;
    *(uint8_t*)0x7fff00200ed7 = 0x0;
    *(uint8_t*)0x7fff00200ed6 = 0x0;
    *(uint8_t*)0x7fff00200ed5 = 0x0;
    *(uint8_t*)0x7fff00200ed4 = 0x0;
    *(uint8_t*)0x7fff00200ed3 = 0x0;
    *(uint8_t*)0x7fff00200ed2 = 0x0;
    *(uint8_t*)0x7fff00200ed1 = 0x0;
    *(uint128_t*)0x7fff00200ed0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200eef = 0x0;
    *(uint8_t*)0x7fff00200eee = 0x0;
    *(uint8_t*)0x7fff00200eed = 0x0;
    *(uint8_t*)0x7fff00200eec = 0x0;
    *(uint8_t*)0x7fff00200eeb = 0x0;
    *(uint8_t*)0x7fff00200eea = 0x0;
    *(uint8_t*)0x7fff00200ee9 = 0x0;
    *(uint8_t*)0x7fff00200ee8 = 0x0;
    *(uint8_t*)0x7fff00200ee7 = 0x0;
    *(uint8_t*)0x7fff00200ee6 = 0x0;
    *(uint8_t*)0x7fff00200ee5 = 0x0;
    *(uint8_t*)0x7fff00200ee4 = 0x0;
    *(uint8_t*)0x7fff00200ee3 = 0x0;
    *(uint8_t*)0x7fff00200ee2 = 0x0;
    *(uint8_t*)0x7fff00200ee1 = 0x0;
    *(uint128_t*)0x7fff00200ee0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200eff = 0x0;
    *(uint8_t*)0x7fff00200efe = 0x0;
    *(uint8_t*)0x7fff00200efd = 0x0;
    *(uint8_t*)0x7fff00200efc = 0x0;
    *(uint8_t*)0x7fff00200efb = 0x0;
    *(uint8_t*)0x7fff00200efa = 0x0;
    *(uint8_t*)0x7fff00200ef9 = 0x0;
    *(uint8_t*)0x7fff00200ef8 = 0x0;
    *(uint8_t*)0x7fff00200ef7 = 0x0;
    *(uint8_t*)0x7fff00200ef6 = 0x0;
    *(uint8_t*)0x7fff00200ef5 = 0x0;
    *(uint8_t*)0x7fff00200ef4 = 0x0;
    *(uint8_t*)0x7fff00200ef3 = 0x0;
    *(uint8_t*)0x7fff00200ef2 = 0x0;
    *(uint8_t*)0x7fff00200ef1 = 0x0;
    *(uint128_t*)0x7fff00200ef0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200f0f = 0x0;
    *(uint8_t*)0x7fff00200f0e = 0x0;
    *(uint8_t*)0x7fff00200f0d = 0x0;
    *(uint8_t*)0x7fff00200f0c = 0x0;
    *(uint8_t*)0x7fff00200f0b = 0x0;
    *(uint8_t*)0x7fff00200f0a = 0x0;
    *(uint8_t*)0x7fff00200f09 = 0x0;
    *(uint8_t*)0x7fff00200f08 = 0x0;
    *(uint8_t*)0x7fff00200f07 = 0x0;
    *(uint8_t*)0x7fff00200f06 = 0x0;
    *(uint8_t*)0x7fff00200f05 = 0x0;
    *(uint8_t*)0x7fff00200f04 = 0x0;
    *(uint8_t*)0x7fff00200f03 = 0x0;
    *(uint8_t*)0x7fff00200f02 = 0x0;
    *(uint8_t*)0x7fff00200f01 = 0x0;
    *(uint128_t*)0x7fff00200f00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200f1f = 0x0;
    *(uint8_t*)0x7fff00200f1e = 0x0;
    *(uint8_t*)0x7fff00200f1d = 0x0;
    *(uint8_t*)0x7fff00200f1c = 0x0;
    *(uint8_t*)0x7fff00200f1b = 0x0;
    *(uint8_t*)0x7fff00200f1a = 0x0;
    *(uint8_t*)0x7fff00200f19 = 0x0;
    *(uint8_t*)0x7fff00200f18 = 0x0;
    *(uint8_t*)0x7fff00200f17 = 0x0;
    *(uint8_t*)0x7fff00200f16 = 0x0;
    *(uint8_t*)0x7fff00200f15 = 0x0;
    *(uint8_t*)0x7fff00200f14 = 0x0;
    *(uint8_t*)0x7fff00200f13 = 0x0;
    *(uint8_t*)0x7fff00200f12 = 0x0;
    *(uint8_t*)0x7fff00200f11 = 0x0;
    *(uint128_t*)0x7fff00200f10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200f2f = 0x0;
    *(uint8_t*)0x7fff00200f2e = 0x0;
    *(uint8_t*)0x7fff00200f2d = 0x0;
    *(uint8_t*)0x7fff00200f2c = 0x0;
    *(uint8_t*)0x7fff00200f2b = 0x0;
    *(uint8_t*)0x7fff00200f2a = 0x0;
    *(uint8_t*)0x7fff00200f29 = 0x0;
    *(uint8_t*)0x7fff00200f28 = 0x0;
    *(uint8_t*)0x7fff00200f27 = 0x0;
    *(uint8_t*)0x7fff00200f26 = 0x0;
    *(uint8_t*)0x7fff00200f25 = 0x0;
    *(uint8_t*)0x7fff00200f24 = 0x0;
    *(uint8_t*)0x7fff00200f23 = 0x0;
    *(uint8_t*)0x7fff00200f22 = 0x0;
    *(uint8_t*)0x7fff00200f21 = 0x0;
    *(uint128_t*)0x7fff00200f20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200f3f = 0x0;
    *(uint8_t*)0x7fff00200f3e = 0x0;
    *(uint8_t*)0x7fff00200f3d = 0x0;
    *(uint8_t*)0x7fff00200f3c = 0x0;
    *(uint8_t*)0x7fff00200f3b = 0x0;
    *(uint8_t*)0x7fff00200f3a = 0x0;
    *(uint8_t*)0x7fff00200f39 = 0x0;
    *(uint8_t*)0x7fff00200f38 = 0x0;
    *(uint8_t*)0x7fff00200f37 = 0x0;
    *(uint8_t*)0x7fff00200f36 = 0x0;
    *(uint8_t*)0x7fff00200f35 = 0x0;
    *(uint8_t*)0x7fff00200f34 = 0x0;
    *(uint8_t*)0x7fff00200f33 = 0x0;
    *(uint8_t*)0x7fff00200f32 = 0x0;
    *(uint8_t*)0x7fff00200f31 = 0x0;
    *(uint128_t*)0x7fff00200f30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t408;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200f4f = 0x0;
    *(uint8_t*)0x7fff00200f4e = 0x0;
    *(uint8_t*)0x7fff00200f4d = 0x0;
    *(uint8_t*)0x7fff00200f4c = 0x0;
    *(uint8_t*)0x7fff00200f4b = 0x0;
    *(uint8_t*)0x7fff00200f4a = 0x0;
    *(uint8_t*)0x7fff00200f49 = 0x0;
    *(uint8_t*)0x7fff00200f48 = 0x0;
    *(uint8_t*)0x7fff00200f47 = 0x0;
    *(uint8_t*)0x7fff00200f46 = 0x0;
    *(uint8_t*)0x7fff00200f45 = 0x0;
    *(uint8_t*)0x7fff00200f44 = 0x0;
    *(uint8_t*)0x7fff00200f43 = 0x0;
    *(uint8_t*)0x7fff00200f42 = 0x0;
    *(uint8_t*)0x7fff00200f41 = 0x0;
    *(uint128_t*)0x7fff00200f40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200f5f = 0x0;
    *(uint8_t*)0x7fff00200f5e = 0x0;
    *(uint8_t*)0x7fff00200f5d = 0x0;
    *(uint8_t*)0x7fff00200f5c = 0x0;
    *(uint8_t*)0x7fff00200f5b = 0x0;
    *(uint8_t*)0x7fff00200f5a = 0x0;
    *(uint8_t*)0x7fff00200f59 = 0x0;
    *(uint8_t*)0x7fff00200f58 = 0x0;
    *(uint8_t*)0x7fff00200f57 = 0x0;
    *(uint8_t*)0x7fff00200f56 = 0x0;
    *(uint8_t*)0x7fff00200f55 = 0x0;
    *(uint8_t*)0x7fff00200f54 = 0x0;
    *(uint8_t*)0x7fff00200f53 = 0x0;
    *(uint8_t*)0x7fff00200f52 = 0x0;
    *(uint8_t*)0x7fff00200f51 = 0x0;
    *(uint128_t*)0x7fff00200f50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200f6f = 0x0;
    *(uint8_t*)0x7fff00200f6e = 0x0;
    *(uint8_t*)0x7fff00200f6d = 0x0;
    *(uint8_t*)0x7fff00200f6c = 0x0;
    *(uint8_t*)0x7fff00200f6b = 0x0;
    *(uint8_t*)0x7fff00200f6a = 0x0;
    *(uint8_t*)0x7fff00200f69 = 0x0;
    *(uint8_t*)0x7fff00200f68 = 0x0;
    *(uint8_t*)0x7fff00200f67 = 0x0;
    *(uint8_t*)0x7fff00200f66 = 0x0;
    *(uint8_t*)0x7fff00200f65 = 0x0;
    *(uint8_t*)0x7fff00200f64 = 0x0;
    *(uint8_t*)0x7fff00200f63 = 0x0;
    *(uint8_t*)0x7fff00200f62 = 0x0;
    *(uint8_t*)0x7fff00200f61 = 0x0;
    *(uint128_t*)0x7fff00200f60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200f7f = 0x0;
    *(uint8_t*)0x7fff00200f7e = 0x0;
    *(uint8_t*)0x7fff00200f7d = 0x0;
    *(uint8_t*)0x7fff00200f7c = 0x0;
    *(uint8_t*)0x7fff00200f7b = 0x0;
    *(uint8_t*)0x7fff00200f7a = 0x0;
    *(uint8_t*)0x7fff00200f79 = 0x0;
    *(uint8_t*)0x7fff00200f78 = 0x0;
    *(uint8_t*)0x7fff00200f77 = 0x0;
    *(uint8_t*)0x7fff00200f76 = 0x0;
    *(uint8_t*)0x7fff00200f75 = 0x0;
    *(uint8_t*)0x7fff00200f74 = 0x0;
    *(uint8_t*)0x7fff00200f73 = 0x0;
    *(uint8_t*)0x7fff00200f72 = 0x0;
    *(uint8_t*)0x7fff00200f71 = 0x0;
    *(uint128_t*)0x7fff00200f70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00200f8f = 0x0;
    *(uint8_t*)0x7fff00200f8e = 0x0;
    *(uint8_t*)0x7fff00200f8d = 0x0;
    *(uint8_t*)0x7fff00200f8c = 0x0;
    *(uint8_t*)0x7fff00200f8b = 0x0;
    *(uint8_t*)0x7fff00200f8a = 0x0;
    *(uint8_t*)0x7fff00200f89 = 0x0;
    *(uint8_t*)0x7fff00200f88 = 0x0;
    *(uint8_t*)0x7fff00200f87 = 0x0;
    *(uint8_t*)0x7fff00200f86 = 0x0;
    *(uint8_t*)0x7fff00200f85 = 0x0;
    *(uint8_t*)0x7fff00200f84 = 0x0;
    *(uint8_t*)0x7fff00200f83 = 0x0;
    *(uint8_t*)0x7fff00200f82 = 0x0;
    *(uint8_t*)0x7fff00200f81 = 0x0;
    *(uint128_t*)0x7fff00200f80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00200f9f = 0x0;
    *(uint8_t*)0x7fff00200f9e = 0x0;
    *(uint8_t*)0x7fff00200f9d = 0x0;
    *(uint8_t*)0x7fff00200f9c = 0x0;
    *(uint8_t*)0x7fff00200f9b = 0x0;
    *(uint8_t*)0x7fff00200f9a = 0x0;
    *(uint8_t*)0x7fff00200f99 = 0x0;
    *(uint8_t*)0x7fff00200f98 = 0x0;
    *(uint8_t*)0x7fff00200f97 = 0x0;
    *(uint8_t*)0x7fff00200f96 = 0x0;
    *(uint8_t*)0x7fff00200f95 = 0x0;
    *(uint8_t*)0x7fff00200f94 = 0x0;
    *(uint8_t*)0x7fff00200f93 = 0x0;
    *(uint8_t*)0x7fff00200f92 = 0x0;
    *(uint8_t*)0x7fff00200f91 = 0x0;
    *(uint128_t*)0x7fff00200f90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00200faf = 0x0;
    *(uint8_t*)0x7fff00200fae = 0x0;
    *(uint8_t*)0x7fff00200fad = 0x0;
    *(uint8_t*)0x7fff00200fac = 0x0;
    *(uint8_t*)0x7fff00200fab = 0x0;
    *(uint8_t*)0x7fff00200faa = 0x0;
    *(uint8_t*)0x7fff00200fa9 = 0x0;
    *(uint8_t*)0x7fff00200fa8 = 0x0;
    *(uint8_t*)0x7fff00200fa7 = 0x0;
    *(uint8_t*)0x7fff00200fa6 = 0x0;
    *(uint8_t*)0x7fff00200fa5 = 0x0;
    *(uint8_t*)0x7fff00200fa4 = 0x0;
    *(uint8_t*)0x7fff00200fa3 = 0x0;
    *(uint8_t*)0x7fff00200fa2 = 0x0;
    *(uint8_t*)0x7fff00200fa1 = 0x0;
    *(uint128_t*)0x7fff00200fa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00200fbf = 0x0;
    *(uint8_t*)0x7fff00200fbe = 0x0;
    *(uint8_t*)0x7fff00200fbd = 0x0;
    *(uint8_t*)0x7fff00200fbc = 0x0;
    *(uint8_t*)0x7fff00200fbb = 0x0;
    *(uint8_t*)0x7fff00200fba = 0x0;
    *(uint8_t*)0x7fff00200fb9 = 0x0;
    *(uint8_t*)0x7fff00200fb8 = 0x0;
    *(uint8_t*)0x7fff00200fb7 = 0x0;
    *(uint8_t*)0x7fff00200fb6 = 0x0;
    *(uint8_t*)0x7fff00200fb5 = 0x0;
    *(uint8_t*)0x7fff00200fb4 = 0x0;
    *(uint8_t*)0x7fff00200fb3 = 0x0;
    *(uint8_t*)0x7fff00200fb2 = 0x0;
    *(uint8_t*)0x7fff00200fb1 = 0x0;
    *(uint128_t*)0x7fff00200fb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t410;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00200fcf = 0x0;
    *(uint8_t*)0x7fff00200fce = 0x0;
    *(uint8_t*)0x7fff00200fcd = 0x0;
    *(uint8_t*)0x7fff00200fcc = 0x0;
    *(uint8_t*)0x7fff00200fcb = 0x0;
    *(uint8_t*)0x7fff00200fca = 0x0;
    *(uint8_t*)0x7fff00200fc9 = 0x0;
    *(uint8_t*)0x7fff00200fc8 = 0x0;
    *(uint8_t*)0x7fff00200fc7 = 0x0;
    *(uint8_t*)0x7fff00200fc6 = 0x0;
    *(uint8_t*)0x7fff00200fc5 = 0x0;
    *(uint8_t*)0x7fff00200fc4 = 0x0;
    *(uint8_t*)0x7fff00200fc3 = 0x0;
    *(uint8_t*)0x7fff00200fc2 = 0x0;
    *(uint8_t*)0x7fff00200fc1 = 0x0;
    *(uint128_t*)0x7fff00200fc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00200fdf = 0x0;
    *(uint8_t*)0x7fff00200fde = 0x0;
    *(uint8_t*)0x7fff00200fdd = 0x0;
    *(uint8_t*)0x7fff00200fdc = 0x0;
    *(uint8_t*)0x7fff00200fdb = 0x0;
    *(uint8_t*)0x7fff00200fda = 0x0;
    *(uint8_t*)0x7fff00200fd9 = 0x0;
    *(uint8_t*)0x7fff00200fd8 = 0x0;
    *(uint8_t*)0x7fff00200fd7 = 0x0;
    *(uint8_t*)0x7fff00200fd6 = 0x0;
    *(uint8_t*)0x7fff00200fd5 = 0x0;
    *(uint8_t*)0x7fff00200fd4 = 0x0;
    *(uint8_t*)0x7fff00200fd3 = 0x0;
    *(uint8_t*)0x7fff00200fd2 = 0x0;
    *(uint8_t*)0x7fff00200fd1 = 0x0;
    *(uint128_t*)0x7fff00200fd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00200fef = 0x0;
    *(uint8_t*)0x7fff00200fee = 0x0;
    *(uint8_t*)0x7fff00200fed = 0x0;
    *(uint8_t*)0x7fff00200fec = 0x0;
    *(uint8_t*)0x7fff00200feb = 0x0;
    *(uint8_t*)0x7fff00200fea = 0x0;
    *(uint8_t*)0x7fff00200fe9 = 0x0;
    *(uint8_t*)0x7fff00200fe8 = 0x0;
    *(uint8_t*)0x7fff00200fe7 = 0x0;
    *(uint8_t*)0x7fff00200fe6 = 0x0;
    *(uint8_t*)0x7fff00200fe5 = 0x0;
    *(uint8_t*)0x7fff00200fe4 = 0x0;
    *(uint8_t*)0x7fff00200fe3 = 0x0;
    *(uint8_t*)0x7fff00200fe2 = 0x0;
    *(uint8_t*)0x7fff00200fe1 = 0x0;
    *(uint128_t*)0x7fff00200fe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00200fff = 0x0;
    *(uint8_t*)0x7fff00200ffe = 0x0;
    *(uint8_t*)0x7fff00200ffd = 0x0;
    *(uint8_t*)0x7fff00200ffc = 0x0;
    *(uint8_t*)0x7fff00200ffb = 0x0;
    *(uint8_t*)0x7fff00200ffa = 0x0;
    *(uint8_t*)0x7fff00200ff9 = 0x0;
    *(uint8_t*)0x7fff00200ff8 = 0x0;
    *(uint8_t*)0x7fff00200ff7 = 0x0;
    *(uint8_t*)0x7fff00200ff6 = 0x0;
    *(uint8_t*)0x7fff00200ff5 = 0x0;
    *(uint8_t*)0x7fff00200ff4 = 0x0;
    *(uint8_t*)0x7fff00200ff3 = 0x0;
    *(uint8_t*)0x7fff00200ff2 = 0x0;
    *(uint8_t*)0x7fff00200ff1 = 0x0;
    *(uint128_t*)0x7fff00200ff0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020100f = 0x0;
    *(uint8_t*)0x7fff0020100e = 0x0;
    *(uint8_t*)0x7fff0020100d = 0x0;
    *(uint8_t*)0x7fff0020100c = 0x0;
    *(uint8_t*)0x7fff0020100b = 0x0;
    *(uint8_t*)0x7fff0020100a = 0x0;
    *(uint8_t*)0x7fff00201009 = 0x0;
    *(uint8_t*)0x7fff00201008 = 0x0;
    *(uint8_t*)0x7fff00201007 = 0x0;
    *(uint8_t*)0x7fff00201006 = 0x0;
    *(uint8_t*)0x7fff00201005 = 0x0;
    *(uint8_t*)0x7fff00201004 = 0x0;
    *(uint8_t*)0x7fff00201003 = 0x0;
    *(uint8_t*)0x7fff00201002 = 0x0;
    *(uint8_t*)0x7fff00201001 = 0x0;
    *(uint128_t*)0x7fff00201000 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020101f = 0x0;
    *(uint8_t*)0x7fff0020101e = 0x0;
    *(uint8_t*)0x7fff0020101d = 0x0;
    *(uint8_t*)0x7fff0020101c = 0x0;
    *(uint8_t*)0x7fff0020101b = 0x0;
    *(uint8_t*)0x7fff0020101a = 0x0;
    *(uint8_t*)0x7fff00201019 = 0x0;
    *(uint8_t*)0x7fff00201018 = 0x0;
    *(uint8_t*)0x7fff00201017 = 0x0;
    *(uint8_t*)0x7fff00201016 = 0x0;
    *(uint8_t*)0x7fff00201015 = 0x0;
    *(uint8_t*)0x7fff00201014 = 0x0;
    *(uint8_t*)0x7fff00201013 = 0x0;
    *(uint8_t*)0x7fff00201012 = 0x0;
    *(uint8_t*)0x7fff00201011 = 0x0;
    *(uint128_t*)0x7fff00201010 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020102f = 0x0;
    *(uint8_t*)0x7fff0020102e = 0x0;
    *(uint8_t*)0x7fff0020102d = 0x0;
    *(uint8_t*)0x7fff0020102c = 0x0;
    *(uint8_t*)0x7fff0020102b = 0x0;
    *(uint8_t*)0x7fff0020102a = 0x0;
    *(uint8_t*)0x7fff00201029 = 0x0;
    *(uint8_t*)0x7fff00201028 = 0x0;
    *(uint8_t*)0x7fff00201027 = 0x0;
    *(uint8_t*)0x7fff00201026 = 0x0;
    *(uint8_t*)0x7fff00201025 = 0x0;
    *(uint8_t*)0x7fff00201024 = 0x0;
    *(uint8_t*)0x7fff00201023 = 0x0;
    *(uint8_t*)0x7fff00201022 = 0x0;
    *(uint8_t*)0x7fff00201021 = 0x0;
    *(uint128_t*)0x7fff00201020 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020103f = 0x0;
    *(uint8_t*)0x7fff0020103e = 0x0;
    *(uint8_t*)0x7fff0020103d = 0x0;
    *(uint8_t*)0x7fff0020103c = 0x0;
    *(uint8_t*)0x7fff0020103b = 0x0;
    *(uint8_t*)0x7fff0020103a = 0x0;
    *(uint8_t*)0x7fff00201039 = 0x0;
    *(uint8_t*)0x7fff00201038 = 0x0;
    *(uint8_t*)0x7fff00201037 = 0x0;
    *(uint8_t*)0x7fff00201036 = 0x0;
    *(uint8_t*)0x7fff00201035 = 0x0;
    *(uint8_t*)0x7fff00201034 = 0x0;
    *(uint8_t*)0x7fff00201033 = 0x0;
    *(uint8_t*)0x7fff00201032 = 0x0;
    *(uint8_t*)0x7fff00201031 = 0x0;
    *(uint128_t*)0x7fff00201030 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t412;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020104f = 0x0;
    *(uint8_t*)0x7fff0020104e = 0x0;
    *(uint8_t*)0x7fff0020104d = 0x0;
    *(uint8_t*)0x7fff0020104c = 0x0;
    *(uint8_t*)0x7fff0020104b = 0x0;
    *(uint8_t*)0x7fff0020104a = 0x0;
    *(uint8_t*)0x7fff00201049 = 0x0;
    *(uint8_t*)0x7fff00201048 = 0x0;
    *(uint8_t*)0x7fff00201047 = 0x0;
    *(uint8_t*)0x7fff00201046 = 0x0;
    *(uint8_t*)0x7fff00201045 = 0x0;
    *(uint8_t*)0x7fff00201044 = 0x0;
    *(uint8_t*)0x7fff00201043 = 0x0;
    *(uint8_t*)0x7fff00201042 = 0x0;
    *(uint8_t*)0x7fff00201041 = 0x0;
    *(uint128_t*)0x7fff00201040 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020105f = 0x0;
    *(uint8_t*)0x7fff0020105e = 0x0;
    *(uint8_t*)0x7fff0020105d = 0x0;
    *(uint8_t*)0x7fff0020105c = 0x0;
    *(uint8_t*)0x7fff0020105b = 0x0;
    *(uint8_t*)0x7fff0020105a = 0x0;
    *(uint8_t*)0x7fff00201059 = 0x0;
    *(uint8_t*)0x7fff00201058 = 0x0;
    *(uint8_t*)0x7fff00201057 = 0x0;
    *(uint8_t*)0x7fff00201056 = 0x0;
    *(uint8_t*)0x7fff00201055 = 0x0;
    *(uint8_t*)0x7fff00201054 = 0x0;
    *(uint8_t*)0x7fff00201053 = 0x0;
    *(uint8_t*)0x7fff00201052 = 0x0;
    *(uint8_t*)0x7fff00201051 = 0x0;
    *(uint128_t*)0x7fff00201050 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020106f = 0x0;
    *(uint8_t*)0x7fff0020106e = 0x0;
    *(uint8_t*)0x7fff0020106d = 0x0;
    *(uint8_t*)0x7fff0020106c = 0x0;
    *(uint8_t*)0x7fff0020106b = 0x0;
    *(uint8_t*)0x7fff0020106a = 0x0;
    *(uint8_t*)0x7fff00201069 = 0x0;
    *(uint8_t*)0x7fff00201068 = 0x0;
    *(uint8_t*)0x7fff00201067 = 0x0;
    *(uint8_t*)0x7fff00201066 = 0x0;
    *(uint8_t*)0x7fff00201065 = 0x0;
    *(uint8_t*)0x7fff00201064 = 0x0;
    *(uint8_t*)0x7fff00201063 = 0x0;
    *(uint8_t*)0x7fff00201062 = 0x0;
    *(uint8_t*)0x7fff00201061 = 0x0;
    *(uint128_t*)0x7fff00201060 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020107f = 0x0;
    *(uint8_t*)0x7fff0020107e = 0x0;
    *(uint8_t*)0x7fff0020107d = 0x0;
    *(uint8_t*)0x7fff0020107c = 0x0;
    *(uint8_t*)0x7fff0020107b = 0x0;
    *(uint8_t*)0x7fff0020107a = 0x0;
    *(uint8_t*)0x7fff00201079 = 0x0;
    *(uint8_t*)0x7fff00201078 = 0x0;
    *(uint8_t*)0x7fff00201077 = 0x0;
    *(uint8_t*)0x7fff00201076 = 0x0;
    *(uint8_t*)0x7fff00201075 = 0x0;
    *(uint8_t*)0x7fff00201074 = 0x0;
    *(uint8_t*)0x7fff00201073 = 0x0;
    *(uint8_t*)0x7fff00201072 = 0x0;
    *(uint8_t*)0x7fff00201071 = 0x0;
    *(uint128_t*)0x7fff00201070 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020108f = 0x0;
    *(uint8_t*)0x7fff0020108e = 0x0;
    *(uint8_t*)0x7fff0020108d = 0x0;
    *(uint8_t*)0x7fff0020108c = 0x0;
    *(uint8_t*)0x7fff0020108b = 0x0;
    *(uint8_t*)0x7fff0020108a = 0x0;
    *(uint8_t*)0x7fff00201089 = 0x0;
    *(uint8_t*)0x7fff00201088 = 0x0;
    *(uint8_t*)0x7fff00201087 = 0x0;
    *(uint8_t*)0x7fff00201086 = 0x0;
    *(uint8_t*)0x7fff00201085 = 0x0;
    *(uint8_t*)0x7fff00201084 = 0x0;
    *(uint8_t*)0x7fff00201083 = 0x0;
    *(uint8_t*)0x7fff00201082 = 0x0;
    *(uint8_t*)0x7fff00201081 = 0x0;
    *(uint128_t*)0x7fff00201080 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020109f = 0x0;
    *(uint8_t*)0x7fff0020109e = 0x0;
    *(uint8_t*)0x7fff0020109d = 0x0;
    *(uint8_t*)0x7fff0020109c = 0x0;
    *(uint8_t*)0x7fff0020109b = 0x0;
    *(uint8_t*)0x7fff0020109a = 0x0;
    *(uint8_t*)0x7fff00201099 = 0x0;
    *(uint8_t*)0x7fff00201098 = 0x0;
    *(uint8_t*)0x7fff00201097 = 0x0;
    *(uint8_t*)0x7fff00201096 = 0x0;
    *(uint8_t*)0x7fff00201095 = 0x0;
    *(uint8_t*)0x7fff00201094 = 0x0;
    *(uint8_t*)0x7fff00201093 = 0x0;
    *(uint8_t*)0x7fff00201092 = 0x0;
    *(uint8_t*)0x7fff00201091 = 0x0;
    *(uint128_t*)0x7fff00201090 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002010af = 0x0;
    *(uint8_t*)0x7fff002010ae = 0x0;
    *(uint8_t*)0x7fff002010ad = 0x0;
    *(uint8_t*)0x7fff002010ac = 0x0;
    *(uint8_t*)0x7fff002010ab = 0x0;
    *(uint8_t*)0x7fff002010aa = 0x0;
    *(uint8_t*)0x7fff002010a9 = 0x0;
    *(uint8_t*)0x7fff002010a8 = 0x0;
    *(uint8_t*)0x7fff002010a7 = 0x0;
    *(uint8_t*)0x7fff002010a6 = 0x0;
    *(uint8_t*)0x7fff002010a5 = 0x0;
    *(uint8_t*)0x7fff002010a4 = 0x0;
    *(uint8_t*)0x7fff002010a3 = 0x0;
    *(uint8_t*)0x7fff002010a2 = 0x0;
    *(uint8_t*)0x7fff002010a1 = 0x0;
    *(uint128_t*)0x7fff002010a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002010bf = 0x0;
    *(uint8_t*)0x7fff002010be = 0x0;
    *(uint8_t*)0x7fff002010bd = 0x0;
    *(uint8_t*)0x7fff002010bc = 0x0;
    *(uint8_t*)0x7fff002010bb = 0x0;
    *(uint8_t*)0x7fff002010ba = 0x0;
    *(uint8_t*)0x7fff002010b9 = 0x0;
    *(uint8_t*)0x7fff002010b8 = 0x0;
    *(uint8_t*)0x7fff002010b7 = 0x0;
    *(uint8_t*)0x7fff002010b6 = 0x0;
    *(uint8_t*)0x7fff002010b5 = 0x0;
    *(uint8_t*)0x7fff002010b4 = 0x0;
    *(uint8_t*)0x7fff002010b3 = 0x0;
    *(uint8_t*)0x7fff002010b2 = 0x0;
    *(uint8_t*)0x7fff002010b1 = 0x0;
    *(uint128_t*)0x7fff002010b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t414;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002010cf = 0x0;
    *(uint8_t*)0x7fff002010ce = 0x0;
    *(uint8_t*)0x7fff002010cd = 0x0;
    *(uint8_t*)0x7fff002010cc = 0x0;
    *(uint8_t*)0x7fff002010cb = 0x0;
    *(uint8_t*)0x7fff002010ca = 0x0;
    *(uint8_t*)0x7fff002010c9 = 0x0;
    *(uint8_t*)0x7fff002010c8 = 0x0;
    *(uint8_t*)0x7fff002010c7 = 0x0;
    *(uint8_t*)0x7fff002010c6 = 0x0;
    *(uint8_t*)0x7fff002010c5 = 0x0;
    *(uint8_t*)0x7fff002010c4 = 0x0;
    *(uint8_t*)0x7fff002010c3 = 0x0;
    *(uint8_t*)0x7fff002010c2 = 0x0;
    *(uint8_t*)0x7fff002010c1 = 0x0;
    *(uint128_t*)0x7fff002010c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002010df = 0x0;
    *(uint8_t*)0x7fff002010de = 0x0;
    *(uint8_t*)0x7fff002010dd = 0x0;
    *(uint8_t*)0x7fff002010dc = 0x0;
    *(uint8_t*)0x7fff002010db = 0x0;
    *(uint8_t*)0x7fff002010da = 0x0;
    *(uint8_t*)0x7fff002010d9 = 0x0;
    *(uint8_t*)0x7fff002010d8 = 0x0;
    *(uint8_t*)0x7fff002010d7 = 0x0;
    *(uint8_t*)0x7fff002010d6 = 0x0;
    *(uint8_t*)0x7fff002010d5 = 0x0;
    *(uint8_t*)0x7fff002010d4 = 0x0;
    *(uint8_t*)0x7fff002010d3 = 0x0;
    *(uint8_t*)0x7fff002010d2 = 0x0;
    *(uint8_t*)0x7fff002010d1 = 0x0;
    *(uint128_t*)0x7fff002010d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002010ef = 0x0;
    *(uint8_t*)0x7fff002010ee = 0x0;
    *(uint8_t*)0x7fff002010ed = 0x0;
    *(uint8_t*)0x7fff002010ec = 0x0;
    *(uint8_t*)0x7fff002010eb = 0x0;
    *(uint8_t*)0x7fff002010ea = 0x0;
    *(uint8_t*)0x7fff002010e9 = 0x0;
    *(uint8_t*)0x7fff002010e8 = 0x0;
    *(uint8_t*)0x7fff002010e7 = 0x0;
    *(uint8_t*)0x7fff002010e6 = 0x0;
    *(uint8_t*)0x7fff002010e5 = 0x0;
    *(uint8_t*)0x7fff002010e4 = 0x0;
    *(uint8_t*)0x7fff002010e3 = 0x0;
    *(uint8_t*)0x7fff002010e2 = 0x0;
    *(uint8_t*)0x7fff002010e1 = 0x0;
    *(uint128_t*)0x7fff002010e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002010ff = 0x0;
    *(uint8_t*)0x7fff002010fe = 0x0;
    *(uint8_t*)0x7fff002010fd = 0x0;
    *(uint8_t*)0x7fff002010fc = 0x0;
    *(uint8_t*)0x7fff002010fb = 0x0;
    *(uint8_t*)0x7fff002010fa = 0x0;
    *(uint8_t*)0x7fff002010f9 = 0x0;
    *(uint8_t*)0x7fff002010f8 = 0x0;
    *(uint8_t*)0x7fff002010f7 = 0x0;
    *(uint8_t*)0x7fff002010f6 = 0x0;
    *(uint8_t*)0x7fff002010f5 = 0x0;
    *(uint8_t*)0x7fff002010f4 = 0x0;
    *(uint8_t*)0x7fff002010f3 = 0x0;
    *(uint8_t*)0x7fff002010f2 = 0x0;
    *(uint8_t*)0x7fff002010f1 = 0x0;
    *(uint128_t*)0x7fff002010f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020110f = 0x0;
    *(uint8_t*)0x7fff0020110e = 0x0;
    *(uint8_t*)0x7fff0020110d = 0x0;
    *(uint8_t*)0x7fff0020110c = 0x0;
    *(uint8_t*)0x7fff0020110b = 0x0;
    *(uint8_t*)0x7fff0020110a = 0x0;
    *(uint8_t*)0x7fff00201109 = 0x0;
    *(uint8_t*)0x7fff00201108 = 0x0;
    *(uint8_t*)0x7fff00201107 = 0x0;
    *(uint8_t*)0x7fff00201106 = 0x0;
    *(uint8_t*)0x7fff00201105 = 0x0;
    *(uint8_t*)0x7fff00201104 = 0x0;
    *(uint8_t*)0x7fff00201103 = 0x0;
    *(uint8_t*)0x7fff00201102 = 0x0;
    *(uint8_t*)0x7fff00201101 = 0x0;
    *(uint128_t*)0x7fff00201100 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020111f = 0x0;
    *(uint8_t*)0x7fff0020111e = 0x0;
    *(uint8_t*)0x7fff0020111d = 0x0;
    *(uint8_t*)0x7fff0020111c = 0x0;
    *(uint8_t*)0x7fff0020111b = 0x0;
    *(uint8_t*)0x7fff0020111a = 0x0;
    *(uint8_t*)0x7fff00201119 = 0x0;
    *(uint8_t*)0x7fff00201118 = 0x0;
    *(uint8_t*)0x7fff00201117 = 0x0;
    *(uint8_t*)0x7fff00201116 = 0x0;
    *(uint8_t*)0x7fff00201115 = 0x0;
    *(uint8_t*)0x7fff00201114 = 0x0;
    *(uint8_t*)0x7fff00201113 = 0x0;
    *(uint8_t*)0x7fff00201112 = 0x0;
    *(uint8_t*)0x7fff00201111 = 0x0;
    *(uint128_t*)0x7fff00201110 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020112f = 0x0;
    *(uint8_t*)0x7fff0020112e = 0x0;
    *(uint8_t*)0x7fff0020112d = 0x0;
    *(uint8_t*)0x7fff0020112c = 0x0;
    *(uint8_t*)0x7fff0020112b = 0x0;
    *(uint8_t*)0x7fff0020112a = 0x0;
    *(uint8_t*)0x7fff00201129 = 0x0;
    *(uint8_t*)0x7fff00201128 = 0x0;
    *(uint8_t*)0x7fff00201127 = 0x0;
    *(uint8_t*)0x7fff00201126 = 0x0;
    *(uint8_t*)0x7fff00201125 = 0x0;
    *(uint8_t*)0x7fff00201124 = 0x0;
    *(uint8_t*)0x7fff00201123 = 0x0;
    *(uint8_t*)0x7fff00201122 = 0x0;
    *(uint8_t*)0x7fff00201121 = 0x0;
    *(uint128_t*)0x7fff00201120 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020113f = 0x0;
    *(uint8_t*)0x7fff0020113e = 0x0;
    *(uint8_t*)0x7fff0020113d = 0x0;
    *(uint8_t*)0x7fff0020113c = 0x0;
    *(uint8_t*)0x7fff0020113b = 0x0;
    *(uint8_t*)0x7fff0020113a = 0x0;
    *(uint8_t*)0x7fff00201139 = 0x0;
    *(uint8_t*)0x7fff00201138 = 0x0;
    *(uint8_t*)0x7fff00201137 = 0x0;
    *(uint8_t*)0x7fff00201136 = 0x0;
    *(uint8_t*)0x7fff00201135 = 0x0;
    *(uint8_t*)0x7fff00201134 = 0x0;
    *(uint8_t*)0x7fff00201133 = 0x0;
    *(uint8_t*)0x7fff00201132 = 0x0;
    *(uint8_t*)0x7fff00201131 = 0x0;
    *(uint128_t*)0x7fff00201130 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t416;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020114f = 0x0;
    *(uint8_t*)0x7fff0020114e = 0x0;
    *(uint8_t*)0x7fff0020114d = 0x0;
    *(uint8_t*)0x7fff0020114c = 0x0;
    *(uint8_t*)0x7fff0020114b = 0x0;
    *(uint8_t*)0x7fff0020114a = 0x0;
    *(uint8_t*)0x7fff00201149 = 0x0;
    *(uint8_t*)0x7fff00201148 = 0x0;
    *(uint8_t*)0x7fff00201147 = 0x0;
    *(uint8_t*)0x7fff00201146 = 0x0;
    *(uint8_t*)0x7fff00201145 = 0x0;
    *(uint8_t*)0x7fff00201144 = 0x0;
    *(uint8_t*)0x7fff00201143 = 0x0;
    *(uint8_t*)0x7fff00201142 = 0x0;
    *(uint8_t*)0x7fff00201141 = 0x0;
    *(uint128_t*)0x7fff00201140 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020115f = 0x0;
    *(uint8_t*)0x7fff0020115e = 0x0;
    *(uint8_t*)0x7fff0020115d = 0x0;
    *(uint8_t*)0x7fff0020115c = 0x0;
    *(uint8_t*)0x7fff0020115b = 0x0;
    *(uint8_t*)0x7fff0020115a = 0x0;
    *(uint8_t*)0x7fff00201159 = 0x0;
    *(uint8_t*)0x7fff00201158 = 0x0;
    *(uint8_t*)0x7fff00201157 = 0x0;
    *(uint8_t*)0x7fff00201156 = 0x0;
    *(uint8_t*)0x7fff00201155 = 0x0;
    *(uint8_t*)0x7fff00201154 = 0x0;
    *(uint8_t*)0x7fff00201153 = 0x0;
    *(uint8_t*)0x7fff00201152 = 0x0;
    *(uint8_t*)0x7fff00201151 = 0x0;
    *(uint128_t*)0x7fff00201150 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020116f = 0x0;
    *(uint8_t*)0x7fff0020116e = 0x0;
    *(uint8_t*)0x7fff0020116d = 0x0;
    *(uint8_t*)0x7fff0020116c = 0x0;
    *(uint8_t*)0x7fff0020116b = 0x0;
    *(uint8_t*)0x7fff0020116a = 0x0;
    *(uint8_t*)0x7fff00201169 = 0x0;
    *(uint8_t*)0x7fff00201168 = 0x0;
    *(uint8_t*)0x7fff00201167 = 0x0;
    *(uint8_t*)0x7fff00201166 = 0x0;
    *(uint8_t*)0x7fff00201165 = 0x0;
    *(uint8_t*)0x7fff00201164 = 0x0;
    *(uint8_t*)0x7fff00201163 = 0x0;
    *(uint8_t*)0x7fff00201162 = 0x0;
    *(uint8_t*)0x7fff00201161 = 0x0;
    *(uint128_t*)0x7fff00201160 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020117f = 0x0;
    *(uint8_t*)0x7fff0020117e = 0x0;
    *(uint8_t*)0x7fff0020117d = 0x0;
    *(uint8_t*)0x7fff0020117c = 0x0;
    *(uint8_t*)0x7fff0020117b = 0x0;
    *(uint8_t*)0x7fff0020117a = 0x0;
    *(uint8_t*)0x7fff00201179 = 0x0;
    *(uint8_t*)0x7fff00201178 = 0x0;
    *(uint8_t*)0x7fff00201177 = 0x0;
    *(uint8_t*)0x7fff00201176 = 0x0;
    *(uint8_t*)0x7fff00201175 = 0x0;
    *(uint8_t*)0x7fff00201174 = 0x0;
    *(uint8_t*)0x7fff00201173 = 0x0;
    *(uint8_t*)0x7fff00201172 = 0x0;
    *(uint8_t*)0x7fff00201171 = 0x0;
    *(uint128_t*)0x7fff00201170 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020118f = 0x0;
    *(uint8_t*)0x7fff0020118e = 0x0;
    *(uint8_t*)0x7fff0020118d = 0x0;
    *(uint8_t*)0x7fff0020118c = 0x0;
    *(uint8_t*)0x7fff0020118b = 0x0;
    *(uint8_t*)0x7fff0020118a = 0x0;
    *(uint8_t*)0x7fff00201189 = 0x0;
    *(uint8_t*)0x7fff00201188 = 0x0;
    *(uint8_t*)0x7fff00201187 = 0x0;
    *(uint8_t*)0x7fff00201186 = 0x0;
    *(uint8_t*)0x7fff00201185 = 0x0;
    *(uint8_t*)0x7fff00201184 = 0x0;
    *(uint8_t*)0x7fff00201183 = 0x0;
    *(uint8_t*)0x7fff00201182 = 0x0;
    *(uint8_t*)0x7fff00201181 = 0x0;
    *(uint128_t*)0x7fff00201180 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020119f = 0x0;
    *(uint8_t*)0x7fff0020119e = 0x0;
    *(uint8_t*)0x7fff0020119d = 0x0;
    *(uint8_t*)0x7fff0020119c = 0x0;
    *(uint8_t*)0x7fff0020119b = 0x0;
    *(uint8_t*)0x7fff0020119a = 0x0;
    *(uint8_t*)0x7fff00201199 = 0x0;
    *(uint8_t*)0x7fff00201198 = 0x0;
    *(uint8_t*)0x7fff00201197 = 0x0;
    *(uint8_t*)0x7fff00201196 = 0x0;
    *(uint8_t*)0x7fff00201195 = 0x0;
    *(uint8_t*)0x7fff00201194 = 0x0;
    *(uint8_t*)0x7fff00201193 = 0x0;
    *(uint8_t*)0x7fff00201192 = 0x0;
    *(uint8_t*)0x7fff00201191 = 0x0;
    *(uint128_t*)0x7fff00201190 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002011af = 0x0;
    *(uint8_t*)0x7fff002011ae = 0x0;
    *(uint8_t*)0x7fff002011ad = 0x0;
    *(uint8_t*)0x7fff002011ac = 0x0;
    *(uint8_t*)0x7fff002011ab = 0x0;
    *(uint8_t*)0x7fff002011aa = 0x0;
    *(uint8_t*)0x7fff002011a9 = 0x0;
    *(uint8_t*)0x7fff002011a8 = 0x0;
    *(uint8_t*)0x7fff002011a7 = 0x0;
    *(uint8_t*)0x7fff002011a6 = 0x0;
    *(uint8_t*)0x7fff002011a5 = 0x0;
    *(uint8_t*)0x7fff002011a4 = 0x0;
    *(uint8_t*)0x7fff002011a3 = 0x0;
    *(uint8_t*)0x7fff002011a2 = 0x0;
    *(uint8_t*)0x7fff002011a1 = 0x0;
    *(uint128_t*)0x7fff002011a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002011bf = 0x0;
    *(uint8_t*)0x7fff002011be = 0x0;
    *(uint8_t*)0x7fff002011bd = 0x0;
    *(uint8_t*)0x7fff002011bc = 0x0;
    *(uint8_t*)0x7fff002011bb = 0x0;
    *(uint8_t*)0x7fff002011ba = 0x0;
    *(uint8_t*)0x7fff002011b9 = 0x0;
    *(uint8_t*)0x7fff002011b8 = 0x0;
    *(uint8_t*)0x7fff002011b7 = 0x0;
    *(uint8_t*)0x7fff002011b6 = 0x0;
    *(uint8_t*)0x7fff002011b5 = 0x0;
    *(uint8_t*)0x7fff002011b4 = 0x0;
    *(uint8_t*)0x7fff002011b3 = 0x0;
    *(uint8_t*)0x7fff002011b2 = 0x0;
    *(uint8_t*)0x7fff002011b1 = 0x0;
    *(uint128_t*)0x7fff002011b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t418;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002011cf = 0x0;
    *(uint8_t*)0x7fff002011ce = 0x0;
    *(uint8_t*)0x7fff002011cd = 0x0;
    *(uint8_t*)0x7fff002011cc = 0x0;
    *(uint8_t*)0x7fff002011cb = 0x0;
    *(uint8_t*)0x7fff002011ca = 0x0;
    *(uint8_t*)0x7fff002011c9 = 0x0;
    *(uint8_t*)0x7fff002011c8 = 0x0;
    *(uint8_t*)0x7fff002011c7 = 0x0;
    *(uint8_t*)0x7fff002011c6 = 0x0;
    *(uint8_t*)0x7fff002011c5 = 0x0;
    *(uint8_t*)0x7fff002011c4 = 0x0;
    *(uint8_t*)0x7fff002011c3 = 0x0;
    *(uint8_t*)0x7fff002011c2 = 0x0;
    *(uint8_t*)0x7fff002011c1 = 0x0;
    *(uint128_t*)0x7fff002011c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002011df = 0x0;
    *(uint8_t*)0x7fff002011de = 0x0;
    *(uint8_t*)0x7fff002011dd = 0x0;
    *(uint8_t*)0x7fff002011dc = 0x0;
    *(uint8_t*)0x7fff002011db = 0x0;
    *(uint8_t*)0x7fff002011da = 0x0;
    *(uint8_t*)0x7fff002011d9 = 0x0;
    *(uint8_t*)0x7fff002011d8 = 0x0;
    *(uint8_t*)0x7fff002011d7 = 0x0;
    *(uint8_t*)0x7fff002011d6 = 0x0;
    *(uint8_t*)0x7fff002011d5 = 0x0;
    *(uint8_t*)0x7fff002011d4 = 0x0;
    *(uint8_t*)0x7fff002011d3 = 0x0;
    *(uint8_t*)0x7fff002011d2 = 0x0;
    *(uint8_t*)0x7fff002011d1 = 0x0;
    *(uint128_t*)0x7fff002011d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002011ef = 0x0;
    *(uint8_t*)0x7fff002011ee = 0x0;
    *(uint8_t*)0x7fff002011ed = 0x0;
    *(uint8_t*)0x7fff002011ec = 0x0;
    *(uint8_t*)0x7fff002011eb = 0x0;
    *(uint8_t*)0x7fff002011ea = 0x0;
    *(uint8_t*)0x7fff002011e9 = 0x0;
    *(uint8_t*)0x7fff002011e8 = 0x0;
    *(uint8_t*)0x7fff002011e7 = 0x0;
    *(uint8_t*)0x7fff002011e6 = 0x0;
    *(uint8_t*)0x7fff002011e5 = 0x0;
    *(uint8_t*)0x7fff002011e4 = 0x0;
    *(uint8_t*)0x7fff002011e3 = 0x0;
    *(uint8_t*)0x7fff002011e2 = 0x0;
    *(uint8_t*)0x7fff002011e1 = 0x0;
    *(uint128_t*)0x7fff002011e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002011ff = 0x0;
    *(uint8_t*)0x7fff002011fe = 0x0;
    *(uint8_t*)0x7fff002011fd = 0x0;
    *(uint8_t*)0x7fff002011fc = 0x0;
    *(uint8_t*)0x7fff002011fb = 0x0;
    *(uint8_t*)0x7fff002011fa = 0x0;
    *(uint8_t*)0x7fff002011f9 = 0x0;
    *(uint8_t*)0x7fff002011f8 = 0x0;
    *(uint8_t*)0x7fff002011f7 = 0x0;
    *(uint8_t*)0x7fff002011f6 = 0x0;
    *(uint8_t*)0x7fff002011f5 = 0x0;
    *(uint8_t*)0x7fff002011f4 = 0x0;
    *(uint8_t*)0x7fff002011f3 = 0x0;
    *(uint8_t*)0x7fff002011f2 = 0x0;
    *(uint8_t*)0x7fff002011f1 = 0x0;
    *(uint128_t*)0x7fff002011f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020120f = 0x0;
    *(uint8_t*)0x7fff0020120e = 0x0;
    *(uint8_t*)0x7fff0020120d = 0x0;
    *(uint8_t*)0x7fff0020120c = 0x0;
    *(uint8_t*)0x7fff0020120b = 0x0;
    *(uint8_t*)0x7fff0020120a = 0x0;
    *(uint8_t*)0x7fff00201209 = 0x0;
    *(uint8_t*)0x7fff00201208 = 0x0;
    *(uint8_t*)0x7fff00201207 = 0x0;
    *(uint8_t*)0x7fff00201206 = 0x0;
    *(uint8_t*)0x7fff00201205 = 0x0;
    *(uint8_t*)0x7fff00201204 = 0x0;
    *(uint8_t*)0x7fff00201203 = 0x0;
    *(uint8_t*)0x7fff00201202 = 0x0;
    *(uint8_t*)0x7fff00201201 = 0x0;
    *(uint128_t*)0x7fff00201200 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020121f = 0x0;
    *(uint8_t*)0x7fff0020121e = 0x0;
    *(uint8_t*)0x7fff0020121d = 0x0;
    *(uint8_t*)0x7fff0020121c = 0x0;
    *(uint8_t*)0x7fff0020121b = 0x0;
    *(uint8_t*)0x7fff0020121a = 0x0;
    *(uint8_t*)0x7fff00201219 = 0x0;
    *(uint8_t*)0x7fff00201218 = 0x0;
    *(uint8_t*)0x7fff00201217 = 0x0;
    *(uint8_t*)0x7fff00201216 = 0x0;
    *(uint8_t*)0x7fff00201215 = 0x0;
    *(uint8_t*)0x7fff00201214 = 0x0;
    *(uint8_t*)0x7fff00201213 = 0x0;
    *(uint8_t*)0x7fff00201212 = 0x0;
    *(uint8_t*)0x7fff00201211 = 0x0;
    *(uint128_t*)0x7fff00201210 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020122f = 0x0;
    *(uint8_t*)0x7fff0020122e = 0x0;
    *(uint8_t*)0x7fff0020122d = 0x0;
    *(uint8_t*)0x7fff0020122c = 0x0;
    *(uint8_t*)0x7fff0020122b = 0x0;
    *(uint8_t*)0x7fff0020122a = 0x0;
    *(uint8_t*)0x7fff00201229 = 0x0;
    *(uint8_t*)0x7fff00201228 = 0x0;
    *(uint8_t*)0x7fff00201227 = 0x0;
    *(uint8_t*)0x7fff00201226 = 0x0;
    *(uint8_t*)0x7fff00201225 = 0x0;
    *(uint8_t*)0x7fff00201224 = 0x0;
    *(uint8_t*)0x7fff00201223 = 0x0;
    *(uint8_t*)0x7fff00201222 = 0x0;
    *(uint8_t*)0x7fff00201221 = 0x0;
    *(uint128_t*)0x7fff00201220 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020123f = 0x0;
    *(uint8_t*)0x7fff0020123e = 0x0;
    *(uint8_t*)0x7fff0020123d = 0x0;
    *(uint8_t*)0x7fff0020123c = 0x0;
    *(uint8_t*)0x7fff0020123b = 0x0;
    *(uint8_t*)0x7fff0020123a = 0x0;
    *(uint8_t*)0x7fff00201239 = 0x0;
    *(uint8_t*)0x7fff00201238 = 0x0;
    *(uint8_t*)0x7fff00201237 = 0x0;
    *(uint8_t*)0x7fff00201236 = 0x0;
    *(uint8_t*)0x7fff00201235 = 0x0;
    *(uint8_t*)0x7fff00201234 = 0x0;
    *(uint8_t*)0x7fff00201233 = 0x0;
    *(uint8_t*)0x7fff00201232 = 0x0;
    *(uint8_t*)0x7fff00201231 = 0x0;
    *(uint128_t*)0x7fff00201230 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t420;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020124f = 0x0;
    *(uint8_t*)0x7fff0020124e = 0x0;
    *(uint8_t*)0x7fff0020124d = 0x0;
    *(uint8_t*)0x7fff0020124c = 0x0;
    *(uint8_t*)0x7fff0020124b = 0x0;
    *(uint8_t*)0x7fff0020124a = 0x0;
    *(uint8_t*)0x7fff00201249 = 0x0;
    *(uint8_t*)0x7fff00201248 = 0x0;
    *(uint8_t*)0x7fff00201247 = 0x0;
    *(uint8_t*)0x7fff00201246 = 0x0;
    *(uint8_t*)0x7fff00201245 = 0x0;
    *(uint8_t*)0x7fff00201244 = 0x0;
    *(uint8_t*)0x7fff00201243 = 0x0;
    *(uint8_t*)0x7fff00201242 = 0x0;
    *(uint8_t*)0x7fff00201241 = 0x0;
    *(uint128_t*)0x7fff00201240 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020125f = 0x0;
    *(uint8_t*)0x7fff0020125e = 0x0;
    *(uint8_t*)0x7fff0020125d = 0x0;
    *(uint8_t*)0x7fff0020125c = 0x0;
    *(uint8_t*)0x7fff0020125b = 0x0;
    *(uint8_t*)0x7fff0020125a = 0x0;
    *(uint8_t*)0x7fff00201259 = 0x0;
    *(uint8_t*)0x7fff00201258 = 0x0;
    *(uint8_t*)0x7fff00201257 = 0x0;
    *(uint8_t*)0x7fff00201256 = 0x0;
    *(uint8_t*)0x7fff00201255 = 0x0;
    *(uint8_t*)0x7fff00201254 = 0x0;
    *(uint8_t*)0x7fff00201253 = 0x0;
    *(uint8_t*)0x7fff00201252 = 0x0;
    *(uint8_t*)0x7fff00201251 = 0x0;
    *(uint128_t*)0x7fff00201250 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020126f = 0x0;
    *(uint8_t*)0x7fff0020126e = 0x0;
    *(uint8_t*)0x7fff0020126d = 0x0;
    *(uint8_t*)0x7fff0020126c = 0x0;
    *(uint8_t*)0x7fff0020126b = 0x0;
    *(uint8_t*)0x7fff0020126a = 0x0;
    *(uint8_t*)0x7fff00201269 = 0x0;
    *(uint8_t*)0x7fff00201268 = 0x0;
    *(uint8_t*)0x7fff00201267 = 0x0;
    *(uint8_t*)0x7fff00201266 = 0x0;
    *(uint8_t*)0x7fff00201265 = 0x0;
    *(uint8_t*)0x7fff00201264 = 0x0;
    *(uint8_t*)0x7fff00201263 = 0x0;
    *(uint8_t*)0x7fff00201262 = 0x0;
    *(uint8_t*)0x7fff00201261 = 0x0;
    *(uint128_t*)0x7fff00201260 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020127f = 0x0;
    *(uint8_t*)0x7fff0020127e = 0x0;
    *(uint8_t*)0x7fff0020127d = 0x0;
    *(uint8_t*)0x7fff0020127c = 0x0;
    *(uint8_t*)0x7fff0020127b = 0x0;
    *(uint8_t*)0x7fff0020127a = 0x0;
    *(uint8_t*)0x7fff00201279 = 0x0;
    *(uint8_t*)0x7fff00201278 = 0x0;
    *(uint8_t*)0x7fff00201277 = 0x0;
    *(uint8_t*)0x7fff00201276 = 0x0;
    *(uint8_t*)0x7fff00201275 = 0x0;
    *(uint8_t*)0x7fff00201274 = 0x0;
    *(uint8_t*)0x7fff00201273 = 0x0;
    *(uint8_t*)0x7fff00201272 = 0x0;
    *(uint8_t*)0x7fff00201271 = 0x0;
    *(uint128_t*)0x7fff00201270 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020128f = 0x0;
    *(uint8_t*)0x7fff0020128e = 0x0;
    *(uint8_t*)0x7fff0020128d = 0x0;
    *(uint8_t*)0x7fff0020128c = 0x0;
    *(uint8_t*)0x7fff0020128b = 0x0;
    *(uint8_t*)0x7fff0020128a = 0x0;
    *(uint8_t*)0x7fff00201289 = 0x0;
    *(uint8_t*)0x7fff00201288 = 0x0;
    *(uint8_t*)0x7fff00201287 = 0x0;
    *(uint8_t*)0x7fff00201286 = 0x0;
    *(uint8_t*)0x7fff00201285 = 0x0;
    *(uint8_t*)0x7fff00201284 = 0x0;
    *(uint8_t*)0x7fff00201283 = 0x0;
    *(uint8_t*)0x7fff00201282 = 0x0;
    *(uint8_t*)0x7fff00201281 = 0x0;
    *(uint128_t*)0x7fff00201280 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020129f = 0x0;
    *(uint8_t*)0x7fff0020129e = 0x0;
    *(uint8_t*)0x7fff0020129d = 0x0;
    *(uint8_t*)0x7fff0020129c = 0x0;
    *(uint8_t*)0x7fff0020129b = 0x0;
    *(uint8_t*)0x7fff0020129a = 0x0;
    *(uint8_t*)0x7fff00201299 = 0x0;
    *(uint8_t*)0x7fff00201298 = 0x0;
    *(uint8_t*)0x7fff00201297 = 0x0;
    *(uint8_t*)0x7fff00201296 = 0x0;
    *(uint8_t*)0x7fff00201295 = 0x0;
    *(uint8_t*)0x7fff00201294 = 0x0;
    *(uint8_t*)0x7fff00201293 = 0x0;
    *(uint8_t*)0x7fff00201292 = 0x0;
    *(uint8_t*)0x7fff00201291 = 0x0;
    *(uint128_t*)0x7fff00201290 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002012af = 0x0;
    *(uint8_t*)0x7fff002012ae = 0x0;
    *(uint8_t*)0x7fff002012ad = 0x0;
    *(uint8_t*)0x7fff002012ac = 0x0;
    *(uint8_t*)0x7fff002012ab = 0x0;
    *(uint8_t*)0x7fff002012aa = 0x0;
    *(uint8_t*)0x7fff002012a9 = 0x0;
    *(uint8_t*)0x7fff002012a8 = 0x0;
    *(uint8_t*)0x7fff002012a7 = 0x0;
    *(uint8_t*)0x7fff002012a6 = 0x0;
    *(uint8_t*)0x7fff002012a5 = 0x0;
    *(uint8_t*)0x7fff002012a4 = 0x0;
    *(uint8_t*)0x7fff002012a3 = 0x0;
    *(uint8_t*)0x7fff002012a2 = 0x0;
    *(uint8_t*)0x7fff002012a1 = 0x0;
    *(uint128_t*)0x7fff002012a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002012bf = 0x0;
    *(uint8_t*)0x7fff002012be = 0x0;
    *(uint8_t*)0x7fff002012bd = 0x0;
    *(uint8_t*)0x7fff002012bc = 0x0;
    *(uint8_t*)0x7fff002012bb = 0x0;
    *(uint8_t*)0x7fff002012ba = 0x0;
    *(uint8_t*)0x7fff002012b9 = 0x0;
    *(uint8_t*)0x7fff002012b8 = 0x0;
    *(uint8_t*)0x7fff002012b7 = 0x0;
    *(uint8_t*)0x7fff002012b6 = 0x0;
    *(uint8_t*)0x7fff002012b5 = 0x0;
    *(uint8_t*)0x7fff002012b4 = 0x0;
    *(uint8_t*)0x7fff002012b3 = 0x0;
    *(uint8_t*)0x7fff002012b2 = 0x0;
    *(uint8_t*)0x7fff002012b1 = 0x0;
    *(uint128_t*)0x7fff002012b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t422;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002012cf = 0x0;
    *(uint8_t*)0x7fff002012ce = 0x0;
    *(uint8_t*)0x7fff002012cd = 0x0;
    *(uint8_t*)0x7fff002012cc = 0x0;
    *(uint8_t*)0x7fff002012cb = 0x0;
    *(uint8_t*)0x7fff002012ca = 0x0;
    *(uint8_t*)0x7fff002012c9 = 0x0;
    *(uint8_t*)0x7fff002012c8 = 0x0;
    *(uint8_t*)0x7fff002012c7 = 0x0;
    *(uint8_t*)0x7fff002012c6 = 0x0;
    *(uint8_t*)0x7fff002012c5 = 0x0;
    *(uint8_t*)0x7fff002012c4 = 0x0;
    *(uint8_t*)0x7fff002012c3 = 0x0;
    *(uint8_t*)0x7fff002012c2 = 0x0;
    *(uint8_t*)0x7fff002012c1 = 0x0;
    *(uint128_t*)0x7fff002012c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002012df = 0x0;
    *(uint8_t*)0x7fff002012de = 0x0;
    *(uint8_t*)0x7fff002012dd = 0x0;
    *(uint8_t*)0x7fff002012dc = 0x0;
    *(uint8_t*)0x7fff002012db = 0x0;
    *(uint8_t*)0x7fff002012da = 0x0;
    *(uint8_t*)0x7fff002012d9 = 0x0;
    *(uint8_t*)0x7fff002012d8 = 0x0;
    *(uint8_t*)0x7fff002012d7 = 0x0;
    *(uint8_t*)0x7fff002012d6 = 0x0;
    *(uint8_t*)0x7fff002012d5 = 0x0;
    *(uint8_t*)0x7fff002012d4 = 0x0;
    *(uint8_t*)0x7fff002012d3 = 0x0;
    *(uint8_t*)0x7fff002012d2 = 0x0;
    *(uint8_t*)0x7fff002012d1 = 0x0;
    *(uint128_t*)0x7fff002012d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002012ef = 0x0;
    *(uint8_t*)0x7fff002012ee = 0x0;
    *(uint8_t*)0x7fff002012ed = 0x0;
    *(uint8_t*)0x7fff002012ec = 0x0;
    *(uint8_t*)0x7fff002012eb = 0x0;
    *(uint8_t*)0x7fff002012ea = 0x0;
    *(uint8_t*)0x7fff002012e9 = 0x0;
    *(uint8_t*)0x7fff002012e8 = 0x0;
    *(uint8_t*)0x7fff002012e7 = 0x0;
    *(uint8_t*)0x7fff002012e6 = 0x0;
    *(uint8_t*)0x7fff002012e5 = 0x0;
    *(uint8_t*)0x7fff002012e4 = 0x0;
    *(uint8_t*)0x7fff002012e3 = 0x0;
    *(uint8_t*)0x7fff002012e2 = 0x0;
    *(uint8_t*)0x7fff002012e1 = 0x0;
    *(uint128_t*)0x7fff002012e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002012ff = 0x0;
    *(uint8_t*)0x7fff002012fe = 0x0;
    *(uint8_t*)0x7fff002012fd = 0x0;
    *(uint8_t*)0x7fff002012fc = 0x0;
    *(uint8_t*)0x7fff002012fb = 0x0;
    *(uint8_t*)0x7fff002012fa = 0x0;
    *(uint8_t*)0x7fff002012f9 = 0x0;
    *(uint8_t*)0x7fff002012f8 = 0x0;
    *(uint8_t*)0x7fff002012f7 = 0x0;
    *(uint8_t*)0x7fff002012f6 = 0x0;
    *(uint8_t*)0x7fff002012f5 = 0x0;
    *(uint8_t*)0x7fff002012f4 = 0x0;
    *(uint8_t*)0x7fff002012f3 = 0x0;
    *(uint8_t*)0x7fff002012f2 = 0x0;
    *(uint8_t*)0x7fff002012f1 = 0x0;
    *(uint128_t*)0x7fff002012f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020130f = 0x0;
    *(uint8_t*)0x7fff0020130e = 0x0;
    *(uint8_t*)0x7fff0020130d = 0x0;
    *(uint8_t*)0x7fff0020130c = 0x0;
    *(uint8_t*)0x7fff0020130b = 0x0;
    *(uint8_t*)0x7fff0020130a = 0x0;
    *(uint8_t*)0x7fff00201309 = 0x0;
    *(uint8_t*)0x7fff00201308 = 0x0;
    *(uint8_t*)0x7fff00201307 = 0x0;
    *(uint8_t*)0x7fff00201306 = 0x0;
    *(uint8_t*)0x7fff00201305 = 0x0;
    *(uint8_t*)0x7fff00201304 = 0x0;
    *(uint8_t*)0x7fff00201303 = 0x0;
    *(uint8_t*)0x7fff00201302 = 0x0;
    *(uint8_t*)0x7fff00201301 = 0x0;
    *(uint128_t*)0x7fff00201300 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020131f = 0x0;
    *(uint8_t*)0x7fff0020131e = 0x0;
    *(uint8_t*)0x7fff0020131d = 0x0;
    *(uint8_t*)0x7fff0020131c = 0x0;
    *(uint8_t*)0x7fff0020131b = 0x0;
    *(uint8_t*)0x7fff0020131a = 0x0;
    *(uint8_t*)0x7fff00201319 = 0x0;
    *(uint8_t*)0x7fff00201318 = 0x0;
    *(uint8_t*)0x7fff00201317 = 0x0;
    *(uint8_t*)0x7fff00201316 = 0x0;
    *(uint8_t*)0x7fff00201315 = 0x0;
    *(uint8_t*)0x7fff00201314 = 0x0;
    *(uint8_t*)0x7fff00201313 = 0x0;
    *(uint8_t*)0x7fff00201312 = 0x0;
    *(uint8_t*)0x7fff00201311 = 0x0;
    *(uint128_t*)0x7fff00201310 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020132f = 0x0;
    *(uint8_t*)0x7fff0020132e = 0x0;
    *(uint8_t*)0x7fff0020132d = 0x0;
    *(uint8_t*)0x7fff0020132c = 0x0;
    *(uint8_t*)0x7fff0020132b = 0x0;
    *(uint8_t*)0x7fff0020132a = 0x0;
    *(uint8_t*)0x7fff00201329 = 0x0;
    *(uint8_t*)0x7fff00201328 = 0x0;
    *(uint8_t*)0x7fff00201327 = 0x0;
    *(uint8_t*)0x7fff00201326 = 0x0;
    *(uint8_t*)0x7fff00201325 = 0x0;
    *(uint8_t*)0x7fff00201324 = 0x0;
    *(uint8_t*)0x7fff00201323 = 0x0;
    *(uint8_t*)0x7fff00201322 = 0x0;
    *(uint8_t*)0x7fff00201321 = 0x0;
    *(uint128_t*)0x7fff00201320 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020133f = 0x0;
    *(uint8_t*)0x7fff0020133e = 0x0;
    *(uint8_t*)0x7fff0020133d = 0x0;
    *(uint8_t*)0x7fff0020133c = 0x0;
    *(uint8_t*)0x7fff0020133b = 0x0;
    *(uint8_t*)0x7fff0020133a = 0x0;
    *(uint8_t*)0x7fff00201339 = 0x0;
    *(uint8_t*)0x7fff00201338 = 0x0;
    *(uint8_t*)0x7fff00201337 = 0x0;
    *(uint8_t*)0x7fff00201336 = 0x0;
    *(uint8_t*)0x7fff00201335 = 0x0;
    *(uint8_t*)0x7fff00201334 = 0x0;
    *(uint8_t*)0x7fff00201333 = 0x0;
    *(uint8_t*)0x7fff00201332 = 0x0;
    *(uint8_t*)0x7fff00201331 = 0x0;
    *(uint128_t*)0x7fff00201330 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t424;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020134f = 0x0;
    *(uint8_t*)0x7fff0020134e = 0x0;
    *(uint8_t*)0x7fff0020134d = 0x0;
    *(uint8_t*)0x7fff0020134c = 0x0;
    *(uint8_t*)0x7fff0020134b = 0x0;
    *(uint8_t*)0x7fff0020134a = 0x0;
    *(uint8_t*)0x7fff00201349 = 0x0;
    *(uint8_t*)0x7fff00201348 = 0x0;
    *(uint8_t*)0x7fff00201347 = 0x0;
    *(uint8_t*)0x7fff00201346 = 0x0;
    *(uint8_t*)0x7fff00201345 = 0x0;
    *(uint8_t*)0x7fff00201344 = 0x0;
    *(uint8_t*)0x7fff00201343 = 0x0;
    *(uint8_t*)0x7fff00201342 = 0x0;
    *(uint8_t*)0x7fff00201341 = 0x0;
    *(uint128_t*)0x7fff00201340 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020135f = 0x0;
    *(uint8_t*)0x7fff0020135e = 0x0;
    *(uint8_t*)0x7fff0020135d = 0x0;
    *(uint8_t*)0x7fff0020135c = 0x0;
    *(uint8_t*)0x7fff0020135b = 0x0;
    *(uint8_t*)0x7fff0020135a = 0x0;
    *(uint8_t*)0x7fff00201359 = 0x0;
    *(uint8_t*)0x7fff00201358 = 0x0;
    *(uint8_t*)0x7fff00201357 = 0x0;
    *(uint8_t*)0x7fff00201356 = 0x0;
    *(uint8_t*)0x7fff00201355 = 0x0;
    *(uint8_t*)0x7fff00201354 = 0x0;
    *(uint8_t*)0x7fff00201353 = 0x0;
    *(uint8_t*)0x7fff00201352 = 0x0;
    *(uint8_t*)0x7fff00201351 = 0x0;
    *(uint128_t*)0x7fff00201350 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020136f = 0x0;
    *(uint8_t*)0x7fff0020136e = 0x0;
    *(uint8_t*)0x7fff0020136d = 0x0;
    *(uint8_t*)0x7fff0020136c = 0x0;
    *(uint8_t*)0x7fff0020136b = 0x0;
    *(uint8_t*)0x7fff0020136a = 0x0;
    *(uint8_t*)0x7fff00201369 = 0x0;
    *(uint8_t*)0x7fff00201368 = 0x0;
    *(uint8_t*)0x7fff00201367 = 0x0;
    *(uint8_t*)0x7fff00201366 = 0x0;
    *(uint8_t*)0x7fff00201365 = 0x0;
    *(uint8_t*)0x7fff00201364 = 0x0;
    *(uint8_t*)0x7fff00201363 = 0x0;
    *(uint8_t*)0x7fff00201362 = 0x0;
    *(uint8_t*)0x7fff00201361 = 0x0;
    *(uint128_t*)0x7fff00201360 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020137f = 0x0;
    *(uint8_t*)0x7fff0020137e = 0x0;
    *(uint8_t*)0x7fff0020137d = 0x0;
    *(uint8_t*)0x7fff0020137c = 0x0;
    *(uint8_t*)0x7fff0020137b = 0x0;
    *(uint8_t*)0x7fff0020137a = 0x0;
    *(uint8_t*)0x7fff00201379 = 0x0;
    *(uint8_t*)0x7fff00201378 = 0x0;
    *(uint8_t*)0x7fff00201377 = 0x0;
    *(uint8_t*)0x7fff00201376 = 0x0;
    *(uint8_t*)0x7fff00201375 = 0x0;
    *(uint8_t*)0x7fff00201374 = 0x0;
    *(uint8_t*)0x7fff00201373 = 0x0;
    *(uint8_t*)0x7fff00201372 = 0x0;
    *(uint8_t*)0x7fff00201371 = 0x0;
    *(uint128_t*)0x7fff00201370 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020138f = 0x0;
    *(uint8_t*)0x7fff0020138e = 0x0;
    *(uint8_t*)0x7fff0020138d = 0x0;
    *(uint8_t*)0x7fff0020138c = 0x0;
    *(uint8_t*)0x7fff0020138b = 0x0;
    *(uint8_t*)0x7fff0020138a = 0x0;
    *(uint8_t*)0x7fff00201389 = 0x0;
    *(uint8_t*)0x7fff00201388 = 0x0;
    *(uint8_t*)0x7fff00201387 = 0x0;
    *(uint8_t*)0x7fff00201386 = 0x0;
    *(uint8_t*)0x7fff00201385 = 0x0;
    *(uint8_t*)0x7fff00201384 = 0x0;
    *(uint8_t*)0x7fff00201383 = 0x0;
    *(uint8_t*)0x7fff00201382 = 0x0;
    *(uint8_t*)0x7fff00201381 = 0x0;
    *(uint128_t*)0x7fff00201380 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020139f = 0x0;
    *(uint8_t*)0x7fff0020139e = 0x0;
    *(uint8_t*)0x7fff0020139d = 0x0;
    *(uint8_t*)0x7fff0020139c = 0x0;
    *(uint8_t*)0x7fff0020139b = 0x0;
    *(uint8_t*)0x7fff0020139a = 0x0;
    *(uint8_t*)0x7fff00201399 = 0x0;
    *(uint8_t*)0x7fff00201398 = 0x0;
    *(uint8_t*)0x7fff00201397 = 0x0;
    *(uint8_t*)0x7fff00201396 = 0x0;
    *(uint8_t*)0x7fff00201395 = 0x0;
    *(uint8_t*)0x7fff00201394 = 0x0;
    *(uint8_t*)0x7fff00201393 = 0x0;
    *(uint8_t*)0x7fff00201392 = 0x0;
    *(uint8_t*)0x7fff00201391 = 0x0;
    *(uint128_t*)0x7fff00201390 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002013af = 0x0;
    *(uint8_t*)0x7fff002013ae = 0x0;
    *(uint8_t*)0x7fff002013ad = 0x0;
    *(uint8_t*)0x7fff002013ac = 0x0;
    *(uint8_t*)0x7fff002013ab = 0x0;
    *(uint8_t*)0x7fff002013aa = 0x0;
    *(uint8_t*)0x7fff002013a9 = 0x0;
    *(uint8_t*)0x7fff002013a8 = 0x0;
    *(uint8_t*)0x7fff002013a7 = 0x0;
    *(uint8_t*)0x7fff002013a6 = 0x0;
    *(uint8_t*)0x7fff002013a5 = 0x0;
    *(uint8_t*)0x7fff002013a4 = 0x0;
    *(uint8_t*)0x7fff002013a3 = 0x0;
    *(uint8_t*)0x7fff002013a2 = 0x0;
    *(uint8_t*)0x7fff002013a1 = 0x0;
    *(uint128_t*)0x7fff002013a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002013bf = 0x0;
    *(uint8_t*)0x7fff002013be = 0x0;
    *(uint8_t*)0x7fff002013bd = 0x0;
    *(uint8_t*)0x7fff002013bc = 0x0;
    *(uint8_t*)0x7fff002013bb = 0x0;
    *(uint8_t*)0x7fff002013ba = 0x0;
    *(uint8_t*)0x7fff002013b9 = 0x0;
    *(uint8_t*)0x7fff002013b8 = 0x0;
    *(uint8_t*)0x7fff002013b7 = 0x0;
    *(uint8_t*)0x7fff002013b6 = 0x0;
    *(uint8_t*)0x7fff002013b5 = 0x0;
    *(uint8_t*)0x7fff002013b4 = 0x0;
    *(uint8_t*)0x7fff002013b3 = 0x0;
    *(uint8_t*)0x7fff002013b2 = 0x0;
    *(uint8_t*)0x7fff002013b1 = 0x0;
    *(uint128_t*)0x7fff002013b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t426;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002013cf = 0x0;
    *(uint8_t*)0x7fff002013ce = 0x0;
    *(uint8_t*)0x7fff002013cd = 0x0;
    *(uint8_t*)0x7fff002013cc = 0x0;
    *(uint8_t*)0x7fff002013cb = 0x0;
    *(uint8_t*)0x7fff002013ca = 0x0;
    *(uint8_t*)0x7fff002013c9 = 0x0;
    *(uint8_t*)0x7fff002013c8 = 0x0;
    *(uint8_t*)0x7fff002013c7 = 0x0;
    *(uint8_t*)0x7fff002013c6 = 0x0;
    *(uint8_t*)0x7fff002013c5 = 0x0;
    *(uint8_t*)0x7fff002013c4 = 0x0;
    *(uint8_t*)0x7fff002013c3 = 0x0;
    *(uint8_t*)0x7fff002013c2 = 0x0;
    *(uint8_t*)0x7fff002013c1 = 0x0;
    *(uint128_t*)0x7fff002013c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002013df = 0x0;
    *(uint8_t*)0x7fff002013de = 0x0;
    *(uint8_t*)0x7fff002013dd = 0x0;
    *(uint8_t*)0x7fff002013dc = 0x0;
    *(uint8_t*)0x7fff002013db = 0x0;
    *(uint8_t*)0x7fff002013da = 0x0;
    *(uint8_t*)0x7fff002013d9 = 0x0;
    *(uint8_t*)0x7fff002013d8 = 0x0;
    *(uint8_t*)0x7fff002013d7 = 0x0;
    *(uint8_t*)0x7fff002013d6 = 0x0;
    *(uint8_t*)0x7fff002013d5 = 0x0;
    *(uint8_t*)0x7fff002013d4 = 0x0;
    *(uint8_t*)0x7fff002013d3 = 0x0;
    *(uint8_t*)0x7fff002013d2 = 0x0;
    *(uint8_t*)0x7fff002013d1 = 0x0;
    *(uint128_t*)0x7fff002013d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002013ef = 0x0;
    *(uint8_t*)0x7fff002013ee = 0x0;
    *(uint8_t*)0x7fff002013ed = 0x0;
    *(uint8_t*)0x7fff002013ec = 0x0;
    *(uint8_t*)0x7fff002013eb = 0x0;
    *(uint8_t*)0x7fff002013ea = 0x0;
    *(uint8_t*)0x7fff002013e9 = 0x0;
    *(uint8_t*)0x7fff002013e8 = 0x0;
    *(uint8_t*)0x7fff002013e7 = 0x0;
    *(uint8_t*)0x7fff002013e6 = 0x0;
    *(uint8_t*)0x7fff002013e5 = 0x0;
    *(uint8_t*)0x7fff002013e4 = 0x0;
    *(uint8_t*)0x7fff002013e3 = 0x0;
    *(uint8_t*)0x7fff002013e2 = 0x0;
    *(uint8_t*)0x7fff002013e1 = 0x0;
    *(uint128_t*)0x7fff002013e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002013ff = 0x0;
    *(uint8_t*)0x7fff002013fe = 0x0;
    *(uint8_t*)0x7fff002013fd = 0x0;
    *(uint8_t*)0x7fff002013fc = 0x0;
    *(uint8_t*)0x7fff002013fb = 0x0;
    *(uint8_t*)0x7fff002013fa = 0x0;
    *(uint8_t*)0x7fff002013f9 = 0x0;
    *(uint8_t*)0x7fff002013f8 = 0x0;
    *(uint8_t*)0x7fff002013f7 = 0x0;
    *(uint8_t*)0x7fff002013f6 = 0x0;
    *(uint8_t*)0x7fff002013f5 = 0x0;
    *(uint8_t*)0x7fff002013f4 = 0x0;
    *(uint8_t*)0x7fff002013f3 = 0x0;
    *(uint8_t*)0x7fff002013f2 = 0x0;
    *(uint8_t*)0x7fff002013f1 = 0x0;
    *(uint128_t*)0x7fff002013f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020140f = 0x0;
    *(uint8_t*)0x7fff0020140e = 0x0;
    *(uint8_t*)0x7fff0020140d = 0x0;
    *(uint8_t*)0x7fff0020140c = 0x0;
    *(uint8_t*)0x7fff0020140b = 0x0;
    *(uint8_t*)0x7fff0020140a = 0x0;
    *(uint8_t*)0x7fff00201409 = 0x0;
    *(uint8_t*)0x7fff00201408 = 0x0;
    *(uint8_t*)0x7fff00201407 = 0x0;
    *(uint8_t*)0x7fff00201406 = 0x0;
    *(uint8_t*)0x7fff00201405 = 0x0;
    *(uint8_t*)0x7fff00201404 = 0x0;
    *(uint8_t*)0x7fff00201403 = 0x0;
    *(uint8_t*)0x7fff00201402 = 0x0;
    *(uint8_t*)0x7fff00201401 = 0x0;
    *(uint128_t*)0x7fff00201400 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020141f = 0x0;
    *(uint8_t*)0x7fff0020141e = 0x0;
    *(uint8_t*)0x7fff0020141d = 0x0;
    *(uint8_t*)0x7fff0020141c = 0x0;
    *(uint8_t*)0x7fff0020141b = 0x0;
    *(uint8_t*)0x7fff0020141a = 0x0;
    *(uint8_t*)0x7fff00201419 = 0x0;
    *(uint8_t*)0x7fff00201418 = 0x0;
    *(uint8_t*)0x7fff00201417 = 0x0;
    *(uint8_t*)0x7fff00201416 = 0x0;
    *(uint8_t*)0x7fff00201415 = 0x0;
    *(uint8_t*)0x7fff00201414 = 0x0;
    *(uint8_t*)0x7fff00201413 = 0x0;
    *(uint8_t*)0x7fff00201412 = 0x0;
    *(uint8_t*)0x7fff00201411 = 0x0;
    *(uint128_t*)0x7fff00201410 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020142f = 0x0;
    *(uint8_t*)0x7fff0020142e = 0x0;
    *(uint8_t*)0x7fff0020142d = 0x0;
    *(uint8_t*)0x7fff0020142c = 0x0;
    *(uint8_t*)0x7fff0020142b = 0x0;
    *(uint8_t*)0x7fff0020142a = 0x0;
    *(uint8_t*)0x7fff00201429 = 0x0;
    *(uint8_t*)0x7fff00201428 = 0x0;
    *(uint8_t*)0x7fff00201427 = 0x0;
    *(uint8_t*)0x7fff00201426 = 0x0;
    *(uint8_t*)0x7fff00201425 = 0x0;
    *(uint8_t*)0x7fff00201424 = 0x0;
    *(uint8_t*)0x7fff00201423 = 0x0;
    *(uint8_t*)0x7fff00201422 = 0x0;
    *(uint8_t*)0x7fff00201421 = 0x0;
    *(uint128_t*)0x7fff00201420 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020143f = 0x0;
    *(uint8_t*)0x7fff0020143e = 0x0;
    *(uint8_t*)0x7fff0020143d = 0x0;
    *(uint8_t*)0x7fff0020143c = 0x0;
    *(uint8_t*)0x7fff0020143b = 0x0;
    *(uint8_t*)0x7fff0020143a = 0x0;
    *(uint8_t*)0x7fff00201439 = 0x0;
    *(uint8_t*)0x7fff00201438 = 0x0;
    *(uint8_t*)0x7fff00201437 = 0x0;
    *(uint8_t*)0x7fff00201436 = 0x0;
    *(uint8_t*)0x7fff00201435 = 0x0;
    *(uint8_t*)0x7fff00201434 = 0x0;
    *(uint8_t*)0x7fff00201433 = 0x0;
    *(uint8_t*)0x7fff00201432 = 0x0;
    *(uint8_t*)0x7fff00201431 = 0x0;
    *(uint128_t*)0x7fff00201430 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t428;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020144f = 0x0;
    *(uint8_t*)0x7fff0020144e = 0x0;
    *(uint8_t*)0x7fff0020144d = 0x0;
    *(uint8_t*)0x7fff0020144c = 0x0;
    *(uint8_t*)0x7fff0020144b = 0x0;
    *(uint8_t*)0x7fff0020144a = 0x0;
    *(uint8_t*)0x7fff00201449 = 0x0;
    *(uint8_t*)0x7fff00201448 = 0x0;
    *(uint8_t*)0x7fff00201447 = 0x0;
    *(uint8_t*)0x7fff00201446 = 0x0;
    *(uint8_t*)0x7fff00201445 = 0x0;
    *(uint8_t*)0x7fff00201444 = 0x0;
    *(uint8_t*)0x7fff00201443 = 0x0;
    *(uint8_t*)0x7fff00201442 = 0x0;
    *(uint8_t*)0x7fff00201441 = 0x0;
    *(uint128_t*)0x7fff00201440 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020145f = 0x0;
    *(uint8_t*)0x7fff0020145e = 0x0;
    *(uint8_t*)0x7fff0020145d = 0x0;
    *(uint8_t*)0x7fff0020145c = 0x0;
    *(uint8_t*)0x7fff0020145b = 0x0;
    *(uint8_t*)0x7fff0020145a = 0x0;
    *(uint8_t*)0x7fff00201459 = 0x0;
    *(uint8_t*)0x7fff00201458 = 0x0;
    *(uint8_t*)0x7fff00201457 = 0x0;
    *(uint8_t*)0x7fff00201456 = 0x0;
    *(uint8_t*)0x7fff00201455 = 0x0;
    *(uint8_t*)0x7fff00201454 = 0x0;
    *(uint8_t*)0x7fff00201453 = 0x0;
    *(uint8_t*)0x7fff00201452 = 0x0;
    *(uint8_t*)0x7fff00201451 = 0x0;
    *(uint128_t*)0x7fff00201450 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020146f = 0x0;
    *(uint8_t*)0x7fff0020146e = 0x0;
    *(uint8_t*)0x7fff0020146d = 0x0;
    *(uint8_t*)0x7fff0020146c = 0x0;
    *(uint8_t*)0x7fff0020146b = 0x0;
    *(uint8_t*)0x7fff0020146a = 0x0;
    *(uint8_t*)0x7fff00201469 = 0x0;
    *(uint8_t*)0x7fff00201468 = 0x0;
    *(uint8_t*)0x7fff00201467 = 0x0;
    *(uint8_t*)0x7fff00201466 = 0x0;
    *(uint8_t*)0x7fff00201465 = 0x0;
    *(uint8_t*)0x7fff00201464 = 0x0;
    *(uint8_t*)0x7fff00201463 = 0x0;
    *(uint8_t*)0x7fff00201462 = 0x0;
    *(uint8_t*)0x7fff00201461 = 0x0;
    *(uint128_t*)0x7fff00201460 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020147f = 0x0;
    *(uint8_t*)0x7fff0020147e = 0x0;
    *(uint8_t*)0x7fff0020147d = 0x0;
    *(uint8_t*)0x7fff0020147c = 0x0;
    *(uint8_t*)0x7fff0020147b = 0x0;
    *(uint8_t*)0x7fff0020147a = 0x0;
    *(uint8_t*)0x7fff00201479 = 0x0;
    *(uint8_t*)0x7fff00201478 = 0x0;
    *(uint8_t*)0x7fff00201477 = 0x0;
    *(uint8_t*)0x7fff00201476 = 0x0;
    *(uint8_t*)0x7fff00201475 = 0x0;
    *(uint8_t*)0x7fff00201474 = 0x0;
    *(uint8_t*)0x7fff00201473 = 0x0;
    *(uint8_t*)0x7fff00201472 = 0x0;
    *(uint8_t*)0x7fff00201471 = 0x0;
    *(uint128_t*)0x7fff00201470 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020148f = 0x0;
    *(uint8_t*)0x7fff0020148e = 0x0;
    *(uint8_t*)0x7fff0020148d = 0x0;
    *(uint8_t*)0x7fff0020148c = 0x0;
    *(uint8_t*)0x7fff0020148b = 0x0;
    *(uint8_t*)0x7fff0020148a = 0x0;
    *(uint8_t*)0x7fff00201489 = 0x0;
    *(uint8_t*)0x7fff00201488 = 0x0;
    *(uint8_t*)0x7fff00201487 = 0x0;
    *(uint8_t*)0x7fff00201486 = 0x0;
    *(uint8_t*)0x7fff00201485 = 0x0;
    *(uint8_t*)0x7fff00201484 = 0x0;
    *(uint8_t*)0x7fff00201483 = 0x0;
    *(uint8_t*)0x7fff00201482 = 0x0;
    *(uint8_t*)0x7fff00201481 = 0x0;
    *(uint128_t*)0x7fff00201480 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020149f = 0x0;
    *(uint8_t*)0x7fff0020149e = 0x0;
    *(uint8_t*)0x7fff0020149d = 0x0;
    *(uint8_t*)0x7fff0020149c = 0x0;
    *(uint8_t*)0x7fff0020149b = 0x0;
    *(uint8_t*)0x7fff0020149a = 0x0;
    *(uint8_t*)0x7fff00201499 = 0x0;
    *(uint8_t*)0x7fff00201498 = 0x0;
    *(uint8_t*)0x7fff00201497 = 0x0;
    *(uint8_t*)0x7fff00201496 = 0x0;
    *(uint8_t*)0x7fff00201495 = 0x0;
    *(uint8_t*)0x7fff00201494 = 0x0;
    *(uint8_t*)0x7fff00201493 = 0x0;
    *(uint8_t*)0x7fff00201492 = 0x0;
    *(uint8_t*)0x7fff00201491 = 0x0;
    *(uint128_t*)0x7fff00201490 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002014af = 0x0;
    *(uint8_t*)0x7fff002014ae = 0x0;
    *(uint8_t*)0x7fff002014ad = 0x0;
    *(uint8_t*)0x7fff002014ac = 0x0;
    *(uint8_t*)0x7fff002014ab = 0x0;
    *(uint8_t*)0x7fff002014aa = 0x0;
    *(uint8_t*)0x7fff002014a9 = 0x0;
    *(uint8_t*)0x7fff002014a8 = 0x0;
    *(uint8_t*)0x7fff002014a7 = 0x0;
    *(uint8_t*)0x7fff002014a6 = 0x0;
    *(uint8_t*)0x7fff002014a5 = 0x0;
    *(uint8_t*)0x7fff002014a4 = 0x0;
    *(uint8_t*)0x7fff002014a3 = 0x0;
    *(uint8_t*)0x7fff002014a2 = 0x0;
    *(uint8_t*)0x7fff002014a1 = 0x0;
    *(uint128_t*)0x7fff002014a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002014bf = 0x0;
    *(uint8_t*)0x7fff002014be = 0x0;
    *(uint8_t*)0x7fff002014bd = 0x0;
    *(uint8_t*)0x7fff002014bc = 0x0;
    *(uint8_t*)0x7fff002014bb = 0x0;
    *(uint8_t*)0x7fff002014ba = 0x0;
    *(uint8_t*)0x7fff002014b9 = 0x0;
    *(uint8_t*)0x7fff002014b8 = 0x0;
    *(uint8_t*)0x7fff002014b7 = 0x0;
    *(uint8_t*)0x7fff002014b6 = 0x0;
    *(uint8_t*)0x7fff002014b5 = 0x0;
    *(uint8_t*)0x7fff002014b4 = 0x0;
    *(uint8_t*)0x7fff002014b3 = 0x0;
    *(uint8_t*)0x7fff002014b2 = 0x0;
    *(uint8_t*)0x7fff002014b1 = 0x0;
    *(uint128_t*)0x7fff002014b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t430;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002014cf = 0x0;
    *(uint8_t*)0x7fff002014ce = 0x0;
    *(uint8_t*)0x7fff002014cd = 0x0;
    *(uint8_t*)0x7fff002014cc = 0x0;
    *(uint8_t*)0x7fff002014cb = 0x0;
    *(uint8_t*)0x7fff002014ca = 0x0;
    *(uint8_t*)0x7fff002014c9 = 0x0;
    *(uint8_t*)0x7fff002014c8 = 0x0;
    *(uint8_t*)0x7fff002014c7 = 0x0;
    *(uint8_t*)0x7fff002014c6 = 0x0;
    *(uint8_t*)0x7fff002014c5 = 0x0;
    *(uint8_t*)0x7fff002014c4 = 0x0;
    *(uint8_t*)0x7fff002014c3 = 0x0;
    *(uint8_t*)0x7fff002014c2 = 0x0;
    *(uint8_t*)0x7fff002014c1 = 0x0;
    *(uint128_t*)0x7fff002014c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002014df = 0x0;
    *(uint8_t*)0x7fff002014de = 0x0;
    *(uint8_t*)0x7fff002014dd = 0x0;
    *(uint8_t*)0x7fff002014dc = 0x0;
    *(uint8_t*)0x7fff002014db = 0x0;
    *(uint8_t*)0x7fff002014da = 0x0;
    *(uint8_t*)0x7fff002014d9 = 0x0;
    *(uint8_t*)0x7fff002014d8 = 0x0;
    *(uint8_t*)0x7fff002014d7 = 0x0;
    *(uint8_t*)0x7fff002014d6 = 0x0;
    *(uint8_t*)0x7fff002014d5 = 0x0;
    *(uint8_t*)0x7fff002014d4 = 0x0;
    *(uint8_t*)0x7fff002014d3 = 0x0;
    *(uint8_t*)0x7fff002014d2 = 0x0;
    *(uint8_t*)0x7fff002014d1 = 0x0;
    *(uint128_t*)0x7fff002014d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002014ef = 0x0;
    *(uint8_t*)0x7fff002014ee = 0x0;
    *(uint8_t*)0x7fff002014ed = 0x0;
    *(uint8_t*)0x7fff002014ec = 0x0;
    *(uint8_t*)0x7fff002014eb = 0x0;
    *(uint8_t*)0x7fff002014ea = 0x0;
    *(uint8_t*)0x7fff002014e9 = 0x0;
    *(uint8_t*)0x7fff002014e8 = 0x0;
    *(uint8_t*)0x7fff002014e7 = 0x0;
    *(uint8_t*)0x7fff002014e6 = 0x0;
    *(uint8_t*)0x7fff002014e5 = 0x0;
    *(uint8_t*)0x7fff002014e4 = 0x0;
    *(uint8_t*)0x7fff002014e3 = 0x0;
    *(uint8_t*)0x7fff002014e2 = 0x0;
    *(uint8_t*)0x7fff002014e1 = 0x0;
    *(uint128_t*)0x7fff002014e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002014ff = 0x0;
    *(uint8_t*)0x7fff002014fe = 0x0;
    *(uint8_t*)0x7fff002014fd = 0x0;
    *(uint8_t*)0x7fff002014fc = 0x0;
    *(uint8_t*)0x7fff002014fb = 0x0;
    *(uint8_t*)0x7fff002014fa = 0x0;
    *(uint8_t*)0x7fff002014f9 = 0x0;
    *(uint8_t*)0x7fff002014f8 = 0x0;
    *(uint8_t*)0x7fff002014f7 = 0x0;
    *(uint8_t*)0x7fff002014f6 = 0x0;
    *(uint8_t*)0x7fff002014f5 = 0x0;
    *(uint8_t*)0x7fff002014f4 = 0x0;
    *(uint8_t*)0x7fff002014f3 = 0x0;
    *(uint8_t*)0x7fff002014f2 = 0x0;
    *(uint8_t*)0x7fff002014f1 = 0x0;
    *(uint128_t*)0x7fff002014f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020150f = 0x0;
    *(uint8_t*)0x7fff0020150e = 0x0;
    *(uint8_t*)0x7fff0020150d = 0x0;
    *(uint8_t*)0x7fff0020150c = 0x0;
    *(uint8_t*)0x7fff0020150b = 0x0;
    *(uint8_t*)0x7fff0020150a = 0x0;
    *(uint8_t*)0x7fff00201509 = 0x0;
    *(uint8_t*)0x7fff00201508 = 0x0;
    *(uint8_t*)0x7fff00201507 = 0x0;
    *(uint8_t*)0x7fff00201506 = 0x0;
    *(uint8_t*)0x7fff00201505 = 0x0;
    *(uint8_t*)0x7fff00201504 = 0x0;
    *(uint8_t*)0x7fff00201503 = 0x0;
    *(uint8_t*)0x7fff00201502 = 0x0;
    *(uint8_t*)0x7fff00201501 = 0x0;
    *(uint128_t*)0x7fff00201500 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020151f = 0x0;
    *(uint8_t*)0x7fff0020151e = 0x0;
    *(uint8_t*)0x7fff0020151d = 0x0;
    *(uint8_t*)0x7fff0020151c = 0x0;
    *(uint8_t*)0x7fff0020151b = 0x0;
    *(uint8_t*)0x7fff0020151a = 0x0;
    *(uint8_t*)0x7fff00201519 = 0x0;
    *(uint8_t*)0x7fff00201518 = 0x0;
    *(uint8_t*)0x7fff00201517 = 0x0;
    *(uint8_t*)0x7fff00201516 = 0x0;
    *(uint8_t*)0x7fff00201515 = 0x0;
    *(uint8_t*)0x7fff00201514 = 0x0;
    *(uint8_t*)0x7fff00201513 = 0x0;
    *(uint8_t*)0x7fff00201512 = 0x0;
    *(uint8_t*)0x7fff00201511 = 0x0;
    *(uint128_t*)0x7fff00201510 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020152f = 0x0;
    *(uint8_t*)0x7fff0020152e = 0x0;
    *(uint8_t*)0x7fff0020152d = 0x0;
    *(uint8_t*)0x7fff0020152c = 0x0;
    *(uint8_t*)0x7fff0020152b = 0x0;
    *(uint8_t*)0x7fff0020152a = 0x0;
    *(uint8_t*)0x7fff00201529 = 0x0;
    *(uint8_t*)0x7fff00201528 = 0x0;
    *(uint8_t*)0x7fff00201527 = 0x0;
    *(uint8_t*)0x7fff00201526 = 0x0;
    *(uint8_t*)0x7fff00201525 = 0x0;
    *(uint8_t*)0x7fff00201524 = 0x0;
    *(uint8_t*)0x7fff00201523 = 0x0;
    *(uint8_t*)0x7fff00201522 = 0x0;
    *(uint8_t*)0x7fff00201521 = 0x0;
    *(uint128_t*)0x7fff00201520 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020153f = 0x0;
    *(uint8_t*)0x7fff0020153e = 0x0;
    *(uint8_t*)0x7fff0020153d = 0x0;
    *(uint8_t*)0x7fff0020153c = 0x0;
    *(uint8_t*)0x7fff0020153b = 0x0;
    *(uint8_t*)0x7fff0020153a = 0x0;
    *(uint8_t*)0x7fff00201539 = 0x0;
    *(uint8_t*)0x7fff00201538 = 0x0;
    *(uint8_t*)0x7fff00201537 = 0x0;
    *(uint8_t*)0x7fff00201536 = 0x0;
    *(uint8_t*)0x7fff00201535 = 0x0;
    *(uint8_t*)0x7fff00201534 = 0x0;
    *(uint8_t*)0x7fff00201533 = 0x0;
    *(uint8_t*)0x7fff00201532 = 0x0;
    *(uint8_t*)0x7fff00201531 = 0x0;
    *(uint128_t*)0x7fff00201530 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t432;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020154f = 0x0;
    *(uint8_t*)0x7fff0020154e = 0x0;
    *(uint8_t*)0x7fff0020154d = 0x0;
    *(uint8_t*)0x7fff0020154c = 0x0;
    *(uint8_t*)0x7fff0020154b = 0x0;
    *(uint8_t*)0x7fff0020154a = 0x0;
    *(uint8_t*)0x7fff00201549 = 0x0;
    *(uint8_t*)0x7fff00201548 = 0x0;
    *(uint8_t*)0x7fff00201547 = 0x0;
    *(uint8_t*)0x7fff00201546 = 0x0;
    *(uint8_t*)0x7fff00201545 = 0x0;
    *(uint8_t*)0x7fff00201544 = 0x0;
    *(uint8_t*)0x7fff00201543 = 0x0;
    *(uint8_t*)0x7fff00201542 = 0x0;
    *(uint8_t*)0x7fff00201541 = 0x0;
    *(uint128_t*)0x7fff00201540 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020155f = 0x0;
    *(uint8_t*)0x7fff0020155e = 0x0;
    *(uint8_t*)0x7fff0020155d = 0x0;
    *(uint8_t*)0x7fff0020155c = 0x0;
    *(uint8_t*)0x7fff0020155b = 0x0;
    *(uint8_t*)0x7fff0020155a = 0x0;
    *(uint8_t*)0x7fff00201559 = 0x0;
    *(uint8_t*)0x7fff00201558 = 0x0;
    *(uint8_t*)0x7fff00201557 = 0x0;
    *(uint8_t*)0x7fff00201556 = 0x0;
    *(uint8_t*)0x7fff00201555 = 0x0;
    *(uint8_t*)0x7fff00201554 = 0x0;
    *(uint8_t*)0x7fff00201553 = 0x0;
    *(uint8_t*)0x7fff00201552 = 0x0;
    *(uint8_t*)0x7fff00201551 = 0x0;
    *(uint128_t*)0x7fff00201550 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020156f = 0x0;
    *(uint8_t*)0x7fff0020156e = 0x0;
    *(uint8_t*)0x7fff0020156d = 0x0;
    *(uint8_t*)0x7fff0020156c = 0x0;
    *(uint8_t*)0x7fff0020156b = 0x0;
    *(uint8_t*)0x7fff0020156a = 0x0;
    *(uint8_t*)0x7fff00201569 = 0x0;
    *(uint8_t*)0x7fff00201568 = 0x0;
    *(uint8_t*)0x7fff00201567 = 0x0;
    *(uint8_t*)0x7fff00201566 = 0x0;
    *(uint8_t*)0x7fff00201565 = 0x0;
    *(uint8_t*)0x7fff00201564 = 0x0;
    *(uint8_t*)0x7fff00201563 = 0x0;
    *(uint8_t*)0x7fff00201562 = 0x0;
    *(uint8_t*)0x7fff00201561 = 0x0;
    *(uint128_t*)0x7fff00201560 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020157f = 0x0;
    *(uint8_t*)0x7fff0020157e = 0x0;
    *(uint8_t*)0x7fff0020157d = 0x0;
    *(uint8_t*)0x7fff0020157c = 0x0;
    *(uint8_t*)0x7fff0020157b = 0x0;
    *(uint8_t*)0x7fff0020157a = 0x0;
    *(uint8_t*)0x7fff00201579 = 0x0;
    *(uint8_t*)0x7fff00201578 = 0x0;
    *(uint8_t*)0x7fff00201577 = 0x0;
    *(uint8_t*)0x7fff00201576 = 0x0;
    *(uint8_t*)0x7fff00201575 = 0x0;
    *(uint8_t*)0x7fff00201574 = 0x0;
    *(uint8_t*)0x7fff00201573 = 0x0;
    *(uint8_t*)0x7fff00201572 = 0x0;
    *(uint8_t*)0x7fff00201571 = 0x0;
    *(uint128_t*)0x7fff00201570 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020158f = 0x0;
    *(uint8_t*)0x7fff0020158e = 0x0;
    *(uint8_t*)0x7fff0020158d = 0x0;
    *(uint8_t*)0x7fff0020158c = 0x0;
    *(uint8_t*)0x7fff0020158b = 0x0;
    *(uint8_t*)0x7fff0020158a = 0x0;
    *(uint8_t*)0x7fff00201589 = 0x0;
    *(uint8_t*)0x7fff00201588 = 0x0;
    *(uint8_t*)0x7fff00201587 = 0x0;
    *(uint8_t*)0x7fff00201586 = 0x0;
    *(uint8_t*)0x7fff00201585 = 0x0;
    *(uint8_t*)0x7fff00201584 = 0x0;
    *(uint8_t*)0x7fff00201583 = 0x0;
    *(uint8_t*)0x7fff00201582 = 0x0;
    *(uint8_t*)0x7fff00201581 = 0x0;
    *(uint128_t*)0x7fff00201580 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020159f = 0x0;
    *(uint8_t*)0x7fff0020159e = 0x0;
    *(uint8_t*)0x7fff0020159d = 0x0;
    *(uint8_t*)0x7fff0020159c = 0x0;
    *(uint8_t*)0x7fff0020159b = 0x0;
    *(uint8_t*)0x7fff0020159a = 0x0;
    *(uint8_t*)0x7fff00201599 = 0x0;
    *(uint8_t*)0x7fff00201598 = 0x0;
    *(uint8_t*)0x7fff00201597 = 0x0;
    *(uint8_t*)0x7fff00201596 = 0x0;
    *(uint8_t*)0x7fff00201595 = 0x0;
    *(uint8_t*)0x7fff00201594 = 0x0;
    *(uint8_t*)0x7fff00201593 = 0x0;
    *(uint8_t*)0x7fff00201592 = 0x0;
    *(uint8_t*)0x7fff00201591 = 0x0;
    *(uint128_t*)0x7fff00201590 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002015af = 0x0;
    *(uint8_t*)0x7fff002015ae = 0x0;
    *(uint8_t*)0x7fff002015ad = 0x0;
    *(uint8_t*)0x7fff002015ac = 0x0;
    *(uint8_t*)0x7fff002015ab = 0x0;
    *(uint8_t*)0x7fff002015aa = 0x0;
    *(uint8_t*)0x7fff002015a9 = 0x0;
    *(uint8_t*)0x7fff002015a8 = 0x0;
    *(uint8_t*)0x7fff002015a7 = 0x0;
    *(uint8_t*)0x7fff002015a6 = 0x0;
    *(uint8_t*)0x7fff002015a5 = 0x0;
    *(uint8_t*)0x7fff002015a4 = 0x0;
    *(uint8_t*)0x7fff002015a3 = 0x0;
    *(uint8_t*)0x7fff002015a2 = 0x0;
    *(uint8_t*)0x7fff002015a1 = 0x0;
    *(uint128_t*)0x7fff002015a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002015bf = 0x0;
    *(uint8_t*)0x7fff002015be = 0x0;
    *(uint8_t*)0x7fff002015bd = 0x0;
    *(uint8_t*)0x7fff002015bc = 0x0;
    *(uint8_t*)0x7fff002015bb = 0x0;
    *(uint8_t*)0x7fff002015ba = 0x0;
    *(uint8_t*)0x7fff002015b9 = 0x0;
    *(uint8_t*)0x7fff002015b8 = 0x0;
    *(uint8_t*)0x7fff002015b7 = 0x0;
    *(uint8_t*)0x7fff002015b6 = 0x0;
    *(uint8_t*)0x7fff002015b5 = 0x0;
    *(uint8_t*)0x7fff002015b4 = 0x0;
    *(uint8_t*)0x7fff002015b3 = 0x0;
    *(uint8_t*)0x7fff002015b2 = 0x0;
    *(uint8_t*)0x7fff002015b1 = 0x0;
    *(uint128_t*)0x7fff002015b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t434;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002015cf = 0x0;
    *(uint8_t*)0x7fff002015ce = 0x0;
    *(uint8_t*)0x7fff002015cd = 0x0;
    *(uint8_t*)0x7fff002015cc = 0x0;
    *(uint8_t*)0x7fff002015cb = 0x0;
    *(uint8_t*)0x7fff002015ca = 0x0;
    *(uint8_t*)0x7fff002015c9 = 0x0;
    *(uint8_t*)0x7fff002015c8 = 0x0;
    *(uint8_t*)0x7fff002015c7 = 0x0;
    *(uint8_t*)0x7fff002015c6 = 0x0;
    *(uint8_t*)0x7fff002015c5 = 0x0;
    *(uint8_t*)0x7fff002015c4 = 0x0;
    *(uint8_t*)0x7fff002015c3 = 0x0;
    *(uint8_t*)0x7fff002015c2 = 0x0;
    *(uint8_t*)0x7fff002015c1 = 0x0;
    *(uint128_t*)0x7fff002015c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002015df = 0x0;
    *(uint8_t*)0x7fff002015de = 0x0;
    *(uint8_t*)0x7fff002015dd = 0x0;
    *(uint8_t*)0x7fff002015dc = 0x0;
    *(uint8_t*)0x7fff002015db = 0x0;
    *(uint8_t*)0x7fff002015da = 0x0;
    *(uint8_t*)0x7fff002015d9 = 0x0;
    *(uint8_t*)0x7fff002015d8 = 0x0;
    *(uint8_t*)0x7fff002015d7 = 0x0;
    *(uint8_t*)0x7fff002015d6 = 0x0;
    *(uint8_t*)0x7fff002015d5 = 0x0;
    *(uint8_t*)0x7fff002015d4 = 0x0;
    *(uint8_t*)0x7fff002015d3 = 0x0;
    *(uint8_t*)0x7fff002015d2 = 0x0;
    *(uint8_t*)0x7fff002015d1 = 0x0;
    *(uint128_t*)0x7fff002015d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002015ef = 0x0;
    *(uint8_t*)0x7fff002015ee = 0x0;
    *(uint8_t*)0x7fff002015ed = 0x0;
    *(uint8_t*)0x7fff002015ec = 0x0;
    *(uint8_t*)0x7fff002015eb = 0x0;
    *(uint8_t*)0x7fff002015ea = 0x0;
    *(uint8_t*)0x7fff002015e9 = 0x0;
    *(uint8_t*)0x7fff002015e8 = 0x0;
    *(uint8_t*)0x7fff002015e7 = 0x0;
    *(uint8_t*)0x7fff002015e6 = 0x0;
    *(uint8_t*)0x7fff002015e5 = 0x0;
    *(uint8_t*)0x7fff002015e4 = 0x0;
    *(uint8_t*)0x7fff002015e3 = 0x0;
    *(uint8_t*)0x7fff002015e2 = 0x0;
    *(uint8_t*)0x7fff002015e1 = 0x0;
    *(uint128_t*)0x7fff002015e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002015ff = 0x0;
    *(uint8_t*)0x7fff002015fe = 0x0;
    *(uint8_t*)0x7fff002015fd = 0x0;
    *(uint8_t*)0x7fff002015fc = 0x0;
    *(uint8_t*)0x7fff002015fb = 0x0;
    *(uint8_t*)0x7fff002015fa = 0x0;
    *(uint8_t*)0x7fff002015f9 = 0x0;
    *(uint8_t*)0x7fff002015f8 = 0x0;
    *(uint8_t*)0x7fff002015f7 = 0x0;
    *(uint8_t*)0x7fff002015f6 = 0x0;
    *(uint8_t*)0x7fff002015f5 = 0x0;
    *(uint8_t*)0x7fff002015f4 = 0x0;
    *(uint8_t*)0x7fff002015f3 = 0x0;
    *(uint8_t*)0x7fff002015f2 = 0x0;
    *(uint8_t*)0x7fff002015f1 = 0x0;
    *(uint128_t*)0x7fff002015f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020160f = 0x0;
    *(uint8_t*)0x7fff0020160e = 0x0;
    *(uint8_t*)0x7fff0020160d = 0x0;
    *(uint8_t*)0x7fff0020160c = 0x0;
    *(uint8_t*)0x7fff0020160b = 0x0;
    *(uint8_t*)0x7fff0020160a = 0x0;
    *(uint8_t*)0x7fff00201609 = 0x0;
    *(uint8_t*)0x7fff00201608 = 0x0;
    *(uint8_t*)0x7fff00201607 = 0x0;
    *(uint8_t*)0x7fff00201606 = 0x0;
    *(uint8_t*)0x7fff00201605 = 0x0;
    *(uint8_t*)0x7fff00201604 = 0x0;
    *(uint8_t*)0x7fff00201603 = 0x0;
    *(uint8_t*)0x7fff00201602 = 0x0;
    *(uint8_t*)0x7fff00201601 = 0x0;
    *(uint128_t*)0x7fff00201600 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020161f = 0x0;
    *(uint8_t*)0x7fff0020161e = 0x0;
    *(uint8_t*)0x7fff0020161d = 0x0;
    *(uint8_t*)0x7fff0020161c = 0x0;
    *(uint8_t*)0x7fff0020161b = 0x0;
    *(uint8_t*)0x7fff0020161a = 0x0;
    *(uint8_t*)0x7fff00201619 = 0x0;
    *(uint8_t*)0x7fff00201618 = 0x0;
    *(uint8_t*)0x7fff00201617 = 0x0;
    *(uint8_t*)0x7fff00201616 = 0x0;
    *(uint8_t*)0x7fff00201615 = 0x0;
    *(uint8_t*)0x7fff00201614 = 0x0;
    *(uint8_t*)0x7fff00201613 = 0x0;
    *(uint8_t*)0x7fff00201612 = 0x0;
    *(uint8_t*)0x7fff00201611 = 0x0;
    *(uint128_t*)0x7fff00201610 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020162f = 0x0;
    *(uint8_t*)0x7fff0020162e = 0x0;
    *(uint8_t*)0x7fff0020162d = 0x0;
    *(uint8_t*)0x7fff0020162c = 0x0;
    *(uint8_t*)0x7fff0020162b = 0x0;
    *(uint8_t*)0x7fff0020162a = 0x0;
    *(uint8_t*)0x7fff00201629 = 0x0;
    *(uint8_t*)0x7fff00201628 = 0x0;
    *(uint8_t*)0x7fff00201627 = 0x0;
    *(uint8_t*)0x7fff00201626 = 0x0;
    *(uint8_t*)0x7fff00201625 = 0x0;
    *(uint8_t*)0x7fff00201624 = 0x0;
    *(uint8_t*)0x7fff00201623 = 0x0;
    *(uint8_t*)0x7fff00201622 = 0x0;
    *(uint8_t*)0x7fff00201621 = 0x0;
    *(uint128_t*)0x7fff00201620 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020163f = 0x0;
    *(uint8_t*)0x7fff0020163e = 0x0;
    *(uint8_t*)0x7fff0020163d = 0x0;
    *(uint8_t*)0x7fff0020163c = 0x0;
    *(uint8_t*)0x7fff0020163b = 0x0;
    *(uint8_t*)0x7fff0020163a = 0x0;
    *(uint8_t*)0x7fff00201639 = 0x0;
    *(uint8_t*)0x7fff00201638 = 0x0;
    *(uint8_t*)0x7fff00201637 = 0x0;
    *(uint8_t*)0x7fff00201636 = 0x0;
    *(uint8_t*)0x7fff00201635 = 0x0;
    *(uint8_t*)0x7fff00201634 = 0x0;
    *(uint8_t*)0x7fff00201633 = 0x0;
    *(uint8_t*)0x7fff00201632 = 0x0;
    *(uint8_t*)0x7fff00201631 = 0x0;
    *(uint128_t*)0x7fff00201630 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t436;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020164f = 0x0;
    *(uint8_t*)0x7fff0020164e = 0x0;
    *(uint8_t*)0x7fff0020164d = 0x0;
    *(uint8_t*)0x7fff0020164c = 0x0;
    *(uint8_t*)0x7fff0020164b = 0x0;
    *(uint8_t*)0x7fff0020164a = 0x0;
    *(uint8_t*)0x7fff00201649 = 0x0;
    *(uint8_t*)0x7fff00201648 = 0x0;
    *(uint8_t*)0x7fff00201647 = 0x0;
    *(uint8_t*)0x7fff00201646 = 0x0;
    *(uint8_t*)0x7fff00201645 = 0x0;
    *(uint8_t*)0x7fff00201644 = 0x0;
    *(uint8_t*)0x7fff00201643 = 0x0;
    *(uint8_t*)0x7fff00201642 = 0x0;
    *(uint8_t*)0x7fff00201641 = 0x0;
    *(uint128_t*)0x7fff00201640 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020165f = 0x0;
    *(uint8_t*)0x7fff0020165e = 0x0;
    *(uint8_t*)0x7fff0020165d = 0x0;
    *(uint8_t*)0x7fff0020165c = 0x0;
    *(uint8_t*)0x7fff0020165b = 0x0;
    *(uint8_t*)0x7fff0020165a = 0x0;
    *(uint8_t*)0x7fff00201659 = 0x0;
    *(uint8_t*)0x7fff00201658 = 0x0;
    *(uint8_t*)0x7fff00201657 = 0x0;
    *(uint8_t*)0x7fff00201656 = 0x0;
    *(uint8_t*)0x7fff00201655 = 0x0;
    *(uint8_t*)0x7fff00201654 = 0x0;
    *(uint8_t*)0x7fff00201653 = 0x0;
    *(uint8_t*)0x7fff00201652 = 0x0;
    *(uint8_t*)0x7fff00201651 = 0x0;
    *(uint128_t*)0x7fff00201650 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020166f = 0x0;
    *(uint8_t*)0x7fff0020166e = 0x0;
    *(uint8_t*)0x7fff0020166d = 0x0;
    *(uint8_t*)0x7fff0020166c = 0x0;
    *(uint8_t*)0x7fff0020166b = 0x0;
    *(uint8_t*)0x7fff0020166a = 0x0;
    *(uint8_t*)0x7fff00201669 = 0x0;
    *(uint8_t*)0x7fff00201668 = 0x0;
    *(uint8_t*)0x7fff00201667 = 0x0;
    *(uint8_t*)0x7fff00201666 = 0x0;
    *(uint8_t*)0x7fff00201665 = 0x0;
    *(uint8_t*)0x7fff00201664 = 0x0;
    *(uint8_t*)0x7fff00201663 = 0x0;
    *(uint8_t*)0x7fff00201662 = 0x0;
    *(uint8_t*)0x7fff00201661 = 0x0;
    *(uint128_t*)0x7fff00201660 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020167f = 0x0;
    *(uint8_t*)0x7fff0020167e = 0x0;
    *(uint8_t*)0x7fff0020167d = 0x0;
    *(uint8_t*)0x7fff0020167c = 0x0;
    *(uint8_t*)0x7fff0020167b = 0x0;
    *(uint8_t*)0x7fff0020167a = 0x0;
    *(uint8_t*)0x7fff00201679 = 0x0;
    *(uint8_t*)0x7fff00201678 = 0x0;
    *(uint8_t*)0x7fff00201677 = 0x0;
    *(uint8_t*)0x7fff00201676 = 0x0;
    *(uint8_t*)0x7fff00201675 = 0x0;
    *(uint8_t*)0x7fff00201674 = 0x0;
    *(uint8_t*)0x7fff00201673 = 0x0;
    *(uint8_t*)0x7fff00201672 = 0x0;
    *(uint8_t*)0x7fff00201671 = 0x0;
    *(uint128_t*)0x7fff00201670 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020168f = 0x0;
    *(uint8_t*)0x7fff0020168e = 0x0;
    *(uint8_t*)0x7fff0020168d = 0x0;
    *(uint8_t*)0x7fff0020168c = 0x0;
    *(uint8_t*)0x7fff0020168b = 0x0;
    *(uint8_t*)0x7fff0020168a = 0x0;
    *(uint8_t*)0x7fff00201689 = 0x0;
    *(uint8_t*)0x7fff00201688 = 0x0;
    *(uint8_t*)0x7fff00201687 = 0x0;
    *(uint8_t*)0x7fff00201686 = 0x0;
    *(uint8_t*)0x7fff00201685 = 0x0;
    *(uint8_t*)0x7fff00201684 = 0x0;
    *(uint8_t*)0x7fff00201683 = 0x0;
    *(uint8_t*)0x7fff00201682 = 0x0;
    *(uint8_t*)0x7fff00201681 = 0x0;
    *(uint128_t*)0x7fff00201680 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020169f = 0x0;
    *(uint8_t*)0x7fff0020169e = 0x0;
    *(uint8_t*)0x7fff0020169d = 0x0;
    *(uint8_t*)0x7fff0020169c = 0x0;
    *(uint8_t*)0x7fff0020169b = 0x0;
    *(uint8_t*)0x7fff0020169a = 0x0;
    *(uint8_t*)0x7fff00201699 = 0x0;
    *(uint8_t*)0x7fff00201698 = 0x0;
    *(uint8_t*)0x7fff00201697 = 0x0;
    *(uint8_t*)0x7fff00201696 = 0x0;
    *(uint8_t*)0x7fff00201695 = 0x0;
    *(uint8_t*)0x7fff00201694 = 0x0;
    *(uint8_t*)0x7fff00201693 = 0x0;
    *(uint8_t*)0x7fff00201692 = 0x0;
    *(uint8_t*)0x7fff00201691 = 0x0;
    *(uint128_t*)0x7fff00201690 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002016af = 0x0;
    *(uint8_t*)0x7fff002016ae = 0x0;
    *(uint8_t*)0x7fff002016ad = 0x0;
    *(uint8_t*)0x7fff002016ac = 0x0;
    *(uint8_t*)0x7fff002016ab = 0x0;
    *(uint8_t*)0x7fff002016aa = 0x0;
    *(uint8_t*)0x7fff002016a9 = 0x0;
    *(uint8_t*)0x7fff002016a8 = 0x0;
    *(uint8_t*)0x7fff002016a7 = 0x0;
    *(uint8_t*)0x7fff002016a6 = 0x0;
    *(uint8_t*)0x7fff002016a5 = 0x0;
    *(uint8_t*)0x7fff002016a4 = 0x0;
    *(uint8_t*)0x7fff002016a3 = 0x0;
    *(uint8_t*)0x7fff002016a2 = 0x0;
    *(uint8_t*)0x7fff002016a1 = 0x0;
    *(uint128_t*)0x7fff002016a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002016bf = 0x0;
    *(uint8_t*)0x7fff002016be = 0x0;
    *(uint8_t*)0x7fff002016bd = 0x0;
    *(uint8_t*)0x7fff002016bc = 0x0;
    *(uint8_t*)0x7fff002016bb = 0x0;
    *(uint8_t*)0x7fff002016ba = 0x0;
    *(uint8_t*)0x7fff002016b9 = 0x0;
    *(uint8_t*)0x7fff002016b8 = 0x0;
    *(uint8_t*)0x7fff002016b7 = 0x0;
    *(uint8_t*)0x7fff002016b6 = 0x0;
    *(uint8_t*)0x7fff002016b5 = 0x0;
    *(uint8_t*)0x7fff002016b4 = 0x0;
    *(uint8_t*)0x7fff002016b3 = 0x0;
    *(uint8_t*)0x7fff002016b2 = 0x0;
    *(uint8_t*)0x7fff002016b1 = 0x0;
    *(uint128_t*)0x7fff002016b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t438;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002016cf = 0x0;
    *(uint8_t*)0x7fff002016ce = 0x0;
    *(uint8_t*)0x7fff002016cd = 0x0;
    *(uint8_t*)0x7fff002016cc = 0x0;
    *(uint8_t*)0x7fff002016cb = 0x0;
    *(uint8_t*)0x7fff002016ca = 0x0;
    *(uint8_t*)0x7fff002016c9 = 0x0;
    *(uint8_t*)0x7fff002016c8 = 0x0;
    *(uint8_t*)0x7fff002016c7 = 0x0;
    *(uint8_t*)0x7fff002016c6 = 0x0;
    *(uint8_t*)0x7fff002016c5 = 0x0;
    *(uint8_t*)0x7fff002016c4 = 0x0;
    *(uint8_t*)0x7fff002016c3 = 0x0;
    *(uint8_t*)0x7fff002016c2 = 0x0;
    *(uint8_t*)0x7fff002016c1 = 0x0;
    *(uint128_t*)0x7fff002016c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002016df = 0x0;
    *(uint8_t*)0x7fff002016de = 0x0;
    *(uint8_t*)0x7fff002016dd = 0x0;
    *(uint8_t*)0x7fff002016dc = 0x0;
    *(uint8_t*)0x7fff002016db = 0x0;
    *(uint8_t*)0x7fff002016da = 0x0;
    *(uint8_t*)0x7fff002016d9 = 0x0;
    *(uint8_t*)0x7fff002016d8 = 0x0;
    *(uint8_t*)0x7fff002016d7 = 0x0;
    *(uint8_t*)0x7fff002016d6 = 0x0;
    *(uint8_t*)0x7fff002016d5 = 0x0;
    *(uint8_t*)0x7fff002016d4 = 0x0;
    *(uint8_t*)0x7fff002016d3 = 0x0;
    *(uint8_t*)0x7fff002016d2 = 0x0;
    *(uint8_t*)0x7fff002016d1 = 0x0;
    *(uint128_t*)0x7fff002016d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002016ef = 0x0;
    *(uint8_t*)0x7fff002016ee = 0x0;
    *(uint8_t*)0x7fff002016ed = 0x0;
    *(uint8_t*)0x7fff002016ec = 0x0;
    *(uint8_t*)0x7fff002016eb = 0x0;
    *(uint8_t*)0x7fff002016ea = 0x0;
    *(uint8_t*)0x7fff002016e9 = 0x0;
    *(uint8_t*)0x7fff002016e8 = 0x0;
    *(uint8_t*)0x7fff002016e7 = 0x0;
    *(uint8_t*)0x7fff002016e6 = 0x0;
    *(uint8_t*)0x7fff002016e5 = 0x0;
    *(uint8_t*)0x7fff002016e4 = 0x0;
    *(uint8_t*)0x7fff002016e3 = 0x0;
    *(uint8_t*)0x7fff002016e2 = 0x0;
    *(uint8_t*)0x7fff002016e1 = 0x0;
    *(uint128_t*)0x7fff002016e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002016ff = 0x0;
    *(uint8_t*)0x7fff002016fe = 0x0;
    *(uint8_t*)0x7fff002016fd = 0x0;
    *(uint8_t*)0x7fff002016fc = 0x0;
    *(uint8_t*)0x7fff002016fb = 0x0;
    *(uint8_t*)0x7fff002016fa = 0x0;
    *(uint8_t*)0x7fff002016f9 = 0x0;
    *(uint8_t*)0x7fff002016f8 = 0x0;
    *(uint8_t*)0x7fff002016f7 = 0x0;
    *(uint8_t*)0x7fff002016f6 = 0x0;
    *(uint8_t*)0x7fff002016f5 = 0x0;
    *(uint8_t*)0x7fff002016f4 = 0x0;
    *(uint8_t*)0x7fff002016f3 = 0x0;
    *(uint8_t*)0x7fff002016f2 = 0x0;
    *(uint8_t*)0x7fff002016f1 = 0x0;
    *(uint128_t*)0x7fff002016f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020170f = 0x0;
    *(uint8_t*)0x7fff0020170e = 0x0;
    *(uint8_t*)0x7fff0020170d = 0x0;
    *(uint8_t*)0x7fff0020170c = 0x0;
    *(uint8_t*)0x7fff0020170b = 0x0;
    *(uint8_t*)0x7fff0020170a = 0x0;
    *(uint8_t*)0x7fff00201709 = 0x0;
    *(uint8_t*)0x7fff00201708 = 0x0;
    *(uint8_t*)0x7fff00201707 = 0x0;
    *(uint8_t*)0x7fff00201706 = 0x0;
    *(uint8_t*)0x7fff00201705 = 0x0;
    *(uint8_t*)0x7fff00201704 = 0x0;
    *(uint8_t*)0x7fff00201703 = 0x0;
    *(uint8_t*)0x7fff00201702 = 0x0;
    *(uint8_t*)0x7fff00201701 = 0x0;
    *(uint128_t*)0x7fff00201700 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020171f = 0x0;
    *(uint8_t*)0x7fff0020171e = 0x0;
    *(uint8_t*)0x7fff0020171d = 0x0;
    *(uint8_t*)0x7fff0020171c = 0x0;
    *(uint8_t*)0x7fff0020171b = 0x0;
    *(uint8_t*)0x7fff0020171a = 0x0;
    *(uint8_t*)0x7fff00201719 = 0x0;
    *(uint8_t*)0x7fff00201718 = 0x0;
    *(uint8_t*)0x7fff00201717 = 0x0;
    *(uint8_t*)0x7fff00201716 = 0x0;
    *(uint8_t*)0x7fff00201715 = 0x0;
    *(uint8_t*)0x7fff00201714 = 0x0;
    *(uint8_t*)0x7fff00201713 = 0x0;
    *(uint8_t*)0x7fff00201712 = 0x0;
    *(uint8_t*)0x7fff00201711 = 0x0;
    *(uint128_t*)0x7fff00201710 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020172f = 0x0;
    *(uint8_t*)0x7fff0020172e = 0x0;
    *(uint8_t*)0x7fff0020172d = 0x0;
    *(uint8_t*)0x7fff0020172c = 0x0;
    *(uint8_t*)0x7fff0020172b = 0x0;
    *(uint8_t*)0x7fff0020172a = 0x0;
    *(uint8_t*)0x7fff00201729 = 0x0;
    *(uint8_t*)0x7fff00201728 = 0x0;
    *(uint8_t*)0x7fff00201727 = 0x0;
    *(uint8_t*)0x7fff00201726 = 0x0;
    *(uint8_t*)0x7fff00201725 = 0x0;
    *(uint8_t*)0x7fff00201724 = 0x0;
    *(uint8_t*)0x7fff00201723 = 0x0;
    *(uint8_t*)0x7fff00201722 = 0x0;
    *(uint8_t*)0x7fff00201721 = 0x0;
    *(uint128_t*)0x7fff00201720 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020173f = 0x0;
    *(uint8_t*)0x7fff0020173e = 0x0;
    *(uint8_t*)0x7fff0020173d = 0x0;
    *(uint8_t*)0x7fff0020173c = 0x0;
    *(uint8_t*)0x7fff0020173b = 0x0;
    *(uint8_t*)0x7fff0020173a = 0x0;
    *(uint8_t*)0x7fff00201739 = 0x0;
    *(uint8_t*)0x7fff00201738 = 0x0;
    *(uint8_t*)0x7fff00201737 = 0x0;
    *(uint8_t*)0x7fff00201736 = 0x0;
    *(uint8_t*)0x7fff00201735 = 0x0;
    *(uint8_t*)0x7fff00201734 = 0x0;
    *(uint8_t*)0x7fff00201733 = 0x0;
    *(uint8_t*)0x7fff00201732 = 0x0;
    *(uint8_t*)0x7fff00201731 = 0x0;
    *(uint128_t*)0x7fff00201730 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t440;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020174f = 0x0;
    *(uint8_t*)0x7fff0020174e = 0x0;
    *(uint8_t*)0x7fff0020174d = 0x0;
    *(uint8_t*)0x7fff0020174c = 0x0;
    *(uint8_t*)0x7fff0020174b = 0x0;
    *(uint8_t*)0x7fff0020174a = 0x0;
    *(uint8_t*)0x7fff00201749 = 0x0;
    *(uint8_t*)0x7fff00201748 = 0x0;
    *(uint8_t*)0x7fff00201747 = 0x0;
    *(uint8_t*)0x7fff00201746 = 0x0;
    *(uint8_t*)0x7fff00201745 = 0x0;
    *(uint8_t*)0x7fff00201744 = 0x0;
    *(uint8_t*)0x7fff00201743 = 0x0;
    *(uint8_t*)0x7fff00201742 = 0x0;
    *(uint8_t*)0x7fff00201741 = 0x0;
    *(uint128_t*)0x7fff00201740 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020175f = 0x0;
    *(uint8_t*)0x7fff0020175e = 0x0;
    *(uint8_t*)0x7fff0020175d = 0x0;
    *(uint8_t*)0x7fff0020175c = 0x0;
    *(uint8_t*)0x7fff0020175b = 0x0;
    *(uint8_t*)0x7fff0020175a = 0x0;
    *(uint8_t*)0x7fff00201759 = 0x0;
    *(uint8_t*)0x7fff00201758 = 0x0;
    *(uint8_t*)0x7fff00201757 = 0x0;
    *(uint8_t*)0x7fff00201756 = 0x0;
    *(uint8_t*)0x7fff00201755 = 0x0;
    *(uint8_t*)0x7fff00201754 = 0x0;
    *(uint8_t*)0x7fff00201753 = 0x0;
    *(uint8_t*)0x7fff00201752 = 0x0;
    *(uint8_t*)0x7fff00201751 = 0x0;
    *(uint128_t*)0x7fff00201750 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020176f = 0x0;
    *(uint8_t*)0x7fff0020176e = 0x0;
    *(uint8_t*)0x7fff0020176d = 0x0;
    *(uint8_t*)0x7fff0020176c = 0x0;
    *(uint8_t*)0x7fff0020176b = 0x0;
    *(uint8_t*)0x7fff0020176a = 0x0;
    *(uint8_t*)0x7fff00201769 = 0x0;
    *(uint8_t*)0x7fff00201768 = 0x0;
    *(uint8_t*)0x7fff00201767 = 0x0;
    *(uint8_t*)0x7fff00201766 = 0x0;
    *(uint8_t*)0x7fff00201765 = 0x0;
    *(uint8_t*)0x7fff00201764 = 0x0;
    *(uint8_t*)0x7fff00201763 = 0x0;
    *(uint8_t*)0x7fff00201762 = 0x0;
    *(uint8_t*)0x7fff00201761 = 0x0;
    *(uint128_t*)0x7fff00201760 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020177f = 0x0;
    *(uint8_t*)0x7fff0020177e = 0x0;
    *(uint8_t*)0x7fff0020177d = 0x0;
    *(uint8_t*)0x7fff0020177c = 0x0;
    *(uint8_t*)0x7fff0020177b = 0x0;
    *(uint8_t*)0x7fff0020177a = 0x0;
    *(uint8_t*)0x7fff00201779 = 0x0;
    *(uint8_t*)0x7fff00201778 = 0x0;
    *(uint8_t*)0x7fff00201777 = 0x0;
    *(uint8_t*)0x7fff00201776 = 0x0;
    *(uint8_t*)0x7fff00201775 = 0x0;
    *(uint8_t*)0x7fff00201774 = 0x0;
    *(uint8_t*)0x7fff00201773 = 0x0;
    *(uint8_t*)0x7fff00201772 = 0x0;
    *(uint8_t*)0x7fff00201771 = 0x0;
    *(uint128_t*)0x7fff00201770 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020178f = 0x0;
    *(uint8_t*)0x7fff0020178e = 0x0;
    *(uint8_t*)0x7fff0020178d = 0x0;
    *(uint8_t*)0x7fff0020178c = 0x0;
    *(uint8_t*)0x7fff0020178b = 0x0;
    *(uint8_t*)0x7fff0020178a = 0x0;
    *(uint8_t*)0x7fff00201789 = 0x0;
    *(uint8_t*)0x7fff00201788 = 0x0;
    *(uint8_t*)0x7fff00201787 = 0x0;
    *(uint8_t*)0x7fff00201786 = 0x0;
    *(uint8_t*)0x7fff00201785 = 0x0;
    *(uint8_t*)0x7fff00201784 = 0x0;
    *(uint8_t*)0x7fff00201783 = 0x0;
    *(uint8_t*)0x7fff00201782 = 0x0;
    *(uint8_t*)0x7fff00201781 = 0x0;
    *(uint128_t*)0x7fff00201780 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020179f = 0x0;
    *(uint8_t*)0x7fff0020179e = 0x0;
    *(uint8_t*)0x7fff0020179d = 0x0;
    *(uint8_t*)0x7fff0020179c = 0x0;
    *(uint8_t*)0x7fff0020179b = 0x0;
    *(uint8_t*)0x7fff0020179a = 0x0;
    *(uint8_t*)0x7fff00201799 = 0x0;
    *(uint8_t*)0x7fff00201798 = 0x0;
    *(uint8_t*)0x7fff00201797 = 0x0;
    *(uint8_t*)0x7fff00201796 = 0x0;
    *(uint8_t*)0x7fff00201795 = 0x0;
    *(uint8_t*)0x7fff00201794 = 0x0;
    *(uint8_t*)0x7fff00201793 = 0x0;
    *(uint8_t*)0x7fff00201792 = 0x0;
    *(uint8_t*)0x7fff00201791 = 0x0;
    *(uint128_t*)0x7fff00201790 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002017af = 0x0;
    *(uint8_t*)0x7fff002017ae = 0x0;
    *(uint8_t*)0x7fff002017ad = 0x0;
    *(uint8_t*)0x7fff002017ac = 0x0;
    *(uint8_t*)0x7fff002017ab = 0x0;
    *(uint8_t*)0x7fff002017aa = 0x0;
    *(uint8_t*)0x7fff002017a9 = 0x0;
    *(uint8_t*)0x7fff002017a8 = 0x0;
    *(uint8_t*)0x7fff002017a7 = 0x0;
    *(uint8_t*)0x7fff002017a6 = 0x0;
    *(uint8_t*)0x7fff002017a5 = 0x0;
    *(uint8_t*)0x7fff002017a4 = 0x0;
    *(uint8_t*)0x7fff002017a3 = 0x0;
    *(uint8_t*)0x7fff002017a2 = 0x0;
    *(uint8_t*)0x7fff002017a1 = 0x0;
    *(uint128_t*)0x7fff002017a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002017bf = 0x0;
    *(uint8_t*)0x7fff002017be = 0x0;
    *(uint8_t*)0x7fff002017bd = 0x0;
    *(uint8_t*)0x7fff002017bc = 0x0;
    *(uint8_t*)0x7fff002017bb = 0x0;
    *(uint8_t*)0x7fff002017ba = 0x0;
    *(uint8_t*)0x7fff002017b9 = 0x0;
    *(uint8_t*)0x7fff002017b8 = 0x0;
    *(uint8_t*)0x7fff002017b7 = 0x0;
    *(uint8_t*)0x7fff002017b6 = 0x0;
    *(uint8_t*)0x7fff002017b5 = 0x0;
    *(uint8_t*)0x7fff002017b4 = 0x0;
    *(uint8_t*)0x7fff002017b3 = 0x0;
    *(uint8_t*)0x7fff002017b2 = 0x0;
    *(uint8_t*)0x7fff002017b1 = 0x0;
    *(uint128_t*)0x7fff002017b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t442;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002017cf = 0x0;
    *(uint8_t*)0x7fff002017ce = 0x0;
    *(uint8_t*)0x7fff002017cd = 0x0;
    *(uint8_t*)0x7fff002017cc = 0x0;
    *(uint8_t*)0x7fff002017cb = 0x0;
    *(uint8_t*)0x7fff002017ca = 0x0;
    *(uint8_t*)0x7fff002017c9 = 0x0;
    *(uint8_t*)0x7fff002017c8 = 0x0;
    *(uint8_t*)0x7fff002017c7 = 0x0;
    *(uint8_t*)0x7fff002017c6 = 0x0;
    *(uint8_t*)0x7fff002017c5 = 0x0;
    *(uint8_t*)0x7fff002017c4 = 0x0;
    *(uint8_t*)0x7fff002017c3 = 0x0;
    *(uint8_t*)0x7fff002017c2 = 0x0;
    *(uint8_t*)0x7fff002017c1 = 0x0;
    *(uint128_t*)0x7fff002017c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002017df = 0x0;
    *(uint8_t*)0x7fff002017de = 0x0;
    *(uint8_t*)0x7fff002017dd = 0x0;
    *(uint8_t*)0x7fff002017dc = 0x0;
    *(uint8_t*)0x7fff002017db = 0x0;
    *(uint8_t*)0x7fff002017da = 0x0;
    *(uint8_t*)0x7fff002017d9 = 0x0;
    *(uint8_t*)0x7fff002017d8 = 0x0;
    *(uint8_t*)0x7fff002017d7 = 0x0;
    *(uint8_t*)0x7fff002017d6 = 0x0;
    *(uint8_t*)0x7fff002017d5 = 0x0;
    *(uint8_t*)0x7fff002017d4 = 0x0;
    *(uint8_t*)0x7fff002017d3 = 0x0;
    *(uint8_t*)0x7fff002017d2 = 0x0;
    *(uint8_t*)0x7fff002017d1 = 0x0;
    *(uint128_t*)0x7fff002017d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002017ef = 0x0;
    *(uint8_t*)0x7fff002017ee = 0x0;
    *(uint8_t*)0x7fff002017ed = 0x0;
    *(uint8_t*)0x7fff002017ec = 0x0;
    *(uint8_t*)0x7fff002017eb = 0x0;
    *(uint8_t*)0x7fff002017ea = 0x0;
    *(uint8_t*)0x7fff002017e9 = 0x0;
    *(uint8_t*)0x7fff002017e8 = 0x0;
    *(uint8_t*)0x7fff002017e7 = 0x0;
    *(uint8_t*)0x7fff002017e6 = 0x0;
    *(uint8_t*)0x7fff002017e5 = 0x0;
    *(uint8_t*)0x7fff002017e4 = 0x0;
    *(uint8_t*)0x7fff002017e3 = 0x0;
    *(uint8_t*)0x7fff002017e2 = 0x0;
    *(uint8_t*)0x7fff002017e1 = 0x0;
    *(uint128_t*)0x7fff002017e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002017ff = 0x0;
    *(uint8_t*)0x7fff002017fe = 0x0;
    *(uint8_t*)0x7fff002017fd = 0x0;
    *(uint8_t*)0x7fff002017fc = 0x0;
    *(uint8_t*)0x7fff002017fb = 0x0;
    *(uint8_t*)0x7fff002017fa = 0x0;
    *(uint8_t*)0x7fff002017f9 = 0x0;
    *(uint8_t*)0x7fff002017f8 = 0x0;
    *(uint8_t*)0x7fff002017f7 = 0x0;
    *(uint8_t*)0x7fff002017f6 = 0x0;
    *(uint8_t*)0x7fff002017f5 = 0x0;
    *(uint8_t*)0x7fff002017f4 = 0x0;
    *(uint8_t*)0x7fff002017f3 = 0x0;
    *(uint8_t*)0x7fff002017f2 = 0x0;
    *(uint8_t*)0x7fff002017f1 = 0x0;
    *(uint128_t*)0x7fff002017f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020180f = 0x0;
    *(uint8_t*)0x7fff0020180e = 0x0;
    *(uint8_t*)0x7fff0020180d = 0x0;
    *(uint8_t*)0x7fff0020180c = 0x0;
    *(uint8_t*)0x7fff0020180b = 0x0;
    *(uint8_t*)0x7fff0020180a = 0x0;
    *(uint8_t*)0x7fff00201809 = 0x0;
    *(uint8_t*)0x7fff00201808 = 0x0;
    *(uint8_t*)0x7fff00201807 = 0x0;
    *(uint8_t*)0x7fff00201806 = 0x0;
    *(uint8_t*)0x7fff00201805 = 0x0;
    *(uint8_t*)0x7fff00201804 = 0x0;
    *(uint8_t*)0x7fff00201803 = 0x0;
    *(uint8_t*)0x7fff00201802 = 0x0;
    *(uint8_t*)0x7fff00201801 = 0x0;
    *(uint128_t*)0x7fff00201800 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020181f = 0x0;
    *(uint8_t*)0x7fff0020181e = 0x0;
    *(uint8_t*)0x7fff0020181d = 0x0;
    *(uint8_t*)0x7fff0020181c = 0x0;
    *(uint8_t*)0x7fff0020181b = 0x0;
    *(uint8_t*)0x7fff0020181a = 0x0;
    *(uint8_t*)0x7fff00201819 = 0x0;
    *(uint8_t*)0x7fff00201818 = 0x0;
    *(uint8_t*)0x7fff00201817 = 0x0;
    *(uint8_t*)0x7fff00201816 = 0x0;
    *(uint8_t*)0x7fff00201815 = 0x0;
    *(uint8_t*)0x7fff00201814 = 0x0;
    *(uint8_t*)0x7fff00201813 = 0x0;
    *(uint8_t*)0x7fff00201812 = 0x0;
    *(uint8_t*)0x7fff00201811 = 0x0;
    *(uint128_t*)0x7fff00201810 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020182f = 0x0;
    *(uint8_t*)0x7fff0020182e = 0x0;
    *(uint8_t*)0x7fff0020182d = 0x0;
    *(uint8_t*)0x7fff0020182c = 0x0;
    *(uint8_t*)0x7fff0020182b = 0x0;
    *(uint8_t*)0x7fff0020182a = 0x0;
    *(uint8_t*)0x7fff00201829 = 0x0;
    *(uint8_t*)0x7fff00201828 = 0x0;
    *(uint8_t*)0x7fff00201827 = 0x0;
    *(uint8_t*)0x7fff00201826 = 0x0;
    *(uint8_t*)0x7fff00201825 = 0x0;
    *(uint8_t*)0x7fff00201824 = 0x0;
    *(uint8_t*)0x7fff00201823 = 0x0;
    *(uint8_t*)0x7fff00201822 = 0x0;
    *(uint8_t*)0x7fff00201821 = 0x0;
    *(uint128_t*)0x7fff00201820 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020183f = 0x0;
    *(uint8_t*)0x7fff0020183e = 0x0;
    *(uint8_t*)0x7fff0020183d = 0x0;
    *(uint8_t*)0x7fff0020183c = 0x0;
    *(uint8_t*)0x7fff0020183b = 0x0;
    *(uint8_t*)0x7fff0020183a = 0x0;
    *(uint8_t*)0x7fff00201839 = 0x0;
    *(uint8_t*)0x7fff00201838 = 0x0;
    *(uint8_t*)0x7fff00201837 = 0x0;
    *(uint8_t*)0x7fff00201836 = 0x0;
    *(uint8_t*)0x7fff00201835 = 0x0;
    *(uint8_t*)0x7fff00201834 = 0x0;
    *(uint8_t*)0x7fff00201833 = 0x0;
    *(uint8_t*)0x7fff00201832 = 0x0;
    *(uint8_t*)0x7fff00201831 = 0x0;
    *(uint128_t*)0x7fff00201830 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t444;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020184f = 0x0;
    *(uint8_t*)0x7fff0020184e = 0x0;
    *(uint8_t*)0x7fff0020184d = 0x0;
    *(uint8_t*)0x7fff0020184c = 0x0;
    *(uint8_t*)0x7fff0020184b = 0x0;
    *(uint8_t*)0x7fff0020184a = 0x0;
    *(uint8_t*)0x7fff00201849 = 0x0;
    *(uint8_t*)0x7fff00201848 = 0x0;
    *(uint8_t*)0x7fff00201847 = 0x0;
    *(uint8_t*)0x7fff00201846 = 0x0;
    *(uint8_t*)0x7fff00201845 = 0x0;
    *(uint8_t*)0x7fff00201844 = 0x0;
    *(uint8_t*)0x7fff00201843 = 0x0;
    *(uint8_t*)0x7fff00201842 = 0x0;
    *(uint8_t*)0x7fff00201841 = 0x0;
    *(uint128_t*)0x7fff00201840 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020185f = 0x0;
    *(uint8_t*)0x7fff0020185e = 0x0;
    *(uint8_t*)0x7fff0020185d = 0x0;
    *(uint8_t*)0x7fff0020185c = 0x0;
    *(uint8_t*)0x7fff0020185b = 0x0;
    *(uint8_t*)0x7fff0020185a = 0x0;
    *(uint8_t*)0x7fff00201859 = 0x0;
    *(uint8_t*)0x7fff00201858 = 0x0;
    *(uint8_t*)0x7fff00201857 = 0x0;
    *(uint8_t*)0x7fff00201856 = 0x0;
    *(uint8_t*)0x7fff00201855 = 0x0;
    *(uint8_t*)0x7fff00201854 = 0x0;
    *(uint8_t*)0x7fff00201853 = 0x0;
    *(uint8_t*)0x7fff00201852 = 0x0;
    *(uint8_t*)0x7fff00201851 = 0x0;
    *(uint128_t*)0x7fff00201850 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020186f = 0x0;
    *(uint8_t*)0x7fff0020186e = 0x0;
    *(uint8_t*)0x7fff0020186d = 0x0;
    *(uint8_t*)0x7fff0020186c = 0x0;
    *(uint8_t*)0x7fff0020186b = 0x0;
    *(uint8_t*)0x7fff0020186a = 0x0;
    *(uint8_t*)0x7fff00201869 = 0x0;
    *(uint8_t*)0x7fff00201868 = 0x0;
    *(uint8_t*)0x7fff00201867 = 0x0;
    *(uint8_t*)0x7fff00201866 = 0x0;
    *(uint8_t*)0x7fff00201865 = 0x0;
    *(uint8_t*)0x7fff00201864 = 0x0;
    *(uint8_t*)0x7fff00201863 = 0x0;
    *(uint8_t*)0x7fff00201862 = 0x0;
    *(uint8_t*)0x7fff00201861 = 0x0;
    *(uint128_t*)0x7fff00201860 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020187f = 0x0;
    *(uint8_t*)0x7fff0020187e = 0x0;
    *(uint8_t*)0x7fff0020187d = 0x0;
    *(uint8_t*)0x7fff0020187c = 0x0;
    *(uint8_t*)0x7fff0020187b = 0x0;
    *(uint8_t*)0x7fff0020187a = 0x0;
    *(uint8_t*)0x7fff00201879 = 0x0;
    *(uint8_t*)0x7fff00201878 = 0x0;
    *(uint8_t*)0x7fff00201877 = 0x0;
    *(uint8_t*)0x7fff00201876 = 0x0;
    *(uint8_t*)0x7fff00201875 = 0x0;
    *(uint8_t*)0x7fff00201874 = 0x0;
    *(uint8_t*)0x7fff00201873 = 0x0;
    *(uint8_t*)0x7fff00201872 = 0x0;
    *(uint8_t*)0x7fff00201871 = 0x0;
    *(uint128_t*)0x7fff00201870 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020188f = 0x0;
    *(uint8_t*)0x7fff0020188e = 0x0;
    *(uint8_t*)0x7fff0020188d = 0x0;
    *(uint8_t*)0x7fff0020188c = 0x0;
    *(uint8_t*)0x7fff0020188b = 0x0;
    *(uint8_t*)0x7fff0020188a = 0x0;
    *(uint8_t*)0x7fff00201889 = 0x0;
    *(uint8_t*)0x7fff00201888 = 0x0;
    *(uint8_t*)0x7fff00201887 = 0x0;
    *(uint8_t*)0x7fff00201886 = 0x0;
    *(uint8_t*)0x7fff00201885 = 0x0;
    *(uint8_t*)0x7fff00201884 = 0x0;
    *(uint8_t*)0x7fff00201883 = 0x0;
    *(uint8_t*)0x7fff00201882 = 0x0;
    *(uint8_t*)0x7fff00201881 = 0x0;
    *(uint128_t*)0x7fff00201880 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020189f = 0x0;
    *(uint8_t*)0x7fff0020189e = 0x0;
    *(uint8_t*)0x7fff0020189d = 0x0;
    *(uint8_t*)0x7fff0020189c = 0x0;
    *(uint8_t*)0x7fff0020189b = 0x0;
    *(uint8_t*)0x7fff0020189a = 0x0;
    *(uint8_t*)0x7fff00201899 = 0x0;
    *(uint8_t*)0x7fff00201898 = 0x0;
    *(uint8_t*)0x7fff00201897 = 0x0;
    *(uint8_t*)0x7fff00201896 = 0x0;
    *(uint8_t*)0x7fff00201895 = 0x0;
    *(uint8_t*)0x7fff00201894 = 0x0;
    *(uint8_t*)0x7fff00201893 = 0x0;
    *(uint8_t*)0x7fff00201892 = 0x0;
    *(uint8_t*)0x7fff00201891 = 0x0;
    *(uint128_t*)0x7fff00201890 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002018af = 0x0;
    *(uint8_t*)0x7fff002018ae = 0x0;
    *(uint8_t*)0x7fff002018ad = 0x0;
    *(uint8_t*)0x7fff002018ac = 0x0;
    *(uint8_t*)0x7fff002018ab = 0x0;
    *(uint8_t*)0x7fff002018aa = 0x0;
    *(uint8_t*)0x7fff002018a9 = 0x0;
    *(uint8_t*)0x7fff002018a8 = 0x0;
    *(uint8_t*)0x7fff002018a7 = 0x0;
    *(uint8_t*)0x7fff002018a6 = 0x0;
    *(uint8_t*)0x7fff002018a5 = 0x0;
    *(uint8_t*)0x7fff002018a4 = 0x0;
    *(uint8_t*)0x7fff002018a3 = 0x0;
    *(uint8_t*)0x7fff002018a2 = 0x0;
    *(uint8_t*)0x7fff002018a1 = 0x0;
    *(uint128_t*)0x7fff002018a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002018bf = 0x0;
    *(uint8_t*)0x7fff002018be = 0x0;
    *(uint8_t*)0x7fff002018bd = 0x0;
    *(uint8_t*)0x7fff002018bc = 0x0;
    *(uint8_t*)0x7fff002018bb = 0x0;
    *(uint8_t*)0x7fff002018ba = 0x0;
    *(uint8_t*)0x7fff002018b9 = 0x0;
    *(uint8_t*)0x7fff002018b8 = 0x0;
    *(uint8_t*)0x7fff002018b7 = 0x0;
    *(uint8_t*)0x7fff002018b6 = 0x0;
    *(uint8_t*)0x7fff002018b5 = 0x0;
    *(uint8_t*)0x7fff002018b4 = 0x0;
    *(uint8_t*)0x7fff002018b3 = 0x0;
    *(uint8_t*)0x7fff002018b2 = 0x0;
    *(uint8_t*)0x7fff002018b1 = 0x0;
    *(uint128_t*)0x7fff002018b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t446;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002018cf = 0x0;
    *(uint8_t*)0x7fff002018ce = 0x0;
    *(uint8_t*)0x7fff002018cd = 0x0;
    *(uint8_t*)0x7fff002018cc = 0x0;
    *(uint8_t*)0x7fff002018cb = 0x0;
    *(uint8_t*)0x7fff002018ca = 0x0;
    *(uint8_t*)0x7fff002018c9 = 0x0;
    *(uint8_t*)0x7fff002018c8 = 0x0;
    *(uint8_t*)0x7fff002018c7 = 0x0;
    *(uint8_t*)0x7fff002018c6 = 0x0;
    *(uint8_t*)0x7fff002018c5 = 0x0;
    *(uint8_t*)0x7fff002018c4 = 0x0;
    *(uint8_t*)0x7fff002018c3 = 0x0;
    *(uint8_t*)0x7fff002018c2 = 0x0;
    *(uint8_t*)0x7fff002018c1 = 0x0;
    *(uint128_t*)0x7fff002018c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002018df = 0x0;
    *(uint8_t*)0x7fff002018de = 0x0;
    *(uint8_t*)0x7fff002018dd = 0x0;
    *(uint8_t*)0x7fff002018dc = 0x0;
    *(uint8_t*)0x7fff002018db = 0x0;
    *(uint8_t*)0x7fff002018da = 0x0;
    *(uint8_t*)0x7fff002018d9 = 0x0;
    *(uint8_t*)0x7fff002018d8 = 0x0;
    *(uint8_t*)0x7fff002018d7 = 0x0;
    *(uint8_t*)0x7fff002018d6 = 0x0;
    *(uint8_t*)0x7fff002018d5 = 0x0;
    *(uint8_t*)0x7fff002018d4 = 0x0;
    *(uint8_t*)0x7fff002018d3 = 0x0;
    *(uint8_t*)0x7fff002018d2 = 0x0;
    *(uint8_t*)0x7fff002018d1 = 0x0;
    *(uint128_t*)0x7fff002018d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002018ef = 0x0;
    *(uint8_t*)0x7fff002018ee = 0x0;
    *(uint8_t*)0x7fff002018ed = 0x0;
    *(uint8_t*)0x7fff002018ec = 0x0;
    *(uint8_t*)0x7fff002018eb = 0x0;
    *(uint8_t*)0x7fff002018ea = 0x0;
    *(uint8_t*)0x7fff002018e9 = 0x0;
    *(uint8_t*)0x7fff002018e8 = 0x0;
    *(uint8_t*)0x7fff002018e7 = 0x0;
    *(uint8_t*)0x7fff002018e6 = 0x0;
    *(uint8_t*)0x7fff002018e5 = 0x0;
    *(uint8_t*)0x7fff002018e4 = 0x0;
    *(uint8_t*)0x7fff002018e3 = 0x0;
    *(uint8_t*)0x7fff002018e2 = 0x0;
    *(uint8_t*)0x7fff002018e1 = 0x0;
    *(uint128_t*)0x7fff002018e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002018ff = 0x0;
    *(uint8_t*)0x7fff002018fe = 0x0;
    *(uint8_t*)0x7fff002018fd = 0x0;
    *(uint8_t*)0x7fff002018fc = 0x0;
    *(uint8_t*)0x7fff002018fb = 0x0;
    *(uint8_t*)0x7fff002018fa = 0x0;
    *(uint8_t*)0x7fff002018f9 = 0x0;
    *(uint8_t*)0x7fff002018f8 = 0x0;
    *(uint8_t*)0x7fff002018f7 = 0x0;
    *(uint8_t*)0x7fff002018f6 = 0x0;
    *(uint8_t*)0x7fff002018f5 = 0x0;
    *(uint8_t*)0x7fff002018f4 = 0x0;
    *(uint8_t*)0x7fff002018f3 = 0x0;
    *(uint8_t*)0x7fff002018f2 = 0x0;
    *(uint8_t*)0x7fff002018f1 = 0x0;
    *(uint128_t*)0x7fff002018f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020190f = 0x0;
    *(uint8_t*)0x7fff0020190e = 0x0;
    *(uint8_t*)0x7fff0020190d = 0x0;
    *(uint8_t*)0x7fff0020190c = 0x0;
    *(uint8_t*)0x7fff0020190b = 0x0;
    *(uint8_t*)0x7fff0020190a = 0x0;
    *(uint8_t*)0x7fff00201909 = 0x0;
    *(uint8_t*)0x7fff00201908 = 0x0;
    *(uint8_t*)0x7fff00201907 = 0x0;
    *(uint8_t*)0x7fff00201906 = 0x0;
    *(uint8_t*)0x7fff00201905 = 0x0;
    *(uint8_t*)0x7fff00201904 = 0x0;
    *(uint8_t*)0x7fff00201903 = 0x0;
    *(uint8_t*)0x7fff00201902 = 0x0;
    *(uint8_t*)0x7fff00201901 = 0x0;
    *(uint128_t*)0x7fff00201900 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020191f = 0x0;
    *(uint8_t*)0x7fff0020191e = 0x0;
    *(uint8_t*)0x7fff0020191d = 0x0;
    *(uint8_t*)0x7fff0020191c = 0x0;
    *(uint8_t*)0x7fff0020191b = 0x0;
    *(uint8_t*)0x7fff0020191a = 0x0;
    *(uint8_t*)0x7fff00201919 = 0x0;
    *(uint8_t*)0x7fff00201918 = 0x0;
    *(uint8_t*)0x7fff00201917 = 0x0;
    *(uint8_t*)0x7fff00201916 = 0x0;
    *(uint8_t*)0x7fff00201915 = 0x0;
    *(uint8_t*)0x7fff00201914 = 0x0;
    *(uint8_t*)0x7fff00201913 = 0x0;
    *(uint8_t*)0x7fff00201912 = 0x0;
    *(uint8_t*)0x7fff00201911 = 0x0;
    *(uint128_t*)0x7fff00201910 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020192f = 0x0;
    *(uint8_t*)0x7fff0020192e = 0x0;
    *(uint8_t*)0x7fff0020192d = 0x0;
    *(uint8_t*)0x7fff0020192c = 0x0;
    *(uint8_t*)0x7fff0020192b = 0x0;
    *(uint8_t*)0x7fff0020192a = 0x0;
    *(uint8_t*)0x7fff00201929 = 0x0;
    *(uint8_t*)0x7fff00201928 = 0x0;
    *(uint8_t*)0x7fff00201927 = 0x0;
    *(uint8_t*)0x7fff00201926 = 0x0;
    *(uint8_t*)0x7fff00201925 = 0x0;
    *(uint8_t*)0x7fff00201924 = 0x0;
    *(uint8_t*)0x7fff00201923 = 0x0;
    *(uint8_t*)0x7fff00201922 = 0x0;
    *(uint8_t*)0x7fff00201921 = 0x0;
    *(uint128_t*)0x7fff00201920 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020193f = 0x0;
    *(uint8_t*)0x7fff0020193e = 0x0;
    *(uint8_t*)0x7fff0020193d = 0x0;
    *(uint8_t*)0x7fff0020193c = 0x0;
    *(uint8_t*)0x7fff0020193b = 0x0;
    *(uint8_t*)0x7fff0020193a = 0x0;
    *(uint8_t*)0x7fff00201939 = 0x0;
    *(uint8_t*)0x7fff00201938 = 0x0;
    *(uint8_t*)0x7fff00201937 = 0x0;
    *(uint8_t*)0x7fff00201936 = 0x0;
    *(uint8_t*)0x7fff00201935 = 0x0;
    *(uint8_t*)0x7fff00201934 = 0x0;
    *(uint8_t*)0x7fff00201933 = 0x0;
    *(uint8_t*)0x7fff00201932 = 0x0;
    *(uint8_t*)0x7fff00201931 = 0x0;
    *(uint128_t*)0x7fff00201930 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t448;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020194f = 0x0;
    *(uint8_t*)0x7fff0020194e = 0x0;
    *(uint8_t*)0x7fff0020194d = 0x0;
    *(uint8_t*)0x7fff0020194c = 0x0;
    *(uint8_t*)0x7fff0020194b = 0x0;
    *(uint8_t*)0x7fff0020194a = 0x0;
    *(uint8_t*)0x7fff00201949 = 0x0;
    *(uint8_t*)0x7fff00201948 = 0x0;
    *(uint8_t*)0x7fff00201947 = 0x0;
    *(uint8_t*)0x7fff00201946 = 0x0;
    *(uint8_t*)0x7fff00201945 = 0x0;
    *(uint8_t*)0x7fff00201944 = 0x0;
    *(uint8_t*)0x7fff00201943 = 0x0;
    *(uint8_t*)0x7fff00201942 = 0x0;
    *(uint8_t*)0x7fff00201941 = 0x0;
    *(uint128_t*)0x7fff00201940 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020195f = 0x0;
    *(uint8_t*)0x7fff0020195e = 0x0;
    *(uint8_t*)0x7fff0020195d = 0x0;
    *(uint8_t*)0x7fff0020195c = 0x0;
    *(uint8_t*)0x7fff0020195b = 0x0;
    *(uint8_t*)0x7fff0020195a = 0x0;
    *(uint8_t*)0x7fff00201959 = 0x0;
    *(uint8_t*)0x7fff00201958 = 0x0;
    *(uint8_t*)0x7fff00201957 = 0x0;
    *(uint8_t*)0x7fff00201956 = 0x0;
    *(uint8_t*)0x7fff00201955 = 0x0;
    *(uint8_t*)0x7fff00201954 = 0x0;
    *(uint8_t*)0x7fff00201953 = 0x0;
    *(uint8_t*)0x7fff00201952 = 0x0;
    *(uint8_t*)0x7fff00201951 = 0x0;
    *(uint128_t*)0x7fff00201950 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020196f = 0x0;
    *(uint8_t*)0x7fff0020196e = 0x0;
    *(uint8_t*)0x7fff0020196d = 0x0;
    *(uint8_t*)0x7fff0020196c = 0x0;
    *(uint8_t*)0x7fff0020196b = 0x0;
    *(uint8_t*)0x7fff0020196a = 0x0;
    *(uint8_t*)0x7fff00201969 = 0x0;
    *(uint8_t*)0x7fff00201968 = 0x0;
    *(uint8_t*)0x7fff00201967 = 0x0;
    *(uint8_t*)0x7fff00201966 = 0x0;
    *(uint8_t*)0x7fff00201965 = 0x0;
    *(uint8_t*)0x7fff00201964 = 0x0;
    *(uint8_t*)0x7fff00201963 = 0x0;
    *(uint8_t*)0x7fff00201962 = 0x0;
    *(uint8_t*)0x7fff00201961 = 0x0;
    *(uint128_t*)0x7fff00201960 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020197f = 0x0;
    *(uint8_t*)0x7fff0020197e = 0x0;
    *(uint8_t*)0x7fff0020197d = 0x0;
    *(uint8_t*)0x7fff0020197c = 0x0;
    *(uint8_t*)0x7fff0020197b = 0x0;
    *(uint8_t*)0x7fff0020197a = 0x0;
    *(uint8_t*)0x7fff00201979 = 0x0;
    *(uint8_t*)0x7fff00201978 = 0x0;
    *(uint8_t*)0x7fff00201977 = 0x0;
    *(uint8_t*)0x7fff00201976 = 0x0;
    *(uint8_t*)0x7fff00201975 = 0x0;
    *(uint8_t*)0x7fff00201974 = 0x0;
    *(uint8_t*)0x7fff00201973 = 0x0;
    *(uint8_t*)0x7fff00201972 = 0x0;
    *(uint8_t*)0x7fff00201971 = 0x0;
    *(uint128_t*)0x7fff00201970 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020198f = 0x0;
    *(uint8_t*)0x7fff0020198e = 0x0;
    *(uint8_t*)0x7fff0020198d = 0x0;
    *(uint8_t*)0x7fff0020198c = 0x0;
    *(uint8_t*)0x7fff0020198b = 0x0;
    *(uint8_t*)0x7fff0020198a = 0x0;
    *(uint8_t*)0x7fff00201989 = 0x0;
    *(uint8_t*)0x7fff00201988 = 0x0;
    *(uint8_t*)0x7fff00201987 = 0x0;
    *(uint8_t*)0x7fff00201986 = 0x0;
    *(uint8_t*)0x7fff00201985 = 0x0;
    *(uint8_t*)0x7fff00201984 = 0x0;
    *(uint8_t*)0x7fff00201983 = 0x0;
    *(uint8_t*)0x7fff00201982 = 0x0;
    *(uint8_t*)0x7fff00201981 = 0x0;
    *(uint128_t*)0x7fff00201980 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020199f = 0x0;
    *(uint8_t*)0x7fff0020199e = 0x0;
    *(uint8_t*)0x7fff0020199d = 0x0;
    *(uint8_t*)0x7fff0020199c = 0x0;
    *(uint8_t*)0x7fff0020199b = 0x0;
    *(uint8_t*)0x7fff0020199a = 0x0;
    *(uint8_t*)0x7fff00201999 = 0x0;
    *(uint8_t*)0x7fff00201998 = 0x0;
    *(uint8_t*)0x7fff00201997 = 0x0;
    *(uint8_t*)0x7fff00201996 = 0x0;
    *(uint8_t*)0x7fff00201995 = 0x0;
    *(uint8_t*)0x7fff00201994 = 0x0;
    *(uint8_t*)0x7fff00201993 = 0x0;
    *(uint8_t*)0x7fff00201992 = 0x0;
    *(uint8_t*)0x7fff00201991 = 0x0;
    *(uint128_t*)0x7fff00201990 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002019af = 0x0;
    *(uint8_t*)0x7fff002019ae = 0x0;
    *(uint8_t*)0x7fff002019ad = 0x0;
    *(uint8_t*)0x7fff002019ac = 0x0;
    *(uint8_t*)0x7fff002019ab = 0x0;
    *(uint8_t*)0x7fff002019aa = 0x0;
    *(uint8_t*)0x7fff002019a9 = 0x0;
    *(uint8_t*)0x7fff002019a8 = 0x0;
    *(uint8_t*)0x7fff002019a7 = 0x0;
    *(uint8_t*)0x7fff002019a6 = 0x0;
    *(uint8_t*)0x7fff002019a5 = 0x0;
    *(uint8_t*)0x7fff002019a4 = 0x0;
    *(uint8_t*)0x7fff002019a3 = 0x0;
    *(uint8_t*)0x7fff002019a2 = 0x0;
    *(uint8_t*)0x7fff002019a1 = 0x0;
    *(uint128_t*)0x7fff002019a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002019bf = 0x0;
    *(uint8_t*)0x7fff002019be = 0x0;
    *(uint8_t*)0x7fff002019bd = 0x0;
    *(uint8_t*)0x7fff002019bc = 0x0;
    *(uint8_t*)0x7fff002019bb = 0x0;
    *(uint8_t*)0x7fff002019ba = 0x0;
    *(uint8_t*)0x7fff002019b9 = 0x0;
    *(uint8_t*)0x7fff002019b8 = 0x0;
    *(uint8_t*)0x7fff002019b7 = 0x0;
    *(uint8_t*)0x7fff002019b6 = 0x0;
    *(uint8_t*)0x7fff002019b5 = 0x0;
    *(uint8_t*)0x7fff002019b4 = 0x0;
    *(uint8_t*)0x7fff002019b3 = 0x0;
    *(uint8_t*)0x7fff002019b2 = 0x0;
    *(uint8_t*)0x7fff002019b1 = 0x0;
    *(uint128_t*)0x7fff002019b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t450;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002019cf = 0x0;
    *(uint8_t*)0x7fff002019ce = 0x0;
    *(uint8_t*)0x7fff002019cd = 0x0;
    *(uint8_t*)0x7fff002019cc = 0x0;
    *(uint8_t*)0x7fff002019cb = 0x0;
    *(uint8_t*)0x7fff002019ca = 0x0;
    *(uint8_t*)0x7fff002019c9 = 0x0;
    *(uint8_t*)0x7fff002019c8 = 0x0;
    *(uint8_t*)0x7fff002019c7 = 0x0;
    *(uint8_t*)0x7fff002019c6 = 0x0;
    *(uint8_t*)0x7fff002019c5 = 0x0;
    *(uint8_t*)0x7fff002019c4 = 0x0;
    *(uint8_t*)0x7fff002019c3 = 0x0;
    *(uint8_t*)0x7fff002019c2 = 0x0;
    *(uint8_t*)0x7fff002019c1 = 0x0;
    *(uint128_t*)0x7fff002019c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002019df = 0x0;
    *(uint8_t*)0x7fff002019de = 0x0;
    *(uint8_t*)0x7fff002019dd = 0x0;
    *(uint8_t*)0x7fff002019dc = 0x0;
    *(uint8_t*)0x7fff002019db = 0x0;
    *(uint8_t*)0x7fff002019da = 0x0;
    *(uint8_t*)0x7fff002019d9 = 0x0;
    *(uint8_t*)0x7fff002019d8 = 0x0;
    *(uint8_t*)0x7fff002019d7 = 0x0;
    *(uint8_t*)0x7fff002019d6 = 0x0;
    *(uint8_t*)0x7fff002019d5 = 0x0;
    *(uint8_t*)0x7fff002019d4 = 0x0;
    *(uint8_t*)0x7fff002019d3 = 0x0;
    *(uint8_t*)0x7fff002019d2 = 0x0;
    *(uint8_t*)0x7fff002019d1 = 0x0;
    *(uint128_t*)0x7fff002019d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002019ef = 0x0;
    *(uint8_t*)0x7fff002019ee = 0x0;
    *(uint8_t*)0x7fff002019ed = 0x0;
    *(uint8_t*)0x7fff002019ec = 0x0;
    *(uint8_t*)0x7fff002019eb = 0x0;
    *(uint8_t*)0x7fff002019ea = 0x0;
    *(uint8_t*)0x7fff002019e9 = 0x0;
    *(uint8_t*)0x7fff002019e8 = 0x0;
    *(uint8_t*)0x7fff002019e7 = 0x0;
    *(uint8_t*)0x7fff002019e6 = 0x0;
    *(uint8_t*)0x7fff002019e5 = 0x0;
    *(uint8_t*)0x7fff002019e4 = 0x0;
    *(uint8_t*)0x7fff002019e3 = 0x0;
    *(uint8_t*)0x7fff002019e2 = 0x0;
    *(uint8_t*)0x7fff002019e1 = 0x0;
    *(uint128_t*)0x7fff002019e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002019ff = 0x0;
    *(uint8_t*)0x7fff002019fe = 0x0;
    *(uint8_t*)0x7fff002019fd = 0x0;
    *(uint8_t*)0x7fff002019fc = 0x0;
    *(uint8_t*)0x7fff002019fb = 0x0;
    *(uint8_t*)0x7fff002019fa = 0x0;
    *(uint8_t*)0x7fff002019f9 = 0x0;
    *(uint8_t*)0x7fff002019f8 = 0x0;
    *(uint8_t*)0x7fff002019f7 = 0x0;
    *(uint8_t*)0x7fff002019f6 = 0x0;
    *(uint8_t*)0x7fff002019f5 = 0x0;
    *(uint8_t*)0x7fff002019f4 = 0x0;
    *(uint8_t*)0x7fff002019f3 = 0x0;
    *(uint8_t*)0x7fff002019f2 = 0x0;
    *(uint8_t*)0x7fff002019f1 = 0x0;
    *(uint128_t*)0x7fff002019f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201a0f = 0x0;
    *(uint8_t*)0x7fff00201a0e = 0x0;
    *(uint8_t*)0x7fff00201a0d = 0x0;
    *(uint8_t*)0x7fff00201a0c = 0x0;
    *(uint8_t*)0x7fff00201a0b = 0x0;
    *(uint8_t*)0x7fff00201a0a = 0x0;
    *(uint8_t*)0x7fff00201a09 = 0x0;
    *(uint8_t*)0x7fff00201a08 = 0x0;
    *(uint8_t*)0x7fff00201a07 = 0x0;
    *(uint8_t*)0x7fff00201a06 = 0x0;
    *(uint8_t*)0x7fff00201a05 = 0x0;
    *(uint8_t*)0x7fff00201a04 = 0x0;
    *(uint8_t*)0x7fff00201a03 = 0x0;
    *(uint8_t*)0x7fff00201a02 = 0x0;
    *(uint8_t*)0x7fff00201a01 = 0x0;
    *(uint128_t*)0x7fff00201a00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201a1f = 0x0;
    *(uint8_t*)0x7fff00201a1e = 0x0;
    *(uint8_t*)0x7fff00201a1d = 0x0;
    *(uint8_t*)0x7fff00201a1c = 0x0;
    *(uint8_t*)0x7fff00201a1b = 0x0;
    *(uint8_t*)0x7fff00201a1a = 0x0;
    *(uint8_t*)0x7fff00201a19 = 0x0;
    *(uint8_t*)0x7fff00201a18 = 0x0;
    *(uint8_t*)0x7fff00201a17 = 0x0;
    *(uint8_t*)0x7fff00201a16 = 0x0;
    *(uint8_t*)0x7fff00201a15 = 0x0;
    *(uint8_t*)0x7fff00201a14 = 0x0;
    *(uint8_t*)0x7fff00201a13 = 0x0;
    *(uint8_t*)0x7fff00201a12 = 0x0;
    *(uint8_t*)0x7fff00201a11 = 0x0;
    *(uint128_t*)0x7fff00201a10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201a2f = 0x0;
    *(uint8_t*)0x7fff00201a2e = 0x0;
    *(uint8_t*)0x7fff00201a2d = 0x0;
    *(uint8_t*)0x7fff00201a2c = 0x0;
    *(uint8_t*)0x7fff00201a2b = 0x0;
    *(uint8_t*)0x7fff00201a2a = 0x0;
    *(uint8_t*)0x7fff00201a29 = 0x0;
    *(uint8_t*)0x7fff00201a28 = 0x0;
    *(uint8_t*)0x7fff00201a27 = 0x0;
    *(uint8_t*)0x7fff00201a26 = 0x0;
    *(uint8_t*)0x7fff00201a25 = 0x0;
    *(uint8_t*)0x7fff00201a24 = 0x0;
    *(uint8_t*)0x7fff00201a23 = 0x0;
    *(uint8_t*)0x7fff00201a22 = 0x0;
    *(uint8_t*)0x7fff00201a21 = 0x0;
    *(uint128_t*)0x7fff00201a20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201a3f = 0x0;
    *(uint8_t*)0x7fff00201a3e = 0x0;
    *(uint8_t*)0x7fff00201a3d = 0x0;
    *(uint8_t*)0x7fff00201a3c = 0x0;
    *(uint8_t*)0x7fff00201a3b = 0x0;
    *(uint8_t*)0x7fff00201a3a = 0x0;
    *(uint8_t*)0x7fff00201a39 = 0x0;
    *(uint8_t*)0x7fff00201a38 = 0x0;
    *(uint8_t*)0x7fff00201a37 = 0x0;
    *(uint8_t*)0x7fff00201a36 = 0x0;
    *(uint8_t*)0x7fff00201a35 = 0x0;
    *(uint8_t*)0x7fff00201a34 = 0x0;
    *(uint8_t*)0x7fff00201a33 = 0x0;
    *(uint8_t*)0x7fff00201a32 = 0x0;
    *(uint8_t*)0x7fff00201a31 = 0x0;
    *(uint128_t*)0x7fff00201a30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t452;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201a4f = 0x0;
    *(uint8_t*)0x7fff00201a4e = 0x0;
    *(uint8_t*)0x7fff00201a4d = 0x0;
    *(uint8_t*)0x7fff00201a4c = 0x0;
    *(uint8_t*)0x7fff00201a4b = 0x0;
    *(uint8_t*)0x7fff00201a4a = 0x0;
    *(uint8_t*)0x7fff00201a49 = 0x0;
    *(uint8_t*)0x7fff00201a48 = 0x0;
    *(uint8_t*)0x7fff00201a47 = 0x0;
    *(uint8_t*)0x7fff00201a46 = 0x0;
    *(uint8_t*)0x7fff00201a45 = 0x0;
    *(uint8_t*)0x7fff00201a44 = 0x0;
    *(uint8_t*)0x7fff00201a43 = 0x0;
    *(uint8_t*)0x7fff00201a42 = 0x0;
    *(uint8_t*)0x7fff00201a41 = 0x0;
    *(uint128_t*)0x7fff00201a40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201a5f = 0x0;
    *(uint8_t*)0x7fff00201a5e = 0x0;
    *(uint8_t*)0x7fff00201a5d = 0x0;
    *(uint8_t*)0x7fff00201a5c = 0x0;
    *(uint8_t*)0x7fff00201a5b = 0x0;
    *(uint8_t*)0x7fff00201a5a = 0x0;
    *(uint8_t*)0x7fff00201a59 = 0x0;
    *(uint8_t*)0x7fff00201a58 = 0x0;
    *(uint8_t*)0x7fff00201a57 = 0x0;
    *(uint8_t*)0x7fff00201a56 = 0x0;
    *(uint8_t*)0x7fff00201a55 = 0x0;
    *(uint8_t*)0x7fff00201a54 = 0x0;
    *(uint8_t*)0x7fff00201a53 = 0x0;
    *(uint8_t*)0x7fff00201a52 = 0x0;
    *(uint8_t*)0x7fff00201a51 = 0x0;
    *(uint128_t*)0x7fff00201a50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201a6f = 0x0;
    *(uint8_t*)0x7fff00201a6e = 0x0;
    *(uint8_t*)0x7fff00201a6d = 0x0;
    *(uint8_t*)0x7fff00201a6c = 0x0;
    *(uint8_t*)0x7fff00201a6b = 0x0;
    *(uint8_t*)0x7fff00201a6a = 0x0;
    *(uint8_t*)0x7fff00201a69 = 0x0;
    *(uint8_t*)0x7fff00201a68 = 0x0;
    *(uint8_t*)0x7fff00201a67 = 0x0;
    *(uint8_t*)0x7fff00201a66 = 0x0;
    *(uint8_t*)0x7fff00201a65 = 0x0;
    *(uint8_t*)0x7fff00201a64 = 0x0;
    *(uint8_t*)0x7fff00201a63 = 0x0;
    *(uint8_t*)0x7fff00201a62 = 0x0;
    *(uint8_t*)0x7fff00201a61 = 0x0;
    *(uint128_t*)0x7fff00201a60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201a7f = 0x0;
    *(uint8_t*)0x7fff00201a7e = 0x0;
    *(uint8_t*)0x7fff00201a7d = 0x0;
    *(uint8_t*)0x7fff00201a7c = 0x0;
    *(uint8_t*)0x7fff00201a7b = 0x0;
    *(uint8_t*)0x7fff00201a7a = 0x0;
    *(uint8_t*)0x7fff00201a79 = 0x0;
    *(uint8_t*)0x7fff00201a78 = 0x0;
    *(uint8_t*)0x7fff00201a77 = 0x0;
    *(uint8_t*)0x7fff00201a76 = 0x0;
    *(uint8_t*)0x7fff00201a75 = 0x0;
    *(uint8_t*)0x7fff00201a74 = 0x0;
    *(uint8_t*)0x7fff00201a73 = 0x0;
    *(uint8_t*)0x7fff00201a72 = 0x0;
    *(uint8_t*)0x7fff00201a71 = 0x0;
    *(uint128_t*)0x7fff00201a70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201a8f = 0x0;
    *(uint8_t*)0x7fff00201a8e = 0x0;
    *(uint8_t*)0x7fff00201a8d = 0x0;
    *(uint8_t*)0x7fff00201a8c = 0x0;
    *(uint8_t*)0x7fff00201a8b = 0x0;
    *(uint8_t*)0x7fff00201a8a = 0x0;
    *(uint8_t*)0x7fff00201a89 = 0x0;
    *(uint8_t*)0x7fff00201a88 = 0x0;
    *(uint8_t*)0x7fff00201a87 = 0x0;
    *(uint8_t*)0x7fff00201a86 = 0x0;
    *(uint8_t*)0x7fff00201a85 = 0x0;
    *(uint8_t*)0x7fff00201a84 = 0x0;
    *(uint8_t*)0x7fff00201a83 = 0x0;
    *(uint8_t*)0x7fff00201a82 = 0x0;
    *(uint8_t*)0x7fff00201a81 = 0x0;
    *(uint128_t*)0x7fff00201a80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201a9f = 0x0;
    *(uint8_t*)0x7fff00201a9e = 0x0;
    *(uint8_t*)0x7fff00201a9d = 0x0;
    *(uint8_t*)0x7fff00201a9c = 0x0;
    *(uint8_t*)0x7fff00201a9b = 0x0;
    *(uint8_t*)0x7fff00201a9a = 0x0;
    *(uint8_t*)0x7fff00201a99 = 0x0;
    *(uint8_t*)0x7fff00201a98 = 0x0;
    *(uint8_t*)0x7fff00201a97 = 0x0;
    *(uint8_t*)0x7fff00201a96 = 0x0;
    *(uint8_t*)0x7fff00201a95 = 0x0;
    *(uint8_t*)0x7fff00201a94 = 0x0;
    *(uint8_t*)0x7fff00201a93 = 0x0;
    *(uint8_t*)0x7fff00201a92 = 0x0;
    *(uint8_t*)0x7fff00201a91 = 0x0;
    *(uint128_t*)0x7fff00201a90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201aaf = 0x0;
    *(uint8_t*)0x7fff00201aae = 0x0;
    *(uint8_t*)0x7fff00201aad = 0x0;
    *(uint8_t*)0x7fff00201aac = 0x0;
    *(uint8_t*)0x7fff00201aab = 0x0;
    *(uint8_t*)0x7fff00201aaa = 0x0;
    *(uint8_t*)0x7fff00201aa9 = 0x0;
    *(uint8_t*)0x7fff00201aa8 = 0x0;
    *(uint8_t*)0x7fff00201aa7 = 0x0;
    *(uint8_t*)0x7fff00201aa6 = 0x0;
    *(uint8_t*)0x7fff00201aa5 = 0x0;
    *(uint8_t*)0x7fff00201aa4 = 0x0;
    *(uint8_t*)0x7fff00201aa3 = 0x0;
    *(uint8_t*)0x7fff00201aa2 = 0x0;
    *(uint8_t*)0x7fff00201aa1 = 0x0;
    *(uint128_t*)0x7fff00201aa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201abf = 0x0;
    *(uint8_t*)0x7fff00201abe = 0x0;
    *(uint8_t*)0x7fff00201abd = 0x0;
    *(uint8_t*)0x7fff00201abc = 0x0;
    *(uint8_t*)0x7fff00201abb = 0x0;
    *(uint8_t*)0x7fff00201aba = 0x0;
    *(uint8_t*)0x7fff00201ab9 = 0x0;
    *(uint8_t*)0x7fff00201ab8 = 0x0;
    *(uint8_t*)0x7fff00201ab7 = 0x0;
    *(uint8_t*)0x7fff00201ab6 = 0x0;
    *(uint8_t*)0x7fff00201ab5 = 0x0;
    *(uint8_t*)0x7fff00201ab4 = 0x0;
    *(uint8_t*)0x7fff00201ab3 = 0x0;
    *(uint8_t*)0x7fff00201ab2 = 0x0;
    *(uint8_t*)0x7fff00201ab1 = 0x0;
    *(uint128_t*)0x7fff00201ab0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t454;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201acf = 0x0;
    *(uint8_t*)0x7fff00201ace = 0x0;
    *(uint8_t*)0x7fff00201acd = 0x0;
    *(uint8_t*)0x7fff00201acc = 0x0;
    *(uint8_t*)0x7fff00201acb = 0x0;
    *(uint8_t*)0x7fff00201aca = 0x0;
    *(uint8_t*)0x7fff00201ac9 = 0x0;
    *(uint8_t*)0x7fff00201ac8 = 0x0;
    *(uint8_t*)0x7fff00201ac7 = 0x0;
    *(uint8_t*)0x7fff00201ac6 = 0x0;
    *(uint8_t*)0x7fff00201ac5 = 0x0;
    *(uint8_t*)0x7fff00201ac4 = 0x0;
    *(uint8_t*)0x7fff00201ac3 = 0x0;
    *(uint8_t*)0x7fff00201ac2 = 0x0;
    *(uint8_t*)0x7fff00201ac1 = 0x0;
    *(uint128_t*)0x7fff00201ac0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201adf = 0x0;
    *(uint8_t*)0x7fff00201ade = 0x0;
    *(uint8_t*)0x7fff00201add = 0x0;
    *(uint8_t*)0x7fff00201adc = 0x0;
    *(uint8_t*)0x7fff00201adb = 0x0;
    *(uint8_t*)0x7fff00201ada = 0x0;
    *(uint8_t*)0x7fff00201ad9 = 0x0;
    *(uint8_t*)0x7fff00201ad8 = 0x0;
    *(uint8_t*)0x7fff00201ad7 = 0x0;
    *(uint8_t*)0x7fff00201ad6 = 0x0;
    *(uint8_t*)0x7fff00201ad5 = 0x0;
    *(uint8_t*)0x7fff00201ad4 = 0x0;
    *(uint8_t*)0x7fff00201ad3 = 0x0;
    *(uint8_t*)0x7fff00201ad2 = 0x0;
    *(uint8_t*)0x7fff00201ad1 = 0x0;
    *(uint128_t*)0x7fff00201ad0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201aef = 0x0;
    *(uint8_t*)0x7fff00201aee = 0x0;
    *(uint8_t*)0x7fff00201aed = 0x0;
    *(uint8_t*)0x7fff00201aec = 0x0;
    *(uint8_t*)0x7fff00201aeb = 0x0;
    *(uint8_t*)0x7fff00201aea = 0x0;
    *(uint8_t*)0x7fff00201ae9 = 0x0;
    *(uint8_t*)0x7fff00201ae8 = 0x0;
    *(uint8_t*)0x7fff00201ae7 = 0x0;
    *(uint8_t*)0x7fff00201ae6 = 0x0;
    *(uint8_t*)0x7fff00201ae5 = 0x0;
    *(uint8_t*)0x7fff00201ae4 = 0x0;
    *(uint8_t*)0x7fff00201ae3 = 0x0;
    *(uint8_t*)0x7fff00201ae2 = 0x0;
    *(uint8_t*)0x7fff00201ae1 = 0x0;
    *(uint128_t*)0x7fff00201ae0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201aff = 0x0;
    *(uint8_t*)0x7fff00201afe = 0x0;
    *(uint8_t*)0x7fff00201afd = 0x0;
    *(uint8_t*)0x7fff00201afc = 0x0;
    *(uint8_t*)0x7fff00201afb = 0x0;
    *(uint8_t*)0x7fff00201afa = 0x0;
    *(uint8_t*)0x7fff00201af9 = 0x0;
    *(uint8_t*)0x7fff00201af8 = 0x0;
    *(uint8_t*)0x7fff00201af7 = 0x0;
    *(uint8_t*)0x7fff00201af6 = 0x0;
    *(uint8_t*)0x7fff00201af5 = 0x0;
    *(uint8_t*)0x7fff00201af4 = 0x0;
    *(uint8_t*)0x7fff00201af3 = 0x0;
    *(uint8_t*)0x7fff00201af2 = 0x0;
    *(uint8_t*)0x7fff00201af1 = 0x0;
    *(uint128_t*)0x7fff00201af0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201b0f = 0x0;
    *(uint8_t*)0x7fff00201b0e = 0x0;
    *(uint8_t*)0x7fff00201b0d = 0x0;
    *(uint8_t*)0x7fff00201b0c = 0x0;
    *(uint8_t*)0x7fff00201b0b = 0x0;
    *(uint8_t*)0x7fff00201b0a = 0x0;
    *(uint8_t*)0x7fff00201b09 = 0x0;
    *(uint8_t*)0x7fff00201b08 = 0x0;
    *(uint8_t*)0x7fff00201b07 = 0x0;
    *(uint8_t*)0x7fff00201b06 = 0x0;
    *(uint8_t*)0x7fff00201b05 = 0x0;
    *(uint8_t*)0x7fff00201b04 = 0x0;
    *(uint8_t*)0x7fff00201b03 = 0x0;
    *(uint8_t*)0x7fff00201b02 = 0x0;
    *(uint8_t*)0x7fff00201b01 = 0x0;
    *(uint128_t*)0x7fff00201b00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201b1f = 0x0;
    *(uint8_t*)0x7fff00201b1e = 0x0;
    *(uint8_t*)0x7fff00201b1d = 0x0;
    *(uint8_t*)0x7fff00201b1c = 0x0;
    *(uint8_t*)0x7fff00201b1b = 0x0;
    *(uint8_t*)0x7fff00201b1a = 0x0;
    *(uint8_t*)0x7fff00201b19 = 0x0;
    *(uint8_t*)0x7fff00201b18 = 0x0;
    *(uint8_t*)0x7fff00201b17 = 0x0;
    *(uint8_t*)0x7fff00201b16 = 0x0;
    *(uint8_t*)0x7fff00201b15 = 0x0;
    *(uint8_t*)0x7fff00201b14 = 0x0;
    *(uint8_t*)0x7fff00201b13 = 0x0;
    *(uint8_t*)0x7fff00201b12 = 0x0;
    *(uint8_t*)0x7fff00201b11 = 0x0;
    *(uint128_t*)0x7fff00201b10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201b2f = 0x0;
    *(uint8_t*)0x7fff00201b2e = 0x0;
    *(uint8_t*)0x7fff00201b2d = 0x0;
    *(uint8_t*)0x7fff00201b2c = 0x0;
    *(uint8_t*)0x7fff00201b2b = 0x0;
    *(uint8_t*)0x7fff00201b2a = 0x0;
    *(uint8_t*)0x7fff00201b29 = 0x0;
    *(uint8_t*)0x7fff00201b28 = 0x0;
    *(uint8_t*)0x7fff00201b27 = 0x0;
    *(uint8_t*)0x7fff00201b26 = 0x0;
    *(uint8_t*)0x7fff00201b25 = 0x0;
    *(uint8_t*)0x7fff00201b24 = 0x0;
    *(uint8_t*)0x7fff00201b23 = 0x0;
    *(uint8_t*)0x7fff00201b22 = 0x0;
    *(uint8_t*)0x7fff00201b21 = 0x0;
    *(uint128_t*)0x7fff00201b20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201b3f = 0x0;
    *(uint8_t*)0x7fff00201b3e = 0x0;
    *(uint8_t*)0x7fff00201b3d = 0x0;
    *(uint8_t*)0x7fff00201b3c = 0x0;
    *(uint8_t*)0x7fff00201b3b = 0x0;
    *(uint8_t*)0x7fff00201b3a = 0x0;
    *(uint8_t*)0x7fff00201b39 = 0x0;
    *(uint8_t*)0x7fff00201b38 = 0x0;
    *(uint8_t*)0x7fff00201b37 = 0x0;
    *(uint8_t*)0x7fff00201b36 = 0x0;
    *(uint8_t*)0x7fff00201b35 = 0x0;
    *(uint8_t*)0x7fff00201b34 = 0x0;
    *(uint8_t*)0x7fff00201b33 = 0x0;
    *(uint8_t*)0x7fff00201b32 = 0x0;
    *(uint8_t*)0x7fff00201b31 = 0x0;
    *(uint128_t*)0x7fff00201b30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t456;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201b4f = 0x0;
    *(uint8_t*)0x7fff00201b4e = 0x0;
    *(uint8_t*)0x7fff00201b4d = 0x0;
    *(uint8_t*)0x7fff00201b4c = 0x0;
    *(uint8_t*)0x7fff00201b4b = 0x0;
    *(uint8_t*)0x7fff00201b4a = 0x0;
    *(uint8_t*)0x7fff00201b49 = 0x0;
    *(uint8_t*)0x7fff00201b48 = 0x0;
    *(uint8_t*)0x7fff00201b47 = 0x0;
    *(uint8_t*)0x7fff00201b46 = 0x0;
    *(uint8_t*)0x7fff00201b45 = 0x0;
    *(uint8_t*)0x7fff00201b44 = 0x0;
    *(uint8_t*)0x7fff00201b43 = 0x0;
    *(uint8_t*)0x7fff00201b42 = 0x0;
    *(uint8_t*)0x7fff00201b41 = 0x0;
    *(uint128_t*)0x7fff00201b40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201b5f = 0x0;
    *(uint8_t*)0x7fff00201b5e = 0x0;
    *(uint8_t*)0x7fff00201b5d = 0x0;
    *(uint8_t*)0x7fff00201b5c = 0x0;
    *(uint8_t*)0x7fff00201b5b = 0x0;
    *(uint8_t*)0x7fff00201b5a = 0x0;
    *(uint8_t*)0x7fff00201b59 = 0x0;
    *(uint8_t*)0x7fff00201b58 = 0x0;
    *(uint8_t*)0x7fff00201b57 = 0x0;
    *(uint8_t*)0x7fff00201b56 = 0x0;
    *(uint8_t*)0x7fff00201b55 = 0x0;
    *(uint8_t*)0x7fff00201b54 = 0x0;
    *(uint8_t*)0x7fff00201b53 = 0x0;
    *(uint8_t*)0x7fff00201b52 = 0x0;
    *(uint8_t*)0x7fff00201b51 = 0x0;
    *(uint128_t*)0x7fff00201b50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201b6f = 0x0;
    *(uint8_t*)0x7fff00201b6e = 0x0;
    *(uint8_t*)0x7fff00201b6d = 0x0;
    *(uint8_t*)0x7fff00201b6c = 0x0;
    *(uint8_t*)0x7fff00201b6b = 0x0;
    *(uint8_t*)0x7fff00201b6a = 0x0;
    *(uint8_t*)0x7fff00201b69 = 0x0;
    *(uint8_t*)0x7fff00201b68 = 0x0;
    *(uint8_t*)0x7fff00201b67 = 0x0;
    *(uint8_t*)0x7fff00201b66 = 0x0;
    *(uint8_t*)0x7fff00201b65 = 0x0;
    *(uint8_t*)0x7fff00201b64 = 0x0;
    *(uint8_t*)0x7fff00201b63 = 0x0;
    *(uint8_t*)0x7fff00201b62 = 0x0;
    *(uint8_t*)0x7fff00201b61 = 0x0;
    *(uint128_t*)0x7fff00201b60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201b7f = 0x0;
    *(uint8_t*)0x7fff00201b7e = 0x0;
    *(uint8_t*)0x7fff00201b7d = 0x0;
    *(uint8_t*)0x7fff00201b7c = 0x0;
    *(uint8_t*)0x7fff00201b7b = 0x0;
    *(uint8_t*)0x7fff00201b7a = 0x0;
    *(uint8_t*)0x7fff00201b79 = 0x0;
    *(uint8_t*)0x7fff00201b78 = 0x0;
    *(uint8_t*)0x7fff00201b77 = 0x0;
    *(uint8_t*)0x7fff00201b76 = 0x0;
    *(uint8_t*)0x7fff00201b75 = 0x0;
    *(uint8_t*)0x7fff00201b74 = 0x0;
    *(uint8_t*)0x7fff00201b73 = 0x0;
    *(uint8_t*)0x7fff00201b72 = 0x0;
    *(uint8_t*)0x7fff00201b71 = 0x0;
    *(uint128_t*)0x7fff00201b70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201b8f = 0x0;
    *(uint8_t*)0x7fff00201b8e = 0x0;
    *(uint8_t*)0x7fff00201b8d = 0x0;
    *(uint8_t*)0x7fff00201b8c = 0x0;
    *(uint8_t*)0x7fff00201b8b = 0x0;
    *(uint8_t*)0x7fff00201b8a = 0x0;
    *(uint8_t*)0x7fff00201b89 = 0x0;
    *(uint8_t*)0x7fff00201b88 = 0x0;
    *(uint8_t*)0x7fff00201b87 = 0x0;
    *(uint8_t*)0x7fff00201b86 = 0x0;
    *(uint8_t*)0x7fff00201b85 = 0x0;
    *(uint8_t*)0x7fff00201b84 = 0x0;
    *(uint8_t*)0x7fff00201b83 = 0x0;
    *(uint8_t*)0x7fff00201b82 = 0x0;
    *(uint8_t*)0x7fff00201b81 = 0x0;
    *(uint128_t*)0x7fff00201b80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201b9f = 0x0;
    *(uint8_t*)0x7fff00201b9e = 0x0;
    *(uint8_t*)0x7fff00201b9d = 0x0;
    *(uint8_t*)0x7fff00201b9c = 0x0;
    *(uint8_t*)0x7fff00201b9b = 0x0;
    *(uint8_t*)0x7fff00201b9a = 0x0;
    *(uint8_t*)0x7fff00201b99 = 0x0;
    *(uint8_t*)0x7fff00201b98 = 0x0;
    *(uint8_t*)0x7fff00201b97 = 0x0;
    *(uint8_t*)0x7fff00201b96 = 0x0;
    *(uint8_t*)0x7fff00201b95 = 0x0;
    *(uint8_t*)0x7fff00201b94 = 0x0;
    *(uint8_t*)0x7fff00201b93 = 0x0;
    *(uint8_t*)0x7fff00201b92 = 0x0;
    *(uint8_t*)0x7fff00201b91 = 0x0;
    *(uint128_t*)0x7fff00201b90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201baf = 0x0;
    *(uint8_t*)0x7fff00201bae = 0x0;
    *(uint8_t*)0x7fff00201bad = 0x0;
    *(uint8_t*)0x7fff00201bac = 0x0;
    *(uint8_t*)0x7fff00201bab = 0x0;
    *(uint8_t*)0x7fff00201baa = 0x0;
    *(uint8_t*)0x7fff00201ba9 = 0x0;
    *(uint8_t*)0x7fff00201ba8 = 0x0;
    *(uint8_t*)0x7fff00201ba7 = 0x0;
    *(uint8_t*)0x7fff00201ba6 = 0x0;
    *(uint8_t*)0x7fff00201ba5 = 0x0;
    *(uint8_t*)0x7fff00201ba4 = 0x0;
    *(uint8_t*)0x7fff00201ba3 = 0x0;
    *(uint8_t*)0x7fff00201ba2 = 0x0;
    *(uint8_t*)0x7fff00201ba1 = 0x0;
    *(uint128_t*)0x7fff00201ba0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201bbf = 0x0;
    *(uint8_t*)0x7fff00201bbe = 0x0;
    *(uint8_t*)0x7fff00201bbd = 0x0;
    *(uint8_t*)0x7fff00201bbc = 0x0;
    *(uint8_t*)0x7fff00201bbb = 0x0;
    *(uint8_t*)0x7fff00201bba = 0x0;
    *(uint8_t*)0x7fff00201bb9 = 0x0;
    *(uint8_t*)0x7fff00201bb8 = 0x0;
    *(uint8_t*)0x7fff00201bb7 = 0x0;
    *(uint8_t*)0x7fff00201bb6 = 0x0;
    *(uint8_t*)0x7fff00201bb5 = 0x0;
    *(uint8_t*)0x7fff00201bb4 = 0x0;
    *(uint8_t*)0x7fff00201bb3 = 0x0;
    *(uint8_t*)0x7fff00201bb2 = 0x0;
    *(uint8_t*)0x7fff00201bb1 = 0x0;
    *(uint128_t*)0x7fff00201bb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t458;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201bcf = 0x0;
    *(uint8_t*)0x7fff00201bce = 0x0;
    *(uint8_t*)0x7fff00201bcd = 0x0;
    *(uint8_t*)0x7fff00201bcc = 0x0;
    *(uint8_t*)0x7fff00201bcb = 0x0;
    *(uint8_t*)0x7fff00201bca = 0x0;
    *(uint8_t*)0x7fff00201bc9 = 0x0;
    *(uint8_t*)0x7fff00201bc8 = 0x0;
    *(uint8_t*)0x7fff00201bc7 = 0x0;
    *(uint8_t*)0x7fff00201bc6 = 0x0;
    *(uint8_t*)0x7fff00201bc5 = 0x0;
    *(uint8_t*)0x7fff00201bc4 = 0x0;
    *(uint8_t*)0x7fff00201bc3 = 0x0;
    *(uint8_t*)0x7fff00201bc2 = 0x0;
    *(uint8_t*)0x7fff00201bc1 = 0x0;
    *(uint128_t*)0x7fff00201bc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201bdf = 0x0;
    *(uint8_t*)0x7fff00201bde = 0x0;
    *(uint8_t*)0x7fff00201bdd = 0x0;
    *(uint8_t*)0x7fff00201bdc = 0x0;
    *(uint8_t*)0x7fff00201bdb = 0x0;
    *(uint8_t*)0x7fff00201bda = 0x0;
    *(uint8_t*)0x7fff00201bd9 = 0x0;
    *(uint8_t*)0x7fff00201bd8 = 0x0;
    *(uint8_t*)0x7fff00201bd7 = 0x0;
    *(uint8_t*)0x7fff00201bd6 = 0x0;
    *(uint8_t*)0x7fff00201bd5 = 0x0;
    *(uint8_t*)0x7fff00201bd4 = 0x0;
    *(uint8_t*)0x7fff00201bd3 = 0x0;
    *(uint8_t*)0x7fff00201bd2 = 0x0;
    *(uint8_t*)0x7fff00201bd1 = 0x0;
    *(uint128_t*)0x7fff00201bd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201bef = 0x0;
    *(uint8_t*)0x7fff00201bee = 0x0;
    *(uint8_t*)0x7fff00201bed = 0x0;
    *(uint8_t*)0x7fff00201bec = 0x0;
    *(uint8_t*)0x7fff00201beb = 0x0;
    *(uint8_t*)0x7fff00201bea = 0x0;
    *(uint8_t*)0x7fff00201be9 = 0x0;
    *(uint8_t*)0x7fff00201be8 = 0x0;
    *(uint8_t*)0x7fff00201be7 = 0x0;
    *(uint8_t*)0x7fff00201be6 = 0x0;
    *(uint8_t*)0x7fff00201be5 = 0x0;
    *(uint8_t*)0x7fff00201be4 = 0x0;
    *(uint8_t*)0x7fff00201be3 = 0x0;
    *(uint8_t*)0x7fff00201be2 = 0x0;
    *(uint8_t*)0x7fff00201be1 = 0x0;
    *(uint128_t*)0x7fff00201be0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201bff = 0x0;
    *(uint8_t*)0x7fff00201bfe = 0x0;
    *(uint8_t*)0x7fff00201bfd = 0x0;
    *(uint8_t*)0x7fff00201bfc = 0x0;
    *(uint8_t*)0x7fff00201bfb = 0x0;
    *(uint8_t*)0x7fff00201bfa = 0x0;
    *(uint8_t*)0x7fff00201bf9 = 0x0;
    *(uint8_t*)0x7fff00201bf8 = 0x0;
    *(uint8_t*)0x7fff00201bf7 = 0x0;
    *(uint8_t*)0x7fff00201bf6 = 0x0;
    *(uint8_t*)0x7fff00201bf5 = 0x0;
    *(uint8_t*)0x7fff00201bf4 = 0x0;
    *(uint8_t*)0x7fff00201bf3 = 0x0;
    *(uint8_t*)0x7fff00201bf2 = 0x0;
    *(uint8_t*)0x7fff00201bf1 = 0x0;
    *(uint128_t*)0x7fff00201bf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201c0f = 0x0;
    *(uint8_t*)0x7fff00201c0e = 0x0;
    *(uint8_t*)0x7fff00201c0d = 0x0;
    *(uint8_t*)0x7fff00201c0c = 0x0;
    *(uint8_t*)0x7fff00201c0b = 0x0;
    *(uint8_t*)0x7fff00201c0a = 0x0;
    *(uint8_t*)0x7fff00201c09 = 0x0;
    *(uint8_t*)0x7fff00201c08 = 0x0;
    *(uint8_t*)0x7fff00201c07 = 0x0;
    *(uint8_t*)0x7fff00201c06 = 0x0;
    *(uint8_t*)0x7fff00201c05 = 0x0;
    *(uint8_t*)0x7fff00201c04 = 0x0;
    *(uint8_t*)0x7fff00201c03 = 0x0;
    *(uint8_t*)0x7fff00201c02 = 0x0;
    *(uint8_t*)0x7fff00201c01 = 0x0;
    *(uint128_t*)0x7fff00201c00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201c1f = 0x0;
    *(uint8_t*)0x7fff00201c1e = 0x0;
    *(uint8_t*)0x7fff00201c1d = 0x0;
    *(uint8_t*)0x7fff00201c1c = 0x0;
    *(uint8_t*)0x7fff00201c1b = 0x0;
    *(uint8_t*)0x7fff00201c1a = 0x0;
    *(uint8_t*)0x7fff00201c19 = 0x0;
    *(uint8_t*)0x7fff00201c18 = 0x0;
    *(uint8_t*)0x7fff00201c17 = 0x0;
    *(uint8_t*)0x7fff00201c16 = 0x0;
    *(uint8_t*)0x7fff00201c15 = 0x0;
    *(uint8_t*)0x7fff00201c14 = 0x0;
    *(uint8_t*)0x7fff00201c13 = 0x0;
    *(uint8_t*)0x7fff00201c12 = 0x0;
    *(uint8_t*)0x7fff00201c11 = 0x0;
    *(uint128_t*)0x7fff00201c10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201c2f = 0x0;
    *(uint8_t*)0x7fff00201c2e = 0x0;
    *(uint8_t*)0x7fff00201c2d = 0x0;
    *(uint8_t*)0x7fff00201c2c = 0x0;
    *(uint8_t*)0x7fff00201c2b = 0x0;
    *(uint8_t*)0x7fff00201c2a = 0x0;
    *(uint8_t*)0x7fff00201c29 = 0x0;
    *(uint8_t*)0x7fff00201c28 = 0x0;
    *(uint8_t*)0x7fff00201c27 = 0x0;
    *(uint8_t*)0x7fff00201c26 = 0x0;
    *(uint8_t*)0x7fff00201c25 = 0x0;
    *(uint8_t*)0x7fff00201c24 = 0x0;
    *(uint8_t*)0x7fff00201c23 = 0x0;
    *(uint8_t*)0x7fff00201c22 = 0x0;
    *(uint8_t*)0x7fff00201c21 = 0x0;
    *(uint128_t*)0x7fff00201c20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201c3f = 0x0;
    *(uint8_t*)0x7fff00201c3e = 0x0;
    *(uint8_t*)0x7fff00201c3d = 0x0;
    *(uint8_t*)0x7fff00201c3c = 0x0;
    *(uint8_t*)0x7fff00201c3b = 0x0;
    *(uint8_t*)0x7fff00201c3a = 0x0;
    *(uint8_t*)0x7fff00201c39 = 0x0;
    *(uint8_t*)0x7fff00201c38 = 0x0;
    *(uint8_t*)0x7fff00201c37 = 0x0;
    *(uint8_t*)0x7fff00201c36 = 0x0;
    *(uint8_t*)0x7fff00201c35 = 0x0;
    *(uint8_t*)0x7fff00201c34 = 0x0;
    *(uint8_t*)0x7fff00201c33 = 0x0;
    *(uint8_t*)0x7fff00201c32 = 0x0;
    *(uint8_t*)0x7fff00201c31 = 0x0;
    *(uint128_t*)0x7fff00201c30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t460;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201c4f = 0x0;
    *(uint8_t*)0x7fff00201c4e = 0x0;
    *(uint8_t*)0x7fff00201c4d = 0x0;
    *(uint8_t*)0x7fff00201c4c = 0x0;
    *(uint8_t*)0x7fff00201c4b = 0x0;
    *(uint8_t*)0x7fff00201c4a = 0x0;
    *(uint8_t*)0x7fff00201c49 = 0x0;
    *(uint8_t*)0x7fff00201c48 = 0x0;
    *(uint8_t*)0x7fff00201c47 = 0x0;
    *(uint8_t*)0x7fff00201c46 = 0x0;
    *(uint8_t*)0x7fff00201c45 = 0x0;
    *(uint8_t*)0x7fff00201c44 = 0x0;
    *(uint8_t*)0x7fff00201c43 = 0x0;
    *(uint8_t*)0x7fff00201c42 = 0x0;
    *(uint8_t*)0x7fff00201c41 = 0x0;
    *(uint128_t*)0x7fff00201c40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201c5f = 0x0;
    *(uint8_t*)0x7fff00201c5e = 0x0;
    *(uint8_t*)0x7fff00201c5d = 0x0;
    *(uint8_t*)0x7fff00201c5c = 0x0;
    *(uint8_t*)0x7fff00201c5b = 0x0;
    *(uint8_t*)0x7fff00201c5a = 0x0;
    *(uint8_t*)0x7fff00201c59 = 0x0;
    *(uint8_t*)0x7fff00201c58 = 0x0;
    *(uint8_t*)0x7fff00201c57 = 0x0;
    *(uint8_t*)0x7fff00201c56 = 0x0;
    *(uint8_t*)0x7fff00201c55 = 0x0;
    *(uint8_t*)0x7fff00201c54 = 0x0;
    *(uint8_t*)0x7fff00201c53 = 0x0;
    *(uint8_t*)0x7fff00201c52 = 0x0;
    *(uint8_t*)0x7fff00201c51 = 0x0;
    *(uint128_t*)0x7fff00201c50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201c6f = 0x0;
    *(uint8_t*)0x7fff00201c6e = 0x0;
    *(uint8_t*)0x7fff00201c6d = 0x0;
    *(uint8_t*)0x7fff00201c6c = 0x0;
    *(uint8_t*)0x7fff00201c6b = 0x0;
    *(uint8_t*)0x7fff00201c6a = 0x0;
    *(uint8_t*)0x7fff00201c69 = 0x0;
    *(uint8_t*)0x7fff00201c68 = 0x0;
    *(uint8_t*)0x7fff00201c67 = 0x0;
    *(uint8_t*)0x7fff00201c66 = 0x0;
    *(uint8_t*)0x7fff00201c65 = 0x0;
    *(uint8_t*)0x7fff00201c64 = 0x0;
    *(uint8_t*)0x7fff00201c63 = 0x0;
    *(uint8_t*)0x7fff00201c62 = 0x0;
    *(uint8_t*)0x7fff00201c61 = 0x0;
    *(uint128_t*)0x7fff00201c60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201c7f = 0x0;
    *(uint8_t*)0x7fff00201c7e = 0x0;
    *(uint8_t*)0x7fff00201c7d = 0x0;
    *(uint8_t*)0x7fff00201c7c = 0x0;
    *(uint8_t*)0x7fff00201c7b = 0x0;
    *(uint8_t*)0x7fff00201c7a = 0x0;
    *(uint8_t*)0x7fff00201c79 = 0x0;
    *(uint8_t*)0x7fff00201c78 = 0x0;
    *(uint8_t*)0x7fff00201c77 = 0x0;
    *(uint8_t*)0x7fff00201c76 = 0x0;
    *(uint8_t*)0x7fff00201c75 = 0x0;
    *(uint8_t*)0x7fff00201c74 = 0x0;
    *(uint8_t*)0x7fff00201c73 = 0x0;
    *(uint8_t*)0x7fff00201c72 = 0x0;
    *(uint8_t*)0x7fff00201c71 = 0x0;
    *(uint128_t*)0x7fff00201c70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201c8f = 0x0;
    *(uint8_t*)0x7fff00201c8e = 0x0;
    *(uint8_t*)0x7fff00201c8d = 0x0;
    *(uint8_t*)0x7fff00201c8c = 0x0;
    *(uint8_t*)0x7fff00201c8b = 0x0;
    *(uint8_t*)0x7fff00201c8a = 0x0;
    *(uint8_t*)0x7fff00201c89 = 0x0;
    *(uint8_t*)0x7fff00201c88 = 0x0;
    *(uint8_t*)0x7fff00201c87 = 0x0;
    *(uint8_t*)0x7fff00201c86 = 0x0;
    *(uint8_t*)0x7fff00201c85 = 0x0;
    *(uint8_t*)0x7fff00201c84 = 0x0;
    *(uint8_t*)0x7fff00201c83 = 0x0;
    *(uint8_t*)0x7fff00201c82 = 0x0;
    *(uint8_t*)0x7fff00201c81 = 0x0;
    *(uint128_t*)0x7fff00201c80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201c9f = 0x0;
    *(uint8_t*)0x7fff00201c9e = 0x0;
    *(uint8_t*)0x7fff00201c9d = 0x0;
    *(uint8_t*)0x7fff00201c9c = 0x0;
    *(uint8_t*)0x7fff00201c9b = 0x0;
    *(uint8_t*)0x7fff00201c9a = 0x0;
    *(uint8_t*)0x7fff00201c99 = 0x0;
    *(uint8_t*)0x7fff00201c98 = 0x0;
    *(uint8_t*)0x7fff00201c97 = 0x0;
    *(uint8_t*)0x7fff00201c96 = 0x0;
    *(uint8_t*)0x7fff00201c95 = 0x0;
    *(uint8_t*)0x7fff00201c94 = 0x0;
    *(uint8_t*)0x7fff00201c93 = 0x0;
    *(uint8_t*)0x7fff00201c92 = 0x0;
    *(uint8_t*)0x7fff00201c91 = 0x0;
    *(uint128_t*)0x7fff00201c90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201caf = 0x0;
    *(uint8_t*)0x7fff00201cae = 0x0;
    *(uint8_t*)0x7fff00201cad = 0x0;
    *(uint8_t*)0x7fff00201cac = 0x0;
    *(uint8_t*)0x7fff00201cab = 0x0;
    *(uint8_t*)0x7fff00201caa = 0x0;
    *(uint8_t*)0x7fff00201ca9 = 0x0;
    *(uint8_t*)0x7fff00201ca8 = 0x0;
    *(uint8_t*)0x7fff00201ca7 = 0x0;
    *(uint8_t*)0x7fff00201ca6 = 0x0;
    *(uint8_t*)0x7fff00201ca5 = 0x0;
    *(uint8_t*)0x7fff00201ca4 = 0x0;
    *(uint8_t*)0x7fff00201ca3 = 0x0;
    *(uint8_t*)0x7fff00201ca2 = 0x0;
    *(uint8_t*)0x7fff00201ca1 = 0x0;
    *(uint128_t*)0x7fff00201ca0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201cbf = 0x0;
    *(uint8_t*)0x7fff00201cbe = 0x0;
    *(uint8_t*)0x7fff00201cbd = 0x0;
    *(uint8_t*)0x7fff00201cbc = 0x0;
    *(uint8_t*)0x7fff00201cbb = 0x0;
    *(uint8_t*)0x7fff00201cba = 0x0;
    *(uint8_t*)0x7fff00201cb9 = 0x0;
    *(uint8_t*)0x7fff00201cb8 = 0x0;
    *(uint8_t*)0x7fff00201cb7 = 0x0;
    *(uint8_t*)0x7fff00201cb6 = 0x0;
    *(uint8_t*)0x7fff00201cb5 = 0x0;
    *(uint8_t*)0x7fff00201cb4 = 0x0;
    *(uint8_t*)0x7fff00201cb3 = 0x0;
    *(uint8_t*)0x7fff00201cb2 = 0x0;
    *(uint8_t*)0x7fff00201cb1 = 0x0;
    *(uint128_t*)0x7fff00201cb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t462;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201ccf = 0x0;
    *(uint8_t*)0x7fff00201cce = 0x0;
    *(uint8_t*)0x7fff00201ccd = 0x0;
    *(uint8_t*)0x7fff00201ccc = 0x0;
    *(uint8_t*)0x7fff00201ccb = 0x0;
    *(uint8_t*)0x7fff00201cca = 0x0;
    *(uint8_t*)0x7fff00201cc9 = 0x0;
    *(uint8_t*)0x7fff00201cc8 = 0x0;
    *(uint8_t*)0x7fff00201cc7 = 0x0;
    *(uint8_t*)0x7fff00201cc6 = 0x0;
    *(uint8_t*)0x7fff00201cc5 = 0x0;
    *(uint8_t*)0x7fff00201cc4 = 0x0;
    *(uint8_t*)0x7fff00201cc3 = 0x0;
    *(uint8_t*)0x7fff00201cc2 = 0x0;
    *(uint8_t*)0x7fff00201cc1 = 0x0;
    *(uint128_t*)0x7fff00201cc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201cdf = 0x0;
    *(uint8_t*)0x7fff00201cde = 0x0;
    *(uint8_t*)0x7fff00201cdd = 0x0;
    *(uint8_t*)0x7fff00201cdc = 0x0;
    *(uint8_t*)0x7fff00201cdb = 0x0;
    *(uint8_t*)0x7fff00201cda = 0x0;
    *(uint8_t*)0x7fff00201cd9 = 0x0;
    *(uint8_t*)0x7fff00201cd8 = 0x0;
    *(uint8_t*)0x7fff00201cd7 = 0x0;
    *(uint8_t*)0x7fff00201cd6 = 0x0;
    *(uint8_t*)0x7fff00201cd5 = 0x0;
    *(uint8_t*)0x7fff00201cd4 = 0x0;
    *(uint8_t*)0x7fff00201cd3 = 0x0;
    *(uint8_t*)0x7fff00201cd2 = 0x0;
    *(uint8_t*)0x7fff00201cd1 = 0x0;
    *(uint128_t*)0x7fff00201cd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201cef = 0x0;
    *(uint8_t*)0x7fff00201cee = 0x0;
    *(uint8_t*)0x7fff00201ced = 0x0;
    *(uint8_t*)0x7fff00201cec = 0x0;
    *(uint8_t*)0x7fff00201ceb = 0x0;
    *(uint8_t*)0x7fff00201cea = 0x0;
    *(uint8_t*)0x7fff00201ce9 = 0x0;
    *(uint8_t*)0x7fff00201ce8 = 0x0;
    *(uint8_t*)0x7fff00201ce7 = 0x0;
    *(uint8_t*)0x7fff00201ce6 = 0x0;
    *(uint8_t*)0x7fff00201ce5 = 0x0;
    *(uint8_t*)0x7fff00201ce4 = 0x0;
    *(uint8_t*)0x7fff00201ce3 = 0x0;
    *(uint8_t*)0x7fff00201ce2 = 0x0;
    *(uint8_t*)0x7fff00201ce1 = 0x0;
    *(uint128_t*)0x7fff00201ce0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201cff = 0x0;
    *(uint8_t*)0x7fff00201cfe = 0x0;
    *(uint8_t*)0x7fff00201cfd = 0x0;
    *(uint8_t*)0x7fff00201cfc = 0x0;
    *(uint8_t*)0x7fff00201cfb = 0x0;
    *(uint8_t*)0x7fff00201cfa = 0x0;
    *(uint8_t*)0x7fff00201cf9 = 0x0;
    *(uint8_t*)0x7fff00201cf8 = 0x0;
    *(uint8_t*)0x7fff00201cf7 = 0x0;
    *(uint8_t*)0x7fff00201cf6 = 0x0;
    *(uint8_t*)0x7fff00201cf5 = 0x0;
    *(uint8_t*)0x7fff00201cf4 = 0x0;
    *(uint8_t*)0x7fff00201cf3 = 0x0;
    *(uint8_t*)0x7fff00201cf2 = 0x0;
    *(uint8_t*)0x7fff00201cf1 = 0x0;
    *(uint128_t*)0x7fff00201cf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201d0f = 0x0;
    *(uint8_t*)0x7fff00201d0e = 0x0;
    *(uint8_t*)0x7fff00201d0d = 0x0;
    *(uint8_t*)0x7fff00201d0c = 0x0;
    *(uint8_t*)0x7fff00201d0b = 0x0;
    *(uint8_t*)0x7fff00201d0a = 0x0;
    *(uint8_t*)0x7fff00201d09 = 0x0;
    *(uint8_t*)0x7fff00201d08 = 0x0;
    *(uint8_t*)0x7fff00201d07 = 0x0;
    *(uint8_t*)0x7fff00201d06 = 0x0;
    *(uint8_t*)0x7fff00201d05 = 0x0;
    *(uint8_t*)0x7fff00201d04 = 0x0;
    *(uint8_t*)0x7fff00201d03 = 0x0;
    *(uint8_t*)0x7fff00201d02 = 0x0;
    *(uint8_t*)0x7fff00201d01 = 0x0;
    *(uint128_t*)0x7fff00201d00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201d1f = 0x0;
    *(uint8_t*)0x7fff00201d1e = 0x0;
    *(uint8_t*)0x7fff00201d1d = 0x0;
    *(uint8_t*)0x7fff00201d1c = 0x0;
    *(uint8_t*)0x7fff00201d1b = 0x0;
    *(uint8_t*)0x7fff00201d1a = 0x0;
    *(uint8_t*)0x7fff00201d19 = 0x0;
    *(uint8_t*)0x7fff00201d18 = 0x0;
    *(uint8_t*)0x7fff00201d17 = 0x0;
    *(uint8_t*)0x7fff00201d16 = 0x0;
    *(uint8_t*)0x7fff00201d15 = 0x0;
    *(uint8_t*)0x7fff00201d14 = 0x0;
    *(uint8_t*)0x7fff00201d13 = 0x0;
    *(uint8_t*)0x7fff00201d12 = 0x0;
    *(uint8_t*)0x7fff00201d11 = 0x0;
    *(uint128_t*)0x7fff00201d10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201d2f = 0x0;
    *(uint8_t*)0x7fff00201d2e = 0x0;
    *(uint8_t*)0x7fff00201d2d = 0x0;
    *(uint8_t*)0x7fff00201d2c = 0x0;
    *(uint8_t*)0x7fff00201d2b = 0x0;
    *(uint8_t*)0x7fff00201d2a = 0x0;
    *(uint8_t*)0x7fff00201d29 = 0x0;
    *(uint8_t*)0x7fff00201d28 = 0x0;
    *(uint8_t*)0x7fff00201d27 = 0x0;
    *(uint8_t*)0x7fff00201d26 = 0x0;
    *(uint8_t*)0x7fff00201d25 = 0x0;
    *(uint8_t*)0x7fff00201d24 = 0x0;
    *(uint8_t*)0x7fff00201d23 = 0x0;
    *(uint8_t*)0x7fff00201d22 = 0x0;
    *(uint8_t*)0x7fff00201d21 = 0x0;
    *(uint128_t*)0x7fff00201d20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201d3f = 0x0;
    *(uint8_t*)0x7fff00201d3e = 0x0;
    *(uint8_t*)0x7fff00201d3d = 0x0;
    *(uint8_t*)0x7fff00201d3c = 0x0;
    *(uint8_t*)0x7fff00201d3b = 0x0;
    *(uint8_t*)0x7fff00201d3a = 0x0;
    *(uint8_t*)0x7fff00201d39 = 0x0;
    *(uint8_t*)0x7fff00201d38 = 0x0;
    *(uint8_t*)0x7fff00201d37 = 0x0;
    *(uint8_t*)0x7fff00201d36 = 0x0;
    *(uint8_t*)0x7fff00201d35 = 0x0;
    *(uint8_t*)0x7fff00201d34 = 0x0;
    *(uint8_t*)0x7fff00201d33 = 0x0;
    *(uint8_t*)0x7fff00201d32 = 0x0;
    *(uint8_t*)0x7fff00201d31 = 0x0;
    *(uint128_t*)0x7fff00201d30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t464;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201d4f = 0x0;
    *(uint8_t*)0x7fff00201d4e = 0x0;
    *(uint8_t*)0x7fff00201d4d = 0x0;
    *(uint8_t*)0x7fff00201d4c = 0x0;
    *(uint8_t*)0x7fff00201d4b = 0x0;
    *(uint8_t*)0x7fff00201d4a = 0x0;
    *(uint8_t*)0x7fff00201d49 = 0x0;
    *(uint8_t*)0x7fff00201d48 = 0x0;
    *(uint8_t*)0x7fff00201d47 = 0x0;
    *(uint8_t*)0x7fff00201d46 = 0x0;
    *(uint8_t*)0x7fff00201d45 = 0x0;
    *(uint8_t*)0x7fff00201d44 = 0x0;
    *(uint8_t*)0x7fff00201d43 = 0x0;
    *(uint8_t*)0x7fff00201d42 = 0x0;
    *(uint8_t*)0x7fff00201d41 = 0x0;
    *(uint128_t*)0x7fff00201d40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201d5f = 0x0;
    *(uint8_t*)0x7fff00201d5e = 0x0;
    *(uint8_t*)0x7fff00201d5d = 0x0;
    *(uint8_t*)0x7fff00201d5c = 0x0;
    *(uint8_t*)0x7fff00201d5b = 0x0;
    *(uint8_t*)0x7fff00201d5a = 0x0;
    *(uint8_t*)0x7fff00201d59 = 0x0;
    *(uint8_t*)0x7fff00201d58 = 0x0;
    *(uint8_t*)0x7fff00201d57 = 0x0;
    *(uint8_t*)0x7fff00201d56 = 0x0;
    *(uint8_t*)0x7fff00201d55 = 0x0;
    *(uint8_t*)0x7fff00201d54 = 0x0;
    *(uint8_t*)0x7fff00201d53 = 0x0;
    *(uint8_t*)0x7fff00201d52 = 0x0;
    *(uint8_t*)0x7fff00201d51 = 0x0;
    *(uint128_t*)0x7fff00201d50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201d6f = 0x0;
    *(uint8_t*)0x7fff00201d6e = 0x0;
    *(uint8_t*)0x7fff00201d6d = 0x0;
    *(uint8_t*)0x7fff00201d6c = 0x0;
    *(uint8_t*)0x7fff00201d6b = 0x0;
    *(uint8_t*)0x7fff00201d6a = 0x0;
    *(uint8_t*)0x7fff00201d69 = 0x0;
    *(uint8_t*)0x7fff00201d68 = 0x0;
    *(uint8_t*)0x7fff00201d67 = 0x0;
    *(uint8_t*)0x7fff00201d66 = 0x0;
    *(uint8_t*)0x7fff00201d65 = 0x0;
    *(uint8_t*)0x7fff00201d64 = 0x0;
    *(uint8_t*)0x7fff00201d63 = 0x0;
    *(uint8_t*)0x7fff00201d62 = 0x0;
    *(uint8_t*)0x7fff00201d61 = 0x0;
    *(uint128_t*)0x7fff00201d60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201d7f = 0x0;
    *(uint8_t*)0x7fff00201d7e = 0x0;
    *(uint8_t*)0x7fff00201d7d = 0x0;
    *(uint8_t*)0x7fff00201d7c = 0x0;
    *(uint8_t*)0x7fff00201d7b = 0x0;
    *(uint8_t*)0x7fff00201d7a = 0x0;
    *(uint8_t*)0x7fff00201d79 = 0x0;
    *(uint8_t*)0x7fff00201d78 = 0x0;
    *(uint8_t*)0x7fff00201d77 = 0x0;
    *(uint8_t*)0x7fff00201d76 = 0x0;
    *(uint8_t*)0x7fff00201d75 = 0x0;
    *(uint8_t*)0x7fff00201d74 = 0x0;
    *(uint8_t*)0x7fff00201d73 = 0x0;
    *(uint8_t*)0x7fff00201d72 = 0x0;
    *(uint8_t*)0x7fff00201d71 = 0x0;
    *(uint128_t*)0x7fff00201d70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201d8f = 0x0;
    *(uint8_t*)0x7fff00201d8e = 0x0;
    *(uint8_t*)0x7fff00201d8d = 0x0;
    *(uint8_t*)0x7fff00201d8c = 0x0;
    *(uint8_t*)0x7fff00201d8b = 0x0;
    *(uint8_t*)0x7fff00201d8a = 0x0;
    *(uint8_t*)0x7fff00201d89 = 0x0;
    *(uint8_t*)0x7fff00201d88 = 0x0;
    *(uint8_t*)0x7fff00201d87 = 0x0;
    *(uint8_t*)0x7fff00201d86 = 0x0;
    *(uint8_t*)0x7fff00201d85 = 0x0;
    *(uint8_t*)0x7fff00201d84 = 0x0;
    *(uint8_t*)0x7fff00201d83 = 0x0;
    *(uint8_t*)0x7fff00201d82 = 0x0;
    *(uint8_t*)0x7fff00201d81 = 0x0;
    *(uint128_t*)0x7fff00201d80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201d9f = 0x0;
    *(uint8_t*)0x7fff00201d9e = 0x0;
    *(uint8_t*)0x7fff00201d9d = 0x0;
    *(uint8_t*)0x7fff00201d9c = 0x0;
    *(uint8_t*)0x7fff00201d9b = 0x0;
    *(uint8_t*)0x7fff00201d9a = 0x0;
    *(uint8_t*)0x7fff00201d99 = 0x0;
    *(uint8_t*)0x7fff00201d98 = 0x0;
    *(uint8_t*)0x7fff00201d97 = 0x0;
    *(uint8_t*)0x7fff00201d96 = 0x0;
    *(uint8_t*)0x7fff00201d95 = 0x0;
    *(uint8_t*)0x7fff00201d94 = 0x0;
    *(uint8_t*)0x7fff00201d93 = 0x0;
    *(uint8_t*)0x7fff00201d92 = 0x0;
    *(uint8_t*)0x7fff00201d91 = 0x0;
    *(uint128_t*)0x7fff00201d90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201daf = 0x0;
    *(uint8_t*)0x7fff00201dae = 0x0;
    *(uint8_t*)0x7fff00201dad = 0x0;
    *(uint8_t*)0x7fff00201dac = 0x0;
    *(uint8_t*)0x7fff00201dab = 0x0;
    *(uint8_t*)0x7fff00201daa = 0x0;
    *(uint8_t*)0x7fff00201da9 = 0x0;
    *(uint8_t*)0x7fff00201da8 = 0x0;
    *(uint8_t*)0x7fff00201da7 = 0x0;
    *(uint8_t*)0x7fff00201da6 = 0x0;
    *(uint8_t*)0x7fff00201da5 = 0x0;
    *(uint8_t*)0x7fff00201da4 = 0x0;
    *(uint8_t*)0x7fff00201da3 = 0x0;
    *(uint8_t*)0x7fff00201da2 = 0x0;
    *(uint8_t*)0x7fff00201da1 = 0x0;
    *(uint128_t*)0x7fff00201da0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201dbf = 0x0;
    *(uint8_t*)0x7fff00201dbe = 0x0;
    *(uint8_t*)0x7fff00201dbd = 0x0;
    *(uint8_t*)0x7fff00201dbc = 0x0;
    *(uint8_t*)0x7fff00201dbb = 0x0;
    *(uint8_t*)0x7fff00201dba = 0x0;
    *(uint8_t*)0x7fff00201db9 = 0x0;
    *(uint8_t*)0x7fff00201db8 = 0x0;
    *(uint8_t*)0x7fff00201db7 = 0x0;
    *(uint8_t*)0x7fff00201db6 = 0x0;
    *(uint8_t*)0x7fff00201db5 = 0x0;
    *(uint8_t*)0x7fff00201db4 = 0x0;
    *(uint8_t*)0x7fff00201db3 = 0x0;
    *(uint8_t*)0x7fff00201db2 = 0x0;
    *(uint8_t*)0x7fff00201db1 = 0x0;
    *(uint128_t*)0x7fff00201db0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t466;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201dcf = 0x0;
    *(uint8_t*)0x7fff00201dce = 0x0;
    *(uint8_t*)0x7fff00201dcd = 0x0;
    *(uint8_t*)0x7fff00201dcc = 0x0;
    *(uint8_t*)0x7fff00201dcb = 0x0;
    *(uint8_t*)0x7fff00201dca = 0x0;
    *(uint8_t*)0x7fff00201dc9 = 0x0;
    *(uint8_t*)0x7fff00201dc8 = 0x0;
    *(uint8_t*)0x7fff00201dc7 = 0x0;
    *(uint8_t*)0x7fff00201dc6 = 0x0;
    *(uint8_t*)0x7fff00201dc5 = 0x0;
    *(uint8_t*)0x7fff00201dc4 = 0x0;
    *(uint8_t*)0x7fff00201dc3 = 0x0;
    *(uint8_t*)0x7fff00201dc2 = 0x0;
    *(uint8_t*)0x7fff00201dc1 = 0x0;
    *(uint128_t*)0x7fff00201dc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201ddf = 0x0;
    *(uint8_t*)0x7fff00201dde = 0x0;
    *(uint8_t*)0x7fff00201ddd = 0x0;
    *(uint8_t*)0x7fff00201ddc = 0x0;
    *(uint8_t*)0x7fff00201ddb = 0x0;
    *(uint8_t*)0x7fff00201dda = 0x0;
    *(uint8_t*)0x7fff00201dd9 = 0x0;
    *(uint8_t*)0x7fff00201dd8 = 0x0;
    *(uint8_t*)0x7fff00201dd7 = 0x0;
    *(uint8_t*)0x7fff00201dd6 = 0x0;
    *(uint8_t*)0x7fff00201dd5 = 0x0;
    *(uint8_t*)0x7fff00201dd4 = 0x0;
    *(uint8_t*)0x7fff00201dd3 = 0x0;
    *(uint8_t*)0x7fff00201dd2 = 0x0;
    *(uint8_t*)0x7fff00201dd1 = 0x0;
    *(uint128_t*)0x7fff00201dd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201def = 0x0;
    *(uint8_t*)0x7fff00201dee = 0x0;
    *(uint8_t*)0x7fff00201ded = 0x0;
    *(uint8_t*)0x7fff00201dec = 0x0;
    *(uint8_t*)0x7fff00201deb = 0x0;
    *(uint8_t*)0x7fff00201dea = 0x0;
    *(uint8_t*)0x7fff00201de9 = 0x0;
    *(uint8_t*)0x7fff00201de8 = 0x0;
    *(uint8_t*)0x7fff00201de7 = 0x0;
    *(uint8_t*)0x7fff00201de6 = 0x0;
    *(uint8_t*)0x7fff00201de5 = 0x0;
    *(uint8_t*)0x7fff00201de4 = 0x0;
    *(uint8_t*)0x7fff00201de3 = 0x0;
    *(uint8_t*)0x7fff00201de2 = 0x0;
    *(uint8_t*)0x7fff00201de1 = 0x0;
    *(uint128_t*)0x7fff00201de0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201dff = 0x0;
    *(uint8_t*)0x7fff00201dfe = 0x0;
    *(uint8_t*)0x7fff00201dfd = 0x0;
    *(uint8_t*)0x7fff00201dfc = 0x0;
    *(uint8_t*)0x7fff00201dfb = 0x0;
    *(uint8_t*)0x7fff00201dfa = 0x0;
    *(uint8_t*)0x7fff00201df9 = 0x0;
    *(uint8_t*)0x7fff00201df8 = 0x0;
    *(uint8_t*)0x7fff00201df7 = 0x0;
    *(uint8_t*)0x7fff00201df6 = 0x0;
    *(uint8_t*)0x7fff00201df5 = 0x0;
    *(uint8_t*)0x7fff00201df4 = 0x0;
    *(uint8_t*)0x7fff00201df3 = 0x0;
    *(uint8_t*)0x7fff00201df2 = 0x0;
    *(uint8_t*)0x7fff00201df1 = 0x0;
    *(uint128_t*)0x7fff00201df0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201e0f = 0x0;
    *(uint8_t*)0x7fff00201e0e = 0x0;
    *(uint8_t*)0x7fff00201e0d = 0x0;
    *(uint8_t*)0x7fff00201e0c = 0x0;
    *(uint8_t*)0x7fff00201e0b = 0x0;
    *(uint8_t*)0x7fff00201e0a = 0x0;
    *(uint8_t*)0x7fff00201e09 = 0x0;
    *(uint8_t*)0x7fff00201e08 = 0x0;
    *(uint8_t*)0x7fff00201e07 = 0x0;
    *(uint8_t*)0x7fff00201e06 = 0x0;
    *(uint8_t*)0x7fff00201e05 = 0x0;
    *(uint8_t*)0x7fff00201e04 = 0x0;
    *(uint8_t*)0x7fff00201e03 = 0x0;
    *(uint8_t*)0x7fff00201e02 = 0x0;
    *(uint8_t*)0x7fff00201e01 = 0x0;
    *(uint128_t*)0x7fff00201e00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201e1f = 0x0;
    *(uint8_t*)0x7fff00201e1e = 0x0;
    *(uint8_t*)0x7fff00201e1d = 0x0;
    *(uint8_t*)0x7fff00201e1c = 0x0;
    *(uint8_t*)0x7fff00201e1b = 0x0;
    *(uint8_t*)0x7fff00201e1a = 0x0;
    *(uint8_t*)0x7fff00201e19 = 0x0;
    *(uint8_t*)0x7fff00201e18 = 0x0;
    *(uint8_t*)0x7fff00201e17 = 0x0;
    *(uint8_t*)0x7fff00201e16 = 0x0;
    *(uint8_t*)0x7fff00201e15 = 0x0;
    *(uint8_t*)0x7fff00201e14 = 0x0;
    *(uint8_t*)0x7fff00201e13 = 0x0;
    *(uint8_t*)0x7fff00201e12 = 0x0;
    *(uint8_t*)0x7fff00201e11 = 0x0;
    *(uint128_t*)0x7fff00201e10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201e2f = 0x0;
    *(uint8_t*)0x7fff00201e2e = 0x0;
    *(uint8_t*)0x7fff00201e2d = 0x0;
    *(uint8_t*)0x7fff00201e2c = 0x0;
    *(uint8_t*)0x7fff00201e2b = 0x0;
    *(uint8_t*)0x7fff00201e2a = 0x0;
    *(uint8_t*)0x7fff00201e29 = 0x0;
    *(uint8_t*)0x7fff00201e28 = 0x0;
    *(uint8_t*)0x7fff00201e27 = 0x0;
    *(uint8_t*)0x7fff00201e26 = 0x0;
    *(uint8_t*)0x7fff00201e25 = 0x0;
    *(uint8_t*)0x7fff00201e24 = 0x0;
    *(uint8_t*)0x7fff00201e23 = 0x0;
    *(uint8_t*)0x7fff00201e22 = 0x0;
    *(uint8_t*)0x7fff00201e21 = 0x0;
    *(uint128_t*)0x7fff00201e20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201e3f = 0x0;
    *(uint8_t*)0x7fff00201e3e = 0x0;
    *(uint8_t*)0x7fff00201e3d = 0x0;
    *(uint8_t*)0x7fff00201e3c = 0x0;
    *(uint8_t*)0x7fff00201e3b = 0x0;
    *(uint8_t*)0x7fff00201e3a = 0x0;
    *(uint8_t*)0x7fff00201e39 = 0x0;
    *(uint8_t*)0x7fff00201e38 = 0x0;
    *(uint8_t*)0x7fff00201e37 = 0x0;
    *(uint8_t*)0x7fff00201e36 = 0x0;
    *(uint8_t*)0x7fff00201e35 = 0x0;
    *(uint8_t*)0x7fff00201e34 = 0x0;
    *(uint8_t*)0x7fff00201e33 = 0x0;
    *(uint8_t*)0x7fff00201e32 = 0x0;
    *(uint8_t*)0x7fff00201e31 = 0x0;
    *(uint128_t*)0x7fff00201e30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t468;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201e4f = 0x0;
    *(uint8_t*)0x7fff00201e4e = 0x0;
    *(uint8_t*)0x7fff00201e4d = 0x0;
    *(uint8_t*)0x7fff00201e4c = 0x0;
    *(uint8_t*)0x7fff00201e4b = 0x0;
    *(uint8_t*)0x7fff00201e4a = 0x0;
    *(uint8_t*)0x7fff00201e49 = 0x0;
    *(uint8_t*)0x7fff00201e48 = 0x0;
    *(uint8_t*)0x7fff00201e47 = 0x0;
    *(uint8_t*)0x7fff00201e46 = 0x0;
    *(uint8_t*)0x7fff00201e45 = 0x0;
    *(uint8_t*)0x7fff00201e44 = 0x0;
    *(uint8_t*)0x7fff00201e43 = 0x0;
    *(uint8_t*)0x7fff00201e42 = 0x0;
    *(uint8_t*)0x7fff00201e41 = 0x0;
    *(uint128_t*)0x7fff00201e40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201e5f = 0x0;
    *(uint8_t*)0x7fff00201e5e = 0x0;
    *(uint8_t*)0x7fff00201e5d = 0x0;
    *(uint8_t*)0x7fff00201e5c = 0x0;
    *(uint8_t*)0x7fff00201e5b = 0x0;
    *(uint8_t*)0x7fff00201e5a = 0x0;
    *(uint8_t*)0x7fff00201e59 = 0x0;
    *(uint8_t*)0x7fff00201e58 = 0x0;
    *(uint8_t*)0x7fff00201e57 = 0x0;
    *(uint8_t*)0x7fff00201e56 = 0x0;
    *(uint8_t*)0x7fff00201e55 = 0x0;
    *(uint8_t*)0x7fff00201e54 = 0x0;
    *(uint8_t*)0x7fff00201e53 = 0x0;
    *(uint8_t*)0x7fff00201e52 = 0x0;
    *(uint8_t*)0x7fff00201e51 = 0x0;
    *(uint128_t*)0x7fff00201e50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201e6f = 0x0;
    *(uint8_t*)0x7fff00201e6e = 0x0;
    *(uint8_t*)0x7fff00201e6d = 0x0;
    *(uint8_t*)0x7fff00201e6c = 0x0;
    *(uint8_t*)0x7fff00201e6b = 0x0;
    *(uint8_t*)0x7fff00201e6a = 0x0;
    *(uint8_t*)0x7fff00201e69 = 0x0;
    *(uint8_t*)0x7fff00201e68 = 0x0;
    *(uint8_t*)0x7fff00201e67 = 0x0;
    *(uint8_t*)0x7fff00201e66 = 0x0;
    *(uint8_t*)0x7fff00201e65 = 0x0;
    *(uint8_t*)0x7fff00201e64 = 0x0;
    *(uint8_t*)0x7fff00201e63 = 0x0;
    *(uint8_t*)0x7fff00201e62 = 0x0;
    *(uint8_t*)0x7fff00201e61 = 0x0;
    *(uint128_t*)0x7fff00201e60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201e7f = 0x0;
    *(uint8_t*)0x7fff00201e7e = 0x0;
    *(uint8_t*)0x7fff00201e7d = 0x0;
    *(uint8_t*)0x7fff00201e7c = 0x0;
    *(uint8_t*)0x7fff00201e7b = 0x0;
    *(uint8_t*)0x7fff00201e7a = 0x0;
    *(uint8_t*)0x7fff00201e79 = 0x0;
    *(uint8_t*)0x7fff00201e78 = 0x0;
    *(uint8_t*)0x7fff00201e77 = 0x0;
    *(uint8_t*)0x7fff00201e76 = 0x0;
    *(uint8_t*)0x7fff00201e75 = 0x0;
    *(uint8_t*)0x7fff00201e74 = 0x0;
    *(uint8_t*)0x7fff00201e73 = 0x0;
    *(uint8_t*)0x7fff00201e72 = 0x0;
    *(uint8_t*)0x7fff00201e71 = 0x0;
    *(uint128_t*)0x7fff00201e70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201e8f = 0x0;
    *(uint8_t*)0x7fff00201e8e = 0x0;
    *(uint8_t*)0x7fff00201e8d = 0x0;
    *(uint8_t*)0x7fff00201e8c = 0x0;
    *(uint8_t*)0x7fff00201e8b = 0x0;
    *(uint8_t*)0x7fff00201e8a = 0x0;
    *(uint8_t*)0x7fff00201e89 = 0x0;
    *(uint8_t*)0x7fff00201e88 = 0x0;
    *(uint8_t*)0x7fff00201e87 = 0x0;
    *(uint8_t*)0x7fff00201e86 = 0x0;
    *(uint8_t*)0x7fff00201e85 = 0x0;
    *(uint8_t*)0x7fff00201e84 = 0x0;
    *(uint8_t*)0x7fff00201e83 = 0x0;
    *(uint8_t*)0x7fff00201e82 = 0x0;
    *(uint8_t*)0x7fff00201e81 = 0x0;
    *(uint128_t*)0x7fff00201e80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201e9f = 0x0;
    *(uint8_t*)0x7fff00201e9e = 0x0;
    *(uint8_t*)0x7fff00201e9d = 0x0;
    *(uint8_t*)0x7fff00201e9c = 0x0;
    *(uint8_t*)0x7fff00201e9b = 0x0;
    *(uint8_t*)0x7fff00201e9a = 0x0;
    *(uint8_t*)0x7fff00201e99 = 0x0;
    *(uint8_t*)0x7fff00201e98 = 0x0;
    *(uint8_t*)0x7fff00201e97 = 0x0;
    *(uint8_t*)0x7fff00201e96 = 0x0;
    *(uint8_t*)0x7fff00201e95 = 0x0;
    *(uint8_t*)0x7fff00201e94 = 0x0;
    *(uint8_t*)0x7fff00201e93 = 0x0;
    *(uint8_t*)0x7fff00201e92 = 0x0;
    *(uint8_t*)0x7fff00201e91 = 0x0;
    *(uint128_t*)0x7fff00201e90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201eaf = 0x0;
    *(uint8_t*)0x7fff00201eae = 0x0;
    *(uint8_t*)0x7fff00201ead = 0x0;
    *(uint8_t*)0x7fff00201eac = 0x0;
    *(uint8_t*)0x7fff00201eab = 0x0;
    *(uint8_t*)0x7fff00201eaa = 0x0;
    *(uint8_t*)0x7fff00201ea9 = 0x0;
    *(uint8_t*)0x7fff00201ea8 = 0x0;
    *(uint8_t*)0x7fff00201ea7 = 0x0;
    *(uint8_t*)0x7fff00201ea6 = 0x0;
    *(uint8_t*)0x7fff00201ea5 = 0x0;
    *(uint8_t*)0x7fff00201ea4 = 0x0;
    *(uint8_t*)0x7fff00201ea3 = 0x0;
    *(uint8_t*)0x7fff00201ea2 = 0x0;
    *(uint8_t*)0x7fff00201ea1 = 0x0;
    *(uint128_t*)0x7fff00201ea0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201ebf = 0x0;
    *(uint8_t*)0x7fff00201ebe = 0x0;
    *(uint8_t*)0x7fff00201ebd = 0x0;
    *(uint8_t*)0x7fff00201ebc = 0x0;
    *(uint8_t*)0x7fff00201ebb = 0x0;
    *(uint8_t*)0x7fff00201eba = 0x0;
    *(uint8_t*)0x7fff00201eb9 = 0x0;
    *(uint8_t*)0x7fff00201eb8 = 0x0;
    *(uint8_t*)0x7fff00201eb7 = 0x0;
    *(uint8_t*)0x7fff00201eb6 = 0x0;
    *(uint8_t*)0x7fff00201eb5 = 0x0;
    *(uint8_t*)0x7fff00201eb4 = 0x0;
    *(uint8_t*)0x7fff00201eb3 = 0x0;
    *(uint8_t*)0x7fff00201eb2 = 0x0;
    *(uint8_t*)0x7fff00201eb1 = 0x0;
    *(uint128_t*)0x7fff00201eb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t470;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201ecf = 0x0;
    *(uint8_t*)0x7fff00201ece = 0x0;
    *(uint8_t*)0x7fff00201ecd = 0x0;
    *(uint8_t*)0x7fff00201ecc = 0x0;
    *(uint8_t*)0x7fff00201ecb = 0x0;
    *(uint8_t*)0x7fff00201eca = 0x0;
    *(uint8_t*)0x7fff00201ec9 = 0x0;
    *(uint8_t*)0x7fff00201ec8 = 0x0;
    *(uint8_t*)0x7fff00201ec7 = 0x0;
    *(uint8_t*)0x7fff00201ec6 = 0x0;
    *(uint8_t*)0x7fff00201ec5 = 0x0;
    *(uint8_t*)0x7fff00201ec4 = 0x0;
    *(uint8_t*)0x7fff00201ec3 = 0x0;
    *(uint8_t*)0x7fff00201ec2 = 0x0;
    *(uint8_t*)0x7fff00201ec1 = 0x0;
    *(uint128_t*)0x7fff00201ec0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201edf = 0x0;
    *(uint8_t*)0x7fff00201ede = 0x0;
    *(uint8_t*)0x7fff00201edd = 0x0;
    *(uint8_t*)0x7fff00201edc = 0x0;
    *(uint8_t*)0x7fff00201edb = 0x0;
    *(uint8_t*)0x7fff00201eda = 0x0;
    *(uint8_t*)0x7fff00201ed9 = 0x0;
    *(uint8_t*)0x7fff00201ed8 = 0x0;
    *(uint8_t*)0x7fff00201ed7 = 0x0;
    *(uint8_t*)0x7fff00201ed6 = 0x0;
    *(uint8_t*)0x7fff00201ed5 = 0x0;
    *(uint8_t*)0x7fff00201ed4 = 0x0;
    *(uint8_t*)0x7fff00201ed3 = 0x0;
    *(uint8_t*)0x7fff00201ed2 = 0x0;
    *(uint8_t*)0x7fff00201ed1 = 0x0;
    *(uint128_t*)0x7fff00201ed0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201eef = 0x0;
    *(uint8_t*)0x7fff00201eee = 0x0;
    *(uint8_t*)0x7fff00201eed = 0x0;
    *(uint8_t*)0x7fff00201eec = 0x0;
    *(uint8_t*)0x7fff00201eeb = 0x0;
    *(uint8_t*)0x7fff00201eea = 0x0;
    *(uint8_t*)0x7fff00201ee9 = 0x0;
    *(uint8_t*)0x7fff00201ee8 = 0x0;
    *(uint8_t*)0x7fff00201ee7 = 0x0;
    *(uint8_t*)0x7fff00201ee6 = 0x0;
    *(uint8_t*)0x7fff00201ee5 = 0x0;
    *(uint8_t*)0x7fff00201ee4 = 0x0;
    *(uint8_t*)0x7fff00201ee3 = 0x0;
    *(uint8_t*)0x7fff00201ee2 = 0x0;
    *(uint8_t*)0x7fff00201ee1 = 0x0;
    *(uint128_t*)0x7fff00201ee0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201eff = 0x0;
    *(uint8_t*)0x7fff00201efe = 0x0;
    *(uint8_t*)0x7fff00201efd = 0x0;
    *(uint8_t*)0x7fff00201efc = 0x0;
    *(uint8_t*)0x7fff00201efb = 0x0;
    *(uint8_t*)0x7fff00201efa = 0x0;
    *(uint8_t*)0x7fff00201ef9 = 0x0;
    *(uint8_t*)0x7fff00201ef8 = 0x0;
    *(uint8_t*)0x7fff00201ef7 = 0x0;
    *(uint8_t*)0x7fff00201ef6 = 0x0;
    *(uint8_t*)0x7fff00201ef5 = 0x0;
    *(uint8_t*)0x7fff00201ef4 = 0x0;
    *(uint8_t*)0x7fff00201ef3 = 0x0;
    *(uint8_t*)0x7fff00201ef2 = 0x0;
    *(uint8_t*)0x7fff00201ef1 = 0x0;
    *(uint128_t*)0x7fff00201ef0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201f0f = 0x0;
    *(uint8_t*)0x7fff00201f0e = 0x0;
    *(uint8_t*)0x7fff00201f0d = 0x0;
    *(uint8_t*)0x7fff00201f0c = 0x0;
    *(uint8_t*)0x7fff00201f0b = 0x0;
    *(uint8_t*)0x7fff00201f0a = 0x0;
    *(uint8_t*)0x7fff00201f09 = 0x0;
    *(uint8_t*)0x7fff00201f08 = 0x0;
    *(uint8_t*)0x7fff00201f07 = 0x0;
    *(uint8_t*)0x7fff00201f06 = 0x0;
    *(uint8_t*)0x7fff00201f05 = 0x0;
    *(uint8_t*)0x7fff00201f04 = 0x0;
    *(uint8_t*)0x7fff00201f03 = 0x0;
    *(uint8_t*)0x7fff00201f02 = 0x0;
    *(uint8_t*)0x7fff00201f01 = 0x0;
    *(uint128_t*)0x7fff00201f00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201f1f = 0x0;
    *(uint8_t*)0x7fff00201f1e = 0x0;
    *(uint8_t*)0x7fff00201f1d = 0x0;
    *(uint8_t*)0x7fff00201f1c = 0x0;
    *(uint8_t*)0x7fff00201f1b = 0x0;
    *(uint8_t*)0x7fff00201f1a = 0x0;
    *(uint8_t*)0x7fff00201f19 = 0x0;
    *(uint8_t*)0x7fff00201f18 = 0x0;
    *(uint8_t*)0x7fff00201f17 = 0x0;
    *(uint8_t*)0x7fff00201f16 = 0x0;
    *(uint8_t*)0x7fff00201f15 = 0x0;
    *(uint8_t*)0x7fff00201f14 = 0x0;
    *(uint8_t*)0x7fff00201f13 = 0x0;
    *(uint8_t*)0x7fff00201f12 = 0x0;
    *(uint8_t*)0x7fff00201f11 = 0x0;
    *(uint128_t*)0x7fff00201f10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201f2f = 0x0;
    *(uint8_t*)0x7fff00201f2e = 0x0;
    *(uint8_t*)0x7fff00201f2d = 0x0;
    *(uint8_t*)0x7fff00201f2c = 0x0;
    *(uint8_t*)0x7fff00201f2b = 0x0;
    *(uint8_t*)0x7fff00201f2a = 0x0;
    *(uint8_t*)0x7fff00201f29 = 0x0;
    *(uint8_t*)0x7fff00201f28 = 0x0;
    *(uint8_t*)0x7fff00201f27 = 0x0;
    *(uint8_t*)0x7fff00201f26 = 0x0;
    *(uint8_t*)0x7fff00201f25 = 0x0;
    *(uint8_t*)0x7fff00201f24 = 0x0;
    *(uint8_t*)0x7fff00201f23 = 0x0;
    *(uint8_t*)0x7fff00201f22 = 0x0;
    *(uint8_t*)0x7fff00201f21 = 0x0;
    *(uint128_t*)0x7fff00201f20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201f3f = 0x0;
    *(uint8_t*)0x7fff00201f3e = 0x0;
    *(uint8_t*)0x7fff00201f3d = 0x0;
    *(uint8_t*)0x7fff00201f3c = 0x0;
    *(uint8_t*)0x7fff00201f3b = 0x0;
    *(uint8_t*)0x7fff00201f3a = 0x0;
    *(uint8_t*)0x7fff00201f39 = 0x0;
    *(uint8_t*)0x7fff00201f38 = 0x0;
    *(uint8_t*)0x7fff00201f37 = 0x0;
    *(uint8_t*)0x7fff00201f36 = 0x0;
    *(uint8_t*)0x7fff00201f35 = 0x0;
    *(uint8_t*)0x7fff00201f34 = 0x0;
    *(uint8_t*)0x7fff00201f33 = 0x0;
    *(uint8_t*)0x7fff00201f32 = 0x0;
    *(uint8_t*)0x7fff00201f31 = 0x0;
    *(uint128_t*)0x7fff00201f30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t472;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201f4f = 0x0;
    *(uint8_t*)0x7fff00201f4e = 0x0;
    *(uint8_t*)0x7fff00201f4d = 0x0;
    *(uint8_t*)0x7fff00201f4c = 0x0;
    *(uint8_t*)0x7fff00201f4b = 0x0;
    *(uint8_t*)0x7fff00201f4a = 0x0;
    *(uint8_t*)0x7fff00201f49 = 0x0;
    *(uint8_t*)0x7fff00201f48 = 0x0;
    *(uint8_t*)0x7fff00201f47 = 0x0;
    *(uint8_t*)0x7fff00201f46 = 0x0;
    *(uint8_t*)0x7fff00201f45 = 0x0;
    *(uint8_t*)0x7fff00201f44 = 0x0;
    *(uint8_t*)0x7fff00201f43 = 0x0;
    *(uint8_t*)0x7fff00201f42 = 0x0;
    *(uint8_t*)0x7fff00201f41 = 0x0;
    *(uint128_t*)0x7fff00201f40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201f5f = 0x0;
    *(uint8_t*)0x7fff00201f5e = 0x0;
    *(uint8_t*)0x7fff00201f5d = 0x0;
    *(uint8_t*)0x7fff00201f5c = 0x0;
    *(uint8_t*)0x7fff00201f5b = 0x0;
    *(uint8_t*)0x7fff00201f5a = 0x0;
    *(uint8_t*)0x7fff00201f59 = 0x0;
    *(uint8_t*)0x7fff00201f58 = 0x0;
    *(uint8_t*)0x7fff00201f57 = 0x0;
    *(uint8_t*)0x7fff00201f56 = 0x0;
    *(uint8_t*)0x7fff00201f55 = 0x0;
    *(uint8_t*)0x7fff00201f54 = 0x0;
    *(uint8_t*)0x7fff00201f53 = 0x0;
    *(uint8_t*)0x7fff00201f52 = 0x0;
    *(uint8_t*)0x7fff00201f51 = 0x0;
    *(uint128_t*)0x7fff00201f50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201f6f = 0x0;
    *(uint8_t*)0x7fff00201f6e = 0x0;
    *(uint8_t*)0x7fff00201f6d = 0x0;
    *(uint8_t*)0x7fff00201f6c = 0x0;
    *(uint8_t*)0x7fff00201f6b = 0x0;
    *(uint8_t*)0x7fff00201f6a = 0x0;
    *(uint8_t*)0x7fff00201f69 = 0x0;
    *(uint8_t*)0x7fff00201f68 = 0x0;
    *(uint8_t*)0x7fff00201f67 = 0x0;
    *(uint8_t*)0x7fff00201f66 = 0x0;
    *(uint8_t*)0x7fff00201f65 = 0x0;
    *(uint8_t*)0x7fff00201f64 = 0x0;
    *(uint8_t*)0x7fff00201f63 = 0x0;
    *(uint8_t*)0x7fff00201f62 = 0x0;
    *(uint8_t*)0x7fff00201f61 = 0x0;
    *(uint128_t*)0x7fff00201f60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201f7f = 0x0;
    *(uint8_t*)0x7fff00201f7e = 0x0;
    *(uint8_t*)0x7fff00201f7d = 0x0;
    *(uint8_t*)0x7fff00201f7c = 0x0;
    *(uint8_t*)0x7fff00201f7b = 0x0;
    *(uint8_t*)0x7fff00201f7a = 0x0;
    *(uint8_t*)0x7fff00201f79 = 0x0;
    *(uint8_t*)0x7fff00201f78 = 0x0;
    *(uint8_t*)0x7fff00201f77 = 0x0;
    *(uint8_t*)0x7fff00201f76 = 0x0;
    *(uint8_t*)0x7fff00201f75 = 0x0;
    *(uint8_t*)0x7fff00201f74 = 0x0;
    *(uint8_t*)0x7fff00201f73 = 0x0;
    *(uint8_t*)0x7fff00201f72 = 0x0;
    *(uint8_t*)0x7fff00201f71 = 0x0;
    *(uint128_t*)0x7fff00201f70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00201f8f = 0x0;
    *(uint8_t*)0x7fff00201f8e = 0x0;
    *(uint8_t*)0x7fff00201f8d = 0x0;
    *(uint8_t*)0x7fff00201f8c = 0x0;
    *(uint8_t*)0x7fff00201f8b = 0x0;
    *(uint8_t*)0x7fff00201f8a = 0x0;
    *(uint8_t*)0x7fff00201f89 = 0x0;
    *(uint8_t*)0x7fff00201f88 = 0x0;
    *(uint8_t*)0x7fff00201f87 = 0x0;
    *(uint8_t*)0x7fff00201f86 = 0x0;
    *(uint8_t*)0x7fff00201f85 = 0x0;
    *(uint8_t*)0x7fff00201f84 = 0x0;
    *(uint8_t*)0x7fff00201f83 = 0x0;
    *(uint8_t*)0x7fff00201f82 = 0x0;
    *(uint8_t*)0x7fff00201f81 = 0x0;
    *(uint128_t*)0x7fff00201f80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00201f9f = 0x0;
    *(uint8_t*)0x7fff00201f9e = 0x0;
    *(uint8_t*)0x7fff00201f9d = 0x0;
    *(uint8_t*)0x7fff00201f9c = 0x0;
    *(uint8_t*)0x7fff00201f9b = 0x0;
    *(uint8_t*)0x7fff00201f9a = 0x0;
    *(uint8_t*)0x7fff00201f99 = 0x0;
    *(uint8_t*)0x7fff00201f98 = 0x0;
    *(uint8_t*)0x7fff00201f97 = 0x0;
    *(uint8_t*)0x7fff00201f96 = 0x0;
    *(uint8_t*)0x7fff00201f95 = 0x0;
    *(uint8_t*)0x7fff00201f94 = 0x0;
    *(uint8_t*)0x7fff00201f93 = 0x0;
    *(uint8_t*)0x7fff00201f92 = 0x0;
    *(uint8_t*)0x7fff00201f91 = 0x0;
    *(uint128_t*)0x7fff00201f90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00201faf = 0x0;
    *(uint8_t*)0x7fff00201fae = 0x0;
    *(uint8_t*)0x7fff00201fad = 0x0;
    *(uint8_t*)0x7fff00201fac = 0x0;
    *(uint8_t*)0x7fff00201fab = 0x0;
    *(uint8_t*)0x7fff00201faa = 0x0;
    *(uint8_t*)0x7fff00201fa9 = 0x0;
    *(uint8_t*)0x7fff00201fa8 = 0x0;
    *(uint8_t*)0x7fff00201fa7 = 0x0;
    *(uint8_t*)0x7fff00201fa6 = 0x0;
    *(uint8_t*)0x7fff00201fa5 = 0x0;
    *(uint8_t*)0x7fff00201fa4 = 0x0;
    *(uint8_t*)0x7fff00201fa3 = 0x0;
    *(uint8_t*)0x7fff00201fa2 = 0x0;
    *(uint8_t*)0x7fff00201fa1 = 0x0;
    *(uint128_t*)0x7fff00201fa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00201fbf = 0x0;
    *(uint8_t*)0x7fff00201fbe = 0x0;
    *(uint8_t*)0x7fff00201fbd = 0x0;
    *(uint8_t*)0x7fff00201fbc = 0x0;
    *(uint8_t*)0x7fff00201fbb = 0x0;
    *(uint8_t*)0x7fff00201fba = 0x0;
    *(uint8_t*)0x7fff00201fb9 = 0x0;
    *(uint8_t*)0x7fff00201fb8 = 0x0;
    *(uint8_t*)0x7fff00201fb7 = 0x0;
    *(uint8_t*)0x7fff00201fb6 = 0x0;
    *(uint8_t*)0x7fff00201fb5 = 0x0;
    *(uint8_t*)0x7fff00201fb4 = 0x0;
    *(uint8_t*)0x7fff00201fb3 = 0x0;
    *(uint8_t*)0x7fff00201fb2 = 0x0;
    *(uint8_t*)0x7fff00201fb1 = 0x0;
    *(uint128_t*)0x7fff00201fb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t474;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00201fcf = 0x0;
    *(uint8_t*)0x7fff00201fce = 0x0;
    *(uint8_t*)0x7fff00201fcd = 0x0;
    *(uint8_t*)0x7fff00201fcc = 0x0;
    *(uint8_t*)0x7fff00201fcb = 0x0;
    *(uint8_t*)0x7fff00201fca = 0x0;
    *(uint8_t*)0x7fff00201fc9 = 0x0;
    *(uint8_t*)0x7fff00201fc8 = 0x0;
    *(uint8_t*)0x7fff00201fc7 = 0x0;
    *(uint8_t*)0x7fff00201fc6 = 0x0;
    *(uint8_t*)0x7fff00201fc5 = 0x0;
    *(uint8_t*)0x7fff00201fc4 = 0x0;
    *(uint8_t*)0x7fff00201fc3 = 0x0;
    *(uint8_t*)0x7fff00201fc2 = 0x0;
    *(uint8_t*)0x7fff00201fc1 = 0x0;
    *(uint128_t*)0x7fff00201fc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00201fdf = 0x0;
    *(uint8_t*)0x7fff00201fde = 0x0;
    *(uint8_t*)0x7fff00201fdd = 0x0;
    *(uint8_t*)0x7fff00201fdc = 0x0;
    *(uint8_t*)0x7fff00201fdb = 0x0;
    *(uint8_t*)0x7fff00201fda = 0x0;
    *(uint8_t*)0x7fff00201fd9 = 0x0;
    *(uint8_t*)0x7fff00201fd8 = 0x0;
    *(uint8_t*)0x7fff00201fd7 = 0x0;
    *(uint8_t*)0x7fff00201fd6 = 0x0;
    *(uint8_t*)0x7fff00201fd5 = 0x0;
    *(uint8_t*)0x7fff00201fd4 = 0x0;
    *(uint8_t*)0x7fff00201fd3 = 0x0;
    *(uint8_t*)0x7fff00201fd2 = 0x0;
    *(uint8_t*)0x7fff00201fd1 = 0x0;
    *(uint128_t*)0x7fff00201fd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00201fef = 0x0;
    *(uint8_t*)0x7fff00201fee = 0x0;
    *(uint8_t*)0x7fff00201fed = 0x0;
    *(uint8_t*)0x7fff00201fec = 0x0;
    *(uint8_t*)0x7fff00201feb = 0x0;
    *(uint8_t*)0x7fff00201fea = 0x0;
    *(uint8_t*)0x7fff00201fe9 = 0x0;
    *(uint8_t*)0x7fff00201fe8 = 0x0;
    *(uint8_t*)0x7fff00201fe7 = 0x0;
    *(uint8_t*)0x7fff00201fe6 = 0x0;
    *(uint8_t*)0x7fff00201fe5 = 0x0;
    *(uint8_t*)0x7fff00201fe4 = 0x0;
    *(uint8_t*)0x7fff00201fe3 = 0x0;
    *(uint8_t*)0x7fff00201fe2 = 0x0;
    *(uint8_t*)0x7fff00201fe1 = 0x0;
    *(uint128_t*)0x7fff00201fe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00201fff = 0x0;
    *(uint8_t*)0x7fff00201ffe = 0x0;
    *(uint8_t*)0x7fff00201ffd = 0x0;
    *(uint8_t*)0x7fff00201ffc = 0x0;
    *(uint8_t*)0x7fff00201ffb = 0x0;
    *(uint8_t*)0x7fff00201ffa = 0x0;
    *(uint8_t*)0x7fff00201ff9 = 0x0;
    *(uint8_t*)0x7fff00201ff8 = 0x0;
    *(uint8_t*)0x7fff00201ff7 = 0x0;
    *(uint8_t*)0x7fff00201ff6 = 0x0;
    *(uint8_t*)0x7fff00201ff5 = 0x0;
    *(uint8_t*)0x7fff00201ff4 = 0x0;
    *(uint8_t*)0x7fff00201ff3 = 0x0;
    *(uint8_t*)0x7fff00201ff2 = 0x0;
    *(uint8_t*)0x7fff00201ff1 = 0x0;
    *(uint128_t*)0x7fff00201ff0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020200f = 0x0;
    *(uint8_t*)0x7fff0020200e = 0x0;
    *(uint8_t*)0x7fff0020200d = 0x0;
    *(uint8_t*)0x7fff0020200c = 0x0;
    *(uint8_t*)0x7fff0020200b = 0x0;
    *(uint8_t*)0x7fff0020200a = 0x0;
    *(uint8_t*)0x7fff00202009 = 0x0;
    *(uint8_t*)0x7fff00202008 = 0x0;
    *(uint8_t*)0x7fff00202007 = 0x0;
    *(uint8_t*)0x7fff00202006 = 0x0;
    *(uint8_t*)0x7fff00202005 = 0x0;
    *(uint8_t*)0x7fff00202004 = 0x0;
    *(uint8_t*)0x7fff00202003 = 0x0;
    *(uint8_t*)0x7fff00202002 = 0x0;
    *(uint8_t*)0x7fff00202001 = 0x0;
    *(uint128_t*)0x7fff00202000 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020201f = 0x0;
    *(uint8_t*)0x7fff0020201e = 0x0;
    *(uint8_t*)0x7fff0020201d = 0x0;
    *(uint8_t*)0x7fff0020201c = 0x0;
    *(uint8_t*)0x7fff0020201b = 0x0;
    *(uint8_t*)0x7fff0020201a = 0x0;
    *(uint8_t*)0x7fff00202019 = 0x0;
    *(uint8_t*)0x7fff00202018 = 0x0;
    *(uint8_t*)0x7fff00202017 = 0x0;
    *(uint8_t*)0x7fff00202016 = 0x0;
    *(uint8_t*)0x7fff00202015 = 0x0;
    *(uint8_t*)0x7fff00202014 = 0x0;
    *(uint8_t*)0x7fff00202013 = 0x0;
    *(uint8_t*)0x7fff00202012 = 0x0;
    *(uint8_t*)0x7fff00202011 = 0x0;
    *(uint128_t*)0x7fff00202010 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020202f = 0x0;
    *(uint8_t*)0x7fff0020202e = 0x0;
    *(uint8_t*)0x7fff0020202d = 0x0;
    *(uint8_t*)0x7fff0020202c = 0x0;
    *(uint8_t*)0x7fff0020202b = 0x0;
    *(uint8_t*)0x7fff0020202a = 0x0;
    *(uint8_t*)0x7fff00202029 = 0x0;
    *(uint8_t*)0x7fff00202028 = 0x0;
    *(uint8_t*)0x7fff00202027 = 0x0;
    *(uint8_t*)0x7fff00202026 = 0x0;
    *(uint8_t*)0x7fff00202025 = 0x0;
    *(uint8_t*)0x7fff00202024 = 0x0;
    *(uint8_t*)0x7fff00202023 = 0x0;
    *(uint8_t*)0x7fff00202022 = 0x0;
    *(uint8_t*)0x7fff00202021 = 0x0;
    *(uint128_t*)0x7fff00202020 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020203f = 0x0;
    *(uint8_t*)0x7fff0020203e = 0x0;
    *(uint8_t*)0x7fff0020203d = 0x0;
    *(uint8_t*)0x7fff0020203c = 0x0;
    *(uint8_t*)0x7fff0020203b = 0x0;
    *(uint8_t*)0x7fff0020203a = 0x0;
    *(uint8_t*)0x7fff00202039 = 0x0;
    *(uint8_t*)0x7fff00202038 = 0x0;
    *(uint8_t*)0x7fff00202037 = 0x0;
    *(uint8_t*)0x7fff00202036 = 0x0;
    *(uint8_t*)0x7fff00202035 = 0x0;
    *(uint8_t*)0x7fff00202034 = 0x0;
    *(uint8_t*)0x7fff00202033 = 0x0;
    *(uint8_t*)0x7fff00202032 = 0x0;
    *(uint8_t*)0x7fff00202031 = 0x0;
    *(uint128_t*)0x7fff00202030 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t476;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020204f = 0x0;
    *(uint8_t*)0x7fff0020204e = 0x0;
    *(uint8_t*)0x7fff0020204d = 0x0;
    *(uint8_t*)0x7fff0020204c = 0x0;
    *(uint8_t*)0x7fff0020204b = 0x0;
    *(uint8_t*)0x7fff0020204a = 0x0;
    *(uint8_t*)0x7fff00202049 = 0x0;
    *(uint8_t*)0x7fff00202048 = 0x0;
    *(uint8_t*)0x7fff00202047 = 0x0;
    *(uint8_t*)0x7fff00202046 = 0x0;
    *(uint8_t*)0x7fff00202045 = 0x0;
    *(uint8_t*)0x7fff00202044 = 0x0;
    *(uint8_t*)0x7fff00202043 = 0x0;
    *(uint8_t*)0x7fff00202042 = 0x0;
    *(uint8_t*)0x7fff00202041 = 0x0;
    *(uint128_t*)0x7fff00202040 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020205f = 0x0;
    *(uint8_t*)0x7fff0020205e = 0x0;
    *(uint8_t*)0x7fff0020205d = 0x0;
    *(uint8_t*)0x7fff0020205c = 0x0;
    *(uint8_t*)0x7fff0020205b = 0x0;
    *(uint8_t*)0x7fff0020205a = 0x0;
    *(uint8_t*)0x7fff00202059 = 0x0;
    *(uint8_t*)0x7fff00202058 = 0x0;
    *(uint8_t*)0x7fff00202057 = 0x0;
    *(uint8_t*)0x7fff00202056 = 0x0;
    *(uint8_t*)0x7fff00202055 = 0x0;
    *(uint8_t*)0x7fff00202054 = 0x0;
    *(uint8_t*)0x7fff00202053 = 0x0;
    *(uint8_t*)0x7fff00202052 = 0x0;
    *(uint8_t*)0x7fff00202051 = 0x0;
    *(uint128_t*)0x7fff00202050 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020206f = 0x0;
    *(uint8_t*)0x7fff0020206e = 0x0;
    *(uint8_t*)0x7fff0020206d = 0x0;
    *(uint8_t*)0x7fff0020206c = 0x0;
    *(uint8_t*)0x7fff0020206b = 0x0;
    *(uint8_t*)0x7fff0020206a = 0x0;
    *(uint8_t*)0x7fff00202069 = 0x0;
    *(uint8_t*)0x7fff00202068 = 0x0;
    *(uint8_t*)0x7fff00202067 = 0x0;
    *(uint8_t*)0x7fff00202066 = 0x0;
    *(uint8_t*)0x7fff00202065 = 0x0;
    *(uint8_t*)0x7fff00202064 = 0x0;
    *(uint8_t*)0x7fff00202063 = 0x0;
    *(uint8_t*)0x7fff00202062 = 0x0;
    *(uint8_t*)0x7fff00202061 = 0x0;
    *(uint128_t*)0x7fff00202060 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020207f = 0x0;
    *(uint8_t*)0x7fff0020207e = 0x0;
    *(uint8_t*)0x7fff0020207d = 0x0;
    *(uint8_t*)0x7fff0020207c = 0x0;
    *(uint8_t*)0x7fff0020207b = 0x0;
    *(uint8_t*)0x7fff0020207a = 0x0;
    *(uint8_t*)0x7fff00202079 = 0x0;
    *(uint8_t*)0x7fff00202078 = 0x0;
    *(uint8_t*)0x7fff00202077 = 0x0;
    *(uint8_t*)0x7fff00202076 = 0x0;
    *(uint8_t*)0x7fff00202075 = 0x0;
    *(uint8_t*)0x7fff00202074 = 0x0;
    *(uint8_t*)0x7fff00202073 = 0x0;
    *(uint8_t*)0x7fff00202072 = 0x0;
    *(uint8_t*)0x7fff00202071 = 0x0;
    *(uint128_t*)0x7fff00202070 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020208f = 0x0;
    *(uint8_t*)0x7fff0020208e = 0x0;
    *(uint8_t*)0x7fff0020208d = 0x0;
    *(uint8_t*)0x7fff0020208c = 0x0;
    *(uint8_t*)0x7fff0020208b = 0x0;
    *(uint8_t*)0x7fff0020208a = 0x0;
    *(uint8_t*)0x7fff00202089 = 0x0;
    *(uint8_t*)0x7fff00202088 = 0x0;
    *(uint8_t*)0x7fff00202087 = 0x0;
    *(uint8_t*)0x7fff00202086 = 0x0;
    *(uint8_t*)0x7fff00202085 = 0x0;
    *(uint8_t*)0x7fff00202084 = 0x0;
    *(uint8_t*)0x7fff00202083 = 0x0;
    *(uint8_t*)0x7fff00202082 = 0x0;
    *(uint8_t*)0x7fff00202081 = 0x0;
    *(uint128_t*)0x7fff00202080 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020209f = 0x0;
    *(uint8_t*)0x7fff0020209e = 0x0;
    *(uint8_t*)0x7fff0020209d = 0x0;
    *(uint8_t*)0x7fff0020209c = 0x0;
    *(uint8_t*)0x7fff0020209b = 0x0;
    *(uint8_t*)0x7fff0020209a = 0x0;
    *(uint8_t*)0x7fff00202099 = 0x0;
    *(uint8_t*)0x7fff00202098 = 0x0;
    *(uint8_t*)0x7fff00202097 = 0x0;
    *(uint8_t*)0x7fff00202096 = 0x0;
    *(uint8_t*)0x7fff00202095 = 0x0;
    *(uint8_t*)0x7fff00202094 = 0x0;
    *(uint8_t*)0x7fff00202093 = 0x0;
    *(uint8_t*)0x7fff00202092 = 0x0;
    *(uint8_t*)0x7fff00202091 = 0x0;
    *(uint128_t*)0x7fff00202090 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002020af = 0x0;
    *(uint8_t*)0x7fff002020ae = 0x0;
    *(uint8_t*)0x7fff002020ad = 0x0;
    *(uint8_t*)0x7fff002020ac = 0x0;
    *(uint8_t*)0x7fff002020ab = 0x0;
    *(uint8_t*)0x7fff002020aa = 0x0;
    *(uint8_t*)0x7fff002020a9 = 0x0;
    *(uint8_t*)0x7fff002020a8 = 0x0;
    *(uint8_t*)0x7fff002020a7 = 0x0;
    *(uint8_t*)0x7fff002020a6 = 0x0;
    *(uint8_t*)0x7fff002020a5 = 0x0;
    *(uint8_t*)0x7fff002020a4 = 0x0;
    *(uint8_t*)0x7fff002020a3 = 0x0;
    *(uint8_t*)0x7fff002020a2 = 0x0;
    *(uint8_t*)0x7fff002020a1 = 0x0;
    *(uint128_t*)0x7fff002020a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002020bf = 0x0;
    *(uint8_t*)0x7fff002020be = 0x0;
    *(uint8_t*)0x7fff002020bd = 0x0;
    *(uint8_t*)0x7fff002020bc = 0x0;
    *(uint8_t*)0x7fff002020bb = 0x0;
    *(uint8_t*)0x7fff002020ba = 0x0;
    *(uint8_t*)0x7fff002020b9 = 0x0;
    *(uint8_t*)0x7fff002020b8 = 0x0;
    *(uint8_t*)0x7fff002020b7 = 0x0;
    *(uint8_t*)0x7fff002020b6 = 0x0;
    *(uint8_t*)0x7fff002020b5 = 0x0;
    *(uint8_t*)0x7fff002020b4 = 0x0;
    *(uint8_t*)0x7fff002020b3 = 0x0;
    *(uint8_t*)0x7fff002020b2 = 0x0;
    *(uint8_t*)0x7fff002020b1 = 0x0;
    *(uint128_t*)0x7fff002020b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t478;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002020cf = 0x0;
    *(uint8_t*)0x7fff002020ce = 0x0;
    *(uint8_t*)0x7fff002020cd = 0x0;
    *(uint8_t*)0x7fff002020cc = 0x0;
    *(uint8_t*)0x7fff002020cb = 0x0;
    *(uint8_t*)0x7fff002020ca = 0x0;
    *(uint8_t*)0x7fff002020c9 = 0x0;
    *(uint8_t*)0x7fff002020c8 = 0x0;
    *(uint8_t*)0x7fff002020c7 = 0x0;
    *(uint8_t*)0x7fff002020c6 = 0x0;
    *(uint8_t*)0x7fff002020c5 = 0x0;
    *(uint8_t*)0x7fff002020c4 = 0x0;
    *(uint8_t*)0x7fff002020c3 = 0x0;
    *(uint8_t*)0x7fff002020c2 = 0x0;
    *(uint8_t*)0x7fff002020c1 = 0x0;
    *(uint128_t*)0x7fff002020c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002020df = 0x0;
    *(uint8_t*)0x7fff002020de = 0x0;
    *(uint8_t*)0x7fff002020dd = 0x0;
    *(uint8_t*)0x7fff002020dc = 0x0;
    *(uint8_t*)0x7fff002020db = 0x0;
    *(uint8_t*)0x7fff002020da = 0x0;
    *(uint8_t*)0x7fff002020d9 = 0x0;
    *(uint8_t*)0x7fff002020d8 = 0x0;
    *(uint8_t*)0x7fff002020d7 = 0x0;
    *(uint8_t*)0x7fff002020d6 = 0x0;
    *(uint8_t*)0x7fff002020d5 = 0x0;
    *(uint8_t*)0x7fff002020d4 = 0x0;
    *(uint8_t*)0x7fff002020d3 = 0x0;
    *(uint8_t*)0x7fff002020d2 = 0x0;
    *(uint8_t*)0x7fff002020d1 = 0x0;
    *(uint128_t*)0x7fff002020d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002020ef = 0x0;
    *(uint8_t*)0x7fff002020ee = 0x0;
    *(uint8_t*)0x7fff002020ed = 0x0;
    *(uint8_t*)0x7fff002020ec = 0x0;
    *(uint8_t*)0x7fff002020eb = 0x0;
    *(uint8_t*)0x7fff002020ea = 0x0;
    *(uint8_t*)0x7fff002020e9 = 0x0;
    *(uint8_t*)0x7fff002020e8 = 0x0;
    *(uint8_t*)0x7fff002020e7 = 0x0;
    *(uint8_t*)0x7fff002020e6 = 0x0;
    *(uint8_t*)0x7fff002020e5 = 0x0;
    *(uint8_t*)0x7fff002020e4 = 0x0;
    *(uint8_t*)0x7fff002020e3 = 0x0;
    *(uint8_t*)0x7fff002020e2 = 0x0;
    *(uint8_t*)0x7fff002020e1 = 0x0;
    *(uint128_t*)0x7fff002020e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002020ff = 0x0;
    *(uint8_t*)0x7fff002020fe = 0x0;
    *(uint8_t*)0x7fff002020fd = 0x0;
    *(uint8_t*)0x7fff002020fc = 0x0;
    *(uint8_t*)0x7fff002020fb = 0x0;
    *(uint8_t*)0x7fff002020fa = 0x0;
    *(uint8_t*)0x7fff002020f9 = 0x0;
    *(uint8_t*)0x7fff002020f8 = 0x0;
    *(uint8_t*)0x7fff002020f7 = 0x0;
    *(uint8_t*)0x7fff002020f6 = 0x0;
    *(uint8_t*)0x7fff002020f5 = 0x0;
    *(uint8_t*)0x7fff002020f4 = 0x0;
    *(uint8_t*)0x7fff002020f3 = 0x0;
    *(uint8_t*)0x7fff002020f2 = 0x0;
    *(uint8_t*)0x7fff002020f1 = 0x0;
    *(uint128_t*)0x7fff002020f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020210f = 0x0;
    *(uint8_t*)0x7fff0020210e = 0x0;
    *(uint8_t*)0x7fff0020210d = 0x0;
    *(uint8_t*)0x7fff0020210c = 0x0;
    *(uint8_t*)0x7fff0020210b = 0x0;
    *(uint8_t*)0x7fff0020210a = 0x0;
    *(uint8_t*)0x7fff00202109 = 0x0;
    *(uint8_t*)0x7fff00202108 = 0x0;
    *(uint8_t*)0x7fff00202107 = 0x0;
    *(uint8_t*)0x7fff00202106 = 0x0;
    *(uint8_t*)0x7fff00202105 = 0x0;
    *(uint8_t*)0x7fff00202104 = 0x0;
    *(uint8_t*)0x7fff00202103 = 0x0;
    *(uint8_t*)0x7fff00202102 = 0x0;
    *(uint8_t*)0x7fff00202101 = 0x0;
    *(uint128_t*)0x7fff00202100 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020211f = 0x0;
    *(uint8_t*)0x7fff0020211e = 0x0;
    *(uint8_t*)0x7fff0020211d = 0x0;
    *(uint8_t*)0x7fff0020211c = 0x0;
    *(uint8_t*)0x7fff0020211b = 0x0;
    *(uint8_t*)0x7fff0020211a = 0x0;
    *(uint8_t*)0x7fff00202119 = 0x0;
    *(uint8_t*)0x7fff00202118 = 0x0;
    *(uint8_t*)0x7fff00202117 = 0x0;
    *(uint8_t*)0x7fff00202116 = 0x0;
    *(uint8_t*)0x7fff00202115 = 0x0;
    *(uint8_t*)0x7fff00202114 = 0x0;
    *(uint8_t*)0x7fff00202113 = 0x0;
    *(uint8_t*)0x7fff00202112 = 0x0;
    *(uint8_t*)0x7fff00202111 = 0x0;
    *(uint128_t*)0x7fff00202110 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020212f = 0x0;
    *(uint8_t*)0x7fff0020212e = 0x0;
    *(uint8_t*)0x7fff0020212d = 0x0;
    *(uint8_t*)0x7fff0020212c = 0x0;
    *(uint8_t*)0x7fff0020212b = 0x0;
    *(uint8_t*)0x7fff0020212a = 0x0;
    *(uint8_t*)0x7fff00202129 = 0x0;
    *(uint8_t*)0x7fff00202128 = 0x0;
    *(uint8_t*)0x7fff00202127 = 0x0;
    *(uint8_t*)0x7fff00202126 = 0x0;
    *(uint8_t*)0x7fff00202125 = 0x0;
    *(uint8_t*)0x7fff00202124 = 0x0;
    *(uint8_t*)0x7fff00202123 = 0x0;
    *(uint8_t*)0x7fff00202122 = 0x0;
    *(uint8_t*)0x7fff00202121 = 0x0;
    *(uint128_t*)0x7fff00202120 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020213f = 0x0;
    *(uint8_t*)0x7fff0020213e = 0x0;
    *(uint8_t*)0x7fff0020213d = 0x0;
    *(uint8_t*)0x7fff0020213c = 0x0;
    *(uint8_t*)0x7fff0020213b = 0x0;
    *(uint8_t*)0x7fff0020213a = 0x0;
    *(uint8_t*)0x7fff00202139 = 0x0;
    *(uint8_t*)0x7fff00202138 = 0x0;
    *(uint8_t*)0x7fff00202137 = 0x0;
    *(uint8_t*)0x7fff00202136 = 0x0;
    *(uint8_t*)0x7fff00202135 = 0x0;
    *(uint8_t*)0x7fff00202134 = 0x0;
    *(uint8_t*)0x7fff00202133 = 0x0;
    *(uint8_t*)0x7fff00202132 = 0x0;
    *(uint8_t*)0x7fff00202131 = 0x0;
    *(uint128_t*)0x7fff00202130 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t480;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020214f = 0x0;
    *(uint8_t*)0x7fff0020214e = 0x0;
    *(uint8_t*)0x7fff0020214d = 0x0;
    *(uint8_t*)0x7fff0020214c = 0x0;
    *(uint8_t*)0x7fff0020214b = 0x0;
    *(uint8_t*)0x7fff0020214a = 0x0;
    *(uint8_t*)0x7fff00202149 = 0x0;
    *(uint8_t*)0x7fff00202148 = 0x0;
    *(uint8_t*)0x7fff00202147 = 0x0;
    *(uint8_t*)0x7fff00202146 = 0x0;
    *(uint8_t*)0x7fff00202145 = 0x0;
    *(uint8_t*)0x7fff00202144 = 0x0;
    *(uint8_t*)0x7fff00202143 = 0x0;
    *(uint8_t*)0x7fff00202142 = 0x0;
    *(uint8_t*)0x7fff00202141 = 0x0;
    *(uint128_t*)0x7fff00202140 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020215f = 0x0;
    *(uint8_t*)0x7fff0020215e = 0x0;
    *(uint8_t*)0x7fff0020215d = 0x0;
    *(uint8_t*)0x7fff0020215c = 0x0;
    *(uint8_t*)0x7fff0020215b = 0x0;
    *(uint8_t*)0x7fff0020215a = 0x0;
    *(uint8_t*)0x7fff00202159 = 0x0;
    *(uint8_t*)0x7fff00202158 = 0x0;
    *(uint8_t*)0x7fff00202157 = 0x0;
    *(uint8_t*)0x7fff00202156 = 0x0;
    *(uint8_t*)0x7fff00202155 = 0x0;
    *(uint8_t*)0x7fff00202154 = 0x0;
    *(uint8_t*)0x7fff00202153 = 0x0;
    *(uint8_t*)0x7fff00202152 = 0x0;
    *(uint8_t*)0x7fff00202151 = 0x0;
    *(uint128_t*)0x7fff00202150 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020216f = 0x0;
    *(uint8_t*)0x7fff0020216e = 0x0;
    *(uint8_t*)0x7fff0020216d = 0x0;
    *(uint8_t*)0x7fff0020216c = 0x0;
    *(uint8_t*)0x7fff0020216b = 0x0;
    *(uint8_t*)0x7fff0020216a = 0x0;
    *(uint8_t*)0x7fff00202169 = 0x0;
    *(uint8_t*)0x7fff00202168 = 0x0;
    *(uint8_t*)0x7fff00202167 = 0x0;
    *(uint8_t*)0x7fff00202166 = 0x0;
    *(uint8_t*)0x7fff00202165 = 0x0;
    *(uint8_t*)0x7fff00202164 = 0x0;
    *(uint8_t*)0x7fff00202163 = 0x0;
    *(uint8_t*)0x7fff00202162 = 0x0;
    *(uint8_t*)0x7fff00202161 = 0x0;
    *(uint128_t*)0x7fff00202160 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020217f = 0x0;
    *(uint8_t*)0x7fff0020217e = 0x0;
    *(uint8_t*)0x7fff0020217d = 0x0;
    *(uint8_t*)0x7fff0020217c = 0x0;
    *(uint8_t*)0x7fff0020217b = 0x0;
    *(uint8_t*)0x7fff0020217a = 0x0;
    *(uint8_t*)0x7fff00202179 = 0x0;
    *(uint8_t*)0x7fff00202178 = 0x0;
    *(uint8_t*)0x7fff00202177 = 0x0;
    *(uint8_t*)0x7fff00202176 = 0x0;
    *(uint8_t*)0x7fff00202175 = 0x0;
    *(uint8_t*)0x7fff00202174 = 0x0;
    *(uint8_t*)0x7fff00202173 = 0x0;
    *(uint8_t*)0x7fff00202172 = 0x0;
    *(uint8_t*)0x7fff00202171 = 0x0;
    *(uint128_t*)0x7fff00202170 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020218f = 0x0;
    *(uint8_t*)0x7fff0020218e = 0x0;
    *(uint8_t*)0x7fff0020218d = 0x0;
    *(uint8_t*)0x7fff0020218c = 0x0;
    *(uint8_t*)0x7fff0020218b = 0x0;
    *(uint8_t*)0x7fff0020218a = 0x0;
    *(uint8_t*)0x7fff00202189 = 0x0;
    *(uint8_t*)0x7fff00202188 = 0x0;
    *(uint8_t*)0x7fff00202187 = 0x0;
    *(uint8_t*)0x7fff00202186 = 0x0;
    *(uint8_t*)0x7fff00202185 = 0x0;
    *(uint8_t*)0x7fff00202184 = 0x0;
    *(uint8_t*)0x7fff00202183 = 0x0;
    *(uint8_t*)0x7fff00202182 = 0x0;
    *(uint8_t*)0x7fff00202181 = 0x0;
    *(uint128_t*)0x7fff00202180 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020219f = 0x0;
    *(uint8_t*)0x7fff0020219e = 0x0;
    *(uint8_t*)0x7fff0020219d = 0x0;
    *(uint8_t*)0x7fff0020219c = 0x0;
    *(uint8_t*)0x7fff0020219b = 0x0;
    *(uint8_t*)0x7fff0020219a = 0x0;
    *(uint8_t*)0x7fff00202199 = 0x0;
    *(uint8_t*)0x7fff00202198 = 0x0;
    *(uint8_t*)0x7fff00202197 = 0x0;
    *(uint8_t*)0x7fff00202196 = 0x0;
    *(uint8_t*)0x7fff00202195 = 0x0;
    *(uint8_t*)0x7fff00202194 = 0x0;
    *(uint8_t*)0x7fff00202193 = 0x0;
    *(uint8_t*)0x7fff00202192 = 0x0;
    *(uint8_t*)0x7fff00202191 = 0x0;
    *(uint128_t*)0x7fff00202190 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002021af = 0x0;
    *(uint8_t*)0x7fff002021ae = 0x0;
    *(uint8_t*)0x7fff002021ad = 0x0;
    *(uint8_t*)0x7fff002021ac = 0x0;
    *(uint8_t*)0x7fff002021ab = 0x0;
    *(uint8_t*)0x7fff002021aa = 0x0;
    *(uint8_t*)0x7fff002021a9 = 0x0;
    *(uint8_t*)0x7fff002021a8 = 0x0;
    *(uint8_t*)0x7fff002021a7 = 0x0;
    *(uint8_t*)0x7fff002021a6 = 0x0;
    *(uint8_t*)0x7fff002021a5 = 0x0;
    *(uint8_t*)0x7fff002021a4 = 0x0;
    *(uint8_t*)0x7fff002021a3 = 0x0;
    *(uint8_t*)0x7fff002021a2 = 0x0;
    *(uint8_t*)0x7fff002021a1 = 0x0;
    *(uint128_t*)0x7fff002021a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002021bf = 0x0;
    *(uint8_t*)0x7fff002021be = 0x0;
    *(uint8_t*)0x7fff002021bd = 0x0;
    *(uint8_t*)0x7fff002021bc = 0x0;
    *(uint8_t*)0x7fff002021bb = 0x0;
    *(uint8_t*)0x7fff002021ba = 0x0;
    *(uint8_t*)0x7fff002021b9 = 0x0;
    *(uint8_t*)0x7fff002021b8 = 0x0;
    *(uint8_t*)0x7fff002021b7 = 0x0;
    *(uint8_t*)0x7fff002021b6 = 0x0;
    *(uint8_t*)0x7fff002021b5 = 0x0;
    *(uint8_t*)0x7fff002021b4 = 0x0;
    *(uint8_t*)0x7fff002021b3 = 0x0;
    *(uint8_t*)0x7fff002021b2 = 0x0;
    *(uint8_t*)0x7fff002021b1 = 0x0;
    *(uint128_t*)0x7fff002021b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t482;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002021cf = 0x0;
    *(uint8_t*)0x7fff002021ce = 0x0;
    *(uint8_t*)0x7fff002021cd = 0x0;
    *(uint8_t*)0x7fff002021cc = 0x0;
    *(uint8_t*)0x7fff002021cb = 0x0;
    *(uint8_t*)0x7fff002021ca = 0x0;
    *(uint8_t*)0x7fff002021c9 = 0x0;
    *(uint8_t*)0x7fff002021c8 = 0x0;
    *(uint8_t*)0x7fff002021c7 = 0x0;
    *(uint8_t*)0x7fff002021c6 = 0x0;
    *(uint8_t*)0x7fff002021c5 = 0x0;
    *(uint8_t*)0x7fff002021c4 = 0x0;
    *(uint8_t*)0x7fff002021c3 = 0x0;
    *(uint8_t*)0x7fff002021c2 = 0x0;
    *(uint8_t*)0x7fff002021c1 = 0x0;
    *(uint128_t*)0x7fff002021c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002021df = 0x0;
    *(uint8_t*)0x7fff002021de = 0x0;
    *(uint8_t*)0x7fff002021dd = 0x0;
    *(uint8_t*)0x7fff002021dc = 0x0;
    *(uint8_t*)0x7fff002021db = 0x0;
    *(uint8_t*)0x7fff002021da = 0x0;
    *(uint8_t*)0x7fff002021d9 = 0x0;
    *(uint8_t*)0x7fff002021d8 = 0x0;
    *(uint8_t*)0x7fff002021d7 = 0x0;
    *(uint8_t*)0x7fff002021d6 = 0x0;
    *(uint8_t*)0x7fff002021d5 = 0x0;
    *(uint8_t*)0x7fff002021d4 = 0x0;
    *(uint8_t*)0x7fff002021d3 = 0x0;
    *(uint8_t*)0x7fff002021d2 = 0x0;
    *(uint8_t*)0x7fff002021d1 = 0x0;
    *(uint128_t*)0x7fff002021d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002021ef = 0x0;
    *(uint8_t*)0x7fff002021ee = 0x0;
    *(uint8_t*)0x7fff002021ed = 0x0;
    *(uint8_t*)0x7fff002021ec = 0x0;
    *(uint8_t*)0x7fff002021eb = 0x0;
    *(uint8_t*)0x7fff002021ea = 0x0;
    *(uint8_t*)0x7fff002021e9 = 0x0;
    *(uint8_t*)0x7fff002021e8 = 0x0;
    *(uint8_t*)0x7fff002021e7 = 0x0;
    *(uint8_t*)0x7fff002021e6 = 0x0;
    *(uint8_t*)0x7fff002021e5 = 0x0;
    *(uint8_t*)0x7fff002021e4 = 0x0;
    *(uint8_t*)0x7fff002021e3 = 0x0;
    *(uint8_t*)0x7fff002021e2 = 0x0;
    *(uint8_t*)0x7fff002021e1 = 0x0;
    *(uint128_t*)0x7fff002021e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002021ff = 0x0;
    *(uint8_t*)0x7fff002021fe = 0x0;
    *(uint8_t*)0x7fff002021fd = 0x0;
    *(uint8_t*)0x7fff002021fc = 0x0;
    *(uint8_t*)0x7fff002021fb = 0x0;
    *(uint8_t*)0x7fff002021fa = 0x0;
    *(uint8_t*)0x7fff002021f9 = 0x0;
    *(uint8_t*)0x7fff002021f8 = 0x0;
    *(uint8_t*)0x7fff002021f7 = 0x0;
    *(uint8_t*)0x7fff002021f6 = 0x0;
    *(uint8_t*)0x7fff002021f5 = 0x0;
    *(uint8_t*)0x7fff002021f4 = 0x0;
    *(uint8_t*)0x7fff002021f3 = 0x0;
    *(uint8_t*)0x7fff002021f2 = 0x0;
    *(uint8_t*)0x7fff002021f1 = 0x0;
    *(uint128_t*)0x7fff002021f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020220f = 0x0;
    *(uint8_t*)0x7fff0020220e = 0x0;
    *(uint8_t*)0x7fff0020220d = 0x0;
    *(uint8_t*)0x7fff0020220c = 0x0;
    *(uint8_t*)0x7fff0020220b = 0x0;
    *(uint8_t*)0x7fff0020220a = 0x0;
    *(uint8_t*)0x7fff00202209 = 0x0;
    *(uint8_t*)0x7fff00202208 = 0x0;
    *(uint8_t*)0x7fff00202207 = 0x0;
    *(uint8_t*)0x7fff00202206 = 0x0;
    *(uint8_t*)0x7fff00202205 = 0x0;
    *(uint8_t*)0x7fff00202204 = 0x0;
    *(uint8_t*)0x7fff00202203 = 0x0;
    *(uint8_t*)0x7fff00202202 = 0x0;
    *(uint8_t*)0x7fff00202201 = 0x0;
    *(uint128_t*)0x7fff00202200 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020221f = 0x0;
    *(uint8_t*)0x7fff0020221e = 0x0;
    *(uint8_t*)0x7fff0020221d = 0x0;
    *(uint8_t*)0x7fff0020221c = 0x0;
    *(uint8_t*)0x7fff0020221b = 0x0;
    *(uint8_t*)0x7fff0020221a = 0x0;
    *(uint8_t*)0x7fff00202219 = 0x0;
    *(uint8_t*)0x7fff00202218 = 0x0;
    *(uint8_t*)0x7fff00202217 = 0x0;
    *(uint8_t*)0x7fff00202216 = 0x0;
    *(uint8_t*)0x7fff00202215 = 0x0;
    *(uint8_t*)0x7fff00202214 = 0x0;
    *(uint8_t*)0x7fff00202213 = 0x0;
    *(uint8_t*)0x7fff00202212 = 0x0;
    *(uint8_t*)0x7fff00202211 = 0x0;
    *(uint128_t*)0x7fff00202210 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020222f = 0x0;
    *(uint8_t*)0x7fff0020222e = 0x0;
    *(uint8_t*)0x7fff0020222d = 0x0;
    *(uint8_t*)0x7fff0020222c = 0x0;
    *(uint8_t*)0x7fff0020222b = 0x0;
    *(uint8_t*)0x7fff0020222a = 0x0;
    *(uint8_t*)0x7fff00202229 = 0x0;
    *(uint8_t*)0x7fff00202228 = 0x0;
    *(uint8_t*)0x7fff00202227 = 0x0;
    *(uint8_t*)0x7fff00202226 = 0x0;
    *(uint8_t*)0x7fff00202225 = 0x0;
    *(uint8_t*)0x7fff00202224 = 0x0;
    *(uint8_t*)0x7fff00202223 = 0x0;
    *(uint8_t*)0x7fff00202222 = 0x0;
    *(uint8_t*)0x7fff00202221 = 0x0;
    *(uint128_t*)0x7fff00202220 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020223f = 0x0;
    *(uint8_t*)0x7fff0020223e = 0x0;
    *(uint8_t*)0x7fff0020223d = 0x0;
    *(uint8_t*)0x7fff0020223c = 0x0;
    *(uint8_t*)0x7fff0020223b = 0x0;
    *(uint8_t*)0x7fff0020223a = 0x0;
    *(uint8_t*)0x7fff00202239 = 0x0;
    *(uint8_t*)0x7fff00202238 = 0x0;
    *(uint8_t*)0x7fff00202237 = 0x0;
    *(uint8_t*)0x7fff00202236 = 0x0;
    *(uint8_t*)0x7fff00202235 = 0x0;
    *(uint8_t*)0x7fff00202234 = 0x0;
    *(uint8_t*)0x7fff00202233 = 0x0;
    *(uint8_t*)0x7fff00202232 = 0x0;
    *(uint8_t*)0x7fff00202231 = 0x0;
    *(uint128_t*)0x7fff00202230 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t484;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020224f = 0x0;
    *(uint8_t*)0x7fff0020224e = 0x0;
    *(uint8_t*)0x7fff0020224d = 0x0;
    *(uint8_t*)0x7fff0020224c = 0x0;
    *(uint8_t*)0x7fff0020224b = 0x0;
    *(uint8_t*)0x7fff0020224a = 0x0;
    *(uint8_t*)0x7fff00202249 = 0x0;
    *(uint8_t*)0x7fff00202248 = 0x0;
    *(uint8_t*)0x7fff00202247 = 0x0;
    *(uint8_t*)0x7fff00202246 = 0x0;
    *(uint8_t*)0x7fff00202245 = 0x0;
    *(uint8_t*)0x7fff00202244 = 0x0;
    *(uint8_t*)0x7fff00202243 = 0x0;
    *(uint8_t*)0x7fff00202242 = 0x0;
    *(uint8_t*)0x7fff00202241 = 0x0;
    *(uint128_t*)0x7fff00202240 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020225f = 0x0;
    *(uint8_t*)0x7fff0020225e = 0x0;
    *(uint8_t*)0x7fff0020225d = 0x0;
    *(uint8_t*)0x7fff0020225c = 0x0;
    *(uint8_t*)0x7fff0020225b = 0x0;
    *(uint8_t*)0x7fff0020225a = 0x0;
    *(uint8_t*)0x7fff00202259 = 0x0;
    *(uint8_t*)0x7fff00202258 = 0x0;
    *(uint8_t*)0x7fff00202257 = 0x0;
    *(uint8_t*)0x7fff00202256 = 0x0;
    *(uint8_t*)0x7fff00202255 = 0x0;
    *(uint8_t*)0x7fff00202254 = 0x0;
    *(uint8_t*)0x7fff00202253 = 0x0;
    *(uint8_t*)0x7fff00202252 = 0x0;
    *(uint8_t*)0x7fff00202251 = 0x0;
    *(uint128_t*)0x7fff00202250 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020226f = 0x0;
    *(uint8_t*)0x7fff0020226e = 0x0;
    *(uint8_t*)0x7fff0020226d = 0x0;
    *(uint8_t*)0x7fff0020226c = 0x0;
    *(uint8_t*)0x7fff0020226b = 0x0;
    *(uint8_t*)0x7fff0020226a = 0x0;
    *(uint8_t*)0x7fff00202269 = 0x0;
    *(uint8_t*)0x7fff00202268 = 0x0;
    *(uint8_t*)0x7fff00202267 = 0x0;
    *(uint8_t*)0x7fff00202266 = 0x0;
    *(uint8_t*)0x7fff00202265 = 0x0;
    *(uint8_t*)0x7fff00202264 = 0x0;
    *(uint8_t*)0x7fff00202263 = 0x0;
    *(uint8_t*)0x7fff00202262 = 0x0;
    *(uint8_t*)0x7fff00202261 = 0x0;
    *(uint128_t*)0x7fff00202260 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020227f = 0x0;
    *(uint8_t*)0x7fff0020227e = 0x0;
    *(uint8_t*)0x7fff0020227d = 0x0;
    *(uint8_t*)0x7fff0020227c = 0x0;
    *(uint8_t*)0x7fff0020227b = 0x0;
    *(uint8_t*)0x7fff0020227a = 0x0;
    *(uint8_t*)0x7fff00202279 = 0x0;
    *(uint8_t*)0x7fff00202278 = 0x0;
    *(uint8_t*)0x7fff00202277 = 0x0;
    *(uint8_t*)0x7fff00202276 = 0x0;
    *(uint8_t*)0x7fff00202275 = 0x0;
    *(uint8_t*)0x7fff00202274 = 0x0;
    *(uint8_t*)0x7fff00202273 = 0x0;
    *(uint8_t*)0x7fff00202272 = 0x0;
    *(uint8_t*)0x7fff00202271 = 0x0;
    *(uint128_t*)0x7fff00202270 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020228f = 0x0;
    *(uint8_t*)0x7fff0020228e = 0x0;
    *(uint8_t*)0x7fff0020228d = 0x0;
    *(uint8_t*)0x7fff0020228c = 0x0;
    *(uint8_t*)0x7fff0020228b = 0x0;
    *(uint8_t*)0x7fff0020228a = 0x0;
    *(uint8_t*)0x7fff00202289 = 0x0;
    *(uint8_t*)0x7fff00202288 = 0x0;
    *(uint8_t*)0x7fff00202287 = 0x0;
    *(uint8_t*)0x7fff00202286 = 0x0;
    *(uint8_t*)0x7fff00202285 = 0x0;
    *(uint8_t*)0x7fff00202284 = 0x0;
    *(uint8_t*)0x7fff00202283 = 0x0;
    *(uint8_t*)0x7fff00202282 = 0x0;
    *(uint8_t*)0x7fff00202281 = 0x0;
    *(uint128_t*)0x7fff00202280 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020229f = 0x0;
    *(uint8_t*)0x7fff0020229e = 0x0;
    *(uint8_t*)0x7fff0020229d = 0x0;
    *(uint8_t*)0x7fff0020229c = 0x0;
    *(uint8_t*)0x7fff0020229b = 0x0;
    *(uint8_t*)0x7fff0020229a = 0x0;
    *(uint8_t*)0x7fff00202299 = 0x0;
    *(uint8_t*)0x7fff00202298 = 0x0;
    *(uint8_t*)0x7fff00202297 = 0x0;
    *(uint8_t*)0x7fff00202296 = 0x0;
    *(uint8_t*)0x7fff00202295 = 0x0;
    *(uint8_t*)0x7fff00202294 = 0x0;
    *(uint8_t*)0x7fff00202293 = 0x0;
    *(uint8_t*)0x7fff00202292 = 0x0;
    *(uint8_t*)0x7fff00202291 = 0x0;
    *(uint128_t*)0x7fff00202290 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002022af = 0x0;
    *(uint8_t*)0x7fff002022ae = 0x0;
    *(uint8_t*)0x7fff002022ad = 0x0;
    *(uint8_t*)0x7fff002022ac = 0x0;
    *(uint8_t*)0x7fff002022ab = 0x0;
    *(uint8_t*)0x7fff002022aa = 0x0;
    *(uint8_t*)0x7fff002022a9 = 0x0;
    *(uint8_t*)0x7fff002022a8 = 0x0;
    *(uint8_t*)0x7fff002022a7 = 0x0;
    *(uint8_t*)0x7fff002022a6 = 0x0;
    *(uint8_t*)0x7fff002022a5 = 0x0;
    *(uint8_t*)0x7fff002022a4 = 0x0;
    *(uint8_t*)0x7fff002022a3 = 0x0;
    *(uint8_t*)0x7fff002022a2 = 0x0;
    *(uint8_t*)0x7fff002022a1 = 0x0;
    *(uint128_t*)0x7fff002022a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002022bf = 0x0;
    *(uint8_t*)0x7fff002022be = 0x0;
    *(uint8_t*)0x7fff002022bd = 0x0;
    *(uint8_t*)0x7fff002022bc = 0x0;
    *(uint8_t*)0x7fff002022bb = 0x0;
    *(uint8_t*)0x7fff002022ba = 0x0;
    *(uint8_t*)0x7fff002022b9 = 0x0;
    *(uint8_t*)0x7fff002022b8 = 0x0;
    *(uint8_t*)0x7fff002022b7 = 0x0;
    *(uint8_t*)0x7fff002022b6 = 0x0;
    *(uint8_t*)0x7fff002022b5 = 0x0;
    *(uint8_t*)0x7fff002022b4 = 0x0;
    *(uint8_t*)0x7fff002022b3 = 0x0;
    *(uint8_t*)0x7fff002022b2 = 0x0;
    *(uint8_t*)0x7fff002022b1 = 0x0;
    *(uint128_t*)0x7fff002022b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t486;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002022cf = 0x0;
    *(uint8_t*)0x7fff002022ce = 0x0;
    *(uint8_t*)0x7fff002022cd = 0x0;
    *(uint8_t*)0x7fff002022cc = 0x0;
    *(uint8_t*)0x7fff002022cb = 0x0;
    *(uint8_t*)0x7fff002022ca = 0x0;
    *(uint8_t*)0x7fff002022c9 = 0x0;
    *(uint8_t*)0x7fff002022c8 = 0x0;
    *(uint8_t*)0x7fff002022c7 = 0x0;
    *(uint8_t*)0x7fff002022c6 = 0x0;
    *(uint8_t*)0x7fff002022c5 = 0x0;
    *(uint8_t*)0x7fff002022c4 = 0x0;
    *(uint8_t*)0x7fff002022c3 = 0x0;
    *(uint8_t*)0x7fff002022c2 = 0x0;
    *(uint8_t*)0x7fff002022c1 = 0x0;
    *(uint128_t*)0x7fff002022c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002022df = 0x0;
    *(uint8_t*)0x7fff002022de = 0x0;
    *(uint8_t*)0x7fff002022dd = 0x0;
    *(uint8_t*)0x7fff002022dc = 0x0;
    *(uint8_t*)0x7fff002022db = 0x0;
    *(uint8_t*)0x7fff002022da = 0x0;
    *(uint8_t*)0x7fff002022d9 = 0x0;
    *(uint8_t*)0x7fff002022d8 = 0x0;
    *(uint8_t*)0x7fff002022d7 = 0x0;
    *(uint8_t*)0x7fff002022d6 = 0x0;
    *(uint8_t*)0x7fff002022d5 = 0x0;
    *(uint8_t*)0x7fff002022d4 = 0x0;
    *(uint8_t*)0x7fff002022d3 = 0x0;
    *(uint8_t*)0x7fff002022d2 = 0x0;
    *(uint8_t*)0x7fff002022d1 = 0x0;
    *(uint128_t*)0x7fff002022d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002022ef = 0x0;
    *(uint8_t*)0x7fff002022ee = 0x0;
    *(uint8_t*)0x7fff002022ed = 0x0;
    *(uint8_t*)0x7fff002022ec = 0x0;
    *(uint8_t*)0x7fff002022eb = 0x0;
    *(uint8_t*)0x7fff002022ea = 0x0;
    *(uint8_t*)0x7fff002022e9 = 0x0;
    *(uint8_t*)0x7fff002022e8 = 0x0;
    *(uint8_t*)0x7fff002022e7 = 0x0;
    *(uint8_t*)0x7fff002022e6 = 0x0;
    *(uint8_t*)0x7fff002022e5 = 0x0;
    *(uint8_t*)0x7fff002022e4 = 0x0;
    *(uint8_t*)0x7fff002022e3 = 0x0;
    *(uint8_t*)0x7fff002022e2 = 0x0;
    *(uint8_t*)0x7fff002022e1 = 0x0;
    *(uint128_t*)0x7fff002022e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002022ff = 0x0;
    *(uint8_t*)0x7fff002022fe = 0x0;
    *(uint8_t*)0x7fff002022fd = 0x0;
    *(uint8_t*)0x7fff002022fc = 0x0;
    *(uint8_t*)0x7fff002022fb = 0x0;
    *(uint8_t*)0x7fff002022fa = 0x0;
    *(uint8_t*)0x7fff002022f9 = 0x0;
    *(uint8_t*)0x7fff002022f8 = 0x0;
    *(uint8_t*)0x7fff002022f7 = 0x0;
    *(uint8_t*)0x7fff002022f6 = 0x0;
    *(uint8_t*)0x7fff002022f5 = 0x0;
    *(uint8_t*)0x7fff002022f4 = 0x0;
    *(uint8_t*)0x7fff002022f3 = 0x0;
    *(uint8_t*)0x7fff002022f2 = 0x0;
    *(uint8_t*)0x7fff002022f1 = 0x0;
    *(uint128_t*)0x7fff002022f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020230f = 0x0;
    *(uint8_t*)0x7fff0020230e = 0x0;
    *(uint8_t*)0x7fff0020230d = 0x0;
    *(uint8_t*)0x7fff0020230c = 0x0;
    *(uint8_t*)0x7fff0020230b = 0x0;
    *(uint8_t*)0x7fff0020230a = 0x0;
    *(uint8_t*)0x7fff00202309 = 0x0;
    *(uint8_t*)0x7fff00202308 = 0x0;
    *(uint8_t*)0x7fff00202307 = 0x0;
    *(uint8_t*)0x7fff00202306 = 0x0;
    *(uint8_t*)0x7fff00202305 = 0x0;
    *(uint8_t*)0x7fff00202304 = 0x0;
    *(uint8_t*)0x7fff00202303 = 0x0;
    *(uint8_t*)0x7fff00202302 = 0x0;
    *(uint8_t*)0x7fff00202301 = 0x0;
    *(uint128_t*)0x7fff00202300 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020231f = 0x0;
    *(uint8_t*)0x7fff0020231e = 0x0;
    *(uint8_t*)0x7fff0020231d = 0x0;
    *(uint8_t*)0x7fff0020231c = 0x0;
    *(uint8_t*)0x7fff0020231b = 0x0;
    *(uint8_t*)0x7fff0020231a = 0x0;
    *(uint8_t*)0x7fff00202319 = 0x0;
    *(uint8_t*)0x7fff00202318 = 0x0;
    *(uint8_t*)0x7fff00202317 = 0x0;
    *(uint8_t*)0x7fff00202316 = 0x0;
    *(uint8_t*)0x7fff00202315 = 0x0;
    *(uint8_t*)0x7fff00202314 = 0x0;
    *(uint8_t*)0x7fff00202313 = 0x0;
    *(uint8_t*)0x7fff00202312 = 0x0;
    *(uint8_t*)0x7fff00202311 = 0x0;
    *(uint128_t*)0x7fff00202310 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020232f = 0x0;
    *(uint8_t*)0x7fff0020232e = 0x0;
    *(uint8_t*)0x7fff0020232d = 0x0;
    *(uint8_t*)0x7fff0020232c = 0x0;
    *(uint8_t*)0x7fff0020232b = 0x0;
    *(uint8_t*)0x7fff0020232a = 0x0;
    *(uint8_t*)0x7fff00202329 = 0x0;
    *(uint8_t*)0x7fff00202328 = 0x0;
    *(uint8_t*)0x7fff00202327 = 0x0;
    *(uint8_t*)0x7fff00202326 = 0x0;
    *(uint8_t*)0x7fff00202325 = 0x0;
    *(uint8_t*)0x7fff00202324 = 0x0;
    *(uint8_t*)0x7fff00202323 = 0x0;
    *(uint8_t*)0x7fff00202322 = 0x0;
    *(uint8_t*)0x7fff00202321 = 0x0;
    *(uint128_t*)0x7fff00202320 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020233f = 0x0;
    *(uint8_t*)0x7fff0020233e = 0x0;
    *(uint8_t*)0x7fff0020233d = 0x0;
    *(uint8_t*)0x7fff0020233c = 0x0;
    *(uint8_t*)0x7fff0020233b = 0x0;
    *(uint8_t*)0x7fff0020233a = 0x0;
    *(uint8_t*)0x7fff00202339 = 0x0;
    *(uint8_t*)0x7fff00202338 = 0x0;
    *(uint8_t*)0x7fff00202337 = 0x0;
    *(uint8_t*)0x7fff00202336 = 0x0;
    *(uint8_t*)0x7fff00202335 = 0x0;
    *(uint8_t*)0x7fff00202334 = 0x0;
    *(uint8_t*)0x7fff00202333 = 0x0;
    *(uint8_t*)0x7fff00202332 = 0x0;
    *(uint8_t*)0x7fff00202331 = 0x0;
    *(uint128_t*)0x7fff00202330 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t488;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020234f = 0x0;
    *(uint8_t*)0x7fff0020234e = 0x0;
    *(uint8_t*)0x7fff0020234d = 0x0;
    *(uint8_t*)0x7fff0020234c = 0x0;
    *(uint8_t*)0x7fff0020234b = 0x0;
    *(uint8_t*)0x7fff0020234a = 0x0;
    *(uint8_t*)0x7fff00202349 = 0x0;
    *(uint8_t*)0x7fff00202348 = 0x0;
    *(uint8_t*)0x7fff00202347 = 0x0;
    *(uint8_t*)0x7fff00202346 = 0x0;
    *(uint8_t*)0x7fff00202345 = 0x0;
    *(uint8_t*)0x7fff00202344 = 0x0;
    *(uint8_t*)0x7fff00202343 = 0x0;
    *(uint8_t*)0x7fff00202342 = 0x0;
    *(uint8_t*)0x7fff00202341 = 0x0;
    *(uint128_t*)0x7fff00202340 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020235f = 0x0;
    *(uint8_t*)0x7fff0020235e = 0x0;
    *(uint8_t*)0x7fff0020235d = 0x0;
    *(uint8_t*)0x7fff0020235c = 0x0;
    *(uint8_t*)0x7fff0020235b = 0x0;
    *(uint8_t*)0x7fff0020235a = 0x0;
    *(uint8_t*)0x7fff00202359 = 0x0;
    *(uint8_t*)0x7fff00202358 = 0x0;
    *(uint8_t*)0x7fff00202357 = 0x0;
    *(uint8_t*)0x7fff00202356 = 0x0;
    *(uint8_t*)0x7fff00202355 = 0x0;
    *(uint8_t*)0x7fff00202354 = 0x0;
    *(uint8_t*)0x7fff00202353 = 0x0;
    *(uint8_t*)0x7fff00202352 = 0x0;
    *(uint8_t*)0x7fff00202351 = 0x0;
    *(uint128_t*)0x7fff00202350 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020236f = 0x0;
    *(uint8_t*)0x7fff0020236e = 0x0;
    *(uint8_t*)0x7fff0020236d = 0x0;
    *(uint8_t*)0x7fff0020236c = 0x0;
    *(uint8_t*)0x7fff0020236b = 0x0;
    *(uint8_t*)0x7fff0020236a = 0x0;
    *(uint8_t*)0x7fff00202369 = 0x0;
    *(uint8_t*)0x7fff00202368 = 0x0;
    *(uint8_t*)0x7fff00202367 = 0x0;
    *(uint8_t*)0x7fff00202366 = 0x0;
    *(uint8_t*)0x7fff00202365 = 0x0;
    *(uint8_t*)0x7fff00202364 = 0x0;
    *(uint8_t*)0x7fff00202363 = 0x0;
    *(uint8_t*)0x7fff00202362 = 0x0;
    *(uint8_t*)0x7fff00202361 = 0x0;
    *(uint128_t*)0x7fff00202360 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020237f = 0x0;
    *(uint8_t*)0x7fff0020237e = 0x0;
    *(uint8_t*)0x7fff0020237d = 0x0;
    *(uint8_t*)0x7fff0020237c = 0x0;
    *(uint8_t*)0x7fff0020237b = 0x0;
    *(uint8_t*)0x7fff0020237a = 0x0;
    *(uint8_t*)0x7fff00202379 = 0x0;
    *(uint8_t*)0x7fff00202378 = 0x0;
    *(uint8_t*)0x7fff00202377 = 0x0;
    *(uint8_t*)0x7fff00202376 = 0x0;
    *(uint8_t*)0x7fff00202375 = 0x0;
    *(uint8_t*)0x7fff00202374 = 0x0;
    *(uint8_t*)0x7fff00202373 = 0x0;
    *(uint8_t*)0x7fff00202372 = 0x0;
    *(uint8_t*)0x7fff00202371 = 0x0;
    *(uint128_t*)0x7fff00202370 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020238f = 0x0;
    *(uint8_t*)0x7fff0020238e = 0x0;
    *(uint8_t*)0x7fff0020238d = 0x0;
    *(uint8_t*)0x7fff0020238c = 0x0;
    *(uint8_t*)0x7fff0020238b = 0x0;
    *(uint8_t*)0x7fff0020238a = 0x0;
    *(uint8_t*)0x7fff00202389 = 0x0;
    *(uint8_t*)0x7fff00202388 = 0x0;
    *(uint8_t*)0x7fff00202387 = 0x0;
    *(uint8_t*)0x7fff00202386 = 0x0;
    *(uint8_t*)0x7fff00202385 = 0x0;
    *(uint8_t*)0x7fff00202384 = 0x0;
    *(uint8_t*)0x7fff00202383 = 0x0;
    *(uint8_t*)0x7fff00202382 = 0x0;
    *(uint8_t*)0x7fff00202381 = 0x0;
    *(uint128_t*)0x7fff00202380 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020239f = 0x0;
    *(uint8_t*)0x7fff0020239e = 0x0;
    *(uint8_t*)0x7fff0020239d = 0x0;
    *(uint8_t*)0x7fff0020239c = 0x0;
    *(uint8_t*)0x7fff0020239b = 0x0;
    *(uint8_t*)0x7fff0020239a = 0x0;
    *(uint8_t*)0x7fff00202399 = 0x0;
    *(uint8_t*)0x7fff00202398 = 0x0;
    *(uint8_t*)0x7fff00202397 = 0x0;
    *(uint8_t*)0x7fff00202396 = 0x0;
    *(uint8_t*)0x7fff00202395 = 0x0;
    *(uint8_t*)0x7fff00202394 = 0x0;
    *(uint8_t*)0x7fff00202393 = 0x0;
    *(uint8_t*)0x7fff00202392 = 0x0;
    *(uint8_t*)0x7fff00202391 = 0x0;
    *(uint128_t*)0x7fff00202390 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002023af = 0x0;
    *(uint8_t*)0x7fff002023ae = 0x0;
    *(uint8_t*)0x7fff002023ad = 0x0;
    *(uint8_t*)0x7fff002023ac = 0x0;
    *(uint8_t*)0x7fff002023ab = 0x0;
    *(uint8_t*)0x7fff002023aa = 0x0;
    *(uint8_t*)0x7fff002023a9 = 0x0;
    *(uint8_t*)0x7fff002023a8 = 0x0;
    *(uint8_t*)0x7fff002023a7 = 0x0;
    *(uint8_t*)0x7fff002023a6 = 0x0;
    *(uint8_t*)0x7fff002023a5 = 0x0;
    *(uint8_t*)0x7fff002023a4 = 0x0;
    *(uint8_t*)0x7fff002023a3 = 0x0;
    *(uint8_t*)0x7fff002023a2 = 0x0;
    *(uint8_t*)0x7fff002023a1 = 0x0;
    *(uint128_t*)0x7fff002023a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002023bf = 0x0;
    *(uint8_t*)0x7fff002023be = 0x0;
    *(uint8_t*)0x7fff002023bd = 0x0;
    *(uint8_t*)0x7fff002023bc = 0x0;
    *(uint8_t*)0x7fff002023bb = 0x0;
    *(uint8_t*)0x7fff002023ba = 0x0;
    *(uint8_t*)0x7fff002023b9 = 0x0;
    *(uint8_t*)0x7fff002023b8 = 0x0;
    *(uint8_t*)0x7fff002023b7 = 0x0;
    *(uint8_t*)0x7fff002023b6 = 0x0;
    *(uint8_t*)0x7fff002023b5 = 0x0;
    *(uint8_t*)0x7fff002023b4 = 0x0;
    *(uint8_t*)0x7fff002023b3 = 0x0;
    *(uint8_t*)0x7fff002023b2 = 0x0;
    *(uint8_t*)0x7fff002023b1 = 0x0;
    *(uint128_t*)0x7fff002023b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t490;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002023cf = 0x0;
    *(uint8_t*)0x7fff002023ce = 0x0;
    *(uint8_t*)0x7fff002023cd = 0x0;
    *(uint8_t*)0x7fff002023cc = 0x0;
    *(uint8_t*)0x7fff002023cb = 0x0;
    *(uint8_t*)0x7fff002023ca = 0x0;
    *(uint8_t*)0x7fff002023c9 = 0x0;
    *(uint8_t*)0x7fff002023c8 = 0x0;
    *(uint8_t*)0x7fff002023c7 = 0x0;
    *(uint8_t*)0x7fff002023c6 = 0x0;
    *(uint8_t*)0x7fff002023c5 = 0x0;
    *(uint8_t*)0x7fff002023c4 = 0x0;
    *(uint8_t*)0x7fff002023c3 = 0x0;
    *(uint8_t*)0x7fff002023c2 = 0x0;
    *(uint8_t*)0x7fff002023c1 = 0x0;
    *(uint128_t*)0x7fff002023c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002023df = 0x0;
    *(uint8_t*)0x7fff002023de = 0x0;
    *(uint8_t*)0x7fff002023dd = 0x0;
    *(uint8_t*)0x7fff002023dc = 0x0;
    *(uint8_t*)0x7fff002023db = 0x0;
    *(uint8_t*)0x7fff002023da = 0x0;
    *(uint8_t*)0x7fff002023d9 = 0x0;
    *(uint8_t*)0x7fff002023d8 = 0x0;
    *(uint8_t*)0x7fff002023d7 = 0x0;
    *(uint8_t*)0x7fff002023d6 = 0x0;
    *(uint8_t*)0x7fff002023d5 = 0x0;
    *(uint8_t*)0x7fff002023d4 = 0x0;
    *(uint8_t*)0x7fff002023d3 = 0x0;
    *(uint8_t*)0x7fff002023d2 = 0x0;
    *(uint8_t*)0x7fff002023d1 = 0x0;
    *(uint128_t*)0x7fff002023d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002023ef = 0x0;
    *(uint8_t*)0x7fff002023ee = 0x0;
    *(uint8_t*)0x7fff002023ed = 0x0;
    *(uint8_t*)0x7fff002023ec = 0x0;
    *(uint8_t*)0x7fff002023eb = 0x0;
    *(uint8_t*)0x7fff002023ea = 0x0;
    *(uint8_t*)0x7fff002023e9 = 0x0;
    *(uint8_t*)0x7fff002023e8 = 0x0;
    *(uint8_t*)0x7fff002023e7 = 0x0;
    *(uint8_t*)0x7fff002023e6 = 0x0;
    *(uint8_t*)0x7fff002023e5 = 0x0;
    *(uint8_t*)0x7fff002023e4 = 0x0;
    *(uint8_t*)0x7fff002023e3 = 0x0;
    *(uint8_t*)0x7fff002023e2 = 0x0;
    *(uint8_t*)0x7fff002023e1 = 0x0;
    *(uint128_t*)0x7fff002023e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002023ff = 0x0;
    *(uint8_t*)0x7fff002023fe = 0x0;
    *(uint8_t*)0x7fff002023fd = 0x0;
    *(uint8_t*)0x7fff002023fc = 0x0;
    *(uint8_t*)0x7fff002023fb = 0x0;
    *(uint8_t*)0x7fff002023fa = 0x0;
    *(uint8_t*)0x7fff002023f9 = 0x0;
    *(uint8_t*)0x7fff002023f8 = 0x0;
    *(uint8_t*)0x7fff002023f7 = 0x0;
    *(uint8_t*)0x7fff002023f6 = 0x0;
    *(uint8_t*)0x7fff002023f5 = 0x0;
    *(uint8_t*)0x7fff002023f4 = 0x0;
    *(uint8_t*)0x7fff002023f3 = 0x0;
    *(uint8_t*)0x7fff002023f2 = 0x0;
    *(uint8_t*)0x7fff002023f1 = 0x0;
    *(uint128_t*)0x7fff002023f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020240f = 0x0;
    *(uint8_t*)0x7fff0020240e = 0x0;
    *(uint8_t*)0x7fff0020240d = 0x0;
    *(uint8_t*)0x7fff0020240c = 0x0;
    *(uint8_t*)0x7fff0020240b = 0x0;
    *(uint8_t*)0x7fff0020240a = 0x0;
    *(uint8_t*)0x7fff00202409 = 0x0;
    *(uint8_t*)0x7fff00202408 = 0x0;
    *(uint8_t*)0x7fff00202407 = 0x0;
    *(uint8_t*)0x7fff00202406 = 0x0;
    *(uint8_t*)0x7fff00202405 = 0x0;
    *(uint8_t*)0x7fff00202404 = 0x0;
    *(uint8_t*)0x7fff00202403 = 0x0;
    *(uint8_t*)0x7fff00202402 = 0x0;
    *(uint8_t*)0x7fff00202401 = 0x0;
    *(uint128_t*)0x7fff00202400 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020241f = 0x0;
    *(uint8_t*)0x7fff0020241e = 0x0;
    *(uint8_t*)0x7fff0020241d = 0x0;
    *(uint8_t*)0x7fff0020241c = 0x0;
    *(uint8_t*)0x7fff0020241b = 0x0;
    *(uint8_t*)0x7fff0020241a = 0x0;
    *(uint8_t*)0x7fff00202419 = 0x0;
    *(uint8_t*)0x7fff00202418 = 0x0;
    *(uint8_t*)0x7fff00202417 = 0x0;
    *(uint8_t*)0x7fff00202416 = 0x0;
    *(uint8_t*)0x7fff00202415 = 0x0;
    *(uint8_t*)0x7fff00202414 = 0x0;
    *(uint8_t*)0x7fff00202413 = 0x0;
    *(uint8_t*)0x7fff00202412 = 0x0;
    *(uint8_t*)0x7fff00202411 = 0x0;
    *(uint128_t*)0x7fff00202410 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020242f = 0x0;
    *(uint8_t*)0x7fff0020242e = 0x0;
    *(uint8_t*)0x7fff0020242d = 0x0;
    *(uint8_t*)0x7fff0020242c = 0x0;
    *(uint8_t*)0x7fff0020242b = 0x0;
    *(uint8_t*)0x7fff0020242a = 0x0;
    *(uint8_t*)0x7fff00202429 = 0x0;
    *(uint8_t*)0x7fff00202428 = 0x0;
    *(uint8_t*)0x7fff00202427 = 0x0;
    *(uint8_t*)0x7fff00202426 = 0x0;
    *(uint8_t*)0x7fff00202425 = 0x0;
    *(uint8_t*)0x7fff00202424 = 0x0;
    *(uint8_t*)0x7fff00202423 = 0x0;
    *(uint8_t*)0x7fff00202422 = 0x0;
    *(uint8_t*)0x7fff00202421 = 0x0;
    *(uint128_t*)0x7fff00202420 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020243f = 0x0;
    *(uint8_t*)0x7fff0020243e = 0x0;
    *(uint8_t*)0x7fff0020243d = 0x0;
    *(uint8_t*)0x7fff0020243c = 0x0;
    *(uint8_t*)0x7fff0020243b = 0x0;
    *(uint8_t*)0x7fff0020243a = 0x0;
    *(uint8_t*)0x7fff00202439 = 0x0;
    *(uint8_t*)0x7fff00202438 = 0x0;
    *(uint8_t*)0x7fff00202437 = 0x0;
    *(uint8_t*)0x7fff00202436 = 0x0;
    *(uint8_t*)0x7fff00202435 = 0x0;
    *(uint8_t*)0x7fff00202434 = 0x0;
    *(uint8_t*)0x7fff00202433 = 0x0;
    *(uint8_t*)0x7fff00202432 = 0x0;
    *(uint8_t*)0x7fff00202431 = 0x0;
    *(uint128_t*)0x7fff00202430 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t492;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020244f = 0x0;
    *(uint8_t*)0x7fff0020244e = 0x0;
    *(uint8_t*)0x7fff0020244d = 0x0;
    *(uint8_t*)0x7fff0020244c = 0x0;
    *(uint8_t*)0x7fff0020244b = 0x0;
    *(uint8_t*)0x7fff0020244a = 0x0;
    *(uint8_t*)0x7fff00202449 = 0x0;
    *(uint8_t*)0x7fff00202448 = 0x0;
    *(uint8_t*)0x7fff00202447 = 0x0;
    *(uint8_t*)0x7fff00202446 = 0x0;
    *(uint8_t*)0x7fff00202445 = 0x0;
    *(uint8_t*)0x7fff00202444 = 0x0;
    *(uint8_t*)0x7fff00202443 = 0x0;
    *(uint8_t*)0x7fff00202442 = 0x0;
    *(uint8_t*)0x7fff00202441 = 0x0;
    *(uint128_t*)0x7fff00202440 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020245f = 0x0;
    *(uint8_t*)0x7fff0020245e = 0x0;
    *(uint8_t*)0x7fff0020245d = 0x0;
    *(uint8_t*)0x7fff0020245c = 0x0;
    *(uint8_t*)0x7fff0020245b = 0x0;
    *(uint8_t*)0x7fff0020245a = 0x0;
    *(uint8_t*)0x7fff00202459 = 0x0;
    *(uint8_t*)0x7fff00202458 = 0x0;
    *(uint8_t*)0x7fff00202457 = 0x0;
    *(uint8_t*)0x7fff00202456 = 0x0;
    *(uint8_t*)0x7fff00202455 = 0x0;
    *(uint8_t*)0x7fff00202454 = 0x0;
    *(uint8_t*)0x7fff00202453 = 0x0;
    *(uint8_t*)0x7fff00202452 = 0x0;
    *(uint8_t*)0x7fff00202451 = 0x0;
    *(uint128_t*)0x7fff00202450 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020246f = 0x0;
    *(uint8_t*)0x7fff0020246e = 0x0;
    *(uint8_t*)0x7fff0020246d = 0x0;
    *(uint8_t*)0x7fff0020246c = 0x0;
    *(uint8_t*)0x7fff0020246b = 0x0;
    *(uint8_t*)0x7fff0020246a = 0x0;
    *(uint8_t*)0x7fff00202469 = 0x0;
    *(uint8_t*)0x7fff00202468 = 0x0;
    *(uint8_t*)0x7fff00202467 = 0x0;
    *(uint8_t*)0x7fff00202466 = 0x0;
    *(uint8_t*)0x7fff00202465 = 0x0;
    *(uint8_t*)0x7fff00202464 = 0x0;
    *(uint8_t*)0x7fff00202463 = 0x0;
    *(uint8_t*)0x7fff00202462 = 0x0;
    *(uint8_t*)0x7fff00202461 = 0x0;
    *(uint128_t*)0x7fff00202460 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020247f = 0x0;
    *(uint8_t*)0x7fff0020247e = 0x0;
    *(uint8_t*)0x7fff0020247d = 0x0;
    *(uint8_t*)0x7fff0020247c = 0x0;
    *(uint8_t*)0x7fff0020247b = 0x0;
    *(uint8_t*)0x7fff0020247a = 0x0;
    *(uint8_t*)0x7fff00202479 = 0x0;
    *(uint8_t*)0x7fff00202478 = 0x0;
    *(uint8_t*)0x7fff00202477 = 0x0;
    *(uint8_t*)0x7fff00202476 = 0x0;
    *(uint8_t*)0x7fff00202475 = 0x0;
    *(uint8_t*)0x7fff00202474 = 0x0;
    *(uint8_t*)0x7fff00202473 = 0x0;
    *(uint8_t*)0x7fff00202472 = 0x0;
    *(uint8_t*)0x7fff00202471 = 0x0;
    *(uint128_t*)0x7fff00202470 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020248f = 0x0;
    *(uint8_t*)0x7fff0020248e = 0x0;
    *(uint8_t*)0x7fff0020248d = 0x0;
    *(uint8_t*)0x7fff0020248c = 0x0;
    *(uint8_t*)0x7fff0020248b = 0x0;
    *(uint8_t*)0x7fff0020248a = 0x0;
    *(uint8_t*)0x7fff00202489 = 0x0;
    *(uint8_t*)0x7fff00202488 = 0x0;
    *(uint8_t*)0x7fff00202487 = 0x0;
    *(uint8_t*)0x7fff00202486 = 0x0;
    *(uint8_t*)0x7fff00202485 = 0x0;
    *(uint8_t*)0x7fff00202484 = 0x0;
    *(uint8_t*)0x7fff00202483 = 0x0;
    *(uint8_t*)0x7fff00202482 = 0x0;
    *(uint8_t*)0x7fff00202481 = 0x0;
    *(uint128_t*)0x7fff00202480 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020249f = 0x0;
    *(uint8_t*)0x7fff0020249e = 0x0;
    *(uint8_t*)0x7fff0020249d = 0x0;
    *(uint8_t*)0x7fff0020249c = 0x0;
    *(uint8_t*)0x7fff0020249b = 0x0;
    *(uint8_t*)0x7fff0020249a = 0x0;
    *(uint8_t*)0x7fff00202499 = 0x0;
    *(uint8_t*)0x7fff00202498 = 0x0;
    *(uint8_t*)0x7fff00202497 = 0x0;
    *(uint8_t*)0x7fff00202496 = 0x0;
    *(uint8_t*)0x7fff00202495 = 0x0;
    *(uint8_t*)0x7fff00202494 = 0x0;
    *(uint8_t*)0x7fff00202493 = 0x0;
    *(uint8_t*)0x7fff00202492 = 0x0;
    *(uint8_t*)0x7fff00202491 = 0x0;
    *(uint128_t*)0x7fff00202490 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002024af = 0x0;
    *(uint8_t*)0x7fff002024ae = 0x0;
    *(uint8_t*)0x7fff002024ad = 0x0;
    *(uint8_t*)0x7fff002024ac = 0x0;
    *(uint8_t*)0x7fff002024ab = 0x0;
    *(uint8_t*)0x7fff002024aa = 0x0;
    *(uint8_t*)0x7fff002024a9 = 0x0;
    *(uint8_t*)0x7fff002024a8 = 0x0;
    *(uint8_t*)0x7fff002024a7 = 0x0;
    *(uint8_t*)0x7fff002024a6 = 0x0;
    *(uint8_t*)0x7fff002024a5 = 0x0;
    *(uint8_t*)0x7fff002024a4 = 0x0;
    *(uint8_t*)0x7fff002024a3 = 0x0;
    *(uint8_t*)0x7fff002024a2 = 0x0;
    *(uint8_t*)0x7fff002024a1 = 0x0;
    *(uint128_t*)0x7fff002024a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002024bf = 0x0;
    *(uint8_t*)0x7fff002024be = 0x0;
    *(uint8_t*)0x7fff002024bd = 0x0;
    *(uint8_t*)0x7fff002024bc = 0x0;
    *(uint8_t*)0x7fff002024bb = 0x0;
    *(uint8_t*)0x7fff002024ba = 0x0;
    *(uint8_t*)0x7fff002024b9 = 0x0;
    *(uint8_t*)0x7fff002024b8 = 0x0;
    *(uint8_t*)0x7fff002024b7 = 0x0;
    *(uint8_t*)0x7fff002024b6 = 0x0;
    *(uint8_t*)0x7fff002024b5 = 0x0;
    *(uint8_t*)0x7fff002024b4 = 0x0;
    *(uint8_t*)0x7fff002024b3 = 0x0;
    *(uint8_t*)0x7fff002024b2 = 0x0;
    *(uint8_t*)0x7fff002024b1 = 0x0;
    *(uint128_t*)0x7fff002024b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t494;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002024cf = 0x0;
    *(uint8_t*)0x7fff002024ce = 0x0;
    *(uint8_t*)0x7fff002024cd = 0x0;
    *(uint8_t*)0x7fff002024cc = 0x0;
    *(uint8_t*)0x7fff002024cb = 0x0;
    *(uint8_t*)0x7fff002024ca = 0x0;
    *(uint8_t*)0x7fff002024c9 = 0x0;
    *(uint8_t*)0x7fff002024c8 = 0x0;
    *(uint8_t*)0x7fff002024c7 = 0x0;
    *(uint8_t*)0x7fff002024c6 = 0x0;
    *(uint8_t*)0x7fff002024c5 = 0x0;
    *(uint8_t*)0x7fff002024c4 = 0x0;
    *(uint8_t*)0x7fff002024c3 = 0x0;
    *(uint8_t*)0x7fff002024c2 = 0x0;
    *(uint8_t*)0x7fff002024c1 = 0x0;
    *(uint128_t*)0x7fff002024c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002024df = 0x0;
    *(uint8_t*)0x7fff002024de = 0x0;
    *(uint8_t*)0x7fff002024dd = 0x0;
    *(uint8_t*)0x7fff002024dc = 0x0;
    *(uint8_t*)0x7fff002024db = 0x0;
    *(uint8_t*)0x7fff002024da = 0x0;
    *(uint8_t*)0x7fff002024d9 = 0x0;
    *(uint8_t*)0x7fff002024d8 = 0x0;
    *(uint8_t*)0x7fff002024d7 = 0x0;
    *(uint8_t*)0x7fff002024d6 = 0x0;
    *(uint8_t*)0x7fff002024d5 = 0x0;
    *(uint8_t*)0x7fff002024d4 = 0x0;
    *(uint8_t*)0x7fff002024d3 = 0x0;
    *(uint8_t*)0x7fff002024d2 = 0x0;
    *(uint8_t*)0x7fff002024d1 = 0x0;
    *(uint128_t*)0x7fff002024d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002024ef = 0x0;
    *(uint8_t*)0x7fff002024ee = 0x0;
    *(uint8_t*)0x7fff002024ed = 0x0;
    *(uint8_t*)0x7fff002024ec = 0x0;
    *(uint8_t*)0x7fff002024eb = 0x0;
    *(uint8_t*)0x7fff002024ea = 0x0;
    *(uint8_t*)0x7fff002024e9 = 0x0;
    *(uint8_t*)0x7fff002024e8 = 0x0;
    *(uint8_t*)0x7fff002024e7 = 0x0;
    *(uint8_t*)0x7fff002024e6 = 0x0;
    *(uint8_t*)0x7fff002024e5 = 0x0;
    *(uint8_t*)0x7fff002024e4 = 0x0;
    *(uint8_t*)0x7fff002024e3 = 0x0;
    *(uint8_t*)0x7fff002024e2 = 0x0;
    *(uint8_t*)0x7fff002024e1 = 0x0;
    *(uint128_t*)0x7fff002024e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002024ff = 0x0;
    *(uint8_t*)0x7fff002024fe = 0x0;
    *(uint8_t*)0x7fff002024fd = 0x0;
    *(uint8_t*)0x7fff002024fc = 0x0;
    *(uint8_t*)0x7fff002024fb = 0x0;
    *(uint8_t*)0x7fff002024fa = 0x0;
    *(uint8_t*)0x7fff002024f9 = 0x0;
    *(uint8_t*)0x7fff002024f8 = 0x0;
    *(uint8_t*)0x7fff002024f7 = 0x0;
    *(uint8_t*)0x7fff002024f6 = 0x0;
    *(uint8_t*)0x7fff002024f5 = 0x0;
    *(uint8_t*)0x7fff002024f4 = 0x0;
    *(uint8_t*)0x7fff002024f3 = 0x0;
    *(uint8_t*)0x7fff002024f2 = 0x0;
    *(uint8_t*)0x7fff002024f1 = 0x0;
    *(uint128_t*)0x7fff002024f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020250f = 0x0;
    *(uint8_t*)0x7fff0020250e = 0x0;
    *(uint8_t*)0x7fff0020250d = 0x0;
    *(uint8_t*)0x7fff0020250c = 0x0;
    *(uint8_t*)0x7fff0020250b = 0x0;
    *(uint8_t*)0x7fff0020250a = 0x0;
    *(uint8_t*)0x7fff00202509 = 0x0;
    *(uint8_t*)0x7fff00202508 = 0x0;
    *(uint8_t*)0x7fff00202507 = 0x0;
    *(uint8_t*)0x7fff00202506 = 0x0;
    *(uint8_t*)0x7fff00202505 = 0x0;
    *(uint8_t*)0x7fff00202504 = 0x0;
    *(uint8_t*)0x7fff00202503 = 0x0;
    *(uint8_t*)0x7fff00202502 = 0x0;
    *(uint8_t*)0x7fff00202501 = 0x0;
    *(uint128_t*)0x7fff00202500 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020251f = 0x0;
    *(uint8_t*)0x7fff0020251e = 0x0;
    *(uint8_t*)0x7fff0020251d = 0x0;
    *(uint8_t*)0x7fff0020251c = 0x0;
    *(uint8_t*)0x7fff0020251b = 0x0;
    *(uint8_t*)0x7fff0020251a = 0x0;
    *(uint8_t*)0x7fff00202519 = 0x0;
    *(uint8_t*)0x7fff00202518 = 0x0;
    *(uint8_t*)0x7fff00202517 = 0x0;
    *(uint8_t*)0x7fff00202516 = 0x0;
    *(uint8_t*)0x7fff00202515 = 0x0;
    *(uint8_t*)0x7fff00202514 = 0x0;
    *(uint8_t*)0x7fff00202513 = 0x0;
    *(uint8_t*)0x7fff00202512 = 0x0;
    *(uint8_t*)0x7fff00202511 = 0x0;
    *(uint128_t*)0x7fff00202510 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020252f = 0x0;
    *(uint8_t*)0x7fff0020252e = 0x0;
    *(uint8_t*)0x7fff0020252d = 0x0;
    *(uint8_t*)0x7fff0020252c = 0x0;
    *(uint8_t*)0x7fff0020252b = 0x0;
    *(uint8_t*)0x7fff0020252a = 0x0;
    *(uint8_t*)0x7fff00202529 = 0x0;
    *(uint8_t*)0x7fff00202528 = 0x0;
    *(uint8_t*)0x7fff00202527 = 0x0;
    *(uint8_t*)0x7fff00202526 = 0x0;
    *(uint8_t*)0x7fff00202525 = 0x0;
    *(uint8_t*)0x7fff00202524 = 0x0;
    *(uint8_t*)0x7fff00202523 = 0x0;
    *(uint8_t*)0x7fff00202522 = 0x0;
    *(uint8_t*)0x7fff00202521 = 0x0;
    *(uint128_t*)0x7fff00202520 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020253f = 0x0;
    *(uint8_t*)0x7fff0020253e = 0x0;
    *(uint8_t*)0x7fff0020253d = 0x0;
    *(uint8_t*)0x7fff0020253c = 0x0;
    *(uint8_t*)0x7fff0020253b = 0x0;
    *(uint8_t*)0x7fff0020253a = 0x0;
    *(uint8_t*)0x7fff00202539 = 0x0;
    *(uint8_t*)0x7fff00202538 = 0x0;
    *(uint8_t*)0x7fff00202537 = 0x0;
    *(uint8_t*)0x7fff00202536 = 0x0;
    *(uint8_t*)0x7fff00202535 = 0x0;
    *(uint8_t*)0x7fff00202534 = 0x0;
    *(uint8_t*)0x7fff00202533 = 0x0;
    *(uint8_t*)0x7fff00202532 = 0x0;
    *(uint8_t*)0x7fff00202531 = 0x0;
    *(uint128_t*)0x7fff00202530 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t496;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020254f = 0x0;
    *(uint8_t*)0x7fff0020254e = 0x0;
    *(uint8_t*)0x7fff0020254d = 0x0;
    *(uint8_t*)0x7fff0020254c = 0x0;
    *(uint8_t*)0x7fff0020254b = 0x0;
    *(uint8_t*)0x7fff0020254a = 0x0;
    *(uint8_t*)0x7fff00202549 = 0x0;
    *(uint8_t*)0x7fff00202548 = 0x0;
    *(uint8_t*)0x7fff00202547 = 0x0;
    *(uint8_t*)0x7fff00202546 = 0x0;
    *(uint8_t*)0x7fff00202545 = 0x0;
    *(uint8_t*)0x7fff00202544 = 0x0;
    *(uint8_t*)0x7fff00202543 = 0x0;
    *(uint8_t*)0x7fff00202542 = 0x0;
    *(uint8_t*)0x7fff00202541 = 0x0;
    *(uint128_t*)0x7fff00202540 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020255f = 0x0;
    *(uint8_t*)0x7fff0020255e = 0x0;
    *(uint8_t*)0x7fff0020255d = 0x0;
    *(uint8_t*)0x7fff0020255c = 0x0;
    *(uint8_t*)0x7fff0020255b = 0x0;
    *(uint8_t*)0x7fff0020255a = 0x0;
    *(uint8_t*)0x7fff00202559 = 0x0;
    *(uint8_t*)0x7fff00202558 = 0x0;
    *(uint8_t*)0x7fff00202557 = 0x0;
    *(uint8_t*)0x7fff00202556 = 0x0;
    *(uint8_t*)0x7fff00202555 = 0x0;
    *(uint8_t*)0x7fff00202554 = 0x0;
    *(uint8_t*)0x7fff00202553 = 0x0;
    *(uint8_t*)0x7fff00202552 = 0x0;
    *(uint8_t*)0x7fff00202551 = 0x0;
    *(uint128_t*)0x7fff00202550 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020256f = 0x0;
    *(uint8_t*)0x7fff0020256e = 0x0;
    *(uint8_t*)0x7fff0020256d = 0x0;
    *(uint8_t*)0x7fff0020256c = 0x0;
    *(uint8_t*)0x7fff0020256b = 0x0;
    *(uint8_t*)0x7fff0020256a = 0x0;
    *(uint8_t*)0x7fff00202569 = 0x0;
    *(uint8_t*)0x7fff00202568 = 0x0;
    *(uint8_t*)0x7fff00202567 = 0x0;
    *(uint8_t*)0x7fff00202566 = 0x0;
    *(uint8_t*)0x7fff00202565 = 0x0;
    *(uint8_t*)0x7fff00202564 = 0x0;
    *(uint8_t*)0x7fff00202563 = 0x0;
    *(uint8_t*)0x7fff00202562 = 0x0;
    *(uint8_t*)0x7fff00202561 = 0x0;
    *(uint128_t*)0x7fff00202560 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020257f = 0x0;
    *(uint8_t*)0x7fff0020257e = 0x0;
    *(uint8_t*)0x7fff0020257d = 0x0;
    *(uint8_t*)0x7fff0020257c = 0x0;
    *(uint8_t*)0x7fff0020257b = 0x0;
    *(uint8_t*)0x7fff0020257a = 0x0;
    *(uint8_t*)0x7fff00202579 = 0x0;
    *(uint8_t*)0x7fff00202578 = 0x0;
    *(uint8_t*)0x7fff00202577 = 0x0;
    *(uint8_t*)0x7fff00202576 = 0x0;
    *(uint8_t*)0x7fff00202575 = 0x0;
    *(uint8_t*)0x7fff00202574 = 0x0;
    *(uint8_t*)0x7fff00202573 = 0x0;
    *(uint8_t*)0x7fff00202572 = 0x0;
    *(uint8_t*)0x7fff00202571 = 0x0;
    *(uint128_t*)0x7fff00202570 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020258f = 0x0;
    *(uint8_t*)0x7fff0020258e = 0x0;
    *(uint8_t*)0x7fff0020258d = 0x0;
    *(uint8_t*)0x7fff0020258c = 0x0;
    *(uint8_t*)0x7fff0020258b = 0x0;
    *(uint8_t*)0x7fff0020258a = 0x0;
    *(uint8_t*)0x7fff00202589 = 0x0;
    *(uint8_t*)0x7fff00202588 = 0x0;
    *(uint8_t*)0x7fff00202587 = 0x0;
    *(uint8_t*)0x7fff00202586 = 0x0;
    *(uint8_t*)0x7fff00202585 = 0x0;
    *(uint8_t*)0x7fff00202584 = 0x0;
    *(uint8_t*)0x7fff00202583 = 0x0;
    *(uint8_t*)0x7fff00202582 = 0x0;
    *(uint8_t*)0x7fff00202581 = 0x0;
    *(uint128_t*)0x7fff00202580 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020259f = 0x0;
    *(uint8_t*)0x7fff0020259e = 0x0;
    *(uint8_t*)0x7fff0020259d = 0x0;
    *(uint8_t*)0x7fff0020259c = 0x0;
    *(uint8_t*)0x7fff0020259b = 0x0;
    *(uint8_t*)0x7fff0020259a = 0x0;
    *(uint8_t*)0x7fff00202599 = 0x0;
    *(uint8_t*)0x7fff00202598 = 0x0;
    *(uint8_t*)0x7fff00202597 = 0x0;
    *(uint8_t*)0x7fff00202596 = 0x0;
    *(uint8_t*)0x7fff00202595 = 0x0;
    *(uint8_t*)0x7fff00202594 = 0x0;
    *(uint8_t*)0x7fff00202593 = 0x0;
    *(uint8_t*)0x7fff00202592 = 0x0;
    *(uint8_t*)0x7fff00202591 = 0x0;
    *(uint128_t*)0x7fff00202590 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002025af = 0x0;
    *(uint8_t*)0x7fff002025ae = 0x0;
    *(uint8_t*)0x7fff002025ad = 0x0;
    *(uint8_t*)0x7fff002025ac = 0x0;
    *(uint8_t*)0x7fff002025ab = 0x0;
    *(uint8_t*)0x7fff002025aa = 0x0;
    *(uint8_t*)0x7fff002025a9 = 0x0;
    *(uint8_t*)0x7fff002025a8 = 0x0;
    *(uint8_t*)0x7fff002025a7 = 0x0;
    *(uint8_t*)0x7fff002025a6 = 0x0;
    *(uint8_t*)0x7fff002025a5 = 0x0;
    *(uint8_t*)0x7fff002025a4 = 0x0;
    *(uint8_t*)0x7fff002025a3 = 0x0;
    *(uint8_t*)0x7fff002025a2 = 0x0;
    *(uint8_t*)0x7fff002025a1 = 0x0;
    *(uint128_t*)0x7fff002025a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002025bf = 0x0;
    *(uint8_t*)0x7fff002025be = 0x0;
    *(uint8_t*)0x7fff002025bd = 0x0;
    *(uint8_t*)0x7fff002025bc = 0x0;
    *(uint8_t*)0x7fff002025bb = 0x0;
    *(uint8_t*)0x7fff002025ba = 0x0;
    *(uint8_t*)0x7fff002025b9 = 0x0;
    *(uint8_t*)0x7fff002025b8 = 0x0;
    *(uint8_t*)0x7fff002025b7 = 0x0;
    *(uint8_t*)0x7fff002025b6 = 0x0;
    *(uint8_t*)0x7fff002025b5 = 0x0;
    *(uint8_t*)0x7fff002025b4 = 0x0;
    *(uint8_t*)0x7fff002025b3 = 0x0;
    *(uint8_t*)0x7fff002025b2 = 0x0;
    *(uint8_t*)0x7fff002025b1 = 0x0;
    *(uint128_t*)0x7fff002025b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t498;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002025cf = 0x0;
    *(uint8_t*)0x7fff002025ce = 0x0;
    *(uint8_t*)0x7fff002025cd = 0x0;
    *(uint8_t*)0x7fff002025cc = 0x0;
    *(uint8_t*)0x7fff002025cb = 0x0;
    *(uint8_t*)0x7fff002025ca = 0x0;
    *(uint8_t*)0x7fff002025c9 = 0x0;
    *(uint8_t*)0x7fff002025c8 = 0x0;
    *(uint8_t*)0x7fff002025c7 = 0x0;
    *(uint8_t*)0x7fff002025c6 = 0x0;
    *(uint8_t*)0x7fff002025c5 = 0x0;
    *(uint8_t*)0x7fff002025c4 = 0x0;
    *(uint8_t*)0x7fff002025c3 = 0x0;
    *(uint8_t*)0x7fff002025c2 = 0x0;
    *(uint8_t*)0x7fff002025c1 = 0x0;
    *(uint128_t*)0x7fff002025c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002025df = 0x0;
    *(uint8_t*)0x7fff002025de = 0x0;
    *(uint8_t*)0x7fff002025dd = 0x0;
    *(uint8_t*)0x7fff002025dc = 0x0;
    *(uint8_t*)0x7fff002025db = 0x0;
    *(uint8_t*)0x7fff002025da = 0x0;
    *(uint8_t*)0x7fff002025d9 = 0x0;
    *(uint8_t*)0x7fff002025d8 = 0x0;
    *(uint8_t*)0x7fff002025d7 = 0x0;
    *(uint8_t*)0x7fff002025d6 = 0x0;
    *(uint8_t*)0x7fff002025d5 = 0x0;
    *(uint8_t*)0x7fff002025d4 = 0x0;
    *(uint8_t*)0x7fff002025d3 = 0x0;
    *(uint8_t*)0x7fff002025d2 = 0x0;
    *(uint8_t*)0x7fff002025d1 = 0x0;
    *(uint128_t*)0x7fff002025d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002025ef = 0x0;
    *(uint8_t*)0x7fff002025ee = 0x0;
    *(uint8_t*)0x7fff002025ed = 0x0;
    *(uint8_t*)0x7fff002025ec = 0x0;
    *(uint8_t*)0x7fff002025eb = 0x0;
    *(uint8_t*)0x7fff002025ea = 0x0;
    *(uint8_t*)0x7fff002025e9 = 0x0;
    *(uint8_t*)0x7fff002025e8 = 0x0;
    *(uint8_t*)0x7fff002025e7 = 0x0;
    *(uint8_t*)0x7fff002025e6 = 0x0;
    *(uint8_t*)0x7fff002025e5 = 0x0;
    *(uint8_t*)0x7fff002025e4 = 0x0;
    *(uint8_t*)0x7fff002025e3 = 0x0;
    *(uint8_t*)0x7fff002025e2 = 0x0;
    *(uint8_t*)0x7fff002025e1 = 0x0;
    *(uint128_t*)0x7fff002025e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002025ff = 0x0;
    *(uint8_t*)0x7fff002025fe = 0x0;
    *(uint8_t*)0x7fff002025fd = 0x0;
    *(uint8_t*)0x7fff002025fc = 0x0;
    *(uint8_t*)0x7fff002025fb = 0x0;
    *(uint8_t*)0x7fff002025fa = 0x0;
    *(uint8_t*)0x7fff002025f9 = 0x0;
    *(uint8_t*)0x7fff002025f8 = 0x0;
    *(uint8_t*)0x7fff002025f7 = 0x0;
    *(uint8_t*)0x7fff002025f6 = 0x0;
    *(uint8_t*)0x7fff002025f5 = 0x0;
    *(uint8_t*)0x7fff002025f4 = 0x0;
    *(uint8_t*)0x7fff002025f3 = 0x0;
    *(uint8_t*)0x7fff002025f2 = 0x0;
    *(uint8_t*)0x7fff002025f1 = 0x0;
    *(uint128_t*)0x7fff002025f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020260f = 0x0;
    *(uint8_t*)0x7fff0020260e = 0x0;
    *(uint8_t*)0x7fff0020260d = 0x0;
    *(uint8_t*)0x7fff0020260c = 0x0;
    *(uint8_t*)0x7fff0020260b = 0x0;
    *(uint8_t*)0x7fff0020260a = 0x0;
    *(uint8_t*)0x7fff00202609 = 0x0;
    *(uint8_t*)0x7fff00202608 = 0x0;
    *(uint8_t*)0x7fff00202607 = 0x0;
    *(uint8_t*)0x7fff00202606 = 0x0;
    *(uint8_t*)0x7fff00202605 = 0x0;
    *(uint8_t*)0x7fff00202604 = 0x0;
    *(uint8_t*)0x7fff00202603 = 0x0;
    *(uint8_t*)0x7fff00202602 = 0x0;
    *(uint8_t*)0x7fff00202601 = 0x0;
    *(uint128_t*)0x7fff00202600 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020261f = 0x0;
    *(uint8_t*)0x7fff0020261e = 0x0;
    *(uint8_t*)0x7fff0020261d = 0x0;
    *(uint8_t*)0x7fff0020261c = 0x0;
    *(uint8_t*)0x7fff0020261b = 0x0;
    *(uint8_t*)0x7fff0020261a = 0x0;
    *(uint8_t*)0x7fff00202619 = 0x0;
    *(uint8_t*)0x7fff00202618 = 0x0;
    *(uint8_t*)0x7fff00202617 = 0x0;
    *(uint8_t*)0x7fff00202616 = 0x0;
    *(uint8_t*)0x7fff00202615 = 0x0;
    *(uint8_t*)0x7fff00202614 = 0x0;
    *(uint8_t*)0x7fff00202613 = 0x0;
    *(uint8_t*)0x7fff00202612 = 0x0;
    *(uint8_t*)0x7fff00202611 = 0x0;
    *(uint128_t*)0x7fff00202610 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020262f = 0x0;
    *(uint8_t*)0x7fff0020262e = 0x0;
    *(uint8_t*)0x7fff0020262d = 0x0;
    *(uint8_t*)0x7fff0020262c = 0x0;
    *(uint8_t*)0x7fff0020262b = 0x0;
    *(uint8_t*)0x7fff0020262a = 0x0;
    *(uint8_t*)0x7fff00202629 = 0x0;
    *(uint8_t*)0x7fff00202628 = 0x0;
    *(uint8_t*)0x7fff00202627 = 0x0;
    *(uint8_t*)0x7fff00202626 = 0x0;
    *(uint8_t*)0x7fff00202625 = 0x0;
    *(uint8_t*)0x7fff00202624 = 0x0;
    *(uint8_t*)0x7fff00202623 = 0x0;
    *(uint8_t*)0x7fff00202622 = 0x0;
    *(uint8_t*)0x7fff00202621 = 0x0;
    *(uint128_t*)0x7fff00202620 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020263f = 0x0;
    *(uint8_t*)0x7fff0020263e = 0x0;
    *(uint8_t*)0x7fff0020263d = 0x0;
    *(uint8_t*)0x7fff0020263c = 0x0;
    *(uint8_t*)0x7fff0020263b = 0x0;
    *(uint8_t*)0x7fff0020263a = 0x0;
    *(uint8_t*)0x7fff00202639 = 0x0;
    *(uint8_t*)0x7fff00202638 = 0x0;
    *(uint8_t*)0x7fff00202637 = 0x0;
    *(uint8_t*)0x7fff00202636 = 0x0;
    *(uint8_t*)0x7fff00202635 = 0x0;
    *(uint8_t*)0x7fff00202634 = 0x0;
    *(uint8_t*)0x7fff00202633 = 0x0;
    *(uint8_t*)0x7fff00202632 = 0x0;
    *(uint8_t*)0x7fff00202631 = 0x0;
    *(uint128_t*)0x7fff00202630 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t500;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020264f = 0x0;
    *(uint8_t*)0x7fff0020264e = 0x0;
    *(uint8_t*)0x7fff0020264d = 0x0;
    *(uint8_t*)0x7fff0020264c = 0x0;
    *(uint8_t*)0x7fff0020264b = 0x0;
    *(uint8_t*)0x7fff0020264a = 0x0;
    *(uint8_t*)0x7fff00202649 = 0x0;
    *(uint8_t*)0x7fff00202648 = 0x0;
    *(uint8_t*)0x7fff00202647 = 0x0;
    *(uint8_t*)0x7fff00202646 = 0x0;
    *(uint8_t*)0x7fff00202645 = 0x0;
    *(uint8_t*)0x7fff00202644 = 0x0;
    *(uint8_t*)0x7fff00202643 = 0x0;
    *(uint8_t*)0x7fff00202642 = 0x0;
    *(uint8_t*)0x7fff00202641 = 0x0;
    *(uint128_t*)0x7fff00202640 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020265f = 0x0;
    *(uint8_t*)0x7fff0020265e = 0x0;
    *(uint8_t*)0x7fff0020265d = 0x0;
    *(uint8_t*)0x7fff0020265c = 0x0;
    *(uint8_t*)0x7fff0020265b = 0x0;
    *(uint8_t*)0x7fff0020265a = 0x0;
    *(uint8_t*)0x7fff00202659 = 0x0;
    *(uint8_t*)0x7fff00202658 = 0x0;
    *(uint8_t*)0x7fff00202657 = 0x0;
    *(uint8_t*)0x7fff00202656 = 0x0;
    *(uint8_t*)0x7fff00202655 = 0x0;
    *(uint8_t*)0x7fff00202654 = 0x0;
    *(uint8_t*)0x7fff00202653 = 0x0;
    *(uint8_t*)0x7fff00202652 = 0x0;
    *(uint8_t*)0x7fff00202651 = 0x0;
    *(uint128_t*)0x7fff00202650 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020266f = 0x0;
    *(uint8_t*)0x7fff0020266e = 0x0;
    *(uint8_t*)0x7fff0020266d = 0x0;
    *(uint8_t*)0x7fff0020266c = 0x0;
    *(uint8_t*)0x7fff0020266b = 0x0;
    *(uint8_t*)0x7fff0020266a = 0x0;
    *(uint8_t*)0x7fff00202669 = 0x0;
    *(uint8_t*)0x7fff00202668 = 0x0;
    *(uint8_t*)0x7fff00202667 = 0x0;
    *(uint8_t*)0x7fff00202666 = 0x0;
    *(uint8_t*)0x7fff00202665 = 0x0;
    *(uint8_t*)0x7fff00202664 = 0x0;
    *(uint8_t*)0x7fff00202663 = 0x0;
    *(uint8_t*)0x7fff00202662 = 0x0;
    *(uint8_t*)0x7fff00202661 = 0x0;
    *(uint128_t*)0x7fff00202660 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020267f = 0x0;
    *(uint8_t*)0x7fff0020267e = 0x0;
    *(uint8_t*)0x7fff0020267d = 0x0;
    *(uint8_t*)0x7fff0020267c = 0x0;
    *(uint8_t*)0x7fff0020267b = 0x0;
    *(uint8_t*)0x7fff0020267a = 0x0;
    *(uint8_t*)0x7fff00202679 = 0x0;
    *(uint8_t*)0x7fff00202678 = 0x0;
    *(uint8_t*)0x7fff00202677 = 0x0;
    *(uint8_t*)0x7fff00202676 = 0x0;
    *(uint8_t*)0x7fff00202675 = 0x0;
    *(uint8_t*)0x7fff00202674 = 0x0;
    *(uint8_t*)0x7fff00202673 = 0x0;
    *(uint8_t*)0x7fff00202672 = 0x0;
    *(uint8_t*)0x7fff00202671 = 0x0;
    *(uint128_t*)0x7fff00202670 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020268f = 0x0;
    *(uint8_t*)0x7fff0020268e = 0x0;
    *(uint8_t*)0x7fff0020268d = 0x0;
    *(uint8_t*)0x7fff0020268c = 0x0;
    *(uint8_t*)0x7fff0020268b = 0x0;
    *(uint8_t*)0x7fff0020268a = 0x0;
    *(uint8_t*)0x7fff00202689 = 0x0;
    *(uint8_t*)0x7fff00202688 = 0x0;
    *(uint8_t*)0x7fff00202687 = 0x0;
    *(uint8_t*)0x7fff00202686 = 0x0;
    *(uint8_t*)0x7fff00202685 = 0x0;
    *(uint8_t*)0x7fff00202684 = 0x0;
    *(uint8_t*)0x7fff00202683 = 0x0;
    *(uint8_t*)0x7fff00202682 = 0x0;
    *(uint8_t*)0x7fff00202681 = 0x0;
    *(uint128_t*)0x7fff00202680 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020269f = 0x0;
    *(uint8_t*)0x7fff0020269e = 0x0;
    *(uint8_t*)0x7fff0020269d = 0x0;
    *(uint8_t*)0x7fff0020269c = 0x0;
    *(uint8_t*)0x7fff0020269b = 0x0;
    *(uint8_t*)0x7fff0020269a = 0x0;
    *(uint8_t*)0x7fff00202699 = 0x0;
    *(uint8_t*)0x7fff00202698 = 0x0;
    *(uint8_t*)0x7fff00202697 = 0x0;
    *(uint8_t*)0x7fff00202696 = 0x0;
    *(uint8_t*)0x7fff00202695 = 0x0;
    *(uint8_t*)0x7fff00202694 = 0x0;
    *(uint8_t*)0x7fff00202693 = 0x0;
    *(uint8_t*)0x7fff00202692 = 0x0;
    *(uint8_t*)0x7fff00202691 = 0x0;
    *(uint128_t*)0x7fff00202690 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002026af = 0x0;
    *(uint8_t*)0x7fff002026ae = 0x0;
    *(uint8_t*)0x7fff002026ad = 0x0;
    *(uint8_t*)0x7fff002026ac = 0x0;
    *(uint8_t*)0x7fff002026ab = 0x0;
    *(uint8_t*)0x7fff002026aa = 0x0;
    *(uint8_t*)0x7fff002026a9 = 0x0;
    *(uint8_t*)0x7fff002026a8 = 0x0;
    *(uint8_t*)0x7fff002026a7 = 0x0;
    *(uint8_t*)0x7fff002026a6 = 0x0;
    *(uint8_t*)0x7fff002026a5 = 0x0;
    *(uint8_t*)0x7fff002026a4 = 0x0;
    *(uint8_t*)0x7fff002026a3 = 0x0;
    *(uint8_t*)0x7fff002026a2 = 0x0;
    *(uint8_t*)0x7fff002026a1 = 0x0;
    *(uint128_t*)0x7fff002026a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002026bf = 0x0;
    *(uint8_t*)0x7fff002026be = 0x0;
    *(uint8_t*)0x7fff002026bd = 0x0;
    *(uint8_t*)0x7fff002026bc = 0x0;
    *(uint8_t*)0x7fff002026bb = 0x0;
    *(uint8_t*)0x7fff002026ba = 0x0;
    *(uint8_t*)0x7fff002026b9 = 0x0;
    *(uint8_t*)0x7fff002026b8 = 0x0;
    *(uint8_t*)0x7fff002026b7 = 0x0;
    *(uint8_t*)0x7fff002026b6 = 0x0;
    *(uint8_t*)0x7fff002026b5 = 0x0;
    *(uint8_t*)0x7fff002026b4 = 0x0;
    *(uint8_t*)0x7fff002026b3 = 0x0;
    *(uint8_t*)0x7fff002026b2 = 0x0;
    *(uint8_t*)0x7fff002026b1 = 0x0;
    *(uint128_t*)0x7fff002026b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t502;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002026cf = 0x0;
    *(uint8_t*)0x7fff002026ce = 0x0;
    *(uint8_t*)0x7fff002026cd = 0x0;
    *(uint8_t*)0x7fff002026cc = 0x0;
    *(uint8_t*)0x7fff002026cb = 0x0;
    *(uint8_t*)0x7fff002026ca = 0x0;
    *(uint8_t*)0x7fff002026c9 = 0x0;
    *(uint8_t*)0x7fff002026c8 = 0x0;
    *(uint8_t*)0x7fff002026c7 = 0x0;
    *(uint8_t*)0x7fff002026c6 = 0x0;
    *(uint8_t*)0x7fff002026c5 = 0x0;
    *(uint8_t*)0x7fff002026c4 = 0x0;
    *(uint8_t*)0x7fff002026c3 = 0x0;
    *(uint8_t*)0x7fff002026c2 = 0x0;
    *(uint8_t*)0x7fff002026c1 = 0x0;
    *(uint128_t*)0x7fff002026c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002026df = 0x0;
    *(uint8_t*)0x7fff002026de = 0x0;
    *(uint8_t*)0x7fff002026dd = 0x0;
    *(uint8_t*)0x7fff002026dc = 0x0;
    *(uint8_t*)0x7fff002026db = 0x0;
    *(uint8_t*)0x7fff002026da = 0x0;
    *(uint8_t*)0x7fff002026d9 = 0x0;
    *(uint8_t*)0x7fff002026d8 = 0x0;
    *(uint8_t*)0x7fff002026d7 = 0x0;
    *(uint8_t*)0x7fff002026d6 = 0x0;
    *(uint8_t*)0x7fff002026d5 = 0x0;
    *(uint8_t*)0x7fff002026d4 = 0x0;
    *(uint8_t*)0x7fff002026d3 = 0x0;
    *(uint8_t*)0x7fff002026d2 = 0x0;
    *(uint8_t*)0x7fff002026d1 = 0x0;
    *(uint128_t*)0x7fff002026d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002026ef = 0x0;
    *(uint8_t*)0x7fff002026ee = 0x0;
    *(uint8_t*)0x7fff002026ed = 0x0;
    *(uint8_t*)0x7fff002026ec = 0x0;
    *(uint8_t*)0x7fff002026eb = 0x0;
    *(uint8_t*)0x7fff002026ea = 0x0;
    *(uint8_t*)0x7fff002026e9 = 0x0;
    *(uint8_t*)0x7fff002026e8 = 0x0;
    *(uint8_t*)0x7fff002026e7 = 0x0;
    *(uint8_t*)0x7fff002026e6 = 0x0;
    *(uint8_t*)0x7fff002026e5 = 0x0;
    *(uint8_t*)0x7fff002026e4 = 0x0;
    *(uint8_t*)0x7fff002026e3 = 0x0;
    *(uint8_t*)0x7fff002026e2 = 0x0;
    *(uint8_t*)0x7fff002026e1 = 0x0;
    *(uint128_t*)0x7fff002026e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002026ff = 0x0;
    *(uint8_t*)0x7fff002026fe = 0x0;
    *(uint8_t*)0x7fff002026fd = 0x0;
    *(uint8_t*)0x7fff002026fc = 0x0;
    *(uint8_t*)0x7fff002026fb = 0x0;
    *(uint8_t*)0x7fff002026fa = 0x0;
    *(uint8_t*)0x7fff002026f9 = 0x0;
    *(uint8_t*)0x7fff002026f8 = 0x0;
    *(uint8_t*)0x7fff002026f7 = 0x0;
    *(uint8_t*)0x7fff002026f6 = 0x0;
    *(uint8_t*)0x7fff002026f5 = 0x0;
    *(uint8_t*)0x7fff002026f4 = 0x0;
    *(uint8_t*)0x7fff002026f3 = 0x0;
    *(uint8_t*)0x7fff002026f2 = 0x0;
    *(uint8_t*)0x7fff002026f1 = 0x0;
    *(uint128_t*)0x7fff002026f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020270f = 0x0;
    *(uint8_t*)0x7fff0020270e = 0x0;
    *(uint8_t*)0x7fff0020270d = 0x0;
    *(uint8_t*)0x7fff0020270c = 0x0;
    *(uint8_t*)0x7fff0020270b = 0x0;
    *(uint8_t*)0x7fff0020270a = 0x0;
    *(uint8_t*)0x7fff00202709 = 0x0;
    *(uint8_t*)0x7fff00202708 = 0x0;
    *(uint8_t*)0x7fff00202707 = 0x0;
    *(uint8_t*)0x7fff00202706 = 0x0;
    *(uint8_t*)0x7fff00202705 = 0x0;
    *(uint8_t*)0x7fff00202704 = 0x0;
    *(uint8_t*)0x7fff00202703 = 0x0;
    *(uint8_t*)0x7fff00202702 = 0x0;
    *(uint8_t*)0x7fff00202701 = 0x0;
    *(uint128_t*)0x7fff00202700 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020271f = 0x0;
    *(uint8_t*)0x7fff0020271e = 0x0;
    *(uint8_t*)0x7fff0020271d = 0x0;
    *(uint8_t*)0x7fff0020271c = 0x0;
    *(uint8_t*)0x7fff0020271b = 0x0;
    *(uint8_t*)0x7fff0020271a = 0x0;
    *(uint8_t*)0x7fff00202719 = 0x0;
    *(uint8_t*)0x7fff00202718 = 0x0;
    *(uint8_t*)0x7fff00202717 = 0x0;
    *(uint8_t*)0x7fff00202716 = 0x0;
    *(uint8_t*)0x7fff00202715 = 0x0;
    *(uint8_t*)0x7fff00202714 = 0x0;
    *(uint8_t*)0x7fff00202713 = 0x0;
    *(uint8_t*)0x7fff00202712 = 0x0;
    *(uint8_t*)0x7fff00202711 = 0x0;
    *(uint128_t*)0x7fff00202710 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020272f = 0x0;
    *(uint8_t*)0x7fff0020272e = 0x0;
    *(uint8_t*)0x7fff0020272d = 0x0;
    *(uint8_t*)0x7fff0020272c = 0x0;
    *(uint8_t*)0x7fff0020272b = 0x0;
    *(uint8_t*)0x7fff0020272a = 0x0;
    *(uint8_t*)0x7fff00202729 = 0x0;
    *(uint8_t*)0x7fff00202728 = 0x0;
    *(uint8_t*)0x7fff00202727 = 0x0;
    *(uint8_t*)0x7fff00202726 = 0x0;
    *(uint8_t*)0x7fff00202725 = 0x0;
    *(uint8_t*)0x7fff00202724 = 0x0;
    *(uint8_t*)0x7fff00202723 = 0x0;
    *(uint8_t*)0x7fff00202722 = 0x0;
    *(uint8_t*)0x7fff00202721 = 0x0;
    *(uint128_t*)0x7fff00202720 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020273f = 0x0;
    *(uint8_t*)0x7fff0020273e = 0x0;
    *(uint8_t*)0x7fff0020273d = 0x0;
    *(uint8_t*)0x7fff0020273c = 0x0;
    *(uint8_t*)0x7fff0020273b = 0x0;
    *(uint8_t*)0x7fff0020273a = 0x0;
    *(uint8_t*)0x7fff00202739 = 0x0;
    *(uint8_t*)0x7fff00202738 = 0x0;
    *(uint8_t*)0x7fff00202737 = 0x0;
    *(uint8_t*)0x7fff00202736 = 0x0;
    *(uint8_t*)0x7fff00202735 = 0x0;
    *(uint8_t*)0x7fff00202734 = 0x0;
    *(uint8_t*)0x7fff00202733 = 0x0;
    *(uint8_t*)0x7fff00202732 = 0x0;
    *(uint8_t*)0x7fff00202731 = 0x0;
    *(uint128_t*)0x7fff00202730 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t504;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020274f = 0x0;
    *(uint8_t*)0x7fff0020274e = 0x0;
    *(uint8_t*)0x7fff0020274d = 0x0;
    *(uint8_t*)0x7fff0020274c = 0x0;
    *(uint8_t*)0x7fff0020274b = 0x0;
    *(uint8_t*)0x7fff0020274a = 0x0;
    *(uint8_t*)0x7fff00202749 = 0x0;
    *(uint8_t*)0x7fff00202748 = 0x0;
    *(uint8_t*)0x7fff00202747 = 0x0;
    *(uint8_t*)0x7fff00202746 = 0x0;
    *(uint8_t*)0x7fff00202745 = 0x0;
    *(uint8_t*)0x7fff00202744 = 0x0;
    *(uint8_t*)0x7fff00202743 = 0x0;
    *(uint8_t*)0x7fff00202742 = 0x0;
    *(uint8_t*)0x7fff00202741 = 0x0;
    *(uint128_t*)0x7fff00202740 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020275f = 0x0;
    *(uint8_t*)0x7fff0020275e = 0x0;
    *(uint8_t*)0x7fff0020275d = 0x0;
    *(uint8_t*)0x7fff0020275c = 0x0;
    *(uint8_t*)0x7fff0020275b = 0x0;
    *(uint8_t*)0x7fff0020275a = 0x0;
    *(uint8_t*)0x7fff00202759 = 0x0;
    *(uint8_t*)0x7fff00202758 = 0x0;
    *(uint8_t*)0x7fff00202757 = 0x0;
    *(uint8_t*)0x7fff00202756 = 0x0;
    *(uint8_t*)0x7fff00202755 = 0x0;
    *(uint8_t*)0x7fff00202754 = 0x0;
    *(uint8_t*)0x7fff00202753 = 0x0;
    *(uint8_t*)0x7fff00202752 = 0x0;
    *(uint8_t*)0x7fff00202751 = 0x0;
    *(uint128_t*)0x7fff00202750 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020276f = 0x0;
    *(uint8_t*)0x7fff0020276e = 0x0;
    *(uint8_t*)0x7fff0020276d = 0x0;
    *(uint8_t*)0x7fff0020276c = 0x0;
    *(uint8_t*)0x7fff0020276b = 0x0;
    *(uint8_t*)0x7fff0020276a = 0x0;
    *(uint8_t*)0x7fff00202769 = 0x0;
    *(uint8_t*)0x7fff00202768 = 0x0;
    *(uint8_t*)0x7fff00202767 = 0x0;
    *(uint8_t*)0x7fff00202766 = 0x0;
    *(uint8_t*)0x7fff00202765 = 0x0;
    *(uint8_t*)0x7fff00202764 = 0x0;
    *(uint8_t*)0x7fff00202763 = 0x0;
    *(uint8_t*)0x7fff00202762 = 0x0;
    *(uint8_t*)0x7fff00202761 = 0x0;
    *(uint128_t*)0x7fff00202760 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020277f = 0x0;
    *(uint8_t*)0x7fff0020277e = 0x0;
    *(uint8_t*)0x7fff0020277d = 0x0;
    *(uint8_t*)0x7fff0020277c = 0x0;
    *(uint8_t*)0x7fff0020277b = 0x0;
    *(uint8_t*)0x7fff0020277a = 0x0;
    *(uint8_t*)0x7fff00202779 = 0x0;
    *(uint8_t*)0x7fff00202778 = 0x0;
    *(uint8_t*)0x7fff00202777 = 0x0;
    *(uint8_t*)0x7fff00202776 = 0x0;
    *(uint8_t*)0x7fff00202775 = 0x0;
    *(uint8_t*)0x7fff00202774 = 0x0;
    *(uint8_t*)0x7fff00202773 = 0x0;
    *(uint8_t*)0x7fff00202772 = 0x0;
    *(uint8_t*)0x7fff00202771 = 0x0;
    *(uint128_t*)0x7fff00202770 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020278f = 0x0;
    *(uint8_t*)0x7fff0020278e = 0x0;
    *(uint8_t*)0x7fff0020278d = 0x0;
    *(uint8_t*)0x7fff0020278c = 0x0;
    *(uint8_t*)0x7fff0020278b = 0x0;
    *(uint8_t*)0x7fff0020278a = 0x0;
    *(uint8_t*)0x7fff00202789 = 0x0;
    *(uint8_t*)0x7fff00202788 = 0x0;
    *(uint8_t*)0x7fff00202787 = 0x0;
    *(uint8_t*)0x7fff00202786 = 0x0;
    *(uint8_t*)0x7fff00202785 = 0x0;
    *(uint8_t*)0x7fff00202784 = 0x0;
    *(uint8_t*)0x7fff00202783 = 0x0;
    *(uint8_t*)0x7fff00202782 = 0x0;
    *(uint8_t*)0x7fff00202781 = 0x0;
    *(uint128_t*)0x7fff00202780 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020279f = 0x0;
    *(uint8_t*)0x7fff0020279e = 0x0;
    *(uint8_t*)0x7fff0020279d = 0x0;
    *(uint8_t*)0x7fff0020279c = 0x0;
    *(uint8_t*)0x7fff0020279b = 0x0;
    *(uint8_t*)0x7fff0020279a = 0x0;
    *(uint8_t*)0x7fff00202799 = 0x0;
    *(uint8_t*)0x7fff00202798 = 0x0;
    *(uint8_t*)0x7fff00202797 = 0x0;
    *(uint8_t*)0x7fff00202796 = 0x0;
    *(uint8_t*)0x7fff00202795 = 0x0;
    *(uint8_t*)0x7fff00202794 = 0x0;
    *(uint8_t*)0x7fff00202793 = 0x0;
    *(uint8_t*)0x7fff00202792 = 0x0;
    *(uint8_t*)0x7fff00202791 = 0x0;
    *(uint128_t*)0x7fff00202790 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002027af = 0x0;
    *(uint8_t*)0x7fff002027ae = 0x0;
    *(uint8_t*)0x7fff002027ad = 0x0;
    *(uint8_t*)0x7fff002027ac = 0x0;
    *(uint8_t*)0x7fff002027ab = 0x0;
    *(uint8_t*)0x7fff002027aa = 0x0;
    *(uint8_t*)0x7fff002027a9 = 0x0;
    *(uint8_t*)0x7fff002027a8 = 0x0;
    *(uint8_t*)0x7fff002027a7 = 0x0;
    *(uint8_t*)0x7fff002027a6 = 0x0;
    *(uint8_t*)0x7fff002027a5 = 0x0;
    *(uint8_t*)0x7fff002027a4 = 0x0;
    *(uint8_t*)0x7fff002027a3 = 0x0;
    *(uint8_t*)0x7fff002027a2 = 0x0;
    *(uint8_t*)0x7fff002027a1 = 0x0;
    *(uint128_t*)0x7fff002027a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002027bf = 0x0;
    *(uint8_t*)0x7fff002027be = 0x0;
    *(uint8_t*)0x7fff002027bd = 0x0;
    *(uint8_t*)0x7fff002027bc = 0x0;
    *(uint8_t*)0x7fff002027bb = 0x0;
    *(uint8_t*)0x7fff002027ba = 0x0;
    *(uint8_t*)0x7fff002027b9 = 0x0;
    *(uint8_t*)0x7fff002027b8 = 0x0;
    *(uint8_t*)0x7fff002027b7 = 0x0;
    *(uint8_t*)0x7fff002027b6 = 0x0;
    *(uint8_t*)0x7fff002027b5 = 0x0;
    *(uint8_t*)0x7fff002027b4 = 0x0;
    *(uint8_t*)0x7fff002027b3 = 0x0;
    *(uint8_t*)0x7fff002027b2 = 0x0;
    *(uint8_t*)0x7fff002027b1 = 0x0;
    *(uint128_t*)0x7fff002027b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t506;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002027cf = 0x0;
    *(uint8_t*)0x7fff002027ce = 0x0;
    *(uint8_t*)0x7fff002027cd = 0x0;
    *(uint8_t*)0x7fff002027cc = 0x0;
    *(uint8_t*)0x7fff002027cb = 0x0;
    *(uint8_t*)0x7fff002027ca = 0x0;
    *(uint8_t*)0x7fff002027c9 = 0x0;
    *(uint8_t*)0x7fff002027c8 = 0x0;
    *(uint8_t*)0x7fff002027c7 = 0x0;
    *(uint8_t*)0x7fff002027c6 = 0x0;
    *(uint8_t*)0x7fff002027c5 = 0x0;
    *(uint8_t*)0x7fff002027c4 = 0x0;
    *(uint8_t*)0x7fff002027c3 = 0x0;
    *(uint8_t*)0x7fff002027c2 = 0x0;
    *(uint8_t*)0x7fff002027c1 = 0x0;
    *(uint128_t*)0x7fff002027c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002027df = 0x0;
    *(uint8_t*)0x7fff002027de = 0x0;
    *(uint8_t*)0x7fff002027dd = 0x0;
    *(uint8_t*)0x7fff002027dc = 0x0;
    *(uint8_t*)0x7fff002027db = 0x0;
    *(uint8_t*)0x7fff002027da = 0x0;
    *(uint8_t*)0x7fff002027d9 = 0x0;
    *(uint8_t*)0x7fff002027d8 = 0x0;
    *(uint8_t*)0x7fff002027d7 = 0x0;
    *(uint8_t*)0x7fff002027d6 = 0x0;
    *(uint8_t*)0x7fff002027d5 = 0x0;
    *(uint8_t*)0x7fff002027d4 = 0x0;
    *(uint8_t*)0x7fff002027d3 = 0x0;
    *(uint8_t*)0x7fff002027d2 = 0x0;
    *(uint8_t*)0x7fff002027d1 = 0x0;
    *(uint128_t*)0x7fff002027d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002027ef = 0x0;
    *(uint8_t*)0x7fff002027ee = 0x0;
    *(uint8_t*)0x7fff002027ed = 0x0;
    *(uint8_t*)0x7fff002027ec = 0x0;
    *(uint8_t*)0x7fff002027eb = 0x0;
    *(uint8_t*)0x7fff002027ea = 0x0;
    *(uint8_t*)0x7fff002027e9 = 0x0;
    *(uint8_t*)0x7fff002027e8 = 0x0;
    *(uint8_t*)0x7fff002027e7 = 0x0;
    *(uint8_t*)0x7fff002027e6 = 0x0;
    *(uint8_t*)0x7fff002027e5 = 0x0;
    *(uint8_t*)0x7fff002027e4 = 0x0;
    *(uint8_t*)0x7fff002027e3 = 0x0;
    *(uint8_t*)0x7fff002027e2 = 0x0;
    *(uint8_t*)0x7fff002027e1 = 0x0;
    *(uint128_t*)0x7fff002027e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002027ff = 0x0;
    *(uint8_t*)0x7fff002027fe = 0x0;
    *(uint8_t*)0x7fff002027fd = 0x0;
    *(uint8_t*)0x7fff002027fc = 0x0;
    *(uint8_t*)0x7fff002027fb = 0x0;
    *(uint8_t*)0x7fff002027fa = 0x0;
    *(uint8_t*)0x7fff002027f9 = 0x0;
    *(uint8_t*)0x7fff002027f8 = 0x0;
    *(uint8_t*)0x7fff002027f7 = 0x0;
    *(uint8_t*)0x7fff002027f6 = 0x0;
    *(uint8_t*)0x7fff002027f5 = 0x0;
    *(uint8_t*)0x7fff002027f4 = 0x0;
    *(uint8_t*)0x7fff002027f3 = 0x0;
    *(uint8_t*)0x7fff002027f2 = 0x0;
    *(uint8_t*)0x7fff002027f1 = 0x0;
    *(uint128_t*)0x7fff002027f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020280f = 0x0;
    *(uint8_t*)0x7fff0020280e = 0x0;
    *(uint8_t*)0x7fff0020280d = 0x0;
    *(uint8_t*)0x7fff0020280c = 0x0;
    *(uint8_t*)0x7fff0020280b = 0x0;
    *(uint8_t*)0x7fff0020280a = 0x0;
    *(uint8_t*)0x7fff00202809 = 0x0;
    *(uint8_t*)0x7fff00202808 = 0x0;
    *(uint8_t*)0x7fff00202807 = 0x0;
    *(uint8_t*)0x7fff00202806 = 0x0;
    *(uint8_t*)0x7fff00202805 = 0x0;
    *(uint8_t*)0x7fff00202804 = 0x0;
    *(uint8_t*)0x7fff00202803 = 0x0;
    *(uint8_t*)0x7fff00202802 = 0x0;
    *(uint8_t*)0x7fff00202801 = 0x0;
    *(uint128_t*)0x7fff00202800 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020281f = 0x0;
    *(uint8_t*)0x7fff0020281e = 0x0;
    *(uint8_t*)0x7fff0020281d = 0x0;
    *(uint8_t*)0x7fff0020281c = 0x0;
    *(uint8_t*)0x7fff0020281b = 0x0;
    *(uint8_t*)0x7fff0020281a = 0x0;
    *(uint8_t*)0x7fff00202819 = 0x0;
    *(uint8_t*)0x7fff00202818 = 0x0;
    *(uint8_t*)0x7fff00202817 = 0x0;
    *(uint8_t*)0x7fff00202816 = 0x0;
    *(uint8_t*)0x7fff00202815 = 0x0;
    *(uint8_t*)0x7fff00202814 = 0x0;
    *(uint8_t*)0x7fff00202813 = 0x0;
    *(uint8_t*)0x7fff00202812 = 0x0;
    *(uint8_t*)0x7fff00202811 = 0x0;
    *(uint128_t*)0x7fff00202810 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020282f = 0x0;
    *(uint8_t*)0x7fff0020282e = 0x0;
    *(uint8_t*)0x7fff0020282d = 0x0;
    *(uint8_t*)0x7fff0020282c = 0x0;
    *(uint8_t*)0x7fff0020282b = 0x0;
    *(uint8_t*)0x7fff0020282a = 0x0;
    *(uint8_t*)0x7fff00202829 = 0x0;
    *(uint8_t*)0x7fff00202828 = 0x0;
    *(uint8_t*)0x7fff00202827 = 0x0;
    *(uint8_t*)0x7fff00202826 = 0x0;
    *(uint8_t*)0x7fff00202825 = 0x0;
    *(uint8_t*)0x7fff00202824 = 0x0;
    *(uint8_t*)0x7fff00202823 = 0x0;
    *(uint8_t*)0x7fff00202822 = 0x0;
    *(uint8_t*)0x7fff00202821 = 0x0;
    *(uint128_t*)0x7fff00202820 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020283f = 0x0;
    *(uint8_t*)0x7fff0020283e = 0x0;
    *(uint8_t*)0x7fff0020283d = 0x0;
    *(uint8_t*)0x7fff0020283c = 0x0;
    *(uint8_t*)0x7fff0020283b = 0x0;
    *(uint8_t*)0x7fff0020283a = 0x0;
    *(uint8_t*)0x7fff00202839 = 0x0;
    *(uint8_t*)0x7fff00202838 = 0x0;
    *(uint8_t*)0x7fff00202837 = 0x0;
    *(uint8_t*)0x7fff00202836 = 0x0;
    *(uint8_t*)0x7fff00202835 = 0x0;
    *(uint8_t*)0x7fff00202834 = 0x0;
    *(uint8_t*)0x7fff00202833 = 0x0;
    *(uint8_t*)0x7fff00202832 = 0x0;
    *(uint8_t*)0x7fff00202831 = 0x0;
    *(uint128_t*)0x7fff00202830 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t508;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020284f = 0x0;
    *(uint8_t*)0x7fff0020284e = 0x0;
    *(uint8_t*)0x7fff0020284d = 0x0;
    *(uint8_t*)0x7fff0020284c = 0x0;
    *(uint8_t*)0x7fff0020284b = 0x0;
    *(uint8_t*)0x7fff0020284a = 0x0;
    *(uint8_t*)0x7fff00202849 = 0x0;
    *(uint8_t*)0x7fff00202848 = 0x0;
    *(uint8_t*)0x7fff00202847 = 0x0;
    *(uint8_t*)0x7fff00202846 = 0x0;
    *(uint8_t*)0x7fff00202845 = 0x0;
    *(uint8_t*)0x7fff00202844 = 0x0;
    *(uint8_t*)0x7fff00202843 = 0x0;
    *(uint8_t*)0x7fff00202842 = 0x0;
    *(uint8_t*)0x7fff00202841 = 0x0;
    *(uint128_t*)0x7fff00202840 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020285f = 0x0;
    *(uint8_t*)0x7fff0020285e = 0x0;
    *(uint8_t*)0x7fff0020285d = 0x0;
    *(uint8_t*)0x7fff0020285c = 0x0;
    *(uint8_t*)0x7fff0020285b = 0x0;
    *(uint8_t*)0x7fff0020285a = 0x0;
    *(uint8_t*)0x7fff00202859 = 0x0;
    *(uint8_t*)0x7fff00202858 = 0x0;
    *(uint8_t*)0x7fff00202857 = 0x0;
    *(uint8_t*)0x7fff00202856 = 0x0;
    *(uint8_t*)0x7fff00202855 = 0x0;
    *(uint8_t*)0x7fff00202854 = 0x0;
    *(uint8_t*)0x7fff00202853 = 0x0;
    *(uint8_t*)0x7fff00202852 = 0x0;
    *(uint8_t*)0x7fff00202851 = 0x0;
    *(uint128_t*)0x7fff00202850 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020286f = 0x0;
    *(uint8_t*)0x7fff0020286e = 0x0;
    *(uint8_t*)0x7fff0020286d = 0x0;
    *(uint8_t*)0x7fff0020286c = 0x0;
    *(uint8_t*)0x7fff0020286b = 0x0;
    *(uint8_t*)0x7fff0020286a = 0x0;
    *(uint8_t*)0x7fff00202869 = 0x0;
    *(uint8_t*)0x7fff00202868 = 0x0;
    *(uint8_t*)0x7fff00202867 = 0x0;
    *(uint8_t*)0x7fff00202866 = 0x0;
    *(uint8_t*)0x7fff00202865 = 0x0;
    *(uint8_t*)0x7fff00202864 = 0x0;
    *(uint8_t*)0x7fff00202863 = 0x0;
    *(uint8_t*)0x7fff00202862 = 0x0;
    *(uint8_t*)0x7fff00202861 = 0x0;
    *(uint128_t*)0x7fff00202860 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020287f = 0x0;
    *(uint8_t*)0x7fff0020287e = 0x0;
    *(uint8_t*)0x7fff0020287d = 0x0;
    *(uint8_t*)0x7fff0020287c = 0x0;
    *(uint8_t*)0x7fff0020287b = 0x0;
    *(uint8_t*)0x7fff0020287a = 0x0;
    *(uint8_t*)0x7fff00202879 = 0x0;
    *(uint8_t*)0x7fff00202878 = 0x0;
    *(uint8_t*)0x7fff00202877 = 0x0;
    *(uint8_t*)0x7fff00202876 = 0x0;
    *(uint8_t*)0x7fff00202875 = 0x0;
    *(uint8_t*)0x7fff00202874 = 0x0;
    *(uint8_t*)0x7fff00202873 = 0x0;
    *(uint8_t*)0x7fff00202872 = 0x0;
    *(uint8_t*)0x7fff00202871 = 0x0;
    *(uint128_t*)0x7fff00202870 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020288f = 0x0;
    *(uint8_t*)0x7fff0020288e = 0x0;
    *(uint8_t*)0x7fff0020288d = 0x0;
    *(uint8_t*)0x7fff0020288c = 0x0;
    *(uint8_t*)0x7fff0020288b = 0x0;
    *(uint8_t*)0x7fff0020288a = 0x0;
    *(uint8_t*)0x7fff00202889 = 0x0;
    *(uint8_t*)0x7fff00202888 = 0x0;
    *(uint8_t*)0x7fff00202887 = 0x0;
    *(uint8_t*)0x7fff00202886 = 0x0;
    *(uint8_t*)0x7fff00202885 = 0x0;
    *(uint8_t*)0x7fff00202884 = 0x0;
    *(uint8_t*)0x7fff00202883 = 0x0;
    *(uint8_t*)0x7fff00202882 = 0x0;
    *(uint8_t*)0x7fff00202881 = 0x0;
    *(uint128_t*)0x7fff00202880 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020289f = 0x0;
    *(uint8_t*)0x7fff0020289e = 0x0;
    *(uint8_t*)0x7fff0020289d = 0x0;
    *(uint8_t*)0x7fff0020289c = 0x0;
    *(uint8_t*)0x7fff0020289b = 0x0;
    *(uint8_t*)0x7fff0020289a = 0x0;
    *(uint8_t*)0x7fff00202899 = 0x0;
    *(uint8_t*)0x7fff00202898 = 0x0;
    *(uint8_t*)0x7fff00202897 = 0x0;
    *(uint8_t*)0x7fff00202896 = 0x0;
    *(uint8_t*)0x7fff00202895 = 0x0;
    *(uint8_t*)0x7fff00202894 = 0x0;
    *(uint8_t*)0x7fff00202893 = 0x0;
    *(uint8_t*)0x7fff00202892 = 0x0;
    *(uint8_t*)0x7fff00202891 = 0x0;
    *(uint128_t*)0x7fff00202890 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002028af = 0x0;
    *(uint8_t*)0x7fff002028ae = 0x0;
    *(uint8_t*)0x7fff002028ad = 0x0;
    *(uint8_t*)0x7fff002028ac = 0x0;
    *(uint8_t*)0x7fff002028ab = 0x0;
    *(uint8_t*)0x7fff002028aa = 0x0;
    *(uint8_t*)0x7fff002028a9 = 0x0;
    *(uint8_t*)0x7fff002028a8 = 0x0;
    *(uint8_t*)0x7fff002028a7 = 0x0;
    *(uint8_t*)0x7fff002028a6 = 0x0;
    *(uint8_t*)0x7fff002028a5 = 0x0;
    *(uint8_t*)0x7fff002028a4 = 0x0;
    *(uint8_t*)0x7fff002028a3 = 0x0;
    *(uint8_t*)0x7fff002028a2 = 0x0;
    *(uint8_t*)0x7fff002028a1 = 0x0;
    *(uint128_t*)0x7fff002028a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002028bf = 0x0;
    *(uint8_t*)0x7fff002028be = 0x0;
    *(uint8_t*)0x7fff002028bd = 0x0;
    *(uint8_t*)0x7fff002028bc = 0x0;
    *(uint8_t*)0x7fff002028bb = 0x0;
    *(uint8_t*)0x7fff002028ba = 0x0;
    *(uint8_t*)0x7fff002028b9 = 0x0;
    *(uint8_t*)0x7fff002028b8 = 0x0;
    *(uint8_t*)0x7fff002028b7 = 0x0;
    *(uint8_t*)0x7fff002028b6 = 0x0;
    *(uint8_t*)0x7fff002028b5 = 0x0;
    *(uint8_t*)0x7fff002028b4 = 0x0;
    *(uint8_t*)0x7fff002028b3 = 0x0;
    *(uint8_t*)0x7fff002028b2 = 0x0;
    *(uint8_t*)0x7fff002028b1 = 0x0;
    *(uint128_t*)0x7fff002028b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t510;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002028cf = 0x0;
    *(uint8_t*)0x7fff002028ce = 0x0;
    *(uint8_t*)0x7fff002028cd = 0x0;
    *(uint8_t*)0x7fff002028cc = 0x0;
    *(uint8_t*)0x7fff002028cb = 0x0;
    *(uint8_t*)0x7fff002028ca = 0x0;
    *(uint8_t*)0x7fff002028c9 = 0x0;
    *(uint8_t*)0x7fff002028c8 = 0x0;
    *(uint8_t*)0x7fff002028c7 = 0x0;
    *(uint8_t*)0x7fff002028c6 = 0x0;
    *(uint8_t*)0x7fff002028c5 = 0x0;
    *(uint8_t*)0x7fff002028c4 = 0x0;
    *(uint8_t*)0x7fff002028c3 = 0x0;
    *(uint8_t*)0x7fff002028c2 = 0x0;
    *(uint8_t*)0x7fff002028c1 = 0x0;
    *(uint128_t*)0x7fff002028c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002028df = 0x0;
    *(uint8_t*)0x7fff002028de = 0x0;
    *(uint8_t*)0x7fff002028dd = 0x0;
    *(uint8_t*)0x7fff002028dc = 0x0;
    *(uint8_t*)0x7fff002028db = 0x0;
    *(uint8_t*)0x7fff002028da = 0x0;
    *(uint8_t*)0x7fff002028d9 = 0x0;
    *(uint8_t*)0x7fff002028d8 = 0x0;
    *(uint8_t*)0x7fff002028d7 = 0x0;
    *(uint8_t*)0x7fff002028d6 = 0x0;
    *(uint8_t*)0x7fff002028d5 = 0x0;
    *(uint8_t*)0x7fff002028d4 = 0x0;
    *(uint8_t*)0x7fff002028d3 = 0x0;
    *(uint8_t*)0x7fff002028d2 = 0x0;
    *(uint8_t*)0x7fff002028d1 = 0x0;
    *(uint128_t*)0x7fff002028d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002028ef = 0x0;
    *(uint8_t*)0x7fff002028ee = 0x0;
    *(uint8_t*)0x7fff002028ed = 0x0;
    *(uint8_t*)0x7fff002028ec = 0x0;
    *(uint8_t*)0x7fff002028eb = 0x0;
    *(uint8_t*)0x7fff002028ea = 0x0;
    *(uint8_t*)0x7fff002028e9 = 0x0;
    *(uint8_t*)0x7fff002028e8 = 0x0;
    *(uint8_t*)0x7fff002028e7 = 0x0;
    *(uint8_t*)0x7fff002028e6 = 0x0;
    *(uint8_t*)0x7fff002028e5 = 0x0;
    *(uint8_t*)0x7fff002028e4 = 0x0;
    *(uint8_t*)0x7fff002028e3 = 0x0;
    *(uint8_t*)0x7fff002028e2 = 0x0;
    *(uint8_t*)0x7fff002028e1 = 0x0;
    *(uint128_t*)0x7fff002028e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002028ff = 0x0;
    *(uint8_t*)0x7fff002028fe = 0x0;
    *(uint8_t*)0x7fff002028fd = 0x0;
    *(uint8_t*)0x7fff002028fc = 0x0;
    *(uint8_t*)0x7fff002028fb = 0x0;
    *(uint8_t*)0x7fff002028fa = 0x0;
    *(uint8_t*)0x7fff002028f9 = 0x0;
    *(uint8_t*)0x7fff002028f8 = 0x0;
    *(uint8_t*)0x7fff002028f7 = 0x0;
    *(uint8_t*)0x7fff002028f6 = 0x0;
    *(uint8_t*)0x7fff002028f5 = 0x0;
    *(uint8_t*)0x7fff002028f4 = 0x0;
    *(uint8_t*)0x7fff002028f3 = 0x0;
    *(uint8_t*)0x7fff002028f2 = 0x0;
    *(uint8_t*)0x7fff002028f1 = 0x0;
    *(uint128_t*)0x7fff002028f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020290f = 0x0;
    *(uint8_t*)0x7fff0020290e = 0x0;
    *(uint8_t*)0x7fff0020290d = 0x0;
    *(uint8_t*)0x7fff0020290c = 0x0;
    *(uint8_t*)0x7fff0020290b = 0x0;
    *(uint8_t*)0x7fff0020290a = 0x0;
    *(uint8_t*)0x7fff00202909 = 0x0;
    *(uint8_t*)0x7fff00202908 = 0x0;
    *(uint8_t*)0x7fff00202907 = 0x0;
    *(uint8_t*)0x7fff00202906 = 0x0;
    *(uint8_t*)0x7fff00202905 = 0x0;
    *(uint8_t*)0x7fff00202904 = 0x0;
    *(uint8_t*)0x7fff00202903 = 0x0;
    *(uint8_t*)0x7fff00202902 = 0x0;
    *(uint8_t*)0x7fff00202901 = 0x0;
    *(uint128_t*)0x7fff00202900 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020291f = 0x0;
    *(uint8_t*)0x7fff0020291e = 0x0;
    *(uint8_t*)0x7fff0020291d = 0x0;
    *(uint8_t*)0x7fff0020291c = 0x0;
    *(uint8_t*)0x7fff0020291b = 0x0;
    *(uint8_t*)0x7fff0020291a = 0x0;
    *(uint8_t*)0x7fff00202919 = 0x0;
    *(uint8_t*)0x7fff00202918 = 0x0;
    *(uint8_t*)0x7fff00202917 = 0x0;
    *(uint8_t*)0x7fff00202916 = 0x0;
    *(uint8_t*)0x7fff00202915 = 0x0;
    *(uint8_t*)0x7fff00202914 = 0x0;
    *(uint8_t*)0x7fff00202913 = 0x0;
    *(uint8_t*)0x7fff00202912 = 0x0;
    *(uint8_t*)0x7fff00202911 = 0x0;
    *(uint128_t*)0x7fff00202910 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020292f = 0x0;
    *(uint8_t*)0x7fff0020292e = 0x0;
    *(uint8_t*)0x7fff0020292d = 0x0;
    *(uint8_t*)0x7fff0020292c = 0x0;
    *(uint8_t*)0x7fff0020292b = 0x0;
    *(uint8_t*)0x7fff0020292a = 0x0;
    *(uint8_t*)0x7fff00202929 = 0x0;
    *(uint8_t*)0x7fff00202928 = 0x0;
    *(uint8_t*)0x7fff00202927 = 0x0;
    *(uint8_t*)0x7fff00202926 = 0x0;
    *(uint8_t*)0x7fff00202925 = 0x0;
    *(uint8_t*)0x7fff00202924 = 0x0;
    *(uint8_t*)0x7fff00202923 = 0x0;
    *(uint8_t*)0x7fff00202922 = 0x0;
    *(uint8_t*)0x7fff00202921 = 0x0;
    *(uint128_t*)0x7fff00202920 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020293f = 0x0;
    *(uint8_t*)0x7fff0020293e = 0x0;
    *(uint8_t*)0x7fff0020293d = 0x0;
    *(uint8_t*)0x7fff0020293c = 0x0;
    *(uint8_t*)0x7fff0020293b = 0x0;
    *(uint8_t*)0x7fff0020293a = 0x0;
    *(uint8_t*)0x7fff00202939 = 0x0;
    *(uint8_t*)0x7fff00202938 = 0x0;
    *(uint8_t*)0x7fff00202937 = 0x0;
    *(uint8_t*)0x7fff00202936 = 0x0;
    *(uint8_t*)0x7fff00202935 = 0x0;
    *(uint8_t*)0x7fff00202934 = 0x0;
    *(uint8_t*)0x7fff00202933 = 0x0;
    *(uint8_t*)0x7fff00202932 = 0x0;
    *(uint8_t*)0x7fff00202931 = 0x0;
    *(uint128_t*)0x7fff00202930 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t512;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020294f = 0x0;
    *(uint8_t*)0x7fff0020294e = 0x0;
    *(uint8_t*)0x7fff0020294d = 0x0;
    *(uint8_t*)0x7fff0020294c = 0x0;
    *(uint8_t*)0x7fff0020294b = 0x0;
    *(uint8_t*)0x7fff0020294a = 0x0;
    *(uint8_t*)0x7fff00202949 = 0x0;
    *(uint8_t*)0x7fff00202948 = 0x0;
    *(uint8_t*)0x7fff00202947 = 0x0;
    *(uint8_t*)0x7fff00202946 = 0x0;
    *(uint8_t*)0x7fff00202945 = 0x0;
    *(uint8_t*)0x7fff00202944 = 0x0;
    *(uint8_t*)0x7fff00202943 = 0x0;
    *(uint8_t*)0x7fff00202942 = 0x0;
    *(uint8_t*)0x7fff00202941 = 0x0;
    *(uint128_t*)0x7fff00202940 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020295f = 0x0;
    *(uint8_t*)0x7fff0020295e = 0x0;
    *(uint8_t*)0x7fff0020295d = 0x0;
    *(uint8_t*)0x7fff0020295c = 0x0;
    *(uint8_t*)0x7fff0020295b = 0x0;
    *(uint8_t*)0x7fff0020295a = 0x0;
    *(uint8_t*)0x7fff00202959 = 0x0;
    *(uint8_t*)0x7fff00202958 = 0x0;
    *(uint8_t*)0x7fff00202957 = 0x0;
    *(uint8_t*)0x7fff00202956 = 0x0;
    *(uint8_t*)0x7fff00202955 = 0x0;
    *(uint8_t*)0x7fff00202954 = 0x0;
    *(uint8_t*)0x7fff00202953 = 0x0;
    *(uint8_t*)0x7fff00202952 = 0x0;
    *(uint8_t*)0x7fff00202951 = 0x0;
    *(uint128_t*)0x7fff00202950 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020296f = 0x0;
    *(uint8_t*)0x7fff0020296e = 0x0;
    *(uint8_t*)0x7fff0020296d = 0x0;
    *(uint8_t*)0x7fff0020296c = 0x0;
    *(uint8_t*)0x7fff0020296b = 0x0;
    *(uint8_t*)0x7fff0020296a = 0x0;
    *(uint8_t*)0x7fff00202969 = 0x0;
    *(uint8_t*)0x7fff00202968 = 0x0;
    *(uint8_t*)0x7fff00202967 = 0x0;
    *(uint8_t*)0x7fff00202966 = 0x0;
    *(uint8_t*)0x7fff00202965 = 0x0;
    *(uint8_t*)0x7fff00202964 = 0x0;
    *(uint8_t*)0x7fff00202963 = 0x0;
    *(uint8_t*)0x7fff00202962 = 0x0;
    *(uint8_t*)0x7fff00202961 = 0x0;
    *(uint128_t*)0x7fff00202960 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020297f = 0x0;
    *(uint8_t*)0x7fff0020297e = 0x0;
    *(uint8_t*)0x7fff0020297d = 0x0;
    *(uint8_t*)0x7fff0020297c = 0x0;
    *(uint8_t*)0x7fff0020297b = 0x0;
    *(uint8_t*)0x7fff0020297a = 0x0;
    *(uint8_t*)0x7fff00202979 = 0x0;
    *(uint8_t*)0x7fff00202978 = 0x0;
    *(uint8_t*)0x7fff00202977 = 0x0;
    *(uint8_t*)0x7fff00202976 = 0x0;
    *(uint8_t*)0x7fff00202975 = 0x0;
    *(uint8_t*)0x7fff00202974 = 0x0;
    *(uint8_t*)0x7fff00202973 = 0x0;
    *(uint8_t*)0x7fff00202972 = 0x0;
    *(uint8_t*)0x7fff00202971 = 0x0;
    *(uint128_t*)0x7fff00202970 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020298f = 0x0;
    *(uint8_t*)0x7fff0020298e = 0x0;
    *(uint8_t*)0x7fff0020298d = 0x0;
    *(uint8_t*)0x7fff0020298c = 0x0;
    *(uint8_t*)0x7fff0020298b = 0x0;
    *(uint8_t*)0x7fff0020298a = 0x0;
    *(uint8_t*)0x7fff00202989 = 0x0;
    *(uint8_t*)0x7fff00202988 = 0x0;
    *(uint8_t*)0x7fff00202987 = 0x0;
    *(uint8_t*)0x7fff00202986 = 0x0;
    *(uint8_t*)0x7fff00202985 = 0x0;
    *(uint8_t*)0x7fff00202984 = 0x0;
    *(uint8_t*)0x7fff00202983 = 0x0;
    *(uint8_t*)0x7fff00202982 = 0x0;
    *(uint8_t*)0x7fff00202981 = 0x0;
    *(uint128_t*)0x7fff00202980 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020299f = 0x0;
    *(uint8_t*)0x7fff0020299e = 0x0;
    *(uint8_t*)0x7fff0020299d = 0x0;
    *(uint8_t*)0x7fff0020299c = 0x0;
    *(uint8_t*)0x7fff0020299b = 0x0;
    *(uint8_t*)0x7fff0020299a = 0x0;
    *(uint8_t*)0x7fff00202999 = 0x0;
    *(uint8_t*)0x7fff00202998 = 0x0;
    *(uint8_t*)0x7fff00202997 = 0x0;
    *(uint8_t*)0x7fff00202996 = 0x0;
    *(uint8_t*)0x7fff00202995 = 0x0;
    *(uint8_t*)0x7fff00202994 = 0x0;
    *(uint8_t*)0x7fff00202993 = 0x0;
    *(uint8_t*)0x7fff00202992 = 0x0;
    *(uint8_t*)0x7fff00202991 = 0x0;
    *(uint128_t*)0x7fff00202990 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002029af = 0x0;
    *(uint8_t*)0x7fff002029ae = 0x0;
    *(uint8_t*)0x7fff002029ad = 0x0;
    *(uint8_t*)0x7fff002029ac = 0x0;
    *(uint8_t*)0x7fff002029ab = 0x0;
    *(uint8_t*)0x7fff002029aa = 0x0;
    *(uint8_t*)0x7fff002029a9 = 0x0;
    *(uint8_t*)0x7fff002029a8 = 0x0;
    *(uint8_t*)0x7fff002029a7 = 0x0;
    *(uint8_t*)0x7fff002029a6 = 0x0;
    *(uint8_t*)0x7fff002029a5 = 0x0;
    *(uint8_t*)0x7fff002029a4 = 0x0;
    *(uint8_t*)0x7fff002029a3 = 0x0;
    *(uint8_t*)0x7fff002029a2 = 0x0;
    *(uint8_t*)0x7fff002029a1 = 0x0;
    *(uint128_t*)0x7fff002029a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002029bf = 0x0;
    *(uint8_t*)0x7fff002029be = 0x0;
    *(uint8_t*)0x7fff002029bd = 0x0;
    *(uint8_t*)0x7fff002029bc = 0x0;
    *(uint8_t*)0x7fff002029bb = 0x0;
    *(uint8_t*)0x7fff002029ba = 0x0;
    *(uint8_t*)0x7fff002029b9 = 0x0;
    *(uint8_t*)0x7fff002029b8 = 0x0;
    *(uint8_t*)0x7fff002029b7 = 0x0;
    *(uint8_t*)0x7fff002029b6 = 0x0;
    *(uint8_t*)0x7fff002029b5 = 0x0;
    *(uint8_t*)0x7fff002029b4 = 0x0;
    *(uint8_t*)0x7fff002029b3 = 0x0;
    *(uint8_t*)0x7fff002029b2 = 0x0;
    *(uint8_t*)0x7fff002029b1 = 0x0;
    *(uint128_t*)0x7fff002029b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t514;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002029cf = 0x0;
    *(uint8_t*)0x7fff002029ce = 0x0;
    *(uint8_t*)0x7fff002029cd = 0x0;
    *(uint8_t*)0x7fff002029cc = 0x0;
    *(uint8_t*)0x7fff002029cb = 0x0;
    *(uint8_t*)0x7fff002029ca = 0x0;
    *(uint8_t*)0x7fff002029c9 = 0x0;
    *(uint8_t*)0x7fff002029c8 = 0x0;
    *(uint8_t*)0x7fff002029c7 = 0x0;
    *(uint8_t*)0x7fff002029c6 = 0x0;
    *(uint8_t*)0x7fff002029c5 = 0x0;
    *(uint8_t*)0x7fff002029c4 = 0x0;
    *(uint8_t*)0x7fff002029c3 = 0x0;
    *(uint8_t*)0x7fff002029c2 = 0x0;
    *(uint8_t*)0x7fff002029c1 = 0x0;
    *(uint128_t*)0x7fff002029c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002029df = 0x0;
    *(uint8_t*)0x7fff002029de = 0x0;
    *(uint8_t*)0x7fff002029dd = 0x0;
    *(uint8_t*)0x7fff002029dc = 0x0;
    *(uint8_t*)0x7fff002029db = 0x0;
    *(uint8_t*)0x7fff002029da = 0x0;
    *(uint8_t*)0x7fff002029d9 = 0x0;
    *(uint8_t*)0x7fff002029d8 = 0x0;
    *(uint8_t*)0x7fff002029d7 = 0x0;
    *(uint8_t*)0x7fff002029d6 = 0x0;
    *(uint8_t*)0x7fff002029d5 = 0x0;
    *(uint8_t*)0x7fff002029d4 = 0x0;
    *(uint8_t*)0x7fff002029d3 = 0x0;
    *(uint8_t*)0x7fff002029d2 = 0x0;
    *(uint8_t*)0x7fff002029d1 = 0x0;
    *(uint128_t*)0x7fff002029d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002029ef = 0x0;
    *(uint8_t*)0x7fff002029ee = 0x0;
    *(uint8_t*)0x7fff002029ed = 0x0;
    *(uint8_t*)0x7fff002029ec = 0x0;
    *(uint8_t*)0x7fff002029eb = 0x0;
    *(uint8_t*)0x7fff002029ea = 0x0;
    *(uint8_t*)0x7fff002029e9 = 0x0;
    *(uint8_t*)0x7fff002029e8 = 0x0;
    *(uint8_t*)0x7fff002029e7 = 0x0;
    *(uint8_t*)0x7fff002029e6 = 0x0;
    *(uint8_t*)0x7fff002029e5 = 0x0;
    *(uint8_t*)0x7fff002029e4 = 0x0;
    *(uint8_t*)0x7fff002029e3 = 0x0;
    *(uint8_t*)0x7fff002029e2 = 0x0;
    *(uint8_t*)0x7fff002029e1 = 0x0;
    *(uint128_t*)0x7fff002029e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002029ff = 0x0;
    *(uint8_t*)0x7fff002029fe = 0x0;
    *(uint8_t*)0x7fff002029fd = 0x0;
    *(uint8_t*)0x7fff002029fc = 0x0;
    *(uint8_t*)0x7fff002029fb = 0x0;
    *(uint8_t*)0x7fff002029fa = 0x0;
    *(uint8_t*)0x7fff002029f9 = 0x0;
    *(uint8_t*)0x7fff002029f8 = 0x0;
    *(uint8_t*)0x7fff002029f7 = 0x0;
    *(uint8_t*)0x7fff002029f6 = 0x0;
    *(uint8_t*)0x7fff002029f5 = 0x0;
    *(uint8_t*)0x7fff002029f4 = 0x0;
    *(uint8_t*)0x7fff002029f3 = 0x0;
    *(uint8_t*)0x7fff002029f2 = 0x0;
    *(uint8_t*)0x7fff002029f1 = 0x0;
    *(uint128_t*)0x7fff002029f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202a0f = 0x0;
    *(uint8_t*)0x7fff00202a0e = 0x0;
    *(uint8_t*)0x7fff00202a0d = 0x0;
    *(uint8_t*)0x7fff00202a0c = 0x0;
    *(uint8_t*)0x7fff00202a0b = 0x0;
    *(uint8_t*)0x7fff00202a0a = 0x0;
    *(uint8_t*)0x7fff00202a09 = 0x0;
    *(uint8_t*)0x7fff00202a08 = 0x0;
    *(uint8_t*)0x7fff00202a07 = 0x0;
    *(uint8_t*)0x7fff00202a06 = 0x0;
    *(uint8_t*)0x7fff00202a05 = 0x0;
    *(uint8_t*)0x7fff00202a04 = 0x0;
    *(uint8_t*)0x7fff00202a03 = 0x0;
    *(uint8_t*)0x7fff00202a02 = 0x0;
    *(uint8_t*)0x7fff00202a01 = 0x0;
    *(uint128_t*)0x7fff00202a00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202a1f = 0x0;
    *(uint8_t*)0x7fff00202a1e = 0x0;
    *(uint8_t*)0x7fff00202a1d = 0x0;
    *(uint8_t*)0x7fff00202a1c = 0x0;
    *(uint8_t*)0x7fff00202a1b = 0x0;
    *(uint8_t*)0x7fff00202a1a = 0x0;
    *(uint8_t*)0x7fff00202a19 = 0x0;
    *(uint8_t*)0x7fff00202a18 = 0x0;
    *(uint8_t*)0x7fff00202a17 = 0x0;
    *(uint8_t*)0x7fff00202a16 = 0x0;
    *(uint8_t*)0x7fff00202a15 = 0x0;
    *(uint8_t*)0x7fff00202a14 = 0x0;
    *(uint8_t*)0x7fff00202a13 = 0x0;
    *(uint8_t*)0x7fff00202a12 = 0x0;
    *(uint8_t*)0x7fff00202a11 = 0x0;
    *(uint128_t*)0x7fff00202a10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202a2f = 0x0;
    *(uint8_t*)0x7fff00202a2e = 0x0;
    *(uint8_t*)0x7fff00202a2d = 0x0;
    *(uint8_t*)0x7fff00202a2c = 0x0;
    *(uint8_t*)0x7fff00202a2b = 0x0;
    *(uint8_t*)0x7fff00202a2a = 0x0;
    *(uint8_t*)0x7fff00202a29 = 0x0;
    *(uint8_t*)0x7fff00202a28 = 0x0;
    *(uint8_t*)0x7fff00202a27 = 0x0;
    *(uint8_t*)0x7fff00202a26 = 0x0;
    *(uint8_t*)0x7fff00202a25 = 0x0;
    *(uint8_t*)0x7fff00202a24 = 0x0;
    *(uint8_t*)0x7fff00202a23 = 0x0;
    *(uint8_t*)0x7fff00202a22 = 0x0;
    *(uint8_t*)0x7fff00202a21 = 0x0;
    *(uint128_t*)0x7fff00202a20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202a3f = 0x0;
    *(uint8_t*)0x7fff00202a3e = 0x0;
    *(uint8_t*)0x7fff00202a3d = 0x0;
    *(uint8_t*)0x7fff00202a3c = 0x0;
    *(uint8_t*)0x7fff00202a3b = 0x0;
    *(uint8_t*)0x7fff00202a3a = 0x0;
    *(uint8_t*)0x7fff00202a39 = 0x0;
    *(uint8_t*)0x7fff00202a38 = 0x0;
    *(uint8_t*)0x7fff00202a37 = 0x0;
    *(uint8_t*)0x7fff00202a36 = 0x0;
    *(uint8_t*)0x7fff00202a35 = 0x0;
    *(uint8_t*)0x7fff00202a34 = 0x0;
    *(uint8_t*)0x7fff00202a33 = 0x0;
    *(uint8_t*)0x7fff00202a32 = 0x0;
    *(uint8_t*)0x7fff00202a31 = 0x0;
    *(uint128_t*)0x7fff00202a30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t516;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202a4f = 0x0;
    *(uint8_t*)0x7fff00202a4e = 0x0;
    *(uint8_t*)0x7fff00202a4d = 0x0;
    *(uint8_t*)0x7fff00202a4c = 0x0;
    *(uint8_t*)0x7fff00202a4b = 0x0;
    *(uint8_t*)0x7fff00202a4a = 0x0;
    *(uint8_t*)0x7fff00202a49 = 0x0;
    *(uint8_t*)0x7fff00202a48 = 0x0;
    *(uint8_t*)0x7fff00202a47 = 0x0;
    *(uint8_t*)0x7fff00202a46 = 0x0;
    *(uint8_t*)0x7fff00202a45 = 0x0;
    *(uint8_t*)0x7fff00202a44 = 0x0;
    *(uint8_t*)0x7fff00202a43 = 0x0;
    *(uint8_t*)0x7fff00202a42 = 0x0;
    *(uint8_t*)0x7fff00202a41 = 0x0;
    *(uint128_t*)0x7fff00202a40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202a5f = 0x0;
    *(uint8_t*)0x7fff00202a5e = 0x0;
    *(uint8_t*)0x7fff00202a5d = 0x0;
    *(uint8_t*)0x7fff00202a5c = 0x0;
    *(uint8_t*)0x7fff00202a5b = 0x0;
    *(uint8_t*)0x7fff00202a5a = 0x0;
    *(uint8_t*)0x7fff00202a59 = 0x0;
    *(uint8_t*)0x7fff00202a58 = 0x0;
    *(uint8_t*)0x7fff00202a57 = 0x0;
    *(uint8_t*)0x7fff00202a56 = 0x0;
    *(uint8_t*)0x7fff00202a55 = 0x0;
    *(uint8_t*)0x7fff00202a54 = 0x0;
    *(uint8_t*)0x7fff00202a53 = 0x0;
    *(uint8_t*)0x7fff00202a52 = 0x0;
    *(uint8_t*)0x7fff00202a51 = 0x0;
    *(uint128_t*)0x7fff00202a50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202a6f = 0x0;
    *(uint8_t*)0x7fff00202a6e = 0x0;
    *(uint8_t*)0x7fff00202a6d = 0x0;
    *(uint8_t*)0x7fff00202a6c = 0x0;
    *(uint8_t*)0x7fff00202a6b = 0x0;
    *(uint8_t*)0x7fff00202a6a = 0x0;
    *(uint8_t*)0x7fff00202a69 = 0x0;
    *(uint8_t*)0x7fff00202a68 = 0x0;
    *(uint8_t*)0x7fff00202a67 = 0x0;
    *(uint8_t*)0x7fff00202a66 = 0x0;
    *(uint8_t*)0x7fff00202a65 = 0x0;
    *(uint8_t*)0x7fff00202a64 = 0x0;
    *(uint8_t*)0x7fff00202a63 = 0x0;
    *(uint8_t*)0x7fff00202a62 = 0x0;
    *(uint8_t*)0x7fff00202a61 = 0x0;
    *(uint128_t*)0x7fff00202a60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202a7f = 0x0;
    *(uint8_t*)0x7fff00202a7e = 0x0;
    *(uint8_t*)0x7fff00202a7d = 0x0;
    *(uint8_t*)0x7fff00202a7c = 0x0;
    *(uint8_t*)0x7fff00202a7b = 0x0;
    *(uint8_t*)0x7fff00202a7a = 0x0;
    *(uint8_t*)0x7fff00202a79 = 0x0;
    *(uint8_t*)0x7fff00202a78 = 0x0;
    *(uint8_t*)0x7fff00202a77 = 0x0;
    *(uint8_t*)0x7fff00202a76 = 0x0;
    *(uint8_t*)0x7fff00202a75 = 0x0;
    *(uint8_t*)0x7fff00202a74 = 0x0;
    *(uint8_t*)0x7fff00202a73 = 0x0;
    *(uint8_t*)0x7fff00202a72 = 0x0;
    *(uint8_t*)0x7fff00202a71 = 0x0;
    *(uint128_t*)0x7fff00202a70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202a8f = 0x0;
    *(uint8_t*)0x7fff00202a8e = 0x0;
    *(uint8_t*)0x7fff00202a8d = 0x0;
    *(uint8_t*)0x7fff00202a8c = 0x0;
    *(uint8_t*)0x7fff00202a8b = 0x0;
    *(uint8_t*)0x7fff00202a8a = 0x0;
    *(uint8_t*)0x7fff00202a89 = 0x0;
    *(uint8_t*)0x7fff00202a88 = 0x0;
    *(uint8_t*)0x7fff00202a87 = 0x0;
    *(uint8_t*)0x7fff00202a86 = 0x0;
    *(uint8_t*)0x7fff00202a85 = 0x0;
    *(uint8_t*)0x7fff00202a84 = 0x0;
    *(uint8_t*)0x7fff00202a83 = 0x0;
    *(uint8_t*)0x7fff00202a82 = 0x0;
    *(uint8_t*)0x7fff00202a81 = 0x0;
    *(uint128_t*)0x7fff00202a80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202a9f = 0x0;
    *(uint8_t*)0x7fff00202a9e = 0x0;
    *(uint8_t*)0x7fff00202a9d = 0x0;
    *(uint8_t*)0x7fff00202a9c = 0x0;
    *(uint8_t*)0x7fff00202a9b = 0x0;
    *(uint8_t*)0x7fff00202a9a = 0x0;
    *(uint8_t*)0x7fff00202a99 = 0x0;
    *(uint8_t*)0x7fff00202a98 = 0x0;
    *(uint8_t*)0x7fff00202a97 = 0x0;
    *(uint8_t*)0x7fff00202a96 = 0x0;
    *(uint8_t*)0x7fff00202a95 = 0x0;
    *(uint8_t*)0x7fff00202a94 = 0x0;
    *(uint8_t*)0x7fff00202a93 = 0x0;
    *(uint8_t*)0x7fff00202a92 = 0x0;
    *(uint8_t*)0x7fff00202a91 = 0x0;
    *(uint128_t*)0x7fff00202a90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202aaf = 0x0;
    *(uint8_t*)0x7fff00202aae = 0x0;
    *(uint8_t*)0x7fff00202aad = 0x0;
    *(uint8_t*)0x7fff00202aac = 0x0;
    *(uint8_t*)0x7fff00202aab = 0x0;
    *(uint8_t*)0x7fff00202aaa = 0x0;
    *(uint8_t*)0x7fff00202aa9 = 0x0;
    *(uint8_t*)0x7fff00202aa8 = 0x0;
    *(uint8_t*)0x7fff00202aa7 = 0x0;
    *(uint8_t*)0x7fff00202aa6 = 0x0;
    *(uint8_t*)0x7fff00202aa5 = 0x0;
    *(uint8_t*)0x7fff00202aa4 = 0x0;
    *(uint8_t*)0x7fff00202aa3 = 0x0;
    *(uint8_t*)0x7fff00202aa2 = 0x0;
    *(uint8_t*)0x7fff00202aa1 = 0x0;
    *(uint128_t*)0x7fff00202aa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202abf = 0x0;
    *(uint8_t*)0x7fff00202abe = 0x0;
    *(uint8_t*)0x7fff00202abd = 0x0;
    *(uint8_t*)0x7fff00202abc = 0x0;
    *(uint8_t*)0x7fff00202abb = 0x0;
    *(uint8_t*)0x7fff00202aba = 0x0;
    *(uint8_t*)0x7fff00202ab9 = 0x0;
    *(uint8_t*)0x7fff00202ab8 = 0x0;
    *(uint8_t*)0x7fff00202ab7 = 0x0;
    *(uint8_t*)0x7fff00202ab6 = 0x0;
    *(uint8_t*)0x7fff00202ab5 = 0x0;
    *(uint8_t*)0x7fff00202ab4 = 0x0;
    *(uint8_t*)0x7fff00202ab3 = 0x0;
    *(uint8_t*)0x7fff00202ab2 = 0x0;
    *(uint8_t*)0x7fff00202ab1 = 0x0;
    *(uint128_t*)0x7fff00202ab0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t518;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202acf = 0x0;
    *(uint8_t*)0x7fff00202ace = 0x0;
    *(uint8_t*)0x7fff00202acd = 0x0;
    *(uint8_t*)0x7fff00202acc = 0x0;
    *(uint8_t*)0x7fff00202acb = 0x0;
    *(uint8_t*)0x7fff00202aca = 0x0;
    *(uint8_t*)0x7fff00202ac9 = 0x0;
    *(uint8_t*)0x7fff00202ac8 = 0x0;
    *(uint8_t*)0x7fff00202ac7 = 0x0;
    *(uint8_t*)0x7fff00202ac6 = 0x0;
    *(uint8_t*)0x7fff00202ac5 = 0x0;
    *(uint8_t*)0x7fff00202ac4 = 0x0;
    *(uint8_t*)0x7fff00202ac3 = 0x0;
    *(uint8_t*)0x7fff00202ac2 = 0x0;
    *(uint8_t*)0x7fff00202ac1 = 0x0;
    *(uint128_t*)0x7fff00202ac0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202adf = 0x0;
    *(uint8_t*)0x7fff00202ade = 0x0;
    *(uint8_t*)0x7fff00202add = 0x0;
    *(uint8_t*)0x7fff00202adc = 0x0;
    *(uint8_t*)0x7fff00202adb = 0x0;
    *(uint8_t*)0x7fff00202ada = 0x0;
    *(uint8_t*)0x7fff00202ad9 = 0x0;
    *(uint8_t*)0x7fff00202ad8 = 0x0;
    *(uint8_t*)0x7fff00202ad7 = 0x0;
    *(uint8_t*)0x7fff00202ad6 = 0x0;
    *(uint8_t*)0x7fff00202ad5 = 0x0;
    *(uint8_t*)0x7fff00202ad4 = 0x0;
    *(uint8_t*)0x7fff00202ad3 = 0x0;
    *(uint8_t*)0x7fff00202ad2 = 0x0;
    *(uint8_t*)0x7fff00202ad1 = 0x0;
    *(uint128_t*)0x7fff00202ad0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202aef = 0x0;
    *(uint8_t*)0x7fff00202aee = 0x0;
    *(uint8_t*)0x7fff00202aed = 0x0;
    *(uint8_t*)0x7fff00202aec = 0x0;
    *(uint8_t*)0x7fff00202aeb = 0x0;
    *(uint8_t*)0x7fff00202aea = 0x0;
    *(uint8_t*)0x7fff00202ae9 = 0x0;
    *(uint8_t*)0x7fff00202ae8 = 0x0;
    *(uint8_t*)0x7fff00202ae7 = 0x0;
    *(uint8_t*)0x7fff00202ae6 = 0x0;
    *(uint8_t*)0x7fff00202ae5 = 0x0;
    *(uint8_t*)0x7fff00202ae4 = 0x0;
    *(uint8_t*)0x7fff00202ae3 = 0x0;
    *(uint8_t*)0x7fff00202ae2 = 0x0;
    *(uint8_t*)0x7fff00202ae1 = 0x0;
    *(uint128_t*)0x7fff00202ae0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202aff = 0x0;
    *(uint8_t*)0x7fff00202afe = 0x0;
    *(uint8_t*)0x7fff00202afd = 0x0;
    *(uint8_t*)0x7fff00202afc = 0x0;
    *(uint8_t*)0x7fff00202afb = 0x0;
    *(uint8_t*)0x7fff00202afa = 0x0;
    *(uint8_t*)0x7fff00202af9 = 0x0;
    *(uint8_t*)0x7fff00202af8 = 0x0;
    *(uint8_t*)0x7fff00202af7 = 0x0;
    *(uint8_t*)0x7fff00202af6 = 0x0;
    *(uint8_t*)0x7fff00202af5 = 0x0;
    *(uint8_t*)0x7fff00202af4 = 0x0;
    *(uint8_t*)0x7fff00202af3 = 0x0;
    *(uint8_t*)0x7fff00202af2 = 0x0;
    *(uint8_t*)0x7fff00202af1 = 0x0;
    *(uint128_t*)0x7fff00202af0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202b0f = 0x0;
    *(uint8_t*)0x7fff00202b0e = 0x0;
    *(uint8_t*)0x7fff00202b0d = 0x0;
    *(uint8_t*)0x7fff00202b0c = 0x0;
    *(uint8_t*)0x7fff00202b0b = 0x0;
    *(uint8_t*)0x7fff00202b0a = 0x0;
    *(uint8_t*)0x7fff00202b09 = 0x0;
    *(uint8_t*)0x7fff00202b08 = 0x0;
    *(uint8_t*)0x7fff00202b07 = 0x0;
    *(uint8_t*)0x7fff00202b06 = 0x0;
    *(uint8_t*)0x7fff00202b05 = 0x0;
    *(uint8_t*)0x7fff00202b04 = 0x0;
    *(uint8_t*)0x7fff00202b03 = 0x0;
    *(uint8_t*)0x7fff00202b02 = 0x0;
    *(uint8_t*)0x7fff00202b01 = 0x0;
    *(uint128_t*)0x7fff00202b00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202b1f = 0x0;
    *(uint8_t*)0x7fff00202b1e = 0x0;
    *(uint8_t*)0x7fff00202b1d = 0x0;
    *(uint8_t*)0x7fff00202b1c = 0x0;
    *(uint8_t*)0x7fff00202b1b = 0x0;
    *(uint8_t*)0x7fff00202b1a = 0x0;
    *(uint8_t*)0x7fff00202b19 = 0x0;
    *(uint8_t*)0x7fff00202b18 = 0x0;
    *(uint8_t*)0x7fff00202b17 = 0x0;
    *(uint8_t*)0x7fff00202b16 = 0x0;
    *(uint8_t*)0x7fff00202b15 = 0x0;
    *(uint8_t*)0x7fff00202b14 = 0x0;
    *(uint8_t*)0x7fff00202b13 = 0x0;
    *(uint8_t*)0x7fff00202b12 = 0x0;
    *(uint8_t*)0x7fff00202b11 = 0x0;
    *(uint128_t*)0x7fff00202b10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202b2f = 0x0;
    *(uint8_t*)0x7fff00202b2e = 0x0;
    *(uint8_t*)0x7fff00202b2d = 0x0;
    *(uint8_t*)0x7fff00202b2c = 0x0;
    *(uint8_t*)0x7fff00202b2b = 0x0;
    *(uint8_t*)0x7fff00202b2a = 0x0;
    *(uint8_t*)0x7fff00202b29 = 0x0;
    *(uint8_t*)0x7fff00202b28 = 0x0;
    *(uint8_t*)0x7fff00202b27 = 0x0;
    *(uint8_t*)0x7fff00202b26 = 0x0;
    *(uint8_t*)0x7fff00202b25 = 0x0;
    *(uint8_t*)0x7fff00202b24 = 0x0;
    *(uint8_t*)0x7fff00202b23 = 0x0;
    *(uint8_t*)0x7fff00202b22 = 0x0;
    *(uint8_t*)0x7fff00202b21 = 0x0;
    *(uint128_t*)0x7fff00202b20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202b3f = 0x0;
    *(uint8_t*)0x7fff00202b3e = 0x0;
    *(uint8_t*)0x7fff00202b3d = 0x0;
    *(uint8_t*)0x7fff00202b3c = 0x0;
    *(uint8_t*)0x7fff00202b3b = 0x0;
    *(uint8_t*)0x7fff00202b3a = 0x0;
    *(uint8_t*)0x7fff00202b39 = 0x0;
    *(uint8_t*)0x7fff00202b38 = 0x0;
    *(uint8_t*)0x7fff00202b37 = 0x0;
    *(uint8_t*)0x7fff00202b36 = 0x0;
    *(uint8_t*)0x7fff00202b35 = 0x0;
    *(uint8_t*)0x7fff00202b34 = 0x0;
    *(uint8_t*)0x7fff00202b33 = 0x0;
    *(uint8_t*)0x7fff00202b32 = 0x0;
    *(uint8_t*)0x7fff00202b31 = 0x0;
    *(uint128_t*)0x7fff00202b30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t520;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202b4f = 0x0;
    *(uint8_t*)0x7fff00202b4e = 0x0;
    *(uint8_t*)0x7fff00202b4d = 0x0;
    *(uint8_t*)0x7fff00202b4c = 0x0;
    *(uint8_t*)0x7fff00202b4b = 0x0;
    *(uint8_t*)0x7fff00202b4a = 0x0;
    *(uint8_t*)0x7fff00202b49 = 0x0;
    *(uint8_t*)0x7fff00202b48 = 0x0;
    *(uint8_t*)0x7fff00202b47 = 0x0;
    *(uint8_t*)0x7fff00202b46 = 0x0;
    *(uint8_t*)0x7fff00202b45 = 0x0;
    *(uint8_t*)0x7fff00202b44 = 0x0;
    *(uint8_t*)0x7fff00202b43 = 0x0;
    *(uint8_t*)0x7fff00202b42 = 0x0;
    *(uint8_t*)0x7fff00202b41 = 0x0;
    *(uint128_t*)0x7fff00202b40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202b5f = 0x0;
    *(uint8_t*)0x7fff00202b5e = 0x0;
    *(uint8_t*)0x7fff00202b5d = 0x0;
    *(uint8_t*)0x7fff00202b5c = 0x0;
    *(uint8_t*)0x7fff00202b5b = 0x0;
    *(uint8_t*)0x7fff00202b5a = 0x0;
    *(uint8_t*)0x7fff00202b59 = 0x0;
    *(uint8_t*)0x7fff00202b58 = 0x0;
    *(uint8_t*)0x7fff00202b57 = 0x0;
    *(uint8_t*)0x7fff00202b56 = 0x0;
    *(uint8_t*)0x7fff00202b55 = 0x0;
    *(uint8_t*)0x7fff00202b54 = 0x0;
    *(uint8_t*)0x7fff00202b53 = 0x0;
    *(uint8_t*)0x7fff00202b52 = 0x0;
    *(uint8_t*)0x7fff00202b51 = 0x0;
    *(uint128_t*)0x7fff00202b50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202b6f = 0x0;
    *(uint8_t*)0x7fff00202b6e = 0x0;
    *(uint8_t*)0x7fff00202b6d = 0x0;
    *(uint8_t*)0x7fff00202b6c = 0x0;
    *(uint8_t*)0x7fff00202b6b = 0x0;
    *(uint8_t*)0x7fff00202b6a = 0x0;
    *(uint8_t*)0x7fff00202b69 = 0x0;
    *(uint8_t*)0x7fff00202b68 = 0x0;
    *(uint8_t*)0x7fff00202b67 = 0x0;
    *(uint8_t*)0x7fff00202b66 = 0x0;
    *(uint8_t*)0x7fff00202b65 = 0x0;
    *(uint8_t*)0x7fff00202b64 = 0x0;
    *(uint8_t*)0x7fff00202b63 = 0x0;
    *(uint8_t*)0x7fff00202b62 = 0x0;
    *(uint8_t*)0x7fff00202b61 = 0x0;
    *(uint128_t*)0x7fff00202b60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202b7f = 0x0;
    *(uint8_t*)0x7fff00202b7e = 0x0;
    *(uint8_t*)0x7fff00202b7d = 0x0;
    *(uint8_t*)0x7fff00202b7c = 0x0;
    *(uint8_t*)0x7fff00202b7b = 0x0;
    *(uint8_t*)0x7fff00202b7a = 0x0;
    *(uint8_t*)0x7fff00202b79 = 0x0;
    *(uint8_t*)0x7fff00202b78 = 0x0;
    *(uint8_t*)0x7fff00202b77 = 0x0;
    *(uint8_t*)0x7fff00202b76 = 0x0;
    *(uint8_t*)0x7fff00202b75 = 0x0;
    *(uint8_t*)0x7fff00202b74 = 0x0;
    *(uint8_t*)0x7fff00202b73 = 0x0;
    *(uint8_t*)0x7fff00202b72 = 0x0;
    *(uint8_t*)0x7fff00202b71 = 0x0;
    *(uint128_t*)0x7fff00202b70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202b8f = 0x0;
    *(uint8_t*)0x7fff00202b8e = 0x0;
    *(uint8_t*)0x7fff00202b8d = 0x0;
    *(uint8_t*)0x7fff00202b8c = 0x0;
    *(uint8_t*)0x7fff00202b8b = 0x0;
    *(uint8_t*)0x7fff00202b8a = 0x0;
    *(uint8_t*)0x7fff00202b89 = 0x0;
    *(uint8_t*)0x7fff00202b88 = 0x0;
    *(uint8_t*)0x7fff00202b87 = 0x0;
    *(uint8_t*)0x7fff00202b86 = 0x0;
    *(uint8_t*)0x7fff00202b85 = 0x0;
    *(uint8_t*)0x7fff00202b84 = 0x0;
    *(uint8_t*)0x7fff00202b83 = 0x0;
    *(uint8_t*)0x7fff00202b82 = 0x0;
    *(uint8_t*)0x7fff00202b81 = 0x0;
    *(uint128_t*)0x7fff00202b80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202b9f = 0x0;
    *(uint8_t*)0x7fff00202b9e = 0x0;
    *(uint8_t*)0x7fff00202b9d = 0x0;
    *(uint8_t*)0x7fff00202b9c = 0x0;
    *(uint8_t*)0x7fff00202b9b = 0x0;
    *(uint8_t*)0x7fff00202b9a = 0x0;
    *(uint8_t*)0x7fff00202b99 = 0x0;
    *(uint8_t*)0x7fff00202b98 = 0x0;
    *(uint8_t*)0x7fff00202b97 = 0x0;
    *(uint8_t*)0x7fff00202b96 = 0x0;
    *(uint8_t*)0x7fff00202b95 = 0x0;
    *(uint8_t*)0x7fff00202b94 = 0x0;
    *(uint8_t*)0x7fff00202b93 = 0x0;
    *(uint8_t*)0x7fff00202b92 = 0x0;
    *(uint8_t*)0x7fff00202b91 = 0x0;
    *(uint128_t*)0x7fff00202b90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202baf = 0x0;
    *(uint8_t*)0x7fff00202bae = 0x0;
    *(uint8_t*)0x7fff00202bad = 0x0;
    *(uint8_t*)0x7fff00202bac = 0x0;
    *(uint8_t*)0x7fff00202bab = 0x0;
    *(uint8_t*)0x7fff00202baa = 0x0;
    *(uint8_t*)0x7fff00202ba9 = 0x0;
    *(uint8_t*)0x7fff00202ba8 = 0x0;
    *(uint8_t*)0x7fff00202ba7 = 0x0;
    *(uint8_t*)0x7fff00202ba6 = 0x0;
    *(uint8_t*)0x7fff00202ba5 = 0x0;
    *(uint8_t*)0x7fff00202ba4 = 0x0;
    *(uint8_t*)0x7fff00202ba3 = 0x0;
    *(uint8_t*)0x7fff00202ba2 = 0x0;
    *(uint8_t*)0x7fff00202ba1 = 0x0;
    *(uint128_t*)0x7fff00202ba0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202bbf = 0x0;
    *(uint8_t*)0x7fff00202bbe = 0x0;
    *(uint8_t*)0x7fff00202bbd = 0x0;
    *(uint8_t*)0x7fff00202bbc = 0x0;
    *(uint8_t*)0x7fff00202bbb = 0x0;
    *(uint8_t*)0x7fff00202bba = 0x0;
    *(uint8_t*)0x7fff00202bb9 = 0x0;
    *(uint8_t*)0x7fff00202bb8 = 0x0;
    *(uint8_t*)0x7fff00202bb7 = 0x0;
    *(uint8_t*)0x7fff00202bb6 = 0x0;
    *(uint8_t*)0x7fff00202bb5 = 0x0;
    *(uint8_t*)0x7fff00202bb4 = 0x0;
    *(uint8_t*)0x7fff00202bb3 = 0x0;
    *(uint8_t*)0x7fff00202bb2 = 0x0;
    *(uint8_t*)0x7fff00202bb1 = 0x0;
    *(uint128_t*)0x7fff00202bb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t522;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202bcf = 0x0;
    *(uint8_t*)0x7fff00202bce = 0x0;
    *(uint8_t*)0x7fff00202bcd = 0x0;
    *(uint8_t*)0x7fff00202bcc = 0x0;
    *(uint8_t*)0x7fff00202bcb = 0x0;
    *(uint8_t*)0x7fff00202bca = 0x0;
    *(uint8_t*)0x7fff00202bc9 = 0x0;
    *(uint8_t*)0x7fff00202bc8 = 0x0;
    *(uint8_t*)0x7fff00202bc7 = 0x0;
    *(uint8_t*)0x7fff00202bc6 = 0x0;
    *(uint8_t*)0x7fff00202bc5 = 0x0;
    *(uint8_t*)0x7fff00202bc4 = 0x0;
    *(uint8_t*)0x7fff00202bc3 = 0x0;
    *(uint8_t*)0x7fff00202bc2 = 0x0;
    *(uint8_t*)0x7fff00202bc1 = 0x0;
    *(uint128_t*)0x7fff00202bc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202bdf = 0x0;
    *(uint8_t*)0x7fff00202bde = 0x0;
    *(uint8_t*)0x7fff00202bdd = 0x0;
    *(uint8_t*)0x7fff00202bdc = 0x0;
    *(uint8_t*)0x7fff00202bdb = 0x0;
    *(uint8_t*)0x7fff00202bda = 0x0;
    *(uint8_t*)0x7fff00202bd9 = 0x0;
    *(uint8_t*)0x7fff00202bd8 = 0x0;
    *(uint8_t*)0x7fff00202bd7 = 0x0;
    *(uint8_t*)0x7fff00202bd6 = 0x0;
    *(uint8_t*)0x7fff00202bd5 = 0x0;
    *(uint8_t*)0x7fff00202bd4 = 0x0;
    *(uint8_t*)0x7fff00202bd3 = 0x0;
    *(uint8_t*)0x7fff00202bd2 = 0x0;
    *(uint8_t*)0x7fff00202bd1 = 0x0;
    *(uint128_t*)0x7fff00202bd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202bef = 0x0;
    *(uint8_t*)0x7fff00202bee = 0x0;
    *(uint8_t*)0x7fff00202bed = 0x0;
    *(uint8_t*)0x7fff00202bec = 0x0;
    *(uint8_t*)0x7fff00202beb = 0x0;
    *(uint8_t*)0x7fff00202bea = 0x0;
    *(uint8_t*)0x7fff00202be9 = 0x0;
    *(uint8_t*)0x7fff00202be8 = 0x0;
    *(uint8_t*)0x7fff00202be7 = 0x0;
    *(uint8_t*)0x7fff00202be6 = 0x0;
    *(uint8_t*)0x7fff00202be5 = 0x0;
    *(uint8_t*)0x7fff00202be4 = 0x0;
    *(uint8_t*)0x7fff00202be3 = 0x0;
    *(uint8_t*)0x7fff00202be2 = 0x0;
    *(uint8_t*)0x7fff00202be1 = 0x0;
    *(uint128_t*)0x7fff00202be0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202bff = 0x0;
    *(uint8_t*)0x7fff00202bfe = 0x0;
    *(uint8_t*)0x7fff00202bfd = 0x0;
    *(uint8_t*)0x7fff00202bfc = 0x0;
    *(uint8_t*)0x7fff00202bfb = 0x0;
    *(uint8_t*)0x7fff00202bfa = 0x0;
    *(uint8_t*)0x7fff00202bf9 = 0x0;
    *(uint8_t*)0x7fff00202bf8 = 0x0;
    *(uint8_t*)0x7fff00202bf7 = 0x0;
    *(uint8_t*)0x7fff00202bf6 = 0x0;
    *(uint8_t*)0x7fff00202bf5 = 0x0;
    *(uint8_t*)0x7fff00202bf4 = 0x0;
    *(uint8_t*)0x7fff00202bf3 = 0x0;
    *(uint8_t*)0x7fff00202bf2 = 0x0;
    *(uint8_t*)0x7fff00202bf1 = 0x0;
    *(uint128_t*)0x7fff00202bf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202c0f = 0x0;
    *(uint8_t*)0x7fff00202c0e = 0x0;
    *(uint8_t*)0x7fff00202c0d = 0x0;
    *(uint8_t*)0x7fff00202c0c = 0x0;
    *(uint8_t*)0x7fff00202c0b = 0x0;
    *(uint8_t*)0x7fff00202c0a = 0x0;
    *(uint8_t*)0x7fff00202c09 = 0x0;
    *(uint8_t*)0x7fff00202c08 = 0x0;
    *(uint8_t*)0x7fff00202c07 = 0x0;
    *(uint8_t*)0x7fff00202c06 = 0x0;
    *(uint8_t*)0x7fff00202c05 = 0x0;
    *(uint8_t*)0x7fff00202c04 = 0x0;
    *(uint8_t*)0x7fff00202c03 = 0x0;
    *(uint8_t*)0x7fff00202c02 = 0x0;
    *(uint8_t*)0x7fff00202c01 = 0x0;
    *(uint128_t*)0x7fff00202c00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202c1f = 0x0;
    *(uint8_t*)0x7fff00202c1e = 0x0;
    *(uint8_t*)0x7fff00202c1d = 0x0;
    *(uint8_t*)0x7fff00202c1c = 0x0;
    *(uint8_t*)0x7fff00202c1b = 0x0;
    *(uint8_t*)0x7fff00202c1a = 0x0;
    *(uint8_t*)0x7fff00202c19 = 0x0;
    *(uint8_t*)0x7fff00202c18 = 0x0;
    *(uint8_t*)0x7fff00202c17 = 0x0;
    *(uint8_t*)0x7fff00202c16 = 0x0;
    *(uint8_t*)0x7fff00202c15 = 0x0;
    *(uint8_t*)0x7fff00202c14 = 0x0;
    *(uint8_t*)0x7fff00202c13 = 0x0;
    *(uint8_t*)0x7fff00202c12 = 0x0;
    *(uint8_t*)0x7fff00202c11 = 0x0;
    *(uint128_t*)0x7fff00202c10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202c2f = 0x0;
    *(uint8_t*)0x7fff00202c2e = 0x0;
    *(uint8_t*)0x7fff00202c2d = 0x0;
    *(uint8_t*)0x7fff00202c2c = 0x0;
    *(uint8_t*)0x7fff00202c2b = 0x0;
    *(uint8_t*)0x7fff00202c2a = 0x0;
    *(uint8_t*)0x7fff00202c29 = 0x0;
    *(uint8_t*)0x7fff00202c28 = 0x0;
    *(uint8_t*)0x7fff00202c27 = 0x0;
    *(uint8_t*)0x7fff00202c26 = 0x0;
    *(uint8_t*)0x7fff00202c25 = 0x0;
    *(uint8_t*)0x7fff00202c24 = 0x0;
    *(uint8_t*)0x7fff00202c23 = 0x0;
    *(uint8_t*)0x7fff00202c22 = 0x0;
    *(uint8_t*)0x7fff00202c21 = 0x0;
    *(uint128_t*)0x7fff00202c20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202c3f = 0x0;
    *(uint8_t*)0x7fff00202c3e = 0x0;
    *(uint8_t*)0x7fff00202c3d = 0x0;
    *(uint8_t*)0x7fff00202c3c = 0x0;
    *(uint8_t*)0x7fff00202c3b = 0x0;
    *(uint8_t*)0x7fff00202c3a = 0x0;
    *(uint8_t*)0x7fff00202c39 = 0x0;
    *(uint8_t*)0x7fff00202c38 = 0x0;
    *(uint8_t*)0x7fff00202c37 = 0x0;
    *(uint8_t*)0x7fff00202c36 = 0x0;
    *(uint8_t*)0x7fff00202c35 = 0x0;
    *(uint8_t*)0x7fff00202c34 = 0x0;
    *(uint8_t*)0x7fff00202c33 = 0x0;
    *(uint8_t*)0x7fff00202c32 = 0x0;
    *(uint8_t*)0x7fff00202c31 = 0x0;
    *(uint128_t*)0x7fff00202c30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t524;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202c4f = 0x0;
    *(uint8_t*)0x7fff00202c4e = 0x0;
    *(uint8_t*)0x7fff00202c4d = 0x0;
    *(uint8_t*)0x7fff00202c4c = 0x0;
    *(uint8_t*)0x7fff00202c4b = 0x0;
    *(uint8_t*)0x7fff00202c4a = 0x0;
    *(uint8_t*)0x7fff00202c49 = 0x0;
    *(uint8_t*)0x7fff00202c48 = 0x0;
    *(uint8_t*)0x7fff00202c47 = 0x0;
    *(uint8_t*)0x7fff00202c46 = 0x0;
    *(uint8_t*)0x7fff00202c45 = 0x0;
    *(uint8_t*)0x7fff00202c44 = 0x0;
    *(uint8_t*)0x7fff00202c43 = 0x0;
    *(uint8_t*)0x7fff00202c42 = 0x0;
    *(uint8_t*)0x7fff00202c41 = 0x0;
    *(uint128_t*)0x7fff00202c40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202c5f = 0x0;
    *(uint8_t*)0x7fff00202c5e = 0x0;
    *(uint8_t*)0x7fff00202c5d = 0x0;
    *(uint8_t*)0x7fff00202c5c = 0x0;
    *(uint8_t*)0x7fff00202c5b = 0x0;
    *(uint8_t*)0x7fff00202c5a = 0x0;
    *(uint8_t*)0x7fff00202c59 = 0x0;
    *(uint8_t*)0x7fff00202c58 = 0x0;
    *(uint8_t*)0x7fff00202c57 = 0x0;
    *(uint8_t*)0x7fff00202c56 = 0x0;
    *(uint8_t*)0x7fff00202c55 = 0x0;
    *(uint8_t*)0x7fff00202c54 = 0x0;
    *(uint8_t*)0x7fff00202c53 = 0x0;
    *(uint8_t*)0x7fff00202c52 = 0x0;
    *(uint8_t*)0x7fff00202c51 = 0x0;
    *(uint128_t*)0x7fff00202c50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202c6f = 0x0;
    *(uint8_t*)0x7fff00202c6e = 0x0;
    *(uint8_t*)0x7fff00202c6d = 0x0;
    *(uint8_t*)0x7fff00202c6c = 0x0;
    *(uint8_t*)0x7fff00202c6b = 0x0;
    *(uint8_t*)0x7fff00202c6a = 0x0;
    *(uint8_t*)0x7fff00202c69 = 0x0;
    *(uint8_t*)0x7fff00202c68 = 0x0;
    *(uint8_t*)0x7fff00202c67 = 0x0;
    *(uint8_t*)0x7fff00202c66 = 0x0;
    *(uint8_t*)0x7fff00202c65 = 0x0;
    *(uint8_t*)0x7fff00202c64 = 0x0;
    *(uint8_t*)0x7fff00202c63 = 0x0;
    *(uint8_t*)0x7fff00202c62 = 0x0;
    *(uint8_t*)0x7fff00202c61 = 0x0;
    *(uint128_t*)0x7fff00202c60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202c7f = 0x0;
    *(uint8_t*)0x7fff00202c7e = 0x0;
    *(uint8_t*)0x7fff00202c7d = 0x0;
    *(uint8_t*)0x7fff00202c7c = 0x0;
    *(uint8_t*)0x7fff00202c7b = 0x0;
    *(uint8_t*)0x7fff00202c7a = 0x0;
    *(uint8_t*)0x7fff00202c79 = 0x0;
    *(uint8_t*)0x7fff00202c78 = 0x0;
    *(uint8_t*)0x7fff00202c77 = 0x0;
    *(uint8_t*)0x7fff00202c76 = 0x0;
    *(uint8_t*)0x7fff00202c75 = 0x0;
    *(uint8_t*)0x7fff00202c74 = 0x0;
    *(uint8_t*)0x7fff00202c73 = 0x0;
    *(uint8_t*)0x7fff00202c72 = 0x0;
    *(uint8_t*)0x7fff00202c71 = 0x0;
    *(uint128_t*)0x7fff00202c70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202c8f = 0x0;
    *(uint8_t*)0x7fff00202c8e = 0x0;
    *(uint8_t*)0x7fff00202c8d = 0x0;
    *(uint8_t*)0x7fff00202c8c = 0x0;
    *(uint8_t*)0x7fff00202c8b = 0x0;
    *(uint8_t*)0x7fff00202c8a = 0x0;
    *(uint8_t*)0x7fff00202c89 = 0x0;
    *(uint8_t*)0x7fff00202c88 = 0x0;
    *(uint8_t*)0x7fff00202c87 = 0x0;
    *(uint8_t*)0x7fff00202c86 = 0x0;
    *(uint8_t*)0x7fff00202c85 = 0x0;
    *(uint8_t*)0x7fff00202c84 = 0x0;
    *(uint8_t*)0x7fff00202c83 = 0x0;
    *(uint8_t*)0x7fff00202c82 = 0x0;
    *(uint8_t*)0x7fff00202c81 = 0x0;
    *(uint128_t*)0x7fff00202c80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202c9f = 0x0;
    *(uint8_t*)0x7fff00202c9e = 0x0;
    *(uint8_t*)0x7fff00202c9d = 0x0;
    *(uint8_t*)0x7fff00202c9c = 0x0;
    *(uint8_t*)0x7fff00202c9b = 0x0;
    *(uint8_t*)0x7fff00202c9a = 0x0;
    *(uint8_t*)0x7fff00202c99 = 0x0;
    *(uint8_t*)0x7fff00202c98 = 0x0;
    *(uint8_t*)0x7fff00202c97 = 0x0;
    *(uint8_t*)0x7fff00202c96 = 0x0;
    *(uint8_t*)0x7fff00202c95 = 0x0;
    *(uint8_t*)0x7fff00202c94 = 0x0;
    *(uint8_t*)0x7fff00202c93 = 0x0;
    *(uint8_t*)0x7fff00202c92 = 0x0;
    *(uint8_t*)0x7fff00202c91 = 0x0;
    *(uint128_t*)0x7fff00202c90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202caf = 0x0;
    *(uint8_t*)0x7fff00202cae = 0x0;
    *(uint8_t*)0x7fff00202cad = 0x0;
    *(uint8_t*)0x7fff00202cac = 0x0;
    *(uint8_t*)0x7fff00202cab = 0x0;
    *(uint8_t*)0x7fff00202caa = 0x0;
    *(uint8_t*)0x7fff00202ca9 = 0x0;
    *(uint8_t*)0x7fff00202ca8 = 0x0;
    *(uint8_t*)0x7fff00202ca7 = 0x0;
    *(uint8_t*)0x7fff00202ca6 = 0x0;
    *(uint8_t*)0x7fff00202ca5 = 0x0;
    *(uint8_t*)0x7fff00202ca4 = 0x0;
    *(uint8_t*)0x7fff00202ca3 = 0x0;
    *(uint8_t*)0x7fff00202ca2 = 0x0;
    *(uint8_t*)0x7fff00202ca1 = 0x0;
    *(uint128_t*)0x7fff00202ca0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202cbf = 0x0;
    *(uint8_t*)0x7fff00202cbe = 0x0;
    *(uint8_t*)0x7fff00202cbd = 0x0;
    *(uint8_t*)0x7fff00202cbc = 0x0;
    *(uint8_t*)0x7fff00202cbb = 0x0;
    *(uint8_t*)0x7fff00202cba = 0x0;
    *(uint8_t*)0x7fff00202cb9 = 0x0;
    *(uint8_t*)0x7fff00202cb8 = 0x0;
    *(uint8_t*)0x7fff00202cb7 = 0x0;
    *(uint8_t*)0x7fff00202cb6 = 0x0;
    *(uint8_t*)0x7fff00202cb5 = 0x0;
    *(uint8_t*)0x7fff00202cb4 = 0x0;
    *(uint8_t*)0x7fff00202cb3 = 0x0;
    *(uint8_t*)0x7fff00202cb2 = 0x0;
    *(uint8_t*)0x7fff00202cb1 = 0x0;
    *(uint128_t*)0x7fff00202cb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t526;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202ccf = 0x0;
    *(uint8_t*)0x7fff00202cce = 0x0;
    *(uint8_t*)0x7fff00202ccd = 0x0;
    *(uint8_t*)0x7fff00202ccc = 0x0;
    *(uint8_t*)0x7fff00202ccb = 0x0;
    *(uint8_t*)0x7fff00202cca = 0x0;
    *(uint8_t*)0x7fff00202cc9 = 0x0;
    *(uint8_t*)0x7fff00202cc8 = 0x0;
    *(uint8_t*)0x7fff00202cc7 = 0x0;
    *(uint8_t*)0x7fff00202cc6 = 0x0;
    *(uint8_t*)0x7fff00202cc5 = 0x0;
    *(uint8_t*)0x7fff00202cc4 = 0x0;
    *(uint8_t*)0x7fff00202cc3 = 0x0;
    *(uint8_t*)0x7fff00202cc2 = 0x0;
    *(uint8_t*)0x7fff00202cc1 = 0x0;
    *(uint128_t*)0x7fff00202cc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202cdf = 0x0;
    *(uint8_t*)0x7fff00202cde = 0x0;
    *(uint8_t*)0x7fff00202cdd = 0x0;
    *(uint8_t*)0x7fff00202cdc = 0x0;
    *(uint8_t*)0x7fff00202cdb = 0x0;
    *(uint8_t*)0x7fff00202cda = 0x0;
    *(uint8_t*)0x7fff00202cd9 = 0x0;
    *(uint8_t*)0x7fff00202cd8 = 0x0;
    *(uint8_t*)0x7fff00202cd7 = 0x0;
    *(uint8_t*)0x7fff00202cd6 = 0x0;
    *(uint8_t*)0x7fff00202cd5 = 0x0;
    *(uint8_t*)0x7fff00202cd4 = 0x0;
    *(uint8_t*)0x7fff00202cd3 = 0x0;
    *(uint8_t*)0x7fff00202cd2 = 0x0;
    *(uint8_t*)0x7fff00202cd1 = 0x0;
    *(uint128_t*)0x7fff00202cd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202cef = 0x0;
    *(uint8_t*)0x7fff00202cee = 0x0;
    *(uint8_t*)0x7fff00202ced = 0x0;
    *(uint8_t*)0x7fff00202cec = 0x0;
    *(uint8_t*)0x7fff00202ceb = 0x0;
    *(uint8_t*)0x7fff00202cea = 0x0;
    *(uint8_t*)0x7fff00202ce9 = 0x0;
    *(uint8_t*)0x7fff00202ce8 = 0x0;
    *(uint8_t*)0x7fff00202ce7 = 0x0;
    *(uint8_t*)0x7fff00202ce6 = 0x0;
    *(uint8_t*)0x7fff00202ce5 = 0x0;
    *(uint8_t*)0x7fff00202ce4 = 0x0;
    *(uint8_t*)0x7fff00202ce3 = 0x0;
    *(uint8_t*)0x7fff00202ce2 = 0x0;
    *(uint8_t*)0x7fff00202ce1 = 0x0;
    *(uint128_t*)0x7fff00202ce0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202cff = 0x0;
    *(uint8_t*)0x7fff00202cfe = 0x0;
    *(uint8_t*)0x7fff00202cfd = 0x0;
    *(uint8_t*)0x7fff00202cfc = 0x0;
    *(uint8_t*)0x7fff00202cfb = 0x0;
    *(uint8_t*)0x7fff00202cfa = 0x0;
    *(uint8_t*)0x7fff00202cf9 = 0x0;
    *(uint8_t*)0x7fff00202cf8 = 0x0;
    *(uint8_t*)0x7fff00202cf7 = 0x0;
    *(uint8_t*)0x7fff00202cf6 = 0x0;
    *(uint8_t*)0x7fff00202cf5 = 0x0;
    *(uint8_t*)0x7fff00202cf4 = 0x0;
    *(uint8_t*)0x7fff00202cf3 = 0x0;
    *(uint8_t*)0x7fff00202cf2 = 0x0;
    *(uint8_t*)0x7fff00202cf1 = 0x0;
    *(uint128_t*)0x7fff00202cf0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202d0f = 0x0;
    *(uint8_t*)0x7fff00202d0e = 0x0;
    *(uint8_t*)0x7fff00202d0d = 0x0;
    *(uint8_t*)0x7fff00202d0c = 0x0;
    *(uint8_t*)0x7fff00202d0b = 0x0;
    *(uint8_t*)0x7fff00202d0a = 0x0;
    *(uint8_t*)0x7fff00202d09 = 0x0;
    *(uint8_t*)0x7fff00202d08 = 0x0;
    *(uint8_t*)0x7fff00202d07 = 0x0;
    *(uint8_t*)0x7fff00202d06 = 0x0;
    *(uint8_t*)0x7fff00202d05 = 0x0;
    *(uint8_t*)0x7fff00202d04 = 0x0;
    *(uint8_t*)0x7fff00202d03 = 0x0;
    *(uint8_t*)0x7fff00202d02 = 0x0;
    *(uint8_t*)0x7fff00202d01 = 0x0;
    *(uint128_t*)0x7fff00202d00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202d1f = 0x0;
    *(uint8_t*)0x7fff00202d1e = 0x0;
    *(uint8_t*)0x7fff00202d1d = 0x0;
    *(uint8_t*)0x7fff00202d1c = 0x0;
    *(uint8_t*)0x7fff00202d1b = 0x0;
    *(uint8_t*)0x7fff00202d1a = 0x0;
    *(uint8_t*)0x7fff00202d19 = 0x0;
    *(uint8_t*)0x7fff00202d18 = 0x0;
    *(uint8_t*)0x7fff00202d17 = 0x0;
    *(uint8_t*)0x7fff00202d16 = 0x0;
    *(uint8_t*)0x7fff00202d15 = 0x0;
    *(uint8_t*)0x7fff00202d14 = 0x0;
    *(uint8_t*)0x7fff00202d13 = 0x0;
    *(uint8_t*)0x7fff00202d12 = 0x0;
    *(uint8_t*)0x7fff00202d11 = 0x0;
    *(uint128_t*)0x7fff00202d10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202d2f = 0x0;
    *(uint8_t*)0x7fff00202d2e = 0x0;
    *(uint8_t*)0x7fff00202d2d = 0x0;
    *(uint8_t*)0x7fff00202d2c = 0x0;
    *(uint8_t*)0x7fff00202d2b = 0x0;
    *(uint8_t*)0x7fff00202d2a = 0x0;
    *(uint8_t*)0x7fff00202d29 = 0x0;
    *(uint8_t*)0x7fff00202d28 = 0x0;
    *(uint8_t*)0x7fff00202d27 = 0x0;
    *(uint8_t*)0x7fff00202d26 = 0x0;
    *(uint8_t*)0x7fff00202d25 = 0x0;
    *(uint8_t*)0x7fff00202d24 = 0x0;
    *(uint8_t*)0x7fff00202d23 = 0x0;
    *(uint8_t*)0x7fff00202d22 = 0x0;
    *(uint8_t*)0x7fff00202d21 = 0x0;
    *(uint128_t*)0x7fff00202d20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202d3f = 0x0;
    *(uint8_t*)0x7fff00202d3e = 0x0;
    *(uint8_t*)0x7fff00202d3d = 0x0;
    *(uint8_t*)0x7fff00202d3c = 0x0;
    *(uint8_t*)0x7fff00202d3b = 0x0;
    *(uint8_t*)0x7fff00202d3a = 0x0;
    *(uint8_t*)0x7fff00202d39 = 0x0;
    *(uint8_t*)0x7fff00202d38 = 0x0;
    *(uint8_t*)0x7fff00202d37 = 0x0;
    *(uint8_t*)0x7fff00202d36 = 0x0;
    *(uint8_t*)0x7fff00202d35 = 0x0;
    *(uint8_t*)0x7fff00202d34 = 0x0;
    *(uint8_t*)0x7fff00202d33 = 0x0;
    *(uint8_t*)0x7fff00202d32 = 0x0;
    *(uint8_t*)0x7fff00202d31 = 0x0;
    *(uint128_t*)0x7fff00202d30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t528;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202d4f = 0x0;
    *(uint8_t*)0x7fff00202d4e = 0x0;
    *(uint8_t*)0x7fff00202d4d = 0x0;
    *(uint8_t*)0x7fff00202d4c = 0x0;
    *(uint8_t*)0x7fff00202d4b = 0x0;
    *(uint8_t*)0x7fff00202d4a = 0x0;
    *(uint8_t*)0x7fff00202d49 = 0x0;
    *(uint8_t*)0x7fff00202d48 = 0x0;
    *(uint8_t*)0x7fff00202d47 = 0x0;
    *(uint8_t*)0x7fff00202d46 = 0x0;
    *(uint8_t*)0x7fff00202d45 = 0x0;
    *(uint8_t*)0x7fff00202d44 = 0x0;
    *(uint8_t*)0x7fff00202d43 = 0x0;
    *(uint8_t*)0x7fff00202d42 = 0x0;
    *(uint8_t*)0x7fff00202d41 = 0x0;
    *(uint128_t*)0x7fff00202d40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202d5f = 0x0;
    *(uint8_t*)0x7fff00202d5e = 0x0;
    *(uint8_t*)0x7fff00202d5d = 0x0;
    *(uint8_t*)0x7fff00202d5c = 0x0;
    *(uint8_t*)0x7fff00202d5b = 0x0;
    *(uint8_t*)0x7fff00202d5a = 0x0;
    *(uint8_t*)0x7fff00202d59 = 0x0;
    *(uint8_t*)0x7fff00202d58 = 0x0;
    *(uint8_t*)0x7fff00202d57 = 0x0;
    *(uint8_t*)0x7fff00202d56 = 0x0;
    *(uint8_t*)0x7fff00202d55 = 0x0;
    *(uint8_t*)0x7fff00202d54 = 0x0;
    *(uint8_t*)0x7fff00202d53 = 0x0;
    *(uint8_t*)0x7fff00202d52 = 0x0;
    *(uint8_t*)0x7fff00202d51 = 0x0;
    *(uint128_t*)0x7fff00202d50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202d6f = 0x0;
    *(uint8_t*)0x7fff00202d6e = 0x0;
    *(uint8_t*)0x7fff00202d6d = 0x0;
    *(uint8_t*)0x7fff00202d6c = 0x0;
    *(uint8_t*)0x7fff00202d6b = 0x0;
    *(uint8_t*)0x7fff00202d6a = 0x0;
    *(uint8_t*)0x7fff00202d69 = 0x0;
    *(uint8_t*)0x7fff00202d68 = 0x0;
    *(uint8_t*)0x7fff00202d67 = 0x0;
    *(uint8_t*)0x7fff00202d66 = 0x0;
    *(uint8_t*)0x7fff00202d65 = 0x0;
    *(uint8_t*)0x7fff00202d64 = 0x0;
    *(uint8_t*)0x7fff00202d63 = 0x0;
    *(uint8_t*)0x7fff00202d62 = 0x0;
    *(uint8_t*)0x7fff00202d61 = 0x0;
    *(uint128_t*)0x7fff00202d60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202d7f = 0x0;
    *(uint8_t*)0x7fff00202d7e = 0x0;
    *(uint8_t*)0x7fff00202d7d = 0x0;
    *(uint8_t*)0x7fff00202d7c = 0x0;
    *(uint8_t*)0x7fff00202d7b = 0x0;
    *(uint8_t*)0x7fff00202d7a = 0x0;
    *(uint8_t*)0x7fff00202d79 = 0x0;
    *(uint8_t*)0x7fff00202d78 = 0x0;
    *(uint8_t*)0x7fff00202d77 = 0x0;
    *(uint8_t*)0x7fff00202d76 = 0x0;
    *(uint8_t*)0x7fff00202d75 = 0x0;
    *(uint8_t*)0x7fff00202d74 = 0x0;
    *(uint8_t*)0x7fff00202d73 = 0x0;
    *(uint8_t*)0x7fff00202d72 = 0x0;
    *(uint8_t*)0x7fff00202d71 = 0x0;
    *(uint128_t*)0x7fff00202d70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202d8f = 0x0;
    *(uint8_t*)0x7fff00202d8e = 0x0;
    *(uint8_t*)0x7fff00202d8d = 0x0;
    *(uint8_t*)0x7fff00202d8c = 0x0;
    *(uint8_t*)0x7fff00202d8b = 0x0;
    *(uint8_t*)0x7fff00202d8a = 0x0;
    *(uint8_t*)0x7fff00202d89 = 0x0;
    *(uint8_t*)0x7fff00202d88 = 0x0;
    *(uint8_t*)0x7fff00202d87 = 0x0;
    *(uint8_t*)0x7fff00202d86 = 0x0;
    *(uint8_t*)0x7fff00202d85 = 0x0;
    *(uint8_t*)0x7fff00202d84 = 0x0;
    *(uint8_t*)0x7fff00202d83 = 0x0;
    *(uint8_t*)0x7fff00202d82 = 0x0;
    *(uint8_t*)0x7fff00202d81 = 0x0;
    *(uint128_t*)0x7fff00202d80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202d9f = 0x0;
    *(uint8_t*)0x7fff00202d9e = 0x0;
    *(uint8_t*)0x7fff00202d9d = 0x0;
    *(uint8_t*)0x7fff00202d9c = 0x0;
    *(uint8_t*)0x7fff00202d9b = 0x0;
    *(uint8_t*)0x7fff00202d9a = 0x0;
    *(uint8_t*)0x7fff00202d99 = 0x0;
    *(uint8_t*)0x7fff00202d98 = 0x0;
    *(uint8_t*)0x7fff00202d97 = 0x0;
    *(uint8_t*)0x7fff00202d96 = 0x0;
    *(uint8_t*)0x7fff00202d95 = 0x0;
    *(uint8_t*)0x7fff00202d94 = 0x0;
    *(uint8_t*)0x7fff00202d93 = 0x0;
    *(uint8_t*)0x7fff00202d92 = 0x0;
    *(uint8_t*)0x7fff00202d91 = 0x0;
    *(uint128_t*)0x7fff00202d90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202daf = 0x0;
    *(uint8_t*)0x7fff00202dae = 0x0;
    *(uint8_t*)0x7fff00202dad = 0x0;
    *(uint8_t*)0x7fff00202dac = 0x0;
    *(uint8_t*)0x7fff00202dab = 0x0;
    *(uint8_t*)0x7fff00202daa = 0x0;
    *(uint8_t*)0x7fff00202da9 = 0x0;
    *(uint8_t*)0x7fff00202da8 = 0x0;
    *(uint8_t*)0x7fff00202da7 = 0x0;
    *(uint8_t*)0x7fff00202da6 = 0x0;
    *(uint8_t*)0x7fff00202da5 = 0x0;
    *(uint8_t*)0x7fff00202da4 = 0x0;
    *(uint8_t*)0x7fff00202da3 = 0x0;
    *(uint8_t*)0x7fff00202da2 = 0x0;
    *(uint8_t*)0x7fff00202da1 = 0x0;
    *(uint128_t*)0x7fff00202da0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202dbf = 0x0;
    *(uint8_t*)0x7fff00202dbe = 0x0;
    *(uint8_t*)0x7fff00202dbd = 0x0;
    *(uint8_t*)0x7fff00202dbc = 0x0;
    *(uint8_t*)0x7fff00202dbb = 0x0;
    *(uint8_t*)0x7fff00202dba = 0x0;
    *(uint8_t*)0x7fff00202db9 = 0x0;
    *(uint8_t*)0x7fff00202db8 = 0x0;
    *(uint8_t*)0x7fff00202db7 = 0x0;
    *(uint8_t*)0x7fff00202db6 = 0x0;
    *(uint8_t*)0x7fff00202db5 = 0x0;
    *(uint8_t*)0x7fff00202db4 = 0x0;
    *(uint8_t*)0x7fff00202db3 = 0x0;
    *(uint8_t*)0x7fff00202db2 = 0x0;
    *(uint8_t*)0x7fff00202db1 = 0x0;
    *(uint128_t*)0x7fff00202db0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t530;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202dcf = 0x0;
    *(uint8_t*)0x7fff00202dce = 0x0;
    *(uint8_t*)0x7fff00202dcd = 0x0;
    *(uint8_t*)0x7fff00202dcc = 0x0;
    *(uint8_t*)0x7fff00202dcb = 0x0;
    *(uint8_t*)0x7fff00202dca = 0x0;
    *(uint8_t*)0x7fff00202dc9 = 0x0;
    *(uint8_t*)0x7fff00202dc8 = 0x0;
    *(uint8_t*)0x7fff00202dc7 = 0x0;
    *(uint8_t*)0x7fff00202dc6 = 0x0;
    *(uint8_t*)0x7fff00202dc5 = 0x0;
    *(uint8_t*)0x7fff00202dc4 = 0x0;
    *(uint8_t*)0x7fff00202dc3 = 0x0;
    *(uint8_t*)0x7fff00202dc2 = 0x0;
    *(uint8_t*)0x7fff00202dc1 = 0x0;
    *(uint128_t*)0x7fff00202dc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202ddf = 0x0;
    *(uint8_t*)0x7fff00202dde = 0x0;
    *(uint8_t*)0x7fff00202ddd = 0x0;
    *(uint8_t*)0x7fff00202ddc = 0x0;
    *(uint8_t*)0x7fff00202ddb = 0x0;
    *(uint8_t*)0x7fff00202dda = 0x0;
    *(uint8_t*)0x7fff00202dd9 = 0x0;
    *(uint8_t*)0x7fff00202dd8 = 0x0;
    *(uint8_t*)0x7fff00202dd7 = 0x0;
    *(uint8_t*)0x7fff00202dd6 = 0x0;
    *(uint8_t*)0x7fff00202dd5 = 0x0;
    *(uint8_t*)0x7fff00202dd4 = 0x0;
    *(uint8_t*)0x7fff00202dd3 = 0x0;
    *(uint8_t*)0x7fff00202dd2 = 0x0;
    *(uint8_t*)0x7fff00202dd1 = 0x0;
    *(uint128_t*)0x7fff00202dd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202def = 0x0;
    *(uint8_t*)0x7fff00202dee = 0x0;
    *(uint8_t*)0x7fff00202ded = 0x0;
    *(uint8_t*)0x7fff00202dec = 0x0;
    *(uint8_t*)0x7fff00202deb = 0x0;
    *(uint8_t*)0x7fff00202dea = 0x0;
    *(uint8_t*)0x7fff00202de9 = 0x0;
    *(uint8_t*)0x7fff00202de8 = 0x0;
    *(uint8_t*)0x7fff00202de7 = 0x0;
    *(uint8_t*)0x7fff00202de6 = 0x0;
    *(uint8_t*)0x7fff00202de5 = 0x0;
    *(uint8_t*)0x7fff00202de4 = 0x0;
    *(uint8_t*)0x7fff00202de3 = 0x0;
    *(uint8_t*)0x7fff00202de2 = 0x0;
    *(uint8_t*)0x7fff00202de1 = 0x0;
    *(uint128_t*)0x7fff00202de0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202dff = 0x0;
    *(uint8_t*)0x7fff00202dfe = 0x0;
    *(uint8_t*)0x7fff00202dfd = 0x0;
    *(uint8_t*)0x7fff00202dfc = 0x0;
    *(uint8_t*)0x7fff00202dfb = 0x0;
    *(uint8_t*)0x7fff00202dfa = 0x0;
    *(uint8_t*)0x7fff00202df9 = 0x0;
    *(uint8_t*)0x7fff00202df8 = 0x0;
    *(uint8_t*)0x7fff00202df7 = 0x0;
    *(uint8_t*)0x7fff00202df6 = 0x0;
    *(uint8_t*)0x7fff00202df5 = 0x0;
    *(uint8_t*)0x7fff00202df4 = 0x0;
    *(uint8_t*)0x7fff00202df3 = 0x0;
    *(uint8_t*)0x7fff00202df2 = 0x0;
    *(uint8_t*)0x7fff00202df1 = 0x0;
    *(uint128_t*)0x7fff00202df0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202e0f = 0x0;
    *(uint8_t*)0x7fff00202e0e = 0x0;
    *(uint8_t*)0x7fff00202e0d = 0x0;
    *(uint8_t*)0x7fff00202e0c = 0x0;
    *(uint8_t*)0x7fff00202e0b = 0x0;
    *(uint8_t*)0x7fff00202e0a = 0x0;
    *(uint8_t*)0x7fff00202e09 = 0x0;
    *(uint8_t*)0x7fff00202e08 = 0x0;
    *(uint8_t*)0x7fff00202e07 = 0x0;
    *(uint8_t*)0x7fff00202e06 = 0x0;
    *(uint8_t*)0x7fff00202e05 = 0x0;
    *(uint8_t*)0x7fff00202e04 = 0x0;
    *(uint8_t*)0x7fff00202e03 = 0x0;
    *(uint8_t*)0x7fff00202e02 = 0x0;
    *(uint8_t*)0x7fff00202e01 = 0x0;
    *(uint128_t*)0x7fff00202e00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202e1f = 0x0;
    *(uint8_t*)0x7fff00202e1e = 0x0;
    *(uint8_t*)0x7fff00202e1d = 0x0;
    *(uint8_t*)0x7fff00202e1c = 0x0;
    *(uint8_t*)0x7fff00202e1b = 0x0;
    *(uint8_t*)0x7fff00202e1a = 0x0;
    *(uint8_t*)0x7fff00202e19 = 0x0;
    *(uint8_t*)0x7fff00202e18 = 0x0;
    *(uint8_t*)0x7fff00202e17 = 0x0;
    *(uint8_t*)0x7fff00202e16 = 0x0;
    *(uint8_t*)0x7fff00202e15 = 0x0;
    *(uint8_t*)0x7fff00202e14 = 0x0;
    *(uint8_t*)0x7fff00202e13 = 0x0;
    *(uint8_t*)0x7fff00202e12 = 0x0;
    *(uint8_t*)0x7fff00202e11 = 0x0;
    *(uint128_t*)0x7fff00202e10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202e2f = 0x0;
    *(uint8_t*)0x7fff00202e2e = 0x0;
    *(uint8_t*)0x7fff00202e2d = 0x0;
    *(uint8_t*)0x7fff00202e2c = 0x0;
    *(uint8_t*)0x7fff00202e2b = 0x0;
    *(uint8_t*)0x7fff00202e2a = 0x0;
    *(uint8_t*)0x7fff00202e29 = 0x0;
    *(uint8_t*)0x7fff00202e28 = 0x0;
    *(uint8_t*)0x7fff00202e27 = 0x0;
    *(uint8_t*)0x7fff00202e26 = 0x0;
    *(uint8_t*)0x7fff00202e25 = 0x0;
    *(uint8_t*)0x7fff00202e24 = 0x0;
    *(uint8_t*)0x7fff00202e23 = 0x0;
    *(uint8_t*)0x7fff00202e22 = 0x0;
    *(uint8_t*)0x7fff00202e21 = 0x0;
    *(uint128_t*)0x7fff00202e20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202e3f = 0x0;
    *(uint8_t*)0x7fff00202e3e = 0x0;
    *(uint8_t*)0x7fff00202e3d = 0x0;
    *(uint8_t*)0x7fff00202e3c = 0x0;
    *(uint8_t*)0x7fff00202e3b = 0x0;
    *(uint8_t*)0x7fff00202e3a = 0x0;
    *(uint8_t*)0x7fff00202e39 = 0x0;
    *(uint8_t*)0x7fff00202e38 = 0x0;
    *(uint8_t*)0x7fff00202e37 = 0x0;
    *(uint8_t*)0x7fff00202e36 = 0x0;
    *(uint8_t*)0x7fff00202e35 = 0x0;
    *(uint8_t*)0x7fff00202e34 = 0x0;
    *(uint8_t*)0x7fff00202e33 = 0x0;
    *(uint8_t*)0x7fff00202e32 = 0x0;
    *(uint8_t*)0x7fff00202e31 = 0x0;
    *(uint128_t*)0x7fff00202e30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t532;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202e4f = 0x0;
    *(uint8_t*)0x7fff00202e4e = 0x0;
    *(uint8_t*)0x7fff00202e4d = 0x0;
    *(uint8_t*)0x7fff00202e4c = 0x0;
    *(uint8_t*)0x7fff00202e4b = 0x0;
    *(uint8_t*)0x7fff00202e4a = 0x0;
    *(uint8_t*)0x7fff00202e49 = 0x0;
    *(uint8_t*)0x7fff00202e48 = 0x0;
    *(uint8_t*)0x7fff00202e47 = 0x0;
    *(uint8_t*)0x7fff00202e46 = 0x0;
    *(uint8_t*)0x7fff00202e45 = 0x0;
    *(uint8_t*)0x7fff00202e44 = 0x0;
    *(uint8_t*)0x7fff00202e43 = 0x0;
    *(uint8_t*)0x7fff00202e42 = 0x0;
    *(uint8_t*)0x7fff00202e41 = 0x0;
    *(uint128_t*)0x7fff00202e40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202e5f = 0x0;
    *(uint8_t*)0x7fff00202e5e = 0x0;
    *(uint8_t*)0x7fff00202e5d = 0x0;
    *(uint8_t*)0x7fff00202e5c = 0x0;
    *(uint8_t*)0x7fff00202e5b = 0x0;
    *(uint8_t*)0x7fff00202e5a = 0x0;
    *(uint8_t*)0x7fff00202e59 = 0x0;
    *(uint8_t*)0x7fff00202e58 = 0x0;
    *(uint8_t*)0x7fff00202e57 = 0x0;
    *(uint8_t*)0x7fff00202e56 = 0x0;
    *(uint8_t*)0x7fff00202e55 = 0x0;
    *(uint8_t*)0x7fff00202e54 = 0x0;
    *(uint8_t*)0x7fff00202e53 = 0x0;
    *(uint8_t*)0x7fff00202e52 = 0x0;
    *(uint8_t*)0x7fff00202e51 = 0x0;
    *(uint128_t*)0x7fff00202e50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202e6f = 0x0;
    *(uint8_t*)0x7fff00202e6e = 0x0;
    *(uint8_t*)0x7fff00202e6d = 0x0;
    *(uint8_t*)0x7fff00202e6c = 0x0;
    *(uint8_t*)0x7fff00202e6b = 0x0;
    *(uint8_t*)0x7fff00202e6a = 0x0;
    *(uint8_t*)0x7fff00202e69 = 0x0;
    *(uint8_t*)0x7fff00202e68 = 0x0;
    *(uint8_t*)0x7fff00202e67 = 0x0;
    *(uint8_t*)0x7fff00202e66 = 0x0;
    *(uint8_t*)0x7fff00202e65 = 0x0;
    *(uint8_t*)0x7fff00202e64 = 0x0;
    *(uint8_t*)0x7fff00202e63 = 0x0;
    *(uint8_t*)0x7fff00202e62 = 0x0;
    *(uint8_t*)0x7fff00202e61 = 0x0;
    *(uint128_t*)0x7fff00202e60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202e7f = 0x0;
    *(uint8_t*)0x7fff00202e7e = 0x0;
    *(uint8_t*)0x7fff00202e7d = 0x0;
    *(uint8_t*)0x7fff00202e7c = 0x0;
    *(uint8_t*)0x7fff00202e7b = 0x0;
    *(uint8_t*)0x7fff00202e7a = 0x0;
    *(uint8_t*)0x7fff00202e79 = 0x0;
    *(uint8_t*)0x7fff00202e78 = 0x0;
    *(uint8_t*)0x7fff00202e77 = 0x0;
    *(uint8_t*)0x7fff00202e76 = 0x0;
    *(uint8_t*)0x7fff00202e75 = 0x0;
    *(uint8_t*)0x7fff00202e74 = 0x0;
    *(uint8_t*)0x7fff00202e73 = 0x0;
    *(uint8_t*)0x7fff00202e72 = 0x0;
    *(uint8_t*)0x7fff00202e71 = 0x0;
    *(uint128_t*)0x7fff00202e70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202e8f = 0x0;
    *(uint8_t*)0x7fff00202e8e = 0x0;
    *(uint8_t*)0x7fff00202e8d = 0x0;
    *(uint8_t*)0x7fff00202e8c = 0x0;
    *(uint8_t*)0x7fff00202e8b = 0x0;
    *(uint8_t*)0x7fff00202e8a = 0x0;
    *(uint8_t*)0x7fff00202e89 = 0x0;
    *(uint8_t*)0x7fff00202e88 = 0x0;
    *(uint8_t*)0x7fff00202e87 = 0x0;
    *(uint8_t*)0x7fff00202e86 = 0x0;
    *(uint8_t*)0x7fff00202e85 = 0x0;
    *(uint8_t*)0x7fff00202e84 = 0x0;
    *(uint8_t*)0x7fff00202e83 = 0x0;
    *(uint8_t*)0x7fff00202e82 = 0x0;
    *(uint8_t*)0x7fff00202e81 = 0x0;
    *(uint128_t*)0x7fff00202e80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202e9f = 0x0;
    *(uint8_t*)0x7fff00202e9e = 0x0;
    *(uint8_t*)0x7fff00202e9d = 0x0;
    *(uint8_t*)0x7fff00202e9c = 0x0;
    *(uint8_t*)0x7fff00202e9b = 0x0;
    *(uint8_t*)0x7fff00202e9a = 0x0;
    *(uint8_t*)0x7fff00202e99 = 0x0;
    *(uint8_t*)0x7fff00202e98 = 0x0;
    *(uint8_t*)0x7fff00202e97 = 0x0;
    *(uint8_t*)0x7fff00202e96 = 0x0;
    *(uint8_t*)0x7fff00202e95 = 0x0;
    *(uint8_t*)0x7fff00202e94 = 0x0;
    *(uint8_t*)0x7fff00202e93 = 0x0;
    *(uint8_t*)0x7fff00202e92 = 0x0;
    *(uint8_t*)0x7fff00202e91 = 0x0;
    *(uint128_t*)0x7fff00202e90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202eaf = 0x0;
    *(uint8_t*)0x7fff00202eae = 0x0;
    *(uint8_t*)0x7fff00202ead = 0x0;
    *(uint8_t*)0x7fff00202eac = 0x0;
    *(uint8_t*)0x7fff00202eab = 0x0;
    *(uint8_t*)0x7fff00202eaa = 0x0;
    *(uint8_t*)0x7fff00202ea9 = 0x0;
    *(uint8_t*)0x7fff00202ea8 = 0x0;
    *(uint8_t*)0x7fff00202ea7 = 0x0;
    *(uint8_t*)0x7fff00202ea6 = 0x0;
    *(uint8_t*)0x7fff00202ea5 = 0x0;
    *(uint8_t*)0x7fff00202ea4 = 0x0;
    *(uint8_t*)0x7fff00202ea3 = 0x0;
    *(uint8_t*)0x7fff00202ea2 = 0x0;
    *(uint8_t*)0x7fff00202ea1 = 0x0;
    *(uint128_t*)0x7fff00202ea0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202ebf = 0x0;
    *(uint8_t*)0x7fff00202ebe = 0x0;
    *(uint8_t*)0x7fff00202ebd = 0x0;
    *(uint8_t*)0x7fff00202ebc = 0x0;
    *(uint8_t*)0x7fff00202ebb = 0x0;
    *(uint8_t*)0x7fff00202eba = 0x0;
    *(uint8_t*)0x7fff00202eb9 = 0x0;
    *(uint8_t*)0x7fff00202eb8 = 0x0;
    *(uint8_t*)0x7fff00202eb7 = 0x0;
    *(uint8_t*)0x7fff00202eb6 = 0x0;
    *(uint8_t*)0x7fff00202eb5 = 0x0;
    *(uint8_t*)0x7fff00202eb4 = 0x0;
    *(uint8_t*)0x7fff00202eb3 = 0x0;
    *(uint8_t*)0x7fff00202eb2 = 0x0;
    *(uint8_t*)0x7fff00202eb1 = 0x0;
    *(uint128_t*)0x7fff00202eb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t534;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202ecf = 0x0;
    *(uint8_t*)0x7fff00202ece = 0x0;
    *(uint8_t*)0x7fff00202ecd = 0x0;
    *(uint8_t*)0x7fff00202ecc = 0x0;
    *(uint8_t*)0x7fff00202ecb = 0x0;
    *(uint8_t*)0x7fff00202eca = 0x0;
    *(uint8_t*)0x7fff00202ec9 = 0x0;
    *(uint8_t*)0x7fff00202ec8 = 0x0;
    *(uint8_t*)0x7fff00202ec7 = 0x0;
    *(uint8_t*)0x7fff00202ec6 = 0x0;
    *(uint8_t*)0x7fff00202ec5 = 0x0;
    *(uint8_t*)0x7fff00202ec4 = 0x0;
    *(uint8_t*)0x7fff00202ec3 = 0x0;
    *(uint8_t*)0x7fff00202ec2 = 0x0;
    *(uint8_t*)0x7fff00202ec1 = 0x0;
    *(uint128_t*)0x7fff00202ec0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202edf = 0x0;
    *(uint8_t*)0x7fff00202ede = 0x0;
    *(uint8_t*)0x7fff00202edd = 0x0;
    *(uint8_t*)0x7fff00202edc = 0x0;
    *(uint8_t*)0x7fff00202edb = 0x0;
    *(uint8_t*)0x7fff00202eda = 0x0;
    *(uint8_t*)0x7fff00202ed9 = 0x0;
    *(uint8_t*)0x7fff00202ed8 = 0x0;
    *(uint8_t*)0x7fff00202ed7 = 0x0;
    *(uint8_t*)0x7fff00202ed6 = 0x0;
    *(uint8_t*)0x7fff00202ed5 = 0x0;
    *(uint8_t*)0x7fff00202ed4 = 0x0;
    *(uint8_t*)0x7fff00202ed3 = 0x0;
    *(uint8_t*)0x7fff00202ed2 = 0x0;
    *(uint8_t*)0x7fff00202ed1 = 0x0;
    *(uint128_t*)0x7fff00202ed0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202eef = 0x0;
    *(uint8_t*)0x7fff00202eee = 0x0;
    *(uint8_t*)0x7fff00202eed = 0x0;
    *(uint8_t*)0x7fff00202eec = 0x0;
    *(uint8_t*)0x7fff00202eeb = 0x0;
    *(uint8_t*)0x7fff00202eea = 0x0;
    *(uint8_t*)0x7fff00202ee9 = 0x0;
    *(uint8_t*)0x7fff00202ee8 = 0x0;
    *(uint8_t*)0x7fff00202ee7 = 0x0;
    *(uint8_t*)0x7fff00202ee6 = 0x0;
    *(uint8_t*)0x7fff00202ee5 = 0x0;
    *(uint8_t*)0x7fff00202ee4 = 0x0;
    *(uint8_t*)0x7fff00202ee3 = 0x0;
    *(uint8_t*)0x7fff00202ee2 = 0x0;
    *(uint8_t*)0x7fff00202ee1 = 0x0;
    *(uint128_t*)0x7fff00202ee0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202eff = 0x0;
    *(uint8_t*)0x7fff00202efe = 0x0;
    *(uint8_t*)0x7fff00202efd = 0x0;
    *(uint8_t*)0x7fff00202efc = 0x0;
    *(uint8_t*)0x7fff00202efb = 0x0;
    *(uint8_t*)0x7fff00202efa = 0x0;
    *(uint8_t*)0x7fff00202ef9 = 0x0;
    *(uint8_t*)0x7fff00202ef8 = 0x0;
    *(uint8_t*)0x7fff00202ef7 = 0x0;
    *(uint8_t*)0x7fff00202ef6 = 0x0;
    *(uint8_t*)0x7fff00202ef5 = 0x0;
    *(uint8_t*)0x7fff00202ef4 = 0x0;
    *(uint8_t*)0x7fff00202ef3 = 0x0;
    *(uint8_t*)0x7fff00202ef2 = 0x0;
    *(uint8_t*)0x7fff00202ef1 = 0x0;
    *(uint128_t*)0x7fff00202ef0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202f0f = 0x0;
    *(uint8_t*)0x7fff00202f0e = 0x0;
    *(uint8_t*)0x7fff00202f0d = 0x0;
    *(uint8_t*)0x7fff00202f0c = 0x0;
    *(uint8_t*)0x7fff00202f0b = 0x0;
    *(uint8_t*)0x7fff00202f0a = 0x0;
    *(uint8_t*)0x7fff00202f09 = 0x0;
    *(uint8_t*)0x7fff00202f08 = 0x0;
    *(uint8_t*)0x7fff00202f07 = 0x0;
    *(uint8_t*)0x7fff00202f06 = 0x0;
    *(uint8_t*)0x7fff00202f05 = 0x0;
    *(uint8_t*)0x7fff00202f04 = 0x0;
    *(uint8_t*)0x7fff00202f03 = 0x0;
    *(uint8_t*)0x7fff00202f02 = 0x0;
    *(uint8_t*)0x7fff00202f01 = 0x0;
    *(uint128_t*)0x7fff00202f00 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202f1f = 0x0;
    *(uint8_t*)0x7fff00202f1e = 0x0;
    *(uint8_t*)0x7fff00202f1d = 0x0;
    *(uint8_t*)0x7fff00202f1c = 0x0;
    *(uint8_t*)0x7fff00202f1b = 0x0;
    *(uint8_t*)0x7fff00202f1a = 0x0;
    *(uint8_t*)0x7fff00202f19 = 0x0;
    *(uint8_t*)0x7fff00202f18 = 0x0;
    *(uint8_t*)0x7fff00202f17 = 0x0;
    *(uint8_t*)0x7fff00202f16 = 0x0;
    *(uint8_t*)0x7fff00202f15 = 0x0;
    *(uint8_t*)0x7fff00202f14 = 0x0;
    *(uint8_t*)0x7fff00202f13 = 0x0;
    *(uint8_t*)0x7fff00202f12 = 0x0;
    *(uint8_t*)0x7fff00202f11 = 0x0;
    *(uint128_t*)0x7fff00202f10 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202f2f = 0x0;
    *(uint8_t*)0x7fff00202f2e = 0x0;
    *(uint8_t*)0x7fff00202f2d = 0x0;
    *(uint8_t*)0x7fff00202f2c = 0x0;
    *(uint8_t*)0x7fff00202f2b = 0x0;
    *(uint8_t*)0x7fff00202f2a = 0x0;
    *(uint8_t*)0x7fff00202f29 = 0x0;
    *(uint8_t*)0x7fff00202f28 = 0x0;
    *(uint8_t*)0x7fff00202f27 = 0x0;
    *(uint8_t*)0x7fff00202f26 = 0x0;
    *(uint8_t*)0x7fff00202f25 = 0x0;
    *(uint8_t*)0x7fff00202f24 = 0x0;
    *(uint8_t*)0x7fff00202f23 = 0x0;
    *(uint8_t*)0x7fff00202f22 = 0x0;
    *(uint8_t*)0x7fff00202f21 = 0x0;
    *(uint128_t*)0x7fff00202f20 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202f3f = 0x0;
    *(uint8_t*)0x7fff00202f3e = 0x0;
    *(uint8_t*)0x7fff00202f3d = 0x0;
    *(uint8_t*)0x7fff00202f3c = 0x0;
    *(uint8_t*)0x7fff00202f3b = 0x0;
    *(uint8_t*)0x7fff00202f3a = 0x0;
    *(uint8_t*)0x7fff00202f39 = 0x0;
    *(uint8_t*)0x7fff00202f38 = 0x0;
    *(uint8_t*)0x7fff00202f37 = 0x0;
    *(uint8_t*)0x7fff00202f36 = 0x0;
    *(uint8_t*)0x7fff00202f35 = 0x0;
    *(uint8_t*)0x7fff00202f34 = 0x0;
    *(uint8_t*)0x7fff00202f33 = 0x0;
    *(uint8_t*)0x7fff00202f32 = 0x0;
    *(uint8_t*)0x7fff00202f31 = 0x0;
    *(uint128_t*)0x7fff00202f30 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t536;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202f4f = 0x0;
    *(uint8_t*)0x7fff00202f4e = 0x0;
    *(uint8_t*)0x7fff00202f4d = 0x0;
    *(uint8_t*)0x7fff00202f4c = 0x0;
    *(uint8_t*)0x7fff00202f4b = 0x0;
    *(uint8_t*)0x7fff00202f4a = 0x0;
    *(uint8_t*)0x7fff00202f49 = 0x0;
    *(uint8_t*)0x7fff00202f48 = 0x0;
    *(uint8_t*)0x7fff00202f47 = 0x0;
    *(uint8_t*)0x7fff00202f46 = 0x0;
    *(uint8_t*)0x7fff00202f45 = 0x0;
    *(uint8_t*)0x7fff00202f44 = 0x0;
    *(uint8_t*)0x7fff00202f43 = 0x0;
    *(uint8_t*)0x7fff00202f42 = 0x0;
    *(uint8_t*)0x7fff00202f41 = 0x0;
    *(uint128_t*)0x7fff00202f40 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202f5f = 0x0;
    *(uint8_t*)0x7fff00202f5e = 0x0;
    *(uint8_t*)0x7fff00202f5d = 0x0;
    *(uint8_t*)0x7fff00202f5c = 0x0;
    *(uint8_t*)0x7fff00202f5b = 0x0;
    *(uint8_t*)0x7fff00202f5a = 0x0;
    *(uint8_t*)0x7fff00202f59 = 0x0;
    *(uint8_t*)0x7fff00202f58 = 0x0;
    *(uint8_t*)0x7fff00202f57 = 0x0;
    *(uint8_t*)0x7fff00202f56 = 0x0;
    *(uint8_t*)0x7fff00202f55 = 0x0;
    *(uint8_t*)0x7fff00202f54 = 0x0;
    *(uint8_t*)0x7fff00202f53 = 0x0;
    *(uint8_t*)0x7fff00202f52 = 0x0;
    *(uint8_t*)0x7fff00202f51 = 0x0;
    *(uint128_t*)0x7fff00202f50 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202f6f = 0x0;
    *(uint8_t*)0x7fff00202f6e = 0x0;
    *(uint8_t*)0x7fff00202f6d = 0x0;
    *(uint8_t*)0x7fff00202f6c = 0x0;
    *(uint8_t*)0x7fff00202f6b = 0x0;
    *(uint8_t*)0x7fff00202f6a = 0x0;
    *(uint8_t*)0x7fff00202f69 = 0x0;
    *(uint8_t*)0x7fff00202f68 = 0x0;
    *(uint8_t*)0x7fff00202f67 = 0x0;
    *(uint8_t*)0x7fff00202f66 = 0x0;
    *(uint8_t*)0x7fff00202f65 = 0x0;
    *(uint8_t*)0x7fff00202f64 = 0x0;
    *(uint8_t*)0x7fff00202f63 = 0x0;
    *(uint8_t*)0x7fff00202f62 = 0x0;
    *(uint8_t*)0x7fff00202f61 = 0x0;
    *(uint128_t*)0x7fff00202f60 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202f7f = 0x0;
    *(uint8_t*)0x7fff00202f7e = 0x0;
    *(uint8_t*)0x7fff00202f7d = 0x0;
    *(uint8_t*)0x7fff00202f7c = 0x0;
    *(uint8_t*)0x7fff00202f7b = 0x0;
    *(uint8_t*)0x7fff00202f7a = 0x0;
    *(uint8_t*)0x7fff00202f79 = 0x0;
    *(uint8_t*)0x7fff00202f78 = 0x0;
    *(uint8_t*)0x7fff00202f77 = 0x0;
    *(uint8_t*)0x7fff00202f76 = 0x0;
    *(uint8_t*)0x7fff00202f75 = 0x0;
    *(uint8_t*)0x7fff00202f74 = 0x0;
    *(uint8_t*)0x7fff00202f73 = 0x0;
    *(uint8_t*)0x7fff00202f72 = 0x0;
    *(uint8_t*)0x7fff00202f71 = 0x0;
    *(uint128_t*)0x7fff00202f70 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff00202f8f = 0x0;
    *(uint8_t*)0x7fff00202f8e = 0x0;
    *(uint8_t*)0x7fff00202f8d = 0x0;
    *(uint8_t*)0x7fff00202f8c = 0x0;
    *(uint8_t*)0x7fff00202f8b = 0x0;
    *(uint8_t*)0x7fff00202f8a = 0x0;
    *(uint8_t*)0x7fff00202f89 = 0x0;
    *(uint8_t*)0x7fff00202f88 = 0x0;
    *(uint8_t*)0x7fff00202f87 = 0x0;
    *(uint8_t*)0x7fff00202f86 = 0x0;
    *(uint8_t*)0x7fff00202f85 = 0x0;
    *(uint8_t*)0x7fff00202f84 = 0x0;
    *(uint8_t*)0x7fff00202f83 = 0x0;
    *(uint8_t*)0x7fff00202f82 = 0x0;
    *(uint8_t*)0x7fff00202f81 = 0x0;
    *(uint128_t*)0x7fff00202f80 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff00202f9f = 0x0;
    *(uint8_t*)0x7fff00202f9e = 0x0;
    *(uint8_t*)0x7fff00202f9d = 0x0;
    *(uint8_t*)0x7fff00202f9c = 0x0;
    *(uint8_t*)0x7fff00202f9b = 0x0;
    *(uint8_t*)0x7fff00202f9a = 0x0;
    *(uint8_t*)0x7fff00202f99 = 0x0;
    *(uint8_t*)0x7fff00202f98 = 0x0;
    *(uint8_t*)0x7fff00202f97 = 0x0;
    *(uint8_t*)0x7fff00202f96 = 0x0;
    *(uint8_t*)0x7fff00202f95 = 0x0;
    *(uint8_t*)0x7fff00202f94 = 0x0;
    *(uint8_t*)0x7fff00202f93 = 0x0;
    *(uint8_t*)0x7fff00202f92 = 0x0;
    *(uint8_t*)0x7fff00202f91 = 0x0;
    *(uint128_t*)0x7fff00202f90 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff00202faf = 0x0;
    *(uint8_t*)0x7fff00202fae = 0x0;
    *(uint8_t*)0x7fff00202fad = 0x0;
    *(uint8_t*)0x7fff00202fac = 0x0;
    *(uint8_t*)0x7fff00202fab = 0x0;
    *(uint8_t*)0x7fff00202faa = 0x0;
    *(uint8_t*)0x7fff00202fa9 = 0x0;
    *(uint8_t*)0x7fff00202fa8 = 0x0;
    *(uint8_t*)0x7fff00202fa7 = 0x0;
    *(uint8_t*)0x7fff00202fa6 = 0x0;
    *(uint8_t*)0x7fff00202fa5 = 0x0;
    *(uint8_t*)0x7fff00202fa4 = 0x0;
    *(uint8_t*)0x7fff00202fa3 = 0x0;
    *(uint8_t*)0x7fff00202fa2 = 0x0;
    *(uint8_t*)0x7fff00202fa1 = 0x0;
    *(uint128_t*)0x7fff00202fa0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff00202fbf = 0x0;
    *(uint8_t*)0x7fff00202fbe = 0x0;
    *(uint8_t*)0x7fff00202fbd = 0x0;
    *(uint8_t*)0x7fff00202fbc = 0x0;
    *(uint8_t*)0x7fff00202fbb = 0x0;
    *(uint8_t*)0x7fff00202fba = 0x0;
    *(uint8_t*)0x7fff00202fb9 = 0x0;
    *(uint8_t*)0x7fff00202fb8 = 0x0;
    *(uint8_t*)0x7fff00202fb7 = 0x0;
    *(uint8_t*)0x7fff00202fb6 = 0x0;
    *(uint8_t*)0x7fff00202fb5 = 0x0;
    *(uint8_t*)0x7fff00202fb4 = 0x0;
    *(uint8_t*)0x7fff00202fb3 = 0x0;
    *(uint8_t*)0x7fff00202fb2 = 0x0;
    *(uint8_t*)0x7fff00202fb1 = 0x0;
    *(uint128_t*)0x7fff00202fb0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t538;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff00202fcf = 0x0;
    *(uint8_t*)0x7fff00202fce = 0x0;
    *(uint8_t*)0x7fff00202fcd = 0x0;
    *(uint8_t*)0x7fff00202fcc = 0x0;
    *(uint8_t*)0x7fff00202fcb = 0x0;
    *(uint8_t*)0x7fff00202fca = 0x0;
    *(uint8_t*)0x7fff00202fc9 = 0x0;
    *(uint8_t*)0x7fff00202fc8 = 0x0;
    *(uint8_t*)0x7fff00202fc7 = 0x0;
    *(uint8_t*)0x7fff00202fc6 = 0x0;
    *(uint8_t*)0x7fff00202fc5 = 0x0;
    *(uint8_t*)0x7fff00202fc4 = 0x0;
    *(uint8_t*)0x7fff00202fc3 = 0x0;
    *(uint8_t*)0x7fff00202fc2 = 0x0;
    *(uint8_t*)0x7fff00202fc1 = 0x0;
    *(uint128_t*)0x7fff00202fc0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff00202fdf = 0x0;
    *(uint8_t*)0x7fff00202fde = 0x0;
    *(uint8_t*)0x7fff00202fdd = 0x0;
    *(uint8_t*)0x7fff00202fdc = 0x0;
    *(uint8_t*)0x7fff00202fdb = 0x0;
    *(uint8_t*)0x7fff00202fda = 0x0;
    *(uint8_t*)0x7fff00202fd9 = 0x0;
    *(uint8_t*)0x7fff00202fd8 = 0x0;
    *(uint8_t*)0x7fff00202fd7 = 0x0;
    *(uint8_t*)0x7fff00202fd6 = 0x0;
    *(uint8_t*)0x7fff00202fd5 = 0x0;
    *(uint8_t*)0x7fff00202fd4 = 0x0;
    *(uint8_t*)0x7fff00202fd3 = 0x0;
    *(uint8_t*)0x7fff00202fd2 = 0x0;
    *(uint8_t*)0x7fff00202fd1 = 0x0;
    *(uint128_t*)0x7fff00202fd0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff00202fef = 0x0;
    *(uint8_t*)0x7fff00202fee = 0x0;
    *(uint8_t*)0x7fff00202fed = 0x0;
    *(uint8_t*)0x7fff00202fec = 0x0;
    *(uint8_t*)0x7fff00202feb = 0x0;
    *(uint8_t*)0x7fff00202fea = 0x0;
    *(uint8_t*)0x7fff00202fe9 = 0x0;
    *(uint8_t*)0x7fff00202fe8 = 0x0;
    *(uint8_t*)0x7fff00202fe7 = 0x0;
    *(uint8_t*)0x7fff00202fe6 = 0x0;
    *(uint8_t*)0x7fff00202fe5 = 0x0;
    *(uint8_t*)0x7fff00202fe4 = 0x0;
    *(uint8_t*)0x7fff00202fe3 = 0x0;
    *(uint8_t*)0x7fff00202fe2 = 0x0;
    *(uint8_t*)0x7fff00202fe1 = 0x0;
    *(uint128_t*)0x7fff00202fe0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff00202fff = 0x0;
    *(uint8_t*)0x7fff00202ffe = 0x0;
    *(uint8_t*)0x7fff00202ffd = 0x0;
    *(uint8_t*)0x7fff00202ffc = 0x0;
    *(uint8_t*)0x7fff00202ffb = 0x0;
    *(uint8_t*)0x7fff00202ffa = 0x0;
    *(uint8_t*)0x7fff00202ff9 = 0x0;
    *(uint8_t*)0x7fff00202ff8 = 0x0;
    *(uint8_t*)0x7fff00202ff7 = 0x0;
    *(uint8_t*)0x7fff00202ff6 = 0x0;
    *(uint8_t*)0x7fff00202ff5 = 0x0;
    *(uint8_t*)0x7fff00202ff4 = 0x0;
    *(uint8_t*)0x7fff00202ff3 = 0x0;
    *(uint8_t*)0x7fff00202ff2 = 0x0;
    *(uint8_t*)0x7fff00202ff1 = 0x0;
    *(uint128_t*)0x7fff00202ff0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020300f = 0x0;
    *(uint8_t*)0x7fff0020300e = 0x0;
    *(uint8_t*)0x7fff0020300d = 0x0;
    *(uint8_t*)0x7fff0020300c = 0x0;
    *(uint8_t*)0x7fff0020300b = 0x0;
    *(uint8_t*)0x7fff0020300a = 0x0;
    *(uint8_t*)0x7fff00203009 = 0x0;
    *(uint8_t*)0x7fff00203008 = 0x0;
    *(uint8_t*)0x7fff00203007 = 0x0;
    *(uint8_t*)0x7fff00203006 = 0x0;
    *(uint8_t*)0x7fff00203005 = 0x0;
    *(uint8_t*)0x7fff00203004 = 0x0;
    *(uint8_t*)0x7fff00203003 = 0x0;
    *(uint8_t*)0x7fff00203002 = 0x0;
    *(uint8_t*)0x7fff00203001 = 0x0;
    *(uint128_t*)0x7fff00203000 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020301f = 0x0;
    *(uint8_t*)0x7fff0020301e = 0x0;
    *(uint8_t*)0x7fff0020301d = 0x0;
    *(uint8_t*)0x7fff0020301c = 0x0;
    *(uint8_t*)0x7fff0020301b = 0x0;
    *(uint8_t*)0x7fff0020301a = 0x0;
    *(uint8_t*)0x7fff00203019 = 0x0;
    *(uint8_t*)0x7fff00203018 = 0x0;
    *(uint8_t*)0x7fff00203017 = 0x0;
    *(uint8_t*)0x7fff00203016 = 0x0;
    *(uint8_t*)0x7fff00203015 = 0x0;
    *(uint8_t*)0x7fff00203014 = 0x0;
    *(uint8_t*)0x7fff00203013 = 0x0;
    *(uint8_t*)0x7fff00203012 = 0x0;
    *(uint8_t*)0x7fff00203011 = 0x0;
    *(uint128_t*)0x7fff00203010 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020302f = 0x0;
    *(uint8_t*)0x7fff0020302e = 0x0;
    *(uint8_t*)0x7fff0020302d = 0x0;
    *(uint8_t*)0x7fff0020302c = 0x0;
    *(uint8_t*)0x7fff0020302b = 0x0;
    *(uint8_t*)0x7fff0020302a = 0x0;
    *(uint8_t*)0x7fff00203029 = 0x0;
    *(uint8_t*)0x7fff00203028 = 0x0;
    *(uint8_t*)0x7fff00203027 = 0x0;
    *(uint8_t*)0x7fff00203026 = 0x0;
    *(uint8_t*)0x7fff00203025 = 0x0;
    *(uint8_t*)0x7fff00203024 = 0x0;
    *(uint8_t*)0x7fff00203023 = 0x0;
    *(uint8_t*)0x7fff00203022 = 0x0;
    *(uint8_t*)0x7fff00203021 = 0x0;
    *(uint128_t*)0x7fff00203020 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020303f = 0x0;
    *(uint8_t*)0x7fff0020303e = 0x0;
    *(uint8_t*)0x7fff0020303d = 0x0;
    *(uint8_t*)0x7fff0020303c = 0x0;
    *(uint8_t*)0x7fff0020303b = 0x0;
    *(uint8_t*)0x7fff0020303a = 0x0;
    *(uint8_t*)0x7fff00203039 = 0x0;
    *(uint8_t*)0x7fff00203038 = 0x0;
    *(uint8_t*)0x7fff00203037 = 0x0;
    *(uint8_t*)0x7fff00203036 = 0x0;
    *(uint8_t*)0x7fff00203035 = 0x0;
    *(uint8_t*)0x7fff00203034 = 0x0;
    *(uint8_t*)0x7fff00203033 = 0x0;
    *(uint8_t*)0x7fff00203032 = 0x0;
    *(uint8_t*)0x7fff00203031 = 0x0;
    *(uint128_t*)0x7fff00203030 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t540;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020304f = 0x0;
    *(uint8_t*)0x7fff0020304e = 0x0;
    *(uint8_t*)0x7fff0020304d = 0x0;
    *(uint8_t*)0x7fff0020304c = 0x0;
    *(uint8_t*)0x7fff0020304b = 0x0;
    *(uint8_t*)0x7fff0020304a = 0x0;
    *(uint8_t*)0x7fff00203049 = 0x0;
    *(uint8_t*)0x7fff00203048 = 0x0;
    *(uint8_t*)0x7fff00203047 = 0x0;
    *(uint8_t*)0x7fff00203046 = 0x0;
    *(uint8_t*)0x7fff00203045 = 0x0;
    *(uint8_t*)0x7fff00203044 = 0x0;
    *(uint8_t*)0x7fff00203043 = 0x0;
    *(uint8_t*)0x7fff00203042 = 0x0;
    *(uint8_t*)0x7fff00203041 = 0x0;
    *(uint128_t*)0x7fff00203040 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020305f = 0x0;
    *(uint8_t*)0x7fff0020305e = 0x0;
    *(uint8_t*)0x7fff0020305d = 0x0;
    *(uint8_t*)0x7fff0020305c = 0x0;
    *(uint8_t*)0x7fff0020305b = 0x0;
    *(uint8_t*)0x7fff0020305a = 0x0;
    *(uint8_t*)0x7fff00203059 = 0x0;
    *(uint8_t*)0x7fff00203058 = 0x0;
    *(uint8_t*)0x7fff00203057 = 0x0;
    *(uint8_t*)0x7fff00203056 = 0x0;
    *(uint8_t*)0x7fff00203055 = 0x0;
    *(uint8_t*)0x7fff00203054 = 0x0;
    *(uint8_t*)0x7fff00203053 = 0x0;
    *(uint8_t*)0x7fff00203052 = 0x0;
    *(uint8_t*)0x7fff00203051 = 0x0;
    *(uint128_t*)0x7fff00203050 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020306f = 0x0;
    *(uint8_t*)0x7fff0020306e = 0x0;
    *(uint8_t*)0x7fff0020306d = 0x0;
    *(uint8_t*)0x7fff0020306c = 0x0;
    *(uint8_t*)0x7fff0020306b = 0x0;
    *(uint8_t*)0x7fff0020306a = 0x0;
    *(uint8_t*)0x7fff00203069 = 0x0;
    *(uint8_t*)0x7fff00203068 = 0x0;
    *(uint8_t*)0x7fff00203067 = 0x0;
    *(uint8_t*)0x7fff00203066 = 0x0;
    *(uint8_t*)0x7fff00203065 = 0x0;
    *(uint8_t*)0x7fff00203064 = 0x0;
    *(uint8_t*)0x7fff00203063 = 0x0;
    *(uint8_t*)0x7fff00203062 = 0x0;
    *(uint8_t*)0x7fff00203061 = 0x0;
    *(uint128_t*)0x7fff00203060 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020307f = 0x0;
    *(uint8_t*)0x7fff0020307e = 0x0;
    *(uint8_t*)0x7fff0020307d = 0x0;
    *(uint8_t*)0x7fff0020307c = 0x0;
    *(uint8_t*)0x7fff0020307b = 0x0;
    *(uint8_t*)0x7fff0020307a = 0x0;
    *(uint8_t*)0x7fff00203079 = 0x0;
    *(uint8_t*)0x7fff00203078 = 0x0;
    *(uint8_t*)0x7fff00203077 = 0x0;
    *(uint8_t*)0x7fff00203076 = 0x0;
    *(uint8_t*)0x7fff00203075 = 0x0;
    *(uint8_t*)0x7fff00203074 = 0x0;
    *(uint8_t*)0x7fff00203073 = 0x0;
    *(uint8_t*)0x7fff00203072 = 0x0;
    *(uint8_t*)0x7fff00203071 = 0x0;
    *(uint128_t*)0x7fff00203070 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020308f = 0x0;
    *(uint8_t*)0x7fff0020308e = 0x0;
    *(uint8_t*)0x7fff0020308d = 0x0;
    *(uint8_t*)0x7fff0020308c = 0x0;
    *(uint8_t*)0x7fff0020308b = 0x0;
    *(uint8_t*)0x7fff0020308a = 0x0;
    *(uint8_t*)0x7fff00203089 = 0x0;
    *(uint8_t*)0x7fff00203088 = 0x0;
    *(uint8_t*)0x7fff00203087 = 0x0;
    *(uint8_t*)0x7fff00203086 = 0x0;
    *(uint8_t*)0x7fff00203085 = 0x0;
    *(uint8_t*)0x7fff00203084 = 0x0;
    *(uint8_t*)0x7fff00203083 = 0x0;
    *(uint8_t*)0x7fff00203082 = 0x0;
    *(uint8_t*)0x7fff00203081 = 0x0;
    *(uint128_t*)0x7fff00203080 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020309f = 0x0;
    *(uint8_t*)0x7fff0020309e = 0x0;
    *(uint8_t*)0x7fff0020309d = 0x0;
    *(uint8_t*)0x7fff0020309c = 0x0;
    *(uint8_t*)0x7fff0020309b = 0x0;
    *(uint8_t*)0x7fff0020309a = 0x0;
    *(uint8_t*)0x7fff00203099 = 0x0;
    *(uint8_t*)0x7fff00203098 = 0x0;
    *(uint8_t*)0x7fff00203097 = 0x0;
    *(uint8_t*)0x7fff00203096 = 0x0;
    *(uint8_t*)0x7fff00203095 = 0x0;
    *(uint8_t*)0x7fff00203094 = 0x0;
    *(uint8_t*)0x7fff00203093 = 0x0;
    *(uint8_t*)0x7fff00203092 = 0x0;
    *(uint8_t*)0x7fff00203091 = 0x0;
    *(uint128_t*)0x7fff00203090 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002030af = 0x0;
    *(uint8_t*)0x7fff002030ae = 0x0;
    *(uint8_t*)0x7fff002030ad = 0x0;
    *(uint8_t*)0x7fff002030ac = 0x0;
    *(uint8_t*)0x7fff002030ab = 0x0;
    *(uint8_t*)0x7fff002030aa = 0x0;
    *(uint8_t*)0x7fff002030a9 = 0x0;
    *(uint8_t*)0x7fff002030a8 = 0x0;
    *(uint8_t*)0x7fff002030a7 = 0x0;
    *(uint8_t*)0x7fff002030a6 = 0x0;
    *(uint8_t*)0x7fff002030a5 = 0x0;
    *(uint8_t*)0x7fff002030a4 = 0x0;
    *(uint8_t*)0x7fff002030a3 = 0x0;
    *(uint8_t*)0x7fff002030a2 = 0x0;
    *(uint8_t*)0x7fff002030a1 = 0x0;
    *(uint128_t*)0x7fff002030a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002030bf = 0x0;
    *(uint8_t*)0x7fff002030be = 0x0;
    *(uint8_t*)0x7fff002030bd = 0x0;
    *(uint8_t*)0x7fff002030bc = 0x0;
    *(uint8_t*)0x7fff002030bb = 0x0;
    *(uint8_t*)0x7fff002030ba = 0x0;
    *(uint8_t*)0x7fff002030b9 = 0x0;
    *(uint8_t*)0x7fff002030b8 = 0x0;
    *(uint8_t*)0x7fff002030b7 = 0x0;
    *(uint8_t*)0x7fff002030b6 = 0x0;
    *(uint8_t*)0x7fff002030b5 = 0x0;
    *(uint8_t*)0x7fff002030b4 = 0x0;
    *(uint8_t*)0x7fff002030b3 = 0x0;
    *(uint8_t*)0x7fff002030b2 = 0x0;
    *(uint8_t*)0x7fff002030b1 = 0x0;
    *(uint128_t*)0x7fff002030b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t542;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002030cf = 0x0;
    *(uint8_t*)0x7fff002030ce = 0x0;
    *(uint8_t*)0x7fff002030cd = 0x0;
    *(uint8_t*)0x7fff002030cc = 0x0;
    *(uint8_t*)0x7fff002030cb = 0x0;
    *(uint8_t*)0x7fff002030ca = 0x0;
    *(uint8_t*)0x7fff002030c9 = 0x0;
    *(uint8_t*)0x7fff002030c8 = 0x0;
    *(uint8_t*)0x7fff002030c7 = 0x0;
    *(uint8_t*)0x7fff002030c6 = 0x0;
    *(uint8_t*)0x7fff002030c5 = 0x0;
    *(uint8_t*)0x7fff002030c4 = 0x0;
    *(uint8_t*)0x7fff002030c3 = 0x0;
    *(uint8_t*)0x7fff002030c2 = 0x0;
    *(uint8_t*)0x7fff002030c1 = 0x0;
    *(uint128_t*)0x7fff002030c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002030df = 0x0;
    *(uint8_t*)0x7fff002030de = 0x0;
    *(uint8_t*)0x7fff002030dd = 0x0;
    *(uint8_t*)0x7fff002030dc = 0x0;
    *(uint8_t*)0x7fff002030db = 0x0;
    *(uint8_t*)0x7fff002030da = 0x0;
    *(uint8_t*)0x7fff002030d9 = 0x0;
    *(uint8_t*)0x7fff002030d8 = 0x0;
    *(uint8_t*)0x7fff002030d7 = 0x0;
    *(uint8_t*)0x7fff002030d6 = 0x0;
    *(uint8_t*)0x7fff002030d5 = 0x0;
    *(uint8_t*)0x7fff002030d4 = 0x0;
    *(uint8_t*)0x7fff002030d3 = 0x0;
    *(uint8_t*)0x7fff002030d2 = 0x0;
    *(uint8_t*)0x7fff002030d1 = 0x0;
    *(uint128_t*)0x7fff002030d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002030ef = 0x0;
    *(uint8_t*)0x7fff002030ee = 0x0;
    *(uint8_t*)0x7fff002030ed = 0x0;
    *(uint8_t*)0x7fff002030ec = 0x0;
    *(uint8_t*)0x7fff002030eb = 0x0;
    *(uint8_t*)0x7fff002030ea = 0x0;
    *(uint8_t*)0x7fff002030e9 = 0x0;
    *(uint8_t*)0x7fff002030e8 = 0x0;
    *(uint8_t*)0x7fff002030e7 = 0x0;
    *(uint8_t*)0x7fff002030e6 = 0x0;
    *(uint8_t*)0x7fff002030e5 = 0x0;
    *(uint8_t*)0x7fff002030e4 = 0x0;
    *(uint8_t*)0x7fff002030e3 = 0x0;
    *(uint8_t*)0x7fff002030e2 = 0x0;
    *(uint8_t*)0x7fff002030e1 = 0x0;
    *(uint128_t*)0x7fff002030e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002030ff = 0x0;
    *(uint8_t*)0x7fff002030fe = 0x0;
    *(uint8_t*)0x7fff002030fd = 0x0;
    *(uint8_t*)0x7fff002030fc = 0x0;
    *(uint8_t*)0x7fff002030fb = 0x0;
    *(uint8_t*)0x7fff002030fa = 0x0;
    *(uint8_t*)0x7fff002030f9 = 0x0;
    *(uint8_t*)0x7fff002030f8 = 0x0;
    *(uint8_t*)0x7fff002030f7 = 0x0;
    *(uint8_t*)0x7fff002030f6 = 0x0;
    *(uint8_t*)0x7fff002030f5 = 0x0;
    *(uint8_t*)0x7fff002030f4 = 0x0;
    *(uint8_t*)0x7fff002030f3 = 0x0;
    *(uint8_t*)0x7fff002030f2 = 0x0;
    *(uint8_t*)0x7fff002030f1 = 0x0;
    *(uint128_t*)0x7fff002030f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020310f = 0x0;
    *(uint8_t*)0x7fff0020310e = 0x0;
    *(uint8_t*)0x7fff0020310d = 0x0;
    *(uint8_t*)0x7fff0020310c = 0x0;
    *(uint8_t*)0x7fff0020310b = 0x0;
    *(uint8_t*)0x7fff0020310a = 0x0;
    *(uint8_t*)0x7fff00203109 = 0x0;
    *(uint8_t*)0x7fff00203108 = 0x0;
    *(uint8_t*)0x7fff00203107 = 0x0;
    *(uint8_t*)0x7fff00203106 = 0x0;
    *(uint8_t*)0x7fff00203105 = 0x0;
    *(uint8_t*)0x7fff00203104 = 0x0;
    *(uint8_t*)0x7fff00203103 = 0x0;
    *(uint8_t*)0x7fff00203102 = 0x0;
    *(uint8_t*)0x7fff00203101 = 0x0;
    *(uint128_t*)0x7fff00203100 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020311f = 0x0;
    *(uint8_t*)0x7fff0020311e = 0x0;
    *(uint8_t*)0x7fff0020311d = 0x0;
    *(uint8_t*)0x7fff0020311c = 0x0;
    *(uint8_t*)0x7fff0020311b = 0x0;
    *(uint8_t*)0x7fff0020311a = 0x0;
    *(uint8_t*)0x7fff00203119 = 0x0;
    *(uint8_t*)0x7fff00203118 = 0x0;
    *(uint8_t*)0x7fff00203117 = 0x0;
    *(uint8_t*)0x7fff00203116 = 0x0;
    *(uint8_t*)0x7fff00203115 = 0x0;
    *(uint8_t*)0x7fff00203114 = 0x0;
    *(uint8_t*)0x7fff00203113 = 0x0;
    *(uint8_t*)0x7fff00203112 = 0x0;
    *(uint8_t*)0x7fff00203111 = 0x0;
    *(uint128_t*)0x7fff00203110 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020312f = 0x0;
    *(uint8_t*)0x7fff0020312e = 0x0;
    *(uint8_t*)0x7fff0020312d = 0x0;
    *(uint8_t*)0x7fff0020312c = 0x0;
    *(uint8_t*)0x7fff0020312b = 0x0;
    *(uint8_t*)0x7fff0020312a = 0x0;
    *(uint8_t*)0x7fff00203129 = 0x0;
    *(uint8_t*)0x7fff00203128 = 0x0;
    *(uint8_t*)0x7fff00203127 = 0x0;
    *(uint8_t*)0x7fff00203126 = 0x0;
    *(uint8_t*)0x7fff00203125 = 0x0;
    *(uint8_t*)0x7fff00203124 = 0x0;
    *(uint8_t*)0x7fff00203123 = 0x0;
    *(uint8_t*)0x7fff00203122 = 0x0;
    *(uint8_t*)0x7fff00203121 = 0x0;
    *(uint128_t*)0x7fff00203120 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020313f = 0x0;
    *(uint8_t*)0x7fff0020313e = 0x0;
    *(uint8_t*)0x7fff0020313d = 0x0;
    *(uint8_t*)0x7fff0020313c = 0x0;
    *(uint8_t*)0x7fff0020313b = 0x0;
    *(uint8_t*)0x7fff0020313a = 0x0;
    *(uint8_t*)0x7fff00203139 = 0x0;
    *(uint8_t*)0x7fff00203138 = 0x0;
    *(uint8_t*)0x7fff00203137 = 0x0;
    *(uint8_t*)0x7fff00203136 = 0x0;
    *(uint8_t*)0x7fff00203135 = 0x0;
    *(uint8_t*)0x7fff00203134 = 0x0;
    *(uint8_t*)0x7fff00203133 = 0x0;
    *(uint8_t*)0x7fff00203132 = 0x0;
    *(uint8_t*)0x7fff00203131 = 0x0;
    *(uint128_t*)0x7fff00203130 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t544;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020314f = 0x0;
    *(uint8_t*)0x7fff0020314e = 0x0;
    *(uint8_t*)0x7fff0020314d = 0x0;
    *(uint8_t*)0x7fff0020314c = 0x0;
    *(uint8_t*)0x7fff0020314b = 0x0;
    *(uint8_t*)0x7fff0020314a = 0x0;
    *(uint8_t*)0x7fff00203149 = 0x0;
    *(uint8_t*)0x7fff00203148 = 0x0;
    *(uint8_t*)0x7fff00203147 = 0x0;
    *(uint8_t*)0x7fff00203146 = 0x0;
    *(uint8_t*)0x7fff00203145 = 0x0;
    *(uint8_t*)0x7fff00203144 = 0x0;
    *(uint8_t*)0x7fff00203143 = 0x0;
    *(uint8_t*)0x7fff00203142 = 0x0;
    *(uint8_t*)0x7fff00203141 = 0x0;
    *(uint128_t*)0x7fff00203140 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020315f = 0x0;
    *(uint8_t*)0x7fff0020315e = 0x0;
    *(uint8_t*)0x7fff0020315d = 0x0;
    *(uint8_t*)0x7fff0020315c = 0x0;
    *(uint8_t*)0x7fff0020315b = 0x0;
    *(uint8_t*)0x7fff0020315a = 0x0;
    *(uint8_t*)0x7fff00203159 = 0x0;
    *(uint8_t*)0x7fff00203158 = 0x0;
    *(uint8_t*)0x7fff00203157 = 0x0;
    *(uint8_t*)0x7fff00203156 = 0x0;
    *(uint8_t*)0x7fff00203155 = 0x0;
    *(uint8_t*)0x7fff00203154 = 0x0;
    *(uint8_t*)0x7fff00203153 = 0x0;
    *(uint8_t*)0x7fff00203152 = 0x0;
    *(uint8_t*)0x7fff00203151 = 0x0;
    *(uint128_t*)0x7fff00203150 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020316f = 0x0;
    *(uint8_t*)0x7fff0020316e = 0x0;
    *(uint8_t*)0x7fff0020316d = 0x0;
    *(uint8_t*)0x7fff0020316c = 0x0;
    *(uint8_t*)0x7fff0020316b = 0x0;
    *(uint8_t*)0x7fff0020316a = 0x0;
    *(uint8_t*)0x7fff00203169 = 0x0;
    *(uint8_t*)0x7fff00203168 = 0x0;
    *(uint8_t*)0x7fff00203167 = 0x0;
    *(uint8_t*)0x7fff00203166 = 0x0;
    *(uint8_t*)0x7fff00203165 = 0x0;
    *(uint8_t*)0x7fff00203164 = 0x0;
    *(uint8_t*)0x7fff00203163 = 0x0;
    *(uint8_t*)0x7fff00203162 = 0x0;
    *(uint8_t*)0x7fff00203161 = 0x0;
    *(uint128_t*)0x7fff00203160 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020317f = 0x0;
    *(uint8_t*)0x7fff0020317e = 0x0;
    *(uint8_t*)0x7fff0020317d = 0x0;
    *(uint8_t*)0x7fff0020317c = 0x0;
    *(uint8_t*)0x7fff0020317b = 0x0;
    *(uint8_t*)0x7fff0020317a = 0x0;
    *(uint8_t*)0x7fff00203179 = 0x0;
    *(uint8_t*)0x7fff00203178 = 0x0;
    *(uint8_t*)0x7fff00203177 = 0x0;
    *(uint8_t*)0x7fff00203176 = 0x0;
    *(uint8_t*)0x7fff00203175 = 0x0;
    *(uint8_t*)0x7fff00203174 = 0x0;
    *(uint8_t*)0x7fff00203173 = 0x0;
    *(uint8_t*)0x7fff00203172 = 0x0;
    *(uint8_t*)0x7fff00203171 = 0x0;
    *(uint128_t*)0x7fff00203170 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020318f = 0x0;
    *(uint8_t*)0x7fff0020318e = 0x0;
    *(uint8_t*)0x7fff0020318d = 0x0;
    *(uint8_t*)0x7fff0020318c = 0x0;
    *(uint8_t*)0x7fff0020318b = 0x0;
    *(uint8_t*)0x7fff0020318a = 0x0;
    *(uint8_t*)0x7fff00203189 = 0x0;
    *(uint8_t*)0x7fff00203188 = 0x0;
    *(uint8_t*)0x7fff00203187 = 0x0;
    *(uint8_t*)0x7fff00203186 = 0x0;
    *(uint8_t*)0x7fff00203185 = 0x0;
    *(uint8_t*)0x7fff00203184 = 0x0;
    *(uint8_t*)0x7fff00203183 = 0x0;
    *(uint8_t*)0x7fff00203182 = 0x0;
    *(uint8_t*)0x7fff00203181 = 0x0;
    *(uint128_t*)0x7fff00203180 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020319f = 0x0;
    *(uint8_t*)0x7fff0020319e = 0x0;
    *(uint8_t*)0x7fff0020319d = 0x0;
    *(uint8_t*)0x7fff0020319c = 0x0;
    *(uint8_t*)0x7fff0020319b = 0x0;
    *(uint8_t*)0x7fff0020319a = 0x0;
    *(uint8_t*)0x7fff00203199 = 0x0;
    *(uint8_t*)0x7fff00203198 = 0x0;
    *(uint8_t*)0x7fff00203197 = 0x0;
    *(uint8_t*)0x7fff00203196 = 0x0;
    *(uint8_t*)0x7fff00203195 = 0x0;
    *(uint8_t*)0x7fff00203194 = 0x0;
    *(uint8_t*)0x7fff00203193 = 0x0;
    *(uint8_t*)0x7fff00203192 = 0x0;
    *(uint8_t*)0x7fff00203191 = 0x0;
    *(uint128_t*)0x7fff00203190 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002031af = 0x0;
    *(uint8_t*)0x7fff002031ae = 0x0;
    *(uint8_t*)0x7fff002031ad = 0x0;
    *(uint8_t*)0x7fff002031ac = 0x0;
    *(uint8_t*)0x7fff002031ab = 0x0;
    *(uint8_t*)0x7fff002031aa = 0x0;
    *(uint8_t*)0x7fff002031a9 = 0x0;
    *(uint8_t*)0x7fff002031a8 = 0x0;
    *(uint8_t*)0x7fff002031a7 = 0x0;
    *(uint8_t*)0x7fff002031a6 = 0x0;
    *(uint8_t*)0x7fff002031a5 = 0x0;
    *(uint8_t*)0x7fff002031a4 = 0x0;
    *(uint8_t*)0x7fff002031a3 = 0x0;
    *(uint8_t*)0x7fff002031a2 = 0x0;
    *(uint8_t*)0x7fff002031a1 = 0x0;
    *(uint128_t*)0x7fff002031a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002031bf = 0x0;
    *(uint8_t*)0x7fff002031be = 0x0;
    *(uint8_t*)0x7fff002031bd = 0x0;
    *(uint8_t*)0x7fff002031bc = 0x0;
    *(uint8_t*)0x7fff002031bb = 0x0;
    *(uint8_t*)0x7fff002031ba = 0x0;
    *(uint8_t*)0x7fff002031b9 = 0x0;
    *(uint8_t*)0x7fff002031b8 = 0x0;
    *(uint8_t*)0x7fff002031b7 = 0x0;
    *(uint8_t*)0x7fff002031b6 = 0x0;
    *(uint8_t*)0x7fff002031b5 = 0x0;
    *(uint8_t*)0x7fff002031b4 = 0x0;
    *(uint8_t*)0x7fff002031b3 = 0x0;
    *(uint8_t*)0x7fff002031b2 = 0x0;
    *(uint8_t*)0x7fff002031b1 = 0x0;
    *(uint128_t*)0x7fff002031b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t546;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002031cf = 0x0;
    *(uint8_t*)0x7fff002031ce = 0x0;
    *(uint8_t*)0x7fff002031cd = 0x0;
    *(uint8_t*)0x7fff002031cc = 0x0;
    *(uint8_t*)0x7fff002031cb = 0x0;
    *(uint8_t*)0x7fff002031ca = 0x0;
    *(uint8_t*)0x7fff002031c9 = 0x0;
    *(uint8_t*)0x7fff002031c8 = 0x0;
    *(uint8_t*)0x7fff002031c7 = 0x0;
    *(uint8_t*)0x7fff002031c6 = 0x0;
    *(uint8_t*)0x7fff002031c5 = 0x0;
    *(uint8_t*)0x7fff002031c4 = 0x0;
    *(uint8_t*)0x7fff002031c3 = 0x0;
    *(uint8_t*)0x7fff002031c2 = 0x0;
    *(uint8_t*)0x7fff002031c1 = 0x0;
    *(uint128_t*)0x7fff002031c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002031df = 0x0;
    *(uint8_t*)0x7fff002031de = 0x0;
    *(uint8_t*)0x7fff002031dd = 0x0;
    *(uint8_t*)0x7fff002031dc = 0x0;
    *(uint8_t*)0x7fff002031db = 0x0;
    *(uint8_t*)0x7fff002031da = 0x0;
    *(uint8_t*)0x7fff002031d9 = 0x0;
    *(uint8_t*)0x7fff002031d8 = 0x0;
    *(uint8_t*)0x7fff002031d7 = 0x0;
    *(uint8_t*)0x7fff002031d6 = 0x0;
    *(uint8_t*)0x7fff002031d5 = 0x0;
    *(uint8_t*)0x7fff002031d4 = 0x0;
    *(uint8_t*)0x7fff002031d3 = 0x0;
    *(uint8_t*)0x7fff002031d2 = 0x0;
    *(uint8_t*)0x7fff002031d1 = 0x0;
    *(uint128_t*)0x7fff002031d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002031ef = 0x0;
    *(uint8_t*)0x7fff002031ee = 0x0;
    *(uint8_t*)0x7fff002031ed = 0x0;
    *(uint8_t*)0x7fff002031ec = 0x0;
    *(uint8_t*)0x7fff002031eb = 0x0;
    *(uint8_t*)0x7fff002031ea = 0x0;
    *(uint8_t*)0x7fff002031e9 = 0x0;
    *(uint8_t*)0x7fff002031e8 = 0x0;
    *(uint8_t*)0x7fff002031e7 = 0x0;
    *(uint8_t*)0x7fff002031e6 = 0x0;
    *(uint8_t*)0x7fff002031e5 = 0x0;
    *(uint8_t*)0x7fff002031e4 = 0x0;
    *(uint8_t*)0x7fff002031e3 = 0x0;
    *(uint8_t*)0x7fff002031e2 = 0x0;
    *(uint8_t*)0x7fff002031e1 = 0x0;
    *(uint128_t*)0x7fff002031e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002031ff = 0x0;
    *(uint8_t*)0x7fff002031fe = 0x0;
    *(uint8_t*)0x7fff002031fd = 0x0;
    *(uint8_t*)0x7fff002031fc = 0x0;
    *(uint8_t*)0x7fff002031fb = 0x0;
    *(uint8_t*)0x7fff002031fa = 0x0;
    *(uint8_t*)0x7fff002031f9 = 0x0;
    *(uint8_t*)0x7fff002031f8 = 0x0;
    *(uint8_t*)0x7fff002031f7 = 0x0;
    *(uint8_t*)0x7fff002031f6 = 0x0;
    *(uint8_t*)0x7fff002031f5 = 0x0;
    *(uint8_t*)0x7fff002031f4 = 0x0;
    *(uint8_t*)0x7fff002031f3 = 0x0;
    *(uint8_t*)0x7fff002031f2 = 0x0;
    *(uint8_t*)0x7fff002031f1 = 0x0;
    *(uint128_t*)0x7fff002031f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020320f = 0x0;
    *(uint8_t*)0x7fff0020320e = 0x0;
    *(uint8_t*)0x7fff0020320d = 0x0;
    *(uint8_t*)0x7fff0020320c = 0x0;
    *(uint8_t*)0x7fff0020320b = 0x0;
    *(uint8_t*)0x7fff0020320a = 0x0;
    *(uint8_t*)0x7fff00203209 = 0x0;
    *(uint8_t*)0x7fff00203208 = 0x0;
    *(uint8_t*)0x7fff00203207 = 0x0;
    *(uint8_t*)0x7fff00203206 = 0x0;
    *(uint8_t*)0x7fff00203205 = 0x0;
    *(uint8_t*)0x7fff00203204 = 0x0;
    *(uint8_t*)0x7fff00203203 = 0x0;
    *(uint8_t*)0x7fff00203202 = 0x0;
    *(uint8_t*)0x7fff00203201 = 0x0;
    *(uint128_t*)0x7fff00203200 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020321f = 0x0;
    *(uint8_t*)0x7fff0020321e = 0x0;
    *(uint8_t*)0x7fff0020321d = 0x0;
    *(uint8_t*)0x7fff0020321c = 0x0;
    *(uint8_t*)0x7fff0020321b = 0x0;
    *(uint8_t*)0x7fff0020321a = 0x0;
    *(uint8_t*)0x7fff00203219 = 0x0;
    *(uint8_t*)0x7fff00203218 = 0x0;
    *(uint8_t*)0x7fff00203217 = 0x0;
    *(uint8_t*)0x7fff00203216 = 0x0;
    *(uint8_t*)0x7fff00203215 = 0x0;
    *(uint8_t*)0x7fff00203214 = 0x0;
    *(uint8_t*)0x7fff00203213 = 0x0;
    *(uint8_t*)0x7fff00203212 = 0x0;
    *(uint8_t*)0x7fff00203211 = 0x0;
    *(uint128_t*)0x7fff00203210 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020322f = 0x0;
    *(uint8_t*)0x7fff0020322e = 0x0;
    *(uint8_t*)0x7fff0020322d = 0x0;
    *(uint8_t*)0x7fff0020322c = 0x0;
    *(uint8_t*)0x7fff0020322b = 0x0;
    *(uint8_t*)0x7fff0020322a = 0x0;
    *(uint8_t*)0x7fff00203229 = 0x0;
    *(uint8_t*)0x7fff00203228 = 0x0;
    *(uint8_t*)0x7fff00203227 = 0x0;
    *(uint8_t*)0x7fff00203226 = 0x0;
    *(uint8_t*)0x7fff00203225 = 0x0;
    *(uint8_t*)0x7fff00203224 = 0x0;
    *(uint8_t*)0x7fff00203223 = 0x0;
    *(uint8_t*)0x7fff00203222 = 0x0;
    *(uint8_t*)0x7fff00203221 = 0x0;
    *(uint128_t*)0x7fff00203220 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020323f = 0x0;
    *(uint8_t*)0x7fff0020323e = 0x0;
    *(uint8_t*)0x7fff0020323d = 0x0;
    *(uint8_t*)0x7fff0020323c = 0x0;
    *(uint8_t*)0x7fff0020323b = 0x0;
    *(uint8_t*)0x7fff0020323a = 0x0;
    *(uint8_t*)0x7fff00203239 = 0x0;
    *(uint8_t*)0x7fff00203238 = 0x0;
    *(uint8_t*)0x7fff00203237 = 0x0;
    *(uint8_t*)0x7fff00203236 = 0x0;
    *(uint8_t*)0x7fff00203235 = 0x0;
    *(uint8_t*)0x7fff00203234 = 0x0;
    *(uint8_t*)0x7fff00203233 = 0x0;
    *(uint8_t*)0x7fff00203232 = 0x0;
    *(uint8_t*)0x7fff00203231 = 0x0;
    *(uint128_t*)0x7fff00203230 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t548;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020324f = 0x0;
    *(uint8_t*)0x7fff0020324e = 0x0;
    *(uint8_t*)0x7fff0020324d = 0x0;
    *(uint8_t*)0x7fff0020324c = 0x0;
    *(uint8_t*)0x7fff0020324b = 0x0;
    *(uint8_t*)0x7fff0020324a = 0x0;
    *(uint8_t*)0x7fff00203249 = 0x0;
    *(uint8_t*)0x7fff00203248 = 0x0;
    *(uint8_t*)0x7fff00203247 = 0x0;
    *(uint8_t*)0x7fff00203246 = 0x0;
    *(uint8_t*)0x7fff00203245 = 0x0;
    *(uint8_t*)0x7fff00203244 = 0x0;
    *(uint8_t*)0x7fff00203243 = 0x0;
    *(uint8_t*)0x7fff00203242 = 0x0;
    *(uint8_t*)0x7fff00203241 = 0x0;
    *(uint128_t*)0x7fff00203240 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020325f = 0x0;
    *(uint8_t*)0x7fff0020325e = 0x0;
    *(uint8_t*)0x7fff0020325d = 0x0;
    *(uint8_t*)0x7fff0020325c = 0x0;
    *(uint8_t*)0x7fff0020325b = 0x0;
    *(uint8_t*)0x7fff0020325a = 0x0;
    *(uint8_t*)0x7fff00203259 = 0x0;
    *(uint8_t*)0x7fff00203258 = 0x0;
    *(uint8_t*)0x7fff00203257 = 0x0;
    *(uint8_t*)0x7fff00203256 = 0x0;
    *(uint8_t*)0x7fff00203255 = 0x0;
    *(uint8_t*)0x7fff00203254 = 0x0;
    *(uint8_t*)0x7fff00203253 = 0x0;
    *(uint8_t*)0x7fff00203252 = 0x0;
    *(uint8_t*)0x7fff00203251 = 0x0;
    *(uint128_t*)0x7fff00203250 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020326f = 0x0;
    *(uint8_t*)0x7fff0020326e = 0x0;
    *(uint8_t*)0x7fff0020326d = 0x0;
    *(uint8_t*)0x7fff0020326c = 0x0;
    *(uint8_t*)0x7fff0020326b = 0x0;
    *(uint8_t*)0x7fff0020326a = 0x0;
    *(uint8_t*)0x7fff00203269 = 0x0;
    *(uint8_t*)0x7fff00203268 = 0x0;
    *(uint8_t*)0x7fff00203267 = 0x0;
    *(uint8_t*)0x7fff00203266 = 0x0;
    *(uint8_t*)0x7fff00203265 = 0x0;
    *(uint8_t*)0x7fff00203264 = 0x0;
    *(uint8_t*)0x7fff00203263 = 0x0;
    *(uint8_t*)0x7fff00203262 = 0x0;
    *(uint8_t*)0x7fff00203261 = 0x0;
    *(uint128_t*)0x7fff00203260 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020327f = 0x0;
    *(uint8_t*)0x7fff0020327e = 0x0;
    *(uint8_t*)0x7fff0020327d = 0x0;
    *(uint8_t*)0x7fff0020327c = 0x0;
    *(uint8_t*)0x7fff0020327b = 0x0;
    *(uint8_t*)0x7fff0020327a = 0x0;
    *(uint8_t*)0x7fff00203279 = 0x0;
    *(uint8_t*)0x7fff00203278 = 0x0;
    *(uint8_t*)0x7fff00203277 = 0x0;
    *(uint8_t*)0x7fff00203276 = 0x0;
    *(uint8_t*)0x7fff00203275 = 0x0;
    *(uint8_t*)0x7fff00203274 = 0x0;
    *(uint8_t*)0x7fff00203273 = 0x0;
    *(uint8_t*)0x7fff00203272 = 0x0;
    *(uint8_t*)0x7fff00203271 = 0x0;
    *(uint128_t*)0x7fff00203270 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020328f = 0x0;
    *(uint8_t*)0x7fff0020328e = 0x0;
    *(uint8_t*)0x7fff0020328d = 0x0;
    *(uint8_t*)0x7fff0020328c = 0x0;
    *(uint8_t*)0x7fff0020328b = 0x0;
    *(uint8_t*)0x7fff0020328a = 0x0;
    *(uint8_t*)0x7fff00203289 = 0x0;
    *(uint8_t*)0x7fff00203288 = 0x0;
    *(uint8_t*)0x7fff00203287 = 0x0;
    *(uint8_t*)0x7fff00203286 = 0x0;
    *(uint8_t*)0x7fff00203285 = 0x0;
    *(uint8_t*)0x7fff00203284 = 0x0;
    *(uint8_t*)0x7fff00203283 = 0x0;
    *(uint8_t*)0x7fff00203282 = 0x0;
    *(uint8_t*)0x7fff00203281 = 0x0;
    *(uint128_t*)0x7fff00203280 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020329f = 0x0;
    *(uint8_t*)0x7fff0020329e = 0x0;
    *(uint8_t*)0x7fff0020329d = 0x0;
    *(uint8_t*)0x7fff0020329c = 0x0;
    *(uint8_t*)0x7fff0020329b = 0x0;
    *(uint8_t*)0x7fff0020329a = 0x0;
    *(uint8_t*)0x7fff00203299 = 0x0;
    *(uint8_t*)0x7fff00203298 = 0x0;
    *(uint8_t*)0x7fff00203297 = 0x0;
    *(uint8_t*)0x7fff00203296 = 0x0;
    *(uint8_t*)0x7fff00203295 = 0x0;
    *(uint8_t*)0x7fff00203294 = 0x0;
    *(uint8_t*)0x7fff00203293 = 0x0;
    *(uint8_t*)0x7fff00203292 = 0x0;
    *(uint8_t*)0x7fff00203291 = 0x0;
    *(uint128_t*)0x7fff00203290 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002032af = 0x0;
    *(uint8_t*)0x7fff002032ae = 0x0;
    *(uint8_t*)0x7fff002032ad = 0x0;
    *(uint8_t*)0x7fff002032ac = 0x0;
    *(uint8_t*)0x7fff002032ab = 0x0;
    *(uint8_t*)0x7fff002032aa = 0x0;
    *(uint8_t*)0x7fff002032a9 = 0x0;
    *(uint8_t*)0x7fff002032a8 = 0x0;
    *(uint8_t*)0x7fff002032a7 = 0x0;
    *(uint8_t*)0x7fff002032a6 = 0x0;
    *(uint8_t*)0x7fff002032a5 = 0x0;
    *(uint8_t*)0x7fff002032a4 = 0x0;
    *(uint8_t*)0x7fff002032a3 = 0x0;
    *(uint8_t*)0x7fff002032a2 = 0x0;
    *(uint8_t*)0x7fff002032a1 = 0x0;
    *(uint128_t*)0x7fff002032a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002032bf = 0x0;
    *(uint8_t*)0x7fff002032be = 0x0;
    *(uint8_t*)0x7fff002032bd = 0x0;
    *(uint8_t*)0x7fff002032bc = 0x0;
    *(uint8_t*)0x7fff002032bb = 0x0;
    *(uint8_t*)0x7fff002032ba = 0x0;
    *(uint8_t*)0x7fff002032b9 = 0x0;
    *(uint8_t*)0x7fff002032b8 = 0x0;
    *(uint8_t*)0x7fff002032b7 = 0x0;
    *(uint8_t*)0x7fff002032b6 = 0x0;
    *(uint8_t*)0x7fff002032b5 = 0x0;
    *(uint8_t*)0x7fff002032b4 = 0x0;
    *(uint8_t*)0x7fff002032b3 = 0x0;
    *(uint8_t*)0x7fff002032b2 = 0x0;
    *(uint8_t*)0x7fff002032b1 = 0x0;
    *(uint128_t*)0x7fff002032b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002032cf = 0x0;
    *(uint8_t*)0x7fff002032ce = 0x0;
    *(uint8_t*)0x7fff002032cd = 0x0;
    *(uint8_t*)0x7fff002032cc = 0x0;
    *(uint8_t*)0x7fff002032cb = 0x0;
    *(uint8_t*)0x7fff002032ca = 0x0;
    *(uint8_t*)0x7fff002032c9 = 0x0;
    *(uint8_t*)0x7fff002032c8 = 0x0;
    *(uint8_t*)0x7fff002032c7 = 0x0;
    *(uint8_t*)0x7fff002032c6 = 0x0;
    *(uint8_t*)0x7fff002032c5 = 0x0;
    *(uint8_t*)0x7fff002032c4 = 0x0;
    *(uint8_t*)0x7fff002032c3 = 0x0;
    *(uint8_t*)0x7fff002032c2 = 0x0;
    *(uint8_t*)0x7fff002032c1 = 0x0;
    *(uint128_t*)0x7fff002032c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002032df = 0x0;
    *(uint8_t*)0x7fff002032de = 0x0;
    *(uint8_t*)0x7fff002032dd = 0x0;
    *(uint8_t*)0x7fff002032dc = 0x0;
    *(uint8_t*)0x7fff002032db = 0x0;
    *(uint8_t*)0x7fff002032da = 0x0;
    *(uint8_t*)0x7fff002032d9 = 0x0;
    *(uint8_t*)0x7fff002032d8 = 0x0;
    *(uint8_t*)0x7fff002032d7 = 0x0;
    *(uint8_t*)0x7fff002032d6 = 0x0;
    *(uint8_t*)0x7fff002032d5 = 0x0;
    *(uint8_t*)0x7fff002032d4 = 0x0;
    *(uint8_t*)0x7fff002032d3 = 0x0;
    *(uint8_t*)0x7fff002032d2 = 0x0;
    *(uint8_t*)0x7fff002032d1 = 0x0;
    *(uint128_t*)0x7fff002032d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002032ef = 0x0;
    *(uint8_t*)0x7fff002032ee = 0x0;
    *(uint8_t*)0x7fff002032ed = 0x0;
    *(uint8_t*)0x7fff002032ec = 0x0;
    *(uint8_t*)0x7fff002032eb = 0x0;
    *(uint8_t*)0x7fff002032ea = 0x0;
    *(uint8_t*)0x7fff002032e9 = 0x0;
    *(uint8_t*)0x7fff002032e8 = 0x0;
    *(uint8_t*)0x7fff002032e7 = 0x0;
    *(uint8_t*)0x7fff002032e6 = 0x0;
    *(uint8_t*)0x7fff002032e5 = 0x0;
    *(uint8_t*)0x7fff002032e4 = 0x0;
    *(uint8_t*)0x7fff002032e3 = 0x0;
    *(uint8_t*)0x7fff002032e2 = 0x0;
    *(uint8_t*)0x7fff002032e1 = 0x0;
    *(uint128_t*)0x7fff002032e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002032ff = 0x0;
    *(uint8_t*)0x7fff002032fe = 0x0;
    *(uint8_t*)0x7fff002032fd = 0x0;
    *(uint8_t*)0x7fff002032fc = 0x0;
    *(uint8_t*)0x7fff002032fb = 0x0;
    *(uint8_t*)0x7fff002032fa = 0x0;
    *(uint8_t*)0x7fff002032f9 = 0x0;
    *(uint8_t*)0x7fff002032f8 = 0x0;
    *(uint8_t*)0x7fff002032f7 = 0x0;
    *(uint8_t*)0x7fff002032f6 = 0x0;
    *(uint8_t*)0x7fff002032f5 = 0x0;
    *(uint8_t*)0x7fff002032f4 = 0x0;
    *(uint8_t*)0x7fff002032f3 = 0x0;
    *(uint8_t*)0x7fff002032f2 = 0x0;
    *(uint8_t*)0x7fff002032f1 = 0x0;
    *(uint128_t*)0x7fff002032f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020330f = 0x0;
    *(uint8_t*)0x7fff0020330e = 0x0;
    *(uint8_t*)0x7fff0020330d = 0x0;
    *(uint8_t*)0x7fff0020330c = 0x0;
    *(uint8_t*)0x7fff0020330b = 0x0;
    *(uint8_t*)0x7fff0020330a = 0x0;
    *(uint8_t*)0x7fff00203309 = 0x0;
    *(uint8_t*)0x7fff00203308 = 0x0;
    *(uint8_t*)0x7fff00203307 = 0x0;
    *(uint8_t*)0x7fff00203306 = 0x0;
    *(uint8_t*)0x7fff00203305 = 0x0;
    *(uint8_t*)0x7fff00203304 = 0x0;
    *(uint8_t*)0x7fff00203303 = 0x0;
    *(uint8_t*)0x7fff00203302 = 0x0;
    *(uint8_t*)0x7fff00203301 = 0x0;
    *(uint128_t*)0x7fff00203300 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020331f = 0x0;
    *(uint8_t*)0x7fff0020331e = 0x0;
    *(uint8_t*)0x7fff0020331d = 0x0;
    *(uint8_t*)0x7fff0020331c = 0x0;
    *(uint8_t*)0x7fff0020331b = 0x0;
    *(uint8_t*)0x7fff0020331a = 0x0;
    *(uint8_t*)0x7fff00203319 = 0x0;
    *(uint8_t*)0x7fff00203318 = 0x0;
    *(uint8_t*)0x7fff00203317 = 0x0;
    *(uint8_t*)0x7fff00203316 = 0x0;
    *(uint8_t*)0x7fff00203315 = 0x0;
    *(uint8_t*)0x7fff00203314 = 0x0;
    *(uint8_t*)0x7fff00203313 = 0x0;
    *(uint8_t*)0x7fff00203312 = 0x0;
    *(uint8_t*)0x7fff00203311 = 0x0;
    *(uint128_t*)0x7fff00203310 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020332f = 0x0;
    *(uint8_t*)0x7fff0020332e = 0x0;
    *(uint8_t*)0x7fff0020332d = 0x0;
    *(uint8_t*)0x7fff0020332c = 0x0;
    *(uint8_t*)0x7fff0020332b = 0x0;
    *(uint8_t*)0x7fff0020332a = 0x0;
    *(uint8_t*)0x7fff00203329 = 0x0;
    *(uint8_t*)0x7fff00203328 = 0x0;
    *(uint8_t*)0x7fff00203327 = 0x0;
    *(uint8_t*)0x7fff00203326 = 0x0;
    *(uint8_t*)0x7fff00203325 = 0x0;
    *(uint8_t*)0x7fff00203324 = 0x0;
    *(uint8_t*)0x7fff00203323 = 0x0;
    *(uint8_t*)0x7fff00203322 = 0x0;
    *(uint8_t*)0x7fff00203321 = 0x0;
    *(uint128_t*)0x7fff00203320 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020333f = 0x0;
    *(uint8_t*)0x7fff0020333e = 0x0;
    *(uint8_t*)0x7fff0020333d = 0x0;
    *(uint8_t*)0x7fff0020333c = 0x0;
    *(uint8_t*)0x7fff0020333b = 0x0;
    *(uint8_t*)0x7fff0020333a = 0x0;
    *(uint8_t*)0x7fff00203339 = 0x0;
    *(uint8_t*)0x7fff00203338 = 0x0;
    *(uint8_t*)0x7fff00203337 = 0x0;
    *(uint8_t*)0x7fff00203336 = 0x0;
    *(uint8_t*)0x7fff00203335 = 0x0;
    *(uint8_t*)0x7fff00203334 = 0x0;
    *(uint8_t*)0x7fff00203333 = 0x0;
    *(uint8_t*)0x7fff00203332 = 0x0;
    *(uint8_t*)0x7fff00203331 = 0x0;
    *(uint128_t*)0x7fff00203330 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t552;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020334f = 0x0;
    *(uint8_t*)0x7fff0020334e = 0x0;
    *(uint8_t*)0x7fff0020334d = 0x0;
    *(uint8_t*)0x7fff0020334c = 0x0;
    *(uint8_t*)0x7fff0020334b = 0x0;
    *(uint8_t*)0x7fff0020334a = 0x0;
    *(uint8_t*)0x7fff00203349 = 0x0;
    *(uint8_t*)0x7fff00203348 = 0x0;
    *(uint8_t*)0x7fff00203347 = 0x0;
    *(uint8_t*)0x7fff00203346 = 0x0;
    *(uint8_t*)0x7fff00203345 = 0x0;
    *(uint8_t*)0x7fff00203344 = 0x0;
    *(uint8_t*)0x7fff00203343 = 0x0;
    *(uint8_t*)0x7fff00203342 = 0x0;
    *(uint8_t*)0x7fff00203341 = 0x0;
    *(uint128_t*)0x7fff00203340 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020335f = 0x0;
    *(uint8_t*)0x7fff0020335e = 0x0;
    *(uint8_t*)0x7fff0020335d = 0x0;
    *(uint8_t*)0x7fff0020335c = 0x0;
    *(uint8_t*)0x7fff0020335b = 0x0;
    *(uint8_t*)0x7fff0020335a = 0x0;
    *(uint8_t*)0x7fff00203359 = 0x0;
    *(uint8_t*)0x7fff00203358 = 0x0;
    *(uint8_t*)0x7fff00203357 = 0x0;
    *(uint8_t*)0x7fff00203356 = 0x0;
    *(uint8_t*)0x7fff00203355 = 0x0;
    *(uint8_t*)0x7fff00203354 = 0x0;
    *(uint8_t*)0x7fff00203353 = 0x0;
    *(uint8_t*)0x7fff00203352 = 0x0;
    *(uint8_t*)0x7fff00203351 = 0x0;
    *(uint128_t*)0x7fff00203350 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020336f = 0x0;
    *(uint8_t*)0x7fff0020336e = 0x0;
    *(uint8_t*)0x7fff0020336d = 0x0;
    *(uint8_t*)0x7fff0020336c = 0x0;
    *(uint8_t*)0x7fff0020336b = 0x0;
    *(uint8_t*)0x7fff0020336a = 0x0;
    *(uint8_t*)0x7fff00203369 = 0x0;
    *(uint8_t*)0x7fff00203368 = 0x0;
    *(uint8_t*)0x7fff00203367 = 0x0;
    *(uint8_t*)0x7fff00203366 = 0x0;
    *(uint8_t*)0x7fff00203365 = 0x0;
    *(uint8_t*)0x7fff00203364 = 0x0;
    *(uint8_t*)0x7fff00203363 = 0x0;
    *(uint8_t*)0x7fff00203362 = 0x0;
    *(uint8_t*)0x7fff00203361 = 0x0;
    *(uint128_t*)0x7fff00203360 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020337f = 0x0;
    *(uint8_t*)0x7fff0020337e = 0x0;
    *(uint8_t*)0x7fff0020337d = 0x0;
    *(uint8_t*)0x7fff0020337c = 0x0;
    *(uint8_t*)0x7fff0020337b = 0x0;
    *(uint8_t*)0x7fff0020337a = 0x0;
    *(uint8_t*)0x7fff00203379 = 0x0;
    *(uint8_t*)0x7fff00203378 = 0x0;
    *(uint8_t*)0x7fff00203377 = 0x0;
    *(uint8_t*)0x7fff00203376 = 0x0;
    *(uint8_t*)0x7fff00203375 = 0x0;
    *(uint8_t*)0x7fff00203374 = 0x0;
    *(uint8_t*)0x7fff00203373 = 0x0;
    *(uint8_t*)0x7fff00203372 = 0x0;
    *(uint8_t*)0x7fff00203371 = 0x0;
    *(uint128_t*)0x7fff00203370 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020338f = 0x0;
    *(uint8_t*)0x7fff0020338e = 0x0;
    *(uint8_t*)0x7fff0020338d = 0x0;
    *(uint8_t*)0x7fff0020338c = 0x0;
    *(uint8_t*)0x7fff0020338b = 0x0;
    *(uint8_t*)0x7fff0020338a = 0x0;
    *(uint8_t*)0x7fff00203389 = 0x0;
    *(uint8_t*)0x7fff00203388 = 0x0;
    *(uint8_t*)0x7fff00203387 = 0x0;
    *(uint8_t*)0x7fff00203386 = 0x0;
    *(uint8_t*)0x7fff00203385 = 0x0;
    *(uint8_t*)0x7fff00203384 = 0x0;
    *(uint8_t*)0x7fff00203383 = 0x0;
    *(uint8_t*)0x7fff00203382 = 0x0;
    *(uint8_t*)0x7fff00203381 = 0x0;
    *(uint128_t*)0x7fff00203380 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020339f = 0x0;
    *(uint8_t*)0x7fff0020339e = 0x0;
    *(uint8_t*)0x7fff0020339d = 0x0;
    *(uint8_t*)0x7fff0020339c = 0x0;
    *(uint8_t*)0x7fff0020339b = 0x0;
    *(uint8_t*)0x7fff0020339a = 0x0;
    *(uint8_t*)0x7fff00203399 = 0x0;
    *(uint8_t*)0x7fff00203398 = 0x0;
    *(uint8_t*)0x7fff00203397 = 0x0;
    *(uint8_t*)0x7fff00203396 = 0x0;
    *(uint8_t*)0x7fff00203395 = 0x0;
    *(uint8_t*)0x7fff00203394 = 0x0;
    *(uint8_t*)0x7fff00203393 = 0x0;
    *(uint8_t*)0x7fff00203392 = 0x0;
    *(uint8_t*)0x7fff00203391 = 0x0;
    *(uint128_t*)0x7fff00203390 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002033af = 0x0;
    *(uint8_t*)0x7fff002033ae = 0x0;
    *(uint8_t*)0x7fff002033ad = 0x0;
    *(uint8_t*)0x7fff002033ac = 0x0;
    *(uint8_t*)0x7fff002033ab = 0x0;
    *(uint8_t*)0x7fff002033aa = 0x0;
    *(uint8_t*)0x7fff002033a9 = 0x0;
    *(uint8_t*)0x7fff002033a8 = 0x0;
    *(uint8_t*)0x7fff002033a7 = 0x0;
    *(uint8_t*)0x7fff002033a6 = 0x0;
    *(uint8_t*)0x7fff002033a5 = 0x0;
    *(uint8_t*)0x7fff002033a4 = 0x0;
    *(uint8_t*)0x7fff002033a3 = 0x0;
    *(uint8_t*)0x7fff002033a2 = 0x0;
    *(uint8_t*)0x7fff002033a1 = 0x0;
    *(uint128_t*)0x7fff002033a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002033bf = 0x0;
    *(uint8_t*)0x7fff002033be = 0x0;
    *(uint8_t*)0x7fff002033bd = 0x0;
    *(uint8_t*)0x7fff002033bc = 0x0;
    *(uint8_t*)0x7fff002033bb = 0x0;
    *(uint8_t*)0x7fff002033ba = 0x0;
    *(uint8_t*)0x7fff002033b9 = 0x0;
    *(uint8_t*)0x7fff002033b8 = 0x0;
    *(uint8_t*)0x7fff002033b7 = 0x0;
    *(uint8_t*)0x7fff002033b6 = 0x0;
    *(uint8_t*)0x7fff002033b5 = 0x0;
    *(uint8_t*)0x7fff002033b4 = 0x0;
    *(uint8_t*)0x7fff002033b3 = 0x0;
    *(uint8_t*)0x7fff002033b2 = 0x0;
    *(uint8_t*)0x7fff002033b1 = 0x0;
    *(uint128_t*)0x7fff002033b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t554;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002033cf = 0x0;
    *(uint8_t*)0x7fff002033ce = 0x0;
    *(uint8_t*)0x7fff002033cd = 0x0;
    *(uint8_t*)0x7fff002033cc = 0x0;
    *(uint8_t*)0x7fff002033cb = 0x0;
    *(uint8_t*)0x7fff002033ca = 0x0;
    *(uint8_t*)0x7fff002033c9 = 0x0;
    *(uint8_t*)0x7fff002033c8 = 0x0;
    *(uint8_t*)0x7fff002033c7 = 0x0;
    *(uint8_t*)0x7fff002033c6 = 0x0;
    *(uint8_t*)0x7fff002033c5 = 0x0;
    *(uint8_t*)0x7fff002033c4 = 0x0;
    *(uint8_t*)0x7fff002033c3 = 0x0;
    *(uint8_t*)0x7fff002033c2 = 0x0;
    *(uint8_t*)0x7fff002033c1 = 0x0;
    *(uint128_t*)0x7fff002033c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002033df = 0x0;
    *(uint8_t*)0x7fff002033de = 0x0;
    *(uint8_t*)0x7fff002033dd = 0x0;
    *(uint8_t*)0x7fff002033dc = 0x0;
    *(uint8_t*)0x7fff002033db = 0x0;
    *(uint8_t*)0x7fff002033da = 0x0;
    *(uint8_t*)0x7fff002033d9 = 0x0;
    *(uint8_t*)0x7fff002033d8 = 0x0;
    *(uint8_t*)0x7fff002033d7 = 0x0;
    *(uint8_t*)0x7fff002033d6 = 0x0;
    *(uint8_t*)0x7fff002033d5 = 0x0;
    *(uint8_t*)0x7fff002033d4 = 0x0;
    *(uint8_t*)0x7fff002033d3 = 0x0;
    *(uint8_t*)0x7fff002033d2 = 0x0;
    *(uint8_t*)0x7fff002033d1 = 0x0;
    *(uint128_t*)0x7fff002033d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002033ef = 0x0;
    *(uint8_t*)0x7fff002033ee = 0x0;
    *(uint8_t*)0x7fff002033ed = 0x0;
    *(uint8_t*)0x7fff002033ec = 0x0;
    *(uint8_t*)0x7fff002033eb = 0x0;
    *(uint8_t*)0x7fff002033ea = 0x0;
    *(uint8_t*)0x7fff002033e9 = 0x0;
    *(uint8_t*)0x7fff002033e8 = 0x0;
    *(uint8_t*)0x7fff002033e7 = 0x0;
    *(uint8_t*)0x7fff002033e6 = 0x0;
    *(uint8_t*)0x7fff002033e5 = 0x0;
    *(uint8_t*)0x7fff002033e4 = 0x0;
    *(uint8_t*)0x7fff002033e3 = 0x0;
    *(uint8_t*)0x7fff002033e2 = 0x0;
    *(uint8_t*)0x7fff002033e1 = 0x0;
    *(uint128_t*)0x7fff002033e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002033ff = 0x0;
    *(uint8_t*)0x7fff002033fe = 0x0;
    *(uint8_t*)0x7fff002033fd = 0x0;
    *(uint8_t*)0x7fff002033fc = 0x0;
    *(uint8_t*)0x7fff002033fb = 0x0;
    *(uint8_t*)0x7fff002033fa = 0x0;
    *(uint8_t*)0x7fff002033f9 = 0x0;
    *(uint8_t*)0x7fff002033f8 = 0x0;
    *(uint8_t*)0x7fff002033f7 = 0x0;
    *(uint8_t*)0x7fff002033f6 = 0x0;
    *(uint8_t*)0x7fff002033f5 = 0x0;
    *(uint8_t*)0x7fff002033f4 = 0x0;
    *(uint8_t*)0x7fff002033f3 = 0x0;
    *(uint8_t*)0x7fff002033f2 = 0x0;
    *(uint8_t*)0x7fff002033f1 = 0x0;
    *(uint128_t*)0x7fff002033f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020340f = 0x0;
    *(uint8_t*)0x7fff0020340e = 0x0;
    *(uint8_t*)0x7fff0020340d = 0x0;
    *(uint8_t*)0x7fff0020340c = 0x0;
    *(uint8_t*)0x7fff0020340b = 0x0;
    *(uint8_t*)0x7fff0020340a = 0x0;
    *(uint8_t*)0x7fff00203409 = 0x0;
    *(uint8_t*)0x7fff00203408 = 0x0;
    *(uint8_t*)0x7fff00203407 = 0x0;
    *(uint8_t*)0x7fff00203406 = 0x0;
    *(uint8_t*)0x7fff00203405 = 0x0;
    *(uint8_t*)0x7fff00203404 = 0x0;
    *(uint8_t*)0x7fff00203403 = 0x0;
    *(uint8_t*)0x7fff00203402 = 0x0;
    *(uint8_t*)0x7fff00203401 = 0x0;
    *(uint128_t*)0x7fff00203400 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020341f = 0x0;
    *(uint8_t*)0x7fff0020341e = 0x0;
    *(uint8_t*)0x7fff0020341d = 0x0;
    *(uint8_t*)0x7fff0020341c = 0x0;
    *(uint8_t*)0x7fff0020341b = 0x0;
    *(uint8_t*)0x7fff0020341a = 0x0;
    *(uint8_t*)0x7fff00203419 = 0x0;
    *(uint8_t*)0x7fff00203418 = 0x0;
    *(uint8_t*)0x7fff00203417 = 0x0;
    *(uint8_t*)0x7fff00203416 = 0x0;
    *(uint8_t*)0x7fff00203415 = 0x0;
    *(uint8_t*)0x7fff00203414 = 0x0;
    *(uint8_t*)0x7fff00203413 = 0x0;
    *(uint8_t*)0x7fff00203412 = 0x0;
    *(uint8_t*)0x7fff00203411 = 0x0;
    *(uint128_t*)0x7fff00203410 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020342f = 0x0;
    *(uint8_t*)0x7fff0020342e = 0x0;
    *(uint8_t*)0x7fff0020342d = 0x0;
    *(uint8_t*)0x7fff0020342c = 0x0;
    *(uint8_t*)0x7fff0020342b = 0x0;
    *(uint8_t*)0x7fff0020342a = 0x0;
    *(uint8_t*)0x7fff00203429 = 0x0;
    *(uint8_t*)0x7fff00203428 = 0x0;
    *(uint8_t*)0x7fff00203427 = 0x0;
    *(uint8_t*)0x7fff00203426 = 0x0;
    *(uint8_t*)0x7fff00203425 = 0x0;
    *(uint8_t*)0x7fff00203424 = 0x0;
    *(uint8_t*)0x7fff00203423 = 0x0;
    *(uint8_t*)0x7fff00203422 = 0x0;
    *(uint8_t*)0x7fff00203421 = 0x0;
    *(uint128_t*)0x7fff00203420 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020343f = 0x0;
    *(uint8_t*)0x7fff0020343e = 0x0;
    *(uint8_t*)0x7fff0020343d = 0x0;
    *(uint8_t*)0x7fff0020343c = 0x0;
    *(uint8_t*)0x7fff0020343b = 0x0;
    *(uint8_t*)0x7fff0020343a = 0x0;
    *(uint8_t*)0x7fff00203439 = 0x0;
    *(uint8_t*)0x7fff00203438 = 0x0;
    *(uint8_t*)0x7fff00203437 = 0x0;
    *(uint8_t*)0x7fff00203436 = 0x0;
    *(uint8_t*)0x7fff00203435 = 0x0;
    *(uint8_t*)0x7fff00203434 = 0x0;
    *(uint8_t*)0x7fff00203433 = 0x0;
    *(uint8_t*)0x7fff00203432 = 0x0;
    *(uint8_t*)0x7fff00203431 = 0x0;
    *(uint128_t*)0x7fff00203430 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t556;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020344f = 0x0;
    *(uint8_t*)0x7fff0020344e = 0x0;
    *(uint8_t*)0x7fff0020344d = 0x0;
    *(uint8_t*)0x7fff0020344c = 0x0;
    *(uint8_t*)0x7fff0020344b = 0x0;
    *(uint8_t*)0x7fff0020344a = 0x0;
    *(uint8_t*)0x7fff00203449 = 0x0;
    *(uint8_t*)0x7fff00203448 = 0x0;
    *(uint8_t*)0x7fff00203447 = 0x0;
    *(uint8_t*)0x7fff00203446 = 0x0;
    *(uint8_t*)0x7fff00203445 = 0x0;
    *(uint8_t*)0x7fff00203444 = 0x0;
    *(uint8_t*)0x7fff00203443 = 0x0;
    *(uint8_t*)0x7fff00203442 = 0x0;
    *(uint8_t*)0x7fff00203441 = 0x0;
    *(uint128_t*)0x7fff00203440 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020345f = 0x0;
    *(uint8_t*)0x7fff0020345e = 0x0;
    *(uint8_t*)0x7fff0020345d = 0x0;
    *(uint8_t*)0x7fff0020345c = 0x0;
    *(uint8_t*)0x7fff0020345b = 0x0;
    *(uint8_t*)0x7fff0020345a = 0x0;
    *(uint8_t*)0x7fff00203459 = 0x0;
    *(uint8_t*)0x7fff00203458 = 0x0;
    *(uint8_t*)0x7fff00203457 = 0x0;
    *(uint8_t*)0x7fff00203456 = 0x0;
    *(uint8_t*)0x7fff00203455 = 0x0;
    *(uint8_t*)0x7fff00203454 = 0x0;
    *(uint8_t*)0x7fff00203453 = 0x0;
    *(uint8_t*)0x7fff00203452 = 0x0;
    *(uint8_t*)0x7fff00203451 = 0x0;
    *(uint128_t*)0x7fff00203450 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020346f = 0x0;
    *(uint8_t*)0x7fff0020346e = 0x0;
    *(uint8_t*)0x7fff0020346d = 0x0;
    *(uint8_t*)0x7fff0020346c = 0x0;
    *(uint8_t*)0x7fff0020346b = 0x0;
    *(uint8_t*)0x7fff0020346a = 0x0;
    *(uint8_t*)0x7fff00203469 = 0x0;
    *(uint8_t*)0x7fff00203468 = 0x0;
    *(uint8_t*)0x7fff00203467 = 0x0;
    *(uint8_t*)0x7fff00203466 = 0x0;
    *(uint8_t*)0x7fff00203465 = 0x0;
    *(uint8_t*)0x7fff00203464 = 0x0;
    *(uint8_t*)0x7fff00203463 = 0x0;
    *(uint8_t*)0x7fff00203462 = 0x0;
    *(uint8_t*)0x7fff00203461 = 0x0;
    *(uint128_t*)0x7fff00203460 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020347f = 0x0;
    *(uint8_t*)0x7fff0020347e = 0x0;
    *(uint8_t*)0x7fff0020347d = 0x0;
    *(uint8_t*)0x7fff0020347c = 0x0;
    *(uint8_t*)0x7fff0020347b = 0x0;
    *(uint8_t*)0x7fff0020347a = 0x0;
    *(uint8_t*)0x7fff00203479 = 0x0;
    *(uint8_t*)0x7fff00203478 = 0x0;
    *(uint8_t*)0x7fff00203477 = 0x0;
    *(uint8_t*)0x7fff00203476 = 0x0;
    *(uint8_t*)0x7fff00203475 = 0x0;
    *(uint8_t*)0x7fff00203474 = 0x0;
    *(uint8_t*)0x7fff00203473 = 0x0;
    *(uint8_t*)0x7fff00203472 = 0x0;
    *(uint8_t*)0x7fff00203471 = 0x0;
    *(uint128_t*)0x7fff00203470 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020348f = 0x0;
    *(uint8_t*)0x7fff0020348e = 0x0;
    *(uint8_t*)0x7fff0020348d = 0x0;
    *(uint8_t*)0x7fff0020348c = 0x0;
    *(uint8_t*)0x7fff0020348b = 0x0;
    *(uint8_t*)0x7fff0020348a = 0x0;
    *(uint8_t*)0x7fff00203489 = 0x0;
    *(uint8_t*)0x7fff00203488 = 0x0;
    *(uint8_t*)0x7fff00203487 = 0x0;
    *(uint8_t*)0x7fff00203486 = 0x0;
    *(uint8_t*)0x7fff00203485 = 0x0;
    *(uint8_t*)0x7fff00203484 = 0x0;
    *(uint8_t*)0x7fff00203483 = 0x0;
    *(uint8_t*)0x7fff00203482 = 0x0;
    *(uint8_t*)0x7fff00203481 = 0x0;
    *(uint128_t*)0x7fff00203480 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020349f = 0x0;
    *(uint8_t*)0x7fff0020349e = 0x0;
    *(uint8_t*)0x7fff0020349d = 0x0;
    *(uint8_t*)0x7fff0020349c = 0x0;
    *(uint8_t*)0x7fff0020349b = 0x0;
    *(uint8_t*)0x7fff0020349a = 0x0;
    *(uint8_t*)0x7fff00203499 = 0x0;
    *(uint8_t*)0x7fff00203498 = 0x0;
    *(uint8_t*)0x7fff00203497 = 0x0;
    *(uint8_t*)0x7fff00203496 = 0x0;
    *(uint8_t*)0x7fff00203495 = 0x0;
    *(uint8_t*)0x7fff00203494 = 0x0;
    *(uint8_t*)0x7fff00203493 = 0x0;
    *(uint8_t*)0x7fff00203492 = 0x0;
    *(uint8_t*)0x7fff00203491 = 0x0;
    *(uint128_t*)0x7fff00203490 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002034af = 0x0;
    *(uint8_t*)0x7fff002034ae = 0x0;
    *(uint8_t*)0x7fff002034ad = 0x0;
    *(uint8_t*)0x7fff002034ac = 0x0;
    *(uint8_t*)0x7fff002034ab = 0x0;
    *(uint8_t*)0x7fff002034aa = 0x0;
    *(uint8_t*)0x7fff002034a9 = 0x0;
    *(uint8_t*)0x7fff002034a8 = 0x0;
    *(uint8_t*)0x7fff002034a7 = 0x0;
    *(uint8_t*)0x7fff002034a6 = 0x0;
    *(uint8_t*)0x7fff002034a5 = 0x0;
    *(uint8_t*)0x7fff002034a4 = 0x0;
    *(uint8_t*)0x7fff002034a3 = 0x0;
    *(uint8_t*)0x7fff002034a2 = 0x0;
    *(uint8_t*)0x7fff002034a1 = 0x0;
    *(uint128_t*)0x7fff002034a0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff002034bf = 0x0;
    *(uint8_t*)0x7fff002034be = 0x0;
    *(uint8_t*)0x7fff002034bd = 0x0;
    *(uint8_t*)0x7fff002034bc = 0x0;
    *(uint8_t*)0x7fff002034bb = 0x0;
    *(uint8_t*)0x7fff002034ba = 0x0;
    *(uint8_t*)0x7fff002034b9 = 0x0;
    *(uint8_t*)0x7fff002034b8 = 0x0;
    *(uint8_t*)0x7fff002034b7 = 0x0;
    *(uint8_t*)0x7fff002034b6 = 0x0;
    *(uint8_t*)0x7fff002034b5 = 0x0;
    *(uint8_t*)0x7fff002034b4 = 0x0;
    *(uint8_t*)0x7fff002034b3 = 0x0;
    *(uint8_t*)0x7fff002034b2 = 0x0;
    *(uint8_t*)0x7fff002034b1 = 0x0;
    *(uint128_t*)0x7fff002034b0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t558;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff002034cf = 0x0;
    *(uint8_t*)0x7fff002034ce = 0x0;
    *(uint8_t*)0x7fff002034cd = 0x0;
    *(uint8_t*)0x7fff002034cc = 0x0;
    *(uint8_t*)0x7fff002034cb = 0x0;
    *(uint8_t*)0x7fff002034ca = 0x0;
    *(uint8_t*)0x7fff002034c9 = 0x0;
    *(uint8_t*)0x7fff002034c8 = 0x0;
    *(uint8_t*)0x7fff002034c7 = 0x0;
    *(uint8_t*)0x7fff002034c6 = 0x0;
    *(uint8_t*)0x7fff002034c5 = 0x0;
    *(uint8_t*)0x7fff002034c4 = 0x0;
    *(uint8_t*)0x7fff002034c3 = 0x0;
    *(uint8_t*)0x7fff002034c2 = 0x0;
    *(uint8_t*)0x7fff002034c1 = 0x0;
    *(uint128_t*)0x7fff002034c0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff002034df = 0x0;
    *(uint8_t*)0x7fff002034de = 0x0;
    *(uint8_t*)0x7fff002034dd = 0x0;
    *(uint8_t*)0x7fff002034dc = 0x0;
    *(uint8_t*)0x7fff002034db = 0x0;
    *(uint8_t*)0x7fff002034da = 0x0;
    *(uint8_t*)0x7fff002034d9 = 0x0;
    *(uint8_t*)0x7fff002034d8 = 0x0;
    *(uint8_t*)0x7fff002034d7 = 0x0;
    *(uint8_t*)0x7fff002034d6 = 0x0;
    *(uint8_t*)0x7fff002034d5 = 0x0;
    *(uint8_t*)0x7fff002034d4 = 0x0;
    *(uint8_t*)0x7fff002034d3 = 0x0;
    *(uint8_t*)0x7fff002034d2 = 0x0;
    *(uint8_t*)0x7fff002034d1 = 0x0;
    *(uint128_t*)0x7fff002034d0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff002034ef = 0x0;
    *(uint8_t*)0x7fff002034ee = 0x0;
    *(uint8_t*)0x7fff002034ed = 0x0;
    *(uint8_t*)0x7fff002034ec = 0x0;
    *(uint8_t*)0x7fff002034eb = 0x0;
    *(uint8_t*)0x7fff002034ea = 0x0;
    *(uint8_t*)0x7fff002034e9 = 0x0;
    *(uint8_t*)0x7fff002034e8 = 0x0;
    *(uint8_t*)0x7fff002034e7 = 0x0;
    *(uint8_t*)0x7fff002034e6 = 0x0;
    *(uint8_t*)0x7fff002034e5 = 0x0;
    *(uint8_t*)0x7fff002034e4 = 0x0;
    *(uint8_t*)0x7fff002034e3 = 0x0;
    *(uint8_t*)0x7fff002034e2 = 0x0;
    *(uint8_t*)0x7fff002034e1 = 0x0;
    *(uint128_t*)0x7fff002034e0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff002034ff = 0x0;
    *(uint8_t*)0x7fff002034fe = 0x0;
    *(uint8_t*)0x7fff002034fd = 0x0;
    *(uint8_t*)0x7fff002034fc = 0x0;
    *(uint8_t*)0x7fff002034fb = 0x0;
    *(uint8_t*)0x7fff002034fa = 0x0;
    *(uint8_t*)0x7fff002034f9 = 0x0;
    *(uint8_t*)0x7fff002034f8 = 0x0;
    *(uint8_t*)0x7fff002034f7 = 0x0;
    *(uint8_t*)0x7fff002034f6 = 0x0;
    *(uint8_t*)0x7fff002034f5 = 0x0;
    *(uint8_t*)0x7fff002034f4 = 0x0;
    *(uint8_t*)0x7fff002034f3 = 0x0;
    *(uint8_t*)0x7fff002034f2 = 0x0;
    *(uint8_t*)0x7fff002034f1 = 0x0;
    *(uint128_t*)0x7fff002034f0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020350f = 0x0;
    *(uint8_t*)0x7fff0020350e = 0x0;
    *(uint8_t*)0x7fff0020350d = 0x0;
    *(uint8_t*)0x7fff0020350c = 0x0;
    *(uint8_t*)0x7fff0020350b = 0x0;
    *(uint8_t*)0x7fff0020350a = 0x0;
    *(uint8_t*)0x7fff00203509 = 0x0;
    *(uint8_t*)0x7fff00203508 = 0x0;
    *(uint8_t*)0x7fff00203507 = 0x0;
    *(uint8_t*)0x7fff00203506 = 0x0;
    *(uint8_t*)0x7fff00203505 = 0x0;
    *(uint8_t*)0x7fff00203504 = 0x0;
    *(uint8_t*)0x7fff00203503 = 0x0;
    *(uint8_t*)0x7fff00203502 = 0x0;
    *(uint8_t*)0x7fff00203501 = 0x0;
    *(uint128_t*)0x7fff00203500 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020351f = 0x0;
    *(uint8_t*)0x7fff0020351e = 0x0;
    *(uint8_t*)0x7fff0020351d = 0x0;
    *(uint8_t*)0x7fff0020351c = 0x0;
    *(uint8_t*)0x7fff0020351b = 0x0;
    *(uint8_t*)0x7fff0020351a = 0x0;
    *(uint8_t*)0x7fff00203519 = 0x0;
    *(uint8_t*)0x7fff00203518 = 0x0;
    *(uint8_t*)0x7fff00203517 = 0x0;
    *(uint8_t*)0x7fff00203516 = 0x0;
    *(uint8_t*)0x7fff00203515 = 0x0;
    *(uint8_t*)0x7fff00203514 = 0x0;
    *(uint8_t*)0x7fff00203513 = 0x0;
    *(uint8_t*)0x7fff00203512 = 0x0;
    *(uint8_t*)0x7fff00203511 = 0x0;
    *(uint128_t*)0x7fff00203510 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff0020352f = 0x0;
    *(uint8_t*)0x7fff0020352e = 0x0;
    *(uint8_t*)0x7fff0020352d = 0x0;
    *(uint8_t*)0x7fff0020352c = 0x0;
    *(uint8_t*)0x7fff0020352b = 0x0;
    *(uint8_t*)0x7fff0020352a = 0x0;
    *(uint8_t*)0x7fff00203529 = 0x0;
    *(uint8_t*)0x7fff00203528 = 0x0;
    *(uint8_t*)0x7fff00203527 = 0x0;
    *(uint8_t*)0x7fff00203526 = 0x0;
    *(uint8_t*)0x7fff00203525 = 0x0;
    *(uint8_t*)0x7fff00203524 = 0x0;
    *(uint8_t*)0x7fff00203523 = 0x0;
    *(uint8_t*)0x7fff00203522 = 0x0;
    *(uint8_t*)0x7fff00203521 = 0x0;
    *(uint128_t*)0x7fff00203520 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x7fff0020353f = 0x0;
    *(uint8_t*)0x7fff0020353e = 0x0;
    *(uint8_t*)0x7fff0020353d = 0x0;
    *(uint8_t*)0x7fff0020353c = 0x0;
    *(uint8_t*)0x7fff0020353b = 0x0;
    *(uint8_t*)0x7fff0020353a = 0x0;
    *(uint8_t*)0x7fff00203539 = 0x0;
    *(uint8_t*)0x7fff00203538 = 0x0;
    *(uint8_t*)0x7fff00203537 = 0x0;
    *(uint8_t*)0x7fff00203536 = 0x0;
    *(uint8_t*)0x7fff00203535 = 0x0;
    *(uint8_t*)0x7fff00203534 = 0x0;
    *(uint8_t*)0x7fff00203533 = 0x0;
    *(uint8_t*)0x7fff00203532 = 0x0;
    *(uint8_t*)0x7fff00203531 = 0x0;
    *(uint128_t*)0x7fff00203530 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = t1068;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x7fff0020354f = 0x0;
    *(uint8_t*)0x7fff0020354e = 0x0;
    *(uint8_t*)0x7fff0020354d = 0x0;
    *(uint8_t*)0x7fff0020354c = 0x0;
    *(uint8_t*)0x7fff0020354b = 0x0;
    *(uint8_t*)0x7fff0020354a = 0x0;
    *(uint8_t*)0x7fff00203549 = 0x0;
    *(uint8_t*)0x7fff00203548 = 0x0;
    *(uint8_t*)0x7fff00203547 = 0x0;
    *(uint8_t*)0x7fff00203546 = 0x0;
    *(uint8_t*)0x7fff00203545 = 0x0;
    *(uint8_t*)0x7fff00203544 = 0x0;
    *(uint8_t*)0x7fff00203543 = 0x0;
    *(uint8_t*)0x7fff00203542 = 0x0;
    *(uint8_t*)0x7fff00203541 = 0x0;
    *(uint128_t*)0x7fff00203540 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x7fff0020355f = 0x0;
    *(uint8_t*)0x7fff0020355e = 0x0;
    *(uint8_t*)0x7fff0020355d = 0x0;
    *(uint8_t*)0x7fff0020355c = 0x0;
    *(uint8_t*)0x7fff0020355b = 0x0;
    *(uint8_t*)0x7fff0020355a = 0x0;
    *(uint8_t*)0x7fff00203559 = 0x0;
    *(uint8_t*)0x7fff00203558 = 0x0;
    *(uint8_t*)0x7fff00203557 = 0x0;
    *(uint8_t*)0x7fff00203556 = 0x0;
    *(uint8_t*)0x7fff00203555 = 0x0;
    *(uint8_t*)0x7fff00203554 = 0x0;
    *(uint8_t*)0x7fff00203553 = 0x0;
    *(uint8_t*)0x7fff00203552 = 0x0;
    *(uint8_t*)0x7fff00203551 = 0x0;
    *(uint128_t*)0x7fff00203550 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x7fff0020356f = 0x0;
    *(uint8_t*)0x7fff0020356e = 0x0;
    *(uint8_t*)0x7fff0020356d = 0x0;
    *(uint8_t*)0x7fff0020356c = 0x0;
    *(uint8_t*)0x7fff0020356b = 0x0;
    *(uint8_t*)0x7fff0020356a = 0x0;
    *(uint8_t*)0x7fff00203569 = 0x0;
    *(uint8_t*)0x7fff00203568 = 0x0;
    *(uint8_t*)0x7fff00203567 = 0x0;
    *(uint8_t*)0x7fff00203566 = 0x0;
    *(uint8_t*)0x7fff00203565 = 0x0;
    *(uint8_t*)0x7fff00203564 = 0x0;
    *(uint8_t*)0x7fff00203563 = 0x0;
    *(uint8_t*)0x7fff00203562 = 0x0;
    *(uint8_t*)0x7fff00203561 = 0x0;
    *(uint128_t*)0x7fff00203560 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x7fff0020357f = 0x0;
    *(uint8_t*)0x7fff0020357e = 0x0;
    *(uint8_t*)0x7fff0020357d = 0x0;
    *(uint8_t*)0x7fff0020357c = 0x0;
    *(uint8_t*)0x7fff0020357b = 0x0;
    *(uint8_t*)0x7fff0020357a = 0x0;
    *(uint8_t*)0x7fff00203579 = 0x0;
    *(uint8_t*)0x7fff00203578 = 0x0;
    *(uint8_t*)0x7fff00203577 = 0x0;
    *(uint8_t*)0x7fff00203576 = 0x0;
    *(uint8_t*)0x7fff00203575 = 0x0;
    *(uint8_t*)0x7fff00203574 = 0x0;
    *(uint8_t*)0x7fff00203573 = 0x0;
    *(uint8_t*)0x7fff00203572 = 0x0;
    *(uint8_t*)0x7fff00203571 = 0x0;
    *(uint128_t*)0x7fff00203570 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x7fff0020358f = 0x0;
    *(uint8_t*)0x7fff0020358e = 0x0;
    *(uint8_t*)0x7fff0020358d = 0x0;
    *(uint8_t*)0x7fff0020358c = 0x0;
    *(uint8_t*)0x7fff0020358b = 0x0;
    *(uint8_t*)0x7fff0020358a = 0x0;
    *(uint8_t*)0x7fff00203589 = 0x0;
    *(uint8_t*)0x7fff00203588 = 0x0;
    *(uint8_t*)0x7fff00203587 = 0x0;
    *(uint8_t*)0x7fff00203586 = 0x0;
    *(uint8_t*)0x7fff00203585 = 0x0;
    *(uint8_t*)0x7fff00203584 = 0x0;
    *(uint8_t*)0x7fff00203583 = 0x0;
    *(uint8_t*)0x7fff00203582 = 0x0;
    *(uint8_t*)0x7fff00203581 = 0x0;
    *(uint128_t*)0x7fff00203580 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7fff0020359f = 0x0;
    *(uint8_t*)0x7fff0020359e = 0x0;
    *(uint8_t*)0x7fff0020359d = 0x0;
    *(uint8_t*)0x7fff0020359c = 0x0;
    *(uint8_t*)0x7fff0020359b = 0x0;
    *(uint8_t*)0x7fff0020359a = 0x0;
    *(uint8_t*)0x7fff00203599 = 0x0;
    *(uint8_t*)0x7fff00203598 = 0x0;
    *(uint8_t*)0x7fff00203597 = 0x0;
    *(uint8_t*)0x7fff00203596 = 0x0;
    *(uint8_t*)0x7fff00203595 = 0x0;
    *(uint8_t*)0x7fff00203594 = 0x0;
    *(uint8_t*)0x7fff00203593 = 0x0;
    *(uint8_t*)0x7fff00203592 = 0x0;
    *(uint8_t*)0x7fff00203591 = 0x0;
    *(uint128_t*)0x7fff00203590 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x7fff002035af = 0x0;
    *(uint8_t*)0x7fff002035ae = 0x0;
    *(uint8_t*)0x7fff002035ad = 0x0;
    *(uint8_t*)0x7fff002035ac = 0x0;
    *(uint8_t*)0x7fff002035ab = 0x0;
    *(uint8_t*)0x7fff002035aa = 0x0;
    *(uint8_t*)0x7fff002035a9 = 0x0;
    *(uint8_t*)0x7fff002035a8 = 0x0;
    *(uint8_t*)0x7fff002035a7 = 0x0;
    *(uint8_t*)0x7fff002035a6 = 0x0;
    *(uint8_t*)0x7fff002035a5 = 0x0;
    *(uint8_t*)0x7fff002035a4 = 0x0;
    *(uint8_t*)0x7fff002035a3 = 0x0;
    *(uint8_t*)0x7fff002035a2 = 0x0;
    *(uint8_t*)0x7fff002035a1 = 0x0;
    *(uint128_t*)0x7fff002035a0 = 0x0;
```
