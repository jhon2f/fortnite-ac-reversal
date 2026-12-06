# Devirtualized pseudocode — chain driver_1403ed066

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ed066` |
| seed | `0xf65097f7875b1545` |
| insns_emulated | `4000` |
| expected_insns | `6257` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1423f5a14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3664 |
| raw mem_writes | 2591 |
| stmts after lifting | 6255 |
| constant-only writes before fold | 4071 |
| constant-only writes after fold  | 4071 |
| byte-stores coalesced | 278 |
| stmts killed by DCE | 3066 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x10
   rdx = 0xfffff00000000
   r12 = 0xfffffffffffff
   r13 = 0xffffeffffffff
   rsp = 0x7fff001feb60
   rip = 0x1423f5a17
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v3769 ^ v3767)
    t3 = (v3771 * v3767)
    t4 = (v3782 >> 0x3c)
    t5 = (v3791 >> 0x20)
    t6 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
    t7 = (v3800 ^ v3778)
    t8 = (v3807 * v3767)
    t9 = (v3820 ^ v3818)
   t10 = (v3822 * v3818)
   t11 = (v3833 >> 0x3c)
   t12 = (v3853 >> 0x20)
   t13 = (v3855 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t14 = (v3862 ^ v3829)
   t15 = (v3869 * v3818)
   t16 = (v3876 ^ v3814)
   t17 = concat(0xe35fb19c74cca7, ((v3944 == 1) ? 0x1 : 0x0))
   t18 = (v3965 ^ v3952)
   t19 = (v3967 * v3952)
   t20 = (v3978 >> 0x3c)
   t21 = (v3987 >> 0x20)
   t22 = (v3989 >> (zext<64>(extract<7:0>(v3980)) & 0x3f))
   t23 = (v3996 ^ v3974)
   t24 = (v4003 * v3952)
   t25 = (v4010 ^ v3934)
   t26 = concat(0x4c26fb102c7255, ((v4040 == 1) ? 0x1 : 0x0))
   t27 = (v4050 ^ v4048)
   t28 = (v4052 * v4048)
   t29 = (v4063 >> 0x3c)
   t30 = (v4072 >> 0x20)
   t31 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t32 = (v4081 ^ v4059)
   t33 = (v4088 * v4048)
   t34 = (v4095 ^ v3934)
   t35 = concat(extract<63:8>(v3765), ((v4114 == 1) ? 0x1 : 0x0))
   t36 = concat(0x4c26fb102c7255, (((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x4c26fb102c7255, ((((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4114 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4213)
   t39 = concat(extract<63:8>(v3765), (((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3765), ((((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4040 == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v4404)
   t42 = zext<?>(v4409)
   t43 = (v5537 ^ v5535)
   t44 = (v5539 * v5535)
   t45 = (v5550 >> 0x3c)
   t46 = (v5559 >> 0x20)
   t47 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t48 = (v5568 ^ v5546)
   t49 = (v5575 * v5535)
   t50 = (v5582 ^ v3934)
   t51 = (v5638 + v5630)
   t52 = (v5726 * v5724)
   t53 = (v5728 & 0xffffffffffffff00)
   t54 = (v5732 | v5722)
   t55 = (v5746 * v5739)
   t56 = (v5752 * v5739)
   t57 = (v5748 - v5724)
   t58 = (v5754 - v5781)
   t59 = -(v5724)
   t60 = (v5830 + v5848)
   t61 = (v5864 * v5724)
   t62 = (v6489 * v6491)
   t63 = (v6512 * v6510)
   t64 = (v6514 + v6493)
   t65 = (v6506 * v6487)
   t66 = (v6530 * v6491)
   t67 = (v6532 * v6510)
   t68 = (v6534 + v6542)
   t69 = (v6544 + v6526)
   t70 = (v6538 + v6526)
   t71 = -(v7136)
   t72 = (v7871 + v5586)
   t73 = zext<?>(v8363)
   t74 = zext<?>(v8366)
   t75 = zext<?>(v8374)
   t76 = zext<?>(v8377)
   t77 = (v8385 >> 0x1f)
   t78 = zext<?>(v8394)
   t79 = zext<?>(v8397)
   t80 = zext<?>(v8413)
   t81 = (v8414 << 0x1f)
   t82 = (v8378 | v8424)
   t83 = zext<?>(v8438)
   t84 = (v8446 >> 0x3e)
   t85 = concat(extract<63:8>(v8448), (extract<7:0>(v8448) + zext<?>(v8457)))
   t86 = zext<?>(v8472)
   t87 = (v8473 << 0x3e)
   t88 = (v8431 & v8482)
   t89 = (v8484 - v8491)
   t90 = (v8493 + v8475)
   t91 = (v8511 ^ v8509)
   t92 = (v8513 * v8509)
   t93 = (v8524 >> 0x3c)
   t94 = (v8533 >> 0x20)
   t95 = (v8535 >> (zext<64>(extract<7:0>(v8526)) & 0x3f))
   t96 = (v8542 ^ v8520)
   t97 = (v8571 ^ v8556)
   t98 = (v8573 * v8556)
   t99 = (v8584 >> 0x3c)
  t100 = (v8593 >> 0x20)
  t101 = (v8595 >> (zext<64>(extract<7:0>(v8586)) & 0x3f))
  t102 = (v8549 * v8509)
  t103 = (v8602 ^ v8580)
  t104 = (v8613 * v8556)
  t105 = (v8620 ^ v8609)
  t106 = (v8633 ^ v8631)
  t107 = (v8635 * v8631)
  t108 = (v8646 >> 0x3c)
  t109 = (v8655 >> 0x20)
  t110 = (v8657 >> (zext<64>(extract<7:0>(v8648)) & 0x3f))
  t111 = (v8671 ^ v8624)
  t112 = (v8664 ^ v8642)
  t113 = (v8680 * v8631)
  t114 = (v8687 ^ v8609)
  t115 = (v8698 ^ v8691)
  t116 = (v8700 | v8673)
  t117 = (v8155 ^ v8714)
  t118 = (v8716 * v8714)
  t119 = (v8727 >> 0x3c)
  t120 = (v8736 >> 0x20)
  t121 = (v8738 >> (zext<64>(extract<7:0>(v8729)) & 0x3f))
  t122 = (v8745 ^ v8723)
  t123 = (v8752 * v8714)
  t124 = (v8759 ^ v8609)
  t125 = (v8770 ^ v8763)
  t126 = (v8772 | v8707)
  t127 = concat(extract<63:8>(v8723), ((v8784 == 0) ? 0x1 : 0x0))
  t128 = zext<?>(v8801)
  t129 = (v8806 ^ v8804)
  t130 = (v8808 * v8804)
  t131 = (v8819 >> 0x3c)
  t132 = (v8828 >> 0x20)
  t133 = (v8830 >> (zext<64>(extract<7:0>(v8821)) & 0x3f))
  t134 = (v8837 ^ v8815)
  t135 = (v8844 * v8804)
  t136 = (v8857 ^ v8855)
  t137 = (v8859 * v8855)
  t138 = (v8870 >> 0x3c)
  t139 = (v8879 >> 0x20)
  t140 = (v8881 >> (zext<64>(extract<7:0>(v8872)) & 0x3f))
  t141 = (v8888 ^ v8866)
  t142 = (v8895 * v8855)
  t143 = (v8851 ^ v8902)
  t144 = (v8913 ^ v8906)
  t145 = (v8924 ^ v8922)
  t146 = (v8926 * v8922)
  t147 = (v8937 >> 0x3c)
  t148 = (v8946 >> 0x20)
  t149 = (v8948 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
  t150 = (v8955 ^ v8933)
  t151 = (v8962 * v8922)
  t152 = (v8969 ^ v8902)
  t153 = (v8980 ^ v8973)
  t154 = (v8802 ^ v8989)
  t155 = (v8991 * v8989)
  t156 = (v9002 >> 0x3c)
  t157 = (v9011 >> 0x20)
  t158 = (v9013 >> (zext<64>(extract<7:0>(v9004)) & 0x3f))
  t159 = (v8982 | v8915)
  t160 = (v9020 ^ v8998)
  t161 = (v9034 * v8989)
  t162 = (v9041 ^ v8902)
  t163 = (v9052 ^ v9045)
  t164 = (v9054 | v9027)
  t165 = concat(extract<63:8>(v9061), ((v9066 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v9070)
  t167 = concat(extract<63:8>(v9061), (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v9080), (extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0))))
  t169 = concat(extract<63:8>(v9061), (((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v9061), ((((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0) - zext<?>(v9106)))
  t171 = concat(extract<63:8>(v9061), (((((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0) - zext<?>(v9106)) << 0x5))
  t172 = zext<?>(v9131)
  t173 = concat(extract<63:8>(v9132), ((extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0))) & 0x1f))
  t174 = concat(extract<63:8>(v9132), (((extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0))) & 0x1f) | (((((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0) - zext<?>(v9106)) << 0x5)))
  t175 = zext<?>(v9149)
  t176 = (v9154 ^ v9152)
  t177 = (v9158 * v9152)
  t178 = (v9169 >> 0x3c)
  t179 = (v9178 >> 0x20)
  t180 = (v9180 >> (zext<64>(extract<7:0>(v9171)) & 0x3f))
  t181 = (v9196 ^ v9194)
  t182 = (v9198 * v9194)
  t183 = (v9209 >> 0x3c)
  t184 = (v9218 >> 0x20)
  t185 = (v9220 >> (zext<64>(extract<7:0>(v9211)) & 0x3f))
  t186 = (v9187 ^ v9165)
  t187 = (v9234 * v9152)
  t188 = (v9227 ^ v9205)
  t189 = (v9245 * v9194)
  t190 = (v9252 ^ v9241)
  t191 = concat(extract<63:8>(v9205), ((v9271 == 1) ? 0x1 : 0x0))
  t192 = (v9292 ^ v9279)
  t193 = (v9294 * v9279)
  t194 = (v9305 >> 0x3c)
  t195 = (v9314 >> 0x20)
  t196 = (v9316 >> (zext<64>(extract<7:0>(v9307)) & 0x3f))
  t197 = (v9323 ^ v9301)
  t198 = (v9330 * v9279)
  t199 = (v9337 ^ v9241)
  t200 = concat(0x0, ((v9374 == 1) ? 0x1 : 0x0))
  t201 = (v9393 ^ v9391)
  t202 = (v9395 * v9391)
  t203 = (v9406 >> 0x3c)
  t204 = (v9415 >> 0x20)
  t205 = (v9417 >> (zext<64>(extract<7:0>(v9408)) & 0x3f))
  t206 = (v9424 ^ v9402)
  t207 = (v9431 * v9391)
  t208 = zext<?>(v9442)
  t209 = concat(extract<63:8>(v9443), (((v9374 == 1) ? 0x1 : 0x0) & ((v9271 == 1) ? 0x1 : 0x0)))
  t210 = (v9438 ^ v9241)
  t211 = concat(0x0, ((v9467 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9702)
  t213 = zext<?>(v9705)
  t214 = (v8501 * v9706)
  t215 = (v9693 - v9724)
  t216 = (v9736 + v9728)
  t217 = (v9724 + v9683)
  t218 = (v9810 & v9797)
  t219 = (0x152 + v9575)
  t220 = (v9830 & v9797)
  t221 = (v9575 >> 0x25)
  t222 = zext<?>(v9865)
  t223 = (v9866 << 0x25)
  t224 = (v9874 | v9832)
  t225 = (v9683 - v9881)
  t226 = (v9881 - v9657)
  t227 = (v14229 + v9911)
  t228 = (0x14e + v14260)
  t229 = (v14262 & v13236)
  t230 = zext<?>(v14285)
  t231 = zext<?>(v14288)
  t232 = (v14289 << 0x25)
  t233 = (v14297 | v14266)
  t234 = (v14313 - v14304)
  t235 = (v14304 - v14323)
  t236 = (v14333 + v14325)
  t237 = (0x14c + v14260)
  t238 = (v14360 & v14264)
  t239 = zext<?>(v14379)
  t240 = (v14380 << 0x25)
  t241 = (v14388 | v14362)
  t242 = (v14311 - v14395)
  t243 = (v14395 - v14323)
  t244 = (v14462 + v14418)
  t245 = (v14857 ^ v14855)
  t246 = (v14859 * v14855)
  t247 = (v14870 >> 0x3c)
  t248 = (v14879 >> 0x20)
  t249 = (v14881 >> (zext<64>(extract<7:0>(v14872)) & 0x3f))
  t250 = (v14888 ^ v14866)
  t251 = (v14895 * v14855)
  t252 = (v14902 ^ v9241)
  t253 = (v14938 + v14930)
  t254 = zext<?>(v14949)
  t255 = (v14950 << 0x20)
  t256 = (v14952 + v9762)
  t257 = zext<?>(v14968)
  t258 = (v14969 << 0x25)
  t259 = (v14959 & v14978)
  t260 = (v14980 | v14971)
  t261 = (v14987 & v14994)
  t262 = (v15005 ^ v15003)
  t263 = (v15007 * v15003)
  t264 = (v15018 >> 0x3c)
  t265 = (v15027 >> 0x20)
  t266 = (v15029 >> (zext<64>(extract<7:0>(v15020)) & 0x3f))
  t267 = (v15036 ^ v15014)
  t268 = (v15052 ^ v15050)
  t269 = (v15054 * v15050)
  t270 = (v15065 >> 0x3c)
  t271 = (v15074 >> 0x20)
  t272 = (v15076 >> (zext<64>(extract<7:0>(v15067)) & 0x3f))
  t273 = (v15043 * v15003)
  t274 = (v15083 ^ v15061)
  t275 = (v15094 * v15050)
  t276 = (v14940 * v9706)
  t277 = (v15090 ^ v15101)
  t278 = (v15116 ^ v15109)
  t279 = concat(0x0, ((v15123 == 1) ? 0x1 : 0x0))
  t280 = (v15144 ^ v15142)
  t281 = (v15146 * v15142)
  t282 = (v15157 >> 0x3c)
  t283 = (v15166 >> 0x20)
  t284 = (v15168 >> (zext<64>(extract<7:0>(v15159)) & 0x3f))
  t285 = (v15175 ^ v15153)
  t286 = (v15182 * v15142)
  t287 = (v15189 ^ v15101)
  t288 = (v15200 ^ v15193)
  t289 = concat(0x0, ((v15214 == 1) ? 0x1 : 0x0))
  t290 = (v15244 ^ v15242)
  t291 = (v15246 * v15242)
  t292 = (v15257 >> 0x3c)
  t293 = (v15266 >> 0x20)
  t294 = (v15268 >> (zext<64>(extract<7:0>(v15259)) & 0x3f))
  t295 = (v15275 ^ v15253)
  t296 = (v15282 * v15242)
  t297 = zext<?>(v15293)
  t298 = concat(extract<63:8>(v15294), (((v15214 == 1) ? 0x1 : 0x0) & ((v15123 == 1) ? 0x1 : 0x0)))
  t299 = (v15289 ^ v15101)
  t300 = (v15310 ^ v15303)
  t301 = concat(0x0, ((v15324 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v15365)
  t303 = (v14996 ^ v15375)
  t304 = (v15377 * v15375)
  t305 = (v15388 >> 0x3c)
  t306 = (v15397 >> 0x20)
  t307 = (v15399 >> (zext<64>(extract<7:0>(v15390)) & 0x3f))
  t308 = (v15406 ^ v15384)
  t309 = (v15424 * v15375)
  t310 = (v15431 ^ v15101)
  t311 = zext<?>(v15680)
  t312 = zext<?>(v15683)
  t313 = (v15442 - v15455)
  t314 = (v15702 + v15710)
  t315 = (v15712 * v15684)
  t316 = (v15720 + v15455)
  t317 = (v15554 - v15724)
  t318 = (v15780 + v15745)
  t319 = (v15807 + v15788)
  t320 = (v16939 + v16889)
  t321 = (v17321 - v17313)
  t322 = (v17331 + v17323)
  t323 = -(v17313)
  t324 = (v17381 + v17373)
  t325 = (v17391 + v9471)
  t326 = zext<?>(v17825)
  t327 = concat(extract<63:8>(v17826), (((v15324 == 1) ? 0x1 : 0x0) & ((v15123 == 1) ? 0x1 : 0x0)))
  t328 = zext<?>(v17836)
  t329 = zext<?>(v17841)
  t330 = zext<?>(v17887)
  t331 = concat(extract<63:8>(v17888), (((v9467 == 1) ? 0x1 : 0x0) & ((v9271 == 1) ? 0x1 : 0x0)))
  t332 = zext<?>(v17898)
  t333 = zext<?>(v17903)
  t334 = (v17904 | v17874)
  t335 = (v17911 | v17842)
  t336 = (v19975 * v19977)
  t337 = (v19985 | v19983)
  t338 = (v19987 | v15684)
  t339 = (v19994 * v19977)
  t340 = (v20007 * v20005)
  t341 = (v20011 + v19979)
  t342 = (v20009 * v19973)
  t343 = (v20027 * v19977)
  t344 = (v19977 * v20005)
  t345 = (v20029 + v20023)
  t346 = (v20033 + v20023)
  t347 = (v20143 | v15118)
  t348 = (v20145 | v15209)
  t349 = concat(0x0, ((v20182 == 0) ? 0x1 : 0x0))
  t350 = zext<?>(v20186)
  t351 = (v20215 * v20208)
  t352 = (v20221 + v20217)
  t353 = (v20246 * v20208)
  t354 = (v20252 + v20248)
  t355 = (v20254 * v9562)
  t356 = zext<?>(v20290)
  t357 = zext<?>(v20303)
  t358 = zext<?>(v20308)
  t359 = zext<?>(v20316)
  t360 = zext<?>(v20324)
  t361 = (v20332 >> 0x1f)
  t362 = zext<?>(v20341)
  t363 = zext<?>(v20344)
  t364 = zext<?>(v20363)
  t365 = zext<?>(v20417)
  t366 = zext<?>(v20441)
  t367 = (v20433 << 0x1f)
  t368 = (v20325 | v20449)
  t369 = (v20463 >> 0x3e)
  t370 = concat(extract<63:8>(v20345), 0x0)
  t371 = concat(0x0, extract<7:0>(v20465))
  t372 = (v20456 & v20580)
  t373 = zext<?>(v20634)
  t374 = (v20635 << 0x3e)
  t375 = (v20582 | v20637)
  t376 = (v20651 * v20644)
  t377 = (v20657 * v20644)
  t378 = (v20663 * v20644)
  t379 = (v20693 * v9706)
  t380 = (v20679 + v20701)
  t381 = -(v20701)
  t382 = (v20721 + v20281)
  t383 = (v20723 + v20713)
  t384 = (v20713 * v15684)
  t385 = (v20705 + v20739)
  t386 = (v20731 - v20739)
  t387 = concat(extract<63:8>(v20345), 0x1)
  t388 = concat(extract<63:8>(v20345), 0xff)
  t389 = extract<63:56>(v2048)
  t390 = extract<55:48>(v2048)
  t391 = extract<47:40>(v2048)
  t392 = extract<39:32>(v2048)
  t393 = extract<31:24>(v2048)
  t394 = extract<23:16>(v2048)
  t395 = extract<15:8>(v2048)
  t396 = extract<63:56>(v2050)
  t397 = extract<55:48>(v2050)
  t398 = extract<47:40>(v2050)
  t399 = extract<39:32>(v2050)
  t400 = extract<31:24>(v2050)
  t401 = extract<23:16>(v2050)
  t402 = extract<15:8>(v2050)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2058)
  t411 = extract<55:48>(v2058)
  t412 = extract<47:40>(v2058)
  t413 = extract<39:32>(v2058)
  t414 = extract<31:24>(v2058)
  t415 = extract<23:16>(v2058)
  t416 = extract<15:8>(v2058)
  t417 = extract<63:56>(v2056)
  t418 = extract<55:48>(v2056)
  t419 = extract<47:40>(v2056)
  t420 = extract<39:32>(v2056)
  t421 = extract<31:24>(v2056)
  t422 = extract<23:16>(v2056)
  t423 = extract<15:8>(v2056)
  t424 = extract<63:56>(v2051)
  t425 = extract<55:48>(v2051)
  t426 = extract<47:40>(v2051)
  t427 = extract<39:32>(v2051)
  t428 = extract<31:24>(v2051)
  t429 = extract<23:16>(v2051)
  t430 = extract<15:8>(v2051)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2055)
  t439 = extract<55:48>(v2055)
  t440 = extract<47:40>(v2055)
  t441 = extract<39:32>(v2055)
  t442 = extract<31:24>(v2055)
  t443 = extract<23:16>(v2055)
  t444 = extract<15:8>(v2055)
  t445 = extract<63:56>(v2057)
  t446 = extract<55:48>(v2057)
  t447 = extract<47:40>(v2057)
  t448 = extract<39:32>(v2057)
  t449 = extract<31:24>(v2057)
  t450 = extract<23:16>(v2057)
  t451 = extract<15:8>(v2057)
  t452 = extract<63:56>(v2403)
  t453 = extract<55:48>(v2403)
  t454 = extract<47:40>(v2403)
  t455 = extract<39:32>(v2403)
  t456 = extract<31:24>(v2403)
  t457 = extract<23:16>(v2403)
  t458 = extract<15:8>(v2403)
  t459 = extract<63:56>(v2059)
  t460 = extract<55:48>(v2059)
  t461 = extract<47:40>(v2059)
  t462 = extract<39:32>(v2059)
  t463 = extract<31:24>(v2059)
  t464 = extract<23:16>(v2059)
  t465 = extract<15:8>(v2059)
  t466 = extract<63:56>(v2049)
  t467 = extract<55:48>(v2049)
  t468 = extract<47:40>(v2049)
  t469 = extract<39:32>(v2049)
  t470 = extract<31:24>(v2049)
  t471 = extract<23:16>(v2049)
  t472 = extract<15:8>(v2049)
  t473 = (v3927 - v3936)
  t474 = extract<63:56>(v3765)
  t475 = extract<55:48>(v3765)
  t476 = extract<47:40>(v3765)
  t477 = extract<39:32>(v3765)
  t478 = extract<31:24>(v3765)
  t479 = extract<23:16>(v3765)
  t480 = extract<15:8>(v3765)
  t481 = extract<63:56>(v3934)
  t482 = extract<55:48>(v3934)
  t483 = extract<47:40>(v3934)
  t484 = extract<39:32>(v3934)
  t485 = extract<31:24>(v3934)
  t486 = extract<23:16>(v3934)
  t487 = extract<15:8>(v3934)
  t488 = (v4014 - v4032)
  t489 = (v4099 - v4106)
  t490 = ((((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4114 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v4212)
  t492 = ((((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4040 == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v4403)
  t494 = (v4404 | 0x2c7255e3)
  t495 = extract<63:56>(v4528)
  t496 = extract<55:48>(v4528)
  t497 = extract<47:40>(v4528)
  t498 = extract<39:32>(v4528)
  t499 = extract<31:24>(v4528)
  t500 = extract<23:16>(v4528)
  t501 = extract<15:8>(v4528)
  t502 = extract<63:56>(v5079)
  t503 = extract<55:48>(v5079)
  t504 = extract<47:40>(v5079)
  t505 = extract<39:32>(v5079)
  t506 = extract<31:24>(v5079)
  t507 = extract<23:16>(v5079)
  t508 = extract<15:8>(v5079)
  t509 = extract<63:56>(v5094)
  t510 = extract<55:48>(v5094)
  t511 = extract<47:40>(v5094)
  t512 = extract<39:32>(v5094)
  t513 = extract<31:24>(v5094)
  t514 = extract<23:16>(v5094)
  t515 = extract<15:8>(v5094)
  t516 = extract<63:56>(v5586)
  t517 = extract<55:48>(v5586)
  t518 = extract<47:40>(v5586)
  t519 = extract<39:32>(v5586)
  t520 = extract<31:24>(v5586)
  t521 = extract<23:16>(v5586)
  t522 = extract<15:8>(v5586)
  t523 = extract<63:56>(v6178)
  t524 = extract<55:48>(v6178)
  t525 = extract<47:40>(v6178)
  t526 = extract<39:32>(v6178)
  t527 = extract<31:24>(v6178)
  t528 = extract<23:16>(v6178)
  t529 = extract<15:8>(v6178)
  t530 = extract<63:56>(v6217)
  t531 = extract<55:48>(v6217)
  t532 = extract<47:40>(v6217)
  t533 = extract<39:32>(v6217)
  t534 = extract<31:24>(v6217)
  t535 = extract<23:16>(v6217)
  t536 = extract<15:8>(v6217)
  t537 = extract<63:56>(v5922)
  t538 = extract<55:48>(v5922)
  t539 = extract<47:40>(v5922)
  t540 = extract<39:32>(v5922)
  t541 = extract<31:24>(v5922)
  t542 = extract<23:16>(v5922)
  t543 = extract<15:8>(v5922)
  t544 = extract<63:56>(v6594)
  t545 = extract<55:48>(v6594)
  t546 = extract<47:40>(v6594)
  t547 = extract<39:32>(v6594)
  t548 = extract<31:24>(v6594)
  t549 = extract<23:16>(v6594)
  t550 = extract<15:8>(v6594)
  t551 = extract<63:56>(v6613)
  t552 = extract<55:48>(v6613)
  t553 = extract<47:40>(v6613)
  t554 = extract<39:32>(v6613)
  t555 = extract<31:24>(v6613)
  t556 = extract<23:16>(v6613)
  t557 = extract<15:8>(v6613)
  t558 = extract<63:56>(v6681)
  t559 = extract<55:48>(v6681)
  t560 = extract<47:40>(v6681)
  t561 = extract<39:32>(v6681)
  t562 = extract<31:24>(v6681)
  t563 = extract<23:16>(v6681)
  t564 = extract<15:8>(v6681)
  t565 = extract<63:56>(v6694)
  t566 = extract<55:48>(v6694)
  t567 = extract<47:40>(v6694)
  t568 = extract<39:32>(v6694)
  t569 = extract<31:24>(v6694)
  t570 = extract<23:16>(v6694)
  t571 = extract<15:8>(v6694)
  t572 = extract<63:56>(v6897)
  t573 = extract<55:48>(v6897)
  t574 = extract<47:40>(v6897)
  t575 = extract<39:32>(v6897)
  t576 = extract<31:24>(v6897)
  t577 = extract<23:16>(v6897)
  t578 = extract<15:8>(v6897)
  t579 = extract<63:56>(v7204)
  t580 = extract<55:48>(v7204)
  t581 = extract<47:40>(v7204)
  t582 = extract<39:32>(v7204)
  t583 = extract<31:24>(v7204)
  t584 = extract<23:16>(v7204)
  t585 = extract<15:8>(v7204)
  t586 = extract<63:56>(v8126)
  t587 = extract<55:48>(v8126)
  t588 = extract<47:40>(v8126)
  t589 = extract<39:32>(v8126)
  t590 = extract<31:24>(v8126)
  t591 = extract<23:16>(v8126)
  t592 = extract<15:8>(v8126)
  t593 = extract<31:0>(v8155)
  t594 = (v8363 & 0x7fffffff)
  t595 = extract<31:0>((0x4 + v8155))
  t596 = (v8374 & 0x7fffffff)
  t597 = extract<31:0>(v8387)
  t598 = (v8394 & 0x7fffffff)
  t599 = (v8377 - v8366)
  t600 = (extract<31:0>(v8387) + zext<?>(v8407))
  t601 = (v8413 & 0x7fffffff)
  t602 = (v8438 - v8397)
  t603 = (extract<7:0>(v8448) + zext<?>(v8457))
  t604 = zext<?>(v8471)
  t605 = extract<63:56>(v8786)
  t606 = extract<55:48>(v8786)
  t607 = extract<47:40>(v8786)
  t608 = extract<39:32>(v8786)
  t609 = extract<31:24>(v8786)
  t610 = extract<23:16>(v8786)
  t611 = extract<15:8>(v8786)
  t612 = extract<31:0>(v8786)
  t613 = extract<31:0>((v8799 + v9068))
  t614 = (((v8784 == 0) ? 0x1 : 0x0) - extract<7:0>((v8799 + v9068)))
  t615 = (extract<7:0>((v8799 + v9068)) - (extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0))))
  t616 = extract<31:0>(v9082)
  t617 = (((extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0))) & 0x1f) | (((((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0) - zext<?>(v9106)) << 0x5))
  t618 = zext<?>(v9148)
  t619 = (v9256 - v9263)
  t620 = extract<63:56>(v9156)
  t621 = extract<55:48>(v9156)
  t622 = extract<47:40>(v9156)
  t623 = extract<39:32>(v9156)
  t624 = extract<31:24>(v9149)
  t625 = extract<23:16>(v9149)
  t626 = extract<15:8>(v9149)
  t627 = extract<63:56>(v9241)
  t628 = extract<55:48>(v9241)
  t629 = extract<47:40>(v9241)
  t630 = extract<39:32>(v9241)
  t631 = extract<31:24>(v9241)
  t632 = extract<23:16>(v9241)
  t633 = extract<15:8>(v9241)
  t634 = (v9341 - v9359)
  t635 = extract<31:0>(v9378)
  t636 = (v9452 - v9459)
  t637 = extract<63:56>(v9484)
  t638 = extract<55:48>(v9484)
  t639 = extract<47:40>(v9484)
  t640 = extract<39:32>(v9484)
  t641 = extract<31:24>(v9484)
  t642 = extract<23:16>(v9484)
  t643 = extract<15:8>(v9484)
  t644 = extract<63:56>(v9536)
  t645 = extract<55:48>(v9536)
  t646 = extract<47:40>(v9536)
  t647 = extract<39:32>(v9536)
  t648 = extract<31:24>(v9536)
  t649 = extract<23:16>(v9536)
  t650 = extract<15:8>(v9536)
  t651 = extract<63:56>(v9562)
  t652 = extract<55:48>(v9562)
  t653 = extract<47:40>(v9562)
  t654 = extract<39:32>(v9562)
  t655 = extract<31:24>(v9562)
  t656 = extract<23:16>(v9562)
  t657 = extract<15:8>(v9562)
  t658 = extract<63:56>(v9603)
  t659 = extract<55:48>(v9603)
  t660 = extract<47:40>(v9603)
  t661 = extract<39:32>(v9603)
  t662 = extract<31:24>(v9603)
  t663 = extract<23:16>(v9603)
  t664 = extract<15:8>(v9603)
  t665 = extract<31:0>(v9663)
  t666 = (((v9374 == 1) ? 0x1 : 0x0) & ((v9271 == 1) ? 0x1 : 0x0))
  t667 = zext<?>(v9701)
  t668 = (v9702 & extract<31:0>(v9663))
  t669 = extract<63:56>(v9706)
  t670 = extract<55:48>(v9706)
  t671 = extract<47:40>(v9706)
  t672 = extract<39:32>(v9706)
  t673 = extract<31:24>(v9705)
  t674 = extract<23:16>(v9705)
  t675 = extract<15:8>(v9705)
  t676 = extract<63:56>(v9575)
  t677 = extract<55:48>(v9575)
  t678 = extract<47:40>(v9575)
  t679 = extract<39:32>(v9575)
  t680 = extract<31:24>(v9575)
  t681 = extract<23:16>(v9575)
  t682 = extract<15:8>(v9575)
  t683 = extract<63:56>(v9812)
  t684 = extract<55:48>(v9812)
  t685 = extract<47:40>(v9812)
  t686 = extract<39:32>(v9812)
  t687 = extract<31:24>(v9812)
  t688 = extract<23:16>(v9812)
  t689 = extract<15:8>(v9812)
  t690 = extract<63:56>(v9839)
  t691 = extract<55:48>(v9839)
  t692 = extract<47:40>(v9839)
  t693 = extract<39:32>(v9839)
  t694 = extract<31:24>(v9839)
  t695 = extract<23:16>(v9839)
  t696 = extract<15:8>(v9839)
  t697 = (v9832 - v9812)
  t698 = (extract<31:0>(v9839) + zext<?>(v9859))
  t699 = extract<63:56>(v9892)
  t700 = extract<55:48>(v9892)
  t701 = extract<47:40>(v9892)
  t702 = extract<39:32>(v9892)
  t703 = extract<31:24>(v9892)
  t704 = extract<23:16>(v9892)
  t705 = extract<15:8>(v9892)
  t706 = extract<63:56>(v9911)
  t707 = extract<55:48>(v9911)
  t708 = extract<47:40>(v9911)
  t709 = extract<39:32>(v9911)
  t710 = extract<31:24>(v9911)
  t711 = extract<23:16>(v9911)
  t712 = extract<15:8>(v9911)
  t713 = (v14266 - v14273)
  t714 = extract<31:0>(v14283)
  t715 = (v14285 + zext<?>(v14277))
  t716 = (v14362 - v14273)
  t717 = (extract<31:0>(v14377) + zext<?>(v14371))
  t718 = extract<63:56>(v14906)
  t719 = extract<55:48>(v14906)
  t720 = extract<47:40>(v14906)
  t721 = extract<39:32>(v14906)
  t722 = extract<31:24>(v14906)
  t723 = extract<23:16>(v14906)
  t724 = extract<15:8>(v14906)
  t725 = (extract<7:0>((v8799 + v9068)) - (((v9066 == 1) ? 0x1 : 0x0) | ((v8784 == 0) ? 0x1 : 0x0)))
  t726 = zext<?>(v14948)
  t727 = ((((~(v9096) & ~(v9100)) == 1) ? 0x1 : 0x0) - zext<?>(v9106))
  t728 = zext<?>(v14967)
  t729 = extract<63:56>(v15118)
  t730 = extract<55:48>(v15118)
  t731 = extract<47:40>(v15118)
  t732 = extract<39:32>(v15118)
  t733 = extract<31:24>(v15118)
  t734 = extract<23:16>(v15118)
  t735 = extract<15:8>(v15118)
  t736 = ((v15123 == 1) ? 0x1 : 0x0)
  t737 = extract<63:56>(v15209)
  t738 = extract<55:48>(v15209)
  t739 = extract<47:40>(v15209)
  t740 = extract<39:32>(v15209)
  t741 = extract<31:24>(v15209)
  t742 = extract<23:16>(v15209)
  t743 = extract<15:8>(v15209)
  t744 = extract<31:0>(v15229)
  t745 = extract<63:56>(v15319)
  t746 = extract<55:48>(v15319)
  t747 = extract<47:40>(v15319)
  t748 = extract<39:32>(v15319)
  t749 = extract<31:24>(v15319)
  t750 = extract<23:16>(v15319)
  t751 = extract<15:8>(v15319)
  t752 = extract<31:0>(v15363)
  t753 = extract<63:56>(v15435)
  t754 = extract<55:48>(v15435)
  t755 = extract<47:40>(v15435)
  t756 = extract<39:32>(v15435)
  t757 = extract<31:24>(v15435)
  t758 = extract<23:16>(v15435)
  t759 = extract<15:8>(v15435)
  t760 = (((v15214 == 1) ? 0x1 : 0x0) & ((v15123 == 1) ? 0x1 : 0x0))
  t761 = zext<?>(v15679)
  t762 = (v15680 & v15365)
  t763 = extract<63:56>(v15684)
  t764 = extract<55:48>(v15684)
  t765 = extract<47:40>(v15684)
  t766 = extract<39:32>(v15684)
  t767 = extract<31:24>(v15683)
  t768 = extract<23:16>(v15683)
  t769 = extract<15:8>(v15683)
  t770 = extract<63:56>(v15724)
  t771 = extract<55:48>(v15724)
  t772 = extract<47:40>(v15724)
  t773 = extract<39:32>(v15724)
  t774 = extract<31:24>(v15724)
  t775 = extract<23:16>(v15724)
  t776 = extract<15:8>(v15724)
  t777 = extract<63:56>(v15788)
  t778 = extract<55:48>(v15788)
  t779 = extract<47:40>(v15788)
  t780 = extract<39:32>(v15788)
  t781 = extract<31:24>(v15788)
  t782 = extract<23:16>(v15788)
  t783 = extract<15:8>(v15788)
  t784 = extract<63:56>(v17453)
  t785 = extract<55:48>(v17453)
  t786 = extract<47:40>(v17453)
  t787 = extract<39:32>(v17453)
  t788 = extract<31:24>(v17453)
  t789 = extract<23:16>(v17453)
  t790 = extract<15:8>(v17453)
  t791 = extract<63:56>(v17763)
  t792 = extract<55:48>(v17763)
  t793 = extract<47:40>(v17763)
  t794 = extract<39:32>(v17763)
  t795 = extract<31:24>(v17763)
  t796 = extract<23:16>(v17763)
  t797 = extract<15:8>(v17763)
  t798 = (((v15324 == 1) ? 0x1 : 0x0) & ((v15123 == 1) ? 0x1 : 0x0))
  t799 = zext<?>(v17835)
  t800 = (extract<31:0>(v17839) & v17836)
  t801 = (((v9467 == 1) ? 0x1 : 0x0) & ((v9271 == 1) ? 0x1 : 0x0))
  t802 = zext<?>(v17897)
  t803 = (extract<31:0>(v17901) & v17898)
  t804 = extract<63:56>(v17918)
  t805 = extract<55:48>(v17918)
  t806 = extract<47:40>(v17918)
  t807 = extract<39:32>(v17918)
  t808 = extract<31:24>(v17918)
  t809 = extract<23:16>(v17918)
  t810 = extract<15:8>(v17918)
  t811 = extract<63:56>(v19958)
  t812 = extract<55:48>(v19958)
  t813 = extract<47:40>(v19958)
  t814 = extract<39:32>(v19958)
  t815 = extract<31:24>(v19958)
  t816 = extract<23:16>(v19958)
  t817 = extract<15:8>(v19958)
  t818 = extract<63:56>(v20124)
  t819 = extract<55:48>(v20124)
  t820 = extract<47:40>(v20124)
  t821 = extract<39:32>(v20124)
  t822 = extract<31:24>(v20124)
  t823 = extract<23:16>(v20124)
  t824 = extract<15:8>(v20124)
  t825 = (extract<31:0>(v20184) & v9705)
  t826 = extract<63:56>(v20262)
  t827 = extract<55:48>(v20262)
  t828 = extract<47:40>(v20262)
  t829 = extract<39:32>(v20262)
  t830 = extract<31:24>(v20262)
  t831 = extract<23:16>(v20262)
  t832 = extract<15:8>(v20262)
  t833 = extract<31:0>(v20281)
  t834 = (v20303 & 0x7fffffff)
  t835 = (v20290 & 0x7fffffff)
  t836 = extract<31:0>(v20334)
  t837 = (v20341 & 0x7fffffff)
  t838 = (v20363 & 0x7fffffff)
  t839 = (0x7fffffff & v20363)
  t840 = extract<7:0>(v20465)
  t841 = zext<?>(v20633)
  t842 = extract<63:56>(v20763)
  t843 = extract<55:48>(v20763)
  t844 = extract<47:40>(v20763)
  t845 = extract<39:32>(v20763)
  t846 = extract<31:24>(v20763)
  t847 = extract<23:16>(v20763)
  t848 = extract<15:8>(v20763)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000f15f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428e6ab3: mov rbp, rsp
    rbp = v2770;

    // 0x1428e6abd: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428e6ac9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1428e6ad1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428e6b04: mov r8, rdx
    r8 = v2856;

    // 0x1428e6b0e: mov rax, rcx
    rax = v2792;

    // 0x1428e6b35: mov r10, r8
    r10 = v2858;

    // 0x1428e6b64: mov r9, r8
    r9 = v2947;

    // 0x1428e6b77: sub rcx, rdx
    rcx = v2960;

    // 0x1428e6b8b: mov r14, r9
    r14 = v2949;

    // 0x1428e6b8e: add r8, rdx
    r8 = v2899;

    // 0x1428e6ba3: mov r15, rcx
    r15 = v3017;

    // 0x1428e6bb4: mov rsi, rdi
    rsi = v2805;

    // 0x1428e6bb7: mov rdx, rdi
    rdx = v2805;

    // 0x1428e6bba: xor rdx, rax
    rdx = v3032;

    // 0x1428e6bc1: mov rcx, rdx
    rcx = v3045;

    // 0x1428e6bc8: mov rdi, rdx
    rdi = v3045;

    // 0x1428e6bcf: shr rdi, cl
    rdi = v3060;

    // 0x1428e6bd9: mov r9, rdi
    r9 = v3081;

    // 0x1428e6be6: mov rdx, rsi
    rdx = v3034;

    // 0x1428e6be9: xor rdx, rax
    rdx = v3087;

    // 0x1428e6bf0: mov rcx, rdx
    rcx = v3098;

    // 0x1428e6bf7: mov rdi, rdx
    rdi = v3098;

    // 0x1428e6c18: mov r11, rax
    r11 = v3147;

    // 0x1428e6c2c: mov rdx, rsi
    rdx = v3034;

    // 0x1428e6c36: xor rdx, rax
    rdx = v3167;

    // 0x1428e6c3d: mov rcx, rdx
    rcx = v3189;

    // 0x1428e6c44: mov rdi, rdx
    rdi = v3189;

    // 0x1428e6c55: lea rax, [r8 + rbp]
    rax = v2782;

    // 0x1428e6c74: mov r8, r9
    r8 = v3085;

    // 0x1428e6ca4: mov rdi, rsi
    rdi = v3034;

    // 0x1428e6ca7: xor rdi, rdx
    rdi = v3331;

    // 0x1428e6cae: mov rcx, rdi
    rcx = v3342;

    // 0x1428e6cb5: mov r9, rdi
    r9 = v3342;

    // 0x1428e6cfd: mov rdi, rax
    rdi = v3442;

    // 0x1428e6d00: mov rsi, rax
    rsi = v3442;

    // 0x1428e6d0a: mov rcx, rdi
    rcx = v3457;

    // 0x1428e6d11: mov rax, rdi
    rax = v3457;

    // 0x1428e6d2c: mov rdi, rsi
    rdi = v3448;

    // 0x1428e6d2f: mov r8, rsi
    r8 = v3448;

    // 0x1428e6d39: mov rcx, rdi
    rcx = v3510;

    // 0x1428e6d40: mov rsi, rdi
    rsi = v3510;

    // 0x1428e6d58: mov r15, rbx
    r15 = v2807;

    // 0x1428e6d81: mov rdx, r8
    rdx = v3501;

    // 0x1428e6d92: mov rcx, rdx
    rcx = v3621;

    // 0x1428e6d99: mov rdi, rdx
    rdi = v3621;

    // 0x1428e6dd3: mov rdx, r8
    rdx = v3501;

    // 0x1428e6ddd: mov rcx, rdx
    rcx = v3706;

    // 0x1428e6de4: mov r11, rdx
    r11 = v3706;

    // 0x1428e6e05: sete r13b
    r13 = t1;

    // 0x1428e6e09: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1428e6e18: mov rdx, r8
    rdx = v3765;

    // 0x1428e6e1b: xor rdx, rax
    rdx = t2;

    // 0x1428e6e1e: imul rdx, rax
    rdx = t3;

    // 0x1428e6e22: mov rcx, rdx
    rcx = v3778;

    // 0x1428e6e25: shr rcx, 0x3c
    rcx = t4;

    // 0x1428e6e29: mov rsi, rdx
    rsi = v3778;

    // 0x1428e6e2c: shr rsi, 0x20
    rsi = t5;

    // 0x1428e6e30: shr rsi, cl
    rsi = t6;

    // 0x1428e6e33: xor rsi, rdx
    rsi = t7;

    // 0x1428e6e36: imul rsi, rax
    rsi = t8;

    // 0x1428e6e44: mov rdx, r8
    rdx = v3765;

    // 0x1428e6e47: xor rdx, rax
    rdx = t9;

    // 0x1428e6e4a: imul rdx, rax
    rdx = t10;

    // 0x1428e6e4e: mov rcx, rdx
    rcx = v3829;

    // 0x1428e6e51: shr rcx, 0x3c
    rcx = t11;

    // 0x1428e6e59: mov r12, rdx
    r12 = v3829;

    // 0x1428e6e5c: shr r12, 0x20
    r12 = t12;

    // 0x1428e6e60: shr r12, cl
    r12 = t13;

    // 0x1428e6e63: xor r12, rdx
    r12 = t14;

    // 0x1428e6e66: imul r12, rax
    r12 = t15;

    // 0x1428e6e7e: mov r10, qword ptr [rbp - 0x80]
    r10 = v3017;

    // 0x1428e6e85: xor r12, rsi
    r12 = t16;

    // 0x1428e6e88: mov r9, rsi
    r9 = v3814;

    // 0x1428e6e98: sete r11b
    r11 = t17;

    // 0x1428e6eb4: mov rdx, r8
    rdx = v3765;

    // 0x1428e6eb7: xor rdx, rsi
    rdx = t18;

    // 0x1428e6eba: imul rdx, rsi
    rdx = t19;

    // 0x1428e6ebe: mov rcx, rdx
    rcx = v3974;

    // 0x1428e6ec1: shr rcx, 0x3c
    rcx = t20;

    // 0x1428e6ec5: mov rax, rdx
    rax = v3974;

    // 0x1428e6ec8: shr rax, 0x20
    rax = t21;

    // 0x1428e6ecc: shr rax, cl
    rax = t22;

    // 0x1428e6ecf: xor rax, rdx
    rax = t23;

    // 0x1428e6ed2: imul rax, rsi
    rax = t24;

    // 0x1428e6ed6: xor rax, r9
    rax = t25;

    // 0x1428e6eed: sete bl
    rbx = t26;

    // 0x1428e6efd: mov rax, r8
    rax = v3765;

    // 0x1428e6f00: xor rax, rdx
    rax = t27;

    // 0x1428e6f03: imul rax, rdx
    rax = t28;

    // 0x1428e6f07: mov rcx, rax
    rcx = v4059;

    // 0x1428e6f0a: shr rcx, 0x3c
    rcx = t29;

    // 0x1428e6f0e: mov rsi, rax
    rsi = v4059;

    // 0x1428e6f11: shr rsi, 0x20
    rsi = t30;

    // 0x1428e6f15: shr rsi, cl
    rsi = t31;

    // 0x1428e6f18: xor rsi, rax
    rsi = t32;

    // 0x1428e6f1b: imul rsi, rdx
    rsi = t33;

    // 0x1428e6f1f: xor rsi, r9
    rsi = t34;

    // 0x1428e6f33: sete r8b
    r8 = t35;

    // 0x1428e6f37: mov rdi, qword ptr [rbp - 8]
    rdi = v3429;

    // 0x1428e6f3d: and r13b, byte ptr [rbp - 0x20]
    r13 = t1;

    // 0x1428e6f41: and r13b, byte ptr [rbp - 0x28]
    r13 = t1;

    // 0x1428e6f45: mov rcx, r15
    rcx = v3563;

    // 0x1428e6f52: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2990;

    // 0x1428e6f68: and bl, r11b
    rbx = t36;

    // 0x1428e6f6b: and bl, r8b
    rbx = t37;

    // 0x1428e6f6e: movzx edx, bl
    rdx = t38;

    // 0x1428e6f74: mov r11, r10
    r11 = v3918;

    // 0x1428e6f8a: mov rcx, rdx
    rcx = v4216;

    // 0x1428e6f8d: or rcx, rsi
    rcx = v4245;

    // 0x1428e6f90: mov rdx, rcx
    rdx = v4260;

    // 0x1428e6fa1: mov rsi, rax
    rsi = v4289;

    // 0x1428e6fa4: mov r13, rax
    r13 = v4289;

    // 0x1428e6fa7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2826;

    // 0x1428e6fae: or rsi, rbx
    rsi = v4295;

    // 0x1428e6fb8: mov r9, rcx
    r9 = v4282;

    // 0x1428e6fbb: or rcx, rsi
    rcx = v4297;

    // 0x1428e6fbe: mov r10, qword ptr [rbp - 0x68]
    r10 = v3898;

    // 0x1428e6fc2: or rcx, r10
    rcx = v4317;

    // 0x1428e6fc5: or rcx, rdx
    rcx = v4326;

    // 0x1428e6fc8: mov r14, rdx
    r14 = v4267;

    // 0x1428e6fcf: mov rdx, rdi
    rdx = v4122;

    // 0x1428e6fd6: or rcx, rdi
    rcx = v4333;

    // 0x1428e6fe3: imul rax, rcx
    rax = v4373;

    // 0x1428e6ff4: and r8b, byte ptr [rbp - 0x88]
    r8 = t39;

    // 0x1428e6ffb: and r8b, byte ptr [rbp - 0x40]
    r8 = t40;

    // 0x1428e6fff: movzx eax, r8b
    rax = t41;

    // 0x1428e7003: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3563;

    // 0x1428e700a: or eax, r8d
    rax = t42;

    // 0x1428e7010: mov rsi, rax
    rsi = v4417;

    // 0x1428e7017: or r9, rbx
    r9 = v4295;

    // 0x1428e701a: mov rax, r9
    rax = v4437;

    // 0x1428e7024: or rax, r12
    rax = v4444;

    // 0x1428e7027: or rax, r15
    rax = v4457;

    // 0x1428e702a: or rax, rsi
    rax = v4464;

    // 0x1428e702d: or rax, rdx
    rax = v4471;

    // 0x1428e703a: imul rsi, rax
    rsi = v4485;

    // 0x1428e7048: mul rdx
    rax = v4491;

    // 0x1428e704b: add rdx, rsi
    rdx = v4487;

    // 0x1428e704e: mov rsi, r14
    rsi = v4340;

    // 0x1428e7051: or rsi, r10
    rsi = v4324;

    // 0x1428e7058: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1428e705c: imul rdi, qword ptr [r14 + 0x50]
    rdi = v2054;

    // 0x1428e70a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3411;

    // 0x1428e70c6: or rdx, r13
    rdx = v4649;

    // 0x1428e70c9: or rdx, rsi
    rdx = v4656;

    // 0x1428e70dd: imul rax, rdx
    rax = v4681;

    // 0x1428e70ee: mov r9, rdx
    r9 = v4689;

    // 0x1428e70fb: imul rax, rcx
    rax = v4699;

    // 0x1428e710c: mov r10, rcx
    r10 = v4707;

    // 0x1428e7122: mov r12, r8
    r12 = v4407;

    // 0x1428e7146: imul rsi, rcx
    rsi = v4757;

    // 0x1428e715e: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x1428e718d: mov r15, qword ptr [rbp - 0x98]
    r15 = v3501;

    // 0x1428e7194: mov rsi, r15
    rsi = v4843;

    // 0x1428e719e: mov rcx, rsi
    rcx = v4854;

    // 0x1428e71a5: mov rbx, rsi
    rbx = v4854;

    // 0x1428e71b9: mov r8, r15
    r8 = v4843;

    // 0x1428e71c3: mov rcx, r8
    rcx = v4894;

    // 0x1428e71ca: mov rax, r8
    rax = v4894;

    // 0x1428e71ec: mov rsi, r15
    rsi = v4843;

    // 0x1428e71f6: mov rcx, rsi
    rcx = v4956;

    // 0x1428e71fd: mov rdi, rsi
    rdi = v4956;

    // 0x1428e721b: mov rsi, r15
    rsi = v4843;

    // 0x1428e7225: mov rcx, rsi
    rcx = v5014;

    // 0x1428e722c: mov r8, rsi
    r8 = v5014;

    // 0x1428e725a: imul r9, qword ptr [r14 + 0x88]
    r9 = v2058;

    // 0x1428e7269: imul r10, qword ptr [r14 + 0xe8]
    r10 = v2051;

    // 0x1428e72a2: mov r8, r15
    r8 = v4843;

    // 0x1428e72ac: mov rcx, r8
    rcx = v5164;

    // 0x1428e72b3: mov rbx, r8
    rbx = v5164;

    // 0x1428e72de: mov rdi, rax
    rdi = v5225;

    // 0x1428e72f2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3034;

    // 0x1428e72f9: xor rsi, rax
    rsi = v5245;

    // 0x1428e7300: mov rcx, rsi
    rcx = v5256;

    // 0x1428e7307: mov r8, rsi
    r8 = v5256;

    // 0x1428e731c: mov rcx, r8
    rcx = v5296;

    // 0x1428e732a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2858;

    // 0x1428e733b: sub rsi, rdx
    rsi = v5329;

    // 0x1428e7342: add rsi, rdx
    rsi = v5316;

    // 0x1428e7345: sub rcx, rsi
    rcx = v5303;

    // 0x1428e735f: mov r8, r15
    r8 = v4843;

    // 0x1428e7369: mov rcx, r8
    rcx = v5380;

    // 0x1428e7370: mov rdi, r8
    rdi = v5380;

    // 0x1428e737a: mov r11, qword ptr [rbp - 8]
    r11 = v4122;

    // 0x1428e7382: add rax, rsi
    rax = v5343;

    // 0x1428e73a4: sub rdx, rax
    rdx = v5452;

    // 0x1428e73af: mov rcx, rdi
    rcx = v5434;

    // 0x1428e73b2: sub rcx, rax
    rcx = v5477;

    // 0x1428e73b5: sub rcx, rdx
    rcx = v5479;

    // 0x1428e73c5: mov r10, qword ptr [rbp - 0x68]
    r10 = v3898;

    // 0x1428e73d1: add rbx, rax
    rbx = v5415;

    // 0x1428e73de: sub rsi, rbx
    rsi = v5521;

    // 0x1428e73f0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3765;

    // 0x1428e73f7: xor r9, r8
    r9 = t43;

    // 0x1428e73fa: imul r9, r8
    r9 = t44;

    // 0x1428e73fe: mov rcx, r9
    rcx = v5546;

    // 0x1428e7401: shr rcx, 0x3c
    rcx = t45;

    // 0x1428e7405: mov r15, r9
    r15 = v5546;

    // 0x1428e7408: shr r15, 0x20
    r15 = t46;

    // 0x1428e740c: shr r15, cl
    r15 = t47;

    // 0x1428e740f: xor r15, r9
    r15 = t48;

    // 0x1428e7412: imul r15, r8
    r15 = t49;

    // 0x1428e7416: xor r15, qword ptr [rbp - 0x90]
    r15 = t50;

    // 0x1428e7424: mov rcx, r15
    rcx = v5586;

    // 0x1428e7427: sub rcx, rax
    rcx = v5604;

    // 0x1428e742a: sub rcx, rdx
    rcx = v5606;

    // 0x1428e742d: sub rcx, rdi
    rcx = v5614;

    // 0x1428e7430: sub rcx, rsi
    rcx = v5622;

    // 0x1428e743d: add rax, rcx
    rax = t51;

    // 0x1428e7440: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1428e7444: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x1428e744e: add rbx, rcx
    rbx = v5650;

    // 0x1428e7451: add rbx, rsi
    rbx = v5663;

    // 0x1428e7469: add rbx, rax
    rbx = v5685;

    // 0x1428e7470: mov rax, qword ptr [rbp - 0x78]
    rax = v4269;

    // 0x1428e7479: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x1428e7487: imul rdx, rax
    rdx = t52;

    // 0x1428e748b: and rdx, 0xffffffffffffff00
    rdx = t53;

    // 0x1428e7492: or rdx, rcx
    rdx = t54;

    // 0x1428e749f: imul rsi, rdx
    rsi = t55;

    // 0x1428e74ad: imul r9, rdx
    r9 = t56;

    // 0x1428e74b1: sub rsi, rax
    rsi = t57;

    // 0x1428e74bc: lea rcx, [rsi + rax]
    rcx = v5724;

    // 0x1428e74c0: sub r9, rcx
    r9 = t58;

    // 0x1428e74c7: add rcx, r9
    rcx = v5781;

    // 0x1428e74ca: add r9, rsi
    r9 = v5777;

    // 0x1428e74ee: mov rdx, r9
    rdx = v5838;

    // 0x1428e74f1: sub rdx, rax
    rdx = t59;

    // 0x1428e74f4: add rsi, rdx
    rsi = t60;

    // 0x1428e7501: imul rdx, rax
    rdx = t61;

    // 0x1428e7509: add rcx, rsi
    rcx = v5795;

    // 0x1428e750c: sub r9, rsi
    r9 = v5838;

    // 0x1428e750f: add rdx, r9
    rdx = v5866;

    // 0x1428e7516: add rcx, rdx
    rcx = v5874;

    // 0x1428e7519: sub r9, rdx
    r9 = v5882;

    // 0x1428e7521: add r9, rcx
    r9 = v5902;

    // 0x1428e7524: mov r10, rdi
    r10 = v5648;

    // 0x1428e752b: mov rcx, r14
    rcx = v5322;

    // 0x1428e754a: mov rax, rcx
    rax = v5936;

    // 0x1428e7550: mov r8, rax
    r8 = v5950;

    // 0x1428e7553: add rdx, rdi
    rdx = v5942;

    // 0x1428e755a: mov r11, r14
    r11 = v5322;

    // 0x1428e7565: add rsi, rdx
    rsi = v5957;

    // 0x1428e7568: add r8, r13
    r8 = v5932;

    // 0x1428e7586: mov rax, r13
    rax = v5932;

    // 0x1428e758c: mov rdi, rax
    rdi = v6011;

    // 0x1428e758f: add rdx, r10
    rdx = v6003;

    // 0x1428e7596: add r14, rdx
    r14 = v6018;

    // 0x1428e75b1: mov rax, rcx
    rax = v5936;

    // 0x1428e75b7: mov r10, rax
    r10 = v6048;

    // 0x1428e75ba: add rdx, r12
    rdx = v6040;

    // 0x1428e75c1: add r11, rdx
    r11 = v6055;

    // 0x1428e75c4: add rdi, rax
    rdi = v6048;

    // 0x1428e75ca: mov rax, qword ptr [rbp - 8]
    rax = v4122;

    // 0x1428e75d6: add r8, rdi
    r8 = v6097;

    // 0x1428e75dc: sub r10, rdi
    r10 = v6053;

    // 0x1428e75df: sbb r11, r14
    r11 = v6067;

    // 0x1428e75e2: mov rcx, r11
    rcx = v6125;

    // 0x1428e75e5: mov rax, qword ptr [rbp - 0x20]
    rax = v4160;

    // 0x1428e75ed: mov r14, r10
    r14 = v6117;

    // 0x1428e75f4: add r8, r14
    r8 = v6143;

    // 0x1428e75fa: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1428e760a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1428e7637: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1428e765b: mov rax, qword ptr [rbp - 0xc0]
    rax = v3231;

    // 0x1428e7662: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3258;

    // 0x1428e768c: mov rax, r13
    rax = v5932;

    // 0x1428e7692: add rdx, r15
    rdx = v6275;

    // 0x1428e7699: add rbx, rdx
    rbx = v6288;

    // 0x1428e769c: add rax, r10
    rax = v6117;

    // 0x1428e76a2: sub rax, r14
    rax = v6308;

    // 0x1428e76a5: sbb rbx, rcx
    rbx = v6316;

    // 0x1428e76a8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4180;

    // 0x1428e76b4: add r8, rax
    r8 = v6346;

    // 0x1428e76c4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4771;

    // 0x1428e76c8: mov r15, qword ptr [rbp - 0x128]
    r15 = v4822;

    // 0x1428e76d3: sub r10, r14
    r10 = v6117;

    // 0x1428e76d6: sbb r11, rcx
    r11 = v6125;

    // 0x1428e76d9: sub r10, rax
    r10 = v6383;

    // 0x1428e76dc: sbb r11, rbx
    r11 = v6391;

    // 0x1428e76df: mov rax, qword ptr [rbp - 0x48]
    rax = v5693;

    // 0x1428e76ec: mov rax, qword ptr [rbp - 0x30]
    rax = v4417;

    // 0x1428e76f8: add r10, r8
    r10 = v6350;

    // 0x1428e7716: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3765;

    // 0x1428e771d: imul rdx, rdi
    rdx = t62;

    // 0x1428e7721: mov r8, qword ptr [rbp - 0x130]
    r8 = v4437;

    // 0x1428e7728: or r8, qword ptr [rbp - 8]
    r8 = v6497;

    // 0x1428e772c: imul r8, rdi
    r8 = v6491;

    // 0x1428e773a: mov rax, r8
    rax = v6506;

    // 0x1428e773d: imul rax, rsi
    rax = t63;

    // 0x1428e7741: add rax, rdx
    rax = t64;

    // 0x1428e7744: imul r8, rcx
    r8 = t65;

    // 0x1428e774c: mov rdx, rdi
    rdx = v6491;

    // 0x1428e774f: imul rcx, rdi
    rcx = t66;

    // 0x1428e7753: imul rdx, rsi
    rdx = t67;

    // 0x1428e7757: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6178;

    // 0x1428e775e: add rcx, r14
    rcx = t68;

    // 0x1428e7761: add rcx, r8
    rcx = t69;

    // 0x1428e7764: add rdx, r8
    rdx = t70;

    // 0x1428e7767: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4293;

    // 0x1428e776f: add rax, rcx
    rax = v6518;

    // 0x1428e7772: sub rdx, rcx
    rdx = v6560;

    // 0x1428e777a: add rdx, rax
    rdx = v6574;

    // 0x1428e7782: mov rax, qword ptr [rbp - 0x148]
    rax = v4528;

    // 0x1428e778e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4566;

    // 0x1428e7795: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6165;

    // 0x1428e77a0: mov rax, qword ptr [rbp - 0x138]
    rax = v4545;

    // 0x1428e77aa: add rdx, rcx
    rdx = v6630;

    // 0x1428e77ad: add rdx, qword ptr [rbp - 0x150]
    rdx = v4587;

    // 0x1428e77b4: mov r15, r12
    r15 = v6163;

    // 0x1428e77c1: mov rax, qword ptr [rbp - 0x120]
    rax = v5079;

    // 0x1428e77d0: mov rax, qword ptr [rbp - 0x118]
    rax = v5094;

    // 0x1428e77df: mov r8, qword ptr [rbp - 0x50]
    r8 = v3309;

    // 0x1428e77ea: or r8, qword ptr [rbp - 0x158]
    r8 = v6709;

    // 0x1428e77ff: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3034;

    // 0x1428e7818: mov rax, r8
    rax = v6733;

    // 0x1428e781f: add rax, rdx
    rax = v6729;

    // 0x1428e7830: mov rdx, rdi
    rdx = v6727;

    // 0x1428e783b: add rcx, r8
    rcx = v6753;

    // 0x1428e783e: add rdx, r8
    rdx = v6753;

    // 0x1428e7846: add rax, rcx
    rax = v6785;

    // 0x1428e7849: sub rdx, rcx
    rdx = v6777;

    // 0x1428e7851: add rdx, rax
    rdx = v6789;

    // 0x1428e785c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6260;

    // 0x1428e7863: sub r14, r12
    r14 = v6542;

    // 0x1428e7866: imul r14, qword ptr [rbp - 0x88]
    r14 = v6830;

    // 0x1428e786e: mov r13, qword ptr [rbp - 0x60]
    r13 = v5322;

    // 0x1428e7872: mov rsi, r13
    rsi = v6842;

    // 0x1428e7875: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6191;

    // 0x1428e7898: mov rax, rsi
    rax = v6848;

    // 0x1428e789e: mov r9, rax
    r9 = v6862;

    // 0x1428e78a1: add rdx, rcx
    rdx = v6854;

    // 0x1428e78a4: mov r11, r13
    r11 = v6842;

    // 0x1428e78a7: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6204;

    // 0x1428e78b6: add r10, rdx
    r10 = v6869;

    // 0x1428e78b9: add r14, r12
    r14 = v6838;

    // 0x1428e78bc: mov rax, rdi
    rax = v6846;

    // 0x1428e78bf: add r9, rdi
    r9 = v6846;

    // 0x1428e78e0: mov rdi, rax
    rdi = v6931;

    // 0x1428e78e3: add rdx, rcx
    rdx = v6925;

    // 0x1428e78e6: mov rax, rbx
    rax = v6879;

    // 0x1428e78ed: add rax, rdx
    rax = v6938;

    // 0x1428e78f0: mov r8, rax
    r8 = v6952;

    // 0x1428e790b: mov rax, rsi
    rax = v6848;

    // 0x1428e7911: add rdx, rcx
    rdx = v6964;

    // 0x1428e7918: add r11, rdx
    r11 = v6977;

    // 0x1428e791b: add rdi, rax
    rdi = v6972;

    // 0x1428e7921: mov rsi, qword ptr [rbp - 8]
    rsi = v4122;

    // 0x1428e792d: add r9, rdi
    r9 = v7019;

    // 0x1428e7933: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4160;

    // 0x1428e7937: or rcx, qword ptr [rbp - 0x28]
    rcx = v4180;

    // 0x1428e793b: or rcx, qword ptr [rbp - 0x30]
    rcx = v4417;

    // 0x1428e793f: sub rax, rdi
    rax = v6972;

    // 0x1428e7942: sbb r11, r8
    r11 = v6989;

    // 0x1428e794c: mov r8, rdx
    r8 = v7076;

    // 0x1428e794f: or r8, r11
    r8 = v7071;

    // 0x1428e7952: add rax, r9
    rax = v7023;

    // 0x1428e7963: mov rax, rsi
    rax = v7013;

    // 0x1428e7966: or rax, r13
    rax = v6842;

    // 0x1428e7969: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6217;

    // 0x1428e797f: add rdx, rcx
    rdx = v7136;

    // 0x1428e7982: mov rsi, r12
    rsi = v6828;

    // 0x1428e7985: sub rsi, rcx
    rsi = t71;

    // 0x1428e7996: add rsi, rcx
    rsi = v7158;

    // 0x1428e799e: add rdx, rsi
    rdx = v7148;

    // 0x1428e79a1: sub rcx, rsi
    rcx = v7168;

    // 0x1428e79a9: add rcx, rdx
    rcx = v7184;

    // 0x1428e79ac: mov r9, r13
    r9 = v6842;

    // 0x1428e79af: mov rbx, r13
    rbx = v6842;

    // 0x1428e79b2: mov r13, qword ptr [rbp - 0x78]
    r13 = v6230;

    // 0x1428e79d2: mov rax, r9
    rax = v7218;

    // 0x1428e79d8: mov rdi, rax
    rdi = v7232;

    // 0x1428e79db: add rdx, r10
    rdx = v7224;

    // 0x1428e79de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6243;

    // 0x1428e79ea: add r11, rdx
    r11 = v7239;

    // 0x1428e79ed: add rdi, r13
    rdi = v7216;

    // 0x1428e7a0b: mov rax, r13
    rax = v7216;

    // 0x1428e7a11: mov r10, rax
    r10 = v7291;

    // 0x1428e7a14: add rdx, r15
    rdx = v7283;

    // 0x1428e7a1b: add r14, rdx
    r14 = v7298;

    // 0x1428e7a36: mov rax, r9
    rax = v7218;

    // 0x1428e7a3c: mov r9, rax
    r9 = v7328;

    // 0x1428e7a3f: add rdx, r15
    rdx = v7320;

    // 0x1428e7a46: add rbx, rdx
    rbx = v7335;

    // 0x1428e7a49: add r10, rax
    r10 = v7328;

    // 0x1428e7a4f: mov r15, qword ptr [rbp - 8]
    r15 = v4122;

    // 0x1428e7a5b: add rdi, r10
    rdi = v7377;

    // 0x1428e7a61: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x1428e7a6c: sub r9, r10
    r9 = v7333;

    // 0x1428e7a6f: sbb rbx, r14
    rbx = v7347;

    // 0x1428e7a72: mov r8, rbx
    r8 = v7418;

    // 0x1428e7a75: mov r12, qword ptr [rbp - 0x20]
    r12 = v4160;

    // 0x1428e7a81: add rdi, r12
    rdi = v7434;

    // 0x1428e7a9f: mov rax, r13
    rax = v7216;

    // 0x1428e7aa5: add rdx, r10
    rdx = v7456;

    // 0x1428e7aa8: mov r10, qword ptr [rbp - 0x10]
    r10 = v6243;

    // 0x1428e7ab0: add r10, rdx
    r10 = v7469;

    // 0x1428e7ab3: add rax, r9
    rax = v7410;

    // 0x1428e7ab9: sub rax, r12
    rax = v7491;

    // 0x1428e7abc: sbb r10, r8
    r10 = v7499;

    // 0x1428e7abf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4180;

    // 0x1428e7acb: add rdi, rax
    rdi = v7529;

    // 0x1428e7ad1: mov rdx, rsi
    rdx = v7397;

    // 0x1428e7ad4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x1428e7adf: sub r9, r12
    r9 = v7410;

    // 0x1428e7ae2: sbb rbx, r8
    rbx = v7418;

    // 0x1428e7ae5: sub r9, rax
    r9 = v7564;

    // 0x1428e7ae8: sbb rbx, r10
    rbx = v7572;

    // 0x1428e7aeb: mov rax, qword ptr [rbp - 0x30]
    rax = v4417;

    // 0x1428e7af7: add r9, rdi
    r9 = v7533;

    // 0x1428e7afd: mov r12, rdx
    r12 = v7549;

    // 0x1428e7b26: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5225;

    // 0x1428e7b3b: sub rax, rcx
    rax = v7673;

    // 0x1428e7b3e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5322;

    // 0x1428e7b46: add rax, rcx
    rax = v7669;

    // 0x1428e7b49: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5296;

    // 0x1428e7b50: sub rdx, rax
    rdx = v7697;

    // 0x1428e7b64: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5434;

    // 0x1428e7b6b: sub rdx, rax
    rdx = v7721;

    // 0x1428e7b6e: sub rdx, rcx
    rdx = v7723;

    // 0x1428e7b71: mov rsi, rdx
    rsi = v7731;

    // 0x1428e7b92: mov r8, qword ptr [rbp - 0x68]
    r8 = v3898;

    // 0x1428e7b9a: sub rsi, rax
    rsi = v7753;

    // 0x1428e7b9d: sub rsi, rcx
    rsi = v7766;

    // 0x1428e7ba0: mov r9, qword ptr [rbp - 0x90]
    r9 = v5650;

    // 0x1428e7ba7: sub rsi, rdx
    rsi = v7774;

    // 0x1428e7bba: add rax, r9
    rax = v7782;

    // 0x1428e7bbd: mov rsi, r9
    rsi = v7782;

    // 0x1428e7bc0: add rax, rcx
    rax = v7810;

    // 0x1428e7bc3: add rax, rdx
    rax = v7820;

    // 0x1428e7bd3: mov r9, qword ptr [rbp - 0x38]
    r9 = v4267;

    // 0x1428e7bdb: add rcx, rdi
    rcx = v7838;

    // 0x1428e7bf0: add rax, qword ptr [rbp - 0xa0]
    rax = t72;

    // 0x1428e7bff: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4799;

    // 0x1428e7c16: add rcx, rax
    rcx = v7897;

    // 0x1428e7c32: mov rax, r11
    rax = v7667;

    // 0x1428e7c39: mov r11, rcx
    r11 = v7936;

    // 0x1428e7c54: add rax, rcx
    rax = v7948;

    // 0x1428e7c5b: sub rcx, rax
    rcx = v7944;

    // 0x1428e7c68: add rdx, rcx
    rdx = v7970;

    // 0x1428e7c6f: sub rcx, rdx
    rcx = v7962;

    // 0x1428e7c7c: add rsi, rcx
    rsi = v7992;

    // 0x1428e7c84: sub rcx, rsi
    rcx = v7984;

    // 0x1428e7c91: add rdi, rcx
    rdi = v8014;

    // 0x1428e7c98: sub rcx, rdi
    rcx = v8006;

    // 0x1428e7ca5: add r8, rcx
    r8 = v8036;

    // 0x1428e7cac: mov rcx, r11
    rcx = v7940;

    // 0x1428e7caf: add rcx, r10
    rcx = v7885;

    // 0x1428e7cb2: add rcx, rax
    rcx = v8052;

    // 0x1428e7cb5: add rcx, rdx
    rcx = v8060;

    // 0x1428e7cb8: add rcx, rsi
    rcx = v8068;

    // 0x1428e7cbb: add rcx, rdi
    rcx = v8076;

    // 0x1428e7cbe: add rcx, r8
    rcx = v8084;

    // 0x1428e7cd9: pop rbp
    rbp = v2057;

    // 0x1423f2c33: mov rbp, rsp
    rbp = v8131;

    // 0x1423f2c36: sub rsp, 0x2d0
    rsp = 0x7fff001feb60;

    // 0x1423f2c3d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423f2c45: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1423f2c4d: mov r9, qword ptr [r12 + 0x198]
    r9 = v7852;

    // 0x1423f2c82: mov rdi, rsi
    rdi = v8206;

    // 0x1423f2c9c: mov rdx, rsi
    rdx = v8227;

    // 0x1423f2c9f: mov r8, rsi
    r8 = v8227;

    // 0x1423f2cb6: add rsi, rcx
    rsi = v8219;

    // 0x1423f2cc3: mov r11, r9
    r11 = v8157;

    // 0x1423f2ccd: mov rdx, rax
    rdx = v8153;

    // 0x1423f2ce7: mov r8, rdi
    r8 = v8208;

    // 0x1423f2d15: mov ecx, r10d
    rcx = t73;

    // 0x1423f2d18: and ecx, r14d
    rcx = t74;

    // 0x1423f2d1b: lea r8d, [r10 + 4]
    r8 = t75;

    // 0x1423f2d1f: and r8d, r14d
    r8 = t76;

    // 0x1423f2d22: mov r11, r10
    r11 = v8155;

    // 0x1423f2d25: shr r11, 0x1f
    r11 = t77;

    // 0x1423f2d29: mov ebx, r11d
    rbx = t78;

    // 0x1423f2d2c: and ebx, r14d
    rbx = t79;

    // 0x1423f2d32: adc r11d, 0
    r11 = t80;

    // 0x1423f2d36: mov ecx, r11d
    rcx = t80;

    // 0x1423f2d39: shl r11, 0x1f
    r11 = t81;

    // 0x1423f2d3d: or r8, r11
    r8 = t82;

    // 0x1423f2d40: and ecx, r14d
    rcx = t83;

    // 0x1423f2d43: mov r11, r10
    r11 = v8155;

    // 0x1423f2d46: shr r11, 0x3e
    r11 = t84;

    // 0x1423f2d4c: adc r11b, 0
    r11 = t85;

    // 0x1423f2d50: movzx ecx, r11b
    rcx = t86;

    // 0x1423f2d54: shl rcx, 0x3e
    rcx = t87;

    // 0x1423f2d62: and r8, r11
    r8 = t88;

    // 0x1423f2d6c: sub r8, r11
    r8 = t89;

    // 0x1423f2d6f: add r8, rcx
    r8 = t90;

    // 0x1423f2d7c: mov r14, r10
    r14 = v8155;

    // 0x1423f2d7f: xor r14, rbx
    r14 = t91;

    // 0x1423f2d82: imul r14, rbx
    r14 = t92;

    // 0x1423f2d86: mov rcx, r14
    rcx = v8520;

    // 0x1423f2d89: shr rcx, 0x3c
    rcx = t93;

    // 0x1423f2d8d: mov r11, r14
    r11 = v8520;

    // 0x1423f2d90: shr r11, 0x20
    r11 = t94;

    // 0x1423f2d94: shr r11, cl
    r11 = t95;

    // 0x1423f2d97: xor r11, r14
    r11 = t96;

    // 0x1423f2da4: mov r13, r12
    r13 = v7622;

    // 0x1423f2dae: mov r12, r10
    r12 = v8155;

    // 0x1423f2db1: xor r12, r15
    r12 = t97;

    // 0x1423f2db4: imul r12, r15
    r12 = t98;

    // 0x1423f2db8: mov rcx, r12
    rcx = v8580;

    // 0x1423f2dbb: shr rcx, 0x3c
    rcx = t99;

    // 0x1423f2dbf: mov r14, r12
    r14 = v8580;

    // 0x1423f2dc2: shr r14, 0x20
    r14 = t100;

    // 0x1423f2dc6: shr r14, cl
    r14 = t101;

    // 0x1423f2dc9: imul r11, rbx
    r11 = t102;

    // 0x1423f2dcd: xor r14, r12
    r14 = t103;

    // 0x1423f2dd0: imul r14, r15
    r14 = t104;

    // 0x1423f2dd4: xor r14, r11
    r14 = t105;

    // 0x1423f2de1: mov r15, r10
    r15 = v8155;

    // 0x1423f2de4: xor r15, rbx
    r15 = t106;

    // 0x1423f2de7: imul r15, rbx
    r15 = t107;

    // 0x1423f2deb: mov rcx, r15
    rcx = v8642;

    // 0x1423f2dee: shr rcx, 0x3c
    rcx = t108;

    // 0x1423f2df2: mov r12, r15
    r12 = v8642;

    // 0x1423f2df5: shr r12, 0x20
    r12 = t109;

    // 0x1423f2df9: shr r12, cl
    r12 = t110;

    // 0x1423f2e06: xor rcx, r14
    rcx = t111;

    // 0x1423f2e09: xor r12, r15
    r12 = t112;

    // 0x1423f2e0c: imul r12, rbx
    r12 = t113;

    // 0x1423f2e10: xor r12, r11
    r12 = t114;

    // 0x1423f2e1d: xor rbx, r12
    rbx = t115;

    // 0x1423f2e20: or rbx, rcx
    rbx = t116;

    // 0x1423f2e2d: xor r10, r14
    r10 = t117;

    // 0x1423f2e30: imul r10, r14
    r10 = t118;

    // 0x1423f2e34: mov rcx, r10
    rcx = v8723;

    // 0x1423f2e37: shr rcx, 0x3c
    rcx = t119;

    // 0x1423f2e3b: mov r15, r10
    r15 = v8723;

    // 0x1423f2e3e: shr r15, 0x20
    r15 = t120;

    // 0x1423f2e42: shr r15, cl
    r15 = t121;

    // 0x1423f2e45: xor r15, r10
    r15 = t122;

    // 0x1423f2e48: imul r15, r14
    r15 = t123;

    // 0x1423f2e4c: xor r15, r11
    r15 = t124;

    // 0x1423f2e59: xor rcx, r15
    rcx = t125;

    // 0x1423f2e5c: or rcx, rbx
    rcx = t126;

    // 0x1423f2e5f: mov rcx, qword ptr [r13 + 0x88]
    rcx = v6681;

    // 0x1423f2e6d: setne r10b
    r10 = t127;

    // 0x1423f2e71: mov r11d, ecx
    r11 = t128;

    // 0x1423f2e7e: mov r14, r11
    r14 = v8802;

    // 0x1423f2e81: xor r14, rbx
    r14 = t129;

    // 0x1423f2e84: imul r14, rbx
    r14 = t130;

    // 0x1423f2e88: mov rcx, r14
    rcx = v8815;

    // 0x1423f2e8b: shr rcx, 0x3c
    rcx = t131;

    // 0x1423f2e8f: mov r15, r14
    r15 = v8815;

    // 0x1423f2e92: shr r15, 0x20
    r15 = t132;

    // 0x1423f2e96: shr r15, cl
    r15 = t133;

    // 0x1423f2e99: xor r15, r14
    r15 = t134;

    // 0x1423f2e9c: imul r15, rbx
    r15 = t135;

    // 0x1423f2eaa: mov r12, r11
    r12 = v8802;

    // 0x1423f2ead: xor r12, r14
    r12 = t136;

    // 0x1423f2eb0: imul r12, r14
    r12 = t137;

    // 0x1423f2eb4: mov rcx, r12
    rcx = v8866;

    // 0x1423f2eb7: shr rcx, 0x3c
    rcx = t138;

    // 0x1423f2ebb: mov rbx, r12
    rbx = v8866;

    // 0x1423f2ebe: shr rbx, 0x20
    rbx = t139;

    // 0x1423f2ec2: shr rbx, cl
    rbx = t140;

    // 0x1423f2ec5: xor rbx, r12
    rbx = t141;

    // 0x1423f2ec8: imul rbx, r14
    rbx = t142;

    // 0x1423f2ecc: xor r15, rbx
    r15 = t143;

    // 0x1423f2ed9: xor r14, r15
    r14 = t144;

    // 0x1423f2ee6: mov r12, r11
    r12 = v8802;

    // 0x1423f2ee9: xor r12, r15
    r12 = t145;

    // 0x1423f2eec: imul r12, r15
    r12 = t146;

    // 0x1423f2ef0: mov rcx, r12
    rcx = v8933;

    // 0x1423f2ef3: shr rcx, 0x3c
    rcx = t147;

    // 0x1423f2ef7: mov r13, r12
    r13 = v8933;

    // 0x1423f2efa: shr r13, 0x20
    r13 = t148;

    // 0x1423f2efe: shr r13, cl
    r13 = t149;

    // 0x1423f2f01: xor r13, r12
    r13 = t150;

    // 0x1423f2f04: imul r13, r15
    r13 = t151;

    // 0x1423f2f08: xor r13, rbx
    r13 = t152;

    // 0x1423f2f15: xor r15, r13
    r15 = t153;

    // 0x1423f2f22: xor r11, r12
    r11 = t154;

    // 0x1423f2f25: imul r11, r12
    r11 = t155;

    // 0x1423f2f29: mov rcx, r11
    rcx = v8998;

    // 0x1423f2f2c: shr rcx, 0x3c
    rcx = t156;

    // 0x1423f2f30: mov r13, r11
    r13 = v8998;

    // 0x1423f2f33: shr r13, 0x20
    r13 = t157;

    // 0x1423f2f37: shr r13, cl
    r13 = t158;

    // 0x1423f2f3a: or r15, r14
    r15 = t159;

    // 0x1423f2f3d: xor r13, r11
    r13 = t160;

    // 0x1423f2f40: imul r13, r12
    r13 = t161;

    // 0x1423f2f44: xor r13, rbx
    r13 = t162;

    // 0x1423f2f51: xor rcx, r13
    rcx = t163;

    // 0x1423f2f54: or rcx, r15
    rcx = t164;

    // 0x1423f2f57: sete cl
    rcx = t165;

    // 0x1423f2f5a: lea ebx, [r10 + rcx]
    rbx = t166;

    // 0x1423f2f5e: or cl, r10b
    rcx = t167;

    // 0x1423f2f61: mov r11d, ebx
    r11 = t166;

    // 0x1423f2f64: sub r11b, cl
    r11 = t168;

    // 0x1423f2f6e: seta cl
    rcx = t169;

    // 0x1423f2f74: sbb cl, 0
    rcx = t170;

    // 0x1423f2f7a: shl cl, 5
    rcx = t171;

    // 0x1423f2f7d: mov ebx, r11d
    rbx = t172;

    // 0x1423f2f80: and bl, 0x1f
    rbx = t173;

    // 0x1423f2f83: or bl, cl
    rbx = t174;

    // 0x1423f2f85: movzx ecx, bl
    rcx = t175;

    // 0x1423f2f92: mov r11, rcx
    r11 = v9150;

    // 0x1423f2f95: mov r13, rcx
    r13 = v9150;

    // 0x1423f2f98: xor r11, r10
    r11 = t176;

    // 0x1423f2f9b: imul r11, r10
    r11 = t177;

    // 0x1423f2f9f: mov rcx, r11
    rcx = v9165;

    // 0x1423f2fa2: shr rcx, 0x3c
    rcx = t178;

    // 0x1423f2fa6: mov r12, r11
    r12 = v9165;

    // 0x1423f2fa9: shr r12, 0x20
    r12 = t179;

    // 0x1423f2fad: shr r12, cl
    r12 = t180;

    // 0x1423f2fba: mov r14, r13
    r14 = v9156;

    // 0x1423f2fbd: xor r14, rbx
    r14 = t181;

    // 0x1423f2fc0: imul r14, rbx
    r14 = t182;

    // 0x1423f2fc4: mov rcx, r14
    rcx = v9205;

    // 0x1423f2fc7: shr rcx, 0x3c
    rcx = t183;

    // 0x1423f2fcb: mov r15, r14
    r15 = v9205;

    // 0x1423f2fce: shr r15, 0x20
    r15 = t184;

    // 0x1423f2fd2: shr r15, cl
    r15 = t185;

    // 0x1423f2fd5: xor r12, r11
    r12 = t186;

    // 0x1423f2fd8: imul r12, r10
    r12 = t187;

    // 0x1423f2fdc: xor r15, r14
    r15 = t188;

    // 0x1423f2fdf: imul r15, rbx
    r15 = t189;

    // 0x1423f2fe3: xor r15, r12
    r15 = t190;

    // 0x1423f2ff3: sete r14b
    r14 = t191;

    // 0x1423f300c: mov r11, r13
    r11 = v9156;

    // 0x1423f300f: xor r11, r10
    r11 = t192;

    // 0x1423f3012: imul r11, r10
    r11 = t193;

    // 0x1423f3016: mov rcx, r11
    rcx = v9301;

    // 0x1423f3019: shr rcx, 0x3c
    rcx = t194;

    // 0x1423f301d: mov rbx, r11
    rbx = v9301;

    // 0x1423f3020: shr rbx, 0x20
    rbx = t195;

    // 0x1423f3024: shr rbx, cl
    rbx = t196;

    // 0x1423f3027: xor rbx, r11
    rbx = t197;

    // 0x1423f302a: imul rbx, r10
    rbx = t198;

    // 0x1423f302e: xor rbx, r12
    rbx = t199;

    // 0x1423f3048: sete r10b
    r10 = t200;

    // 0x1423f304c: mov r15, r10
    r15 = v9376;

    // 0x1423f3060: mov r11, r13
    r11 = v9156;

    // 0x1423f3063: xor r11, r10
    r11 = t201;

    // 0x1423f3066: imul r11, r10
    r11 = t202;

    // 0x1423f306a: mov rcx, r11
    rcx = v9402;

    // 0x1423f306d: shr rcx, 0x3c
    rcx = t203;

    // 0x1423f3071: mov rbx, r11
    rbx = v9402;

    // 0x1423f3074: shr rbx, 0x20
    rbx = t204;

    // 0x1423f3078: shr rbx, cl
    rbx = t205;

    // 0x1423f307b: xor rbx, r11
    rbx = t206;

    // 0x1423f307e: imul rbx, r10
    rbx = t207;

    // 0x1423f3082: mov ecx, r15d
    rcx = t208;

    // 0x1423f3085: and cl, r14b
    rcx = t209;

    // 0x1423f3088: xor rbx, r12
    rbx = t210;

    // 0x1423f3098: mov r10, qword ptr [rbp - 0x150]
    r10 = v7622;

    // 0x1423f309f: mov r11, qword ptr [r10]
    r11 = v6415;

    // 0x1423f30a9: mov r11, qword ptr [r10 + 8]
    r11 = v5922;

    // 0x1423f30b4: mov r11, qword ptr [r10 + 0x18]
    r11 = v6457;

    // 0x1423f30bc: mov r11, qword ptr [r10 + 0x10]
    r11 = v6449;

    // 0x1423f30c4: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2390;

    // 0x1423f30d2: mov r11, qword ptr [r10 + 0xe8]
    r11 = v6694;

    // 0x1423f30e0: mov r11, qword ptr [r10 + 0xf0]
    r11 = v6809;

    // 0x1423f30eb: mov r11, qword ptr [r10 + 0x120]
    r11 = v2057;

    // 0x1423f30f9: mov rbx, qword ptr [r10 + 0x158]
    rbx = v2059;

    // 0x1423f3100: mov r11, qword ptr [r10 + 0x168]
    r11 = v7108;

    // 0x1423f310e: mov r11, qword ptr [r10 + 0x160]
    r11 = v7551;

    // 0x1423f311c: mov r11, qword ptr [r10 + 0x170]
    r11 = v7204;

    // 0x1423f312a: mov r11, qword ptr [r10 + 0x180]
    r11 = v7614;

    // 0x1423f3138: mov r11, qword ptr [r10 + 0x178]
    r11 = v7606;

    // 0x1423f3162: movdqu xmm0, xmmword ptr [r9 + r14]
    zmm0 = 0x0;

    // 0x1423f316e: sete r9b
    r9 = t211;

    // 0x1423f3183: mov r10, qword ptr [rbp - 0x80]
    r10 = v8157;

    // 0x1423f3197: movzx ecx, cl
    rcx = t212;

    // 0x1423f319a: and ecx, r9d
    rcx = t213;

    // 0x1423f31a4: imul r8, rcx
    r8 = t214;

    // 0x1423f31a8: sub rax, r8
    rax = t215;

    // 0x1423f31b5: add rcx, rax
    rcx = t216;

    // 0x1423f31bc: add r8, r11
    r8 = t217;

    // 0x1423f31bf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8208;

    // 0x1423f31ec: movdqu xmm1, xmmword ptr [rcx + r14]
    zmm1 = 0x0;

    // 0x1423f3203: mov rdx, rbx
    rdx = v9575;

    // 0x1423f3206: and rdx, rcx
    rdx = t218;

    // 0x1423f320d: lea rax, [rbx + 0x152]
    rax = t219;

    // 0x1423f3214: and rax, rcx
    rax = t220;

    // 0x1423f3217: shr rbx, 0x25
    rbx = t221;

    // 0x1423f3222: adc ebx, 0
    rbx = t222;

    // 0x1423f3225: shl rbx, 0x25
    rbx = t223;

    // 0x1423f3229: or rbx, rax
    rbx = t224;

    // 0x1423f322c: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1423f3231: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1423f3236: sub r11, rbx
    r11 = t225;

    // 0x1423f323d: sub rbx, r14
    rbx = t226;

    // 0x1423f324c: mov rcx, r12
    rcx = v9930;

    // 0x1423f3258: mov rdx, r9
    rdx = v9941;

    // 0x1423f3266: mov rax, r12
    rax = v9930;

    // 0x1423f326d: mov rsi, r9
    rsi = v9941;

    // 0x1423f329a: mov rcx, rdx
    rcx = v10070;

    // 0x1423f329d: mov r10, rdx
    r10 = v10070;

    // 0x1423f32b2: mov rsi, r14
    rsi = v10103;

    // 0x1423f32da: mov rax, r10
    rax = v10074;

    // 0x1423f32e1: mov rcx, r14
    rcx = v10103;

    // 0x1423f3311: mov rcx, r12
    rcx = v9930;

    // 0x1423f3318: mov rdx, r9
    rdx = v9941;

    // 0x1423f333f: mov rcx, r12
    rcx = v9930;

    // 0x1423f3346: mov rsi, r9
    rsi = v9941;

    // 0x1423f33df: mov rcx, r11
    rcx = v10489;

    // 0x1423f33f0: mov rsi, rcx
    rsi = v10609;

    // 0x1423f33f3: mov r11, rcx
    r11 = v10609;

    // 0x1423f33fd: mov rcx, rsi
    rcx = v10629;

    // 0x1423f3404: mov rax, rsi
    rax = v10629;

    // 0x1423f341b: mov r10, r11
    r10 = v10620;

    // 0x1423f341e: mov r15, r11
    r15 = v10620;

    // 0x1423f3428: mov rcx, r10
    rcx = v10678;

    // 0x1423f342f: mov r11, r10
    r11 = v10678;

    // 0x1423f3451: mov rsi, r15
    rsi = v10669;

    // 0x1423f3462: mov rcx, rsi
    rcx = v10751;

    // 0x1423f3469: mov r10, rsi
    r10 = v10751;

    // 0x1423f34b3: mov rdx, r15
    rdx = v10669;

    // 0x1423f34bd: mov rcx, rdx
    rcx = v10860;

    // 0x1423f34c4: mov rsi, rdx
    rsi = v10860;

    // 0x1423f35ea: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10070;

    // 0x1423f364a: mov rcx, rdi
    rcx = v11384;

    // 0x1423f3651: mov rax, r14
    rax = v10103;

    // 0x1423f365d: mov rcx, rsi
    rcx = v11573;

    // 0x1423f3664: or r11, rcx
    r11 = v11540;

    // 0x1423f366b: mov rcx, rdi
    rcx = v11384;

    // 0x1423f3672: mov rdx, r14
    rdx = v10103;

    // 0x1423f36aa: or r11, rax
    r11 = v11696;

    // 0x1423f36ad: mov rcx, r12
    rcx = v9930;

    // 0x1423f36b4: mov rdx, r9
    rdx = v9941;

    // 0x1423f36c3: mov rcx, r10
    rcx = v11738;

    // 0x1423f36d7: or r11, rcx
    r11 = v11751;

    // 0x1423f36e1: mov rcx, r12
    rcx = v9930;

    // 0x1423f36e8: mov rsi, r9
    rsi = v9941;

    // 0x1423f3721: or r11, rax
    r11 = v11877;

    // 0x1423f3724: mov rdx, r14
    rdx = v10103;

    // 0x1423f372b: mov rcx, rdi
    rcx = v11384;

    // 0x1423f373a: mov rdx, r10
    rdx = v11919;

    // 0x1423f374e: or r11, rdx
    r11 = v11932;

    // 0x1423f3751: mov rdx, r12
    rdx = v9930;

    // 0x1423f3761: mov r15, r9
    r15 = v9941;

    // 0x1423f376d: mov rdx, r14
    rdx = v10103;

    // 0x1423f3774: mov rsi, r12
    rsi = v9930;

    // 0x1423f3782: mov rsi, rdi
    rsi = v11384;

    // 0x1423f3789: mov rdi, r9
    rdi = v9941;

    // 0x1423f37d0: or r11, rax
    r11 = v12131;

    // 0x1423f37e4: mov rcx, rsi
    rcx = v12171;

    // 0x1423f37f8: or r11, rcx
    r11 = v12184;

    // 0x1423f37ff: mov rcx, r9
    rcx = v9941;

    // 0x1423f3806: mov rdx, r12
    rdx = v9930;

    // 0x1423f383e: or r11, rax
    r11 = v12303;

    // 0x1423f384b: mov rdx, r11
    rdx = v12310;

    // 0x1423f3855: mov rcx, rdx
    rcx = v12328;

    // 0x1423f385c: mov rsi, rdx
    rsi = v12328;

    // 0x1423f386d: mov rdi, rsi
    rdi = v12364;

    // 0x1423f387e: mov rdx, r11
    rdx = v12310;

    // 0x1423f3888: mov rcx, rdx
    rcx = v12392;

    // 0x1423f388f: mov rsi, rdx
    rsi = v12392;

    // 0x1423f38bd: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v9746;

    // 0x1423f38fd: mov rsi, rdi
    rsi = v12462;

    // 0x1423f395a: mov r13, qword ptr [rbp - 0x40]
    r13 = v10070;

    // 0x1423f3a17: mov rcx, r14
    rcx = v10103;

    // 0x1423f3a1e: mov rdi, r13
    rdi = v12752;

    // 0x1423f3a21: mov rdx, r13
    rdx = v12752;

    // 0x1423f3a30: mov rcx, r9
    rcx = v13108;

    // 0x1423f3a37: or r10, rcx
    r10 = v13071;

    // 0x1423f3a41: mov rcx, r14
    rcx = v10103;

    // 0x1423f3a48: mov rsi, r13
    rsi = v12752;

    // 0x1423f3a81: or r10, rax
    r10 = v13238;

    // 0x1423f3a84: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11948;

    // 0x1423f3a93: mov rcx, rdx
    rcx = v13264;

    // 0x1423f3aa7: or r10, rcx
    r10 = v13277;

    // 0x1423f3ab6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12008;

    // 0x1423f3aed: or r10, rax
    r10 = v13367;

    // 0x1423f3b03: mov rcx, r9
    rcx = v13429;

    // 0x1423f3b17: or r10, rcx
    r10 = v13442;

    // 0x1423f3b21: mov rcx, r14
    rcx = v10103;

    // 0x1423f3b28: mov rsi, r13
    rsi = v12752;

    // 0x1423f3b61: or r10, rax
    r10 = v13548;

    // 0x1423f3b83: mov rax, rsi
    rax = v13619;

    // 0x1423f3b8a: or r10, rax
    r10 = v13584;

    // 0x1423f3b99: mov rax, r13
    rax = v12752;

    // 0x1423f3bd3: or r10, rax
    r10 = v13727;

    // 0x1423f3be0: mov rdx, r10
    rdx = v13754;

    // 0x1423f3bea: mov rcx, rdx
    rcx = v13772;

    // 0x1423f3bf1: mov r9, rdx
    r9 = v13772;

    // 0x1423f3c05: mov rdi, r10
    rdi = v13754;

    // 0x1423f3c0f: mov rcx, rdi
    rcx = v13812;

    // 0x1423f3c16: mov r8, rdi
    r8 = v13812;

    // 0x1423f3c48: mov rsi, r11
    rsi = v12310;

    // 0x1423f3c52: mov rcx, rsi
    rcx = v13890;

    // 0x1423f3c59: mov r8, rsi
    r8 = v13890;

    // 0x1423f3c6a: mov r15, qword ptr [rbp - 0x38]
    r15 = v12364;

    // 0x1423f3c88: mov r8, r10
    r8 = v13754;

    // 0x1423f3c92: mov rcx, r8
    rcx = v13959;

    // 0x1423f3c99: mov rdx, r8
    rdx = v13959;

    // 0x1423f3ca0: shr rdx, cl
    rdx = v13974;

    // 0x1423f3cad: mov r13, r9
    r13 = v13848;

    // 0x1423f3cc1: mov r9, r11
    r9 = v12310;

    // 0x1423f3ccb: mov rcx, r9
    rcx = v14030;

    // 0x1423f3cd2: mov r14, r9
    r14 = v14030;

    // 0x1423f3d0e: mov rsi, r10
    rsi = v13754;

    // 0x1423f3d18: mov rcx, rsi
    rcx = v14109;

    // 0x1423f3d1f: mov r14, rsi
    r14 = v14109;

    // 0x1423f3d43: mov rax, qword ptr [rbp - 0x140]
    rax = v10831;

    // 0x1423f3d72: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9892;

    // 0x1423f3d76: imul rcx, rax
    rcx = v14227;

    // 0x1423f3d7a: mov r8, rax
    r8 = v14225;

    // 0x1423f3d7d: add rcx, qword ptr [rbp - 0xb8]
    rcx = t227;

    // 0x1423f3d84: mov r12, qword ptr [rbp - 0x30]
    r12 = v8208;

    // 0x1423f3d90: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9575;

    // 0x1423f3d97: lea rax, [rdx + 0x14e]
    rax = t228;

    // 0x1423f3d9e: mov rdi, rbx
    rdi = v13236;

    // 0x1423f3da1: and rax, rbx
    rax = t229;

    // 0x1423f3da4: mov r15, qword ptr [rbp - 0x20]
    r15 = v9812;

    // 0x1423f3dab: mov r14, qword ptr [rbp - 0x10]
    r14 = v9839;

    // 0x1423f3daf: mov ecx, r14d
    rcx = t230;

    // 0x1423f3db2: adc ecx, 0
    rcx = t231;

    // 0x1423f3db5: shl rcx, 0x25
    rcx = t232;

    // 0x1423f3db9: or rcx, rax
    rcx = t233;

    // 0x1423f3dc3: mov r13, rbx
    r13 = v14311;

    // 0x1423f3dc6: sub r13, rcx
    r13 = t234;

    // 0x1423f3dd0: sub rcx, rax
    rcx = t235;

    // 0x1423f3dd3: imul r13, r8
    r13 = v14315;

    // 0x1423f3ddb: add r13, rcx
    r13 = t236;

    // 0x1423f3de2: lea rcx, [rdx + 0x14c]
    rcx = t237;

    // 0x1423f3de9: and rcx, rdi
    rcx = t238;

    // 0x1423f3def: mov rdx, r14
    rdx = v14283;

    // 0x1423f3df2: adc edx, 0
    rdx = t239;

    // 0x1423f3df5: shl rdx, 0x25
    rdx = t240;

    // 0x1423f3df9: or rdx, rcx
    rdx = t241;

    // 0x1423f3dfc: sub rbx, rdx
    rbx = t242;

    // 0x1423f3dff: sub rdx, rax
    rdx = t243;

    // 0x1423f3e02: mov r15, rdx
    r15 = v14410;

    // 0x1423f3e0f: mov rax, qword ptr [rbp - 0x1a0]
    rax = v9644;

    // 0x1423f3e16: mov rsi, rax
    rsi = v14422;

    // 0x1423f3e19: xor rsi, rdx
    rsi = v14420;

    // 0x1423f3e20: mov rcx, rsi
    rcx = v14433;

    // 0x1423f3e27: mov rdi, rsi
    rdi = v14433;

    // 0x1423f3e2e: shr rdi, cl
    rdi = v14448;

    // 0x1423f3e31: imul rbx, r8
    rbx = v14402;

    // 0x1423f3e35: add rbx, r15
    rbx = t244;

    // 0x1423f3e3f: mov r15, rdi
    r15 = v14481;

    // 0x1423f3e4c: mov r8, rax
    r8 = v14422;

    // 0x1423f3e4f: xor r8, rdx
    r8 = v14487;

    // 0x1423f3e56: mov rcx, r8
    rcx = v14498;

    // 0x1423f3e5d: mov rdi, r8
    rdi = v14498;

    // 0x1423f3e71: mov r9, rax
    r9 = v14422;

    // 0x1423f3e74: xor r9, rsi
    r9 = v14527;

    // 0x1423f3e7b: mov rcx, r9
    rcx = v14538;

    // 0x1423f3e82: mov r14, r9
    r14 = v14538;

    // 0x1423f3eaa: mov r9, rcx
    r9 = v14598;

    // 0x1423f3ebe: mov rsi, rax
    rsi = v14422;

    // 0x1423f3ec1: xor rsi, rdx
    rsi = v14618;

    // 0x1423f3ec8: mov rcx, rsi
    rcx = v14629;

    // 0x1423f3ecf: mov r8, rsi
    r8 = v14629;

    // 0x1423f3f2b: xor rax, rsi
    rax = v14755;

    // 0x1423f3f32: mov rcx, rax
    rcx = v14764;

    // 0x1423f3f39: mov r9, rax
    r9 = v14764;

    // 0x1423f3f6b: mov rax, rcx
    rax = v14835;

    // 0x1423f3f7f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9156;

    // 0x1423f3f86: xor rsi, rdx
    rsi = t245;

    // 0x1423f3f89: imul rsi, rdx
    rsi = t246;

    // 0x1423f3f8d: mov rcx, rsi
    rcx = v14866;

    // 0x1423f3f90: shr rcx, 0x3c
    rcx = t247;

    // 0x1423f3f94: mov rdi, rsi
    rdi = v14866;

    // 0x1423f3f97: shr rdi, 0x20
    rdi = t248;

    // 0x1423f3f9b: shr rdi, cl
    rdi = t249;

    // 0x1423f3f9e: xor rdi, rsi
    rdi = t250;

    // 0x1423f3fa1: imul rdi, rdx
    rdi = t251;

    // 0x1423f3fa5: xor rdi, qword ptr [rbp - 0x90]
    rdi = t252;

    // 0x1423f3fb7: mov rcx, rdi
    rcx = v14906;

    // 0x1423f3fba: sub rcx, r14
    rcx = v14928;

    // 0x1423f3fc7: add r9, rcx
    r9 = t253;

    // 0x1423f3fca: movzx r15d, byte ptr [rbp - 0x50]
    r15 = t254;

    // 0x1423f3fcf: shl r15, 0x20
    r15 = t255;

    // 0x1423f3fd3: add r15, qword ptr [rbp - 0x120]
    r15 = t256;

    // 0x1423f3fda: movzx ecx, byte ptr [rbp - 0x58]
    rcx = t257;

    // 0x1423f3fde: shl rcx, 0x25
    rcx = t258;

    // 0x1423f3fec: and r15, rax
    r15 = t259;

    // 0x1423f3fef: or r15, rcx
    r15 = t260;

    // 0x1423f3ffc: and r15, rax
    r15 = t261;

    // 0x1423f4009: mov rsi, r15
    rsi = v14996;

    // 0x1423f400c: xor rsi, r8
    rsi = t262;

    // 0x1423f400f: imul rsi, r8
    rsi = t263;

    // 0x1423f4013: mov rcx, rsi
    rcx = v15014;

    // 0x1423f4016: shr rcx, 0x3c
    rcx = t264;

    // 0x1423f401a: mov rdx, rsi
    rdx = v15014;

    // 0x1423f401d: shr rdx, 0x20
    rdx = t265;

    // 0x1423f4021: shr rdx, cl
    rdx = t266;

    // 0x1423f4024: xor rdx, rsi
    rdx = t267;

    // 0x1423f4031: mov r12, r15
    r12 = v14996;

    // 0x1423f4034: xor r12, rsi
    r12 = t268;

    // 0x1423f4037: imul r12, rsi
    r12 = t269;

    // 0x1423f403b: mov rcx, r12
    rcx = v15061;

    // 0x1423f403e: shr rcx, 0x3c
    rcx = t270;

    // 0x1423f4042: mov rdi, r12
    rdi = v15061;

    // 0x1423f4045: shr rdi, 0x20
    rdi = t271;

    // 0x1423f4049: shr rdi, cl
    rdi = t272;

    // 0x1423f404c: imul rdx, r8
    rdx = t273;

    // 0x1423f4050: xor rdi, r12
    rdi = t274;

    // 0x1423f4053: imul rdi, rsi
    rdi = t275;

    // 0x1423f4057: imul r9, qword ptr [rbp - 0xd0]
    r9 = t276;

    // 0x1423f405f: xor rdx, rdi
    rdx = t277;

    // 0x1423f406c: xor rax, rdx
    rax = t278;

    // 0x1423f4076: sete bl
    rbx = t279;

    // 0x1423f4086: mov rsi, r15
    rsi = v14996;

    // 0x1423f4089: xor rsi, rdx
    rsi = t280;

    // 0x1423f408c: imul rsi, rdx
    rsi = t281;

    // 0x1423f4090: mov rcx, rsi
    rcx = v15153;

    // 0x1423f4093: shr rcx, 0x3c
    rcx = t282;

    // 0x1423f4097: mov r8, rsi
    r8 = v15153;

    // 0x1423f409a: shr r8, 0x20
    r8 = t283;

    // 0x1423f409e: shr r8, cl
    r8 = t284;

    // 0x1423f40a1: xor r8, rsi
    r8 = t285;

    // 0x1423f40a4: imul r8, rdx
    r8 = t286;

    // 0x1423f40a8: xor r8, rdi
    r8 = t287;

    // 0x1423f40b7: xor rax, r8
    rax = t288;

    // 0x1423f40c1: sete cl
    rcx = t289;

    // 0x1423f40c4: mov rax, rcx
    rax = v15227;

    // 0x1423f40d8: mov rsi, r15
    rsi = v14996;

    // 0x1423f40db: xor rsi, rdx
    rsi = t290;

    // 0x1423f40de: imul rsi, rdx
    rsi = t291;

    // 0x1423f40e2: mov rcx, rsi
    rcx = v15253;

    // 0x1423f40e5: shr rcx, 0x3c
    rcx = t292;

    // 0x1423f40e9: mov r8, rsi
    r8 = v15253;

    // 0x1423f40ec: shr r8, 0x20
    r8 = t293;

    // 0x1423f40f0: shr r8, cl
    r8 = t294;

    // 0x1423f40f3: xor r8, rsi
    r8 = t295;

    // 0x1423f40f6: imul r8, rdx
    r8 = t296;

    // 0x1423f40fa: mov r12d, eax
    r12 = t297;

    // 0x1423f40fd: and r12b, bl
    r12 = t298;

    // 0x1423f4100: xor r8, rdi
    r8 = t299;

    // 0x1423f410f: xor rax, r8
    rax = t300;

    // 0x1423f4120: mov rax, qword ptr [rbp - 0x18]
    rax = v14245;

    // 0x1423f4135: sete dl
    rdx = t301;

    // 0x1423f4138: mov r13d, edx
    r13 = t302;

    // 0x1423f414b: xor r15, rax
    r15 = t303;

    // 0x1423f414e: imul r15, rax
    r15 = t304;

    // 0x1423f4152: mov rcx, r15
    rcx = v15384;

    // 0x1423f4155: shr rcx, 0x3c
    rcx = t305;

    // 0x1423f4159: mov rdx, r15
    rdx = v15384;

    // 0x1423f415c: shr rdx, 0x20
    rdx = t306;

    // 0x1423f4160: shr rdx, cl
    rdx = t307;

    // 0x1423f4163: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14696;

    // 0x1423f4171: xor rdx, r15
    rdx = t308;

    // 0x1423f4174: imul rdx, rax
    rdx = t309;

    // 0x1423f4178: xor rdx, rdi
    rdx = t310;

    // 0x1423f417b: mov rdi, rdx
    rdi = v15435;

    // 0x1423f4185: add r9, r14
    r9 = v15105;

    // 0x1423f4199: mov rcx, r10
    rcx = v15472;

    // 0x1423f41a0: mov rdx, r10
    rdx = v15472;

    // 0x1423f41ad: mov r8, rdx
    r8 = v15501;

    // 0x1423f41ba: mov r10, qword ptr [rbp - 0x128]
    r10 = v10669;

    // 0x1423f41c8: mov rcx, r10
    rcx = v15521;

    // 0x1423f41cf: mov rdx, r10
    rdx = v15521;

    // 0x1423f41f6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8157;

    // 0x1423f421a: mov rcx, r11
    rcx = v15624;

    // 0x1423f4221: mov r10, r11
    r10 = v15624;

    // 0x1423f4239: movzx ecx, r12b
    rcx = t311;

    // 0x1423f423d: and ecx, r13d
    rcx = t312;

    // 0x1423f4247: sub rdi, r9
    rdi = t313;

    // 0x1423f4254: add rdi, rdx
    rdi = t314;

    // 0x1423f4257: imul rdi, rcx
    rdi = t315;

    // 0x1423f425b: add rdi, r9
    rdi = t316;

    // 0x1423f427a: sub r8, rdi
    r8 = t317;

    // 0x1423f427d: add r8, r10
    r8 = t318;

    // 0x1423f428e: add rcx, r8
    rcx = t319;

    // 0x1423f4303: mov r13, r8
    r13 = v15981;

    // 0x1423f4322: mov r14, qword ptr [rbp - 0x20]
    r14 = v15341;

    // 0x1423f442a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8157;

    // 0x1423f4446: mov r15, rdi
    r15 = v16503;

    // 0x1423f4466: mov rdi, r10
    rdi = v16573;

    // 0x1423f4469: xor rdi, rsi
    rdi = v16580;

    // 0x1423f4470: mov rcx, rdi
    rcx = v16591;

    // 0x1423f4477: mov rax, rdi
    rax = v16591;

    // 0x1423f4492: mov rdi, r10
    rdi = v16573;

    // 0x1423f4495: xor rdi, rsi
    rdi = v16631;

    // 0x1423f449c: mov rcx, rdi
    rcx = v16642;

    // 0x1423f44a3: mov r8, rdi
    r8 = v16642;

    // 0x1423f44ce: mov r8, r10
    r8 = v16573;

    // 0x1423f44d1: xor r8, rdi
    r8 = v16698;

    // 0x1423f44d8: mov rcx, r8
    rcx = v16709;

    // 0x1423f44df: mov r9, r8
    r9 = v16709;

    // 0x1423f450a: xor r10, r8
    r10 = v16765;

    // 0x1423f4511: mov rcx, r10
    rcx = v16774;

    // 0x1423f4518: mov r9, r10
    r9 = v16774;

    // 0x1423f4556: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v15817;

    // 0x1423f455d: mov r9, qword ptr [rbp - 0x50]
    r9 = v15788;

    // 0x1423f4561: sub r9, r12
    r9 = v16887;

    // 0x1423f456e: mov r10, qword ptr [rbp - 0x68]
    r10 = v9549;

    // 0x1423f4572: mov rdi, r10
    rdi = v16899;

    // 0x1423f4575: xor rdi, rsi
    rdi = v16897;

    // 0x1423f457c: mov rcx, rdi
    rcx = v16910;

    // 0x1423f4583: mov r8, rdi
    r8 = v16910;

    // 0x1423f4597: add rdx, r9
    rdx = t320;

    // 0x1423f45ab: mov r9, r10
    r9 = v16899;

    // 0x1423f45ae: xor r9, rdi
    r9 = v16960;

    // 0x1423f45b5: mov rcx, r9
    rcx = v16971;

    // 0x1423f45bc: mov rsi, r9
    rsi = v16971;

    // 0x1423f45e7: mov r9, r10
    r9 = v16899;

    // 0x1423f45ea: mov r11, r10
    r11 = v16899;

    // 0x1423f45ed: xor r9, r8
    r9 = v17027;

    // 0x1423f45f4: mov rcx, r9
    rcx = v17040;

    // 0x1423f45fb: mov r10, r9
    r10 = v17040;

    // 0x1423f4602: shr r10, cl
    r10 = v17055;

    // 0x1423f462d: mov r10, qword ptr [rbp - 0x30]
    r10 = v8208;

    // 0x1423f464c: mov r8, r11
    r8 = v17031;

    // 0x1423f464f: xor r8, rdi
    r8 = v17156;

    // 0x1423f4656: mov rcx, r8
    rcx = v17167;

    // 0x1423f465d: mov r9, r8
    r9 = v17167;

    // 0x1423f4692: mov r8, r11
    r8 = v17031;

    // 0x1423f4695: xor r8, rdi
    r8 = v17240;

    // 0x1423f469c: mov rcx, r8
    rcx = v17251;

    // 0x1423f46a3: mov r9, r8
    r9 = v17251;

    // 0x1423f46be: mov r8, qword ptr [rbp - 0x58]
    r8 = v15724;

    // 0x1423f46c2: lea rsi, [r8 + r12]
    rsi = v17309;

    // 0x1423f46c6: add rsi, rdx
    rsi = v17311;

    // 0x1423f46c9: mov rdi, r9
    rdi = v17291;

    // 0x1423f46cc: sub rdi, rsi
    rdi = t321;

    // 0x1423f46d9: add rcx, rdi
    rcx = t322;

    // 0x1423f46ea: neg rsi
    rsi = t323;

    // 0x1423f46ed: sub rsi, rcx
    rsi = v17365;

    // 0x1423f46fa: add rdi, rsi
    rdi = t324;

    // 0x1423f46fd: mov rsi, r8
    rsi = v17309;

    // 0x1423f4700: add rsi, qword ptr [rbp - 0x1c8]
    rsi = t325;

    // 0x1423f4707: add rsi, r12
    rsi = v17393;

    // 0x1423f470a: add rsi, rdx
    rsi = v17401;

    // 0x1423f470d: add rsi, rcx
    rsi = v17409;

    // 0x1423f4710: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14233;

    // 0x1423f471e: mov r9, rcx
    r9 = v17434;

    // 0x1423f4725: add rsi, rdi
    rsi = v17417;

    // 0x1423f472c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15870;

    // 0x1423f4744: mov r8, rcx
    r8 = v17497;

    // 0x1423f474b: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v15981;

    // 0x1423f4769: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15341;

    // 0x1423f4773: mov r11, rsi
    r11 = v17557;

    // 0x1423f477a: sub rsi, rcx
    rsi = v17570;

    // 0x1423f477d: mov rdi, rdx
    rdi = v17559;

    // 0x1423f4780: sub rdi, rcx
    rdi = v17580;

    // 0x1423f4786: mov rcx, rsi
    rcx = v17572;

    // 0x1423f4789: sub rcx, r8
    rcx = v17597;

    // 0x1423f47bc: or rcx, r8
    rcx = v17682;

    // 0x1423f47db: add rsi, qword ptr [rbp - 0x110]
    rsi = v9484;

    // 0x1423f47e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8176;

    // 0x1423f47e9: or rcx, r14
    rcx = v17716;

    // 0x1423f47f1: or rcx, r9
    rcx = v17718;

    // 0x1423f47f4: or rcx, rax
    rcx = v17734;

    // 0x1423f47fe: imul rsi, rcx
    rsi = v17708;

    // 0x1423f4802: add rsi, rdx
    rsi = v17759;

    // 0x1423f4816: mov rax, qword ptr [rbp - 0x70]
    rax = v9510;

    // 0x1423f481a: mov rdi, rax
    rdi = v17784;

    // 0x1423f482b: mov r11, rax
    r11 = v17784;

    // 0x1423f4831: mov rcx, rax
    rcx = v17796;

    // 0x1423f4834: add rdx, rdi
    rdx = v17788;

    // 0x1423f4837: mov r8, qword ptr [rbp - 0x78]
    r8 = v9497;

    // 0x1423f483f: add rsi, rdx
    rsi = v17803;

    // 0x1423f4842: mov eax, dword ptr [rbp - 0x160]
    rax = t326;

    // 0x1423f4848: and al, byte ptr [rbp - 1]
    rax = t327;

    // 0x1423f484b: movzx eax, al
    rax = t328;

    // 0x1423f484e: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v15227;

    // 0x1423f4855: and edx, eax
    rdx = t329;

    // 0x1423f4857: mov rax, qword ptr [rbp - 0x200]
    rax = v14813;

    // 0x1423f4872: mov r9, rdi
    r9 = v17872;

    // 0x1423f487c: mov eax, dword ptr [rbp - 0x100]
    rax = t330;

    // 0x1423f4882: and al, byte ptr [rbp - 0x28]
    rax = t331;

    // 0x1423f4885: movzx eax, al
    rax = t332;

    // 0x1423f4888: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9376;

    // 0x1423f488f: and edi, eax
    rdi = t333;

    // 0x1423f4891: or rdi, r9
    rdi = t334;

    // 0x1423f4894: or rdi, rdx
    rdi = t335;

    // 0x1423f489e: mov rax, rdi
    rax = v17918;

    // 0x1423f48a4: mov rbx, rdx
    rbx = v17939;

    // 0x1423f48ab: or rbx, rdi
    rbx = v17945;

    // 0x1423f48b8: mov rdi, rax
    rdi = v17938;

    // 0x1423f48c9: mov r13, rax
    r13 = v17938;

    // 0x1423f48cf: add rdx, rdi
    rdx = v17960;

    // 0x1423f48d2: mov rdi, rbx
    rdi = v17949;

    // 0x1423f48d9: add rdx, rdi
    rdx = v17983;

    // 0x1423f48dc: add rax, rcx
    rax = v17801;

    // 0x1423f48f7: mov rax, r11
    rax = v17794;

    // 0x1423f490c: add rdx, r9
    rdx = v18053;

    // 0x1423f4913: add rcx, rdx
    rcx = v18068;

    // 0x1423f4933: mov rdi, rax
    rdi = v18116;

    // 0x1423f493d: mov rcx, rdi
    rcx = v18129;

    // 0x1423f4944: mov rdx, rdi
    rdx = v18129;

    // 0x1423f4958: mov r11, rax
    r11 = v18116;

    // 0x1423f4962: mov rcx, r11
    rcx = v18169;

    // 0x1423f4969: mov r14, r11
    r14 = v18169;

    // 0x1423f499b: mov r9, rax
    r9 = v18116;

    // 0x1423f49a5: mov rcx, r9
    rcx = v18247;

    // 0x1423f49ac: mov r11, r9
    r11 = v18247;

    // 0x1423f49e1: mov rcx, rax
    rcx = v18319;

    // 0x1423f49e8: mov r9, rax
    r9 = v18319;

    // 0x1423f4a0c: mov r10, r15
    r10 = v16547;

    // 0x1423f4a37: mov rdi, rdx
    rdi = v18416;

    // 0x1423f4a41: mov rcx, rdi
    rcx = v18429;

    // 0x1423f4a48: mov r9, rdi
    r9 = v18429;

    // 0x1423f4a63: mov r11, rdx
    r11 = v18416;

    // 0x1423f4a6d: mov rcx, r11
    rcx = v18480;

    // 0x1423f4a74: mov rsi, r11
    rsi = v18480;

    // 0x1423f4a9f: mov r11, rdx
    r11 = v18416;

    // 0x1423f4aa9: mov rcx, r11
    rcx = v18547;

    // 0x1423f4ab0: mov r14, r11
    r14 = v18547;

    // 0x1423f4ae2: mov rcx, rdx
    rcx = v18612;

    // 0x1423f4ae9: mov r14, rdx
    r14 = v18612;

    // 0x1423f4b3d: mov rdi, rax
    rdi = v18733;

    // 0x1423f4b47: mov rcx, rdi
    rcx = v18746;

    // 0x1423f4b4e: mov rdx, rdi
    rdx = v18746;

    // 0x1423f4b62: mov r14, rax
    r14 = v18733;

    // 0x1423f4b6c: mov rcx, r14
    rcx = v18786;

    // 0x1423f4b73: mov r15, r14
    r15 = v18786;

    // 0x1423f4ba5: mov r9, rax
    r9 = v18733;

    // 0x1423f4baf: mov rcx, r9
    rcx = v18864;

    // 0x1423f4bb6: mov r14, r9
    r14 = v18864;

    // 0x1423f4beb: mov rcx, rax
    rcx = v18936;

    // 0x1423f4bf2: mov r9, rax
    r9 = v18936;

    // 0x1423f4c29: mov r11, r8
    r11 = v19024;

    // 0x1423f4c36: mov r8, qword ptr [rbp - 0x220]
    r8 = v12627;

    // 0x1423f4c3d: mov rsi, r8
    rsi = v19036;

    // 0x1423f4c47: mov rcx, rsi
    rcx = v19047;

    // 0x1423f4c4e: mov rax, rsi
    rax = v19047;

    // 0x1423f4c65: mov r9, r8
    r9 = v19036;

    // 0x1423f4c6f: mov rcx, r9
    rcx = v19094;

    // 0x1423f4c76: mov rsi, r9
    rsi = v19094;

    // 0x1423f4c98: mov rdi, r8
    rdi = v19036;

    // 0x1423f4ca2: mov rcx, rdi
    rcx = v19156;

    // 0x1423f4ca9: mov r9, rdi
    r9 = v19156;

    // 0x1423f4ceb: mov rcx, r8
    rcx = v19237;

    // 0x1423f4cf2: mov rdi, r8
    rdi = v19237;

    // 0x1423f4d68: or r9, r11
    r9 = v19391;

    // 0x1423f4d75: mov rax, r9
    rax = v19398;

    // 0x1423f4d7b: mov r8, rax
    r8 = v19409;

    // 0x1423f4da4: mov rdi, r13
    rdi = v17966;

    // 0x1423f4da7: mov rax, r13
    rax = v17966;

    // 0x1423f4dad: mov rsi, rax
    rsi = v19452;

    // 0x1423f4db0: mov r13, rdx
    r13 = v19453;

    // 0x1423f4db7: add r13, r12
    r13 = v19461;

    // 0x1423f4dba: add r13, rbx
    r13 = v19444;

    // 0x1423f4dbd: mov rax, qword ptr [rbp - 0x20]
    rax = v18037;

    // 0x1423f4dc1: add rax, rsi
    rax = v19457;

    // 0x1423f4dc8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18080;

    // 0x1423f4dd3: add r8, rax
    r8 = v19414;

    // 0x1423f4ddd: adc r14, rcx
    r14 = v19434;

    // 0x1423f4deb: mov rbx, r14
    rbx = v19542;

    // 0x1423f4df2: mov rdi, r8
    rdi = v19523;

    // 0x1423f4df9: mov r10, qword ptr [rbp - 0x10]
    r10 = v17995;

    // 0x1423f4dfd: add r10, rdi
    r10 = v19571;

    // 0x1423f4e00: mov r12, qword ptr [rbp - 0xe0]
    r12 = v18014;

    // 0x1423f4e26: mov rax, r9
    rax = v19398;

    // 0x1423f4e2c: mov r9, rax
    r9 = v19609;

    // 0x1423f4e35: mov r8, rdi
    r8 = v19571;

    // 0x1423f4e41: sbb r11, rbx
    r11 = v19642;

    // 0x1423f4e44: add r9, qword ptr [rbp - 0x20]
    r9 = v19614;

    // 0x1423f4e48: adc r15, qword ptr [rbp - 0x28]
    r15 = v19624;

    // 0x1423f4e4c: sub r9, rdi
    r9 = v19652;

    // 0x1423f4e4f: sbb r15, rbx
    r15 = v19660;

    // 0x1423f4e52: mov rax, qword ptr [rbp - 0x18]
    rax = v17125;

    // 0x1423f4e5e: add r10, r9
    r10 = v19690;

    // 0x1423f4e68: mov rax, qword ptr [rbp - 0x70]
    rax = v9510;

    // 0x1423f4e79: add rdx, qword ptr [rbp - 0x100]
    rdx = v18053;

    // 0x1423f4e80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9497;

    // 0x1423f4e88: add rcx, rdx
    rcx = v19730;

    // 0x1423f4e8b: sub rsi, rdi
    rsi = v19457;

    // 0x1423f4e8e: sbb r13, rbx
    r13 = v19473;

    // 0x1423f4e91: add rsi, rax
    rsi = v19725;

    // 0x1423f4e97: sub rsi, r9
    rsi = v19768;

    // 0x1423f4e9a: sbb r13, r15
    r13 = v19776;

    // 0x1423f4e9d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v17343;

    // 0x1423f4ea9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19694;

    // 0x1423f4ead: add rcx, rsi
    rcx = v19806;

    // 0x1423f4eb3: mov rax, qword ptr [rbp - 0x40]
    rax = v14233;

    // 0x1423f4eba: sub r8, r9
    r8 = v19634;

    // 0x1423f4ebd: sbb r11, r15
    r11 = v19644;

    // 0x1423f4ec0: add r8, qword ptr [rbp - 0xf0]
    r8 = v19523;

    // 0x1423f4ec7: adc r11, r14
    r11 = v19542;

    // 0x1423f4eca: sub r8, rsi
    r8 = v19853;

    // 0x1423f4ecd: sbb r11, r13
    r11 = v19861;

    // 0x1423f4edc: add r8, rcx
    r8 = v19812;

    // 0x1423f4ef4: imul rax, qword ptr [rbp - 0xa0]
    rax = v19942;

    // 0x1423f4f09: imul rcx, qword ptr [rbp - 0x260]
    rcx = v8786;

    // 0x1423f4f23: mov r8, qword ptr [rbp - 0x250]
    r8 = v9536;

    // 0x1423f4f2a: imul rdx, r8
    rdx = t336;

    // 0x1423f4f2e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9706;

    // 0x1423f4f35: mov r9, qword ptr [rbp - 0xe8]
    r9 = v17872;

    // 0x1423f4f3c: or r9, rdi
    r9 = t337;

    // 0x1423f4f3f: or r9, qword ptr [rbp - 0x90]
    r9 = t338;

    // 0x1423f4f46: imul r9, r8
    r9 = t339;

    // 0x1423f4f54: mov rax, r9
    rax = v20001;

    // 0x1423f4f57: mov r10, r9
    r10 = v20001;

    // 0x1423f4f5a: imul rax, rsi
    rax = t340;

    // 0x1423f4f5e: add rax, rdx
    rax = t341;

    // 0x1423f4f61: imul r10, rcx
    r10 = t342;

    // 0x1423f4f6f: imul r9, r8
    r9 = t343;

    // 0x1423f4f73: imul r8, rsi
    r8 = t344;

    // 0x1423f4f77: add r9, r10
    r9 = t345;

    // 0x1423f4f7a: add r8, r10
    r8 = t346;

    // 0x1423f4f7d: mov rcx, r9
    rcx = v20037;

    // 0x1423f4f80: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15762;

    // 0x1423f4f8b: sub r8, rcx
    r8 = v20045;

    // 0x1423f4f8e: mov r10, qword ptr [rbp - 0x18]
    r10 = v17125;

    // 0x1423f4f92: mov rdx, r10
    rdx = v20069;

    // 0x1423f4f95: mov r11, rbx
    r11 = v19800;

    // 0x1423f4f98: or rdx, rbx
    rdx = v19800;

    // 0x1423f4f9f: add rax, rcx
    rax = v20015;

    // 0x1423f4fa2: sub r9, rcx
    r9 = v20037;

    // 0x1423f4fa5: add rax, rdx
    rax = v20086;

    // 0x1423f4fa8: sub r9, rdx
    r9 = v20094;

    // 0x1423f4fab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17434;

    // 0x1423f4fb3: add r9, rax
    r9 = v20102;

    // 0x1423f4fba: mov r8, qword ptr [rbp - 0x208]
    r8 = v15319;

    // 0x1423f4fc1: or r8, qword ptr [rbp - 0x218]
    r8 = t347;

    // 0x1423f4fc8: or r11, rsi
    r11 = v20055;

    // 0x1423f4fcb: mov r15, qword ptr [rbp - 0xb8]
    r15 = v14835;

    // 0x1423f4fd5: or eax, edi
    rax = t213;

    // 0x1423f4fd9: or r8, qword ptr [rbp - 0x210]
    r8 = t348;

    // 0x1423f4fe0: setne dl
    rdx = t349;

    // 0x1423f4fe3: and edx, eax
    rdx = t350;

    // 0x1423f4fe5: or r11, rcx
    r11 = v20118;

    // 0x1423f4fe8: or r11, r10
    r11 = v20069;

    // 0x1423f4feb: or rdx, r11
    rdx = v20187;

    // 0x1423f4ff8: imul rax, rdx
    rax = t351;

    // 0x1423f5006: add rcx, rax
    rcx = t352;

    // 0x1423f501c: imul rax, rdx
    rax = t353;

    // 0x1423f502a: add rcx, rax
    rcx = t354;

    // 0x1423f502d: imul rcx, qword ptr [rbp - 0x258]
    rcx = t355;

    // 0x1423f503c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v9644;

    // 0x1423f5045: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v9575;

    // 0x1423f504f: lea edx, [rcx + r13]
    rdx = t356;

    // 0x1423f5053: mov r9d, edx
    r9 = t356;

    // 0x1423f5056: sub edx, eax
    rdx = t356;

    // 0x1423f5058: mov eax, r13d
    rax = t357;

    // 0x1423f5060: and eax, esi
    rax = t358;

    // 0x1423f5062: and r9d, esi
    r9 = t359;

    // 0x1423f5065: and edx, esi
    rdx = t360;

    // 0x1423f5067: mov rdi, r13
    rdi = v20281;

    // 0x1423f506a: shr rdi, 0x1f
    rdi = t361;

    // 0x1423f506e: mov ebx, edi
    rbx = t362;

    // 0x1423f5070: and ebx, esi
    rbx = t363;

    // 0x1423f5078: mov r8, rcx
    r8 = v20277;

    // 0x1423f507f: lea r10d, [r8 + rdi]
    r10 = t364;

    // 0x1423f5097: add r10d, esi
    r10 = t364;

    // 0x1423f509a: mov r14d, r10d
    r14 = t364;

    // 0x1423f509d: and r14d, r12d
    r14 = t365;

    // 0x1423f50a0: sub r10d, edi
    r10 = t364;

    // 0x1423f50a3: sub r10d, eax
    r10 = t364;

    // 0x1423f50a6: and r12d, r10d
    r12 = t366;

    // 0x1423f50a9: shl r10, 0x1f
    r10 = t367;

    // 0x1423f50ad: or rdx, r10
    rdx = t368;

    // 0x1423f50b0: mov r10, r13
    r10 = v20281;

    // 0x1423f50b3: shr r10, 0x3e
    r10 = t369;

    // 0x1423f50c4: seta bl
    rbx = t370;

    // 0x1423f50de: seta bl
    rbx = t370;

    // 0x1423f50ef: add cl, r10b
    rcx = t371;

    // 0x1423f50f2: add cl, sil
    rcx = t371;

    // 0x1423f50ff: and rdx, rsi
    rdx = t372;

    // 0x1423f510a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8157;

    // 0x1423f5114: add cl, al
    rcx = t371;

    // 0x1423f5116: movzx eax, cl
    rax = t373;

    // 0x1423f5119: shl rax, 0x3e
    rax = t374;

    // 0x1423f511d: or rdx, rax
    rdx = t375;

    // 0x1423f512a: imul rax, rdx
    rax = t376;

    // 0x1423f5138: imul rsi, rdx
    rsi = t377;

    // 0x1423f5146: imul rcx, rdx
    rcx = t378;

    // 0x1423f515c: add rdi, rax
    rdi = v20653;

    // 0x1423f516d: add rsi, rax
    rsi = v20659;

    // 0x1423f5170: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t379;

    // 0x1423f5178: add rdi, rsi
    rdi = t380;

    // 0x1423f517b: sub rax, rsi
    rax = t381;

    // 0x1423f517e: mov rdx, rcx
    rdx = v20665;

    // 0x1423f5181: add rdx, r13
    rdx = t382;

    // 0x1423f5184: add rdx, rax
    rdx = t383;

    // 0x1423f5187: imul rax, qword ptr [rbp - 0x90]
    rax = t384;

    // 0x1423f518f: add rdi, rax
    rdi = t385;

    // 0x1423f5192: sub rdx, rax
    rdx = t386;

    // 0x1423f5199: add rdx, rdi
    rdx = v20743;

    // 0x1423f51aa: or rsi, qword ptr [rbp - 0xf8]
    rsi = v20782;

    // 0x1423f51cd: mov r8, rax
    r8 = v20808;

    // 0x1423f51d0: xor r8, rdi
    r8 = v20810;

    // 0x1423f51d7: mov rcx, r8
    rcx = v20821;

    // 0x1423f51de: mov rdx, r8
    rdx = v20821;

    // 0x1423f51f5: mov r10, rax
    r10 = v20808;

    // 0x1423f51f8: xor r10, r9
    r10 = v20857;

    // 0x1423f51ff: mov rcx, r10
    rcx = v20868;

    // 0x1423f5206: mov r8, r10
    r8 = v20868;

    // 0x1423f5228: mov r9, rax
    r9 = v20808;

    // 0x1423f522b: xor r9, rdi
    r9 = v20919;

    // 0x1423f5232: mov rcx, r9
    rcx = v20930;

    // 0x1423f5239: mov r10, r9
    r10 = v20930;

    // 0x1423f5267: or r8, rcx
    r8 = v20961;

    // 0x1423f5274: xor rax, rdi
    rax = v21002;

    // 0x1423f527b: mov rcx, rax
    rcx = v21011;

    // 0x1423f5282: mov r9, rax
    r9 = v21011;

    // 0x1423f52a3: movabs r12, 0xfffffffffffff
    r12 = 0xfffffffffffff;

    // 0x1423f52ad: mov rdx, rsi
    rdx = v20784;

    // 0x1423f52b0: and rdx, r12
    rdx = 0xfffff00000000;

    // 0x1423f52b3: or rax, r8
    rax = v20995;

    // 0x1423f52b6: sete bl
    rbx = t387;

    // 0x1423f52d6: mov r10, r8
    r10 = v21104;

    // 0x1423f52d9: xor r10, rax
    r10 = v21106;

    // 0x1423f52e0: mov rcx, r10
    rcx = v21117;

    // 0x1423f52e7: mov r9, r10
    r9 = v21117;

    // 0x1423f5302: mov r10, r8
    r10 = v21104;

    // 0x1423f5305: xor r10, rax
    r10 = v21157;

    // 0x1423f530c: mov rcx, r10
    rcx = v21168;

    // 0x1423f5313: mov r11, r10
    r11 = v21168;

    // 0x1423f5331: mov r14, r8
    r14 = v21104;

    // 0x1423f5334: xor r14, rax
    r14 = v21215;

    // 0x1423f533b: mov rcx, r14
    rcx = v21226;

    // 0x1423f5342: mov r10, r14
    r10 = v21226;

    // 0x1423f5356: xor r15, r11
    r15 = 0x0;

    // 0x1423f536d: xor r8, rax
    r8 = v21282;

    // 0x1423f5374: mov rcx, r8
    rcx = v21291;

    // 0x1423f537b: mov r11, r8
    r11 = v21291;

    // 0x1423f5382: shr r11, cl
    r11 = v21306;

    // 0x1423f5392: or rcx, r15
    rcx = v21257;

    // 0x1423f53ac: neg bl
    rbx = t388;

    // 0x1423f53b1: or rax, rcx
    rax = v21329;

    // 0x1423f53b8: mov rax, qword ptr [rbp - 0x228]
    rax = v13734;

    // 0x1423f53da: mov r11, r9
    r11 = v21411;

    // 0x1423f53dd: xor r11, rax
    r11 = v21413;

    // 0x1423f53e4: mov rcx, r11
    rcx = v21424;

    // 0x1423f53eb: mov r14, r11
    r14 = v21424;

    // 0x1423f540d: mov r11, r9
    r11 = v21411;

    // 0x1423f5410: xor r11, rax
    r11 = v21474;

    // 0x1423f5417: mov rcx, r11
    rcx = v21485;

    // 0x1423f541e: mov r10, r11
    r10 = v21485;

    // 0x1423f5449: mov rbx, r9
    rbx = v21411;

    // 0x1423f544c: xor rbx, rax
    rbx = v21541;

    // 0x1423f5453: mov rcx, rbx
    rcx = v21552;

    // 0x1423f545a: mov r14, rbx
    r14 = v21552;

    // 0x1423f5485: xor r9, rax
    r9 = v21608;

    // 0x1423f548c: mov rcx, r9
    rcx = v21617;

    // 0x1423f5493: mov r14, r9
    r14 = v21617;

    // 0x1423f549d: or rbx, r11
    rbx = v21534;

    // 0x1423f54b9: or rax, rbx
    rax = v21646;

    // 0x1423f54cd: mov rax, qword ptr [rbp - 0x238]
    rax = v13555;

    // 0x1423f54eb: mov rax, r9
    rax = v21737;

    // 0x1423f54ee: xor rax, rbx
    rax = v21739;

    // 0x1423f54f5: mov rcx, rax
    rcx = v21750;

    // 0x1423f54fc: mov r11, rax
    r11 = v21750;

    // 0x1423f5513: mov r14, r9
    r14 = v21737;

    // 0x1423f5516: xor r14, rax
    r14 = v21786;

    // 0x1423f551d: mov rcx, r14
    rcx = v21797;

    // 0x1423f5524: mov r10, r14
    r10 = v21797;

    // 0x1423f5546: mov rbx, r9
    rbx = v21737;

    // 0x1423f5549: xor rbx, rax
    rbx = v21848;

    // 0x1423f5550: mov rcx, rbx
    rcx = v21859;

    // 0x1423f5557: mov r14, rbx
    r14 = v21859;

    // 0x1423f555e: shr r14, cl
    r14 = v21874;

    // 0x1423f5585: or r11, rcx
    r11 = v21890;

    // 0x1423f5592: xor r9, rax
    r9 = v21931;

    // 0x1423f5599: mov rcx, r9
    rcx = v21940;

    // 0x1423f55a0: mov rbx, r9
    rbx = v21940;

    // 0x1423f55c3: or rax, r11
    rax = v21924;

    // 0x1423f55ea: mov r11, r9
    r11 = v22053;

    // 0x1423f55ed: xor r11, rdi
    r11 = v21002;

    // 0x1423f55f4: mov rcx, r11
    rcx = v22064;

    // 0x1423f55fb: mov r10, r11
    r10 = v22064;

    // 0x1423f560f: mov rbx, r9
    rbx = v22053;

    // 0x1423f5612: xor rbx, rax
    rbx = v22093;

    // 0x1423f5619: mov rcx, rbx
    rcx = v22104;

    // 0x1423f5620: mov r14, rbx
    r14 = v22104;

    // 0x1423f5652: mov r11, r9
    r11 = v22053;

    // 0x1423f5655: xor r11, rdi
    r11 = v22171;

    // 0x1423f565c: mov rcx, r11
    rcx = v22182;

    // 0x1423f5663: mov rbx, r11
    rbx = v22182;

    // 0x1423f5684: or rdi, rax
    rdi = v22164;

    // 0x1423f5691: xor r9, rax
    r9 = v22245;

    // 0x1423f5698: mov rcx, r9
    rcx = v22254;

    // 0x1423f569f: mov r11, r9
    r11 = v22254;

    // 0x1423f56c3: or rax, rdi
    rax = v22238;

    // 0x1423f56ca: mov rax, qword ptr [rbp - 0x268]
    rax = v11674;

    // 0x1423f56ea: mov r11, rdi
    r11 = v22351;

    // 0x1423f56ed: xor r11, rax
    r11 = v22353;

    // 0x1423f56f4: mov rcx, r11
    rcx = v22364;

    // 0x1423f56fb: mov r9, r11
    r9 = v22364;

    // 0x1423f571d: mov r10, rdi
    r10 = v22351;

    // 0x1423f5720: xor r10, rax
    r10 = v22418;

    // 0x1423f5727: mov rcx, r10
    rcx = v22429;

    // 0x1423f572e: mov r11, r10
    r11 = v22429;

    // 0x1423f574c: mov rbx, rdi
    rbx = v22351;

    // 0x1423f574f: xor rbx, rax
    rbx = v22476;

    // 0x1423f5756: mov rcx, rbx
    rcx = v22487;

    // 0x1423f575d: mov r10, rbx
    r10 = v22487;

    // 0x1423f5788: xor rdi, rax
    rdi = v22543;

    // 0x1423f578f: mov rcx, rdi
    rcx = v22552;

    // 0x1423f5796: mov r11, rdi
    r11 = v22552;

    // 0x1423f57ad: or rcx, r14
    rcx = v22518;

    // 0x1423f57ca: or rax, rcx
    rax = v22590;

    // 0x1423f57d1: mov rax, qword ptr [rbp - 0x240]
    rax = v13216;

    // 0x1423f57e1: mov rcx, rax
    rcx = v22649;

    // 0x1423f57f5: and r8, rax
    r8 = v22674;

    // 0x1423f5805: mov r10, rdi
    r10 = v22683;

    // 0x1423f5808: xor r10, rax
    r10 = v22685;

    // 0x1423f580f: mov rcx, r10
    rcx = v22696;

    // 0x1423f5816: mov r11, r10
    r11 = v22696;

    // 0x1423f5834: mov r10, rdi
    r10 = v22683;

    // 0x1423f5837: xor r10, rax
    r10 = v22743;

    // 0x1423f583e: mov rcx, r10
    rcx = v22754;

    // 0x1423f5845: mov r9, r10
    r9 = v22754;

    // 0x1423f5870: mov r11, rdi
    r11 = v22683;

    // 0x1423f5873: xor r11, rax
    r11 = v22810;

    // 0x1423f587a: mov rcx, r11
    rcx = v22821;

    // 0x1423f5881: mov rbx, r11
    rbx = v22821;

    // 0x1423f58ac: xor rdi, rax
    rdi = v22877;

    // 0x1423f58b3: mov rcx, rdi
    rcx = v22886;

    // 0x1423f58ba: mov rbx, rdi
    rbx = v22886;

    // 0x1423f58c4: or r11, r10
    r11 = v22803;

    // 0x1423f58e0: or rax, r11
    rax = v22915;

    // 0x1423f58f0: and r8, rax
    r8 = v22965;

    // 0x1423f5905: mov rax, qword ptr [rbp - 0x278]
    rax = v12109;

    // 0x1423f5923: mov r10, r9
    r10 = v23024;

    // 0x1423f5926: xor r10, rax
    r10 = v23026;

    // 0x1423f592d: mov rcx, r10
    rcx = v23037;

    // 0x1423f5934: mov r11, r10
    r11 = v23037;

    // 0x1423f593e: mov r13, rdi
    r13 = v22998;

    // 0x1423f5941: sub rdi, r8
    rdi = 0xfffff00000000;

    // 0x1423f5955: mov r10, r9
    r10 = v23024;

    // 0x1423f5958: xor r10, rax
    r10 = v23087;

    // 0x1423f595f: mov rcx, r10
    rcx = v23098;

    // 0x1423f5966: mov r8, r10
    r8 = v23098;

    // 0x1423f5984: xor r10, r11
    r10 = 0x0;

    // 0x1423f5991: mov r11, r9
    r11 = v23024;

    // 0x1423f5994: xor r11, rax
    r11 = v23154;

    // 0x1423f599b: mov rcx, r11
    rcx = v23165;

    // 0x1423f59a2: mov r14, r11
    r14 = v23165;

    // 0x1423f59cd: xor r9, rax
    r9 = v23221;

    // 0x1423f59d0: imul r9, rax
    r9 = 0xd158902283fe20b9;

    // 0x1423f59d4: mov rcx, r9
    rcx = v23230;

    // 0x1423f59db: mov r14, r9
    r14 = v23230;

    // 0x1423f59e5: or r11, r10
    r11 = v23147;

    // 0x1423f59ef: xor r14, r8
    r14 = 0xcabbab89b31630ac;

    // 0x1423f59ff: neg bl
    rbx = 0xff;

    // 0x1423f5a01: and r13, r12
    r13 = 0xffffeffffffff;

    // 0x1423f5a06: or rax, r11
    rax = v23259;

    // 0x1423f5a10: and r8d, 0xf
    r8 = 0xf;

    // 0x1423f5a14: shl ecx, 4
    rcx = 0x10;

    // 0x1403ed06e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed073;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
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
    *(uint8_t*)0x7fff001fee97 = t403;
    *(uint8_t*)0x7fff001fee96 = t404;
    *(uint8_t*)0x7fff001fee95 = t405;
    *(uint8_t*)0x7fff001fee94 = t406;
    *(uint8_t*)0x7fff001fee93 = t407;
    *(uint8_t*)0x7fff001fee92 = t408;
    *(uint8_t*)0x7fff001fee91 = t409;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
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
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t431;
    *(uint8_t*)0x7fff001fef3e = t432;
    *(uint8_t*)0x7fff001fef3d = t433;
    *(uint8_t*)0x7fff001fef3c = t434;
    *(uint8_t*)0x7fff001fef3b = t435;
    *(uint8_t*)0x7fff001fef3a = t436;
    *(uint8_t*)0x7fff001fef39 = t437;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t438;
    *(uint8_t*)0x7fff001fef46 = t439;
    *(uint8_t*)0x7fff001fef45 = t440;
    *(uint8_t*)0x7fff001fef44 = t441;
    *(uint8_t*)0x7fff001fef43 = t442;
    *(uint8_t*)0x7fff001fef42 = t443;
    *(uint8_t*)0x7fff001fef41 = t444;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t445;
    *(uint8_t*)0x7fff001fef66 = t446;
    *(uint8_t*)0x7fff001fef65 = t447;
    *(uint8_t*)0x7fff001fef64 = t448;
    *(uint8_t*)0x7fff001fef63 = t449;
    *(uint8_t*)0x7fff001fef62 = t450;
    *(uint8_t*)0x7fff001fef61 = t451;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t452;
    *(uint8_t*)0x7fff001fef96 = t453;
    *(uint8_t*)0x7fff001fef95 = t454;
    *(uint8_t*)0x7fff001fef94 = t455;
    *(uint8_t*)0x7fff001fef93 = t456;
    *(uint8_t*)0x7fff001fef92 = t457;
    *(uint8_t*)0x7fff001fef91 = t458;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t459;
    *(uint8_t*)0x7fff001fef9e = t460;
    *(uint8_t*)0x7fff001fef9d = t461;
    *(uint8_t*)0x7fff001fef9c = t462;
    *(uint8_t*)0x7fff001fef9b = t463;
    *(uint8_t*)0x7fff001fef9a = t464;
    *(uint8_t*)0x7fff001fef99 = t465;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t466;
    *(uint8_t*)0x7fff001fefb6 = t467;
    *(uint8_t*)0x7fff001fefb5 = t468;
    *(uint8_t*)0x7fff001fefb4 = t469;
    *(uint8_t*)0x7fff001fefb3 = t470;
    *(uint8_t*)0x7fff001fefb2 = t471;
    *(uint8_t*)0x7fff001fefb1 = t472;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ed07d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000f170: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000f181: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428e6ab2: push rbp
    *(uint8_t*)0x7fff001fee37 = t445;
    *(uint8_t*)0x7fff001fee36 = t446;
    *(uint8_t*)0x7fff001fee35 = t447;
    *(uint8_t*)0x7fff001fee34 = t448;
    *(uint8_t*)0x7fff001fee33 = t449;
    *(uint8_t*)0x7fff001fee32 = t450;
    *(uint8_t*)0x7fff001fee31 = t451;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428e6ac5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1428e6ae5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf8d38ddf0b27bd37;

    // 0x1428e6aeb: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2826;

    // 0x1428e6afe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf8d38ddf0b27bd38;

    // 0x1428e6b38: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2858;

    // 0x1428e6b46: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb9b02c4997fb1715;

    // 0x1428e6b5d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb9b02c4997fb1716;

    // 0x1428e6b9d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f3eb9c16f3d808e;

    // 0x1428e6ba6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3017;

    // 0x1428e6c1b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3147;

    // 0x1428e6c2f: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3034;

    // 0x1428e6c5f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3231;

    // 0x1428e6c6d: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v3258;

    // 0x1428e6c77: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3085;

    // 0x1428e6c90: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3309;

    // 0x1428e6ce0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3411;

    // 0x1428e6cea: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3429;

    // 0x1428e6d51: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1428e6d6e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x47ac2723c3488a64;

    // 0x1428e6d84: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3501;

    // 0x1428e6dad: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3546;

    // 0x1428e6dbe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc131d1719ca2ff64;

    // 0x1428e6e02: cmp r11, rax
    *(bytes<0>*)<sym> = 0x49b189c1c8a15756;

    // 0x1428e6e55: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1428e6e77: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3898;

    // 0x1428e6e95: cmp r12, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x1428e6ead: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t474;
    *(uint8_t*)0x7fff001fed5e = t475;
    *(uint8_t*)0x7fff001fed5d = t476;
    *(uint8_t*)0x7fff001fed5c = t477;
    *(uint8_t*)0x7fff001fed5b = t478;
    *(uint8_t*)0x7fff001fed5a = t479;
    *(uint8_t*)0x7fff001fed59 = t480;
    *(uint64_t*)0x7fff001fed58 = v3765;

    // 0x1428e6ed9: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t481;
    *(uint8_t*)0x7fff001feda6 = t482;
    *(uint8_t*)0x7fff001feda5 = t483;
    *(uint8_t*)0x7fff001feda4 = t484;
    *(uint8_t*)0x7fff001feda3 = t485;
    *(uint8_t*)0x7fff001feda2 = t486;
    *(uint8_t*)0x7fff001feda1 = t487;
    *(uint64_t*)0x7fff001feda0 = v3934;

    // 0x1428e6eea: cmp rax, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x1428e6f2c: cmp rsi, rax
    *(bytes<0>*)<sym> = t489;

    // 0x1428e6f48: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v3563;

    // 0x1428e6f59: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4160;

    // 0x1428e6f64: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4180;

    // 0x1428e6f6e: movzx edx, bl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1428e6f77: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4216;

    // 0x1428e6f86: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4245;

    // 0x1428e6f96: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4269;

    // 0x1428e6fb1: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v4297;

    // 0x1428e6fcb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4267;

    // 0x1428e6fd2: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4122;

    // 0x1428e6fff: movzx eax, r8b
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1428e700a: or eax, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x1428e7013: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4417;

    // 0x1428e701d: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v4437;

    // 0x1428e7054: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4508;

    // 0x1428e7061: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t495;
    *(uint8_t*)0x7fff001fecee = t496;
    *(uint8_t*)0x7fff001feced = t497;
    *(uint8_t*)0x7fff001fecec = t498;
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint64_t*)0x7fff001fece8 = v4528;

    // 0x1428e7075: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4545;

    // 0x1428e7089: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v4566;

    // 0x1428e7098: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v4587;

    // 0x1428e70b2: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4618;

    // 0x1428e70cc: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4663;

    // 0x1428e714d: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4771;

    // 0x1428e7165: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4799;

    // 0x1428e717c: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4822;

    // 0x1428e7262: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t502;
    *(uint8_t*)0x7fff001fed16 = t503;
    *(uint8_t*)0x7fff001fed15 = t504;
    *(uint8_t*)0x7fff001fed14 = t505;
    *(uint8_t*)0x7fff001fed13 = t506;
    *(uint8_t*)0x7fff001fed12 = t507;
    *(uint8_t*)0x7fff001fed11 = t508;
    *(uint64_t*)0x7fff001fed10 = v5079;

    // 0x1428e7271: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t509;
    *(uint8_t*)0x7fff001fed1e = t510;
    *(uint8_t*)0x7fff001fed1d = t511;
    *(uint8_t*)0x7fff001fed1c = t512;
    *(uint8_t*)0x7fff001fed1b = t513;
    *(uint8_t*)0x7fff001fed1a = t514;
    *(uint8_t*)0x7fff001fed19 = t515;
    *(uint64_t*)0x7fff001fed18 = v5094;

    // 0x1428e727b: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5109;

    // 0x1428e72d1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8dca32657d12ad88;

    // 0x1428e72e1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5225;

    // 0x1428e731f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x80;
    *(uint8_t*)0x7fff001fed86 = 0x67;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x9;
    *(uint8_t*)0x7fff001fed83 = 0x48;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0x84;
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x1428e7393: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5434;

    // 0x1428e73a7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4293;

    // 0x1428e741d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v5586;

    // 0x1428e7447: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5650;

    // 0x1428e746c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5693;

    // 0x1428e74b4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5322;

    // 0x1428e7603: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6165;

    // 0x1428e7612: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t523;
    *(uint8_t*)0x7fff001fed3e = t524;
    *(uint8_t*)0x7fff001fed3d = t525;
    *(uint8_t*)0x7fff001fed3c = t526;
    *(uint8_t*)0x7fff001fed3b = t527;
    *(uint8_t*)0x7fff001fed3a = t528;
    *(uint8_t*)0x7fff001fed39 = t529;
    *(uint64_t*)0x7fff001fed38 = v6178;

    // 0x1428e7621: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6191;

    // 0x1428e7630: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v6204;

    // 0x1428e763f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t530;
    *(uint8_t*)0x7fff001fedc6 = t531;
    *(uint8_t*)0x7fff001fedc5 = t532;
    *(uint8_t*)0x7fff001fedc4 = t533;
    *(uint8_t*)0x7fff001fedc3 = t534;
    *(uint8_t*)0x7fff001fedc2 = t535;
    *(uint8_t*)0x7fff001fedc1 = t536;
    *(uint64_t*)0x7fff001fedc0 = v6217;

    // 0x1428e764b: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6230;

    // 0x1428e7657: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6243;

    // 0x1428e766d: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6260;

    // 0x1428e76cf: mov qword ptr [rdx + rdi], r15
    *(uint64_t*)0x7fff001fed40 = v6370;

    // 0x1428e76e3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x6c;
    *(uint8_t*)0x7fff001fee43 = 0x9f;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v6415;

    // 0x1428e76e7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
    *(uint64_t*)0x7fff001fee48 = v5922;

    // 0x1428e76fe: mov qword ptr [r12 + 0x10], r10
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6449;

    // 0x1428e7703: mov qword ptr [r12 + 0x18], r11
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6457;

    // 0x1428e777d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t544;
    *(uint8_t*)0x7fff001fee76 = t545;
    *(uint8_t*)0x7fff001fee75 = t546;
    *(uint8_t*)0x7fff001fee74 = t547;
    *(uint8_t*)0x7fff001fee73 = t548;
    *(uint8_t*)0x7fff001fee72 = t549;
    *(uint8_t*)0x7fff001fee71 = t550;
    *(uint64_t*)0x7fff001fee70 = v6594;

    // 0x1428e7789: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t551;
    *(uint8_t*)0x7fff001fee96 = t552;
    *(uint8_t*)0x7fff001fee95 = t553;
    *(uint8_t*)0x7fff001fee94 = t554;
    *(uint8_t*)0x7fff001fee93 = t555;
    *(uint8_t*)0x7fff001fee92 = t556;
    *(uint8_t*)0x7fff001fee91 = t557;
    *(uint64_t*)0x7fff001fee90 = v6613;

    // 0x1428e77b7: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6649;

    // 0x1428e77bc: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v6636;

    // 0x1428e77c8: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t558;
    *(uint8_t*)0x7fff001feece = t559;
    *(uint8_t*)0x7fff001feecd = t560;
    *(uint8_t*)0x7fff001feecc = t561;
    *(uint8_t*)0x7fff001feecb = t562;
    *(uint8_t*)0x7fff001feeca = t563;
    *(uint8_t*)0x7fff001feec9 = t564;
    *(uint64_t*)0x7fff001feec8 = v6681;

    // 0x1428e77d7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t565;
    *(uint8_t*)0x7fff001fef2e = t566;
    *(uint8_t*)0x7fff001fef2d = t567;
    *(uint8_t*)0x7fff001fef2c = t568;
    *(uint8_t*)0x7fff001fef2b = t569;
    *(uint8_t*)0x7fff001fef2a = t570;
    *(uint8_t*)0x7fff001fef29 = t571;
    *(uint64_t*)0x7fff001fef28 = v6694;

    // 0x1428e7854: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6809;

    // 0x1428e7955: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7089;

    // 0x1428e795c: mov qword ptr [r15 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t572;
    *(uint8_t*)0x7fff001fef3e = t573;
    *(uint8_t*)0x7fff001fef3d = t574;
    *(uint8_t*)0x7fff001fef3c = t575;
    *(uint8_t*)0x7fff001fef3b = t576;
    *(uint8_t*)0x7fff001fef3a = t577;
    *(uint8_t*)0x7fff001fef39 = t578;
    *(uint64_t*)0x7fff001fef38 = v6897;

    // 0x1428e7a65: mov qword ptr [rsi + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7108;

    // 0x1428e7ad8: mov qword ptr [rdx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7551;

    // 0x1428e7b00: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v7204;

    // 0x1428e7b07: mov qword ptr [rdx + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7614;

    // 0x1428e7b0e: mov qword ptr [rdx + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7606;

    // 0x1428e7bde: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0x98;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x58;
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x1e;
    *(uint64_t*)0x7fff001fefd8 = v7852;

    // 0x1428e7c19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0xa6;
    *(uint64_t*)0x7fff001fefe0 = v7905;

    // 0x1423f2c32: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v8126;

    // 0x1423f2c61: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbf696e8870dc3753;

    // 0x1423f2c68: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8176;

    // 0x1423f2c7b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbf696e8870dc3754;

    // 0x1423f2cc6: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8157;

    // 0x1423f2cea: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8208;

    // 0x1423f2d15: mov ecx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1423f2d18: and ecx, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x1423f2d1b: lea r8d, [r10 + 4]
    *(bytes<0>*)<sym> = t595;

    // 0x1423f2d1f: and r8d, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x1423f2d29: mov ebx, r11d
    *(bytes<0>*)<sym> = t597;

    // 0x1423f2d2c: and ebx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x1423f2d2f: cmp r8d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1423f2d32: adc r11d, 0
    *(bytes<0>*)<sym> = t600;

    // 0x1423f2d40: and ecx, r14d
    *(bytes<0>*)<sym> = t601;

    // 0x1423f2d4a: cmp ecx, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1423f2d50: movzx ecx, r11b
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1423f2da7: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v7622;

    // 0x1423f2e66: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t605;
    *(uint8_t*)0x7fff001febd6 = t606;
    *(uint8_t*)0x7fff001febd5 = t607;
    *(uint8_t*)0x7fff001febd4 = t608;
    *(uint8_t*)0x7fff001febd3 = t609;
    *(uint8_t*)0x7fff001febd2 = t610;
    *(uint8_t*)0x7fff001febd1 = t611;
    *(uint64_t*)0x7fff001febd0 = v8786;

    // 0x1423f2e71: mov r11d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1423f2f5a: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t613;

    // 0x1423f2f6b: cmp r10b, bl
    *(bytes<0>*)<sym> = t614;

    // 0x1423f2f71: cmp bl, r11b
    *(bytes<0>*)<sym> = t615;

    // 0x1423f2f7d: mov ebx, r11d
    *(bytes<0>*)<sym> = t616;

    // 0x1423f2f85: movzx ecx, bl
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x1423f2ff0: cmp r15, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x1423f3005: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t620;
    *(uint8_t*)0x7fff001fed9e = t621;
    *(uint8_t*)0x7fff001fed9d = t622;
    *(uint8_t*)0x7fff001fed9c = t623;
    *(uint8_t*)0x7fff001fed9b = t624;
    *(uint8_t*)0x7fff001fed9a = t625;
    *(uint8_t*)0x7fff001fed99 = t626;
    *(uint64_t*)0x7fff001fed98 = v9156;

    // 0x1423f3031: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t627;
    *(uint8_t*)0x7fff001feda6 = t628;
    *(uint8_t*)0x7fff001feda5 = t629;
    *(uint8_t*)0x7fff001feda4 = t630;
    *(uint8_t*)0x7fff001feda3 = t631;
    *(uint8_t*)0x7fff001feda2 = t632;
    *(uint8_t*)0x7fff001feda1 = t633;
    *(uint64_t*)0x7fff001feda0 = v9241;

    // 0x1423f3045: cmp rbx, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x1423f304f: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v9376;

    // 0x1423f3082: mov ecx, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x1423f3095: cmp rbx, r10
    *(bytes<0>*)<sym> = t636;

    // 0x1423f30a2: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x38;
    *(uint8_t*)0x7fff001fec6e = 0x72;
    *(uint8_t*)0x7fff001fec6d = 0xf;
    *(uint8_t*)0x7fff001fec6c = 0x6c;
    *(uint8_t*)0x7fff001fec6b = 0x9f;
    *(uint8_t*)0x7fff001fec6a = 0xc;
    *(uint8_t*)0x7fff001fec69 = 0xcd;
    *(uint64_t*)0x7fff001fec68 = v9471;

    // 0x1423f30ad: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t637;
    *(uint8_t*)0x7fff001fed26 = t638;
    *(uint8_t*)0x7fff001fed25 = t639;
    *(uint8_t*)0x7fff001fed24 = t640;
    *(uint8_t*)0x7fff001fed23 = t641;
    *(uint8_t*)0x7fff001fed22 = t642;
    *(uint8_t*)0x7fff001fed21 = t643;
    *(uint64_t*)0x7fff001fed20 = v9484;

    // 0x1423f30b8: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v9497;

    // 0x1423f30c0: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9510;

    // 0x1423f30cb: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x40;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x3d;
    *(uint64_t*)0x7fff001feb68 = v9523;

    // 0x1423f30d9: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = t644;
    *(uint8_t*)0x7fff001febe6 = t645;
    *(uint8_t*)0x7fff001febe5 = t646;
    *(uint8_t*)0x7fff001febe4 = t647;
    *(uint8_t*)0x7fff001febe3 = t648;
    *(uint8_t*)0x7fff001febe2 = t649;
    *(uint8_t*)0x7fff001febe1 = t650;
    *(uint64_t*)0x7fff001febe0 = v9536;

    // 0x1423f30e7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9549;

    // 0x1423f30f2: mov qword ptr [rbp - 0x258], r11
    *(uint8_t*)0x7fff001febdf = t651;
    *(uint8_t*)0x7fff001febde = t652;
    *(uint8_t*)0x7fff001febdd = t653;
    *(uint8_t*)0x7fff001febdc = t654;
    *(uint8_t*)0x7fff001febdb = t655;
    *(uint8_t*)0x7fff001febda = t656;
    *(uint8_t*)0x7fff001febd9 = t657;
    *(uint64_t*)0x7fff001febd8 = v9562;

    // 0x1423f3107: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v9577;

    // 0x1423f3115: mov qword ptr [rbp - 0x2b8], r11
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9590;

    // 0x1423f3123: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t658;
    *(uint8_t*)0x7fff001fecde = t659;
    *(uint8_t*)0x7fff001fecdd = t660;
    *(uint8_t*)0x7fff001fecdc = t661;
    *(uint8_t*)0x7fff001fecdb = t662;
    *(uint8_t*)0x7fff001fecda = t663;
    *(uint8_t*)0x7fff001fecd9 = t664;
    *(uint64_t*)0x7fff001fecd8 = v9603;

    // 0x1423f3131: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9616;

    // 0x1423f313f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9629;

    // 0x1423f3154: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9644;

    // 0x1423f3172: mov dword ptr [rbp - 0x100], r9d
    *(uint32_t*)0x7fff001fed30 = t665;

    // 0x1423f3197: movzx ecx, cl
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x1423f319a: and ecx, r9d
    *(bytes<0>*)<sym> = t668;

    // 0x1423f319d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t669;
    *(uint8_t*)0x7fff001fed66 = t670;
    *(uint8_t*)0x7fff001fed65 = t671;
    *(uint8_t*)0x7fff001fed64 = t672;
    *(uint8_t*)0x7fff001fed63 = t673;
    *(uint8_t*)0x7fff001fed62 = t674;
    *(uint8_t*)0x7fff001fed61 = t675;
    *(uint64_t*)0x7fff001fed60 = v9706;

    // 0x1423f31fc: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t676;
    *(uint8_t*)0x7fff001fec8e = t677;
    *(uint8_t*)0x7fff001fec8d = t678;
    *(uint8_t*)0x7fff001fec8c = t679;
    *(uint8_t*)0x7fff001fec8b = t680;
    *(uint8_t*)0x7fff001fec8a = t681;
    *(uint8_t*)0x7fff001fec89 = t682;
    *(uint64_t*)0x7fff001fec88 = v9575;

    // 0x1423f3209: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t683;
    *(uint8_t*)0x7fff001fee16 = t684;
    *(uint8_t*)0x7fff001fee15 = t685;
    *(uint8_t*)0x7fff001fee14 = t686;
    *(uint8_t*)0x7fff001fee13 = t687;
    *(uint8_t*)0x7fff001fee12 = t688;
    *(uint8_t*)0x7fff001fee11 = t689;
    *(uint64_t*)0x7fff001fee10 = v9812;

    // 0x1423f321b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t690;
    *(uint8_t*)0x7fff001fee26 = t691;
    *(uint8_t*)0x7fff001fee25 = t692;
    *(uint8_t*)0x7fff001fee24 = t693;
    *(uint8_t*)0x7fff001fee23 = t694;
    *(uint8_t*)0x7fff001fee22 = t695;
    *(uint8_t*)0x7fff001fee21 = t696;
    *(uint64_t*)0x7fff001fee20 = v9839;

    // 0x1423f321f: cmp rax, rdx
    *(bytes<0>*)<sym> = t697;

    // 0x1423f3222: adc ebx, 0
    *(bytes<0>*)<sym> = t698;

    // 0x1423f3239: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t699;
    *(uint8_t*)0x7fff001fee1e = t700;
    *(uint8_t*)0x7fff001fee1d = t701;
    *(uint8_t*)0x7fff001fee1c = t702;
    *(uint8_t*)0x7fff001fee1b = t703;
    *(uint8_t*)0x7fff001fee1a = t704;
    *(uint8_t*)0x7fff001fee19 = t705;
    *(uint64_t*)0x7fff001fee18 = v9892;

    // 0x1423f3240: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t706;
    *(uint8_t*)0x7fff001fed7e = t707;
    *(uint8_t*)0x7fff001fed7d = t708;
    *(uint8_t*)0x7fff001fed7c = t709;
    *(uint8_t*)0x7fff001fed7b = t710;
    *(uint8_t*)0x7fff001fed7a = t711;
    *(uint8_t*)0x7fff001fed79 = t712;
    *(uint64_t*)0x7fff001fed78 = v9911;

    // 0x1423f3283: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f328c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f32a0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10070;

    // 0x1423f32d0: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10148;

    // 0x1423f32eb: mov dword ptr [rbp - 0x184], ebx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1423f32f1: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f32f5: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f32fd: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1423f334d: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3357: mov dword ptr [rbp - 0x194], r10d
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1423f335e: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3367: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1423f33bb: mov dword ptr [rbp - 0xc8], r10d
    *(uint32_t*)0x7fff001fed68 = 0x7;

    // 0x1423f33c2: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f33c8: cmp r8b, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f33d1: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x3;

    // 0x1423f3454: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v10669;

    // 0x1423f3480: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v10782;

    // 0x1423f3491: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v10718;

    // 0x1423f34a2: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v10831;

    // 0x1423f34e5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10909;

    // 0x1423f3507: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3510: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3542: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v11086;

    // 0x1423f355c: mov dword ptr [rbp - 0x18c], r10d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1423f3563: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3568: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3570: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1423f358a: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9746;

    // 0x1423f35c5: mov dword ptr [rbp - 0xf8], r10d
    *(uint32_t*)0x7fff001fed38 = 0x6;

    // 0x1423f35cc: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f35d2: cmp r8b, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f35db: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x3f;

    // 0x1423f3622: mov dword ptr [rbp - 0x174], ebx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1423f3628: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f362d: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3636: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1423f367d: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11624;

    // 0x1423f3684: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f368a: cmp r8b, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3692: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11674;

    // 0x1423f36ef: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f36f9: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11821;

    // 0x1423f3700: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3709: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11855;

    // 0x1423f3758: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v11948;

    // 0x1423f377b: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v12008;

    // 0x1423f3790: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v12037;

    // 0x1423f3797: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f37a8: mov qword ptr [rbp - 0x280], r10
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12075;

    // 0x1423f37af: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f37b8: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v12109;

    // 0x1423f3811: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v12231;

    // 0x1423f3818: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f381e: cmp r8b, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3826: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12281;

    // 0x1423f3870: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12364;

    // 0x1423f38ad: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7e95e81b34465cce;

    // 0x1423f38de: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f38e2: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f38f6: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v9762;

    // 0x1423f3917: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12627;

    // 0x1423f3930: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x9;

    // 0x1423f3933: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3938: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3948: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x30;
    *(uint32_t*)0x7fff001feccc = 0x30;

    // 0x1423f399d: cmp r8b, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f39a6: mov dword ptr [rbp - 0x16c], edi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1423f39ac: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f39bd: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1423f39ed: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1423f39f3: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f39f9: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3a0b: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1423f3a4f: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3a59: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13182;

    // 0x1423f3a60: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3a69: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v13216;

    // 0x1423f3ab3: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3ac6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13331;

    // 0x1423f3acd: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3ae2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13374;

    // 0x1423f3b2f: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3b39: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13512;

    // 0x1423f3b40: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3b56: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13555;

    // 0x1423f3b9f: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1423f3ba9: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13691;

    // 0x1423f3bb0: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3bc8: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v13734;

    // 0x1423f3cb0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x40;
    *(uint8_t*)0x7fff001fed5d = 0xd4;
    *(uint8_t*)0x7fff001fed5c = 0x9e;
    *(uint64_t*)0x7fff001fed58 = v13848;

    // 0x1423f3cfd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6fcacd3804f05837;

    // 0x1423f3d8c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14245;

    // 0x1423f3da8: cmp rax, r15
    *(bytes<0>*)<sym> = t713;

    // 0x1423f3daf: mov ecx, r14d
    *(bytes<0>*)<sym> = t714;

    // 0x1423f3db2: adc ecx, 0
    *(bytes<0>*)<sym> = t715;

    // 0x1423f3dd7: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v14233;

    // 0x1423f3dec: cmp rcx, r15
    *(bytes<0>*)<sym> = t716;

    // 0x1423f3df2: adc edx, 0
    *(bytes<0>*)<sym> = t717;

    // 0x1423f3ead: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v14598;

    // 0x1423f3ef0: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v14678;

    // 0x1423f3efb: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v14696;

    // 0x1423f3f05: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x23;
    *(uint8_t*)0x7fff001fecee = 0x26;
    *(uint8_t*)0x7fff001feced = 0xa1;
    *(uint8_t*)0x7fff001fecec = 0x95;
    *(uint8_t*)0x7fff001feceb = 0xa7;
    *(uint8_t*)0x7fff001fecea = 0x7;
    *(uint8_t*)0x7fff001fece9 = 0x7b;
    *(uint64_t*)0x7fff001fece8 = v14711;

    // 0x1423f3f5a: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x62;
    *(uint8_t*)0x7fff001fec36 = 0x30;
    *(uint8_t*)0x7fff001fec35 = 0x80;
    *(uint8_t*)0x7fff001fec34 = 0xec;
    *(uint8_t*)0x7fff001fec33 = 0xcb;
    *(uint8_t*)0x7fff001fec32 = 0x91;
    *(uint8_t*)0x7fff001fec31 = 0x1a;
    *(uint64_t*)0x7fff001fec30 = v14813;

    // 0x1423f3f6e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14835;

    // 0x1423f3fac: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t718;
    *(uint8_t*)0x7fff001fecf6 = t719;
    *(uint8_t*)0x7fff001fecf5 = t720;
    *(uint8_t*)0x7fff001fecf4 = t721;
    *(uint8_t*)0x7fff001fecf3 = t722;
    *(uint8_t*)0x7fff001fecf2 = t723;
    *(uint8_t*)0x7fff001fecf1 = t724;
    *(uint64_t*)0x7fff001fecf0 = v14906;

    // 0x1423f3fca: movzx r15d, byte ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x1423f3fda: movzx ecx, byte ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1423f406f: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t729;
    *(uint8_t*)0x7fff001fec1e = t730;
    *(uint8_t*)0x7fff001fec1d = t731;
    *(uint8_t*)0x7fff001fec1c = t732;
    *(uint8_t*)0x7fff001fec1b = t733;
    *(uint8_t*)0x7fff001fec1a = t734;
    *(uint8_t*)0x7fff001fec19 = t735;
    *(uint64_t*)0x7fff001fec18 = v15118;

    // 0x1423f4079: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t736;
    *(uint8_t*)0x7fff001fee2f = t736;

    // 0x1423f40ba: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t737;
    *(uint8_t*)0x7fff001fec26 = t738;
    *(uint8_t*)0x7fff001fec25 = t739;
    *(uint8_t*)0x7fff001fec24 = t740;
    *(uint8_t*)0x7fff001fec23 = t741;
    *(uint8_t*)0x7fff001fec22 = t742;
    *(uint8_t*)0x7fff001fec21 = t743;
    *(uint64_t*)0x7fff001fec20 = v15209;

    // 0x1423f40c7: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v15227;

    // 0x1423f40fa: mov r12d, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1423f4112: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t745;
    *(uint8_t*)0x7fff001fec2e = t746;
    *(uint8_t*)0x7fff001fec2d = t747;
    *(uint8_t*)0x7fff001fec2c = t748;
    *(uint8_t*)0x7fff001fec2b = t749;
    *(uint8_t*)0x7fff001fec2a = t750;
    *(uint8_t*)0x7fff001fec29 = t751;
    *(uint64_t*)0x7fff001fec28 = v15319;

    // 0x1423f4128: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15341;

    // 0x1423f4138: mov r13d, edx
    *(bytes<0>*)<sym> = t752;

    // 0x1423f413b: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = t752;

    // 0x1423f416e: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1423f417e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t753;
    *(uint8_t*)0x7fff001fedae = t754;
    *(uint8_t*)0x7fff001fedad = t755;
    *(uint8_t*)0x7fff001fedac = t756;
    *(uint8_t*)0x7fff001fedab = t757;
    *(uint8_t*)0x7fff001fedaa = t758;
    *(uint8_t*)0x7fff001feda9 = t759;
    *(uint64_t*)0x7fff001feda8 = v15435;

    // 0x1423f41e4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xd;
    *(uint8_t*)0x7fff001fed0e = 0x4a;
    *(uint8_t*)0x7fff001fed0d = 0x7e;
    *(uint8_t*)0x7fff001fed0c = 0xc8;
    *(uint8_t*)0x7fff001fed0b = 0x2e;
    *(uint8_t*)0x7fff001fed0a = 0x72;
    *(uint8_t*)0x7fff001fed09 = 0x7e;
    *(uint64_t*)0x7fff001fed08 = v15554;

    // 0x1423f4239: movzx ecx, r12b
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x1423f423d: and ecx, r13d
    *(bytes<0>*)<sym> = t762;

    // 0x1423f4240: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t763;
    *(uint8_t*)0x7fff001feda6 = t764;
    *(uint8_t*)0x7fff001feda5 = t765;
    *(uint8_t*)0x7fff001feda4 = t766;
    *(uint8_t*)0x7fff001feda3 = t767;
    *(uint8_t*)0x7fff001feda2 = t768;
    *(uint8_t*)0x7fff001feda1 = t769;
    *(uint64_t*)0x7fff001feda0 = v15684;

    // 0x1423f425e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t770;
    *(uint8_t*)0x7fff001fedde = t771;
    *(uint8_t*)0x7fff001feddd = t772;
    *(uint8_t*)0x7fff001feddc = t773;
    *(uint8_t*)0x7fff001feddb = t774;
    *(uint8_t*)0x7fff001fedda = t775;
    *(uint8_t*)0x7fff001fedd9 = t776;
    *(uint64_t*)0x7fff001fedd8 = v15724;

    // 0x1423f4267: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x57;
    *(uint8_t*)0x7fff001fed16 = 0x7b;
    *(uint8_t*)0x7fff001fed15 = 0x33;
    *(uint8_t*)0x7fff001fed14 = 0x76;
    *(uint8_t*)0x7fff001fed13 = 0xcf;
    *(uint8_t*)0x7fff001fed12 = 0x74;
    *(uint8_t*)0x7fff001fed11 = 0x67;
    *(uint64_t*)0x7fff001fed10 = v15745;

    // 0x1423f4273: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15762;

    // 0x1423f4280: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t777;
    *(uint8_t*)0x7fff001fede6 = t778;
    *(uint8_t*)0x7fff001fede5 = t779;
    *(uint8_t*)0x7fff001fede4 = t780;
    *(uint8_t*)0x7fff001fede3 = t781;
    *(uint8_t*)0x7fff001fede2 = t782;
    *(uint8_t*)0x7fff001fede1 = t783;
    *(uint64_t*)0x7fff001fede0 = v15788;

    // 0x1423f4295: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v15817;

    // 0x1423f42b6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15870;

    // 0x1423f42bf: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f42e3: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1423f42ee: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1423f42ff: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4306: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v15981;

    // 0x1423f4313: mov dword ptr [rbp - 0x15c], ecx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1423f4355: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1423f4367: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4380: test r13w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f439b: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43a5: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43bb: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43d1: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43d7: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4409: cmp dx, di
    *(bytes<0>*)<sym> = 0x31d;

    // 0x1423f4419: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4433: cmp cx, si
    *(bytes<0>*)<sym> = 0xfc4;

    // 0x1423f4634: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17125;

    // 0x1423f4681: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x99737f2a91568685;

    // 0x1423f46b7: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x75;
    *(uint8_t*)0x7fff001fed1e = 0x1c;
    *(uint8_t*)0x7fff001fed1d = 0x18;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0xe5;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v17291;

    // 0x1423f46e6: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17343;

    // 0x1423f4721: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17434;

    // 0x1423f4728: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t784;
    *(uint8_t*)0x7fff001fedde = t785;
    *(uint8_t*)0x7fff001feddd = t786;
    *(uint8_t*)0x7fff001feddc = t787;
    *(uint8_t*)0x7fff001feddb = t788;
    *(uint8_t*)0x7fff001fedda = t789;
    *(uint8_t*)0x7fff001fedd9 = t790;
    *(uint64_t*)0x7fff001fedd8 = v17453;

    // 0x1423f4747: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17497;

    // 0x1423f478f: cmp rdi, rsi
    *(bytes<0>*)<sym> = v17582;

    // 0x1423f4798: cmp rcx, rsi
    *(bytes<0>*)<sym> = v17599;

    // 0x1423f479e: cmp rdx, r11
    *(bytes<0>*)<sym> = v17559;

    // 0x1423f47a5: cmp rdx, rdi
    *(bytes<0>*)<sym> = v17559;

    // 0x1423f47f7: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v17741;

    // 0x1423f4805: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t791;
    *(uint8_t*)0x7fff001fed26 = t792;
    *(uint8_t*)0x7fff001fed25 = t793;
    *(uint8_t*)0x7fff001fed24 = t794;
    *(uint8_t*)0x7fff001fed23 = t795;
    *(uint8_t*)0x7fff001fed22 = t796;
    *(uint8_t*)0x7fff001fed21 = t797;
    *(uint64_t*)0x7fff001fed20 = v17763;

    // 0x1423f4842: mov eax, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t752;

    // 0x1423f484b: movzx eax, al
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x1423f4855: and edx, eax
    *(bytes<0>*)<sym> = t800;

    // 0x1423f4875: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17872;

    // 0x1423f487c: mov eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t665;

    // 0x1423f4885: movzx eax, al
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x1423f488f: and edi, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1423f4897: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t804;
    *(uint8_t*)0x7fff001fed8e = t805;
    *(uint8_t*)0x7fff001fed8d = t806;
    *(uint8_t*)0x7fff001fed8c = t807;
    *(uint8_t*)0x7fff001fed8b = t808;
    *(uint8_t*)0x7fff001fed8a = t809;
    *(uint8_t*)0x7fff001fed89 = t810;
    *(uint64_t*)0x7fff001fed88 = v17918;

    // 0x1423f48df: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17995;

    // 0x1423f48e6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18014;

    // 0x1423f48fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18037;

    // 0x1423f4905: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18053;

    // 0x1423f4916: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18080;

    // 0x1423f4a12: mov byte ptr [rbp - 0x5c], cl
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x1423f4d29: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19325;

    // 0x1423f4d3d: mov qword ptr [rbp - 0xc8], 0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = 0x0;

    // 0x1423f4dc4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19483;

    // 0x1423f4dcf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19504;

    // 0x1423f4dd6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0xaf;
    *(uint8_t*)0x7fff001fed45 = 0x4f;
    *(uint8_t*)0x7fff001fed44 = 0x61;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19523;

    // 0x1423f4de4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19550;

    // 0x1423f4e61: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v19694;

    // 0x1423f4ed0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19830;

    // 0x1423f4edf: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19904;

    // 0x1423f4ee6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19923;

    // 0x1423f4f11: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t811;
    *(uint8_t*)0x7fff001fee06 = t812;
    *(uint8_t*)0x7fff001fee05 = t813;
    *(uint8_t*)0x7fff001fee04 = t814;
    *(uint8_t*)0x7fff001fee03 = t815;
    *(uint8_t*)0x7fff001fee02 = t816;
    *(uint8_t*)0x7fff001fee01 = t817;
    *(uint64_t*)0x7fff001fee00 = v19958;

    // 0x1423f4fb6: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t818;
    *(uint8_t*)0x7fff001fee26 = t819;
    *(uint8_t*)0x7fff001fee25 = t820;
    *(uint8_t*)0x7fff001fee24 = t821;
    *(uint8_t*)0x7fff001fee23 = t822;
    *(uint8_t*)0x7fff001fee22 = t823;
    *(uint8_t*)0x7fff001fee21 = t824;
    *(uint64_t*)0x7fff001fee20 = v20124;

    // 0x1423f4fe3: and edx, eax
    *(bytes<0>*)<sym> = t825;

    // 0x1423f500e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20231;

    // 0x1423f5035: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t826;
    *(uint8_t*)0x7fff001fed96 = t827;
    *(uint8_t*)0x7fff001fed95 = t828;
    *(uint8_t*)0x7fff001fed94 = t829;
    *(uint8_t*)0x7fff001fed93 = t830;
    *(uint8_t*)0x7fff001fed92 = t831;
    *(uint8_t*)0x7fff001fed91 = t832;
    *(uint64_t*)0x7fff001fed90 = v20262;

    // 0x1423f504f: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t833;

    // 0x1423f5058: mov eax, r13d
    *(bytes<0>*)<sym> = t833;

    // 0x1423f5060: and eax, esi
    *(bytes<0>*)<sym> = t834;

    // 0x1423f5062: and r9d, esi
    *(bytes<0>*)<sym> = t835;

    // 0x1423f5065: and edx, esi
    *(bytes<0>*)<sym> = t835;

    // 0x1423f506e: mov ebx, edi
    *(bytes<0>*)<sym> = t836;

    // 0x1423f5070: and ebx, esi
    *(bytes<0>*)<sym> = t837;

    // 0x1423f507f: lea r10d, [r8 + rdi]
    *(bytes<0>*)<sym> = t836;

    // 0x1423f5088: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f5091: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f509d: and r14d, r12d
    *(bytes<0>*)<sym> = t838;

    // 0x1423f50a6: and r12d, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x1423f50c1: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50ca: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50db: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50e5: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f5116: movzx eax, cl
    *(bytes<0>*)<sym> = t840;
    *(bytes<0>*)<sym> = t841;

    // 0x1423f519c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t842;
    *(uint8_t*)0x7fff001fedb6 = t843;
    *(uint8_t*)0x7fff001fedb5 = t844;
    *(uint8_t*)0x7fff001fedb4 = t845;
    *(uint8_t*)0x7fff001fedb3 = t846;
    *(uint8_t*)0x7fff001fedb2 = t847;
    *(uint8_t*)0x7fff001fedb1 = t848;
    *(uint64_t*)0x7fff001fedb0 = v20763;
```
