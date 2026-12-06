# Devirtualized pseudocode — chain bdll_1803f2044

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2044` |
| seed | `0x174a88b976f38bcc` |
| insns_emulated | `3671` |
| expected_insns | `991` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e3046212d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 931 |
| raw mem_writes | 6418 |
| stmts after lifting | 2197 |
| constant-only writes before fold | 872 |
| constant-only writes after fold  | 872 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 421 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e3046212f
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (0x60 + v2805)
    t3 = (v2818 & v2807)
    t4 = (v2827 >> 0x24)
    t5 = zext<?>(v2857)
    t6 = (v2858 << 0x24)
    t7 = (v2868 | v2820)
    t8 = (v2988 - v2875)
    t9 = (v3002 ^ v3000)
   t10 = (v3004 * v3000)
   t11 = (v3015 >> 0x3c)
   t12 = (v3024 >> 0x20)
   t13 = (v3026 >> (zext<64>(extract<7:0>(v3017)) & 0x3f))
   t14 = (v3033 ^ v3011)
   t15 = (v3057 * v3000)
   t16 = (v3070 ^ v3068)
   t17 = (v3072 * v3068)
   t18 = (v3083 >> 0x3c)
   t19 = (v3092 >> 0x20)
   t20 = (v3094 >> (zext<64>(extract<7:0>(v3085)) & 0x3f))
   t21 = (v3101 ^ v3079)
   t22 = (v3108 * v3068)
   t23 = (v3064 ^ v3115)
   t24 = (v3128 ^ v3119)
   t25 = (v3139 ^ v3137)
   t26 = (v3141 * v3137)
   t27 = (v3152 >> 0x3c)
   t28 = (v3161 >> 0x20)
   t29 = (v3163 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t30 = (v3170 ^ v3148)
   t31 = (v3177 * v3137)
   t32 = (v3184 ^ v3126)
   t33 = (v2792 ^ v3208)
   t34 = (v3210 * v3208)
   t35 = (v3221 >> 0x3c)
   t36 = (v3230 >> 0x20)
   t37 = (v3232 >> (zext<64>(extract<7:0>(v3223)) & 0x3f))
   t38 = (v3246 ^ v3188)
   t39 = (v3239 ^ v3217)
   t40 = (v3255 * v3208)
   t41 = (v3262 ^ v3195)
   t42 = (v3273 ^ v3266)
   t43 = (v3248 | v3130)
   t44 = (v3573 | v3275)
   t45 = concat(0x0, ((v3599 == 1) ? 0x1 : 0x0))
   t46 = (v3682 ^ v3680)
   t47 = (v3684 * v3680)
   t48 = (v3695 >> 0x3c)
   t49 = (v3704 >> 0x20)
   t50 = (v3706 >> (zext<64>(extract<7:0>(v3697)) & 0x3f))
   t51 = (v3722 ^ v3720)
   t52 = (v3724 * v3720)
   t53 = (v3735 >> 0x3c)
   t54 = (v3744 >> 0x20)
   t55 = (v3746 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t56 = (v3713 ^ v3691)
   t57 = (v3760 * v3680)
   t58 = (v3753 ^ v3731)
   t59 = (v3771 * v3720)
   t60 = (v3767 ^ v3778)
   t61 = (v3791 ^ v3782)
   t62 = (v3802 ^ v3800)
   t63 = (v3815 * v3800)
   t64 = (v3826 >> 0x3c)
   t65 = (v3835 >> 0x20)
   t66 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t67 = (v3844 ^ v3822)
   t68 = (v3851 * v3800)
   t69 = (v3858 ^ v3789)
   t70 = (v3880 ^ v3862)
   t71 = (v3882 | v3793)
   t72 = concat(extract<63:8>(v3793), ((v3903 == 1) ? 0x1 : 0x0))
   t73 = (v3909 ^ v3907)
   t74 = (v3911 * v3907)
   t75 = (v3922 >> 0x3c)
   t76 = (v3931 >> 0x20)
   t77 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t78 = (v3940 ^ v3918)
   t79 = (v3947 * v3907)
   t80 = concat(extract<63:8>(v3793), (((v3903 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v3954 ^ v3789)
   t82 = concat(0x0, ((v3980 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3987)
   t84 = zext<?>(v3990)
   t85 = (v3991 | v4030)
   t86 = (v4023 | v4043)
   t87 = (v4068 * v4061)
   t88 = (v4080 ^ v4078)
   t89 = (v4082 * v4078)
   t90 = (v4093 >> 0x3c)
   t91 = (v4102 >> 0x20)
   t92 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t93 = (v4118 + v4070)
   t94 = (v4111 ^ v4089)
   t95 = (v4130 * v4078)
   t96 = (v4143 ^ v4141)
   t97 = (v4145 * v4141)
   t98 = (v4156 >> 0x3c)
   t99 = (v4165 >> 0x20)
  t100 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
  t101 = (v4174 ^ v4152)
  t102 = (v4181 * v4141)
  t103 = (v4137 ^ v4188)
  t104 = (v4201 ^ v4199)
  t105 = (v4203 * v4199)
  t106 = (v4214 >> 0x3c)
  t107 = (v4223 >> 0x20)
  t108 = (v4225 >> (zext<64>(extract<7:0>(v4216)) & 0x3f))
  t109 = (v4239 + v4192)
  t110 = (v4232 ^ v4210)
  t111 = (v4249 * v4199)
  t112 = (v4256 ^ v4188)
  t113 = (v4267 ^ v4260)
  t114 = (v4128 * 0x600000000400)
  t115 = (v4293 ^ v4291)
  t116 = (v4295 * v4291)
  t117 = (v4306 >> 0x3c)
  t118 = (v4315 >> 0x20)
  t119 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
  t120 = (v4324 ^ v4302)
  t121 = (v4331 * v4291)
  t122 = (v4338 ^ v4188)
  t123 = (v4349 ^ v4342)
  t124 = (v4351 | v4269)
  t125 = concat(0x0, ((v4370 == 1) ? 0x1 : 0x0))
  t126 = (v4376 ^ v4374)
  t127 = (v4378 * v4374)
  t128 = (v4389 >> 0x3c)
  t129 = (v4398 >> 0x20)
  t130 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
  t131 = (v4407 ^ v4385)
  t132 = (v4414 * v4374)
  t133 = (v4421 ^ v4188)
  t134 = concat(0x0, ((v4440 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v4446)
  t136 = (v4447 * v4241)
  t137 = (v4462 ^ v4460)
  t138 = (v4464 * v4460)
  t139 = (v4475 >> 0x3c)
  t140 = (v4484 >> 0x20)
  t141 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
  t142 = zext<?>(v4524)
  t143 = (v4493 ^ v4471)
  t144 = (v4543 * v4460)
  t145 = (v4550 ^ v3126)
  t146 = (v4587 - v4458)
  t147 = (v4600 + 0xad51)
  t148 = (v4458 + v4616)
  t149 = (v4622 - v4620)
  t150 = (v4632 + v4624)
  t151 = (v4634 * v4525)
  t152 = concat(extract<63:8>(v4561), 0x1)
  t153 = zext<?>(v4648)
  t154 = concat(extract<63:8>(v4649), 0x1)
  t155 = (v4620 + v4642)
  t156 = (v4666 - v4658)
  t157 = zext<?>(v4758)
  t158 = concat(extract<63:8>(v4774), 0x0)
  t159 = (v4887 - v4658)
  t160 = (v4889 - v4678)
  t161 = (v4905 + v4897)
  t162 = (v4917 ^ v4915)
  t163 = (v4919 * v4915)
  t164 = (v4930 >> 0x3c)
  t165 = (v4939 >> 0x20)
  t166 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t167 = (v4961 - v4658)
  t168 = (v4963 - v4959)
  t169 = (v4948 ^ v4926)
  t170 = (v4979 * v4915)
  t171 = (v4986 ^ v3789)
  t172 = (v4990 - v4658)
  t173 = (v5008 - v4678)
  t174 = (v5024 - v5032)
  t175 = (v5044 + v5036)
  t176 = (v5056 + v5054)
  t177 = (v4616 + v5058)
  t178 = (v5077 + v4642)
  t179 = (v5085 + v4959)
  t180 = (v5093 + v5032)
  t181 = (v5109 + v5101)
  t182 = (v5046 * v3991)
  t183 = (v5111 + v5119)
  t184 = (v4076 - v5146)
  t185 = (v5161 + v5153)
  t186 = concat(extract<63:8>(v5054), 0x0)
  t187 = concat(extract<63:8>(v5032), ((v3599 == 0) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v5032), (((v3599 == 0) ? 0x1 : 0x0) & 0x8c))
  t189 = (v5200 | v4676)
  t190 = zext<?>(v5210)
  t191 = (v5217 | v5202)
  t192 = (v5163 * v5224)
  t193 = (v5233 + v5241)
  t194 = (v5264 & v4704)
  t195 = (v5266 + v5266)
  t196 = (v4704 + v5281)
  t197 = (v5283 - v5273)
  t198 = (v5285 & v5295)
  t199 = (v5304 >> 0x24)
  t200 = (v4704 >> 0x23)
  t201 = zext<?>(v5320)
  t202 = zext<?>(v5336)
  t203 = (v5287 & v5295)
  t204 = zext<?>(v5360)
  t205 = zext<?>(v5369)
  t206 = (v5370 << 0x24)
  t207 = (v5345 - v5385)
  t208 = (v5387 + v5378)
  t209 = (v5403 | v4574)
  t210 = (v5405 * v5395)
  t211 = (v5416 - v5385)
  t212 = (v5418 - v5412)
  t213 = (v5412 + v5447)
  t214 = (v5426 - v5447)
  t215 = (v5467 + v5451)
  t216 = -(v5451)
  t217 = (v5497 * v5198)
  t218 = (v5505 + v5489)
  t219 = (v5528 * v5530)
  t220 = (v5211 | v4676)
  t221 = (v5546 * v5538)
  t222 = (v5557 - v5553)
  t223 = (v5538 - v5553)
  t224 = (v5601 * v5198)
  t225 = (v5609 + v5593)
  t226 = (0x50 + v5632)
  t227 = (v5634 & v5295)
  t228 = zext<?>(v5653)
  t229 = (v5654 << 0x24)
  t230 = (v5662 | v5636)
  t231 = (v5676 - v5669)
  t232 = (v5678 * v5224)
  t233 = (v5686 + v5669)
  t234 = (v5821 >> 0x19)
  t235 = zext<?>(v5832)
  t236 = zext<?>(v5835)
  t237 = zext<?>(v5884)
  t238 = (v5896 << 0x19)
  t239 = zext<?>(v5913)
  t240 = zext<?>(v5916)
  t241 = (v5917 | v5906)
  t242 = zext<?>(v5931)
  t243 = zext<?>(v5939)
  t244 = (v5819 >> 0x32)
  t245 = concat(0x0, extract<15:0>(v5947))
  t246 = zext<?>(v6002)
  t247 = (v6003 << 0x32)
  t248 = zext<?>(v6018)
  t249 = zext<?>(v6021)
  t250 = zext<?>(v6029)
  t251 = (v5924 & v6038)
  t252 = (v6040 | v6011)
  t253 = (v6054 & v6047)
  t254 = (v6047 >> 0x23)
  t255 = zext<?>(v6070)
  t256 = (v6063 * v6075)
  t257 = extract<127:64>((zext<?>(v6063) * 0x42a9008800000000))
  t258 = (v6088 * v6086)
  t259 = extract<127:64>((zext<?>(v6088) * 0xc74be00668552011))
  t260 = zext<?>(v6095)
  t261 = zext<?>(v6104)
  t262 = (v6090 + v6082)
  t263 = zext<?>(v6121)
  t264 = zext<?>(v6130)
  t265 = zext<?>(v6133)
  t266 = zext<?>(v6141)
  t267 = zext<?>(v6144)
  t268 = zext<?>(v6152)
  t269 = zext<?>(v6161)
  t270 = zext<?>(v6164)
  t271 = zext<?>(v6172)
  t272 = zext<?>(v6181)
  t273 = zext<?>(v6184)
  t274 = zext<?>(v6193)
  t275 = (v6201 >> 0x19)
  t276 = zext<?>(v6210)
  t277 = zext<?>(v6213)
  t278 = (v6221 >> 0x18)
  t279 = zext<?>(v6230)
  t280 = concat(0x0, (((~(v6247) & ~(v6251)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v6263)
  t282 = zext<?>(v6274)
  t283 = zext<?>(v6283)
  t284 = (v6284 << 0x19)
  t285 = (v6294 | v6194)
  t286 = zext<?>(v6308)
  t287 = (v6316 >> 0x32)
  t288 = zext<?>(v6325)
  t289 = zext<?>(v6333)
  t290 = zext<?>(v6341)
  t291 = (v6113 >> 0x31)
  t292 = zext<?>(v6356)
  t293 = zext<?>(v6364)
  t294 = zext<?>(v6373)
  t295 = concat(0x0, ((v6394 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v6398)
  t297 = concat(0x0, (((~(v6415) & ~(v6419)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v6423)
  t299 = zext<?>(v6431)
  t300 = concat(extract<63:16>(v6326), (extract<15:0>(v6325) + zext<?>(v6442)))
  t301 = zext<?>(v6456)
  t302 = (v6301 & v6038)
  t303 = zext<?>(v6472)
  t304 = (v6473 << 0x32)
  t305 = (v6488 + v6481)
  t306 = -(v6545)
  t307 = (v6640 >> 0x1b)
  t308 = zext<?>(v6692)
  t309 = (v6704 << 0x1b)
  t310 = zext<?>(v6723)
  t311 = zext<?>(v6726)
  t312 = (v6727 | v6714)
  t313 = zext<?>(v6750)
  t314 = zext<?>(v6758)
  t315 = (v6721 >> 0x36)
  t316 = concat(0x0, (extract<15:0>(v6766) + zext<?>(v6807)))
  t317 = zext<?>(v6821)
  t318 = (v6830 << 0x36)
  t319 = (v6734 & v6839)
  t320 = (v6841 | v6832)
  t321 = (v6857 & v6855)
  t322 = (v6848 >> 0x1d)
  t323 = (v6866 & v6855)
  t324 = (v6873 * 0x1818e353)
  t325 = (v6880 << 0x1d)
  t326 = (v6859 * 0x1818e353)
  t327 = (v6895 + v6902)
  t328 = (v6859 * 0x1210b6a)
  t329 = (v6929 << 0x1d)
  t330 = (v6931 + v6917)
  t331 = (v6917 & v6946)
  t332 = (v6946 & v6938)
  t333 = zext<?>(v6962)
  t334 = zext<?>(v6967)
  t335 = zext<?>(v6977)
  t336 = zext<?>(v6980)
  t337 = zext<?>(v6988)
  t338 = zext<?>(v6997)
  t339 = zext<?>(v7006)
  t340 = zext<?>(v7014)
  t341 = zext<?>(v7023)
  t342 = zext<?>(v7026)
  t343 = zext<?>(v7035)
  t344 = (v7043 >> 0x1b)
  t345 = zext<?>(v7052)
  t346 = zext<?>(v7057)
  t347 = (v6938 >> 0x1a)
  t348 = zext<?>(v7079)
  t349 = concat(0x0, (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v7112)
  t351 = zext<?>(v7123)
  t352 = zext<?>(v7132)
  t353 = (v7133 << 0x1b)
  t354 = (v7036 | v7143)
  t355 = zext<?>(v7159)
  t356 = zext<?>(v7167)
  t357 = zext<?>(v7175)
  t358 = zext<?>(v7180)
  t359 = zext<?>(v7188)
  t360 = zext<?>(v7196)
  t361 = zext<?>(v7201)
  t362 = zext<?>(v7210)
  t363 = zext<?>(v7215)
  t364 = (v6925 >> 0x1d)
  t365 = zext<?>(v7231)
  t366 = (v7240 >> 0x1d)
  t367 = zext<?>(v7249)
  t368 = (v7258 >> 0x36)
  t369 = concat(0x0, (((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v7292)
  t371 = (v6955 >> 0x35)
  t372 = zext<?>(v7310)
  t373 = zext<?>(v7318)
  t374 = zext<?>(v7326)
  t375 = zext<?>(v7334)
  t376 = concat(0x0, (((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v7359)
  t378 = zext<?>(v7367)
  t379 = concat(0x0, ((v7388 == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v7392)
  t381 = zext<?>(v7400)
  t382 = zext<?>(v7408)
  t383 = zext<?>(v7417)
  t384 = concat(extract<63:16>(v7418), (extract<15:0>(v7417) + zext<?>(v7427)))
  t385 = zext<?>(v7521)
  t386 = (v7150 & v7530)
  t387 = zext<?>(v7547)
  t388 = (v7548 << 0x36)
  t389 = (v7539 + v7556)
  t390 = (v7563 - v6545)
  t391 = (v7579 * v4043)
  t392 = (v7587 + v6580)
  t393 = (v7631 + v4554)
  t394 = (v7639 * v7655)
  t395 = (v7647 - v7657)
  t396 = (v7671 + v7669)
  t397 = (v7657 + v7612)
  t398 = (v7703 - v7695)
  t399 = (v7713 + v7695)
  t400 = (v7705 * v7723)
  t401 = (v7715 + v7725)
  t402 = (v7748 - v4458)
  t403 = (v7750 - v7758)
  t404 = (v7770 + v7768)
  t405 = (v7780 + v7758)
  t406 = (v7790 + v7782)
  t407 = (v7772 * v7723)
  t408 = (v7792 + v7800)
  t409 = (v7839 * v7655)
  t410 = (v7833 - v7847)
  t411 = (v7859 + v7851)
  t412 = (v7851 - v7869)
  t413 = (v7881 + v7873)
  t414 = (v7903 + v7895)
  t415 = (v7895 - v7913)
  t416 = (v7927 + v7925)
  t417 = (v7929 * v7723)
  t418 = (v7941 + v7847)
  t419 = (v7949 + v7869)
  t420 = (v7965 + v7913)
  t421 = (v7973 + v7937)
  t422 = (v7989 + v7981)
  t423 = (v7991 + v7435)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2056)
  t439 = extract<55:48>(v2056)
  t440 = extract<47:40>(v2056)
  t441 = extract<39:32>(v2056)
  t442 = extract<31:24>(v2056)
  t443 = extract<23:16>(v2056)
  t444 = extract<15:8>(v2056)
  t445 = extract<63:56>(v2048)
  t446 = extract<55:48>(v2048)
  t447 = extract<47:40>(v2048)
  t448 = extract<39:32>(v2048)
  t449 = extract<31:24>(v2048)
  t450 = extract<23:16>(v2048)
  t451 = extract<15:8>(v2048)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2055)
  t460 = extract<55:48>(v2055)
  t461 = extract<47:40>(v2055)
  t462 = extract<39:32>(v2055)
  t463 = extract<31:24>(v2055)
  t464 = extract<23:16>(v2055)
  t465 = extract<15:8>(v2055)
  t466 = extract<63:56>(v2054)
  t467 = extract<55:48>(v2054)
  t468 = extract<47:40>(v2054)
  t469 = extract<39:32>(v2054)
  t470 = extract<31:24>(v2054)
  t471 = extract<23:16>(v2054)
  t472 = extract<15:8>(v2054)
  t473 = extract<63:56>(v2051)
  t474 = extract<55:48>(v2051)
  t475 = extract<47:40>(v2051)
  t476 = extract<39:32>(v2051)
  t477 = extract<31:24>(v2051)
  t478 = extract<23:16>(v2051)
  t479 = extract<15:8>(v2051)
  t480 = extract<63:56>(v2247)
  t481 = extract<55:48>(v2247)
  t482 = extract<47:40>(v2247)
  t483 = extract<39:32>(v2247)
  t484 = extract<31:24>(v2247)
  t485 = extract<23:16>(v2247)
  t486 = extract<15:8>(v2247)
  t487 = extract<63:56>(v2058)
  t488 = extract<55:48>(v2058)
  t489 = extract<47:40>(v2058)
  t490 = extract<39:32>(v2058)
  t491 = extract<31:24>(v2058)
  t492 = extract<23:16>(v2058)
  t493 = extract<15:8>(v2058)
  t494 = extract<63:56>(v2053)
  t495 = extract<55:48>(v2053)
  t496 = extract<47:40>(v2053)
  t497 = extract<39:32>(v2053)
  t498 = extract<31:24>(v2053)
  t499 = extract<23:16>(v2053)
  t500 = extract<15:8>(v2053)
  t501 = extract<63:56>(v2057)
  t502 = extract<55:48>(v2057)
  t503 = extract<47:40>(v2057)
  t504 = extract<39:32>(v2057)
  t505 = extract<31:24>(v2057)
  t506 = extract<23:16>(v2057)
  t507 = extract<15:8>(v2057)
  t508 = extract<63:56>(v2792)
  t509 = extract<55:48>(v2792)
  t510 = extract<47:40>(v2792)
  t511 = extract<39:32>(v2792)
  t512 = extract<31:24>(v2792)
  t513 = extract<23:16>(v2792)
  t514 = extract<15:8>(v2792)
  t515 = extract<63:56>(v2831)
  t516 = extract<55:48>(v2831)
  t517 = extract<47:40>(v2831)
  t518 = extract<39:32>(v2831)
  t519 = extract<31:24>(v2831)
  t520 = extract<23:16>(v2831)
  t521 = extract<15:8>(v2831)
  t522 = (v2820 - v2811)
  t523 = (extract<31:0>(v2831) + zext<?>(v2851))
  t524 = extract<63:56>(v2875)
  t525 = extract<55:48>(v2875)
  t526 = extract<47:40>(v2875)
  t527 = extract<39:32>(v2875)
  t528 = extract<31:24>(v2875)
  t529 = extract<23:16>(v2875)
  t530 = extract<15:8>(v2875)
  t531 = extract<63:56>(v3042)
  t532 = extract<55:48>(v3042)
  t533 = extract<47:40>(v3042)
  t534 = extract<39:32>(v3042)
  t535 = extract<31:24>(v3042)
  t536 = extract<23:16>(v3042)
  t537 = extract<15:8>(v3042)
  t538 = extract<63:56>(v3126)
  t539 = extract<55:48>(v3126)
  t540 = extract<47:40>(v3126)
  t541 = extract<39:32>(v3126)
  t542 = extract<31:24>(v3126)
  t543 = extract<23:16>(v3126)
  t544 = extract<15:8>(v3126)
  t545 = extract<63:56>(v2829)
  t546 = extract<55:48>(v2829)
  t547 = extract<47:40>(v2829)
  t548 = extract<39:32>(v2829)
  t549 = extract<31:24>(v2829)
  t550 = extract<23:16>(v2829)
  t551 = extract<15:8>(v2829)
  t552 = extract<63:56>(v3789)
  t553 = extract<55:48>(v3789)
  t554 = extract<47:40>(v3789)
  t555 = extract<39:32>(v3789)
  t556 = extract<31:24>(v3789)
  t557 = extract<23:16>(v3789)
  t558 = extract<15:8>(v3789)
  t559 = (v3965 - v3972)
  t560 = (((v3903 == 1) ? 0x1 : 0x0) & 0x1)
  t561 = zext<?>(v3986)
  t562 = (extract<31:0>(v3984) & v3987)
  t563 = extract<63:56>(v3991)
  t564 = extract<55:48>(v3991)
  t565 = extract<47:40>(v3991)
  t566 = extract<39:32>(v3991)
  t567 = extract<31:24>(v3990)
  t568 = extract<23:16>(v3990)
  t569 = extract<15:8>(v3990)
  t570 = extract<63:56>(v4043)
  t571 = extract<55:48>(v4043)
  t572 = extract<47:40>(v4043)
  t573 = extract<39:32>(v4043)
  t574 = extract<31:24>(v4043)
  t575 = extract<23:16>(v4043)
  t576 = extract<15:8>(v4043)
  t577 = extract<63:56>(v4276)
  t578 = extract<55:48>(v4276)
  t579 = extract<47:40>(v4276)
  t580 = extract<39:32>(v4276)
  t581 = extract<31:24>(v4276)
  t582 = extract<23:16>(v4276)
  t583 = extract<15:8>(v4276)
  t584 = (v4425 - v4432)
  t585 = (extract<31:0>(v4444) & extract<31:0>(v4372))
  t586 = (extract<31:0>(v4522) & 0x1)
  t587 = extract<63:56>(v4525)
  t588 = extract<55:48>(v4525)
  t589 = extract<47:40>(v4525)
  t590 = extract<39:32>(v4525)
  t591 = extract<31:24>(v4524)
  t592 = extract<23:16>(v4524)
  t593 = extract<15:8>(v4524)
  t594 = extract<63:56>(v4554)
  t595 = extract<55:48>(v4554)
  t596 = extract<47:40>(v4554)
  t597 = extract<39:32>(v4554)
  t598 = extract<31:24>(v4554)
  t599 = extract<23:16>(v4554)
  t600 = extract<15:8>(v4554)
  t601 = extract<63:56>(v4458)
  t602 = extract<55:48>(v4458)
  t603 = extract<47:40>(v4458)
  t604 = extract<39:32>(v4458)
  t605 = extract<31:24>(v4458)
  t606 = extract<23:16>(v4458)
  t607 = extract<15:8>(v4458)
  t608 = extract<31:0>(v4646)
  t609 = extract<63:56>(v4719)
  t610 = extract<55:48>(v4719)
  t611 = extract<47:40>(v4719)
  t612 = extract<39:32>(v4719)
  t613 = extract<31:24>(v4719)
  t614 = extract<23:16>(v4719)
  t615 = extract<15:8>(v4719)
  t616 = extract<63:56>(v4732)
  t617 = extract<55:48>(v4732)
  t618 = extract<47:40>(v4732)
  t619 = extract<39:32>(v4732)
  t620 = extract<31:24>(v4732)
  t621 = extract<23:16>(v4732)
  t622 = extract<15:8>(v4732)
  t623 = extract<63:56>(v4745)
  t624 = extract<55:48>(v4745)
  t625 = extract<47:40>(v4745)
  t626 = extract<39:32>(v4745)
  t627 = extract<31:24>(v4745)
  t628 = extract<23:16>(v4745)
  t629 = extract<15:8>(v4745)
  t630 = extract<31:0>(v2057)
  t631 = extract<63:56>(v4759)
  t632 = extract<55:48>(v4759)
  t633 = extract<47:40>(v4759)
  t634 = extract<39:32>(v4759)
  t635 = extract<63:56>(v4990)
  t636 = extract<55:48>(v4990)
  t637 = extract<47:40>(v4990)
  t638 = extract<39:32>(v4990)
  t639 = extract<31:24>(v4990)
  t640 = extract<23:16>(v4990)
  t641 = extract<15:8>(v4990)
  t642 = extract<63:56>(v5058)
  t643 = extract<55:48>(v5058)
  t644 = extract<47:40>(v5058)
  t645 = extract<39:32>(v5058)
  t646 = extract<31:24>(v5058)
  t647 = extract<23:16>(v5058)
  t648 = extract<15:8>(v5058)
  t649 = extract<63:56>(v5123)
  t650 = extract<55:48>(v5123)
  t651 = extract<47:40>(v5123)
  t652 = extract<39:32>(v5123)
  t653 = extract<31:24>(v5123)
  t654 = extract<23:16>(v5123)
  t655 = extract<15:8>(v5123)
  t656 = (((v3599 == 0) ? 0x1 : 0x0) & 0x8c)
  t657 = zext<?>(v5209)
  t658 = extract<63:56>(v5245)
  t659 = extract<55:48>(v5245)
  t660 = extract<47:40>(v5245)
  t661 = extract<39:32>(v5245)
  t662 = extract<31:24>(v5245)
  t663 = extract<23:16>(v5245)
  t664 = extract<15:8>(v5245)
  t665 = (extract<31:0>(v5313) & 0xa0c54eb)
  t666 = (v5297 - v5281)
  t667 = (extract<31:0>(v5306) + zext<?>(v5330))
  t668 = (v5297 - v5345)
  t669 = (v5336 - (v5320 + zext<?>(v5354)))
  t670 = (v5360 + 0xd062a75)
  t671 = extract<63:56>(v5509)
  t672 = extract<55:48>(v5509)
  t673 = extract<47:40>(v5509)
  t674 = extract<39:32>(v5509)
  t675 = extract<31:24>(v5509)
  t676 = extract<23:16>(v5509)
  t677 = extract<15:8>(v5509)
  t678 = extract<63:56>(v5613)
  t679 = extract<55:48>(v5613)
  t680 = extract<47:40>(v5613)
  t681 = extract<39:32>(v5613)
  t682 = extract<31:24>(v5613)
  t683 = extract<23:16>(v5613)
  t684 = extract<15:8>(v5613)
  t685 = (v5636 - 0x50)
  t686 = (extract<31:0>(v5651) + zext<?>(v5645))
  t687 = extract<63:56>(v5690)
  t688 = extract<55:48>(v5690)
  t689 = extract<47:40>(v5690)
  t690 = extract<39:32>(v5690)
  t691 = extract<31:24>(v5690)
  t692 = extract<23:16>(v5690)
  t693 = extract<15:8>(v5690)
  t694 = extract<31:0>(v5823)
  t695 = (v5832 & 0x1ffffff)
  t696 = extract<31:0>(v5819)
  t697 = (v5913 & 0x1ffffff)
  t698 = (v5884 & 0x1ffffff)
  t699 = extract<31:0>(v5994)
  t700 = extract<31:0>(v5924)
  t701 = (v6018 << 0x6)
  t702 = (v6021 - extract<31:0>(v5924))
  t703 = (extract<31:0>(v6063) * 0x33)
  t704 = (extract<95:64>((zext<?>(v6063) * 0x42a9008800000000)) + v6070)
  t705 = (extract<95:64>((zext<?>(v6088) * 0xc74be00668552011)) + v6029)
  t706 = ((v6104 + v6095) + zext<?>(v6115))
  t707 = extract<31:0>(v6113)
  t708 = (v6130 & 0x1ffffff)
  t709 = (v6141 & 0x928493)
  t710 = (v6144 + v6144)
  t711 = extract<31:0>((0x1928493 + v6113))
  t712 = (v6161 & 0x1ffffff)
  t713 = -(v6152)
  t714 = extract<31:0>((v6113 + v6173))
  t715 = (v6181 + 0x1928493)
  t716 = (v6184 & 0x1ffffff)
  t717 = extract<31:0>(v6203)
  t718 = (v6210 & 0x1ffffff)
  t719 = (extract<31:0>(v6223) & 0x193bcff)
  t720 = (v6193 - v6164)
  t721 = (v6164 - v6133)
  t722 = ((extract<31:0>(v6203) + 0x1c9de7f) + zext<?>(v6257))
  t723 = (v6263 - v6230)
  t724 = (v6274 - extract<31:0>(v6253))
  t725 = (v6121 << 0xe)
  t726 = (extract<31:0>(v6318) | v6308)
  t727 = (v6283 & 0x1ffffff)
  t728 = (v6263 & 0x1ffffff)
  t729 = (extract<31:0>(v6349) & 0x20af)
  t730 = (v6230 + extract<31:0>(v6253))
  t731 = -(v6364)
  t732 = (v6373 & 0x1ffffff)
  t733 = (extract<31:0>(v6396) & extract<31:0>(v6253))
  t734 = (v6333 - v6341)
  t735 = (extract<31:0>(v6421) | v6398)
  t736 = (v6423 + v6356)
  t737 = (v6341 - v6213)
  t738 = (extract<31:0>(v6448) - v6431)
  t739 = (v6456 + 0x1057)
  t740 = extract<63:56>(v6580)
  t741 = extract<55:48>(v6580)
  t742 = extract<47:40>(v6580)
  t743 = extract<39:32>(v6580)
  t744 = extract<31:24>(v6580)
  t745 = extract<23:16>(v6580)
  t746 = extract<15:8>(v6580)
  t747 = extract<31:0>(v6642)
  t748 = extract<31:0>(v6721)
  t749 = (v6723 & 0x7ffffff)
  t750 = (v6692 & 0x7ffffff)
  t751 = extract<31:0>(v6813)
  t752 = extract<63:56>(v6880)
  t753 = extract<55:48>(v6880)
  t754 = extract<47:40>(v6880)
  t755 = extract<39:32>(v6880)
  t756 = extract<31:24>(v6880)
  t757 = extract<23:16>(v6880)
  t758 = extract<15:8>(v6880)
  t759 = extract<63:56>(v6902)
  t760 = extract<55:48>(v6902)
  t761 = extract<47:40>(v6902)
  t762 = extract<39:32>(v6902)
  t763 = extract<31:24>(v6902)
  t764 = extract<23:16>(v6902)
  t765 = extract<15:8>(v6902)
  t766 = extract<31:0>(v6938)
  t767 = (v6962 & 0x7ffffff)
  t768 = (v6977 & 0x460cb9)
  t769 = (v6980 + v6980)
  t770 = (0x460cb9 + extract<31:0>(v6938))
  t771 = (v6997 & 0x7ffffff)
  t772 = -(v6988)
  t773 = extract<31:0>((v7015 + v6938))
  t774 = (v7023 + 0x460cb9)
  t775 = (v7026 & 0x7ffffff)
  t776 = extract<31:0>(v7045)
  t777 = (v7052 & 0x7ffffff)
  t778 = extract<31:24>(v7057)
  t779 = extract<23:16>(v7057)
  t780 = extract<15:8>(v7057)
  t781 = (extract<31:0>(v7072) & 0x527138c)
  t782 = (v7035 - v7006)
  t783 = (v7006 - v6967)
  t784 = ((extract<31:0>(v7045) + 0x69389c6) + zext<?>(v7106))
  t785 = (v7112 - v7079)
  t786 = (v7123 - extract<31:0>(v7102))
  t787 = (v7132 & 0x7ffffff)
  t788 = (v7112 & 0x7ffffff)
  t789 = (extract<31:0>(v6859) * 0x1fffffea)
  t790 = (v6821 >> 0x4)
  t791 = (v7180 & 0x3f)
  t792 = (v7188 * 0x1818e353)
  t793 = (v7196 + v7175)
  t794 = (extract<31:0>(v6873) * 0x1210b6a)
  t795 = (v7210 + v7201)
  t796 = (extract<31:0>(v7224) + v7215)
  t797 = (extract<31:0>(v7242) + v7231)
  t798 = (v6902 - v6948)
  t799 = (v6955 - v6948)
  t800 = ((extract<31:0>(v7282) + v7249) + zext<?>(v7286))
  t801 = (v7292 << 0x5)
  t802 = (extract<31:0>(v7301) | v7310)
  t803 = (v7292 << 0x4)
  t804 = (v7318 & 0xd3)
  t805 = (v7159 - v7167)
  t806 = (v7079 | extract<31:0>(v7102))
  t807 = -(v7359)
  t808 = (v7367 & 0x7ffffff)
  t809 = (extract<31:0>(v7390) & extract<31:0>(v7102))
  t810 = (v7392 | extract<31:0>(v7357))
  t811 = (v7400 + v7334)
  t812 = (extract<31:0>(v7260) | v7326)
  t813 = (v7167 - v7057)
  t814 = extract<63:56>(v7435)
  t815 = extract<55:48>(v7435)
  t816 = extract<47:40>(v7435)
  t817 = extract<39:32>(v7435)
  t818 = extract<31:24>(v7435)
  t819 = extract<23:16>(v7435)
  t820 = extract<15:8>(v7435)
  t821 = extract<63:56>(v7448)
  t822 = extract<55:48>(v7448)
  t823 = extract<47:40>(v7448)
  t824 = extract<39:32>(v7448)
  t825 = extract<31:24>(v7448)
  t826 = extract<23:16>(v7448)
  t827 = extract<15:8>(v7448)
  t828 = extract<63:56>(v7461)
  t829 = extract<55:48>(v7461)
  t830 = extract<47:40>(v7461)
  t831 = extract<39:32>(v7461)
  t832 = extract<31:24>(v7461)
  t833 = extract<23:16>(v7461)
  t834 = extract<15:8>(v7461)
  t835 = extract<63:56>(v7474)
  t836 = extract<55:48>(v7474)
  t837 = extract<47:40>(v7474)
  t838 = extract<39:32>(v7474)
  t839 = extract<31:24>(v7474)
  t840 = extract<23:16>(v7474)
  t841 = extract<15:8>(v7474)
  t842 = extract<63:56>(v7487)
  t843 = extract<55:48>(v7487)
  t844 = extract<47:40>(v7487)
  t845 = extract<39:32>(v7487)
  t846 = extract<31:24>(v7487)
  t847 = extract<23:16>(v7487)
  t848 = extract<15:8>(v7487)
  t849 = extract<63:56>(v7500)
  t850 = extract<55:48>(v7500)
  t851 = extract<47:40>(v7500)
  t852 = extract<39:32>(v7500)
  t853 = extract<31:24>(v7500)
  t854 = extract<23:16>(v7500)
  t855 = extract<15:8>(v7500)
  t856 = (extract<31:0>(v7513) - v7408)
  t857 = (v7521 + 0x69)
  t858 = extract<63:56>(v7591)
  t859 = extract<55:48>(v7591)
  t860 = extract<47:40>(v7591)
  t861 = extract<39:32>(v7591)
  t862 = extract<31:24>(v7591)
  t863 = extract<23:16>(v7591)
  t864 = extract<15:8>(v7591)
  t865 = extract<63:56>(v7729)
  t866 = extract<55:48>(v7729)
  t867 = extract<47:40>(v7729)
  t868 = extract<39:32>(v7729)
  t869 = extract<31:24>(v7729)
  t870 = extract<23:16>(v7729)
  t871 = extract<15:8>(v7729)
  t872 = extract<63:56>(v7804)
  t873 = extract<55:48>(v7804)
  t874 = extract<47:40>(v7804)
  t875 = extract<39:32>(v7804)
  t876 = extract<31:24>(v7804)
  t877 = extract<23:16>(v7804)
  t878 = extract<15:8>(v7804)
  t879 = extract<7:0>(v8089)
  t880 = (0x2 * extract<7:0>(v8089))
  t881 = (0x3 * extract<7:0>(v8089))
  t882 = (0x4 * extract<7:0>(v8089))
  t883 = (0x5 * extract<7:0>(v8089))
  t884 = (0x6 * extract<7:0>(v8089))
  t885 = (0x7 * extract<7:0>(v8089))
  t886 = (0x8 * extract<7:0>(v8089))
  t887 = (0x9 * extract<7:0>(v8089))
  t888 = (0xa * extract<7:0>(v8089))
  t889 = (0xb * extract<7:0>(v8089))
  t890 = (0xc * extract<7:0>(v8089))
  t891 = (0xd * extract<7:0>(v8089))
  t892 = (0xe * extract<7:0>(v8089))
  t893 = (0xf * extract<7:0>(v8089))
  t894 = (0x10 * extract<7:0>(v8089))
  t895 = (0x11 * extract<7:0>(v8089))
  t896 = (0x12 * extract<7:0>(v8089))
  t897 = (0x13 * extract<7:0>(v8089))
  t898 = (0x14 * extract<7:0>(v8089))
  t899 = (0x15 * extract<7:0>(v8089))
  t900 = (0x16 * extract<7:0>(v8089))
  t901 = (0x17 * extract<7:0>(v8089))
  t902 = (0x18 * extract<7:0>(v8089))
  t903 = (0x19 * extract<7:0>(v8089))
  t904 = (0x1a * extract<7:0>(v8089))
  t905 = (0x1b * extract<7:0>(v8089))
  t906 = (0x1c * extract<7:0>(v8089))
  t907 = (0x1d * extract<7:0>(v8089))
  t908 = (0x1e * extract<7:0>(v8089))
  t909 = (0x1f * extract<7:0>(v8089))
  t910 = (0x20 * extract<7:0>(v8089))
  t911 = (0x21 * extract<7:0>(v8089))
  t912 = (0x22 * extract<7:0>(v8089))
  t913 = (0x23 * extract<7:0>(v8089))
  t914 = (0x24 * extract<7:0>(v8089))
  t915 = (0x25 * extract<7:0>(v8089))
  t916 = (0x26 * extract<7:0>(v8089))
  t917 = (0x27 * extract<7:0>(v8089))
  t918 = (0x28 * extract<7:0>(v8089))
  t919 = (0x29 * extract<7:0>(v8089))
  t920 = (0x2a * extract<7:0>(v8089))
  t921 = (0x2b * extract<7:0>(v8089))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813ed261: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e12870: mov rbp, rsp
    rbp = v2770;

    // 0x180e1287a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180e12883: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e12895: mov rax, rdx
    rax = v2805;

    // 0x180e12898: and rax, rsi
    rax = t1;

    // 0x180e1289b: lea rcx, [rdx + 0x60]
    rcx = t2;

    // 0x180e1289f: and rcx, rsi
    rcx = t3;

    // 0x180e128a2: mov rsi, rdx
    rsi = v2805;

    // 0x180e128a5: mov r10, rdx
    r10 = v2805;

    // 0x180e128a8: shr rsi, 0x24
    rsi = t4;

    // 0x180e128b6: adc esi, 0
    rsi = t5;

    // 0x180e128b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180e128c1: shl rsi, 0x24
    rsi = t6;

    // 0x180e128c5: or rsi, rcx
    rsi = t7;

    // 0x180e1292a: sub rcx, rsi
    rcx = t8;

    // 0x180e1292d: mov r9, rcx
    r9 = v2990;

    // 0x180e1293a: mov rdi, r8
    rdi = v2792;

    // 0x180e1293d: xor rdi, rsi
    rdi = t9;

    // 0x180e12940: imul rdi, rsi
    rdi = t10;

    // 0x180e12944: mov rcx, rdi
    rcx = v3011;

    // 0x180e12947: shr rcx, 0x3c
    rcx = t11;

    // 0x180e1294b: mov rdx, rdi
    rdx = v3011;

    // 0x180e1294e: shr rdx, 0x20
    rdx = t12;

    // 0x180e12952: shr rdx, cl
    rdx = t13;

    // 0x180e12958: imul r9, rax
    r9 = v2998;

    // 0x180e12960: xor rdx, rdi
    rdx = t14;

    // 0x180e12963: imul rdx, rsi
    rdx = t15;

    // 0x180e12971: mov rsi, r8
    rsi = v2792;

    // 0x180e12974: xor rsi, rax
    rsi = t16;

    // 0x180e12977: imul rsi, rax
    rsi = t17;

    // 0x180e1297b: mov rcx, rsi
    rcx = v3079;

    // 0x180e1297e: shr rcx, 0x3c
    rcx = t18;

    // 0x180e12982: mov rdi, rsi
    rdi = v3079;

    // 0x180e12985: shr rdi, 0x20
    rdi = t19;

    // 0x180e12989: shr rdi, cl
    rdi = t20;

    // 0x180e1298c: xor rdi, rsi
    rdi = t21;

    // 0x180e1298f: imul rdi, rax
    rdi = t22;

    // 0x180e12993: xor rdx, rdi
    rdx = t23;

    // 0x180e12996: mov r9, rdi
    r9 = v3115;

    // 0x180e129a3: xor rax, rdx
    rax = t24;

    // 0x180e129b0: mov rdi, r8
    rdi = v2792;

    // 0x180e129b3: xor rdi, rsi
    rdi = t25;

    // 0x180e129b6: imul rdi, rsi
    rdi = t26;

    // 0x180e129ba: mov rcx, rdi
    rcx = v3148;

    // 0x180e129bd: shr rcx, 0x3c
    rcx = t27;

    // 0x180e129c1: mov rdx, rdi
    rdx = v3148;

    // 0x180e129c4: shr rdx, 0x20
    rdx = t28;

    // 0x180e129c8: shr rdx, cl
    rdx = t29;

    // 0x180e129cb: xor rdx, rdi
    rdx = t30;

    // 0x180e129ce: imul rdx, rsi
    rdx = t31;

    // 0x180e129d2: xor rdx, r9
    rdx = t32;

    // 0x180e129d5: mov r11, r9
    r11 = v3126;

    // 0x180e129e6: xor r8, rsi
    r8 = t33;

    // 0x180e129e9: imul r8, rsi
    r8 = t34;

    // 0x180e129ed: mov rcx, r8
    rcx = v3217;

    // 0x180e129f0: shr rcx, 0x3c
    rcx = t35;

    // 0x180e129f4: mov r9, r8
    r9 = v3217;

    // 0x180e129f7: shr r9, 0x20
    r9 = t36;

    // 0x180e129fb: shr r9, cl
    r9 = t37;

    // 0x180e12a08: xor rdi, rdx
    rdi = t38;

    // 0x180e12a0b: xor r9, r8
    r9 = t39;

    // 0x180e12a0e: imul r9, rsi
    r9 = t40;

    // 0x180e12a12: xor r9, r11
    r9 = t41;

    // 0x180e12a1f: xor r8, r9
    r8 = t42;

    // 0x180e12a22: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e12a34: mov r9, rcx
    r9 = v3282;

    // 0x180e12a37: mov rbx, rcx
    rbx = v3282;

    // 0x180e12a3a: xor r9, rsi
    r9 = v3284;

    // 0x180e12a41: mov rcx, r9
    rcx = v3297;

    // 0x180e12a48: mov rdx, r9
    rdx = v3297;

    // 0x180e12a5f: mov r11, rbx
    r11 = v3288;

    // 0x180e12a62: xor r11, r9
    r11 = v3333;

    // 0x180e12a69: mov rcx, r11
    rcx = v3344;

    // 0x180e12a70: mov r15, r11
    r15 = v3344;

    // 0x180e12aaa: mov r9, rbx
    r9 = v3288;

    // 0x180e12ab4: xor r9, rdx
    r9 = v3424;

    // 0x180e12abb: mov rcx, r9
    rcx = v3446;

    // 0x180e12ac2: mov r11, r9
    r11 = v3446;

    // 0x180e12afb: mov r11, rbx
    r11 = v3288;

    // 0x180e12afe: xor r11, rdx
    r11 = v3522;

    // 0x180e12b05: mov rcx, r11
    rcx = v3533;

    // 0x180e12b0c: mov rbx, r11
    rbx = v3533;

    // 0x180e12b1d: or rdi, rax
    rdi = t43;

    // 0x180e12b25: or rdi, r8
    rdi = t44;

    // 0x180e12b28: sete al
    rax = t45;

    // 0x180e12b70: mov rdx, r10
    rdx = v2829;

    // 0x180e12b73: xor rdx, r12
    rdx = t46;

    // 0x180e12b76: imul rdx, r12
    rdx = t47;

    // 0x180e12b7a: mov rcx, rdx
    rcx = v3691;

    // 0x180e12b7d: shr rcx, 0x3c
    rcx = t48;

    // 0x180e12b81: mov rdi, rdx
    rdi = v3691;

    // 0x180e12b84: shr rdi, 0x20
    rdi = t49;

    // 0x180e12b88: shr rdi, cl
    rdi = t50;

    // 0x180e12b95: mov r8, r10
    r8 = v2829;

    // 0x180e12b98: xor r8, r11
    r8 = t51;

    // 0x180e12b9b: imul r8, r11
    r8 = t52;

    // 0x180e12b9f: mov rcx, r8
    rcx = v3731;

    // 0x180e12ba2: shr rcx, 0x3c
    rcx = t53;

    // 0x180e12ba6: mov rax, r8
    rax = v3731;

    // 0x180e12ba9: shr rax, 0x20
    rax = t54;

    // 0x180e12bad: shr rax, cl
    rax = t55;

    // 0x180e12bb0: xor rdi, rdx
    rdi = t56;

    // 0x180e12bb3: imul rdi, r12
    rdi = t57;

    // 0x180e12bb7: xor rax, r8
    rax = t58;

    // 0x180e12bba: imul rax, r11
    rax = t59;

    // 0x180e12bbe: xor rdi, rax
    rdi = t60;

    // 0x180e12bc1: mov rdx, rax
    rdx = v3778;

    // 0x180e12bce: xor rax, rdi
    rax = t61;

    // 0x180e12bdb: mov r8, r10
    r8 = v2829;

    // 0x180e12be2: xor r8, rdi
    r8 = t62;

    // 0x180e12be5: imul r8, rdi
    r8 = t63;

    // 0x180e12be9: mov rcx, r8
    rcx = v3822;

    // 0x180e12bec: shr rcx, 0x3c
    rcx = t64;

    // 0x180e12bf0: mov r11, r8
    r11 = v3822;

    // 0x180e12bf3: shr r11, 0x20
    r11 = t65;

    // 0x180e12bf7: shr r11, cl
    r11 = t66;

    // 0x180e12bfa: xor r11, r8
    r11 = t67;

    // 0x180e12bfd: imul r11, rdi
    r11 = t68;

    // 0x180e12c01: xor r11, rdx
    r11 = t69;

    // 0x180e12c12: xor rcx, r11
    rcx = t70;

    // 0x180e12c1b: or rcx, rax
    rcx = t71;

    // 0x180e12c1e: sete al
    rax = t72;

    // 0x180e12c2b: mov r11, r10
    r11 = v2829;

    // 0x180e12c2e: xor r11, r8
    r11 = t73;

    // 0x180e12c31: imul r11, r8
    r11 = t74;

    // 0x180e12c35: mov rcx, r11
    rcx = v3918;

    // 0x180e12c38: shr rcx, 0x3c
    rcx = t75;

    // 0x180e12c3c: mov r12, r11
    r12 = v3918;

    // 0x180e12c3f: shr r12, 0x20
    r12 = t76;

    // 0x180e12c43: shr r12, cl
    r12 = t77;

    // 0x180e12c46: xor r12, r11
    r12 = t78;

    // 0x180e12c49: imul r12, r8
    r12 = t79;

    // 0x180e12c4d: and al, bl
    rax = t80;

    // 0x180e12c4f: xor r12, rdx
    r12 = t81;

    // 0x180e12c64: sete cl
    rcx = t82;

    // 0x180e12c67: movzx eax, al
    rax = t83;

    // 0x180e12c6a: and ecx, eax
    rcx = t84;

    // 0x180e12c73: or r9, qword ptr [rbp - 0x30]
    r9 = v3520;

    // 0x180e12c7a: or r14, rsi
    r14 = v3422;

    // 0x180e12c85: or rcx, rax
    rcx = t85;

    // 0x180e12c8f: or r14, rcx
    r14 = t86;

    // 0x180e12c9c: imul rax, r14
    rax = t87;

    // 0x180e12ca0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x180e12ca7: mov r11, qword ptr [r14 + 0x38]
    r11 = v2050;

    // 0x180e12cb5: mov rdi, r11
    rdi = v4076;

    // 0x180e12cb8: xor rdi, rdx
    rdi = t88;

    // 0x180e12cbb: imul rdi, rdx
    rdi = t89;

    // 0x180e12cbf: mov rcx, rdi
    rcx = v4089;

    // 0x180e12cc2: shr rcx, 0x3c
    rcx = t90;

    // 0x180e12cc6: mov rsi, rdi
    rsi = v4089;

    // 0x180e12cc9: shr rsi, 0x20
    rsi = t91;

    // 0x180e12ccd: shr rsi, cl
    rsi = t92;

    // 0x180e12cda: add rcx, rax
    rcx = t93;

    // 0x180e12cdd: mov rbx, rcx
    rbx = v4120;

    // 0x180e12ce0: xor rsi, rdi
    rsi = t94;

    // 0x180e12ce3: imul rsi, rdx
    rsi = t95;

    // 0x180e12cf1: mov rdi, r11
    rdi = v4076;

    // 0x180e12cf4: xor rdi, rdx
    rdi = t96;

    // 0x180e12cf7: imul rdi, rdx
    rdi = t97;

    // 0x180e12cfb: mov rcx, rdi
    rcx = v4152;

    // 0x180e12cfe: shr rcx, 0x3c
    rcx = t98;

    // 0x180e12d02: mov rax, rdi
    rax = v4152;

    // 0x180e12d05: shr rax, 0x20
    rax = t99;

    // 0x180e12d09: shr rax, cl
    rax = t100;

    // 0x180e12d0c: xor rax, rdi
    rax = t101;

    // 0x180e12d0f: imul rax, rdx
    rax = t102;

    // 0x180e12d13: xor rsi, rax
    rsi = t103;

    // 0x180e12d20: mov r8, r11
    r8 = v4076;

    // 0x180e12d23: xor r8, rdi
    r8 = t104;

    // 0x180e12d26: imul r8, rdi
    r8 = t105;

    // 0x180e12d2a: mov rcx, r8
    rcx = v4210;

    // 0x180e12d2d: shr rcx, 0x3c
    rcx = t106;

    // 0x180e12d31: mov r9, r8
    r9 = v4210;

    // 0x180e12d34: shr r9, 0x20
    r9 = t107;

    // 0x180e12d38: shr r9, cl
    r9 = t108;

    // 0x180e12d45: add rdx, rsi
    rdx = t109;

    // 0x180e12d48: xor r9, r8
    r9 = t110;

    // 0x180e12d4b: imul r9, rdi
    r9 = t111;

    // 0x180e12d4f: xor r9, rax
    r9 = t112;

    // 0x180e12d5c: xor rdi, r9
    rdi = t113;

    // 0x180e12d5f: imul rbx, qword ptr [r14 + 0xf8]
    rbx = t114;

    // 0x180e12d78: mov rsi, r11
    rsi = v4076;

    // 0x180e12d7b: xor rsi, rbx
    rsi = t115;

    // 0x180e12d7e: imul rsi, rbx
    rsi = t116;

    // 0x180e12d82: mov rcx, rsi
    rcx = v4302;

    // 0x180e12d85: shr rcx, 0x3c
    rcx = t117;

    // 0x180e12d89: mov r8, rsi
    r8 = v4302;

    // 0x180e12d8c: shr r8, 0x20
    r8 = t118;

    // 0x180e12d90: shr r8, cl
    r8 = t119;

    // 0x180e12d93: xor r8, rsi
    r8 = t120;

    // 0x180e12d96: imul r8, rbx
    r8 = t121;

    // 0x180e12d9a: xor r8, rax
    r8 = t122;

    // 0x180e12da7: xor rcx, r8
    rcx = t123;

    // 0x180e12dac: or rcx, rdi
    rcx = t124;

    // 0x180e12daf: sete sil
    rsi = t125;

    // 0x180e12dbd: mov r8, r11
    r8 = v4076;

    // 0x180e12dc0: xor r8, rdi
    r8 = t126;

    // 0x180e12dc3: imul r8, rdi
    r8 = t127;

    // 0x180e12dc7: mov rcx, r8
    rcx = v4385;

    // 0x180e12dca: shr rcx, 0x3c
    rcx = t128;

    // 0x180e12dce: mov r9, r8
    r9 = v4385;

    // 0x180e12dd1: shr r9, 0x20
    r9 = t129;

    // 0x180e12dd5: shr r9, cl
    r9 = t130;

    // 0x180e12dd8: xor r9, r8
    r9 = t131;

    // 0x180e12ddb: imul r9, rdi
    r9 = t132;

    // 0x180e12ddf: xor r9, rax
    r9 = t133;

    // 0x180e12df4: sete al
    rax = t134;

    // 0x180e12df7: and eax, esi
    rax = t135;

    // 0x180e12df9: imul rax, rdx
    rax = t136;

    // 0x180e12dfd: mov rdi, rax
    rdi = v4454;

    // 0x180e12e0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180e12e0e: xor rdx, rax
    rdx = t137;

    // 0x180e12e11: imul rdx, rax
    rdx = t138;

    // 0x180e12e15: mov rcx, rdx
    rcx = v4471;

    // 0x180e12e18: shr rcx, 0x3c
    rcx = t139;

    // 0x180e12e1c: mov r8, rdx
    r8 = v4471;

    // 0x180e12e1f: shr r8, 0x20
    r8 = t140;

    // 0x180e12e23: shr r8, cl
    r8 = t141;

    // 0x180e12e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3601;

    // 0x180e12e3b: and esi, r9d
    rsi = t142;

    // 0x180e12e42: xor r8, rdx
    r8 = t143;

    // 0x180e12e45: imul r8, rax
    r8 = t144;

    // 0x180e12e49: xor r8, qword ptr [rbp - 0x28]
    r8 = t145;

    // 0x180e12e4d: mov r9, r8
    r9 = v4554;

    // 0x180e12e6f: sub r8, rdi
    r8 = t146;

    // 0x180e12e72: add r8, 0xad51
    r8 = t147;

    // 0x180e12e79: imul r8, rcx
    r8 = v4608;

    // 0x180e12e7d: lea rdx, [rdi + r8]
    rdx = t148;

    // 0x180e12e81: mov rcx, r9
    rcx = v4561;

    // 0x180e12e84: sub rcx, rdx
    rcx = t149;

    // 0x180e12e91: add rdi, rcx
    rdi = t150;

    // 0x180e12e94: imul rdi, rsi
    rdi = t151;

    // 0x180e12e98: mov r9b, byte ptr [rbp - 0x80]
    r9 = t152;

    // 0x180e12e9c: mov ecx, r9d
    rcx = t153;

    // 0x180e12e9f: and cl, r13b
    rcx = t154;

    // 0x180e12ea2: add rdx, rdi
    rdx = t155;

    // 0x180e12eaf: sub r12, rdx
    r12 = t156;

    // 0x180e12eb6: imul r12, r13
    r12 = v4668;

    // 0x180e12eba: mov rax, qword ptr [rbp - 0x98]
    rax = v3502;

    // 0x180e12ec5: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x180e12ecc: mov r10, qword ptr [r14 + 8]
    r10 = v2059;

    // 0x180e12ed0: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180e12edb: mov rax, qword ptr [r14 + 0x80]
    rax = v2049;

    // 0x180e12ee6: mov rax, qword ptr [r14 + 0xf0]
    rax = v2247;

    // 0x180e12ef4: mov rax, qword ptr [r14 + 0x138]
    rax = v2053;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    rax = t157;

    // 0x180e12f0a: mov rax, qword ptr [rbp - 0x90]
    rax = v2875;

    // 0x180e12f11: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3042;

    // 0x180e12f1d: sete cl
    rcx = t158;

    // 0x180e12f20: and cl, r9b
    rcx = t158;

    // 0x180e12f26: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3642;

    // 0x180e12f30: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3288;

    // 0x180e12f37: xor r9, rbx
    r9 = v4291;

    // 0x180e12f3e: mov rcx, r9
    rcx = v4829;

    // 0x180e12f45: mov rax, r9
    rax = v4829;

    // 0x180e12f60: mov rcx, rax
    rcx = v4869;

    // 0x180e12f63: sub rcx, rdx
    rcx = t159;

    // 0x180e12f66: sub rcx, r12
    rcx = t160;

    // 0x180e12f73: add r9, rcx
    r9 = t161;

    // 0x180e12f80: mov rax, qword ptr [rbp - 0x38]
    rax = v2829;

    // 0x180e12f84: xor rax, r14
    rax = t162;

    // 0x180e12f87: imul rax, r14
    rax = t163;

    // 0x180e12f8b: mov rcx, rax
    rcx = v4926;

    // 0x180e12f8e: shr rcx, 0x3c
    rcx = t164;

    // 0x180e12f92: mov r15, rax
    r15 = v4926;

    // 0x180e12f95: shr r15, 0x20
    r15 = t165;

    // 0x180e12f99: shr r15, cl
    r15 = t166;

    // 0x180e12fa0: lea rsi, [r12 + r9]
    rsi = v4678;

    // 0x180e12fae: sub rbx, rdx
    rbx = t167;

    // 0x180e12fb1: sub rbx, rsi
    rbx = t168;

    // 0x180e12fb4: xor r15, rax
    r15 = t169;

    // 0x180e12fb7: imul r15, r14
    r15 = t170;

    // 0x180e12fbb: xor r15, qword ptr [rbp - 0x70]
    r15 = t171;

    // 0x180e12fc3: sub r15, rdx
    r15 = t172;

    // 0x180e12fc6: sub r15, r12
    r15 = t173;

    // 0x180e12fc9: sub r15, r9
    r15 = v5016;

    // 0x180e12fcc: imul rbx, qword ptr [rbp - 0x30]
    rbx = v4971;

    // 0x180e12fd1: sub r15, rbx
    r15 = t174;

    // 0x180e12fde: add rdx, r15
    rdx = t175;

    // 0x180e12fe1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4458;

    // 0x180e12fe8: mov rax, qword ptr [rbp - 0x20]
    rax = v4691;

    // 0x180e12fec: add rax, rcx
    rax = t176;

    // 0x180e12ff3: add r8, rax
    r8 = t177;

    // 0x180e12ff6: add r8, rdi
    r8 = t178;

    // 0x180e12ff9: add r8, rsi
    r8 = t179;

    // 0x180e12ffc: add r8, rbx
    r8 = t180;

    // 0x180e13009: add rax, r8
    rax = t181;

    // 0x180e1300c: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t182;

    // 0x180e13014: add rax, rdx
    rax = t183;

    // 0x180e13025: mov rax, qword ptr [rbp - 0xb8]
    rax = v2866;

    // 0x180e1302f: sub r11, rdx
    r11 = t184;

    // 0x180e1303c: add rsi, r11
    rsi = t185;

    // 0x180e13041: mov cl, byte ptr [rbp - 0x68]
    rcx = t186;

    // 0x180e13046: mov bl, byte ptr [rbp - 0x58]
    rbx = t187;

    // 0x180e13049: or bl, cl
    rbx = t187;

    // 0x180e1304b: and bl, al
    rbx = t188;

    // 0x180e1304d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4043;

    // 0x180e13054: mov rdi, r8
    rdi = v5198;

    // 0x180e13057: or rdi, r13
    rdi = t189;

    // 0x180e1305a: movzx eax, bl
    rax = t190;

    // 0x180e1305d: mov rcx, rax
    rcx = v5211;

    // 0x180e13060: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4802;

    // 0x180e13064: or rcx, rbx
    rcx = v5213;

    // 0x180e13067: or rcx, rdi
    rcx = t191;

    // 0x180e13077: imul rsi, rcx
    rsi = t192;

    // 0x180e1307b: add rdi, rsi
    rdi = t193;

    // 0x180e1308c: and rsi, r10
    rsi = t194;

    // 0x180e1308f: add rsi, rsi
    rsi = t195;

    // 0x180e1309c: lea rdx, [r10 + rdi]
    rdx = t196;

    // 0x180e130a0: mov r9, rdx
    r9 = v5283;

    // 0x180e130a3: sub rdx, rsi
    rdx = t197;

    // 0x180e130b0: and r9, r11
    r9 = t198;

    // 0x180e130b3: mov rsi, r10
    rsi = v4704;

    // 0x180e130b6: shr rsi, 0x24
    rsi = t199;

    // 0x180e130ba: shr r10, 0x23
    r10 = t200;

    // 0x180e130be: and r10d, 0xa0c54eb
    r10 = t201;

    // 0x180e130c8: adc esi, 0
    rsi = t202;

    // 0x180e130cb: and rdx, r11
    rdx = t203;

    // 0x180e130d1: sbb esi, r10d
    rsi = t204;

    // 0x180e130d4: add esi, 0xd062a75
    rsi = t205;

    // 0x180e130da: shl rsi, 0x24
    rsi = t206;

    // 0x180e130de: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2792;

    // 0x180e130e2: sub rdx, rdi
    rdx = t207;

    // 0x180e130e5: add rdx, rsi
    rdx = t208;

    // 0x180e130e8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4525;

    // 0x180e130ec: or rsi, qword ptr [rbp - 0x28]
    rsi = t209;

    // 0x180e130f0: imul rsi, rdx
    rsi = t210;

    // 0x180e130f4: mov r10, qword ptr [rbp - 8]
    r10 = v4759;

    // 0x180e130f8: sub r10, rdi
    r10 = t211;

    // 0x180e130fb: sub r10, rsi
    r10 = t212;

    // 0x180e130fe: mov rdx, r10
    rdx = v5426;

    // 0x180e13108: imul rdx, r13
    rdx = v5434;

    // 0x180e1310c: add rsi, rdx
    rsi = t213;

    // 0x180e1310f: sub r10, rdx
    r10 = t214;

    // 0x180e13112: mov rdx, rdi
    rdx = v5385;

    // 0x180e13115: add rdx, rsi
    rdx = t215;

    // 0x180e13118: neg rsi
    rsi = t216;

    // 0x180e1311f: add rdx, rsi
    rdx = v5469;

    // 0x180e13122: sub r10, rsi
    r10 = v5459;

    // 0x180e13125: imul r10, r8
    r10 = t217;

    // 0x180e13129: add r10, rdx
    r10 = t218;

    // 0x180e1313a: mov r10, qword ptr [rbp - 0x50]
    r10 = v4719;

    // 0x180e1313e: imul rdx, r10
    rdx = t219;

    // 0x180e13142: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4776;

    // 0x180e13146: sub r10, rsi
    r10 = v5530;

    // 0x180e13149: or rax, r13
    rax = t220;

    // 0x180e1314c: imul rax, r10
    rax = t221;

    // 0x180e13150: sub rdx, rsi
    rdx = v5532;

    // 0x180e13153: add rsi, rax
    rsi = v5553;

    // 0x180e13156: sub rdx, rax
    rdx = t222;

    // 0x180e13159: sub r10, rax
    r10 = t223;

    // 0x180e13160: add rsi, rdx
    rsi = v5565;

    // 0x180e13163: sub r10, rdx
    r10 = v5581;

    // 0x180e13166: imul r10, r8
    r10 = t224;

    // 0x180e1316a: add r10, rsi
    r10 = t225;

    // 0x180e13171: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2829;

    // 0x180e13175: lea rax, [rsi + 0x50]
    rax = t226;

    // 0x180e13179: and rax, r11
    rax = t227;

    // 0x180e13180: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x180e13187: adc edx, 0
    rdx = t228;

    // 0x180e1318a: shl rdx, 0x24
    rdx = t229;

    // 0x180e1318e: or rdx, rax
    rdx = t230;

    // 0x180e13191: mov rax, rsi
    rax = v5632;

    // 0x180e13194: sub rax, rdx
    rax = t231;

    // 0x180e13197: imul rax, rcx
    rax = t232;

    // 0x180e1319b: add rax, rdx
    rax = t233;

    // 0x180e131a2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3288;

    // 0x180e131bc: mov rcx, r14
    rcx = v5709;

    // 0x180e131e9: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4732;

    // 0x180e131f0: mov rdi, r13
    rdi = v5819;

    // 0x180e131f3: shr rdi, 0x19
    rdi = t234;

    // 0x180e131fd: mov edx, edi
    rdx = t235;

    // 0x180e131ff: and edx, r15d
    rdx = t236;

    // 0x180e13212: lea r8d, [rdi + rax]
    r8 = t237;

    // 0x180e13218: mov esi, r8d
    rsi = t237;

    // 0x180e1321b: sub r8d, eax
    r8 = t237;

    // 0x180e1321e: mov edi, r8d
    rdi = t237;

    // 0x180e13221: shl r8, 0x19
    r8 = t238;

    // 0x180e13225: mov eax, r13d
    rax = t239;

    // 0x180e13228: and eax, 0x1ffffff
    rax = t240;

    // 0x180e1322d: or rax, r8
    rax = t241;

    // 0x180e13230: and esi, r15d
    rsi = t242;

    // 0x180e13233: and edi, r15d
    rdi = t243;

    // 0x180e13236: shr r13, 0x32
    r13 = t244;

    // 0x180e1324a: adc cx, r13w
    rcx = t245;

    // 0x180e1324e: sub ecx, ebx
    rcx = t246;

    // 0x180e13250: shl rcx, 0x32
    rcx = t247;

    // 0x180e13254: mov ebx, eax
    rbx = t248;

    // 0x180e13256: shl ebx, 6
    rbx = t249;

    // 0x180e13259: sub ebx, eax
    rbx = t250;

    // 0x180e13265: and rax, r11
    rax = t251;

    // 0x180e13268: or rax, rcx
    rax = t252;

    // 0x180e13275: and rcx, rax
    rcx = t253;

    // 0x180e13278: shr rax, 0x23
    rax = t254;

    // 0x180e1327c: imul r8d, eax, 0x33
    r8 = t255;

    // 0x180e1328a: mul rdx
    rax = t256;
    rdx = t257;

    // 0x180e1328d: mov rsi, rax
    rsi = v6077;

    // 0x180e13290: mov rdi, rdx
    rdi = v6078;

    // 0x180e1329d: mov rax, rcx
    rax = v6056;

    // 0x180e132a0: mul rdx
    rax = t258;
    rdx = t259;

    // 0x180e132a3: add edi, r8d
    rdi = t260;

    // 0x180e132a6: add edx, ebx
    rdx = t261;

    // 0x180e132a8: add rax, rsi
    rax = t262;

    // 0x180e132ab: adc edx, edi
    rdx = t263;

    // 0x180e132ad: mov edi, eax
    rdi = t264;

    // 0x180e132af: and edi, r15d
    rdi = t265;

    // 0x180e132b2: mov ecx, eax
    rcx = t266;

    // 0x180e132b4: and ecx, 0x928493
    rcx = t267;

    // 0x180e132ba: add ecx, ecx
    rcx = t268;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    r10 = t269;

    // 0x180e132c3: and r10d, r15d
    r10 = t270;

    // 0x180e132c6: neg ecx
    rcx = t271;

    // 0x180e132c8: lea r8d, [rax + rcx]
    r8 = t272;

    // 0x180e132cc: add r8d, 0x1928493
    r8 = t273;

    // 0x180e132d3: and r8d, r15d
    r8 = t274;

    // 0x180e132d6: mov rcx, rax
    rcx = v6113;

    // 0x180e132d9: shr rcx, 0x19
    rcx = t275;

    // 0x180e132dd: mov esi, ecx
    rsi = t276;

    // 0x180e132df: and esi, r15d
    rsi = t277;

    // 0x180e132e2: mov r9, rax
    r9 = v6113;

    // 0x180e132e5: shr r9, 0x18
    r9 = t278;

    // 0x180e132e9: and r9d, 0x193bcff
    r9 = t279;

    // 0x180e132f5: seta bl
    rbx = t280;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    rcx = t281;

    // 0x180e13301: mov r12d, ecx
    r12 = t281;

    // 0x180e13304: sub r12d, r9d
    r12 = t282;

    // 0x180e13307: sub r12d, ebx
    r12 = t283;

    // 0x180e1330a: mov r10d, r12d
    r10 = t283;

    // 0x180e1330d: shl r12, 0x19
    r12 = t284;

    // 0x180e13311: or r12, r8
    r12 = t285;

    // 0x180e13314: shl edx, 0xe
    rdx = t286;

    // 0x180e13317: mov r8, rax
    r8 = v6113;

    // 0x180e1331a: shr r8, 0x32
    r8 = t287;

    // 0x180e1331e: or r8d, edx
    r8 = t288;

    // 0x180e13321: and r10d, r15d
    r10 = t289;

    // 0x180e13324: and ecx, r15d
    rcx = t290;

    // 0x180e13327: shr rax, 0x31
    rax = t291;

    // 0x180e1332b: and eax, 0x20af
    rax = t292;

    // 0x180e13330: add r9d, ebx
    r9 = t293;

    // 0x180e13333: neg r9d
    r9 = t294;

    // 0x180e1333f: sete dl
    rdx = t295;

    // 0x180e13342: and edx, ebx
    rdx = t296;

    // 0x180e13349: seta dil
    rdi = t297;

    // 0x180e1334d: or edi, edx
    rdi = t298;

    // 0x180e1334f: add edi, eax
    rdi = t299;

    // 0x180e13353: adc r8w, 0
    r8 = t300;

    // 0x180e13358: sub r8d, edi
    r8 = t301;

    // 0x180e1335b: and r12, r11
    r12 = t302;

    // 0x180e1335e: add r8d, 0x1057
    r8 = t303;

    // 0x180e13365: shl r8, 0x32
    r8 = t304;

    // 0x180e13369: sub r12, r14
    r12 = v6465;

    // 0x180e1336c: add r12, r8
    r12 = t305;

    // 0x180e1336f: mov rdx, r14
    rdx = v5709;

    // 0x180e13372: mov rax, r14
    rax = v5709;

    // 0x180e13386: imul r12, qword ptr [rbp - 0xa8]
    r12 = v6496;

    // 0x180e1339c: sub rax, r12
    rax = t306;

    // 0x180e133a8: lea rcx, [r12 + r14]
    rcx = v6545;

    // 0x180e133ac: add rcx, rax
    rcx = v6578;

    // 0x180e133cd: mov r9, qword ptr [rbp - 0x60]
    r9 = v4745;

    // 0x180e133d1: mov rdx, r9
    rdx = v6638;

    // 0x180e133d4: shr rdx, 0x1b
    rdx = t307;

    // 0x180e133ee: lea edi, [r8 + rdx]
    rdi = t308;

    // 0x180e133f5: mov ecx, edi
    rcx = t308;

    // 0x180e133f7: sub edi, r8d
    rdi = t308;

    // 0x180e133fa: mov edx, edi
    rdx = t308;

    // 0x180e133fc: shl rdi, 0x1b
    rdi = t309;

    // 0x180e13400: mov r8, r9
    r8 = v6638;

    // 0x180e13403: mov r14d, r8d
    r14 = t310;

    // 0x180e13406: and r14d, 0x7ffffff
    r14 = t311;

    // 0x180e1340d: or r14, rdi
    r14 = t312;

    // 0x180e1341a: and ecx, edi
    rcx = t313;

    // 0x180e1341c: and edx, edi
    rdx = t314;

    // 0x180e1341e: shr r8, 0x36
    r8 = t315;

    // 0x180e13432: adc si, r8w
    rsi = t316;

    // 0x180e13436: sub esi, edi
    rsi = t317;

    // 0x180e13438: mov rax, rsi
    rax = v6822;

    // 0x180e1343b: shl rax, 0x36
    rax = t318;

    // 0x180e13449: and r14, rcx
    r14 = t319;

    // 0x180e1344c: or r14, rax
    r14 = t320;

    // 0x180e13454: mov rdi, r14
    rdi = v6848;

    // 0x180e13457: and rdi, rax
    rdi = t321;

    // 0x180e1345a: shr r14, 0x1d
    r14 = t322;

    // 0x180e1345e: and r14, rax
    r14 = t323;

    // 0x180e13461: imul r10, r14, 0x1818e353
    r10 = t324;

    // 0x180e1346c: shl r10, 0x1d
    r10 = t325;

    // 0x180e13470: imul rax, rdi, 0x1818e353
    rax = t326;

    // 0x180e1347b: add r10, rax
    r10 = t327;

    // 0x180e1347e: imul rcx, rdi, 0x1210b6a
    rcx = t328;

    // 0x180e13485: mov r13, rcx
    r13 = v6925;

    // 0x180e13488: shl r13, 0x1d
    r13 = t329;

    // 0x180e1348c: add r13, r10
    r13 = t330;

    // 0x180e13499: and r10, r15
    r10 = t331;

    // 0x180e1349c: and r15, r13
    r15 = t332;

    // 0x180e1349f: mov r9d, r13d
    r9 = t333;

    // 0x180e134a7: and r9d, ebx
    r9 = t334;

    // 0x180e134af: mov edx, r13d
    rdx = t335;

    // 0x180e134b2: and edx, eax
    rdx = t336;

    // 0x180e134b4: add edx, edx
    rdx = t337;

    // 0x180e134b6: add eax, r13d
    rax = t338;

    // 0x180e134b9: and eax, ebx
    rax = t339;

    // 0x180e134bb: neg edx
    rdx = t340;

    // 0x180e134bd: lea r11d, [rdx + r13]
    r11 = t341;

    // 0x180e134c1: add r11d, 0x460cb9
    r11 = t342;

    // 0x180e134c8: and r11d, ebx
    r11 = t343;

    // 0x180e134cb: mov rdx, r15
    rdx = v6955;

    // 0x180e134ce: shr rdx, 0x1b
    rdx = t344;

    // 0x180e134d2: mov ebx, edx
    rbx = t345;

    // 0x180e134da: and ebx, r8d
    rbx = t346;

    // 0x180e134e0: shr r13, 0x1a
    r13 = t347;

    // 0x180e134e4: and r13d, 0x527138c
    r13 = t348;

    // 0x180e134f0: seta bl
    rbx = t349;

    // 0x180e134f6: adc edx, 0x69389c6
    rdx = t350;

    // 0x180e134fc: mov eax, edx
    rax = t350;

    // 0x180e134fe: sub eax, r13d
    rax = t351;

    // 0x180e13501: sub eax, ebx
    rax = t352;

    // 0x180e13503: mov r9d, eax
    r9 = t352;

    // 0x180e13506: shl rax, 0x1b
    rax = t353;

    // 0x180e1350a: or r11, rax
    r11 = t354;

    // 0x180e13512: and r9d, eax
    r9 = t355;

    // 0x180e13515: and edx, eax
    rdx = t356;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    rax = t357;

    // 0x180e1351d: shr esi, 4
    rsi = t358;

    // 0x180e13520: and esi, 0x3f
    rsi = t359;

    // 0x180e13523: imul esi, esi, 0x1818e353
    rsi = t360;

    // 0x180e13529: add esi, eax
    rsi = t361;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    rax = t362;

    // 0x180e13532: add eax, esi
    rax = t363;

    // 0x180e13534: shr rcx, 0x1d
    rcx = t364;

    // 0x180e13538: add ecx, eax
    rcx = t365;

    // 0x180e1353a: mov rax, qword ptr [rbp - 0x48]
    rax = v6880;

    // 0x180e1353e: shr rax, 0x1d
    rax = t366;

    // 0x180e13542: add eax, ecx
    rax = t367;

    // 0x180e13544: mov rcx, r15
    rcx = v6955;

    // 0x180e13547: shr rcx, 0x36
    rcx = t368;

    // 0x180e13551: seta sil
    rsi = t369;

    // 0x180e13558: adc esi, eax
    rsi = t370;

    // 0x180e1355a: shr r15, 0x35
    r15 = t371;

    // 0x180e1355e: mov eax, esi
    rax = t370;

    // 0x180e13560: shl esi, 5
    rsi = t372;

    // 0x180e13563: or r15d, esi
    r15 = t373;

    // 0x180e13566: shl eax, 4
    rax = t374;

    // 0x180e13569: and r15d, 0xd3
    r15 = t375;

    // 0x180e13575: seta sil
    rsi = t376;

    // 0x180e13579: or r13d, ebx
    r13 = t377;

    // 0x180e1357c: neg r13d
    r13 = t378;

    // 0x180e13588: sete dil
    rdi = t379;

    // 0x180e1358c: and edi, ebx
    rdi = t380;

    // 0x180e1358e: or edi, esi
    rdi = t381;

    // 0x180e13590: add edi, r15d
    rdi = t382;

    // 0x180e13593: or ecx, eax
    rcx = t383;

    // 0x180e13598: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2673;

    // 0x180e1359f: mov r14, qword ptr [rbp - 0x70]
    r14 = v5123;

    // 0x180e135a6: mov rax, qword ptr [rbp - 0x68]
    rax = v5245;

    // 0x180e135ae: mov rax, qword ptr [rbp - 8]
    rax = v5509;

    // 0x180e135b6: mov rax, qword ptr [rbp - 0x18]
    rax = v5613;

    // 0x180e135c1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4276;

    // 0x180e135cf: mov rax, qword ptr [rbp - 0x38]
    rax = v5690;

    // 0x180e135da: adc cx, 0
    rcx = t384;

    // 0x180e135de: sub ecx, edi
    rcx = t385;

    // 0x180e135ea: and r11, rax
    r11 = t386;

    // 0x180e135ed: sub r11, qword ptr [rbp - 0xa0]
    r11 = v7532;

    // 0x180e135f4: add ecx, 0x69
    rcx = t387;

    // 0x180e135f7: shl rcx, 0x36
    rcx = t388;

    // 0x180e135fb: add r11, rcx
    r11 = t389;

    // 0x180e135fe: sub r11, r12
    r11 = t390;

    // 0x180e13601: sub r11, qword ptr [rbp - 0x58]
    r11 = v7571;

    // 0x180e13605: imul r11, qword ptr [rbp - 0xb0]
    r11 = t391;

    // 0x180e1360d: add r11, qword ptr [rbp - 0x88]
    r11 = t392;

    // 0x180e1362c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4691;

    // 0x180e13640: add rax, qword ptr [rbp - 0xe0]
    rax = t393;

    // 0x180e1364e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4525;

    // 0x180e13652: imul rax, rsi
    rax = t394;

    // 0x180e13656: sub rdx, rax
    rdx = t395;

    // 0x180e13659: mov rdi, rdx
    rdi = v7661;

    // 0x180e13666: add rdx, rdi
    rdx = t396;

    // 0x180e13669: add rax, rcx
    rax = t397;

    // 0x180e1366c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4802;

    // 0x180e13674: add rax, rdx
    rax = v7681;

    // 0x180e13681: sub rcx, rax
    rcx = t398;

    // 0x180e1368e: add rdx, rax
    rdx = t399;

    // 0x180e13691: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3991;

    // 0x180e13698: imul rcx, r9
    rcx = t400;

    // 0x180e1369c: add rdx, rcx
    rdx = t401;

    // 0x180e136a6: mov rax, qword ptr [rbp - 0x80]
    rax = v4990;

    // 0x180e136aa: sub rax, qword ptr [rbp - 0xc8]
    rax = t402;

    // 0x180e136b1: mov r11, qword ptr [rbp - 0x98]
    r11 = v4706;

    // 0x180e136b8: sub rax, r11
    rax = t403;

    // 0x180e136bb: mov rcx, rax
    rcx = v7760;

    // 0x180e136c8: add rax, rcx
    rax = t404;

    // 0x180e136cb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5058;

    // 0x180e136cf: add rdx, r11
    rdx = t405;

    // 0x180e136dc: add rcx, rdx
    rcx = t406;

    // 0x180e136df: imul rax, r9
    rax = t407;

    // 0x180e136e3: add rcx, rax
    rcx = t408;

    // 0x180e136f7: mov r8, qword ptr [rbp - 0x28]
    r8 = v4574;

    // 0x180e136fb: imul rax, r8
    rax = v7823;

    // 0x180e13709: imul r8, rcx
    r8 = v7831;

    // 0x180e1371a: imul rcx, rsi
    rcx = t409;

    // 0x180e1371e: sub r8, rcx
    r8 = t410;

    // 0x180e1372b: add rdx, r8
    rdx = t411;

    // 0x180e1372e: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v7861;

    // 0x180e13736: sub r8, rdx
    r8 = t412;

    // 0x180e13743: add rsi, r8
    rsi = t413;

    // 0x180e1374a: sub r8, rsi
    r8 = v7873;

    // 0x180e13757: add rdi, r8
    rdi = t414;

    // 0x180e1375a: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7905;

    // 0x180e1375f: sub r8, rdi
    r8 = t415;

    // 0x180e13762: mov r10, r8
    r10 = v7917;

    // 0x180e1376f: add r8, r10
    r8 = t416;

    // 0x180e13772: imul r8, r9
    r8 = t417;

    // 0x180e13779: add rax, rcx
    rax = t418;

    // 0x180e1377c: add rax, rdx
    rax = t419;

    // 0x180e1377f: add rax, rsi
    rax = v7957;

    // 0x180e13782: add rax, rdi
    rax = t420;

    // 0x180e13785: add rax, r8
    rax = t421;

    // 0x180e13792: add rcx, rax
    rcx = t422;

    // 0x180e13795: add rcx, r14
    rcx = t423;

    // 0x180e13798: mov r12, rbx
    r12 = v7433;

    // 0x180e137a2: pop rbp
    rbp = v2057;

    // 0x1803e7357: mov rsp, r12
    rsp = v8007;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7448;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7461;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7474;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7487;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7500;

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
    rax = v7591;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e7367: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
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
    *(uint8_t*)0x7fff001fee7f = t431;
    *(uint8_t*)0x7fff001fee7e = t432;
    *(uint8_t*)0x7fff001fee7d = t433;
    *(uint8_t*)0x7fff001fee7c = t434;
    *(uint8_t*)0x7fff001fee7b = t435;
    *(uint8_t*)0x7fff001fee7a = t436;
    *(uint8_t*)0x7fff001fee79 = t437;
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
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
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
    *(uint8_t*)0x7fff001feebf = t445;
    *(uint8_t*)0x7fff001feebe = t446;
    *(uint8_t*)0x7fff001feebd = t447;
    *(uint8_t*)0x7fff001feebc = t448;
    *(uint8_t*)0x7fff001feebb = t449;
    *(uint8_t*)0x7fff001feeba = t450;
    *(uint8_t*)0x7fff001feeb9 = t451;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t452;
    *(uint8_t*)0x7fff001feec6 = t453;
    *(uint8_t*)0x7fff001feec5 = t454;
    *(uint8_t*)0x7fff001feec4 = t455;
    *(uint8_t*)0x7fff001feec3 = t456;
    *(uint8_t*)0x7fff001feec2 = t457;
    *(uint8_t*)0x7fff001feec1 = t458;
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
    *(uint8_t*)0x7fff001feee7 = t459;
    *(uint8_t*)0x7fff001feee6 = t460;
    *(uint8_t*)0x7fff001feee5 = t461;
    *(uint8_t*)0x7fff001feee4 = t462;
    *(uint8_t*)0x7fff001feee3 = t463;
    *(uint8_t*)0x7fff001feee2 = t464;
    *(uint8_t*)0x7fff001feee1 = t465;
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
    *(uint8_t*)0x7fff001feeff = t466;
    *(uint8_t*)0x7fff001feefe = t467;
    *(uint8_t*)0x7fff001feefd = t468;
    *(uint8_t*)0x7fff001feefc = t469;
    *(uint8_t*)0x7fff001feefb = t470;
    *(uint8_t*)0x7fff001feefa = t471;
    *(uint8_t*)0x7fff001feef9 = t472;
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
    *(uint8_t*)0x7fff001fef0f = t473;
    *(uint8_t*)0x7fff001fef0e = t474;
    *(uint8_t*)0x7fff001fef0d = t475;
    *(uint8_t*)0x7fff001fef0c = t476;
    *(uint8_t*)0x7fff001fef0b = t477;
    *(uint8_t*)0x7fff001fef0a = t478;
    *(uint8_t*)0x7fff001fef09 = t479;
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
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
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
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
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
    *(uint8_t*)0x7fff001fef7f = t494;
    *(uint8_t*)0x7fff001fef7e = t495;
    *(uint8_t*)0x7fff001fef7d = t496;
    *(uint8_t*)0x7fff001fef7c = t497;
    *(uint8_t*)0x7fff001fef7b = t498;
    *(uint8_t*)0x7fff001fef7a = t499;
    *(uint8_t*)0x7fff001fef79 = t500;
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
    *(uint8_t*)0x7fff001fefbf = t501;
    *(uint8_t*)0x7fff001fefbe = t502;
    *(uint8_t*)0x7fff001fefbd = t503;
    *(uint8_t*)0x7fff001fefbc = t504;
    *(uint8_t*)0x7fff001fefbb = t505;
    *(uint8_t*)0x7fff001fefba = t506;
    *(uint8_t*)0x7fff001fefb9 = t507;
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

    // 0x1803f205b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813ed272: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813ed283: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e1286f: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e1287f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t508;
    *(uint8_t*)0x7fff001fee1e = t509;
    *(uint8_t*)0x7fff001fee1d = t510;
    *(uint8_t*)0x7fff001fee1c = t511;
    *(uint8_t*)0x7fff001fee1b = t512;
    *(uint8_t*)0x7fff001fee1a = t513;
    *(uint8_t*)0x7fff001fee19 = t514;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180e128ac: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t515;
    *(uint8_t*)0x7fff001fedae = t516;
    *(uint8_t*)0x7fff001fedad = t517;
    *(uint8_t*)0x7fff001fedac = t518;
    *(uint8_t*)0x7fff001fedab = t519;
    *(uint8_t*)0x7fff001fedaa = t520;
    *(uint8_t*)0x7fff001feda9 = t521;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x180e128b3: cmp rcx, rax
    *(bytes<0>*)<sym> = t522;

    // 0x180e128b6: adc esi, 0
    *(bytes<0>*)<sym> = t523;

    // 0x180e128c8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t524;
    *(uint8_t*)0x7fff001feda6 = t525;
    *(uint8_t*)0x7fff001feda5 = t526;
    *(uint8_t*)0x7fff001feda4 = t527;
    *(uint8_t*)0x7fff001feda3 = t528;
    *(uint8_t*)0x7fff001feda2 = t529;
    *(uint8_t*)0x7fff001feda1 = t530;
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x180e128db: cmp r13, rax
    *(bytes<0>*)<sym> = 0x767481791fb564db;

    // 0x180e128e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x180e128ef: cmp r13, rax
    *(bytes<0>*)<sym> = 0x767481791fb564dc;

    // 0x180e12904: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb7a90bb001abad64;

    // 0x180e1290b: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180e12918: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb7a90bb001abad63;

    // 0x180e1295c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x180e129d8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v3126;

    // 0x180e12a98: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3404;

    // 0x180e12aad: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3288;

    // 0x180e12ae6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3502;

    // 0x180e12b2b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3601;

    // 0x180e12b41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x655d3be58c20d4ea;

    // 0x180e12b47: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3642;

    // 0x180e12b59: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c7bf15ac25c87bc;

    // 0x180e12b5f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180e12bde: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v2829;

    // 0x180e12c04: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t552;
    *(uint8_t*)0x7fff001fedc6 = t553;
    *(uint8_t*)0x7fff001fedc5 = t554;
    *(uint8_t*)0x7fff001fedc4 = t555;
    *(uint8_t*)0x7fff001fedc3 = t556;
    *(uint8_t*)0x7fff001fedc2 = t557;
    *(uint8_t*)0x7fff001fedc1 = t558;
    *(uint64_t*)0x7fff001fedc0 = v3789;

    // 0x180e12c5c: cmp r12, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x180e12c67: movzx eax, al
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x180e12c6a: and ecx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x180e12c6c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t563;
    *(uint8_t*)0x7fff001fed66 = t564;
    *(uint8_t*)0x7fff001fed65 = t565;
    *(uint8_t*)0x7fff001fed64 = t566;
    *(uint8_t*)0x7fff001fed63 = t567;
    *(uint8_t*)0x7fff001fed62 = t568;
    *(uint8_t*)0x7fff001fed61 = t569;
    *(uint64_t*)0x7fff001fed60 = v3991;

    // 0x180e12c81: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4030;

    // 0x180e12c88: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t570;
    *(uint8_t*)0x7fff001fed86 = t571;
    *(uint8_t*)0x7fff001fed85 = t572;
    *(uint8_t*)0x7fff001fed84 = t573;
    *(uint8_t*)0x7fff001fed83 = t574;
    *(uint8_t*)0x7fff001fed82 = t575;
    *(uint8_t*)0x7fff001fed81 = t576;
    *(uint64_t*)0x7fff001fed80 = v4043;

    // 0x180e12d67: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t577;
    *(uint8_t*)0x7fff001fed4e = t578;
    *(uint8_t*)0x7fff001fed4d = t579;
    *(uint8_t*)0x7fff001fed4c = t580;
    *(uint8_t*)0x7fff001fed4b = t581;
    *(uint8_t*)0x7fff001fed4a = t582;
    *(uint8_t*)0x7fff001fed49 = t583;
    *(uint64_t*)0x7fff001fed48 = v4276;

    // 0x180e12dec: cmp r9, rax
    *(bytes<0>*)<sym> = t584;

    // 0x180e12df7: and eax, esi
    *(bytes<0>*)<sym> = t585;

    // 0x180e12e26: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xf1;
    *(uint8_t*)0x7fff001fed7e = 0xaa;
    *(uint8_t*)0x7fff001fed7d = 0x79;
    *(uint8_t*)0x7fff001fed7c = 0x83;
    *(uint8_t*)0x7fff001fed7b = 0x38;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint64_t*)0x7fff001fed78 = v2866;

    // 0x180e12e3b: and esi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x180e12e3e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v4525;

    // 0x180e12e50: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t594;
    *(uint8_t*)0x7fff001fed56 = t595;
    *(uint8_t*)0x7fff001fed55 = t596;
    *(uint8_t*)0x7fff001fed54 = t597;
    *(uint8_t*)0x7fff001fed53 = t598;
    *(uint8_t*)0x7fff001fed52 = t599;
    *(uint8_t*)0x7fff001fed51 = t600;
    *(uint64_t*)0x7fff001fed50 = v4554;

    // 0x180e12e5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4574;

    // 0x180e12e68: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t601;
    *(uint8_t*)0x7fff001fed6e = t602;
    *(uint8_t*)0x7fff001fed6d = t603;
    *(uint8_t*)0x7fff001fed6c = t604;
    *(uint8_t*)0x7fff001fed6b = t605;
    *(uint8_t*)0x7fff001fed6a = t606;
    *(uint8_t*)0x7fff001fed69 = t607;
    *(uint64_t*)0x7fff001fed68 = v4458;

    // 0x180e12e9c: mov ecx, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x180e12ec8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1;
    *(uint8_t*)0x7fff001fee16 = 0x94;
    *(uint8_t*)0x7fff001fee15 = 0x4e;
    *(uint8_t*)0x7fff001fee14 = 0x16;
    *(uint8_t*)0x7fff001fee13 = 0xe7;
    *(uint8_t*)0x7fff001fee12 = 0x50;
    *(uint8_t*)0x7fff001fee11 = 0x6e;
    *(uint64_t*)0x7fff001fee10 = v4691;

    // 0x180e12ed4: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v4706;

    // 0x180e12ee2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t609;
    *(uint8_t*)0x7fff001fede6 = t610;
    *(uint8_t*)0x7fff001fede5 = t611;
    *(uint8_t*)0x7fff001fede4 = t612;
    *(uint8_t*)0x7fff001fede3 = t613;
    *(uint8_t*)0x7fff001fede2 = t614;
    *(uint8_t*)0x7fff001fede1 = t615;
    *(uint64_t*)0x7fff001fede0 = v4719;

    // 0x180e12eed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t616;
    *(uint8_t*)0x7fff001fed5e = t617;
    *(uint8_t*)0x7fff001fed5d = t618;
    *(uint8_t*)0x7fff001fed5c = t619;
    *(uint8_t*)0x7fff001fed5b = t620;
    *(uint8_t*)0x7fff001fed5a = t621;
    *(uint8_t*)0x7fff001fed59 = t622;
    *(uint64_t*)0x7fff001fed58 = v4732;

    // 0x180e12efb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t623;
    *(uint8_t*)0x7fff001fedd6 = t624;
    *(uint8_t*)0x7fff001fedd5 = t625;
    *(uint8_t*)0x7fff001fedd4 = t626;
    *(uint8_t*)0x7fff001fedd3 = t627;
    *(uint8_t*)0x7fff001fedd2 = t628;
    *(uint8_t*)0x7fff001fedd1 = t629;
    *(uint64_t*)0x7fff001fedd0 = v4745;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    *(bytes<0>*)<sym> = t630;

    // 0x180e12f06: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t631;
    *(uint8_t*)0x7fff001fee2e = t632;
    *(uint8_t*)0x7fff001fee2d = t633;
    *(uint8_t*)0x7fff001fee2c = t634;
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2a = t506;
    *(uint8_t*)0x7fff001fee29 = t507;
    *(uint64_t*)0x7fff001fee28 = v4759;

    // 0x180e12f19: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4776;

    // 0x180e12f2c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4802;

    // 0x180e12f59: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x6f;
    *(uint8_t*)0x7fff001feda5 = 0xd6;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0x8f;
    *(uint64_t*)0x7fff001feda0 = v4869;

    // 0x180e12fbf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t635;
    *(uint8_t*)0x7fff001fedb6 = t636;
    *(uint8_t*)0x7fff001fedb5 = t637;
    *(uint8_t*)0x7fff001fedb4 = t638;
    *(uint8_t*)0x7fff001fedb3 = t639;
    *(uint8_t*)0x7fff001fedb2 = t640;
    *(uint8_t*)0x7fff001fedb1 = t641;
    *(uint64_t*)0x7fff001fedb0 = v4990;

    // 0x180e12fef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t642;
    *(uint8_t*)0x7fff001fedbe = t643;
    *(uint8_t*)0x7fff001fedbd = t644;
    *(uint8_t*)0x7fff001fedbc = t645;
    *(uint8_t*)0x7fff001fedbb = t646;
    *(uint8_t*)0x7fff001fedba = t647;
    *(uint8_t*)0x7fff001fedb9 = t648;
    *(uint64_t*)0x7fff001fedb8 = v5058;

    // 0x180e13017: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v5123;

    // 0x180e1305a: movzx eax, bl
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x180e1307e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t658;
    *(uint8_t*)0x7fff001fedce = t659;
    *(uint8_t*)0x7fff001fedcd = t660;
    *(uint8_t*)0x7fff001fedcc = t661;
    *(uint8_t*)0x7fff001fedcb = t662;
    *(uint8_t*)0x7fff001fedca = t663;
    *(uint8_t*)0x7fff001fedc9 = t664;
    *(uint64_t*)0x7fff001fedc8 = v5245;

    // 0x180e130be: and r10d, 0xa0c54eb
    *(bytes<0>*)<sym> = t665;

    // 0x180e130c5: cmp r9, rdi
    *(bytes<0>*)<sym> = t666;

    // 0x180e130c8: adc esi, 0
    *(bytes<0>*)<sym> = t667;

    // 0x180e130ce: cmp r9, rdx
    *(bytes<0>*)<sym> = t668;

    // 0x180e130d1: sbb esi, r10d
    *(bytes<0>*)<sym> = t669;

    // 0x180e130d4: add esi, 0xd062a75
    *(bytes<0>*)<sym> = t670;

    // 0x180e13101: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4676;

    // 0x180e1312c: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t671;
    *(uint8_t*)0x7fff001fee2e = t672;
    *(uint8_t*)0x7fff001fee2d = t673;
    *(uint8_t*)0x7fff001fee2c = t674;
    *(uint8_t*)0x7fff001fee2b = t675;
    *(uint8_t*)0x7fff001fee2a = t676;
    *(uint8_t*)0x7fff001fee29 = t677;
    *(uint64_t*)0x7fff001fee28 = v5509;

    // 0x180e1316d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t678;
    *(uint8_t*)0x7fff001fee1e = t679;
    *(uint8_t*)0x7fff001fee1d = t680;
    *(uint8_t*)0x7fff001fee1c = t681;
    *(uint8_t*)0x7fff001fee1b = t682;
    *(uint8_t*)0x7fff001fee1a = t683;
    *(uint8_t*)0x7fff001fee19 = t684;
    *(uint64_t*)0x7fff001fee18 = v5613;

    // 0x180e1317c: cmp rax, 0x50
    *(bytes<0>*)<sym> = t685;

    // 0x180e13187: adc edx, 0
    *(bytes<0>*)<sym> = t686;

    // 0x180e1319e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v5690;

    // 0x180e131fd: mov edx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x180e131ff: and edx, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x180e13206: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13212: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t694;

    // 0x180e13225: mov eax, r13d
    *(bytes<0>*)<sym> = t696;

    // 0x180e13228: and eax, 0x1ffffff
    *(bytes<0>*)<sym> = t697;

    // 0x180e13230: and esi, r15d
    *(bytes<0>*)<sym> = t698;

    // 0x180e13233: and edi, r15d
    *(bytes<0>*)<sym> = t698;

    // 0x180e13242: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13248: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1324e: sub ecx, ebx
    *(bytes<0>*)<sym> = t699;

    // 0x180e13254: mov ebx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x180e13256: shl ebx, 6
    *(bytes<0>*)<sym> = t701;

    // 0x180e13259: sub ebx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x180e1327c: imul r8d, eax, 0x33
    *(bytes<0>*)<sym> = t703;

    // 0x180e132a3: add edi, r8d
    *(bytes<0>*)<sym> = t704;

    // 0x180e132a6: add edx, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x180e132ab: adc edx, edi
    *(bytes<0>*)<sym> = t706;

    // 0x180e132ad: mov edi, eax
    *(bytes<0>*)<sym> = t707;

    // 0x180e132af: and edi, r15d
    *(bytes<0>*)<sym> = t708;

    // 0x180e132b2: mov ecx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x180e132b4: and ecx, 0x928493
    *(bytes<0>*)<sym> = t709;

    // 0x180e132ba: add ecx, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    *(bytes<0>*)<sym> = t711;

    // 0x180e132c3: and r10d, r15d
    *(bytes<0>*)<sym> = t712;

    // 0x180e132c6: neg ecx
    *(bytes<0>*)<sym> = t713;

    // 0x180e132c8: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x180e132cc: add r8d, 0x1928493
    *(bytes<0>*)<sym> = t715;

    // 0x180e132d3: and r8d, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x180e132dd: mov esi, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x180e132df: and esi, r15d
    *(bytes<0>*)<sym> = t718;

    // 0x180e132e9: and r9d, 0x193bcff
    *(bytes<0>*)<sym> = t719;

    // 0x180e132f2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x180e132f8: cmp r10d, edi
    *(bytes<0>*)<sym> = t721;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    *(bytes<0>*)<sym> = t722;

    // 0x180e13304: sub r12d, r9d
    *(bytes<0>*)<sym> = t723;

    // 0x180e13307: sub r12d, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x180e13314: shl edx, 0xe
    *(bytes<0>*)<sym> = t725;

    // 0x180e1331e: or r8d, edx
    *(bytes<0>*)<sym> = t726;

    // 0x180e13321: and r10d, r15d
    *(bytes<0>*)<sym> = t727;

    // 0x180e13324: and ecx, r15d
    *(bytes<0>*)<sym> = t728;

    // 0x180e1332b: and eax, 0x20af
    *(bytes<0>*)<sym> = t729;

    // 0x180e13330: add r9d, ebx
    *(bytes<0>*)<sym> = t730;

    // 0x180e13333: neg r9d
    *(bytes<0>*)<sym> = t731;

    // 0x180e13338: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t732;

    // 0x180e13342: and edx, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x180e13346: cmp r10d, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x180e1334d: or edi, edx
    *(bytes<0>*)<sym> = t735;

    // 0x180e1334f: add edi, eax
    *(bytes<0>*)<sym> = t736;

    // 0x180e13351: cmp ecx, esi
    *(bytes<0>*)<sym> = t737;

    // 0x180e13358: sub r8d, edi
    *(bytes<0>*)<sym> = t738;

    // 0x180e1335e: add r8d, 0x1057
    *(bytes<0>*)<sym> = t739;

    // 0x180e133a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6563;

    // 0x180e133af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t740;
    *(uint8_t*)0x7fff001fedae = t741;
    *(uint8_t*)0x7fff001fedad = t742;
    *(uint8_t*)0x7fff001fedac = t743;
    *(uint8_t*)0x7fff001fedab = t744;
    *(uint8_t*)0x7fff001fedaa = t745;
    *(uint8_t*)0x7fff001feda9 = t746;
    *(uint64_t*)0x7fff001feda8 = v6580;

    // 0x180e133dc: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e133ee: lea edi, [r8 + rdx]
    *(bytes<0>*)<sym> = t747;

    // 0x180e13403: mov r14d, r8d
    *(bytes<0>*)<sym> = t748;

    // 0x180e13406: and r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t749;

    // 0x180e1341a: and ecx, edi
    *(bytes<0>*)<sym> = t750;

    // 0x180e1341c: and edx, edi
    *(bytes<0>*)<sym> = t750;

    // 0x180e1342a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13430: cmp ecx, eax
    *(bytes<0>*)<sym> = v6750;

    // 0x180e13436: sub esi, edi
    *(bytes<0>*)<sym> = t751;

    // 0x180e13468: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t752;
    *(uint8_t*)0x7fff001fedee = t753;
    *(uint8_t*)0x7fff001feded = t754;
    *(uint8_t*)0x7fff001fedec = t755;
    *(uint8_t*)0x7fff001fedeb = t756;
    *(uint8_t*)0x7fff001fedea = t757;
    *(uint8_t*)0x7fff001fede9 = t758;
    *(uint64_t*)0x7fff001fede8 = v6880;

    // 0x180e13477: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t759;
    *(uint8_t*)0x7fff001fede6 = t760;
    *(uint8_t*)0x7fff001fede5 = t761;
    *(uint8_t*)0x7fff001fede4 = t762;
    *(uint8_t*)0x7fff001fede3 = t763;
    *(uint8_t*)0x7fff001fede2 = t764;
    *(uint8_t*)0x7fff001fede1 = t765;
    *(uint64_t*)0x7fff001fede0 = v6902;

    // 0x180e1349f: mov r9d, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x180e134a7: and r9d, ebx
    *(bytes<0>*)<sym> = t767;

    // 0x180e134af: mov edx, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x180e134b2: and edx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x180e134b4: add edx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x180e134b6: add eax, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x180e134b9: and eax, ebx
    *(bytes<0>*)<sym> = t771;

    // 0x180e134bb: neg edx
    *(bytes<0>*)<sym> = t772;

    // 0x180e134bd: lea r11d, [rdx + r13]
    *(bytes<0>*)<sym> = t773;

    // 0x180e134c1: add r11d, 0x460cb9
    *(bytes<0>*)<sym> = t774;

    // 0x180e134c8: and r11d, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x180e134d2: mov ebx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x180e134da: and ebx, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x180e134dd: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t778;
    *(uint8_t*)0x7fff001fedd2 = t779;
    *(uint8_t*)0x7fff001fedd1 = t780;
    *(uint32_t*)0x7fff001fedd0 = v7057;

    // 0x180e134e4: and r13d, 0x527138c
    *(bytes<0>*)<sym> = t781;

    // 0x180e134ed: cmp r11d, eax
    *(bytes<0>*)<sym> = t782;

    // 0x180e134f3: cmp eax, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x180e134f6: adc edx, 0x69389c6
    *(bytes<0>*)<sym> = t784;

    // 0x180e134fe: sub eax, r13d
    *(bytes<0>*)<sym> = t785;

    // 0x180e13501: sub eax, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x180e13512: and r9d, eax
    *(bytes<0>*)<sym> = t787;

    // 0x180e13515: and edx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    *(bytes<0>*)<sym> = t789;

    // 0x180e1351d: shr esi, 4
    *(bytes<0>*)<sym> = t790;

    // 0x180e13520: and esi, 0x3f
    *(bytes<0>*)<sym> = t791;

    // 0x180e13523: imul esi, esi, 0x1818e353
    *(bytes<0>*)<sym> = t792;

    // 0x180e13529: add esi, eax
    *(bytes<0>*)<sym> = t793;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    *(bytes<0>*)<sym> = t794;

    // 0x180e13532: add eax, esi
    *(bytes<0>*)<sym> = t795;

    // 0x180e13538: add ecx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x180e13542: add eax, ecx
    *(bytes<0>*)<sym> = t797;

    // 0x180e1354d: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = t798;

    // 0x180e13555: cmp r15, r10
    *(bytes<0>*)<sym> = t799;

    // 0x180e13558: adc esi, eax
    *(bytes<0>*)<sym> = t800;

    // 0x180e13560: shl esi, 5
    *(bytes<0>*)<sym> = t801;

    // 0x180e13563: or r15d, esi
    *(bytes<0>*)<sym> = t802;

    // 0x180e13566: shl eax, 4
    *(bytes<0>*)<sym> = t803;

    // 0x180e13569: and r15d, 0xd3
    *(bytes<0>*)<sym> = t804;

    // 0x180e13572: cmp r9d, edx
    *(bytes<0>*)<sym> = t805;

    // 0x180e13579: or r13d, ebx
    *(bytes<0>*)<sym> = t806;

    // 0x180e1357c: neg r13d
    *(bytes<0>*)<sym> = t807;

    // 0x180e13581: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t808;

    // 0x180e1358c: and edi, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x180e1358e: or edi, esi
    *(bytes<0>*)<sym> = t810;

    // 0x180e13590: add edi, r15d
    *(bytes<0>*)<sym> = t811;

    // 0x180e13593: or ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x180e13595: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t813;

    // 0x180e135a3: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t814;
    *(uint8_t*)0x7fff001fee46 = t815;
    *(uint8_t*)0x7fff001fee45 = t816;
    *(uint8_t*)0x7fff001fee44 = t817;
    *(uint8_t*)0x7fff001fee43 = t818;
    *(uint8_t*)0x7fff001fee42 = t819;
    *(uint8_t*)0x7fff001fee41 = t820;
    *(uint64_t*)0x7fff001fee40 = v7435;

    // 0x180e135aa: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t821;
    *(uint8_t*)0x7fff001fee7e = t822;
    *(uint8_t*)0x7fff001fee7d = t823;
    *(uint8_t*)0x7fff001fee7c = t824;
    *(uint8_t*)0x7fff001fee7b = t825;
    *(uint8_t*)0x7fff001fee7a = t826;
    *(uint8_t*)0x7fff001fee79 = t827;
    *(uint64_t*)0x7fff001fee78 = v7448;

    // 0x180e135b2: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t828;
    *(uint8_t*)0x7fff001feebe = t829;
    *(uint8_t*)0x7fff001feebd = t830;
    *(uint8_t*)0x7fff001feebc = t831;
    *(uint8_t*)0x7fff001feebb = t832;
    *(uint8_t*)0x7fff001feeba = t833;
    *(uint8_t*)0x7fff001feeb9 = t834;
    *(uint64_t*)0x7fff001feeb8 = v7461;

    // 0x180e135ba: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t835;
    *(uint8_t*)0x7fff001feec6 = t836;
    *(uint8_t*)0x7fff001feec5 = t837;
    *(uint8_t*)0x7fff001feec4 = t838;
    *(uint8_t*)0x7fff001feec3 = t839;
    *(uint8_t*)0x7fff001feec2 = t840;
    *(uint8_t*)0x7fff001feec1 = t841;
    *(uint64_t*)0x7fff001feec0 = v7474;

    // 0x180e135c8: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t842;
    *(uint8_t*)0x7fff001fef3e = t843;
    *(uint8_t*)0x7fff001fef3d = t844;
    *(uint8_t*)0x7fff001fef3c = t845;
    *(uint8_t*)0x7fff001fef3b = t846;
    *(uint8_t*)0x7fff001fef3a = t847;
    *(uint8_t*)0x7fff001fef39 = t848;
    *(uint64_t*)0x7fff001fef38 = v7487;

    // 0x180e135d3: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t849;
    *(uint8_t*)0x7fff001fef66 = t850;
    *(uint8_t*)0x7fff001fef65 = t851;
    *(uint8_t*)0x7fff001fef64 = t852;
    *(uint8_t*)0x7fff001fef63 = t853;
    *(uint8_t*)0x7fff001fef62 = t854;
    *(uint8_t*)0x7fff001fef61 = t855;
    *(uint64_t*)0x7fff001fef60 = v7500;

    // 0x180e135de: sub ecx, edi
    *(bytes<0>*)<sym> = t856;

    // 0x180e135f4: add ecx, 0x69
    *(bytes<0>*)<sym> = t857;

    // 0x180e13614: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t858;
    *(uint8_t*)0x7fff001fefb6 = t859;
    *(uint8_t*)0x7fff001fefb5 = t860;
    *(uint8_t*)0x7fff001fefb4 = t861;
    *(uint8_t*)0x7fff001fefb3 = t862;
    *(uint8_t*)0x7fff001fefb2 = t863;
    *(uint8_t*)0x7fff001fefb1 = t864;
    *(uint64_t*)0x7fff001fefb0 = v7591;

    // 0x180e1369f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t865;
    *(uint8_t*)0x7fff001fefde = t866;
    *(uint8_t*)0x7fff001fefdd = t867;
    *(uint8_t*)0x7fff001fefdc = t868;
    *(uint8_t*)0x7fff001fefdb = t869;
    *(uint8_t*)0x7fff001fefda = t870;
    *(uint8_t*)0x7fff001fefd9 = t871;
    *(uint64_t*)0x7fff001fefd8 = v7729;

    // 0x180e136e6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t872;
    *(uint8_t*)0x7fff001fefe6 = t873;
    *(uint8_t*)0x7fff001fefe5 = t874;
    *(uint8_t*)0x7fff001fefe4 = t875;
    *(uint8_t*)0x7fff001fefe3 = t876;
    *(uint8_t*)0x7fff001fefe2 = t877;
    *(uint8_t*)0x7fff001fefe1 = t878;
    *(uint64_t*)0x7fff001fefe0 = v7804;

    // 0x1803e735a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803e735f;

    // 0x1803e7367: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7369;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t879;
    *(uint8_t*)0x1a749c4e30460cb9 = t879;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t880;
    *(uint8_t*)0x1a749c4e30460cb9 = t880;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t881;
    *(uint8_t*)0x1a749c4e30460cb9 = t881;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t882;
    *(uint8_t*)0x1a749c4e30460cb9 = t882;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t883;
    *(uint8_t*)0x1a749c4e30460cb9 = t883;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t884;
    *(uint8_t*)0x1a749c4e30460cb9 = t884;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t885;
    *(uint8_t*)0x1a749c4e30460cb9 = t885;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t886;
    *(uint8_t*)0x1a749c4e30460cb9 = t886;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t887;
    *(uint8_t*)0x1a749c4e30460cb9 = t887;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t888;
    *(uint8_t*)0x1a749c4e30460cb9 = t888;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t889;
    *(uint8_t*)0x1a749c4e30460cb9 = t889;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t890;
    *(uint8_t*)0x1a749c4e30460cb9 = t890;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t891;
    *(uint8_t*)0x1a749c4e30460cb9 = t891;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t892;
    *(uint8_t*)0x1a749c4e30460cb9 = t892;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t893;
    *(uint8_t*)0x1a749c4e30460cb9 = t893;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t894;
    *(uint8_t*)0x1a749c4e30460cb9 = t894;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t895;
    *(uint8_t*)0x1a749c4e30460cb9 = t895;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t896;
    *(uint8_t*)0x1a749c4e30460cb9 = t896;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t897;
    *(uint8_t*)0x1a749c4e30460cb9 = t897;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t898;
    *(uint8_t*)0x1a749c4e30460cb9 = t898;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t899;
    *(uint8_t*)0x1a749c4e30460cb9 = t899;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t900;
    *(uint8_t*)0x1a749c4e30460cb9 = t900;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t901;
    *(uint8_t*)0x1a749c4e30460cb9 = t901;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t902;
    *(uint8_t*)0x1a749c4e30460cb9 = t902;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t903;
    *(uint8_t*)0x1a749c4e30460cb9 = t903;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t904;
    *(uint8_t*)0x1a749c4e30460cb9 = t904;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t905;
    *(uint8_t*)0x1a749c4e30460cb9 = t905;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t906;
    *(uint8_t*)0x1a749c4e30460cb9 = t906;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t907;
    *(uint8_t*)0x1a749c4e30460cb9 = t907;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t908;
    *(uint8_t*)0x1a749c4e30460cb9 = t908;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t909;
    *(uint8_t*)0x1a749c4e30460cb9 = t909;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t910;
    *(uint8_t*)0x1a749c4e30460cb9 = t910;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t911;
    *(uint8_t*)0x1a749c4e30460cb9 = t911;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t912;
    *(uint8_t*)0x1a749c4e30460cb9 = t912;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t913;
    *(uint8_t*)0x1a749c4e30460cb9 = t913;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t914;
    *(uint8_t*)0x1a749c4e30460cb9 = t914;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t915;
    *(uint8_t*)0x1a749c4e30460cb9 = t915;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t916;
    *(uint8_t*)0x1a749c4e30460cb9 = t916;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t917;
    *(uint8_t*)0x1a749c4e30460cb9 = t917;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t918;
    *(uint8_t*)0x1a749c4e30460cb9 = t918;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t919;
    *(uint8_t*)0x1a749c4e30460cb9 = t919;

    // 0x1a749c4e30460d0b: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t920;
    *(uint8_t*)0x1a749c4e30460cb9 = t920;

    // 0x1a749c4e30460d0d: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t921;
    *(uint8_t*)0x1a749c4e30460cb9 = t921;
```
