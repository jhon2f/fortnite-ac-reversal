# Devirtualized pseudocode — chain bdll_1803ee83e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee83e` |
| seed | `0x8491f0ebabb118f4` |
| insns_emulated | `4000` |
| expected_insns | `699` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x123c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1467 |
| raw mem_writes | 6766 |
| stmts after lifting | 3645 |
| constant-only writes before fold | 1729 |
| constant-only writes after fold  | 1729 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1275 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x123e
```

## CSE common sub-expressions

```
    t1 = (v2971 ^ v2969)
    t2 = (v2973 * v2969)
    t3 = (v2984 >> 0x3c)
    t4 = (v2993 >> 0x20)
    t5 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
    t6 = (v3002 ^ v2980)
    t7 = (v3021 * v2969)
    t8 = (v3034 ^ v3032)
    t9 = (v3036 * v3032)
   t10 = (v3047 >> 0x3c)
   t11 = (v3056 >> 0x20)
   t12 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t13 = (v3065 ^ v3043)
   t14 = (v3072 * v3032)
   t15 = (v3028 ^ v3079)
   t16 = (v3092 ^ v3090)
   t17 = (v3094 * v3090)
   t18 = (v3105 >> 0x3c)
   t19 = (v3114 >> 0x20)
   t20 = (v3116 >> (zext<64>(extract<7:0>(v3107)) & 0x3f))
   t21 = (v3130 + v3083)
   t22 = (v3123 ^ v3101)
   t23 = (v3140 * v3090)
   t24 = (v3147 ^ v3079)
   t25 = (v3160 ^ v3158)
   t26 = (v3173 * v3158)
   t27 = (v3184 >> 0x3c)
   t28 = (v3193 >> 0x20)
   t29 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t30 = (v3209 ^ v3151)
   t31 = (v3202 ^ v3180)
   t32 = (v3218 * v3158)
   t33 = (v3225 ^ v3079)
   t34 = (v3236 ^ v3229)
   t35 = (v3238 | v3211)
   t36 = concat(0x0, ((v3272 == 1) ? 0x1 : 0x0))
   t37 = (v3278 ^ v3276)
   t38 = (v3280 * v3276)
   t39 = (v3291 >> 0x3c)
   t40 = (v3300 >> 0x20)
   t41 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
   t42 = (v3309 ^ v3287)
   t43 = (v3316 * v3276)
   t44 = (v3323 ^ v3079)
   t45 = concat(0x0, ((v3342 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3348)
   t47 = (v3349 * v3132)
   t48 = (v3371 + v3356)
   t49 = (v3749 ^ v3747)
   t50 = (v3751 * v3747)
   t51 = (v3762 >> 0x3c)
   t52 = (v3771 >> 0x20)
   t53 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t54 = (v3780 ^ v3758)
   t55 = (v3796 ^ v3794)
   t56 = (v3798 * v3794)
   t57 = (v3809 >> 0x3c)
   t58 = (v3818 >> 0x20)
   t59 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t60 = (v3787 * v3747)
   t61 = (v3827 ^ v3805)
   t62 = (v3838 * v3794)
   t63 = (v3834 ^ v3845)
   t64 = (v3858 ^ v3856)
   t65 = (v3860 * v3856)
   t66 = (v3871 >> 0x3c)
   t67 = (v3880 >> 0x20)
   t68 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
   t69 = (v3896 ^ v3849)
   t70 = (v3889 ^ v3867)
   t71 = (v3905 * v3856)
   t72 = (v3912 ^ v3845)
   t73 = (v3923 ^ v3916)
   t74 = (v3925 | v3898)
   t75 = concat(0x0, ((v3957 == 1) ? 0x1 : 0x0))
   t76 = (v3963 ^ v3961)
   t77 = (v3965 * v3961)
   t78 = (v3976 >> 0x3c)
   t79 = (v3985 >> 0x20)
   t80 = (v3987 >> (zext<64>(extract<7:0>(v3978)) & 0x3f))
   t81 = (v3994 ^ v3972)
   t82 = (v4001 * v3961)
   t83 = (v4008 ^ v3845)
   t84 = concat(0x0, ((v4041 == 1) ? 0x1 : 0x0))
   t85 = (v4051 ^ v4049)
   t86 = (v4055 * v4049)
   t87 = (v4066 >> 0x3c)
   t88 = (v4075 >> 0x20)
   t89 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t90 = (v4084 ^ v4062)
   t91 = (v4113 * v4049)
   t92 = (v4126 ^ v4124)
   t93 = (v4128 * v4124)
   t94 = (v4139 >> 0x3c)
   t95 = (v4148 >> 0x20)
   t96 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t97 = (v4157 ^ v4135)
   t98 = (v4164 * v4124)
   t99 = (v4120 ^ v4171)
  t100 = (v4184 ^ v4182)
  t101 = (v4197 * v4182)
  t102 = (v4208 >> 0x3c)
  t103 = (v4217 >> 0x20)
  t104 = (v4219 >> (zext<64>(extract<7:0>(v4210)) & 0x3f))
  t105 = (v4233 ^ v4175)
  t106 = (v4226 ^ v4204)
  t107 = (v4242 * v4182)
  t108 = (v4249 ^ v4171)
  t109 = (v4260 ^ v4253)
  t110 = (v4262 | v4235)
  t111 = (v4278 ^ v4276)
  t112 = (v4280 * v4276)
  t113 = (v4291 >> 0x3c)
  t114 = (v4300 >> 0x20)
  t115 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
  t116 = (v4309 ^ v4287)
  t117 = (v4316 * v4276)
  t118 = (v4323 ^ v4171)
  t119 = (v4334 ^ v4327)
  t120 = (v4336 | v4269)
  t121 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v4658)
  t123 = (v4755 - v4757)
  t124 = (v4757 + v4767)
  t125 = (v4746 - v4771)
  t126 = (v3745 ^ v4781)
  t127 = (v4783 * v4781)
  t128 = (v4794 >> 0x3c)
  t129 = (v4803 >> 0x20)
  t130 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
  t131 = (v4819 + v4773)
  t132 = (v4812 ^ v4790)
  t133 = (v4829 * v4781)
  t134 = (v4836 ^ v3845)
  t135 = (v4859 - v4851)
  t136 = (v4840 - v4851)
  t137 = (v4889 + v4881)
  t138 = (v4682 ^ v4913)
  t139 = (v4915 * v4913)
  t140 = (v4926 >> 0x3c)
  t141 = (v4935 >> 0x20)
  t142 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
  t143 = (v4951 - v4905)
  t144 = (v4944 ^ v4922)
  t145 = (v4961 * v4913)
  t146 = (v4968 ^ v4171)
  t147 = (v4972 - v3356)
  t148 = (v4995 - v4987)
  t149 = (v5035 + v5027)
  t150 = (v4987 + v3373)
  t151 = (v5069 + v5061)
  t152 = (v5104 * v5106)
  t153 = (v5112 * v5106)
  t154 = (v5138 + v5108)
  t155 = (v5108 - v5142)
  t156 = (v5114 + v5142)
  t157 = (v5176 * v5178)
  t158 = (v5180 + v5146)
  t159 = (v5146 + v5178)
  t160 = -(v5284)
  t161 = (v5296 + v5284)
  t162 = (v5329 - v5300)
  t163 = (v5321 + v5331)
  t164 = (v5351 - v5300)
  t165 = (v5418 * v5420)
  t166 = (v5426 * v5420)
  t167 = (v5428 - v5450)
  t168 = (v5454 + v5178)
  t169 = zext<?>(v5472)
  t170 = zext<?>(v5475)
  t171 = zext<?>(v5483)
  t172 = zext<?>(v5492)
  t173 = zext<?>(v5495)
  t174 = zext<?>(v5503)
  t175 = zext<?>(v5506)
  t176 = zext<?>(v5514)
  t177 = concat(0x0, (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5539)
  t179 = zext<?>(v5548)
  t180 = zext<?>(v5556)
  t181 = (v5564 * v5557)
  t182 = (v5454 + v5557)
  t183 = (v5566 + v5454)
  t184 = (v5450 + v5422)
  t185 = -(v5683)
  t186 = (v5697 - v5683)
  t187 = (v5699 - v5693)
  t188 = (v5683 + v5719)
  t189 = -(v5719)
  t190 = (v5823 * v5825)
  t191 = (v5905 + v4979)
  t192 = (v5915 + v3373)
  t193 = (v6104 + v5085)
  t194 = zext<?>(v6231)
  t195 = (v6234 * v6232)
  t196 = zext<?>(v6240)
  t197 = (v6160 + v6152)
  t198 = concat(extract<63:8>(v6461), 0x1)
  t199 = (v7237 ^ v7235)
  t200 = (v7239 * v7235)
  t201 = (v7250 >> 0x3c)
  t202 = (v7259 >> 0x20)
  t203 = (v7261 >> (zext<64>(extract<7:0>(v7252)) & 0x3f))
  t204 = (v7268 ^ v7246)
  t205 = (v7275 * v7235)
  t206 = (v7288 ^ v7286)
  t207 = (v7292 * v7286)
  t208 = (v7303 >> 0x3c)
  t209 = (v7312 >> 0x20)
  t210 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
  t211 = (v7321 ^ v7299)
  t212 = (v7328 * v7286)
  t213 = (v7335 ^ v7282)
  t214 = (v7346 ^ v7339)
  t215 = (v7357 ^ v7355)
  t216 = (v7370 * v7355)
  t217 = (v7381 >> 0x3c)
  t218 = (v7390 >> 0x20)
  t219 = (v7392 >> (zext<64>(extract<7:0>(v7383)) & 0x3f))
  t220 = (v7399 ^ v7377)
  t221 = (v7406 * v7355)
  t222 = (v7413 ^ v7282)
  t223 = (v7424 ^ v7417)
  t224 = (v7426 | v7348)
  t225 = concat(0x0, ((v7445 == 1) ? 0x1 : 0x0))
  t226 = (v7451 ^ v7449)
  t227 = (v7453 * v7449)
  t228 = (v7464 >> 0x3c)
  t229 = (v7473 >> 0x20)
  t230 = (v7475 >> (zext<64>(extract<7:0>(v7466)) & 0x3f))
  t231 = (v7482 ^ v7460)
  t232 = (v7489 * v7449)
  t233 = (v7496 ^ v7282)
  t234 = concat(0x0, ((v7522 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7570)
  t236 = (v7913 * v7571)
  t237 = (v7915 + v6448)
  t238 = extract<127:64>(v6240)
  t239 = (v8178 ^ v8176)
  t240 = (v8180 * v8176)
  t241 = (v8191 >> 0x3c)
  t242 = (v8200 >> 0x20)
  t243 = (v8202 >> (zext<64>(extract<7:0>(v8193)) & 0x3f))
  t244 = (v8209 ^ v8187)
  t245 = (v8216 * v8176)
  t246 = (v8223 ^ v7282)
  t247 = (v8234 + v8227)
  t248 = (v8246 ^ v8244)
  t249 = (v8248 * v8244)
  t250 = (v8259 >> 0x3c)
  t251 = (v8268 >> 0x20)
  t252 = (v8270 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t253 = (v8286 ^ v8284)
  t254 = (v8288 * v8284)
  t255 = (v8299 >> 0x3c)
  t256 = (v8308 >> 0x20)
  t257 = (v8310 >> (zext<64>(extract<7:0>(v8301)) & 0x3f))
  t258 = (v8277 ^ v8255)
  t259 = (v8324 * v8244)
  t260 = (v8317 ^ v8295)
  t261 = (v8335 * v8284)
  t262 = (v8342 ^ v8331)
  t263 = (v8353 ^ v8346)
  t264 = (v8364 ^ v8362)
  t265 = (v8366 * v8362)
  t266 = (v8377 >> 0x3c)
  t267 = (v8386 >> 0x20)
  t268 = (v8388 >> (zext<64>(extract<7:0>(v8379)) & 0x3f))
  t269 = (v8395 ^ v8373)
  t270 = (v8402 * v8362)
  t271 = (v8409 ^ v8331)
  t272 = (v8420 ^ v8413)
  t273 = (v8440 * v8442)
  t274 = (v8461 * v8442)
  t275 = (v8474 * v8472)
  t276 = (v8468 + v8476)
  t277 = (v8120 + v8491)
  t278 = (v8236 * v7571)
  t279 = (v8576 - v8546)
  t280 = (v8422 | v8355)
  t281 = concat(extract<63:8>(v8444), ((v8595 == 1) ? 0x1 : 0x0))
  t282 = (v8614 ^ v8599)
  t283 = (v8616 * v8599)
  t284 = (v8627 >> 0x3c)
  t285 = (v8636 >> 0x20)
  t286 = (v8638 >> (zext<64>(extract<7:0>(v8629)) & 0x3f))
  t287 = (v8645 ^ v8623)
  t288 = (v8652 * v8599)
  t289 = concat(0x0, (0x1 & ((v8595 == 1) ? 0x1 : 0x0)))
  t290 = (v8659 ^ v8331)
  t291 = concat(0x0, ((v8685 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v8692)
  t293 = zext<?>(v8695)
  t294 = (v8601 ^ v8716)
  t295 = (v8718 * v8716)
  t296 = (v8729 >> 0x3c)
  t297 = (v8738 >> 0x20)
  t298 = (v8740 >> (zext<64>(extract<7:0>(v8731)) & 0x3f))
  t299 = (v8747 ^ v8725)
  t300 = (v8754 * v8716)
  t301 = (v8761 ^ v8331)
  t302 = (v8586 + v8546)
  t303 = (v8765 - v8772)
  t304 = (v8788 + v8780)
  t305 = (v8790 * v8703)
  t306 = (v8798 + v8772)
  t307 = (v8814 ^ v8810)
  t308 = (v8816 * v8810)
  t309 = (v8827 >> 0x3c)
  t310 = (v8836 >> 0x20)
  t311 = (v8838 >> (zext<64>(extract<7:0>(v8829)) & 0x3f))
  t312 = (v8854 ^ v8852)
  t313 = (v8856 * v8852)
  t314 = (v8867 >> 0x3c)
  t315 = (v8876 >> 0x20)
  t316 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t317 = (v8845 ^ v8823)
  t318 = (v8892 * v8810)
  t319 = (v8885 ^ v8863)
  t320 = (v8903 * v8852)
  t321 = (v8899 ^ v8910)
  t322 = (v8921 ^ v8914)
  t323 = (v8932 ^ v8930)
  t324 = (v8934 * v8930)
  t325 = (v8945 >> 0x3c)
  t326 = (v8954 >> 0x20)
  t327 = (v8956 >> (zext<64>(extract<7:0>(v8947)) & 0x3f))
  t328 = (v8963 ^ v8941)
  t329 = (v8970 * v8930)
  t330 = (v8977 ^ v8910)
  t331 = (v8988 ^ v8981)
  t332 = concat(extract<63:8>(v8703), 0x1)
  t333 = (v9008 - v8802)
  t334 = (v8990 | v8923)
  t335 = concat(0x0, ((v9040 == 1) ? 0x1 : 0x0))
  t336 = (v9046 ^ v9044)
  t337 = (v9048 * v9044)
  t338 = (v9059 >> 0x3c)
  t339 = (v9068 >> 0x20)
  t340 = (v9070 >> (zext<64>(extract<7:0>(v9061)) & 0x3f))
  t341 = (v9077 ^ v9055)
  t342 = (v9084 * v9044)
  t343 = concat(0x0, (((v9040 == 1) ? 0x1 : 0x0) & 0x1))
  t344 = (v9091 ^ v8910)
  t345 = concat(0x0, ((v9117 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v9124)
  t347 = zext<?>(v9127)
  t348 = (v8812 ^ v9135)
  t349 = (v9137 * v9135)
  t350 = (v9148 >> 0x3c)
  t351 = (v9157 >> 0x20)
  t352 = (v9159 >> (zext<64>(extract<7:0>(v9150)) & 0x3f))
  t353 = (v9166 ^ v9144)
  t354 = (v9173 * v9135)
  t355 = (v9180 ^ v8910)
  t356 = (v9184 - v8802)
  t357 = (v9191 - v9031)
  t358 = (v9247 + v9199)
  t359 = (v9249 * v9128)
  t360 = (v9031 + v9275)
  t361 = (v9279 + v8802)
  t362 = (v9268 - v8802)
  t363 = (v9289 - v9031)
  t364 = (v9297 - v9275)
  t365 = (v9324 - v9281)
  t366 = (v9350 + v9342)
  t367 = (v9281 + v7938)
  t368 = (v9376 + v9368)
  t369 = (v9424 - v9422)
  t370 = (v9426 - v9413)
  t371 = (v9444 + v9442)
  t372 = (v9494 * v9446)
  t373 = (v9505 + v9517)
  t374 = (v9649 * v9651)
  t375 = (v9659 * v9651)
  t376 = (v9667 * v9665)
  t377 = (v9669 + v9653)
  t378 = (v9661 * v9647)
  t379 = (v9685 * v9651)
  t380 = (v9687 + v9691)
  t381 = (v9687 + v9517)
  t382 = (v9651 * v9665)
  t383 = (v9718 | v8563)
  t384 = (v9693 + v9681)
  t385 = (v9738 * v9720)
  t386 = (v9673 + v9746)
  t387 = (v9695 + v9681)
  t388 = (v9758 - v9746)
  t389 = (v9681 - v9746)
  t390 = (v9774 + v9703)
  t391 = (v9750 + v9790)
  t392 = (v9782 - v9790)
  t393 = (v9802 * v9817)
  t394 = (v9835 + v9794)
  t395 = (v9849 * v9856)
  t396 = (v9862 * v9856)
  t397 = (v9870 * v9868)
  t398 = (v9872 + v9858)
  t399 = (v9884 * v9856)
  t400 = zext<?>(v9905)
  t401 = zext<?>(v9908)
  t402 = zext<?>(v9918)
  t403 = zext<?>(v9921)
  t404 = (v9929 >> 0x1e)
  t405 = zext<?>(v9940)
  t406 = zext<?>(v9943)
  t407 = (v9951 >> 0x1e)
  t408 = concat(0x0, (((~(v9969) & ~(v9973)) == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v9987)
  t410 = zext<?>(v9996)
  t411 = zext<?>(v10005)
  t412 = (v9997 << 0x1e)
  t413 = (v9922 | v10013)
  t414 = (v10029 >> 0x3c)
  t415 = (v9931 >> 0x3c)
  t416 = concat(extract<63:8>(v10038), (extract<7:0>(v10038) + extract<7:0>(v10031)))
  t417 = concat(0x0, (((~(v10055) & ~(v10059)) == 1) ? 0x1 : 0x0))
  t418 = concat(extract<63:8>(v9988), ((v10131 == 1) ? 0x1 : 0x0))
  t419 = concat(0x0, ((((~(v9969) & ~(v9973)) == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)))
  t420 = concat(0x0, (((((~(v9969) & ~(v9973)) == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) | (((~(v10055) & ~(v10059)) == 1) ? 0x1 : 0x0)))
  t421 = concat(0x0, ((((((~(v9969) & ~(v9973)) == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) | (((~(v10055) & ~(v10059)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10038) + extract<7:0>(v10031))))
  t422 = (v10157 & v10020)
  t423 = zext<?>(v10167)
  t424 = (v10168 << 0x3c)
  t425 = (v10159 + v10170)
  t426 = (v9864 * v10185)
  t427 = zext<?>(v10191)
  t428 = (v10194 + v10187)
  t429 = (v10177 + v10196)
  t430 = (v10192 + v10196)
  t431 = (v10220 * v10222)
  t432 = (v10204 * v10228)
  t433 = (v9876 + v10230)
  t434 = (v10212 - v10230)
  t435 = (v10187 - v10230)
  t436 = (v10250 + v10224)
  t437 = (v10234 + v10268)
  t438 = (v10258 - v10268)
  t439 = (v10280 * v10288)
  t440 = (v10290 + v10272)
  t441 = (v10315 * v10322)
  t442 = (v10330 * v10332)
  t443 = (v10334 + v10328)
  t444 = (v10348 + v8124)
  t445 = (v10350 * v10228)
  t446 = (v10322 * v10332)
  t447 = (v10346 + v10358)
  t448 = (v10376 - v10358)
  t449 = (v10386 - v10358)
  t450 = (v10388 + v10366)
  t451 = (v10368 + v10404)
  t452 = (v10396 - v10404)
  t453 = (v10418 * v10288)
  t454 = (v10426 + v10410)
  t455 = (v10473 * v10453)
  t456 = (v10642 * v10622)
  t457 = (v10688 * v10695)
  t458 = (v10695 + zext<?>(v10723))
  t459 = (v10805 * v7571)
  t460 = (v10811 + v10807)
  t461 = (v10807 - v10821)
  t462 = (v10833 + v10825)
  t463 = (v10835 * v8696)
  t464 = (v10825 - v10843)
  t465 = (v10855 + v10847)
  t466 = (v10847 - v10865)
  t467 = (v10877 + v10869)
  t468 = (v10879 * v9128)
  t469 = (v10869 - v10887)
  t470 = (v10899 + v10891)
  t471 = (v10921 + v10913)
  t472 = (v10821 + v7919)
  t473 = (v10935 + v10843)
  t474 = (v10943 + v10865)
  t475 = (v10951 + v10887)
  t476 = (v10983 + v10975)
  t477 = (v10985 + v10061)
  t478 = zext<?>(v11087)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2050)
  t487 = extract<55:48>(v2050)
  t488 = extract<47:40>(v2050)
  t489 = extract<39:32>(v2050)
  t490 = extract<31:24>(v2050)
  t491 = extract<23:16>(v2050)
  t492 = extract<15:8>(v2050)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2054)
  t522 = extract<55:48>(v2054)
  t523 = extract<47:40>(v2054)
  t524 = extract<39:32>(v2054)
  t525 = extract<31:24>(v2054)
  t526 = extract<23:16>(v2054)
  t527 = extract<15:8>(v2054)
  t528 = extract<63:56>(v2051)
  t529 = extract<55:48>(v2051)
  t530 = extract<47:40>(v2051)
  t531 = extract<39:32>(v2051)
  t532 = extract<31:24>(v2051)
  t533 = extract<23:16>(v2051)
  t534 = extract<15:8>(v2051)
  t535 = extract<63:56>(v2247)
  t536 = extract<55:48>(v2247)
  t537 = extract<47:40>(v2247)
  t538 = extract<39:32>(v2247)
  t539 = extract<31:24>(v2247)
  t540 = extract<23:16>(v2247)
  t541 = extract<15:8>(v2247)
  t542 = extract<63:56>(v2058)
  t543 = extract<55:48>(v2058)
  t544 = extract<47:40>(v2058)
  t545 = extract<39:32>(v2058)
  t546 = extract<31:24>(v2058)
  t547 = extract<23:16>(v2058)
  t548 = extract<15:8>(v2058)
  t549 = extract<63:56>(v2053)
  t550 = extract<55:48>(v2053)
  t551 = extract<47:40>(v2053)
  t552 = extract<39:32>(v2053)
  t553 = extract<31:24>(v2053)
  t554 = extract<23:16>(v2053)
  t555 = extract<15:8>(v2053)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v2794)
  t564 = extract<55:48>(v2794)
  t565 = extract<47:40>(v2794)
  t566 = extract<39:32>(v2794)
  t567 = extract<31:24>(v2794)
  t568 = extract<23:16>(v2794)
  t569 = extract<15:8>(v2794)
  t570 = (v3327 - v3334)
  t571 = (extract<31:0>(v3346) & extract<31:0>(v3274))
  t572 = extract<63:56>(v3356)
  t573 = extract<55:48>(v3356)
  t574 = extract<47:40>(v3356)
  t575 = extract<39:32>(v3356)
  t576 = extract<31:24>(v3356)
  t577 = extract<23:16>(v3356)
  t578 = extract<15:8>(v3356)
  t579 = extract<63:56>(v3373)
  t580 = extract<55:48>(v3373)
  t581 = extract<47:40>(v3373)
  t582 = extract<39:32>(v3373)
  t583 = extract<31:24>(v3373)
  t584 = extract<23:16>(v3373)
  t585 = extract<15:8>(v3373)
  t586 = (v4019 - v4026)
  t587 = extract<63:56>(v4053)
  t588 = extract<55:48>(v4053)
  t589 = extract<47:40>(v4053)
  t590 = extract<39:32>(v4053)
  t591 = extract<31:24>(v4053)
  t592 = extract<23:16>(v4053)
  t593 = extract<15:8>(v4053)
  t594 = extract<63:56>(v4523)
  t595 = extract<55:48>(v4523)
  t596 = extract<47:40>(v4523)
  t597 = extract<39:32>(v4523)
  t598 = extract<31:24>(v4523)
  t599 = extract<23:16>(v4523)
  t600 = extract<15:8>(v4523)
  t601 = extract<63:56>(v4538)
  t602 = extract<55:48>(v4538)
  t603 = extract<47:40>(v4538)
  t604 = extract<39:32>(v4538)
  t605 = extract<31:24>(v4538)
  t606 = extract<23:16>(v4538)
  t607 = extract<15:8>(v4538)
  t608 = extract<63:56>(v4580)
  t609 = extract<55:48>(v4580)
  t610 = extract<47:40>(v4580)
  t611 = extract<39:32>(v4580)
  t612 = extract<31:24>(v4580)
  t613 = extract<23:16>(v4580)
  t614 = extract<15:8>(v4580)
  t615 = extract<63:56>(v4593)
  t616 = extract<55:48>(v4593)
  t617 = extract<47:40>(v4593)
  t618 = extract<39:32>(v4593)
  t619 = extract<31:24>(v4593)
  t620 = extract<23:16>(v4593)
  t621 = extract<15:8>(v4593)
  t622 = extract<63:56>(v4606)
  t623 = extract<55:48>(v4606)
  t624 = extract<47:40>(v4606)
  t625 = extract<39:32>(v4606)
  t626 = extract<31:24>(v4606)
  t627 = extract<23:16>(v4606)
  t628 = extract<15:8>(v4606)
  t629 = extract<63:56>(v4619)
  t630 = extract<55:48>(v4619)
  t631 = extract<47:40>(v4619)
  t632 = extract<39:32>(v4619)
  t633 = extract<31:24>(v4619)
  t634 = extract<23:16>(v4619)
  t635 = extract<15:8>(v4619)
  t636 = extract<63:56>(v4645)
  t637 = extract<55:48>(v4645)
  t638 = extract<47:40>(v4645)
  t639 = extract<39:32>(v4645)
  t640 = extract<31:24>(v4645)
  t641 = extract<23:16>(v4645)
  t642 = extract<15:8>(v4645)
  t643 = extract<31:0>(v2057)
  t644 = extract<63:56>(v4659)
  t645 = extract<55:48>(v4659)
  t646 = extract<47:40>(v4659)
  t647 = extract<39:32>(v4659)
  t648 = extract<63:56>(v4682)
  t649 = extract<55:48>(v4682)
  t650 = extract<47:40>(v4682)
  t651 = extract<39:32>(v4682)
  t652 = extract<31:24>(v4682)
  t653 = extract<23:16>(v4682)
  t654 = extract<15:8>(v4682)
  t655 = extract<63:56>(v5085)
  t656 = extract<55:48>(v5085)
  t657 = extract<47:40>(v5085)
  t658 = extract<39:32>(v5085)
  t659 = extract<31:24>(v5085)
  t660 = extract<23:16>(v5085)
  t661 = extract<15:8>(v5085)
  t662 = extract<63:56>(v5250)
  t663 = extract<55:48>(v5250)
  t664 = extract<47:40>(v5250)
  t665 = extract<39:32>(v5250)
  t666 = extract<31:24>(v5250)
  t667 = extract<23:16>(v5250)
  t668 = extract<15:8>(v5250)
  t669 = extract<63:56>(v5390)
  t670 = extract<55:48>(v5390)
  t671 = extract<47:40>(v5390)
  t672 = extract<39:32>(v5390)
  t673 = extract<31:24>(v5390)
  t674 = extract<23:16>(v5390)
  t675 = extract<15:8>(v5390)
  t676 = extract<31:0>(v5470)
  t677 = (v5472 & 0x3fff)
  t678 = (v5475 + v5475)
  t679 = (v5492 & 0x7ffc000)
  t680 = extract<31:0>((v5484 + (v5496 * 0x2)))
  t681 = (extract<31:0>(v5470) >> 0x1b)
  t682 = (v5506 & 0xf)
  t683 = (v5483 - v5503)
  t684 = (extract<31:0>(v5537) + v5514)
  t685 = (v5539 << 0x1c)
  t686 = (v5548 | v5503)
  t687 = extract<63:56>(v5640)
  t688 = extract<55:48>(v5640)
  t689 = extract<47:40>(v5640)
  t690 = extract<39:32>(v5640)
  t691 = extract<31:24>(v5640)
  t692 = extract<23:16>(v5640)
  t693 = extract<15:8>(v5640)
  t694 = extract<63:56>(v5747)
  t695 = extract<55:48>(v5747)
  t696 = extract<47:40>(v5747)
  t697 = extract<39:32>(v5747)
  t698 = extract<31:24>(v5747)
  t699 = extract<23:16>(v5747)
  t700 = extract<15:8>(v5747)
  t701 = extract<63:56>(v5766)
  t702 = extract<55:48>(v5766)
  t703 = extract<47:40>(v5766)
  t704 = extract<39:32>(v5766)
  t705 = extract<31:24>(v5766)
  t706 = extract<23:16>(v5766)
  t707 = extract<15:8>(v5766)
  t708 = extract<63:56>(v5779)
  t709 = extract<55:48>(v5779)
  t710 = extract<47:40>(v5779)
  t711 = extract<39:32>(v5779)
  t712 = extract<31:24>(v5779)
  t713 = extract<23:16>(v5779)
  t714 = extract<15:8>(v5779)
  t715 = extract<63:56>(v5835)
  t716 = extract<55:48>(v5835)
  t717 = extract<47:40>(v5835)
  t718 = extract<39:32>(v5835)
  t719 = extract<31:24>(v5835)
  t720 = extract<23:16>(v5835)
  t721 = extract<15:8>(v5835)
  t722 = extract<63:56>(v5929)
  t723 = extract<55:48>(v5929)
  t724 = extract<47:40>(v5929)
  t725 = extract<39:32>(v5929)
  t726 = extract<31:24>(v5929)
  t727 = extract<23:16>(v5929)
  t728 = extract<15:8>(v5929)
  t729 = extract<7:0>(v6162)
  t730 = zext<?>(v6230)
  t731 = zext<?>(v6236)
  t732 = (v6152 - 0xf)
  t733 = extract<63:56>(v6146)
  t734 = extract<55:48>(v6146)
  t735 = extract<47:40>(v6146)
  t736 = extract<39:32>(v6146)
  t737 = extract<31:24>(v6146)
  t738 = extract<23:16>(v6146)
  t739 = extract<15:8>(v6146)
  t740 = extract<63:56>(v6224)
  t741 = extract<55:48>(v6224)
  t742 = extract<47:40>(v6224)
  t743 = extract<39:32>(v6224)
  t744 = extract<31:24>(v6224)
  t745 = extract<23:16>(v6224)
  t746 = extract<15:8>(v6224)
  t747 = extract<63:56>(v6152)
  t748 = extract<55:48>(v6152)
  t749 = extract<47:40>(v6152)
  t750 = extract<39:32>(v6152)
  t751 = extract<31:24>(v6152)
  t752 = extract<23:16>(v6152)
  t753 = extract<15:8>(v6152)
  t754 = extract<63:56>(v6337)
  t755 = extract<55:48>(v6337)
  t756 = extract<47:40>(v6337)
  t757 = extract<39:32>(v6337)
  t758 = extract<31:24>(v6337)
  t759 = extract<23:16>(v6337)
  t760 = extract<15:8>(v6337)
  t761 = extract<63:56>(v6180)
  t762 = extract<55:48>(v6180)
  t763 = extract<47:40>(v6180)
  t764 = extract<39:32>(v6180)
  t765 = extract<31:24>(v6180)
  t766 = extract<23:16>(v6180)
  t767 = extract<15:8>(v6180)
  t768 = extract<63:56>(v6253)
  t769 = extract<55:48>(v6253)
  t770 = extract<47:40>(v6253)
  t771 = extract<39:32>(v6253)
  t772 = extract<31:24>(v6253)
  t773 = extract<23:16>(v6253)
  t774 = extract<15:8>(v6253)
  t775 = extract<63:56>(v6232)
  t776 = extract<55:48>(v6232)
  t777 = extract<47:40>(v6232)
  t778 = extract<39:32>(v6232)
  t779 = extract<31:24>(v6231)
  t780 = extract<23:16>(v6231)
  t781 = extract<15:8>(v6231)
  t782 = extract<63:56>(v6236)
  t783 = extract<55:48>(v6236)
  t784 = extract<47:40>(v6236)
  t785 = extract<39:32>(v6236)
  t786 = extract<31:24>(v6236)
  t787 = extract<23:16>(v6236)
  t788 = extract<15:8>(v6236)
  t789 = extract<63:56>(v6168)
  t790 = extract<55:48>(v6168)
  t791 = extract<47:40>(v6168)
  t792 = extract<39:32>(v6168)
  t793 = extract<31:24>(v6168)
  t794 = extract<23:16>(v6168)
  t795 = extract<15:8>(v6168)
  t796 = extract<63:56>(v6172)
  t797 = extract<55:48>(v6172)
  t798 = extract<47:40>(v6172)
  t799 = extract<39:32>(v6172)
  t800 = extract<31:24>(v6172)
  t801 = extract<23:16>(v6172)
  t802 = extract<15:8>(v6172)
  t803 = extract<63:56>(v6464)
  t804 = extract<55:48>(v6464)
  t805 = extract<47:40>(v6464)
  t806 = extract<39:32>(v6464)
  t807 = extract<31:24>(v6464)
  t808 = extract<23:16>(v6464)
  t809 = extract<15:8>(v6464)
  t810 = extract<63:56>(v6461)
  t811 = extract<55:48>(v6461)
  t812 = extract<47:40>(v6461)
  t813 = extract<39:32>(v6461)
  t814 = extract<31:24>(v6461)
  t815 = extract<23:16>(v6461)
  t816 = extract<15:8>(v6461)
  t817 = extract<63:56>(v6188)
  t818 = extract<55:48>(v6188)
  t819 = extract<47:40>(v6188)
  t820 = extract<39:32>(v6188)
  t821 = extract<31:24>(v6188)
  t822 = extract<23:16>(v6188)
  t823 = extract<15:8>(v6188)
  t824 = extract<63:56>(v6192)
  t825 = extract<55:48>(v6192)
  t826 = extract<47:40>(v6192)
  t827 = extract<39:32>(v6192)
  t828 = extract<31:24>(v6192)
  t829 = extract<23:16>(v6192)
  t830 = extract<15:8>(v6192)
  t831 = extract<63:56>(v6625)
  t832 = extract<55:48>(v6625)
  t833 = extract<47:40>(v6625)
  t834 = extract<39:32>(v6625)
  t835 = extract<31:24>(v6625)
  t836 = extract<23:16>(v6625)
  t837 = extract<15:8>(v6625)
  t838 = extract<63:56>(v6202)
  t839 = extract<55:48>(v6202)
  t840 = extract<47:40>(v6202)
  t841 = extract<39:32>(v6202)
  t842 = extract<31:24>(v6202)
  t843 = extract<23:16>(v6202)
  t844 = extract<15:8>(v6202)
  t845 = extract<127:120>(v6240)
  t846 = extract<119:112>(v6240)
  t847 = extract<111:104>(v6240)
  t848 = extract<103:96>(v6240)
  t849 = extract<95:88>(v6240)
  t850 = extract<87:80>(v6240)
  t851 = extract<79:72>(v6240)
  t852 = extract<63:56>(v7290)
  t853 = extract<55:48>(v7290)
  t854 = extract<47:40>(v7290)
  t855 = extract<39:32>(v7290)
  t856 = extract<31:24>(v7290)
  t857 = extract<23:16>(v7290)
  t858 = extract<15:8>(v7290)
  t859 = (v7500 - v7507)
  t860 = (extract<31:0>(v7524) & extract<31:0>(v7447))
  t861 = extract<63:56>(v7898)
  t862 = extract<55:48>(v7898)
  t863 = extract<47:40>(v7898)
  t864 = extract<39:32>(v7898)
  t865 = extract<31:24>(v7898)
  t866 = extract<23:16>(v7898)
  t867 = extract<15:8>(v7898)
  t868 = extract<63:56>(v7919)
  t869 = extract<55:48>(v7919)
  t870 = extract<47:40>(v7919)
  t871 = extract<39:32>(v7919)
  t872 = extract<31:24>(v7919)
  t873 = extract<23:16>(v7919)
  t874 = extract<15:8>(v7919)
  t875 = extract<63:56>(v7951)
  t876 = extract<55:48>(v7951)
  t877 = extract<47:40>(v7951)
  t878 = extract<39:32>(v7951)
  t879 = extract<31:24>(v7951)
  t880 = extract<23:16>(v7951)
  t881 = extract<15:8>(v7951)
  t882 = extract<63:56>(v7990)
  t883 = extract<55:48>(v7990)
  t884 = extract<47:40>(v7990)
  t885 = extract<39:32>(v7990)
  t886 = extract<31:24>(v7990)
  t887 = extract<23:16>(v7990)
  t888 = extract<15:8>(v7990)
  t889 = extract<63:56>(v8003)
  t890 = extract<55:48>(v8003)
  t891 = extract<47:40>(v8003)
  t892 = extract<39:32>(v8003)
  t893 = extract<31:24>(v8003)
  t894 = extract<23:16>(v8003)
  t895 = extract<15:8>(v8003)
  t896 = extract<63:56>(v8016)
  t897 = extract<55:48>(v8016)
  t898 = extract<47:40>(v8016)
  t899 = extract<39:32>(v8016)
  t900 = extract<63:56>(v8029)
  t901 = extract<55:48>(v8029)
  t902 = extract<47:40>(v8029)
  t903 = extract<39:32>(v8029)
  t904 = extract<31:24>(v8029)
  t905 = extract<23:16>(v8029)
  t906 = extract<15:8>(v8029)
  t907 = extract<63:56>(v8042)
  t908 = extract<55:48>(v8042)
  t909 = extract<47:40>(v8042)
  t910 = extract<39:32>(v8042)
  t911 = extract<31:24>(v8042)
  t912 = extract<23:16>(v8042)
  t913 = extract<15:8>(v8042)
  t914 = extract<63:56>(v8081)
  t915 = extract<55:48>(v8081)
  t916 = extract<47:40>(v8081)
  t917 = extract<39:32>(v8081)
  t918 = extract<31:24>(v8081)
  t919 = extract<23:16>(v8081)
  t920 = extract<15:8>(v8081)
  t921 = extract<63:56>(v8094)
  t922 = extract<55:48>(v8094)
  t923 = extract<47:40>(v8094)
  t924 = extract<39:32>(v8094)
  t925 = extract<31:24>(v8094)
  t926 = extract<23:16>(v8094)
  t927 = extract<15:8>(v8094)
  t928 = extract<63:56>(v7571)
  t929 = extract<55:48>(v7571)
  t930 = extract<47:40>(v7571)
  t931 = extract<39:32>(v7571)
  t932 = extract<31:24>(v7570)
  t933 = extract<23:16>(v7570)
  t934 = extract<15:8>(v7570)
  t935 = extract<63:56>(v8444)
  t936 = extract<55:48>(v8444)
  t937 = extract<47:40>(v8444)
  t938 = extract<39:32>(v8444)
  t939 = extract<31:24>(v8444)
  t940 = extract<23:16>(v8444)
  t941 = extract<15:8>(v8444)
  t942 = extract<63:56>(v8476)
  t943 = extract<55:48>(v8476)
  t944 = extract<47:40>(v8476)
  t945 = extract<39:32>(v8476)
  t946 = extract<31:24>(v8476)
  t947 = extract<23:16>(v8476)
  t948 = extract<15:8>(v8476)
  t949 = extract<63:56>(v8491)
  t950 = extract<55:48>(v8491)
  t951 = extract<47:40>(v8491)
  t952 = extract<39:32>(v8491)
  t953 = extract<31:24>(v8491)
  t954 = extract<23:16>(v8491)
  t955 = extract<15:8>(v8491)
  t956 = extract<63:56>(v8510)
  t957 = extract<55:48>(v8510)
  t958 = extract<47:40>(v8510)
  t959 = extract<39:32>(v8510)
  t960 = extract<31:24>(v8510)
  t961 = extract<23:16>(v8510)
  t962 = extract<15:8>(v8510)
  t963 = extract<63:56>(v8124)
  t964 = extract<55:48>(v8124)
  t965 = extract<47:40>(v8124)
  t966 = extract<39:32>(v8124)
  t967 = extract<31:24>(v8124)
  t968 = extract<23:16>(v8124)
  t969 = extract<15:8>(v8124)
  t970 = (v8670 - v8677)
  t971 = (0x1 & ((v8595 == 1) ? 0x1 : 0x0))
  t972 = zext<?>(v8691)
  t973 = (extract<31:0>(v8689) & v8692)
  t974 = extract<63:56>(v8696)
  t975 = extract<55:48>(v8696)
  t976 = extract<47:40>(v8696)
  t977 = extract<39:32>(v8696)
  t978 = extract<31:24>(v8695)
  t979 = extract<23:16>(v8695)
  t980 = extract<15:8>(v8695)
  t981 = (v9102 - v9109)
  t982 = (((v9040 == 1) ? 0x1 : 0x0) & 0x1)
  t983 = zext<?>(v9123)
  t984 = (extract<31:0>(v9121) & v9124)
  t985 = extract<63:56>(v9392)
  t986 = extract<55:48>(v9392)
  t987 = extract<47:40>(v9392)
  t988 = extract<39:32>(v9392)
  t989 = extract<31:24>(v9392)
  t990 = extract<23:16>(v9392)
  t991 = extract<15:8>(v9392)
  t992 = extract<63:56>(v9128)
  t993 = extract<55:48>(v9128)
  t994 = extract<47:40>(v9128)
  t995 = extract<39:32>(v9128)
  t996 = extract<31:24>(v9127)
  t997 = extract<23:16>(v9127)
  t998 = extract<15:8>(v9127)
  t999 = extract<63:56>(v9601)
  t1000 = extract<55:48>(v9601)
  t1001 = extract<47:40>(v9601)
  t1002 = extract<39:32>(v9601)
  t1003 = extract<31:24>(v9601)
  t1004 = extract<23:16>(v9601)
  t1005 = extract<15:8>(v9601)
  t1006 = extract<63:56>(v9720)
  t1007 = extract<55:48>(v9720)
  t1008 = extract<47:40>(v9720)
  t1009 = extract<39:32>(v9720)
  t1010 = extract<31:24>(v9720)
  t1011 = extract<23:16>(v9720)
  t1012 = extract<15:8>(v9720)
  t1013 = extract<63:56>(v9817)
  t1014 = extract<55:48>(v9817)
  t1015 = extract<47:40>(v9817)
  t1016 = extract<39:32>(v9817)
  t1017 = extract<63:56>(v9886)
  t1018 = extract<55:48>(v9886)
  t1019 = extract<47:40>(v9886)
  t1020 = extract<39:32>(v9886)
  t1021 = extract<31:24>(v9886)
  t1022 = extract<23:16>(v9886)
  t1023 = extract<15:8>(v9886)
  t1024 = extract<31:0>(v9903)
  t1025 = (v9905 & 0x3fffffff)
  t1026 = extract<31:0>((v9691 + v9903))
  t1027 = (v9918 & 0x3fffffff)
  t1028 = extract<31:0>(v9933)
  t1029 = (v9940 & 0x3fffffff)
  t1030 = (v9908 - v9921)
  t1031 = (extract<31:0>(v9953) + extract<31:0>(v9975))
  t1032 = (extract<31:0>(v9933) + v9987)
  t1033 = (0x3fffffff & v9996)
  t1034 = (v9943 - v10005)
  t1035 = extract<63:56>(v10061)
  t1036 = extract<55:48>(v10061)
  t1037 = extract<47:40>(v10061)
  t1038 = extract<39:32>(v10061)
  t1039 = extract<31:24>(v10061)
  t1040 = extract<23:16>(v10061)
  t1041 = extract<15:8>(v10061)
  t1042 = extract<63:56>(v10076)
  t1043 = extract<55:48>(v10076)
  t1044 = extract<47:40>(v10076)
  t1045 = extract<39:32>(v10076)
  t1046 = extract<31:24>(v10076)
  t1047 = extract<23:16>(v10076)
  t1048 = extract<15:8>(v10076)
  t1049 = extract<63:56>(v9839)
  t1050 = extract<55:48>(v9839)
  t1051 = extract<47:40>(v9839)
  t1052 = extract<39:32>(v9839)
  t1053 = extract<31:24>(v9839)
  t1054 = extract<23:16>(v9839)
  t1055 = extract<15:8>(v9839)
  t1056 = (v9987 & 0x3fffffff)
  t1057 = ((((((~(v9969) & ~(v9973)) == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) | (((~(v10055) & ~(v10059)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10038) + extract<7:0>(v10031)))
  t1058 = zext<?>(v10166)
  t1059 = extract<31:0>(v10027)
  t1060 = extract<63:56>(v10294)
  t1061 = extract<55:48>(v10294)
  t1062 = extract<47:40>(v10294)
  t1063 = extract<39:32>(v10294)
  t1064 = extract<31:24>(v10294)
  t1065 = extract<23:16>(v10294)
  t1066 = extract<15:8>(v10294)
  t1067 = extract<63:56>(v10430)
  t1068 = extract<55:48>(v10430)
  t1069 = extract<47:40>(v10430)
  t1070 = extract<39:32>(v10430)
  t1071 = extract<31:24>(v10430)
  t1072 = extract<23:16>(v10430)
  t1073 = extract<15:8>(v10430)
  t1074 = extract<63:56>(v10499)
  t1075 = extract<55:48>(v10499)
  t1076 = extract<47:40>(v10499)
  t1077 = extract<39:32>(v10499)
  t1078 = extract<31:24>(v10499)
  t1079 = extract<23:16>(v10499)
  t1080 = extract<15:8>(v10499)
  t1081 = extract<63:56>(v10583)
  t1082 = extract<55:48>(v10583)
  t1083 = extract<47:40>(v10583)
  t1084 = extract<39:32>(v10583)
  t1085 = extract<31:24>(v10583)
  t1086 = extract<23:16>(v10583)
  t1087 = extract<15:8>(v10583)
  t1088 = extract<63:56>(v10666)
  t1089 = extract<55:48>(v10666)
  t1090 = extract<47:40>(v10666)
  t1091 = extract<39:32>(v10666)
  t1092 = extract<31:24>(v10666)
  t1093 = extract<23:16>(v10666)
  t1094 = extract<15:8>(v10666)
  t1095 = extract<63:56>(v10729)
  t1096 = extract<55:48>(v10729)
  t1097 = extract<47:40>(v10729)
  t1098 = extract<39:32>(v10729)
  t1099 = extract<31:24>(v10729)
  t1100 = extract<23:16>(v10729)
  t1101 = extract<15:8>(v10729)
  t1102 = extract<63:56>(v10721)
  t1103 = extract<55:48>(v10721)
  t1104 = extract<47:40>(v10721)
  t1105 = extract<39:32>(v10721)
  t1106 = extract<31:24>(v10721)
  t1107 = extract<23:16>(v10721)
  t1108 = extract<15:8>(v10721)
  t1109 = concat(v10749, v10750, v10751, v10752, v10753, v10754, v10755, v10756, v10760, v10761, v10762, v10763, v10764, v10765, v10766, v10767)
  t1110 = extract<7:0>(v11083)
  t1111 = (0x2 * extract<7:0>(v11083))
  t1112 = (0x3 * extract<7:0>(v11083))
  t1113 = (0x4 * extract<7:0>(v11083))
  t1114 = (0x5 * extract<7:0>(v11083))
  t1115 = (0x6 * extract<7:0>(v11083))
  t1116 = (0x7 * extract<7:0>(v11083))
  t1117 = (0x8 * extract<7:0>(v11083))
  t1118 = (0x9 * extract<7:0>(v11083))
  t1119 = (0xa * extract<7:0>(v11083))
  t1120 = (0xb * extract<7:0>(v11083))
  t1121 = (0xc * extract<7:0>(v11083))
  t1122 = (0xd * extract<7:0>(v11083))
  t1123 = (0xe * extract<7:0>(v11083))
  t1124 = (0xf * extract<7:0>(v11083))
  t1125 = (0x10 * extract<7:0>(v11083))
  t1126 = (0x11 * extract<7:0>(v11083))
  t1127 = (0x12 * extract<7:0>(v11083))
  t1128 = (0x13 * extract<7:0>(v11083))
  t1129 = (0x14 * extract<7:0>(v11083))
  t1130 = (0x15 * extract<7:0>(v11083))
  t1131 = (0x16 * extract<7:0>(v11083))
  t1132 = (0x17 * extract<7:0>(v11083))
  t1133 = (0x18 * extract<7:0>(v11083))
  t1134 = (0x19 * extract<7:0>(v11083))
  t1135 = (0x1a * extract<7:0>(v11083))
  t1136 = (0x1b * extract<7:0>(v11083))
  t1137 = (0x1c * extract<7:0>(v11083))
  t1138 = (0x1d * extract<7:0>(v11083))
  t1139 = (0x1e * extract<7:0>(v11083))
  t1140 = (0x1f * extract<7:0>(v11083))
  t1141 = (0x20 * extract<7:0>(v11083))
  t1142 = (0x21 * extract<7:0>(v11083))
  t1143 = (0x22 * extract<7:0>(v11083))
  t1144 = (0x23 * extract<7:0>(v11083))
  t1145 = (0x24 * extract<7:0>(v11083))
  t1146 = (0x25 * extract<7:0>(v11083))
  t1147 = (0x26 * extract<7:0>(v11083))
  t1148 = (0x27 * extract<7:0>(v11083))
  t1149 = (0x28 * extract<7:0>(v11083))
  t1150 = (0x29 * extract<7:0>(v11083))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180021a2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18093fb01: mov rbp, rsp
    rbp = v2770;

    // 0x18093fb0b: mov r13, r12
    r13 = v2673;

    // 0x18093fb0e: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x18093fb16: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18093fb1e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18093fb44: mov rcx, rdx
    rcx = v2828;

    // 0x18093fb47: mov r9, rdx
    r9 = v2828;

    // 0x18093fb6c: mov r10, rdx
    r10 = v2869;

    // 0x18093fb92: mov r14, r10
    r14 = v2871;

    // 0x18093fb9c: imul rcx, rsi
    rcx = v2844;

    // 0x18093fbb4: mov rsi, r8
    rsi = v2796;

    // 0x18093fbc7: mov rdi, r11
    rdi = v2794;

    // 0x18093fbca: xor rdi, rax
    rdi = t1;

    // 0x18093fbcd: imul rdi, rax
    rdi = t2;

    // 0x18093fbd1: mov rcx, rdi
    rcx = v2980;

    // 0x18093fbd4: shr rcx, 0x3c
    rcx = t3;

    // 0x18093fbd8: mov r8, rdi
    r8 = v2980;

    // 0x18093fbdb: shr r8, 0x20
    r8 = t4;

    // 0x18093fbdf: shr r8, cl
    r8 = t5;

    // 0x18093fbef: mov r15, rcx
    r15 = v3011;

    // 0x18093fbf2: xor r8, rdi
    r8 = t6;

    // 0x18093fbf5: imul r8, rax
    r8 = t7;

    // 0x18093fc03: mov rdi, r11
    rdi = v2794;

    // 0x18093fc06: xor rdi, rsi
    rdi = t8;

    // 0x18093fc09: imul rdi, rsi
    rdi = t9;

    // 0x18093fc0d: mov rcx, rdi
    rcx = v3043;

    // 0x18093fc10: shr rcx, 0x3c
    rcx = t10;

    // 0x18093fc14: mov rax, rdi
    rax = v3043;

    // 0x18093fc17: shr rax, 0x20
    rax = t11;

    // 0x18093fc1b: shr rax, cl
    rax = t12;

    // 0x18093fc1e: xor rax, rdi
    rax = t13;

    // 0x18093fc21: imul rax, rsi
    rax = t14;

    // 0x18093fc25: xor r8, rax
    r8 = t15;

    // 0x18093fc32: mov r10, r11
    r10 = v2794;

    // 0x18093fc35: xor r10, r9
    r10 = t16;

    // 0x18093fc38: imul r10, r9
    r10 = t17;

    // 0x18093fc3c: mov rcx, r10
    rcx = v3101;

    // 0x18093fc3f: shr rcx, 0x3c
    rcx = t18;

    // 0x18093fc43: mov rdi, r10
    rdi = v3101;

    // 0x18093fc46: shr rdi, 0x20
    rdi = t19;

    // 0x18093fc4a: shr rdi, cl
    rdi = t20;

    // 0x18093fc57: add rsi, r8
    rsi = t21;

    // 0x18093fc5a: xor rdi, r10
    rdi = t22;

    // 0x18093fc5d: imul rdi, r9
    rdi = t23;

    // 0x18093fc61: xor rdi, rax
    rdi = t24;

    // 0x18093fc6e: mov r9, r11
    r9 = v2794;

    // 0x18093fc78: xor r9, r8
    r9 = t25;

    // 0x18093fc7b: imul r9, r8
    r9 = t26;

    // 0x18093fc7f: mov rcx, r9
    rcx = v3180;

    // 0x18093fc82: shr rcx, 0x3c
    rcx = t27;

    // 0x18093fc86: mov r10, r9
    r10 = v3180;

    // 0x18093fc89: shr r10, 0x20
    r10 = t28;

    // 0x18093fc8d: shr r10, cl
    r10 = t29;

    // 0x18093fc9a: xor rcx, rdi
    rcx = t30;

    // 0x18093fc9d: xor r10, r9
    r10 = t31;

    // 0x18093fca0: imul r10, r8
    r10 = t32;

    // 0x18093fca4: xor r10, rax
    r10 = t33;

    // 0x18093fcb1: xor r8, r10
    r8 = t34;

    // 0x18093fcc1: or r8, rcx
    r8 = t35;

    // 0x18093fcc4: sete dil
    rdi = t36;

    // 0x18093fcd2: mov r9, r11
    r9 = v2794;

    // 0x18093fcd5: xor r9, r8
    r9 = t37;

    // 0x18093fcd8: imul r9, r8
    r9 = t38;

    // 0x18093fcdc: mov rcx, r9
    rcx = v3287;

    // 0x18093fcdf: shr rcx, 0x3c
    rcx = t39;

    // 0x18093fce3: mov r10, r9
    r10 = v3287;

    // 0x18093fce6: shr r10, 0x20
    r10 = t40;

    // 0x18093fcea: shr r10, cl
    r10 = t41;

    // 0x18093fced: xor r10, r9
    r10 = t42;

    // 0x18093fcf0: imul r10, r8
    r10 = t43;

    // 0x18093fcf4: xor r10, rax
    r10 = t44;

    // 0x18093fd09: sete cl
    rcx = t45;

    // 0x18093fd0c: and ecx, edi
    rcx = t46;

    // 0x18093fd0e: imul rcx, rsi
    rcx = t47;

    // 0x18093fd16: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18093fd1a: add rax, rcx
    rax = t48;

    // 0x18093fd30: mov r14, rbx
    r14 = v2798;

    // 0x18093fd33: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18093fd48: mov r8, rcx
    r8 = v3411;

    // 0x18093fd4b: mov r10, rcx
    r10 = v3411;

    // 0x18093fd4e: xor r8, rdi
    r8 = v3415;

    // 0x18093fd55: mov rcx, r8
    rcx = v3428;

    // 0x18093fd5c: mov rsi, r8
    rsi = v3428;

    // 0x18093fd70: mov r11, r10
    r11 = v3419;

    // 0x18093fd73: mov rbx, r10
    rbx = v3419;

    // 0x18093fd76: xor r11, r9
    r11 = v3457;

    // 0x18093fd7d: mov rcx, r11
    rcx = v3470;

    // 0x18093fd84: mov r10, r11
    r10 = v3470;

    // 0x18093fdb6: mov r11, rbx
    r11 = v3461;

    // 0x18093fdbd: mov r8, rbx
    r8 = v3461;

    // 0x18093fdc0: xor r8, rsi
    r8 = v3537;

    // 0x18093fdc7: mov rcx, r8
    rcx = v3561;

    // 0x18093fdce: mov r9, r8
    r9 = v3561;

    // 0x18093fe08: mov rdi, r11
    rdi = v3539;

    // 0x18093fe0b: xor rdi, rsi
    rdi = v3646;

    // 0x18093fe12: mov rcx, rdi
    rcx = v3657;

    // 0x18093fe19: mov r8, rdi
    r8 = v3657;

    // 0x18093fe20: shr r8, cl
    r8 = v3672;

    // 0x18093fe4d: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18093fe5f: mov rdi, r12
    rdi = v3745;

    // 0x18093fe62: xor rdi, rsi
    rdi = t49;

    // 0x18093fe65: imul rdi, rsi
    rdi = t50;

    // 0x18093fe69: mov rcx, rdi
    rcx = v3758;

    // 0x18093fe6c: shr rcx, 0x3c
    rcx = t51;

    // 0x18093fe70: mov rax, rdi
    rax = v3758;

    // 0x18093fe73: shr rax, 0x20
    rax = t52;

    // 0x18093fe77: shr rax, cl
    rax = t53;

    // 0x18093fe7a: xor rax, rdi
    rax = t54;

    // 0x18093fe87: mov r8, r12
    r8 = v3745;

    // 0x18093fe8a: xor r8, rdi
    r8 = t55;

    // 0x18093fe8d: imul r8, rdi
    r8 = t56;

    // 0x18093fe91: mov rcx, r8
    rcx = v3805;

    // 0x18093fe94: shr rcx, 0x3c
    rcx = t57;

    // 0x18093fe98: mov r9, r8
    r9 = v3805;

    // 0x18093fe9b: shr r9, 0x20
    r9 = t58;

    // 0x18093fe9f: shr r9, cl
    r9 = t59;

    // 0x18093fea2: imul rax, rsi
    rax = t60;

    // 0x18093fea6: xor r9, r8
    r9 = t61;

    // 0x18093fea9: imul r9, rdi
    r9 = t62;

    // 0x18093fead: xor rax, r9
    rax = t63;

    // 0x18093feba: mov rdi, r12
    rdi = v3745;

    // 0x18093febd: xor rdi, rsi
    rdi = t64;

    // 0x18093fec0: imul rdi, rsi
    rdi = t65;

    // 0x18093fec4: mov rcx, rdi
    rcx = v3867;

    // 0x18093fec7: shr rcx, 0x3c
    rcx = t66;

    // 0x18093fecb: mov r8, rdi
    r8 = v3867;

    // 0x18093fece: shr r8, 0x20
    r8 = t67;

    // 0x18093fed2: shr r8, cl
    r8 = t68;

    // 0x18093fedf: xor rcx, rax
    rcx = t69;

    // 0x18093fee2: xor r8, rdi
    r8 = t70;

    // 0x18093fee5: imul r8, rsi
    r8 = t71;

    // 0x18093fee9: xor r8, r9
    r8 = t72;

    // 0x18093fef6: xor rsi, r8
    rsi = t73;

    // 0x18093ff06: or rsi, rcx
    rsi = t74;

    // 0x18093ff09: sete bl
    rbx = t75;

    // 0x18093ff16: mov rdi, r12
    rdi = v3745;

    // 0x18093ff19: xor rdi, rsi
    rdi = t76;

    // 0x18093ff1c: imul rdi, rsi
    rdi = t77;

    // 0x18093ff20: mov rcx, rdi
    rcx = v3972;

    // 0x18093ff23: shr rcx, 0x3c
    rcx = t78;

    // 0x18093ff27: mov r8, rdi
    r8 = v3972;

    // 0x18093ff2a: shr r8, 0x20
    r8 = t79;

    // 0x18093ff2e: shr r8, cl
    r8 = t80;

    // 0x18093ff31: xor r8, rdi
    r8 = t81;

    // 0x18093ff34: imul r8, rsi
    r8 = t82;

    // 0x18093ff3a: xor r8, r9
    r8 = t83;

    // 0x18093ff4c: sete dl
    rdx = t84;

    // 0x18093ff4f: mov r8, rdx
    r8 = v4043;

    // 0x18093ff52: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x18093ff60: mov rdi, rax
    rdi = v4047;

    // 0x18093ff63: mov r15, rax
    r15 = v4047;

    // 0x18093ff66: xor rdi, rsi
    rdi = t85;

    // 0x18093ff69: imul rdi, rsi
    rdi = t86;

    // 0x18093ff6d: mov rcx, rdi
    rcx = v4062;

    // 0x18093ff70: shr rcx, 0x3c
    rcx = t87;

    // 0x18093ff74: mov rdx, rdi
    rdx = v4062;

    // 0x18093ff77: shr rdx, 0x20
    rdx = t88;

    // 0x18093ff7b: shr rdx, cl
    rdx = t89;

    // 0x18093ff84: mov rax, r8
    rax = v4093;

    // 0x18093ff8b: xor rdx, rdi
    rdx = t90;

    // 0x18093ff8e: imul rdx, rsi
    rdx = t91;

    // 0x18093ff9c: mov r8, r15
    r8 = v4053;

    // 0x18093ff9f: xor r8, rsi
    r8 = t92;

    // 0x18093ffa2: imul r8, rsi
    r8 = t93;

    // 0x18093ffa6: mov rcx, r8
    rcx = v4135;

    // 0x18093ffa9: shr rcx, 0x3c
    rcx = t94;

    // 0x18093ffad: mov rdi, r8
    rdi = v4135;

    // 0x18093ffb0: shr rdi, 0x20
    rdi = t95;

    // 0x18093ffb4: shr rdi, cl
    rdi = t96;

    // 0x18093ffb7: xor rdi, r8
    rdi = t97;

    // 0x18093ffba: imul rdi, rsi
    rdi = t98;

    // 0x18093ffbe: xor rdx, rdi
    rdx = t99;

    // 0x18093ffcb: mov r8, r15
    r8 = v4053;

    // 0x18093ffd2: xor r8, rsi
    r8 = t100;

    // 0x18093ffd5: imul r8, rsi
    r8 = t101;

    // 0x18093ffd9: mov rcx, r8
    rcx = v4204;

    // 0x18093ffdc: shr rcx, 0x3c
    rcx = t102;

    // 0x18093ffe0: mov rbx, r8
    rbx = v4204;

    // 0x18093ffe3: shr rbx, 0x20
    rbx = t103;

    // 0x18093ffe7: shr rbx, cl
    rbx = t104;

    // 0x18093fff4: xor rcx, rdx
    rcx = t105;

    // 0x18093fff7: xor rbx, r8
    rbx = t106;

    // 0x18093fffa: imul rbx, rsi
    rbx = t107;

    // 0x18093fffe: xor rbx, rdi
    rbx = t108;

    // 0x18094000b: xor rdx, rbx
    rdx = t109;

    // 0x18094000e: or rdx, rcx
    rdx = t110;

    // 0x18094001b: mov r8, r15
    r8 = v4053;

    // 0x18094001e: xor r8, rsi
    r8 = t111;

    // 0x180940021: imul r8, rsi
    r8 = t112;

    // 0x180940025: mov rcx, r8
    rcx = v4287;

    // 0x180940028: shr rcx, 0x3c
    rcx = t113;

    // 0x18094002c: mov rbx, r8
    rbx = v4287;

    // 0x18094002f: shr rbx, 0x20
    rbx = t114;

    // 0x180940033: shr rbx, cl
    rbx = t115;

    // 0x180940036: xor rbx, r8
    rbx = t116;

    // 0x180940039: imul rbx, rsi
    rbx = t117;

    // 0x18094003d: xor rbx, rdi
    rbx = t118;

    // 0x18094004a: xor rcx, rbx
    rcx = t119;

    // 0x180940050: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2871;

    // 0x180940057: or rcx, rdx
    rcx = t120;

    // 0x18094005f: sete cl
    rcx = t121;

    // 0x180940064: mov rdx, rcx
    rdx = v4365;

    // 0x180940073: or rax, rcx
    rax = v4385;

    // 0x180940076: mov rcx, rax
    rcx = v4398;

    // 0x180940087: mov r15, qword ptr [rbp - 0x28]
    r15 = v3619;

    // 0x18094008b: mov rsi, r15
    rsi = v4431;

    // 0x18094008e: or rsi, rax
    rsi = v4433;

    // 0x180940091: mov r14, qword ptr [rbp - 0x20]
    r14 = v3727;

    // 0x180940095: or rsi, r14
    rsi = v4435;

    // 0x180940098: or rsi, rcx
    rsi = v4444;

    // 0x18094009f: mov rax, rsi
    rax = v4451;

    // 0x1809400a2: or rax, rdx
    rax = v4469;

    // 0x1809400af: imul rcx, rax
    rcx = v4478;

    // 0x1809400ca: imul rcx, rax
    rcx = v4494;

    // 0x1809400db: mov rcx, r13
    rcx = v2792;

    // 0x1809400e2: imul rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x1809400f1: imul rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x18094010a: imul rax, r15
    rax = v4553;

    // 0x18094010e: mov r13, r15
    r13 = v4431;

    // 0x18094011c: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x180940124: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x18094012c: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x18094013a: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x180940153: mov rax, qword ptr [rcx + 0x138]
    rax = v2053;

    // 0x180940161: mov eax, dword ptr [rcx + 0x178]
    rax = t122;

    // 0x180940178: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2923;

    // 0x180940187: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3245;

    // 0x18094018e: mov r8, qword ptr [rbp - 0x40]
    r8 = v4053;

    // 0x1809401a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3461;

    // 0x1809401a4: xor rsi, rax
    rsi = v4695;

    // 0x1809401ab: mov rcx, rsi
    rcx = v4706;

    // 0x1809401b2: mov rdx, rsi
    rdx = v4706;

    // 0x1809401d0: mov r10, r15
    r10 = v4753;

    // 0x1809401d3: mov rax, qword ptr [rbp - 8]
    rax = v3356;

    // 0x1809401d7: sub r10, rax
    r10 = t123;

    // 0x1809401da: imul r10, r13
    r10 = v4759;

    // 0x1809401de: lea rsi, [rax + r10]
    rsi = t124;

    // 0x1809401e2: sub rdx, rsi
    rdx = t125;

    // 0x1809401ef: xor r12, r13
    r12 = t126;

    // 0x1809401f2: imul r12, r13
    r12 = t127;

    // 0x1809401f6: mov rcx, r12
    rcx = v4790;

    // 0x1809401f9: shr rcx, 0x3c
    rcx = t128;

    // 0x1809401fd: mov r11, r12
    r11 = v4790;

    // 0x180940200: shr r11, 0x20
    r11 = t129;

    // 0x180940204: shr r11, cl
    r11 = t130;

    // 0x180940211: add rax, rdx
    rax = t131;

    // 0x180940214: xor r11, r12
    r11 = t132;

    // 0x180940217: imul r11, r13
    r11 = t133;

    // 0x18094021b: xor r11, r9
    r11 = t134;

    // 0x180940222: add rsi, rax
    rsi = v4771;

    // 0x18094022f: sub rdx, rsi
    rdx = t135;

    // 0x180940237: sub r11, rsi
    r11 = t136;

    // 0x18094023a: sub r11, rdx
    r11 = v4873;

    // 0x180940247: add r13, r11
    r13 = t137;

    // 0x180940253: add rsi, r9
    rsi = v4851;

    // 0x180940260: xor r8, r12
    r8 = t138;

    // 0x180940263: imul r8, r12
    r8 = t139;

    // 0x180940267: mov rcx, r8
    rcx = v4922;

    // 0x18094026a: shr rcx, 0x3c
    rcx = t140;

    // 0x18094026e: mov r14, r8
    r14 = v4922;

    // 0x180940271: shr r14, 0x20
    r14 = t141;

    // 0x180940275: shr r14, cl
    r14 = t142;

    // 0x180940282: sub rcx, rsi
    rcx = t143;

    // 0x180940285: xor r14, r8
    r14 = t144;

    // 0x180940288: imul r14, r12
    r14 = t145;

    // 0x18094028c: xor r14, rdi
    r14 = t146;

    // 0x18094028f: sub r14, qword ptr [rbp - 8]
    r14 = t147;

    // 0x180940293: add rax, r10
    rax = v4767;

    // 0x180940296: mov rsi, r14
    rsi = v4979;

    // 0x180940299: sub rsi, rax
    rsi = t148;

    // 0x18094029c: sub rsi, rdx
    rsi = v4997;

    // 0x18094029f: sub rsi, r13
    rsi = v5005;

    // 0x1809402a2: mov r11, qword ptr [rbp - 0x38]
    r11 = v4418;

    // 0x1809402aa: sub rsi, rcx
    rsi = v5013;

    // 0x1809402b7: add rdx, rsi
    rdx = t149;

    // 0x1809402ba: add rax, qword ptr [rbp - 0x60]
    rax = t150;

    // 0x1809402be: add rax, r9
    rax = v5045;

    // 0x1809402c1: add rax, rcx
    rax = v5053;

    // 0x1809402ce: add rcx, rax
    rcx = t151;

    // 0x1809402d1: mov rax, qword ptr [rbp - 0x48]
    rax = v4365;

    // 0x1809402d9: add rcx, rdx
    rcx = v5071;

    // 0x1809402ea: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4580;

    // 0x1809402ee: imul rsi, rdi
    rsi = t152;

    // 0x1809402fc: imul rdx, rdi
    rdx = t153;

    // 0x180940300: mov r8, qword ptr [rbp - 0x20]
    r8 = v3727;

    // 0x180940304: or r8, qword ptr [rbp - 0x28]
    r8 = v3619;

    // 0x18094030c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2794;

    // 0x180940313: lea rdi, [r10 + rsi]
    rdi = t154;

    // 0x180940317: imul rdi, r8
    rdi = v5140;

    // 0x18094031b: sub rsi, rdi
    rsi = t155;

    // 0x18094031e: add rdx, rdi
    rdx = t156;

    // 0x180940321: add rbx, rsi
    rbx = v5146;

    // 0x180940324: mov r12, qword ptr [rbp - 0x88]
    r12 = v4398;

    // 0x180940339: mov r13, qword ptr [rbp - 0x50]
    r13 = v4619;

    // 0x18094033d: imul rdi, r13
    rdi = t157;

    // 0x180940341: add rdi, rsi
    rdi = t158;

    // 0x180940344: add rsi, r13
    rsi = t159;

    // 0x180940347: sub rsi, rbx
    rsi = v5192;

    // 0x18094034a: sub rdi, rbx
    rdi = v5184;

    // 0x18094034d: add rdx, rbx
    rdx = v5154;

    // 0x180940354: sub rdi, rsi
    rdi = v5208;

    // 0x180940357: add rdx, rsi
    rdx = v5216;

    // 0x18094035e: mov rbx, rax
    rbx = v5079;

    // 0x180940361: add rdx, rdi
    rdx = v5236;

    // 0x180940364: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x18094036f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3461;

    // 0x180940373: mov rax, qword ptr [rbp - 0x80]
    rax = v4593;

    // 0x180940377: sub rdx, rax
    rdx = t160;

    // 0x18094037a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5120;

    // 0x18094037e: imul rdx, rcx
    rdx = v5286;

    // 0x180940382: add rdx, rax
    rdx = t161;

    // 0x18094038f: mov r9, qword ptr [rbp - 0x98]
    r9 = v3409;

    // 0x1809403a6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2796;

    // 0x1809403ad: sub rsi, rdx
    rsi = t162;

    // 0x1809403b0: add rdi, rsi
    rdi = t163;

    // 0x1809403b7: mov rsi, r10
    rsi = v5138;

    // 0x1809403ba: sub rsi, rdx
    rsi = t164;

    // 0x1809403bd: sub rsi, rdi
    rsi = v5353;

    // 0x1809403c0: add rdi, rdx
    rdi = v5300;

    // 0x1809403c3: mov rdx, rbx
    rdx = v5248;

    // 0x1809403c6: or rdx, r11
    rdx = v5021;

    // 0x1809403cd: add rdi, rsi
    rdi = v5369;

    // 0x1809403eb: mov rax, qword ptr [rbp - 0x90]
    rax = v4606;

    // 0x1809403f2: imul r9, rax
    r9 = t165;

    // 0x180940400: imul r10, rax
    r10 = t166;

    // 0x180940411: add rsi, r10
    rsi = v5428;

    // 0x180940414: imul rsi, rcx
    rsi = v5442;

    // 0x180940418: sub r10, rsi
    r10 = t167;

    // 0x18094041b: lea rbx, [r10 + r13]
    rbx = t168;

    // 0x180940423: mov r13, r12
    r13 = v5170;

    // 0x180940426: mov rax, qword ptr [rbp - 0x40]
    rax = v4053;

    // 0x18094042a: mov edi, eax
    rdi = t169;

    // 0x18094042c: and edi, 0x3fff
    rdi = t170;

    // 0x180940432: add edi, edi
    rdi = t171;

    // 0x180940434: mov r11d, eax
    r11 = t172;

    // 0x180940437: and r11d, 0x7ffc000
    r11 = t173;

    // 0x18094043e: lea r11d, [rdi + r11*2]
    r11 = t174;

    // 0x180940442: shr eax, 0x1b
    rax = t175;

    // 0x180940445: and eax, 0xf
    rax = t176;

    // 0x18094044e: seta r12b
    r12 = t177;

    // 0x180940452: add r12d, eax
    r12 = t178;

    // 0x180940455: shl r12d, 0x1c
    r12 = t179;

    // 0x180940459: or r12d, r11d
    r12 = t180;

    // 0x180940466: imul rdi, r12
    rdi = t181;

    // 0x18094046a: lea r11, [r10 + r12]
    r11 = t182;

    // 0x18094046e: add rdi, r10
    rdi = t183;

    // 0x180940471: add rsi, r9
    rsi = t184;

    // 0x180940474: sub r11, rbx
    r11 = v5570;

    // 0x180940477: sub rdi, rbx
    rdi = v5572;

    // 0x18094047a: add rsi, rbx
    rsi = v5580;

    // 0x18094047d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4418;

    // 0x180940485: sub rdi, r11
    rdi = v5596;

    // 0x180940488: add rsi, r11
    rsi = v5604;

    // 0x18094048b: mov r11, qword ptr [rbp - 0x48]
    r11 = v4365;

    // 0x180940493: add rsi, rdi
    rsi = v5626;

    // 0x180940496: mov r12, r8
    r12 = v5258;

    // 0x1809404ae: mov r10, qword ptr [rbp - 0x30]
    r10 = v3461;

    // 0x1809404b6: mov r8, qword ptr [rbp - 0x68]
    r8 = v4451;

    // 0x1809404cc: mov rax, qword ptr [rbp - 0x50]
    rax = v4619;

    // 0x1809404d0: sub r10, rax
    r10 = t185;

    // 0x1809404d3: imul r10, rcx
    r10 = v5685;

    // 0x1809404d7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4659;

    // 0x1809404de: sub rcx, rax
    rcx = t186;

    // 0x1809404e1: sub rcx, r10
    rcx = t187;

    // 0x1809404e8: add rcx, r10
    rcx = v5693;

    // 0x1809404eb: add rax, rcx
    rax = t188;

    // 0x1809404ee: neg rcx
    rcx = t189;

    // 0x1809404f5: add rcx, rax
    rcx = v5727;

    // 0x180940500: mov rax, qword ptr [rbp - 0xc0]
    rax = v4523;

    // 0x18094050f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4538;

    // 0x180940528: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4632;

    // 0x180940537: add rax, rcx
    rax = v5794;

    // 0x18094054c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4645;

    // 0x180940553: imul rax, rcx
    rax = t190;

    // 0x18094055b: add rax, rcx
    rax = v5825;

    // 0x180940570: mov rcx, r8
    rcx = v5673;

    // 0x180940577: add rax, rdi
    rax = v5667;

    // 0x18094057e: add rcx, r9
    rcx = v5679;

    // 0x180940585: add rcx, rax
    rcx = v5862;

    // 0x18094059a: add rax, r14
    rax = t191;

    // 0x1809405a7: add rdx, qword ptr [rbp - 0x60]
    rdx = t192;

    // 0x1809405af: add rdx, rax
    rdx = v5917;

    // 0x1809405c1: imul r15, qword ptr [rbp - 0x28]
    r15 = v5948;

    // 0x1809405d8: sub r15, rax
    r15 = v5956;

    // 0x1809405ed: sub r15, rdx
    r15 = v5974;

    // 0x180940602: sub r15, rsi
    r15 = v5996;

    // 0x180940616: sub r15, rdi
    r15 = v6018;

    // 0x18094062a: add rax, qword ptr [rbp - 0xd0]
    rax = v4561;

    // 0x180940631: add rax, rdx
    rax = v6062;

    // 0x180940634: add rax, rsi
    rax = v6070;

    // 0x180940637: add rax, rdi
    rax = v6078;

    // 0x18094063a: add rax, r8
    rax = v6086;

    // 0x18094064a: add rdx, qword ptr [rbp - 8]
    rdx = t193;

    // 0x180940655: pop rbp
    rbp = v2057;

    // 0x1803ec0a0: mov rsp, r12
    rsp = v5648;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5250;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5390;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5640;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5747;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5766;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5779;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5804;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5835;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5886;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1802925d0: mov rax, rcx
    rax = v6160;

    // 0x1802925d3: mov r9, rcx
    r9 = v6160;

    // 0x1802925dd: movzx edx, dl
    rdx = t194;

    // 0x1802925ea: imul r11, rdx
    r11 = t195;

    // 0x1802925ee: movq xmm0, r11
    zmm0 = t196;

    // 0x180292600: add rcx, r8
    rcx = t197;

    // 0x180390143: pop rax
    rax = v6224;

    // 0x18039025e: pop rbx
    rbx = v6180;

    // 0x18039025f: pop rax
    rax = v6337;

    // 0x1803901b4: pop rax
    rax = v6464;

    // 0x181648933: mov rax, qword ptr [r12]
    rax = v6891;

    // 0x180b55822: mov rbp, rsp
    rbp = v6984;

    // 0x180b5582c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v6612;

    // 0x180b55834: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6188;

    // 0x180b5583c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6945;

    // 0x180b55894: seta bl
    rbx = t198;

    // 0x180b558c7: imul rax, rcx
    rax = v7052;

    // 0x180b558f9: mov r9, rcx
    r9 = v7220;

    // 0x180b5590a: mov rdx, rdi
    rdx = v7008;

    // 0x180b5590d: xor rdx, rax
    rdx = t199;

    // 0x180b55910: imul rdx, rax
    rdx = t200;

    // 0x180b55914: mov rcx, rdx
    rcx = v7246;

    // 0x180b55917: shr rcx, 0x3c
    rcx = t201;

    // 0x180b5591b: mov r11, rdx
    r11 = v7246;

    // 0x180b5591e: shr r11, 0x20
    r11 = t202;

    // 0x180b55922: shr r11, cl
    r11 = t203;

    // 0x180b55925: xor r11, rdx
    r11 = t204;

    // 0x180b55928: imul r11, rax
    r11 = t205;

    // 0x180b55936: mov rdx, rdi
    rdx = v7008;

    // 0x180b55939: mov r8, rdi
    r8 = v7008;

    // 0x180b5593c: xor rdx, rax
    rdx = t206;

    // 0x180b5593f: imul rdx, rax
    rdx = t207;

    // 0x180b55943: mov rcx, rdx
    rcx = v7299;

    // 0x180b55946: shr rcx, 0x3c
    rcx = t208;

    // 0x180b5594a: mov rdi, rdx
    rdi = v7299;

    // 0x180b5594d: shr rdi, 0x20
    rdi = t209;

    // 0x180b55951: shr rdi, cl
    rdi = t210;

    // 0x180b55954: xor rdi, rdx
    rdi = t211;

    // 0x180b55957: imul rdi, rax
    rdi = t212;

    // 0x180b5595b: xor rdi, r11
    rdi = t213;

    // 0x180b55968: xor rdx, rdi
    rdx = t214;

    // 0x180b55975: mov rdi, r8
    rdi = v7290;

    // 0x180b5597c: xor rdi, rax
    rdi = t215;

    // 0x180b5597f: imul rdi, rax
    rdi = t216;

    // 0x180b55983: mov rcx, rdi
    rcx = v7377;

    // 0x180b55986: shr rcx, 0x3c
    rcx = t217;

    // 0x180b5598a: mov r10, rdi
    r10 = v7377;

    // 0x180b5598d: shr r10, 0x20
    r10 = t218;

    // 0x180b55991: shr r10, cl
    r10 = t219;

    // 0x180b55994: xor r10, rdi
    r10 = t220;

    // 0x180b55997: imul r10, rax
    r10 = t221;

    // 0x180b5599b: xor r10, r11
    r10 = t222;

    // 0x180b559a8: xor rcx, r10
    rcx = t223;

    // 0x180b559ad: or rcx, rdx
    rcx = t224;

    // 0x180b559b0: sete al
    rax = t225;

    // 0x180b559bd: mov rdi, r8
    rdi = v7290;

    // 0x180b559c0: xor rdi, rdx
    rdi = t226;

    // 0x180b559c3: imul rdi, rdx
    rdi = t227;

    // 0x180b559c7: mov rcx, rdi
    rcx = v7460;

    // 0x180b559ca: shr rcx, 0x3c
    rcx = t228;

    // 0x180b559ce: mov r10, rdi
    r10 = v7460;

    // 0x180b559d1: shr r10, 0x20
    r10 = t229;

    // 0x180b559d5: shr r10, cl
    r10 = t230;

    // 0x180b559d8: xor r10, rdi
    r10 = t231;

    // 0x180b559db: imul r10, rdx
    r10 = t232;

    // 0x180b559df: xor r10, r11
    r10 = t233;

    // 0x180b559f2: sete r8b
    r8 = t234;

    // 0x180b559f6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6263;

    // 0x180b55a08: mov r14, rcx
    r14 = v7526;

    // 0x180b55a0b: mov rdx, rcx
    rdx = v7526;

    // 0x180b55a15: mov rcx, r14
    rcx = v7541;

    // 0x180b55a1c: mov r13, r14
    r13 = v7541;

    // 0x180b55a26: and r8d, eax
    r8 = t235;

    // 0x180b55a3a: mov r14, rdx
    r14 = v7532;

    // 0x180b55a44: mov rcx, r14
    rcx = v7600;

    // 0x180b55a4b: mov rax, r14
    rax = v7600;

    // 0x180b55a69: mov r14, rdx
    r14 = v7532;

    // 0x180b55a77: mov rcx, r14
    rcx = v7669;

    // 0x180b55a7e: mov r15, r14
    r15 = v7669;

    // 0x180b55abc: mov r14, rdx
    r14 = v7532;

    // 0x180b55ac6: mov rcx, r14
    rcx = v7754;

    // 0x180b55acd: mov r15, r14
    r15 = v7754;

    // 0x180b55b02: mov rdx, qword ptr [rbp - 8]
    rdx = v7010;

    // 0x180b55b10: or rax, rcx
    rax = v7824;

    // 0x180b55b1a: or rbx, rax
    rbx = v7201;

    // 0x180b55b27: imul rax, rbx
    rax = v7882;

    // 0x180b55b38: imul rcx, qword ptr [r12 + 0x138]
    rcx = v6192;

    // 0x180b55b52: imul rax, r8
    rax = t236;

    // 0x180b55b56: add rax, qword ptr [r12 + 0x50]
    rax = t237;

    // 0x180b55b62: mov rax, qword ptr [r12]
    rax = v6924;

    // 0x180b55b6d: mov rax, qword ptr [r12 + 8]
    rax = v6146;

    // 0x180b55b8b: mov rax, qword ptr [r12 + 0x38]
    rax = v6152;

    // 0x180b55b94: mov rax, qword ptr [r12 + 0x78]
    rax = v6253;

    // 0x180b55ba0: mov rax, qword ptr [r12 + 0x80]
    rax = v6232;

    // 0x180b55baf: mov rax, qword ptr [r12 + 0xb8]
    rax = v6172;

    // 0x180b55bbe: mov rax, qword ptr [r12 + 0xf0]
    rax = v6461;

    // 0x180b55beb: mov rax, qword ptr [r12 + 0x170]
    rax = v6625;

    // 0x180b55bf7: mov rax, qword ptr [r12 + 0x180]
    rax = v6236;

    // 0x180b55c06: mov rax, qword ptr [r12 + 0x188]
    rax = t238;

    // 0x180b55c15: mov r9, qword ptr [r12 + 0xa0]
    r9 = v6168;

    // 0x180b55c27: mov rdi, qword ptr [rax + rsi]
    rdi = v4645;

    // 0x180b55c38: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7006;

    // 0x180b55c64: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7290;

    // 0x180b55c68: xor rsi, rax
    rsi = t239;

    // 0x180b55c6b: imul rsi, rax
    rsi = t240;

    // 0x180b55c6f: mov rcx, rsi
    rcx = v8187;

    // 0x180b55c72: shr rcx, 0x3c
    rcx = t241;

    // 0x180b55c76: mov r10, rsi
    r10 = v8187;

    // 0x180b55c79: shr r10, 0x20
    r10 = t242;

    // 0x180b55c7d: shr r10, cl
    r10 = t243;

    // 0x180b55c80: xor r10, rsi
    r10 = t244;

    // 0x180b55c83: imul r10, rax
    r10 = t245;

    // 0x180b55c87: xor r10, r11
    r10 = t246;

    // 0x180b55c94: add r11, r10
    r11 = t247;

    // 0x180b55ca1: mov r10, rdi
    r10 = v8124;

    // 0x180b55ca4: xor r10, rsi
    r10 = t248;

    // 0x180b55ca7: imul r10, rsi
    r10 = t249;

    // 0x180b55cab: mov rcx, r10
    rcx = v8255;

    // 0x180b55cae: shr rcx, 0x3c
    rcx = t250;

    // 0x180b55cb2: mov rdx, r10
    rdx = v8255;

    // 0x180b55cb5: shr rdx, 0x20
    rdx = t251;

    // 0x180b55cb9: shr rdx, cl
    rdx = t252;

    // 0x180b55cc6: mov r14, rdi
    r14 = v8124;

    // 0x180b55cc9: xor r14, rbx
    r14 = t253;

    // 0x180b55ccc: imul r14, rbx
    r14 = t254;

    // 0x180b55cd0: mov rcx, r14
    rcx = v8295;

    // 0x180b55cd3: shr rcx, 0x3c
    rcx = t255;

    // 0x180b55cd7: mov r15, r14
    r15 = v8295;

    // 0x180b55cda: shr r15, 0x20
    r15 = t256;

    // 0x180b55cde: shr r15, cl
    r15 = t257;

    // 0x180b55ce1: xor rdx, r10
    rdx = t258;

    // 0x180b55ce4: imul rdx, rsi
    rdx = t259;

    // 0x180b55ce8: xor r15, r14
    r15 = t260;

    // 0x180b55ceb: imul r15, rbx
    r15 = t261;

    // 0x180b55cef: xor r15, rdx
    r15 = t262;

    // 0x180b55cfc: xor r10, r15
    r10 = t263;

    // 0x180b55d09: mov rbx, rdi
    rbx = v8124;

    // 0x180b55d0c: xor rbx, rsi
    rbx = t264;

    // 0x180b55d0f: imul rbx, rsi
    rbx = t265;

    // 0x180b55d13: mov rcx, rbx
    rcx = v8373;

    // 0x180b55d16: shr rcx, 0x3c
    rcx = t266;

    // 0x180b55d1a: mov r14, rbx
    r14 = v8373;

    // 0x180b55d1d: shr r14, 0x20
    r14 = t267;

    // 0x180b55d21: shr r14, cl
    r14 = t268;

    // 0x180b55d24: xor r14, rbx
    r14 = t269;

    // 0x180b55d27: imul r14, rsi
    r14 = t270;

    // 0x180b55d2b: xor r14, rdx
    r14 = t271;

    // 0x180b55d38: xor rcx, r14
    rcx = t272;

    // 0x180b55d3f: mov rbx, r8
    rbx = v7571;

    // 0x180b55d42: mov rax, qword ptr [rbp - 0x90]
    rax = v8016;

    // 0x180b55d49: imul rbx, rax
    rbx = t273;

    // 0x180b55d61: imul rsi, rax
    rsi = t274;

    // 0x180b55d6f: mov rax, rbx
    rax = v8444;

    // 0x180b55d72: imul rax, r14
    rax = t275;

    // 0x180b55d7d: add rsi, rax
    rsi = t276;

    // 0x180b55d87: add r9, rsi
    r9 = t277;

    // 0x180b55d91: mov rax, qword ptr [rbp - 0x50]
    rax = v8157;

    // 0x180b55d9e: imul r11, r8
    r11 = t278;

    // 0x180b55da2: mov r15, qword ptr [rbp - 8]
    r15 = v7010;

    // 0x180b55dc5: sub rsi, r11
    rsi = t279;

    // 0x180b55dc8: imul rsi, rax
    rsi = v8578;

    // 0x180b55dcc: or rcx, r10
    rcx = t280;

    // 0x180b55dcf: sete bl
    rbx = t281;

    // 0x180b55ddc: mov r9, rdi
    r9 = v8124;

    // 0x180b55de6: mov rax, rdi
    rax = v8124;

    // 0x180b55de9: xor rax, r10
    rax = t282;

    // 0x180b55dec: imul rax, r10
    rax = t283;

    // 0x180b55df0: mov rcx, rax
    rcx = v8623;

    // 0x180b55df3: shr rcx, 0x3c
    rcx = t284;

    // 0x180b55df7: mov r14, rax
    r14 = v8623;

    // 0x180b55dfa: shr r14, 0x20
    r14 = t285;

    // 0x180b55dfe: shr r14, cl
    r14 = t286;

    // 0x180b55e01: xor r14, rax
    r14 = t287;

    // 0x180b55e04: imul r14, r10
    r14 = t288;

    // 0x180b55e08: and r8b, bl
    r8 = t289;

    // 0x180b55e0b: xor r14, rdx
    r14 = t290;

    // 0x180b55e20: sete cl
    rcx = t291;

    // 0x180b55e23: movzx eax, r8b
    rax = t292;

    // 0x180b55e27: and ecx, eax
    rcx = t293;

    // 0x180b55e29: mov rdi, rcx
    rdi = v8696;

    // 0x180b55e3a: xor r9, rax
    r9 = t294;

    // 0x180b55e3d: imul r9, rax
    r9 = t295;

    // 0x180b55e41: mov rcx, r9
    rcx = v8725;

    // 0x180b55e44: shr rcx, 0x3c
    rcx = t296;

    // 0x180b55e48: mov r10, r9
    r10 = v8725;

    // 0x180b55e4b: shr r10, 0x20
    r10 = t297;

    // 0x180b55e4f: shr r10, cl
    r10 = t298;

    // 0x180b55e52: xor r10, r9
    r10 = t299;

    // 0x180b55e55: imul r10, rax
    r10 = t300;

    // 0x180b55e59: xor r10, rdx
    r10 = t301;

    // 0x180b55e5c: add rsi, r11
    rsi = t302;

    // 0x180b55e5f: sub r10, rsi
    r10 = t303;

    // 0x180b55e6c: add r11, r10
    r11 = t304;

    // 0x180b55e6f: imul r11, rdi
    r11 = t305;

    // 0x180b55e73: add r11, rsi
    r11 = t306;

    // 0x180b55e80: mov r8, qword ptr [rbp - 0x78]
    r8 = v8081;

    // 0x180b55e84: mov r10, r8
    r10 = v8812;

    // 0x180b55e87: xor r10, r9
    r10 = t307;

    // 0x180b55e8a: imul r10, r9
    r10 = t308;

    // 0x180b55e8e: mov rcx, r10
    rcx = v8823;

    // 0x180b55e91: shr rcx, 0x3c
    rcx = t309;

    // 0x180b55e95: mov rax, r10
    rax = v8823;

    // 0x180b55e98: shr rax, 0x20
    rax = t310;

    // 0x180b55e9c: shr rax, cl
    rax = t311;

    // 0x180b55ea9: mov rbx, r8
    rbx = v8812;

    // 0x180b55eac: xor rbx, rdx
    rbx = t312;

    // 0x180b55eaf: imul rbx, rdx
    rbx = t313;

    // 0x180b55eb3: mov rcx, rbx
    rcx = v8863;

    // 0x180b55eb6: shr rcx, 0x3c
    rcx = t314;

    // 0x180b55eba: mov rsi, rbx
    rsi = v8863;

    // 0x180b55ebd: shr rsi, 0x20
    rsi = t315;

    // 0x180b55ec1: shr rsi, cl
    rsi = t316;

    // 0x180b55ec4: xor rax, r10
    rax = t317;

    // 0x180b55ec7: imul rax, r9
    rax = t318;

    // 0x180b55ecb: xor rsi, rbx
    rsi = t319;

    // 0x180b55ece: imul rsi, rdx
    rsi = t320;

    // 0x180b55ed2: xor rax, rsi
    rax = t321;

    // 0x180b55edf: xor r9, rax
    r9 = t322;

    // 0x180b55eec: mov rdx, r8
    rdx = v8812;

    // 0x180b55eef: xor rdx, rax
    rdx = t323;

    // 0x180b55ef2: imul rdx, rax
    rdx = t324;

    // 0x180b55ef6: mov rcx, rdx
    rcx = v8941;

    // 0x180b55ef9: shr rcx, 0x3c
    rcx = t325;

    // 0x180b55efd: mov r10, rdx
    r10 = v8941;

    // 0x180b55f00: shr r10, 0x20
    r10 = t326;

    // 0x180b55f04: shr r10, cl
    r10 = t327;

    // 0x180b55f07: xor r10, rdx
    r10 = t328;

    // 0x180b55f0a: imul r10, rax
    r10 = t329;

    // 0x180b55f0e: xor r10, rsi
    r10 = t330;

    // 0x180b55f1b: xor rcx, r10
    rcx = t331;

    // 0x180b55f21: mov dil, byte ptr [rbp - 0x48]
    rdi = t332;

    // 0x180b55f32: sub rax, r11
    rax = t333;

    // 0x180b55f3c: imul rax, rdx
    rax = v9010;

    // 0x180b55f40: or rcx, r9
    rcx = t334;

    // 0x180b55f43: sete dl
    rdx = t335;

    // 0x180b55f50: mov r10, r8
    r10 = v8812;

    // 0x180b55f53: xor r10, r9
    r10 = t336;

    // 0x180b55f56: imul r10, r9
    r10 = t337;

    // 0x180b55f5a: mov rcx, r10
    rcx = v9055;

    // 0x180b55f5d: shr rcx, 0x3c
    rcx = t338;

    // 0x180b55f61: mov rbx, r10
    rbx = v9055;

    // 0x180b55f64: shr rbx, 0x20
    rbx = t339;

    // 0x180b55f68: shr rbx, cl
    rbx = t340;

    // 0x180b55f6b: xor rbx, r10
    rbx = t341;

    // 0x180b55f6e: imul rbx, r9
    rbx = t342;

    // 0x180b55f72: and dl, dil
    rdx = t343;

    // 0x180b55f75: xor rbx, rsi
    rbx = t344;

    // 0x180b55f8b: sete r14b
    r14 = t345;

    // 0x180b55f8f: movzx ecx, dl
    rcx = t346;

    // 0x180b55f92: and r14d, ecx
    r14 = t347;

    // 0x180b55f9f: xor r8, rdx
    r8 = t348;

    // 0x180b55fa2: imul r8, rdx
    r8 = t349;

    // 0x180b55fa6: mov rcx, r8
    rcx = v9144;

    // 0x180b55fa9: shr rcx, 0x3c
    rcx = t350;

    // 0x180b55fad: mov r9, r8
    r9 = v9144;

    // 0x180b55fb0: shr r9, 0x20
    r9 = t351;

    // 0x180b55fb4: shr r9, cl
    r9 = t352;

    // 0x180b55fb7: xor r9, r8
    r9 = t353;

    // 0x180b55fba: imul r9, rdx
    r9 = t354;

    // 0x180b55fbe: xor r9, rsi
    r9 = t355;

    // 0x180b55fc1: sub r9, r11
    r9 = t356;

    // 0x180b55fc4: sub r9, rax
    r9 = t357;

    // 0x180b55fd1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7532;

    // 0x180b55fdc: mov rcx, rdi
    rcx = v9218;

    // 0x180b55fe3: mov rsi, rdi
    rsi = v9218;

    // 0x180b55ff7: add rcx, r9
    rcx = t358;

    // 0x180b56004: imul rcx, r14
    rcx = t359;

    // 0x180b56008: lea rdx, [rax + rcx]
    rdx = t360;

    // 0x180b5600c: add rdx, r11
    rdx = t361;

    // 0x180b5600f: sub rsi, r11
    rsi = t362;

    // 0x180b56012: sub rsi, rax
    rsi = t363;

    // 0x180b56015: sub rsi, rcx
    rsi = t364;

    // 0x180b56018: mov r9, qword ptr [rbp - 0x20]
    r9 = v7220;

    // 0x180b5602c: sub rcx, rdx
    rcx = t365;

    // 0x180b56036: mov r11, rax
    r11 = v9334;

    // 0x180b56039: sub rsi, rcx
    rsi = v9305;

    // 0x180b56046: add rax, rsi
    rax = t366;

    // 0x180b56049: add rdx, qword ptr [rbp - 0xa8]
    rdx = t367;

    // 0x180b56050: add rdx, rcx
    rdx = v9360;

    // 0x180b5605d: add rcx, rdx
    rcx = t368;

    // 0x180b56060: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7824;

    // 0x180b56068: add rcx, rax
    rcx = v9378;

    // 0x180b5607c: mov r8, r15
    r8 = v8550;

    // 0x180b5607f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7006;

    // 0x180b56083: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7951;

    // 0x180b5608a: sub rcx, rdi
    rcx = t369;

    // 0x180b5608d: sub rcx, rax
    rcx = t370;

    // 0x180b56090: mov rdx, rcx
    rdx = v9434;

    // 0x180b5609d: add rcx, rdx
    rcx = t371;

    // 0x180b560a0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7077;

    // 0x180b560a4: or rdx, r11
    rdx = v9340;

    // 0x180b560a7: mov r15, r11
    r15 = v9340;

    // 0x180b560b1: or rdx, r14
    rdx = v9128;

    // 0x180b560b8: or rdx, qword ptr [rbp - 0xc8]
    rdx = v9476;

    // 0x180b560bf: imul rdx, rcx
    rdx = t372;

    // 0x180b560c3: mov r10, rdx
    r10 = v9501;

    // 0x180b560d6: mov rdx, r9
    rdx = v9313;

    // 0x180b560de: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7964;

    // 0x180b560e2: mov rax, rdi
    rax = v9541;

    // 0x180b560e9: mov r8, rdx
    r8 = v9534;

    // 0x180b5610b: mov r9, qword ptr [rbp - 0x38]
    r9 = v7977;

    // 0x180b56117: add r13, rdx
    r13 = v9571;

    // 0x180b5611a: add r13, rsi
    r13 = v9564;

    // 0x180b5611d: add r10, rcx
    r10 = t373;

    // 0x180b56124: add rax, rdi
    rax = v9541;

    // 0x180b5613c: mov r10, qword ptr [rbp - 0x40]
    r10 = v7990;

    // 0x180b56140: imul rdi, r10
    rdi = t374;

    // 0x180b56144: mov r9, qword ptr [rbp - 0x70]
    r9 = v7571;

    // 0x180b56148: mov r8, r9
    r8 = v9657;

    // 0x180b5614b: imul r8, r10
    r8 = t375;

    // 0x180b56159: mov rax, r8
    rax = v9661;

    // 0x180b5615c: imul rax, rsi
    rax = t376;

    // 0x180b56160: add rax, rdi
    rax = t377;

    // 0x180b56163: imul r8, rdx
    r8 = t378;

    // 0x180b5616b: imul rdx, r10
    rdx = t379;

    // 0x180b5616f: mov r11, qword ptr [rbp - 0x88]
    r11 = v8042;

    // 0x180b56176: lea rdi, [rdx + r11]
    rdi = t380;

    // 0x180b5617a: add rdx, rcx
    rdx = t381;

    // 0x180b5617d: imul r10, rsi
    r10 = t382;

    // 0x180b56185: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8696;

    // 0x180b56189: or rcx, qword ptr [rbp - 0xa0]
    rcx = t383;

    // 0x180b56194: add rdi, r8
    rdi = t384;

    // 0x180b56197: imul rdi, rcx
    rdi = t385;

    // 0x180b5619b: add rax, rdi
    rax = t386;

    // 0x180b5619e: add rdx, r8
    rdx = t387;

    // 0x180b561a1: sub rdx, rdi
    rdx = t388;

    // 0x180b561a4: sub r8, rdi
    r8 = t389;

    // 0x180b561a7: add r8, r10
    r8 = t390;

    // 0x180b561aa: imul rdx, qword ptr [rbp - 0x68]
    rdx = v9766;

    // 0x180b561af: add rax, rdx
    rax = t391;

    // 0x180b561b2: sub r8, rdx
    r8 = t392;

    // 0x180b561b5: or rbx, r15
    rbx = v9463;

    // 0x180b561b8: or rbx, r14
    rbx = v9128;

    // 0x180b561bf: imul r8, rbx
    r8 = t393;

    // 0x180b561c3: add r8, rax
    r8 = t394;

    // 0x180b561d3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8003;

    // 0x180b561da: imul rax, rdx
    rax = t395;

    // 0x180b561de: mov r10, r9
    r10 = v9657;

    // 0x180b561e1: imul r10, rdx
    r10 = t396;

    // 0x180b561ef: mov r12, r10
    r12 = v9864;

    // 0x180b561f2: imul r12, rcx
    r12 = t397;

    // 0x180b561f6: add r12, rax
    r12 = t398;

    // 0x180b561fd: imul rax, rdx
    rax = t399;

    // 0x180b5620a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8029;

    // 0x180b56211: mov esi, ecx
    rsi = t400;

    // 0x180b56213: and esi, ebx
    rsi = t401;

    // 0x180b56215: mov rdx, r11
    rdx = v9691;

    // 0x180b56218: lea r9d, [r11 + rcx]
    r9 = t402;

    // 0x180b5621c: and r9d, ebx
    r9 = t403;

    // 0x180b5621f: mov rax, rcx
    rax = v9903;

    // 0x180b56222: mov r11, rcx
    r11 = v9903;

    // 0x180b56225: shr rax, 0x1e
    rax = t404;

    // 0x180b56229: mov r14d, eax
    r14 = t405;

    // 0x180b5622c: and r14d, ebx
    r14 = t406;

    // 0x180b5622f: mov rcx, rdx
    rcx = v9916;

    // 0x180b56232: shr rcx, 0x1e
    rcx = t407;

    // 0x180b5623b: seta dl
    rdx = t408;

    // 0x180b56245: mov r15, qword ptr [rbp - 0x50]
    r15 = v8531;

    // 0x180b56249: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7290;

    // 0x180b56251: add ecx, edx
    rcx = t409;

    // 0x180b56253: add eax, ecx
    rax = t410;

    // 0x180b56255: and ebx, eax
    rbx = t411;

    // 0x180b56257: shl rax, 0x1e
    rax = t412;

    // 0x180b5625b: or r9, rax
    r9 = t413;

    // 0x180b5625e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8042;

    // 0x180b56265: mov rax, rsi
    rax = v10027;

    // 0x180b56268: shr rax, 0x3c
    rax = t414;

    // 0x180b5626c: shr r11, 0x3c
    r11 = t415;

    // 0x180b56270: add r11b, al
    r11 = t416;

    // 0x180b56276: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9392;

    // 0x180b5627a: mov r15, qword ptr [rbp - 0x38]
    r15 = v6887;

    // 0x180b56281: mov rax, qword ptr [rbp - 0x58]
    rax = v9601;

    // 0x180b5628d: mov rax, qword ptr [rbp - 0x18]
    rax = v9620;

    // 0x180b56299: seta al
    rax = t417;

    // 0x180b562a2: sete cl
    rcx = t418;

    // 0x180b562a5: and dl, cl
    rdx = t419;

    // 0x180b562a7: or dl, al
    rdx = t420;

    // 0x180b562a9: add dl, r11b
    rdx = t421;

    // 0x180b562b6: and rcx, r9
    rcx = t422;

    // 0x180b562b9: movzx eax, dl
    rax = t423;

    // 0x180b562bc: shl rax, 0x3c
    rax = t424;

    // 0x180b562c0: add rcx, rax
    rcx = t425;

    // 0x180b562cd: imul r10, rax
    r10 = t426;

    // 0x180b562d1: mov eax, esi
    rax = t427;

    // 0x180b562d3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9886;

    // 0x180b562d7: add rdx, r10
    rdx = t428;

    // 0x180b562da: add rcx, rdx
    rcx = t429;

    // 0x180b562dd: add rax, rdx
    rax = t430;

    // 0x180b562e0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8003;

    // 0x180b562f1: imul rdx, rsi
    rdx = t431;

    // 0x180b562f5: mov r11, qword ptr [rbp - 8]
    r11 = v9720;

    // 0x180b562f9: imul rcx, r11
    rcx = t432;

    // 0x180b562fd: add r12, rcx
    r12 = t433;

    // 0x180b56300: sub rax, rcx
    rax = t434;

    // 0x180b56303: sub r10, rcx
    r10 = t435;

    // 0x180b56306: add r10, rdx
    r10 = t436;

    // 0x180b56309: mov r8, qword ptr [rbp - 0x68]
    r8 = v9018;

    // 0x180b5630d: imul rax, r8
    rax = v10242;

    // 0x180b56311: add r12, rax
    r12 = t437;

    // 0x180b56314: sub r10, rax
    r10 = t438;

    // 0x180b56317: mov r9, qword ptr [rbp - 0x40]
    r9 = v9817;

    // 0x180b5631b: imul r10, r9
    r10 = t439;

    // 0x180b5631f: add r10, r12
    r10 = t440;

    // 0x180b56333: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8016;

    // 0x180b5633a: imul rax, rdx
    rax = t441;

    // 0x180b5633e: mov rcx, rax
    rcx = v10324;

    // 0x180b56341: mov rax, qword ptr [rbp - 0xd8]
    rax = v8444;

    // 0x180b56352: imul rax, rsi
    rax = t442;

    // 0x180b56356: add rax, rcx
    rax = t443;

    // 0x180b56359: mov rcx, rax
    rcx = v10338;

    // 0x180b5635c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8491;

    // 0x180b56363: add rdi, qword ptr [rbp - 0xd0]
    rdi = t444;

    // 0x180b5636a: imul rdi, r11
    rdi = t445;

    // 0x180b5636e: imul rdx, rsi
    rdx = t446;

    // 0x180b56372: mov rsi, rdx
    rsi = v10362;

    // 0x180b56375: add rcx, rdi
    rcx = t447;

    // 0x180b56378: mov rax, qword ptr [rbp - 0xe8]
    rax = v8510;

    // 0x180b5637f: sub rax, rdi
    rax = t448;

    // 0x180b56382: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8476;

    // 0x180b56389: sub rdx, rdi
    rdx = t449;

    // 0x180b5638c: add rdx, rsi
    rdx = t450;

    // 0x180b5638f: imul rax, r8
    rax = v10378;

    // 0x180b56393: mov r10, r8
    r10 = v10266;

    // 0x180b56396: add rcx, rax
    rcx = t451;

    // 0x180b56399: sub rdx, rax
    rdx = t452;

    // 0x180b5639c: imul rdx, r9
    rdx = t453;

    // 0x180b563a0: add rdx, rcx
    rdx = t454;

    // 0x180b563aa: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9340;

    // 0x180b563b1: mov rax, r9
    rax = v10449;

    // 0x180b563b4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7290;

    // 0x180b563ca: add rcx, rsi
    rcx = v10453;

    // 0x180b563d7: imul rdx, rsi
    rdx = t455;

    // 0x180b563e9: add rsi, rdx
    rsi = v10475;

    // 0x180b563ec: mov r14, qword ptr [rbp - 0x80]
    r14 = v7824;

    // 0x180b563f4: add rsi, rcx
    rsi = v10465;

    // 0x180b563fe: mov r8, qword ptr [rbp - 0x100]
    r8 = v8055;

    // 0x180b56405: mov rax, r8
    rax = v10518;

    // 0x180b56408: mov r12, qword ptr [rbp - 0x20]
    r12 = v9534;

    // 0x180b5642b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8068;

    // 0x180b5643a: add rsi, rdx
    rsi = v10537;

    // 0x180b5643d: add rsi, rcx
    rsi = v10530;

    // 0x180b56440: add rax, r8
    rax = v10518;

    // 0x180b56446: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7898;

    // 0x180b56462: mov rax, r9
    rax = v10449;

    // 0x180b56465: mov r11, r9
    r11 = v10449;

    // 0x180b56468: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8081;

    // 0x180b5647e: add rdx, rcx
    rdx = v10622;

    // 0x180b5648b: imul rsi, rcx
    rsi = t456;

    // 0x180b5649d: add rcx, rsi
    rcx = v10644;

    // 0x180b564a4: add rcx, rdx
    rcx = v10634;

    // 0x180b564a7: mov r9, qword ptr [rbp - 0x118]
    r9 = v8094;

    // 0x180b564ae: mov rax, r9
    rax = v10674;

    // 0x180b564d0: mov r8, qword ptr [rbp - 0x120]
    r8 = v8107;

    // 0x180b564d7: imul rdi, r8
    rdi = t457;

    // 0x180b564df: add rdi, rdx
    rdi = v10691;

    // 0x180b564e2: add rdi, rsi
    rdi = v10684;

    // 0x180b564e5: add rax, r9
    rax = v10674;

    // 0x180b564e8: adc rdi, r8
    rdi = t458;

    // 0x180b5651f: add rax, rcx
    rax = v10772;

    // 0x180b56533: imul rcx, qword ptr [rbp - 0x70]
    rcx = t459;

    // 0x180b56542: add rax, rcx
    rax = t460;

    // 0x180b56545: imul rax, qword ptr [rbp - 0xa0]
    rax = v10813;

    // 0x180b5654d: sub rcx, rax
    rcx = t461;

    // 0x180b5655a: add rdx, rcx
    rdx = t462;

    // 0x180b5655d: imul rdx, qword ptr [rbp - 0x10]
    rdx = t463;

    // 0x180b56562: sub rcx, rdx
    rcx = t464;

    // 0x180b5656f: add rsi, rcx
    rsi = t465;

    // 0x180b56572: imul rsi, r10
    rsi = v10857;

    // 0x180b56576: sub rcx, rsi
    rcx = t466;

    // 0x180b56583: add rdi, rcx
    rdi = t467;

    // 0x180b56586: imul rdi, qword ptr [rbp - 0x48]
    rdi = t468;

    // 0x180b5658b: sub rcx, rdi
    rcx = t469;

    // 0x180b56598: add r8, rcx
    r8 = t470;

    // 0x180b5659f: sub rcx, r8
    rcx = v10891;

    // 0x180b565ac: add r9, rcx
    r9 = t471;

    // 0x180b565b3: add rax, qword ptr [rbp - 0x128]
    rax = t472;

    // 0x180b565ba: add rax, rdx
    rax = t473;

    // 0x180b565bd: add rax, rsi
    rax = t474;

    // 0x180b565c0: add rax, rdi
    rax = t475;

    // 0x180b565c3: add rax, r8
    rax = v10959;

    // 0x180b565c6: add rax, r9
    rax = v10967;

    // 0x180b565d3: add rcx, rax
    rcx = t476;

    // 0x180b565d6: add rcx, rbx
    rcx = t477;

    // 0x180b565d9: mov r12, r15
    r12 = v10063;

    // 0x180b565e3: pop rbp
    rbp = v6202;

    // 0x1803df79b: mov rsp, r12
    rsp = v11001;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10076;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9839;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10294;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10430;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6236;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6168;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6172;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6263;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6461;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6182;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10499;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10583;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10666;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6202;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t478;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6228;

    // 0x1803df7ab: call qword ptr [rip - 0xd5509]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t486;
    *(uint8_t*)0x7fff001fee7e = t487;
    *(uint8_t*)0x7fff001fee7d = t488;
    *(uint8_t*)0x7fff001fee7c = t489;
    *(uint8_t*)0x7fff001fee7b = t490;
    *(uint8_t*)0x7fff001fee7a = t491;
    *(uint8_t*)0x7fff001fee79 = t492;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t500;
    *(uint8_t*)0x7fff001feebe = t501;
    *(uint8_t*)0x7fff001feebd = t502;
    *(uint8_t*)0x7fff001feebc = t503;
    *(uint8_t*)0x7fff001feebb = t504;
    *(uint8_t*)0x7fff001feeba = t505;
    *(uint8_t*)0x7fff001feeb9 = t506;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t507;
    *(uint8_t*)0x7fff001feec6 = t508;
    *(uint8_t*)0x7fff001feec5 = t509;
    *(uint8_t*)0x7fff001feec4 = t510;
    *(uint8_t*)0x7fff001feec3 = t511;
    *(uint8_t*)0x7fff001feec2 = t512;
    *(uint8_t*)0x7fff001feec1 = t513;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t514;
    *(uint8_t*)0x7fff001feee6 = t515;
    *(uint8_t*)0x7fff001feee5 = t516;
    *(uint8_t*)0x7fff001feee4 = t517;
    *(uint8_t*)0x7fff001feee3 = t518;
    *(uint8_t*)0x7fff001feee2 = t519;
    *(uint8_t*)0x7fff001feee1 = t520;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t521;
    *(uint8_t*)0x7fff001feefe = t522;
    *(uint8_t*)0x7fff001feefd = t523;
    *(uint8_t*)0x7fff001feefc = t524;
    *(uint8_t*)0x7fff001feefb = t525;
    *(uint8_t*)0x7fff001feefa = t526;
    *(uint8_t*)0x7fff001feef9 = t527;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t528;
    *(uint8_t*)0x7fff001fef0e = t529;
    *(uint8_t*)0x7fff001fef0d = t530;
    *(uint8_t*)0x7fff001fef0c = t531;
    *(uint8_t*)0x7fff001fef0b = t532;
    *(uint8_t*)0x7fff001fef0a = t533;
    *(uint8_t*)0x7fff001fef09 = t534;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t549;
    *(uint8_t*)0x7fff001fef7e = t550;
    *(uint8_t*)0x7fff001fef7d = t551;
    *(uint8_t*)0x7fff001fef7c = t552;
    *(uint8_t*)0x7fff001fef7b = t553;
    *(uint8_t*)0x7fff001fef7a = t554;
    *(uint8_t*)0x7fff001fef79 = t555;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t556;
    *(uint8_t*)0x7fff001fefbe = t557;
    *(uint8_t*)0x7fff001fefbd = t558;
    *(uint8_t*)0x7fff001fefbc = t559;
    *(uint8_t*)0x7fff001fefbb = t560;
    *(uint8_t*)0x7fff001fefba = t561;
    *(uint8_t*)0x7fff001fefb9 = t562;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ee855: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021a40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180021a51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18093fb00: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18093fb36: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v2796;

    // 0x18093fb66: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbc8b438e5c02cdfa;

    // 0x18093fb79: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd0eec8840de828e;

    // 0x18093fb89: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd0eec8840de828d;

    // 0x18093fb95: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x18093fba3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x18093fc71: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x18093fcb8: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3245;

    // 0x18093fd01: cmp r10, rax
    *(bytes<0>*)<sym> = t570;

    // 0x18093fd0c: and ecx, edi
    *(bytes<0>*)<sym> = t571;

    // 0x18093fd12: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t572;
    *(uint8_t*)0x7fff001fee2e = t573;
    *(uint8_t*)0x7fff001fee2d = t574;
    *(uint8_t*)0x7fff001fee2c = t575;
    *(uint8_t*)0x7fff001fee2b = t576;
    *(uint8_t*)0x7fff001fee2a = t577;
    *(uint8_t*)0x7fff001fee29 = t578;
    *(uint64_t*)0x7fff001fee28 = v3356;

    // 0x18093fd1d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t579;
    *(uint8_t*)0x7fff001fedd6 = t580;
    *(uint8_t*)0x7fff001fedd5 = t581;
    *(uint8_t*)0x7fff001fedd4 = t582;
    *(uint8_t*)0x7fff001fedd3 = t583;
    *(uint8_t*)0x7fff001fedd2 = t584;
    *(uint8_t*)0x7fff001fedd1 = t585;
    *(uint64_t*)0x7fff001fedd0 = v3373;

    // 0x18093fd2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x149d1c26a6222140;

    // 0x18093fdb9: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3461;

    // 0x18093fdf4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3619;

    // 0x18093fe39: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x14df051055d9bb30;

    // 0x18093fe49: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3727;

    // 0x18093fefc: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3409;

    // 0x18093ff49: cmp r8, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x18093ff87: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4093;

    // 0x18093ffce: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v4053;

    // 0x180940067: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4365;

    // 0x18094006f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4385;

    // 0x180940079: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4398;

    // 0x180940083: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4418;

    // 0x18094009b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4451;

    // 0x1809400de: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1809400ea: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t594;
    *(uint8_t*)0x7fff001fed76 = t595;
    *(uint8_t*)0x7fff001fed75 = t596;
    *(uint8_t*)0x7fff001fed74 = t597;
    *(uint8_t*)0x7fff001fed73 = t598;
    *(uint8_t*)0x7fff001fed72 = t599;
    *(uint8_t*)0x7fff001fed71 = t600;
    *(uint64_t*)0x7fff001fed70 = v4523;

    // 0x1809400f9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t601;
    *(uint8_t*)0x7fff001fed7e = t602;
    *(uint8_t*)0x7fff001fed7d = t603;
    *(uint8_t*)0x7fff001fed7c = t604;
    *(uint8_t*)0x7fff001fed7b = t605;
    *(uint8_t*)0x7fff001fed7a = t606;
    *(uint8_t*)0x7fff001fed79 = t607;
    *(uint64_t*)0x7fff001fed78 = v4538;

    // 0x180940115: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4561;

    // 0x180940120: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v4580;

    // 0x180940128: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t615;
    *(uint8_t*)0x7fff001fedb6 = t616;
    *(uint8_t*)0x7fff001fedb5 = t617;
    *(uint8_t*)0x7fff001fedb4 = t618;
    *(uint8_t*)0x7fff001fedb3 = t619;
    *(uint8_t*)0x7fff001fedb2 = t620;
    *(uint8_t*)0x7fff001fedb1 = t621;
    *(uint64_t*)0x7fff001fedb0 = v4593;

    // 0x180940133: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t622;
    *(uint8_t*)0x7fff001feda6 = t623;
    *(uint8_t*)0x7fff001feda5 = t624;
    *(uint8_t*)0x7fff001feda4 = t625;
    *(uint8_t*)0x7fff001feda3 = t626;
    *(uint8_t*)0x7fff001feda2 = t627;
    *(uint8_t*)0x7fff001feda1 = t628;
    *(uint64_t*)0x7fff001feda0 = v4606;

    // 0x180940141: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t629;
    *(uint8_t*)0x7fff001fede6 = t630;
    *(uint8_t*)0x7fff001fede5 = t631;
    *(uint8_t*)0x7fff001fede4 = t632;
    *(uint8_t*)0x7fff001fede3 = t633;
    *(uint8_t*)0x7fff001fede2 = t634;
    *(uint8_t*)0x7fff001fede1 = t635;
    *(uint64_t*)0x7fff001fede0 = v4619;

    // 0x18094014c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4632;

    // 0x18094015a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t636;
    *(uint8_t*)0x7fff001fed86 = t637;
    *(uint8_t*)0x7fff001fed85 = t638;
    *(uint8_t*)0x7fff001fed84 = t639;
    *(uint8_t*)0x7fff001fed83 = t640;
    *(uint8_t*)0x7fff001fed82 = t641;
    *(uint8_t*)0x7fff001fed81 = t642;
    *(uint64_t*)0x7fff001fed80 = v4645;

    // 0x180940161: mov eax, dword ptr [rcx + 0x178]
    *(bytes<0>*)<sym> = t643;

    // 0x180940167: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t644;
    *(uint8_t*)0x7fff001fed96 = t645;
    *(uint8_t*)0x7fff001fed95 = t646;
    *(uint8_t*)0x7fff001fed94 = t647;
    *(uint8_t*)0x7fff001fed93 = t560;
    *(uint8_t*)0x7fff001fed92 = t561;
    *(uint8_t*)0x7fff001fed91 = t562;
    *(uint64_t*)0x7fff001fed90 = v4659;

    // 0x180940192: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed4f = t648;
    *(uint8_t*)0x7fff001fed4e = t649;
    *(uint8_t*)0x7fff001fed4d = t650;
    *(uint8_t*)0x7fff001fed4c = t651;
    *(uint8_t*)0x7fff001fed4b = t652;
    *(uint8_t*)0x7fff001fed4a = t653;
    *(uint8_t*)0x7fff001fed49 = t654;
    *(uint64_t*)0x7fff001fed48 = v4682;

    // 0x1809402dc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t655;
    *(uint8_t*)0x7fff001fee2e = t656;
    *(uint8_t*)0x7fff001fee2d = t657;
    *(uint8_t*)0x7fff001fee2c = t658;
    *(uint8_t*)0x7fff001fee2b = t659;
    *(uint8_t*)0x7fff001fee2a = t660;
    *(uint8_t*)0x7fff001fee29 = t661;
    *(uint64_t*)0x7fff001fee28 = v5085;

    // 0x180940308: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5120;

    // 0x180940368: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t655;
    *(uint8_t*)0x7fff001fee46 = t656;
    *(uint8_t*)0x7fff001fee45 = t657;
    *(uint8_t*)0x7fff001fee44 = t658;
    *(uint8_t*)0x7fff001fee43 = t659;
    *(uint8_t*)0x7fff001fee42 = t660;
    *(uint8_t*)0x7fff001fee41 = t661;
    *(uint64_t*)0x7fff001fee40 = v5085;

    // 0x18094036b: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t662;
    *(uint8_t*)0x7fff001fee7e = t663;
    *(uint8_t*)0x7fff001fee7d = t664;
    *(uint8_t*)0x7fff001fee7c = t665;
    *(uint8_t*)0x7fff001fee7b = t666;
    *(uint8_t*)0x7fff001fee7a = t667;
    *(uint8_t*)0x7fff001fee79 = t668;
    *(uint64_t*)0x7fff001fee78 = v5250;

    // 0x1809403d0: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t669;
    *(uint8_t*)0x7fff001feebe = t670;
    *(uint8_t*)0x7fff001feebd = t671;
    *(uint8_t*)0x7fff001feebc = t672;
    *(uint8_t*)0x7fff001feebb = t673;
    *(uint8_t*)0x7fff001feeba = t674;
    *(uint8_t*)0x7fff001feeb9 = t675;
    *(uint64_t*)0x7fff001feeb8 = v5390;

    // 0x18094042a: mov edi, eax
    *(bytes<0>*)<sym> = t676;

    // 0x18094042c: and edi, 0x3fff
    *(bytes<0>*)<sym> = t677;

    // 0x180940432: add edi, edi
    *(bytes<0>*)<sym> = t678;

    // 0x180940434: mov r11d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x180940437: and r11d, 0x7ffc000
    *(bytes<0>*)<sym> = t679;

    // 0x18094043e: lea r11d, [rdi + r11*2]
    *(bytes<0>*)<sym> = t680;

    // 0x180940442: shr eax, 0x1b
    *(bytes<0>*)<sym> = t681;

    // 0x180940445: and eax, 0xf
    *(bytes<0>*)<sym> = t682;

    // 0x18094044b: cmp edi, r11d
    *(bytes<0>*)<sym> = t683;

    // 0x180940452: add r12d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x180940455: shl r12d, 0x1c
    *(bytes<0>*)<sym> = t685;

    // 0x180940459: or r12d, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x180940499: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t687;
    *(uint8_t*)0x7fff001feec6 = t688;
    *(uint8_t*)0x7fff001feec5 = t689;
    *(uint8_t*)0x7fff001feec4 = t690;
    *(uint8_t*)0x7fff001feec3 = t691;
    *(uint8_t*)0x7fff001feec2 = t692;
    *(uint8_t*)0x7fff001feec1 = t693;
    *(uint64_t*)0x7fff001feec0 = v5640;

    // 0x1809404f8: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t694;
    *(uint8_t*)0x7fff001feee6 = t695;
    *(uint8_t*)0x7fff001feee5 = t696;
    *(uint8_t*)0x7fff001feee4 = t697;
    *(uint8_t*)0x7fff001feee3 = t698;
    *(uint8_t*)0x7fff001feee2 = t699;
    *(uint8_t*)0x7fff001feee1 = t700;
    *(uint64_t*)0x7fff001feee0 = v5747;

    // 0x180940507: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t701;
    *(uint8_t*)0x7fff001fef0e = t702;
    *(uint8_t*)0x7fff001fef0d = t703;
    *(uint8_t*)0x7fff001fef0c = t704;
    *(uint8_t*)0x7fff001fef0b = t705;
    *(uint8_t*)0x7fff001fef0a = t706;
    *(uint8_t*)0x7fff001fef09 = t707;
    *(uint64_t*)0x7fff001fef08 = v5766;

    // 0x180940516: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v5779;

    // 0x18094053a: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v5804;

    // 0x18094055e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t715;
    *(uint8_t*)0x7fff001fef7e = t716;
    *(uint8_t*)0x7fff001fef7d = t717;
    *(uint8_t*)0x7fff001fef7c = t718;
    *(uint8_t*)0x7fff001fef7b = t719;
    *(uint8_t*)0x7fff001fef7a = t720;
    *(uint8_t*)0x7fff001fef79 = t721;
    *(uint64_t*)0x7fff001fef78 = v5835;

    // 0x180940588: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5886;

    // 0x1809405b2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t722;
    *(uint8_t*)0x7fff001fefde = t723;
    *(uint8_t*)0x7fff001fefdd = t724;
    *(uint8_t*)0x7fff001fefdc = t725;
    *(uint8_t*)0x7fff001fefdb = t726;
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint64_t*)0x7fff001fefd8 = v5929;

    // 0x1802925dd: movzx edx, dl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1802925ee: movq xmm0, r11
    *(bytes<0>*)<sym> = t731;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t732;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v6146;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t740;
    *(uint8_t*)0x7fff001fee36 = t741;
    *(uint8_t*)0x7fff001fee35 = t742;
    *(uint8_t*)0x7fff001fee34 = t743;
    *(uint8_t*)0x7fff001fee33 = t744;
    *(uint8_t*)0x7fff001fee32 = t745;
    *(uint8_t*)0x7fff001fee31 = t746;
    *(uint64_t*)0x7fff001fee30 = v6224;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6323;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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
    *(uint8_t*)0x7fff001fee7f = t747;
    *(uint8_t*)0x7fff001fee7e = t748;
    *(uint8_t*)0x7fff001fee7d = t749;
    *(uint8_t*)0x7fff001fee7c = t750;
    *(uint8_t*)0x7fff001fee7b = t751;
    *(uint8_t*)0x7fff001fee7a = t752;
    *(uint8_t*)0x7fff001fee79 = t753;
    *(uint64_t*)0x7fff001fee78 = v6152;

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
    *(uint8_t*)0x7fff001fee2f = t754;
    *(uint8_t*)0x7fff001fee2e = t755;
    *(uint8_t*)0x7fff001fee2d = t756;
    *(uint8_t*)0x7fff001fee2c = t757;
    *(uint8_t*)0x7fff001fee2b = t758;
    *(uint8_t*)0x7fff001fee2a = t759;
    *(uint8_t*)0x7fff001fee29 = t760;
    *(uint64_t*)0x7fff001fee28 = v6337;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t761;
    *(uint8_t*)0x7fff001fee26 = t762;
    *(uint8_t*)0x7fff001fee25 = t763;
    *(uint8_t*)0x7fff001fee24 = t764;
    *(uint8_t*)0x7fff001fee23 = t765;
    *(uint8_t*)0x7fff001fee22 = t766;
    *(uint8_t*)0x7fff001fee21 = t767;
    *(uint64_t*)0x7fff001fee20 = v6180;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6448;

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
    *(uint8_t*)0x7fff001feebf = t768;
    *(uint8_t*)0x7fff001feebe = t769;
    *(uint8_t*)0x7fff001feebd = t770;
    *(uint8_t*)0x7fff001feebc = t771;
    *(uint8_t*)0x7fff001feebb = t772;
    *(uint8_t*)0x7fff001feeba = t773;
    *(uint8_t*)0x7fff001feeb9 = t774;
    *(uint64_t*)0x7fff001feeb8 = v6253;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t775;
    *(uint8_t*)0x7fff001feec6 = t776;
    *(uint8_t*)0x7fff001feec5 = t777;
    *(uint8_t*)0x7fff001feec4 = t778;
    *(uint8_t*)0x7fff001feec3 = t779;
    *(uint8_t*)0x7fff001feec2 = t780;
    *(uint8_t*)0x7fff001feec1 = t781;
    *(uint64_t*)0x7fff001feec0 = v6232;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t782;
    *(uint8_t*)0x7fff001feece = t783;
    *(uint8_t*)0x7fff001feecd = t784;
    *(uint8_t*)0x7fff001feecc = t785;
    *(uint8_t*)0x7fff001feecb = t786;
    *(uint8_t*)0x7fff001feeca = t787;
    *(uint8_t*)0x7fff001feec9 = t788;
    *(uint64_t*)0x7fff001feec8 = v6236;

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
    *(uint8_t*)0x7fff001feee7 = t789;
    *(uint8_t*)0x7fff001feee6 = t790;
    *(uint8_t*)0x7fff001feee5 = t791;
    *(uint8_t*)0x7fff001feee4 = t792;
    *(uint8_t*)0x7fff001feee3 = t793;
    *(uint8_t*)0x7fff001feee2 = t794;
    *(uint8_t*)0x7fff001feee1 = t795;
    *(uint64_t*)0x7fff001feee0 = v6168;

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
    *(uint8_t*)0x7fff001feeff = t796;
    *(uint8_t*)0x7fff001feefe = t797;
    *(uint8_t*)0x7fff001feefd = t798;
    *(uint8_t*)0x7fff001feefc = t799;
    *(uint8_t*)0x7fff001feefb = t800;
    *(uint8_t*)0x7fff001feefa = t801;
    *(uint8_t*)0x7fff001feef9 = t802;
    *(uint64_t*)0x7fff001feef8 = v6172;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t803;
    *(uint8_t*)0x7fff001fee36 = t804;
    *(uint8_t*)0x7fff001fee35 = t805;
    *(uint8_t*)0x7fff001fee34 = t806;
    *(uint8_t*)0x7fff001fee33 = t807;
    *(uint8_t*)0x7fff001fee32 = t808;
    *(uint8_t*)0x7fff001fee31 = t809;
    *(uint64_t*)0x7fff001fee30 = v6464;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6612;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x26;
    *(uint64_t*)0x7fff001fef08 = v6263;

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
    *(uint8_t*)0x7fff001fef37 = t810;
    *(uint8_t*)0x7fff001fef36 = t811;
    *(uint8_t*)0x7fff001fef35 = t812;
    *(uint8_t*)0x7fff001fef34 = t813;
    *(uint8_t*)0x7fff001fef33 = t814;
    *(uint8_t*)0x7fff001fef32 = t815;
    *(uint8_t*)0x7fff001fef31 = t816;
    *(uint64_t*)0x7fff001fef30 = v6461;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6182;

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
    *(uint8_t*)0x7fff001fef67 = t817;
    *(uint8_t*)0x7fff001fef66 = t818;
    *(uint8_t*)0x7fff001fef65 = t819;
    *(uint8_t*)0x7fff001fef64 = t820;
    *(uint8_t*)0x7fff001fef63 = t821;
    *(uint8_t*)0x7fff001fef62 = t822;
    *(uint8_t*)0x7fff001fef61 = t823;
    *(uint64_t*)0x7fff001fef60 = v6188;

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
    *(uint8_t*)0x7fff001fef7f = t824;
    *(uint8_t*)0x7fff001fef7e = t825;
    *(uint8_t*)0x7fff001fef7d = t826;
    *(uint8_t*)0x7fff001fef7c = t827;
    *(uint8_t*)0x7fff001fef7b = t828;
    *(uint8_t*)0x7fff001fef7a = t829;
    *(uint8_t*)0x7fff001fef79 = t830;
    *(uint64_t*)0x7fff001fef78 = v6192;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v6625;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t838;
    *(uint8_t*)0x7fff001fefbe = t839;
    *(uint8_t*)0x7fff001fefbd = t840;
    *(uint8_t*)0x7fff001fefbc = t841;
    *(uint8_t*)0x7fff001fefbb = t842;
    *(uint8_t*)0x7fff001fefba = t843;
    *(uint8_t*)0x7fff001fefb9 = t844;
    *(uint64_t*)0x7fff001fefb8 = v6202;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = t845;
    *(uint8_t*)0x7fff001fefce = t846;
    *(uint8_t*)0x7fff001fefcd = t847;
    *(uint8_t*)0x7fff001fefcc = t848;
    *(uint8_t*)0x7fff001fefcb = t849;
    *(uint8_t*)0x7fff001fefca = t850;
    *(uint8_t*)0x7fff001fefc9 = t851;
    *(uint8_t*)0x7fff001fefc7 = t782;
    *(uint8_t*)0x7fff001fefc6 = t783;
    *(uint8_t*)0x7fff001fefc5 = t784;
    *(uint8_t*)0x7fff001fefc4 = t785;
    *(uint8_t*)0x7fff001fefc3 = t786;
    *(uint8_t*)0x7fff001fefc2 = t787;
    *(uint8_t*)0x7fff001fefc1 = t788;
    *(uint128_t*)0x7fff001fefc0 = v6240;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6228;

    // 0x1803ec0cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6891;

    // 0x181648944: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6924;

    // 0x181648955: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6945;

    // 0x180b55821: push rbp
    *(uint8_t*)0x7fff001fee37 = t838;
    *(uint8_t*)0x7fff001fee36 = t839;
    *(uint8_t*)0x7fff001fee35 = t840;
    *(uint8_t*)0x7fff001fee34 = t841;
    *(uint8_t*)0x7fff001fee33 = t842;
    *(uint8_t*)0x7fff001fee32 = t843;
    *(uint8_t*)0x7fff001fee31 = t844;
    *(uint64_t*)0x7fff001fee30 = v6202;

    // 0x180b5585b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7006;

    // 0x180b5587c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fb0124051acd7c9;

    // 0x180b55883: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v7077;

    // 0x180b55891: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fb0124051acd7ca;

    // 0x180b558a7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x40c3e4cad1101b60;

    // 0x180b558ae: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x180b558bc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x40c3e4cad1101b5f;

    // 0x180b558dd: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7010;

    // 0x180b558e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xecb9d1f16cc5b18f;

    // 0x180b558f3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xecb9d1f16cc5b190;

    // 0x180b558fc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7220;

    // 0x180b55978: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t852;
    *(uint8_t*)0x7fff001fedd6 = t853;
    *(uint8_t*)0x7fff001fedd5 = t854;
    *(uint8_t*)0x7fff001fedd4 = t855;
    *(uint8_t*)0x7fff001fedd3 = t856;
    *(uint8_t*)0x7fff001fedd2 = t857;
    *(uint8_t*)0x7fff001fedd1 = t858;
    *(uint64_t*)0x7fff001fedd0 = v7290;

    // 0x180b559ef: cmp r10, rcx
    *(bytes<0>*)<sym> = t859;

    // 0x180b55a26: and r8d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x180b55a6c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7532;

    // 0x180b55aee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x47d475d1cf6bb13c;

    // 0x180b55afe: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7824;

    // 0x180b55b13: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7857;

    // 0x180b55b41: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t861;
    *(uint8_t*)0x7fff001fed26 = t862;
    *(uint8_t*)0x7fff001fed25 = t863;
    *(uint8_t*)0x7fff001fed24 = t864;
    *(uint8_t*)0x7fff001fed23 = t865;
    *(uint8_t*)0x7fff001fed22 = t866;
    *(uint8_t*)0x7fff001fed21 = t867;
    *(uint64_t*)0x7fff001fed20 = v7898;

    // 0x180b55b5b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t868;
    *(uint8_t*)0x7fff001fed0e = t869;
    *(uint8_t*)0x7fff001fed0d = t870;
    *(uint8_t*)0x7fff001fed0c = t871;
    *(uint8_t*)0x7fff001fed0b = t872;
    *(uint8_t*)0x7fff001fed0a = t873;
    *(uint8_t*)0x7fff001fed09 = t874;
    *(uint64_t*)0x7fff001fed08 = v7919;

    // 0x180b55b66: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x44;
    *(uint8_t*)0x7fff001fed8e = 0x1f;
    *(uint8_t*)0x7fff001fed8d = 0xd4;
    *(uint8_t*)0x7fff001fed8c = 0x5b;
    *(uint8_t*)0x7fff001fed8b = 0xb3;
    *(uint8_t*)0x7fff001fed8a = 0xb3;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = v7938;

    // 0x180b55b72: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t875;
    *(uint8_t*)0x7fff001fed76 = t876;
    *(uint8_t*)0x7fff001fed75 = t877;
    *(uint8_t*)0x7fff001fed74 = t878;
    *(uint8_t*)0x7fff001fed73 = t879;
    *(uint8_t*)0x7fff001fed72 = t880;
    *(uint8_t*)0x7fff001fed71 = t881;
    *(uint64_t*)0x7fff001fed70 = v7951;

    // 0x180b55b7e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7964;

    // 0x180b55b87: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7977;

    // 0x180b55b90: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t882;
    *(uint8_t*)0x7fff001fedf6 = t883;
    *(uint8_t*)0x7fff001fedf5 = t884;
    *(uint8_t*)0x7fff001fedf4 = t885;
    *(uint8_t*)0x7fff001fedf3 = t886;
    *(uint8_t*)0x7fff001fedf2 = t887;
    *(uint8_t*)0x7fff001fedf1 = t888;
    *(uint64_t*)0x7fff001fedf0 = v7990;

    // 0x180b55b99: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t889;
    *(uint8_t*)0x7fff001fed9e = t890;
    *(uint8_t*)0x7fff001fed9d = t891;
    *(uint8_t*)0x7fff001fed9c = t892;
    *(uint8_t*)0x7fff001fed9b = t893;
    *(uint8_t*)0x7fff001fed9a = t894;
    *(uint8_t*)0x7fff001fed99 = t895;
    *(uint64_t*)0x7fff001fed98 = v8003;

    // 0x180b55ba8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t896;
    *(uint8_t*)0x7fff001feda6 = t897;
    *(uint8_t*)0x7fff001feda5 = t898;
    *(uint8_t*)0x7fff001feda4 = t899;
    *(uint8_t*)0x7fff001feda3 = t779;
    *(uint8_t*)0x7fff001feda2 = t780;
    *(uint8_t*)0x7fff001feda1 = t781;
    *(uint64_t*)0x7fff001feda0 = v8016;

    // 0x180b55bb7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t900;
    *(uint8_t*)0x7fff001fed3e = t901;
    *(uint8_t*)0x7fff001fed3d = t902;
    *(uint8_t*)0x7fff001fed3c = t903;
    *(uint8_t*)0x7fff001fed3b = t904;
    *(uint8_t*)0x7fff001fed3a = t905;
    *(uint8_t*)0x7fff001fed39 = t906;
    *(uint64_t*)0x7fff001fed38 = v8029;

    // 0x180b55bc6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t907;
    *(uint8_t*)0x7fff001fedae = t908;
    *(uint8_t*)0x7fff001fedad = t909;
    *(uint8_t*)0x7fff001fedac = t910;
    *(uint8_t*)0x7fff001fedab = t911;
    *(uint8_t*)0x7fff001fedaa = t912;
    *(uint8_t*)0x7fff001feda9 = t913;
    *(uint64_t*)0x7fff001feda8 = v8042;

    // 0x180b55bd5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8055;

    // 0x180b55be4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8068;

    // 0x180b55bf3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t914;
    *(uint8_t*)0x7fff001fedbe = t915;
    *(uint8_t*)0x7fff001fedbd = t916;
    *(uint8_t*)0x7fff001fedbc = t917;
    *(uint8_t*)0x7fff001fedbb = t918;
    *(uint8_t*)0x7fff001fedba = t919;
    *(uint8_t*)0x7fff001fedb9 = t920;
    *(uint64_t*)0x7fff001fedb8 = v8081;

    // 0x180b55bff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t921;
    *(uint8_t*)0x7fff001fed1e = t922;
    *(uint8_t*)0x7fff001fed1d = t923;
    *(uint8_t*)0x7fff001fed1c = t924;
    *(uint8_t*)0x7fff001fed1b = t925;
    *(uint8_t*)0x7fff001fed1a = t926;
    *(uint8_t*)0x7fff001fed19 = t927;
    *(uint64_t*)0x7fff001fed18 = v8094;

    // 0x180b55c0e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t845;
    *(uint8_t*)0x7fff001fed16 = t846;
    *(uint8_t*)0x7fff001fed15 = t847;
    *(uint8_t*)0x7fff001fed14 = t848;
    *(uint8_t*)0x7fff001fed13 = t849;
    *(uint8_t*)0x7fff001fed12 = t850;
    *(uint8_t*)0x7fff001fed11 = t851;
    *(uint64_t*)0x7fff001fed10 = v8107;

    // 0x180b55c56: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8157;

    // 0x180b55d3b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t928;
    *(uint8_t*)0x7fff001fedc6 = t929;
    *(uint8_t*)0x7fff001fedc5 = t930;
    *(uint8_t*)0x7fff001fedc4 = t931;
    *(uint8_t*)0x7fff001fedc3 = t932;
    *(uint8_t*)0x7fff001fedc2 = t933;
    *(uint8_t*)0x7fff001fedc1 = t934;
    *(uint64_t*)0x7fff001fedc0 = v7571;

    // 0x180b55d4d: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t935;
    *(uint8_t*)0x7fff001fed5e = t936;
    *(uint8_t*)0x7fff001fed5d = t937;
    *(uint8_t*)0x7fff001fed5c = t938;
    *(uint8_t*)0x7fff001fed5b = t939;
    *(uint8_t*)0x7fff001fed5a = t940;
    *(uint8_t*)0x7fff001fed59 = t941;
    *(uint64_t*)0x7fff001fed58 = v8444;

    // 0x180b55d76: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t942;
    *(uint8_t*)0x7fff001fed46 = t943;
    *(uint8_t*)0x7fff001fed45 = t944;
    *(uint8_t*)0x7fff001fed44 = t945;
    *(uint8_t*)0x7fff001fed43 = t946;
    *(uint8_t*)0x7fff001fed42 = t947;
    *(uint8_t*)0x7fff001fed41 = t948;
    *(uint64_t*)0x7fff001fed40 = v8476;

    // 0x180b55d80: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t949;
    *(uint8_t*)0x7fff001fed56 = t950;
    *(uint8_t*)0x7fff001fed55 = t951;
    *(uint8_t*)0x7fff001fed54 = t952;
    *(uint8_t*)0x7fff001fed53 = t953;
    *(uint8_t*)0x7fff001fed52 = t954;
    *(uint8_t*)0x7fff001fed51 = t955;
    *(uint64_t*)0x7fff001fed50 = v8491;

    // 0x180b55d8a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t956;
    *(uint8_t*)0x7fff001fed4e = t957;
    *(uint8_t*)0x7fff001fed4d = t958;
    *(uint8_t*)0x7fff001fed4c = t959;
    *(uint8_t*)0x7fff001fed4b = t960;
    *(uint8_t*)0x7fff001fed4a = t961;
    *(uint8_t*)0x7fff001fed49 = t962;
    *(uint64_t*)0x7fff001fed48 = v8510;

    // 0x180b55d9a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8531;

    // 0x180b55db4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8563;

    // 0x180b55ddf: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t963;
    *(uint8_t*)0x7fff001fed66 = t964;
    *(uint8_t*)0x7fff001fed65 = t965;
    *(uint8_t*)0x7fff001fed64 = t966;
    *(uint8_t*)0x7fff001fed63 = t967;
    *(uint8_t*)0x7fff001fed62 = t968;
    *(uint8_t*)0x7fff001fed61 = t969;
    *(uint64_t*)0x7fff001fed60 = v8124;

    // 0x180b55e18: cmp r14, rax
    *(bytes<0>*)<sym> = t970;

    // 0x180b55e23: movzx eax, r8b
    *(bytes<0>*)<sym> = t971;
    *(bytes<0>*)<sym> = t972;

    // 0x180b55e27: and ecx, eax
    *(bytes<0>*)<sym> = t973;

    // 0x180b55e2c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t974;
    *(uint8_t*)0x7fff001fee26 = t975;
    *(uint8_t*)0x7fff001fee25 = t976;
    *(uint8_t*)0x7fff001fee24 = t977;
    *(uint8_t*)0x7fff001fee23 = t978;
    *(uint8_t*)0x7fff001fee22 = t979;
    *(uint8_t*)0x7fff001fee21 = t980;
    *(uint64_t*)0x7fff001fee20 = v8696;

    // 0x180b55f38: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9018;

    // 0x180b55f82: cmp rbx, rcx
    *(bytes<0>*)<sym> = t981;

    // 0x180b55f8f: movzx ecx, dl
    *(bytes<0>*)<sym> = t982;
    *(bytes<0>*)<sym> = t983;

    // 0x180b55f92: and r14d, ecx
    *(bytes<0>*)<sym> = t984;

    // 0x180b5606b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t985;
    *(uint8_t*)0x7fff001fee0e = t986;
    *(uint8_t*)0x7fff001fee0d = t987;
    *(uint8_t*)0x7fff001fee0c = t988;
    *(uint8_t*)0x7fff001fee0b = t989;
    *(uint8_t*)0x7fff001fee0a = t990;
    *(uint8_t*)0x7fff001fee09 = t991;
    *(uint64_t*)0x7fff001fee08 = v9392;

    // 0x180b560aa: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9340;

    // 0x180b560b4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t992;
    *(uint8_t*)0x7fff001fedee = t993;
    *(uint8_t*)0x7fff001feded = t994;
    *(uint8_t*)0x7fff001fedec = t995;
    *(uint8_t*)0x7fff001fedeb = t996;
    *(uint8_t*)0x7fff001fedea = t997;
    *(uint8_t*)0x7fff001fede9 = t998;
    *(uint64_t*)0x7fff001fede8 = v9128;

    // 0x180b560ec: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9534;

    // 0x180b56120: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t999;
    *(uint8_t*)0x7fff001fedde = t1000;
    *(uint8_t*)0x7fff001feddd = t1001;
    *(uint8_t*)0x7fff001feddc = t1002;
    *(uint8_t*)0x7fff001feddb = t1003;
    *(uint8_t*)0x7fff001fedda = t1004;
    *(uint8_t*)0x7fff001fedd9 = t1005;
    *(uint64_t*)0x7fff001fedd8 = v9601;

    // 0x180b56127: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9620;

    // 0x180b56181: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6887;

    // 0x180b56190: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1006;
    *(uint8_t*)0x7fff001fee2e = t1007;
    *(uint8_t*)0x7fff001fee2d = t1008;
    *(uint8_t*)0x7fff001fee2c = t1009;
    *(uint8_t*)0x7fff001fee2b = t1010;
    *(uint8_t*)0x7fff001fee2a = t1011;
    *(uint8_t*)0x7fff001fee29 = t1012;
    *(uint64_t*)0x7fff001fee28 = v9720;

    // 0x180b561bb: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t1013;
    *(uint8_t*)0x7fff001fedf6 = t1014;
    *(uint8_t*)0x7fff001fedf5 = t1015;
    *(uint8_t*)0x7fff001fedf4 = t1016;
    *(uint8_t*)0x7fff001fedf3 = t996;
    *(uint8_t*)0x7fff001fedf2 = t997;
    *(uint8_t*)0x7fff001fedf1 = t998;
    *(uint64_t*)0x7fff001fedf0 = v9817;

    // 0x180b56201: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1017;
    *(uint8_t*)0x7fff001fee06 = t1018;
    *(uint8_t*)0x7fff001fee05 = t1019;
    *(uint8_t*)0x7fff001fee04 = t1020;
    *(uint8_t*)0x7fff001fee03 = t1021;
    *(uint8_t*)0x7fff001fee02 = t1022;
    *(uint8_t*)0x7fff001fee01 = t1023;
    *(uint64_t*)0x7fff001fee00 = v9886;

    // 0x180b56211: mov esi, ecx
    *(bytes<0>*)<sym> = t1024;

    // 0x180b56213: and esi, ebx
    *(bytes<0>*)<sym> = t1025;

    // 0x180b56218: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t1026;

    // 0x180b5621c: and r9d, ebx
    *(bytes<0>*)<sym> = t1027;

    // 0x180b56229: mov r14d, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x180b5622c: and r14d, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x180b56238: cmp esi, r9d
    *(bytes<0>*)<sym> = t1030;

    // 0x180b56251: add ecx, edx
    *(bytes<0>*)<sym> = t1031;

    // 0x180b56253: add eax, ecx
    *(bytes<0>*)<sym> = t1032;

    // 0x180b56255: and ebx, eax
    *(bytes<0>*)<sym> = t1033;

    // 0x180b56273: cmp r14d, ebx
    *(bytes<0>*)<sym> = t1034;

    // 0x180b5627e: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t1035;
    *(uint8_t*)0x7fff001fee46 = t1036;
    *(uint8_t*)0x7fff001fee45 = t1037;
    *(uint8_t*)0x7fff001fee44 = t1038;
    *(uint8_t*)0x7fff001fee43 = t1039;
    *(uint8_t*)0x7fff001fee42 = t1040;
    *(uint8_t*)0x7fff001fee41 = t1041;
    *(uint64_t*)0x7fff001fee40 = v10061;

    // 0x180b56285: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1042;
    *(uint8_t*)0x7fff001fee4e = t1043;
    *(uint8_t*)0x7fff001fee4d = t1044;
    *(uint8_t*)0x7fff001fee4c = t1045;
    *(uint8_t*)0x7fff001fee4b = t1046;
    *(uint8_t*)0x7fff001fee4a = t1047;
    *(uint8_t*)0x7fff001fee49 = t1048;
    *(uint64_t*)0x7fff001fee48 = v10076;

    // 0x180b56289: mov qword ptr [r15 + 0x20], r13
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9639;

    // 0x180b56291: mov qword ptr [r15 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v10100;

    // 0x180b56295: mov qword ptr [r15 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t1049;
    *(uint8_t*)0x7fff001fee7e = t1050;
    *(uint8_t*)0x7fff001fee7d = t1051;
    *(uint8_t*)0x7fff001fee7c = t1052;
    *(uint8_t*)0x7fff001fee7b = t1053;
    *(uint8_t*)0x7fff001fee7a = t1054;
    *(uint8_t*)0x7fff001fee79 = t1055;
    *(uint64_t*)0x7fff001fee78 = v9839;

    // 0x180b5629c: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t1056;

    // 0x180b562b9: movzx eax, dl
    *(bytes<0>*)<sym> = t1057;
    *(bytes<0>*)<sym> = t1058;

    // 0x180b562d1: mov eax, esi
    *(bytes<0>*)<sym> = t1059;

    // 0x180b56322: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t1060;
    *(uint8_t*)0x7fff001feebe = t1061;
    *(uint8_t*)0x7fff001feebd = t1062;
    *(uint8_t*)0x7fff001feebc = t1063;
    *(uint8_t*)0x7fff001feebb = t1064;
    *(uint8_t*)0x7fff001feeba = t1065;
    *(uint8_t*)0x7fff001feeb9 = t1066;
    *(uint64_t*)0x7fff001feeb8 = v10294;

    // 0x180b563a3: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1067;
    *(uint8_t*)0x7fff001feec6 = t1068;
    *(uint8_t*)0x7fff001feec5 = t1069;
    *(uint8_t*)0x7fff001feec4 = t1070;
    *(uint8_t*)0x7fff001feec3 = t1071;
    *(uint8_t*)0x7fff001feec2 = t1072;
    *(uint8_t*)0x7fff001feec1 = t1073;
    *(uint64_t*)0x7fff001feec0 = v10430;

    // 0x180b563f7: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1074;
    *(uint8_t*)0x7fff001fef66 = t1075;
    *(uint8_t*)0x7fff001fef65 = t1076;
    *(uint8_t*)0x7fff001fef64 = t1077;
    *(uint8_t*)0x7fff001fef63 = t1078;
    *(uint8_t*)0x7fff001fef62 = t1079;
    *(uint8_t*)0x7fff001fef61 = t1080;
    *(uint64_t*)0x7fff001fef60 = v10499;

    // 0x180b5644d: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1081;
    *(uint8_t*)0x7fff001fef7e = t1082;
    *(uint8_t*)0x7fff001fef7d = t1083;
    *(uint8_t*)0x7fff001fef7c = t1084;
    *(uint8_t*)0x7fff001fef7b = t1085;
    *(uint8_t*)0x7fff001fef7a = t1086;
    *(uint8_t*)0x7fff001fef79 = t1087;
    *(uint64_t*)0x7fff001fef78 = v10583;

    // 0x180b56454: mov qword ptr [r15 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10575;

    // 0x180b5645b: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10567;

    // 0x180b564eb: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1088;
    *(uint8_t*)0x7fff001fefb6 = t1089;
    *(uint8_t*)0x7fff001fefb5 = t1090;
    *(uint8_t*)0x7fff001fefb4 = t1091;
    *(uint8_t*)0x7fff001fefb3 = t1092;
    *(uint8_t*)0x7fff001fefb2 = t1093;
    *(uint8_t*)0x7fff001fefb1 = t1094;
    *(uint64_t*)0x7fff001fefb0 = v10666;

    // 0x180b564f2: mov qword ptr [r15 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t1095;
    *(uint8_t*)0x7fff001fefce = t1096;
    *(uint8_t*)0x7fff001fefcd = t1097;
    *(uint8_t*)0x7fff001fefcc = t1098;
    *(uint8_t*)0x7fff001fefcb = t1099;
    *(uint8_t*)0x7fff001fefca = t1100;
    *(uint8_t*)0x7fff001fefc9 = t1101;
    *(uint64_t*)0x7fff001fefc8 = v10729;

    // 0x180b564f9: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t1102;
    *(uint8_t*)0x7fff001fefc6 = t1103;
    *(uint8_t*)0x7fff001fefc5 = t1104;
    *(uint8_t*)0x7fff001fefc4 = t1105;
    *(uint8_t*)0x7fff001fefc3 = t1106;
    *(uint8_t*)0x7fff001fefc2 = t1107;
    *(uint8_t*)0x7fff001fefc1 = t1108;
    *(uint64_t*)0x7fff001fefc0 = v10721;

    // 0x180b56522: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0xd5;
    *(uint8_t*)0x7fff001fefdd = 0xb8;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0x25;
    *(uint8_t*)0x7fff001fefda = 0xa;
    *(uint8_t*)0x7fff001fefd9 = 0x81;
    *(uint64_t*)0x7fff001fefd8 = v10786;

    // 0x1803df79e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803df7a3;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1109;

    // 0x1803df7ab: call qword ptr [rip - 0xd5509]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1803df7b1;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;
```
