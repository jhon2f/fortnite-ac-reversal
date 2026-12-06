# Devirtualized pseudocode — chain driver_140495b55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495b55` |
| seed | `0x7689d23af872d075` |
| insns_emulated | `1371` |
| expected_insns | `1184` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1244 |
| raw mem_writes | 1522 |
| stmts after lifting | 2766 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 807 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3816)
    t2 = zext<?>(v3900)
    t3 = zext<?>(v3912)
    t4 = zext<?>(v3922)
    t5 = zext<?>(v3930)
    t6 = zext<?>(v3940)
    t7 = zext<?>(v3948)
    t8 = zext<?>(v3958)
    t9 = zext<?>(v3966)
   t10 = zext<?>(v3969)
   t11 = zext<?>(v3977)
   t12 = zext<?>(v3987)
   t13 = zext<?>(v3995)
   t14 = zext<?>(v3998)
   t15 = zext<?>(v4026)
   t16 = zext<?>(v4044)
   t17 = zext<?>(v4053)
   t18 = zext<?>(v4069)
   t19 = zext<?>(v4072)
   t20 = zext<?>(v4080)
   t21 = zext<?>(v4091)
   t22 = zext<?>(v4101)
   t23 = zext<?>(v4110)
   t24 = zext<?>(v4119)
   t25 = zext<?>(v4130)
   t26 = zext<?>(v4140)
   t27 = zext<?>(v4149)
   t28 = zext<?>(v4158)
   t29 = zext<?>(v4196)
   t30 = zext<?>(v4205)
   t31 = zext<?>(v4210)
   t32 = concat(extract<63:16>(v4211), (extract<15:0>(v4210) + extract<15:0>(v4158)))
   t33 = concat(0x0, ((v4227 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4237)
   t35 = zext<?>(v4246)
   t36 = zext<?>(v4255)
   t37 = zext<?>(v4264)
   t38 = zext<?>(v4275)
   t39 = zext<?>(v4284)
   t40 = zext<?>(v4294)
   t41 = zext<?>(v4297)
   t42 = zext<?>(v4305)
   t43 = zext<?>(v4314)
   t44 = concat(extract<63:16>(v4211), ((extract<15:0>(v4210) + extract<15:0>(v4158)) + extract<15:0>(v4196)))
   t45 = concat(extract<63:16>(v4315), ((extract<15:0>(v4314) + extract<15:0>(v4233)) + zext<?>(v4325)))
   t46 = zext<?>(v4340)
   t47 = zext<?>(v4345)
   t48 = zext<?>(v4354)
   t49 = zext<?>(v4357)
   t50 = zext<?>(v4365)
   t51 = zext<?>(v4375)
   t52 = zext<?>(v4378)
   t53 = concat(extract<63:16>(v4366), (extract<15:0>(v4365) + zext<?>(v4388)))
   t54 = zext<?>(v4402)
   t55 = zext<?>(v4411)
   t56 = zext<?>(v4419)
   t57 = zext<?>(v4427)
   t58 = (v4437 ^ v4435)
   t59 = (v4439 * v4435)
   t60 = (v4450 >> 0x3c)
   t61 = (v4459 >> 0x20)
   t62 = (v4461 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t63 = concat(extract<63:8>(v4475), (extract<7:0>(v4427) & extract<7:0>(v4419)))
   t64 = concat(extract<63:8>(v4475), ((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419)))
   t65 = (v4468 ^ v4446)
   t66 = (v4491 * v4435)
   t67 = (v4504 ^ v4502)
   t68 = (v4506 * v4502)
   t69 = (v4517 >> 0x3c)
   t70 = (v4526 >> 0x20)
   t71 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t72 = (v4535 ^ v4513)
   t73 = (v4542 * v4502)
   t74 = (v4549 ^ v4498)
   t75 = (v4562 ^ v4560)
   t76 = (v4564 * v4560)
   t77 = (v4575 >> 0x3c)
   t78 = (v4584 >> 0x20)
   t79 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t80 = (v4600 ^ v4553)
   t81 = (v4593 ^ v4571)
   t82 = (v4609 * v4560)
   t83 = (v4616 ^ v4498)
   t84 = (v4358 ^ v4627)
   t85 = (v4629 * v4627)
   t86 = (v4640 >> 0x3c)
   t87 = (v4649 >> 0x20)
   t88 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t89 = (v4665 ^ v4620)
   t90 = (v4667 | v4602)
   t91 = (v4658 ^ v4636)
   t92 = (v4681 * v4627)
   t93 = (v4688 ^ v4498)
   t94 = (v4699 ^ v4692)
   t95 = (v4701 | v4674)
   t96 = concat(extract<63:8>(v4475), ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419))))
   t97 = concat(extract<63:8>(v4708), ((v4713 == 0) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v4708), (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419)))))
   t99 = concat(extract<63:8>(v4428), (extract<7:0>(v4427) & (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419))))))
  t100 = concat(extract<63:8>(v4428), ((extract<7:0>(v4427) & (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419))))) ^ (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419))))))
  t101 = zext<?>(v4741)
  t102 = zext<?>(v4744)
  t103 = zext<?>(v4768)
  t104 = zext<?>(v4785)
  t105 = zext<?>(v4794)
  t106 = (v4889 - v4891)
  t107 = (v4873 + v4893)
  t108 = (v4912 - v4885)
  t109 = (v4951 - v4938)
  t110 = (v4967 + v4959)
  t111 = (v4977 + v4938)
  t112 = (v4985 + v4993)
  t113 = (v5196 + v3071)
  t114 = (v5289 ^ v5285)
  t115 = (v5291 * v5285)
  t116 = (v5302 >> 0x3c)
  t117 = (v5311 >> 0x20)
  t118 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
  t119 = (v5329 ^ v5327)
  t120 = (v5333 * v5327)
  t121 = (v5344 >> 0x3c)
  t122 = (v5353 >> 0x20)
  t123 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t124 = (v5320 ^ v5298)
  t125 = (v5369 * v5285)
  t126 = (v5362 ^ v5340)
  t127 = (v5380 * v5327)
  t128 = (v5376 ^ v5387)
  t129 = (v5398 + v5391)
  t130 = (v5410 ^ v5408)
  t131 = (v5412 * v5408)
  t132 = (v5423 >> 0x3c)
  t133 = (v5432 >> 0x20)
  t134 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t135 = (v5441 ^ v5419)
  t136 = (v5448 * v5408)
  t137 = (v5455 ^ v5387)
  t138 = (v5466 ^ v5459)
  t139 = (v5477 ^ v5475)
  t140 = (v5479 * v5475)
  t141 = (v5490 >> 0x3c)
  t142 = (v5499 >> 0x20)
  t143 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t144 = (v5508 ^ v5486)
  t145 = (v5515 * v5475)
  t146 = (v5522 ^ v5387)
  t147 = (v5533 ^ v5526)
  t148 = (v5535 | v5468)
  t149 = concat(0x0, ((v5554 == 1) ? 0x1 : 0x0))
  t150 = (v5560 ^ v5558)
  t151 = (v5562 * v5558)
  t152 = (v5573 >> 0x3c)
  t153 = (v5582 >> 0x20)
  t154 = (v5584 >> (zext<64>(extract<7:0>(v5575)) & 0x3f))
  t155 = (v5591 ^ v5569)
  t156 = (v5598 * v5558)
  t157 = (v5605 ^ v5387)
  t158 = concat(0x0, ((v5631 == 1) ? 0x1 : 0x0))
  t159 = (v5639 ^ v5635)
  t160 = (v5641 * v5635)
  t161 = (v5652 >> 0x3c)
  t162 = (v5661 >> 0x20)
  t163 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t164 = zext<?>(v5677)
  t165 = (v5678 * v5400)
  t166 = (v5670 ^ v5648)
  t167 = (v5689 * v5635)
  t168 = (v5702 ^ v5700)
  t169 = (v5704 * v5700)
  t170 = (v5715 >> 0x3c)
  t171 = (v5724 >> 0x20)
  t172 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
  t173 = (v5733 ^ v5711)
  t174 = (v5740 * v5700)
  t175 = (v5747 ^ v5696)
  t176 = (v5760 ^ v5758)
  t177 = (v5762 * v5758)
  t178 = (v5773 >> 0x3c)
  t179 = (v5782 >> 0x20)
  t180 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t181 = (v5798 ^ v5751)
  t182 = (v5791 ^ v5769)
  t183 = (v5820 * v5758)
  t184 = (v5827 ^ v5696)
  t185 = (v5838 ^ v5831)
  t186 = (v5880 - v5685)
  t187 = (v5893 + 0x108624)
  t188 = (v5913 | v5840)
  t189 = concat(extract<63:8>(v5807), ((v5920 == 1) ? 0x1 : 0x0))
  t190 = (v5926 ^ v5924)
  t191 = (v5928 * v5924)
  t192 = (v5939 >> 0x3c)
  t193 = (v5948 >> 0x20)
  t194 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t195 = (v5957 ^ v5935)
  t196 = (v5964 * v5924)
  t197 = concat(0x0, (0x1 & ((v5920 == 1) ? 0x1 : 0x0)))
  t198 = (v5971 ^ v5696)
  t199 = (v5991 ^ v5984)
  t200 = concat(0x0, ((v5998 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6016)
  t202 = zext<?>(v6019)
  t203 = (v6042 ^ v6040)
  t204 = (v6044 * v6040)
  t205 = (v6055 >> 0x3c)
  t206 = (v6064 >> 0x20)
  t207 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
  t208 = (v6073 ^ v6051)
  t209 = (v6080 * v6040)
  t210 = (v6087 ^ v5696)
  t211 = (v5909 + v5685)
  t212 = (v6091 - v6098)
  t213 = (v6114 + v6106)
  t214 = (v6116 * v6027)
  t215 = (v6132 ^ v6128)
  t216 = (v6134 * v6128)
  t217 = (v6145 >> 0x3c)
  t218 = (v6154 >> 0x20)
  t219 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
  t220 = (v6124 + v6098)
  t221 = (v6163 ^ v6141)
  t222 = (v6178 * v6128)
  t223 = (v6191 ^ v6189)
  t224 = (v6193 * v6189)
  t225 = (v6204 >> 0x3c)
  t226 = (v6213 >> 0x20)
  t227 = (v6215 >> (zext<64>(extract<7:0>(v6206)) & 0x3f))
  t228 = (v6222 ^ v6200)
  t229 = (v6229 * v6189)
  t230 = (v6185 ^ v6236)
  t231 = (v6247 ^ v6240)
  t232 = (v6258 ^ v6256)
  t233 = (v6260 * v6256)
  t234 = (v6271 >> 0x3c)
  t235 = (v6280 >> 0x20)
  t236 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
  t237 = (v6289 ^ v6267)
  t238 = (v6296 * v6256)
  t239 = (v6303 ^ v6236)
  t240 = (v6316 ^ v6314)
  t241 = (v6320 * v6314)
  t242 = (v6331 >> 0x3c)
  t243 = (v6340 >> 0x20)
  t244 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t245 = (v6356 ^ v6307)
  t246 = (v6358 | v6249)
  t247 = (v6349 ^ v6327)
  t248 = (v6372 * v6314)
  t249 = (v6379 ^ v6236)
  t250 = (v6390 ^ v6383)
  t251 = (v6423 - v6170)
  t252 = (v6392 | v6365)
  t253 = concat(0x0, ((v6464 == 1) ? 0x1 : 0x0))
  t254 = (v6470 ^ v6468)
  t255 = (v6472 * v6468)
  t256 = (v6483 >> 0x3c)
  t257 = (v6492 >> 0x20)
  t258 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t259 = zext<?>(v6508)
  t260 = (v6501 ^ v6479)
  t261 = (v6529 * v6468)
  t262 = (v6536 ^ v6236)
  t263 = (v6540 - v6170)
  t264 = (v6547 - v6450)
  t265 = (v6607 + v6555)
  t266 = (v6609 * v6516)
  t267 = (v6563 + v6762)
  t268 = (v6170 + v6788)
  t269 = (v6803 - v6801)
  t270 = (v7016 - v6170)
  t271 = (v7018 - v6563)
  t272 = (v7026 - v6762)
  t273 = (v7034 - v6826)
  t274 = (v7050 + v7042)
  t275 = (v6801 + v7064)
  t276 = (v7089 ^ v7085)
  t277 = (v7091 * v7085)
  t278 = (v7102 >> 0x3c)
  t279 = (v7111 >> 0x20)
  t280 = (v7113 >> (zext<64>(extract<7:0>(v7104)) & 0x3f))
  t281 = (v7127 - v7077)
  t282 = (v7120 ^ v7098)
  t283 = (v7137 * v7085)
  t284 = (v7150 ^ v7148)
  t285 = (v7152 * v7148)
  t286 = (v7163 >> 0x3c)
  t287 = (v7172 >> 0x20)
  t288 = (v7174 >> (zext<64>(extract<7:0>(v7165)) & 0x3f))
  t289 = (v7181 ^ v7159)
  t290 = (v7188 * v7148)
  t291 = (v7195 ^ v7144)
  t292 = (v7206 ^ v7199)
  t293 = (v7217 ^ v7215)
  t294 = (v7219 * v7215)
  t295 = (v7230 >> 0x3c)
  t296 = (v7239 >> 0x20)
  t297 = (v7241 >> (zext<64>(extract<7:0>(v7232)) & 0x3f))
  t298 = (v7248 ^ v7226)
  t299 = (v7255 * v7215)
  t300 = (v7262 ^ v7144)
  t301 = (v7275 ^ v7273)
  t302 = (v7277 * v7273)
  t303 = (v7288 >> 0x3c)
  t304 = (v7297 >> 0x20)
  t305 = (v7299 >> (zext<64>(extract<7:0>(v7290)) & 0x3f))
  t306 = (v7313 ^ v7266)
  t307 = (v7315 | v7208)
  t308 = (v7306 ^ v7284)
  t309 = (v7329 * v7273)
  t310 = (v7336 ^ v7144)
  t311 = (v7347 ^ v7340)
  t312 = (v7349 | v7322)
  t313 = concat(0x0, ((v7391 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v7397)
  t315 = (v7087 ^ v7407)
  t316 = (v7409 * v7407)
  t317 = (v7420 >> 0x3c)
  t318 = (v7429 >> 0x20)
  t319 = (v7431 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
  t320 = (v7438 ^ v7416)
  t321 = (v7445 * v7407)
  t322 = (v7452 ^ v7144)
  t323 = (v7456 - v6170)
  t324 = (v7463 - v6563)
  t325 = (v7471 - v6762)
  t326 = (v7479 - v6826)
  t327 = (v7495 - v7382)
  t328 = (v7511 + v7503)
  t329 = (v6170 + v2805)
  t330 = (v7521 + v6788)
  t331 = (v7529 + v7064)
  t332 = (v7537 + v7382)
  t333 = (v7553 + v7545)
  t334 = (v7513 * v7405)
  t335 = (v7555 + v7563)
  t336 = (v7588 | v6433)
  t337 = (v7597 | v5840)
  t338 = (v7599 | v5800)
  t339 = zext<?>(v7651)
  t340 = concat(extract<63:8>(v7405), ((v7645 == 0) ? 0x1 : 0x0))
  t341 = concat(extract<63:8>(v7405), (((v7645 == 0) ? 0x1 : 0x0) & 0x8))
  t342 = (v7718 | v7590)
  t343 = zext<?>(v7728)
  t344 = (v7720 | v7729)
  t345 = (v7729 | v7590)
  t346 = (v7623 + v7756)
  t347 = (v7758 * v7749)
  t348 = (v7612 + v7760)
  t349 = (v7766 - v7773)
  t350 = (v7789 + v7781)
  t351 = (v7799 | v7369)
  t352 = (v7623 + v7808)
  t353 = (v7810 - v7760)
  t354 = (v7818 - v7826)
  t355 = (v7826 + v7773)
  t356 = (v7846 + v7838)
  t357 = (v7830 * v7801)
  t358 = (v7848 + v7856)
  t359 = (v7916 - v7951)
  t360 = (v7953 + v7909)
  t361 = (v7969 + v7961)
  t362 = (v7971 * v7860)
  t363 = (v7979 + v7951)
  t364 = (v8002 - v7808)
  t365 = (v8014 | v7937)
  t366 = (v8016 * v8004)
  t367 = (v8027 - v7808)
  t368 = (v8029 - v8023)
  t369 = (v8037 * v7590)
  t370 = (v8045 + v8023)
  t371 = (v8086 + v3265)
  t372 = (v8127 - v8109)
  t373 = (v8137 + v8129)
  t374 = (v8156 - v5685)
  t375 = (v8172 + v8164)
  t376 = (v8192 * v8012)
  t377 = (v8186 - v8200)
  t378 = (v8223 + v8215)
  t379 = (v8225 * v7590)
  t380 = (v7808 + v8049)
  t381 = (v8247 * v7749)
  t382 = (v8078 - v8255)
  t383 = (v8278 + v8270)
  t384 = (v7749 * v8088)
  t385 = (v8298 - v8294)
  t386 = (v8215 - v8233)
  t387 = (v8361 + v8353)
  t388 = (v8288 | v8375)
  t389 = -(v8049)
  t390 = (v8384 * v8377)
  t391 = (v8392 + v8237)
  t392 = (v8421 - v8428)
  t393 = (v8438 + v8430)
  t394 = (v8440 * v8375)
  t395 = (v8448 + v8428)
  t396 = (v8270 + v3406)
  t397 = (v8479 + v8255)
  t398 = (v8471 - v8290)
  t399 = (v8487 + v8290)
  t400 = (v8511 + v8503)
  t401 = (v8495 * v8375)
  t402 = (v8513 + v8521)
  t403 = (v8544 - v8294)
  t404 = (v8294 + v3433)
  t405 = (v8546 - v8562)
  t406 = (v8554 + v8562)
  t407 = (v8564 * v8375)
  t408 = (v8572 + v8580)
  t409 = (v8612 - v8605)
  t410 = (v8622 + v8614)
  t411 = (v8632 * v8624)
  t412 = (v8640 - v8634)
  t413 = (v8658 + v8656)
  t414 = (v8634 + v8605)
  t415 = (v8676 + v8668)
  t416 = (v8660 * v8375)
  t417 = (v8678 + v8686)
  t418 = (v8711 + v8323)
  t419 = (v8740 + v8738)
  t420 = (v8742 + v8338)
  t421 = (v8758 + v8760)
  t422 = (v8762 + 0x73b2b)
  t423 = (v8353 - v8371)
  t424 = (v8830 + v8838)
  t425 = (v8840 * v8375)
  t426 = (v7943 + v8200)
  t427 = (v8852 + v8233)
  t428 = (v8860 + v8371)
  t429 = (v8868 + v8848)
  t430 = (v8884 + v8876)
  t431 = (v8886 + v7569)
  t432 = (v9196 * v9129)
  t433 = extract<63:56>(v2048)
  t434 = extract<55:48>(v2048)
  t435 = extract<47:40>(v2048)
  t436 = extract<39:32>(v2048)
  t437 = extract<31:24>(v2048)
  t438 = extract<23:16>(v2048)
  t439 = extract<15:8>(v2048)
  t440 = extract<63:56>(v2050)
  t441 = extract<55:48>(v2050)
  t442 = extract<47:40>(v2050)
  t443 = extract<39:32>(v2050)
  t444 = extract<31:24>(v2050)
  t445 = extract<23:16>(v2050)
  t446 = extract<15:8>(v2050)
  t447 = extract<63:56>(v2054)
  t448 = extract<55:48>(v2054)
  t449 = extract<47:40>(v2054)
  t450 = extract<39:32>(v2054)
  t451 = extract<31:24>(v2054)
  t452 = extract<23:16>(v2054)
  t453 = extract<15:8>(v2054)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2056)
  t462 = extract<55:48>(v2056)
  t463 = extract<47:40>(v2056)
  t464 = extract<39:32>(v2056)
  t465 = extract<31:24>(v2056)
  t466 = extract<23:16>(v2056)
  t467 = extract<15:8>(v2056)
  t468 = extract<63:56>(v2051)
  t469 = extract<55:48>(v2051)
  t470 = extract<47:40>(v2051)
  t471 = extract<39:32>(v2051)
  t472 = extract<31:24>(v2051)
  t473 = extract<23:16>(v2051)
  t474 = extract<15:8>(v2051)
  t475 = extract<63:56>(v2053)
  t476 = extract<55:48>(v2053)
  t477 = extract<47:40>(v2053)
  t478 = extract<39:32>(v2053)
  t479 = extract<31:24>(v2053)
  t480 = extract<23:16>(v2053)
  t481 = extract<15:8>(v2053)
  t482 = extract<63:56>(v2055)
  t483 = extract<55:48>(v2055)
  t484 = extract<47:40>(v2055)
  t485 = extract<39:32>(v2055)
  t486 = extract<31:24>(v2055)
  t487 = extract<23:16>(v2055)
  t488 = extract<15:8>(v2055)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v2403)
  t497 = extract<55:48>(v2403)
  t498 = extract<47:40>(v2403)
  t499 = extract<39:32>(v2403)
  t500 = extract<31:24>(v2403)
  t501 = extract<23:16>(v2403)
  t502 = extract<15:8>(v2403)
  t503 = extract<63:56>(v2059)
  t504 = extract<55:48>(v2059)
  t505 = extract<47:40>(v2059)
  t506 = extract<39:32>(v2059)
  t507 = extract<31:24>(v2059)
  t508 = extract<23:16>(v2059)
  t509 = extract<15:8>(v2059)
  t510 = extract<63:56>(v2049)
  t511 = extract<55:48>(v2049)
  t512 = extract<47:40>(v2049)
  t513 = extract<39:32>(v2049)
  t514 = extract<31:24>(v2049)
  t515 = extract<23:16>(v2049)
  t516 = extract<15:8>(v2049)
  t517 = extract<63:56>(v3004)
  t518 = extract<55:48>(v3004)
  t519 = extract<47:40>(v3004)
  t520 = extract<39:32>(v3004)
  t521 = extract<31:24>(v3004)
  t522 = extract<23:16>(v3004)
  t523 = extract<15:8>(v3004)
  t524 = extract<63:56>(v3017)
  t525 = extract<55:48>(v3017)
  t526 = extract<47:40>(v3017)
  t527 = extract<39:32>(v3017)
  t528 = extract<31:24>(v3017)
  t529 = extract<23:16>(v3017)
  t530 = extract<15:8>(v3017)
  t531 = extract<63:56>(v3030)
  t532 = extract<55:48>(v3030)
  t533 = extract<47:40>(v3030)
  t534 = extract<39:32>(v3030)
  t535 = extract<31:24>(v3030)
  t536 = extract<23:16>(v3030)
  t537 = extract<15:8>(v3030)
  t538 = extract<63:56>(v3045)
  t539 = extract<55:48>(v3045)
  t540 = extract<47:40>(v3045)
  t541 = extract<39:32>(v3045)
  t542 = extract<31:24>(v3045)
  t543 = extract<23:16>(v3045)
  t544 = extract<15:8>(v3045)
  t545 = extract<63:56>(v3071)
  t546 = extract<55:48>(v3071)
  t547 = extract<47:40>(v3071)
  t548 = extract<39:32>(v3071)
  t549 = extract<31:24>(v3071)
  t550 = extract<23:16>(v3071)
  t551 = extract<15:8>(v3071)
  t552 = extract<63:56>(v3084)
  t553 = extract<55:48>(v3084)
  t554 = extract<47:40>(v3084)
  t555 = extract<39:32>(v3084)
  t556 = extract<31:24>(v3084)
  t557 = extract<23:16>(v3084)
  t558 = extract<15:8>(v3084)
  t559 = extract<31:0>(v3071)
  t560 = (v3816 & 0xffff)
  t561 = (v3816 & 0xff)
  t562 = (v3816 >> 0x10)
  t563 = (0xff & v3922)
  t564 = (v3816 >> 0xf)
  t565 = (v3940 & 0x1fe00)
  t566 = (v3900 >> 0xf)
  t567 = extract<31:0>((v3949 + (v3931 * 0x2)))
  t568 = (v3958 | v3966)
  t569 = (v3900 >> 0x8)
  t570 = (v3977 << 0x9)
  t571 = extract<31:0>((v3988 + (v3913 * 0x2)))
  t572 = (v3995 & 0xffff)
  t573 = (v3969 << 0x10)
  t574 = (v3998 + 0x9ae9f914)
  t575 = (v4044 + v4026)
  t576 = extract<31:24>(v4053)
  t577 = extract<23:16>(v4053)
  t578 = extract<15:8>(v4053)
  t579 = extract<31:0>((v3931 + v3931))
  t580 = (v3930 << 0x8)
  t581 = (v4072 - v4069)
  t582 = (v3816 & 0xff00)
  t583 = (v4091 - v3977)
  t584 = (v3977 + v3977)
  t585 = (v4091 - v4110)
  t586 = (v3912 << 0x8)
  t587 = (v4130 - v3912)
  t588 = (v3912 + v3912)
  t589 = (v4130 - v4149)
  t590 = (v4140 << 0x8)
  t591 = extract<15:8>(v4119)
  t592 = zext<?>(v4204)
  t593 = (v4119 << 0x8)
  t594 = (v4101 - v3922)
  t595 = (v4101 + v4140)
  t596 = (v4246 + v4080)
  t597 = (v4255 - v3948)
  t598 = (v4196 + v4205)
  t599 = (v4275 + v4264)
  t600 = extract<15:8>(v4140)
  t601 = zext<?>(v4293)
  t602 = (v4237 << 0x8)
  t603 = (v4297 + v4294)
  t604 = (v4305 + v4284)
  t605 = ((extract<15:0>(v4314) + extract<15:0>(v4233)) + zext<?>(v4325))
  t606 = zext<?>(v4339)
  t607 = (v4340 << 0x10)
  t608 = ((extract<15:0>(v4210) + extract<15:0>(v4158)) + extract<15:0>(v4196))
  t609 = zext<?>(v4353)
  t610 = (v4354 | v4345)
  t611 = (v4340 >> 0x1)
  t612 = extract<31:0>((v4358 + v4373))
  t613 = (v4375 & 0x1fffe)
  t614 = (v4378 - 0x17740)
  t615 = (extract<31:0>(v4394) + 0xd)
  t616 = (v4402 >> 0xe)
  t617 = (v4411 & 0x1)
  t618 = (v3816 >> 0x1e)
  t619 = ((extract<7:0>(v4427) & (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419))))) ^ (((v4713 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4419)) ^ extract<7:0>(v4419)))))
  t620 = zext<?>(v4740)
  t621 = (v4741 * v4053)
  t622 = extract<63:56>(v4745)
  t623 = extract<55:48>(v4745)
  t624 = extract<47:40>(v4745)
  t625 = extract<39:32>(v4745)
  t626 = extract<31:24>(v4744)
  t627 = extract<23:16>(v4744)
  t628 = extract<15:8>(v4744)
  t629 = (0x9aee8cf4 - v4744)
  t630 = (0x1afb7cc4 + v4744)
  t631 = extract<31:0>((0x4a1a8a28 + (v4779 + v4786)))
  t632 = extract<31:24>((0x4a1a8a28 + (v4779 + v4786)))
  t633 = extract<23:16>((0x4a1a8a28 + (v4779 + v4786)))
  t634 = extract<15:8>((0x4a1a8a28 + (v4779 + v4786)))
  t635 = extract<7:0>((0x4a1a8a28 + (v4779 + v4786)))
  t636 = extract<63:56>(v4893)
  t637 = extract<55:48>(v4893)
  t638 = extract<47:40>(v4893)
  t639 = extract<39:32>(v4893)
  t640 = extract<31:24>(v4893)
  t641 = extract<23:16>(v4893)
  t642 = extract<15:8>(v4893)
  t643 = extract<63:56>(v5206)
  t644 = extract<55:48>(v5206)
  t645 = extract<47:40>(v5206)
  t646 = extract<39:32>(v5206)
  t647 = extract<31:24>(v5206)
  t648 = extract<23:16>(v5206)
  t649 = extract<15:8>(v5206)
  t650 = (v5609 - v5616)
  t651 = (extract<31:0>(v5633) & extract<31:0>(v5556))
  t652 = extract<63:56>(v5800)
  t653 = extract<55:48>(v5800)
  t654 = extract<47:40>(v5800)
  t655 = extract<39:32>(v5800)
  t656 = extract<31:24>(v5800)
  t657 = extract<23:16>(v5800)
  t658 = extract<15:8>(v5800)
  t659 = extract<63:56>(v5840)
  t660 = extract<55:48>(v5840)
  t661 = extract<47:40>(v5840)
  t662 = extract<39:32>(v5840)
  t663 = extract<31:24>(v5840)
  t664 = extract<23:16>(v5840)
  t665 = extract<15:8>(v5840)
  t666 = extract<63:56>(v5685)
  t667 = extract<55:48>(v5685)
  t668 = extract<47:40>(v5685)
  t669 = extract<39:32>(v5685)
  t670 = extract<31:24>(v5685)
  t671 = extract<23:16>(v5685)
  t672 = extract<15:8>(v5685)
  t673 = extract<63:56>(v5993)
  t674 = extract<55:48>(v5993)
  t675 = extract<47:40>(v5993)
  t676 = extract<39:32>(v5993)
  t677 = extract<31:24>(v5993)
  t678 = extract<23:16>(v5993)
  t679 = extract<15:8>(v5993)
  t680 = (0x1 & ((v5920 == 1) ? 0x1 : 0x0))
  t681 = zext<?>(v6015)
  t682 = (extract<31:0>(v6013) & v6016)
  t683 = extract<63:56>(v6020)
  t684 = extract<55:48>(v6020)
  t685 = extract<47:40>(v6020)
  t686 = extract<39:32>(v6020)
  t687 = extract<31:24>(v6019)
  t688 = extract<23:16>(v6019)
  t689 = extract<15:8>(v6019)
  t690 = (0x1 & extract<31:0>(v6466))
  t691 = extract<63:56>(v6509)
  t692 = extract<55:48>(v6509)
  t693 = extract<47:40>(v6509)
  t694 = extract<39:32>(v6509)
  t695 = extract<31:24>(v6508)
  t696 = extract<23:16>(v6508)
  t697 = extract<15:8>(v6508)
  t698 = extract<63:56>(v6563)
  t699 = extract<55:48>(v6563)
  t700 = extract<47:40>(v6563)
  t701 = extract<39:32>(v6563)
  t702 = extract<31:24>(v6563)
  t703 = extract<23:16>(v6563)
  t704 = extract<15:8>(v6563)
  t705 = extract<63:56>(v6788)
  t706 = extract<55:48>(v6788)
  t707 = extract<47:40>(v6788)
  t708 = extract<39:32>(v6788)
  t709 = extract<31:24>(v6788)
  t710 = extract<23:16>(v6788)
  t711 = extract<15:8>(v6788)
  t712 = extract<63:56>(v7064)
  t713 = extract<55:48>(v7064)
  t714 = extract<47:40>(v7064)
  t715 = extract<39:32>(v7064)
  t716 = extract<31:24>(v7064)
  t717 = extract<23:16>(v7064)
  t718 = extract<15:8>(v7064)
  t719 = (extract<31:0>(v7395) & 0x1)
  t720 = extract<63:56>(v7569)
  t721 = extract<55:48>(v7569)
  t722 = extract<47:40>(v7569)
  t723 = extract<39:32>(v7569)
  t724 = extract<31:24>(v7569)
  t725 = extract<23:16>(v7569)
  t726 = extract<15:8>(v7569)
  t727 = extract<31:0>((0x4a1a8a28 + (v7649 + v7647)))
  t728 = extract<63:56>(v7652)
  t729 = extract<55:48>(v7652)
  t730 = extract<47:40>(v7652)
  t731 = extract<39:32>(v7652)
  t732 = extract<31:24>((0x4a1a8a28 + (v7649 + v7647)))
  t733 = extract<23:16>((0x4a1a8a28 + (v7649 + v7647)))
  t734 = extract<15:8>((0x4a1a8a28 + (v7649 + v7647)))
  t735 = extract<63:56>(v7669)
  t736 = extract<55:48>(v7669)
  t737 = extract<47:40>(v7669)
  t738 = extract<39:32>(v7669)
  t739 = extract<31:24>(v7669)
  t740 = extract<23:16>(v7669)
  t741 = extract<15:8>(v7669)
  t742 = (((v7645 == 0) ? 0x1 : 0x0) & 0x8)
  t743 = zext<?>(v7727)
  t744 = extract<63:56>(v7731)
  t745 = extract<55:48>(v7731)
  t746 = extract<47:40>(v7731)
  t747 = extract<39:32>(v7731)
  t748 = extract<31:24>(v7731)
  t749 = extract<23:16>(v7731)
  t750 = extract<15:8>(v7731)
  t751 = extract<63:56>(v7801)
  t752 = extract<55:48>(v7801)
  t753 = extract<47:40>(v7801)
  t754 = extract<39:32>(v7801)
  t755 = extract<31:24>(v7801)
  t756 = extract<23:16>(v7801)
  t757 = extract<15:8>(v7801)
  t758 = extract<63:56>(v7883)
  t759 = extract<55:48>(v7883)
  t760 = extract<47:40>(v7883)
  t761 = extract<39:32>(v7883)
  t762 = extract<31:24>(v7883)
  t763 = extract<23:16>(v7883)
  t764 = extract<15:8>(v7883)
  t765 = extract<63:56>(v7873)
  t766 = extract<55:48>(v7873)
  t767 = extract<47:40>(v7873)
  t768 = extract<39:32>(v7873)
  t769 = extract<31:24>(v7873)
  t770 = extract<23:16>(v7873)
  t771 = extract<15:8>(v7873)
  t772 = extract<63:56>(v7983)
  t773 = extract<55:48>(v7983)
  t774 = extract<47:40>(v7983)
  t775 = extract<39:32>(v7983)
  t776 = extract<31:24>(v7983)
  t777 = extract<23:16>(v7983)
  t778 = extract<15:8>(v7983)
  t779 = extract<63:56>(v8088)
  t780 = extract<55:48>(v8088)
  t781 = extract<47:40>(v8088)
  t782 = extract<39:32>(v8088)
  t783 = extract<31:24>(v8088)
  t784 = extract<23:16>(v8088)
  t785 = extract<15:8>(v8088)
  t786 = extract<63:56>(v8200)
  t787 = extract<55:48>(v8200)
  t788 = extract<47:40>(v8200)
  t789 = extract<39:32>(v8200)
  t790 = extract<31:24>(v8200)
  t791 = extract<23:16>(v8200)
  t792 = extract<15:8>(v8200)
  t793 = extract<63:56>(v8255)
  t794 = extract<55:48>(v8255)
  t795 = extract<47:40>(v8255)
  t796 = extract<39:32>(v8255)
  t797 = extract<31:24>(v8255)
  t798 = extract<23:16>(v8255)
  t799 = extract<15:8>(v8255)
  t800 = extract<63:56>(v8308)
  t801 = extract<55:48>(v8308)
  t802 = extract<47:40>(v8308)
  t803 = extract<39:32>(v8308)
  t804 = extract<31:24>(v8308)
  t805 = extract<23:16>(v8308)
  t806 = extract<15:8>(v8308)
  t807 = extract<63:56>(v8323)
  t808 = extract<55:48>(v8323)
  t809 = extract<47:40>(v8323)
  t810 = extract<39:32>(v8323)
  t811 = extract<31:24>(v8323)
  t812 = extract<23:16>(v8323)
  t813 = extract<15:8>(v8323)
  t814 = extract<63:56>(v8338)
  t815 = extract<55:48>(v8338)
  t816 = extract<47:40>(v8338)
  t817 = extract<39:32>(v8338)
  t818 = extract<31:24>(v8338)
  t819 = extract<23:16>(v8338)
  t820 = extract<15:8>(v8338)
  t821 = extract<63:56>(v8396)
  t822 = extract<55:48>(v8396)
  t823 = extract<47:40>(v8396)
  t824 = extract<39:32>(v8396)
  t825 = extract<31:24>(v8396)
  t826 = extract<23:16>(v8396)
  t827 = extract<15:8>(v8396)
  t828 = extract<63:56>(v8452)
  t829 = extract<55:48>(v8452)
  t830 = extract<47:40>(v8452)
  t831 = extract<39:32>(v8452)
  t832 = extract<31:24>(v8452)
  t833 = extract<23:16>(v8452)
  t834 = extract<15:8>(v8452)
  t835 = extract<63:56>(v8525)
  t836 = extract<55:48>(v8525)
  t837 = extract<47:40>(v8525)
  t838 = extract<39:32>(v8525)
  t839 = extract<31:24>(v8525)
  t840 = extract<23:16>(v8525)
  t841 = extract<15:8>(v8525)
  t842 = extract<63:56>(v8584)
  t843 = extract<55:48>(v8584)
  t844 = extract<47:40>(v8584)
  t845 = extract<39:32>(v8584)
  t846 = extract<31:24>(v8584)
  t847 = extract<23:16>(v8584)
  t848 = extract<15:8>(v8584)
  t849 = extract<63:56>(v8690)
  t850 = extract<55:48>(v8690)
  t851 = extract<47:40>(v8690)
  t852 = extract<39:32>(v8690)
  t853 = extract<31:24>(v8690)
  t854 = extract<23:16>(v8690)
  t855 = extract<15:8>(v8690)
  t856 = extract<63:56>(v8719)
  t857 = extract<55:48>(v8719)
  t858 = extract<47:40>(v8719)
  t859 = extract<39:32>(v8719)
  t860 = extract<31:24>(v8719)
  t861 = extract<23:16>(v8719)
  t862 = extract<15:8>(v8719)
  t863 = extract<63:56>(v8770)
  t864 = extract<55:48>(v8770)
  t865 = extract<47:40>(v8770)
  t866 = extract<39:32>(v8770)
  t867 = extract<31:24>(v8770)
  t868 = extract<23:16>(v8770)
  t869 = extract<15:8>(v8770)
  t870 = extract<63:56>(v8966)
  t871 = extract<55:48>(v8966)
  t872 = extract<47:40>(v8966)
  t873 = extract<39:32>(v8966)
  t874 = extract<31:24>(v8966)
  t875 = extract<23:16>(v8966)
  t876 = extract<15:8>(v8966)
  t877 = extract<63:56>(v8942)
  t878 = extract<55:48>(v8942)
  t879 = extract<47:40>(v8942)
  t880 = extract<39:32>(v8942)
  t881 = extract<31:24>(v8942)
  t882 = extract<23:16>(v8942)
  t883 = extract<15:8>(v8942)
  t884 = extract<63:56>(v8964)
  t885 = extract<55:48>(v8964)
  t886 = extract<47:40>(v8964)
  t887 = extract<39:32>(v8964)
  t888 = extract<31:24>(v8964)
  t889 = extract<23:16>(v8964)
  t890 = extract<15:8>(v8964)
  t891 = extract<63:56>(v8950)
  t892 = extract<55:48>(v8950)
  t893 = extract<47:40>(v8950)
  t894 = extract<39:32>(v8950)
  t895 = extract<31:24>(v8950)
  t896 = extract<23:16>(v8950)
  t897 = extract<15:8>(v8950)
  t898 = extract<63:56>(v8982)
  t899 = extract<55:48>(v8982)
  t900 = extract<47:40>(v8982)
  t901 = extract<39:32>(v8982)
  t902 = extract<31:24>(v8982)
  t903 = extract<23:16>(v8982)
  t904 = extract<15:8>(v8982)
  t905 = extract<63:56>(v8972)
  t906 = extract<55:48>(v8972)
  t907 = extract<47:40>(v8972)
  t908 = extract<39:32>(v8972)
  t909 = extract<31:24>(v8972)
  t910 = extract<23:16>(v8972)
  t911 = extract<15:8>(v8972)
  t912 = extract<63:56>(v8980)
  t913 = extract<55:48>(v8980)
  t914 = extract<47:40>(v8980)
  t915 = extract<39:32>(v8980)
  t916 = extract<31:24>(v8980)
  t917 = extract<23:16>(v8980)
  t918 = extract<15:8>(v8980)
  t919 = extract<63:56>(v8986)
  t920 = extract<55:48>(v8986)
  t921 = extract<47:40>(v8986)
  t922 = extract<39:32>(v8986)
  t923 = extract<31:24>(v8986)
  t924 = extract<23:16>(v8986)
  t925 = extract<15:8>(v8986)
  t926 = extract<63:56>(v9203)
  t927 = extract<55:48>(v9203)
  t928 = extract<47:40>(v9203)
  t929 = extract<39:32>(v9203)
  t930 = extract<31:24>(v9203)
  t931 = extract<23:16>(v9203)
  t932 = extract<15:8>(v9203)
  t933 = extract<63:56>(v9114)
  t934 = extract<55:48>(v9114)
  t935 = extract<47:40>(v9114)
  t936 = extract<39:32>(v9114)
  t937 = extract<31:24>(v9114)
  t938 = extract<23:16>(v9114)
  t939 = extract<15:8>(v9114)
  t940 = extract<63:56>(v9112)
  t941 = extract<55:48>(v9112)
  t942 = extract<47:40>(v9112)
  t943 = extract<39:32>(v9112)
  t944 = extract<31:24>(v9112)
  t945 = extract<23:16>(v9112)
  t946 = extract<15:8>(v9112)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c94a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409fb327: mov rbp, rsp
    rbp = v2783;

    // 0x1409fb331: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409fb339: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1409fb341: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1409fb356: mov rcx, rdx
    rcx = v2818;

    // 0x1409fb35c: mov r10, rcx
    r10 = v2833;

    // 0x1409fb36d: mov rsi, r14
    rsi = v2854;

    // 0x1409fb373: mov r9, rdx
    r9 = v2818;

    // 0x1409fb376: mov rcx, rsi
    rcx = v2858;

    // 0x1409fb379: mov r8, rsi
    r8 = v2858;

    // 0x1409fb3d5: imul rdx, rcx
    rdx = v2882;

    // 0x1409fb3d9: mov rdi, rcx
    rdi = v2969;

    // 0x1409fb3e9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1409fb3f5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1409fb401: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409fb40d: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1409fb415: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1409fb424: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409fb430: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1409fb43c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409fb44b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1409fb479: mov rcx, r8
    rcx = v2870;

    // 0x1409fb48c: imul rdx, rdi
    rdx = v3155;

    // 0x1409fb493: mov r12, r9
    r12 = v2866;

    // 0x1409fb4c6: mov rdx, r11
    rdx = v3043;

    // 0x1409fb4fd: imul rdx, rdi
    rdx = v3284;

    // 0x1409fb501: mov r13, rdi
    r13 = v2975;

    // 0x1409fb562: imul r9, rbx
    r9 = v3372;

    // 0x1409fb569: imul rcx, rbx
    rcx = v3246;

    // 0x1409fb578: imul rsi, rbx
    rsi = v3336;

    // 0x1409fb58f: mov r9, rcx
    r9 = v3433;

    // 0x1409fb5aa: mov rcx, r14
    rcx = v2854;

    // 0x1409fb5b0: mov rsi, rcx
    rsi = v3484;

    // 0x1409fb5d0: mov r8, r12
    r8 = v3175;

    // 0x1409fb5e0: imul rdi, r13
    rdi = v3504;

    // 0x1409fb5fa: mov r13, r11
    r13 = v3043;

    // 0x1409fb604: imul rsi, rbx
    rsi = v3572;

    // 0x1409fb60b: mov rsi, r10
    rsi = v2841;

    // 0x1409fb635: imul rax, rbx
    rax = v3661;

    // 0x1409fb6ac: imul rdx, rax
    rdx = v3766;

    // 0x1409fb6b0: mov r9d, dword ptr [rdx + r11]
    r9 = t1;

    // 0x1409fb6b7: imul r11, r8
    r11 = v3819;

    // 0x1409fb6eb: mov edx, r9d
    rdx = t1;

    // 0x1409fb6ee: and edx, ebx
    rdx = t2;

    // 0x1409fb6f6: mov esi, r9d
    rsi = t1;

    // 0x1409fb6f9: and esi, r8d
    rsi = t3;

    // 0x1409fb6fc: mov r13d, r9d
    r13 = t1;

    // 0x1409fb6ff: shr r13d, 0x10
    r13 = t4;

    // 0x1409fb703: and r8d, r13d
    r8 = t5;

    // 0x1409fb706: mov r12d, r9d
    r12 = t1;

    // 0x1409fb709: shr r12d, 0xf
    r12 = t6;

    // 0x1409fb70d: and r12d, 0x1fe00
    r12 = t7;

    // 0x1409fb714: mov eax, edx
    rax = t2;

    // 0x1409fb716: shr edx, 0xf
    rdx = t8;

    // 0x1409fb719: lea edi, [r12 + r8*2]
    rdi = t9;

    // 0x1409fb71d: or edx, edi
    rdx = t10;

    // 0x1409fb71f: shr eax, 8
    rax = t11;

    // 0x1409fb722: mov edi, eax
    rdi = t11;

    // 0x1409fb724: shl edi, 9
    rdi = t12;

    // 0x1409fb727: lea edi, [rdi + rsi*2]
    rdi = t13;

    // 0x1409fb72a: and edi, ebx
    rdi = t14;

    // 0x1409fb739: shl edx, 0x10
    rdx = t15;

    // 0x1409fb745: add edi, r14d
    rdi = t16;

    // 0x1409fb748: add edi, edx
    rdi = t17;

    // 0x1409fb74d: lea edx, [r8 + r8]
    rdx = t18;

    // 0x1409fb751: shl r8d, 8
    r8 = t19;

    // 0x1409fb755: sub r8d, edx
    r8 = t20;

    // 0x1409fb758: mov edx, r9d
    rdx = t1;

    // 0x1409fb75b: and edx, 0xff00
    rdx = t21;

    // 0x1409fb761: mov ebx, edx
    rbx = t21;

    // 0x1409fb763: sub ebx, eax
    rbx = t22;

    // 0x1409fb765: add eax, eax
    rax = t23;

    // 0x1409fb767: sub edx, eax
    rdx = t24;

    // 0x1409fb769: mov eax, esi
    rax = t3;

    // 0x1409fb76b: shl eax, 8
    rax = t25;

    // 0x1409fb76e: mov ecx, eax
    rcx = t25;

    // 0x1409fb770: sub ecx, esi
    rcx = t26;

    // 0x1409fb772: add esi, esi
    rsi = t27;

    // 0x1409fb774: sub eax, esi
    rax = t28;

    // 0x1409fb780: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3877;

    // 0x1409fb784: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4177;

    // 0x1409fb78d: mov edi, ecx
    rdi = t26;

    // 0x1409fb78f: shl edi, 8
    rdi = t29;

    // 0x1409fb792: movzx esi, dh
    rsi = t30;

    // 0x1409fb795: mov r10d, esi
    r10 = t30;

    // 0x1409fb798: shl edx, 8
    rdx = t31;

    // 0x1409fb79d: add dx, ax
    rdx = t32;

    // 0x1409fb7a0: setb sil
    rsi = t33;

    // 0x1409fb7a4: mov eax, ebx
    rax = t22;

    // 0x1409fb7a6: sub eax, r13d
    rax = t34;

    // 0x1409fb7a9: add ebx, ecx
    rbx = t35;

    // 0x1409fb7ab: add ebx, r8d
    rbx = t36;

    // 0x1409fb7ae: sub ebx, r12d
    rbx = t37;

    // 0x1409fb7b1: mov r8d, edi
    r8 = t29;

    // 0x1409fb7b4: add r8d, r10d
    r8 = t38;

    // 0x1409fb7b7: add r8d, ebx
    r8 = t39;

    // 0x1409fb7ba: movzx ecx, ch
    rcx = t40;

    // 0x1409fb7bd: shl eax, 8
    rax = t41;

    // 0x1409fb7c0: add eax, ecx
    rax = t42;

    // 0x1409fb7c2: add eax, r8d
    rax = t43;

    // 0x1409fb7c5: add dx, di
    rdx = t44;

    // 0x1409fb7c8: adc ax, si
    rax = t45;

    // 0x1409fb7cb: movzx eax, ax
    rax = t46;

    // 0x1409fb7ce: mov r13d, eax
    r13 = t46;

    // 0x1409fb7d1: shl eax, 0x10
    rax = t47;

    // 0x1409fb7d4: movzx r12d, dx
    r12 = t48;

    // 0x1409fb7d8: or r12d, eax
    r12 = t49;

    // 0x1409fb7db: shr r13d, 1
    r13 = t50;

    // 0x1409fb7e3: lea ecx, [r12 + rax]
    rcx = t51;

    // 0x1409fb7e7: and ecx, 0x1fffe
    rcx = t52;

    // 0x1409fb7ef: adc r13w, 0
    r13 = t53;

    // 0x1409fb7f4: add r13d, 0xd
    r13 = t54;

    // 0x1409fb7f8: shr r13d, 0xe
    r13 = t55;

    // 0x1409fb7fc: and r13d, 1
    r13 = t56;

    // 0x1409fb800: shr r9d, 0x1e
    r9 = t57;

    // 0x1409fb80e: mov rsi, r12
    rsi = v4358;

    // 0x1409fb811: xor rsi, rdx
    rsi = t58;

    // 0x1409fb814: imul rsi, rdx
    rsi = t59;

    // 0x1409fb818: mov rcx, rsi
    rcx = v4446;

    // 0x1409fb81b: shr rcx, 0x3c
    rcx = t60;

    // 0x1409fb81f: mov rax, rsi
    rax = v4446;

    // 0x1409fb822: shr rax, 0x20
    rax = t61;

    // 0x1409fb826: shr rax, cl
    rax = t62;

    // 0x1409fb829: mov ebx, r9d
    rbx = t57;

    // 0x1409fb82c: and bl, r13b
    rbx = t63;

    // 0x1409fb82f: xor bl, r13b
    rbx = t64;

    // 0x1409fb832: xor rax, rsi
    rax = t65;

    // 0x1409fb835: imul rax, rdx
    rax = t66;

    // 0x1409fb843: mov rdi, r12
    rdi = v4358;

    // 0x1409fb846: xor rdi, rdx
    rdi = t67;

    // 0x1409fb849: imul rdi, rdx
    rdi = t68;

    // 0x1409fb84d: mov rcx, rdi
    rcx = v4513;

    // 0x1409fb850: shr rcx, 0x3c
    rcx = t69;

    // 0x1409fb854: mov rsi, rdi
    rsi = v4513;

    // 0x1409fb857: shr rsi, 0x20
    rsi = t70;

    // 0x1409fb85b: shr rsi, cl
    rsi = t71;

    // 0x1409fb85e: xor rsi, rdi
    rsi = t72;

    // 0x1409fb861: imul rsi, rdx
    rsi = t73;

    // 0x1409fb865: xor rsi, rax
    rsi = t74;

    // 0x1409fb872: mov r8, r12
    r8 = v4358;

    // 0x1409fb875: xor r8, rdi
    r8 = t75;

    // 0x1409fb878: imul r8, rdi
    r8 = t76;

    // 0x1409fb87c: mov rcx, r8
    rcx = v4571;

    // 0x1409fb87f: shr rcx, 0x3c
    rcx = t77;

    // 0x1409fb883: mov rdx, r8
    rdx = v4571;

    // 0x1409fb886: shr rdx, 0x20
    rdx = t78;

    // 0x1409fb88a: shr rdx, cl
    rdx = t79;

    // 0x1409fb897: xor r13, rsi
    r13 = t80;

    // 0x1409fb89a: xor rdx, r8
    rdx = t81;

    // 0x1409fb89d: imul rdx, rdi
    rdx = t82;

    // 0x1409fb8a1: xor rdx, rax
    rdx = t83;

    // 0x1409fb8ae: xor r12, rsi
    r12 = t84;

    // 0x1409fb8b1: imul r12, rsi
    r12 = t85;

    // 0x1409fb8b5: mov rcx, r12
    rcx = v4636;

    // 0x1409fb8b8: shr rcx, 0x3c
    rcx = t86;

    // 0x1409fb8bc: mov rdi, r12
    rdi = v4636;

    // 0x1409fb8bf: shr rdi, 0x20
    rdi = t87;

    // 0x1409fb8c3: shr rdi, cl
    rdi = t88;

    // 0x1409fb8d0: xor rcx, rdx
    rcx = t89;

    // 0x1409fb8d3: or rcx, r13
    rcx = t90;

    // 0x1409fb8d6: xor rdi, r12
    rdi = t91;

    // 0x1409fb8d9: imul rdi, rsi
    rdi = t92;

    // 0x1409fb8dd: xor rdi, rax
    rdi = t93;

    // 0x1409fb8ea: xor rax, rdi
    rax = t94;

    // 0x1409fb8ed: or rax, rcx
    rax = t95;

    // 0x1409fb8f0: not bl
    rbx = t96;

    // 0x1409fb8f2: setne al
    rax = t97;

    // 0x1409fb8f5: and al, bl
    rax = t98;

    // 0x1409fb8f7: and r9b, al
    r9 = t99;

    // 0x1409fb8fa: xor r9b, al
    r9 = t100;

    // 0x1409fb8fd: movzx ecx, r9b
    rcx = t101;

    // 0x1409fb901: imul ecx, dword ptr [rbp - 0x20]
    rcx = t102;

    // 0x1409fb910: sub r14d, ecx
    r14 = t103;

    // 0x1409fb913: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3215;

    // 0x1409fb917: imul r14d, edx
    r14 = t103;

    // 0x1409fb91b: mov rax, qword ptr [rbp - 0x60]
    rax = v4008;

    // 0x1409fb91f: add eax, ecx
    rax = t104;

    // 0x1409fb921: lea eax, [r14 + rax + 0x4a1a8a28]
    rax = t105;

    // 0x1409fb929: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4179;

    // 0x1409fb94f: imul rcx, rdx
    rcx = v4825;

    // 0x1409fb953: mov rdi, rdx
    rdi = v4777;

    // 0x1409fb98c: mov r11, qword ptr [rbp - 0x50]
    r11 = v2870;

    // 0x1409fb994: imul rax, qword ptr [rbp - 0x88]
    rax = v4883;

    // 0x1409fb99c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3071;

    // 0x1409fb9a0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3175;

    // 0x1409fb9a7: sub rsi, r10
    rsi = t106;

    // 0x1409fb9ae: add rcx, rsi
    rcx = t107;

    // 0x1409fb9b1: sub rcx, rax
    rcx = t108;

    // 0x1409fb9b7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3718;

    // 0x1409fb9bb: imul rcx, rbx
    rcx = v4920;

    // 0x1409fb9cf: sub rdx, rcx
    rdx = t109;

    // 0x1409fb9dc: add rsi, rdx
    rsi = t110;

    // 0x1409fb9e2: add rax, rcx
    rax = t111;

    // 0x1409fb9e5: imul rsi, rdi
    rsi = v4969;

    // 0x1409fb9e9: mov r9, rdi
    r9 = v4837;

    // 0x1409fb9ec: add rax, rsi
    rax = t112;

    // 0x1409fba09: mov r8, qword ptr [rbp - 0x58]
    r8 = v3043;

    // 0x1409fba20: imul rsi, rbx
    rsi = v5045;

    // 0x1409fba57: imul rdi, r9
    rdi = v5084;

    // 0x1409fba79: mov rcx, r11
    rcx = v4881;

    // 0x1409fba8c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3799;

    // 0x1409fba90: imul rdx, r8
    rdx = v5164;

    // 0x1409fba9a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3265;

    // 0x1409fbaab: add rsi, qword ptr [rcx + rax]
    rsi = t113;

    // 0x1409fbac0: mov rsi, r11
    rsi = v4881;

    // 0x1409fbad3: imul rax, r8
    rax = v5246;

    // 0x1409fbaeb: mov rax, qword ptr [rbp - 0xa0]
    rax = v3004;

    // 0x1409fbaf2: mov rdi, rax
    rdi = v5287;

    // 0x1409fbaf5: xor rdi, rdx
    rdi = t114;

    // 0x1409fbaf8: imul rdi, rdx
    rdi = t115;

    // 0x1409fbafc: mov rcx, rdi
    rcx = v5298;

    // 0x1409fbaff: shr rcx, 0x3c
    rcx = t116;

    // 0x1409fbb03: mov rsi, rdi
    rsi = v5298;

    // 0x1409fbb06: shr rsi, 0x20
    rsi = t117;

    // 0x1409fbb0a: shr rsi, cl
    rsi = t118;

    // 0x1409fbb17: mov r9, rax
    r9 = v5287;

    // 0x1409fbb1a: mov r10, rax
    r10 = v5287;

    // 0x1409fbb1d: xor r9, r8
    r9 = t119;

    // 0x1409fbb20: imul r9, r8
    r9 = t120;

    // 0x1409fbb24: mov rcx, r9
    rcx = v5340;

    // 0x1409fbb27: shr rcx, 0x3c
    rcx = t121;

    // 0x1409fbb2b: mov rax, r9
    rax = v5340;

    // 0x1409fbb2e: shr rax, 0x20
    rax = t122;

    // 0x1409fbb32: shr rax, cl
    rax = t123;

    // 0x1409fbb35: xor rsi, rdi
    rsi = t124;

    // 0x1409fbb38: imul rsi, rdx
    rsi = t125;

    // 0x1409fbb3c: xor rax, r9
    rax = t126;

    // 0x1409fbb3f: imul rax, r8
    rax = t127;

    // 0x1409fbb43: xor rsi, rax
    rsi = t128;

    // 0x1409fbb50: add rdx, rsi
    rdx = t129;

    // 0x1409fbb5d: mov rdi, r10
    rdi = v5331;

    // 0x1409fbb60: xor rdi, rsi
    rdi = t130;

    // 0x1409fbb63: imul rdi, rsi
    rdi = t131;

    // 0x1409fbb67: mov rcx, rdi
    rcx = v5419;

    // 0x1409fbb6a: shr rcx, 0x3c
    rcx = t132;

    // 0x1409fbb6e: mov r8, rdi
    r8 = v5419;

    // 0x1409fbb71: shr r8, 0x20
    r8 = t133;

    // 0x1409fbb75: shr r8, cl
    r8 = t134;

    // 0x1409fbb78: xor r8, rdi
    r8 = t135;

    // 0x1409fbb7b: imul r8, rsi
    r8 = t136;

    // 0x1409fbb7f: xor r8, rax
    r8 = t137;

    // 0x1409fbb8c: xor rdi, r8
    rdi = t138;

    // 0x1409fbb99: mov r8, r10
    r8 = v5331;

    // 0x1409fbb9c: xor r8, rsi
    r8 = t139;

    // 0x1409fbb9f: imul r8, rsi
    r8 = t140;

    // 0x1409fbba3: mov rcx, r8
    rcx = v5486;

    // 0x1409fbba6: shr rcx, 0x3c
    rcx = t141;

    // 0x1409fbbaa: mov r9, r8
    r9 = v5486;

    // 0x1409fbbad: shr r9, 0x20
    r9 = t142;

    // 0x1409fbbb1: shr r9, cl
    r9 = t143;

    // 0x1409fbbb4: xor r9, r8
    r9 = t144;

    // 0x1409fbbb7: imul r9, rsi
    r9 = t145;

    // 0x1409fbbbb: xor r9, rax
    r9 = t146;

    // 0x1409fbbc8: xor rcx, r9
    rcx = t147;

    // 0x1409fbbcd: or rcx, rdi
    rcx = t148;

    // 0x1409fbbd0: sete sil
    rsi = t149;

    // 0x1409fbbde: mov r8, r10
    r8 = v5331;

    // 0x1409fbbe1: xor r8, rdi
    r8 = t150;

    // 0x1409fbbe4: imul r8, rdi
    r8 = t151;

    // 0x1409fbbe8: mov rcx, r8
    rcx = v5569;

    // 0x1409fbbeb: shr rcx, 0x3c
    rcx = t152;

    // 0x1409fbbef: mov r9, r8
    r9 = v5569;

    // 0x1409fbbf2: shr r9, 0x20
    r9 = t153;

    // 0x1409fbbf6: shr r9, cl
    r9 = t154;

    // 0x1409fbbf9: xor r9, r8
    r9 = t155;

    // 0x1409fbbfc: imul r9, rdi
    r9 = t156;

    // 0x1409fbc00: xor r9, rax
    r9 = t157;

    // 0x1409fbc13: sete r10b
    r10 = t158;

    // 0x1409fbc21: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3045;

    // 0x1409fbc28: mov r8, r9
    r8 = v5637;

    // 0x1409fbc2b: xor r8, rdi
    r8 = t159;

    // 0x1409fbc2e: imul r8, rdi
    r8 = t160;

    // 0x1409fbc32: mov rcx, r8
    rcx = v5648;

    // 0x1409fbc35: shr rcx, 0x3c
    rcx = t161;

    // 0x1409fbc39: mov rax, r8
    rax = v5648;

    // 0x1409fbc3c: shr rax, 0x20
    rax = t162;

    // 0x1409fbc40: shr rax, cl
    rax = t163;

    // 0x1409fbc43: and r10d, esi
    r10 = t164;

    // 0x1409fbc46: imul r10, rdx
    r10 = t165;

    // 0x1409fbc4a: xor rax, r8
    rax = t166;

    // 0x1409fbc4d: imul rax, rdi
    rax = t167;

    // 0x1409fbc5b: mov rdi, r9
    rdi = v5637;

    // 0x1409fbc5e: xor rdi, rsi
    rdi = t168;

    // 0x1409fbc61: imul rdi, rsi
    rdi = t169;

    // 0x1409fbc65: mov rcx, rdi
    rcx = v5711;

    // 0x1409fbc68: shr rcx, 0x3c
    rcx = t170;

    // 0x1409fbc6c: mov rdx, rdi
    rdx = v5711;

    // 0x1409fbc6f: shr rdx, 0x20
    rdx = t171;

    // 0x1409fbc73: shr rdx, cl
    rdx = t172;

    // 0x1409fbc76: xor rdx, rdi
    rdx = t173;

    // 0x1409fbc79: imul rdx, rsi
    rdx = t174;

    // 0x1409fbc7d: xor rdx, rax
    rdx = t175;

    // 0x1409fbc8a: mov rdi, r9
    rdi = v5637;

    // 0x1409fbc8d: xor rdi, rsi
    rdi = t176;

    // 0x1409fbc90: imul rdi, rsi
    rdi = t177;

    // 0x1409fbc94: mov rcx, rdi
    rcx = v5769;

    // 0x1409fbc97: shr rcx, 0x3c
    rcx = t178;

    // 0x1409fbc9b: mov r8, rdi
    r8 = v5769;

    // 0x1409fbc9e: shr r8, 0x20
    r8 = t179;

    // 0x1409fbca2: shr r8, cl
    r8 = t180;

    // 0x1409fbcaf: xor rcx, rdx
    rcx = t181;

    // 0x1409fbcb2: mov rbx, rcx
    rbx = v5800;

    // 0x1409fbcbc: xor r8, rdi
    r8 = t182;

    // 0x1409fbcbf: imul r8, rsi
    r8 = t183;

    // 0x1409fbcc3: xor r8, rax
    r8 = t184;

    // 0x1409fbcd0: xor rsi, r8
    rsi = t185;

    // 0x1409fbcf6: sub rdx, r10
    rdx = t186;

    // 0x1409fbcf9: add rdx, 0x108624
    rdx = t187;

    // 0x1409fbd00: imul rdx, rcx
    rdx = v5901;

    // 0x1409fbd04: mov rcx, rbx
    rcx = v5807;

    // 0x1409fbd07: or rcx, rsi
    rcx = t188;

    // 0x1409fbd0a: sete bl
    rbx = t189;

    // 0x1409fbd17: mov rdi, r9
    rdi = v5637;

    // 0x1409fbd1a: xor rdi, rsi
    rdi = t190;

    // 0x1409fbd1d: imul rdi, rsi
    rdi = t191;

    // 0x1409fbd21: mov rcx, rdi
    rcx = v5935;

    // 0x1409fbd24: shr rcx, 0x3c
    rcx = t192;

    // 0x1409fbd28: mov r8, rdi
    r8 = v5935;

    // 0x1409fbd2b: shr r8, 0x20
    r8 = t193;

    // 0x1409fbd2f: shr r8, cl
    r8 = t194;

    // 0x1409fbd32: xor r8, rdi
    r8 = t195;

    // 0x1409fbd35: imul r8, rsi
    r8 = t196;

    // 0x1409fbd3c: and cl, bl
    rcx = t197;

    // 0x1409fbd3e: xor r8, rax
    r8 = t198;

    // 0x1409fbd4b: xor rsi, r8
    rsi = t199;

    // 0x1409fbd5a: sete sil
    rsi = t200;

    // 0x1409fbd5e: movzx ecx, cl
    rcx = t201;

    // 0x1409fbd61: and esi, ecx
    rsi = t202;

    // 0x1409fbd63: mov r11, rsi
    r11 = v6020;

    // 0x1409fbd77: mov rdi, r9
    rdi = v5637;

    // 0x1409fbd7a: xor rdi, rsi
    rdi = t203;

    // 0x1409fbd7d: imul rdi, rsi
    rdi = t204;

    // 0x1409fbd81: mov rcx, rdi
    rcx = v6051;

    // 0x1409fbd84: shr rcx, 0x3c
    rcx = t205;

    // 0x1409fbd88: mov r8, rdi
    r8 = v6051;

    // 0x1409fbd8b: shr r8, 0x20
    r8 = t206;

    // 0x1409fbd8f: shr r8, cl
    r8 = t207;

    // 0x1409fbd92: xor r8, rdi
    r8 = t208;

    // 0x1409fbd95: imul r8, rsi
    r8 = t209;

    // 0x1409fbd99: xor r8, rax
    r8 = t210;

    // 0x1409fbd9c: add rdx, r10
    rdx = t211;

    // 0x1409fbd9f: sub r8, rdx
    r8 = t212;

    // 0x1409fbdac: add r14, r8
    r14 = t213;

    // 0x1409fbdaf: imul r14, r11
    r14 = t214;

    // 0x1409fbdbd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3030;

    // 0x1409fbdc1: mov r8, rsi
    r8 = v6130;

    // 0x1409fbdc4: xor r8, rax
    r8 = t215;

    // 0x1409fbdc7: imul r8, rax
    r8 = t216;

    // 0x1409fbdcb: mov rcx, r8
    rcx = v6141;

    // 0x1409fbdce: shr rcx, 0x3c
    rcx = t217;

    // 0x1409fbdd2: mov rdi, r8
    rdi = v6141;

    // 0x1409fbdd5: shr rdi, 0x20
    rdi = t218;

    // 0x1409fbdd9: shr rdi, cl
    rdi = t219;

    // 0x1409fbddc: add r14, rdx
    r14 = t220;

    // 0x1409fbddf: xor rdi, r8
    rdi = t221;

    // 0x1409fbde2: imul rdi, rax
    rdi = t222;

    // 0x1409fbdf0: mov r8, rsi
    r8 = v6130;

    // 0x1409fbdf3: xor r8, rdx
    r8 = t223;

    // 0x1409fbdf6: imul r8, rdx
    r8 = t224;

    // 0x1409fbdfa: mov rcx, r8
    rcx = v6200;

    // 0x1409fbdfd: shr rcx, 0x3c
    rcx = t225;

    // 0x1409fbe01: mov rax, r8
    rax = v6200;

    // 0x1409fbe04: shr rax, 0x20
    rax = t226;

    // 0x1409fbe08: shr rax, cl
    rax = t227;

    // 0x1409fbe0b: xor rax, r8
    rax = t228;

    // 0x1409fbe0e: imul rax, rdx
    rax = t229;

    // 0x1409fbe12: xor rdi, rax
    rdi = t230;

    // 0x1409fbe1f: xor rdx, rdi
    rdx = t231;

    // 0x1409fbe2c: mov r9, rsi
    r9 = v6130;

    // 0x1409fbe2f: xor r9, r8
    r9 = t232;

    // 0x1409fbe32: imul r9, r8
    r9 = t233;

    // 0x1409fbe36: mov rcx, r9
    rcx = v6267;

    // 0x1409fbe39: shr rcx, 0x3c
    rcx = t234;

    // 0x1409fbe3d: mov rdi, r9
    rdi = v6267;

    // 0x1409fbe40: shr rdi, 0x20
    rdi = t235;

    // 0x1409fbe44: shr rdi, cl
    rdi = t236;

    // 0x1409fbe47: xor rdi, r9
    rdi = t237;

    // 0x1409fbe4a: imul rdi, r8
    rdi = t238;

    // 0x1409fbe4e: xor rdi, rax
    rdi = t239;

    // 0x1409fbe5b: mov r9, rsi
    r9 = v6130;

    // 0x1409fbe5e: mov r11, rsi
    r11 = v6130;

    // 0x1409fbe61: xor r9, r8
    r9 = t240;

    // 0x1409fbe64: imul r9, r8
    r9 = t241;

    // 0x1409fbe68: mov rcx, r9
    rcx = v6327;

    // 0x1409fbe6b: shr rcx, 0x3c
    rcx = t242;

    // 0x1409fbe6f: mov r10, r9
    r10 = v6327;

    // 0x1409fbe72: shr r10, 0x20
    r10 = t243;

    // 0x1409fbe76: shr r10, cl
    r10 = t244;

    // 0x1409fbe83: xor rcx, rdi
    rcx = t245;

    // 0x1409fbe86: or rcx, rdx
    rcx = t246;

    // 0x1409fbe89: xor r10, r9
    r10 = t247;

    // 0x1409fbe8c: imul r10, r8
    r10 = t248;

    // 0x1409fbe90: xor r10, rax
    r10 = t249;

    // 0x1409fbe9d: xor rdx, r10
    rdx = t250;

    // 0x1409fbea0: mov r10, r15
    r10 = v2820;

    // 0x1409fbead: mov rsi, qword ptr [rbp - 8]
    rsi = v2907;

    // 0x1409fbebe: sub r8, r14
    r8 = t251;

    // 0x1409fbecb: imul r8, rdi
    r8 = v6425;

    // 0x1409fbecf: mov rbx, r8
    rbx = v6446;

    // 0x1409fbed4: or rdx, rcx
    rdx = t252;

    // 0x1409fbed7: sete dil
    rdi = t253;

    // 0x1409fbee5: mov r9, r11
    r9 = v6318;

    // 0x1409fbee8: xor r9, r8
    r9 = t254;

    // 0x1409fbeeb: imul r9, r8
    r9 = t255;

    // 0x1409fbeef: mov rcx, r9
    rcx = v6479;

    // 0x1409fbef2: shr rcx, 0x3c
    rcx = t256;

    // 0x1409fbef6: mov rdx, r9
    rdx = v6479;

    // 0x1409fbef9: shr rdx, 0x20
    rdx = t257;

    // 0x1409fbefd: shr rdx, cl
    rdx = t258;

    // 0x1409fbf00: and esi, edi
    rsi = t259;

    // 0x1409fbf02: mov r11, rsi
    r11 = v6509;

    // 0x1409fbf09: xor rdx, r9
    rdx = t260;

    // 0x1409fbf0c: imul rdx, r8
    rdx = t261;

    // 0x1409fbf10: xor rdx, rax
    rdx = t262;

    // 0x1409fbf13: sub rdx, r14
    rdx = t263;

    // 0x1409fbf16: sub rdx, rbx
    rdx = t264;

    // 0x1409fbf19: mov r15, rbx
    r15 = v6450;

    // 0x1409fbf26: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3058;

    // 0x1409fbf2a: mov r8, rsi
    r8 = v6567;

    // 0x1409fbf2d: xor r8, rdi
    r8 = v6565;

    // 0x1409fbf34: mov rcx, r8
    rcx = v6578;

    // 0x1409fbf3b: mov rax, r8
    rax = v6578;

    // 0x1409fbf4f: add r13, rdx
    r13 = t265;

    // 0x1409fbf63: mov rdi, rsi
    rdi = v6567;

    // 0x1409fbf66: xor rdi, rdx
    rdi = v6628;

    // 0x1409fbf6d: mov rcx, rdi
    rcx = v6639;

    // 0x1409fbf74: mov r8, rdi
    r8 = v6639;

    // 0x1409fbf7b: shr r8, cl
    r8 = v6654;

    // 0x1409fbf9f: mov r8, rsi
    r8 = v6567;

    // 0x1409fbfa2: xor r8, rdi
    r8 = v6695;

    // 0x1409fbfa9: mov rcx, r8
    rcx = v6706;

    // 0x1409fbfb0: mov r9, r8
    r9 = v6706;

    // 0x1409fbfd1: imul r13, r11
    r13 = t266;

    // 0x1409fbfd8: mov r8, qword ptr [rbp - 0x28]
    r8 = v3718;

    // 0x1409fbfe6: lea rdi, [r15 + r13]
    rdi = t267;

    // 0x1409fbff1: lea r9, [r14 + rdi]
    r9 = t268;

    // 0x1409fbfff: sub r12, r9
    r12 = t269;

    // 0x1409fc009: imul r12, rdi
    r12 = v6805;

    // 0x1409fc01d: mov r11, rsi
    r11 = v6567;

    // 0x1409fc020: xor r11, rdi
    r11 = v6839;

    // 0x1409fc027: mov rcx, r11
    rcx = v6850;

    // 0x1409fc02e: mov rbx, r11
    rbx = v6850;

    // 0x1409fc058: mov r8, rdi
    r8 = v6921;

    // 0x1409fc065: mov r11, rsi
    r11 = v6567;

    // 0x1409fc068: xor r11, rdi
    r11 = v6925;

    // 0x1409fc06f: mov rcx, r11
    rcx = v6936;

    // 0x1409fc076: mov rsi, r11
    rsi = v6936;

    // 0x1409fc083: mov rdx, r8
    rdx = v6923;

    // 0x1409fc09d: mov rax, rsi
    rax = v6998;

    // 0x1409fc0a0: sub rax, r14
    rax = t270;

    // 0x1409fc0a3: sub rax, r15
    rax = t271;

    // 0x1409fc0a6: sub rax, r13
    rax = t272;

    // 0x1409fc0a9: sub rax, r12
    rax = t273;

    // 0x1409fc0b6: add r15, rax
    r15 = t274;

    // 0x1409fc0bd: lea rax, [r12 + r15]
    rax = v6826;

    // 0x1409fc0c8: add r9, rax
    r9 = t275;

    // 0x1409fc0d5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3030;

    // 0x1409fc0d9: mov rbx, rdi
    rbx = v7087;

    // 0x1409fc0dc: xor rbx, r11
    rbx = t276;

    // 0x1409fc0df: imul rbx, r11
    rbx = t277;

    // 0x1409fc0e3: mov rcx, rbx
    rcx = v7098;

    // 0x1409fc0e6: shr rcx, 0x3c
    rcx = t278;

    // 0x1409fc0ea: mov rdx, rbx
    rdx = v7098;

    // 0x1409fc0ed: shr rdx, 0x20
    rdx = t279;

    // 0x1409fc0f1: shr rdx, cl
    rdx = t280;

    // 0x1409fc0fe: sub r10, r9
    r10 = t281;

    // 0x1409fc101: xor rdx, rbx
    rdx = t282;

    // 0x1409fc104: imul rdx, r11
    rdx = t283;

    // 0x1409fc112: mov r11, rdi
    r11 = v7087;

    // 0x1409fc115: xor r11, r9
    r11 = t284;

    // 0x1409fc118: imul r11, r9
    r11 = t285;

    // 0x1409fc11c: mov rcx, r11
    rcx = v7159;

    // 0x1409fc11f: shr rcx, 0x3c
    rcx = t286;

    // 0x1409fc123: mov rbx, r11
    rbx = v7159;

    // 0x1409fc126: shr rbx, 0x20
    rbx = t287;

    // 0x1409fc12a: shr rbx, cl
    rbx = t288;

    // 0x1409fc12d: xor rbx, r11
    rbx = t289;

    // 0x1409fc130: imul rbx, r9
    rbx = t290;

    // 0x1409fc134: xor rbx, rdx
    rbx = t291;

    // 0x1409fc141: xor r9, rbx
    r9 = t292;

    // 0x1409fc14e: mov rax, rdi
    rax = v7087;

    // 0x1409fc151: xor rax, rbx
    rax = t293;

    // 0x1409fc154: imul rax, rbx
    rax = t294;

    // 0x1409fc158: mov rcx, rax
    rcx = v7226;

    // 0x1409fc15b: shr rcx, 0x3c
    rcx = t295;

    // 0x1409fc15f: mov r11, rax
    r11 = v7226;

    // 0x1409fc162: shr r11, 0x20
    r11 = t296;

    // 0x1409fc166: shr r11, cl
    r11 = t297;

    // 0x1409fc169: xor r11, rax
    r11 = t298;

    // 0x1409fc16c: imul r11, rbx
    r11 = t299;

    // 0x1409fc170: xor r11, rdx
    r11 = t300;

    // 0x1409fc17d: mov rax, rdi
    rax = v7087;

    // 0x1409fc180: xor rax, r8
    rax = t301;

    // 0x1409fc183: imul rax, r8
    rax = t302;

    // 0x1409fc187: mov rcx, rax
    rcx = v7284;

    // 0x1409fc18a: shr rcx, 0x3c
    rcx = t303;

    // 0x1409fc18e: mov rbx, rax
    rbx = v7284;

    // 0x1409fc191: shr rbx, 0x20
    rbx = t304;

    // 0x1409fc195: shr rbx, cl
    rbx = t305;

    // 0x1409fc1a2: xor rcx, r11
    rcx = t306;

    // 0x1409fc1a5: or rcx, r9
    rcx = t307;

    // 0x1409fc1a8: xor rbx, rax
    rbx = t308;

    // 0x1409fc1ab: imul rbx, r8
    rbx = t309;

    // 0x1409fc1af: xor rbx, rdx
    rbx = t310;

    // 0x1409fc1bc: xor rax, rbx
    rax = t311;

    // 0x1409fc1bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3215;

    // 0x1409fc1c5: mov r11, qword ptr [rbp - 0x98]
    r11 = v2820;

    // 0x1409fc1da: imul r10, r8
    r10 = v7129;

    // 0x1409fc1de: or rax, rcx
    rax = t312;

    // 0x1409fc1e6: sete al
    rax = t313;

    // 0x1409fc1e9: and eax, esi
    rax = t314;

    // 0x1409fc1eb: mov r8, rax
    r8 = v7398;

    // 0x1409fc1f8: xor rdi, rax
    rdi = t315;

    // 0x1409fc1fb: imul rdi, rax
    rdi = t316;

    // 0x1409fc1ff: mov rcx, rdi
    rcx = v7416;

    // 0x1409fc202: shr rcx, 0x3c
    rcx = t317;

    // 0x1409fc206: mov r9, rdi
    r9 = v7416;

    // 0x1409fc209: shr r9, 0x20
    r9 = t318;

    // 0x1409fc20d: shr r9, cl
    r9 = t319;

    // 0x1409fc210: xor r9, rdi
    r9 = t320;

    // 0x1409fc213: imul r9, rax
    r9 = t321;

    // 0x1409fc217: xor r9, rdx
    r9 = t322;

    // 0x1409fc21a: sub r9, r14
    r9 = t323;

    // 0x1409fc21d: sub r9, qword ptr [rbp - 0xd8]
    r9 = t324;

    // 0x1409fc224: sub r9, r13
    r9 = t325;

    // 0x1409fc227: sub r9, r12
    r9 = t326;

    // 0x1409fc22a: sub r9, r15
    r9 = v7487;

    // 0x1409fc22d: sub r9, r10
    r9 = t327;

    // 0x1409fc23a: add rax, r9
    rax = t328;

    // 0x1409fc23d: add r14, qword ptr [rbp - 0x78]
    r14 = t329;

    // 0x1409fc241: add r14, qword ptr [rbp - 0xe8]
    r14 = t330;

    // 0x1409fc248: add r14, qword ptr [rbp - 0xe0]
    r14 = t331;

    // 0x1409fc24f: add r14, r10
    r14 = t332;

    // 0x1409fc25c: add rcx, r14
    rcx = t333;

    // 0x1409fc25f: imul rax, r8
    rax = t334;

    // 0x1409fc263: mov r15, r8
    r15 = v7405;

    // 0x1409fc266: add rcx, rax
    rcx = t335;

    // 0x1409fc26d: mov r14, qword ptr [rbp - 8]
    r14 = v6509;

    // 0x1409fc271: or r14, qword ptr [rbp - 0xf8]
    r14 = t336;

    // 0x1409fc278: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5993;

    // 0x1409fc27f: or rsi, qword ptr [rbp - 0x108]
    rsi = t337;

    // 0x1409fc298: mov r12, r11
    r12 = v7360;

    // 0x1409fc2b0: or rsi, qword ptr [rbp - 0x110]
    rsi = t338;

    // 0x1409fc2b7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4008;

    // 0x1409fc2bb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4745;

    // 0x1409fc2bf: lea ecx, [rsi + rcx + 0x4a1a8a28]
    rcx = t339;

    // 0x1409fc2d4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5266;

    // 0x1409fc2d8: mov rcx, qword ptr [rcx + rsi]
    rcx = v3071;

    // 0x1409fc2e0: setne r8b
    r8 = t340;

    // 0x1409fc2e4: or r8b, bl
    r8 = t340;

    // 0x1409fc2e7: and r8b, al
    r8 = t341;

    // 0x1409fc2ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v6813;

    // 0x1409fc2ee: or r10, qword ptr [rbp - 0x28]
    r10 = v7698;

    // 0x1409fc2f6: mov rax, r10
    rax = v7700;

    // 0x1409fc2f9: or rax, r14
    rax = t342;

    // 0x1409fc2fc: movzx r13d, r8b
    r13 = t343;

    // 0x1409fc300: or rax, r13
    rax = t344;

    // 0x1409fc307: or r13, r14
    r13 = t345;

    // 0x1409fc30a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3004;

    // 0x1409fc311: lea rax, [r9 + r8]
    rax = t346;

    // 0x1409fc315: imul rax, r13
    rax = t347;

    // 0x1409fc326: add rdx, rax
    rdx = t348;

    // 0x1409fc329: sub rcx, rdx
    rcx = t349;

    // 0x1409fc336: add rdi, rcx
    rdi = t350;

    // 0x1409fc339: mov r11, r15
    r11 = v7567;

    // 0x1409fc33c: or r11, qword ptr [rbp - 0xf0]
    r11 = t351;

    // 0x1409fc343: mov r15, qword ptr [rbp - 0x38]
    r15 = v3030;

    // 0x1409fc347: add r9, r15
    r9 = t352;

    // 0x1409fc34a: sub r9, rax
    r9 = t353;

    // 0x1409fc34d: imul rdi, r10
    rdi = v7791;

    // 0x1409fc351: sub r9, rdi
    r9 = t354;

    // 0x1409fc354: add rdi, rdx
    rdi = t355;

    // 0x1409fc361: add rax, rdi
    rax = t356;

    // 0x1409fc364: imul r9, r11
    r9 = t357;

    // 0x1409fc368: mov rdi, r11
    rdi = v7801;

    // 0x1409fc372: add rax, r9
    rax = t358;

    // 0x1409fc375: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x1409fc37c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7569;

    // 0x1409fc394: mov rax, qword ptr [rbp - 0x58]
    rax = v3043;

    // 0x1409fc3a6: mov r9, qword ptr [rbp - 0x48]
    r9 = v5862;

    // 0x1409fc3aa: imul r11, r9
    r11 = v7935;

    // 0x1409fc3b1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3017;

    // 0x1409fc3b8: sub rax, rdx
    rax = t359;

    // 0x1409fc3bb: add rax, rcx
    rax = t360;

    // 0x1409fc3c8: add rcx, rax
    rcx = t361;

    // 0x1409fc3cb: imul rcx, rdi
    rcx = t362;

    // 0x1409fc3cf: add rcx, rdx
    rcx = t363;

    // 0x1409fc3d6: mov rcx, r8
    rcx = v7756;

    // 0x1409fc3d9: sub rcx, r15
    rcx = t364;

    // 0x1409fc3dc: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6020;

    // 0x1409fc3e3: mov rax, rbx
    rax = v8012;

    // 0x1409fc3e6: or rax, r9
    rax = t365;

    // 0x1409fc3e9: imul rax, rcx
    rax = t366;

    // 0x1409fc3ed: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3097;

    // 0x1409fc3f4: sub rdx, r15
    rdx = t367;

    // 0x1409fc3f7: sub rdx, rax
    rdx = t368;

    // 0x1409fc3fa: imul rdx, r14
    rdx = t369;

    // 0x1409fc3fe: add rdx, rax
    rdx = t370;

    // 0x1409fc40e: mov r9, qword ptr [rbp - 0x120]
    r9 = v2833;

    // 0x1409fc425: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4893;

    // 0x1409fc429: add rdi, qword ptr [rbp - 0x68]
    rdi = t371;

    // 0x1409fc442: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7669;

    // 0x1409fc446: sub rsi, r9
    rsi = t372;

    // 0x1409fc453: add r10, rsi
    r10 = t373;

    // 0x1409fc467: sub rsi, qword ptr [rbp - 0x50]
    rsi = t374;

    // 0x1409fc475: add r8, rsi
    r8 = t375;

    // 0x1409fc478: mov r9, qword ptr [rbp - 0x48]
    r9 = v5862;

    // 0x1409fc486: imul r9, rsi
    r9 = v8184;

    // 0x1409fc497: imul rsi, rbx
    rsi = t376;

    // 0x1409fc49f: sub r9, rsi
    r9 = t377;

    // 0x1409fc4ac: add rbx, r9
    rbx = t378;

    // 0x1409fc4af: imul rbx, r14
    rbx = t379;

    // 0x1409fc4b3: add r15, rdx
    r15 = t380;

    // 0x1409fc4b6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3058;

    // 0x1409fc4ba: add rsi, rax
    rsi = v8078;

    // 0x1409fc4bd: imul rsi, r13
    rsi = t381;

    // 0x1409fc4c5: sub rax, rsi
    rax = t382;

    // 0x1409fc4c8: mov r12, qword ptr [rbp - 8]
    r12 = v7652;

    // 0x1409fc4cc: add r12, rax
    r12 = t383;

    // 0x1409fc4cf: mov r14, qword ptr [rbp - 0x30]
    r14 = v7700;

    // 0x1409fc4d3: imul r12, r14
    r12 = v8280;

    // 0x1409fc4d7: imul r13, rdi
    r13 = t384;

    // 0x1409fc4db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5206;

    // 0x1409fc4df: sub rsi, r13
    rsi = t385;

    // 0x1409fc4e2: imul rsi, r14
    rsi = v8300;

    // 0x1409fc4ea: imul r10, r14
    r10 = v8139;

    // 0x1409fc4f2: imul r8, r14
    r8 = v8174;

    // 0x1409fc4fa: sub r9, rbx
    r9 = t386;

    // 0x1409fc507: add r10, r9
    r10 = t387;

    // 0x1409fc50a: imul r10, r14
    r10 = v8363;

    // 0x1409fc50e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7801;

    // 0x1409fc515: or r14, rdi
    r14 = t388;

    // 0x1409fc518: neg rdx
    rdx = t389;

    // 0x1409fc51b: imul rdx, r14
    rdx = t390;

    // 0x1409fc51f: add rdx, r15
    rdx = t391;

    // 0x1409fc522: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x1409fc53a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2820;

    // 0x1409fc544: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3045;

    // 0x1409fc54b: sub r14, rdx
    r14 = t392;

    // 0x1409fc558: add r15, r14
    r15 = t393;

    // 0x1409fc55b: imul r15, rdi
    r15 = t394;

    // 0x1409fc55f: add r15, rdx
    r15 = t395;

    // 0x1409fc569: add rax, qword ptr [rbp - 0xc8]
    rax = t396;

    // 0x1409fc577: add rcx, qword ptr [rbp - 0x70]
    rcx = t397;

    // 0x1409fc57b: sub rax, r12
    rax = t398;

    // 0x1409fc57e: add rcx, r12
    rcx = t399;

    // 0x1409fc58b: add r14, rcx
    r14 = t400;

    // 0x1409fc58e: imul rax, rdi
    rax = t401;

    // 0x1409fc592: add r14, rax
    r14 = t402;

    // 0x1409fc59c: mov rax, qword ptr [rbp - 0x40]
    rax = v8088;

    // 0x1409fc5a0: sub rax, r13
    rax = t403;

    // 0x1409fc5a3: add r13, qword ptr [rbp - 0x128]
    r13 = t404;

    // 0x1409fc5aa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8308;

    // 0x1409fc5ae: sub rax, rdx
    rax = t405;

    // 0x1409fc5b1: add r13, rdx
    r13 = t406;

    // 0x1409fc5b4: imul rax, rdi
    rax = t407;

    // 0x1409fc5b8: add r13, rax
    r13 = t408;

    // 0x1409fc5cf: mov r8, qword ptr [rbp - 0x140]
    r8 = v3084;

    // 0x1409fc5d6: sub r8, rax
    r8 = t409;

    // 0x1409fc5e3: add rcx, r8
    rcx = t410;

    // 0x1409fc5e6: mov r8, qword ptr [rbp - 0x60]
    r8 = v7731;

    // 0x1409fc5ea: imul r8, rcx
    r8 = t411;

    // 0x1409fc5ee: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3633;

    // 0x1409fc5f8: sub rcx, r8
    rcx = t412;

    // 0x1409fc5fb: mov rdx, rcx
    rdx = v8648;

    // 0x1409fc608: add rcx, rdx
    rcx = t413;

    // 0x1409fc60b: add r8, rax
    r8 = t414;

    // 0x1409fc618: add rax, r8
    rax = t415;

    // 0x1409fc61b: imul rcx, rdi
    rcx = t416;

    // 0x1409fc61f: add rax, rcx
    rax = t417;

    // 0x1409fc637: add rax, qword ptr [rbp - 0x38]
    rax = t418;

    // 0x1409fc646: mov rax, qword ptr [rbp - 0x50]
    rax = v5685;

    // 0x1409fc64a: add rax, r8
    rax = t419;

    // 0x1409fc64d: add rax, qword ptr [rbp - 8]
    rax = t420;

    // 0x1409fc651: mov rcx, rax
    rcx = v8750;

    // 0x1409fc65e: add rcx, rax
    rcx = t421;

    // 0x1409fc661: add rcx, 0x73b2b
    rcx = t422;

    // 0x1409fc688: add r8, rcx
    r8 = v8803;

    // 0x1409fc692: sub r9, r10
    r9 = t423;

    // 0x1409fc69f: add r9, rax
    r9 = t424;

    // 0x1409fc6a2: imul r9, rdi
    r9 = t425;

    // 0x1409fc6a6: add r11, qword ptr [rbp - 0x68]
    r11 = t426;

    // 0x1409fc6aa: add r11, rbx
    r11 = t427;

    // 0x1409fc6ad: add r11, r10
    r11 = t428;

    // 0x1409fc6b0: add r11, r9
    r11 = t429;

    // 0x1409fc6bd: add rax, r11
    rax = t430;

    // 0x1409fc6c0: add rax, qword ptr [rbp - 0x18]
    rax = t431;

    // 0x1409fc6c4: mov r12, rsi
    r12 = v8404;

    // 0x1409fc6ce: pop rbp
    rbp = v2057;

    // 0x14045d2a4: mov rsp, r12
    rsp = v8902;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7873;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7983;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8396;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8452;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8525;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8584;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8690;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8960;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8936;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8930;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t105;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3394;

    // 0x1401c0824: mov r8, rbx
    r8 = v9131;

    // 0x1401c082b: mov r13, r8
    r13 = v9141;

    // 0x1401c0832: mov rcx, r8
    rcx = v9141;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = t432;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v9223;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9258;

    // 0x14014ff78: mov rsi, r8
    rsi = v9295;

    // 0x14014ff7b: mov rax, rcx
    rax = v9274;

    // 0x14014ff88: mov r10, rsi
    r10 = v9365;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9373;

    // 0x14014ff96: mov rcx, r10
    rcx = v9373;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9241;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v9267;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v9429;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v9492;

    // 0x140097d94: mov rax, rcx
    rax = v9469;

    // 0x140097da1: mov r10, rcx
    r10 = v9469;

    // 0x140097da8: mov rsi, r10
    rsi = v9550;

    // 0x140097daf: mov rcx, r10
    rcx = v9550;

    // 0x140097db6: shr rsi, cl
    rsi = v9556;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v9605;

    // 0x140097e1c: mov rax, r10
    rax = v9642;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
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
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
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
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t475;
    *(uint8_t*)0x7fff001fef3e = t476;
    *(uint8_t*)0x7fff001fef3d = t477;
    *(uint8_t*)0x7fff001fef3c = t478;
    *(uint8_t*)0x7fff001fef3b = t479;
    *(uint8_t*)0x7fff001fef3a = t480;
    *(uint8_t*)0x7fff001fef39 = t481;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t482;
    *(uint8_t*)0x7fff001fef46 = t483;
    *(uint8_t*)0x7fff001fef45 = t484;
    *(uint8_t*)0x7fff001fef44 = t485;
    *(uint8_t*)0x7fff001fef43 = t486;
    *(uint8_t*)0x7fff001fef42 = t487;
    *(uint8_t*)0x7fff001fef41 = t488;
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
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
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
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t503;
    *(uint8_t*)0x7fff001fef9e = t504;
    *(uint8_t*)0x7fff001fef9d = t505;
    *(uint8_t*)0x7fff001fef9c = t506;
    *(uint8_t*)0x7fff001fef9b = t507;
    *(uint8_t*)0x7fff001fef9a = t508;
    *(uint8_t*)0x7fff001fef99 = t509;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140495b6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c94b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c94c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411c94d7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409fb326: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409fb335: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1409fb35f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x1409fb398: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x588ff46209801e06;

    // 0x1409fb39f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x1409fb3af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb7f48de3b6111bb6;

    // 0x1409fb3b6: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1409fb3c3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb7f48de3b6111bb5;

    // 0x1409fb3e2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1409fb3ee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t517;
    *(uint8_t*)0x7fff001fed96 = t518;
    *(uint8_t*)0x7fff001fed95 = t519;
    *(uint8_t*)0x7fff001fed94 = t520;
    *(uint8_t*)0x7fff001fed93 = t521;
    *(uint8_t*)0x7fff001fed92 = t522;
    *(uint8_t*)0x7fff001fed91 = t523;
    *(uint64_t*)0x7fff001fed90 = v3004;

    // 0x1409fb3fa: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t524;
    *(uint8_t*)0x7fff001fed06 = t525;
    *(uint8_t*)0x7fff001fed05 = t526;
    *(uint8_t*)0x7fff001fed04 = t527;
    *(uint8_t*)0x7fff001fed03 = t528;
    *(uint8_t*)0x7fff001fed02 = t529;
    *(uint8_t*)0x7fff001fed01 = t530;
    *(uint64_t*)0x7fff001fed00 = v3017;

    // 0x1409fb409: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t531;
    *(uint8_t*)0x7fff001fedfe = t532;
    *(uint8_t*)0x7fff001fedfd = t533;
    *(uint8_t*)0x7fff001fedfc = t534;
    *(uint8_t*)0x7fff001fedfb = t535;
    *(uint8_t*)0x7fff001fedfa = t536;
    *(uint8_t*)0x7fff001fedf9 = t537;
    *(uint64_t*)0x7fff001fedf8 = v3030;

    // 0x1409fb41d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t538;
    *(uint8_t*)0x7fff001fed8e = t539;
    *(uint8_t*)0x7fff001fed8d = t540;
    *(uint8_t*)0x7fff001fed8c = t541;
    *(uint8_t*)0x7fff001fed8b = t542;
    *(uint8_t*)0x7fff001fed8a = t543;
    *(uint8_t*)0x7fff001fed89 = t544;
    *(uint64_t*)0x7fff001fed88 = v3045;

    // 0x1409fb42c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3058;

    // 0x1409fb438: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t545;
    *(uint8_t*)0x7fff001fedf6 = t546;
    *(uint8_t*)0x7fff001fedf5 = t547;
    *(uint8_t*)0x7fff001fedf4 = t548;
    *(uint8_t*)0x7fff001fedf3 = t549;
    *(uint8_t*)0x7fff001fedf2 = t550;
    *(uint8_t*)0x7fff001fedf1 = t551;
    *(uint64_t*)0x7fff001fedf0 = v3071;

    // 0x1409fb444: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t552;
    *(uint8_t*)0x7fff001fecf6 = t553;
    *(uint8_t*)0x7fff001fecf5 = t554;
    *(uint8_t*)0x7fff001fecf4 = t555;
    *(uint8_t*)0x7fff001fecf3 = t556;
    *(uint8_t*)0x7fff001fecf2 = t557;
    *(uint8_t*)0x7fff001fecf1 = t558;
    *(uint64_t*)0x7fff001fecf0 = v3084;

    // 0x1409fb453: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x83;
    *(uint8_t*)0x7fff001fecfe = 0xc3;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0xfa;
    *(uint8_t*)0x7fff001fecfb = 0xd6;
    *(uint8_t*)0x7fff001fecfa = 0xad;
    *(uint8_t*)0x7fff001fecf9 = 0xdc;
    *(uint64_t*)0x7fff001fecf8 = v3097;

    // 0x1409fb464: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed67 = t531;
    *(uint8_t*)0x7fff001fed66 = t532;
    *(uint8_t*)0x7fff001fed65 = t533;
    *(uint8_t*)0x7fff001fed64 = t534;
    *(uint8_t*)0x7fff001fed63 = t535;
    *(uint8_t*)0x7fff001fed62 = t536;
    *(uint8_t*)0x7fff001fed61 = t537;
    *(uint64_t*)0x7fff001fed60 = v3030;

    // 0x1409fb475: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2870;

    // 0x1409fb4a3: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fed67 = t545;
    *(uint8_t*)0x7fff001fed66 = t546;
    *(uint8_t*)0x7fff001fed65 = t547;
    *(uint8_t*)0x7fff001fed64 = t548;
    *(uint8_t*)0x7fff001fed63 = t549;
    *(uint8_t*)0x7fff001fed62 = t550;
    *(uint8_t*)0x7fff001fed61 = t551;
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x1409fb4b3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbe650e4e2f7c294;

    // 0x1409fb4f6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3265;

    // 0x1409fb504: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2975;

    // 0x1409fb571: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x4;
    *(uint8_t*)0x7fff001fed69 = 0x93;
    *(uint64_t*)0x7fff001fed68 = v3406;

    // 0x1409fb592: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0x49;
    *(uint8_t*)0x7fff001fed0d = 0xba;
    *(uint8_t*)0x7fff001fed0c = 0xf4;
    *(uint8_t*)0x7fff001fed0b = 0x67;
    *(uint8_t*)0x7fff001fed0a = 0xbf;
    *(uint8_t*)0x7fff001fed09 = 0x4c;
    *(uint64_t*)0x7fff001fed08 = v3433;

    // 0x1409fb599: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3394;

    // 0x1409fb5d3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3175;

    // 0x1409fb5fd: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x1409fb61e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xa;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0x70;
    *(uint8_t*)0x7fff001fed74 = 0xf5;
    *(uint8_t*)0x7fff001fed73 = 0xdb;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3633;

    // 0x1409fb639: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3215;

    // 0x1409fb65a: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x28ca1a0efbc58b08;

    // 0x1409fb661: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3718;

    // 0x1409fb66f: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3684;

    // 0x1409fb67d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x28ca1a0efbc58b07;

    // 0x1409fb6a8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3799;

    // 0x1409fb6b0: mov r9d, dword ptr [rdx + r11]
    *(bytes<0>*)<sym> = t559;

    // 0x1409fb6cb: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3840;

    // 0x1409fb6e2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3877;

    // 0x1409fb6ee: and edx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1409fb6f9: and esi, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x1409fb6ff: shr r13d, 0x10
    *(bytes<0>*)<sym> = t562;

    // 0x1409fb703: and r8d, r13d
    *(bytes<0>*)<sym> = t563;

    // 0x1409fb709: shr r12d, 0xf
    *(bytes<0>*)<sym> = t564;

    // 0x1409fb70d: and r12d, 0x1fe00
    *(bytes<0>*)<sym> = t565;

    // 0x1409fb716: shr edx, 0xf
    *(bytes<0>*)<sym> = t566;

    // 0x1409fb719: lea edi, [r12 + r8*2]
    *(bytes<0>*)<sym> = t567;

    // 0x1409fb71d: or edx, edi
    *(bytes<0>*)<sym> = t568;

    // 0x1409fb71f: shr eax, 8
    *(bytes<0>*)<sym> = t569;

    // 0x1409fb724: shl edi, 9
    *(bytes<0>*)<sym> = t570;

    // 0x1409fb727: lea edi, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t571;

    // 0x1409fb72a: and edi, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x1409fb735: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4008;

    // 0x1409fb739: shl edx, 0x10
    *(bytes<0>*)<sym> = t573;

    // 0x1409fb745: add edi, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1409fb748: add edi, edx
    *(bytes<0>*)<sym> = t575;

    // 0x1409fb74a: mov dword ptr [rbp - 0x20], edi
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint32_t*)0x7fff001fee10 = v4053;

    // 0x1409fb74d: lea edx, [r8 + r8]
    *(bytes<0>*)<sym> = t579;

    // 0x1409fb751: shl r8d, 8
    *(bytes<0>*)<sym> = t580;

    // 0x1409fb755: sub r8d, edx
    *(bytes<0>*)<sym> = t581;

    // 0x1409fb75b: and edx, 0xff00
    *(bytes<0>*)<sym> = t582;

    // 0x1409fb763: sub ebx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1409fb765: add eax, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1409fb767: sub edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1409fb76b: shl eax, 8
    *(bytes<0>*)<sym> = t586;

    // 0x1409fb770: sub ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1409fb772: add esi, esi
    *(bytes<0>*)<sym> = t588;

    // 0x1409fb774: sub eax, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1409fb789: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4179;

    // 0x1409fb78f: shl edi, 8
    *(bytes<0>*)<sym> = t590;

    // 0x1409fb792: movzx esi, dh
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x1409fb798: shl edx, 8
    *(bytes<0>*)<sym> = t593;

    // 0x1409fb7a6: sub eax, r13d
    *(bytes<0>*)<sym> = t594;

    // 0x1409fb7a9: add ebx, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1409fb7ab: add ebx, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1409fb7ae: sub ebx, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x1409fb7b4: add r8d, r10d
    *(bytes<0>*)<sym> = t598;

    // 0x1409fb7b7: add r8d, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x1409fb7ba: movzx ecx, ch
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x1409fb7bd: shl eax, 8
    *(bytes<0>*)<sym> = t602;

    // 0x1409fb7c0: add eax, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1409fb7c2: add eax, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x1409fb7cb: movzx eax, ax
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x1409fb7d1: shl eax, 0x10
    *(bytes<0>*)<sym> = t607;

    // 0x1409fb7d4: movzx r12d, dx
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x1409fb7d8: or r12d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1409fb7db: shr r13d, 1
    *(bytes<0>*)<sym> = t611;

    // 0x1409fb7e3: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t612;

    // 0x1409fb7e7: and ecx, 0x1fffe
    *(bytes<0>*)<sym> = t613;

    // 0x1409fb7ed: cmp ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1409fb7f4: add r13d, 0xd
    *(bytes<0>*)<sym> = t615;

    // 0x1409fb7f8: shr r13d, 0xe
    *(bytes<0>*)<sym> = t616;

    // 0x1409fb7fc: and r13d, 1
    *(bytes<0>*)<sym> = t617;

    // 0x1409fb800: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t618;

    // 0x1409fb8fd: movzx ecx, r9b
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1409fb901: imul ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t621;

    // 0x1409fb905: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t622;
    *(uint8_t*)0x7fff001fee16 = t623;
    *(uint8_t*)0x7fff001fee15 = t624;
    *(uint8_t*)0x7fff001fee14 = t625;
    *(uint8_t*)0x7fff001fee13 = t626;
    *(uint8_t*)0x7fff001fee12 = t627;
    *(uint8_t*)0x7fff001fee11 = t628;
    *(uint64_t*)0x7fff001fee10 = v4745;

    // 0x1409fb910: sub r14d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x1409fb91f: add eax, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x1409fb921: lea eax, [r14 + rax + 0x4a1a8a28]
    *(bytes<0>*)<sym> = t631;

    // 0x1409fb92d: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001ff023 = t632;
    *(uint8_t*)0x7fff001ff022 = t633;
    *(uint8_t*)0x7fff001ff021 = t634;
    *(uint8_t*)0x7fff001ff020 = t635;
    *(uint32_t*)0x7fff001ff020 = v4794;

    // 0x1409fb96e: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4841;

    // 0x1409fb9aa: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v4893;

    // 0x1409fba68: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5122;

    // 0x1409fbaaf: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v5206;

    // 0x1409fbadd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0x5f;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0xf4;
    *(uint8_t*)0x7fff001fedb3 = 0x78;
    *(uint8_t*)0x7fff001fedb2 = 0xcc;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v5266;

    // 0x1409fbc10: cmp r9, rax
    *(bytes<0>*)<sym> = t650;

    // 0x1409fbc43: and r10d, esi
    *(bytes<0>*)<sym> = t651;

    // 0x1409fbcb5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t652;
    *(uint8_t*)0x7fff001fed26 = t653;
    *(uint8_t*)0x7fff001fed25 = t654;
    *(uint8_t*)0x7fff001fed24 = t655;
    *(uint8_t*)0x7fff001fed23 = t656;
    *(uint8_t*)0x7fff001fed22 = t657;
    *(uint8_t*)0x7fff001fed21 = t658;
    *(uint64_t*)0x7fff001fed20 = v5800;

    // 0x1409fbcd3: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t659;
    *(uint8_t*)0x7fff001fed2e = t660;
    *(uint8_t*)0x7fff001fed2d = t661;
    *(uint8_t*)0x7fff001fed2c = t662;
    *(uint8_t*)0x7fff001fed2b = t663;
    *(uint8_t*)0x7fff001fed2a = t664;
    *(uint8_t*)0x7fff001fed29 = t665;
    *(uint64_t*)0x7fff001fed28 = v5840;

    // 0x1409fbce4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5862;

    // 0x1409fbcf2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t666;
    *(uint8_t*)0x7fff001fede6 = t667;
    *(uint8_t*)0x7fff001fede5 = t668;
    *(uint8_t*)0x7fff001fede4 = t669;
    *(uint8_t*)0x7fff001fede3 = t670;
    *(uint8_t*)0x7fff001fede2 = t671;
    *(uint8_t*)0x7fff001fede1 = t672;
    *(uint64_t*)0x7fff001fede0 = v5685;

    // 0x1409fbd4e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t673;
    *(uint8_t*)0x7fff001fed36 = t674;
    *(uint8_t*)0x7fff001fed35 = t675;
    *(uint8_t*)0x7fff001fed34 = t676;
    *(uint8_t*)0x7fff001fed33 = t677;
    *(uint8_t*)0x7fff001fed32 = t678;
    *(uint8_t*)0x7fff001fed31 = t679;
    *(uint64_t*)0x7fff001fed30 = v5993;

    // 0x1409fbd5e: movzx ecx, cl
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1409fbd61: and esi, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x1409fbd66: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t683;
    *(uint8_t*)0x7fff001fedae = t684;
    *(uint8_t*)0x7fff001fedad = t685;
    *(uint8_t*)0x7fff001fedac = t686;
    *(uint8_t*)0x7fff001fedab = t687;
    *(uint8_t*)0x7fff001fedaa = t688;
    *(uint8_t*)0x7fff001feda9 = t689;
    *(uint64_t*)0x7fff001feda8 = v6020;

    // 0x1409fbea3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xde;
    *(uint8_t*)0x7fff001fed9e = 0x7c;
    *(uint8_t*)0x7fff001fed9d = 0x4f;
    *(uint8_t*)0x7fff001fed9c = 0xf9;
    *(uint8_t*)0x7fff001fed9b = 0x38;
    *(uint8_t*)0x7fff001fed9a = 0xb5;
    *(uint8_t*)0x7fff001fed99 = 0x41;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x1409fbec4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6433;

    // 0x1409fbf00: and esi, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1409fbf05: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t691;
    *(uint8_t*)0x7fff001fee2e = t692;
    *(uint8_t*)0x7fff001fee2d = t693;
    *(uint8_t*)0x7fff001fee2c = t694;
    *(uint8_t*)0x7fff001fee2b = t695;
    *(uint8_t*)0x7fff001fee2a = t696;
    *(uint8_t*)0x7fff001fee29 = t697;
    *(uint64_t*)0x7fff001fee28 = v6509;

    // 0x1409fbfdf: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t698;
    *(uint8_t*)0x7fff001fed5e = t699;
    *(uint8_t*)0x7fff001fed5d = t700;
    *(uint8_t*)0x7fff001fed5c = t701;
    *(uint8_t*)0x7fff001fed5b = t702;
    *(uint8_t*)0x7fff001fed5a = t703;
    *(uint8_t*)0x7fff001fed59 = t704;
    *(uint64_t*)0x7fff001fed58 = v6563;

    // 0x1409fbfea: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t705;
    *(uint8_t*)0x7fff001fed4e = t706;
    *(uint8_t*)0x7fff001fed4d = t707;
    *(uint8_t*)0x7fff001fed4c = t708;
    *(uint8_t*)0x7fff001fed4b = t709;
    *(uint8_t*)0x7fff001fed4a = t710;
    *(uint8_t*)0x7fff001fed49 = t711;
    *(uint64_t*)0x7fff001fed48 = v6788;

    // 0x1409fc005: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6813;

    // 0x1409fc051: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x855d1d5e02fd8401;

    // 0x1409fc088: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6969;

    // 0x1409fc096: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x25;
    *(uint8_t*)0x7fff001fed1e = 0x3c;
    *(uint8_t*)0x7fff001fed1d = 0xcc;
    *(uint8_t*)0x7fff001fed1c = 0xa1;
    *(uint8_t*)0x7fff001fed1b = 0x12;
    *(uint8_t*)0x7fff001fed1a = 0xcc;
    *(uint8_t*)0x7fff001fed19 = 0x93;
    *(uint64_t*)0x7fff001fed18 = v6998;

    // 0x1409fc0c1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t712;
    *(uint8_t*)0x7fff001fed56 = t713;
    *(uint8_t*)0x7fff001fed55 = t714;
    *(uint8_t*)0x7fff001fed54 = t715;
    *(uint8_t*)0x7fff001fed53 = t716;
    *(uint8_t*)0x7fff001fed52 = t717;
    *(uint8_t*)0x7fff001fed51 = t718;
    *(uint64_t*)0x7fff001fed50 = v7064;

    // 0x1409fc1d3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7369;

    // 0x1409fc1e9: and eax, esi
    *(bytes<0>*)<sym> = t719;

    // 0x1409fc269: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t720;
    *(uint8_t*)0x7fff001fee1e = t721;
    *(uint8_t*)0x7fff001fee1d = t722;
    *(uint8_t*)0x7fff001fee1c = t723;
    *(uint8_t*)0x7fff001fee1b = t724;
    *(uint8_t*)0x7fff001fee1a = t725;
    *(uint8_t*)0x7fff001fee19 = t726;
    *(uint64_t*)0x7fff001fee18 = v7569;

    // 0x1409fc2bf: lea ecx, [rsi + rcx + 0x4a1a8a28]
    *(bytes<0>*)<sym> = t727;

    // 0x1409fc2c6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t728;
    *(uint8_t*)0x7fff001fee2e = t729;
    *(uint8_t*)0x7fff001fee2d = t730;
    *(uint8_t*)0x7fff001fee2c = t731;
    *(uint8_t*)0x7fff001fee2b = t732;
    *(uint8_t*)0x7fff001fee2a = t733;
    *(uint8_t*)0x7fff001fee29 = t734;
    *(uint64_t*)0x7fff001fee28 = v7652;

    // 0x1409fc2dc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t735;
    *(uint8_t*)0x7fff001fee16 = t736;
    *(uint8_t*)0x7fff001fee15 = t737;
    *(uint8_t*)0x7fff001fee14 = t738;
    *(uint8_t*)0x7fff001fee13 = t739;
    *(uint8_t*)0x7fff001fee12 = t740;
    *(uint8_t*)0x7fff001fee11 = t741;
    *(uint64_t*)0x7fff001fee10 = v7669;

    // 0x1409fc2f2: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7700;

    // 0x1409fc2fc: movzx r13d, r8b
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x1409fc303: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t744;
    *(uint8_t*)0x7fff001fedd6 = t745;
    *(uint8_t*)0x7fff001fedd5 = t746;
    *(uint8_t*)0x7fff001fedd4 = t747;
    *(uint8_t*)0x7fff001fedd3 = t748;
    *(uint8_t*)0x7fff001fedd2 = t749;
    *(uint8_t*)0x7fff001fedd1 = t750;
    *(uint64_t*)0x7fff001fedd0 = v7731;

    // 0x1409fc36b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t751;
    *(uint8_t*)0x7fff001feda6 = t752;
    *(uint8_t*)0x7fff001feda5 = t753;
    *(uint8_t*)0x7fff001feda4 = t754;
    *(uint8_t*)0x7fff001feda3 = t755;
    *(uint8_t*)0x7fff001feda2 = t756;
    *(uint8_t*)0x7fff001feda1 = t757;
    *(uint64_t*)0x7fff001feda0 = v7801;

    // 0x1409fc380: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t758;
    *(uint8_t*)0x7fff001fee46 = t759;
    *(uint8_t*)0x7fff001fee45 = t760;
    *(uint8_t*)0x7fff001fee44 = t761;
    *(uint8_t*)0x7fff001fee43 = t762;
    *(uint8_t*)0x7fff001fee42 = t763;
    *(uint8_t*)0x7fff001fee41 = t764;
    *(uint64_t*)0x7fff001fee40 = v7883;

    // 0x1409fc383: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t765;
    *(uint8_t*)0x7fff001fee4e = t766;
    *(uint8_t*)0x7fff001fee4d = t767;
    *(uint8_t*)0x7fff001fee4c = t768;
    *(uint8_t*)0x7fff001fee4b = t769;
    *(uint8_t*)0x7fff001fee4a = t770;
    *(uint8_t*)0x7fff001fee49 = t771;
    *(uint64_t*)0x7fff001fee48 = v7873;

    // 0x1409fc398: add qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0x95;
    *(uint8_t*)0x7fff001fedbd = 0xa8;
    *(uint8_t*)0x7fff001fedbc = 0x43;
    *(uint8_t*)0x7fff001fedbb = 0xf2;
    *(uint8_t*)0x7fff001fedba = 0x33;
    *(uint8_t*)0x7fff001fedb9 = 0xaf;
    *(uint64_t*)0x7fff001fedb8 = 0x7595a843f233af20;

    // 0x1409fc3d2: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t772;
    *(uint8_t*)0x7fff001fee76 = t773;
    *(uint8_t*)0x7fff001fee75 = t774;
    *(uint8_t*)0x7fff001fee74 = t775;
    *(uint8_t*)0x7fff001fee73 = t776;
    *(uint8_t*)0x7fff001fee72 = t777;
    *(uint8_t*)0x7fff001fee71 = t778;
    *(uint64_t*)0x7fff001fee70 = v7983;

    // 0x1409fc42d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t779;
    *(uint8_t*)0x7fff001fedf6 = t780;
    *(uint8_t*)0x7fff001fedf5 = t781;
    *(uint8_t*)0x7fff001fedf4 = t782;
    *(uint8_t*)0x7fff001fedf3 = t783;
    *(uint8_t*)0x7fff001fedf2 = t784;
    *(uint8_t*)0x7fff001fedf1 = t785;
    *(uint64_t*)0x7fff001fedf0 = v8088;

    // 0x1409fc43e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x70;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0x67;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0x17;
    *(uint8_t*)0x7fff001fedd9 = 0x36;
    *(uint64_t*)0x7fff001fedd8 = v8109;

    // 0x1409fc49b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t786;
    *(uint8_t*)0x7fff001fedce = t787;
    *(uint8_t*)0x7fff001fedcd = t788;
    *(uint8_t*)0x7fff001fedcc = t789;
    *(uint8_t*)0x7fff001fedcb = t790;
    *(uint8_t*)0x7fff001fedca = t791;
    *(uint8_t*)0x7fff001fedc9 = t792;
    *(uint64_t*)0x7fff001fedc8 = v8200;

    // 0x1409fc4c1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t793;
    *(uint8_t*)0x7fff001fedc6 = t794;
    *(uint8_t*)0x7fff001fedc5 = t795;
    *(uint8_t*)0x7fff001fedc4 = t796;
    *(uint8_t*)0x7fff001fedc3 = t797;
    *(uint8_t*)0x7fff001fedc2 = t798;
    *(uint8_t*)0x7fff001fedc1 = t799;
    *(uint64_t*)0x7fff001fedc0 = v8255;

    // 0x1409fc4e6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t800;
    *(uint8_t*)0x7fff001fee26 = t801;
    *(uint8_t*)0x7fff001fee25 = t802;
    *(uint8_t*)0x7fff001fee24 = t803;
    *(uint8_t*)0x7fff001fee23 = t804;
    *(uint8_t*)0x7fff001fee22 = t805;
    *(uint8_t*)0x7fff001fee21 = t806;
    *(uint64_t*)0x7fff001fee20 = v8308;

    // 0x1409fc4ee: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t807;
    *(uint8_t*)0x7fff001fedfe = t808;
    *(uint8_t*)0x7fff001fedfd = t809;
    *(uint8_t*)0x7fff001fedfc = t810;
    *(uint8_t*)0x7fff001fedfb = t811;
    *(uint8_t*)0x7fff001fedfa = t812;
    *(uint8_t*)0x7fff001fedf9 = t813;
    *(uint64_t*)0x7fff001fedf8 = v8323;

    // 0x1409fc4f6: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t814;
    *(uint8_t*)0x7fff001fee2e = t815;
    *(uint8_t*)0x7fff001fee2d = t816;
    *(uint8_t*)0x7fff001fee2c = t817;
    *(uint8_t*)0x7fff001fee2b = t818;
    *(uint8_t*)0x7fff001fee2a = t819;
    *(uint8_t*)0x7fff001fee29 = t820;
    *(uint64_t*)0x7fff001fee28 = v8338;

    // 0x1409fc529: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t821;
    *(uint8_t*)0x7fff001feece = t822;
    *(uint8_t*)0x7fff001feecd = t823;
    *(uint8_t*)0x7fff001feecc = t824;
    *(uint8_t*)0x7fff001feecb = t825;
    *(uint8_t*)0x7fff001feeca = t826;
    *(uint8_t*)0x7fff001feec9 = t827;
    *(uint64_t*)0x7fff001feec8 = v8396;

    // 0x1409fc562: mov qword ptr [rsi + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t828;
    *(uint8_t*)0x7fff001fef2e = t829;
    *(uint8_t*)0x7fff001fef2d = t830;
    *(uint8_t*)0x7fff001fef2c = t831;
    *(uint8_t*)0x7fff001fef2b = t832;
    *(uint8_t*)0x7fff001fef2a = t833;
    *(uint8_t*)0x7fff001fef29 = t834;
    *(uint64_t*)0x7fff001fef28 = v8452;

    // 0x1409fc595: mov qword ptr [rsi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t835;
    *(uint8_t*)0x7fff001fef36 = t836;
    *(uint8_t*)0x7fff001fef35 = t837;
    *(uint8_t*)0x7fff001fef34 = t838;
    *(uint8_t*)0x7fff001fef33 = t839;
    *(uint8_t*)0x7fff001fef32 = t840;
    *(uint8_t*)0x7fff001fef31 = t841;
    *(uint64_t*)0x7fff001fef30 = v8525;

    // 0x1409fc5bb: mov qword ptr [rsi + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t842;
    *(uint8_t*)0x7fff001fef9e = t843;
    *(uint8_t*)0x7fff001fef9d = t844;
    *(uint8_t*)0x7fff001fef9c = t845;
    *(uint8_t*)0x7fff001fef9b = t846;
    *(uint8_t*)0x7fff001fef9a = t847;
    *(uint8_t*)0x7fff001fef99 = t848;
    *(uint64_t*)0x7fff001fef98 = v8584;

    // 0x1409fc622: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t849;
    *(uint8_t*)0x7fff001fefb6 = t850;
    *(uint8_t*)0x7fff001fefb5 = t851;
    *(uint8_t*)0x7fff001fefb4 = t852;
    *(uint8_t*)0x7fff001fefb3 = t853;
    *(uint8_t*)0x7fff001fefb2 = t854;
    *(uint8_t*)0x7fff001fefb1 = t855;
    *(uint64_t*)0x7fff001fefb0 = v8690;

    // 0x1409fc63b: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t856;
    *(uint8_t*)0x7fff001fefde = t857;
    *(uint8_t*)0x7fff001fefdd = t858;
    *(uint8_t*)0x7fff001fefdc = t859;
    *(uint8_t*)0x7fff001fefdb = t860;
    *(uint8_t*)0x7fff001fefda = t861;
    *(uint8_t*)0x7fff001fefd9 = t862;
    *(uint64_t*)0x7fff001fefd8 = v8719;

    // 0x1409fc668: mov qword ptr [rsi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t863;
    *(uint8_t*)0x7fff001fefe6 = t864;
    *(uint8_t*)0x7fff001fefe5 = t865;
    *(uint8_t*)0x7fff001fefe4 = t866;
    *(uint8_t*)0x7fff001fefe3 = t867;
    *(uint8_t*)0x7fff001fefe2 = t868;
    *(uint8_t*)0x7fff001fefe1 = t869;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x1409fc68b: mov qword ptr [rsi + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v8811;

    // 0x14045d2a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14045d2ac;

    // 0x14045d2b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14045d2b8;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t870;
    *(uint8_t*)0x7fff001feff6 = t871;
    *(uint8_t*)0x7fff001feff5 = t872;
    *(uint8_t*)0x7fff001feff4 = t873;
    *(uint8_t*)0x7fff001feff3 = t874;
    *(uint8_t*)0x7fff001feff2 = t875;
    *(uint8_t*)0x7fff001feff1 = t876;
    *(uint64_t*)0x7fff001feff0 = v8966;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t877;
    *(uint8_t*)0x7fff001fefee = t878;
    *(uint8_t*)0x7fff001fefed = t879;
    *(uint8_t*)0x7fff001fefec = t880;
    *(uint8_t*)0x7fff001fefeb = t881;
    *(uint8_t*)0x7fff001fefea = t882;
    *(uint8_t*)0x7fff001fefe9 = t883;
    *(uint64_t*)0x7fff001fefe8 = v8942;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v8964;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8940;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t891;
    *(uint8_t*)0x7fff001fefd6 = t892;
    *(uint8_t*)0x7fff001fefd5 = t893;
    *(uint8_t*)0x7fff001fefd4 = t894;
    *(uint8_t*)0x7fff001fefd3 = t895;
    *(uint8_t*)0x7fff001fefd2 = t896;
    *(uint8_t*)0x7fff001fefd1 = t897;
    *(uint64_t*)0x7fff001fefd0 = v8950;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t898;
    *(uint8_t*)0x7fff001fefce = t899;
    *(uint8_t*)0x7fff001fefcd = t900;
    *(uint8_t*)0x7fff001fefcc = t901;
    *(uint8_t*)0x7fff001fefcb = t902;
    *(uint8_t*)0x7fff001fefca = t903;
    *(uint8_t*)0x7fff001fefc9 = t904;
    *(uint64_t*)0x7fff001fefc8 = v8982;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t905;
    *(uint8_t*)0x7fff001fefc6 = t906;
    *(uint8_t*)0x7fff001fefc5 = t907;
    *(uint8_t*)0x7fff001fefc4 = t908;
    *(uint8_t*)0x7fff001fefc3 = t909;
    *(uint8_t*)0x7fff001fefc2 = t910;
    *(uint8_t*)0x7fff001fefc1 = t911;
    *(uint64_t*)0x7fff001fefc0 = v8972;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t912;
    *(uint8_t*)0x7fff001fefbe = t913;
    *(uint8_t*)0x7fff001fefbd = t914;
    *(uint8_t*)0x7fff001fefbc = t915;
    *(uint8_t*)0x7fff001fefbb = t916;
    *(uint8_t*)0x7fff001fefba = t917;
    *(uint8_t*)0x7fff001fefb9 = t918;
    *(uint64_t*)0x7fff001fefb8 = v8980;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t919;
    *(uint8_t*)0x7fff001fef16 = t920;
    *(uint8_t*)0x7fff001fef15 = t921;
    *(uint8_t*)0x7fff001fef14 = t922;
    *(uint8_t*)0x7fff001fef13 = t923;
    *(uint8_t*)0x7fff001fef12 = t924;
    *(uint8_t*)0x7fff001fef11 = t925;
    *(uint64_t*)0x7fff001fef10 = v8986;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t926;
    *(uint8_t*)0x7fff001feed6 = t927;
    *(uint8_t*)0x7fff001feed5 = t928;
    *(uint8_t*)0x7fff001feed4 = t929;
    *(uint8_t*)0x7fff001feed3 = t930;
    *(uint8_t*)0x7fff001feed2 = t931;
    *(uint8_t*)0x7fff001feed1 = t932;
    *(uint64_t*)0x7fff001feed0 = v9203;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t933;
    *(uint8_t*)0x7fff001feece = t934;
    *(uint8_t*)0x7fff001feecd = t935;
    *(uint8_t*)0x7fff001feecc = t936;
    *(uint8_t*)0x7fff001feecb = t937;
    *(uint8_t*)0x7fff001feeca = t938;
    *(uint8_t*)0x7fff001feec9 = t939;
    *(uint64_t*)0x7fff001feec8 = v9114;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t940;
    *(uint8_t*)0x7fff001feec6 = t941;
    *(uint8_t*)0x7fff001feec5 = t942;
    *(uint8_t*)0x7fff001feec4 = t943;
    *(uint8_t*)0x7fff001feec3 = t944;
    *(uint8_t*)0x7fff001feec2 = t945;
    *(uint8_t*)0x7fff001feec1 = t946;
    *(uint64_t*)0x7fff001feec0 = v9112;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v9131;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v9365;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9402;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v9415;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
