# Devirtualized pseudocode — chain driver_14046e060

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e060` |
| seed | `0xf198167b492d514c` |
| insns_emulated | `4000` |
| expected_insns | `1630` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3fed04303c842212` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1524 |
| raw mem_writes | 6357 |
| stmts after lifting | 3406 |
| constant-only writes before fold | 1528 |
| constant-only writes after fold  | 1528 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 853 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x3fed04303c841048
   rcx = 0xf6965c3ec9f2649a
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3fed04303c842214
```

## CSE common sub-expressions

```
    t1 = (v4136 ^ v4134)
    t2 = (v4138 * v4134)
    t3 = (v4149 >> 0x3c)
    t4 = (v4158 >> 0x20)
    t5 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
    t6 = (v4167 ^ v4145)
    t7 = (v4183 ^ v4181)
    t8 = (v4185 * v4181)
    t9 = (v4196 >> 0x3c)
   t10 = (v4205 >> 0x20)
   t11 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t12 = (v4174 * v4134)
   t13 = (v4214 ^ v4192)
   t14 = (v4225 * v4181)
   t15 = (v4221 ^ v4232)
   t16 = concat(0x0, ((v4291 == 1) ? 0x1 : 0x0))
   t17 = (v4319 ^ v4306)
   t18 = (v4321 * v4306)
   t19 = (v4332 >> 0x3c)
   t20 = (v4341 >> 0x20)
   t21 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t22 = (v4350 ^ v4328)
   t23 = (v4357 * v4306)
   t24 = (v4364 ^ v4232)
   t25 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t26 = (v4414 ^ v4412)
   t27 = (v4416 * v4412)
   t28 = (v4427 >> 0x3c)
   t29 = (v4436 >> 0x20)
   t30 = (v4438 >> (zext<64>(extract<7:0>(v4429)) & 0x3f))
   t31 = (v4445 ^ v4423)
   t32 = (v4452 * v4412)
   t33 = (v4459 ^ v4232)
   t34 = concat(0x0, ((v4485 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4498)
   t36 = zext<?>(v4501)
   t37 = zext<?>(v4509)
   t38 = zext<?>(v4512)
   t39 = zext<?>(v4520)
   t40 = zext<?>(v4528)
   t41 = zext<?>(v4536)
   t42 = (v4555 << 0x30)
   t43 = zext<?>(v4564)
   t44 = zext<?>(v4569)
   t45 = (v4570 << 0x2d)
   t46 = (v4577 | v4557)
   t47 = (v4593 ^ v4591)
   t48 = (v4595 * v4591)
   t49 = (v4606 >> 0x3c)
   t50 = (v4615 >> 0x20)
   t51 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t52 = (v4624 ^ v4602)
   t53 = (v4640 ^ v4638)
   t54 = (v4644 * v4638)
   t55 = (v4655 >> 0x3c)
   t56 = (v4664 >> 0x20)
   t57 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t58 = (v4631 * v4591)
   t59 = (v4673 ^ v4651)
   t60 = (v4684 * v4638)
   t61 = zext<?>(v4695)
   t62 = zext<?>(v4698)
   t63 = zext<?>(v4708)
   t64 = (v4680 ^ v4691)
   t65 = concat(0x0, ((v4747 == 1) ? 0x1 : 0x0))
   t66 = (v4771 ^ v4758)
   t67 = (v4773 * v4758)
   t68 = (v4784 >> 0x3c)
   t69 = (v4793 >> 0x20)
   t70 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t71 = (v4802 ^ v4780)
   t72 = (v4822 * v4758)
   t73 = (v4829 ^ v4730)
   t74 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4870)
   t76 = (v4882 ^ v4880)
   t77 = (v4884 * v4880)
   t78 = (v4895 >> 0x3c)
   t79 = (v4904 >> 0x20)
   t80 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t81 = (v4913 ^ v4891)
   t82 = (v4920 * v4880)
   t83 = (v4927 ^ v4730)
   t84 = concat(0x0, ((v4953 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4966)
   t86 = zext<?>(v4974)
   t87 = zext<?>(v4982)
   t88 = zext<?>(v4990)
   t89 = zext<?>(v4995)
   t90 = zext<?>(v5003)
   t91 = (v5013 - v4809)
   t92 = (v5023 - v5011)
   t93 = (v5025 * v5004)
   t94 = (v5033 + v5015)
   t95 = (v5047 * v5004)
   t96 = (v3755 + v5049)
   t97 = (v5053 + 0xffffffffffffffcc)
   t98 = (v5063 * v5004)
   t99 = (v3755 + v5065)
  t100 = (v5069 + 0xffffffffffffffd0)
  t101 = (v5079 * v5004)
  t102 = (v3755 + v5081)
  t103 = (v5085 + 0xffffffffffffffc8)
  t104 = (v5095 * v5004)
  t105 = (v3755 + v5097)
  t106 = (v5101 + 0xffffffffffffff60)
  t107 = (v5111 * v5004)
  t108 = (v3755 + v5113)
  t109 = (v5128 + 0xffffffffffffff58)
  t110 = (v5140 >> 0x18)
  t111 = zext<?>(v5160)
  t112 = zext<?>(v5163)
  t113 = zext<?>(v5173)
  t114 = zext<?>(v5347)
  t115 = zext<?>(v5350)
  t116 = zext<?>(v5365)
  t117 = zext<?>(v5375)
  t118 = (v5174 << 0x18)
  t119 = zext<?>(v5390)
  t120 = zext<?>(v5393)
  t121 = (v5383 | v5394)
  t122 = (v5138 >> 0x30)
  t123 = zext<?>(v5426)
  t124 = zext<?>(v5431)
  t125 = concat(extract<63:16>(v5432), (extract<15:0>(v5431) + zext<?>(v5441)))
  t126 = concat(extract<63:16>(v5419), ((extract<15:0>(v5419) + extract<15:0>(v4536)) + zext<?>(v5457)))
  t127 = zext<?>(v5471)
  t128 = (v5472 << 0x30)
  t129 = (v5412 & v5487)
  t130 = (v5489 | v5480)
  t131 = (v5598 * v5004)
  t132 = (v5606 - v5590)
  t133 = (v5618 + v5610)
  t134 = (v5496 >> 0x23)
  t135 = (v5809 ^ v5805)
  t136 = (v5811 * v5805)
  t137 = (v5822 >> 0x3c)
  t138 = (v5831 >> 0x20)
  t139 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t140 = (v5849 ^ v5847)
  t141 = (v5853 * v5847)
  t142 = (v5864 >> 0x3c)
  t143 = (v5873 >> 0x20)
  t144 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
  t145 = (v5840 ^ v5818)
  t146 = (v5889 * v5805)
  t147 = (v5882 ^ v5860)
  t148 = (v5900 * v5847)
  t149 = (v5913 ^ v5911)
  t150 = (v5915 * v5911)
  t151 = (v5926 >> 0x3c)
  t152 = (v5935 >> 0x20)
  t153 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t154 = (v5944 ^ v5922)
  t155 = (v5951 * v5911)
  t156 = (v5958 ^ v5907)
  t157 = (v5971 ^ v5969)
  t158 = (v5973 * v5969)
  t159 = (v5984 >> 0x3c)
  t160 = (v5993 >> 0x20)
  t161 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t162 = (v6009 ^ v5962)
  t163 = (v6002 ^ v5980)
  t164 = (v6018 * v5969)
  t165 = (v6025 ^ v5907)
  t166 = (v6036 ^ v6029)
  t167 = (v5896 ^ v5907)
  t168 = (v6063 + v6045)
  t169 = (v6038 | v6011)
  t170 = concat(0x0, ((v6085 == 1) ? 0x1 : 0x0))
  t171 = (v6091 ^ v6089)
  t172 = (v6093 * v6089)
  t173 = (v6104 >> 0x3c)
  t174 = (v6113 >> 0x20)
  t175 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
  t176 = (v6122 ^ v6100)
  t177 = (v6129 * v6089)
  t178 = (v6136 ^ v5907)
  t179 = concat(0x0, ((v6155 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6161)
  t181 = (v6065 * v6162)
  t182 = (v6206 - v6180)
  t183 = (v6218 * v5851)
  t184 = (v6231 ^ v6229)
  t185 = (v6235 * v6229)
  t186 = (v6246 >> 0x3c)
  t187 = (v6255 >> 0x20)
  t188 = (v6257 >> (zext<64>(extract<7:0>(v6248)) & 0x3f))
  t189 = (v6264 ^ v6242)
  t190 = (v6285 * v6229)
  t191 = (v6298 ^ v6296)
  t192 = (v6300 * v6296)
  t193 = (v6311 >> 0x3c)
  t194 = (v6320 >> 0x20)
  t195 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t196 = (v6329 ^ v6307)
  t197 = (v6336 * v6296)
  t198 = (v6292 ^ v6343)
  t199 = (v6356 ^ v6354)
  t200 = (v6358 * v6354)
  t201 = (v6369 >> 0x3c)
  t202 = (v6378 >> 0x20)
  t203 = (v6380 >> (zext<64>(extract<7:0>(v6371)) & 0x3f))
  t204 = (v6394 ^ v6347)
  t205 = (v6387 ^ v6365)
  t206 = (v6403 * v6354)
  t207 = (v6410 ^ v6343)
  t208 = (v6421 ^ v6414)
  t209 = (v6443 - v6283)
  t210 = (v6445 + 0x4bf73)
  t211 = (v6430 | v6396)
  t212 = concat(extract<63:8>(v6480), ((v6485 == 1) ? 0x1 : 0x0))
  t213 = (v6502 ^ v6500)
  t214 = (v6515 * v6500)
  t215 = (v6526 >> 0x3c)
  t216 = (v6535 >> 0x20)
  t217 = (v6537 >> (zext<64>(extract<7:0>(v6528)) & 0x3f))
  t218 = concat(extract<63:8>(v6480), 0x0)
  t219 = (v6544 ^ v6522)
  t220 = (v6571 * v6500)
  t221 = (v6578 ^ v6343)
  t222 = (v6589 ^ v6582)
  t223 = concat(0x0, ((v6596 == 1) ? 0x1 : 0x0))
  t224 = (v6233 ^ v6635)
  t225 = (v6637 * v6635)
  t226 = (v6648 >> 0x3c)
  t227 = (v6657 >> 0x20)
  t228 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
  t229 = (v6666 ^ v6644)
  t230 = (v6673 * v6635)
  t231 = (v6680 ^ v6343)
  t232 = (v6702 - v6283)
  t233 = (v6720 + v6712)
  t234 = (v6732 ^ v6730)
  t235 = (v6734 * v6730)
  t236 = (v6745 >> 0x3c)
  t237 = (v6754 >> 0x20)
  t238 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t239 = (v6763 ^ v6741)
  t240 = (v6770 * v6730)
  t241 = (v6777 ^ v4232)
  t242 = (v6812 ^ v6810)
  t243 = (v6814 * v6810)
  t244 = (v6825 >> 0x3c)
  t245 = (v6834 >> 0x20)
  t246 = (v6838 >> (zext<64>(extract<7:0>(v6827)) & 0x3f))
  t247 = (v6845 ^ v6836)
  t248 = (v6862 * v6810)
  t249 = (v6869 ^ v4730)
  t250 = (v6938 - v6930)
  t251 = (v6950 - v6283)
  t252 = (v6993 + v6788)
  t253 = (v7037 ^ v7033)
  t254 = (v7039 * v7033)
  t255 = (v7050 >> 0x3c)
  t256 = (v7059 >> 0x20)
  t257 = (v7061 >> (zext<64>(extract<7:0>(v7052)) & 0x3f))
  t258 = (v7075 + v7025)
  t259 = (v7068 ^ v7046)
  t260 = (v7085 * v7033)
  t261 = (v7098 ^ v7096)
  t262 = (v7100 * v7096)
  t263 = (v7111 >> 0x3c)
  t264 = (v7120 >> 0x20)
  t265 = (v7122 >> (zext<64>(extract<7:0>(v7113)) & 0x3f))
  t266 = (v7129 ^ v7107)
  t267 = (v7136 * v7096)
  t268 = (v7092 ^ v7143)
  t269 = concat(0x0, ((v7195 == 1) ? 0x1 : 0x0))
  t270 = (v7208 ^ v7206)
  t271 = (v7210 * v7206)
  t272 = (v7221 >> 0x3c)
  t273 = (v7230 >> 0x20)
  t274 = (v7232 >> (zext<64>(extract<7:0>(v7223)) & 0x3f))
  t275 = (v7239 ^ v7217)
  t276 = (v7246 * v7206)
  t277 = (v7253 ^ v7143)
  t278 = concat(0x0, ((v7279 == 1) ? 0x1 : 0x0))
  t279 = (v7304 ^ v7302)
  t280 = (v7306 * v7302)
  t281 = (v7317 >> 0x3c)
  t282 = (v7326 >> 0x20)
  t283 = (v7328 >> (zext<64>(extract<7:0>(v7319)) & 0x3f))
  t284 = (v7335 ^ v7313)
  t285 = (v7378 * v7302)
  t286 = zext<?>(v7389)
  t287 = concat(extract<63:8>(v7390), (((v7195 == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v7390), 0x0)
  t289 = (v7385 ^ v7143)
  t290 = concat(0x0, ((v7428 == 1) ? 0x1 : 0x0))
  t291 = (v7441 ^ v7439)
  t292 = (v7443 * v7439)
  t293 = (v7454 >> 0x3c)
  t294 = (v7463 >> 0x20)
  t295 = (v7465 >> (zext<64>(extract<7:0>(v7456)) & 0x3f))
  t296 = (v7472 ^ v7450)
  t297 = (v7502 * v7439)
  t298 = (v7509 ^ v7143)
  t299 = (v7531 - v6283)
  t300 = (v7575 + v7567)
  t301 = (v6930 + v2792)
  t302 = (v7609 + v7601)
  t303 = (v7664 & v7666)
  t304 = (v7668 + v7668)
  t305 = (v7666 + v7683)
  t306 = (v7685 - v7675)
  t307 = (v7687 & v7697)
  t308 = (v7706 >> 0x2a)
  t309 = (v7666 >> 0x29)
  t310 = zext<?>(v7722)
  t311 = zext<?>(v7738)
  t312 = (v7689 & v7697)
  t313 = zext<?>(v7762)
  t314 = zext<?>(v7771)
  t315 = (v7772 << 0x2a)
  t316 = (v7780 | v7747)
  t317 = (v7794 - v7787)
  t318 = (v7832 * v7796)
  t319 = (v7787 + v7834)
  t320 = -(v7838)
  t321 = (v7796 - v7834)
  t322 = (v6854 - v7787)
  t323 = (v7876 - v7834)
  t324 = (v8399 & v8401)
  t325 = (v8403 + v8403)
  t326 = (v8401 + v8418)
  t327 = (v8420 - v8410)
  t328 = (v8434 - v8392)
  t329 = (v8444 * v8448)
  t330 = (v8392 + v8450)
  t331 = (v8422 & v8462)
  t332 = (v8471 >> 0x27)
  t333 = (v8401 >> 0x26)
  t334 = zext<?>(v8487)
  t335 = zext<?>(v8503)
  t336 = (v8424 & v8462)
  t337 = zext<?>(v8527)
  t338 = zext<?>(v8536)
  t339 = (v8537 << 0x27)
  t340 = (v8512 - v8454)
  t341 = (v8552 + v8545)
  t342 = (v8446 - v8574)
  t343 = (v8592 * v8590)
  t344 = (v8598 * v8590)
  t345 = (v8594 - v8454)
  t346 = (v8614 - v8454)
  t347 = (v8600 - v8454)
  t348 = (v8710 + 0xffffffffffffff70)
  t349 = (v8857 + v8838)
  t350 = (v8903 * v8859)
  t351 = (v8916 + v8928)
  t352 = (v9110 - v9108)
  t353 = (v9167 + v9108)
  t354 = zext<?>(v9335)
  t355 = zext<?>(v9340)
  t356 = zext<?>(v9350)
  t357 = zext<?>(v9360)
  t358 = concat(0x0, ((v9381 == 0) ? 0x1 : 0x0))
  t359 = concat(0x0, (((~(v9394) & ~(v9398)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9402)
  t361 = zext<?>(v9405)
  t362 = zext<?>(v9416)
  t363 = zext<?>(v9425)
  t364 = (v9434 << 0x18)
  t365 = (v9436 + v5394)
  t366 = zext<?>(v9451)
  t367 = concat(0x0, ((v9463 == 1) ? 0x1 : 0x0))
  t368 = concat(0x0, ((v9483 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v9487)
  t370 = zext<?>(v9495)
  t371 = zext<?>(v9510)
  t372 = concat(0x0, ((v9517 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v9521)
  t374 = concat(0x0, (((~(v9538) & ~(v9542)) == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v9563)
  t376 = zext<?>(v9571)
  t377 = (v9572 << 0x30)
  t378 = (v9443 & v9587)
  t379 = (v9589 - v9327)
  t380 = (v9596 + v9580)
  t381 = (v9297 - v9323)
  t382 = (v9720 - v9712)
  t383 = (v9704 - v9712)
  t384 = (v9795 | v6480)
  t385 = concat(extract<63:8>(v9797), ((v9802 == 0) ? 0x1 : 0x0))
  t386 = concat(extract<63:8>(v9797), (((v9802 == 0) ? 0x1 : 0x0) | 0x1))
  t387 = zext<?>(v9816)
  t388 = zext<?>(v9819)
  t389 = zext<?>(v9838)
  t390 = (v9846 * v9853)
  t391 = (v9861 * v9859)
  t392 = (v9863 + v6233)
  t393 = (v9884 * v9853)
  t394 = (v9877 + v9886)
  t395 = (v9855 * v9898)
  t396 = (v9904 + v9890)
  t397 = (v9914 * v9859)
  t398 = (v9906 + v9900)
  t399 = (v9916 + v9900)
  t400 = zext<?>(v10016)
  t401 = zext<?>(v10026)
  t402 = zext<?>(v10059)
  t403 = zext<?>(v10069)
  t404 = zext<?>(v10072)
  t405 = zext<?>(v10096)
  t406 = (v10166 + v10168)
  t407 = (v10178 * v10170)
  t408 = (v10184 + v10168)
  t409 = (v10186 - v10180)
  t410 = (v10170 - v10217)
  t411 = zext<?>(v10248)
  t412 = zext<?>(v10251)
  t413 = zext<?>(v10259)
  t414 = zext<?>(v10268)
  t415 = zext<?>(v10273)
  t416 = zext<?>(v10281)
  t417 = zext<?>(v10290)
  t418 = zext<?>(v10293)
  t419 = zext<?>(v10302)
  t420 = (v10312 >> 0x18)
  t421 = (v10321 >> 0x17)
  t422 = zext<?>(v10330)
  t423 = concat(0x0, ((v10347 == 1) ? 0x1 : 0x0))
  t424 = concat(0x0, (((~(v10364) & ~(v10368)) == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v10372)
  t426 = zext<?>(v10383)
  t427 = zext<?>(v10388)
  t428 = zext<?>(v10396)
  t429 = zext<?>(v10405)
  t430 = zext<?>(v10414)
  t431 = (v10406 << 0x18)
  t432 = (v10303 | v10422)
  t433 = (v10436 >> 0x30)
  t434 = (v10246 >> 0x2f)
  t435 = zext<?>(v10452)
  t436 = concat(0x0, ((v10469 == 1) ? 0x1 : 0x0))
  t437 = concat(0x0, ((v10489 == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v10493)
  t439 = zext<?>(v10501)
  t440 = zext<?>(v10509)
  t441 = zext<?>(v10517)
  t442 = concat(0x0, ((v10538 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v10542)
  t444 = concat(0x0, (((~(v10559) & ~(v10563)) == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v10729)
  t446 = zext<?>(v10737)
  t447 = zext<?>(v10745)
  t448 = zext<?>(v10754)
  t449 = (v10429 & v10763)
  t450 = (v10765 + v8838)
  t451 = (v10772 - v10180)
  t452 = zext<?>(v10788)
  t453 = (v10789 << 0x30)
  t454 = (v10780 + v10797)
  t455 = (v10856 + v10217)
  t456 = (v10909 - v10911)
  t457 = (v10965 + v10963)
  t458 = (v10997 + v10989)
  t459 = (v11060 - v10911)
  t460 = (v11078 + v11070)
  t461 = (v11092 + v6781)
  t462 = (v11094 - v10911)
  t463 = (v11128 + v11126)
  t464 = (v11058 + v10963)
  t465 = (v11162 + v11154)
  t466 = (v11197 * v11201)
  t467 = (v11207 + v11203)
  t468 = (v11221 + v11195)
  t469 = (v11243 + v11235)
  t470 = (v11199 * v11195)
  t471 = (v11195 + v11261)
  t472 = (v11291 + v11289)
  t473 = (v11257 + v3069)
  t474 = (v11345 + v10567)
  t475 = (v11361 + v11353)
  t476 = (v11539 * v11537)
  t477 = (v11545 >> 0x20)
  t478 = (v11554 >> 0x3c)
  t479 = (v11547 >> (zext<64>(extract<7:0>(v11556)) & 0x3f))
  t480 = (v11563 ^ v11541)
  t481 = (v11570 * v11537)
  t482 = (v11577 ^ v11533)
  t483 = (v11601 * v11581)
  t484 = (v11607 ^ v11533)
  t485 = (v11609 ^ v11603)
  t486 = (v11581 * v11535)
  t487 = (v11627 - v11623)
  t488 = extract<63:56>(v2048)
  t489 = extract<55:48>(v2048)
  t490 = extract<47:40>(v2048)
  t491 = extract<39:32>(v2048)
  t492 = extract<31:24>(v2048)
  t493 = extract<23:16>(v2048)
  t494 = extract<15:8>(v2048)
  t495 = extract<63:56>(v2050)
  t496 = extract<55:48>(v2050)
  t497 = extract<47:40>(v2050)
  t498 = extract<39:32>(v2050)
  t499 = extract<31:24>(v2050)
  t500 = extract<23:16>(v2050)
  t501 = extract<15:8>(v2050)
  t502 = extract<63:56>(v2054)
  t503 = extract<55:48>(v2054)
  t504 = extract<47:40>(v2054)
  t505 = extract<39:32>(v2054)
  t506 = extract<31:24>(v2054)
  t507 = extract<23:16>(v2054)
  t508 = extract<15:8>(v2054)
  t509 = extract<63:56>(v2058)
  t510 = extract<55:48>(v2058)
  t511 = extract<47:40>(v2058)
  t512 = extract<39:32>(v2058)
  t513 = extract<31:24>(v2058)
  t514 = extract<23:16>(v2058)
  t515 = extract<15:8>(v2058)
  t516 = extract<63:56>(v2056)
  t517 = extract<55:48>(v2056)
  t518 = extract<47:40>(v2056)
  t519 = extract<39:32>(v2056)
  t520 = extract<31:24>(v2056)
  t521 = extract<23:16>(v2056)
  t522 = extract<15:8>(v2056)
  t523 = extract<63:56>(v2051)
  t524 = extract<55:48>(v2051)
  t525 = extract<47:40>(v2051)
  t526 = extract<39:32>(v2051)
  t527 = extract<31:24>(v2051)
  t528 = extract<23:16>(v2051)
  t529 = extract<15:8>(v2051)
  t530 = extract<63:56>(v2053)
  t531 = extract<55:48>(v2053)
  t532 = extract<47:40>(v2053)
  t533 = extract<39:32>(v2053)
  t534 = extract<31:24>(v2053)
  t535 = extract<23:16>(v2053)
  t536 = extract<15:8>(v2053)
  t537 = extract<63:56>(v2055)
  t538 = extract<55:48>(v2055)
  t539 = extract<47:40>(v2055)
  t540 = extract<39:32>(v2055)
  t541 = extract<31:24>(v2055)
  t542 = extract<23:16>(v2055)
  t543 = extract<15:8>(v2055)
  t544 = extract<63:56>(v2057)
  t545 = extract<55:48>(v2057)
  t546 = extract<47:40>(v2057)
  t547 = extract<39:32>(v2057)
  t548 = extract<31:24>(v2057)
  t549 = extract<23:16>(v2057)
  t550 = extract<15:8>(v2057)
  t551 = extract<63:56>(v2403)
  t552 = extract<55:48>(v2403)
  t553 = extract<47:40>(v2403)
  t554 = extract<39:32>(v2403)
  t555 = extract<31:24>(v2403)
  t556 = extract<23:16>(v2403)
  t557 = extract<15:8>(v2403)
  t558 = extract<63:56>(v2059)
  t559 = extract<55:48>(v2059)
  t560 = extract<47:40>(v2059)
  t561 = extract<39:32>(v2059)
  t562 = extract<31:24>(v2059)
  t563 = extract<23:16>(v2059)
  t564 = extract<15:8>(v2059)
  t565 = extract<63:56>(v2049)
  t566 = extract<55:48>(v2049)
  t567 = extract<47:40>(v2049)
  t568 = extract<39:32>(v2049)
  t569 = extract<31:24>(v2049)
  t570 = extract<23:16>(v2049)
  t571 = extract<15:8>(v2049)
  t572 = extract<63:56>(v2949)
  t573 = extract<55:48>(v2949)
  t574 = extract<47:40>(v2949)
  t575 = extract<39:32>(v2949)
  t576 = extract<31:24>(v2949)
  t577 = extract<23:16>(v2949)
  t578 = extract<15:8>(v2949)
  t579 = extract<63:56>(v3030)
  t580 = extract<55:48>(v3030)
  t581 = extract<47:40>(v3030)
  t582 = extract<39:32>(v3030)
  t583 = extract<31:24>(v3030)
  t584 = extract<23:16>(v3030)
  t585 = extract<15:8>(v3030)
  t586 = extract<63:56>(v3043)
  t587 = extract<55:48>(v3043)
  t588 = extract<47:40>(v3043)
  t589 = extract<39:32>(v3043)
  t590 = extract<31:24>(v3043)
  t591 = extract<23:16>(v3043)
  t592 = extract<15:8>(v3043)
  t593 = extract<63:56>(v3056)
  t594 = extract<55:48>(v3056)
  t595 = extract<47:40>(v3056)
  t596 = extract<39:32>(v3056)
  t597 = extract<31:24>(v3056)
  t598 = extract<23:16>(v3056)
  t599 = extract<15:8>(v3056)
  t600 = extract<63:56>(v3082)
  t601 = extract<55:48>(v3082)
  t602 = extract<47:40>(v3082)
  t603 = extract<39:32>(v3082)
  t604 = extract<31:24>(v3082)
  t605 = extract<23:16>(v3082)
  t606 = extract<15:8>(v3082)
  t607 = extract<63:56>(v3108)
  t608 = extract<55:48>(v3108)
  t609 = extract<47:40>(v3108)
  t610 = extract<39:32>(v3108)
  t611 = extract<31:24>(v3108)
  t612 = extract<23:16>(v3108)
  t613 = extract<15:8>(v3108)
  t614 = extract<63:56>(v3121)
  t615 = extract<55:48>(v3121)
  t616 = extract<47:40>(v3121)
  t617 = extract<39:32>(v3121)
  t618 = extract<31:24>(v3121)
  t619 = extract<23:16>(v3121)
  t620 = extract<15:8>(v3121)
  t621 = extract<63:56>(v3160)
  t622 = extract<55:48>(v3160)
  t623 = extract<47:40>(v3160)
  t624 = extract<39:32>(v3160)
  t625 = extract<31:24>(v3160)
  t626 = extract<23:16>(v3160)
  t627 = extract<15:8>(v3160)
  t628 = extract<63:56>(v3787)
  t629 = extract<55:48>(v3787)
  t630 = extract<47:40>(v3787)
  t631 = extract<39:32>(v3787)
  t632 = extract<31:24>(v3787)
  t633 = extract<23:16>(v3787)
  t634 = extract<15:8>(v3787)
  t635 = extract<63:56>(v3831)
  t636 = extract<55:48>(v3831)
  t637 = extract<47:40>(v3831)
  t638 = extract<39:32>(v3831)
  t639 = extract<31:24>(v3831)
  t640 = extract<23:16>(v3831)
  t641 = extract<15:8>(v3831)
  t642 = extract<63:56>(v3875)
  t643 = extract<55:48>(v3875)
  t644 = extract<47:40>(v3875)
  t645 = extract<39:32>(v3875)
  t646 = extract<31:24>(v3875)
  t647 = extract<23:16>(v3875)
  t648 = extract<15:8>(v3875)
  t649 = extract<63:56>(v3919)
  t650 = extract<55:48>(v3919)
  t651 = extract<47:40>(v3919)
  t652 = extract<39:32>(v3919)
  t653 = extract<31:24>(v3919)
  t654 = extract<23:16>(v3919)
  t655 = extract<15:8>(v3919)
  t656 = (v4269 - v4276)
  t657 = extract<63:56>(v4050)
  t658 = extract<55:48>(v4050)
  t659 = extract<47:40>(v4050)
  t660 = extract<39:32>(v4050)
  t661 = extract<31:24>(v4050)
  t662 = extract<23:16>(v4050)
  t663 = extract<15:8>(v4050)
  t664 = extract<63:56>(v4232)
  t665 = extract<55:48>(v4232)
  t666 = extract<47:40>(v4232)
  t667 = extract<39:32>(v4232)
  t668 = extract<31:24>(v4232)
  t669 = extract<23:16>(v4232)
  t670 = extract<15:8>(v4232)
  t671 = (v4368 - v4386)
  t672 = ((v4401 == 1) ? 0x1 : 0x0)
  t673 = extract<31:0>(v4403)
  t674 = (v4463 - v4470)
  t675 = ((v4485 == 1) ? 0x1 : 0x0)
  t676 = extract<31:0>(v4487)
  t677 = extract<31:0>(v4496)
  t678 = (v4498 & 0xff8)
  t679 = (v4509 >> 0x3)
  t680 = (v4512 & 0x1ffffe00)
  t681 = (v4501 >> 0x3)
  t682 = (v4528 | v4520)
  t683 = extract<63:56>(v4537)
  t684 = extract<55:48>(v4537)
  t685 = extract<47:40>(v4537)
  t686 = extract<39:32>(v4537)
  t687 = extract<31:24>(v4536)
  t688 = extract<23:16>(v4536)
  t689 = extract<15:8>(v4536)
  t690 = (v4564 & 0x7)
  t691 = extract<31:0>(v4567)
  t692 = (v4695 << 0x15)
  t693 = (v4698 & 0xe00000)
  t694 = extract<31:24>(v4708)
  t695 = extract<23:16>(v4708)
  t696 = extract<15:8>(v4708)
  t697 = (v4723 - v4732)
  t698 = ((v4747 == 1) ? 0x1 : 0x0)
  t699 = extract<31:0>(v4749)
  t700 = extract<63:56>(v4642)
  t701 = extract<55:48>(v4642)
  t702 = extract<47:40>(v4642)
  t703 = extract<39:32>(v4642)
  t704 = extract<31:24>(v4642)
  t705 = extract<23:16>(v4642)
  t706 = extract<15:8>(v4642)
  t707 = extract<63:56>(v4730)
  t708 = extract<55:48>(v4730)
  t709 = extract<47:40>(v4730)
  t710 = extract<39:32>(v4730)
  t711 = extract<31:24>(v4730)
  t712 = extract<23:16>(v4730)
  t713 = extract<15:8>(v4730)
  t714 = (v4833 - v4851)
  t715 = extract<31:0>(v4868)
  t716 = ((v4866 == 1) ? 0x1 : 0x0)
  t717 = (v4931 - v4938)
  t718 = ((v4953 == 1) ? 0x1 : 0x0)
  t719 = extract<31:0>(v4955)
  t720 = (v4870 & extract<31:0>(v4749))
  t721 = (v4966 & extract<31:0>(v4955))
  t722 = (v4974 & concat(v4300, v4301, v4302, v4303))
  t723 = (v4990 & extract<31:0>(v4487))
  t724 = (v4995 & v4982)
  t725 = extract<63:56>(v5004)
  t726 = extract<55:48>(v5004)
  t727 = extract<47:40>(v5004)
  t728 = extract<39:32>(v5004)
  t729 = extract<31:24>(v5003)
  t730 = extract<23:16>(v5003)
  t731 = extract<15:8>(v5003)
  t732 = extract<63:56>(v5142)
  t733 = extract<55:48>(v5142)
  t734 = extract<47:40>(v5142)
  t735 = extract<39:32>(v5142)
  t736 = extract<31:24>(v5142)
  t737 = extract<23:16>(v5142)
  t738 = extract<15:8>(v5142)
  t739 = extract<31:0>((v5142 + v4699))
  t740 = (v4698 & extract<31:0>(v5142))
  t741 = (v5160 - v5163)
  t742 = extract<31:0>(v5138)
  t743 = (v5347 & 0xffffff)
  t744 = extract<31:24>(v5350)
  t745 = extract<23:16>(v5350)
  t746 = extract<15:8>(v5350)
  t747 = extract<7:0>(v5350)
  t748 = (v5160 & 0xffffff)
  t749 = (v5173 & 0xffffff)
  t750 = (v5390 & 0xffffff)
  t751 = extract<63:56>(v5394)
  t752 = extract<55:48>(v5394)
  t753 = extract<47:40>(v5394)
  t754 = extract<39:32>(v5394)
  t755 = extract<31:24>(v5393)
  t756 = extract<23:16>(v5393)
  t757 = extract<15:8>(v5393)
  t758 = extract<31:0>(v5419)
  t759 = (v5426 & v4536)
  t760 = (v5365 - v5375)
  t761 = (v5365 - v4708)
  t762 = (extract<31:0>(v5463) - extract<31:0>(v5447))
  t763 = extract<63:56>(v5496)
  t764 = extract<55:48>(v5496)
  t765 = extract<47:40>(v5496)
  t766 = extract<39:32>(v5496)
  t767 = extract<31:24>(v5496)
  t768 = extract<23:16>(v5496)
  t769 = extract<15:8>(v5496)
  t770 = extract<63:56>(v5787)
  t771 = extract<55:48>(v5787)
  t772 = extract<47:40>(v5787)
  t773 = extract<39:32>(v5787)
  t774 = extract<31:24>(v5787)
  t775 = extract<23:16>(v5787)
  t776 = extract<15:8>(v5787)
  t777 = extract<63:56>(v6045)
  t778 = extract<55:48>(v6045)
  t779 = extract<47:40>(v6045)
  t780 = extract<39:32>(v6045)
  t781 = extract<31:24>(v6045)
  t782 = extract<23:16>(v6045)
  t783 = extract<15:8>(v6045)
  t784 = (v6140 - v6147)
  t785 = (extract<31:0>(v6159) & extract<31:0>(v6087))
  t786 = extract<63:56>(v6162)
  t787 = extract<55:48>(v6162)
  t788 = extract<47:40>(v6162)
  t789 = extract<39:32>(v6162)
  t790 = extract<31:24>(v6161)
  t791 = extract<23:16>(v6161)
  t792 = extract<15:8>(v6161)
  t793 = extract<63:56>(v6480)
  t794 = extract<55:48>(v6480)
  t795 = extract<47:40>(v6480)
  t796 = extract<39:32>(v6480)
  t797 = extract<31:24>(v6480)
  t798 = extract<23:16>(v6480)
  t799 = extract<15:8>(v6480)
  t800 = extract<63:56>(v6233)
  t801 = extract<55:48>(v6233)
  t802 = extract<47:40>(v6233)
  t803 = extract<39:32>(v6233)
  t804 = extract<31:24>(v6233)
  t805 = extract<23:16>(v6233)
  t806 = extract<15:8>(v6233)
  t807 = extract<63:56>(v6591)
  t808 = extract<55:48>(v6591)
  t809 = extract<47:40>(v6591)
  t810 = extract<39:32>(v6591)
  t811 = extract<31:24>(v6591)
  t812 = extract<23:16>(v6591)
  t813 = extract<15:8>(v6591)
  t814 = extract<63:56>(v6684)
  t815 = extract<55:48>(v6684)
  t816 = extract<47:40>(v6684)
  t817 = extract<39:32>(v6684)
  t818 = extract<31:24>(v6684)
  t819 = extract<23:16>(v6684)
  t820 = extract<15:8>(v6684)
  t821 = extract<63:56>(v6781)
  t822 = extract<55:48>(v6781)
  t823 = extract<47:40>(v6781)
  t824 = extract<39:32>(v6781)
  t825 = extract<31:24>(v6781)
  t826 = extract<23:16>(v6781)
  t827 = extract<15:8>(v6781)
  t828 = extract<63:56>(v6283)
  t829 = extract<55:48>(v6283)
  t830 = extract<47:40>(v6283)
  t831 = extract<39:32>(v6283)
  t832 = extract<31:24>(v6283)
  t833 = extract<23:16>(v6283)
  t834 = extract<15:8>(v6283)
  t835 = extract<63:56>(v6950)
  t836 = extract<55:48>(v6950)
  t837 = extract<47:40>(v6950)
  t838 = extract<39:32>(v6950)
  t839 = extract<31:24>(v6950)
  t840 = extract<23:16>(v6950)
  t841 = extract<15:8>(v6950)
  t842 = (v7173 - v7180)
  t843 = extract<31:0>(v7197)
  t844 = (v7257 - v7264)
  t845 = (v7406 - v7413)
  t846 = ((v7428 == 1) ? 0x1 : 0x0)
  t847 = extract<31:0>(v7430)
  t848 = extract<63:56>(v7513)
  t849 = extract<55:48>(v7513)
  t850 = extract<47:40>(v7513)
  t851 = extract<39:32>(v7513)
  t852 = extract<31:24>(v7513)
  t853 = extract<23:16>(v7513)
  t854 = extract<15:8>(v7513)
  t855 = extract<63:56>(v7645)
  t856 = extract<55:48>(v7645)
  t857 = extract<47:40>(v7645)
  t858 = extract<39:32>(v7645)
  t859 = extract<31:24>(v7645)
  t860 = extract<23:16>(v7645)
  t861 = extract<15:8>(v7645)
  t862 = (extract<31:0>(v7715) & 0x2e6953)
  t863 = (v7699 - v7683)
  t864 = (extract<31:0>(v7708) + zext<?>(v7732))
  t865 = (v7699 - v7747)
  t866 = (v7738 - (v7722 + zext<?>(v7756)))
  t867 = (v7762 + 0x1734a9)
  t868 = extract<63:56>(v7996)
  t869 = extract<55:48>(v7996)
  t870 = extract<47:40>(v7996)
  t871 = extract<39:32>(v7996)
  t872 = extract<31:24>(v7996)
  t873 = extract<23:16>(v7996)
  t874 = extract<15:8>(v7996)
  t875 = extract<63:56>(v8354)
  t876 = extract<55:48>(v8354)
  t877 = extract<47:40>(v8354)
  t878 = extract<39:32>(v8354)
  t879 = extract<31:24>(v8354)
  t880 = extract<23:16>(v8354)
  t881 = extract<15:8>(v8354)
  t882 = (extract<31:0>(v8480) & 0x78f747)
  t883 = (v8464 - v8418)
  t884 = (extract<31:0>(v8473) + zext<?>(v8497))
  t885 = (v8464 - v8512)
  t886 = (v8503 - (v8487 + zext<?>(v8521)))
  t887 = (v8527 + 0x3c7ba3)
  t888 = extract<63:56>(v8800)
  t889 = extract<55:48>(v8800)
  t890 = extract<47:40>(v8800)
  t891 = extract<39:32>(v8800)
  t892 = extract<31:24>(v8800)
  t893 = extract<23:16>(v8800)
  t894 = extract<15:8>(v8800)
  t895 = extract<63:56>(v9089)
  t896 = extract<55:48>(v9089)
  t897 = extract<47:40>(v9089)
  t898 = extract<39:32>(v9089)
  t899 = extract<31:24>(v9089)
  t900 = extract<23:16>(v9089)
  t901 = extract<15:8>(v9089)
  t902 = extract<63:56>(v9171)
  t903 = extract<55:48>(v9171)
  t904 = extract<47:40>(v9171)
  t905 = extract<39:32>(v9171)
  t906 = extract<31:24>(v9171)
  t907 = extract<23:16>(v9171)
  t908 = extract<15:8>(v9171)
  t909 = zext<?>(v5157)
  t910 = (v9335 | 0x7f)
  t911 = (extract<31:0>(v9348) - 0x1)
  t912 = (v9350 & 0xffffff)
  t913 = (v9360 - 0xffffff)
  t914 = (v5350 - v9360)
  t915 = extract<31:0>((v9383 + v9336))
  t916 = (v9402 + 0x7f)
  t917 = (v9405 - v9340)
  t918 = (v9416 - extract<31:0>(v9400))
  t919 = (v9405 - 0x7f)
  t920 = (extract<31:0>(v9485) & extract<31:0>(v9383))
  t921 = (v9487 | extract<31:0>(v9469))
  t922 = (v9340 + extract<31:0>(v9400))
  t923 = (extract<31:0>(v9519) & extract<31:0>(v9400))
  t924 = (v9425 - v9405)
  t925 = (extract<31:0>(v9544) | v9521)
  t926 = (v9495 - v9563)
  t927 = extract<63:56>(v9648)
  t928 = extract<55:48>(v9648)
  t929 = extract<47:40>(v9648)
  t930 = extract<39:32>(v9648)
  t931 = extract<31:24>(v9648)
  t932 = extract<23:16>(v9648)
  t933 = extract<15:8>(v9648)
  t934 = extract<63:56>(v9776)
  t935 = extract<55:48>(v9776)
  t936 = extract<47:40>(v9776)
  t937 = extract<39:32>(v9776)
  t938 = extract<31:24>(v9776)
  t939 = extract<23:16>(v9776)
  t940 = extract<15:8>(v9776)
  t941 = (((v9802 == 0) ? 0x1 : 0x0) | 0x1)
  t942 = zext<?>(v9815)
  t943 = (0x1 & v9816)
  t944 = (0x1 & v9819)
  t945 = extract<63:56>(v9960)
  t946 = extract<55:48>(v9960)
  t947 = extract<47:40>(v9960)
  t948 = extract<39:32>(v9960)
  t949 = extract<31:24>(v9960)
  t950 = extract<23:16>(v9960)
  t951 = extract<15:8>(v9960)
  t952 = (extract<31:0>(v10014) & extract<31:0>(v7430))
  t953 = (v10069 & extract<31:0>(v4868))
  t954 = (extract<31:0>(v10094) & extract<31:0>(v4487))
  t955 = extract<63:56>(v10217)
  t956 = extract<55:48>(v10217)
  t957 = extract<47:40>(v10217)
  t958 = extract<39:32>(v10217)
  t959 = extract<31:24>(v10217)
  t960 = extract<23:16>(v10217)
  t961 = extract<15:8>(v10217)
  t962 = extract<31:0>(v10246)
  t963 = (v10248 & 0x7c3651)
  t964 = (v10251 + v10251)
  t965 = extract<31:0>((v10246 + v10244))
  t966 = (v10268 & 0xffffff)
  t967 = -(v10259)
  t968 = extract<31:0>((v10246 + v10282))
  t969 = (v10290 + 0x7c3651)
  t970 = (v10293 & 0xffffff)
  t971 = (extract<31:0>(v10323) & 0xfff865f8)
  t972 = (v10273 - 0x7c3651)
  t973 = (v10302 - v10273)
  t974 = (extract<31:0>(v10314) + extract<31:0>(v10353))
  t975 = extract<31:0>((v10373 + v10381))
  t976 = (v10383 & 0xffffff)
  t977 = (v10383 - v10330)
  t978 = (v10396 - extract<31:0>(v10370))
  t979 = (0xffffff & v10405)
  t980 = (extract<31:0>(v10445) & 0x414e)
  t981 = (v10388 - 0x7c32fc)
  t982 = (v10372 & 0xffffff)
  t983 = (extract<31:0>(v10491) & extract<31:0>(v10353))
  t984 = (v10493 | extract<31:0>(v10475))
  t985 = (v10330 | extract<31:0>(v10370))
  t986 = -(v10509)
  t987 = (v10517 & 0xffffff)
  t988 = (extract<31:0>(v10540) & extract<31:0>(v10370))
  t989 = (v10414 - v10388)
  t990 = extract<63:56>(v10567)
  t991 = extract<55:48>(v10567)
  t992 = extract<47:40>(v10567)
  t993 = extract<39:32>(v10567)
  t994 = extract<31:24>(v10567)
  t995 = extract<23:16>(v10567)
  t996 = extract<15:8>(v10567)
  t997 = extract<63:56>(v10580)
  t998 = extract<55:48>(v10580)
  t999 = extract<47:40>(v10580)
  t1000 = extract<39:32>(v10580)
  t1001 = extract<31:24>(v10580)
  t1002 = extract<23:16>(v10580)
  t1003 = extract<15:8>(v10580)
  t1004 = extract<63:56>(v10593)
  t1005 = extract<55:48>(v10593)
  t1006 = extract<47:40>(v10593)
  t1007 = extract<39:32>(v10593)
  t1008 = extract<31:24>(v10593)
  t1009 = extract<23:16>(v10593)
  t1010 = extract<15:8>(v10593)
  t1011 = extract<63:56>(v10606)
  t1012 = extract<55:48>(v10606)
  t1013 = extract<47:40>(v10606)
  t1014 = extract<39:32>(v10606)
  t1015 = extract<31:24>(v10606)
  t1016 = extract<23:16>(v10606)
  t1017 = extract<15:8>(v10606)
  t1018 = extract<63:56>(v10619)
  t1019 = extract<55:48>(v10619)
  t1020 = extract<47:40>(v10619)
  t1021 = extract<39:32>(v10619)
  t1022 = extract<31:24>(v10619)
  t1023 = extract<23:16>(v10619)
  t1024 = extract<15:8>(v10619)
  t1025 = extract<63:56>(v10645)
  t1026 = extract<55:48>(v10645)
  t1027 = extract<47:40>(v10645)
  t1028 = extract<39:32>(v10645)
  t1029 = extract<31:24>(v10645)
  t1030 = extract<23:16>(v10645)
  t1031 = extract<15:8>(v10645)
  t1032 = extract<63:56>(v10675)
  t1033 = extract<55:48>(v10675)
  t1034 = extract<47:40>(v10675)
  t1035 = extract<39:32>(v10675)
  t1036 = extract<31:24>(v10675)
  t1037 = extract<23:16>(v10675)
  t1038 = extract<15:8>(v10675)
  t1039 = extract<63:56>(v10688)
  t1040 = extract<55:48>(v10688)
  t1041 = extract<47:40>(v10688)
  t1042 = extract<39:32>(v10688)
  t1043 = extract<31:24>(v10688)
  t1044 = extract<23:16>(v10688)
  t1045 = extract<15:8>(v10688)
  t1046 = (extract<31:0>(v10727) | v10542)
  t1047 = (v10729 | v10452)
  t1048 = (v10501 + extract<31:0>(v10438))
  t1049 = (v10745 - v10737)
  t1050 = (v10754 + 0xffffa0a7)
  t1051 = extract<63:56>(v10882)
  t1052 = extract<55:48>(v10882)
  t1053 = extract<47:40>(v10882)
  t1054 = extract<39:32>(v10882)
  t1055 = extract<31:24>(v10882)
  t1056 = extract<23:16>(v10882)
  t1057 = extract<15:8>(v10882)
  t1058 = extract<63:56>(v11176)
  t1059 = extract<55:48>(v11176)
  t1060 = extract<47:40>(v11176)
  t1061 = extract<39:32>(v11176)
  t1062 = extract<31:24>(v11176)
  t1063 = extract<23:16>(v11176)
  t1064 = extract<15:8>(v11176)
  t1065 = extract<63:56>(v11409)
  t1066 = extract<55:48>(v11409)
  t1067 = extract<47:40>(v11409)
  t1068 = extract<39:32>(v11409)
  t1069 = extract<31:24>(v11409)
  t1070 = extract<23:16>(v11409)
  t1071 = extract<15:8>(v11409)
  t1072 = extract<63:56>(v11417)
  t1073 = extract<55:48>(v11417)
  t1074 = extract<47:40>(v11417)
  t1075 = extract<39:32>(v11417)
  t1076 = extract<31:24>(v11417)
  t1077 = extract<23:16>(v11417)
  t1078 = extract<15:8>(v11417)
  t1079 = extract<63:56>(v11449)
  t1080 = extract<55:48>(v11449)
  t1081 = extract<47:40>(v11449)
  t1082 = extract<39:32>(v11449)
  t1083 = extract<31:24>(v11449)
  t1084 = extract<23:16>(v11449)
  t1085 = extract<15:8>(v11449)
  t1086 = extract<63:56>(v11447)
  t1087 = extract<55:48>(v11447)
  t1088 = extract<47:40>(v11447)
  t1089 = extract<39:32>(v11447)
  t1090 = extract<31:24>(v11447)
  t1091 = extract<23:16>(v11447)
  t1092 = extract<15:8>(v11447)
  t1093 = extract<63:56>(v11403)
  t1094 = extract<55:48>(v11403)
  t1095 = extract<47:40>(v11403)
  t1096 = extract<39:32>(v11403)
  t1097 = extract<31:24>(v11403)
  t1098 = extract<23:16>(v11403)
  t1099 = extract<15:8>(v11403)
  t1100 = extract<7:0>(v11629)
  t1101 = (0x2 * extract<7:0>(v11629))
  t1102 = (0x3 * extract<7:0>(v11629))
  t1103 = (0x4 * extract<7:0>(v11629))
  t1104 = (0x5 * extract<7:0>(v11629))
  t1105 = (0x6 * extract<7:0>(v11629))
  t1106 = (0x7 * extract<7:0>(v11629))
  t1107 = (0x8 * extract<7:0>(v11629))
  t1108 = (0x9 * extract<7:0>(v11629))
  t1109 = (0xa * extract<7:0>(v11629))
  t1110 = (0xb * extract<7:0>(v11629))
  t1111 = (0xc * extract<7:0>(v11629))
  t1112 = (0xd * extract<7:0>(v11629))
  t1113 = (0xe * extract<7:0>(v11629))
  t1114 = (0xf * extract<7:0>(v11629))
  t1115 = (0x10 * extract<7:0>(v11629))
  t1116 = (0x11 * extract<7:0>(v11629))
  t1117 = (0x12 * extract<7:0>(v11629))
  t1118 = (0x13 * extract<7:0>(v11629))
  t1119 = (0x14 * extract<7:0>(v11629))
  t1120 = (0x15 * extract<7:0>(v11629))
  t1121 = (0x16 * extract<7:0>(v11629))
  t1122 = (0x17 * extract<7:0>(v11629))
  t1123 = (0x18 * extract<7:0>(v11629))
  t1124 = (0x19 * extract<7:0>(v11629))
  t1125 = (0x1a * extract<7:0>(v11629))
  t1126 = (0x1b * extract<7:0>(v11629))
  t1127 = (0x1c * extract<7:0>(v11629))
  t1128 = (0x1d * extract<7:0>(v11629))
  t1129 = (0x1e * extract<7:0>(v11629))
  t1130 = (0x1f * extract<7:0>(v11629))
  t1131 = (0x20 * extract<7:0>(v11629))
  t1132 = (0x21 * extract<7:0>(v11629))
  t1133 = (0x22 * extract<7:0>(v11629))
  t1134 = (0x23 * extract<7:0>(v11629))
  t1135 = (0x24 * extract<7:0>(v11629))
  t1136 = (0x25 * extract<7:0>(v11629))
  t1137 = (0x26 * extract<7:0>(v11629))
  t1138 = (0x27 * extract<7:0>(v11629))
  t1139 = (0x28 * extract<7:0>(v11629))
  t1140 = (0x29 * extract<7:0>(v11629))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142994ee6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404c5881: mov rbp, rsp
    rbp = v2770;

    // 0x1404c588b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404c5896: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1404c589e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1404c58fe: mov r9, rsi
    r9 = v2904;

    // 0x1404c591f: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1404c5942: or rsi, r9
    rsi = v2979;

    // 0x1404c5949: imul rcx, rsi
    rcx = v2849;

    // 0x1404c5953: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1404c595c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1404c5968: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1404c5974: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1404c5983: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1404c5992: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1404c59a1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1404c59b0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1404c59da: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1404c5a1f: mov rcx, rax
    rcx = v3175;

    // 0x1404c5a2a: mov rdx, rax
    rdx = v3175;

    // 0x1404c5a47: mov r9, rdx
    r9 = v3228;

    // 0x1404c5a6a: mov r15, rdx
    r15 = v3228;

    // 0x1404c5a6d: xor r15, r14
    r15 = v3310;

    // 0x1404c5a74: mov rcx, r15
    rcx = v3321;

    // 0x1404c5a7b: mov r11, r15
    r11 = v3321;

    // 0x1404c5a96: mov rax, rdx
    rax = v3228;

    // 0x1404c5a99: xor rax, r12
    rax = v3361;

    // 0x1404c5aa0: mov rcx, rax
    rcx = v3372;

    // 0x1404c5aa7: mov r13, rax
    r13 = v3372;

    // 0x1404c5ae0: mov r15, rdx
    r15 = v3228;

    // 0x1404c5ae3: xor r15, rax
    r15 = v3439;

    // 0x1404c5aea: mov rcx, r15
    rcx = v3461;

    // 0x1404c5af1: mov r12, r15
    r12 = v3461;

    // 0x1404c5b1c: xor rdx, rax
    rdx = v3517;

    // 0x1404c5b23: mov rcx, rdx
    rcx = v3526;

    // 0x1404c5b2a: mov r13, rdx
    r13 = v3526;

    // 0x1404c5b4e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1404c5b7f: mov r10, rcx
    r10 = v3648;

    // 0x1404c5b93: mov r9, qword ptr [rbp - 0x128]
    r9 = v3069;

    // 0x1404c5b9d: sub r8, rax
    r8 = v3681;

    // 0x1404c5ba0: imul r8, qword ptr [rbp - 8]
    r8 = v3689;

    // 0x1404c5ba8: add rsi, rax
    rsi = v3701;

    // 0x1404c5bcd: mov rbx, rdx
    rbx = v3589;

    // 0x1404c5bd3: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x1404c5bd7: mov rdx, r14
    rdx = v3751;

    // 0x1404c5bed: mov r12, qword ptr [rbp - 0x118]
    r12 = v2904;

    // 0x1404c5bf8: mov rax, qword ptr [rbp - 0x98]
    rax = v3043;

    // 0x1404c5c24: mov rax, qword ptr [rbp - 0x50]
    rax = v3056;

    // 0x1404c5c4d: mov rax, qword ptr [rbp - 0x70]
    rax = v3121;

    // 0x1404c5c76: mov rax, qword ptr [rbp - 0xb0]
    rax = v3108;

    // 0x1404c5c9e: mov rax, r9
    rax = v3679;

    // 0x1404c5cb8: add rdi, rsi
    rdi = v3979;

    // 0x1404c5cd0: sub rcx, rdi
    rcx = v4012;

    // 0x1404c5ce0: add rdi, r11
    rdi = v3669;

    // 0x1404c5ce7: mov r15, qword ptr [rsi + rdi]
    r15 = v3919;

    // 0x1404c5d52: mov rax, r15
    rax = v4050;

    // 0x1404c5d55: xor rax, r10
    rax = t1;

    // 0x1404c5d58: imul rax, r10
    rax = t2;

    // 0x1404c5d5c: mov rcx, rax
    rcx = v4145;

    // 0x1404c5d5f: shr rcx, 0x3c
    rcx = t3;

    // 0x1404c5d63: mov r8, rax
    r8 = v4145;

    // 0x1404c5d66: shr r8, 0x20
    r8 = t4;

    // 0x1404c5d6a: shr r8, cl
    r8 = t5;

    // 0x1404c5d6d: xor r8, rax
    r8 = t6;

    // 0x1404c5d7a: mov r11, r15
    r11 = v4050;

    // 0x1404c5d7d: xor r11, rdi
    r11 = t7;

    // 0x1404c5d80: imul r11, rdi
    r11 = t8;

    // 0x1404c5d84: mov rcx, r11
    rcx = v4192;

    // 0x1404c5d87: shr rcx, 0x3c
    rcx = t9;

    // 0x1404c5d8b: mov rbx, r11
    rbx = v4192;

    // 0x1404c5d8e: shr rbx, 0x20
    rbx = t10;

    // 0x1404c5d92: shr rbx, cl
    rbx = t11;

    // 0x1404c5d95: imul r8, r10
    r8 = t12;

    // 0x1404c5d99: xor rbx, r11
    rbx = t13;

    // 0x1404c5d9c: imul rbx, rdi
    rbx = t14;

    // 0x1404c5db5: xor r8, rbx
    r8 = t15;

    // 0x1404c5dc7: sete dil
    rdi = t16;

    // 0x1404c5de0: mov r8, r15
    r8 = v4050;

    // 0x1404c5de3: xor r8, rdi
    r8 = t17;

    // 0x1404c5de6: imul r8, rdi
    r8 = t18;

    // 0x1404c5dea: mov rcx, r8
    rcx = v4328;

    // 0x1404c5ded: shr rcx, 0x3c
    rcx = t19;

    // 0x1404c5df1: mov r11, r8
    r11 = v4328;

    // 0x1404c5df4: shr r11, 0x20
    r11 = t20;

    // 0x1404c5df8: shr r11, cl
    r11 = t21;

    // 0x1404c5dfb: xor r11, r8
    r11 = t22;

    // 0x1404c5dfe: imul r11, rdi
    r11 = t23;

    // 0x1404c5e02: xor r11, rbx
    r11 = t24;

    // 0x1404c5e18: sete dil
    rdi = t25;

    // 0x1404c5e29: mov r8, r15
    r8 = v4050;

    // 0x1404c5e2c: xor r8, rdi
    r8 = t26;

    // 0x1404c5e2f: imul r8, rdi
    r8 = t27;

    // 0x1404c5e33: mov rcx, r8
    rcx = v4423;

    // 0x1404c5e36: shr rcx, 0x3c
    rcx = t28;

    // 0x1404c5e3a: mov r11, r8
    r11 = v4423;

    // 0x1404c5e3d: shr r11, 0x20
    r11 = t29;

    // 0x1404c5e41: shr r11, cl
    r11 = t30;

    // 0x1404c5e44: xor r11, r8
    r11 = t31;

    // 0x1404c5e47: imul r11, rdi
    r11 = t32;

    // 0x1404c5e4b: xor r11, rbx
    r11 = t33;

    // 0x1404c5e5d: sete al
    rax = t34;

    // 0x1404c5e63: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3030;

    // 0x1404c5e67: mov eax, edi
    rax = t35;

    // 0x1404c5e69: and eax, 0xff8
    rax = t36;

    // 0x1404c5e6e: mov ecx, edi
    rcx = t37;

    // 0x1404c5e70: shr ecx, 3
    rcx = t38;

    // 0x1404c5e73: and ecx, 0x1ffffe00
    rcx = t39;

    // 0x1404c5e79: shr eax, 3
    rax = t40;

    // 0x1404c5e7c: or eax, ecx
    rax = t41;

    // 0x1404c5e82: mov rcx, rax
    rcx = v4537;

    // 0x1404c5e85: shl rcx, 0x30
    rcx = t42;

    // 0x1404c5e89: mov r8d, edi
    r8 = t43;

    // 0x1404c5e8c: mov rax, rdi
    rax = v4496;

    // 0x1404c5e8f: and r8d, 7
    r8 = t44;

    // 0x1404c5e93: shl r8, 0x2d
    r8 = t45;

    // 0x1404c5e97: or r8, rcx
    r8 = t46;

    // 0x1404c5ea4: mov rdi, r8
    rdi = v4584;

    // 0x1404c5ea7: xor rdi, r14
    rdi = t47;

    // 0x1404c5eaa: imul rdi, r14
    rdi = t48;

    // 0x1404c5eae: mov rcx, rdi
    rcx = v4602;

    // 0x1404c5eb1: shr rcx, 0x3c
    rcx = t49;

    // 0x1404c5eb5: mov r12, rdi
    r12 = v4602;

    // 0x1404c5eb8: shr r12, 0x20
    r12 = t50;

    // 0x1404c5ebc: shr r12, cl
    r12 = t51;

    // 0x1404c5ebf: xor r12, rdi
    r12 = t52;

    // 0x1404c5ecc: mov r15, r8
    r15 = v4584;

    // 0x1404c5ecf: mov r10, r8
    r10 = v4584;

    // 0x1404c5ed2: xor r15, rdi
    r15 = t53;

    // 0x1404c5ed5: imul r15, rdi
    r15 = t54;

    // 0x1404c5ed9: mov rcx, r15
    rcx = v4651;

    // 0x1404c5edc: shr rcx, 0x3c
    rcx = t55;

    // 0x1404c5ee0: mov r8, r15
    r8 = v4651;

    // 0x1404c5ee3: shr r8, 0x20
    r8 = t56;

    // 0x1404c5ee7: shr r8, cl
    r8 = t57;

    // 0x1404c5eea: imul r12, r14
    r12 = t58;

    // 0x1404c5eee: xor r8, r15
    r8 = t59;

    // 0x1404c5ef1: imul r8, rdi
    r8 = t60;

    // 0x1404c5ef5: mov r14d, eax
    r14 = t61;

    // 0x1404c5ef8: shl r14d, 0x15
    r14 = t62;

    // 0x1404c5efc: mov eax, r14d
    rax = t62;

    // 0x1404c5eff: and eax, 0xe00000
    rax = t63;

    // 0x1404c5f07: xor r12, r8
    r12 = t64;

    // 0x1404c5f0a: mov r11, r8
    r11 = v4691;

    // 0x1404c5f1c: sete al
    rax = t65;

    // 0x1404c5f36: mov r12, r10
    r12 = v4642;

    // 0x1404c5f39: xor r12, rdi
    r12 = t66;

    // 0x1404c5f3c: imul r12, rdi
    r12 = t67;

    // 0x1404c5f40: mov rcx, r12
    rcx = v4780;

    // 0x1404c5f43: shr rcx, 0x3c
    rcx = t68;

    // 0x1404c5f47: mov r13, r12
    r13 = v4780;

    // 0x1404c5f4a: shr r13, 0x20
    r13 = t69;

    // 0x1404c5f4e: shr r13, cl
    r13 = t70;

    // 0x1404c5f5c: xor r13, r12
    r13 = t71;

    // 0x1404c5f5f: imul r13, rdi
    r13 = t72;

    // 0x1404c5f63: xor r13, r11
    r13 = t73;

    // 0x1404c5f7c: sete sil
    rsi = t74;

    // 0x1404c5f80: mov r12d, esi
    r12 = t75;

    // 0x1404c5f93: mov rdi, r10
    rdi = v4642;

    // 0x1404c5f96: xor rdi, rsi
    rdi = t76;

    // 0x1404c5f99: imul rdi, rsi
    rdi = t77;

    // 0x1404c5f9d: mov rcx, rdi
    rcx = v4891;

    // 0x1404c5fa0: shr rcx, 0x3c
    rcx = t78;

    // 0x1404c5fa4: mov r9, rdi
    r9 = v4891;

    // 0x1404c5fa7: shr r9, 0x20
    r9 = t79;

    // 0x1404c5fab: shr r9, cl
    r9 = t80;

    // 0x1404c5fae: xor r9, rdi
    r9 = t81;

    // 0x1404c5fb1: imul r9, rsi
    r9 = t82;

    // 0x1404c5fb5: xor r9, r11
    r9 = t83;

    // 0x1404c5fc7: sete sil
    rsi = t84;

    // 0x1404c5fd1: mov ecx, r12d
    rcx = t75;

    // 0x1404c5fd4: and ecx, eax
    rcx = t85;

    // 0x1404c5fd6: and ecx, esi
    rcx = t86;

    // 0x1404c5fd8: and ecx, dword ptr [rbp - 0xa8]
    rcx = t87;

    // 0x1404c5fde: mov esi, dword ptr [rbp - 0x78]
    rsi = t88;

    // 0x1404c5fe1: mov r12d, esi
    r12 = t88;

    // 0x1404c5fe4: and r12d, dword ptr [rbp - 0x74]
    r12 = t89;

    // 0x1404c5fe8: and r12d, ecx
    r12 = t90;

    // 0x1404c5feb: mov rax, qword ptr [rbp - 0x28]
    rax = v2949;

    // 0x1404c5fef: mov rcx, rax
    rcx = v5011;

    // 0x1404c5ff2: sub rcx, r8
    rcx = t91;

    // 0x1404c5ffc: sub rbx, rax
    rbx = t92;

    // 0x1404c5fff: imul rbx, r12
    rbx = t93;

    // 0x1404c6003: add rbx, rcx
    rbx = t94;

    // 0x1404c6006: mov r15, qword ptr [rbp - 0x30]
    r15 = v4250;

    // 0x1404c600e: imul rcx, r12
    rcx = t95;

    // 0x1404c6012: lea rsi, [rdx + rcx]
    rsi = t96;

    // 0x1404c6016: add rsi, -0x34
    rsi = t97;

    // 0x1404c601e: imul rcx, r12
    rcx = t98;

    // 0x1404c6022: lea r11, [rdx + rcx]
    r11 = t99;

    // 0x1404c6026: add r11, -0x30
    r11 = t100;

    // 0x1404c602e: imul rcx, r12
    rcx = t101;

    // 0x1404c6032: lea r10, [rdx + rcx]
    r10 = t102;

    // 0x1404c6036: add r10, -0x38
    r10 = t103;

    // 0x1404c6041: imul rcx, r12
    rcx = t104;

    // 0x1404c6045: lea r9, [rdx + rcx]
    r9 = t105;

    // 0x1404c6049: add r9, -0xa0
    r9 = t106;

    // 0x1404c6057: imul rcx, r12
    rcx = t107;

    // 0x1404c605f: lea r8, [rdx + rcx]
    r8 = t108;

    // 0x1404c6063: add r8, -0xa8
    r8 = t109;

    // 0x1404c606a: mov rdi, qword ptr [rbp - 8]
    rdi = v4050;

    // 0x1404c606e: mov rax, rdi
    rax = v5138;

    // 0x1404c6071: shr rax, 0x18
    rax = t110;

    // 0x1404c607c: lea r13d, [rax + r14]
    r13 = t111;

    // 0x1404c6080: and r14d, eax
    r14 = t112;

    // 0x1404c6083: mov edx, r13d
    rdx = t111;

    // 0x1404c6086: sub r13d, r14d
    r13 = t113;

    // 0x1404c6089: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2904;

    // 0x1404c6098: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x1404c60f4: mov r9, rcx
    r9 = v5182;

    // 0x1404c60f9: mov r8, rsi
    r8 = v5199;

    // 0x1404c6107: mov esi, edi
    rsi = t114;

    // 0x1404c6109: and esi, eax
    rsi = t115;

    // 0x1404c6111: and edx, eax
    rdx = t116;

    // 0x1404c6113: mov esi, r13d
    rsi = t113;

    // 0x1404c6116: and esi, eax
    rsi = t117;

    // 0x1404c6118: shl r13, 0x18
    r13 = t118;

    // 0x1404c611c: mov eax, edi
    rax = t119;

    // 0x1404c611e: and eax, 0xffffff
    rax = t120;

    // 0x1404c612a: or r13, rax
    r13 = t121;

    // 0x1404c612d: shr rdi, 0x30
    rdi = t122;

    // 0x1404c6131: mov r14d, edi
    r14 = t123;

    // 0x1404c6134: mov rax, qword ptr [rbp - 0x38]
    rax = v4537;

    // 0x1404c6138: and r14d, eax
    r14 = t124;

    // 0x1404c613d: adc r14w, 0
    r14 = t125;

    // 0x1404c6145: adc di, ax
    rdi = t126;

    // 0x1404c6148: sub edi, r14d
    rdi = t127;

    // 0x1404c614b: shl rdi, 0x30
    rdi = t128;

    // 0x1404c6159: and r13, rax
    r13 = t129;

    // 0x1404c615c: or r13, rdi
    r13 = t130;

    // 0x1404c6173: mov rsi, r15
    rsi = v5045;

    // 0x1404c61a3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3648;

    // 0x1404c61ae: add r11, rdi
    r11 = v5562;

    // 0x1404c61b1: mov rax, qword ptr [rbp - 0x18]
    rax = v2936;

    // 0x1404c61b9: add r11, rsi
    r11 = v5545;

    // 0x1404c61c3: imul r15, r12
    r15 = t131;

    // 0x1404c61c7: sub r15, r11
    r15 = t132;

    // 0x1404c61d4: add rdx, r15
    rdx = t133;

    // 0x1404c61d7: mov r15, r9
    r15 = v5324;

    // 0x1404c61e2: add r11, rdx
    r11 = v5634;

    // 0x1404c621a: mov r12, rax
    r12 = v5584;

    // 0x1404c622d: sub rsi, rdi
    rsi = v5712;

    // 0x1404c6244: add rdx, rdi
    rdx = v5738;

    // 0x1404c6258: add rax, r10
    rax = v5756;

    // 0x1404c6262: shr r13, cl
    r13 = t134;

    // 0x1404c6276: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3121;

    // 0x1404c627a: mov r10, rdx
    r10 = v5807;

    // 0x1404c627d: xor r10, rsi
    r10 = t135;

    // 0x1404c6280: imul r10, rsi
    r10 = t136;

    // 0x1404c6284: mov rcx, r10
    rcx = v5818;

    // 0x1404c6287: shr rcx, 0x3c
    rcx = t137;

    // 0x1404c628b: mov rax, r10
    rax = v5818;

    // 0x1404c628e: shr rax, 0x20
    rax = t138;

    // 0x1404c6292: shr rax, cl
    rax = t139;

    // 0x1404c629f: mov r11, rdx
    r11 = v5807;

    // 0x1404c62a2: mov r9, rdx
    r9 = v5807;

    // 0x1404c62a5: xor r11, rdi
    r11 = t140;

    // 0x1404c62a8: imul r11, rdi
    r11 = t141;

    // 0x1404c62ac: mov rcx, r11
    rcx = v5860;

    // 0x1404c62af: shr rcx, 0x3c
    rcx = t142;

    // 0x1404c62b3: mov rdx, r11
    rdx = v5860;

    // 0x1404c62b6: shr rdx, 0x20
    rdx = t143;

    // 0x1404c62ba: shr rdx, cl
    rdx = t144;

    // 0x1404c62bd: xor rax, r10
    rax = t145;

    // 0x1404c62c0: imul rax, rsi
    rax = t146;

    // 0x1404c62c4: xor rdx, r11
    rdx = t147;

    // 0x1404c62c7: imul rdx, rdi
    rdx = t148;

    // 0x1404c62d5: mov r10, r9
    r10 = v5851;

    // 0x1404c62d8: xor r10, rdi
    r10 = t149;

    // 0x1404c62db: imul r10, rdi
    r10 = t150;

    // 0x1404c62df: mov rcx, r10
    rcx = v5922;

    // 0x1404c62e2: shr rcx, 0x3c
    rcx = t151;

    // 0x1404c62e6: mov rsi, r10
    rsi = v5922;

    // 0x1404c62e9: shr rsi, 0x20
    rsi = t152;

    // 0x1404c62ed: shr rsi, cl
    rsi = t153;

    // 0x1404c62f0: xor rsi, r10
    rsi = t154;

    // 0x1404c62f3: imul rsi, rdi
    rsi = t155;

    // 0x1404c62f7: xor rsi, rdx
    rsi = t156;

    // 0x1404c6304: mov r10, r9
    r10 = v5851;

    // 0x1404c6307: xor r10, rdi
    r10 = t157;

    // 0x1404c630a: imul r10, rdi
    r10 = t158;

    // 0x1404c630e: mov rcx, r10
    rcx = v5980;

    // 0x1404c6311: shr rcx, 0x3c
    rcx = t159;

    // 0x1404c6315: mov r11, r10
    r11 = v5980;

    // 0x1404c6318: shr r11, 0x20
    r11 = t160;

    // 0x1404c631c: shr r11, cl
    r11 = t161;

    // 0x1404c6329: xor rcx, rsi
    rcx = t162;

    // 0x1404c632c: xor r11, r10
    r11 = t163;

    // 0x1404c632f: imul r11, rdi
    r11 = t164;

    // 0x1404c6333: xor r11, rdx
    r11 = t165;

    // 0x1404c6340: xor rdi, r11
    rdi = t166;

    // 0x1404c6343: xor rax, rdx
    rax = t167;

    // 0x1404c6357: add rsi, rax
    rsi = t168;

    // 0x1404c635d: or rdi, rcx
    rdi = t169;

    // 0x1404c6360: sete r10b
    r10 = t170;

    // 0x1404c636e: mov r11, r9
    r11 = v5851;

    // 0x1404c6371: xor r11, rdi
    r11 = t171;

    // 0x1404c6374: imul r11, rdi
    r11 = t172;

    // 0x1404c6378: mov rcx, r11
    rcx = v6100;

    // 0x1404c637b: shr rcx, 0x3c
    rcx = t173;

    // 0x1404c637f: mov r14, r11
    r14 = v6100;

    // 0x1404c6382: shr r14, 0x20
    r14 = t174;

    // 0x1404c6386: shr r14, cl
    r14 = t175;

    // 0x1404c6389: xor r14, r11
    r14 = t176;

    // 0x1404c638c: imul r14, rdi
    r14 = t177;

    // 0x1404c6390: xor r14, rdx
    r14 = t178;

    // 0x1404c63a5: sete al
    rax = t179;

    // 0x1404c63a8: and eax, r10d
    rax = t180;

    // 0x1404c63af: imul rsi, rax
    rsi = t181;

    // 0x1404c63b6: mov r14, r12
    r14 = v5701;

    // 0x1404c63ca: sub r11, rsi
    r11 = t182;

    // 0x1404c63da: imul rcx, r9
    rcx = t183;

    // 0x1404c63e8: mov r10, rcx
    r10 = v6225;

    // 0x1404c63eb: mov r9, rcx
    r9 = v6225;

    // 0x1404c63ee: xor r10, rdi
    r10 = t184;

    // 0x1404c63f1: imul r10, rdi
    r10 = t185;

    // 0x1404c63f5: mov rcx, r10
    rcx = v6242;

    // 0x1404c63f8: shr rcx, 0x3c
    rcx = t186;

    // 0x1404c63fc: mov rdx, r10
    rdx = v6242;

    // 0x1404c63ff: shr rdx, 0x20
    rdx = t187;

    // 0x1404c6403: shr rdx, cl
    rdx = t188;

    // 0x1404c640a: add r11, rsi
    r11 = v6180;

    // 0x1404c640d: mov r12, r11
    r12 = v6275;

    // 0x1404c6410: xor rdx, r10
    rdx = t189;

    // 0x1404c6413: imul rdx, rdi
    rdx = t190;

    // 0x1404c6421: mov r10, r9
    r10 = v6233;

    // 0x1404c6424: xor r10, rdi
    r10 = t191;

    // 0x1404c6427: imul r10, rdi
    r10 = t192;

    // 0x1404c642b: mov rcx, r10
    rcx = v6307;

    // 0x1404c642e: shr rcx, 0x3c
    rcx = t193;

    // 0x1404c6432: mov rsi, r10
    rsi = v6307;

    // 0x1404c6435: shr rsi, 0x20
    rsi = t194;

    // 0x1404c6439: shr rsi, cl
    rsi = t195;

    // 0x1404c643c: xor rsi, r10
    rsi = t196;

    // 0x1404c643f: imul rsi, rdi
    rsi = t197;

    // 0x1404c6443: xor rdx, rsi
    rdx = t198;

    // 0x1404c6450: mov r10, r9
    r10 = v6233;

    // 0x1404c6453: xor r10, rdi
    r10 = t199;

    // 0x1404c6456: imul r10, rdi
    r10 = t200;

    // 0x1404c645a: mov rcx, r10
    rcx = v6365;

    // 0x1404c645d: shr rcx, 0x3c
    rcx = t201;

    // 0x1404c6461: mov r11, r10
    r11 = v6365;

    // 0x1404c6464: shr r11, 0x20
    r11 = t202;

    // 0x1404c6468: shr r11, cl
    r11 = t203;

    // 0x1404c6475: xor rcx, rdx
    rcx = t204;

    // 0x1404c6478: xor r11, r10
    r11 = t205;

    // 0x1404c647b: imul r11, rdi
    r11 = t206;

    // 0x1404c647f: xor r11, rsi
    r11 = t207;

    // 0x1404c648c: xor rax, r11
    rax = t208;

    // 0x1404c648f: mov r10, rax
    r10 = v6423;

    // 0x1404c6497: mov rbx, r14
    rbx = v6186;

    // 0x1404c64a4: sub rdx, r12
    rdx = t209;

    // 0x1404c64a7: add rdx, 0x4bf73
    rdx = t210;

    // 0x1404c64ba: mov r13, rdx
    r13 = v6474;

    // 0x1404c64bd: or r10, rcx
    r10 = t211;

    // 0x1404c64c7: sete r10b
    r10 = t212;

    // 0x1404c64d5: mov r11, r9
    r11 = v6233;

    // 0x1404c64df: xor r11, rdi
    r11 = t213;

    // 0x1404c64e2: imul r11, rdi
    r11 = t214;

    // 0x1404c64e6: mov rcx, r11
    rcx = v6522;

    // 0x1404c64e9: shr rcx, 0x3c
    rcx = t215;

    // 0x1404c64ed: mov r14, r11
    r14 = v6522;

    // 0x1404c64f0: shr r14, 0x20
    r14 = t216;

    // 0x1404c64f4: shr r14, cl
    r14 = t217;

    // 0x1404c64fe: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5184;

    // 0x1404c650b: and r10b, bl
    r10 = t218;

    // 0x1404c650e: xor r14, r11
    r14 = t219;

    // 0x1404c6511: imul r14, rdi
    r14 = t220;

    // 0x1404c6515: xor r14, rsi
    r14 = t221;

    // 0x1404c6522: xor rax, r14
    rax = t222;

    // 0x1404c6531: sete al
    rax = t223;

    // 0x1404c653a: mov rdx, rax
    rdx = v6615;

    // 0x1404c654b: xor r9, rdi
    r9 = t224;

    // 0x1404c654e: imul r9, rdi
    r9 = t225;

    // 0x1404c6552: mov rcx, r9
    rcx = v6644;

    // 0x1404c6555: shr rcx, 0x3c
    rcx = t226;

    // 0x1404c6559: mov rax, r9
    rax = v6644;

    // 0x1404c655c: shr rax, 0x20
    rax = t227;

    // 0x1404c6560: shr rax, cl
    rax = t228;

    // 0x1404c6563: xor rax, r9
    rax = t229;

    // 0x1404c6566: imul rax, rdi
    rax = t230;

    // 0x1404c656a: xor rax, rsi
    rax = t231;

    // 0x1404c6574: mov rcx, rax
    rcx = v6684;

    // 0x1404c6577: sub rcx, r12
    rcx = t232;

    // 0x1404c657a: sub rcx, r13
    rcx = v6704;

    // 0x1404c6587: add rdi, rcx
    rdi = t233;

    // 0x1404c6594: mov r9, qword ptr [rbp - 8]
    r9 = v4050;

    // 0x1404c6598: xor r9, rsi
    r9 = t234;

    // 0x1404c659b: imul r9, rsi
    r9 = t235;

    // 0x1404c659f: mov rcx, r9
    rcx = v6741;

    // 0x1404c65a2: shr rcx, 0x3c
    rcx = t236;

    // 0x1404c65a6: mov rax, r9
    rax = v6741;

    // 0x1404c65a9: shr rax, 0x20
    rax = t237;

    // 0x1404c65ad: shr rax, cl
    rax = t238;

    // 0x1404c65b0: xor rax, r9
    rax = t239;

    // 0x1404c65b3: imul rax, rsi
    rax = t240;

    // 0x1404c65b7: xor rax, qword ptr [rbp - 0x10]
    rax = t241;

    // 0x1404c65bb: mov r10, rax
    r10 = v6781;

    // 0x1404c65dc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4642;

    // 0x1404c65e3: xor rbx, r9
    rbx = t242;

    // 0x1404c65e6: imul rbx, r9
    rbx = t243;

    // 0x1404c65ea: mov rcx, rbx
    rcx = v6821;

    // 0x1404c65ed: shr rcx, 0x3c
    rcx = t244;

    // 0x1404c65f1: mov r11, rbx
    r11 = v6821;

    // 0x1404c65f4: mov rax, rbx
    rax = v6821;

    // 0x1404c65f7: shr r11, 0x20
    r11 = t245;

    // 0x1404c65fb: shr r11, cl
    r11 = t246;

    // 0x1404c660b: xor r11, rax
    r11 = t247;

    // 0x1404c660e: imul r11, r9
    r11 = t248;

    // 0x1404c6612: xor r11, qword ptr [rbp - 0x100]
    r11 = t249;

    // 0x1404c6619: mov r9, r11
    r9 = v6873;

    // 0x1404c663c: add r8, r12
    r8 = v6283;

    // 0x1404c6649: sub rdx, r8
    rdx = t250;

    // 0x1404c666b: sub r9, r12
    r9 = t251;

    // 0x1404c666e: add r9, r10
    r9 = t252;

    // 0x1404c6671: sub r9, r13
    r9 = v7001;

    // 0x1404c6674: sub r9, rdi
    r9 = v7009;

    // 0x1404c6677: sub r9, rdx
    r9 = v7017;

    // 0x1404c6684: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3160;

    // 0x1404c668b: mov r14, rdx
    r14 = v7035;

    // 0x1404c668e: xor r14, r11
    r14 = t253;

    // 0x1404c6691: imul r14, r11
    r14 = t254;

    // 0x1404c6695: mov rcx, r14
    rcx = v7046;

    // 0x1404c6698: shr rcx, 0x3c
    rcx = t255;

    // 0x1404c669c: mov r10, r14
    r10 = v7046;

    // 0x1404c669f: shr r10, 0x20
    r10 = t256;

    // 0x1404c66a3: shr r10, cl
    r10 = t257;

    // 0x1404c66b0: add rsi, r9
    rsi = t258;

    // 0x1404c66b3: xor r10, r14
    r10 = t259;

    // 0x1404c66b6: imul r10, r11
    r10 = t260;

    // 0x1404c66c4: mov r14, rdx
    r14 = v7035;

    // 0x1404c66c7: xor r14, r11
    r14 = t261;

    // 0x1404c66ca: imul r14, r11
    r14 = t262;

    // 0x1404c66ce: mov rcx, r14
    rcx = v7107;

    // 0x1404c66d1: shr rcx, 0x3c
    rcx = t263;

    // 0x1404c66d5: mov r9, r14
    r9 = v7107;

    // 0x1404c66d8: shr r9, 0x20
    r9 = t264;

    // 0x1404c66dc: shr r9, cl
    r9 = t265;

    // 0x1404c66df: xor r9, r14
    r9 = t266;

    // 0x1404c66e2: imul r9, r11
    r9 = t267;

    // 0x1404c66e6: mov rax, qword ptr [rbp - 0x40]
    rax = v5004;

    // 0x1404c66ea: mov r12, r15
    r12 = v5628;

    // 0x1404c66f8: xor r10, r9
    r10 = t268;

    // 0x1404c670a: sete dil
    rdi = t269;

    // 0x1404c671e: mov r11, rdx
    r11 = v7035;

    // 0x1404c6721: xor r11, r10
    r11 = t270;

    // 0x1404c6724: imul r11, r10
    r11 = t271;

    // 0x1404c6728: mov rcx, r11
    rcx = v7217;

    // 0x1404c672b: shr rcx, 0x3c
    rcx = t272;

    // 0x1404c672f: mov r14, r11
    r14 = v7217;

    // 0x1404c6732: shr r14, 0x20
    r14 = t273;

    // 0x1404c6736: shr r14, cl
    r14 = t274;

    // 0x1404c6739: xor r14, r11
    r14 = t275;

    // 0x1404c673c: imul r14, r10
    r14 = t276;

    // 0x1404c6740: xor r14, r9
    r14 = t277;

    // 0x1404c675a: mov rax, qword ptr [rbp - 0xd0]
    rax = v5225;

    // 0x1404c6767: sete r10b
    r10 = t278;

    // 0x1404c676b: mov rax, r10
    rax = v7287;

    // 0x1404c677f: mov r11, rdx
    r11 = v7035;

    // 0x1404c6782: xor r11, r10
    r11 = t279;

    // 0x1404c6785: imul r11, r10
    r11 = t280;

    // 0x1404c6789: mov rcx, r11
    rcx = v7313;

    // 0x1404c678c: shr rcx, 0x3c
    rcx = t281;

    // 0x1404c6790: mov r14, r11
    r14 = v7313;

    // 0x1404c6793: shr r14, 0x20
    r14 = t282;

    // 0x1404c6797: shr r14, cl
    r14 = t283;

    // 0x1404c679a: mov rcx, r15
    rcx = v7281;

    // 0x1404c679d: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5240;

    // 0x1404c67ab: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5255;

    // 0x1404c67be: mov r15, rcx
    r15 = v7342;

    // 0x1404c67c1: xor r14, r11
    r14 = t284;

    // 0x1404c67c4: imul r14, r10
    r14 = t285;

    // 0x1404c67c8: mov r10d, edi
    r10 = t286;

    // 0x1404c67cb: and r10b, al
    r10 = t287;

    // 0x1404c67ce: and r10b, r12b
    r10 = t288;

    // 0x1404c67d1: xor r14, r9
    r14 = t289;

    // 0x1404c67e3: sete al
    rax = t290;

    // 0x1404c67f6: mov r14, rdx
    r14 = v7035;

    // 0x1404c67f9: xor r14, r11
    r14 = t291;

    // 0x1404c67fc: imul r14, r11
    r14 = t292;

    // 0x1404c6800: mov rcx, r14
    rcx = v7450;

    // 0x1404c6803: shr rcx, 0x3c
    rcx = t293;

    // 0x1404c6807: mov r12, r14
    r12 = v7450;

    // 0x1404c680a: shr r12, 0x20
    r12 = t294;

    // 0x1404c680e: shr r12, cl
    r12 = t295;

    // 0x1404c6811: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x1404c6819: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5294;

    // 0x1404c6821: xor r12, r14
    r12 = t296;

    // 0x1404c6824: imul r12, r11
    r12 = t297;

    // 0x1404c6828: xor r12, r9
    r12 = t298;

    // 0x1404c6832: mov rcx, r12
    rcx = v7513;

    // 0x1404c6835: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t299;

    // 0x1404c683c: sub rcx, qword ptr [rbp - 0x188]
    rcx = v7533;

    // 0x1404c6843: sub rcx, qword ptr [rbp - 0x10]
    rcx = v7541;

    // 0x1404c6847: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6978;

    // 0x1404c684e: sub rcx, rdi
    rcx = v7549;

    // 0x1404c6851: sub rcx, rsi
    rcx = v7559;

    // 0x1404c685e: add rdx, rcx
    rdx = t300;

    // 0x1404c6861: add r8, qword ptr [rbp - 0x178]
    r8 = t301;

    // 0x1404c6868: add r8, rdi
    r8 = v7585;

    // 0x1404c686b: add r8, rsi
    r8 = v7593;

    // 0x1404c6878: add rcx, r8
    rcx = t302;

    // 0x1404c6885: mov r11, rsi
    r11 = v7621;

    // 0x1404c688c: add rcx, rdx
    rcx = v7611;

    // 0x1404c68a0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3056;

    // 0x1404c68a4: and rdx, r9
    rdx = t303;

    // 0x1404c68a7: add rdx, rdx
    rdx = t304;

    // 0x1404c68b4: lea rcx, [r9 + rdi]
    rcx = t305;

    // 0x1404c68b8: mov r8, rcx
    r8 = v7685;

    // 0x1404c68bb: sub rcx, rdx
    rcx = t306;

    // 0x1404c68c8: and r8, rdx
    r8 = t307;

    // 0x1404c68cb: mov rsi, r9
    rsi = v7666;

    // 0x1404c68ce: shr rsi, 0x2a
    rsi = t308;

    // 0x1404c68d2: shr r9, 0x29
    r9 = t309;

    // 0x1404c68d6: and r9d, 0x2e6953
    r9 = t310;

    // 0x1404c68e0: adc esi, 0
    rsi = t311;

    // 0x1404c68e3: and rcx, rdx
    rcx = t312;

    // 0x1404c68e9: sbb esi, r9d
    rsi = t313;

    // 0x1404c68ec: add esi, 0x1734a9
    rsi = t314;

    // 0x1404c68f2: shl rsi, 0x2a
    rsi = t315;

    // 0x1404c68f6: or rsi, rcx
    rsi = t316;

    // 0x1404c68f9: mov r9, qword ptr [rbp - 0x28]
    r9 = v2949;

    // 0x1404c68fd: sub r9, rsi
    r9 = t317;

    // 0x1404c6900: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x1404c690c: mov r10, qword ptr [rbp - 0x90]
    r10 = v3727;

    // 0x1404c6916: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6162;

    // 0x1404c691a: imul rdi, r9
    rdi = t318;

    // 0x1404c691e: lea rcx, [rsi + rdi]
    rcx = t319;

    // 0x1404c6922: sub r10, rcx
    r10 = t320;

    // 0x1404c692a: sub r9, rdi
    r9 = t321;

    // 0x1404c692d: sub r9, r10
    r9 = v7852;

    // 0x1404c6930: sub rbx, rsi
    rbx = t322;

    // 0x1404c6933: sub rbx, r10
    rbx = v7868;

    // 0x1404c6936: sub rbx, rdi
    rbx = t323;

    // 0x1404c6939: add r10, rcx
    r10 = v7838;

    // 0x1404c693c: mov r13, qword ptr [rbp - 0x80]
    r13 = v6461;

    // 0x1404c6940: mov rcx, r13
    rcx = v7900;

    // 0x1404c6943: or rcx, qword ptr [rbp - 0x68]
    rcx = v6615;

    // 0x1404c694b: mov rsi, r9
    rsi = v7860;

    // 0x1404c6952: sub rbx, rcx
    rbx = v7884;

    // 0x1404c6955: sub rsi, rcx
    rsi = v7922;

    // 0x1404c6958: add r10, rcx
    r10 = v7892;

    // 0x1404c6960: sub rsi, rbx
    rsi = v7936;

    // 0x1404c6963: add r10, rbx
    r10 = v7944;

    // 0x1404c6966: mov rax, qword ptr [rbp - 0x40]
    rax = v7151;

    // 0x1404c696a: or rax, r11
    rax = v7632;

    // 0x1404c6975: add r10, rsi
    r10 = v7964;

    // 0x1404c6984: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3095;

    // 0x1404c698b: mov rbx, r8
    rbx = v8017;

    // 0x1404c6991: mov r14, r8
    r14 = v8017;

    // 0x1404c69a2: mov rsi, rax
    rsi = v8044;

    // 0x1404c69b0: mov rcx, r11
    rcx = v8057;

    // 0x1404c69be: add rcx, r12
    rcx = v8070;

    // 0x1404c69c1: mov r9, rcx
    r9 = v8074;

    // 0x1404c69c4: add rcx, rsi
    rcx = v8050;

    // 0x1404c69e1: mov r15, rcx
    r15 = v8084;

    // 0x1404c69e7: mov rdi, rcx
    rdi = v8084;

    // 0x1404c69ea: add rcx, r10
    rcx = v8108;

    // 0x1404c69ed: add r15, r15
    r15 = v8112;

    // 0x1404c69f0: mov r10, rcx
    r10 = v8121;

    // 0x1404c69f3: sub rcx, r15
    rcx = v8121;

    // 0x1404c6a32: mov rax, rsi
    rax = v8101;

    // 0x1404c6a67: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5309;

    // 0x1404c6a6e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5787;

    // 0x1404c6a98: mov r9, qword ptr [rbp - 0x50]
    r9 = v3056;

    // 0x1404c6a9c: and rdx, r9
    rdx = t324;

    // 0x1404c6a9f: add rdx, rdx
    rdx = t325;

    // 0x1404c6aac: lea rcx, [r9 + rsi]
    rcx = t326;

    // 0x1404c6ab0: mov rdi, rcx
    rdi = v8420;

    // 0x1404c6ab3: sub rcx, rdx
    rcx = t327;

    // 0x1404c6ab6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3030;

    // 0x1404c6aba: mov r8, rbx
    r8 = v8432;

    // 0x1404c6abd: sub r8, rax
    r8 = t328;

    // 0x1404c6ac0: mov rdx, r8
    rdx = v8436;

    // 0x1404c6ac3: mov r15, r8
    r15 = v8436;

    // 0x1404c6ac6: mov r11, qword ptr [rbp - 0x30]
    r11 = v6162;

    // 0x1404c6aca: imul rdx, r11
    rdx = t329;

    // 0x1404c6ace: add rax, rdx
    rax = t330;

    // 0x1404c6adb: and rdi, r10
    rdi = t331;

    // 0x1404c6ade: mov r8, r9
    r8 = v8401;

    // 0x1404c6ae1: shr r8, 0x27
    r8 = t332;

    // 0x1404c6ae5: shr r9, 0x26
    r9 = t333;

    // 0x1404c6ae9: and r9d, 0x78f747
    r9 = t334;

    // 0x1404c6af3: adc r8d, 0
    r8 = t335;

    // 0x1404c6af7: and rcx, r10
    rcx = t336;

    // 0x1404c6afd: sbb r8d, r9d
    r8 = t337;

    // 0x1404c6b00: add r8d, 0x3c7ba3
    r8 = t338;

    // 0x1404c6b07: shl r8, 0x27
    r8 = t339;

    // 0x1404c6b0b: sub rcx, rax
    rcx = t340;

    // 0x1404c6b0e: add rcx, r8
    rcx = t341;

    // 0x1404c6b11: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6188;

    // 0x1404c6b19: add rdx, rcx
    rdx = v8450;

    // 0x1404c6b1c: sub r15, rdx
    r15 = t342;

    // 0x1404c6b29: mov r8, rbx
    r8 = v8432;

    // 0x1404c6b2c: imul r8, rdx
    r8 = t343;

    // 0x1404c6b30: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5496;

    // 0x1404c6b37: imul rbx, rdx
    rbx = t344;

    // 0x1404c6b3b: sub r8, rax
    r8 = t345;

    // 0x1404c6b3e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x1404c6b42: mov rdx, rdi
    rdx = v8612;

    // 0x1404c6b45: sub rdx, rax
    rdx = t346;

    // 0x1404c6b48: sub rbx, rax
    rbx = t347;

    // 0x1404c6b4b: add rax, rcx
    rax = v8454;

    // 0x1404c6b4e: sub r8, rcx
    r8 = v8604;

    // 0x1404c6b51: sub rdx, rcx
    rdx = v8616;

    // 0x1404c6b54: sub rbx, rcx
    rbx = v8624;

    // 0x1404c6b57: mov rcx, r8
    rcx = v8640;

    // 0x1404c6b5e: add rax, rcx
    rax = v8632;

    // 0x1404c6b61: sub r15, rcx
    r15 = v8582;

    // 0x1404c6b64: sub rdx, rcx
    rdx = v8648;

    // 0x1404c6b67: sub rbx, rcx
    rbx = v8656;

    // 0x1404c6b6a: mov rcx, r15
    rcx = v8678;

    // 0x1404c6b6d: mov r9, qword ptr [rbp - 0x68]
    r9 = v6615;

    // 0x1404c6b75: sub rdx, rcx
    rdx = v8686;

    // 0x1404c6b78: add rdx, -0x90
    rdx = t348;

    // 0x1404c6b7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6965;

    // 0x1404c6b87: sub rbx, rcx
    rbx = v8694;

    // 0x1404c6b8a: add rcx, rdx
    rcx = v8728;

    // 0x1404c6b8d: sub rbx, rdx
    rbx = v8732;

    // 0x1404c6b90: add rax, rcx
    rax = v8670;

    // 0x1404c6b93: sub r15, rcx
    r15 = v8678;

    // 0x1404c6b96: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7151;

    // 0x1404c6b9e: add rax, rbx
    rax = v8756;

    // 0x1404c6ba1: sub r15, rbx
    r15 = v8764;

    // 0x1404c6ba4: mov r8, qword ptr [rbp - 0x10]
    r8 = v7621;

    // 0x1404c6bac: add r15, rax
    r15 = v8778;

    // 0x1404c6bd8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3043;

    // 0x1404c6bdf: add rcx, rbx
    rcx = t349;

    // 0x1404c6be2: mov r15, r14
    r15 = v8726;

    // 0x1404c6be5: mov r13, r14
    r13 = v8726;

    // 0x1404c6be8: or r15, rsi
    r15 = v8568;

    // 0x1404c6beb: or r15, r11
    r15 = v8448;

    // 0x1404c6bee: or r15, r8
    r15 = v8878;

    // 0x1404c6bf1: mov r11, r8
    r11 = v8794;

    // 0x1404c6bf4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7904;

    // 0x1404c6bf8: or r15, rbx
    r15 = v8885;

    // 0x1404c6bfb: or r15, rdx
    r15 = v8896;

    // 0x1404c6bfe: mov r14, rdx
    r14 = v8772;

    // 0x1404c6c01: imul r15, rcx
    r15 = t350;

    // 0x1404c6c05: mov r12, r15
    r12 = v8912;

    // 0x1404c6c15: mov r15, rcx
    r15 = v8920;

    // 0x1404c6c2d: mov rsi, rdi
    rsi = v8612;

    // 0x1404c6c34: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3648;

    // 0x1404c6c48: mov rdx, r13
    rdx = v8869;

    // 0x1404c6c4b: mov r8, qword ptr [rbp - 0x160]
    r8 = v2979;

    // 0x1404c6c52: or rdx, r8
    rdx = v8975;

    // 0x1404c6c55: or rdx, r9
    rdx = v8977;

    // 0x1404c6c5b: imul rdx, rsi
    rdx = v8945;

    // 0x1404c6c5f: mov rdi, rsi
    rdi = v8945;

    // 0x1404c6c6c: mov rsi, rdx
    rsi = v8998;

    // 0x1404c6c92: add rsi, rax
    rsi = v9012;

    // 0x1404c6c95: sub r9, rax
    r9 = v9038;

    // 0x1404c6c9c: add r9, rsi
    r9 = v9050;

    // 0x1404c6ca6: add r12, r15
    r12 = t351;

    // 0x1404c6cb0: mov rax, qword ptr [rbp - 0x168]
    rax = v3082;

    // 0x1404c6cb7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3056;

    // 0x1404c6cbb: sub rcx, rax
    rcx = t352;

    // 0x1404c6cd1: mov r13, qword ptr [rbp - 0x170]
    r13 = v2874;

    // 0x1404c6cd8: or r13, r15
    r13 = v9140;

    // 0x1404c6cdb: or r13, qword ptr [rbp - 0x60]
    r13 = v9142;

    // 0x1404c6ce6: imul rcx, r13
    rcx = v9112;

    // 0x1404c6cea: add rcx, rax
    rcx = t353;

    // 0x1404c6cf1: mov r13, rax
    r13 = v9108;

    // 0x1404c6cf4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3727;

    // 0x1404c6cfb: mov rax, rdx
    rax = v9192;

    // 0x1404c6d0f: mov r11, rdx
    r11 = v9192;

    // 0x1404c6d12: and rdi, r10
    rdi = v8462;

    // 0x1404c6d1f: mov rax, r11
    rax = v9216;

    // 0x1404c6d30: or rdx, rax
    rdx = v9252;

    // 0x1404c6d33: sub r13, rdx
    r13 = v9190;

    // 0x1404c6d36: or r15, r8
    r15 = v8975;

    // 0x1404c6d39: mov r11, rbx
    r11 = v8894;

    // 0x1404c6d3c: or r11, r15
    r11 = v9305;

    // 0x1404c6d3f: mov r12, r13
    r12 = v9297;

    // 0x1404c6d42: imul r12, r11
    r12 = v9321;

    // 0x1404c6d46: add rdx, r12
    rdx = v9323;

    // 0x1404c6d49: movzx eax, byte ptr [rbp - 0x1c8]
    rax = t354;

    // 0x1404c6d50: mov ebx, eax
    rbx = t354;

    // 0x1404c6d52: or ebx, 0x7f
    rbx = t355;

    // 0x1404c6d55: mov rcx, qword ptr [rbp - 8]
    rcx = v4050;

    // 0x1404c6d59: dec ecx
    rcx = t356;

    // 0x1404c6d60: and ecx, esi
    rcx = t357;

    // 0x1404c6d67: setne r8b
    r8 = t358;

    // 0x1404c6d74: seta r9b
    r9 = t359;

    // 0x1404c6d78: lea r10d, [r8 + rax]
    r10 = t360;

    // 0x1404c6d7c: add r10d, 0x7f
    r10 = t361;

    // 0x1404c6d80: mov esi, r10d
    rsi = t361;

    // 0x1404c6d83: sub esi, ebx
    rsi = t362;

    // 0x1404c6d85: sub esi, r9d
    rsi = t363;

    // 0x1404c6d88: mov rcx, rsi
    rcx = v9426;

    // 0x1404c6d8b: shl rcx, 0x18
    rcx = t364;

    // 0x1404c6d8f: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t365;

    // 0x1404c6d96: lea r14d, [r8 + rax]
    r14 = t366;

    // 0x1404c6da0: setb dil
    rdi = t367;

    // 0x1404c6da9: sete al
    rax = t368;

    // 0x1404c6dac: and eax, r8d
    rax = t369;

    // 0x1404c6daf: or eax, edi
    rax = t370;

    // 0x1404c6db3: add ebx, r9d
    rbx = t371;

    // 0x1404c6db6: sete dil
    rdi = t372;

    // 0x1404c6dba: and edi, r9d
    rdi = t373;

    // 0x1404c6dc2: seta bl
    rbx = t374;

    // 0x1404c6dcf: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v5642;

    // 0x1404c6dd6: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v5768;

    // 0x1404c6de1: or ebx, edi
    rbx = t375;

    // 0x1404c6de3: sub eax, ebx
    rax = t376;

    // 0x1404c6de5: shl rax, 0x30
    rax = t377;

    // 0x1404c6df3: and rcx, rsi
    rcx = t378;

    // 0x1404c6df6: sub rcx, rdx
    rcx = t379;

    // 0x1404c6df9: add rcx, rax
    rcx = t380;

    // 0x1404c6dfc: sub r13, r12
    r13 = t381;

    // 0x1404c6dff: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6965;

    // 0x1404c6e07: add rdx, rcx
    rdx = v9327;

    // 0x1404c6e0a: sub r13, rcx
    r13 = v9612;

    // 0x1404c6e0d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7974;

    // 0x1404c6e15: add r13, rdx
    r13 = v9626;

    // 0x1404c6e1f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3095;

    // 0x1404c6e2e: imul rax, qword ptr [rbp - 0xb8]
    rax = v9677;

    // 0x1404c6e3d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3108;

    // 0x1404c6e44: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3228;

    // 0x1404c6e4b: sub rdx, rcx
    rdx = v9700;

    // 0x1404c6e4e: imul r11, rdx
    r11 = v9704;

    // 0x1404c6e52: mov r10, qword ptr [rbp - 0x158]
    r10 = v3160;

    // 0x1404c6e59: mov rax, r10
    rax = v9716;

    // 0x1404c6e5c: sub rax, rcx
    rax = v9718;

    // 0x1404c6e5f: add rcx, r11
    rcx = v9712;

    // 0x1404c6e62: sub rax, r11
    rax = t382;

    // 0x1404c6e65: sub rdx, r11
    rdx = t383;

    // 0x1404c6e6c: add rcx, rax
    rcx = v9728;

    // 0x1404c6e6f: sub rdx, rax
    rdx = v9744;

    // 0x1404c6e76: add rdx, rcx
    rdx = v9756;

    // 0x1404c6e80: mov rax, qword ptr [rbp - 0x190]
    rax = v6591;

    // 0x1404c6e87: or rax, qword ptr [rbp - 0x1a0]
    rax = t384;

    // 0x1404c6e8e: setne al
    rax = t385;

    // 0x1404c6e91: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2979;

    // 0x1404c6e98: or al, cl
    rax = t386;

    // 0x1404c6e9a: movzx eax, al
    rax = t387;

    // 0x1404c6e9d: and r15d, eax
    r15 = t388;

    // 0x1404c6ea0: mov rax, qword ptr [rbp - 0xc8]
    rax = v8960;

    // 0x1404c6eac: and eax, r15d
    rax = t389;

    // 0x1404c6eaf: or rax, rsi
    rax = v9839;

    // 0x1404c6eb2: mov r8, qword ptr [rbp - 0x70]
    r8 = v3121;

    // 0x1404c6eb6: imul rax, r8
    rax = t390;

    // 0x1404c6ec4: mov rcx, rax
    rcx = v9855;

    // 0x1404c6ec7: imul rcx, rdx
    rcx = t391;

    // 0x1404c6ecb: add rcx, qword ptr [rbp - 0x198]
    rcx = t392;

    // 0x1404c6ee4: imul rdi, r8
    rdi = t393;

    // 0x1404c6ee8: add rsi, rdi
    rsi = t394;

    // 0x1404c6ef5: imul rax, rdi
    rax = t395;

    // 0x1404c6f03: add rdi, rsi
    rdi = t396;

    // 0x1404c6f06: mov rsi, r8
    rsi = v9853;

    // 0x1404c6f09: imul rsi, rdx
    rsi = t397;

    // 0x1404c6f0d: add rdi, rax
    rdi = t398;

    // 0x1404c6f10: add rsi, rax
    rsi = t399;

    // 0x1404c6f18: add rcx, rdi
    rcx = v9867;

    // 0x1404c6f1b: sub rsi, rdi
    rsi = v9928;

    // 0x1404c6f23: add rsi, rcx
    rsi = v9940;

    // 0x1404c6f34: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3147;

    // 0x1404c6f43: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3134;

    // 0x1404c6f4d: mov r11, qword ptr [rbp - 0x110]
    r11 = v9120;

    // 0x1404c6f5b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7287;

    // 0x1404c6f62: and r9d, dword ptr [rbp - 0x12c]
    r9 = t400;

    // 0x1404c6f69: mov r8, qword ptr [rbp - 0x118]
    r8 = v2904;

    // 0x1404c6f70: mov edx, dword ptr [rbp - 0xd8]
    rdx = t401;

    // 0x1404c6f83: or r9, rdx
    r9 = v10045;

    // 0x1404c6f86: mov edx, dword ptr [rbp - 0x138]
    rdx = t402;

    // 0x1404c6f8f: mov ebx, dword ptr [rbp - 0x134]
    rbx = t403;

    // 0x1404c6f95: and ebx, dword ptr [rbp - 0x13c]
    rbx = t404;

    // 0x1404c6fa0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4293;

    // 0x1404c6fa7: and r8d, dword ptr [rbp - 0x74]
    r8 = t405;

    // 0x1404c6fae: or r8, r9
    r8 = v10052;

    // 0x1404c6fb1: mov rdx, rdi
    rdx = v9997;

    // 0x1404c6fb4: imul rdx, r8
    rdx = v10118;

    // 0x1404c6fb8: imul r8, rsi
    r8 = v9985;

    // 0x1404c6fd0: mov r11, r10
    r11 = v9716;

    // 0x1404c6fd3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8838;

    // 0x1404c6fd7: add r11, rcx
    r11 = t406;

    // 0x1404c6fda: mov r9, qword ptr [rbp - 0x30]
    r9 = v6162;

    // 0x1404c6fde: imul r9, r11
    r9 = t407;

    // 0x1404c6fe2: mov rax, qword ptr [rbp - 8]
    rax = v4050;

    // 0x1404c6fe6: add rax, rcx
    rax = t408;

    // 0x1404c6fe9: sub rax, r9
    rax = t409;

    // 0x1404c6ff5: lea rcx, [r9 + rax]
    rcx = v10180;

    // 0x1404c6ffd: sub r11, rcx
    r11 = t410;

    // 0x1404c7000: mov r14, qword ptr [rbp - 0x28]
    r14 = v7904;

    // 0x1404c700d: mov r15, qword ptr [rbp - 0x168]
    r15 = v3082;

    // 0x1404c7014: mov eax, r15d
    rax = t411;

    // 0x1404c7017: and eax, edx
    rax = t412;

    // 0x1404c7019: add eax, eax
    rax = t413;

    // 0x1404c701b: lea edi, [r15 + rdx]
    rdi = t414;

    // 0x1404c7024: and edi, ecx
    rdi = t415;

    // 0x1404c7026: neg eax
    rax = t416;

    // 0x1404c7028: lea r13d, [r15 + rax]
    r13 = t417;

    // 0x1404c702c: add r13d, 0x7c3651
    r13 = t418;

    // 0x1404c7033: and r13d, ecx
    r13 = t419;

    // 0x1404c703c: mov rax, r15
    rax = v10246;

    // 0x1404c703f: shr rax, 0x18
    rax = t420;

    // 0x1404c7043: mov rcx, r15
    rcx = v10246;

    // 0x1404c7046: shr rcx, 0x17
    rcx = t421;

    // 0x1404c704a: and ecx, 0xfff865f8
    rcx = t422;

    // 0x1404c7054: setb bl
    rbx = t423;

    // 0x1404c705c: seta sil
    rsi = t424;

    // 0x1404c7060: add eax, ebx
    rax = t425;

    // 0x1404c7067: lea r8d, [rax + rdx]
    r8 = t426;

    // 0x1404c706b: mov edi, r8d
    rdi = t426;

    // 0x1404c706e: and edi, r12d
    rdi = t427;

    // 0x1404c7071: sub r8d, ecx
    r8 = t428;

    // 0x1404c7074: sub r8d, esi
    r8 = t429;

    // 0x1404c7077: and r12d, r8d
    r12 = t430;

    // 0x1404c707a: shl r8, 0x18
    r8 = t431;

    // 0x1404c707e: or r13, r8
    r13 = t432;

    // 0x1404c7081: mov r8, r15
    r8 = v10246;

    // 0x1404c7084: shr r8, 0x30
    r8 = t433;

    // 0x1404c7088: shr r15, 0x2f
    r15 = t434;

    // 0x1404c708c: and r15d, 0x414e
    r15 = t435;

    // 0x1404c7098: setb r10b
    r10 = t436;

    // 0x1404c70a3: sete dl
    rdx = t437;

    // 0x1404c70a6: and edx, ebx
    rdx = t438;

    // 0x1404c70a8: or edx, r10d
    rdx = t439;

    // 0x1404c70ab: or ecx, esi
    rcx = t440;

    // 0x1404c70ad: neg ecx
    rcx = t441;

    // 0x1404c70b7: sete al
    rax = t442;

    // 0x1404c70ba: and eax, esi
    rax = t443;

    // 0x1404c70c1: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x1404c70c8: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7645;

    // 0x1404c70d3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7996;

    // 0x1404c70df: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8800;

    // 0x1404c70eb: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9089;

    // 0x1404c70f7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9171;

    // 0x1404c7103: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9070;

    // 0x1404c7112: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9648;

    // 0x1404c7121: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x1404c7125: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9685;

    // 0x1404c7139: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9776;

    // 0x1404c7148: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9960;

    // 0x1404c7154: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10147;

    // 0x1404c7163: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10128;

    // 0x1404c7172: seta cl
    rcx = t444;

    // 0x1404c7175: or ecx, eax
    rcx = t445;

    // 0x1404c7177: or ecx, r15d
    rcx = t446;

    // 0x1404c717a: add edx, r8d
    rdx = t447;

    // 0x1404c717d: sub edx, ecx
    rdx = t448;

    // 0x1404c7189: and r13, rax
    r13 = t449;

    // 0x1404c718c: add r13, qword ptr [rbp - 0x58]
    r13 = t450;

    // 0x1404c7190: sub r13, r9
    r13 = t451;

    // 0x1404c7193: add edx, 0xffffa0a7
    rdx = t452;

    // 0x1404c7199: shl rdx, 0x30
    rdx = t453;

    // 0x1404c719d: add r13, rdx
    r13 = t454;

    // 0x1404c71a0: sub r13, qword ptr [rbp - 8]
    r13 = v10804;

    // 0x1404c71a4: sub r13, r14
    r13 = v10812;

    // 0x1404c71a7: mov r15, qword ptr [rbp - 0x18]
    r15 = v6965;

    // 0x1404c71af: mov rax, r11
    rax = v10230;

    // 0x1404c71b2: sub rax, r14
    rax = v10834;

    // 0x1404c71b5: sub rax, r13
    rax = v10836;

    // 0x1404c71bd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8920;

    // 0x1404c71c4: add rcx, qword ptr [rbp - 0x20]
    rcx = t455;

    // 0x1404c71c8: add rcx, r14
    rcx = v10858;

    // 0x1404c71cb: add rcx, r13
    rcx = v10866;

    // 0x1404c71ce: add rcx, rax
    rcx = v10874;

    // 0x1404c71e3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6461;

    // 0x1404c71f5: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v6045;

    // 0x1404c71fc: sub rax, r9
    rax = t456;

    // 0x1404c721b: add rdi, rcx
    rdi = v10931;

    // 0x1404c721e: mov r10, qword ptr [rbp - 0x68]
    r10 = v6615;

    // 0x1404c7226: sub rcx, rdi
    rcx = v10905;

    // 0x1404c7229: add rsi, rcx
    rsi = v10925;

    // 0x1404c722c: mov r8, qword ptr [rbp - 0x178]
    r8 = v2792;

    // 0x1404c7233: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7513;

    // 0x1404c723a: add r11, r8
    r11 = t457;

    // 0x1404c723d: add r11, rcx
    r11 = v10967;

    // 0x1404c7240: mov r14, qword ptr [rbp - 0x40]
    r14 = v7151;

    // 0x1404c7248: sub r11, rsi
    r11 = v10975;

    // 0x1404c7255: add rcx, r11
    rcx = t458;

    // 0x1404c7258: add rdi, rdx
    rdi = v10927;

    // 0x1404c725b: add rdi, rsi
    rdi = v10985;

    // 0x1404c7268: add rdx, rdi
    rdx = v11023;

    // 0x1404c726b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7621;

    // 0x1404c7273: add rdx, rcx
    rdx = v11025;

    // 0x1404c727e: mov rsi, r9
    rsi = v10911;

    // 0x1404c7281: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6684;

    // 0x1404c7288: sub rdx, r9
    rdx = t459;

    // 0x1404c728b: sub rdx, rax
    rdx = v11062;

    // 0x1404c7298: add rcx, rdx
    rcx = t460;

    // 0x1404c729f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6950;

    // 0x1404c72a6: add rdx, qword ptr [rbp - 0x1b8]
    rdx = t461;

    // 0x1404c72ad: sub rdx, r9
    rdx = t462;

    // 0x1404c72b0: sub rdx, rcx
    rdx = v11102;

    // 0x1404c72b3: sub rdx, rax
    rdx = v11110;

    // 0x1404c72b6: mov rdi, rdx
    rdi = v11118;

    // 0x1404c72c3: add rdx, rdi
    rdx = t463;

    // 0x1404c72c6: add rsi, r8
    rsi = t464;

    // 0x1404c72c9: add rsi, rax
    rsi = v11138;

    // 0x1404c72cc: add rsi, rcx
    rsi = v11146;

    // 0x1404c72d9: add rax, rsi
    rax = t465;

    // 0x1404c72e0: add rax, rdx
    rax = v11164;

    // 0x1404c72f5: mov r8, qword ptr [rbp - 0x30]
    r8 = v6162;

    // 0x1404c72f9: mov rax, r8
    rax = v11197;

    // 0x1404c7306: imul r8, rdx
    r8 = t466;

    // 0x1404c7314: add rdx, r8
    rdx = t467;

    // 0x1404c731c: sub r8, rdx
    r8 = v11203;

    // 0x1404c731f: lea rsi, [r8 + rcx]
    rsi = t468;

    // 0x1404c7328: sub r8, rsi
    r8 = v11221;

    // 0x1404c7335: add rdi, r8
    rdi = t469;

    // 0x1404c733c: imul rax, rcx
    rax = t470;

    // 0x1404c7340: sub r8, rdi
    r8 = v11235;

    // 0x1404c7343: add rcx, r8
    rcx = t471;

    // 0x1404c734a: sub r8, rcx
    r8 = v11261;

    // 0x1404c734d: mov r9, r8
    r9 = v11281;

    // 0x1404c735a: add r8, r9
    r8 = t472;

    // 0x1404c7361: add rax, qword ptr [rbp - 0x128]
    rax = t473;

    // 0x1404c7368: add rax, rdx
    rax = v11305;

    // 0x1404c736b: add rax, rsi
    rax = v11313;

    // 0x1404c736e: add rax, rdi
    rax = v11321;

    // 0x1404c7371: add rax, rcx
    rax = v11329;

    // 0x1404c7374: add rax, r8
    rax = v11337;

    // 0x1404c7377: add rax, rbx
    rax = t474;

    // 0x1404c7384: add rcx, rax
    rcx = t475;

    // 0x1404c738e: pop rbp
    rbp = v2057;

    // 0x140396fa8: mov rsp, r12
    rsp = v10565;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10580;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10593;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10606;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10619;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10645;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10662;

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
    rbx = v10675;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10688;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10882;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v11453;

    // 0x14001603c: mov rax, rcx
    rax = v11397;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v11397;

    // 0x140016056: imul r10, r9
    r10 = t476;

    // 0x14001605a: mov rbx, r10
    rbx = v11541;

    // 0x14001605d: shr rbx, 0x20
    rbx = t477;

    // 0x140016061: mov rcx, r10
    rcx = v11541;

    // 0x140016064: shr rcx, 0x3c
    rcx = t478;

    // 0x140016068: shr rbx, cl
    rbx = t479;

    // 0x14001606b: xor rbx, r10
    rbx = t480;

    // 0x14001606e: imul rbx, r9
    rbx = t481;

    // 0x140016072: xor rbx, rax
    rbx = t482;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t483;

    // 0x140016099: xor rdi, rax
    rdi = t484;

    // 0x14001609c: xor rdi, rcx
    rdi = t485;

    // 0x14001609f: imul rbx, rdx
    rbx = t486;

    // 0x1400160aa: sub rax, rbx
    rax = t487;

    // 0x1400160ad: mov rcx, rdi
    rcx = v11616;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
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
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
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
    *(uint8_t*)0x7fff001fee97 = t502;
    *(uint8_t*)0x7fff001fee96 = t503;
    *(uint8_t*)0x7fff001fee95 = t504;
    *(uint8_t*)0x7fff001fee94 = t505;
    *(uint8_t*)0x7fff001fee93 = t506;
    *(uint8_t*)0x7fff001fee92 = t507;
    *(uint8_t*)0x7fff001fee91 = t508;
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
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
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
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t530;
    *(uint8_t*)0x7fff001fef3e = t531;
    *(uint8_t*)0x7fff001fef3d = t532;
    *(uint8_t*)0x7fff001fef3c = t533;
    *(uint8_t*)0x7fff001fef3b = t534;
    *(uint8_t*)0x7fff001fef3a = t535;
    *(uint8_t*)0x7fff001fef39 = t536;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t537;
    *(uint8_t*)0x7fff001fef46 = t538;
    *(uint8_t*)0x7fff001fef45 = t539;
    *(uint8_t*)0x7fff001fef44 = t540;
    *(uint8_t*)0x7fff001fef43 = t541;
    *(uint8_t*)0x7fff001fef42 = t542;
    *(uint8_t*)0x7fff001fef41 = t543;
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
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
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
    *(uint8_t*)0x7fff001fef97 = t551;
    *(uint8_t*)0x7fff001fef96 = t552;
    *(uint8_t*)0x7fff001fef95 = t553;
    *(uint8_t*)0x7fff001fef94 = t554;
    *(uint8_t*)0x7fff001fef93 = t555;
    *(uint8_t*)0x7fff001fef92 = t556;
    *(uint8_t*)0x7fff001fef91 = t557;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t558;
    *(uint8_t*)0x7fff001fef9e = t559;
    *(uint8_t*)0x7fff001fef9d = t560;
    *(uint8_t*)0x7fff001fef9c = t561;
    *(uint8_t*)0x7fff001fef9b = t562;
    *(uint8_t*)0x7fff001fef9a = t563;
    *(uint8_t*)0x7fff001fef99 = t564;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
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

    // 0x14046e077: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142994ef7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142994f08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404c5880: push rbp
    *(uint8_t*)0x7fff001fee37 = t544;
    *(uint8_t*)0x7fff001fee36 = t545;
    *(uint8_t*)0x7fff001fee35 = t546;
    *(uint8_t*)0x7fff001fee34 = t547;
    *(uint8_t*)0x7fff001fee33 = t548;
    *(uint8_t*)0x7fff001fee32 = t549;
    *(uint8_t*)0x7fff001fee31 = t550;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404c588f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x97;
    *(uint8_t*)0x7fff001fecbe = 0x66;
    *(uint8_t*)0x7fff001fecbd = 0xad;
    *(uint8_t*)0x7fff001fecbc = 0xf0;
    *(uint8_t*)0x7fff001fecbb = 0x7d;
    *(uint8_t*)0x7fff001fecba = 0x17;
    *(uint8_t*)0x7fff001fecb9 = 0x54;
    *(uint64_t*)0x7fff001fecb8 = v2792;

    // 0x1404c58bd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1404c58dd: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xaf6a9b9337c96f5d;

    // 0x1404c58e4: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2874;

    // 0x1404c58f7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xaf6a9b9337c96f5e;

    // 0x1404c5901: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2904;

    // 0x1404c5914: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xde4329bc353af51e;

    // 0x1404c591b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x1404c5924: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t572;
    *(uint8_t*)0x7fff001fee0e = t573;
    *(uint8_t*)0x7fff001fee0d = t574;
    *(uint8_t*)0x7fff001fee0c = t575;
    *(uint8_t*)0x7fff001fee0b = t576;
    *(uint8_t*)0x7fff001fee0a = t577;
    *(uint8_t*)0x7fff001fee09 = t578;
    *(uint64_t*)0x7fff001fee08 = v2949;

    // 0x1404c5934: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xde4329bc353af51d;

    // 0x1404c593b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2979;

    // 0x1404c5945: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2992;

    // 0x1404c5958: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t579;
    *(uint8_t*)0x7fff001fedde = t580;
    *(uint8_t*)0x7fff001feddd = t581;
    *(uint8_t*)0x7fff001feddc = t582;
    *(uint8_t*)0x7fff001feddb = t583;
    *(uint8_t*)0x7fff001fedda = t584;
    *(uint8_t*)0x7fff001fedd9 = t585;
    *(uint64_t*)0x7fff001fedd8 = v3030;

    // 0x1404c5961: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t586;
    *(uint8_t*)0x7fff001fed9e = t587;
    *(uint8_t*)0x7fff001fed9d = t588;
    *(uint8_t*)0x7fff001fed9c = t589;
    *(uint8_t*)0x7fff001fed9b = t590;
    *(uint8_t*)0x7fff001fed9a = t591;
    *(uint8_t*)0x7fff001fed99 = t592;
    *(uint64_t*)0x7fff001fed98 = v3043;

    // 0x1404c5970: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v3056;

    // 0x1404c597c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3069;

    // 0x1404c598b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t600;
    *(uint8_t*)0x7fff001fecce = t601;
    *(uint8_t*)0x7fff001feccd = t602;
    *(uint8_t*)0x7fff001feccc = t603;
    *(uint8_t*)0x7fff001feccb = t604;
    *(uint8_t*)0x7fff001fecca = t605;
    *(uint8_t*)0x7fff001fecc9 = t606;
    *(uint64_t*)0x7fff001fecc8 = v3082;

    // 0x1404c599a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3095;

    // 0x1404c59a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t607;
    *(uint8_t*)0x7fff001fed86 = t608;
    *(uint8_t*)0x7fff001fed85 = t609;
    *(uint8_t*)0x7fff001fed84 = t610;
    *(uint8_t*)0x7fff001fed83 = t611;
    *(uint8_t*)0x7fff001fed82 = t612;
    *(uint8_t*)0x7fff001fed81 = t613;
    *(uint64_t*)0x7fff001fed80 = v3108;

    // 0x1404c59b8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t614;
    *(uint8_t*)0x7fff001fedc6 = t615;
    *(uint8_t*)0x7fff001fedc5 = t616;
    *(uint8_t*)0x7fff001fedc4 = t617;
    *(uint8_t*)0x7fff001fedc3 = t618;
    *(uint8_t*)0x7fff001fedc2 = t619;
    *(uint8_t*)0x7fff001fedc1 = t620;
    *(uint64_t*)0x7fff001fedc0 = v3121;

    // 0x1404c59c4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3134;

    // 0x1404c59d3: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3147;

    // 0x1404c59e2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t621;
    *(uint8_t*)0x7fff001fecde = t622;
    *(uint8_t*)0x7fff001fecdd = t623;
    *(uint8_t*)0x7fff001fecdc = t624;
    *(uint8_t*)0x7fff001fecdb = t625;
    *(uint8_t*)0x7fff001fecda = t626;
    *(uint8_t*)0x7fff001fecd9 = t627;
    *(uint64_t*)0x7fff001fecd8 = v3160;

    // 0x1404c5a04: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1404c5a3a: cmp r9, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404c5a85: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x1404c5ad9: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3228;

    // 0x1404c5b82: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3648;

    // 0x1404c5bbc: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3727;

    // 0x1404c5bff: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fece7 = t628;
    *(uint8_t*)0x7fff001fece6 = t629;
    *(uint8_t*)0x7fff001fece5 = t630;
    *(uint8_t*)0x7fff001fece4 = t631;
    *(uint8_t*)0x7fff001fece3 = t632;
    *(uint8_t*)0x7fff001fece2 = t633;
    *(uint8_t*)0x7fff001fece1 = t634;
    *(uint64_t*)0x7fff001fece0 = v3787;

    // 0x1404c5c28: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fece7 = t635;
    *(uint8_t*)0x7fff001fece6 = t636;
    *(uint8_t*)0x7fff001fece5 = t637;
    *(uint8_t*)0x7fff001fece4 = t638;
    *(uint8_t*)0x7fff001fece3 = t639;
    *(uint8_t*)0x7fff001fece2 = t640;
    *(uint8_t*)0x7fff001fece1 = t641;
    *(uint64_t*)0x7fff001fece0 = v3831;

    // 0x1404c5c51: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fece7 = t642;
    *(uint8_t*)0x7fff001fece6 = t643;
    *(uint8_t*)0x7fff001fece5 = t644;
    *(uint8_t*)0x7fff001fece4 = t645;
    *(uint8_t*)0x7fff001fece3 = t646;
    *(uint8_t*)0x7fff001fece2 = t647;
    *(uint8_t*)0x7fff001fece1 = t648;
    *(uint64_t*)0x7fff001fece0 = v3875;

    // 0x1404c5c7d: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fece7 = t649;
    *(uint8_t*)0x7fff001fece6 = t650;
    *(uint8_t*)0x7fff001fece5 = t651;
    *(uint8_t*)0x7fff001fece4 = t652;
    *(uint8_t*)0x7fff001fece3 = t653;
    *(uint8_t*)0x7fff001fece2 = t654;
    *(uint8_t*)0x7fff001fece1 = t655;
    *(uint64_t*)0x7fff001fece0 = v3919;

    // 0x1404c5d27: mov qword ptr [rcx + r11], rdi
    *(uint64_t*)0x7fff001fece0 = v4082;

    // 0x1404c5db1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4250;

    // 0x1404c5dc4: cmp r8, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x1404c5dcb: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4293;

    // 0x1404c5ddc: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t657;
    *(uint8_t*)0x7fff001fee2e = t658;
    *(uint8_t*)0x7fff001fee2d = t659;
    *(uint8_t*)0x7fff001fee2c = t660;
    *(uint8_t*)0x7fff001fee2b = t661;
    *(uint8_t*)0x7fff001fee2a = t662;
    *(uint8_t*)0x7fff001fee29 = t663;
    *(uint64_t*)0x7fff001fee28 = v4050;

    // 0x1404c5e05: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t664;
    *(uint8_t*)0x7fff001fee26 = t665;
    *(uint8_t*)0x7fff001fee25 = t666;
    *(uint8_t*)0x7fff001fee24 = t667;
    *(uint8_t*)0x7fff001fee23 = t668;
    *(uint8_t*)0x7fff001fee22 = t669;
    *(uint8_t*)0x7fff001fee21 = t670;
    *(uint64_t*)0x7fff001fee20 = v4232;

    // 0x1404c5e15: cmp r11, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x1404c5e1c: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t672;
    *(uint32_t*)0x7fff001fedb8 = t673;

    // 0x1404c5e5a: cmp r11, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x1404c5e60: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t675;
    *(uint32_t*)0x7fff001fedbc = t676;

    // 0x1404c5e67: mov eax, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1404c5e69: and eax, 0xff8
    *(bytes<0>*)<sym> = t678;

    // 0x1404c5e6e: mov ecx, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1404c5e70: shr ecx, 3
    *(bytes<0>*)<sym> = t679;

    // 0x1404c5e73: and ecx, 0x1ffffe00
    *(bytes<0>*)<sym> = t680;

    // 0x1404c5e79: shr eax, 3
    *(bytes<0>*)<sym> = t681;

    // 0x1404c5e7c: or eax, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x1404c5e7e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t683;
    *(uint8_t*)0x7fff001fedfe = t684;
    *(uint8_t*)0x7fff001fedfd = t685;
    *(uint8_t*)0x7fff001fedfc = t686;
    *(uint8_t*)0x7fff001fedfb = t687;
    *(uint8_t*)0x7fff001fedfa = t688;
    *(uint8_t*)0x7fff001fedf9 = t689;
    *(uint64_t*)0x7fff001fedf8 = v4537;

    // 0x1404c5e89: mov r8d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1404c5e8f: and r8d, 7
    *(bytes<0>*)<sym> = t690;

    // 0x1404c5ef5: mov r14d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1404c5ef8: shl r14d, 0x15
    *(bytes<0>*)<sym> = t692;

    // 0x1404c5eff: and eax, 0xe00000
    *(bytes<0>*)<sym> = t693;

    // 0x1404c5f04: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t694;
    *(uint8_t*)0x7fff001fedb2 = t695;
    *(uint8_t*)0x7fff001fedb1 = t696;
    *(uint32_t*)0x7fff001fedb0 = v4708;

    // 0x1404c5f19: cmp r12, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x1404c5f1f: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = t698;
    *(uint32_t*)0x7fff001fecf8 = t699;

    // 0x1404c5f2f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t700;
    *(uint8_t*)0x7fff001fed5e = t701;
    *(uint8_t*)0x7fff001fed5d = t702;
    *(uint8_t*)0x7fff001fed5c = t703;
    *(uint8_t*)0x7fff001fed5b = t704;
    *(uint8_t*)0x7fff001fed5a = t705;
    *(uint8_t*)0x7fff001fed59 = t706;
    *(uint64_t*)0x7fff001fed58 = v4642;

    // 0x1404c5f58: mov qword ptr [r9 + r8], rsi
    *(uint64_t*)0x7fff001fece0 = v4240;

    // 0x1404c5f66: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t707;
    *(uint8_t*)0x7fff001fed36 = t708;
    *(uint8_t*)0x7fff001fed35 = t709;
    *(uint8_t*)0x7fff001fed34 = t710;
    *(uint8_t*)0x7fff001fed33 = t711;
    *(uint8_t*)0x7fff001fed32 = t712;
    *(uint8_t*)0x7fff001fed31 = t713;
    *(uint64_t*)0x7fff001fed30 = v4730;

    // 0x1404c5f79: cmp r13, rcx
    *(bytes<0>*)<sym> = t714;

    // 0x1404c5f80: mov r12d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x1404c5f83: mov dword ptr [rbp - 0x13c], esi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = t716;
    *(uint32_t*)0x7fff001fecf4 = t715;

    // 0x1404c5fc4: cmp r9, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x1404c5fcb: mov dword ptr [rbp - 0x134], esi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = t718;
    *(uint32_t*)0x7fff001fecfc = t719;

    // 0x1404c5fd4: and ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1404c5fd6: and ecx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1404c5fd8: and ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t722;

    // 0x1404c5fde: mov esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t673;

    // 0x1404c5fe4: and r12d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t723;

    // 0x1404c5fe8: and r12d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x1404c605b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t725;
    *(uint8_t*)0x7fff001fedf6 = t726;
    *(uint8_t*)0x7fff001fedf5 = t727;
    *(uint8_t*)0x7fff001fedf4 = t728;
    *(uint8_t*)0x7fff001fedf3 = t729;
    *(uint8_t*)0x7fff001fedf2 = t730;
    *(uint8_t*)0x7fff001fedf1 = t731;
    *(uint64_t*)0x7fff001fedf0 = v5004;

    // 0x1404c6075: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t732;
    *(uint8_t*)0x7fff001fec6e = t733;
    *(uint8_t*)0x7fff001fec6d = t734;
    *(uint8_t*)0x7fff001fec6c = t735;
    *(uint8_t*)0x7fff001fec6b = t736;
    *(uint8_t*)0x7fff001fec6a = t737;
    *(uint8_t*)0x7fff001fec69 = t738;
    *(uint64_t*)0x7fff001fec68 = v5142;

    // 0x1404c607c: lea r13d, [rax + r14]
    *(bytes<0>*)<sym> = t739;

    // 0x1404c6080: and r14d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x1404c6086: sub r13d, r14d
    *(bytes<0>*)<sym> = t741;

    // 0x1404c6094: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5184;

    // 0x1404c60a8: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x80538086;

    // 0x1404c60b2: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v5225;

    // 0x1404c60bd: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5240;

    // 0x1404c60c8: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v5255;

    // 0x1404c60db: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x805280ac;

    // 0x1404c60e5: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5294;

    // 0x1404c60ed: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5309;

    // 0x1404c6107: mov esi, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1404c6109: and esi, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1404c610b: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = t744;
    *(uint8_t*)0x7fff001fed02 = t745;
    *(uint8_t*)0x7fff001fed01 = t746;
    *(uint8_t*)0x7fff001fed00 = t747;
    *(uint32_t*)0x7fff001fed00 = v5350;

    // 0x1404c6111: and edx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x1404c6116: and esi, eax
    *(bytes<0>*)<sym> = t749;

    // 0x1404c611c: mov eax, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1404c611e: and eax, 0xffffff
    *(bytes<0>*)<sym> = t750;

    // 0x1404c6123: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t751;
    *(uint8_t*)0x7fff001fec76 = t752;
    *(uint8_t*)0x7fff001fec75 = t753;
    *(uint8_t*)0x7fff001fec74 = t754;
    *(uint8_t*)0x7fff001fec73 = t755;
    *(uint8_t*)0x7fff001fec72 = t756;
    *(uint8_t*)0x7fff001fec71 = t757;
    *(uint64_t*)0x7fff001fec70 = v5394;

    // 0x1404c6131: mov r14d, edi
    *(bytes<0>*)<sym> = t758;

    // 0x1404c6138: and r14d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x1404c613b: cmp edx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x1404c6142: cmp edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t761;

    // 0x1404c6148: sub edi, r14d
    *(bytes<0>*)<sym> = t762;

    // 0x1404c615f: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t763;
    *(uint8_t*)0x7fff001fed4e = t764;
    *(uint8_t*)0x7fff001fed4d = t765;
    *(uint8_t*)0x7fff001fed4c = t766;
    *(uint8_t*)0x7fff001fed4b = t767;
    *(uint8_t*)0x7fff001fed4a = t768;
    *(uint8_t*)0x7fff001fed49 = t769;
    *(uint64_t*)0x7fff001fed48 = v5496;

    // 0x1404c61e5: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0xa3;
    *(uint8_t*)0x7fff001fec86 = 0xa2;
    *(uint8_t*)0x7fff001fec85 = 0x34;
    *(uint8_t*)0x7fff001fec84 = 0xd1;
    *(uint8_t*)0x7fff001fec83 = 0x74;
    *(uint8_t*)0x7fff001fec82 = 0x65;
    *(uint8_t*)0x7fff001fec81 = 0xf8;
    *(uint64_t*)0x7fff001fec80 = v5642;

    // 0x1404c625b: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x1;
    *(uint8_t*)0x7fff001fec89 = 0x60;
    *(uint64_t*)0x7fff001fec88 = v5768;

    // 0x1404c6265: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t770;
    *(uint8_t*)0x7fff001fed6e = t771;
    *(uint8_t*)0x7fff001fed6d = t772;
    *(uint8_t*)0x7fff001fed6c = t773;
    *(uint8_t*)0x7fff001fed6b = t774;
    *(uint8_t*)0x7fff001fed6a = t775;
    *(uint8_t*)0x7fff001fed69 = t776;
    *(uint64_t*)0x7fff001fed68 = v5787;

    // 0x1404c6346: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t777;
    *(uint8_t*)0x7fff001fec66 = t778;
    *(uint8_t*)0x7fff001fec65 = t779;
    *(uint8_t*)0x7fff001fec64 = t780;
    *(uint8_t*)0x7fff001fec63 = t781;
    *(uint8_t*)0x7fff001fec62 = t782;
    *(uint8_t*)0x7fff001fec61 = t783;
    *(uint64_t*)0x7fff001fec60 = v6045;

    // 0x1404c639d: cmp r14, rcx
    *(bytes<0>*)<sym> = t784;

    // 0x1404c63a8: and eax, r10d
    *(bytes<0>*)<sym> = t785;

    // 0x1404c63ab: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t786;
    *(uint8_t*)0x7fff001fee06 = t787;
    *(uint8_t*)0x7fff001fee05 = t788;
    *(uint8_t*)0x7fff001fee04 = t789;
    *(uint8_t*)0x7fff001fee03 = t790;
    *(uint8_t*)0x7fff001fee02 = t791;
    *(uint8_t*)0x7fff001fee01 = t792;
    *(uint64_t*)0x7fff001fee00 = v6162;

    // 0x1404c63bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6188;

    // 0x1404c64b2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6461;

    // 0x1404c64c0: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t793;
    *(uint8_t*)0x7fff001fec96 = t794;
    *(uint8_t*)0x7fff001fec95 = t795;
    *(uint8_t*)0x7fff001fec94 = t796;
    *(uint8_t*)0x7fff001fec93 = t797;
    *(uint8_t*)0x7fff001fec92 = t798;
    *(uint8_t*)0x7fff001fec91 = t799;
    *(uint64_t*)0x7fff001fec90 = v6480;

    // 0x1404c64d8: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t800;
    *(uint8_t*)0x7fff001fec9e = t801;
    *(uint8_t*)0x7fff001fec9d = t802;
    *(uint8_t*)0x7fff001fec9c = t803;
    *(uint8_t*)0x7fff001fec9b = t804;
    *(uint8_t*)0x7fff001fec9a = t805;
    *(uint8_t*)0x7fff001fec99 = t806;
    *(uint64_t*)0x7fff001fec98 = v6233;

    // 0x1404c6525: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t807;
    *(uint8_t*)0x7fff001feca6 = t808;
    *(uint8_t*)0x7fff001feca5 = t809;
    *(uint8_t*)0x7fff001feca4 = t810;
    *(uint8_t*)0x7fff001feca3 = t811;
    *(uint8_t*)0x7fff001feca2 = t812;
    *(uint8_t*)0x7fff001feca1 = t813;
    *(uint64_t*)0x7fff001feca0 = v6591;

    // 0x1404c653d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6615;

    // 0x1404c656d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t814;
    *(uint8_t*)0x7fff001fed2e = t815;
    *(uint8_t*)0x7fff001fed2d = t816;
    *(uint8_t*)0x7fff001fed2c = t817;
    *(uint8_t*)0x7fff001fed2b = t818;
    *(uint8_t*)0x7fff001fed2a = t819;
    *(uint8_t*)0x7fff001fed29 = t820;
    *(uint64_t*)0x7fff001fed28 = v6684;

    // 0x1404c65be: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t821;
    *(uint8_t*)0x7fff001fec7e = t822;
    *(uint8_t*)0x7fff001fec7d = t823;
    *(uint8_t*)0x7fff001fec7c = t824;
    *(uint8_t*)0x7fff001fec7b = t825;
    *(uint8_t*)0x7fff001fec7a = t826;
    *(uint8_t*)0x7fff001fec79 = t827;
    *(uint64_t*)0x7fff001fec78 = v6781;

    // 0x1404c6626: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6478;

    // 0x1404c6631: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6882;

    // 0x1404c6635: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t828;
    *(uint8_t*)0x7fff001fed7e = t829;
    *(uint8_t*)0x7fff001fed7d = t830;
    *(uint8_t*)0x7fff001fed7c = t831;
    *(uint8_t*)0x7fff001fed7b = t832;
    *(uint8_t*)0x7fff001fed7a = t833;
    *(uint8_t*)0x7fff001fed79 = t834;
    *(uint64_t*)0x7fff001fed78 = v6283;

    // 0x1404c6651: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t835;
    *(uint8_t*)0x7fff001fed36 = t836;
    *(uint8_t*)0x7fff001fed35 = t837;
    *(uint8_t*)0x7fff001fed34 = t838;
    *(uint8_t*)0x7fff001fed33 = t839;
    *(uint8_t*)0x7fff001fed32 = t840;
    *(uint8_t*)0x7fff001fed31 = t841;
    *(uint64_t*)0x7fff001fed30 = v6950;

    // 0x1404c665c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6965;

    // 0x1404c6664: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6978;

    // 0x1404c66f0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7151;

    // 0x1404c6707: cmp r10, rcx
    *(bytes<0>*)<sym> = t842;

    // 0x1404c670e: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = t843;

    // 0x1404c6750: cmp r14, rcx
    *(bytes<0>*)<sym> = t844;

    // 0x1404c676e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7287;

    // 0x1404c67a4: movdqu xmmword ptr [r13 + r15], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x52a315b080538086;

    // 0x1404c67b9: mov dword ptr [r13 + rcx], r15d
    *(uint32_t*)0x7fff001fece0 = 0x805280ac;

    // 0x1404c67c8: mov r10d, edi
    *(bytes<0>*)<sym> = t843;

    // 0x1404c67e0: cmp r14, rcx
    *(bytes<0>*)<sym> = t845;

    // 0x1404c67e6: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = t846;
    *(uint32_t*)0x7fff001fed04 = t847;

    // 0x1404c681d: mov qword ptr [rdx + r15], rcx
    *(uint64_t*)0x7fff001fece0 = v7481;

    // 0x1404c682b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t848;
    *(uint8_t*)0x7fff001fed3e = t849;
    *(uint8_t*)0x7fff001fed3d = t850;
    *(uint8_t*)0x7fff001fed3c = t851;
    *(uint8_t*)0x7fff001fed3b = t852;
    *(uint8_t*)0x7fff001fed3a = t853;
    *(uint8_t*)0x7fff001fed39 = t854;
    *(uint64_t*)0x7fff001fed38 = v7513;

    // 0x1404c6888: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7621;

    // 0x1404c688f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t855;
    *(uint8_t*)0x7fff001fed56 = t856;
    *(uint8_t*)0x7fff001fed55 = t857;
    *(uint8_t*)0x7fff001fed54 = t858;
    *(uint8_t*)0x7fff001fed53 = t859;
    *(uint8_t*)0x7fff001fed52 = t860;
    *(uint8_t*)0x7fff001fed51 = t861;
    *(uint64_t*)0x7fff001fed50 = v7645;

    // 0x1404c68d6: and r9d, 0x2e6953
    *(bytes<0>*)<sym> = t862;

    // 0x1404c68dd: cmp r8, rdi
    *(bytes<0>*)<sym> = t863;

    // 0x1404c68e0: adc esi, 0
    *(bytes<0>*)<sym> = t864;

    // 0x1404c68e6: cmp r8, rcx
    *(bytes<0>*)<sym> = t865;

    // 0x1404c68e9: sbb esi, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x1404c68ec: add esi, 0x1734a9
    *(bytes<0>*)<sym> = t867;

    // 0x1404c6947: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7904;

    // 0x1404c696d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7974;

    // 0x1404c6978: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t868;
    *(uint8_t*)0x7fff001fed76 = t869;
    *(uint8_t*)0x7fff001fed75 = t870;
    *(uint8_t*)0x7fff001fed74 = t871;
    *(uint8_t*)0x7fff001fed73 = t872;
    *(uint8_t*)0x7fff001fed72 = t873;
    *(uint8_t*)0x7fff001fed71 = t874;
    *(uint64_t*)0x7fff001fed70 = v7996;

    // 0x1404c6a01: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404c6a3c: cmp r12, r9
    *(bytes<0>*)<sym> = v8070;

    // 0x1404c6a43: cmp rsi, r9
    *(bytes<0>*)<sym> = v8101;

    // 0x1404c6a62: cmp r10, rdi
    *(bytes<0>*)<sym> = v8154;

    // 0x1404c6a7c: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001fece7 = t875;
    *(uint8_t*)0x7fff001fece6 = t876;
    *(uint8_t*)0x7fff001fece5 = t877;
    *(uint8_t*)0x7fff001fece4 = t878;
    *(uint8_t*)0x7fff001fece3 = t879;
    *(uint8_t*)0x7fff001fece2 = t880;
    *(uint8_t*)0x7fff001fece1 = t881;
    *(uint64_t*)0x7fff001fece0 = v8354;

    // 0x1404c6ae9: and r9d, 0x78f747
    *(bytes<0>*)<sym> = t882;

    // 0x1404c6af0: cmp rdi, rsi
    *(bytes<0>*)<sym> = t883;

    // 0x1404c6af3: adc r8d, 0
    *(bytes<0>*)<sym> = t884;

    // 0x1404c6afa: cmp rdi, rcx
    *(bytes<0>*)<sym> = t885;

    // 0x1404c6afd: sbb r8d, r9d
    *(bytes<0>*)<sym> = t886;

    // 0x1404c6b00: add r8d, 0x3c7ba3
    *(bytes<0>*)<sym> = t887;

    // 0x1404c6baf: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t888;
    *(uint8_t*)0x7fff001fed46 = t889;
    *(uint8_t*)0x7fff001fed45 = t890;
    *(uint8_t*)0x7fff001fed44 = t891;
    *(uint8_t*)0x7fff001fed43 = t892;
    *(uint8_t*)0x7fff001fed42 = t893;
    *(uint8_t*)0x7fff001fed41 = t894;
    *(uint64_t*)0x7fff001fed40 = v8800;

    // 0x1404c6bd4: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0xf;
    *(uint64_t*)0x7fff001fedd8 = v8838;

    // 0x1404c6c18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v8920;

    // 0x1404c6c41: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8960;

    // 0x1404c6c9f: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v9070;

    // 0x1404c6ca9: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t895;
    *(uint8_t*)0x7fff001fed4e = t896;
    *(uint8_t*)0x7fff001fed4d = t897;
    *(uint8_t*)0x7fff001fed4c = t898;
    *(uint8_t*)0x7fff001fed4b = t899;
    *(uint8_t*)0x7fff001fed4a = t900;
    *(uint8_t*)0x7fff001fed49 = t901;
    *(uint64_t*)0x7fff001fed48 = v9089;

    // 0x1404c6cc6: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9120;

    // 0x1404c6cdf: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9149;

    // 0x1404c6ced: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t902;
    *(uint8_t*)0x7fff001fede6 = t903;
    *(uint8_t*)0x7fff001fede5 = t904;
    *(uint8_t*)0x7fff001fede4 = t905;
    *(uint8_t*)0x7fff001fede3 = t906;
    *(uint8_t*)0x7fff001fede2 = t907;
    *(uint8_t*)0x7fff001fede1 = t908;
    *(uint64_t*)0x7fff001fede0 = v9171;

    // 0x1404c6d17: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404c6d25: cmp rdi, rax
    *(bytes<0>*)<sym> = v9218;

    // 0x1404c6d49: movzx eax, byte ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t909;

    // 0x1404c6d52: or ebx, 0x7f
    *(bytes<0>*)<sym> = t910;

    // 0x1404c6d59: dec ecx
    *(bytes<0>*)<sym> = t911;

    // 0x1404c6d60: and ecx, esi
    *(bytes<0>*)<sym> = t912;

    // 0x1404c6d65: cmp ecx, esi
    *(bytes<0>*)<sym> = t913;

    // 0x1404c6d6e: cmp dword ptr [rbp - 0x130], ecx
    *(bytes<0>*)<sym> = t914;

    // 0x1404c6d78: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t915;

    // 0x1404c6d7c: add r10d, 0x7f
    *(bytes<0>*)<sym> = t916;

    // 0x1404c6d83: sub esi, ebx
    *(bytes<0>*)<sym> = t917;

    // 0x1404c6d85: sub esi, r9d
    *(bytes<0>*)<sym> = t918;

    // 0x1404c6d96: lea r14d, [r8 + rax]
    *(bytes<0>*)<sym> = t915;

    // 0x1404c6d9c: cmp r10d, 0x7f
    *(bytes<0>*)<sym> = t919;

    // 0x1404c6da6: test r14d, r14d
    *(bytes<0>*)<sym> = v9451;

    // 0x1404c6dac: and eax, r8d
    *(bytes<0>*)<sym> = t920;

    // 0x1404c6daf: or eax, edi
    *(bytes<0>*)<sym> = t921;

    // 0x1404c6db3: add ebx, r9d
    *(bytes<0>*)<sym> = t922;

    // 0x1404c6dba: and edi, r9d
    *(bytes<0>*)<sym> = t923;

    // 0x1404c6dbf: cmp esi, r10d
    *(bytes<0>*)<sym> = t924;

    // 0x1404c6ddd: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v9550;

    // 0x1404c6de1: or ebx, edi
    *(bytes<0>*)<sym> = t925;

    // 0x1404c6de3: sub eax, ebx
    *(bytes<0>*)<sym> = t926;

    // 0x1404c6e18: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t927;
    *(uint8_t*)0x7fff001feda6 = t928;
    *(uint8_t*)0x7fff001feda5 = t929;
    *(uint8_t*)0x7fff001feda4 = t930;
    *(uint8_t*)0x7fff001feda3 = t931;
    *(uint8_t*)0x7fff001feda2 = t932;
    *(uint8_t*)0x7fff001feda1 = t933;
    *(uint64_t*)0x7fff001feda0 = v9648;

    // 0x1404c6e36: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0x80;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xe0;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v9685;

    // 0x1404c6e79: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t934;
    *(uint8_t*)0x7fff001fed86 = t935;
    *(uint8_t*)0x7fff001fed85 = t936;
    *(uint8_t*)0x7fff001fed84 = t937;
    *(uint8_t*)0x7fff001fed83 = t938;
    *(uint8_t*)0x7fff001fed82 = t939;
    *(uint8_t*)0x7fff001fed81 = t940;
    *(uint64_t*)0x7fff001fed80 = v9776;

    // 0x1404c6e9a: movzx eax, al
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x1404c6e9d: and r15d, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1404c6eac: and eax, r15d
    *(bytes<0>*)<sym> = t944;

    // 0x1404c6f26: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t945;
    *(uint8_t*)0x7fff001fedc6 = t946;
    *(uint8_t*)0x7fff001fedc5 = t947;
    *(uint8_t*)0x7fff001fedc4 = t948;
    *(uint8_t*)0x7fff001fedc3 = t949;
    *(uint8_t*)0x7fff001fedc2 = t950;
    *(uint8_t*)0x7fff001fedc1 = t951;
    *(uint64_t*)0x7fff001fedc0 = v9960;

    // 0x1404c6f62: and r9d, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = t952;

    // 0x1404c6f70: mov edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t843;

    // 0x1404c6f86: mov edx, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t699;

    // 0x1404c6f8f: mov ebx, dword ptr [rbp - 0x134]
    *(bytes<0>*)<sym> = t719;

    // 0x1404c6f95: and ebx, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t953;

    // 0x1404c6fa7: and r8d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t954;

    // 0x1404c6fbf: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10128;

    // 0x1404c6fc9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10147;

    // 0x1404c6ff1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10202;

    // 0x1404c6ff9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t955;
    *(uint8_t*)0x7fff001fee16 = t956;
    *(uint8_t*)0x7fff001fee15 = t957;
    *(uint8_t*)0x7fff001fee14 = t958;
    *(uint8_t*)0x7fff001fee13 = t959;
    *(uint8_t*)0x7fff001fee12 = t960;
    *(uint8_t*)0x7fff001fee11 = t961;
    *(uint64_t*)0x7fff001fee10 = v10217;

    // 0x1404c7014: mov eax, r15d
    *(bytes<0>*)<sym> = t962;

    // 0x1404c7017: and eax, edx
    *(bytes<0>*)<sym> = t963;

    // 0x1404c7019: add eax, eax
    *(bytes<0>*)<sym> = t964;

    // 0x1404c701b: lea edi, [r15 + rdx]
    *(bytes<0>*)<sym> = t965;

    // 0x1404c7024: and edi, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x1404c7026: neg eax
    *(bytes<0>*)<sym> = t967;

    // 0x1404c7028: lea r13d, [r15 + rax]
    *(bytes<0>*)<sym> = t968;

    // 0x1404c702c: add r13d, 0x7c3651
    *(bytes<0>*)<sym> = t969;

    // 0x1404c7033: and r13d, ecx
    *(bytes<0>*)<sym> = t970;

    // 0x1404c704a: and ecx, 0xfff865f8
    *(bytes<0>*)<sym> = t971;

    // 0x1404c7052: cmp edi, edx
    *(bytes<0>*)<sym> = t972;

    // 0x1404c7059: cmp r13d, edi
    *(bytes<0>*)<sym> = t973;

    // 0x1404c7060: add eax, ebx
    *(bytes<0>*)<sym> = t974;

    // 0x1404c7067: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t975;

    // 0x1404c706e: and edi, r12d
    *(bytes<0>*)<sym> = t976;

    // 0x1404c7071: sub r8d, ecx
    *(bytes<0>*)<sym> = t977;

    // 0x1404c7074: sub r8d, esi
    *(bytes<0>*)<sym> = t978;

    // 0x1404c7077: and r12d, r8d
    *(bytes<0>*)<sym> = t979;

    // 0x1404c708c: and r15d, 0x414e
    *(bytes<0>*)<sym> = t980;

    // 0x1404c7096: cmp edi, edx
    *(bytes<0>*)<sym> = t981;

    // 0x1404c709e: test eax, 0xffffff
    *(bytes<0>*)<sym> = t982;

    // 0x1404c70a6: and edx, ebx
    *(bytes<0>*)<sym> = t983;

    // 0x1404c70a8: or edx, r10d
    *(bytes<0>*)<sym> = t984;

    // 0x1404c70ab: or ecx, esi
    *(bytes<0>*)<sym> = t985;

    // 0x1404c70ad: neg ecx
    *(bytes<0>*)<sym> = t986;

    // 0x1404c70b1: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t987;

    // 0x1404c70ba: and eax, esi
    *(bytes<0>*)<sym> = t988;

    // 0x1404c70be: cmp r12d, edi
    *(bytes<0>*)<sym> = t989;

    // 0x1404c70cf: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t990;
    *(uint8_t*)0x7fff001fee46 = t991;
    *(uint8_t*)0x7fff001fee45 = t992;
    *(uint8_t*)0x7fff001fee44 = t993;
    *(uint8_t*)0x7fff001fee43 = t994;
    *(uint8_t*)0x7fff001fee42 = t995;
    *(uint8_t*)0x7fff001fee41 = t996;
    *(uint64_t*)0x7fff001fee40 = v10567;

    // 0x1404c70da: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t997;
    *(uint8_t*)0x7fff001fee4e = t998;
    *(uint8_t*)0x7fff001fee4d = t999;
    *(uint8_t*)0x7fff001fee4c = t1000;
    *(uint8_t*)0x7fff001fee4b = t1001;
    *(uint8_t*)0x7fff001fee4a = t1002;
    *(uint8_t*)0x7fff001fee49 = t1003;
    *(uint64_t*)0x7fff001fee48 = v10580;

    // 0x1404c70e6: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1004;
    *(uint8_t*)0x7fff001fee76 = t1005;
    *(uint8_t*)0x7fff001fee75 = t1006;
    *(uint8_t*)0x7fff001fee74 = t1007;
    *(uint8_t*)0x7fff001fee73 = t1008;
    *(uint8_t*)0x7fff001fee72 = t1009;
    *(uint8_t*)0x7fff001fee71 = t1010;
    *(uint64_t*)0x7fff001fee70 = v10593;

    // 0x1404c70f2: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t1011;
    *(uint8_t*)0x7fff001fee96 = t1012;
    *(uint8_t*)0x7fff001fee95 = t1013;
    *(uint8_t*)0x7fff001fee94 = t1014;
    *(uint8_t*)0x7fff001fee93 = t1015;
    *(uint8_t*)0x7fff001fee92 = t1016;
    *(uint8_t*)0x7fff001fee91 = t1017;
    *(uint64_t*)0x7fff001fee90 = v10606;

    // 0x1404c70fb: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1018;
    *(uint8_t*)0x7fff001feece = t1019;
    *(uint8_t*)0x7fff001feecd = t1020;
    *(uint8_t*)0x7fff001feecc = t1021;
    *(uint8_t*)0x7fff001feecb = t1022;
    *(uint8_t*)0x7fff001feeca = t1023;
    *(uint8_t*)0x7fff001feec9 = t1024;
    *(uint64_t*)0x7fff001feec8 = v10619;

    // 0x1404c710a: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10632;

    // 0x1404c7119: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1025;
    *(uint8_t*)0x7fff001fef2e = t1026;
    *(uint8_t*)0x7fff001fef2d = t1027;
    *(uint8_t*)0x7fff001fef2c = t1028;
    *(uint8_t*)0x7fff001fef2b = t1029;
    *(uint8_t*)0x7fff001fef2a = t1030;
    *(uint8_t*)0x7fff001fef29 = t1031;
    *(uint64_t*)0x7fff001fef28 = v10645;

    // 0x1404c7131: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10662;

    // 0x1404c7140: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1032;
    *(uint8_t*)0x7fff001fef96 = t1033;
    *(uint8_t*)0x7fff001fef95 = t1034;
    *(uint8_t*)0x7fff001fef94 = t1035;
    *(uint8_t*)0x7fff001fef93 = t1036;
    *(uint8_t*)0x7fff001fef92 = t1037;
    *(uint8_t*)0x7fff001fef91 = t1038;
    *(uint64_t*)0x7fff001fef90 = v10675;

    // 0x1404c714c: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1039;
    *(uint8_t*)0x7fff001fef9e = t1040;
    *(uint8_t*)0x7fff001fef9d = t1041;
    *(uint8_t*)0x7fff001fef9c = t1042;
    *(uint8_t*)0x7fff001fef9b = t1043;
    *(uint8_t*)0x7fff001fef9a = t1044;
    *(uint8_t*)0x7fff001fef99 = t1045;
    *(uint64_t*)0x7fff001fef98 = v10688;

    // 0x1404c715b: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v10701;

    // 0x1404c716a: mov qword ptr [r12 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10714;

    // 0x1404c7175: or ecx, eax
    *(bytes<0>*)<sym> = t1046;

    // 0x1404c7177: or ecx, r15d
    *(bytes<0>*)<sym> = t1047;

    // 0x1404c717a: add edx, r8d
    *(bytes<0>*)<sym> = t1048;

    // 0x1404c717d: sub edx, ecx
    *(bytes<0>*)<sym> = t1049;

    // 0x1404c7193: add edx, 0xffffa0a7
    *(bytes<0>*)<sym> = t1050;

    // 0x1404c71d1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1051;
    *(uint8_t*)0x7fff001fefb6 = t1052;
    *(uint8_t*)0x7fff001fefb5 = t1053;
    *(uint8_t*)0x7fff001fefb4 = t1054;
    *(uint8_t*)0x7fff001fefb3 = t1055;
    *(uint8_t*)0x7fff001fefb2 = t1056;
    *(uint8_t*)0x7fff001fefb1 = t1057;
    *(uint64_t*)0x7fff001fefb0 = v10882;

    // 0x1404c7276: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11039;

    // 0x1404c72e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1058;
    *(uint8_t*)0x7fff001fefe6 = t1059;
    *(uint8_t*)0x7fff001fefe5 = t1060;
    *(uint8_t*)0x7fff001fefe4 = t1061;
    *(uint8_t*)0x7fff001fefe3 = t1062;
    *(uint8_t*)0x7fff001fefe2 = t1063;
    *(uint8_t*)0x7fff001fefe1 = t1064;
    *(uint64_t*)0x7fff001fefe0 = v11176;

    // 0x140396fab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140396fb0;

    // 0x140396fb8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140396fbc;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t1065;
    *(uint8_t*)0x7fff001feff6 = t1066;
    *(uint8_t*)0x7fff001feff5 = t1067;
    *(uint8_t*)0x7fff001feff4 = t1068;
    *(uint8_t*)0x7fff001feff3 = t1069;
    *(uint8_t*)0x7fff001feff2 = t1070;
    *(uint8_t*)0x7fff001feff1 = t1071;
    *(uint64_t*)0x7fff001feff0 = v11409;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t1072;
    *(uint8_t*)0x7fff001fefee = t1073;
    *(uint8_t*)0x7fff001fefed = t1074;
    *(uint8_t*)0x7fff001fefec = t1075;
    *(uint8_t*)0x7fff001fefeb = t1076;
    *(uint8_t*)0x7fff001fefea = t1077;
    *(uint8_t*)0x7fff001fefe9 = t1078;
    *(uint64_t*)0x7fff001fefe8 = v11417;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1079;
    *(uint8_t*)0x7fff001fefe6 = t1080;
    *(uint8_t*)0x7fff001fefe5 = t1081;
    *(uint8_t*)0x7fff001fefe4 = t1082;
    *(uint8_t*)0x7fff001fefe3 = t1083;
    *(uint8_t*)0x7fff001fefe2 = t1084;
    *(uint8_t*)0x7fff001fefe1 = t1085;
    *(uint64_t*)0x7fff001fefe0 = v11449;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t1086;
    *(uint8_t*)0x7fff001fefde = t1087;
    *(uint8_t*)0x7fff001fefdd = t1088;
    *(uint8_t*)0x7fff001fefdc = t1089;
    *(uint8_t*)0x7fff001fefdb = t1090;
    *(uint8_t*)0x7fff001fefda = t1091;
    *(uint8_t*)0x7fff001fefd9 = t1092;
    *(uint64_t*)0x7fff001fefd8 = v11447;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff087 = t1093;
    *(uint8_t*)0x7fff001ff086 = t1094;
    *(uint8_t*)0x7fff001ff085 = t1095;
    *(uint8_t*)0x7fff001ff084 = t1096;
    *(uint8_t*)0x7fff001ff083 = t1097;
    *(uint8_t*)0x7fff001ff082 = t1098;
    *(uint8_t*)0x7fff001ff081 = t1099;
    *(uint64_t*)0x7fff001ff080 = v11403;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x3fed04303c841048: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1100;
    *(uint8_t*)0x3fed04303c841048 = t1100;

    // 0x3fed04303c84104a: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1101;
    *(uint8_t*)0x3fed04303c841048 = t1101;

    // 0x3fed04303c84104c: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1102;
    *(uint8_t*)0x3fed04303c841048 = t1102;

    // 0x3fed04303c84104e: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1103;
    *(uint8_t*)0x3fed04303c841048 = t1103;

    // 0x3fed04303c841050: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1104;
    *(uint8_t*)0x3fed04303c841048 = t1104;

    // 0x3fed04303c841052: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1105;
    *(uint8_t*)0x3fed04303c841048 = t1105;

    // 0x3fed04303c841054: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1106;
    *(uint8_t*)0x3fed04303c841048 = t1106;

    // 0x3fed04303c841056: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1107;
    *(uint8_t*)0x3fed04303c841048 = t1107;

    // 0x3fed04303c841058: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1108;
    *(uint8_t*)0x3fed04303c841048 = t1108;

    // 0x3fed04303c84105a: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1109;
    *(uint8_t*)0x3fed04303c841048 = t1109;

    // 0x3fed04303c84105c: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1110;
    *(uint8_t*)0x3fed04303c841048 = t1110;

    // 0x3fed04303c84105e: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1111;
    *(uint8_t*)0x3fed04303c841048 = t1111;

    // 0x3fed04303c841060: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1112;
    *(uint8_t*)0x3fed04303c841048 = t1112;

    // 0x3fed04303c841062: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1113;
    *(uint8_t*)0x3fed04303c841048 = t1113;

    // 0x3fed04303c841064: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1114;
    *(uint8_t*)0x3fed04303c841048 = t1114;

    // 0x3fed04303c841066: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1115;
    *(uint8_t*)0x3fed04303c841048 = t1115;

    // 0x3fed04303c841068: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1116;
    *(uint8_t*)0x3fed04303c841048 = t1116;

    // 0x3fed04303c84106a: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1117;
    *(uint8_t*)0x3fed04303c841048 = t1117;

    // 0x3fed04303c84106c: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1118;
    *(uint8_t*)0x3fed04303c841048 = t1118;

    // 0x3fed04303c84106e: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1119;
    *(uint8_t*)0x3fed04303c841048 = t1119;

    // 0x3fed04303c841070: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1120;
    *(uint8_t*)0x3fed04303c841048 = t1120;

    // 0x3fed04303c841072: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1121;
    *(uint8_t*)0x3fed04303c841048 = t1121;

    // 0x3fed04303c841074: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1122;
    *(uint8_t*)0x3fed04303c841048 = t1122;

    // 0x3fed04303c841076: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1123;
    *(uint8_t*)0x3fed04303c841048 = t1123;

    // 0x3fed04303c841078: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1124;
    *(uint8_t*)0x3fed04303c841048 = t1124;

    // 0x3fed04303c84107a: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1125;
    *(uint8_t*)0x3fed04303c841048 = t1125;

    // 0x3fed04303c84107c: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1126;
    *(uint8_t*)0x3fed04303c841048 = t1126;

    // 0x3fed04303c84107e: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1127;
    *(uint8_t*)0x3fed04303c841048 = t1127;

    // 0x3fed04303c841080: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1128;
    *(uint8_t*)0x3fed04303c841048 = t1128;

    // 0x3fed04303c841082: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1129;
    *(uint8_t*)0x3fed04303c841048 = t1129;

    // 0x3fed04303c841084: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1130;
    *(uint8_t*)0x3fed04303c841048 = t1130;

    // 0x3fed04303c841086: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1131;
    *(uint8_t*)0x3fed04303c841048 = t1131;

    // 0x3fed04303c841088: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1132;
    *(uint8_t*)0x3fed04303c841048 = t1132;

    // 0x3fed04303c84108a: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1133;
    *(uint8_t*)0x3fed04303c841048 = t1133;

    // 0x3fed04303c84108c: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1134;
    *(uint8_t*)0x3fed04303c841048 = t1134;

    // 0x3fed04303c84108e: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1135;
    *(uint8_t*)0x3fed04303c841048 = t1135;

    // 0x3fed04303c841090: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1136;
    *(uint8_t*)0x3fed04303c841048 = t1136;

    // 0x3fed04303c841092: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1137;
    *(uint8_t*)0x3fed04303c841048 = t1137;

    // 0x3fed04303c841094: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1138;
    *(uint8_t*)0x3fed04303c841048 = t1138;

    // 0x3fed04303c841096: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1139;
    *(uint8_t*)0x3fed04303c841048 = t1139;

    // 0x3fed04303c841098: add byte ptr [rax], al
    *(uint8_t*)0x3fed04303c841048 = t1140;
    *(uint8_t*)0x3fed04303c841048 = t1140;
```
