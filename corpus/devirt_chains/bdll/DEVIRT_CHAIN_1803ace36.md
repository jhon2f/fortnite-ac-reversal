# Devirtualized pseudocode — chain bdll_1803ace36

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ace36` |
| seed | `0x5bee712f11241a7f` |
| insns_emulated | `3906` |
| expected_insns | `852` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37ec8784c72815cf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1355 |
| raw mem_writes | 6713 |
| stmts after lifting | 3398 |
| constant-only writes before fold | 1631 |
| constant-only writes after fold  | 1631 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1121 |
| CSE duplicate RHS avoided | 100 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x37ec8784c7280341
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x37ec8784c72815d1
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x1)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v2975 ^ v2055)
    t5 = (v3879 ^ v3877)
    t6 = (v3883 * v3877)
    t7 = (v3894 >> 0x3c)
    t8 = (v3903 >> 0x20)
    t9 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t10 = (v3921 ^ v3919)
   t11 = (v3925 * v3919)
   t12 = (v3936 >> 0x3c)
   t13 = (v3945 >> 0x20)
   t14 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t15 = (v3912 ^ v3890)
   t16 = (v3961 * v3877)
   t17 = (v3954 ^ v3932)
   t18 = (v3972 * v3919)
   t19 = (v3968 ^ v3979)
   t20 = (v3990 ^ v3983)
   t21 = (v4001 ^ v3999)
   t22 = (v4003 * v3999)
   t23 = (v4014 >> 0x3c)
   t24 = (v4023 >> 0x20)
   t25 = (v4025 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t26 = (v4032 ^ v4010)
   t27 = (v4039 * v3999)
   t28 = (v4046 ^ v3979)
   t29 = (v4057 ^ v4050)
   t30 = (v4066 | v3992)
   t31 = concat(0x0, ((v4154 == 1) ? 0x1 : 0x0))
   t32 = (v4182 ^ v4169)
   t33 = (v4184 * v4169)
   t34 = (v4195 >> 0x3c)
   t35 = (v4204 >> 0x20)
   t36 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t37 = (v4213 ^ v4191)
   t38 = (v4220 * v4169)
   t39 = concat(0x0, (0x1 & ((v4154 == 1) ? 0x1 : 0x0)))
   t40 = (v4227 ^ v3979)
   t41 = (v4245 ^ v4238)
   t42 = concat(0x0, ((v4252 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4270)
   t44 = zext<?>(v4273)
   t45 = (v4296 ^ v4294)
   t46 = (v4298 * v4294)
   t47 = (v4309 >> 0x3c)
   t48 = (v4318 >> 0x20)
   t49 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t50 = (v4327 ^ v4305)
   t51 = (v4334 * v4294)
   t52 = (v4341 ^ v3979)
   t53 = (v4371 + v4345)
   t54 = (v4373 + v4363)
   t55 = (v4381 * v4281)
   t56 = (v4147 + v4389)
   t57 = (v4363 - v4389)
   t58 = (v4426 ^ v4424)
   t59 = (v4430 * v4424)
   t60 = (v4441 >> 0x3c)
   t61 = (v4450 >> 0x20)
   t62 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t63 = (v4468 ^ v4466)
   t64 = (v4470 * v4466)
   t65 = (v4481 >> 0x3c)
   t66 = (v4490 >> 0x20)
   t67 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t68 = (v4459 ^ v4437)
   t69 = (v4506 * v4424)
   t70 = (v4499 ^ v4477)
   t71 = (v4517 * v4466)
   t72 = (v4513 ^ v4524)
   t73 = (v4535 ^ v4528)
   t74 = (v4557 ^ v4555)
   t75 = (v4559 * v4555)
   t76 = (v4570 >> 0x3c)
   t77 = (v4579 >> 0x20)
   t78 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t79 = (v4588 ^ v4566)
   t80 = (v4595 * v4555)
   t81 = (v4602 ^ v4524)
   t82 = (v4613 ^ v4606)
   t83 = (v4637 ^ v4635)
   t84 = (v4652 * v4635)
   t85 = (v4663 >> 0x3c)
   t86 = (v4672 >> 0x20)
   t87 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t88 = (v4681 ^ v4659)
   t89 = (v4688 * v4635)
   t90 = (v4695 ^ v4524)
   t91 = (v4706 ^ v4699)
   t92 = (v4748 + v4412)
   t93 = (v4775 | v4537)
   t94 = (v4777 | v4715)
   t95 = concat(0x0, ((v4796 == 1) ? 0x1 : 0x0))
   t96 = (v4639 ^ v4800)
   t97 = (v4802 * v4800)
   t98 = (v4813 >> 0x3c)
   t99 = (v4822 >> 0x20)
  t100 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
  t101 = zext<?>(v4961)
  t102 = (v4831 ^ v4809)
  t103 = (v4980 * v4800)
  t104 = (v4987 ^ v4524)
  t105 = (v4412 + v4991)
  t106 = (v5009 - v4771)
  t107 = (v5019 + v5011)
  t108 = (v5021 * v4962)
  t109 = (v5054 + v5035)
  t110 = (v4771 + v5029)
  t111 = (v5056 + v5058)
  t112 = (v4412 - v5058)
  t113 = (v5116 + v5068)
  t114 = (v5060 + v5295)
  t115 = (v5580 - v4393)
  t116 = (v5582 - v4771)
  t117 = (v5590 - v5029)
  t118 = (v5598 - v5295)
  t119 = (v5606 + v5614)
  t120 = (v5429 - v5666)
  t121 = (v5678 | v5680)
  t122 = (v5668 * v5682)
  t123 = -(v5666)
  t124 = (v5717 - v5700)
  t125 = (v5735 + v5700)
  t126 = (v5666 + v5739)
  t127 = -(v5739)
  t128 = (v5777 - v5775)
  t129 = concat(extract<63:8>(v5682), 0xf8)
  t130 = concat(extract<63:8>(v5295), 0x0)
  t131 = (v5809 | v5676)
  t132 = (v5816 | v4274)
  t133 = (v5823 * v5779)
  t134 = (v5836 - v5775)
  t135 = (v5838 - v5830)
  t136 = (v5779 - v5830)
  t137 = (v5830 + v5775)
  t138 = (v5862 + v5870)
  t139 = (v5854 - v5870)
  t140 = (v4888 - v5944)
  t141 = (v5954 | v4149)
  t142 = concat(extract<63:8>(v5956), ((v5961 == 0) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5956), (((v5961 == 0) ? 0x1 : 0x0) & 0xf8))
  t144 = zext<?>(v5980)
  t145 = (v5981 | v5682)
  t146 = (v5983 * v5946)
  t147 = (v5994 - v5944)
  t148 = (v5996 - v5990)
  t149 = (v5946 - v5990)
  t150 = (v5990 + v5944)
  t151 = (v6020 + v6030)
  t152 = (v6012 - v6030)
  t153 = (v6064 | v4615)
  t154 = (v5834 - v6073)
  t155 = concat(extract<63:8>(v6034), 0xf8)
  t156 = (v6066 | v4537)
  t157 = concat(extract<63:8>(v6121), ((v6117 == 0) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v6121), (((v6117 == 0) ? 0x1 : 0x0) & 0xf8))
  t159 = zext<?>(v6184)
  t160 = (v6185 | v6083)
  t161 = (v6075 * v6187)
  t162 = (v6194 + v6073)
  t163 = (v5944 - v6227)
  t164 = (v6219 * v6237)
  t165 = (v6272 * v6237)
  t166 = (v6237 | v6253)
  t167 = (v6229 * v6284)
  t168 = (v5406 - v6227)
  t169 = (v6297 - v6291)
  t170 = (v6305 * v6313)
  t171 = (v6315 + v6291)
  t172 = (v6295 + v6319)
  t173 = -(v6319)
  t174 = (v6345 + v6327)
  t175 = (v6372 * v6187)
  t176 = (v6380 + v6370)
  t177 = (v6403 - v6405)
  t178 = (v6407 * v6187)
  t179 = (v6415 + v6405)
  t180 = (v6438 - v6440)
  t181 = (v6442 * v6187)
  t182 = (v6450 + v6440)
  t183 = -(v6483)
  t184 = (v6487 * v6284)
  t185 = (v6616 - v6483)
  t186 = (v6618 - v6495)
  t187 = (v6626 * v6541)
  t188 = (v6634 + v6495)
  t189 = (v6483 + v6638)
  t190 = -(v6638)
  t191 = (v6662 + v6646)
  t192 = (v6685 - v6239)
  t193 = (v6695 + v6687)
  t194 = (v6697 * v6541)
  t195 = (v5572 - v6239)
  t196 = (v6709 - v6705)
  t197 = (v6717 + v6725)
  t198 = (v6239 + v5035)
  t199 = (v6735 + v6705)
  t200 = (v6751 + v6743)
  t201 = (v6795 - v6803)
  t202 = (v6813 + v6805)
  t203 = (v6803 + v6793)
  t204 = (v6831 + v6823)
  t205 = (v6815 * v6541)
  t206 = (v6833 + v6841)
  t207 = (v6864 + v4991)
  t208 = (v6866 * v4962)
  t209 = (v6892 + v6874)
  t210 = (v6925 - v6280)
  t211 = (v6935 + v6927)
  t212 = (v6937 * v6541)
  t213 = (v6927 - v6945)
  t214 = (v6957 + v6949)
  t215 = (v6949 - v6967)
  t216 = (v6983 + v6280)
  t217 = (v6991 + v6945)
  t218 = (v6999 + v6967)
  t219 = (v7015 + v5641)
  t220 = (v6890 + v7023)
  t221 = (v7031 + 0x3afa2)
  t222 = (v7193 * v7191)
  t223 = (v7199 >> 0x20)
  t224 = (v7208 >> 0x3c)
  t225 = (v7201 >> (zext<64>(extract<7:0>(v7210)) & 0x3f))
  t226 = (v7217 ^ v7195)
  t227 = (v7224 * v7191)
  t228 = (v7231 ^ v7091)
  t229 = (v7242 * v7235)
  t230 = (v7248 ^ v7244)
  t231 = (v7257 * v7235)
  t232 = (v7263 ^ v7259)
  t233 = (v7272 * v7235)
  t234 = (v7278 ^ v7274)
  t235 = (v7287 * v7235)
  t236 = (v7293 ^ v7289)
  t237 = (v7312 * v7189)
  t238 = extract<127:64>((zext<?>(v7312) * zext<?>(v7189)))
  t239 = extract<63:0>(bvudiv(concat(v7315, v7314), zext<?>(v7280)))
  t240 = extract<63:0>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t241 = (v7332 * v7189)
  t242 = extract<127:64>((zext<?>(v7332) * zext<?>(v7189)))
  t243 = (v7351 >> (zext<64>(extract<7:0>(v7250)) & 0x3f))
  t244 = extract<63:0>(bvudiv(concat(v7360, v7334), zext<?>(v7280)))
  t245 = extract<63:0>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t246 = zext<?>(v7435)
  t247 = (v8134 ^ v8132)
  t248 = (v8136 * v8132)
  t249 = (v8147 >> 0x3c)
  t250 = (v8156 >> 0x20)
  t251 = (v8158 >> (zext<64>(extract<7:0>(v8149)) & 0x3f))
  t252 = (v8165 ^ v8143)
  t253 = (v8181 ^ v8179)
  t254 = (v8183 * v8179)
  t255 = (v8194 >> 0x3c)
  t256 = (v8203 >> 0x20)
  t257 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t258 = (v8172 * v8132)
  t259 = (v8212 ^ v8190)
  t260 = (v8223 * v8179)
  t261 = (v8230 ^ v8219)
  t262 = (v8243 ^ v8241)
  t263 = (v8245 * v8241)
  t264 = (v8256 >> 0x3c)
  t265 = (v8265 >> 0x20)
  t266 = (v8267 >> (zext<64>(extract<7:0>(v8258)) & 0x3f))
  t267 = (v8281 + v8234)
  t268 = (v8274 ^ v8252)
  t269 = (v8291 * v8241)
  t270 = (v8298 ^ v8219)
  t271 = (v8309 ^ v8302)
  t272 = (v8320 ^ v8318)
  t273 = (v8322 * v8318)
  t274 = (v8333 >> 0x3c)
  t275 = (v8342 >> 0x20)
  t276 = (v8344 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t277 = (v8351 ^ v8329)
  t278 = (v8358 * v8318)
  t279 = (v8365 ^ v8219)
  t280 = (v8376 ^ v8369)
  t281 = (v8378 | v8311)
  t282 = concat(0x0, ((v8397 == 1) ? 0x1 : 0x0))
  t283 = (v8403 ^ v8401)
  t284 = (v8405 * v8401)
  t285 = (v8416 >> 0x3c)
  t286 = (v8425 >> 0x20)
  t287 = (v8427 >> (zext<64>(extract<7:0>(v8418)) & 0x3f))
  t288 = (v8434 ^ v8412)
  t289 = (v8441 * v8401)
  t290 = (v8448 ^ v8219)
  t291 = concat(0x0, ((v8474 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v8478)
  t293 = (v8479 * v8283)
  t294 = -(v8560)
  t295 = (v8600 ^ v8598)
  t296 = (v8602 * v8598)
  t297 = (v8613 >> 0x3c)
  t298 = (v8622 >> 0x20)
  t299 = (v8624 >> (zext<64>(extract<7:0>(v8615)) & 0x3f))
  t300 = (v8596 - v8486)
  t301 = (v8631 ^ v8609)
  t302 = (v8646 * v8598)
  t303 = (v8659 ^ v8657)
  t304 = (v8661 * v8657)
  t305 = (v8672 >> 0x3c)
  t306 = (v8681 >> 0x20)
  t307 = (v8683 >> (zext<64>(extract<7:0>(v8674)) & 0x3f))
  t308 = (v8690 ^ v8668)
  t309 = (v8697 * v8657)
  t310 = (v8704 ^ v8653)
  t311 = (v8715 ^ v8708)
  t312 = (v8726 ^ v8724)
  t313 = (v8728 * v8724)
  t314 = (v8739 >> 0x3c)
  t315 = (v8748 >> 0x20)
  t316 = (v8750 >> (zext<64>(extract<7:0>(v8741)) & 0x3f))
  t317 = (v8757 ^ v8735)
  t318 = (v8768 * v8724)
  t319 = (v8775 ^ v8653)
  t320 = (v8786 ^ v8779)
  t321 = (v8788 | v8717)
  t322 = concat(extract<63:8>(v8779), ((v8800 == 1) ? 0x1 : 0x0))
  t323 = (v8817 ^ v8815)
  t324 = (v8819 * v8815)
  t325 = (v8830 >> 0x3c)
  t326 = (v8839 >> 0x20)
  t327 = (v8841 >> (zext<64>(extract<7:0>(v8832)) & 0x3f))
  t328 = concat(0x0, (0x1 & ((v8800 == 1) ? 0x1 : 0x0)))
  t329 = (v8848 ^ v8826)
  t330 = (v8862 * v8815)
  t331 = (v8869 ^ v8653)
  t332 = (v8880 ^ v8873)
  t333 = concat(0x0, ((v8894 == 1) ? 0x1 : 0x0))
  t334 = (v8913 ^ v8911)
  t335 = (v8915 * v8911)
  t336 = (v8926 >> 0x3c)
  t337 = (v8935 >> 0x20)
  t338 = (v8937 >> (zext<64>(extract<7:0>(v8928)) & 0x3f))
  t339 = zext<?>(v8952)
  t340 = zext<?>(v8955)
  t341 = (v8944 ^ v8922)
  t342 = (v8974 * v8911)
  t343 = (v8981 ^ v8653)
  t344 = (v8992 - v8764)
  t345 = (v9002 + v8985)
  t346 = (v9004 + v8994)
  t347 = (v9012 * v8956)
  t348 = (v8994 - v9020)
  t349 = (v9077 ^ v9075)
  t350 = (v9079 * v9075)
  t351 = (v9090 >> 0x3c)
  t352 = (v9099 >> 0x20)
  t353 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t354 = (v9115 + v9063)
  t355 = (v9108 ^ v9086)
  t356 = (v9125 * v9075)
  t357 = (v9138 ^ v9136)
  t358 = (v9140 * v9136)
  t359 = (v9151 >> 0x3c)
  t360 = (v9160 >> 0x20)
  t361 = (v9162 >> (zext<64>(extract<7:0>(v9153)) & 0x3f))
  t362 = (v9169 ^ v9147)
  t363 = (v9176 * v9136)
  t364 = (v9183 ^ v9132)
  t365 = (v9196 ^ v9194)
  t366 = (v9198 * v9194)
  t367 = (v9209 >> 0x3c)
  t368 = (v9218 >> 0x20)
  t369 = (v9220 >> (zext<64>(extract<7:0>(v9211)) & 0x3f))
  t370 = (v9234 ^ v9187)
  t371 = (v9227 ^ v9205)
  t372 = (v9243 * v9194)
  t373 = (v9250 ^ v9132)
  t374 = (v9261 ^ v9254)
  t375 = (v9263 | v9236)
  t376 = concat(0x1d4219, ((v9301 == 1) ? 0x1 : 0x0))
  t377 = (v9307 ^ v9305)
  t378 = (v9309 * v9305)
  t379 = (v9320 >> 0x3c)
  t380 = (v9329 >> 0x20)
  t381 = (v9331 >> (zext<64>(extract<7:0>(v9322)) & 0x3f))
  t382 = (v9338 ^ v9316)
  t383 = (v9345 * v9305)
  t384 = (v9352 ^ v9132)
  t385 = concat(0x0, ((v9385 == 1) ? 0x1 : 0x0))
  t386 = (v9400 ^ v9398)
  t387 = (v9402 * v9398)
  t388 = (v9413 >> 0x3c)
  t389 = (v9422 >> 0x20)
  t390 = (v9424 >> (zext<64>(extract<7:0>(v9415)) & 0x3f))
  t391 = (v9431 ^ v9409)
  t392 = (v9438 * v9398)
  t393 = (v9445 ^ v9132)
  t394 = (v9020 + v8764)
  t395 = (v9449 - v8486)
  t396 = (v9472 - v9456)
  t397 = (v9490 + v9482)
  t398 = (v8486 + v9502)
  t399 = (v9456 + v9515)
  t400 = (v9562 - v9564)
  t401 = concat(extract<63:8>(v9409), 0x16)
  t402 = (v9594 | v8795)
  t403 = concat(extract<63:8>(v9596), ((v9601 == 0) ? 0x1 : 0x0))
  t404 = concat(extract<63:8>(v9596), (((v9601 == 0) ? 0x1 : 0x0) & 0x16))
  t405 = zext<?>(v9620)
  t406 = (v9623 * v9566)
  t407 = (v9630 + v9564)
  t408 = (v9669 >> 0x6)
  t409 = (v9678 & v9671)
  t410 = zext<?>(v9687)
  t411 = zext<?>(v9695)
  t412 = zext<?>(v9698)
  t413 = zext<?>(v9706)
  t414 = (v9707 | v9688)
  t415 = (v9680 | v9714)
  t416 = (v9714 << 0x26)
  t417 = zext<?>(v9735)
  t418 = zext<?>(v9738)
  t419 = (v9739 << 0x20)
  t420 = (v9746 | v9728)
  t421 = (v9760 & v9753)
  t422 = (v9753 + v8128)
  t423 = (v9753 & v8128)
  t424 = (v9769 - v9771)
  t425 = (v9778 & v9788)
  t426 = (v8128 >> 0x27)
  t427 = (v9721 >> 0x1)
  t428 = zext<?>(v9811)
  t429 = zext<?>(v9814)
  t430 = zext<?>(v9830)
  t431 = (v9780 & v9788)
  t432 = zext<?>(v9854)
  t433 = (v9855 << 0x27)
  t434 = (v9839 | v9863)
  t435 = (v9877 & v9870)
  t436 = (v9863 >> 0x2a)
  t437 = zext<?>(v9893)
  t438 = (v9886 * v9898)
  t439 = extract<127:64>((zext<?>(v9886) * 0x4a422c0000000000))
  t440 = (v9911 * v9909)
  t441 = extract<127:64>((zext<?>(v9911) * 0x1a0bdc692392908b))
  t442 = zext<?>(v9918)
  t443 = (v9913 + v9905)
  t444 = zext<?>(v9935)
  t445 = (v9927 + v9944)
  t446 = (v9944 & v9927)
  t447 = (v9948 + v9948)
  t448 = (v9946 - v9955)
  t449 = zext<?>(v9973)
  t450 = (v9981 >> 0x27)
  t451 = zext<?>(v9990)
  t452 = (v9998 & v9788)
  t453 = (v9963 & v9788)
  t454 = (v9965 & v9788)
  t455 = (v9927 >> 0x26)
  t456 = zext<?>(v10028)
  t457 = concat(0x0, (((~(v10045) & ~(v10049)) == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v10053)
  t459 = (0x26aa7 + (v10069 + v9554))
  t460 = zext<?>(v10097)
  t461 = zext<?>(v10106)
  t462 = zext<?>(v10115)
  t463 = (v10116 << 0x27)
  t464 = (v10014 + v10133)
  t465 = (v10141 + v10124)
  t466 = (v10133 + v9073)
  t467 = (v8956 | v9651)
  t468 = (v10149 * v10165)
  t469 = (v10157 - v10167)
  t470 = (v10167 + v9644)
  t471 = (v10191 + v10183)
  t472 = (v10276 - v10278)
  t473 = (v10288 + v10280)
  t474 = (v10312 + v10304)
  t475 = (v10330 + v10322)
  t476 = (v10384 * v10165)
  t477 = (v10390 * v10165)
  t478 = (v10402 + v10398)
  t479 = (v10416 + v10069)
  t480 = (v10452 + v10444)
  t481 = (v10071 + v7572)
  t482 = (v10454 + v10462)
  t483 = extract<63:56>(v2059)
  t484 = extract<55:48>(v2059)
  t485 = extract<47:40>(v2059)
  t486 = extract<39:32>(v2059)
  t487 = extract<31:24>(v2059)
  t488 = extract<23:16>(v2059)
  t489 = extract<15:8>(v2059)
  t490 = extract<63:56>(v2050)
  t491 = extract<55:48>(v2050)
  t492 = extract<47:40>(v2050)
  t493 = extract<39:32>(v2050)
  t494 = extract<31:24>(v2050)
  t495 = extract<23:16>(v2050)
  t496 = extract<15:8>(v2050)
  t497 = extract<63:56>(v2056)
  t498 = extract<55:48>(v2056)
  t499 = extract<47:40>(v2056)
  t500 = extract<39:32>(v2056)
  t501 = extract<31:24>(v2056)
  t502 = extract<23:16>(v2056)
  t503 = extract<15:8>(v2056)
  t504 = extract<63:56>(v2048)
  t505 = extract<55:48>(v2048)
  t506 = extract<47:40>(v2048)
  t507 = extract<39:32>(v2048)
  t508 = extract<31:24>(v2048)
  t509 = extract<23:16>(v2048)
  t510 = extract<15:8>(v2048)
  t511 = extract<63:56>(v2049)
  t512 = extract<55:48>(v2049)
  t513 = extract<47:40>(v2049)
  t514 = extract<39:32>(v2049)
  t515 = extract<31:24>(v2049)
  t516 = extract<23:16>(v2049)
  t517 = extract<15:8>(v2049)
  t518 = extract<63:56>(v2055)
  t519 = extract<55:48>(v2055)
  t520 = extract<47:40>(v2055)
  t521 = extract<39:32>(v2055)
  t522 = extract<31:24>(v2055)
  t523 = extract<23:16>(v2055)
  t524 = extract<15:8>(v2055)
  t525 = extract<63:56>(v2054)
  t526 = extract<55:48>(v2054)
  t527 = extract<47:40>(v2054)
  t528 = extract<39:32>(v2054)
  t529 = extract<31:24>(v2054)
  t530 = extract<23:16>(v2054)
  t531 = extract<15:8>(v2054)
  t532 = extract<63:56>(v2051)
  t533 = extract<55:48>(v2051)
  t534 = extract<47:40>(v2051)
  t535 = extract<39:32>(v2051)
  t536 = extract<31:24>(v2051)
  t537 = extract<23:16>(v2051)
  t538 = extract<15:8>(v2051)
  t539 = extract<63:56>(v2247)
  t540 = extract<55:48>(v2247)
  t541 = extract<47:40>(v2247)
  t542 = extract<39:32>(v2247)
  t543 = extract<31:24>(v2247)
  t544 = extract<23:16>(v2247)
  t545 = extract<15:8>(v2247)
  t546 = extract<63:56>(v2058)
  t547 = extract<55:48>(v2058)
  t548 = extract<47:40>(v2058)
  t549 = extract<39:32>(v2058)
  t550 = extract<31:24>(v2058)
  t551 = extract<23:16>(v2058)
  t552 = extract<15:8>(v2058)
  t553 = extract<63:56>(v2053)
  t554 = extract<55:48>(v2053)
  t555 = extract<47:40>(v2053)
  t556 = extract<39:32>(v2053)
  t557 = extract<31:24>(v2053)
  t558 = extract<23:16>(v2053)
  t559 = extract<15:8>(v2053)
  t560 = extract<63:56>(v2057)
  t561 = extract<55:48>(v2057)
  t562 = extract<47:40>(v2057)
  t563 = extract<39:32>(v2057)
  t564 = extract<31:24>(v2057)
  t565 = extract<23:16>(v2057)
  t566 = extract<15:8>(v2057)
  t567 = extract<63:56>(v3707)
  t568 = extract<55:48>(v3707)
  t569 = extract<47:40>(v3707)
  t570 = extract<39:32>(v3707)
  t571 = extract<31:24>(v3707)
  t572 = extract<23:16>(v3707)
  t573 = extract<15:8>(v3707)
  t574 = extract<63:56>(v4149)
  t575 = extract<55:48>(v4149)
  t576 = extract<47:40>(v4149)
  t577 = extract<39:32>(v4149)
  t578 = extract<31:24>(v4149)
  t579 = extract<23:16>(v4149)
  t580 = extract<15:8>(v4149)
  t581 = extract<63:56>(v3923)
  t582 = extract<55:48>(v3923)
  t583 = extract<47:40>(v3923)
  t584 = extract<39:32>(v3923)
  t585 = extract<31:24>(v3923)
  t586 = extract<23:16>(v3923)
  t587 = extract<15:8>(v3923)
  t588 = extract<63:56>(v4247)
  t589 = extract<55:48>(v4247)
  t590 = extract<47:40>(v4247)
  t591 = extract<39:32>(v4247)
  t592 = extract<31:24>(v4247)
  t593 = extract<23:16>(v4247)
  t594 = extract<15:8>(v4247)
  t595 = (0x1 & ((v4154 == 1) ? 0x1 : 0x0))
  t596 = zext<?>(v4269)
  t597 = (extract<31:0>(v4267) & v4270)
  t598 = extract<63:56>(v4274)
  t599 = extract<55:48>(v4274)
  t600 = extract<47:40>(v4274)
  t601 = extract<39:32>(v4274)
  t602 = extract<31:24>(v4273)
  t603 = extract<23:16>(v4273)
  t604 = extract<15:8>(v4273)
  t605 = extract<63:56>(v4345)
  t606 = extract<55:48>(v4345)
  t607 = extract<47:40>(v4345)
  t608 = extract<39:32>(v4345)
  t609 = extract<31:24>(v4345)
  t610 = extract<23:16>(v4345)
  t611 = extract<15:8>(v4345)
  t612 = extract<63:56>(v4393)
  t613 = extract<55:48>(v4393)
  t614 = extract<47:40>(v4393)
  t615 = extract<39:32>(v4393)
  t616 = extract<31:24>(v4393)
  t617 = extract<23:16>(v4393)
  t618 = extract<15:8>(v4393)
  t619 = extract<63:56>(v4537)
  t620 = extract<55:48>(v4537)
  t621 = extract<47:40>(v4537)
  t622 = extract<39:32>(v4537)
  t623 = extract<31:24>(v4537)
  t624 = extract<23:16>(v4537)
  t625 = extract<15:8>(v4537)
  t626 = extract<63:56>(v4615)
  t627 = extract<55:48>(v4615)
  t628 = extract<47:40>(v4615)
  t629 = extract<39:32>(v4615)
  t630 = extract<31:24>(v4615)
  t631 = extract<23:16>(v4615)
  t632 = extract<15:8>(v4615)
  t633 = extract<63:56>(v4428)
  t634 = extract<55:48>(v4428)
  t635 = extract<47:40>(v4428)
  t636 = extract<39:32>(v4428)
  t637 = extract<31:24>(v4428)
  t638 = extract<23:16>(v4428)
  t639 = extract<15:8>(v4428)
  t640 = extract<63:56>(v4708)
  t641 = extract<55:48>(v4708)
  t642 = extract<47:40>(v4708)
  t643 = extract<39:32>(v4708)
  t644 = extract<31:24>(v4708)
  t645 = extract<23:16>(v4708)
  t646 = extract<15:8>(v4708)
  t647 = extract<63:56>(v4875)
  t648 = extract<55:48>(v4875)
  t649 = extract<47:40>(v4875)
  t650 = extract<39:32>(v4875)
  t651 = extract<31:24>(v4875)
  t652 = extract<23:16>(v4875)
  t653 = extract<15:8>(v4875)
  t654 = extract<63:56>(v4890)
  t655 = extract<55:48>(v4890)
  t656 = extract<47:40>(v4890)
  t657 = extract<39:32>(v4890)
  t658 = extract<31:24>(v4890)
  t659 = extract<23:16>(v4890)
  t660 = extract<15:8>(v4890)
  t661 = extract<63:56>(v4903)
  t662 = extract<55:48>(v4903)
  t663 = extract<47:40>(v4903)
  t664 = extract<39:32>(v4903)
  t665 = extract<31:24>(v4903)
  t666 = extract<23:16>(v4903)
  t667 = extract<15:8>(v4903)
  t668 = extract<63:56>(v4918)
  t669 = extract<55:48>(v4918)
  t670 = extract<47:40>(v4918)
  t671 = extract<39:32>(v4918)
  t672 = extract<31:24>(v4918)
  t673 = extract<23:16>(v4918)
  t674 = extract<15:8>(v4918)
  t675 = extract<63:56>(v4931)
  t676 = extract<55:48>(v4931)
  t677 = extract<47:40>(v4931)
  t678 = extract<39:32>(v4931)
  t679 = extract<31:24>(v4931)
  t680 = extract<23:16>(v4931)
  t681 = extract<15:8>(v4931)
  t682 = (0x1 & extract<31:0>(v4798))
  t683 = extract<63:56>(v4962)
  t684 = extract<55:48>(v4962)
  t685 = extract<47:40>(v4962)
  t686 = extract<39:32>(v4962)
  t687 = extract<31:24>(v4961)
  t688 = extract<23:16>(v4961)
  t689 = extract<15:8>(v4961)
  t690 = extract<63:56>(v4991)
  t691 = extract<55:48>(v4991)
  t692 = extract<47:40>(v4991)
  t693 = extract<39:32>(v4991)
  t694 = extract<31:24>(v4991)
  t695 = extract<23:16>(v4991)
  t696 = extract<15:8>(v4991)
  t697 = extract<63:56>(v5641)
  t698 = extract<55:48>(v5641)
  t699 = extract<47:40>(v5641)
  t700 = extract<39:32>(v5641)
  t701 = extract<31:24>(v5641)
  t702 = extract<23:16>(v5641)
  t703 = extract<15:8>(v5641)
  t704 = extract<63:56>(v5682)
  t705 = extract<55:48>(v5682)
  t706 = extract<47:40>(v5682)
  t707 = extract<39:32>(v5682)
  t708 = extract<31:24>(v5682)
  t709 = extract<23:16>(v5682)
  t710 = extract<15:8>(v5682)
  t711 = (((v5961 == 0) ? 0x1 : 0x0) & 0xf8)
  t712 = zext<?>(v5979)
  t713 = extract<63:56>(v6121)
  t714 = extract<55:48>(v6121)
  t715 = extract<47:40>(v6121)
  t716 = extract<39:32>(v6121)
  t717 = extract<31:24>(v6121)
  t718 = extract<23:16>(v6121)
  t719 = extract<15:8>(v6121)
  t720 = extract<63:56>(v5767)
  t721 = extract<55:48>(v5767)
  t722 = extract<47:40>(v5767)
  t723 = extract<39:32>(v5767)
  t724 = extract<31:24>(v5767)
  t725 = extract<23:16>(v5767)
  t726 = extract<15:8>(v5767)
  t727 = extract<63:56>(v5896)
  t728 = extract<55:48>(v5896)
  t729 = extract<47:40>(v5896)
  t730 = extract<39:32>(v5896)
  t731 = extract<31:24>(v5896)
  t732 = extract<23:16>(v5896)
  t733 = extract<15:8>(v5896)
  t734 = extract<63:56>(v6056)
  t735 = extract<55:48>(v6056)
  t736 = extract<47:40>(v6056)
  t737 = extract<39:32>(v6056)
  t738 = extract<31:24>(v6056)
  t739 = extract<23:16>(v6056)
  t740 = extract<15:8>(v6056)
  t741 = (((v6117 == 0) ? 0x1 : 0x0) & 0xf8)
  t742 = zext<?>(v6183)
  t743 = extract<63:56>(v6198)
  t744 = extract<55:48>(v6198)
  t745 = extract<47:40>(v6198)
  t746 = extract<39:32>(v6198)
  t747 = extract<31:24>(v6198)
  t748 = extract<23:16>(v6198)
  t749 = extract<15:8>(v6198)
  t750 = extract<63:56>(v6349)
  t751 = extract<55:48>(v6349)
  t752 = extract<47:40>(v6349)
  t753 = extract<39:32>(v6349)
  t754 = extract<31:24>(v6349)
  t755 = extract<23:16>(v6349)
  t756 = extract<15:8>(v6349)
  t757 = extract<63:56>(v6384)
  t758 = extract<55:48>(v6384)
  t759 = extract<47:40>(v6384)
  t760 = extract<39:32>(v6384)
  t761 = extract<31:24>(v6384)
  t762 = extract<23:16>(v6384)
  t763 = extract<15:8>(v6384)
  t764 = extract<63:56>(v6419)
  t765 = extract<55:48>(v6419)
  t766 = extract<47:40>(v6419)
  t767 = extract<39:32>(v6419)
  t768 = extract<31:24>(v6419)
  t769 = extract<23:16>(v6419)
  t770 = extract<15:8>(v6419)
  t771 = extract<63:56>(v6454)
  t772 = extract<55:48>(v6454)
  t773 = extract<47:40>(v6454)
  t774 = extract<39:32>(v6454)
  t775 = extract<31:24>(v6454)
  t776 = extract<23:16>(v6454)
  t777 = extract<15:8>(v6454)
  t778 = extract<63:56>(v6666)
  t779 = extract<55:48>(v6666)
  t780 = extract<47:40>(v6666)
  t781 = extract<39:32>(v6666)
  t782 = extract<31:24>(v6666)
  t783 = extract<23:16>(v6666)
  t784 = extract<15:8>(v6666)
  t785 = extract<63:56>(v6765)
  t786 = extract<55:48>(v6765)
  t787 = extract<47:40>(v6765)
  t788 = extract<39:32>(v6765)
  t789 = extract<31:24>(v6765)
  t790 = extract<23:16>(v6765)
  t791 = extract<15:8>(v6765)
  t792 = extract<63:56>(v6845)
  t793 = extract<55:48>(v6845)
  t794 = extract<47:40>(v6845)
  t795 = extract<39:32>(v6845)
  t796 = extract<31:24>(v6845)
  t797 = extract<23:16>(v6845)
  t798 = extract<15:8>(v6845)
  t799 = extract<63:56>(v6900)
  t800 = extract<55:48>(v6900)
  t801 = extract<47:40>(v6900)
  t802 = extract<39:32>(v6900)
  t803 = extract<31:24>(v6900)
  t804 = extract<23:16>(v6900)
  t805 = extract<15:8>(v6900)
  t806 = extract<63:56>(v7117)
  t807 = extract<55:48>(v7117)
  t808 = extract<47:40>(v7117)
  t809 = extract<39:32>(v7117)
  t810 = extract<31:24>(v7117)
  t811 = extract<23:16>(v7117)
  t812 = extract<15:8>(v7117)
  t813 = extract<63:56>(v7075)
  t814 = extract<55:48>(v7075)
  t815 = extract<47:40>(v7075)
  t816 = extract<39:32>(v7075)
  t817 = extract<31:24>(v7075)
  t818 = extract<23:16>(v7075)
  t819 = extract<15:8>(v7075)
  t820 = extract<63:56>(v7109)
  t821 = extract<55:48>(v7109)
  t822 = extract<47:40>(v7109)
  t823 = extract<39:32>(v7109)
  t824 = extract<31:24>(v7109)
  t825 = extract<23:16>(v7109)
  t826 = extract<15:8>(v7109)
  t827 = (v7265 & v7250)
  t828 = (v7265 - v7295)
  t829 = extract<63:56>(v7389)
  t830 = extract<55:48>(v7389)
  t831 = extract<47:40>(v7389)
  t832 = extract<39:32>(v7389)
  t833 = extract<31:24>(v7389)
  t834 = extract<23:16>(v7389)
  t835 = extract<15:8>(v7389)
  t836 = extract<63:56>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t837 = extract<55:48>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t838 = extract<47:40>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t839 = extract<39:32>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t840 = extract<31:24>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t841 = extract<23:16>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t842 = extract<15:8>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t843 = extract<63:56>(zext<?>(v7435))
  t844 = extract<55:48>(zext<?>(v7435))
  t845 = extract<47:40>(zext<?>(v7435))
  t846 = extract<39:32>(zext<?>(v7435))
  t847 = extract<31:24>(zext<?>(v7435))
  t848 = extract<23:16>(zext<?>(v7435))
  t849 = extract<15:8>(v7435)
  t850 = extract<63:56>(v7447)
  t851 = extract<55:48>(v7447)
  t852 = extract<47:40>(v7447)
  t853 = extract<39:32>(v7447)
  t854 = extract<31:24>(v7447)
  t855 = extract<23:16>(v7447)
  t856 = extract<63:56>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t857 = extract<55:48>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t858 = extract<47:40>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t859 = extract<39:32>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t860 = extract<31:24>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t861 = extract<23:16>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t862 = extract<15:8>(bvurem(concat(v7360, v7334), zext<?>(v7280)))
  t863 = extract<63:56>(v7386)
  t864 = extract<55:48>(v7386)
  t865 = extract<47:40>(v7386)
  t866 = extract<39:32>(v7386)
  t867 = extract<31:24>(v7386)
  t868 = extract<23:16>(v7386)
  t869 = extract<15:8>(v7386)
  t870 = extract<63:56>(v7250)
  t871 = extract<55:48>(v7250)
  t872 = extract<47:40>(v7250)
  t873 = extract<39:32>(v7250)
  t874 = extract<31:24>(v7250)
  t875 = extract<23:16>(v7250)
  t876 = extract<15:8>(v7250)
  t877 = extract<63:56>(v7280)
  t878 = extract<55:48>(v7280)
  t879 = extract<47:40>(v7280)
  t880 = extract<39:32>(v7280)
  t881 = extract<31:24>(v7280)
  t882 = extract<23:16>(v7280)
  t883 = extract<15:8>(v7280)
  t884 = extract<63:56>(v7097)
  t885 = extract<55:48>(v7097)
  t886 = extract<47:40>(v7097)
  t887 = extract<39:32>(v7097)
  t888 = extract<31:24>(v7097)
  t889 = extract<23:16>(v7097)
  t890 = extract<15:8>(v7097)
  t891 = extract<63:56>(v7101)
  t892 = extract<55:48>(v7101)
  t893 = extract<47:40>(v7101)
  t894 = extract<39:32>(v7101)
  t895 = extract<31:24>(v7101)
  t896 = extract<23:16>(v7101)
  t897 = extract<15:8>(v7101)
  t898 = extract<63:56>(v7585)
  t899 = extract<55:48>(v7585)
  t900 = extract<47:40>(v7585)
  t901 = extract<39:32>(v7585)
  t902 = extract<31:24>(v7585)
  t903 = extract<23:16>(v7585)
  t904 = extract<15:8>(v7585)
  t905 = extract<63:56>(v7111)
  t906 = extract<55:48>(v7111)
  t907 = extract<47:40>(v7111)
  t908 = extract<39:32>(v7111)
  t909 = extract<31:24>(v7111)
  t910 = extract<23:16>(v7111)
  t911 = extract<15:8>(v7111)
  t912 = extract<63:56>(v7392)
  t913 = extract<55:48>(v7392)
  t914 = extract<47:40>(v7392)
  t915 = extract<39:32>(v7392)
  t916 = extract<31:24>(v7392)
  t917 = extract<23:16>(v7392)
  t918 = extract<15:8>(v7392)
  t919 = extract<63:56>(v7121)
  t920 = extract<55:48>(v7121)
  t921 = extract<47:40>(v7121)
  t922 = extract<39:32>(v7121)
  t923 = extract<31:24>(v7121)
  t924 = extract<23:16>(v7121)
  t925 = extract<15:8>(v7121)
  t926 = extract<63:56>(v7131)
  t927 = extract<55:48>(v7131)
  t928 = extract<47:40>(v7131)
  t929 = extract<39:32>(v7131)
  t930 = extract<31:24>(v7131)
  t931 = extract<23:16>(v7131)
  t932 = extract<15:8>(v7131)
  t933 = extract<63:56>(v7381)
  t934 = extract<55:48>(v7381)
  t935 = extract<47:40>(v7381)
  t936 = extract<39:32>(v7381)
  t937 = extract<31:24>(v7381)
  t938 = extract<23:16>(v7381)
  t939 = extract<15:8>(v7381)
  t940 = (v8452 - v8459)
  t941 = (extract<31:0>(v8476) & extract<31:0>(v8399))
  t942 = extract<63:56>(v8562)
  t943 = extract<55:48>(v8562)
  t944 = extract<47:40>(v8562)
  t945 = extract<39:32>(v8562)
  t946 = extract<31:24>(v8562)
  t947 = extract<23:16>(v8562)
  t948 = extract<15:8>(v8562)
  t949 = extract<63:56>(v8795)
  t950 = extract<55:48>(v8795)
  t951 = extract<47:40>(v8795)
  t952 = extract<39:32>(v8795)
  t953 = extract<31:24>(v8795)
  t954 = extract<23:16>(v8795)
  t955 = extract<15:8>(v8795)
  t956 = extract<63:56>(v8889)
  t957 = extract<55:48>(v8889)
  t958 = extract<47:40>(v8889)
  t959 = extract<39:32>(v8889)
  t960 = extract<31:24>(v8889)
  t961 = extract<23:16>(v8889)
  t962 = extract<15:8>(v8889)
  t963 = (0x1 & ((v8800 == 1) ? 0x1 : 0x0))
  t964 = zext<?>(v8951)
  t965 = (extract<31:0>(v8909) & v8952)
  t966 = extract<63:56>(v8956)
  t967 = extract<55:48>(v8956)
  t968 = extract<47:40>(v8956)
  t969 = extract<39:32>(v8956)
  t970 = extract<31:24>(v8955)
  t971 = extract<23:16>(v8955)
  t972 = extract<15:8>(v8955)
  t973 = (v9363 - v9370)
  t974 = extract<63:56>(v9515)
  t975 = extract<55:48>(v9515)
  t976 = extract<47:40>(v9515)
  t977 = extract<39:32>(v9515)
  t978 = extract<31:24>(v9515)
  t979 = extract<23:16>(v9515)
  t980 = extract<15:8>(v9515)
  t981 = (((v9601 == 0) ? 0x1 : 0x0) & 0x16)
  t982 = zext<?>(v9619)
  t983 = extract<63:56>((v8956 | v9651))
  t984 = extract<55:48>((v8956 | v9651))
  t985 = extract<47:40>((v8956 | v9651))
  t986 = extract<39:32>((v8956 | v9651))
  t987 = extract<31:24>((v8956 | v9651))
  t988 = extract<23:16>((v8956 | v9651))
  t989 = extract<15:8>((v8956 | v9651))
  t990 = (extract<31:0>(v9671) & 0xffffe000)
  t991 = extract<31:0>(bvurem(concat(v7315, v7314), zext<?>(v7280)))
  t992 = (v9695 >> 0x6)
  t993 = (v9698 & 0x1fff)
  t994 = (v9735 & 0x3f)
  t995 = extract<31:0>(v9804)
  t996 = (v9811 & extract<31:0>(v9797))
  t997 = (v9790 - v9762)
  t998 = ((extract<31:0>(v9804) + extract<31:0>(v9797)) + zext<?>(v9824))
  t999 = (v9790 - v9839)
  t1000 = (v9830 - (v9814 + zext<?>(v9848)))
  t1001 = (extract<31:0>(v9886) * 0x1a48e)
  t1002 = (extract<95:64>((zext<?>(v9886) * 0x4a422c0000000000)) + v9893)
  t1003 = ((extract<95:64>((zext<?>(v9911) * 0x1a0bdc692392908b)) + v9918) + zext<?>(v9929))
  t1004 = (v9935 << 0x19)
  t1005 = (extract<31:0>(v9983) | v9973)
  t1006 = (extract<31:0>(v10021) & 0xdfb21e)
  t1007 = (v10014 - v10007)
  t1008 = (extract<31:0>(v10051) | v10028)
  t1009 = (v10007 - v10000)
  t1010 = extract<63:56>(v10071)
  t1011 = extract<55:48>(v10071)
  t1012 = extract<47:40>(v10071)
  t1013 = extract<39:32>(v10071)
  t1014 = extract<31:24>(v10071)
  t1015 = extract<23:16>(v10071)
  t1016 = extract<15:8>(v10071)
  t1017 = extract<63:56>(v9634)
  t1018 = extract<55:48>(v9634)
  t1019 = extract<47:40>(v9634)
  t1020 = extract<39:32>(v9634)
  t1021 = extract<31:24>(v9634)
  t1022 = extract<23:16>(v9634)
  t1023 = extract<15:8>(v9634)
  t1024 = (v9990 + zext<?>(v10063))
  t1025 = (v10097 - v10053)
  t1026 = (v10106 + 0x6fd90f)
  t1027 = extract<63:56>(v10201)
  t1028 = extract<55:48>(v10201)
  t1029 = extract<47:40>(v10201)
  t1030 = extract<39:32>(v10201)
  t1031 = extract<31:24>(v10201)
  t1032 = extract<23:16>(v10201)
  t1033 = extract<15:8>(v10201)
  t1034 = extract<63:56>(v10261)
  t1035 = extract<55:48>(v10261)
  t1036 = extract<47:40>(v10261)
  t1037 = extract<39:32>(v10261)
  t1038 = extract<31:24>(v10261)
  t1039 = extract<23:16>(v10261)
  t1040 = extract<15:8>(v10261)
  t1041 = extract<63:56>(v10344)
  t1042 = extract<55:48>(v10344)
  t1043 = extract<47:40>(v10344)
  t1044 = extract<39:32>(v10344)
  t1045 = extract<31:24>(v10344)
  t1046 = extract<23:16>(v10344)
  t1047 = extract<15:8>(v10344)
  t1048 = extract<7:0>(v10560)
  t1049 = (0x2 * extract<7:0>(v10560))
  t1050 = (0x3 * extract<7:0>(v10560))
  t1051 = (0x4 * extract<7:0>(v10560))
  t1052 = (0x5 * extract<7:0>(v10560))
  t1053 = (0x6 * extract<7:0>(v10560))
  t1054 = (0x7 * extract<7:0>(v10560))
  t1055 = (0x8 * extract<7:0>(v10560))
  t1056 = (0x9 * extract<7:0>(v10560))
  t1057 = (0xa * extract<7:0>(v10560))
  t1058 = (0xb * extract<7:0>(v10560))
  t1059 = (0xc * extract<7:0>(v10560))
  t1060 = (0xd * extract<7:0>(v10560))
  t1061 = (0xe * extract<7:0>(v10560))
  t1062 = (0xf * extract<7:0>(v10560))
  t1063 = (0x10 * extract<7:0>(v10560))
  t1064 = (0x11 * extract<7:0>(v10560))
  t1065 = (0x12 * extract<7:0>(v10560))
  t1066 = (0x13 * extract<7:0>(v10560))
  t1067 = (0x14 * extract<7:0>(v10560))
  t1068 = (0x15 * extract<7:0>(v10560))
  t1069 = (0x16 * extract<7:0>(v10560))
  t1070 = (0x17 * extract<7:0>(v10560))
  t1071 = (0x18 * extract<7:0>(v10560))
  t1072 = (0x19 * extract<7:0>(v10560))
  t1073 = (0x1a * extract<7:0>(v10560))
  t1074 = (0x1b * extract<7:0>(v10560))
  t1075 = (0x1c * extract<7:0>(v10560))
  t1076 = (0x1d * extract<7:0>(v10560))
  t1077 = (0x1e * extract<7:0>(v10560))
  t1078 = (0x1f * extract<7:0>(v10560))
  t1079 = (0x20 * extract<7:0>(v10560))
  t1080 = (0x21 * extract<7:0>(v10560))
  t1081 = (0x22 * extract<7:0>(v10560))
  t1082 = (0x23 * extract<7:0>(v10560))
  t1083 = (0x24 * extract<7:0>(v10560))
  t1084 = (0x25 * extract<7:0>(v10560))
  t1085 = (0x26 * extract<7:0>(v10560))
  t1086 = (0x27 * extract<7:0>(v10560))
  t1087 = (0x28 * extract<7:0>(v10560))
  t1088 = (0x29 * extract<7:0>(v10560))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18098aede: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d8eb6: mov rbp, rsp
    rbp = v2770;

    // 0x1816d8ec0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816d8ec8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816d8ee7: mov rsi, rcx
    rsi = v2807;

    // 0x1816d8f07: seta r9b
    r9 = t1;

    // 0x1816d8f30: setb bl
    rbx = t2;

    // 0x1816d8f36: or bl, r9b
    rbx = t3;

    // 0x1816d8f3c: imul rdi, rsi
    rdi = v2827;

    // 0x1816d8f82: mov rbx, r8
    rbx = v2967;

    // 0x1816d8f92: mov rdi, rcx
    rdi = v2807;

    // 0x1816d8fa5: imul r8, rsi
    r8 = v2998;

    // 0x1816d8fc0: mov rdi, rcx
    rdi = v2807;

    // 0x1816d8fd3: imul r8, rsi
    r8 = v3058;

    // 0x1816d8fee: mov rdi, rcx
    rdi = v2807;

    // 0x1816d9001: imul r8, rsi
    r8 = v3118;

    // 0x1816d901c: mov rdi, rcx
    rdi = v2807;

    // 0x1816d902f: imul r8, rsi
    r8 = v3178;

    // 0x1816d904a: mov rdi, rcx
    rdi = v2807;

    // 0x1816d905d: imul r8, rsi
    r8 = v3238;

    // 0x1816d9078: mov rdi, rcx
    rdi = v2807;

    // 0x1816d908b: imul r8, rsi
    r8 = v3298;

    // 0x1816d90a6: mov rdi, rcx
    rdi = v2807;

    // 0x1816d90b9: imul r8, rsi
    r8 = v3358;

    // 0x1816d90e7: imul rdi, rsi
    rdi = v3416;

    // 0x1816d90eb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816d90fd: mov r9, rcx
    r9 = v3428;

    // 0x1816d9100: mov r10, rcx
    r10 = v3428;

    // 0x1816d9103: xor r9, r8
    r9 = v3430;

    // 0x1816d910a: mov rcx, r9
    rcx = v3443;

    // 0x1816d9111: mov rsi, r9
    rsi = v3443;

    // 0x1816d9136: mov rdi, r10
    rdi = v3434;

    // 0x1816d9139: mov r11, r10
    r11 = v3434;

    // 0x1816d913c: xor rdi, rdx
    rdi = v3510;

    // 0x1816d9143: mov rcx, rdi
    rcx = v3523;

    // 0x1816d914a: mov r8, rdi
    r8 = v3523;

    // 0x1816d9168: xor r10, r9
    r10 = v3570;

    // 0x1816d916f: mov rcx, r10
    rcx = v3579;

    // 0x1816d9176: mov rdi, r10
    rdi = v3579;

    // 0x1816d91a1: mov r9, r11
    r9 = v3514;

    // 0x1816d91ab: xor r9, r8
    r9 = v3636;

    // 0x1816d91b2: mov rcx, r9
    rcx = v3658;

    // 0x1816d91b9: mov r10, r9
    r10 = v3658;

    // 0x1816d91d7: xor rbx, qword ptr [r12 + 0xa0]
    rbx = t4;

    // 0x1816d9209: mov r9, r11
    r9 = v3514;

    // 0x1816d920c: xor r9, r8
    r9 = v3757;

    // 0x1816d9213: mov rcx, r9
    rcx = v3768;

    // 0x1816d921a: mov r10, r9
    r10 = v3768;

    // 0x1816d9249: mov rbx, rax
    rbx = v3836;

    // 0x1816d926f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816d9281: mov r9, rcx
    r9 = v3875;

    // 0x1816d9284: mov rsi, rcx
    rsi = v3875;

    // 0x1816d9287: xor r9, rdi
    r9 = t5;

    // 0x1816d928a: imul r9, rdi
    r9 = t6;

    // 0x1816d928e: mov rcx, r9
    rcx = v3890;

    // 0x1816d9291: shr rcx, 0x3c
    rcx = t7;

    // 0x1816d9295: mov r8, r9
    r8 = v3890;

    // 0x1816d9298: shr r8, 0x20
    r8 = t8;

    // 0x1816d929c: shr r8, cl
    r8 = t9;

    // 0x1816d92a9: mov r11, rsi
    r11 = v3881;

    // 0x1816d92ac: mov r15, rsi
    r15 = v3881;

    // 0x1816d92af: xor r11, r10
    r11 = t10;

    // 0x1816d92b2: imul r11, r10
    r11 = t11;

    // 0x1816d92b6: mov rcx, r11
    rcx = v3932;

    // 0x1816d92b9: shr rcx, 0x3c
    rcx = t12;

    // 0x1816d92bd: mov rsi, r11
    rsi = v3932;

    // 0x1816d92c0: shr rsi, 0x20
    rsi = t13;

    // 0x1816d92c4: shr rsi, cl
    rsi = t14;

    // 0x1816d92c7: xor r8, r9
    r8 = t15;

    // 0x1816d92ca: imul r8, rdi
    r8 = t16;

    // 0x1816d92ce: xor rsi, r11
    rsi = t17;

    // 0x1816d92d1: imul rsi, r10
    rsi = t18;

    // 0x1816d92d5: xor r8, rsi
    r8 = t19;

    // 0x1816d92e2: xor rdi, r8
    rdi = t20;

    // 0x1816d92ef: mov r9, r15
    r9 = v3923;

    // 0x1816d92f2: xor r9, r8
    r9 = t21;

    // 0x1816d92f5: imul r9, r8
    r9 = t22;

    // 0x1816d92f9: mov rcx, r9
    rcx = v4010;

    // 0x1816d92fc: shr rcx, 0x3c
    rcx = t23;

    // 0x1816d9300: mov r10, r9
    r10 = v4010;

    // 0x1816d9303: shr r10, 0x20
    r10 = t24;

    // 0x1816d9307: shr r10, cl
    r10 = t25;

    // 0x1816d930a: xor r10, r9
    r10 = t26;

    // 0x1816d930d: imul r10, r8
    r10 = t27;

    // 0x1816d9311: xor r10, rsi
    r10 = t28;

    // 0x1816d931e: xor rax, r10
    rax = t29;

    // 0x1816d9321: mov r9, rax
    r9 = v4059;

    // 0x1816d933c: mov r10, rbx
    r10 = v3840;

    // 0x1816d9350: sub r8, rbx
    r8 = v4133;

    // 0x1816d9353: imul r8, rcx
    r8 = v4135;

    // 0x1816d9357: mov r11, r8
    r11 = v4143;

    // 0x1816d935a: or r9, rdi
    r9 = t30;

    // 0x1816d9364: sete bl
    rbx = t31;

    // 0x1816d9378: mov r8, r15
    r8 = v3923;

    // 0x1816d937b: xor r8, rdi
    r8 = t32;

    // 0x1816d937e: imul r8, rdi
    r8 = t33;

    // 0x1816d9382: mov rcx, r8
    rcx = v4191;

    // 0x1816d9385: shr rcx, 0x3c
    rcx = t34;

    // 0x1816d9389: mov r9, r8
    r9 = v4191;

    // 0x1816d938c: shr r9, 0x20
    r9 = t35;

    // 0x1816d9390: shr r9, cl
    r9 = t36;

    // 0x1816d9393: xor r9, r8
    r9 = t37;

    // 0x1816d9396: imul r9, rdi
    r9 = t38;

    // 0x1816d939a: and dl, bl
    rdx = t39;

    // 0x1816d939c: xor r9, rsi
    r9 = t40;

    // 0x1816d93a9: xor rax, r9
    rax = t41;

    // 0x1816d93b8: sete dil
    rdi = t42;

    // 0x1816d93bc: movzx ecx, dl
    rcx = t43;

    // 0x1816d93bf: and edi, ecx
    rdi = t44;

    // 0x1816d93c1: mov rax, rdi
    rax = v4274;

    // 0x1816d93d5: mov rdi, r15
    rdi = v3923;

    // 0x1816d93d8: xor rdi, rdx
    rdi = t45;

    // 0x1816d93db: imul rdi, rdx
    rdi = t46;

    // 0x1816d93df: mov rcx, rdi
    rcx = v4305;

    // 0x1816d93e2: shr rcx, 0x3c
    rcx = t47;

    // 0x1816d93e6: mov r8, rdi
    r8 = v4305;

    // 0x1816d93e9: shr r8, 0x20
    r8 = t48;

    // 0x1816d93ed: shr r8, cl
    r8 = t49;

    // 0x1816d93f0: xor r8, rdi
    r8 = t50;

    // 0x1816d93f3: imul r8, rdx
    r8 = t51;

    // 0x1816d93f7: xor r8, rsi
    r8 = t52;

    // 0x1816d940e: add rcx, r8
    rcx = t53;

    // 0x1816d9411: add rcx, r10
    rcx = t54;

    // 0x1816d9414: imul rcx, rax
    rcx = t55;

    // 0x1816d9418: add r11, rcx
    r11 = t56;

    // 0x1816d941f: sub r10, rcx
    r10 = t57;

    // 0x1816d9422: mov r15, r12
    r15 = v2673;

    // 0x1816d9425: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816d9434: mov r9, rax
    r9 = v4422;

    // 0x1816d9437: mov rbx, rax
    rbx = v4422;

    // 0x1816d943a: xor r9, r8
    r9 = t58;

    // 0x1816d943d: imul r9, r8
    r9 = t59;

    // 0x1816d9441: mov rcx, r9
    rcx = v4437;

    // 0x1816d9444: shr rcx, 0x3c
    rcx = t60;

    // 0x1816d9448: mov rdi, r9
    rdi = v4437;

    // 0x1816d944b: shr rdi, 0x20
    rdi = t61;

    // 0x1816d944f: shr rdi, cl
    rdi = t62;

    // 0x1816d945c: mov r11, rax
    r11 = v4422;

    // 0x1816d945f: xor r11, rdx
    r11 = t63;

    // 0x1816d9462: imul r11, rdx
    r11 = t64;

    // 0x1816d9466: mov rcx, r11
    rcx = v4477;

    // 0x1816d9469: shr rcx, 0x3c
    rcx = t65;

    // 0x1816d946d: mov rsi, r11
    rsi = v4477;

    // 0x1816d9470: shr rsi, 0x20
    rsi = t66;

    // 0x1816d9474: shr rsi, cl
    rsi = t67;

    // 0x1816d9477: xor rdi, r9
    rdi = t68;

    // 0x1816d947a: imul rdi, r8
    rdi = t69;

    // 0x1816d947e: xor rsi, r11
    rsi = t70;

    // 0x1816d9481: imul rsi, rdx
    rsi = t71;

    // 0x1816d9485: xor rdi, rsi
    rdi = t72;

    // 0x1816d9492: xor rax, rdi
    rax = t73;

    // 0x1816d94a6: mov r8, rbx
    r8 = v4428;

    // 0x1816d94a9: xor r8, rdi
    r8 = t74;

    // 0x1816d94ac: imul r8, rdi
    r8 = t75;

    // 0x1816d94b0: mov rcx, r8
    rcx = v4566;

    // 0x1816d94b3: shr rcx, 0x3c
    rcx = t76;

    // 0x1816d94b7: mov r9, r8
    r9 = v4566;

    // 0x1816d94ba: shr r9, 0x20
    r9 = t77;

    // 0x1816d94be: shr r9, cl
    r9 = t78;

    // 0x1816d94c1: xor r9, r8
    r9 = t79;

    // 0x1816d94c4: imul r9, rdi
    r9 = t80;

    // 0x1816d94c8: xor r9, rsi
    r9 = t81;

    // 0x1816d94d5: xor rcx, r9
    rcx = t82;

    // 0x1816d94d8: mov rdx, rcx
    rdx = v4615;

    // 0x1816d94ec: mov r8, rbx
    r8 = v4428;

    // 0x1816d94ef: mov r11, rbx
    r11 = v4428;

    // 0x1816d94f9: xor r8, rdi
    r8 = t83;

    // 0x1816d94fc: imul r8, rdi
    r8 = t84;

    // 0x1816d9500: mov rcx, r8
    rcx = v4659;

    // 0x1816d9503: shr rcx, 0x3c
    rcx = t85;

    // 0x1816d9507: mov r9, r8
    r9 = v4659;

    // 0x1816d950a: shr r9, 0x20
    r9 = t86;

    // 0x1816d950e: shr r9, cl
    r9 = t87;

    // 0x1816d9511: xor r9, r8
    r9 = t88;

    // 0x1816d9514: imul r9, rdi
    r9 = t89;

    // 0x1816d9518: xor r9, rsi
    r9 = t90;

    // 0x1816d9525: xor rcx, r9
    rcx = t91;

    // 0x1816d9528: mov rdi, rcx
    rdi = v4708;

    // 0x1816d9549: add r12, r10
    r12 = t92;

    // 0x1816d9556: imul r12, rcx
    r12 = v4750;

    // 0x1816d955a: mov rcx, rdx
    rcx = v4622;

    // 0x1816d955d: or rcx, rax
    rcx = t93;

    // 0x1816d9563: or rcx, rdi
    rcx = t94;

    // 0x1816d9566: sete r8b
    r8 = t95;

    // 0x1816d9574: xor r11, rax
    r11 = t96;

    // 0x1816d9577: imul r11, rax
    r11 = t97;

    // 0x1816d957b: mov rcx, r11
    rcx = v4809;

    // 0x1816d957e: shr rcx, 0x3c
    rcx = t98;

    // 0x1816d9582: mov rbx, r11
    rbx = v4809;

    // 0x1816d9585: shr rbx, 0x20
    rbx = t99;

    // 0x1816d9589: shr rbx, cl
    rbx = t100;

    // 0x1816d9593: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x1816d959d: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1816d95a8: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1816d95b3: mov r14, qword ptr [r15 + 0x80]
    r14 = v2049;

    // 0x1816d95ba: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1816d95c8: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2247;

    // 0x1816d95da: mov rcx, qword ptr [r15 + 0x138]
    rcx = v2053;

    // 0x1816d95e5: mov rcx, qword ptr [r15 + 0x178]
    rcx = v2057;

    // 0x1816d95fd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2907;

    // 0x1816d9601: mov r15, qword ptr [rbp - 0x38]
    r15 = v2937;

    // 0x1816d9609: and r13d, r8d
    r13 = t101;

    // 0x1816d9610: xor rbx, r11
    rbx = t102;

    // 0x1816d9613: imul rbx, rax
    rbx = t103;

    // 0x1816d9617: xor rbx, rsi
    rbx = t104;

    // 0x1816d9621: lea rax, [r10 + rbx]
    rax = t105;

    // 0x1816d9625: sub rax, r12
    rax = t106;

    // 0x1816d9632: add rbx, rax
    rbx = t107;

    // 0x1816d9635: imul rbx, r13
    rbx = t108;

    // 0x1816d9639: mov rax, qword ptr [rbp - 0x18]
    rax = v3840;

    // 0x1816d963d: add rax, rdx
    rax = v4849;

    // 0x1816d9647: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4393;

    // 0x1816d964b: lea r15, [rcx + rax]
    r15 = t109;

    // 0x1816d964f: lea rax, [r12 + rbx]
    rax = t110;

    // 0x1816d9653: add r15, rax
    r15 = t111;

    // 0x1816d9656: sub r10, rax
    r10 = t112;

    // 0x1816d9663: mov r8, r9
    r8 = v4916;

    // 0x1816d966d: mov rcx, r8
    rcx = v5087;

    // 0x1816d9674: mov rax, r8
    rax = v5087;

    // 0x1816d9688: add r13, r10
    r13 = t113;

    // 0x1816d969c: mov rsi, r9
    rsi = v4916;

    // 0x1816d96a6: mov rcx, rsi
    rcx = v5148;

    // 0x1816d96ad: mov r8, rsi
    r8 = v5148;

    // 0x1816d96d8: mov r8, r9
    r8 = v4916;

    // 0x1816d96e2: mov rcx, r8
    rcx = v5215;

    // 0x1816d96e9: mov r10, r8
    r10 = v5215;

    // 0x1816d970a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1816d9720: imul r13, rsi
    r13 = v5118;

    // 0x1816d9724: add r15, r13
    r15 = t114;

    // 0x1816d9738: mov r8, r9
    r8 = v4916;

    // 0x1816d9749: mov rcx, r8
    rcx = v5338;

    // 0x1816d9750: mov r10, r8
    r10 = v5338;

    // 0x1816d977e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3018;

    // 0x1816d9782: mov r10, qword ptr [rcx + rdx]
    r10 = v4948;

    // 0x1816d9790: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3078;

    // 0x1816d9794: mov rcx, qword ptr [rcx + rdx]
    rcx = v4948;

    // 0x1816d97a9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3138;

    // 0x1816d97ad: mov rdx, qword ptr [rcx + rdx]
    rdx = v4948;

    // 0x1816d97bb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3198;

    // 0x1816d97bf: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97d1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3258;

    // 0x1816d97d5: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97e7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3318;

    // 0x1816d97eb: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97fd: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3378;

    // 0x1816d9804: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d981b: mov r8, rdi
    r8 = v5505;

    // 0x1816d9828: mov rsi, r9
    rsi = v4916;

    // 0x1816d9832: mov rcx, rsi
    rcx = v5525;

    // 0x1816d9839: mov r11, rsi
    r11 = v5525;

    // 0x1816d984d: sub r11, qword ptr [rbp - 0x18]
    r11 = v5565;

    // 0x1816d9851: mov rcx, r11
    rcx = v5572;

    // 0x1816d9854: sub rcx, qword ptr [rbp - 0x10]
    rcx = t115;

    // 0x1816d9858: sub rcx, r12
    rcx = t116;

    // 0x1816d985b: sub rcx, rbx
    rcx = t117;

    // 0x1816d985e: sub rcx, r13
    rcx = t118;

    // 0x1816d986b: add rcx, rax
    rcx = t119;

    // 0x1816d986e: mov r9, r8
    r9 = v5512;

    // 0x1816d9879: add rcx, r15
    rcx = v5299;

    // 0x1816d988a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3480;

    // 0x1816d988e: mov r15, qword ptr [rax + rsi]
    r15 = v4948;

    // 0x1816d9892: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4428;

    // 0x1816d9899: sub rdx, rdi
    rdx = t120;

    // 0x1816d989c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4962;

    // 0x1816d98a0: mov rax, rsi
    rax = v5676;

    // 0x1816d98a3: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4758;

    // 0x1816d98aa: or rax, r12
    rax = t121;

    // 0x1816d98b1: imul rdx, rax
    rdx = t122;

    // 0x1816d98bf: sub rbx, rdi
    rbx = t123;

    // 0x1816d98c2: sub rbx, rdx
    rbx = t124;

    // 0x1816d98c5: mov r8, qword ptr [rbp - 0x20]
    r8 = v5282;

    // 0x1816d98c9: imul rbx, r8
    rbx = v5725;

    // 0x1816d98cd: add rbx, rdx
    rbx = t125;

    // 0x1816d98d0: add rdi, rbx
    rdi = t126;

    // 0x1816d98d3: neg rbx
    rbx = t127;

    // 0x1816d98da: add rbx, rdi
    rbx = v5747;

    // 0x1816d98dd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4918;

    // 0x1816d98e1: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4875;

    // 0x1816d98e8: sub r9, rcx
    r9 = t128;

    // 0x1816d98eb: mov al, byte ptr [rbp - 1]
    rax = t129;

    // 0x1816d98ee: mov r13b, byte ptr [rbp - 2]
    r13 = t130;

    // 0x1816d98f2: or al, r13b
    rax = t129;

    // 0x1816d98f5: mov rdx, r12
    rdx = v5680;

    // 0x1816d9900: or rdx, rsi
    rdx = t131;

    // 0x1816d9903: or rdx, qword ptr [rbp - 0x98]
    rdx = t132;

    // 0x1816d990a: imul rdx, r9
    rdx = t133;

    // 0x1816d990e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4890;

    // 0x1816d9915: mov rdi, r12
    rdi = v5834;

    // 0x1816d9918: sub rdi, rcx
    rdi = t134;

    // 0x1816d991b: sub rdi, rdx
    rdi = t135;

    // 0x1816d991e: sub r9, rdx
    r9 = t136;

    // 0x1816d9921: add rdx, rcx
    rdx = t137;

    // 0x1816d9924: imul rdi, r8
    rdi = v5846;

    // 0x1816d9928: add rdx, rdi
    rdx = t138;

    // 0x1816d992b: sub r9, rdi
    r9 = t139;

    // 0x1816d992e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5512;

    // 0x1816d9936: add r9, rdx
    r9 = v5874;

    // 0x1816d9939: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4114;

    // 0x1816d994f: mov r15, qword ptr [rbp - 0x138]
    r15 = v3707;

    // 0x1816d9956: sub r14, r15
    r14 = t140;

    // 0x1816d9959: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4247;

    // 0x1816d9960: or rdx, qword ptr [rbp - 0x108]
    rdx = t141;

    // 0x1816d9967: setne dl
    rdx = t142;

    // 0x1816d996a: or dl, r13b
    rdx = t142;

    // 0x1816d996d: and dl, al
    rdx = t143;

    // 0x1816d996f: movzx eax, dl
    rax = t144;

    // 0x1816d9972: or rax, qword ptr [rbp - 0x10]
    rax = t145;

    // 0x1816d9976: imul rax, r14
    rax = t146;

    // 0x1816d997a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4903;

    // 0x1816d997e: sub rdx, r15
    rdx = t147;

    // 0x1816d9981: sub rdx, rax
    rdx = t148;

    // 0x1816d9984: sub r14, rax
    r14 = t149;

    // 0x1816d9987: add rax, r15
    rax = t150;

    // 0x1816d998a: mov rdi, r8
    rdi = v5733;

    // 0x1816d998d: imul rdx, r8
    rdx = v6004;

    // 0x1816d9991: add rax, rdx
    rax = t151;

    // 0x1816d9994: sub r14, rdx
    r14 = t152;

    // 0x1816d9997: mov rcx, rsi
    rcx = v5890;

    // 0x1816d999e: add r14, rax
    r14 = v6034;

    // 0x1816d99a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4708;

    // 0x1816d99a8: or r13, qword ptr [rbp - 0xe8]
    r13 = t153;

    // 0x1816d99af: mov r8, qword ptr [rbp - 0x40]
    r8 = v5486;

    // 0x1816d99b3: sub r12, r8
    r12 = t154;

    // 0x1816d99b6: or rcx, rdi
    rcx = v6028;

    // 0x1816d99c1: mov al, byte ptr [rbp - 1]
    rax = t155;

    // 0x1816d99c4: or al, dil
    rax = t155;

    // 0x1816d99c7: or r13, qword ptr [rbp - 0xf0]
    r13 = t156;

    // 0x1816d99ce: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4420;

    // 0x1816d99d5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5641;

    // 0x1816d99ec: setne dl
    rdx = t157;

    // 0x1816d99ef: or dl, dil
    rdx = t157;

    // 0x1816d99f2: and dl, al
    rdx = t158;

    // 0x1816d99f4: movzx edx, dl
    rdx = t159;

    // 0x1816d99f7: or rdx, rcx
    rdx = t160;

    // 0x1816d99fa: imul r12, rdx
    r12 = t161;

    // 0x1816d99fe: add r12, r8
    r12 = t162;

    // 0x1816d9a16: mov r12, qword ptr [rbp - 0x80]
    r12 = v4903;

    // 0x1816d9a1a: sub r15, r12
    r15 = t163;

    // 0x1816d9a1d: mov r9, qword ptr [rbp - 0x98]
    r9 = v4274;

    // 0x1816d9a24: imul rdi, r9
    rdi = t164;

    // 0x1816d9a39: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4083;

    // 0x1816d9a40: imul rcx, rsi
    rcx = v6245;

    // 0x1816d9a55: imul rbx, r9
    rbx = t165;

    // 0x1816d9a59: or r9, rsi
    r9 = t166;

    // 0x1816d9a5c: imul r15, r9
    r15 = t167;

    // 0x1816d9a60: mov rax, r12
    rax = v6227;

    // 0x1816d9a63: sub r10, r12
    r10 = t168;

    // 0x1816d9a66: sub r10, r15
    r10 = t169;

    // 0x1816d9a69: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5682;

    // 0x1816d9a6d: imul r10, rcx
    r10 = t170;

    // 0x1816d9a71: add r10, r15
    r10 = t171;

    // 0x1816d9a74: add rax, r10
    rax = t172;

    // 0x1816d9a77: neg r10
    r10 = t173;

    // 0x1816d9a7a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6083;

    // 0x1816d9a7e: imul r10, r8
    r10 = v6335;

    // 0x1816d9a82: add r10, rax
    r10 = t174;

    // 0x1816d9a8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4916;

    // 0x1816d9a93: mov r10, qword ptr [rbp - 0x60]
    r10 = v5452;

    // 0x1816d9a9a: imul rax, rdx
    rax = t175;

    // 0x1816d9a9e: add rax, r10
    rax = t176;

    // 0x1816d9aa8: mov r10, qword ptr [rbp - 0x140]
    r10 = v3923;

    // 0x1816d9aaf: mov rax, qword ptr [rbp - 0x70]
    rax = v5435;

    // 0x1816d9ab3: sub r10, rax
    r10 = t177;

    // 0x1816d9ab6: imul r10, rdx
    r10 = t178;

    // 0x1816d9aba: add r10, rax
    r10 = t179;

    // 0x1816d9ac4: mov rax, qword ptr [rbp - 0x78]
    rax = v4918;

    // 0x1816d9ac8: mov r10, qword ptr [rbp - 0x68]
    r10 = v5469;

    // 0x1816d9acc: sub rax, r10
    rax = t180;

    // 0x1816d9acf: imul rax, rdx
    rax = t181;

    // 0x1816d9ad3: add rax, r10
    rax = t182;

    // 0x1816d9aeb: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3514;

    // 0x1816d9af6: mov rax, qword ptr [rbp - 0x110]
    rax = v4931;

    // 0x1816d9afd: mov r14, qword ptr [rbp - 0x58]
    r14 = v5704;

    // 0x1816d9b01: sub r14, rax
    r14 = t183;

    // 0x1816d9b04: imul r14, r9
    r14 = t184;

    // 0x1816d9b16: mov r15, r9
    r15 = v6499;

    // 0x1816d9b1d: add r15, r10
    r15 = v6479;

    // 0x1816d9b36: add rdx, r9
    rdx = v6519;

    // 0x1816d9b39: mov r10, rcx
    r10 = v6313;

    // 0x1816d9b40: add r15, rdx
    r15 = v6543;

    // 0x1816d9b43: sub r9, rdx
    r9 = v6519;

    // 0x1816d9b46: add r12, r9
    r12 = v6555;

    // 0x1816d9b4e: add r15, r12
    r15 = v6571;

    // 0x1816d9b51: sub r9, r12
    r9 = v6555;

    // 0x1816d9b54: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5512;

    // 0x1816d9b5c: add r9, r15
    r9 = v6575;

    // 0x1816d9b66: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5412;

    // 0x1816d9b6d: sub rdx, rax
    rdx = t185;

    // 0x1816d9b70: sub rdx, r14
    rdx = t186;

    // 0x1816d9b73: imul rdx, r10
    rdx = t187;

    // 0x1816d9b77: add rdx, r14
    rdx = t188;

    // 0x1816d9b7a: add rax, rdx
    rax = t189;

    // 0x1816d9b7d: neg rdx
    rdx = t190;

    // 0x1816d9b80: imul rdx, r8
    rdx = v6654;

    // 0x1816d9b84: add rdx, rax
    rdx = t191;

    // 0x1816d9b8e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5925;

    // 0x1816d9b92: sub rdx, rdi
    rdx = t192;

    // 0x1816d9b9f: add rax, rdx
    rax = t193;

    // 0x1816d9ba2: imul rax, r10
    rax = t194;

    // 0x1816d9ba6: sub r11, rdi
    r11 = t195;

    // 0x1816d9ba9: sub r11, rax
    r11 = t196;

    // 0x1816d9bb6: add r11, rdx
    r11 = t197;

    // 0x1816d9bb9: add rdi, qword ptr [rbp - 0x118]
    rdi = t198;

    // 0x1816d9bc0: add rdi, rax
    rdi = t199;

    // 0x1816d9bcd: add rax, rdi
    rax = t200;

    // 0x1816d9bd4: add rax, r11
    rax = v6753;

    // 0x1816d9bef: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4849;

    // 0x1816d9bf9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4345;

    // 0x1816d9c00: sub rax, rsi
    rax = t201;

    // 0x1816d9c0d: add rdx, rax
    rdx = t202;

    // 0x1816d9c10: add rsi, rdi
    rsi = t203;

    // 0x1816d9c1d: add rax, rsi
    rax = t204;

    // 0x1816d9c20: imul rdx, r10
    rdx = t205;

    // 0x1816d9c24: add rax, rdx
    rax = t206;

    // 0x1816d9c38: add rdx, qword ptr [rbp - 0x120]
    rdx = t207;

    // 0x1816d9c3f: imul rdx, qword ptr [rbp - 0x38]
    rdx = t208;

    // 0x1816d9c44: mov r9, qword ptr [rbp - 0x130]
    r9 = v4862;

    // 0x1816d9c4b: mov rsi, rdi
    rsi = v6793;

    // 0x1816d9c5e: add rsi, rdx
    rsi = t209;

    // 0x1816d9c72: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v6919;

    // 0x1816d9c7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v6255;

    // 0x1816d9c7e: sub r8, rbx
    r8 = t210;

    // 0x1816d9c8b: add rsi, r8
    rsi = t211;

    // 0x1816d9c8e: imul rsi, r10
    rsi = t212;

    // 0x1816d9c92: sub r8, rsi
    r8 = t213;

    // 0x1816d9c9f: add rdi, r8
    rdi = t214;

    // 0x1816d9ca2: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6959;

    // 0x1816d9ca7: sub r8, rdi
    r8 = t215;

    // 0x1816d9cb1: add rdx, rbx
    rdx = t216;

    // 0x1816d9cb4: add rdx, rsi
    rdx = t217;

    // 0x1816d9cb7: add rdx, rdi
    rdx = t218;

    // 0x1816d9cba: add rdx, r8
    rdx = v7007;

    // 0x1816d9cbd: add rdx, qword ptr [rbp - 0x18]
    rdx = t219;

    // 0x1816d9cc1: add rax, rdx
    rax = t220;

    // 0x1816d9cc4: add rax, 0x3afa2
    rax = t221;

    // 0x1816d9cca: mov r12, r13
    r12 = v6119;

    // 0x1816d9cd4: pop rbp
    rbp = v2057;

    // 0x1803f9713: mov rsp, r12
    rsp = v7047;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5767;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5896;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6056;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6198;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6349;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6384;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6419;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6454;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6597;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6666;

    // 0x18000fc45: mov r8, rcx
    r8 = v7089;

    // 0x18000fc52: mov r10, rdx
    r10 = v7091;

    // 0x18000fc55: imul r10, r9
    r10 = t222;

    // 0x18000fc59: mov rax, r10
    rax = v7195;

    // 0x18000fc5c: shr rax, 0x20
    rax = t223;

    // 0x18000fc60: mov rcx, r10
    rcx = v7195;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t224;

    // 0x18000fc67: shr rax, cl
    rax = t225;

    // 0x18000fc6a: xor rax, r10
    rax = t226;

    // 0x18000fc6d: imul rax, r9
    rax = t227;

    // 0x18000fc71: xor rax, rdx
    rax = t228;

    // 0x18000fc7e: imul rdx, rax
    rdx = t229;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t230;

    // 0x18000fc99: imul rdx, rax
    rdx = t231;

    // 0x18000fca7: xor r10, rdx
    r10 = t232;

    // 0x18000fcb4: imul rdx, rax
    rdx = t233;

    // 0x18000fcc2: xor r11, rdx
    r11 = t234;

    // 0x18000fccf: imul rdx, rax
    rdx = t235;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t236;

    // 0x18000fce0: mov r9, rcx
    r9 = v7250;

    // 0x18000fce8: mov rax, r9
    rax = v7302;

    // 0x18000fceb: mul r8
    rax = t237;
    rdx = t238;

    // 0x18000fcee: div r11
    rax = t239;
    rdx = t240;

    // 0x18000fcf3: mov r9, rdx
    r9 = v7320;

    // 0x18000fcfa: mov rax, r8
    rax = v7189;

    // 0x18000fcfd: mul r8
    rax = t241;
    rdx = t242;

    // 0x18000fd04: add rdx, rdi
    rdx = v7335;

    // 0x18000fd07: mov rbx, r10
    rbx = v7265;

    // 0x18000fd0a: shr rbx, cl
    rbx = t243;

    // 0x18000fd0d: add rdx, rdi
    rdx = v7343;

    // 0x18000fd10: div r11
    rax = t244;
    rdx = t245;

    // 0x18000fd13: mov r8, rdx
    r8 = v7369;

    // 0x18000fd19: mov r10, rbx
    r10 = v7353;

    // 0x18000fd1e: mov rax, r9
    rax = v7329;

    // 0x18000fd21: pop rbx
    rbx = v7109;

    // 0x18000fd22: pop rdi
    rdi = v7075;

    // 0x18000fd23: pop rsi
    rsi = v7117;

    // 0x18039013d: pop rax
    rax = t246;

    // 0x180390143: pop rax
    rax = v7384;

    // 0x18039025e: pop rbx
    rbx = v7386;

    // 0x18039025f: pop rax
    rax = v7461;

    // 0x1803901b4: pop rax
    rax = v7588;

    // 0x1812cae7e: mov rax, qword ptr [r12]
    rax = v8015;

    // 0x1810b4841: mov rdx, qword ptr [r12 + 8]
    rdx = v7389;

    // 0x1810b4846: mov r11, qword ptr [r12 + 0x198]
    r11 = v8069;

    // 0x1810b4858: mov rdi, rdx
    rdi = v8128;

    // 0x1810b485b: xor rdi, rsi
    rdi = t247;

    // 0x1810b485e: imul rdi, rsi
    rdi = t248;

    // 0x1810b4862: mov rcx, rdi
    rcx = v8143;

    // 0x1810b4865: shr rcx, 0x3c
    rcx = t249;

    // 0x1810b4869: mov rax, rdi
    rax = v8143;

    // 0x1810b486c: shr rax, 0x20
    rax = t250;

    // 0x1810b4870: shr rax, cl
    rax = t251;

    // 0x1810b4873: xor rax, rdi
    rax = t252;

    // 0x1810b4880: mov r8, rdx
    r8 = v8128;

    // 0x1810b4883: xor r8, rdi
    r8 = t253;

    // 0x1810b4886: imul r8, rdi
    r8 = t254;

    // 0x1810b488a: mov rcx, r8
    rcx = v8190;

    // 0x1810b488d: shr rcx, 0x3c
    rcx = t255;

    // 0x1810b4891: mov r9, r8
    r9 = v8190;

    // 0x1810b4894: shr r9, 0x20
    r9 = t256;

    // 0x1810b4898: shr r9, cl
    r9 = t257;

    // 0x1810b489b: imul rax, rsi
    rax = t258;

    // 0x1810b489f: xor r9, r8
    r9 = t259;

    // 0x1810b48a2: imul r9, rdi
    r9 = t260;

    // 0x1810b48a6: xor r9, rax
    r9 = t261;

    // 0x1810b48b3: mov r8, rdx
    r8 = v8128;

    // 0x1810b48b6: xor r8, rdi
    r8 = t262;

    // 0x1810b48b9: imul r8, rdi
    r8 = t263;

    // 0x1810b48bd: mov rcx, r8
    rcx = v8252;

    // 0x1810b48c0: shr rcx, 0x3c
    rcx = t264;

    // 0x1810b48c4: mov r10, r8
    r10 = v8252;

    // 0x1810b48c7: shr r10, 0x20
    r10 = t265;

    // 0x1810b48cb: shr r10, cl
    r10 = t266;

    // 0x1810b48d8: add rsi, r9
    rsi = t267;

    // 0x1810b48db: xor r10, r8
    r10 = t268;

    // 0x1810b48de: imul r10, rdi
    r10 = t269;

    // 0x1810b48e2: xor r10, rax
    r10 = t270;

    // 0x1810b48ef: xor r8, r10
    r8 = t271;

    // 0x1810b48fc: mov r9, rdx
    r9 = v8128;

    // 0x1810b48ff: xor r9, rdi
    r9 = t272;

    // 0x1810b4902: imul r9, rdi
    r9 = t273;

    // 0x1810b4906: mov rcx, r9
    rcx = v8329;

    // 0x1810b4909: shr rcx, 0x3c
    rcx = t274;

    // 0x1810b490d: mov r10, r9
    r10 = v8329;

    // 0x1810b4910: shr r10, 0x20
    r10 = t275;

    // 0x1810b4914: shr r10, cl
    r10 = t276;

    // 0x1810b4917: xor r10, r9
    r10 = t277;

    // 0x1810b491a: imul r10, rdi
    r10 = t278;

    // 0x1810b491e: xor r10, rax
    r10 = t279;

    // 0x1810b492b: xor rcx, r10
    rcx = t280;

    // 0x1810b4930: or rcx, r8
    rcx = t281;

    // 0x1810b4933: sete dil
    rdi = t282;

    // 0x1810b4941: mov r9, rdx
    r9 = v8128;

    // 0x1810b4944: xor r9, r8
    r9 = t283;

    // 0x1810b4947: imul r9, r8
    r9 = t284;

    // 0x1810b494b: mov rcx, r9
    rcx = v8412;

    // 0x1810b494e: shr rcx, 0x3c
    rcx = t285;

    // 0x1810b4952: mov r10, r9
    r10 = v8412;

    // 0x1810b4955: shr r10, 0x20
    r10 = t286;

    // 0x1810b4959: shr r10, cl
    r10 = t287;

    // 0x1810b495c: xor r10, r9
    r10 = t288;

    // 0x1810b495f: imul r10, r8
    r10 = t289;

    // 0x1810b4963: xor r10, rax
    r10 = t290;

    // 0x1810b4976: sete r9b
    r9 = t291;

    // 0x1810b497a: and r9d, edi
    r9 = t292;

    // 0x1810b497d: imul r9, rsi
    r9 = t293;

    // 0x1810b49b2: mov rbp, r11
    rbp = v8130;

    // 0x1810b49b7: mov r14, rax
    r14 = v8540;

    // 0x1810b49bf: mov rax, r9
    rax = v8486;

    // 0x1810b49c2: neg rax
    rax = t294;

    // 0x1810b49c5: mov r15, rax
    r15 = v8562;

    // 0x1810b49dc: mov rax, r12
    rax = v8594;

    // 0x1810b49e9: mov r10, rdx
    r10 = v8128;

    // 0x1810b49ec: xor r10, rdi
    r10 = t295;

    // 0x1810b49ef: imul r10, rdi
    r10 = t296;

    // 0x1810b49f3: mov rcx, r10
    rcx = v8609;

    // 0x1810b49f6: shr rcx, 0x3c
    rcx = t297;

    // 0x1810b49fa: mov r8, r10
    r8 = v8609;

    // 0x1810b49fd: shr r8, 0x20
    r8 = t298;

    // 0x1810b4a01: shr r8, cl
    r8 = t299;

    // 0x1810b4a04: sub rax, r9
    rax = t300;

    // 0x1810b4a07: xor r8, r10
    r8 = t301;

    // 0x1810b4a0a: imul r8, rdi
    r8 = t302;

    // 0x1810b4a18: mov r10, rdx
    r10 = v8128;

    // 0x1810b4a1b: xor r10, rdi
    r10 = t303;

    // 0x1810b4a1e: imul r10, rdi
    r10 = t304;

    // 0x1810b4a22: mov rcx, r10
    rcx = v8668;

    // 0x1810b4a25: shr rcx, 0x3c
    rcx = t305;

    // 0x1810b4a29: mov r11, r10
    r11 = v8668;

    // 0x1810b4a2c: shr r11, 0x20
    r11 = t306;

    // 0x1810b4a30: shr r11, cl
    r11 = t307;

    // 0x1810b4a33: xor r11, r10
    r11 = t308;

    // 0x1810b4a36: imul r11, rdi
    r11 = t309;

    // 0x1810b4a3a: xor r11, r8
    r11 = t310;

    // 0x1810b4a47: xor r10, r11
    r10 = t311;

    // 0x1810b4a54: mov r11, rdx
    r11 = v8128;

    // 0x1810b4a57: xor r11, rdi
    r11 = t312;

    // 0x1810b4a5a: imul r11, rdi
    r11 = t313;

    // 0x1810b4a5e: mov rcx, r11
    rcx = v8735;

    // 0x1810b4a61: shr rcx, 0x3c
    rcx = t314;

    // 0x1810b4a65: mov rbx, r11
    rbx = v8735;

    // 0x1810b4a68: shr rbx, 0x20
    rbx = t315;

    // 0x1810b4a6c: shr rbx, cl
    rbx = t316;

    // 0x1810b4a6f: imul rax, r14
    rax = v8638;

    // 0x1810b4a73: xor rbx, r11
    rbx = t317;

    // 0x1810b4a76: imul rbx, rdi
    rbx = t318;

    // 0x1810b4a7a: xor rbx, r8
    rbx = t319;

    // 0x1810b4a87: xor rcx, rbx
    rcx = t320;

    // 0x1810b4a8a: or rcx, r10
    rcx = t321;

    // 0x1810b4a92: sete bl
    rbx = t322;

    // 0x1810b4a9f: mov r11, rdx
    r11 = v8128;

    // 0x1810b4aa2: xor r11, r10
    r11 = t323;

    // 0x1810b4aa5: imul r11, r10
    r11 = t324;

    // 0x1810b4aa9: mov rcx, r11
    rcx = v8826;

    // 0x1810b4aac: shr rcx, 0x3c
    rcx = t325;

    // 0x1810b4ab0: mov r14, r11
    r14 = v8826;

    // 0x1810b4ab3: shr r14, 0x20
    r14 = t326;

    // 0x1810b4ab7: shr r14, cl
    r14 = t327;

    // 0x1810b4aba: and sil, bl
    rsi = t328;

    // 0x1810b4abd: xor r14, r11
    r14 = t329;

    // 0x1810b4ac0: imul r14, r10
    r14 = t330;

    // 0x1810b4ac4: xor r14, r8
    r14 = t331;

    // 0x1810b4ad3: xor rdi, r14
    rdi = t332;

    // 0x1810b4adb: sete cl
    rcx = t333;

    // 0x1810b4ade: mov rbx, rcx
    rbx = v8907;

    // 0x1810b4aeb: mov r11, rdx
    r11 = v8128;

    // 0x1810b4aee: xor r11, r10
    r11 = t334;

    // 0x1810b4af1: imul r11, r10
    r11 = t335;

    // 0x1810b4af5: mov rcx, r11
    rcx = v8922;

    // 0x1810b4af8: shr rcx, 0x3c
    rcx = t336;

    // 0x1810b4afc: mov r14, r11
    r14 = v8922;

    // 0x1810b4aff: shr r14, 0x20
    r14 = t337;

    // 0x1810b4b03: shr r14, cl
    r14 = t338;

    // 0x1810b4b06: movzx ecx, sil
    rcx = t339;

    // 0x1810b4b0a: and ebx, ecx
    rbx = t340;

    // 0x1810b4b11: xor r14, r11
    r14 = t341;

    // 0x1810b4b14: imul r14, r10
    r14 = t342;

    // 0x1810b4b18: xor r14, r8
    r14 = t343;

    // 0x1810b4b1b: mov r10, r15
    r10 = v8570;

    // 0x1810b4b1e: sub r10, rax
    r10 = t344;

    // 0x1810b4b2b: add r13, r14
    r13 = t345;

    // 0x1810b4b2e: add r13, r10
    r13 = t346;

    // 0x1810b4b31: imul r13, rbx
    r13 = t347;

    // 0x1810b4b54: mov rdi, rbp
    rdi = v8538;

    // 0x1810b4b60: sub r10, r13
    r10 = t348;

    // 0x1810b4b63: mov rcx, qword ptr [rsp + 8]
    rcx = v8011;

    // 0x1810b4b68: mov r15, qword ptr [rcx + 0x170]
    r15 = v7749;

    // 0x1810b4b79: mov r14, r15
    r14 = v9073;

    // 0x1810b4b7c: xor r14, rbp
    r14 = t349;

    // 0x1810b4b7f: imul r14, rbp
    r14 = t350;

    // 0x1810b4b83: mov rcx, r14
    rcx = v9086;

    // 0x1810b4b86: shr rcx, 0x3c
    rcx = t351;

    // 0x1810b4b8a: mov r11, r14
    r11 = v9086;

    // 0x1810b4b8d: shr r11, 0x20
    r11 = t352;

    // 0x1810b4b91: shr r11, cl
    r11 = t353;

    // 0x1810b4b9e: add r8, r10
    r8 = t354;

    // 0x1810b4ba1: xor r11, r14
    r11 = t355;

    // 0x1810b4ba4: imul r11, rbp
    r11 = t356;

    // 0x1810b4bb2: mov r14, r15
    r14 = v9073;

    // 0x1810b4bb5: xor r14, r10
    r14 = t357;

    // 0x1810b4bb8: imul r14, r10
    r14 = t358;

    // 0x1810b4bbc: mov rcx, r14
    rcx = v9147;

    // 0x1810b4bbf: shr rcx, 0x3c
    rcx = t359;

    // 0x1810b4bc3: mov rbp, r14
    rbp = v9147;

    // 0x1810b4bc6: shr rbp, 0x20
    rbp = t360;

    // 0x1810b4bca: shr rbp, cl
    rbp = t361;

    // 0x1810b4bcd: xor rbp, r14
    rbp = t362;

    // 0x1810b4bd0: imul rbp, r10
    rbp = t363;

    // 0x1810b4bd4: xor rbp, r11
    rbp = t364;

    // 0x1810b4be1: mov rbx, r15
    rbx = v9073;

    // 0x1810b4be4: xor rbx, r10
    rbx = t365;

    // 0x1810b4be7: imul rbx, r10
    rbx = t366;

    // 0x1810b4beb: mov rcx, rbx
    rcx = v9205;

    // 0x1810b4bee: shr rcx, 0x3c
    rcx = t367;

    // 0x1810b4bf2: mov r14, rbx
    r14 = v9205;

    // 0x1810b4bf5: shr r14, 0x20
    r14 = t368;

    // 0x1810b4bf9: shr r14, cl
    r14 = t369;

    // 0x1810b4c06: xor rcx, rbp
    rcx = t370;

    // 0x1810b4c09: xor r14, rbx
    r14 = t371;

    // 0x1810b4c0c: imul r14, r10
    r14 = t372;

    // 0x1810b4c10: xor r14, r11
    r14 = t373;

    // 0x1810b4c1d: xor r10, r14
    r10 = t374;

    // 0x1810b4c31: or r10, rcx
    r10 = t375;

    // 0x1810b4c34: sete bl
    rbx = t376;

    // 0x1810b4c41: mov rbp, r15
    rbp = v9073;

    // 0x1810b4c44: xor rbp, r10
    rbp = t377;

    // 0x1810b4c47: imul rbp, r10
    rbp = t378;

    // 0x1810b4c4b: mov rcx, rbp
    rcx = v9316;

    // 0x1810b4c4e: shr rcx, 0x3c
    rcx = t379;

    // 0x1810b4c52: mov r14, rbp
    r14 = v9316;

    // 0x1810b4c55: shr r14, 0x20
    r14 = t380;

    // 0x1810b4c59: shr r14, cl
    r14 = t381;

    // 0x1810b4c5c: xor r14, rbp
    r14 = t382;

    // 0x1810b4c5f: imul r14, r10
    r14 = t383;

    // 0x1810b4c66: xor r14, r11
    r14 = t384;

    // 0x1810b4c78: sete bpl
    rbp = t385;

    // 0x1810b4c8b: mov rbx, r15
    rbx = v9073;

    // 0x1810b4c8e: xor rbx, r10
    rbx = t386;

    // 0x1810b4c91: imul rbx, r10
    rbx = t387;

    // 0x1810b4c95: mov rcx, rbx
    rcx = v9409;

    // 0x1810b4c98: shr rcx, 0x3c
    rcx = t388;

    // 0x1810b4c9c: mov rsi, rbx
    rsi = v9409;

    // 0x1810b4c9f: shr rsi, 0x20
    rsi = t389;

    // 0x1810b4ca3: shr rsi, cl
    rsi = t390;

    // 0x1810b4ca6: xor rsi, rbx
    rsi = t391;

    // 0x1810b4ca9: imul rsi, r10
    rsi = t392;

    // 0x1810b4cad: xor rsi, r11
    rsi = t393;

    // 0x1810b4cb0: add r13, rax
    r13 = t394;

    // 0x1810b4cb3: sub rsi, r9
    rsi = t395;

    // 0x1810b4cb6: mov rax, rsi
    rax = v9464;

    // 0x1810b4cb9: sub rax, r13
    rax = t396;

    // 0x1810b4cbc: sub rax, r8
    rax = v9474;

    // 0x1810b4cc9: add rcx, rax
    rcx = t397;

    // 0x1810b4ccc: mov r10, qword ptr [rsp + 8]
    r10 = v8011;

    // 0x1810b4cd1: mov rax, qword ptr [r10]
    rax = v8048;

    // 0x1810b4cd9: add r9, rax
    r9 = t398;

    // 0x1810b4ce1: add r13, r9
    r13 = t399;

    // 0x1810b4ce4: add r13, r8
    r13 = v9534;

    // 0x1810b4ceb: add r13, rcx
    r13 = v9542;

    // 0x1810b4cee: mov rax, qword ptr [r10 + 0x78]
    rax = v7250;

    // 0x1810b4cf2: mov rcx, qword ptr [r10 + 0x120]
    rcx = v7392;

    // 0x1810b4cf9: sub rax, rcx
    rax = t400;

    // 0x1810b4cfc: mov r11, rbp
    r11 = v9391;

    // 0x1810b4cff: or r11, rdi
    r11 = v9279;

    // 0x1810b4d02: mov bl, byte ptr [rsp + 5]
    rbx = t401;

    // 0x1810b4d0b: or bl, r8b
    rbx = t401;

    // 0x1810b4d0e: mov rdi, qword ptr [rsp + 0x20]
    rdi = v8889;

    // 0x1810b4d13: or rdi, qword ptr [rsp + 0x38]
    rdi = t402;

    // 0x1810b4d18: setne dil
    rdi = t403;

    // 0x1810b4d1c: or dil, r8b
    rdi = t403;

    // 0x1810b4d1f: and dil, bl
    rdi = t404;

    // 0x1810b4d22: movzx r8d, dil
    r8 = t405;

    // 0x1810b4d26: or r8, r11
    r8 = v9621;

    // 0x1810b4d29: imul r8, rax
    r8 = t406;

    // 0x1810b4d2d: add r8, rcx
    r8 = t407;

    // 0x1810b4d3f: mov rax, qword ptr [rsp + 0x48]
    rax = v8540;

    // 0x1810b4d49: mov rcx, r15
    rcx = v9073;

    // 0x1810b4d4c: shr rcx, 6
    rcx = t408;

    // 0x1810b4d5a: and rax, rcx
    rax = t409;

    // 0x1810b4d5d: and ecx, 0xffffe000
    rcx = t410;

    // 0x1810b4d63: mov edi, r15d
    rdi = t411;

    // 0x1810b4d66: shr edi, 6
    rdi = t412;

    // 0x1810b4d69: and edi, 0x1fff
    rdi = t413;

    // 0x1810b4d6f: or rdi, rcx
    rdi = t414;

    // 0x1810b4d72: or rax, rdi
    rax = t415;

    // 0x1810b4d75: shl rdi, 0x26
    rdi = t416;

    // 0x1810b4d79: mov ecx, r15d
    rcx = t417;

    // 0x1810b4d7c: and ecx, 0x3f
    rcx = t418;

    // 0x1810b4d7f: shl rcx, 0x20
    rcx = t419;

    // 0x1810b4d83: or rcx, rdi
    rcx = t420;

    // 0x1810b4d90: and r9, rcx
    r9 = t421;

    // 0x1810b4d93: lea rdi, [rcx + rdx]
    rdi = t422;

    // 0x1810b4d97: and rcx, rdx
    rcx = t423;

    // 0x1810b4d9a: mov rbx, rdi
    rbx = v9769;

    // 0x1810b4d9d: sub rdi, rcx
    rdi = t424;

    // 0x1810b4daa: and rbx, r10
    rbx = t425;

    // 0x1810b4dad: shr rdx, 0x27
    rdx = t426;

    // 0x1810b4db1: shr rax, 1
    rax = t427;

    // 0x1810b4db4: mov ecx, eax
    rcx = t428;

    // 0x1810b4db6: and ecx, edx
    rcx = t429;

    // 0x1810b4dbb: adc eax, edx
    rax = t430;

    // 0x1810b4dbd: and rdi, r10
    rdi = t431;

    // 0x1810b4dc3: sbb eax, ecx
    rax = t432;

    // 0x1810b4dc5: shl rax, 0x27
    rax = t433;

    // 0x1810b4dc9: or rdi, rax
    rdi = t434;

    // 0x1810b4dd6: and rcx, rdi
    rcx = t435;

    // 0x1810b4dd9: shr rax, 0x2a
    rax = t436;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    rbx = t437;

    // 0x1810b4ded: mul rdx
    rax = t438;
    rdx = t439;

    // 0x1810b4df0: mov r9, rax
    r9 = v9900;

    // 0x1810b4df3: mov rdi, rdx
    rdi = v9901;

    // 0x1810b4e00: mov rax, rcx
    rax = v9879;

    // 0x1810b4e03: mul rdx
    rax = t440;
    rdx = t441;

    // 0x1810b4e06: add edi, ebx
    rdi = t442;

    // 0x1810b4e08: add rax, r9
    rax = t443;

    // 0x1810b4e0b: adc edx, edi
    rdx = t444;

    // 0x1810b4e17: lea rdi, [rax + rcx]
    rdi = t445;

    // 0x1810b4e1b: and rcx, rax
    rcx = t446;

    // 0x1810b4e1e: add rcx, rcx
    rcx = t447;

    // 0x1810b4e21: mov rbx, rdi
    rbx = v9946;

    // 0x1810b4e24: sub rdi, rcx
    rdi = t448;

    // 0x1810b4e27: shl edx, 0x19
    rdx = t449;

    // 0x1810b4e2a: mov r9, rax
    r9 = v9927;

    // 0x1810b4e2d: shr r9, 0x27
    r9 = t450;

    // 0x1810b4e31: or r9d, edx
    r9 = t451;

    // 0x1810b4e34: mov rcx, rax
    rcx = v9927;

    // 0x1810b4e37: and rcx, r10
    rcx = t452;

    // 0x1810b4e3a: and rbx, r10
    rbx = t453;

    // 0x1810b4e3d: and rdi, r10
    rdi = t454;

    // 0x1810b4e40: shr rax, 0x26
    rax = t455;

    // 0x1810b4e44: and eax, 0xdfb21e
    rax = t456;

    // 0x1810b4e4e: seta dl
    rdx = t457;

    // 0x1810b4e51: or edx, eax
    rdx = t458;

    // 0x1810b4e60: lea rax, [rcx + r13 + 0x26aa7]
    rax = t459;

    // 0x1810b4e68: mov r10, qword ptr [rsp + 8]
    r10 = v8011;

    // 0x1810b4e74: adc r9d, 0
    r9 = t460;

    // 0x1810b4e78: sub r9d, edx
    r9 = t461;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    r9 = t462;

    // 0x1810b4e82: shl r9, 0x27
    r9 = t463;

    // 0x1810b4e93: add rdi, rdx
    rdi = t464;

    // 0x1810b4e96: add rdi, r9
    rdi = t465;

    // 0x1810b4e99: add rdx, r15
    rdx = t466;

    // 0x1810b4e9c: mov r9, qword ptr [rsp + 0x10]
    r9 = t467;

    // 0x1810b4ea1: imul rdi, r9
    rdi = t468;

    // 0x1810b4ea5: sub rdx, rdi
    rdx = t469;

    // 0x1810b4eac: add rdi, r14
    rdi = t470;

    // 0x1810b4eb9: add r8, rdi
    r8 = t471;

    // 0x1810b4ebc: add r8, rdx
    r8 = v10193;

    // 0x1810b4ed4: or rdx, rbp
    rdx = v10231;

    // 0x1810b4ee1: imul rdi, rdx
    rdi = v10245;

    // 0x1810b4ef2: imul rdx, qword ptr [r10 + 0x178]
    rdx = v7131;

    // 0x1810b4f01: mov rdi, qword ptr [rsp + 0x50]
    rdi = v8562;

    // 0x1810b4f06: mov r11, qword ptr [rsp + 0x30]
    r11 = v9502;

    // 0x1810b4f0b: sub rdi, r11
    rdi = t472;

    // 0x1810b4f18: add rdx, rdi
    rdx = t473;

    // 0x1810b4f1b: mov r8, qword ptr [rsp + 0x28]
    r8 = v9279;

    // 0x1810b4f24: sub rsi, rdx
    rsi = v9464;

    // 0x1810b4f31: add rdi, rsi
    rdi = t474;

    // 0x1810b4f34: add rdx, qword ptr [rsp + 0x40]
    rdx = v9515;

    // 0x1810b4f43: add rsi, rdx
    rsi = t475;

    // 0x1810b4f4a: add rsi, rdi
    rsi = v10332;

    // 0x1810b4f72: imul rdx, r9
    rdx = t476;

    // 0x1810b4f7d: imul r12, r9
    r12 = t477;

    // 0x1810b4f8b: add rsi, r12
    rsi = t478;

    // 0x1810b4f92: sub r12, rsi
    r12 = v10398;

    // 0x1810b4f95: add r12, rcx
    r12 = t479;

    // 0x1810b4f9c: add rsi, rdx
    rsi = v10386;

    // 0x1810b4f9f: add rsi, r12
    rsi = v10436;

    // 0x1810b4fac: add rcx, rsi
    rcx = t480;

    // 0x1810b4faf: add rax, qword ptr [r10 + 0x50]
    rax = t481;

    // 0x1810b4fb3: add rcx, rax
    rcx = t482;

    // 0x1810b4fb6: mov r12, r10
    r12 = v10073;

    // 0x1810b4fbd: pop rbp
    rbp = v7131;

    // 0x1803ae33f: mov rsp, r12
    rsp = v10478;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7389;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7371;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9634;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7369;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7280;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7097;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7101;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7329;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7585;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7111;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7392;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7121;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10201;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10261;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7381;

    // 0x1803ae34f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t490;
    *(uint8_t*)0x7fff001fee7e = t491;
    *(uint8_t*)0x7fff001fee7d = t492;
    *(uint8_t*)0x7fff001fee7c = t493;
    *(uint8_t*)0x7fff001fee7b = t494;
    *(uint8_t*)0x7fff001fee7a = t495;
    *(uint8_t*)0x7fff001fee79 = t496;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t504;
    *(uint8_t*)0x7fff001feebe = t505;
    *(uint8_t*)0x7fff001feebd = t506;
    *(uint8_t*)0x7fff001feebc = t507;
    *(uint8_t*)0x7fff001feebb = t508;
    *(uint8_t*)0x7fff001feeba = t509;
    *(uint8_t*)0x7fff001feeb9 = t510;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t511;
    *(uint8_t*)0x7fff001feec6 = t512;
    *(uint8_t*)0x7fff001feec5 = t513;
    *(uint8_t*)0x7fff001feec4 = t514;
    *(uint8_t*)0x7fff001feec3 = t515;
    *(uint8_t*)0x7fff001feec2 = t516;
    *(uint8_t*)0x7fff001feec1 = t517;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t518;
    *(uint8_t*)0x7fff001feee6 = t519;
    *(uint8_t*)0x7fff001feee5 = t520;
    *(uint8_t*)0x7fff001feee4 = t521;
    *(uint8_t*)0x7fff001feee3 = t522;
    *(uint8_t*)0x7fff001feee2 = t523;
    *(uint8_t*)0x7fff001feee1 = t524;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t525;
    *(uint8_t*)0x7fff001feefe = t526;
    *(uint8_t*)0x7fff001feefd = t527;
    *(uint8_t*)0x7fff001feefc = t528;
    *(uint8_t*)0x7fff001feefb = t529;
    *(uint8_t*)0x7fff001feefa = t530;
    *(uint8_t*)0x7fff001feef9 = t531;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t532;
    *(uint8_t*)0x7fff001fef0e = t533;
    *(uint8_t*)0x7fff001fef0d = t534;
    *(uint8_t*)0x7fff001fef0c = t535;
    *(uint8_t*)0x7fff001fef0b = t536;
    *(uint8_t*)0x7fff001fef0a = t537;
    *(uint8_t*)0x7fff001fef09 = t538;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t546;
    *(uint8_t*)0x7fff001fef66 = t547;
    *(uint8_t*)0x7fff001fef65 = t548;
    *(uint8_t*)0x7fff001fef64 = t549;
    *(uint8_t*)0x7fff001fef63 = t550;
    *(uint8_t*)0x7fff001fef62 = t551;
    *(uint8_t*)0x7fff001fef61 = t552;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t553;
    *(uint8_t*)0x7fff001fef7e = t554;
    *(uint8_t*)0x7fff001fef7d = t555;
    *(uint8_t*)0x7fff001fef7c = t556;
    *(uint8_t*)0x7fff001fef7b = t557;
    *(uint8_t*)0x7fff001fef7a = t558;
    *(uint8_t*)0x7fff001fef79 = t559;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t560;
    *(uint8_t*)0x7fff001fefbe = t561;
    *(uint8_t*)0x7fff001fefbd = t562;
    *(uint8_t*)0x7fff001fefbc = t563;
    *(uint8_t*)0x7fff001fefbb = t564;
    *(uint8_t*)0x7fff001fefba = t565;
    *(uint8_t*)0x7fff001fefb9 = t566;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ace4d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18098aeef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18098af00: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d8eb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t560;
    *(uint8_t*)0x7fff001fee36 = t561;
    *(uint8_t*)0x7fff001fee35 = t562;
    *(uint8_t*)0x7fff001fee34 = t563;
    *(uint8_t*)0x7fff001fee33 = t564;
    *(uint8_t*)0x7fff001fee32 = t565;
    *(uint8_t*)0x7fff001fee31 = t566;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d8f04: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf2f1b3131846820;

    // 0x1816d8f1c: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1fcf59a476020d16;

    // 0x1816d8f2d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1fcf59a476020d15;

    // 0x1816d8f46: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x1816d8f64: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2937;

    // 0x1816d8faf: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3018;

    // 0x1816d8fdd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1816d900b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3138;

    // 0x1816d9039: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3198;

    // 0x1816d9067: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3258;

    // 0x1816d9095: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3318;

    // 0x1816d90c3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x88;
    *(uint8_t*)0x7fff001fed0e = 0x5b;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0x19;
    *(uint8_t*)0x7fff001fed0b = 0x3f;
    *(uint8_t*)0x7fff001fed0a = 0x3e;
    *(uint8_t*)0x7fff001fed09 = 0x78;
    *(uint64_t*)0x7fff001fed08 = v3378;

    // 0x1816d9121: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3480;

    // 0x1816d91a4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3514;

    // 0x1816d91df: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t567;
    *(uint8_t*)0x7fff001fecfe = t568;
    *(uint8_t*)0x7fff001fecfd = t569;
    *(uint8_t*)0x7fff001fecfc = t570;
    *(uint8_t*)0x7fff001fecfb = t571;
    *(uint8_t*)0x7fff001fecfa = t572;
    *(uint8_t*)0x7fff001fecf9 = t573;
    *(uint64_t*)0x7fff001fecf8 = v3707;

    // 0x1816d9238: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x756d0fd2d9447141;

    // 0x1816d9256: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x83899ce636dc35bd;

    // 0x1816d9269: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x83899ce636dc35be;

    // 0x1816d9331: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4083;

    // 0x1816d9338: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3840;

    // 0x1816d9342: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4114;

    // 0x1816d935d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t574;
    *(uint8_t*)0x7fff001fed2e = t575;
    *(uint8_t*)0x7fff001fed2d = t576;
    *(uint8_t*)0x7fff001fed2c = t577;
    *(uint8_t*)0x7fff001fed2b = t578;
    *(uint8_t*)0x7fff001fed2a = t579;
    *(uint8_t*)0x7fff001fed29 = t580;
    *(uint64_t*)0x7fff001fed28 = v4149;

    // 0x1816d9371: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t581;
    *(uint8_t*)0x7fff001fecf6 = t582;
    *(uint8_t*)0x7fff001fecf5 = t583;
    *(uint8_t*)0x7fff001fecf4 = t584;
    *(uint8_t*)0x7fff001fecf3 = t585;
    *(uint8_t*)0x7fff001fecf2 = t586;
    *(uint8_t*)0x7fff001fecf1 = t587;
    *(uint64_t*)0x7fff001fecf0 = v3923;

    // 0x1816d93ac: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v4247;

    // 0x1816d93bc: movzx ecx, dl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x1816d93bf: and edi, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1816d93c4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t598;
    *(uint8_t*)0x7fff001fed9e = t599;
    *(uint8_t*)0x7fff001fed9d = t600;
    *(uint8_t*)0x7fff001fed9c = t601;
    *(uint8_t*)0x7fff001fed9b = t602;
    *(uint8_t*)0x7fff001fed9a = t603;
    *(uint8_t*)0x7fff001fed99 = t604;
    *(uint64_t*)0x7fff001fed98 = v4274;

    // 0x1816d93fa: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t605;
    *(uint8_t*)0x7fff001fecee = t606;
    *(uint8_t*)0x7fff001feced = t607;
    *(uint8_t*)0x7fff001fecec = t608;
    *(uint8_t*)0x7fff001feceb = t609;
    *(uint8_t*)0x7fff001fecea = t610;
    *(uint8_t*)0x7fff001fece9 = t611;
    *(uint64_t*)0x7fff001fece8 = v4345;

    // 0x1816d941b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
    *(uint64_t*)0x7fff001fee20 = v4393;

    // 0x1816d9495: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t619;
    *(uint8_t*)0x7fff001fed46 = t620;
    *(uint8_t*)0x7fff001fed45 = t621;
    *(uint8_t*)0x7fff001fed44 = t622;
    *(uint8_t*)0x7fff001fed43 = t623;
    *(uint8_t*)0x7fff001fed42 = t624;
    *(uint8_t*)0x7fff001fed41 = t625;
    *(uint64_t*)0x7fff001fed40 = v4537;

    // 0x1816d94db: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t626;
    *(uint8_t*)0x7fff001fed4e = t627;
    *(uint8_t*)0x7fff001fed4d = t628;
    *(uint8_t*)0x7fff001fed4c = t629;
    *(uint8_t*)0x7fff001fed4b = t630;
    *(uint8_t*)0x7fff001fed4a = t631;
    *(uint8_t*)0x7fff001fed49 = t632;
    *(uint64_t*)0x7fff001fed48 = v4615;

    // 0x1816d94f2: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t633;
    *(uint8_t*)0x7fff001fed86 = t634;
    *(uint8_t*)0x7fff001fed85 = t635;
    *(uint8_t*)0x7fff001fed84 = t636;
    *(uint8_t*)0x7fff001fed83 = t637;
    *(uint8_t*)0x7fff001fed82 = t638;
    *(uint8_t*)0x7fff001fed81 = t639;
    *(uint64_t*)0x7fff001fed80 = v4428;

    // 0x1816d952b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t640;
    *(uint8_t*)0x7fff001fed56 = t641;
    *(uint8_t*)0x7fff001fed55 = t642;
    *(uint8_t*)0x7fff001fed54 = t643;
    *(uint8_t*)0x7fff001fed53 = t644;
    *(uint8_t*)0x7fff001fed52 = t645;
    *(uint8_t*)0x7fff001fed51 = t646;
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x1816d9532: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xb4;
    *(uint8_t*)0x7fff001fedae = 0x92;
    *(uint8_t*)0x7fff001fedad = 0x16;
    *(uint8_t*)0x7fff001fedac = 0x15;
    *(uint8_t*)0x7fff001fedab = 0x8b;
    *(uint8_t*)0x7fff001fedaa = 0xdb;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1816d954f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4758;

    // 0x1816d958c: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v4420;

    // 0x1816d9596: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x16;
    *(uint8_t*)0x7fff001feda5 = 0xe5;
    *(uint8_t*)0x7fff001feda4 = 0xe5;
    *(uint8_t*)0x7fff001feda3 = 0xcd;
    *(uint8_t*)0x7fff001feda2 = 0x98;
    *(uint8_t*)0x7fff001feda1 = 0x69;
    *(uint64_t*)0x7fff001feda0 = v4849;

    // 0x1816d95a1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v4862;

    // 0x1816d95ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t647;
    *(uint8_t*)0x7fff001fed7e = t648;
    *(uint8_t*)0x7fff001fed7d = t649;
    *(uint8_t*)0x7fff001fed7c = t650;
    *(uint8_t*)0x7fff001fed7b = t651;
    *(uint8_t*)0x7fff001fed7a = t652;
    *(uint8_t*)0x7fff001fed79 = t653;
    *(uint64_t*)0x7fff001fed78 = v4875;

    // 0x1816d95c1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t654;
    *(uint8_t*)0x7fff001fed66 = t655;
    *(uint8_t*)0x7fff001fed65 = t656;
    *(uint8_t*)0x7fff001fed64 = t657;
    *(uint8_t*)0x7fff001fed63 = t658;
    *(uint8_t*)0x7fff001fed62 = t659;
    *(uint8_t*)0x7fff001fed61 = t660;
    *(uint64_t*)0x7fff001fed60 = v4890;

    // 0x1816d95cf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t661;
    *(uint8_t*)0x7fff001fedb6 = t662;
    *(uint8_t*)0x7fff001fedb5 = t663;
    *(uint8_t*)0x7fff001fedb4 = t664;
    *(uint8_t*)0x7fff001fedb3 = t665;
    *(uint8_t*)0x7fff001fedb2 = t666;
    *(uint8_t*)0x7fff001fedb1 = t667;
    *(uint64_t*)0x7fff001fedb0 = v4903;

    // 0x1816d95e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t668;
    *(uint8_t*)0x7fff001fedbe = t669;
    *(uint8_t*)0x7fff001fedbd = t670;
    *(uint8_t*)0x7fff001fedbc = t671;
    *(uint8_t*)0x7fff001fedbb = t672;
    *(uint8_t*)0x7fff001fedba = t673;
    *(uint8_t*)0x7fff001fedb9 = t674;
    *(uint64_t*)0x7fff001fedb8 = v4918;

    // 0x1816d95ec: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t675;
    *(uint8_t*)0x7fff001fed26 = t676;
    *(uint8_t*)0x7fff001fed25 = t677;
    *(uint8_t*)0x7fff001fed24 = t678;
    *(uint8_t*)0x7fff001fed23 = t679;
    *(uint8_t*)0x7fff001fed22 = t680;
    *(uint8_t*)0x7fff001fed21 = t681;
    *(uint64_t*)0x7fff001fed20 = v4931;

    // 0x1816d9605: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001fece7 = 0xe2;
    *(uint8_t*)0x7fff001fece6 = 0xe1;
    *(uint8_t*)0x7fff001fece5 = 0x6b;
    *(uint8_t*)0x7fff001fece4 = 0xb9;
    *(uint8_t*)0x7fff001fece3 = 0x51;
    *(uint8_t*)0x7fff001fece2 = 0x1a;
    *(uint8_t*)0x7fff001fece1 = 0x11;
    *(uint64_t*)0x7fff001fece0 = v4948;

    // 0x1816d9609: and r13d, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x1816d960c: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t683;
    *(uint8_t*)0x7fff001fedfe = t684;
    *(uint8_t*)0x7fff001fedfd = t685;
    *(uint8_t*)0x7fff001fedfc = t686;
    *(uint8_t*)0x7fff001fedfb = t687;
    *(uint8_t*)0x7fff001fedfa = t688;
    *(uint8_t*)0x7fff001fedf9 = t689;
    *(uint64_t*)0x7fff001fedf8 = v4962;

    // 0x1816d961a: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t690;
    *(uint8_t*)0x7fff001fed16 = t691;
    *(uint8_t*)0x7fff001fed15 = t692;
    *(uint8_t*)0x7fff001fed14 = t693;
    *(uint8_t*)0x7fff001fed13 = t694;
    *(uint8_t*)0x7fff001fed12 = t695;
    *(uint8_t*)0x7fff001fed11 = t696;
    *(uint64_t*)0x7fff001fed10 = v4991;

    // 0x1816d9640: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x16;
    *(uint8_t*)0x7fff001fed1d = 0xe5;
    *(uint8_t*)0x7fff001fed1c = 0xe5;
    *(uint8_t*)0x7fff001fed1b = 0xcd;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0x69;
    *(uint64_t*)0x7fff001fed18 = v5035;

    // 0x1816d971c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5282;

    // 0x1816d973b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4916;

    // 0x1816d9771: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5dd382e348507673;

    // 0x1816d9798: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xe2;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x6b;
    *(uint8_t*)0x7fff001fed6c = 0xb9;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0x1a;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v5412;

    // 0x1816d97c3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe2;
    *(uint8_t*)0x7fff001fedc6 = 0xe1;
    *(uint8_t*)0x7fff001fedc5 = 0x6b;
    *(uint8_t*)0x7fff001fedc4 = 0xb9;
    *(uint8_t*)0x7fff001fedc3 = 0x51;
    *(uint8_t*)0x7fff001fedc2 = 0x1a;
    *(uint8_t*)0x7fff001fedc1 = 0x11;
    *(uint64_t*)0x7fff001fedc0 = v5435;

    // 0x1816d97d9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe2;
    *(uint8_t*)0x7fff001fedd6 = 0xe1;
    *(uint8_t*)0x7fff001fedd5 = 0x6b;
    *(uint8_t*)0x7fff001fedd4 = 0xb9;
    *(uint8_t*)0x7fff001fedd3 = 0x51;
    *(uint8_t*)0x7fff001fedd2 = 0x1a;
    *(uint8_t*)0x7fff001fedd1 = 0x11;
    *(uint64_t*)0x7fff001fedd0 = v5452;

    // 0x1816d97ef: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xe2;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0x6b;
    *(uint8_t*)0x7fff001fedcc = 0xb9;
    *(uint8_t*)0x7fff001fedcb = 0x51;
    *(uint8_t*)0x7fff001fedca = 0x1a;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v5469;

    // 0x1816d9808: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5486;

    // 0x1816d9871: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5512;

    // 0x1816d987c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t697;
    *(uint8_t*)0x7fff001fee1e = t698;
    *(uint8_t*)0x7fff001fee1d = t699;
    *(uint8_t*)0x7fff001fee1c = t700;
    *(uint8_t*)0x7fff001fee1b = t701;
    *(uint8_t*)0x7fff001fee1a = t702;
    *(uint8_t*)0x7fff001fee19 = t703;
    *(uint64_t*)0x7fff001fee18 = v5641;

    // 0x1816d98ad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t704;
    *(uint8_t*)0x7fff001fee26 = t705;
    *(uint8_t*)0x7fff001fee25 = t706;
    *(uint8_t*)0x7fff001fee24 = t707;
    *(uint8_t*)0x7fff001fee23 = t708;
    *(uint8_t*)0x7fff001fee22 = t709;
    *(uint8_t*)0x7fff001fee21 = t710;
    *(uint64_t*)0x7fff001fee20 = v5682;

    // 0x1816d98bb: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5704;

    // 0x1816d9944: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5906;

    // 0x1816d994b: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5925;

    // 0x1816d996f: movzx eax, dl
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x1816d99b9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6083;

    // 0x1816d99d9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t713;
    *(uint8_t*)0x7fff001fee46 = t714;
    *(uint8_t*)0x7fff001fee45 = t715;
    *(uint8_t*)0x7fff001fee44 = t716;
    *(uint8_t*)0x7fff001fee43 = t717;
    *(uint8_t*)0x7fff001fee42 = t718;
    *(uint8_t*)0x7fff001fee41 = t719;
    *(uint64_t*)0x7fff001fee40 = v6121;

    // 0x1816d99dd: mov qword ptr [r13 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t720;
    *(uint8_t*)0x7fff001fee4e = t721;
    *(uint8_t*)0x7fff001fee4d = t722;
    *(uint8_t*)0x7fff001fee4c = t723;
    *(uint8_t*)0x7fff001fee4b = t724;
    *(uint8_t*)0x7fff001fee4a = t725;
    *(uint8_t*)0x7fff001fee49 = t726;
    *(uint64_t*)0x7fff001fee48 = v5767;

    // 0x1816d99e1: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t727;
    *(uint8_t*)0x7fff001feebe = t728;
    *(uint8_t*)0x7fff001feebd = t729;
    *(uint8_t*)0x7fff001feebc = t730;
    *(uint8_t*)0x7fff001feebb = t731;
    *(uint8_t*)0x7fff001feeba = t732;
    *(uint8_t*)0x7fff001feeb9 = t733;
    *(uint64_t*)0x7fff001feeb8 = v5896;

    // 0x1816d99e5: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t734;
    *(uint8_t*)0x7fff001feec6 = t735;
    *(uint8_t*)0x7fff001feec5 = t736;
    *(uint8_t*)0x7fff001feec4 = t737;
    *(uint8_t*)0x7fff001feec3 = t738;
    *(uint8_t*)0x7fff001feec2 = t739;
    *(uint8_t*)0x7fff001feec1 = t740;
    *(uint64_t*)0x7fff001feec0 = v6056;

    // 0x1816d99f4: movzx edx, dl
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x1816d9a01: mov qword ptr [r13 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t743;
    *(uint8_t*)0x7fff001feefe = t744;
    *(uint8_t*)0x7fff001feefd = t745;
    *(uint8_t*)0x7fff001feefc = t746;
    *(uint8_t*)0x7fff001feefb = t747;
    *(uint8_t*)0x7fff001feefa = t748;
    *(uint8_t*)0x7fff001feef9 = t749;
    *(uint64_t*)0x7fff001feef8 = v6198;

    // 0x1816d9a44: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6255;

    // 0x1816d9a85: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t750;
    *(uint8_t*)0x7fff001fef36 = t751;
    *(uint8_t*)0x7fff001fef35 = t752;
    *(uint8_t*)0x7fff001fef34 = t753;
    *(uint8_t*)0x7fff001fef33 = t754;
    *(uint8_t*)0x7fff001fef32 = t755;
    *(uint8_t*)0x7fff001fef31 = t756;
    *(uint64_t*)0x7fff001fef30 = v6349;

    // 0x1816d9aa1: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t757;
    *(uint8_t*)0x7fff001fef3e = t758;
    *(uint8_t*)0x7fff001fef3d = t759;
    *(uint8_t*)0x7fff001fef3c = t760;
    *(uint8_t*)0x7fff001fef3b = t761;
    *(uint8_t*)0x7fff001fef3a = t762;
    *(uint8_t*)0x7fff001fef39 = t763;
    *(uint64_t*)0x7fff001fef38 = v6384;

    // 0x1816d9abd: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t764;
    *(uint8_t*)0x7fff001fef66 = t765;
    *(uint8_t*)0x7fff001fef65 = t766;
    *(uint8_t*)0x7fff001fef64 = t767;
    *(uint8_t*)0x7fff001fef63 = t768;
    *(uint8_t*)0x7fff001fef62 = t769;
    *(uint8_t*)0x7fff001fef61 = t770;
    *(uint64_t*)0x7fff001fef60 = v6419;

    // 0x1816d9ad6: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t771;
    *(uint8_t*)0x7fff001fef7e = t772;
    *(uint8_t*)0x7fff001fef7d = t773;
    *(uint8_t*)0x7fff001fef7c = t774;
    *(uint8_t*)0x7fff001fef7b = t775;
    *(uint8_t*)0x7fff001fef7a = t776;
    *(uint8_t*)0x7fff001fef79 = t777;
    *(uint64_t*)0x7fff001fef78 = v6454;

    // 0x1816d9b5f: mov qword ptr [r13 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v6597;

    // 0x1816d9b87: mov qword ptr [r13 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t778;
    *(uint8_t*)0x7fff001fefbe = t779;
    *(uint8_t*)0x7fff001fefbd = t780;
    *(uint8_t*)0x7fff001fefbc = t781;
    *(uint8_t*)0x7fff001fefbb = t782;
    *(uint8_t*)0x7fff001fefba = t783;
    *(uint8_t*)0x7fff001fefb9 = t784;
    *(uint64_t*)0x7fff001fefb8 = v6666;

    // 0x1816d9bd7: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v6765;

    // 0x1816d9c27: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t792;
    *(uint8_t*)0x7fff001fefe6 = t793;
    *(uint8_t*)0x7fff001fefe5 = t794;
    *(uint8_t*)0x7fff001fefe4 = t795;
    *(uint8_t*)0x7fff001fefe3 = t796;
    *(uint8_t*)0x7fff001fefe2 = t797;
    *(uint8_t*)0x7fff001fefe1 = t798;
    *(uint64_t*)0x7fff001fefe0 = v6845;

    // 0x1816d9c61: mov qword ptr [r13 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t799;
    *(uint8_t*)0x7fff001fefee = t800;
    *(uint8_t*)0x7fff001fefed = t801;
    *(uint8_t*)0x7fff001fefec = t802;
    *(uint8_t*)0x7fff001fefeb = t803;
    *(uint8_t*)0x7fff001fefea = t804;
    *(uint8_t*)0x7fff001fefe9 = t805;
    *(uint64_t*)0x7fff001fefe8 = v6900;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t806;
    *(uint8_t*)0x7fff001feff6 = t807;
    *(uint8_t*)0x7fff001feff5 = t808;
    *(uint8_t*)0x7fff001feff4 = t809;
    *(uint8_t*)0x7fff001feff3 = t810;
    *(uint8_t*)0x7fff001feff2 = t811;
    *(uint8_t*)0x7fff001feff1 = t812;
    *(uint64_t*)0x7fff001feff0 = v7117;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t813;
    *(uint8_t*)0x7fff001fefee = t814;
    *(uint8_t*)0x7fff001fefed = t815;
    *(uint8_t*)0x7fff001fefec = t816;
    *(uint8_t*)0x7fff001fefeb = t817;
    *(uint8_t*)0x7fff001fefea = t818;
    *(uint8_t*)0x7fff001fefe9 = t819;
    *(uint64_t*)0x7fff001fefe8 = v7075;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t820;
    *(uint8_t*)0x7fff001fefe6 = t821;
    *(uint8_t*)0x7fff001fefe5 = t822;
    *(uint8_t*)0x7fff001fefe4 = t823;
    *(uint8_t*)0x7fff001fefe3 = t824;
    *(uint8_t*)0x7fff001fefe2 = t825;
    *(uint8_t*)0x7fff001fefe1 = t826;
    *(uint64_t*)0x7fff001fefe0 = v7109;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t827;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t828;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t829;
    *(uint8_t*)0x7fff001fee4e = t830;
    *(uint8_t*)0x7fff001fee4d = t831;
    *(uint8_t*)0x7fff001fee4c = t832;
    *(uint8_t*)0x7fff001fee4b = t833;
    *(uint8_t*)0x7fff001fee4a = t834;
    *(uint8_t*)0x7fff001fee49 = t835;
    *(uint64_t*)0x7fff001fee48 = v7389;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t836;
    *(uint8_t*)0x7fff001fee36 = t837;
    *(uint8_t*)0x7fff001fee35 = t838;
    *(uint8_t*)0x7fff001fee34 = t839;
    *(uint8_t*)0x7fff001fee33 = t840;
    *(uint8_t*)0x7fff001fee32 = t841;
    *(uint8_t*)0x7fff001fee31 = t842;
    *(uint64_t*)0x7fff001fee30 = v7384;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t843;
    *(uint8_t*)0x7fff001fee2e = t844;
    *(uint8_t*)0x7fff001fee2d = t845;
    *(uint8_t*)0x7fff001fee2c = t846;
    *(uint8_t*)0x7fff001fee2b = t847;
    *(uint8_t*)0x7fff001fee2a = t848;
    *(uint8_t*)0x7fff001fee29 = t849;
    *(uint64_t*)0x7fff001fee28 = t246;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t850;
    *(uint8_t*)0x7fff001fee56 = t851;
    *(uint8_t*)0x7fff001fee55 = t852;
    *(uint8_t*)0x7fff001fee54 = t853;
    *(uint8_t*)0x7fff001fee53 = t854;
    *(uint8_t*)0x7fff001fee52 = t855;
    *(uint8_t*)0x7fff001fee51 = t849;
    *(uint64_t*)0x7fff001fee50 = v7447;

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
    *(uint8_t*)0x7fff001fee7f = t856;
    *(uint8_t*)0x7fff001fee7e = t857;
    *(uint8_t*)0x7fff001fee7d = t858;
    *(uint8_t*)0x7fff001fee7c = t859;
    *(uint8_t*)0x7fff001fee7b = t860;
    *(uint8_t*)0x7fff001fee7a = t861;
    *(uint8_t*)0x7fff001fee79 = t862;
    *(uint64_t*)0x7fff001fee78 = v7371;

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
    *(uint8_t*)0x7fff001fee2f = t836;
    *(uint8_t*)0x7fff001fee2e = t837;
    *(uint8_t*)0x7fff001fee2d = t838;
    *(uint8_t*)0x7fff001fee2c = t839;
    *(uint8_t*)0x7fff001fee2b = t840;
    *(uint8_t*)0x7fff001fee2a = t841;
    *(uint8_t*)0x7fff001fee29 = t842;
    *(uint64_t*)0x7fff001fee28 = v7461;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t863;
    *(uint8_t*)0x7fff001fee26 = t864;
    *(uint8_t*)0x7fff001fee25 = t865;
    *(uint8_t*)0x7fff001fee24 = t866;
    *(uint8_t*)0x7fff001fee23 = t867;
    *(uint8_t*)0x7fff001fee22 = t868;
    *(uint8_t*)0x7fff001fee21 = t869;
    *(uint64_t*)0x7fff001fee20 = v7386;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7572;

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
    *(uint8_t*)0x7fff001feebf = t870;
    *(uint8_t*)0x7fff001feebe = t871;
    *(uint8_t*)0x7fff001feebd = t872;
    *(uint8_t*)0x7fff001feebc = t873;
    *(uint8_t*)0x7fff001feebb = t874;
    *(uint8_t*)0x7fff001feeba = t875;
    *(uint8_t*)0x7fff001feeb9 = t876;
    *(uint64_t*)0x7fff001feeb8 = v7250;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t856;
    *(uint8_t*)0x7fff001feec6 = t857;
    *(uint8_t*)0x7fff001feec5 = t858;
    *(uint8_t*)0x7fff001feec4 = t859;
    *(uint8_t*)0x7fff001feec3 = t860;
    *(uint8_t*)0x7fff001feec2 = t861;
    *(uint8_t*)0x7fff001feec1 = t862;
    *(uint64_t*)0x7fff001feec0 = v7369;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t877;
    *(uint8_t*)0x7fff001feece = t878;
    *(uint8_t*)0x7fff001feecd = t879;
    *(uint8_t*)0x7fff001feecc = t880;
    *(uint8_t*)0x7fff001feecb = t881;
    *(uint8_t*)0x7fff001feeca = t882;
    *(uint8_t*)0x7fff001feec9 = t883;
    *(uint64_t*)0x7fff001feec8 = v7280;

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
    *(uint8_t*)0x7fff001feee7 = t884;
    *(uint8_t*)0x7fff001feee6 = t885;
    *(uint8_t*)0x7fff001feee5 = t886;
    *(uint8_t*)0x7fff001feee4 = t887;
    *(uint8_t*)0x7fff001feee3 = t888;
    *(uint8_t*)0x7fff001feee2 = t889;
    *(uint8_t*)0x7fff001feee1 = t890;
    *(uint64_t*)0x7fff001feee0 = v7097;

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
    *(uint8_t*)0x7fff001feeff = t891;
    *(uint8_t*)0x7fff001feefe = t892;
    *(uint8_t*)0x7fff001feefd = t893;
    *(uint8_t*)0x7fff001feefc = t894;
    *(uint8_t*)0x7fff001feefb = t895;
    *(uint8_t*)0x7fff001feefa = t896;
    *(uint8_t*)0x7fff001feef9 = t897;
    *(uint64_t*)0x7fff001feef8 = v7101;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t836;
    *(uint8_t*)0x7fff001fee36 = t837;
    *(uint8_t*)0x7fff001fee35 = t838;
    *(uint8_t*)0x7fff001fee34 = t839;
    *(uint8_t*)0x7fff001fee33 = t840;
    *(uint8_t*)0x7fff001fee32 = t841;
    *(uint8_t*)0x7fff001fee31 = t842;
    *(uint64_t*)0x7fff001fee30 = v7588;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7736;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t836;
    *(uint8_t*)0x7fff001fef0e = t837;
    *(uint8_t*)0x7fff001fef0d = t838;
    *(uint8_t*)0x7fff001fef0c = t839;
    *(uint8_t*)0x7fff001fef0b = t840;
    *(uint8_t*)0x7fff001fef0a = t841;
    *(uint8_t*)0x7fff001fef09 = t842;
    *(uint64_t*)0x7fff001fef08 = v7329;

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
    *(uint8_t*)0x7fff001fef37 = t898;
    *(uint8_t*)0x7fff001fef36 = t899;
    *(uint8_t*)0x7fff001fef35 = t900;
    *(uint8_t*)0x7fff001fef34 = t901;
    *(uint8_t*)0x7fff001fef33 = t902;
    *(uint8_t*)0x7fff001fef32 = t903;
    *(uint8_t*)0x7fff001fef31 = t904;
    *(uint64_t*)0x7fff001fef30 = v7585;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t905;
    *(uint8_t*)0x7fff001fef3e = t906;
    *(uint8_t*)0x7fff001fef3d = t907;
    *(uint8_t*)0x7fff001fef3c = t908;
    *(uint8_t*)0x7fff001fef3b = t909;
    *(uint8_t*)0x7fff001fef3a = t910;
    *(uint8_t*)0x7fff001fef39 = t911;
    *(uint64_t*)0x7fff001fef38 = v7111;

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
    *(uint8_t*)0x7fff001fef67 = t912;
    *(uint8_t*)0x7fff001fef66 = t913;
    *(uint8_t*)0x7fff001fef65 = t914;
    *(uint8_t*)0x7fff001fef64 = t915;
    *(uint8_t*)0x7fff001fef63 = t916;
    *(uint8_t*)0x7fff001fef62 = t917;
    *(uint8_t*)0x7fff001fef61 = t918;
    *(uint64_t*)0x7fff001fef60 = v7392;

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
    *(uint8_t*)0x7fff001fef7f = t919;
    *(uint8_t*)0x7fff001fef7e = t920;
    *(uint8_t*)0x7fff001fef7d = t921;
    *(uint8_t*)0x7fff001fef7c = t922;
    *(uint8_t*)0x7fff001fef7b = t923;
    *(uint8_t*)0x7fff001fef7a = t924;
    *(uint8_t*)0x7fff001fef79 = t925;
    *(uint64_t*)0x7fff001fef78 = v7121;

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
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v7749;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t926;
    *(uint8_t*)0x7fff001fefbe = t927;
    *(uint8_t*)0x7fff001fefbd = t928;
    *(uint8_t*)0x7fff001fefbc = t929;
    *(uint8_t*)0x7fff001fefbb = t930;
    *(uint8_t*)0x7fff001fefba = t931;
    *(uint8_t*)0x7fff001fefb9 = t932;
    *(uint64_t*)0x7fff001fefb8 = v7131;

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
    *(uint8_t*)0x7fff001fefd7 = t933;
    *(uint8_t*)0x7fff001fefd6 = t934;
    *(uint8_t*)0x7fff001fefd5 = t935;
    *(uint8_t*)0x7fff001fefd4 = t936;
    *(uint8_t*)0x7fff001fefd3 = t937;
    *(uint8_t*)0x7fff001fefd2 = t938;
    *(uint8_t*)0x7fff001fefd1 = t939;
    *(uint64_t*)0x7fff001fefd0 = v7381;

    // 0x1803f973f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8015;

    // 0x1812cae8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8048;

    // 0x1812caea0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8069;

    // 0x1810b483c: push rbp
    *(uint8_t*)0x7fff001fee37 = t926;
    *(uint8_t*)0x7fff001fee36 = t927;
    *(uint8_t*)0x7fff001fee35 = t928;
    *(uint8_t*)0x7fff001fee34 = t929;
    *(uint8_t*)0x7fff001fee33 = t930;
    *(uint8_t*)0x7fff001fee32 = t931;
    *(uint8_t*)0x7fff001fee31 = t932;
    *(uint64_t*)0x7fff001fee30 = v7131;

    // 0x1810b4973: cmp r10, rax
    *(bytes<0>*)<sym> = t940;

    // 0x1810b497a: and r9d, edi
    *(bytes<0>*)<sym> = t941;

    // 0x1810b498b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1bc8a63ace471;

    // 0x1810b498e: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x1810b499f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1bc8a63ace472;

    // 0x1810b49ab: mov byte ptr [rsp + 5], al
    *(uint8_t*)0x7fff001feddd = 0x16;

    // 0x1810b49ba: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8540;

    // 0x1810b49c8: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fee2f = t942;
    *(uint8_t*)0x7fff001fee2e = t943;
    *(uint8_t*)0x7fff001fee2d = t944;
    *(uint8_t*)0x7fff001fee2c = t945;
    *(uint8_t*)0x7fff001fee2b = t946;
    *(uint8_t*)0x7fff001fee2a = t947;
    *(uint8_t*)0x7fff001fee29 = t948;
    *(uint64_t*)0x7fff001fee28 = v8562;

    // 0x1810b49cd: mov qword ptr [rsp + 8], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v8011;

    // 0x1810b4a8d: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee17 = t949;
    *(uint8_t*)0x7fff001fee16 = t950;
    *(uint8_t*)0x7fff001fee15 = t951;
    *(uint8_t*)0x7fff001fee14 = t952;
    *(uint8_t*)0x7fff001fee13 = t953;
    *(uint8_t*)0x7fff001fee12 = t954;
    *(uint8_t*)0x7fff001fee11 = t955;
    *(uint64_t*)0x7fff001fee10 = v8795;

    // 0x1810b4ad6: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fedff = t956;
    *(uint8_t*)0x7fff001fedfe = t957;
    *(uint8_t*)0x7fff001fedfd = t958;
    *(uint8_t*)0x7fff001fedfc = t959;
    *(uint8_t*)0x7fff001fedfb = t960;
    *(uint8_t*)0x7fff001fedfa = t961;
    *(uint8_t*)0x7fff001fedf9 = t962;
    *(uint64_t*)0x7fff001fedf8 = v8889;

    // 0x1810b4b06: movzx ecx, sil
    *(bytes<0>*)<sym> = t963;
    *(bytes<0>*)<sym> = t964;

    // 0x1810b4b0a: and ebx, ecx
    *(bytes<0>*)<sym> = t965;

    // 0x1810b4b0c: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fedef = t966;
    *(uint8_t*)0x7fff001fedee = t967;
    *(uint8_t*)0x7fff001feded = t968;
    *(uint8_t*)0x7fff001fedec = t969;
    *(uint8_t*)0x7fff001fedeb = t970;
    *(uint8_t*)0x7fff001fedea = t971;
    *(uint8_t*)0x7fff001fede9 = t972;
    *(uint64_t*)0x7fff001fede8 = v8956;

    // 0x1810b4b3f: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xc5b00c2739b34195;

    // 0x1810b4b42: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001feddf = 0x1;

    // 0x1810b4b51: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xc5b00c2739b34196;

    // 0x1810b4b57: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001fedf7 = 0x4f;
    *(uint8_t*)0x7fff001fedf6 = 0xc9;
    *(uint8_t*)0x7fff001fedf5 = 0x31;
    *(uint8_t*)0x7fff001fedf4 = 0x31;
    *(uint8_t*)0x7fff001fedf3 = 0x1d;
    *(uint8_t*)0x7fff001fedf2 = 0x42;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v8538;

    // 0x1810b4c2c: mov qword ptr [rsp + 0x28], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9279;

    // 0x1810b4c75: cmp r14, rcx
    *(bytes<0>*)<sym> = t973;

    // 0x1810b4cd4: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fee0f = 0xf4;
    *(uint8_t*)0x7fff001fee0e = 0xe5;
    *(uint8_t*)0x7fff001fee0d = 0x62;
    *(uint8_t*)0x7fff001fee0c = 0x88;
    *(uint8_t*)0x7fff001fee0b = 0x3f;
    *(uint8_t*)0x7fff001fee0a = 0x82;
    *(uint8_t*)0x7fff001fee09 = 0x8d;
    *(uint64_t*)0x7fff001fee08 = v9502;

    // 0x1810b4cdc: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fee1f = t974;
    *(uint8_t*)0x7fff001fee1e = t975;
    *(uint8_t*)0x7fff001fee1d = t976;
    *(uint8_t*)0x7fff001fee1c = t977;
    *(uint8_t*)0x7fff001fee1b = t978;
    *(uint8_t*)0x7fff001fee1a = t979;
    *(uint8_t*)0x7fff001fee19 = t980;
    *(uint64_t*)0x7fff001fee18 = v9515;

    // 0x1810b4d22: movzx r8d, dil
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x1810b4d44: or qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fedef = t983;
    *(uint8_t*)0x7fff001fedee = t984;
    *(uint8_t*)0x7fff001feded = t985;
    *(uint8_t*)0x7fff001fedec = t986;
    *(uint8_t*)0x7fff001fedeb = t987;
    *(uint8_t*)0x7fff001fedea = t988;
    *(uint8_t*)0x7fff001fede9 = t989;
    *(uint64_t*)0x7fff001fede8 = t467;

    // 0x1810b4d5d: and ecx, 0xffffe000
    *(bytes<0>*)<sym> = t990;

    // 0x1810b4d63: mov edi, r15d
    *(bytes<0>*)<sym> = t991;

    // 0x1810b4d66: shr edi, 6
    *(bytes<0>*)<sym> = t992;

    // 0x1810b4d69: and edi, 0x1fff
    *(bytes<0>*)<sym> = t993;

    // 0x1810b4d79: mov ecx, r15d
    *(bytes<0>*)<sym> = t991;

    // 0x1810b4d7c: and ecx, 0x3f
    *(bytes<0>*)<sym> = t994;

    // 0x1810b4db4: mov ecx, eax
    *(bytes<0>*)<sym> = t995;

    // 0x1810b4db6: and ecx, edx
    *(bytes<0>*)<sym> = t996;

    // 0x1810b4db8: cmp rbx, r9
    *(bytes<0>*)<sym> = t997;

    // 0x1810b4dbb: adc eax, edx
    *(bytes<0>*)<sym> = t998;

    // 0x1810b4dc0: cmp rbx, rdi
    *(bytes<0>*)<sym> = t999;

    // 0x1810b4dc3: sbb eax, ecx
    *(bytes<0>*)<sym> = t1000;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    *(bytes<0>*)<sym> = t1001;

    // 0x1810b4e06: add edi, ebx
    *(bytes<0>*)<sym> = t1002;

    // 0x1810b4e0b: adc edx, edi
    *(bytes<0>*)<sym> = t1003;

    // 0x1810b4e27: shl edx, 0x19
    *(bytes<0>*)<sym> = t1004;

    // 0x1810b4e31: or r9d, edx
    *(bytes<0>*)<sym> = t1005;

    // 0x1810b4e44: and eax, 0xdfb21e
    *(bytes<0>*)<sym> = t1006;

    // 0x1810b4e4b: cmp rdi, rbx
    *(bytes<0>*)<sym> = t1007;

    // 0x1810b4e51: or edx, eax
    *(bytes<0>*)<sym> = t1008;

    // 0x1810b4e53: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1009;

    // 0x1810b4e6d: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t1010;
    *(uint8_t*)0x7fff001fee46 = t1011;
    *(uint8_t*)0x7fff001fee45 = t1012;
    *(uint8_t*)0x7fff001fee44 = t1013;
    *(uint8_t*)0x7fff001fee43 = t1014;
    *(uint8_t*)0x7fff001fee42 = t1015;
    *(uint8_t*)0x7fff001fee41 = t1016;
    *(uint64_t*)0x7fff001fee40 = v10071;

    // 0x1810b4e70: mov qword ptr [r10 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t1017;
    *(uint8_t*)0x7fff001feebe = t1018;
    *(uint8_t*)0x7fff001feebd = t1019;
    *(uint8_t*)0x7fff001feebc = t1020;
    *(uint8_t*)0x7fff001feebb = t1021;
    *(uint8_t*)0x7fff001feeba = t1022;
    *(uint8_t*)0x7fff001feeb9 = t1023;
    *(uint64_t*)0x7fff001feeb8 = v9634;

    // 0x1810b4e74: adc r9d, 0
    *(bytes<0>*)<sym> = t1024;

    // 0x1810b4e78: sub r9d, edx
    *(bytes<0>*)<sym> = t1025;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    *(bytes<0>*)<sym> = t1026;

    // 0x1810b4ebf: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1027;
    *(uint8_t*)0x7fff001fefb6 = t1028;
    *(uint8_t*)0x7fff001fefb5 = t1029;
    *(uint8_t*)0x7fff001fefb4 = t1030;
    *(uint8_t*)0x7fff001fefb3 = t1031;
    *(uint8_t*)0x7fff001fefb2 = t1032;
    *(uint8_t*)0x7fff001fefb1 = t1033;
    *(uint64_t*)0x7fff001fefb0 = v10201;

    // 0x1810b4efa: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t1034;
    *(uint8_t*)0x7fff001fefbe = t1035;
    *(uint8_t*)0x7fff001fefbd = t1036;
    *(uint8_t*)0x7fff001fefbc = t1037;
    *(uint8_t*)0x7fff001fefbb = t1038;
    *(uint8_t*)0x7fff001fefba = t1039;
    *(uint8_t*)0x7fff001fefb9 = t1040;
    *(uint64_t*)0x7fff001fefb8 = v10261;

    // 0x1810b4f4d: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1041;
    *(uint8_t*)0x7fff001fefde = t1042;
    *(uint8_t*)0x7fff001fefdd = t1043;
    *(uint8_t*)0x7fff001fefdc = t1044;
    *(uint8_t*)0x7fff001fefdb = t1045;
    *(uint8_t*)0x7fff001fefda = t1046;
    *(uint8_t*)0x7fff001fefd9 = t1047;
    *(uint64_t*)0x7fff001fefd8 = v10344;

    // 0x1810b4f61: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe5;
    *(uint8_t*)0x7fff001fefe6 = 0x48;
    *(uint8_t*)0x7fff001fefe5 = 0xa2;
    *(uint8_t*)0x7fff001fefe4 = 0xf1;
    *(uint8_t*)0x7fff001fefe3 = 0x2d;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v10365;

    // 0x1803ae342: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae347;

    // 0x1803ae34f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae351;

    // 0x37ec8784c7280341: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1048;
    *(uint8_t*)0x37ec8784c7280341 = t1048;

    // 0x37ec8784c7280343: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1049;
    *(uint8_t*)0x37ec8784c7280341 = t1049;

    // 0x37ec8784c7280345: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1050;
    *(uint8_t*)0x37ec8784c7280341 = t1050;

    // 0x37ec8784c7280347: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1051;
    *(uint8_t*)0x37ec8784c7280341 = t1051;

    // 0x37ec8784c7280349: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1052;
    *(uint8_t*)0x37ec8784c7280341 = t1052;

    // 0x37ec8784c728034b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1053;
    *(uint8_t*)0x37ec8784c7280341 = t1053;

    // 0x37ec8784c728034d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1054;
    *(uint8_t*)0x37ec8784c7280341 = t1054;

    // 0x37ec8784c728034f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1055;
    *(uint8_t*)0x37ec8784c7280341 = t1055;

    // 0x37ec8784c7280351: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1056;
    *(uint8_t*)0x37ec8784c7280341 = t1056;

    // 0x37ec8784c7280353: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1057;
    *(uint8_t*)0x37ec8784c7280341 = t1057;

    // 0x37ec8784c7280355: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1058;
    *(uint8_t*)0x37ec8784c7280341 = t1058;

    // 0x37ec8784c7280357: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1059;
    *(uint8_t*)0x37ec8784c7280341 = t1059;

    // 0x37ec8784c7280359: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1060;
    *(uint8_t*)0x37ec8784c7280341 = t1060;

    // 0x37ec8784c728035b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1061;
    *(uint8_t*)0x37ec8784c7280341 = t1061;

    // 0x37ec8784c728035d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1062;
    *(uint8_t*)0x37ec8784c7280341 = t1062;

    // 0x37ec8784c728035f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1063;
    *(uint8_t*)0x37ec8784c7280341 = t1063;

    // 0x37ec8784c7280361: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1064;
    *(uint8_t*)0x37ec8784c7280341 = t1064;

    // 0x37ec8784c7280363: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1065;
    *(uint8_t*)0x37ec8784c7280341 = t1065;

    // 0x37ec8784c7280365: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1066;
    *(uint8_t*)0x37ec8784c7280341 = t1066;

    // 0x37ec8784c7280367: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1067;
    *(uint8_t*)0x37ec8784c7280341 = t1067;

    // 0x37ec8784c7280369: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1068;
    *(uint8_t*)0x37ec8784c7280341 = t1068;

    // 0x37ec8784c728036b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1069;
    *(uint8_t*)0x37ec8784c7280341 = t1069;

    // 0x37ec8784c728036d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1070;
    *(uint8_t*)0x37ec8784c7280341 = t1070;

    // 0x37ec8784c728036f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1071;
    *(uint8_t*)0x37ec8784c7280341 = t1071;

    // 0x37ec8784c7280371: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1072;
    *(uint8_t*)0x37ec8784c7280341 = t1072;

    // 0x37ec8784c7280373: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1073;
    *(uint8_t*)0x37ec8784c7280341 = t1073;

    // 0x37ec8784c7280375: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1074;
    *(uint8_t*)0x37ec8784c7280341 = t1074;

    // 0x37ec8784c7280377: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1075;
    *(uint8_t*)0x37ec8784c7280341 = t1075;

    // 0x37ec8784c7280379: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1076;
    *(uint8_t*)0x37ec8784c7280341 = t1076;

    // 0x37ec8784c728037b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1077;
    *(uint8_t*)0x37ec8784c7280341 = t1077;

    // 0x37ec8784c728037d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1078;
    *(uint8_t*)0x37ec8784c7280341 = t1078;

    // 0x37ec8784c728037f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1079;
    *(uint8_t*)0x37ec8784c7280341 = t1079;

    // 0x37ec8784c7280381: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1080;
    *(uint8_t*)0x37ec8784c7280341 = t1080;

    // 0x37ec8784c7280383: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1081;
    *(uint8_t*)0x37ec8784c7280341 = t1081;

    // 0x37ec8784c7280385: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1082;
    *(uint8_t*)0x37ec8784c7280341 = t1082;

    // 0x37ec8784c7280387: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1083;
    *(uint8_t*)0x37ec8784c7280341 = t1083;

    // 0x37ec8784c7280389: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1084;
    *(uint8_t*)0x37ec8784c7280341 = t1084;

    // 0x37ec8784c728038b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1085;
    *(uint8_t*)0x37ec8784c7280341 = t1085;

    // 0x37ec8784c728038d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1086;
    *(uint8_t*)0x37ec8784c7280341 = t1086;

    // 0x37ec8784c728038f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1087;
    *(uint8_t*)0x37ec8784c7280341 = t1087;

    // 0x37ec8784c7280391: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t1088;
    *(uint8_t*)0x37ec8784c7280341 = t1088;
```
