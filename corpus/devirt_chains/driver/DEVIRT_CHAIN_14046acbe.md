# Devirtualized pseudocode — chain driver_14046acbe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046acbe` |
| seed | `0xa9f6580e473720a3` |
| insns_emulated | `1695` |
| expected_insns | `2713` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1538 |
| raw mem_writes | 1509 |
| stmts after lifting | 3047 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 843 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2996 + v2807)
    t2 = (v3014 - v2853)
    t3 = (v3041 - v2958)
    t4 = (v3057 + v3049)
    t5 = (v3079 + v3075)
    t6 = (v3644 - v3646)
    t7 = (v3637 + v3648)
    t8 = (v3664 + v3656)
    t9 = (v4049 + v3648)
   t10 = (v4064 + v4056)
   t11 = (v4085 + v3883)
   t12 = (v4097 + v3883)
   t13 = (v4113 ^ v4109)
   t14 = (v4115 * v4109)
   t15 = (v4126 >> 0x3c)
   t16 = (v4135 >> 0x20)
   t17 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t18 = (v4144 ^ v4122)
   t19 = (v4162 ^ v4160)
   t20 = (v4166 * v4160)
   t21 = (v4177 >> 0x3c)
   t22 = (v4186 >> 0x20)
   t23 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t24 = (v4158 * v4109)
   t25 = (v4195 ^ v4173)
   t26 = (v4206 * v4160)
   t27 = (v4219 ^ v4217)
   t28 = (v4221 * v4217)
   t29 = (v4232 >> 0x3c)
   t30 = (v4241 >> 0x20)
   t31 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t32 = (v4250 ^ v4228)
   t33 = (v4257 * v4217)
   t34 = (v4264 ^ v4213)
   t35 = (v4275 ^ v4268)
   t36 = (v4286 ^ v4284)
   t37 = (v4301 * v4284)
   t38 = (v4312 >> 0x3c)
   t39 = (v4321 >> 0x20)
   t40 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t41 = (v4330 ^ v4308)
   t42 = (v4337 * v4284)
   t43 = (v4344 ^ v4213)
   t44 = (v4355 ^ v4348)
   t45 = (v4202 ^ v4213)
   t46 = (v4430 + v4412)
   t47 = (v4357 | v4277)
   t48 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
   t49 = (v4288 ^ v4456)
   t50 = (v4458 * v4456)
   t51 = (v4469 >> 0x3c)
   t52 = (v4478 >> 0x20)
   t53 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t54 = (v4487 ^ v4465)
   t55 = (v4494 * v4456)
   t56 = (v4501 ^ v4213)
   t57 = concat(0x0, ((v4520 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4526)
   t59 = (v4432 * v4527)
   t60 = (v4549 - v4545)
   t61 = (v4586 ^ v4582)
   t62 = (v4588 * v4582)
   t63 = (v4599 >> 0x3c)
   t64 = (v4608 >> 0x20)
   t65 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t66 = (v4626 ^ v4624)
   t67 = (v4628 * v4624)
   t68 = (v4639 >> 0x3c)
   t69 = (v4648 >> 0x20)
   t70 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t71 = (v4617 ^ v4595)
   t72 = (v4664 * v4582)
   t73 = (v4657 ^ v4635)
   t74 = (v4675 * v4624)
   t75 = (v4682 ^ v4671)
   t76 = (v4693 ^ v4686)
   t77 = (v4704 ^ v4702)
   t78 = (v4706 * v4702)
   t79 = (v4717 >> 0x3c)
   t80 = (v4726 >> 0x20)
   t81 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t82 = (v4735 ^ v4713)
   t83 = (v4742 * v4702)
   t84 = (v4749 ^ v4671)
   t85 = (v4760 ^ v4753)
   t86 = (v4793 - v4795)
   t87 = (v4762 | v4695)
   t88 = concat(0x0, ((v4814 == 1) ? 0x1 : 0x0))
   t89 = (v4826 ^ v4824)
   t90 = (v4828 * v4824)
   t91 = (v4839 >> 0x3c)
   t92 = (v4848 >> 0x20)
   t93 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t94 = (v4857 ^ v4835)
   t95 = (v4871 * v4824)
   t96 = concat(0x0, (0x1 & ((v4814 == 1) ? 0x1 : 0x0)))
   t97 = (v4878 ^ v4671)
   t98 = concat(0x0, ((v4906 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4913)
  t100 = zext<?>(v4916)
  t101 = (v4584 ^ v4937)
  t102 = (v4939 * v4937)
  t103 = (v4950 >> 0x3c)
  t104 = (v4959 >> 0x20)
  t105 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
  t106 = (v4968 ^ v4946)
  t107 = (v4975 * v4937)
  t108 = (v4982 ^ v4671)
  t109 = (v4986 - v4795)
  t110 = (v4993 - v4805)
  t111 = (v5049 + v5001)
  t112 = (v5051 * v4924)
  t113 = (v4805 + v5077)
  t114 = (v5103 + v4795)
  t115 = (v5126 - v5118)
  t116 = (v5164 - v5116)
  t117 = (v5166 - v4805)
  t118 = (v5174 - v5077)
  t119 = (v5182 - v5149)
  t120 = (v5202 ^ v5198)
  t121 = (v5204 * v5198)
  t122 = (v5215 >> 0x3c)
  t123 = (v5224 >> 0x20)
  t124 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t125 = (v5240 + v5190)
  t126 = (v5233 ^ v5211)
  t127 = (v5250 * v5198)
  t128 = (v5263 ^ v5261)
  t129 = (v5265 * v5261)
  t130 = (v5276 >> 0x3c)
  t131 = (v5285 >> 0x20)
  t132 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t133 = (v5294 ^ v5272)
  t134 = (v5301 * v5261)
  t135 = (v5308 ^ v5257)
  t136 = concat(0x0, ((v5358 == 1) ? 0x1 : 0x0))
  t137 = (v5364 ^ v5362)
  t138 = (v5366 * v5362)
  t139 = (v5377 >> 0x3c)
  t140 = (v5386 >> 0x20)
  t141 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
  t142 = zext<?>(v5402)
  t143 = (v5395 ^ v5373)
  t144 = (v5410 * v5362)
  t145 = (v5417 ^ v5257)
  t146 = concat(0x0, ((v5443 == 1) ? 0x1 : 0x0))
  t147 = (v5449 ^ v5447)
  t148 = (v5451 * v5447)
  t149 = (v5462 >> 0x3c)
  t150 = (v5471 >> 0x20)
  t151 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
  t152 = (v5480 ^ v5458)
  t153 = (v5487 * v5447)
  t154 = (v5494 ^ v5257)
  t155 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5519)
  t157 = zext<?>(v5527)
  t158 = (v5537 ^ v5535)
  t159 = (v5539 * v5535)
  t160 = (v5550 >> 0x3c)
  t161 = (v5559 >> 0x20)
  t162 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
  t163 = (v5568 ^ v5546)
  t164 = (v5575 * v5535)
  t165 = (v5582 ^ v5257)
  t166 = (v5626 + v5586)
  t167 = (v5586 - v4563)
  t168 = (v5663 - v4805)
  t169 = (v5671 - v5077)
  t170 = (v5679 - v5687)
  t171 = (v5689 - v5332)
  t172 = (v5705 + v5697)
  t173 = (v5118 + v5595)
  t174 = (v5715 + v5687)
  t175 = (v5723 + v5332)
  t176 = (v5739 + v5731)
  t177 = (v5707 * v5528)
  t178 = (v5741 + v5749)
  t179 = (v5792 - v5785)
  t180 = (v5802 + v5794)
  t181 = (v5826 * v4527)
  t182 = (v5832 + v5828)
  t183 = (v5867 + v5859)
  t184 = (v5859 - v5879)
  t185 = (v5902 + v5894)
  t186 = (v5904 * v5912)
  t187 = (v5894 - v5914)
  t188 = (v5937 + v5929)
  t189 = (v5929 - v5949)
  t190 = (v5972 + v5964)
  t191 = (v5982 | v5528)
  t192 = (v6004 | v5912)
  t193 = (v6013 | v5988)
  t194 = (v6020 * v5804)
  t195 = (v6033 + v6027)
  t196 = (v6111 | v5912)
  t197 = (v6118 | v5988)
  t198 = (v6132 * v6125)
  t199 = (v6138 + v6134)
  t200 = (v6181 * v6125)
  t201 = (v6252 - v6244)
  t202 = (v6262 + v6254)
  t203 = (v6285 * v4527)
  t204 = (v6287 + v6291)
  t205 = (v6309 - v6272)
  t206 = (v6325 + v6317)
  t207 = (v6327 * v5988)
  t208 = (v6272 + v6244)
  t209 = (v6347 + v6339)
  t210 = (v6349 + v6335)
  t211 = (v6378 - v5822)
  t212 = (v6388 + v6380)
  t213 = (v6390 * v6416)
  t214 = (v6408 + v6418)
  t215 = (v6214 + v4412)
  t216 = (v5964 - v5984)
  t217 = (v6481 + v6473)
  t218 = (v6483 * v6416)
  t219 = (v6495 + v5879)
  t220 = (v6503 + v5914)
  t221 = (v6511 + v5949)
  t222 = (v6519 + v5984)
  t223 = (v6527 + v6491)
  t224 = (v6543 + v6535)
  t225 = (v6545 + v5764)
  t226 = (v6623 + v6621)
  t227 = (v6644 + v6621)
  t228 = (v6625 + v2390)
  t229 = (v6673 + v6665)
  t230 = (v6715 ^ v6713)
  t231 = (v6728 - v6717)
  t232 = (v6744 + v6736)
  t233 = concat(0x0, (((~(v7090) & ~(v7094)) == 1) ? 0x1 : 0x0))
  t234 = (v7122 - v6709)
  t235 = (v7143 ^ v6713)
  t236 = (v7135 - v6717)
  t237 = (v7145 + v7152)
  t238 = (v7176 + v7168)
  t239 = (v7178 * v7098)
  t240 = concat(0x0, (((~(v7215) & ~(v7219)) == 1) ? 0x1 : 0x0))
  t241 = (v7234 ^ v6713)
  t242 = (v7236 + v7023)
  t243 = -(v7243)
  t244 = (v7245 + v6697)
  t245 = (v7253 + 0xffffffffffffff18)
  t246 = (v7269 + v7261)
  t247 = (v7236 + v7152)
  t248 = (v7323 - v7186)
  t249 = (v7339 + v7331)
  t250 = (v7349 + v6709)
  t251 = (v7359 + v7186)
  t252 = (v7341 * v7375)
  t253 = (v7367 + v7377)
  t254 = (v7400 ^ v6713)
  t255 = (v7419 - v7402)
  t256 = (v7429 + v7421)
  t257 = (v7443 ^ v6713)
  t258 = (v7445 - v7452)
  t259 = (v7462 + v7454)
  t260 = (v7472 ^ v6713)
  t261 = (v7411 - v7474)
  t262 = (v7489 + v7481)
  t263 = (v7474 - v7452)
  t264 = (v7464 * v7519)
  t265 = (v7511 - v7521)
  t266 = (v7533 + v7525)
  t267 = (v7402 + v7409)
  t268 = (v7551 + v7521)
  t269 = (v7535 * v7375)
  t270 = (v7559 + v7567)
  t271 = (v7703 ^ v6713)
  t272 = (v7906 + v7716)
  t273 = (v7893 - v7908)
  t274 = (v7924 + v7916)
  t275 = (v7934 ^ v6713)
  t276 = (v7936 - v7716)
  t277 = (v7926 * v7519)
  t278 = (v7943 - v7951)
  t279 = (v7963 + v7955)
  t280 = (v7951 + v7908)
  t281 = (v7981 + v7973)
  t282 = (v7965 * v7375)
  t283 = (v7983 + v7991)
  t284 = (v8007 ^ v8005)
  t285 = (v8009 * v8005)
  t286 = (v8020 >> 0x3c)
  t287 = (v8029 >> 0x20)
  t288 = (v8031 >> (zext<64>(extract<7:0>(v8022)) & 0x3f))
  t289 = (v8038 ^ v8016)
  t290 = (v8054 ^ v8052)
  t291 = (v8056 * v8052)
  t292 = (v8067 >> 0x3c)
  t293 = (v8076 >> 0x20)
  t294 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t295 = (v8045 * v8005)
  t296 = (v8085 ^ v8063)
  t297 = (v8096 * v8052)
  t298 = (v8109 ^ v8107)
  t299 = (v8111 * v8107)
  t300 = (v8122 >> 0x3c)
  t301 = (v8131 >> 0x20)
  t302 = (v8133 >> (zext<64>(extract<7:0>(v8124)) & 0x3f))
  t303 = (v8140 ^ v8118)
  t304 = (v8147 * v8107)
  t305 = (v8154 ^ v8092)
  t306 = (v8165 ^ v8158)
  t307 = (v8176 ^ v8174)
  t308 = (v8178 * v8174)
  t309 = (v8189 >> 0x3c)
  t310 = (v8198 >> 0x20)
  t311 = (v8200 >> (zext<64>(extract<7:0>(v8191)) & 0x3f))
  t312 = (v8207 ^ v8185)
  t313 = (v8214 * v8174)
  t314 = (v8221 ^ v8092)
  t315 = (v8232 ^ v8225)
  t316 = (v8103 ^ v8092)
  t317 = (v8259 + v8241)
  t318 = (v8234 | v8167)
  t319 = concat(0x0, ((v8281 == 1) ? 0x1 : 0x0))
  t320 = (v8397 ^ v8395)
  t321 = (v8399 * v8395)
  t322 = (v8410 >> 0x3c)
  t323 = (v8419 >> 0x20)
  t324 = (v8421 >> (zext<64>(extract<7:0>(v8412)) & 0x3f))
  t325 = (v8428 ^ v8406)
  t326 = (v8448 * v8395)
  t327 = (v8455 ^ v8092)
  t328 = concat(0x0, ((v8481 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v8525)
  t330 = (v8261 * v8526)
  t331 = (v8577 - v8573)
  t332 = (v8587 + v8579)
  t333 = (v8611 ^ v8609)
  t334 = (v8613 * v8609)
  t335 = (v8624 >> 0x3c)
  t336 = (v8633 >> 0x20)
  t337 = (v8635 >> (zext<64>(extract<7:0>(v8626)) & 0x3f))
  t338 = (v8642 ^ v8620)
  t339 = (v8658 ^ v8656)
  t340 = (v8660 * v8656)
  t341 = (v8671 >> 0x3c)
  t342 = (v8680 >> 0x20)
  t343 = (v8682 >> (zext<64>(extract<7:0>(v8673)) & 0x3f))
  t344 = (v8649 * v8609)
  t345 = (v8689 ^ v8667)
  t346 = (v8700 * v8656)
  t347 = (v8707 ^ v8696)
  t348 = (v8720 ^ v8718)
  t349 = (v8722 * v8718)
  t350 = (v8733 >> 0x3c)
  t351 = (v8742 >> 0x20)
  t352 = (v8744 >> (zext<64>(extract<7:0>(v8735)) & 0x3f))
  t353 = (v8758 ^ v8711)
  t354 = (v8751 ^ v8729)
  t355 = (v8767 * v8718)
  t356 = (v8774 ^ v8696)
  t357 = (v8785 ^ v8778)
  t358 = (v8787 | v8760)
  t359 = (v8803 ^ v8801)
  t360 = (v8805 * v8801)
  t361 = (v8816 >> 0x3c)
  t362 = (v8825 >> 0x20)
  t363 = (v8827 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t364 = (v8834 ^ v8812)
  t365 = (v8841 * v8801)
  t366 = (v8848 ^ v8696)
  t367 = (v8859 ^ v8852)
  t368 = zext<?>(v8870)
  t369 = zext<?>(v8875)
  t370 = (v8894 - v8601)
  t371 = (v8896 * v8876)
  t372 = (v8861 | v8794)
  t373 = concat(0x0, ((v8920 == 1) ? 0x1 : 0x0))
  t374 = (v8003 ^ v8924)
  t375 = (v8926 * v8924)
  t376 = (v8937 >> 0x3c)
  t377 = (v8946 >> 0x20)
  t378 = (v8948 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
  t379 = zext<?>(v8962)
  t380 = (v8955 ^ v8933)
  t381 = (v8981 * v8924)
  t382 = (v8988 ^ v8696)
  t383 = (v9010 - v8601)
  t384 = (v9012 - v8904)
  t385 = (v9028 + v9020)
  t386 = (v9030 * v8963)
  t387 = zext<?>(v9042)
  t388 = concat(extract<63:8>(v9043), (extract<7:0>(v8868) & (((~(v7215) & ~(v7219)) == 1) ? 0x1 : 0x0)))
  t389 = (v8904 + v9038)
  t390 = (v9054 + v8601)
  t391 = (v9075 - v9067)
  t392 = zext<?>(v9086)
  t393 = (v9077 * v9087)
  t394 = (v9067 + v9100)
  t395 = (v9114 ^ v9112)
  t396 = (v9116 * v9112)
  t397 = (v9127 >> 0x3c)
  t398 = (v9136 >> 0x20)
  t399 = (v9138 >> (zext<64>(extract<7:0>(v9129)) & 0x3f))
  t400 = (v9152 - v9104)
  t401 = (v9145 ^ v9123)
  t402 = (v9162 * v9112)
  t403 = (v9175 ^ v9173)
  t404 = (v9177 * v9173)
  t405 = (v9188 >> 0x3c)
  t406 = (v9197 >> 0x20)
  t407 = (v9199 >> (zext<64>(extract<7:0>(v9190)) & 0x3f))
  t408 = (v9206 ^ v9184)
  t409 = (v9213 * v9173)
  t410 = (v9169 ^ v9220)
  t411 = (v9231 ^ v9224)
  t412 = (v9242 ^ v9240)
  t413 = (v9244 * v9240)
  t414 = (v9255 >> 0x3c)
  t415 = (v9264 >> 0x20)
  t416 = (v9266 >> (zext<64>(extract<7:0>(v9257)) & 0x3f))
  t417 = (v9273 ^ v9251)
  t418 = (v9280 * v9240)
  t419 = (v9287 ^ v9220)
  t420 = (v9298 ^ v9291)
  t421 = zext<?>(v9309)
  t422 = concat(extract<63:8>(v9310), 0x0)
  t423 = (v9300 | v9233)
  t424 = concat(extract<63:8>(v9233), ((v9341 == 1) ? 0x1 : 0x0))
  t425 = concat(extract<63:8>(v9233), (((v9341 == 1) ? 0x1 : 0x0) & (((~(v7215) & ~(v7219)) == 1) ? 0x1 : 0x0)))
  t426 = (v9354 ^ v9352)
  t427 = (v9356 * v9352)
  t428 = (v9367 >> 0x3c)
  t429 = (v9376 >> 0x20)
  t430 = (v9378 >> (zext<64>(extract<7:0>(v9369)) & 0x3f))
  t431 = (v9385 ^ v9363)
  t432 = (v9392 * v9352)
  t433 = (v9399 ^ v9220)
  t434 = concat(0x0, ((v9418 == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v9425)
  t436 = zext<?>(v9428)
  t437 = (v8348 ^ v9436)
  t438 = (v9438 * v9436)
  t439 = (v9449 >> 0x3c)
  t440 = (v9458 >> 0x20)
  t441 = (v9460 >> (zext<64>(extract<7:0>(v9451)) & 0x3f))
  t442 = (v9467 ^ v9445)
  t443 = (v9474 * v9436)
  t444 = (v9481 ^ v9220)
  t445 = (v9485 - v8601)
  t446 = (v9492 - v8904)
  t447 = (v9500 - v9038)
  t448 = (v9508 - v9100)
  t449 = (v9532 + v9524)
  t450 = (v8601 + v8283)
  t451 = (v9542 + v9054)
  t452 = (v9550 + v9100)
  t453 = (v9574 + v9566)
  t454 = zext<?>(v9586)
  t455 = concat(extract<63:8>(v9587), (extract<7:0>(v9584) ^ 0x2f))
  t456 = concat(extract<63:8>(v9587), ((extract<7:0>(v9584) ^ 0x2f) + 0xbe))
  t457 = (v9534 * v9429)
  t458 = (v9576 + v9615)
  t459 = (v9661 * v9640)
  t460 = (v9667 | v8876)
  t461 = (v9669 | v9687)
  t462 = -(v9663)
  t463 = (v9706 * v9689)
  t464 = (v9726 - v9663)
  t465 = (v9718 + v9714)
  t466 = (v9728 - v9714)
  t467 = (v9744 * v9756)
  t468 = (v9774 + v9736)
  t469 = (v9810 ^ v9584)
  t470 = (v9821 - v9812)
  t471 = (v9831 + v9823)
  t472 = (v9843 | v9687)
  t473 = (v9850 | v9859)
  t474 = (v9870 | v9861)
  t475 = (v9884 + v9812)
  t476 = (v9833 * v9877)
  t477 = (v9886 + v9894)
  t478 = (v10020 * v9877)
  t479 = (v10051 ^ v9819)
  t480 = (v10062 - v10055)
  t481 = (v10088 + v10064)
  t482 = (v10106 * v10080)
  t483 = (v10090 - v10108)
  t484 = (v10112 * v9859)
  t485 = (v10098 - v10108)
  t486 = (v10108 + v10120)
  t487 = (v10124 - v10120)
  t488 = (v10080 - v10132)
  t489 = (v10055 + v10132)
  t490 = (v10164 * v9857)
  t491 = (v10140 - v10166)
  t492 = (v10148 - v10166)
  t493 = (v10156 + v10166)
  t494 = (v10214 + v10206)
  t495 = (v10198 * v9429)
  t496 = (v10216 + v10224)
  t497 = concat(0x0, (0x1 | ((v7194 == 1) ? 0x1 : 0x0)))
  t498 = zext<?>(v10270)
  t499 = (v10271 | v9429)
  t500 = (v10273 * v7684)
  t501 = (v10305 ^ v10053)
  t502 = (v10316 + v10309)
  t503 = (v9654 * v10330)
  t504 = (v10350 - v10342)
  t505 = (v10318 + v10352)
  t506 = (v10360 * v9859)
  t507 = (v10372 ^ v10307)
  t508 = (v10374 - v10342)
  t509 = (v10381 - v10368)
  t510 = (v10397 + v10389)
  t511 = (v10338 + v10368)
  t512 = (v10415 - v10407)
  t513 = (v10399 * v9857)
  t514 = (v10417 - v10425)
  t515 = (v10431 * v9756)
  t516 = (v10368 + v10342)
  t517 = (v10443 + v10425)
  t518 = (v10451 + v10439)
  t519 = (v10478 + v10480)
  t520 = (v10500 + v10492)
  t521 = (v10502 + v8555)
  t522 = (v10520 + v10492)
  t523 = (v10522 + v10518)
  t524 = (v10552 + v10544)
  t525 = (v10554 * v10578)
  t526 = (v10570 - v10580)
  t527 = (v10600 + v10592)
  t528 = (v10482 + v8241)
  t529 = (v10654 * v10656)
  t530 = (v10662 * v10656)
  t531 = (v10668 + v10664)
  t532 = (v10690 + v10682)
  t533 = (v10692 * v8876)
  t534 = (v10682 - v10700)
  t535 = (v10712 + v10704)
  t536 = (v10714 * v10578)
  t537 = (v10704 - v10722)
  t538 = (v10726 + v10734)
  t539 = (v10736 * v10429)
  t540 = (v10726 - v10738)
  t541 = (v10750 + v10742)
  t542 = (v10764 + v10734)
  t543 = (v10772 * v10280)
  t544 = (v10658 + v10518)
  t545 = (v10792 + v10700)
  t546 = (v10800 + v10722)
  t547 = (v10808 + v10738)
  t548 = (v10824 + v10780)
  t549 = (v10840 + v10832)
  t550 = (v10842 + v9619)
  t551 = (v11026 * v11024)
  t552 = (v11032 >> 0x20)
  t553 = (v11041 >> 0x3c)
  t554 = (v11034 >> (zext<64>(extract<7:0>(v11043)) & 0x3f))
  t555 = (v11050 ^ v11028)
  t556 = (v11059 * v11024)
  t557 = (v11066 ^ v11020)
  t558 = (v11022 << 0x30)
  t559 = (v11077 | v10916)
  t560 = (v11091 * v11070)
  t561 = -(v11093)
  t562 = (v11109 * v11070)
  t563 = (v11115 ^ v11020)
  t564 = (v11117 ^ v11111)
  t565 = (v11131 * v11070)
  t566 = (v11137 - v11133)
  t567 = (v11203 * v11201)
  t568 = (v11209 >> 0x20)
  t569 = (v11218 >> 0x3c)
  t570 = (v11211 >> (zext<64>(extract<7:0>(v11220)) & 0x3f))
  t571 = (v11227 ^ v11205)
  t572 = (v11234 * v11201)
  t573 = (v11241 ^ v11199)
  t574 = (v11252 * v11245)
  t575 = (v11258 ^ v11254)
  t576 = (v11267 * v11245)
  t577 = (v11273 ^ v11269)
  t578 = (v11282 * v11245)
  t579 = (v11288 ^ v11284)
  t580 = (v11307 * v11197)
  t581 = extract<127:64>((zext<?>(v11307) * zext<?>(v11197)))
  t582 = extract<63:0>(bvudiv(concat(v11310, v11309), 0x0))
  t583 = extract<63:0>(bvurem(concat(v11310, v11309), 0x0))
  t584 = extract<63:56>(v2048)
  t585 = extract<55:48>(v2048)
  t586 = extract<47:40>(v2048)
  t587 = extract<39:32>(v2048)
  t588 = extract<31:24>(v2048)
  t589 = extract<23:16>(v2048)
  t590 = extract<15:8>(v2048)
  t591 = extract<63:56>(v2050)
  t592 = extract<55:48>(v2050)
  t593 = extract<47:40>(v2050)
  t594 = extract<39:32>(v2050)
  t595 = extract<31:24>(v2050)
  t596 = extract<23:16>(v2050)
  t597 = extract<15:8>(v2050)
  t598 = extract<63:56>(v2054)
  t599 = extract<55:48>(v2054)
  t600 = extract<47:40>(v2054)
  t601 = extract<39:32>(v2054)
  t602 = extract<31:24>(v2054)
  t603 = extract<23:16>(v2054)
  t604 = extract<15:8>(v2054)
  t605 = extract<63:56>(v2058)
  t606 = extract<55:48>(v2058)
  t607 = extract<47:40>(v2058)
  t608 = extract<39:32>(v2058)
  t609 = extract<31:24>(v2058)
  t610 = extract<23:16>(v2058)
  t611 = extract<15:8>(v2058)
  t612 = extract<63:56>(v2056)
  t613 = extract<55:48>(v2056)
  t614 = extract<47:40>(v2056)
  t615 = extract<39:32>(v2056)
  t616 = extract<31:24>(v2056)
  t617 = extract<23:16>(v2056)
  t618 = extract<15:8>(v2056)
  t619 = extract<63:56>(v2051)
  t620 = extract<55:48>(v2051)
  t621 = extract<47:40>(v2051)
  t622 = extract<39:32>(v2051)
  t623 = extract<31:24>(v2051)
  t624 = extract<23:16>(v2051)
  t625 = extract<15:8>(v2051)
  t626 = extract<63:56>(v2053)
  t627 = extract<55:48>(v2053)
  t628 = extract<47:40>(v2053)
  t629 = extract<39:32>(v2053)
  t630 = extract<31:24>(v2053)
  t631 = extract<23:16>(v2053)
  t632 = extract<15:8>(v2053)
  t633 = extract<63:56>(v2055)
  t634 = extract<55:48>(v2055)
  t635 = extract<47:40>(v2055)
  t636 = extract<39:32>(v2055)
  t637 = extract<31:24>(v2055)
  t638 = extract<23:16>(v2055)
  t639 = extract<15:8>(v2055)
  t640 = extract<63:56>(v2057)
  t641 = extract<55:48>(v2057)
  t642 = extract<47:40>(v2057)
  t643 = extract<39:32>(v2057)
  t644 = extract<31:24>(v2057)
  t645 = extract<23:16>(v2057)
  t646 = extract<15:8>(v2057)
  t647 = extract<63:56>(v2403)
  t648 = extract<55:48>(v2403)
  t649 = extract<47:40>(v2403)
  t650 = extract<39:32>(v2403)
  t651 = extract<31:24>(v2403)
  t652 = extract<23:16>(v2403)
  t653 = extract<15:8>(v2403)
  t654 = extract<63:56>(v2059)
  t655 = extract<55:48>(v2059)
  t656 = extract<47:40>(v2059)
  t657 = extract<39:32>(v2059)
  t658 = extract<31:24>(v2059)
  t659 = extract<23:16>(v2059)
  t660 = extract<15:8>(v2059)
  t661 = extract<63:56>(v2049)
  t662 = extract<55:48>(v2049)
  t663 = extract<47:40>(v2049)
  t664 = extract<39:32>(v2049)
  t665 = extract<31:24>(v2049)
  t666 = extract<23:16>(v2049)
  t667 = extract<15:8>(v2049)
  t668 = extract<63:56>(v2807)
  t669 = extract<55:48>(v2807)
  t670 = extract<47:40>(v2807)
  t671 = extract<39:32>(v2807)
  t672 = extract<31:24>(v2807)
  t673 = extract<23:16>(v2807)
  t674 = extract<15:8>(v2807)
  t675 = extract<63:56>(v3014)
  t676 = extract<55:48>(v3014)
  t677 = extract<47:40>(v3014)
  t678 = extract<39:32>(v3014)
  t679 = extract<31:24>(v3014)
  t680 = extract<23:16>(v3014)
  t681 = extract<15:8>(v3014)
  t682 = extract<63:56>(v3962)
  t683 = extract<55:48>(v3962)
  t684 = extract<47:40>(v3962)
  t685 = extract<39:32>(v3962)
  t686 = extract<31:24>(v3962)
  t687 = extract<23:16>(v3962)
  t688 = extract<15:8>(v3962)
  t689 = extract<63:56>(v3977)
  t690 = extract<55:48>(v3977)
  t691 = extract<47:40>(v3977)
  t692 = extract<39:32>(v3977)
  t693 = extract<31:24>(v3977)
  t694 = extract<23:16>(v3977)
  t695 = extract<15:8>(v3977)
  t696 = extract<63:56>(v4164)
  t697 = extract<55:48>(v4164)
  t698 = extract<47:40>(v4164)
  t699 = extract<39:32>(v4164)
  t700 = extract<31:24>(v4164)
  t701 = extract<23:16>(v4164)
  t702 = extract<15:8>(v4164)
  t703 = extract<63:56>(v4412)
  t704 = extract<55:48>(v4412)
  t705 = extract<47:40>(v4412)
  t706 = extract<39:32>(v4412)
  t707 = extract<31:24>(v4412)
  t708 = extract<23:16>(v4412)
  t709 = extract<15:8>(v4412)
  t710 = (v4505 - v4512)
  t711 = (extract<31:0>(v4524) & extract<31:0>(v4454))
  t712 = extract<63:56>(v4527)
  t713 = extract<55:48>(v4527)
  t714 = extract<47:40>(v4527)
  t715 = extract<39:32>(v4527)
  t716 = extract<31:24>(v4526)
  t717 = extract<23:16>(v4526)
  t718 = extract<15:8>(v4526)
  t719 = extract<63:56>(v4563)
  t720 = extract<55:48>(v4563)
  t721 = extract<47:40>(v4563)
  t722 = extract<39:32>(v4563)
  t723 = extract<31:24>(v4563)
  t724 = extract<23:16>(v4563)
  t725 = extract<15:8>(v4563)
  t726 = (v4891 - v4898)
  t727 = (0x1 & ((v4814 == 1) ? 0x1 : 0x0))
  t728 = zext<?>(v4912)
  t729 = (extract<31:0>(v4910) & v4913)
  t730 = extract<63:56>(v4917)
  t731 = extract<55:48>(v4917)
  t732 = extract<47:40>(v4917)
  t733 = extract<39:32>(v4917)
  t734 = extract<31:24>(v4916)
  t735 = extract<23:16>(v4916)
  t736 = extract<15:8>(v4916)
  t737 = extract<63:56>(v4805)
  t738 = extract<55:48>(v4805)
  t739 = extract<47:40>(v4805)
  t740 = extract<39:32>(v4805)
  t741 = extract<31:24>(v4805)
  t742 = extract<23:16>(v4805)
  t743 = extract<15:8>(v4805)
  t744 = extract<63:56>(v5077)
  t745 = extract<55:48>(v5077)
  t746 = extract<47:40>(v5077)
  t747 = extract<39:32>(v5077)
  t748 = extract<31:24>(v5077)
  t749 = extract<23:16>(v5077)
  t750 = extract<15:8>(v5077)
  t751 = extract<63:56>(v5149)
  t752 = extract<55:48>(v5149)
  t753 = extract<47:40>(v5149)
  t754 = extract<39:32>(v5149)
  t755 = extract<31:24>(v5149)
  t756 = extract<23:16>(v5149)
  t757 = extract<15:8>(v5149)
  t758 = (v5336 - v5343)
  t759 = (extract<31:0>(v5360) & 0x1)
  t760 = (v5421 - v5428)
  t761 = (v5498 - v5505)
  t762 = (extract<31:0>(v5517) & extract<31:0>(v5445))
  t763 = (v5519 & v5402)
  t764 = extract<63:56>(v5644)
  t765 = extract<55:48>(v5644)
  t766 = extract<47:40>(v5644)
  t767 = extract<39:32>(v5644)
  t768 = extract<31:24>(v5644)
  t769 = extract<23:16>(v5644)
  t770 = extract<15:8>(v5644)
  t771 = extract<63:56>(v5528)
  t772 = extract<55:48>(v5528)
  t773 = extract<47:40>(v5528)
  t774 = extract<39:32>(v5528)
  t775 = extract<31:24>(v5527)
  t776 = extract<23:16>(v5527)
  t777 = extract<15:8>(v5527)
  t778 = extract<63:56>(v5764)
  t779 = extract<55:48>(v5764)
  t780 = extract<47:40>(v5764)
  t781 = extract<39:32>(v5764)
  t782 = extract<31:24>(v5764)
  t783 = extract<23:16>(v5764)
  t784 = extract<15:8>(v5764)
  t785 = extract<63:56>(v5879)
  t786 = extract<55:48>(v5879)
  t787 = extract<47:40>(v5879)
  t788 = extract<39:32>(v5879)
  t789 = extract<31:24>(v5879)
  t790 = extract<23:16>(v5879)
  t791 = extract<15:8>(v5879)
  t792 = extract<63:56>(v5914)
  t793 = extract<55:48>(v5914)
  t794 = extract<47:40>(v5914)
  t795 = extract<39:32>(v5914)
  t796 = extract<31:24>(v5914)
  t797 = extract<23:16>(v5914)
  t798 = extract<15:8>(v5914)
  t799 = extract<63:56>(v5949)
  t800 = extract<55:48>(v5949)
  t801 = extract<47:40>(v5949)
  t802 = extract<39:32>(v5949)
  t803 = extract<31:24>(v5949)
  t804 = extract<23:16>(v5949)
  t805 = extract<15:8>(v5949)
  t806 = extract<63:56>(v6051)
  t807 = extract<55:48>(v6051)
  t808 = extract<47:40>(v6051)
  t809 = extract<39:32>(v6051)
  t810 = extract<31:24>(v6051)
  t811 = extract<23:16>(v6051)
  t812 = extract<15:8>(v6051)
  t813 = extract<63:56>(v6041)
  t814 = extract<55:48>(v6041)
  t815 = extract<47:40>(v6041)
  t816 = extract<39:32>(v6041)
  t817 = extract<31:24>(v6041)
  t818 = extract<23:16>(v6041)
  t819 = extract<15:8>(v6041)
  t820 = extract<63:56>(v6193)
  t821 = extract<55:48>(v6193)
  t822 = extract<47:40>(v6193)
  t823 = extract<39:32>(v6193)
  t824 = extract<31:24>(v6193)
  t825 = extract<23:16>(v6193)
  t826 = extract<15:8>(v6193)
  t827 = extract<63:56>(v6357)
  t828 = extract<55:48>(v6357)
  t829 = extract<47:40>(v6357)
  t830 = extract<39:32>(v6357)
  t831 = extract<31:24>(v6357)
  t832 = extract<23:16>(v6357)
  t833 = extract<15:8>(v6357)
  t834 = extract<63:56>(v6422)
  t835 = extract<55:48>(v6422)
  t836 = extract<47:40>(v6422)
  t837 = extract<39:32>(v6422)
  t838 = extract<31:24>(v6422)
  t839 = extract<23:16>(v6422)
  t840 = extract<15:8>(v6422)
  t841 = extract<63:56>(v6454)
  t842 = extract<55:48>(v6454)
  t843 = extract<47:40>(v6454)
  t844 = extract<39:32>(v6454)
  t845 = extract<31:24>(v6454)
  t846 = extract<23:16>(v6454)
  t847 = extract<15:8>(v6454)
  t848 = extract<63:56>(v6625)
  t849 = extract<55:48>(v6625)
  t850 = extract<47:40>(v6625)
  t851 = extract<39:32>(v6625)
  t852 = extract<31:24>(v6625)
  t853 = extract<23:16>(v6625)
  t854 = extract<15:8>(v6625)
  t855 = extract<63:56>(v6646)
  t856 = extract<55:48>(v6646)
  t857 = extract<47:40>(v6646)
  t858 = extract<39:32>(v6646)
  t859 = extract<31:24>(v6646)
  t860 = extract<23:16>(v6646)
  t861 = extract<15:8>(v6646)
  t862 = extract<63:56>(v6573)
  t863 = extract<55:48>(v6573)
  t864 = extract<47:40>(v6573)
  t865 = extract<39:32>(v6573)
  t866 = extract<31:24>(v6573)
  t867 = extract<23:16>(v6573)
  t868 = extract<15:8>(v6573)
  t869 = (v6713 - v7079)
  t870 = extract<63:56>(v7023)
  t871 = extract<55:48>(v7023)
  t872 = extract<47:40>(v7023)
  t873 = extract<39:32>(v7023)
  t874 = extract<31:24>(v7023)
  t875 = extract<23:16>(v7023)
  t876 = extract<15:8>(v7023)
  t877 = (v6713 - v7190)
  t878 = ((v7194 == 1) ? 0x1 : 0x0)
  t879 = (v6713 - v7204)
  t880 = extract<63:56>(v7381)
  t881 = extract<55:48>(v7381)
  t882 = extract<47:40>(v7381)
  t883 = extract<39:32>(v7381)
  t884 = extract<31:24>(v7381)
  t885 = extract<23:16>(v7381)
  t886 = extract<15:8>(v7381)
  t887 = extract<63:56>(v7684)
  t888 = extract<55:48>(v7684)
  t889 = extract<47:40>(v7684)
  t890 = extract<39:32>(v7684)
  t891 = extract<31:24>(v7684)
  t892 = extract<23:16>(v7684)
  t893 = extract<15:8>(v7684)
  t894 = extract<63:56>(v6713)
  t895 = extract<55:48>(v6713)
  t896 = extract<47:40>(v6713)
  t897 = extract<39:32>(v6713)
  t898 = extract<31:24>(v6713)
  t899 = extract<23:16>(v6713)
  t900 = extract<15:8>(v6713)
  t901 = extract<63:56>(v8241)
  t902 = extract<55:48>(v8241)
  t903 = extract<47:40>(v8241)
  t904 = extract<39:32>(v8241)
  t905 = extract<31:24>(v8241)
  t906 = extract<23:16>(v8241)
  t907 = extract<15:8>(v8241)
  t908 = extract<63:56>(v8283)
  t909 = extract<55:48>(v8283)
  t910 = extract<47:40>(v8283)
  t911 = extract<39:32>(v8283)
  t912 = extract<31:24>(v8283)
  t913 = extract<23:16>(v8283)
  t914 = extract<15:8>(v8283)
  t915 = extract<63:56>(v8296)
  t916 = extract<55:48>(v8296)
  t917 = extract<47:40>(v8296)
  t918 = extract<39:32>(v8296)
  t919 = extract<31:24>(v8296)
  t920 = extract<23:16>(v8296)
  t921 = extract<15:8>(v8296)
  t922 = extract<63:56>(v8309)
  t923 = extract<55:48>(v8309)
  t924 = extract<47:40>(v8309)
  t925 = extract<39:32>(v8309)
  t926 = extract<31:24>(v8309)
  t927 = extract<23:16>(v8309)
  t928 = extract<15:8>(v8309)
  t929 = extract<63:56>(v8322)
  t930 = extract<55:48>(v8322)
  t931 = extract<47:40>(v8322)
  t932 = extract<39:32>(v8322)
  t933 = extract<31:24>(v8322)
  t934 = extract<23:16>(v8322)
  t935 = extract<15:8>(v8322)
  t936 = extract<63:56>(v8350)
  t937 = extract<55:48>(v8350)
  t938 = extract<47:40>(v8350)
  t939 = extract<39:32>(v8350)
  t940 = extract<31:24>(v8350)
  t941 = extract<23:16>(v8350)
  t942 = extract<15:8>(v8350)
  t943 = extract<63:56>(v7995)
  t944 = extract<55:48>(v7995)
  t945 = extract<47:40>(v7995)
  t946 = extract<39:32>(v7995)
  t947 = extract<31:24>(v7995)
  t948 = extract<23:16>(v7995)
  t949 = extract<15:8>(v7995)
  t950 = (v8459 - v8466)
  t951 = (extract<31:0>(v8483) & extract<31:0>(v8393))
  t952 = extract<63:56>(v8526)
  t953 = extract<55:48>(v8526)
  t954 = extract<47:40>(v8526)
  t955 = extract<39:32>(v8526)
  t956 = extract<31:24>(v8525)
  t957 = extract<23:16>(v8525)
  t958 = extract<15:8>(v8525)
  t959 = extract<31:0>(v8868)
  t960 = (v8870 & extract<31:0>(v8873))
  t961 = extract<63:56>(v8876)
  t962 = extract<55:48>(v8876)
  t963 = extract<47:40>(v8876)
  t964 = extract<39:32>(v8876)
  t965 = extract<31:24>(v8875)
  t966 = extract<23:16>(v8875)
  t967 = extract<15:8>(v8875)
  t968 = (extract<31:0>(v8922) & extract<31:0>(v8873))
  t969 = extract<63:56>(v8963)
  t970 = extract<55:48>(v8963)
  t971 = extract<47:40>(v8963)
  t972 = extract<39:32>(v8963)
  t973 = extract<31:24>(v8962)
  t974 = extract<23:16>(v8962)
  t975 = extract<15:8>(v8962)
  t976 = extract<63:56>(v8992)
  t977 = extract<55:48>(v8992)
  t978 = extract<47:40>(v8992)
  t979 = extract<39:32>(v8992)
  t980 = extract<31:24>(v8992)
  t981 = extract<23:16>(v8992)
  t982 = extract<15:8>(v8992)
  t983 = extract<63:56>(v9054)
  t984 = extract<55:48>(v9054)
  t985 = extract<47:40>(v9054)
  t986 = extract<39:32>(v9054)
  t987 = extract<31:24>(v9054)
  t988 = extract<23:16>(v9054)
  t989 = extract<15:8>(v9054)
  t990 = (extract<7:0>(v8868) & (((~(v7215) & ~(v7219)) == 1) ? 0x1 : 0x0))
  t991 = zext<?>(v9085)
  t992 = extract<63:56>(v9087)
  t993 = extract<55:48>(v9087)
  t994 = extract<47:40>(v9087)
  t995 = extract<39:32>(v9087)
  t996 = extract<31:24>(v9086)
  t997 = extract<23:16>(v9086)
  t998 = extract<15:8>(v9086)
  t999 = extract<31:0>(v9307)
  t1000 = (v9403 - v9410)
  t1001 = (((v9341 == 1) ? 0x1 : 0x0) & (((~(v7215) & ~(v7219)) == 1) ? 0x1 : 0x0))
  t1002 = zext<?>(v9424)
  t1003 = (extract<31:0>(v9422) & v9425)
  t1004 = extract<31:0>(v9584)
  t1005 = extract<63:56>(v9619)
  t1006 = extract<55:48>(v9619)
  t1007 = extract<47:40>(v9619)
  t1008 = extract<39:32>(v9619)
  t1009 = extract<31:24>(v9619)
  t1010 = extract<23:16>(v9619)
  t1011 = extract<15:8>(v9619)
  t1012 = extract<63:56>(v9669)
  t1013 = extract<55:48>(v9669)
  t1014 = extract<47:40>(v9669)
  t1015 = extract<39:32>(v9669)
  t1016 = extract<31:24>(v9669)
  t1017 = extract<23:16>(v9669)
  t1018 = extract<15:8>(v9669)
  t1019 = extract<63:56>(v9756)
  t1020 = extract<55:48>(v9756)
  t1021 = extract<47:40>(v9756)
  t1022 = extract<39:32>(v9756)
  t1023 = extract<31:24>(v9428)
  t1024 = extract<23:16>(v9428)
  t1025 = extract<15:8>(v9428)
  t1026 = extract<63:56>(v9778)
  t1027 = extract<55:48>(v9778)
  t1028 = extract<47:40>(v9778)
  t1029 = extract<39:32>(v9778)
  t1030 = extract<31:24>(v9778)
  t1031 = extract<23:16>(v9778)
  t1032 = extract<15:8>(v9778)
  t1033 = extract<63:56>(v9898)
  t1034 = extract<55:48>(v9898)
  t1035 = extract<47:40>(v9898)
  t1036 = extract<39:32>(v9898)
  t1037 = extract<31:24>(v9898)
  t1038 = extract<23:16>(v9898)
  t1039 = extract<15:8>(v9898)
  t1040 = extract<63:56>(v10032)
  t1041 = extract<55:48>(v10032)
  t1042 = extract<47:40>(v10032)
  t1043 = extract<39:32>(v10032)
  t1044 = extract<31:24>(v10032)
  t1045 = extract<23:16>(v10032)
  t1046 = extract<15:8>(v10032)
  t1047 = extract<63:56>(v10228)
  t1048 = extract<55:48>(v10228)
  t1049 = extract<47:40>(v10228)
  t1050 = extract<39:32>(v10228)
  t1051 = extract<31:24>(v10228)
  t1052 = extract<23:16>(v10228)
  t1053 = extract<15:8>(v10228)
  t1054 = (0x1 | ((v7194 == 1) ? 0x1 : 0x0))
  t1055 = zext<?>(v10269)
  t1056 = extract<63:56>(v10286)
  t1057 = extract<55:48>(v10286)
  t1058 = extract<47:40>(v10286)
  t1059 = extract<39:32>(v10286)
  t1060 = extract<31:24>(v10286)
  t1061 = extract<23:16>(v10286)
  t1062 = extract<15:8>(v10286)
  t1063 = extract<63:56>(v10459)
  t1064 = extract<55:48>(v10459)
  t1065 = extract<47:40>(v10459)
  t1066 = extract<39:32>(v10459)
  t1067 = extract<31:24>(v10459)
  t1068 = extract<23:16>(v10459)
  t1069 = extract<15:8>(v10459)
  t1070 = extract<63:56>(v10616)
  t1071 = extract<55:48>(v10616)
  t1072 = extract<47:40>(v10616)
  t1073 = extract<39:32>(v10616)
  t1074 = extract<31:24>(v10616)
  t1075 = extract<23:16>(v10616)
  t1076 = extract<15:8>(v10616)
  t1077 = extract<63:56>(v10635)
  t1078 = extract<55:48>(v10635)
  t1079 = extract<47:40>(v10635)
  t1080 = extract<39:32>(v10635)
  t1081 = extract<31:24>(v10635)
  t1082 = extract<23:16>(v10635)
  t1083 = extract<15:8>(v10635)
  t1084 = extract<63:56>(v10898)
  t1085 = extract<55:48>(v10898)
  t1086 = extract<47:40>(v10898)
  t1087 = extract<39:32>(v10898)
  t1088 = extract<31:24>(v10898)
  t1089 = extract<23:16>(v10898)
  t1090 = extract<15:8>(v10898)
  t1091 = extract<63:56>(v10906)
  t1092 = extract<55:48>(v10906)
  t1093 = extract<47:40>(v10906)
  t1094 = extract<39:32>(v10906)
  t1095 = extract<31:24>(v10906)
  t1096 = extract<23:16>(v10906)
  t1097 = extract<15:8>(v10906)
  t1098 = extract<63:56>(v10938)
  t1099 = extract<55:48>(v10938)
  t1100 = extract<47:40>(v10938)
  t1101 = extract<39:32>(v10938)
  t1102 = extract<31:24>(v10938)
  t1103 = extract<23:16>(v10938)
  t1104 = extract<15:8>(v10938)
  t1105 = extract<63:56>(v10936)
  t1106 = extract<55:48>(v10936)
  t1107 = extract<47:40>(v10936)
  t1108 = extract<39:32>(v10936)
  t1109 = extract<31:24>(v10936)
  t1110 = extract<23:16>(v10936)
  t1111 = extract<15:8>(v10936)
  t1112 = extract<63:56>(v11020)
  t1113 = extract<55:48>(v11020)
  t1114 = extract<47:40>(v11020)
  t1115 = extract<39:32>(v11020)
  t1116 = extract<31:24>(v11020)
  t1117 = extract<23:16>(v11020)
  t1118 = extract<15:8>(v11020)
  t1119 = extract<63:56>(v11057)
  t1120 = extract<55:48>(v11057)
  t1121 = extract<47:40>(v11057)
  t1122 = extract<39:32>(v11057)
  t1123 = extract<31:24>(v11057)
  t1124 = extract<23:16>(v11057)
  t1125 = extract<15:8>(v11057)
  t1126 = extract<63:56>(v11070)
  t1127 = extract<55:48>(v11070)
  t1128 = extract<47:40>(v11070)
  t1129 = extract<39:32>(v11070)
  t1130 = extract<31:24>(v11070)
  t1131 = extract<23:16>(v11070)
  t1132 = extract<15:8>(v11070)
  t1133 = (v11275 & v11260)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424a3285: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dcc6f3: mov rbp, rsp
    rbp = v2770;

    // 0x141dcc6fd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141dcc709: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dcc711: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x141dcc71d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141dcc737: mov rsi, rcx
    rsi = v2833;

    // 0x141dcc78e: sub rdx, r10
    rdx = v2932;

    // 0x141dcc79e: imul rcx, rsi
    rcx = v2950;

    // 0x141dcc7b5: mov r9, rsi
    r9 = v2979;

    // 0x141dcc7cd: add rdx, r11
    rdx = t1;

    // 0x141dcc7d7: sub rdx, rax
    rdx = t2;

    // 0x141dcc7da: sub rdx, r10
    rdx = v3033;

    // 0x141dcc7dd: sub rdx, rcx
    rdx = t3;

    // 0x141dcc7ea: add rsi, rdx
    rsi = t4;

    // 0x141dcc7ed: add r10, rax
    r10 = v2853;

    // 0x141dcc7f0: imul rsi, r9
    rsi = v3059;

    // 0x141dcc7f7: add r10, rsi
    r10 = t5;

    // 0x141dcc80d: mov r9, rdi
    r9 = v2805;

    // 0x141dcc840: mov rcx, r9
    rcx = v3106;

    // 0x141dcc8a5: mov rax, r9
    rax = v3106;

    // 0x141dcc93c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3575;

    // 0x141dcc941: add rdx, r9
    rdx = v3559;

    // 0x141dcc957: imul rdx, qword ptr [rbp - 8]
    rdx = v3595;

    // 0x141dcc969: mov r12, qword ptr [rbp - 0x50]
    r12 = v2820;

    // 0x141dcc970: mov r13, qword ptr [rbp - 0x10]
    r13 = v2807;

    // 0x141dcc97b: sub r13, r15
    r13 = t6;

    // 0x141dcc97e: add rax, r13
    rax = t7;

    // 0x141dcc98b: add r8, rax
    r8 = t8;

    // 0x141dcc998: mov rsi, r9
    rsi = v3106;

    // 0x141dcc99b: mov rbx, r9
    rbx = v3106;

    // 0x141dcc99e: xor rsi, rax
    rsi = v3674;

    // 0x141dcc9a5: mov rcx, rsi
    rcx = v3687;

    // 0x141dcc9ac: mov rdx, rsi
    rdx = v3687;

    // 0x141dcc9c3: xor r9, rdi
    r9 = v3723;

    // 0x141dcc9ca: mov rcx, r9
    rcx = v3732;

    // 0x141dcc9d1: mov rsi, r9
    rsi = v3732;

    // 0x141dcc9f3: mov rdi, rbx
    rdi = v3678;

    // 0x141dcc9fd: xor rdi, rax
    rdi = v3783;

    // 0x141dcca04: mov rcx, rdi
    rcx = v3805;

    // 0x141dcca0b: mov r9, rdi
    r9 = v3805;

    // 0x141dcca46: or rax, rcx
    rax = v3836;

    // 0x141dcca57: mov r9, rbx
    r9 = v3678;

    // 0x141dcca5a: xor r9, rdi
    r9 = v3907;

    // 0x141dcca61: mov rcx, r9
    rcx = v3918;

    // 0x141dcca68: mov rbx, r9
    rbx = v3918;

    // 0x141dcca72: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x141dcca76: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141dcca7d: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141dcca85: mov r14, qword ptr [rax + 0x88]
    r14 = v2058;

    // 0x141dcca8c: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x141dccad0: add rcx, r13
    rcx = t9;

    // 0x141dccadd: add rsi, rcx
    rsi = t10;

    // 0x141dccae4: imul r8, rax
    r8 = v3666;

    // 0x141dccae8: add r8, r15
    r8 = t11;

    // 0x141dccaeb: imul rsi, rax
    rsi = v4066;

    // 0x141dccaef: add rsi, r15
    rsi = t12;

    // 0x141dccafc: mov r11, r14
    r11 = v3975;

    // 0x141dccaff: mov r9, r14
    r9 = v3975;

    // 0x141dccb02: xor r9, rdi
    r9 = t13;

    // 0x141dccb05: imul r9, rdi
    r9 = t14;

    // 0x141dccb09: mov rcx, r9
    rcx = v4122;

    // 0x141dccb0c: shr rcx, 0x3c
    rcx = t15;

    // 0x141dccb10: mov rax, r9
    rax = v4122;

    // 0x141dccb13: shr rax, 0x20
    rax = t16;

    // 0x141dccb17: shr rax, cl
    rax = t17;

    // 0x141dccb1a: xor rax, r9
    rax = t18;

    // 0x141dccb1d: mov r14, rax
    r14 = v4151;

    // 0x141dccb2a: mov r10, r11
    r10 = v4111;

    // 0x141dccb2d: mov rax, r11
    rax = v4111;

    // 0x141dccb30: xor r10, r9
    r10 = t19;

    // 0x141dccb33: imul r10, r9
    r10 = t20;

    // 0x141dccb37: mov rcx, r10
    rcx = v4173;

    // 0x141dccb3a: shr rcx, 0x3c
    rcx = t21;

    // 0x141dccb3e: mov r11, r10
    r11 = v4173;

    // 0x141dccb41: shr r11, 0x20
    r11 = t22;

    // 0x141dccb45: shr r11, cl
    r11 = t23;

    // 0x141dccb48: imul r14, rdi
    r14 = t24;

    // 0x141dccb4c: xor r11, r10
    r11 = t25;

    // 0x141dccb4f: imul r11, r9
    r11 = t26;

    // 0x141dccb5d: mov r9, rax
    r9 = v4164;

    // 0x141dccb60: xor r9, rdi
    r9 = t27;

    // 0x141dccb63: imul r9, rdi
    r9 = t28;

    // 0x141dccb67: mov rcx, r9
    rcx = v4228;

    // 0x141dccb6a: shr rcx, 0x3c
    rcx = t29;

    // 0x141dccb6e: mov r10, r9
    r10 = v4228;

    // 0x141dccb71: shr r10, 0x20
    r10 = t30;

    // 0x141dccb75: shr r10, cl
    r10 = t31;

    // 0x141dccb78: xor r10, r9
    r10 = t32;

    // 0x141dccb7b: imul r10, rdi
    r10 = t33;

    // 0x141dccb7f: xor r10, r11
    r10 = t34;

    // 0x141dccb8c: xor rbx, r10
    rbx = t35;

    // 0x141dccb99: mov r9, rax
    r9 = v4164;

    // 0x141dccb9c: mov r15, rax
    r15 = v4164;

    // 0x141dccba3: xor r9, rdi
    r9 = t36;

    // 0x141dccba6: imul r9, rdi
    r9 = t37;

    // 0x141dccbaa: mov rcx, r9
    rcx = v4308;

    // 0x141dccbad: shr rcx, 0x3c
    rcx = t38;

    // 0x141dccbb1: mov r10, r9
    r10 = v4308;

    // 0x141dccbb4: shr r10, 0x20
    r10 = t39;

    // 0x141dccbb8: shr r10, cl
    r10 = t40;

    // 0x141dccbbb: xor r10, r9
    r10 = t41;

    // 0x141dccbbe: imul r10, rdi
    r10 = t42;

    // 0x141dccbc2: xor r10, r11
    r10 = t43;

    // 0x141dccbcf: xor rcx, r10
    rcx = t44;

    // 0x141dccbd2: mov rdi, qword ptr [rbp - 8]
    rdi = v2979;

    // 0x141dccbd6: imul r8, rdi
    r8 = v4089;

    // 0x141dccbda: mov rax, r12
    rax = v3635;

    // 0x141dccbe8: imul rsi, rdi
    rsi = v4101;

    // 0x141dccbee: mov rdx, r12
    rdx = v3635;

    // 0x141dccbfd: xor r14, r11
    r14 = t45;

    // 0x141dccc11: add r9, r14
    r9 = t46;

    // 0x141dccc17: or rcx, rbx
    rcx = t47;

    // 0x141dccc1a: sete r14b
    r14 = t48;

    // 0x141dccc28: xor r15, rbx
    r15 = t49;

    // 0x141dccc2b: imul r15, rbx
    r15 = t50;

    // 0x141dccc2f: mov rcx, r15
    rcx = v4465;

    // 0x141dccc32: shr rcx, 0x3c
    rcx = t51;

    // 0x141dccc36: mov r12, r15
    r12 = v4465;

    // 0x141dccc39: shr r12, 0x20
    r12 = t52;

    // 0x141dccc3d: shr r12, cl
    r12 = t53;

    // 0x141dccc40: xor r12, r15
    r12 = t54;

    // 0x141dccc43: imul r12, rbx
    r12 = t55;

    // 0x141dccc47: xor r12, r11
    r12 = t56;

    // 0x141dccc5c: sete al
    rax = t57;

    // 0x141dccc5f: and eax, r14d
    rax = t58;

    // 0x141dccc66: imul r9, rax
    r9 = t59;

    // 0x141dccc74: sub rax, r9
    rax = t60;

    // 0x141dccc7f: add rax, r9
    rax = v4545;

    // 0x141dccc90: mov rax, qword ptr [rbp - 0x68]
    rax = v3977;

    // 0x141dccc94: mov rbx, rax
    rbx = v4584;

    // 0x141dccc97: xor rbx, r9
    rbx = t61;

    // 0x141dccc9a: imul rbx, r9
    rbx = t62;

    // 0x141dccc9e: mov rcx, rbx
    rcx = v4595;

    // 0x141dccca1: shr rcx, 0x3c
    rcx = t63;

    // 0x141dccca5: mov r11, rbx
    r11 = v4595;

    // 0x141dccca8: shr r11, 0x20
    r11 = t64;

    // 0x141dcccac: shr r11, cl
    r11 = t65;

    // 0x141dcccb9: mov r12, rax
    r12 = v4584;

    // 0x141dcccbc: xor r12, r15
    r12 = t66;

    // 0x141dcccbf: imul r12, r15
    r12 = t67;

    // 0x141dcccc3: mov rcx, r12
    rcx = v4635;

    // 0x141dcccc6: shr rcx, 0x3c
    rcx = t68;

    // 0x141dcccca: mov r13, r12
    r13 = v4635;

    // 0x141dccccd: shr r13, 0x20
    r13 = t69;

    // 0x141dcccd1: shr r13, cl
    r13 = t70;

    // 0x141dcccd4: xor r11, rbx
    r11 = t71;

    // 0x141dcccd7: imul r11, r9
    r11 = t72;

    // 0x141dcccdb: xor r13, r12
    r13 = t73;

    // 0x141dcccde: imul r13, r15
    r13 = t74;

    // 0x141dccce2: xor r13, r11
    r13 = t75;

    // 0x141dcccef: xor r9, r13
    r9 = t76;

    // 0x141dcccfc: mov r15, rax
    r15 = v4584;

    // 0x141dcccff: xor r15, rbx
    r15 = t77;

    // 0x141dccd02: imul r15, rbx
    r15 = t78;

    // 0x141dccd06: mov rcx, r15
    rcx = v4713;

    // 0x141dccd09: shr rcx, 0x3c
    rcx = t79;

    // 0x141dccd0d: mov r12, r15
    r12 = v4713;

    // 0x141dccd10: shr r12, 0x20
    r12 = t80;

    // 0x141dccd14: shr r12, cl
    r12 = t81;

    // 0x141dccd17: xor r12, r15
    r12 = t82;

    // 0x141dccd1a: imul r12, rbx
    r12 = t83;

    // 0x141dccd1e: xor r12, r11
    r12 = t84;

    // 0x141dccd2b: xor rcx, r12
    rcx = t85;

    // 0x141dccd2e: mov r15, rdx
    r15 = v4395;

    // 0x141dccd34: mov r14, qword ptr [rbp - 0x20]
    r14 = v2902;

    // 0x141dccd4c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4563;

    // 0x141dccd50: sub r12, rdx
    r12 = t86;

    // 0x141dccd53: imul r12, rbx
    r12 = v4797;

    // 0x141dccd57: or rcx, r9
    rcx = t87;

    // 0x141dccd62: sete bl
    rbx = t88;

    // 0x141dccd6f: mov r9, rax
    r9 = v4584;

    // 0x141dccd72: xor r9, r8
    r9 = t89;

    // 0x141dccd75: imul r9, r8
    r9 = t90;

    // 0x141dccd79: mov rcx, r9
    rcx = v4835;

    // 0x141dccd7c: shr rcx, 0x3c
    rcx = t91;

    // 0x141dccd80: mov r10, r9
    r10 = v4835;

    // 0x141dccd83: shr r10, 0x20
    r10 = t92;

    // 0x141dccd87: shr r10, cl
    r10 = t93;

    // 0x141dccd8e: xor r10, r9
    r10 = t94;

    // 0x141dccd91: imul r10, r8
    r10 = t95;

    // 0x141dccd95: mov rsi, r14
    rsi = v4773;

    // 0x141dccd98: and sil, bl
    rsi = t96;

    // 0x141dccd9b: xor r10, r11
    r10 = t97;

    // 0x141dccdb0: sete dil
    rdi = t98;

    // 0x141dccdb4: movzx ecx, sil
    rcx = t99;

    // 0x141dccdb8: and edi, ecx
    rdi = t100;

    // 0x141dccdba: mov r9, rdi
    r9 = v4917;

    // 0x141dccdcb: xor rax, rdi
    rax = t101;

    // 0x141dccdce: imul rax, rdi
    rax = t102;

    // 0x141dccdd2: mov rcx, rax
    rcx = v4946;

    // 0x141dccdd5: shr rcx, 0x3c
    rcx = t103;

    // 0x141dccdd9: mov rsi, rax
    rsi = v4946;

    // 0x141dccddc: shr rsi, 0x20
    rsi = t104;

    // 0x141dccde0: shr rsi, cl
    rsi = t105;

    // 0x141dccde3: xor rsi, rax
    rsi = t106;

    // 0x141dccde6: imul rsi, rdi
    rsi = t107;

    // 0x141dccdea: xor rsi, r11
    rsi = t108;

    // 0x141dccded: sub rsi, rdx
    rsi = t109;

    // 0x141dccdf0: sub rsi, r12
    rsi = t110;

    // 0x141dccdfd: mov r8, qword ptr [rbp - 0x88]
    r8 = v3678;

    // 0x141dcce04: xor r8, rdi
    r8 = v5009;

    // 0x141dcce0b: mov rcx, r8
    rcx = v5020;

    // 0x141dcce12: mov r11, r8
    r11 = v5020;

    // 0x141dcce26: add rbx, rsi
    rbx = t111;

    // 0x141dcce34: imul rbx, r9
    rbx = t112;

    // 0x141dcce38: mov r8, qword ptr [rbp - 8]
    r8 = v2979;

    // 0x141dcce46: lea r14, [r12 + rbx]
    r14 = t113;

    // 0x141dcce4e: mov rax, rdx
    rax = v4795;

    // 0x141dcce51: add r14, rdx
    r14 = t114;

    // 0x141dcce5e: sub rsi, r14
    rsi = t115;

    // 0x141dcce68: imul rsi, rcx
    rsi = v5128;

    // 0x141dcce73: mov rdx, r11
    rdx = v5070;

    // 0x141dcce76: sub rdx, rax
    rdx = t116;

    // 0x141dcce79: sub rdx, r12
    rdx = t117;

    // 0x141dcce7c: sub rdx, rbx
    rdx = t118;

    // 0x141dcce7f: sub rdx, rsi
    rdx = t119;

    // 0x141dcce8c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4164;

    // 0x141dcce90: mov r15, r9
    r15 = v5200;

    // 0x141dcce93: xor r15, rdi
    r15 = t120;

    // 0x141dcce96: imul r15, rdi
    r15 = t121;

    // 0x141dcce9a: mov rcx, r15
    rcx = v5211;

    // 0x141dcce9d: shr rcx, 0x3c
    rcx = t122;

    // 0x141dccea1: mov rsi, r15
    rsi = v5211;

    // 0x141dccea4: shr rsi, 0x20
    rsi = t123;

    // 0x141dccea8: shr rsi, cl
    rsi = t124;

    // 0x141dcceb5: add r12, rdx
    r12 = t125;

    // 0x141dcceb8: xor rsi, r15
    rsi = t126;

    // 0x141dccebb: imul rsi, rdi
    rsi = t127;

    // 0x141dccec9: mov rdi, r9
    rdi = v5200;

    // 0x141dccecc: xor rdi, rdx
    rdi = t128;

    // 0x141dccecf: imul rdi, rdx
    rdi = t129;

    // 0x141dcced3: mov rcx, rdi
    rcx = v5272;

    // 0x141dcced6: shr rcx, 0x3c
    rcx = t130;

    // 0x141dcceda: mov r15, rdi
    r15 = v5272;

    // 0x141dccedd: shr r15, 0x20
    r15 = t131;

    // 0x141dccee1: shr r15, cl
    r15 = t132;

    // 0x141dccee4: xor r15, rdi
    r15 = t133;

    // 0x141dccee7: imul r15, rdx
    r15 = t134;

    // 0x141dcceeb: mov rax, qword ptr [rbp - 0x10]
    rax = v4040;

    // 0x141dccef6: imul r12, rax
    r12 = v5242;

    // 0x141dccefa: xor r15, rsi
    r15 = t135;

    // 0x141dccf0c: sete dl
    rdx = t136;

    // 0x141dccf19: mov r15, r9
    r15 = v5200;

    // 0x141dccf1c: xor r15, rdi
    r15 = t137;

    // 0x141dccf1f: imul r15, rdi
    r15 = t138;

    // 0x141dccf23: mov rcx, r15
    rcx = v5373;

    // 0x141dccf26: shr rcx, 0x3c
    rcx = t139;

    // 0x141dccf2a: mov r13, r15
    r13 = v5373;

    // 0x141dccf2d: shr r13, 0x20
    r13 = t140;

    // 0x141dccf31: shr r13, cl
    r13 = t141;

    // 0x141dccf34: and edx, r8d
    rdx = t142;

    // 0x141dccf37: xor r13, r15
    r13 = t143;

    // 0x141dccf3a: imul r13, rdi
    r13 = t144;

    // 0x141dccf3e: xor r13, rsi
    r13 = t145;

    // 0x141dccf50: sete dil
    rdi = t146;

    // 0x141dccf5e: mov rax, r9
    rax = v5200;

    // 0x141dccf61: xor rax, r15
    rax = t147;

    // 0x141dccf64: imul rax, r15
    rax = t148;

    // 0x141dccf68: mov rcx, rax
    rcx = v5458;

    // 0x141dccf6b: shr rcx, 0x3c
    rcx = t149;

    // 0x141dccf6f: mov r13, rax
    r13 = v5458;

    // 0x141dccf72: shr r13, 0x20
    r13 = t150;

    // 0x141dccf76: shr r13, cl
    r13 = t151;

    // 0x141dccf79: xor r13, rax
    r13 = t152;

    // 0x141dccf7c: imul r13, r15
    r13 = t153;

    // 0x141dccf80: xor r13, rsi
    r13 = t154;

    // 0x141dccf96: sete r13b
    r13 = t155;

    // 0x141dccf9a: and r13d, edi
    r13 = t156;

    // 0x141dccf9d: and r13d, edx
    r13 = t157;

    // 0x141dccfaa: mov rdi, r9
    rdi = v5200;

    // 0x141dccfad: xor rdi, rax
    rdi = t158;

    // 0x141dccfb0: imul rdi, rax
    rdi = t159;

    // 0x141dccfb4: mov rcx, rdi
    rcx = v5546;

    // 0x141dccfb7: shr rcx, 0x3c
    rcx = t160;

    // 0x141dccfbb: mov rdx, rdi
    rdx = v5546;

    // 0x141dccfbe: shr rdx, 0x20
    rdx = t161;

    // 0x141dccfc2: shr rdx, cl
    rdx = t162;

    // 0x141dccfc5: xor rdx, rdi
    rdx = t163;

    // 0x141dccfc8: imul rdx, rax
    rdx = t164;

    // 0x141dccfcc: xor rdx, rsi
    rdx = t165;

    // 0x141dccfcf: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141dccfd3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3949;

    // 0x141dccfe8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5136;

    // 0x141dccfec: imul rax, rbx
    rax = v5601;

    // 0x141dcd004: add rdi, rdx
    rdi = t166;

    // 0x141dcd00e: sub rdx, qword ptr [rbp - 0x18]
    rdx = t167;

    // 0x141dcd012: sub rdx, qword ptr [rbp - 0x40]
    rdx = t168;

    // 0x141dcd016: sub rdx, qword ptr [rbp - 0x28]
    rdx = t169;

    // 0x141dcd01a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5149;

    // 0x141dcd021: sub rdx, rsi
    rdx = t170;

    // 0x141dcd024: sub rdx, r12
    rdx = t171;

    // 0x141dcd031: add rax, rdx
    rax = t172;

    // 0x141dcd034: add r14, rcx
    r14 = t173;

    // 0x141dcd037: add r14, rsi
    r14 = t174;

    // 0x141dcd03a: add r14, r12
    r14 = t175;

    // 0x141dcd047: add rcx, r14
    rcx = t176;

    // 0x141dcd04a: imul rax, r13
    rax = t177;

    // 0x141dcd055: add rcx, rax
    rcx = t178;

    // 0x141dcd06a: mov rax, qword ptr [rbp - 0x48]
    rax = v3962;

    // 0x141dcd06e: sub rax, r14
    rax = t179;

    // 0x141dcd07b: add rdi, rax
    rdi = t180;

    // 0x141dcd081: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5314;

    // 0x141dcd085: imul r10, rdx
    r10 = v5812;

    // 0x141dcd093: imul r8, qword ptr [rbp - 0x70]
    r8 = t181;

    // 0x141dcd0a2: add rax, r8
    rax = t182;

    // 0x141dcd0a5: mov r11, qword ptr [rbp - 0x90]
    r11 = v2833;

    // 0x141dcd0b4: sub r8, rax
    r8 = v5828;

    // 0x141dcd0c1: add rax, r8
    rax = t183;

    // 0x141dcd0c4: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4775;

    // 0x141dcd0cb: imul rax, r15
    rax = v5869;

    // 0x141dcd0d3: sub r8, rax
    r8 = t184;

    // 0x141dcd0e0: add rax, r8
    rax = t185;

    // 0x141dcd0e3: mov r12, qword ptr [rbp - 0x20]
    r12 = v4917;

    // 0x141dcd0e7: imul rax, r12
    rax = t186;

    // 0x141dcd0ef: sub r8, rax
    r8 = t187;

    // 0x141dcd0fc: add rsi, r8
    rsi = t188;

    // 0x141dcd0ff: mov rcx, rbx
    rcx = v5609;

    // 0x141dcd102: imul rsi, rbx
    rsi = v5939;

    // 0x141dcd10a: sub r8, rsi
    r8 = t189;

    // 0x141dcd117: add rbx, r8
    rbx = t190;

    // 0x141dcd11a: mov rsi, rdx
    rsi = v5820;

    // 0x141dcd11d: imul rbx, rdx
    rbx = v5974;

    // 0x141dcd121: or rsi, r13
    rsi = t191;

    // 0x141dcd124: mov r13, r11
    r13 = v5842;

    // 0x141dcd127: or r13, rcx
    r13 = v5947;

    // 0x141dcd12d: mov rdx, r15
    rdx = v5877;

    // 0x141dcd130: or r13, r12
    r13 = t192;

    // 0x141dcd133: or r13, rsi
    r13 = t193;

    // 0x141dcd136: imul r13, rdi
    r13 = t194;

    // 0x141dcd147: add rdi, r13
    rdi = t195;

    // 0x141dcd14a: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x141dcd14e: mov rax, qword ptr [rbp - 8]
    rax = v5764;

    // 0x141dcd163: mov r9, qword ptr [rbp - 0x78]
    r9 = v3949;

    // 0x141dcd17c: mov r11, rcx
    r11 = v5947;

    // 0x141dcd182: or r14, r12
    r14 = t196;

    // 0x141dcd185: or r14, rsi
    r14 = t197;

    // 0x141dcd192: imul r13, r14
    r13 = t198;

    // 0x141dcd1a0: add r12, r13
    r12 = t199;

    // 0x141dcd1a3: mov rax, qword ptr [rbp - 0x88]
    rax = v3678;

    // 0x141dcd1b5: mov rcx, r15
    rcx = v6049;

    // 0x141dcd1d7: add r15, qword ptr [rbp - 0x68]
    r15 = v3977;

    // 0x141dcd1db: imul r15, r14
    r15 = t200;

    // 0x141dcd1df: add r15, r13
    r15 = v6189;

    // 0x141dcd1f6: sub r9, rdi
    r9 = v6077;

    // 0x141dcd206: imul r12, rdx
    r12 = v6232;

    // 0x141dcd20a: add r12, rdi
    r12 = v6240;

    // 0x141dcd20d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3014;

    // 0x141dcd214: sub rax, r12
    rax = t201;

    // 0x141dcd221: add r15, rax
    r15 = t202;

    // 0x141dcd224: imul r15, r11
    r15 = v6264;

    // 0x141dcd240: imul rdi, qword ptr [rbp - 0x70]
    rdi = t203;

    // 0x141dcd245: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141dcd249: add rdi, rax
    rdi = t204;

    // 0x141dcd252: sub rax, r15
    rax = t205;

    // 0x141dcd25f: add r13, rax
    r13 = t206;

    // 0x141dcd262: imul r13, rsi
    r13 = t207;

    // 0x141dcd266: add r15, r12
    r15 = t208;

    // 0x141dcd273: add rax, r15
    rax = t209;

    // 0x141dcd276: add rax, r13
    rax = t210;

    // 0x141dcd279: mov r12, rcx
    r12 = v6165;

    // 0x141dcd283: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5644;

    // 0x141dcd28a: sub rcx, r10
    rcx = t211;

    // 0x141dcd297: add rax, rcx
    rax = t212;

    // 0x141dcd2ab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5528;

    // 0x141dcd2b2: imul rax, rdx
    rax = t213;

    // 0x141dcd2b6: add rcx, rax
    rcx = t214;

    // 0x141dcd2d3: add r14, qword ptr [rbp - 0xb8]
    r14 = t215;

    // 0x141dcd2e2: sub r8, rbx
    r8 = t216;

    // 0x141dcd2ef: add rax, r8
    rax = t217;

    // 0x141dcd2f2: imul rax, rdx
    rax = t218;

    // 0x141dcd2f6: add rdi, qword ptr [rbp - 0x18]
    rdi = v6293;

    // 0x141dcd2fa: add rdi, qword ptr [rbp - 0x48]
    rdi = t219;

    // 0x141dcd2fe: add rdi, qword ptr [rbp - 0x40]
    rdi = t220;

    // 0x141dcd302: add rdi, qword ptr [rbp - 0x28]
    rdi = t221;

    // 0x141dcd306: add rdi, rbx
    rdi = t222;

    // 0x141dcd309: add rdi, rax
    rdi = t223;

    // 0x141dcd316: add rax, rdi
    rax = t224;

    // 0x141dcd319: add rax, qword ptr [rbp - 8]
    rax = t225;

    // 0x141dcd324: pop rbp
    rbp = v2057;

    // 0x14043c97b: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v6422;

    // 0x14043c983: mov rax, qword ptr [r12 + 0x198]
    rax = v6357;

    // 0x1400520e8: mov rax, qword ptr [r12]
    rax = v6051;

    // 0x1400520f6: add rcx, rax
    rcx = t226;

    // 0x140052107: add rdx, rax
    rdx = t227;

    // 0x140052112: add rcx, qword ptr [r12 + 0xc0]
    rcx = t228;

    // 0x140052124: add rax, rcx
    rax = t229;

    // 0x142a07045: mov rbp, rsp
    rbp = v6685;

    // 0x142a0704f: mov r15, r12
    r15 = v6365;

    // 0x142a07052: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142a0705a: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v6590;

    // 0x142a07062: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v6646;

    // 0x142a07074: xor rbx, r14
    rbx = t230;

    // 0x142a0707e: mov rdi, r12
    rdi = v6724;

    // 0x142a07084: sub rdi, rbx
    rdi = t231;

    // 0x142a0709b: mov r9, rsi
    r9 = v6711;

    // 0x142a0709e: mov r10, rsi
    r10 = v6711;

    // 0x142a070a1: xor r9, r8
    r9 = v6746;

    // 0x142a070a8: mov rcx, r9
    rcx = v6759;

    // 0x142a070af: mov rsi, r9
    rsi = v6759;

    // 0x142a070b9: add rdx, rdi
    rdx = t232;

    // 0x142a070cd: mov r9, r10
    r9 = v6750;

    // 0x142a070d0: xor r9, rdi
    r9 = v6807;

    // 0x142a070d7: mov rcx, r9
    rcx = v6818;

    // 0x142a070de: mov r8, r9
    r8 = v6818;

    // 0x142a07109: mov r9, r10
    r9 = v6750;

    // 0x142a0710c: mov r13, r10
    r13 = v6750;

    // 0x142a07113: xor r9, rsi
    r9 = v6874;

    // 0x142a0711a: mov rcx, r9
    rcx = v6898;

    // 0x142a07121: mov r10, r9
    r10 = v6898;

    // 0x142a07135: mov rax, r8
    rax = v6854;

    // 0x142a0715c: mov r9, r13
    r9 = v6878;

    // 0x142a0715f: xor r9, rdi
    r9 = v6983;

    // 0x142a07166: mov rcx, r9
    rcx = v6994;

    // 0x142a0716d: mov r10, r9
    r10 = v6994;

    // 0x142a07177: mov r8, qword ptr [r15 + 0x120]
    r8 = v2057;

    // 0x142a071b6: seta sil
    rsi = t233;

    // 0x142a071ba: mov rax, rsi
    rax = v7096;

    // 0x142a071c8: mov rsi, r8
    rsi = v7023;

    // 0x142a071cf: sub rsi, r11
    rsi = t234;

    // 0x142a071dc: xor rdi, r14
    rdi = t235;

    // 0x142a071df: sub rsi, rbx
    rsi = t236;

    // 0x142a071e2: add rdi, rsi
    rdi = t237;

    // 0x142a071e5: sub rdi, rdx
    rdi = v7160;

    // 0x142a071f2: add rcx, rdi
    rcx = t238;

    // 0x142a071f5: imul rcx, rax
    rcx = t239;

    // 0x142a07219: seta al
    rax = t240;

    // 0x142a0722a: xor rdi, r14
    rdi = t241;

    // 0x142a0722d: lea r9, [rdi + r8]
    r9 = t242;

    // 0x142a07231: neg r9
    r9 = t243;

    // 0x142a07234: add r9, rbp
    r9 = t244;

    // 0x142a07237: add r9, -0xe8
    r9 = t245;

    // 0x142a07248: add r10, r9
    r10 = t246;

    // 0x142a0724b: add rdi, rsi
    rdi = t247;

    // 0x142a0724e: mov r9, r15
    r9 = v6707;

    // 0x142a07251: mov r13, qword ptr [r15 + 0xf0]
    r13 = v6150;

    // 0x142a07266: add rdi, r10
    rdi = v7279;

    // 0x142a07269: sub rdi, rdx
    rdi = v7315;

    // 0x142a0726c: sub rdi, rcx
    rdi = t248;

    // 0x142a07279: add rsi, rdi
    rsi = t249;

    // 0x142a0727c: mov rdi, rbx
    rdi = v6717;

    // 0x142a0727f: add rdi, r11
    rdi = t250;

    // 0x142a07282: add rdi, rdx
    rdi = v7351;

    // 0x142a07285: add rdi, rcx
    rdi = t251;

    // 0x142a07288: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7221;

    // 0x142a0728c: imul rsi, rbx
    rsi = t252;

    // 0x142a07290: add rdi, rsi
    rdi = t253;

    // 0x142a072a1: xor r8, r14
    r8 = t254;

    // 0x142a072a4: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x142a072ae: mov rsi, r12
    rsi = v7411;

    // 0x142a072b1: sub rsi, r8
    rsi = t255;

    // 0x142a072be: add rdx, rsi
    rdx = t256;

    // 0x142a072d0: xor rdi, r14
    rdi = t257;

    // 0x142a072d3: lea r10, [r8 + rdx]
    r10 = v7402;

    // 0x142a072d7: sub rdi, r10
    rdi = t258;

    // 0x142a072e4: add rsi, rdi
    rsi = t259;

    // 0x142a072f1: xor rdi, r14
    rdi = t260;

    // 0x142a072f4: sub r12, rdi
    r12 = t261;

    // 0x142a07301: add r11, r12
    r11 = t262;

    // 0x142a07304: sub rdi, r10
    rdi = t263;

    // 0x142a0730b: add rdi, r11
    rdi = v7499;

    // 0x142a0730e: mov r15, qword ptr [rbp - 0x20]
    r15 = v7096;

    // 0x142a07312: imul rsi, r15
    rsi = t264;

    // 0x142a07316: sub rdi, rsi
    rdi = t265;

    // 0x142a07323: add rax, rdi
    rax = t266;

    // 0x142a07326: add r8, rcx
    r8 = t267;

    // 0x142a07329: add r8, rdx
    r8 = v7543;

    // 0x142a0732c: add r8, rsi
    r8 = t268;

    // 0x142a0732f: imul rax, rbx
    rax = t269;

    // 0x142a07333: add r8, rax
    r8 = t270;

    // 0x142a07336: mov rsi, r13
    rsi = v7289;

    // 0x142a07347: mov rax, rsi
    rax = v7581;

    // 0x142a0734d: mov rcx, rax
    rcx = v7592;

    // 0x142a0739c: mov r12, r9
    r12 = v7287;

    // 0x142a0739f: add rsi, qword ptr [r9 + 0x150]
    rsi = v6193;

    // 0x142a073bb: xor rsi, r14
    rsi = t271;

    // 0x142a073be: add rax, rcx
    rax = v7597;

    // 0x142a073cd: mov r11, rax
    r11 = v7723;

    // 0x142a073d3: add r11, r11
    r11 = v7743;

    // 0x142a073d6: lea rcx, [rax + rdi]
    rcx = v7739;

    // 0x142a073da: mov r10, rcx
    r10 = v7758;

    // 0x142a073dd: sub rcx, r11
    rcx = v7758;

    // 0x142a073e3: mov r9, rax
    r9 = v7723;

    // 0x142a07428: mov rcx, r9
    rcx = v7886;

    // 0x142a0742f: mov rax, qword ptr [rbp - 0x70]
    rax = v6709;

    // 0x142a07433: add rax, rsi
    rax = t272;

    // 0x142a07436: sub rcx, rax
    rcx = t273;

    // 0x142a07443: add rdx, rcx
    rdx = t274;

    // 0x142a07450: xor rcx, r14
    rcx = t275;

    // 0x142a07453: sub rcx, rsi
    rcx = t276;

    // 0x142a07456: imul rdx, r15
    rdx = t277;

    // 0x142a0745a: sub rcx, rdx
    rcx = t278;

    // 0x142a07467: add rsi, rcx
    rsi = t279;

    // 0x142a0746a: add rdx, rax
    rdx = t280;

    // 0x142a07477: add rax, rdx
    rax = t281;

    // 0x142a0747a: imul rsi, rbx
    rsi = t282;

    // 0x142a0747e: add rax, rsi
    rax = t283;

    // 0x142a07481: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142a07490: mov r10, r9
    r10 = v8003;

    // 0x142a07493: xor r10, rsi
    r10 = t284;

    // 0x142a07496: imul r10, rsi
    r10 = t285;

    // 0x142a0749a: mov rcx, r10
    rcx = v8016;

    // 0x142a0749d: shr rcx, 0x3c
    rcx = t286;

    // 0x142a074a1: mov rdx, r10
    rdx = v8016;

    // 0x142a074a4: shr rdx, 0x20
    rdx = t287;

    // 0x142a074a8: shr rdx, cl
    rdx = t288;

    // 0x142a074ab: xor rdx, r10
    rdx = t289;

    // 0x142a074b8: mov r11, r9
    r11 = v8003;

    // 0x142a074bb: xor r11, r10
    r11 = t290;

    // 0x142a074be: imul r11, r10
    r11 = t291;

    // 0x142a074c2: mov rcx, r11
    rcx = v8063;

    // 0x142a074c5: shr rcx, 0x3c
    rcx = t292;

    // 0x142a074c9: mov rdi, r11
    rdi = v8063;

    // 0x142a074cc: shr rdi, 0x20
    rdi = t293;

    // 0x142a074d0: shr rdi, cl
    rdi = t294;

    // 0x142a074d3: imul rdx, rsi
    rdx = t295;

    // 0x142a074d7: xor rdi, r11
    rdi = t296;

    // 0x142a074da: imul rdi, r10
    rdi = t297;

    // 0x142a074e8: mov r10, r9
    r10 = v8003;

    // 0x142a074eb: xor r10, rsi
    r10 = t298;

    // 0x142a074ee: imul r10, rsi
    r10 = t299;

    // 0x142a074f2: mov rcx, r10
    rcx = v8118;

    // 0x142a074f5: shr rcx, 0x3c
    rcx = t300;

    // 0x142a074f9: mov r11, r10
    r11 = v8118;

    // 0x142a074fc: shr r11, 0x20
    r11 = t301;

    // 0x142a07500: shr r11, cl
    r11 = t302;

    // 0x142a07503: xor r11, r10
    r11 = t303;

    // 0x142a07506: imul r11, rsi
    r11 = t304;

    // 0x142a0750a: xor r11, rdx
    r11 = t305;

    // 0x142a07517: xor r10, r11
    r10 = t306;

    // 0x142a07524: mov r11, r9
    r11 = v8003;

    // 0x142a07527: xor r11, rsi
    r11 = t307;

    // 0x142a0752a: imul r11, rsi
    r11 = t308;

    // 0x142a0752e: mov rcx, r11
    rcx = v8185;

    // 0x142a07531: shr rcx, 0x3c
    rcx = t309;

    // 0x142a07535: mov r14, r11
    r14 = v8185;

    // 0x142a07538: shr r14, 0x20
    r14 = t310;

    // 0x142a0753c: shr r14, cl
    r14 = t311;

    // 0x142a0753f: xor r14, r11
    r14 = t312;

    // 0x142a07542: imul r14, rsi
    r14 = t313;

    // 0x142a07546: xor r14, rdx
    r14 = t314;

    // 0x142a07553: xor rcx, r14
    rcx = t315;

    // 0x142a07556: xor rdi, rdx
    rdi = t316;

    // 0x142a0756a: add r14, rdi
    r14 = t317;

    // 0x142a0756f: or rcx, r10
    rcx = t318;

    // 0x142a07572: mov rcx, qword ptr [r12]
    rcx = v6625;

    // 0x142a0757a: mov rcx, qword ptr [r12 + 8]
    rcx = v6041;

    // 0x142a07583: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a0758f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a0759e: mov rcx, r12
    rcx = v7682;

    // 0x142a075a8: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x142a075b0: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142a075be: mov rcx, qword ptr [rcx + 0x198]
    rcx = v6577;

    // 0x142a075d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7381;

    // 0x142a075df: sete sil
    rsi = t319;

    // 0x142a075ed: mov rdi, r9
    rdi = v8003;

    // 0x142a075f0: xor rdi, r10
    rdi = t320;

    // 0x142a075f3: imul rdi, r10
    rdi = t321;

    // 0x142a075f7: mov rcx, rdi
    rcx = v8406;

    // 0x142a075fa: shr rcx, 0x3c
    rcx = t322;

    // 0x142a075fe: mov rbx, rdi
    rbx = v8406;

    // 0x142a07601: shr rbx, 0x20
    rbx = t323;

    // 0x142a07605: shr rbx, cl
    rbx = t324;

    // 0x142a07616: xor rbx, rdi
    rbx = t325;

    // 0x142a07619: imul rbx, r10
    rbx = t326;

    // 0x142a0761d: xor rbx, rdx
    rbx = t327;

    // 0x142a0762f: sete dl
    rdx = t328;

    // 0x142a0763c: mov r8, qword ptr [rbp - 0x10]
    r8 = v6750;

    // 0x142a07640: xor r8, rax
    r8 = v8485;

    // 0x142a07647: mov rcx, r8
    rcx = v8496;

    // 0x142a0764e: mov rdi, r8
    rdi = v8496;

    // 0x142a07658: and edx, esi
    rdx = t329;

    // 0x142a07670: imul r14, rdx
    r14 = t330;

    // 0x142a07674: mov rax, rdi
    rax = v8555;

    // 0x142a07677: sub rax, r14
    rax = t331;

    // 0x142a07684: add rsi, rax
    rsi = t332;

    // 0x142a0768c: add rsi, r14
    rsi = v8573;

    // 0x142a07699: mov rdi, r9
    rdi = v8003;

    // 0x142a0769c: xor rdi, rax
    rdi = t333;

    // 0x142a0769f: imul rdi, rax
    rdi = t334;

    // 0x142a076a3: mov rcx, rdi
    rcx = v8620;

    // 0x142a076a6: shr rcx, 0x3c
    rcx = t335;

    // 0x142a076aa: mov rdx, rdi
    rdx = v8620;

    // 0x142a076ad: shr rdx, 0x20
    rdx = t336;

    // 0x142a076b1: shr rdx, cl
    rdx = t337;

    // 0x142a076b4: xor rdx, rdi
    rdx = t338;

    // 0x142a076c1: mov r10, r9
    r10 = v8003;

    // 0x142a076c4: xor r10, rdi
    r10 = t339;

    // 0x142a076c7: imul r10, rdi
    r10 = t340;

    // 0x142a076cb: mov rcx, r10
    rcx = v8667;

    // 0x142a076ce: shr rcx, 0x3c
    rcx = t341;

    // 0x142a076d2: mov r8, r10
    r8 = v8667;

    // 0x142a076d5: shr r8, 0x20
    r8 = t342;

    // 0x142a076d9: shr r8, cl
    r8 = t343;

    // 0x142a076dc: imul rdx, rax
    rdx = t344;

    // 0x142a076e0: xor r8, r10
    r8 = t345;

    // 0x142a076e3: imul r8, rdi
    r8 = t346;

    // 0x142a076e7: xor r8, rdx
    r8 = t347;

    // 0x142a076f4: mov rdi, r9
    rdi = v8003;

    // 0x142a076f7: xor rdi, rax
    rdi = t348;

    // 0x142a076fa: imul rdi, rax
    rdi = t349;

    // 0x142a076fe: mov rcx, rdi
    rcx = v8729;

    // 0x142a07701: shr rcx, 0x3c
    rcx = t350;

    // 0x142a07705: mov r10, rdi
    r10 = v8729;

    // 0x142a07708: shr r10, 0x20
    r10 = t351;

    // 0x142a0770c: shr r10, cl
    r10 = t352;

    // 0x142a07719: xor rcx, r8
    rcx = t353;

    // 0x142a0771c: xor r10, rdi
    r10 = t354;

    // 0x142a0771f: imul r10, rax
    r10 = t355;

    // 0x142a07723: xor r10, rdx
    r10 = t356;

    // 0x142a07730: xor rax, r10
    rax = t357;

    // 0x142a07733: or rax, rcx
    rax = t358;

    // 0x142a07740: mov r8, r9
    r8 = v8003;

    // 0x142a07743: xor r8, rdi
    r8 = t359;

    // 0x142a07746: imul r8, rdi
    r8 = t360;

    // 0x142a0774a: mov rcx, r8
    rcx = v8812;

    // 0x142a0774d: shr rcx, 0x3c
    rcx = t361;

    // 0x142a07751: mov r10, r8
    r10 = v8812;

    // 0x142a07754: shr r10, 0x20
    r10 = t362;

    // 0x142a07758: shr r10, cl
    r10 = t363;

    // 0x142a0775b: xor r10, r8
    r10 = t364;

    // 0x142a0775e: imul r10, rdi
    r10 = t365;

    // 0x142a07762: xor r10, rdx
    r10 = t366;

    // 0x142a0776f: xor rcx, r10
    rcx = t367;

    // 0x142a07772: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6713;

    // 0x142a07776: mov r8d, edi
    r8 = t368;

    // 0x142a07779: mov r11, r15
    r11 = v7519;

    // 0x142a0777c: and r8d, r11d
    r8 = t369;

    // 0x142a0778d: sub rbx, rsi
    rbx = t370;

    // 0x142a07790: imul rbx, r8
    rbx = t371;

    // 0x142a07797: or rcx, rax
    rcx = t372;

    // 0x142a0779a: sete r8b
    r8 = t373;

    // 0x142a077a8: xor r9, rax
    r9 = t374;

    // 0x142a077ab: imul r9, rax
    r9 = t375;

    // 0x142a077af: mov rcx, r9
    rcx = v8933;

    // 0x142a077b2: shr rcx, 0x3c
    rcx = t376;

    // 0x142a077b6: mov r10, r9
    r10 = v8933;

    // 0x142a077b9: shr r10, 0x20
    r10 = t377;

    // 0x142a077bd: shr r10, cl
    r10 = t378;

    // 0x142a077c0: and r8d, r11d
    r8 = t379;

    // 0x142a077c7: xor r10, r9
    r10 = t380;

    // 0x142a077ca: imul r10, rax
    r10 = t381;

    // 0x142a077ce: xor r10, rdx
    r10 = t382;

    // 0x142a077d8: mov rax, r10
    rax = v8992;

    // 0x142a077db: sub rax, rsi
    rax = t383;

    // 0x142a077de: sub rax, rbx
    rax = t384;

    // 0x142a077eb: add r9, rax
    r9 = t385;

    // 0x142a077ee: imul r9, r8
    r9 = t386;

    // 0x142a077f2: mov ecx, edi
    rcx = t387;

    // 0x142a077f4: mov r10, qword ptr [rbp - 0x18]
    r10 = v7221;

    // 0x142a077f8: and cl, r10b
    rcx = t388;

    // 0x142a077fb: lea rax, [rbx + r9]
    rax = t389;

    // 0x142a07803: add rax, rsi
    rax = t390;

    // 0x142a07810: sub r8, rax
    r8 = t391;

    // 0x142a07813: movzx ecx, cl
    rcx = t392;

    // 0x142a0781d: imul r8, rcx
    r8 = t393;

    // 0x142a07821: add rax, r8
    rax = t394;

    // 0x142a0782e: mov r11, r12
    r11 = v8348;

    // 0x142a07831: xor r11, rdx
    r11 = t395;

    // 0x142a07834: imul r11, rdx
    r11 = t396;

    // 0x142a07838: mov rcx, r11
    rcx = v9123;

    // 0x142a0783b: shr rcx, 0x3c
    rcx = t397;

    // 0x142a0783f: mov r14, r11
    r14 = v9123;

    // 0x142a07842: shr r14, 0x20
    r14 = t398;

    // 0x142a07846: shr r14, cl
    r14 = t399;

    // 0x142a07853: sub rdi, rax
    rdi = t400;

    // 0x142a07856: xor r14, r11
    r14 = t401;

    // 0x142a07859: imul r14, rdx
    r14 = t402;

    // 0x142a07867: mov r11, r12
    r11 = v8348;

    // 0x142a0786a: xor r11, rdx
    r11 = t403;

    // 0x142a0786d: imul r11, rdx
    r11 = t404;

    // 0x142a07871: mov rcx, r11
    rcx = v9184;

    // 0x142a07874: shr rcx, 0x3c
    rcx = t405;

    // 0x142a07878: mov rax, r11
    rax = v9184;

    // 0x142a0787b: shr rax, 0x20
    rax = t406;

    // 0x142a0787f: shr rax, cl
    rax = t407;

    // 0x142a07882: xor rax, r11
    rax = t408;

    // 0x142a07885: imul rax, rdx
    rax = t409;

    // 0x142a07889: xor r14, rax
    r14 = t410;

    // 0x142a07896: xor rdx, r14
    rdx = t411;

    // 0x142a078a3: mov r15, r12
    r15 = v8348;

    // 0x142a078a6: xor r15, r11
    r15 = t412;

    // 0x142a078a9: imul r15, r11
    r15 = t413;

    // 0x142a078ad: mov rcx, r15
    rcx = v9251;

    // 0x142a078b0: shr rcx, 0x3c
    rcx = t414;

    // 0x142a078b4: mov r14, r15
    r14 = v9251;

    // 0x142a078b7: shr r14, 0x20
    r14 = t415;

    // 0x142a078bb: shr r14, cl
    r14 = t416;

    // 0x142a078be: xor r14, r15
    r14 = t417;

    // 0x142a078c1: imul r14, r11
    r14 = t418;

    // 0x142a078c5: xor r14, rax
    r14 = t419;

    // 0x142a078d2: xor rcx, r14
    rcx = t420;

    // 0x142a078d5: mov r14, r10
    r14 = v9045;

    // 0x142a078d8: mov r11d, r14d
    r11 = t421;

    // 0x142a078db: and r11b, byte ptr [rbp - 0x78]
    r11 = t422;

    // 0x142a078eb: or rcx, rdx
    rcx = t423;

    // 0x142a078ee: sete dl
    rdx = t424;

    // 0x142a078f1: and dl, r14b
    rdx = t425;

    // 0x142a078fe: mov r14, r12
    r14 = v8348;

    // 0x142a07901: xor r14, r11
    r14 = t426;

    // 0x142a07904: imul r14, r11
    r14 = t427;

    // 0x142a07908: mov rcx, r14
    rcx = v9363;

    // 0x142a0790b: shr rcx, 0x3c
    rcx = t428;

    // 0x142a0790f: mov r15, r14
    r15 = v9363;

    // 0x142a07912: shr r15, 0x20
    r15 = t429;

    // 0x142a07916: shr r15, cl
    r15 = t430;

    // 0x142a07919: xor r15, r14
    r15 = t431;

    // 0x142a0791c: imul r15, r11
    r15 = t432;

    // 0x142a07920: xor r15, rax
    r15 = t433;

    // 0x142a07936: sete r10b
    r10 = t434;

    // 0x142a0793a: movzx ecx, dl
    rcx = t435;

    // 0x142a0793d: and r10d, ecx
    r10 = t436;

    // 0x142a0794a: xor r12, rdx
    r12 = t437;

    // 0x142a0794d: imul r12, rdx
    r12 = t438;

    // 0x142a07951: mov rcx, r12
    rcx = v9445;

    // 0x142a07954: shr rcx, 0x3c
    rcx = t439;

    // 0x142a07958: mov r11, r12
    r11 = v9445;

    // 0x142a0795b: shr r11, 0x20
    r11 = t440;

    // 0x142a0795f: shr r11, cl
    r11 = t441;

    // 0x142a07962: xor r11, r12
    r11 = t442;

    // 0x142a07965: imul r11, rdx
    r11 = t443;

    // 0x142a07969: xor r11, rax
    r11 = t444;

    // 0x142a0796c: sub r11, rsi
    r11 = t445;

    // 0x142a0796f: sub r11, rbx
    r11 = t446;

    // 0x142a07972: sub r11, r9
    r11 = t447;

    // 0x142a07975: sub r11, r8
    r11 = t448;

    // 0x142a07978: sub r11, rdi
    r11 = v9516;

    // 0x142a07985: add rax, r11
    rax = t449;

    // 0x142a07988: add rsi, qword ptr [rbp - 0x68]
    rsi = t450;

    // 0x142a0798c: add rsi, qword ptr [rbp - 0x40]
    rsi = t451;

    // 0x142a07990: add rsi, r8
    rsi = t452;

    // 0x142a07993: add rsi, rdi
    rsi = v9558;

    // 0x142a079a0: add rbx, rsi
    rbx = t453;

    // 0x142a079a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v6713;

    // 0x142a079a7: mov ecx, r9d
    rcx = t454;

    // 0x142a079aa: xor cl, 0x2f
    rcx = t455;

    // 0x142a079ad: add cl, 0xbe
    rcx = t456;

    // 0x142a079b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v8363;

    // 0x142a079b4: mov rdx, r14
    rdx = v9604;

    // 0x142a079ba: imul rax, r10
    rax = t457;

    // 0x142a079be: add rbx, rax
    rbx = t458;

    // 0x142a079c5: mov rax, qword ptr [rbp - 0x48]
    rax = v8296;

    // 0x142a079c9: sub rax, rdx
    rax = v9638;

    // 0x142a079cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v7057;

    // 0x142a079d0: mov r13, r11
    r13 = v9648;

    // 0x142a079d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v8526;

    // 0x142a079d7: or r13, r15
    r13 = v9652;

    // 0x142a079da: mov rcx, r13
    rcx = v9654;

    // 0x142a079dd: imul rcx, rax
    rcx = t459;

    // 0x142a079e1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8963;

    // 0x142a079e5: or rsi, qword ptr [rbp - 0x28]
    rsi = t460;

    // 0x142a079ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v9087;

    // 0x142a079f4: or rsi, r12
    rsi = t461;

    // 0x142a079f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v8380;

    // 0x142a079fb: sub r8, rdx
    r8 = v9696;

    // 0x142a079fe: sub r8, rcx
    r8 = t462;

    // 0x142a07a01: imul r8, rsi
    r8 = t463;

    // 0x142a07a05: add rdx, rcx
    rdx = v9663;

    // 0x142a07a08: mov rsi, rax
    rsi = v9640;

    // 0x142a07a0b: sub rsi, rcx
    rsi = t464;

    // 0x142a07a0e: add rdx, r8
    rdx = t465;

    // 0x142a07a11: sub rsi, r8
    rsi = t466;

    // 0x142a07a14: mov rcx, r10
    rcx = v9429;

    // 0x142a07a17: mov rax, qword ptr [rbp - 0x10]
    rax = v9319;

    // 0x142a07a1b: or rcx, rax
    rcx = v9752;

    // 0x142a07a22: imul rsi, rcx
    rsi = t467;

    // 0x142a07a26: add rsi, rdx
    rsi = t468;

    // 0x142a07a29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7682;

    // 0x142a07a41: xor rsi, r9
    rsi = t469;

    // 0x142a07a44: mov rcx, r9
    rcx = v9584;

    // 0x142a07a47: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8309;

    // 0x142a07a4e: sub rdx, rsi
    rdx = t470;

    // 0x142a07a5b: add r8, rdx
    r8 = t471;

    // 0x142a07a5e: mov r9, r15
    r9 = v9652;

    // 0x142a07a61: or r9, rax
    r9 = v9841;

    // 0x142a07a64: or r9, r12
    r9 = t472;

    // 0x142a07a67: mov rax, r12
    rax = v9687;

    // 0x142a07a6a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9669;

    // 0x142a07a6e: or r9, rbx
    r9 = t473;

    // 0x142a07a71: mov rdx, r10
    rdx = v9429;

    // 0x142a07a74: or rdx, r11
    rdx = v9868;

    // 0x142a07a77: or rdx, r9
    rdx = t474;

    // 0x142a07a84: add r9, rsi
    r9 = t475;

    // 0x142a07a87: imul r8, rdx
    r8 = t476;

    // 0x142a07a8b: add r9, r8
    r9 = t477;

    // 0x142a07a92: mov rsi, r14
    rsi = v9604;

    // 0x142a07ab3: and r11, r15
    r11 = v9939;

    // 0x142a07ad3: or r12, r15
    r12 = v9973;

    // 0x142a07ad6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8322;

    // 0x142a07add: sub rsi, r12
    rsi = v10018;

    // 0x142a07ae0: imul rsi, rdx
    rsi = t478;

    // 0x142a07ae4: add rsi, r12
    rsi = v10028;

    // 0x142a07af8: mov r11, rcx
    r11 = v9819;

    // 0x142a07afb: xor rdx, rcx
    rdx = t479;

    // 0x142a07b08: sub r9, rdx
    r9 = t480;

    // 0x142a07b15: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7289;

    // 0x142a07b20: add rsi, r9
    rsi = v10064;

    // 0x142a07b23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7886;

    // 0x142a07b27: add rcx, r9
    rcx = t481;

    // 0x142a07b2a: add r8, r9
    r8 = v10064;

    // 0x142a07b2d: mov r9, r13
    r9 = v9654;

    // 0x142a07b30: imul r9, rsi
    r9 = t482;

    // 0x142a07b34: sub rcx, r9
    rcx = t483;

    // 0x142a07b37: imul rcx, rbx
    rcx = t484;

    // 0x142a07b3b: sub r8, r9
    r8 = t485;

    // 0x142a07b3e: add r9, rcx
    r9 = t486;

    // 0x142a07b41: sub r8, rcx
    r8 = t487;

    // 0x142a07b44: sub rsi, r9
    rsi = t488;

    // 0x142a07b47: add rdx, r9
    rdx = t489;

    // 0x142a07b4a: mov r9, rsi
    r9 = v10148;

    // 0x142a07b4d: imul r9, rax
    r9 = t490;

    // 0x142a07b51: sub r8, r9
    r8 = t491;

    // 0x142a07b54: sub rsi, r9
    rsi = t492;

    // 0x142a07b57: add rdx, r9
    rdx = t493;

    // 0x142a07b5f: sub rsi, r8
    rsi = v10178;

    // 0x142a07b62: add rdx, r8
    rdx = v10186;

    // 0x142a07b6f: add r8, rdx
    r8 = t494;

    // 0x142a07b72: imul rsi, r10
    rsi = t495;

    // 0x142a07b76: add r8, rsi
    r8 = t496;

    // 0x142a07b92: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7293;

    // 0x142a07b9a: or sil, byte ptr [rbp - 1]
    rsi = t497;

    // 0x142a07b9e: movzx esi, sil
    rsi = t498;

    // 0x142a07ba2: or rsi, r10
    rsi = t499;

    // 0x142a07ba5: mov r15, r10
    r15 = v9429;

    // 0x142a07ba8: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t500;

    // 0x142a07bb0: add rsi, rdx
    rsi = v10282;

    // 0x142a07bc4: mov r8, r11
    r8 = v10053;

    // 0x142a07bc7: xor rsi, r11
    rsi = t501;

    // 0x142a07bd4: add rdx, rsi
    rdx = t502;

    // 0x142a07bd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v8380;

    // 0x142a07bdb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8350;

    // 0x142a07be2: sub r11, r9
    r11 = v10328;

    // 0x142a07be5: imul r13, r11
    r13 = t503;

    // 0x142a07be9: add r9, r13
    r9 = v10338;

    // 0x142a07bec: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7023;

    // 0x142a07bf3: sub rsi, r9
    rsi = t504;

    // 0x142a07bf6: add rdx, rsi
    rdx = t505;

    // 0x142a07bf9: imul rdx, rbx
    rdx = t506;

    // 0x142a07c07: xor rsi, r8
    rsi = t507;

    // 0x142a07c0a: sub rsi, r9
    rsi = t508;

    // 0x142a07c0d: sub rsi, rdx
    rsi = t509;

    // 0x142a07c1a: add r8, rsi
    r8 = t510;

    // 0x142a07c1d: add r13, rdx
    r13 = t511;

    // 0x142a07c20: mov rsi, r11
    rsi = v10330;

    // 0x142a07c23: sub rsi, r13
    rsi = t512;

    // 0x142a07c26: imul r8, rax
    r8 = t513;

    // 0x142a07c2a: mov r11, rax
    r11 = v9857;

    // 0x142a07c2d: sub rsi, r8
    rsi = t514;

    // 0x142a07c30: imul rsi, qword ptr [rbp - 0x48]
    rsi = t515;

    // 0x142a07c35: add rdx, r9
    rdx = t516;

    // 0x142a07c38: add rdx, r8
    rdx = t517;

    // 0x142a07c3b: add rdx, rsi
    rdx = t518;

    // 0x142a07c4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8283;

    // 0x142a07c53: add rax, rcx
    rax = t519;

    // 0x142a07c56: mov r9, qword ptr [rbp - 0x60]
    r9 = v8363;

    // 0x142a07c5a: sub rcx, r9
    rcx = v10480;

    // 0x142a07c67: add rdx, rcx
    rdx = t520;

    // 0x142a07c6a: add rdx, qword ptr [rbp - 0xb8]
    rdx = t521;

    // 0x142a07c71: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6709;

    // 0x142a07c75: mov r10, qword ptr [rbp - 0x90]
    r10 = v8992;

    // 0x142a07c7c: add r10, rcx
    r10 = t522;

    // 0x142a07c7f: add r10, rbx
    r10 = t523;

    // 0x142a07c82: mov r8, qword ptr [rbp - 0x38]
    r8 = v7057;

    // 0x142a07c8a: sub r10, rdx
    r10 = v10530;

    // 0x142a07c97: add rsi, r10
    rsi = t524;

    // 0x142a07c9a: add r9, rdx
    r9 = v10540;

    // 0x142a07c9d: sub rcx, rdx
    rcx = v10492;

    // 0x142a07ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v8963;

    // 0x142a07ca4: imul rsi, r10
    rsi = t525;

    // 0x142a07ca8: add r9, rsi
    r9 = v10580;

    // 0x142a07cab: sub rcx, rsi
    rcx = t526;

    // 0x142a07cb8: add rdx, rcx
    rdx = t527;

    // 0x142a07cbb: mov r14, qword ptr [rbp - 0x10]
    r14 = v9319;

    // 0x142a07cc3: add rdx, r9
    rdx = v10584;

    // 0x142a07ccd: add rax, qword ptr [rbp - 0xc0]
    rax = t528;

    // 0x142a07ce5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8526;

    // 0x142a07ce9: imul rax, rdx
    rax = t529;

    // 0x142a07cf7: imul rcx, rdx
    rcx = t530;

    // 0x142a07d05: add rdx, rcx
    rdx = t531;

    // 0x142a07d0c: sub rcx, rdx
    rcx = v10664;

    // 0x142a07d19: add rsi, rcx
    rsi = t532;

    // 0x142a07d1c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t533;

    // 0x142a07d21: sub rcx, rsi
    rcx = t534;

    // 0x142a07d2e: add r8, rcx
    r8 = t535;

    // 0x142a07d31: imul r8, r10
    r8 = t536;

    // 0x142a07d35: sub rcx, r8
    rcx = t537;

    // 0x142a07d42: lea r10, [rcx + r9]
    r10 = t538;

    // 0x142a07d46: imul r10, r11
    r10 = t539;

    // 0x142a07d4a: sub rcx, r10
    rcx = t540;

    // 0x142a07d57: add r11, rcx
    r11 = t541;

    // 0x142a07d5e: sub rcx, r11
    rcx = v10742;

    // 0x142a07d61: add rcx, r9
    rcx = t542;

    // 0x142a07d64: imul rcx, r15
    rcx = t543;

    // 0x142a07d68: add rax, rbx
    rax = t544;

    // 0x142a07d6b: add rax, rdx
    rax = v10784;

    // 0x142a07d6e: add rax, rsi
    rax = t545;

    // 0x142a07d71: add rax, r8
    rax = t546;

    // 0x142a07d74: add rax, r10
    rax = t547;

    // 0x142a07d77: add rax, r11
    rax = v10816;

    // 0x142a07d7a: add rax, rcx
    rax = t548;

    // 0x142a07d87: add rcx, rax
    rcx = t549;

    // 0x142a07d8a: add rcx, qword ptr [rbp - 0x18]
    rcx = t550;

    // 0x142a07d8e: mov r12, rdi
    r12 = v9786;

    // 0x142a07d98: pop rbp
    rbp = v6573;

    // 0x1403d1f8d: mov rsp, r12
    rsp = v10858;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9778;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9898;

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
    r9 = v10032;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10228;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10286;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10459;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10892;

    // 0x14014ff7b: mov rax, rcx
    rax = v10886;

    // 0x14014ff88: mov r10, rsi
    r10 = v11020;

    // 0x14014ff8b: imul r10, r8
    r10 = t551;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11028;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t552;

    // 0x14014ff96: mov rcx, r10
    rcx = v11028;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t553;

    // 0x14014ff9d: shr rbx, cl
    rbx = t554;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10942;

    // 0x14014ffa3: xor rbx, r10
    rbx = t555;

    // 0x14014ffa6: imul rbx, r8
    rbx = t556;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t557;

    // 0x14014ffad: shl rax, 0x30
    rax = t558;

    // 0x14014ffb1: or rax, r9
    rax = t559;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t560;

    // 0x14014ffc9: neg rcx
    rcx = t561;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t562;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t563;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t564;

    // 0x14014fff8: imul rdx, rbx
    rdx = t565;

    // 0x140150003: sub r9, rdx
    r9 = t566;

    // 0x140150006: mov rdx, rax
    rdx = v11084;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11147;

    // 0x140097d94: mov rax, rcx
    rax = v11124;

    // 0x140097da1: mov r10, rcx
    r10 = v11124;

    // 0x140097da4: imul r10, rdx
    r10 = t567;

    // 0x140097da8: mov rsi, r10
    rsi = v11205;

    // 0x140097dab: shr rsi, 0x20
    rsi = t568;

    // 0x140097daf: mov rcx, r10
    rcx = v11205;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t569;

    // 0x140097db6: shr rsi, cl
    rsi = t570;

    // 0x140097db9: xor rsi, r10
    rsi = t571;

    // 0x140097dbc: imul rsi, rdx
    rsi = t572;

    // 0x140097dc0: xor rsi, rax
    rsi = t573;

    // 0x140097dcd: imul rax, rsi
    rax = t574;

    // 0x140097ddb: xor rcx, rax
    rcx = t575;

    // 0x140097de8: imul rax, rsi
    rax = t576;

    // 0x140097df6: xor r11, rax
    r11 = t577;

    // 0x140097e03: imul rax, rsi
    rax = t578;

    // 0x140097e11: xor rsi, rax
    rsi = t579;

    // 0x140097e14: mov r10, rcx
    r10 = v11260;

    // 0x140097e1c: mov rax, r10
    rax = v11297;

    // 0x140097e1f: mul r9
    rax = t580;
    rdx = t581;

    // 0x140097e22: div r8
    rax = t582;
    rdx = t583;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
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
    *(uint8_t*)0x7fff001fee77 = t591;
    *(uint8_t*)0x7fff001fee76 = t592;
    *(uint8_t*)0x7fff001fee75 = t593;
    *(uint8_t*)0x7fff001fee74 = t594;
    *(uint8_t*)0x7fff001fee73 = t595;
    *(uint8_t*)0x7fff001fee72 = t596;
    *(uint8_t*)0x7fff001fee71 = t597;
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
    *(uint8_t*)0x7fff001fee97 = t598;
    *(uint8_t*)0x7fff001fee96 = t599;
    *(uint8_t*)0x7fff001fee95 = t600;
    *(uint8_t*)0x7fff001fee94 = t601;
    *(uint8_t*)0x7fff001fee93 = t602;
    *(uint8_t*)0x7fff001fee92 = t603;
    *(uint8_t*)0x7fff001fee91 = t604;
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
    *(uint8_t*)0x7fff001feecf = t605;
    *(uint8_t*)0x7fff001feece = t606;
    *(uint8_t*)0x7fff001feecd = t607;
    *(uint8_t*)0x7fff001feecc = t608;
    *(uint8_t*)0x7fff001feecb = t609;
    *(uint8_t*)0x7fff001feeca = t610;
    *(uint8_t*)0x7fff001feec9 = t611;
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
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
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
    *(uint8_t*)0x7fff001fef2f = t619;
    *(uint8_t*)0x7fff001fef2e = t620;
    *(uint8_t*)0x7fff001fef2d = t621;
    *(uint8_t*)0x7fff001fef2c = t622;
    *(uint8_t*)0x7fff001fef2b = t623;
    *(uint8_t*)0x7fff001fef2a = t624;
    *(uint8_t*)0x7fff001fef29 = t625;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t626;
    *(uint8_t*)0x7fff001fef3e = t627;
    *(uint8_t*)0x7fff001fef3d = t628;
    *(uint8_t*)0x7fff001fef3c = t629;
    *(uint8_t*)0x7fff001fef3b = t630;
    *(uint8_t*)0x7fff001fef3a = t631;
    *(uint8_t*)0x7fff001fef39 = t632;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t633;
    *(uint8_t*)0x7fff001fef46 = t634;
    *(uint8_t*)0x7fff001fef45 = t635;
    *(uint8_t*)0x7fff001fef44 = t636;
    *(uint8_t*)0x7fff001fef43 = t637;
    *(uint8_t*)0x7fff001fef42 = t638;
    *(uint8_t*)0x7fff001fef41 = t639;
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
    *(uint8_t*)0x7fff001fef67 = t640;
    *(uint8_t*)0x7fff001fef66 = t641;
    *(uint8_t*)0x7fff001fef65 = t642;
    *(uint8_t*)0x7fff001fef64 = t643;
    *(uint8_t*)0x7fff001fef63 = t644;
    *(uint8_t*)0x7fff001fef62 = t645;
    *(uint8_t*)0x7fff001fef61 = t646;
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
    *(uint8_t*)0x7fff001fef97 = t647;
    *(uint8_t*)0x7fff001fef96 = t648;
    *(uint8_t*)0x7fff001fef95 = t649;
    *(uint8_t*)0x7fff001fef94 = t650;
    *(uint8_t*)0x7fff001fef93 = t651;
    *(uint8_t*)0x7fff001fef92 = t652;
    *(uint8_t*)0x7fff001fef91 = t653;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t654;
    *(uint8_t*)0x7fff001fef9e = t655;
    *(uint8_t*)0x7fff001fef9d = t656;
    *(uint8_t*)0x7fff001fef9c = t657;
    *(uint8_t*)0x7fff001fef9b = t658;
    *(uint8_t*)0x7fff001fef9a = t659;
    *(uint8_t*)0x7fff001fef99 = t660;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t661;
    *(uint8_t*)0x7fff001fefb6 = t662;
    *(uint8_t*)0x7fff001fefb5 = t663;
    *(uint8_t*)0x7fff001fefb4 = t664;
    *(uint8_t*)0x7fff001fefb3 = t665;
    *(uint8_t*)0x7fff001fefb2 = t666;
    *(uint8_t*)0x7fff001fefb1 = t667;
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

    // 0x14046acd5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424a3296: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424a32a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dcc6f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t640;
    *(uint8_t*)0x7fff001fee36 = t641;
    *(uint8_t*)0x7fff001fee35 = t642;
    *(uint8_t*)0x7fff001fee34 = t643;
    *(uint8_t*)0x7fff001fee33 = t644;
    *(uint8_t*)0x7fff001fee32 = t645;
    *(uint8_t*)0x7fff001fee31 = t646;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dcc705: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141dcc719: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t668;
    *(uint8_t*)0x7fff001fee26 = t669;
    *(uint8_t*)0x7fff001fee25 = t670;
    *(uint8_t*)0x7fff001fee24 = t671;
    *(uint8_t*)0x7fff001fee23 = t672;
    *(uint8_t*)0x7fff001fee22 = t673;
    *(uint8_t*)0x7fff001fee21 = t674;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x141dcc73a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x141dcc770: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x61070931c1e417e4;

    // 0x141dcc777: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x141dcc7ae: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x5466701b2069fc4;

    // 0x141dcc7b8: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2979;

    // 0x141dcc7c9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x141dcc7d0: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t675;
    *(uint8_t*)0x7fff001fed76 = t676;
    *(uint8_t*)0x7fff001fed75 = t677;
    *(uint8_t*)0x7fff001fed74 = t678;
    *(uint8_t*)0x7fff001fed73 = t679;
    *(uint8_t*)0x7fff001fed72 = t680;
    *(uint8_t*)0x7fff001fed71 = t681;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x141dcc826: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141dcc84a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc857: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x459741e;

    // 0x141dcc880: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xf75f7ffc;

    // 0x141dcc8ac: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc8bd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc8c7: cmp esi, 0x22edebab
    *(bytes<0>*)<sym> = 0xdd121455;

    // 0x141dcc8d3: cmp r12d, 0x2e5c50e0
    *(bytes<0>*)<sym> = 0xdd121455;

    // 0x141dcc8f2: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x27dfdf80;

    // 0x141dcc900: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x27dfdf80;

    // 0x141dcc9f6: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3678;

    // 0x141dcca2c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3761;

    // 0x141dcca79: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3949;

    // 0x141dcca81: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t682;
    *(uint8_t*)0x7fff001fedee = t683;
    *(uint8_t*)0x7fff001feded = t684;
    *(uint8_t*)0x7fff001fedec = t685;
    *(uint8_t*)0x7fff001fedeb = t686;
    *(uint8_t*)0x7fff001fedea = t687;
    *(uint8_t*)0x7fff001fede9 = t688;
    *(uint64_t*)0x7fff001fede8 = v3962;

    // 0x141dcca93: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t689;
    *(uint8_t*)0x7fff001fedce = t690;
    *(uint8_t*)0x7fff001fedcd = t691;
    *(uint8_t*)0x7fff001fedcc = t692;
    *(uint8_t*)0x7fff001fedcb = t693;
    *(uint8_t*)0x7fff001fedca = t694;
    *(uint8_t*)0x7fff001fedc9 = t695;
    *(uint64_t*)0x7fff001fedc8 = v3977;

    // 0x141dccaa1: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x187 = 0x0;
    *(uint8_t*)0x186 = 0x0;
    *(uint8_t*)0x185 = 0x0;
    *(uint8_t*)0x184 = 0x0;
    *(uint8_t*)0x183 = 0x0;
    *(uint8_t*)0x182 = 0x0;
    *(uint8_t*)0x181 = 0x0;
    *(uint64_t*)0x180 = v3625;

    // 0x141dccabb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dccae0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4040;

    // 0x141dccb9f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t696;
    *(uint8_t*)0x7fff001fee06 = t697;
    *(uint8_t*)0x7fff001fee05 = t698;
    *(uint8_t*)0x7fff001fee04 = t699;
    *(uint8_t*)0x7fff001fee03 = t700;
    *(uint8_t*)0x7fff001fee02 = t701;
    *(uint8_t*)0x7fff001fee01 = t702;
    *(uint64_t*)0x7fff001fee00 = v4164;

    // 0x141dccc00: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t703;
    *(uint8_t*)0x7fff001fed7e = t704;
    *(uint8_t*)0x7fff001fed7d = t705;
    *(uint8_t*)0x7fff001fed7c = t706;
    *(uint8_t*)0x7fff001fed7b = t707;
    *(uint8_t*)0x7fff001fed7a = t708;
    *(uint8_t*)0x7fff001fed79 = t709;
    *(uint64_t*)0x7fff001fed78 = v4412;

    // 0x141dccc54: cmp r12, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x141dccc5f: and eax, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x141dccc62: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t712;
    *(uint8_t*)0x7fff001fedc6 = t713;
    *(uint8_t*)0x7fff001fedc5 = t714;
    *(uint8_t*)0x7fff001fedc4 = t715;
    *(uint8_t*)0x7fff001fedc3 = t716;
    *(uint8_t*)0x7fff001fedc2 = t717;
    *(uint8_t*)0x7fff001fedc1 = t718;
    *(uint64_t*)0x7fff001fedc0 = v4527;

    // 0x141dccc82: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t719;
    *(uint8_t*)0x7fff001fee1e = t720;
    *(uint8_t*)0x7fff001fee1d = t721;
    *(uint8_t*)0x7fff001fee1c = t722;
    *(uint8_t*)0x7fff001fee1b = t723;
    *(uint8_t*)0x7fff001fee1a = t724;
    *(uint8_t*)0x7fff001fee19 = t725;
    *(uint64_t*)0x7fff001fee18 = v4563;

    // 0x141dccd3b: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v4775;

    // 0x141dccd5e: mov byte ptr [r8 + r13], r10b
    *(uint8_t*)0x1af = 0x0;

    // 0x141dccd8a: mov dword ptr [rsi + r13], edi
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x141dccda8: cmp r10, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x141dccdb4: movzx ecx, sil
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x141dccdb8: and edi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x141dccdbd: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t730;
    *(uint8_t*)0x7fff001fee16 = t731;
    *(uint8_t*)0x7fff001fee15 = t732;
    *(uint8_t*)0x7fff001fee14 = t733;
    *(uint8_t*)0x7fff001fee13 = t734;
    *(uint8_t*)0x7fff001fee12 = t735;
    *(uint8_t*)0x7fff001fee11 = t736;
    *(uint64_t*)0x7fff001fee10 = v4917;

    // 0x141dcce42: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t737;
    *(uint8_t*)0x7fff001fedf6 = t738;
    *(uint8_t*)0x7fff001fedf5 = t739;
    *(uint8_t*)0x7fff001fedf4 = t740;
    *(uint8_t*)0x7fff001fedf3 = t741;
    *(uint8_t*)0x7fff001fedf2 = t742;
    *(uint8_t*)0x7fff001fedf1 = t743;
    *(uint64_t*)0x7fff001fedf0 = v4805;

    // 0x141dcce4a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t744;
    *(uint8_t*)0x7fff001fee0e = t745;
    *(uint8_t*)0x7fff001fee0d = t746;
    *(uint8_t*)0x7fff001fee0c = t747;
    *(uint8_t*)0x7fff001fee0b = t748;
    *(uint8_t*)0x7fff001fee0a = t749;
    *(uint8_t*)0x7fff001fee09 = t750;
    *(uint64_t*)0x7fff001fee08 = v5077;

    // 0x141dcce64: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5136;

    // 0x141dcce6c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t751;
    *(uint8_t*)0x7fff001fed9e = t752;
    *(uint8_t*)0x7fff001fed9d = t753;
    *(uint8_t*)0x7fff001fed9c = t754;
    *(uint8_t*)0x7fff001fed9b = t755;
    *(uint8_t*)0x7fff001fed9a = t756;
    *(uint8_t*)0x7fff001fed99 = t757;
    *(uint64_t*)0x7fff001fed98 = v5149;

    // 0x141dccef2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5314;

    // 0x141dccf09: cmp r15, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x141dccf34: and edx, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x141dccf4d: cmp r13, rcx
    *(bytes<0>*)<sym> = t760;

    // 0x141dccf8d: cmp r13, rax
    *(bytes<0>*)<sym> = t761;

    // 0x141dccf9a: and r13d, edi
    *(bytes<0>*)<sym> = t762;

    // 0x141dccf9d: and r13d, edx
    *(bytes<0>*)<sym> = t763;

    // 0x141dccff0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5611;

    // 0x141dcd007: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t764;
    *(uint8_t*)0x7fff001fed8e = t765;
    *(uint8_t*)0x7fff001fed8d = t766;
    *(uint8_t*)0x7fff001fed8c = t767;
    *(uint8_t*)0x7fff001fed8b = t768;
    *(uint8_t*)0x7fff001fed8a = t769;
    *(uint8_t*)0x7fff001fed89 = t770;
    *(uint64_t*)0x7fff001fed88 = v5644;

    // 0x141dcd04e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t771;
    *(uint8_t*)0x7fff001fed96 = t772;
    *(uint8_t*)0x7fff001fed95 = t773;
    *(uint8_t*)0x7fff001fed94 = t774;
    *(uint8_t*)0x7fff001fed93 = t775;
    *(uint8_t*)0x7fff001fed92 = t776;
    *(uint8_t*)0x7fff001fed91 = t777;
    *(uint64_t*)0x7fff001fed90 = v5528;

    // 0x141dcd058: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t778;
    *(uint8_t*)0x7fff001fee2e = t779;
    *(uint8_t*)0x7fff001fee2d = t780;
    *(uint8_t*)0x7fff001fee2c = t781;
    *(uint8_t*)0x7fff001fee2b = t782;
    *(uint8_t*)0x7fff001fee2a = t783;
    *(uint8_t*)0x7fff001fee29 = t784;
    *(uint64_t*)0x7fff001fee28 = v5764;

    // 0x141dcd0b0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5844;

    // 0x141dcd0cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t785;
    *(uint8_t*)0x7fff001fedee = t786;
    *(uint8_t*)0x7fff001feded = t787;
    *(uint8_t*)0x7fff001fedec = t788;
    *(uint8_t*)0x7fff001fedeb = t789;
    *(uint8_t*)0x7fff001fedea = t790;
    *(uint8_t*)0x7fff001fede9 = t791;
    *(uint64_t*)0x7fff001fede8 = v5879;

    // 0x141dcd0eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t792;
    *(uint8_t*)0x7fff001fedf6 = t793;
    *(uint8_t*)0x7fff001fedf5 = t794;
    *(uint8_t*)0x7fff001fedf4 = t795;
    *(uint8_t*)0x7fff001fedf3 = t796;
    *(uint8_t*)0x7fff001fedf2 = t797;
    *(uint8_t*)0x7fff001fedf1 = t798;
    *(uint64_t*)0x7fff001fedf0 = v5914;

    // 0x141dcd106: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t799;
    *(uint8_t*)0x7fff001fee0e = t800;
    *(uint8_t*)0x7fff001fee0d = t801;
    *(uint8_t*)0x7fff001fee0c = t802;
    *(uint8_t*)0x7fff001fee0b = t803;
    *(uint8_t*)0x7fff001fee0a = t804;
    *(uint8_t*)0x7fff001fee09 = t805;
    *(uint64_t*)0x7fff001fee08 = v5949;

    // 0x141dcd152: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v6051;

    // 0x141dcd155: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v6041;

    // 0x141dcd1ae: mov qword ptr [r15 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6150;

    // 0x141dcd1e2: mov qword ptr [rcx + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t820;
    *(uint8_t*)0x7fff001fef96 = t821;
    *(uint8_t*)0x7fff001fef95 = t822;
    *(uint8_t*)0x7fff001fef94 = t823;
    *(uint8_t*)0x7fff001fef93 = t824;
    *(uint8_t*)0x7fff001fef92 = t825;
    *(uint8_t*)0x7fff001fef91 = t826;
    *(uint64_t*)0x7fff001fef90 = v6193;

    // 0x141dcd27c: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v6357;

    // 0x141dcd2b9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t834;
    *(uint8_t*)0x7fff001fefe6 = t835;
    *(uint8_t*)0x7fff001fefe5 = t836;
    *(uint8_t*)0x7fff001fefe4 = t837;
    *(uint8_t*)0x7fff001fefe3 = t838;
    *(uint8_t*)0x7fff001fefe2 = t839;
    *(uint8_t*)0x7fff001fefe1 = t840;
    *(uint64_t*)0x7fff001fefe0 = v6422;

    // 0x141dcd2cb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6441;

    // 0x141dcd2da: mov qword ptr [r12 + 0x1b0], r14
    *(uint8_t*)0x7fff001feff7 = t841;
    *(uint8_t*)0x7fff001feff6 = t842;
    *(uint8_t*)0x7fff001feff5 = t843;
    *(uint8_t*)0x7fff001feff4 = t844;
    *(uint8_t*)0x7fff001feff3 = t845;
    *(uint8_t*)0x7fff001feff2 = t846;
    *(uint8_t*)0x7fff001feff1 = t847;
    *(uint64_t*)0x7fff001feff0 = v6454;

    // 0x14043c98e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6577;

    // 0x14043c999: mov qword ptr [r12 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v6590;

    // 0x14043c9a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6577;

    // 0x1400520f9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t848;
    *(uint8_t*)0x7fff001fee46 = t849;
    *(uint8_t*)0x7fff001fee45 = t850;
    *(uint8_t*)0x7fff001fee44 = t851;
    *(uint8_t*)0x7fff001fee43 = t852;
    *(uint8_t*)0x7fff001fee42 = t853;
    *(uint8_t*)0x7fff001fee41 = t854;
    *(uint64_t*)0x7fff001fee40 = v6625;

    // 0x14005210a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t855;
    *(uint8_t*)0x7fff001feff6 = t856;
    *(uint8_t*)0x7fff001feff5 = t857;
    *(uint8_t*)0x7fff001feff4 = t858;
    *(uint8_t*)0x7fff001feff3 = t859;
    *(uint8_t*)0x7fff001feff2 = t860;
    *(uint8_t*)0x7fff001feff1 = t861;
    *(uint64_t*)0x7fff001feff0 = v6646;

    // 0x142a07044: push rbp
    *(uint8_t*)0x7fff001fee37 = t862;
    *(uint8_t*)0x7fff001fee36 = t863;
    *(uint8_t*)0x7fff001fee35 = t864;
    *(uint8_t*)0x7fff001fee34 = t865;
    *(uint8_t*)0x7fff001fee33 = t866;
    *(uint8_t*)0x7fff001fee32 = t867;
    *(uint8_t*)0x7fff001fee31 = t868;
    *(uint64_t*)0x7fff001fee30 = v6573;

    // 0x142a0710f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x142a07138: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6854;

    // 0x142a07192: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c0bf184c7c05d5e;

    // 0x142a0719f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7057;

    // 0x142a071b3: cmp r14, rcx
    *(bytes<0>*)<sym> = t869;

    // 0x142a071bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7096;

    // 0x142a071c1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t870;
    *(uint8_t*)0x7fff001fed56 = t871;
    *(uint8_t*)0x7fff001fed55 = t872;
    *(uint8_t*)0x7fff001fed54 = t873;
    *(uint8_t*)0x7fff001fed53 = t874;
    *(uint8_t*)0x7fff001fed52 = t875;
    *(uint8_t*)0x7fff001fed51 = t876;
    *(uint64_t*)0x7fff001fed50 = v7023;

    // 0x142a071cb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6709;

    // 0x142a07203: cmp r14, rdi
    *(bytes<0>*)<sym> = t877;

    // 0x142a07206: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t878;
    *(uint8_t*)0x7fff001fee2f = t878;

    // 0x142a07216: cmp r14, rdi
    *(bytes<0>*)<sym> = t879;

    // 0x142a0721c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7221;

    // 0x142a07262: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7293;

    // 0x142a07293: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t880;
    *(uint8_t*)0x7fff001fee06 = t881;
    *(uint8_t*)0x7fff001fee05 = t882;
    *(uint8_t*)0x7fff001fee04 = t883;
    *(uint8_t*)0x7fff001fee03 = t884;
    *(uint8_t*)0x7fff001fee02 = t885;
    *(uint8_t*)0x7fff001fee01 = t886;
    *(uint64_t*)0x7fff001fee00 = v7381;

    // 0x142a0736e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7289;

    // 0x142a07387: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7663;

    // 0x142a073a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t887;
    *(uint8_t*)0x7fff001fed5e = t888;
    *(uint8_t*)0x7fff001fed5d = t889;
    *(uint8_t*)0x7fff001fed5c = t890;
    *(uint8_t*)0x7fff001fed5b = t891;
    *(uint8_t*)0x7fff001fed5a = t892;
    *(uint8_t*)0x7fff001fed59 = t893;
    *(uint64_t*)0x7fff001fed58 = v7684;

    // 0x142a073b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t894;
    *(uint8_t*)0x7fff001fede6 = t895;
    *(uint8_t*)0x7fff001fede5 = t896;
    *(uint8_t*)0x7fff001fede4 = t897;
    *(uint8_t*)0x7fff001fede3 = t898;
    *(uint8_t*)0x7fff001fede2 = t899;
    *(uint8_t*)0x7fff001fede1 = t900;
    *(uint64_t*)0x7fff001fede0 = v6713;

    // 0x142a07408: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07410: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0742b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0x50;
    *(uint8_t*)0x7fff001fedb5 = 0x25;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0xb4;
    *(uint8_t*)0x7fff001fedb1 = 0x1e;
    *(uint64_t*)0x7fff001fedb0 = v7886;

    // 0x142a07559: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t901;
    *(uint8_t*)0x7fff001fed76 = t902;
    *(uint8_t*)0x7fff001fed75 = t903;
    *(uint8_t*)0x7fff001fed74 = t904;
    *(uint8_t*)0x7fff001fed73 = t905;
    *(uint8_t*)0x7fff001fed72 = t906;
    *(uint8_t*)0x7fff001fed71 = t907;
    *(uint64_t*)0x7fff001fed70 = v8241;

    // 0x142a07576: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t908;
    *(uint8_t*)0x7fff001fedce = t909;
    *(uint8_t*)0x7fff001fedcd = t910;
    *(uint8_t*)0x7fff001fedcc = t911;
    *(uint8_t*)0x7fff001fedcb = t912;
    *(uint8_t*)0x7fff001fedca = t913;
    *(uint8_t*)0x7fff001fedc9 = t914;
    *(uint64_t*)0x7fff001fedc8 = v8283;

    // 0x142a0757f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t915;
    *(uint8_t*)0x7fff001fedee = t916;
    *(uint8_t*)0x7fff001feded = t917;
    *(uint8_t*)0x7fff001fedec = t918;
    *(uint8_t*)0x7fff001fedeb = t919;
    *(uint8_t*)0x7fff001fedea = t920;
    *(uint8_t*)0x7fff001fede9 = t921;
    *(uint64_t*)0x7fff001fede8 = v8296;

    // 0x142a07588: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t922;
    *(uint8_t*)0x7fff001fed96 = t923;
    *(uint8_t*)0x7fff001fed95 = t924;
    *(uint8_t*)0x7fff001fed94 = t925;
    *(uint8_t*)0x7fff001fed93 = t926;
    *(uint8_t*)0x7fff001fed92 = t927;
    *(uint8_t*)0x7fff001fed91 = t928;
    *(uint64_t*)0x7fff001fed90 = v8309;

    // 0x142a07597: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t929;
    *(uint8_t*)0x7fff001fed8e = t930;
    *(uint8_t*)0x7fff001fed8d = t931;
    *(uint8_t*)0x7fff001fed8c = t932;
    *(uint8_t*)0x7fff001fed8b = t933;
    *(uint8_t*)0x7fff001fed8a = t934;
    *(uint8_t*)0x7fff001fed89 = t935;
    *(uint64_t*)0x7fff001fed88 = v8322;

    // 0x142a075a1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7682;

    // 0x142a075b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t936;
    *(uint8_t*)0x7fff001fed86 = t937;
    *(uint8_t*)0x7fff001fed85 = t938;
    *(uint8_t*)0x7fff001fed84 = t939;
    *(uint8_t*)0x7fff001fed83 = t940;
    *(uint8_t*)0x7fff001fed82 = t941;
    *(uint8_t*)0x7fff001fed81 = t942;
    *(uint64_t*)0x7fff001fed80 = v8350;

    // 0x142a075c5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8363;

    // 0x142a075db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8380;

    // 0x142a07612: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t943;
    *(uint8_t*)0x7fff001ff00e = t944;
    *(uint8_t*)0x7fff001ff00d = t945;
    *(uint8_t*)0x7fff001ff00c = t946;
    *(uint8_t*)0x7fff001ff00b = t947;
    *(uint8_t*)0x7fff001ff00a = t948;
    *(uint8_t*)0x7fff001ff009 = t949;
    *(uint64_t*)0x7fff001ff008 = v7995;

    // 0x142a0762c: cmp rbx, rax
    *(bytes<0>*)<sym> = t950;

    // 0x142a07658: and edx, esi
    *(bytes<0>*)<sym> = t951;

    // 0x142a0765a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t952;
    *(uint8_t*)0x7fff001fedde = t953;
    *(uint8_t*)0x7fff001feddd = t954;
    *(uint8_t*)0x7fff001feddc = t955;
    *(uint8_t*)0x7fff001feddb = t956;
    *(uint8_t*)0x7fff001fedda = t957;
    *(uint8_t*)0x7fff001fedd9 = t958;
    *(uint64_t*)0x7fff001fedd8 = v8526;

    // 0x142a07669: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xf8;
    *(uint8_t*)0x7fff001fed7d = 0xbc;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0x9d;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v8555;

    // 0x142a07776: mov r8d, edi
    *(bytes<0>*)<sym> = t959;

    // 0x142a0777c: and r8d, r11d
    *(bytes<0>*)<sym> = t960;

    // 0x142a0777f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t961;
    *(uint8_t*)0x7fff001fee0e = t962;
    *(uint8_t*)0x7fff001fee0d = t963;
    *(uint8_t*)0x7fff001fee0c = t964;
    *(uint8_t*)0x7fff001fee0b = t965;
    *(uint8_t*)0x7fff001fee0a = t966;
    *(uint8_t*)0x7fff001fee09 = t967;
    *(uint64_t*)0x7fff001fee08 = v8876;

    // 0x142a077c0: and r8d, r11d
    *(bytes<0>*)<sym> = t968;

    // 0x142a077c3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t969;
    *(uint8_t*)0x7fff001fee16 = t970;
    *(uint8_t*)0x7fff001fee15 = t971;
    *(uint8_t*)0x7fff001fee14 = t972;
    *(uint8_t*)0x7fff001fee13 = t973;
    *(uint8_t*)0x7fff001fee12 = t974;
    *(uint8_t*)0x7fff001fee11 = t975;
    *(uint64_t*)0x7fff001fee10 = v8963;

    // 0x142a077d1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t976;
    *(uint8_t*)0x7fff001feda6 = t977;
    *(uint8_t*)0x7fff001feda5 = t978;
    *(uint8_t*)0x7fff001feda4 = t979;
    *(uint8_t*)0x7fff001feda3 = t980;
    *(uint8_t*)0x7fff001feda2 = t981;
    *(uint8_t*)0x7fff001feda1 = t982;
    *(uint64_t*)0x7fff001feda0 = v8992;

    // 0x142a077f2: mov ecx, edi
    *(bytes<0>*)<sym> = t959;

    // 0x142a077ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t983;
    *(uint8_t*)0x7fff001fedf6 = t984;
    *(uint8_t*)0x7fff001fedf5 = t985;
    *(uint8_t*)0x7fff001fedf4 = t986;
    *(uint8_t*)0x7fff001fedf3 = t987;
    *(uint8_t*)0x7fff001fedf2 = t988;
    *(uint8_t*)0x7fff001fedf1 = t989;
    *(uint64_t*)0x7fff001fedf0 = v9054;

    // 0x142a07813: movzx ecx, cl
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t991;

    // 0x142a07816: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t992;
    *(uint8_t*)0x7fff001fedae = t993;
    *(uint8_t*)0x7fff001fedad = t994;
    *(uint8_t*)0x7fff001fedac = t995;
    *(uint8_t*)0x7fff001fedab = t996;
    *(uint8_t*)0x7fff001fedaa = t997;
    *(uint8_t*)0x7fff001feda9 = t998;
    *(uint64_t*)0x7fff001feda8 = v9087;

    // 0x142a078d8: mov r11d, r14d
    *(bytes<0>*)<sym> = t999;

    // 0x142a078e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9319;

    // 0x142a0792d: cmp r15, rcx
    *(bytes<0>*)<sym> = t1000;

    // 0x142a0793a: movzx ecx, dl
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x142a0793d: and r10d, ecx
    *(bytes<0>*)<sym> = t1003;

    // 0x142a079a7: mov ecx, r9d
    *(bytes<0>*)<sym> = t1004;

    // 0x142a079c1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t1005;
    *(uint8_t*)0x7fff001fee1e = t1006;
    *(uint8_t*)0x7fff001fee1d = t1007;
    *(uint8_t*)0x7fff001fee1c = t1008;
    *(uint8_t*)0x7fff001fee1b = t1009;
    *(uint8_t*)0x7fff001fee1a = t1010;
    *(uint8_t*)0x7fff001fee19 = t1011;
    *(uint64_t*)0x7fff001fee18 = v9619;

    // 0x142a079e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1012;
    *(uint8_t*)0x7fff001fedf6 = t1013;
    *(uint8_t*)0x7fff001fedf5 = t1014;
    *(uint8_t*)0x7fff001fedf4 = t1015;
    *(uint8_t*)0x7fff001fedf3 = t1016;
    *(uint8_t*)0x7fff001fedf2 = t1017;
    *(uint8_t*)0x7fff001fedf1 = t1018;
    *(uint64_t*)0x7fff001fedf0 = v9669;

    // 0x142a07a1e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1019;
    *(uint8_t*)0x7fff001fedee = t1020;
    *(uint8_t*)0x7fff001feded = t1021;
    *(uint8_t*)0x7fff001fedec = t1022;
    *(uint8_t*)0x7fff001fedeb = t1023;
    *(uint8_t*)0x7fff001fedea = t1024;
    *(uint8_t*)0x7fff001fede9 = t1025;
    *(uint64_t*)0x7fff001fede8 = v9756;

    // 0x142a07a30: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t1005;
    *(uint8_t*)0x7fff001fee46 = t1006;
    *(uint8_t*)0x7fff001fee45 = t1007;
    *(uint8_t*)0x7fff001fee44 = t1008;
    *(uint8_t*)0x7fff001fee43 = t1009;
    *(uint8_t*)0x7fff001fee42 = t1010;
    *(uint8_t*)0x7fff001fee41 = t1011;
    *(uint64_t*)0x7fff001fee40 = v9619;

    // 0x142a07a33: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1026;
    *(uint8_t*)0x7fff001fee4e = t1027;
    *(uint8_t*)0x7fff001fee4d = t1028;
    *(uint8_t*)0x7fff001fee4c = t1029;
    *(uint8_t*)0x7fff001fee4b = t1030;
    *(uint8_t*)0x7fff001fee4a = t1031;
    *(uint8_t*)0x7fff001fee49 = t1032;
    *(uint64_t*)0x7fff001fee48 = v9778;

    // 0x142a07a8e: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t1033;
    *(uint8_t*)0x7fff001fee76 = t1034;
    *(uint8_t*)0x7fff001fee75 = t1035;
    *(uint8_t*)0x7fff001fee74 = t1036;
    *(uint8_t*)0x7fff001fee73 = t1037;
    *(uint8_t*)0x7fff001fee72 = t1038;
    *(uint8_t*)0x7fff001fee71 = t1039;
    *(uint64_t*)0x7fff001fee70 = v9898;

    // 0x142a07ab9: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07ac6: cmp r11, r15
    *(bytes<0>*)<sym> = v9941;

    // 0x142a07ae7: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1040;
    *(uint8_t*)0x7fff001fef2e = t1041;
    *(uint8_t*)0x7fff001fef2d = t1042;
    *(uint8_t*)0x7fff001fef2c = t1043;
    *(uint8_t*)0x7fff001fef2b = t1044;
    *(uint8_t*)0x7fff001fef2a = t1045;
    *(uint8_t*)0x7fff001fef29 = t1046;
    *(uint64_t*)0x7fff001fef28 = v10032;

    // 0x142a07b79: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1047;
    *(uint8_t*)0x7fff001fef36 = t1048;
    *(uint8_t*)0x7fff001fef35 = t1049;
    *(uint8_t*)0x7fff001fef34 = t1050;
    *(uint8_t*)0x7fff001fef33 = t1051;
    *(uint8_t*)0x7fff001fef32 = t1052;
    *(uint8_t*)0x7fff001fef31 = t1053;
    *(uint64_t*)0x7fff001fef30 = v10228;

    // 0x142a07b9e: movzx esi, sil
    *(bytes<0>*)<sym> = t1054;
    *(bytes<0>*)<sym> = t1055;

    // 0x142a07bb3: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1056;
    *(uint8_t*)0x7fff001fef96 = t1057;
    *(uint8_t*)0x7fff001fef95 = t1058;
    *(uint8_t*)0x7fff001fef94 = t1059;
    *(uint8_t*)0x7fff001fef93 = t1060;
    *(uint8_t*)0x7fff001fef92 = t1061;
    *(uint8_t*)0x7fff001fef91 = t1062;
    *(uint64_t*)0x7fff001fef90 = v10286;

    // 0x142a07c3e: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1063;
    *(uint8_t*)0x7fff001fefb6 = t1064;
    *(uint8_t*)0x7fff001fefb5 = t1065;
    *(uint8_t*)0x7fff001fefb4 = t1066;
    *(uint8_t*)0x7fff001fefb3 = t1067;
    *(uint8_t*)0x7fff001fefb2 = t1068;
    *(uint8_t*)0x7fff001fefb1 = t1069;
    *(uint64_t*)0x7fff001fefb0 = v10459;

    // 0x142a07cc6: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1070;
    *(uint8_t*)0x7fff001fefde = t1071;
    *(uint8_t*)0x7fff001fefdd = t1072;
    *(uint8_t*)0x7fff001fefdc = t1073;
    *(uint8_t*)0x7fff001fefdb = t1074;
    *(uint8_t*)0x7fff001fefda = t1075;
    *(uint8_t*)0x7fff001fefd9 = t1076;
    *(uint64_t*)0x7fff001fefd8 = v10616;

    // 0x142a07cd4: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1077;
    *(uint8_t*)0x7fff001feff6 = t1078;
    *(uint8_t*)0x7fff001feff5 = t1079;
    *(uint8_t*)0x7fff001feff4 = t1080;
    *(uint8_t*)0x7fff001feff3 = t1081;
    *(uint8_t*)0x7fff001feff2 = t1082;
    *(uint8_t*)0x7fff001feff1 = t1083;
    *(uint64_t*)0x7fff001feff0 = v10635;

    // 0x1403d1f90: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1f95;

    // 0x1403d1f9d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d1fa1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1084;
    *(uint8_t*)0x7fff001feff6 = t1085;
    *(uint8_t*)0x7fff001feff5 = t1086;
    *(uint8_t*)0x7fff001feff4 = t1087;
    *(uint8_t*)0x7fff001feff3 = t1088;
    *(uint8_t*)0x7fff001feff2 = t1089;
    *(uint8_t*)0x7fff001feff1 = t1090;
    *(uint64_t*)0x7fff001feff0 = v10898;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1091;
    *(uint8_t*)0x7fff001fefee = t1092;
    *(uint8_t*)0x7fff001fefed = t1093;
    *(uint8_t*)0x7fff001fefec = t1094;
    *(uint8_t*)0x7fff001fefeb = t1095;
    *(uint8_t*)0x7fff001fefea = t1096;
    *(uint8_t*)0x7fff001fefe9 = t1097;
    *(uint64_t*)0x7fff001fefe8 = v10906;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1098;
    *(uint8_t*)0x7fff001fefe6 = t1099;
    *(uint8_t*)0x7fff001fefe5 = t1100;
    *(uint8_t*)0x7fff001fefe4 = t1101;
    *(uint8_t*)0x7fff001fefe3 = t1102;
    *(uint8_t*)0x7fff001fefe2 = t1103;
    *(uint8_t*)0x7fff001fefe1 = t1104;
    *(uint64_t*)0x7fff001fefe0 = v10938;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1105;
    *(uint8_t*)0x7fff001fefde = t1106;
    *(uint8_t*)0x7fff001fefdd = t1107;
    *(uint8_t*)0x7fff001fefdc = t1108;
    *(uint8_t*)0x7fff001fefdb = t1109;
    *(uint8_t*)0x7fff001fefda = t1110;
    *(uint8_t*)0x7fff001fefd9 = t1111;
    *(uint64_t*)0x7fff001fefd8 = v10936;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1112;
    *(uint8_t*)0x7fff001fefa6 = t1113;
    *(uint8_t*)0x7fff001fefa5 = t1114;
    *(uint8_t*)0x7fff001fefa4 = t1115;
    *(uint8_t*)0x7fff001fefa3 = t1116;
    *(uint8_t*)0x7fff001fefa2 = t1117;
    *(uint8_t*)0x7fff001fefa1 = t1118;
    *(uint64_t*)0x7fff001fefa0 = v11020;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1119;
    *(uint8_t*)0x7fff001fef9e = t1120;
    *(uint8_t*)0x7fff001fef9d = t1121;
    *(uint8_t*)0x7fff001fef9c = t1122;
    *(uint8_t*)0x7fff001fef9b = t1123;
    *(uint8_t*)0x7fff001fef9a = t1124;
    *(uint8_t*)0x7fff001fef99 = t1125;
    *(uint64_t*)0x7fff001fef98 = v11057;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1126;
    *(uint8_t*)0x7fff001fef96 = t1127;
    *(uint8_t*)0x7fff001fef95 = t1128;
    *(uint8_t*)0x7fff001fef94 = t1129;
    *(uint8_t*)0x7fff001fef93 = t1130;
    *(uint8_t*)0x7fff001fef92 = t1131;
    *(uint8_t*)0x7fff001fef91 = t1132;
    *(uint64_t*)0x7fff001fef90 = v11070;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1133;
```
