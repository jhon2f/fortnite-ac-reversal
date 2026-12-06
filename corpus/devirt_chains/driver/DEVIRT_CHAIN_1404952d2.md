# Devirtualized pseudocode — chain driver_1404952d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404952d2` |
| seed | `0x22eb9aed2f2f8042` |
| insns_emulated | `4000` |
| expected_insns | `1624` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe05382b7319b0adb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1521 |
| raw mem_writes | 6187 |
| stmts after lifting | 3208 |
| constant-only writes before fold | 1521 |
| constant-only writes after fold  | 1521 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1019 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.53 |

## Final register state (meta.final_regs)

```
   rax = 0x502f5d5772a6abb8
   rcx = 0x5fa61ed0fc3bd3a1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe05382b7319b0add
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3085 + v2048)
    t3 = (v3855 * v3443)
    t4 = (v3810 + v3880)
    t5 = (v4410 ^ v4406)
    t6 = (v4412 * v4406)
    t7 = (v4423 >> 0x3c)
    t8 = (v4432 >> 0x20)
    t9 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t10 = (v4441 ^ v4419)
   t11 = (v4457 ^ v4455)
   t12 = (v4459 * v4455)
   t13 = (v4470 >> 0x3c)
   t14 = (v4479 >> 0x20)
   t15 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
   t16 = (v4448 * v4406)
   t17 = (v4488 ^ v4466)
   t18 = (v4499 * v4455)
   t19 = (v4495 ^ v4506)
   t20 = (v4519 ^ v4517)
   t21 = (v4521 * v4517)
   t22 = (v4532 >> 0x3c)
   t23 = (v4541 >> 0x20)
   t24 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t25 = (v4557 ^ v4510)
   t26 = (v4550 ^ v4528)
   t27 = (v4566 * v4517)
   t28 = (v4573 ^ v4506)
   t29 = (v4584 ^ v4577)
   t30 = (v4586 | v4559)
   t31 = concat(extract<63:8>(v4644), ((v4649 == 1) ? 0x1 : 0x0))
   t32 = (v4655 ^ v4653)
   t33 = (v4657 * v4653)
   t34 = (v4668 >> 0x3c)
   t35 = (v4677 >> 0x20)
   t36 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t37 = (v4686 ^ v4664)
   t38 = (v4693 * v4653)
   t39 = concat(0x0, (0x1 & ((v4649 == 1) ? 0x1 : 0x0)))
   t40 = (v4700 ^ v4506)
   t41 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4789)
   t43 = zext<?>(v4792)
   t44 = (v4815 ^ v4813)
   t45 = (v4817 * v4813)
   t46 = (v4828 >> 0x3c)
   t47 = (v4837 >> 0x20)
   t48 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t49 = (v4846 ^ v4824)
   t50 = (v4853 * v4813)
   t51 = (v4860 ^ v4506)
   t52 = (v4890 - v4882)
   t53 = (v4900 + v4892)
   t54 = (v4902 * v4800)
   t55 = (v4950 + v4882)
   t56 = (v5157 - v4954)
   t57 = (v5369 - v4954)
   t58 = (v5389 ^ v5387)
   t59 = (v5391 * v5387)
   t60 = (v5402 >> 0x3c)
   t61 = (v5411 >> 0x20)
   t62 = (v5413 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
   t63 = (v5427 + v5379)
   t64 = (v5420 ^ v5398)
   t65 = (v5437 * v5387)
   t66 = (v5450 ^ v5448)
   t67 = (v5454 * v5448)
   t68 = (v5465 >> 0x3c)
   t69 = (v5474 >> 0x20)
   t70 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
   t71 = (v5483 ^ v5461)
   t72 = (v5490 * v5448)
   t73 = (v5497 ^ v5444)
   t74 = (v5508 ^ v5501)
   t75 = (v5519 ^ v5517)
   t76 = (v5521 * v5517)
   t77 = (v5532 >> 0x3c)
   t78 = (v5541 >> 0x20)
   t79 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
   t80 = (v5550 ^ v5528)
   t81 = (v5557 * v5517)
   t82 = (v5564 ^ v5444)
   t83 = (v5575 ^ v5568)
   t84 = concat(extract<63:8>(v4408), 0x0)
   t85 = zext<?>(v5590)
   t86 = concat(extract<63:8>(v5591), 0x0)
   t87 = (v5610 - v5602)
   t88 = (v5577 | v5510)
   t89 = concat(0x0, ((v5642 == 1) ? 0x1 : 0x0))
   t90 = (v5648 ^ v5646)
   t91 = (v5650 * v5646)
   t92 = (v5661 >> 0x3c)
   t93 = (v5670 >> 0x20)
   t94 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
   t95 = (v5679 ^ v5657)
   t96 = (v5686 * v5646)
   t97 = (v5693 ^ v5444)
   t98 = concat(0x0, ((v5726 == 1) ? 0x1 : 0x0))
   t99 = (v5743 ^ v5741)
  t100 = (v5745 * v5741)
  t101 = (v5756 >> 0x3c)
  t102 = (v5765 >> 0x20)
  t103 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
  t104 = (v5774 ^ v5752)
  t105 = (v5781 * v5741)
  t106 = (v5788 ^ v5444)
  t107 = (v5792 - v4954)
  t108 = (v5831 + v5823)
  t109 = (v5602 + v5841)
  t110 = (v5859 + v5851)
  t111 = concat(extract<63:8>(v5823), 0xd4)
  t112 = (v5949 + v5945)
  t113 = (v5966 - v5968)
  t114 = concat(extract<63:8>(v5945), 0x1)
  t115 = concat(extract<63:8>(v5823), 0xd5)
  t116 = concat(extract<63:8>(v5951), 0x1)
  t117 = (v6074 + v5968)
  t118 = (v5452 - v6097)
  t119 = (v6107 + v6097)
  t120 = (v6172 + v3880)
  t121 = (v6198 | v4793)
  t122 = (v6180 * v6200)
  t123 = (v6238 * v6200)
  t124 = (v6258 * v6200)
  t125 = (v6327 * v6329)
  t126 = (v6331 * v6319)
  t127 = zext<?>(v6339)
  t128 = (v6381 + v6373)
  t129 = (v6454 * v6329)
  t130 = (v6329 * v6469)
  t131 = -(v6207)
  t132 = (v6491 + v6485)
  t133 = (v6507 - v6207)
  t134 = (v6207 + v6483)
  t135 = (v6568 - v6570)
  t136 = (v6580 + v6570)
  t137 = (v6612 - v6605)
  t138 = (v6622 + v6614)
  t139 = (v6638 + v6632)
  t140 = (v6669 - v6246)
  t141 = (v6687 + v6685)
  t142 = (v6717 - v6709)
  t143 = (v6246 + v6667)
  t144 = (v6743 + v6735)
  t145 = (v6778 + v4864)
  t146 = (v6780 * v4793)
  t147 = (v6803 - v6788)
  t148 = (v6819 + v6811)
  t149 = (v6788 + v6801)
  t150 = (v6837 + v6829)
  t151 = -(v6266)
  t152 = (v6937 + v6929)
  t153 = (v6959 + v6951)
  t154 = (v6981 + v6973)
  t155 = (v6995 + v6266)
  t156 = (v7027 + v5873)
  t157 = (v7043 + v7035)
  t158 = concat(0x0, ((v7118 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0))
  t160 = (v7169 ^ v7105)
  t161 = (v7171 + v7090)
  t162 = -(v7178)
  t163 = (v7180 + v7080)
  t164 = (v7188 + 0xffffffffffffff10)
  t165 = (v7204 + v7196)
  t166 = (v7171 + v7529)
  t167 = (v7545 + v7537)
  t168 = (v7547 + v7523)
  t169 = (v7555 * v7156)
  t170 = (v7527 + v7563)
  t171 = concat(0x0, (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0))
  t172 = (v7605 ^ v7105)
  t173 = (v7607 + v7529)
  t174 = (v7614 - v7563)
  t175 = (v7630 + v7622)
  t176 = (v7642 ^ v7105)
  t177 = (v7651 ^ v7105)
  t178 = (v7653 - v7644)
  t179 = (v7668 + v7660)
  t180 = (v7644 + v7691)
  t181 = (v7712 + v7704)
  t182 = (v7670 * v7603)
  t183 = (v7714 + v7722)
  t184 = (v7762 ^ v7760)
  t185 = (v7764 * v7760)
  t186 = (v7775 >> 0x3c)
  t187 = (v7784 >> 0x20)
  t188 = (v7786 >> (zext<64>(extract<7:0>(v7777)) & 0x3f))
  t189 = (v7802 ^ v7800)
  t190 = (v7804 * v7800)
  t191 = (v7815 >> 0x3c)
  t192 = (v7824 >> 0x20)
  t193 = (v7826 >> (zext<64>(extract<7:0>(v7817)) & 0x3f))
  t194 = (v7793 ^ v7771)
  t195 = (v7840 * v7760)
  t196 = (v7833 ^ v7811)
  t197 = (v7851 * v7800)
  t198 = (v7847 ^ v7858)
  t199 = (v7869 ^ v7421)
  t200 = (v7871 * v7421)
  t201 = (v7882 >> 0x3c)
  t202 = (v7891 >> 0x20)
  t203 = (v7893 >> (zext<64>(extract<7:0>(v7884)) & 0x3f))
  t204 = (v7907 + v7862)
  t205 = (v7900 ^ v7878)
  t206 = (v7917 * v7421)
  t207 = (v7924 ^ v7858)
  t208 = (v7935 ^ v7928)
  t209 = (v7946 ^ v7944)
  t210 = (v7959 * v7944)
  t211 = (v7970 >> 0x3c)
  t212 = (v7979 >> 0x20)
  t213 = (v7981 >> (zext<64>(extract<7:0>(v7972)) & 0x3f))
  t214 = (v7988 ^ v7966)
  t215 = (v7995 * v7944)
  t216 = (v8002 ^ v7858)
  t217 = (v8013 ^ v8006)
  t218 = (v7640 * v7726)
  t219 = (v8015 | v7937)
  t220 = concat(0x0, ((v8049 == 1) ? 0x1 : 0x0))
  t221 = (v8055 ^ v8053)
  t222 = (v8057 * v8053)
  t223 = (v8068 >> 0x3c)
  t224 = (v8077 >> 0x20)
  t225 = (v8079 >> (zext<64>(extract<7:0>(v8070)) & 0x3f))
  t226 = (v8086 ^ v8064)
  t227 = (v8093 * v8053)
  t228 = (v8100 ^ v7858)
  t229 = concat(0x0, ((v8119 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8125)
  t231 = (v7909 * v8126)
  t232 = concat(0x0, (((~(v8173) & ~(v8177)) == 1) ? 0x1 : 0x0))
  t233 = (v8187 ^ v8185)
  t234 = (v8189 * v8185)
  t235 = (v8200 >> 0x3c)
  t236 = (v8209 >> 0x20)
  t237 = (v8211 >> (zext<64>(extract<7:0>(v8202)) & 0x3f))
  t238 = (v8227 ^ v8225)
  t239 = (v8229 * v8225)
  t240 = (v8240 >> 0x3c)
  t241 = (v8249 >> 0x20)
  t242 = (v8251 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t243 = (v8218 ^ v8196)
  t244 = (v8265 * v8185)
  t245 = (v8258 ^ v8236)
  t246 = (v8276 * v8225)
  t247 = (v8283 ^ v8272)
  t248 = (v8294 ^ v8287)
  t249 = (v8307 ^ v8303)
  t250 = (v8309 * v8303)
  t251 = (v8320 >> 0x3c)
  t252 = (v8329 >> 0x20)
  t253 = (v8331 >> (zext<64>(extract<7:0>(v8322)) & 0x3f))
  t254 = (v8338 ^ v8316)
  t255 = (v8345 * v8303)
  t256 = (v8352 ^ v8272)
  t257 = (v8363 ^ v8356)
  t258 = zext<?>(v8372)
  t259 = zext<?>(v8375)
  t260 = zext<?>(v8384)
  t261 = (v8398 - v8144)
  t262 = (v8400 * v8385)
  t263 = (v8365 | v8296)
  t264 = concat(extract<63:8>(v8296), ((v8417 == 1) ? 0x1 : 0x0))
  t265 = (v8434 ^ v8432)
  t266 = (v8449 * v8432)
  t267 = (v8460 >> 0x3c)
  t268 = (v8469 >> 0x20)
  t269 = (v8471 >> (zext<64>(extract<7:0>(v8462)) & 0x3f))
  t270 = (v8478 ^ v8456)
  t271 = (v8485 * v8432)
  t272 = concat(0x0, ((((~(v8173) & ~(v8177)) == 1) ? 0x1 : 0x0) & ((v8417 == 1) ? 0x1 : 0x0)))
  t273 = (v8492 ^ v8272)
  t274 = (v8510 ^ v8503)
  t275 = concat(0x0, ((v8517 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v8535)
  t277 = zext<?>(v8538)
  t278 = (v8561 ^ v8559)
  t279 = (v8563 * v8559)
  t280 = (v8574 >> 0x3c)
  t281 = (v8583 >> 0x20)
  t282 = (v8585 >> (zext<64>(extract<7:0>(v8576)) & 0x3f))
  t283 = (v8592 ^ v8570)
  t284 = (v8599 * v8559)
  t285 = (v8606 ^ v8272)
  t286 = (v8408 + v8144)
  t287 = (v8610 - v8617)
  t288 = (v8633 + v8625)
  t289 = (v8635 * v8546)
  t290 = (v8643 + v8617)
  t291 = zext<?>(v8916)
  t292 = concat(extract<63:8>(v8917), (extract<7:0>(v7105) ^ 0x1))
  t293 = zext<?>(v8932)
  t294 = concat(extract<63:8>(v8933), ((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7105)))
  t295 = (v8953 - v8647)
  t296 = zext<?>(v8966)
  t297 = (v8957 * v8967)
  t298 = zext<?>(v8997)
  t299 = zext<?>(v9005)
  t300 = zext<?>(v9013)
  t301 = (v9101 - v8955)
  t302 = (v9103 - v8980)
  t303 = (v9178 + v9124)
  t304 = (v9180 * v9021)
  t305 = (v8980 + v9333)
  t306 = (v9337 + v9111)
  t307 = zext<?>(v9347)
  t308 = concat(extract<63:8>(v9348), (extract<7:0>(v7105) & (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)))
  t309 = (v9359 - v9339)
  t310 = (v9339 + v9369)
  t311 = zext<?>(v9391)
  t312 = (v9361 * v9392)
  t313 = (v9382 + v9405)
  t314 = concat(extract<63:8>(v8503), 0x0)
  t315 = (v9665 - v8955)
  t316 = (v9672 - v8980)
  t317 = (v9680 - v9333)
  t318 = (v9688 - v9405)
  t319 = (v9704 + v9696)
  t320 = (v9750 & v9752)
  t321 = (v9754 + v9754)
  t322 = (v9752 + v9769)
  t323 = (v9771 - v9761)
  t324 = (v9773 & v9783)
  t325 = (v9792 >> 0x24)
  t326 = (v9801 >> 0x23)
  t327 = zext<?>(v9810)
  t328 = zext<?>(v9826)
  t329 = (v9775 & v9783)
  t330 = zext<?>(v9850)
  t331 = zext<?>(v9859)
  t332 = (v9860 << 0x24)
  t333 = (v9868 | v9835)
  t334 = zext<?>(v9883)
  t335 = zext<?>(v9888)
  t336 = (v9889 | v7124)
  t337 = (v9903 - v9875)
  t338 = (v9896 | v9014)
  t339 = (v9905 * v9913)
  t340 = zext<?>(v9944)
  t341 = zext<?>(v9947)
  t342 = zext<?>(v9955)
  t343 = zext<?>(v9964)
  t344 = zext<?>(v9969)
  t345 = zext<?>(v9977)
  t346 = zext<?>(v9986)
  t347 = zext<?>(v9995)
  t348 = zext<?>(v10004)
  t349 = (v10012 >> 0x1e)
  t350 = (v10021 >> 0x1d)
  t351 = zext<?>(v10030)
  t352 = concat(0x0, ((v10047 == 1) ? 0x1 : 0x0))
  t353 = concat(0x0, (((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v10072)
  t355 = zext<?>(v10083)
  t356 = zext<?>(v10088)
  t357 = zext<?>(v10096)
  t358 = zext<?>(v10105)
  t359 = zext<?>(v10114)
  t360 = (v10106 << 0x1e)
  t361 = (v10005 | v10122)
  t362 = (v9752 >> 0x3c)
  t363 = concat(extract<63:8>(v10122), ((v10148 == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0)))
  t365 = concat(extract<63:8>(v10073), ((v10161 == 1) ? 0x1 : 0x0))
  t366 = concat(extract<63:8>(v10073), (((v10161 == 1) ? 0x1 : 0x0) | (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0))))
  t367 = concat(extract<63:8>(v10122), (((~(v10178) & ~(v10182)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v10186)
  t369 = zext<?>(v10194)
  t370 = concat(extract<63:8>(v10089), ((v10208 == 1) ? 0x1 : 0x0))
  t371 = concat(extract<63:8>(v10073), ((((v10161 == 1) ? 0x1 : 0x0) | (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10136)))
  t372 = concat(0x0, ((((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0) & ((v10208 == 1) ? 0x1 : 0x0)))
  t373 = concat(0x0, (((((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0) & ((v10208 == 1) ? 0x1 : 0x0)) | (((~(v10178) & ~(v10182)) == 1) ? 0x1 : 0x0)))
  t374 = concat(extract<63:8>(v10073), (((((v10161 == 1) ? 0x1 : 0x0) | (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10136)) - (((((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0) & ((v10208 == 1) ? 0x1 : 0x0)) | (((~(v10178) & ~(v10182)) == 1) ? 0x1 : 0x0))))
  t375 = (v10242 & v10129)
  t376 = concat(extract<63:8>(v10073), ((((((v10161 == 1) ? 0x1 : 0x0) | (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10136)) - (((((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0) & ((v10208 == 1) ? 0x1 : 0x0)) | (((~(v10178) & ~(v10182)) == 1) ? 0x1 : 0x0))) + 0x8))
  t377 = zext<?>(v10260)
  t378 = (v10261 << 0x3c)
  t379 = (v10244 - v9875)
  t380 = (v10270 + v10263)
  t381 = (v10278 - v10286)
  t382 = (v10286 + v9875)
  t383 = (v10288 * v9935)
  t384 = (v10304 + v10296)
  t385 = (v10316 ^ v7105)
  t386 = (v10325 + v10318)
  t387 = (v10327 & v9518)
  t388 = (v10335 - v10342)
  t389 = (v10344 * v9935)
  t390 = (v10352 + v10342)
  t391 = (v10374 | v8126)
  t392 = (v10376 | v10383)
  t393 = (v10385 | v9014)
  t394 = (v10392 | v10399)
  t395 = (v10456 - v9531)
  t396 = concat(0xa675f9b5c0f859, ((v8152 == 1) ? 0x1 : 0x0))
  t397 = concat(extract<63:8>(v9884), (v9882 | ((v8152 == 1) ? 0x1 : 0x0)))
  t398 = (v10475 | v8412)
  t399 = concat(extract<63:8>(v10308), ((v10482 == 0) ? 0x1 : 0x0))
  t400 = concat(extract<63:8>(v10308), (((v10482 == 0) ? 0x1 : 0x0) | ((v8152 == 1) ? 0x1 : 0x0)))
  t401 = concat(extract<63:8>(v10308), ((((v10482 == 0) ? 0x1 : 0x0) | ((v8152 == 1) ? 0x1 : 0x0)) & (v9882 | ((v8152 == 1) ? 0x1 : 0x0))))
  t402 = (v10548 | v10383)
  t403 = (v10559 * v10567)
  t404 = (v10573 + v10569)
  t405 = (v10575 * v10550)
  t406 = (v10569 - v10583)
  t407 = (v10595 + v10587)
  t408 = (v10597 * v10605)
  t409 = (v10605 | v10611)
  t410 = zext<?>(v10621)
  t411 = (v10613 | v10622)
  t412 = (v10624 | v9935)
  t413 = (v10631 * v10458)
  t414 = (v10638 + v9531)
  t415 = (v10661 ^ v10663)
  t416 = concat(extract<63:8>(v10663), (extract<7:0>(v10663) ^ 0x1a))
  t417 = concat(extract<63:8>(v10663), ((extract<7:0>(v10663) ^ 0x1a) + 0x34))
  t418 = (v10689 >> (zext<64>(((extract<7:0>(v10663) ^ 0x1a) + 0x34)) & 0x3f))
  t419 = (v10698 - v10665)
  t420 = (v10708 + v10700)
  t421 = (v10700 + v10691)
  t422 = (v10691 - v10687)
  t423 = (v10726 * v9935)
  t424 = (v10710 * v9913)
  t425 = (v10718 - v10738)
  t426 = (v10742 * v9935)
  t427 = (v9935 | v9913)
  t428 = (v10761 - v9875)
  t429 = (v10754 * v10763)
  t430 = (v10771 + v9875)
  t431 = (v10734 + v10687)
  t432 = (v10738 + v10665)
  t433 = (v10821 + v10813)
  t434 = (v10823 + v10750)
  t435 = (v10850 + v10852)
  t436 = (v10854 + v9083)
  t437 = (v10862 * v10611)
  t438 = (v10874 + v10870)
  t439 = (v10895 + v10852)
  t440 = (v10587 - v10607)
  t441 = (v10924 + v10916)
  t442 = (v10926 * v10611)
  t443 = (v10940 * v10938)
  t444 = (v10916 - v10934)
  t445 = (v10938 + v10946)
  t446 = (v10954 * v9392)
  t447 = (v10946 - v10962)
  t448 = (v10974 + v10966)
  t449 = (v10942 + v7691)
  t450 = (v10988 + v10583)
  t451 = (v10996 + v10607)
  t452 = (v11004 + v10934)
  t453 = (v11012 + v10962)
  t454 = (v11036 + v11028)
  t455 = (v11038 + v9731)
  t456 = (v11162 * v11160)
  t457 = (v11168 >> 0x20)
  t458 = (v11177 >> 0x3c)
  t459 = (v11170 >> (zext<64>(extract<7:0>(v11179)) & 0x3f))
  t460 = (v11186 ^ v11164)
  t461 = (v11193 * v11160)
  t462 = (v11200 ^ v11158)
  t463 = (v11136 << 0x3b)
  t464 = (v11211 | v11086)
  t465 = (v11225 * v11204)
  t466 = (v11231 ^ v11158)
  t467 = (v11233 ^ v11227)
  t468 = (v11247 * v11204)
  t469 = (v11253 - v11249)
  t470 = extract<63:56>(v2048)
  t471 = extract<55:48>(v2048)
  t472 = extract<47:40>(v2048)
  t473 = extract<39:32>(v2048)
  t474 = extract<31:24>(v2048)
  t475 = extract<23:16>(v2048)
  t476 = extract<15:8>(v2048)
  t477 = extract<63:56>(v2050)
  t478 = extract<55:48>(v2050)
  t479 = extract<47:40>(v2050)
  t480 = extract<39:32>(v2050)
  t481 = extract<31:24>(v2050)
  t482 = extract<23:16>(v2050)
  t483 = extract<15:8>(v2050)
  t484 = extract<63:56>(v2054)
  t485 = extract<55:48>(v2054)
  t486 = extract<47:40>(v2054)
  t487 = extract<39:32>(v2054)
  t488 = extract<31:24>(v2054)
  t489 = extract<23:16>(v2054)
  t490 = extract<15:8>(v2054)
  t491 = extract<63:56>(v2058)
  t492 = extract<55:48>(v2058)
  t493 = extract<47:40>(v2058)
  t494 = extract<39:32>(v2058)
  t495 = extract<31:24>(v2058)
  t496 = extract<23:16>(v2058)
  t497 = extract<15:8>(v2058)
  t498 = extract<63:56>(v2056)
  t499 = extract<55:48>(v2056)
  t500 = extract<47:40>(v2056)
  t501 = extract<39:32>(v2056)
  t502 = extract<31:24>(v2056)
  t503 = extract<23:16>(v2056)
  t504 = extract<15:8>(v2056)
  t505 = extract<63:56>(v2051)
  t506 = extract<55:48>(v2051)
  t507 = extract<47:40>(v2051)
  t508 = extract<39:32>(v2051)
  t509 = extract<31:24>(v2051)
  t510 = extract<23:16>(v2051)
  t511 = extract<15:8>(v2051)
  t512 = extract<63:56>(v2053)
  t513 = extract<55:48>(v2053)
  t514 = extract<47:40>(v2053)
  t515 = extract<39:32>(v2053)
  t516 = extract<31:24>(v2053)
  t517 = extract<23:16>(v2053)
  t518 = extract<15:8>(v2053)
  t519 = extract<63:56>(v2055)
  t520 = extract<55:48>(v2055)
  t521 = extract<47:40>(v2055)
  t522 = extract<39:32>(v2055)
  t523 = extract<31:24>(v2055)
  t524 = extract<23:16>(v2055)
  t525 = extract<15:8>(v2055)
  t526 = extract<63:56>(v2057)
  t527 = extract<55:48>(v2057)
  t528 = extract<47:40>(v2057)
  t529 = extract<39:32>(v2057)
  t530 = extract<31:24>(v2057)
  t531 = extract<23:16>(v2057)
  t532 = extract<15:8>(v2057)
  t533 = extract<63:56>(v2403)
  t534 = extract<55:48>(v2403)
  t535 = extract<47:40>(v2403)
  t536 = extract<39:32>(v2403)
  t537 = extract<31:24>(v2403)
  t538 = extract<23:16>(v2403)
  t539 = extract<15:8>(v2403)
  t540 = extract<63:56>(v2059)
  t541 = extract<55:48>(v2059)
  t542 = extract<47:40>(v2059)
  t543 = extract<39:32>(v2059)
  t544 = extract<31:24>(v2059)
  t545 = extract<23:16>(v2059)
  t546 = extract<15:8>(v2059)
  t547 = extract<63:56>(v2049)
  t548 = extract<55:48>(v2049)
  t549 = extract<47:40>(v2049)
  t550 = extract<39:32>(v2049)
  t551 = extract<31:24>(v2049)
  t552 = extract<23:16>(v2049)
  t553 = extract<15:8>(v2049)
  t554 = extract<63:56>(v3087)
  t555 = extract<55:48>(v3087)
  t556 = extract<47:40>(v3087)
  t557 = extract<39:32>(v3087)
  t558 = extract<31:24>(v3087)
  t559 = extract<23:16>(v3087)
  t560 = extract<15:8>(v3087)
  t561 = extract<63:56>(v3376)
  t562 = extract<55:48>(v3376)
  t563 = extract<47:40>(v3376)
  t564 = extract<39:32>(v3376)
  t565 = extract<31:24>(v3376)
  t566 = extract<23:16>(v3376)
  t567 = extract<15:8>(v3376)
  t568 = extract<63:56>(v3389)
  t569 = extract<55:48>(v3389)
  t570 = extract<47:40>(v3389)
  t571 = extract<39:32>(v3389)
  t572 = extract<31:24>(v3389)
  t573 = extract<23:16>(v3389)
  t574 = extract<15:8>(v3389)
  t575 = extract<63:56>(v3417)
  t576 = extract<55:48>(v3417)
  t577 = extract<47:40>(v3417)
  t578 = extract<39:32>(v3417)
  t579 = extract<31:24>(v3417)
  t580 = extract<23:16>(v3417)
  t581 = extract<15:8>(v3417)
  t582 = extract<63:56>(v3430)
  t583 = extract<55:48>(v3430)
  t584 = extract<47:40>(v3430)
  t585 = extract<39:32>(v3430)
  t586 = extract<31:24>(v3430)
  t587 = extract<23:16>(v3430)
  t588 = extract<15:8>(v3430)
  t589 = extract<63:56>(v3443)
  t590 = extract<55:48>(v3443)
  t591 = extract<47:40>(v3443)
  t592 = extract<39:32>(v3443)
  t593 = extract<31:24>(v3443)
  t594 = extract<23:16>(v3443)
  t595 = extract<15:8>(v3443)
  t596 = extract<63:56>(v3880)
  t597 = extract<55:48>(v3880)
  t598 = extract<47:40>(v3880)
  t599 = extract<39:32>(v3880)
  t600 = extract<31:24>(v3880)
  t601 = extract<23:16>(v3880)
  t602 = extract<15:8>(v3880)
  t603 = extract<63:56>(v3899)
  t604 = extract<55:48>(v3899)
  t605 = extract<47:40>(v3899)
  t606 = extract<39:32>(v3899)
  t607 = extract<31:24>(v3899)
  t608 = extract<23:16>(v3899)
  t609 = extract<15:8>(v3899)
  t610 = (v4711 - v4718)
  t611 = (0x1 & ((v4649 == 1) ? 0x1 : 0x0))
  t612 = zext<?>(v4788)
  t613 = (extract<31:0>(v4786) & v4789)
  t614 = extract<63:56>(v4793)
  t615 = extract<55:48>(v4793)
  t616 = extract<47:40>(v4793)
  t617 = extract<39:32>(v4793)
  t618 = extract<31:24>(v4792)
  t619 = extract<23:16>(v4792)
  t620 = extract<15:8>(v4792)
  t621 = extract<63:56>(v4864)
  t622 = extract<55:48>(v4864)
  t623 = extract<47:40>(v4864)
  t624 = extract<39:32>(v4864)
  t625 = extract<31:24>(v4864)
  t626 = extract<23:16>(v4864)
  t627 = extract<15:8>(v4864)
  t628 = extract<31:0>(v5588)
  t629 = (v5704 - v5711)
  t630 = extract<63:56>(v5873)
  t631 = extract<55:48>(v5873)
  t632 = extract<47:40>(v5873)
  t633 = extract<39:32>(v5873)
  t634 = extract<31:24>(v5873)
  t635 = extract<23:16>(v5873)
  t636 = extract<15:8>(v5873)
  t637 = extract<63:56>(v5881)
  t638 = extract<55:48>(v5881)
  t639 = extract<47:40>(v5881)
  t640 = extract<39:32>(v5881)
  t641 = extract<31:24>(v5881)
  t642 = extract<23:16>(v5881)
  t643 = extract<15:8>(v5881)
  t644 = extract<63:56>(v5951)
  t645 = extract<55:48>(v5951)
  t646 = extract<47:40>(v5951)
  t647 = extract<39:32>(v5951)
  t648 = extract<31:24>(v5951)
  t649 = extract<23:16>(v5951)
  t650 = extract<15:8>(v5951)
  t651 = extract<63:56>(v6078)
  t652 = extract<55:48>(v6078)
  t653 = extract<47:40>(v6078)
  t654 = extract<39:32>(v6078)
  t655 = extract<31:24>(v6078)
  t656 = extract<23:16>(v6078)
  t657 = extract<15:8>(v6078)
  t658 = extract<63:56>(v6111)
  t659 = extract<55:48>(v6111)
  t660 = extract<47:40>(v6111)
  t661 = extract<39:32>(v6111)
  t662 = extract<31:24>(v6111)
  t663 = extract<23:16>(v6111)
  t664 = extract<15:8>(v6111)
  t665 = (extract<31:0>(v6329) * 0x8ee11dbf)
  t666 = extract<63:56>(v6549)
  t667 = extract<55:48>(v6549)
  t668 = extract<47:40>(v6549)
  t669 = extract<39:32>(v6549)
  t670 = extract<31:24>(v6549)
  t671 = extract<23:16>(v6549)
  t672 = extract<15:8>(v6549)
  t673 = extract<63:56>(v6584)
  t674 = extract<55:48>(v6584)
  t675 = extract<47:40>(v6584)
  t676 = extract<39:32>(v6584)
  t677 = extract<31:24>(v6584)
  t678 = extract<23:16>(v6584)
  t679 = extract<15:8>(v6584)
  t680 = extract<63:56>(v6646)
  t681 = extract<55:48>(v6646)
  t682 = extract<47:40>(v6646)
  t683 = extract<39:32>(v6646)
  t684 = extract<31:24>(v6646)
  t685 = extract<23:16>(v6646)
  t686 = extract<15:8>(v6646)
  t687 = extract<63:56>(v6759)
  t688 = extract<55:48>(v6759)
  t689 = extract<47:40>(v6759)
  t690 = extract<39:32>(v6759)
  t691 = extract<31:24>(v6759)
  t692 = extract<23:16>(v6759)
  t693 = extract<15:8>(v6759)
  t694 = extract<63:56>(v6851)
  t695 = extract<55:48>(v6851)
  t696 = extract<47:40>(v6851)
  t697 = extract<39:32>(v6851)
  t698 = extract<31:24>(v6851)
  t699 = extract<23:16>(v6851)
  t700 = extract<15:8>(v6851)
  t701 = extract<63:56>(v7063)
  t702 = extract<55:48>(v7063)
  t703 = extract<47:40>(v7063)
  t704 = extract<39:32>(v7063)
  t705 = extract<31:24>(v7063)
  t706 = extract<23:16>(v7063)
  t707 = extract<15:8>(v7063)
  t708 = (v7105 - v7107)
  t709 = (v7105 - v7137)
  t710 = extract<63:56>(v7567)
  t711 = extract<55:48>(v7567)
  t712 = extract<47:40>(v7567)
  t713 = extract<39:32>(v7567)
  t714 = extract<31:24>(v7567)
  t715 = extract<23:16>(v7567)
  t716 = extract<15:8>(v7567)
  t717 = (v7105 - v7586)
  t718 = extract<63:56>(v7739)
  t719 = extract<55:48>(v7739)
  t720 = extract<47:40>(v7739)
  t721 = extract<39:32>(v7739)
  t722 = extract<31:24>(v7739)
  t723 = extract<23:16>(v7739)
  t724 = extract<15:8>(v7739)
  t725 = extract<63:56>(v7758)
  t726 = extract<55:48>(v7758)
  t727 = extract<47:40>(v7758)
  t728 = extract<39:32>(v7758)
  t729 = extract<31:24>(v7758)
  t730 = extract<23:16>(v7758)
  t731 = extract<15:8>(v7758)
  t732 = extract<63:56>(v8022)
  t733 = extract<55:48>(v8022)
  t734 = extract<47:40>(v8022)
  t735 = extract<39:32>(v8022)
  t736 = extract<31:24>(v8022)
  t737 = extract<23:16>(v8022)
  t738 = extract<15:8>(v8022)
  t739 = (v8104 - v8111)
  t740 = (extract<31:0>(v8123) & extract<31:0>(v8051))
  t741 = extract<63:56>(v8126)
  t742 = extract<55:48>(v8126)
  t743 = extract<47:40>(v8126)
  t744 = extract<39:32>(v8126)
  t745 = extract<31:24>(v8125)
  t746 = extract<23:16>(v8125)
  t747 = extract<15:8>(v8125)
  t748 = (v7105 - v8148)
  t749 = ((v8152 == 1) ? 0x1 : 0x0)
  t750 = (v7105 - v8162)
  t751 = extract<31:0>(v7105)
  t752 = (v8372 & extract<31:0>(v8179))
  t753 = extract<7:0>(v8375)
  t754 = zext<?>(v8383)
  t755 = extract<63:56>(v8385)
  t756 = extract<55:48>(v8385)
  t757 = extract<47:40>(v8385)
  t758 = extract<39:32>(v8385)
  t759 = extract<31:24>(v8384)
  t760 = extract<23:16>(v8384)
  t761 = extract<15:8>(v8384)
  t762 = extract<63:56>(v8412)
  t763 = extract<55:48>(v8412)
  t764 = extract<47:40>(v8412)
  t765 = extract<39:32>(v8412)
  t766 = extract<31:24>(v8412)
  t767 = extract<23:16>(v8412)
  t768 = extract<15:8>(v8412)
  t769 = extract<63:56>(v8305)
  t770 = extract<55:48>(v8305)
  t771 = extract<47:40>(v8305)
  t772 = extract<39:32>(v8305)
  t773 = extract<31:24>(v8305)
  t774 = extract<23:16>(v8305)
  t775 = extract<15:8>(v8305)
  t776 = extract<63:56>(v8512)
  t777 = extract<55:48>(v8512)
  t778 = extract<47:40>(v8512)
  t779 = extract<39:32>(v8512)
  t780 = extract<31:24>(v8512)
  t781 = extract<23:16>(v8512)
  t782 = extract<15:8>(v8512)
  t783 = ((((~(v8173) & ~(v8177)) == 1) ? 0x1 : 0x0) & ((v8417 == 1) ? 0x1 : 0x0))
  t784 = zext<?>(v8534)
  t785 = (extract<31:0>(v8532) & v8535)
  t786 = extract<63:56>(v8539)
  t787 = extract<55:48>(v8539)
  t788 = extract<47:40>(v8539)
  t789 = extract<39:32>(v8539)
  t790 = extract<31:24>(v8538)
  t791 = extract<23:16>(v8538)
  t792 = extract<15:8>(v8538)
  t793 = (extract<7:0>(v7105) ^ 0x1)
  t794 = extract<31:0>(v8930)
  t795 = extract<63:56>(v7105)
  t796 = extract<55:48>(v7105)
  t797 = extract<47:40>(v7105)
  t798 = extract<39:32>(v7105)
  t799 = extract<31:24>(v7105)
  t800 = extract<23:16>(v7105)
  t801 = extract<15:8>(v7105)
  t802 = ((((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7105))
  t803 = zext<?>(v8965)
  t804 = extract<63:56>(v8967)
  t805 = extract<55:48>(v8967)
  t806 = extract<47:40>(v8967)
  t807 = extract<39:32>(v8967)
  t808 = extract<31:24>(v8966)
  t809 = extract<23:16>(v8966)
  t810 = extract<15:8>(v8966)
  t811 = (extract<31:0>(v8995) & 0x1)
  t812 = (v8997 & 0x1)
  t813 = (0x1 & v9005)
  t814 = extract<63:56>(v9014)
  t815 = extract<55:48>(v9014)
  t816 = extract<47:40>(v9014)
  t817 = extract<39:32>(v9014)
  t818 = extract<31:24>(v9013)
  t819 = extract<23:16>(v9013)
  t820 = extract<15:8>(v9013)
  t821 = extract<63:56>(v8955)
  t822 = extract<55:48>(v8955)
  t823 = extract<47:40>(v8955)
  t824 = extract<39:32>(v8955)
  t825 = extract<31:24>(v8955)
  t826 = extract<23:16>(v8955)
  t827 = extract<15:8>(v8955)
  t828 = extract<63:56>(v9369)
  t829 = extract<55:48>(v9369)
  t830 = extract<47:40>(v9369)
  t831 = extract<39:32>(v9369)
  t832 = extract<31:24>(v9369)
  t833 = extract<23:16>(v9369)
  t834 = extract<15:8>(v9369)
  t835 = (extract<7:0>(v7105) & (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0))
  t836 = zext<?>(v9390)
  t837 = extract<63:56>(v9392)
  t838 = extract<55:48>(v9392)
  t839 = extract<47:40>(v9392)
  t840 = extract<39:32>(v9392)
  t841 = extract<31:24>(v9391)
  t842 = extract<23:16>(v9391)
  t843 = extract<15:8>(v9391)
  t844 = extract<63:56>(v9466)
  t845 = extract<55:48>(v9466)
  t846 = extract<47:40>(v9466)
  t847 = extract<39:32>(v9466)
  t848 = extract<31:24>(v9466)
  t849 = extract<23:16>(v9466)
  t850 = extract<15:8>(v9466)
  t851 = extract<63:56>(v9479)
  t852 = extract<55:48>(v9479)
  t853 = extract<47:40>(v9479)
  t854 = extract<39:32>(v9479)
  t855 = extract<31:24>(v9479)
  t856 = extract<23:16>(v9479)
  t857 = extract<15:8>(v9479)
  t858 = extract<63:56>(v9492)
  t859 = extract<55:48>(v9492)
  t860 = extract<47:40>(v9492)
  t861 = extract<39:32>(v9492)
  t862 = extract<31:24>(v9492)
  t863 = extract<23:16>(v9492)
  t864 = extract<15:8>(v9492)
  t865 = extract<63:56>(v9505)
  t866 = extract<55:48>(v9505)
  t867 = extract<47:40>(v9505)
  t868 = extract<39:32>(v9505)
  t869 = extract<31:24>(v9505)
  t870 = extract<23:16>(v9505)
  t871 = extract<15:8>(v9505)
  t872 = extract<63:56>(v9518)
  t873 = extract<55:48>(v9518)
  t874 = extract<47:40>(v9518)
  t875 = extract<39:32>(v9518)
  t876 = extract<31:24>(v9518)
  t877 = extract<23:16>(v9518)
  t878 = extract<15:8>(v9518)
  t879 = extract<63:56>(v9531)
  t880 = extract<55:48>(v9531)
  t881 = extract<47:40>(v9531)
  t882 = extract<39:32>(v9531)
  t883 = extract<31:24>(v9531)
  t884 = extract<23:16>(v9531)
  t885 = extract<15:8>(v9531)
  t886 = extract<63:56>(v9546)
  t887 = extract<55:48>(v9546)
  t888 = extract<47:40>(v9546)
  t889 = extract<39:32>(v9546)
  t890 = extract<31:24>(v9546)
  t891 = extract<23:16>(v9546)
  t892 = extract<15:8>(v9546)
  t893 = extract<63:56>(v9731)
  t894 = extract<55:48>(v9731)
  t895 = extract<47:40>(v9731)
  t896 = extract<39:32>(v9731)
  t897 = extract<31:24>(v9731)
  t898 = extract<23:16>(v9731)
  t899 = extract<15:8>(v9731)
  t900 = (extract<31:0>(v9803) & 0xa5dc75b)
  t901 = (v9785 - v9769)
  t902 = (extract<31:0>(v9794) + zext<?>(v9820))
  t903 = (v9785 - v9835)
  t904 = (v9826 - (v9810 + zext<?>(v9844)))
  t905 = (v9850 + 0x52ee3ad)
  t906 = zext<?>(v9882)
  t907 = (v9883 & 0x1)
  t908 = extract<63:56>(v9920)
  t909 = extract<55:48>(v9920)
  t910 = extract<47:40>(v9920)
  t911 = extract<39:32>(v9920)
  t912 = extract<31:24>(v9920)
  t913 = extract<23:16>(v9920)
  t914 = extract<15:8>(v9920)
  t915 = extract<31:0>(v9752)
  t916 = (v9944 & 0x42ecbeb)
  t917 = (v9947 + v9947)
  t918 = extract<31:0>((v9752 + v9942))
  t919 = (v9964 & 0x3fffffff)
  t920 = -(v9955)
  t921 = (v9977 + extract<31:0>(v9752))
  t922 = (v9986 + 0x42ecbeb)
  t923 = (v9995 & 0x3fffffff)
  t924 = (extract<31:0>(v10023) & 0x1ceff830)
  t925 = (v9969 - 0x42ecbeb)
  t926 = (v10004 - v9969)
  t927 = (extract<31:0>(v10014) + extract<31:0>(v10053))
  t928 = extract<31:0>((v10073 + v10081))
  t929 = (v10083 & 0x3fffffff)
  t930 = (v10083 - v10030)
  t931 = (v10096 - extract<31:0>(v10070))
  t932 = (0x3fffffff & v10105)
  t933 = (v10072 & 0x3fffffff)
  t934 = (v10088 - 0xe77fc18)
  t935 = (v10114 - v10088)
  t936 = (v10030 | extract<31:0>(v10070))
  t937 = -(v10186)
  t938 = (v10194 & 0x3fffffff)
  t939 = ((((((v10161 == 1) ? 0x1 : 0x0) | (((v10047 == 1) ? 0x1 : 0x0) & ((v10148 == 1) ? 0x1 : 0x0))) + extract<7:0>(v10136)) - (((((~(v10064) & ~(v10068)) == 1) ? 0x1 : 0x0) & ((v10208 == 1) ? 0x1 : 0x0)) | (((~(v10178) & ~(v10182)) == 1) ? 0x1 : 0x0))) + 0x8)
  t940 = zext<?>(v10259)
  t941 = extract<63:56>(v10486)
  t942 = extract<55:48>(v10486)
  t943 = extract<47:40>(v10486)
  t944 = extract<39:32>(v10486)
  t945 = extract<31:24>(v10486)
  t946 = extract<23:16>(v10486)
  t947 = extract<15:8>(v10486)
  t948 = extract<63:56>(v10308)
  t949 = extract<55:48>(v10308)
  t950 = extract<47:40>(v10308)
  t951 = extract<39:32>(v10308)
  t952 = extract<31:24>(v10308)
  t953 = extract<23:16>(v10308)
  t954 = extract<15:8>(v10308)
  t955 = extract<63:56>(v10356)
  t956 = extract<55:48>(v10356)
  t957 = extract<47:40>(v10356)
  t958 = extract<39:32>(v10356)
  t959 = extract<31:24>(v10356)
  t960 = extract<23:16>(v10356)
  t961 = extract<15:8>(v10356)
  t962 = ((((v10482 == 0) ? 0x1 : 0x0) | ((v8152 == 1) ? 0x1 : 0x0)) & (v9882 | ((v8152 == 1) ? 0x1 : 0x0)))
  t963 = zext<?>(v10620)
  t964 = extract<63:56>(v10642)
  t965 = extract<55:48>(v10642)
  t966 = extract<47:40>(v10642)
  t967 = extract<39:32>(v10642)
  t968 = extract<31:24>(v10642)
  t969 = extract<23:16>(v10642)
  t970 = extract<15:8>(v10642)
  t971 = extract<63:56>(v10775)
  t972 = extract<55:48>(v10775)
  t973 = extract<47:40>(v10775)
  t974 = extract<39:32>(v10775)
  t975 = extract<31:24>(v10775)
  t976 = extract<23:16>(v10775)
  t977 = extract<15:8>(v10775)
  t978 = extract<63:56>(v10794)
  t979 = extract<55:48>(v10794)
  t980 = extract<47:40>(v10794)
  t981 = extract<39:32>(v10794)
  t982 = extract<31:24>(v10794)
  t983 = extract<23:16>(v10794)
  t984 = extract<15:8>(v10794)
  t985 = extract<63:56>(v10831)
  t986 = extract<55:48>(v10831)
  t987 = extract<47:40>(v10831)
  t988 = extract<39:32>(v10831)
  t989 = extract<31:24>(v10831)
  t990 = extract<23:16>(v10831)
  t991 = extract<15:8>(v10831)
  t992 = extract<63:56>(v10876)
  t993 = extract<55:48>(v10876)
  t994 = extract<47:40>(v10876)
  t995 = extract<39:32>(v10876)
  t996 = extract<31:24>(v10876)
  t997 = extract<23:16>(v10876)
  t998 = extract<15:8>(v10876)
  t999 = extract<63:56>(v10897)
  t1000 = extract<55:48>(v10897)
  t1001 = extract<47:40>(v10897)
  t1002 = extract<39:32>(v10897)
  t1003 = extract<31:24>(v10897)
  t1004 = extract<23:16>(v10897)
  t1005 = extract<15:8>(v10897)
  t1006 = extract<7:0>(v11249)
  t1007 = (0x2 * extract<7:0>(v11249))
  t1008 = (0x3 * extract<7:0>(v11249))
  t1009 = (0x4 * extract<7:0>(v11249))
  t1010 = (0x5 * extract<7:0>(v11249))
  t1011 = (0x6 * extract<7:0>(v11249))
  t1012 = (0x7 * extract<7:0>(v11249))
  t1013 = (0x8 * extract<7:0>(v11249))
  t1014 = (0x9 * extract<7:0>(v11249))
  t1015 = (0xa * extract<7:0>(v11249))
  t1016 = (0xb * extract<7:0>(v11249))
  t1017 = (0xc * extract<7:0>(v11249))
  t1018 = (0xd * extract<7:0>(v11249))
  t1019 = (0xe * extract<7:0>(v11249))
  t1020 = (0xf * extract<7:0>(v11249))
  t1021 = (0x10 * extract<7:0>(v11249))
  t1022 = (0x11 * extract<7:0>(v11249))
  t1023 = (0x12 * extract<7:0>(v11249))
  t1024 = (0x13 * extract<7:0>(v11249))
  t1025 = (0x14 * extract<7:0>(v11249))
  t1026 = (0x15 * extract<7:0>(v11249))
  t1027 = (0x16 * extract<7:0>(v11249))
  t1028 = (0x17 * extract<7:0>(v11249))
  t1029 = (0x18 * extract<7:0>(v11249))
  t1030 = (0x19 * extract<7:0>(v11249))
  t1031 = (0x1a * extract<7:0>(v11249))
  t1032 = (0x1b * extract<7:0>(v11249))
  t1033 = (0x1c * extract<7:0>(v11249))
  t1034 = (0x1d * extract<7:0>(v11249))
  t1035 = (0x1e * extract<7:0>(v11249))
  t1036 = (0x1f * extract<7:0>(v11249))
  t1037 = (0x20 * extract<7:0>(v11249))
  t1038 = (0x21 * extract<7:0>(v11249))
  t1039 = (0x22 * extract<7:0>(v11249))
  t1040 = (0x23 * extract<7:0>(v11249))
  t1041 = (0x24 * extract<7:0>(v11249))
  t1042 = (0x25 * extract<7:0>(v11249))
  t1043 = (0x26 * extract<7:0>(v11249))
  t1044 = (0x27 * extract<7:0>(v11249))
  t1045 = (0x28 * extract<7:0>(v11249))
  t1046 = (0x29 * extract<7:0>(v11249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14121535d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141724b49: mov rbp, rsp
    rbp = v2770;

    // 0x141724b53: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141724b85: mov r11, rsi
    r11 = v2807;

    // 0x141724b88: mov r10, rsi
    r10 = v2807;

    // 0x141724ba3: mov r8, rdx
    r8 = v2877;

    // 0x141724bad: mov r15, r10
    r15 = v2835;

    // 0x141724bdb: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x141724c01: seta bl
    rbx = t1;

    // 0x141724c2a: mov rsi, rax
    rsi = v2958;

    // 0x141724c5c: mov rbx, r13
    rbx = v3073;

    // 0x141724c6c: add rax, qword ptr [r12 + 8]
    rax = t2;

    // 0x141724c78: imul rbx, rax
    rbx = v3077;

    // 0x141724c7c: mov r8, rax
    r8 = v3106;

    // 0x141724c83: mov rax, r10
    rax = v2835;

    // 0x141724cb9: mov r10, r15
    r10 = v2897;

    // 0x141724ce3: imul r13, r8
    r13 = v3255;

    // 0x141724d05: mov rax, r12
    rax = v2673;

    // 0x141724d12: mov r13, r8
    r13 = v3318;

    // 0x141724d2a: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x141724d34: mov r8, qword ptr [rax + 0x50]
    r8 = v2054;

    // 0x141724d3f: mov r8, qword ptr [rax + 0x88]
    r8 = v2058;

    // 0x141724d4d: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x141724d5b: mov r10, qword ptr [rax + 0xf0]
    r10 = v2406;

    // 0x141724d62: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x141724d70: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x141724d7e: mov r8, qword ptr [rax + 0x150]
    r8 = v2403;

    // 0x141724da8: mov rax, r10
    rax = v3415;

    // 0x141724dab: mov r12, r10
    r12 = v3415;

    // 0x141724dae: xor r12, r15
    r12 = v3474;

    // 0x141724db5: mov rcx, r12
    rcx = v3487;

    // 0x141724dbc: mov rbx, r12
    rbx = v3487;

    // 0x141724dde: mov r15, r10
    r15 = v3415;

    // 0x141724de1: xor r15, rsi
    r15 = v3545;

    // 0x141724de8: mov rcx, r15
    rcx = v3556;

    // 0x141724def: mov r12, r15
    r12 = v3556;

    // 0x141724e21: xor rax, rsi
    rax = v3612;

    // 0x141724e28: mov rcx, rax
    rcx = v3632;

    // 0x141724e2f: mov r12, rax
    r12 = v3632;

    // 0x141724e5a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3690;

    // 0x141724e76: mov r15, r10
    r15 = v3415;

    // 0x141724e79: xor r15, rax
    r15 = v3729;

    // 0x141724e80: mov rcx, r15
    rcx = v3740;

    // 0x141724e87: mov r12, r15
    r12 = v3740;

    // 0x141724eb2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3263;

    // 0x141724eb6: mov rcx, qword ptr [rcx + rdi]
    rcx = v3056;

    // 0x141724eba: mov rdx, rax
    rdx = v3801;

    // 0x141724ebd: mov r12, rax
    r12 = v3801;

    // 0x141724ee7: imul r9, r8
    r9 = t3;

    // 0x141724ef5: mov rax, rdx
    rax = v3838;

    // 0x141724f03: add r9, rax
    r9 = v3857;

    // 0x141724f0d: add rcx, r9
    rcx = t4;

    // 0x141724f14: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2835;

    // 0x141724f45: mov r13, qword ptr [rbp - 0x40]
    r13 = v2897;

    // 0x141724f6e: mov rax, r10
    rax = v4019;

    // 0x141724f74: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3106;

    // 0x141724f78: imul rax, rdi
    rax = v4023;

    // 0x141724f89: mov rsi, rdx
    rsi = v3918;

    // 0x141724f9b: mov rdx, rax
    rdx = v4078;

    // 0x141724fca: mov rcx, r10
    rcx = v4019;

    // 0x141724fd0: imul rcx, rdi
    rcx = v4161;

    // 0x141724fe3: mov rax, r11
    rax = v4201;

    // 0x141725015: imul r10, rdi
    r10 = v4279;

    // 0x141725027: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3415;

    // 0x14172502e: xor rdi, rax
    rdi = v4302;

    // 0x141725035: mov rcx, rdi
    rcx = v4313;

    // 0x14172503c: mov rdx, rdi
    rdx = v4313;

    // 0x141725072: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2958;

    // 0x141725087: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3389;

    // 0x14172508e: mov rbx, r13
    rbx = v4408;

    // 0x141725091: xor rbx, r10
    rbx = t5;

    // 0x141725094: imul rbx, r10
    rbx = t6;

    // 0x141725098: mov rcx, rbx
    rcx = v4419;

    // 0x14172509b: shr rcx, 0x3c
    rcx = t7;

    // 0x14172509f: mov rax, rbx
    rax = v4419;

    // 0x1417250a2: shr rax, 0x20
    rax = t8;

    // 0x1417250a6: shr rax, cl
    rax = t9;

    // 0x1417250a9: xor rax, rbx
    rax = t10;

    // 0x1417250b6: mov r12, r13
    r12 = v4408;

    // 0x1417250b9: xor r12, rbx
    r12 = t11;

    // 0x1417250bc: imul r12, rbx
    r12 = t12;

    // 0x1417250c0: mov rcx, r12
    rcx = v4466;

    // 0x1417250c3: shr rcx, 0x3c
    rcx = t13;

    // 0x1417250c7: mov rsi, r12
    rsi = v4466;

    // 0x1417250ca: shr rsi, 0x20
    rsi = t14;

    // 0x1417250ce: shr rsi, cl
    rsi = t15;

    // 0x1417250d1: imul rax, r10
    rax = t16;

    // 0x1417250d5: xor rsi, r12
    rsi = t17;

    // 0x1417250d8: imul rsi, rbx
    rsi = t18;

    // 0x1417250dc: xor rax, rsi
    rax = t19;

    // 0x1417250e9: mov rbx, r13
    rbx = v4408;

    // 0x1417250ec: xor rbx, r10
    rbx = t20;

    // 0x1417250ef: imul rbx, r10
    rbx = t21;

    // 0x1417250f3: mov rcx, rbx
    rcx = v4528;

    // 0x1417250f6: shr rcx, 0x3c
    rcx = t22;

    // 0x1417250fa: mov r12, rbx
    r12 = v4528;

    // 0x1417250fd: shr r12, 0x20
    r12 = t23;

    // 0x141725101: shr r12, cl
    r12 = t24;

    // 0x14172510e: xor rcx, rax
    rcx = t25;

    // 0x141725111: xor r12, rbx
    r12 = t26;

    // 0x141725114: imul r12, r10
    r12 = t27;

    // 0x141725118: xor r12, rsi
    r12 = t28;

    // 0x141725125: xor r10, r12
    r10 = t29;

    // 0x141725128: mov rax, rdi
    rax = v4394;

    // 0x141725135: mov rbx, rdi
    rbx = v4394;

    // 0x141725149: sub rdi, r15
    rdi = v4630;

    // 0x14172514c: imul rdi, rdx
    rdi = v4632;

    // 0x141725150: or r10, rcx
    r10 = t30;

    // 0x141725153: sete r10b
    r10 = t31;

    // 0x141725161: mov rdx, r13
    rdx = v4408;

    // 0x141725164: xor rdx, r12
    rdx = t32;

    // 0x141725167: imul rdx, r12
    rdx = t33;

    // 0x14172516b: mov rcx, rdx
    rcx = v4664;

    // 0x14172516e: shr rcx, 0x3c
    rcx = t34;

    // 0x141725172: mov rax, rdx
    rax = v4664;

    // 0x141725175: shr rax, 0x20
    rax = t35;

    // 0x141725179: shr rax, cl
    rax = t36;

    // 0x14172517c: xor rax, rdx
    rax = t37;

    // 0x14172517f: imul rax, r12
    rax = t38;

    // 0x141725183: and r11b, r10b
    r11 = t39;

    // 0x141725186: xor rax, rsi
    rax = t40;

    // 0x141725198: mov rax, qword ptr [rbp - 0x58]
    rax = v3516;

    // 0x14172519c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3698;

    // 0x1417251a0: mov rax, qword ptr [rcx + rax]
    rax = v3056;

    // 0x1417251a8: mov rax, qword ptr [rbp - 0x10]
    rax = v4033;

    // 0x1417251ac: mov rax, qword ptr [rax + r14]
    rax = v3056;

    // 0x1417251b7: mov rax, qword ptr [rbp - 0x38]
    rax = v4169;

    // 0x1417251bb: mov rax, qword ptr [rax + r9]
    rax = v3056;

    // 0x1417251c6: mov rax, qword ptr [rbp - 0x18]
    rax = v4287;

    // 0x1417251ca: mov r10, qword ptr [rax + r8]
    r10 = v3056;

    // 0x1417251ce: sete dl
    rdx = t41;

    // 0x1417251d1: movzx eax, r11b
    rax = t42;

    // 0x1417251d5: and edx, eax
    rdx = t43;

    // 0x1417251d7: mov r8, rdx
    r8 = v4793;

    // 0x1417251e8: mov rdx, r13
    rdx = v4408;

    // 0x1417251eb: xor rdx, rax
    rdx = t44;

    // 0x1417251ee: imul rdx, rax
    rdx = t45;

    // 0x1417251f2: mov rcx, rdx
    rcx = v4824;

    // 0x1417251f5: shr rcx, 0x3c
    rcx = t46;

    // 0x1417251f9: mov r9, rdx
    r9 = v4824;

    // 0x1417251fc: shr r9, 0x20
    r9 = t47;

    // 0x141725200: shr r9, cl
    r9 = t48;

    // 0x141725203: xor r9, rdx
    r9 = t49;

    // 0x141725206: imul r9, rax
    r9 = t50;

    // 0x14172520a: xor r9, rsi
    r9 = t51;

    // 0x141725211: add rdi, r15
    rdi = v4640;

    // 0x141725214: mov rax, r9
    rax = v4864;

    // 0x141725217: sub rax, rdi
    rax = t52;

    // 0x141725224: add r9, rax
    r9 = t53;

    // 0x141725231: mov rsi, r10
    rsi = v4784;

    // 0x14172523b: mov rcx, rsi
    rcx = v4921;

    // 0x141725242: mov rdx, rsi
    rdx = v4921;

    // 0x14172524c: imul r9, r8
    r9 = t54;

    // 0x141725250: add r9, rdi
    r9 = t55;

    // 0x141725264: mov rdi, r10
    rdi = v4784;

    // 0x14172526e: mov rcx, rdi
    rcx = v4984;

    // 0x141725275: mov rax, rdi
    rax = v4984;

    // 0x141725293: mov rdi, r10
    rdi = v4784;

    // 0x141725296: mov r8, r10
    r8 = v4784;

    // 0x1417252a0: mov rcx, rdi
    rcx = v5044;

    // 0x1417252a7: mov r10, rdi
    r10 = v5044;

    // 0x1417252be: mov rdx, rcx
    rdx = v5075;

    // 0x141725301: sub r14, r9
    r14 = t56;

    // 0x141725308: mov rcx, rdx
    rcx = v5082;

    // 0x14172531b: mov rdi, r8
    rdi = v5035;

    // 0x14172532c: mov rcx, rdi
    rcx = v5204;

    // 0x141725333: mov r10, rdi
    r10 = v5204;

    // 0x14172535d: mov rdi, rdx
    rdi = v5276;

    // 0x14172536d: mov r10, r8
    r10 = v5035;

    // 0x141725377: mov rcx, r10
    rcx = v5293;

    // 0x14172537e: mov r8, r10
    r8 = v5293;

    // 0x14172539c: mov rdx, r8
    rdx = v5351;

    // 0x14172539f: sub rdx, r9
    rdx = t57;

    // 0x1417253a2: sub rdx, r14
    rdx = v5371;

    // 0x1417253af: mov r12, r13
    r12 = v4408;

    // 0x1417253b2: xor r12, r10
    r12 = t58;

    // 0x1417253b5: imul r12, r10
    r12 = t59;

    // 0x1417253b9: mov rcx, r12
    rcx = v5398;

    // 0x1417253bc: shr rcx, 0x3c
    rcx = t60;

    // 0x1417253c0: mov rsi, r12
    rsi = v5398;

    // 0x1417253c3: shr rsi, 0x20
    rsi = t61;

    // 0x1417253c7: shr rsi, cl
    rsi = t62;

    // 0x1417253d4: add r8, rdx
    r8 = t63;

    // 0x1417253d7: xor rsi, r12
    rsi = t64;

    // 0x1417253da: imul rsi, r10
    rsi = t65;

    // 0x1417253e8: mov r12, r13
    r12 = v4408;

    // 0x1417253eb: mov r15, r13
    r15 = v4408;

    // 0x1417253ee: xor r12, rdx
    r12 = t66;

    // 0x1417253f1: imul r12, rdx
    r12 = t67;

    // 0x1417253f5: mov rcx, r12
    rcx = v5461;

    // 0x1417253f8: shr rcx, 0x3c
    rcx = t68;

    // 0x1417253fc: mov r10, r12
    r10 = v5461;

    // 0x1417253ff: shr r10, 0x20
    r10 = t69;

    // 0x141725403: shr r10, cl
    r10 = t70;

    // 0x141725406: xor r10, r12
    r10 = t71;

    // 0x141725409: imul r10, rdx
    r10 = t72;

    // 0x14172540d: xor r10, rsi
    r10 = t73;

    // 0x14172541a: xor r12, r10
    r12 = t74;

    // 0x141725427: mov rax, r13
    rax = v4408;

    // 0x14172542a: xor rax, rdx
    rax = t75;

    // 0x14172542d: imul rax, rdx
    rax = t76;

    // 0x141725431: mov rcx, rax
    rcx = v5528;

    // 0x141725434: shr rcx, 0x3c
    rcx = t77;

    // 0x141725438: mov r10, rax
    r10 = v5528;

    // 0x14172543b: shr r10, 0x20
    r10 = t78;

    // 0x14172543f: shr r10, cl
    r10 = t79;

    // 0x141725442: xor r10, rax
    r10 = t80;

    // 0x141725445: imul r10, rdx
    r10 = t81;

    // 0x141725449: xor r10, rsi
    r10 = t82;

    // 0x141725456: xor rax, r10
    rax = t83;

    // 0x14172545d: mov r13b, byte ptr [rbp - 0x20]
    r13 = t84;

    // 0x141725461: mov ecx, r13d
    rcx = t85;

    // 0x141725464: and cl, byte ptr [rbp - 0x80]
    rcx = t86;

    // 0x14172546b: add r10, r9
    r10 = v4954;

    // 0x141725478: sub rdi, r10
    rdi = t87;

    // 0x141725486: or rax, r12
    rax = t88;

    // 0x141725489: sete bl
    rbx = t89;

    // 0x141725496: mov rdx, r15
    rdx = v5452;

    // 0x141725499: xor rdx, r12
    rdx = t90;

    // 0x14172549c: imul rdx, r12
    rdx = t91;

    // 0x1417254a0: mov rcx, rdx
    rcx = v5657;

    // 0x1417254a3: shr rcx, 0x3c
    rcx = t92;

    // 0x1417254a7: mov rax, rdx
    rax = v5657;

    // 0x1417254aa: shr rax, 0x20
    rax = t93;

    // 0x1417254ae: shr rax, cl
    rax = t94;

    // 0x1417254b1: xor rax, rdx
    rax = t95;

    // 0x1417254b4: imul rax, r12
    rax = t96;

    // 0x1417254bb: xor rax, rsi
    rax = t97;

    // 0x1417254cd: sete dl
    rdx = t98;

    // 0x1417254d5: mov r12, rdx
    r12 = v5732;

    // 0x1417254e2: mov rdx, r15
    rdx = v5452;

    // 0x1417254e5: xor rdx, rax
    rdx = t99;

    // 0x1417254e8: imul rdx, rax
    rdx = t100;

    // 0x1417254ec: mov rcx, rdx
    rcx = v5752;

    // 0x1417254ef: shr rcx, 0x3c
    rcx = t101;

    // 0x1417254f3: mov rbx, rdx
    rbx = v5752;

    // 0x1417254f6: shr rbx, 0x20
    rbx = t102;

    // 0x1417254fa: shr rbx, cl
    rbx = t103;

    // 0x1417254fd: xor rbx, rdx
    rbx = t104;

    // 0x141725500: imul rbx, rax
    rbx = t105;

    // 0x141725504: xor rbx, rsi
    rbx = t106;

    // 0x141725507: sub rbx, r9
    rbx = t107;

    // 0x14172550a: sub rbx, r14
    rbx = v5799;

    // 0x14172550d: sub rbx, r8
    rbx = v5807;

    // 0x141725510: sub rbx, rdi
    rbx = v5815;

    // 0x14172551d: add rax, rbx
    rax = t108;

    // 0x141725520: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3363;

    // 0x141725527: add r10, rcx
    r10 = t109;

    // 0x14172552a: add r10, rdi
    r10 = v5843;

    // 0x141725537: add rdx, r10
    rdx = t110;

    // 0x14172553e: add rdx, rax
    rdx = v5861;

    // 0x141725541: mov rdi, rdx
    rdi = v5873;

    // 0x14172554e: mov bl, byte ptr [rbp - 1]
    rbx = t111;

    // 0x141725559: or rax, r12
    rax = v5907;

    // 0x141725564: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3087;

    // 0x141725568: imul rdx, rax
    rdx = v5943;

    // 0x141725576: add rax, rdx
    rax = t112;

    // 0x141725580: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3376;

    // 0x141725587: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4769;

    // 0x14172558e: sub rsi, r8
    rsi = t113;

    // 0x141725591: or r12, qword ptr [rbp - 0x28]
    r12 = v5620;

    // 0x141725599: mov dl, byte ptr [rbp - 0x68]
    rdx = t114;

    // 0x14172559c: or bl, dl
    rbx = t115;

    // 0x1417255a5: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3307;

    // 0x1417255b4: setne al
    rax = t116;

    // 0x1417255b7: or al, dl
    rax = t116;

    // 0x1417255b9: and al, bl
    rax = t116;

    // 0x1417255be: or rdi, r12
    rdi = v6052;

    // 0x1417255c5: mov rax, rsi
    rax = v5970;

    // 0x1417255c8: imul rax, rdi
    rax = v6072;

    // 0x1417255cc: add rax, r8
    rax = t117;

    // 0x1417255d3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4754;

    // 0x1417255da: sub r15, rdx
    r15 = t118;

    // 0x1417255dd: imul r15, rdi
    r15 = v6099;

    // 0x1417255e1: add r15, rdx
    r15 = t119;

    // 0x1417255fd: imul rax, rdi
    rax = v6132;

    // 0x141725616: mov r12, qword ptr [rbp - 0x80]
    r12 = v2958;

    // 0x14172562a: add r9, qword ptr [rbp - 0xe8]
    r9 = t120;

    // 0x14172563f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4612;

    // 0x141725643: or rdx, qword ptr [rbp - 0x18]
    rdx = t121;

    // 0x141725647: imul r9, rdx
    r9 = t122;

    // 0x14172564b: mov rax, qword ptr [rbp - 0x88]
    rax = v3801;

    // 0x141725656: add rcx, r11
    rcx = v5841;

    // 0x14172566a: imul r10, rdx
    r10 = t123;

    // 0x141725686: add r15, r8
    r15 = v6256;

    // 0x141725689: imul r15, rdx
    r15 = t124;

    // 0x14172568d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3415;

    // 0x1417256b4: add rcx, rsi
    rcx = v6270;

    // 0x1417256b7: mov rdx, rsi
    rdx = v6270;

    // 0x1417256ba: mov rsi, rax
    rsi = v6284;

    // 0x1417256bd: sub rsi, rdx
    rsi = v6298;

    // 0x1417256e4: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3443;

    // 0x1417256eb: imul rdx, rbx
    rdx = t125;

    // 0x1417256ef: imul rdx, rdi
    rdx = t126;

    // 0x1417256f3: imul edi, ebx, 0x8ee11dbf
    rdi = t127;

    // 0x1417256f9: add rdi, rsi
    rdi = v6340;

    // 0x1417256fc: add rdx, rsi
    rdx = v6335;

    // 0x1417256ff: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5144;

    // 0x141725706: or r14, qword ptr [rbp - 0x10]
    r14 = v5322;

    // 0x14172570e: sub rdx, rdi
    rdx = v6352;

    // 0x14172571b: add rsi, rdx
    rsi = t128;

    // 0x14172571e: add rcx, rdi
    rcx = v6369;

    // 0x141725721: sub rax, rdi
    rax = v6284;

    // 0x141725724: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5620;

    // 0x14172572c: add rcx, rsi
    rcx = v6409;

    // 0x14172572f: sub rax, rsi
    rax = v6399;

    // 0x141725737: add rax, rcx
    rax = v6413;

    // 0x14172574e: imul rax, rbx
    rax = t129;

    // 0x141725752: mov rcx, rax
    rcx = v6461;

    // 0x141725755: mov rax, qword ptr [rbp - 0x108]
    rax = v3838;

    // 0x14172576a: add rax, rcx
    rax = v6465;

    // 0x14172576d: mov rcx, rax
    rcx = v6475;

    // 0x141725770: imul rbx, rsi
    rbx = t130;

    // 0x141725774: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3865;

    // 0x14172577b: sub rdx, r9
    rdx = t131;

    // 0x14172577e: add rdx, rbx
    rdx = t132;

    // 0x141725781: mov rax, qword ptr [rbp - 0x78]
    rax = v3899;

    // 0x141725785: sub rax, r9
    rax = t133;

    // 0x14172578c: sub rdx, rax
    rdx = v6499;

    // 0x141725794: add r9, rcx
    r9 = t134;

    // 0x141725797: add r9, rax
    r9 = v6533;

    // 0x14172579a: add r9, rdx
    r9 = v6541;

    // 0x1417257a4: mov rax, qword ptr [rbp - 0x120]
    rax = v3417;

    // 0x1417257ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4739;

    // 0x1417257af: sub rax, rcx
    rax = t135;

    // 0x1417257b2: imul rax, qword ptr [rbp - 0x68]
    rax = v6572;

    // 0x1417257b7: add rax, rcx
    rax = t136;

    // 0x1417257ce: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3430;

    // 0x1417257d5: sub rdx, rax
    rdx = t137;

    // 0x1417257e2: add rcx, rdx
    rcx = t138;

    // 0x1417257e5: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6624;

    // 0x1417257f7: add rdx, rcx
    rdx = t139;

    // 0x141725801: mov rax, qword ptr [rbp - 0xe0]
    rax = v5035;

    // 0x141725808: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6217;

    // 0x14172580f: sub rax, r10
    rax = t140;

    // 0x141725812: mov rcx, rax
    rcx = v6677;

    // 0x14172581f: add rax, rcx
    rax = t141;

    // 0x141725826: add r11, r10
    r11 = v6246;

    // 0x141725829: add r11, rax
    r11 = v6701;

    // 0x141725836: sub rcx, r11
    rcx = t142;

    // 0x141725839: add r10, rdx
    r10 = t143;

    // 0x14172583c: add r10, rax
    r10 = v6727;

    // 0x141725849: add rax, r10
    rax = t144;

    // 0x141725850: mov r9, rdi
    r9 = v6407;

    // 0x141725853: add rax, rcx
    rax = v6745;

    // 0x141725867: add rax, qword ptr [rbp - 0x50]
    rax = t145;

    // 0x14172586b: imul rax, qword ptr [rbp - 0x18]
    rax = t146;

    // 0x14172587d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3363;

    // 0x141725887: sub rcx, rax
    rcx = t147;

    // 0x141725894: add rdx, rcx
    rdx = t148;

    // 0x141725897: add rax, rsi
    rax = t149;

    // 0x1417258a4: add rcx, rax
    rcx = t150;

    // 0x1417258ab: add rcx, rdx
    rcx = v6839;

    // 0x1417258c8: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3402;

    // 0x1417258df: add rcx, rax
    rcx = v6896;

    // 0x1417258fb: sub r8, r15
    r8 = t151;

    // 0x141725908: add rax, r8
    rax = t152;

    // 0x14172590f: sub r8, rax
    r8 = v6929;

    // 0x14172591c: add rdx, r8
    rdx = t153;

    // 0x141725923: sub r8, rdx
    r8 = v6951;

    // 0x141725930: add rsi, r8
    rsi = t154;

    // 0x141725938: add rcx, rdi
    rcx = v6884;

    // 0x14172593b: add rcx, r15
    rcx = t155;

    // 0x14172593e: add rcx, rax
    rcx = v7003;

    // 0x141725941: add rcx, rdx
    rcx = v7011;

    // 0x141725944: add rcx, rsi
    rcx = v7019;

    // 0x141725947: add rcx, qword ptr [rbp - 0xc0]
    rcx = t156;

    // 0x141725958: add rax, rcx
    rax = t157;

    // 0x14172595b: mov r12, r13
    r12 = v6012;

    // 0x141725965: pop rbp
    rbp = v2057;

    // 0x140e12e6e: mov rbp, rsp
    rbp = v7068;

    // 0x140e12e78: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v6140;

    // 0x140e12e80: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6433;

    // 0x140e12e8c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v6851;

    // 0x140e12ea3: setb cl
    rcx = t158;

    // 0x140e12ebc: seta cl
    rcx = t159;

    // 0x140e12ebf: mov r13, rcx
    r13 = v7154;

    // 0x140e12ed0: xor rdi, r10
    rdi = t160;

    // 0x140e12ed3: lea rax, [rdi + rdx]
    rax = t161;

    // 0x140e12ed7: neg rax
    rax = t162;

    // 0x140e12eda: add rax, rbp
    rax = t163;

    // 0x140e12edd: add rax, -0xf0
    rax = t164;

    // 0x140e12eed: add r9, rax
    r9 = t165;

    // 0x140e12efe: mov rax, r15
    rax = v7214;

    // 0x140e12f01: xor rax, r8
    rax = v7216;

    // 0x140e12f08: mov rcx, rax
    rcx = v7227;

    // 0x140e12f0f: mov rsi, rax
    rsi = v7227;

    // 0x140e12f16: shr rsi, cl
    rsi = v7242;

    // 0x140e12f26: mov r14, r15
    r14 = v7214;

    // 0x140e12f29: xor r14, r11
    r14 = v7263;

    // 0x140e12f30: mov rcx, r14
    rcx = v7274;

    // 0x140e12f37: mov rbx, r14
    rbx = v7274;

    // 0x140e12f6d: mov r11, r15
    r11 = v7214;

    // 0x140e12f70: xor r11, rsi
    r11 = v7344;

    // 0x140e12f77: mov rcx, r11
    rcx = v7355;

    // 0x140e12f7e: mov r14, r11
    r14 = v7355;

    // 0x140e12fae: mov r11, r15
    r11 = v7214;

    // 0x140e12fb1: xor r11, rsi
    r11 = v7421;

    // 0x140e12fb8: mov rcx, r11
    rcx = v7432;

    // 0x140e12fbf: mov r14, r11
    r14 = v7432;

    // 0x140e12ff9: imul rcx, r9
    rcx = v7206;

    // 0x140e13007: add rdi, rdx
    rdi = t166;

    // 0x140e13014: add r8, rdi
    r8 = t167;

    // 0x140e13017: add r8, rcx
    r8 = t168;

    // 0x140e1301a: imul r8, r13
    r8 = t169;

    // 0x140e1301e: add rax, r8
    rax = t170;

    // 0x140e13034: seta al
    rax = t171;

    // 0x140e13041: xor rcx, r10
    rcx = t172;

    // 0x140e13044: add rcx, rdx
    rcx = t173;

    // 0x140e13047: sub rcx, r8
    rcx = t174;

    // 0x140e13054: add rdx, rcx
    rdx = t175;

    // 0x140e13057: mov r13, rdx
    r13 = v7632;

    // 0x140e13064: xor rcx, r10
    rcx = t176;

    // 0x140e13071: xor rdx, r10
    rdx = t177;

    // 0x140e13074: sub rdx, rcx
    rdx = t178;

    // 0x140e13081: add rdi, rdx
    rdi = t179;

    // 0x140e13084: mov r8, r12
    r8 = v7053;

    // 0x140e1308b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e1309a: add rcx, rdx
    rcx = t180;

    // 0x140e130a7: add rdx, rcx
    rdx = t181;

    // 0x140e130aa: imul rdi, rax
    rdi = t182;

    // 0x140e130ae: mov r12, rax
    r12 = v7603;

    // 0x140e130b5: add rdx, rdi
    rdx = t183;

    // 0x140e130bc: mov rax, qword ptr [r8 + 0x88]
    rax = v6111;

    // 0x140e130cd: mov r9, rax
    r9 = v7758;

    // 0x140e130d0: xor r9, rdx
    r9 = t184;

    // 0x140e130d3: imul r9, rdx
    r9 = t185;

    // 0x140e130d7: mov rcx, r9
    rcx = v7771;

    // 0x140e130da: shr rcx, 0x3c
    rcx = t186;

    // 0x140e130de: mov r8, r9
    r8 = v7771;

    // 0x140e130e1: shr r8, 0x20
    r8 = t187;

    // 0x140e130e5: shr r8, cl
    r8 = t188;

    // 0x140e130f2: mov r14, rax
    r14 = v7758;

    // 0x140e130f5: xor r14, r11
    r14 = t189;

    // 0x140e130f8: imul r14, r11
    r14 = t190;

    // 0x140e130fc: mov rcx, r14
    rcx = v7811;

    // 0x140e130ff: shr rcx, 0x3c
    rcx = t191;

    // 0x140e13103: mov rdi, r14
    rdi = v7811;

    // 0x140e13106: shr rdi, 0x20
    rdi = t192;

    // 0x140e1310a: shr rdi, cl
    rdi = t193;

    // 0x140e1310d: xor r8, r9
    r8 = t194;

    // 0x140e13110: imul r8, rdx
    r8 = t195;

    // 0x140e13114: xor rdi, r14
    rdi = t196;

    // 0x140e13117: imul rdi, r11
    rdi = t197;

    // 0x140e1311b: xor r8, rdi
    r8 = t198;

    // 0x140e1311e: mov r9, rax
    r9 = v7758;

    // 0x140e13121: xor r9, rsi
    r9 = t199;

    // 0x140e13124: imul r9, rsi
    r9 = t200;

    // 0x140e13128: mov rcx, r9
    rcx = v7878;

    // 0x140e1312b: shr rcx, 0x3c
    rcx = t201;

    // 0x140e1312f: mov r11, r9
    r11 = v7878;

    // 0x140e13132: shr r11, 0x20
    r11 = t202;

    // 0x140e13136: shr r11, cl
    r11 = t203;

    // 0x140e13143: add rdx, r8
    rdx = t204;

    // 0x140e13146: xor r11, r9
    r11 = t205;

    // 0x140e13149: imul r11, rsi
    r11 = t206;

    // 0x140e1314d: xor r11, rdi
    r11 = t207;

    // 0x140e1315a: xor r8, r11
    r8 = t208;

    // 0x140e13167: mov r9, rax
    r9 = v7758;

    // 0x140e13171: xor r9, rsi
    r9 = t209;

    // 0x140e13174: imul r9, rsi
    r9 = t210;

    // 0x140e13178: mov rcx, r9
    rcx = v7966;

    // 0x140e1317b: shr rcx, 0x3c
    rcx = t211;

    // 0x140e1317f: mov r11, r9
    r11 = v7966;

    // 0x140e13182: shr r11, 0x20
    r11 = t212;

    // 0x140e13186: shr r11, cl
    r11 = t213;

    // 0x140e13189: xor r11, r9
    r11 = t214;

    // 0x140e1318c: imul r11, rsi
    r11 = t215;

    // 0x140e13190: xor r11, rdi
    r11 = t216;

    // 0x140e1319d: xor rcx, r11
    rcx = t217;

    // 0x140e131a0: imul r13, r12
    r13 = t218;

    // 0x140e131ad: or rcx, r8
    rcx = t219;

    // 0x140e131b0: sete sil
    rsi = t220;

    // 0x140e131be: mov r9, rax
    r9 = v7758;

    // 0x140e131c1: xor r9, r8
    r9 = t221;

    // 0x140e131c4: imul r9, r8
    r9 = t222;

    // 0x140e131c8: mov rcx, r9
    rcx = v8064;

    // 0x140e131cb: shr rcx, 0x3c
    rcx = t223;

    // 0x140e131cf: mov r11, r9
    r11 = v8064;

    // 0x140e131d2: shr r11, 0x20
    r11 = t224;

    // 0x140e131d6: shr r11, cl
    r11 = t225;

    // 0x140e131d9: xor r11, r9
    r11 = t226;

    // 0x140e131dc: imul r11, r8
    r11 = t227;

    // 0x140e131e0: xor r11, rdi
    r11 = t228;

    // 0x140e131f5: sete al
    rax = t229;

    // 0x140e131f8: and eax, esi
    rax = t230;

    // 0x140e131fe: imul rdx, rax
    rdx = t231;

    // 0x140e13222: seta sil
    rsi = t232;

    // 0x140e13226: mov r12, qword ptr [rbp - 0x38]
    r12 = v7053;

    // 0x140e1322a: mov rax, qword ptr [r12 + 0x170]
    rax = v6646;

    // 0x140e1323c: mov r9, rax
    r9 = v8183;

    // 0x140e1323f: xor r9, r8
    r9 = t233;

    // 0x140e13242: imul r9, r8
    r9 = t234;

    // 0x140e13246: mov rcx, r9
    rcx = v8196;

    // 0x140e13249: shr rcx, 0x3c
    rcx = t235;

    // 0x140e1324d: mov rdi, r9
    rdi = v8196;

    // 0x140e13250: shr rdi, 0x20
    rdi = t236;

    // 0x140e13254: shr rdi, cl
    rdi = t237;

    // 0x140e13261: mov r14, rax
    r14 = v8183;

    // 0x140e13264: xor r14, r11
    r14 = t238;

    // 0x140e13267: imul r14, r11
    r14 = t239;

    // 0x140e1326b: mov rcx, r14
    rcx = v8236;

    // 0x140e1326e: shr rcx, 0x3c
    rcx = t240;

    // 0x140e13272: mov r13, r14
    r13 = v8236;

    // 0x140e13275: shr r13, 0x20
    r13 = t241;

    // 0x140e13279: shr r13, cl
    r13 = t242;

    // 0x140e1327c: xor rdi, r9
    rdi = t243;

    // 0x140e1327f: imul rdi, r8
    rdi = t244;

    // 0x140e13283: xor r13, r14
    r13 = t245;

    // 0x140e13286: imul r13, r11
    r13 = t246;

    // 0x140e1328a: xor r13, rdi
    r13 = t247;

    // 0x140e13297: xor r8, r13
    r8 = t248;

    // 0x140e132a4: mov r13, rax
    r13 = v8183;

    // 0x140e132a7: mov r11, rax
    r11 = v8183;

    // 0x140e132aa: xor r11, r9
    r11 = t249;

    // 0x140e132ad: imul r11, r9
    r11 = t250;

    // 0x140e132b1: mov rcx, r11
    rcx = v8316;

    // 0x140e132b4: shr rcx, 0x3c
    rcx = t251;

    // 0x140e132b8: mov r14, r11
    r14 = v8316;

    // 0x140e132bb: shr r14, 0x20
    r14 = t252;

    // 0x140e132bf: shr r14, cl
    r14 = t253;

    // 0x140e132c2: xor r14, r11
    r14 = t254;

    // 0x140e132c5: imul r14, r9
    r14 = t255;

    // 0x140e132c9: xor r14, rdi
    r14 = t256;

    // 0x140e132d6: xor r11, r14
    r11 = t257;

    // 0x140e132d9: mov ecx, r10d
    rcx = t258;

    // 0x140e132dc: and ecx, esi
    rcx = t259;

    // 0x140e132de: movzx eax, cl
    rax = t260;

    // 0x140e132f2: sub r9, rdx
    r9 = t261;

    // 0x140e132f5: imul r9, rax
    r9 = t262;

    // 0x140e132f9: or r11, r8
    r11 = t263;

    // 0x140e13303: sete r8b
    r8 = t264;

    // 0x140e13311: mov r14, r13
    r14 = v8305;

    // 0x140e13314: mov rax, r13
    rax = v8305;

    // 0x140e1331e: xor r14, r11
    r14 = t265;

    // 0x140e13321: imul r14, r11
    r14 = t266;

    // 0x140e13325: mov rcx, r14
    rcx = v8456;

    // 0x140e13328: shr rcx, 0x3c
    rcx = t267;

    // 0x140e1332c: mov r13, r14
    r13 = v8456;

    // 0x140e1332f: shr r13, 0x20
    r13 = t268;

    // 0x140e13333: shr r13, cl
    r13 = t269;

    // 0x140e13336: xor r13, r14
    r13 = t270;

    // 0x140e13339: imul r13, r11
    r13 = t271;

    // 0x140e1333d: and sil, r8b
    rsi = t272;

    // 0x140e13340: xor r13, rdi
    r13 = t273;

    // 0x140e1334d: xor rcx, r13
    rcx = t274;

    // 0x140e1335d: sete r8b
    r8 = t275;

    // 0x140e13361: movzx ecx, sil
    rcx = t276;

    // 0x140e13365: and r8d, ecx
    r8 = t277;

    // 0x140e13368: mov r14, r8
    r14 = v8539;

    // 0x140e1337c: mov r8, rax
    r8 = v8436;

    // 0x140e1337f: xor r8, rsi
    r8 = t278;

    // 0x140e13382: imul r8, rsi
    r8 = t279;

    // 0x140e13386: mov rcx, r8
    rcx = v8570;

    // 0x140e13389: shr rcx, 0x3c
    rcx = t280;

    // 0x140e1338d: mov r11, r8
    r11 = v8570;

    // 0x140e13390: shr r11, 0x20
    r11 = t281;

    // 0x140e13394: shr r11, cl
    r11 = t282;

    // 0x140e13397: xor r11, r8
    r11 = t283;

    // 0x140e1339a: imul r11, rsi
    r11 = t284;

    // 0x140e1339e: xor r11, rdi
    r11 = t285;

    // 0x140e133a1: add r9, rdx
    r9 = t286;

    // 0x140e133a4: sub r11, r9
    r11 = t287;

    // 0x140e133b1: add rax, r11
    rax = t288;

    // 0x140e133b4: imul rax, r14
    rax = t289;

    // 0x140e133b8: add rax, r9
    rax = t290;

    // 0x140e133c5: mov r8, qword ptr [rbp - 0x58]
    r8 = v7092;

    // 0x140e133c9: mov rdi, r8
    rdi = v8657;

    // 0x140e133cc: xor rdi, rsi
    rdi = v8655;

    // 0x140e133d3: mov rcx, rdi
    rcx = v8668;

    // 0x140e133da: mov rdx, rdi
    rdx = v8668;

    // 0x140e133ee: mov r11, r8
    r11 = v8657;

    // 0x140e133f1: xor r11, r9
    r11 = v8697;

    // 0x140e133f8: mov rcx, r11
    rcx = v8708;

    // 0x140e133ff: mov r14, r11
    r14 = v8708;

    // 0x140e13431: mov r9, r8
    r9 = v8657;

    // 0x140e13434: xor r9, rdi
    r9 = v8775;

    // 0x140e1343b: mov rcx, r9
    rcx = v8786;

    // 0x140e13442: mov r11, r9
    r11 = v8786;

    // 0x140e1346d: mov r11, r8
    r11 = v8657;

    // 0x140e13470: xor r11, r9
    r11 = v8842;

    // 0x140e13477: mov rcx, r11
    rcx = v8853;

    // 0x140e1347e: mov r14, r11
    r14 = v8853;

    // 0x140e134a2: mov edx, r10d
    rdx = t291;

    // 0x140e134a5: xor dl, 1
    rdx = t292;

    // 0x140e134ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7154;

    // 0x140e134af: mov edx, esi
    rdx = t293;

    // 0x140e134b1: and dl, r10b
    rdx = t294;

    // 0x140e134c2: mov r9, rax
    r9 = v8647;

    // 0x140e134c5: sub r11, rax
    r11 = t295;

    // 0x140e134c8: movzx eax, dl
    rax = t296;

    // 0x140e134cf: imul r11, rax
    r11 = t297;

    // 0x140e134de: mov rcx, rsi
    rcx = v8930;

    // 0x140e134e1: and ecx, dword ptr [rbp - 0x10]
    rcx = t298;

    // 0x140e134e4: and ecx, dword ptr [rbp - 0x18]
    rcx = t299;

    // 0x140e134e7: and eax, ecx
    rax = t300;

    // 0x140e134e9: mov r14, rax
    r14 = v9014;

    // 0x140e134fa: xor r15, rdx
    r15 = v9034;

    // 0x140e13501: mov rcx, r15
    rcx = v9043;

    // 0x140e13508: mov rax, r15
    rax = v9043;

    // 0x140e13523: mov rdx, rax
    rdx = v9083;

    // 0x140e13526: sub rdx, r9
    rdx = t301;

    // 0x140e13529: mov rax, r9
    rax = v8955;

    // 0x140e13530: sub rdx, r11
    rdx = t302;

    // 0x140e1354b: mov r9, rsi
    r9 = v9134;

    // 0x140e1354e: xor r9, rdi
    r9 = v9138;

    // 0x140e13555: mov rcx, r9
    rcx = v9149;

    // 0x140e1355c: mov r8, r9
    r8 = v9149;

    // 0x140e13570: add r15, rdx
    r15 = t303;

    // 0x140e13584: mov rdi, rsi
    rdi = v9134;

    // 0x140e13587: xor rdi, rdx
    rdi = v9199;

    // 0x140e1358e: mov rcx, rdi
    rcx = v9210;

    // 0x140e13595: mov r9, rdi
    r9 = v9210;

    // 0x140e135c0: mov rdi, rsi
    rdi = v9134;

    // 0x140e135c3: xor rdi, rdx
    rdi = v9266;

    // 0x140e135ca: mov rcx, rdi
    rcx = v9277;

    // 0x140e135d1: mov r9, rdi
    r9 = v9277;

    // 0x140e135f2: imul r15, r14
    r15 = t304;

    // 0x140e135f6: lea rdx, [r11 + r15]
    rdx = t305;

    // 0x140e135fa: add rdx, rax
    rdx = t306;

    // 0x140e135fd: mov r14d, r10d
    r14 = t307;

    // 0x140e13600: mov r9, qword ptr [rbp - 0x80]
    r9 = v7603;

    // 0x140e13604: and r14b, r9b
    r14 = t308;

    // 0x140e13611: sub rdi, rdx
    rdi = t309;

    // 0x140e13614: mov rax, qword ptr [r12]
    rax = v5881;

    // 0x140e1361f: add rdx, rax
    rdx = t310;

    // 0x140e13622: movzx eax, r14b
    rax = t311;

    // 0x140e1362a: imul rdi, rax
    rdi = t312;

    // 0x140e1362e: add rdx, rdi
    rdx = t313;

    // 0x140e13634: sete r13b
    r13 = t314;

    // 0x140e13642: mov rax, rsi
    rax = v9134;

    // 0x140e13645: xor rax, r14
    rax = v9426;

    // 0x140e1364c: mov rcx, rax
    rcx = v9437;

    // 0x140e13653: mov r10, rax
    r10 = v9437;

    // 0x140e1365d: mov rbx, qword ptr [r12 + 8]
    rbx = v5951;

    // 0x140e13666: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x140e1366f: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140e1367e: mov rbx, qword ptr [r12 + 0x150]
    rbx = v6549;

    // 0x140e1368d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v6584;

    // 0x140e13699: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6759;

    // 0x140e136a5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7567;

    // 0x140e136a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7739;

    // 0x140e136ad: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8022;

    // 0x140e136b8: and r13b, r9b
    r13 = t314;

    // 0x140e136d7: mov r9, rcx
    r9 = v9603;

    // 0x140e136e4: xor rsi, rax
    rsi = v9607;

    // 0x140e136eb: mov rcx, rsi
    rcx = v9616;

    // 0x140e136f2: mov r10, rsi
    r10 = v9616;

    // 0x140e1370d: sub r10, qword ptr [rbp - 0x70]
    r10 = t315;

    // 0x140e13711: sub r10, r11
    r10 = t316;

    // 0x140e13714: sub r10, r15
    r10 = t317;

    // 0x140e13717: sub r10, rdi
    r10 = t318;

    // 0x140e13724: add rax, r10
    rax = t319;

    // 0x140e1372b: mov r11, r9
    r11 = v9647;

    // 0x140e13732: add rax, rdx
    rax = v9409;

    // 0x140e13743: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7758;

    // 0x140e1374a: and rcx, r9
    rcx = t320;

    // 0x140e1374d: add rcx, rcx
    rcx = t321;

    // 0x140e1375a: lea rax, [r9 + rdx]
    rax = t322;

    // 0x140e1375e: mov rsi, rax
    rsi = v9771;

    // 0x140e13761: sub rax, rcx
    rax = t323;

    // 0x140e1376e: and rsi, rcx
    rsi = t324;

    // 0x140e13771: mov r10, r9
    r10 = v9752;

    // 0x140e13774: shr r10, 0x24
    r10 = t325;

    // 0x140e13778: mov rdi, r9
    rdi = v9752;

    // 0x140e1377b: shr rdi, 0x23
    rdi = t326;

    // 0x140e1377f: and edi, 0xa5dc75b
    rdi = t327;

    // 0x140e13788: adc r10d, 0
    r10 = t328;

    // 0x140e1378c: and rax, rcx
    rax = t329;

    // 0x140e13792: sbb r10d, edi
    r10 = t330;

    // 0x140e13795: add r10d, 0x52ee3ad
    r10 = t331;

    // 0x140e1379c: shl r10, 0x24
    r10 = t332;

    // 0x140e137a0: or r10, rax
    r10 = t333;

    // 0x140e137a3: movzx r15d, byte ptr [rbp - 1]
    r15 = t334;

    // 0x140e137a8: mov ebx, r15d
    rbx = t334;

    // 0x140e137ab: and ebx, 1
    rbx = t335;

    // 0x140e137ae: or rbx, qword ptr [rbp - 0xe0]
    rbx = t336;

    // 0x140e137b5: mov rax, qword ptr [rbp - 0x10]
    rax = v9466;

    // 0x140e137b9: sub rax, r10
    rax = t337;

    // 0x140e137bc: or rbx, qword ptr [rbp - 0x18]
    rbx = t338;

    // 0x140e137c0: imul rax, rbx
    rax = t339;

    // 0x140e137c8: or r11, qword ptr [rbp - 0x28]
    r11 = v9392;

    // 0x140e137d1: mov edx, r9d
    rdx = t340;

    // 0x140e137d4: and edx, edi
    rdx = t341;

    // 0x140e137d6: add edx, edx
    rdx = t342;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    r12 = t343;

    // 0x140e137e1: and r12d, esi
    r12 = t344;

    // 0x140e137e4: neg edx
    rdx = t345;

    // 0x140e137e6: add edx, r9d
    rdx = t346;

    // 0x140e137e9: add edx, 0x42ecbeb
    rdx = t347;

    // 0x140e137ef: and edx, esi
    rdx = t348;

    // 0x140e137f1: mov r14, r9
    r14 = v9752;

    // 0x140e137f4: shr r14, 0x1e
    r14 = t349;

    // 0x140e137f8: mov r8, r9
    r8 = v9752;

    // 0x140e137fb: shr r8, 0x1d
    r8 = t350;

    // 0x140e137ff: and r8d, 0x1ceff830
    r8 = t351;

    // 0x140e1380c: setb r13b
    r13 = t352;

    // 0x140e13815: seta dil
    rdi = t353;

    // 0x140e13819: add r14d, r13d
    r14 = t354;

    // 0x140e13822: lea eax, [r14 + r12]
    rax = t355;

    // 0x140e13826: mov ecx, eax
    rcx = t355;

    // 0x140e13828: and ecx, esi
    rcx = t356;

    // 0x140e1382a: sub eax, r8d
    rax = t357;

    // 0x140e1382d: sub eax, edi
    rax = t358;

    // 0x140e1382f: and esi, eax
    rsi = t359;

    // 0x140e13831: shl rax, 0x1e
    rax = t360;

    // 0x140e13835: or rdx, rax
    rdx = t361;

    // 0x140e13838: shr r9, 0x3c
    r9 = t362;

    // 0x140e13843: sete al
    rax = t363;

    // 0x140e13846: and r13b, al
    r13 = t364;

    // 0x140e1384c: setb r14b
    r14 = t365;

    // 0x140e13850: or r14b, r13b
    r14 = t366;

    // 0x140e13855: seta al
    rax = t367;

    // 0x140e13858: or r8d, edi
    r8 = t368;

    // 0x140e1385b: neg r8d
    r8 = t369;

    // 0x140e13865: sete cl
    rcx = t370;

    // 0x140e13868: add r14b, r9b
    r14 = t371;

    // 0x140e1386b: and dil, cl
    rdi = t372;

    // 0x140e1386e: or dil, al
    rdi = t373;

    // 0x140e13871: sub r14b, dil
    r14 = t374;

    // 0x140e1387e: and rsi, rdx
    rsi = t375;

    // 0x140e13881: add r14b, 8
    r14 = t376;

    // 0x140e13885: movzx eax, r14b
    rax = t377;

    // 0x140e13889: shl rax, 0x3c
    rax = t378;

    // 0x140e1388d: sub rsi, r10
    rsi = t379;

    // 0x140e13890: add rsi, rax
    rsi = t380;

    // 0x140e13893: mov rax, qword ptr [rbp - 0x10]
    rax = v9920;

    // 0x140e13897: sub rsi, rax
    rsi = t381;

    // 0x140e1389a: add rax, r10
    rax = t382;

    // 0x140e1389d: imul rsi, r11
    rsi = t383;

    // 0x140e138a1: add rsi, rax
    rsi = t384;

    // 0x140e138ae: xor rax, qword ptr [rbp - 0x50]
    rax = t385;

    // 0x140e138bc: add rdx, rax
    rdx = t386;

    // 0x140e138bf: and rdx, qword ptr [rbp - 0x48]
    rdx = t387;

    // 0x140e138c3: mov rax, qword ptr [rbp - 0x78]
    rax = v9479;

    // 0x140e138c7: sub rdx, rax
    rdx = t388;

    // 0x140e138ca: imul rdx, r11
    rdx = t389;

    // 0x140e138ce: add rdx, rax
    rdx = t390;

    // 0x140e138df: mov r14, qword ptr [rbp - 0x58]
    r14 = v7092;

    // 0x140e138e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8967;

    // 0x140e138eb: or rdi, qword ptr [rbp - 0x68]
    rdi = t391;

    // 0x140e138ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8385;

    // 0x140e138f6: or rdi, r9
    rdi = t392;

    // 0x140e138f9: or rdi, qword ptr [rbp - 0x18]
    rdi = t393;

    // 0x140e138fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8539;

    // 0x140e13904: or rdi, r13
    rdi = t394;

    // 0x140e13919: add r8, rcx
    r8 = v10370;

    // 0x140e1392e: add rdi, rcx
    rdi = v10428;

    // 0x140e13935: add rdi, r8
    rdi = v10418;

    // 0x140e13938: mov r14, qword ptr [rbp - 0x88]
    r14 = v9492;

    // 0x140e1393f: sub r14, qword ptr [rbp - 0x40]
    r14 = t395;

    // 0x140e13943: mov al, byte ptr [rbp - 2]
    rax = t396;

    // 0x140e13946: or r15b, al
    r15 = t397;

    // 0x140e13949: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8512;

    // 0x140e13950: or rcx, qword ptr [rbp - 0xd0]
    rcx = t398;

    // 0x140e13957: mov r12, qword ptr [rbp - 0x38]
    r12 = v7053;

    // 0x140e1395b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9731;

    // 0x140e13975: setne sil
    rsi = t399;

    // 0x140e13979: or sil, al
    rsi = t400;

    // 0x140e1397c: and sil, r15b
    rsi = t401;

    // 0x140e1397f: mov rax, r13
    rax = v10399;

    // 0x140e13982: or rax, r9
    rax = t402;

    // 0x140e13996: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8126;

    // 0x140e1399a: imul r15, rdi
    r15 = t403;

    // 0x140e139a8: add rdx, r15
    rdx = t404;

    // 0x140e139ab: imul rdx, rax
    rdx = t405;

    // 0x140e139af: sub r15, rdx
    r15 = t406;

    // 0x140e139bc: add r8, r15
    r8 = t407;

    // 0x140e139bf: mov rax, qword ptr [rbp - 0x60]
    rax = v8967;

    // 0x140e139c3: imul r8, rax
    r8 = t408;

    // 0x140e139c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v9014;

    // 0x140e139cb: or rax, r9
    rax = t409;

    // 0x140e139ce: movzx ecx, sil
    rcx = t410;

    // 0x140e139d2: or rax, rcx
    rax = t411;

    // 0x140e139d5: or rax, r11
    rax = t412;

    // 0x140e139d8: imul rax, r14
    rax = t413;

    // 0x140e139dc: add rax, qword ptr [rbp - 0x40]
    rax = t414;

    // 0x140e139f2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7105;

    // 0x140e139f6: xor rax, rcx
    rax = t415;

    // 0x140e139f9: xor cl, 0x1a
    rcx = t416;

    // 0x140e139fc: add cl, 0x34
    rcx = t417;

    // 0x140e139ff: mov r13, qword ptr [rbp - 0x48]
    r13 = v9518;

    // 0x140e13a03: mov rsi, r13
    rsi = v10687;

    // 0x140e13a06: shr rsi, cl
    rsi = t418;

    // 0x140e13a13: sub rcx, rax
    rcx = t419;

    // 0x140e13a16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8305;

    // 0x140e13a1d: add r14, rcx
    r14 = t420;

    // 0x140e13a20: add rcx, rsi
    rcx = t421;

    // 0x140e13a23: sub rsi, r13
    rsi = t422;

    // 0x140e13a26: imul rsi, r11
    rsi = t423;

    // 0x140e13a2a: imul r14, rbx
    r14 = t424;

    // 0x140e13a2e: sub rcx, r14
    rcx = t425;

    // 0x140e13a31: imul rcx, r11
    rcx = t426;

    // 0x140e13a35: or r11, rbx
    r11 = t427;

    // 0x140e13a38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9505;

    // 0x140e13a3f: sub rbx, r10
    rbx = t428;

    // 0x140e13a42: imul r11, rbx
    r11 = t429;

    // 0x140e13a46: add r11, r10
    r11 = t430;

    // 0x140e13a51: add rsi, r13
    rsi = t431;

    // 0x140e13a5c: add r14, rax
    r14 = t432;

    // 0x140e13a69: add rax, r14
    rax = t433;

    // 0x140e13a6c: add rax, rcx
    rax = t434;

    // 0x140e13a81: mov r10, qword ptr [rbp - 0x98]
    r10 = v9369;

    // 0x140e13a88: add rax, r10
    rax = t435;

    // 0x140e13a8b: add rax, qword ptr [rbp - 0xb8]
    rax = t436;

    // 0x140e13a92: imul rax, r9
    rax = t437;

    // 0x140e13aa0: add rcx, rax
    rcx = t438;

    // 0x140e13ab5: add rax, r10
    rax = t439;

    // 0x140e13ac0: sub r15, r8
    r15 = t440;

    // 0x140e13acd: add rcx, r15
    rcx = t441;

    // 0x140e13ad0: imul rcx, r9
    rcx = t442;

    // 0x140e13ade: mov rax, rdi
    rax = v10567;

    // 0x140e13ae1: imul rax, rsi
    rax = t443;

    // 0x140e13ae5: sub r15, rcx
    r15 = t444;

    // 0x140e13ae8: add rsi, r15
    rsi = t445;

    // 0x140e13aeb: imul rsi, qword ptr [rbp - 0x28]
    rsi = t446;

    // 0x140e13af0: sub r15, rsi
    r15 = t447;

    // 0x140e13afd: add rdi, r15
    rdi = t448;

    // 0x140e13b05: add rax, qword ptr [rbp - 0xe8]
    rax = t449;

    // 0x140e13b0c: add rax, rdx
    rax = t450;

    // 0x140e13b0f: add rax, r8
    rax = t451;

    // 0x140e13b12: add rax, rcx
    rax = t452;

    // 0x140e13b15: add rax, rsi
    rax = t453;

    // 0x140e13b18: add rax, rdi
    rax = v11020;

    // 0x140e13b25: add rcx, rax
    rcx = t454;

    // 0x140e13b28: add rcx, qword ptr [rbp - 0x20]
    rcx = t455;

    // 0x140e13b33: pop rbp
    rbp = v7063;

    // 0x140391608: mov rsp, r12
    rsp = v10484;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10308;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10356;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6078;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6111;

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
    rax = v10448;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10642;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10775;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10794;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10831;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140391618: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14001833f: mov rax, rcx
    rax = v11080;

    // 0x140018342: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14001834c: mov r10, rcx
    r10 = v11080;

    // 0x14001834f: imul r10, r9
    r10 = t456;

    // 0x140018353: mov r11, r10
    r11 = v11164;

    // 0x140018356: shr r11, 0x20
    r11 = t457;

    // 0x14001835a: mov rcx, r10
    rcx = v11164;

    // 0x14001835d: shr rcx, 0x3c
    rcx = t458;

    // 0x140018361: shr r11, cl
    r11 = t459;

    // 0x140018364: xor r11, r10
    r11 = t460;

    // 0x140018367: imul r11, r9
    r11 = t461;

    // 0x14001836b: xor r11, rax
    r11 = t462;

    // 0x14001836e: shl rdx, 0x3b
    rdx = t463;

    // 0x140018372: or rdx, r8
    rdx = t464;

    // 0x14001837f: imul r8, r11
    r8 = t465;

    // 0x14001838d: xor rcx, rax
    rcx = t466;

    // 0x140018390: xor rcx, r8
    rcx = t467;

    // 0x14001839d: imul rax, r11
    rax = t468;

    // 0x1400183a8: sub r8, rax
    r8 = t469;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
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
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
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
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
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
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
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
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t512;
    *(uint8_t*)0x7fff001fef3e = t513;
    *(uint8_t*)0x7fff001fef3d = t514;
    *(uint8_t*)0x7fff001fef3c = t515;
    *(uint8_t*)0x7fff001fef3b = t516;
    *(uint8_t*)0x7fff001fef3a = t517;
    *(uint8_t*)0x7fff001fef39 = t518;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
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
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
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
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t540;
    *(uint8_t*)0x7fff001fef9e = t541;
    *(uint8_t*)0x7fff001fef9d = t542;
    *(uint8_t*)0x7fff001fef9c = t543;
    *(uint8_t*)0x7fff001fef9b = t544;
    *(uint8_t*)0x7fff001fef9a = t545;
    *(uint8_t*)0x7fff001fef99 = t546;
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
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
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

    // 0x1404952e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14121536e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14121537f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141724b48: push rbp
    *(uint8_t*)0x7fff001fee37 = t526;
    *(uint8_t*)0x7fff001fee36 = t527;
    *(uint8_t*)0x7fff001fee35 = t528;
    *(uint8_t*)0x7fff001fee34 = t529;
    *(uint8_t*)0x7fff001fee33 = t530;
    *(uint8_t*)0x7fff001fee32 = t531;
    *(uint8_t*)0x7fff001fee31 = t532;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141724b5b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141724b99: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xdab000;

    // 0x141724bb7: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x2207c40;

    // 0x141724bed: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xb4cd6d1cab4a1ac5;

    // 0x141724bfe: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xb4cd6d1cab4a1ac6;

    // 0x141724c13: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xdfed4c2ec765f17c;

    // 0x141724c1a: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141724c27: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xdfed4c2ec765f17b;

    // 0x141724c2d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2958;

    // 0x141724c71: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v3087;

    // 0x141724c7f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3106;

    // 0x141724c86: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x141724c98: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0xdab000;

    // 0x141724c9c: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x90;

    // 0x141724cb6: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141724cbc: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2897;

    // 0x141724ce7: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3263;

    // 0x141724cfb: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x98;

    // 0x141724d18: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141724d23: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3307;

    // 0x141724d2d: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3363;

    // 0x141724d38: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t561;
    *(uint8_t*)0x7fff001fed3e = t562;
    *(uint8_t*)0x7fff001fed3d = t563;
    *(uint8_t*)0x7fff001fed3c = t564;
    *(uint8_t*)0x7fff001fed3b = t565;
    *(uint8_t*)0x7fff001fed3a = t566;
    *(uint8_t*)0x7fff001fed39 = t567;
    *(uint64_t*)0x7fff001fed38 = v3376;

    // 0x141724d46: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t568;
    *(uint8_t*)0x7fff001fed7e = t569;
    *(uint8_t*)0x7fff001fed7d = t570;
    *(uint8_t*)0x7fff001fed7c = t571;
    *(uint8_t*)0x7fff001fed7b = t572;
    *(uint8_t*)0x7fff001fed7a = t573;
    *(uint8_t*)0x7fff001fed79 = t574;
    *(uint64_t*)0x7fff001fed78 = v3389;

    // 0x141724d54: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3402;

    // 0x141724d69: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t575;
    *(uint8_t*)0x7fff001fed16 = t576;
    *(uint8_t*)0x7fff001fed15 = t577;
    *(uint8_t*)0x7fff001fed14 = t578;
    *(uint8_t*)0x7fff001fed13 = t579;
    *(uint8_t*)0x7fff001fed12 = t580;
    *(uint8_t*)0x7fff001fed11 = t581;
    *(uint64_t*)0x7fff001fed10 = v3417;

    // 0x141724d77: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t582;
    *(uint8_t*)0x7fff001fed0e = t583;
    *(uint8_t*)0x7fff001fed0d = t584;
    *(uint8_t*)0x7fff001fed0c = t585;
    *(uint8_t*)0x7fff001fed0b = t586;
    *(uint8_t*)0x7fff001fed0a = t587;
    *(uint8_t*)0x7fff001fed09 = t588;
    *(uint64_t*)0x7fff001fed08 = v3430;

    // 0x141724d85: mov qword ptr [rbx + rcx], rsi
    *(uint64_t*)0x7fff001fed90 = v3056;

    // 0x141724dc9: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3516;

    // 0x141724e1a: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3415;

    // 0x141724e5f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3698;

    // 0x141724ea5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x76aa47da97d562ed;

    // 0x141724ec0: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3801;

    // 0x141724ec7: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t589;
    *(uint8_t*)0x7fff001fed36 = t590;
    *(uint8_t*)0x7fff001fed35 = t591;
    *(uint8_t*)0x7fff001fed34 = t592;
    *(uint8_t*)0x7fff001fed33 = t593;
    *(uint8_t*)0x7fff001fed32 = t594;
    *(uint8_t*)0x7fff001fed31 = t595;
    *(uint64_t*)0x7fff001fed30 = v3443;

    // 0x141724ed2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3838;

    // 0x141724efc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3865;

    // 0x141724f06: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t596;
    *(uint8_t*)0x7fff001fed4e = t597;
    *(uint8_t*)0x7fff001fed4d = t598;
    *(uint8_t*)0x7fff001fed4c = t599;
    *(uint8_t*)0x7fff001fed4b = t600;
    *(uint8_t*)0x7fff001fed4a = t601;
    *(uint8_t*)0x7fff001fed49 = t602;
    *(uint64_t*)0x7fff001fed48 = v3880;

    // 0x141724f10: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v3899;

    // 0x141724f27: cmp r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x141724f42: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141724f7c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4033;

    // 0x141724f91: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xdab000;

    // 0x141724fa7: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x2207c40;

    // 0x141724fd4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4169;

    // 0x141724fda: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xdab000;

    // 0x141724fef: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x2207c40;

    // 0x141725019: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4287;

    // 0x141725050: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4353;

    // 0x141725076: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x208df22b4bcef382;

    // 0x14172513b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4612;

    // 0x141725195: cmp rax, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1417251a4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4739;

    // 0x1417251b0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4754;

    // 0x1417251bf: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4769;

    // 0x1417251d1: movzx eax, r11b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1417251d5: and edx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1417251da: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v4793;

    // 0x14172520d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t621;
    *(uint8_t*)0x7fff001fede6 = t622;
    *(uint8_t*)0x7fff001fede5 = t623;
    *(uint8_t*)0x7fff001fede4 = t624;
    *(uint8_t*)0x7fff001fede3 = t625;
    *(uint8_t*)0x7fff001fede2 = t626;
    *(uint8_t*)0x7fff001fede1 = t627;
    *(uint64_t*)0x7fff001fede0 = v4864;

    // 0x1417252c1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5075;

    // 0x1417252df: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5115;

    // 0x1417252f0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5144;

    // 0x14172531e: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5035;

    // 0x14172538a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5322;

    // 0x141725398: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5351;

    // 0x141725461: mov ecx, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x14172547e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5620;

    // 0x1417254ca: cmp rax, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x141725544: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v5873;

    // 0x14172555c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5914;

    // 0x141725560: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5739;

    // 0x141725595: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5978;

    // 0x1417255ac: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t637;
    *(uint8_t*)0x7fff001fee46 = t638;
    *(uint8_t*)0x7fff001fee45 = t639;
    *(uint8_t*)0x7fff001fee44 = t640;
    *(uint8_t*)0x7fff001fee43 = t641;
    *(uint8_t*)0x7fff001fee42 = t642;
    *(uint8_t*)0x7fff001fee41 = t643;
    *(uint64_t*)0x7fff001fee40 = v5881;

    // 0x1417255b0: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
    *(uint64_t*)0x7fff001fee48 = v5951;

    // 0x1417255c1: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6054;

    // 0x1417255cf: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t651;
    *(uint8_t*)0x7fff001fee96 = t652;
    *(uint8_t*)0x7fff001fee95 = t653;
    *(uint8_t*)0x7fff001fee94 = t654;
    *(uint8_t*)0x7fff001fee93 = t655;
    *(uint8_t*)0x7fff001fee92 = t656;
    *(uint8_t*)0x7fff001fee91 = t657;
    *(uint64_t*)0x7fff001fee90 = v6078;

    // 0x1417255e4: mov qword ptr [r13 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t658;
    *(uint8_t*)0x7fff001feece = t659;
    *(uint8_t*)0x7fff001feecd = t660;
    *(uint8_t*)0x7fff001feecc = t661;
    *(uint8_t*)0x7fff001feecb = t662;
    *(uint8_t*)0x7fff001feeca = t663;
    *(uint8_t*)0x7fff001feec9 = t664;
    *(uint64_t*)0x7fff001feec8 = v6111;

    // 0x141725605: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6140;

    // 0x141725659: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6217;

    // 0x1417256f3: imul edi, ebx, 0x8ee11dbf
    *(bytes<0>*)<sym> = t665;

    // 0x14172573a: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6433;

    // 0x14172579d: mov qword ptr [r13 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v6549;

    // 0x1417257ba: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t673;
    *(uint8_t*)0x7fff001fef9e = t674;
    *(uint8_t*)0x7fff001fef9d = t675;
    *(uint8_t*)0x7fff001fef9c = t676;
    *(uint8_t*)0x7fff001fef9b = t677;
    *(uint8_t*)0x7fff001fef9a = t678;
    *(uint8_t*)0x7fff001fef99 = t679;
    *(uint64_t*)0x7fff001fef98 = v6584;

    // 0x1417257fa: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v6646;

    // 0x141725856: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v6759;

    // 0x1417258ae: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t694;
    *(uint8_t*)0x7fff001fefe6 = t695;
    *(uint8_t*)0x7fff001fefe5 = t696;
    *(uint8_t*)0x7fff001fefe4 = t697;
    *(uint8_t*)0x7fff001fefe3 = t698;
    *(uint8_t*)0x7fff001fefe2 = t699;
    *(uint8_t*)0x7fff001fefe1 = t700;
    *(uint64_t*)0x7fff001fefe0 = v6851;

    // 0x1417258e2: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0x29;
    *(uint64_t*)0x7fff001fefe8 = v6904;

    // 0x140e12e6d: push rbp
    *(uint8_t*)0x7fff001fee37 = t701;
    *(uint8_t*)0x7fff001fee36 = t702;
    *(uint8_t*)0x7fff001fee35 = t703;
    *(uint8_t*)0x7fff001fee34 = t704;
    *(uint8_t*)0x7fff001fee33 = t705;
    *(uint8_t*)0x7fff001fee32 = t706;
    *(uint8_t*)0x7fff001fee31 = t707;
    *(uint64_t*)0x7fff001fee30 = v7063;

    // 0x140e12e88: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7092;

    // 0x140e12ea0: cmp r10, rax
    *(bytes<0>*)<sym> = t708;

    // 0x140e12ea6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7124;

    // 0x140e12eb9: cmp r10, rax
    *(bytes<0>*)<sym> = t709;

    // 0x140e12ec2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7154;

    // 0x140e12f5c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12f9e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12fcc: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x140e12fe3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12ff0: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x140e13021: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t710;
    *(uint8_t*)0x7fff001fee16 = t711;
    *(uint8_t*)0x7fff001fee15 = t712;
    *(uint8_t*)0x7fff001fee14 = t713;
    *(uint8_t*)0x7fff001fee13 = t714;
    *(uint8_t*)0x7fff001fee12 = t715;
    *(uint8_t*)0x7fff001fee11 = t716;
    *(uint64_t*)0x7fff001fee10 = v7567;

    // 0x140e13031: cmp r10, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x140e13087: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v7053;

    // 0x140e13093: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v7691;

    // 0x140e130b1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7603;

    // 0x140e130b8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t718;
    *(uint8_t*)0x7fff001fee06 = t719;
    *(uint8_t*)0x7fff001fee05 = t720;
    *(uint8_t*)0x7fff001fee04 = t721;
    *(uint8_t*)0x7fff001fee03 = t722;
    *(uint8_t*)0x7fff001fee02 = t723;
    *(uint8_t*)0x7fff001fee01 = t724;
    *(uint64_t*)0x7fff001fee00 = v7739;

    // 0x140e1316a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t725;
    *(uint8_t*)0x7fff001fed8e = t726;
    *(uint8_t*)0x7fff001fed8d = t727;
    *(uint8_t*)0x7fff001fed8c = t728;
    *(uint8_t*)0x7fff001fed8b = t729;
    *(uint8_t*)0x7fff001fed8a = t730;
    *(uint8_t*)0x7fff001fed89 = t731;
    *(uint64_t*)0x7fff001fed88 = v7758;

    // 0x140e131a4: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t732;
    *(uint8_t*)0x7fff001fed96 = t733;
    *(uint8_t*)0x7fff001fed95 = t734;
    *(uint8_t*)0x7fff001fed94 = t735;
    *(uint8_t*)0x7fff001fed93 = t736;
    *(uint8_t*)0x7fff001fed92 = t737;
    *(uint8_t*)0x7fff001fed91 = t738;
    *(uint64_t*)0x7fff001fed90 = v8022;

    // 0x140e131ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x140e131f8: and eax, esi
    *(bytes<0>*)<sym> = t740;

    // 0x140e131fa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t741;
    *(uint8_t*)0x7fff001fedce = t742;
    *(uint8_t*)0x7fff001fedcd = t743;
    *(uint8_t*)0x7fff001fedcc = t744;
    *(uint8_t*)0x7fff001fedcb = t745;
    *(uint8_t*)0x7fff001fedca = t746;
    *(uint8_t*)0x7fff001fedc9 = t747;
    *(uint64_t*)0x7fff001fedc8 = v8126;

    // 0x140e1320c: cmp r10, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x140e1320f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t749;
    *(uint8_t*)0x7fff001fee2e = t749;

    // 0x140e1321f: cmp r10, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x140e132d9: mov ecx, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x140e132dc: and ecx, esi
    *(bytes<0>*)<sym> = t752;

    // 0x140e132de: movzx eax, cl
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x140e132e1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t755;
    *(uint8_t*)0x7fff001fed76 = t756;
    *(uint8_t*)0x7fff001fed75 = t757;
    *(uint8_t*)0x7fff001fed74 = t758;
    *(uint8_t*)0x7fff001fed73 = t759;
    *(uint8_t*)0x7fff001fed72 = t760;
    *(uint8_t*)0x7fff001fed71 = t761;
    *(uint64_t*)0x7fff001fed70 = v8385;

    // 0x140e132fc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t762;
    *(uint8_t*)0x7fff001fed66 = t763;
    *(uint8_t*)0x7fff001fed65 = t764;
    *(uint8_t*)0x7fff001fed64 = t765;
    *(uint8_t*)0x7fff001fed63 = t766;
    *(uint8_t*)0x7fff001fed62 = t767;
    *(uint8_t*)0x7fff001fed61 = t768;
    *(uint64_t*)0x7fff001fed60 = v8412;

    // 0x140e13317: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t769;
    *(uint8_t*)0x7fff001fed5e = t770;
    *(uint8_t*)0x7fff001fed5d = t771;
    *(uint8_t*)0x7fff001fed5c = t772;
    *(uint8_t*)0x7fff001fed5b = t773;
    *(uint8_t*)0x7fff001fed5a = t774;
    *(uint8_t*)0x7fff001fed59 = t775;
    *(uint64_t*)0x7fff001fed58 = v8305;

    // 0x140e13350: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t776;
    *(uint8_t*)0x7fff001fed6e = t777;
    *(uint8_t*)0x7fff001fed6d = t778;
    *(uint8_t*)0x7fff001fed6c = t779;
    *(uint8_t*)0x7fff001fed6b = t780;
    *(uint8_t*)0x7fff001fed6a = t781;
    *(uint8_t*)0x7fff001fed69 = t782;
    *(uint64_t*)0x7fff001fed68 = v8512;

    // 0x140e13361: movzx ecx, sil
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x140e13365: and r8d, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x140e1336b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t786;
    *(uint8_t*)0x7fff001fed86 = t787;
    *(uint8_t*)0x7fff001fed85 = t788;
    *(uint8_t*)0x7fff001fed84 = t789;
    *(uint8_t*)0x7fff001fed83 = t790;
    *(uint8_t*)0x7fff001fed82 = t791;
    *(uint8_t*)0x7fff001fed81 = t792;
    *(uint64_t*)0x7fff001fed80 = v8539;

    // 0x140e134a2: mov edx, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x140e134a8: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t793;
    *(uint8_t*)0x7fff001fee2f = t793;

    // 0x140e134af: mov edx, esi
    *(bytes<0>*)<sym> = t794;

    // 0x140e134b4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t795;
    *(uint8_t*)0x7fff001fede6 = t796;
    *(uint8_t*)0x7fff001fede5 = t797;
    *(uint8_t*)0x7fff001fede4 = t798;
    *(uint8_t*)0x7fff001fede3 = t799;
    *(uint8_t*)0x7fff001fede2 = t800;
    *(uint8_t*)0x7fff001fede1 = t801;
    *(uint64_t*)0x7fff001fede0 = v7105;

    // 0x140e134c8: movzx eax, dl
    *(bytes<0>*)<sym> = t802;
    *(bytes<0>*)<sym> = t803;

    // 0x140e134cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t804;
    *(uint8_t*)0x7fff001fedd6 = t805;
    *(uint8_t*)0x7fff001fedd5 = t806;
    *(uint8_t*)0x7fff001fedd4 = t807;
    *(uint8_t*)0x7fff001fedd3 = t808;
    *(uint8_t*)0x7fff001fedd2 = t809;
    *(uint8_t*)0x7fff001fedd1 = t810;
    *(uint64_t*)0x7fff001fedd0 = v8967;

    // 0x140e134e1: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t811;

    // 0x140e134e4: and ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t812;

    // 0x140e134e7: and eax, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x140e134ec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v9014;

    // 0x140e1351c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0x4;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0x45;
    *(uint8_t*)0x7fff001fed7b = 0xea;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0x51;
    *(uint64_t*)0x7fff001fed78 = v9083;

    // 0x140e1352c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t821;
    *(uint8_t*)0x7fff001fedc6 = t822;
    *(uint8_t*)0x7fff001fedc5 = t823;
    *(uint8_t*)0x7fff001fedc4 = t824;
    *(uint8_t*)0x7fff001fedc3 = t825;
    *(uint8_t*)0x7fff001fedc2 = t826;
    *(uint8_t*)0x7fff001fedc1 = t827;
    *(uint64_t*)0x7fff001fedc0 = v8955;

    // 0x140e135fd: mov r14d, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x140e13618: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t828;
    *(uint8_t*)0x7fff001fed9e = t829;
    *(uint8_t*)0x7fff001fed9d = t830;
    *(uint8_t*)0x7fff001fed9c = t831;
    *(uint8_t*)0x7fff001fed9b = t832;
    *(uint8_t*)0x7fff001fed9a = t833;
    *(uint8_t*)0x7fff001fed99 = t834;
    *(uint64_t*)0x7fff001fed98 = v9369;

    // 0x140e13622: movzx eax, r14b
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x140e13626: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t837;
    *(uint8_t*)0x7fff001fee0e = t838;
    *(uint8_t*)0x7fff001fee0d = t839;
    *(uint8_t*)0x7fff001fee0c = t840;
    *(uint8_t*)0x7fff001fee0b = t841;
    *(uint8_t*)0x7fff001fee0a = t842;
    *(uint8_t*)0x7fff001fee09 = t843;
    *(uint64_t*)0x7fff001fee08 = v9392;

    // 0x140e13662: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t844;
    *(uint8_t*)0x7fff001fee26 = t845;
    *(uint8_t*)0x7fff001fee25 = t846;
    *(uint8_t*)0x7fff001fee24 = t847;
    *(uint8_t*)0x7fff001fee23 = t848;
    *(uint8_t*)0x7fff001fee22 = t849;
    *(uint8_t*)0x7fff001fee21 = t850;
    *(uint64_t*)0x7fff001fee20 = v9466;

    // 0x140e1366b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t851;
    *(uint8_t*)0x7fff001fedbe = t852;
    *(uint8_t*)0x7fff001fedbd = t853;
    *(uint8_t*)0x7fff001fedbc = t854;
    *(uint8_t*)0x7fff001fedbb = t855;
    *(uint8_t*)0x7fff001fedba = t856;
    *(uint8_t*)0x7fff001fedb9 = t857;
    *(uint64_t*)0x7fff001fedb8 = v9479;

    // 0x140e13677: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t858;
    *(uint8_t*)0x7fff001fedae = t859;
    *(uint8_t*)0x7fff001fedad = t860;
    *(uint8_t*)0x7fff001fedac = t861;
    *(uint8_t*)0x7fff001fedab = t862;
    *(uint8_t*)0x7fff001fedaa = t863;
    *(uint8_t*)0x7fff001feda9 = t864;
    *(uint64_t*)0x7fff001feda8 = v9492;

    // 0x140e13686: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t865;
    *(uint8_t*)0x7fff001feda6 = t866;
    *(uint8_t*)0x7fff001feda5 = t867;
    *(uint8_t*)0x7fff001feda4 = t868;
    *(uint8_t*)0x7fff001feda3 = t869;
    *(uint8_t*)0x7fff001feda2 = t870;
    *(uint8_t*)0x7fff001feda1 = t871;
    *(uint64_t*)0x7fff001feda0 = v9505;

    // 0x140e13695: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t872;
    *(uint8_t*)0x7fff001fedee = t873;
    *(uint8_t*)0x7fff001feded = t874;
    *(uint8_t*)0x7fff001fedec = t875;
    *(uint8_t*)0x7fff001fedeb = t876;
    *(uint8_t*)0x7fff001fedea = t877;
    *(uint8_t*)0x7fff001fede9 = t878;
    *(uint64_t*)0x7fff001fede8 = v9518;

    // 0x140e136a1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v9531;

    // 0x140e136b4: mov qword ptr [r12 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = t886;
    *(uint8_t*)0x7fff001ff00e = t887;
    *(uint8_t*)0x7fff001ff00d = t888;
    *(uint8_t*)0x7fff001ff00c = t889;
    *(uint8_t*)0x7fff001ff00b = t890;
    *(uint8_t*)0x7fff001ff00a = t891;
    *(uint8_t*)0x7fff001ff009 = t892;
    *(uint64_t*)0x7fff001ff008 = v9546;

    // 0x140e136d1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e19569ead9834df;

    // 0x140e1372e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9647;

    // 0x140e13735: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t893;
    *(uint8_t*)0x7fff001fee16 = t894;
    *(uint8_t*)0x7fff001fee15 = t895;
    *(uint8_t*)0x7fff001fee14 = t896;
    *(uint8_t*)0x7fff001fee13 = t897;
    *(uint8_t*)0x7fff001fee12 = t898;
    *(uint8_t*)0x7fff001fee11 = t899;
    *(uint64_t*)0x7fff001fee10 = v9731;

    // 0x140e1377f: and edi, 0xa5dc75b
    *(bytes<0>*)<sym> = t900;

    // 0x140e13785: cmp rsi, rdx
    *(bytes<0>*)<sym> = t901;

    // 0x140e13788: adc r10d, 0
    *(bytes<0>*)<sym> = t902;

    // 0x140e1378f: cmp rsi, rax
    *(bytes<0>*)<sym> = t903;

    // 0x140e13792: sbb r10d, edi
    *(bytes<0>*)<sym> = t904;

    // 0x140e13795: add r10d, 0x52ee3ad
    *(bytes<0>*)<sym> = t905;

    // 0x140e137a3: movzx r15d, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t906;

    // 0x140e137ab: and ebx, 1
    *(bytes<0>*)<sym> = t907;

    // 0x140e137c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t908;
    *(uint8_t*)0x7fff001fee26 = t909;
    *(uint8_t*)0x7fff001fee25 = t910;
    *(uint8_t*)0x7fff001fee24 = t911;
    *(uint8_t*)0x7fff001fee23 = t912;
    *(uint8_t*)0x7fff001fee22 = t913;
    *(uint8_t*)0x7fff001fee21 = t914;
    *(uint64_t*)0x7fff001fee20 = v9920;

    // 0x140e137d1: mov edx, r9d
    *(bytes<0>*)<sym> = t915;

    // 0x140e137d4: and edx, edi
    *(bytes<0>*)<sym> = t916;

    // 0x140e137d6: add edx, edx
    *(bytes<0>*)<sym> = t917;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    *(bytes<0>*)<sym> = t918;

    // 0x140e137e1: and r12d, esi
    *(bytes<0>*)<sym> = t919;

    // 0x140e137e4: neg edx
    *(bytes<0>*)<sym> = t920;

    // 0x140e137e6: add edx, r9d
    *(bytes<0>*)<sym> = t921;

    // 0x140e137e9: add edx, 0x42ecbeb
    *(bytes<0>*)<sym> = t922;

    // 0x140e137ef: and edx, esi
    *(bytes<0>*)<sym> = t923;

    // 0x140e137ff: and r8d, 0x1ceff830
    *(bytes<0>*)<sym> = t924;

    // 0x140e13809: cmp r12d, edi
    *(bytes<0>*)<sym> = t925;

    // 0x140e13812: cmp edx, r12d
    *(bytes<0>*)<sym> = t926;

    // 0x140e13819: add r14d, r13d
    *(bytes<0>*)<sym> = t927;

    // 0x140e13822: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t928;

    // 0x140e13828: and ecx, esi
    *(bytes<0>*)<sym> = t929;

    // 0x140e1382a: sub eax, r8d
    *(bytes<0>*)<sym> = t930;

    // 0x140e1382d: sub eax, edi
    *(bytes<0>*)<sym> = t931;

    // 0x140e1382f: and esi, eax
    *(bytes<0>*)<sym> = t932;

    // 0x140e1383c: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t933;

    // 0x140e13849: cmp ecx, r12d
    *(bytes<0>*)<sym> = t934;

    // 0x140e13853: cmp esi, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x140e13858: or r8d, edi
    *(bytes<0>*)<sym> = t936;

    // 0x140e1385b: neg r8d
    *(bytes<0>*)<sym> = t937;

    // 0x140e1385e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t938;

    // 0x140e13885: movzx eax, r14b
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x140e1395f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t941;
    *(uint8_t*)0x7fff001fee46 = t942;
    *(uint8_t*)0x7fff001fee45 = t943;
    *(uint8_t*)0x7fff001fee44 = t944;
    *(uint8_t*)0x7fff001fee43 = t945;
    *(uint8_t*)0x7fff001fee42 = t946;
    *(uint8_t*)0x7fff001fee41 = t947;
    *(uint64_t*)0x7fff001fee40 = v10486;

    // 0x140e13963: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t948;
    *(uint8_t*)0x7fff001fee4e = t949;
    *(uint8_t*)0x7fff001fee4d = t950;
    *(uint8_t*)0x7fff001fee4c = t951;
    *(uint8_t*)0x7fff001fee4b = t952;
    *(uint8_t*)0x7fff001fee4a = t953;
    *(uint8_t*)0x7fff001fee49 = t954;
    *(uint64_t*)0x7fff001fee48 = v10308;

    // 0x140e13968: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t955;
    *(uint8_t*)0x7fff001fee76 = t956;
    *(uint8_t*)0x7fff001fee75 = t957;
    *(uint8_t*)0x7fff001fee74 = t958;
    *(uint8_t*)0x7fff001fee73 = t959;
    *(uint8_t*)0x7fff001fee72 = t960;
    *(uint8_t*)0x7fff001fee71 = t961;
    *(uint64_t*)0x7fff001fee70 = v10356;

    // 0x140e1396d: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10448;

    // 0x140e139ce: movzx ecx, sil
    *(bytes<0>*)<sym> = t962;
    *(bytes<0>*)<sym> = t963;

    // 0x140e139e0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t964;
    *(uint8_t*)0x7fff001fef46 = t965;
    *(uint8_t*)0x7fff001fef45 = t966;
    *(uint8_t*)0x7fff001fef44 = t967;
    *(uint8_t*)0x7fff001fef43 = t968;
    *(uint8_t*)0x7fff001fef42 = t969;
    *(uint8_t*)0x7fff001fef41 = t970;
    *(uint64_t*)0x7fff001fef40 = v10642;

    // 0x140e13a49: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t971;
    *(uint8_t*)0x7fff001fef96 = t972;
    *(uint8_t*)0x7fff001fef95 = t973;
    *(uint8_t*)0x7fff001fef94 = t974;
    *(uint8_t*)0x7fff001fef93 = t975;
    *(uint8_t*)0x7fff001fef92 = t976;
    *(uint8_t*)0x7fff001fef91 = t977;
    *(uint64_t*)0x7fff001fef90 = v10775;

    // 0x140e13a54: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t978;
    *(uint8_t*)0x7fff001fef9e = t979;
    *(uint8_t*)0x7fff001fef9d = t980;
    *(uint8_t*)0x7fff001fef9c = t981;
    *(uint8_t*)0x7fff001fef9b = t982;
    *(uint8_t*)0x7fff001fef9a = t983;
    *(uint8_t*)0x7fff001fef99 = t984;
    *(uint64_t*)0x7fff001fef98 = v10794;

    // 0x140e13a6f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t985;
    *(uint8_t*)0x7fff001fefb6 = t986;
    *(uint8_t*)0x7fff001fefb5 = t987;
    *(uint8_t*)0x7fff001fefb4 = t988;
    *(uint8_t*)0x7fff001fefb3 = t989;
    *(uint8_t*)0x7fff001fefb2 = t990;
    *(uint8_t*)0x7fff001fefb1 = t991;
    *(uint64_t*)0x7fff001fefb0 = v10831;

    // 0x140e13aa3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t992;
    *(uint8_t*)0x7fff001fefde = t993;
    *(uint8_t*)0x7fff001fefdd = t994;
    *(uint8_t*)0x7fff001fefdc = t995;
    *(uint8_t*)0x7fff001fefdb = t996;
    *(uint8_t*)0x7fff001fefda = t997;
    *(uint8_t*)0x7fff001fefd9 = t998;
    *(uint64_t*)0x7fff001fefd8 = v10876;

    // 0x140e13ab8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t999;
    *(uint8_t*)0x7fff001fefe6 = t1000;
    *(uint8_t*)0x7fff001fefe5 = t1001;
    *(uint8_t*)0x7fff001fefe4 = t1002;
    *(uint8_t*)0x7fff001fefe3 = t1003;
    *(uint8_t*)0x7fff001fefe2 = t1004;
    *(uint8_t*)0x7fff001fefe1 = t1005;
    *(uint64_t*)0x7fff001fefe0 = v10897;

    // 0x14039160b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140391610;

    // 0x140391618: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x14039161c;

    // 0xe05382b7319af8f7: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1006;
    *(uint8_t*)0x502f5d5772a6abb8 = t1006;

    // 0xe05382b7319af8f9: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1007;
    *(uint8_t*)0x502f5d5772a6abb8 = t1007;

    // 0xe05382b7319af8fb: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1008;
    *(uint8_t*)0x502f5d5772a6abb8 = t1008;

    // 0xe05382b7319af8fd: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1009;
    *(uint8_t*)0x502f5d5772a6abb8 = t1009;

    // 0xe05382b7319af8ff: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1010;
    *(uint8_t*)0x502f5d5772a6abb8 = t1010;

    // 0xe05382b7319af901: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1011;
    *(uint8_t*)0x502f5d5772a6abb8 = t1011;

    // 0xe05382b7319af903: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1012;
    *(uint8_t*)0x502f5d5772a6abb8 = t1012;

    // 0xe05382b7319af905: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1013;
    *(uint8_t*)0x502f5d5772a6abb8 = t1013;

    // 0xe05382b7319af907: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1014;
    *(uint8_t*)0x502f5d5772a6abb8 = t1014;

    // 0xe05382b7319af909: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1015;
    *(uint8_t*)0x502f5d5772a6abb8 = t1015;

    // 0xe05382b7319af90b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1016;
    *(uint8_t*)0x502f5d5772a6abb8 = t1016;

    // 0xe05382b7319af90d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1017;
    *(uint8_t*)0x502f5d5772a6abb8 = t1017;

    // 0xe05382b7319af90f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1018;
    *(uint8_t*)0x502f5d5772a6abb8 = t1018;

    // 0xe05382b7319af911: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1019;
    *(uint8_t*)0x502f5d5772a6abb8 = t1019;

    // 0xe05382b7319af913: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1020;
    *(uint8_t*)0x502f5d5772a6abb8 = t1020;

    // 0xe05382b7319af915: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1021;
    *(uint8_t*)0x502f5d5772a6abb8 = t1021;

    // 0xe05382b7319af917: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1022;
    *(uint8_t*)0x502f5d5772a6abb8 = t1022;

    // 0xe05382b7319af919: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1023;
    *(uint8_t*)0x502f5d5772a6abb8 = t1023;

    // 0xe05382b7319af91b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1024;
    *(uint8_t*)0x502f5d5772a6abb8 = t1024;

    // 0xe05382b7319af91d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1025;
    *(uint8_t*)0x502f5d5772a6abb8 = t1025;

    // 0xe05382b7319af91f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1026;
    *(uint8_t*)0x502f5d5772a6abb8 = t1026;

    // 0xe05382b7319af921: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1027;
    *(uint8_t*)0x502f5d5772a6abb8 = t1027;

    // 0xe05382b7319af923: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1028;
    *(uint8_t*)0x502f5d5772a6abb8 = t1028;

    // 0xe05382b7319af925: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1029;
    *(uint8_t*)0x502f5d5772a6abb8 = t1029;

    // 0xe05382b7319af927: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1030;
    *(uint8_t*)0x502f5d5772a6abb8 = t1030;

    // 0xe05382b7319af929: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1031;
    *(uint8_t*)0x502f5d5772a6abb8 = t1031;

    // 0xe05382b7319af92b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1032;
    *(uint8_t*)0x502f5d5772a6abb8 = t1032;

    // 0xe05382b7319af92d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1033;
    *(uint8_t*)0x502f5d5772a6abb8 = t1033;

    // 0xe05382b7319af92f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1034;
    *(uint8_t*)0x502f5d5772a6abb8 = t1034;

    // 0xe05382b7319af931: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1035;
    *(uint8_t*)0x502f5d5772a6abb8 = t1035;

    // 0xe05382b7319af933: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1036;
    *(uint8_t*)0x502f5d5772a6abb8 = t1036;

    // 0xe05382b7319af935: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1037;
    *(uint8_t*)0x502f5d5772a6abb8 = t1037;

    // 0xe05382b7319af937: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1038;
    *(uint8_t*)0x502f5d5772a6abb8 = t1038;

    // 0xe05382b7319af939: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1039;
    *(uint8_t*)0x502f5d5772a6abb8 = t1039;

    // 0xe05382b7319af93b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1040;
    *(uint8_t*)0x502f5d5772a6abb8 = t1040;

    // 0xe05382b7319af93d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1041;
    *(uint8_t*)0x502f5d5772a6abb8 = t1041;

    // 0xe05382b7319af93f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1042;
    *(uint8_t*)0x502f5d5772a6abb8 = t1042;

    // 0xe05382b7319af941: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1043;
    *(uint8_t*)0x502f5d5772a6abb8 = t1043;

    // 0xe05382b7319af943: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1044;
    *(uint8_t*)0x502f5d5772a6abb8 = t1044;

    // 0xe05382b7319af945: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1045;
    *(uint8_t*)0x502f5d5772a6abb8 = t1045;

    // 0xe05382b7319af947: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t1046;
    *(uint8_t*)0x502f5d5772a6abb8 = t1046;
```
