# Devirtualized pseudocode — chain driver_1403acdcd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403acdcd` |
| seed | `0x809a217d0471fb95` |
| insns_emulated | `1443` |
| expected_insns | `1382` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140408dec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1245 |
| raw mem_writes | 1790 |
| stmts after lifting | 3035 |
| constant-only writes before fold | 1605 |
| constant-only writes after fold  | 1605 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1102 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = (v3915 ^ v3913)
    t2 = (v3919 * v3913)
    t3 = (v3930 >> 0x3c)
    t4 = (v3939 >> 0x20)
    t5 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
    t6 = (v3948 ^ v3926)
    t7 = (v3964 ^ v3962)
    t8 = (v3966 * v3962)
    t9 = (v3977 >> 0x3c)
   t10 = (v3986 >> 0x20)
   t11 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t12 = (v3955 * v3913)
   t13 = (v3995 ^ v3973)
   t14 = (v4006 * v3962)
   t15 = (v4002 ^ v4013)
   t16 = (v4026 ^ v4024)
   t17 = (v4028 * v4024)
   t18 = (v4039 >> 0x3c)
   t19 = (v4048 >> 0x20)
   t20 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
   t21 = (v4064 ^ v4017)
   t22 = (v4057 ^ v4035)
   t23 = (v4073 * v4024)
   t24 = (v4080 ^ v4013)
   t25 = (v4091 ^ v4084)
   t26 = (v4093 | v4066)
   t27 = concat(extract<63:8>(v4155), ((v4160 == 1) ? 0x1 : 0x0))
   t28 = (v4166 ^ v4164)
   t29 = (v4179 * v4164)
   t30 = (v4190 >> 0x3c)
   t31 = (v4199 >> 0x20)
   t32 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t33 = (v4208 ^ v4186)
   t34 = (v4297 * v4164)
   t35 = concat(extract<63:8>(v4155), 0x0)
   t36 = (v4304 ^ v4013)
   t37 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t38 = (v4360 ^ v4358)
   t39 = (v4362 * v4358)
   t40 = (v4373 >> 0x3c)
   t41 = (v4382 >> 0x20)
   t42 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t43 = (v4391 ^ v4369)
   t44 = (v4398 * v4358)
   t45 = (v4405 ^ v4013)
   t46 = (v4461 + v4453)
   t47 = (v4510 ^ v4508)
   t48 = (v4512 * v4508)
   t49 = (v4523 >> 0x3c)
   t50 = (v4532 >> 0x20)
   t51 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t52 = (v4541 ^ v4519)
   t53 = (v4557 ^ v4555)
   t54 = (v4559 * v4555)
   t55 = (v4570 >> 0x3c)
   t56 = (v4579 >> 0x20)
   t57 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t58 = (v4548 * v4508)
   t59 = (v4588 ^ v4566)
   t60 = (v4599 * v4555)
   t61 = (v4595 ^ v4606)
   t62 = (v4619 ^ v4617)
   t63 = (v4621 * v4617)
   t64 = (v4632 >> 0x3c)
   t65 = (v4641 >> 0x20)
   t66 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t67 = (v4657 ^ v4610)
   t68 = (v4650 ^ v4628)
   t69 = (v4666 * v4617)
   t70 = (v4673 ^ v4606)
   t71 = (v4684 ^ v4677)
   t72 = (v4686 | v4659)
   t73 = (v4702 ^ v4700)
   t74 = (v4704 * v4700)
   t75 = (v4715 >> 0x3c)
   t76 = (v4724 >> 0x20)
   t77 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
   t78 = (v4733 ^ v4711)
   t79 = (v4740 * v4700)
   t80 = (v4747 ^ v4606)
   t81 = (v4758 ^ v4751)
   t82 = (v4760 | v4693)
   t83 = concat(0x0, ((v4807 == 1) ? 0x1 : 0x0))
   t84 = (v4813 ^ v4811)
   t85 = (v4815 * v4811)
   t86 = (v4826 >> 0x3c)
   t87 = (v4835 >> 0x20)
   t88 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t89 = (v4844 ^ v4822)
   t90 = (v4875 * v4811)
   t91 = (v4882 ^ v4606)
   t92 = (v4927 + v4919)
   t93 = zext<?>(v5021)
   t94 = zext<?>(v5024)
   t95 = zext<?>(v5034)
   t96 = zext<?>(v5037)
   t97 = zext<?>(v5045)
   t98 = zext<?>(v5054)
   t99 = zext<?>(v5062)
  t100 = zext<?>(v5071)
  t101 = zext<?>(v5074)
  t102 = zext<?>(v5083)
  t103 = (v5104 - v5106)
  t104 = (v5132 + v5106)
  t105 = (v5152 >> 0x6)
  t106 = (v5106 - v5154)
  t107 = (v5169 + v5154)
  t108 = concat(0x0, (((~(v5201) & ~(v5205)) == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5226)
  t111 = zext<?>(v5229)
  t112 = (v5238 << 0x1f)
  t113 = (v5084 | v5240)
  t114 = zext<?>(v5254)
  t115 = zext<?>(v5262)
  t116 = concat(extract<63:8>(v5230), (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5298)
  t118 = zext<?>(v5301)
  t119 = concat(extract<63:8>(v5302), ((v5308 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, (((((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((((((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0)) - zext<?>(v5328)))
  t123 = (v5379 & v5247)
  t124 = concat(0x0, -(((((((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0)) - zext<?>(v5328))))
  t125 = zext<?>(v5397)
  t126 = (v5398 << 0x3e)
  t127 = (v5381 | v5400)
  t128 = (v5414 - v5407)
  t129 = (v5424 + v5407)
  t130 = -(v5154)
  t131 = (v5457 + v5154)
  t132 = -(v5407)
  t133 = (v5490 + v5407)
  t134 = (v5524 - v5517)
  t135 = (v5534 + v5526)
  t136 = (v5550 + v5544)
  t137 = (v5637 + v5629)
  t138 = (v4886 + v4226)
  t139 = (v5660 - v5579)
  t140 = (v5688 + v5680)
  t141 = zext<?>(v6027)
  t142 = zext<?>(v6088)
  t143 = zext<?>(v6179)
  t144 = zext<?>(v6240)
  t145 = zext<?>(v6271)
  t146 = zext<?>(v6302)
  t147 = zext<?>(v6483)
  t148 = zext<?>(v6574)
  t149 = zext<?>(v6635)
  t150 = zext<?>(v6726)
  t151 = (v7065 ^ v7063)
  t152 = (v7067 * v7063)
  t153 = (v7078 >> 0x3c)
  t154 = (v7087 >> 0x20)
  t155 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t156 = (v7096 ^ v7074)
  t157 = (v7122 * v7063)
  t158 = (v7135 ^ v7133)
  t159 = (v7137 * v7133)
  t160 = (v7148 >> 0x3c)
  t161 = (v7157 >> 0x20)
  t162 = (v7159 >> (zext<64>(extract<7:0>(v7150)) & 0x3f))
  t163 = (v7166 ^ v7144)
  t164 = (v7173 * v7133)
  t165 = (v7129 ^ v7180)
  t166 = (v7191 + v7184)
  t167 = (v7203 ^ v7201)
  t168 = (v7205 * v7201)
  t169 = (v7216 >> 0x3c)
  t170 = (v7225 >> 0x20)
  t171 = (v7227 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
  t172 = (v7234 ^ v7212)
  t173 = (v7241 * v7201)
  t174 = (v7248 ^ v7180)
  t175 = (v7261 ^ v7259)
  t176 = (v7263 * v7259)
  t177 = (v7274 >> 0x3c)
  t178 = (v7283 >> 0x20)
  t179 = (v7285 >> (zext<64>(extract<7:0>(v7276)) & 0x3f))
  t180 = (v7299 ^ v7252)
  t181 = (v7292 ^ v7270)
  t182 = (v7308 * v7259)
  t183 = (v7315 ^ v7180)
  t184 = (v7326 ^ v7319)
  t185 = (v7328 | v7301)
  t186 = concat(0x0, ((v7403 == 1) ? 0x1 : 0x0))
  t187 = (v7409 ^ v7407)
  t188 = (v7411 * v7407)
  t189 = (v7422 >> 0x3c)
  t190 = (v7431 >> 0x20)
  t191 = (v7433 >> (zext<64>(extract<7:0>(v7424)) & 0x3f))
  t192 = (v7440 ^ v7418)
  t193 = (v7447 * v7407)
  t194 = (v7454 ^ v7180)
  t195 = concat(0x0, ((v7473 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7479)
  t197 = (v7480 * v7193)
  t198 = (v7514 ^ v7512)
  t199 = (v7516 * v7512)
  t200 = (v7527 >> 0x3c)
  t201 = (v7536 >> 0x20)
  t202 = (v7538 >> (zext<64>(extract<7:0>(v7529)) & 0x3f))
  t203 = (v7545 ^ v7523)
  t204 = (v7561 ^ v7559)
  t205 = (v7563 * v7559)
  t206 = (v7574 >> 0x3c)
  t207 = (v7583 >> 0x20)
  t208 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t209 = (v7552 * v7512)
  t210 = (v7592 ^ v7570)
  t211 = (v7603 * v7559)
  t212 = (v7599 ^ v7610)
  t213 = (v7623 ^ v7621)
  t214 = (v7625 * v7621)
  t215 = (v7636 >> 0x3c)
  t216 = (v7645 >> 0x20)
  t217 = (v7647 >> (zext<64>(extract<7:0>(v7638)) & 0x3f))
  t218 = (v7661 ^ v7614)
  t219 = (v7654 ^ v7632)
  t220 = (v7670 * v7621)
  t221 = (v7677 ^ v7610)
  t222 = (v7688 ^ v7681)
  t223 = (v7717 - v7491)
  t224 = (v7732 + 0x7b8bf)
  t225 = (v7690 | v7663)
  t226 = concat(extract<63:8>(v7491), ((v7757 == 1) ? 0x1 : 0x0))
  t227 = (v7763 ^ v7761)
  t228 = (v7776 * v7761)
  t229 = (v7787 >> 0x3c)
  t230 = (v7796 >> 0x20)
  t231 = (v7798 >> (zext<64>(extract<7:0>(v7789)) & 0x3f))
  t232 = (v7805 ^ v7783)
  t233 = (v7812 * v7761)
  t234 = concat(0x0, (0x1 & ((v7757 == 1) ? 0x1 : 0x0)))
  t235 = (v7819 ^ v7610)
  t236 = concat(0x0, ((v7852 == 1) ? 0x1 : 0x0))
  t237 = (v7860 ^ v7858)
  t238 = (v7862 * v7858)
  t239 = (v7873 >> 0x3c)
  t240 = (v7882 >> 0x20)
  t241 = (v7884 >> (zext<64>(extract<7:0>(v7875)) & 0x3f))
  t242 = zext<?>(v7899)
  t243 = zext<?>(v7902)
  t244 = (v7891 ^ v7869)
  t245 = (v7921 * v7858)
  t246 = (v7928 ^ v7610)
  t247 = (v7719 + v7748)
  t248 = (v7932 - v7939)
  t249 = (v7949 + v7941)
  t250 = (v7951 * v7903)
  t251 = concat(extract<63:8>(v7719), 0x0)
  t252 = (v7990 ^ v7988)
  t253 = (v7994 * v7988)
  t254 = (v8005 >> 0x3c)
  t255 = (v8014 >> 0x20)
  t256 = (v8016 >> (zext<64>(extract<7:0>(v8007)) & 0x3f))
  t257 = (v8023 ^ v8001)
  t258 = (v8039 ^ v8037)
  t259 = (v8041 * v8037)
  t260 = (v8052 >> 0x3c)
  t261 = (v8061 >> 0x20)
  t262 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t263 = (v8030 * v7988)
  t264 = (v8070 ^ v8048)
  t265 = (v8081 * v8037)
  t266 = (v8077 ^ v8088)
  t267 = (v8101 ^ v8099)
  t268 = (v8103 * v8099)
  t269 = (v8114 >> 0x3c)
  t270 = (v8123 >> 0x20)
  t271 = (v8125 >> (zext<64>(extract<7:0>(v8116)) & 0x3f))
  t272 = (v8139 ^ v8092)
  t273 = (v8132 ^ v8110)
  t274 = (v8148 * v8099)
  t275 = (v8155 ^ v8088)
  t276 = (v8166 ^ v8159)
  t277 = (v7939 + v7959)
  t278 = (v8203 - v8184)
  t279 = (v8168 | v8141)
  t280 = concat(extract<63:8>(v8230), ((v8235 == 1) ? 0x1 : 0x0))
  t281 = (v8241 ^ v8239)
  t282 = (v8254 * v8239)
  t283 = (v8265 >> 0x3c)
  t284 = (v8274 >> 0x20)
  t285 = (v8276 >> (zext<64>(extract<7:0>(v8267)) & 0x3f))
  t286 = (v8283 ^ v8261)
  t287 = (v8372 * v8239)
  t288 = concat(extract<63:8>(v8230), 0x0)
  t289 = (v8379 ^ v8088)
  t290 = concat(0x0, ((v8405 == 1) ? 0x1 : 0x0))
  t291 = (v8435 ^ v8433)
  t292 = (v8437 * v8433)
  t293 = (v8448 >> 0x3c)
  t294 = (v8457 >> 0x20)
  t295 = (v8459 >> (zext<64>(extract<7:0>(v8450)) & 0x3f))
  t296 = (v8466 ^ v8444)
  t297 = (v8473 * v8433)
  t298 = (v8480 ^ v8088)
  t299 = (v7959 + v7748)
  t300 = (v8484 - v7491)
  t301 = (v8507 - v8491)
  t302 = (v8536 + v8528)
  t303 = (v8573 - v8565)
  t304 = (v8585 ^ v8583)
  t305 = (v8587 * v8583)
  t306 = (v8598 >> 0x3c)
  t307 = (v8607 >> 0x20)
  t308 = (v8609 >> (zext<64>(extract<7:0>(v8600)) & 0x3f))
  t309 = (v8616 ^ v8594)
  t310 = (v8632 ^ v8630)
  t311 = (v8634 * v8630)
  t312 = (v8645 >> 0x3c)
  t313 = (v8654 >> 0x20)
  t314 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t315 = (v8623 * v8583)
  t316 = (v8663 ^ v8641)
  t317 = (v8674 * v8630)
  t318 = (v8670 ^ v8681)
  t319 = (v8694 ^ v8692)
  t320 = (v8696 * v8692)
  t321 = (v8707 >> 0x3c)
  t322 = (v8716 >> 0x20)
  t323 = (v8718 >> (zext<64>(extract<7:0>(v8709)) & 0x3f))
  t324 = (v8732 ^ v8685)
  t325 = (v8725 ^ v8703)
  t326 = (v8741 * v8692)
  t327 = (v8748 ^ v8681)
  t328 = (v8759 ^ v8752)
  t329 = (v8761 | v8734)
  t330 = (v8777 ^ v8775)
  t331 = (v8779 * v8775)
  t332 = (v8790 >> 0x3c)
  t333 = (v8799 >> 0x20)
  t334 = (v8801 >> (zext<64>(extract<7:0>(v8792)) & 0x3f))
  t335 = (v8808 ^ v8786)
  t336 = (v8815 * v8775)
  t337 = (v8822 ^ v8681)
  t338 = (v8833 ^ v8826)
  t339 = (v8835 | v8768)
  t340 = concat(0x0, ((v8882 == 1) ? 0x1 : 0x0))
  t341 = (v8888 ^ v8886)
  t342 = (v8890 * v8886)
  t343 = (v8901 >> 0x3c)
  t344 = (v8910 >> 0x20)
  t345 = (v8912 >> (zext<64>(extract<7:0>(v8903)) & 0x3f))
  t346 = (v8919 ^ v8897)
  t347 = (v8950 * v8886)
  t348 = (v8957 ^ v8681)
  t349 = (v8968 - v8184)
  t350 = (v9002 + v8994)
  t351 = (v9012 + v9014)
  t352 = (v8491 + v9016)
  t353 = (v9051 + v9076)
  t354 = zext<?>(v9096)
  t355 = zext<?>(v9099)
  t356 = zext<?>(v9109)
  t357 = zext<?>(v9112)
  t358 = zext<?>(v9120)
  t359 = zext<?>(v9129)
  t360 = zext<?>(v9137)
  t361 = zext<?>(v9146)
  t362 = zext<?>(v9149)
  t363 = zext<?>(v9158)
  t364 = (v9179 - v9181)
  t365 = (v9207 + v9181)
  t366 = (v9227 >> 0x24)
  t367 = (v9181 - v9229)
  t368 = (v9244 + v9229)
  t369 = concat(0x0, (((~(v9276) & ~(v9280)) == 1) ? 0x1 : 0x0))
  t370 = concat(0x0, (((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v9301)
  t372 = zext<?>(v9304)
  t373 = (v9313 << 0x1f)
  t374 = (v9159 | v9315)
  t375 = zext<?>(v9329)
  t376 = zext<?>(v9337)
  t377 = concat(extract<63:8>(v9305), (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v9373)
  t379 = zext<?>(v9376)
  t380 = concat(extract<63:8>(v9377), ((v9383 == 1) ? 0x1 : 0x0))
  t381 = concat(0x0, ((((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0) & ((v9383 == 1) ? 0x1 : 0x0)))
  t382 = concat(0x0, (((((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0) & ((v9383 == 1) ? 0x1 : 0x0)) | (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0)))
  t383 = concat(0x0, ((((((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0) & ((v9383 == 1) ? 0x1 : 0x0)) | (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0)) - zext<?>(v9403)))
  t384 = (v9454 & v9322)
  t385 = concat(0x0, -(((((((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0) & ((v9383 == 1) ? 0x1 : 0x0)) | (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0)) - zext<?>(v9403))))
  t386 = zext<?>(v9472)
  t387 = (v9473 << 0x3e)
  t388 = (v9456 | v9475)
  t389 = (v9489 - v9482)
  t390 = (v9499 + v9482)
  t391 = (v9522 - v9229)
  t392 = (v9532 + v9229)
  t393 = (v9555 - v9482)
  t394 = (v9565 + v9482)
  t395 = (v9599 - v9592)
  t396 = (v9609 + v9601)
  t397 = (v9625 + v9619)
  t398 = (v9688 - v7491)
  t399 = (v9712 + v9704)
  t400 = (v8961 + v8301)
  t401 = (v9735 - v9654)
  t402 = (v9763 + v9755)
  t403 = (v9818 + v9816)
  t404 = (v9838 + v9836)
  t405 = (v9867 | v7699)
  t406 = (v9876 * v9869)
  t407 = (v9869 * v9882)
  t408 = (v9888 + v9884)
  t409 = (v9910 + v9902)
  t410 = (v9924 + v9932)
  t411 = (v9934 + 0x5ebb5)
  t412 = (v9878 + v9816)
  t413 = (v9986 + v9978)
  t414 = (v9988 + v9086)
  t415 = extract<63:56>(v2048)
  t416 = extract<55:48>(v2048)
  t417 = extract<47:40>(v2048)
  t418 = extract<39:32>(v2048)
  t419 = extract<31:24>(v2048)
  t420 = extract<23:16>(v2048)
  t421 = extract<15:8>(v2048)
  t422 = extract<63:56>(v2050)
  t423 = extract<55:48>(v2050)
  t424 = extract<47:40>(v2050)
  t425 = extract<39:32>(v2050)
  t426 = extract<31:24>(v2050)
  t427 = extract<23:16>(v2050)
  t428 = extract<15:8>(v2050)
  t429 = extract<63:56>(v2054)
  t430 = extract<55:48>(v2054)
  t431 = extract<47:40>(v2054)
  t432 = extract<39:32>(v2054)
  t433 = extract<31:24>(v2054)
  t434 = extract<23:16>(v2054)
  t435 = extract<15:8>(v2054)
  t436 = extract<63:56>(v2058)
  t437 = extract<55:48>(v2058)
  t438 = extract<47:40>(v2058)
  t439 = extract<39:32>(v2058)
  t440 = extract<31:24>(v2058)
  t441 = extract<23:16>(v2058)
  t442 = extract<15:8>(v2058)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2051)
  t451 = extract<55:48>(v2051)
  t452 = extract<47:40>(v2051)
  t453 = extract<39:32>(v2051)
  t454 = extract<31:24>(v2051)
  t455 = extract<23:16>(v2051)
  t456 = extract<15:8>(v2051)
  t457 = extract<63:56>(v2053)
  t458 = extract<55:48>(v2053)
  t459 = extract<47:40>(v2053)
  t460 = extract<39:32>(v2053)
  t461 = extract<31:24>(v2053)
  t462 = extract<23:16>(v2053)
  t463 = extract<15:8>(v2053)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2057)
  t472 = extract<55:48>(v2057)
  t473 = extract<47:40>(v2057)
  t474 = extract<39:32>(v2057)
  t475 = extract<31:24>(v2057)
  t476 = extract<23:16>(v2057)
  t477 = extract<15:8>(v2057)
  t478 = extract<63:56>(v2403)
  t479 = extract<55:48>(v2403)
  t480 = extract<47:40>(v2403)
  t481 = extract<39:32>(v2403)
  t482 = extract<31:24>(v2403)
  t483 = extract<23:16>(v2403)
  t484 = extract<15:8>(v2403)
  t485 = extract<63:56>(v2059)
  t486 = extract<55:48>(v2059)
  t487 = extract<47:40>(v2059)
  t488 = extract<39:32>(v2059)
  t489 = extract<31:24>(v2059)
  t490 = extract<23:16>(v2059)
  t491 = extract<15:8>(v2059)
  t492 = extract<63:56>(v2049)
  t493 = extract<55:48>(v2049)
  t494 = extract<47:40>(v2049)
  t495 = extract<39:32>(v2049)
  t496 = extract<31:24>(v2049)
  t497 = extract<23:16>(v2049)
  t498 = extract<15:8>(v2049)
  t499 = extract<63:56>(v3917)
  t500 = extract<55:48>(v3917)
  t501 = extract<47:40>(v3917)
  t502 = extract<39:32>(v3917)
  t503 = extract<31:24>(v3917)
  t504 = extract<23:16>(v3917)
  t505 = extract<15:8>(v3917)
  t506 = extract<63:56>(v4241)
  t507 = extract<55:48>(v4241)
  t508 = extract<47:40>(v4241)
  t509 = extract<39:32>(v4241)
  t510 = extract<31:24>(v4241)
  t511 = extract<23:16>(v4241)
  t512 = extract<15:8>(v4241)
  t513 = extract<63:56>(v4267)
  t514 = extract<55:48>(v4267)
  t515 = extract<47:40>(v4267)
  t516 = extract<39:32>(v4267)
  t517 = extract<31:24>(v4267)
  t518 = extract<23:16>(v4267)
  t519 = extract<15:8>(v4267)
  t520 = (v4315 - v4322)
  t521 = extract<63:56>(v4855)
  t522 = extract<55:48>(v4855)
  t523 = extract<47:40>(v4855)
  t524 = extract<39:32>(v4855)
  t525 = extract<31:24>(v4855)
  t526 = extract<23:16>(v4855)
  t527 = extract<15:8>(v4855)
  t528 = extract<31:0>(v4239)
  t529 = (v5021 & 0x7fffffff)
  t530 = (v5034 | 0x3ffff)
  t531 = (0x3ffff + extract<31:0>(v4239))
  t532 = (v5045 & 0x7fffffff)
  t533 = -(v5037)
  t534 = extract<31:0>((v4239 + v5063))
  t535 = (v5071 + 0x3ffff)
  t536 = (v5074 & 0x7fffffff)
  t537 = extract<63:56>(v5173)
  t538 = extract<55:48>(v5173)
  t539 = extract<47:40>(v5173)
  t540 = extract<39:32>(v5173)
  t541 = extract<31:24>(v5173)
  t542 = extract<23:16>(v5173)
  t543 = extract<15:8>(v5173)
  t544 = (v5024 - v5054)
  t545 = (v5083 - v5054)
  t546 = extract<31:0>(v5207)
  t547 = (v5226 - extract<31:0>(v5224))
  t548 = (extract<31:0>(v4239) >> 0x1f)
  t549 = (extract<31:0>(v5207) + v5254)
  t550 = (v5229 - v5262)
  t551 = extract<31:0>(v5224)
  t552 = (v5298 + v5254)
  t553 = (v5262 - v5254)
  t554 = extract<63:56>(v5136)
  t555 = extract<55:48>(v5136)
  t556 = extract<47:40>(v5136)
  t557 = extract<39:32>(v5136)
  t558 = extract<31:24>(v5136)
  t559 = extract<23:16>(v5136)
  t560 = extract<15:8>(v5136)
  t561 = extract<63:56>(v5358)
  t562 = extract<55:48>(v5358)
  t563 = extract<47:40>(v5358)
  t564 = extract<39:32>(v5358)
  t565 = extract<31:24>(v5358)
  t566 = extract<23:16>(v5358)
  t567 = extract<15:8>(v5358)
  t568 = -(((((((~(v5218) & ~(v5222)) == 1) ? 0x1 : 0x0) & ((v5308 == 1) ? 0x1 : 0x0)) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0)) - zext<?>(v5328)))
  t569 = zext<?>(v5396)
  t570 = extract<63:56>(v5428)
  t571 = extract<55:48>(v5428)
  t572 = extract<47:40>(v5428)
  t573 = extract<39:32>(v5428)
  t574 = extract<31:24>(v5428)
  t575 = extract<23:16>(v5428)
  t576 = extract<15:8>(v5428)
  t577 = extract<63:56>(v5461)
  t578 = extract<55:48>(v5461)
  t579 = extract<47:40>(v5461)
  t580 = extract<39:32>(v5461)
  t581 = extract<31:24>(v5461)
  t582 = extract<23:16>(v5461)
  t583 = extract<15:8>(v5461)
  t584 = extract<63:56>(v5494)
  t585 = extract<55:48>(v5494)
  t586 = extract<47:40>(v5494)
  t587 = extract<39:32>(v5494)
  t588 = extract<31:24>(v5494)
  t589 = extract<23:16>(v5494)
  t590 = extract<15:8>(v5494)
  t591 = extract<63:56>(v5558)
  t592 = extract<55:48>(v5558)
  t593 = extract<47:40>(v5558)
  t594 = extract<39:32>(v5558)
  t595 = extract<31:24>(v5558)
  t596 = extract<23:16>(v5558)
  t597 = extract<15:8>(v5558)
  t598 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5567, v5568, v5569, v5570, v5571, v5572, v5573, v5574)
  t599 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t600 = concat(v5503, v5504, v5505, v5506, v5507, v5508, v5509, v5510, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t601 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t602 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5470, v5471, v5472, v5473, v5474, v5475, v5476, v5477)
  t603 = concat(v5437, v5438, v5439, v5440, v5441, v5442, v5443, v5444, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t604 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t605 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t606 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5361, v5362, v5363, v5364, v5365, v5366, v5367, v5368)
  t607 = concat(v5348, v5349, v5350, v5351, v5352, v5353, v5354, v5355, v5337, v5338, v5339, v5340, v5341, v5342, v5343, v5344)
  t608 = extract<63:56>(v5937)
  t609 = extract<55:48>(v5937)
  t610 = extract<47:40>(v5937)
  t611 = extract<39:32>(v5937)
  t612 = extract<31:24>(v5937)
  t613 = extract<23:16>(v5937)
  t614 = extract<15:8>(v5937)
  t615 = (v7458 - v7465)
  t616 = (extract<31:0>(v7477) & extract<31:0>(v7405))
  t617 = extract<63:56>(v7491)
  t618 = extract<55:48>(v7491)
  t619 = extract<47:40>(v7491)
  t620 = extract<39:32>(v7491)
  t621 = extract<31:24>(v7491)
  t622 = extract<23:16>(v7491)
  t623 = extract<15:8>(v7491)
  t624 = extract<63:56>(v6878)
  t625 = extract<55:48>(v6878)
  t626 = extract<47:40>(v6878)
  t627 = extract<39:32>(v6878)
  t628 = extract<31:24>(v6878)
  t629 = extract<23:16>(v6878)
  t630 = extract<15:8>(v6878)
  t631 = (v7830 - v7837)
  t632 = (0x1 & ((v7757 == 1) ? 0x1 : 0x0))
  t633 = zext<?>(v7898)
  t634 = (extract<31:0>(v7856) & v7899)
  t635 = extract<63:56>(v7903)
  t636 = extract<55:48>(v7903)
  t637 = extract<47:40>(v7903)
  t638 = extract<39:32>(v7903)
  t639 = extract<31:24>(v7902)
  t640 = extract<23:16>(v7902)
  t641 = extract<15:8>(v7902)
  t642 = extract<63:56>(v8184)
  t643 = extract<55:48>(v8184)
  t644 = extract<47:40>(v8184)
  t645 = extract<39:32>(v8184)
  t646 = extract<31:24>(v8184)
  t647 = extract<23:16>(v8184)
  t648 = extract<15:8>(v8184)
  t649 = extract<63:56>(v7992)
  t650 = extract<55:48>(v7992)
  t651 = extract<47:40>(v7992)
  t652 = extract<39:32>(v7992)
  t653 = extract<31:24>(v7992)
  t654 = extract<23:16>(v7992)
  t655 = extract<15:8>(v7992)
  t656 = extract<63:56>(v8316)
  t657 = extract<55:48>(v8316)
  t658 = extract<47:40>(v8316)
  t659 = extract<39:32>(v8316)
  t660 = extract<31:24>(v8316)
  t661 = extract<23:16>(v8316)
  t662 = extract<15:8>(v8316)
  t663 = extract<63:56>(v8329)
  t664 = extract<55:48>(v8329)
  t665 = extract<47:40>(v8329)
  t666 = extract<39:32>(v8329)
  t667 = extract<31:24>(v8329)
  t668 = extract<23:16>(v8329)
  t669 = extract<15:8>(v8329)
  t670 = extract<63:56>(v8342)
  t671 = extract<55:48>(v8342)
  t672 = extract<47:40>(v8342)
  t673 = extract<39:32>(v8342)
  t674 = extract<31:24>(v8342)
  t675 = extract<23:16>(v8342)
  t676 = extract<15:8>(v8342)
  t677 = (v8390 - v8397)
  t678 = extract<63:56>(v8930)
  t679 = extract<55:48>(v8930)
  t680 = extract<47:40>(v8930)
  t681 = extract<39:32>(v8930)
  t682 = extract<31:24>(v8930)
  t683 = extract<23:16>(v8930)
  t684 = extract<15:8>(v8930)
  t685 = extract<63:56>(v9016)
  t686 = extract<55:48>(v9016)
  t687 = extract<47:40>(v9016)
  t688 = extract<39:32>(v9016)
  t689 = extract<31:24>(v9016)
  t690 = extract<23:16>(v9016)
  t691 = extract<15:8>(v9016)
  t692 = extract<31:0>(v8314)
  t693 = (v9096 & 0x7fffffff)
  t694 = (v9109 | 0x3ffff)
  t695 = (0x3ffff + extract<31:0>(v8314))
  t696 = (v9120 & 0x7fffffff)
  t697 = -(v9112)
  t698 = extract<31:0>((v8314 + v9138))
  t699 = (v9146 + 0x3ffff)
  t700 = (v9149 & 0x7fffffff)
  t701 = extract<63:56>(v9248)
  t702 = extract<55:48>(v9248)
  t703 = extract<47:40>(v9248)
  t704 = extract<39:32>(v9248)
  t705 = extract<31:24>(v9248)
  t706 = extract<23:16>(v9248)
  t707 = extract<15:8>(v9248)
  t708 = (v9099 - v9129)
  t709 = (v9158 - v9129)
  t710 = extract<31:0>(v9282)
  t711 = (v9301 - extract<31:0>(v9299))
  t712 = (extract<31:0>(v8314) >> 0x1f)
  t713 = (extract<31:0>(v9282) + v9329)
  t714 = (v9304 - v9337)
  t715 = extract<31:0>(v9299)
  t716 = (v9373 + v9329)
  t717 = (v9337 - v9329)
  t718 = extract<63:56>(v9086)
  t719 = extract<55:48>(v9086)
  t720 = extract<47:40>(v9086)
  t721 = extract<39:32>(v9086)
  t722 = extract<31:24>(v9086)
  t723 = extract<23:16>(v9086)
  t724 = extract<15:8>(v9086)
  t725 = extract<63:56>(v9211)
  t726 = extract<55:48>(v9211)
  t727 = extract<47:40>(v9211)
  t728 = extract<39:32>(v9211)
  t729 = extract<31:24>(v9211)
  t730 = extract<23:16>(v9211)
  t731 = extract<15:8>(v9211)
  t732 = extract<63:56>(v9433)
  t733 = extract<55:48>(v9433)
  t734 = extract<47:40>(v9433)
  t735 = extract<39:32>(v9433)
  t736 = extract<31:24>(v9433)
  t737 = extract<23:16>(v9433)
  t738 = extract<15:8>(v9433)
  t739 = -(((((((~(v9293) & ~(v9297)) == 1) ? 0x1 : 0x0) & ((v9383 == 1) ? 0x1 : 0x0)) | (((~(v9348) & ~(v9352)) == 1) ? 0x1 : 0x0)) - zext<?>(v9403)))
  t740 = zext<?>(v9471)
  t741 = extract<63:56>(v9503)
  t742 = extract<55:48>(v9503)
  t743 = extract<47:40>(v9503)
  t744 = extract<39:32>(v9503)
  t745 = extract<31:24>(v9503)
  t746 = extract<23:16>(v9503)
  t747 = extract<15:8>(v9503)
  t748 = extract<63:56>(v9536)
  t749 = extract<55:48>(v9536)
  t750 = extract<47:40>(v9536)
  t751 = extract<39:32>(v9536)
  t752 = extract<31:24>(v9536)
  t753 = extract<23:16>(v9536)
  t754 = extract<15:8>(v9536)
  t755 = extract<63:56>(v9569)
  t756 = extract<55:48>(v9569)
  t757 = extract<47:40>(v9569)
  t758 = extract<39:32>(v9569)
  t759 = extract<31:24>(v9569)
  t760 = extract<23:16>(v9569)
  t761 = extract<15:8>(v9569)
  t762 = extract<63:56>(v9633)
  t763 = extract<55:48>(v9633)
  t764 = extract<47:40>(v9633)
  t765 = extract<39:32>(v9633)
  t766 = extract<31:24>(v9633)
  t767 = extract<23:16>(v9633)
  t768 = extract<15:8>(v9633)
  t769 = extract<63:56>(v9848)
  t770 = extract<55:48>(v9848)
  t771 = extract<47:40>(v9848)
  t772 = extract<39:32>(v9848)
  t773 = extract<31:24>(v9848)
  t774 = extract<23:16>(v9848)
  t775 = extract<15:8>(v9848)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14281c828: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14111d8f8: mov rbp, rsp
    rbp = v2770;

    // 0x14111d902: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14111d90a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14111d919: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14111d921: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14111d972: mov r8, rdi
    r8 = v2873;

    // 0x14111d9b0: mov r15, rdi
    r15 = v2932;

    // 0x14111d9d0: mov rbx, rax
    rbx = v2961;

    // 0x14111d9ed: mov r9, rcx
    r9 = v2982;

    // 0x14111d9fa: mov rdi, r11
    rdi = v2807;

    // 0x14111d9fd: xor rdi, rdx
    rdi = v2992;

    // 0x14111da04: mov rcx, rdi
    rcx = v3003;

    // 0x14111da0b: mov rsi, rdi
    rsi = v3003;

    // 0x14111da30: mov rdi, r11
    rdi = v2807;

    // 0x14111da33: xor rdi, rax
    rdi = v3062;

    // 0x14111da3a: mov rcx, rdi
    rcx = v3073;

    // 0x14111da41: mov rdx, rdi
    rdx = v3073;

    // 0x14111da48: shr rdx, cl
    rdx = v3088;

    // 0x14111da6c: mov r9, r11
    r9 = v2807;

    // 0x14111da6f: xor r9, rdi
    r9 = v3130;

    // 0x14111da76: mov rcx, r9
    rcx = v3141;

    // 0x14111da7d: mov rsi, r9
    rsi = v3141;

    // 0x14111da9b: mov r9, r11
    r9 = v2807;

    // 0x14111da9e: xor r9, rdi
    r9 = v3188;

    // 0x14111daa5: mov rcx, r9
    rcx = v3199;

    // 0x14111daac: mov r10, r9
    r10 = v3199;

    // 0x14111db0f: mov r9, r11
    r9 = v2807;

    // 0x14111db12: xor r9, rdi
    r9 = v3336;

    // 0x14111db19: mov rcx, r9
    rcx = v3347;

    // 0x14111db20: mov r10, r9
    r10 = v3347;

    // 0x14111db4f: mov rbx, rcx
    rbx = v3415;

    // 0x14111db6e: mov rsi, r11
    rsi = v2807;

    // 0x14111db71: xor rsi, rdi
    rsi = v3440;

    // 0x14111db78: mov rcx, rsi
    rcx = v3451;

    // 0x14111db7f: mov rax, rsi
    rax = v3451;

    // 0x14111db96: mov r10, r11
    r10 = v2807;

    // 0x14111db99: xor r10, r9
    r10 = v3487;

    // 0x14111dba0: mov rcx, r10
    rcx = v3498;

    // 0x14111dba7: mov rsi, r10
    rsi = v3498;

    // 0x14111dbc9: mov r9, r11
    r9 = v2807;

    // 0x14111dbcc: xor r9, rdi
    r9 = v3549;

    // 0x14111dbd3: mov rcx, r9
    rcx = v3560;

    // 0x14111dbda: mov r10, r9
    r10 = v3560;

    // 0x14111dc1f: mov r8, rbx
    r8 = v3419;

    // 0x14111dc26: sub rax, rbx
    rax = v3645;

    // 0x14111dc43: mov r9, r11
    r9 = v2807;

    // 0x14111dc4d: xor r9, rdi
    r9 = v3689;

    // 0x14111dc54: mov rcx, r9
    rcx = v3711;

    // 0x14111dc5b: mov r10, r9
    r10 = v3711;

    // 0x14111dc84: mov rbx, rdi
    rbx = v3782;

    // 0x14111dc91: mov r9, r11
    r9 = v2807;

    // 0x14111dc94: xor r9, rdi
    r9 = v3786;

    // 0x14111dc9b: mov rcx, r9
    rcx = v3797;

    // 0x14111dca2: mov r10, r9
    r10 = v3797;

    // 0x14111dcc6: sub r10, rdx
    r10 = v3857;

    // 0x14111dcef: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14111dcfe: mov rsi, rcx
    rsi = v3911;

    // 0x14111dd01: mov rbx, rcx
    rbx = v3911;

    // 0x14111dd04: xor rsi, r9
    rsi = t1;

    // 0x14111dd07: imul rsi, r9
    rsi = t2;

    // 0x14111dd0b: mov rcx, rsi
    rcx = v3926;

    // 0x14111dd0e: shr rcx, 0x3c
    rcx = t3;

    // 0x14111dd12: mov rdi, rsi
    rdi = v3926;

    // 0x14111dd15: shr rdi, 0x20
    rdi = t4;

    // 0x14111dd19: shr rdi, cl
    rdi = t5;

    // 0x14111dd1c: xor rdi, rsi
    rdi = t6;

    // 0x14111dd29: mov r11, rbx
    r11 = v3917;

    // 0x14111dd2c: xor r11, r10
    r11 = t7;

    // 0x14111dd2f: imul r11, r10
    r11 = t8;

    // 0x14111dd33: mov rcx, r11
    rcx = v3973;

    // 0x14111dd36: shr rcx, 0x3c
    rcx = t9;

    // 0x14111dd3a: mov rsi, r11
    rsi = v3973;

    // 0x14111dd3d: shr rsi, 0x20
    rsi = t10;

    // 0x14111dd41: shr rsi, cl
    rsi = t11;

    // 0x14111dd44: imul rdi, r9
    rdi = t12;

    // 0x14111dd48: xor rsi, r11
    rsi = t13;

    // 0x14111dd4b: imul rsi, r10
    rsi = t14;

    // 0x14111dd4f: xor rdi, rsi
    rdi = t15;

    // 0x14111dd5c: mov r10, rbx
    r10 = v3917;

    // 0x14111dd5f: xor r10, r9
    r10 = t16;

    // 0x14111dd62: imul r10, r9
    r10 = t17;

    // 0x14111dd66: mov rcx, r10
    rcx = v4035;

    // 0x14111dd69: shr rcx, 0x3c
    rcx = t18;

    // 0x14111dd6d: mov r11, r10
    r11 = v4035;

    // 0x14111dd70: shr r11, 0x20
    r11 = t19;

    // 0x14111dd74: shr r11, cl
    r11 = t20;

    // 0x14111dd81: xor rcx, rdi
    rcx = t21;

    // 0x14111dd84: xor r11, r10
    r11 = t22;

    // 0x14111dd87: imul r11, r9
    r11 = t23;

    // 0x14111dd8b: xor r11, rsi
    r11 = t24;

    // 0x14111dd98: xor rdi, r11
    rdi = t25;

    // 0x14111dda1: add rdx, r15
    rdx = v3884;

    // 0x14111ddb2: sub r13, rdx
    r13 = v4128;

    // 0x14111ddc4: or rdi, rcx
    rdi = t26;

    // 0x14111ddc7: sete dil
    rdi = t27;

    // 0x14111ddd5: mov r10, rbx
    r10 = v3917;

    // 0x14111dddc: xor r10, r9
    r10 = t28;

    // 0x14111dddf: imul r10, r9
    r10 = t29;

    // 0x14111dde3: mov rcx, r10
    rcx = v4186;

    // 0x14111dde6: shr rcx, 0x3c
    rcx = t30;

    // 0x14111ddea: mov r14, r10
    r14 = v4186;

    // 0x14111dded: shr r14, 0x20
    r14 = t31;

    // 0x14111ddf1: shr r14, cl
    r14 = t32;

    // 0x14111ddf8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14111de00: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x14111de05: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14111de1d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14111de2d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2894;

    // 0x14111de31: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3275;

    // 0x14111de39: xor r14, r10
    r14 = t33;

    // 0x14111de3c: imul r14, r9
    r14 = t34;

    // 0x14111de40: and dil, r8b
    rdi = t35;

    // 0x14111de43: xor r14, rsi
    r14 = t36;

    // 0x14111de58: sete dl
    rdx = t37;

    // 0x14111de61: mov r8, rdx
    r8 = v4338;

    // 0x14111de72: mov rdi, rbx
    rdi = v3917;

    // 0x14111de75: xor rdi, rdx
    rdi = t38;

    // 0x14111de78: imul rdi, rdx
    rdi = t39;

    // 0x14111de7c: mov rcx, rdi
    rcx = v4369;

    // 0x14111de7f: shr rcx, 0x3c
    rcx = t40;

    // 0x14111de83: mov r14, rdi
    r14 = v4369;

    // 0x14111de86: shr r14, 0x20
    r14 = t41;

    // 0x14111de8a: shr r14, cl
    r14 = t42;

    // 0x14111de8d: xor r14, rdi
    r14 = t43;

    // 0x14111de90: imul r14, rdx
    r14 = t44;

    // 0x14111de94: xor r14, rsi
    r14 = t45;

    // 0x14111de97: add r15, rax
    r15 = v3676;

    // 0x14111de9a: sub r14, qword ptr [rbp - 0x30]
    r14 = v4409;

    // 0x14111de9e: mov rax, r14
    rax = v4424;

    // 0x14111dea1: sub rax, r15
    rax = v4432;

    // 0x14111dea8: sub rax, r13
    rax = v4434;

    // 0x14111deb5: add rbx, rax
    rbx = t46;

    // 0x14111dec4: mov rax, qword ptr [rbp - 0x10]
    rax = v4109;

    // 0x14111dec8: add rax, rcx
    rax = v4475;

    // 0x14111ded5: sub r8, rax
    r8 = v4498;

    // 0x14111dee2: mov rax, r11
    rax = v4239;

    // 0x14111dee5: xor rax, rdi
    rax = t47;

    // 0x14111dee8: imul rax, rdi
    rax = t48;

    // 0x14111deec: mov rcx, rax
    rcx = v4519;

    // 0x14111deef: shr rcx, 0x3c
    rcx = t49;

    // 0x14111def3: mov rdx, rax
    rdx = v4519;

    // 0x14111def6: shr rdx, 0x20
    rdx = t50;

    // 0x14111defa: shr rdx, cl
    rdx = t51;

    // 0x14111defd: xor rdx, rax
    rdx = t52;

    // 0x14111df0a: mov r10, r11
    r10 = v4239;

    // 0x14111df0d: xor r10, r9
    r10 = t53;

    // 0x14111df10: imul r10, r9
    r10 = t54;

    // 0x14111df14: mov rcx, r10
    rcx = v4566;

    // 0x14111df17: shr rcx, 0x3c
    rcx = t55;

    // 0x14111df1b: mov rax, r10
    rax = v4566;

    // 0x14111df1e: shr rax, 0x20
    rax = t56;

    // 0x14111df22: shr rax, cl
    rax = t57;

    // 0x14111df25: imul rdx, rdi
    rdx = t58;

    // 0x14111df29: xor rax, r10
    rax = t59;

    // 0x14111df2c: imul rax, r9
    rax = t60;

    // 0x14111df30: xor rdx, rax
    rdx = t61;

    // 0x14111df3d: mov r9, r11
    r9 = v4239;

    // 0x14111df40: xor r9, rdi
    r9 = t62;

    // 0x14111df43: imul r9, rdi
    r9 = t63;

    // 0x14111df47: mov rcx, r9
    rcx = v4628;

    // 0x14111df4a: shr rcx, 0x3c
    rcx = t64;

    // 0x14111df4e: mov r10, r9
    r10 = v4628;

    // 0x14111df51: shr r10, 0x20
    r10 = t65;

    // 0x14111df55: shr r10, cl
    r10 = t66;

    // 0x14111df62: xor rcx, rdx
    rcx = t67;

    // 0x14111df65: xor r10, r9
    r10 = t68;

    // 0x14111df68: imul r10, rdi
    r10 = t69;

    // 0x14111df6c: xor r10, rax
    r10 = t70;

    // 0x14111df79: xor rdx, r10
    rdx = t71;

    // 0x14111df7c: or rdx, rcx
    rdx = t72;

    // 0x14111df89: mov r9, r11
    r9 = v4239;

    // 0x14111df8c: xor r9, rdi
    r9 = t73;

    // 0x14111df8f: imul r9, rdi
    r9 = t74;

    // 0x14111df93: mov rcx, r9
    rcx = v4711;

    // 0x14111df96: shr rcx, 0x3c
    rcx = t75;

    // 0x14111df9a: mov r10, r9
    r10 = v4711;

    // 0x14111df9d: shr r10, 0x20
    r10 = t76;

    // 0x14111dfa1: shr r10, cl
    r10 = t77;

    // 0x14111dfa4: xor r10, r9
    r10 = t78;

    // 0x14111dfa7: imul r10, rdi
    r10 = t79;

    // 0x14111dfab: xor r10, rax
    r10 = t80;

    // 0x14111dfb8: xor rcx, r10
    rcx = t81;

    // 0x14111dfbb: mov r10, qword ptr [rbp - 0x90]
    r10 = v2842;

    // 0x14111dfd7: or rcx, rdx
    rcx = t82;

    // 0x14111dfda: sete sil
    rsi = t83;

    // 0x14111dfe8: mov r9, r11
    r9 = v4239;

    // 0x14111dfeb: xor r9, rdx
    r9 = t84;

    // 0x14111dfee: imul r9, rdx
    r9 = t85;

    // 0x14111dff2: mov rcx, r9
    rcx = v4822;

    // 0x14111dff5: shr rcx, 0x3c
    rcx = t86;

    // 0x14111dff9: mov rdi, r9
    rdi = v4822;

    // 0x14111dffc: shr rdi, 0x20
    rdi = t87;

    // 0x14111e000: shr rdi, cl
    rdi = t88;

    // 0x14111e007: mov r12, qword ptr [rbp - 0x28]
    r12 = v3290;

    // 0x14111e00b: mov r13, qword ptr [rbp - 0x50]
    r13 = v4241;

    // 0x14111e016: xor rdi, r9
    rdi = t89;

    // 0x14111e019: imul rdi, rdx
    rdi = t90;

    // 0x14111e01d: xor rdi, rax
    rdi = t91;

    // 0x14111e020: mov rax, rdi
    rax = v4886;

    // 0x14111e023: sub rax, qword ptr [rbp - 0x10]
    rax = v4893;

    // 0x14111e027: sub rax, qword ptr [rbp - 0x60]
    rax = v4895;

    // 0x14111e02b: sub rax, rbx
    rax = v4903;

    // 0x14111e02e: sub rax, r8
    rax = v4911;

    // 0x14111e03b: add rcx, rax
    rcx = t92;

    // 0x14111e03e: mov rax, qword ptr [rbp - 0x58]
    rax = v4226;

    // 0x14111e042: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3419;

    // 0x14111e046: add rax, rdx
    rax = v4937;

    // 0x14111e04d: add r15, rax
    r15 = v4941;

    // 0x14111e050: add r15, qword ptr [rbp - 0x68]
    r15 = v4960;

    // 0x14111e054: add r15, r8
    r15 = v4968;

    // 0x14111e05b: mov r13, rsi
    r13 = v4868;

    // 0x14111e06f: add r15, rcx
    r15 = v5003;

    // 0x14111e077: mov r9d, r11d
    r9 = t93;

    // 0x14111e07a: and r9d, eax
    r9 = t94;

    // 0x14111e082: mov ecx, r11d
    rcx = t95;

    // 0x14111e085: or ecx, edx
    rcx = t96;

    // 0x14111e087: add edx, r11d
    rdx = t97;

    // 0x14111e08a: and edx, eax
    rdx = t98;

    // 0x14111e08c: neg ecx
    rcx = t99;

    // 0x14111e08e: lea r8d, [r11 + rcx]
    r8 = t100;

    // 0x14111e092: add r8d, 0x3ffff
    r8 = t101;

    // 0x14111e099: and r8d, eax
    r8 = t102;

    // 0x14111e09c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2809;

    // 0x14111e0a7: mov rbx, r11
    rbx = v4239;

    // 0x14111e0aa: mov r12, qword ptr [rbp - 0x40]
    r12 = v3917;

    // 0x14111e0ae: sub rbx, r12
    rbx = t103;

    // 0x14111e0b7: or rsi, r13
    rsi = v5118;

    // 0x14111e0ba: imul rbx, rsi
    rbx = v5108;

    // 0x14111e0be: add rbx, r12
    rbx = t104;

    // 0x14111e0c4: mov r10, r11
    r10 = v4239;

    // 0x14111e0c7: shr r10, cl
    r10 = t105;

    // 0x14111e0ca: sub r12, r10
    r12 = t106;

    // 0x14111e0cd: imul r12, rsi
    r12 = v5161;

    // 0x14111e0d1: add r12, r10
    r12 = t107;

    // 0x14111e0dd: seta al
    rax = t108;

    // 0x14111e0e5: seta cl
    rcx = t109;

    // 0x14111e0e8: mov edx, eax
    rdx = t110;

    // 0x14111e0ea: sub edx, ecx
    rdx = t111;

    // 0x14111e0ec: mov r9, rdx
    r9 = v5230;

    // 0x14111e0ef: shl r9, 0x1f
    r9 = t112;

    // 0x14111e0f3: or r8, r9
    r8 = t113;

    // 0x14111e0f6: shr r11d, 0x1f
    r11 = t114;

    // 0x14111e0fa: add eax, r11d
    rax = t115;

    // 0x14111e0ff: seta dl
    rdx = t116;

    // 0x14111e106: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3032;

    // 0x14111e10d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3305;

    // 0x14111e118: mov r9d, ecx
    r9 = t117;

    // 0x14111e11b: add r9d, r11d
    r9 = t118;

    // 0x14111e11e: sete r9b
    r9 = t119;

    // 0x14111e122: and cl, r9b
    rcx = t120;

    // 0x14111e125: or cl, dl
    rcx = t121;

    // 0x14111e12a: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x14111e137: mov rax, qword ptr [rbp - 0x40]
    rax = v5173;

    // 0x14111e140: sbb cl, 0
    rcx = t122;

    // 0x14111e14d: and rax, r8
    rax = t123;

    // 0x14111e150: neg cl
    rcx = t124;

    // 0x14111e152: movzx ecx, cl
    rcx = t125;

    // 0x14111e155: shl rcx, 0x3e
    rcx = t126;

    // 0x14111e159: or rax, rcx
    rax = t127;

    // 0x14111e15c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4241;

    // 0x14111e160: sub rcx, rax
    rcx = t128;

    // 0x14111e163: imul rcx, rsi
    rcx = v5416;

    // 0x14111e167: add rcx, rax
    rcx = t129;

    // 0x14111e172: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2807;

    // 0x14111e179: sub rcx, r10
    rcx = t130;

    // 0x14111e17c: imul rcx, rsi
    rcx = v5449;

    // 0x14111e180: add rcx, r10
    rcx = t131;

    // 0x14111e18b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4254;

    // 0x14111e18f: sub rcx, rax
    rcx = t132;

    // 0x14111e192: imul rcx, rsi
    rcx = v5482;

    // 0x14111e196: add rcx, rax
    rcx = t133;

    // 0x14111e1ab: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x14111e1b2: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4267;

    // 0x14111e1b6: sub rdx, rax
    rdx = t134;

    // 0x14111e1c3: add rcx, rdx
    rcx = t135;

    // 0x14111e1c6: imul rcx, rsi
    rcx = v5536;

    // 0x14111e1d7: add rdx, rcx
    rdx = t136;

    // 0x14111e213: sub rsi, qword ptr [rbp - 0x30]
    rsi = v5613;

    // 0x14111e217: mov r9, qword ptr [rbp - 0x88]
    r9 = v4138;

    // 0x14111e222: sub r14, rsi
    r14 = v4424;

    // 0x14111e22f: add r8, r14
    r8 = t137;

    // 0x14111e232: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4338;

    // 0x14111e23a: or rdx, r9
    rdx = v5623;

    // 0x14111e23d: add rdi, qword ptr [rbp - 0x58]
    rdi = t138;

    // 0x14111e245: sub rdi, rax
    rdi = t139;

    // 0x14111e248: sub rdi, rcx
    rdi = v5672;

    // 0x14111e255: add r9, rdi
    r9 = t140;

    // 0x14111e258: add rcx, rax
    rcx = v5579;

    // 0x14111e268: mov r10, qword ptr [rbp - 0x28]
    r10 = v4868;

    // 0x14111e270: add rax, r9
    rax = v5708;

    // 0x14111e27b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2794;

    // 0x14111e282: mov rax, qword ptr [rbp - 0x10]
    rax = v4941;

    // 0x14111e289: add rax, rsi
    rax = v5745;

    // 0x14111e28c: mov rcx, rax
    rcx = v5753;

    // 0x14111e29c: add rax, r8
    rax = v5765;

    // 0x14111e2a7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3828;

    // 0x14111e2ae: or rsi, qword ptr [rbp - 0xb0]
    rsi = v3627;

    // 0x14111e2db: add rcx, rsi
    rcx = v5813;

    // 0x14111e2e2: sub rsi, rcx
    rsi = v5809;

    // 0x14111e2ef: add rdx, rsi
    rdx = v5835;

    // 0x14111e2f7: sub rsi, rdx
    rsi = v5827;

    // 0x14111e304: add rsi, r8
    rsi = v5857;

    // 0x14111e312: add rax, rdi
    rax = v5741;

    // 0x14111e315: add rax, rcx
    rax = v5879;

    // 0x14111e318: add rax, rdx
    rax = v5887;

    // 0x14111e31b: add rax, rsi
    rax = v5895;

    // 0x14111e335: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5722;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5773;

    // 0x14038d534: mov rsp, r12
    rsp = v5334;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;

    // 0x14038d56b: mov r12, rsp
    r12 = v6749;

    // 0x14111d8f8: mov rbp, rsp
    rbp = v6841;

    // 0x14111d919: mov r11, qword ptr [r12 + 0xf0]
    r11 = v5461;

    // 0x14111d921: mov r13, qword ptr [r12 + 0x198]
    r13 = v6802;

    // 0x14111d972: mov r8, rdi
    r8 = v6944;

    // 0x14111d9b0: mov r15, rdi
    r15 = v7003;

    // 0x14111d9d0: mov rbx, rax
    rbx = v7032;

    // 0x14111d9ed: mov r9, rcx
    r9 = v7053;

    // 0x14111d9fa: mov rdi, r11
    rdi = v6878;

    // 0x14111d9fd: xor rdi, rdx
    rdi = t151;

    // 0x14111da00: imul rdi, rdx
    rdi = t152;

    // 0x14111da04: mov rcx, rdi
    rcx = v7074;

    // 0x14111da07: shr rcx, 0x3c
    rcx = t153;

    // 0x14111da0b: mov rsi, rdi
    rsi = v7074;

    // 0x14111da0e: shr rsi, 0x20
    rsi = t154;

    // 0x14111da12: shr rsi, cl
    rsi = t155;

    // 0x14111da1f: xor rsi, rdi
    rsi = t156;

    // 0x14111da22: imul rsi, rdx
    rsi = t157;

    // 0x14111da30: mov rdi, r11
    rdi = v6878;

    // 0x14111da33: xor rdi, rax
    rdi = t158;

    // 0x14111da36: imul rdi, rax
    rdi = t159;

    // 0x14111da3a: mov rcx, rdi
    rcx = v7144;

    // 0x14111da3d: shr rcx, 0x3c
    rcx = t160;

    // 0x14111da41: mov rdx, rdi
    rdx = v7144;

    // 0x14111da44: shr rdx, 0x20
    rdx = t161;

    // 0x14111da48: shr rdx, cl
    rdx = t162;

    // 0x14111da4b: xor rdx, rdi
    rdx = t163;

    // 0x14111da4e: imul rdx, rax
    rdx = t164;

    // 0x14111da52: xor rsi, rdx
    rsi = t165;

    // 0x14111da5f: add rax, rsi
    rax = t166;

    // 0x14111da6c: mov r9, r11
    r9 = v6878;

    // 0x14111da6f: xor r9, rdi
    r9 = t167;

    // 0x14111da72: imul r9, rdi
    r9 = t168;

    // 0x14111da76: mov rcx, r9
    rcx = v7212;

    // 0x14111da79: shr rcx, 0x3c
    rcx = t169;

    // 0x14111da7d: mov rsi, r9
    rsi = v7212;

    // 0x14111da80: shr rsi, 0x20
    rsi = t170;

    // 0x14111da84: shr rsi, cl
    rsi = t171;

    // 0x14111da87: xor rsi, r9
    rsi = t172;

    // 0x14111da8a: imul rsi, rdi
    rsi = t173;

    // 0x14111da8e: xor rsi, rdx
    rsi = t174;

    // 0x14111da9b: mov r9, r11
    r9 = v6878;

    // 0x14111da9e: xor r9, rdi
    r9 = t175;

    // 0x14111daa1: imul r9, rdi
    r9 = t176;

    // 0x14111daa5: mov rcx, r9
    rcx = v7270;

    // 0x14111daa8: shr rcx, 0x3c
    rcx = t177;

    // 0x14111daac: mov r10, r9
    r10 = v7270;

    // 0x14111daaf: shr r10, 0x20
    r10 = t178;

    // 0x14111dab3: shr r10, cl
    r10 = t179;

    // 0x14111dac0: xor rcx, rsi
    rcx = t180;

    // 0x14111dac3: xor r10, r9
    r10 = t181;

    // 0x14111dac6: imul r10, rdi
    r10 = t182;

    // 0x14111daca: xor r10, rdx
    r10 = t183;

    // 0x14111dad7: xor rdi, r10
    rdi = t184;

    // 0x14111dafe: or rdi, rcx
    rdi = t185;

    // 0x14111db01: sete sil
    rsi = t186;

    // 0x14111db0f: mov r9, r11
    r9 = v6878;

    // 0x14111db12: xor r9, rdi
    r9 = t187;

    // 0x14111db15: imul r9, rdi
    r9 = t188;

    // 0x14111db19: mov rcx, r9
    rcx = v7418;

    // 0x14111db1c: shr rcx, 0x3c
    rcx = t189;

    // 0x14111db20: mov r10, r9
    r10 = v7418;

    // 0x14111db23: shr r10, 0x20
    r10 = t190;

    // 0x14111db27: shr r10, cl
    r10 = t191;

    // 0x14111db2a: xor r10, r9
    r10 = t192;

    // 0x14111db2d: imul r10, rdi
    r10 = t193;

    // 0x14111db31: xor r10, rdx
    r10 = t194;

    // 0x14111db46: sete cl
    rcx = t195;

    // 0x14111db49: and ecx, esi
    rcx = t196;

    // 0x14111db4b: imul rcx, rax
    rcx = t197;

    // 0x14111db4f: mov rbx, rcx
    rbx = v7487;

    // 0x14111db6e: mov rsi, r11
    rsi = v6878;

    // 0x14111db71: xor rsi, rdi
    rsi = t198;

    // 0x14111db74: imul rsi, rdi
    rsi = t199;

    // 0x14111db78: mov rcx, rsi
    rcx = v7523;

    // 0x14111db7b: shr rcx, 0x3c
    rcx = t200;

    // 0x14111db7f: mov rax, rsi
    rax = v7523;

    // 0x14111db82: shr rax, 0x20
    rax = t201;

    // 0x14111db86: shr rax, cl
    rax = t202;

    // 0x14111db89: xor rax, rsi
    rax = t203;

    // 0x14111db96: mov r10, r11
    r10 = v6878;

    // 0x14111db99: xor r10, r9
    r10 = t204;

    // 0x14111db9c: imul r10, r9
    r10 = t205;

    // 0x14111dba0: mov rcx, r10
    rcx = v7570;

    // 0x14111dba3: shr rcx, 0x3c
    rcx = t206;

    // 0x14111dba7: mov rsi, r10
    rsi = v7570;

    // 0x14111dbaa: shr rsi, 0x20
    rsi = t207;

    // 0x14111dbae: shr rsi, cl
    rsi = t208;

    // 0x14111dbb1: imul rax, rdi
    rax = t209;

    // 0x14111dbb5: xor rsi, r10
    rsi = t210;

    // 0x14111dbb8: imul rsi, r9
    rsi = t211;

    // 0x14111dbbc: xor rax, rsi
    rax = t212;

    // 0x14111dbc9: mov r9, r11
    r9 = v6878;

    // 0x14111dbcc: xor r9, rdi
    r9 = t213;

    // 0x14111dbcf: imul r9, rdi
    r9 = t214;

    // 0x14111dbd3: mov rcx, r9
    rcx = v7632;

    // 0x14111dbd6: shr rcx, 0x3c
    rcx = t215;

    // 0x14111dbda: mov r10, r9
    r10 = v7632;

    // 0x14111dbdd: shr r10, 0x20
    r10 = t216;

    // 0x14111dbe1: shr r10, cl
    r10 = t217;

    // 0x14111dbee: xor rcx, rax
    rcx = t218;

    // 0x14111dbf1: xor r10, r9
    r10 = t219;

    // 0x14111dbf4: imul r10, rdi
    r10 = t220;

    // 0x14111dbf8: xor r10, rsi
    r10 = t221;

    // 0x14111dc05: xor rdi, r10
    rdi = t222;

    // 0x14111dc1f: mov r8, rbx
    r8 = v7491;

    // 0x14111dc26: sub rax, rbx
    rax = t223;

    // 0x14111dc29: add rax, 0x7b8bf
    rax = t224;

    // 0x14111dc2f: imul rax, r9
    rax = v7740;

    // 0x14111dc33: or rdi, rcx
    rdi = t225;

    // 0x14111dc36: sete bl
    rbx = t226;

    // 0x14111dc43: mov r9, r11
    r9 = v6878;

    // 0x14111dc4d: xor r9, rdi
    r9 = t227;

    // 0x14111dc50: imul r9, rdi
    r9 = t228;

    // 0x14111dc54: mov rcx, r9
    rcx = v7783;

    // 0x14111dc57: shr rcx, 0x3c
    rcx = t229;

    // 0x14111dc5b: mov r10, r9
    r10 = v7783;

    // 0x14111dc5e: shr r10, 0x20
    r10 = t230;

    // 0x14111dc62: shr r10, cl
    r10 = t231;

    // 0x14111dc65: xor r10, r9
    r10 = t232;

    // 0x14111dc68: imul r10, rdi
    r10 = t233;

    // 0x14111dc6c: and dl, bl
    rdx = t234;

    // 0x14111dc6e: xor r10, rsi
    r10 = t235;

    // 0x14111dc80: sete dil
    rdi = t236;

    // 0x14111dc84: mov rbx, rdi
    rbx = v7854;

    // 0x14111dc91: mov r9, r11
    r9 = v6878;

    // 0x14111dc94: xor r9, rdi
    r9 = t237;

    // 0x14111dc97: imul r9, rdi
    r9 = t238;

    // 0x14111dc9b: mov rcx, r9
    rcx = v7869;

    // 0x14111dc9e: shr rcx, 0x3c
    rcx = t239;

    // 0x14111dca2: mov r10, r9
    r10 = v7869;

    // 0x14111dca5: shr r10, 0x20
    r10 = t240;

    // 0x14111dca9: shr r10, cl
    r10 = t241;

    // 0x14111dcac: movzx ecx, dl
    rcx = t242;

    // 0x14111dcaf: and ebx, ecx
    rbx = t243;

    // 0x14111dcb8: xor r10, r9
    r10 = t244;

    // 0x14111dcbb: imul r10, rdi
    r10 = t245;

    // 0x14111dcbf: xor r10, rsi
    r10 = t246;

    // 0x14111dcc2: lea rdx, [r8 + rax]
    rdx = t247;

    // 0x14111dcc6: sub r10, rdx
    r10 = t248;

    // 0x14111dcd3: add r15, r10
    r15 = t249;

    // 0x14111dcd6: imul r15, rbx
    r15 = t250;

    // 0x14111dceb: seta r8b
    r8 = t251;

    // 0x14111dcef: mov rcx, qword ptr [r12 + 0x30]
    rcx = v5358;

    // 0x14111dcfe: mov rsi, rcx
    rsi = v7986;

    // 0x14111dd01: mov rbx, rcx
    rbx = v7986;

    // 0x14111dd04: xor rsi, r9
    rsi = t252;

    // 0x14111dd07: imul rsi, r9
    rsi = t253;

    // 0x14111dd0b: mov rcx, rsi
    rcx = v8001;

    // 0x14111dd0e: shr rcx, 0x3c
    rcx = t254;

    // 0x14111dd12: mov rdi, rsi
    rdi = v8001;

    // 0x14111dd15: shr rdi, 0x20
    rdi = t255;

    // 0x14111dd19: shr rdi, cl
    rdi = t256;

    // 0x14111dd1c: xor rdi, rsi
    rdi = t257;

    // 0x14111dd29: mov r11, rbx
    r11 = v7992;

    // 0x14111dd2c: xor r11, r10
    r11 = t258;

    // 0x14111dd2f: imul r11, r10
    r11 = t259;

    // 0x14111dd33: mov rcx, r11
    rcx = v8048;

    // 0x14111dd36: shr rcx, 0x3c
    rcx = t260;

    // 0x14111dd3a: mov rsi, r11
    rsi = v8048;

    // 0x14111dd3d: shr rsi, 0x20
    rsi = t261;

    // 0x14111dd41: shr rsi, cl
    rsi = t262;

    // 0x14111dd44: imul rdi, r9
    rdi = t263;

    // 0x14111dd48: xor rsi, r11
    rsi = t264;

    // 0x14111dd4b: imul rsi, r10
    rsi = t265;

    // 0x14111dd4f: xor rdi, rsi
    rdi = t266;

    // 0x14111dd5c: mov r10, rbx
    r10 = v7992;

    // 0x14111dd5f: xor r10, r9
    r10 = t267;

    // 0x14111dd62: imul r10, r9
    r10 = t268;

    // 0x14111dd66: mov rcx, r10
    rcx = v8110;

    // 0x14111dd69: shr rcx, 0x3c
    rcx = t269;

    // 0x14111dd6d: mov r11, r10
    r11 = v8110;

    // 0x14111dd70: shr r11, 0x20
    r11 = t270;

    // 0x14111dd74: shr r11, cl
    r11 = t271;

    // 0x14111dd81: xor rcx, rdi
    rcx = t272;

    // 0x14111dd84: xor r11, r10
    r11 = t273;

    // 0x14111dd87: imul r11, r9
    r11 = t274;

    // 0x14111dd8b: xor r11, rsi
    r11 = t275;

    // 0x14111dd98: xor rdi, r11
    rdi = t276;

    // 0x14111dda1: add rdx, r15
    rdx = t277;

    // 0x14111ddb2: sub r13, rdx
    r13 = t278;

    // 0x14111ddc4: or rdi, rcx
    rdi = t279;

    // 0x14111ddc7: sete dil
    rdi = t280;

    // 0x14111ddd5: mov r10, rbx
    r10 = v7992;

    // 0x14111dddc: xor r10, r9
    r10 = t281;

    // 0x14111dddf: imul r10, r9
    r10 = t282;

    // 0x14111dde3: mov rcx, r10
    rcx = v8261;

    // 0x14111dde6: shr rcx, 0x3c
    rcx = t283;

    // 0x14111ddea: mov r14, r10
    r14 = v8261;

    // 0x14111dded: shr r14, 0x20
    r14 = t284;

    // 0x14111ddf1: shr r14, cl
    r14 = t285;

    // 0x14111ddf8: mov rcx, qword ptr [r12]
    rcx = v6781;

    // 0x14111de00: mov r11, qword ptr [r12 + 8]
    r11 = v5136;

    // 0x14111de05: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v5428;

    // 0x14111de11: mov rcx, qword ptr [r12 + 0x128]
    rcx = v5494;

    // 0x14111de1d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5558;

    // 0x14111de2d: mov r12, qword ptr [rbp - 0x20]
    r12 = v6965;

    // 0x14111de31: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7346;

    // 0x14111de39: xor r14, r10
    r14 = t286;

    // 0x14111de3c: imul r14, r9
    r14 = t287;

    // 0x14111de40: and dil, r8b
    rdi = t288;

    // 0x14111de43: xor r14, rsi
    r14 = t289;

    // 0x14111de58: sete dl
    rdx = t290;

    // 0x14111de61: mov r8, rdx
    r8 = v8413;

    // 0x14111de72: mov rdi, rbx
    rdi = v7992;

    // 0x14111de75: xor rdi, rdx
    rdi = t291;

    // 0x14111de78: imul rdi, rdx
    rdi = t292;

    // 0x14111de7c: mov rcx, rdi
    rcx = v8444;

    // 0x14111de7f: shr rcx, 0x3c
    rcx = t293;

    // 0x14111de83: mov r14, rdi
    r14 = v8444;

    // 0x14111de86: shr r14, 0x20
    r14 = t294;

    // 0x14111de8a: shr r14, cl
    r14 = t295;

    // 0x14111de8d: xor r14, rdi
    r14 = t296;

    // 0x14111de90: imul r14, rdx
    r14 = t297;

    // 0x14111de94: xor r14, rsi
    r14 = t298;

    // 0x14111de97: add r15, rax
    r15 = t299;

    // 0x14111de9a: sub r14, qword ptr [rbp - 0x30]
    r14 = t300;

    // 0x14111de9e: mov rax, r14
    rax = v8499;

    // 0x14111dea1: sub rax, r15
    rax = t301;

    // 0x14111dea8: sub rax, r13
    rax = v8509;

    // 0x14111deb5: add rbx, rax
    rbx = t302;

    // 0x14111dec4: mov rax, qword ptr [rbp - 0x10]
    rax = v8184;

    // 0x14111dec8: add rax, rcx
    rax = v8563;

    // 0x14111ded5: sub r8, rax
    r8 = t303;

    // 0x14111dee2: mov rax, r11
    rax = v8314;

    // 0x14111dee5: xor rax, rdi
    rax = t304;

    // 0x14111dee8: imul rax, rdi
    rax = t305;

    // 0x14111deec: mov rcx, rax
    rcx = v8594;

    // 0x14111deef: shr rcx, 0x3c
    rcx = t306;

    // 0x14111def3: mov rdx, rax
    rdx = v8594;

    // 0x14111def6: shr rdx, 0x20
    rdx = t307;

    // 0x14111defa: shr rdx, cl
    rdx = t308;

    // 0x14111defd: xor rdx, rax
    rdx = t309;

    // 0x14111df0a: mov r10, r11
    r10 = v8314;

    // 0x14111df0d: xor r10, r9
    r10 = t310;

    // 0x14111df10: imul r10, r9
    r10 = t311;

    // 0x14111df14: mov rcx, r10
    rcx = v8641;

    // 0x14111df17: shr rcx, 0x3c
    rcx = t312;

    // 0x14111df1b: mov rax, r10
    rax = v8641;

    // 0x14111df1e: shr rax, 0x20
    rax = t313;

    // 0x14111df22: shr rax, cl
    rax = t314;

    // 0x14111df25: imul rdx, rdi
    rdx = t315;

    // 0x14111df29: xor rax, r10
    rax = t316;

    // 0x14111df2c: imul rax, r9
    rax = t317;

    // 0x14111df30: xor rdx, rax
    rdx = t318;

    // 0x14111df3d: mov r9, r11
    r9 = v8314;

    // 0x14111df40: xor r9, rdi
    r9 = t319;

    // 0x14111df43: imul r9, rdi
    r9 = t320;

    // 0x14111df47: mov rcx, r9
    rcx = v8703;

    // 0x14111df4a: shr rcx, 0x3c
    rcx = t321;

    // 0x14111df4e: mov r10, r9
    r10 = v8703;

    // 0x14111df51: shr r10, 0x20
    r10 = t322;

    // 0x14111df55: shr r10, cl
    r10 = t323;

    // 0x14111df62: xor rcx, rdx
    rcx = t324;

    // 0x14111df65: xor r10, r9
    r10 = t325;

    // 0x14111df68: imul r10, rdi
    r10 = t326;

    // 0x14111df6c: xor r10, rax
    r10 = t327;

    // 0x14111df79: xor rdx, r10
    rdx = t328;

    // 0x14111df7c: or rdx, rcx
    rdx = t329;

    // 0x14111df89: mov r9, r11
    r9 = v8314;

    // 0x14111df8c: xor r9, rdi
    r9 = t330;

    // 0x14111df8f: imul r9, rdi
    r9 = t331;

    // 0x14111df93: mov rcx, r9
    rcx = v8786;

    // 0x14111df96: shr rcx, 0x3c
    rcx = t332;

    // 0x14111df9a: mov r10, r9
    r10 = v8786;

    // 0x14111df9d: shr r10, 0x20
    r10 = t333;

    // 0x14111dfa1: shr r10, cl
    r10 = t334;

    // 0x14111dfa4: xor r10, r9
    r10 = t335;

    // 0x14111dfa7: imul r10, rdi
    r10 = t336;

    // 0x14111dfab: xor r10, rax
    r10 = t337;

    // 0x14111dfb8: xor rcx, r10
    rcx = t338;

    // 0x14111dfbb: mov r10, qword ptr [rbp - 0x90]
    r10 = v6913;

    // 0x14111dfd7: or rcx, rdx
    rcx = t339;

    // 0x14111dfda: sete sil
    rsi = t340;

    // 0x14111dfe8: mov r9, r11
    r9 = v8314;

    // 0x14111dfeb: xor r9, rdx
    r9 = t341;

    // 0x14111dfee: imul r9, rdx
    r9 = t342;

    // 0x14111dff2: mov rcx, r9
    rcx = v8897;

    // 0x14111dff5: shr rcx, 0x3c
    rcx = t343;

    // 0x14111dff9: mov rdi, r9
    rdi = v8897;

    // 0x14111dffc: shr rdi, 0x20
    rdi = t344;

    // 0x14111e000: shr rdi, cl
    rdi = t345;

    // 0x14111e007: mov r12, qword ptr [rbp - 0x28]
    r12 = v7361;

    // 0x14111e00b: mov r13, qword ptr [rbp - 0x50]
    r13 = v8316;

    // 0x14111e016: xor rdi, r9
    rdi = t346;

    // 0x14111e019: imul rdi, rdx
    rdi = t347;

    // 0x14111e01d: xor rdi, rax
    rdi = t348;

    // 0x14111e020: mov rax, rdi
    rax = v8961;

    // 0x14111e023: sub rax, qword ptr [rbp - 0x10]
    rax = t349;

    // 0x14111e027: sub rax, qword ptr [rbp - 0x60]
    rax = v8970;

    // 0x14111e02b: sub rax, rbx
    rax = v8978;

    // 0x14111e02e: sub rax, r8
    rax = v8986;

    // 0x14111e03b: add rcx, rax
    rcx = t350;

    // 0x14111e03e: mov rax, qword ptr [rbp - 0x58]
    rax = v8301;

    // 0x14111e042: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7491;

    // 0x14111e046: add rax, rdx
    rax = t351;

    // 0x14111e04d: add r15, rax
    r15 = t352;

    // 0x14111e050: add r15, qword ptr [rbp - 0x68]
    r15 = v9035;

    // 0x14111e054: add r15, r8
    r15 = v9043;

    // 0x14111e05b: mov r13, rsi
    r13 = v8943;

    // 0x14111e06c: add r15, rax
    r15 = t353;

    // 0x14111e06f: add r15, rcx
    r15 = v9078;

    // 0x14111e077: mov r9d, r11d
    r9 = t354;

    // 0x14111e07a: and r9d, eax
    r9 = t355;

    // 0x14111e082: mov ecx, r11d
    rcx = t356;

    // 0x14111e085: or ecx, edx
    rcx = t357;

    // 0x14111e087: add edx, r11d
    rdx = t358;

    // 0x14111e08a: and edx, eax
    rdx = t359;

    // 0x14111e08c: neg ecx
    rcx = t360;

    // 0x14111e08e: lea r8d, [r11 + rcx]
    r8 = t361;

    // 0x14111e092: add r8d, 0x3ffff
    r8 = t362;

    // 0x14111e099: and r8d, eax
    r8 = t363;

    // 0x14111e09c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6880;

    // 0x14111e0a7: mov rbx, r11
    rbx = v8314;

    // 0x14111e0aa: mov r12, qword ptr [rbp - 0x40]
    r12 = v7992;

    // 0x14111e0ae: sub rbx, r12
    rbx = t364;

    // 0x14111e0b7: or rsi, r13
    rsi = v9193;

    // 0x14111e0ba: imul rbx, rsi
    rbx = v9183;

    // 0x14111e0be: add rbx, r12
    rbx = t365;

    // 0x14111e0c4: mov r10, r11
    r10 = v8314;

    // 0x14111e0c7: shr r10, cl
    r10 = t366;

    // 0x14111e0ca: sub r12, r10
    r12 = t367;

    // 0x14111e0cd: imul r12, rsi
    r12 = v9236;

    // 0x14111e0d1: add r12, r10
    r12 = t368;

    // 0x14111e0dd: seta al
    rax = t369;

    // 0x14111e0e5: seta cl
    rcx = t370;

    // 0x14111e0e8: mov edx, eax
    rdx = t371;

    // 0x14111e0ea: sub edx, ecx
    rdx = t372;

    // 0x14111e0ec: mov r9, rdx
    r9 = v9305;

    // 0x14111e0ef: shl r9, 0x1f
    r9 = t373;

    // 0x14111e0f3: or r8, r9
    r8 = t374;

    // 0x14111e0f6: shr r11d, 0x1f
    r11 = t375;

    // 0x14111e0fa: add eax, r11d
    rax = t376;

    // 0x14111e0ff: seta dl
    rdx = t377;

    // 0x14111e106: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7103;

    // 0x14111e10d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7376;

    // 0x14111e118: mov r9d, ecx
    r9 = t378;

    // 0x14111e11b: add r9d, r11d
    r9 = t379;

    // 0x14111e11e: sete r9b
    r9 = t380;

    // 0x14111e122: and cl, r9b
    rcx = t381;

    // 0x14111e125: or cl, dl
    rcx = t382;

    // 0x14111e12a: mov r12, qword ptr [rbp - 0x70]
    r12 = v6758;

    // 0x14111e137: mov rax, qword ptr [rbp - 0x40]
    rax = v9248;

    // 0x14111e140: sbb cl, 0
    rcx = t383;

    // 0x14111e14d: and rax, r8
    rax = t384;

    // 0x14111e150: neg cl
    rcx = t385;

    // 0x14111e152: movzx ecx, cl
    rcx = t386;

    // 0x14111e155: shl rcx, 0x3e
    rcx = t387;

    // 0x14111e159: or rax, rcx
    rax = t388;

    // 0x14111e15c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8316;

    // 0x14111e160: sub rcx, rax
    rcx = t389;

    // 0x14111e163: imul rcx, rsi
    rcx = v9491;

    // 0x14111e167: add rcx, rax
    rcx = t390;

    // 0x14111e172: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6878;

    // 0x14111e179: sub rcx, r10
    rcx = t391;

    // 0x14111e17c: imul rcx, rsi
    rcx = v9524;

    // 0x14111e180: add rcx, r10
    rcx = t392;

    // 0x14111e18b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8329;

    // 0x14111e18f: sub rcx, rax
    rcx = t393;

    // 0x14111e192: imul rcx, rsi
    rcx = v9557;

    // 0x14111e196: add rcx, rax
    rcx = t394;

    // 0x14111e1ab: mov r8, qword ptr [rbp - 0x38]
    r8 = v6880;

    // 0x14111e1b2: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8342;

    // 0x14111e1b6: sub rdx, rax
    rdx = t395;

    // 0x14111e1c3: add rcx, rdx
    rcx = t396;

    // 0x14111e1c6: imul rcx, rsi
    rcx = v9611;

    // 0x14111e1d7: add rdx, rcx
    rdx = t397;

    // 0x14111e213: sub rsi, qword ptr [rbp - 0x30]
    rsi = t398;

    // 0x14111e217: mov r9, qword ptr [rbp - 0x88]
    r9 = v8213;

    // 0x14111e222: sub r14, rsi
    r14 = v8499;

    // 0x14111e22f: add r8, r14
    r8 = t399;

    // 0x14111e232: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8413;

    // 0x14111e23a: or rdx, r9
    rdx = v9698;

    // 0x14111e23d: add rdi, qword ptr [rbp - 0x58]
    rdi = t400;

    // 0x14111e245: sub rdi, rax
    rdi = t401;

    // 0x14111e248: sub rdi, rcx
    rdi = v9747;

    // 0x14111e255: add r9, rdi
    r9 = t402;

    // 0x14111e258: add rcx, rax
    rcx = v9654;

    // 0x14111e268: mov r10, qword ptr [rbp - 0x28]
    r10 = v8943;

    // 0x14111e270: add rax, r9
    rax = v9783;

    // 0x14111e27b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6865;

    // 0x14111e282: mov rax, qword ptr [rbp - 0x10]
    rax = v9016;

    // 0x14111e286: add rax, rdi
    rax = t403;

    // 0x14111e289: add rax, rsi
    rax = v9820;

    // 0x14111e28c: mov rcx, rax
    rcx = v9828;

    // 0x14111e299: add rax, rcx
    rax = t404;

    // 0x14111e29c: add rax, r8
    rax = v9840;

    // 0x14111e2a7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7903;

    // 0x14111e2ae: or rsi, qword ptr [rbp - 0xb0]
    rsi = t405;

    // 0x14111e2bf: imul rax, rsi
    rax = t406;

    // 0x14111e2cd: imul rsi, rcx
    rsi = t407;

    // 0x14111e2db: add rcx, rsi
    rcx = t408;

    // 0x14111e2e2: sub rsi, rcx
    rsi = v9884;

    // 0x14111e2ef: add rdx, rsi
    rdx = t409;

    // 0x14111e2f7: sub rsi, rdx
    rsi = v9902;

    // 0x14111e304: add rsi, r8
    rsi = t410;

    // 0x14111e307: add rsi, 0x5ebb5
    rsi = t411;

    // 0x14111e312: add rax, rdi
    rax = t412;

    // 0x14111e315: add rax, rcx
    rax = v9954;

    // 0x14111e318: add rax, rdx
    rax = v9962;

    // 0x14111e31b: add rax, rsi
    rax = v9970;

    // 0x14111e328: add rcx, rax
    rcx = t413;

    // 0x14111e32b: add rcx, r15
    rcx = t414;

    // 0x14111e335: pop rbp
    rbp = v5937;

    // 0x140408ddc: mov rsp, r12
    rsp = v9409;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9211;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9433;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9503;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9536;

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
    r10 = v9569;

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
    rdx = v9633;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140408dec: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t422;
    *(uint8_t*)0x7fff001fee76 = t423;
    *(uint8_t*)0x7fff001fee75 = t424;
    *(uint8_t*)0x7fff001fee74 = t425;
    *(uint8_t*)0x7fff001fee73 = t426;
    *(uint8_t*)0x7fff001fee72 = t427;
    *(uint8_t*)0x7fff001fee71 = t428;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t429;
    *(uint8_t*)0x7fff001fee96 = t430;
    *(uint8_t*)0x7fff001fee95 = t431;
    *(uint8_t*)0x7fff001fee94 = t432;
    *(uint8_t*)0x7fff001fee93 = t433;
    *(uint8_t*)0x7fff001fee92 = t434;
    *(uint8_t*)0x7fff001fee91 = t435;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t436;
    *(uint8_t*)0x7fff001feece = t437;
    *(uint8_t*)0x7fff001feecd = t438;
    *(uint8_t*)0x7fff001feecc = t439;
    *(uint8_t*)0x7fff001feecb = t440;
    *(uint8_t*)0x7fff001feeca = t441;
    *(uint8_t*)0x7fff001feec9 = t442;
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
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t450;
    *(uint8_t*)0x7fff001fef2e = t451;
    *(uint8_t*)0x7fff001fef2d = t452;
    *(uint8_t*)0x7fff001fef2c = t453;
    *(uint8_t*)0x7fff001fef2b = t454;
    *(uint8_t*)0x7fff001fef2a = t455;
    *(uint8_t*)0x7fff001fef29 = t456;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t457;
    *(uint8_t*)0x7fff001fef3e = t458;
    *(uint8_t*)0x7fff001fef3d = t459;
    *(uint8_t*)0x7fff001fef3c = t460;
    *(uint8_t*)0x7fff001fef3b = t461;
    *(uint8_t*)0x7fff001fef3a = t462;
    *(uint8_t*)0x7fff001fef39 = t463;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t464;
    *(uint8_t*)0x7fff001fef46 = t465;
    *(uint8_t*)0x7fff001fef45 = t466;
    *(uint8_t*)0x7fff001fef44 = t467;
    *(uint8_t*)0x7fff001fef43 = t468;
    *(uint8_t*)0x7fff001fef42 = t469;
    *(uint8_t*)0x7fff001fef41 = t470;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t471;
    *(uint8_t*)0x7fff001fef66 = t472;
    *(uint8_t*)0x7fff001fef65 = t473;
    *(uint8_t*)0x7fff001fef64 = t474;
    *(uint8_t*)0x7fff001fef63 = t475;
    *(uint8_t*)0x7fff001fef62 = t476;
    *(uint8_t*)0x7fff001fef61 = t477;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t478;
    *(uint8_t*)0x7fff001fef96 = t479;
    *(uint8_t*)0x7fff001fef95 = t480;
    *(uint8_t*)0x7fff001fef94 = t481;
    *(uint8_t*)0x7fff001fef93 = t482;
    *(uint8_t*)0x7fff001fef92 = t483;
    *(uint8_t*)0x7fff001fef91 = t484;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t485;
    *(uint8_t*)0x7fff001fef9e = t486;
    *(uint8_t*)0x7fff001fef9d = t487;
    *(uint8_t*)0x7fff001fef9c = t488;
    *(uint8_t*)0x7fff001fef9b = t489;
    *(uint8_t*)0x7fff001fef9a = t490;
    *(uint8_t*)0x7fff001fef99 = t491;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403acde4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14281c839: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14281c84a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111d8f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t471;
    *(uint8_t*)0x7fff001fee36 = t472;
    *(uint8_t*)0x7fff001fee35 = t473;
    *(uint8_t*)0x7fff001fee34 = t474;
    *(uint8_t*)0x7fff001fee33 = t475;
    *(uint8_t*)0x7fff001fee32 = t476;
    *(uint8_t*)0x7fff001fee31 = t477;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14111d912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x14111d933: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xadf34d91a59ed79f;

    // 0x14111d947: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xadf34d91a59ed7a0;

    // 0x14111d98f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x14111da18: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xa3;
    *(uint8_t*)0x7fff001fed7e = 0x9d;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x41;
    *(uint8_t*)0x7fff001fed7b = 0xc0;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v3032;

    // 0x14111dada: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2842;

    // 0x14111dae5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3275;

    // 0x14111daed: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3290;

    // 0x14111daf5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3305;

    // 0x14111db3e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8b5499aa746cafb8;

    // 0x14111db5e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfdcd1d4a8d50fcf6;

    // 0x14111dc0e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3627;

    // 0x14111dc22: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3419;

    // 0x14111dc46: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x14111dc7d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x985bde824f779a49;

    // 0x14111dcb1: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3828;

    // 0x14111dce4: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x14111dce8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xebc48b9a7f722504;

    // 0x14111dda4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4109;

    // 0x14111ddb9: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4138;

    // 0x14111ddd8: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v3917;

    // 0x14111ddf4: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14111ddfc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4226;

    // 0x14111de0d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x14111de19: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4254;

    // 0x14111de25: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t513;
    *(uint8_t*)0x7fff001fedb6 = t514;
    *(uint8_t*)0x7fff001fedb5 = t515;
    *(uint8_t*)0x7fff001fedb4 = t516;
    *(uint8_t*)0x7fff001fedb3 = t517;
    *(uint8_t*)0x7fff001fedb2 = t518;
    *(uint8_t*)0x7fff001fedb1 = t519;
    *(uint64_t*)0x7fff001fedb0 = v4267;

    // 0x14111de35: mov qword ptr [rdx + rcx], r12
    *(uint64_t*)0x7fff001fede8 = v4282;

    // 0x14111de50: cmp r14, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x14111de64: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4338;

    // 0x14111dea4: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4151;

    // 0x14111dec0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4475;

    // 0x14111dfcd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4778;

    // 0x14111e00f: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001fedef = t521;
    *(uint8_t*)0x7fff001fedee = t522;
    *(uint8_t*)0x7fff001feded = t523;
    *(uint8_t*)0x7fff001fedec = t524;
    *(uint8_t*)0x7fff001fedeb = t525;
    *(uint8_t*)0x7fff001fedea = t526;
    *(uint8_t*)0x7fff001fede9 = t527;
    *(uint64_t*)0x7fff001fede8 = v4855;

    // 0x14111e049: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4941;

    // 0x14111e05e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4868;

    // 0x14111e077: mov r9d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x14111e07a: and r9d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x14111e082: mov ecx, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x14111e085: or ecx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x14111e087: add edx, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x14111e08a: and edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x14111e08c: neg ecx
    *(bytes<0>*)<sym> = t533;

    // 0x14111e08e: lea r8d, [r11 + rcx]
    *(bytes<0>*)<sym> = t534;

    // 0x14111e092: add r8d, 0x3ffff
    *(bytes<0>*)<sym> = t535;

    // 0x14111e099: and r8d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x14111e0d4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t537;
    *(uint8_t*)0x7fff001fedf6 = t538;
    *(uint8_t*)0x7fff001fedf5 = t539;
    *(uint8_t*)0x7fff001fedf4 = t540;
    *(uint8_t*)0x7fff001fedf3 = t541;
    *(uint8_t*)0x7fff001fedf2 = t542;
    *(uint8_t*)0x7fff001fedf1 = t543;
    *(uint64_t*)0x7fff001fedf0 = v5173;

    // 0x14111e0da: cmp r9d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x14111e0e2: cmp r8d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x14111e0e8: mov edx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x14111e0ea: sub edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14111e0f6: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t548;

    // 0x14111e0fa: add eax, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x14111e0fd: cmp edx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x14111e114: mov qword ptr [r12 + r9], r13
    *(uint64_t*)0x7fff001fede8 = v5283;

    // 0x14111e118: mov r9d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14111e11b: add r9d, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x14111e127: cmp eax, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x14111e12e: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5011;

    // 0x14111e132: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v5136;

    // 0x14111e13b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t561;
    *(uint8_t*)0x7fff001fee76 = t562;
    *(uint8_t*)0x7fff001fee75 = t563;
    *(uint8_t*)0x7fff001fee74 = t564;
    *(uint8_t*)0x7fff001fee73 = t565;
    *(uint8_t*)0x7fff001fee72 = t566;
    *(uint8_t*)0x7fff001fee71 = t567;
    *(uint64_t*)0x7fff001fee70 = v5358;

    // 0x14111e152: movzx ecx, cl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x14111e16a: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t570;
    *(uint8_t*)0x7fff001fef2e = t571;
    *(uint8_t*)0x7fff001fef2d = t572;
    *(uint8_t*)0x7fff001fef2c = t573;
    *(uint8_t*)0x7fff001fef2b = t574;
    *(uint8_t*)0x7fff001fef2a = t575;
    *(uint8_t*)0x7fff001fef29 = t576;
    *(uint64_t*)0x7fff001fef28 = v5428;

    // 0x14111e183: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t577;
    *(uint8_t*)0x7fff001fef36 = t578;
    *(uint8_t*)0x7fff001fef35 = t579;
    *(uint8_t*)0x7fff001fef34 = t580;
    *(uint8_t*)0x7fff001fef33 = t581;
    *(uint8_t*)0x7fff001fef32 = t582;
    *(uint8_t*)0x7fff001fef31 = t583;
    *(uint64_t*)0x7fff001fef30 = v5461;

    // 0x14111e199: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t584;
    *(uint8_t*)0x7fff001fef6e = t585;
    *(uint8_t*)0x7fff001fef6d = t586;
    *(uint8_t*)0x7fff001fef6c = t587;
    *(uint8_t*)0x7fff001fef6b = t588;
    *(uint8_t*)0x7fff001fef6a = t589;
    *(uint8_t*)0x7fff001fef69 = t590;
    *(uint64_t*)0x7fff001fef68 = v5494;

    // 0x14111e1da: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v5558;

    // 0x14111e273: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5722;

    // 0x14111e29f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5773;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5941;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5567;
    *(uint8_t*)0x7fff001fefee = v5568;
    *(uint8_t*)0x7fff001fefed = v5569;
    *(uint8_t*)0x7fff001fefec = v5570;
    *(uint8_t*)0x7fff001fefeb = v5571;
    *(uint8_t*)0x7fff001fefea = v5572;
    *(uint8_t*)0x7fff001fefe9 = v5573;
    *(uint128_t*)0x7fff001fefe8 = v6027;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001fefc8 = v6088;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v5503;
    *(uint8_t*)0x7fff001fefa6 = v5504;
    *(uint8_t*)0x7fff001fefa5 = v5505;
    *(uint8_t*)0x7fff001fefa4 = v5506;
    *(uint8_t*)0x7fff001fefa3 = v5507;
    *(uint8_t*)0x7fff001fefa2 = v5508;
    *(uint8_t*)0x7fff001fefa1 = v5509;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v6179;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001fef78 = v6240;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5470;
    *(uint8_t*)0x7fff001fef6e = v5471;
    *(uint8_t*)0x7fff001fef6d = v5472;
    *(uint8_t*)0x7fff001fef6c = v5473;
    *(uint8_t*)0x7fff001fef6b = v5474;
    *(uint8_t*)0x7fff001fef6a = v5475;
    *(uint8_t*)0x7fff001fef69 = v5476;
    *(uint128_t*)0x7fff001fef68 = v6271;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5437;
    *(uint8_t*)0x7fff001fef66 = v5438;
    *(uint8_t*)0x7fff001fef65 = v5439;
    *(uint8_t*)0x7fff001fef64 = v5440;
    *(uint8_t*)0x7fff001fef63 = v5441;
    *(uint8_t*)0x7fff001fef62 = v5442;
    *(uint8_t*)0x7fff001fef61 = v5443;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6302;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6483;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001feec8 = v6574;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5361;
    *(uint8_t*)0x7fff001feeae = v5362;
    *(uint8_t*)0x7fff001feead = v5363;
    *(uint8_t*)0x7fff001feeac = v5364;
    *(uint8_t*)0x7fff001feeab = v5365;
    *(uint8_t*)0x7fff001feeaa = v5366;
    *(uint8_t*)0x7fff001feea9 = v5367;
    *(uint128_t*)0x7fff001feea8 = v6635;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5348;
    *(uint8_t*)0x7fff001fee86 = v5349;
    *(uint8_t*)0x7fff001fee85 = v5350;
    *(uint8_t*)0x7fff001fee84 = v5351;
    *(uint8_t*)0x7fff001fee83 = v5352;
    *(uint8_t*)0x7fff001fee82 = v5353;
    *(uint8_t*)0x7fff001fee81 = v5354;
    *(uint8_t*)0x7fff001fee7f = v5337;
    *(uint8_t*)0x7fff001fee7e = v5338;
    *(uint8_t*)0x7fff001fee7d = v5339;
    *(uint8_t*)0x7fff001fee7c = v5340;
    *(uint8_t*)0x7fff001fee7b = v5341;
    *(uint8_t*)0x7fff001fee7a = v5342;
    *(uint8_t*)0x7fff001fee79 = v5343;
    *(uint128_t*)0x7fff001fee78 = v6726;

    // 0x141de8141: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6781;

    // 0x141de8152: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6802;

    // 0x14111d8f7: push rbp
    *(uint8_t*)0x7fff001fee67 = t608;
    *(uint8_t*)0x7fff001fee66 = t609;
    *(uint8_t*)0x7fff001fee65 = t610;
    *(uint8_t*)0x7fff001fee64 = t611;
    *(uint8_t*)0x7fff001fee63 = t612;
    *(uint8_t*)0x7fff001fee62 = t613;
    *(uint8_t*)0x7fff001fee61 = t614;
    *(uint64_t*)0x7fff001fee60 = v5937;

    // 0x14111d912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v6865;

    // 0x14111d933: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba5458f6591091fd;

    // 0x14111d936: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee5f = 0x1;

    // 0x14111d947: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba5458f6591091fe;

    // 0x14111d98f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee40 = v6965;

    // 0x14111da18: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fedaf = 0xcf;
    *(uint8_t*)0x7fff001fedae = 0x3e;
    *(uint8_t*)0x7fff001fedad = 0x95;
    *(uint8_t*)0x7fff001fedac = 0xe5;
    *(uint8_t*)0x7fff001fedab = 0xd;
    *(uint8_t*)0x7fff001fedaa = 0x33;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v7103;

    // 0x14111dada: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6913;

    // 0x14111dae5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee48 = v7346;

    // 0x14111daed: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee38 = v7361;

    // 0x14111daf5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7376;

    // 0x14111db3e: cmp r10, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x14111db49: and ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14111db5e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa2e28af40c2b754;

    // 0x14111dc0e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7699;

    // 0x14111dc22: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee37 = t617;
    *(uint8_t*)0x7fff001fee36 = t618;
    *(uint8_t*)0x7fff001fee35 = t619;
    *(uint8_t*)0x7fff001fee34 = t620;
    *(uint8_t*)0x7fff001fee33 = t621;
    *(uint8_t*)0x7fff001fee32 = t622;
    *(uint8_t*)0x7fff001fee31 = t623;
    *(uint64_t*)0x7fff001fee30 = v7491;

    // 0x14111dc46: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v6878;

    // 0x14111dc7d: cmp r10, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x14111dcac: movzx ecx, dl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x14111dcaf: and ebx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x14111dcb1: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fedc7 = t635;
    *(uint8_t*)0x7fff001fedc6 = t636;
    *(uint8_t*)0x7fff001fedc5 = t637;
    *(uint8_t*)0x7fff001fedc4 = t638;
    *(uint8_t*)0x7fff001fedc3 = t639;
    *(uint8_t*)0x7fff001fedc2 = t640;
    *(uint8_t*)0x7fff001fedc1 = t641;
    *(uint64_t*)0x7fff001fedc0 = v7903;

    // 0x14111dce4: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fee2f = 0xa8;
    *(uint8_t*)0x7fff001fee2e = 0xda;
    *(uint8_t*)0x7fff001fee2d = 0xf8;
    *(uint8_t*)0x7fff001fee2c = 0xa5;
    *(uint8_t*)0x7fff001fee2b = 0xcc;
    *(uint8_t*)0x7fff001fee2a = 0xd;
    *(uint8_t*)0x7fff001fee29 = 0xfd;
    *(uint64_t*)0x7fff001fee28 = v6880;

    // 0x14111dce8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf82596ff32e3df62;

    // 0x14111dda4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = t642;
    *(uint8_t*)0x7fff001fee56 = t643;
    *(uint8_t*)0x7fff001fee55 = t644;
    *(uint8_t*)0x7fff001fee54 = t645;
    *(uint8_t*)0x7fff001fee53 = t646;
    *(uint8_t*)0x7fff001fee52 = t647;
    *(uint8_t*)0x7fff001fee51 = t648;
    *(uint64_t*)0x7fff001fee50 = v8184;

    // 0x14111ddb9: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8213;

    // 0x14111ddd8: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fee27 = t649;
    *(uint8_t*)0x7fff001fee26 = t650;
    *(uint8_t*)0x7fff001fee25 = t651;
    *(uint8_t*)0x7fff001fee24 = t652;
    *(uint8_t*)0x7fff001fee23 = t653;
    *(uint8_t*)0x7fff001fee22 = t654;
    *(uint8_t*)0x7fff001fee21 = t655;
    *(uint64_t*)0x7fff001fee20 = v7992;

    // 0x14111ddf4: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v6758;

    // 0x14111ddfc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = 0x59;
    *(uint8_t*)0x7fff001fee0e = 0x2a;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0x6f;
    *(uint8_t*)0x7fff001fee0b = 0xfe;
    *(uint8_t*)0x7fff001fee0a = 0x8f;
    *(uint8_t*)0x7fff001fee09 = 0x8e;
    *(uint64_t*)0x7fff001fee08 = v8301;

    // 0x14111de0d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t656;
    *(uint8_t*)0x7fff001fee16 = t657;
    *(uint8_t*)0x7fff001fee15 = t658;
    *(uint8_t*)0x7fff001fee14 = t659;
    *(uint8_t*)0x7fff001fee13 = t660;
    *(uint8_t*)0x7fff001fee12 = t661;
    *(uint8_t*)0x7fff001fee11 = t662;
    *(uint64_t*)0x7fff001fee10 = v8316;

    // 0x14111de19: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v8329;

    // 0x14111de25: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = t670;
    *(uint8_t*)0x7fff001fede6 = t671;
    *(uint8_t*)0x7fff001fede5 = t672;
    *(uint8_t*)0x7fff001fede4 = t673;
    *(uint8_t*)0x7fff001fede3 = t674;
    *(uint8_t*)0x7fff001fede2 = t675;
    *(uint8_t*)0x7fff001fede1 = t676;
    *(uint64_t*)0x7fff001fede0 = v8342;

    // 0x14111de35: mov qword ptr [rdx + rcx], r12
    *(uint64_t*)0x7fff001fee18 = v8357;

    // 0x14111de50: cmp r14, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x14111de64: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8413;

    // 0x14111dea4: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8226;

    // 0x14111dec0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8550;

    // 0x14111dfcd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8853;

    // 0x14111e00f: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001fee1f = t678;
    *(uint8_t*)0x7fff001fee1e = t679;
    *(uint8_t*)0x7fff001fee1d = t680;
    *(uint8_t*)0x7fff001fee1c = t681;
    *(uint8_t*)0x7fff001fee1b = t682;
    *(uint8_t*)0x7fff001fee1a = t683;
    *(uint8_t*)0x7fff001fee19 = t684;
    *(uint64_t*)0x7fff001fee18 = v8930;

    // 0x14111e049: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t685;
    *(uint8_t*)0x7fff001fee56 = t686;
    *(uint8_t*)0x7fff001fee55 = t687;
    *(uint8_t*)0x7fff001fee54 = t688;
    *(uint8_t*)0x7fff001fee53 = t689;
    *(uint8_t*)0x7fff001fee52 = t690;
    *(uint8_t*)0x7fff001fee51 = t691;
    *(uint64_t*)0x7fff001fee50 = v9016;

    // 0x14111e05e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v8943;

    // 0x14111e077: mov r9d, r11d
    *(bytes<0>*)<sym> = t692;

    // 0x14111e07a: and r9d, eax
    *(bytes<0>*)<sym> = t693;

    // 0x14111e082: mov ecx, r11d
    *(bytes<0>*)<sym> = t692;

    // 0x14111e085: or ecx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x14111e087: add edx, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x14111e08a: and edx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x14111e08c: neg ecx
    *(bytes<0>*)<sym> = t697;

    // 0x14111e08e: lea r8d, [r11 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x14111e092: add r8d, 0x3ffff
    *(bytes<0>*)<sym> = t699;

    // 0x14111e099: and r8d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x14111e0d4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v9248;

    // 0x14111e0da: cmp r9d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x14111e0e2: cmp r8d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x14111e0e8: mov edx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x14111e0ea: sub edx, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x14111e0f6: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t712;

    // 0x14111e0fa: add eax, r11d
    *(bytes<0>*)<sym> = t713;

    // 0x14111e0fd: cmp edx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x14111e114: mov qword ptr [r12 + r9], r13
    *(uint8_t*)0x7fff001fee1f = 0xcf;
    *(uint8_t*)0x7fff001fee1e = 0x3e;
    *(uint8_t*)0x7fff001fee1d = 0x95;
    *(uint8_t*)0x7fff001fee1c = 0xe5;
    *(uint8_t*)0x7fff001fee1b = 0xd;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0xf4;
    *(uint64_t*)0x7fff001fee18 = v9358;

    // 0x14111e118: mov r9d, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x14111e11b: add r9d, r11d
    *(bytes<0>*)<sym> = t716;

    // 0x14111e127: cmp eax, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x14111e12e: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee7f = t718;
    *(uint8_t*)0x7fff001fee7e = t719;
    *(uint8_t*)0x7fff001fee7d = t720;
    *(uint8_t*)0x7fff001fee7c = t721;
    *(uint8_t*)0x7fff001fee7b = t722;
    *(uint8_t*)0x7fff001fee7a = t723;
    *(uint8_t*)0x7fff001fee79 = t724;
    *(uint64_t*)0x7fff001fee78 = v9086;

    // 0x14111e132: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee87 = t725;
    *(uint8_t*)0x7fff001fee86 = t726;
    *(uint8_t*)0x7fff001fee85 = t727;
    *(uint8_t*)0x7fff001fee84 = t728;
    *(uint8_t*)0x7fff001fee83 = t729;
    *(uint8_t*)0x7fff001fee82 = t730;
    *(uint8_t*)0x7fff001fee81 = t731;
    *(uint64_t*)0x7fff001fee80 = v9211;

    // 0x14111e13b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001feeaf = t732;
    *(uint8_t*)0x7fff001feeae = t733;
    *(uint8_t*)0x7fff001feead = t734;
    *(uint8_t*)0x7fff001feeac = t735;
    *(uint8_t*)0x7fff001feeab = t736;
    *(uint8_t*)0x7fff001feeaa = t737;
    *(uint8_t*)0x7fff001feea9 = t738;
    *(uint64_t*)0x7fff001feea8 = v9433;

    // 0x14111e152: movzx ecx, cl
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x14111e16a: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef67 = t741;
    *(uint8_t*)0x7fff001fef66 = t742;
    *(uint8_t*)0x7fff001fef65 = t743;
    *(uint8_t*)0x7fff001fef64 = t744;
    *(uint8_t*)0x7fff001fef63 = t745;
    *(uint8_t*)0x7fff001fef62 = t746;
    *(uint8_t*)0x7fff001fef61 = t747;
    *(uint64_t*)0x7fff001fef60 = v9503;

    // 0x14111e183: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef6f = t748;
    *(uint8_t*)0x7fff001fef6e = t749;
    *(uint8_t*)0x7fff001fef6d = t750;
    *(uint8_t*)0x7fff001fef6c = t751;
    *(uint8_t*)0x7fff001fef6b = t752;
    *(uint8_t*)0x7fff001fef6a = t753;
    *(uint8_t*)0x7fff001fef69 = t754;
    *(uint64_t*)0x7fff001fef68 = v9536;

    // 0x14111e199: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fefa7 = t755;
    *(uint8_t*)0x7fff001fefa6 = t756;
    *(uint8_t*)0x7fff001fefa5 = t757;
    *(uint8_t*)0x7fff001fefa4 = t758;
    *(uint8_t*)0x7fff001fefa3 = t759;
    *(uint8_t*)0x7fff001fefa2 = t760;
    *(uint8_t*)0x7fff001fefa1 = t761;
    *(uint64_t*)0x7fff001fefa0 = v9569;

    // 0x14111e1da: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefef = t762;
    *(uint8_t*)0x7fff001fefee = t763;
    *(uint8_t*)0x7fff001fefed = t764;
    *(uint8_t*)0x7fff001fefec = t765;
    *(uint8_t*)0x7fff001fefeb = t766;
    *(uint8_t*)0x7fff001fefea = t767;
    *(uint8_t*)0x7fff001fefe9 = t768;
    *(uint64_t*)0x7fff001fefe8 = v9633;

    // 0x14111e273: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = 0x14;
    *(uint8_t*)0x7fff001ff016 = 0x9c;
    *(uint8_t*)0x7fff001ff015 = 0xec;
    *(uint8_t*)0x7fff001ff014 = 0x1b;
    *(uint8_t*)0x7fff001ff013 = 0xab;
    *(uint8_t*)0x7fff001ff012 = 0x6f;
    *(uint8_t*)0x7fff001ff011 = 0xbe;
    *(uint64_t*)0x7fff001ff010 = v9797;

    // 0x14111e29f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t769;
    *(uint8_t*)0x7fff001ff01e = t770;
    *(uint8_t*)0x7fff001ff01d = t771;
    *(uint8_t*)0x7fff001ff01c = t772;
    *(uint8_t*)0x7fff001ff01b = t773;
    *(uint8_t*)0x7fff001ff01a = t774;
    *(uint8_t*)0x7fff001ff019 = t775;
    *(uint64_t*)0x7fff001ff018 = v9848;

    // 0x140408ddf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x40;
    *(uint8_t*)0x7fff001fee71 = 0x8d;
    *(uint64_t*)0x7fff001fee70 = 0x140408de4;
```
