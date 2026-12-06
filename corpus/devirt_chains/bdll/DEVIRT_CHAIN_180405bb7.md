# Devirtualized pseudocode — chain bdll_180405bb7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180405bb7` |
| seed | `0x10388102622e3fc3` |
| insns_emulated | `4000` |
| expected_insns | `1123` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa2b43492de49435a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1641 |
| raw mem_writes | 6736 |
| stmts after lifting | 4255 |
| constant-only writes before fold | 2333 |
| constant-only writes after fold  | 2333 |
| byte-stores coalesced | 255 |
| stmts killed by DCE | 1625 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0xa2b43492de4932f0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0xa2b43492de49435c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3022)
    t2 = zext<?>(v3025)
    t3 = zext<?>(v3033)
    t4 = zext<?>(v3036)
    t5 = (v3044 >> 0x15)
    t6 = zext<?>(v3053)
    t7 = zext<?>(v3056)
    t8 = concat(0x0, (((~(v3073) & ~(v3077)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3081)
   t10 = zext<?>(v3090)
   t11 = (v3091 << 0x15)
   t12 = (v3037 | v3101)
   t13 = zext<?>(v3115)
   t14 = (v3123 >> 0x2a)
   t15 = zext<?>(v3132)
   t16 = zext<?>(v3135)
   t17 = concat(extract<63:8>(v3057), (((~(v3145) & ~(v3149)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((((~(v3073) & ~(v3077)) == 1) ? 0x1 : 0x0) | (((~(v3145) & ~(v3149)) == 1) ? 0x1 : 0x0)))
   t19 = zext<?>(v3161)
   t20 = zext<?>(v3164)
   t21 = zext<?>(v3173)
   t22 = (v3174 << 0x2a)
   t23 = (v3108 & v3191)
   t24 = (v3193 | v3184)
   t25 = zext<?>(v3207)
   t26 = (v3215 >> 0x3f)
   t27 = zext<?>(v3235)
   t28 = concat(extract<63:8>(v3136), (((~(v3245) & ~(v3249)) == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v3162), (v3160 | (((~(v3245) & ~(v3249)) == 1) ? 0x1 : 0x0)))
   t30 = concat(extract<63:8>(v3162), ((v3160 | (((~(v3245) & ~(v3249)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3235)))
   t31 = zext<?>(v3268)
   t32 = (v3269 << 0x3f)
   t33 = ((extract<0:0>((v3200 >> 0x3f)) == 0) ? v3200 : (v3200 & (v3200 - 0x8000000000000000)))
   t34 = (v3281 - v2959)
   t35 = (v3294 + v2057)
   t36 = (v3279 | v3271)
   t37 = (v3319 - v3317)
   t38 = (v3329 + v3321)
   t39 = (v3321 + v2055)
   t40 = (v3571 - v2959)
   t41 = (v3573 + v3564)
   t42 = (v3581 - v3591)
   t43 = (v3603 + v3595)
   t44 = (v3615 + v3591)
   t45 = (v3619 + v2803)
   t46 = (v3660 + 0xffffffffffffff38)
   t47 = -(v3619)
   t48 = (v3722 + v3302)
   t49 = (v3729 - v3737)
   t50 = (v3749 + v3741)
   t51 = (v3759 + v3737)
   t52 = (v3763 + v2803)
   t53 = (v3771 + 0xffffffffffffff38)
   t54 = -(v3763)
   t55 = (v2959 - v3317)
   t56 = (v3864 - v3846)
   t57 = (v3880 + v3872)
   t58 = (v3846 + v3317)
   t59 = (v3941 * v3281)
   t60 = (v3975 & v3949)
   t61 = (v3971 >> 0x21)
   t62 = zext<?>(v4006)
   t63 = (v4007 << 0x21)
   t64 = (v4015 | v3977)
   t65 = (v4031 ^ v4029)
   t66 = (v4033 * v4029)
   t67 = (v4044 >> 0x3c)
   t68 = (v4053 >> 0x20)
   t69 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
   t70 = (v4062 ^ v4040)
   t71 = (v4069 * v4029)
   t72 = (v4082 ^ v4080)
   t73 = (v4084 * v4080)
   t74 = (v4095 >> 0x3c)
   t75 = (v4104 >> 0x20)
   t76 = (v4106 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
   t77 = (v4113 ^ v4091)
   t78 = (v4129 ^ v4127)
   t79 = (v4131 * v4127)
   t80 = (v4142 >> 0x3c)
   t81 = (v4151 >> 0x20)
   t82 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t83 = (v4120 * v4080)
   t84 = (v4160 ^ v4138)
   t85 = (v4171 * v4127)
   t86 = (v4076 ^ v4167)
   t87 = -(v4200)
   t88 = (v4223 - v4182)
   t89 = (v4178 ^ v4167)
   t90 = concat(0x0, ((v4277 == 1) ? 0x1 : 0x0))
   t91 = concat(0xacb6d3a96ea46a, ((v4277 == 0) ? 0x1 : 0x0))
   t92 = (v4292 ^ v4290)
   t93 = (v4294 * v4290)
   t94 = (v4305 >> 0x3c)
   t95 = (v4314 >> 0x20)
   t96 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t97 = (v4323 ^ v4301)
   t98 = (v4330 * v4290)
   t99 = concat(0x0, (0x1 | ((v4277 == 0) ? 0x1 : 0x0)))
  t100 = (v4337 ^ v4167)
  t101 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
  t102 = concat(0xacb6d3a96ea46a, ((v4385 == 0) ? 0x1 : 0x0))
  t103 = (v4022 ^ v4398)
  t104 = (v4400 * v4398)
  t105 = (v4411 >> 0x3c)
  t106 = (v4420 >> 0x20)
  t107 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
  t108 = (v4429 ^ v4407)
  t109 = (v4436 * v4398)
  t110 = (v4443 ^ v4167)
  t111 = concat(0x0, ((v4462 == 0) ? 0x1 : 0x0))
  t112 = (v4485 * v3281)
  t113 = concat(0x0, (((v4462 == 0) ? 0x1 : 0x0) | ((v4385 == 0) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((v4462 == 0) ? 0x1 : 0x0) | ((v4385 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4277 == 0) ? 0x1 : 0x0))))
  t115 = zext<?>(v4512)
  t116 = (v4225 * v4513)
  t117 = (v4541 - v4526)
  t118 = zext<?>(v4551)
  t119 = zext<?>(v4556)
  t120 = zext<?>(v4575)
  t121 = zext<?>(v4578)
  t122 = (v4597 >> 0x15)
  t123 = zext<?>(v4606)
  t124 = zext<?>(v4609)
  t125 = zext<?>(v4642)
  t126 = (v4643 << 0x15)
  t127 = (v4579 | v4653)
  t128 = zext<?>(v4667)
  t129 = (v4695 >> 0x2a)
  t130 = zext<?>(v4704)
  t131 = zext<?>(v4707)
  t132 = (v4660 & v4772)
  t133 = zext<?>(v4781)
  t134 = zext<?>(v4790)
  t135 = (v4782 << 0x2a)
  t136 = (v4774 | v4798)
  t137 = (v4493 >> 0x3f)
  t138 = zext<?>(v4828)
  t139 = concat(0x0, extract<7:0>(v4821))
  t140 = zext<?>(v4891)
  t141 = (v4892 << 0x3f)
  t142 = ((extract<0:0>((v4805 >> 0x3f)) == 0) ? v4805 : (v4805 & (v4805 - 0x8000000000000000)))
  t143 = (v4902 | v4894)
  t144 = (v4913 ^ v4911)
  t145 = (v4915 * v4911)
  t146 = (v4926 >> 0x3c)
  t147 = (v4935 >> 0x20)
  t148 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
  t149 = (v4944 ^ v4922)
  t150 = (v4951 * v4911)
  t151 = (v4964 ^ v4962)
  t152 = (v4966 * v4962)
  t153 = (v4977 >> 0x3c)
  t154 = (v4986 >> 0x20)
  t155 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t156 = (v4995 ^ v4973)
  t157 = (v5002 * v4962)
  t158 = (v5009 ^ v4958)
  t159 = (v5020 + v5013)
  t160 = (v5353 ^ v5351)
  t161 = (v5355 * v5351)
  t162 = (v5366 >> 0x3c)
  t163 = (v5375 >> 0x20)
  t164 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t165 = (v5384 ^ v5362)
  t166 = (v5391 * v5351)
  t167 = (v5398 ^ v4958)
  t168 = concat(0x0, ((v5431 == 0) ? 0x1 : 0x0))
  t169 = concat(0x0, ((v5431 == 1) ? 0x1 : 0x0))
  t170 = (v5463 ^ v5461)
  t171 = (v5465 * v5461)
  t172 = (v5476 >> 0x3c)
  t173 = (v5485 >> 0x20)
  t174 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
  t175 = (v5494 ^ v5472)
  t176 = (v5501 * v5461)
  t177 = (v5508 ^ v4958)
  t178 = concat(0x0, ((v5534 == 0) ? 0x1 : 0x0))
  t179 = concat(0x7fbf7f9ff7ffef, ((v5534 == 1) ? 0x1 : 0x0))
  t180 = (v5549 ^ v5547)
  t181 = (v5551 * v5547)
  t182 = (v5562 >> 0x3c)
  t183 = (v5571 >> 0x20)
  t184 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
  t185 = (v5580 ^ v5558)
  t186 = (v5587 * v5547)
  t187 = (v5594 ^ v4958)
  t188 = concat(0x7fbf7f9ff7ffef, (((v5534 == 1) ? 0x1 : 0x0) & 0x1))
  t189 = zext<?>(v5616)
  t190 = concat(extract<63:8>(v5617), ((((v5534 == 1) ? 0x1 : 0x0) & 0x1) & ((v5431 == 1) ? 0x1 : 0x0)))
  t191 = concat(0x0, ((v5648 == 0) ? 0x1 : 0x0))
  t192 = concat(0x0, ((v5648 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v5661)
  t194 = zext<?>(v5774)
  t195 = zext<?>(v5777)
  t196 = (v5030 + v4543)
  t197 = (v5796 * v5778)
  t198 = (v4543 - v5798)
  t199 = (v5849 + v5828)
  t200 = concat(extract<63:8>(v4798), 0x0)
  t201 = (v6142 - v4182)
  t202 = (v6168 + v5836)
  t203 = (v6172 - v6170)
  t204 = (v6174 - v5872)
  t205 = (v6190 + v6182)
  t206 = (v5828 - v6224)
  t207 = (v6285 + v6237)
  t208 = (v6636 - v6638)
  t209 = (v6640 - v4526)
  t210 = (v6648 - v5798)
  t211 = (v6656 - v5872)
  t212 = (v6688 + v6680)
  t213 = (v6707 + v6638)
  t214 = (v6170 + v6709)
  t215 = (v6728 + v6224)
  t216 = (v6752 + v6744)
  t217 = zext<?>(v6810)
  t218 = concat(extract<63:8>(v6811), (((v4385 == 1) ? 0x1 : 0x0) & ((v4462 == 1) ? 0x1 : 0x0)))
  t219 = zext<?>(v6821)
  t220 = zext<?>(v6824)
  t221 = (v6825 * v6832)
  t222 = (v6838 * v6834)
  t223 = (v6844 - v6832)
  t224 = (v6856 ^ v6854)
  t225 = (v6858 * v6854)
  t226 = (v6869 >> 0x3c)
  t227 = (v6878 >> 0x20)
  t228 = (v6880 >> (zext<64>(extract<7:0>(v6871)) & 0x3f))
  t229 = (v6802 + v6846)
  t230 = (v6887 ^ v6865)
  t231 = (v6906 * v6854)
  t232 = (v4904 ^ v6917)
  t233 = (v6919 * v6917)
  t234 = (v6930 >> 0x3c)
  t235 = (v6939 >> 0x20)
  t236 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t237 = (v6948 ^ v6926)
  t238 = (v6955 * v6917)
  t239 = (v6962 ^ v6913)
  t240 = (v6973 ^ v6966)
  t241 = (v6982 * v6984)
  t242 = (v6990 * v6975)
  t243 = (v6846 - v6902)
  t244 = (v7009 + v7001)
  t245 = (v7011 + v6997)
  t246 = (v7019 * v5778)
  t247 = (v6840 - v6902)
  t248 = (v7060 - v7027)
  t249 = (v6986 + v2813)
  t250 = (v7080 + v6902)
  t251 = (v7088 + v7027)
  t252 = (v7096 + v7076)
  t253 = concat(extract<63:8>(v6966), 0x1)
  t254 = concat(extract<63:8>(v6776), 0x24)
  t255 = concat(extract<63:8>(v6966), 0x25)
  t256 = (v7341 - v7334)
  t257 = (v7351 + v7343)
  t258 = (v7430 + v3317)
  t259 = (v7449 - v7442)
  t260 = (v7432 + v7442)
  t261 = (v7501 - v7499)
  t262 = (v7503 - v7492)
  t263 = (v7521 + v7519)
  t264 = (v7572 - v7442)
  t265 = zext<?>(v7679)
  t266 = zext<?>(v7691)
  t267 = zext<?>(v7699)
  t268 = zext<?>(v7709)
  t269 = zext<?>(v7717)
  t270 = zext<?>(v7744)
  t271 = concat(extract<63:8>(v7745), (((v4277 == 1) ? 0x1 : 0x0) & 0x24))
  t272 = concat(extract<63:8>(v7745), ((((v4277 == 1) ? 0x1 : 0x0) & 0x24) & ((v4462 == 1) ? 0x1 : 0x0)))
  t273 = zext<?>(v7762)
  t274 = zext<?>(v7765)
  t275 = zext<?>(v7768)
  t276 = zext<?>(v7776)
  t277 = concat(extract<63:8>(v7777), (((v5648 == 1) ? 0x1 : 0x0) & (((v5534 == 1) ? 0x1 : 0x0) & 0x1)))
  t278 = zext<?>(v7787)
  t279 = zext<?>(v7792)
  t280 = zext<?>(v7800)
  t281 = (v7835 * v7801)
  t282 = (v7841 * v7801)
  t283 = (v7847 * v7801)
  t284 = (v7853 * v7801)
  t285 = (v7859 + v7855)
  t286 = ((v7869 + v7849) + zext<?>(v7863))
  t287 = (v7896 + v7855)
  t288 = ((v7906 + v7849) + zext<?>(v7900))
  t289 = (v7926 + zext<?>(v7920))
  t290 = (v7928 - zext<?>(v7938))
  t291 = (v7898 + v3501)
  t292 = ((v7908 + v3488) + zext<?>(v7962))
  t293 = (v7968 - zext<?>(v7989))
  t294 = (v7995 - zext<?>(v8005))
  t295 = (v7837 + zext<?>(v8029))
  t296 = (v8035 + zext<?>(v8045))
  t297 = (v8051 + zext<?>(v8061))
  t298 = (v8075 + v8059)
  t299 = ((v8085 + v8067) + zext<?>(v8079))
  t300 = (v8117 - v4182)
  t301 = (v8119 * v4513)
  t302 = (v8131 - v8127)
  t303 = (v8141 + v8133)
  t304 = (v8143 * v5778)
  t305 = (v8155 - v8127)
  t306 = (v8157 - v8151)
  t307 = (v8173 + v8165)
  t308 = (v8183 + v8133)
  t309 = (v8199 - v8201)
  t310 = (v8203 + v7136)
  t311 = (v8225 - v8151)
  t312 = (v8241 + v8233)
  t313 = (v8257 - v8151)
  t314 = (v8281 + v8273)
  t315 = (v8127 + v6709)
  t316 = (v8291 + v8151)
  t317 = (v8323 + v8315)
  t318 = (v8504 + v6768)
  t319 = (((v8652 | v8656) == 1) ? v8562 : v8648)
  t320 = (v9681 - v9677)
  t321 = (v9691 - v9651)
  t322 = (v9701 + v9693)
  t323 = (v9651 + v9677)
  t324 = (v9761 + v8594)
  t325 = (v9753 ^ v8590)
  t326 = (v9888 + v9763)
  t327 = (v9903 - v9895)
  t328 = (v9913 + v9905)
  t329 = (v9683 - v9952)
  t330 = (v9967 + v9959)
  t331 = (v9952 + v9677)
  t332 = (v9869 + v10089)
  t333 = (v10165 ^ v10163)
  t334 = (v10167 * v10163)
  t335 = (v10178 >> 0x3c)
  t336 = (v10187 >> 0x20)
  t337 = (v10189 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
  t338 = (v10196 ^ v10174)
  t339 = (v10224 * v10163)
  t340 = (v10237 ^ v10235)
  t341 = (v10239 * v10235)
  t342 = (v10250 >> 0x3c)
  t343 = (v10259 >> 0x20)
  t344 = (v10261 >> (zext<64>(extract<7:0>(v10252)) & 0x3f))
  t345 = (v10268 ^ v10246)
  t346 = (v10275 * v10235)
  t347 = (v10231 ^ v10282)
  t348 = (v10293 + v10286)
  t349 = (v10305 ^ v10303)
  t350 = (v10307 * v10303)
  t351 = (v10318 >> 0x3c)
  t352 = (v10327 >> 0x20)
  t353 = (v10329 >> (zext<64>(extract<7:0>(v10320)) & 0x3f))
  t354 = (v10336 ^ v10314)
  t355 = (v10343 * v10303)
  t356 = (v10350 ^ v10282)
  t357 = (v10363 ^ v10361)
  t358 = (v10365 * v10361)
  t359 = (v10376 >> 0x3c)
  t360 = (v10385 >> 0x20)
  t361 = (v10387 >> (zext<64>(extract<7:0>(v10378)) & 0x3f))
  t362 = (v10401 ^ v10354)
  t363 = (v10394 ^ v10372)
  t364 = (v10410 * v10361)
  t365 = (v10417 ^ v10282)
  t366 = (v10428 ^ v10421)
  t367 = (v10430 | v10403)
  t368 = concat(0x0, ((v10515 == 1) ? 0x1 : 0x0))
  t369 = (v10521 ^ v10519)
  t370 = (v10523 * v10519)
  t371 = (v10534 >> 0x3c)
  t372 = (v10543 >> 0x20)
  t373 = (v10545 >> (zext<64>(extract<7:0>(v10536)) & 0x3f))
  t374 = (v10552 ^ v10530)
  t375 = (v10559 * v10519)
  t376 = (v10566 ^ v10282)
  t377 = concat(0x0, ((v10585 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v10591)
  t379 = (v10614 ^ v10612)
  t380 = (v10616 * v10612)
  t381 = (v10627 >> 0x3c)
  t382 = (v10636 >> 0x20)
  t383 = (v10638 >> (zext<64>(extract<7:0>(v10629)) & 0x3f))
  t384 = (v10654 ^ v10652)
  t385 = (v10656 * v10652)
  t386 = (v10667 >> 0x3c)
  t387 = (v10676 >> 0x20)
  t388 = (v10678 >> (zext<64>(extract<7:0>(v10669)) & 0x3f))
  t389 = (v10645 ^ v10623)
  t390 = (v10692 * v10612)
  t391 = (v10685 ^ v10663)
  t392 = (v10703 * v10652)
  t393 = (v10699 ^ v10710)
  t394 = (v10721 ^ v10714)
  t395 = (v10732 ^ v10730)
  t396 = (v10734 * v10730)
  t397 = (v10745 >> 0x3c)
  t398 = (v10754 >> 0x20)
  t399 = (v10756 >> (zext<64>(extract<7:0>(v10747)) & 0x3f))
  t400 = (v10763 ^ v10741)
  t401 = (v10770 * v10730)
  t402 = (v10777 ^ v10710)
  t403 = (v10788 ^ v10781)
  t404 = (v10799 ^ v10797)
  t405 = (v10801 * v10797)
  t406 = (v10812 >> 0x3c)
  t407 = (v10821 >> 0x20)
  t408 = (v10823 >> (zext<64>(extract<7:0>(v10814)) & 0x3f))
  t409 = (v10790 | v10723)
  t410 = (v10830 ^ v10808)
  t411 = (v10844 * v10797)
  t412 = (v10851 ^ v10710)
  t413 = (v10862 ^ v10855)
  t414 = (v10295 * v10599)
  t415 = (v10897 - v10871)
  t416 = (v10864 | v10837)
  t417 = concat(0x0, ((v10916 == 1) ? 0x1 : 0x0))
  t418 = (v9619 ^ v10942)
  t419 = (v10944 * v10942)
  t420 = (v10955 >> 0x3c)
  t421 = (v10964 >> 0x20)
  t422 = (v10966 >> (zext<64>(extract<7:0>(v10957)) & 0x3f))
  t423 = (v10973 ^ v10951)
  t424 = (v10980 * v10942)
  t425 = (v10987 ^ v10710)
  t426 = (v10991 - v10998)
  t427 = (v11025 + v11006)
  t428 = (v11064 ^ v11060)
  t429 = (v11066 * v11060)
  t430 = (v11077 >> 0x3c)
  t431 = (v11086 >> 0x20)
  t432 = (v11088 >> (zext<64>(extract<7:0>(v11079)) & 0x3f))
  t433 = (v11102 - v10998)
  t434 = (v11095 ^ v11073)
  t435 = (v11120 * v11060)
  t436 = (v11133 ^ v11131)
  t437 = (v11135 * v11131)
  t438 = (v11146 >> 0x3c)
  t439 = (v11155 >> 0x20)
  t440 = (v11157 >> (zext<64>(extract<7:0>(v11148)) & 0x3f))
  t441 = (v11164 ^ v11142)
  t442 = (v11171 * v11131)
  t443 = (v11178 ^ v11127)
  t444 = concat(0x0, ((v11237 == 1) ? 0x1 : 0x0))
  t445 = (v11260 ^ v11258)
  t446 = (v11262 * v11258)
  t447 = (v11273 >> 0x3c)
  t448 = (v11282 >> 0x20)
  t449 = (v11284 >> (zext<64>(extract<7:0>(v11275)) & 0x3f))
  t450 = (v11291 ^ v11269)
  t451 = (v11326 * v11258)
  t452 = (v11333 ^ v11127)
  t453 = concat(0x0, ((v11352 == 1) ? 0x1 : 0x0))
  t454 = (v11362 ^ v11360)
  t455 = (v11364 * v11360)
  t456 = (v11375 >> 0x3c)
  t457 = (v11384 >> 0x20)
  t458 = (v11386 >> (zext<64>(extract<7:0>(v11377)) & 0x3f))
  t459 = (v11393 ^ v11371)
  t460 = (v11425 * v11360)
  t461 = zext<?>(v11436)
  t462 = concat(extract<63:8>(v11437), (((v11237 == 1) ? 0x1 : 0x0) & ((v11352 == 1) ? 0x1 : 0x0)))
  t463 = concat(extract<63:8>(v11437), 0x0)
  t464 = (v11432 ^ v11127)
  t465 = concat(0x0, ((v11475 == 1) ? 0x1 : 0x0))
  t466 = (v11062 ^ v11479)
  t467 = (v11481 * v11479)
  t468 = (v11492 >> 0x3c)
  t469 = (v11501 >> 0x20)
  t470 = (v11503 >> (zext<64>(extract<7:0>(v11494)) & 0x3f))
  t471 = (v11510 ^ v11488)
  t472 = (v11517 * v11479)
  t473 = (v11524 ^ v11127)
  t474 = (v11535 - v10998)
  t475 = (v11561 + v11553)
  t476 = (v10998 + v9606)
  t477 = (v11595 + v11587)
  t478 = (v11637 - v11639)
  t479 = (v11834 - v11832)
  t480 = concat(0x0, (((v11475 == 1) ? 0x1 : 0x0) & ((v11352 == 1) ? 0x1 : 0x0)))
  t481 = (v11528 + v12109)
  t482 = (v12139 + v12131)
  t483 = (v12190 * v12192)
  t484 = (v12198 + v12194)
  t485 = (v12192 * v12212)
  t486 = (v12212 + v12218)
  t487 = (v12246 + v12238)
  t488 = (v12214 + v12109)
  t489 = (v12292 + v12284)
  t490 = (v12294 + v11618)
  t491 = (v12548 * v12546)
  t492 = (v12554 >> 0x20)
  t493 = (v12563 >> 0x3c)
  t494 = (v12556 >> (zext<64>(extract<7:0>(v12565)) & 0x3f))
  t495 = (v12572 ^ v12550)
  t496 = (v12579 * v12546)
  t497 = (v12586 ^ v12536)
  t498 = (v12538 * v12590)
  t499 = -(v12623)
  t500 = (v12542 * v12590)
  t501 = -(v12639)
  t502 = (v12544 * v12590)
  t503 = (v12661 * v12590)
  t504 = (v12667 ^ v12536)
  t505 = (v12669 ^ v12663)
  t506 = -(v12655)
  t507 = (v12540 * v12590)
  t508 = (v12708 - v12704)
  t509 = extract<63:56>(v2059)
  t510 = extract<55:48>(v2059)
  t511 = extract<47:40>(v2059)
  t512 = extract<39:32>(v2059)
  t513 = extract<31:24>(v2059)
  t514 = extract<23:16>(v2059)
  t515 = extract<15:8>(v2059)
  t516 = extract<63:56>(v2050)
  t517 = extract<55:48>(v2050)
  t518 = extract<47:40>(v2050)
  t519 = extract<39:32>(v2050)
  t520 = extract<31:24>(v2050)
  t521 = extract<23:16>(v2050)
  t522 = extract<15:8>(v2050)
  t523 = extract<63:56>(v2056)
  t524 = extract<55:48>(v2056)
  t525 = extract<47:40>(v2056)
  t526 = extract<39:32>(v2056)
  t527 = extract<31:24>(v2056)
  t528 = extract<23:16>(v2056)
  t529 = extract<15:8>(v2056)
  t530 = extract<63:56>(v2048)
  t531 = extract<55:48>(v2048)
  t532 = extract<47:40>(v2048)
  t533 = extract<39:32>(v2048)
  t534 = extract<31:24>(v2048)
  t535 = extract<23:16>(v2048)
  t536 = extract<15:8>(v2048)
  t537 = extract<63:56>(v2049)
  t538 = extract<55:48>(v2049)
  t539 = extract<47:40>(v2049)
  t540 = extract<39:32>(v2049)
  t541 = extract<31:24>(v2049)
  t542 = extract<23:16>(v2049)
  t543 = extract<15:8>(v2049)
  t544 = extract<63:56>(v2055)
  t545 = extract<55:48>(v2055)
  t546 = extract<47:40>(v2055)
  t547 = extract<39:32>(v2055)
  t548 = extract<31:24>(v2055)
  t549 = extract<23:16>(v2055)
  t550 = extract<15:8>(v2055)
  t551 = extract<63:56>(v2054)
  t552 = extract<55:48>(v2054)
  t553 = extract<47:40>(v2054)
  t554 = extract<39:32>(v2054)
  t555 = extract<31:24>(v2054)
  t556 = extract<23:16>(v2054)
  t557 = extract<15:8>(v2054)
  t558 = extract<63:56>(v2051)
  t559 = extract<55:48>(v2051)
  t560 = extract<47:40>(v2051)
  t561 = extract<39:32>(v2051)
  t562 = extract<31:24>(v2051)
  t563 = extract<23:16>(v2051)
  t564 = extract<15:8>(v2051)
  t565 = extract<63:56>(v2247)
  t566 = extract<55:48>(v2247)
  t567 = extract<47:40>(v2247)
  t568 = extract<39:32>(v2247)
  t569 = extract<31:24>(v2247)
  t570 = extract<23:16>(v2247)
  t571 = extract<15:8>(v2247)
  t572 = extract<63:56>(v2058)
  t573 = extract<55:48>(v2058)
  t574 = extract<47:40>(v2058)
  t575 = extract<39:32>(v2058)
  t576 = extract<31:24>(v2058)
  t577 = extract<23:16>(v2058)
  t578 = extract<15:8>(v2058)
  t579 = extract<63:56>(v2053)
  t580 = extract<55:48>(v2053)
  t581 = extract<47:40>(v2053)
  t582 = extract<39:32>(v2053)
  t583 = extract<31:24>(v2053)
  t584 = extract<23:16>(v2053)
  t585 = extract<15:8>(v2053)
  t586 = extract<63:56>(v2057)
  t587 = extract<55:48>(v2057)
  t588 = extract<47:40>(v2057)
  t589 = extract<39:32>(v2057)
  t590 = extract<31:24>(v2057)
  t591 = extract<23:16>(v2057)
  t592 = extract<15:8>(v2057)
  t593 = extract<31:0>(v2813)
  t594 = (v3022 & 0x1fffff)
  t595 = extract<31:0>((0xffffffffffffffff + v2813))
  t596 = (v3033 & 0x1fffff)
  t597 = extract<31:0>(v3046)
  t598 = (v3053 & 0x1fffff)
  t599 = (v3025 - v3036)
  t600 = (extract<31:0>(v3046) + 0x1fffff)
  t601 = (v3081 + extract<31:0>(v3079))
  t602 = (v3090 & 0x1fffff)
  t603 = extract<31:0>(v3125)
  t604 = (v3132 & 0x1fffff)
  t605 = (v3056 - v3115)
  t606 = ((((~(v3073) & ~(v3077)) == 1) ? 0x1 : 0x0) | (((~(v3145) & ~(v3149)) == 1) ? 0x1 : 0x0))
  t607 = zext<?>(v3160)
  t608 = (extract<31:0>(v3125) + 0x1fffff)
  t609 = (v3164 + v3161)
  t610 = (v3173 & 0x1fffff)
  t611 = extract<63:56>(v2813)
  t612 = extract<55:48>(v2813)
  t613 = extract<47:40>(v2813)
  t614 = extract<39:32>(v2813)
  t615 = extract<31:24>(v2813)
  t616 = extract<23:16>(v2813)
  t617 = extract<15:8>(v2813)
  t618 = (extract<31:0>(v3228) ^ 0xfb7d6725)
  t619 = (v3135 - v3207)
  t620 = ((v3160 | (((~(v3245) & ~(v3249)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3235))
  t621 = zext<?>(v3267)
  t622 = extract<63:56>(v3281)
  t623 = extract<55:48>(v3281)
  t624 = extract<47:40>(v3281)
  t625 = extract<39:32>(v3281)
  t626 = extract<31:24>(v3281)
  t627 = extract<23:16>(v3281)
  t628 = extract<15:8>(v3281)
  t629 = extract<63:56>(v3331)
  t630 = extract<55:48>(v3331)
  t631 = extract<47:40>(v3331)
  t632 = extract<39:32>(v3331)
  t633 = extract<31:24>(v3331)
  t634 = extract<23:16>(v3331)
  t635 = extract<15:8>(v3331)
  t636 = extract<63:56>(v3350)
  t637 = extract<55:48>(v3350)
  t638 = extract<47:40>(v3350)
  t639 = extract<39:32>(v3350)
  t640 = extract<31:24>(v3350)
  t641 = extract<23:16>(v3350)
  t642 = extract<15:8>(v3350)
  t643 = extract<63:56>(v3434)
  t644 = extract<55:48>(v3434)
  t645 = extract<47:40>(v3434)
  t646 = extract<39:32>(v3434)
  t647 = extract<31:24>(v3434)
  t648 = extract<23:16>(v3434)
  t649 = extract<15:8>(v3434)
  t650 = extract<63:56>(v3447)
  t651 = extract<55:48>(v3447)
  t652 = extract<47:40>(v3447)
  t653 = extract<39:32>(v3447)
  t654 = extract<31:24>(v3447)
  t655 = extract<23:16>(v3447)
  t656 = extract<15:8>(v3447)
  t657 = extract<63:56>(v3310)
  t658 = extract<55:48>(v3310)
  t659 = extract<47:40>(v3310)
  t660 = extract<39:32>(v3310)
  t661 = extract<31:24>(v3310)
  t662 = extract<23:16>(v3310)
  t663 = extract<15:8>(v3310)
  t664 = extract<63:56>(v3317)
  t665 = extract<55:48>(v3317)
  t666 = extract<47:40>(v3317)
  t667 = extract<39:32>(v3317)
  t668 = extract<31:24>(v3317)
  t669 = extract<23:16>(v3317)
  t670 = extract<15:8>(v3317)
  t671 = extract<63:56>(v3911)
  t672 = extract<55:48>(v3911)
  t673 = extract<47:40>(v3911)
  t674 = extract<39:32>(v3911)
  t675 = extract<31:24>(v3911)
  t676 = extract<23:16>(v3911)
  t677 = extract<15:8>(v3911)
  t678 = (extract<31:0>(v3991) + zext<?>(v4000))
  t679 = extract<63:56>(v4182)
  t680 = extract<55:48>(v4182)
  t681 = extract<47:40>(v4182)
  t682 = extract<39:32>(v4182)
  t683 = extract<31:24>(v4182)
  t684 = extract<23:16>(v4182)
  t685 = extract<15:8>(v4182)
  t686 = extract<63:56>(v4202)
  t687 = extract<55:48>(v4202)
  t688 = extract<47:40>(v4202)
  t689 = extract<39:32>(v4202)
  t690 = extract<31:24>(v4202)
  t691 = extract<23:16>(v4202)
  t692 = extract<15:8>(v4202)
  t693 = (v4255 - v4262)
  t694 = extract<31:0>(v4279)
  t695 = (v4363 - v4370)
  t696 = ((v4385 == 1) ? 0x1 : 0x0)
  t697 = extract<31:0>(v4387)
  t698 = (v4447 - v4454)
  t699 = ((((v4462 == 0) ? 0x1 : 0x0) | ((v4385 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4277 == 0) ? 0x1 : 0x0)))
  t700 = zext<?>(v4511)
  t701 = extract<63:56>(v4513)
  t702 = extract<55:48>(v4513)
  t703 = extract<47:40>(v4513)
  t704 = extract<39:32>(v4513)
  t705 = extract<31:24>(v4512)
  t706 = extract<23:16>(v4512)
  t707 = extract<15:8>(v4512)
  t708 = extract<63:56>(v4526)
  t709 = extract<55:48>(v4526)
  t710 = extract<47:40>(v4526)
  t711 = extract<39:32>(v4526)
  t712 = extract<31:24>(v4526)
  t713 = extract<23:16>(v4526)
  t714 = extract<15:8>(v4526)
  t715 = extract<31:0>(v4493)
  t716 = (v4551 & 0x1fffff)
  t717 = (v4575 & 0x1fffff)
  t718 = extract<31:0>(v4599)
  t719 = (v4606 & 0x1fffff)
  t720 = (v4642 & 0x1fffff)
  t721 = extract<31:0>(v4697)
  t722 = (v4704 & 0x1fffff)
  t723 = (0x1fffff & v4781)
  t724 = extract<31:0>(v4821)
  t725 = extract<7:0>(v4821)
  t726 = zext<?>(v4890)
  t727 = extract<63:56>(v5022)
  t728 = extract<55:48>(v5022)
  t729 = extract<47:40>(v5022)
  t730 = extract<39:32>(v5022)
  t731 = extract<31:24>(v5022)
  t732 = extract<23:16>(v5022)
  t733 = extract<15:8>(v5022)
  t734 = (v5402 - v5409)
  t735 = (v5512 - v5519)
  t736 = extract<31:0>(v5536)
  t737 = (((v5534 == 1) ? 0x1 : 0x0) & 0x1)
  t738 = extract<31:0>(v5605)
  t739 = (v5598 - v5626)
  t740 = ((v5648 == 0) ? 0x1 : 0x0)
  t741 = extract<31:0>(v5650)
  t742 = extract<31:0>(v5659)
  t743 = ((((v5534 == 1) ? 0x1 : 0x0) & 0x1) & ((v5431 == 1) ? 0x1 : 0x0))
  t744 = zext<?>(v5773)
  t745 = (v5774 & v5661)
  t746 = extract<63:56>(v5778)
  t747 = extract<55:48>(v5778)
  t748 = extract<47:40>(v5778)
  t749 = extract<39:32>(v5778)
  t750 = extract<31:24>(v5777)
  t751 = extract<23:16>(v5777)
  t752 = extract<15:8>(v5777)
  t753 = extract<63:56>(v5798)
  t754 = extract<55:48>(v5798)
  t755 = extract<47:40>(v5798)
  t756 = extract<39:32>(v5798)
  t757 = extract<31:24>(v5798)
  t758 = extract<23:16>(v5798)
  t759 = extract<15:8>(v5798)
  t760 = extract<63:56>(v6149)
  t761 = extract<55:48>(v6149)
  t762 = extract<47:40>(v6149)
  t763 = extract<39:32>(v6149)
  t764 = extract<31:24>(v6149)
  t765 = extract<23:16>(v6149)
  t766 = extract<15:8>(v6149)
  t767 = extract<63:56>(v6224)
  t768 = extract<55:48>(v6224)
  t769 = extract<47:40>(v6224)
  t770 = extract<39:32>(v6224)
  t771 = extract<31:24>(v6224)
  t772 = extract<23:16>(v6224)
  t773 = extract<15:8>(v6224)
  t774 = extract<63:56>(v6709)
  t775 = extract<55:48>(v6709)
  t776 = extract<47:40>(v6709)
  t777 = extract<39:32>(v6709)
  t778 = extract<31:24>(v6709)
  t779 = extract<23:16>(v6709)
  t780 = extract<15:8>(v6709)
  t781 = extract<63:56>(v6768)
  t782 = extract<55:48>(v6768)
  t783 = extract<47:40>(v6768)
  t784 = extract<39:32>(v6768)
  t785 = extract<31:24>(v6768)
  t786 = extract<23:16>(v6768)
  t787 = extract<15:8>(v6768)
  t788 = (((v4385 == 1) ? 0x1 : 0x0) & ((v4462 == 1) ? 0x1 : 0x0))
  t789 = zext<?>(v6820)
  t790 = (v6821 & extract<31:0>(v4279))
  t791 = extract<63:56>(v6776)
  t792 = extract<55:48>(v6776)
  t793 = extract<47:40>(v6776)
  t794 = extract<39:32>(v6776)
  t795 = extract<31:24>(v6776)
  t796 = extract<23:16>(v6776)
  t797 = extract<15:8>(v6776)
  t798 = extract<63:56>(v7104)
  t799 = extract<55:48>(v7104)
  t800 = extract<47:40>(v7104)
  t801 = extract<39:32>(v7104)
  t802 = extract<31:24>(v7104)
  t803 = extract<23:16>(v7104)
  t804 = extract<15:8>(v7104)
  t805 = extract<63:56>(v7471)
  t806 = extract<55:48>(v7471)
  t807 = extract<47:40>(v7471)
  t808 = extract<39:32>(v7471)
  t809 = extract<31:24>(v7471)
  t810 = extract<23:16>(v7471)
  t811 = extract<15:8>(v7471)
  t812 = extract<63:56>(v7586)
  t813 = extract<55:48>(v7586)
  t814 = extract<47:40>(v7586)
  t815 = extract<39:32>(v7586)
  t816 = extract<31:24>(v7586)
  t817 = extract<23:16>(v7586)
  t818 = extract<15:8>(v7586)
  t819 = (extract<31:0>(v7689) | extract<31:0>(v5650))
  t820 = (v7691 | v7679)
  t821 = (v7699 & 0x24)
  t822 = (v7709 & 0x1)
  t823 = ((((v4277 == 1) ? 0x1 : 0x0) & 0x24) & ((v4462 == 1) ? 0x1 : 0x0))
  t824 = zext<?>(v7761)
  t825 = (v7765 & v7762)
  t826 = (((v5648 == 1) ? 0x1 : 0x0) & (((v5534 == 1) ? 0x1 : 0x0) & 0x1))
  t827 = zext<?>(v7786)
  t828 = (extract<31:0>(v7790) & v7787)
  t829 = (v7792 | v7768)
  t830 = extract<63:56>(v8077)
  t831 = extract<55:48>(v8077)
  t832 = extract<47:40>(v8077)
  t833 = extract<39:32>(v8077)
  t834 = extract<31:24>(v8077)
  t835 = extract<23:16>(v8077)
  t836 = extract<15:8>(v8077)
  t837 = extract<63:56>(v8087)
  t838 = extract<55:48>(v8087)
  t839 = extract<47:40>(v8087)
  t840 = extract<39:32>(v8087)
  t841 = extract<31:24>(v8087)
  t842 = extract<23:16>(v8087)
  t843 = extract<15:8>(v8087)
  t844 = extract<63:56>(v8337)
  t845 = extract<55:48>(v8337)
  t846 = extract<47:40>(v8337)
  t847 = extract<39:32>(v8337)
  t848 = extract<31:24>(v8337)
  t849 = extract<23:16>(v8337)
  t850 = extract<15:8>(v8337)
  t851 = (v8562 - v8564)
  t852 = (v8562 - v8658)
  t853 = extract<63:56>(v8548)
  t854 = extract<55:48>(v8548)
  t855 = extract<47:40>(v8548)
  t856 = extract<39:32>(v8548)
  t857 = extract<31:24>(v8548)
  t858 = extract<23:16>(v8548)
  t859 = extract<15:8>(v8548)
  t860 = extract<63:56>(v8626)
  t861 = extract<55:48>(v8626)
  t862 = extract<47:40>(v8626)
  t863 = extract<39:32>(v8626)
  t864 = extract<31:24>(v8626)
  t865 = extract<23:16>(v8626)
  t866 = extract<15:8>(v8626)
  t867 = extract<63:56>(v8916)
  t868 = extract<55:48>(v8916)
  t869 = extract<47:40>(v8916)
  t870 = extract<39:32>(v8916)
  t871 = extract<31:24>(v8916)
  t872 = extract<23:16>(v8916)
  t873 = extract<15:8>(v8916)
  t874 = extract<63:56>(v8582)
  t875 = extract<55:48>(v8582)
  t876 = extract<47:40>(v8582)
  t877 = extract<39:32>(v8582)
  t878 = extract<31:24>(v8582)
  t879 = extract<23:16>(v8582)
  t880 = extract<15:8>(v8582)
  t881 = extract<63:56>(v8562)
  t882 = extract<55:48>(v8562)
  t883 = extract<47:40>(v8562)
  t884 = extract<39:32>(v8562)
  t885 = extract<31:24>(v8562)
  t886 = extract<23:16>(v8562)
  t887 = extract<15:8>(v8562)
  t888 = extract<63:56>(v8570)
  t889 = extract<55:48>(v8570)
  t890 = extract<47:40>(v8570)
  t891 = extract<39:32>(v8570)
  t892 = extract<31:24>(v8570)
  t893 = extract<23:16>(v8570)
  t894 = extract<15:8>(v8570)
  t895 = extract<63:56>(v8574)
  t896 = extract<55:48>(v8574)
  t897 = extract<47:40>(v8574)
  t898 = extract<39:32>(v8574)
  t899 = extract<31:24>(v8574)
  t900 = extract<23:16>(v8574)
  t901 = extract<15:8>(v8574)
  t902 = extract<63:56>(v9043)
  t903 = extract<55:48>(v9043)
  t904 = extract<47:40>(v9043)
  t905 = extract<39:32>(v9043)
  t906 = extract<31:24>(v9043)
  t907 = extract<23:16>(v9043)
  t908 = extract<15:8>(v9043)
  t909 = extract<63:56>(v9040)
  t910 = extract<55:48>(v9040)
  t911 = extract<47:40>(v9040)
  t912 = extract<39:32>(v9040)
  t913 = extract<31:24>(v9040)
  t914 = extract<23:16>(v9040)
  t915 = extract<15:8>(v9040)
  t916 = extract<63:56>(v8590)
  t917 = extract<55:48>(v8590)
  t918 = extract<47:40>(v8590)
  t919 = extract<39:32>(v8590)
  t920 = extract<31:24>(v8590)
  t921 = extract<23:16>(v8590)
  t922 = extract<15:8>(v8590)
  t923 = extract<63:56>(v8594)
  t924 = extract<55:48>(v8594)
  t925 = extract<47:40>(v8594)
  t926 = extract<39:32>(v8594)
  t927 = extract<31:24>(v8594)
  t928 = extract<23:16>(v8594)
  t929 = extract<15:8>(v8594)
  t930 = extract<63:56>(v9204)
  t931 = extract<55:48>(v9204)
  t932 = extract<47:40>(v9204)
  t933 = extract<39:32>(v9204)
  t934 = extract<31:24>(v9204)
  t935 = extract<23:16>(v9204)
  t936 = extract<15:8>(v9204)
  t937 = extract<63:56>(v8604)
  t938 = extract<55:48>(v8604)
  t939 = extract<47:40>(v8604)
  t940 = extract<39:32>(v8604)
  t941 = extract<31:24>(v8604)
  t942 = extract<23:16>(v8604)
  t943 = extract<15:8>(v8604)
  t944 = extract<63:56>(v9677)
  t945 = extract<55:48>(v9677)
  t946 = extract<47:40>(v9677)
  t947 = extract<39:32>(v9677)
  t948 = extract<31:24>(v9677)
  t949 = extract<23:16>(v9677)
  t950 = extract<15:8>(v9677)
  t951 = extract<63:56>(v9771)
  t952 = extract<55:48>(v9771)
  t953 = extract<47:40>(v9771)
  t954 = extract<39:32>(v9771)
  t955 = extract<31:24>(v9771)
  t956 = extract<23:16>(v9771)
  t957 = extract<15:8>(v9771)
  t958 = extract<63:56>(v9817)
  t959 = extract<55:48>(v9817)
  t960 = extract<47:40>(v9817)
  t961 = extract<39:32>(v9817)
  t962 = extract<31:24>(v9817)
  t963 = extract<23:16>(v9817)
  t964 = extract<15:8>(v9817)
  t965 = extract<63:56>(v9619)
  t966 = extract<55:48>(v9619)
  t967 = extract<47:40>(v9619)
  t968 = extract<31:24>(v9619)
  t969 = extract<23:16>(v9619)
  t970 = extract<15:8>(v9619)
  t971 = extract<63:56>(v9989)
  t972 = extract<55:48>(v9989)
  t973 = extract<47:40>(v9989)
  t974 = extract<39:32>(v9989)
  t975 = extract<31:24>(v9989)
  t976 = extract<23:16>(v9989)
  t977 = extract<15:8>(v9989)
  t978 = extract<63:56>(v10097)
  t979 = extract<55:48>(v10097)
  t980 = extract<47:40>(v10097)
  t981 = extract<39:32>(v10097)
  t982 = extract<31:24>(v10097)
  t983 = extract<23:16>(v10097)
  t984 = extract<15:8>(v10097)
  t985 = (v10570 - v10577)
  t986 = (extract<31:0>(v10589) & extract<31:0>(v10517))
  t987 = extract<63:56>(v10592)
  t988 = extract<55:48>(v10592)
  t989 = extract<47:40>(v10592)
  t990 = extract<39:32>(v10592)
  t991 = extract<31:24>(v10591)
  t992 = extract<23:16>(v10591)
  t993 = extract<15:8>(v10591)
  t994 = (v11215 - v11222)
  t995 = (v11337 - v11344)
  t996 = extract<63:56>(v11412)
  t997 = extract<55:48>(v11412)
  t998 = extract<47:40>(v11412)
  t999 = extract<39:32>(v11412)
  t1000 = extract<31:24>(v11412)
  t1001 = extract<23:16>(v11412)
  t1002 = extract<15:8>(v11412)
  t1003 = extract<31:0>(v11256)
  t1004 = (v11453 - v11460)
  t1005 = extract<63:56>(v11618)
  t1006 = extract<55:48>(v11618)
  t1007 = extract<47:40>(v11618)
  t1008 = extract<39:32>(v11618)
  t1009 = extract<31:24>(v11618)
  t1010 = extract<23:16>(v11618)
  t1011 = extract<15:8>(v11618)
  t1012 = extract<63:56>(v11678)
  t1013 = extract<55:48>(v11678)
  t1014 = extract<47:40>(v11678)
  t1015 = extract<39:32>(v11678)
  t1016 = extract<31:24>(v11678)
  t1017 = extract<23:16>(v11678)
  t1018 = extract<15:8>(v11678)
  t1019 = extract<63:56>(v11848)
  t1020 = extract<55:48>(v11848)
  t1021 = extract<47:40>(v11848)
  t1022 = extract<39:32>(v11848)
  t1023 = extract<31:24>(v11848)
  t1024 = extract<23:16>(v11848)
  t1025 = extract<15:8>(v11848)
  t1026 = extract<63:56>(v12358)
  t1027 = extract<55:48>(v12358)
  t1028 = extract<47:40>(v12358)
  t1029 = extract<39:32>(v12358)
  t1030 = extract<31:24>(v12358)
  t1031 = extract<23:16>(v12358)
  t1032 = extract<15:8>(v12358)
  t1033 = extract<63:56>(v12362)
  t1034 = extract<55:48>(v12362)
  t1035 = extract<47:40>(v12362)
  t1036 = extract<39:32>(v12362)
  t1037 = extract<31:24>(v12362)
  t1038 = extract<23:16>(v12362)
  t1039 = extract<15:8>(v12362)
  t1040 = extract<63:56>(v12382)
  t1041 = extract<55:48>(v12382)
  t1042 = extract<47:40>(v12382)
  t1043 = extract<39:32>(v12382)
  t1044 = extract<31:24>(v12382)
  t1045 = extract<23:16>(v12382)
  t1046 = extract<15:8>(v12382)
  t1047 = extract<63:56>(v12372)
  t1048 = extract<55:48>(v12372)
  t1049 = extract<47:40>(v12372)
  t1050 = extract<39:32>(v12372)
  t1051 = extract<31:24>(v12372)
  t1052 = extract<23:16>(v12372)
  t1053 = extract<15:8>(v12372)
  t1054 = extract<63:56>(v12378)
  t1055 = extract<55:48>(v12378)
  t1056 = extract<47:40>(v12378)
  t1057 = extract<39:32>(v12378)
  t1058 = extract<31:24>(v12378)
  t1059 = extract<23:16>(v12378)
  t1060 = extract<15:8>(v12378)
  t1061 = extract<63:56>(v12336)
  t1062 = extract<55:48>(v12336)
  t1063 = extract<47:40>(v12336)
  t1064 = extract<39:32>(v12336)
  t1065 = extract<31:24>(v12336)
  t1066 = extract<23:16>(v12336)
  t1067 = extract<15:8>(v12336)
  t1068 = extract<63:56>(v12392)
  t1069 = extract<55:48>(v12392)
  t1070 = extract<47:40>(v12392)
  t1071 = extract<39:32>(v12392)
  t1072 = extract<31:24>(v12392)
  t1073 = extract<23:16>(v12392)
  t1074 = extract<15:8>(v12392)
  t1075 = extract<63:56>(v12370)
  t1076 = extract<55:48>(v12370)
  t1077 = extract<47:40>(v12370)
  t1078 = extract<39:32>(v12370)
  t1079 = extract<31:24>(v12370)
  t1080 = extract<23:16>(v12370)
  t1081 = extract<15:8>(v12370)
  t1082 = extract<63:56>(v12342)
  t1083 = extract<55:48>(v12342)
  t1084 = extract<47:40>(v12342)
  t1085 = extract<39:32>(v12342)
  t1086 = extract<31:24>(v12342)
  t1087 = extract<23:16>(v12342)
  t1088 = extract<15:8>(v12342)
  t1089 = extract<63:56>(v12655)
  t1090 = extract<55:48>(v12655)
  t1091 = extract<47:40>(v12655)
  t1092 = extract<39:32>(v12655)
  t1093 = extract<31:24>(v12655)
  t1094 = extract<23:16>(v12655)
  t1095 = extract<15:8>(v12655)
  t1096 = extract<63:56>(v12704)
  t1097 = extract<55:48>(v12704)
  t1098 = extract<47:40>(v12704)
  t1099 = extract<39:32>(v12704)
  t1100 = extract<31:24>(v12704)
  t1101 = extract<23:16>(v12704)
  t1102 = extract<15:8>(v12704)
  t1103 = extract<63:56>(v12676)
  t1104 = extract<55:48>(v12676)
  t1105 = extract<47:40>(v12676)
  t1106 = extract<39:32>(v12676)
  t1107 = extract<31:24>(v12676)
  t1108 = extract<23:16>(v12676)
  t1109 = extract<15:8>(v12676)
  t1110 = extract<7:0>(v12721)
  t1111 = (0x2 * extract<7:0>(v12721))
  t1112 = (0x3 * extract<7:0>(v12721))
  t1113 = (0x4 * extract<7:0>(v12721))
  t1114 = (0x5 * extract<7:0>(v12721))
  t1115 = (0x6 * extract<7:0>(v12721))
  t1116 = (0x7 * extract<7:0>(v12721))
  t1117 = (0x8 * extract<7:0>(v12721))
  t1118 = (0x9 * extract<7:0>(v12721))
  t1119 = (0xa * extract<7:0>(v12721))
  t1120 = (0xb * extract<7:0>(v12721))
  t1121 = (0xc * extract<7:0>(v12721))
  t1122 = (0xd * extract<7:0>(v12721))
  t1123 = (0xe * extract<7:0>(v12721))
  t1124 = (0xf * extract<7:0>(v12721))
  t1125 = (0x10 * extract<7:0>(v12721))
  t1126 = (0x11 * extract<7:0>(v12721))
  t1127 = (0x12 * extract<7:0>(v12721))
  t1128 = (0x13 * extract<7:0>(v12721))
  t1129 = (0x14 * extract<7:0>(v12721))
  t1130 = (0x15 * extract<7:0>(v12721))
  t1131 = (0x16 * extract<7:0>(v12721))
  t1132 = (0x17 * extract<7:0>(v12721))
  t1133 = (0x18 * extract<7:0>(v12721))
  t1134 = (0x19 * extract<7:0>(v12721))
  t1135 = (0x1a * extract<7:0>(v12721))
  t1136 = (0x1b * extract<7:0>(v12721))
  t1137 = (0x1c * extract<7:0>(v12721))
  t1138 = (0x1d * extract<7:0>(v12721))
  t1139 = (0x1e * extract<7:0>(v12721))
  t1140 = (0x1f * extract<7:0>(v12721))
  t1141 = (0x20 * extract<7:0>(v12721))
  t1142 = (0x21 * extract<7:0>(v12721))
  t1143 = (0x22 * extract<7:0>(v12721))
  t1144 = (0x23 * extract<7:0>(v12721))
  t1145 = (0x24 * extract<7:0>(v12721))
  t1146 = (0x25 * extract<7:0>(v12721))
  t1147 = (0x26 * extract<7:0>(v12721))
  t1148 = (0x27 * extract<7:0>(v12721))
  t1149 = (0x28 * extract<7:0>(v12721))
  t1150 = (0x29 * extract<7:0>(v12721))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800757bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181002454: mov rbp, rsp
    rbp = v2791;

    // 0x18100245e: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x181002463: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x181002468: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x1810024a8: mov rax, rcx
    rax = v2875;

    // 0x1810024e0: mov rdx, rsi
    rdx = v2937;

    // 0x1810024e3: or rdx, rax
    rdx = v2877;

    // 0x1810024ed: mov rsi, rcx
    rsi = v2959;

    // 0x181002503: imul r8, rdx
    r8 = v2981;

    // 0x181002519: mov edx, r13d
    rdx = t1;

    // 0x18100251c: and edx, esi
    rdx = t2;

    // 0x18100251e: lea r8d, [r13 - 1]
    r8 = t3;

    // 0x181002522: and r8d, esi
    r8 = t4;

    // 0x181002525: mov r9, r13
    r9 = v2813;

    // 0x181002528: shr r9, 0x15
    r9 = t5;

    // 0x18100252c: mov ebx, r9d
    rbx = t6;

    // 0x18100252f: and ebx, esi
    rbx = t7;

    // 0x181002537: seta r10b
    r10 = t8;

    // 0x18100253b: add r9d, esi
    r9 = t9;

    // 0x18100253e: add r9d, r10d
    r9 = t10;

    // 0x181002541: mov r11d, r9d
    r11 = t10;

    // 0x181002544: shl r9, 0x15
    r9 = t11;

    // 0x181002548: or r8, r9
    r8 = t12;

    // 0x18100254b: and r11d, esi
    r11 = t13;

    // 0x18100254e: mov r9, r13
    r9 = v2813;

    // 0x181002551: shr r9, 0x2a
    r9 = t14;

    // 0x181002555: mov edx, r9d
    rdx = t15;

    // 0x181002558: and edx, esi
    rdx = t16;

    // 0x18100255d: seta bl
    rbx = t17;

    // 0x181002560: or r10b, bl
    r10 = t18;

    // 0x181002563: movzx ebx, r10b
    rbx = t19;

    // 0x181002567: add r9d, esi
    r9 = t20;

    // 0x18100256a: add r9d, ebx
    r9 = t21;

    // 0x18100256d: mov r11d, r9d
    r11 = t21;

    // 0x181002570: shl r9, 0x2a
    r9 = t22;

    // 0x18100257e: and r8, r10
    r8 = t23;

    // 0x181002581: or r8, r9
    r8 = t24;

    // 0x181002584: and r11d, esi
    r11 = t25;

    // 0x181002587: mov r9, r13
    r9 = v2813;

    // 0x18100258e: shr r9, 0x3f
    r9 = t26;

    // 0x181002592: xor r9d, r15d
    r9 = t27;

    // 0x181002598: seta dl
    rdx = t28;

    // 0x18100259b: or bl, dl
    rbx = t29;

    // 0x18100259d: xor bl, r9b
    rbx = t30;

    // 0x1810025a0: movzx r11d, bl
    r11 = t31;

    // 0x1810025a4: shl r11, 0x3f
    r11 = t32;

    // 0x1810025a8: btr r8, 0x3f
    r8 = t33;

    // 0x1810025ad: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x1810025b9: sub r9, rcx
    r9 = t34;

    // 0x1810025bc: add r9, qword ptr [r12 + 0x178]
    r9 = t35;

    // 0x1810025c4: or r8, r11
    r8 = t36;

    // 0x1810025c7: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810025d9: sub rax, rdx
    rax = t37;

    // 0x1810025dc: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x1810025e1: add r10, rax
    r10 = t38;

    // 0x1810025eb: add rax, qword ptr [r12 + 0xa0]
    rax = t39;

    // 0x1810025fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181002635: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181002641: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181002650: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1810026cf: mov rbx, rdx
    rbx = v3317;

    // 0x1810026d2: sub rbx, rcx
    rbx = t40;

    // 0x1810026d5: add rbx, r8
    rbx = t41;

    // 0x1810026d8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2907;

    // 0x1810026dc: imul r11, rsi
    r11 = v3554;

    // 0x1810026e0: sub rbx, r11
    rbx = t42;

    // 0x1810026ed: add r8, rbx
    r8 = t43;

    // 0x1810026f0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2875;

    // 0x1810026f4: imul r8, rbx
    r8 = v3605;

    // 0x1810026f8: add r8, r11
    r8 = t44;

    // 0x18100271e: lea r11, [r8 + rbp]
    r11 = t45;

    // 0x181002722: add r11, -0xc8
    r11 = t46;

    // 0x181002729: neg r8
    r8 = t47;

    // 0x18100275e: add r8, r9
    r8 = t48;

    // 0x181002761: imul rdi, rsi
    rdi = v3712;

    // 0x181002765: sub r8, rdi
    r8 = t49;

    // 0x181002772: add r9, r8
    r9 = t50;

    // 0x181002775: imul r9, rbx
    r9 = v3751;

    // 0x181002779: add r9, rdi
    r9 = t51;

    // 0x18100277c: lea rdi, [r9 + rbp]
    rdi = t52;

    // 0x181002780: add rdi, -0xc8
    rdi = t53;

    // 0x181002787: neg r9
    r9 = t54;

    // 0x181002796: mov rdi, rcx
    rdi = v2959;

    // 0x181002799: sub rdi, rsi
    rdi = v3806;

    // 0x18100279c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2937;

    // 0x1810027a3: or r9, rax
    r9 = v3658;

    // 0x1810027a6: mov r11, rax
    r11 = v3658;

    // 0x1810027be: mov r8, r15
    r8 = v2817;

    // 0x1810027cb: sub rcx, rdx
    rcx = t55;

    // 0x1810027ce: sub rcx, rax
    rcx = t56;

    // 0x1810027db: add rdi, rcx
    rdi = t57;

    // 0x1810027de: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2845;

    // 0x1810027e5: or rcx, r11
    rcx = v3825;

    // 0x1810027ec: add rax, rdx
    rax = t58;

    // 0x1810027ef: add rax, rdi
    rax = v3903;

    // 0x18100281e: mov r11, r10
    r11 = v3460;

    // 0x181002824: imul rax, qword ptr [rbp - 0x18]
    rax = t59;

    // 0x181002829: lea rbx, [rax + r10]
    rbx = v3971;

    // 0x18100282d: and rbx, rcx
    rbx = t60;

    // 0x181002834: shr rax, 0x21
    rax = t61;

    // 0x18100283b: adc eax, r10d
    rax = t62;

    // 0x18100283e: shl rax, 0x21
    rax = t63;

    // 0x181002842: or rax, rbx
    rax = t64;

    // 0x18100284f: mov rbx, rax
    rbx = v4022;

    // 0x181002852: xor rbx, r11
    rbx = t65;

    // 0x181002855: imul rbx, r11
    rbx = t66;

    // 0x181002859: mov rcx, rbx
    rcx = v4040;

    // 0x18100285c: shr rcx, 0x3c
    rcx = t67;

    // 0x181002860: mov rdx, rbx
    rdx = v4040;

    // 0x181002863: shr rdx, 0x20
    rdx = t68;

    // 0x181002867: shr rdx, cl
    rdx = t69;

    // 0x18100286a: xor rdx, rbx
    rdx = t70;

    // 0x18100286d: imul rdx, r11
    rdx = t71;

    // 0x18100287b: mov r14, rax
    r14 = v4022;

    // 0x18100287e: xor r14, rbx
    r14 = t72;

    // 0x181002881: imul r14, rbx
    r14 = t73;

    // 0x181002885: mov rcx, r14
    rcx = v4091;

    // 0x181002888: shr rcx, 0x3c
    rcx = t74;

    // 0x18100288c: mov r11, r14
    r11 = v4091;

    // 0x18100288f: shr r11, 0x20
    r11 = t75;

    // 0x181002893: shr r11, cl
    r11 = t76;

    // 0x181002896: xor r11, r14
    r11 = t77;

    // 0x1810028a3: mov r15, rax
    r15 = v4022;

    // 0x1810028a6: xor r15, r14
    r15 = t78;

    // 0x1810028a9: imul r15, r14
    r15 = t79;

    // 0x1810028ad: mov rcx, r15
    rcx = v4138;

    // 0x1810028b0: shr rcx, 0x3c
    rcx = t80;

    // 0x1810028b4: mov r13, r15
    r13 = v4138;

    // 0x1810028b7: shr r13, 0x20
    r13 = t81;

    // 0x1810028bb: shr r13, cl
    r13 = t82;

    // 0x1810028be: imul r11, rbx
    r11 = t83;

    // 0x1810028c2: xor r13, r15
    r13 = t84;

    // 0x1810028c5: imul r13, r14
    r13 = t85;

    // 0x1810028c9: xor rdx, r11
    rdx = t86;

    // 0x1810028d0: mov rcx, rdx
    rcx = v4182;

    // 0x1810028d3: neg rcx
    rcx = t87;

    // 0x1810028d6: mov r10, rcx
    r10 = v4202;

    // 0x1810028ea: sub rsi, rdx
    rsi = t88;

    // 0x1810028ed: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2907;

    // 0x1810028fa: xor r13, r11
    r13 = t89;

    // 0x18100290c: sete dl
    rdx = t90;

    // 0x181002912: setne r14b
    r14 = t91;

    // 0x181002920: mov rdi, rax
    rdi = v4022;

    // 0x181002923: xor rdi, r15
    rdi = t92;

    // 0x181002926: imul rdi, r15
    rdi = t93;

    // 0x18100292a: mov rcx, rdi
    rcx = v4301;

    // 0x18100292d: shr rcx, 0x3c
    rcx = t94;

    // 0x181002931: mov r13, rdi
    r13 = v4301;

    // 0x181002934: shr r13, 0x20
    r13 = t95;

    // 0x181002938: shr r13, cl
    r13 = t96;

    // 0x18100293b: xor r13, rdi
    r13 = t97;

    // 0x18100293e: imul r13, r15
    r13 = t98;

    // 0x18100294e: or bl, r14b
    rbx = t99;

    // 0x181002951: xor r13, r11
    r13 = t100;

    // 0x181002963: sete dl
    rdx = t101;

    // 0x181002969: setne r14b
    r14 = t102;

    // 0x181002977: xor rax, rdi
    rax = t103;

    // 0x18100297a: imul rax, rdi
    rax = t104;

    // 0x18100297e: mov rcx, rax
    rcx = v4407;

    // 0x181002981: shr rcx, 0x3c
    rcx = t105;

    // 0x181002985: mov r15, rax
    r15 = v4407;

    // 0x181002988: shr r15, 0x20
    r15 = t106;

    // 0x18100298c: shr r15, cl
    r15 = t107;

    // 0x18100298f: xor r15, rax
    r15 = t108;

    // 0x181002992: imul r15, rdi
    r15 = t109;

    // 0x181002996: xor r15, r11
    r15 = t110;

    // 0x1810029a6: mov rax, qword ptr [rbp - 0x38]
    rax = v3793;

    // 0x1810029b2: setne al
    rax = t111;

    // 0x1810029cf: imul rcx, qword ptr [rbp - 0x18]
    rcx = t112;

    // 0x1810029d4: or al, r14b
    rax = t113;

    // 0x1810029d7: or al, bl
    rax = t114;

    // 0x1810029d9: movzx eax, al
    rax = t115;

    // 0x1810029e3: imul rsi, rax
    rsi = t116;

    // 0x1810029eb: mov rdi, r10
    rdi = v4210;

    // 0x1810029ee: sub rdi, rsi
    rdi = t117;

    // 0x1810029f1: mov eax, ecx
    rax = t118;

    // 0x1810029f8: and eax, esi
    rax = t119;

    // 0x181002a01: lea r12d, [rdx + rcx]
    r12 = t120;

    // 0x181002a05: and r12d, esi
    r12 = t121;

    // 0x181002a08: mov r14, rdx
    r14 = v4466;

    // 0x181002a0b: mov r9, rdx
    r9 = v4466;

    // 0x181002a12: mov r11, rcx
    r11 = v4493;

    // 0x181002a15: shr r11, 0x15
    r11 = t122;

    // 0x181002a19: mov r8d, r11d
    r8 = t123;

    // 0x181002a1c: and r8d, esi
    r8 = t124;

    // 0x181002a2a: add r11d, r14d
    r11 = t125;

    // 0x181002a2d: mov eax, r11d
    rax = t125;

    // 0x181002a30: shl r11, 0x15
    r11 = t126;

    // 0x181002a34: or r12, r11
    r12 = t127;

    // 0x181002a37: and eax, esi
    rax = t128;

    // 0x181002a39: mov r13, r9
    r13 = v4588;

    // 0x181002a47: mov r15, rcx
    r15 = v4493;

    // 0x181002a4a: shr r15, 0x2a
    r15 = t129;

    // 0x181002a4e: mov r11d, r15d
    r11 = t130;

    // 0x181002a51: and r11d, esi
    r11 = t131;

    // 0x181002a80: and r12, rax
    r12 = t132;

    // 0x181002a83: add r15d, r14d
    r15 = t133;

    // 0x181002a86: and esi, r15d
    rsi = t134;

    // 0x181002a89: shl r15, 0x2a
    r15 = t135;

    // 0x181002a8d: or r12, r15
    r12 = t136;

    // 0x181002a90: mov rax, r9
    rax = v4588;

    // 0x181002a97: shr rcx, 0x3f
    rcx = t137;

    // 0x181002a9b: xor ecx, eax
    rcx = t138;

    // 0x181002ab7: xor dl, cl
    rdx = t139;

    // 0x181002ab9: movzx eax, dl
    rax = t140;

    // 0x181002abc: shl rax, 0x3f
    rax = t141;

    // 0x181002ac0: btr r12, 0x3f
    r12 = t142;

    // 0x181002ac5: or r12, rax
    r12 = t143;

    // 0x181002ad2: mov rdx, r12
    rdx = v4904;

    // 0x181002ad5: xor rdx, rax
    rdx = t144;

    // 0x181002ad8: imul rdx, rax
    rdx = t145;

    // 0x181002adc: mov rcx, rdx
    rcx = v4922;

    // 0x181002adf: shr rcx, 0x3c
    rcx = t146;

    // 0x181002ae3: mov rsi, rdx
    rsi = v4922;

    // 0x181002ae6: shr rsi, 0x20
    rsi = t147;

    // 0x181002aea: shr rsi, cl
    rsi = t148;

    // 0x181002aed: xor rsi, rdx
    rsi = t149;

    // 0x181002af0: imul rsi, rax
    rsi = t150;

    // 0x181002afe: mov rdx, r12
    rdx = v4904;

    // 0x181002b01: xor rdx, rax
    rdx = t151;

    // 0x181002b04: imul rdx, rax
    rdx = t152;

    // 0x181002b08: mov rcx, rdx
    rcx = v4973;

    // 0x181002b0b: shr rcx, 0x3c
    rcx = t153;

    // 0x181002b0f: mov r8, rdx
    r8 = v4973;

    // 0x181002b12: shr r8, 0x20
    r8 = t154;

    // 0x181002b16: shr r8, cl
    r8 = t155;

    // 0x181002b19: xor r8, rdx
    r8 = t156;

    // 0x181002b1c: imul r8, rax
    r8 = t157;

    // 0x181002b20: xor r8, rsi
    r8 = t158;

    // 0x181002b2d: add rax, r8
    rax = t159;

    // 0x181002b30: mov r9, rax
    r9 = v5022;

    // 0x181002b44: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3460;

    // 0x181002b48: mov r11, rdx
    r11 = v5045;

    // 0x181002b4b: xor r11, r8
    r11 = v5043;

    // 0x181002b52: mov rcx, r11
    rcx = v5056;

    // 0x181002b59: mov r10, r11
    r10 = v5056;

    // 0x181002b6d: mov rbx, rdx
    rbx = v5045;

    // 0x181002b70: mov r14, rdx
    r14 = v5045;

    // 0x181002b73: xor rbx, rax
    rbx = v5085;

    // 0x181002b7a: mov rcx, rbx
    rcx = v5098;

    // 0x181002b81: mov rdx, rbx
    rdx = v5098;

    // 0x181002bb3: mov r10, r14
    r10 = v5089;

    // 0x181002bb6: xor r10, rax
    r10 = v5165;

    // 0x181002bbd: mov rcx, r10
    rcx = v5176;

    // 0x181002bc4: mov r11, r10
    r11 = v5176;

    // 0x181002be5: mov rbx, rax
    rbx = v5225;

    // 0x181002bf2: mov r10, r14
    r10 = v5089;

    // 0x181002bf5: xor r10, rax
    r10 = v5234;

    // 0x181002bfc: mov rcx, r10
    rcx = v5245;

    // 0x181002c03: mov r11, r10
    r11 = v5245;

    // 0x181002c0a: shr r11, cl
    r11 = v5260;

    // 0x181002c49: mov r8, r12
    r8 = v4904;

    // 0x181002c4c: xor r8, rax
    r8 = t160;

    // 0x181002c4f: imul r8, rax
    r8 = t161;

    // 0x181002c53: mov rcx, r8
    rcx = v5362;

    // 0x181002c56: shr rcx, 0x3c
    rcx = t162;

    // 0x181002c5a: mov r10, r8
    r10 = v5362;

    // 0x181002c5d: shr r10, 0x20
    r10 = t163;

    // 0x181002c61: shr r10, cl
    r10 = t164;

    // 0x181002c64: xor r10, r8
    r10 = t165;

    // 0x181002c67: imul r10, rax
    r10 = t166;

    // 0x181002c6b: xor r10, rsi
    r10 = t167;

    // 0x181002c80: setne r8b
    r8 = t168;

    // 0x181002c8b: sete cl
    rcx = t169;

    // 0x181002c8e: mov r11, rcx
    r11 = v5446;

    // 0x181002ca2: mov r8, r12
    r8 = v4904;

    // 0x181002ca5: xor r8, rax
    r8 = t170;

    // 0x181002ca8: imul r8, rax
    r8 = t171;

    // 0x181002cac: mov rcx, r8
    rcx = v5472;

    // 0x181002caf: shr rcx, 0x3c
    rcx = t172;

    // 0x181002cb3: mov r10, r8
    r10 = v5472;

    // 0x181002cb6: shr r10, 0x20
    r10 = t173;

    // 0x181002cba: shr r10, cl
    r10 = t174;

    // 0x181002cbd: xor r10, r8
    r10 = t175;

    // 0x181002cc0: imul r10, rax
    r10 = t176;

    // 0x181002cc4: xor r10, rsi
    r10 = t177;

    // 0x181002cd6: setne cl
    rcx = t178;

    // 0x181002cdc: sete bl
    rbx = t179;

    // 0x181002ce9: mov r8, r12
    r8 = v4904;

    // 0x181002cec: xor r8, rax
    r8 = t180;

    // 0x181002cef: imul r8, rax
    r8 = t181;

    // 0x181002cf3: mov rcx, r8
    rcx = v5558;

    // 0x181002cf6: shr rcx, 0x3c
    rcx = t182;

    // 0x181002cfa: mov r10, r8
    r10 = v5558;

    // 0x181002cfd: shr r10, 0x20
    r10 = t183;

    // 0x181002d01: shr r10, cl
    r10 = t184;

    // 0x181002d04: xor r10, r8
    r10 = t185;

    // 0x181002d07: imul r10, rax
    r10 = t186;

    // 0x181002d0b: xor r10, rsi
    r10 = t187;

    // 0x181002d0e: and bl, dl
    rbx = t188;

    // 0x181002d13: mov edx, ebx
    rdx = t189;

    // 0x181002d15: and dl, r11b
    rdx = t190;

    // 0x181002d29: setne sil
    rsi = t191;

    // 0x181002d30: sete cl
    rcx = t192;

    // 0x181002d33: mov ebx, ecx
    rbx = t193;

    // 0x181002d42: mov r8, r14
    r8 = v5089;

    // 0x181002d45: xor r8, rax
    r8 = v5671;

    // 0x181002d4c: mov rcx, r8
    rcx = v5682;

    // 0x181002d53: mov rsi, r8
    rsi = v5682;

    // 0x181002d6e: mov r10, r14
    r10 = v5089;

    // 0x181002d71: xor r10, r8
    r10 = v5722;

    // 0x181002d78: mov rcx, r10
    rcx = v5733;

    // 0x181002d7f: mov rax, r10
    rax = v5733;

    // 0x181002d90: movzx ecx, dl
    rcx = t194;

    // 0x181002d93: and ecx, ebx
    rcx = t195;

    // 0x181002d99: lea r8, [r9 + rdi]
    r8 = t196;

    // 0x181002d9d: imul r8, rcx
    r8 = t197;

    // 0x181002da1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3844;

    // 0x181002daf: mov r9, qword ptr [rbp - 0x50]
    r9 = v2875;

    // 0x181002db6: sub rdi, r8
    rdi = t198;

    // 0x181002db9: mov r10, r8
    r10 = v5798;

    // 0x181002dcd: add r13, rdi
    r13 = t199;

    // 0x181002dd7: imul r13, rcx
    r13 = v5851;

    // 0x181002df0: mov r11, rdx
    r11 = v5900;

    // 0x181002e04: mov rsi, r14
    rsi = v5089;

    // 0x181002e07: xor rsi, rdx
    rsi = v5915;

    // 0x181002e0e: mov rcx, rsi
    rcx = v5926;

    // 0x181002e15: mov r8, rsi
    r8 = v5926;

    // 0x181002e36: sete r15b
    r15 = t200;

    // 0x181002e48: mov rsi, r14
    rsi = v5089;

    // 0x181002e4b: xor rsi, rdx
    rsi = v5989;

    // 0x181002e52: mov rcx, rsi
    rcx = v6000;

    // 0x181002e59: mov r8, rsi
    r8 = v6000;

    // 0x181002e98: mov rsi, r14
    rsi = v5089;

    // 0x181002e9b: xor rsi, rdx
    rsi = v6091;

    // 0x181002ea2: mov rcx, rsi
    rcx = v6102;

    // 0x181002ea9: mov r9, rsi
    r9 = v6102;

    // 0x181002ebd: sub r9, qword ptr [rbp - 0x58]
    r9 = t201;

    // 0x181002ec8: mov rax, qword ptr [rbp - 0x28]
    rax = v4526;

    // 0x181002ecc: lea rsi, [rax + r10]
    rsi = t202;

    // 0x181002ed0: mov rax, r9
    rax = v6149;

    // 0x181002ed3: sub rax, rsi
    rax = t203;

    // 0x181002ed6: sub rax, r13
    rax = t204;

    // 0x181002ee3: add r9, rax
    r9 = t205;

    // 0x181002ef7: lea rax, [r9 + r13]
    rax = v5872;

    // 0x181002f02: sub rdi, rax
    rdi = t206;

    // 0x181002f0f: mov r15, r14
    r15 = v5089;

    // 0x181002f12: xor r15, rax
    r15 = v6245;

    // 0x181002f19: mov rcx, r15
    rcx = v6256;

    // 0x181002f20: mov rbx, r15
    rbx = v6256;

    // 0x181002f34: add r8, rdi
    r8 = t207;

    // 0x181002f48: mov r15, r14
    r15 = v5089;

    // 0x181002f4b: xor r15, rdi
    r15 = v6306;

    // 0x181002f52: mov rcx, r15
    rcx = v6317;

    // 0x181002f59: mov rdx, r15
    rdx = v6317;

    // 0x181002f84: mov rax, r14
    rax = v5089;

    // 0x181002f87: xor rax, rbx
    rax = v6373;

    // 0x181002f8e: mov rcx, rax
    rcx = v6384;

    // 0x181002f95: mov r15, rax
    r15 = v6384;

    // 0x181002fb6: mov r10, qword ptr [rbp - 0x90]
    r10 = v3658;

    // 0x181002fde: mov r15, r14
    r15 = v5089;

    // 0x181002fe1: xor r15, rax
    r15 = v6477;

    // 0x181002fe8: mov rcx, r15
    rcx = v6488;

    // 0x181002fef: mov rdi, r15
    rdi = v6488;

    // 0x181003024: mov rdi, r14
    rdi = v5089;

    // 0x181003027: xor rdi, rax
    rdi = v6561;

    // 0x18100302e: mov rcx, rdi
    rcx = v6572;

    // 0x181003035: mov r11, rdi
    r11 = v6572;

    // 0x181003049: mov r14, qword ptr [rbp - 0x98]
    r14 = v4588;

    // 0x181003050: mov r15, qword ptr [rbp - 0x48]
    r15 = v3911;

    // 0x181003062: mov rax, r11
    rax = v6629;

    // 0x181003065: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4182;

    // 0x181003069: sub rax, rdx
    rax = t208;

    // 0x18100306c: sub rax, qword ptr [rbp - 0x28]
    rax = t209;

    // 0x181003070: sub rax, qword ptr [rbp - 0xd0]
    rax = t210;

    // 0x181003077: sub rax, r13
    rax = t211;

    // 0x18100307a: sub rax, r9
    rax = v6664;

    // 0x18100307d: sub rax, r8
    rax = v6672;

    // 0x18100308a: add rcx, rax
    rcx = t212;

    // 0x181003093: mov rax, qword ptr [rbp - 0xc0]
    rax = v3369;

    // 0x18100309a: add rax, rdx
    rax = t213;

    // 0x1810030a1: add rsi, rax
    rsi = t214;

    // 0x1810030a4: add rsi, qword ptr [rbp - 0xd8]
    rsi = t215;

    // 0x1810030ab: add rsi, r8
    rsi = v6736;

    // 0x1810030b8: add rax, rsi
    rax = t216;

    // 0x1810030bf: mov r14, r10
    r14 = v6700;

    // 0x1810030c2: add rax, rcx
    rax = v6754;

    // 0x1810030c5: mov r15, rax
    r15 = v6768;

    // 0x1810030d6: mov r13, qword ptr [rbp - 0x40]
    r13 = v3844;

    // 0x1810030ea: mov eax, dword ptr [rbp - 0x1c]
    rax = t217;

    // 0x1810030ed: and al, byte ptr [rbp - 0x38]
    rax = t218;

    // 0x1810030f0: movzx esi, al
    rsi = t219;

    // 0x1810030f3: and esi, dword ptr [rbp - 0x20]
    rsi = t220;

    // 0x1810030f6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2813;

    // 0x1810030fa: imul rsi, rcx
    rsi = t221;

    // 0x181003108: imul r8, rsi
    r8 = t222;

    // 0x18100310c: mov rax, r8
    rax = v6840;

    // 0x18100310f: sub rax, rcx
    rax = t223;

    // 0x18100311c: mov rbx, r12
    rbx = v4904;

    // 0x18100311f: xor rbx, r9
    rbx = t224;

    // 0x181003122: imul rbx, r9
    rbx = t225;

    // 0x181003126: mov rcx, rbx
    rcx = v6865;

    // 0x181003129: shr rcx, 0x3c
    rcx = t226;

    // 0x18100312d: mov r10, rbx
    r10 = v6865;

    // 0x181003130: shr r10, 0x20
    r10 = t227;

    // 0x181003134: shr r10, cl
    r10 = t228;

    // 0x181003137: add rdx, rax
    rdx = t229;

    // 0x18100313a: imul rdx, qword ptr [rbp - 0x118]
    rdx = v6894;

    // 0x181003142: xor r10, rbx
    r10 = t230;

    // 0x181003145: imul r10, r9
    r10 = t231;

    // 0x181003153: xor r12, r9
    r12 = t232;

    // 0x181003156: imul r12, r9
    r12 = t233;

    // 0x18100315a: mov rcx, r12
    rcx = v6926;

    // 0x18100315d: shr rcx, 0x3c
    rcx = t234;

    // 0x181003161: mov rbx, r12
    rbx = v6926;

    // 0x181003164: shr rbx, 0x20
    rbx = t235;

    // 0x181003168: shr rbx, cl
    rbx = t236;

    // 0x18100316b: xor rbx, r12
    rbx = t237;

    // 0x18100316e: imul rbx, r9
    rbx = t238;

    // 0x181003172: xor rbx, r10
    rbx = t239;

    // 0x18100317f: xor rcx, rbx
    rcx = t240;

    // 0x181003182: mov r9, rsi
    r9 = v6834;

    // 0x18100318f: imul r9, rsi
    r9 = t241;

    // 0x181003196: imul rsi, rcx
    rsi = t242;

    // 0x18100319a: sub rax, rdx
    rax = t243;

    // 0x1810031a7: add rcx, rax
    rcx = t244;

    // 0x1810031aa: add rcx, rsi
    rcx = t245;

    // 0x1810031ad: imul rcx, qword ptr [rbp - 0x18]
    rcx = t246;

    // 0x1810031b2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6202;

    // 0x1810031b9: or rsi, qword ptr [rbp - 0x80]
    rsi = v6451;

    // 0x1810031bd: mov rdi, rsi
    rdi = v7033;

    // 0x1810031c0: mov r12, r14
    r12 = v6766;

    // 0x1810031c3: or rdi, r14
    rdi = v6766;

    // 0x1810031c6: mov r10, rdi
    r10 = v7044;

    // 0x1810031c9: or r10, qword ptr [rbp - 0x10]
    r10 = v5859;

    // 0x1810031cd: sub r8, rdx
    r8 = t247;

    // 0x1810031d0: sub r8, rcx
    r8 = t248;

    // 0x1810031d3: imul r8, r10
    r8 = v7068;

    // 0x1810031d7: add r9, qword ptr [rbp - 0x30]
    r9 = t249;

    // 0x1810031db: add r9, rdx
    r9 = t250;

    // 0x1810031de: add r9, rcx
    r9 = t251;

    // 0x1810031e1: add r9, r8
    r9 = t252;

    // 0x1810031e4: mov r14, qword ptr [rbp - 0x110]
    r14 = v2673;

    // 0x1810031f8: mov rax, qword ptr [rbp - 0x138]
    rax = v3395;

    // 0x18100320c: or rcx, rdx
    rcx = v7136;

    // 0x181003212: mov r10, qword ptr [rbp - 0x140]
    r10 = v3382;

    // 0x181003219: mov rdx, r10
    rdx = v7164;

    // 0x181003223: mov bl, byte ptr [rbp - 4]
    rbx = t253;

    // 0x181003226: mov r15b, byte ptr [rbp - 1]
    r15 = t254;

    // 0x18100322a: or bl, r15b
    rbx = t255;

    // 0x181003235: or r8, r12
    r8 = v7200;

    // 0x181003238: imul rdx, r8
    rdx = v7168;

    // 0x18100323c: imul rax, r8
    rax = v7156;

    // 0x18100324e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3475;

    // 0x181003255: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3421;

    // 0x18100325c: sub rdx, rax
    rdx = v7262;

    // 0x18100325f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3408;

    // 0x181003266: mov r9, qword ptr [rbp - 0x148]
    r9 = v3462;

    // 0x18100326d: sbb rcx, r9
    rcx = v7272;

    // 0x181003278: add rdx, rax
    rdx = v7260;

    // 0x181003290: mov r10, r13
    r10 = v6791;

    // 0x181003296: mov rax, qword ptr [rbp - 0x160]
    rax = v3434;

    // 0x18100329d: sub rax, rcx
    rax = t256;

    // 0x1810032aa: add r9, rax
    r9 = t257;

    // 0x1810032b8: mov rax, qword ptr [rbp - 0xb0]
    rax = v2845;

    // 0x1810032bf: or r8, rax
    r8 = v7372;

    // 0x1810032c2: or r8, r12
    r8 = v7042;

    // 0x1810032c5: mov r13, r12
    r13 = v7042;

    // 0x1810032c8: or r8, rsi
    r8 = v7033;

    // 0x1810032dc: add rsi, r9
    rsi = v7399;

    // 0x1810032ed: add rsi, qword ptr [rbp - 0x120]
    rsi = t258;

    // 0x181003301: mov r9, qword ptr [rbp - 0x170]
    r9 = v3331;

    // 0x181003308: sub r9, rcx
    r9 = t259;

    // 0x18100330f: add rsi, rcx
    rsi = t260;

    // 0x181003312: add r9, rsi
    r9 = v7463;

    // 0x181003326: mov r12, qword ptr [rbp - 0x168]
    r12 = v2815;

    // 0x18100332d: mov r10, qword ptr [rbp - 0x178]
    r10 = v3447;

    // 0x181003334: sub r10, r12
    r10 = t261;

    // 0x181003337: sub r10, r9
    r10 = t262;

    // 0x18100333a: mov rbx, r10
    rbx = v7511;

    // 0x181003347: add r10, rbx
    r10 = t263;

    // 0x18100335e: add rbx, r10
    rbx = v7541;

    // 0x181003368: mov r9, qword ptr [rbp - 0x180]
    r9 = v3350;

    // 0x18100336f: sub r9, rcx
    r9 = t264;

    // 0x181003376: add r9, rsi
    r9 = v7463;

    // 0x181003380: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2937;

    // 0x18100338b: mov rcx, rax
    rcx = v7372;

    // 0x181003390: mov rax, qword ptr [rbp - 0x98]
    rax = v4588;

    // 0x181003397: mov r9, qword ptr [rbp - 0x78]
    r9 = v3460;

    // 0x18100339b: sub r9, rax
    r9 = v7627;

    // 0x1810033a0: mov rdx, rcx
    rdx = v7637;

    // 0x1810033ba: mov ecx, dword ptr [rbp - 0x68]
    rcx = t265;

    // 0x1810033bd: or ecx, r8d
    rcx = t265;

    // 0x1810033c0: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5433;

    // 0x1810033c7: or r15d, dword ptr [rbp - 0x64]
    r15 = t266;

    // 0x1810033cb: or r15d, ecx
    r15 = t267;

    // 0x1810033d1: and r15d, ecx
    r15 = t268;

    // 0x1810033d4: and r15d, 1
    r15 = t269;

    // 0x1810033d8: or r15, rdi
    r15 = v7718;

    // 0x1810033df: add r15, rax
    r15 = v7625;

    // 0x1810033e2: mov eax, dword ptr [rbp - 0x20]
    rax = t270;

    // 0x1810033e5: and al, bl
    rax = t271;

    // 0x1810033e7: and al, byte ptr [rbp - 0x38]
    rax = t272;

    // 0x1810033ea: movzx eax, al
    rax = t273;

    // 0x1810033ed: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t274;

    // 0x1810033f0: and ecx, eax
    rcx = t275;

    // 0x1810033f2: mov eax, dword ptr [rbp - 0x60]
    rax = t276;

    // 0x1810033f5: and al, byte ptr [rbp - 3]
    rax = t277;

    // 0x1810033f8: movzx eax, al
    rax = t278;

    // 0x1810033fb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5446;

    // 0x181003402: and edx, eax
    rdx = t279;

    // 0x181003404: or edx, ecx
    rdx = t280;

    // 0x181003412: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5900;

    // 0x181003425: imul rcx, rdx
    rcx = t281;

    // 0x181003433: imul r8, rdx
    r8 = t282;

    // 0x181003441: imul rax, rdx
    rax = t283;

    // 0x18100344f: imul r10, rdx
    r10 = t284;

    // 0x18100345d: add rsi, r10
    rsi = t285;

    // 0x18100346a: adc rdx, rax
    rdx = t286;

    // 0x181003475: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3658;

    // 0x181003489: add r9, r10
    r9 = t287;

    // 0x181003496: adc r10, rax
    r10 = t288;

    // 0x18100349f: add rbx, r9
    rbx = v7898;

    // 0x1810034a2: mov rax, r10
    rax = v7908;

    // 0x1810034a5: adc rax, 0
    rax = t289;

    // 0x1810034a9: sub rbx, rsi
    rbx = v7918;

    // 0x1810034ac: sbb rax, rdx
    rax = t290;

    // 0x1810034b7: add r9, qword ptr [rbp - 0xb8]
    r9 = t291;

    // 0x1810034be: adc r10, qword ptr [rbp - 0x188]
    r10 = t292;

    // 0x1810034cc: sub r9, rsi
    r9 = v7960;

    // 0x1810034cf: sbb r10, rdx
    r10 = t293;

    // 0x1810034d2: sub r9, rbx
    r9 = v7987;

    // 0x1810034d5: sbb r10, rax
    r10 = t294;

    // 0x1810034e0: add rsi, r8
    rsi = v7843;

    // 0x1810034e3: adc rdx, rcx
    rdx = t295;

    // 0x1810034e6: add rsi, rbx
    rsi = v8027;

    // 0x1810034e9: adc rdx, rax
    rdx = t296;

    // 0x1810034ec: add rsi, r9
    rsi = v8043;

    // 0x1810034ef: adc rdx, r10
    rdx = t297;

    // 0x1810034fc: add rax, rsi
    rax = t298;

    // 0x181003509: adc rcx, rdx
    rcx = t299;

    // 0x181003524: sub rax, qword ptr [rbp - 0x58]
    rax = t300;

    // 0x181003528: imul rax, qword ptr [rbp - 0x128]
    rax = t301;

    // 0x181003530: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4202;

    // 0x181003537: sub rsi, rax
    rsi = t302;

    // 0x18100353a: mov r9, qword ptr [rbp - 0x108]
    r9 = v5022;

    // 0x181003541: add r9, rsi
    r9 = t303;

    // 0x181003544: imul r9, qword ptr [rbp - 0x18]
    r9 = t304;

    // 0x181003549: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6149;

    // 0x181003550: sub r8, rax
    r8 = t305;

    // 0x181003553: sub r8, r9
    r8 = t306;

    // 0x181003560: add rdx, r8
    rdx = t307;

    // 0x181003566: add r11, rsi
    r11 = t308;

    // 0x181003569: mov rcx, rsi
    rcx = v8133;

    // 0x18100356c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3369;

    // 0x181003573: sub rcx, r8
    rcx = t309;

    // 0x181003576: add rcx, qword ptr [rbp - 0x30]
    rcx = t310;

    // 0x18100357a: mov r10, qword ptr [rbp - 0x88]
    r10 = v6202;

    // 0x181003585: sub rcx, rdx
    rcx = v8211;

    // 0x181003588: sub rcx, r9
    rcx = t311;

    // 0x181003595: add rsi, rcx
    rsi = t312;

    // 0x181003598: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6451;

    // 0x1810035a0: sub r11, rdx
    r11 = v8191;

    // 0x1810035a3: sub r11, r9
    r11 = t313;

    // 0x1810035a6: sub r11, rsi
    r11 = v8265;

    // 0x1810035b3: add rcx, r11
    rcx = t314;

    // 0x1810035b6: add rax, qword ptr [rbp - 0x28]
    rax = t315;

    // 0x1810035ba: add rax, r9
    rax = t316;

    // 0x1810035bd: add rax, rdx
    rax = v8299;

    // 0x1810035c0: add rax, rsi
    rax = v8307;

    // 0x1810035cd: add rdx, rax
    rdx = t317;

    // 0x1810035d4: add rdx, rcx
    rdx = v8325;

    // 0x1810035e9: mov rcx, r8
    rcx = v8201;

    // 0x18100360d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5859;

    // 0x181003611: imul rax, rdx
    rax = v8398;

    // 0x18100361f: imul rcx, rdx
    rcx = v8406;

    // 0x181003634: sub rcx, rdx
    rcx = v8408;

    // 0x181003648: sub rcx, rsi
    rcx = v8426;

    // 0x18100365f: add rax, rdx
    rax = v8470;

    // 0x181003662: add rax, rsi
    rax = v8478;

    // 0x181003665: add rax, r8
    rax = v8486;

    // 0x181003675: add rcx, qword ptr [rbp - 0x48]
    rcx = t318;

    // 0x181003679: mov r12, r14
    r12 = v7112;

    // 0x181003683: pop rbp
    rbp = v2057;

    // 0x18039754c: mov rsp, r12
    rsp = v8520;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7104;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7411;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7471;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7553;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7586;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7736;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180291f30: mov rax, rcx
    rax = v8562;

    // 0x180292074: cmovbe r9, rcx
    r9 = t319;

    // 0x180292434: mov r11, r9
    r11 = v8702;

    // 0x180390143: pop rax
    rax = v8626;

    // 0x18039025e: pop rbx
    rbx = v8582;

    // 0x18039025f: pop rax
    rax = v8916;

    // 0x1803901b4: pop rax
    rax = v9043;

    // 0x180222b1b: mov rax, qword ptr [r12]
    rax = v9470;

    // 0x1816c82ae: mov rbp, rsp
    rbp = v9584;

    // 0x1816c82b8: mov rax, qword ptr [r12]
    rax = v9503;

    // 0x1816c82c0: mov r9, qword ptr [r12 + 8]
    r9 = v8548;

    // 0x1816c82c5: mov rax, qword ptr [r12 + 0x38]
    rax = v8554;

    // 0x1816c82d1: mov rax, qword ptr [r12 + 0x50]
    rax = v9027;

    // 0x1816c82dd: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v9545;

    // 0x1816c8306: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8574;

    // 0x1816c8315: mov rcx, r13
    rcx = v9679;

    // 0x1816c8318: sub rcx, r8
    rcx = t320;

    // 0x1816c831b: mov rax, rcx
    rax = v9683;

    // 0x1816c831e: sub rax, rdx
    rax = t321;

    // 0x1816c832b: add rdi, rax
    rdi = t322;

    // 0x1816c8332: add rdx, r8
    rdx = t323;

    // 0x1816c833c: add rdx, rdi
    rdx = v9715;

    // 0x1816c8359: mov rax, qword ptr [r12 + 0x178]
    rax = v8604;

    // 0x1816c8361: add rax, qword ptr [r12 + 0x138]
    rax = t324;

    // 0x1816c8369: xor rdi, qword ptr [r12 + 0x120]
    rdi = t325;

    // 0x1816c8375: mov r10, qword ptr [r12 + 0xc0]
    r10 = v9191;

    // 0x1816c837d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v8702;

    // 0x1816c838c: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v8584;

    // 0x1816c839b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v9204;

    // 0x1816c83d4: mov r14, qword ptr [r12 + 0x78]
    r14 = v8562;

    // 0x1816c83d9: mov rbx, qword ptr [r12 + 0x80]
    rbx = v8564;

    // 0x1816c83fc: add rdx, rax
    rdx = t326;

    // 0x1816c83ff: mov rax, r13
    rax = v9679;

    // 0x1816c8402: sub rax, rdx
    rax = t327;

    // 0x1816c840f: add rdi, rax
    rdi = t328;

    // 0x1816c8416: add rdi, rdx
    rdi = v9895;

    // 0x1816c8438: sub rcx, rdx
    rcx = t329;

    // 0x1816c8445: add rax, rcx
    rax = t330;

    // 0x1816c844c: add rdx, r8
    rdx = t331;

    // 0x1816c844f: add rdx, rax
    rdx = v9981;

    // 0x1816c84a6: add r14, rax
    r14 = t332;

    // 0x1816c84ba: mov r14, r13
    r14 = v9679;

    // 0x1816c84c3: mov rsi, rdi
    rsi = v10145;

    // 0x1816c84d3: mov rdi, r9
    rdi = v9619;

    // 0x1816c84d6: xor rdi, rax
    rdi = t333;

    // 0x1816c84d9: imul rdi, rax
    rdi = t334;

    // 0x1816c84dd: mov rcx, rdi
    rcx = v10174;

    // 0x1816c84e0: shr rcx, 0x3c
    rcx = t335;

    // 0x1816c84e4: mov r8, rdi
    r8 = v10174;

    // 0x1816c84e7: shr r8, 0x20
    r8 = t336;

    // 0x1816c84eb: shr r8, cl
    r8 = t337;

    // 0x1816c84ff: xor r8, rdi
    r8 = t338;

    // 0x1816c8502: imul r8, rax
    r8 = t339;

    // 0x1816c8510: mov rdi, r9
    rdi = v9619;

    // 0x1816c8513: xor rdi, rax
    rdi = t340;

    // 0x1816c8516: imul rdi, rax
    rdi = t341;

    // 0x1816c851a: mov rcx, rdi
    rcx = v10246;

    // 0x1816c851d: shr rcx, 0x3c
    rcx = t342;

    // 0x1816c8521: mov rdx, rdi
    rdx = v10246;

    // 0x1816c8524: shr rdx, 0x20
    rdx = t343;

    // 0x1816c8528: shr rdx, cl
    rdx = t344;

    // 0x1816c852b: xor rdx, rdi
    rdx = t345;

    // 0x1816c852e: imul rdx, rax
    rdx = t346;

    // 0x1816c8532: xor r8, rdx
    r8 = t347;

    // 0x1816c853f: add r10, r8
    r10 = t348;

    // 0x1816c854c: mov rbx, r9
    rbx = v9619;

    // 0x1816c854f: xor rbx, rax
    rbx = t349;

    // 0x1816c8552: imul rbx, rax
    rbx = t350;

    // 0x1816c8556: mov rcx, rbx
    rcx = v10314;

    // 0x1816c8559: shr rcx, 0x3c
    rcx = t351;

    // 0x1816c855d: mov r8, rbx
    r8 = v10314;

    // 0x1816c8560: shr r8, 0x20
    r8 = t352;

    // 0x1816c8564: shr r8, cl
    r8 = t353;

    // 0x1816c8567: xor r8, rbx
    r8 = t354;

    // 0x1816c856a: imul r8, rax
    r8 = t355;

    // 0x1816c856e: xor r8, rdx
    r8 = t356;

    // 0x1816c857b: mov rbx, r9
    rbx = v9619;

    // 0x1816c857e: xor rbx, rax
    rbx = t357;

    // 0x1816c8581: imul rbx, rax
    rbx = t358;

    // 0x1816c8585: mov rcx, rbx
    rcx = v10372;

    // 0x1816c8588: shr rcx, 0x3c
    rcx = t359;

    // 0x1816c858c: mov r15, rbx
    r15 = v10372;

    // 0x1816c858f: shr r15, 0x20
    r15 = t360;

    // 0x1816c8593: shr r15, cl
    r15 = t361;

    // 0x1816c85a0: xor rcx, r8
    rcx = t362;

    // 0x1816c85a3: xor r15, rbx
    r15 = t363;

    // 0x1816c85a6: imul r15, rax
    r15 = t364;

    // 0x1816c85aa: xor r15, rdx
    r15 = t365;

    // 0x1816c85b7: xor rax, r15
    rax = t366;

    // 0x1816c85ba: sub r14, qword ptr [rbp - 8]
    r14 = v10135;

    // 0x1816c85ce: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9647;

    // 0x1816c85e7: or rax, rcx
    rax = t367;

    // 0x1816c85ea: sete bl
    rbx = t368;

    // 0x1816c85f7: mov rsi, r9
    rsi = v9619;

    // 0x1816c85fa: xor rsi, rax
    rsi = t369;

    // 0x1816c85fd: imul rsi, rax
    rsi = t370;

    // 0x1816c8601: mov rcx, rsi
    rcx = v10530;

    // 0x1816c8604: shr rcx, 0x3c
    rcx = t371;

    // 0x1816c8608: mov r8, rsi
    r8 = v10530;

    // 0x1816c860b: shr r8, 0x20
    r8 = t372;

    // 0x1816c860f: shr r8, cl
    r8 = t373;

    // 0x1816c8612: xor r8, rsi
    r8 = t374;

    // 0x1816c8615: imul r8, rax
    r8 = t375;

    // 0x1816c8619: xor r8, rdx
    r8 = t376;

    // 0x1816c862e: sete al
    rax = t377;

    // 0x1816c8631: and eax, ebx
    rax = t378;

    // 0x1816c8633: mov r15, rax
    r15 = v10592;

    // 0x1816c8647: mov rax, r9
    rax = v9619;

    // 0x1816c864a: xor rax, rdi
    rax = t379;

    // 0x1816c864d: imul rax, rdi
    rax = t380;

    // 0x1816c8651: mov rcx, rax
    rcx = v10623;

    // 0x1816c8654: shr rcx, 0x3c
    rcx = t381;

    // 0x1816c8658: mov rbx, rax
    rbx = v10623;

    // 0x1816c865b: shr rbx, 0x20
    rbx = t382;

    // 0x1816c865f: shr rbx, cl
    rbx = t383;

    // 0x1816c866c: mov r8, r9
    r8 = v9619;

    // 0x1816c866f: xor r8, rsi
    r8 = t384;

    // 0x1816c8672: imul r8, rsi
    r8 = t385;

    // 0x1816c8676: mov rcx, r8
    rcx = v10663;

    // 0x1816c8679: shr rcx, 0x3c
    rcx = t386;

    // 0x1816c867d: mov rdx, r8
    rdx = v10663;

    // 0x1816c8680: shr rdx, 0x20
    rdx = t387;

    // 0x1816c8684: shr rdx, cl
    rdx = t388;

    // 0x1816c8687: xor rbx, rax
    rbx = t389;

    // 0x1816c868a: imul rbx, rdi
    rbx = t390;

    // 0x1816c868e: xor rdx, r8
    rdx = t391;

    // 0x1816c8691: imul rdx, rsi
    rdx = t392;

    // 0x1816c8695: xor rbx, rdx
    rbx = t393;

    // 0x1816c86a2: xor rax, rbx
    rax = t394;

    // 0x1816c86af: mov rdi, r9
    rdi = v9619;

    // 0x1816c86b2: xor rdi, rsi
    rdi = t395;

    // 0x1816c86b5: imul rdi, rsi
    rdi = t396;

    // 0x1816c86b9: mov rcx, rdi
    rcx = v10741;

    // 0x1816c86bc: shr rcx, 0x3c
    rcx = t397;

    // 0x1816c86c0: mov r8, rdi
    r8 = v10741;

    // 0x1816c86c3: shr r8, 0x20
    r8 = t398;

    // 0x1816c86c7: shr r8, cl
    r8 = t399;

    // 0x1816c86ca: xor r8, rdi
    r8 = t400;

    // 0x1816c86cd: imul r8, rsi
    r8 = t401;

    // 0x1816c86d1: xor r8, rdx
    r8 = t402;

    // 0x1816c86de: xor rbx, r8
    rbx = t403;

    // 0x1816c86eb: mov rdi, r9
    rdi = v9619;

    // 0x1816c86ee: xor rdi, rsi
    rdi = t404;

    // 0x1816c86f1: imul rdi, rsi
    rdi = t405;

    // 0x1816c86f5: mov rcx, rdi
    rcx = v10808;

    // 0x1816c86f8: shr rcx, 0x3c
    rcx = t406;

    // 0x1816c86fc: mov r8, rdi
    r8 = v10808;

    // 0x1816c86ff: shr r8, 0x20
    r8 = t407;

    // 0x1816c8703: shr r8, cl
    r8 = t408;

    // 0x1816c8706: or rbx, rax
    rbx = t409;

    // 0x1816c8709: xor r8, rdi
    r8 = t410;

    // 0x1816c870c: imul r8, rsi
    r8 = t411;

    // 0x1816c8710: xor r8, rdx
    r8 = t412;

    // 0x1816c871d: xor rax, r8
    rax = t413;

    // 0x1816c8720: imul r10, r15
    r10 = t414;

    // 0x1816c8724: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9647;

    // 0x1816c873b: sub r8, r10
    r8 = t415;

    // 0x1816c8742: or rax, rbx
    rax = t416;

    // 0x1816c874a: sete al
    rax = t417;

    // 0x1816c8750: mov r11, rax
    r11 = v10922;

    // 0x1816c8761: xor r9, rax
    r9 = t418;

    // 0x1816c8764: imul r9, rax
    r9 = t419;

    // 0x1816c8768: mov rcx, r9
    rcx = v10951;

    // 0x1816c876b: shr rcx, 0x3c
    rcx = t420;

    // 0x1816c876f: mov rsi, r9
    rsi = v10951;

    // 0x1816c8772: shr rsi, 0x20
    rsi = t421;

    // 0x1816c8776: shr rsi, cl
    rsi = t422;

    // 0x1816c8779: xor rsi, r9
    rsi = t423;

    // 0x1816c877c: imul rsi, rax
    rsi = t424;

    // 0x1816c8780: xor rsi, rdx
    rsi = t425;

    // 0x1816c8783: add r8, r10
    r8 = v10871;

    // 0x1816c8786: sub rsi, r8
    rsi = t426;

    // 0x1816c8797: add r12, rsi
    r12 = t427;

    // 0x1816c87ad: mov r11, rdi
    r11 = v10875;

    // 0x1816c87bd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9817;

    // 0x1816c87c1: mov r9, rdi
    r9 = v11062;

    // 0x1816c87c4: xor r9, rdx
    r9 = t428;

    // 0x1816c87c7: imul r9, rdx
    r9 = t429;

    // 0x1816c87cb: mov rcx, r9
    rcx = v11073;

    // 0x1816c87ce: shr rcx, 0x3c
    rcx = t430;

    // 0x1816c87d2: mov rsi, r9
    rsi = v11073;

    // 0x1816c87d5: shr rsi, 0x20
    rsi = t431;

    // 0x1816c87d9: shr rsi, cl
    rsi = t432;

    // 0x1816c87e6: sub r14, r8
    r14 = t433;

    // 0x1816c87e9: sub r14, r12
    r14 = v11104;

    // 0x1816c87ec: xor rsi, r9
    rsi = t434;

    // 0x1816c87ef: imul rsi, rdx
    rsi = t435;

    // 0x1816c87fd: mov r9, rdi
    r9 = v11062;

    // 0x1816c8800: xor r9, rdx
    r9 = t436;

    // 0x1816c8803: imul r9, rdx
    r9 = t437;

    // 0x1816c8807: mov rcx, r9
    rcx = v11142;

    // 0x1816c880a: shr rcx, 0x3c
    rcx = t438;

    // 0x1816c880e: mov r10, r9
    r10 = v11142;

    // 0x1816c8811: shr r10, 0x20
    r10 = t439;

    // 0x1816c8815: shr r10, cl
    r10 = t440;

    // 0x1816c8818: xor r10, r9
    r10 = t441;

    // 0x1816c881b: imul r10, rdx
    r10 = t442;

    // 0x1816c8832: xor r10, rsi
    r10 = t443;

    // 0x1816c8845: mov rax, qword ptr [rbp - 8]
    rax = v9937;

    // 0x1816c8849: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10445;

    // 0x1816c8855: sete r15b
    r15 = t444;

    // 0x1816c8863: mov r10, rdi
    r10 = v11062;

    // 0x1816c8866: xor r10, r9
    r10 = t445;

    // 0x1816c8869: imul r10, r9
    r10 = t446;

    // 0x1816c886d: mov rcx, r10
    rcx = v11269;

    // 0x1816c8870: shr rcx, 0x3c
    rcx = t447;

    // 0x1816c8874: mov r11, r10
    r11 = v11269;

    // 0x1816c8877: shr r11, 0x20
    r11 = t448;

    // 0x1816c887b: shr r11, cl
    r11 = t449;

    // 0x1816c8888: mov rax, qword ptr [rbp - 0x18]
    rax = v9989;

    // 0x1816c8890: mov rax, qword ptr [rbp - 0x60]
    rax = v10059;

    // 0x1816c8894: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10460;

    // 0x1816c889e: xor r11, r10
    r11 = t450;

    // 0x1816c88a1: imul r11, r9
    r11 = t451;

    // 0x1816c88a5: xor r11, rsi
    r11 = t452;

    // 0x1816c88b5: sete dl
    rdx = t453;

    // 0x1816c88c5: mov r10, rdi
    r10 = v11062;

    // 0x1816c88c8: xor r10, r9
    r10 = t454;

    // 0x1816c88cb: imul r10, r9
    r10 = t455;

    // 0x1816c88cf: mov rcx, r10
    rcx = v11371;

    // 0x1816c88d2: shr rcx, 0x3c
    rcx = t456;

    // 0x1816c88d6: mov r11, r10
    r11 = v11371;

    // 0x1816c88d9: shr r11, 0x20
    r11 = t457;

    // 0x1816c88dd: shr r11, cl
    r11 = t458;

    // 0x1816c88e0: mov rax, qword ptr [rbp - 0x58]
    rax = v9789;

    // 0x1816c88e4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10205;

    // 0x1816c88eb: mov rax, qword ptr [rbp - 0x68]
    rax = v9771;

    // 0x1816c88f4: xor r11, r10
    r11 = t459;

    // 0x1816c88f7: imul r11, r9
    r11 = t460;

    // 0x1816c88fb: mov r13d, r15d
    r13 = t461;

    // 0x1816c88fe: and r13b, dl
    r13 = t462;

    // 0x1816c8901: and r13b, bl
    r13 = t463;

    // 0x1816c8904: xor r11, rsi
    r11 = t464;

    // 0x1816c8917: sete r10b
    r10 = t465;

    // 0x1816c8925: xor rdi, r11
    rdi = t466;

    // 0x1816c8928: imul rdi, r11
    rdi = t467;

    // 0x1816c892c: mov rcx, rdi
    rcx = v11488;

    // 0x1816c892f: shr rcx, 0x3c
    rcx = t468;

    // 0x1816c8933: mov rdx, rdi
    rdx = v11488;

    // 0x1816c8936: shr rdx, 0x20
    rdx = t469;

    // 0x1816c893a: shr rdx, cl
    rdx = t470;

    // 0x1816c893d: xor rdx, rdi
    rdx = t471;

    // 0x1816c8940: imul rdx, r11
    rdx = t472;

    // 0x1816c8944: xor rdx, rsi
    rdx = t473;

    // 0x1816c8947: mov rcx, rdx
    rcx = v11528;

    // 0x1816c894a: sub rcx, r8
    rcx = t474;

    // 0x1816c894d: sub rcx, r12
    rcx = v11537;

    // 0x1816c8950: sub rcx, r14
    rcx = v11545;

    // 0x1816c895d: add r9, rcx
    r9 = t475;

    // 0x1816c8960: add r8, qword ptr [rbp - 0x70]
    r8 = t476;

    // 0x1816c8964: add r8, r12
    r8 = v11571;

    // 0x1816c8967: add r8, r14
    r8 = v11579;

    // 0x1816c8974: add rax, r8
    rax = t477;

    // 0x1816c8982: add rax, r9
    rax = v11597;

    // 0x1816c8989: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9621;

    // 0x1816c8990: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9677;

    // 0x1816c8997: sub rcx, r8
    rcx = t478;

    // 0x1816c899a: mov r9, r14
    r9 = v11607;

    // 0x1816c899d: or r9, qword ptr [rbp - 0x30]
    r9 = v11198;

    // 0x1816c89a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10879;

    // 0x1816c89a5: or rdi, qword ptr [rbp - 0x38]
    rdi = v10922;

    // 0x1816c89a9: or rdi, r9
    rdi = v11651;

    // 0x1816c89b0: add rcx, r8
    rcx = v11639;

    // 0x1816c89b3: mov r12, qword ptr [rbp - 0x78]
    r12 = v9466;

    // 0x1816c89c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10097;

    // 0x1816c89cb: add rcx, qword ptr [rbp - 0x50]
    rcx = v10205;

    // 0x1816c89d4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10116;

    // 0x1816c89e3: add rcx, qword ptr [rbp - 0x60]
    rcx = v10059;

    // 0x1816c89f9: mov rax, qword ptr [rbp - 0x20]
    rax = v9647;

    // 0x1816c8a00: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9791;

    // 0x1816c8a28: add rbx, r11
    rbx = v11801;

    // 0x1816c8a33: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9771;

    // 0x1816c8a37: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9804;

    // 0x1816c8a3e: sub r8, rcx
    r8 = t479;

    // 0x1816c8a45: add r8, rcx
    r8 = v11832;

    // 0x1816c8a50: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9817;

    // 0x1816c8a54: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11243;

    // 0x1816c8a58: sub rcx, rsi
    rcx = v11867;

    // 0x1816c8a5f: add rcx, rsi
    rcx = v11869;

    // 0x1816c8a74: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9843;

    // 0x1816c8a80: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9856;

    // 0x1816c8a87: mov r8, r13
    r8 = v11920;

    // 0x1816c8a8d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v9830;

    // 0x1816c8a9d: mov r11, rbx
    r11 = v11932;

    // 0x1816c8aa0: and r10b, byte ptr [rbp - 0x18]
    r10 = t480;

    // 0x1816c8abe: add r8, rcx
    r8 = v11904;

    // 0x1816c8ac1: adc rdi, r11
    rdi = v11958;

    // 0x1816c8afd: add rsi, rdi
    rsi = v12065;

    // 0x1816c8b0a: adc rdi, r8
    rdi = v12075;

    // 0x1816c8b27: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9634;

    // 0x1816c8b36: add rdx, r10
    rdx = t481;

    // 0x1816c8b39: sub rdx, rsi
    rdx = v12123;

    // 0x1816c8b46: add rdi, rdx
    rdi = t482;

    // 0x1816c8b4d: add rsi, qword ptr [rbp - 0x70]
    rsi = v9606;

    // 0x1816c8b5e: add rax, rdi
    rax = v12163;

    // 0x1816c8b73: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10592;

    // 0x1816c8b7a: imul rax, rdi
    rax = t483;

    // 0x1816c8b88: add rdx, rax
    rdx = t484;

    // 0x1816c8b9a: imul rdi, rsi
    rdi = t485;

    // 0x1816c8b9e: sub rax, rdx
    rax = v12194;

    // 0x1816c8ba1: add rsi, rax
    rsi = t486;

    // 0x1816c8ba9: sub rax, rsi
    rax = v12218;

    // 0x1816c8bb6: add r8, rax
    r8 = t487;

    // 0x1816c8bbd: add rdi, r10
    rdi = t488;

    // 0x1816c8bc0: add rdi, rdx
    rdi = v12260;

    // 0x1816c8bc3: add rdi, rsi
    rdi = v12268;

    // 0x1816c8bc6: add rdi, r8
    rdi = v12276;

    // 0x1816c8bd3: add rax, rdi
    rax = t489;

    // 0x1816c8bd6: add rax, qword ptr [rbp - 8]
    rax = t490;

    // 0x1816c8be1: pop rbp
    rbp = v8604;

    // 0x1803d1740: mov rsp, r12
    rsp = v11686;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8548;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11678;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11716;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11749;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8720;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8570;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8574;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11813;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9040;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11848;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x6eed0e9da4d94a4f000000e2ff410000;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8590;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8594;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0xba49d304894b00000000;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11883;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8604;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x314d0000003a1daf0f4cd88b4cd08b4c;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8628;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v11412;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v12536;

    // 0x1801a2b05: imul rdx, rax
    rdx = t491;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v12550;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t492;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v12550;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t493;

    // 0x1801a2b17: shr rbp, cl
    rbp = t494;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t495;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t496;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t497;

    // 0x1801a2b34: imul r14, rbp
    r14 = t498;

    // 0x1801a2b3f: neg r14
    r14 = t499;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t500;

    // 0x1801a2b51: neg rbx
    rbx = t501;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t502;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t503;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t504;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t505;

    // 0x1801a2b89: neg rsi
    rsi = t506;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t507;

    // 0x1801a2ba0: sub rax, r10
    rax = t508;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t516;
    *(uint8_t*)0x7fff001fee7e = t517;
    *(uint8_t*)0x7fff001fee7d = t518;
    *(uint8_t*)0x7fff001fee7c = t519;
    *(uint8_t*)0x7fff001fee7b = t520;
    *(uint8_t*)0x7fff001fee7a = t521;
    *(uint8_t*)0x7fff001fee79 = t522;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t530;
    *(uint8_t*)0x7fff001feebe = t531;
    *(uint8_t*)0x7fff001feebd = t532;
    *(uint8_t*)0x7fff001feebc = t533;
    *(uint8_t*)0x7fff001feebb = t534;
    *(uint8_t*)0x7fff001feeba = t535;
    *(uint8_t*)0x7fff001feeb9 = t536;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t537;
    *(uint8_t*)0x7fff001feec6 = t538;
    *(uint8_t*)0x7fff001feec5 = t539;
    *(uint8_t*)0x7fff001feec4 = t540;
    *(uint8_t*)0x7fff001feec3 = t541;
    *(uint8_t*)0x7fff001feec2 = t542;
    *(uint8_t*)0x7fff001feec1 = t543;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t544;
    *(uint8_t*)0x7fff001feee6 = t545;
    *(uint8_t*)0x7fff001feee5 = t546;
    *(uint8_t*)0x7fff001feee4 = t547;
    *(uint8_t*)0x7fff001feee3 = t548;
    *(uint8_t*)0x7fff001feee2 = t549;
    *(uint8_t*)0x7fff001feee1 = t550;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t551;
    *(uint8_t*)0x7fff001feefe = t552;
    *(uint8_t*)0x7fff001feefd = t553;
    *(uint8_t*)0x7fff001feefc = t554;
    *(uint8_t*)0x7fff001feefb = t555;
    *(uint8_t*)0x7fff001feefa = t556;
    *(uint8_t*)0x7fff001feef9 = t557;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t558;
    *(uint8_t*)0x7fff001fef0e = t559;
    *(uint8_t*)0x7fff001fef0d = t560;
    *(uint8_t*)0x7fff001fef0c = t561;
    *(uint8_t*)0x7fff001fef0b = t562;
    *(uint8_t*)0x7fff001fef0a = t563;
    *(uint8_t*)0x7fff001fef09 = t564;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t565;
    *(uint8_t*)0x7fff001fef36 = t566;
    *(uint8_t*)0x7fff001fef35 = t567;
    *(uint8_t*)0x7fff001fef34 = t568;
    *(uint8_t*)0x7fff001fef33 = t569;
    *(uint8_t*)0x7fff001fef32 = t570;
    *(uint8_t*)0x7fff001fef31 = t571;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t572;
    *(uint8_t*)0x7fff001fef66 = t573;
    *(uint8_t*)0x7fff001fef65 = t574;
    *(uint8_t*)0x7fff001fef64 = t575;
    *(uint8_t*)0x7fff001fef63 = t576;
    *(uint8_t*)0x7fff001fef62 = t577;
    *(uint8_t*)0x7fff001fef61 = t578;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t579;
    *(uint8_t*)0x7fff001fef7e = t580;
    *(uint8_t*)0x7fff001fef7d = t581;
    *(uint8_t*)0x7fff001fef7c = t582;
    *(uint8_t*)0x7fff001fef7b = t583;
    *(uint8_t*)0x7fff001fef7a = t584;
    *(uint8_t*)0x7fff001fef79 = t585;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t586;
    *(uint8_t*)0x7fff001fefbe = t587;
    *(uint8_t*)0x7fff001fefbd = t588;
    *(uint8_t*)0x7fff001fefbc = t589;
    *(uint8_t*)0x7fff001fefbb = t590;
    *(uint8_t*)0x7fff001fefba = t591;
    *(uint8_t*)0x7fff001fefb9 = t592;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180405bce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800757cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800757ee: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x181002453: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181002489: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3c4022efe782812f;

    // 0x18100248f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2845;

    // 0x1810024a2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3c4022efe7828130;

    // 0x1810024ab: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2875;

    // 0x1810024bb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbe94f469e563beba;

    // 0x1810024c2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x1810024d2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbe94f469e563beb9;

    // 0x1810024d9: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2937;

    // 0x18100250a: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v2815;

    // 0x181002519: mov edx, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x18100251c: and edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x18100251e: lea r8d, [r13 - 1]
    *(bytes<0>*)<sym> = t595;

    // 0x181002522: and r8d, esi
    *(bytes<0>*)<sym> = t596;

    // 0x18100252c: mov ebx, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x18100252f: and ebx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x181002534: cmp edx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x18100253b: add r9d, esi
    *(bytes<0>*)<sym> = t600;

    // 0x18100253e: add r9d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x18100254b: and r11d, esi
    *(bytes<0>*)<sym> = t602;

    // 0x181002555: mov edx, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x181002558: and edx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x18100255a: cmp ebx, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x181002563: movzx ebx, r10b
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x181002567: add r9d, esi
    *(bytes<0>*)<sym> = t608;

    // 0x18100256a: add r9d, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x181002584: and r11d, esi
    *(bytes<0>*)<sym> = t610;

    // 0x18100258a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t611;
    *(uint8_t*)0x7fff001fee06 = t612;
    *(uint8_t*)0x7fff001fee05 = t613;
    *(uint8_t*)0x7fff001fee04 = t614;
    *(uint8_t*)0x7fff001fee03 = t615;
    *(uint8_t*)0x7fff001fee02 = t616;
    *(uint8_t*)0x7fff001fee01 = t617;
    *(uint64_t*)0x7fff001fee00 = v2813;

    // 0x181002592: xor r9d, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x181002595: cmp edx, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x1810025a0: movzx r11d, bl
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x1810025b5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v3281;

    // 0x1810025e4: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t629;
    *(uint8_t*)0x7fff001fecc6 = t630;
    *(uint8_t*)0x7fff001fecc5 = t631;
    *(uint8_t*)0x7fff001fecc4 = t632;
    *(uint8_t*)0x7fff001fecc3 = t633;
    *(uint8_t*)0x7fff001fecc2 = t634;
    *(uint8_t*)0x7fff001fecc1 = t635;
    *(uint64_t*)0x7fff001fecc0 = v3331;

    // 0x1810025f3: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t636;
    *(uint8_t*)0x7fff001fecb6 = t637;
    *(uint8_t*)0x7fff001fecb5 = t638;
    *(uint8_t*)0x7fff001fecb4 = t639;
    *(uint8_t*)0x7fff001fecb3 = t640;
    *(uint8_t*)0x7fff001fecb2 = t641;
    *(uint8_t*)0x7fff001fecb1 = t642;
    *(uint64_t*)0x7fff001fecb0 = v3350;

    // 0x1810025fe: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3369;

    // 0x18100260a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3382;

    // 0x181002616: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3395;

    // 0x181002622: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3408;

    // 0x18100262e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3421;

    // 0x18100263a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t643;
    *(uint8_t*)0x7fff001fecd6 = t644;
    *(uint8_t*)0x7fff001fecd5 = t645;
    *(uint8_t*)0x7fff001fecd4 = t646;
    *(uint8_t*)0x7fff001fecd3 = t647;
    *(uint8_t*)0x7fff001fecd2 = t648;
    *(uint8_t*)0x7fff001fecd1 = t649;
    *(uint64_t*)0x7fff001fecd0 = v3434;

    // 0x181002649: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t650;
    *(uint8_t*)0x7fff001fecbe = t651;
    *(uint8_t*)0x7fff001fecbd = t652;
    *(uint8_t*)0x7fff001fecbc = t653;
    *(uint8_t*)0x7fff001fecbb = t654;
    *(uint8_t*)0x7fff001fecba = t655;
    *(uint8_t*)0x7fff001fecb9 = t656;
    *(uint64_t*)0x7fff001fecb8 = v3447;

    // 0x181002660: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3462;

    // 0x18100266f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3475;

    // 0x18100267e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x74;
    *(uint8_t*)0x7fff001fecae = 0xe9;
    *(uint8_t*)0x7fff001fecad = 0x91;
    *(uint8_t*)0x7fff001fecac = 0x82;
    *(uint8_t*)0x7fff001fecab = 0x99;
    *(uint8_t*)0x7fff001fecaa = 0x74;
    *(uint8_t*)0x7fff001feca9 = 0xaf;
    *(uint64_t*)0x7fff001feca8 = v3488;

    // 0x18100268d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3501;

    // 0x18100269e: mov qword ptr [r11 + rdi], r8
    *(uint8_t*)0x7fff001fed6f = t657;
    *(uint8_t*)0x7fff001fed6e = t658;
    *(uint8_t*)0x7fff001fed6d = t659;
    *(uint8_t*)0x7fff001fed6c = t660;
    *(uint8_t*)0x7fff001fed6b = t661;
    *(uint8_t*)0x7fff001fed6a = t662;
    *(uint8_t*)0x7fff001fed69 = t663;
    *(uint64_t*)0x7fff001fed68 = v3310;

    // 0x181002705: cmp r15, r11
    *(bytes<0>*)<sym> = 0xfd2f87e82cfdbfa3;

    // 0x181002718: cmp r15, r11
    *(bytes<0>*)<sym> = 0xfd2f87e82cfdbfa4;

    // 0x181002730: mov qword ptr [r8 + r11], r13
    *(uint8_t*)0x32 = t611;
    *(uint8_t*)0x31 = t612;
    *(uint8_t*)0x30 = t613;
    *(uint8_t*)0x2f = t614;
    *(uint8_t*)0x2e = t615;
    *(uint8_t*)0x2d = t616;
    *(uint8_t*)0x2c = t617;
    *(uint64_t*)0x2b = v2813;

    // 0x181002792: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3793;

    // 0x1810027a9: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3658;

    // 0x1810027c4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t664;
    *(uint8_t*)0x7fff001fed16 = t665;
    *(uint8_t*)0x7fff001fed15 = t666;
    *(uint8_t*)0x7fff001fed14 = t667;
    *(uint8_t*)0x7fff001fed13 = t668;
    *(uint8_t*)0x7fff001fed12 = t669;
    *(uint8_t*)0x7fff001fed11 = t670;
    *(uint64_t*)0x7fff001fed10 = v3317;

    // 0x1810027f2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t671;
    *(uint8_t*)0x7fff001fedee = t672;
    *(uint8_t*)0x7fff001feded = t673;
    *(uint8_t*)0x7fff001fedec = t674;
    *(uint8_t*)0x7fff001fedeb = t675;
    *(uint8_t*)0x7fff001fedea = t676;
    *(uint8_t*)0x7fff001fede9 = t677;
    *(uint64_t*)0x7fff001fede8 = v3911;

    // 0x18100281a: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3460;

    // 0x181002838: cmp rbx, r11
    *(bytes<0>*)<sym> = v3977;

    // 0x18100283b: adc eax, r10d
    *(bytes<0>*)<sym> = t678;

    // 0x1810028cc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t679;
    *(uint8_t*)0x7fff001fedde = t680;
    *(uint8_t*)0x7fff001feddd = t681;
    *(uint8_t*)0x7fff001feddc = t682;
    *(uint8_t*)0x7fff001feddb = t683;
    *(uint8_t*)0x7fff001fedda = t684;
    *(uint8_t*)0x7fff001fedd9 = t685;
    *(uint64_t*)0x7fff001fedd8 = v4182;

    // 0x1810028d9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t686;
    *(uint8_t*)0x7fff001fed06 = t687;
    *(uint8_t*)0x7fff001fed05 = t688;
    *(uint8_t*)0x7fff001fed04 = t689;
    *(uint8_t*)0x7fff001fed03 = t690;
    *(uint8_t*)0x7fff001fed02 = t691;
    *(uint8_t*)0x7fff001fed01 = t692;
    *(uint64_t*)0x7fff001fed00 = v4202;

    // 0x1810028f3: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3844;

    // 0x181002909: cmp r13, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x18100290f: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = t694;

    // 0x181002945: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4341;

    // 0x181002960: cmp r13, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x181002966: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee14 = t696;
    *(uint32_t*)0x7fff001fee14 = t697;

    // 0x1810029a3: cmp r15, rax
    *(bytes<0>*)<sym> = t698;

    // 0x1810029d9: movzx eax, al
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x1810029dc: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t701;
    *(uint8_t*)0x7fff001fed0e = t702;
    *(uint8_t*)0x7fff001fed0d = t703;
    *(uint8_t*)0x7fff001fed0c = t704;
    *(uint8_t*)0x7fff001fed0b = t705;
    *(uint8_t*)0x7fff001fed0a = t706;
    *(uint8_t*)0x7fff001fed09 = t707;
    *(uint64_t*)0x7fff001fed08 = v4513;

    // 0x1810029e7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t708;
    *(uint8_t*)0x7fff001fee0e = t709;
    *(uint8_t*)0x7fff001fee0d = t710;
    *(uint8_t*)0x7fff001fee0c = t711;
    *(uint8_t*)0x7fff001fee0b = t712;
    *(uint8_t*)0x7fff001fee0a = t713;
    *(uint8_t*)0x7fff001fee09 = t714;
    *(uint64_t*)0x7fff001fee08 = v4526;

    // 0x1810029f1: mov eax, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x1810029f8: and eax, esi
    *(bytes<0>*)<sym> = t716;

    // 0x1810029fa: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x181002a01: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x181002a05: and r12d, esi
    *(bytes<0>*)<sym> = t717;

    // 0x181002a19: mov r8d, r11d
    *(bytes<0>*)<sym> = t718;

    // 0x181002a1c: and r8d, esi
    *(bytes<0>*)<sym> = t719;

    // 0x181002a21: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181002a2a: add r11d, r14d
    *(bytes<0>*)<sym> = t718;

    // 0x181002a37: and eax, esi
    *(bytes<0>*)<sym> = t720;

    // 0x181002a3c: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4588;

    // 0x181002a4e: mov r11d, r15d
    *(bytes<0>*)<sym> = t721;

    // 0x181002a51: and r11d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x181002a56: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181002a5f: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181002a83: add r15d, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x181002a86: and esi, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x181002a9b: xor ecx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x181002a9d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181002aa9: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181002ab9: movzx eax, dl
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x181002b33: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t727;
    *(uint8_t*)0x7fff001fed2e = t728;
    *(uint8_t*)0x7fff001fed2d = t729;
    *(uint8_t*)0x7fff001fed2c = t730;
    *(uint8_t*)0x7fff001fed2b = t731;
    *(uint8_t*)0x7fff001fed2a = t732;
    *(uint8_t*)0x7fff001fed29 = t733;
    *(uint64_t*)0x7fff001fed28 = v5022;

    // 0x181002c10: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x7f;
    *(uint8_t*)0x7fff001fed36 = 0xbf;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0x9f;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v5274;

    // 0x181002c33: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x181002c7d: cmp r10, rax
    *(bytes<0>*)<sym> = t734;

    // 0x181002c84: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5433;

    // 0x181002c91: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5446;

    // 0x181002cd3: cmp r10, rax
    *(bytes<0>*)<sym> = t735;

    // 0x181002cd9: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t736;

    // 0x181002d10: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t737;
    *(uint8_t*)0x7fff001fee2d = t737;

    // 0x181002d13: mov edx, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x181002d26: cmp r10, rax
    *(bytes<0>*)<sym> = t739;

    // 0x181002d2d: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcc = t740;
    *(uint32_t*)0x7fff001fedcc = t741;

    // 0x181002d33: mov ebx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x181002d35: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = t742;

    // 0x181002d90: movzx ecx, dl
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x181002d93: and ecx, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x181002d95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t746;
    *(uint8_t*)0x7fff001fee1e = t747;
    *(uint8_t*)0x7fff001fee1d = t748;
    *(uint8_t*)0x7fff001fee1c = t749;
    *(uint8_t*)0x7fff001fee1b = t750;
    *(uint8_t*)0x7fff001fee1a = t751;
    *(uint8_t*)0x7fff001fee19 = t752;
    *(uint64_t*)0x7fff001fee18 = v5778;

    // 0x181002dbc: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t753;
    *(uint8_t*)0x7fff001fed66 = t754;
    *(uint8_t*)0x7fff001fed65 = t755;
    *(uint8_t*)0x7fff001fed64 = t756;
    *(uint8_t*)0x7fff001fed63 = t757;
    *(uint8_t*)0x7fff001fed62 = t758;
    *(uint8_t*)0x7fff001fed61 = t759;
    *(uint64_t*)0x7fff001fed60 = v5798;

    // 0x181002dd3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5859;

    // 0x181002dea: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x17051dc277d0a4b4;

    // 0x181002df3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5900;

    // 0x181002e33: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2795de5db1ed480e;

    // 0x181002e82: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x718a84afa53a536e;

    // 0x181002e8b: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181002ec1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t760;
    *(uint8_t*)0x7fff001fed56 = t761;
    *(uint8_t*)0x7fff001fed55 = t762;
    *(uint8_t*)0x7fff001fed54 = t763;
    *(uint8_t*)0x7fff001fed53 = t764;
    *(uint8_t*)0x7fff001fed52 = t765;
    *(uint8_t*)0x7fff001fed51 = t766;
    *(uint64_t*)0x7fff001fed50 = v6149;

    // 0x181002eec: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6202;

    // 0x181002efb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t767;
    *(uint8_t*)0x7fff001fed5e = t768;
    *(uint8_t*)0x7fff001fed5d = t769;
    *(uint8_t*)0x7fff001fed5c = t770;
    *(uint8_t*)0x7fff001fed5b = t771;
    *(uint8_t*)0x7fff001fed5a = t772;
    *(uint8_t*)0x7fff001fed59 = t773;
    *(uint64_t*)0x7fff001fed58 = v6224;

    // 0x181002fc6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6451;

    // 0x181003013: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4e6c19d63d76e3ef;

    // 0x181003054: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x40 = 0x0;
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint64_t*)0x39 = v6603;

    // 0x18100309d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v6709;

    // 0x1810030c8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t781;
    *(uint8_t*)0x7fff001fedee = t782;
    *(uint8_t*)0x7fff001feded = t783;
    *(uint8_t*)0x7fff001fedec = t784;
    *(uint8_t*)0x7fff001fedeb = t785;
    *(uint8_t*)0x7fff001fedea = t786;
    *(uint8_t*)0x7fff001fede9 = t787;
    *(uint64_t*)0x7fff001fede8 = v6768;

    // 0x1810030ea: mov eax, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t697;

    // 0x1810030f0: movzx esi, al
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x1810030f3: and esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t790;

    // 0x1810031eb: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t791;
    *(uint8_t*)0x7fff001fee46 = t792;
    *(uint8_t*)0x7fff001fee45 = t793;
    *(uint8_t*)0x7fff001fee44 = t794;
    *(uint8_t*)0x7fff001fee43 = t795;
    *(uint8_t*)0x7fff001fee42 = t796;
    *(uint8_t*)0x7fff001fee41 = t797;
    *(uint64_t*)0x7fff001fee40 = v6776;

    // 0x181003208: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7136;

    // 0x18100321f: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t798;
    *(uint8_t*)0x7fff001fee4e = t799;
    *(uint8_t*)0x7fff001fee4d = t800;
    *(uint8_t*)0x7fff001fee4c = t801;
    *(uint8_t*)0x7fff001fee4b = t802;
    *(uint8_t*)0x7fff001fee4a = t803;
    *(uint8_t*)0x7fff001fee49 = t804;
    *(uint64_t*)0x7fff001fee48 = v7104;

    // 0x181003246: mov qword ptr [r14 + 0x20], rdx
    *(uint64_t*)0x7fff001fee60 = v7230;

    // 0x18100324a: mov qword ptr [r14 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v7222;

    // 0x18100327e: mov qword ptr [r14 + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v7300;

    // 0x181003282: mov qword ptr [r14 + 0x28], rdx
    *(uint64_t*)0x7fff001fee68 = v7292;

    // 0x1810032df: mov qword ptr [r14 + 0x38], rsi
    *(uint64_t*)0x7fff001fee78 = v7411;

    // 0x181003315: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t805;
    *(uint8_t*)0x7fff001feebe = t806;
    *(uint8_t*)0x7fff001feebd = t807;
    *(uint8_t*)0x7fff001feebc = t808;
    *(uint8_t*)0x7fff001feebb = t809;
    *(uint8_t*)0x7fff001feeba = t810;
    *(uint8_t*)0x7fff001feeb9 = t811;
    *(uint64_t*)0x7fff001feeb8 = v7471;

    // 0x181003361: mov qword ptr [r14 + 0x80], rbx
    *(uint64_t*)0x7fff001feec0 = v7553;

    // 0x181003379: mov qword ptr [r14 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t812;
    *(uint8_t*)0x7fff001feee6 = t813;
    *(uint8_t*)0x7fff001feee5 = t814;
    *(uint8_t*)0x7fff001feee4 = t815;
    *(uint8_t*)0x7fff001feee3 = t816;
    *(uint8_t*)0x7fff001feee2 = t817;
    *(uint8_t*)0x7fff001feee1 = t818;
    *(uint64_t*)0x7fff001feee0 = v7586;

    // 0x1810033a5: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v5274;

    // 0x1810033ba: mov ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t736;

    // 0x1810033c7: or r15d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t819;

    // 0x1810033cb: or r15d, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x1810033d1: and r15d, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x1810033d4: and r15d, 1
    *(bytes<0>*)<sym> = t822;

    // 0x1810033e2: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t694;

    // 0x1810033ea: movzx eax, al
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x1810033ed: mov ecx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t697;

    // 0x1810033f0: and ecx, eax
    *(bytes<0>*)<sym> = t825;

    // 0x1810033f2: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t742;

    // 0x1810033f8: movzx eax, al
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x181003402: and edx, eax
    *(bytes<0>*)<sym> = t828;

    // 0x181003404: or edx, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x1810034c5: mov qword ptr [r14 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v7736;

    // 0x18100350c: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v8077;

    // 0x181003513: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v8087;

    // 0x1810035d7: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t844;
    *(uint8_t*)0x7fff001fefee = t845;
    *(uint8_t*)0x7fff001fefed = t846;
    *(uint8_t*)0x7fff001fefec = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v8337;

    // 0x1810035fc: mov qword ptr [r14 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v8379;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x41;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x30;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = t851;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = t852;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = 0xfffffffffffff850;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180292488: movdqu xmmword ptr [rcx + r9 - 0x40], xmm1
    *(uint8_t*)0x81f = 0x0;
    *(uint8_t*)0x81e = 0x0;
    *(uint8_t*)0x81d = 0x0;
    *(uint8_t*)0x81c = 0x28;
    *(uint8_t*)0x81b = 0x15;
    *(uint8_t*)0x81a = 0xaf;
    *(uint8_t*)0x819 = 0xf;
    *(uint8_t*)0x818 = 0x4c;
    *(uint8_t*)0x817 = 0xda;
    *(uint8_t*)0x816 = 0x31;
    *(uint8_t*)0x815 = 0x4d;
    *(uint8_t*)0x814 = 0x32;
    *(uint8_t*)0x813 = 0xe3;
    *(uint8_t*)0x812 = 0xc1;
    *(uint8_t*)0x811 = 0x49;
    *(uint128_t*)0x810 = 0x2815af0f4cda314d32e3c149da;

    // 0x180292496: movdqu xmmword ptr [rcx + r9 - 0x30], xmm1
    *(uint8_t*)0x82b = 0xbb;
    *(uint8_t*)0x82a = 0x49;
    *(uint8_t*)0x829 = 0x0;
    *(uint8_t*)0x828 = 0x0;
    *(uint8_t*)0x827 = 0x1f;
    *(uint8_t*)0x826 = 0xff;
    *(uint8_t*)0x825 = 0xe2;
    *(uint8_t*)0x824 = 0x81;
    *(uint8_t*)0x823 = 0x49;
    *(uint8_t*)0x822 = 0xca;
    *(uint8_t*)0x821 = 0xf;
    *(uint128_t*)0x820 = 0xbb4900001fffe28149ca0f49;

    // 0x1802924a4: movdqu xmmword ptr [rcx + r9 - 0x20], xmm1
    *(uint8_t*)0x839 = 0xba;
    *(uint8_t*)0x838 = 0x49;
    *(uint8_t*)0x837 = 0xd3;
    *(uint8_t*)0x836 = 0x4;
    *(uint8_t*)0x835 = 0x89;
    *(uint8_t*)0x834 = 0x4b;
    *(uint128_t*)0x830 = 0xba49d304894b00000000;

    // 0x1802924ab: movdqu xmmword ptr [rcx + r8 - 0x10], xmm5
    *(uint8_t*)0x84f = 0x6e;
    *(uint8_t*)0x84e = 0xed;
    *(uint8_t*)0x84d = 0xe;
    *(uint8_t*)0x84c = 0x9d;
    *(uint8_t*)0x84b = 0xa4;
    *(uint8_t*)0x84a = 0xd9;
    *(uint8_t*)0x849 = 0x4a;
    *(uint8_t*)0x848 = 0x4f;
    *(uint8_t*)0x847 = 0x0;
    *(uint8_t*)0x846 = 0x0;
    *(uint8_t*)0x845 = 0x0;
    *(uint8_t*)0x844 = 0xe2;
    *(uint8_t*)0x843 = 0xff;
    *(uint8_t*)0x842 = 0x41;
    *(uint128_t*)0x840 = 0x6eed0e9da4d94a4f000000e2ff410000;

    // 0x1802924b2: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x80f = 0x31;
    *(uint8_t*)0x80e = 0x4d;
    *(uint8_t*)0x80d = 0x0;
    *(uint8_t*)0x80c = 0x0;
    *(uint8_t*)0x80b = 0x0;
    *(uint8_t*)0x80a = 0x3a;
    *(uint8_t*)0x809 = 0x1d;
    *(uint8_t*)0x808 = 0xaf;
    *(uint8_t*)0x807 = 0xf;
    *(uint8_t*)0x806 = 0x4c;
    *(uint8_t*)0x805 = 0xd8;
    *(uint8_t*)0x804 = 0x8b;
    *(uint8_t*)0x803 = 0x4c;
    *(uint8_t*)0x802 = 0xd0;
    *(uint8_t*)0x801 = 0x8b;
    *(uint128_t*)0x800 = 0x314d0000003a1daf0f4cd88b4cd08b4c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t853;
    *(uint8_t*)0x7fff001fee4e = t854;
    *(uint8_t*)0x7fff001fee4d = t855;
    *(uint8_t*)0x7fff001fee4c = t856;
    *(uint8_t*)0x7fff001fee4b = t857;
    *(uint8_t*)0x7fff001fee4a = t858;
    *(uint8_t*)0x7fff001fee49 = t859;
    *(uint64_t*)0x7fff001fee48 = v8548;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t860;
    *(uint8_t*)0x7fff001fee36 = t861;
    *(uint8_t*)0x7fff001fee35 = t862;
    *(uint8_t*)0x7fff001fee34 = t863;
    *(uint8_t*)0x7fff001fee33 = t864;
    *(uint8_t*)0x7fff001fee32 = t865;
    *(uint8_t*)0x7fff001fee31 = t866;
    *(uint64_t*)0x7fff001fee30 = v8626;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8902;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v8554;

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
    *(uint8_t*)0x7fff001fee2f = t867;
    *(uint8_t*)0x7fff001fee2e = t868;
    *(uint8_t*)0x7fff001fee2d = t869;
    *(uint8_t*)0x7fff001fee2c = t870;
    *(uint8_t*)0x7fff001fee2b = t871;
    *(uint8_t*)0x7fff001fee2a = t872;
    *(uint8_t*)0x7fff001fee29 = t873;
    *(uint64_t*)0x7fff001fee28 = v8916;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t874;
    *(uint8_t*)0x7fff001fee26 = t875;
    *(uint8_t*)0x7fff001fee25 = t876;
    *(uint8_t*)0x7fff001fee24 = t877;
    *(uint8_t*)0x7fff001fee23 = t878;
    *(uint8_t*)0x7fff001fee22 = t879;
    *(uint8_t*)0x7fff001fee21 = t880;
    *(uint64_t*)0x7fff001fee20 = v8582;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9027;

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
    *(uint8_t*)0x7fff001feebf = t881;
    *(uint8_t*)0x7fff001feebe = t882;
    *(uint8_t*)0x7fff001feebd = t883;
    *(uint8_t*)0x7fff001feebc = t884;
    *(uint8_t*)0x7fff001feebb = t885;
    *(uint8_t*)0x7fff001feeba = t886;
    *(uint8_t*)0x7fff001feeb9 = t887;
    *(uint64_t*)0x7fff001feeb8 = v8562;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8564;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x24;
    *(uint64_t*)0x7fff001feec8 = v8720;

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
    *(uint8_t*)0x7fff001feee7 = t888;
    *(uint8_t*)0x7fff001feee6 = t889;
    *(uint8_t*)0x7fff001feee5 = t890;
    *(uint8_t*)0x7fff001feee4 = t891;
    *(uint8_t*)0x7fff001feee3 = t892;
    *(uint8_t*)0x7fff001feee2 = t893;
    *(uint8_t*)0x7fff001feee1 = t894;
    *(uint64_t*)0x7fff001feee0 = v8570;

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
    *(uint8_t*)0x7fff001feeff = t895;
    *(uint8_t*)0x7fff001feefe = t896;
    *(uint8_t*)0x7fff001feefd = t897;
    *(uint8_t*)0x7fff001feefc = t898;
    *(uint8_t*)0x7fff001feefb = t899;
    *(uint8_t*)0x7fff001feefa = t900;
    *(uint8_t*)0x7fff001feef9 = t901;
    *(uint64_t*)0x7fff001feef8 = v8574;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t902;
    *(uint8_t*)0x7fff001fee36 = t903;
    *(uint8_t*)0x7fff001fee35 = t904;
    *(uint8_t*)0x7fff001fee34 = t905;
    *(uint8_t*)0x7fff001fee33 = t906;
    *(uint8_t*)0x7fff001fee32 = t907;
    *(uint8_t*)0x7fff001fee31 = t908;
    *(uint64_t*)0x7fff001fee30 = v9043;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9191;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8702;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t909;
    *(uint8_t*)0x7fff001fef36 = t910;
    *(uint8_t*)0x7fff001fef35 = t911;
    *(uint8_t*)0x7fff001fef34 = t912;
    *(uint8_t*)0x7fff001fef33 = t913;
    *(uint8_t*)0x7fff001fef32 = t914;
    *(uint8_t*)0x7fff001fef31 = t915;
    *(uint64_t*)0x7fff001fef30 = v9040;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8584;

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
    *(uint8_t*)0x7fff001fef5b = 0xa4;
    *(uint8_t*)0x7fff001fef5a = 0xd9;
    *(uint8_t*)0x7fff001fef59 = 0x4a;
    *(uint8_t*)0x7fff001fef58 = 0x4f;
    *(uint128_t*)0x7fff001fef50 = 0x6eed0e9da4d94a4f000000e2ff410000;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t916;
    *(uint8_t*)0x7fff001fef66 = t917;
    *(uint8_t*)0x7fff001fef65 = t918;
    *(uint8_t*)0x7fff001fef64 = t919;
    *(uint8_t*)0x7fff001fef63 = t920;
    *(uint8_t*)0x7fff001fef62 = t921;
    *(uint8_t*)0x7fff001fef61 = t922;
    *(uint64_t*)0x7fff001fef60 = v8590;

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
    *(uint8_t*)0x7fff001fef7f = t923;
    *(uint8_t*)0x7fff001fef7e = t924;
    *(uint8_t*)0x7fff001fef7d = t925;
    *(uint8_t*)0x7fff001fef7c = t926;
    *(uint8_t*)0x7fff001fef7b = t927;
    *(uint8_t*)0x7fff001fef7a = t928;
    *(uint8_t*)0x7fff001fef79 = t929;
    *(uint64_t*)0x7fff001fef78 = v8594;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0xba49d304894b00000000;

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
    *(uint8_t*)0x7fff001fefb7 = t930;
    *(uint8_t*)0x7fff001fefb6 = t931;
    *(uint8_t*)0x7fff001fefb5 = t932;
    *(uint8_t*)0x7fff001fefb4 = t933;
    *(uint8_t*)0x7fff001fefb3 = t934;
    *(uint8_t*)0x7fff001fefb2 = t935;
    *(uint8_t*)0x7fff001fefb1 = t936;
    *(uint64_t*)0x7fff001fefb0 = v9204;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t937;
    *(uint8_t*)0x7fff001fefbe = t938;
    *(uint8_t*)0x7fff001fefbd = t939;
    *(uint8_t*)0x7fff001fefbc = t940;
    *(uint8_t*)0x7fff001fefbb = t941;
    *(uint8_t*)0x7fff001fefba = t942;
    *(uint8_t*)0x7fff001fefb9 = t943;
    *(uint64_t*)0x7fff001fefb8 = v8604;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x314d0000003a1daf0f4cd88b4cd08b4c;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8628;

    // 0x180397578: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9470;

    // 0x180222b2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9503;

    // 0x180222b37: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x2a3a101599df89b1f81d86590eebebbf;

    // 0x180222b4d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9545;

    // 0x1816c82ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t937;
    *(uint8_t*)0x7fff001fee36 = t938;
    *(uint8_t*)0x7fff001fee35 = t939;
    *(uint8_t*)0x7fff001fee34 = t940;
    *(uint8_t*)0x7fff001fee33 = t941;
    *(uint8_t*)0x7fff001fee32 = t942;
    *(uint8_t*)0x7fff001fee31 = t943;
    *(uint64_t*)0x7fff001fee30 = v8604;

    // 0x1816c82bc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xf2;
    *(uint8_t*)0x7fff001fedc6 = 0xdc;
    *(uint8_t*)0x7fff001fedc5 = 0x61;
    *(uint8_t*)0x7fff001fedc4 = 0x9c;
    *(uint8_t*)0x7fff001fedc3 = 0xce;
    *(uint8_t*)0x7fff001fedc2 = 0x5c;
    *(uint8_t*)0x7fff001fedc1 = 0x6e;
    *(uint64_t*)0x7fff001fedc0 = v9606;

    // 0x1816c82ca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9621;

    // 0x1816c82d6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v9634;

    // 0x1816c82ff: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xba71039d1535b744;

    // 0x1816c8335: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t944;
    *(uint8_t*)0x7fff001fed96 = t945;
    *(uint8_t*)0x7fff001fed95 = t946;
    *(uint8_t*)0x7fff001fed94 = t947;
    *(uint8_t*)0x7fff001fed93 = t948;
    *(uint8_t*)0x7fff001fed92 = t949;
    *(uint8_t*)0x7fff001fed91 = t950;
    *(uint64_t*)0x7fff001fed90 = v9677;

    // 0x1816c8371: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t951;
    *(uint8_t*)0x7fff001fedce = t952;
    *(uint8_t*)0x7fff001fedcd = t953;
    *(uint8_t*)0x7fff001fedcc = t954;
    *(uint8_t*)0x7fff001fedcb = t955;
    *(uint8_t*)0x7fff001fedca = t956;
    *(uint8_t*)0x7fff001fedc9 = t957;
    *(uint64_t*)0x7fff001fedc8 = v9771;

    // 0x1816c8385: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9791;

    // 0x1816c8394: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v9804;

    // 0x1816c83a3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t958;
    *(uint8_t*)0x7fff001fedee = t959;
    *(uint8_t*)0x7fff001feded = t960;
    *(uint8_t*)0x7fff001fedec = t961;
    *(uint8_t*)0x7fff001fedeb = t962;
    *(uint8_t*)0x7fff001fedea = t963;
    *(uint8_t*)0x7fff001fede9 = t964;
    *(uint64_t*)0x7fff001fede8 = v9817;

    // 0x1816c83af: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x4d;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x3a;
    *(uint8_t*)0x7fff001fed69 = 0x1d;
    *(uint64_t*)0x7fff001fed68 = v9830;

    // 0x1816c83be: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0x4c;
    *(uint8_t*)0x7fff001fed7d = 0xd8;
    *(uint8_t*)0x7fff001fed7c = 0x8b;
    *(uint8_t*)0x7fff001fed7b = 0x4c;
    *(uint8_t*)0x7fff001fed7a = 0xd0;
    *(uint8_t*)0x7fff001fed79 = 0x8b;
    *(uint64_t*)0x7fff001fed78 = v9843;

    // 0x1816c83cd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xeb;
    *(uint8_t*)0x7fff001fed71 = 0xeb;
    *(uint64_t*)0x7fff001fed70 = v9856;

    // 0x1816c83eb: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x833 = t965;
    *(uint8_t*)0x832 = t966;
    *(uint8_t*)0x831 = t967;
    *(uint8_t*)0x82f = t968;
    *(uint8_t*)0x82e = t969;
    *(uint8_t*)0x82d = t970;
    *(uint64_t*)0x82c = v9619;

    // 0x1816c8427: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9937;

    // 0x1816c8452: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t971;
    *(uint8_t*)0x7fff001fee1e = t972;
    *(uint8_t*)0x7fff001fee1d = t973;
    *(uint8_t*)0x7fff001fee1c = t974;
    *(uint8_t*)0x7fff001fee1b = t975;
    *(uint8_t*)0x7fff001fee1a = t976;
    *(uint8_t*)0x7fff001fee19 = t977;
    *(uint64_t*)0x7fff001fee18 = v9989;

    // 0x1816c8463: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x96;
    *(uint8_t*)0x7fff001fee16 = 0xf3;
    *(uint8_t*)0x7fff001fee15 = 0x4e;
    *(uint8_t*)0x7fff001fee14 = 0xbe;
    *(uint8_t*)0x7fff001fee13 = 0x25;
    *(uint8_t*)0x7fff001fee12 = 0xca;
    *(uint8_t*)0x7fff001fee11 = 0xd0;
    *(uint64_t*)0x7fff001fee10 = v9647;

    // 0x1816c847e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v9789;

    // 0x1816c8488: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v10059;

    // 0x1816c84a9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t978;
    *(uint8_t*)0x7fff001feda6 = t979;
    *(uint8_t*)0x7fff001feda5 = t980;
    *(uint8_t*)0x7fff001feda4 = t981;
    *(uint8_t*)0x7fff001feda3 = t982;
    *(uint8_t*)0x7fff001feda2 = t983;
    *(uint8_t*)0x7fff001feda1 = t984;
    *(uint64_t*)0x7fff001feda0 = v10097;

    // 0x1816c84b3: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0x35;
    *(uint64_t*)0x7fff001fed98 = v10116;

    // 0x1816c84fb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10205;

    // 0x1816c85c2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10445;

    // 0x1816c85ca: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10460;

    // 0x1816c85de: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1816c8626: cmp r8, rax
    *(bytes<0>*)<sym> = t985;

    // 0x1816c8631: and eax, ebx
    *(bytes<0>*)<sym> = t986;

    // 0x1816c8636: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t987;
    *(uint8_t*)0x7fff001fedae = t988;
    *(uint8_t*)0x7fff001fedad = t989;
    *(uint8_t*)0x7fff001fedac = t990;
    *(uint8_t*)0x7fff001fedab = t991;
    *(uint8_t*)0x7fff001fedaa = t992;
    *(uint8_t*)0x7fff001feda9 = t993;
    *(uint64_t*)0x7fff001feda8 = v10592;

    // 0x1816c872d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10879;

    // 0x1816c8753: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10922;

    // 0x1816c8789: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v9466;

    // 0x1816c87aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9f6c74034f84e84e;

    // 0x1816c8822: mov dword ptr [rbp - 0x24], ebx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1816c882a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11198;

    // 0x1816c8842: cmp r10, rcx
    *(bytes<0>*)<sym> = t994;

    // 0x1816c8851: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11243;

    // 0x1816c888c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x841 = 0x0;
    *(uint8_t*)0x83f = 0x0;
    *(uint8_t*)0x83e = 0x0;
    *(uint8_t*)0x83d = 0x0;
    *(uint8_t*)0x83c = 0x0;
    *(uint8_t*)0x83b = 0x0;
    *(uint64_t*)0x83a = v11243;

    // 0x1816c889b: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint32_t*)0x7fff001ff02c = 0x0;

    // 0x1816c88b2: cmp r11, rcx
    *(bytes<0>*)<sym> = t995;

    // 0x1816c88ef: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff027 = t996;
    *(uint8_t*)0x7fff001ff026 = t997;
    *(uint8_t*)0x7fff001ff025 = t998;
    *(uint8_t*)0x7fff001ff024 = t999;
    *(uint8_t*)0x7fff001ff023 = t1000;
    *(uint8_t*)0x7fff001ff022 = t1001;
    *(uint8_t*)0x7fff001ff021 = t1002;
    *(uint64_t*)0x7fff001ff020 = v11412;

    // 0x1816c88fb: mov r13d, r15d
    *(bytes<0>*)<sym> = t1003;

    // 0x1816c8914: cmp r11, rcx
    *(bytes<0>*)<sym> = t1004;

    // 0x1816c8985: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1005;
    *(uint8_t*)0x7fff001fee2e = t1006;
    *(uint8_t*)0x7fff001fee2d = t1007;
    *(uint8_t*)0x7fff001fee2c = t1008;
    *(uint8_t*)0x7fff001fee2b = t1009;
    *(uint8_t*)0x7fff001fee2a = t1010;
    *(uint8_t*)0x7fff001fee29 = t1011;
    *(uint64_t*)0x7fff001fee28 = v11618;

    // 0x1816c89b7: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1005;
    *(uint8_t*)0x7fff001fee46 = t1006;
    *(uint8_t*)0x7fff001fee45 = t1007;
    *(uint8_t*)0x7fff001fee44 = t1008;
    *(uint8_t*)0x7fff001fee43 = t1009;
    *(uint8_t*)0x7fff001fee42 = t1010;
    *(uint8_t*)0x7fff001fee41 = t1011;
    *(uint64_t*)0x7fff001fee40 = v11618;

    // 0x1816c89bb: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1012;
    *(uint8_t*)0x7fff001fee7e = t1013;
    *(uint8_t*)0x7fff001fee7d = t1014;
    *(uint8_t*)0x7fff001fee7c = t1015;
    *(uint8_t*)0x7fff001fee7b = t1016;
    *(uint8_t*)0x7fff001fee7a = t1017;
    *(uint8_t*)0x7fff001fee79 = t1018;
    *(uint64_t*)0x7fff001fee78 = v11678;

    // 0x1816c89cf: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11716;

    // 0x1816c89e7: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v11749;

    // 0x1816c8a2b: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x10;
    *(uint64_t*)0x7fff001fef08 = v11813;

    // 0x1816c8a48: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t1019;
    *(uint8_t*)0x7fff001fef3e = t1020;
    *(uint8_t*)0x7fff001fef3d = t1021;
    *(uint8_t*)0x7fff001fef3c = t1022;
    *(uint8_t*)0x7fff001fef3b = t1023;
    *(uint8_t*)0x7fff001fef3a = t1024;
    *(uint8_t*)0x7fff001fef39 = t1025;
    *(uint64_t*)0x7fff001fef38 = v11848;

    // 0x1816c8a62: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v11883;

    // 0x1816c8ac4: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v12007;

    // 0x1816c8acc: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v12015;

    // 0x1816c8b0d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12067;

    // 0x1816c8b15: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v12077;

    // 0x1816c8b61: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12171;

    // 0x1803d1743: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1748;

    // 0x1803d1750: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1755;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t1026;
    *(uint8_t*)0x7fff001feff6 = t1027;
    *(uint8_t*)0x7fff001feff5 = t1028;
    *(uint8_t*)0x7fff001feff4 = t1029;
    *(uint8_t*)0x7fff001feff3 = t1030;
    *(uint8_t*)0x7fff001feff2 = t1031;
    *(uint8_t*)0x7fff001feff1 = t1032;
    *(uint64_t*)0x7fff001feff0 = v12358;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t1033;
    *(uint8_t*)0x7fff001fefee = t1034;
    *(uint8_t*)0x7fff001fefed = t1035;
    *(uint8_t*)0x7fff001fefec = t1036;
    *(uint8_t*)0x7fff001fefeb = t1037;
    *(uint8_t*)0x7fff001fefea = t1038;
    *(uint8_t*)0x7fff001fefe9 = t1039;
    *(uint64_t*)0x7fff001fefe8 = v12362;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1040;
    *(uint8_t*)0x7fff001fefe6 = t1041;
    *(uint8_t*)0x7fff001fefe5 = t1042;
    *(uint8_t*)0x7fff001fefe4 = t1043;
    *(uint8_t*)0x7fff001fefe3 = t1044;
    *(uint8_t*)0x7fff001fefe2 = t1045;
    *(uint8_t*)0x7fff001fefe1 = t1046;
    *(uint64_t*)0x7fff001fefe0 = v12382;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = t1047;
    *(uint8_t*)0x7fff001fefde = t1048;
    *(uint8_t*)0x7fff001fefdd = t1049;
    *(uint8_t*)0x7fff001fefdc = t1050;
    *(uint8_t*)0x7fff001fefdb = t1051;
    *(uint8_t*)0x7fff001fefda = t1052;
    *(uint8_t*)0x7fff001fefd9 = t1053;
    *(uint64_t*)0x7fff001fefd8 = v12372;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1054;
    *(uint8_t*)0x7fff001fefd6 = t1055;
    *(uint8_t*)0x7fff001fefd5 = t1056;
    *(uint8_t*)0x7fff001fefd4 = t1057;
    *(uint8_t*)0x7fff001fefd3 = t1058;
    *(uint8_t*)0x7fff001fefd2 = t1059;
    *(uint8_t*)0x7fff001fefd1 = t1060;
    *(uint64_t*)0x7fff001fefd0 = v12378;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1061;
    *(uint8_t*)0x7fff001fefce = t1062;
    *(uint8_t*)0x7fff001fefcd = t1063;
    *(uint8_t*)0x7fff001fefcc = t1064;
    *(uint8_t*)0x7fff001fefcb = t1065;
    *(uint8_t*)0x7fff001fefca = t1066;
    *(uint8_t*)0x7fff001fefc9 = t1067;
    *(uint64_t*)0x7fff001fefc8 = v12336;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1068;
    *(uint8_t*)0x7fff001fefc6 = t1069;
    *(uint8_t*)0x7fff001fefc5 = t1070;
    *(uint8_t*)0x7fff001fefc4 = t1071;
    *(uint8_t*)0x7fff001fefc3 = t1072;
    *(uint8_t*)0x7fff001fefc2 = t1073;
    *(uint8_t*)0x7fff001fefc1 = t1074;
    *(uint64_t*)0x7fff001fefc0 = v12392;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1075;
    *(uint8_t*)0x7fff001fefbe = t1076;
    *(uint8_t*)0x7fff001fefbd = t1077;
    *(uint8_t*)0x7fff001fefbc = t1078;
    *(uint8_t*)0x7fff001fefbb = t1079;
    *(uint8_t*)0x7fff001fefba = t1080;
    *(uint8_t*)0x7fff001fefb9 = t1081;
    *(uint64_t*)0x7fff001fefb8 = v12370;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v12352;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x20;
    *(uint32_t*)0x7fff001fef5c = 0x20;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x10;
    *(uint64_t*)0x7fff001fef88 = v12364;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t1082;
    *(uint8_t*)0x7fff001fef86 = t1083;
    *(uint8_t*)0x7fff001fef85 = t1084;
    *(uint8_t*)0x7fff001fef84 = t1085;
    *(uint8_t*)0x7fff001fef83 = t1086;
    *(uint8_t*)0x7fff001fef82 = t1087;
    *(uint8_t*)0x7fff001fef81 = t1088;
    *(uint64_t*)0x7fff001fef80 = v12342;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t1089;
    *(uint8_t*)0x7fff001fefb6 = t1090;
    *(uint8_t*)0x7fff001fefb5 = t1091;
    *(uint8_t*)0x7fff001fefb4 = t1092;
    *(uint8_t*)0x7fff001fefb3 = t1093;
    *(uint8_t*)0x7fff001fefb2 = t1094;
    *(uint8_t*)0x7fff001fefb1 = t1095;
    *(uint64_t*)0x7fff001fefb0 = v12655;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t1096;
    *(uint8_t*)0x7fff001fef56 = t1097;
    *(uint8_t*)0x7fff001fef55 = t1098;
    *(uint8_t*)0x7fff001fef54 = t1099;
    *(uint8_t*)0x7fff001fef53 = t1100;
    *(uint8_t*)0x7fff001fef52 = t1101;
    *(uint8_t*)0x7fff001fef51 = t1102;
    *(uint64_t*)0x7fff001fef50 = v12704;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t1103;
    *(uint8_t*)0x7fff001fef4e = t1104;
    *(uint8_t*)0x7fff001fef4d = t1105;
    *(uint8_t*)0x7fff001fef4c = t1106;
    *(uint8_t*)0x7fff001fef4b = t1107;
    *(uint8_t*)0x7fff001fef4a = t1108;
    *(uint8_t*)0x7fff001fef49 = t1109;
    *(uint64_t*)0x7fff001fef48 = v12676;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xa2b43492de4932f0: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1110;
    *(uint8_t*)0xa2b43492de4932f0 = t1110;

    // 0xa2b43492de4932f2: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1111;
    *(uint8_t*)0xa2b43492de4932f0 = t1111;

    // 0xa2b43492de4932f4: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1112;
    *(uint8_t*)0xa2b43492de4932f0 = t1112;

    // 0xa2b43492de4932f6: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1113;
    *(uint8_t*)0xa2b43492de4932f0 = t1113;

    // 0xa2b43492de4932f8: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1114;
    *(uint8_t*)0xa2b43492de4932f0 = t1114;

    // 0xa2b43492de4932fa: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1115;
    *(uint8_t*)0xa2b43492de4932f0 = t1115;

    // 0xa2b43492de4932fc: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1116;
    *(uint8_t*)0xa2b43492de4932f0 = t1116;

    // 0xa2b43492de4932fe: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1117;
    *(uint8_t*)0xa2b43492de4932f0 = t1117;

    // 0xa2b43492de493300: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1118;
    *(uint8_t*)0xa2b43492de4932f0 = t1118;

    // 0xa2b43492de493302: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1119;
    *(uint8_t*)0xa2b43492de4932f0 = t1119;

    // 0xa2b43492de493304: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1120;
    *(uint8_t*)0xa2b43492de4932f0 = t1120;

    // 0xa2b43492de493306: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1121;
    *(uint8_t*)0xa2b43492de4932f0 = t1121;

    // 0xa2b43492de493308: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1122;
    *(uint8_t*)0xa2b43492de4932f0 = t1122;

    // 0xa2b43492de49330a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1123;
    *(uint8_t*)0xa2b43492de4932f0 = t1123;

    // 0xa2b43492de49330c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1124;
    *(uint8_t*)0xa2b43492de4932f0 = t1124;

    // 0xa2b43492de49330e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1125;
    *(uint8_t*)0xa2b43492de4932f0 = t1125;

    // 0xa2b43492de493310: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1126;
    *(uint8_t*)0xa2b43492de4932f0 = t1126;

    // 0xa2b43492de493312: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1127;
    *(uint8_t*)0xa2b43492de4932f0 = t1127;

    // 0xa2b43492de493314: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1128;
    *(uint8_t*)0xa2b43492de4932f0 = t1128;

    // 0xa2b43492de493316: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1129;
    *(uint8_t*)0xa2b43492de4932f0 = t1129;

    // 0xa2b43492de493318: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1130;
    *(uint8_t*)0xa2b43492de4932f0 = t1130;

    // 0xa2b43492de49331a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1131;
    *(uint8_t*)0xa2b43492de4932f0 = t1131;

    // 0xa2b43492de49331c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1132;
    *(uint8_t*)0xa2b43492de4932f0 = t1132;

    // 0xa2b43492de49331e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1133;
    *(uint8_t*)0xa2b43492de4932f0 = t1133;

    // 0xa2b43492de493320: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1134;
    *(uint8_t*)0xa2b43492de4932f0 = t1134;

    // 0xa2b43492de493322: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1135;
    *(uint8_t*)0xa2b43492de4932f0 = t1135;

    // 0xa2b43492de493324: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1136;
    *(uint8_t*)0xa2b43492de4932f0 = t1136;

    // 0xa2b43492de493326: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1137;
    *(uint8_t*)0xa2b43492de4932f0 = t1137;

    // 0xa2b43492de493328: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1138;
    *(uint8_t*)0xa2b43492de4932f0 = t1138;

    // 0xa2b43492de49332a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1139;
    *(uint8_t*)0xa2b43492de4932f0 = t1139;

    // 0xa2b43492de49332c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1140;
    *(uint8_t*)0xa2b43492de4932f0 = t1140;

    // 0xa2b43492de49332e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1141;
    *(uint8_t*)0xa2b43492de4932f0 = t1141;

    // 0xa2b43492de493330: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1142;
    *(uint8_t*)0xa2b43492de4932f0 = t1142;

    // 0xa2b43492de493332: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1143;
    *(uint8_t*)0xa2b43492de4932f0 = t1143;

    // 0xa2b43492de493334: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1144;
    *(uint8_t*)0xa2b43492de4932f0 = t1144;

    // 0xa2b43492de493336: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1145;
    *(uint8_t*)0xa2b43492de4932f0 = t1145;

    // 0xa2b43492de493338: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1146;
    *(uint8_t*)0xa2b43492de4932f0 = t1146;

    // 0xa2b43492de49333a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1147;
    *(uint8_t*)0xa2b43492de4932f0 = t1147;

    // 0xa2b43492de49333c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1148;
    *(uint8_t*)0xa2b43492de4932f0 = t1148;

    // 0xa2b43492de49333e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1149;
    *(uint8_t*)0xa2b43492de4932f0 = t1149;

    // 0xa2b43492de493340: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t1150;
    *(uint8_t*)0xa2b43492de4932f0 = t1150;
```
