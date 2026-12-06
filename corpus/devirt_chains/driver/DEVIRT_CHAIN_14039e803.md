# Devirtualized pseudocode — chain driver_14039e803

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e803` |
| seed | `0xfc91e213d904d1ea` |
| insns_emulated | `4480` |
| expected_insns | `2069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86857f0c81ce5e32` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1863 |
| raw mem_writes | 6871 |
| stmts after lifting | 4180 |
| constant-only writes before fold | 2275 |
| constant-only writes after fold  | 2275 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 1394 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x8eac54c243e8f1a
   rcx = 0x5526a6a9e20796a8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x86857f0c81ce5e34
```

## CSE common sub-expressions

```
    t1 = (v3032 ^ v3028)
    t2 = (v3034 * v3028)
    t3 = (v3045 >> 0x3c)
    t4 = (v3054 >> 0x20)
    t5 = (v3056 >> (zext<64>(extract<7:0>(v3047)) & 0x3f))
    t6 = (v3063 ^ v3041)
    t7 = (v3070 * v3028)
    t8 = (v3083 ^ v3081)
    t9 = (v3085 * v3081)
   t10 = (v3096 >> 0x3c)
   t11 = (v3105 >> 0x20)
   t12 = (v3107 >> (zext<64>(extract<7:0>(v3098)) & 0x3f))
   t13 = (v3114 ^ v3092)
   t14 = (v3121 * v3081)
   t15 = (v3077 ^ v3128)
   t16 = (v3141 ^ v3132)
   t17 = (v3163 ^ v3161)
   t18 = (v3178 * v3161)
   t19 = (v3189 >> 0x3c)
   t20 = (v3198 >> 0x20)
   t21 = (v3200 >> (zext<64>(extract<7:0>(v3191)) & 0x3f))
   t22 = (v3207 ^ v3185)
   t23 = (v3214 * v3161)
   t24 = (v3221 ^ v3139)
   t25 = (v3165 ^ v3245)
   t26 = (v3247 * v3245)
   t27 = (v3258 >> 0x3c)
   t28 = (v3267 >> 0x20)
   t29 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t30 = (v3283 ^ v3225)
   t31 = (v3276 ^ v3254)
   t32 = (v3303 * v3245)
   t33 = (v3310 ^ v3232)
   t34 = (v3334 * v3321)
   t35 = (v3342 ^ v3340)
   t36 = (v3346 * v3340)
   t37 = (v3357 >> 0x3c)
   t38 = (v3366 >> 0x20)
   t39 = (v3368 >> (zext<64>(extract<7:0>(v3359)) & 0x3f))
   t40 = (v3382 ^ v3314)
   t41 = (v3375 ^ v3353)
   t42 = (v3402 * v3340)
   t43 = (v3415 ^ v3413)
   t44 = (v3417 * v3413)
   t45 = (v3428 >> 0x3c)
   t46 = (v3437 >> 0x20)
   t47 = (v3439 >> (zext<64>(extract<7:0>(v3430)) & 0x3f))
   t48 = (v3446 ^ v3424)
   t49 = (v3453 * v3413)
   t50 = (v3409 ^ v3460)
   t51 = (v3471 ^ v3464)
   t52 = (v3482 ^ v3480)
   t53 = (v3497 * v3480)
   t54 = (v3508 >> 0x3c)
   t55 = (v3517 >> 0x20)
   t56 = (v3519 >> (zext<64>(extract<7:0>(v3510)) & 0x3f))
   t57 = (v3526 ^ v3504)
   t58 = (v3533 * v3480)
   t59 = (v3540 ^ v3460)
   t60 = (v3484 ^ v3562)
   t61 = (v3564 * v3562)
   t62 = (v3575 >> 0x3c)
   t63 = (v3584 >> 0x20)
   t64 = (v3586 >> (zext<64>(extract<7:0>(v3577)) & 0x3f))
   t65 = (v3600 ^ v3555)
   t66 = (v3593 ^ v3571)
   t67 = (v3609 * v3562)
   t68 = (v3616 ^ v3460)
   t69 = (v3627 ^ v3620)
   t70 = (v3640 ^ v3638)
   t71 = (v3644 * v3638)
   t72 = (v3655 >> 0x3c)
   t73 = (v3664 >> 0x20)
   t74 = (v3666 >> (zext<64>(extract<7:0>(v3657)) & 0x3f))
   t75 = (v3673 ^ v3651)
   t76 = (v3691 ^ v3687)
   t77 = (v3693 * v3687)
   t78 = (v3704 >> 0x3c)
   t79 = (v3713 >> 0x20)
   t80 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t81 = (v3680 * v3638)
   t82 = (v3722 ^ v3700)
   t83 = (v3733 * v3687)
   t84 = (v3740 ^ v3729)
   t85 = (v3753 ^ v3751)
   t86 = (v3766 * v3751)
   t87 = (v3777 >> 0x3c)
   t88 = (v3786 >> 0x20)
   t89 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t90 = (v3802 ^ v3744)
   t91 = (v3795 ^ v3773)
   t92 = (v3811 * v3751)
   t93 = (v3818 ^ v3729)
   t94 = (v3840 ^ v3822)
   t95 = (v3842 | v3804)
   t96 = concat(extract<63:8>(v3902), ((v3907 == 1) ? 0x1 : 0x0))
   t97 = (v3913 ^ v3911)
   t98 = (v3915 * v3911)
   t99 = (v3926 >> 0x3c)
  t100 = (v3935 >> 0x20)
  t101 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
  t102 = (v3944 ^ v3922)
  t103 = (v3951 * v3911)
  t104 = concat(extract<63:8>(v3902), 0x0)
  t105 = (v3958 ^ v3729)
  t106 = concat(0x0, ((v3984 == 1) ? 0x1 : 0x0))
  t107 = (v4012 | v3143)
  t108 = (v3602 | v3473)
  t109 = (v4021 | v3629)
  t110 = concat(0x0, ((v4123 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((v4123 == 0) ? 0x1 : 0x0))
  t112 = (v4014 | v3384)
  t113 = concat(0x0, ((v4159 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((v4159 == 0) ? 0x1 : 0x0))
  t115 = zext<?>(v4178)
  t116 = zext<?>(v4186)
  t117 = concat(0x0, (((v4123 == 0) ? 0x1 : 0x0) | 0x1))
  t118 = zext<?>(v4202)
  t119 = zext<?>(v4205)
  t120 = (v4231 * v4213)
  t121 = (v4237 + v4233)
  t122 = (v4239 * v2051)
  t123 = (v4499 - v4314)
  t124 = (v4905 ^ v3321)
  t125 = (v4933 - v4913)
  t126 = (v4948 + v4940)
  t127 = (v7710 >> 0x2)
  t128 = zext<?>(v7730)
  t129 = (v7731 * v7702)
  t130 = zext<?>(v7748)
  t131 = zext<?>(v7822)
  t132 = zext<?>(v7834)
  t133 = zext<?>(v7842)
  t134 = zext<?>(v7851)
  t135 = zext<?>(v7860)
  t136 = zext<?>(v7863)
  t137 = zext<?>(v7872)
  t138 = zext<?>(v7879)
  t139 = zext<?>(v7887)
  t140 = zext<?>(v7895)
  t141 = zext<?>(v7928)
  t142 = zext<?>(v7931)
  t143 = concat(0x0, (((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7990)
  t145 = zext<?>(v8003)
  t146 = zext<?>(v8029)
  t147 = concat(0x0, ((v8046 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v8054)
  t149 = zext<?>(v8068)
  t150 = zext<?>(v8077)
  t151 = concat(0x0, (((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v8104)
  t153 = zext<?>(v8117)
  t154 = zext<?>(v8125)
  t155 = zext<?>(v8134)
  t156 = zext<?>(v8143)
  t157 = zext<?>(v8158)
  t158 = zext<?>(v8166)
  t159 = zext<?>(v8192)
  t160 = concat(extract<63:8>(v8144), (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v8217)
  t162 = concat(extract<63:8>(v8218), ((v8231 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, ((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v8144), 0x0)
  t166 = concat(extract<63:8>(v8193), extract<7:0>(v8192))
  t167 = concat(extract<63:8>(v8193), (extract<7:0>(v8192) + (((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0))))
  t168 = concat(0x0, ((v8335 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((v8046 == 1) ? 0x1 : 0x0) & ((v8335 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x6a, ((v8350 == 1) ? 0x1 : 0x0))
  t171 = concat(0x6a, (((v8350 == 1) ? 0x1 : 0x0) | (((v8046 == 1) ? 0x1 : 0x0) & ((v8335 == 1) ? 0x1 : 0x0))))
  t172 = zext<?>(v8365)
  t173 = zext<?>(v8373)
  t174 = concat(extract<63:8>(v8374), (extract<7:0>((v8322 + v8322)) | extract<7:0>(v8365)))
  t175 = zext<?>(v8383)
  t176 = zext<?>(v8391)
  t177 = concat(extract<63:8>(v8392), ((v8405 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v8392), (((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v8392), ((((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0) | ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0))))
  t181 = concat(extract<63:8>(v8392), (((((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0) | ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0))) + (extract<7:0>((v8322 + v8322)) | extract<7:0>(v8365))))
  t182 = concat(0x6a, ((((v8350 == 1) ? 0x1 : 0x0) | (((v8046 == 1) ? 0x1 : 0x0) & ((v8335 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8192) + (((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)))))
  t183 = zext<?>(v8453)
  t184 = concat(extract<63:8>(v8392), ~((((((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0) | ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0))) + (extract<7:0>((v8322 + v8322)) | extract<7:0>(v8365)))))
  t185 = concat(0x6a, (((((v8350 == 1) ? 0x1 : 0x0) | (((v8046 == 1) ? 0x1 : 0x0) & ((v8335 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8192) + (((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)))) + ~((((((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0) | ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0))) + (extract<7:0>((v8322 + v8322)) | extract<7:0>(v8365))))))
  t186 = zext<?>(v8472)
  t187 = zext<?>(v8475)
  t188 = zext<?>(v8483)
  t189 = (v8795 ^ v8791)
  t190 = (v8797 * v8791)
  t191 = (v8808 >> 0x3c)
  t192 = (v8817 >> 0x20)
  t193 = (v8819 >> (zext<64>(extract<7:0>(v8810)) & 0x3f))
  t194 = (v8835 ^ v8833)
  t195 = (v8837 * v8833)
  t196 = (v8848 >> 0x3c)
  t197 = (v8857 >> 0x20)
  t198 = (v8859 >> (zext<64>(extract<7:0>(v8850)) & 0x3f))
  t199 = (v8826 ^ v8804)
  t200 = (v8873 * v8791)
  t201 = (v8866 ^ v8844)
  t202 = (v8884 * v8833)
  t203 = (v8897 ^ v8895)
  t204 = (v8899 * v8895)
  t205 = (v8910 >> 0x3c)
  t206 = (v8919 >> 0x20)
  t207 = (v8921 >> (zext<64>(extract<7:0>(v8912)) & 0x3f))
  t208 = (v8928 ^ v8906)
  t209 = (v8935 * v8895)
  t210 = (v8942 ^ v8880)
  t211 = (v8955 ^ v8953)
  t212 = (v8957 * v8953)
  t213 = (v8968 >> 0x3c)
  t214 = (v8977 >> 0x20)
  t215 = (v8979 >> (zext<64>(extract<7:0>(v8970)) & 0x3f))
  t216 = (v8993 ^ v8946)
  t217 = (v8986 ^ v8964)
  t218 = (v9002 * v8953)
  t219 = (v9009 ^ v8880)
  t220 = (v9020 ^ v9013)
  t221 = (v8891 ^ v8880)
  t222 = (v9047 + v9029)
  t223 = (v9022 | v8995)
  t224 = concat(0x0, ((v9069 == 1) ? 0x1 : 0x0))
  t225 = (v9075 ^ v9073)
  t226 = (v9077 * v9073)
  t227 = (v9088 >> 0x3c)
  t228 = (v9097 >> 0x20)
  t229 = (v9099 >> (zext<64>(extract<7:0>(v9090)) & 0x3f))
  t230 = (v9106 ^ v9084)
  t231 = (v9113 * v9073)
  t232 = (v9120 ^ v8880)
  t233 = concat(0x0, ((v9139 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v9145)
  t235 = (v9159 ^ v9155)
  t236 = (v9161 * v9155)
  t237 = (v9172 >> 0x3c)
  t238 = (v9181 >> 0x20)
  t239 = (v9183 >> (zext<64>(extract<7:0>(v9174)) & 0x3f))
  t240 = (v9190 ^ v9168)
  t241 = (v9197 * v9155)
  t242 = (v9204 ^ v3139)
  t243 = (v9049 * v9153)
  t244 = (v9261 - v9248)
  t245 = (v9287 - v9279)
  t246 = (v9297 + v9289)
  t247 = (v9309 ^ v9307)
  t248 = (v9311 * v9307)
  t249 = (v9322 >> 0x3c)
  t250 = (v9331 >> 0x20)
  t251 = (v9333 >> (zext<64>(extract<7:0>(v9324)) & 0x3f))
  t252 = (v9340 ^ v9318)
  t253 = (v9347 * v9307)
  t254 = (v9354 ^ v3460)
  t255 = (v9388 - v9380)
  t256 = (v9398 + v9390)
  t257 = (v9422 - v9414)
  t258 = (v9438 - v9414)
  t259 = (v9458 ^ v9456)
  t260 = (v9460 * v9456)
  t261 = (v9471 >> 0x3c)
  t262 = (v9480 >> 0x20)
  t263 = (v9482 >> (zext<64>(extract<7:0>(v9473)) & 0x3f))
  t264 = (v9489 ^ v9467)
  t265 = (v9496 * v9456)
  t266 = (v9503 ^ v3729)
  t267 = (v9531 - v9414)
  t268 = (v9557 + v9549)
  t269 = (v9414 + v4273)
  t270 = (v9591 + v9583)
  t271 = (v9626 - v9628)
  t272 = (v9630 * v9719)
  t273 = (v9737 + v9628)
  t274 = (v9797 * v9762)
  t275 = -(v9762)
  t276 = (v9854 + v9833)
  t277 = (v9911 + v9903)
  t278 = (v10030 * v10032)
  t279 = (v10032 - v10022)
  t280 = (v9691 * v10038)
  t281 = (v10034 - v10022)
  t282 = (v10050 - v10046)
  t283 = (v10038 - v10046)
  t284 = (v10046 + v10022)
  t285 = zext<?>(v10568)
  t286 = (v10569 + v10558)
  t287 = zext<?>(v10599)
  t288 = (v10600 + v10600)
  t289 = (v10579 - v10607)
  t290 = zext<?>(v10625)
  t291 = zext<?>(v10628)
  t292 = zext<?>(v10636)
  t293 = (v10617 + v10647)
  t294 = (v10649 - v10637)
  t295 = (v10659 & v10667)
  t296 = (v10692 * v10685)
  t297 = (v10615 & v10718)
  t298 = (v10645 & v10718)
  t299 = (v10657 & v10718)
  t300 = concat(0x0, (((~(v11299) & ~(v11303)) == 1) ? 0x1 : 0x0))
  t301 = concat(0x0, (((~(v11333) & ~(v11337)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v11351)
  t303 = zext<?>(v11396)
  t304 = zext<?>(v11405)
  t305 = (v11418 ^ v11414)
  t306 = (v11420 * v11414)
  t307 = (v11431 >> 0x3c)
  t308 = (v11440 >> 0x20)
  t309 = (v11442 >> (zext<64>(extract<7:0>(v11433)) & 0x3f))
  t310 = (v11406 << 0x27)
  t311 = (v11456 | v10669)
  t312 = (v11449 ^ v11427)
  t313 = (v11470 * v11414)
  t314 = (v11483 ^ v11481)
  t315 = (v11485 * v11481)
  t316 = (v11496 >> 0x3c)
  t317 = (v11505 >> 0x20)
  t318 = (v11507 >> (zext<64>(extract<7:0>(v11498)) & 0x3f))
  t319 = (v11514 ^ v11492)
  t320 = (v11521 * v11481)
  t321 = (v11528 ^ v11477)
  t322 = (v11539 ^ v11532)
  t323 = (v11559 + v11541)
  t324 = (v11569 ^ v11532)
  t325 = (v11578 + v11571)
  t326 = (v11588 & v11590)
  t327 = (v11592 * v6040)
  t328 = zext<?>(v11605)
  t329 = (v11580 >> 0x13)
  t330 = (v11616 & v11590)
  t331 = (v11623 * v6058)
  t332 = (v11634 << 0x13)
  t333 = (v11642 + v11599)
  t334 = (v11669 + v11606)
  t335 = zext<?>(v11761)
  t336 = (v11762 + v11762)
  t337 = zext<?>(v11777)
  t338 = (v11751 + v11778)
  t339 = (v11791 - v11769)
  t340 = (v11801 - v11769)
  t341 = zext<?>(v11811)
  t342 = zext<?>(v11814)
  t343 = (v11815 + v11815)
  t344 = (v11793 - v11822)
  t345 = (v11463 * v11840)
  t346 = (v11741 & v11875)
  t347 = (v11759 & v11875)
  t348 = (v11830 & v11875)
  t349 = (v11751 & v11875)
  t350 = (v11803 & v11875)
  t351 = (v11912 >> 0x27)
  t352 = concat(0x0, (((~(v11930) & ~(v11934)) == 1) ? 0x1 : 0x0))
  t353 = (v11561 >> 0x26)
  t354 = concat(0x0, (((~(v11972) & ~(v11976)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v11988)
  t356 = (v11832 & v11875)
  t357 = zext<?>(v12012)
  t358 = zext<?>(v12021)
  t359 = zext<?>(v12086)
  t360 = concat(0x0, 0x0, 0x0, 0x0, v11014, v11015, v11016, v11017)
  t361 = zext<?>(v12117)
  t362 = zext<?>(v12126)
  t363 = (v12127 << 0x27)
  t364 = (v12135 | v11997)
  t365 = (v12149 * v12142)
  t366 = (v12322 - v12115)
  t367 = (v12324 * v4213)
  t368 = (v12332 + v12115)
  t369 = (v12407 ^ v11532)
  t370 = (v12416 + v12409)
  t371 = zext<?>(v12426)
  t372 = (v12452 + v12462)
  t373 = zext<?>(v12466)
  t374 = (v12467 + v12467)
  t375 = (v12464 - v12476)
  t376 = (v12450 & v11875)
  t377 = (v12460 & v11875)
  t378 = (v12484 & v11875)
  t379 = (v12418 >> 0x27)
  t380 = concat(0x0, (((~(v12547) & ~(v12551)) == 1) ? 0x1 : 0x0))
  t381 = (v12486 & v11875)
  t382 = concat(0x0, (((~(v12571) & ~(v12575)) == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v12587)
  t384 = zext<?>(v12697)
  t385 = (v12698 << 0x27)
  t386 = (v12706 | v12555)
  t387 = (v12720 * v12713)
  t388 = (v12785 - v10022)
  t389 = (v12795 * v12797)
  t390 = (v12803 * v12797)
  t391 = (v12809 * v12797)
  t392 = (v12833 * v12835)
  t393 = (v12859 * v12835)
  t394 = (v13070 * v9719)
  t395 = (v13103 - v13101)
  t396 = (v13133 + v12799)
  t397 = (v13143 - v13135)
  t398 = (v13129 - v13135)
  t399 = (v12787 - v13183)
  t400 = (v13199 - v13167)
  t401 = (v13239 - v13215)
  t402 = (v13320 + v9358)
  t403 = (v13362 + v13332)
  t404 = (v13372 - v13374)
  t405 = (v13384 - v13374)
  t406 = (v13374 + v13332)
  t407 = (v13322 + v13423)
  t408 = (v13598 + v12811)
  t409 = (v13612 - v13364)
  t410 = (v13624 + v13632)
  t411 = (v13653 - v13614)
  t412 = (v13675 + v13673)
  t413 = (v13693 + v13685)
  t414 = (v13773 + v13765)
  t415 = (v13793 + v13785)
  t416 = (v13834 + v13826)
  t417 = (v13632 + v13848)
  t418 = (v13876 + v13868)
  t419 = (v13898 + v13890)
  t420 = (v12805 + v4316)
  t421 = (v13968 + v13960)
  t422 = (v13970 + v9607)
  t423 = (v14142 * v14140)
  t424 = (v14148 >> 0x20)
  t425 = (v14157 >> 0x3c)
  t426 = (v14150 >> (zext<64>(extract<7:0>(v14159)) & 0x3f))
  t427 = (v14166 ^ v14144)
  t428 = (v14173 * v14140)
  t429 = (v14180 ^ v14138)
  t430 = (v14191 * v14184)
  t431 = (v14197 ^ v14138)
  t432 = (v14199 ^ v14193)
  t433 = (v14213 * v14184)
  t434 = (v14219 ^ v14215)
  t435 = (v14228 * v14184)
  t436 = (v14234 - v14230)
  t437 = extract<63:56>(v2048)
  t438 = extract<55:48>(v2048)
  t439 = extract<47:40>(v2048)
  t440 = extract<39:32>(v2048)
  t441 = extract<31:24>(v2048)
  t442 = extract<23:16>(v2048)
  t443 = extract<15:8>(v2048)
  t444 = extract<63:56>(v2050)
  t445 = extract<55:48>(v2050)
  t446 = extract<47:40>(v2050)
  t447 = extract<39:32>(v2050)
  t448 = extract<31:24>(v2050)
  t449 = extract<23:16>(v2050)
  t450 = extract<15:8>(v2050)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2058)
  t459 = extract<55:48>(v2058)
  t460 = extract<47:40>(v2058)
  t461 = extract<39:32>(v2058)
  t462 = extract<31:24>(v2058)
  t463 = extract<23:16>(v2058)
  t464 = extract<15:8>(v2058)
  t465 = extract<63:56>(v2056)
  t466 = extract<55:48>(v2056)
  t467 = extract<47:40>(v2056)
  t468 = extract<39:32>(v2056)
  t469 = extract<31:24>(v2056)
  t470 = extract<23:16>(v2056)
  t471 = extract<15:8>(v2056)
  t472 = extract<63:56>(v2051)
  t473 = extract<55:48>(v2051)
  t474 = extract<47:40>(v2051)
  t475 = extract<39:32>(v2051)
  t476 = extract<31:24>(v2051)
  t477 = extract<23:16>(v2051)
  t478 = extract<15:8>(v2051)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2055)
  t487 = extract<55:48>(v2055)
  t488 = extract<47:40>(v2055)
  t489 = extract<39:32>(v2055)
  t490 = extract<31:24>(v2055)
  t491 = extract<23:16>(v2055)
  t492 = extract<15:8>(v2055)
  t493 = extract<63:56>(v2057)
  t494 = extract<55:48>(v2057)
  t495 = extract<47:40>(v2057)
  t496 = extract<39:32>(v2057)
  t497 = extract<31:24>(v2057)
  t498 = extract<23:16>(v2057)
  t499 = extract<15:8>(v2057)
  t500 = extract<63:56>(v2403)
  t501 = extract<55:48>(v2403)
  t502 = extract<47:40>(v2403)
  t503 = extract<39:32>(v2403)
  t504 = extract<31:24>(v2403)
  t505 = extract<23:16>(v2403)
  t506 = extract<15:8>(v2403)
  t507 = extract<63:56>(v2059)
  t508 = extract<55:48>(v2059)
  t509 = extract<47:40>(v2059)
  t510 = extract<39:32>(v2059)
  t511 = extract<31:24>(v2059)
  t512 = extract<23:16>(v2059)
  t513 = extract<15:8>(v2059)
  t514 = extract<63:56>(v2049)
  t515 = extract<55:48>(v2049)
  t516 = extract<47:40>(v2049)
  t517 = extract<39:32>(v2049)
  t518 = extract<31:24>(v2049)
  t519 = extract<23:16>(v2049)
  t520 = extract<15:8>(v2049)
  t521 = extract<63:56>(v3143)
  t522 = extract<55:48>(v3143)
  t523 = extract<47:40>(v3143)
  t524 = extract<39:32>(v3143)
  t525 = extract<31:24>(v3143)
  t526 = extract<23:16>(v3143)
  t527 = extract<15:8>(v3143)
  t528 = extract<63:56>(v3030)
  t529 = extract<55:48>(v3030)
  t530 = extract<47:40>(v3030)
  t531 = extract<39:32>(v3030)
  t532 = extract<31:24>(v3030)
  t533 = extract<23:16>(v3030)
  t534 = extract<15:8>(v3030)
  t535 = extract<63:56>(v3139)
  t536 = extract<55:48>(v3139)
  t537 = extract<47:40>(v3139)
  t538 = extract<39:32>(v3139)
  t539 = extract<31:24>(v3139)
  t540 = extract<23:16>(v3139)
  t541 = extract<15:8>(v3139)
  t542 = extract<63:56>(v3285)
  t543 = extract<55:48>(v3285)
  t544 = extract<47:40>(v3285)
  t545 = extract<39:32>(v3285)
  t546 = extract<31:24>(v3285)
  t547 = extract<23:16>(v3285)
  t548 = extract<15:8>(v3285)
  t549 = extract<63:56>(v3321)
  t550 = extract<55:48>(v3321)
  t551 = extract<47:40>(v3321)
  t552 = extract<39:32>(v3321)
  t553 = extract<31:24>(v3321)
  t554 = extract<23:16>(v3321)
  t555 = extract<15:8>(v3321)
  t556 = extract<63:56>(v3384)
  t557 = extract<55:48>(v3384)
  t558 = extract<47:40>(v3384)
  t559 = extract<39:32>(v3384)
  t560 = extract<31:24>(v3384)
  t561 = extract<23:16>(v3384)
  t562 = extract<15:8>(v3384)
  t563 = extract<63:56>(v3344)
  t564 = extract<55:48>(v3344)
  t565 = extract<47:40>(v3344)
  t566 = extract<39:32>(v3344)
  t567 = extract<31:24>(v3344)
  t568 = extract<23:16>(v3344)
  t569 = extract<15:8>(v3344)
  t570 = extract<63:56>(v3460)
  t571 = extract<55:48>(v3460)
  t572 = extract<47:40>(v3460)
  t573 = extract<39:32>(v3460)
  t574 = extract<31:24>(v3460)
  t575 = extract<23:16>(v3460)
  t576 = extract<15:8>(v3460)
  t577 = extract<63:56>(v3636)
  t578 = extract<55:48>(v3636)
  t579 = extract<47:40>(v3636)
  t580 = extract<39:32>(v3636)
  t581 = extract<31:24>(v3636)
  t582 = extract<23:16>(v3636)
  t583 = extract<15:8>(v3636)
  t584 = extract<63:56>(v3729)
  t585 = extract<55:48>(v3729)
  t586 = extract<47:40>(v3729)
  t587 = extract<39:32>(v3729)
  t588 = extract<31:24>(v3729)
  t589 = extract<23:16>(v3729)
  t590 = extract<15:8>(v3729)
  t591 = (v3969 - v3976)
  t592 = (extract<31:0>(v4174) | 0x1)
  t593 = (v4178 & 0x53)
  t594 = (((v4123 == 0) ? 0x1 : 0x0) | 0x1)
  t595 = zext<?>(v4201)
  t596 = (v4202 & v4186)
  t597 = extract<63:56>(v4213)
  t598 = extract<55:48>(v4213)
  t599 = extract<47:40>(v4213)
  t600 = extract<39:32>(v4213)
  t601 = extract<31:24>(v4205)
  t602 = extract<23:16>(v4205)
  t603 = extract<15:8>(v4205)
  t604 = extract<63:56>(v4258)
  t605 = extract<55:48>(v4258)
  t606 = extract<47:40>(v4258)
  t607 = extract<39:32>(v4258)
  t608 = extract<31:24>(v4258)
  t609 = extract<23:16>(v4258)
  t610 = extract<15:8>(v4258)
  t611 = extract<63:56>(v4286)
  t612 = extract<55:48>(v4286)
  t613 = extract<47:40>(v4286)
  t614 = extract<39:32>(v4286)
  t615 = extract<31:24>(v4286)
  t616 = extract<23:16>(v4286)
  t617 = extract<15:8>(v4286)
  t618 = extract<63:56>(v4301)
  t619 = extract<55:48>(v4301)
  t620 = extract<47:40>(v4301)
  t621 = extract<39:32>(v4301)
  t622 = extract<31:24>(v4301)
  t623 = extract<23:16>(v4301)
  t624 = extract<15:8>(v4301)
  t625 = extract<63:56>(v4342)
  t626 = extract<55:48>(v4342)
  t627 = extract<47:40>(v4342)
  t628 = extract<39:32>(v4342)
  t629 = extract<31:24>(v4342)
  t630 = extract<23:16>(v4342)
  t631 = extract<15:8>(v4342)
  t632 = extract<63:56>(v4381)
  t633 = extract<55:48>(v4381)
  t634 = extract<47:40>(v4381)
  t635 = extract<39:32>(v4381)
  t636 = extract<31:24>(v4381)
  t637 = extract<23:16>(v4381)
  t638 = extract<15:8>(v4381)
  t639 = extract<63:56>(v4394)
  t640 = extract<55:48>(v4394)
  t641 = extract<47:40>(v4394)
  t642 = extract<39:32>(v4394)
  t643 = extract<31:24>(v4394)
  t644 = extract<23:16>(v4394)
  t645 = extract<15:8>(v4394)
  t646 = extract<63:56>(v4314)
  t647 = extract<55:48>(v4314)
  t648 = extract<47:40>(v4314)
  t649 = extract<39:32>(v4314)
  t650 = extract<31:24>(v4314)
  t651 = extract<23:16>(v4314)
  t652 = extract<15:8>(v4314)
  t653 = extract<63:56>(v4913)
  t654 = extract<55:48>(v4913)
  t655 = extract<47:40>(v4913)
  t656 = extract<39:32>(v4913)
  t657 = extract<31:24>(v4913)
  t658 = extract<23:16>(v4913)
  t659 = extract<15:8>(v4913)
  t660 = extract<63:56>(v4962)
  t661 = extract<55:48>(v4962)
  t662 = extract<47:40>(v4962)
  t663 = extract<39:32>(v4962)
  t664 = extract<31:24>(v4962)
  t665 = extract<23:16>(v4962)
  t666 = extract<15:8>(v4962)
  t667 = extract<63:56>(v6588)
  t668 = extract<55:48>(v6588)
  t669 = extract<47:40>(v6588)
  t670 = extract<39:32>(v6588)
  t671 = extract<31:24>(v6588)
  t672 = extract<23:16>(v6588)
  t673 = extract<15:8>(v6588)
  t674 = extract<63:56>(v7712)
  t675 = extract<55:48>(v7712)
  t676 = extract<47:40>(v7712)
  t677 = extract<39:32>(v7712)
  t678 = extract<31:24>(v7712)
  t679 = extract<23:16>(v7712)
  t680 = extract<15:8>(v7712)
  t681 = extract<31:0>(v7712)
  t682 = extract<31:0>(v7733)
  t683 = extract<63:56>(v7733)
  t684 = extract<55:48>(v7733)
  t685 = extract<47:40>(v7733)
  t686 = extract<39:32>(v7733)
  t687 = extract<31:24>(v7733)
  t688 = extract<23:16>(v7733)
  t689 = extract<15:8>(v7733)
  t690 = (v7748 & 0x7fff)
  t691 = (v7748 & 0x3263)
  t692 = (v7834 + v7834)
  t693 = -(v7842)
  t694 = extract<31:0>((v7776 + v7852))
  t695 = (v7860 + 0x3263)
  t696 = extract<31:0>((v7776 + v7830))
  t697 = (v7872 & 0x7fff)
  t698 = (v7863 & 0x7fff)
  t699 = extract<31:0>(v7751)
  t700 = (v7928 >> 0xf)
  t701 = -(extract<15:0>(v7822))
  t702 = (v7931 + extract<31:0>(v7971))
  t703 = (v7990 & 0x7fff)
  t704 = (v7887 - 0x3263)
  t705 = extract<31:0>((v8019 + v8052))
  t706 = extract<63:56>(v8055)
  t707 = extract<55:48>(v8055)
  t708 = extract<47:40>(v8055)
  t709 = extract<39:32>(v8055)
  t710 = extract<31:24>((v8019 + v8052))
  t711 = extract<23:16>((v8019 + v8052))
  t712 = extract<15:8>((v8019 + v8052))
  t713 = (v7990 + v7990)
  t714 = (v8068 & 0x548a)
  t715 = (extract<15:0>(v7895) - extract<15:0>(v7887))
  t716 = (0x6a45 + v8054)
  t717 = (v8104 & 0x7fff)
  t718 = (v8104 - extract<31:0>(v8100))
  t719 = (v8125 - v8077)
  t720 = (0x7fff & v8134)
  t721 = extract<31:24>(v8143)
  t722 = extract<23:16>(v8143)
  t723 = extract<15:8>(v8143)
  t724 = (v8134 << 0xf)
  t725 = (v8158 | v7895)
  t726 = extract<31:24>(v8166)
  t727 = extract<23:16>(v8166)
  t728 = extract<15:8>(v8166)
  t729 = (extract<31:0>(v8190) >> 0x1e)
  t730 = -(extract<15:0>(v8003))
  t731 = (v8217 & 0x7fff)
  t732 = (extract<31:0>((v8019 + v8052)) & 0x7fff)
  t733 = (v8117 - 0x6a45)
  t734 = (v8029 >> 0xe)
  t735 = extract<31:0>((v8322 + v8322))
  t736 = (v8077 | extract<31:0>(v8100))
  t737 = -(v8383)
  t738 = (v8391 & 0x7fff)
  t739 = (extract<15:0>(v8143) - extract<15:0>(v8117))
  t740 = (v8166 & 0x3fffffff)
  t741 = (((((v8350 == 1) ? 0x1 : 0x0) | (((v8046 == 1) ? 0x1 : 0x0) & ((v8335 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8192) + (((((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0) & ((v8231 == 1) ? 0x1 : 0x0)) | (((~(v8209) & ~(v8213)) == 1) ? 0x1 : 0x0)))) + ~((((((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0) | ((((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0) & ((v8405 == 1) ? 0x1 : 0x0))) + (extract<7:0>((v8322 + v8322)) | extract<7:0>(v8365)))))
  t742 = zext<?>(v8471)
  t743 = (v8472 << 0x1e)
  t744 = (v8453 | v8475)
  t745 = extract<31:24>(v8483)
  t746 = extract<23:16>(v8483)
  t747 = extract<15:8>(v8483)
  t748 = extract<63:56>(v9029)
  t749 = extract<55:48>(v9029)
  t750 = extract<47:40>(v9029)
  t751 = extract<39:32>(v9029)
  t752 = extract<31:24>(v9029)
  t753 = extract<23:16>(v9029)
  t754 = extract<15:8>(v9029)
  t755 = (v9124 - v9131)
  t756 = (extract<31:0>(v9143) & extract<31:0>(v9071))
  t757 = extract<63:56>(v9208)
  t758 = extract<55:48>(v9208)
  t759 = extract<47:40>(v9208)
  t760 = extract<39:32>(v9208)
  t761 = extract<31:24>(v9208)
  t762 = extract<23:16>(v9208)
  t763 = extract<15:8>(v9208)
  t764 = extract<63:56>(v9358)
  t765 = extract<55:48>(v9358)
  t766 = extract<47:40>(v9358)
  t767 = extract<39:32>(v9358)
  t768 = extract<31:24>(v9358)
  t769 = extract<23:16>(v9358)
  t770 = extract<15:8>(v9358)
  t771 = extract<63:56>(v9507)
  t772 = extract<55:48>(v9507)
  t773 = extract<47:40>(v9507)
  t774 = extract<39:32>(v9507)
  t775 = extract<31:24>(v9507)
  t776 = extract<23:16>(v9507)
  t777 = extract<15:8>(v9507)
  t778 = extract<63:56>(v9607)
  t779 = extract<55:48>(v9607)
  t780 = extract<47:40>(v9607)
  t781 = extract<39:32>(v9607)
  t782 = extract<31:24>(v9607)
  t783 = extract<23:16>(v9607)
  t784 = extract<15:8>(v9607)
  t785 = extract<63:56>(v9252)
  t786 = extract<55:48>(v9252)
  t787 = extract<47:40>(v9252)
  t788 = extract<39:32>(v9252)
  t789 = extract<31:24>(v9145)
  t790 = extract<23:16>(v9145)
  t791 = extract<15:8>(v9145)
  t792 = extract<63:56>(v9719)
  t793 = extract<55:48>(v9719)
  t794 = extract<47:40>(v9719)
  t795 = extract<39:32>(v9719)
  t796 = extract<63:56>(v9741)
  t797 = extract<55:48>(v9741)
  t798 = extract<47:40>(v9741)
  t799 = extract<39:32>(v9741)
  t800 = extract<31:24>(v9741)
  t801 = extract<23:16>(v9741)
  t802 = extract<15:8>(v9741)
  t803 = extract<63:56>(v9945)
  t804 = extract<55:48>(v9945)
  t805 = extract<47:40>(v9945)
  t806 = extract<39:32>(v9945)
  t807 = extract<31:24>(v9945)
  t808 = extract<23:16>(v9945)
  t809 = extract<15:8>(v9945)
  t810 = extract<63:56>(v10117)
  t811 = extract<55:48>(v10117)
  t812 = extract<47:40>(v10117)
  t813 = extract<39:32>(v10117)
  t814 = extract<31:24>(v10117)
  t815 = extract<23:16>(v10117)
  t816 = extract<15:8>(v10117)
  t817 = extract<31:0>(v10566)
  t818 = (0xea0f0d00 & extract<31:0>(v10566))
  t819 = extract<31:0>(v10617)
  t820 = (v10625 & 0x7fb5a859)
  t821 = (v10628 + v10628)
  t822 = extract<63:56>(v10815)
  t823 = extract<55:48>(v10815)
  t824 = extract<47:40>(v10815)
  t825 = extract<39:32>(v10815)
  t826 = extract<31:24>(v10815)
  t827 = extract<23:16>(v10815)
  t828 = extract<15:8>(v10815)
  t829 = extract<63:56>(v10847)
  t830 = extract<55:48>(v10847)
  t831 = extract<47:40>(v10847)
  t832 = extract<39:32>(v10847)
  t833 = extract<31:24>(v10847)
  t834 = extract<23:16>(v10847)
  t835 = extract<15:8>(v10847)
  t836 = extract<63:56>(v10865)
  t837 = extract<55:48>(v10865)
  t838 = extract<47:40>(v10865)
  t839 = extract<39:32>(v10865)
  t840 = extract<31:24>(v10865)
  t841 = extract<23:16>(v10865)
  t842 = extract<15:8>(v10865)
  t843 = extract<7:0>(v8483)
  t844 = (v10840 - v11295)
  t845 = (v10847 - v11295)
  t846 = (v11341 - v10669)
  t847 = (extract<31:0>(v11339) + zext<?>(v11345))
  t848 = (v11341 - v11386)
  t849 = (extract<31:0>(v11305) + zext<?>(v11390))
  t850 = (v11396 - v11351)
  t851 = extract<63:56>(v11532)
  t852 = extract<55:48>(v11532)
  t853 = extract<47:40>(v11532)
  t854 = extract<39:32>(v11532)
  t855 = extract<31:24>(v11532)
  t856 = extract<23:16>(v11532)
  t857 = extract<15:8>(v11532)
  t858 = (extract<31:0>(v11603) * extract<31:0>(v11580))
  t859 = extract<63:56>(v11606)
  t860 = extract<55:48>(v11606)
  t861 = extract<47:40>(v11606)
  t862 = extract<39:32>(v11606)
  t863 = extract<31:24>(v11605)
  t864 = extract<23:16>(v11605)
  t865 = extract<15:8>(v11605)
  t866 = (extract<31:0>(v11743) & v11605)
  t867 = extract<31:0>(v11649)
  t868 = extract<63:56>(v11778)
  t869 = extract<55:48>(v11778)
  t870 = extract<47:40>(v11778)
  t871 = extract<39:32>(v11778)
  t872 = extract<31:24>(v11649)
  t873 = extract<23:16>(v11649)
  t874 = extract<15:8>(v11649)
  t875 = extract<31:0>(v11803)
  t876 = (v11811 & extract<31:0>(v11649))
  t877 = (v11884 - v11898)
  t878 = (v11905 - v11898)
  t879 = (v11877 - v11884)
  t880 = zext<?>(v11982)
  t881 = (v11891 - v11997)
  t882 = ((v11988 + extract<31:0>(v11978)) + zext<?>(v12006))
  t883 = extract<31:0>(v11914)
  t884 = (v12021 + zext<?>(v12080))
  t885 = (v11891 - v11778)
  t886 = ((v12086 + extract<31:0>(v11936)) + zext<?>(v12105))
  t887 = (v12117 - v12012)
  t888 = extract<63:56>(v12336)
  t889 = extract<55:48>(v12336)
  t890 = extract<47:40>(v12336)
  t891 = extract<39:32>(v12336)
  t892 = extract<31:24>(v12336)
  t893 = extract<23:16>(v12336)
  t894 = extract<15:8>(v12336)
  t895 = extract<31:0>(v12418)
  t896 = (extract<31:0>(v12452) & v11605)
  t897 = -(v12510)
  t898 = (v12555 - v12524)
  t899 = (v12524 - v12474)
  t900 = ((extract<31:0>(v12553) + extract<31:0>(v12531)) + zext<?>(v12581))
  t901 = (v12510 - v12517)
  t902 = extract<63:56>(v12606)
  t903 = extract<55:48>(v12606)
  t904 = extract<47:40>(v12606)
  t905 = extract<39:32>(v12606)
  t906 = extract<31:24>(v12606)
  t907 = extract<23:16>(v12606)
  t908 = extract<15:8>(v12606)
  t909 = extract<63:56>(v12619)
  t910 = extract<55:48>(v12619)
  t911 = extract<47:40>(v12619)
  t912 = extract<39:32>(v12619)
  t913 = extract<31:24>(v12619)
  t914 = extract<23:16>(v12619)
  t915 = extract<15:8>(v12619)
  t916 = extract<63:56>(v12632)
  t917 = extract<55:48>(v12632)
  t918 = extract<47:40>(v12632)
  t919 = extract<39:32>(v12632)
  t920 = extract<31:24>(v12632)
  t921 = extract<23:16>(v12632)
  t922 = extract<15:8>(v12632)
  t923 = extract<63:56>(v12645)
  t924 = extract<55:48>(v12645)
  t925 = extract<47:40>(v12645)
  t926 = extract<39:32>(v12645)
  t927 = extract<31:24>(v12645)
  t928 = extract<23:16>(v12645)
  t929 = extract<15:8>(v12645)
  t930 = extract<63:56>(v12658)
  t931 = extract<55:48>(v12658)
  t932 = extract<47:40>(v12658)
  t933 = extract<39:32>(v12658)
  t934 = extract<31:24>(v12658)
  t935 = extract<23:16>(v12658)
  t936 = extract<15:8>(v12658)
  t937 = extract<63:56>(v12684)
  t938 = extract<55:48>(v12684)
  t939 = extract<47:40>(v12684)
  t940 = extract<39:32>(v12684)
  t941 = extract<31:24>(v12684)
  t942 = extract<23:16>(v12684)
  t943 = extract<15:8>(v12684)
  t944 = (v12587 - (extract<31:0>(v12577) + zext<?>(v12598)))
  t945 = extract<63:56>(v13082)
  t946 = extract<55:48>(v13082)
  t947 = extract<47:40>(v13082)
  t948 = extract<39:32>(v13082)
  t949 = extract<31:24>(v13082)
  t950 = extract<23:16>(v13082)
  t951 = extract<15:8>(v13082)
  t952 = extract<63:56>(v13301)
  t953 = extract<55:48>(v13301)
  t954 = extract<47:40>(v13301)
  t955 = extract<39:32>(v13301)
  t956 = extract<31:24>(v13301)
  t957 = extract<23:16>(v13301)
  t958 = extract<15:8>(v13301)
  t959 = extract<63:56>(v13394)
  t960 = extract<55:48>(v13394)
  t961 = extract<47:40>(v13394)
  t962 = extract<39:32>(v13394)
  t963 = extract<31:24>(v13394)
  t964 = extract<23:16>(v13394)
  t965 = extract<15:8>(v13394)
  t966 = extract<63:56>(v13707)
  t967 = extract<55:48>(v13707)
  t968 = extract<47:40>(v13707)
  t969 = extract<39:32>(v13707)
  t970 = extract<31:24>(v13707)
  t971 = extract<23:16>(v13707)
  t972 = extract<15:8>(v13707)
  t973 = extract<63:56>(v13807)
  t974 = extract<55:48>(v13807)
  t975 = extract<47:40>(v13807)
  t976 = extract<39:32>(v13807)
  t977 = extract<31:24>(v13807)
  t978 = extract<23:16>(v13807)
  t979 = extract<15:8>(v13807)
  t980 = extract<63:56>(v14034)
  t981 = extract<55:48>(v14034)
  t982 = extract<47:40>(v14034)
  t983 = extract<39:32>(v14034)
  t984 = extract<31:24>(v14034)
  t985 = extract<23:16>(v14034)
  t986 = extract<15:8>(v14034)
  t987 = extract<63:56>(v14066)
  t988 = extract<55:48>(v14066)
  t989 = extract<47:40>(v14066)
  t990 = extract<39:32>(v14066)
  t991 = extract<31:24>(v14066)
  t992 = extract<23:16>(v14066)
  t993 = extract<15:8>(v14066)
  t994 = extract<63:56>(v14064)
  t995 = extract<55:48>(v14064)
  t996 = extract<47:40>(v14064)
  t997 = extract<39:32>(v14064)
  t998 = extract<31:24>(v14064)
  t999 = extract<23:16>(v14064)
  t1000 = extract<15:8>(v14064)
  t1001 = extract<7:0>(v14230)
  t1002 = (0x2 * extract<7:0>(v14230))
  t1003 = (0x3 * extract<7:0>(v14230))
  t1004 = (0x4 * extract<7:0>(v14230))
  t1005 = (0x5 * extract<7:0>(v14230))
  t1006 = (0x6 * extract<7:0>(v14230))
  t1007 = (0x7 * extract<7:0>(v14230))
  t1008 = (0x8 * extract<7:0>(v14230))
  t1009 = (0x9 * extract<7:0>(v14230))
  t1010 = (0xa * extract<7:0>(v14230))
  t1011 = (0xb * extract<7:0>(v14230))
  t1012 = (0xc * extract<7:0>(v14230))
  t1013 = (0xd * extract<7:0>(v14230))
  t1014 = (0xe * extract<7:0>(v14230))
  t1015 = (0xf * extract<7:0>(v14230))
  t1016 = (0x10 * extract<7:0>(v14230))
  t1017 = (0x11 * extract<7:0>(v14230))
  t1018 = (0x12 * extract<7:0>(v14230))
  t1019 = (0x13 * extract<7:0>(v14230))
  t1020 = (0x14 * extract<7:0>(v14230))
  t1021 = (0x15 * extract<7:0>(v14230))
  t1022 = (0x16 * extract<7:0>(v14230))
  t1023 = (0x17 * extract<7:0>(v14230))
  t1024 = (0x18 * extract<7:0>(v14230))
  t1025 = (0x19 * extract<7:0>(v14230))
  t1026 = (0x1a * extract<7:0>(v14230))
  t1027 = (0x1b * extract<7:0>(v14230))
  t1028 = (0x1c * extract<7:0>(v14230))
  t1029 = (0x1d * extract<7:0>(v14230))
  t1030 = (0x1e * extract<7:0>(v14230))
  t1031 = (0x1f * extract<7:0>(v14230))
  t1032 = (0x20 * extract<7:0>(v14230))
  t1033 = (0x21 * extract<7:0>(v14230))
  t1034 = (0x22 * extract<7:0>(v14230))
  t1035 = (0x23 * extract<7:0>(v14230))
  t1036 = (0x24 * extract<7:0>(v14230))
  t1037 = (0x25 * extract<7:0>(v14230))
  t1038 = (0x26 * extract<7:0>(v14230))
  t1039 = (0x27 * extract<7:0>(v14230))
  t1040 = (0x28 * extract<7:0>(v14230))
  t1041 = (0x29 * extract<7:0>(v14230))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141123e0f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b4d7db: mov rbp, rsp
    rbp = v2809;

    // 0x141b4d7e5: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141b4d7ea: mov rax, qword ptr [r12 + 0x1b0]
    rax = v2770;

    // 0x141b4d823: mov rdx, rax
    rdx = v2833;

    // 0x141b4d831: mov rax, rsi
    rax = v2900;

    // 0x141b4d838: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141b4d86c: add r10, rsi
    r10 = v2971;

    // 0x141b4d896: mov rax, rdi
    rax = v2831;

    // 0x141b4d899: mov r8, rdi
    r8 = v2831;

    // 0x141b4d89c: xor r8, rsi
    r8 = t1;

    // 0x141b4d89f: imul r8, rsi
    r8 = t2;

    // 0x141b4d8a3: mov rcx, r8
    rcx = v3041;

    // 0x141b4d8a6: shr rcx, 0x3c
    rcx = t3;

    // 0x141b4d8aa: mov rdi, r8
    rdi = v3041;

    // 0x141b4d8ad: shr rdi, 0x20
    rdi = t4;

    // 0x141b4d8b1: shr rdi, cl
    rdi = t5;

    // 0x141b4d8b4: xor rdi, r8
    rdi = t6;

    // 0x141b4d8b7: imul rdi, rsi
    rdi = t7;

    // 0x141b4d8c5: mov r8, rax
    r8 = v3030;

    // 0x141b4d8c8: xor r8, rsi
    r8 = t8;

    // 0x141b4d8cb: imul r8, rsi
    r8 = t9;

    // 0x141b4d8cf: mov rcx, r8
    rcx = v3092;

    // 0x141b4d8d2: shr rcx, 0x3c
    rcx = t10;

    // 0x141b4d8d6: mov r9, r8
    r9 = v3092;

    // 0x141b4d8d9: shr r9, 0x20
    r9 = t11;

    // 0x141b4d8dd: shr r9, cl
    r9 = t12;

    // 0x141b4d8e0: xor r9, r8
    r9 = t13;

    // 0x141b4d8e3: imul r9, rsi
    r9 = t14;

    // 0x141b4d8e7: xor rdi, r9
    rdi = t15;

    // 0x141b4d8ea: mov r10, r9
    r10 = v3128;

    // 0x141b4d8f7: xor rcx, rdi
    rcx = t16;

    // 0x141b4d908: mov r9, rax
    r9 = v3030;

    // 0x141b4d90b: mov r11, rax
    r11 = v3030;

    // 0x141b4d915: xor r9, rdi
    r9 = t17;

    // 0x141b4d918: imul r9, rdi
    r9 = t18;

    // 0x141b4d91c: mov rcx, r9
    rcx = v3185;

    // 0x141b4d91f: shr rcx, 0x3c
    rcx = t19;

    // 0x141b4d923: mov r8, r9
    r8 = v3185;

    // 0x141b4d926: shr r8, 0x20
    r8 = t20;

    // 0x141b4d92a: shr r8, cl
    r8 = t21;

    // 0x141b4d92d: xor r8, r9
    r8 = t22;

    // 0x141b4d930: imul r8, rdi
    r8 = t23;

    // 0x141b4d934: xor r8, r10
    r8 = t24;

    // 0x141b4d937: mov rax, r10
    rax = v3139;

    // 0x141b4d948: xor r11, r10
    r11 = t25;

    // 0x141b4d94b: imul r11, r10
    r11 = t26;

    // 0x141b4d94f: mov rcx, r11
    rcx = v3254;

    // 0x141b4d952: shr rcx, 0x3c
    rcx = t27;

    // 0x141b4d956: mov r9, r11
    r9 = v3254;

    // 0x141b4d959: shr r9, 0x20
    r9 = t28;

    // 0x141b4d95d: shr r9, cl
    r9 = t29;

    // 0x141b4d96a: xor rcx, r8
    rcx = t30;

    // 0x141b4d971: xor r9, r11
    r9 = t31;

    // 0x141b4d974: imul r9, r10
    r9 = t32;

    // 0x141b4d978: xor r9, rax
    r9 = t33;

    // 0x141b4d97b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141b4d994: imul rcx, rax
    rcx = t34;

    // 0x141b4d9a2: mov rbx, rcx
    rbx = v3336;

    // 0x141b4d9a5: mov rax, rcx
    rax = v3336;

    // 0x141b4d9a8: xor rbx, r11
    rbx = t35;

    // 0x141b4d9ab: imul rbx, r11
    rbx = t36;

    // 0x141b4d9af: mov rcx, rbx
    rcx = v3353;

    // 0x141b4d9b2: shr rcx, 0x3c
    rcx = t37;

    // 0x141b4d9b6: mov r10, rbx
    r10 = v3353;

    // 0x141b4d9b9: shr r10, 0x20
    r10 = t38;

    // 0x141b4d9bd: shr r10, cl
    r10 = t39;

    // 0x141b4d9ca: xor rcx, r9
    rcx = t40;

    // 0x141b4d9d4: xor r10, rbx
    r10 = t41;

    // 0x141b4d9d7: imul r10, r11
    r10 = t42;

    // 0x141b4d9e5: mov r11, rax
    r11 = v3344;

    // 0x141b4d9e8: xor r11, r9
    r11 = t43;

    // 0x141b4d9eb: imul r11, r9
    r11 = t44;

    // 0x141b4d9ef: mov rcx, r11
    rcx = v3424;

    // 0x141b4d9f2: shr rcx, 0x3c
    rcx = t45;

    // 0x141b4d9f6: mov r8, r11
    r8 = v3424;

    // 0x141b4d9f9: shr r8, 0x20
    r8 = t46;

    // 0x141b4d9fd: shr r8, cl
    r8 = t47;

    // 0x141b4da00: xor r8, r11
    r8 = t48;

    // 0x141b4da03: imul r8, r9
    r8 = t49;

    // 0x141b4da07: xor r10, r8
    r10 = t50;

    // 0x141b4da14: xor r9, r10
    r9 = t51;

    // 0x141b4da21: mov rbx, rax
    rbx = v3344;

    // 0x141b4da24: mov r14, rax
    r14 = v3344;

    // 0x141b4da2e: xor rbx, r10
    rbx = t52;

    // 0x141b4da31: imul rbx, r10
    rbx = t53;

    // 0x141b4da35: mov rcx, rbx
    rcx = v3504;

    // 0x141b4da38: shr rcx, 0x3c
    rcx = t54;

    // 0x141b4da3c: mov r11, rbx
    r11 = v3504;

    // 0x141b4da3f: shr r11, 0x20
    r11 = t55;

    // 0x141b4da43: shr r11, cl
    r11 = t56;

    // 0x141b4da46: xor r11, rbx
    r11 = t57;

    // 0x141b4da49: imul r11, r10
    r11 = t58;

    // 0x141b4da51: xor r11, r8
    r11 = t59;

    // 0x141b4da5e: xor r14, rbx
    r14 = t60;

    // 0x141b4da61: imul r14, rbx
    r14 = t61;

    // 0x141b4da65: mov rcx, r14
    rcx = v3571;

    // 0x141b4da68: shr rcx, 0x3c
    rcx = t62;

    // 0x141b4da6c: mov r15, r14
    r15 = v3571;

    // 0x141b4da6f: shr r15, 0x20
    r15 = t63;

    // 0x141b4da73: shr r15, cl
    r15 = t64;

    // 0x141b4da80: xor r10, r11
    r10 = t65;

    // 0x141b4da83: xor r15, r14
    r15 = t66;

    // 0x141b4da86: imul r15, rbx
    r15 = t67;

    // 0x141b4da8a: xor r15, r8
    r15 = t68;

    // 0x141b4da97: xor r11, r15
    r11 = t69;

    // 0x141b4da9a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141b4daac: mov r14, rax
    r14 = v3636;

    // 0x141b4daaf: mov r13, rax
    r13 = v3636;

    // 0x141b4dab2: xor r14, rbx
    r14 = t70;

    // 0x141b4dab5: imul r14, rbx
    r14 = t71;

    // 0x141b4dab9: mov rcx, r14
    rcx = v3651;

    // 0x141b4dabc: shr rcx, 0x3c
    rcx = t72;

    // 0x141b4dac0: mov rdx, r14
    rdx = v3651;

    // 0x141b4dac3: shr rdx, 0x20
    rdx = t73;

    // 0x141b4dac7: shr rdx, cl
    rdx = t74;

    // 0x141b4daca: xor rdx, r14
    rdx = t75;

    // 0x141b4dad7: mov r8, r12
    r8 = v2673;

    // 0x141b4dada: mov r12, rax
    r12 = v3636;

    // 0x141b4dadd: xor r12, r15
    r12 = t76;

    // 0x141b4dae0: imul r12, r15
    r12 = t77;

    // 0x141b4dae4: mov rcx, r12
    rcx = v3700;

    // 0x141b4dae7: shr rcx, 0x3c
    rcx = t78;

    // 0x141b4daeb: mov r14, r12
    r14 = v3700;

    // 0x141b4daee: shr r14, 0x20
    r14 = t79;

    // 0x141b4daf2: shr r14, cl
    r14 = t80;

    // 0x141b4daf5: imul rdx, rbx
    rdx = t81;

    // 0x141b4daf9: xor r14, r12
    r14 = t82;

    // 0x141b4dafc: imul r14, r15
    r14 = t83;

    // 0x141b4db00: xor r14, rdx
    r14 = t84;

    // 0x141b4db0d: mov r15, rax
    r15 = v3636;

    // 0x141b4db17: xor r15, rbx
    r15 = t85;

    // 0x141b4db1a: imul r15, rbx
    r15 = t86;

    // 0x141b4db1e: mov rcx, r15
    rcx = v3773;

    // 0x141b4db21: shr rcx, 0x3c
    rcx = t87;

    // 0x141b4db25: mov r12, r15
    r12 = v3773;

    // 0x141b4db28: shr r12, 0x20
    r12 = t88;

    // 0x141b4db2c: shr r12, cl
    r12 = t89;

    // 0x141b4db39: xor rcx, r14
    rcx = t90;

    // 0x141b4db3c: xor r12, r15
    r12 = t91;

    // 0x141b4db3f: imul r12, rbx
    r12 = t92;

    // 0x141b4db43: xor r12, rdx
    r12 = t93;

    // 0x141b4db57: xor r15, r12
    r15 = t94;

    // 0x141b4db5a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2833;

    // 0x141b4db63: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3015;

    // 0x141b4db6d: mov rax, qword ptr [r8 + 0x1a8]
    rax = v2755;

    // 0x141b4db8b: or r15, rcx
    r15 = t95;

    // 0x141b4db8e: sete r15b
    r15 = t96;

    // 0x141b4db9c: mov rax, r13
    rax = v3642;

    // 0x141b4db9f: xor rax, rsi
    rax = t97;

    // 0x141b4dba2: imul rax, rsi
    rax = t98;

    // 0x141b4dba6: mov rcx, rax
    rcx = v3922;

    // 0x141b4dba9: shr rcx, 0x3c
    rcx = t99;

    // 0x141b4dbad: mov r13, rax
    r13 = v3922;

    // 0x141b4dbb0: shr r13, 0x20
    r13 = t100;

    // 0x141b4dbb4: shr r13, cl
    r13 = t101;

    // 0x141b4dbb7: xor r13, rax
    r13 = t102;

    // 0x141b4dbba: imul r13, rsi
    r13 = t103;

    // 0x141b4dbbe: and r15b, r12b
    r15 = t104;

    // 0x141b4dbc1: xor r13, rdx
    r13 = t105;

    // 0x141b4dbd6: sete cl
    rcx = t106;

    // 0x141b4dbdf: mov rdx, rcx
    rdx = v3992;

    // 0x141b4dbe9: mov r13, qword ptr [rbp - 0x70]
    r13 = v3285;

    // 0x141b4dbed: or r13, qword ptr [rbp - 0x48]
    r13 = t107;

    // 0x141b4dbf1: or r10, r9
    r10 = t108;

    // 0x141b4dc03: mov rsi, rdx
    rsi = v3999;

    // 0x141b4dc06: or rsi, rcx
    rsi = v4032;

    // 0x141b4dc1a: mov r9, rsi
    r9 = v4047;

    // 0x141b4dc1d: or r9, rcx
    r9 = v4065;

    // 0x141b4dc20: mov rbx, r9
    rbx = v4080;

    // 0x141b4dc36: or r10, r11
    r10 = t109;

    // 0x141b4dc39: sete cl
    rcx = t110;

    // 0x141b4dc40: setne cl
    rcx = t111;

    // 0x141b4dc47: or r13, qword ptr [rbp - 0x98]
    r13 = t112;

    // 0x141b4dc4e: sete dl
    rdx = t113;

    // 0x141b4dc58: setne sil
    rsi = t114;

    // 0x141b4dc5f: or esi, r9d
    rsi = t115;

    // 0x141b4dc62: and esi, eax
    rsi = t116;

    // 0x141b4dc64: or cl, r10b
    rcx = t117;

    // 0x141b4dc67: movzx ecx, cl
    rcx = t118;

    // 0x141b4dc6a: and ecx, esi
    rcx = t119;

    // 0x141b4dc6c: or rcx, rbx
    rcx = v4206;

    // 0x141b4dc80: imul rax, rcx
    rax = t120;

    // 0x141b4dc8e: add rcx, rax
    rcx = t121;

    // 0x141b4dc98: imul rcx, qword ptr [r8 + 0xe8]
    rcx = t122;

    // 0x141b4dca7: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x141b4dcb1: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x141b4dcc0: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x141b4dccb: mov rsi, qword ptr [r8 + 0x88]
    rsi = v2058;

    // 0x141b4dcd2: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x141b4dce0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x141b4dcee: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x141b4dd15: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x141b4dd23: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141b4dd31: mov rax, qword ptr [r8 + 0x198]
    rax = v2729;

    // 0x141b4dd3f: mov rax, qword ptr [r8 + 0x1a0]
    rax = v2742;

    // 0x141b4dd57: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2979;

    // 0x141b4dd68: mov r11, rdi
    r11 = v3849;

    // 0x141b4dd75: mov rcx, rdi
    rcx = v4452;

    // 0x141b4dd91: imul rdx, rcx
    rdx = v4466;

    // 0x141b4dd95: mov r8, rcx
    r8 = v4483;

    // 0x141b4dd9b: mov rax, rdi
    rax = v4452;

    // 0x141b4dda5: sub rax, rsi
    rax = t123;

    // 0x141b4dda8: mov r14, qword ptr [rbp - 0x58]
    r14 = v2900;

    // 0x141b4ddd9: mov rcx, rdi
    rcx = v4452;

    // 0x141b4ddec: imul rdx, r8
    rdx = v4575;

    // 0x141b4de0d: mov rcx, rdi
    rcx = v4452;

    // 0x141b4de20: imul rdx, r8
    rdx = v4620;

    // 0x141b4de41: mov rcx, rdi
    rcx = v4452;

    // 0x141b4de54: imul r10, r8
    r10 = v4665;

    // 0x141b4de6f: mov rcx, rdi
    rcx = v4452;

    // 0x141b4de82: imul r10, r8
    r10 = v4717;

    // 0x141b4de9a: mov rcx, rdi
    rcx = v4452;

    // 0x141b4de9d: mov rbx, rdi
    rbx = v4452;

    // 0x141b4deb0: imul rdi, r8
    rdi = v4771;

    // 0x141b4deb4: mov r10, r8
    r10 = v4489;

    // 0x141b4dedc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2915;

    // 0x141b4deee: sub rax, rcx
    rax = v4839;

    // 0x141b4def4: add r15, rcx
    r15 = v4855;

    // 0x141b4defb: add r15, rax
    r15 = v4863;

    // 0x141b4df1f: xor rdi, qword ptr [rbp - 0xf0]
    rdi = t124;

    // 0x141b4df3a: sub rax, rdi
    rax = t125;

    // 0x141b4df47: add rcx, rax
    rcx = t126;

    // 0x141b4df4e: add rcx, rdi
    rcx = v4913;

    // 0x141b4df62: mov rax, r9
    rax = v4299;

    // 0x141b4df68: mov r8, rax
    r8 = v4985;

    // 0x141b4df72: mov rdi, r9
    rdi = v4299;

    // 0x141b4df7d: mov r14, r9
    r14 = v4299;

    // 0x141b4dfa1: mov rax, rbx
    rax = v4759;

    // 0x141b4dfab: imul rax, r10
    rax = v5092;

    // 0x141b4dfe1: mov r12, rdx
    r12 = v4642;

    // 0x141b4dfed: mov r9, rsi
    r9 = v4597;

    // 0x141b4dff9: mov r13, r11
    r13 = v5204;

    // 0x141b4e00c: imul rbx, r10
    rbx = v5257;

    // 0x141b4e0f0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4597;

    // 0x141b4e109: mov r12, qword ptr [rbp - 0x170]
    r12 = v5204;

    // 0x141b4e183: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4677;

    // 0x141b4e197: mov r11, qword ptr [rbp - 0x20]
    r11 = v4729;

    // 0x141b4e1ad: mov r11, qword ptr [rbp - 0x10]
    r11 = v4785;

    // 0x141b4e1f1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4299;

    // 0x141b4e20a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5007;

    // 0x141b4e218: mov r8, rcx
    r8 = v6000;

    // 0x141b4e238: mov rdx, rcx
    rdx = v6029;

    // 0x141b4e26d: add r12, rax
    r12 = v6095;

    // 0x141b4e270: mov rdx, rdi
    rdx = v5820;

    // 0x141b4e27c: mov r9, rdi
    r9 = v5820;

    // 0x141b4e293: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6153;

    // 0x141b4e350: mov r10, qword ptr [rbp - 0x68]
    r10 = v5820;

    // 0x141b4e361: mov rdx, r12
    rdx = v6099;

    // 0x141b4e396: mov r11, qword ptr [rbp - 0x120]
    r11 = v4875;

    // 0x141b4e39d: mov r12, qword ptr [rbp - 0x118]
    r12 = v4962;

    // 0x141b4e41c: mov rax, qword ptr [rbp - 0x38]
    rax = v4299;

    // 0x141b4e435: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5007;

    // 0x141b4e443: mov rdx, rcx
    rdx = v6858;

    // 0x141b4e44d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5826;

    // 0x141b4e453: mov r9, qword ptr [rbp - 0x40]
    r9 = v4541;

    // 0x141b4e45e: mov r8, rcx
    r8 = v6878;

    // 0x141b4e472: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6915;

    // 0x141b4e4ed: mov rax, qword ptr [rbp - 0x28]
    rax = v5072;

    // 0x141b4e4f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5111;

    // 0x141b4e527: mov rax, qword ptr [rbp - 0x108]
    rax = v5182;

    // 0x141b4e52e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5265;

    // 0x141b4e575: mov rax, qword ptr [rbp - 0x40]
    rax = v4541;

    // 0x141b4e580: mov rax, qword ptr [rbp - 0x20]
    rax = v5826;

    // 0x141b4e605: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6000;

    // 0x141b4e60c: mov r8, qword ptr [rbp - 0x100]
    r8 = v6161;

    // 0x141b4e651: mov rax, qword ptr [rbp - 0x38]
    rax = v4299;

    // 0x141b4e66a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5007;

    // 0x141b4e678: mov rsi, rcx
    rsi = v7671;

    // 0x141b4e6a0: mov rax, qword ptr [rbp - 0x70]
    rax = v4342;

    // 0x141b4e6a4: shr rax, 2
    rax = t127;

    // 0x141b4e6ac: mov edx, eax
    rdx = t128;

    // 0x141b4e6ae: imul rdx, rcx
    rdx = t129;

    // 0x141b4e6b2: mov rax, qword ptr [rbp - 0x90]
    rax = v5843;

    // 0x141b4e6bf: lea ecx, [rax + rdx]
    rcx = t130;

    // 0x141b4e6c2: mov r8, rdx
    r8 = v7733;

    // 0x141b4e6c9: mov rdi, rax
    rdi = v7737;

    // 0x141b4e6cc: mov eax, ecx
    rax = t130;

    // 0x141b4e6ce: sub ecx, r13d
    rcx = t130;

    // 0x141b4e6d1: sub ecx, r13d
    rcx = t130;

    // 0x141b4e6de: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7786;

    // 0x141b4e6ec: mov r10, rdi
    r10 = v7764;

    // 0x141b4e6f6: and eax, esi
    rax = t131;

    // 0x141b4e6fd: mov esi, ecx
    rsi = t130;

    // 0x141b4e6ff: and esi, edi
    rsi = t132;

    // 0x141b4e701: add esi, esi
    rsi = t133;

    // 0x141b4e703: neg esi
    rsi = t134;

    // 0x141b4e705: lea r15d, [rcx + rsi]
    r15 = t135;

    // 0x141b4e709: add r15d, 0x3263
    r15 = t136;

    // 0x141b4e710: lea r14d, [rcx + rdi]
    r14 = t137;

    // 0x141b4e714: mov r9d, ecx
    r9 = t130;

    // 0x141b4e71c: and r9d, esi
    r9 = t138;

    // 0x141b4e71f: and r14d, esi
    r14 = t139;

    // 0x141b4e722: and r15d, esi
    r15 = t140;

    // 0x141b4e732: mov r11d, r8d
    r11 = t141;

    // 0x141b4e735: shr r11d, 0xf
    r11 = t142;

    // 0x141b4e739: add ecx, r11d
    rcx = t142;

    // 0x141b4e748: seta sil
    rsi = t143;

    // 0x141b4e755: add ecx, esi
    rcx = t144;

    // 0x141b4e757: mov r12d, ecx
    r12 = t144;

    // 0x141b4e75f: and r12d, eax
    r12 = t145;

    // 0x141b4e762: sub ecx, r8d
    rcx = t144;

    // 0x141b4e765: sub ecx, ebx
    rcx = t144;

    // 0x141b4e767: mov r10d, ecx
    r10 = t144;

    // 0x141b4e76a: and r10d, eax
    r10 = t146;

    // 0x141b4e773: setb r9b
    r9 = t147;

    // 0x141b4e777: lea edx, [rcx + r9]
    rdx = t148;

    // 0x141b4e782: add ecx, ecx
    rcx = t149;

    // 0x141b4e784: and ecx, 0x548a
    rcx = t150;

    // 0x141b4e790: seta dil
    rdi = t151;

    // 0x141b4e799: add eax, edx
    rax = t152;

    // 0x141b4e79b: mov r14d, eax
    r14 = t152;

    // 0x141b4e7a3: and r14d, edx
    r14 = t153;

    // 0x141b4e7a6: sub eax, edi
    rax = t154;

    // 0x141b4e7a8: sub eax, ecx
    rax = t155;

    // 0x141b4e7aa: and edx, eax
    rdx = t156;

    // 0x141b4e7b2: shl eax, 0xf
    rax = t157;

    // 0x141b4e7b5: or eax, r15d
    rax = t158;

    // 0x141b4e7bb: mov rax, qword ptr [rbp - 0x90]
    rax = v5843;

    // 0x141b4e7c5: mov r15, qword ptr [rbp - 0x28]
    r15 = v7733;

    // 0x141b4e7c9: shr r15d, 0x1e
    r15 = t159;

    // 0x141b4e7d6: seta dl
    rdx = t160;

    // 0x141b4e7d9: add r11d, esi
    r11 = t161;

    // 0x141b4e7e3: sete r11b
    r11 = t162;

    // 0x141b4e7e7: and sil, r11b
    rsi = t163;

    // 0x141b4e7ea: or sil, dl
    rsi = t164;

    // 0x141b4e7f1: seta dl
    rdx = t165;

    // 0x141b4e80d: add r15b, al
    r15 = t166;

    // 0x141b4e810: add r15b, sil
    r15 = t167;

    // 0x141b4e813: sub r15b, bl
    r15 = t167;

    // 0x141b4e820: sete al
    rax = t168;

    // 0x141b4e823: and r9b, al
    r9 = t169;

    // 0x141b4e82e: setb al
    rax = t170;

    // 0x141b4e831: or al, r9b
    rax = t171;

    // 0x141b4e834: shr r10d, 0xe
    r10 = t172;

    // 0x141b4e838: lea edx, [r15 + r15]
    rdx = t173;

    // 0x141b4e83c: or dl, r10b
    rdx = t174;

    // 0x141b4e83f: or ecx, edi
    rcx = t175;

    // 0x141b4e841: neg ecx
    rcx = t176;

    // 0x141b4e849: sete cl
    rcx = t177;

    // 0x141b4e84c: and dil, cl
    rdi = t178;

    // 0x141b4e857: seta cl
    rcx = t179;

    // 0x141b4e85a: or cl, dil
    rcx = t180;

    // 0x141b4e85d: add cl, dl
    rcx = t181;

    // 0x141b4e85f: add al, r15b
    rax = t182;

    // 0x141b4e862: mov edx, dword ptr [rbp - 0x10]
    rdx = t158;

    // 0x141b4e86a: and edx, esi
    rdx = t183;

    // 0x141b4e86c: not cl
    rcx = t184;

    // 0x141b4e86e: add al, cl
    rax = t185;

    // 0x141b4e870: movzx eax, al
    rax = t186;

    // 0x141b4e873: shl eax, 0x1e
    rax = t187;

    // 0x141b4e876: or edx, eax
    rdx = t188;

    // 0x141b4e885: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2833;

    // 0x141b4e88f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4299;

    // 0x141b4e8ab: mov rax, qword ptr [rbp - 0x18]
    rax = v5007;

    // 0x141b4e8b6: mov rdx, rax
    rdx = v8546;

    // 0x141b4e8c9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2915;

    // 0x141b4e8d3: mov r9, qword ptr [rbp - 0x58]
    r9 = v2900;

    // 0x141b4e8db: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2930;

    // 0x141b4e8e5: sub rax, rcx
    rax = v8599;

    // 0x141b4e8f3: add r8, rcx
    r8 = v8619;

    // 0x141b4e8f6: add r8, rax
    r8 = v8627;

    // 0x141b4e942: add rcx, rdx
    rcx = v8700;

    // 0x141b4e959: mov rcx, rsi
    rcx = v8597;

    // 0x141b4e96c: imul rax, qword ptr [rbp - 0x30]
    rax = v8752;

    // 0x141b4e985: mov r11, qword ptr [rbp - 0x130]
    r11 = v4301;

    // 0x141b4e98c: mov rsi, r11
    rsi = v8793;

    // 0x141b4e98f: xor rsi, rdx
    rsi = t189;

    // 0x141b4e992: imul rsi, rdx
    rsi = t190;

    // 0x141b4e996: mov rcx, rsi
    rcx = v8804;

    // 0x141b4e999: shr rcx, 0x3c
    rcx = t191;

    // 0x141b4e99d: mov rax, rsi
    rax = v8804;

    // 0x141b4e9a0: shr rax, 0x20
    rax = t192;

    // 0x141b4e9a4: shr rax, cl
    rax = t193;

    // 0x141b4e9b1: mov r8, r11
    r8 = v8793;

    // 0x141b4e9b4: xor r8, rdi
    r8 = t194;

    // 0x141b4e9b7: imul r8, rdi
    r8 = t195;

    // 0x141b4e9bb: mov rcx, r8
    rcx = v8844;

    // 0x141b4e9be: shr rcx, 0x3c
    rcx = t196;

    // 0x141b4e9c2: mov r10, r8
    r10 = v8844;

    // 0x141b4e9c5: shr r10, 0x20
    r10 = t197;

    // 0x141b4e9c9: shr r10, cl
    r10 = t198;

    // 0x141b4e9cc: xor rax, rsi
    rax = t199;

    // 0x141b4e9cf: imul rax, rdx
    rax = t200;

    // 0x141b4e9d3: xor r10, r8
    r10 = t201;

    // 0x141b4e9d6: imul r10, rdi
    r10 = t202;

    // 0x141b4e9e4: mov rsi, r11
    rsi = v8793;

    // 0x141b4e9e7: xor rsi, rdx
    rsi = t203;

    // 0x141b4e9ea: imul rsi, rdx
    rsi = t204;

    // 0x141b4e9ee: mov rcx, rsi
    rcx = v8906;

    // 0x141b4e9f1: shr rcx, 0x3c
    rcx = t205;

    // 0x141b4e9f5: mov rdi, rsi
    rdi = v8906;

    // 0x141b4e9f8: shr rdi, 0x20
    rdi = t206;

    // 0x141b4e9fc: shr rdi, cl
    rdi = t207;

    // 0x141b4e9ff: xor rdi, rsi
    rdi = t208;

    // 0x141b4ea02: imul rdi, rdx
    rdi = t209;

    // 0x141b4ea06: xor rdi, rax
    rdi = t210;

    // 0x141b4ea13: mov rsi, r11
    rsi = v8793;

    // 0x141b4ea16: xor rsi, rdx
    rsi = t211;

    // 0x141b4ea19: imul rsi, rdx
    rsi = t212;

    // 0x141b4ea1d: mov rcx, rsi
    rcx = v8964;

    // 0x141b4ea20: shr rcx, 0x3c
    rcx = t213;

    // 0x141b4ea24: mov r8, rsi
    r8 = v8964;

    // 0x141b4ea27: shr r8, 0x20
    r8 = t214;

    // 0x141b4ea2b: shr r8, cl
    r8 = t215;

    // 0x141b4ea38: xor rcx, rdi
    rcx = t216;

    // 0x141b4ea3b: xor r8, rsi
    r8 = t217;

    // 0x141b4ea3e: imul r8, rdx
    r8 = t218;

    // 0x141b4ea42: xor r8, rax
    r8 = t219;

    // 0x141b4ea4f: xor rdi, r8
    rdi = t220;

    // 0x141b4ea52: xor r10, rax
    r10 = t221;

    // 0x141b4ea66: add rdx, r10
    rdx = t222;

    // 0x141b4ea6b: or rdi, rcx
    rdi = t223;

    // 0x141b4ea6e: sete sil
    rsi = t224;

    // 0x141b4ea7c: mov r10, r11
    r10 = v8793;

    // 0x141b4ea7f: xor r10, rdi
    r10 = t225;

    // 0x141b4ea82: imul r10, rdi
    r10 = t226;

    // 0x141b4ea86: mov rcx, r10
    rcx = v9084;

    // 0x141b4ea89: shr rcx, 0x3c
    rcx = t227;

    // 0x141b4ea8d: mov r8, r10
    r8 = v9084;

    // 0x141b4ea90: shr r8, 0x20
    r8 = t228;

    // 0x141b4ea94: shr r8, cl
    r8 = t229;

    // 0x141b4ea97: xor r8, r10
    r8 = t230;

    // 0x141b4ea9a: imul r8, rdi
    r8 = t231;

    // 0x141b4ea9e: xor r8, rax
    r8 = t232;

    // 0x141b4eab3: sete al
    rax = t233;

    // 0x141b4eab6: and eax, esi
    rax = t234;

    // 0x141b4eab8: mov r14, rax
    r14 = v9146;

    // 0x141b4eac5: mov r10, qword ptr [rbp - 0x188]
    r10 = v3030;

    // 0x141b4eacc: mov rsi, r10
    rsi = v9157;

    // 0x141b4eacf: xor rsi, rax
    rsi = t235;

    // 0x141b4ead2: imul rsi, rax
    rsi = t236;

    // 0x141b4ead6: mov rcx, rsi
    rcx = v9168;

    // 0x141b4ead9: shr rcx, 0x3c
    rcx = t237;

    // 0x141b4eadd: mov rdi, rsi
    rdi = v9168;

    // 0x141b4eae0: shr rdi, 0x20
    rdi = t238;

    // 0x141b4eae4: shr rdi, cl
    rdi = t239;

    // 0x141b4eae7: xor rdi, rsi
    rdi = t240;

    // 0x141b4eaea: imul rdi, rax
    rdi = t241;

    // 0x141b4eaee: xor rdi, qword ptr [rbp - 0x80]
    rdi = t242;

    // 0x141b4eaf6: mov rax, r9
    rax = v8591;

    // 0x141b4eaf9: mov r11, qword ptr [rbp - 0x98]
    r11 = v4161;

    // 0x141b4eb03: mov r8, qword ptr [rbp - 0x48]
    r8 = v4125;

    // 0x141b4eb0c: imul rdx, r14
    rdx = t243;

    // 0x141b4eb10: mov r13, r14
    r13 = v9153;

    // 0x141b4eb1f: sub rax, rdx
    rax = t244;

    // 0x141b4eb29: mov r15, rcx
    r15 = v9271;

    // 0x141b4eb2c: add rax, rdx
    rax = v9248;

    // 0x141b4eb2f: mov rcx, rdi
    rcx = v9208;

    // 0x141b4eb32: sub rcx, rax
    rcx = t245;

    // 0x141b4eb3f: add rdx, rcx
    rdx = t246;

    // 0x141b4eb4c: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3344;

    // 0x141b4eb53: xor rdi, rsi
    rdi = t247;

    // 0x141b4eb56: imul rdi, rsi
    rdi = t248;

    // 0x141b4eb5a: mov rcx, rdi
    rcx = v9318;

    // 0x141b4eb5d: shr rcx, 0x3c
    rcx = t249;

    // 0x141b4eb61: mov r9, rdi
    r9 = v9318;

    // 0x141b4eb64: shr r9, 0x20
    r9 = t250;

    // 0x141b4eb68: shr r9, cl
    r9 = t251;

    // 0x141b4eb6b: xor r9, rdi
    r9 = t252;

    // 0x141b4eb6e: imul r9, rsi
    r9 = t253;

    // 0x141b4eb72: xor r9, qword ptr [rbp - 0x78]
    r9 = t254;

    // 0x141b4eb81: add rdx, rax
    rdx = v9279;

    // 0x141b4eb84: mov rcx, r9
    rcx = v9358;

    // 0x141b4eb87: sub rcx, rdx
    rcx = t255;

    // 0x141b4eb94: add rax, rcx
    rax = t256;

    // 0x141b4eb9b: mov r14, r8
    r14 = v9239;

    // 0x141b4eb9e: add rax, rdx
    rax = v9380;

    // 0x141b4ebab: sub rdx, rax
    rdx = t257;

    // 0x141b4ebae: mov r9, qword ptr [rbp - 0x178]
    r9 = v4065;

    // 0x141b4ebc3: sub rsi, rax
    rsi = t258;

    // 0x141b4ebc6: sub rsi, rdx
    rsi = v9440;

    // 0x141b4ebd3: mov r8, qword ptr [rbp - 0x158]
    r8 = v3636;

    // 0x141b4ebda: xor r8, rdi
    r8 = t259;

    // 0x141b4ebdd: imul r8, rdi
    r8 = t260;

    // 0x141b4ebe1: mov rcx, r8
    rcx = v9467;

    // 0x141b4ebe4: shr rcx, 0x3c
    rcx = t261;

    // 0x141b4ebe8: mov r12, r8
    r12 = v9467;

    // 0x141b4ebeb: shr r12, 0x20
    r12 = t262;

    // 0x141b4ebef: shr r12, cl
    r12 = t263;

    // 0x141b4ebf2: xor r12, r8
    r12 = t264;

    // 0x141b4ebf5: imul r12, rdi
    r12 = t265;

    // 0x141b4ebf9: xor r12, qword ptr [rbp - 0x150]
    r12 = t266;

    // 0x141b4ec07: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4032;

    // 0x141b4ec12: mov rcx, r12
    rcx = v9507;

    // 0x141b4ec15: sub rcx, rax
    rcx = t267;

    // 0x141b4ec18: sub rcx, rdx
    rcx = v9533;

    // 0x141b4ec1b: sub rcx, rsi
    rcx = v9541;

    // 0x141b4ec28: add rdi, rcx
    rdi = t268;

    // 0x141b4ec2b: add rax, qword ptr [rbp - 0x1d0]
    rax = t269;

    // 0x141b4ec32: add rax, rdx
    rax = v9567;

    // 0x141b4ec35: add rax, rsi
    rax = v9575;

    // 0x141b4ec42: add rdx, rax
    rdx = t270;

    // 0x141b4ec45: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3992;

    // 0x141b4ec50: add rdx, rdi
    rdx = v9593;

    // 0x141b4ec5a: mov rdx, r10
    rdx = v9157;

    // 0x141b4ec5d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4913;

    // 0x141b4ec64: sub rdx, rsi
    rdx = t271;

    // 0x141b4ec6e: mov rax, r11
    rax = v9230;

    // 0x141b4ec75: or rax, r15
    rax = v9277;

    // 0x141b4ec86: or rax, r13
    rax = v9252;

    // 0x141b4ec89: or r8, r9
    r8 = v9432;

    // 0x141b4ec8c: or r8, rax
    r8 = v9691;

    // 0x141b4ec8f: or r8, r14
    r8 = v9705;

    // 0x141b4ec92: or r8, rcx
    r8 = v9712;

    // 0x141b4ec9c: imul rdx, r8
    rdx = t272;

    // 0x141b4eca0: add rdx, rsi
    rdx = t273;

    // 0x141b4ecaa: mov rdx, r15
    rdx = v9277;

    // 0x141b4ecad: mov r8, qword ptr [rbp - 0x198]
    r8 = v4286;

    // 0x141b4ece1: add rcx, r8
    rcx = v9762;

    // 0x141b4ecee: imul rsi, r8
    rsi = t274;

    // 0x141b4ecf2: add rsi, r10
    rsi = v9799;

    // 0x141b4ecf9: add rcx, rsi
    rcx = v9789;

    // 0x141b4ecfc: sub r10, rsi
    r10 = v9776;

    // 0x141b4ed13: mov rdx, r10
    rdx = v9823;

    // 0x141b4ed16: sub rdx, r8
    rdx = t275;

    // 0x141b4ed19: add rdx, rdi
    rdx = t276;

    // 0x141b4ed24: add rcx, rdx
    rcx = v9815;

    // 0x141b4ed27: sub r10, rdx
    r10 = v9823;

    // 0x141b4ed2a: mov rdx, r10
    rdx = v9893;

    // 0x141b4ed2d: sub rdx, r8
    rdx = t275;

    // 0x141b4ed3a: add rsi, rdx
    rsi = t277;

    // 0x141b4ed41: add rcx, rsi
    rcx = v9885;

    // 0x141b4ed44: sub r10, rsi
    r10 = v9893;

    // 0x141b4ed4f: add r10, rcx
    r10 = v9925;

    // 0x141b4ed59: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3875;

    // 0x141b4ed6f: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v4526;

    // 0x141b4ed96: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4314;

    // 0x141b4ed9d: imul rcx, rdx
    rcx = t278;

    // 0x141b4eda1: sub rdx, rsi
    rdx = t279;

    // 0x141b4eda4: imul rax, rdx
    rax = t280;

    // 0x141b4eda8: sub rcx, rsi
    rcx = t281;

    // 0x141b4edb2: sub rcx, rax
    rcx = t282;

    // 0x141b4edb5: sub rdx, rax
    rdx = t283;

    // 0x141b4edb8: add rax, rsi
    rax = t284;

    // 0x141b4edbf: add rax, rcx
    rax = v10085;

    // 0x141b4edc2: sub rdx, rcx
    rdx = v10077;

    // 0x141b4edcd: add rdx, rax
    rdx = v10097;

    // 0x141b4edd7: mov rax, r13
    rax = v9252;

    // 0x141b4edda: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v4329;

    // 0x141b4edf3: mov r13, rcx
    r13 = v10146;

    // 0x141b4ee08: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5843;

    // 0x141b4ee11: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4541;

    // 0x141b4ee17: add rax, rax
    rax = v10175;

    // 0x141b4ee1a: mov r9, rcx
    r9 = v10173;

    // 0x141b4ee1d: sub r9, rax
    r9 = v10190;

    // 0x141b4ee2b: sub rdi, rax
    rdi = v10200;

    // 0x141b4ee35: mov r15, qword ptr [rbp - 0x68]
    r15 = v5820;

    // 0x141b4ee3c: add r15, rdx
    r15 = v10169;

    // 0x141b4ee3f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5826;

    // 0x141b4ee43: mov r8, rsi
    r8 = v10249;

    // 0x141b4ee46: add r8, r15
    r8 = v10241;

    // 0x141b4ee49: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4597;

    // 0x141b4ee54: add r8, rax
    r8 = v10263;

    // 0x141b4ee57: add r9, r15
    r9 = v10241;

    // 0x141b4ee61: add r15, rax
    r15 = v10263;

    // 0x141b4ee64: add rdi, rdi
    rdi = v10234;

    // 0x141b4ee67: sub r9, rdi
    r9 = v10273;

    // 0x141b4ee74: sub r15, rdi
    r15 = v10292;

    // 0x141b4ee7b: mov rax, r15
    rax = v10334;

    // 0x141b4ee7e: sub rax, rcx
    rax = v10344;

    // 0x141b4ee87: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5200;

    // 0x141b4ee92: sub r8, rdi
    r8 = v10265;

    // 0x141b4ee95: sub r8, rcx
    r8 = v10376;

    // 0x141b4eea7: sub r8, r10
    r8 = v10384;

    // 0x141b4eeb5: add r8, r8
    r8 = v10437;

    // 0x141b4eec3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6099;

    // 0x141b4eecd: sub r10, rax
    r10 = v10467;

    // 0x141b4eed0: add r10, r11
    r10 = v10469;

    // 0x141b4eed3: sub r11, rdi
    r11 = v10374;

    // 0x141b4eed6: mov rax, r11
    rax = v10485;

    // 0x141b4eed9: sub rax, r9
    rax = v10493;

    // 0x141b4eee0: mov r9, rax
    r9 = v10495;

    // 0x141b4eee3: sub r9, r8
    r9 = v10514;

    // 0x141b4eeed: sub r10, rdi
    r10 = v10477;

    // 0x141b4eef0: add r9, r9
    r9 = v10535;

    // 0x141b4eef3: sub r10, rcx
    r10 = v10542;

    // 0x141b4eef6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7733;

    // 0x141b4eefa: mov edi, esi
    rdi = t285;

    // 0x141b4eefc: add rdi, r10
    rdi = t286;

    // 0x141b4eeff: sub rdi, r9
    rdi = v10571;

    // 0x141b4ef02: mov r14, r10
    r14 = v10558;

    // 0x141b4ef05: sub r14, r9
    r14 = v10587;

    // 0x141b4ef0b: and r9d, esi
    r9 = t287;

    // 0x141b4ef0e: add r9, r9
    r9 = t288;

    // 0x141b4ef11: mov rbx, rdi
    rbx = v10579;

    // 0x141b4ef14: sub rdi, r9
    rdi = t289;

    // 0x141b4ef17: mov r9d, edi
    r9 = t290;

    // 0x141b4ef1a: and r9d, 0x7fb5a859
    r9 = t291;

    // 0x141b4ef21: add r9d, r9d
    r9 = t292;

    // 0x141b4ef24: mov r8, rdi
    r8 = v10617;

    // 0x141b4ef2c: add rdi, rax
    rdi = t293;

    // 0x141b4ef2f: mov rdx, rdi
    rdx = v10649;

    // 0x141b4ef32: sub rdi, r9
    rdi = t294;

    // 0x141b4ef3f: and rdi, rsi
    rdi = t295;

    // 0x141b4ef4f: or r9, rdi
    r9 = v10669;

    // 0x141b4ef5c: imul rax, r9
    rax = t296;

    // 0x141b4ef60: add r13, r12
    r13 = v10138;

    // 0x141b4ef63: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10154;

    // 0x141b4ef67: sub rcx, r12
    rcx = v10706;

    // 0x141b4ef6a: mov r9, r15
    r9 = v10334;

    // 0x141b4ef6d: mov r12, rsi
    r12 = v10667;

    // 0x141b4ef7e: mov r9, qword ptr [rbp - 0x20]
    r9 = v10384;

    // 0x141b4ef8d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10516;

    // 0x141b4ef9b: and rbx, r12
    rbx = t297;

    // 0x141b4efab: and r8, r12
    r8 = t298;

    // 0x141b4efb5: and rdx, r12
    rdx = t299;

    // 0x141b4efc6: add rax, rcx
    rax = v10694;

    // 0x141b4efd2: add r13, rax
    r13 = v10902;

    // 0x141b4efd9: sub rcx, rax
    rcx = v10708;

    // 0x141b4efe2: mov rdx, qword ptr [rbp - 0x218]
    rdx = v10213;

    // 0x141b4efe9: mov r8, qword ptr [rbp - 0x208]
    r8 = v10273;

    // 0x141b4eff6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6858;

    // 0x141b4effd: mov r12, qword ptr [rbp - 0x118]
    r12 = v6923;

    // 0x141b4f00c: mov rcx, qword ptr [rbp - 0x220]
    rcx = v10200;

    // 0x141b4f01a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7671;

    // 0x141b4f021: mov r12, qword ptr [rbp - 0x108]
    r12 = v7794;

    // 0x141b4f028: mov r13d, dword ptr [rbp - 0x10]
    r13 = t188;

    // 0x141b4f063: mov rdx, r9
    rdx = v10756;

    // 0x141b4f08e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8635;

    // 0x141b4f095: mov rbx, qword ptr [rbp - 0x100]
    rbx = v8712;

    // 0x141b4f0ca: mov r13, qword ptr [rbp - 0x1e8]
    r13 = v10797;

    // 0x141b4f0de: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v10815;

    // 0x141b4f0e8: seta cl
    rcx = t300;

    // 0x141b4f0fd: seta r8b
    r8 = t301;

    // 0x141b4f101: mov r9, qword ptr [rbp - 0x200]
    r9 = v10865;

    // 0x141b4f10b: adc r8d, edx
    r8 = t302;

    // 0x141b4f120: adc edx, ecx
    rdx = t303;

    // 0x141b4f122: sub edx, r8d
    rdx = t304;

    // 0x141b4f12f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3344;

    // 0x141b4f136: mov r9, r10
    r9 = v11416;

    // 0x141b4f139: xor r9, r8
    r9 = t305;

    // 0x141b4f13c: imul r9, r8
    r9 = t306;

    // 0x141b4f140: mov rcx, r9
    rcx = v11427;

    // 0x141b4f143: shr rcx, 0x3c
    rcx = t307;

    // 0x141b4f147: mov rax, r9
    rax = v11427;

    // 0x141b4f14a: shr rax, 0x20
    rax = t308;

    // 0x141b4f14e: shr rax, cl
    rax = t309;

    // 0x141b4f151: shl rdx, 0x27
    rdx = t310;

    // 0x141b4f155: or rdx, rdi
    rdx = t311;

    // 0x141b4f158: xor rax, r9
    rax = t312;

    // 0x141b4f15b: imul rax, r8
    rax = t313;

    // 0x141b4f169: mov r9, r10
    r9 = v11416;

    // 0x141b4f16c: xor r9, r8
    r9 = t314;

    // 0x141b4f16f: imul r9, r8
    r9 = t315;

    // 0x141b4f173: mov rcx, r9
    rcx = v11492;

    // 0x141b4f176: shr rcx, 0x3c
    rcx = t316;

    // 0x141b4f17a: mov rdi, r9
    rdi = v11492;

    // 0x141b4f17d: shr rdi, 0x20
    rdi = t317;

    // 0x141b4f181: shr rdi, cl
    rdi = t318;

    // 0x141b4f184: xor rdi, r9
    rdi = t319;

    // 0x141b4f187: imul rdi, r8
    rdi = t320;

    // 0x141b4f18b: xor rdi, rax
    rdi = t321;

    // 0x141b4f198: xor rax, rdi
    rax = t322;

    // 0x141b4f1ac: add rcx, rax
    rcx = t323;

    // 0x141b4f1b9: xor rax, rdi
    rax = t324;

    // 0x141b4f1c6: add rbx, rax
    rbx = t325;

    // 0x141b4f1c9: mov rax, rbx
    rax = v11580;

    // 0x141b4f1d2: and rax, r8
    rax = t326;

    // 0x141b4f1d5: imul rax, qword ptr [rbp - 0x148]
    rax = t327;

    // 0x141b4f1dd: mov r15, qword ptr [rbp - 0x70]
    r15 = v7712;

    // 0x141b4f1e1: imul r15d, ebx
    r15 = t328;

    // 0x141b4f1e5: mov r9, qword ptr [rbp - 0x160]
    r9 = v6071;

    // 0x141b4f1f0: shr rbx, 0x13
    rbx = t329;

    // 0x141b4f1f4: and rbx, r8
    rbx = t330;

    // 0x141b4f1f7: imul rbx, qword ptr [rbp - 0x170]
    rbx = t331;

    // 0x141b4f1ff: add rbx, r9
    rbx = v11630;

    // 0x141b4f202: shl rbx, 0x13
    rbx = t332;

    // 0x141b4f206: add rbx, rax
    rbx = t333;

    // 0x141b4f209: add r11, rcx
    r11 = v11561;

    // 0x141b4f20c: mov r10, r11
    r10 = v11657;

    // 0x141b4f20f: mov rax, qword ptr [rbp - 0x228]
    rax = v10342;

    // 0x141b4f216: sub r10, rax
    r10 = v11665;

    // 0x141b4f219: mov r8, qword ptr [rbp - 0x230]
    r8 = v10452;

    // 0x141b4f220: sub r11, r8
    r11 = v11657;

    // 0x141b4f223: sub r11, rax
    r11 = v11679;

    // 0x141b4f226: mov rax, r15
    rax = v11606;

    // 0x141b4f22d: add r10, r15
    r10 = t334;

    // 0x141b4f230: sub r10, r8
    r10 = v11708;

    // 0x141b4f233: mov r8, qword ptr [rbp - 0x60]
    r8 = v10516;

    // 0x141b4f23a: add r8, r8
    r8 = v11726;

    // 0x141b4f23d: mov r9, r11
    r9 = v11687;

    // 0x141b4f240: sub r11, r8
    r11 = v11687;

    // 0x141b4f243: sub r10, r8
    r10 = v11716;

    // 0x141b4f246: mov r14, r11
    r14 = v11743;

    // 0x141b4f249: and r11d, eax
    r11 = t335;

    // 0x141b4f24c: add r11, r11
    r11 = t336;

    // 0x141b4f24f: mov eax, ebx
    rax = t337;

    // 0x141b4f255: lea r8, [r10 + rax]
    r8 = t338;

    // 0x141b4f259: sub r8, r11
    r8 = t339;

    // 0x141b4f25c: mov rax, r10
    rax = v11751;

    // 0x141b4f25f: sub rax, r11
    rax = t340;

    // 0x141b4f262: mov r11d, eax
    r11 = t341;

    // 0x141b4f265: and r11d, ebx
    r11 = t342;

    // 0x141b4f268: add r11, r11
    r11 = t343;

    // 0x141b4f26b: mov r15, r8
    r15 = v11793;

    // 0x141b4f26e: sub r8, r11
    r8 = t344;

    // 0x141b4f27b: imul rdx, rdi
    rdx = t345;

    // 0x141b4f27f: add rdx, qword ptr [rbp - 0x68]
    rdx = v11842;

    // 0x141b4f299: and r9, r12
    r9 = t346;

    // 0x141b4f29c: and r14, r12
    r14 = t347;

    // 0x141b4f29f: and r15, r12
    r15 = t348;

    // 0x141b4f2a2: and r10, r12
    r10 = t349;

    // 0x141b4f2a5: and rax, r12
    rax = t350;

    // 0x141b4f2a8: mov rbx, rcx
    rbx = v11561;

    // 0x141b4f2ab: shr rbx, 0x27
    rbx = t351;

    // 0x141b4f2b5: seta r11b
    r11 = t352;

    // 0x141b4f2b9: mov rdi, r13
    rdi = v11267;

    // 0x141b4f2c5: shr rcx, 0x26
    rcx = t353;

    // 0x141b4f2d0: seta cl
    rcx = t354;

    // 0x141b4f2d6: adc esi, 0
    rsi = t355;

    // 0x141b4f2d9: and r8, r12
    r8 = t356;

    // 0x141b4f2df: adc esi, ecx
    rsi = t357;

    // 0x141b4f2e1: add ebx, dword ptr [rbp - 0xc8]
    rbx = t358;

    // 0x141b4f2e7: add ebx, dword ptr [rbp - 0x40]
    rbx = t358;

    // 0x141b4f2ea: sub ebx, dword ptr [rbp - 4]
    rbx = t358;

    // 0x141b4f2ed: add ebx, dword ptr [rbp - 0x10]
    rbx = t358;

    // 0x141b4f2f0: sub ebx, dword ptr [rbp - 0x58]
    rbx = t358;

    // 0x141b4f2f3: add ebx, dword ptr [rbp - 0xd0]
    rbx = t358;

    // 0x141b4f2f9: sub ebx, dword ptr [rbp - 0x80]
    rbx = t358;

    // 0x141b4f2ff: adc ebx, 0
    rbx = t359;

    // 0x141b4f302: sub ebx, dword ptr [rbp - 0x78]
    rbx = t359;

    // 0x141b4f313: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8772;

    // 0x141b4f317: mov rcx, qword ptr [rax + rcx]
    rcx = t360;

    // 0x141b4f31b: adc ebx, r11d
    rbx = t361;

    // 0x141b4f31e: sub ebx, esi
    rbx = t362;

    // 0x141b4f320: shl rbx, 0x27
    rbx = t363;

    // 0x141b4f324: or rbx, r8
    rbx = t364;

    // 0x141b4f331: imul rax, rbx
    rax = t365;

    // 0x141b4f335: add rax, qword ptr [rbp - 0x68]
    rax = v12151;

    // 0x141b4f339: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4407;

    // 0x141b4f340: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4329;

    // 0x141b4f34a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9966;

    // 0x141b4f355: add r9, rsi
    r9 = v12163;

    // 0x141b4f366: add r9, qword ptr [rbp - 0x128]
    r9 = v12191;

    // 0x141b4f36d: mov r8, qword ptr [rbp - 0x28]
    r8 = v10902;

    // 0x141b4f371: sub r9, r8
    r9 = v12195;

    // 0x141b4f374: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10154;

    // 0x141b4f378: sub rsi, r8
    rsi = v12213;

    // 0x141b4f37b: sub rax, rdx
    rax = v12155;

    // 0x141b4f37e: sub r9, rdx
    r9 = v12205;

    // 0x141b4f381: sub rsi, rdx
    rsi = v12215;

    // 0x141b4f384: mov r13, qword ptr [rbp - 0x48]
    r13 = v9412;

    // 0x141b4f38c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11854;

    // 0x141b4f390: add rdx, rax
    rdx = v12249;

    // 0x141b4f393: sub r9, rax
    r9 = v12231;

    // 0x141b4f396: sub rsi, rax
    rsi = v12239;

    // 0x141b4f3a1: add rdx, r9
    rdx = v12279;

    // 0x141b4f3a4: sub rsi, r9
    rsi = v12271;

    // 0x141b4f3af: add rsi, rdx
    rsi = v12283;

    // 0x141b4f3b6: mov rax, qword ptr [rbp - 0xf0]
    rax = v3321;

    // 0x141b4f3bd: sub rax, rcx
    rax = t366;

    // 0x141b4f3c0: imul rax, qword ptr [rbp - 0x240]
    rax = t367;

    // 0x141b4f3c8: add rax, rcx
    rax = t368;

    // 0x141b4f3d2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9252;

    // 0x141b4f3d9: mov rsi, qword ptr [rbp - 0x238]
    rsi = v4355;

    // 0x141b4f400: add rax, rsi
    rax = v12357;

    // 0x141b4f403: mov rdx, rcx
    rdx = v12371;

    // 0x141b4f406: sub rdx, rsi
    rdx = v12383;

    // 0x141b4f409: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9833;

    // 0x141b4f410: add r14, rdx
    r14 = v12393;

    // 0x141b4f425: xor r8, qword ptr [rbp - 0xd8]
    r8 = t369;

    // 0x141b4f436: add rsi, r8
    rsi = t370;

    // 0x141b4f439: mov edi, esi
    rdi = t371;

    // 0x141b4f43b: mov r8, qword ptr [rbp - 0x90]
    r8 = v5843;

    // 0x141b4f445: add rdi, rdi
    rdi = v12431;

    // 0x141b4f448: lea r10, [r8 + rsi]
    r10 = v12418;

    // 0x141b4f44c: mov rbx, r8
    rbx = v12429;

    // 0x141b4f44f: mov r8, r10
    r8 = v12446;

    // 0x141b4f452: sub r10, rdi
    r10 = v12446;

    // 0x141b4f455: mov r9, r10
    r9 = v12452;

    // 0x141b4f458: mov r11, qword ptr [rbp - 0x70]
    r11 = v11606;

    // 0x141b4f45c: lea rdi, [r10 + r11]
    rdi = t372;

    // 0x141b4f460: and r10d, r11d
    r10 = t373;

    // 0x141b4f463: mov r15, r11
    r15 = v12462;

    // 0x141b4f466: add r10, r10
    r10 = t374;

    // 0x141b4f469: mov r11, rdi
    r11 = v12464;

    // 0x141b4f46c: sub rdi, r10
    rdi = t375;

    // 0x141b4f46f: add rax, r14
    rax = v12403;

    // 0x141b4f472: sub rdx, r14
    rdx = v12385;

    // 0x141b4f475: and r8, r12
    r8 = t376;

    // 0x141b4f478: and r9, r12
    r9 = t377;

    // 0x141b4f47b: and r11, r12
    r11 = t378;

    // 0x141b4f47e: shr rsi, 0x27
    rsi = t379;

    // 0x141b4f488: seta r10b
    r10 = t380;

    // 0x141b4f48c: and rdi, r12
    rdi = t381;

    // 0x141b4f494: seta bl
    rbx = t382;

    // 0x141b4f49a: adc r10d, esi
    r10 = t383;

    // 0x141b4f4a0: mov r15, qword ptr [rbp - 0x248]
    r15 = v3689;

    // 0x141b4f4a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9607;

    // 0x141b4f4b1: mov rsi, qword ptr [rbp - 0x188]
    rsi = v9741;

    // 0x141b4f4bc: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9945;

    // 0x141b4f4c7: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10117;

    // 0x141b4f4d5: mov rsi, qword ptr [rbp - 0x250]
    rsi = v4258;

    // 0x141b4f4e3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12303;

    // 0x141b4f4ee: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v12336;

    // 0x141b4f4fc: sbb r10d, ebx
    r10 = t384;

    // 0x141b4f4ff: shl r10, 0x27
    r10 = t385;

    // 0x141b4f503: or r10, rdi
    r10 = t386;

    // 0x141b4f510: imul rsi, r10
    rsi = t387;

    // 0x141b4f514: add rsi, rdx
    rsi = v12722;

    // 0x141b4f517: sub rcx, r14
    rcx = v12371;

    // 0x141b4f51e: add rax, rsi
    rax = v12742;

    // 0x141b4f521: sub rcx, rsi
    rcx = v12734;

    // 0x141b4f52c: add rcx, rax
    rcx = v12746;

    // 0x141b4f536: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v4394;

    // 0x141b4f53d: sub r12, qword ptr [rbp - 0x88]
    r12 = t388;

    // 0x141b4f544: mov r14, r12
    r14 = v12787;

    // 0x141b4f547: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9252;

    // 0x141b4f54e: imul r14, r9
    r14 = t389;

    // 0x141b4f55c: imul rdx, r9
    rdx = t390;

    // 0x141b4f56a: imul rsi, r9
    rsi = t391;

    // 0x141b4f56e: mov r11, qword ptr [rbp - 0x258]
    r11 = v4368;

    // 0x141b4f59f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v4286;

    // 0x141b4f5a6: imul r9, rbx
    r9 = t392;

    // 0x141b4f5aa: mov r10, r8
    r10 = v12829;

    // 0x141b4f5ad: sub r10, r11
    r10 = v12841;

    // 0x141b4f5b0: add r10, r9
    r10 = v12837;

    // 0x141b4f5bd: imul r9, rbx
    r9 = t393;

    // 0x141b4f5c1: add rdi, r11
    rdi = v12815;

    // 0x141b4f5c4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9277;

    // 0x141b4f5cc: add rdi, r10
    rdi = v12875;

    // 0x141b4f5cf: sub r8, r10
    r8 = v12829;

    // 0x141b4f5d2: add r9, r8
    r9 = v12861;

    // 0x141b4f5d5: sub r9, r11
    r9 = v12895;

    // 0x141b4f5d8: mov r13, qword ptr [rbp - 0x98]
    r13 = v9230;

    // 0x141b4f5e3: add rdi, r9
    rdi = v12913;

    // 0x141b4f5e6: sub r8, r9
    r8 = v12887;

    // 0x141b4f605: mov r11, r8
    r11 = v12925;

    // 0x141b4f608: mov rax, qword ptr [rbp - 0x48]
    rax = v9412;

    // 0x141b4f610: add r9, r8
    r9 = v12925;

    // 0x141b4f613: sub r9, r11
    r9 = v12953;

    // 0x141b4f616: mov rbx, qword ptr [rbp - 0x178]
    rbx = v4065;

    // 0x141b4f621: add r10, r8
    r10 = v12925;

    // 0x141b4f624: sub r10, r11
    r10 = v12975;

    // 0x141b4f627: add r11, r9
    r11 = v12971;

    // 0x141b4f62a: sub r10, r9
    r10 = v12983;

    // 0x141b4f62d: add rdi, r11
    rdi = v12991;

    // 0x141b4f630: sub r8, r11
    r8 = v12925;

    // 0x141b4f63b: add rdi, r10
    rdi = v13023;

    // 0x141b4f63e: sub r8, r10
    r8 = v13015;

    // 0x141b4f649: add r8, rdi
    r8 = v13027;

    // 0x141b4f653: mov rdi, qword ptr [rbp - 0x260]
    rdi = v4381;

    // 0x141b4f65a: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4526;

    // 0x141b4f661: sub rdi, r8
    rdi = v13066;

    // 0x141b4f664: imul rdi, qword ptr [rbp - 0x150]
    rdi = t394;

    // 0x141b4f66c: add rdi, r8
    rdi = v13078;

    // 0x141b4f676: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v4420;

    // 0x141b4f67d: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4394;

    // 0x141b4f684: sub rdi, r8
    rdi = t395;

    // 0x141b4f68f: add rdi, r8
    rdi = v13101;

    // 0x141b4f692: mov r8, rdi
    r8 = v13117;

    // 0x141b4f6a3: mov r9, qword ptr [rbp - 0x88]
    r9 = v10022;

    // 0x141b4f6aa: add r9, r14
    r9 = t396;

    // 0x141b4f6b7: sub r8, r9
    r8 = t397;

    // 0x141b4f6ba: mov r11, rcx
    r11 = v12873;

    // 0x141b4f6c1: sub rdi, r9
    rdi = t398;

    // 0x141b4f6c4: add r9, r8
    r9 = v13135;

    // 0x141b4f6c7: sub rdi, r8
    rdi = v13159;

    // 0x141b4f6ca: add r8, r14
    r8 = v12799;

    // 0x141b4f6cd: sub r12, r8
    r12 = t399;

    // 0x141b4f6da: sub rcx, r9
    rcx = t400;

    // 0x141b4f6dd: mov r14, r13
    r14 = v12911;

    // 0x141b4f6e4: add r9, rcx
    r9 = v13167;

    // 0x141b4f6e7: sub rdi, rcx
    rdi = v13175;

    // 0x141b4f6ea: sub r12, rcx
    r12 = v13191;

    // 0x141b4f6f7: sub rcx, r9
    rcx = t401;

    // 0x141b4f6fe: add r9, rcx
    r9 = v13215;

    // 0x141b4f701: sub rdi, rcx
    rdi = v13223;

    // 0x141b4f704: sub r12, rcx
    r12 = v13231;

    // 0x141b4f70b: add r9, rdi
    r9 = v13253;

    // 0x141b4f70e: sub r12, rdi
    r12 = v13269;

    // 0x141b4f719: add r12, r9
    r12 = v13281;

    // 0x141b4f72d: add rax, qword ptr [rbp - 0x130]
    rax = t402;

    // 0x141b4f73e: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v4273;

    // 0x141b4f756: sub r8, rcx
    r8 = v13346;

    // 0x141b4f759: mov r9, r8
    r9 = v13348;

    // 0x141b4f760: mov r13, qword ptr [rbp - 0x140]
    r13 = v9029;

    // 0x141b4f767: add r13, r10
    r13 = t403;

    // 0x141b4f774: mov r11, qword ptr [rbp - 0x38]
    r11 = v9208;

    // 0x141b4f778: sub rdi, r11
    rdi = t404;

    // 0x141b4f77b: mov r12, qword ptr [rbp - 0x158]
    r12 = v9507;

    // 0x141b4f782: sub r12, r11
    r12 = t405;

    // 0x141b4f785: add r11, r10
    r11 = t406;

    // 0x141b4f78c: sub r10, rcx
    r10 = v13332;

    // 0x141b4f78f: mov r11, r10
    r11 = v13413;

    // 0x141b4f792: sub r11, r9
    r11 = v13421;

    // 0x141b4f795: add rax, r11
    rax = t407;

    // 0x141b4f79d: add rax, r9
    rax = v13358;

    // 0x141b4f7a0: sub r8, rax
    r8 = v13348;

    // 0x141b4f7a7: sub r10, rax
    r10 = v13413;

    // 0x141b4f7aa: sub r10, r8
    r10 = v13463;

    // 0x141b4f7c2: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4407;

    // 0x141b4f7c9: sub r10, rax
    r10 = v13493;

    // 0x141b4f7cc: sub r10, rcx
    r10 = v13495;

    // 0x141b4f7cf: sub r10, r8
    r10 = v13503;

    // 0x141b4f7d2: sub r10, r9
    r10 = v13511;

    // 0x141b4f7d5: mov r11, r10
    r11 = v13519;

    // 0x141b4f7e5: add rax, rcx
    rax = v13342;

    // 0x141b4f7e8: add rax, r8
    rax = v13459;

    // 0x141b4f7eb: add rax, r9
    rax = v13489;

    // 0x141b4f7f8: add rcx, rax
    rcx = v13563;

    // 0x141b4f7fb: mov r8, qword ptr [rbp - 0x180]
    r8 = v3992;

    // 0x141b4f806: add rcx, r10
    rcx = v13565;

    // 0x141b4f81a: add rax, rsi
    rax = t408;

    // 0x141b4f82c: mov r11, r13
    r11 = v13364;

    // 0x141b4f82f: sub r9, r13
    r9 = t409;

    // 0x141b4f832: sub rsi, rax
    rsi = v12811;

    // 0x141b4f83f: lea r13, [rsi + rcx]
    r13 = t410;

    // 0x141b4f843: mov r10, r14
    r10 = v13209;

    // 0x141b4f84a: or r10, rbx
    r10 = v12969;

    // 0x141b4f851: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v4420;

    // 0x141b4f858: sub r9, r11
    r9 = t411;

    // 0x141b4f85b: mov r14, r11
    r14 = v13614;

    // 0x141b4f85e: sub r9, r10
    r9 = v13655;

    // 0x141b4f861: mov r11, r9
    r11 = v13665;

    // 0x141b4f86e: add r9, r11
    r9 = t412;

    // 0x141b4f871: add r10, r14
    r10 = v13663;

    // 0x141b4f87e: add r11, r10
    r11 = t413;

    // 0x141b4f885: add r11, r9
    r11 = v13695;

    // 0x141b4f8ae: add r10, r9
    r10 = v13740;

    // 0x141b4f8bc: sub r12, rdi
    r12 = v13386;

    // 0x141b4f8c9: add r9, r12
    r9 = t414;

    // 0x141b4f8cc: mov r10, qword ptr [rbp - 0x38]
    r10 = v13394;

    // 0x141b4f8d0: add r10, rdi
    r10 = v13783;

    // 0x141b4f8dd: add rdi, r10
    rdi = t415;

    // 0x141b4f8e4: add rdi, r9
    rdi = v13795;

    // 0x141b4f8ee: sub rsi, r13
    rsi = v13624;

    // 0x141b4f8fb: add rdi, rsi
    rdi = t416;

    // 0x141b4f903: sub rsi, rdi
    rsi = v13826;

    // 0x141b4f906: add rcx, rsi
    rcx = t417;

    // 0x141b4f90d: sub rsi, rcx
    rsi = v13848;

    // 0x141b4f91a: add r9, rsi
    r9 = t418;

    // 0x141b4f925: sub rsi, r9
    rsi = v13868;

    // 0x141b4f932: add r10, rsi
    r10 = t419;

    // 0x141b4f939: add rdx, qword ptr [rbp - 0x1d8]
    rdx = t420;

    // 0x141b4f940: add rdx, rax
    rdx = v13912;

    // 0x141b4f943: add rdx, r13
    rdx = v13920;

    // 0x141b4f946: add rdx, rdi
    rdx = v13928;

    // 0x141b4f949: add rdx, rcx
    rdx = v13936;

    // 0x141b4f94c: add rdx, r9
    rdx = v13944;

    // 0x141b4f94f: add rdx, r10
    rdx = v13952;

    // 0x141b4f95c: add rax, rdx
    rax = t421;

    // 0x141b4f95f: add rax, qword ptr [rbp - 0xc0]
    rax = t422;

    // 0x141b4f966: mov r12, r15
    r12 = v12604;

    // 0x141b4f970: pop rbp
    rbp = v2057;

    // 0x14043196d: mov rsp, r12
    rsp = v13986;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12619;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12632;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12645;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12658;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12671;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12684;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12766;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13047;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13082;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13301;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14070;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14014;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14014;

    // 0x1401b0898: imul rdx, rax
    rdx = t423;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14144;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t424;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14144;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t425;

    // 0x1401b08aa: shr rbx, cl
    rbx = t426;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t427;

    // 0x1401b08b0: imul rbx, rax
    rbx = t428;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t429;

    // 0x1401b08c1: imul rax, rbx
    rax = t430;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t431;

    // 0x1401b08d2: xor rcx, rax
    rcx = t432;

    // 0x1401b08df: imul rax, rbx
    rax = t433;

    // 0x1401b08ed: xor r8, rax
    r8 = t434;

    // 0x1401b08fa: imul rax, rbx
    rax = t435;

    // 0x1401b0905: sub r9, rax
    r9 = t436;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v2048;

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
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
    *(uint64_t*)0x7fff001fee70 = v2050;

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
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t451;
    *(uint8_t*)0x7fff001fee96 = t452;
    *(uint8_t*)0x7fff001fee95 = t453;
    *(uint8_t*)0x7fff001fee94 = t454;
    *(uint8_t*)0x7fff001fee93 = t455;
    *(uint8_t*)0x7fff001fee92 = t456;
    *(uint8_t*)0x7fff001fee91 = t457;
    *(uint64_t*)0x7fff001fee90 = v2054;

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
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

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
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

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
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t479;
    *(uint8_t*)0x7fff001fef3e = t480;
    *(uint8_t*)0x7fff001fef3d = t481;
    *(uint8_t*)0x7fff001fef3c = t482;
    *(uint8_t*)0x7fff001fef3b = t483;
    *(uint8_t*)0x7fff001fef3a = t484;
    *(uint8_t*)0x7fff001fef39 = t485;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t486;
    *(uint8_t*)0x7fff001fef46 = t487;
    *(uint8_t*)0x7fff001fef45 = t488;
    *(uint8_t*)0x7fff001fef44 = t489;
    *(uint8_t*)0x7fff001fef43 = t490;
    *(uint8_t*)0x7fff001fef42 = t491;
    *(uint8_t*)0x7fff001fef41 = t492;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t500;
    *(uint8_t*)0x7fff001fef96 = t501;
    *(uint8_t*)0x7fff001fef95 = t502;
    *(uint8_t*)0x7fff001fef94 = t503;
    *(uint8_t*)0x7fff001fef93 = t504;
    *(uint8_t*)0x7fff001fef92 = t505;
    *(uint8_t*)0x7fff001fef91 = t506;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
    *(uint64_t*)0x7fff001fef98 = v2059;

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
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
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
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039e81a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141123e20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141123e2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141123e40: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141123e52: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141123e67: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141b4d7da: push rbp
    *(uint8_t*)0x7fff001fee37 = t493;
    *(uint8_t*)0x7fff001fee36 = t494;
    *(uint8_t*)0x7fff001fee35 = t495;
    *(uint8_t*)0x7fff001fee34 = t496;
    *(uint8_t*)0x7fff001fee33 = t497;
    *(uint8_t*)0x7fff001fee32 = t498;
    *(uint8_t*)0x7fff001fee31 = t499;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b4d80b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xebd7d3ad15b45da1;

    // 0x141b4d811: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141b4d820: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xebd7d3ad15b45da2;

    // 0x141b4d826: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x141b4d834: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2900;

    // 0x141b4d840: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2915;

    // 0x141b4d84e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2930;

    // 0x141b4d86f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2979;

    // 0x141b4d87f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x31e528bc292f394e;

    // 0x141b4d885: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3015;

    // 0x141b4d8fa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t521;
    *(uint8_t*)0x7fff001fedee = t522;
    *(uint8_t*)0x7fff001feded = t523;
    *(uint8_t*)0x7fff001fedec = t524;
    *(uint8_t*)0x7fff001fedeb = t525;
    *(uint8_t*)0x7fff001fedea = t526;
    *(uint8_t*)0x7fff001fede9 = t527;
    *(uint64_t*)0x7fff001fede8 = v3143;

    // 0x141b4d90e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t528;
    *(uint8_t*)0x7fff001fecae = t529;
    *(uint8_t*)0x7fff001fecad = t530;
    *(uint8_t*)0x7fff001fecac = t531;
    *(uint8_t*)0x7fff001fecab = t532;
    *(uint8_t*)0x7fff001fecaa = t533;
    *(uint8_t*)0x7fff001feca9 = t534;
    *(uint64_t*)0x7fff001feca8 = v3030;

    // 0x141b4d93a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t535;
    *(uint8_t*)0x7fff001fedb6 = t536;
    *(uint8_t*)0x7fff001fedb5 = t537;
    *(uint8_t*)0x7fff001fedb4 = t538;
    *(uint8_t*)0x7fff001fedb3 = t539;
    *(uint8_t*)0x7fff001fedb2 = t540;
    *(uint8_t*)0x7fff001fedb1 = t541;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x141b4d96d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v3285;

    // 0x141b4d983: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t549;
    *(uint8_t*)0x7fff001fed46 = t550;
    *(uint8_t*)0x7fff001fed45 = t551;
    *(uint8_t*)0x7fff001fed44 = t552;
    *(uint8_t*)0x7fff001fed43 = t553;
    *(uint8_t*)0x7fff001fed42 = t554;
    *(uint8_t*)0x7fff001fed41 = t555;
    *(uint64_t*)0x7fff001fed40 = v3321;

    // 0x141b4d9cd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t556;
    *(uint8_t*)0x7fff001fed9e = t557;
    *(uint8_t*)0x7fff001fed9d = t558;
    *(uint8_t*)0x7fff001fed9c = t559;
    *(uint8_t*)0x7fff001fed9b = t560;
    *(uint8_t*)0x7fff001fed9a = t561;
    *(uint8_t*)0x7fff001fed99 = t562;
    *(uint64_t*)0x7fff001fed98 = v3384;

    // 0x141b4da27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v3344;

    // 0x141b4da4d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t570;
    *(uint8_t*)0x7fff001fedbe = t571;
    *(uint8_t*)0x7fff001fedbd = t572;
    *(uint8_t*)0x7fff001fedbc = t573;
    *(uint8_t*)0x7fff001fedbb = t574;
    *(uint8_t*)0x7fff001fedba = t575;
    *(uint8_t*)0x7fff001fedb9 = t576;
    *(uint64_t*)0x7fff001fedb8 = v3460;

    // 0x141b4db10: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t577;
    *(uint8_t*)0x7fff001fecde = t578;
    *(uint8_t*)0x7fff001fecdd = t579;
    *(uint8_t*)0x7fff001fecdc = t580;
    *(uint8_t*)0x7fff001fecdb = t581;
    *(uint8_t*)0x7fff001fecda = t582;
    *(uint8_t*)0x7fff001fecd9 = t583;
    *(uint64_t*)0x7fff001fecd8 = v3636;

    // 0x141b4db46: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t584;
    *(uint8_t*)0x7fff001fece6 = t585;
    *(uint8_t*)0x7fff001fece5 = t586;
    *(uint8_t*)0x7fff001fece4 = t587;
    *(uint8_t*)0x7fff001fece3 = t588;
    *(uint8_t*)0x7fff001fece2 = t589;
    *(uint8_t*)0x7fff001fece1 = t590;
    *(uint64_t*)0x7fff001fece0 = v3729;

    // 0x141b4db74: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x30;
    *(uint8_t*)0x7fff001febce = 0x58;
    *(uint8_t*)0x7fff001febcd = 0xa3;
    *(uint8_t*)0x7fff001febcc = 0x2;
    *(uint8_t*)0x7fff001febcb = 0x82;
    *(uint8_t*)0x7fff001febca = 0xde;
    *(uint8_t*)0x7fff001febc9 = 0x8a;
    *(uint64_t*)0x7fff001febc8 = v3862;

    // 0x141b4db7e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3875;

    // 0x141b4dbce: cmp r13, rax
    *(bytes<0>*)<sym> = t591;

    // 0x141b4dbe2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3992;

    // 0x141b4dbfc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4032;

    // 0x141b4dc09: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4047;

    // 0x141b4dc13: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4065;

    // 0x141b4dc23: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4080;

    // 0x141b4dc3c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4125;

    // 0x141b4dc51: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4161;

    // 0x141b4dc5f: or esi, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141b4dc62: and esi, eax
    *(bytes<0>*)<sym> = t593;

    // 0x141b4dc67: movzx ecx, cl
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141b4dc6a: and ecx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x141b4dc6f: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t597;
    *(uint8_t*)0x7fff001febf6 = t598;
    *(uint8_t*)0x7fff001febf5 = t599;
    *(uint8_t*)0x7fff001febf4 = t600;
    *(uint8_t*)0x7fff001febf3 = t601;
    *(uint8_t*)0x7fff001febf2 = t602;
    *(uint8_t*)0x7fff001febf1 = t603;
    *(uint64_t*)0x7fff001febf0 = v4213;

    // 0x141b4dc91: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v3689;

    // 0x141b4dca0: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t604;
    *(uint8_t*)0x7fff001febe6 = t605;
    *(uint8_t*)0x7fff001febe5 = t606;
    *(uint8_t*)0x7fff001febe4 = t607;
    *(uint8_t*)0x7fff001febe3 = t608;
    *(uint8_t*)0x7fff001febe2 = t609;
    *(uint8_t*)0x7fff001febe1 = t610;
    *(uint64_t*)0x7fff001febe0 = v4258;

    // 0x141b4dcaa: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x6b;
    *(uint8_t*)0x7fff001fec66 = 0xa5;
    *(uint8_t*)0x7fff001fec65 = 0x80;
    *(uint8_t*)0x7fff001fec64 = 0x4b;
    *(uint8_t*)0x7fff001fec63 = 0xb5;
    *(uint8_t*)0x7fff001fec62 = 0xf;
    *(uint8_t*)0x7fff001fec61 = 0xd3;
    *(uint64_t*)0x7fff001fec60 = v4273;

    // 0x141b4dcb5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t611;
    *(uint8_t*)0x7fff001fec9e = t612;
    *(uint8_t*)0x7fff001fec9d = t613;
    *(uint8_t*)0x7fff001fec9c = t614;
    *(uint8_t*)0x7fff001fec9b = t615;
    *(uint8_t*)0x7fff001fec9a = t616;
    *(uint8_t*)0x7fff001fec99 = t617;
    *(uint64_t*)0x7fff001fec98 = v4286;

    // 0x141b4dcc4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t618;
    *(uint8_t*)0x7fff001fed06 = t619;
    *(uint8_t*)0x7fff001fed05 = t620;
    *(uint8_t*)0x7fff001fed04 = t621;
    *(uint8_t*)0x7fff001fed03 = t622;
    *(uint8_t*)0x7fff001fed02 = t623;
    *(uint8_t*)0x7fff001fed01 = t624;
    *(uint64_t*)0x7fff001fed00 = v4301;

    // 0x141b4dcd9: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v4316;

    // 0x141b4dce7: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4329;

    // 0x141b4dcf5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t625;
    *(uint8_t*)0x7fff001fedc6 = t626;
    *(uint8_t*)0x7fff001fedc5 = t627;
    *(uint8_t*)0x7fff001fedc4 = t628;
    *(uint8_t*)0x7fff001fedc3 = t629;
    *(uint8_t*)0x7fff001fedc2 = t630;
    *(uint8_t*)0x7fff001fedc1 = t631;
    *(uint64_t*)0x7fff001fedc0 = v4342;

    // 0x141b4dd00: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4355;

    // 0x141b4dd0e: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4368;

    // 0x141b4dd1c: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t632;
    *(uint8_t*)0x7fff001febd6 = t633;
    *(uint8_t*)0x7fff001febd5 = t634;
    *(uint8_t*)0x7fff001febd4 = t635;
    *(uint8_t*)0x7fff001febd3 = t636;
    *(uint8_t*)0x7fff001febd2 = t637;
    *(uint8_t*)0x7fff001febd1 = t638;
    *(uint64_t*)0x7fff001febd0 = v4381;

    // 0x141b4dd2a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t639;
    *(uint8_t*)0x7fff001fec76 = t640;
    *(uint8_t*)0x7fff001fec75 = t641;
    *(uint8_t*)0x7fff001fec74 = t642;
    *(uint8_t*)0x7fff001fec73 = t643;
    *(uint8_t*)0x7fff001fec72 = t644;
    *(uint8_t*)0x7fff001fec71 = t645;
    *(uint64_t*)0x7fff001fec70 = v4394;

    // 0x141b4dd38: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x2;
    *(uint8_t*)0x7fff001fec86 = 0xb6;
    *(uint8_t*)0x7fff001fec85 = 0xcd;
    *(uint8_t*)0x7fff001fec84 = 0x3f;
    *(uint8_t*)0x7fff001fec83 = 0x95;
    *(uint8_t*)0x7fff001fec82 = 0x6d;
    *(uint8_t*)0x7fff001fec81 = 0xe5;
    *(uint64_t*)0x7fff001fec80 = v4407;

    // 0x141b4dd46: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xf8;
    *(uint8_t*)0x7fff001fec6e = 0x3e;
    *(uint8_t*)0x7fff001fec6d = 0x2e;
    *(uint8_t*)0x7fff001fec6c = 0x5c;
    *(uint8_t*)0x7fff001fec6b = 0xa8;
    *(uint8_t*)0x7fff001fec6a = 0x44;
    *(uint8_t*)0x7fff001fec69 = 0x25;
    *(uint64_t*)0x7fff001fec68 = v4420;

    // 0x141b4dd5b: mov byte ptr [rax + rdx], cl
    *(uint8_t*)0x7fff001ff037 = 0x0;

    // 0x141b4dd9e: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t646;
    *(uint8_t*)0x7fff001fecce = t647;
    *(uint8_t*)0x7fff001feccd = t648;
    *(uint8_t*)0x7fff001feccc = t649;
    *(uint8_t*)0x7fff001feccb = t650;
    *(uint8_t*)0x7fff001fecca = t651;
    *(uint8_t*)0x7fff001fecc9 = t652;
    *(uint64_t*)0x7fff001fecc8 = v4314;

    // 0x141b4ddb4: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4526;

    // 0x141b4ddc8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4541;

    // 0x141b4de5b: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4677;

    // 0x141b4de89: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4729;

    // 0x141b4deba: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xbf;
    *(uint8_t*)0x7fff001fee26 = 0x18;
    *(uint8_t*)0x7fff001fee25 = 0xb7;
    *(uint8_t*)0x7fff001fee24 = 0x81;
    *(uint64_t*)0x7fff001fee20 = v4785;

    // 0x141b4defe: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v4875;

    // 0x141b4df26: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t653;
    *(uint8_t*)0x7fff001fecfe = t654;
    *(uint8_t*)0x7fff001fecfd = t655;
    *(uint8_t*)0x7fff001fecfc = t656;
    *(uint8_t*)0x7fff001fecfb = t657;
    *(uint8_t*)0x7fff001fecfa = t658;
    *(uint8_t*)0x7fff001fecf9 = t659;
    *(uint64_t*)0x7fff001fecf8 = v4913;

    // 0x141b4df51: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t660;
    *(uint8_t*)0x7fff001fed1e = t661;
    *(uint8_t*)0x7fff001fed1d = t662;
    *(uint8_t*)0x7fff001fed1c = t663;
    *(uint8_t*)0x7fff001fed1b = t664;
    *(uint8_t*)0x7fff001fed1a = t665;
    *(uint8_t*)0x7fff001fed19 = t666;
    *(uint64_t*)0x7fff001fed18 = v4962;

    // 0x141b4df6b: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4985;

    // 0x141b4df80: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4299;

    // 0x141b4df87: cmp rax, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b4df8e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5007;

    // 0x141b4df9d: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x141b4dfa7: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4783;

    // 0x141b4dfaf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5111;

    // 0x141b4dfc0: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0xcae1aaa;

    // 0x141b4dfcd: cmp rax, r8
    *(bytes<0>*)<sym> = 0xc;

    // 0x141b4dfda: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v5182;

    // 0x141b4dff0: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4597;

    // 0x141b4dffc: mov qword ptr [rbp - 0x170], r11
    *(uint64_t*)0x7fff001fecc0 = v5204;

    // 0x141b4e010: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v5265;

    // 0x141b4e05f: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5200;

    // 0x141b4e06e: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141b4e07c: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e091: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e09a: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e0ad: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v5519;

    // 0x141b4e0bd: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e0fb: mov dword ptr [rbp - 0x160], r10d
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x141b4e114: cmp word ptr [rbp - 0x68], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e120: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e135: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e13b: test dword ptr [rbp - 0x148], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e14f: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e15a: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e16d: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e19f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5826;

    // 0x141b4e1b5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5843;

    // 0x141b4e206: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b4e21b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6000;

    // 0x141b4e23e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x1;
    *(uint64_t*)0x7fff001fece8 = v6040;

    // 0x141b4e247: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x1;
    *(uint64_t*)0x7fff001fecc0 = v6058;

    // 0x141b4e251: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6071;

    // 0x141b4e27f: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5820;

    // 0x141b4e298: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6161;

    // 0x141b4e2f5: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e308: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e31e: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x3247;

    // 0x141b4e332: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e35a: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v6099;

    // 0x141b4e385: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e3a4: mov qword ptr [r10 + r11], r12
    *(uint8_t*)0x7fff001ff077 = t667;
    *(uint8_t*)0x7fff001ff076 = t668;
    *(uint8_t*)0x7fff001ff075 = t669;
    *(uint8_t*)0x7fff001ff074 = t670;
    *(uint8_t*)0x7fff001ff073 = t671;
    *(uint8_t*)0x7fff001ff072 = t672;
    *(uint8_t*)0x7fff001ff071 = t673;
    *(uint64_t*)0x7fff001ff070 = v6588;

    // 0x141b4e3ab: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e3c4: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e3d0: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e3e2: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x77d4;

    // 0x141b4e3ed: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x77d4;

    // 0x141b4e3fa: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0xadf7;

    // 0x141b4e431: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b4e446: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v6858;

    // 0x141b4e477: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x1f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xe9;
    *(uint64_t*)0x7fff001fed18 = v6923;

    // 0x141b4e4d4: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141b4e4e6: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e515: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e51f: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e543: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141b4e554: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5a0: cmp word ptr [rbp - 0xa0], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5ae: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5c6: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5cc: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5dd: cmp word ptr [rbp - 0x28], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5ea: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e5fe: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e61e: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e666: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b4e67b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v7671;

    // 0x141b4e6a8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t674;
    *(uint8_t*)0x7fff001fedc6 = t675;
    *(uint8_t*)0x7fff001fedc5 = t676;
    *(uint8_t*)0x7fff001fedc4 = t677;
    *(uint8_t*)0x7fff001fedc3 = t678;
    *(uint8_t*)0x7fff001fedc2 = t679;
    *(uint8_t*)0x7fff001fedc1 = t680;
    *(uint64_t*)0x7fff001fedc0 = v7712;

    // 0x141b4e6ac: mov edx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x141b4e6bf: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t682;

    // 0x141b4e6c5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t683;
    *(uint8_t*)0x7fff001fee0e = t684;
    *(uint8_t*)0x7fff001fee0d = t685;
    *(uint8_t*)0x7fff001fee0c = t686;
    *(uint8_t*)0x7fff001fee0b = t687;
    *(uint8_t*)0x7fff001fee0a = t688;
    *(uint8_t*)0x7fff001fee09 = t689;
    *(uint64_t*)0x7fff001fee08 = v7733;

    // 0x141b4e6e3: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x1f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xe9;
    *(uint64_t*)0x7fff001fed28 = v7794;

    // 0x141b4e6f6: and eax, esi
    *(bytes<0>*)<sym> = t690;

    // 0x141b4e6ff: and esi, edi
    *(bytes<0>*)<sym> = t691;

    // 0x141b4e701: add esi, esi
    *(bytes<0>*)<sym> = t692;

    // 0x141b4e703: neg esi
    *(bytes<0>*)<sym> = t693;

    // 0x141b4e705: lea r15d, [rcx + rsi]
    *(bytes<0>*)<sym> = t694;

    // 0x141b4e709: add r15d, 0x3263
    *(bytes<0>*)<sym> = t695;

    // 0x141b4e710: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t696;

    // 0x141b4e71c: and r9d, esi
    *(bytes<0>*)<sym> = t690;

    // 0x141b4e71f: and r14d, esi
    *(bytes<0>*)<sym> = t697;

    // 0x141b4e722: and r15d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x141b4e72f: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141b4e732: mov r11d, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x141b4e735: shr r11d, 0xf
    *(bytes<0>*)<sym> = t700;

    // 0x141b4e745: cmp dx, ax
    *(bytes<0>*)<sym> = t701;

    // 0x141b4e74e: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e755: add ecx, esi
    *(bytes<0>*)<sym> = t702;

    // 0x141b4e75f: and r12d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x141b4e76a: and r10d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x141b4e770: cmp r14d, edi
    *(bytes<0>*)<sym> = t704;

    // 0x141b4e777: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t705;

    // 0x141b4e77b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t706;
    *(uint8_t*)0x7fff001fed8e = t707;
    *(uint8_t*)0x7fff001fed8d = t708;
    *(uint8_t*)0x7fff001fed8c = t709;
    *(uint8_t*)0x7fff001fed8b = t710;
    *(uint8_t*)0x7fff001fed8a = t711;
    *(uint8_t*)0x7fff001fed89 = t712;
    *(uint64_t*)0x7fff001fed88 = v8055;

    // 0x141b4e782: add ecx, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x141b4e784: and ecx, 0x548a
    *(bytes<0>*)<sym> = t714;

    // 0x141b4e78c: cmp r15w, r14w
    *(bytes<0>*)<sym> = t715;

    // 0x141b4e799: add eax, edx
    *(bytes<0>*)<sym> = t716;

    // 0x141b4e7a3: and r14d, edx
    *(bytes<0>*)<sym> = t717;

    // 0x141b4e7a6: sub eax, edi
    *(bytes<0>*)<sym> = t718;

    // 0x141b4e7a8: sub eax, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x141b4e7aa: and edx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x141b4e7ac: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = t721;
    *(uint8_t*)0x7fff001fed82 = t722;
    *(uint8_t*)0x7fff001fed81 = t723;
    *(uint32_t*)0x7fff001fed80 = v8143;

    // 0x141b4e7b2: shl eax, 0xf
    *(bytes<0>*)<sym> = t724;

    // 0x141b4e7b5: or eax, r15d
    *(bytes<0>*)<sym> = t725;

    // 0x141b4e7b8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t726;
    *(uint8_t*)0x7fff001fee22 = t727;
    *(uint8_t*)0x7fff001fee21 = t728;
    *(uint32_t*)0x7fff001fee20 = v8166;

    // 0x141b4e7c9: shr r15d, 0x1e
    *(bytes<0>*)<sym> = t729;

    // 0x141b4e7d1: cmp word ptr [rbp - 0x50], r12w
    *(bytes<0>*)<sym> = t730;

    // 0x141b4e7d9: add r11d, esi
    *(bytes<0>*)<sym> = t702;

    // 0x141b4e7dc: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t731;

    // 0x141b4e7ed: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e7fa: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4e816: test dword ptr [rbp - 0xa8], 0x7fff
    *(bytes<0>*)<sym> = t732;

    // 0x141b4e82b: cmp r14d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141b4e834: shr r10d, 0xe
    *(bytes<0>*)<sym> = t734;

    // 0x141b4e838: lea edx, [r15 + r15]
    *(bytes<0>*)<sym> = t735;

    // 0x141b4e83f: or ecx, edi
    *(bytes<0>*)<sym> = t736;

    // 0x141b4e841: neg ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141b4e843: test ecx, 0x7fff
    *(bytes<0>*)<sym> = t738;

    // 0x141b4e84f: cmp word ptr [rbp - 0xb0], r14w
    *(bytes<0>*)<sym> = t739;

    // 0x141b4e86a: and edx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x141b4e870: movzx eax, al
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x141b4e873: shl eax, 0x1e
    *(bytes<0>*)<sym> = t743;

    // 0x141b4e876: or edx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x141b4e878: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t745;
    *(uint8_t*)0x7fff001fee22 = t746;
    *(uint8_t*)0x7fff001fee21 = t747;
    *(uint32_t*)0x7fff001fee20 = v8483;

    // 0x141b4e8a4: cmp rcx, qword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x141b4e8f9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xd;
    *(uint8_t*)0x7fff001fed8e = 0xa2;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0xe1;
    *(uint8_t*)0x7fff001fed8b = 0x88;
    *(uint8_t*)0x7fff001fed8a = 0x59;
    *(uint8_t*)0x7fff001fed89 = 0x28;
    *(uint64_t*)0x7fff001fed88 = v8635;

    // 0x141b4e945: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x1b;
    *(uint8_t*)0x7fff001fed31 = 0x8;
    *(uint64_t*)0x7fff001fed30 = v8712;

    // 0x141b4e977: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x53;
    *(uint8_t*)0x7fff001fede6 = 0x5e;
    *(uint8_t*)0x7fff001fede5 = 0x1f;
    *(uint8_t*)0x7fff001fede4 = 0xed;
    *(uint8_t*)0x7fff001fede3 = 0x65;
    *(uint8_t*)0x7fff001fede2 = 0x95;
    *(uint8_t*)0x7fff001fede1 = 0x50;
    *(uint64_t*)0x7fff001fede0 = v8772;

    // 0x141b4ea55: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t748;
    *(uint8_t*)0x7fff001fecf6 = t749;
    *(uint8_t*)0x7fff001fecf5 = t750;
    *(uint8_t*)0x7fff001fecf4 = t751;
    *(uint8_t*)0x7fff001fecf3 = t752;
    *(uint8_t*)0x7fff001fecf2 = t753;
    *(uint8_t*)0x7fff001fecf1 = t754;
    *(uint64_t*)0x7fff001fecf0 = v9029;

    // 0x141b4eaab: cmp r8, rax
    *(bytes<0>*)<sym> = t755;

    // 0x141b4eab6: and eax, esi
    *(bytes<0>*)<sym> = t756;

    // 0x141b4eaf2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t757;
    *(uint8_t*)0x7fff001fedfe = t758;
    *(uint8_t*)0x7fff001fedfd = t759;
    *(uint8_t*)0x7fff001fedfc = t760;
    *(uint8_t*)0x7fff001fedfb = t761;
    *(uint8_t*)0x7fff001fedfa = t762;
    *(uint8_t*)0x7fff001fedf9 = t763;
    *(uint64_t*)0x7fff001fedf8 = v9208;

    // 0x141b4eb76: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t764;
    *(uint8_t*)0x7fff001fed06 = t765;
    *(uint8_t*)0x7fff001fed05 = t766;
    *(uint8_t*)0x7fff001fed04 = t767;
    *(uint8_t*)0x7fff001fed03 = t768;
    *(uint8_t*)0x7fff001fed02 = t769;
    *(uint8_t*)0x7fff001fed01 = t770;
    *(uint64_t*)0x7fff001fed00 = v9358;

    // 0x141b4ec00: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t771;
    *(uint8_t*)0x7fff001fecde = t772;
    *(uint8_t*)0x7fff001fecdd = t773;
    *(uint8_t*)0x7fff001fecdc = t774;
    *(uint8_t*)0x7fff001fecdb = t775;
    *(uint8_t*)0x7fff001fecda = t776;
    *(uint8_t*)0x7fff001fecd9 = t777;
    *(uint64_t*)0x7fff001fecd8 = v9507;

    // 0x141b4ec53: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t778;
    *(uint8_t*)0x7fff001fed76 = t779;
    *(uint8_t*)0x7fff001fed75 = t780;
    *(uint8_t*)0x7fff001fed74 = t781;
    *(uint8_t*)0x7fff001fed73 = t782;
    *(uint8_t*)0x7fff001fed72 = t783;
    *(uint8_t*)0x7fff001fed71 = t784;
    *(uint64_t*)0x7fff001fed70 = v9607;

    // 0x141b4ec67: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9230;

    // 0x141b4ec71: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9277;

    // 0x141b4ec78: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9662;

    // 0x141b4ec7f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t785;
    *(uint8_t*)0x7fff001fed7e = t786;
    *(uint8_t*)0x7fff001fed7d = t787;
    *(uint8_t*)0x7fff001fed7c = t788;
    *(uint8_t*)0x7fff001fed7b = t789;
    *(uint8_t*)0x7fff001fed7a = t790;
    *(uint8_t*)0x7fff001fed79 = t791;
    *(uint64_t*)0x7fff001fed78 = v9252;

    // 0x141b4ec95: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t792;
    *(uint8_t*)0x7fff001fece6 = t793;
    *(uint8_t*)0x7fff001fece5 = t794;
    *(uint8_t*)0x7fff001fece4 = t795;
    *(uint8_t*)0x7fff001fece3 = t789;
    *(uint8_t*)0x7fff001fece2 = t790;
    *(uint8_t*)0x7fff001fece1 = t791;
    *(uint64_t*)0x7fff001fece0 = v9719;

    // 0x141b4eca3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t796;
    *(uint8_t*)0x7fff001fecae = t797;
    *(uint8_t*)0x7fff001fecad = t798;
    *(uint8_t*)0x7fff001fecac = t799;
    *(uint8_t*)0x7fff001fecab = t800;
    *(uint8_t*)0x7fff001fecaa = t801;
    *(uint8_t*)0x7fff001feca9 = t802;
    *(uint64_t*)0x7fff001feca8 = v9741;

    // 0x141b4ed0c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x19;
    *(uint8_t*)0x7fff001fed96 = 0x1f;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x46;
    *(uint8_t*)0x7fff001fed92 = 0x25;
    *(uint8_t*)0x7fff001fed91 = 0x4b;
    *(uint64_t*)0x7fff001fed90 = v9833;

    // 0x141b4ed20: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9412;

    // 0x141b4ed52: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t803;
    *(uint8_t*)0x7fff001fecfe = t804;
    *(uint8_t*)0x7fff001fecfd = t805;
    *(uint8_t*)0x7fff001fecfc = t806;
    *(uint8_t*)0x7fff001fecfb = t807;
    *(uint8_t*)0x7fff001fecfa = t808;
    *(uint8_t*)0x7fff001fecf9 = t809;
    *(uint64_t*)0x7fff001fecf8 = v9945;

    // 0x141b4ed63: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9966;

    // 0x141b4ed7b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4edab: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v10022;

    // 0x141b4edd0: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t810;
    *(uint8_t*)0x7fff001fecce = t811;
    *(uint8_t*)0x7fff001feccd = t812;
    *(uint8_t*)0x7fff001feccc = t813;
    *(uint8_t*)0x7fff001feccb = t814;
    *(uint8_t*)0x7fff001fecca = t815;
    *(uint8_t*)0x7fff001fecc9 = t816;
    *(uint64_t*)0x7fff001fecc8 = v10117;

    // 0x141b4ee04: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10154;

    // 0x141b4ee24: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10200;

    // 0x141b4ee2e: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10213;

    // 0x141b4ee5a: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v10273;

    // 0x141b4ee6a: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10308;

    // 0x141b4ee81: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10346;

    // 0x141b4ee98: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10342;

    // 0x141b4eea3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10384;

    // 0x141b4eeae: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v10416;

    // 0x141b4eebc: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10452;

    // 0x141b4eedc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10495;

    // 0x141b4eee6: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10516;

    // 0x141b4eefa: mov edi, esi
    *(bytes<0>*)<sym> = t817;

    // 0x141b4ef0b: and r9d, esi
    *(bytes<0>*)<sym> = t818;

    // 0x141b4ef17: mov r9d, edi
    *(bytes<0>*)<sym> = t819;

    // 0x141b4ef1a: and r9d, 0x7fb5a859
    *(bytes<0>*)<sym> = t820;

    // 0x141b4ef21: add r9d, r9d
    *(bytes<0>*)<sym> = t821;

    // 0x141b4ef73: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10720;

    // 0x141b4ef7a: and qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = 0x0;

    // 0x141b4ef85: and qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = 0x0;

    // 0x141b4ef89: and qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = 0x0;

    // 0x141b4ef94: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10797;

    // 0x141b4ef9e: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = t822;
    *(uint8_t*)0x7fff001fec46 = t823;
    *(uint8_t*)0x7fff001fec45 = t824;
    *(uint8_t*)0x7fff001fec44 = t825;
    *(uint8_t*)0x7fff001fec43 = t826;
    *(uint8_t*)0x7fff001fec42 = t827;
    *(uint8_t*)0x7fff001fec41 = t828;
    *(uint64_t*)0x7fff001fec40 = v10815;

    // 0x141b4efae: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t829;
    *(uint8_t*)0x7fff001fec3e = t830;
    *(uint8_t*)0x7fff001fec3d = t831;
    *(uint8_t*)0x7fff001fec3c = t832;
    *(uint8_t*)0x7fff001fec3b = t833;
    *(uint8_t*)0x7fff001fec3a = t834;
    *(uint8_t*)0x7fff001fec39 = t835;
    *(uint64_t*)0x7fff001fec38 = v10847;

    // 0x141b4efb8: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t836;
    *(uint8_t*)0x7fff001fec36 = t837;
    *(uint8_t*)0x7fff001fec35 = t838;
    *(uint8_t*)0x7fff001fec34 = t839;
    *(uint8_t*)0x7fff001fec33 = t840;
    *(uint8_t*)0x7fff001fec32 = t841;
    *(uint8_t*)0x7fff001fec31 = t842;
    *(uint64_t*)0x7fff001fec30 = v10865;

    // 0x141b4efbf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10708;

    // 0x141b4efce: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10902;

    // 0x141b4efd5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10917;

    // 0x141b4efdc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10936;

    // 0x141b4eff0: cmp rdx, r8
    *(bytes<0>*)<sym> = v10962;

    // 0x141b4f013: cmp rcx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v10989;

    // 0x141b4f02c: mov dword ptr [r12 + rsi], r13d
    *(uint8_t*)0x7fff001fed3b = t745;
    *(uint8_t*)0x7fff001fed3a = t746;
    *(uint8_t*)0x7fff001fed39 = t747;
    *(uint8_t*)0x7fff001fed38 = t843;
    *(uint32_t*)0x7fff001fed38 = v8483;

    // 0x141b4f030: cmp rcx, rdx
    *(bytes<0>*)<sym> = v10989;

    // 0x141b4f036: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11028;

    // 0x141b4f03c: cmp qword ptr [rbp - 0xc8], r15
    *(bytes<0>*)<sym> = v4597;

    // 0x141b4f046: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11062;

    // 0x141b4f04f: cmp qword ptr [rbp - 0x210], r8
    *(bytes<0>*)<sym> = v10308;

    // 0x141b4f059: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141b4f06a: cmp rcx, r9
    *(bytes<0>*)<sym> = v11118;

    // 0x141b4f070: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141b4f077: cmp rcx, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = v11118;

    // 0x141b4f081: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141b4f09c: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11173;

    // 0x141b4f0a8: cmp qword ptr [rbp - 0xd0], r8
    *(bytes<0>*)<sym> = v5200;

    // 0x141b4f0b2: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141b4f0bc: cmp qword ptr [rbp - 0x80], rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4f0c3: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141b4f0d1: cmp r13, r8
    *(bytes<0>*)<sym> = v11267;

    // 0x141b4f0d9: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141b4f0e5: cmp r14, r9
    *(bytes<0>*)<sym> = t844;

    // 0x141b4f0ed: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4f0f6: cmp qword ptr [rbp - 0x1f8], r9
    *(bytes<0>*)<sym> = t845;

    // 0x141b4f108: cmp r9, rdi
    *(bytes<0>*)<sym> = t846;

    // 0x141b4f10b: adc r8d, edx
    *(bytes<0>*)<sym> = t847;

    // 0x141b4f110: cmp r10, r13
    *(bytes<0>*)<sym> = v10833;

    // 0x141b4f11d: cmp r9, rax
    *(bytes<0>*)<sym> = t848;

    // 0x141b4f120: adc edx, ecx
    *(bytes<0>*)<sym> = t849;

    // 0x141b4f122: sub edx, r8d
    *(bytes<0>*)<sym> = t850;

    // 0x141b4f19b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t851;
    *(uint8_t*)0x7fff001fed5e = t852;
    *(uint8_t*)0x7fff001fed5d = t853;
    *(uint8_t*)0x7fff001fed5c = t854;
    *(uint8_t*)0x7fff001fed5b = t855;
    *(uint8_t*)0x7fff001fed5a = t856;
    *(uint8_t*)0x7fff001fed59 = t857;
    *(uint64_t*)0x7fff001fed58 = v11532;

    // 0x141b4f1e1: imul r15d, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x141b4f229: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t859;
    *(uint8_t*)0x7fff001fedc6 = t860;
    *(uint8_t*)0x7fff001fedc5 = t861;
    *(uint8_t*)0x7fff001fedc4 = t862;
    *(uint8_t*)0x7fff001fedc3 = t863;
    *(uint8_t*)0x7fff001fedc2 = t864;
    *(uint8_t*)0x7fff001fedc1 = t865;
    *(uint64_t*)0x7fff001fedc0 = v11606;

    // 0x141b4f249: and r11d, eax
    *(bytes<0>*)<sym> = t866;

    // 0x141b4f24f: mov eax, ebx
    *(bytes<0>*)<sym> = t867;

    // 0x141b4f251: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t868;
    *(uint8_t*)0x7fff001fedd6 = t869;
    *(uint8_t*)0x7fff001fedd5 = t870;
    *(uint8_t*)0x7fff001fedd4 = t871;
    *(uint8_t*)0x7fff001fedd3 = t872;
    *(uint8_t*)0x7fff001fedd2 = t873;
    *(uint8_t*)0x7fff001fedd1 = t874;
    *(uint64_t*)0x7fff001fedd0 = v11778;

    // 0x141b4f262: mov r11d, eax
    *(bytes<0>*)<sym> = t875;

    // 0x141b4f265: and r11d, ebx
    *(bytes<0>*)<sym> = t876;

    // 0x141b4f28b: add qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11854;

    // 0x141b4f2b2: cmp r14, r10
    *(bytes<0>*)<sym> = t877;

    // 0x141b4f2cd: cmp rax, r10
    *(bytes<0>*)<sym> = t878;

    // 0x141b4f2d3: cmp r9, r14
    *(bytes<0>*)<sym> = t879;

    // 0x141b4f2d6: adc esi, 0
    *(bytes<0>*)<sym> = t880;

    // 0x141b4f2dc: cmp r15, r8
    *(bytes<0>*)<sym> = t881;

    // 0x141b4f2df: adc esi, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x141b4f2e1: add ebx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t883;

    // 0x141b4f2fc: cmp r9, rdi
    *(bytes<0>*)<sym> = v11877;

    // 0x141b4f2ff: adc ebx, 0
    *(bytes<0>*)<sym> = t884;

    // 0x141b4f305: cmp r15, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t885;

    // 0x141b4f31b: adc ebx, r11d
    *(bytes<0>*)<sym> = t886;

    // 0x141b4f31e: sub ebx, esi
    *(bytes<0>*)<sym> = t887;

    // 0x141b4f3b2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12303;

    // 0x141b4f3cb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t888;
    *(uint8_t*)0x7fff001fed46 = t889;
    *(uint8_t*)0x7fff001fed45 = t890;
    *(uint8_t*)0x7fff001fed44 = t891;
    *(uint8_t*)0x7fff001fed43 = t892;
    *(uint8_t*)0x7fff001fed42 = t893;
    *(uint8_t*)0x7fff001fed41 = t894;
    *(uint64_t*)0x7fff001fed40 = v12336;

    // 0x141b4f439: mov edi, esi
    *(bytes<0>*)<sym> = t895;

    // 0x141b4f460: and r10d, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x141b4f485: cmp rbx, r8
    *(bytes<0>*)<sym> = t897;

    // 0x141b4f491: cmp rdi, r11
    *(bytes<0>*)<sym> = t898;

    // 0x141b4f497: cmp r11, r15
    *(bytes<0>*)<sym> = t899;

    // 0x141b4f49a: adc r10d, esi
    *(bytes<0>*)<sym> = t900;

    // 0x141b4f49d: cmp r8, r9
    *(bytes<0>*)<sym> = t901;

    // 0x141b4f4ae: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t902;
    *(uint8_t*)0x7fff001fee46 = t903;
    *(uint8_t*)0x7fff001fee45 = t904;
    *(uint8_t*)0x7fff001fee44 = t905;
    *(uint8_t*)0x7fff001fee43 = t906;
    *(uint8_t*)0x7fff001fee42 = t907;
    *(uint8_t*)0x7fff001fee41 = t908;
    *(uint64_t*)0x7fff001fee40 = v12606;

    // 0x141b4f4b8: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t909;
    *(uint8_t*)0x7fff001fee4e = t910;
    *(uint8_t*)0x7fff001fee4d = t911;
    *(uint8_t*)0x7fff001fee4c = t912;
    *(uint8_t*)0x7fff001fee4b = t913;
    *(uint8_t*)0x7fff001fee4a = t914;
    *(uint8_t*)0x7fff001fee49 = t915;
    *(uint64_t*)0x7fff001fee48 = v12619;

    // 0x141b4f4c3: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t916;
    *(uint8_t*)0x7fff001fee76 = t917;
    *(uint8_t*)0x7fff001fee75 = t918;
    *(uint8_t*)0x7fff001fee74 = t919;
    *(uint8_t*)0x7fff001fee73 = t920;
    *(uint8_t*)0x7fff001fee72 = t921;
    *(uint8_t*)0x7fff001fee71 = t922;
    *(uint64_t*)0x7fff001fee70 = v12632;

    // 0x141b4f4ce: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t923;
    *(uint8_t*)0x7fff001feece = t924;
    *(uint8_t*)0x7fff001feecd = t925;
    *(uint8_t*)0x7fff001feecc = t926;
    *(uint8_t*)0x7fff001feecb = t927;
    *(uint8_t*)0x7fff001feeca = t928;
    *(uint8_t*)0x7fff001feec9 = t929;
    *(uint64_t*)0x7fff001feec8 = v12645;

    // 0x141b4f4dc: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t930;
    *(uint8_t*)0x7fff001fef2e = t931;
    *(uint8_t*)0x7fff001fef2d = t932;
    *(uint8_t*)0x7fff001fef2c = t933;
    *(uint8_t*)0x7fff001fef2b = t934;
    *(uint8_t*)0x7fff001fef2a = t935;
    *(uint8_t*)0x7fff001fef29 = t936;
    *(uint64_t*)0x7fff001fef28 = v12658;

    // 0x141b4f4e7: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12671;

    // 0x141b4f4f5: mov qword ptr [r15 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t937;
    *(uint8_t*)0x7fff001fef3e = t938;
    *(uint8_t*)0x7fff001fef3d = t939;
    *(uint8_t*)0x7fff001fef3c = t940;
    *(uint8_t*)0x7fff001fef3b = t941;
    *(uint8_t*)0x7fff001fef3a = t942;
    *(uint8_t*)0x7fff001fef39 = t943;
    *(uint64_t*)0x7fff001fef38 = v12684;

    // 0x141b4f4fc: sbb r10d, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x141b4f52f: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12766;

    // 0x141b4f64c: mov qword ptr [r15 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13047;

    // 0x141b4f66f: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t945;
    *(uint8_t*)0x7fff001fef9e = t946;
    *(uint8_t*)0x7fff001fef9d = t947;
    *(uint8_t*)0x7fff001fef9c = t948;
    *(uint8_t*)0x7fff001fef9b = t949;
    *(uint8_t*)0x7fff001fef9a = t950;
    *(uint8_t*)0x7fff001fef99 = t951;
    *(uint64_t*)0x7fff001fef98 = v13082;

    // 0x141b4f71c: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t952;
    *(uint8_t*)0x7fff001fefb6 = t953;
    *(uint8_t*)0x7fff001fefb5 = t954;
    *(uint8_t*)0x7fff001fefb4 = t955;
    *(uint8_t*)0x7fff001fefb3 = t956;
    *(uint8_t*)0x7fff001fefb2 = t957;
    *(uint8_t*)0x7fff001fefb1 = t958;
    *(uint64_t*)0x7fff001fefb0 = v13301;

    // 0x141b4f788: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t959;
    *(uint8_t*)0x7fff001fedfe = t960;
    *(uint8_t*)0x7fff001fedfd = t961;
    *(uint8_t*)0x7fff001fedfc = t962;
    *(uint8_t*)0x7fff001fedfb = t963;
    *(uint8_t*)0x7fff001fedfa = t964;
    *(uint8_t*)0x7fff001fedf9 = t965;
    *(uint64_t*)0x7fff001fedf8 = v13394;

    // 0x141b4f809: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x27;
    *(uint8_t*)0x7fff001fefde = 0xf6;
    *(uint8_t*)0x7fff001fefdd = 0x16;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0xa4;
    *(uint8_t*)0x7fff001fefda = 0x99;
    *(uint8_t*)0x7fff001fefd9 = 0x59;
    *(uint64_t*)0x7fff001fefd8 = v13579;

    // 0x141b4f888: mov qword ptr [r15 + 0x1a0], r11
    *(uint8_t*)0x7fff001fefe7 = t966;
    *(uint8_t*)0x7fff001fefe6 = t967;
    *(uint8_t*)0x7fff001fefe5 = t968;
    *(uint8_t*)0x7fff001fefe4 = t969;
    *(uint8_t*)0x7fff001fefe3 = t970;
    *(uint8_t*)0x7fff001fefe2 = t971;
    *(uint8_t*)0x7fff001fefe1 = t972;
    *(uint64_t*)0x7fff001fefe0 = v13707;

    // 0x141b4f8b1: mov qword ptr [r15 + 0x1a8], r10
    *(uint64_t*)0x7fff001fefe8 = v13742;

    // 0x141b4f8e7: mov qword ptr [r15 + 0x1b0], rdi
    *(uint8_t*)0x7fff001feff7 = t973;
    *(uint8_t*)0x7fff001feff6 = t974;
    *(uint8_t*)0x7fff001feff5 = t975;
    *(uint8_t*)0x7fff001feff4 = t976;
    *(uint8_t*)0x7fff001feff3 = t977;
    *(uint8_t*)0x7fff001feff2 = t978;
    *(uint8_t*)0x7fff001feff1 = t979;
    *(uint64_t*)0x7fff001feff0 = v13807;

    // 0x140431970: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x140431975;

    // 0x14043197d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x140431981;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t980;
    *(uint8_t*)0x7fff001feff6 = t981;
    *(uint8_t*)0x7fff001feff5 = t982;
    *(uint8_t*)0x7fff001feff4 = t983;
    *(uint8_t*)0x7fff001feff3 = t984;
    *(uint8_t*)0x7fff001feff2 = t985;
    *(uint8_t*)0x7fff001feff1 = t986;
    *(uint64_t*)0x7fff001feff0 = v14034;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t987;
    *(uint8_t*)0x7fff001fefee = t988;
    *(uint8_t*)0x7fff001fefed = t989;
    *(uint8_t*)0x7fff001fefec = t990;
    *(uint8_t*)0x7fff001fefeb = t991;
    *(uint8_t*)0x7fff001fefea = t992;
    *(uint8_t*)0x7fff001fefe9 = t993;
    *(uint64_t*)0x7fff001fefe8 = v14066;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t994;
    *(uint8_t*)0x7fff001fefe6 = t995;
    *(uint8_t*)0x7fff001fefe5 = t996;
    *(uint8_t*)0x7fff001fefe4 = t997;
    *(uint8_t*)0x7fff001fefe3 = t998;
    *(uint8_t*)0x7fff001fefe2 = t999;
    *(uint8_t*)0x7fff001fefe1 = t1000;
    *(uint64_t*)0x7fff001fefe0 = v14064;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x86857f0c81ce4c18: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1001;
    *(uint8_t*)0x8eac54c243e8f1a = t1001;

    // 0x86857f0c81ce4c1a: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1002;
    *(uint8_t*)0x8eac54c243e8f1a = t1002;

    // 0x86857f0c81ce4c1c: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1003;
    *(uint8_t*)0x8eac54c243e8f1a = t1003;

    // 0x86857f0c81ce4c1e: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1004;
    *(uint8_t*)0x8eac54c243e8f1a = t1004;

    // 0x86857f0c81ce4c20: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1005;
    *(uint8_t*)0x8eac54c243e8f1a = t1005;

    // 0x86857f0c81ce4c22: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1006;
    *(uint8_t*)0x8eac54c243e8f1a = t1006;

    // 0x86857f0c81ce4c24: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1007;
    *(uint8_t*)0x8eac54c243e8f1a = t1007;

    // 0x86857f0c81ce4c26: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1008;
    *(uint8_t*)0x8eac54c243e8f1a = t1008;

    // 0x86857f0c81ce4c28: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1009;
    *(uint8_t*)0x8eac54c243e8f1a = t1009;

    // 0x86857f0c81ce4c2a: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1010;
    *(uint8_t*)0x8eac54c243e8f1a = t1010;

    // 0x86857f0c81ce4c2c: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1011;
    *(uint8_t*)0x8eac54c243e8f1a = t1011;

    // 0x86857f0c81ce4c2e: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1012;
    *(uint8_t*)0x8eac54c243e8f1a = t1012;

    // 0x86857f0c81ce4c30: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1013;
    *(uint8_t*)0x8eac54c243e8f1a = t1013;

    // 0x86857f0c81ce4c32: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1014;
    *(uint8_t*)0x8eac54c243e8f1a = t1014;

    // 0x86857f0c81ce4c34: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1015;
    *(uint8_t*)0x8eac54c243e8f1a = t1015;

    // 0x86857f0c81ce4c36: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1016;
    *(uint8_t*)0x8eac54c243e8f1a = t1016;

    // 0x86857f0c81ce4c38: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1017;
    *(uint8_t*)0x8eac54c243e8f1a = t1017;

    // 0x86857f0c81ce4c3a: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1018;
    *(uint8_t*)0x8eac54c243e8f1a = t1018;

    // 0x86857f0c81ce4c3c: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1019;
    *(uint8_t*)0x8eac54c243e8f1a = t1019;

    // 0x86857f0c81ce4c3e: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1020;
    *(uint8_t*)0x8eac54c243e8f1a = t1020;

    // 0x86857f0c81ce4c40: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1021;
    *(uint8_t*)0x8eac54c243e8f1a = t1021;

    // 0x86857f0c81ce4c42: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1022;
    *(uint8_t*)0x8eac54c243e8f1a = t1022;

    // 0x86857f0c81ce4c44: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1023;
    *(uint8_t*)0x8eac54c243e8f1a = t1023;

    // 0x86857f0c81ce4c46: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1024;
    *(uint8_t*)0x8eac54c243e8f1a = t1024;

    // 0x86857f0c81ce4c48: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1025;
    *(uint8_t*)0x8eac54c243e8f1a = t1025;

    // 0x86857f0c81ce4c4a: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1026;
    *(uint8_t*)0x8eac54c243e8f1a = t1026;

    // 0x86857f0c81ce4c4c: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1027;
    *(uint8_t*)0x8eac54c243e8f1a = t1027;

    // 0x86857f0c81ce4c4e: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1028;
    *(uint8_t*)0x8eac54c243e8f1a = t1028;

    // 0x86857f0c81ce4c50: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1029;
    *(uint8_t*)0x8eac54c243e8f1a = t1029;

    // 0x86857f0c81ce4c52: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1030;
    *(uint8_t*)0x8eac54c243e8f1a = t1030;

    // 0x86857f0c81ce4c54: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1031;
    *(uint8_t*)0x8eac54c243e8f1a = t1031;

    // 0x86857f0c81ce4c56: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1032;
    *(uint8_t*)0x8eac54c243e8f1a = t1032;

    // 0x86857f0c81ce4c58: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1033;
    *(uint8_t*)0x8eac54c243e8f1a = t1033;

    // 0x86857f0c81ce4c5a: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1034;
    *(uint8_t*)0x8eac54c243e8f1a = t1034;

    // 0x86857f0c81ce4c5c: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1035;
    *(uint8_t*)0x8eac54c243e8f1a = t1035;

    // 0x86857f0c81ce4c5e: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1036;
    *(uint8_t*)0x8eac54c243e8f1a = t1036;

    // 0x86857f0c81ce4c60: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1037;
    *(uint8_t*)0x8eac54c243e8f1a = t1037;

    // 0x86857f0c81ce4c62: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1038;
    *(uint8_t*)0x8eac54c243e8f1a = t1038;

    // 0x86857f0c81ce4c64: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1039;
    *(uint8_t*)0x8eac54c243e8f1a = t1039;

    // 0x86857f0c81ce4c66: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1040;
    *(uint8_t*)0x8eac54c243e8f1a = t1040;

    // 0x86857f0c81ce4c68: add byte ptr [rax], al
    *(uint8_t*)0x8eac54c243e8f1a = t1041;
    *(uint8_t*)0x8eac54c243e8f1a = t1041;
```
