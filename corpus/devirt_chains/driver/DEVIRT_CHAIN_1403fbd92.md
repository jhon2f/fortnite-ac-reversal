# Devirtualized pseudocode — chain driver_1403fbd92

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fbd92` |
| seed | `0xccca826a3706f41c` |
| insns_emulated | `1495` |
| expected_insns | `1434` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403dac3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1302 |
| raw mem_writes | 1774 |
| stmts after lifting | 3076 |
| constant-only writes before fold | 1415 |
| constant-only writes after fold  | 1415 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 993 |
| CSE duplicate RHS avoided | 25 |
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
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3166 + v3050)
    t2 = (v3207 - v3157)
    t3 = (v3215 - v3184)
    t4 = (v3252 + v3273)
    t5 = (v3345 + v3022)
    t6 = (v3360 & v3358)
    t7 = (v3369 >> 0x29)
    t8 = zext<?>(v3386)
    t9 = (v3387 << 0x29)
   t10 = (v3395 | v3362)
   t11 = (v3409 - v3402)
   t12 = (v3454 - v3402)
   t13 = (v3462 - v3419)
   t14 = (v3478 + v3470)
   t15 = (v3953 ^ v3949)
   t16 = (v3955 * v3949)
   t17 = (v3966 >> 0x3c)
   t18 = (v3975 >> 0x20)
   t19 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t20 = (v3993 ^ v3991)
   t21 = (v3997 * v3991)
   t22 = (v4008 >> 0x3c)
   t23 = (v4017 >> 0x20)
   t24 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t25 = (v3984 ^ v3962)
   t26 = (v4033 * v3949)
   t27 = (v4026 ^ v4004)
   t28 = (v4044 * v3991)
   t29 = (v4051 ^ v4040)
   t30 = (v4062 ^ v4055)
   t31 = (v4073 ^ v4071)
   t32 = (v4075 * v4071)
   t33 = (v4086 >> 0x3c)
   t34 = (v4095 >> 0x20)
   t35 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
   t36 = (v4104 ^ v4082)
   t37 = (v4111 * v4071)
   t38 = (v4118 ^ v4040)
   t39 = (v4129 ^ v4122)
   t40 = (v4140 ^ v4138)
   t41 = (v4142 * v4138)
   t42 = (v4153 >> 0x3c)
   t43 = (v4162 >> 0x20)
   t44 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t45 = (v4131 | v4064)
   t46 = (v4171 ^ v4149)
   t47 = (v4185 * v4138)
   t48 = (v4192 ^ v4040)
   t49 = (v4203 ^ v4196)
   t50 = (v4205 | v4178)
   t51 = concat(0x0, ((v4270 == 1) ? 0x1 : 0x0))
   t52 = (v4278 ^ v4276)
   t53 = (v4280 * v4276)
   t54 = (v4291 >> 0x3c)
   t55 = (v4300 >> 0x20)
   t56 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t57 = zext<?>(v4316)
   t58 = (v4309 ^ v4287)
   t59 = (v4337 * v4276)
   t60 = (v4344 ^ v4040)
   t61 = (v4348 - v4355)
   t62 = (v4371 + v4363)
   t63 = (v4385 ^ v4381)
   t64 = (v4387 * v4381)
   t65 = (v4398 >> 0x3c)
   t66 = (v4407 >> 0x20)
   t67 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t68 = (v4373 * v4324)
   t69 = (v4423 + v4355)
   t70 = (v4416 ^ v4394)
   t71 = (v4435 * v4381)
   t72 = (v4448 ^ v4446)
   t73 = (v4450 * v4446)
   t74 = (v4461 >> 0x3c)
   t75 = (v4470 >> 0x20)
   t76 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t77 = (v4479 ^ v4457)
   t78 = (v4486 * v4446)
   t79 = (v4493 ^ v4442)
   t80 = (v4506 ^ v4504)
   t81 = (v4508 * v4504)
   t82 = (v4519 >> 0x3c)
   t83 = (v4528 >> 0x20)
   t84 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t85 = (v4544 ^ v4497)
   t86 = (v4537 ^ v4515)
   t87 = (v4553 * v4504)
   t88 = (v4560 ^ v4442)
   t89 = (v4571 ^ v4564)
   t90 = concat(extract<63:8>(v4324), 0x1)
   t91 = (v4602 - v4427)
   t92 = (v4573 | v4546)
   t93 = (v4636 + v3402)
   t94 = concat(extract<63:8>(v4638), ((v4634 == 1) ? 0x1 : 0x0))
   t95 = (v4648 ^ v4646)
   t96 = (v4650 * v4646)
   t97 = (v4661 >> 0x3c)
   t98 = (v4670 >> 0x20)
   t99 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
  t100 = (v4679 ^ v4657)
  t101 = (v4701 * v4646)
  t102 = concat(extract<63:8>(v4638), (((v4634 == 1) ? 0x1 : 0x0) & 0x1))
  t103 = (v4708 ^ v4442)
  t104 = concat(0x0, ((v4734 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4741)
  t106 = zext<?>(v4744)
  t107 = (v4767 ^ v4765)
  t108 = (v4769 * v4765)
  t109 = (v4780 >> 0x3c)
  t110 = (v4789 >> 0x20)
  t111 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
  t112 = (v4798 ^ v4776)
  t113 = (v4805 * v4765)
  t114 = (v4812 ^ v4442)
  t115 = (v4834 - v4427)
  t116 = (v4838 - v4625)
  t117 = (v4854 + v4846)
  t118 = (v4856 * v4752)
  t119 = (v4625 + v5049)
  t120 = (v5075 + v4836)
  t121 = (v5089 - v5079)
  t122 = (v5264 - v5087)
  t123 = (v5292 - v5077)
  t124 = (v5300 - v5049)
  t125 = (v5308 - v5112)
  t126 = (v5324 + v5316)
  t127 = (v5079 + v2805)
  t128 = (v5334 + v5112)
  t129 = (v5350 + v5342)
  t130 = (v5468 | v4745)
  t131 = (v5479 | v5486)
  t132 = (v5488 | v5470)
  t133 = (v5460 * v5502)
  t134 = (v5548 - v5532)
  t135 = (v5550 - v5544)
  t136 = (v5574 | v5486)
  t137 = (v5576 | v5470)
  t138 = (v5590 * v5566)
  t139 = (v5597 + v5558)
  t140 = (v5642 * v5502)
  t141 = (v5660 + v5668)
  t142 = (v5691 - v5398)
  t143 = (v5701 + v5693)
  t144 = (v5703 * v5502)
  t145 = (v5717 + v5711)
  t146 = (v5806 + v4816)
  t147 = (v5808 * v4745)
  t148 = (v5820 + v5816)
  t149 = (v5834 - v5826)
  t150 = (v5850 + v5842)
  t151 = (v5816 + v5862)
  t152 = (v5874 + v5870)
  t153 = (v5928 | v4218)
  t154 = (v5937 * v5930)
  t155 = (v5930 * v5943)
  t156 = (v5949 + v5945)
  t157 = (v5951 * v5470)
  t158 = (v5945 - v5959)
  t159 = (v5971 + v5963)
  t160 = (v5939 + v5822)
  t161 = (v5985 + v5959)
  t162 = (v5993 + v5981)
  t163 = (v6009 + v6001)
  t164 = (v6011 + v5364)
  t165 = (v5804 + v6039)
  t166 = zext<?>(v6125)
  t167 = zext<?>(v6186)
  t168 = zext<?>(v6277)
  t169 = zext<?>(v6338)
  t170 = zext<?>(v6369)
  t171 = zext<?>(v6400)
  t172 = zext<?>(v6581)
  t173 = zext<?>(v6672)
  t174 = zext<?>(v6733)
  t175 = zext<?>(v6824)
  t176 = (v6045 + v6039)
  t177 = (v6847 & 0xfffffffffffffff0)
  t178 = (v6858 - 0x8)
  t179 = (v6877 + v6875)
  t180 = (v6898 + v6875)
  t181 = (v6879 + 0x140003dc3)
  t182 = (v6927 + v6919)
  t183 = (v6865 - 0x8)
  t184 = (v6939 - 0xb0)
  t185 = (v6991 ^ v6989)
  t186 = concat(extract<63:8>(v6900), (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v7027) & ~(v7031)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((v7053 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v7072)
  t190 = concat(extract<63:8>(v7073), (((v7053 == 1) ? 0x1 : 0x0) | (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0)))
  t191 = (0xffffffffffffff50 + v6951)
  t192 = (v7084 - v6987)
  t193 = (v7096 - v6993)
  t194 = (v7106 + v7098)
  t195 = zext<?>(v7117)
  t196 = (v7108 * v7118)
  t197 = (v6993 + v6987)
  t198 = (v7124 + v7120)
  t199 = (v7222 ^ v6989)
  t200 = (v7231 - v7224)
  t201 = (v7241 + v7233)
  t202 = (v7251 ^ v6989)
  t203 = (v7260 + v7253)
  t204 = (v7243 * v7118)
  t205 = (v7276 + v7224)
  t206 = (v7314 ^ v6989)
  t207 = (v7325 + v7086)
  t208 = (v7333 - v7316)
  t209 = (v7335 * v7118)
  t210 = concat(0x0, (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0))
  t211 = (v7325 + v7209)
  t212 = (v7366 - v7316)
  t213 = (v7374 - v7343)
  t214 = (v7316 + v7153)
  t215 = (v7390 + v7343)
  t216 = (v7382 * v7364)
  t217 = (v7411 + v7432)
  t218 = (v7444 ^ v6989)
  t219 = (v7446 - v6987)
  t220 = (v7453 - v7224)
  t221 = (v7469 + v7461)
  t222 = (v7471 * v7419)
  t223 = (v7479 + v7284)
  t224 = (v7504 + v7181)
  t225 = (v7519 & v7517)
  t226 = (v7528 >> 0x29)
  t227 = zext<?>(v7545)
  t228 = (v7546 << 0x29)
  t229 = (v7554 | v7521)
  t230 = (v7568 - v7561)
  t231 = (v7570 * v7118)
  t232 = (v7593 ^ v6989)
  t233 = (v7595 + v6987)
  t234 = (v7613 - v7561)
  t235 = (v7621 - v7578)
  t236 = (v7637 + v7629)
  t237 = (v7649 ^ v6989)
  t238 = (v7088 - v7651)
  t239 = (v7666 + v7658)
  t240 = (v7668 * v7118)
  t241 = (v7651 + v6987)
  t242 = (v7680 + v7676)
  t243 = (v7696 ^ v6989)
  t244 = (v7749 + v7698)
  t245 = (v7647 * v7364)
  t246 = (v8112 ^ v8108)
  t247 = (v8114 * v8108)
  t248 = (v8125 >> 0x3c)
  t249 = (v8134 >> 0x20)
  t250 = (v8136 >> (zext<64>(extract<7:0>(v8127)) & 0x3f))
  t251 = (v8152 ^ v8150)
  t252 = (v8156 * v8150)
  t253 = (v8167 >> 0x3c)
  t254 = (v8176 >> 0x20)
  t255 = (v8178 >> (zext<64>(extract<7:0>(v8169)) & 0x3f))
  t256 = (v8143 ^ v8121)
  t257 = (v8192 * v8108)
  t258 = (v8185 ^ v8163)
  t259 = (v8203 * v8150)
  t260 = (v8210 ^ v8199)
  t261 = (v8221 ^ v8214)
  t262 = (v8232 ^ v8230)
  t263 = (v8234 * v8230)
  t264 = (v8245 >> 0x3c)
  t265 = (v8254 >> 0x20)
  t266 = (v8256 >> (zext<64>(extract<7:0>(v8247)) & 0x3f))
  t267 = (v8263 ^ v8241)
  t268 = (v8270 * v8230)
  t269 = (v8277 ^ v8199)
  t270 = (v8288 ^ v8281)
  t271 = (v8299 ^ v8297)
  t272 = (v8301 * v8297)
  t273 = (v8312 >> 0x3c)
  t274 = (v8321 >> 0x20)
  t275 = (v8323 >> (zext<64>(extract<7:0>(v8314)) & 0x3f))
  t276 = (v8290 | v8223)
  t277 = (v8330 ^ v8308)
  t278 = (v8344 * v8297)
  t279 = (v8351 ^ v8199)
  t280 = (v8362 ^ v8355)
  t281 = zext<?>(v8373)
  t282 = zext<?>(v8376)
  t283 = zext<?>(v8379)
  t284 = (v8408 * v8380)
  t285 = (v8364 | v8337)
  t286 = concat(0x0, ((v8432 == 1) ? 0x1 : 0x0))
  t287 = (v8440 ^ v8438)
  t288 = (v8442 * v8438)
  t289 = (v8453 >> 0x3c)
  t290 = (v8462 >> 0x20)
  t291 = (v8464 >> (zext<64>(extract<7:0>(v8455)) & 0x3f))
  t292 = zext<?>(v8478)
  t293 = (v8471 ^ v8449)
  t294 = (v8499 * v8438)
  t295 = (v8506 ^ v8199)
  t296 = (v8510 - v8517)
  t297 = (v8533 + v8525)
  t298 = (v8547 ^ v8543)
  t299 = (v8549 * v8543)
  t300 = (v8560 >> 0x3c)
  t301 = (v8569 >> 0x20)
  t302 = (v8571 >> (zext<64>(extract<7:0>(v8562)) & 0x3f))
  t303 = (v8535 * v8486)
  t304 = (v8585 + v8517)
  t305 = (v8578 ^ v8556)
  t306 = (v8597 * v8543)
  t307 = (v8610 ^ v8608)
  t308 = (v8612 * v8608)
  t309 = (v8623 >> 0x3c)
  t310 = (v8632 >> 0x20)
  t311 = (v8634 >> (zext<64>(extract<7:0>(v8625)) & 0x3f))
  t312 = (v8641 ^ v8619)
  t313 = (v8648 * v8608)
  t314 = (v8655 ^ v8604)
  t315 = (v8668 ^ v8666)
  t316 = (v8670 * v8666)
  t317 = (v8681 >> 0x3c)
  t318 = (v8690 >> 0x20)
  t319 = (v8692 >> (zext<64>(extract<7:0>(v8683)) & 0x3f))
  t320 = (v8706 ^ v8659)
  t321 = (v8699 ^ v8677)
  t322 = (v8715 * v8666)
  t323 = (v8722 ^ v8604)
  t324 = (v8733 ^ v8726)
  t325 = zext<?>(v8742)
  t326 = concat(extract<63:8>(v8486), (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0))
  t327 = concat(extract<63:8>(v8743), (extract<7:0>(v8371) & (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0)))
  t328 = (v8765 - v8589)
  t329 = zext<?>(v8776)
  t330 = (v8767 * v8777)
  t331 = (v8735 | v8708)
  t332 = (v8801 + v7561)
  t333 = concat(extract<63:8>(v8803), ((v8799 == 1) ? 0x1 : 0x0))
  t334 = (v8813 ^ v8811)
  t335 = (v8815 * v8811)
  t336 = (v8826 >> 0x3c)
  t337 = (v8835 >> 0x20)
  t338 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t339 = (v8844 ^ v8822)
  t340 = (v8866 * v8811)
  t341 = concat(extract<63:8>(v8803), (((v8799 == 1) ? 0x1 : 0x0) & (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0)))
  t342 = (v8873 ^ v8604)
  t343 = concat(0x0, ((v8899 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v8906)
  t345 = zext<?>(v8909)
  t346 = (v8932 ^ v8930)
  t347 = (v8934 * v8930)
  t348 = (v8945 >> 0x3c)
  t349 = (v8954 >> 0x20)
  t350 = (v8956 >> (zext<64>(extract<7:0>(v8947)) & 0x3f))
  t351 = (v8963 ^ v8941)
  t352 = (v8970 * v8930)
  t353 = (v8977 ^ v8604)
  t354 = (v8999 - v8589)
  t355 = (v9003 - v8790)
  t356 = (v9019 + v9011)
  t357 = (v9031 ^ v9029)
  t358 = (v9033 * v9029)
  t359 = (v9044 >> 0x3c)
  t360 = (v9053 >> 0x20)
  t361 = (v9055 >> (zext<64>(extract<7:0>(v9046)) & 0x3f))
  t362 = (v9062 ^ v9040)
  t363 = (v9078 ^ v9076)
  t364 = (v9080 * v9076)
  t365 = (v9091 >> 0x3c)
  t366 = (v9100 >> 0x20)
  t367 = (v9102 >> (zext<64>(extract<7:0>(v9093)) & 0x3f))
  t368 = (v9069 * v9029)
  t369 = (v9109 ^ v9087)
  t370 = (v9120 * v9076)
  t371 = (v9127 ^ v9116)
  t372 = (v9140 ^ v9138)
  t373 = (v9142 * v9138)
  t374 = (v9153 >> 0x3c)
  t375 = (v9162 >> 0x20)
  t376 = (v9164 >> (zext<64>(extract<7:0>(v9155)) & 0x3f))
  t377 = (v9178 ^ v9131)
  t378 = (v9171 ^ v9149)
  t379 = (v9187 * v9138)
  t380 = (v9194 ^ v9116)
  t381 = (v9205 ^ v9198)
  t382 = (v9021 * v8917)
  t383 = zext<?>(v9229)
  t384 = concat(extract<63:8>(v9230), (extract<7:0>(v8371) & (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0)))
  t385 = (v8790 + v9214)
  t386 = (v9241 + v9001)
  t387 = (v9255 - v9245)
  t388 = zext<?>(v9266)
  t389 = (v9257 * v9267)
  t390 = (v9207 | v9180)
  t391 = concat(extract<63:8>(v9284), ((v9289 == 1) ? 0x1 : 0x0))
  t392 = concat(extract<63:8>(v9284), (((v9289 == 1) ? 0x1 : 0x0) & (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0)))
  t393 = (v9302 ^ v9300)
  t394 = (v9304 * v9300)
  t395 = (v9315 >> 0x3c)
  t396 = (v9324 >> 0x20)
  t397 = (v9326 >> (zext<64>(extract<7:0>(v9317)) & 0x3f))
  t398 = (v9333 ^ v9311)
  t399 = (v9340 * v9300)
  t400 = (v9347 ^ v9116)
  t401 = concat(0x0, ((v9366 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v9373)
  t403 = zext<?>(v9376)
  t404 = (v9386 ^ v9384)
  t405 = (v9388 * v9384)
  t406 = (v9399 >> 0x3c)
  t407 = (v9408 >> 0x20)
  t408 = (v9410 >> (zext<64>(extract<7:0>(v9401)) & 0x3f))
  t409 = (v9417 ^ v9395)
  t410 = (v9424 * v9384)
  t411 = (v9431 ^ v9116)
  t412 = (v9442 + v9435)
  t413 = (v9435 - v9253)
  t414 = (v9463 - v9243)
  t415 = (v9471 - v9214)
  t416 = (v9479 - v9280)
  t417 = (v9495 + v9487)
  t418 = (v9245 + v6961)
  t419 = (v9505 + v9280)
  t420 = (v9521 + v9513)
  t421 = (v9497 * v9377)
  t422 = (v9523 + v9531)
  t423 = (v9556 ^ v9558)
  t424 = (v9567 ^ v9558)
  t425 = (v9576 ^ v9558)
  t426 = (v9585 ^ v9558)
  t427 = zext<?>(v9594)
  t428 = concat(extract<63:8>(v9595), ~(extract<7:0>(v9558)))
  t429 = zext<?>(v9600)
  t430 = zext<?>(v9603)
  t431 = (v9604 | v7059)
  t432 = (v9631 - v8807)
  t433 = (v9643 | v8910)
  t434 = (v9611 | v9652)
  t435 = (v9654 | v9661)
  t436 = (v9663 | v9645)
  t437 = (v9670 | v9377)
  t438 = (v9635 * v9677)
  t439 = (v9684 + v9633)
  t440 = (v9711 * v8380)
  t441 = (v9725 - v9719)
  t442 = (v9749 | v9661)
  t443 = (v9751 | v9645)
  t444 = (v9758 | v9377)
  t445 = (v9765 * v9741)
  t446 = (v9772 + v9733)
  t447 = (v9797 - v9795)
  t448 = (v9799 - v9560)
  t449 = (v9815 + v9807)
  t450 = (v9560 + v9795)
  t451 = (v9833 + v9825)
  t452 = (v9817 * v9677)
  t453 = (v9835 + v9843)
  t454 = (v9866 - v9569)
  t455 = (v9876 + v9868)
  t456 = (v9878 * v9677)
  t457 = (v9890 + v9569)
  t458 = (v9892 + v9886)
  t459 = (v9633 - v9578)
  t460 = (v9927 + v9919)
  t461 = (v9937 + v9578)
  t462 = (v9652 | v9377)
  t463 = (v9929 * v9947)
  t464 = (v9939 + v9954)
  t465 = (v9981 + v8981)
  t466 = (v9983 * v8910)
  t467 = (v9997 + v9995)
  t468 = (v9995 + v9991)
  t469 = (v9587 - v9997)
  t470 = (v10009 - v10001)
  t471 = (v10025 + v10017)
  t472 = (v10035 + v9999)
  t473 = (v10027 * v9958)
  t474 = (v9991 + v10037)
  t475 = (v10049 + v10045)
  t476 = (v10076 * v9377)
  t477 = (v10078 + v10037)
  t478 = (v10082 + 0x52dda)
  t479 = (v10103 | v8380)
  t480 = (v10112 * v10105)
  t481 = (v10105 * v10118)
  t482 = (v10124 + v10120)
  t483 = (v10126 * v9645)
  t484 = (v10120 - v10134)
  t485 = (v10146 + v10138)
  t486 = (v10148 * v9958)
  t487 = (v10114 + v9997)
  t488 = (v10160 + v10134)
  t489 = (v10168 + v10156)
  t490 = (v10184 + v10176)
  t491 = (v10186 + v9535)
  t492 = (v6953 + 0xb0)
  t493 = (v10202 + 0x8)
  t494 = (v10214 - 0x8)
  t495 = (v10216 + 0x8)
  t496 = (0x1c0 + v10291)
  t497 = (v10292 + 0x8)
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
  t582 = extract<63:56>(v2818)
  t583 = extract<55:48>(v2818)
  t584 = extract<47:40>(v2818)
  t585 = extract<39:32>(v2818)
  t586 = extract<31:24>(v2818)
  t587 = extract<23:16>(v2818)
  t588 = extract<15:8>(v2818)
  t589 = extract<63:56>(v2996)
  t590 = extract<55:48>(v2996)
  t591 = extract<47:40>(v2996)
  t592 = extract<39:32>(v2996)
  t593 = extract<31:24>(v2996)
  t594 = extract<23:16>(v2996)
  t595 = extract<15:8>(v2996)
  t596 = extract<63:56>(v2992)
  t597 = extract<55:48>(v2992)
  t598 = extract<47:40>(v2992)
  t599 = extract<39:32>(v2992)
  t600 = extract<31:24>(v2992)
  t601 = extract<23:16>(v2992)
  t602 = extract<15:8>(v2992)
  t603 = extract<63:56>(v3022)
  t604 = extract<55:48>(v3022)
  t605 = extract<47:40>(v3022)
  t606 = extract<39:32>(v3022)
  t607 = extract<31:24>(v3022)
  t608 = extract<23:16>(v3022)
  t609 = extract<15:8>(v3022)
  t610 = (v3362 - v3345)
  t611 = (extract<31:0>(v3371) + zext<?>(v3380))
  t612 = extract<63:56>(v3419)
  t613 = extract<55:48>(v3419)
  t614 = extract<47:40>(v3419)
  t615 = extract<39:32>(v3419)
  t616 = extract<31:24>(v3419)
  t617 = extract<23:16>(v3419)
  t618 = extract<15:8>(v3419)
  t619 = extract<63:56>(v3830)
  t620 = extract<55:48>(v3830)
  t621 = extract<47:40>(v3830)
  t622 = extract<39:32>(v3830)
  t623 = extract<31:24>(v3830)
  t624 = extract<23:16>(v3830)
  t625 = extract<15:8>(v3830)
  t626 = (extract<31:0>(v4274) & 0x1)
  t627 = extract<63:56>(v4317)
  t628 = extract<55:48>(v4317)
  t629 = extract<47:40>(v4317)
  t630 = extract<39:32>(v4317)
  t631 = extract<31:24>(v4316)
  t632 = extract<23:16>(v4316)
  t633 = extract<15:8>(v4316)
  t634 = (v4719 - v4726)
  t635 = (((v4634 == 1) ? 0x1 : 0x0) & 0x1)
  t636 = zext<?>(v4740)
  t637 = (extract<31:0>(v4738) & v4741)
  t638 = extract<63:56>(v4745)
  t639 = extract<55:48>(v4745)
  t640 = extract<47:40>(v4745)
  t641 = extract<39:32>(v4745)
  t642 = extract<31:24>(v4744)
  t643 = extract<23:16>(v4744)
  t644 = extract<15:8>(v4744)
  t645 = extract<63:56>(v4816)
  t646 = extract<55:48>(v4816)
  t647 = extract<47:40>(v4816)
  t648 = extract<39:32>(v4816)
  t649 = extract<31:24>(v4816)
  t650 = extract<23:16>(v4816)
  t651 = extract<15:8>(v4816)
  t652 = extract<63:56>(v5049)
  t653 = extract<55:48>(v5049)
  t654 = extract<47:40>(v5049)
  t655 = extract<39:32>(v5049)
  t656 = extract<31:24>(v5049)
  t657 = extract<23:16>(v5049)
  t658 = extract<15:8>(v5049)
  t659 = extract<63:56>(v5364)
  t660 = extract<55:48>(v5364)
  t661 = extract<47:40>(v5364)
  t662 = extract<39:32>(v5364)
  t663 = extract<31:24>(v5364)
  t664 = extract<23:16>(v5364)
  t665 = extract<15:8>(v5364)
  t666 = extract<63:56>(v5372)
  t667 = extract<55:48>(v5372)
  t668 = extract<47:40>(v5372)
  t669 = extract<39:32>(v5372)
  t670 = extract<31:24>(v5372)
  t671 = extract<23:16>(v5372)
  t672 = extract<15:8>(v5372)
  t673 = extract<63:56>(v5513)
  t674 = extract<55:48>(v5513)
  t675 = extract<47:40>(v5513)
  t676 = extract<39:32>(v5513)
  t677 = extract<31:24>(v5513)
  t678 = extract<23:16>(v5513)
  t679 = extract<15:8>(v5513)
  t680 = extract<63:56>(v5601)
  t681 = extract<55:48>(v5601)
  t682 = extract<47:40>(v5601)
  t683 = extract<39:32>(v5601)
  t684 = extract<31:24>(v5601)
  t685 = extract<23:16>(v5601)
  t686 = extract<15:8>(v5601)
  t687 = extract<63:56>(v5672)
  t688 = extract<55:48>(v5672)
  t689 = extract<47:40>(v5672)
  t690 = extract<39:32>(v5672)
  t691 = extract<31:24>(v5672)
  t692 = extract<23:16>(v5672)
  t693 = extract<15:8>(v5672)
  t694 = extract<63:56>(v5725)
  t695 = extract<55:48>(v5725)
  t696 = extract<47:40>(v5725)
  t697 = extract<39:32>(v5725)
  t698 = extract<31:24>(v5725)
  t699 = extract<23:16>(v5725)
  t700 = extract<15:8>(v5725)
  t701 = extract<63:56>(v5882)
  t702 = extract<55:48>(v5882)
  t703 = extract<47:40>(v5882)
  t704 = extract<39:32>(v5882)
  t705 = extract<31:24>(v5882)
  t706 = extract<23:16>(v5882)
  t707 = extract<15:8>(v5882)
  t708 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5734, v5735, v5736, v5737, v5738, v5739, v5740, v5741)
  t709 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t710 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t711 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t712 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5681, v5682, v5683, v5684, v5685, v5686, v5687, v5688)
  t713 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t714 = concat(v5610, v5611, v5612, v5613, v5614, v5615, v5616, v5617, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t715 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t716 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t717 = concat(v5522, v5523, v5524, v5525, v5526, v5527, v5528, v5529, v5446, v5447, v5448, v5449, v5450, v5451, v5452, v5453)
  t718 = extract<63:56>(v6879)
  t719 = extract<55:48>(v6879)
  t720 = extract<47:40>(v6879)
  t721 = extract<39:32>(v6879)
  t722 = extract<31:24>(v6879)
  t723 = extract<23:16>(v6879)
  t724 = extract<15:8>(v6879)
  t725 = extract<63:56>(v6900)
  t726 = extract<55:48>(v6900)
  t727 = extract<47:40>(v6900)
  t728 = extract<39:32>(v6900)
  t729 = extract<31:24>(v6900)
  t730 = extract<23:16>(v6900)
  t731 = extract<15:8>(v6900)
  t732 = extract<63:56>(v6035)
  t733 = extract<55:48>(v6035)
  t734 = extract<47:40>(v6035)
  t735 = extract<39:32>(v6035)
  t736 = extract<31:24>(v6035)
  t737 = extract<23:16>(v6035)
  t738 = extract<15:8>(v6035)
  t739 = extract<63:56>(v6961)
  t740 = extract<55:48>(v6961)
  t741 = extract<47:40>(v6961)
  t742 = extract<39:32>(v6961)
  t743 = extract<31:24>(v6961)
  t744 = extract<23:16>(v6961)
  t745 = extract<15:8>(v6961)
  t746 = extract<63:56>(v6974)
  t747 = extract<55:48>(v6974)
  t748 = extract<47:40>(v6974)
  t749 = extract<39:32>(v6974)
  t750 = extract<31:24>(v6974)
  t751 = extract<23:16>(v6974)
  t752 = extract<15:8>(v6974)
  t753 = (v6989 - v7000)
  t754 = (v6989 - v7016)
  t755 = extract<31:0>(v7033)
  t756 = (v6989 - v7042)
  t757 = extract<31:0>(v7059)
  t758 = (((v7053 == 1) ? 0x1 : 0x0) | (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0))
  t759 = zext<?>(v7116)
  t760 = extract<63:56>(v6856)
  t761 = extract<55:48>(v6856)
  t762 = extract<47:40>(v6856)
  t763 = extract<39:32>(v6856)
  t764 = extract<31:24>(v6856)
  t765 = extract<23:16>(v6856)
  t766 = extract<15:8>(v6856)
  t767 = extract<63:56>(v7155)
  t768 = extract<55:48>(v7155)
  t769 = extract<47:40>(v7155)
  t770 = extract<39:32>(v7155)
  t771 = extract<31:24>(v7155)
  t772 = extract<23:16>(v7155)
  t773 = extract<15:8>(v7155)
  t774 = extract<63:56>(v7168)
  t775 = extract<55:48>(v7168)
  t776 = extract<47:40>(v7168)
  t777 = extract<39:32>(v7168)
  t778 = extract<31:24>(v7168)
  t779 = extract<23:16>(v7168)
  t780 = extract<15:8>(v7168)
  t781 = extract<63:56>(v7151)
  t782 = extract<55:48>(v7151)
  t783 = extract<47:40>(v7151)
  t784 = extract<39:32>(v7151)
  t785 = extract<31:24>(v7151)
  t786 = extract<23:16>(v7151)
  t787 = extract<15:8>(v7151)
  t788 = extract<63:56>(v7262)
  t789 = extract<55:48>(v7262)
  t790 = extract<47:40>(v7262)
  t791 = extract<39:32>(v7262)
  t792 = extract<31:24>(v7262)
  t793 = extract<23:16>(v7262)
  t794 = extract<15:8>(v7262)
  t795 = extract<63:56>(v7284)
  t796 = extract<55:48>(v7284)
  t797 = extract<47:40>(v7284)
  t798 = extract<39:32>(v7284)
  t799 = extract<31:24>(v7284)
  t800 = extract<23:16>(v7284)
  t801 = extract<15:8>(v7284)
  t802 = (v6989 - v7347)
  t803 = extract<63:56>(v7483)
  t804 = extract<55:48>(v7483)
  t805 = extract<47:40>(v7483)
  t806 = extract<39:32>(v7483)
  t807 = extract<31:24>(v7483)
  t808 = extract<23:16>(v7483)
  t809 = extract<15:8>(v7483)
  t810 = extract<63:56>(v7181)
  t811 = extract<55:48>(v7181)
  t812 = extract<47:40>(v7181)
  t813 = extract<39:32>(v7181)
  t814 = extract<31:24>(v7181)
  t815 = extract<23:16>(v7181)
  t816 = extract<15:8>(v7181)
  t817 = (v7521 - v7504)
  t818 = (extract<31:0>(v7530) + zext<?>(v7539))
  t819 = extract<63:56>(v7578)
  t820 = extract<55:48>(v7578)
  t821 = extract<47:40>(v7578)
  t822 = extract<39:32>(v7578)
  t823 = extract<31:24>(v7578)
  t824 = extract<23:16>(v7578)
  t825 = extract<15:8>(v7578)
  t826 = extract<63:56>(v7757)
  t827 = extract<55:48>(v7757)
  t828 = extract<47:40>(v7757)
  t829 = extract<39:32>(v7757)
  t830 = extract<31:24>(v7757)
  t831 = extract<23:16>(v7757)
  t832 = extract<15:8>(v7757)
  t833 = extract<63:56>(v7989)
  t834 = extract<55:48>(v7989)
  t835 = extract<47:40>(v7989)
  t836 = extract<39:32>(v7989)
  t837 = extract<31:24>(v7989)
  t838 = extract<23:16>(v7989)
  t839 = extract<15:8>(v7989)
  t840 = extract<31:0>(v8371)
  t841 = (v8373 & v8376)
  t842 = extract<63:56>(v8380)
  t843 = extract<55:48>(v8380)
  t844 = extract<47:40>(v8380)
  t845 = extract<39:32>(v8380)
  t846 = extract<31:24>(v8379)
  t847 = extract<23:16>(v8379)
  t848 = extract<15:8>(v8379)
  t849 = (extract<31:0>(v8436) & v8376)
  t850 = extract<63:56>(v8479)
  t851 = extract<55:48>(v8479)
  t852 = extract<47:40>(v8479)
  t853 = extract<39:32>(v8479)
  t854 = extract<31:24>(v8478)
  t855 = extract<23:16>(v8478)
  t856 = extract<15:8>(v8478)
  t857 = extract<63:56>(v6989)
  t858 = extract<55:48>(v6989)
  t859 = extract<47:40>(v6989)
  t860 = extract<39:32>(v6989)
  t861 = extract<31:24>(v6989)
  t862 = extract<23:16>(v6989)
  t863 = extract<15:8>(v6989)
  t864 = (extract<7:0>(v8371) & (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0))
  t865 = zext<?>(v8775)
  t866 = extract<63:56>(v8777)
  t867 = extract<55:48>(v8777)
  t868 = extract<47:40>(v8777)
  t869 = extract<39:32>(v8777)
  t870 = extract<31:24>(v8776)
  t871 = extract<23:16>(v8776)
  t872 = extract<15:8>(v8776)
  t873 = extract<63:56>(v8853)
  t874 = extract<55:48>(v8853)
  t875 = extract<47:40>(v8853)
  t876 = extract<39:32>(v8853)
  t877 = extract<31:24>(v8853)
  t878 = extract<23:16>(v8853)
  t879 = extract<15:8>(v8853)
  t880 = (v8884 - v8891)
  t881 = (((v8799 == 1) ? 0x1 : 0x0) & (((~(v7004) & ~(v7008)) == 1) ? 0x1 : 0x0))
  t882 = zext<?>(v8905)
  t883 = (extract<31:0>(v8903) & v8906)
  t884 = extract<63:56>(v8910)
  t885 = extract<55:48>(v8910)
  t886 = extract<47:40>(v8910)
  t887 = extract<39:32>(v8910)
  t888 = extract<31:24>(v8909)
  t889 = extract<23:16>(v8909)
  t890 = extract<15:8>(v8909)
  t891 = extract<63:56>(v8981)
  t892 = extract<55:48>(v8981)
  t893 = extract<47:40>(v8981)
  t894 = extract<39:32>(v8981)
  t895 = extract<31:24>(v8981)
  t896 = extract<23:16>(v8981)
  t897 = extract<15:8>(v8981)
  t898 = extract<63:56>(v9214)
  t899 = extract<55:48>(v9214)
  t900 = extract<47:40>(v9214)
  t901 = extract<39:32>(v9214)
  t902 = extract<31:24>(v9214)
  t903 = extract<23:16>(v9214)
  t904 = extract<15:8>(v9214)
  t905 = (extract<7:0>(v8371) & (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0))
  t906 = zext<?>(v9265)
  t907 = extract<63:56>(v9267)
  t908 = extract<55:48>(v9267)
  t909 = extract<47:40>(v9267)
  t910 = extract<39:32>(v9267)
  t911 = extract<31:24>(v9266)
  t912 = extract<23:16>(v9266)
  t913 = extract<15:8>(v9266)
  t914 = (v9351 - v9358)
  t915 = (((v9289 == 1) ? 0x1 : 0x0) & (((~(v7358) & ~(v7362)) == 1) ? 0x1 : 0x0))
  t916 = zext<?>(v9372)
  t917 = (extract<31:0>(v9370) & v9373)
  t918 = extract<63:56>(v9444)
  t919 = extract<55:48>(v9444)
  t920 = extract<47:40>(v9444)
  t921 = extract<39:32>(v9444)
  t922 = extract<31:24>(v9444)
  t923 = extract<23:16>(v9444)
  t924 = extract<15:8>(v9444)
  t925 = extract<63:56>(v9535)
  t926 = extract<55:48>(v9535)
  t927 = extract<47:40>(v9535)
  t928 = extract<39:32>(v9535)
  t929 = extract<31:24>(v9535)
  t930 = extract<23:16>(v9535)
  t931 = extract<15:8>(v9535)
  t932 = extract<31:0>(v9558)
  t933 = ~(extract<7:0>(v9558))
  t934 = zext<?>(v9599)
  t935 = (v9600 & 0x1)
  t936 = extract<63:56>(v9543)
  t937 = extract<55:48>(v9543)
  t938 = extract<47:40>(v9543)
  t939 = extract<39:32>(v9543)
  t940 = extract<31:24>(v9543)
  t941 = extract<23:16>(v9543)
  t942 = extract<15:8>(v9543)
  t943 = extract<63:56>(v9688)
  t944 = extract<55:48>(v9688)
  t945 = extract<47:40>(v9688)
  t946 = extract<39:32>(v9688)
  t947 = extract<31:24>(v9688)
  t948 = extract<23:16>(v9688)
  t949 = extract<15:8>(v9688)
  t950 = extract<63:56>(v9776)
  t951 = extract<55:48>(v9776)
  t952 = extract<47:40>(v9776)
  t953 = extract<39:32>(v9776)
  t954 = extract<31:24>(v9776)
  t955 = extract<23:16>(v9776)
  t956 = extract<15:8>(v9776)
  t957 = extract<63:56>(v9847)
  t958 = extract<55:48>(v9847)
  t959 = extract<47:40>(v9847)
  t960 = extract<39:32>(v9847)
  t961 = extract<31:24>(v9847)
  t962 = extract<23:16>(v9847)
  t963 = extract<15:8>(v9847)
  t964 = extract<63:56>(v9900)
  t965 = extract<55:48>(v9900)
  t966 = extract<47:40>(v9900)
  t967 = extract<39:32>(v9900)
  t968 = extract<31:24>(v9900)
  t969 = extract<23:16>(v9900)
  t970 = extract<15:8>(v9900)
  t971 = extract<63:56>(v9960)
  t972 = extract<55:48>(v9960)
  t973 = extract<47:40>(v9960)
  t974 = extract<39:32>(v9960)
  t975 = extract<31:24>(v9960)
  t976 = extract<23:16>(v9960)
  t977 = extract<15:8>(v9960)
  t978 = extract<63:56>(v10057)
  t979 = extract<55:48>(v10057)
  t980 = extract<47:40>(v10057)
  t981 = extract<39:32>(v10057)
  t982 = extract<31:24>(v10057)
  t983 = extract<23:16>(v10057)
  t984 = extract<15:8>(v10057)
  t985 = extract<63:56>(v10084)
  t986 = extract<55:48>(v10084)
  t987 = extract<47:40>(v10084)
  t988 = extract<39:32>(v10084)
  t989 = extract<31:24>(v10084)
  t990 = extract<23:16>(v10084)
  t991 = extract<15:8>(v10084)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d021: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418b4b17: mov rbp, rsp
    rbp = v2783;

    // 0x1418b4b21: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418b4b29: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418b4b32: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1418b4b3a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1418b4b9d: mov rdx, rcx
    rdx = v2925;

    // 0x1418b4ba0: mov r11, rcx
    r11 = v2925;

    // 0x1418b4ba6: mov rdi, rdx
    rdi = v2931;

    // 0x1418b4bbc: imul r8, rbx
    r8 = v2951;

    // 0x1418b4bca: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1418b4bd2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1418b4bda: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1418b4be6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1418b4bf5: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x1418b4bfd: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1418b4c17: mov r12, r9
    r12 = v2992;

    // 0x1418b4c2e: mov r8, rdx
    r8 = v2931;

    // 0x1418b4c5b: imul r9, rbx
    r9 = v3084;

    // 0x1418b4c9b: imul r10, rbx
    r10 = v3176;

    // 0x1418b4cb1: add r9, r12
    r9 = t1;

    // 0x1418b4cb4: sub r9, r8
    r9 = t2;

    // 0x1418b4cb7: sub r9, r10
    r9 = t3;

    // 0x1418b4cbd: mov r12, rsi
    r12 = v2994;

    // 0x1418b4cc7: mov rsi, rax
    rsi = v3205;

    // 0x1418b4cce: imul r9, rax
    r9 = v3223;

    // 0x1418b4cd2: add r8, r9
    r8 = t4;

    // 0x1418b4cf5: imul rax, rsi
    rax = v3312;

    // 0x1418b4d17: lea rax, [r8 + r13]
    rax = t5;

    // 0x1418b4d25: and r9, rax
    r9 = t6;

    // 0x1418b4d28: mov rsi, r13
    rsi = v3022;

    // 0x1418b4d2b: shr rsi, 0x29
    rsi = t7;

    // 0x1418b4d32: adc esi, 0
    rsi = t8;

    // 0x1418b4d35: shl rsi, 0x29
    rsi = t9;

    // 0x1418b4d39: or rsi, r9
    rsi = t10;

    // 0x1418b4d43: sub rax, rsi
    rax = t11;

    // 0x1418b4d46: imul rax, rbx
    rax = v3411;

    // 0x1418b4d62: sub r8, rsi
    r8 = t12;

    // 0x1418b4d65: sub r8, rax
    r8 = t13;

    // 0x1418b4d72: add rax, r8
    rax = t14;

    // 0x1418b4d75: mov rdi, rax
    rdi = v3480;

    // 0x1418b4d95: imul r8, rbx
    r8 = v3509;

    // 0x1418b4db6: mov rax, qword ptr [rbp - 0x48]
    rax = v3024;

    // 0x1418b4dba: mov rbx, rax
    rbx = v3548;

    // 0x1418b4dc4: mov rcx, rbx
    rcx = v3559;

    // 0x1418b4dcb: mov r11, rbx
    r11 = v3559;

    // 0x1418b4dfa: mov rbx, rax
    rbx = v3548;

    // 0x1418b4dfd: mov rdx, rax
    rdx = v3548;

    // 0x1418b4e07: mov rcx, rbx
    rcx = v3641;

    // 0x1418b4e0e: mov r8, rbx
    r8 = v3641;

    // 0x1418b4e33: mov rcx, rax
    rcx = v3697;

    // 0x1418b4e3a: mov rbx, rax
    rbx = v3697;

    // 0x1418b4e65: mov r11, rdx
    r11 = v3632;

    // 0x1418b4e6f: mov rcx, r11
    rcx = v3765;

    // 0x1418b4e76: mov r13, r11
    r13 = v3765;

    // 0x1418b4ea4: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3488;

    // 0x1418b4ebf: mov r11, rdx
    r11 = v3632;

    // 0x1418b4ec9: mov rcx, r11
    rcx = v3872;

    // 0x1418b4ed0: mov r13, r11
    r13 = v3872;

    // 0x1418b4ed7: shr r13, cl
    r13 = v3887;

    // 0x1418b4f09: mov r13, qword ptr [rbp - 0x38]
    r13 = v2818;

    // 0x1418b4f0d: mov rbx, r13
    rbx = v3951;

    // 0x1418b4f10: xor rbx, r10
    rbx = t15;

    // 0x1418b4f13: imul rbx, r10
    rbx = t16;

    // 0x1418b4f17: mov rcx, rbx
    rcx = v3962;

    // 0x1418b4f1a: shr rcx, 0x3c
    rcx = t17;

    // 0x1418b4f1e: mov r11, rbx
    r11 = v3962;

    // 0x1418b4f21: shr r11, 0x20
    r11 = t18;

    // 0x1418b4f25: shr r11, cl
    r11 = t19;

    // 0x1418b4f32: mov rax, r13
    rax = v3951;

    // 0x1418b4f35: mov r14, r13
    r14 = v3951;

    // 0x1418b4f38: xor rax, rdx
    rax = t20;

    // 0x1418b4f3b: imul rax, rdx
    rax = t21;

    // 0x1418b4f3f: mov rcx, rax
    rcx = v4004;

    // 0x1418b4f42: shr rcx, 0x3c
    rcx = t22;

    // 0x1418b4f46: mov r13, rax
    r13 = v4004;

    // 0x1418b4f49: shr r13, 0x20
    r13 = t23;

    // 0x1418b4f4d: shr r13, cl
    r13 = t24;

    // 0x1418b4f50: xor r11, rbx
    r11 = t25;

    // 0x1418b4f53: imul r11, r10
    r11 = t26;

    // 0x1418b4f57: xor r13, rax
    r13 = t27;

    // 0x1418b4f5a: imul r13, rdx
    r13 = t28;

    // 0x1418b4f5e: xor r13, r11
    r13 = t29;

    // 0x1418b4f6b: xor r10, r13
    r10 = t30;

    // 0x1418b4f78: mov rdx, r14
    rdx = v3995;

    // 0x1418b4f7b: xor rdx, rax
    rdx = t31;

    // 0x1418b4f7e: imul rdx, rax
    rdx = t32;

    // 0x1418b4f82: mov rcx, rdx
    rcx = v4082;

    // 0x1418b4f85: shr rcx, 0x3c
    rcx = t33;

    // 0x1418b4f89: mov r13, rdx
    r13 = v4082;

    // 0x1418b4f8c: shr r13, 0x20
    r13 = t34;

    // 0x1418b4f90: shr r13, cl
    r13 = t35;

    // 0x1418b4f93: xor r13, rdx
    r13 = t36;

    // 0x1418b4f96: imul r13, rax
    r13 = t37;

    // 0x1418b4f9a: xor r13, r11
    r13 = t38;

    // 0x1418b4fa7: xor rbx, r13
    rbx = t39;

    // 0x1418b4fb4: mov rdx, r14
    rdx = v3995;

    // 0x1418b4fb7: xor rdx, rax
    rdx = t40;

    // 0x1418b4fba: imul rdx, rax
    rdx = t41;

    // 0x1418b4fbe: mov rcx, rdx
    rcx = v4149;

    // 0x1418b4fc1: shr rcx, 0x3c
    rcx = t42;

    // 0x1418b4fc5: mov r13, rdx
    r13 = v4149;

    // 0x1418b4fc8: shr r13, 0x20
    r13 = t43;

    // 0x1418b4fcc: shr r13, cl
    r13 = t44;

    // 0x1418b4fcf: or rbx, r10
    rbx = t45;

    // 0x1418b4fd2: xor r13, rdx
    r13 = t46;

    // 0x1418b4fd5: imul r13, rax
    r13 = t47;

    // 0x1418b4fd9: xor r13, r11
    r13 = t48;

    // 0x1418b4fe6: xor rax, r13
    rax = t49;

    // 0x1418b4fe9: mov r12, r15
    r12 = v2833;

    // 0x1418b5004: sub r13, r8
    r13 = v4236;

    // 0x1418b500e: imul r13, rcx
    r13 = v4246;

    // 0x1418b5014: or rax, rbx
    rax = t50;

    // 0x1418b5017: sete cl
    rcx = t51;

    // 0x1418b501a: mov rdi, rcx
    rdi = v4272;

    // 0x1418b5027: mov rbx, r14
    rbx = v3995;

    // 0x1418b502a: xor rbx, rax
    rbx = t52;

    // 0x1418b502d: imul rbx, rax
    rbx = t53;

    // 0x1418b5031: mov rcx, rbx
    rcx = v4287;

    // 0x1418b5034: shr rcx, 0x3c
    rcx = t54;

    // 0x1418b5038: mov rdx, rbx
    rdx = v4287;

    // 0x1418b503b: shr rdx, 0x20
    rdx = t55;

    // 0x1418b503f: shr rdx, cl
    rdx = t56;

    // 0x1418b5042: and edi, r10d
    rdi = t57;

    // 0x1418b5045: mov r10, rdi
    r10 = v4317;

    // 0x1418b504c: xor rdx, rbx
    rdx = t58;

    // 0x1418b504f: imul rdx, rax
    rdx = t59;

    // 0x1418b5053: xor rdx, r11
    rdx = t60;

    // 0x1418b5056: add r13, r8
    r13 = v4254;

    // 0x1418b5059: sub rdx, r13
    rdx = t61;

    // 0x1418b5066: add rbx, rdx
    rbx = t62;

    // 0x1418b5073: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2996;

    // 0x1418b5077: mov r8, rdi
    r8 = v4383;

    // 0x1418b507a: xor r8, rax
    r8 = t63;

    // 0x1418b507d: imul r8, rax
    r8 = t64;

    // 0x1418b5081: mov rcx, r8
    rcx = v4394;

    // 0x1418b5084: shr rcx, 0x3c
    rcx = t65;

    // 0x1418b5088: mov rdx, r8
    rdx = v4394;

    // 0x1418b508b: shr rdx, 0x20
    rdx = t66;

    // 0x1418b508f: shr rdx, cl
    rdx = t67;

    // 0x1418b5092: imul rbx, r10
    rbx = t68;

    // 0x1418b5096: add rbx, r13
    rbx = t69;

    // 0x1418b5099: xor rdx, r8
    rdx = t70;

    // 0x1418b509c: imul rdx, rax
    rdx = t71;

    // 0x1418b50aa: mov r11, rdi
    r11 = v4383;

    // 0x1418b50ad: xor r11, rax
    r11 = t72;

    // 0x1418b50b0: imul r11, rax
    r11 = t73;

    // 0x1418b50b4: mov rcx, r11
    rcx = v4457;

    // 0x1418b50b7: shr rcx, 0x3c
    rcx = t74;

    // 0x1418b50bb: mov r8, r11
    r8 = v4457;

    // 0x1418b50be: shr r8, 0x20
    r8 = t75;

    // 0x1418b50c2: shr r8, cl
    r8 = t76;

    // 0x1418b50c5: xor r8, r11
    r8 = t77;

    // 0x1418b50c8: imul r8, rax
    r8 = t78;

    // 0x1418b50cc: xor r8, rdx
    r8 = t79;

    // 0x1418b50d9: mov r11, rdi
    r11 = v4383;

    // 0x1418b50dc: xor r11, rax
    r11 = t80;

    // 0x1418b50df: imul r11, rax
    r11 = t81;

    // 0x1418b50e3: mov rcx, r11
    rcx = v4515;

    // 0x1418b50e6: shr rcx, 0x3c
    rcx = t82;

    // 0x1418b50ea: mov r13, r11
    r13 = v4515;

    // 0x1418b50ed: shr r13, 0x20
    r13 = t83;

    // 0x1418b50f1: shr r13, cl
    r13 = t84;

    // 0x1418b50fe: xor rcx, r8
    rcx = t85;

    // 0x1418b5101: xor r13, r11
    r13 = t86;

    // 0x1418b5104: imul r13, rax
    r13 = t87;

    // 0x1418b5108: xor r13, rdx
    r13 = t88;

    // 0x1418b5115: xor rax, r13
    rax = t89;

    // 0x1418b511f: mov r10b, byte ptr [rbp - 0x10]
    r10 = t90;

    // 0x1418b5130: sub r15, rbx
    r15 = t91;

    // 0x1418b513b: imul r15, r8
    r15 = v4604;

    // 0x1418b513f: or rax, rcx
    rax = t92;

    // 0x1418b5142: mov rax, qword ptr [rbp - 0x28]
    rax = v3419;

    // 0x1418b5146: lea rax, [rax + rsi]
    rax = t93;

    // 0x1418b514a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3830;

    // 0x1418b5152: sete al
    rax = t94;

    // 0x1418b515f: mov r8, rdi
    r8 = v4383;

    // 0x1418b5162: xor r8, rsi
    r8 = t95;

    // 0x1418b5165: imul r8, rsi
    r8 = t96;

    // 0x1418b5169: mov rcx, r8
    rcx = v4657;

    // 0x1418b516c: shr rcx, 0x3c
    rcx = t97;

    // 0x1418b5170: mov r14, r8
    r14 = v4657;

    // 0x1418b5173: shr r14, 0x20
    r14 = t98;

    // 0x1418b5177: shr r14, cl
    r14 = t99;

    // 0x1418b5184: mov r11, qword ptr [rbp - 8]
    r11 = v3598;

    // 0x1418b518c: xor r14, r8
    r14 = t100;

    // 0x1418b518f: imul r14, rsi
    r14 = t101;

    // 0x1418b5193: and al, r10b
    rax = t102;

    // 0x1418b5196: xor r14, rdx
    r14 = t103;

    // 0x1418b51ab: sete cl
    rcx = t104;

    // 0x1418b51ae: movzx eax, al
    rax = t105;

    // 0x1418b51b1: and ecx, eax
    rcx = t106;

    // 0x1418b51b3: mov r9, rcx
    r9 = v4745;

    // 0x1418b51c4: mov rsi, rdi
    rsi = v4383;

    // 0x1418b51c7: xor rsi, rax
    rsi = t107;

    // 0x1418b51ca: imul rsi, rax
    rsi = t108;

    // 0x1418b51ce: mov rcx, rsi
    rcx = v4776;

    // 0x1418b51d1: shr rcx, 0x3c
    rcx = t109;

    // 0x1418b51d5: mov rdi, rsi
    rdi = v4776;

    // 0x1418b51d8: shr rdi, 0x20
    rdi = t110;

    // 0x1418b51dc: shr rdi, cl
    rdi = t111;

    // 0x1418b51df: xor rdi, rsi
    rdi = t112;

    // 0x1418b51e2: imul rdi, rax
    rdi = t113;

    // 0x1418b51e6: xor rdi, rdx
    rdi = t114;

    // 0x1418b51ed: mov rax, rdi
    rax = v4816;

    // 0x1418b51f0: mov r11, rbx
    r11 = v4427;

    // 0x1418b51f3: sub rax, rbx
    rax = t115;

    // 0x1418b51f6: sub rax, r15
    rax = t116;

    // 0x1418b5203: add r14, rax
    r14 = t117;

    // 0x1418b5210: mov rsi, r13
    rsi = v4642;

    // 0x1418b5213: xor rsi, rdx
    rsi = v4864;

    // 0x1418b521a: mov rcx, rsi
    rcx = v4875;

    // 0x1418b5221: mov rax, rsi
    rax = v4875;

    // 0x1418b5228: shr rax, cl
    rax = v4890;

    // 0x1418b5238: mov r8, r13
    r8 = v4642;

    // 0x1418b523b: xor r8, rdi
    r8 = v4911;

    // 0x1418b5242: mov rcx, r8
    rcx = v4922;

    // 0x1418b5249: mov rsi, r8
    rsi = v4922;

    // 0x1418b526b: mov rdi, r13
    rdi = v4642;

    // 0x1418b526e: xor rdi, rdx
    rdi = v4973;

    // 0x1418b5275: mov rcx, rdi
    rcx = v4984;

    // 0x1418b527c: mov r8, rdi
    r8 = v4984;

    // 0x1418b52aa: imul r14, r9
    r14 = t118;

    // 0x1418b52b5: mov r10, qword ptr [rbp - 0x18]
    r10 = v3205;

    // 0x1418b52bc: lea rsi, [r15 + r14]
    rsi = t119;

    // 0x1418b52c0: mov rbx, r15
    rbx = v4625;

    // 0x1418b52c3: add rsi, r11
    rsi = t120;

    // 0x1418b52c6: mov r15, r11
    r15 = v4836;

    // 0x1418b52d3: sub rdi, rsi
    rdi = t121;

    // 0x1418b52de: imul rdi, r8
    rdi = v5091;

    // 0x1418b52f5: mov r12, r13
    r12 = v4642;

    // 0x1418b52f8: xor r12, r14
    r12 = v5132;

    // 0x1418b52ff: mov rcx, r12
    rcx = v5143;

    // 0x1418b5306: mov r11, r12
    r11 = v5143;

    // 0x1418b5341: mov r12, r13
    r12 = v4642;

    // 0x1418b5344: xor r12, r11
    r12 = v5213;

    // 0x1418b534b: mov rcx, r12
    rcx = v5224;

    // 0x1418b5352: mov rdx, r12
    rdx = v5224;

    // 0x1418b5377: sub rdx, r15
    rdx = t122;

    // 0x1418b537a: sub rdx, rbx
    rdx = t123;

    // 0x1418b537d: sub rdx, qword ptr [rbp - 8]
    rdx = t124;

    // 0x1418b5381: sub rdx, rdi
    rdx = t125;

    // 0x1418b538e: add r11, rdx
    r11 = t126;

    // 0x1418b5391: add rsi, qword ptr [rbp - 0x50]
    rsi = t127;

    // 0x1418b5395: add rsi, rdi
    rsi = t128;

    // 0x1418b53a2: add rax, rsi
    rax = t129;

    // 0x1418b53a9: add rax, r11
    rax = v5352;

    // 0x1418b53ac: mov rcx, rax
    rcx = v5364;

    // 0x1418b53bd: mov rax, qword ptr [rbp - 0x58]
    rax = v2833;

    // 0x1418b53f9: or r15, qword ptr [rbp - 0xa0]
    r15 = v2903;

    // 0x1418b5400: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x1418b5407: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x1418b540b: mov r8, r13
    r8 = v4642;

    // 0x1418b540e: sub r11, r13
    r11 = v5456;

    // 0x1418b5411: mov r13, qword ptr [rbp - 0x68]
    r13 = v4612;

    // 0x1418b5415: or r13, qword ptr [rbp - 0x10]
    r13 = t130;

    // 0x1418b5419: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5099;

    // 0x1418b541d: or r15, rdx
    r15 = v5477;

    // 0x1418b5420: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4317;

    // 0x1418b5424: or r15, rcx
    r15 = t131;

    // 0x1418b5427: or r15, r13
    r15 = t132;

    // 0x1418b542a: or r15, r14
    r15 = v5495;

    // 0x1418b542d: imul r11, r15
    r11 = t133;

    // 0x1418b5431: add r11, r8
    r11 = v5509;

    // 0x1418b5438: mov r11, qword ptr [rbp - 0x48]
    r11 = v3024;

    // 0x1418b543c: mov r12, qword ptr [rbp - 0x88]
    r12 = v3125;

    // 0x1418b5446: imul r12, qword ptr [rbp - 0x40]
    r12 = v5536;

    // 0x1418b544b: mov rax, qword ptr [rbp - 0x98]
    rax = v2992;

    // 0x1418b5452: sub rax, r11
    rax = t134;

    // 0x1418b5458: sub rax, r12
    rax = t135;

    // 0x1418b545b: mov r12, rdx
    r12 = v5477;

    // 0x1418b545e: or r12, rcx
    r12 = t136;

    // 0x1418b5461: or r12, r13
    r12 = t137;

    // 0x1418b5464: or r12, r14
    r12 = v5583;

    // 0x1418b5467: imul r12, rax
    r12 = t138;

    // 0x1418b546b: add r12, r11
    r12 = t139;

    // 0x1418b5475: mov r12, qword ptr [rbp - 0x78]
    r12 = v2831;

    // 0x1418b5479: mov rax, qword ptr [rbp - 0xa8]
    rax = v3009;

    // 0x1418b54a3: imul r11, r15
    r11 = t140;

    // 0x1418b54a7: add r12, r11
    r12 = t141;

    // 0x1418b54b1: mov rax, qword ptr [rbp - 0x90]
    rax = v3022;

    // 0x1418b54b8: sub rax, rdi
    rax = t142;

    // 0x1418b54c5: add r11, rax
    r11 = t143;

    // 0x1418b54c8: imul r11, r15
    r11 = t144;

    // 0x1418b54d9: add rbx, r11
    rbx = t145;

    // 0x1418b5500: or rdx, r14
    rdx = v5477;

    // 0x1418b5503: imul rdi, rdx
    rdi = v5754;

    // 0x1418b5507: mov rbx, rdx
    rbx = v5772;

    // 0x1418b5514: mov r12, rsi
    r12 = v5443;

    // 0x1418b5521: add rsi, qword ptr [rbp - 0x30]
    rsi = t146;

    // 0x1418b5525: imul rsi, qword ptr [rbp - 0x10]
    rsi = t147;

    // 0x1418b552a: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x1418b552e: mov r8, qword ptr [rbp - 0x80]
    r8 = v2994;

    // 0x1418b5536: add r9, rsi
    r9 = t148;

    // 0x1418b553c: sub r10, r9
    r10 = t149;

    // 0x1418b5549: add r9, r10
    r9 = t150;

    // 0x1418b5559: imul r9, rbx
    r9 = v5852;

    // 0x1418b555d: add rsi, rdx
    rsi = t151;

    // 0x1418b5560: add rsi, r9
    rsi = t152;

    // 0x1418b556b: mov rax, qword ptr [rbp - 0x18]
    rax = v5273;

    // 0x1418b5573: lea rcx, [rax + rdx]
    rcx = v5862;

    // 0x1418b5586: mov rax, qword ptr [rbp - 0x20]
    rax = v4317;

    // 0x1418b558a: or rax, qword ptr [rbp - 0x40]
    rax = t153;

    // 0x1418b5598: imul rcx, rax
    rcx = t154;

    // 0x1418b55a6: imul rax, rdx
    rax = t155;

    // 0x1418b55b4: add rdx, rax
    rdx = t156;

    // 0x1418b55b7: imul rdx, r13
    rdx = t157;

    // 0x1418b55bb: sub rax, rdx
    rax = t158;

    // 0x1418b55c8: add rsi, rax
    rsi = t159;

    // 0x1418b55cb: imul rsi, rbx
    rsi = v5973;

    // 0x1418b55cf: add rcx, r8
    rcx = t160;

    // 0x1418b55d2: add rcx, rdx
    rcx = t161;

    // 0x1418b55d5: add rcx, rsi
    rcx = t162;

    // 0x1418b55e2: add rdx, rcx
    rdx = t163;

    // 0x1418b55e5: add rdx, qword ptr [rbp - 8]
    rdx = t164;

    // 0x1418b55f0: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5882;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5909;

    // 0x14038d65a: mov rsp, r12
    rsp = v5804;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t165;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;

    // 0x14038d675: add rsp, rax
    rsp = t176;

    // 0x14038d691: mov r12, rsp
    r12 = v6847;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t177;

    // 0x14038d698: sub rsp, 8
    rsp = t178;

    // 0x141ec5595: mov rax, qword ptr [r12]
    rax = v5372;

    // 0x141ec55a3: add rcx, rax
    rcx = t179;

    // 0x141ec55b4: add rdx, rax
    rdx = t180;

    // 0x141ec55bf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t181;

    // 0x141ec55d1: add rax, rcx
    rax = t182;

    // 0x1418b4b16: push rbp
    rsp = t183;

    // 0x1418b4b17: mov rbp, rsp
    rbp = v6939;

    // 0x1418b4b1a: sub rsp, 0xb0
    rsp = t184;

    // 0x1418b4b21: mov rax, qword ptr [r12]
    rax = v6879;

    // 0x1418b4b29: mov rax, qword ptr [r12 + 8]
    rax = v5513;

    // 0x1418b4b3a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6900;

    // 0x1418b4b4c: xor rax, r15
    rax = t185;

    // 0x1418b4b5c: seta dl
    rdx = t186;

    // 0x1418b4b71: seta sil
    rsi = t187;

    // 0x1418b4b87: setb sil
    rsi = t188;

    // 0x1418b4b92: mov ebx, esi
    rbx = t189;

    // 0x1418b4b94: or bl, dl
    rbx = t190;

    // 0x1418b4b96: lea rcx, [rbp - 0xb0]
    rcx = t191;

    // 0x1418b4b9d: mov rdx, rcx
    rdx = v7082;

    // 0x1418b4ba0: mov r11, rcx
    r11 = v7082;

    // 0x1418b4ba3: sub rdx, r14
    rdx = t192;

    // 0x1418b4ba6: mov rdi, rdx
    rdi = v7088;

    // 0x1418b4ba9: sub rdi, rax
    rdi = t193;

    // 0x1418b4bb6: add r8, rdi
    r8 = t194;

    // 0x1418b4bb9: movzx ebx, bl
    rbx = t195;

    // 0x1418b4bbc: imul r8, rbx
    r8 = t196;

    // 0x1418b4bc0: add rax, r14
    rax = t197;

    // 0x1418b4bc3: add rax, r8
    rax = t198;

    // 0x1418b4bca: mov r9, qword ptr [r12 + 0x88]
    r9 = v5601;

    // 0x1418b4bda: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1418b4be6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v5672;

    // 0x1418b4bf5: mov r13, qword ptr [r12 + 0x170]
    r13 = v5725;

    // 0x1418b4c17: mov r12, r9
    r12 = v7151;

    // 0x1418b4c2b: xor rcx, r15
    rcx = t199;

    // 0x1418b4c2e: mov r8, rdx
    r8 = v7088;

    // 0x1418b4c31: sub r8, rcx
    r8 = t200;

    // 0x1418b4c3e: add r9, r8
    r9 = t201;

    // 0x1418b4c4b: xor r8, r15
    r8 = t202;

    // 0x1418b4c58: add r10, r8
    r10 = t203;

    // 0x1418b4c5b: imul r9, rbx
    r9 = t204;

    // 0x1418b4c6c: add rdi, rcx
    rdi = t205;

    // 0x1418b4c84: xor r8, r15
    r8 = t206;

    // 0x1418b4c94: lea r10, [r9 + r11]
    r10 = t207;

    // 0x1418b4c98: sub r10, r8
    r10 = t208;

    // 0x1418b4c9b: imul r10, rbx
    r10 = t209;

    // 0x1418b4cae: seta al
    rax = t210;

    // 0x1418b4cb1: add r9, r12
    r9 = t211;

    // 0x1418b4cb4: sub r9, r8
    r9 = t212;

    // 0x1418b4cb7: sub r9, r10
    r9 = t213;

    // 0x1418b4cba: add r8, rsi
    r8 = t214;

    // 0x1418b4cbd: mov r12, rsi
    r12 = v7153;

    // 0x1418b4cc4: add r8, r10
    r8 = t215;

    // 0x1418b4cc7: mov rsi, rax
    rsi = v7364;

    // 0x1418b4cce: imul r9, rax
    r9 = t216;

    // 0x1418b4cd2: add r8, r9
    r8 = t217;

    // 0x1418b4cdf: xor r9, r15
    r9 = t218;

    // 0x1418b4ce2: sub r9, r14
    r9 = t219;

    // 0x1418b4ce5: sub r9, rcx
    r9 = t220;

    // 0x1418b4cf2: add rax, r9
    rax = t221;

    // 0x1418b4cf5: imul rax, rsi
    rax = t222;

    // 0x1418b4cf9: add rax, rdi
    rax = t223;

    // 0x1418b4d17: lea rax, [r8 + r13]
    rax = t224;

    // 0x1418b4d25: and r9, rax
    r9 = t225;

    // 0x1418b4d28: mov rsi, r13
    rsi = v7181;

    // 0x1418b4d2b: shr rsi, 0x29
    rsi = t226;

    // 0x1418b4d32: adc esi, 0
    rsi = t227;

    // 0x1418b4d35: shl rsi, 0x29
    rsi = t228;

    // 0x1418b4d39: or rsi, r9
    rsi = t229;

    // 0x1418b4d3c: lea rax, [rbp - 0xb0]
    rax = t191;

    // 0x1418b4d43: sub rax, rsi
    rax = t230;

    // 0x1418b4d46: imul rax, rbx
    rax = t231;

    // 0x1418b4d58: xor r8, r15
    r8 = t232;

    // 0x1418b4d5f: add r8, r14
    r8 = t233;

    // 0x1418b4d62: sub r8, rsi
    r8 = t234;

    // 0x1418b4d65: sub r8, rax
    r8 = t235;

    // 0x1418b4d72: add rax, r8
    rax = t236;

    // 0x1418b4d75: mov rdi, rax
    rdi = v7639;

    // 0x1418b4d82: xor r9, r15
    r9 = t237;

    // 0x1418b4d85: sub rdx, r9
    rdx = t238;

    // 0x1418b4d92: add r8, rdx
    r8 = t239;

    // 0x1418b4d95: imul r8, rbx
    r8 = t240;

    // 0x1418b4d99: add r9, r14
    r9 = t241;

    // 0x1418b4d9c: add r9, r8
    r9 = t242;

    // 0x1418b4da9: xor r8, r15
    r8 = t243;

    // 0x1418b4db6: mov rax, qword ptr [rbp - 0x48]
    rax = v7183;

    // 0x1418b4dba: mov rbx, rax
    rbx = v7707;

    // 0x1418b4dbd: xor rbx, r10
    rbx = v7705;

    // 0x1418b4dc4: mov rcx, rbx
    rcx = v7718;

    // 0x1418b4dcb: mov r11, rbx
    r11 = v7718;

    // 0x1418b4de2: add rcx, r8
    rcx = t244;

    // 0x1418b4dfa: mov rbx, rax
    rbx = v7707;

    // 0x1418b4dfd: mov rdx, rax
    rdx = v7707;

    // 0x1418b4e00: xor rbx, r10
    rbx = v7787;

    // 0x1418b4e07: mov rcx, rbx
    rcx = v7800;

    // 0x1418b4e0e: mov r8, rbx
    r8 = v7800;

    // 0x1418b4e2c: xor rax, r13
    rax = v7847;

    // 0x1418b4e33: mov rcx, rax
    rcx = v7856;

    // 0x1418b4e3a: mov rbx, rax
    rbx = v7856;

    // 0x1418b4e41: shr rbx, cl
    rbx = v7871;

    // 0x1418b4e65: mov r11, rdx
    r11 = v7791;

    // 0x1418b4e68: xor r11, rax
    r11 = v7913;

    // 0x1418b4e6f: mov rcx, r11
    rcx = v7924;

    // 0x1418b4e76: mov r13, r11
    r13 = v7924;

    // 0x1418b4ea4: imul rdi, qword ptr [rbp - 0x18]
    rdi = t245;

    // 0x1418b4ebf: mov r11, rdx
    r11 = v7791;

    // 0x1418b4ec2: xor r11, rax
    r11 = v8020;

    // 0x1418b4ec9: mov rcx, r11
    rcx = v8031;

    // 0x1418b4ed0: mov r13, r11
    r13 = v8031;

    // 0x1418b4f09: mov r13, qword ptr [rbp - 0x38]
    r13 = v6974;

    // 0x1418b4f0d: mov rbx, r13
    rbx = v8110;

    // 0x1418b4f10: xor rbx, r10
    rbx = t246;

    // 0x1418b4f13: imul rbx, r10
    rbx = t247;

    // 0x1418b4f17: mov rcx, rbx
    rcx = v8121;

    // 0x1418b4f1a: shr rcx, 0x3c
    rcx = t248;

    // 0x1418b4f1e: mov r11, rbx
    r11 = v8121;

    // 0x1418b4f21: shr r11, 0x20
    r11 = t249;

    // 0x1418b4f25: shr r11, cl
    r11 = t250;

    // 0x1418b4f32: mov rax, r13
    rax = v8110;

    // 0x1418b4f35: mov r14, r13
    r14 = v8110;

    // 0x1418b4f38: xor rax, rdx
    rax = t251;

    // 0x1418b4f3b: imul rax, rdx
    rax = t252;

    // 0x1418b4f3f: mov rcx, rax
    rcx = v8163;

    // 0x1418b4f42: shr rcx, 0x3c
    rcx = t253;

    // 0x1418b4f46: mov r13, rax
    r13 = v8163;

    // 0x1418b4f49: shr r13, 0x20
    r13 = t254;

    // 0x1418b4f4d: shr r13, cl
    r13 = t255;

    // 0x1418b4f50: xor r11, rbx
    r11 = t256;

    // 0x1418b4f53: imul r11, r10
    r11 = t257;

    // 0x1418b4f57: xor r13, rax
    r13 = t258;

    // 0x1418b4f5a: imul r13, rdx
    r13 = t259;

    // 0x1418b4f5e: xor r13, r11
    r13 = t260;

    // 0x1418b4f6b: xor r10, r13
    r10 = t261;

    // 0x1418b4f78: mov rdx, r14
    rdx = v8154;

    // 0x1418b4f7b: xor rdx, rax
    rdx = t262;

    // 0x1418b4f7e: imul rdx, rax
    rdx = t263;

    // 0x1418b4f82: mov rcx, rdx
    rcx = v8241;

    // 0x1418b4f85: shr rcx, 0x3c
    rcx = t264;

    // 0x1418b4f89: mov r13, rdx
    r13 = v8241;

    // 0x1418b4f8c: shr r13, 0x20
    r13 = t265;

    // 0x1418b4f90: shr r13, cl
    r13 = t266;

    // 0x1418b4f93: xor r13, rdx
    r13 = t267;

    // 0x1418b4f96: imul r13, rax
    r13 = t268;

    // 0x1418b4f9a: xor r13, r11
    r13 = t269;

    // 0x1418b4fa7: xor rbx, r13
    rbx = t270;

    // 0x1418b4fb4: mov rdx, r14
    rdx = v8154;

    // 0x1418b4fb7: xor rdx, rax
    rdx = t271;

    // 0x1418b4fba: imul rdx, rax
    rdx = t272;

    // 0x1418b4fbe: mov rcx, rdx
    rcx = v8308;

    // 0x1418b4fc1: shr rcx, 0x3c
    rcx = t273;

    // 0x1418b4fc5: mov r13, rdx
    r13 = v8308;

    // 0x1418b4fc8: shr r13, 0x20
    r13 = t274;

    // 0x1418b4fcc: shr r13, cl
    r13 = t275;

    // 0x1418b4fcf: or rbx, r10
    rbx = t276;

    // 0x1418b4fd2: xor r13, rdx
    r13 = t277;

    // 0x1418b4fd5: imul r13, rax
    r13 = t278;

    // 0x1418b4fd9: xor r13, r11
    r13 = t279;

    // 0x1418b4fe6: xor rax, r13
    rax = t280;

    // 0x1418b4fe9: mov r12, r15
    r12 = v6989;

    // 0x1418b4fec: mov ecx, r12d
    rcx = t281;

    // 0x1418b4fef: mov r10d, dword ptr [rbp - 0x20]
    r10 = t282;

    // 0x1418b4ff3: and ecx, r10d
    rcx = t283;

    // 0x1418b5004: sub r13, r8
    r13 = v8398;

    // 0x1418b500e: imul r13, rcx
    r13 = t284;

    // 0x1418b5014: or rax, rbx
    rax = t285;

    // 0x1418b5017: sete cl
    rcx = t286;

    // 0x1418b501a: mov rdi, rcx
    rdi = v8434;

    // 0x1418b5027: mov rbx, r14
    rbx = v8154;

    // 0x1418b502a: xor rbx, rax
    rbx = t287;

    // 0x1418b502d: imul rbx, rax
    rbx = t288;

    // 0x1418b5031: mov rcx, rbx
    rcx = v8449;

    // 0x1418b5034: shr rcx, 0x3c
    rcx = t289;

    // 0x1418b5038: mov rdx, rbx
    rdx = v8449;

    // 0x1418b503b: shr rdx, 0x20
    rdx = t290;

    // 0x1418b503f: shr rdx, cl
    rdx = t291;

    // 0x1418b5042: and edi, r10d
    rdi = t292;

    // 0x1418b5045: mov r10, rdi
    r10 = v8479;

    // 0x1418b504c: xor rdx, rbx
    rdx = t293;

    // 0x1418b504f: imul rdx, rax
    rdx = t294;

    // 0x1418b5053: xor rdx, r11
    rdx = t295;

    // 0x1418b5056: add r13, r8
    r13 = v8416;

    // 0x1418b5059: sub rdx, r13
    rdx = t296;

    // 0x1418b5066: add rbx, rdx
    rbx = t297;

    // 0x1418b5073: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7155;

    // 0x1418b5077: mov r8, rdi
    r8 = v8545;

    // 0x1418b507a: xor r8, rax
    r8 = t298;

    // 0x1418b507d: imul r8, rax
    r8 = t299;

    // 0x1418b5081: mov rcx, r8
    rcx = v8556;

    // 0x1418b5084: shr rcx, 0x3c
    rcx = t300;

    // 0x1418b5088: mov rdx, r8
    rdx = v8556;

    // 0x1418b508b: shr rdx, 0x20
    rdx = t301;

    // 0x1418b508f: shr rdx, cl
    rdx = t302;

    // 0x1418b5092: imul rbx, r10
    rbx = t303;

    // 0x1418b5096: add rbx, r13
    rbx = t304;

    // 0x1418b5099: xor rdx, r8
    rdx = t305;

    // 0x1418b509c: imul rdx, rax
    rdx = t306;

    // 0x1418b50aa: mov r11, rdi
    r11 = v8545;

    // 0x1418b50ad: xor r11, rax
    r11 = t307;

    // 0x1418b50b0: imul r11, rax
    r11 = t308;

    // 0x1418b50b4: mov rcx, r11
    rcx = v8619;

    // 0x1418b50b7: shr rcx, 0x3c
    rcx = t309;

    // 0x1418b50bb: mov r8, r11
    r8 = v8619;

    // 0x1418b50be: shr r8, 0x20
    r8 = t310;

    // 0x1418b50c2: shr r8, cl
    r8 = t311;

    // 0x1418b50c5: xor r8, r11
    r8 = t312;

    // 0x1418b50c8: imul r8, rax
    r8 = t313;

    // 0x1418b50cc: xor r8, rdx
    r8 = t314;

    // 0x1418b50d9: mov r11, rdi
    r11 = v8545;

    // 0x1418b50dc: xor r11, rax
    r11 = t315;

    // 0x1418b50df: imul r11, rax
    r11 = t316;

    // 0x1418b50e3: mov rcx, r11
    rcx = v8677;

    // 0x1418b50e6: shr rcx, 0x3c
    rcx = t317;

    // 0x1418b50ea: mov r13, r11
    r13 = v8677;

    // 0x1418b50ed: shr r13, 0x20
    r13 = t318;

    // 0x1418b50f1: shr r13, cl
    r13 = t319;

    // 0x1418b50fe: xor rcx, r8
    rcx = t320;

    // 0x1418b5101: xor r13, r11
    r13 = t321;

    // 0x1418b5104: imul r13, rax
    r13 = t322;

    // 0x1418b5108: xor r13, rdx
    r13 = t323;

    // 0x1418b5115: xor rax, r13
    rax = t324;

    // 0x1418b5118: mov r8d, r12d
    r8 = t325;

    // 0x1418b511f: mov r10b, byte ptr [rbp - 0x10]
    r10 = t326;

    // 0x1418b5123: and r8b, r10b
    r8 = t327;

    // 0x1418b5130: sub r15, rbx
    r15 = t328;

    // 0x1418b5133: movzx r8d, r8b
    r8 = t329;

    // 0x1418b513b: imul r15, r8
    r15 = t330;

    // 0x1418b513f: or rax, rcx
    rax = t331;

    // 0x1418b5142: mov rax, qword ptr [rbp - 0x28]
    rax = v7578;

    // 0x1418b5146: lea rax, [rax + rsi]
    rax = t332;

    // 0x1418b514a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7989;

    // 0x1418b514e: mov r13, qword ptr [rcx + rax]
    r13 = v7483;

    // 0x1418b5152: sete al
    rax = t333;

    // 0x1418b515f: mov r8, rdi
    r8 = v8545;

    // 0x1418b5162: xor r8, rsi
    r8 = t334;

    // 0x1418b5165: imul r8, rsi
    r8 = t335;

    // 0x1418b5169: mov rcx, r8
    rcx = v8822;

    // 0x1418b516c: shr rcx, 0x3c
    rcx = t336;

    // 0x1418b5170: mov r14, r8
    r14 = v8822;

    // 0x1418b5173: shr r14, 0x20
    r14 = t337;

    // 0x1418b5177: shr r14, cl
    r14 = t338;

    // 0x1418b5184: mov r11, qword ptr [rbp - 8]
    r11 = v7757;

    // 0x1418b518c: xor r14, r8
    r14 = t339;

    // 0x1418b518f: imul r14, rsi
    r14 = t340;

    // 0x1418b5193: and al, r10b
    rax = t341;

    // 0x1418b5196: xor r14, rdx
    r14 = t342;

    // 0x1418b51ab: sete cl
    rcx = t343;

    // 0x1418b51ae: movzx eax, al
    rax = t344;

    // 0x1418b51b1: and ecx, eax
    rcx = t345;

    // 0x1418b51b3: mov r9, rcx
    r9 = v8910;

    // 0x1418b51c4: mov rsi, rdi
    rsi = v8545;

    // 0x1418b51c7: xor rsi, rax
    rsi = t346;

    // 0x1418b51ca: imul rsi, rax
    rsi = t347;

    // 0x1418b51ce: mov rcx, rsi
    rcx = v8941;

    // 0x1418b51d1: shr rcx, 0x3c
    rcx = t348;

    // 0x1418b51d5: mov rdi, rsi
    rdi = v8941;

    // 0x1418b51d8: shr rdi, 0x20
    rdi = t349;

    // 0x1418b51dc: shr rdi, cl
    rdi = t350;

    // 0x1418b51df: xor rdi, rsi
    rdi = t351;

    // 0x1418b51e2: imul rdi, rax
    rdi = t352;

    // 0x1418b51e6: xor rdi, rdx
    rdi = t353;

    // 0x1418b51ed: mov rax, rdi
    rax = v8981;

    // 0x1418b51f0: mov r11, rbx
    r11 = v8589;

    // 0x1418b51f3: sub rax, rbx
    rax = t354;

    // 0x1418b51f6: sub rax, r15
    rax = t355;

    // 0x1418b5203: add r14, rax
    r14 = t356;

    // 0x1418b5210: mov rsi, r13
    rsi = v8807;

    // 0x1418b5213: xor rsi, rdx
    rsi = t357;

    // 0x1418b5216: imul rsi, rdx
    rsi = t358;

    // 0x1418b521a: mov rcx, rsi
    rcx = v9040;

    // 0x1418b521d: shr rcx, 0x3c
    rcx = t359;

    // 0x1418b5221: mov rax, rsi
    rax = v9040;

    // 0x1418b5224: shr rax, 0x20
    rax = t360;

    // 0x1418b5228: shr rax, cl
    rax = t361;

    // 0x1418b522b: xor rax, rsi
    rax = t362;

    // 0x1418b5238: mov r8, r13
    r8 = v8807;

    // 0x1418b523b: xor r8, rdi
    r8 = t363;

    // 0x1418b523e: imul r8, rdi
    r8 = t364;

    // 0x1418b5242: mov rcx, r8
    rcx = v9087;

    // 0x1418b5245: shr rcx, 0x3c
    rcx = t365;

    // 0x1418b5249: mov rsi, r8
    rsi = v9087;

    // 0x1418b524c: shr rsi, 0x20
    rsi = t366;

    // 0x1418b5250: shr rsi, cl
    rsi = t367;

    // 0x1418b5253: imul rax, rdx
    rax = t368;

    // 0x1418b5257: xor rsi, r8
    rsi = t369;

    // 0x1418b525a: imul rsi, rdi
    rsi = t370;

    // 0x1418b525e: xor rsi, rax
    rsi = t371;

    // 0x1418b526b: mov rdi, r13
    rdi = v8807;

    // 0x1418b526e: xor rdi, rdx
    rdi = t372;

    // 0x1418b5271: imul rdi, rdx
    rdi = t373;

    // 0x1418b5275: mov rcx, rdi
    rcx = v9149;

    // 0x1418b5278: shr rcx, 0x3c
    rcx = t374;

    // 0x1418b527c: mov r8, rdi
    r8 = v9149;

    // 0x1418b527f: shr r8, 0x20
    r8 = t375;

    // 0x1418b5283: shr r8, cl
    r8 = t376;

    // 0x1418b5290: xor rcx, rsi
    rcx = t377;

    // 0x1418b5293: xor r8, rdi
    r8 = t378;

    // 0x1418b5296: imul r8, rdx
    r8 = t379;

    // 0x1418b529a: xor r8, rax
    r8 = t380;

    // 0x1418b52a7: xor rdx, r8
    rdx = t381;

    // 0x1418b52aa: imul r14, r9
    r14 = t382;

    // 0x1418b52b2: mov r8d, r12d
    r8 = t383;

    // 0x1418b52b5: mov r10, qword ptr [rbp - 0x18]
    r10 = v7364;

    // 0x1418b52b9: and r8b, r10b
    r8 = t384;

    // 0x1418b52bc: lea rsi, [r15 + r14]
    rsi = t385;

    // 0x1418b52c0: mov rbx, r15
    rbx = v8790;

    // 0x1418b52c3: add rsi, r11
    rsi = t386;

    // 0x1418b52c6: mov r15, r11
    r15 = v9001;

    // 0x1418b52d3: sub rdi, rsi
    rdi = t387;

    // 0x1418b52d6: movzx r8d, r8b
    r8 = t388;

    // 0x1418b52de: imul rdi, r8
    rdi = t389;

    // 0x1418b52e2: or rdx, rcx
    rdx = t390;

    // 0x1418b52e5: sete dl
    rdx = t391;

    // 0x1418b52e8: and dl, r10b
    rdx = t392;

    // 0x1418b52f5: mov r12, r13
    r12 = v8807;

    // 0x1418b52f8: xor r12, r14
    r12 = t393;

    // 0x1418b52fb: imul r12, r14
    r12 = t394;

    // 0x1418b52ff: mov rcx, r12
    rcx = v9311;

    // 0x1418b5302: shr rcx, 0x3c
    rcx = t395;

    // 0x1418b5306: mov r11, r12
    r11 = v9311;

    // 0x1418b5309: shr r11, 0x20
    r11 = t396;

    // 0x1418b530d: shr r11, cl
    r11 = t397;

    // 0x1418b5310: xor r11, r12
    r11 = t398;

    // 0x1418b5313: imul r11, r14
    r11 = t399;

    // 0x1418b5317: xor r11, rax
    r11 = t400;

    // 0x1418b532d: sete r14b
    r14 = t401;

    // 0x1418b5331: movzx ecx, dl
    rcx = t402;

    // 0x1418b5334: and r14d, ecx
    r14 = t403;

    // 0x1418b5341: mov r12, r13
    r12 = v8807;

    // 0x1418b5344: xor r12, r11
    r12 = t404;

    // 0x1418b5347: imul r12, r11
    r12 = t405;

    // 0x1418b534b: mov rcx, r12
    rcx = v9395;

    // 0x1418b534e: shr rcx, 0x3c
    rcx = t406;

    // 0x1418b5352: mov rdx, r12
    rdx = v9395;

    // 0x1418b5355: shr rdx, 0x20
    rdx = t407;

    // 0x1418b5359: shr rdx, cl
    rdx = t408;

    // 0x1418b535c: xor rdx, r12
    rdx = t409;

    // 0x1418b535f: imul rdx, r11
    rdx = t410;

    // 0x1418b5363: xor rdx, rax
    rdx = t411;

    // 0x1418b5370: add rax, rdx
    rax = t412;

    // 0x1418b5377: sub rdx, r15
    rdx = t413;

    // 0x1418b537a: sub rdx, rbx
    rdx = t414;

    // 0x1418b537d: sub rdx, qword ptr [rbp - 8]
    rdx = t415;

    // 0x1418b5381: sub rdx, rdi
    rdx = t416;

    // 0x1418b538e: add r11, rdx
    r11 = t417;

    // 0x1418b5391: add rsi, qword ptr [rbp - 0x50]
    rsi = t418;

    // 0x1418b5395: add rsi, rdi
    rsi = t419;

    // 0x1418b53a2: add rax, rsi
    rax = t420;

    // 0x1418b53a5: imul r11, r14
    r11 = t421;

    // 0x1418b53a9: add rax, r11
    rax = t422;

    // 0x1418b53ac: mov rcx, rax
    rcx = v9535;

    // 0x1418b53bd: mov rax, qword ptr [rbp - 0x58]
    rax = v6989;

    // 0x1418b53c1: xor rbx, rax
    rbx = t423;

    // 0x1418b53ce: xor rdi, rax
    rdi = t424;

    // 0x1418b53db: xor r9, rax
    r9 = t425;

    // 0x1418b53e8: xor r10, rax
    r10 = t426;

    // 0x1418b53eb: mov r11d, eax
    r11 = t427;

    // 0x1418b53ee: not r11b
    r11 = t428;

    // 0x1418b53f1: movzx r15d, r11b
    r15 = t429;

    // 0x1418b53f5: and r15d, 1
    r15 = t430;

    // 0x1418b53f9: or r15, qword ptr [rbp - 0xa0]
    r15 = t431;

    // 0x1418b5400: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6856;

    // 0x1418b5407: mov r11, qword ptr [rbp - 0x38]
    r11 = v6974;

    // 0x1418b540b: mov r8, r13
    r8 = v8807;

    // 0x1418b540e: sub r11, r13
    r11 = t432;

    // 0x1418b5411: mov r13, qword ptr [rbp - 0x68]
    r13 = v8777;

    // 0x1418b5415: or r13, qword ptr [rbp - 0x10]
    r13 = t433;

    // 0x1418b5419: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9267;

    // 0x1418b541d: or r15, rdx
    r15 = t434;

    // 0x1418b5420: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8479;

    // 0x1418b5424: or r15, rcx
    r15 = t435;

    // 0x1418b5427: or r15, r13
    r15 = t436;

    // 0x1418b542a: or r15, r14
    r15 = t437;

    // 0x1418b542d: imul r11, r15
    r11 = t438;

    // 0x1418b5431: add r11, r8
    r11 = t439;

    // 0x1418b5438: mov r11, qword ptr [rbp - 0x48]
    r11 = v7183;

    // 0x1418b543c: mov r12, qword ptr [rbp - 0x88]
    r12 = v7284;

    // 0x1418b5443: sub r12, r11
    r12 = v9709;

    // 0x1418b5446: imul r12, qword ptr [rbp - 0x40]
    r12 = t440;

    // 0x1418b544b: mov rax, qword ptr [rbp - 0x98]
    rax = v7151;

    // 0x1418b5452: sub rax, r11
    rax = v9723;

    // 0x1418b5455: add r11, r12
    r11 = v9719;

    // 0x1418b5458: sub rax, r12
    rax = t441;

    // 0x1418b545b: mov r12, rdx
    r12 = v9652;

    // 0x1418b545e: or r12, rcx
    r12 = t442;

    // 0x1418b5461: or r12, r13
    r12 = t443;

    // 0x1418b5464: or r12, r14
    r12 = t444;

    // 0x1418b5467: imul r12, rax
    r12 = t445;

    // 0x1418b546b: add r12, r11
    r12 = t446;

    // 0x1418b5475: mov r12, qword ptr [rbp - 0x78]
    r12 = v6987;

    // 0x1418b5479: mov rax, qword ptr [rbp - 0xa8]
    rax = v7168;

    // 0x1418b5480: sub rax, r12
    rax = t447;

    // 0x1418b5483: sub rax, rbx
    rax = t448;

    // 0x1418b5490: add r11, rax
    r11 = t449;

    // 0x1418b5493: add rbx, r12
    rbx = t450;

    // 0x1418b54a0: add r12, rbx
    r12 = t451;

    // 0x1418b54a3: imul r11, r15
    r11 = t452;

    // 0x1418b54a7: add r12, r11
    r12 = t453;

    // 0x1418b54b1: mov rax, qword ptr [rbp - 0x90]
    rax = v7181;

    // 0x1418b54b8: sub rax, rdi
    rax = t454;

    // 0x1418b54c5: add r11, rax
    r11 = t455;

    // 0x1418b54c8: imul r11, r15
    r11 = t456;

    // 0x1418b54d6: add rbx, rdi
    rbx = t457;

    // 0x1418b54d9: add rbx, r11
    rbx = t458;

    // 0x1418b54e3: sub r8, r9
    r8 = t459;

    // 0x1418b54f0: add rdi, r8
    rdi = t460;

    // 0x1418b54fd: add r11, r9
    r11 = t461;

    // 0x1418b5500: or rdx, r14
    rdx = t462;

    // 0x1418b5503: imul rdi, rdx
    rdi = t463;

    // 0x1418b5507: mov rbx, rdx
    rbx = v9947;

    // 0x1418b550a: add r11, rdi
    r11 = t464;

    // 0x1418b5514: mov r12, rsi
    r12 = v9618;

    // 0x1418b5521: add rsi, qword ptr [rbp - 0x30]
    rsi = t465;

    // 0x1418b5525: imul rsi, qword ptr [rbp - 0x10]
    rsi = t466;

    // 0x1418b552a: mov r9, qword ptr [rbp - 0x50]
    r9 = v6961;

    // 0x1418b552e: mov r8, qword ptr [rbp - 0x80]
    r8 = v7153;

    // 0x1418b5532: lea rdi, [r8 + r9]
    rdi = t467;

    // 0x1418b5536: add r9, rsi
    r9 = t468;

    // 0x1418b5539: sub r10, r8
    r10 = t469;

    // 0x1418b553c: sub r10, r9
    r10 = t470;

    // 0x1418b5549: add r9, r10
    r9 = t471;

    // 0x1418b5556: add rdx, rdi
    rdx = t472;

    // 0x1418b5559: imul r9, rbx
    r9 = t473;

    // 0x1418b555d: add rsi, rdx
    rsi = t474;

    // 0x1418b5560: add rsi, r9
    rsi = t475;

    // 0x1418b556b: mov rax, qword ptr [rbp - 0x18]
    rax = v9444;

    // 0x1418b556f: imul rax, r14
    rax = t476;

    // 0x1418b5573: lea rcx, [rax + rdx]
    rcx = t477;

    // 0x1418b5577: add rcx, 0x52dda
    rcx = t478;

    // 0x1418b5586: mov rax, qword ptr [rbp - 0x20]
    rax = v8479;

    // 0x1418b558a: or rax, qword ptr [rbp - 0x40]
    rax = t479;

    // 0x1418b5598: imul rcx, rax
    rcx = t480;

    // 0x1418b55a6: imul rax, rdx
    rax = t481;

    // 0x1418b55b4: add rdx, rax
    rdx = t482;

    // 0x1418b55b7: imul rdx, r13
    rdx = t483;

    // 0x1418b55bb: sub rax, rdx
    rax = t484;

    // 0x1418b55c8: add rsi, rax
    rsi = t485;

    // 0x1418b55cb: imul rsi, rbx
    rsi = t486;

    // 0x1418b55cf: add rcx, r8
    rcx = t487;

    // 0x1418b55d2: add rcx, rdx
    rcx = t488;

    // 0x1418b55d5: add rcx, rsi
    rcx = t489;

    // 0x1418b55e2: add rdx, rcx
    rdx = t490;

    // 0x1418b55e5: add rdx, qword ptr [rbp - 8]
    rdx = t491;

    // 0x1418b55e9: add rsp, 0xb0
    rsp = t492;

    // 0x1418b55f0: pop rbp
    rbp = v6035;
    rsp = t493;

    // 0x1403dac2c: mov rsp, r12
    rsp = v9979;

    // 0x1403dac2f: call 0x14038d18e
    rsp = t494;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9688;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v9776;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9847;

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
    rdx = v9900;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t495;

    // 0x1403dac34: lea rsp, [rsp + 0x1c0]
    rsp = t496;

    // 0x1403dac3c: ret
    rsp = t497;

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
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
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

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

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

    // 0x1403fbda9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d032: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d040: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14008d055: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1418b4b16: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418b4b25: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1418b4b2e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1418b4b59: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb0f4231baaeef4d6;

    // 0x1418b4b6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd3326ac38975ca1a;

    // 0x1418b4b75: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1418b4b84: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd3326ac38975ca19;

    // 0x1418b4b8b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2903;

    // 0x1418b4bc6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1418b4be2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v2996;

    // 0x1418b4bee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3009;

    // 0x1418b4c05: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3024;

    // 0x1418b4c13: mov qword ptr [r8 + rax], r9
    *(uint8_t*)0x7fff001fed87 = t596;
    *(uint8_t*)0x7fff001fed86 = t597;
    *(uint8_t*)0x7fff001fed85 = t598;
    *(uint8_t*)0x7fff001fed84 = t599;
    *(uint8_t*)0x7fff001fed83 = t600;
    *(uint8_t*)0x7fff001fed82 = t601;
    *(uint8_t*)0x7fff001fed81 = t602;
    *(uint64_t*)0x7fff001fed80 = v2992;

    // 0x1418b4c1a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t596;
    *(uint8_t*)0x7fff001fed9e = t597;
    *(uint8_t*)0x7fff001fed9d = t598;
    *(uint8_t*)0x7fff001fed9c = t599;
    *(uint8_t*)0x7fff001fed9b = t600;
    *(uint8_t*)0x7fff001fed9a = t601;
    *(uint8_t*)0x7fff001fed99 = t602;
    *(uint64_t*)0x7fff001fed98 = v2992;

    // 0x1418b4c6f: mov qword ptr [r9 + rdi], r10
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x1418b4c73: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xb7;
    *(uint8_t*)0x7fff001fedad = 0xbb;
    *(uint8_t*)0x7fff001fedac = 0xf1;
    *(uint8_t*)0x7fff001fedab = 0x56;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v3125;

    // 0x1418b4cab: cmp r15, r11
    *(bytes<0>*)<sym> = 0x5e6d772001174f3a;

    // 0x1418b4cc0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2994;

    // 0x1418b4cca: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3205;

    // 0x1418b4d06: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3324;

    // 0x1418b4d10: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t603;
    *(uint8_t*)0x7fff001feda6 = t604;
    *(uint8_t*)0x7fff001feda5 = t605;
    *(uint8_t*)0x7fff001feda4 = t606;
    *(uint8_t*)0x7fff001feda3 = t607;
    *(uint8_t*)0x7fff001feda2 = t608;
    *(uint8_t*)0x7fff001feda1 = t609;
    *(uint64_t*)0x7fff001feda0 = v3022;

    // 0x1418b4d2f: cmp r9, r8
    *(bytes<0>*)<sym> = t610;

    // 0x1418b4d32: adc esi, 0
    *(bytes<0>*)<sym> = t611;

    // 0x1418b4d4a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t612;
    *(uint8_t*)0x7fff001fee0e = t613;
    *(uint8_t*)0x7fff001fee0d = t614;
    *(uint8_t*)0x7fff001fee0c = t615;
    *(uint8_t*)0x7fff001fee0b = t616;
    *(uint8_t*)0x7fff001fee0a = t617;
    *(uint8_t*)0x7fff001fee09 = t618;
    *(uint64_t*)0x7fff001fee08 = v3419;

    // 0x1418b4d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1418b4de5: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3598;

    // 0x1418b4ea9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t619;
    *(uint8_t*)0x7fff001fedd6 = t620;
    *(uint8_t*)0x7fff001fedd5 = t621;
    *(uint8_t*)0x7fff001fedd4 = t622;
    *(uint8_t*)0x7fff001fedd3 = t623;
    *(uint8_t*)0x7fff001fedd2 = t624;
    *(uint8_t*)0x7fff001fedd1 = t625;
    *(uint64_t*)0x7fff001fedd0 = v3830;

    // 0x1418b4ef1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x39a9e9d7a6cbeab3;

    // 0x1418b4ff6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4218;

    // 0x1418b5042: and edi, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x1418b5048: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t627;
    *(uint8_t*)0x7fff001fee16 = t628;
    *(uint8_t*)0x7fff001fee15 = t629;
    *(uint8_t*)0x7fff001fee14 = t630;
    *(uint8_t*)0x7fff001fee13 = t631;
    *(uint8_t*)0x7fff001fee12 = t632;
    *(uint8_t*)0x7fff001fee11 = t633;
    *(uint64_t*)0x7fff001fee10 = v4317;

    // 0x1418b511b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x1418b5137: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4612;

    // 0x1418b5188: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001fed87 = 0x7a;
    *(uint8_t*)0x7fff001fed86 = 0x37;
    *(uint8_t*)0x7fff001fed85 = 0xb3;
    *(uint8_t*)0x7fff001fed84 = 0xcb;
    *(uint8_t*)0x7fff001fed83 = 0x82;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0x74;
    *(uint64_t*)0x7fff001fed80 = v4688;

    // 0x1418b51a3: cmp r14, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x1418b51ae: movzx eax, al
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x1418b51b1: and ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1418b51b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t638;
    *(uint8_t*)0x7fff001fee26 = t639;
    *(uint8_t*)0x7fff001fee25 = t640;
    *(uint8_t*)0x7fff001fee24 = t641;
    *(uint8_t*)0x7fff001fee23 = t642;
    *(uint8_t*)0x7fff001fee22 = t643;
    *(uint8_t*)0x7fff001fee21 = t644;
    *(uint64_t*)0x7fff001fee20 = v4745;

    // 0x1418b51e9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v4816;

    // 0x1418b52ae: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t652;
    *(uint8_t*)0x7fff001fee2e = t653;
    *(uint8_t*)0x7fff001fee2d = t654;
    *(uint8_t*)0x7fff001fee2c = t655;
    *(uint8_t*)0x7fff001fee2b = t656;
    *(uint8_t*)0x7fff001fee2a = t657;
    *(uint8_t*)0x7fff001fee29 = t658;
    *(uint64_t*)0x7fff001fee28 = v5049;

    // 0x1418b52da: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5099;

    // 0x1418b5324: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e170992f84913c8;

    // 0x1418b5373: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5273;

    // 0x1418b53af: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t659;
    *(uint8_t*)0x7fff001fee2e = t660;
    *(uint8_t*)0x7fff001fee2d = t661;
    *(uint8_t*)0x7fff001fee2c = t662;
    *(uint8_t*)0x7fff001fee2b = t663;
    *(uint8_t*)0x7fff001fee2a = t664;
    *(uint8_t*)0x7fff001fee29 = t665;
    *(uint64_t*)0x7fff001fee28 = v5364;

    // 0x1418b5404: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v5372;

    // 0x1418b5434: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v5513;

    // 0x1418b546e: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t680;
    *(uint8_t*)0x7fff001feece = t681;
    *(uint8_t*)0x7fff001feecd = t682;
    *(uint8_t*)0x7fff001feecc = t683;
    *(uint8_t*)0x7fff001feecb = t684;
    *(uint8_t*)0x7fff001feeca = t685;
    *(uint8_t*)0x7fff001feec9 = t686;
    *(uint64_t*)0x7fff001feec8 = v5601;

    // 0x1418b54aa: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t687;
    *(uint8_t*)0x7fff001fef36 = t688;
    *(uint8_t*)0x7fff001fef35 = t689;
    *(uint8_t*)0x7fff001fef34 = t690;
    *(uint8_t*)0x7fff001fef33 = t691;
    *(uint8_t*)0x7fff001fef32 = t692;
    *(uint8_t*)0x7fff001fef31 = t693;
    *(uint64_t*)0x7fff001fef30 = v5672;

    // 0x1418b54dc: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t694;
    *(uint8_t*)0x7fff001fefb6 = t695;
    *(uint8_t*)0x7fff001fefb5 = t696;
    *(uint8_t*)0x7fff001fefb4 = t697;
    *(uint8_t*)0x7fff001fefb3 = t698;
    *(uint8_t*)0x7fff001fefb2 = t699;
    *(uint8_t*)0x7fff001fefb1 = t700;
    *(uint64_t*)0x7fff001fefb0 = v5725;

    // 0x1418b550d: mov qword ptr [rsi + 0x198], r11
    *(uint64_t*)0x7fff001fefd8 = v5785;

    // 0x1418b5563: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t701;
    *(uint8_t*)0x7fff001fefe6 = t702;
    *(uint8_t*)0x7fff001fefe5 = t703;
    *(uint8_t*)0x7fff001fefe4 = t704;
    *(uint8_t*)0x7fff001fefe3 = t705;
    *(uint8_t*)0x7fff001fefe2 = t706;
    *(uint8_t*)0x7fff001fefe1 = t707;
    *(uint64_t*)0x7fff001fefe0 = v5882;

    // 0x1418b557e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v5909;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6039;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5734;
    *(uint8_t*)0x7fff001ff00e = v5735;
    *(uint8_t*)0x7fff001ff00d = v5736;
    *(uint8_t*)0x7fff001ff00c = v5737;
    *(uint8_t*)0x7fff001ff00b = v5738;
    *(uint8_t*)0x7fff001ff00a = v5739;
    *(uint8_t*)0x7fff001ff009 = v5740;
    *(uint128_t*)0x7fff001ff008 = v6125;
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
    *(bytes<0>*)<sym> = t709;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6186;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6277;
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
    *(bytes<0>*)<sym> = t711;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6338;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5681;
    *(uint8_t*)0x7fff001fef8e = v5682;
    *(uint8_t*)0x7fff001fef8d = v5683;
    *(uint8_t*)0x7fff001fef8c = v5684;
    *(uint8_t*)0x7fff001fef8b = v5685;
    *(uint8_t*)0x7fff001fef8a = v5686;
    *(uint8_t*)0x7fff001fef89 = v5687;
    *(uint128_t*)0x7fff001fef88 = v6369;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t713;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6400;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5610;
    *(uint8_t*)0x7fff001fef26 = v5611;
    *(uint8_t*)0x7fff001fef25 = v5612;
    *(uint8_t*)0x7fff001fef24 = v5613;
    *(uint8_t*)0x7fff001fef23 = v5614;
    *(uint8_t*)0x7fff001fef22 = v5615;
    *(uint8_t*)0x7fff001fef21 = v5616;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6581;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6672;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6733;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5522;
    *(uint8_t*)0x7fff001feea6 = v5523;
    *(uint8_t*)0x7fff001feea5 = v5524;
    *(uint8_t*)0x7fff001feea4 = v5525;
    *(uint8_t*)0x7fff001feea3 = v5526;
    *(uint8_t*)0x7fff001feea2 = v5527;
    *(uint8_t*)0x7fff001feea1 = v5528;
    *(uint8_t*)0x7fff001fee9f = v5446;
    *(uint8_t*)0x7fff001fee9e = v5447;
    *(uint8_t*)0x7fff001fee9d = v5448;
    *(uint8_t*)0x7fff001fee9c = v5449;
    *(uint8_t*)0x7fff001fee9b = v5450;
    *(uint8_t*)0x7fff001fee9a = v5451;
    *(uint8_t*)0x7fff001fee99 = v5452;
    *(uint128_t*)0x7fff001fee98 = v6824;

    // 0x141ec55a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t718;
    *(uint8_t*)0x7fff001fee9e = t719;
    *(uint8_t*)0x7fff001fee9d = t720;
    *(uint8_t*)0x7fff001fee9c = t721;
    *(uint8_t*)0x7fff001fee9b = t722;
    *(uint8_t*)0x7fff001fee9a = t723;
    *(uint8_t*)0x7fff001fee99 = t724;
    *(uint64_t*)0x7fff001fee98 = v6879;

    // 0x141ec55b7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t725;
    *(uint8_t*)0x7fff001ff03e = t726;
    *(uint8_t*)0x7fff001ff03d = t727;
    *(uint8_t*)0x7fff001ff03c = t728;
    *(uint8_t*)0x7fff001ff03b = t729;
    *(uint8_t*)0x7fff001ff03a = t730;
    *(uint8_t*)0x7fff001ff039 = t731;
    *(uint64_t*)0x7fff001ff038 = v6900;

    // 0x1418b4b16: push rbp
    *(uint8_t*)0x7fff001fee87 = t732;
    *(uint8_t*)0x7fff001fee86 = t733;
    *(uint8_t*)0x7fff001fee85 = t734;
    *(uint8_t*)0x7fff001fee84 = t735;
    *(uint8_t*)0x7fff001fee83 = t736;
    *(uint8_t*)0x7fff001fee82 = t737;
    *(uint8_t*)0x7fff001fee81 = t738;
    *(uint64_t*)0x7fff001fee80 = v6035;

    // 0x1418b4b25: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = t739;
    *(uint8_t*)0x7fff001fee36 = t740;
    *(uint8_t*)0x7fff001fee35 = t741;
    *(uint8_t*)0x7fff001fee34 = t742;
    *(uint8_t*)0x7fff001fee33 = t743;
    *(uint8_t*)0x7fff001fee32 = t744;
    *(uint8_t*)0x7fff001fee31 = t745;
    *(uint64_t*)0x7fff001fee30 = v6961;

    // 0x1418b4b2e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = t746;
    *(uint8_t*)0x7fff001fee4e = t747;
    *(uint8_t*)0x7fff001fee4d = t748;
    *(uint8_t*)0x7fff001fee4c = t749;
    *(uint8_t*)0x7fff001fee4b = t750;
    *(uint8_t*)0x7fff001fee4a = t751;
    *(uint8_t*)0x7fff001fee49 = t752;
    *(uint64_t*)0x7fff001fee48 = v6974;

    // 0x1418b4b59: cmp r15, rcx
    *(bytes<0>*)<sym> = t753;

    // 0x1418b4b6e: cmp r15, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x1418b4b75: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee60 = t755;

    // 0x1418b4b84: cmp r15, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x1418b4b8b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7059;

    // 0x1418b4b92: mov ebx, esi
    *(bytes<0>*)<sym> = t757;

    // 0x1418b4bb9: movzx ebx, bl
    *(bytes<0>*)<sym> = t758;
    *(bytes<0>*)<sym> = t759;

    // 0x1418b4bc6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee17 = t760;
    *(uint8_t*)0x7fff001fee16 = t761;
    *(uint8_t*)0x7fff001fee15 = t762;
    *(uint8_t*)0x7fff001fee14 = t763;
    *(uint8_t*)0x7fff001fee13 = t764;
    *(uint8_t*)0x7fff001fee12 = t765;
    *(uint8_t*)0x7fff001fee11 = t766;
    *(uint64_t*)0x7fff001fee10 = v6856;

    // 0x1418b4be2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t767;
    *(uint8_t*)0x7fff001fee56 = t768;
    *(uint8_t*)0x7fff001fee55 = t769;
    *(uint8_t*)0x7fff001fee54 = t770;
    *(uint8_t*)0x7fff001fee53 = t771;
    *(uint8_t*)0x7fff001fee52 = t772;
    *(uint8_t*)0x7fff001fee51 = t773;
    *(uint64_t*)0x7fff001fee50 = v7155;

    // 0x1418b4bee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001feddf = t774;
    *(uint8_t*)0x7fff001fedde = t775;
    *(uint8_t*)0x7fff001feddd = t776;
    *(uint8_t*)0x7fff001feddc = t777;
    *(uint8_t*)0x7fff001feddb = t778;
    *(uint8_t*)0x7fff001fedda = t779;
    *(uint8_t*)0x7fff001fedd9 = t780;
    *(uint64_t*)0x7fff001fedd8 = v7168;

    // 0x1418b4c05: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v7183;

    // 0x1418b4c13: mov qword ptr [r8 + rax], r9
    *(uint8_t*)0x7fff001fedd7 = t781;
    *(uint8_t*)0x7fff001fedd6 = t782;
    *(uint8_t*)0x7fff001fedd5 = t783;
    *(uint8_t*)0x7fff001fedd4 = t784;
    *(uint8_t*)0x7fff001fedd3 = t785;
    *(uint8_t*)0x7fff001fedd2 = t786;
    *(uint8_t*)0x7fff001fedd1 = t787;
    *(uint64_t*)0x7fff001fedd0 = v7151;

    // 0x1418b4c1a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fedef = t781;
    *(uint8_t*)0x7fff001fedee = t782;
    *(uint8_t*)0x7fff001feded = t783;
    *(uint8_t*)0x7fff001fedec = t784;
    *(uint8_t*)0x7fff001fedeb = t785;
    *(uint8_t*)0x7fff001fedea = t786;
    *(uint8_t*)0x7fff001fede9 = t787;
    *(uint64_t*)0x7fff001fede8 = v7151;

    // 0x1418b4c6f: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fedd7 = t788;
    *(uint8_t*)0x7fff001fedd6 = t789;
    *(uint8_t*)0x7fff001fedd5 = t790;
    *(uint8_t*)0x7fff001fedd4 = t791;
    *(uint8_t*)0x7fff001fedd3 = t792;
    *(uint8_t*)0x7fff001fedd2 = t793;
    *(uint8_t*)0x7fff001fedd1 = t794;
    *(uint64_t*)0x7fff001fedd0 = v7262;

    // 0x1418b4c73: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedff = t795;
    *(uint8_t*)0x7fff001fedfe = t796;
    *(uint8_t*)0x7fff001fedfd = t797;
    *(uint8_t*)0x7fff001fedfc = t798;
    *(uint8_t*)0x7fff001fedfb = t799;
    *(uint8_t*)0x7fff001fedfa = t800;
    *(uint8_t*)0x7fff001fedf9 = t801;
    *(uint64_t*)0x7fff001fedf8 = v7284;

    // 0x1418b4cab: cmp r15, r11
    *(bytes<0>*)<sym> = t802;

    // 0x1418b4cc0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v7153;

    // 0x1418b4cca: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee68 = v7364;

    // 0x1418b4d06: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fedd7 = t803;
    *(uint8_t*)0x7fff001fedd6 = t804;
    *(uint8_t*)0x7fff001fedd5 = t805;
    *(uint8_t*)0x7fff001fedd4 = t806;
    *(uint8_t*)0x7fff001fedd3 = t807;
    *(uint8_t*)0x7fff001fedd2 = t808;
    *(uint8_t*)0x7fff001fedd1 = t809;
    *(uint64_t*)0x7fff001fedd0 = v7483;

    // 0x1418b4d10: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001fedf7 = t810;
    *(uint8_t*)0x7fff001fedf6 = t811;
    *(uint8_t*)0x7fff001fedf5 = t812;
    *(uint8_t*)0x7fff001fedf4 = t813;
    *(uint8_t*)0x7fff001fedf3 = t814;
    *(uint8_t*)0x7fff001fedf2 = t815;
    *(uint8_t*)0x7fff001fedf1 = t816;
    *(uint64_t*)0x7fff001fedf0 = v7181;

    // 0x1418b4d2f: cmp r9, r8
    *(bytes<0>*)<sym> = t817;

    // 0x1418b4d32: adc esi, 0
    *(bytes<0>*)<sym> = t818;

    // 0x1418b4d4a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t819;
    *(uint8_t*)0x7fff001fee5e = t820;
    *(uint8_t*)0x7fff001fee5d = t821;
    *(uint8_t*)0x7fff001fee5c = t822;
    *(uint8_t*)0x7fff001fee5b = t823;
    *(uint8_t*)0x7fff001fee5a = t824;
    *(uint8_t*)0x7fff001fee59 = t825;
    *(uint64_t*)0x7fff001fee58 = v7578;

    // 0x1418b4d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v6987;

    // 0x1418b4de5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee7f = t826;
    *(uint8_t*)0x7fff001fee7e = t827;
    *(uint8_t*)0x7fff001fee7d = t828;
    *(uint8_t*)0x7fff001fee7c = t829;
    *(uint8_t*)0x7fff001fee7b = t830;
    *(uint8_t*)0x7fff001fee7a = t831;
    *(uint8_t*)0x7fff001fee79 = t832;
    *(uint64_t*)0x7fff001fee78 = v7757;

    // 0x1418b4ea9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee27 = t833;
    *(uint8_t*)0x7fff001fee26 = t834;
    *(uint8_t*)0x7fff001fee25 = t835;
    *(uint8_t*)0x7fff001fee24 = t836;
    *(uint8_t*)0x7fff001fee23 = t837;
    *(uint8_t*)0x7fff001fee22 = t838;
    *(uint8_t*)0x7fff001fee21 = t839;
    *(uint64_t*)0x7fff001fee20 = v7989;

    // 0x1418b4ef1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf00af0f8989d39ea;

    // 0x1418b4fec: mov ecx, r12d
    *(bytes<0>*)<sym> = t840;

    // 0x1418b4fef: mov r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t755;

    // 0x1418b4ff3: and ecx, r10d
    *(bytes<0>*)<sym> = t841;

    // 0x1418b4ff6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee47 = t842;
    *(uint8_t*)0x7fff001fee46 = t843;
    *(uint8_t*)0x7fff001fee45 = t844;
    *(uint8_t*)0x7fff001fee44 = t845;
    *(uint8_t*)0x7fff001fee43 = t846;
    *(uint8_t*)0x7fff001fee42 = t847;
    *(uint8_t*)0x7fff001fee41 = t848;
    *(uint64_t*)0x7fff001fee40 = v8380;

    // 0x1418b5042: and edi, r10d
    *(bytes<0>*)<sym> = t849;

    // 0x1418b5048: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee67 = t850;
    *(uint8_t*)0x7fff001fee66 = t851;
    *(uint8_t*)0x7fff001fee65 = t852;
    *(uint8_t*)0x7fff001fee64 = t853;
    *(uint8_t*)0x7fff001fee63 = t854;
    *(uint8_t*)0x7fff001fee62 = t855;
    *(uint8_t*)0x7fff001fee61 = t856;
    *(uint64_t*)0x7fff001fee60 = v8479;

    // 0x1418b5118: mov r8d, r12d
    *(bytes<0>*)<sym> = t840;

    // 0x1418b511b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fee2f = t857;
    *(uint8_t*)0x7fff001fee2e = t858;
    *(uint8_t*)0x7fff001fee2d = t859;
    *(uint8_t*)0x7fff001fee2c = t860;
    *(uint8_t*)0x7fff001fee2b = t861;
    *(uint8_t*)0x7fff001fee2a = t862;
    *(uint8_t*)0x7fff001fee29 = t863;
    *(uint64_t*)0x7fff001fee28 = v6989;

    // 0x1418b5133: movzx r8d, r8b
    *(bytes<0>*)<sym> = t864;
    *(bytes<0>*)<sym> = t865;

    // 0x1418b5137: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fee1f = t866;
    *(uint8_t*)0x7fff001fee1e = t867;
    *(uint8_t*)0x7fff001fee1d = t868;
    *(uint8_t*)0x7fff001fee1c = t869;
    *(uint8_t*)0x7fff001fee1b = t870;
    *(uint8_t*)0x7fff001fee1a = t871;
    *(uint8_t*)0x7fff001fee19 = t872;
    *(uint64_t*)0x7fff001fee18 = v8777;

    // 0x1418b5188: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001fedd7 = t873;
    *(uint8_t*)0x7fff001fedd6 = t874;
    *(uint8_t*)0x7fff001fedd5 = t875;
    *(uint8_t*)0x7fff001fedd4 = t876;
    *(uint8_t*)0x7fff001fedd3 = t877;
    *(uint8_t*)0x7fff001fedd2 = t878;
    *(uint8_t*)0x7fff001fedd1 = t879;
    *(uint64_t*)0x7fff001fedd0 = v8853;

    // 0x1418b51a3: cmp r14, rcx
    *(bytes<0>*)<sym> = t880;

    // 0x1418b51ae: movzx eax, al
    *(bytes<0>*)<sym> = t881;
    *(bytes<0>*)<sym> = t882;

    // 0x1418b51b1: and ecx, eax
    *(bytes<0>*)<sym> = t883;

    // 0x1418b51b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee77 = t884;
    *(uint8_t*)0x7fff001fee76 = t885;
    *(uint8_t*)0x7fff001fee75 = t886;
    *(uint8_t*)0x7fff001fee74 = t887;
    *(uint8_t*)0x7fff001fee73 = t888;
    *(uint8_t*)0x7fff001fee72 = t889;
    *(uint8_t*)0x7fff001fee71 = t890;
    *(uint64_t*)0x7fff001fee70 = v8910;

    // 0x1418b51e9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee57 = t891;
    *(uint8_t*)0x7fff001fee56 = t892;
    *(uint8_t*)0x7fff001fee55 = t893;
    *(uint8_t*)0x7fff001fee54 = t894;
    *(uint8_t*)0x7fff001fee53 = t895;
    *(uint8_t*)0x7fff001fee52 = t896;
    *(uint8_t*)0x7fff001fee51 = t897;
    *(uint64_t*)0x7fff001fee50 = v8981;

    // 0x1418b52ae: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee7f = t898;
    *(uint8_t*)0x7fff001fee7e = t899;
    *(uint8_t*)0x7fff001fee7d = t900;
    *(uint8_t*)0x7fff001fee7c = t901;
    *(uint8_t*)0x7fff001fee7b = t902;
    *(uint8_t*)0x7fff001fee7a = t903;
    *(uint8_t*)0x7fff001fee79 = t904;
    *(uint64_t*)0x7fff001fee78 = v9214;

    // 0x1418b52b2: mov r8d, r12d
    *(bytes<0>*)<sym> = t840;

    // 0x1418b52d6: movzx r8d, r8b
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x1418b52da: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee5f = t907;
    *(uint8_t*)0x7fff001fee5e = t908;
    *(uint8_t*)0x7fff001fee5d = t909;
    *(uint8_t*)0x7fff001fee5c = t910;
    *(uint8_t*)0x7fff001fee5b = t911;
    *(uint8_t*)0x7fff001fee5a = t912;
    *(uint8_t*)0x7fff001fee59 = t913;
    *(uint64_t*)0x7fff001fee58 = v9267;

    // 0x1418b5324: cmp r11, rcx
    *(bytes<0>*)<sym> = t914;

    // 0x1418b5331: movzx ecx, dl
    *(bytes<0>*)<sym> = t915;
    *(bytes<0>*)<sym> = t916;

    // 0x1418b5334: and r14d, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x1418b5373: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t918;
    *(uint8_t*)0x7fff001fee6e = t919;
    *(uint8_t*)0x7fff001fee6d = t920;
    *(uint8_t*)0x7fff001fee6c = t921;
    *(uint8_t*)0x7fff001fee6b = t922;
    *(uint8_t*)0x7fff001fee6a = t923;
    *(uint8_t*)0x7fff001fee69 = t924;
    *(uint64_t*)0x7fff001fee68 = v9444;

    // 0x1418b53af: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee7f = t925;
    *(uint8_t*)0x7fff001fee7e = t926;
    *(uint8_t*)0x7fff001fee7d = t927;
    *(uint8_t*)0x7fff001fee7c = t928;
    *(uint8_t*)0x7fff001fee7b = t929;
    *(uint8_t*)0x7fff001fee7a = t930;
    *(uint8_t*)0x7fff001fee79 = t931;
    *(uint64_t*)0x7fff001fee78 = v9535;

    // 0x1418b53eb: mov r11d, eax
    *(bytes<0>*)<sym> = t932;

    // 0x1418b53f1: movzx r15d, r11b
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x1418b53f5: and r15d, 1
    *(bytes<0>*)<sym> = t935;

    // 0x1418b5404: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee9f = t936;
    *(uint8_t*)0x7fff001fee9e = t937;
    *(uint8_t*)0x7fff001fee9d = t938;
    *(uint8_t*)0x7fff001fee9c = t939;
    *(uint8_t*)0x7fff001fee9b = t940;
    *(uint8_t*)0x7fff001fee9a = t941;
    *(uint8_t*)0x7fff001fee99 = t942;
    *(uint64_t*)0x7fff001fee98 = v9543;

    // 0x1418b5434: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001feea7 = t943;
    *(uint8_t*)0x7fff001feea6 = t944;
    *(uint8_t*)0x7fff001feea5 = t945;
    *(uint8_t*)0x7fff001feea4 = t946;
    *(uint8_t*)0x7fff001feea3 = t947;
    *(uint8_t*)0x7fff001feea2 = t948;
    *(uint8_t*)0x7fff001feea1 = t949;
    *(uint64_t*)0x7fff001feea0 = v9688;

    // 0x1418b546e: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001fef27 = t950;
    *(uint8_t*)0x7fff001fef26 = t951;
    *(uint8_t*)0x7fff001fef25 = t952;
    *(uint8_t*)0x7fff001fef24 = t953;
    *(uint8_t*)0x7fff001fef23 = t954;
    *(uint8_t*)0x7fff001fef22 = t955;
    *(uint8_t*)0x7fff001fef21 = t956;
    *(uint64_t*)0x7fff001fef20 = v9776;

    // 0x1418b54aa: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef8f = t957;
    *(uint8_t*)0x7fff001fef8e = t958;
    *(uint8_t*)0x7fff001fef8d = t959;
    *(uint8_t*)0x7fff001fef8c = t960;
    *(uint8_t*)0x7fff001fef8b = t961;
    *(uint8_t*)0x7fff001fef8a = t962;
    *(uint8_t*)0x7fff001fef89 = t963;
    *(uint64_t*)0x7fff001fef88 = v9847;

    // 0x1418b54dc: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001ff00f = t964;
    *(uint8_t*)0x7fff001ff00e = t965;
    *(uint8_t*)0x7fff001ff00d = t966;
    *(uint8_t*)0x7fff001ff00c = t967;
    *(uint8_t*)0x7fff001ff00b = t968;
    *(uint8_t*)0x7fff001ff00a = t969;
    *(uint8_t*)0x7fff001ff009 = t970;
    *(uint64_t*)0x7fff001ff008 = v9900;

    // 0x1418b550d: mov qword ptr [rsi + 0x198], r11
    *(uint8_t*)0x7fff001ff037 = t971;
    *(uint8_t*)0x7fff001ff036 = t972;
    *(uint8_t*)0x7fff001ff035 = t973;
    *(uint8_t*)0x7fff001ff034 = t974;
    *(uint8_t*)0x7fff001ff033 = t975;
    *(uint8_t*)0x7fff001ff032 = t976;
    *(uint8_t*)0x7fff001ff031 = t977;
    *(uint64_t*)0x7fff001ff030 = v9960;

    // 0x1418b5563: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff03f = t978;
    *(uint8_t*)0x7fff001ff03e = t979;
    *(uint8_t*)0x7fff001ff03d = t980;
    *(uint8_t*)0x7fff001ff03c = t981;
    *(uint8_t*)0x7fff001ff03b = t982;
    *(uint8_t*)0x7fff001ff03a = t983;
    *(uint8_t*)0x7fff001ff039 = t984;
    *(uint64_t*)0x7fff001ff038 = v10057;

    // 0x1418b557e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff047 = t985;
    *(uint8_t*)0x7fff001ff046 = t986;
    *(uint8_t*)0x7fff001ff045 = t987;
    *(uint8_t*)0x7fff001ff044 = t988;
    *(uint8_t*)0x7fff001ff043 = t989;
    *(uint8_t*)0x7fff001ff042 = t990;
    *(uint8_t*)0x7fff001ff041 = t991;
    *(uint64_t*)0x7fff001ff040 = v10084;

    // 0x1403dac2f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3d;
    *(uint8_t*)0x7fff001fee91 = 0xac;
    *(uint64_t*)0x7fff001fee90 = 0x1403dac34;
```
