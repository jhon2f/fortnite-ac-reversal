# Devirtualized pseudocode — chain driver_14042b2b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b2b8` |
| seed | `0x4fb0a15565c27ff0` |
| insns_emulated | `4000` |
| expected_insns | `1789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25692` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1709 |
| raw mem_writes | 5841 |
| stmts after lifting | 3406 |
| constant-only writes before fold | 1557 |
| constant-only writes after fold  | 1557 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1051 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.82 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25694
```

## CSE common sub-expressions

```
    t1 = (v3239 + v3027)
    t2 = (v3027 + v2051)
    t3 = (v4121 ^ v4119)
    t4 = (v4123 * v4119)
    t5 = (v4134 >> 0x3c)
    t6 = (v4143 >> 0x20)
    t7 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
    t8 = (v4152 ^ v4130)
    t9 = (v4186 * v4119)
   t10 = (v4199 ^ v4197)
   t11 = (v4201 * v4197)
   t12 = (v4212 >> 0x3c)
   t13 = (v4221 >> 0x20)
   t14 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t15 = (v4230 ^ v4208)
   t16 = (v4237 * v4197)
   t17 = (v4244 ^ v4193)
   t18 = (v4257 ^ v4255)
   t19 = (v4259 * v4255)
   t20 = (v4270 >> 0x3c)
   t21 = (v4279 >> 0x20)
   t22 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t23 = (v4295 + v4248)
   t24 = (v4288 ^ v4266)
   t25 = (v4305 * v4255)
   t26 = (v4312 ^ v4193)
   t27 = (v4325 ^ v4323)
   t28 = (v4327 * v4323)
   t29 = (v4338 >> 0x3c)
   t30 = (v4347 >> 0x20)
   t31 = (v4349 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t32 = (v4363 ^ v4316)
   t33 = (v4356 ^ v4334)
   t34 = (v4372 * v4323)
   t35 = (v4379 ^ v4193)
   t36 = (v4390 ^ v4383)
   t37 = (v4392 | v4365)
   t38 = concat(0x0, ((v4428 == 1) ? 0x1 : 0x0))
   t39 = (v3647 ^ v4432)
   t40 = (v4434 * v4432)
   t41 = (v4445 >> 0x3c)
   t42 = (v4454 >> 0x20)
   t43 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t44 = (v4463 ^ v4441)
   t45 = (v4470 * v4432)
   t46 = (v4477 ^ v4193)
   t47 = concat(0x0, ((v4496 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4502)
   t49 = (v4297 * v4503)
   t50 = (v4730 - v4706)
   t51 = (v4740 + v4706)
   t52 = (v4920 - v4938)
   t53 = (v4954 + v4946)
   t54 = (v5172 - v5008)
   t55 = (v5377 - v5008)
   t56 = (v5379 - v5197)
   t57 = (v5395 + v5387)
   t58 = (v5409 ^ v5405)
   t59 = (v5411 * v5405)
   t60 = (v5422 >> 0x3c)
   t61 = (v5431 >> 0x20)
   t62 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
   t63 = (v5440 ^ v5418)
   t64 = (v5456 ^ v5454)
   t65 = (v5458 * v5454)
   t66 = (v5469 >> 0x3c)
   t67 = (v5478 >> 0x20)
   t68 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t69 = (v5447 * v5405)
   t70 = (v5487 ^ v5465)
   t71 = (v5498 * v5454)
   t72 = (v5494 ^ v5505)
   t73 = (v5518 ^ v5516)
   t74 = (v5520 * v5516)
   t75 = (v5531 >> 0x3c)
   t76 = (v5540 >> 0x20)
   t77 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t78 = (v5556 ^ v5509)
   t79 = (v5549 ^ v5527)
   t80 = (v5565 * v5516)
   t81 = (v5572 ^ v5505)
   t82 = (v5583 ^ v5576)
   t83 = (v5585 | v5558)
   t84 = (v5601 ^ v5599)
   t85 = (v5603 * v5599)
   t86 = (v5614 >> 0x3c)
   t87 = (v5623 >> 0x20)
   t88 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t89 = (v5632 ^ v5610)
   t90 = (v5639 * v5599)
   t91 = (v5646 ^ v5505)
   t92 = (v5657 ^ v5650)
   t93 = (v5174 - v5197)
   t94 = (v5659 | v5592)
   t95 = concat(0x0, ((v5728 == 1) ? 0x1 : 0x0))
   t96 = (v5741 ^ v5739)
   t97 = (v5743 * v5739)
   t98 = (v5754 >> 0x3c)
   t99 = (v5763 >> 0x20)
  t100 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
  t101 = (v5772 ^ v5750)
  t102 = (v5779 * v5739)
  t103 = (v5786 ^ v5505)
  t104 = (v5797 - v5008)
  t105 = (v5799 - v5197)
  t106 = (v5831 + v5823)
  t107 = (v5008 + v3593)
  t108 = (v5841 + v5197)
  t109 = (v5898 - v3632)
  t110 = (v5900 - v5891)
  t111 = (v5916 + v5908)
  t112 = (v5939 * v5918)
  t113 = (v5967 - v5941)
  t114 = (v5983 + v5975)
  t115 = (v5790 - v6022)
  t116 = (v6124 + v6116)
  t117 = (v6187 * v5937)
  t118 = (v5887 + v6193)
  t119 = (v6195 + 0x8799f)
  t120 = (v6229 + v6189)
  t121 = (v6189 - v6241)
  t122 = (v6256 + v6264)
  t123 = (v6256 - v6268)
  t124 = (v6193 + v6283)
  t125 = (v6303 + v6264)
  t126 = (v6378 - v6376)
  t127 = (v6388 + v6376)
  t128 = (v6380 - v6406)
  t129 = (v6396 + v6406)
  t130 = (v6426 + v6418)
  t131 = (v6428 + v6443)
  t132 = (v6490 + v6494)
  t133 = (v6515 + v6494)
  t134 = (v6556 * v4503)
  t135 = (v6562 - v6558)
  t136 = (v6572 + v6558)
  t137 = (v6548 - v6578)
  t138 = -(v6578)
  t139 = (v6578 + v6546)
  t140 = (v6594 - v6546)
  t141 = (v6630 + v6626)
  t142 = (v6638 - v6626)
  t143 = (v6693 * v6701)
  t144 = (v6718 * v6720)
  t145 = zext<?>(v6726)
  t146 = (v6729 - v6727)
  t147 = (v6720 * v6731)
  t148 = (v6743 - v6727)
  t149 = (v6745 - v6739)
  t150 = (v6727 + v6739)
  t151 = (v6731 - v6739)
  t152 = (v6765 + v6761)
  t153 = (v6773 - v6761)
  t154 = (v6797 + v6781)
  t155 = (v6722 + v3632)
  t156 = (v6873 + v6241)
  t157 = (v6881 + v6268)
  t158 = (v6913 + v6905)
  t159 = (v6915 + v6197)
  t160 = (v7626 & v7624)
  t161 = (v7635 >> 0x18)
  t162 = (v7637 & v7624)
  t163 = (v7628 * 0xc28e74)
  t164 = (v7659 << 0x18)
  t165 = (v7628 * 0xd0392f)
  t166 = (v7661 + v7668)
  t167 = (v7644 * 0xd0392f)
  t168 = (v7684 << 0x18)
  t169 = (v7686 + v7672)
  t170 = (v7672 & v7701)
  t171 = (v7701 & v7693)
  t172 = zext<?>(v7717)
  t173 = zext<?>(v7720)
  t174 = zext<?>(v7728)
  t175 = zext<?>(v7737)
  t176 = zext<?>(v7746)
  t177 = zext<?>(v7749)
  t178 = zext<?>(v7760)
  t179 = zext<?>(v7771)
  t180 = zext<?>(v7779)
  t181 = concat(0x0, ((v7796 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7821)
  t184 = zext<?>(v7826)
  t185 = zext<?>(v7831)
  t186 = (v7655 >> 0x18)
  t187 = zext<?>(v7847)
  t188 = (v7680 >> 0x18)
  t189 = (v7863 >> 0x30)
  t190 = zext<?>(v7883)
  t191 = zext<?>(v7888)
  t192 = zext<?>(v7897)
  t193 = (v7906 >> 0x1f)
  t194 = concat(0x0, (((~(v7924) & ~(v7928)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7940)
  t196 = zext<?>(v7951)
  t197 = zext<?>(v7959)
  t198 = (v7710 >> 0x1e)
  t199 = zext<?>(v7976)
  t200 = zext<?>(v7984)
  t201 = zext<?>(v7992)
  t202 = zext<?>(v8000)
  t203 = zext<?>(v8009)
  t204 = zext<?>(v8012)
  t205 = zext<?>(v8023)
  t206 = zext<?>(v8032)
  t207 = (v8033 << 0x1f)
  t208 = (v7780 | v8043)
  t209 = zext<?>(v8057)
  t210 = zext<?>(v8068)
  t211 = zext<?>(v8078)
  t212 = zext<?>(v8086)
  t213 = zext<?>(v8094)
  t214 = concat(extract<63:8>(v7832), ((v8108 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v8112)
  t216 = zext<?>(v8121)
  t217 = concat(0x0, (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x5f372c, ((v8138 == 1) ? 0x1 : 0x0))
  t219 = concat(0x5f372c, (((v8138 == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0))))
  t220 = concat(extract<63:8>(v7832), ((v8158 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v8069), (((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v8069), ((((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0) | ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0))))
  t224 = concat(extract<63:8>(v8069), (((((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0) | ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8086)))
  t225 = concat(0x5f372c, ((((v8138 == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8078)))
  t226 = (v8202 & v8050)
  t227 = concat(0x5f372c, (((((v8138 == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8078)) - (((((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0) | ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8086))))
  t228 = concat(0x5f372c, ((((((v8138 == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8078)) - (((((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0) | ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8086))) + 0x1))
  t229 = zext<?>(v8227)
  t230 = (v8228 << 0x3e)
  t231 = (v8204 | v8230)
  t232 = (v8237 - v8265)
  t233 = (v8281 + v8273)
  t234 = (v8381 ^ v8379)
  t235 = (v8385 * v8379)
  t236 = (v8396 >> 0x3c)
  t237 = (v8405 >> 0x20)
  t238 = (v8407 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
  t239 = (v8423 ^ v8421)
  t240 = (v8425 * v8421)
  t241 = (v8436 >> 0x3c)
  t242 = (v8445 >> 0x20)
  t243 = (v8447 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
  t244 = (v8414 ^ v8392)
  t245 = (v8461 * v8379)
  t246 = (v8454 ^ v8432)
  t247 = (v8472 * v8421)
  t248 = (v8485 ^ v8483)
  t249 = (v8487 * v8483)
  t250 = (v8498 >> 0x3c)
  t251 = (v8507 >> 0x20)
  t252 = (v8509 >> (zext<64>(extract<7:0>(v8500)) & 0x3f))
  t253 = (v8516 ^ v8494)
  t254 = (v8523 * v8483)
  t255 = (v8530 ^ v8468)
  t256 = (v8543 ^ v8541)
  t257 = (v8556 * v8541)
  t258 = (v8567 >> 0x3c)
  t259 = (v8576 >> 0x20)
  t260 = (v8578 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t261 = (v8592 ^ v8534)
  t262 = (v8585 ^ v8563)
  t263 = (v8601 * v8541)
  t264 = (v8608 ^ v8468)
  t265 = (v8619 ^ v8612)
  t266 = (v8479 ^ v8468)
  t267 = (v8646 + v8628)
  t268 = (v8621 | v8594)
  t269 = concat(0x0, ((v8668 == 1) ? 0x1 : 0x0))
  t270 = (v8674 ^ v8672)
  t271 = (v8676 * v8672)
  t272 = (v8687 >> 0x3c)
  t273 = (v8696 >> 0x20)
  t274 = (v8698 >> (zext<64>(extract<7:0>(v8689)) & 0x3f))
  t275 = (v8705 ^ v8683)
  t276 = (v8712 * v8672)
  t277 = (v8719 ^ v8468)
  t278 = concat(0x0, ((v8738 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v8744)
  t280 = (v8765 * v7622)
  t281 = (v8773 ^ v8771)
  t282 = (v8775 * v8771)
  t283 = (v8786 >> 0x3c)
  t284 = (v8795 >> 0x20)
  t285 = (v8797 >> (zext<64>(extract<7:0>(v8788)) & 0x3f))
  t286 = (v8813 ^ v8811)
  t287 = (v8815 * v8811)
  t288 = (v8826 >> 0x3c)
  t289 = (v8835 >> 0x20)
  t290 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t291 = (v8804 ^ v8782)
  t292 = (v8851 * v8771)
  t293 = (v8844 ^ v8822)
  t294 = (v8862 * v8811)
  t295 = (v8869 ^ v8858)
  t296 = (v8880 ^ v8873)
  t297 = (v8904 ^ v8902)
  t298 = (v8906 * v8902)
  t299 = (v8917 >> 0x3c)
  t300 = (v8926 >> 0x20)
  t301 = (v8928 >> (zext<64>(extract<7:0>(v8919)) & 0x3f))
  t302 = (v8935 ^ v8913)
  t303 = (v8942 * v8902)
  t304 = (v8949 ^ v8858)
  t305 = (v8960 ^ v8953)
  t306 = (v8648 * v8752)
  t307 = (v8995 - v8980)
  t308 = (v9022 | v8962)
  t309 = concat(extract<63:8>(v8752), ((v9029 == 1) ? 0x1 : 0x0))
  t310 = concat(extract<63:8>(v8752), 0x0)
  t311 = (v9042 ^ v9040)
  t312 = (v9044 * v9040)
  t313 = (v9055 >> 0x3c)
  t314 = (v9064 >> 0x20)
  t315 = (v9066 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
  t316 = (v9073 ^ v9051)
  t317 = (v9080 * v9040)
  t318 = (v9087 ^ v8858)
  t319 = (v9098 ^ v9091)
  t320 = concat(0x0, ((v9105 == 1) ? 0x1 : 0x0))
  t321 = (v8767 ^ v9144)
  t322 = (v9146 * v9144)
  t323 = (v9157 >> 0x3c)
  t324 = (v9166 >> 0x20)
  t325 = (v9168 >> (zext<64>(extract<7:0>(v9159)) & 0x3f))
  t326 = (v9175 ^ v9153)
  t327 = (v9182 * v9144)
  t328 = (v9189 ^ v8858)
  t329 = (v9219 - v9211)
  t330 = (v9229 + v9221)
  t331 = (v9243 ^ v9241)
  t332 = (v9245 * v9241)
  t333 = (v9256 >> 0x3c)
  t334 = (v9265 >> 0x20)
  t335 = (v9267 >> (zext<64>(extract<7:0>(v9258)) & 0x3f))
  t336 = (v9274 ^ v9252)
  t337 = (v9295 * v9241)
  t338 = (v9308 ^ v9306)
  t339 = (v9310 * v9306)
  t340 = (v9321 >> 0x3c)
  t341 = (v9330 >> 0x20)
  t342 = (v9332 >> (zext<64>(extract<7:0>(v9323)) & 0x3f))
  t343 = (v9339 ^ v9317)
  t344 = (v9346 * v9306)
  t345 = (v9353 ^ v9302)
  t346 = (v9366 ^ v9364)
  t347 = (v9368 * v9364)
  t348 = (v9379 >> 0x3c)
  t349 = (v9388 >> 0x20)
  t350 = (v9390 >> (zext<64>(extract<7:0>(v9381)) & 0x3f))
  t351 = (v9404 ^ v9357)
  t352 = (v9397 ^ v9375)
  t353 = (v9413 * v9364)
  t354 = (v9420 ^ v9302)
  t355 = (v9431 ^ v9424)
  t356 = (v9464 - v9293)
  t357 = (v9433 | v9406)
  t358 = concat(extract<63:8>(v9493), ((v9498 == 1) ? 0x1 : 0x0))
  t359 = (v9515 ^ v9502)
  t360 = (v9517 * v9502)
  t361 = (v9528 >> 0x3c)
  t362 = (v9537 >> 0x20)
  t363 = (v9539 >> (zext<64>(extract<7:0>(v9530)) & 0x3f))
  t364 = concat(extract<63:8>(v9493), 0x0)
  t365 = (v9546 ^ v9524)
  t366 = (v9560 * v9502)
  t367 = (v9567 ^ v9302)
  t368 = concat(0x0, ((v9593 == 1) ? 0x1 : 0x0))
  t369 = (v9599 ^ v9597)
  t370 = (v9601 * v9597)
  t371 = (v9612 >> 0x3c)
  t372 = (v9621 >> 0x20)
  t373 = (v9623 >> (zext<64>(extract<7:0>(v9614)) & 0x3f))
  t374 = (v9630 ^ v9608)
  t375 = (v9657 * v9597)
  t376 = (v9664 ^ v9302)
  t377 = (v9686 - v9293)
  t378 = (v9734 ^ v9730)
  t379 = (v9736 * v9730)
  t380 = (v9747 >> 0x3c)
  t381 = (v9756 >> 0x20)
  t382 = (v9758 >> (zext<64>(extract<7:0>(v9749)) & 0x3f))
  t383 = (v9772 + v9709)
  t384 = (v9765 ^ v9743)
  t385 = (v9782 * v9730)
  t386 = (v9795 ^ v9793)
  t387 = (v9797 * v9793)
  t388 = (v9808 >> 0x3c)
  t389 = (v9817 >> 0x20)
  t390 = (v9819 >> (zext<64>(extract<7:0>(v9810)) & 0x3f))
  t391 = (v9826 ^ v9804)
  t392 = (v9833 * v9793)
  t393 = (v9789 ^ v9840)
  t394 = (v9853 ^ v9851)
  t395 = (v9855 * v9851)
  t396 = (v9866 >> 0x3c)
  t397 = (v9875 >> 0x20)
  t398 = (v9877 >> (zext<64>(extract<7:0>(v9868)) & 0x3f))
  t399 = (v9891 ^ v9844)
  t400 = (v9884 ^ v9862)
  t401 = (v9900 * v9851)
  t402 = (v9907 ^ v9840)
  t403 = (v9918 ^ v9911)
  t404 = (v9965 - v9957)
  t405 = (v9920 | v9893)
  t406 = concat(extract<63:8>(v9911), ((v9997 == 1) ? 0x1 : 0x0))
  t407 = (v10095 ^ v10093)
  t408 = (v10099 * v10093)
  t409 = (v10110 >> 0x3c)
  t410 = (v10119 >> 0x20)
  t411 = (v10121 >> (zext<64>(extract<7:0>(v10112)) & 0x3f))
  t412 = concat(extract<63:8>(v9911), 0x0)
  t413 = (v10128 ^ v10106)
  t414 = (v10159 * v10093)
  t415 = (v10166 ^ v9840)
  t416 = concat(0x0, ((v10192 == 1) ? 0x1 : 0x0))
  t417 = (v10207 ^ v10205)
  t418 = (v10209 * v10205)
  t419 = (v10220 >> 0x3c)
  t420 = (v10229 >> 0x20)
  t421 = (v10231 >> (zext<64>(extract<7:0>(v10222)) & 0x3f))
  t422 = (v10238 ^ v10216)
  t423 = (v10245 * v10205)
  t424 = (v10252 ^ v9840)
  t425 = (v10274 - v9293)
  t426 = (v10308 + v10300)
  t427 = (v9957 + v10001)
  t428 = (v10334 + v10326)
  t429 = (v10403 * v8745)
  t430 = -(v10409)
  t431 = (v10395 - v10457)
  t432 = (v10481 - v10409)
  t433 = (v10694 - v10672)
  t434 = (v10797 | v8962)
  t435 = (v10799 | v8882)
  t436 = concat(extract<63:8>(v10830), ((v10826 == 0) ? 0x1 : 0x0))
  t437 = concat(extract<63:8>(v10830), (((v10826 == 0) ? 0x1 : 0x0) | 0x1))
  t438 = concat(extract<63:8>(v10830), ((((v10826 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb))
  t439 = zext<?>(v10898)
  t440 = (v10901 * v10704)
  t441 = (v10908 + v10678)
  t442 = (v10912 + 0x1)
  t443 = (v10914 * v10672)
  t444 = (v10938 - v10929)
  t445 = (v10959 & v10948)
  t446 = (v10968 >> 0x26)
  t447 = zext<?>(v10988)
  t448 = zext<?>(v11004)
  t449 = (v10948 & v10940)
  t450 = zext<?>(v11028)
  t451 = (v11029 << 0x26)
  t452 = (v11037 | v11013)
  t453 = (v11062 & v11051)
  t454 = (v11080 >> 0x23)
  t455 = zext<?>(v11091)
  t456 = zext<?>(v11107)
  t457 = (v11051 & v10940)
  t458 = zext<?>(v11131)
  t459 = (v11132 << 0x23)
  t460 = (v11151 | v11116)
  t461 = (v11158 - v11044)
  t462 = (v11187 - v11179)
  t463 = (v11205 & v11201)
  t464 = (v10936 & v11201)
  t465 = (v11203 >> 0x25)
  t466 = zext<?>(v11237)
  t467 = zext<?>(v11253)
  t468 = (v10940 & v11201)
  t469 = zext<?>(v11277)
  t470 = (v11278 << 0x25)
  t471 = (v11297 | v11262)
  t472 = (v11311 - v11179)
  t473 = (v11360 + v10001)
  t474 = (v11362 + v9193)
  t475 = (v11402 * v11404)
  t476 = (v11410 + v11406)
  t477 = (v11426 + v11434)
  t478 = (v11451 * v11453)
  t479 = (v11485 * v11483)
  t480 = (v11491 + v8237)
  t481 = (v11507 * v11453)
  t482 = (v11304 - v11548)
  t483 = (v11613 * v10042)
  t484 = zext<?>(v11659)
  t485 = concat(extract<63:8>(v11660), 0xfa)
  t486 = concat(extract<63:8>(v11660), 0xfb)
  t487 = zext<?>(v11689)
  t488 = zext<?>(v11709)
  t489 = (v11719 * v11701)
  t490 = (v11749 + v11751)
  t491 = (v11771 + v11769)
  t492 = (v11836 - v11834)
  t493 = (v11846 + v11838)
  t494 = (v11834 + v11751)
  t495 = (v11866 + v11864)
  t496 = (v11907 + v11899)
  t497 = (v11434 + v11921)
  t498 = (v11949 + v11941)
  t499 = (v11667 * v11963)
  t500 = (v11969 + v11963)
  t501 = (v11965 + v7074)
  t502 = (v12045 + v12037)
  t503 = (v12047 + v10348)
  t504 = (v12231 * v12229)
  t505 = (v12237 >> 0x20)
  t506 = (v12246 >> 0x3c)
  t507 = (v12239 >> (zext<64>(extract<7:0>(v12248)) & 0x3f))
  t508 = (v12255 ^ v12233)
  t509 = (v12264 * v12229)
  t510 = (v12271 ^ v12225)
  t511 = (v12227 << 0x30)
  t512 = (v12282 | v12121)
  t513 = (v12296 * v12275)
  t514 = -(v12298)
  t515 = (v12314 * v12275)
  t516 = (v12320 ^ v12225)
  t517 = (v12322 ^ v12316)
  t518 = (v12336 * v12275)
  t519 = (v12342 - v12338)
  t520 = extract<63:56>(v2048)
  t521 = extract<55:48>(v2048)
  t522 = extract<47:40>(v2048)
  t523 = extract<39:32>(v2048)
  t524 = extract<31:24>(v2048)
  t525 = extract<23:16>(v2048)
  t526 = extract<15:8>(v2048)
  t527 = extract<63:56>(v2050)
  t528 = extract<55:48>(v2050)
  t529 = extract<47:40>(v2050)
  t530 = extract<39:32>(v2050)
  t531 = extract<31:24>(v2050)
  t532 = extract<23:16>(v2050)
  t533 = extract<15:8>(v2050)
  t534 = extract<63:56>(v2054)
  t535 = extract<55:48>(v2054)
  t536 = extract<47:40>(v2054)
  t537 = extract<39:32>(v2054)
  t538 = extract<31:24>(v2054)
  t539 = extract<23:16>(v2054)
  t540 = extract<15:8>(v2054)
  t541 = extract<63:56>(v2058)
  t542 = extract<55:48>(v2058)
  t543 = extract<47:40>(v2058)
  t544 = extract<39:32>(v2058)
  t545 = extract<31:24>(v2058)
  t546 = extract<23:16>(v2058)
  t547 = extract<15:8>(v2058)
  t548 = extract<63:56>(v2056)
  t549 = extract<55:48>(v2056)
  t550 = extract<47:40>(v2056)
  t551 = extract<39:32>(v2056)
  t552 = extract<31:24>(v2056)
  t553 = extract<23:16>(v2056)
  t554 = extract<15:8>(v2056)
  t555 = extract<63:56>(v2051)
  t556 = extract<55:48>(v2051)
  t557 = extract<47:40>(v2051)
  t558 = extract<39:32>(v2051)
  t559 = extract<31:24>(v2051)
  t560 = extract<23:16>(v2051)
  t561 = extract<15:8>(v2051)
  t562 = extract<63:56>(v2053)
  t563 = extract<55:48>(v2053)
  t564 = extract<47:40>(v2053)
  t565 = extract<39:32>(v2053)
  t566 = extract<31:24>(v2053)
  t567 = extract<23:16>(v2053)
  t568 = extract<15:8>(v2053)
  t569 = extract<63:56>(v2055)
  t570 = extract<55:48>(v2055)
  t571 = extract<47:40>(v2055)
  t572 = extract<39:32>(v2055)
  t573 = extract<31:24>(v2055)
  t574 = extract<23:16>(v2055)
  t575 = extract<15:8>(v2055)
  t576 = extract<63:56>(v2057)
  t577 = extract<55:48>(v2057)
  t578 = extract<47:40>(v2057)
  t579 = extract<39:32>(v2057)
  t580 = extract<31:24>(v2057)
  t581 = extract<23:16>(v2057)
  t582 = extract<15:8>(v2057)
  t583 = extract<63:56>(v2403)
  t584 = extract<55:48>(v2403)
  t585 = extract<47:40>(v2403)
  t586 = extract<39:32>(v2403)
  t587 = extract<31:24>(v2403)
  t588 = extract<23:16>(v2403)
  t589 = extract<15:8>(v2403)
  t590 = extract<63:56>(v2059)
  t591 = extract<55:48>(v2059)
  t592 = extract<47:40>(v2059)
  t593 = extract<39:32>(v2059)
  t594 = extract<31:24>(v2059)
  t595 = extract<23:16>(v2059)
  t596 = extract<15:8>(v2059)
  t597 = extract<63:56>(v2049)
  t598 = extract<55:48>(v2049)
  t599 = extract<47:40>(v2049)
  t600 = extract<39:32>(v2049)
  t601 = extract<31:24>(v2049)
  t602 = extract<23:16>(v2049)
  t603 = extract<15:8>(v2049)
  t604 = extract<63:56>(v3241)
  t605 = extract<55:48>(v3241)
  t606 = extract<47:40>(v3241)
  t607 = extract<39:32>(v3241)
  t608 = extract<31:24>(v3241)
  t609 = extract<23:16>(v3241)
  t610 = extract<15:8>(v3241)
  t611 = extract<63:56>(v3260)
  t612 = extract<55:48>(v3260)
  t613 = extract<47:40>(v3260)
  t614 = extract<39:32>(v3260)
  t615 = extract<31:24>(v3260)
  t616 = extract<23:16>(v3260)
  t617 = extract<15:8>(v3260)
  t618 = extract<63:56>(v3606)
  t619 = extract<55:48>(v3606)
  t620 = extract<47:40>(v3606)
  t621 = extract<39:32>(v3606)
  t622 = extract<31:24>(v3606)
  t623 = extract<23:16>(v3606)
  t624 = extract<15:8>(v3606)
  t625 = extract<63:56>(v3619)
  t626 = extract<55:48>(v3619)
  t627 = extract<47:40>(v3619)
  t628 = extract<39:32>(v3619)
  t629 = extract<31:24>(v3619)
  t630 = extract<23:16>(v3619)
  t631 = extract<15:8>(v3619)
  t632 = extract<63:56>(v3634)
  t633 = extract<55:48>(v3634)
  t634 = extract<47:40>(v3634)
  t635 = extract<39:32>(v3634)
  t636 = extract<31:24>(v3634)
  t637 = extract<23:16>(v3634)
  t638 = extract<15:8>(v3634)
  t639 = extract<63:56>(v3649)
  t640 = extract<55:48>(v3649)
  t641 = extract<47:40>(v3649)
  t642 = extract<39:32>(v3649)
  t643 = extract<31:24>(v3649)
  t644 = extract<23:16>(v3649)
  t645 = extract<15:8>(v3649)
  t646 = (v4481 - v4488)
  t647 = (extract<31:0>(v4500) & extract<31:0>(v4430))
  t648 = extract<63:56>(v4503)
  t649 = extract<55:48>(v4503)
  t650 = extract<47:40>(v4503)
  t651 = extract<39:32>(v4503)
  t652 = extract<31:24>(v4502)
  t653 = extract<23:16>(v4502)
  t654 = extract<15:8>(v4502)
  t655 = extract<63:56>(v5918)
  t656 = extract<55:48>(v5918)
  t657 = extract<47:40>(v5918)
  t658 = extract<39:32>(v5918)
  t659 = extract<31:24>(v5918)
  t660 = extract<23:16>(v5918)
  t661 = extract<15:8>(v5918)
  t662 = extract<63:56>(v5941)
  t663 = extract<55:48>(v5941)
  t664 = extract<47:40>(v5941)
  t665 = extract<39:32>(v5941)
  t666 = extract<31:24>(v5941)
  t667 = extract<23:16>(v5941)
  t668 = extract<15:8>(v5941)
  t669 = extract<63:56>(v5985)
  t670 = extract<55:48>(v5985)
  t671 = extract<47:40>(v5985)
  t672 = extract<39:32>(v5985)
  t673 = extract<31:24>(v5985)
  t674 = extract<23:16>(v5985)
  t675 = extract<15:8>(v5985)
  t676 = extract<63:56>(v6197)
  t677 = extract<55:48>(v6197)
  t678 = extract<47:40>(v6197)
  t679 = extract<39:32>(v6197)
  t680 = extract<31:24>(v6197)
  t681 = extract<23:16>(v6197)
  t682 = extract<15:8>(v6197)
  t683 = extract<63:56>(v6241)
  t684 = extract<55:48>(v6241)
  t685 = extract<47:40>(v6241)
  t686 = extract<39:32>(v6241)
  t687 = extract<31:24>(v6241)
  t688 = extract<23:16>(v6241)
  t689 = extract<15:8>(v6241)
  t690 = extract<63:56>(v6268)
  t691 = extract<55:48>(v6268)
  t692 = extract<47:40>(v6268)
  t693 = extract<39:32>(v6268)
  t694 = extract<31:24>(v6268)
  t695 = extract<23:16>(v6268)
  t696 = extract<15:8>(v6268)
  t697 = extract<63:56>(v6457)
  t698 = extract<55:48>(v6457)
  t699 = extract<47:40>(v6457)
  t700 = extract<39:32>(v6457)
  t701 = extract<31:24>(v6457)
  t702 = extract<23:16>(v6457)
  t703 = extract<15:8>(v6457)
  t704 = extract<63:56>(v6447)
  t705 = extract<55:48>(v6447)
  t706 = extract<47:40>(v6447)
  t707 = extract<39:32>(v6447)
  t708 = extract<31:24>(v6447)
  t709 = extract<23:16>(v6447)
  t710 = extract<15:8>(v6447)
  t711 = extract<63:56>(v6496)
  t712 = extract<55:48>(v6496)
  t713 = extract<47:40>(v6496)
  t714 = extract<39:32>(v6496)
  t715 = extract<31:24>(v6496)
  t716 = extract<23:16>(v6496)
  t717 = extract<15:8>(v6496)
  t718 = extract<63:56>(v6519)
  t719 = extract<55:48>(v6519)
  t720 = extract<47:40>(v6519)
  t721 = extract<39:32>(v6519)
  t722 = extract<31:24>(v6519)
  t723 = extract<23:16>(v6519)
  t724 = extract<15:8>(v6519)
  t725 = extract<63:56>(v6666)
  t726 = extract<55:48>(v6666)
  t727 = extract<47:40>(v6666)
  t728 = extract<39:32>(v6666)
  t729 = extract<31:24>(v6666)
  t730 = extract<23:16>(v6666)
  t731 = extract<15:8>(v6666)
  t732 = extract<63:56>(v6703)
  t733 = extract<55:48>(v6703)
  t734 = extract<47:40>(v6703)
  t735 = extract<39:32>(v6703)
  t736 = extract<31:24>(v6703)
  t737 = extract<23:16>(v6703)
  t738 = extract<15:8>(v6703)
  t739 = extract<31:0>(v6701)
  t740 = extract<63:56>(v6801)
  t741 = extract<55:48>(v6801)
  t742 = extract<47:40>(v6801)
  t743 = extract<39:32>(v6801)
  t744 = extract<31:24>(v6801)
  t745 = extract<23:16>(v6801)
  t746 = extract<15:8>(v6801)
  t747 = extract<63:56>(v6939)
  t748 = extract<55:48>(v6939)
  t749 = extract<47:40>(v6939)
  t750 = extract<39:32>(v6939)
  t751 = extract<31:24>(v6939)
  t752 = extract<23:16>(v6939)
  t753 = extract<15:8>(v6939)
  t754 = extract<31:0>(v7693)
  t755 = (v7717 & 0xf4f29b0)
  t756 = (v7720 + v7720)
  t757 = -(v7728)
  t758 = extract<31:0>((v7693 + v7738))
  t759 = (v7746 + 0x4f4f29b0)
  t760 = (extract<31:0>(v7693) + 0x4f4f29b0)
  t761 = (v7760 & 0x7fffffff)
  t762 = (v7749 & 0x7fffffff)
  t763 = (v7771 - 0x4f4f29b0)
  t764 = (v7779 - v7771)
  t765 = (extract<31:0>(v7644) * 0xc28e74)
  t766 = (extract<31:0>(v7628) * 0xff8eaf)
  t767 = (v7826 + v7821)
  t768 = (extract<31:0>(v7840) + v7831)
  t769 = extract<63:56>(v7622)
  t770 = extract<55:48>(v7622)
  t771 = extract<47:40>(v7622)
  t772 = extract<39:32>(v7622)
  t773 = extract<31:24>(v7622)
  t774 = extract<23:16>(v7622)
  t775 = extract<15:8>(v7622)
  t776 = (extract<31:0>(v7876) * 0xd0392f)
  t777 = (v7883 + extract<31:0>(v7856))
  t778 = (v7888 + v7847)
  t779 = (v7668 - v7703)
  t780 = (v7710 - v7703)
  t781 = ((extract<31:0>(v7930) + v7897) + zext<?>(v7934))
  t782 = (v7940 << 0x11)
  t783 = (extract<31:0>(v7908) | v7951)
  t784 = (v7940 << 0x12)
  t785 = (extract<31:0>(v7967) | v7976)
  t786 = (v7984 & 0x3e6e59f3)
  t787 = (v7992 + extract<31:0>(v7819))
  t788 = extract<31:0>(v7802)
  t789 = (v8009 - v8000)
  t790 = (v8012 + v7959)
  t791 = (v8023 + 0x5f372cf9)
  t792 = -(v8000)
  t793 = (v8032 & 0x7fffffff)
  t794 = (v7940 >> 0xe)
  t795 = (v7940 >> 0xd)
  t796 = (v7959 + extract<31:0>(v7802))
  t797 = (v8094 & 0x7fffffff)
  t798 = (v8094 + 0x5f372cf9)
  t799 = (v8112 & 0x7fffffff)
  t800 = (v8121 - 0x5f372cf9)
  t801 = (v8057 & 0x7fffffff)
  t802 = (v8068 - v8121)
  t803 = ((((((v8138 == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & ((v8108 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8078)) - (((((~(v8171) & ~(v8175)) == 1) ? 0x1 : 0x0) | ((((~(v7813) & ~(v7817)) == 1) ? 0x1 : 0x0) & ((v8158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8086))) + 0x1)
  t804 = zext<?>(v8226)
  t805 = extract<63:56>(v8237)
  t806 = extract<55:48>(v8237)
  t807 = extract<47:40>(v8237)
  t808 = extract<39:32>(v8237)
  t809 = extract<31:24>(v8237)
  t810 = extract<23:16>(v8237)
  t811 = extract<15:8>(v8237)
  t812 = extract<63:56>(v8383)
  t813 = extract<55:48>(v8383)
  t814 = extract<47:40>(v8383)
  t815 = extract<39:32>(v8383)
  t816 = extract<31:24>(v8383)
  t817 = extract<23:16>(v8383)
  t818 = extract<15:8>(v8383)
  t819 = extract<63:56>(v8628)
  t820 = extract<55:48>(v8628)
  t821 = extract<47:40>(v8628)
  t822 = extract<39:32>(v8628)
  t823 = extract<31:24>(v8628)
  t824 = extract<23:16>(v8628)
  t825 = extract<15:8>(v8628)
  t826 = (v8723 - v8730)
  t827 = (extract<31:0>(v8742) & extract<31:0>(v8670))
  t828 = extract<63:56>(v8745)
  t829 = extract<55:48>(v8745)
  t830 = extract<47:40>(v8745)
  t831 = extract<39:32>(v8745)
  t832 = extract<31:24>(v8744)
  t833 = extract<23:16>(v8744)
  t834 = extract<15:8>(v8744)
  t835 = extract<63:56>(v8882)
  t836 = extract<55:48>(v8882)
  t837 = extract<47:40>(v8882)
  t838 = extract<39:32>(v8882)
  t839 = extract<31:24>(v8882)
  t840 = extract<23:16>(v8882)
  t841 = extract<15:8>(v8882)
  t842 = extract<63:56>(v8962)
  t843 = extract<55:48>(v8962)
  t844 = extract<47:40>(v8962)
  t845 = extract<39:32>(v8962)
  t846 = extract<31:24>(v8962)
  t847 = extract<23:16>(v8962)
  t848 = extract<15:8>(v8962)
  t849 = extract<63:56>(v9100)
  t850 = extract<55:48>(v9100)
  t851 = extract<47:40>(v9100)
  t852 = extract<39:32>(v9100)
  t853 = extract<31:24>(v9100)
  t854 = extract<23:16>(v9100)
  t855 = extract<15:8>(v9100)
  t856 = extract<63:56>(v9193)
  t857 = extract<55:48>(v9193)
  t858 = extract<47:40>(v9193)
  t859 = extract<39:32>(v9193)
  t860 = extract<31:24>(v9193)
  t861 = extract<23:16>(v9193)
  t862 = extract<15:8>(v9193)
  t863 = extract<63:56>(v9239)
  t864 = extract<55:48>(v9239)
  t865 = extract<47:40>(v9239)
  t866 = extract<39:32>(v9239)
  t867 = extract<31:24>(v9239)
  t868 = extract<23:16>(v9239)
  t869 = extract<15:8>(v9239)
  t870 = (v9571 - v9578)
  t871 = extract<63:56>(v9668)
  t872 = extract<55:48>(v9668)
  t873 = extract<47:40>(v9668)
  t874 = extract<39:32>(v9668)
  t875 = extract<31:24>(v9668)
  t876 = extract<23:16>(v9668)
  t877 = extract<15:8>(v9668)
  t878 = extract<63:56>(v9293)
  t879 = extract<55:48>(v9293)
  t880 = extract<47:40>(v9293)
  t881 = extract<39:32>(v9293)
  t882 = extract<31:24>(v9293)
  t883 = extract<23:16>(v9293)
  t884 = extract<15:8>(v9293)
  t885 = extract<63:56>(v10001)
  t886 = extract<55:48>(v10001)
  t887 = extract<47:40>(v10001)
  t888 = extract<39:32>(v10001)
  t889 = extract<31:24>(v10001)
  t890 = extract<23:16>(v10001)
  t891 = extract<15:8>(v10001)
  t892 = extract<63:56>(v10016)
  t893 = extract<55:48>(v10016)
  t894 = extract<47:40>(v10016)
  t895 = extract<39:32>(v10016)
  t896 = extract<31:24>(v10016)
  t897 = extract<23:16>(v10016)
  t898 = extract<15:8>(v10016)
  t899 = extract<63:56>(v10029)
  t900 = extract<55:48>(v10029)
  t901 = extract<47:40>(v10029)
  t902 = extract<39:32>(v10029)
  t903 = extract<31:24>(v10029)
  t904 = extract<23:16>(v10029)
  t905 = extract<15:8>(v10029)
  t906 = extract<63:56>(v10042)
  t907 = extract<55:48>(v10042)
  t908 = extract<47:40>(v10042)
  t909 = extract<39:32>(v10042)
  t910 = extract<31:24>(v10042)
  t911 = extract<23:16>(v10042)
  t912 = extract<15:8>(v10042)
  t913 = extract<63:56>(v10055)
  t914 = extract<55:48>(v10055)
  t915 = extract<47:40>(v10055)
  t916 = extract<39:32>(v10055)
  t917 = extract<31:24>(v10055)
  t918 = extract<23:16>(v10055)
  t919 = extract<15:8>(v10055)
  t920 = (v10170 - v10177)
  t921 = extract<63:56>(v10256)
  t922 = extract<55:48>(v10256)
  t923 = extract<47:40>(v10256)
  t924 = extract<39:32>(v10256)
  t925 = extract<31:24>(v10256)
  t926 = extract<23:16>(v10256)
  t927 = extract<15:8>(v10256)
  t928 = extract<63:56>(v10348)
  t929 = extract<55:48>(v10348)
  t930 = extract<47:40>(v10348)
  t931 = extract<39:32>(v10348)
  t932 = extract<31:24>(v10348)
  t933 = extract<23:16>(v10348)
  t934 = extract<15:8>(v10348)
  t935 = extract<63:56>(v10830)
  t936 = extract<55:48>(v10830)
  t937 = extract<47:40>(v10830)
  t938 = extract<39:32>(v10830)
  t939 = extract<31:24>(v10830)
  t940 = extract<23:16>(v10830)
  t941 = extract<15:8>(v10830)
  t942 = extract<63:56>(v10662)
  t943 = extract<55:48>(v10662)
  t944 = extract<47:40>(v10662)
  t945 = extract<39:32>(v10662)
  t946 = extract<31:24>(v10662)
  t947 = extract<23:16>(v10662)
  t948 = extract<15:8>(v10662)
  t949 = ((((v10826 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb)
  t950 = zext<?>(v10897)
  t951 = extract<31:0>(v10970)
  t952 = (extract<31:0>(v10970) + zext<?>(v10998))
  t953 = (v10961 - v11013)
  t954 = (v11004 - (v10988 + zext<?>(v11022)))
  t955 = extract<31:0>(v11082)
  t956 = (extract<31:0>(v11082) + zext<?>(v11101))
  t957 = (v11064 - v11116)
  t958 = (v11107 - (v11091 + zext<?>(v11125)))
  t959 = extract<63:56>(v10789)
  t960 = extract<55:48>(v10789)
  t961 = extract<47:40>(v10789)
  t962 = extract<39:32>(v10789)
  t963 = extract<31:24>(v10789)
  t964 = extract<23:16>(v10789)
  t965 = extract<15:8>(v10789)
  t966 = extract<31:0>(v11228)
  t967 = (v11214 - v11262)
  t968 = (v11253 - (v11237 + zext<?>(v11271)))
  t969 = extract<63:56>(v10921)
  t970 = extract<55:48>(v10921)
  t971 = extract<47:40>(v10921)
  t972 = extract<39:32>(v10921)
  t973 = extract<31:24>(v10921)
  t974 = extract<23:16>(v10921)
  t975 = extract<15:8>(v10921)
  t976 = extract<63:56>(v11341)
  t977 = extract<55:48>(v11341)
  t978 = extract<47:40>(v11341)
  t979 = extract<39:32>(v11341)
  t980 = extract<31:24>(v11341)
  t981 = extract<23:16>(v11341)
  t982 = extract<15:8>(v11341)
  t983 = extract<63:56>(v11577)
  t984 = extract<55:48>(v11577)
  t985 = extract<47:40>(v11577)
  t986 = extract<39:32>(v11577)
  t987 = extract<31:24>(v11577)
  t988 = extract<23:16>(v11577)
  t989 = extract<15:8>(v11577)
  t990 = extract<63:56>(v11621)
  t991 = extract<55:48>(v11621)
  t992 = extract<47:40>(v11621)
  t993 = extract<39:32>(v11621)
  t994 = extract<31:24>(v11621)
  t995 = extract<23:16>(v11621)
  t996 = extract<15:8>(v11621)
  t997 = extract<63:56>(v11636)
  t998 = extract<55:48>(v11636)
  t999 = extract<47:40>(v11636)
  t1000 = extract<39:32>(v11636)
  t1001 = extract<31:24>(v11636)
  t1002 = extract<23:16>(v11636)
  t1003 = extract<15:8>(v11636)
  t1004 = (0xfb & v8744)
  t1005 = (0xfb & v11659)
  t1006 = (v11689 & 0x1)
  t1007 = extract<63:56>(v11730)
  t1008 = extract<55:48>(v11730)
  t1009 = extract<47:40>(v11730)
  t1010 = extract<39:32>(v11730)
  t1011 = extract<31:24>(v11730)
  t1012 = extract<23:16>(v11730)
  t1013 = extract<15:8>(v11730)
  t1014 = extract<63:56>(v11880)
  t1015 = extract<55:48>(v11880)
  t1016 = extract<47:40>(v11880)
  t1017 = extract<39:32>(v11880)
  t1018 = extract<31:24>(v11880)
  t1019 = extract<23:16>(v11880)
  t1020 = extract<15:8>(v11880)
  t1021 = extract<63:56>(v12103)
  t1022 = extract<55:48>(v12103)
  t1023 = extract<47:40>(v12103)
  t1024 = extract<39:32>(v12103)
  t1025 = extract<31:24>(v12103)
  t1026 = extract<23:16>(v12103)
  t1027 = extract<15:8>(v12103)
  t1028 = extract<63:56>(v12111)
  t1029 = extract<55:48>(v12111)
  t1030 = extract<47:40>(v12111)
  t1031 = extract<39:32>(v12111)
  t1032 = extract<31:24>(v12111)
  t1033 = extract<23:16>(v12111)
  t1034 = extract<15:8>(v12111)
  t1035 = extract<63:56>(v12143)
  t1036 = extract<55:48>(v12143)
  t1037 = extract<47:40>(v12143)
  t1038 = extract<39:32>(v12143)
  t1039 = extract<31:24>(v12143)
  t1040 = extract<23:16>(v12143)
  t1041 = extract<15:8>(v12143)
  t1042 = extract<63:56>(v12141)
  t1043 = extract<55:48>(v12141)
  t1044 = extract<47:40>(v12141)
  t1045 = extract<39:32>(v12141)
  t1046 = extract<31:24>(v12141)
  t1047 = extract<23:16>(v12141)
  t1048 = extract<15:8>(v12141)
  t1049 = extract<7:0>(v12289)
  t1050 = (0x2 * extract<7:0>(v12289))
  t1051 = (0x3 * extract<7:0>(v12289))
  t1052 = (0x4 * extract<7:0>(v12289))
  t1053 = (0x5 * extract<7:0>(v12289))
  t1054 = (0x6 * extract<7:0>(v12289))
  t1055 = (0x7 * extract<7:0>(v12289))
  t1056 = (0x8 * extract<7:0>(v12289))
  t1057 = (0x9 * extract<7:0>(v12289))
  t1058 = (0xa * extract<7:0>(v12289))
  t1059 = (0xb * extract<7:0>(v12289))
  t1060 = (0xc * extract<7:0>(v12289))
  t1061 = (0xd * extract<7:0>(v12289))
  t1062 = (0xe * extract<7:0>(v12289))
  t1063 = (0xf * extract<7:0>(v12289))
  t1064 = (0x10 * extract<7:0>(v12289))
  t1065 = (0x11 * extract<7:0>(v12289))
  t1066 = (0x12 * extract<7:0>(v12289))
  t1067 = (0x13 * extract<7:0>(v12289))
  t1068 = (0x14 * extract<7:0>(v12289))
  t1069 = (0x15 * extract<7:0>(v12289))
  t1070 = (0x16 * extract<7:0>(v12289))
  t1071 = (0x17 * extract<7:0>(v12289))
  t1072 = (0x18 * extract<7:0>(v12289))
  t1073 = (0x19 * extract<7:0>(v12289))
  t1074 = (0x1a * extract<7:0>(v12289))
  t1075 = (0x1b * extract<7:0>(v12289))
  t1076 = (0x1c * extract<7:0>(v12289))
  t1077 = (0x1d * extract<7:0>(v12289))
  t1078 = (0x1e * extract<7:0>(v12289))
  t1079 = (0x1f * extract<7:0>(v12289))
  t1080 = (0x20 * extract<7:0>(v12289))
  t1081 = (0x21 * extract<7:0>(v12289))
  t1082 = (0x22 * extract<7:0>(v12289))
  t1083 = (0x23 * extract<7:0>(v12289))
  t1084 = (0x24 * extract<7:0>(v12289))
  t1085 = (0x25 * extract<7:0>(v12289))
  t1086 = (0x26 * extract<7:0>(v12289))
  t1087 = (0x27 * extract<7:0>(v12289))
  t1088 = (0x28 * extract<7:0>(v12289))
  t1089 = (0x29 * extract<7:0>(v12289))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402222cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410aab85: mov rbp, rsp
    rbp = v2770;

    // 0x1410aab8f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1410aab97: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1410aabd6: mov r8, rsi
    r8 = v2852;

    // 0x1410aabec: mov rbx, rsi
    rbx = v2873;

    // 0x1410aac0a: mov rdx, rsi
    rdx = v2905;

    // 0x1410aac0d: or rdx, r8
    rdx = v2854;

    // 0x1410aac10: mov r11, r8
    r11 = v2854;

    // 0x1410aac25: mov rsi, rax
    rsi = v2942;

    // 0x1410aac38: imul r10, rdx
    r10 = v2973;

    // 0x1410aaca2: imul rdx, rbx
    rdx = v3074;

    // 0x1410aacbf: mov rbx, rsi
    rbx = v3120;

    // 0x1410aacc2: imul rcx, r11
    rcx = v3104;

    // 0x1410aacc6: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1410aacce: mov rdi, r11
    rdi = v3134;

    // 0x1410aacdf: mov rax, rdi
    rax = v3138;

    // 0x1410aace5: mov rsi, rax
    rsi = v3149;

    // 0x1410aad20: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1410aad25: add rdi, r8
    rdi = t1;

    // 0x1410aad2f: add r8, qword ptr [r12 + 0xe8]
    r8 = t2;

    // 0x1410aad3e: add rax, rsi
    rax = v3154;

    // 0x1410aad6b: mov r14, rax
    r14 = v3279;

    // 0x1410aad72: mov rdi, rax
    rdi = v3279;

    // 0x1410aadbc: mov r15, rax
    r15 = v3279;

    // 0x1410aadf3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x1410aadfb: mov r11, qword ptr [rbp - 0x80]
    r11 = v2673;

    // 0x1410aadff: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x1410aae09: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x1410aae11: mov rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x1410aae1c: mov r13, qword ptr [r11 + 0xc0]
    r13 = v2390;

    // 0x1410aae23: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x1410aae31: mov rdx, qword ptr [r11 + 0x158]
    rdx = v2059;

    // 0x1410aae38: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1410aae46: mov r14, qword ptr [rbp - 0x70]
    r14 = v3006;

    // 0x1410aae86: mov r8, qword ptr [rbp - 0x78]
    r8 = v3134;

    // 0x1410aae9c: mov rdi, r8
    rdi = v3776;

    // 0x1410aae9f: mov r15, r8
    r15 = v3776;

    // 0x1410aaeac: add rsi, rax
    rsi = v3806;

    // 0x1410aaeb9: add rax, rsi
    rax = v3810;

    // 0x1410aaed0: add rcx, rax
    rcx = v3854;

    // 0x1410aaed3: mov rdi, rcx
    rdi = v3856;

    // 0x1410aaed6: sub rcx, rsi
    rcx = v3856;

    // 0x1410aaee3: mov r8, rax
    r8 = v3829;

    // 0x1410aaeec: mov r9, rax
    r9 = v3829;

    // 0x1410aaf1a: mov rsi, r9
    rsi = v3969;

    // 0x1410aaf27: mov rdi, qword ptr [rbp - 8]
    rdi = v2794;

    // 0x1410aaf5d: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4039;

    // 0x1410aaf65: mov r11, rsi
    r11 = v4062;

    // 0x1410aaf78: mov rsi, rdi
    rsi = v3980;

    // 0x1410aaf83: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x1410aaf9b: mov r9, rdx
    r9 = v3647;

    // 0x1410aaf9e: xor r9, r8
    r9 = t3;

    // 0x1410aafa1: imul r9, r8
    r9 = t4;

    // 0x1410aafa5: mov rcx, r9
    rcx = v4130;

    // 0x1410aafa8: shr rcx, 0x3c
    rcx = t5;

    // 0x1410aafac: mov rdi, r9
    rdi = v4130;

    // 0x1410aafaf: shr rdi, 0x20
    rdi = t6;

    // 0x1410aafb3: shr rdi, cl
    rdi = t7;

    // 0x1410aafb9: add r10, rax
    r10 = v4159;

    // 0x1410aafc0: xor rdi, r9
    rdi = t8;

    // 0x1410aafc3: imul rdi, r8
    rdi = t9;

    // 0x1410aafd1: mov r8, rdx
    r8 = v3647;

    // 0x1410aafd4: xor r8, rax
    r8 = t10;

    // 0x1410aafd7: imul r8, rax
    r8 = t11;

    // 0x1410aafdb: mov rcx, r8
    rcx = v4208;

    // 0x1410aafde: shr rcx, 0x3c
    rcx = t12;

    // 0x1410aafe2: mov r9, r8
    r9 = v4208;

    // 0x1410aafe5: shr r9, 0x20
    r9 = t13;

    // 0x1410aafe9: shr r9, cl
    r9 = t14;

    // 0x1410aafec: xor r9, r8
    r9 = t15;

    // 0x1410aafef: imul r9, rax
    r9 = t16;

    // 0x1410aaff3: xor r9, rdi
    r9 = t17;

    // 0x1410ab000: mov r14, rdx
    r14 = v3647;

    // 0x1410ab003: xor r14, rbx
    r14 = t18;

    // 0x1410ab006: imul r14, rbx
    r14 = t19;

    // 0x1410ab00a: mov rcx, r14
    rcx = v4266;

    // 0x1410ab00d: shr rcx, 0x3c
    rcx = t20;

    // 0x1410ab011: mov r8, r14
    r8 = v4266;

    // 0x1410ab014: shr r8, 0x20
    r8 = t21;

    // 0x1410ab018: shr r8, cl
    r8 = t22;

    // 0x1410ab025: add r10, r9
    r10 = t23;

    // 0x1410ab028: xor r8, r14
    r8 = t24;

    // 0x1410ab02b: imul r8, rbx
    r8 = t25;

    // 0x1410ab02f: xor r8, rdi
    r8 = t26;

    // 0x1410ab03c: mov rbx, rdx
    rbx = v3647;

    // 0x1410ab03f: xor rbx, r9
    rbx = t27;

    // 0x1410ab042: imul rbx, r9
    rbx = t28;

    // 0x1410ab046: mov rcx, rbx
    rcx = v4334;

    // 0x1410ab049: shr rcx, 0x3c
    rcx = t29;

    // 0x1410ab04d: mov r14, rbx
    r14 = v4334;

    // 0x1410ab050: shr r14, 0x20
    r14 = t30;

    // 0x1410ab054: shr r14, cl
    r14 = t31;

    // 0x1410ab061: xor rcx, r8
    rcx = t32;

    // 0x1410ab064: xor r14, rbx
    r14 = t33;

    // 0x1410ab067: imul r14, r9
    r14 = t34;

    // 0x1410ab06b: xor r14, rdi
    r14 = t35;

    // 0x1410ab078: xor r8, r14
    r8 = t36;

    // 0x1410ab088: or r8, rcx
    r8 = t37;

    // 0x1410ab08b: sete bl
    rbx = t38;

    // 0x1410ab098: xor rdx, r8
    rdx = t39;

    // 0x1410ab09b: imul rdx, r8
    rdx = t40;

    // 0x1410ab09f: mov rcx, rdx
    rcx = v4441;

    // 0x1410ab0a2: shr rcx, 0x3c
    rcx = t41;

    // 0x1410ab0a6: mov r14, rdx
    r14 = v4441;

    // 0x1410ab0a9: shr r14, 0x20
    r14 = t42;

    // 0x1410ab0ad: shr r14, cl
    r14 = t43;

    // 0x1410ab0b0: xor r14, rdx
    r14 = t44;

    // 0x1410ab0b3: imul r14, r8
    r14 = t45;

    // 0x1410ab0b7: xor r14, rdi
    r14 = t46;

    // 0x1410ab0cc: sete al
    rax = t47;

    // 0x1410ab0cf: and eax, ebx
    rax = t48;

    // 0x1410ab0df: mov rbx, r15
    rbx = v3797;

    // 0x1410ab0e2: xor rbx, r8
    rbx = v4521;

    // 0x1410ab0e9: mov rcx, rbx
    rcx = v4532;

    // 0x1410ab0f0: mov rdi, rbx
    rdi = v4532;

    // 0x1410ab104: mov r12, r15
    r12 = v3797;

    // 0x1410ab107: xor r15, r14
    r15 = v4561;

    // 0x1410ab10e: mov rcx, r15
    rcx = v4572;

    // 0x1410ab115: mov rdx, r15
    rdx = v4572;

    // 0x1410ab147: mov rbx, r12
    rbx = v4563;

    // 0x1410ab14a: xor rbx, rdi
    rbx = v4639;

    // 0x1410ab151: mov rcx, rbx
    rcx = v4650;

    // 0x1410ab158: mov r14, rbx
    r14 = v4650;

    // 0x1410ab179: imul r10, rax
    r10 = t49;

    // 0x1410ab17d: mov rax, qword ptr [rbp - 0x10]
    rax = v2873;

    // 0x1410ab194: sub rbx, r10
    rbx = t50;

    // 0x1410ab197: imul rbx, rsi
    rbx = v4732;

    // 0x1410ab1ac: mov r14, r12
    r14 = v4563;

    // 0x1410ab1af: xor r14, r8
    r14 = v4753;

    // 0x1410ab1b6: mov rcx, r14
    rcx = v4764;

    // 0x1410ab1bd: mov r15, r14
    r15 = v4764;

    // 0x1410ab1d1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3156;

    // 0x1410ab201: mov r8, rsi
    r8 = v4849;

    // 0x1410ab212: mov rdi, r12
    rdi = v4563;

    // 0x1410ab215: xor rdi, rsi
    rdi = v4869;

    // 0x1410ab21c: mov rcx, rdi
    rcx = v4880;

    // 0x1410ab223: mov rax, rdi
    rax = v4880;

    // 0x1410ab23b: add rbx, r10
    rbx = t51;

    // 0x1410ab23e: sub rax, rbx
    rax = t52;

    // 0x1410ab24b: add r11, rax
    r11 = t53;

    // 0x1410ab258: mov rsi, r12
    rsi = v4563;

    // 0x1410ab25b: xor rsi, rdx
    rsi = v4964;

    // 0x1410ab262: mov rcx, rsi
    rcx = v4975;

    // 0x1410ab269: mov rax, rsi
    rax = v4975;

    // 0x1410ab277: add r11, rbx
    r11 = v4938;

    // 0x1410ab28b: mov rsi, r12
    rsi = v4563;

    // 0x1410ab28e: xor rsi, rdx
    rsi = v5027;

    // 0x1410ab295: mov rcx, rsi
    rcx = v5038;

    // 0x1410ab29c: mov r8, rsi
    r8 = v5038;

    // 0x1410ab2ba: mov rsi, r12
    rsi = v4563;

    // 0x1410ab2bd: xor rsi, rdx
    rsi = v5085;

    // 0x1410ab2c4: mov rcx, rsi
    rcx = v5096;

    // 0x1410ab2cb: mov rdi, rsi
    rdi = v5096;

    // 0x1410ab2f9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2854;

    // 0x1410ab30d: sub rsi, r11
    rsi = t54;

    // 0x1410ab317: mov r13, rsi
    r13 = v5174;

    // 0x1410ab31a: imul r13, rax
    r13 = v5195;

    // 0x1410ab32e: mov rax, r12
    rax = v4563;

    // 0x1410ab331: mov rbx, r12
    rbx = v4563;

    // 0x1410ab334: xor rbx, rdi
    rbx = v5210;

    // 0x1410ab33b: mov rcx, rbx
    rcx = v5223;

    // 0x1410ab342: mov r12, rbx
    r12 = v5223;

    // 0x1410ab356: mov r10, qword ptr [rbp - 0x40]
    r10 = v4167;

    // 0x1410ab394: mov r9, rax
    r9 = v5212;

    // 0x1410ab397: xor r9, rdi
    r9 = v5319;

    // 0x1410ab39e: mov rcx, r9
    rcx = v5330;

    // 0x1410ab3a5: mov rdx, r9
    rdx = v5330;

    // 0x1410ab3b9: mov rcx, rdx
    rcx = v5370;

    // 0x1410ab3bc: sub rcx, r11
    rcx = t55;

    // 0x1410ab3bf: sub rcx, r13
    rcx = t56;

    // 0x1410ab3cc: add r9, rcx
    r9 = t57;

    // 0x1410ab3d9: mov r14, qword ptr [rbp - 0x50]
    r14 = v3619;

    // 0x1410ab3dd: mov r8, r14
    r8 = v5407;

    // 0x1410ab3e0: xor r8, rdi
    r8 = t58;

    // 0x1410ab3e3: imul r8, rdi
    r8 = t59;

    // 0x1410ab3e7: mov rcx, r8
    rcx = v5418;

    // 0x1410ab3ea: shr rcx, 0x3c
    rcx = t60;

    // 0x1410ab3ee: mov r10, r8
    r10 = v5418;

    // 0x1410ab3f1: shr r10, 0x20
    r10 = t61;

    // 0x1410ab3f5: shr r10, cl
    r10 = t62;

    // 0x1410ab3f8: xor r10, r8
    r10 = t63;

    // 0x1410ab405: mov r12, r14
    r12 = v5407;

    // 0x1410ab408: xor r12, rbx
    r12 = t64;

    // 0x1410ab40b: imul r12, rbx
    r12 = t65;

    // 0x1410ab40f: mov rcx, r12
    rcx = v5465;

    // 0x1410ab412: shr rcx, 0x3c
    rcx = t66;

    // 0x1410ab416: mov r8, r12
    r8 = v5465;

    // 0x1410ab419: shr r8, 0x20
    r8 = t67;

    // 0x1410ab41d: shr r8, cl
    r8 = t68;

    // 0x1410ab420: imul r10, rdi
    r10 = t69;

    // 0x1410ab424: xor r8, r12
    r8 = t70;

    // 0x1410ab427: imul r8, rbx
    r8 = t71;

    // 0x1410ab42b: xor r10, r8
    r10 = t72;

    // 0x1410ab438: mov rbx, r14
    rbx = v5407;

    // 0x1410ab43b: xor rbx, rdi
    rbx = t73;

    // 0x1410ab43e: imul rbx, rdi
    rbx = t74;

    // 0x1410ab442: mov rcx, rbx
    rcx = v5527;

    // 0x1410ab445: shr rcx, 0x3c
    rcx = t75;

    // 0x1410ab449: mov r12, rbx
    r12 = v5527;

    // 0x1410ab44c: shr r12, 0x20
    r12 = t76;

    // 0x1410ab450: shr r12, cl
    r12 = t77;

    // 0x1410ab45d: xor rcx, r10
    rcx = t78;

    // 0x1410ab460: xor r12, rbx
    r12 = t79;

    // 0x1410ab463: imul r12, rdi
    r12 = t80;

    // 0x1410ab467: xor r12, r8
    r12 = t81;

    // 0x1410ab474: xor r10, r12
    r10 = t82;

    // 0x1410ab477: or r10, rcx
    r10 = t83;

    // 0x1410ab484: mov rbx, r14
    rbx = v5407;

    // 0x1410ab487: xor rbx, rdi
    rbx = t84;

    // 0x1410ab48a: imul rbx, rdi
    rbx = t85;

    // 0x1410ab48e: mov rcx, rbx
    rcx = v5610;

    // 0x1410ab491: shr rcx, 0x3c
    rcx = t86;

    // 0x1410ab495: mov r12, rbx
    r12 = v5610;

    // 0x1410ab498: shr r12, 0x20
    r12 = t87;

    // 0x1410ab49c: shr r12, cl
    r12 = t88;

    // 0x1410ab49f: xor r12, rbx
    r12 = t89;

    // 0x1410ab4a2: imul r12, rdi
    r12 = t90;

    // 0x1410ab4a6: xor r12, r8
    r12 = t91;

    // 0x1410ab4b3: xor rcx, r12
    rcx = t92;

    // 0x1410ab4bb: mov rax, qword ptr [rbp - 0x48]
    rax = v4091;

    // 0x1410ab4c1: mov r15, qword ptr [rbp - 8]
    r15 = v2794;

    // 0x1410ab4c8: sub rsi, r13
    rsi = t93;

    // 0x1410ab4cb: sub rsi, r9
    rsi = v5683;

    // 0x1410ab4db: or rcx, r10
    rcx = t94;

    // 0x1410ab4de: sete dil
    rdi = t95;

    // 0x1410ab4ee: mov rbx, r14
    rbx = v5407;

    // 0x1410ab4f1: xor rbx, rdi
    rbx = t96;

    // 0x1410ab4f4: imul rbx, rdi
    rbx = t97;

    // 0x1410ab4f8: mov rcx, rbx
    rcx = v5750;

    // 0x1410ab4fb: shr rcx, 0x3c
    rcx = t98;

    // 0x1410ab4ff: mov r10, rbx
    r10 = v5750;

    // 0x1410ab502: shr r10, 0x20
    r10 = t99;

    // 0x1410ab506: shr r10, cl
    r10 = t100;

    // 0x1410ab509: xor r10, rbx
    r10 = t101;

    // 0x1410ab50c: imul r10, rdi
    r10 = t102;

    // 0x1410ab510: xor r10, r8
    r10 = t103;

    // 0x1410ab513: mov rcx, r10
    rcx = v5790;

    // 0x1410ab516: sub rcx, r11
    rcx = t104;

    // 0x1410ab519: sub rcx, r13
    rcx = t105;

    // 0x1410ab51c: sub rcx, r9
    rcx = v5807;

    // 0x1410ab51f: sub rcx, rsi
    rcx = v5815;

    // 0x1410ab52c: add rdi, rcx
    rdi = t106;

    // 0x1410ab52f: add r11, qword ptr [rbp - 0x88]
    r11 = t107;

    // 0x1410ab536: add r11, r13
    r11 = t108;

    // 0x1410ab539: add r11, r9
    r11 = v5849;

    // 0x1410ab53c: add r11, rsi
    r11 = v5857;

    // 0x1410ab543: mov rbx, rax
    rbx = v5732;

    // 0x1410ab546: add r11, rdi
    r11 = v5865;

    // 0x1410ab549: mov r8, r11
    r8 = v5879;

    // 0x1410ab559: mov rax, qword ptr [rbp - 0x58]
    rax = v3606;

    // 0x1410ab55d: sub rax, qword ptr [rbp - 0x18]
    rax = t109;

    // 0x1410ab561: sub rax, r12
    rax = t110;

    // 0x1410ab56e: add rdi, rax
    rdi = t111;

    // 0x1410ab578: mov r9, qword ptr [rbp - 0x68]
    r9 = v4503;

    // 0x1410ab57c: mov rcx, r9
    rcx = v5937;

    // 0x1410ab57f: imul rcx, rdi
    rcx = t112;

    // 0x1410ab594: mov rsi, r15
    rsi = v5674;

    // 0x1410ab59a: sub rax, rcx
    rax = t113;

    // 0x1410ab5a7: add rcx, rax
    rcx = t114;

    // 0x1410ab5b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4920;

    // 0x1410ab5bf: mov rax, qword ptr [rbp - 0x28]
    rax = v5182;

    // 0x1410ab5c3: imul rdi, rax
    rdi = v6008;

    // 0x1410ab5da: mov r15, qword ptr [rbp - 0x20]
    r15 = v5301;

    // 0x1410ab5f3: sub rdx, r11
    rdx = v6067;

    // 0x1410ab5f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5699;

    // 0x1410ab602: sub r10, rdi
    r10 = t115;

    // 0x1410ab605: sub r10, r11
    r10 = v6100;

    // 0x1410ab608: sub r10, rdx
    r10 = v6108;

    // 0x1410ab615: add r11, r10
    r11 = t116;

    // 0x1410ab618: mov rdx, rbx
    rdx = v5877;

    // 0x1410ab626: or rdx, rcx
    rdx = v6083;

    // 0x1410ab633: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2905;

    // 0x1410ab637: or rbx, rsi
    rbx = v6164;

    // 0x1410ab63a: or rsi, qword ptr [rbp - 0x30]
    rsi = v2822;

    // 0x1410ab648: imul r10, r9
    r10 = t117;

    // 0x1410ab656: lea rcx, [r8 + r13]
    rcx = t118;

    // 0x1410ab65a: add rcx, 0x8799f
    rcx = t119;

    // 0x1410ab665: mov rcx, rax
    rcx = v6016;

    // 0x1410ab668: mov r11, rax
    r11 = v6016;

    // 0x1410ab66b: mov r9, qword ptr [rbp - 0x10]
    r9 = v4849;

    // 0x1410ab66f: or rcx, r9
    rcx = v6216;

    // 0x1410ab67c: add rax, r10
    rax = t120;

    // 0x1410ab67f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4712;

    // 0x1410ab686: imul rax, r8
    rax = v6231;

    // 0x1410ab68e: sub r10, rax
    r10 = t121;

    // 0x1410ab69b: lea rax, [r10 + r14]
    rax = t122;

    // 0x1410ab69f: imul rax, rcx
    rax = v6266;

    // 0x1410ab6a7: sub r10, rax
    r10 = t123;

    // 0x1410ab6aa: add r13, r10
    r13 = t124;

    // 0x1410ab6b1: sub r10, r13
    r10 = v6283;

    // 0x1410ab6b4: add r10, r14
    r10 = t125;

    // 0x1410ab6b7: or rbx, r11
    rbx = v6218;

    // 0x1410ab6ba: or rbx, r9
    rbx = v6319;

    // 0x1410ab6bd: or rbx, rdx
    rbx = v6326;

    // 0x1410ab6c0: mov r11, r15
    r11 = v6048;

    // 0x1410ab6c3: or r15, rdx
    r15 = v6151;

    // 0x1410ab6c6: or rsi, r11
    rsi = v6340;

    // 0x1410ab6c9: or rsi, rdx
    rsi = v6151;

    // 0x1410ab6d0: mov r9, rdx
    r9 = v6151;

    // 0x1410ab6d3: or r9, rcx
    r9 = v6222;

    // 0x1410ab6d6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5941;

    // 0x1410ab6da: mov rax, qword ptr [rbp - 0x90]
    rax = v5918;

    // 0x1410ab6e1: sub rax, rcx
    rax = t126;

    // 0x1410ab6e8: add r12, rcx
    r12 = t127;

    // 0x1410ab6eb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5985;

    // 0x1410ab6ef: imul rcx, r8
    rcx = v6404;

    // 0x1410ab6f3: sub rax, rcx
    rax = t128;

    // 0x1410ab6f6: add r12, rcx
    r12 = t129;

    // 0x1410ab703: add rcx, r12
    rcx = t130;

    // 0x1410ab706: or r9, r11
    r9 = v6369;

    // 0x1410ab709: imul rax, r9
    rax = v6410;

    // 0x1410ab70d: add rcx, rax
    rcx = t131;

    // 0x1410ab710: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1410ab714: mov rax, qword ptr [rbp - 8]
    rax = v6197;

    // 0x1410ab721: or rbx, r11
    rbx = v6333;

    // 0x1410ab724: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3241;

    // 0x1410ab72b: imul r14, rbx
    r14 = v6488;

    // 0x1410ab72f: mov rax, qword ptr [rbp - 0x70]
    rax = v3006;

    // 0x1410ab733: add r14, rax
    r14 = t132;

    // 0x1410ab73b: imul rbx, qword ptr [rbp - 0xd0]
    rbx = v3260;

    // 0x1410ab743: add rbx, rax
    rbx = t133;

    // 0x1410ab758: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3134;

    // 0x1410ab760: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3769;

    // 0x1410ab76a: mov r14, rbx
    r14 = v6548;

    // 0x1410ab76d: imul r14, qword ptr [rbp - 0x68]
    r14 = t134;

    // 0x1410ab772: mov rax, qword ptr [rbp - 0xb0]
    rax = v4039;

    // 0x1410ab779: sub rax, r14
    rax = t135;

    // 0x1410ab77c: imul rax, r8
    rax = v6564;

    // 0x1410ab780: mov r11, r8
    r11 = v6239;

    // 0x1410ab783: add rax, r14
    rax = t136;

    // 0x1410ab786: sub rbx, rax
    rbx = t137;

    // 0x1410ab789: sub rcx, rax
    rcx = t138;

    // 0x1410ab78c: lea r14, [rax + rdx]
    r14 = t139;

    // 0x1410ab790: sub rcx, rdx
    rcx = t140;

    // 0x1410ab793: mov rax, qword ptr [rbp - 0x10]
    rax = v4849;

    // 0x1410ab79b: sub rcx, rax
    rcx = v6604;

    // 0x1410ab79e: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6618;

    // 0x1410ab7a3: add r14, rax
    r14 = v6602;

    // 0x1410ab7a6: sub rbx, rax
    rbx = v6586;

    // 0x1410ab7a9: add r14, rcx
    r14 = t141;

    // 0x1410ab7ac: sub rbx, rcx
    rbx = t142;

    // 0x1410ab7b3: add rbx, r14
    rbx = v6646;

    // 0x1410ab7d6: add rsi, rcx
    rsi = v6691;

    // 0x1410ab7d9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3634;

    // 0x1410ab7e0: imul rsi, r8
    rsi = t143;

    // 0x1410ab7f6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4503;

    // 0x1410ab7fa: imul rcx, rsi
    rcx = t144;

    // 0x1410ab7fe: mov r8d, r8d
    r8 = t145;

    // 0x1410ab801: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3649;

    // 0x1410ab808: sub r14, r8
    r14 = t146;

    // 0x1410ab80b: imul rsi, r14
    rsi = t147;

    // 0x1410ab80f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3006;

    // 0x1410ab813: sub rbx, r8
    rbx = t148;

    // 0x1410ab816: sub rbx, rsi
    rbx = t149;

    // 0x1410ab819: imul rbx, r11
    rbx = v6753;

    // 0x1410ab81d: add r8, rsi
    r8 = t150;

    // 0x1410ab820: sub r14, rsi
    r14 = t151;

    // 0x1410ab823: add r8, rbx
    r8 = t152;

    // 0x1410ab826: sub r14, rbx
    r14 = t153;

    // 0x1410ab829: imul r14, r9
    r14 = v6789;

    // 0x1410ab82d: add r14, r8
    r14 = t154;

    // 0x1410ab83f: add rdi, qword ptr [rbp - 0x48]
    rdi = v6820;

    // 0x1410ab843: add rdi, qword ptr [rbp - 0x38]
    rdi = v6828;

    // 0x1410ab854: add rdx, qword ptr [rbp - 0x98]
    rdx = v6846;

    // 0x1410ab863: add rcx, qword ptr [rbp - 0x18]
    rcx = t155;

    // 0x1410ab867: add rcx, qword ptr [rbp - 0x30]
    rcx = t156;

    // 0x1410ab86b: add rcx, qword ptr [rbp - 0x60]
    rcx = t157;

    // 0x1410ab86f: add rcx, r13
    rcx = v6889;

    // 0x1410ab872: add rcx, r10
    rcx = v6897;

    // 0x1410ab87f: add rax, rcx
    rax = t158;

    // 0x1410ab882: add rax, qword ptr [rbp - 8]
    rax = t159;

    // 0x1410ab88d: pop rbp
    rbp = v2057;

    // 0x1410fbf07: mov rbp, rsp
    rbp = v6944;

    // 0x1410fbf11: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410fbf19: mov r11, qword ptr [r12 + 0x198]
    r11 = v6854;

    // 0x1410fbf73: mov rbx, rdi
    rbx = v7010;

    // 0x1410fbf93: mov rdi, rdx
    rdi = v6966;

    // 0x1410fbf96: add r8, rcx
    r8 = v6972;

    // 0x1410fbf99: mov rdx, rax
    rdx = v7066;

    // 0x1410fbfb0: mov r10, rsi
    r10 = v7062;

    // 0x1410fbfd7: mov r9, rsi
    r9 = v7141;

    // 0x1410fbfea: sub rdx, rcx
    rdx = v7154;

    // 0x1410fc008: add r8, rcx
    r8 = v7184;

    // 0x1410fc00b: add r8, rsi
    r8 = v7203;

    // 0x1410fc040: add rcx, rdx
    rcx = v7232;

    // 0x1410fc075: add r8, rdx
    r8 = v7280;

    // 0x1410fc0a0: sub rax, rdx
    rax = v7379;

    // 0x1410fc0b0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1410fc0c6: add r8, rdx
    r8 = v7430;

    // 0x1410fc0c9: add r8, rsi
    r8 = v7438;

    // 0x1410fc101: sub rdx, rsi
    rdx = v7505;

    // 0x1410fc115: add rsi, rax
    rsi = v7407;

    // 0x1410fc118: add rsi, rcx
    rsi = v7535;

    // 0x1410fc11f: mov rcx, r12
    rcx = v6455;

    // 0x1410fc154: mov r14, qword ptr [rcx + 0xf0]
    r14 = v6666;

    // 0x1410fc160: mov r15, r14
    r15 = v7622;

    // 0x1410fc163: and r15, rcx
    r15 = t160;

    // 0x1410fc166: mov rax, r14
    rax = v7622;

    // 0x1410fc169: shr rax, 0x18
    rax = t161;

    // 0x1410fc16d: and rax, rcx
    rax = t162;

    // 0x1410fc174: imul r9, r15, 0xc28e74
    r9 = t163;

    // 0x1410fc17b: mov rsi, r9
    rsi = v7655;

    // 0x1410fc17e: shl rsi, 0x18
    rsi = t164;

    // 0x1410fc182: imul r13, r15, 0xd0392f
    r13 = t165;

    // 0x1410fc189: add rsi, r13
    rsi = t166;

    // 0x1410fc18c: imul rcx, rax, 0xd0392f
    rcx = t167;

    // 0x1410fc193: mov rdx, rcx
    rdx = v7680;

    // 0x1410fc196: shl rdx, 0x18
    rdx = t168;

    // 0x1410fc19a: add rdx, rsi
    rdx = t169;

    // 0x1410fc1a7: and rsi, r11
    rsi = t170;

    // 0x1410fc1aa: and r11, rdx
    r11 = t171;

    // 0x1410fc1ad: mov edi, edx
    rdi = t172;

    // 0x1410fc1af: and edi, 0xf4f29b0
    rdi = t173;

    // 0x1410fc1b5: add edi, edi
    rdi = t174;

    // 0x1410fc1b7: neg edi
    rdi = t175;

    // 0x1410fc1b9: lea r8d, [rdx + rdi]
    r8 = t176;

    // 0x1410fc1bd: add r8d, 0x4f4f29b0
    r8 = t177;

    // 0x1410fc1c9: add edx, edi
    rdx = t178;

    // 0x1410fc1d0: and edx, ebx
    rdx = t179;

    // 0x1410fc1d2: and r8d, ebx
    r8 = t180;

    // 0x1410fc1d9: setb bl
    rbx = t181;

    // 0x1410fc1e1: seta dil
    rdi = t182;

    // 0x1410fc1e5: imul eax, eax, 0xc28e74
    rax = t183;

    // 0x1410fc1eb: imul edx, r15d, 0xff8eaf
    rdx = t184;

    // 0x1410fc1f2: add edx, eax
    rdx = t185;

    // 0x1410fc1f4: shr r9, 0x18
    r9 = t186;

    // 0x1410fc1f8: add r9d, edx
    r9 = t187;

    // 0x1410fc1fb: shr rcx, 0x18
    rcx = t188;

    // 0x1410fc1ff: mov rax, r14
    rax = v7622;

    // 0x1410fc209: shr rax, 0x30
    rax = t189;

    // 0x1410fc20d: imul eax, eax, 0xd0392f
    rax = t190;

    // 0x1410fc213: add eax, ecx
    rax = t191;

    // 0x1410fc215: add eax, r9d
    rax = t192;

    // 0x1410fc218: mov r15, r11
    r15 = v7710;

    // 0x1410fc21b: shr r15, 0x1f
    r15 = t193;

    // 0x1410fc225: seta r9b
    r9 = t194;

    // 0x1410fc22c: adc r9d, eax
    r9 = t195;

    // 0x1410fc22f: mov eax, r9d
    rax = t195;

    // 0x1410fc232: shl eax, 0x11
    rax = t196;

    // 0x1410fc235: or r15d, eax
    r15 = t197;

    // 0x1410fc238: shr r11, 0x1e
    r11 = t198;

    // 0x1410fc23c: mov eax, r9d
    rax = t195;

    // 0x1410fc23f: shl eax, 0x12
    rax = t199;

    // 0x1410fc242: or r11d, eax
    r11 = t200;

    // 0x1410fc245: and r11d, 0x3e6e59f3
    r11 = t201;

    // 0x1410fc24c: add r11d, edi
    r11 = t202;

    // 0x1410fc24f: mov ecx, ebx
    rcx = t203;

    // 0x1410fc251: sub ecx, r11d
    rcx = t204;

    // 0x1410fc259: add ecx, r15d
    rcx = t205;

    // 0x1410fc25c: add ecx, esi
    rcx = t206;

    // 0x1410fc25e: mov eax, ecx
    rax = t206;

    // 0x1410fc260: shl rcx, 0x1f
    rcx = t207;

    // 0x1410fc264: or r8, rcx
    r8 = t208;

    // 0x1410fc267: neg r11d
    r11 = t209;

    // 0x1410fc270: and eax, r13d
    rax = t210;

    // 0x1410fc273: mov ecx, r9d
    rcx = t195;

    // 0x1410fc276: shr ecx, 0xe
    rcx = t211;

    // 0x1410fc279: shr r9d, 0xd
    r9 = t212;

    // 0x1410fc27d: add r15d, ebx
    r15 = t213;

    // 0x1410fc287: sete dl
    rdx = t214;

    // 0x1410fc28a: add r15d, esi
    r15 = t215;

    // 0x1410fc28d: and r15d, r13d
    r15 = t216;

    // 0x1410fc290: and bl, dl
    rbx = t217;

    // 0x1410fc295: setb sil
    rsi = t218;

    // 0x1410fc299: or sil, bl
    rsi = t219;

    // 0x1410fc2a3: sete dl
    rdx = t220;

    // 0x1410fc2a6: and dil, dl
    rdi = t221;

    // 0x1410fc2ac: seta al
    rax = t222;

    // 0x1410fc2af: or al, dil
    rax = t223;

    // 0x1410fc2b2: add al, r9b
    rax = t224;

    // 0x1410fc2b5: add sil, cl
    rsi = t225;

    // 0x1410fc2c2: and rcx, r8
    rcx = t226;

    // 0x1410fc2c5: sub sil, al
    rsi = t227;

    // 0x1410fc2c8: inc sil
    rsi = t228;

    // 0x1410fc2cb: movzx eax, sil
    rax = t229;

    // 0x1410fc2cf: shl rax, 0x3e
    rax = t230;

    // 0x1410fc2d3: or rcx, rax
    rcx = t231;

    // 0x1410fc2dd: add r10, r12
    r10 = v7588;

    // 0x1410fc2e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v7074;

    // 0x1410fc2ea: sub rcx, rax
    rcx = t232;

    // 0x1410fc2f7: add rdx, rcx
    rdx = t233;

    // 0x1410fc304: mov r15, qword ptr [rbp - 0x10]
    r15 = v6968;

    // 0x1410fc30e: mov r13, qword ptr [rbp - 0x30]
    r13 = v7108;

    // 0x1410fc316: sub rcx, rdx
    rcx = v8302;

    // 0x1410fc326: add rdx, rax
    rdx = v8265;

    // 0x1410fc33b: add rax, rsi
    rax = v8344;

    // 0x1410fc342: mov r12, qword ptr [rbp - 0x38]
    r12 = v6455;

    // 0x1410fc346: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410fc358: mov rsi, rax
    rsi = v8377;

    // 0x1410fc35b: mov r10, rax
    r10 = v8377;

    // 0x1410fc35e: xor rsi, rdx
    rsi = t234;

    // 0x1410fc361: imul rsi, rdx
    rsi = t235;

    // 0x1410fc365: mov rcx, rsi
    rcx = v8392;

    // 0x1410fc368: shr rcx, 0x3c
    rcx = t236;

    // 0x1410fc36c: mov rax, rsi
    rax = v8392;

    // 0x1410fc36f: shr rax, 0x20
    rax = t237;

    // 0x1410fc373: shr rax, cl
    rax = t238;

    // 0x1410fc380: mov r8, r10
    r8 = v8383;

    // 0x1410fc383: xor r8, rdi
    r8 = t239;

    // 0x1410fc386: imul r8, rdi
    r8 = t240;

    // 0x1410fc38a: mov rcx, r8
    rcx = v8432;

    // 0x1410fc38d: shr rcx, 0x3c
    rcx = t241;

    // 0x1410fc391: mov r9, r8
    r9 = v8432;

    // 0x1410fc394: shr r9, 0x20
    r9 = t242;

    // 0x1410fc398: shr r9, cl
    r9 = t243;

    // 0x1410fc39b: xor rax, rsi
    rax = t244;

    // 0x1410fc39e: imul rax, rdx
    rax = t245;

    // 0x1410fc3a2: xor r9, r8
    r9 = t246;

    // 0x1410fc3a5: imul r9, rdi
    r9 = t247;

    // 0x1410fc3b3: mov rdi, r10
    rdi = v8383;

    // 0x1410fc3b6: xor rdi, rsi
    rdi = t248;

    // 0x1410fc3b9: imul rdi, rsi
    rdi = t249;

    // 0x1410fc3bd: mov rcx, rdi
    rcx = v8494;

    // 0x1410fc3c0: shr rcx, 0x3c
    rcx = t250;

    // 0x1410fc3c4: mov rdx, rdi
    rdx = v8494;

    // 0x1410fc3c7: shr rdx, 0x20
    rdx = t251;

    // 0x1410fc3cb: shr rdx, cl
    rdx = t252;

    // 0x1410fc3ce: xor rdx, rdi
    rdx = t253;

    // 0x1410fc3d1: imul rdx, rsi
    rdx = t254;

    // 0x1410fc3d5: xor rdx, rax
    rdx = t255;

    // 0x1410fc3e2: mov rdi, r10
    rdi = v8383;

    // 0x1410fc3ec: xor rdi, rsi
    rdi = t256;

    // 0x1410fc3ef: imul rdi, rsi
    rdi = t257;

    // 0x1410fc3f3: mov rcx, rdi
    rcx = v8563;

    // 0x1410fc3f6: shr rcx, 0x3c
    rcx = t258;

    // 0x1410fc3fa: mov r8, rdi
    r8 = v8563;

    // 0x1410fc3fd: shr r8, 0x20
    r8 = t259;

    // 0x1410fc401: shr r8, cl
    r8 = t260;

    // 0x1410fc40e: xor rcx, rdx
    rcx = t261;

    // 0x1410fc411: xor r8, rdi
    r8 = t262;

    // 0x1410fc414: imul r8, rsi
    r8 = t263;

    // 0x1410fc418: xor r8, rax
    r8 = t264;

    // 0x1410fc425: xor rdi, r8
    rdi = t265;

    // 0x1410fc428: xor r9, rax
    r9 = t266;

    // 0x1410fc43c: add rdx, r9
    rdx = t267;

    // 0x1410fc441: or rdi, rcx
    rdi = t268;

    // 0x1410fc444: sete sil
    rsi = t269;

    // 0x1410fc452: mov r8, r10
    r8 = v8383;

    // 0x1410fc455: xor r8, rdi
    r8 = t270;

    // 0x1410fc458: imul r8, rdi
    r8 = t271;

    // 0x1410fc45c: mov rcx, r8
    rcx = v8683;

    // 0x1410fc45f: shr rcx, 0x3c
    rcx = t272;

    // 0x1410fc463: mov r9, r8
    r9 = v8683;

    // 0x1410fc466: shr r9, 0x20
    r9 = t273;

    // 0x1410fc46a: shr r9, cl
    r9 = t274;

    // 0x1410fc46d: xor r9, r8
    r9 = t275;

    // 0x1410fc470: imul r9, rdi
    r9 = t276;

    // 0x1410fc474: xor r9, rax
    r9 = t277;

    // 0x1410fc489: sete al
    rax = t278;

    // 0x1410fc48c: and eax, esi
    rax = t279;

    // 0x1410fc48e: mov rbx, rax
    rbx = v8745;

    // 0x1410fc4a2: imul r10, r14
    r10 = t280;

    // 0x1410fc4b0: mov rsi, r10
    rsi = v8767;

    // 0x1410fc4b3: xor rsi, rax
    rsi = t281;

    // 0x1410fc4b6: imul rsi, rax
    rsi = t282;

    // 0x1410fc4ba: mov rcx, rsi
    rcx = v8782;

    // 0x1410fc4bd: shr rcx, 0x3c
    rcx = t283;

    // 0x1410fc4c1: mov r11, rsi
    r11 = v8782;

    // 0x1410fc4c4: shr r11, 0x20
    r11 = t284;

    // 0x1410fc4c8: shr r11, cl
    r11 = t285;

    // 0x1410fc4d5: mov r8, r10
    r8 = v8767;

    // 0x1410fc4d8: xor r8, rdi
    r8 = t286;

    // 0x1410fc4db: imul r8, rdi
    r8 = t287;

    // 0x1410fc4df: mov rcx, r8
    rcx = v8822;

    // 0x1410fc4e2: shr rcx, 0x3c
    rcx = t288;

    // 0x1410fc4e6: mov r9, r8
    r9 = v8822;

    // 0x1410fc4e9: shr r9, 0x20
    r9 = t289;

    // 0x1410fc4ed: shr r9, cl
    r9 = t290;

    // 0x1410fc4f0: xor r11, rsi
    r11 = t291;

    // 0x1410fc4f3: imul r11, rax
    r11 = t292;

    // 0x1410fc4f7: xor r9, r8
    r9 = t293;

    // 0x1410fc4fa: imul r9, rdi
    r9 = t294;

    // 0x1410fc4fe: xor r9, r11
    r9 = t295;

    // 0x1410fc50b: xor rax, r9
    rax = t296;

    // 0x1410fc50e: mov r8, rax
    r8 = v8882;

    // 0x1410fc522: mov rsi, r10
    rsi = v8767;

    // 0x1410fc525: xor rsi, rax
    rsi = t297;

    // 0x1410fc528: imul rsi, rax
    rsi = t298;

    // 0x1410fc52c: mov rcx, rsi
    rcx = v8913;

    // 0x1410fc52f: shr rcx, 0x3c
    rcx = t299;

    // 0x1410fc533: mov rdi, rsi
    rdi = v8913;

    // 0x1410fc536: shr rdi, 0x20
    rdi = t300;

    // 0x1410fc53a: shr rdi, cl
    rdi = t301;

    // 0x1410fc53d: xor rdi, rsi
    rdi = t302;

    // 0x1410fc540: imul rdi, rax
    rdi = t303;

    // 0x1410fc544: xor rdi, r11
    rdi = t304;

    // 0x1410fc551: xor r9, rdi
    r9 = t305;

    // 0x1410fc558: imul rdx, rbx
    rdx = t306;

    // 0x1410fc55c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7043;

    // 0x1410fc56f: sub rax, rdx
    rax = t307;

    // 0x1410fc580: mov rcx, r8
    rcx = v8889;

    // 0x1410fc583: or rcx, r9
    rcx = t308;

    // 0x1410fc586: sete bl
    rbx = t309;

    // 0x1410fc589: and bl, sil
    rbx = t310;

    // 0x1410fc596: mov rdi, r10
    rdi = v8767;

    // 0x1410fc599: xor rdi, rsi
    rdi = t311;

    // 0x1410fc59c: imul rdi, rsi
    rdi = t312;

    // 0x1410fc5a0: mov rcx, rdi
    rcx = v9051;

    // 0x1410fc5a3: shr rcx, 0x3c
    rcx = t313;

    // 0x1410fc5a7: mov r8, rdi
    r8 = v9051;

    // 0x1410fc5aa: shr r8, 0x20
    r8 = t314;

    // 0x1410fc5ae: shr r8, cl
    r8 = t315;

    // 0x1410fc5b1: xor r8, rdi
    r8 = t316;

    // 0x1410fc5b4: imul r8, rsi
    r8 = t317;

    // 0x1410fc5b8: xor r8, r11
    r8 = t318;

    // 0x1410fc5c5: xor rcx, r8
    rcx = t319;

    // 0x1410fc5d4: sete sil
    rsi = t320;

    // 0x1410fc5dd: mov r8, rsi
    r8 = v9124;

    // 0x1410fc5ee: xor r10, rsi
    r10 = t321;

    // 0x1410fc5f1: imul r10, rsi
    r10 = t322;

    // 0x1410fc5f5: mov rcx, r10
    rcx = v9153;

    // 0x1410fc5f8: shr rcx, 0x3c
    rcx = t323;

    // 0x1410fc5fc: mov rdi, r10
    rdi = v9153;

    // 0x1410fc5ff: shr rdi, 0x20
    rdi = t324;

    // 0x1410fc603: shr rdi, cl
    rdi = t325;

    // 0x1410fc606: xor rdi, r10
    rdi = t326;

    // 0x1410fc609: imul rdi, rsi
    rdi = t327;

    // 0x1410fc60d: xor rdi, r11
    rdi = t328;

    // 0x1410fc617: add rax, rdx
    rax = v8980;

    // 0x1410fc61a: mov rcx, rdi
    rcx = v9193;

    // 0x1410fc61d: sub rcx, rax
    rcx = t329;

    // 0x1410fc62a: add r9, rcx
    r9 = t330;

    // 0x1410fc62d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1410fc63f: mov rdi, r10
    rdi = v9239;

    // 0x1410fc642: xor rdi, rsi
    rdi = t331;

    // 0x1410fc645: imul rdi, rsi
    rdi = t332;

    // 0x1410fc649: mov rcx, rdi
    rcx = v9252;

    // 0x1410fc64c: shr rcx, 0x3c
    rcx = t333;

    // 0x1410fc650: mov rdx, rdi
    rdx = v9252;

    // 0x1410fc653: shr rdx, 0x20
    rdx = t334;

    // 0x1410fc657: shr rdx, cl
    rdx = t335;

    // 0x1410fc65e: add r9, rax
    r9 = v9211;

    // 0x1410fc661: mov r11, r9
    r11 = v9285;

    // 0x1410fc664: xor rdx, rdi
    rdx = t336;

    // 0x1410fc667: imul rdx, rsi
    rdx = t337;

    // 0x1410fc675: mov rdi, r10
    rdi = v9239;

    // 0x1410fc678: xor rdi, rsi
    rdi = t338;

    // 0x1410fc67b: imul rdi, rsi
    rdi = t339;

    // 0x1410fc67f: mov rcx, rdi
    rcx = v9317;

    // 0x1410fc682: shr rcx, 0x3c
    rcx = t340;

    // 0x1410fc686: mov rax, rdi
    rax = v9317;

    // 0x1410fc689: shr rax, 0x20
    rax = t341;

    // 0x1410fc68d: shr rax, cl
    rax = t342;

    // 0x1410fc690: xor rax, rdi
    rax = t343;

    // 0x1410fc693: imul rax, rsi
    rax = t344;

    // 0x1410fc697: xor rax, rdx
    rax = t345;

    // 0x1410fc6a4: mov rdi, r10
    rdi = v9239;

    // 0x1410fc6a7: xor rdi, rsi
    rdi = t346;

    // 0x1410fc6aa: imul rdi, rsi
    rdi = t347;

    // 0x1410fc6ae: mov rcx, rdi
    rcx = v9375;

    // 0x1410fc6b1: shr rcx, 0x3c
    rcx = t348;

    // 0x1410fc6b5: mov r8, rdi
    r8 = v9375;

    // 0x1410fc6b8: shr r8, 0x20
    r8 = t349;

    // 0x1410fc6bc: shr r8, cl
    r8 = t350;

    // 0x1410fc6c9: xor rcx, rax
    rcx = t351;

    // 0x1410fc6cc: xor r8, rdi
    r8 = t352;

    // 0x1410fc6cf: imul r8, rsi
    r8 = t353;

    // 0x1410fc6d3: xor r8, rdx
    r8 = t354;

    // 0x1410fc6e0: xor rax, r8
    rax = t355;

    // 0x1410fc6ef: mov r9, r13
    r9 = v8310;

    // 0x1410fc6ff: sub rdi, r11
    rdi = t356;

    // 0x1410fc70d: mov rbx, rdi
    rbx = v9487;

    // 0x1410fc710: or rax, rcx
    rax = t357;

    // 0x1410fc713: sete al
    rax = t358;

    // 0x1410fc724: mov rdi, r10
    rdi = v9239;

    // 0x1410fc727: xor rdi, rsi
    rdi = t359;

    // 0x1410fc72a: imul rdi, rsi
    rdi = t360;

    // 0x1410fc72e: mov rcx, rdi
    rcx = v9524;

    // 0x1410fc731: shr rcx, 0x3c
    rcx = t361;

    // 0x1410fc735: mov r8, rdi
    r8 = v9524;

    // 0x1410fc738: shr r8, 0x20
    r8 = t362;

    // 0x1410fc73c: shr r8, cl
    r8 = t363;

    // 0x1410fc73f: and al, r9b
    rax = t364;

    // 0x1410fc742: xor r8, rdi
    r8 = t365;

    // 0x1410fc745: imul r8, rsi
    r8 = t366;

    // 0x1410fc749: xor r8, rdx
    r8 = t367;

    // 0x1410fc75c: sete r14b
    r14 = t368;

    // 0x1410fc76a: mov rdi, r10
    rdi = v9239;

    // 0x1410fc76d: xor rdi, rsi
    rdi = t369;

    // 0x1410fc770: imul rdi, rsi
    rdi = t370;

    // 0x1410fc774: mov rcx, rdi
    rcx = v9608;

    // 0x1410fc777: shr rcx, 0x3c
    rcx = t371;

    // 0x1410fc77b: mov r8, rdi
    r8 = v9608;

    // 0x1410fc77e: shr r8, 0x20
    r8 = t372;

    // 0x1410fc782: shr r8, cl
    r8 = t373;

    // 0x1410fc78f: xor r8, rdi
    r8 = t374;

    // 0x1410fc792: imul r8, rsi
    r8 = t375;

    // 0x1410fc796: xor r8, rdx
    r8 = t376;

    // 0x1410fc7a0: mov rax, r8
    rax = v9668;

    // 0x1410fc7a3: sub rax, r11
    rax = t377;

    // 0x1410fc7a6: mov r13, r11
    r13 = v9293;

    // 0x1410fc7b0: sub rax, rbx
    rax = v9688;

    // 0x1410fc7b3: mov r10, rbx
    r10 = v9491;

    // 0x1410fc7c7: mov r12, qword ptr [rbp - 0x98]
    r12 = v7622;

    // 0x1410fc7ce: mov r8, r12
    r8 = v9732;

    // 0x1410fc7d1: xor r8, rsi
    r8 = t378;

    // 0x1410fc7d4: imul r8, rsi
    r8 = t379;

    // 0x1410fc7d8: mov rcx, r8
    rcx = v9743;

    // 0x1410fc7db: shr rcx, 0x3c
    rcx = t380;

    // 0x1410fc7df: mov rdx, r8
    rdx = v9743;

    // 0x1410fc7e2: shr rdx, 0x20
    rdx = t381;

    // 0x1410fc7e6: shr rdx, cl
    rdx = t382;

    // 0x1410fc7f3: add r11, rax
    r11 = t383;

    // 0x1410fc7f6: xor rdx, r8
    rdx = t384;

    // 0x1410fc7f9: imul rdx, rsi
    rdx = t385;

    // 0x1410fc807: mov r8, r12
    r8 = v9732;

    // 0x1410fc80a: xor r8, rax
    r8 = t386;

    // 0x1410fc80d: imul r8, rax
    r8 = t387;

    // 0x1410fc811: mov rcx, r8
    rcx = v9804;

    // 0x1410fc814: shr rcx, 0x3c
    rcx = t388;

    // 0x1410fc818: mov rsi, r8
    rsi = v9804;

    // 0x1410fc81b: shr rsi, 0x20
    rsi = t389;

    // 0x1410fc81f: shr rsi, cl
    rsi = t390;

    // 0x1410fc822: xor rsi, r8
    rsi = t391;

    // 0x1410fc825: imul rsi, rax
    rsi = t392;

    // 0x1410fc829: xor rdx, rsi
    rdx = t393;

    // 0x1410fc836: mov r8, r12
    r8 = v9732;

    // 0x1410fc839: xor r8, rax
    r8 = t394;

    // 0x1410fc83c: imul r8, rax
    r8 = t395;

    // 0x1410fc840: mov rcx, r8
    rcx = v9862;

    // 0x1410fc843: shr rcx, 0x3c
    rcx = t396;

    // 0x1410fc847: mov r9, r8
    r9 = v9862;

    // 0x1410fc84a: shr r9, 0x20
    r9 = t397;

    // 0x1410fc84e: shr r9, cl
    r9 = t398;

    // 0x1410fc85b: xor rcx, rdx
    rcx = t399;

    // 0x1410fc85e: xor r9, r8
    r9 = t400;

    // 0x1410fc861: imul r9, rax
    r9 = t401;

    // 0x1410fc865: xor r9, rsi
    r9 = t402;

    // 0x1410fc872: xor r8, r9
    r8 = t403;

    // 0x1410fc875: mov rax, r11
    rax = v9774;

    // 0x1410fc886: mov r11, qword ptr [rbp - 0x18]
    r11 = v7143;

    // 0x1410fc891: add rdi, r13
    rdi = v9696;

    // 0x1410fc89e: sub r10, rdi
    r10 = t404;

    // 0x1410fc8af: or r8, rcx
    r8 = t405;

    // 0x1410fc8b2: mov rax, qword ptr [rbp - 0x38]
    rax = v6455;

    // 0x1410fc8b6: mov rcx, qword ptr [rax]
    rcx = v6457;

    // 0x1410fc8bd: mov r15, qword ptr [rax + 8]
    r15 = v6447;

    // 0x1410fc8c1: mov rcx, qword ptr [rax + 0x30]
    rcx = v6496;

    // 0x1410fc8cc: mov rcx, qword ptr [rax + 0xe8]
    rcx = v6519;

    // 0x1410fc8da: mov rcx, qword ptr [rax + 0x150]
    rcx = v6703;

    // 0x1410fc8e5: mov rcx, qword ptr [rax + 0x170]
    rcx = v6801;

    // 0x1410fc8fd: mov rax, qword ptr [rbp - 0x28]
    rax = v7211;

    // 0x1410fc90f: mov rax, qword ptr [rbp - 0x58]
    rax = v7446;

    // 0x1410fc91b: sete r9b
    r9 = t406;

    // 0x1410fc929: mov rdx, r12
    rdx = v9732;

    // 0x1410fc92c: mov r8, r12
    r8 = v9732;

    // 0x1410fc92f: xor rdx, r14
    rdx = t407;

    // 0x1410fc932: imul rdx, r14
    rdx = t408;

    // 0x1410fc936: mov rcx, rdx
    rcx = v10106;

    // 0x1410fc939: shr rcx, 0x3c
    rcx = t409;

    // 0x1410fc93d: mov rax, rdx
    rax = v10106;

    // 0x1410fc940: shr rax, 0x20
    rax = t410;

    // 0x1410fc944: shr rax, cl
    rax = t411;

    // 0x1410fc951: mov r12, qword ptr [rbp - 0x50]
    r12 = v7543;

    // 0x1410fc955: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8356;

    // 0x1410fc95d: and r9b, r11b
    r9 = t412;

    // 0x1410fc960: xor rax, rdx
    rax = t413;

    // 0x1410fc963: imul rax, r14
    rax = t414;

    // 0x1410fc967: xor rax, rsi
    rax = t415;

    // 0x1410fc979: sete bl
    rbx = t416;

    // 0x1410fc98c: mov rdx, r8
    rdx = v10097;

    // 0x1410fc98f: xor rdx, rax
    rdx = t417;

    // 0x1410fc992: imul rdx, rax
    rdx = t418;

    // 0x1410fc996: mov rcx, rdx
    rcx = v10216;

    // 0x1410fc999: shr rcx, 0x3c
    rcx = t419;

    // 0x1410fc99d: mov r8, rdx
    r8 = v10216;

    // 0x1410fc9a0: shr r8, 0x20
    r8 = t420;

    // 0x1410fc9a4: shr r8, cl
    r8 = t421;

    // 0x1410fc9a7: xor r8, rdx
    r8 = t422;

    // 0x1410fc9aa: imul r8, rax
    r8 = t423;

    // 0x1410fc9ae: xor r8, rsi
    r8 = t424;

    // 0x1410fc9b5: mov rax, r8
    rax = v10256;

    // 0x1410fc9b8: sub rax, qword ptr [rbp - 0xb0]
    rax = t425;

    // 0x1410fc9bf: sub rax, qword ptr [rbp - 0xb8]
    rax = v10276;

    // 0x1410fc9c6: sub rax, qword ptr [rbp - 0xc0]
    rax = v10284;

    // 0x1410fc9cd: sub rax, r10
    rax = v10292;

    // 0x1410fc9da: add rcx, rax
    rcx = t426;

    // 0x1410fc9dd: add rdi, qword ptr [rbp - 0x20]
    rdi = t427;

    // 0x1410fc9e1: add rdi, r10
    rdi = v10318;

    // 0x1410fc9ee: add rax, rdi
    rax = t428;

    // 0x1410fc9f5: add rax, rcx
    rax = v10336;

    // 0x1410fc9fc: mov r14, qword ptr [rbp - 0x10]
    r14 = v6968;

    // 0x1410fca09: mov rax, r13
    rax = v10072;

    // 0x1410fca0f: sub r15, rax
    r15 = v10014;

    // 0x1410fca12: mov rdx, r15
    rdx = v10395;

    // 0x1410fca15: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t429;

    // 0x1410fca1d: add rax, rdx
    rax = v10405;

    // 0x1410fca29: mov rsi, r13
    rsi = v10072;

    // 0x1410fca2f: sub rsi, rax
    rsi = t430;

    // 0x1410fca32: mov r8, qword ptr [rbp - 0x90]
    r8 = v9005;

    // 0x1410fca3d: add rdx, rsi
    rdx = v10405;

    // 0x1410fca40: sub r15, rdx
    r15 = t431;

    // 0x1410fca43: mov rdi, r15
    rdi = v10465;

    // 0x1410fca46: mov r12, qword ptr [rbp - 0x78]
    r12 = v9124;

    // 0x1410fca4e: mov r9, qword ptr [rbp - 0x30]
    r9 = v10042;

    // 0x1410fca52: sub r9, rax
    r9 = t432;

    // 0x1410fca55: sub r9, rsi
    r9 = v10483;

    // 0x1410fca58: sub r9, rdi
    r9 = v10491;

    // 0x1410fca5b: mov r11, qword ptr [rbp - 0x68]
    r11 = v9474;

    // 0x1410fca63: lea rdx, [rax + rsi]
    rdx = v10409;

    // 0x1410fca6b: add rdx, r10
    rdx = v10513;

    // 0x1410fca6e: mov rcx, r14
    rcx = v10367;

    // 0x1410fca77: mov r14, r13
    r14 = v10072;

    // 0x1410fca7d: sub r15, r10
    r15 = v10465;

    // 0x1410fca80: sub r14, rax
    r14 = t430;

    // 0x1410fca83: sub r14, rsi
    r14 = v10559;

    // 0x1410fca86: sub r14, rdi
    r14 = v10567;

    // 0x1410fca89: sub r14, r9
    r14 = v10575;

    // 0x1410fca8c: mov rax, r15
    rax = v10551;

    // 0x1410fca8f: mov r10, qword ptr [rbp - 0x70]
    r10 = v9639;

    // 0x1410fca97: add rdx, rax
    rdx = v10517;

    // 0x1410fca9a: sub r14, rax
    r14 = v10583;

    // 0x1410fca9d: sub r15, rax
    r15 = v10551;

    // 0x1410fcaa0: mov rax, qword ptr [rbp - 0x88]
    rax = v9975;

    // 0x1410fcaab: add rdx, r14
    rdx = v10599;

    // 0x1410fcaae: sub r15, r14
    r15 = v10615;

    // 0x1410fcab1: mov r14, rbx
    r14 = v10198;

    // 0x1410fcabc: add r15, rdx
    r15 = v10629;

    // 0x1410fcabf: mov rdi, r8
    rdi = v10451;

    // 0x1410fcac2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8383;

    // 0x1410fcad7: mov rdx, rdi
    rdx = v10674;

    // 0x1410fcade: add rdx, rcx
    rdx = v10672;

    // 0x1410fcae1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v10016;

    // 0x1410fcae8: sub rbx, rcx
    rbx = t433;

    // 0x1410fcaf9: add rbx, rdi
    rbx = v10696;

    // 0x1410fcafc: mov r8, r10
    r8 = v10593;

    // 0x1410fcaff: or r8, r11
    r8 = v10507;

    // 0x1410fcb02: or r8, r12
    r8 = v10475;

    // 0x1410fcb0d: add rdx, rbx
    rdx = v10686;

    // 0x1410fcb10: sub rdi, rbx
    rdi = v10706;

    // 0x1410fcb13: or r14, rax
    r14 = v10623;

    // 0x1410fcb1a: mov r12, r14
    r12 = v10765;

    // 0x1410fcb21: add rdi, rdx
    rdi = v10749;

    // 0x1410fcb24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9100;

    // 0x1410fcb2b: or rdx, qword ptr [rbp - 0x40]
    rdx = t434;

    // 0x1410fcb3d: or rdx, qword ptr [rbp - 0xe0]
    rdx = t435;

    // 0x1410fcb44: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6455;

    // 0x1410fcb48: mov r8, qword ptr [rbp - 0x18]
    r8 = v10348;

    // 0x1410fcb53: setne r8b
    r8 = t436;

    // 0x1410fcb57: or r8b, al
    r8 = t437;

    // 0x1410fcb5a: and r8b, r14b
    r8 = t438;

    // 0x1410fcb5d: mov r14, r12
    r14 = v10776;

    // 0x1410fcb60: or r14, r11
    r14 = v10507;

    // 0x1410fcb67: or r14, r10
    r14 = v10593;

    // 0x1410fcb6a: movzx r8d, r8b
    r8 = t439;

    // 0x1410fcb6e: or r14, r8
    r14 = v10899;

    // 0x1410fcb71: imul r14, r9
    r14 = t440;

    // 0x1410fcb75: lea r8, [r14 + rsi]
    r8 = t441;

    // 0x1410fcb79: inc r8
    r8 = t442;

    // 0x1410fcb7c: imul r8, rcx
    r8 = t443;

    // 0x1410fcb80: mov r9, r13
    r9 = v10072;

    // 0x1410fcb83: mov r10, qword ptr [rbp - 0x80]
    r10 = v9239;

    // 0x1410fcb87: or r9, r10
    r9 = v10927;

    // 0x1410fcb8a: lea rdx, [r10 + r13]
    rdx = v10927;

    // 0x1410fcb8e: mov r14, rdx
    r14 = v10936;

    // 0x1410fcb91: sub r14, r9
    r14 = t444;

    // 0x1410fcb9e: mov r11, r13
    r11 = v10072;

    // 0x1410fcba4: mov rsi, rdx
    rsi = v10936;

    // 0x1410fcba7: and rsi, r15
    rsi = t445;

    // 0x1410fcbaa: mov rax, r10
    rax = v10927;

    // 0x1410fcbad: shr rax, 0x26
    rax = t446;

    // 0x1410fcbb1: mov r9, r13
    r9 = v10072;

    // 0x1410fcbbb: or ecx, eax
    rcx = t447;

    // 0x1410fcbc0: adc r9d, eax
    r9 = t448;

    // 0x1410fcbc3: and r15, r14
    r15 = t449;

    // 0x1410fcbc9: sbb r9d, ecx
    r9 = t450;

    // 0x1410fcbcc: shl r9, 0x26
    r9 = t451;

    // 0x1410fcbd0: or r9, r15
    r9 = t452;

    // 0x1410fcbdd: mov r12, r13
    r12 = v10072;

    // 0x1410fcbe3: mov rsi, rdx
    rsi = v10936;

    // 0x1410fcbe6: and rsi, rax
    rsi = t453;

    // 0x1410fcbe9: mov r15, r13
    r15 = v10072;

    // 0x1410fcbf0: mov r11, r10
    r11 = v10927;

    // 0x1410fcbf3: shr r11, 0x23
    r11 = t454;

    // 0x1410fcbfa: or ecx, r11d
    rcx = t455;

    // 0x1410fcc00: adc r15d, r11d
    r15 = t456;

    // 0x1410fcc03: and rax, r14
    rax = t457;

    // 0x1410fcc09: sbb r15d, ecx
    r15 = t458;

    // 0x1410fcc10: shl r15, 0x23
    r15 = t459;

    // 0x1410fcc14: or r15, rax
    r15 = t460;

    // 0x1410fcc17: sub r15, r9
    r15 = t461;

    // 0x1410fcc1a: mov r11, qword ptr [rbp - 0x90]
    r11 = v9005;

    // 0x1410fcc25: add r15, r9
    r15 = v11044;

    // 0x1410fcc28: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10029;

    // 0x1410fcc2f: sub r9, r15
    r9 = t462;

    // 0x1410fcc41: mov rsi, r10
    rsi = v10927;

    // 0x1410fcc44: mov rcx, r10
    rcx = v10927;

    // 0x1410fcc47: and rcx, rax
    rcx = t463;

    // 0x1410fcc4a: and rdx, rax
    rdx = t464;

    // 0x1410fcc51: shr rsi, 0x25
    rsi = t465;

    // 0x1410fcc58: or edi, esi
    rdi = t466;

    // 0x1410fcc5d: adc r13d, esi
    r13 = t467;

    // 0x1410fcc60: and r14, rax
    r14 = t468;

    // 0x1410fcc66: sbb r13d, edi
    r13 = t469;

    // 0x1410fcc70: shl r13, 0x25
    r13 = t470;

    // 0x1410fcc74: or r13, r14
    r13 = t471;

    // 0x1410fcc77: mov rax, r13
    rax = v11304;

    // 0x1410fcc7a: sub rax, r15
    rax = t472;

    // 0x1410fcc7d: sub rax, r9
    rax = v11313;

    // 0x1410fcc85: add rax, r15
    rax = v11179;

    // 0x1410fcc88: add rax, r9
    rax = v11333;

    // 0x1410fcc9c: add rbx, qword ptr [rbp - 0x20]
    rbx = t473;

    // 0x1410fcca0: add rbx, qword ptr [rbp - 0x100]
    rbx = t474;

    // 0x1410fcca7: mov rax, r11
    rax = v11173;

    // 0x1410fccaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v10872;

    // 0x1410fccae: or r10, r11
    r10 = v11173;

    // 0x1410fccb1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9124;

    // 0x1410fccb5: or r10, rdx
    r10 = v11389;

    // 0x1410fccc6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8745;

    // 0x1410fcccd: imul rdi, r11
    rdi = t475;

    // 0x1410fccdb: add r14, rdi
    r14 = t476;

    // 0x1410fcce2: mov rcx, rax
    rcx = v11378;

    // 0x1410fcce5: sub rdi, r14
    rdi = v11406;

    // 0x1410fccf2: lea r15, [rdi + r8]
    r15 = t477;

    // 0x1410fccfa: mov rax, rdx
    rax = v11389;

    // 0x1410fccfd: or rax, rcx
    rax = v11424;

    // 0x1410fcd0a: mov r9, qword ptr [rbp - 0x98]
    r9 = v7622;

    // 0x1410fcd11: imul rcx, r9
    rcx = t478;

    // 0x1410fcd27: add rdx, rcx
    rdx = v11455;

    // 0x1410fcd42: mov rsi, r9
    rsi = v11453;

    // 0x1410fcd45: imul rsi, rax
    rsi = t479;

    // 0x1410fcd49: add rsi, rcx
    rsi = v11487;

    // 0x1410fcd4c: add rsi, qword ptr [rbp - 0x110]
    rsi = t480;

    // 0x1410fcd56: imul rax, r9
    rax = t481;

    // 0x1410fcd5a: add rax, rcx
    rax = v11514;

    // 0x1410fcd5d: mov r12, qword ptr [rbp - 0x68]
    r12 = v9474;

    // 0x1410fcd65: add rdx, rsi
    rdx = v11469;

    // 0x1410fcd68: sub rax, rsi
    rax = v11518;

    // 0x1410fcd6b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9239;

    // 0x1410fcd6f: sub r13, rsi
    r13 = t482;

    // 0x1410fcd72: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10765;

    // 0x1410fcd7a: mov r9, qword ptr [rbp - 0x70]
    r9 = v9639;

    // 0x1410fcd7e: or rcx, r9
    rcx = v11564;

    // 0x1410fcd85: add rax, rdx
    rax = v11532;

    // 0x1410fcd88: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6455;

    // 0x1410fcd93: or r10, r9
    r10 = v11564;

    // 0x1410fcdae: add rcx, rax
    rcx = v11611;

    // 0x1410fcdb1: imul rcx, qword ptr [rbp - 0x30]
    rcx = t483;

    // 0x1410fcdbd: add r13, rsi
    r13 = v11548;

    // 0x1410fcdc7: mov r13, rdx
    r13 = v11585;

    // 0x1410fcdce: and eax, r11d
    rax = t484;

    // 0x1410fcdd1: mov rsi, r11
    rsi = v11404;

    // 0x1410fcdd4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10727;

    // 0x1410fcdd8: or ecx, eax
    rcx = t484;

    // 0x1410fcdda: mov al, byte ptr [rbp - 1]
    rax = t485;

    // 0x1410fcddd: or al, byte ptr [rbp - 2]
    rax = t486;

    // 0x1410fcde3: and eax, ecx
    rax = t487;

    // 0x1410fcde5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10055;

    // 0x1410fcdec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10078;

    // 0x1410fcdf0: sub rcx, rdx
    rcx = v11697;

    // 0x1410fcdf3: and eax, 1
    rax = t488;

    // 0x1410fcdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v10198;

    // 0x1410fcdfa: or eax, r10d
    rax = t488;

    // 0x1410fcdfd: imul rax, rcx
    rax = t489;

    // 0x1410fce01: add rax, rdx
    rax = v11726;

    // 0x1410fce0b: mov rax, qword ptr [rbp - 0xf8]
    rax = v9668;

    // 0x1410fce12: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10001;

    // 0x1410fce16: add rax, rdx
    rax = t490;

    // 0x1410fce19: sub rax, rbx
    rax = v11753;

    // 0x1410fce1c: mov rcx, rax
    rcx = v11761;

    // 0x1410fce29: add rax, rcx
    rax = t491;

    // 0x1410fce30: add rax, rbx
    rax = v11398;

    // 0x1410fce3d: add rcx, rax
    rcx = v11793;

    // 0x1410fce47: add rcx, rax
    rcx = v11795;

    // 0x1410fce51: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8628;

    // 0x1410fce58: mov r11, qword ptr [rbp - 0x50]
    r11 = v10256;

    // 0x1410fce5c: sub r11, rcx
    r11 = t492;

    // 0x1410fce69: add rax, r11
    rax = t493;

    // 0x1410fce6c: add rcx, rdx
    rcx = t494;

    // 0x1410fce6f: mov rdx, rcx
    rdx = v11856;

    // 0x1410fce7c: add rcx, rdx
    rcx = t495;

    // 0x1410fce83: add rcx, rax
    rcx = v11868;

    // 0x1410fce8d: sub rdi, r15
    rdi = v11426;

    // 0x1410fce9a: add rax, rdi
    rax = t496;

    // 0x1410fcea1: sub rdi, rax
    rdi = v11899;

    // 0x1410fcea4: add r8, rdi
    r8 = t497;

    // 0x1410fceab: sub rdi, r8
    rdi = v11921;

    // 0x1410fceb8: add rcx, rdi
    rcx = t498;

    // 0x1410fcecd: imul rsi, rdx
    rsi = t499;

    // 0x1410fced1: sub rdi, rcx
    rdi = v11941;

    // 0x1410fced4: add rdi, rdx
    rdi = t500;

    // 0x1410fcedb: add rsi, qword ptr [rbp - 0xa8]
    rsi = t501;

    // 0x1410fcee2: add rsi, r14
    rsi = v11989;

    // 0x1410fcee5: add rsi, r15
    rsi = v11997;

    // 0x1410fcee8: add rsi, rax
    rsi = v12005;

    // 0x1410fceeb: add rsi, r8
    rsi = v12013;

    // 0x1410fceee: add rsi, rcx
    rsi = v12021;

    // 0x1410fcef1: add rsi, rdi
    rsi = v12029;

    // 0x1410fcefe: add rax, rsi
    rax = t502;

    // 0x1410fcf01: add rax, qword ptr [rbp - 0x18]
    rax = t503;

    // 0x1410fcf05: mov r12, r13
    r12 = v11655;

    // 0x1410fcf0f: pop rbp
    rbp = v6939;

    // 0x14044961f: mov rsp, r12
    rsp = v12063;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10789;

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
    rsi = v10921;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11341;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11577;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11621;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11636;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11730;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12097;

    // 0x14014ff7b: mov rax, rcx
    rax = v12091;

    // 0x14014ff88: mov r10, rsi
    r10 = v12225;

    // 0x14014ff8b: imul r10, r8
    r10 = t504;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12233;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t505;

    // 0x14014ff96: mov rcx, r10
    rcx = v12233;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t506;

    // 0x14014ff9d: shr rbx, cl
    rbx = t507;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12147;

    // 0x14014ffa3: xor rbx, r10
    rbx = t508;

    // 0x14014ffa6: imul rbx, r8
    rbx = t509;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t510;

    // 0x14014ffad: shl rax, 0x30
    rax = t511;

    // 0x14014ffb1: or rax, r9
    rax = t512;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t513;

    // 0x14014ffc9: neg rcx
    rcx = t514;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t515;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t516;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t517;

    // 0x14014fff8: imul rdx, rbx
    rdx = t518;

    // 0x140150003: sub r9, rdx
    r9 = t519;

    // 0x140150006: mov rdx, rax
    rdx = v12289;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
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
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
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
    *(uint8_t*)0x7fff001fee97 = t534;
    *(uint8_t*)0x7fff001fee96 = t535;
    *(uint8_t*)0x7fff001fee95 = t536;
    *(uint8_t*)0x7fff001fee94 = t537;
    *(uint8_t*)0x7fff001fee93 = t538;
    *(uint8_t*)0x7fff001fee92 = t539;
    *(uint8_t*)0x7fff001fee91 = t540;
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
    *(uint8_t*)0x7fff001feecf = t541;
    *(uint8_t*)0x7fff001feece = t542;
    *(uint8_t*)0x7fff001feecd = t543;
    *(uint8_t*)0x7fff001feecc = t544;
    *(uint8_t*)0x7fff001feecb = t545;
    *(uint8_t*)0x7fff001feeca = t546;
    *(uint8_t*)0x7fff001feec9 = t547;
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
    *(uint8_t*)0x7fff001fee27 = t548;
    *(uint8_t*)0x7fff001fee26 = t549;
    *(uint8_t*)0x7fff001fee25 = t550;
    *(uint8_t*)0x7fff001fee24 = t551;
    *(uint8_t*)0x7fff001fee23 = t552;
    *(uint8_t*)0x7fff001fee22 = t553;
    *(uint8_t*)0x7fff001fee21 = t554;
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
    *(uint8_t*)0x7fff001fef2f = t555;
    *(uint8_t*)0x7fff001fef2e = t556;
    *(uint8_t*)0x7fff001fef2d = t557;
    *(uint8_t*)0x7fff001fef2c = t558;
    *(uint8_t*)0x7fff001fef2b = t559;
    *(uint8_t*)0x7fff001fef2a = t560;
    *(uint8_t*)0x7fff001fef29 = t561;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t562;
    *(uint8_t*)0x7fff001fef3e = t563;
    *(uint8_t*)0x7fff001fef3d = t564;
    *(uint8_t*)0x7fff001fef3c = t565;
    *(uint8_t*)0x7fff001fef3b = t566;
    *(uint8_t*)0x7fff001fef3a = t567;
    *(uint8_t*)0x7fff001fef39 = t568;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t569;
    *(uint8_t*)0x7fff001fef46 = t570;
    *(uint8_t*)0x7fff001fef45 = t571;
    *(uint8_t*)0x7fff001fef44 = t572;
    *(uint8_t*)0x7fff001fef43 = t573;
    *(uint8_t*)0x7fff001fef42 = t574;
    *(uint8_t*)0x7fff001fef41 = t575;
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
    *(uint8_t*)0x7fff001fef67 = t576;
    *(uint8_t*)0x7fff001fef66 = t577;
    *(uint8_t*)0x7fff001fef65 = t578;
    *(uint8_t*)0x7fff001fef64 = t579;
    *(uint8_t*)0x7fff001fef63 = t580;
    *(uint8_t*)0x7fff001fef62 = t581;
    *(uint8_t*)0x7fff001fef61 = t582;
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
    *(uint8_t*)0x7fff001fef97 = t583;
    *(uint8_t*)0x7fff001fef96 = t584;
    *(uint8_t*)0x7fff001fef95 = t585;
    *(uint8_t*)0x7fff001fef94 = t586;
    *(uint8_t*)0x7fff001fef93 = t587;
    *(uint8_t*)0x7fff001fef92 = t588;
    *(uint8_t*)0x7fff001fef91 = t589;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t590;
    *(uint8_t*)0x7fff001fef9e = t591;
    *(uint8_t*)0x7fff001fef9d = t592;
    *(uint8_t*)0x7fff001fef9c = t593;
    *(uint8_t*)0x7fff001fef9b = t594;
    *(uint8_t*)0x7fff001fef9a = t595;
    *(uint8_t*)0x7fff001fef99 = t596;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x14042b2cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402222de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402222ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410aab84: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410aabb8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe735f7fbcd9bb41;

    // 0x1410aabbf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x1410aabcf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe735f7fbcd9bb42;

    // 0x1410aabe5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80c5f324bc8a07ee;

    // 0x1410aabef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x1410aabff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80c5f324bc8a07ed;

    // 0x1410aac06: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2905;

    // 0x1410aac13: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1410aac21: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1410aac63: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3006;

    // 0x1410aac7e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x1410aaceb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3156;

    // 0x1410aad01: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3134;

    // 0x1410aad28: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t604;
    *(uint8_t*)0x7fff001fed6e = t605;
    *(uint8_t*)0x7fff001fed6d = t606;
    *(uint8_t*)0x7fff001fed6c = t607;
    *(uint8_t*)0x7fff001fed6b = t608;
    *(uint8_t*)0x7fff001fed6a = t609;
    *(uint8_t*)0x7fff001fed69 = t610;
    *(uint64_t*)0x7fff001fed68 = v3241;

    // 0x1410aad37: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t611;
    *(uint8_t*)0x7fff001fed66 = t612;
    *(uint8_t*)0x7fff001fed65 = t613;
    *(uint8_t*)0x7fff001fed64 = t614;
    *(uint8_t*)0x7fff001fed63 = t615;
    *(uint8_t*)0x7fff001fed62 = t616;
    *(uint8_t*)0x7fff001fed61 = t617;
    *(uint64_t*)0x7fff001fed60 = v3260;

    // 0x1410aad7f: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1410aad86: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aad8f: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aadd1: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aade1: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaded: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aae02: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3593;

    // 0x1410aae0d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t618;
    *(uint8_t*)0x7fff001fedde = t619;
    *(uint8_t*)0x7fff001feddd = t620;
    *(uint8_t*)0x7fff001feddc = t621;
    *(uint8_t*)0x7fff001feddb = t622;
    *(uint8_t*)0x7fff001fedda = t623;
    *(uint8_t*)0x7fff001fedd9 = t624;
    *(uint64_t*)0x7fff001fedd8 = v3606;

    // 0x1410aae18: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t625;
    *(uint8_t*)0x7fff001fede6 = t626;
    *(uint8_t*)0x7fff001fede5 = t627;
    *(uint8_t*)0x7fff001fede4 = t628;
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint64_t*)0x7fff001fede0 = v3619;

    // 0x1410aae2a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t632;
    *(uint8_t*)0x7fff001fed7e = t633;
    *(uint8_t*)0x7fff001fed7d = t634;
    *(uint8_t*)0x7fff001fed7c = t635;
    *(uint8_t*)0x7fff001fed7b = t636;
    *(uint8_t*)0x7fff001fed7a = t637;
    *(uint8_t*)0x7fff001fed79 = t638;
    *(uint64_t*)0x7fff001fed78 = v3634;

    // 0x1410aae3f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v3649;

    // 0x1410aae4a: mov qword ptr [r10 + rbx], r14
    *(uint64_t*)0x7fff001fed58 = v3662;

    // 0x1410aae55: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaefc: cmp rdi, r8
    *(bytes<0>*)<sym> = v3885;

    // 0x1410aaf06: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaf2e: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3632;

    // 0x1410aaf4c: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3769;

    // 0x1410aaf56: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4039;

    // 0x1410aaf75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd326221e7d34396;

    // 0x1410aaf7f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4091;

    // 0x1410aafbc: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4167;

    // 0x1410ab0c4: cmp r14, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x1410ab0cf: and eax, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x1410ab0d1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t648;
    *(uint8_t*)0x7fff001fedce = t649;
    *(uint8_t*)0x7fff001fedcd = t650;
    *(uint8_t*)0x7fff001fedcc = t651;
    *(uint8_t*)0x7fff001fedcb = t652;
    *(uint8_t*)0x7fff001fedca = t653;
    *(uint8_t*)0x7fff001fedc9 = t654;
    *(uint64_t*)0x7fff001fedc8 = v4503;

    // 0x1410ab183: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4712;

    // 0x1410ab1d5: mov qword ptr [rcx + rsi], r11
    *(uint64_t*)0x7fff001fed58 = v4070;

    // 0x1410ab1f0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd6b6547b954822d7;

    // 0x1410ab204: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4849;

    // 0x1410ab237: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4920;

    // 0x1410ab313: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x1410ab35a: mov byte ptr [rcx + r10], r9b
    *(uint8_t*)0x140329ec0 = 0x1;

    // 0x1410ab375: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x687e9e5c6c1d4331;

    // 0x1410ab386: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5301;

    // 0x1410ab4d1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5699;

    // 0x1410ab571: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t655;
    *(uint8_t*)0x7fff001feda6 = t656;
    *(uint8_t*)0x7fff001feda5 = t657;
    *(uint8_t*)0x7fff001feda4 = t658;
    *(uint8_t*)0x7fff001feda3 = t659;
    *(uint8_t*)0x7fff001feda2 = t660;
    *(uint8_t*)0x7fff001feda1 = t661;
    *(uint64_t*)0x7fff001feda0 = v5918;

    // 0x1410ab583: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t662;
    *(uint8_t*)0x7fff001fedde = t663;
    *(uint8_t*)0x7fff001feddd = t664;
    *(uint8_t*)0x7fff001feddc = t665;
    *(uint8_t*)0x7fff001feddb = t666;
    *(uint8_t*)0x7fff001fedda = t667;
    *(uint8_t*)0x7fff001fedd9 = t668;
    *(uint64_t*)0x7fff001fedd8 = v5941;

    // 0x1410ab5aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t669;
    *(uint8_t*)0x7fff001fede6 = t670;
    *(uint8_t*)0x7fff001fede5 = t671;
    *(uint8_t*)0x7fff001fede4 = t672;
    *(uint8_t*)0x7fff001fede3 = t673;
    *(uint8_t*)0x7fff001fede2 = t674;
    *(uint8_t*)0x7fff001fede1 = t675;
    *(uint64_t*)0x7fff001fede0 = v5985;

    // 0x1410ab5e2: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6050;

    // 0x1410ab5fe: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6085;

    // 0x1410ab61f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6136;

    // 0x1410ab661: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t676;
    *(uint8_t*)0x7fff001fee2e = t677;
    *(uint8_t*)0x7fff001fee2d = t678;
    *(uint8_t*)0x7fff001fee2c = t679;
    *(uint8_t*)0x7fff001fee2b = t680;
    *(uint8_t*)0x7fff001fee2a = t681;
    *(uint8_t*)0x7fff001fee29 = t682;
    *(uint64_t*)0x7fff001fee28 = v6197;

    // 0x1410ab68a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t683;
    *(uint8_t*)0x7fff001fee06 = t684;
    *(uint8_t*)0x7fff001fee05 = t685;
    *(uint8_t*)0x7fff001fee04 = t686;
    *(uint8_t*)0x7fff001fee03 = t687;
    *(uint8_t*)0x7fff001fee02 = t688;
    *(uint8_t*)0x7fff001fee01 = t689;
    *(uint64_t*)0x7fff001fee00 = v6241;

    // 0x1410ab6a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t690;
    *(uint8_t*)0x7fff001fedd6 = t691;
    *(uint8_t*)0x7fff001fedd5 = t692;
    *(uint8_t*)0x7fff001fedd4 = t693;
    *(uint8_t*)0x7fff001fedd3 = t694;
    *(uint8_t*)0x7fff001fedd2 = t695;
    *(uint8_t*)0x7fff001fedd1 = t696;
    *(uint64_t*)0x7fff001fedd0 = v6268;

    // 0x1410ab718: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t697;
    *(uint8_t*)0x7fff001fee46 = t698;
    *(uint8_t*)0x7fff001fee45 = t699;
    *(uint8_t*)0x7fff001fee44 = t700;
    *(uint8_t*)0x7fff001fee43 = t701;
    *(uint8_t*)0x7fff001fee42 = t702;
    *(uint8_t*)0x7fff001fee41 = t703;
    *(uint64_t*)0x7fff001fee40 = v6457;

    // 0x1410ab71c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v6447;

    // 0x1410ab736: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t711;
    *(uint8_t*)0x7fff001fee76 = t712;
    *(uint8_t*)0x7fff001fee75 = t713;
    *(uint8_t*)0x7fff001fee74 = t714;
    *(uint8_t*)0x7fff001fee73 = t715;
    *(uint8_t*)0x7fff001fee72 = t716;
    *(uint8_t*)0x7fff001fee71 = t717;
    *(uint64_t*)0x7fff001fee70 = v6496;

    // 0x1410ab746: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v6519;

    // 0x1410ab7b6: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v6666;

    // 0x1410ab7e4: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t732;
    *(uint8_t*)0x7fff001fef96 = t733;
    *(uint8_t*)0x7fff001fef95 = t734;
    *(uint8_t*)0x7fff001fef94 = t735;
    *(uint8_t*)0x7fff001fef93 = t736;
    *(uint8_t*)0x7fff001fef92 = t737;
    *(uint8_t*)0x7fff001fef91 = t738;
    *(uint64_t*)0x7fff001fef90 = v6703;

    // 0x1410ab7fe: mov r8d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x1410ab830: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t740;
    *(uint8_t*)0x7fff001fefb6 = t741;
    *(uint8_t*)0x7fff001fefb5 = t742;
    *(uint8_t*)0x7fff001fefb4 = t743;
    *(uint8_t*)0x7fff001fefb3 = t744;
    *(uint8_t*)0x7fff001fefb2 = t745;
    *(uint8_t*)0x7fff001fefb1 = t746;
    *(uint64_t*)0x7fff001fefb0 = v6801;

    // 0x1410ab85b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6854;

    // 0x1410fbf06: push rbp
    *(uint8_t*)0x7fff001fee37 = t747;
    *(uint8_t*)0x7fff001fee36 = t748;
    *(uint8_t*)0x7fff001fee35 = t749;
    *(uint8_t*)0x7fff001fee34 = t750;
    *(uint8_t*)0x7fff001fee33 = t751;
    *(uint8_t*)0x7fff001fee32 = t752;
    *(uint8_t*)0x7fff001fee31 = t753;
    *(uint64_t*)0x7fff001fee30 = v6939;

    // 0x1410fbf38: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe13b7f4f718add4f;

    // 0x1410fbf4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe13b7f4f718add50;

    // 0x1410fbf82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb0fe3ed0bd70233a;

    // 0x1410fbfbd: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x77afbedd8de6f537;

    // 0x1410fbfc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410fbfd0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x77afbedd8de6f538;

    // 0x1410fc001: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v7074;

    // 0x1410fc00e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7211;

    // 0x1410fc071: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7043;

    // 0x1410fc088: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7108;

    // 0x1410fc0bb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7143;

    // 0x1410fc0cc: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v7446;

    // 0x1410fc11b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7543;

    // 0x1410fc122: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6455;

    // 0x1410fc130: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6968;

    // 0x1410fc1ad: mov edi, edx
    *(bytes<0>*)<sym> = t754;

    // 0x1410fc1af: and edi, 0xf4f29b0
    *(bytes<0>*)<sym> = t755;

    // 0x1410fc1b5: add edi, edi
    *(bytes<0>*)<sym> = t756;

    // 0x1410fc1b7: neg edi
    *(bytes<0>*)<sym> = t757;

    // 0x1410fc1b9: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t758;

    // 0x1410fc1bd: add r8d, 0x4f4f29b0
    *(bytes<0>*)<sym> = t759;

    // 0x1410fc1c9: add edx, edi
    *(bytes<0>*)<sym> = t760;

    // 0x1410fc1d0: and edx, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x1410fc1d2: and r8d, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x1410fc1d7: cmp edx, edi
    *(bytes<0>*)<sym> = t763;

    // 0x1410fc1de: cmp r8d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1410fc1e5: imul eax, eax, 0xc28e74
    *(bytes<0>*)<sym> = t765;

    // 0x1410fc1eb: imul edx, r15d, 0xff8eaf
    *(bytes<0>*)<sym> = t766;

    // 0x1410fc1f2: add edx, eax
    *(bytes<0>*)<sym> = t767;

    // 0x1410fc1f8: add r9d, edx
    *(bytes<0>*)<sym> = t768;

    // 0x1410fc202: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t769;
    *(uint8_t*)0x7fff001fed9e = t770;
    *(uint8_t*)0x7fff001fed9d = t771;
    *(uint8_t*)0x7fff001fed9c = t772;
    *(uint8_t*)0x7fff001fed9b = t773;
    *(uint8_t*)0x7fff001fed9a = t774;
    *(uint8_t*)0x7fff001fed99 = t775;
    *(uint64_t*)0x7fff001fed98 = v7622;

    // 0x1410fc20d: imul eax, eax, 0xd0392f
    *(bytes<0>*)<sym> = t776;

    // 0x1410fc213: add eax, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x1410fc215: add eax, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x1410fc222: cmp r13, rsi
    *(bytes<0>*)<sym> = t779;

    // 0x1410fc229: cmp r11, rsi
    *(bytes<0>*)<sym> = t780;

    // 0x1410fc22c: adc r9d, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1410fc232: shl eax, 0x11
    *(bytes<0>*)<sym> = t782;

    // 0x1410fc235: or r15d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1410fc23f: shl eax, 0x12
    *(bytes<0>*)<sym> = t784;

    // 0x1410fc242: or r11d, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1410fc245: and r11d, 0x3e6e59f3
    *(bytes<0>*)<sym> = t786;

    // 0x1410fc24c: add r11d, edi
    *(bytes<0>*)<sym> = t787;

    // 0x1410fc24f: mov ecx, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x1410fc251: sub ecx, r11d
    *(bytes<0>*)<sym> = t789;

    // 0x1410fc259: add ecx, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x1410fc25c: add ecx, esi
    *(bytes<0>*)<sym> = t791;

    // 0x1410fc267: neg r11d
    *(bytes<0>*)<sym> = t792;

    // 0x1410fc270: and eax, r13d
    *(bytes<0>*)<sym> = t793;

    // 0x1410fc276: shr ecx, 0xe
    *(bytes<0>*)<sym> = t794;

    // 0x1410fc279: shr r9d, 0xd
    *(bytes<0>*)<sym> = t795;

    // 0x1410fc27d: add r15d, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x1410fc280: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = t797;

    // 0x1410fc28a: add r15d, esi
    *(bytes<0>*)<sym> = t798;

    // 0x1410fc28d: and r15d, r13d
    *(bytes<0>*)<sym> = t799;

    // 0x1410fc292: cmp r15d, esi
    *(bytes<0>*)<sym> = t800;

    // 0x1410fc29c: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t801;

    // 0x1410fc2a9: cmp eax, r15d
    *(bytes<0>*)<sym> = t802;

    // 0x1410fc2cb: movzx eax, sil
    *(bytes<0>*)<sym> = t803;
    *(bytes<0>*)<sym> = t804;

    // 0x1410fc2d6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t805;
    *(uint8_t*)0x7fff001fed26 = t806;
    *(uint8_t*)0x7fff001fed25 = t807;
    *(uint8_t*)0x7fff001fed24 = t808;
    *(uint8_t*)0x7fff001fed23 = t809;
    *(uint8_t*)0x7fff001fed22 = t810;
    *(uint8_t*)0x7fff001fed21 = t811;
    *(uint64_t*)0x7fff001fed20 = v8237;

    // 0x1410fc33e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8356;

    // 0x1410fc3e5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t812;
    *(uint8_t*)0x7fff001fed46 = t813;
    *(uint8_t*)0x7fff001fed45 = t814;
    *(uint8_t*)0x7fff001fed44 = t815;
    *(uint8_t*)0x7fff001fed43 = t816;
    *(uint8_t*)0x7fff001fed42 = t817;
    *(uint8_t*)0x7fff001fed41 = t818;
    *(uint64_t*)0x7fff001fed40 = v8383;

    // 0x1410fc42b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t819;
    *(uint8_t*)0x7fff001fed2e = t820;
    *(uint8_t*)0x7fff001fed2d = t821;
    *(uint8_t*)0x7fff001fed2c = t822;
    *(uint8_t*)0x7fff001fed2b = t823;
    *(uint8_t*)0x7fff001fed2a = t824;
    *(uint8_t*)0x7fff001fed29 = t825;
    *(uint64_t*)0x7fff001fed28 = v8628;

    // 0x1410fc481: cmp r9, rax
    *(bytes<0>*)<sym> = t826;

    // 0x1410fc48c: and eax, esi
    *(bytes<0>*)<sym> = t827;

    // 0x1410fc491: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t828;
    *(uint8_t*)0x7fff001fed96 = t829;
    *(uint8_t*)0x7fff001fed95 = t830;
    *(uint8_t*)0x7fff001fed94 = t831;
    *(uint8_t*)0x7fff001fed93 = t832;
    *(uint8_t*)0x7fff001fed92 = t833;
    *(uint8_t*)0x7fff001fed91 = t834;
    *(uint64_t*)0x7fff001fed90 = v8745;

    // 0x1410fc511: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t835;
    *(uint8_t*)0x7fff001fed56 = t836;
    *(uint8_t*)0x7fff001fed55 = t837;
    *(uint8_t*)0x7fff001fed54 = t838;
    *(uint8_t*)0x7fff001fed53 = t839;
    *(uint8_t*)0x7fff001fed52 = t840;
    *(uint8_t*)0x7fff001fed51 = t841;
    *(uint64_t*)0x7fff001fed50 = v8882;

    // 0x1410fc554: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t842;
    *(uint8_t*)0x7fff001fedf6 = t843;
    *(uint8_t*)0x7fff001fedf5 = t844;
    *(uint8_t*)0x7fff001fedf4 = t845;
    *(uint8_t*)0x7fff001fedf3 = t846;
    *(uint8_t*)0x7fff001fedf2 = t847;
    *(uint8_t*)0x7fff001fedf1 = t848;
    *(uint64_t*)0x7fff001fedf0 = v8962;

    // 0x1410fc575: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9005;

    // 0x1410fc5c8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t849;
    *(uint8_t*)0x7fff001fed5e = t850;
    *(uint8_t*)0x7fff001fed5d = t851;
    *(uint8_t*)0x7fff001fed5c = t852;
    *(uint8_t*)0x7fff001fed5b = t853;
    *(uint8_t*)0x7fff001fed5a = t854;
    *(uint8_t*)0x7fff001fed59 = t855;
    *(uint64_t*)0x7fff001fed58 = v9100;

    // 0x1410fc5e0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9124;

    // 0x1410fc610: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t856;
    *(uint8_t*)0x7fff001fed36 = t857;
    *(uint8_t*)0x7fff001fed35 = t858;
    *(uint8_t*)0x7fff001fed34 = t859;
    *(uint8_t*)0x7fff001fed33 = t860;
    *(uint8_t*)0x7fff001fed32 = t861;
    *(uint8_t*)0x7fff001fed31 = t862;
    *(uint64_t*)0x7fff001fed30 = v9193;

    // 0x1410fc6e9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xfa;

    // 0x1410fc705: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9474;

    // 0x1410fc720: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t863;
    *(uint8_t*)0x7fff001fedb6 = t864;
    *(uint8_t*)0x7fff001fedb5 = t865;
    *(uint8_t*)0x7fff001fedb4 = t866;
    *(uint8_t*)0x7fff001fedb3 = t867;
    *(uint8_t*)0x7fff001fedb2 = t868;
    *(uint8_t*)0x7fff001fedb1 = t869;
    *(uint64_t*)0x7fff001fedb0 = v9239;

    // 0x1410fc759: cmp r8, rcx
    *(bytes<0>*)<sym> = t870;

    // 0x1410fc78b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9639;

    // 0x1410fc799: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t871;
    *(uint8_t*)0x7fff001fed3e = t872;
    *(uint8_t*)0x7fff001fed3d = t873;
    *(uint8_t*)0x7fff001fed3c = t874;
    *(uint8_t*)0x7fff001fed3b = t875;
    *(uint8_t*)0x7fff001fed3a = t876;
    *(uint8_t*)0x7fff001fed39 = t877;
    *(uint64_t*)0x7fff001fed38 = v9668;

    // 0x1410fc7a9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t878;
    *(uint8_t*)0x7fff001fed86 = t879;
    *(uint8_t*)0x7fff001fed85 = t880;
    *(uint8_t*)0x7fff001fed84 = t881;
    *(uint8_t*)0x7fff001fed83 = t882;
    *(uint8_t*)0x7fff001fed82 = t883;
    *(uint8_t*)0x7fff001fed81 = t884;
    *(uint64_t*)0x7fff001fed80 = v9293;

    // 0x1410fc7b6: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9491;

    // 0x1410fc87c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9929;

    // 0x1410fc8a4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9975;

    // 0x1410fc8b9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t885;
    *(uint8_t*)0x7fff001fee16 = t886;
    *(uint8_t*)0x7fff001fee15 = t887;
    *(uint8_t*)0x7fff001fee14 = t888;
    *(uint8_t*)0x7fff001fee13 = t889;
    *(uint8_t*)0x7fff001fee12 = t890;
    *(uint8_t*)0x7fff001fee11 = t891;
    *(uint64_t*)0x7fff001fee10 = v10001;

    // 0x1410fc8c5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t892;
    *(uint8_t*)0x7fff001fed6e = t893;
    *(uint8_t*)0x7fff001fed6d = t894;
    *(uint8_t*)0x7fff001fed6c = t895;
    *(uint8_t*)0x7fff001fed6b = t896;
    *(uint8_t*)0x7fff001fed6a = t897;
    *(uint8_t*)0x7fff001fed69 = t898;
    *(uint64_t*)0x7fff001fed68 = v10016;

    // 0x1410fc8d3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t899;
    *(uint8_t*)0x7fff001fed66 = t900;
    *(uint8_t*)0x7fff001fed65 = t901;
    *(uint8_t*)0x7fff001fed64 = t902;
    *(uint8_t*)0x7fff001fed63 = t903;
    *(uint8_t*)0x7fff001fed62 = t904;
    *(uint8_t*)0x7fff001fed61 = t905;
    *(uint64_t*)0x7fff001fed60 = v10029;

    // 0x1410fc8e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t906;
    *(uint8_t*)0x7fff001fee06 = t907;
    *(uint8_t*)0x7fff001fee05 = t908;
    *(uint8_t*)0x7fff001fee04 = t909;
    *(uint8_t*)0x7fff001fee03 = t910;
    *(uint8_t*)0x7fff001fee02 = t911;
    *(uint8_t*)0x7fff001fee01 = t912;
    *(uint64_t*)0x7fff001fee00 = v10042;

    // 0x1410fc8ec: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t913;
    *(uint8_t*)0x7fff001fed4e = t914;
    *(uint8_t*)0x7fff001fed4d = t915;
    *(uint8_t*)0x7fff001fed4c = t916;
    *(uint8_t*)0x7fff001fed4b = t917;
    *(uint8_t*)0x7fff001fed4a = t918;
    *(uint8_t*)0x7fff001fed49 = t919;
    *(uint64_t*)0x7fff001fed48 = v10055;

    // 0x1410fc917: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10078;

    // 0x1410fc959: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10139;

    // 0x1410fc976: cmp rax, rcx
    *(bytes<0>*)<sym> = t920;

    // 0x1410fc9b1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t921;
    *(uint8_t*)0x7fff001fede6 = t922;
    *(uint8_t*)0x7fff001fede5 = t923;
    *(uint8_t*)0x7fff001fede4 = t924;
    *(uint8_t*)0x7fff001fede3 = t925;
    *(uint8_t*)0x7fff001fede2 = t926;
    *(uint8_t*)0x7fff001fede1 = t927;
    *(uint64_t*)0x7fff001fede0 = v10256;

    // 0x1410fc9f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t928;
    *(uint8_t*)0x7fff001fee1e = t929;
    *(uint8_t*)0x7fff001fee1d = t930;
    *(uint8_t*)0x7fff001fee1c = t931;
    *(uint8_t*)0x7fff001fee1b = t932;
    *(uint8_t*)0x7fff001fee1a = t933;
    *(uint8_t*)0x7fff001fee19 = t934;
    *(uint64_t*)0x7fff001fee18 = v10348;

    // 0x1410fcab4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10198;

    // 0x1410fcb05: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10727;

    // 0x1410fcb1d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10765;

    // 0x1410fcb4c: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = t935;
    *(uint8_t*)0x7fff001fee46 = t936;
    *(uint8_t*)0x7fff001fee45 = t937;
    *(uint8_t*)0x7fff001fee44 = t938;
    *(uint8_t*)0x7fff001fee43 = t939;
    *(uint8_t*)0x7fff001fee42 = t940;
    *(uint8_t*)0x7fff001fee41 = t941;
    *(uint64_t*)0x7fff001fee40 = v10830;

    // 0x1410fcb4f: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t942;
    *(uint8_t*)0x7fff001fee4e = t943;
    *(uint8_t*)0x7fff001fee4d = t944;
    *(uint8_t*)0x7fff001fee4c = t945;
    *(uint8_t*)0x7fff001fee4b = t946;
    *(uint8_t*)0x7fff001fee4a = t947;
    *(uint8_t*)0x7fff001fee49 = t948;
    *(uint64_t*)0x7fff001fee48 = v10662;

    // 0x1410fcb63: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10872;

    // 0x1410fcb6a: movzx r8d, r8b
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x1410fcbbb: or ecx, eax
    *(bytes<0>*)<sym> = t951;

    // 0x1410fcbbd: cmp rsi, r11
    *(bytes<0>*)<sym> = v10961;

    // 0x1410fcbc0: adc r9d, eax
    *(bytes<0>*)<sym> = t952;

    // 0x1410fcbc6: cmp rsi, r15
    *(bytes<0>*)<sym> = t953;

    // 0x1410fcbc9: sbb r9d, ecx
    *(bytes<0>*)<sym> = t954;

    // 0x1410fcbfa: or ecx, r11d
    *(bytes<0>*)<sym> = t955;

    // 0x1410fcbfd: cmp rsi, r12
    *(bytes<0>*)<sym> = v11064;

    // 0x1410fcc00: adc r15d, r11d
    *(bytes<0>*)<sym> = t956;

    // 0x1410fcc06: cmp rsi, rax
    *(bytes<0>*)<sym> = t957;

    // 0x1410fcc09: sbb r15d, ecx
    *(bytes<0>*)<sym> = t958;

    // 0x1410fcc0c: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t959;
    *(uint8_t*)0x7fff001fee76 = t960;
    *(uint8_t*)0x7fff001fee75 = t961;
    *(uint8_t*)0x7fff001fee74 = t962;
    *(uint8_t*)0x7fff001fee73 = t963;
    *(uint8_t*)0x7fff001fee72 = t964;
    *(uint8_t*)0x7fff001fee71 = t965;
    *(uint64_t*)0x7fff001fee70 = v10789;

    // 0x1410fcc58: or edi, esi
    *(bytes<0>*)<sym> = t966;

    // 0x1410fcc5a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fcc5d: adc r13d, esi
    *(bytes<0>*)<sym> = t966;

    // 0x1410fcc63: cmp rdx, r14
    *(bytes<0>*)<sym> = t967;

    // 0x1410fcc66: sbb r13d, edi
    *(bytes<0>*)<sym> = t968;

    // 0x1410fcc69: mov qword ptr [rbx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t969;
    *(uint8_t*)0x7fff001feece = t970;
    *(uint8_t*)0x7fff001feecd = t971;
    *(uint8_t*)0x7fff001feecc = t972;
    *(uint8_t*)0x7fff001feecb = t973;
    *(uint8_t*)0x7fff001feeca = t974;
    *(uint8_t*)0x7fff001feec9 = t975;
    *(uint64_t*)0x7fff001feec8 = v10921;

    // 0x1410fcc8b: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t976;
    *(uint8_t*)0x7fff001fef2e = t977;
    *(uint8_t*)0x7fff001fef2d = t978;
    *(uint8_t*)0x7fff001fef2c = t979;
    *(uint8_t*)0x7fff001fef2b = t980;
    *(uint8_t*)0x7fff001fef2a = t981;
    *(uint8_t*)0x7fff001fef29 = t982;
    *(uint64_t*)0x7fff001fef28 = v11341;

    // 0x1410fcd8c: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t983;
    *(uint8_t*)0x7fff001fef36 = t984;
    *(uint8_t*)0x7fff001fef35 = t985;
    *(uint8_t*)0x7fff001fef34 = t986;
    *(uint8_t*)0x7fff001fef33 = t987;
    *(uint8_t*)0x7fff001fef32 = t988;
    *(uint8_t*)0x7fff001fef31 = t989;
    *(uint64_t*)0x7fff001fef30 = v11577;

    // 0x1410fcdb6: mov qword ptr [rdx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t990;
    *(uint8_t*)0x7fff001fef96 = t991;
    *(uint8_t*)0x7fff001fef95 = t992;
    *(uint8_t*)0x7fff001fef94 = t993;
    *(uint8_t*)0x7fff001fef93 = t994;
    *(uint8_t*)0x7fff001fef92 = t995;
    *(uint8_t*)0x7fff001fef91 = t996;
    *(uint64_t*)0x7fff001fef90 = v11621;

    // 0x1410fcdc0: mov qword ptr [rdx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t997;
    *(uint8_t*)0x7fff001fef9e = t998;
    *(uint8_t*)0x7fff001fef9d = t999;
    *(uint8_t*)0x7fff001fef9c = t1000;
    *(uint8_t*)0x7fff001fef9b = t1001;
    *(uint8_t*)0x7fff001fef9a = t1002;
    *(uint8_t*)0x7fff001fef99 = t1003;
    *(uint64_t*)0x7fff001fef98 = v11636;

    // 0x1410fcdce: and eax, r11d
    *(bytes<0>*)<sym> = t1004;

    // 0x1410fcde3: and eax, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x1410fcdf3: and eax, 1
    *(bytes<0>*)<sym> = t1006;

    // 0x1410fce04: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1007;
    *(uint8_t*)0x7fff001fefb6 = t1008;
    *(uint8_t*)0x7fff001fefb5 = t1009;
    *(uint8_t*)0x7fff001fefb4 = t1010;
    *(uint8_t*)0x7fff001fefb3 = t1011;
    *(uint8_t*)0x7fff001fefb2 = t1012;
    *(uint8_t*)0x7fff001fefb1 = t1013;
    *(uint64_t*)0x7fff001fefb0 = v11730;

    // 0x1410fce4a: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11815;

    // 0x1410fce86: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1014;
    *(uint8_t*)0x7fff001fefe6 = t1015;
    *(uint8_t*)0x7fff001fefe5 = t1016;
    *(uint8_t*)0x7fff001fefe4 = t1017;
    *(uint8_t*)0x7fff001fefe3 = t1018;
    *(uint8_t*)0x7fff001fefe2 = t1019;
    *(uint8_t*)0x7fff001fefe1 = t1020;
    *(uint64_t*)0x7fff001fefe0 = v11880;

    // 0x140449622: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x140449627;

    // 0x14044962f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x140449633;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1021;
    *(uint8_t*)0x7fff001feff6 = t1022;
    *(uint8_t*)0x7fff001feff5 = t1023;
    *(uint8_t*)0x7fff001feff4 = t1024;
    *(uint8_t*)0x7fff001feff3 = t1025;
    *(uint8_t*)0x7fff001feff2 = t1026;
    *(uint8_t*)0x7fff001feff1 = t1027;
    *(uint64_t*)0x7fff001feff0 = v12103;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1028;
    *(uint8_t*)0x7fff001fefee = t1029;
    *(uint8_t*)0x7fff001fefed = t1030;
    *(uint8_t*)0x7fff001fefec = t1031;
    *(uint8_t*)0x7fff001fefeb = t1032;
    *(uint8_t*)0x7fff001fefea = t1033;
    *(uint8_t*)0x7fff001fefe9 = t1034;
    *(uint64_t*)0x7fff001fefe8 = v12111;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1035;
    *(uint8_t*)0x7fff001fefe6 = t1036;
    *(uint8_t*)0x7fff001fefe5 = t1037;
    *(uint8_t*)0x7fff001fefe4 = t1038;
    *(uint8_t*)0x7fff001fefe3 = t1039;
    *(uint8_t*)0x7fff001fefe2 = t1040;
    *(uint8_t*)0x7fff001fefe1 = t1041;
    *(uint64_t*)0x7fff001fefe0 = v12143;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1042;
    *(uint8_t*)0x7fff001fefde = t1043;
    *(uint8_t*)0x7fff001fefdd = t1044;
    *(uint8_t*)0x7fff001fefdc = t1045;
    *(uint8_t*)0x7fff001fefdb = t1046;
    *(uint8_t*)0x7fff001fefda = t1047;
    *(uint8_t*)0x7fff001fefd9 = t1048;
    *(uint64_t*)0x7fff001fefd8 = v12141;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;
```
