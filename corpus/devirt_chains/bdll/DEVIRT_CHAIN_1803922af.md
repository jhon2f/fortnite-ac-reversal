# Devirtualized pseudocode — chain bdll_1803922af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803922af` |
| seed | `0xee8059d7e6dab767` |
| insns_emulated | `3557` |
| expected_insns | `1382` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe6cbeafe56add453` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1333 |
| raw mem_writes | 5773 |
| stmts after lifting | 3068 |
| constant-only writes before fold | 1420 |
| constant-only writes after fold  | 1420 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 775 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.54 |

## Final register state (meta.final_regs)

```
   rax = 0xe6cbeafe56adc43d
   rcx = 0x9e0d3ae895475a72
   rdx = 0x61ea47c876079cad
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe6cbeafe56add455
```

## CSE common sub-expressions

```
    t1 = (v2805 + v2857)
    t2 = (v2861 >> 0x25)
    t3 = (v2859 & v2870)
    t4 = zext<?>(v2887)
    t5 = (v2888 << 0x25)
    t6 = (v2896 | v2872)
    t7 = (v2963 - v2903)
    t8 = (v3292 >> 0x24)
    t9 = (v3111 ^ v3033)
   t10 = (v3113 + v3389)
   t11 = (v3493 & v3495)
   t12 = (v3506 & v3495)
   t13 = (v3541 & v3495)
   t14 = (v3303 + v3491)
   t15 = (v3552 & v3495)
   t16 = (v3504 >> 0x25)
   t17 = (v3491 >> 0x25)
   t18 = concat(0x0, (((~(v3610) & ~(v3614)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3633)
   t20 = zext<?>(v3677)
   t21 = (v3686 & v3694)
   t22 = (v3711 << 0x25)
   t23 = (v3730 | v3571)
   t24 = (v3746 ^ v3744)
   t25 = (v3748 * v3744)
   t26 = (v3759 >> 0x3c)
   t27 = (v3768 >> 0x20)
   t28 = (v3770 >> (zext<64>(extract<7:0>(v3761)) & 0x3f))
   t29 = (v3777 ^ v3755)
   t30 = (v3793 ^ v3791)
   t31 = (v3795 * v3791)
   t32 = (v3806 >> 0x3c)
   t33 = (v3815 >> 0x20)
   t34 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t35 = (v3784 * v3744)
   t36 = (v3824 ^ v3802)
   t37 = (v3835 * v3791)
   t38 = (v3831 ^ v3842)
   t39 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t40 = (v3881 ^ v3879)
   t41 = (v3883 * v3879)
   t42 = (v3894 >> 0x3c)
   t43 = (v3903 >> 0x20)
   t44 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t45 = (v3912 ^ v3890)
   t46 = (v3919 * v3879)
   t47 = (v3926 ^ v3842)
   t48 = concat(0x0, ((v3963 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3967)
   t50 = (v3979 ^ v3977)
   t51 = (v3981 * v3977)
   t52 = (v3992 >> 0x3c)
   t53 = (v4001 >> 0x20)
   t54 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t55 = (v4010 ^ v3988)
   t56 = (v4017 * v3977)
   t57 = zext<?>(v4030)
   t58 = (v4024 ^ v3842)
   t59 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4076)
   t61 = (v3483 * v4077)
   t62 = (v4103 - v4084)
   t63 = (v4119 + v4084)
   t64 = (v4127 + v4137)
   t65 = (v4168 ^ v4155)
   t66 = (v4170 * v4155)
   t67 = (v4181 >> 0x3c)
   t68 = (v4190 >> 0x20)
   t69 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t70 = (v4199 ^ v4177)
   t71 = (v4215 ^ v4213)
   t72 = (v4217 * v4213)
   t73 = (v4228 >> 0x3c)
   t74 = (v4237 >> 0x20)
   t75 = (v4239 >> (zext<64>(extract<7:0>(v4230)) & 0x3f))
   t76 = (v4206 * v4155)
   t77 = (v4246 ^ v4224)
   t78 = (v4257 * v4213)
   t79 = (v4264 ^ v4253)
   t80 = (v4275 ^ v4268)
   t81 = (v4284 + v4277)
   t82 = (v4305 >> 0x25)
   t83 = zext<?>(v4314)
   t84 = (v4286 + v4294)
   t85 = (v4345 & v4336)
   t86 = concat(0x0, (((~(v4363) & ~(v4367)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4371)
   t88 = (v4372 << 0x25)
   t89 = (v4374 | v4347)
   t90 = (v4442 + v4381)
   t91 = (v4461 * v4088)
   t92 = (v4475 - v4469)
   t93 = (v4469 + v4419)
   t94 = zext<?>(v4590)
   t95 = concat(extract<63:8>(v4593), (((v3963 == 1) ? 0x1 : 0x0) & v3876))
   t96 = zext<?>(v4603)
   t97 = zext<?>(v4606)
   t98 = (v4582 * v4607)
   t99 = (v4572 * v4607)
  t100 = (v4618 + v4570)
  t101 = (v4614 + zext<?>(v4624))
  t102 = zext<?>(v4638)
  t103 = zext<?>(v4641)
  t104 = zext<?>(v4644)
  t105 = (v4294 + v4286)
  t106 = (v4666 + 0x10)
  t107 = (v4668 & v4687)
  t108 = zext<?>(v4704)
  t109 = (v4725 + v4689)
  t110 = (v4705 << 0x25)
  t111 = (v4733 + v4741)
  t112 = (v4748 * v4756)
  t113 = (v4764 - v4758)
  t114 = (v4780 + v4758)
  t115 = (v4788 + v4798)
  t116 = zext<?>(v4810)
  t117 = zext<?>(v4818)
  t118 = zext<?>(v4862)
  t119 = zext<?>(v4867)
  t120 = zext<?>(v4876)
  t121 = (v4923 * v4756)
  t122 = (v4931 - v4925)
  t123 = (v4947 + v4925)
  t124 = (v4955 + v4965)
  t125 = (v5027 * v4756)
  t126 = (v5033 - v5029)
  t127 = (v5049 + v5029)
  t128 = (v5057 + v5065)
  t129 = (v5117 * v4756)
  t130 = (v5123 - v5119)
  t131 = (v5139 + v5119)
  t132 = (v5147 + v5155)
  t133 = (v5186 * v4756)
  t134 = (v5192 - v5188)
  t135 = (v5208 + v5188)
  t136 = (v5216 + v5226)
  t137 = (v5268 * v4756)
  t138 = (v5274 - v5270)
  t139 = (v5307 - v4294)
  t140 = (v5260 + v5309)
  t141 = (v5317 - v5270)
  t142 = (v5333 + v5270)
  t143 = (v5325 - v5284)
  t144 = (v5341 + v5284)
  t145 = (v5357 + v5365)
  t146 = (v5519 * v4756)
  t147 = (v5525 - v5521)
  t148 = (v5541 + v5521)
  t149 = (v5549 + v5559)
  t150 = zext<?>(v5601)
  t151 = (v5639 * v4756)
  t152 = (v5645 - v5641)
  t153 = (v5661 + v5641)
  t154 = (v5669 + v5677)
  t155 = (v5719 * v4756)
  t156 = (v5727 - v5735)
  t157 = (v5735 + v5702)
  t158 = (v5309 - v5747)
  t159 = (v5764 + v5757)
  t160 = (v5772 - v5780)
  t161 = (v5792 + v5784)
  t162 = (v5747 + v4294)
  t163 = (v5802 + v5780)
  t164 = (v5810 + v5820)
  t165 = (v5933 >> 0x10)
  t166 = (v5931 ^ v6324)
  t167 = (v6326 * v6324)
  t168 = (v6337 >> 0x3c)
  t169 = (v6346 >> 0x20)
  t170 = (v6348 >> (zext<64>(extract<7:0>(v6339)) & 0x3f))
  t171 = (v6355 ^ v6333)
  t172 = (v6380 * v6324)
  t173 = (v6387 ^ v3842)
  t174 = (v6423 + v6415)
  t175 = (v6425 * v4077)
  t176 = (v6449 ^ v6445)
  t177 = (v6451 * v6445)
  t178 = (v6462 >> 0x3c)
  t179 = (v6471 >> 0x20)
  t180 = (v6473 >> (zext<64>(extract<7:0>(v6464)) & 0x3f))
  t181 = (v6480 ^ v6458)
  t182 = (v6496 ^ v6494)
  t183 = (v6498 * v6494)
  t184 = (v6509 >> 0x3c)
  t185 = (v6518 >> 0x20)
  t186 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t187 = (v6487 * v6445)
  t188 = (v6527 ^ v6505)
  t189 = (v6538 * v6494)
  t190 = (v6571 - v6437)
  t191 = (v6545 ^ v6534)
  t192 = (v6619 ^ v6617)
  t193 = (v6621 * v6617)
  t194 = (v6632 >> 0x3c)
  t195 = (v6641 >> 0x20)
  t196 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t197 = (v6650 ^ v6628)
  t198 = (v6680 * v6617)
  t199 = (v6687 ^ v6534)
  t200 = concat(0x1940024646adb2, ((v6706 == 1) ? 0x1 : 0x0))
  t201 = (v6722 ^ v6720)
  t202 = (v6724 * v6720)
  t203 = (v6735 >> 0x3c)
  t204 = (v6744 >> 0x20)
  t205 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
  t206 = (v6753 ^ v6731)
  t207 = (v6781 * v6720)
  t208 = (v6788 ^ v6534)
  t209 = concat(extract<63:8>(v6659), ((v6807 == 1) ? 0x1 : 0x0))
  t210 = (v6817 ^ v6815)
  t211 = (v6819 * v6815)
  t212 = (v6830 >> 0x3c)
  t213 = (v6839 >> 0x20)
  t214 = (v6841 >> (zext<64>(extract<7:0>(v6832)) & 0x3f))
  t215 = (v6848 ^ v6826)
  t216 = (v6855 * v6815)
  t217 = (v6862 ^ v6534)
  t218 = (v6866 - v6437)
  t219 = (v6873 - v6581)
  t220 = (v6889 + v6881)
  t221 = concat(0x1940024646adb2, (((v6706 == 1) ? 0x1 : 0x0) & ((v6611 == 1) ? 0x1 : 0x0)))
  t222 = concat(0x1940024646adb2, ((((v6706 == 1) ? 0x1 : 0x0) & ((v6611 == 1) ? 0x1 : 0x0)) & ((v6807 == 1) ? 0x1 : 0x0)))
  t223 = zext<?>(v7020)
  t224 = zext<?>(v7023)
  t225 = (v6899 * v7024)
  t226 = (v7418 - v6437)
  t227 = (v7425 - v7433)
  t228 = (v7435 - v7042)
  t229 = (v7462 + v7454)
  t230 = (v7433 + v7042)
  t231 = (v7496 + v6437)
  t232 = (v7509 + v7492)
  t233 = (v7523 ^ v7519)
  t234 = (v7525 * v7519)
  t235 = (v7536 >> 0x3c)
  t236 = (v7545 >> 0x20)
  t237 = (v7547 >> (zext<64>(extract<7:0>(v7538)) & 0x3f))
  t238 = (v7561 - v7511)
  t239 = (v7554 ^ v7532)
  t240 = (v7571 * v7519)
  t241 = (v7584 ^ v7582)
  t242 = (v7586 * v7582)
  t243 = (v7597 >> 0x3c)
  t244 = (v7606 >> 0x20)
  t245 = (v7608 >> (zext<64>(extract<7:0>(v7599)) & 0x3f))
  t246 = (v7615 ^ v7593)
  t247 = (v7622 * v7582)
  t248 = (v7578 ^ v7629)
  t249 = concat(0x0, ((v7683 == 1) ? 0x1 : 0x0))
  t250 = (v7700 ^ v7698)
  t251 = (v7702 * v7698)
  t252 = (v7713 >> 0x3c)
  t253 = (v7722 >> 0x20)
  t254 = (v7724 >> (zext<64>(extract<7:0>(v7715)) & 0x3f))
  t255 = (v7731 ^ v7709)
  t256 = (v7755 * v7698)
  t257 = (v7762 ^ v7629)
  t258 = concat(extract<63:8>(v7740), ((v7781 == 1) ? 0x1 : 0x0))
  t259 = (v7791 ^ v7789)
  t260 = (v7793 * v7789)
  t261 = (v7804 >> 0x3c)
  t262 = (v7813 >> 0x20)
  t263 = (v7815 >> (zext<64>(extract<7:0>(v7806)) & 0x3f))
  t264 = (v7822 ^ v7800)
  t265 = (v7829 * v7789)
  t266 = zext<?>(v7840)
  t267 = concat(extract<63:8>(v7841), (((v7683 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)))
  t268 = concat(extract<63:8>(v7841), ((((v7683 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) & 0x1))
  t269 = (v7836 ^ v7629)
  t270 = concat(0x0, ((v7879 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v7883)
  t272 = (v7895 ^ v7893)
  t273 = (v7897 * v7893)
  t274 = (v7908 >> 0x3c)
  t275 = (v7917 >> 0x20)
  t276 = (v7919 >> (zext<64>(extract<7:0>(v7910)) & 0x3f))
  t277 = (v7926 ^ v7904)
  t278 = (v7933 * v7893)
  t279 = (v7940 ^ v7629)
  t280 = (v7944 - v6437)
  t281 = (v7951 - v6581)
  t282 = (v7959 - v7042)
  t283 = (v7967 - v7492)
  t284 = (v7975 - v7657)
  t285 = (v7991 + v7983)
  t286 = (v6437 + v2792)
  t287 = (v8001 + v7496)
  t288 = (v8009 + v7492)
  t289 = (v8017 + v7657)
  t290 = (v8033 + v8025)
  t291 = zext<?>(v8044)
  t292 = zext<?>(v8047)
  t293 = (v7993 * v8048)
  t294 = (v8035 + v8055)
  t295 = (v8080 - 0x1)
  t296 = (v8082 & v8089)
  t297 = concat(0x0, ((v8111 == 0) ? 0x1 : 0x0))
  t298 = zext<?>(v8119)
  t299 = zext<?>(v8130)
  t300 = zext<?>(v8148)
  t301 = zext<?>(v8157)
  t302 = (v8158 << 0x25)
  t303 = (v8166 | v8138)
  t304 = (v8180 - v8173)
  t305 = (v8196 | v8203)
  t306 = (v8205 | v8048)
  t307 = (v8212 | v8230)
  t308 = (v8252 | v8259)
  t309 = (v8182 * v8261)
  t310 = (v8279 + v8173)
  t311 = (v8345 - v8338)
  t312 = (v8357 * v8347)
  t313 = (v8203 | v8190)
  t314 = (v8386 | v8379)
  t315 = (v8338 + v8375)
  t316 = (v8403 - v8395)
  t317 = (v8405 * v8388)
  t318 = (v8426 - v8395)
  t319 = (v8428 + v8419)
  t320 = (v8436 - v8413)
  t321 = (v8452 + v8444)
  t322 = (v8375 + v8413)
  t323 = (v8347 - v8462)
  t324 = (v8413 + v8395)
  t325 = (v8490 - v8486)
  t326 = (v8478 + v8486)
  t327 = (v8492 * v8048)
  t328 = (v8500 + v8508)
  t329 = (v8758 - v8569)
  t330 = (v8768 * v8760)
  t331 = (v8569 + v8770)
  t332 = (v8774 - v8781)
  t333 = (v8789 * v8379)
  t334 = (v8781 + v8797)
  t335 = (v8797 + v8770)
  t336 = (v8760 - v8934)
  t337 = (v8988 | v8990)
  t338 = (v9006 * v8999)
  t339 = (v9014 + v8898)
  t340 = (v8898 - v8926)
  t341 = (v8979 - v8926)
  t342 = (v9051 - v9047)
  t343 = (v8942 - v9047)
  t344 = (v9047 + v8926)
  t345 = (v9067 - v9083)
  t346 = (v9075 + v9083)
  t347 = (v9087 * v8986)
  t348 = (v9095 + v9103)
  t349 = (v9128 + v3016)
  t350 = (v9130 * v9138)
  t351 = (v9140 + v4419)
  t352 = (v9182 >> 0x3d)
  t353 = (v9191 - v9184)
  t354 = (v9193 * v9138)
  t355 = (v9201 + v9184)
  t356 = (v9213 * v9215)
  t357 = (v9215 + v9221)
  t358 = (v9217 + v9221)
  t359 = (v9245 * v4077)
  t360 = (v9259 - v9253)
  t361 = (v9267 * v8232)
  t362 = (v9281 + v9253)
  t363 = (v9297 + v9289)
  t364 = (v9299 + v9279)
  t365 = (v9317 - v9324)
  t366 = (v9334 + v9326)
  t367 = (v9336 * v8357)
  t368 = (v8694 - v9324)
  t369 = (v9324 + v9344)
  t370 = -(v9356)
  t371 = (v8379 * v9360)
  t372 = (v9348 - v9368)
  t373 = (v9372 - v9344)
  t374 = (v9360 - v9368)
  t375 = (v9392 - v9388)
  t376 = (v9400 * v8992)
  t377 = (v9368 + v9356)
  t378 = (v9412 + v9388)
  t379 = (v9420 + v9408)
  t380 = concat(0xfb9d87d5049023, ((v6706 == 1) ? 0x1 : 0x0))
  t381 = concat(0xfb9d87d5049023, (((v6706 == 1) ? 0x1 : 0x0) & ((v6807 == 1) ? 0x1 : 0x0)))
  t382 = concat(0xfb9d87d5049023, ((((v6706 == 1) ? 0x1 : 0x0) & ((v6807 == 1) ? 0x1 : 0x0)) & ((v6611 == 1) ? 0x1 : 0x0)))
  t383 = zext<?>(v9504)
  t384 = zext<?>(v9509)
  t385 = zext<?>(v9544)
  t386 = zext<?>(v9552)
  t387 = (v9562 * v9460)
  t388 = extract<127:64>((zext<?>(v9562) * 0xe6bffdb9b9524d62))
  t389 = (v9591 - v9568)
  t390 = -((v9573 + zext<?>(v9595)))
  t391 = zext<?>(v9619)
  t392 = concat(extract<63:8>(v9620), (((v7879 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)))
  t393 = concat(extract<63:8>(v9620), ((((v7879 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) & 0x1))
  t394 = zext<?>(v9637)
  t395 = zext<?>(v9642)
  t396 = (v9460 - v9568)
  t397 = -((v9573 + zext<?>(v9652)))
  t398 = (v9650 - v9615)
  t399 = (v9660 - (v9611 + zext<?>(v9670)))
  t400 = (v9676 * v9643)
  t401 = (v9668 * v9643)
  t402 = (v9692 + v9568)
  t403 = ((v9573 + v4551) + zext<?>(v9696))
  t404 = (v9694 + v9615)
  t405 = ((v9702 + v9611) + zext<?>(v9723))
  t406 = (v9721 + v9688)
  t407 = ((v9729 + v9684) + zext<?>(v9752))
  t408 = -(v9801)
  t409 = (v9803 * v8261)
  t410 = (v9811 + v9801)
  t411 = (v9836 + v6391)
  t412 = (v9877 * v4077)
  t413 = -(v9885)
  t414 = (v9897 + v9889)
  t415 = (v9889 - v9907)
  t416 = (v9919 + v9911)
  t417 = (v9921 * v7024)
  t418 = (v9911 - v9929)
  t419 = (v9933 + v9941)
  t420 = (v9933 - v9945)
  t421 = (v9957 + v9949)
  t422 = (v9949 - v9967)
  t423 = (v9971 + v9941)
  t424 = (v9979 * v8048)
  t425 = (v9991 + v9885)
  t426 = (v9999 + v9907)
  t427 = (v10007 + v9929)
  t428 = (v10015 + v9945)
  t429 = (v10023 + v9967)
  t430 = (v10031 + v9987)
  t431 = (v10039 + v8059)
  t432 = (v10055 + v10047)
  t433 = zext<?>(v10149)
  t434 = (v10268 * v10266)
  t435 = (v10274 >> 0x20)
  t436 = (v10283 >> 0x3c)
  t437 = (v10276 >> (zext<64>(extract<7:0>(v10285)) & 0x3f))
  t438 = (v10292 ^ v10270)
  t439 = (v10299 * v10266)
  t440 = (v10306 ^ v10107)
  t441 = (v10334 * v10310)
  t442 = (v10340 ^ v10107)
  t443 = (v10342 ^ v10336)
  t444 = (v10356 * v10310)
  t445 = (v10362 ^ v10358)
  t446 = (v10310 * v10264)
  t447 = (v10401 - v10397)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2048)
  t470 = extract<55:48>(v2048)
  t471 = extract<47:40>(v2048)
  t472 = extract<39:32>(v2048)
  t473 = extract<31:24>(v2048)
  t474 = extract<23:16>(v2048)
  t475 = extract<15:8>(v2048)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2054)
  t491 = extract<55:48>(v2054)
  t492 = extract<47:40>(v2054)
  t493 = extract<39:32>(v2054)
  t494 = extract<31:24>(v2054)
  t495 = extract<23:16>(v2054)
  t496 = extract<15:8>(v2054)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2247)
  t505 = extract<55:48>(v2247)
  t506 = extract<47:40>(v2247)
  t507 = extract<39:32>(v2247)
  t508 = extract<31:24>(v2247)
  t509 = extract<23:16>(v2247)
  t510 = extract<15:8>(v2247)
  t511 = extract<63:56>(v2058)
  t512 = extract<55:48>(v2058)
  t513 = extract<47:40>(v2058)
  t514 = extract<39:32>(v2058)
  t515 = extract<31:24>(v2058)
  t516 = extract<23:16>(v2058)
  t517 = extract<15:8>(v2058)
  t518 = extract<63:56>(v2053)
  t519 = extract<55:48>(v2053)
  t520 = extract<47:40>(v2053)
  t521 = extract<39:32>(v2053)
  t522 = extract<31:24>(v2053)
  t523 = extract<23:16>(v2053)
  t524 = extract<15:8>(v2053)
  t525 = extract<63:56>(v2057)
  t526 = extract<55:48>(v2057)
  t527 = extract<47:40>(v2057)
  t528 = extract<39:32>(v2057)
  t529 = extract<31:24>(v2057)
  t530 = extract<23:16>(v2057)
  t531 = extract<15:8>(v2057)
  t532 = extract<63:56>(v2805)
  t533 = extract<55:48>(v2805)
  t534 = extract<47:40>(v2805)
  t535 = extract<39:32>(v2805)
  t536 = extract<31:24>(v2805)
  t537 = extract<23:16>(v2805)
  t538 = extract<15:8>(v2805)
  t539 = extract<63:56>(v2818)
  t540 = extract<55:48>(v2818)
  t541 = extract<47:40>(v2818)
  t542 = extract<39:32>(v2818)
  t543 = extract<31:24>(v2818)
  t544 = extract<23:16>(v2818)
  t545 = extract<15:8>(v2818)
  t546 = extract<63:56>(v2844)
  t547 = extract<55:48>(v2844)
  t548 = extract<47:40>(v2844)
  t549 = extract<39:32>(v2844)
  t550 = extract<31:24>(v2844)
  t551 = extract<23:16>(v2844)
  t552 = extract<15:8>(v2844)
  t553 = (v2872 - v2857)
  t554 = (extract<31:0>(v2863) + zext<?>(v2881))
  t555 = extract<63:56>(v2990)
  t556 = extract<55:48>(v2990)
  t557 = extract<47:40>(v2990)
  t558 = extract<39:32>(v2990)
  t559 = extract<31:24>(v2990)
  t560 = extract<23:16>(v2990)
  t561 = extract<15:8>(v2990)
  t562 = extract<63:56>(v3003)
  t563 = extract<55:48>(v3003)
  t564 = extract<47:40>(v3003)
  t565 = extract<39:32>(v3003)
  t566 = extract<31:24>(v3003)
  t567 = extract<23:16>(v3003)
  t568 = extract<15:8>(v3003)
  t569 = extract<63:56>(v3020)
  t570 = extract<55:48>(v3020)
  t571 = extract<47:40>(v3020)
  t572 = extract<39:32>(v3020)
  t573 = extract<31:24>(v3020)
  t574 = extract<23:16>(v3020)
  t575 = extract<15:8>(v3020)
  t576 = extract<63:56>(v3046)
  t577 = extract<55:48>(v3046)
  t578 = extract<47:40>(v3046)
  t579 = extract<39:32>(v3046)
  t580 = extract<31:24>(v3046)
  t581 = extract<23:16>(v3046)
  t582 = extract<15:8>(v3046)
  t583 = extract<63:56>(v3330)
  t584 = extract<55:48>(v3330)
  t585 = extract<47:40>(v3330)
  t586 = extract<39:32>(v3330)
  t587 = extract<31:24>(v3330)
  t588 = extract<23:16>(v3330)
  t589 = extract<15:8>(v3330)
  t590 = extract<63:56>(v3408)
  t591 = extract<55:48>(v3408)
  t592 = extract<47:40>(v3408)
  t593 = extract<39:32>(v3408)
  t594 = extract<31:24>(v3408)
  t595 = extract<23:16>(v3408)
  t596 = extract<15:8>(v3408)
  t597 = extract<63:56>(v3016)
  t598 = extract<55:48>(v3016)
  t599 = extract<47:40>(v3016)
  t600 = extract<39:32>(v3016)
  t601 = extract<31:24>(v3016)
  t602 = extract<23:16>(v3016)
  t603 = extract<15:8>(v3016)
  t604 = extract<63:56>(v3552)
  t605 = extract<55:48>(v3552)
  t606 = extract<47:40>(v3552)
  t607 = extract<39:32>(v3552)
  t608 = extract<31:24>(v3552)
  t609 = extract<23:16>(v3552)
  t610 = extract<15:8>(v3552)
  t611 = (v3508 - v3543)
  t612 = (extract<31:0>(v3594) + extract<31:0>(v3587))
  t613 = extract<63:56>(v3571)
  t614 = extract<55:48>(v3571)
  t615 = extract<47:40>(v3571)
  t616 = extract<39:32>(v3571)
  t617 = extract<31:24>(v3571)
  t618 = extract<23:16>(v3571)
  t619 = extract<15:8>(v3571)
  t620 = (v3571 - v3497)
  t621 = ((v3633 + extract<31:0>(v3616)) + zext<?>(v3671))
  t622 = extract<63:56>(v3711)
  t623 = extract<55:48>(v3711)
  t624 = extract<47:40>(v3711)
  t625 = extract<39:32>(v3711)
  t626 = extract<31:24>(v3677)
  t627 = extract<23:16>(v3677)
  t628 = extract<15:8>(v3677)
  t629 = (v3846 - v3853)
  t630 = extract<31:0>(v3870)
  t631 = extract<63:56>(v3842)
  t632 = extract<55:48>(v3842)
  t633 = extract<47:40>(v3842)
  t634 = extract<39:32>(v3842)
  t635 = extract<31:24>(v3842)
  t636 = extract<23:16>(v3842)
  t637 = extract<15:8>(v3842)
  t638 = (v3930 - v3948)
  t639 = extract<31:0>(v3965)
  t640 = (v3967 & extract<31:0>(v3870))
  t641 = (v4038 - v4045)
  t642 = (v4030 & extract<31:0>(v4062))
  t643 = extract<63:56>(v4077)
  t644 = extract<55:48>(v4077)
  t645 = extract<47:40>(v4077)
  t646 = extract<39:32>(v4077)
  t647 = extract<31:24>(v4076)
  t648 = extract<23:16>(v4076)
  t649 = extract<15:8>(v4076)
  t650 = extract<63:56>(v3737)
  t651 = extract<55:48>(v3737)
  t652 = extract<47:40>(v3737)
  t653 = extract<39:32>(v3737)
  t654 = extract<31:24>(v3737)
  t655 = extract<23:16>(v3737)
  t656 = extract<15:8>(v3737)
  t657 = (extract<31:0>(v4307) + 0x3ff)
  t658 = (v4338 - v4347)
  t659 = extract<31:0>((v4315 + v4369))
  t660 = extract<63:56>(v4381)
  t661 = extract<55:48>(v4381)
  t662 = extract<47:40>(v4381)
  t663 = extract<39:32>(v4381)
  t664 = extract<31:24>(v4381)
  t665 = extract<23:16>(v4381)
  t666 = extract<15:8>(v4381)
  t667 = (((v3963 == 1) ? 0x1 : 0x0) & v3876)
  t668 = zext<?>(v4602)
  t669 = (v4603 & extract<31:0>(v4062))
  t670 = zext<?>(v4630)
  t671 = zext<?>(v4622)
  t672 = concat(v4630, v4622)
  t673 = extract<63:56>(v4630)
  t674 = extract<55:48>(v4630)
  t675 = extract<47:40>(v4630)
  t676 = extract<39:32>(v4630)
  t677 = extract<31:24>(v4630)
  t678 = extract<23:16>(v4630)
  t679 = extract<15:8>(v4630)
  t680 = extract<7:0>(v4630)
  t681 = extract<63:56>(v4622)
  t682 = extract<55:48>(v4622)
  t683 = extract<47:40>(v4622)
  t684 = extract<39:32>(v4622)
  t685 = extract<31:24>(v4622)
  t686 = extract<23:16>(v4622)
  t687 = extract<15:8>(v4622)
  t688 = (v4689 - 0x10)
  t689 = ((v4314 + extract<31:0>(v4369)) + zext<?>(v4698))
  t690 = (extract<31:0>(v4062) & extract<31:0>(v3870))
  t691 = (v4810 & v4590)
  t692 = (v4818 * 0xae662950)
  t693 = (0x9b56a21f + v4862)
  t694 = (v4867 + 0xeed78a3f)
  t695 = extract<31:24>(v4876)
  t696 = extract<23:16>(v4876)
  t697 = extract<15:8>(v4876)
  t698 = extract<63:56>(v5230)
  t699 = extract<55:48>(v5230)
  t700 = extract<47:40>(v5230)
  t701 = extract<39:32>(v5230)
  t702 = extract<31:24>(v5230)
  t703 = extract<23:16>(v5230)
  t704 = extract<15:8>(v5230)
  t705 = extract<63:56>(v5563)
  t706 = extract<55:48>(v5563)
  t707 = extract<47:40>(v5563)
  t708 = extract<39:32>(v5563)
  t709 = extract<31:24>(v5563)
  t710 = extract<23:16>(v5563)
  t711 = extract<15:8>(v5563)
  t712 = (extract<31:0>(v5599) & 0x4d5ab4a5)
  t713 = extract<63:56>(v5602)
  t714 = extract<55:48>(v5602)
  t715 = extract<47:40>(v5602)
  t716 = extract<39:32>(v5602)
  t717 = extract<31:24>(v5601)
  t718 = extract<23:16>(v5601)
  t719 = extract<15:8>(v5601)
  t720 = extract<63:56>(v5681)
  t721 = extract<55:48>(v5681)
  t722 = extract<47:40>(v5681)
  t723 = extract<39:32>(v5681)
  t724 = extract<31:24>(v5681)
  t725 = extract<23:16>(v5681)
  t726 = extract<15:8>(v5681)
  t727 = extract<63:56>(v5824)
  t728 = extract<55:48>(v5824)
  t729 = extract<47:40>(v5824)
  t730 = extract<39:32>(v5824)
  t731 = extract<31:24>(v5824)
  t732 = extract<23:16>(v5824)
  t733 = extract<15:8>(v5824)
  t734 = extract<63:56>(v5935)
  t735 = extract<55:48>(v5935)
  t736 = extract<47:40>(v5935)
  t737 = extract<39:32>(v5935)
  t738 = extract<31:24>(v5935)
  t739 = extract<23:16>(v5935)
  t740 = extract<15:8>(v5935)
  t741 = extract<63:56>(v6391)
  t742 = extract<55:48>(v6391)
  t743 = extract<47:40>(v6391)
  t744 = extract<39:32>(v6391)
  t745 = extract<31:24>(v6391)
  t746 = extract<23:16>(v6391)
  t747 = extract<15:8>(v6391)
  t748 = extract<63:56>(v6581)
  t749 = extract<55:48>(v6581)
  t750 = extract<47:40>(v6581)
  t751 = extract<39:32>(v6581)
  t752 = extract<31:24>(v6581)
  t753 = extract<23:16>(v6581)
  t754 = extract<15:8>(v6581)
  t755 = (v6596 - v6603)
  t756 = (v6691 - v6698)
  t757 = (v6792 - v6799)
  t758 = ((v6807 == 1) ? 0x1 : 0x0)
  t759 = ((((v6706 == 1) ? 0x1 : 0x0) & ((v6611 == 1) ? 0x1 : 0x0)) & ((v6807 == 1) ? 0x1 : 0x0))
  t760 = zext<?>(v7019)
  t761 = (v7020 & 0x1)
  t762 = extract<63:56>(v7024)
  t763 = extract<55:48>(v7024)
  t764 = extract<47:40>(v7024)
  t765 = extract<39:32>(v7024)
  t766 = extract<31:24>(v7023)
  t767 = extract<23:16>(v7023)
  t768 = extract<15:8>(v7023)
  t769 = extract<63:56>(v7141)
  t770 = extract<55:48>(v7141)
  t771 = extract<47:40>(v7141)
  t772 = extract<39:32>(v7141)
  t773 = extract<63:56>(v7392)
  t774 = extract<55:48>(v7392)
  t775 = extract<47:40>(v7392)
  t776 = extract<39:32>(v7392)
  t777 = extract<31:24>(v7392)
  t778 = extract<23:16>(v7392)
  t779 = extract<15:8>(v7392)
  t780 = extract<63:56>(v7042)
  t781 = extract<55:48>(v7042)
  t782 = extract<47:40>(v7042)
  t783 = extract<39:32>(v7042)
  t784 = extract<31:24>(v7042)
  t785 = extract<23:16>(v7042)
  t786 = extract<15:8>(v7042)
  t787 = extract<63:56>(v7496)
  t788 = extract<55:48>(v7496)
  t789 = extract<47:40>(v7496)
  t790 = extract<39:32>(v7496)
  t791 = extract<31:24>(v7496)
  t792 = extract<23:16>(v7496)
  t793 = extract<15:8>(v7496)
  t794 = (v7661 - v7668)
  t795 = (v7766 - v7773)
  t796 = extract<31:0>(v7685)
  t797 = (v7857 - v7864)
  t798 = extract<31:0>(v7881)
  t799 = ((v7879 == 1) ? 0x1 : 0x0)
  t800 = ((((v7683 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) & 0x1)
  t801 = zext<?>(v8043)
  t802 = (v8044 & v7883)
  t803 = extract<63:56>(v8059)
  t804 = extract<55:48>(v8059)
  t805 = extract<47:40>(v8059)
  t806 = extract<39:32>(v8059)
  t807 = extract<31:24>(v8059)
  t808 = extract<23:16>(v8059)
  t809 = extract<15:8>(v8059)
  t810 = (v8091 - v8089)
  t811 = (extract<31:0>(v8115) + v3677)
  t812 = (v3677 | 0x1ffff)
  t813 = (v8113 - v8138)
  t814 = (v8119 - (v8130 + zext<?>(v8142)))
  t815 = (v8148 + 0x1ffff)
  t816 = extract<63:56>(v8048)
  t817 = extract<55:48>(v8048)
  t818 = extract<47:40>(v8048)
  t819 = extract<39:32>(v8048)
  t820 = extract<31:24>(v8047)
  t821 = extract<23:16>(v8047)
  t822 = extract<15:8>(v8047)
  t823 = extract<63:56>(v8232)
  t824 = extract<55:48>(v8232)
  t825 = extract<47:40>(v8232)
  t826 = extract<39:32>(v8232)
  t827 = extract<31:24>(v8232)
  t828 = extract<23:16>(v8232)
  t829 = extract<15:8>(v8232)
  t830 = extract<63:56>(v8261)
  t831 = extract<55:48>(v8261)
  t832 = extract<47:40>(v8261)
  t833 = extract<39:32>(v8261)
  t834 = extract<31:24>(v8261)
  t835 = extract<23:16>(v8261)
  t836 = extract<15:8>(v8261)
  t837 = extract<63:56>(v8067)
  t838 = extract<55:48>(v8067)
  t839 = extract<47:40>(v8067)
  t840 = extract<39:32>(v8067)
  t841 = extract<31:24>(v8067)
  t842 = extract<23:16>(v8067)
  t843 = extract<15:8>(v8067)
  t844 = extract<63:56>(v8283)
  t845 = extract<55:48>(v8283)
  t846 = extract<47:40>(v8283)
  t847 = extract<39:32>(v8283)
  t848 = extract<31:24>(v8283)
  t849 = extract<23:16>(v8283)
  t850 = extract<15:8>(v8283)
  t851 = extract<63:56>(v8357)
  t852 = extract<55:48>(v8357)
  t853 = extract<47:40>(v8357)
  t854 = extract<39:32>(v8357)
  t855 = extract<63:56>(v8512)
  t856 = extract<55:48>(v8512)
  t857 = extract<47:40>(v8512)
  t858 = extract<39:32>(v8512)
  t859 = extract<31:24>(v8512)
  t860 = extract<23:16>(v8512)
  t861 = extract<15:8>(v8512)
  t862 = extract<63:56>(v8878)
  t863 = extract<55:48>(v8878)
  t864 = extract<47:40>(v8878)
  t865 = extract<39:32>(v8878)
  t866 = extract<31:24>(v8878)
  t867 = extract<23:16>(v8878)
  t868 = extract<15:8>(v8878)
  t869 = extract<63:56>(v9018)
  t870 = extract<55:48>(v9018)
  t871 = extract<47:40>(v9018)
  t872 = extract<39:32>(v9018)
  t873 = extract<31:24>(v9018)
  t874 = extract<23:16>(v9018)
  t875 = extract<15:8>(v9018)
  t876 = extract<63:56>(v9107)
  t877 = extract<55:48>(v9107)
  t878 = extract<47:40>(v9107)
  t879 = extract<39:32>(v9107)
  t880 = extract<31:24>(v9107)
  t881 = extract<23:16>(v9107)
  t882 = extract<15:8>(v9107)
  t883 = extract<63:56>(v9144)
  t884 = extract<55:48>(v9144)
  t885 = extract<47:40>(v9144)
  t886 = extract<39:32>(v9144)
  t887 = extract<31:24>(v9144)
  t888 = extract<23:16>(v9144)
  t889 = extract<15:8>(v9144)
  t890 = extract<63:56>(v9205)
  t891 = extract<55:48>(v9205)
  t892 = extract<47:40>(v9205)
  t893 = extract<39:32>(v9205)
  t894 = extract<31:24>(v9205)
  t895 = extract<23:16>(v9205)
  t896 = extract<15:8>(v9205)
  t897 = ((((v6706 == 1) ? 0x1 : 0x0) & ((v6807 == 1) ? 0x1 : 0x0)) & ((v6611 == 1) ? 0x1 : 0x0))
  t898 = zext<?>(v9503)
  t899 = (v9504 & 0x1)
  t900 = (v9509 | 0x1)
  t901 = (0x1 | v9544)
  t902 = ((((v7879 == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) & 0x1)
  t903 = zext<?>(v9636)
  t904 = (extract<31:0>(v9640) & v9637)
  t905 = extract<63:56>(v9307)
  t906 = extract<55:48>(v9307)
  t907 = extract<47:40>(v9307)
  t908 = extract<39:32>(v9307)
  t909 = extract<31:24>(v9307)
  t910 = extract<23:16>(v9307)
  t911 = extract<15:8>(v9307)
  t912 = extract<63:56>(v9737)
  t913 = extract<55:48>(v9737)
  t914 = extract<47:40>(v9737)
  t915 = extract<39:32>(v9737)
  t916 = extract<31:24>(v9737)
  t917 = extract<23:16>(v9737)
  t918 = extract<15:8>(v9737)
  t919 = extract<63:56>(v9428)
  t920 = extract<55:48>(v9428)
  t921 = extract<47:40>(v9428)
  t922 = extract<39:32>(v9428)
  t923 = extract<31:24>(v9428)
  t924 = extract<23:16>(v9428)
  t925 = extract<15:8>(v9428)
  t926 = extract<63:56>(v9758)
  t927 = extract<55:48>(v9758)
  t928 = extract<47:40>(v9758)
  t929 = extract<39:32>(v9758)
  t930 = extract<31:24>(v9758)
  t931 = extract<23:16>(v9758)
  t932 = extract<15:8>(v9758)
  t933 = extract<63:56>(v9750)
  t934 = extract<55:48>(v9750)
  t935 = extract<47:40>(v9750)
  t936 = extract<39:32>(v9750)
  t937 = extract<31:24>(v9750)
  t938 = extract<23:16>(v9750)
  t939 = extract<15:8>(v9750)
  t940 = extract<63:56>(v9815)
  t941 = extract<55:48>(v9815)
  t942 = extract<47:40>(v9815)
  t943 = extract<39:32>(v9815)
  t944 = extract<31:24>(v9815)
  t945 = extract<23:16>(v9815)
  t946 = extract<15:8>(v9815)
  t947 = extract<63:56>(v9844)
  t948 = extract<55:48>(v9844)
  t949 = extract<47:40>(v9844)
  t950 = extract<39:32>(v9844)
  t951 = extract<31:24>(v9844)
  t952 = extract<23:16>(v9844)
  t953 = extract<15:8>(v9844)
  t954 = concat(v9778, v9779, v9780, v9781, v9782, v9783, v9784, v9785, v9789, v9790, v9791, v9792, v9793, v9794, v9795, v9796)
  t955 = extract<63:56>(v10113)
  t956 = extract<55:48>(v10113)
  t957 = extract<47:40>(v10113)
  t958 = extract<39:32>(v10113)
  t959 = extract<31:24>(v10113)
  t960 = extract<23:16>(v10113)
  t961 = extract<15:8>(v10113)
  t962 = extract<63:56>(v10117)
  t963 = extract<55:48>(v10117)
  t964 = extract<47:40>(v10117)
  t965 = extract<39:32>(v10117)
  t966 = extract<31:24>(v10117)
  t967 = extract<23:16>(v10117)
  t968 = extract<15:8>(v10117)
  t969 = extract<63:56>(v10137)
  t970 = extract<55:48>(v10137)
  t971 = extract<47:40>(v10137)
  t972 = extract<39:32>(v10137)
  t973 = extract<31:24>(v10137)
  t974 = extract<23:16>(v10137)
  t975 = extract<15:8>(v10137)
  t976 = extract<63:56>(v10127)
  t977 = extract<55:48>(v10127)
  t978 = extract<47:40>(v10127)
  t979 = extract<39:32>(v10127)
  t980 = extract<31:24>(v10127)
  t981 = extract<23:16>(v10127)
  t982 = extract<15:8>(v10127)
  t983 = extract<63:56>(v10133)
  t984 = extract<55:48>(v10133)
  t985 = extract<47:40>(v10133)
  t986 = extract<39:32>(v10133)
  t987 = extract<31:24>(v10133)
  t988 = extract<23:16>(v10133)
  t989 = extract<15:8>(v10133)
  t990 = extract<63:56>(v10091)
  t991 = extract<55:48>(v10091)
  t992 = extract<47:40>(v10091)
  t993 = extract<39:32>(v10091)
  t994 = extract<31:24>(v10091)
  t995 = extract<23:16>(v10091)
  t996 = extract<15:8>(v10091)
  t997 = extract<63:56>(v10125)
  t998 = extract<55:48>(v10125)
  t999 = extract<47:40>(v10125)
  t1000 = extract<39:32>(v10125)
  t1001 = extract<31:24>(v10125)
  t1002 = extract<23:16>(v10125)
  t1003 = extract<15:8>(v10125)
  t1004 = extract<7:0>(v10403)
  t1005 = (0x2 * extract<7:0>(v10403))
  t1006 = (0x3 * extract<7:0>(v10403))
  t1007 = (0x4 * extract<7:0>(v10403))
  t1008 = (0x5 * extract<7:0>(v10403))
  t1009 = (0x6 * extract<7:0>(v10403))
  t1010 = (0x7 * extract<7:0>(v10403))
  t1011 = (0x8 * extract<7:0>(v10403))
  t1012 = (0x9 * extract<7:0>(v10403))
  t1013 = (0xa * extract<7:0>(v10403))
  t1014 = (0xb * extract<7:0>(v10403))
  t1015 = (0xc * extract<7:0>(v10403))
  t1016 = (0xd * extract<7:0>(v10403))
  t1017 = (0xe * extract<7:0>(v10403))
  t1018 = (0xf * extract<7:0>(v10403))
  t1019 = (0x10 * extract<7:0>(v10403))
  t1020 = (0x11 * extract<7:0>(v10403))
  t1021 = (0x12 * extract<7:0>(v10403))
  t1022 = (0x13 * extract<7:0>(v10403))
  t1023 = (0x14 * extract<7:0>(v10403))
  t1024 = (0x15 * extract<7:0>(v10403))
  t1025 = (0x16 * extract<7:0>(v10403))
  t1026 = (0x17 * extract<7:0>(v10403))
  t1027 = (0x18 * extract<7:0>(v10403))
  t1028 = (0x19 * extract<7:0>(v10403))
  t1029 = (0x1a * extract<7:0>(v10403))
  t1030 = (0x1b * extract<7:0>(v10403))
  t1031 = (0x1c * extract<7:0>(v10403))
  t1032 = (0x1d * extract<7:0>(v10403))
  t1033 = (0x1e * extract<7:0>(v10403))
  t1034 = (0x1f * extract<7:0>(v10403))
  t1035 = (0x20 * extract<7:0>(v10403))
  t1036 = (0x21 * extract<7:0>(v10403))
  t1037 = (0x22 * extract<7:0>(v10403))
  t1038 = (0x23 * extract<7:0>(v10403))
  t1039 = (0x24 * extract<7:0>(v10403))
  t1040 = (0x25 * extract<7:0>(v10403))
  t1041 = (0x26 * extract<7:0>(v10403))
  t1042 = (0x27 * extract<7:0>(v10403))
  t1043 = (0x28 * extract<7:0>(v10403))
  t1044 = (0x29 * extract<7:0>(v10403))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808e1bf3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805c8c34: mov rbp, rsp
    rbp = v2770;

    // 0x1805c8c3e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805c8c49: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805c8c52: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805c8c5e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805c8c6a: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805c8c7b: lea rdx, [rsi + rcx]
    rdx = t1;

    // 0x1805c8c7f: mov rax, rsi
    rax = v2805;

    // 0x1805c8c82: shr rax, 0x25
    rax = t2;

    // 0x1805c8c90: and rdx, rsi
    rdx = t3;

    // 0x1805c8c96: adc eax, 0
    rax = t4;

    // 0x1805c8c99: shl rax, 0x25
    rax = t5;

    // 0x1805c8c9d: or rax, rdx
    rax = t6;

    // 0x1805c8ca0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1805c8cda: mov rcx, rsi
    rcx = v2961;

    // 0x1805c8cdd: sub rcx, rax
    rcx = t7;

    // 0x1805c8ce0: imul rcx, rdx
    rcx = v2965;

    // 0x1805c8ce4: mov rbx, rdx
    rbx = v2959;

    // 0x1805c8ceb: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1805c8cfa: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1805c8d06: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1805c8d0e: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1805c8d16: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1805c8d34: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1805c8d40: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1805c8d7c: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1805c8d84: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1805c8da0: mov rdx, rsi
    rdx = v3126;

    // 0x1805c8da3: mov r10, rsi
    r10 = v3126;

    // 0x1805c8dba: imul rsi, rbx
    rsi = v3159;

    // 0x1805c8ddf: mov rax, r10
    rax = v3136;

    // 0x1805c8df2: imul rsi, rbx
    rsi = v3221;

    // 0x1805c8df9: mov rbx, r14
    rbx = v3018;

    // 0x1805c8e24: mov r14, r8
    r14 = v3016;

    // 0x1805c8e27: shr r14, 0x24
    r14 = t8;

    // 0x1805c8e2b: mov r10, rcx
    r10 = v3115;

    // 0x1805c8e2e: lea rsi, [rcx + r8]
    rsi = v3016;

    // 0x1805c8e3d: xor r11, rdi
    r11 = t9;

    // 0x1805c8e76: add r9, rcx
    r9 = t10;

    // 0x1805c8ebb: mov r11, qword ptr [rbp - 0x28]
    r11 = v3003;

    // 0x1805c8ebf: mov r15, r11
    r15 = v3491;

    // 0x1805c8ecc: and r15, rbx
    r15 = t11;

    // 0x1805c8ecf: mov rax, r8
    rax = v3016;

    // 0x1805c8ed2: mov rcx, r8
    rcx = v3016;

    // 0x1805c8ed5: and rcx, rbx
    rcx = t12;

    // 0x1805c8ee2: add r10, r10
    r10 = v3515;

    // 0x1805c8ee5: mov r9, rsi
    r9 = v3303;

    // 0x1805c8ee8: and r9, rbx
    r9 = t13;

    // 0x1805c8eeb: lea r8, [rsi + r11]
    r8 = t14;

    // 0x1805c8eef: sub r8, r10
    r8 = v3550;

    // 0x1805c8ef9: and r8, rbx
    r8 = t15;

    // 0x1805c8efc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3115;

    // 0x1805c8f04: shr rax, 0x25
    rax = t16;

    // 0x1805c8f08: shr r11, 0x25
    r11 = t17;

    // 0x1805c8f11: seta bl
    rbx = t18;

    // 0x1805c8f1e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3273;

    // 0x1805c8f26: add r11d, eax
    r11 = t19;

    // 0x1805c8f29: add r11d, edx
    r11 = t19;

    // 0x1805c8f2c: sub r11d, r14d
    r11 = t19;

    // 0x1805c8f39: adc r11d, ebx
    r11 = t20;

    // 0x1805c8f3c: sub rsi, r10
    rsi = v3303;

    // 0x1805c8f49: and rsi, rax
    rsi = t21;

    // 0x1805c8f4f: sbb r11d, 0
    r11 = t20;

    // 0x1805c8f57: shl r11, 0x25
    r11 = t22;

    // 0x1805c8f5b: or r11, r8
    r11 = t23;

    // 0x1805c8f68: mov rdi, r11
    rdi = v3737;

    // 0x1805c8f6b: xor rdi, rsi
    rdi = t24;

    // 0x1805c8f6e: imul rdi, rsi
    rdi = t25;

    // 0x1805c8f72: mov rcx, rdi
    rcx = v3755;

    // 0x1805c8f75: shr rcx, 0x3c
    rcx = t26;

    // 0x1805c8f79: mov rax, rdi
    rax = v3755;

    // 0x1805c8f7c: shr rax, 0x20
    rax = t27;

    // 0x1805c8f80: shr rax, cl
    rax = t28;

    // 0x1805c8f83: xor rax, rdi
    rax = t29;

    // 0x1805c8f90: mov r8, r11
    r8 = v3737;

    // 0x1805c8f93: xor r8, rdi
    r8 = t30;

    // 0x1805c8f96: imul r8, rdi
    r8 = t31;

    // 0x1805c8f9a: mov rcx, r8
    rcx = v3802;

    // 0x1805c8f9d: shr rcx, 0x3c
    rcx = t32;

    // 0x1805c8fa1: mov r9, r8
    r9 = v3802;

    // 0x1805c8fa4: shr r9, 0x20
    r9 = t33;

    // 0x1805c8fa8: shr r9, cl
    r9 = t34;

    // 0x1805c8fab: imul rax, rsi
    rax = t35;

    // 0x1805c8faf: xor r9, r8
    r9 = t36;

    // 0x1805c8fb2: imul r9, rdi
    r9 = t37;

    // 0x1805c8fb6: xor rax, r9
    rax = t38;

    // 0x1805c8fc8: sete sil
    rsi = t39;

    // 0x1805c8fd9: mov rdi, r11
    rdi = v3737;

    // 0x1805c8fdc: xor rdi, rax
    rdi = t40;

    // 0x1805c8fdf: imul rdi, rax
    rdi = t41;

    // 0x1805c8fe3: mov rcx, rdi
    rcx = v3890;

    // 0x1805c8fe6: shr rcx, 0x3c
    rcx = t42;

    // 0x1805c8fea: mov r8, rdi
    r8 = v3890;

    // 0x1805c8fed: shr r8, 0x20
    r8 = t43;

    // 0x1805c8ff1: shr r8, cl
    r8 = t44;

    // 0x1805c8ff4: xor r8, rdi
    r8 = t45;

    // 0x1805c8ff7: imul r8, rax
    r8 = t46;

    // 0x1805c8ffb: xor r8, r9
    r8 = t47;

    // 0x1805c9011: sete cl
    rcx = t48;

    // 0x1805c9014: mov ebx, ecx
    rbx = t49;

    // 0x1805c9023: mov rdi, r11
    rdi = v3737;

    // 0x1805c9026: xor rdi, rax
    rdi = t50;

    // 0x1805c9029: imul rdi, rax
    rdi = t51;

    // 0x1805c902d: mov rcx, rdi
    rcx = v3988;

    // 0x1805c9030: shr rcx, 0x3c
    rcx = t52;

    // 0x1805c9034: mov r8, rdi
    r8 = v3988;

    // 0x1805c9037: shr r8, 0x20
    r8 = t53;

    // 0x1805c903b: shr r8, cl
    r8 = t54;

    // 0x1805c903e: xor r8, rdi
    r8 = t55;

    // 0x1805c9041: imul r8, rax
    r8 = t56;

    // 0x1805c9045: mov ecx, ebx
    rcx = t49;

    // 0x1805c9047: and ecx, esi
    rcx = t57;

    // 0x1805c9049: xor r8, r9
    r8 = t58;

    // 0x1805c905c: sete r9b
    r9 = t59;

    // 0x1805c9067: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3449;

    // 0x1805c906e: and ecx, r9d
    rcx = t60;

    // 0x1805c9071: imul r12, rcx
    r12 = t61;

    // 0x1805c9075: mov rsi, rcx
    rsi = v4077;

    // 0x1805c907c: mov rax, qword ptr [rbp - 0x80]
    rax = v3429;

    // 0x1805c9083: sub rdi, r12
    rdi = t62;

    // 0x1805c908d: add rax, r12
    rax = t63;

    // 0x1805c9090: mov r12, qword ptr [rbp - 0x48]
    r12 = v2959;

    // 0x1805c9094: imul rdi, r12
    rdi = v4111;

    // 0x1805c9098: add rax, rdi
    rax = t64;

    // 0x1805c909b: mov rcx, rax
    rcx = v4141;

    // 0x1805c90bb: mov r8, r11
    r8 = v3737;

    // 0x1805c90be: xor r8, rax
    r8 = t65;

    // 0x1805c90c1: imul r8, rax
    r8 = t66;

    // 0x1805c90c5: mov rcx, r8
    rcx = v4177;

    // 0x1805c90c8: shr rcx, 0x3c
    rcx = t67;

    // 0x1805c90cc: mov rdi, r8
    rdi = v4177;

    // 0x1805c90cf: shr rdi, 0x20
    rdi = t68;

    // 0x1805c90d3: shr rdi, cl
    rdi = t69;

    // 0x1805c90d6: xor rdi, r8
    rdi = t70;

    // 0x1805c90e3: mov r10, r11
    r10 = v3737;

    // 0x1805c90e6: xor r10, r8
    r10 = t71;

    // 0x1805c90e9: imul r10, r8
    r10 = t72;

    // 0x1805c90ed: mov rcx, r10
    rcx = v4224;

    // 0x1805c90f0: shr rcx, 0x3c
    rcx = t73;

    // 0x1805c90f4: mov r11, r10
    r11 = v4224;

    // 0x1805c90f7: shr r11, 0x20
    r11 = t74;

    // 0x1805c90fb: shr r11, cl
    r11 = t75;

    // 0x1805c90fe: imul rdi, rax
    rdi = t76;

    // 0x1805c9102: xor r11, r10
    r11 = t77;

    // 0x1805c9105: imul r11, r8
    r11 = t78;

    // 0x1805c9109: xor r11, rdi
    r11 = t79;

    // 0x1805c9116: xor rax, r11
    rax = t80;

    // 0x1805c9123: add r8, rax
    r8 = t81;

    // 0x1805c9126: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3018;

    // 0x1805c912d: mov rax, rdx
    rax = v4294;

    // 0x1805c9134: mov rcx, r8
    rcx = v4286;

    // 0x1805c9137: shr rcx, 0x25
    rcx = t82;

    // 0x1805c913b: add ecx, eax
    rcx = t83;

    // 0x1805c9147: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2910;

    // 0x1805c914e: mov rdi, rdx
    rdi = v4294;

    // 0x1805c915e: lea r11, [r8 + rdx]
    r11 = t84;

    // 0x1805c9162: and r11, r14
    r11 = t85;

    // 0x1805c916b: seta r10b
    r10 = t86;

    // 0x1805c916f: lea edi, [rcx + r10]
    rdi = t87;

    // 0x1805c9173: shl rdi, 0x25
    rdi = t88;

    // 0x1805c9177: or rdi, r11
    rdi = t89;

    // 0x1805c91aa: mov rax, r14
    rax = v4401;

    // 0x1805c91b7: add rax, rdi
    rax = t90;

    // 0x1805c91ba: imul rax, rsi
    rax = t91;

    // 0x1805c91be: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3126;

    // 0x1805c91c5: sub r14, rax
    r14 = t92;

    // 0x1805c91c8: imul r14, r12
    r14 = v4483;

    // 0x1805c91cc: add rax, r11
    rax = t93;

    // 0x1805c920f: mov ebx, dword ptr [rbp - 0x18]
    rbx = t94;

    // 0x1805c9212: mov r13d, ebx
    r13 = t94;

    // 0x1805c9215: and r13b, byte ptr [rbp - 0x10]
    r13 = t95;

    // 0x1805c9219: movzx r13d, r13b
    r13 = t96;

    // 0x1805c921d: and r13d, r9d
    r13 = t97;

    // 0x1805c9220: imul r12, r13
    r12 = t98;

    // 0x1805c9224: imul r11, r13
    r11 = t99;

    // 0x1805c9228: add r11, rdi
    r11 = t100;

    // 0x1805c922b: adc r12, r15
    r12 = t101;

    // 0x1805c922e: movq xmm0, r12
    zmm0 = t102;

    // 0x1805c9233: movq xmm1, r11
    zmm1 = t103;

    // 0x1805c9238: punpcklqdq xmm1, xmm0
    zmm1 = t104;

    // 0x1805c9242: lea rax, [rdx + r8]
    rax = t105;

    // 0x1805c9246: add rax, 0x10
    rax = t106;

    // 0x1805c9254: mov r11, qword ptr [rbp - 0x40]
    r11 = v2910;

    // 0x1805c9265: and rax, rdi
    rax = t107;

    // 0x1805c926c: adc ecx, r10d
    rcx = t108;

    // 0x1805c927c: mov r10, rdi
    r10 = v4715;

    // 0x1805c9282: add r10, rax
    r10 = t109;

    // 0x1805c9285: shl rcx, 0x25
    rcx = t110;

    // 0x1805c9289: add r10, rcx
    r10 = t111;

    // 0x1805c928c: mov r13, qword ptr [rbp - 0x20]
    r13 = v4077;

    // 0x1805c9290: imul r10, r13
    r10 = t112;

    // 0x1805c9294: mov r14, rsi
    r14 = v4473;

    // 0x1805c929a: sub rdi, r10
    rdi = t113;

    // 0x1805c92a0: add r8, r10
    r8 = t114;

    // 0x1805c92a3: mov r10, qword ptr [rbp - 0x48]
    r10 = v2959;

    // 0x1805c92a7: imul rdi, r10
    rdi = v4772;

    // 0x1805c92ab: add r8, rdi
    r8 = t115;

    // 0x1805c92ae: and r9d, dword ptr [rbp - 0x10]
    r9 = t116;

    // 0x1805c92b2: and r9d, ebx
    r9 = t117;

    // 0x1805c92b5: mov rsi, r11
    rsi = v4678;

    // 0x1805c92cf: imul r9d, ecx
    r9 = t118;

    // 0x1805c92d3: add eax, r9d
    rax = t119;

    // 0x1805c92d6: add eax, 0xeed78a3f
    rax = t120;

    // 0x1805c9311: imul rsi, r13
    rsi = t121;

    // 0x1805c9315: mov r9, r14
    r9 = v4762;

    // 0x1805c931b: sub rcx, rsi
    rcx = t122;

    // 0x1805c9321: add rax, rsi
    rax = t123;

    // 0x1805c9324: mov rdi, r10
    rdi = v4796;

    // 0x1805c9327: imul rcx, r10
    rcx = v4939;

    // 0x1805c932b: add rax, rcx
    rax = t124;

    // 0x1805c932e: mov r10, qword ptr [rbp - 0x108]
    r10 = v4532;

    // 0x1805c933a: mov r12, qword ptr [rbp - 0x78]
    r12 = v4551;

    // 0x1805c9374: imul rsi, r13
    rsi = t125;

    // 0x1805c937b: sub rcx, rsi
    rcx = t126;

    // 0x1805c9381: add rax, rsi
    rax = t127;

    // 0x1805c9384: imul rcx, rdi
    rcx = v5041;

    // 0x1805c9388: add rax, rcx
    rax = t128;

    // 0x1805c93b8: imul rcx, r13
    rcx = t129;

    // 0x1805c93bf: sub rax, rcx
    rax = t130;

    // 0x1805c93c5: add r15, rcx
    r15 = t131;

    // 0x1805c93c8: imul rax, rdi
    rax = v5131;

    // 0x1805c93cc: add r15, rax
    r15 = t132;

    // 0x1805c93ed: imul rcx, r13
    rcx = t133;

    // 0x1805c93f4: sub rax, rcx
    rax = t134;

    // 0x1805c93fa: add rbx, rcx
    rbx = t135;

    // 0x1805c93fd: mov rcx, rdi
    rcx = v4963;

    // 0x1805c9400: imul rax, rdi
    rax = v5200;

    // 0x1805c9404: add rbx, rax
    rbx = t136;

    // 0x1805c9429: imul rsi, r13
    rsi = t137;

    // 0x1805c9431: sub rdi, rsi
    rdi = t138;

    // 0x1805c9434: imul rdi, rcx
    rdi = v5276;

    // 0x1805c944a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x1805c944e: sub rcx, rdx
    rcx = t139;

    // 0x1805c9451: add rax, rcx
    rax = t140;

    // 0x1805c9454: sub rax, rsi
    rax = t141;

    // 0x1805c945a: add r14, rsi
    r14 = t142;

    // 0x1805c945d: sub rax, rdi
    rax = t143;

    // 0x1805c9460: add r14, rdi
    r14 = t144;

    // 0x1805c9463: imul rax, rbx
    rax = v5349;

    // 0x1805c9467: add r14, rax
    r14 = t145;

    // 0x1805c94ba: mov rsi, rax
    rsi = v5429;

    // 0x1805c94bd: mov rax, rbx
    rax = v5305;

    // 0x1805c94c8: mov rbx, rdi
    rbx = v5408;

    // 0x1805c94cb: imul rbx, rax
    rbx = v5467;

    // 0x1805c94fa: imul rdi, r13
    rdi = t146;

    // 0x1805c9501: sub rax, rdi
    rax = t147;

    // 0x1805c9507: add rsi, rdi
    rsi = t148;

    // 0x1805c950a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2959;

    // 0x1805c950e: imul rax, r12
    rax = v5533;

    // 0x1805c9512: add rsi, rax
    rsi = t149;

    // 0x1805c9529: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3330;

    // 0x1805c9530: and edi, eax
    rdi = t150;

    // 0x1805c9557: imul rdi, r13
    rdi = t151;

    // 0x1805c955e: sub rax, rdi
    rax = t152;

    // 0x1805c9564: add rsi, rdi
    rsi = t153;

    // 0x1805c9567: imul rax, r12
    rax = v5653;

    // 0x1805c956b: add rsi, rax
    rsi = t154;

    // 0x1805c9592: imul r8, r13
    r8 = t155;

    // 0x1805c9596: sub rax, r8
    rax = t156;

    // 0x1805c9599: add r8, rdi
    r8 = t157;

    // 0x1805c95a9: sub rcx, r8
    rcx = t158;

    // 0x1805c95ac: add rcx, rdi
    rcx = t159;

    // 0x1805c95af: imul rax, r12
    rax = v5739;

    // 0x1805c95b3: sub rcx, rax
    rcx = t160;

    // 0x1805c95c0: add rdi, rcx
    rdi = t161;

    // 0x1805c95c3: add r8, rdx
    r8 = t162;

    // 0x1805c95c6: add r8, rax
    r8 = t163;

    // 0x1805c95c9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5305;

    // 0x1805c95cd: imul rdi, rdx
    rdi = v5794;

    // 0x1805c95d1: add r8, rdi
    r8 = t164;

    // 0x1805c9612: imul rdi, rdx
    rdi = v5871;

    // 0x1805c9623: mov r9, r11
    r9 = v4678;

    // 0x1805c962c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3737;

    // 0x1805c9630: mov rax, rsi
    rax = v5931;

    // 0x1805c9633: shr rax, cl
    rax = t165;

    // 0x1805c9644: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3059;

    // 0x1805c964b: mov r8, r13
    r8 = v5955;

    // 0x1805c964e: xor r8, rax
    r8 = v5953;

    // 0x1805c9655: mov rcx, r8
    rcx = v5966;

    // 0x1805c965c: mov rdi, r8
    rdi = v5966;

    // 0x1805c9670: mov r12, r13
    r12 = v5955;

    // 0x1805c9673: mov rdx, r13
    rdx = v5955;

    // 0x1805c9676: xor r12, r11
    r12 = v5995;

    // 0x1805c967d: mov rcx, r12
    rcx = v6008;

    // 0x1805c9684: mov r13, r12
    r13 = v6008;

    // 0x1805c96b6: mov r11, rdx
    r11 = v5999;

    // 0x1805c96b9: xor r11, rax
    r11 = v6076;

    // 0x1805c96c0: mov rcx, r11
    rcx = v6087;

    // 0x1805c96c7: mov r12, r11
    r12 = v6087;

    // 0x1805c96f2: mov r12, rdx
    r12 = v5999;

    // 0x1805c96f5: xor r12, rax
    r12 = v6143;

    // 0x1805c96fc: mov rcx, r12
    rcx = v6154;

    // 0x1805c9703: mov r13, r12
    r13 = v6154;

    // 0x1805c9736: mov r12, rdx
    r12 = v5999;

    // 0x1805c9739: xor r12, r11
    r12 = v6226;

    // 0x1805c9740: mov rcx, r12
    rcx = v6237;

    // 0x1805c9747: mov r13, r12
    r13 = v6237;

    // 0x1805c9787: xor rsi, rdi
    rsi = t166;

    // 0x1805c978a: imul rsi, rdi
    rsi = t167;

    // 0x1805c978e: mov rcx, rsi
    rcx = v6333;

    // 0x1805c9791: shr rcx, 0x3c
    rcx = t168;

    // 0x1805c9795: mov r11, rsi
    r11 = v6333;

    // 0x1805c9798: shr r11, 0x20
    r11 = t169;

    // 0x1805c979c: shr r11, cl
    r11 = t170;

    // 0x1805c97a8: xor r11, rsi
    r11 = t171;

    // 0x1805c97ab: imul r11, rdi
    r11 = t172;

    // 0x1805c97af: xor r11, qword ptr [rbp - 0x38]
    r11 = t173;

    // 0x1805c97be: mov rax, r11
    rax = v6391;

    // 0x1805c97c1: sub rax, r8
    rax = v6413;

    // 0x1805c97ce: add r15, rax
    r15 = t174;

    // 0x1805c97d1: imul r15, qword ptr [rbp - 0x20]
    r15 = t175;

    // 0x1805c97d6: add r15, r8
    r15 = v6433;

    // 0x1805c97e3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1805c97e7: mov rdi, r13
    rdi = v6447;

    // 0x1805c97ea: xor rdi, rdx
    rdi = t176;

    // 0x1805c97ed: imul rdi, rdx
    rdi = t177;

    // 0x1805c97f1: mov rcx, rdi
    rcx = v6458;

    // 0x1805c97f4: shr rcx, 0x3c
    rcx = t178;

    // 0x1805c97f8: mov rax, rdi
    rax = v6458;

    // 0x1805c97fb: shr rax, 0x20
    rax = t179;

    // 0x1805c97ff: shr rax, cl
    rax = t180;

    // 0x1805c9802: xor rax, rdi
    rax = t181;

    // 0x1805c980f: mov r8, r13
    r8 = v6447;

    // 0x1805c9812: xor r8, rdi
    r8 = t182;

    // 0x1805c9815: imul r8, rdi
    r8 = t183;

    // 0x1805c9819: mov rcx, r8
    rcx = v6505;

    // 0x1805c981c: shr rcx, 0x3c
    rcx = t184;

    // 0x1805c9820: mov r11, r8
    r11 = v6505;

    // 0x1805c9823: shr r11, 0x20
    r11 = t185;

    // 0x1805c9827: shr r11, cl
    r11 = t186;

    // 0x1805c982a: imul rax, rdx
    rax = t187;

    // 0x1805c982e: xor r11, r8
    r11 = t188;

    // 0x1805c9831: imul r11, rdi
    r11 = t189;

    // 0x1805c9838: mov r12, qword ptr [rbp - 0x48]
    r12 = v2959;

    // 0x1805c9850: sub rsi, r15
    rsi = t190;

    // 0x1805c9853: imul rsi, rcx
    rsi = v6573;

    // 0x1805c985b: xor r11, rax
    r11 = t191;

    // 0x1805c9879: mov r8, r13
    r8 = v6447;

    // 0x1805c987c: xor r8, rdi
    r8 = t192;

    // 0x1805c987f: imul r8, rdi
    r8 = t193;

    // 0x1805c9883: mov rcx, r8
    rcx = v6628;

    // 0x1805c9886: shr rcx, 0x3c
    rcx = t194;

    // 0x1805c988a: mov r11, r8
    r11 = v6628;

    // 0x1805c988d: shr r11, 0x20
    r11 = t195;

    // 0x1805c9891: shr r11, cl
    r11 = t196;

    // 0x1805c989e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5230;

    // 0x1805c98a7: xor r11, r8
    r11 = t197;

    // 0x1805c98aa: imul r11, rdi
    r11 = t198;

    // 0x1805c98ae: xor r11, rax
    r11 = t199;

    // 0x1805c98cf: sete r10b
    r10 = t200;

    // 0x1805c98e4: mov r8, r13
    r8 = v6447;

    // 0x1805c98e7: xor r8, rdi
    r8 = t201;

    // 0x1805c98ea: imul r8, rdi
    r8 = t202;

    // 0x1805c98ee: mov rcx, r8
    rcx = v6731;

    // 0x1805c98f1: shr rcx, 0x3c
    rcx = t203;

    // 0x1805c98f5: mov r9, r8
    r9 = v6731;

    // 0x1805c98f8: shr r9, 0x20
    r9 = t204;

    // 0x1805c98fc: shr r9, cl
    r9 = t205;

    // 0x1805c990f: xor r9, r8
    r9 = t206;

    // 0x1805c9912: imul r9, rdi
    r9 = t207;

    // 0x1805c9916: xor r9, rax
    r9 = t208;

    // 0x1805c9926: sete dl
    rdx = t209;

    // 0x1805c9936: mov r8, r13
    r8 = v6447;

    // 0x1805c9939: xor r8, rdi
    r8 = t210;

    // 0x1805c993c: imul r8, rdi
    r8 = t211;

    // 0x1805c9940: mov rcx, r8
    rcx = v6826;

    // 0x1805c9943: shr rcx, 0x3c
    rcx = t212;

    // 0x1805c9947: mov r9, r8
    r9 = v6826;

    // 0x1805c994a: shr r9, 0x20
    r9 = t213;

    // 0x1805c994e: shr r9, cl
    r9 = t214;

    // 0x1805c9951: xor r9, r8
    r9 = t215;

    // 0x1805c9954: imul r9, rdi
    r9 = t216;

    // 0x1805c9958: xor r9, rax
    r9 = t217;

    // 0x1805c995b: sub r9, r15
    r9 = t218;

    // 0x1805c995e: sub r9, rsi
    r9 = t219;

    // 0x1805c996b: add rax, r9
    rax = t220;

    // 0x1805c996e: mov r13, rax
    r13 = v6891;

    // 0x1805c9983: mov r9, r14
    r9 = v6901;

    // 0x1805c9986: xor r9, rdi
    r9 = v6903;

    // 0x1805c998d: mov rcx, r9
    rcx = v6914;

    // 0x1805c9994: mov rax, r9
    rax = v6914;

    // 0x1805c99ab: mov r11, r14
    r11 = v6901;

    // 0x1805c99ae: xor r11, r9
    r11 = v6950;

    // 0x1805c99b5: mov rcx, r11
    rcx = v6961;

    // 0x1805c99bc: mov rbx, r11
    rbx = v6961;

    // 0x1805c99d1: and r10b, byte ptr [rbp - 0x68]
    r10 = t221;

    // 0x1805c99d5: and r10b, dl
    r10 = t222;

    // 0x1805c99d8: movzx ecx, r10b
    rcx = t223;

    // 0x1805c99dc: and ecx, r12d
    rcx = t224;

    // 0x1805c99e3: imul r13, rcx
    r13 = t225;

    // 0x1805c9a19: mov r9, r14
    r9 = v6901;

    // 0x1805c9a1c: xor r9, rdi
    r9 = v7099;

    // 0x1805c9a23: mov rcx, r9
    rcx = v7110;

    // 0x1805c9a2a: mov r11, r9
    r11 = v7110;

    // 0x1805c9a3e: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5602;

    // 0x1805c9a45: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5563;

    // 0x1805c9a7a: mov r10, rsi
    r10 = v7211;

    // 0x1805c9a8e: mov rdi, r14
    rdi = v6901;

    // 0x1805c9a91: xor rdi, rsi
    rdi = v7226;

    // 0x1805c9a98: mov rcx, rdi
    rcx = v7237;

    // 0x1805c9a9f: mov r9, rdi
    r9 = v7237;

    // 0x1805c9af0: mov r9, r14
    r9 = v6901;

    // 0x1805c9af3: xor r9, rdi
    r9 = v7350;

    // 0x1805c9afa: mov rcx, r9
    rcx = v7361;

    // 0x1805c9b01: mov r11, r9
    r11 = v7361;

    // 0x1805c9b15: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5935;

    // 0x1805c9b19: mov r8, qword ptr [rbp - 0x18]
    r8 = v5681;

    // 0x1805c9b2b: sub r11, r15
    r11 = t226;

    // 0x1805c9b2e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6581;

    // 0x1805c9b32: sub r11, rcx
    r11 = t227;

    // 0x1805c9b3c: sub r11, r13
    r11 = t228;

    // 0x1805c9b49: add rbx, r11
    rbx = t229;

    // 0x1805c9b57: imul rbx, rax
    rbx = v7464;

    // 0x1805c9b5b: lea rax, [rcx + r13]
    rax = t230;

    // 0x1805c9b66: lea rsi, [rax + r15]
    rsi = t231;

    // 0x1805c9b6a: add rsi, rbx
    rsi = t232;

    // 0x1805c9b77: mov r12, qword ptr [rbp - 0x58]
    r12 = v3046;

    // 0x1805c9b7b: mov r11, r12
    r11 = v7521;

    // 0x1805c9b7e: xor r11, r10
    r11 = t233;

    // 0x1805c9b81: imul r11, r10
    r11 = t234;

    // 0x1805c9b85: mov rcx, r11
    rcx = v7532;

    // 0x1805c9b88: shr rcx, 0x3c
    rcx = t235;

    // 0x1805c9b8c: mov rax, r11
    rax = v7532;

    // 0x1805c9b8f: shr rax, 0x20
    rax = t236;

    // 0x1805c9b93: shr rax, cl
    rax = t237;

    // 0x1805c9ba0: sub r9, rsi
    r9 = t238;

    // 0x1805c9ba3: xor rax, r11
    rax = t239;

    // 0x1805c9ba6: imul rax, r10
    rax = t240;

    // 0x1805c9bb4: mov r11, r12
    r11 = v7521;

    // 0x1805c9bb7: xor r11, r10
    r11 = t241;

    // 0x1805c9bba: imul r11, r10
    r11 = t242;

    // 0x1805c9bbe: mov rcx, r11
    rcx = v7593;

    // 0x1805c9bc1: shr rcx, 0x3c
    rcx = t243;

    // 0x1805c9bc5: mov rsi, r11
    rsi = v7593;

    // 0x1805c9bc8: shr rsi, 0x20
    rsi = t244;

    // 0x1805c9bcc: shr rsi, cl
    rsi = t245;

    // 0x1805c9bcf: xor rsi, r11
    rsi = t246;

    // 0x1805c9bd2: imul rsi, r10
    rsi = t247;

    // 0x1805c9bd6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2910;

    // 0x1805c9bda: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5305;

    // 0x1805c9be8: imul r9, rcx
    r9 = v7563;

    // 0x1805c9bec: xor rax, rsi
    rax = t248;

    // 0x1805c9bff: sete r8b
    r8 = t249;

    // 0x1805c9c14: mov r10, r12
    r10 = v7521;

    // 0x1805c9c17: xor r10, rax
    r10 = t250;

    // 0x1805c9c1a: imul r10, rax
    r10 = t251;

    // 0x1805c9c1e: mov rcx, r10
    rcx = v7709;

    // 0x1805c9c21: shr rcx, 0x3c
    rcx = t252;

    // 0x1805c9c25: mov r11, r10
    r11 = v7709;

    // 0x1805c9c28: shr r11, 0x20
    r11 = t253;

    // 0x1805c9c2c: shr r11, cl
    r11 = t254;

    // 0x1805c9c39: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5824;

    // 0x1805c9c40: mov r13, qword ptr [rbp - 0x88]
    r13 = v5893;

    // 0x1805c9c4b: xor r11, r10
    r11 = t255;

    // 0x1805c9c4e: imul r11, rax
    r11 = t256;

    // 0x1805c9c52: xor r11, rsi
    r11 = t257;

    // 0x1805c9c62: sete dl
    rdx = t258;

    // 0x1805c9c75: mov r10, r12
    r10 = v7521;

    // 0x1805c9c78: xor r10, rax
    r10 = t259;

    // 0x1805c9c7b: imul r10, rax
    r10 = t260;

    // 0x1805c9c7f: mov rcx, r10
    rcx = v7800;

    // 0x1805c9c82: shr rcx, 0x3c
    rcx = t261;

    // 0x1805c9c86: mov r11, r10
    r11 = v7800;

    // 0x1805c9c89: shr r11, 0x20
    r11 = t262;

    // 0x1805c9c8d: shr r11, cl
    r11 = t263;

    // 0x1805c9c90: xor r11, r10
    r11 = t264;

    // 0x1805c9c93: imul r11, rax
    r11 = t265;

    // 0x1805c9c97: mov eax, r8d
    rax = t266;

    // 0x1805c9c9a: and al, dl
    rax = t267;

    // 0x1805c9c9c: and al, dil
    rax = t268;

    // 0x1805c9c9f: xor r11, rsi
    r11 = t269;

    // 0x1805c9cb1: sete dl
    rdx = t270;

    // 0x1805c9cb4: mov edi, edx
    rdi = t271;

    // 0x1805c9cc6: mov r10, r12
    r10 = v7521;

    // 0x1805c9cc9: xor r10, r11
    r10 = t272;

    // 0x1805c9ccc: imul r10, r11
    r10 = t273;

    // 0x1805c9cd0: mov rcx, r10
    rcx = v7904;

    // 0x1805c9cd3: shr rcx, 0x3c
    rcx = t274;

    // 0x1805c9cd7: mov r12, r10
    r12 = v7904;

    // 0x1805c9cda: shr r12, 0x20
    r12 = t275;

    // 0x1805c9cde: shr r12, cl
    r12 = t276;

    // 0x1805c9ce1: xor r12, r10
    r12 = t277;

    // 0x1805c9ce4: imul r12, r11
    r12 = t278;

    // 0x1805c9ce8: xor r12, rsi
    r12 = t279;

    // 0x1805c9ceb: sub r12, r15
    r12 = t280;

    // 0x1805c9cee: sub r12, qword ptr [rbp - 0x30]
    r12 = t281;

    // 0x1805c9cf2: sub r12, qword ptr [rbp - 0x120]
    r12 = t282;

    // 0x1805c9cf9: sub r12, rbx
    r12 = t283;

    // 0x1805c9cfc: sub r12, r9
    r12 = t284;

    // 0x1805c9d09: add rcx, r12
    rcx = t285;

    // 0x1805c9d0c: add r15, qword ptr [rbp - 0x118]
    r15 = t286;

    // 0x1805c9d13: add r15, qword ptr [rbp - 0x128]
    r15 = t287;

    // 0x1805c9d1a: add r15, rbx
    r15 = t288;

    // 0x1805c9d1d: add r15, r9
    r15 = t289;

    // 0x1805c9d2a: add rdx, r15
    rdx = t290;

    // 0x1805c9d2d: movzx r10d, al
    r10 = t291;

    // 0x1805c9d31: and r10d, edi
    r10 = t292;

    // 0x1805c9d34: imul rcx, r10
    rcx = t293;

    // 0x1805c9d38: add rdx, rcx
    rdx = t294;

    // 0x1805c9d3b: mov r9, rdx
    r9 = v8059;

    // 0x1805c9d45: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3552;

    // 0x1805c9d4c: dec rdx
    rdx = t295;

    // 0x1805c9d59: and rdx, rcx
    rdx = t296;

    // 0x1805c9d61: mov rsi, rdx
    rsi = v8091;

    // 0x1805c9d64: setne al
    rax = t297;

    // 0x1805c9d67: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3711;

    // 0x1805c9d6b: add eax, ecx
    rax = t298;

    // 0x1805c9d72: or ecx, edx
    rcx = t299;

    // 0x1805c9d74: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3571;

    // 0x1805c9d7e: sbb eax, ecx
    rax = t300;

    // 0x1805c9d80: add eax, edx
    rax = t301;

    // 0x1805c9d82: shl rax, 0x25
    rax = t302;

    // 0x1805c9d86: or rax, rdi
    rax = t303;

    // 0x1805c9d89: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x1805c9d90: sub rcx, rax
    rcx = t304;

    // 0x1805c9d93: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6553;

    // 0x1805c9d9a: mov rdi, r8
    rdi = v8190;

    // 0x1805c9d9d: mov r13, qword ptr [rbp - 0x18]
    r13 = v7644;

    // 0x1805c9da4: mov r15, qword ptr [rbp - 0x60]
    r15 = v7024;

    // 0x1805c9da8: or rdi, r15
    rdi = t305;

    // 0x1805c9dab: or rdi, r10
    rdi = t306;

    // 0x1805c9db2: mov r12, qword ptr [rbp - 0x38]
    r12 = v7474;

    // 0x1805c9db6: or rdi, r12
    rdi = t307;

    // 0x1805c9dc0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6362;

    // 0x1805c9dc7: or rdi, rsi
    rdi = v8232;

    // 0x1805c9dca: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4077;

    // 0x1805c9dce: or rdi, rdx
    rdi = t308;

    // 0x1805c9dd5: imul rcx, rdi
    rcx = t309;

    // 0x1805c9dd9: add rcx, rax
    rcx = t310;

    // 0x1805c9ddc: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1805c9df4: mov r11, qword ptr [rbp - 0x40]
    r11 = v2910;

    // 0x1805c9e08: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4419;

    // 0x1805c9e12: mov rdi, qword ptr [rbp - 0x188]
    rdi = v2844;

    // 0x1805c9e19: sub rdi, rax
    rdi = t311;

    // 0x1805c9e1c: mov rcx, rdx
    rcx = v8259;

    // 0x1805c9e1f: or rcx, rsi
    rcx = v8355;

    // 0x1805c9e26: imul rcx, rdi
    rcx = t312;

    // 0x1805c9e2a: or r15, r8
    r15 = t313;

    // 0x1805c9e2d: mov rdx, r12
    rdx = v8230;

    // 0x1805c9e30: or rdx, r15
    rdx = t314;

    // 0x1805c9e33: add rax, rcx
    rax = t315;

    // 0x1805c9e36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x1805c9e3a: sub rsi, rax
    rsi = t316;

    // 0x1805c9e3d: imul rsi, rdx
    rsi = t317;

    // 0x1805c9e4e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3018;

    // 0x1805c9e55: sub r8, rax
    r8 = t318;

    // 0x1805c9e58: add r8, rdx
    r8 = t319;

    // 0x1805c9e5b: sub r8, rsi
    r8 = t320;

    // 0x1805c9e68: add rdx, r8
    rdx = t321;

    // 0x1805c9e6b: add rcx, rsi
    rcx = t322;

    // 0x1805c9e6e: sub rdi, rcx
    rdi = t323;

    // 0x1805c9e71: add rsi, rax
    rsi = t324;

    // 0x1805c9e74: imul rdx, r13
    rdx = v8454;

    // 0x1805c9e78: mov rax, rdi
    rax = v8470;

    // 0x1805c9e7b: sub rax, rdx
    rax = t325;

    // 0x1805c9e7e: add rsi, rdx
    rsi = t326;

    // 0x1805c9e81: imul rax, r10
    rax = t327;

    // 0x1805c9e85: add rsi, rax
    rsi = t328;

    // 0x1805c9e96: mov rcx, r11
    rcx = v8317;

    // 0x1805c9eaf: mov r12, r9
    r12 = v8336;

    // 0x1805c9ebf: mov rsi, r14
    rsi = v6901;

    // 0x1805c9ec2: xor rsi, rax
    rsi = v8576;

    // 0x1805c9ec9: mov rcx, rsi
    rcx = v8587;

    // 0x1805c9ed0: mov rdi, rsi
    rdi = v8587;

    // 0x1805c9ee7: xor r14, rsi
    r14 = v8623;

    // 0x1805c9eee: mov rcx, r14
    rcx = v8632;

    // 0x1805c9ef5: mov r11, r14
    r11 = v8632;

    // 0x1805c9f27: mov rcx, r9
    rcx = v8694;

    // 0x1805c9f2a: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3033;

    // 0x1805c9f34: add rcx, rcx
    rcx = v8706;

    // 0x1805c9f3b: mov rdx, r11
    rdx = v8721;

    // 0x1805c9f3e: sub r11, rcx
    r11 = v8721;

    // 0x1805c9f41: mov rcx, r13
    rcx = v8704;

    // 0x1805c9f48: mov rdi, r9
    rdi = v8694;

    // 0x1805c9f51: mov r10, qword ptr [rbp - 0x190]
    r10 = v2990;

    // 0x1805c9f58: sub r10, r12
    r10 = t329;

    // 0x1805c9f5b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8357;

    // 0x1805c9f5f: imul rdi, r10
    rdi = t330;

    // 0x1805c9f66: add r12, rdi
    r12 = t331;

    // 0x1805c9f69: sub r8, r12
    r8 = t332;

    // 0x1805c9f6c: imul r8, r15
    r8 = t333;

    // 0x1805c9f70: mov rsi, r9
    rsi = v8694;

    // 0x1805c9f83: mov rax, r13
    rax = v8704;

    // 0x1805c9f8a: mov r14, r9
    r14 = v8694;

    // 0x1805c9fa0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1805c9fa7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8512;

    // 0x1805c9fc0: mov r11, qword ptr [rbp - 0x40]
    r11 = v2910;

    // 0x1805c9fd4: add r12, r8
    r12 = t334;

    // 0x1805c9fd7: add r8, rdi
    r8 = t335;

    // 0x1805c9fda: sub r10, r8
    r10 = t336;

    // 0x1805c9fdd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7326;

    // 0x1805c9fe4: or rdx, qword ptr [rbp - 0x1b8]
    rdx = v2929;

    // 0x1805c9feb: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7077;

    // 0x1805c9ff2: or rcx, rdx
    rcx = v8952;

    // 0x1805c9ff5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7198;

    // 0x1805c9ffc: or rsi, rcx
    rsi = v8961;

    // 0x1805c9fff: mov rcx, r13
    rcx = v8704;

    // 0x1805ca005: mov r8, qword ptr [rbp - 0x58]
    r8 = v8048;

    // 0x1805ca009: mov rdx, r8
    rdx = v8986;

    // 0x1805ca00c: mov r13, qword ptr [rbp - 0x18]
    r13 = v7644;

    // 0x1805ca010: or rdx, r13
    rdx = t337;

    // 0x1805ca013: or rsi, rdx
    rsi = v8992;

    // 0x1805ca019: imul rcx, rsi
    rcx = t338;

    // 0x1805ca01d: add rcx, r14
    rcx = t339;

    // 0x1805ca027: sub r14, r12
    r14 = t340;

    // 0x1805ca02a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7474;

    // 0x1805ca02e: imul r14, rdi
    r14 = v9037;

    // 0x1805ca032: sub rax, r12
    rax = t341;

    // 0x1805ca035: sub rax, r14
    rax = t342;

    // 0x1805ca038: sub r10, r14
    r10 = t343;

    // 0x1805ca03b: add r14, r12
    r14 = t344;

    // 0x1805ca03e: imul rax, r13
    rax = v9059;

    // 0x1805ca042: sub r10, rax
    r10 = t345;

    // 0x1805ca045: add r14, rax
    r14 = t346;

    // 0x1805ca048: imul r10, r8
    r10 = t347;

    // 0x1805ca04c: add r14, r10
    r14 = t348;

    // 0x1805ca04f: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1805ca05e: mov rax, qword ptr [rbp - 0x178]
    rax = v4442;

    // 0x1805ca065: add rax, qword ptr [rbp - 0x198]
    rax = t349;

    // 0x1805ca06c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8261;

    // 0x1805ca070: imul rax, rsi
    rax = t350;

    // 0x1805ca074: add rax, qword ptr [rbp - 0xf8]
    rax = t351;

    // 0x1805ca083: mov r14, r11
    r14 = v8907;

    // 0x1805ca08f: mov rax, qword ptr [rbp - 0x110]
    rax = v3330;

    // 0x1805ca096: shr rax, cl
    rax = t352;

    // 0x1805ca099: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v3020;

    // 0x1805ca0a0: sub r11, rax
    r11 = t353;

    // 0x1805ca0a3: imul r11, rsi
    r11 = t354;

    // 0x1805ca0a7: add r11, rax
    r11 = t355;

    // 0x1805ca0b4: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4381;

    // 0x1805ca0bb: imul rax, rsi
    rax = t356;

    // 0x1805ca0bf: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3389;

    // 0x1805ca0c6: add rsi, rcx
    rsi = t357;

    // 0x1805ca0c9: add rax, rcx
    rax = t358;

    // 0x1805ca0cc: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6362;

    // 0x1805ca0d7: sub rax, rsi
    rax = v9231;

    // 0x1805ca0da: imul rax, qword ptr [rbp - 0x20]
    rax = t359;

    // 0x1805ca0df: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3408;

    // 0x1805ca0e6: sub rcx, rsi
    rcx = v9257;

    // 0x1805ca0e9: sub rcx, rax
    rcx = t360;

    // 0x1805ca0ec: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t361;

    // 0x1805ca0f4: mov r8, rcx
    r8 = v9275;

    // 0x1805ca0f7: add rsi, qword ptr [rbp - 0x1b0]
    rsi = v3368;

    // 0x1805ca0fe: add rsi, rax
    rsi = t362;

    // 0x1805ca10b: add rcx, rsi
    rcx = t363;

    // 0x1805ca10e: add rcx, r8
    rcx = t364;

    // 0x1805ca11e: mov r8, qword ptr [rbp - 0x70]
    r8 = v5935;

    // 0x1805ca122: sub rax, r8
    rax = t365;

    // 0x1805ca12f: add rsi, rax
    rsi = t366;

    // 0x1805ca132: imul rsi, qword ptr [rbp - 0x28]
    rsi = t367;

    // 0x1805ca137: sub r9, r8
    r9 = t368;

    // 0x1805ca13a: lea rax, [r8 + rsi]
    rax = t369;

    // 0x1805ca13e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3059;

    // 0x1805ca145: sub r8, rax
    r8 = t370;

    // 0x1805ca148: imul r15, r8
    r15 = t371;

    // 0x1805ca14c: sub r9, r15
    r9 = t372;

    // 0x1805ca14f: sub r9, rsi
    r9 = t373;

    // 0x1805ca152: imul r9, rdi
    r9 = v9380;

    // 0x1805ca156: sub r8, r15
    r8 = t374;

    // 0x1805ca159: sub r8, r9
    r8 = t375;

    // 0x1805ca15c: imul r8, rdx
    r8 = t376;

    // 0x1805ca160: add r15, rax
    r15 = t377;

    // 0x1805ca163: add r15, r9
    r15 = t378;

    // 0x1805ca166: add r15, r8
    r15 = t379;

    // 0x1805ca169: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3085;

    // 0x1805ca174: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v3072;

    // 0x1805ca1a0: mov al, byte ptr [rbp - 0xa0]
    rax = t380;

    // 0x1805ca1a6: and al, byte ptr [rbp - 1]
    rax = t381;

    // 0x1805ca1a9: and al, byte ptr [rbp - 0x68]
    rax = t382;

    // 0x1805ca1ac: movzx eax, al
    rax = t383;

    // 0x1805ca1af: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2959;

    // 0x1805ca1b3: and eax, edx
    rax = t384;

    // 0x1805ca1bd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7211;

    // 0x1805ca1cc: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6553;

    // 0x1805ca1d3: or eax, edi
    rax = t385;

    // 0x1805ca1d5: or edx, eax
    rdx = t386;

    // 0x1805ca1d7: mov rsi, rdx
    rsi = v9553;

    // 0x1805ca1da: mov rax, rdx
    rax = v9553;

    // 0x1805ca1e1: mul r8
    rax = t387;
    rdx = t388;

    // 0x1805ca1e4: or rdx, rsi
    rdx = v9569;

    // 0x1805ca1e7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5305;

    // 0x1805ca1f0: mov r10, qword ptr [rbp - 0x158]
    r10 = v5408;

    // 0x1805ca1f7: sub r10, rax
    r10 = t389;

    // 0x1805ca1fa: mov r11, qword ptr [rbp - 0x160]
    r11 = v5429;

    // 0x1805ca201: sbb r11, rdx
    r11 = t390;

    // 0x1805ca204: imul r11, rsi
    r11 = v9603;

    // 0x1805ca208: imul r10, rsi
    r10 = v9593;

    // 0x1805ca20c: mov esi, dword ptr [rbp - 0xcc]
    rsi = t391;

    // 0x1805ca212: and sil, byte ptr [rbp - 0x88]
    rsi = t392;

    // 0x1805ca219: and sil, bl
    rsi = t393;

    // 0x1805ca21c: movzx esi, sil
    rsi = t394;

    // 0x1805ca220: mov rbx, qword ptr [rbp - 0x138]
    rbx = v7685;

    // 0x1805ca227: and ebx, esi
    rbx = t395;

    // 0x1805ca229: sub r8, rax
    r8 = t396;

    // 0x1805ca22c: mov rsi, r9
    rsi = v9468;

    // 0x1805ca22f: sbb rsi, rdx
    rsi = t397;

    // 0x1805ca232: sub r8, r10
    r8 = t398;

    // 0x1805ca235: sbb rsi, r11
    rsi = t399;

    // 0x1805ca238: imul rsi, rbx
    rsi = t400;

    // 0x1805ca23c: imul r8, rbx
    r8 = t401;

    // 0x1805ca240: mov r9, qword ptr [rbp - 0x108]
    r9 = v4532;

    // 0x1805ca247: add r9, rax
    r9 = t402;

    // 0x1805ca24a: adc rdx, qword ptr [rbp - 0x78]
    rdx = t403;

    // 0x1805ca256: add r9, r10
    r9 = t404;

    // 0x1805ca259: adc rdx, r11
    rdx = t405;

    // 0x1805ca25c: mov rax, qword ptr [rbp - 0xc0]
    rax = v9018;

    // 0x1805ca26b: add r9, r8
    r9 = t406;

    // 0x1805ca26e: adc rdx, rsi
    rdx = t407;

    // 0x1805ca289: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3098;

    // 0x1805ca290: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5602;

    // 0x1805ca297: sub rax, rcx
    rax = t408;

    // 0x1805ca29a: imul rax, qword ptr [rbp - 0x30]
    rax = t409;

    // 0x1805ca29f: add rax, rcx
    rax = t410;

    // 0x1805ca2bb: add rax, qword ptr [rbp - 0x150]
    rax = t411;

    // 0x1805ca2f0: add rdx, rcx
    rdx = v9875;

    // 0x1805ca2f3: imul rdx, qword ptr [rbp - 0x20]
    rdx = t412;

    // 0x1805ca2f8: sub rcx, rdx
    rcx = t413;

    // 0x1805ca305: add rsi, rcx
    rsi = t414;

    // 0x1805ca308: imul rsi, rdi
    rsi = v9899;

    // 0x1805ca30c: sub rcx, rsi
    rcx = t415;

    // 0x1805ca319: add rdi, rcx
    rdi = t416;

    // 0x1805ca31c: imul rdi, qword ptr [rbp - 0x60]
    rdi = t417;

    // 0x1805ca321: sub rcx, rdi
    rcx = t418;

    // 0x1805ca32e: lea r9, [rcx + r8]
    r9 = t419;

    // 0x1805ca332: imul r9, qword ptr [rbp - 0x38]
    r9 = v9943;

    // 0x1805ca337: sub rcx, r9
    rcx = t420;

    // 0x1805ca344: add r10, rcx
    r10 = t421;

    // 0x1805ca347: imul r10, qword ptr [rbp - 0x18]
    r10 = v9959;

    // 0x1805ca34c: sub rcx, r10
    rcx = t422;

    // 0x1805ca34f: add rcx, r8
    rcx = t423;

    // 0x1805ca352: imul rcx, qword ptr [rbp - 0x58]
    rcx = t424;

    // 0x1805ca357: add rax, qword ptr [rbp - 0xc8]
    rax = v2831;

    // 0x1805ca35e: add rax, rdx
    rax = t425;

    // 0x1805ca361: add rax, rsi
    rax = t426;

    // 0x1805ca364: add rax, rdi
    rax = t427;

    // 0x1805ca367: add rax, r9
    rax = t428;

    // 0x1805ca36a: add rax, r10
    rax = t429;

    // 0x1805ca36d: add rax, rcx
    rax = t430;

    // 0x1805ca370: add rax, qword ptr [rbp - 0x90]
    rax = t431;

    // 0x1805ca381: add rcx, rax
    rcx = t432;

    // 0x1805ca38b: pop rbp
    rbp = v2057;

    // 0x1803e0d02: mov rsp, r12
    rsp = v9115;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8283;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8878;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9107;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9144;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9205;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9307;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9737;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v9428;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t433;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9815;

    // 0x18001bfd3: mov rsi, rcx
    rsi = v10105;

    // 0x18001bfea: mov r8, rdx
    r8 = v10107;

    // 0x18001bfed: imul r8, rax
    r8 = t434;

    // 0x18001bff1: mov r15, r8
    r15 = v10270;

    // 0x18001bff4: shr r15, 0x20
    r15 = t435;

    // 0x18001bff8: mov rcx, r8
    rcx = v10270;

    // 0x18001bffb: shr rcx, 0x3c
    rcx = t436;

    // 0x18001bfff: shr r15, cl
    r15 = t437;

    // 0x18001c002: xor r15, r8
    r15 = t438;

    // 0x18001c005: imul r15, rax
    r15 = t439;

    // 0x18001c009: xor r15, rdx
    r15 = t440;

    // 0x18001c027: imul rax, r15
    rax = t441;

    // 0x18001c035: xor rdi, rdx
    rdi = t442;

    // 0x18001c038: xor rdi, rax
    rdi = t443;

    // 0x18001c045: imul rax, r15
    rax = t444;

    // 0x18001c053: xor rbx, rax
    rbx = t445;

    // 0x18001c093: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18001c09a: shr r9, 9
    r9 = 0x0;

    // 0x18001c09e: imul r15, r14
    r15 = t446;

    // 0x18001c0a9: sub rax, r15
    rax = t447;

    // 0x18001c0ac: mov rcx, rdi
    rcx = v10349;

    // 0x18001c0af: mov rdx, rbx
    rdx = v10364;

    // 0x18001c0b6: pop rbx
    rbx = v10125;

    // 0x18001c0b7: pop rdi
    rdi = v10091;

    // 0x18001c0b8: pop rsi
    rsi = v10133;

    // 0x18001c0b9: pop r12
    r12 = v10127;

    // 0x18001c0bb: pop r13
    r13 = v10137;

    // 0x18001c0bd: pop r14
    r14 = v10117;

    // 0x18001c0bf: pop r15
    r15 = v10113;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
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
    *(uint8_t*)0x7fff001fee7f = t455;
    *(uint8_t*)0x7fff001fee7e = t456;
    *(uint8_t*)0x7fff001fee7d = t457;
    *(uint8_t*)0x7fff001fee7c = t458;
    *(uint8_t*)0x7fff001fee7b = t459;
    *(uint8_t*)0x7fff001fee7a = t460;
    *(uint8_t*)0x7fff001fee79 = t461;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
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
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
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
    *(uint8_t*)0x7fff001feee7 = t483;
    *(uint8_t*)0x7fff001feee6 = t484;
    *(uint8_t*)0x7fff001feee5 = t485;
    *(uint8_t*)0x7fff001feee4 = t486;
    *(uint8_t*)0x7fff001feee3 = t487;
    *(uint8_t*)0x7fff001feee2 = t488;
    *(uint8_t*)0x7fff001feee1 = t489;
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
    *(uint8_t*)0x7fff001feeff = t490;
    *(uint8_t*)0x7fff001feefe = t491;
    *(uint8_t*)0x7fff001feefd = t492;
    *(uint8_t*)0x7fff001feefc = t493;
    *(uint8_t*)0x7fff001feefb = t494;
    *(uint8_t*)0x7fff001feefa = t495;
    *(uint8_t*)0x7fff001feef9 = t496;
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
    *(uint8_t*)0x7fff001fef0f = t497;
    *(uint8_t*)0x7fff001fef0e = t498;
    *(uint8_t*)0x7fff001fef0d = t499;
    *(uint8_t*)0x7fff001fef0c = t500;
    *(uint8_t*)0x7fff001fef0b = t501;
    *(uint8_t*)0x7fff001fef0a = t502;
    *(uint8_t*)0x7fff001fef09 = t503;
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
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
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
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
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
    *(uint8_t*)0x7fff001fef7f = t518;
    *(uint8_t*)0x7fff001fef7e = t519;
    *(uint8_t*)0x7fff001fef7d = t520;
    *(uint8_t*)0x7fff001fef7c = t521;
    *(uint8_t*)0x7fff001fef7b = t522;
    *(uint8_t*)0x7fff001fef7a = t523;
    *(uint8_t*)0x7fff001fef79 = t524;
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
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbe = t526;
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbc = t528;
    *(uint8_t*)0x7fff001fefbb = t529;
    *(uint8_t*)0x7fff001fefba = t530;
    *(uint8_t*)0x7fff001fefb9 = t531;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803922c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808e1c04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808e1c15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805c8c33: push rbp
    *(uint8_t*)0x7fff001fee37 = t525;
    *(uint8_t*)0x7fff001fee36 = t526;
    *(uint8_t*)0x7fff001fee35 = t527;
    *(uint8_t*)0x7fff001fee34 = t528;
    *(uint8_t*)0x7fff001fee33 = t529;
    *(uint8_t*)0x7fff001fee32 = t530;
    *(uint8_t*)0x7fff001fee31 = t531;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805c8c42: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x37;
    *(uint8_t*)0x7fff001fed1e = 0x64;
    *(uint8_t*)0x7fff001fed1d = 0xbf;
    *(uint8_t*)0x7fff001fed1c = 0xbe;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0xe8;
    *(uint8_t*)0x7fff001fed19 = 0x8f;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1805c8c4e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t532;
    *(uint8_t*)0x7fff001fede6 = t533;
    *(uint8_t*)0x7fff001fede5 = t534;
    *(uint8_t*)0x7fff001fede4 = t535;
    *(uint8_t*)0x7fff001fede3 = t536;
    *(uint8_t*)0x7fff001fede2 = t537;
    *(uint8_t*)0x7fff001fede1 = t538;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1805c8c57: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1805c8c63: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1805c8c6f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t546;
    *(uint8_t*)0x7fff001fecae = t547;
    *(uint8_t*)0x7fff001fecad = t548;
    *(uint8_t*)0x7fff001fecac = t549;
    *(uint8_t*)0x7fff001fecab = t550;
    *(uint8_t*)0x7fff001fecaa = t551;
    *(uint8_t*)0x7fff001feca9 = t552;
    *(uint64_t*)0x7fff001feca8 = v2844;

    // 0x1805c8c93: cmp rdx, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x1805c8c96: adc eax, 0
    *(bytes<0>*)<sym> = t554;

    // 0x1805c8cb4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xda2cb8545cef98c3;

    // 0x1805c8cba: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2929;

    // 0x1805c8ccd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xda2cb8545cef98c4;

    // 0x1805c8ce7: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2959;

    // 0x1805c8cf3: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t555;
    *(uint8_t*)0x7fff001feca6 = t556;
    *(uint8_t*)0x7fff001feca5 = t557;
    *(uint8_t*)0x7fff001feca4 = t558;
    *(uint8_t*)0x7fff001feca3 = t559;
    *(uint8_t*)0x7fff001feca2 = t560;
    *(uint8_t*)0x7fff001feca1 = t561;
    *(uint64_t*)0x7fff001feca0 = v2990;

    // 0x1805c8d02: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t562;
    *(uint8_t*)0x7fff001fee0e = t563;
    *(uint8_t*)0x7fff001fee0d = t564;
    *(uint8_t*)0x7fff001fee0c = t565;
    *(uint8_t*)0x7fff001fee0b = t566;
    *(uint8_t*)0x7fff001fee0a = t567;
    *(uint8_t*)0x7fff001fee09 = t568;
    *(uint64_t*)0x7fff001fee08 = v3003;

    // 0x1805c8d1e: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t569;
    *(uint8_t*)0x7fff001fec76 = t570;
    *(uint8_t*)0x7fff001fec75 = t571;
    *(uint8_t*)0x7fff001fec74 = t572;
    *(uint8_t*)0x7fff001fec73 = t573;
    *(uint8_t*)0x7fff001fec72 = t574;
    *(uint8_t*)0x7fff001fec71 = t575;
    *(uint64_t*)0x7fff001fec70 = v3020;

    // 0x1805c8d2d: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3033;

    // 0x1805c8d3c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v3046;

    // 0x1805c8d48: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3059;

    // 0x1805c8d57: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3072;

    // 0x1805c8d66: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3085;

    // 0x1805c8d75: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3098;

    // 0x1805c8da6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3126;

    // 0x1805c8dce: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fec30 = v3115;

    // 0x1805c8dfc: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3018;

    // 0x1805c8e20: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3273;

    // 0x1805c8e32: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3115;

    // 0x1805c8e40: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t583;
    *(uint8_t*)0x7fff001fed26 = t584;
    *(uint8_t*)0x7fff001fed25 = t585;
    *(uint8_t*)0x7fff001fed24 = t586;
    *(uint8_t*)0x7fff001fed23 = t587;
    *(uint8_t*)0x7fff001fed22 = t588;
    *(uint8_t*)0x7fff001fed21 = t589;
    *(uint64_t*)0x7fff001fed20 = v3330;

    // 0x1805c8e51: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xf5;
    *(uint8_t*)0x7fff001fedf6 = 0x8d;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0xb8;
    *(uint8_t*)0x7fff001fedf2 = 0x10;
    *(uint8_t*)0x7fff001fedf1 = 0xe8;
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x1805c8e5b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x57;
    *(uint8_t*)0x7fff001fec86 = 0xaf;
    *(uint8_t*)0x7fff001fec85 = 0x7;
    *(uint8_t*)0x7fff001fec84 = 0xcb;
    *(uint8_t*)0x7fff001fec83 = 0x8;
    *(uint8_t*)0x7fff001fec82 = 0x27;
    *(uint8_t*)0x7fff001fec81 = 0x5f;
    *(uint64_t*)0x7fff001fec80 = v3368;

    // 0x1805c8e6f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x61;
    *(uint8_t*)0x7fff001fec96 = 0x3f;
    *(uint8_t*)0x7fff001fec95 = 0x82;
    *(uint8_t*)0x7fff001fec94 = 0x37;
    *(uint8_t*)0x7fff001fec93 = 0x3f;
    *(uint8_t*)0x7fff001fec92 = 0x83;
    *(uint8_t*)0x7fff001fec91 = 0x39;
    *(uint64_t*)0x7fff001fec90 = v3389;

    // 0x1805c8e79: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t590;
    *(uint8_t*)0x7fff001fec8e = t591;
    *(uint8_t*)0x7fff001fec8d = t592;
    *(uint8_t*)0x7fff001fec8c = t593;
    *(uint8_t*)0x7fff001fec8b = t594;
    *(uint8_t*)0x7fff001fec8a = t595;
    *(uint8_t*)0x7fff001fec89 = t596;
    *(uint64_t*)0x7fff001fec88 = v3408;

    // 0x1805c8e8d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3429;

    // 0x1805c8ea2: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3449;

    // 0x1805c8ead: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1805c8edb: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t597;
    *(uint8_t*)0x7fff001fec9e = t598;
    *(uint8_t*)0x7fff001fec9d = t599;
    *(uint8_t*)0x7fff001fec9c = t600;
    *(uint8_t*)0x7fff001fec9b = t601;
    *(uint8_t*)0x7fff001fec9a = t602;
    *(uint8_t*)0x7fff001fec99 = t603;
    *(uint64_t*)0x7fff001fec98 = v3016;

    // 0x1805c8ef2: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t604;
    *(uint8_t*)0x7fff001fecc6 = t605;
    *(uint8_t*)0x7fff001fecc5 = t606;
    *(uint8_t*)0x7fff001fecc4 = t607;
    *(uint8_t*)0x7fff001fecc3 = t608;
    *(uint8_t*)0x7fff001fecc2 = t609;
    *(uint8_t*)0x7fff001fecc1 = t610;
    *(uint64_t*)0x7fff001fecc0 = v3552;

    // 0x1805c8f0e: cmp rcx, r9
    *(bytes<0>*)<sym> = t611;

    // 0x1805c8f22: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001fec30 = v3620;

    // 0x1805c8f26: add r11d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1805c8f2f: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t613;
    *(uint8_t*)0x7fff001fecce = t614;
    *(uint8_t*)0x7fff001feccd = t615;
    *(uint8_t*)0x7fff001feccc = t616;
    *(uint8_t*)0x7fff001feccb = t617;
    *(uint8_t*)0x7fff001fecca = t618;
    *(uint8_t*)0x7fff001fecc9 = t619;
    *(uint64_t*)0x7fff001fecc8 = v3571;

    // 0x1805c8f36: cmp r8, r15
    *(bytes<0>*)<sym> = t620;

    // 0x1805c8f39: adc r11d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x1805c8f4c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c8f53: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v3711;

    // 0x1805c8fc5: cmp rax, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x1805c8fcc: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = t630;

    // 0x1805c8ffe: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t631;
    *(uint8_t*)0x7fff001fedfe = t632;
    *(uint8_t*)0x7fff001fedfd = t633;
    *(uint8_t*)0x7fff001fedfc = t634;
    *(uint8_t*)0x7fff001fedfb = t635;
    *(uint8_t*)0x7fff001fedfa = t636;
    *(uint8_t*)0x7fff001fedf9 = t637;
    *(uint64_t*)0x7fff001fedf8 = v3842;

    // 0x1805c900e: cmp r8, rax
    *(bytes<0>*)<sym> = t638;

    // 0x1805c9014: mov ebx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1805c9016: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = t639;

    // 0x1805c9047: and ecx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x1805c9059: cmp r8, rax
    *(bytes<0>*)<sym> = t641;

    // 0x1805c906e: and ecx, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1805c9078: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v4077;

    // 0x1805c90b7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t650;
    *(uint8_t*)0x7fff001fedce = t651;
    *(uint8_t*)0x7fff001fedcd = t652;
    *(uint8_t*)0x7fff001fedcc = t653;
    *(uint8_t*)0x7fff001fedcb = t654;
    *(uint8_t*)0x7fff001fedca = t655;
    *(uint8_t*)0x7fff001fedc9 = t656;
    *(uint64_t*)0x7fff001fedc8 = v3737;

    // 0x1805c913b: add ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1805c9168: cmp rdi, r11
    *(bytes<0>*)<sym> = t658;

    // 0x1805c916f: lea edi, [rcx + r10]
    *(bytes<0>*)<sym> = t659;

    // 0x1805c917a: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t660;
    *(uint8_t*)0x7fff001fecb6 = t661;
    *(uint8_t*)0x7fff001fecb5 = t662;
    *(uint8_t*)0x7fff001fecb4 = t663;
    *(uint8_t*)0x7fff001fecb3 = t664;
    *(uint8_t*)0x7fff001fecb2 = t665;
    *(uint8_t*)0x7fff001fecb1 = t666;
    *(uint64_t*)0x7fff001fecb0 = v4381;

    // 0x1805c919e: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x5a;
    *(uint8_t*)0x7fff001fed3e = 0xc0;
    *(uint8_t*)0x7fff001fed3d = 0x7c;
    *(uint8_t*)0x7fff001fed3c = 0x3d;
    *(uint8_t*)0x7fff001fed3b = 0x38;
    *(uint8_t*)0x7fff001fed3a = 0x82;
    *(uint8_t*)0x7fff001fed39 = 0xbe;
    *(uint64_t*)0x7fff001fed38 = v4419;

    // 0x1805c91b0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xa5;
    *(uint8_t*)0x7fff001fecbe = 0x3f;
    *(uint8_t*)0x7fff001fecbd = 0x83;
    *(uint8_t*)0x7fff001fecbc = 0xc2;
    *(uint8_t*)0x7fff001fecbb = 0xc7;
    *(uint8_t*)0x7fff001fecba = 0x7d;
    *(uint8_t*)0x7fff001fecb9 = 0x41;
    *(uint64_t*)0x7fff001fecb8 = v4442;

    // 0x1805c91dc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x4;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0x78;
    *(uint8_t*)0x7fff001fedb4 = 0x2a;
    *(uint8_t*)0x7fff001fedb3 = 0xfb;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0xdc;
    *(uint64_t*)0x7fff001fedb0 = v4505;

    // 0x1805c91f0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x19;
    *(uint8_t*)0x7fff001fed2e = 0x40;
    *(uint8_t*)0x7fff001fed2d = 0x2;
    *(uint8_t*)0x7fff001fed2c = 0x46;
    *(uint8_t*)0x7fff001fed2b = 0x46;
    *(uint8_t*)0x7fff001fed2a = 0xad;
    *(uint8_t*)0x7fff001fed29 = 0xb2;
    *(uint64_t*)0x7fff001fed28 = v4532;

    // 0x1805c91fb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v4551;

    // 0x1805c920f: mov ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t639;

    // 0x1805c9219: movzx r13d, r13b
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x1805c921d: and r13d, r9d
    *(bytes<0>*)<sym> = t669;

    // 0x1805c922e: movq xmm0, r12
    *(bytes<0>*)<sym> = t670;

    // 0x1805c9233: movq xmm1, r11
    *(bytes<0>*)<sym> = t671;

    // 0x1805c9238: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t672;

    // 0x1805c923c: movdqu xmmword ptr [r14 + rax], xmm1
    *(uint8_t*)0x7fff001fec3f = t673;
    *(uint8_t*)0x7fff001fec3e = t674;
    *(uint8_t*)0x7fff001fec3d = t675;
    *(uint8_t*)0x7fff001fec3c = t676;
    *(uint8_t*)0x7fff001fec3b = t677;
    *(uint8_t*)0x7fff001fec3a = t678;
    *(uint8_t*)0x7fff001fec39 = t679;
    *(uint8_t*)0x7fff001fec38 = t680;
    *(uint8_t*)0x7fff001fec37 = t681;
    *(uint8_t*)0x7fff001fec36 = t682;
    *(uint8_t*)0x7fff001fec35 = t683;
    *(uint8_t*)0x7fff001fec34 = t684;
    *(uint8_t*)0x7fff001fec33 = t685;
    *(uint8_t*)0x7fff001fec32 = t686;
    *(uint8_t*)0x7fff001fec31 = t687;
    *(uint128_t*)0x7fff001fec30 = v4644;

    // 0x1805c9268: cmp rax, 0x10
    *(bytes<0>*)<sym> = t688;

    // 0x1805c926c: adc ecx, r10d
    *(bytes<0>*)<sym> = t689;

    // 0x1805c92ae: and r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t690;

    // 0x1805c92b2: and r9d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x1805c92cf: imul r9d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1805c92d3: add eax, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x1805c92d6: add eax, 0xeed78a3f
    *(bytes<0>*)<sym> = t694;

    // 0x1805c92e5: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001fec33 = t695;
    *(uint8_t*)0x7fff001fec32 = t696;
    *(uint8_t*)0x7fff001fec31 = t697;
    *(uint32_t*)0x7fff001fec30 = v4876;

    // 0x1805c9407: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t698;
    *(uint8_t*)0x7fff001fedd6 = t699;
    *(uint8_t*)0x7fff001fedd5 = t700;
    *(uint8_t*)0x7fff001fedd4 = t701;
    *(uint8_t*)0x7fff001fedd3 = t702;
    *(uint8_t*)0x7fff001fedd2 = t703;
    *(uint8_t*)0x7fff001fedd1 = t704;
    *(uint64_t*)0x7fff001fedd0 = v5230;

    // 0x1805c9444: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x291fdf9db82cc478;

    // 0x1805c949f: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xe6;
    *(uint8_t*)0x7fff001fecde = 0xbf;
    *(uint8_t*)0x7fff001fecdd = 0xfd;
    *(uint8_t*)0x7fff001fecdc = 0xb9;
    *(uint8_t*)0x7fff001fecdb = 0xb9;
    *(uint8_t*)0x7fff001fecda = 0x52;
    *(uint8_t*)0x7fff001fecd9 = 0x4d;
    *(uint64_t*)0x7fff001fecd8 = v5408;

    // 0x1805c94b3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5429;

    // 0x1805c94c0: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5305;

    // 0x1805c94d5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5481;

    // 0x1805c9515: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t705;
    *(uint8_t*)0x7fff001fed9e = t706;
    *(uint8_t*)0x7fff001fed9d = t707;
    *(uint8_t*)0x7fff001fed9c = t708;
    *(uint8_t*)0x7fff001fed9b = t709;
    *(uint8_t*)0x7fff001fed9a = t710;
    *(uint8_t*)0x7fff001fed99 = t711;
    *(uint64_t*)0x7fff001fed98 = v5563;

    // 0x1805c9530: and edi, eax
    *(bytes<0>*)<sym> = t712;

    // 0x1805c9532: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t713;
    *(uint8_t*)0x7fff001fed36 = t714;
    *(uint8_t*)0x7fff001fed35 = t715;
    *(uint8_t*)0x7fff001fed34 = t716;
    *(uint8_t*)0x7fff001fed33 = t717;
    *(uint8_t*)0x7fff001fed32 = t718;
    *(uint8_t*)0x7fff001fed31 = t719;
    *(uint64_t*)0x7fff001fed30 = v5602;

    // 0x1805c956e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t720;
    *(uint8_t*)0x7fff001fee1e = t721;
    *(uint8_t*)0x7fff001fee1d = t722;
    *(uint8_t*)0x7fff001fee1c = t723;
    *(uint8_t*)0x7fff001fee1b = t724;
    *(uint8_t*)0x7fff001fee1a = t725;
    *(uint8_t*)0x7fff001fee19 = t726;
    *(uint64_t*)0x7fff001fee18 = v5681;

    // 0x1805c95d4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t727;
    *(uint8_t*)0x7fff001feda6 = t728;
    *(uint8_t*)0x7fff001feda5 = t729;
    *(uint8_t*)0x7fff001feda4 = t730;
    *(uint8_t*)0x7fff001feda3 = t731;
    *(uint8_t*)0x7fff001feda2 = t732;
    *(uint8_t*)0x7fff001feda1 = t733;
    *(uint64_t*)0x7fff001feda0 = v5824;

    // 0x1805c9619: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5893;

    // 0x1805c9636: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t734;
    *(uint8_t*)0x7fff001fedc6 = t735;
    *(uint8_t*)0x7fff001fedc5 = t736;
    *(uint8_t*)0x7fff001fedc4 = t737;
    *(uint8_t*)0x7fff001fedc3 = t738;
    *(uint8_t*)0x7fff001fedc2 = t739;
    *(uint8_t*)0x7fff001fedc1 = t740;
    *(uint64_t*)0x7fff001fedc0 = v5935;

    // 0x1805c9777: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa25ec9447125fe6;

    // 0x1805c97a1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6362;

    // 0x1805c97b3: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t741;
    *(uint8_t*)0x7fff001fece6 = t742;
    *(uint8_t*)0x7fff001fece5 = t743;
    *(uint8_t*)0x7fff001fece4 = t744;
    *(uint8_t*)0x7fff001fece3 = t745;
    *(uint8_t*)0x7fff001fece2 = t746;
    *(uint8_t*)0x7fff001fece1 = t747;
    *(uint64_t*)0x7fff001fece0 = v6391;

    // 0x1805c983f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6553;

    // 0x1805c9857: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t748;
    *(uint8_t*)0x7fff001fee06 = t749;
    *(uint8_t*)0x7fff001fee05 = t750;
    *(uint8_t*)0x7fff001fee04 = t751;
    *(uint8_t*)0x7fff001fee03 = t752;
    *(uint8_t*)0x7fff001fee02 = t753;
    *(uint8_t*)0x7fff001fee01 = t754;
    *(uint64_t*)0x7fff001fee00 = v6581;

    // 0x1805c9868: cmp r11, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x1805c98a2: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint8_t*)0x7fff001fec38 = 0xff;
    *(uint128_t*)0x7fff001fec30 = 0xffffffffffffffff1940024646adb29e;

    // 0x1805c98bb: cmp r11, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x1805c9909: movdqu xmmword ptr [rcx + r14], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1805c9923: cmp r9, rcx
    *(bytes<0>*)<sym> = t757;

    // 0x1805c9929: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t758;
    *(uint8_t*)0x7fff001fee2f = t758;

    // 0x1805c99d8: movzx ecx, r10b
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x1805c99dc: and ecx, r12d
    *(bytes<0>*)<sym> = t761;

    // 0x1805c99df: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t762;
    *(uint8_t*)0x7fff001fedd6 = t763;
    *(uint8_t*)0x7fff001fedd5 = t764;
    *(uint8_t*)0x7fff001fedd4 = t765;
    *(uint8_t*)0x7fff001fedd3 = t766;
    *(uint8_t*)0x7fff001fedd2 = t767;
    *(uint8_t*)0x7fff001fedd1 = t768;
    *(uint64_t*)0x7fff001fedd0 = v7024;

    // 0x1805c99f8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c99ff: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7077;

    // 0x1805c9a09: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x1805c9a4c: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fec37 = t769;
    *(uint8_t*)0x7fff001fec36 = t770;
    *(uint8_t*)0x7fff001fec35 = t771;
    *(uint8_t*)0x7fff001fec34 = t772;
    *(uint8_t*)0x7fff001fec33 = t717;
    *(uint8_t*)0x7fff001fec32 = t718;
    *(uint8_t*)0x7fff001fec31 = t719;
    *(uint64_t*)0x7fff001fec30 = v7141;

    // 0x1805c9a68: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c9a6f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7198;

    // 0x1805c9a7d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7211;

    // 0x1805c9acc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c9ad3: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7326;

    // 0x1805c9ae0: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x1805c9b1d: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fec37 = t773;
    *(uint8_t*)0x7fff001fec36 = t774;
    *(uint8_t*)0x7fff001fec35 = t775;
    *(uint8_t*)0x7fff001fec34 = t776;
    *(uint8_t*)0x7fff001fec33 = t777;
    *(uint8_t*)0x7fff001fec32 = t778;
    *(uint8_t*)0x7fff001fec31 = t779;
    *(uint64_t*)0x7fff001fec30 = v7392;

    // 0x1805c9b35: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t780;
    *(uint8_t*)0x7fff001fed16 = t781;
    *(uint8_t*)0x7fff001fed15 = t782;
    *(uint8_t*)0x7fff001fed14 = t783;
    *(uint8_t*)0x7fff001fed13 = t784;
    *(uint8_t*)0x7fff001fed12 = t785;
    *(uint8_t*)0x7fff001fed11 = t786;
    *(uint64_t*)0x7fff001fed10 = v7042;

    // 0x1805c9b53: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7474;

    // 0x1805c9b5f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t787;
    *(uint8_t*)0x7fff001fed0e = t788;
    *(uint8_t*)0x7fff001fed0d = t789;
    *(uint8_t*)0x7fff001fed0c = t790;
    *(uint8_t*)0x7fff001fed0b = t791;
    *(uint8_t*)0x7fff001fed0a = t792;
    *(uint8_t*)0x7fff001fed09 = t793;
    *(uint64_t*)0x7fff001fed08 = v7496;

    // 0x1805c9be4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7644;

    // 0x1805c9bfc: cmp rax, rcx
    *(bytes<0>*)<sym> = t794;

    // 0x1805c9c03: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7685;

    // 0x1805c9c47: mov qword ptr [rcx + rdx], r13
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v7742;

    // 0x1805c9c5f: cmp r11, rax
    *(bytes<0>*)<sym> = t795;

    // 0x1805c9c97: mov eax, r8d
    *(bytes<0>*)<sym> = t796;

    // 0x1805c9cae: cmp r11, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x1805c9cb4: mov edi, edx
    *(bytes<0>*)<sym> = t798;

    // 0x1805c9cb6: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t799;
    *(uint32_t*)0x7fff001fed64 = t798;

    // 0x1805c9d2d: movzx r10d, al
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x1805c9d31: and r10d, edi
    *(bytes<0>*)<sym> = t802;

    // 0x1805c9d3e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t803;
    *(uint8_t*)0x7fff001feda6 = t804;
    *(uint8_t*)0x7fff001feda5 = t805;
    *(uint8_t*)0x7fff001feda4 = t806;
    *(uint8_t*)0x7fff001feda3 = t807;
    *(uint8_t*)0x7fff001feda2 = t808;
    *(uint8_t*)0x7fff001feda1 = t809;
    *(uint64_t*)0x7fff001feda0 = v8059;

    // 0x1805c9d5e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x1805c9d6b: add eax, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x1805c9d72: or ecx, edx
    *(bytes<0>*)<sym> = t812;

    // 0x1805c9d7b: cmp rsi, rdi
    *(bytes<0>*)<sym> = t813;

    // 0x1805c9d7e: sbb eax, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x1805c9d80: add eax, edx
    *(bytes<0>*)<sym> = t815;

    // 0x1805c9dae: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t816;
    *(uint8_t*)0x7fff001fedde = t817;
    *(uint8_t*)0x7fff001feddd = t818;
    *(uint8_t*)0x7fff001feddc = t819;
    *(uint8_t*)0x7fff001feddb = t820;
    *(uint8_t*)0x7fff001fedda = t821;
    *(uint8_t*)0x7fff001fedd9 = t822;
    *(uint64_t*)0x7fff001fedd8 = v8048;

    // 0x1805c9db9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t823;
    *(uint8_t*)0x7fff001fed8e = t824;
    *(uint8_t*)0x7fff001fed8d = t825;
    *(uint8_t*)0x7fff001fed8c = t826;
    *(uint8_t*)0x7fff001fed8b = t827;
    *(uint8_t*)0x7fff001fed8a = t828;
    *(uint8_t*)0x7fff001fed89 = t829;
    *(uint64_t*)0x7fff001fed88 = v8232;

    // 0x1805c9dd1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t830;
    *(uint8_t*)0x7fff001fee06 = t831;
    *(uint8_t*)0x7fff001fee05 = t832;
    *(uint8_t*)0x7fff001fee04 = t833;
    *(uint8_t*)0x7fff001fee03 = t834;
    *(uint8_t*)0x7fff001fee02 = t835;
    *(uint8_t*)0x7fff001fee01 = t836;
    *(uint64_t*)0x7fff001fee00 = v8261;

    // 0x1805c9de3: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v8067;

    // 0x1805c9de6: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t844;
    *(uint8_t*)0x7fff001fee7e = t845;
    *(uint8_t*)0x7fff001fee7d = t846;
    *(uint8_t*)0x7fff001fee7c = t847;
    *(uint8_t*)0x7fff001fee7b = t848;
    *(uint8_t*)0x7fff001fee7a = t849;
    *(uint8_t*)0x7fff001fee79 = t850;
    *(uint64_t*)0x7fff001fee78 = v8283;

    // 0x1805c9e22: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t851;
    *(uint8_t*)0x7fff001fee0e = t852;
    *(uint8_t*)0x7fff001fee0d = t853;
    *(uint8_t*)0x7fff001fee0c = t854;
    *(uint8_t*)0x7fff001fee0b = t647;
    *(uint8_t*)0x7fff001fee0a = t648;
    *(uint8_t*)0x7fff001fee09 = t649;
    *(uint64_t*)0x7fff001fee08 = v8357;

    // 0x1805c9e88: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t855;
    *(uint8_t*)0x7fff001fede6 = t856;
    *(uint8_t*)0x7fff001fede5 = t857;
    *(uint8_t*)0x7fff001fede4 = t858;
    *(uint8_t*)0x7fff001fede3 = t859;
    *(uint8_t*)0x7fff001fede2 = t860;
    *(uint8_t*)0x7fff001fede1 = t861;
    *(uint64_t*)0x7fff001fede0 = v8512;

    // 0x1805c9f91: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x400;

    // 0x1805c9f9a: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c9fab: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t862;
    *(uint8_t*)0x7fff001feebe = t863;
    *(uint8_t*)0x7fff001feebd = t864;
    *(uint8_t*)0x7fff001feebc = t865;
    *(uint8_t*)0x7fff001feebb = t866;
    *(uint8_t*)0x7fff001feeba = t867;
    *(uint8_t*)0x7fff001feeb9 = t868;
    *(uint64_t*)0x7fff001feeb8 = v8878;

    // 0x1805ca020: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t869;
    *(uint8_t*)0x7fff001fed76 = t870;
    *(uint8_t*)0x7fff001fed75 = t871;
    *(uint8_t*)0x7fff001fed74 = t872;
    *(uint8_t*)0x7fff001fed73 = t873;
    *(uint8_t*)0x7fff001fed72 = t874;
    *(uint8_t*)0x7fff001fed71 = t875;
    *(uint64_t*)0x7fff001fed70 = v9018;

    // 0x1805ca056: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t876;
    *(uint8_t*)0x7fff001feec6 = t877;
    *(uint8_t*)0x7fff001feec5 = t878;
    *(uint8_t*)0x7fff001feec4 = t879;
    *(uint8_t*)0x7fff001feec3 = t880;
    *(uint8_t*)0x7fff001feec2 = t881;
    *(uint8_t*)0x7fff001feec1 = t882;
    *(uint64_t*)0x7fff001feec0 = v9107;

    // 0x1805ca07b: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t883;
    *(uint8_t*)0x7fff001feefe = t884;
    *(uint8_t*)0x7fff001feefd = t885;
    *(uint8_t*)0x7fff001feefc = t886;
    *(uint8_t*)0x7fff001feefb = t887;
    *(uint8_t*)0x7fff001feefa = t888;
    *(uint8_t*)0x7fff001feef9 = t889;
    *(uint64_t*)0x7fff001feef8 = v9144;

    // 0x1805ca198: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t890;
    *(uint8_t*)0x7fff001fef0e = t891;
    *(uint8_t*)0x7fff001fef0d = t892;
    *(uint8_t*)0x7fff001fef0c = t893;
    *(uint8_t*)0x7fff001fef0b = t894;
    *(uint8_t*)0x7fff001fef0a = t895;
    *(uint8_t*)0x7fff001fef09 = t896;
    *(uint64_t*)0x7fff001fef08 = v9205;

    // 0x1805ca1ac: movzx eax, al
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x1805ca1b3: and eax, edx
    *(bytes<0>*)<sym> = t899;

    // 0x1805ca1d3: or eax, edi
    *(bytes<0>*)<sym> = t900;

    // 0x1805ca1d5: or edx, eax
    *(bytes<0>*)<sym> = t901;

    // 0x1805ca20c: mov esi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t798;

    // 0x1805ca21c: movzx esi, sil
    *(bytes<0>*)<sym> = t902;
    *(bytes<0>*)<sym> = t903;

    // 0x1805ca227: and ebx, esi
    *(bytes<0>*)<sym> = t904;

    // 0x1805ca24e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t905;
    *(uint8_t*)0x7fff001fef36 = t906;
    *(uint8_t*)0x7fff001fef35 = t907;
    *(uint8_t*)0x7fff001fef34 = t908;
    *(uint8_t*)0x7fff001fef33 = t909;
    *(uint8_t*)0x7fff001fef32 = t910;
    *(uint8_t*)0x7fff001fef31 = t911;
    *(uint64_t*)0x7fff001fef30 = v9307;

    // 0x1805ca263: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t912;
    *(uint8_t*)0x7fff001fef3e = t913;
    *(uint8_t*)0x7fff001fef3d = t914;
    *(uint8_t*)0x7fff001fef3c = t915;
    *(uint8_t*)0x7fff001fef3b = t916;
    *(uint8_t*)0x7fff001fef3a = t917;
    *(uint8_t*)0x7fff001fef39 = t918;
    *(uint64_t*)0x7fff001fef38 = v9737;

    // 0x1805ca271: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t919;
    *(uint8_t*)0x7fff001fefb6 = t920;
    *(uint8_t*)0x7fff001fefb5 = t921;
    *(uint8_t*)0x7fff001fefb4 = t922;
    *(uint8_t*)0x7fff001fefb3 = t923;
    *(uint8_t*)0x7fff001fefb2 = t924;
    *(uint8_t*)0x7fff001fefb1 = t925;
    *(uint64_t*)0x7fff001fefb0 = v9428;

    // 0x1805ca279: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t926;
    *(uint8_t*)0x7fff001fefce = t927;
    *(uint8_t*)0x7fff001fefcd = t928;
    *(uint8_t*)0x7fff001fefcc = t929;
    *(uint8_t*)0x7fff001fefcb = t930;
    *(uint8_t*)0x7fff001fefca = t931;
    *(uint8_t*)0x7fff001fefc9 = t932;
    *(uint64_t*)0x7fff001fefc8 = v9758;

    // 0x1805ca281: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = t933;
    *(uint8_t*)0x7fff001fefc6 = t934;
    *(uint8_t*)0x7fff001fefc5 = t935;
    *(uint8_t*)0x7fff001fefc4 = t936;
    *(uint8_t*)0x7fff001fefc3 = t937;
    *(uint8_t*)0x7fff001fefc2 = t938;
    *(uint8_t*)0x7fff001fefc1 = t939;
    *(uint64_t*)0x7fff001fefc0 = v9750;

    // 0x1805ca2a2: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = t940;
    *(uint8_t*)0x7fff001fefd6 = t941;
    *(uint8_t*)0x7fff001fefd5 = t942;
    *(uint8_t*)0x7fff001fefd4 = t943;
    *(uint8_t*)0x7fff001fefd3 = t944;
    *(uint8_t*)0x7fff001fefd2 = t945;
    *(uint8_t*)0x7fff001fefd1 = t946;
    *(uint64_t*)0x7fff001fefd0 = v9815;

    // 0x1805ca2c2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t947;
    *(uint8_t*)0x7fff001fefde = t948;
    *(uint8_t*)0x7fff001fefdd = t949;
    *(uint8_t*)0x7fff001fefdc = t950;
    *(uint8_t*)0x7fff001fefdb = t951;
    *(uint8_t*)0x7fff001fefda = t952;
    *(uint8_t*)0x7fff001fefd9 = t953;
    *(uint64_t*)0x7fff001fefd8 = v9844;

    // 0x1803e0d05: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0d0a;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t954;

    // 0x1803e0d12: call 0x18001bfc4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0d17;

    // 0x18001bfc4: push r15
    *(uint8_t*)0x7fff001feff7 = t955;
    *(uint8_t*)0x7fff001feff6 = t956;
    *(uint8_t*)0x7fff001feff5 = t957;
    *(uint8_t*)0x7fff001feff4 = t958;
    *(uint8_t*)0x7fff001feff3 = t959;
    *(uint8_t*)0x7fff001feff2 = t960;
    *(uint8_t*)0x7fff001feff1 = t961;
    *(uint64_t*)0x7fff001feff0 = v10113;

    // 0x18001bfc6: push r14
    *(uint8_t*)0x7fff001fefef = t962;
    *(uint8_t*)0x7fff001fefee = t963;
    *(uint8_t*)0x7fff001fefed = t964;
    *(uint8_t*)0x7fff001fefec = t965;
    *(uint8_t*)0x7fff001fefeb = t966;
    *(uint8_t*)0x7fff001fefea = t967;
    *(uint8_t*)0x7fff001fefe9 = t968;
    *(uint64_t*)0x7fff001fefe8 = v10117;

    // 0x18001bfc8: push r13
    *(uint8_t*)0x7fff001fefe7 = t969;
    *(uint8_t*)0x7fff001fefe6 = t970;
    *(uint8_t*)0x7fff001fefe5 = t971;
    *(uint8_t*)0x7fff001fefe4 = t972;
    *(uint8_t*)0x7fff001fefe3 = t973;
    *(uint8_t*)0x7fff001fefe2 = t974;
    *(uint8_t*)0x7fff001fefe1 = t975;
    *(uint64_t*)0x7fff001fefe0 = v10137;

    // 0x18001bfca: push r12
    *(uint8_t*)0x7fff001fefdf = t976;
    *(uint8_t*)0x7fff001fefde = t977;
    *(uint8_t*)0x7fff001fefdd = t978;
    *(uint8_t*)0x7fff001fefdc = t979;
    *(uint8_t*)0x7fff001fefdb = t980;
    *(uint8_t*)0x7fff001fefda = t981;
    *(uint8_t*)0x7fff001fefd9 = t982;
    *(uint64_t*)0x7fff001fefd8 = v10127;

    // 0x18001bfcc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t983;
    *(uint8_t*)0x7fff001fefd6 = t984;
    *(uint8_t*)0x7fff001fefd5 = t985;
    *(uint8_t*)0x7fff001fefd4 = t986;
    *(uint8_t*)0x7fff001fefd3 = t987;
    *(uint8_t*)0x7fff001fefd2 = t988;
    *(uint8_t*)0x7fff001fefd1 = t989;
    *(uint64_t*)0x7fff001fefd0 = v10133;

    // 0x18001bfcd: push rdi
    *(uint8_t*)0x7fff001fefcf = t990;
    *(uint8_t*)0x7fff001fefce = t991;
    *(uint8_t*)0x7fff001fefcd = t992;
    *(uint8_t*)0x7fff001fefcc = t993;
    *(uint8_t*)0x7fff001fefcb = t994;
    *(uint8_t*)0x7fff001fefca = t995;
    *(uint8_t*)0x7fff001fefc9 = t996;
    *(uint64_t*)0x7fff001fefc8 = v10091;

    // 0x18001bfce: push rbx
    *(uint8_t*)0x7fff001fefc7 = t997;
    *(uint8_t*)0x7fff001fefc6 = t998;
    *(uint8_t*)0x7fff001fefc5 = t999;
    *(uint8_t*)0x7fff001fefc4 = t1000;
    *(uint8_t*)0x7fff001fefc3 = t1001;
    *(uint8_t*)0x7fff001fefc2 = t1002;
    *(uint8_t*)0x7fff001fefc1 = t1003;
    *(uint64_t*)0x7fff001fefc0 = v10125;

    // 0x18001c013: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18001c056: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xe6cbeafe56adc43d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1004;
    *(uint8_t*)0xe6cbeafe56adc43d = t1004;

    // 0xe6cbeafe56adc43f: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1005;
    *(uint8_t*)0xe6cbeafe56adc43d = t1005;

    // 0xe6cbeafe56adc441: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1006;
    *(uint8_t*)0xe6cbeafe56adc43d = t1006;

    // 0xe6cbeafe56adc443: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1007;
    *(uint8_t*)0xe6cbeafe56adc43d = t1007;

    // 0xe6cbeafe56adc445: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1008;
    *(uint8_t*)0xe6cbeafe56adc43d = t1008;

    // 0xe6cbeafe56adc447: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1009;
    *(uint8_t*)0xe6cbeafe56adc43d = t1009;

    // 0xe6cbeafe56adc449: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1010;
    *(uint8_t*)0xe6cbeafe56adc43d = t1010;

    // 0xe6cbeafe56adc44b: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1011;
    *(uint8_t*)0xe6cbeafe56adc43d = t1011;

    // 0xe6cbeafe56adc44d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1012;
    *(uint8_t*)0xe6cbeafe56adc43d = t1012;

    // 0xe6cbeafe56adc44f: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1013;
    *(uint8_t*)0xe6cbeafe56adc43d = t1013;

    // 0xe6cbeafe56adc451: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1014;
    *(uint8_t*)0xe6cbeafe56adc43d = t1014;

    // 0xe6cbeafe56adc453: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1015;
    *(uint8_t*)0xe6cbeafe56adc43d = t1015;

    // 0xe6cbeafe56adc455: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1016;
    *(uint8_t*)0xe6cbeafe56adc43d = t1016;

    // 0xe6cbeafe56adc457: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1017;
    *(uint8_t*)0xe6cbeafe56adc43d = t1017;

    // 0xe6cbeafe56adc459: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1018;
    *(uint8_t*)0xe6cbeafe56adc43d = t1018;

    // 0xe6cbeafe56adc45b: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1019;
    *(uint8_t*)0xe6cbeafe56adc43d = t1019;

    // 0xe6cbeafe56adc45d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1020;
    *(uint8_t*)0xe6cbeafe56adc43d = t1020;

    // 0xe6cbeafe56adc45f: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1021;
    *(uint8_t*)0xe6cbeafe56adc43d = t1021;

    // 0xe6cbeafe56adc461: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1022;
    *(uint8_t*)0xe6cbeafe56adc43d = t1022;

    // 0xe6cbeafe56adc463: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1023;
    *(uint8_t*)0xe6cbeafe56adc43d = t1023;

    // 0xe6cbeafe56adc465: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1024;
    *(uint8_t*)0xe6cbeafe56adc43d = t1024;

    // 0xe6cbeafe56adc467: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1025;
    *(uint8_t*)0xe6cbeafe56adc43d = t1025;

    // 0xe6cbeafe56adc469: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1026;
    *(uint8_t*)0xe6cbeafe56adc43d = t1026;

    // 0xe6cbeafe56adc46b: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1027;
    *(uint8_t*)0xe6cbeafe56adc43d = t1027;

    // 0xe6cbeafe56adc46d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1028;
    *(uint8_t*)0xe6cbeafe56adc43d = t1028;

    // 0xe6cbeafe56adc46f: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1029;
    *(uint8_t*)0xe6cbeafe56adc43d = t1029;

    // 0xe6cbeafe56adc471: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1030;
    *(uint8_t*)0xe6cbeafe56adc43d = t1030;

    // 0xe6cbeafe56adc473: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1031;
    *(uint8_t*)0xe6cbeafe56adc43d = t1031;

    // 0xe6cbeafe56adc475: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1032;
    *(uint8_t*)0xe6cbeafe56adc43d = t1032;

    // 0xe6cbeafe56adc477: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1033;
    *(uint8_t*)0xe6cbeafe56adc43d = t1033;

    // 0xe6cbeafe56adc479: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1034;
    *(uint8_t*)0xe6cbeafe56adc43d = t1034;

    // 0xe6cbeafe56adc47b: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1035;
    *(uint8_t*)0xe6cbeafe56adc43d = t1035;

    // 0xe6cbeafe56adc47d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1036;
    *(uint8_t*)0xe6cbeafe56adc43d = t1036;

    // 0xe6cbeafe56adc47f: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1037;
    *(uint8_t*)0xe6cbeafe56adc43d = t1037;

    // 0xe6cbeafe56adc481: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1038;
    *(uint8_t*)0xe6cbeafe56adc43d = t1038;

    // 0xe6cbeafe56adc483: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1039;
    *(uint8_t*)0xe6cbeafe56adc43d = t1039;

    // 0xe6cbeafe56adc485: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1040;
    *(uint8_t*)0xe6cbeafe56adc43d = t1040;

    // 0xe6cbeafe56adc487: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1041;
    *(uint8_t*)0xe6cbeafe56adc43d = t1041;

    // 0xe6cbeafe56adc489: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1042;
    *(uint8_t*)0xe6cbeafe56adc43d = t1042;

    // 0xe6cbeafe56adc48b: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1043;
    *(uint8_t*)0xe6cbeafe56adc43d = t1043;

    // 0xe6cbeafe56adc48d: add byte ptr [rax], al
    *(uint8_t*)0xe6cbeafe56adc43d = t1044;
    *(uint8_t*)0xe6cbeafe56adc43d = t1044;
```
