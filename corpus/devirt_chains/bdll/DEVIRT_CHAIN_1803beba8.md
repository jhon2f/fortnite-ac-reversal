# Devirtualized pseudocode — chain bdll_1803beba8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803beba8` |
| seed | `0x133f5a65258a2de1` |
| insns_emulated | `3946` |
| expected_insns | `2414` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe509c0d618e5e2c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1293 |
| raw mem_writes | 6398 |
| stmts after lifting | 2745 |
| constant-only writes before fold | 1144 |
| constant-only writes after fold  | 1144 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x6e9b2f1cb4753f08
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe509c0d618e5e2c6
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3468 & v3466)
    t3 = (0x4 + v3322)
    t4 = (v3477 & v3466)
    t5 = (v3486 >> 0x25)
    t6 = zext<?>(v3516)
    t7 = zext<?>(v3521)
    t8 = (v3522 << 0x25)
    t9 = (v3534 | v3479)
   t10 = (v3548 - v3541)
   t11 = (v3616 & v3466)
   t12 = zext<?>(v3633)
   t13 = zext<?>(v3649)
   t14 = zext<?>(v3666)
   t15 = (v3597 + 0xc)
   t16 = (v3683 & v3466)
   t17 = zext<?>(v3708)
   t18 = zext<?>(v3717)
   t19 = zext<?>(v3725)
   t20 = -(v3733)
   t21 = (v3735 & v3466)
   t22 = -(v3322)
   t23 = zext<?>(v3779)
   t24 = zext<?>(v3782)
   t25 = zext<?>(v3798)
   t26 = (v3763 & v3466)
   t27 = zext<?>(v3833)
   t28 = zext<?>(v3855)
   t29 = zext<?>(v3863)
   t30 = concat(extract<63:8>(v3871), (extract<7:0>(v3863) & extract<7:0>(v3725)))
   t31 = concat(extract<63:8>(v3871), ((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725)))
   t32 = (v3675 << 0x25)
   t33 = (v3887 | v3618)
   t34 = (v3914 ^ v3901)
   t35 = (v3916 * v3901)
   t36 = (v3927 >> 0x3c)
   t37 = (v3936 >> 0x20)
   t38 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t39 = (v3945 ^ v3923)
   t40 = (v3961 ^ v3959)
   t41 = (v3963 * v3959)
   t42 = (v3974 >> 0x3c)
   t43 = (v3983 >> 0x20)
   t44 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t45 = (v3952 * v3901)
   t46 = (v3992 ^ v3970)
   t47 = (v4003 * v3959)
   t48 = (v4010 ^ v3999)
   t49 = (v4023 ^ v4021)
   t50 = (v4025 * v4021)
   t51 = (v4036 >> 0x3c)
   t52 = (v4045 >> 0x20)
   t53 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
   t54 = (v4061 ^ v4014)
   t55 = (v4054 ^ v4032)
   t56 = (v4070 * v4021)
   t57 = (v4077 ^ v3999)
   t58 = (v4088 ^ v4081)
   t59 = (v4090 | v4063)
   t60 = (v3894 ^ v4104)
   t61 = (v4106 * v4104)
   t62 = (v4117 >> 0x3c)
   t63 = (v4126 >> 0x20)
   t64 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t65 = (v4135 ^ v4113)
   t66 = (v4142 * v4104)
   t67 = (v4149 ^ v3999)
   t68 = (v4160 ^ v4153)
   t69 = (v4162 | v4097)
   t70 = concat(extract<63:8>(v3871), ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725))))
   t71 = concat(extract<63:8>(v4169), ((v4174 == 0) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v4169), (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725)))))
   t73 = concat(extract<63:8>(v3864), (extract<7:0>(v3863) & (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725))))))
   t74 = concat(extract<63:8>(v3864), ((extract<7:0>(v3863) & (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725))))) ^ (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725))))))
   t75 = zext<?>(v4202)
   t76 = (v4203 | v3366)
   t77 = (v3550 * v4216)
   t78 = (v4231 - v3541)
   t79 = (v3541 + v4223)
   t80 = (v4233 - v4223)
   t81 = (v4367 - v3322)
   t82 = (v4401 | v4227)
   t83 = (v4564 | v4557)
   t84 = (v4584 * v4369)
   t85 = (v4595 - v3322)
   t86 = (v4599 - v4591)
   t87 = (v4591 + v3322)
   t88 = (0x8 + v4597)
   t89 = (v4631 & v4633)
   t90 = zext<?>(v4652)
   t91 = (v4653 << 0x25)
   t92 = (v4717 | v4635)
   t93 = (v4984 - v4724)
   t94 = (v5057 | v5044)
   t95 = (v4986 * v5059)
   t96 = (v5070 - v4724)
   t97 = (v4724 + v5066)
   t98 = (v5072 - v5066)
   t99 = (v5113 - v5115)
  t100 = (v5117 * v5059)
  t101 = (v5129 - v5115)
  t102 = (v5125 + v5115)
  t103 = (v5131 - v5125)
  t104 = (v5151 ^ v5149)
  t105 = (v5153 * v5149)
  t106 = (v5164 >> 0x3c)
  t107 = (v5173 >> 0x20)
  t108 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
  t109 = (v5182 ^ v5160)
  t110 = (v5198 ^ v5196)
  t111 = (v5200 * v5196)
  t112 = (v5211 >> 0x3c)
  t113 = (v5220 >> 0x20)
  t114 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
  t115 = (v5189 * v5149)
  t116 = (v5229 ^ v5207)
  t117 = (v5240 * v5196)
  t118 = (v5236 ^ v5247)
  t119 = (v5260 ^ v5258)
  t120 = (v5262 * v5258)
  t121 = (v5273 >> 0x3c)
  t122 = (v5282 >> 0x20)
  t123 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t124 = (v5298 ^ v5251)
  t125 = (v5291 ^ v5269)
  t126 = (v5307 * v5258)
  t127 = (v5314 ^ v5247)
  t128 = (v5325 ^ v5318)
  t129 = (v5327 | v5300)
  t130 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
  t131 = (v5396 ^ v5394)
  t132 = (v5398 * v5394)
  t133 = (v5409 >> 0x3c)
  t134 = (v5418 >> 0x20)
  t135 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
  t136 = (v5427 ^ v5405)
  t137 = (v5439 * v5394)
  t138 = (v5446 ^ v5247)
  t139 = (v5457 ^ v5450)
  t140 = concat(0x0, ((v5464 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5481)
  t142 = zext<?>(v5499)
  t143 = (v5518 | v5500)
  t144 = (v5359 * v5520)
  t145 = (v5489 - v5527)
  t146 = (v5552 + v5527)
  t147 = zext<?>(v5580)
  t148 = (v4597 + v5599)
  t149 = (v5603 & v5605)
  t150 = zext<?>(v5624)
  t151 = zext<?>(v5627)
  t152 = (v5628 << 0x25)
  t153 = (v5640 | v5607)
  t154 = (v5720 & v5605)
  t155 = zext<?>(v5739)
  t156 = zext<?>(v5756)
  t157 = (v5712 + v5773)
  t158 = (v5775 & v5605)
  t159 = zext<?>(v5800)
  t160 = zext<?>(v5809)
  t161 = zext<?>(v5817)
  t162 = -(v4597)
  t163 = (v5855 & v5729)
  t164 = concat(0x0, (((~(v5877) & ~(v5881)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5898)
  t166 = zext<?>(v5918)
  t167 = zext<?>(v5932)
  t168 = zext<?>(v5940)
  t169 = concat(extract<63:8>(v5948), (extract<7:0>(v5940) & extract<7:0>(v5817)))
  t170 = concat(extract<63:8>(v5948), ((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817)))
  t171 = (v5765 << 0x25)
  t172 = (v5964 | v5722)
  t173 = (v5980 ^ v5978)
  t174 = (v5982 * v5978)
  t175 = (v5993 >> 0x3c)
  t176 = (v6002 >> 0x20)
  t177 = (v6004 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
  t178 = (v6011 ^ v5989)
  t179 = (v6027 ^ v6025)
  t180 = (v6029 * v6025)
  t181 = (v6040 >> 0x3c)
  t182 = (v6049 >> 0x20)
  t183 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
  t184 = (v6018 * v5978)
  t185 = (v6058 ^ v6036)
  t186 = (v6069 * v6025)
  t187 = (v6065 ^ v6076)
  t188 = (v6089 ^ v6087)
  t189 = (v6091 * v6087)
  t190 = (v6102 >> 0x3c)
  t191 = (v6111 >> 0x20)
  t192 = (v6113 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
  t193 = (v6127 ^ v6080)
  t194 = (v6120 ^ v6098)
  t195 = (v6136 * v6087)
  t196 = (v6143 ^ v6076)
  t197 = (v6154 ^ v6147)
  t198 = (v6156 | v6129)
  t199 = (v6172 ^ v6170)
  t200 = (v6174 * v6170)
  t201 = (v6185 >> 0x3c)
  t202 = (v6194 >> 0x20)
  t203 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
  t204 = (v6203 ^ v6181)
  t205 = (v6210 * v6170)
  t206 = (v6217 ^ v6076)
  t207 = (v6228 ^ v6221)
  t208 = (v6230 | v6163)
  t209 = concat(extract<63:8>(v5948), ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817))))
  t210 = concat(extract<63:8>(v6163), ((v6242 == 0) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v6163), (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817)))))
  t212 = concat(extract<63:8>(v5941), (extract<7:0>(v5940) & (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817))))))
  t213 = concat(extract<63:8>(v5941), ((extract<7:0>(v5940) & (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817))))) ^ (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817))))))
  t214 = zext<?>(v6270)
  t215 = (v6271 | v5531)
  t216 = (v6284 * (v4971 - v5647))
  t217 = (v6363 - v5671)
  t218 = (v6365 - v6331)
  t219 = (v5601 ^ v6413)
  t220 = (v6415 * v6413)
  t221 = (v6426 >> 0x3c)
  t222 = (v6435 >> 0x20)
  t223 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
  t224 = (v6444 ^ v6422)
  t225 = (v6460 * v6413)
  t226 = (v6467 ^ v5247)
  t227 = (v6495 * v4203)
  t228 = (v6471 - v6547)
  t229 = (v6594 + v6586)
  t230 = (v6596 * v5581)
  t231 = (v6547 + v6604)
  t232 = (v6634 - v6608)
  t233 = (v6648 + v6636)
  t234 = (v6644 + v6586)
  t235 = (v6658 - v6621)
  t236 = (v6670 - v6666)
  t237 = (v6686 + v6678)
  t238 = (v6700 ^ v6696)
  t239 = (v6702 * v6696)
  t240 = (v6713 >> 0x3c)
  t241 = (v6722 >> 0x20)
  t242 = (v6724 >> (zext<64>(extract<7:0>(v6715)) & 0x3f))
  t243 = (v6731 ^ v6709)
  t244 = (v6747 ^ v6745)
  t245 = (v6749 * v6745)
  t246 = (v6760 >> 0x3c)
  t247 = (v6769 >> 0x20)
  t248 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t249 = (v6738 * v6696)
  t250 = (v6778 ^ v6756)
  t251 = (v6789 * v6745)
  t252 = (v6785 ^ v6796)
  t253 = (v6809 ^ v6807)
  t254 = (v6811 * v6807)
  t255 = (v6822 >> 0x3c)
  t256 = (v6831 >> 0x20)
  t257 = (v6833 >> (zext<64>(extract<7:0>(v6824)) & 0x3f))
  t258 = (v6847 ^ v6800)
  t259 = (v6840 ^ v6818)
  t260 = (v6856 * v6807)
  t261 = (v6863 ^ v6796)
  t262 = (v6874 ^ v6867)
  t263 = (v6876 | v6849)
  t264 = (v6892 ^ v6890)
  t265 = (v6894 * v6890)
  t266 = (v6905 >> 0x3c)
  t267 = (v6914 >> 0x20)
  t268 = (v6916 >> (zext<64>(extract<7:0>(v6907)) & 0x3f))
  t269 = (v6923 ^ v6901)
  t270 = (v6930 * v6890)
  t271 = (v6937 ^ v6796)
  t272 = (v6948 ^ v6941)
  t273 = (v6688 * v5500)
  t274 = -(v6996)
  t275 = (v6998 - v6666)
  t276 = (v7006 - v6966)
  t277 = (v7014 + v7022)
  t278 = (v6950 | v6883)
  t279 = (v6331 + v7050)
  t280 = concat(0x0, ((v7048 == 1) ? 0x1 : 0x0))
  t281 = (v6698 ^ v7056)
  t282 = (v7058 * v7056)
  t283 = (v7069 >> 0x3c)
  t284 = (v7078 >> 0x20)
  t285 = (v7080 >> (zext<64>(extract<7:0>(v7071)) & 0x3f))
  t286 = (v7087 ^ v7065)
  t287 = (v7116 * v7056)
  t288 = (v7123 ^ v6796)
  t289 = (v7145 - v6994)
  t290 = (v7147 - v6666)
  t291 = (v7155 - v6966)
  t292 = (v7179 + v7171)
  t293 = (v6547 + v3192)
  t294 = (v7189 + v6604)
  t295 = (v7197 + v6666)
  t296 = (v7205 + v6966)
  t297 = (v7229 + v7221)
  t298 = zext<?>(v7372)
  t299 = (v7375 | v7277)
  t300 = -(v7377)
  t301 = (v7384 + v7373)
  t302 = (v7392 + 0x1ff)
  t303 = (v7373 + v7277)
  t304 = concat(0x0, ((v7425 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7441)
  t306 = (v7442 << 0x25)
  t307 = (v7400 & v7354)
  t308 = (v7457 | v7450)
  t309 = zext<?>(v7760)
  t310 = (v7730 * v7768)
  t311 = (v7792 - v7786)
  t312 = (v7808 * v7836)
  t313 = (v7843 + v7800)
  t314 = (v7889 ^ v7885)
  t315 = (v7891 * v7885)
  t316 = (v7902 >> 0x3c)
  t317 = (v7911 >> 0x20)
  t318 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t319 = (v7887 ^ v7927)
  t320 = (v7929 * v7927)
  t321 = (v7940 >> 0x3c)
  t322 = (v7949 >> 0x20)
  t323 = (v7951 >> (zext<64>(extract<7:0>(v7942)) & 0x3f))
  t324 = (v7920 ^ v7898)
  t325 = (v7965 * v7885)
  t326 = (v7958 ^ v7936)
  t327 = (v7976 * v7927)
  t328 = (v7983 ^ v7972)
  t329 = (v7994 ^ v7987)
  t330 = (v7996 + v8003)
  t331 = (v8007 & v8009)
  t332 = (v8011 + v8011)
  t333 = (v8005 + v8009)
  t334 = (v8026 - v8018)
  t335 = (v8038 >> 0x24)
  t336 = (v8005 >> 0x24)
  t337 = zext<?>(v8058)
  t338 = (v7877 ^ v8009)
  t339 = (v8075 - v8066)
  t340 = (v8085 * v8077)
  t341 = (v8066 + v8087)
  t342 = (v8047 & v8099)
  t343 = (v8028 & v8099)
  t344 = (v8115 >> 0x25)
  t345 = (v8124 >> 0x25)
  t346 = zext<?>(v8141)
  t347 = (v8030 & v8099)
  t348 = zext<?>(v8167)
  t349 = (v8168 << 0x25)
  t350 = (v8176 | v8150)
  t351 = (v8201 - v8091)
  t352 = (v8213 * v8203)
  t353 = (v8087 + v8215)
  t354 = (v8077 - v8219)
  t355 = (v8235 * v8073)
  t356 = (v8215 + v8243)
  t357 = (v8203 - v8247)
  t358 = (v8247 + v8091)
  t359 = (v8237 - v8091)
  t360 = (v8265 - v8215)
  t361 = (v8273 - v8243)
  t362 = (v8249 * v8289)
  t363 = (v8257 + v8291)
  t364 = (v8281 - v8291)
  t365 = (v8325 + 0x27)
  t366 = (v8327 & v8157)
  t367 = zext<?>(v8354)
  t368 = (v8355 << 0x25)
  t369 = (v8363 | v8350)
  t370 = (v8377 << 0x25)
  t371 = (v8379 + v5857)
  t372 = (v8386 - v8370)
  t373 = (v8394 * v7768)
  t374 = (v8402 + v8370)
  t375 = (v8414 - v8406)
  t376 = (v8428 * v8416)
  t377 = (v8434 - v8424)
  t378 = (v8436 - v8430)
  t379 = (v8416 - v8430)
  t380 = (v8430 + v8424)
  t381 = (v8468 * v8211)
  t382 = (v8452 - v8470)
  t383 = (v8444 - v8470)
  t384 = (v8460 + v8470)
  t385 = (v8482 - v8500)
  t386 = (v8474 - v8500)
  t387 = (v8490 + v8500)
  t388 = (v8528 * v8289)
  t389 = (v8512 - v8530)
  t390 = (v8520 + v8530)
  t391 = (v8614 >> 0x9)
  t392 = (v8623 * v7768)
  t393 = (v8643 - v8635)
  t394 = (v8645 * v5520)
  t395 = (v8657 - v8635)
  t396 = (v8659 - v8653)
  t397 = (v8653 + v8635)
  t398 = (v8730 * v8732)
  t399 = (v8732 & 0xffffffffffffff00)
  t400 = (v8745 | v8738)
  t401 = (v8708 - v8747)
  t402 = (v8762 + v8754)
  t403 = (v8772 | v5044)
  t404 = (v8783 ^ v7987)
  t405 = (v8776 * v8764)
  t406 = (v8747 + v8792)
  t407 = (v8785 - v8796)
  t408 = (v8812 + v8804)
  t409 = (v8764 - v8792)
  t410 = (v8830 * v8814)
  t411 = (v8734 - v8796)
  t412 = (v8796 + v8832)
  t413 = (v8822 - v8832)
  t414 = (v8814 - v8832)
  t415 = (v8836 - v8832)
  t416 = (v8844 + v8878)
  t417 = (v8860 - v8878)
  t418 = (v8868 - v8878)
  t419 = (v8890 * v8289)
  t420 = (v8882 + v8906)
  t421 = (v8898 - v8906)
  t422 = (v8940 - v8942)
  t423 = (v8959 | v5374)
  t424 = concat(0x0, ((v8966 == 0) ? 0x1 : 0x0))
  t425 = concat(0x0, ((v8991 == 0) ? 0x1 : 0x0))
  t426 = zext<?>(v9082)
  t427 = concat(extract<63:8>(v9092), ~(v4201))
  t428 = zext<?>(v9097)
  t429 = zext<?>(v9100)
  t430 = zext<?>(v9108)
  t431 = (v9118 * v8944)
  t432 = (v9125 + v8942)
  t433 = (v9148 << 0x25)
  t434 = (v9150 + v3807)
  t435 = -(v9157)
  t436 = (v9157 * v9183)
  t437 = (v9189 * v8774)
  t438 = (v7996 - v9179)
  t439 = (v9201 - v9197)
  t440 = (v9209 + v9217)
  t441 = -(v9179)
  t442 = (v9179 + v9197)
  t443 = (v9240 - v9197)
  t444 = (v9248 - v9197)
  t445 = (v9280 * v9282)
  t446 = (v9256 + v9284)
  t447 = (v9264 - v9284)
  t448 = (v9219 - v9284)
  t449 = (v9272 - v9284)
  t450 = (v9288 + v9322)
  t451 = (v9304 - v9322)
  t452 = (v9334 * v9350)
  t453 = (v9326 + v9352)
  t454 = -(v9352)
  t455 = (v9445 + v9443)
  t456 = (v9487 * v8774)
  t457 = (v8774 * v9518)
  t458 = (v9520 + v3231)
  t459 = (v9495 + v9532)
  t460 = (v9534 * v9282)
  t461 = (v9495 - v9536)
  t462 = (v9540 + v9518)
  t463 = (v9540 - v9550)
  t464 = (v9532 + v9554)
  t465 = (v9562 * v9350)
  t466 = (v9554 - v9570)
  t467 = (v9574 + v9518)
  t468 = (v9536 + v9524)
  t469 = (v9594 + v9550)
  t470 = (v9602 + v9570)
  t471 = (v9626 + v9618)
  t472 = (v9628 + v7256)
  t473 = (v9822 * v9820)
  t474 = (v9828 >> 0x20)
  t475 = (v9837 >> 0x3c)
  t476 = (v9830 >> (zext<64>(extract<7:0>(v9839)) & 0x3f))
  t477 = (v9846 ^ v9824)
  t478 = (v9855 * v9820)
  t479 = (v9862 ^ v9818)
  t480 = (v9873 * v9866)
  t481 = -(v9875)
  t482 = (v9891 * v9866)
  t483 = -(v9893)
  t484 = (v9909 * v9866)
  t485 = -(v9911)
  t486 = (v9927 * v9866)
  t487 = (v9933 ^ v9818)
  t488 = (v9935 ^ v9929)
  t489 = (v9949 * v9866)
  t490 = (v9955 - v9951)
  t491 = extract<63:56>(v2059)
  t492 = extract<55:48>(v2059)
  t493 = extract<47:40>(v2059)
  t494 = extract<39:32>(v2059)
  t495 = extract<31:24>(v2059)
  t496 = extract<23:16>(v2059)
  t497 = extract<15:8>(v2059)
  t498 = extract<63:56>(v2050)
  t499 = extract<55:48>(v2050)
  t500 = extract<47:40>(v2050)
  t501 = extract<39:32>(v2050)
  t502 = extract<31:24>(v2050)
  t503 = extract<23:16>(v2050)
  t504 = extract<15:8>(v2050)
  t505 = extract<63:56>(v2056)
  t506 = extract<55:48>(v2056)
  t507 = extract<47:40>(v2056)
  t508 = extract<39:32>(v2056)
  t509 = extract<31:24>(v2056)
  t510 = extract<23:16>(v2056)
  t511 = extract<15:8>(v2056)
  t512 = extract<63:56>(v2048)
  t513 = extract<55:48>(v2048)
  t514 = extract<47:40>(v2048)
  t515 = extract<39:32>(v2048)
  t516 = extract<31:24>(v2048)
  t517 = extract<23:16>(v2048)
  t518 = extract<15:8>(v2048)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v2055)
  t527 = extract<55:48>(v2055)
  t528 = extract<47:40>(v2055)
  t529 = extract<39:32>(v2055)
  t530 = extract<31:24>(v2055)
  t531 = extract<23:16>(v2055)
  t532 = extract<15:8>(v2055)
  t533 = extract<63:56>(v2054)
  t534 = extract<55:48>(v2054)
  t535 = extract<47:40>(v2054)
  t536 = extract<39:32>(v2054)
  t537 = extract<31:24>(v2054)
  t538 = extract<23:16>(v2054)
  t539 = extract<15:8>(v2054)
  t540 = extract<63:56>(v2051)
  t541 = extract<55:48>(v2051)
  t542 = extract<47:40>(v2051)
  t543 = extract<39:32>(v2051)
  t544 = extract<31:24>(v2051)
  t545 = extract<23:16>(v2051)
  t546 = extract<15:8>(v2051)
  t547 = extract<63:56>(v2247)
  t548 = extract<55:48>(v2247)
  t549 = extract<47:40>(v2247)
  t550 = extract<39:32>(v2247)
  t551 = extract<31:24>(v2247)
  t552 = extract<23:16>(v2247)
  t553 = extract<15:8>(v2247)
  t554 = extract<63:56>(v2058)
  t555 = extract<55:48>(v2058)
  t556 = extract<47:40>(v2058)
  t557 = extract<39:32>(v2058)
  t558 = extract<31:24>(v2058)
  t559 = extract<23:16>(v2058)
  t560 = extract<15:8>(v2058)
  t561 = extract<63:56>(v2053)
  t562 = extract<55:48>(v2053)
  t563 = extract<47:40>(v2053)
  t564 = extract<39:32>(v2053)
  t565 = extract<31:24>(v2053)
  t566 = extract<23:16>(v2053)
  t567 = extract<15:8>(v2053)
  t568 = extract<63:56>(v2057)
  t569 = extract<55:48>(v2057)
  t570 = extract<47:40>(v2057)
  t571 = extract<39:32>(v2057)
  t572 = extract<31:24>(v2057)
  t573 = extract<23:16>(v2057)
  t574 = extract<15:8>(v2057)
  t575 = extract<63:56>(v3205)
  t576 = extract<55:48>(v3205)
  t577 = extract<47:40>(v3205)
  t578 = extract<39:32>(v3205)
  t579 = extract<31:24>(v3205)
  t580 = extract<23:16>(v3205)
  t581 = extract<15:8>(v3205)
  t582 = extract<63:56>(v3218)
  t583 = extract<55:48>(v3218)
  t584 = extract<47:40>(v3218)
  t585 = extract<39:32>(v3218)
  t586 = extract<31:24>(v3218)
  t587 = extract<23:16>(v3218)
  t588 = extract<15:8>(v3218)
  t589 = extract<63:56>(v3244)
  t590 = extract<55:48>(v3244)
  t591 = extract<47:40>(v3244)
  t592 = extract<39:32>(v3244)
  t593 = extract<31:24>(v3244)
  t594 = extract<23:16>(v3244)
  t595 = extract<15:8>(v3244)
  t596 = extract<63:56>(v3257)
  t597 = extract<55:48>(v3257)
  t598 = extract<47:40>(v3257)
  t599 = extract<39:32>(v3257)
  t600 = extract<31:24>(v3257)
  t601 = extract<23:16>(v3257)
  t602 = extract<15:8>(v3257)
  t603 = extract<63:56>(v3270)
  t604 = extract<55:48>(v3270)
  t605 = extract<47:40>(v3270)
  t606 = extract<39:32>(v3270)
  t607 = extract<31:24>(v3270)
  t608 = extract<23:16>(v3270)
  t609 = extract<15:8>(v3270)
  t610 = extract<63:56>(v3283)
  t611 = extract<55:48>(v3283)
  t612 = extract<47:40>(v3283)
  t613 = extract<39:32>(v3283)
  t614 = extract<31:24>(v3283)
  t615 = extract<23:16>(v3283)
  t616 = extract<15:8>(v3283)
  t617 = extract<63:56>(v3296)
  t618 = extract<55:48>(v3296)
  t619 = extract<47:40>(v3296)
  t620 = extract<39:32>(v3296)
  t621 = extract<31:24>(v3296)
  t622 = extract<23:16>(v3296)
  t623 = extract<15:8>(v3296)
  t624 = extract<63:56>(v3309)
  t625 = extract<55:48>(v3309)
  t626 = extract<47:40>(v3309)
  t627 = extract<39:32>(v3309)
  t628 = extract<31:24>(v3309)
  t629 = extract<23:16>(v3309)
  t630 = extract<15:8>(v3309)
  t631 = (v3479 - v3470)
  t632 = extract<63:56>(v3470)
  t633 = extract<55:48>(v3470)
  t634 = extract<47:40>(v3470)
  t635 = extract<39:32>(v3470)
  t636 = extract<31:24>(v3470)
  t637 = extract<23:16>(v3470)
  t638 = extract<15:8>(v3470)
  t639 = extract<31:0>(v3488)
  t640 = (v3516 + zext<?>(v3497))
  t641 = (v3618 - v3503)
  t642 = extract<31:0>(v3519)
  t643 = extract<63:56>(v3519)
  t644 = extract<55:48>(v3519)
  t645 = extract<47:40>(v3519)
  t646 = extract<39:32>(v3519)
  t647 = extract<31:24>(v3519)
  t648 = extract<23:16>(v3519)
  t649 = extract<15:8>(v3519)
  t650 = (v3633 + zext<?>(v3627))
  t651 = ((v3649 + 0xffffffff) + 0x1)
  t652 = (v3691 - 0xc)
  t653 = (v3666 + zext<?>(v3700))
  t654 = (v3708 >> 0x1a)
  t655 = (v3717 & 0x1)
  t656 = extract<63:56>(v3743)
  t657 = extract<55:48>(v3743)
  t658 = extract<47:40>(v3743)
  t659 = extract<39:32>(v3743)
  t660 = extract<31:24>(v3743)
  t661 = extract<23:16>(v3743)
  t662 = extract<15:8>(v3743)
  t663 = (v3743 - 0x1)
  t664 = extract<31:0>(v3636)
  t665 = (v3779 - (0xffffffff + zext<?>(v3773)))
  t666 = extract<31:24>(v3782)
  t667 = extract<23:16>(v3782)
  t668 = extract<15:8>(v3782)
  t669 = -(v3782)
  t670 = extract<63:56>(v3807)
  t671 = extract<55:48>(v3807)
  t672 = extract<47:40>(v3807)
  t673 = extract<39:32>(v3807)
  t674 = extract<31:24>(v3807)
  t675 = extract<23:16>(v3807)
  t676 = extract<15:8>(v3807)
  t677 = (v3798 + zext<?>(v3827))
  t678 = extract<63:56>(v3834)
  t679 = extract<55:48>(v3834)
  t680 = extract<47:40>(v3834)
  t681 = extract<39:32>(v3834)
  t682 = extract<31:24>(v3833)
  t683 = extract<23:16>(v3833)
  t684 = extract<15:8>(v3833)
  t685 = (v3833 >> 0x1a)
  t686 = (v3855 & 0x1)
  t687 = ((extract<7:0>(v3863) & (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725))))) ^ (((v4174 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3863) & extract<7:0>(v3725)) ^ extract<7:0>(v3725)))))
  t688 = zext<?>(v4201)
  t689 = extract<63:56>(v4203)
  t690 = extract<55:48>(v4203)
  t691 = extract<47:40>(v4203)
  t692 = extract<39:32>(v4203)
  t693 = extract<31:24>(v4202)
  t694 = extract<23:16>(v4202)
  t695 = extract<15:8>(v4202)
  t696 = extract<63:56>(v4227)
  t697 = extract<55:48>(v4227)
  t698 = extract<47:40>(v4227)
  t699 = extract<39:32>(v4227)
  t700 = extract<31:24>(v4227)
  t701 = extract<23:16>(v4227)
  t702 = extract<15:8>(v4227)
  t703 = (v4635 - 0x8)
  t704 = (extract<31:0>(v4650) + zext<?>(v4644))
  t705 = extract<63:56>(v5374)
  t706 = extract<55:48>(v5374)
  t707 = extract<47:40>(v5374)
  t708 = extract<39:32>(v5374)
  t709 = extract<31:24>(v5374)
  t710 = extract<23:16>(v5374)
  t711 = extract<15:8>(v5374)
  t712 = extract<63:56>(v5459)
  t713 = extract<55:48>(v5459)
  t714 = extract<47:40>(v5459)
  t715 = extract<39:32>(v5459)
  t716 = extract<31:24>(v5459)
  t717 = extract<23:16>(v5459)
  t718 = extract<15:8>(v5459)
  t719 = (extract<31:0>(v5479) & extract<31:0>(v5392))
  t720 = (0x1 & v5481)
  t721 = extract<63:56>(v5500)
  t722 = extract<55:48>(v5500)
  t723 = extract<47:40>(v5500)
  t724 = extract<39:32>(v5500)
  t725 = extract<31:24>(v5499)
  t726 = extract<23:16>(v5499)
  t727 = extract<15:8>(v5499)
  t728 = extract<63:56>(v5520)
  t729 = extract<55:48>(v5520)
  t730 = extract<47:40>(v5520)
  t731 = extract<39:32>(v5520)
  t732 = extract<31:24>(v5520)
  t733 = extract<23:16>(v5520)
  t734 = extract<15:8>(v5520)
  t735 = (v5481 & concat(v4210, v4211, v4212, v4213))
  t736 = extract<63:56>(v5581)
  t737 = extract<55:48>(v5581)
  t738 = extract<47:40>(v5581)
  t739 = extract<39:32>(v5581)
  t740 = extract<31:24>(v5580)
  t741 = extract<23:16>(v5580)
  t742 = extract<15:8>(v5580)
  t743 = (v5607 - v5599)
  t744 = extract<31:0>(v5622)
  t745 = ((v5624 + 0xffffffff) + zext<?>(v5616))
  t746 = extract<63:56>((v4971 - v5647))
  t747 = extract<55:48>((v4971 - v5647))
  t748 = extract<47:40>((v4971 - v5647))
  t749 = extract<39:32>((v4971 - v5647))
  t750 = extract<31:24>((v4971 - v5647))
  t751 = extract<23:16>((v4971 - v5647))
  t752 = extract<15:8>((v4971 - v5647))
  t753 = (v4971 - v5647)
  t754 = extract<63:56>(v5647)
  t755 = extract<55:48>(v5647)
  t756 = extract<47:40>(v5647)
  t757 = extract<39:32>(v5647)
  t758 = extract<31:24>(v5647)
  t759 = extract<23:16>(v5647)
  t760 = extract<15:8>(v5647)
  t761 = (v5722 - v3470)
  t762 = (extract<31:0>(v5622) + zext<?>(v5733))
  t763 = ((v5739 + 0xffffffff) + 0x1)
  t764 = (v5783 - v5773)
  t765 = (v5756 + zext<?>(v5792))
  t766 = (v5800 >> 0x1a)
  t767 = (v5809 & 0x1)
  t768 = extract<63:56>(v5825)
  t769 = extract<55:48>(v5825)
  t770 = extract<47:40>(v5825)
  t771 = extract<39:32>(v5825)
  t772 = extract<31:24>(v5825)
  t773 = extract<23:16>(v5825)
  t774 = extract<15:8>(v5825)
  t775 = extract<63:56>(v5857)
  t776 = extract<55:48>(v5857)
  t777 = extract<47:40>(v5857)
  t778 = extract<39:32>(v5857)
  t779 = extract<31:24>(v5857)
  t780 = extract<23:16>(v5857)
  t781 = extract<15:8>(v5857)
  t782 = (v3743 - v5857)
  t783 = extract<63:56>(v5899)
  t784 = extract<55:48>(v5899)
  t785 = extract<47:40>(v5899)
  t786 = extract<39:32>(v5899)
  t787 = extract<31:24>(v5898)
  t788 = extract<23:16>(v5898)
  t789 = extract<15:8>(v5898)
  t790 = extract<31:0>((v5899 + v5885))
  t791 = extract<63:56>(v5919)
  t792 = extract<55:48>(v5919)
  t793 = extract<47:40>(v5919)
  t794 = extract<39:32>(v5919)
  t795 = extract<31:24>((v5899 + v5885))
  t796 = extract<23:16>((v5899 + v5885))
  t797 = extract<15:8>((v5899 + v5885))
  t798 = (v5918 >> 0x1a)
  t799 = (v5932 & 0x1)
  t800 = ((extract<7:0>(v5940) & (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817))))) ^ (((v6242 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5940) & extract<7:0>(v5817)) ^ extract<7:0>(v5817)))))
  t801 = zext<?>(v6269)
  t802 = extract<63:56>(v6271)
  t803 = extract<55:48>(v6271)
  t804 = extract<47:40>(v6271)
  t805 = extract<39:32>(v6271)
  t806 = extract<31:24>(v6270)
  t807 = extract<23:16>(v6270)
  t808 = extract<15:8>(v6270)
  t809 = extract<63:56>(v6608)
  t810 = extract<55:48>(v6608)
  t811 = extract<47:40>(v6608)
  t812 = extract<39:32>(v6608)
  t813 = extract<31:24>(v6608)
  t814 = extract<23:16>(v6608)
  t815 = extract<15:8>(v6608)
  t816 = extract<63:56>(v6604)
  t817 = extract<55:48>(v6604)
  t818 = extract<47:40>(v6604)
  t819 = extract<39:32>(v6604)
  t820 = extract<31:24>(v6604)
  t821 = extract<23:16>(v6604)
  t822 = extract<15:8>(v6604)
  t823 = extract<63:56>(v7127)
  t824 = extract<55:48>(v7127)
  t825 = extract<47:40>(v7127)
  t826 = extract<39:32>(v7127)
  t827 = extract<31:24>(v7127)
  t828 = extract<23:16>(v7127)
  t829 = extract<15:8>(v7127)
  t830 = extract<63:56>(v7256)
  t831 = extract<55:48>(v7256)
  t832 = extract<47:40>(v7256)
  t833 = extract<39:32>(v7256)
  t834 = extract<31:24>(v7256)
  t835 = extract<23:16>(v7256)
  t836 = extract<15:8>(v7256)
  t837 = extract<31:0>(v7370)
  t838 = (v7408 - v7277)
  t839 = (v7408 - v7400)
  t840 = (extract<31:0>(v7431) - zext<?>(v7435))
  t841 = (0x1 & concat(v6278, v6279, v6280, v6281))
  t842 = extract<63:56>(v7768)
  t843 = extract<55:48>(v7768)
  t844 = extract<47:40>(v7768)
  t845 = extract<39:32>(v7768)
  t846 = extract<31:24>(v7760)
  t847 = extract<23:16>(v7760)
  t848 = extract<15:8>(v7760)
  t849 = extract<63:56>(v7847)
  t850 = extract<55:48>(v7847)
  t851 = extract<47:40>(v7847)
  t852 = extract<39:32>(v7847)
  t853 = extract<31:24>(v7847)
  t854 = extract<23:16>(v7847)
  t855 = extract<15:8>(v7847)
  t856 = (extract<31:0>(v8040) & extract<31:0>(v8051))
  t857 = (v8108 - v8101)
  t858 = ((extract<31:0>(v8126) + extract<31:0>(v8117)) + zext<?>(v8135))
  t859 = (v8108 - v8150)
  t860 = (v8141 - (v8058 + zext<?>(v8161)))
  t861 = extract<63:56>(v8183)
  t862 = extract<55:48>(v8183)
  t863 = extract<47:40>(v8183)
  t864 = extract<39:32>(v8183)
  t865 = extract<31:24>(v8183)
  t866 = extract<23:16>(v8183)
  t867 = extract<15:8>(v8183)
  t868 = (v8335 - 0x27)
  t869 = ((v5898 + concat(v5892, v5893, v5894, v5895)) + zext<?>(v8344))
  t870 = extract<63:56>(v8687)
  t871 = extract<55:48>(v8687)
  t872 = extract<47:40>(v8687)
  t873 = extract<39:32>(v8687)
  t874 = extract<31:24>(v8687)
  t875 = extract<23:16>(v8687)
  t876 = extract<15:8>(v8687)
  t877 = extract<63:56>(v8995)
  t878 = extract<55:48>(v8995)
  t879 = extract<47:40>(v8995)
  t880 = extract<39:32>(v8995)
  t881 = extract<31:24>(v8995)
  t882 = extract<23:16>(v8995)
  t883 = extract<15:8>(v8995)
  t884 = extract<63:56>(v9008)
  t885 = extract<55:48>(v9008)
  t886 = extract<47:40>(v9008)
  t887 = extract<39:32>(v9008)
  t888 = extract<31:24>(v9008)
  t889 = extract<23:16>(v9008)
  t890 = extract<15:8>(v9008)
  t891 = extract<63:56>(v8317)
  t892 = extract<55:48>(v8317)
  t893 = extract<47:40>(v8317)
  t894 = extract<39:32>(v8317)
  t895 = extract<31:24>(v8317)
  t896 = extract<23:16>(v8317)
  t897 = extract<15:8>(v8317)
  t898 = extract<63:56>(v8556)
  t899 = extract<55:48>(v8556)
  t900 = extract<47:40>(v8556)
  t901 = extract<39:32>(v8556)
  t902 = extract<31:24>(v8556)
  t903 = extract<23:16>(v8556)
  t904 = extract<15:8>(v8556)
  t905 = extract<63:56>(v9054)
  t906 = extract<55:48>(v9054)
  t907 = extract<47:40>(v9054)
  t908 = extract<39:32>(v9054)
  t909 = extract<31:24>(v9054)
  t910 = extract<23:16>(v9054)
  t911 = extract<15:8>(v9054)
  t912 = extract<63:56>(v8932)
  t913 = extract<55:48>(v8932)
  t914 = extract<47:40>(v8932)
  t915 = extract<39:32>(v8932)
  t916 = extract<31:24>(v8932)
  t917 = extract<23:16>(v8932)
  t918 = extract<15:8>(v8932)
  t919 = (extract<31:0>(v8968) | 0x1)
  t920 = ~(v4201)
  t921 = zext<?>(v9096)
  t922 = (v9097 | v9082)
  t923 = (extract<31:0>(v9080) & v9100)
  t924 = extract<63:56>(v9129)
  t925 = extract<55:48>(v9129)
  t926 = extract<47:40>(v9129)
  t927 = extract<39:32>(v9129)
  t928 = extract<31:24>(v9129)
  t929 = extract<23:16>(v9129)
  t930 = extract<15:8>(v9129)
  t931 = extract<63:56>(v9378)
  t932 = extract<55:48>(v9378)
  t933 = extract<47:40>(v9378)
  t934 = extract<39:32>(v9378)
  t935 = extract<31:24>(v9378)
  t936 = extract<23:16>(v9378)
  t937 = extract<15:8>(v9378)
  t938 = extract<63:56>(v9694)
  t939 = extract<55:48>(v9694)
  t940 = extract<47:40>(v9694)
  t941 = extract<39:32>(v9694)
  t942 = extract<31:24>(v9694)
  t943 = extract<23:16>(v9694)
  t944 = extract<15:8>(v9694)
  t945 = extract<63:56>(v9698)
  t946 = extract<55:48>(v9698)
  t947 = extract<47:40>(v9698)
  t948 = extract<39:32>(v9698)
  t949 = extract<31:24>(v9698)
  t950 = extract<23:16>(v9698)
  t951 = extract<15:8>(v9698)
  t952 = extract<63:56>(v9714)
  t953 = extract<55:48>(v9714)
  t954 = extract<47:40>(v9714)
  t955 = extract<39:32>(v9714)
  t956 = extract<31:24>(v9714)
  t957 = extract<23:16>(v9714)
  t958 = extract<15:8>(v9714)
  t959 = extract<63:56>(v9672)
  t960 = extract<55:48>(v9672)
  t961 = extract<47:40>(v9672)
  t962 = extract<39:32>(v9672)
  t963 = extract<31:24>(v9672)
  t964 = extract<23:16>(v9672)
  t965 = extract<15:8>(v9672)
  t966 = extract<63:56>(v9706)
  t967 = extract<55:48>(v9706)
  t968 = extract<47:40>(v9706)
  t969 = extract<39:32>(v9706)
  t970 = extract<31:24>(v9706)
  t971 = extract<23:16>(v9706)
  t972 = extract<15:8>(v9706)
  t973 = extract<7:0>(v9951)
  t974 = (0x2 * extract<7:0>(v9951))
  t975 = (0x3 * extract<7:0>(v9951))
  t976 = (0x4 * extract<7:0>(v9951))
  t977 = (0x5 * extract<7:0>(v9951))
  t978 = (0x6 * extract<7:0>(v9951))
  t979 = (0x7 * extract<7:0>(v9951))
  t980 = (0x8 * extract<7:0>(v9951))
  t981 = (0x9 * extract<7:0>(v9951))
  t982 = (0xa * extract<7:0>(v9951))
  t983 = (0xb * extract<7:0>(v9951))
  t984 = (0xc * extract<7:0>(v9951))
  t985 = (0xd * extract<7:0>(v9951))
  t986 = (0xe * extract<7:0>(v9951))
  t987 = (0xf * extract<7:0>(v9951))
  t988 = (0x10 * extract<7:0>(v9951))
  t989 = (0x11 * extract<7:0>(v9951))
  t990 = (0x12 * extract<7:0>(v9951))
  t991 = (0x13 * extract<7:0>(v9951))
  t992 = (0x14 * extract<7:0>(v9951))
  t993 = (0x15 * extract<7:0>(v9951))
  t994 = (0x16 * extract<7:0>(v9951))
  t995 = (0x17 * extract<7:0>(v9951))
  t996 = (0x18 * extract<7:0>(v9951))
  t997 = (0x19 * extract<7:0>(v9951))
  t998 = (0x1a * extract<7:0>(v9951))
  t999 = (0x1b * extract<7:0>(v9951))
  t1000 = (0x1c * extract<7:0>(v9951))
  t1001 = (0x1d * extract<7:0>(v9951))
  t1002 = (0x1e * extract<7:0>(v9951))
  t1003 = (0x1f * extract<7:0>(v9951))
  t1004 = (0x20 * extract<7:0>(v9951))
  t1005 = (0x21 * extract<7:0>(v9951))
  t1006 = (0x22 * extract<7:0>(v9951))
  t1007 = (0x23 * extract<7:0>(v9951))
  t1008 = (0x24 * extract<7:0>(v9951))
  t1009 = (0x25 * extract<7:0>(v9951))
  t1010 = (0x26 * extract<7:0>(v9951))
  t1011 = (0x27 * extract<7:0>(v9951))
  t1012 = (0x28 * extract<7:0>(v9951))
  t1013 = (0x29 * extract<7:0>(v9951))
  t1014 = (0x2a * extract<7:0>(v9951))
  t1015 = (0x2b * extract<7:0>(v9951))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a4eb38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806d4486: mov rbp, rsp
    rbp = v2770;

    // 0x1806d4490: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1806d4498: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1806d44a7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1806d44c6: mov rbx, rsi
    rbx = v2837;

    // 0x1806d44da: mov rsi, rax
    rsi = v2852;

    // 0x1806d44dd: xor rsi, rdx
    rsi = v2854;

    // 0x1806d44e4: mov rcx, rsi
    rcx = v2865;

    // 0x1806d44eb: mov rdi, rsi
    rdi = v2865;

    // 0x1806d450e: mov rsi, rax
    rsi = v2852;

    // 0x1806d4511: mov r11, rax
    r11 = v2852;

    // 0x1806d4514: xor rsi, rdx
    rsi = v2907;

    // 0x1806d451b: mov rcx, rsi
    rcx = v2920;

    // 0x1806d4522: mov r8, rsi
    r8 = v2920;

    // 0x1806d4536: mov r10, rdi
    r10 = v2903;

    // 0x1806d4550: mov rsi, rax
    rsi = v2852;

    // 0x1806d455a: xor rsi, rdx
    rsi = v2978;

    // 0x1806d4561: mov rcx, rsi
    rcx = v3000;

    // 0x1806d4568: mov r8, rsi
    r8 = v3000;

    // 0x1806d457c: mov rsi, rax
    rsi = v3029;

    // 0x1806d458d: mov rax, r10
    rax = v2967;

    // 0x1806d45ce: or rcx, rdi
    rcx = v2971;

    // 0x1806d45e5: mov r10, r11
    r10 = v2911;

    // 0x1806d45e8: xor r10, rdi
    r10 = v3152;

    // 0x1806d45ef: mov rcx, r10
    rcx = v3163;

    // 0x1806d45f6: mov r14, r10
    r14 = v3163;

    // 0x1806d4600: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1806d460b: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806d4617: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1806d4623: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1806d462f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1806d463b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1806d464a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1806d4659: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1806d4668: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806d4677: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1806d4686: mov rsi, qword ptr [rsi + r13]
    rsi = t1;

    // 0x1806d46ba: imul rax, rcx
    rax = v3384;

    // 0x1806d46e4: add rdx, r8
    rdx = v3446;

    // 0x1806d46f1: mov rax, rsi
    rax = v3322;

    // 0x1806d46f4: and rax, r13
    rax = t2;

    // 0x1806d46f7: lea rcx, [rsi + 4]
    rcx = t3;

    // 0x1806d46fb: and rcx, r13
    rcx = t4;

    // 0x1806d46fe: mov rdi, rsi
    rdi = v3322;

    // 0x1806d4701: shr rdi, 0x25
    rdi = t5;

    // 0x1806d4708: mov r15, rax
    r15 = v3470;

    // 0x1806d470f: mov eax, edi
    rax = t6;

    // 0x1806d4711: mov r11, rdi
    r11 = v3488;

    // 0x1806d4714: adc eax, 0
    rax = t7;

    // 0x1806d4725: shl rax, 0x25
    rax = t8;

    // 0x1806d4729: or rax, rcx
    rax = t9;

    // 0x1806d4733: sub rdx, rax
    rdx = t10;

    // 0x1806d4736: mov rcx, rdi
    rcx = v3532;

    // 0x1806d473d: mov r8, rcx
    r8 = v3560;

    // 0x1806d4740: mov r10, rdi
    r10 = v3532;

    // 0x1806d4746: mov rbx, rdi
    rbx = v3532;

    // 0x1806d474f: mov r14, rsi
    r14 = v3322;

    // 0x1806d4752: sub r14, rdi
    r14 = v3595;

    // 0x1806d475c: mov rcx, r14
    rcx = v3597;

    // 0x1806d475f: and rcx, r13
    rcx = t11;

    // 0x1806d4765: mov r9d, r11d
    r9 = t12;

    // 0x1806d4768: mov r15, r11
    r15 = v3519;

    // 0x1806d476f: adc r9d, 0
    r9 = t13;

    // 0x1806d4777: adc r9d, -1
    r9 = t14;

    // 0x1806d477b: sub r9d, r8d
    r9 = t14;

    // 0x1806d477e: add r14, 0xc
    r14 = t15;

    // 0x1806d4782: and r14, r13
    r14 = t16;

    // 0x1806d4789: mov r14d, r9d
    r14 = t14;

    // 0x1806d478c: adc r14d, 0
    r14 = t17;

    // 0x1806d4790: shr r14d, 0x1a
    r14 = t18;

    // 0x1806d4794: and r14d, 1
    r14 = t19;

    // 0x1806d4798: mov r11, rsi
    r11 = v3322;

    // 0x1806d479b: neg r11
    r11 = t20;

    // 0x1806d479e: and r11, r13
    r11 = t21;

    // 0x1806d47a5: mov rbx, rdi
    rbx = v3532;

    // 0x1806d47a8: sub rbx, rsi
    rbx = t22;

    // 0x1806d47af: mov edi, r15d
    rdi = t23;

    // 0x1806d47b2: sbb edi, -1
    rdi = t24;

    // 0x1806d47b8: sub r8d, edi
    r8 = t25;

    // 0x1806d47bb: and rbx, r13
    rbx = t26;

    // 0x1806d47c8: adc r8d, 0
    r8 = t27;

    // 0x1806d47d3: mov ebx, r8d
    rbx = t27;

    // 0x1806d47d6: shr ebx, 0x1a
    rbx = t28;

    // 0x1806d47d9: and ebx, 1
    rbx = t29;

    // 0x1806d47dc: mov r10d, ebx
    r10 = t29;

    // 0x1806d47df: and r10b, r14b
    r10 = t30;

    // 0x1806d47e2: xor r10b, r14b
    r10 = t31;

    // 0x1806d47e5: shl r9, 0x25
    r9 = t32;

    // 0x1806d47e9: or r9, rcx
    r9 = t33;

    // 0x1806d47fd: mov r12, r9
    r12 = v3894;

    // 0x1806d4800: xor r12, r14
    r12 = t34;

    // 0x1806d4803: imul r12, r14
    r12 = t35;

    // 0x1806d4807: mov rcx, r12
    rcx = v3923;

    // 0x1806d480a: shr rcx, 0x3c
    rcx = t36;

    // 0x1806d480e: mov r15, r12
    r15 = v3923;

    // 0x1806d4811: shr r15, 0x20
    r15 = t37;

    // 0x1806d4815: shr r15, cl
    r15 = t38;

    // 0x1806d4818: xor r15, r12
    r15 = t39;

    // 0x1806d4825: mov r8, r9
    r8 = v3894;

    // 0x1806d4828: xor r8, r13
    r8 = t40;

    // 0x1806d482b: imul r8, r13
    r8 = t41;

    // 0x1806d482f: mov rcx, r8
    rcx = v3970;

    // 0x1806d4832: shr rcx, 0x3c
    rcx = t42;

    // 0x1806d4836: mov r12, r8
    r12 = v3970;

    // 0x1806d4839: shr r12, 0x20
    r12 = t43;

    // 0x1806d483d: shr r12, cl
    r12 = t44;

    // 0x1806d4840: imul r15, r14
    r15 = t45;

    // 0x1806d4844: xor r12, r8
    r12 = t46;

    // 0x1806d4847: imul r12, r13
    r12 = t47;

    // 0x1806d484b: xor r12, r15
    r12 = t48;

    // 0x1806d4858: mov r14, r9
    r14 = v3894;

    // 0x1806d485b: xor r14, r8
    r14 = t49;

    // 0x1806d485e: imul r14, r8
    r14 = t50;

    // 0x1806d4862: mov rcx, r14
    rcx = v4032;

    // 0x1806d4865: shr rcx, 0x3c
    rcx = t51;

    // 0x1806d4869: mov r13, r14
    r13 = v4032;

    // 0x1806d486c: shr r13, 0x20
    r13 = t52;

    // 0x1806d4870: shr r13, cl
    r13 = t53;

    // 0x1806d487d: xor rcx, r12
    rcx = t54;

    // 0x1806d4880: xor r13, r14
    r13 = t55;

    // 0x1806d4883: imul r13, r8
    r13 = t56;

    // 0x1806d4887: xor r13, r15
    r13 = t57;

    // 0x1806d4894: xor r8, r13
    r8 = t58;

    // 0x1806d4897: or r8, rcx
    r8 = t59;

    // 0x1806d48a4: xor r9, r14
    r9 = t60;

    // 0x1806d48a7: imul r9, r14
    r9 = t61;

    // 0x1806d48ab: mov rcx, r9
    rcx = v4113;

    // 0x1806d48ae: shr rcx, 0x3c
    rcx = t62;

    // 0x1806d48b2: mov r12, r9
    r12 = v4113;

    // 0x1806d48b5: shr r12, 0x20
    r12 = t63;

    // 0x1806d48b9: shr r12, cl
    r12 = t64;

    // 0x1806d48bc: xor r12, r9
    r12 = t65;

    // 0x1806d48bf: imul r12, r14
    r12 = t66;

    // 0x1806d48c3: xor r12, r15
    r12 = t67;

    // 0x1806d48d0: xor rcx, r12
    rcx = t68;

    // 0x1806d48d3: or rcx, r8
    rcx = t69;

    // 0x1806d48d6: not r10b
    r10 = t70;

    // 0x1806d48d9: setne cl
    rcx = t71;

    // 0x1806d48dc: and cl, r10b
    rcx = t72;

    // 0x1806d48df: and bl, cl
    rbx = t73;

    // 0x1806d48e1: xor bl, cl
    rbx = t74;

    // 0x1806d48e3: movzx ecx, bl
    rcx = t75;

    // 0x1806d48ea: or rcx, qword ptr [rbp - 0x38]
    rcx = t76;

    // 0x1806d48ee: imul rdx, rcx
    rdx = t77;

    // 0x1806d48f2: mov r11, rcx
    r11 = v4216;

    // 0x1806d48fc: mov rcx, r13
    rcx = v4229;

    // 0x1806d48ff: sub rcx, rax
    rcx = t78;

    // 0x1806d4902: add rax, rdx
    rax = t79;

    // 0x1806d4905: sub rcx, rdx
    rcx = t80;

    // 0x1806d4908: mov r12, qword ptr [rbp - 0x18]
    r12 = v2837;

    // 0x1806d491d: mov r8, rdx
    r8 = v4263;

    // 0x1806d4920: xor r8, rax
    r8 = v4265;

    // 0x1806d4927: mov rcx, r8
    rcx = v4276;

    // 0x1806d492e: mov rbx, r8
    rbx = v4276;

    // 0x1806d4949: mov r8, rdx
    r8 = v4263;

    // 0x1806d494c: xor r8, rax
    r8 = v4316;

    // 0x1806d4953: mov rcx, r8
    rcx = v4327;

    // 0x1806d495a: mov r10, r8
    r10 = v4327;

    // 0x1806d4972: sub r8, rsi
    r8 = t81;

    // 0x1806d4994: mov rbx, rdx
    rbx = v4263;

    // 0x1806d4997: xor rbx, r9
    rbx = v4403;

    // 0x1806d499e: mov rcx, rbx
    rcx = v4414;

    // 0x1806d49a5: mov r14, rbx
    r14 = v4414;

    // 0x1806d49d5: mov r14, rdx
    r14 = v4263;

    // 0x1806d49d8: xor r14, r9
    r14 = v4480;

    // 0x1806d49df: mov rcx, r14
    rcx = v4491;

    // 0x1806d49e6: mov r15, r14
    r15 = v4491;

    // 0x1806d4a0e: or r9, rbx
    r9 = v4555;

    // 0x1806d4a11: or rax, r11
    rax = t82;

    // 0x1806d4a14: mov rdi, r11
    rdi = v4227;

    // 0x1806d4a1b: or rax, r9
    rax = t83;

    // 0x1806d4a1e: imul rax, r8
    rax = t84;

    // 0x1806d4a22: mov rcx, r13
    rcx = v4229;

    // 0x1806d4a25: mov r11, rsi
    r11 = v3322;

    // 0x1806d4a28: sub rcx, rsi
    rcx = t85;

    // 0x1806d4a2b: sub rcx, rax
    rcx = t86;

    // 0x1806d4a2e: add rax, rsi
    rax = t87;

    // 0x1806d4a35: mov rsi, r12
    rsi = v4257;

    // 0x1806d4a3b: lea r9, [r11 + 8]
    r9 = t88;

    // 0x1806d4a49: and r9, rax
    r9 = t89;

    // 0x1806d4a50: mov r10, qword ptr [rbp - 0x28]
    r10 = v3519;

    // 0x1806d4a54: adc r10d, 0
    r10 = t90;

    // 0x1806d4a58: mov rax, rcx
    rax = v4629;

    // 0x1806d4a5f: or rax, rdx
    rax = v4263;

    // 0x1806d4a6c: mov rbx, rax
    rbx = v4670;

    // 0x1806d4a6f: xor rbx, rdx
    rbx = v4677;

    // 0x1806d4a76: mov rcx, rbx
    rcx = v4688;

    // 0x1806d4a7d: mov r8, rbx
    r8 = v4688;

    // 0x1806d4a87: shl r10, 0x25
    r10 = t91;

    // 0x1806d4a8b: or r10, r9
    r10 = t92;

    // 0x1806d4a9f: mov rbx, rax
    rbx = v4670;

    // 0x1806d4aa2: mov rdx, rax
    rdx = v4670;

    // 0x1806d4aa5: xor rbx, r9
    rbx = v4742;

    // 0x1806d4aac: mov rcx, rbx
    rcx = v4755;

    // 0x1806d4ab3: mov rax, rbx
    rax = v4755;

    // 0x1806d4ad1: mov rbx, rdx
    rbx = v4746;

    // 0x1806d4ad4: mov r15, rdx
    r15 = v4746;

    // 0x1806d4adb: xor rbx, r9
    rbx = v4802;

    // 0x1806d4ae2: mov rcx, rbx
    rcx = v4826;

    // 0x1806d4ae9: mov r14, rbx
    r14 = v4826;

    // 0x1806d4b2c: mov rbx, r15
    rbx = v4806;

    // 0x1806d4b2f: xor rbx, r9
    rbx = v4920;

    // 0x1806d4b36: mov rcx, rbx
    rcx = v4931;

    // 0x1806d4b3d: mov r14, rbx
    r14 = v4931;

    // 0x1806d4b59: mov rcx, r15
    rcx = v4971;

    // 0x1806d4b5c: sub rcx, r10
    rcx = t93;

    // 0x1806d4b8a: mov r9, rdi
    r9 = v4571;

    // 0x1806d4b8d: or r9, rax
    r9 = t94;

    // 0x1806d4b90: imul rcx, r9
    rcx = t95;

    // 0x1806d4b94: mov rbx, r13
    rbx = v4229;

    // 0x1806d4b97: sub rbx, r10
    rbx = t96;

    // 0x1806d4b9a: add r10, rcx
    r10 = t97;

    // 0x1806d4b9d: sub rbx, rcx
    rbx = t98;

    // 0x1806d4bb0: mov rcx, r15
    rcx = v4971;

    // 0x1806d4bb3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3309;

    // 0x1806d4bba: sub rcx, rdx
    rcx = t99;

    // 0x1806d4bbd: imul rcx, r9
    rcx = t100;

    // 0x1806d4bc1: mov r10, r13
    r10 = v4229;

    // 0x1806d4bc4: sub r10, rdx
    r10 = t101;

    // 0x1806d4bc7: lea r8, [rcx + rdx]
    r8 = t102;

    // 0x1806d4bcb: sub r10, rcx
    r10 = t103;

    // 0x1806d4bd8: mov r9, r11
    r9 = v4597;

    // 0x1806d4bdb: xor r9, r14
    r9 = t104;

    // 0x1806d4bde: imul r9, r14
    r9 = t105;

    // 0x1806d4be2: mov rcx, r9
    rcx = v5160;

    // 0x1806d4be5: shr rcx, 0x3c
    rcx = t106;

    // 0x1806d4be9: mov rbx, r9
    rbx = v5160;

    // 0x1806d4bec: shr rbx, 0x20
    rbx = t107;

    // 0x1806d4bf0: shr rbx, cl
    rbx = t108;

    // 0x1806d4bf3: xor rbx, r9
    rbx = t109;

    // 0x1806d4c00: mov r15, r11
    r15 = v4597;

    // 0x1806d4c03: xor r15, r9
    r15 = t110;

    // 0x1806d4c06: imul r15, r9
    r15 = t111;

    // 0x1806d4c0a: mov rcx, r15
    rcx = v5207;

    // 0x1806d4c0d: shr rcx, 0x3c
    rcx = t112;

    // 0x1806d4c11: mov r13, r15
    r13 = v5207;

    // 0x1806d4c14: shr r13, 0x20
    r13 = t113;

    // 0x1806d4c18: shr r13, cl
    r13 = t114;

    // 0x1806d4c1b: imul rbx, r14
    rbx = t115;

    // 0x1806d4c1f: xor r13, r15
    r13 = t116;

    // 0x1806d4c22: imul r13, r9
    r13 = t117;

    // 0x1806d4c26: xor rbx, r13
    rbx = t118;

    // 0x1806d4c33: mov r14, r11
    r14 = v4597;

    // 0x1806d4c36: xor r14, r9
    r14 = t119;

    // 0x1806d4c39: imul r14, r9
    r14 = t120;

    // 0x1806d4c3d: mov rcx, r14
    rcx = v5269;

    // 0x1806d4c40: shr rcx, 0x3c
    rcx = t121;

    // 0x1806d4c44: mov r15, r14
    r15 = v5269;

    // 0x1806d4c47: shr r15, 0x20
    r15 = t122;

    // 0x1806d4c4b: shr r15, cl
    r15 = t123;

    // 0x1806d4c58: xor rcx, rbx
    rcx = t124;

    // 0x1806d4c5b: xor r15, r14
    r15 = t125;

    // 0x1806d4c5e: imul r15, r9
    r15 = t126;

    // 0x1806d4c62: xor r15, r13
    r15 = t127;

    // 0x1806d4c6f: xor r9, r15
    r9 = t128;

    // 0x1806d4c91: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3096;

    // 0x1806d4c9b: or r9, rcx
    r9 = t129;

    // 0x1806d4ca5: sete r14b
    r14 = t130;

    // 0x1806d4cb3: mov rax, r11
    rax = v4597;

    // 0x1806d4cb6: xor rax, r9
    rax = t131;

    // 0x1806d4cb9: imul rax, r9
    rax = t132;

    // 0x1806d4cbd: mov rcx, rax
    rcx = v5405;

    // 0x1806d4cc0: shr rcx, 0x3c
    rcx = t133;

    // 0x1806d4cc4: mov r12, rax
    r12 = v5405;

    // 0x1806d4cc7: shr r12, 0x20
    r12 = t134;

    // 0x1806d4ccb: shr r12, cl
    r12 = t135;

    // 0x1806d4cd3: xor r12, rax
    r12 = t136;

    // 0x1806d4cd6: imul r12, r9
    r12 = t137;

    // 0x1806d4cda: xor r12, r13
    r12 = t138;

    // 0x1806d4ce7: xor rax, r12
    rax = t139;

    // 0x1806d4cf6: sete al
    rax = t140;

    // 0x1806d4cf9: and eax, r14d
    rax = t141;

    // 0x1806d4d00: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3366;

    // 0x1806d4d04: and ecx, eax
    rcx = t142;

    // 0x1806d4d0a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4227;

    // 0x1806d4d0e: or rdi, rcx
    rdi = t143;

    // 0x1806d4d11: imul rdx, rdi
    rdx = t144;

    // 0x1806d4d15: mov r8, rdi
    r8 = v5520;

    // 0x1806d4d1c: sub r15, rdx
    r15 = t145;

    // 0x1806d4d26: add rbx, rdx
    rbx = t146;

    // 0x1806d4d2d: add rbx, r15
    rbx = v5560;

    // 0x1806d4d30: and eax, dword ptr [rbp - 0x48]
    rax = t147;

    // 0x1806d4d41: mov r12, r11
    r12 = v4597;

    // 0x1806d4d44: lea rcx, [r11 + rax]
    rcx = t148;

    // 0x1806d4d52: and rcx, rdi
    rcx = t149;

    // 0x1806d4d58: mov r15, qword ptr [rbp - 0x28]
    r15 = v3519;

    // 0x1806d4d5c: mov edx, r15d
    rdx = t150;

    // 0x1806d4d5f: adc edx, -1
    rdx = t151;

    // 0x1806d4d70: shl rdx, 0x25
    rdx = t152;

    // 0x1806d4d74: or rdx, rcx
    rdx = t153;

    // 0x1806d4d7b: mov r14, rdx
    r14 = v5647;

    // 0x1806d4d85: mov r10, r9
    r10 = v5638;

    // 0x1806d4d8c: mov rax, r9
    rax = v5638;

    // 0x1806d4d95: mov rsi, r11
    rsi = v4597;

    // 0x1806d4d98: sub rsi, r9
    rsi = v5710;

    // 0x1806d4d9b: mov rcx, rsi
    rcx = v5712;

    // 0x1806d4d9e: and rcx, rdi
    rcx = t154;

    // 0x1806d4da1: mov rdx, rdi
    rdx = v5605;

    // 0x1806d4da8: adc r15d, 0
    r15 = t155;

    // 0x1806d4db0: adc r15d, -1
    r15 = t156;

    // 0x1806d4db4: sub r15d, r10d
    r15 = t156;

    // 0x1806d4dbc: add rsi, rax
    rsi = t157;

    // 0x1806d4dbf: and rsi, rdi
    rsi = t158;

    // 0x1806d4dc5: mov edi, r15d
    rdi = t156;

    // 0x1806d4dc8: adc edi, 0
    rdi = t159;

    // 0x1806d4dcb: shr edi, 0x1a
    rdi = t160;

    // 0x1806d4dce: and edi, 1
    rdi = t161;

    // 0x1806d4dd1: sub r9, r11
    r9 = t162;

    // 0x1806d4ddf: mov rax, r9
    rax = v5825;

    // 0x1806d4de2: and rax, rdx
    rax = t163;

    // 0x1806d4df2: seta al
    rax = t164;

    // 0x1806d4dfc: sub r10d, dword ptr [rbp - 0x10]
    r10 = t165;

    // 0x1806d4e07: lea esi, [r10 + rax]
    rsi = t166;

    // 0x1806d4e0f: shr esi, 0x1a
    rsi = t167;

    // 0x1806d4e12: and esi, 1
    rsi = t168;

    // 0x1806d4e15: mov r10d, esi
    r10 = t168;

    // 0x1806d4e18: and r10b, dil
    r10 = t169;

    // 0x1806d4e1b: xor r10b, dil
    r10 = t170;

    // 0x1806d4e1e: shl r15, 0x25
    r15 = t171;

    // 0x1806d4e22: or r15, rcx
    r15 = t172;

    // 0x1806d4e2f: mov rax, r15
    rax = v5971;

    // 0x1806d4e32: xor rax, rdi
    rax = t173;

    // 0x1806d4e35: imul rax, rdi
    rax = t174;

    // 0x1806d4e39: mov rcx, rax
    rcx = v5989;

    // 0x1806d4e3c: shr rcx, 0x3c
    rcx = t175;

    // 0x1806d4e40: mov rbx, rax
    rbx = v5989;

    // 0x1806d4e43: shr rbx, 0x20
    rbx = t176;

    // 0x1806d4e47: shr rbx, cl
    rbx = t177;

    // 0x1806d4e4a: xor rbx, rax
    rbx = t178;

    // 0x1806d4e57: mov r9, r15
    r9 = v5971;

    // 0x1806d4e5a: xor r9, rax
    r9 = t179;

    // 0x1806d4e5d: imul r9, rax
    r9 = t180;

    // 0x1806d4e61: mov rcx, r9
    rcx = v6036;

    // 0x1806d4e64: shr rcx, 0x3c
    rcx = t181;

    // 0x1806d4e68: mov r11, r9
    r11 = v6036;

    // 0x1806d4e6b: shr r11, 0x20
    r11 = t182;

    // 0x1806d4e6f: shr r11, cl
    r11 = t183;

    // 0x1806d4e72: imul rbx, rdi
    rbx = t184;

    // 0x1806d4e76: xor r11, r9
    r11 = t185;

    // 0x1806d4e79: imul r11, rax
    r11 = t186;

    // 0x1806d4e7d: xor rbx, r11
    rbx = t187;

    // 0x1806d4e8a: mov rdi, r15
    rdi = v5971;

    // 0x1806d4e8d: xor rdi, rax
    rdi = t188;

    // 0x1806d4e90: imul rdi, rax
    rdi = t189;

    // 0x1806d4e94: mov rcx, rdi
    rcx = v6098;

    // 0x1806d4e97: shr rcx, 0x3c
    rcx = t190;

    // 0x1806d4e9b: mov r9, rdi
    r9 = v6098;

    // 0x1806d4e9e: shr r9, 0x20
    r9 = t191;

    // 0x1806d4ea2: shr r9, cl
    r9 = t192;

    // 0x1806d4eaf: xor rcx, rbx
    rcx = t193;

    // 0x1806d4eb2: xor r9, rdi
    r9 = t194;

    // 0x1806d4eb5: imul r9, rax
    r9 = t195;

    // 0x1806d4eb9: xor r9, r11
    r9 = t196;

    // 0x1806d4ec6: xor rax, r9
    rax = t197;

    // 0x1806d4ec9: or rax, rcx
    rax = t198;

    // 0x1806d4ed6: mov rbx, r15
    rbx = v5971;

    // 0x1806d4ed9: xor rbx, rdi
    rbx = t199;

    // 0x1806d4edc: imul rbx, rdi
    rbx = t200;

    // 0x1806d4ee0: mov rcx, rbx
    rcx = v6181;

    // 0x1806d4ee3: shr rcx, 0x3c
    rcx = t201;

    // 0x1806d4ee7: mov r9, rbx
    r9 = v6181;

    // 0x1806d4eea: shr r9, 0x20
    r9 = t202;

    // 0x1806d4eee: shr r9, cl
    r9 = t203;

    // 0x1806d4ef1: xor r9, rbx
    r9 = t204;

    // 0x1806d4ef4: imul r9, rdi
    r9 = t205;

    // 0x1806d4ef8: xor r9, r11
    r9 = t206;

    // 0x1806d4f05: xor rcx, r9
    rcx = t207;

    // 0x1806d4f08: or rcx, rax
    rcx = t208;

    // 0x1806d4f0b: not r10b
    r10 = t209;

    // 0x1806d4f0e: setne al
    rax = t210;

    // 0x1806d4f11: and al, r10b
    rax = t211;

    // 0x1806d4f14: and sil, al
    rsi = t212;

    // 0x1806d4f17: xor sil, al
    rsi = t213;

    // 0x1806d4f1a: movzx r11d, sil
    r11 = t214;

    // 0x1806d4f22: or r11, r8
    r11 = t215;

    // 0x1806d4f2f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4746;

    // 0x1806d4f33: xor rdx, rax
    rdx = v6291;

    // 0x1806d4f3a: mov rcx, rdx
    rcx = v6302;

    // 0x1806d4f41: mov rsi, rdx
    rsi = v6302;

    // 0x1806d4f4b: imul r11, qword ptr [rbp - 8]
    r11 = t216;

    // 0x1806d4f6f: sub rcx, r14
    rcx = t217;

    // 0x1806d4f72: sub rcx, r11
    rcx = t218;

    // 0x1806d4f92: xor r12, rdi
    r12 = t219;

    // 0x1806d4f95: imul r12, rdi
    r12 = t220;

    // 0x1806d4f99: mov rcx, r12
    rcx = v6422;

    // 0x1806d4f9c: shr rcx, 0x3c
    rcx = t221;

    // 0x1806d4fa0: mov rsi, r12
    rsi = v6422;

    // 0x1806d4fa3: shr rsi, 0x20
    rsi = t222;

    // 0x1806d4fa7: shr rsi, cl
    rsi = t223;

    // 0x1806d4faa: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5017;

    // 0x1806d4fb4: xor rsi, r12
    rsi = t224;

    // 0x1806d4fb7: imul rsi, rdi
    rsi = t225;

    // 0x1806d4fbb: xor rsi, r13
    rsi = t226;

    // 0x1806d4fd3: sub r8, rax
    r8 = v6493;

    // 0x1806d4fe0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2852;

    // 0x1806d4fe7: xor rdi, rdx
    rdi = v6503;

    // 0x1806d4fee: mov rcx, rdi
    rcx = v6514;

    // 0x1806d4ff5: mov r9, rdi
    r9 = v6514;

    // 0x1806d4fff: imul r8, qword ptr [rbp - 0x48]
    r8 = t227;

    // 0x1806d5004: add r8, rax
    r8 = v6543;

    // 0x1806d5015: mov rcx, r9
    rcx = v6566;

    // 0x1806d501f: sub rsi, r8
    rsi = t228;

    // 0x1806d502c: add rax, rsi
    rax = t229;

    // 0x1806d502f: imul rax, qword ptr [rbp - 0x20]
    rax = t230;

    // 0x1806d5034: lea rdi, [r8 + rax]
    rdi = t231;

    // 0x1806d503f: mov rdx, rax
    rdx = v6604;

    // 0x1806d5046: mov rax, r9
    rax = v6566;

    // 0x1806d5049: sub rax, rdi
    rax = t232;

    // 0x1806d5059: add rbx, rax
    rbx = t233;

    // 0x1806d505c: add rcx, rsi
    rcx = t234;

    // 0x1806d505f: imul rbx, qword ptr [rbp - 0x38]
    rbx = v6650;

    // 0x1806d5064: sub rcx, rdx
    rcx = t235;

    // 0x1806d5067: sub rcx, rbx
    rcx = t236;

    // 0x1806d5074: add r13, rcx
    r13 = t237;

    // 0x1806d5081: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3205;

    // 0x1806d5088: mov rax, r14
    rax = v6698;

    // 0x1806d508b: xor rax, r10
    rax = t238;

    // 0x1806d508e: imul rax, r10
    rax = t239;

    // 0x1806d5092: mov rcx, rax
    rcx = v6709;

    // 0x1806d5095: shr rcx, 0x3c
    rcx = t240;

    // 0x1806d5099: mov r9, rax
    r9 = v6709;

    // 0x1806d509c: shr r9, 0x20
    r9 = t241;

    // 0x1806d50a0: shr r9, cl
    r9 = t242;

    // 0x1806d50a3: xor r9, rax
    r9 = t243;

    // 0x1806d50b0: mov rax, r14
    rax = v6698;

    // 0x1806d50b3: xor rax, r12
    rax = t244;

    // 0x1806d50b6: imul rax, r12
    rax = t245;

    // 0x1806d50ba: mov rcx, rax
    rcx = v6756;

    // 0x1806d50bd: shr rcx, 0x3c
    rcx = t246;

    // 0x1806d50c1: mov rdx, rax
    rdx = v6756;

    // 0x1806d50c4: shr rdx, 0x20
    rdx = t247;

    // 0x1806d50c8: shr rdx, cl
    rdx = t248;

    // 0x1806d50cb: imul r9, r10
    r9 = t249;

    // 0x1806d50cf: xor rdx, rax
    rdx = t250;

    // 0x1806d50d2: imul rdx, r12
    rdx = t251;

    // 0x1806d50d6: xor r9, rdx
    r9 = t252;

    // 0x1806d50e3: mov r10, r14
    r10 = v6698;

    // 0x1806d50e6: xor r10, rdi
    r10 = t253;

    // 0x1806d50e9: imul r10, rdi
    r10 = t254;

    // 0x1806d50ed: mov rcx, r10
    rcx = v6818;

    // 0x1806d50f0: shr rcx, 0x3c
    rcx = t255;

    // 0x1806d50f4: mov r12, r10
    r12 = v6818;

    // 0x1806d50f7: shr r12, 0x20
    r12 = t256;

    // 0x1806d50fb: shr r12, cl
    r12 = t257;

    // 0x1806d5108: xor rcx, r9
    rcx = t258;

    // 0x1806d510b: xor r12, r10
    r12 = t259;

    // 0x1806d510e: imul r12, rdi
    r12 = t260;

    // 0x1806d5112: xor r12, rdx
    r12 = t261;

    // 0x1806d511f: xor rsi, r12
    rsi = t262;

    // 0x1806d5122: or rsi, rcx
    rsi = t263;

    // 0x1806d512f: mov r10, r14
    r10 = v6698;

    // 0x1806d5132: xor r10, r9
    r10 = t264;

    // 0x1806d5135: imul r10, r9
    r10 = t265;

    // 0x1806d5139: mov rcx, r10
    rcx = v6901;

    // 0x1806d513c: shr rcx, 0x3c
    rcx = t266;

    // 0x1806d5140: mov r12, r10
    r12 = v6901;

    // 0x1806d5143: shr r12, 0x20
    r12 = t267;

    // 0x1806d5147: shr r12, cl
    r12 = t268;

    // 0x1806d514a: xor r12, r10
    r12 = t269;

    // 0x1806d514d: imul r12, r9
    r12 = t270;

    // 0x1806d5151: xor r12, rdx
    r12 = t271;

    // 0x1806d515e: xor rcx, r12
    rcx = t272;

    // 0x1806d5168: imul r13, qword ptr [rbp - 0x30]
    r13 = t273;

    // 0x1806d516d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2807;

    // 0x1806d5174: mov r10, qword ptr [rbp - 0x18]
    r10 = v2837;

    // 0x1806d517f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6608;

    // 0x1806d5186: mov r9, rdi
    r9 = v6994;

    // 0x1806d5189: neg r9
    r9 = t274;

    // 0x1806d518c: sub r9, rbx
    r9 = t275;

    // 0x1806d518f: sub r9, r13
    r9 = t276;

    // 0x1806d519c: add r9, r15
    r9 = t277;

    // 0x1806d51a6: or rcx, rsi
    rcx = t278;

    // 0x1806d51a9: mov rax, qword ptr [rbp - 0xf8]
    rax = v5647;

    // 0x1806d51b0: lea r11, [r11 + rax]
    r11 = t279;

    // 0x1806d51b4: sete r15b
    r15 = t280;

    // 0x1806d51c2: xor r14, rax
    r14 = t281;

    // 0x1806d51c5: imul r14, rax
    r14 = t282;

    // 0x1806d51c9: mov rcx, r14
    rcx = v7065;

    // 0x1806d51cc: shr rcx, 0x3c
    rcx = t283;

    // 0x1806d51d0: mov rsi, r14
    rsi = v7065;

    // 0x1806d51d3: shr rsi, 0x20
    rsi = t284;

    // 0x1806d51d7: shr rsi, cl
    rsi = t285;

    // 0x1806d51da: mov rcx, qword ptr [rbp - 8]
    rcx = v6381;

    // 0x1806d51e9: xor rsi, r14
    rsi = t286;

    // 0x1806d51ec: imul rsi, rax
    rsi = t287;

    // 0x1806d51f0: xor rsi, rdx
    rsi = t288;

    // 0x1806d51fa: mov rax, rsi
    rax = v7127;

    // 0x1806d51fd: sub rax, rdi
    rax = t289;

    // 0x1806d5200: sub rax, rbx
    rax = t290;

    // 0x1806d5203: sub rax, r13
    rax = t291;

    // 0x1806d5206: sub rax, r9
    rax = v7163;

    // 0x1806d5213: add rcx, rax
    rcx = t292;

    // 0x1806d5216: add r8, qword ptr [rbp - 0xe8]
    r8 = t293;

    // 0x1806d521d: add r8, qword ptr [rbp - 0x60]
    r8 = t294;

    // 0x1806d5221: add r8, rbx
    r8 = t295;

    // 0x1806d5224: add r8, r13
    r8 = t296;

    // 0x1806d5227: add r8, r9
    r8 = v7213;

    // 0x1806d5234: add rax, r8
    rax = t297;

    // 0x1806d523b: mov r14, r15
    r14 = v7109;

    // 0x1806d5242: add rax, rcx
    rax = v7231;

    // 0x1806d5251: mov rax, rdx
    rax = v7275;

    // 0x1806d5254: or rax, rcx
    rax = v7277;

    // 0x1806d525a: add rax, rdx
    rax = v7288;

    // 0x1806d5263: lea rsi, [rdx + rcx]
    rsi = v7277;

    // 0x1806d5287: or rax, rdi
    rax = v7347;

    // 0x1806d528a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4597;

    // 0x1806d528e: mov esi, r13d
    rsi = t298;

    // 0x1806d5291: mov rdx, rsi
    rdx = v7373;

    // 0x1806d5294: or rdx, rcx
    rdx = t299;

    // 0x1806d5297: neg rdx
    rdx = t300;

    // 0x1806d529a: add rdx, rsi
    rdx = t301;

    // 0x1806d529d: add rdx, 0x1ff
    rdx = t302;

    // 0x1806d52a4: add rsi, rcx
    rsi = t303;

    // 0x1806d52ac: setb dil
    rdi = t304;

    // 0x1806d52b3: sbb edi, 0
    rdi = t305;

    // 0x1806d52b6: shl rdi, 0x25
    rdi = t306;

    // 0x1806d52ba: and rdx, r8
    rdx = t307;

    // 0x1806d52c7: mov r10, qword ptr [rbp - 0x98]
    r10 = v3532;

    // 0x1806d52ce: mov r9, r10
    r9 = v7466;

    // 0x1806d52d1: xor r9, r8
    r9 = v7464;

    // 0x1806d52d8: mov rcx, r9
    rcx = v7477;

    // 0x1806d52df: mov rsi, r9
    rsi = v7477;

    // 0x1806d52e9: or rdx, rdi
    rdx = t308;

    // 0x1806d52fd: mov r8, r10
    r8 = v7466;

    // 0x1806d5300: xor r8, rdi
    r8 = v7524;

    // 0x1806d5307: mov rcx, r8
    rcx = v7535;

    // 0x1806d530e: mov r9, r8
    r9 = v7535;

    // 0x1806d5339: mov r9, r10
    r9 = v7466;

    // 0x1806d533c: xor r9, r8
    r9 = v7591;

    // 0x1806d5343: mov rcx, r9
    rcx = v7602;

    // 0x1806d534a: mov r11, r9
    r11 = v7602;

    // 0x1806d5375: xor r10, r9
    r10 = v7658;

    // 0x1806d537c: mov rcx, r10
    rcx = v7667;

    // 0x1806d5383: mov r11, r10
    r11 = v7667;

    // 0x1806d53a7: sub rdx, rax
    rdx = v7506;

    // 0x1806d53b0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5044;

    // 0x1806d53be: and ecx, dword ptr [rbp - 0x10]
    rcx = t309;

    // 0x1806d53c1: or ecx, r12d
    rcx = t309;

    // 0x1806d53c8: imul rdx, rcx
    rdx = t310;

    // 0x1806d53cc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3218;

    // 0x1806d53d3: sub rsi, rax
    rsi = v7790;

    // 0x1806d53d6: add rax, rdx
    rax = v7786;

    // 0x1806d53d9: sub rsi, rdx
    rsi = t311;

    // 0x1806d53dc: or r14, qword ptr [rbp - 0x28]
    r14 = v6976;

    // 0x1806d53e4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5520;

    // 0x1806d53e8: or rcx, r14
    rcx = v7834;

    // 0x1806d53eb: imul rsi, rcx
    rsi = t312;

    // 0x1806d53ef: add rsi, rax
    rsi = t313;

    // 0x1806d541e: mov r14, r13
    r14 = v7370;

    // 0x1806d5421: mov rbx, r13
    rbx = v7370;

    // 0x1806d5424: xor rbx, rax
    rbx = t314;

    // 0x1806d5427: imul rbx, rax
    rbx = t315;

    // 0x1806d542b: mov rcx, rbx
    rcx = v7898;

    // 0x1806d542e: shr rcx, 0x3c
    rcx = t316;

    // 0x1806d5432: mov r8, rbx
    r8 = v7898;

    // 0x1806d5435: shr r8, 0x20
    r8 = t317;

    // 0x1806d5439: shr r8, cl
    r8 = t318;

    // 0x1806d5446: xor r14, r11
    r14 = t319;

    // 0x1806d5449: imul r14, r11
    r14 = t320;

    // 0x1806d544d: mov rcx, r14
    rcx = v7936;

    // 0x1806d5450: shr rcx, 0x3c
    rcx = t321;

    // 0x1806d5454: mov r13, r14
    r13 = v7936;

    // 0x1806d5457: shr r13, 0x20
    r13 = t322;

    // 0x1806d545b: shr r13, cl
    r13 = t323;

    // 0x1806d545e: xor r8, rbx
    r8 = t324;

    // 0x1806d5461: imul r8, rax
    r8 = t325;

    // 0x1806d5465: xor r13, r14
    r13 = t326;

    // 0x1806d5468: imul r13, r11
    r13 = t327;

    // 0x1806d546c: xor r13, r8
    r13 = t328;

    // 0x1806d5479: xor r12, r13
    r12 = t329;

    // 0x1806d5486: lea rcx, [r12 + rax]
    rcx = t330;

    // 0x1806d548a: mov r11, rcx
    r11 = v8005;

    // 0x1806d548d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3296;

    // 0x1806d5494: and r11, rsi
    r11 = t331;

    // 0x1806d5497: add r11, r11
    r11 = t332;

    // 0x1806d549a: lea r8, [rcx + rsi]
    r8 = t333;

    // 0x1806d549e: mov rdx, r8
    rdx = v8026;

    // 0x1806d54a1: sub r8, r11
    r8 = t334;

    // 0x1806d54a4: mov r11, rsi
    r11 = v8009;

    // 0x1806d54a7: shr r11, 0x24
    r11 = t335;

    // 0x1806d54ab: mov rbx, rcx
    rbx = v8005;

    // 0x1806d54ae: mov rdi, rcx
    rdi = v8005;

    // 0x1806d54b1: shr rcx, 0x24
    rcx = t336;

    // 0x1806d54b5: and r11d, ecx
    r11 = t337;

    // 0x1806d54b8: xor r9, rsi
    r9 = t338;

    // 0x1806d54bb: mov r15, qword ptr [rbp - 0x128]
    r15 = v3244;

    // 0x1806d54c2: mov rcx, r15
    rcx = v8073;

    // 0x1806d54c5: sub rcx, r9
    rcx = t339;

    // 0x1806d54c8: mov r14, qword ptr [rbp - 0x48]
    r14 = v4203;

    // 0x1806d54cc: imul r14, rcx
    r14 = t340;

    // 0x1806d54d0: add r9, r14
    r9 = t341;

    // 0x1806d54dd: and rbx, r10
    rbx = t342;

    // 0x1806d54e0: and rdx, r10
    rdx = t343;

    // 0x1806d54e3: mov rax, rsi
    rax = v8009;

    // 0x1806d54e6: shr rax, 0x25
    rax = t344;

    // 0x1806d54ea: mov rsi, rdi
    rsi = v8049;

    // 0x1806d54ed: shr rsi, 0x25
    rsi = t345;

    // 0x1806d54f4: adc esi, eax
    rsi = t346;

    // 0x1806d54f6: and r8, r10
    r8 = t347;

    // 0x1806d54f9: mov rdi, r10
    rdi = v8099;

    // 0x1806d54ff: sbb esi, r11d
    rsi = t348;

    // 0x1806d5502: shl rsi, 0x25
    rsi = t349;

    // 0x1806d5506: or rsi, r8
    rsi = t350;

    // 0x1806d5510: mov r8, rsi
    r8 = v8183;

    // 0x1806d5513: sub r8, r9
    r8 = t351;

    // 0x1806d5516: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5581;

    // 0x1806d551a: mov rdx, rsi
    rdx = v8211;

    // 0x1806d551d: imul rdx, r8
    rdx = t352;

    // 0x1806d5521: add r14, rdx
    r14 = t353;

    // 0x1806d5524: sub rcx, r14
    rcx = t354;

    // 0x1806d5531: imul rax, r15
    rax = t355;

    // 0x1806d5535: mov r14, qword ptr [rbp - 0x38]
    r14 = v3366;

    // 0x1806d5539: imul rcx, r14
    rcx = v8227;

    // 0x1806d553d: lea r11, [rdx + rcx]
    r11 = t356;

    // 0x1806d5541: sub r8, r11
    r8 = t357;

    // 0x1806d5544: add r11, r9
    r11 = t358;

    // 0x1806d5547: sub rax, r9
    rax = t359;

    // 0x1806d554a: sub rax, rdx
    rax = t360;

    // 0x1806d554d: sub rax, rcx
    rax = t361;

    // 0x1806d5550: mov r9, qword ptr [rbp - 0x30]
    r9 = v5500;

    // 0x1806d5554: imul r8, r9
    r8 = t362;

    // 0x1806d5558: add r11, r8
    r11 = t363;

    // 0x1806d555b: sub rax, r8
    rax = t364;

    // 0x1806d555e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7816;

    // 0x1806d5566: add rax, r11
    rax = v8295;

    // 0x1806d5569: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5825;

    // 0x1806d5570: add rcx, 0x27
    rcx = t365;

    // 0x1806d5574: and rcx, rdi
    rcx = t366;

    // 0x1806d557b: mov rdx, rcx
    rdx = v8335;

    // 0x1806d557e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5899;

    // 0x1806d5585: adc ecx, dword ptr [rbp - 0x108]
    rcx = t367;

    // 0x1806d558b: shl rcx, 0x25
    rcx = t368;

    // 0x1806d558f: or rcx, rdx
    rcx = t369;

    // 0x1806d5592: mov r8, qword ptr [rbp - 0x78]
    r8 = v5919;

    // 0x1806d5596: shl r8, 0x25
    r8 = t370;

    // 0x1806d559a: add r8, qword ptr [rbp - 0x80]
    r8 = t371;

    // 0x1806d559e: sub r8, rcx
    r8 = t372;

    // 0x1806d55a1: imul r8, qword ptr [rbp - 8]
    r8 = t373;

    // 0x1806d55a6: add r8, rcx
    r8 = t374;

    // 0x1806d55a9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3257;

    // 0x1806d55b0: sub rdx, r8
    rdx = t375;

    // 0x1806d55b3: mov rcx, r8
    rcx = v8406;

    // 0x1806d55b6: mov r11, qword ptr [rbp - 0x48]
    r11 = v4203;

    // 0x1806d55ba: mov rbx, r11
    rbx = v8426;

    // 0x1806d55bd: imul rbx, rdx
    rbx = t376;

    // 0x1806d55c1: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3205;

    // 0x1806d55c8: sub r8, rcx
    r8 = t377;

    // 0x1806d55cb: sub r8, rbx
    r8 = t378;

    // 0x1806d55ce: sub rdx, rbx
    rdx = t379;

    // 0x1806d55d1: add rbx, rcx
    rbx = t380;

    // 0x1806d55d4: mov rcx, r8
    rcx = v8444;

    // 0x1806d55d7: imul rcx, rsi
    rcx = t381;

    // 0x1806d55db: sub rdx, rcx
    rdx = t382;

    // 0x1806d55de: sub r8, rcx
    r8 = t383;

    // 0x1806d55e1: add rbx, rcx
    rbx = t384;

    // 0x1806d55e4: mov rcx, rdx
    rcx = v8474;

    // 0x1806d55e7: imul rcx, r14
    rcx = v8498;

    // 0x1806d55eb: sub r8, rcx
    r8 = t385;

    // 0x1806d55ee: sub rdx, rcx
    rdx = t386;

    // 0x1806d55f1: add rbx, rcx
    rbx = t387;

    // 0x1806d55f4: mov rcx, r8
    rcx = v8504;

    // 0x1806d55f7: imul rcx, r9
    rcx = t388;

    // 0x1806d55fb: sub rdx, rcx
    rdx = t389;

    // 0x1806d55fe: add rbx, rcx
    rbx = t390;

    // 0x1806d5601: mov rsi, r10
    rsi = v8311;

    // 0x1806d5608: add rbx, rdx
    rbx = v8542;

    // 0x1806d5615: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2792;

    // 0x1806d5620: mov r8, qword ptr [rbp - 0x58]
    r8 = v2807;

    // 0x1806d562d: mov r10, qword ptr [rbp - 0x68]
    r10 = v7096;

    // 0x1806d5638: add r15, rdx
    r15 = v8566;

    // 0x1806d563b: mov r14, qword ptr [rbp - 0x40]
    r14 = v4597;

    // 0x1806d563f: mov rdx, r14
    rdx = v8612;

    // 0x1806d5642: shr rdx, cl
    rdx = t391;

    // 0x1806d5645: sub rdx, r10
    rdx = v8616;

    // 0x1806d5648: imul rdx, qword ptr [rbp - 8]
    rdx = t392;

    // 0x1806d564d: add rdx, r10
    rdx = v8631;

    // 0x1806d5650: mov r10, r14
    r10 = v8612;

    // 0x1806d5653: sub r10, rdx
    r10 = t393;

    // 0x1806d5656: imul r10, qword ptr [rbp - 0x50]
    r10 = t394;

    // 0x1806d565b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3270;

    // 0x1806d5662: sub rcx, rdx
    rcx = t395;

    // 0x1806d5665: sub rcx, r10
    rcx = t396;

    // 0x1806d5668: add r10, rdx
    r10 = t397;

    // 0x1806d566f: add r10, rcx
    r10 = v8675;

    // 0x1806d5695: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3283;

    // 0x1806d569c: imul rcx, rdx
    rcx = t398;

    // 0x1806d56a0: and rdx, 0xffffffffffffff00
    rdx = t399;

    // 0x1806d56ab: or r8, rdx
    r8 = t400;

    // 0x1806d56ae: sub rsi, r8
    rsi = t401;

    // 0x1806d56bb: add rdx, rsi
    rdx = t402;

    // 0x1806d56be: mov rsi, r11
    rsi = v8426;

    // 0x1806d56c1: mov r14, r11
    r14 = v8426;

    // 0x1806d56c4: or rsi, qword ptr [rbp - 0xd0]
    rsi = t403;

    // 0x1806d56d5: xor r11, r13
    r11 = t404;

    // 0x1806d56d8: imul rsi, rdx
    rsi = t405;

    // 0x1806d56dc: add r8, rsi
    r8 = t406;

    // 0x1806d56df: sub r11, r8
    r11 = t407;

    // 0x1806d56ec: add rdi, r11
    rdi = t408;

    // 0x1806d56ef: sub rdx, rsi
    rdx = t409;

    // 0x1806d56f2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5581;

    // 0x1806d56f6: imul rsi, rdi
    rsi = t410;

    // 0x1806d56fa: sub rcx, r8
    rcx = t411;

    // 0x1806d56fd: add r8, rsi
    r8 = t412;

    // 0x1806d5700: sub rdx, rsi
    rdx = t413;

    // 0x1806d5703: sub rdi, rsi
    rdi = t414;

    // 0x1806d5706: sub rcx, rsi
    rcx = t415;

    // 0x1806d5709: mov r11, qword ptr [rbp - 0x38]
    r11 = v3366;

    // 0x1806d570d: imul rdx, r11
    rdx = v8852;

    // 0x1806d5711: add r8, rdx
    r8 = t416;

    // 0x1806d5714: sub rdi, rdx
    rdi = t417;

    // 0x1806d5717: sub rcx, rdx
    rcx = t418;

    // 0x1806d571a: imul rdi, r9
    rdi = t419;

    // 0x1806d571e: add r8, rdi
    r8 = t420;

    // 0x1806d5721: sub rcx, rdi
    rcx = t421;

    // 0x1806d5724: mov r10, qword ptr [rbp - 0x10]
    r10 = v7816;

    // 0x1806d572c: add rcx, r8
    rcx = v8910;

    // 0x1806d572f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3296;

    // 0x1806d5736: mov r13, qword ptr [rbp - 0x98]
    r13 = v8183;

    // 0x1806d573d: sub r9, r13
    r9 = t422;

    // 0x1806d5742: mov r8, qword ptr [rbp - 0x118]
    r8 = v5459;

    // 0x1806d5749: or r8, qword ptr [rbp - 0xa0]
    r8 = t423;

    // 0x1806d5750: setne sil
    rsi = t424;

    // 0x1806d5754: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3344;

    // 0x1806d575b: or rdi, qword ptr [rbp - 0x168]
    rdi = v3132;

    // 0x1806d5764: or rdi, r8
    rdi = v8961;

    // 0x1806d5767: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2673;

    // 0x1806d576e: mov r8, qword ptr [rbp - 0x18]
    r8 = v7256;

    // 0x1806d5775: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7847;

    // 0x1806d5792: mov rax, qword ptr [rbp - 0x40]
    rax = v8687;

    // 0x1806d57a4: mov r15, rdi
    r15 = v8993;

    // 0x1806d57a7: setne dl
    rdx = t425;

    // 0x1806d57aa: or esi, r11d
    rsi = t426;

    // 0x1806d57ad: mov r8, r11
    r8 = v8876;

    // 0x1806d57b0: mov eax, r14d
    rax = t75;

    // 0x1806d57b3: not al
    rax = t427;

    // 0x1806d57b5: movzx eax, al
    rax = t428;

    // 0x1806d57b8: or eax, esi
    rax = t429;

    // 0x1806d57ba: and edx, eax
    rdx = t430;

    // 0x1806d57bc: mov r11, r10
    r11 = v8926;

    // 0x1806d57bf: or rdx, r10
    rdx = v9109;

    // 0x1806d57c2: imul rdx, r9
    rdx = t431;

    // 0x1806d57c6: add rdx, r13
    rdx = t432;

    // 0x1806d57d0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3834;

    // 0x1806d57d7: shl rdx, 0x25
    rdx = t433;

    // 0x1806d57db: add rdx, qword ptr [rbp - 0x150]
    rdx = t434;

    // 0x1806d57e2: mov rax, qword ptr [rbp - 0x120]
    rax = v5100;

    // 0x1806d57e9: sub rax, rdx
    rax = t435;

    // 0x1806d57f4: lea rcx, [rax + rdx]
    rcx = v9157;

    // 0x1806d57f8: mov rsi, rax
    rsi = v9175;

    // 0x1806d5805: imul rdx, rax
    rdx = t436;

    // 0x1806d5809: sub rdx, rsi
    rdx = v9185;

    // 0x1806d580c: imul rdx, r14
    rdx = t437;

    // 0x1806d5810: sub r12, rcx
    r12 = t438;

    // 0x1806d5813: sub r12, rdx
    r12 = t439;

    // 0x1806d5820: add r12, rsi
    r12 = t440;

    // 0x1806d5826: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2794;

    // 0x1806d5831: sub rax, rcx
    rax = t441;

    // 0x1806d5834: sub rsi, rcx
    rsi = t441;

    // 0x1806d5837: add rcx, rdx
    rcx = t442;

    // 0x1806d583a: sub rax, rdx
    rax = t443;

    // 0x1806d583d: sub rsi, rdx
    rsi = t444;

    // 0x1806d5840: mov rdx, r12
    rdx = v9219;

    // 0x1806d5843: mov r10, qword ptr [rbp - 0x20]
    r10 = v5581;

    // 0x1806d5847: imul rdx, r10
    rdx = t445;

    // 0x1806d584b: add rcx, rdx
    rcx = t446;

    // 0x1806d584e: sub rax, rdx
    rax = t447;

    // 0x1806d5851: sub r12, rdx
    r12 = t448;

    // 0x1806d5854: sub rsi, rdx
    rsi = t449;

    // 0x1806d5857: mov rdx, rsi
    rdx = v9312;

    // 0x1806d585a: imul rax, r8
    rax = v9296;

    // 0x1806d585e: add rcx, rax
    rcx = t450;

    // 0x1806d5861: sub r12, rax
    r12 = t451;

    // 0x1806d5867: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5500;

    // 0x1806d586b: imul r12, rbx
    r12 = t452;

    // 0x1806d586f: add rcx, r12
    rcx = t453;

    // 0x1806d5872: sub rdx, r12
    rdx = t454;

    // 0x1806d5879: mov r9, r11
    r9 = v9116;

    // 0x1806d587c: add rdx, rcx
    rdx = v9356;

    // 0x1806d58a5: sub rcx, rax
    rcx = v9411;

    // 0x1806d58ad: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7127;

    // 0x1806d58b4: sub rdx, rax
    rdx = v9425;

    // 0x1806d58b7: sub rdx, rcx
    rdx = v9427;

    // 0x1806d58ba: mov rsi, rdx
    rsi = v9435;

    // 0x1806d58c7: add rdx, rsi
    rdx = t455;

    // 0x1806d58cf: add rax, qword ptr [rbp - 0xe8]
    rax = v3192;

    // 0x1806d58d6: add rax, rcx
    rax = v9459;

    // 0x1806d58f7: imul r11, r14
    r11 = t456;

    // 0x1806d58fb: add rcx, rdx
    rcx = v9477;

    // 0x1806d590f: imul r14, rcx
    r14 = t457;

    // 0x1806d5913: add r14, qword ptr [rbp - 0x170]
    r14 = t458;

    // 0x1806d5924: lea rax, [r11 + rdx]
    rax = t459;

    // 0x1806d5928: imul rax, r10
    rax = t460;

    // 0x1806d592c: sub r11, rax
    r11 = t461;

    // 0x1806d592f: lea rdi, [r11 + rcx]
    rdi = t462;

    // 0x1806d5933: imul rdi, r8
    rdi = v9548;

    // 0x1806d5937: sub r11, rdi
    r11 = t463;

    // 0x1806d593a: add rdx, r11
    rdx = t464;

    // 0x1806d593d: imul rdx, rbx
    rdx = t465;

    // 0x1806d5941: sub r11, rdx
    r11 = t466;

    // 0x1806d5944: add r11, rcx
    r11 = t467;

    // 0x1806d594b: add rax, r14
    rax = t468;

    // 0x1806d594e: add rax, rdi
    rax = t469;

    // 0x1806d5951: add rax, rdx
    rax = t470;

    // 0x1806d5954: add rax, r11
    rax = v9610;

    // 0x1806d5961: add rcx, rax
    rcx = t471;

    // 0x1806d5964: add rcx, qword ptr [rbp - 0x18]
    rcx = t472;

    // 0x1806d5968: mov r12, r15
    r12 = v9078;

    // 0x1806d5972: pop rbp
    rbp = v2057;

    // 0x1803cd4a0: mov rsp, r12
    rsp = v9644;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9008;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8317;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8556;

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
    r9 = v9054;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8932;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9129;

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
    rax = v9378;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v9686;

    // 0x180198970: mov r8, rcx
    r8 = v9686;

    // 0x180198973: imul r8, rax
    r8 = t473;

    // 0x180198977: mov r14, r8
    r14 = v9824;

    // 0x18019897a: shr r14, 0x20
    r14 = t474;

    // 0x18019897e: mov rcx, r8
    rcx = v9824;

    // 0x180198981: shr rcx, 0x3c
    rcx = t475;

    // 0x180198985: shr r14, cl
    r14 = t476;

    // 0x180198988: mov rsi, rdx
    rsi = v9688;

    // 0x18019898b: xor r14, r8
    r14 = t477;

    // 0x18019898e: imul r14, rax
    r14 = t478;

    // 0x180198992: xor r14, rdi
    r14 = t479;

    // 0x18019899f: imul rax, r14
    rax = t480;

    // 0x1801989aa: neg rax
    rax = t481;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t482;

    // 0x1801989c6: neg rax
    rax = t483;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t484;

    // 0x1801989e2: neg rax
    rax = t485;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t486;

    // 0x180198a01: xor r8, rdi
    r8 = t487;

    // 0x180198a04: xor r8, rax
    r8 = t488;

    // 0x180198a11: imul rax, r14
    rax = t489;

    // 0x180198a1c: sub r9, rax
    r9 = t490;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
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
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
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
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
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
    *(uint8_t*)0x7fff001feebf = t512;
    *(uint8_t*)0x7fff001feebe = t513;
    *(uint8_t*)0x7fff001feebd = t514;
    *(uint8_t*)0x7fff001feebc = t515;
    *(uint8_t*)0x7fff001feebb = t516;
    *(uint8_t*)0x7fff001feeba = t517;
    *(uint8_t*)0x7fff001feeb9 = t518;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t519;
    *(uint8_t*)0x7fff001feec6 = t520;
    *(uint8_t*)0x7fff001feec5 = t521;
    *(uint8_t*)0x7fff001feec4 = t522;
    *(uint8_t*)0x7fff001feec3 = t523;
    *(uint8_t*)0x7fff001feec2 = t524;
    *(uint8_t*)0x7fff001feec1 = t525;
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
    *(uint8_t*)0x7fff001feee7 = t526;
    *(uint8_t*)0x7fff001feee6 = t527;
    *(uint8_t*)0x7fff001feee5 = t528;
    *(uint8_t*)0x7fff001feee4 = t529;
    *(uint8_t*)0x7fff001feee3 = t530;
    *(uint8_t*)0x7fff001feee2 = t531;
    *(uint8_t*)0x7fff001feee1 = t532;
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
    *(uint8_t*)0x7fff001feeff = t533;
    *(uint8_t*)0x7fff001feefe = t534;
    *(uint8_t*)0x7fff001feefd = t535;
    *(uint8_t*)0x7fff001feefc = t536;
    *(uint8_t*)0x7fff001feefb = t537;
    *(uint8_t*)0x7fff001feefa = t538;
    *(uint8_t*)0x7fff001feef9 = t539;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t540;
    *(uint8_t*)0x7fff001fef0e = t541;
    *(uint8_t*)0x7fff001fef0d = t542;
    *(uint8_t*)0x7fff001fef0c = t543;
    *(uint8_t*)0x7fff001fef0b = t544;
    *(uint8_t*)0x7fff001fef0a = t545;
    *(uint8_t*)0x7fff001fef09 = t546;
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
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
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
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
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
    *(uint8_t*)0x7fff001fef7f = t561;
    *(uint8_t*)0x7fff001fef7e = t562;
    *(uint8_t*)0x7fff001fef7d = t563;
    *(uint8_t*)0x7fff001fef7c = t564;
    *(uint8_t*)0x7fff001fef7b = t565;
    *(uint8_t*)0x7fff001fef7a = t566;
    *(uint8_t*)0x7fff001fef79 = t567;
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
    *(uint8_t*)0x7fff001fefbf = t568;
    *(uint8_t*)0x7fff001fefbe = t569;
    *(uint8_t*)0x7fff001fefbd = t570;
    *(uint8_t*)0x7fff001fefbc = t571;
    *(uint8_t*)0x7fff001fefbb = t572;
    *(uint8_t*)0x7fff001fefba = t573;
    *(uint8_t*)0x7fff001fefb9 = t574;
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

    // 0x1803bebbf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a4eb49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a4eb5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806d4485: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806d44a0: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2794;

    // 0x1806d44bb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb122c4ea7e20d608;

    // 0x1806d44be: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x38;
    *(uint8_t*)0x7fff001fedde = 0x4;
    *(uint8_t*)0x7fff001feddd = 0x8b;
    *(uint8_t*)0x7fff001feddc = 0x76;
    *(uint8_t*)0x7fff001feddb = 0x7a;
    *(uint8_t*)0x7fff001fedda = 0xc9;
    *(uint8_t*)0x7fff001fedd9 = 0x12;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1806d44c9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2837;

    // 0x1806d4553: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2852;

    // 0x1806d4590: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x1806d45bb: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3096;

    // 0x1806d45d1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3132;

    // 0x1806d4604: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xee;
    *(uint8_t*)0x7fff001fed4e = 0xdd;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0x4c;
    *(uint8_t*)0x7fff001fed4a = 0x47;
    *(uint8_t*)0x7fff001fed49 = 0x10;
    *(uint64_t*)0x7fff001fed48 = v3192;

    // 0x1806d4610: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v3205;

    // 0x1806d461c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v3218;

    // 0x1806d4628: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v3231;

    // 0x1806d4634: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t589;
    *(uint8_t*)0x7fff001fed0e = t590;
    *(uint8_t*)0x7fff001fed0d = t591;
    *(uint8_t*)0x7fff001fed0c = t592;
    *(uint8_t*)0x7fff001fed0b = t593;
    *(uint8_t*)0x7fff001fed0a = t594;
    *(uint8_t*)0x7fff001fed09 = t595;
    *(uint64_t*)0x7fff001fed08 = v3244;

    // 0x1806d4643: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t596;
    *(uint8_t*)0x7fff001fed06 = t597;
    *(uint8_t*)0x7fff001fed05 = t598;
    *(uint8_t*)0x7fff001fed04 = t599;
    *(uint8_t*)0x7fff001fed03 = t600;
    *(uint8_t*)0x7fff001fed02 = t601;
    *(uint8_t*)0x7fff001fed01 = t602;
    *(uint64_t*)0x7fff001fed00 = v3257;

    // 0x1806d4652: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t603;
    *(uint8_t*)0x7fff001fecf6 = t604;
    *(uint8_t*)0x7fff001fecf5 = t605;
    *(uint8_t*)0x7fff001fecf4 = t606;
    *(uint8_t*)0x7fff001fecf3 = t607;
    *(uint8_t*)0x7fff001fecf2 = t608;
    *(uint8_t*)0x7fff001fecf1 = t609;
    *(uint64_t*)0x7fff001fecf0 = v3270;

    // 0x1806d4661: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t610;
    *(uint8_t*)0x7fff001fecde = t611;
    *(uint8_t*)0x7fff001fecdd = t612;
    *(uint8_t*)0x7fff001fecdc = t613;
    *(uint8_t*)0x7fff001fecdb = t614;
    *(uint8_t*)0x7fff001fecda = t615;
    *(uint8_t*)0x7fff001fecd9 = t616;
    *(uint64_t*)0x7fff001fecd8 = v3283;

    // 0x1806d4670: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t617;
    *(uint8_t*)0x7fff001fed5e = t618;
    *(uint8_t*)0x7fff001fed5d = t619;
    *(uint8_t*)0x7fff001fed5c = t620;
    *(uint8_t*)0x7fff001fed5b = t621;
    *(uint8_t*)0x7fff001fed5a = t622;
    *(uint8_t*)0x7fff001fed59 = t623;
    *(uint64_t*)0x7fff001fed58 = v3296;

    // 0x1806d467f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t624;
    *(uint8_t*)0x7fff001fed96 = t625;
    *(uint8_t*)0x7fff001fed95 = t626;
    *(uint8_t*)0x7fff001fed94 = t627;
    *(uint8_t*)0x7fff001fed93 = t628;
    *(uint8_t*)0x7fff001fed92 = t629;
    *(uint8_t*)0x7fff001fed91 = t630;
    *(uint64_t*)0x7fff001fed90 = v3309;

    // 0x1806d46a1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3344;

    // 0x1806d46b2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3366;

    // 0x1806d46c5: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1806d46cf: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3403;

    // 0x1806d4705: cmp rcx, rax
    *(bytes<0>*)<sym> = t631;

    // 0x1806d470b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t632;
    *(uint8_t*)0x7fff001fedb6 = t633;
    *(uint8_t*)0x7fff001fedb5 = t634;
    *(uint8_t*)0x7fff001fedb4 = t635;
    *(uint8_t*)0x7fff001fedb3 = t636;
    *(uint8_t*)0x7fff001fedb2 = t637;
    *(uint8_t*)0x7fff001fedb1 = t638;
    *(uint64_t*)0x7fff001fedb0 = v3470;

    // 0x1806d470f: mov eax, edi
    *(bytes<0>*)<sym> = t639;

    // 0x1806d4714: adc eax, 0
    *(bytes<0>*)<sym> = t640;

    // 0x1806d4755: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3532;

    // 0x1806d4762: cmp rcx, r15
    *(bytes<0>*)<sym> = t641;

    // 0x1806d4765: mov r9d, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x1806d476b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t643;
    *(uint8_t*)0x7fff001fee0e = t644;
    *(uint8_t*)0x7fff001fee0d = t645;
    *(uint8_t*)0x7fff001fee0c = t646;
    *(uint8_t*)0x7fff001fee0b = t647;
    *(uint8_t*)0x7fff001fee0a = t648;
    *(uint8_t*)0x7fff001fee09 = t649;
    *(uint64_t*)0x7fff001fee08 = v3519;

    // 0x1806d476f: adc r9d, 0
    *(bytes<0>*)<sym> = t650;

    // 0x1806d4773: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806d4777: adc r9d, -1
    *(bytes<0>*)<sym> = t651;

    // 0x1806d4785: cmp r14, 0xc
    *(bytes<0>*)<sym> = t652;

    // 0x1806d478c: adc r14d, 0
    *(bytes<0>*)<sym> = t653;

    // 0x1806d4790: shr r14d, 0x1a
    *(bytes<0>*)<sym> = t654;

    // 0x1806d4794: and r14d, 1
    *(bytes<0>*)<sym> = t655;

    // 0x1806d47a1: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t656;
    *(uint8_t*)0x7fff001fedbe = t657;
    *(uint8_t*)0x7fff001fedbd = t658;
    *(uint8_t*)0x7fff001fedbc = t659;
    *(uint8_t*)0x7fff001fedbb = t660;
    *(uint8_t*)0x7fff001fedba = t661;
    *(uint8_t*)0x7fff001fedb9 = t662;
    *(uint64_t*)0x7fff001fedb8 = v3743;

    // 0x1806d47ab: cmp r11, 1
    *(bytes<0>*)<sym> = t663;

    // 0x1806d47af: mov edi, r15d
    *(bytes<0>*)<sym> = t664;

    // 0x1806d47b2: sbb edi, -1
    *(bytes<0>*)<sym> = t665;

    // 0x1806d47b5: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint32_t*)0x7fff001fee20 = v3782;

    // 0x1806d47b8: sub r8d, edi
    *(bytes<0>*)<sym> = t669;

    // 0x1806d47be: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t670;
    *(uint8_t*)0x7fff001fece6 = t671;
    *(uint8_t*)0x7fff001fece5 = t672;
    *(uint8_t*)0x7fff001fece4 = t673;
    *(uint8_t*)0x7fff001fece3 = t674;
    *(uint8_t*)0x7fff001fece2 = t675;
    *(uint8_t*)0x7fff001fece1 = t676;
    *(uint64_t*)0x7fff001fece0 = v3807;

    // 0x1806d47c5: cmp rbx, r10
    *(bytes<0>*)<sym> = v3807;

    // 0x1806d47c8: adc r8d, 0
    *(bytes<0>*)<sym> = t677;

    // 0x1806d47cc: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t678;
    *(uint8_t*)0x7fff001fecee = t679;
    *(uint8_t*)0x7fff001feced = t680;
    *(uint8_t*)0x7fff001fecec = t681;
    *(uint8_t*)0x7fff001feceb = t682;
    *(uint8_t*)0x7fff001fecea = t683;
    *(uint8_t*)0x7fff001fece9 = t684;
    *(uint64_t*)0x7fff001fece8 = v3834;

    // 0x1806d47d6: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t685;

    // 0x1806d47d9: and ebx, 1
    *(bytes<0>*)<sym> = t686;

    // 0x1806d47f6: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1806d48e3: movzx ecx, bl
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x1806d48e6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t689;
    *(uint8_t*)0x7fff001fedee = t690;
    *(uint8_t*)0x7fff001feded = t691;
    *(uint8_t*)0x7fff001fedec = t692;
    *(uint8_t*)0x7fff001fedeb = t693;
    *(uint8_t*)0x7fff001fedea = t694;
    *(uint8_t*)0x7fff001fede9 = t695;
    *(uint64_t*)0x7fff001fede8 = v4203;

    // 0x1806d4984: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7da8bd92cc7c28;

    // 0x1806d49c5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7b8f9973ac2e4b34;

    // 0x1806d4a07: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd4ffe11c7cba0cee;

    // 0x1806d4a17: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t696;
    *(uint8_t*)0x7fff001fede6 = t697;
    *(uint8_t*)0x7fff001fede5 = t698;
    *(uint8_t*)0x7fff001fede4 = t699;
    *(uint8_t*)0x7fff001fede3 = t700;
    *(uint8_t*)0x7fff001fede2 = t701;
    *(uint8_t*)0x7fff001fede1 = t702;
    *(uint64_t*)0x7fff001fede0 = v4227;

    // 0x1806d4a4c: cmp r9, 8
    *(bytes<0>*)<sym> = t703;

    // 0x1806d4a54: adc r10d, 0
    *(bytes<0>*)<sym> = t704;

    // 0x1806d4ad7: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4746;

    // 0x1806d4b07: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4791;

    // 0x1806d4b1e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4902;

    // 0x1806d4b55: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v4971;

    // 0x1806d4b74: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5017;

    // 0x1806d4b83: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5044;

    // 0x1806d4ba9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5100;

    // 0x1806d4c9e: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t705;
    *(uint8_t*)0x7fff001fed96 = t706;
    *(uint8_t*)0x7fff001fed95 = t707;
    *(uint8_t*)0x7fff001fed94 = t708;
    *(uint8_t*)0x7fff001fed93 = t709;
    *(uint8_t*)0x7fff001fed92 = t710;
    *(uint8_t*)0x7fff001fed91 = t711;
    *(uint64_t*)0x7fff001fed90 = v5374;

    // 0x1806d4cce: mov word ptr [r10 + r8], di
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint16_t*)0x7fff001fed78 = 0x0;

    // 0x1806d4cea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t712;
    *(uint8_t*)0x7fff001fed1e = t713;
    *(uint8_t*)0x7fff001fed1d = t714;
    *(uint8_t*)0x7fff001fed1c = t715;
    *(uint8_t*)0x7fff001fed1b = t716;
    *(uint8_t*)0x7fff001fed1a = t717;
    *(uint8_t*)0x7fff001fed19 = t718;
    *(uint64_t*)0x7fff001fed18 = v5459;

    // 0x1806d4cf9: and eax, r14d
    *(bytes<0>*)<sym> = t719;

    // 0x1806d4d04: and ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1806d4d06: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t721;
    *(uint8_t*)0x7fff001fee06 = t722;
    *(uint8_t*)0x7fff001fee05 = t723;
    *(uint8_t*)0x7fff001fee04 = t724;
    *(uint8_t*)0x7fff001fee03 = t725;
    *(uint8_t*)0x7fff001fee02 = t726;
    *(uint8_t*)0x7fff001fee01 = t727;
    *(uint64_t*)0x7fff001fee00 = v5500;

    // 0x1806d4d18: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t728;
    *(uint8_t*)0x7fff001fede6 = t729;
    *(uint8_t*)0x7fff001fede5 = t730;
    *(uint8_t*)0x7fff001fede4 = t731;
    *(uint8_t*)0x7fff001fede3 = t732;
    *(uint8_t*)0x7fff001fede2 = t733;
    *(uint8_t*)0x7fff001fede1 = t734;
    *(uint64_t*)0x7fff001fede0 = v5520;

    // 0x1806d4d30: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t735;

    // 0x1806d4d33: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t736;
    *(uint8_t*)0x7fff001fee16 = t737;
    *(uint8_t*)0x7fff001fee15 = t738;
    *(uint8_t*)0x7fff001fee14 = t739;
    *(uint8_t*)0x7fff001fee13 = t740;
    *(uint8_t*)0x7fff001fee12 = t741;
    *(uint8_t*)0x7fff001fee11 = t742;
    *(uint64_t*)0x7fff001fee10 = v5581;

    // 0x1806d4d55: cmp rcx, rax
    *(bytes<0>*)<sym> = t743;

    // 0x1806d4d5c: mov edx, r15d
    *(bytes<0>*)<sym> = t744;

    // 0x1806d4d5f: adc edx, -1
    *(bytes<0>*)<sym> = t745;

    // 0x1806d4d77: sub qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = t753;

    // 0x1806d4d7e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t754;
    *(uint8_t*)0x7fff001fed3e = t755;
    *(uint8_t*)0x7fff001fed3d = t756;
    *(uint8_t*)0x7fff001fed3c = t757;
    *(uint8_t*)0x7fff001fed3b = t758;
    *(uint8_t*)0x7fff001fed3a = t759;
    *(uint8_t*)0x7fff001fed39 = t760;
    *(uint64_t*)0x7fff001fed38 = v5647;

    // 0x1806d4da4: cmp rcx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t761;

    // 0x1806d4da8: adc r15d, 0
    *(bytes<0>*)<sym> = t762;

    // 0x1806d4dac: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806d4db0: adc r15d, -1
    *(bytes<0>*)<sym> = t763;

    // 0x1806d4dc2: cmp rsi, rax
    *(bytes<0>*)<sym> = t764;

    // 0x1806d4dc8: adc edi, 0
    *(bytes<0>*)<sym> = t765;

    // 0x1806d4dcb: shr edi, 0x1a
    *(bytes<0>*)<sym> = t766;

    // 0x1806d4dce: and edi, 1
    *(bytes<0>*)<sym> = t767;

    // 0x1806d4dd4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = v1039;
    *(uint8_t*)0x7fff001fedf6 = v1037;
    *(uint8_t*)0x7fff001fedf5 = v1035;
    *(uint8_t*)0x7fff001fedf4 = v1033;
    *(uint8_t*)0x7fff001fedf3 = v1031;
    *(uint8_t*)0x7fff001fedf2 = v1029;
    *(uint8_t*)0x7fff001fedf1 = v1027;
    *(uint64_t*)0x7fff001fedf0 = v4597;

    // 0x1806d4dd8: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t768;
    *(uint8_t*)0x7fff001fed26 = t769;
    *(uint8_t*)0x7fff001fed25 = t770;
    *(uint8_t*)0x7fff001fed24 = t771;
    *(uint8_t*)0x7fff001fed23 = t772;
    *(uint8_t*)0x7fff001fed22 = t773;
    *(uint8_t*)0x7fff001fed21 = t774;
    *(uint64_t*)0x7fff001fed20 = v5825;

    // 0x1806d4de5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t775;
    *(uint8_t*)0x7fff001fedb6 = t776;
    *(uint8_t*)0x7fff001fedb5 = t777;
    *(uint8_t*)0x7fff001fedb4 = t778;
    *(uint8_t*)0x7fff001fedb3 = t779;
    *(uint8_t*)0x7fff001fedb2 = t780;
    *(uint8_t*)0x7fff001fedb1 = t781;
    *(uint64_t*)0x7fff001fedb0 = v5857;

    // 0x1806d4de9: cmp qword ptr [rbp - 0x78], rax
    *(bytes<0>*)<sym> = t782;

    // 0x1806d4df5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5885;

    // 0x1806d4dfc: sub r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t669;

    // 0x1806d4e00: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t783;
    *(uint8_t*)0x7fff001fed36 = t784;
    *(uint8_t*)0x7fff001fed35 = t785;
    *(uint8_t*)0x7fff001fed34 = t786;
    *(uint8_t*)0x7fff001fed33 = t787;
    *(uint8_t*)0x7fff001fed32 = t788;
    *(uint8_t*)0x7fff001fed31 = t789;
    *(uint64_t*)0x7fff001fed30 = v5899;

    // 0x1806d4e07: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t790;

    // 0x1806d4e0b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t791;
    *(uint8_t*)0x7fff001fedbe = t792;
    *(uint8_t*)0x7fff001fedbd = t793;
    *(uint8_t*)0x7fff001fedbc = t794;
    *(uint8_t*)0x7fff001fedbb = t795;
    *(uint8_t*)0x7fff001fedba = t796;
    *(uint8_t*)0x7fff001fedb9 = t797;
    *(uint64_t*)0x7fff001fedb8 = v5919;

    // 0x1806d4e0f: shr esi, 0x1a
    *(bytes<0>*)<sym> = t798;

    // 0x1806d4e12: and esi, 1
    *(bytes<0>*)<sym> = t799;

    // 0x1806d4f1a: movzx r11d, sil
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x1806d4f1e: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t802;
    *(uint8_t*)0x7fff001fee26 = t803;
    *(uint8_t*)0x7fff001fee25 = t804;
    *(uint8_t*)0x7fff001fee24 = t805;
    *(uint8_t*)0x7fff001fee23 = t806;
    *(uint8_t*)0x7fff001fee22 = t807;
    *(uint8_t*)0x7fff001fee21 = t808;
    *(uint64_t*)0x7fff001fee20 = v6271;

    // 0x1806d4f7a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6381;

    // 0x1806d4f80: cmp qword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = v4902;

    // 0x1806d4fc2: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6453;

    // 0x1806d5018: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x7c;
    *(uint8_t*)0x7fff001feda6 = 0x8a;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x80;
    *(uint8_t*)0x7fff001feda1 = 0x7c;
    *(uint64_t*)0x7fff001feda0 = v6566;

    // 0x1806d5038: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t809;
    *(uint8_t*)0x7fff001fed46 = t810;
    *(uint8_t*)0x7fff001fed45 = t811;
    *(uint8_t*)0x7fff001fed44 = t812;
    *(uint8_t*)0x7fff001fed43 = t813;
    *(uint8_t*)0x7fff001fed42 = t814;
    *(uint8_t*)0x7fff001fed41 = t815;
    *(uint64_t*)0x7fff001fed40 = v6608;

    // 0x1806d5042: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t816;
    *(uint8_t*)0x7fff001fedd6 = t817;
    *(uint8_t*)0x7fff001fedd5 = t818;
    *(uint8_t*)0x7fff001fedd4 = t819;
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint64_t*)0x7fff001fedd0 = v6604;

    // 0x1806d517b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6976;

    // 0x1806d51e2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7096;

    // 0x1806d51f3: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t823;
    *(uint8_t*)0x7fff001fedae = t824;
    *(uint8_t*)0x7fff001fedad = t825;
    *(uint8_t*)0x7fff001fedac = t826;
    *(uint8_t*)0x7fff001fedab = t827;
    *(uint8_t*)0x7fff001fedaa = t828;
    *(uint8_t*)0x7fff001feda9 = t829;
    *(uint64_t*)0x7fff001feda8 = v7127;

    // 0x1806d523e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7109;

    // 0x1806d5245: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t830;
    *(uint8_t*)0x7fff001fee1e = t831;
    *(uint8_t*)0x7fff001fee1d = t832;
    *(uint8_t*)0x7fff001fee1c = t833;
    *(uint8_t*)0x7fff001fee1b = t834;
    *(uint8_t*)0x7fff001fee1a = t835;
    *(uint8_t*)0x7fff001fee19 = t836;
    *(uint64_t*)0x7fff001fee18 = v7256;

    // 0x1806d5269: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806d5270: cmp rsi, rax
    *(bytes<0>*)<sym> = v7312;

    // 0x1806d528e: mov esi, r13d
    *(bytes<0>*)<sym> = t837;

    // 0x1806d52a9: cmp rsi, rcx
    *(bytes<0>*)<sym> = t838;

    // 0x1806d52b0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t839;

    // 0x1806d52b3: sbb edi, 0
    *(bytes<0>*)<sym> = t840;

    // 0x1806d53be: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t841;

    // 0x1806d53c4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t842;
    *(uint8_t*)0x7fff001fee2e = t843;
    *(uint8_t*)0x7fff001fee2d = t844;
    *(uint8_t*)0x7fff001fee2c = t845;
    *(uint8_t*)0x7fff001fee2b = t846;
    *(uint8_t*)0x7fff001fee2a = t847;
    *(uint8_t*)0x7fff001fee29 = t848;
    *(uint64_t*)0x7fff001fee28 = v7768;

    // 0x1806d53e0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7816;

    // 0x1806d53f2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t849;
    *(uint8_t*)0x7fff001fed86 = t850;
    *(uint8_t*)0x7fff001fed85 = t851;
    *(uint8_t*)0x7fff001fed84 = t852;
    *(uint8_t*)0x7fff001fed83 = t853;
    *(uint8_t*)0x7fff001fed82 = t854;
    *(uint8_t*)0x7fff001fed81 = t855;
    *(uint64_t*)0x7fff001fed80 = v7847;

    // 0x1806d54b5: and r11d, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x1806d54f1: cmp rdx, rbx
    *(bytes<0>*)<sym> = t857;

    // 0x1806d54f4: adc esi, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1806d54fc: cmp rdx, r8
    *(bytes<0>*)<sym> = t859;

    // 0x1806d54ff: sbb esi, r11d
    *(bytes<0>*)<sym> = t860;

    // 0x1806d5509: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t861;
    *(uint8_t*)0x7fff001fed9e = t862;
    *(uint8_t*)0x7fff001fed9d = t863;
    *(uint8_t*)0x7fff001fed9c = t864;
    *(uint8_t*)0x7fff001fed9b = t865;
    *(uint8_t*)0x7fff001fed9a = t866;
    *(uint8_t*)0x7fff001fed99 = t867;
    *(uint64_t*)0x7fff001fed98 = v8183;

    // 0x1806d5577: cmp rcx, 0x27
    *(bytes<0>*)<sym> = t868;

    // 0x1806d5585: adc ecx, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t869;

    // 0x1806d5672: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t870;
    *(uint8_t*)0x7fff001fedf6 = t871;
    *(uint8_t*)0x7fff001fedf5 = t872;
    *(uint8_t*)0x7fff001fedf4 = t873;
    *(uint8_t*)0x7fff001fedf3 = t874;
    *(uint8_t*)0x7fff001fedf2 = t875;
    *(uint8_t*)0x7fff001fedf1 = t876;
    *(uint64_t*)0x7fff001fedf0 = v8687;

    // 0x1806d5772: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t877;
    *(uint8_t*)0x7fff001fee46 = t878;
    *(uint8_t*)0x7fff001fee45 = t879;
    *(uint8_t*)0x7fff001fee44 = t880;
    *(uint8_t*)0x7fff001fee43 = t881;
    *(uint8_t*)0x7fff001fee42 = t882;
    *(uint8_t*)0x7fff001fee41 = t883;
    *(uint64_t*)0x7fff001fee40 = v8995;

    // 0x1806d577c: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t884;
    *(uint8_t*)0x7fff001fee7e = t885;
    *(uint8_t*)0x7fff001fee7d = t886;
    *(uint8_t*)0x7fff001fee7c = t887;
    *(uint8_t*)0x7fff001fee7b = t888;
    *(uint8_t*)0x7fff001fee7a = t889;
    *(uint8_t*)0x7fff001fee79 = t890;
    *(uint64_t*)0x7fff001fee78 = v9008;

    // 0x1806d5780: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t891;
    *(uint8_t*)0x7fff001feebe = t892;
    *(uint8_t*)0x7fff001feebd = t893;
    *(uint8_t*)0x7fff001feebc = t894;
    *(uint8_t*)0x7fff001feebb = t895;
    *(uint8_t*)0x7fff001feeba = t896;
    *(uint8_t*)0x7fff001feeb9 = t897;
    *(uint64_t*)0x7fff001feeb8 = v8317;

    // 0x1806d5784: mov qword ptr [rdi + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t898;
    *(uint8_t*)0x7fff001feec6 = t899;
    *(uint8_t*)0x7fff001feec5 = t900;
    *(uint8_t*)0x7fff001feec4 = t901;
    *(uint8_t*)0x7fff001feec3 = t902;
    *(uint8_t*)0x7fff001feec2 = t903;
    *(uint8_t*)0x7fff001feec1 = t904;
    *(uint64_t*)0x7fff001feec0 = v8556;

    // 0x1806d578b: mov qword ptr [rdi + 0xc0], r15
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8604;

    // 0x1806d5796: mov qword ptr [rdi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t905;
    *(uint8_t*)0x7fff001fef0e = t906;
    *(uint8_t*)0x7fff001fef0d = t907;
    *(uint8_t*)0x7fff001fef0c = t908;
    *(uint8_t*)0x7fff001fef0b = t909;
    *(uint8_t*)0x7fff001fef0a = t910;
    *(uint8_t*)0x7fff001fef09 = t911;
    *(uint64_t*)0x7fff001fef08 = v9054;

    // 0x1806d579d: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t912;
    *(uint8_t*)0x7fff001fef36 = t913;
    *(uint8_t*)0x7fff001fef35 = t914;
    *(uint8_t*)0x7fff001fef34 = t915;
    *(uint8_t*)0x7fff001fef33 = t916;
    *(uint8_t*)0x7fff001fef32 = t917;
    *(uint8_t*)0x7fff001fef31 = t918;
    *(uint64_t*)0x7fff001fef30 = v8932;

    // 0x1806d57aa: or esi, r11d
    *(bytes<0>*)<sym> = t919;

    // 0x1806d57b5: movzx eax, al
    *(bytes<0>*)<sym> = t920;
    *(bytes<0>*)<sym> = t921;

    // 0x1806d57b8: or eax, esi
    *(bytes<0>*)<sym> = t922;

    // 0x1806d57ba: and edx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x1806d57c9: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t924;
    *(uint8_t*)0x7fff001fef66 = t925;
    *(uint8_t*)0x7fff001fef65 = t926;
    *(uint8_t*)0x7fff001fef64 = t927;
    *(uint8_t*)0x7fff001fef63 = t928;
    *(uint8_t*)0x7fff001fef62 = t929;
    *(uint8_t*)0x7fff001fef61 = t930;
    *(uint64_t*)0x7fff001fef60 = v9129;

    // 0x1806d587f: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t931;
    *(uint8_t*)0x7fff001fefb6 = t932;
    *(uint8_t*)0x7fff001fefb5 = t933;
    *(uint8_t*)0x7fff001fefb4 = t934;
    *(uint8_t*)0x7fff001fefb3 = t935;
    *(uint8_t*)0x7fff001fefb2 = t936;
    *(uint8_t*)0x7fff001fefb1 = t937;
    *(uint64_t*)0x7fff001fefb0 = v9378;

    // 0x1806d58fe: mov qword ptr [rdi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9499;

    // 0x1803cd4a3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1803cd4a8;

    // 0x1803cd4b0: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x1803cd4b5;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t938;
    *(uint8_t*)0x7fff001feff6 = t939;
    *(uint8_t*)0x7fff001feff5 = t940;
    *(uint8_t*)0x7fff001feff4 = t941;
    *(uint8_t*)0x7fff001feff3 = t942;
    *(uint8_t*)0x7fff001feff2 = t943;
    *(uint8_t*)0x7fff001feff1 = t944;
    *(uint64_t*)0x7fff001feff0 = v9694;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t945;
    *(uint8_t*)0x7fff001fefee = t946;
    *(uint8_t*)0x7fff001fefed = t947;
    *(uint8_t*)0x7fff001fefec = t948;
    *(uint8_t*)0x7fff001fefeb = t949;
    *(uint8_t*)0x7fff001fefea = t950;
    *(uint8_t*)0x7fff001fefe9 = t951;
    *(uint64_t*)0x7fff001fefe8 = v9698;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t952;
    *(uint8_t*)0x7fff001fefe6 = t953;
    *(uint8_t*)0x7fff001fefe5 = t954;
    *(uint8_t*)0x7fff001fefe4 = t955;
    *(uint8_t*)0x7fff001fefe3 = t956;
    *(uint8_t*)0x7fff001fefe2 = t957;
    *(uint8_t*)0x7fff001fefe1 = t958;
    *(uint64_t*)0x7fff001fefe0 = v9714;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t959;
    *(uint8_t*)0x7fff001fefde = t960;
    *(uint8_t*)0x7fff001fefdd = t961;
    *(uint8_t*)0x7fff001fefdc = t962;
    *(uint8_t*)0x7fff001fefdb = t963;
    *(uint8_t*)0x7fff001fefda = t964;
    *(uint8_t*)0x7fff001fefd9 = t965;
    *(uint64_t*)0x7fff001fefd8 = v9672;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t966;
    *(uint8_t*)0x7fff001fefd6 = t967;
    *(uint8_t*)0x7fff001fefd5 = t968;
    *(uint8_t*)0x7fff001fefd4 = t969;
    *(uint8_t*)0x7fff001fefd3 = t970;
    *(uint8_t*)0x7fff001fefd2 = t971;
    *(uint8_t*)0x7fff001fefd1 = t972;
    *(uint64_t*)0x7fff001fefd0 = v9706;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xe509c0d618e5cf1e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t973;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t973;

    // 0xe509c0d618e5cf20: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t974;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t974;

    // 0xe509c0d618e5cf22: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t975;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t975;

    // 0xe509c0d618e5cf24: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t976;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t976;

    // 0xe509c0d618e5cf26: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t977;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t977;

    // 0xe509c0d618e5cf28: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t978;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t978;

    // 0xe509c0d618e5cf2a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t979;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t979;

    // 0xe509c0d618e5cf2c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t980;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t980;

    // 0xe509c0d618e5cf2e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t981;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t981;

    // 0xe509c0d618e5cf30: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t982;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t982;

    // 0xe509c0d618e5cf32: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t983;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t983;

    // 0xe509c0d618e5cf34: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t984;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t984;

    // 0xe509c0d618e5cf36: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t985;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t985;

    // 0xe509c0d618e5cf38: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t986;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t986;

    // 0xe509c0d618e5cf3a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t987;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t987;

    // 0xe509c0d618e5cf3c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t988;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t988;

    // 0xe509c0d618e5cf3e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t989;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t989;

    // 0xe509c0d618e5cf40: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t990;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t990;

    // 0xe509c0d618e5cf42: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t991;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t991;

    // 0xe509c0d618e5cf44: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t992;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t992;

    // 0xe509c0d618e5cf46: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t993;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t993;

    // 0xe509c0d618e5cf48: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t994;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t994;

    // 0xe509c0d618e5cf4a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t995;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t995;

    // 0xe509c0d618e5cf4c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t996;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t996;

    // 0xe509c0d618e5cf4e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t997;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t997;

    // 0xe509c0d618e5cf50: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t998;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t998;

    // 0xe509c0d618e5cf52: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t999;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t999;

    // 0xe509c0d618e5cf54: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1000;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1000;

    // 0xe509c0d618e5cf56: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1001;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1001;

    // 0xe509c0d618e5cf58: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1002;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1002;

    // 0xe509c0d618e5cf5a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1003;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1003;

    // 0xe509c0d618e5cf5c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1004;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1004;

    // 0xe509c0d618e5cf5e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1005;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1005;

    // 0xe509c0d618e5cf60: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1006;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1006;

    // 0xe509c0d618e5cf62: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1007;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1007;

    // 0xe509c0d618e5cf64: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1008;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1008;

    // 0xe509c0d618e5cf66: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1009;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1009;

    // 0xe509c0d618e5cf68: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1010;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1010;

    // 0xe509c0d618e5cf6a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1011;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1011;

    // 0xe509c0d618e5cf6c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1012;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1012;

    // 0xe509c0d618e5cf6e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1013;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1013;

    // 0xe509c0d618e5cf70: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1014;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1014;

    // 0xe509c0d618e5cf72: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1015;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t1015;
```
