# Devirtualized pseudocode — chain driver_140424c5b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424c5b` |
| seed | `0x647bc6d84751bffb` |
| insns_emulated | `1463` |
| expected_insns | `1402` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404640f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1260 |
| raw mem_writes | 1868 |
| stmts after lifting | 3128 |
| constant-only writes before fold | 1380 |
| constant-only writes after fold  | 1380 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1001 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3716 ^ v3714)
    t3 = (v3718 * v3714)
    t4 = (v3729 >> 0x3c)
    t5 = (v3738 >> 0x20)
    t6 = (v3740 >> (zext<64>(extract<7:0>(v3731)) & 0x3f))
    t7 = (v3747 ^ v3725)
    t8 = (v3763 ^ v3761)
    t9 = (v3765 * v3761)
   t10 = (v3776 >> 0x3c)
   t11 = (v3785 >> 0x20)
   t12 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t13 = (v3754 * v3714)
   t14 = (v3794 ^ v3772)
   t15 = (v3805 * v3761)
   t16 = (v3812 ^ v3801)
   t17 = (v3825 ^ v3823)
   t18 = (v3827 * v3823)
   t19 = (v3838 >> 0x3c)
   t20 = (v3847 >> 0x20)
   t21 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t22 = (v3863 ^ v3816)
   t23 = (v3856 ^ v3834)
   t24 = (v3883 * v3823)
   t25 = (v3890 ^ v3801)
   t26 = (v3901 ^ v3894)
   t27 = (v3959 | v3903)
   t28 = concat(extract<63:8>(v3961), ((v3966 == 1) ? 0x1 : 0x0))
   t29 = (v3972 ^ v3970)
   t30 = (v3974 * v3970)
   t31 = (v3985 >> 0x3c)
   t32 = (v3994 >> 0x20)
   t33 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t34 = (v4003 ^ v3981)
   t35 = (v4010 * v3970)
   t36 = concat(0x0, (0x1 & ((v3966 == 1) ? 0x1 : 0x0)))
   t37 = (v4017 ^ v3801)
   t38 = (v4035 ^ v4028)
   t39 = concat(0x0, ((v4049 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4067)
   t41 = (v3568 ^ v4070)
   t42 = (v4072 * v4070)
   t43 = (v4083 >> 0x3c)
   t44 = (v4092 >> 0x20)
   t45 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t46 = zext<?>(v4108)
   t47 = (v4101 ^ v4079)
   t48 = (v4127 * v4070)
   t49 = (v4134 ^ v3801)
   t50 = (v4164 - v4156)
   t51 = (v4174 + v4166)
   t52 = (v4176 * v4109)
   t53 = (v4184 + v4156)
   t54 = (v4200 ^ v4196)
   t55 = (v4202 * v4196)
   t56 = (v4213 >> 0x3c)
   t57 = (v4222 >> 0x20)
   t58 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t59 = (v4231 ^ v4209)
   t60 = (v4247 ^ v4245)
   t61 = (v4251 * v4245)
   t62 = (v4262 >> 0x3c)
   t63 = (v4271 >> 0x20)
   t64 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t65 = (v4238 * v4196)
   t66 = (v4280 ^ v4258)
   t67 = (v4291 * v4245)
   t68 = (v4287 ^ v4298)
   t69 = (v4311 ^ v4309)
   t70 = (v4313 * v4309)
   t71 = (v4324 >> 0x3c)
   t72 = (v4333 >> 0x20)
   t73 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t74 = (v4349 ^ v4302)
   t75 = (v4342 ^ v4320)
   t76 = (v4358 * v4309)
   t77 = (v4365 ^ v4298)
   t78 = (v4376 ^ v4369)
   t79 = (v4378 | v4351)
   t80 = (v4394 ^ v4392)
   t81 = (v4396 * v4392)
   t82 = (v4407 >> 0x3c)
   t83 = (v4416 >> 0x20)
   t84 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t85 = (v4425 ^ v4403)
   t86 = (v4432 * v4392)
   t87 = (v4439 ^ v4298)
   t88 = (v4450 ^ v4443)
   t89 = (v4483 - v4188)
   t90 = (v4452 | v4385)
   t91 = concat(0x0, ((v4522 == 1) ? 0x1 : 0x0))
   t92 = (v4528 ^ v4526)
   t93 = (v4530 * v4526)
   t94 = (v4541 >> 0x3c)
   t95 = (v4550 >> 0x20)
   t96 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t97 = (v4559 ^ v4537)
   t98 = (v4592 * v4526)
   t99 = (v4599 ^ v4298)
  t100 = (v4621 - v4188)
  t101 = (v4643 ^ v4639)
  t102 = (v4645 * v4639)
  t103 = (v4656 >> 0x3c)
  t104 = (v4665 >> 0x20)
  t105 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t106 = (v4681 + v4631)
  t107 = (v4674 ^ v4652)
  t108 = (v4691 * v4639)
  t109 = (v4704 ^ v4702)
  t110 = (v4706 * v4702)
  t111 = (v4717 >> 0x3c)
  t112 = (v4726 >> 0x20)
  t113 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
  t114 = (v4735 ^ v4713)
  t115 = (v4742 * v4702)
  t116 = (v4749 ^ v4698)
  t117 = (v4762 ^ v4760)
  t118 = (v4764 * v4760)
  t119 = (v4775 >> 0x3c)
  t120 = (v4784 >> 0x20)
  t121 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
  t122 = (v4800 ^ v4753)
  t123 = (v4793 ^ v4771)
  t124 = (v4809 * v4760)
  t125 = (v4816 ^ v4698)
  t126 = (v4827 ^ v4820)
  t127 = (v4829 | v4802)
  t128 = (v4845 ^ v4843)
  t129 = (v4847 * v4843)
  t130 = (v4858 >> 0x3c)
  t131 = (v4867 >> 0x20)
  t132 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
  t133 = (v4876 ^ v4854)
  t134 = (v4883 * v4843)
  t135 = (v4890 ^ v4698)
  t136 = (v4901 ^ v4894)
  t137 = (v4946 - v4938)
  t138 = (v4903 | v4836)
  t139 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
  t140 = (v4641 ^ v4989)
  t141 = (v4991 * v4989)
  t142 = (v5002 >> 0x3c)
  t143 = (v5011 >> 0x20)
  t144 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t145 = (v5020 ^ v4998)
  t146 = (v5034 * v4989)
  t147 = (v5041 ^ v4698)
  t148 = (v5045 - v4188)
  t149 = (v5084 + v5076)
  t150 = (v4938 + v3490)
  t151 = (v5110 + v5102)
  t152 = (v5145 - v5147)
  t153 = (v5166 | v4109)
  t154 = (v5188 * v5149)
  t155 = (v5201 - v5147)
  t156 = (v5147 + v5195)
  t157 = (v5203 - v5195)
  t158 = (v5149 - v5195)
  t159 = (v5289 - v5280)
  t160 = (v5299 + v5291)
  t161 = concat(extract<63:8>(v4998), 0x40)
  t162 = (v5311 + v5346)
  t163 = (v5358 | v3903)
  t164 = (v5367 - v5287)
  t165 = (v5377 + v5287)
  t166 = (v5391 - v5389)
  t167 = (v5401 + v5389)
  t168 = -(v5143)
  t169 = concat(extract<63:8>(v5143), 0x0)
  t170 = zext<?>(v5427)
  t171 = concat(extract<63:8>(v5428), 0x40)
  t172 = (v5360 | v3865)
  t173 = concat(extract<63:8>(v5270), ((v5442 == 0) ? 0x1 : 0x0))
  t174 = concat(extract<63:8>(v5270), (((v5442 == 0) ? 0x1 : 0x0) & 0x40))
  t175 = zext<?>(v5522)
  t176 = (v5525 * v5417)
  t177 = (v5287 - v5415)
  t178 = (v5532 + v5415)
  t179 = (v5536 - v5532)
  t180 = (v5417 - v5532)
  t181 = (v5611 - v5609)
  t182 = (v5621 + v5609)
  t183 = (v5729 + v4603)
  t184 = (v5767 + v5759)
  t185 = (v5818 + v4138)
  t186 = (v5820 * v4109)
  t187 = (v5721 + v5828)
  t188 = (v5851 * v5853)
  t189 = (v5861 * v5853)
  t190 = (v5873 + v5869)
  t191 = (v5906 + v5904)
  t192 = (v5855 + v5707)
  t193 = (v5944 + v5936)
  t194 = (v5946 + v5446)
  t195 = zext<?>(v6062)
  t196 = zext<?>(v6123)
  t197 = zext<?>(v6214)
  t198 = zext<?>(v6275)
  t199 = zext<?>(v6306)
  t200 = zext<?>(v6337)
  t201 = zext<?>(v6518)
  t202 = zext<?>(v6609)
  t203 = zext<?>(v6670)
  t204 = zext<?>(v6761)
  t205 = (v6814 + v6812)
  t206 = (v6835 + v6812)
  t207 = (v6816 + 0x140003dc3)
  t208 = (v6864 + v6856)
  t209 = (v6904 ^ v6900)
  t210 = (v6906 + v6898)
  t211 = (v6923 - v6913)
  t212 = (v6935 + v6927)
  t213 = concat(0x0, (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v6986) & ~(v6990)) == 1) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v5978), ((v7005 == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v5978), (((v7005 == 1) ? 0x1 : 0x0) | (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0)))
  t217 = zext<?>(v7025)
  t218 = (v7026 * v6937)
  t219 = (v7028 + v6913)
  t220 = concat(0x0, (((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0))
  t221 = (v7073 ^ v6900)
  t222 = (v7075 + v7095)
  t223 = (v7111 + v7103)
  t224 = (v7121 ^ v6900)
  t225 = (v7123 + v7095)
  t226 = (v7138 + v7130)
  t227 = (v7148 ^ v7082)
  t228 = (v7157 + v7150)
  t229 = (v7178 ^ v7082)
  t230 = (v7180 + v7095)
  t231 = (v7195 + v7187)
  t232 = (v7207 ^ v7082)
  t233 = (v7242 + v7209)
  t234 = (v7113 * v7071)
  t235 = (v7140 * v7071)
  t236 = (v7205 * v7071)
  t237 = (v7811 ^ v7809)
  t238 = (v7813 * v7809)
  t239 = (v7824 >> 0x3c)
  t240 = (v7833 >> 0x20)
  t241 = (v7835 >> (zext<64>(extract<7:0>(v7826)) & 0x3f))
  t242 = (v7842 ^ v7820)
  t243 = (v7858 ^ v7856)
  t244 = (v7860 * v7856)
  t245 = (v7871 >> 0x3c)
  t246 = (v7880 >> 0x20)
  t247 = (v7882 >> (zext<64>(extract<7:0>(v7873)) & 0x3f))
  t248 = (v7849 * v7809)
  t249 = (v7889 ^ v7867)
  t250 = (v7900 * v7856)
  t251 = (v7907 ^ v7896)
  t252 = (v7920 ^ v7918)
  t253 = (v7922 * v7918)
  t254 = (v7933 >> 0x3c)
  t255 = (v7942 >> 0x20)
  t256 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t257 = (v7958 ^ v7911)
  t258 = (v7951 ^ v7929)
  t259 = (v7978 * v7918)
  t260 = (v7985 ^ v7896)
  t261 = (v7996 ^ v7989)
  t262 = zext<?>(v8018)
  t263 = zext<?>(v8021)
  t264 = zext<?>(v8024)
  t265 = (v8045 * v8025)
  t266 = (v8057 | v7998)
  t267 = concat(extract<63:8>(v8059), ((v8064 == 1) ? 0x1 : 0x0))
  t268 = (v8070 ^ v8068)
  t269 = (v8072 * v8068)
  t270 = (v8083 >> 0x3c)
  t271 = (v8092 >> 0x20)
  t272 = (v8094 >> (zext<64>(extract<7:0>(v8085)) & 0x3f))
  t273 = (v8101 ^ v8079)
  t274 = (v8108 * v8068)
  t275 = concat(extract<63:8>(v8022), ((((~(v6986) & ~(v6990)) == 1) ? 0x1 : 0x0) & ((v8064 == 1) ? 0x1 : 0x0)))
  t276 = (v8115 ^ v7896)
  t277 = (v8133 ^ v8126)
  t278 = concat(0x0, ((v8147 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v8165)
  t280 = (v7663 ^ v8168)
  t281 = (v8170 * v8168)
  t282 = (v8181 >> 0x3c)
  t283 = (v8190 >> 0x20)
  t284 = (v8192 >> (zext<64>(extract<7:0>(v8183)) & 0x3f))
  t285 = zext<?>(v8206)
  t286 = (v8199 ^ v8177)
  t287 = (v8225 * v8168)
  t288 = (v8232 ^ v7896)
  t289 = (v8262 - v8254)
  t290 = (v8272 + v8264)
  t291 = (v8274 * v8207)
  t292 = (v8282 + v8254)
  t293 = (v8298 ^ v8294)
  t294 = (v8300 * v8294)
  t295 = (v8311 >> 0x3c)
  t296 = (v8320 >> 0x20)
  t297 = (v8322 >> (zext<64>(extract<7:0>(v8313)) & 0x3f))
  t298 = (v8329 ^ v8307)
  t299 = (v8345 ^ v8343)
  t300 = (v8349 * v8343)
  t301 = (v8360 >> 0x3c)
  t302 = (v8369 >> 0x20)
  t303 = (v8371 >> (zext<64>(extract<7:0>(v8362)) & 0x3f))
  t304 = (v8336 * v8294)
  t305 = (v8378 ^ v8356)
  t306 = (v8389 * v8343)
  t307 = (v8385 ^ v8396)
  t308 = (v8409 ^ v8407)
  t309 = (v8411 * v8407)
  t310 = (v8422 >> 0x3c)
  t311 = (v8431 >> 0x20)
  t312 = (v8433 >> (zext<64>(extract<7:0>(v8424)) & 0x3f))
  t313 = (v8447 ^ v8400)
  t314 = (v8440 ^ v8418)
  t315 = (v8456 * v8407)
  t316 = (v8463 ^ v8396)
  t317 = (v8474 ^ v8467)
  t318 = (v8476 | v8449)
  t319 = (v8492 ^ v8490)
  t320 = (v8494 * v8490)
  t321 = (v8505 >> 0x3c)
  t322 = (v8514 >> 0x20)
  t323 = (v8516 >> (zext<64>(extract<7:0>(v8507)) & 0x3f))
  t324 = (v8523 ^ v8501)
  t325 = (v8530 * v8490)
  t326 = (v8537 ^ v8396)
  t327 = (v8548 ^ v8541)
  t328 = zext<?>(v8557)
  t329 = concat(extract<63:8>(v8558), (extract<7:0>(v8016) ^ 0x1))
  t330 = zext<?>(v8571)
  t331 = concat(extract<63:8>(v8572), (extract<7:0>(v8016) & (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0)))
  t332 = (v8583 - v8286)
  t333 = zext<?>(v8594)
  t334 = (v8585 * v8595)
  t335 = (v8550 | v8483)
  t336 = concat(0x0, ((v8624 == 1) ? 0x1 : 0x0))
  t337 = (v8630 ^ v8628)
  t338 = (v8632 * v8628)
  t339 = (v8643 >> 0x3c)
  t340 = (v8652 >> 0x20)
  t341 = (v8654 >> (zext<64>(extract<7:0>(v8645)) & 0x3f))
  t342 = zext<?>(v8685)
  t343 = (v8661 ^ v8639)
  t344 = (v8695 * v8628)
  t345 = (v8702 ^ v8396)
  t346 = (v8724 - v8286)
  t347 = (v8726 - v8608)
  t348 = (v8746 ^ v8742)
  t349 = (v8748 * v8742)
  t350 = (v8759 >> 0x3c)
  t351 = (v8768 >> 0x20)
  t352 = (v8770 >> (zext<64>(extract<7:0>(v8761)) & 0x3f))
  t353 = (v8784 + v8734)
  t354 = (v8777 ^ v8755)
  t355 = (v8794 * v8742)
  t356 = (v8807 ^ v8805)
  t357 = (v8809 * v8805)
  t358 = (v8820 >> 0x3c)
  t359 = (v8829 >> 0x20)
  t360 = (v8831 >> (zext<64>(extract<7:0>(v8822)) & 0x3f))
  t361 = (v8838 ^ v8816)
  t362 = (v8845 * v8805)
  t363 = (v8852 ^ v8801)
  t364 = (v8865 ^ v8863)
  t365 = (v8867 * v8863)
  t366 = (v8878 >> 0x3c)
  t367 = (v8887 >> 0x20)
  t368 = (v8889 >> (zext<64>(extract<7:0>(v8880)) & 0x3f))
  t369 = (v8903 ^ v8856)
  t370 = (v8896 ^ v8874)
  t371 = (v8912 * v8863)
  t372 = (v8919 ^ v8801)
  t373 = (v8930 ^ v8923)
  t374 = (v8932 | v8905)
  t375 = (v8948 ^ v8946)
  t376 = (v8950 * v8946)
  t377 = (v8961 >> 0x3c)
  t378 = (v8970 >> 0x20)
  t379 = (v8972 >> (zext<64>(extract<7:0>(v8963)) & 0x3f))
  t380 = (v8979 ^ v8957)
  t381 = (v8986 * v8946)
  t382 = (v8993 ^ v8801)
  t383 = (v9004 ^ v8997)
  t384 = (v8786 * v8686)
  t385 = zext<?>(v9030)
  t386 = concat(extract<63:8>(v9031), ((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8016)))
  t387 = (v8608 + v9013)
  t388 = (v9040 + v8286)
  t389 = (v9050 - v9042)
  t390 = zext<?>(v9061)
  t391 = (v9052 * v9062)
  t392 = (v9006 | v8939)
  t393 = concat(0x0, ((v9091 == 1) ? 0x1 : 0x0))
  t394 = (v8744 ^ v9095)
  t395 = (v9097 * v9095)
  t396 = (v9108 >> 0x3c)
  t397 = (v9117 >> 0x20)
  t398 = (v9119 >> (zext<64>(extract<7:0>(v9110)) & 0x3f))
  t399 = zext<?>(v9133)
  t400 = (v9126 ^ v9104)
  t401 = (v9141 * v9095)
  t402 = (v9148 ^ v8801)
  t403 = (v9152 - v8286)
  t404 = (v9159 - v8608)
  t405 = (v9167 - v9013)
  t406 = (v9175 - v9075)
  t407 = (v9191 + v9183)
  t408 = (v9042 + v7585)
  t409 = (v9201 + v9075)
  t410 = (v9217 + v9209)
  t411 = (v9193 * v9134)
  t412 = (v9219 + v9227)
  t413 = (v9264 | v8595)
  t414 = (v9273 | v8207)
  t415 = (v9293 | v9275)
  t416 = (v9295 * v9256)
  t417 = (v9310 - v9302)
  t418 = (v9256 - v9302)
  t419 = (v9326 * v9062)
  t420 = (v9318 + v9342)
  t421 = (v9334 - v9342)
  t422 = (v9354 * v9134)
  t423 = (v9373 + v9346)
  t424 = (v9385 ^ v6900)
  t425 = (v9396 - v9387)
  t426 = (v9406 + v9398)
  t427 = (v9416 + v9387)
  t428 = concat(extract<63:8>(v9387), ((v7044 == 1) ? 0x1 : 0x0))
  t429 = concat(extract<63:8>(v9104), (extract<7:0>(v8016) ^ 0x1))
  t430 = concat(extract<63:8>(v9387), (((v7044 == 1) ? 0x1 : 0x0) | (extract<7:0>(v8016) ^ 0x1)))
  t431 = zext<?>(v9438)
  t432 = zext<?>(v9441)
  t433 = (v9442 | v9134)
  t434 = (v9408 * v9449)
  t435 = (v9418 + v9456)
  t436 = (v9468 | v7998)
  t437 = (v9477 - v9394)
  t438 = (v9479 * v9449)
  t439 = (v9487 + v9394)
  t440 = (v9501 - v9499)
  t441 = (v9503 * v9449)
  t442 = (v9511 + v9499)
  t443 = (v9523 - v9250)
  t444 = concat(extract<63:8>(v9250), ((v7005 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v9537)
  t446 = concat(extract<63:8>(v9538), ((extract<7:0>(v8016) ^ 0x1) | ((v7005 == 1) ? 0x1 : 0x0)))
  t447 = (v9470 | v7960)
  t448 = concat(extract<63:8>(v9377), ((v9552 == 0) ? 0x1 : 0x0))
  t449 = concat(extract<63:8>(v9377), (((v9552 == 0) ? 0x1 : 0x0) | ((v7005 == 1) ? 0x1 : 0x0)))
  t450 = concat(extract<63:8>(v9377), ((((v9552 == 0) ? 0x1 : 0x0) | ((v7005 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v8016) ^ 0x1) | ((v7005 == 1) ? 0x1 : 0x0))))
  t451 = zext<?>(v9632)
  t452 = (v9633 | v9266)
  t453 = (v9635 * v9527)
  t454 = (v9394 - v9525)
  t455 = (v9642 + v9525)
  t456 = (v9646 - v9642)
  t457 = (v9527 - v9642)
  t458 = (v9656 * v9672)
  t459 = (v9654 + v9674)
  t460 = (v9664 - v9674)
  t461 = (v9686 * v9694)
  t462 = (v9696 + v9678)
  t463 = (v9721 - v9719)
  t464 = (v9723 * v9449)
  t465 = (v9731 + v9719)
  t466 = (v9754 ^ v9756)
  t467 = (v9775 + v9767)
  t468 = (v9777 * v9266)
  t469 = (v9808 ^ v9756)
  t470 = (v9819 + v9817)
  t471 = (v9829 + v9821)
  t472 = (v9821 - v9810)
  t473 = (v9847 + v9839)
  t474 = (v9849 * v8595)
  t475 = (v9839 + v8706)
  t476 = (v9861 - v9857)
  t477 = (v9877 + v9869)
  t478 = (v9879 * v8686)
  t479 = (v9857 + v9810)
  t480 = (v9899 + v9891)
  t481 = (v9901 + v9887)
  t482 = (v9928 + v8236)
  t483 = (v9930 * v8207)
  t484 = (v9831 + v9938)
  t485 = (v9961 * v9963)
  t486 = (v9971 * v9963)
  t487 = (v9983 + v9979)
  t488 = (v9985 * v9266)
  t489 = (v9997 | v9672)
  t490 = (v9979 - v9993)
  t491 = (v10016 + v10014)
  t492 = (v10018 * v9999)
  t493 = (v9965 + v9817)
  t494 = (v10030 + v9993)
  t495 = (v10038 + v10026)
  t496 = (v10054 + v10046)
  t497 = (v10056 + v9556)
  t498 = extract<63:56>(v2048)
  t499 = extract<55:48>(v2048)
  t500 = extract<47:40>(v2048)
  t501 = extract<39:32>(v2048)
  t502 = extract<31:24>(v2048)
  t503 = extract<23:16>(v2048)
  t504 = extract<15:8>(v2048)
  t505 = extract<63:56>(v2050)
  t506 = extract<55:48>(v2050)
  t507 = extract<47:40>(v2050)
  t508 = extract<39:32>(v2050)
  t509 = extract<31:24>(v2050)
  t510 = extract<23:16>(v2050)
  t511 = extract<15:8>(v2050)
  t512 = extract<63:56>(v2054)
  t513 = extract<55:48>(v2054)
  t514 = extract<47:40>(v2054)
  t515 = extract<39:32>(v2054)
  t516 = extract<31:24>(v2054)
  t517 = extract<23:16>(v2054)
  t518 = extract<15:8>(v2054)
  t519 = extract<63:56>(v2058)
  t520 = extract<55:48>(v2058)
  t521 = extract<47:40>(v2058)
  t522 = extract<39:32>(v2058)
  t523 = extract<31:24>(v2058)
  t524 = extract<23:16>(v2058)
  t525 = extract<15:8>(v2058)
  t526 = extract<63:56>(v2056)
  t527 = extract<55:48>(v2056)
  t528 = extract<47:40>(v2056)
  t529 = extract<39:32>(v2056)
  t530 = extract<31:24>(v2056)
  t531 = extract<23:16>(v2056)
  t532 = extract<15:8>(v2056)
  t533 = extract<63:56>(v2051)
  t534 = extract<55:48>(v2051)
  t535 = extract<47:40>(v2051)
  t536 = extract<39:32>(v2051)
  t537 = extract<31:24>(v2051)
  t538 = extract<23:16>(v2051)
  t539 = extract<15:8>(v2051)
  t540 = extract<63:56>(v2053)
  t541 = extract<55:48>(v2053)
  t542 = extract<47:40>(v2053)
  t543 = extract<39:32>(v2053)
  t544 = extract<31:24>(v2053)
  t545 = extract<23:16>(v2053)
  t546 = extract<15:8>(v2053)
  t547 = extract<63:56>(v2055)
  t548 = extract<55:48>(v2055)
  t549 = extract<47:40>(v2055)
  t550 = extract<39:32>(v2055)
  t551 = extract<31:24>(v2055)
  t552 = extract<23:16>(v2055)
  t553 = extract<15:8>(v2055)
  t554 = extract<63:56>(v2057)
  t555 = extract<55:48>(v2057)
  t556 = extract<47:40>(v2057)
  t557 = extract<39:32>(v2057)
  t558 = extract<31:24>(v2057)
  t559 = extract<23:16>(v2057)
  t560 = extract<15:8>(v2057)
  t561 = extract<63:56>(v2403)
  t562 = extract<55:48>(v2403)
  t563 = extract<47:40>(v2403)
  t564 = extract<39:32>(v2403)
  t565 = extract<31:24>(v2403)
  t566 = extract<23:16>(v2403)
  t567 = extract<15:8>(v2403)
  t568 = extract<63:56>(v2059)
  t569 = extract<55:48>(v2059)
  t570 = extract<47:40>(v2059)
  t571 = extract<39:32>(v2059)
  t572 = extract<31:24>(v2059)
  t573 = extract<23:16>(v2059)
  t574 = extract<15:8>(v2059)
  t575 = extract<63:56>(v2049)
  t576 = extract<55:48>(v2049)
  t577 = extract<47:40>(v2049)
  t578 = extract<39:32>(v2049)
  t579 = extract<31:24>(v2049)
  t580 = extract<23:16>(v2049)
  t581 = extract<15:8>(v2049)
  t582 = extract<63:56>(v3503)
  t583 = extract<55:48>(v3503)
  t584 = extract<47:40>(v3503)
  t585 = extract<39:32>(v3503)
  t586 = extract<31:24>(v3503)
  t587 = extract<23:16>(v3503)
  t588 = extract<15:8>(v3503)
  t589 = extract<63:56>(v3516)
  t590 = extract<55:48>(v3516)
  t591 = extract<47:40>(v3516)
  t592 = extract<39:32>(v3516)
  t593 = extract<31:24>(v3516)
  t594 = extract<23:16>(v3516)
  t595 = extract<15:8>(v3516)
  t596 = extract<63:56>(v3529)
  t597 = extract<55:48>(v3529)
  t598 = extract<47:40>(v3529)
  t599 = extract<39:32>(v3529)
  t600 = extract<31:24>(v3529)
  t601 = extract<23:16>(v3529)
  t602 = extract<15:8>(v3529)
  t603 = extract<63:56>(v3542)
  t604 = extract<55:48>(v3542)
  t605 = extract<47:40>(v3542)
  t606 = extract<39:32>(v3542)
  t607 = extract<31:24>(v3542)
  t608 = extract<23:16>(v3542)
  t609 = extract<15:8>(v3542)
  t610 = extract<63:56>(v3570)
  t611 = extract<55:48>(v3570)
  t612 = extract<47:40>(v3570)
  t613 = extract<39:32>(v3570)
  t614 = extract<31:24>(v3570)
  t615 = extract<23:16>(v3570)
  t616 = extract<15:8>(v3570)
  t617 = extract<63:56>(v3865)
  t618 = extract<55:48>(v3865)
  t619 = extract<47:40>(v3865)
  t620 = extract<39:32>(v3865)
  t621 = extract<31:24>(v3865)
  t622 = extract<23:16>(v3865)
  t623 = extract<15:8>(v3865)
  t624 = extract<63:56>(v3903)
  t625 = extract<55:48>(v3903)
  t626 = extract<47:40>(v3903)
  t627 = extract<39:32>(v3903)
  t628 = extract<31:24>(v3903)
  t629 = extract<23:16>(v3903)
  t630 = extract<15:8>(v3903)
  t631 = extract<63:56>(v4044)
  t632 = extract<55:48>(v4044)
  t633 = extract<47:40>(v4044)
  t634 = extract<39:32>(v4044)
  t635 = extract<31:24>(v4044)
  t636 = extract<23:16>(v4044)
  t637 = extract<15:8>(v4044)
  t638 = (0x1 & ((v3966 == 1) ? 0x1 : 0x0))
  t639 = zext<?>(v4066)
  t640 = (extract<31:0>(v4064) & v4067)
  t641 = extract<63:56>(v4109)
  t642 = extract<55:48>(v4109)
  t643 = extract<47:40>(v4109)
  t644 = extract<39:32>(v4109)
  t645 = extract<31:24>(v4108)
  t646 = extract<23:16>(v4108)
  t647 = extract<15:8>(v4108)
  t648 = extract<63:56>(v4138)
  t649 = extract<55:48>(v4138)
  t650 = extract<47:40>(v4138)
  t651 = extract<39:32>(v4138)
  t652 = extract<31:24>(v4138)
  t653 = extract<23:16>(v4138)
  t654 = extract<15:8>(v4138)
  t655 = extract<63:56>(v4603)
  t656 = extract<55:48>(v4603)
  t657 = extract<47:40>(v4603)
  t658 = extract<39:32>(v4603)
  t659 = extract<31:24>(v4603)
  t660 = extract<23:16>(v4603)
  t661 = extract<15:8>(v4603)
  t662 = extract<63:56>(v5124)
  t663 = extract<55:48>(v5124)
  t664 = extract<47:40>(v5124)
  t665 = extract<39:32>(v5124)
  t666 = extract<31:24>(v5124)
  t667 = extract<23:16>(v5124)
  t668 = extract<15:8>(v5124)
  t669 = extract<63:56>(v5168)
  t670 = extract<55:48>(v5168)
  t671 = extract<47:40>(v5168)
  t672 = extract<39:32>(v5168)
  t673 = extract<31:24>(v5168)
  t674 = extract<23:16>(v5168)
  t675 = extract<15:8>(v5168)
  t676 = extract<31:0>(v5321)
  t677 = extract<63:56>(v5446)
  t678 = extract<55:48>(v5446)
  t679 = extract<47:40>(v5446)
  t680 = extract<39:32>(v5446)
  t681 = extract<31:24>(v5446)
  t682 = extract<23:16>(v5446)
  t683 = extract<15:8>(v5446)
  t684 = extract<63:56>(v5381)
  t685 = extract<55:48>(v5381)
  t686 = extract<47:40>(v5381)
  t687 = extract<39:32>(v5381)
  t688 = extract<31:24>(v5381)
  t689 = extract<23:16>(v5381)
  t690 = extract<15:8>(v5381)
  t691 = extract<63:56>(v5405)
  t692 = extract<55:48>(v5405)
  t693 = extract<47:40>(v5405)
  t694 = extract<39:32>(v5405)
  t695 = extract<31:24>(v5405)
  t696 = extract<23:16>(v5405)
  t697 = extract<15:8>(v5405)
  t698 = extract<63:56>(v5270)
  t699 = extract<55:48>(v5270)
  t700 = extract<47:40>(v5270)
  t701 = extract<39:32>(v5270)
  t702 = extract<31:24>(v5270)
  t703 = extract<23:16>(v5270)
  t704 = extract<15:8>(v5270)
  t705 = extract<63:56>(v5350)
  t706 = extract<55:48>(v5350)
  t707 = extract<47:40>(v5350)
  t708 = extract<39:32>(v5350)
  t709 = extract<31:24>(v5350)
  t710 = extract<23:16>(v5350)
  t711 = extract<15:8>(v5350)
  t712 = (((v5442 == 0) ? 0x1 : 0x0) & 0x40)
  t713 = zext<?>(v5521)
  t714 = extract<63:56>(v5590)
  t715 = extract<55:48>(v5590)
  t716 = extract<47:40>(v5590)
  t717 = extract<39:32>(v5590)
  t718 = extract<31:24>(v5590)
  t719 = extract<23:16>(v5590)
  t720 = extract<15:8>(v5590)
  t721 = extract<63:56>(v5625)
  t722 = extract<55:48>(v5625)
  t723 = extract<47:40>(v5625)
  t724 = extract<39:32>(v5625)
  t725 = extract<31:24>(v5625)
  t726 = extract<23:16>(v5625)
  t727 = extract<15:8>(v5625)
  t728 = extract<63:56>(v5832)
  t729 = extract<55:48>(v5832)
  t730 = extract<47:40>(v5832)
  t731 = extract<39:32>(v5832)
  t732 = extract<31:24>(v5832)
  t733 = extract<23:16>(v5832)
  t734 = extract<15:8>(v5832)
  t735 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5634, v5635, v5636, v5637, v5638, v5639, v5640, v5641)
  t736 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t737 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t738 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t739 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5599, v5600, v5601, v5602, v5603, v5604, v5605, v5606)
  t740 = concat(v5493, v5494, v5495, v5496, v5497, v5498, v5499, v5500, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t741 = concat(v5482, v5483, v5484, v5485, v5486, v5487, v5488, v5489, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t742 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t743 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5471, v5472, v5473, v5474, v5475, v5476, v5477, v5478)
  t744 = concat(v5460, v5461, v5462, v5463, v5464, v5465, v5466, v5467, v5449, v5450, v5451, v5452, v5453, v5454, v5455, v5456)
  t745 = extract<63:56>(v6816)
  t746 = extract<55:48>(v6816)
  t747 = extract<47:40>(v6816)
  t748 = extract<39:32>(v6816)
  t749 = extract<31:24>(v6816)
  t750 = extract<23:16>(v6816)
  t751 = extract<15:8>(v6816)
  t752 = extract<63:56>(v6837)
  t753 = extract<55:48>(v6837)
  t754 = extract<47:40>(v6837)
  t755 = extract<39:32>(v6837)
  t756 = extract<31:24>(v6837)
  t757 = extract<23:16>(v6837)
  t758 = extract<15:8>(v6837)
  t759 = extract<63:56>(v5972)
  t760 = extract<55:48>(v5972)
  t761 = extract<47:40>(v5972)
  t762 = extract<39:32>(v5972)
  t763 = extract<31:24>(v5972)
  t764 = extract<23:16>(v5972)
  t765 = extract<15:8>(v5972)
  t766 = (v6900 - v6945)
  t767 = (v6900 - v6975)
  t768 = extract<31:0>(v6992)
  t769 = (v6900 - v7001)
  t770 = ((v7005 == 1) ? 0x1 : 0x0)
  t771 = (((v7005 == 1) ? 0x1 : 0x0) | (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0))
  t772 = zext<?>(v7024)
  t773 = (v6900 - v7040)
  t774 = ((v7044 == 1) ? 0x1 : 0x0)
  t775 = (v6900 - v7054)
  t776 = extract<63:56>(v6900)
  t777 = extract<55:48>(v6900)
  t778 = extract<47:40>(v6900)
  t779 = extract<39:32>(v6900)
  t780 = extract<31:24>(v6900)
  t781 = extract<23:16>(v6900)
  t782 = extract<15:8>(v6900)
  t783 = extract<63:56>(v7159)
  t784 = extract<55:48>(v7159)
  t785 = extract<47:40>(v7159)
  t786 = extract<39:32>(v7159)
  t787 = extract<31:24>(v7159)
  t788 = extract<23:16>(v7159)
  t789 = extract<15:8>(v7159)
  t790 = extract<63:56>(v7250)
  t791 = extract<55:48>(v7250)
  t792 = extract<47:40>(v7250)
  t793 = extract<39:32>(v7250)
  t794 = extract<31:24>(v7250)
  t795 = extract<23:16>(v7250)
  t796 = extract<15:8>(v7250)
  t797 = extract<63:56>(v7554)
  t798 = extract<55:48>(v7554)
  t799 = extract<47:40>(v7554)
  t800 = extract<39:32>(v7554)
  t801 = extract<31:24>(v7554)
  t802 = extract<23:16>(v7554)
  t803 = extract<15:8>(v7554)
  t804 = extract<63:56>(v7585)
  t805 = extract<55:48>(v7585)
  t806 = extract<47:40>(v7585)
  t807 = extract<39:32>(v7585)
  t808 = extract<31:24>(v7585)
  t809 = extract<23:16>(v7585)
  t810 = extract<15:8>(v7585)
  t811 = extract<63:56>(v7598)
  t812 = extract<55:48>(v7598)
  t813 = extract<47:40>(v7598)
  t814 = extract<39:32>(v7598)
  t815 = extract<31:24>(v7598)
  t816 = extract<23:16>(v7598)
  t817 = extract<15:8>(v7598)
  t818 = extract<63:56>(v7611)
  t819 = extract<55:48>(v7611)
  t820 = extract<47:40>(v7611)
  t821 = extract<39:32>(v7611)
  t822 = extract<31:24>(v7611)
  t823 = extract<23:16>(v7611)
  t824 = extract<15:8>(v7611)
  t825 = extract<63:56>(v7624)
  t826 = extract<55:48>(v7624)
  t827 = extract<47:40>(v7624)
  t828 = extract<39:32>(v7624)
  t829 = extract<31:24>(v7624)
  t830 = extract<23:16>(v7624)
  t831 = extract<15:8>(v7624)
  t832 = extract<63:56>(v7637)
  t833 = extract<55:48>(v7637)
  t834 = extract<47:40>(v7637)
  t835 = extract<39:32>(v7637)
  t836 = extract<31:24>(v7637)
  t837 = extract<23:16>(v7637)
  t838 = extract<15:8>(v7637)
  t839 = extract<63:56>(v7650)
  t840 = extract<55:48>(v7650)
  t841 = extract<47:40>(v7650)
  t842 = extract<39:32>(v7650)
  t843 = extract<31:24>(v7650)
  t844 = extract<23:16>(v7650)
  t845 = extract<15:8>(v7650)
  t846 = extract<63:56>(v7665)
  t847 = extract<55:48>(v7665)
  t848 = extract<47:40>(v7665)
  t849 = extract<39:32>(v7665)
  t850 = extract<31:24>(v7665)
  t851 = extract<23:16>(v7665)
  t852 = extract<15:8>(v7665)
  t853 = extract<63:56>(v7748)
  t854 = extract<55:48>(v7748)
  t855 = extract<47:40>(v7748)
  t856 = extract<39:32>(v7748)
  t857 = extract<31:24>(v7748)
  t858 = extract<23:16>(v7748)
  t859 = extract<15:8>(v7748)
  t860 = extract<63:56>(v7960)
  t861 = extract<55:48>(v7960)
  t862 = extract<47:40>(v7960)
  t863 = extract<39:32>(v7960)
  t864 = extract<31:24>(v7960)
  t865 = extract<23:16>(v7960)
  t866 = extract<15:8>(v7960)
  t867 = extract<63:56>(v7998)
  t868 = extract<55:48>(v7998)
  t869 = extract<47:40>(v7998)
  t870 = extract<39:32>(v7998)
  t871 = extract<31:24>(v7998)
  t872 = extract<23:16>(v7998)
  t873 = extract<15:8>(v7998)
  t874 = extract<31:0>(v8016)
  t875 = (v8018 & v8021)
  t876 = extract<63:56>(v8025)
  t877 = extract<55:48>(v8025)
  t878 = extract<47:40>(v8025)
  t879 = extract<39:32>(v8025)
  t880 = extract<31:24>(v8024)
  t881 = extract<23:16>(v8024)
  t882 = extract<15:8>(v8024)
  t883 = extract<63:56>(v8142)
  t884 = extract<55:48>(v8142)
  t885 = extract<47:40>(v8142)
  t886 = extract<39:32>(v8142)
  t887 = extract<31:24>(v8142)
  t888 = extract<23:16>(v8142)
  t889 = extract<15:8>(v8142)
  t890 = ((((~(v6986) & ~(v6990)) == 1) ? 0x1 : 0x0) & ((v8064 == 1) ? 0x1 : 0x0))
  t891 = zext<?>(v8164)
  t892 = (extract<31:0>(v8162) & v8165)
  t893 = extract<63:56>(v8207)
  t894 = extract<55:48>(v8207)
  t895 = extract<47:40>(v8207)
  t896 = extract<39:32>(v8207)
  t897 = extract<31:24>(v8206)
  t898 = extract<23:16>(v8206)
  t899 = extract<15:8>(v8206)
  t900 = extract<63:56>(v8236)
  t901 = extract<55:48>(v8236)
  t902 = extract<47:40>(v8236)
  t903 = extract<39:32>(v8236)
  t904 = extract<31:24>(v8236)
  t905 = extract<23:16>(v8236)
  t906 = extract<15:8>(v8236)
  t907 = (extract<7:0>(v8016) ^ 0x1)
  t908 = (extract<7:0>(v8016) & (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0))
  t909 = zext<?>(v8593)
  t910 = extract<63:56>(v8595)
  t911 = extract<55:48>(v8595)
  t912 = extract<47:40>(v8595)
  t913 = extract<39:32>(v8595)
  t914 = extract<31:24>(v8594)
  t915 = extract<23:16>(v8594)
  t916 = extract<15:8>(v8594)
  t917 = extract<63:56>(v8668)
  t918 = extract<55:48>(v8668)
  t919 = extract<47:40>(v8668)
  t920 = extract<39:32>(v8668)
  t921 = extract<31:24>(v8668)
  t922 = extract<23:16>(v8668)
  t923 = extract<15:8>(v8668)
  t924 = (extract<31:0>(v8574) & extract<31:0>(v8626))
  t925 = extract<63:56>(v8706)
  t926 = extract<55:48>(v8706)
  t927 = extract<47:40>(v8706)
  t928 = extract<39:32>(v8706)
  t929 = extract<31:24>(v8706)
  t930 = extract<23:16>(v8706)
  t931 = extract<15:8>(v8706)
  t932 = extract<63:56>(v8686)
  t933 = extract<55:48>(v8686)
  t934 = extract<47:40>(v8686)
  t935 = extract<39:32>(v8686)
  t936 = extract<31:24>(v8685)
  t937 = extract<23:16>(v8685)
  t938 = extract<15:8>(v8685)
  t939 = extract<31:0>(v9028)
  t940 = ((((~(v7065) & ~(v7069)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8016))
  t941 = zext<?>(v9060)
  t942 = extract<63:56>(v9062)
  t943 = extract<55:48>(v9062)
  t944 = extract<47:40>(v9062)
  t945 = extract<39:32>(v9062)
  t946 = extract<31:24>(v9061)
  t947 = extract<23:16>(v9061)
  t948 = extract<15:8>(v9061)
  t949 = (extract<31:0>(v9093) & extract<31:0>(v9028))
  t950 = extract<63:56>(v9231)
  t951 = extract<55:48>(v9231)
  t952 = extract<47:40>(v9231)
  t953 = extract<39:32>(v9231)
  t954 = extract<31:24>(v9231)
  t955 = extract<23:16>(v9231)
  t956 = extract<15:8>(v9231)
  t957 = extract<63:56>(v9275)
  t958 = extract<55:48>(v9275)
  t959 = extract<47:40>(v9275)
  t960 = extract<39:32>(v9275)
  t961 = extract<31:24>(v9275)
  t962 = extract<23:16>(v9275)
  t963 = extract<15:8>(v9275)
  t964 = extract<63:56>(v9134)
  t965 = extract<55:48>(v9134)
  t966 = extract<47:40>(v9134)
  t967 = extract<39:32>(v9134)
  t968 = extract<31:24>(v9133)
  t969 = extract<23:16>(v9133)
  t970 = extract<15:8>(v9133)
  t971 = (((v7044 == 1) ? 0x1 : 0x0) | (extract<7:0>(v8016) ^ 0x1))
  t972 = zext<?>(v9437)
  t973 = (v9438 & 0x1)
  t974 = extract<31:0>(v9428)
  t975 = extract<63:56>(v9556)
  t976 = extract<55:48>(v9556)
  t977 = extract<47:40>(v9556)
  t978 = extract<39:32>(v9556)
  t979 = extract<31:24>(v9556)
  t980 = extract<23:16>(v9556)
  t981 = extract<15:8>(v9556)
  t982 = extract<63:56>(v9491)
  t983 = extract<55:48>(v9491)
  t984 = extract<47:40>(v9491)
  t985 = extract<39:32>(v9491)
  t986 = extract<31:24>(v9491)
  t987 = extract<23:16>(v9491)
  t988 = extract<15:8>(v9491)
  t989 = extract<63:56>(v9515)
  t990 = extract<55:48>(v9515)
  t991 = extract<47:40>(v9515)
  t992 = extract<39:32>(v9515)
  t993 = extract<31:24>(v9515)
  t994 = extract<23:16>(v9515)
  t995 = extract<15:8>(v9515)
  t996 = extract<63:56>(v9377)
  t997 = extract<55:48>(v9377)
  t998 = extract<47:40>(v9377)
  t999 = extract<39:32>(v9377)
  t1000 = extract<31:24>(v9377)
  t1001 = extract<23:16>(v9377)
  t1002 = extract<15:8>(v9377)
  t1003 = extract<63:56>(v9460)
  t1004 = extract<55:48>(v9460)
  t1005 = extract<47:40>(v9460)
  t1006 = extract<39:32>(v9460)
  t1007 = extract<31:24>(v9460)
  t1008 = extract<23:16>(v9460)
  t1009 = extract<15:8>(v9460)
  t1010 = ((((v9552 == 0) ? 0x1 : 0x0) | ((v7005 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v8016) ^ 0x1) | ((v7005 == 1) ? 0x1 : 0x0)))
  t1011 = zext<?>(v9631)
  t1012 = extract<63:56>(v9700)
  t1013 = extract<55:48>(v9700)
  t1014 = extract<47:40>(v9700)
  t1015 = extract<39:32>(v9700)
  t1016 = extract<31:24>(v9700)
  t1017 = extract<23:16>(v9700)
  t1018 = extract<15:8>(v9700)
  t1019 = extract<63:56>(v9735)
  t1020 = extract<55:48>(v9735)
  t1021 = extract<47:40>(v9735)
  t1022 = extract<39:32>(v9735)
  t1023 = extract<31:24>(v9735)
  t1024 = extract<23:16>(v9735)
  t1025 = extract<15:8>(v9735)
  t1026 = extract<63:56>(v9789)
  t1027 = extract<55:48>(v9789)
  t1028 = extract<47:40>(v9789)
  t1029 = extract<39:32>(v9789)
  t1030 = extract<31:24>(v9789)
  t1031 = extract<23:16>(v9789)
  t1032 = extract<15:8>(v9789)
  t1033 = extract<63:56>(v9909)
  t1034 = extract<55:48>(v9909)
  t1035 = extract<47:40>(v9909)
  t1036 = extract<39:32>(v9909)
  t1037 = extract<31:24>(v9909)
  t1038 = extract<23:16>(v9909)
  t1039 = extract<15:8>(v9909)
  t1040 = extract<63:56>(v9942)
  t1041 = extract<55:48>(v9942)
  t1042 = extract<47:40>(v9942)
  t1043 = extract<39:32>(v9942)
  t1044 = extract<31:24>(v9942)
  t1045 = extract<23:16>(v9942)
  t1046 = extract<15:8>(v9942)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14143afa8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14180d2ef: mov rbp, rsp
    rbp = v2783;

    // 0x14180d2f9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14180d301: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14180d309: mov r14, r12
    r14 = v2673;

    // 0x14180d320: mov rax, rsi
    rax = v2828;

    // 0x14180d323: mov r11, rsi
    r11 = v2828;

    // 0x14180d370: setb bl
    rbx = t1;

    // 0x14180d376: or bl, r8b
    rbx = t1;

    // 0x14180d381: add r12, rdx
    r12 = v2820;

    // 0x14180d3b6: mov rsi, r9
    rsi = v2807;

    // 0x14180d428: mov r13, rax
    r13 = v3102;

    // 0x14180d43c: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x14180d45e: mov rsi, qword ptr [r14 + 0x198]
    rsi = v2729;

    // 0x14180d46f: mov r11, rsi
    r11 = v3174;

    // 0x14180d479: mov rcx, r11
    rcx = v3187;

    // 0x14180d480: mov r8, r11
    r8 = v3187;

    // 0x14180d497: mov r14, rsi
    r14 = v3174;

    // 0x14180d4a1: mov rcx, r14
    rcx = v3234;

    // 0x14180d4a8: mov r11, r14
    r11 = v3234;

    // 0x14180d4ca: mov rbx, rsi
    rbx = v3174;

    // 0x14180d4d4: mov rcx, rbx
    rcx = v3296;

    // 0x14180d4db: mov r15, rbx
    r15 = v3296;

    // 0x14180d513: mov rbx, rsi
    rbx = v3174;

    // 0x14180d524: mov rcx, rbx
    rcx = v3384;

    // 0x14180d52b: mov r15, rbx
    r15 = v3384;

    // 0x14180d566: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2809;

    // 0x14180d56a: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x14180d571: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x14180d579: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x14180d581: mov r10, qword ptr [rcx + 0x88]
    r10 = v2058;

    // 0x14180d58f: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x14180d59d: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x14180d5ab: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x14180d5b2: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x14180d5e3: mov rax, rsi
    rax = v3174;

    // 0x14180d5ed: mov rcx, rax
    rcx = v3611;

    // 0x14180d5f4: mov rbx, rax
    rbx = v3611;

    // 0x14180d606: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3064;

    // 0x14180d63c: mov rax, rdx
    rax = v3568;

    // 0x14180d63f: xor rax, r8
    rax = t2;

    // 0x14180d642: imul rax, r8
    rax = t3;

    // 0x14180d646: mov rcx, rax
    rcx = v3725;

    // 0x14180d649: shr rcx, 0x3c
    rcx = t4;

    // 0x14180d64d: mov rdi, rax
    rdi = v3725;

    // 0x14180d650: shr rdi, 0x20
    rdi = t5;

    // 0x14180d654: shr rdi, cl
    rdi = t6;

    // 0x14180d657: xor rdi, rax
    rdi = t7;

    // 0x14180d664: mov r10, rdx
    r10 = v3568;

    // 0x14180d667: xor r10, rax
    r10 = t8;

    // 0x14180d66a: imul r10, rax
    r10 = t9;

    // 0x14180d66e: mov rcx, r10
    rcx = v3772;

    // 0x14180d671: shr rcx, 0x3c
    rcx = t10;

    // 0x14180d675: mov r9, r10
    r9 = v3772;

    // 0x14180d678: shr r9, 0x20
    r9 = t11;

    // 0x14180d67c: shr r9, cl
    r9 = t12;

    // 0x14180d67f: imul rdi, r8
    rdi = t13;

    // 0x14180d683: xor r9, r10
    r9 = t14;

    // 0x14180d686: imul r9, rax
    r9 = t15;

    // 0x14180d68a: xor r9, rdi
    r9 = t16;

    // 0x14180d697: mov r8, rdx
    r8 = v3568;

    // 0x14180d69a: xor r8, rax
    r8 = t17;

    // 0x14180d69d: imul r8, rax
    r8 = t18;

    // 0x14180d6a1: mov rcx, r8
    rcx = v3834;

    // 0x14180d6a4: shr rcx, 0x3c
    rcx = t19;

    // 0x14180d6a8: mov r10, r8
    r10 = v3834;

    // 0x14180d6ab: shr r10, 0x20
    r10 = t20;

    // 0x14180d6af: shr r10, cl
    r10 = t21;

    // 0x14180d6bc: xor rcx, r9
    rcx = t22;

    // 0x14180d6c6: xor r10, r8
    r10 = t23;

    // 0x14180d6c9: imul r10, rax
    r10 = t24;

    // 0x14180d6cd: xor r10, rdi
    r10 = t25;

    // 0x14180d6da: xor r8, r10
    r8 = t26;

    // 0x14180d6e4: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x14180d6fe: sub r9, rsi
    r9 = v3945;

    // 0x14180d701: imul r9, rax
    r9 = v3947;

    // 0x14180d705: mov rax, rcx
    rax = v3865;

    // 0x14180d708: or rax, r8
    rax = t27;

    // 0x14180d70b: sete al
    rax = t28;

    // 0x14180d718: mov r10, rdx
    r10 = v3568;

    // 0x14180d71b: xor r10, r8
    r10 = t29;

    // 0x14180d71e: imul r10, r8
    r10 = t30;

    // 0x14180d722: mov rcx, r10
    rcx = v3981;

    // 0x14180d725: shr rcx, 0x3c
    rcx = t31;

    // 0x14180d729: mov r11, r10
    r11 = v3981;

    // 0x14180d72c: shr r11, 0x20
    r11 = t32;

    // 0x14180d730: shr r11, cl
    r11 = t33;

    // 0x14180d733: xor r11, r10
    r11 = t34;

    // 0x14180d736: imul r11, r8
    r11 = t35;

    // 0x14180d73a: and bl, al
    rbx = t36;

    // 0x14180d73c: xor r11, rdi
    r11 = t37;

    // 0x14180d74b: xor rcx, r11
    rcx = t38;

    // 0x14180d752: sete al
    rax = t39;

    // 0x14180d755: mov r10, rax
    r10 = v4062;

    // 0x14180d758: movzx eax, bl
    rax = t40;

    // 0x14180d765: xor rdx, r8
    rdx = t41;

    // 0x14180d768: imul rdx, r8
    rdx = t42;

    // 0x14180d76c: mov rcx, rdx
    rcx = v4079;

    // 0x14180d76f: shr rcx, 0x3c
    rcx = t43;

    // 0x14180d773: mov r11, rdx
    r11 = v4079;

    // 0x14180d776: shr r11, 0x20
    r11 = t44;

    // 0x14180d77a: shr r11, cl
    r11 = t45;

    // 0x14180d77d: and r10d, eax
    r10 = t46;

    // 0x14180d784: xor r11, rdx
    r11 = t47;

    // 0x14180d787: imul r11, r8
    r11 = t48;

    // 0x14180d78b: xor r11, rdi
    r11 = t49;

    // 0x14180d795: add r9, rsi
    r9 = v3955;

    // 0x14180d798: mov rax, r11
    rax = v4138;

    // 0x14180d79b: sub rax, r9
    rax = t50;

    // 0x14180d7a8: add r13, rax
    r13 = t51;

    // 0x14180d7ab: imul r13, r10
    r13 = t52;

    // 0x14180d7af: add r13, r9
    r13 = t53;

    // 0x14180d7bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v3516;

    // 0x14180d7c0: mov rax, r9
    rax = v4198;

    // 0x14180d7c3: xor rax, rsi
    rax = t54;

    // 0x14180d7c6: imul rax, rsi
    rax = t55;

    // 0x14180d7ca: mov rcx, rax
    rcx = v4209;

    // 0x14180d7cd: shr rcx, 0x3c
    rcx = t56;

    // 0x14180d7d1: mov rdx, rax
    rdx = v4209;

    // 0x14180d7d4: shr rdx, 0x20
    rdx = t57;

    // 0x14180d7d8: shr rdx, cl
    rdx = t58;

    // 0x14180d7db: xor rdx, rax
    rdx = t59;

    // 0x14180d7e8: mov r8, r9
    r8 = v4198;

    // 0x14180d7eb: mov r10, r9
    r10 = v4198;

    // 0x14180d7ee: xor r8, rdi
    r8 = t60;

    // 0x14180d7f1: imul r8, rdi
    r8 = t61;

    // 0x14180d7f5: mov rcx, r8
    rcx = v4258;

    // 0x14180d7f8: shr rcx, 0x3c
    rcx = t62;

    // 0x14180d7fc: mov rax, r8
    rax = v4258;

    // 0x14180d7ff: shr rax, 0x20
    rax = t63;

    // 0x14180d803: shr rax, cl
    rax = t64;

    // 0x14180d806: imul rdx, rsi
    rdx = t65;

    // 0x14180d80a: xor rax, r8
    rax = t66;

    // 0x14180d80d: imul rax, rdi
    rax = t67;

    // 0x14180d811: xor rdx, rax
    rdx = t68;

    // 0x14180d81e: mov rdi, r9
    rdi = v4198;

    // 0x14180d821: xor rdi, rsi
    rdi = t69;

    // 0x14180d824: imul rdi, rsi
    rdi = t70;

    // 0x14180d828: mov rcx, rdi
    rcx = v4320;

    // 0x14180d82b: shr rcx, 0x3c
    rcx = t71;

    // 0x14180d82f: mov r8, rdi
    r8 = v4320;

    // 0x14180d832: shr r8, 0x20
    r8 = t72;

    // 0x14180d836: shr r8, cl
    r8 = t73;

    // 0x14180d843: xor rcx, rdx
    rcx = t74;

    // 0x14180d846: xor r8, rdi
    r8 = t75;

    // 0x14180d849: imul r8, rsi
    r8 = t76;

    // 0x14180d84d: xor r8, rax
    r8 = t77;

    // 0x14180d85a: xor rdx, r8
    rdx = t78;

    // 0x14180d85d: or rdx, rcx
    rdx = t79;

    // 0x14180d86a: mov rdi, r9
    rdi = v4198;

    // 0x14180d86d: xor rdi, rsi
    rdi = t80;

    // 0x14180d870: imul rdi, rsi
    rdi = t81;

    // 0x14180d874: mov rcx, rdi
    rcx = v4403;

    // 0x14180d877: shr rcx, 0x3c
    rcx = t82;

    // 0x14180d87b: mov r8, rdi
    r8 = v4403;

    // 0x14180d87e: shr r8, 0x20
    r8 = t83;

    // 0x14180d882: shr r8, cl
    r8 = t84;

    // 0x14180d885: xor r8, rdi
    r8 = t85;

    // 0x14180d888: imul r8, rsi
    r8 = t86;

    // 0x14180d88c: xor r8, rax
    r8 = t87;

    // 0x14180d899: xor rcx, r8
    rcx = t88;

    // 0x14180d8a8: mov r8, qword ptr [rbp - 0x40]
    r8 = v2869;

    // 0x14180d8b9: sub r11, r13
    r11 = t89;

    // 0x14180d8c9: or rcx, rdx
    rcx = t90;

    // 0x14180d8cc: sete sil
    rsi = t91;

    // 0x14180d8da: mov rdi, r9
    rdi = v4198;

    // 0x14180d8dd: xor rdi, rdx
    rdi = t92;

    // 0x14180d8e0: imul rdi, rdx
    rdi = t93;

    // 0x14180d8e4: mov rcx, rdi
    rcx = v4537;

    // 0x14180d8e7: shr rcx, 0x3c
    rcx = t94;

    // 0x14180d8eb: mov r9, rdi
    r9 = v4537;

    // 0x14180d8ee: shr r9, 0x20
    r9 = t95;

    // 0x14180d8f2: shr r9, cl
    r9 = t96;

    // 0x14180d8f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3155;

    // 0x14180d8f9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3459;

    // 0x14180d908: mov r14, r8
    r14 = v4583;

    // 0x14180d90b: xor r9, rdi
    r9 = t97;

    // 0x14180d90e: imul r9, rdx
    r9 = t98;

    // 0x14180d912: xor r9, rax
    r9 = t99;

    // 0x14180d919: mov rax, r9
    rax = v4603;

    // 0x14180d91c: sub rax, r13
    rax = t100;

    // 0x14180d91f: sub rax, r11
    rax = v4623;

    // 0x14180d92c: mov rbx, r10
    rbx = v4249;

    // 0x14180d92f: mov rsi, r10
    rsi = v4249;

    // 0x14180d932: xor rsi, rdx
    rsi = t101;

    // 0x14180d935: imul rsi, rdx
    rsi = t102;

    // 0x14180d939: mov rcx, rsi
    rcx = v4652;

    // 0x14180d93c: shr rcx, 0x3c
    rcx = t103;

    // 0x14180d940: mov rdi, rsi
    rdi = v4652;

    // 0x14180d943: shr rdi, 0x20
    rdi = t104;

    // 0x14180d947: shr rdi, cl
    rdi = t105;

    // 0x14180d954: add r10, rax
    r10 = t106;

    // 0x14180d957: xor rdi, rsi
    rdi = t107;

    // 0x14180d95a: imul rdi, rdx
    rdi = t108;

    // 0x14180d968: mov rsi, rbx
    rsi = v4641;

    // 0x14180d96b: xor rsi, rdx
    rsi = t109;

    // 0x14180d96e: imul rsi, rdx
    rsi = t110;

    // 0x14180d972: mov rcx, rsi
    rcx = v4713;

    // 0x14180d975: shr rcx, 0x3c
    rcx = t111;

    // 0x14180d979: mov rax, rsi
    rax = v4713;

    // 0x14180d97c: shr rax, 0x20
    rax = t112;

    // 0x14180d980: shr rax, cl
    rax = t113;

    // 0x14180d983: xor rax, rsi
    rax = t114;

    // 0x14180d986: imul rax, rdx
    rax = t115;

    // 0x14180d98a: xor rax, rdi
    rax = t116;

    // 0x14180d997: mov rsi, rbx
    rsi = v4641;

    // 0x14180d99a: xor rsi, rdx
    rsi = t117;

    // 0x14180d99d: imul rsi, rdx
    rsi = t118;

    // 0x14180d9a1: mov rcx, rsi
    rcx = v4771;

    // 0x14180d9a4: shr rcx, 0x3c
    rcx = t119;

    // 0x14180d9a8: mov r9, rsi
    r9 = v4771;

    // 0x14180d9ab: shr r9, 0x20
    r9 = t120;

    // 0x14180d9af: shr r9, cl
    r9 = t121;

    // 0x14180d9bc: xor rcx, rax
    rcx = t122;

    // 0x14180d9bf: xor r9, rsi
    r9 = t123;

    // 0x14180d9c2: imul r9, rdx
    r9 = t124;

    // 0x14180d9c6: xor r9, rdi
    r9 = t125;

    // 0x14180d9d3: xor rdx, r9
    rdx = t126;

    // 0x14180d9d6: or rdx, rcx
    rdx = t127;

    // 0x14180d9e3: mov rsi, rbx
    rsi = v4641;

    // 0x14180d9e6: xor rsi, rax
    rsi = t128;

    // 0x14180d9e9: imul rsi, rax
    rsi = t129;

    // 0x14180d9ed: mov rcx, rsi
    rcx = v4854;

    // 0x14180d9f0: shr rcx, 0x3c
    rcx = t130;

    // 0x14180d9f4: mov r9, rsi
    r9 = v4854;

    // 0x14180d9f7: shr r9, 0x20
    r9 = t131;

    // 0x14180d9fb: shr r9, cl
    r9 = t132;

    // 0x14180d9fe: xor r9, rsi
    r9 = t133;

    // 0x14180da01: imul r9, rax
    r9 = t134;

    // 0x14180da05: xor r9, rdi
    r9 = t135;

    // 0x14180da12: xor rcx, r9
    rcx = t136;

    // 0x14180da1d: mov r8, qword ptr [rbp - 0x30]
    r8 = v2976;

    // 0x14180da2b: add rax, r13
    rax = v4188;

    // 0x14180da38: sub rsi, rax
    rsi = t137;

    // 0x14180da4a: or rcx, rdx
    rcx = t138;

    // 0x14180da4d: sete r9b
    r9 = t139;

    // 0x14180da5b: xor rbx, rdx
    rbx = t140;

    // 0x14180da5e: imul rbx, rdx
    rbx = t141;

    // 0x14180da62: mov rcx, rbx
    rcx = v4998;

    // 0x14180da65: shr rcx, 0x3c
    rcx = t142;

    // 0x14180da69: mov r15, rbx
    r15 = v4998;

    // 0x14180da6c: shr r15, 0x20
    r15 = t143;

    // 0x14180da70: shr r15, cl
    r15 = t144;

    // 0x14180da76: xor r15, rbx
    r15 = t145;

    // 0x14180da79: imul r15, rdx
    r15 = t146;

    // 0x14180da7d: xor r15, rdi
    r15 = t147;

    // 0x14180da80: sub r15, r13
    r15 = t148;

    // 0x14180da83: sub r15, r11
    r15 = v5052;

    // 0x14180da86: sub r15, r10
    r15 = v5060;

    // 0x14180da89: sub r15, rsi
    r15 = v5068;

    // 0x14180da96: add rdx, r15
    rdx = t149;

    // 0x14180da99: add rax, qword ptr [rbp - 0x68]
    rax = t150;

    // 0x14180da9d: add rax, rsi
    rax = v5094;

    // 0x14180daaa: add rcx, rax
    rcx = t151;

    // 0x14180dab1: add rcx, rdx
    rcx = v5112;

    // 0x14180dab8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3529;

    // 0x14180dabf: mov rdx, rcx
    rdx = v5143;

    // 0x14180dac2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3174;

    // 0x14180dac9: sub rdx, r8
    rdx = t152;

    // 0x14180dacc: mov r15, r14
    r15 = v4590;

    // 0x14180dacf: or r15, qword ptr [rbp - 0x58]
    r15 = v4493;

    // 0x14180dad3: mov rax, qword ptr [rbp - 0x10]
    rax = v3927;

    // 0x14180dad7: or rax, qword ptr [rbp - 0x20]
    rax = t153;

    // 0x14180dadf: mov rsi, r15
    rsi = v5159;

    // 0x14180dae2: or rsi, rax
    rsi = v5168;

    // 0x14180dae5: imul rsi, rdx
    rsi = t154;

    // 0x14180dae9: mov rax, qword ptr [rbp - 0x60]
    rax = v3503;

    // 0x14180daed: mov rdi, rax
    rdi = v5199;

    // 0x14180daf0: sub rdi, r8
    rdi = t155;

    // 0x14180daf3: add r8, rsi
    r8 = t156;

    // 0x14180daf6: sub rdi, rsi
    rdi = t157;

    // 0x14180daf9: sub rdx, rsi
    rdx = t158;

    // 0x14180db01: add r8, rdi
    r8 = v5211;

    // 0x14180db04: sub rdx, rdi
    rdx = v5227;

    // 0x14180db0f: add rdx, r8
    rdx = v5239;

    // 0x14180db20: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3542;

    // 0x14180db27: mov rsi, r14
    rsi = v5287;

    // 0x14180db2a: sub rsi, rdi
    rsi = t159;

    // 0x14180db37: add r8, rsi
    r8 = t160;

    // 0x14180db4b: mov bl, byte ptr [rbp - 1]
    rbx = t161;

    // 0x14180db58: or rdi, r9
    rdi = v5332;

    // 0x14180db5b: imul r8, rdi
    r8 = v5301;

    // 0x14180db5f: add rsi, r8
    rsi = t162;

    // 0x14180db62: mov r13, qword ptr [rbp - 0x80]
    r13 = v4044;

    // 0x14180db66: or r13, qword ptr [rbp - 0x88]
    r13 = t163;

    // 0x14180db6d: mov r8, rax
    r8 = v5199;

    // 0x14180db70: sub r8, r14
    r8 = t164;

    // 0x14180db73: imul r8, rdi
    r8 = v5369;

    // 0x14180db77: add r8, r14
    r8 = t165;

    // 0x14180db7a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3570;

    // 0x14180db81: mov r11, qword ptr [rbp - 0x50]
    r11 = v3516;

    // 0x14180db85: sub r11, r12
    r11 = t166;

    // 0x14180db88: imul r11, rdi
    r11 = v5393;

    // 0x14180db8c: add r11, r12
    r11 = t167;

    // 0x14180db8f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3555;

    // 0x14180db96: mov r9, rcx
    r9 = v5143;

    // 0x14180db99: sub r10, rcx
    r10 = t168;

    // 0x14180db9c: mov cl, byte ptr [rbp - 3]
    rcx = t169;

    // 0x14180db9f: mov eax, ebx
    rax = t170;

    // 0x14180dba1: or al, cl
    rax = t171;

    // 0x14180dba3: or r13, qword ptr [rbp - 0x90]
    r13 = t172;

    // 0x14180dbaa: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2809;

    // 0x14180dbae: mov r13, qword ptr [rbp - 0x30]
    r13 = v5124;

    // 0x14180dbcb: mov r11, rbx
    r11 = v5444;

    // 0x14180dbce: setne dl
    rdx = t173;

    // 0x14180dbd1: or dl, cl
    rdx = t173;

    // 0x14180dbd3: and dl, al
    rdx = t174;

    // 0x14180dbd5: movzx edx, dl
    rdx = t175;

    // 0x14180dbd8: or rdx, r15
    rdx = v5523;

    // 0x14180dbdb: imul rdx, r10
    rdx = t176;

    // 0x14180dbdf: sub r14, r9
    r14 = t177;

    // 0x14180dbe2: lea rsi, [rdx + r9]
    rsi = t178;

    // 0x14180dbe6: sub r14, rdx
    r14 = t179;

    // 0x14180dbe9: sub r10, rdx
    r10 = t180;

    // 0x14180dbec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4956;

    // 0x14180dbf4: add rsi, r14
    rsi = v5544;

    // 0x14180dbf7: sub r10, r14
    r10 = v5554;

    // 0x14180dbfa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5027;

    // 0x14180dc02: add r10, rsi
    r10 = v5568;

    // 0x14180dc0c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3503;

    // 0x14180dc10: mov rsi, r12
    rsi = v5389;

    // 0x14180dc13: sub rsi, rdx
    rsi = t181;

    // 0x14180dc16: imul rsi, rdi
    rsi = v5613;

    // 0x14180dc1a: add rsi, rdx
    rsi = t182;

    // 0x14180dc2e: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x14180dc35: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3585;

    // 0x14180dc3c: sub rdx, rdi
    rdx = v5648;

    // 0x14180dc50: add rsi, rdi
    rsi = v5655;

    // 0x14180dc67: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3132;

    // 0x14180dc6e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3490;

    // 0x14180dc97: add rdi, qword ptr [rbp - 0x28]
    rdi = t183;

    // 0x14180dc9b: sub rdi, r8
    rdi = v5751;

    // 0x14180dca8: add r10, rdi
    r10 = t184;

    // 0x14180dcb0: add r8, rdx
    r8 = v5700;

    // 0x14180dcc0: add rdx, r10
    rdx = v5791;

    // 0x14180dcd4: add rdx, qword ptr [rbp - 0xa8]
    rdx = t185;

    // 0x14180dcdb: imul rdx, qword ptr [rbp - 0x20]
    rdx = t186;

    // 0x14180dce0: add rsi, rdx
    rsi = t187;

    // 0x14180dcf4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5168;

    // 0x14180dcf8: imul rdx, rsi
    rdx = t188;

    // 0x14180dd0c: imul rax, rsi
    rax = t189;

    // 0x14180dd1a: add rsi, rax
    rsi = t190;

    // 0x14180dd21: mov rdi, rbx
    rdi = v5584;

    // 0x14180dd24: or rdi, rcx
    rdi = v5562;

    // 0x14180dd27: sub rax, rsi
    rax = v5869;

    // 0x14180dd2a: mov rcx, rax
    rcx = v5896;

    // 0x14180dd37: add rax, rcx
    rax = t191;

    // 0x14180dd3e: add rdx, r9
    rdx = t192;

    // 0x14180dd41: add rdx, rsi
    rdx = v5920;

    // 0x14180dd44: add rdx, rax
    rdx = v5928;

    // 0x14180dd51: add rax, rdx
    rax = t193;

    // 0x14180dd54: add rax, r13
    rax = t194;

    // 0x14180dd57: mov r12, r11
    r12 = v5503;

    // 0x14180dd61: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5799;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5832;

    // 0x14038d65a: mov rsp, r12
    rsp = v5962;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;

    // 0x14038d691: mov r12, rsp
    r12 = v6784;

    // 0x1422d3c70: mov rax, qword ptr [r12]
    rax = v5446;

    // 0x1422d3c7e: add rcx, rax
    rcx = t205;

    // 0x1422d3c8f: add rdx, rax
    rdx = t206;

    // 0x1422d3c9a: add rcx, qword ptr [r12 + 0xc0]
    rcx = t207;

    // 0x1422d3cac: add rax, rcx
    rax = t208;

    // 0x14180d2ef: mov rbp, rsp
    rbp = v6876;

    // 0x14180d301: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v6837;

    // 0x14180d309: mov r14, r12
    r14 = v6793;

    // 0x14180d316: xor rdx, r9
    rdx = t209;

    // 0x14180d319: add rdx, rcx
    rdx = t210;

    // 0x14180d320: mov rax, rsi
    rax = v6921;

    // 0x14180d323: mov r11, rsi
    r11 = v6921;

    // 0x14180d326: sub rax, rdx
    rax = t211;

    // 0x14180d333: add rdi, rax
    rdi = t212;

    // 0x14180d346: seta r8b
    r8 = t213;

    // 0x14180d35d: seta al
    rax = t214;

    // 0x14180d370: setb bl
    rbx = t215;

    // 0x14180d376: or bl, r8b
    rbx = t216;

    // 0x14180d379: movzx r12d, bl
    r12 = t217;

    // 0x14180d37d: imul r12, rdi
    r12 = t218;

    // 0x14180d381: add r12, rdx
    r12 = t219;

    // 0x14180d3a5: seta r10b
    r10 = t220;

    // 0x14180d3b3: xor rdx, r9
    rdx = t221;

    // 0x14180d3b6: mov rsi, r9
    rsi = v6900;

    // 0x14180d3c0: add rdx, rcx
    rdx = t222;

    // 0x14180d3cd: add rdi, rdx
    rdi = t223;

    // 0x14180d3da: xor rdx, r9
    rdx = t224;

    // 0x14180d3dd: add rdx, rcx
    rdx = t225;

    // 0x14180d3ea: add r9, rdx
    r9 = t226;

    // 0x14180d3f7: xor rdx, rsi
    rdx = t227;

    // 0x14180d404: add rax, rdx
    rax = t228;

    // 0x14180d415: xor rdx, rsi
    rdx = t229;

    // 0x14180d418: add rdx, rcx
    rdx = t230;

    // 0x14180d425: add rax, rdx
    rax = t231;

    // 0x14180d428: mov r13, rax
    r13 = v7197;

    // 0x14180d435: xor rcx, rsi
    rcx = t232;

    // 0x14180d457: add rdx, rcx
    rdx = t233;

    // 0x14180d46f: mov r11, rsi
    r11 = v7269;

    // 0x14180d472: xor r11, rdx
    r11 = v7271;

    // 0x14180d479: mov rcx, r11
    rcx = v7282;

    // 0x14180d480: mov r8, r11
    r8 = v7282;

    // 0x14180d497: mov r14, rsi
    r14 = v7269;

    // 0x14180d49a: xor r14, rbx
    r14 = v7318;

    // 0x14180d4a1: mov rcx, r14
    rcx = v7329;

    // 0x14180d4a8: mov r11, r14
    r11 = v7329;

    // 0x14180d4ca: mov rbx, rsi
    rbx = v7269;

    // 0x14180d4cd: xor rbx, rdx
    rbx = v7380;

    // 0x14180d4d4: mov rcx, rbx
    rcx = v7391;

    // 0x14180d4db: mov r15, rbx
    r15 = v7391;

    // 0x14180d513: mov rbx, rsi
    rbx = v7269;

    // 0x14180d51d: xor rbx, r11
    rbx = v7457;

    // 0x14180d524: mov rcx, rbx
    rcx = v7479;

    // 0x14180d52b: mov r15, rbx
    r15 = v7479;

    // 0x14180d550: imul rdi, r10
    rdi = t234;

    // 0x14180d554: imul r9, r10
    r9 = t235;

    // 0x14180d558: imul r13, r10
    r13 = t236;

    // 0x14180d566: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6902;

    // 0x14180d56a: mov rax, qword ptr [rcx]
    rax = v6816;

    // 0x14180d571: mov rax, qword ptr [rcx + 8]
    rax = v5381;

    // 0x14180d579: mov rax, qword ptr [rcx + 0x30]
    rax = v5405;

    // 0x14180d581: mov r10, qword ptr [rcx + 0x88]
    r10 = v5270;

    // 0x14180d58f: mov rax, qword ptr [rcx + 0xe8]
    rax = v5350;

    // 0x14180d59d: mov rax, qword ptr [rcx + 0xf0]
    rax = v5590;

    // 0x14180d5ab: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x14180d5b2: mov rax, qword ptr [rcx + 0x170]
    rax = v5625;

    // 0x14180d5ca: mov rax, qword ptr [rcx + r12]
    rax = v4583;

    // 0x14180d5e3: mov rax, rsi
    rax = v7269;

    // 0x14180d5e6: xor rax, r12
    rax = v7695;

    // 0x14180d5ed: mov rcx, rax
    rcx = v7706;

    // 0x14180d5f4: mov rbx, rax
    rbx = v7706;

    // 0x14180d606: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7159;

    // 0x14180d63c: mov rax, rdx
    rax = v7663;

    // 0x14180d63f: xor rax, r8
    rax = t237;

    // 0x14180d642: imul rax, r8
    rax = t238;

    // 0x14180d646: mov rcx, rax
    rcx = v7820;

    // 0x14180d649: shr rcx, 0x3c
    rcx = t239;

    // 0x14180d64d: mov rdi, rax
    rdi = v7820;

    // 0x14180d650: shr rdi, 0x20
    rdi = t240;

    // 0x14180d654: shr rdi, cl
    rdi = t241;

    // 0x14180d657: xor rdi, rax
    rdi = t242;

    // 0x14180d664: mov r10, rdx
    r10 = v7663;

    // 0x14180d667: xor r10, rax
    r10 = t243;

    // 0x14180d66a: imul r10, rax
    r10 = t244;

    // 0x14180d66e: mov rcx, r10
    rcx = v7867;

    // 0x14180d671: shr rcx, 0x3c
    rcx = t245;

    // 0x14180d675: mov r9, r10
    r9 = v7867;

    // 0x14180d678: shr r9, 0x20
    r9 = t246;

    // 0x14180d67c: shr r9, cl
    r9 = t247;

    // 0x14180d67f: imul rdi, r8
    rdi = t248;

    // 0x14180d683: xor r9, r10
    r9 = t249;

    // 0x14180d686: imul r9, rax
    r9 = t250;

    // 0x14180d68a: xor r9, rdi
    r9 = t251;

    // 0x14180d697: mov r8, rdx
    r8 = v7663;

    // 0x14180d69a: xor r8, rax
    r8 = t252;

    // 0x14180d69d: imul r8, rax
    r8 = t253;

    // 0x14180d6a1: mov rcx, r8
    rcx = v7929;

    // 0x14180d6a4: shr rcx, 0x3c
    rcx = t254;

    // 0x14180d6a8: mov r10, r8
    r10 = v7929;

    // 0x14180d6ab: shr r10, 0x20
    r10 = t255;

    // 0x14180d6af: shr r10, cl
    r10 = t256;

    // 0x14180d6bc: xor rcx, r9
    rcx = t257;

    // 0x14180d6c6: xor r10, r8
    r10 = t258;

    // 0x14180d6c9: imul r10, rax
    r10 = t259;

    // 0x14180d6cd: xor r10, rdi
    r10 = t260;

    // 0x14180d6da: xor r8, r10
    r8 = t261;

    // 0x14180d6e4: mov r12, qword ptr [rbp - 0x38]
    r12 = v6900;

    // 0x14180d6e8: mov eax, r12d
    rax = t262;

    // 0x14180d6eb: mov ebx, dword ptr [rbp - 0x20]
    rbx = t263;

    // 0x14180d6ee: and eax, ebx
    rax = t264;

    // 0x14180d6fe: sub r9, rsi
    r9 = v8043;

    // 0x14180d701: imul r9, rax
    r9 = t265;

    // 0x14180d705: mov rax, rcx
    rax = v7960;

    // 0x14180d708: or rax, r8
    rax = t266;

    // 0x14180d70b: sete al
    rax = t267;

    // 0x14180d718: mov r10, rdx
    r10 = v7663;

    // 0x14180d71b: xor r10, r8
    r10 = t268;

    // 0x14180d71e: imul r10, r8
    r10 = t269;

    // 0x14180d722: mov rcx, r10
    rcx = v8079;

    // 0x14180d725: shr rcx, 0x3c
    rcx = t270;

    // 0x14180d729: mov r11, r10
    r11 = v8079;

    // 0x14180d72c: shr r11, 0x20
    r11 = t271;

    // 0x14180d730: shr r11, cl
    r11 = t272;

    // 0x14180d733: xor r11, r10
    r11 = t273;

    // 0x14180d736: imul r11, r8
    r11 = t274;

    // 0x14180d73a: and bl, al
    rbx = t275;

    // 0x14180d73c: xor r11, rdi
    r11 = t276;

    // 0x14180d74b: xor rcx, r11
    rcx = t277;

    // 0x14180d752: sete al
    rax = t278;

    // 0x14180d755: mov r10, rax
    r10 = v8160;

    // 0x14180d758: movzx eax, bl
    rax = t279;

    // 0x14180d765: xor rdx, r8
    rdx = t280;

    // 0x14180d768: imul rdx, r8
    rdx = t281;

    // 0x14180d76c: mov rcx, rdx
    rcx = v8177;

    // 0x14180d76f: shr rcx, 0x3c
    rcx = t282;

    // 0x14180d773: mov r11, rdx
    r11 = v8177;

    // 0x14180d776: shr r11, 0x20
    r11 = t283;

    // 0x14180d77a: shr r11, cl
    r11 = t284;

    // 0x14180d77d: and r10d, eax
    r10 = t285;

    // 0x14180d784: xor r11, rdx
    r11 = t286;

    // 0x14180d787: imul r11, r8
    r11 = t287;

    // 0x14180d78b: xor r11, rdi
    r11 = t288;

    // 0x14180d795: add r9, rsi
    r9 = v8053;

    // 0x14180d798: mov rax, r11
    rax = v8236;

    // 0x14180d79b: sub rax, r9
    rax = t289;

    // 0x14180d7a8: add r13, rax
    r13 = t290;

    // 0x14180d7ab: imul r13, r10
    r13 = t291;

    // 0x14180d7af: add r13, r9
    r13 = t292;

    // 0x14180d7bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v7611;

    // 0x14180d7c0: mov rax, r9
    rax = v8296;

    // 0x14180d7c3: xor rax, rsi
    rax = t293;

    // 0x14180d7c6: imul rax, rsi
    rax = t294;

    // 0x14180d7ca: mov rcx, rax
    rcx = v8307;

    // 0x14180d7cd: shr rcx, 0x3c
    rcx = t295;

    // 0x14180d7d1: mov rdx, rax
    rdx = v8307;

    // 0x14180d7d4: shr rdx, 0x20
    rdx = t296;

    // 0x14180d7d8: shr rdx, cl
    rdx = t297;

    // 0x14180d7db: xor rdx, rax
    rdx = t298;

    // 0x14180d7e8: mov r8, r9
    r8 = v8296;

    // 0x14180d7eb: mov r10, r9
    r10 = v8296;

    // 0x14180d7ee: xor r8, rdi
    r8 = t299;

    // 0x14180d7f1: imul r8, rdi
    r8 = t300;

    // 0x14180d7f5: mov rcx, r8
    rcx = v8356;

    // 0x14180d7f8: shr rcx, 0x3c
    rcx = t301;

    // 0x14180d7fc: mov rax, r8
    rax = v8356;

    // 0x14180d7ff: shr rax, 0x20
    rax = t302;

    // 0x14180d803: shr rax, cl
    rax = t303;

    // 0x14180d806: imul rdx, rsi
    rdx = t304;

    // 0x14180d80a: xor rax, r8
    rax = t305;

    // 0x14180d80d: imul rax, rdi
    rax = t306;

    // 0x14180d811: xor rdx, rax
    rdx = t307;

    // 0x14180d81e: mov rdi, r9
    rdi = v8296;

    // 0x14180d821: xor rdi, rsi
    rdi = t308;

    // 0x14180d824: imul rdi, rsi
    rdi = t309;

    // 0x14180d828: mov rcx, rdi
    rcx = v8418;

    // 0x14180d82b: shr rcx, 0x3c
    rcx = t310;

    // 0x14180d82f: mov r8, rdi
    r8 = v8418;

    // 0x14180d832: shr r8, 0x20
    r8 = t311;

    // 0x14180d836: shr r8, cl
    r8 = t312;

    // 0x14180d843: xor rcx, rdx
    rcx = t313;

    // 0x14180d846: xor r8, rdi
    r8 = t314;

    // 0x14180d849: imul r8, rsi
    r8 = t315;

    // 0x14180d84d: xor r8, rax
    r8 = t316;

    // 0x14180d85a: xor rdx, r8
    rdx = t317;

    // 0x14180d85d: or rdx, rcx
    rdx = t318;

    // 0x14180d86a: mov rdi, r9
    rdi = v8296;

    // 0x14180d86d: xor rdi, rsi
    rdi = t319;

    // 0x14180d870: imul rdi, rsi
    rdi = t320;

    // 0x14180d874: mov rcx, rdi
    rcx = v8501;

    // 0x14180d877: shr rcx, 0x3c
    rcx = t321;

    // 0x14180d87b: mov r8, rdi
    r8 = v8501;

    // 0x14180d87e: shr r8, 0x20
    r8 = t322;

    // 0x14180d882: shr r8, cl
    r8 = t323;

    // 0x14180d885: xor r8, rdi
    r8 = t324;

    // 0x14180d888: imul r8, rsi
    r8 = t325;

    // 0x14180d88c: xor r8, rax
    r8 = t326;

    // 0x14180d899: xor rcx, r8
    rcx = t327;

    // 0x14180d89c: mov ebx, r12d
    rbx = t328;

    // 0x14180d89f: xor bl, 1
    rbx = t329;

    // 0x14180d8a5: mov ebx, r12d
    rbx = t330;

    // 0x14180d8a8: mov r8, qword ptr [rbp - 0x40]
    r8 = v6962;

    // 0x14180d8ac: and bl, r8b
    rbx = t331;

    // 0x14180d8b9: sub r11, r13
    r11 = t332;

    // 0x14180d8bc: movzx esi, bl
    rsi = t333;

    // 0x14180d8c3: imul r11, rsi
    r11 = t334;

    // 0x14180d8c9: or rcx, rdx
    rcx = t335;

    // 0x14180d8cc: sete sil
    rsi = t336;

    // 0x14180d8da: mov rdi, r9
    rdi = v8296;

    // 0x14180d8dd: xor rdi, rdx
    rdi = t337;

    // 0x14180d8e0: imul rdi, rdx
    rdi = t338;

    // 0x14180d8e4: mov rcx, rdi
    rcx = v8639;

    // 0x14180d8e7: shr rcx, 0x3c
    rcx = t339;

    // 0x14180d8eb: mov r9, rdi
    r9 = v8639;

    // 0x14180d8ee: shr r9, 0x20
    r9 = t340;

    // 0x14180d8f2: shr r9, cl
    r9 = t341;

    // 0x14180d8f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7250;

    // 0x14180d8f9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7554;

    // 0x14180d905: and r8d, esi
    r8 = t342;

    // 0x14180d908: mov r14, r8
    r14 = v8686;

    // 0x14180d90b: xor r9, rdi
    r9 = t343;

    // 0x14180d90e: imul r9, rdx
    r9 = t344;

    // 0x14180d912: xor r9, rax
    r9 = t345;

    // 0x14180d919: mov rax, r9
    rax = v8706;

    // 0x14180d91c: sub rax, r13
    rax = t346;

    // 0x14180d91f: sub rax, r11
    rax = t347;

    // 0x14180d92c: mov rbx, r10
    rbx = v8347;

    // 0x14180d92f: mov rsi, r10
    rsi = v8347;

    // 0x14180d932: xor rsi, rdx
    rsi = t348;

    // 0x14180d935: imul rsi, rdx
    rsi = t349;

    // 0x14180d939: mov rcx, rsi
    rcx = v8755;

    // 0x14180d93c: shr rcx, 0x3c
    rcx = t350;

    // 0x14180d940: mov rdi, rsi
    rdi = v8755;

    // 0x14180d943: shr rdi, 0x20
    rdi = t351;

    // 0x14180d947: shr rdi, cl
    rdi = t352;

    // 0x14180d954: add r10, rax
    r10 = t353;

    // 0x14180d957: xor rdi, rsi
    rdi = t354;

    // 0x14180d95a: imul rdi, rdx
    rdi = t355;

    // 0x14180d968: mov rsi, rbx
    rsi = v8744;

    // 0x14180d96b: xor rsi, rdx
    rsi = t356;

    // 0x14180d96e: imul rsi, rdx
    rsi = t357;

    // 0x14180d972: mov rcx, rsi
    rcx = v8816;

    // 0x14180d975: shr rcx, 0x3c
    rcx = t358;

    // 0x14180d979: mov rax, rsi
    rax = v8816;

    // 0x14180d97c: shr rax, 0x20
    rax = t359;

    // 0x14180d980: shr rax, cl
    rax = t360;

    // 0x14180d983: xor rax, rsi
    rax = t361;

    // 0x14180d986: imul rax, rdx
    rax = t362;

    // 0x14180d98a: xor rax, rdi
    rax = t363;

    // 0x14180d997: mov rsi, rbx
    rsi = v8744;

    // 0x14180d99a: xor rsi, rdx
    rsi = t364;

    // 0x14180d99d: imul rsi, rdx
    rsi = t365;

    // 0x14180d9a1: mov rcx, rsi
    rcx = v8874;

    // 0x14180d9a4: shr rcx, 0x3c
    rcx = t366;

    // 0x14180d9a8: mov r9, rsi
    r9 = v8874;

    // 0x14180d9ab: shr r9, 0x20
    r9 = t367;

    // 0x14180d9af: shr r9, cl
    r9 = t368;

    // 0x14180d9bc: xor rcx, rax
    rcx = t369;

    // 0x14180d9bf: xor r9, rsi
    r9 = t370;

    // 0x14180d9c2: imul r9, rdx
    r9 = t371;

    // 0x14180d9c6: xor r9, rdi
    r9 = t372;

    // 0x14180d9d3: xor rdx, r9
    rdx = t373;

    // 0x14180d9d6: or rdx, rcx
    rdx = t374;

    // 0x14180d9e3: mov rsi, rbx
    rsi = v8744;

    // 0x14180d9e6: xor rsi, rax
    rsi = t375;

    // 0x14180d9e9: imul rsi, rax
    rsi = t376;

    // 0x14180d9ed: mov rcx, rsi
    rcx = v8957;

    // 0x14180d9f0: shr rcx, 0x3c
    rcx = t377;

    // 0x14180d9f4: mov r9, rsi
    r9 = v8957;

    // 0x14180d9f7: shr r9, 0x20
    r9 = t378;

    // 0x14180d9fb: shr r9, cl
    r9 = t379;

    // 0x14180d9fe: xor r9, rsi
    r9 = t380;

    // 0x14180da01: imul r9, rax
    r9 = t381;

    // 0x14180da05: xor r9, rdi
    r9 = t382;

    // 0x14180da12: xor rcx, r9
    rcx = t383;

    // 0x14180da15: imul r10, r8
    r10 = t384;

    // 0x14180da1d: mov r8, qword ptr [rbp - 0x30]
    r8 = v7071;

    // 0x14180da21: mov r9d, r8d
    r9 = t385;

    // 0x14180da24: and r9b, r12b
    r9 = t386;

    // 0x14180da27: lea rax, [r11 + r10]
    rax = t387;

    // 0x14180da2b: add rax, r13
    rax = t388;

    // 0x14180da38: sub rsi, rax
    rsi = t389;

    // 0x14180da3b: movzx r9d, r9b
    r9 = t390;

    // 0x14180da43: imul rsi, r9
    rsi = t391;

    // 0x14180da4a: or rcx, rdx
    rcx = t392;

    // 0x14180da4d: sete r9b
    r9 = t393;

    // 0x14180da5b: xor rbx, rdx
    rbx = t394;

    // 0x14180da5e: imul rbx, rdx
    rbx = t395;

    // 0x14180da62: mov rcx, rbx
    rcx = v9104;

    // 0x14180da65: shr rcx, 0x3c
    rcx = t396;

    // 0x14180da69: mov r15, rbx
    r15 = v9104;

    // 0x14180da6c: shr r15, 0x20
    r15 = t397;

    // 0x14180da70: shr r15, cl
    r15 = t398;

    // 0x14180da73: and r9d, r8d
    r9 = t399;

    // 0x14180da76: xor r15, rbx
    r15 = t400;

    // 0x14180da79: imul r15, rdx
    r15 = t401;

    // 0x14180da7d: xor r15, rdi
    r15 = t402;

    // 0x14180da80: sub r15, r13
    r15 = t403;

    // 0x14180da83: sub r15, r11
    r15 = t404;

    // 0x14180da86: sub r15, r10
    r15 = t405;

    // 0x14180da89: sub r15, rsi
    r15 = t406;

    // 0x14180da96: add rdx, r15
    rdx = t407;

    // 0x14180da99: add rax, qword ptr [rbp - 0x68]
    rax = t408;

    // 0x14180da9d: add rax, rsi
    rax = t409;

    // 0x14180daaa: add rcx, rax
    rcx = t410;

    // 0x14180daad: imul rdx, r9
    rdx = t411;

    // 0x14180dab1: add rcx, rdx
    rcx = t412;

    // 0x14180dab8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7624;

    // 0x14180dabf: mov rdx, rcx
    rdx = v9250;

    // 0x14180dac2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7269;

    // 0x14180dac9: sub rdx, r8
    rdx = v9252;

    // 0x14180dacc: mov r15, r14
    r15 = v8693;

    // 0x14180dacf: or r15, qword ptr [rbp - 0x58]
    r15 = t413;

    // 0x14180dad3: mov rax, qword ptr [rbp - 0x10]
    rax = v8025;

    // 0x14180dad7: or rax, qword ptr [rbp - 0x20]
    rax = t414;

    // 0x14180dadf: mov rsi, r15
    rsi = v9266;

    // 0x14180dae2: or rsi, rax
    rsi = t415;

    // 0x14180dae5: imul rsi, rdx
    rsi = t416;

    // 0x14180dae9: mov rax, qword ptr [rbp - 0x60]
    rax = v7598;

    // 0x14180daed: mov rdi, rax
    rdi = v9306;

    // 0x14180daf0: sub rdi, r8
    rdi = v9308;

    // 0x14180daf3: add r8, rsi
    r8 = v9302;

    // 0x14180daf6: sub rdi, rsi
    rdi = t417;

    // 0x14180daf9: sub rdx, rsi
    rdx = t418;

    // 0x14180dafc: imul rdi, qword ptr [rbp - 0x18]
    rdi = t419;

    // 0x14180db01: add r8, rdi
    r8 = t420;

    // 0x14180db04: sub rdx, rdi
    rdx = t421;

    // 0x14180db0b: imul rdx, r9
    rdx = t422;

    // 0x14180db0f: add rdx, r8
    rdx = t423;

    // 0x14180db1c: xor rdi, qword ptr [rbp - 0x38]
    rdi = t424;

    // 0x14180db20: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7637;

    // 0x14180db27: mov rsi, r14
    rsi = v9394;

    // 0x14180db2a: sub rsi, rdi
    rsi = t425;

    // 0x14180db37: add r8, rsi
    r8 = t426;

    // 0x14180db44: add rsi, rdi
    rsi = t427;

    // 0x14180db47: mov dil, byte ptr [rbp - 2]
    rdi = t428;

    // 0x14180db4b: mov bl, byte ptr [rbp - 1]
    rbx = t429;

    // 0x14180db4e: or dil, bl
    rdi = t430;

    // 0x14180db51: movzx edi, dil
    rdi = t431;

    // 0x14180db55: and edi, 1
    rdi = t432;

    // 0x14180db58: or rdi, r9
    rdi = t433;

    // 0x14180db5b: imul r8, rdi
    r8 = t434;

    // 0x14180db5f: add rsi, r8
    rsi = t435;

    // 0x14180db62: mov r13, qword ptr [rbp - 0x80]
    r13 = v8142;

    // 0x14180db66: or r13, qword ptr [rbp - 0x88]
    r13 = t436;

    // 0x14180db6d: mov r8, rax
    r8 = v9306;

    // 0x14180db70: sub r8, r14
    r8 = t437;

    // 0x14180db73: imul r8, rdi
    r8 = t438;

    // 0x14180db77: add r8, r14
    r8 = t439;

    // 0x14180db7a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7665;

    // 0x14180db81: mov r11, qword ptr [rbp - 0x50]
    r11 = v7611;

    // 0x14180db85: sub r11, r12
    r11 = t440;

    // 0x14180db88: imul r11, rdi
    r11 = t441;

    // 0x14180db8c: add r11, r12
    r11 = t442;

    // 0x14180db8f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7650;

    // 0x14180db96: mov r9, rcx
    r9 = v9250;

    // 0x14180db99: sub r10, rcx
    r10 = t443;

    // 0x14180db9c: mov cl, byte ptr [rbp - 3]
    rcx = t444;

    // 0x14180db9f: mov eax, ebx
    rax = t445;

    // 0x14180dba1: or al, cl
    rax = t446;

    // 0x14180dba3: or r13, qword ptr [rbp - 0x90]
    r13 = t447;

    // 0x14180dbaa: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6902;

    // 0x14180dbae: mov r13, qword ptr [rbp - 0x30]
    r13 = v9231;

    // 0x14180dbcb: mov r11, rbx
    r11 = v9554;

    // 0x14180dbce: setne dl
    rdx = t448;

    // 0x14180dbd1: or dl, cl
    rdx = t449;

    // 0x14180dbd3: and dl, al
    rdx = t450;

    // 0x14180dbd5: movzx edx, dl
    rdx = t451;

    // 0x14180dbd8: or rdx, r15
    rdx = t452;

    // 0x14180dbdb: imul rdx, r10
    rdx = t453;

    // 0x14180dbdf: sub r14, r9
    r14 = t454;

    // 0x14180dbe2: lea rsi, [rdx + r9]
    rsi = t455;

    // 0x14180dbe6: sub r14, rdx
    r14 = t456;

    // 0x14180dbe9: sub r10, rdx
    r10 = t457;

    // 0x14180dbec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9062;

    // 0x14180dbf0: imul r14, rcx
    r14 = t458;

    // 0x14180dbf4: add rsi, r14
    rsi = t459;

    // 0x14180dbf7: sub r10, r14
    r10 = t460;

    // 0x14180dbfa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9134;

    // 0x14180dbfe: imul r10, rbx
    r10 = t461;

    // 0x14180dc02: add r10, rsi
    r10 = t462;

    // 0x14180dc0c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7598;

    // 0x14180dc10: mov rsi, r12
    rsi = v9499;

    // 0x14180dc13: sub rsi, rdx
    rsi = t463;

    // 0x14180dc16: imul rsi, rdi
    rsi = t464;

    // 0x14180dc1a: add rsi, rdx
    rsi = t465;

    // 0x14180dc2e: mov rax, qword ptr [rbp - 0x38]
    rax = v6900;

    // 0x14180dc32: xor rdx, rax
    rdx = t466;

    // 0x14180dc35: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7680;

    // 0x14180dc3c: sub rdx, rdi
    rdx = v9758;

    // 0x14180dc49: add rsi, rdx
    rsi = t467;

    // 0x14180dc4c: imul rsi, r15
    rsi = t468;

    // 0x14180dc50: add rsi, rdi
    rsi = v9785;

    // 0x14180dc64: xor rdx, rax
    rdx = t469;

    // 0x14180dc67: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7227;

    // 0x14180dc6e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7585;

    // 0x14180dc72: add rdi, r9
    rdi = t470;

    // 0x14180dc7f: add rsi, rdi
    rsi = t471;

    // 0x14180dc82: sub rdi, rdx
    rdi = t472;

    // 0x14180dc8f: add r8, rdi
    r8 = t473;

    // 0x14180dc92: imul r8, qword ptr [rbp - 0x58]
    r8 = t474;

    // 0x14180dc97: add rdi, qword ptr [rbp - 0x28]
    rdi = t475;

    // 0x14180dc9b: sub rdi, r8
    rdi = t476;

    // 0x14180dca8: add r10, rdi
    r10 = t477;

    // 0x14180dcab: imul r10, qword ptr [rbp - 0x40]
    r10 = t478;

    // 0x14180dcb0: add r8, rdx
    r8 = t479;

    // 0x14180dcbd: add rdx, r8
    rdx = t480;

    // 0x14180dcc0: add rdx, r10
    rdx = t481;

    // 0x14180dcd4: add rdx, qword ptr [rbp - 0xa8]
    rdx = t482;

    // 0x14180dcdb: imul rdx, qword ptr [rbp - 0x20]
    rdx = t483;

    // 0x14180dce0: add rsi, rdx
    rsi = t484;

    // 0x14180dcf4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9275;

    // 0x14180dcf8: imul rdx, rsi
    rdx = t485;

    // 0x14180dd0c: imul rax, rsi
    rax = t486;

    // 0x14180dd1a: add rsi, rax
    rsi = t487;

    // 0x14180dd1d: imul rsi, r15
    rsi = t488;

    // 0x14180dd21: mov rdi, rbx
    rdi = v9694;

    // 0x14180dd24: or rdi, rcx
    rdi = t489;

    // 0x14180dd27: sub rax, rsi
    rax = t490;

    // 0x14180dd2a: mov rcx, rax
    rcx = v10006;

    // 0x14180dd37: add rax, rcx
    rax = t491;

    // 0x14180dd3a: imul rax, rdi
    rax = t492;

    // 0x14180dd3e: add rdx, r9
    rdx = t493;

    // 0x14180dd41: add rdx, rsi
    rdx = t494;

    // 0x14180dd44: add rdx, rax
    rdx = t495;

    // 0x14180dd51: add rax, rdx
    rax = t496;

    // 0x14180dd54: add rax, r13
    rax = t497;

    // 0x14180dd57: mov r12, r11
    r12 = v9613;

    // 0x14180dd61: pop rbp
    rbp = v5972;

    // 0x1404640e2: mov rsp, r12
    rsp = v10072;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9491;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9515;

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
    rsi = v9377;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9460;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9700;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9735;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404640f2: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t512;
    *(uint8_t*)0x7fff001fee96 = t513;
    *(uint8_t*)0x7fff001fee95 = t514;
    *(uint8_t*)0x7fff001fee94 = t515;
    *(uint8_t*)0x7fff001fee93 = t516;
    *(uint8_t*)0x7fff001fee92 = t517;
    *(uint8_t*)0x7fff001fee91 = t518;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t519;
    *(uint8_t*)0x7fff001feece = t520;
    *(uint8_t*)0x7fff001feecd = t521;
    *(uint8_t*)0x7fff001feecc = t522;
    *(uint8_t*)0x7fff001feecb = t523;
    *(uint8_t*)0x7fff001feeca = t524;
    *(uint8_t*)0x7fff001feec9 = t525;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t540;
    *(uint8_t*)0x7fff001fef3e = t541;
    *(uint8_t*)0x7fff001fef3d = t542;
    *(uint8_t*)0x7fff001fef3c = t543;
    *(uint8_t*)0x7fff001fef3b = t544;
    *(uint8_t*)0x7fff001fef3a = t545;
    *(uint8_t*)0x7fff001fef39 = t546;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t561;
    *(uint8_t*)0x7fff001fef96 = t562;
    *(uint8_t*)0x7fff001fef95 = t563;
    *(uint8_t*)0x7fff001fef94 = t564;
    *(uint8_t*)0x7fff001fef93 = t565;
    *(uint8_t*)0x7fff001fef92 = t566;
    *(uint8_t*)0x7fff001fef91 = t567;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t568;
    *(uint8_t*)0x7fff001fef9e = t569;
    *(uint8_t*)0x7fff001fef9d = t570;
    *(uint8_t*)0x7fff001fef9c = t571;
    *(uint8_t*)0x7fff001fef9b = t572;
    *(uint8_t*)0x7fff001fef9a = t573;
    *(uint8_t*)0x7fff001fef99 = t574;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140424c72: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14143afb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14143afc7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14143afdc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14180d2ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14180d343: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6e293fd05f5463a;

    // 0x14180d34a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2869;

    // 0x14180d35a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x1178a2e6834f3bc6;

    // 0x14180d360: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x14180d36d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x1178a2e6834f3bc5;

    // 0x14180d38e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x93a37263c31b7e7d;

    // 0x14180d3a2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x93a37263c31b7e7e;

    // 0x14180d3b9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x14180d407: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3064;

    // 0x14180d438: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x14180d443: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3132;

    // 0x14180d45a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3155;

    // 0x14180d516: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3174;

    // 0x14180d54c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2976;

    // 0x14180d55c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3459;

    // 0x14180d56d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3490;

    // 0x14180d575: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t582;
    *(uint8_t*)0x7fff001fedd6 = t583;
    *(uint8_t*)0x7fff001fedd5 = t584;
    *(uint8_t*)0x7fff001fedd4 = t585;
    *(uint8_t*)0x7fff001fedd3 = t586;
    *(uint8_t*)0x7fff001fedd2 = t587;
    *(uint8_t*)0x7fff001fedd1 = t588;
    *(uint64_t*)0x7fff001fedd0 = v3503;

    // 0x14180d57d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t589;
    *(uint8_t*)0x7fff001fede6 = t590;
    *(uint8_t*)0x7fff001fede5 = t591;
    *(uint8_t*)0x7fff001fede4 = t592;
    *(uint8_t*)0x7fff001fede3 = t593;
    *(uint8_t*)0x7fff001fede2 = t594;
    *(uint8_t*)0x7fff001fede1 = t595;
    *(uint64_t*)0x7fff001fede0 = v3516;

    // 0x14180d588: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t596;
    *(uint8_t*)0x7fff001fed9e = t597;
    *(uint8_t*)0x7fff001fed9d = t598;
    *(uint8_t*)0x7fff001fed9c = t599;
    *(uint8_t*)0x7fff001fed9b = t600;
    *(uint8_t*)0x7fff001fed9a = t601;
    *(uint8_t*)0x7fff001fed99 = t602;
    *(uint64_t*)0x7fff001fed98 = v3529;

    // 0x14180d596: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v3542;

    // 0x14180d5a4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3555;

    // 0x14180d5b9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t610;
    *(uint8_t*)0x7fff001fed7e = t611;
    *(uint8_t*)0x7fff001fed7d = t612;
    *(uint8_t*)0x7fff001fed7c = t613;
    *(uint8_t*)0x7fff001fed7b = t614;
    *(uint8_t*)0x7fff001fed7a = t615;
    *(uint8_t*)0x7fff001fed79 = t616;
    *(uint64_t*)0x7fff001fed78 = v3570;

    // 0x14180d5ce: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3585;

    // 0x14180d602: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fedc7 = t596;
    *(uint8_t*)0x7fff001fedc6 = t597;
    *(uint8_t*)0x7fff001fedc5 = t598;
    *(uint8_t*)0x7fff001fedc4 = t599;
    *(uint8_t*)0x7fff001fedc3 = t600;
    *(uint8_t*)0x7fff001fedc2 = t601;
    *(uint8_t*)0x7fff001fedc1 = t602;
    *(uint64_t*)0x7fff001fedc0 = v3529;

    // 0x14180d60a: mov qword ptr [r9 + rcx], rsi
    *(uint64_t*)0x7fff001fedc0 = v3653;

    // 0x14180d624: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x419b3001fe902331;

    // 0x14180d6bf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t617;
    *(uint8_t*)0x7fff001feda6 = t618;
    *(uint8_t*)0x7fff001feda5 = t619;
    *(uint8_t*)0x7fff001feda4 = t620;
    *(uint8_t*)0x7fff001feda3 = t621;
    *(uint8_t*)0x7fff001feda2 = t622;
    *(uint8_t*)0x7fff001feda1 = t623;
    *(uint64_t*)0x7fff001feda0 = v3865;

    // 0x14180d6dd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t624;
    *(uint8_t*)0x7fff001fedae = t625;
    *(uint8_t*)0x7fff001fedad = t626;
    *(uint8_t*)0x7fff001fedac = t627;
    *(uint8_t*)0x7fff001fedab = t628;
    *(uint8_t*)0x7fff001fedaa = t629;
    *(uint8_t*)0x7fff001feda9 = t630;
    *(uint64_t*)0x7fff001feda8 = v3903;

    // 0x14180d6f0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3927;

    // 0x14180d74e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t631;
    *(uint8_t*)0x7fff001fedb6 = t632;
    *(uint8_t*)0x7fff001fedb5 = t633;
    *(uint8_t*)0x7fff001fedb4 = t634;
    *(uint8_t*)0x7fff001fedb3 = t635;
    *(uint8_t*)0x7fff001fedb2 = t636;
    *(uint8_t*)0x7fff001fedb1 = t637;
    *(uint64_t*)0x7fff001fedb0 = v4044;

    // 0x14180d758: movzx eax, bl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x14180d77d: and r10d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x14180d780: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t641;
    *(uint8_t*)0x7fff001fee16 = t642;
    *(uint8_t*)0x7fff001fee15 = t643;
    *(uint8_t*)0x7fff001fee14 = t644;
    *(uint8_t*)0x7fff001fee13 = t645;
    *(uint8_t*)0x7fff001fee12 = t646;
    *(uint8_t*)0x7fff001fee11 = t647;
    *(uint64_t*)0x7fff001fee10 = v4109;

    // 0x14180d78e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t648;
    *(uint8_t*)0x7fff001fed8e = t649;
    *(uint8_t*)0x7fff001fed8d = t650;
    *(uint8_t*)0x7fff001fed8c = t651;
    *(uint8_t*)0x7fff001fed8b = t652;
    *(uint8_t*)0x7fff001fed8a = t653;
    *(uint8_t*)0x7fff001fed89 = t654;
    *(uint64_t*)0x7fff001fed88 = v4138;

    // 0x14180d8bf: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4493;

    // 0x14180d901: mov qword ptr [rbx + r14], rcx
    *(uint64_t*)0x7fff001fedc0 = v4566;

    // 0x14180d915: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t659;
    *(uint8_t*)0x7fff001fee0a = t660;
    *(uint8_t*)0x7fff001fee09 = t661;
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x14180da19: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4583;

    // 0x14180da3f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4956;

    // 0x14180dab4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t662;
    *(uint8_t*)0x7fff001fee06 = t663;
    *(uint8_t*)0x7fff001fee05 = t664;
    *(uint8_t*)0x7fff001fee04 = t665;
    *(uint8_t*)0x7fff001fee03 = t666;
    *(uint8_t*)0x7fff001fee02 = t667;
    *(uint8_t*)0x7fff001fee01 = t668;
    *(uint64_t*)0x7fff001fee00 = v5124;

    // 0x14180dadb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t669;
    *(uint8_t*)0x7fff001fee26 = t670;
    *(uint8_t*)0x7fff001fee25 = t671;
    *(uint8_t*)0x7fff001fee24 = t672;
    *(uint8_t*)0x7fff001fee23 = t673;
    *(uint8_t*)0x7fff001fee22 = t674;
    *(uint8_t*)0x7fff001fee21 = t675;
    *(uint64_t*)0x7fff001fee20 = v5168;

    // 0x14180db07: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5027;

    // 0x14180db9f: mov eax, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x14180dbb2: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v5446;

    // 0x14180dbb5: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v5381;

    // 0x14180dbb9: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t691;
    *(uint8_t*)0x7fff001fee76 = t692;
    *(uint8_t*)0x7fff001fee75 = t693;
    *(uint8_t*)0x7fff001fee74 = t694;
    *(uint8_t*)0x7fff001fee73 = t695;
    *(uint8_t*)0x7fff001fee72 = t696;
    *(uint8_t*)0x7fff001fee71 = t697;
    *(uint64_t*)0x7fff001fee70 = v5405;

    // 0x14180dbbd: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t698;
    *(uint8_t*)0x7fff001feece = t699;
    *(uint8_t*)0x7fff001feecd = t700;
    *(uint8_t*)0x7fff001feecc = t701;
    *(uint8_t*)0x7fff001feecb = t702;
    *(uint8_t*)0x7fff001feeca = t703;
    *(uint8_t*)0x7fff001feec9 = t704;
    *(uint64_t*)0x7fff001feec8 = v5270;

    // 0x14180dbc4: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t705;
    *(uint8_t*)0x7fff001fef2e = t706;
    *(uint8_t*)0x7fff001fef2d = t707;
    *(uint8_t*)0x7fff001fef2c = t708;
    *(uint8_t*)0x7fff001fef2b = t709;
    *(uint8_t*)0x7fff001fef2a = t710;
    *(uint8_t*)0x7fff001fef29 = t711;
    *(uint64_t*)0x7fff001fef28 = v5350;

    // 0x14180dbd5: movzx edx, dl
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x14180dc05: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t714;
    *(uint8_t*)0x7fff001fef36 = t715;
    *(uint8_t*)0x7fff001fef35 = t716;
    *(uint8_t*)0x7fff001fef34 = t717;
    *(uint8_t*)0x7fff001fef33 = t718;
    *(uint8_t*)0x7fff001fef32 = t719;
    *(uint8_t*)0x7fff001fef31 = t720;
    *(uint64_t*)0x7fff001fef30 = v5590;

    // 0x14180dc1d: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v5625;

    // 0x14180dc53: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5679;

    // 0x14180dcc3: mov qword ptr [r11 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5799;

    // 0x14180dce3: mov qword ptr [r11 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v5832;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5976;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t735;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5634;
    *(uint8_t*)0x7fff001fefee = v5635;
    *(uint8_t*)0x7fff001fefed = v5636;
    *(uint8_t*)0x7fff001fefec = v5637;
    *(uint8_t*)0x7fff001fefeb = v5638;
    *(uint8_t*)0x7fff001fefea = v5639;
    *(uint8_t*)0x7fff001fefe9 = v5640;
    *(uint128_t*)0x7fff001fefe8 = v6062;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v6123;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t737;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v6214;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t738;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v6275;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t739;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5599;
    *(uint8_t*)0x7fff001fef6e = v5600;
    *(uint8_t*)0x7fff001fef6d = v5601;
    *(uint8_t*)0x7fff001fef6c = v5602;
    *(uint8_t*)0x7fff001fef6b = v5603;
    *(uint8_t*)0x7fff001fef6a = v5604;
    *(uint8_t*)0x7fff001fef69 = v5605;
    *(uint128_t*)0x7fff001fef68 = v6306;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5493;
    *(uint8_t*)0x7fff001fef66 = v5494;
    *(uint8_t*)0x7fff001fef65 = v5495;
    *(uint8_t*)0x7fff001fef64 = v5496;
    *(uint8_t*)0x7fff001fef63 = v5497;
    *(uint8_t*)0x7fff001fef62 = v5498;
    *(uint8_t*)0x7fff001fef61 = v5499;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6337;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t741;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5482;
    *(uint8_t*)0x7fff001fef06 = v5483;
    *(uint8_t*)0x7fff001fef05 = v5484;
    *(uint8_t*)0x7fff001fef04 = v5485;
    *(uint8_t*)0x7fff001fef03 = v5486;
    *(uint8_t*)0x7fff001fef02 = v5487;
    *(uint8_t*)0x7fff001fef01 = v5488;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6518;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t742;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6609;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5471;
    *(uint8_t*)0x7fff001feeae = v5472;
    *(uint8_t*)0x7fff001feead = v5473;
    *(uint8_t*)0x7fff001feeac = v5474;
    *(uint8_t*)0x7fff001feeab = v5475;
    *(uint8_t*)0x7fff001feeaa = v5476;
    *(uint8_t*)0x7fff001feea9 = v5477;
    *(uint128_t*)0x7fff001feea8 = v6670;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5460;
    *(uint8_t*)0x7fff001fee86 = v5461;
    *(uint8_t*)0x7fff001fee85 = v5462;
    *(uint8_t*)0x7fff001fee84 = v5463;
    *(uint8_t*)0x7fff001fee83 = v5464;
    *(uint8_t*)0x7fff001fee82 = v5465;
    *(uint8_t*)0x7fff001fee81 = v5466;
    *(uint8_t*)0x7fff001fee7f = v5449;
    *(uint8_t*)0x7fff001fee7e = v5450;
    *(uint8_t*)0x7fff001fee7d = v5451;
    *(uint8_t*)0x7fff001fee7c = v5452;
    *(uint8_t*)0x7fff001fee7b = v5453;
    *(uint8_t*)0x7fff001fee7a = v5454;
    *(uint8_t*)0x7fff001fee79 = v5455;
    *(uint128_t*)0x7fff001fee78 = v6761;

    // 0x1422d3c81: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t745;
    *(uint8_t*)0x7fff001fee7e = t746;
    *(uint8_t*)0x7fff001fee7d = t747;
    *(uint8_t*)0x7fff001fee7c = t748;
    *(uint8_t*)0x7fff001fee7b = t749;
    *(uint8_t*)0x7fff001fee7a = t750;
    *(uint8_t*)0x7fff001fee79 = t751;
    *(uint64_t*)0x7fff001fee78 = v6816;

    // 0x1422d3c92: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff01f = t752;
    *(uint8_t*)0x7fff001ff01e = t753;
    *(uint8_t*)0x7fff001ff01d = t754;
    *(uint8_t*)0x7fff001ff01c = t755;
    *(uint8_t*)0x7fff001ff01b = t756;
    *(uint8_t*)0x7fff001ff01a = t757;
    *(uint8_t*)0x7fff001ff019 = t758;
    *(uint64_t*)0x7fff001ff018 = v6837;

    // 0x14180d2ee: push rbp
    *(uint8_t*)0x7fff001fee67 = t759;
    *(uint8_t*)0x7fff001fee66 = t760;
    *(uint8_t*)0x7fff001fee65 = t761;
    *(uint8_t*)0x7fff001fee64 = t762;
    *(uint8_t*)0x7fff001fee63 = t763;
    *(uint8_t*)0x7fff001fee62 = t764;
    *(uint8_t*)0x7fff001fee61 = t765;
    *(uint64_t*)0x7fff001fee60 = v5972;

    // 0x14180d343: cmp r9, rax
    *(bytes<0>*)<sym> = t766;

    // 0x14180d34a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fee20 = v6962;

    // 0x14180d35a: cmp r9, rsi
    *(bytes<0>*)<sym> = t767;

    // 0x14180d360: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee40 = t768;

    // 0x14180d36d: cmp r9, rsi
    *(bytes<0>*)<sym> = t769;

    // 0x14180d373: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee5d = t770;
    *(uint8_t*)0x7fff001fee5d = t770;

    // 0x14180d379: movzx r12d, bl
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x14180d38e: cmp r9, rdx
    *(bytes<0>*)<sym> = t773;

    // 0x14180d391: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee5e = t774;
    *(uint8_t*)0x7fff001fee5e = t774;

    // 0x14180d3a2: cmp r9, rdx
    *(bytes<0>*)<sym> = t775;

    // 0x14180d3b9: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee2f = t776;
    *(uint8_t*)0x7fff001fee2e = t777;
    *(uint8_t*)0x7fff001fee2d = t778;
    *(uint8_t*)0x7fff001fee2c = t779;
    *(uint8_t*)0x7fff001fee2b = t780;
    *(uint8_t*)0x7fff001fee2a = t781;
    *(uint8_t*)0x7fff001fee29 = t782;
    *(uint64_t*)0x7fff001fee28 = v6900;

    // 0x14180d407: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t783;
    *(uint8_t*)0x7fff001fee56 = t784;
    *(uint8_t*)0x7fff001fee55 = t785;
    *(uint8_t*)0x7fff001fee54 = t786;
    *(uint8_t*)0x7fff001fee53 = t787;
    *(uint8_t*)0x7fff001fee52 = t788;
    *(uint8_t*)0x7fff001fee51 = t789;
    *(uint64_t*)0x7fff001fee50 = v7159;

    // 0x14180d438: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v6902;

    // 0x14180d443: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7227;

    // 0x14180d45a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t790;
    *(uint8_t*)0x7fff001fee4e = t791;
    *(uint8_t*)0x7fff001fee4d = t792;
    *(uint8_t*)0x7fff001fee4c = t793;
    *(uint8_t*)0x7fff001fee4b = t794;
    *(uint8_t*)0x7fff001fee4a = t795;
    *(uint8_t*)0x7fff001fee49 = t796;
    *(uint64_t*)0x7fff001fee48 = v7250;

    // 0x14180d516: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7269;

    // 0x14180d54c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee30 = v7071;

    // 0x14180d55c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee3f = t797;
    *(uint8_t*)0x7fff001fee3e = t798;
    *(uint8_t*)0x7fff001fee3d = t799;
    *(uint8_t*)0x7fff001fee3c = t800;
    *(uint8_t*)0x7fff001fee3b = t801;
    *(uint8_t*)0x7fff001fee3a = t802;
    *(uint8_t*)0x7fff001fee39 = t803;
    *(uint64_t*)0x7fff001fee38 = v7554;

    // 0x14180d56d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedff = t804;
    *(uint8_t*)0x7fff001fedfe = t805;
    *(uint8_t*)0x7fff001fedfd = t806;
    *(uint8_t*)0x7fff001fedfc = t807;
    *(uint8_t*)0x7fff001fedfb = t808;
    *(uint8_t*)0x7fff001fedfa = t809;
    *(uint8_t*)0x7fff001fedf9 = t810;
    *(uint64_t*)0x7fff001fedf8 = v7585;

    // 0x14180d575: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee07 = t811;
    *(uint8_t*)0x7fff001fee06 = t812;
    *(uint8_t*)0x7fff001fee05 = t813;
    *(uint8_t*)0x7fff001fee04 = t814;
    *(uint8_t*)0x7fff001fee03 = t815;
    *(uint8_t*)0x7fff001fee02 = t816;
    *(uint8_t*)0x7fff001fee01 = t817;
    *(uint64_t*)0x7fff001fee00 = v7598;

    // 0x14180d57d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee17 = t818;
    *(uint8_t*)0x7fff001fee16 = t819;
    *(uint8_t*)0x7fff001fee15 = t820;
    *(uint8_t*)0x7fff001fee14 = t821;
    *(uint8_t*)0x7fff001fee13 = t822;
    *(uint8_t*)0x7fff001fee12 = t823;
    *(uint8_t*)0x7fff001fee11 = t824;
    *(uint64_t*)0x7fff001fee10 = v7611;

    // 0x14180d588: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fedcf = t825;
    *(uint8_t*)0x7fff001fedce = t826;
    *(uint8_t*)0x7fff001fedcd = t827;
    *(uint8_t*)0x7fff001fedcc = t828;
    *(uint8_t*)0x7fff001fedcb = t829;
    *(uint8_t*)0x7fff001fedca = t830;
    *(uint8_t*)0x7fff001fedc9 = t831;
    *(uint64_t*)0x7fff001fedc8 = v7624;

    // 0x14180d596: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fedb7 = t832;
    *(uint8_t*)0x7fff001fedb6 = t833;
    *(uint8_t*)0x7fff001fedb5 = t834;
    *(uint8_t*)0x7fff001fedb4 = t835;
    *(uint8_t*)0x7fff001fedb3 = t836;
    *(uint8_t*)0x7fff001fedb2 = t837;
    *(uint8_t*)0x7fff001fedb1 = t838;
    *(uint64_t*)0x7fff001fedb0 = v7637;

    // 0x14180d5a4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001feda7 = t839;
    *(uint8_t*)0x7fff001feda6 = t840;
    *(uint8_t*)0x7fff001feda5 = t841;
    *(uint8_t*)0x7fff001feda4 = t842;
    *(uint8_t*)0x7fff001feda3 = t843;
    *(uint8_t*)0x7fff001feda2 = t844;
    *(uint8_t*)0x7fff001feda1 = t845;
    *(uint64_t*)0x7fff001feda0 = v7650;

    // 0x14180d5b9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedaf = t846;
    *(uint8_t*)0x7fff001fedae = t847;
    *(uint8_t*)0x7fff001fedad = t848;
    *(uint8_t*)0x7fff001fedac = t849;
    *(uint8_t*)0x7fff001fedab = t850;
    *(uint8_t*)0x7fff001fedaa = t851;
    *(uint8_t*)0x7fff001feda9 = t852;
    *(uint64_t*)0x7fff001feda8 = v7665;

    // 0x14180d5ce: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7680;

    // 0x14180d602: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fedf7 = t825;
    *(uint8_t*)0x7fff001fedf6 = t826;
    *(uint8_t*)0x7fff001fedf5 = t827;
    *(uint8_t*)0x7fff001fedf4 = t828;
    *(uint8_t*)0x7fff001fedf3 = t829;
    *(uint8_t*)0x7fff001fedf2 = t830;
    *(uint8_t*)0x7fff001fedf1 = t831;
    *(uint64_t*)0x7fff001fedf0 = v7624;

    // 0x14180d60a: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fedf7 = t853;
    *(uint8_t*)0x7fff001fedf6 = t854;
    *(uint8_t*)0x7fff001fedf5 = t855;
    *(uint8_t*)0x7fff001fedf4 = t856;
    *(uint8_t*)0x7fff001fedf3 = t857;
    *(uint8_t*)0x7fff001fedf2 = t858;
    *(uint8_t*)0x7fff001fedf1 = t859;
    *(uint64_t*)0x7fff001fedf0 = v7748;

    // 0x14180d624: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc8f751d650267725;

    // 0x14180d6bf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = t860;
    *(uint8_t*)0x7fff001fedd6 = t861;
    *(uint8_t*)0x7fff001fedd5 = t862;
    *(uint8_t*)0x7fff001fedd4 = t863;
    *(uint8_t*)0x7fff001fedd3 = t864;
    *(uint8_t*)0x7fff001fedd2 = t865;
    *(uint8_t*)0x7fff001fedd1 = t866;
    *(uint64_t*)0x7fff001fedd0 = v7960;

    // 0x14180d6dd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001feddf = t867;
    *(uint8_t*)0x7fff001fedde = t868;
    *(uint8_t*)0x7fff001feddd = t869;
    *(uint8_t*)0x7fff001feddc = t870;
    *(uint8_t*)0x7fff001feddb = t871;
    *(uint8_t*)0x7fff001fedda = t872;
    *(uint8_t*)0x7fff001fedd9 = t873;
    *(uint64_t*)0x7fff001fedd8 = v7998;

    // 0x14180d6e8: mov eax, r12d
    *(bytes<0>*)<sym> = t874;

    // 0x14180d6eb: mov ebx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t768;

    // 0x14180d6ee: and eax, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x14180d6f0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t876;
    *(uint8_t*)0x7fff001fee56 = t877;
    *(uint8_t*)0x7fff001fee55 = t878;
    *(uint8_t*)0x7fff001fee54 = t879;
    *(uint8_t*)0x7fff001fee53 = t880;
    *(uint8_t*)0x7fff001fee52 = t881;
    *(uint8_t*)0x7fff001fee51 = t882;
    *(uint64_t*)0x7fff001fee50 = v8025;

    // 0x14180d74e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = t883;
    *(uint8_t*)0x7fff001fede6 = t884;
    *(uint8_t*)0x7fff001fede5 = t885;
    *(uint8_t*)0x7fff001fede4 = t886;
    *(uint8_t*)0x7fff001fede3 = t887;
    *(uint8_t*)0x7fff001fede2 = t888;
    *(uint8_t*)0x7fff001fede1 = t889;
    *(uint64_t*)0x7fff001fede0 = v8142;

    // 0x14180d758: movzx eax, bl
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x14180d77d: and r10d, eax
    *(bytes<0>*)<sym> = t892;

    // 0x14180d780: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee47 = t893;
    *(uint8_t*)0x7fff001fee46 = t894;
    *(uint8_t*)0x7fff001fee45 = t895;
    *(uint8_t*)0x7fff001fee44 = t896;
    *(uint8_t*)0x7fff001fee43 = t897;
    *(uint8_t*)0x7fff001fee42 = t898;
    *(uint8_t*)0x7fff001fee41 = t899;
    *(uint64_t*)0x7fff001fee40 = v8207;

    // 0x14180d78e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fedbf = t900;
    *(uint8_t*)0x7fff001fedbe = t901;
    *(uint8_t*)0x7fff001fedbd = t902;
    *(uint8_t*)0x7fff001fedbc = t903;
    *(uint8_t*)0x7fff001fedbb = t904;
    *(uint8_t*)0x7fff001fedba = t905;
    *(uint8_t*)0x7fff001fedb9 = t906;
    *(uint64_t*)0x7fff001fedb8 = v8236;

    // 0x14180d89c: mov ebx, r12d
    *(bytes<0>*)<sym> = t874;

    // 0x14180d8a2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee5f = t907;
    *(uint8_t*)0x7fff001fee5f = t907;

    // 0x14180d8a5: mov ebx, r12d
    *(bytes<0>*)<sym> = t874;

    // 0x14180d8bc: movzx esi, bl
    *(bytes<0>*)<sym> = t908;
    *(bytes<0>*)<sym> = t909;

    // 0x14180d8bf: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee0f = t910;
    *(uint8_t*)0x7fff001fee0e = t911;
    *(uint8_t*)0x7fff001fee0d = t912;
    *(uint8_t*)0x7fff001fee0c = t913;
    *(uint8_t*)0x7fff001fee0b = t914;
    *(uint8_t*)0x7fff001fee0a = t915;
    *(uint8_t*)0x7fff001fee09 = t916;
    *(uint64_t*)0x7fff001fee08 = v8595;

    // 0x14180d901: mov qword ptr [rbx + r14], rcx
    *(uint8_t*)0x7fff001fedf7 = t917;
    *(uint8_t*)0x7fff001fedf6 = t918;
    *(uint8_t*)0x7fff001fedf5 = t919;
    *(uint8_t*)0x7fff001fedf4 = t920;
    *(uint8_t*)0x7fff001fedf3 = t921;
    *(uint8_t*)0x7fff001fedf2 = t922;
    *(uint8_t*)0x7fff001fedf1 = t923;
    *(uint64_t*)0x7fff001fedf0 = v8668;

    // 0x14180d905: and r8d, esi
    *(bytes<0>*)<sym> = t924;

    // 0x14180d915: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t925;
    *(uint8_t*)0x7fff001fee3e = t926;
    *(uint8_t*)0x7fff001fee3d = t927;
    *(uint8_t*)0x7fff001fee3c = t928;
    *(uint8_t*)0x7fff001fee3b = t929;
    *(uint8_t*)0x7fff001fee3a = t930;
    *(uint8_t*)0x7fff001fee39 = t931;
    *(uint64_t*)0x7fff001fee38 = v8706;

    // 0x14180da19: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fee27 = t932;
    *(uint8_t*)0x7fff001fee26 = t933;
    *(uint8_t*)0x7fff001fee25 = t934;
    *(uint8_t*)0x7fff001fee24 = t935;
    *(uint8_t*)0x7fff001fee23 = t936;
    *(uint8_t*)0x7fff001fee22 = t937;
    *(uint8_t*)0x7fff001fee21 = t938;
    *(uint64_t*)0x7fff001fee20 = v8686;

    // 0x14180da21: mov r9d, r8d
    *(bytes<0>*)<sym> = t939;

    // 0x14180da3b: movzx r9d, r9b
    *(bytes<0>*)<sym> = t940;
    *(bytes<0>*)<sym> = t941;

    // 0x14180da3f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee4f = t942;
    *(uint8_t*)0x7fff001fee4e = t943;
    *(uint8_t*)0x7fff001fee4d = t944;
    *(uint8_t*)0x7fff001fee4c = t945;
    *(uint8_t*)0x7fff001fee4b = t946;
    *(uint8_t*)0x7fff001fee4a = t947;
    *(uint8_t*)0x7fff001fee49 = t948;
    *(uint64_t*)0x7fff001fee48 = v9062;

    // 0x14180da73: and r9d, r8d
    *(bytes<0>*)<sym> = t949;

    // 0x14180dab4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = t950;
    *(uint8_t*)0x7fff001fee36 = t951;
    *(uint8_t*)0x7fff001fee35 = t952;
    *(uint8_t*)0x7fff001fee34 = t953;
    *(uint8_t*)0x7fff001fee33 = t954;
    *(uint8_t*)0x7fff001fee32 = t955;
    *(uint8_t*)0x7fff001fee31 = t956;
    *(uint64_t*)0x7fff001fee30 = v9231;

    // 0x14180dadb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t957;
    *(uint8_t*)0x7fff001fee56 = t958;
    *(uint8_t*)0x7fff001fee55 = t959;
    *(uint8_t*)0x7fff001fee54 = t960;
    *(uint8_t*)0x7fff001fee53 = t961;
    *(uint8_t*)0x7fff001fee52 = t962;
    *(uint8_t*)0x7fff001fee51 = t963;
    *(uint64_t*)0x7fff001fee50 = v9275;

    // 0x14180db07: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedef = t964;
    *(uint8_t*)0x7fff001fedee = t965;
    *(uint8_t*)0x7fff001feded = t966;
    *(uint8_t*)0x7fff001fedec = t967;
    *(uint8_t*)0x7fff001fedeb = t968;
    *(uint8_t*)0x7fff001fedea = t969;
    *(uint8_t*)0x7fff001fede9 = t970;
    *(uint64_t*)0x7fff001fede8 = v9134;

    // 0x14180db51: movzx edi, dil
    *(bytes<0>*)<sym> = t971;
    *(bytes<0>*)<sym> = t972;

    // 0x14180db55: and edi, 1
    *(bytes<0>*)<sym> = t973;

    // 0x14180db9f: mov eax, ebx
    *(bytes<0>*)<sym> = t974;

    // 0x14180dbb2: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee7f = t975;
    *(uint8_t*)0x7fff001fee7e = t976;
    *(uint8_t*)0x7fff001fee7d = t977;
    *(uint8_t*)0x7fff001fee7c = t978;
    *(uint8_t*)0x7fff001fee7b = t979;
    *(uint8_t*)0x7fff001fee7a = t980;
    *(uint8_t*)0x7fff001fee79 = t981;
    *(uint64_t*)0x7fff001fee78 = v9556;

    // 0x14180dbb5: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee87 = t982;
    *(uint8_t*)0x7fff001fee86 = t983;
    *(uint8_t*)0x7fff001fee85 = t984;
    *(uint8_t*)0x7fff001fee84 = t985;
    *(uint8_t*)0x7fff001fee83 = t986;
    *(uint8_t*)0x7fff001fee82 = t987;
    *(uint8_t*)0x7fff001fee81 = t988;
    *(uint64_t*)0x7fff001fee80 = v9491;

    // 0x14180dbb9: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001feeaf = t989;
    *(uint8_t*)0x7fff001feeae = t990;
    *(uint8_t*)0x7fff001feead = t991;
    *(uint8_t*)0x7fff001feeac = t992;
    *(uint8_t*)0x7fff001feeab = t993;
    *(uint8_t*)0x7fff001feeaa = t994;
    *(uint8_t*)0x7fff001feea9 = t995;
    *(uint64_t*)0x7fff001feea8 = v9515;

    // 0x14180dbbd: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001fef07 = t996;
    *(uint8_t*)0x7fff001fef06 = t997;
    *(uint8_t*)0x7fff001fef05 = t998;
    *(uint8_t*)0x7fff001fef04 = t999;
    *(uint8_t*)0x7fff001fef03 = t1000;
    *(uint8_t*)0x7fff001fef02 = t1001;
    *(uint8_t*)0x7fff001fef01 = t1002;
    *(uint64_t*)0x7fff001fef00 = v9377;

    // 0x14180dbc4: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef67 = t1003;
    *(uint8_t*)0x7fff001fef66 = t1004;
    *(uint8_t*)0x7fff001fef65 = t1005;
    *(uint8_t*)0x7fff001fef64 = t1006;
    *(uint8_t*)0x7fff001fef63 = t1007;
    *(uint8_t*)0x7fff001fef62 = t1008;
    *(uint8_t*)0x7fff001fef61 = t1009;
    *(uint64_t*)0x7fff001fef60 = v9460;

    // 0x14180dbd5: movzx edx, dl
    *(bytes<0>*)<sym> = t1010;
    *(bytes<0>*)<sym> = t1011;

    // 0x14180dc05: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef6f = t1012;
    *(uint8_t*)0x7fff001fef6e = t1013;
    *(uint8_t*)0x7fff001fef6d = t1014;
    *(uint8_t*)0x7fff001fef6c = t1015;
    *(uint8_t*)0x7fff001fef6b = t1016;
    *(uint8_t*)0x7fff001fef6a = t1017;
    *(uint8_t*)0x7fff001fef69 = t1018;
    *(uint64_t*)0x7fff001fef68 = v9700;

    // 0x14180dc1d: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefef = t1019;
    *(uint8_t*)0x7fff001fefee = t1020;
    *(uint8_t*)0x7fff001fefed = t1021;
    *(uint8_t*)0x7fff001fefec = t1022;
    *(uint8_t*)0x7fff001fefeb = t1023;
    *(uint8_t*)0x7fff001fefea = t1024;
    *(uint8_t*)0x7fff001fefe9 = t1025;
    *(uint64_t*)0x7fff001fefe8 = v9735;

    // 0x14180dc53: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001ff017 = t1026;
    *(uint8_t*)0x7fff001ff016 = t1027;
    *(uint8_t*)0x7fff001ff015 = t1028;
    *(uint8_t*)0x7fff001ff014 = t1029;
    *(uint8_t*)0x7fff001ff013 = t1030;
    *(uint8_t*)0x7fff001ff012 = t1031;
    *(uint8_t*)0x7fff001ff011 = t1032;
    *(uint64_t*)0x7fff001ff010 = v9789;

    // 0x14180dcc3: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff01f = t1033;
    *(uint8_t*)0x7fff001ff01e = t1034;
    *(uint8_t*)0x7fff001ff01d = t1035;
    *(uint8_t*)0x7fff001ff01c = t1036;
    *(uint8_t*)0x7fff001ff01b = t1037;
    *(uint8_t*)0x7fff001ff01a = t1038;
    *(uint8_t*)0x7fff001ff019 = t1039;
    *(uint64_t*)0x7fff001ff018 = v9909;

    // 0x14180dce3: mov qword ptr [r11 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff027 = t1040;
    *(uint8_t*)0x7fff001ff026 = t1041;
    *(uint8_t*)0x7fff001ff025 = t1042;
    *(uint8_t*)0x7fff001ff024 = t1043;
    *(uint8_t*)0x7fff001ff023 = t1044;
    *(uint8_t*)0x7fff001ff022 = t1045;
    *(uint8_t*)0x7fff001ff021 = t1046;
    *(uint64_t*)0x7fff001ff020 = v9942;

    // 0x1404640e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x46;
    *(uint8_t*)0x7fff001fee71 = 0x40;
    *(uint64_t*)0x7fff001fee70 = 0x1404640ea;
```
