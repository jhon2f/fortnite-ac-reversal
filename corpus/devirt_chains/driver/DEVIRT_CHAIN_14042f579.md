# Devirtualized pseudocode — chain driver_14042f579

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042f579` |
| seed | `0xbd4ffd895c58ef6b` |
| insns_emulated | `1640` |
| expected_insns | `1453` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1480 |
| raw mem_writes | 1660 |
| stmts after lifting | 3140 |
| constant-only writes before fold | 1393 |
| constant-only writes after fold  | 1393 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 1020 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = (v2912 + v2904)
    t2 = (v2904 + v2059)
    t3 = (v4275 ^ v4271)
    t4 = (v4277 * v4271)
    t5 = (v4288 >> 0x3c)
    t6 = (v4297 >> 0x20)
    t7 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
    t8 = (v4306 ^ v4284)
    t9 = (v4332 * v4271)
   t10 = (v4345 ^ v4343)
   t11 = (v4347 * v4343)
   t12 = (v4358 >> 0x3c)
   t13 = (v4367 >> 0x20)
   t14 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t15 = (v4376 ^ v4354)
   t16 = (v4383 * v4343)
   t17 = (v4339 ^ v4390)
   t18 = (v4401 ^ v4394)
   t19 = (v4412 ^ v4410)
   t20 = (v4414 * v4410)
   t21 = (v4425 >> 0x3c)
   t22 = (v4434 >> 0x20)
   t23 = (v4436 >> (zext<64>(extract<7:0>(v4427)) & 0x3f))
   t24 = (v4443 ^ v4421)
   t25 = (v4450 * v4410)
   t26 = (v4457 ^ v4390)
   t27 = (v4468 ^ v4461)
   t28 = (v4470 | v4403)
   t29 = concat(0x0, ((v4529 == 1) ? 0x1 : 0x0))
   t30 = (v4546 ^ v4544)
   t31 = (v4548 * v4544)
   t32 = (v4559 >> 0x3c)
   t33 = (v4568 >> 0x20)
   t34 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
   t35 = (v4577 ^ v4555)
   t36 = (v4596 * v4544)
   t37 = (v4603 ^ v4390)
   t38 = (v4614 ^ v4607)
   t39 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t40 = (v4647 ^ v4645)
   t41 = (v4649 * v4645)
   t42 = (v4660 >> 0x3c)
   t43 = (v4669 >> 0x20)
   t44 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t45 = zext<?>(v4694)
   t46 = (v4678 ^ v4656)
   t47 = (v4713 * v4645)
   t48 = (v4726 ^ v4724)
   t49 = (v4728 * v4724)
   t50 = (v4739 >> 0x3c)
   t51 = (v4748 >> 0x20)
   t52 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t53 = (v4720 ^ v4390)
   t54 = (v4757 ^ v4735)
   t55 = (v4782 * v4724)
   t56 = (v4795 ^ v4793)
   t57 = (v4797 * v4793)
   t58 = (v4808 >> 0x3c)
   t59 = (v4817 >> 0x20)
   t60 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t61 = (v4826 ^ v4804)
   t62 = (v4833 * v4793)
   t63 = (v4840 ^ v4789)
   t64 = (v4851 ^ v4844)
   t65 = (v4862 ^ v4860)
   t66 = (v4864 * v4860)
   t67 = (v4875 >> 0x3c)
   t68 = (v4884 >> 0x20)
   t69 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t70 = (v4893 ^ v4871)
   t71 = (v4900 * v4860)
   t72 = (v4907 ^ v4789)
   t73 = (v4918 ^ v4911)
   t74 = (v4935 + v4764)
   t75 = (v4937 + v4931)
   t76 = (v4945 * v4695)
   t77 = (v4931 - v4953)
   t78 = (v4998 + v4990)
   t79 = (v4920 | v4853)
   t80 = concat(extract<63:8>(v4853), ((v5019 == 1) ? 0x1 : 0x0))
   t81 = (v5025 ^ v5023)
   t82 = (v5027 * v5023)
   t83 = (v5038 >> 0x3c)
   t84 = (v5047 >> 0x20)
   t85 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
   t86 = (v5056 ^ v5034)
   t87 = (v5063 * v5023)
   t88 = (v5070 ^ v4789)
   t89 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
   t90 = (v5111 ^ v5109)
   t91 = (v5113 * v5109)
   t92 = (v5124 >> 0x3c)
   t93 = (v5133 >> 0x20)
   t94 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t95 = (v5142 ^ v5120)
   t96 = (v5169 * v5109)
   t97 = (v5176 ^ v4789)
   t98 = (v4990 + v5180)
   t99 = (v5210 + v5202)
  t100 = (v5247 + v5239)
  t101 = (v5259 ^ v5257)
  t102 = (v5261 * v5257)
  t103 = (v5272 >> 0x3c)
  t104 = (v5281 >> 0x20)
  t105 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t106 = (v5290 ^ v5268)
  t107 = (v5306 ^ v5304)
  t108 = (v5308 * v5304)
  t109 = (v5319 >> 0x3c)
  t110 = (v5328 >> 0x20)
  t111 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t112 = (v5297 * v5257)
  t113 = (v5337 ^ v5315)
  t114 = (v5348 * v5304)
  t115 = (v5355 ^ v5344)
  t116 = concat(0x0, ((v5409 == 1) ? 0x1 : 0x0))
  t117 = (v5415 ^ v5413)
  t118 = (v5417 * v5413)
  t119 = (v5428 >> 0x3c)
  t120 = (v5437 >> 0x20)
  t121 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
  t122 = (v5446 ^ v5424)
  t123 = (v5460 * v5413)
  t124 = (v5467 ^ v5344)
  t125 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
  t126 = (v5499 ^ v5497)
  t127 = (v5503 * v5497)
  t128 = (v5514 >> 0x3c)
  t129 = (v5523 >> 0x20)
  t130 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t131 = (v5532 ^ v5510)
  t132 = (v5556 * v5497)
  t133 = (v5563 ^ v5344)
  t134 = concat(0x0, ((v5589 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5593)
  t136 = (v5501 ^ v5608)
  t137 = (v5610 * v5608)
  t138 = (v5621 >> 0x3c)
  t139 = (v5630 >> 0x20)
  t140 = (v5632 >> (zext<64>(extract<7:0>(v5623)) & 0x3f))
  t141 = (v5639 ^ v5617)
  t142 = (v5646 * v5608)
  t143 = (v5653 ^ v5344)
  t144 = (v4990 + v5657)
  t145 = (v5696 + v5688)
  t146 = (v5710 + v4953)
  t147 = (v5734 + v5746)
  t148 = (v5793 | v4524)
  t149 = concat(0x0, ((v5800 == 0) ? 0x1 : 0x0))
  t150 = (v5824 * v5826)
  t151 = (v5826 * v5806)
  t152 = (v5836 - v5832)
  t153 = (v5180 - v5850)
  t154 = (v5860 + v5852)
  t155 = (v5806 - v5832)
  t156 = (v5657 - v4764)
  t157 = (v5898 + v5890)
  t158 = zext<?>(v5908)
  t159 = (v5818 - v5828)
  t160 = (v5931 + v5923)
  t161 = (v5953 + v5945)
  t162 = (v5969 + v5822)
  t163 = (v6023 * v5916)
  t164 = (v6029 - v6025)
  t165 = (v6025 + v2884)
  t166 = (v6049 + v6047)
  t167 = (v6124 - v6145)
  t168 = (v6147 + v6117)
  t169 = (v6163 + v6155)
  t170 = (v6198 - v6205)
  t171 = (v6215 + v6207)
  t172 = (v6252 * v5916)
  t173 = (v6250 + v6260)
  t174 = (v6266 - v6260)
  t175 = (v6313 - v6315)
  t176 = (v5850 + v6348)
  t177 = (v6366 + v6358)
  t178 = (v6395 + v6348)
  t179 = (v6405 + v6397)
  t180 = (v6434 + v5828)
  t181 = (v6470 + v6468)
  t182 = (v6472 + v5756)
  t183 = (v6540 ^ v6538)
  t184 = (v6542 + v6525)
  t185 = concat(0x0, (((~(v6568) & ~(v6572)) == 1) ? 0x1 : 0x0))
  t186 = (v6591 - v6549)
  t187 = (v6603 + v6595)
  t188 = (v6613 ^ v6538)
  t189 = (v6633 - v6615)
  t190 = (v6643 + v6635)
  t191 = (v6635 + v2059)
  t192 = (v6605 * v6576)
  t193 = concat(0x0, (((~(v6698) & ~(v6702)) == 1) ? 0x1 : 0x0))
  t194 = (v6706 ^ v6538)
  t195 = (v6708 + v6730)
  t196 = (v6748 + v6740)
  t197 = (v6758 ^ v6538)
  t198 = (v6767 + v6760)
  t199 = (v6750 * v6704)
  t200 = (v6549 + v6683)
  t201 = (v6887 ^ v6538)
  t202 = (v6889 + v6730)
  t203 = (v6904 + v6896)
  t204 = (v6914 ^ v6538)
  t205 = (v6923 + v6916)
  t206 = (v6944 ^ v6538)
  t207 = (v6946 + v6730)
  t208 = (v6961 + v6953)
  t209 = (v6971 - v6549)
  t210 = (v6981 ^ v6538)
  t211 = (v6973 + v6983)
  t212 = (v6990 - v6683)
  t213 = (v7006 + v6998)
  t214 = (v6906 * v6704)
  t215 = (v6963 * v6704)
  t216 = (v7008 * v6704)
  t217 = zext<?>(v7484)
  t218 = zext<?>(v7487)
  t219 = zext<?>(v7506)
  t220 = zext<?>(v7515)
  t221 = zext<?>(v7524)
  t222 = zext<?>(v7529)
  t223 = (v7538 ^ v6538)
  t224 = (v7559 - v7540)
  t225 = concat(extract<63:8>(v7582), 0x1)
  t226 = (v7796 - v7540)
  t227 = (v7848 * v7864)
  t228 = (v7870 ^ v7872)
  t229 = (v7874 - v7856)
  t230 = (v7881 - v7866)
  t231 = (v7897 + v7889)
  t232 = (v7856 + v6523)
  t233 = (v7907 + v7866)
  t234 = (v7899 * v7923)
  t235 = (v7915 + v7925)
  t236 = (v7948 ^ v7872)
  t237 = (v7957 ^ v7872)
  t238 = (v7959 - v7950)
  t239 = (v7974 + v7966)
  t240 = (v7950 + v6525)
  t241 = (v7992 + v7984)
  t242 = (v7976 * v7923)
  t243 = (v8012 ^ v8008)
  t244 = (v8014 * v8008)
  t245 = (v8025 >> 0x3c)
  t246 = (v8034 >> 0x20)
  t247 = (v8036 >> (zext<64>(extract<7:0>(v8027)) & 0x3f))
  t248 = (v8002 + v8004)
  t249 = (v8043 ^ v8021)
  t250 = (v8069 * v8008)
  t251 = (v8082 ^ v8080)
  t252 = (v8084 * v8080)
  t253 = (v8095 >> 0x3c)
  t254 = (v8104 >> 0x20)
  t255 = (v8106 >> (zext<64>(extract<7:0>(v8097)) & 0x3f))
  t256 = (v8113 ^ v8091)
  t257 = (v8120 * v8080)
  t258 = (v8076 ^ v8127)
  t259 = (v8138 ^ v8131)
  t260 = (v8149 ^ v8147)
  t261 = (v8151 * v8147)
  t262 = (v8162 >> 0x3c)
  t263 = (v8171 >> 0x20)
  t264 = (v8173 >> (zext<64>(extract<7:0>(v8164)) & 0x3f))
  t265 = (v8180 ^ v8158)
  t266 = (v8187 * v8147)
  t267 = (v8194 ^ v8127)
  t268 = (v8205 ^ v8198)
  t269 = (v8207 | v8140)
  t270 = concat(0x0, ((v8266 == 1) ? 0x1 : 0x0))
  t271 = (v8283 ^ v8281)
  t272 = (v8285 * v8281)
  t273 = (v8296 >> 0x3c)
  t274 = (v8305 >> 0x20)
  t275 = (v8307 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
  t276 = (v8323 + v8321)
  t277 = (v8314 ^ v8292)
  t278 = (v8333 * v8281)
  t279 = (v8340 ^ v8127)
  t280 = (v8351 ^ v8344)
  t281 = concat(0x0, ((v8365 == 1) ? 0x1 : 0x0))
  t282 = (v8384 ^ v8382)
  t283 = (v8386 * v8382)
  t284 = (v8397 >> 0x3c)
  t285 = (v8406 >> 0x20)
  t286 = (v8408 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
  t287 = zext<?>(v8431)
  t288 = (v8415 ^ v8393)
  t289 = (v8450 * v8382)
  t290 = (v8463 ^ v8461)
  t291 = (v8465 * v8461)
  t292 = (v8476 >> 0x3c)
  t293 = (v8485 >> 0x20)
  t294 = (v8487 >> (zext<64>(extract<7:0>(v8478)) & 0x3f))
  t295 = (v8457 ^ v8127)
  t296 = (v8494 ^ v8472)
  t297 = (v8519 * v8461)
  t298 = (v8532 ^ v8530)
  t299 = (v8534 * v8530)
  t300 = (v8545 >> 0x3c)
  t301 = (v8554 >> 0x20)
  t302 = (v8556 >> (zext<64>(extract<7:0>(v8547)) & 0x3f))
  t303 = (v8563 ^ v8541)
  t304 = (v8570 * v8530)
  t305 = (v8577 ^ v8526)
  t306 = (v8588 ^ v8581)
  t307 = (v8599 ^ v8597)
  t308 = (v8601 * v8597)
  t309 = (v8612 >> 0x3c)
  t310 = (v8621 >> 0x20)
  t311 = (v8623 >> (zext<64>(extract<7:0>(v8614)) & 0x3f))
  t312 = (v8630 ^ v8608)
  t313 = (v8637 * v8597)
  t314 = (v8644 ^ v8526)
  t315 = (v8655 ^ v8648)
  t316 = (v8672 + v8501)
  t317 = (v8682 * v8432)
  t318 = zext<?>(v8705)
  t319 = zext<?>(v8710)
  t320 = -(v8690)
  t321 = (v8737 + v8729)
  t322 = (v8739 * v8711)
  t323 = (v8657 | v8590)
  t324 = concat(extract<63:8>(v8590), ((v8758 == 1) ? 0x1 : 0x0))
  t325 = (v8764 ^ v8762)
  t326 = (v8766 * v8762)
  t327 = (v8777 >> 0x3c)
  t328 = (v8786 >> 0x20)
  t329 = (v8788 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t330 = (v8795 ^ v8773)
  t331 = (v8802 * v8762)
  t332 = concat(0x0, ((((~(v6568) & ~(v6572)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)))
  t333 = (v8809 ^ v8526)
  t334 = concat(0x0, ((v8842 == 1) ? 0x1 : 0x0))
  t335 = (v8850 ^ v8848)
  t336 = (v8852 * v8848)
  t337 = (v8863 >> 0x3c)
  t338 = (v8872 >> 0x20)
  t339 = (v8874 >> (zext<64>(extract<7:0>(v8865)) & 0x3f))
  t340 = zext<?>(v8889)
  t341 = zext<?>(v8892)
  t342 = (v8881 ^ v8859)
  t343 = (v8911 * v8848)
  t344 = (v8918 ^ v8526)
  t345 = (v8729 + v8922)
  t346 = (v8929 - v8751)
  t347 = (v8952 + v8944)
  t348 = (v8954 * v8893)
  t349 = (v8931 + v8962)
  t350 = (v8979 - v8966)
  t351 = (v8989 + v8981)
  t352 = (v9001 ^ v8999)
  t353 = (v9003 * v8999)
  t354 = (v9014 >> 0x3c)
  t355 = (v9023 >> 0x20)
  t356 = (v9025 >> (zext<64>(extract<7:0>(v9016)) & 0x3f))
  t357 = (v9032 ^ v9010)
  t358 = (v9048 ^ v9046)
  t359 = (v9050 * v9046)
  t360 = (v9061 >> 0x3c)
  t361 = (v9070 >> 0x20)
  t362 = (v9072 >> (zext<64>(extract<7:0>(v9063)) & 0x3f))
  t363 = (v9039 * v8999)
  t364 = (v9079 ^ v9057)
  t365 = (v9090 * v9046)
  t366 = zext<?>(v9103)
  t367 = concat(extract<63:8>(v9104), ((((~(v6698) & ~(v6702)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7872)))
  t368 = zext<?>(v9114)
  t369 = (v8991 * v9115)
  t370 = (v9097 ^ v9086)
  t371 = concat(0x0, ((v9154 == 1) ? 0x1 : 0x0))
  t372 = (v9160 ^ v9158)
  t373 = (v9162 * v9158)
  t374 = (v9173 >> 0x3c)
  t375 = (v9182 >> 0x20)
  t376 = (v9184 >> (zext<64>(extract<7:0>(v9175)) & 0x3f))
  t377 = zext<?>(v9198)
  t378 = (v9191 ^ v9169)
  t379 = (v9206 * v9158)
  t380 = (v9213 ^ v9086)
  t381 = concat(0x0, ((v9239 == 1) ? 0x1 : 0x0))
  t382 = (v9245 ^ v9243)
  t383 = (v9249 * v9243)
  t384 = (v9260 >> 0x3c)
  t385 = (v9269 >> 0x20)
  t386 = (v9271 >> (zext<64>(extract<7:0>(v9262)) & 0x3f))
  t387 = (v9278 ^ v9256)
  t388 = (v9302 * v9243)
  t389 = (v9309 ^ v9086)
  t390 = concat(0x0, ((v9335 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v9339)
  t392 = zext<?>(v9347)
  t393 = (v9247 ^ v9355)
  t394 = (v9357 * v9355)
  t395 = (v9368 >> 0x3c)
  t396 = (v9377 >> 0x20)
  t397 = (v9379 >> (zext<64>(extract<7:0>(v9370)) & 0x3f))
  t398 = (v9386 ^ v9364)
  t399 = (v9393 * v9355)
  t400 = (v9400 ^ v9086)
  t401 = (v8729 + v9404)
  t402 = (v9411 - v8751)
  t403 = (v9419 - v8962)
  t404 = (v9427 - v9128)
  t405 = (v9443 + v9435)
  t406 = (v9457 + v8690)
  t407 = (v9465 + v8966)
  t408 = (v9473 + v9128)
  t409 = (v9445 * v9348)
  t410 = (v9481 + v9493)
  t411 = (v9495 + v9489)
  t412 = (v9522 | v9524)
  t413 = (v9540 | v8261)
  t414 = concat(0x0, ((v9547 == 0) ? 0x1 : 0x0))
  t415 = (v9551 - v9453)
  t416 = (v9571 * v9573)
  t417 = (v9573 * v9553)
  t418 = (v9583 - v9579)
  t419 = (v9585 * v9524)
  t420 = (v9579 + v9593)
  t421 = (v8922 - v9597)
  t422 = (v9607 + v9599)
  t423 = (v9609 * v8893)
  t424 = (v9553 - v9579)
  t425 = (v9621 - v9593)
  t426 = (v9404 - v8501)
  t427 = (v9645 + v9637)
  t428 = -(v9575)
  t429 = (v9677 + v9669)
  t430 = (v9679 * v9526)
  t431 = (v9669 - v9687)
  t432 = (v9699 + v9691)
  t433 = (v9701 * v9709)
  t434 = (v9691 - v9711)
  t435 = (v9715 + v9569)
  t436 = (v9629 - v9617)
  t437 = (v9731 * v9348)
  t438 = (v9647 * v9348)
  t439 = (v9723 * v9348)
  t440 = (v9348 | v9709)
  t441 = (v9769 * v9662)
  t442 = (v9775 - v9771)
  t443 = (v9771 + v6615)
  t444 = (v9795 + v9793)
  t445 = (v9777 * v9762)
  t446 = (v9797 + v9805)
  t447 = (v9859 ^ v9861)
  t448 = (v9870 - v9891)
  t449 = (v9893 + v9863)
  t450 = (v9909 + v9901)
  t451 = (v9911 * v9762)
  t452 = (v9919 + v9891)
  t453 = (v9942 ^ v9861)
  t454 = (v9944 - v9951)
  t455 = (v9961 + v9953)
  t456 = (v9963 * v9762)
  t457 = (v9971 + v9951)
  t458 = (v9994 - v9996)
  t459 = (v9998 * v9662)
  t460 = (v10010 - v9996)
  t461 = (v9996 + v10006)
  t462 = (v10012 - v10006)
  t463 = (v10028 * v9762)
  t464 = (v10036 + v10020)
  t465 = (v10059 - v10061)
  t466 = (v10063 * v9762)
  t467 = (v10071 + v10061)
  t468 = (v9597 + v10094)
  t469 = (v10096 + v9617)
  t470 = (v10112 + v10104)
  t471 = (v10114 + v9739)
  t472 = (v10141 + v10094)
  t473 = (v10151 + v10143)
  t474 = (v10153 + v9743)
  t475 = (v10180 + v9575)
  t476 = (v10182 + v9687)
  t477 = (v10190 + v9711)
  t478 = (v10198 + v9747)
  t479 = (v10216 + v10214)
  t480 = (v10218 + v9503)
  t481 = (v10469 * v10467)
  t482 = (v10475 >> 0x20)
  t483 = (v10484 >> 0x3c)
  t484 = (v10477 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t485 = (v10493 ^ v10471)
  t486 = (v10500 * v10467)
  t487 = (v10507 ^ v10461)
  t488 = (v10518 * v10511)
  t489 = (v10524 ^ v10520)
  t490 = (v10526 * v10459)
  t491 = (v10537 * v10511)
  t492 = -(v10539)
  t493 = (v10555 * v10511)
  t494 = -(v10557)
  t495 = (v10573 * v10511)
  t496 = (v10579 ^ v10461)
  t497 = (v10581 ^ v10575)
  t498 = (v10463 * v10511)
  t499 = (v10615 - v10611)
  t500 = (v10701 * v10699)
  t501 = (v10707 >> 0x20)
  t502 = (v10716 >> 0x3c)
  t503 = (v10709 >> (zext<64>(extract<7:0>(v10718)) & 0x3f))
  t504 = (v10725 ^ v10703)
  t505 = (v10734 * v10699)
  t506 = (v10741 ^ v10695)
  t507 = (v10766 * v10745)
  t508 = -(v10768)
  t509 = (v10784 * v10745)
  t510 = (v10790 ^ v10695)
  t511 = (v10792 ^ v10786)
  t512 = (v10806 * v10745)
  t513 = (v10812 - v10808)
  t514 = (v10878 * v10876)
  t515 = (v10884 >> 0x20)
  t516 = (v10893 >> 0x3c)
  t517 = (v10886 >> (zext<64>(extract<7:0>(v10895)) & 0x3f))
  t518 = (v10902 ^ v10880)
  t519 = (v10909 * v10876)
  t520 = (v10916 ^ v10874)
  t521 = (v10927 * v10920)
  t522 = (v10933 ^ v10929)
  t523 = (v10942 * v10920)
  t524 = (v10948 ^ v10944)
  t525 = (v10957 * v10920)
  t526 = (v10963 ^ v10959)
  t527 = extract<63:56>(v2048)
  t528 = extract<55:48>(v2048)
  t529 = extract<47:40>(v2048)
  t530 = extract<39:32>(v2048)
  t531 = extract<31:24>(v2048)
  t532 = extract<23:16>(v2048)
  t533 = extract<15:8>(v2048)
  t534 = extract<63:56>(v2050)
  t535 = extract<55:48>(v2050)
  t536 = extract<47:40>(v2050)
  t537 = extract<39:32>(v2050)
  t538 = extract<31:24>(v2050)
  t539 = extract<23:16>(v2050)
  t540 = extract<15:8>(v2050)
  t541 = extract<63:56>(v2054)
  t542 = extract<55:48>(v2054)
  t543 = extract<47:40>(v2054)
  t544 = extract<39:32>(v2054)
  t545 = extract<31:24>(v2054)
  t546 = extract<23:16>(v2054)
  t547 = extract<15:8>(v2054)
  t548 = extract<63:56>(v2058)
  t549 = extract<55:48>(v2058)
  t550 = extract<47:40>(v2058)
  t551 = extract<39:32>(v2058)
  t552 = extract<31:24>(v2058)
  t553 = extract<23:16>(v2058)
  t554 = extract<15:8>(v2058)
  t555 = extract<63:56>(v2056)
  t556 = extract<55:48>(v2056)
  t557 = extract<47:40>(v2056)
  t558 = extract<39:32>(v2056)
  t559 = extract<31:24>(v2056)
  t560 = extract<23:16>(v2056)
  t561 = extract<15:8>(v2056)
  t562 = extract<63:56>(v2051)
  t563 = extract<55:48>(v2051)
  t564 = extract<47:40>(v2051)
  t565 = extract<39:32>(v2051)
  t566 = extract<31:24>(v2051)
  t567 = extract<23:16>(v2051)
  t568 = extract<15:8>(v2051)
  t569 = extract<63:56>(v2053)
  t570 = extract<55:48>(v2053)
  t571 = extract<47:40>(v2053)
  t572 = extract<39:32>(v2053)
  t573 = extract<31:24>(v2053)
  t574 = extract<23:16>(v2053)
  t575 = extract<15:8>(v2053)
  t576 = extract<63:56>(v2055)
  t577 = extract<55:48>(v2055)
  t578 = extract<47:40>(v2055)
  t579 = extract<39:32>(v2055)
  t580 = extract<31:24>(v2055)
  t581 = extract<23:16>(v2055)
  t582 = extract<15:8>(v2055)
  t583 = extract<63:56>(v2057)
  t584 = extract<55:48>(v2057)
  t585 = extract<47:40>(v2057)
  t586 = extract<39:32>(v2057)
  t587 = extract<31:24>(v2057)
  t588 = extract<23:16>(v2057)
  t589 = extract<15:8>(v2057)
  t590 = extract<63:56>(v2403)
  t591 = extract<55:48>(v2403)
  t592 = extract<47:40>(v2403)
  t593 = extract<39:32>(v2403)
  t594 = extract<31:24>(v2403)
  t595 = extract<23:16>(v2403)
  t596 = extract<15:8>(v2403)
  t597 = extract<63:56>(v2059)
  t598 = extract<55:48>(v2059)
  t599 = extract<47:40>(v2059)
  t600 = extract<39:32>(v2059)
  t601 = extract<31:24>(v2059)
  t602 = extract<23:16>(v2059)
  t603 = extract<15:8>(v2059)
  t604 = extract<63:56>(v2049)
  t605 = extract<55:48>(v2049)
  t606 = extract<47:40>(v2049)
  t607 = extract<39:32>(v2049)
  t608 = extract<31:24>(v2049)
  t609 = extract<23:16>(v2049)
  t610 = extract<15:8>(v2049)
  t611 = extract<63:56>(v2914)
  t612 = extract<55:48>(v2914)
  t613 = extract<47:40>(v2914)
  t614 = extract<39:32>(v2914)
  t615 = extract<31:24>(v2914)
  t616 = extract<23:16>(v2914)
  t617 = extract<15:8>(v2914)
  t618 = extract<63:56>(v2933)
  t619 = extract<55:48>(v2933)
  t620 = extract<47:40>(v2933)
  t621 = extract<39:32>(v2933)
  t622 = extract<31:24>(v2933)
  t623 = extract<23:16>(v2933)
  t624 = extract<15:8>(v2933)
  t625 = extract<63:56>(v3063)
  t626 = extract<55:48>(v3063)
  t627 = extract<47:40>(v3063)
  t628 = extract<39:32>(v3063)
  t629 = extract<31:24>(v3063)
  t630 = extract<23:16>(v3063)
  t631 = extract<15:8>(v3063)
  t632 = extract<63:56>(v3076)
  t633 = extract<55:48>(v3076)
  t634 = extract<47:40>(v3076)
  t635 = extract<39:32>(v3076)
  t636 = extract<31:24>(v3076)
  t637 = extract<23:16>(v3076)
  t638 = extract<15:8>(v3076)
  t639 = extract<63:56>(v3089)
  t640 = extract<55:48>(v3089)
  t641 = extract<47:40>(v3089)
  t642 = extract<39:32>(v3089)
  t643 = extract<31:24>(v3089)
  t644 = extract<23:16>(v3089)
  t645 = extract<15:8>(v3089)
  t646 = extract<63:56>(v3115)
  t647 = extract<55:48>(v3115)
  t648 = extract<47:40>(v3115)
  t649 = extract<39:32>(v3115)
  t650 = extract<31:24>(v3115)
  t651 = extract<23:16>(v3115)
  t652 = extract<15:8>(v3115)
  t653 = extract<63:56>(v4524)
  t654 = extract<55:48>(v4524)
  t655 = extract<47:40>(v4524)
  t656 = extract<39:32>(v4524)
  t657 = extract<31:24>(v4524)
  t658 = extract<23:16>(v4524)
  t659 = extract<15:8>(v4524)
  t660 = extract<63:56>(v4623)
  t661 = extract<55:48>(v4623)
  t662 = extract<47:40>(v4623)
  t663 = extract<39:32>(v4623)
  t664 = extract<31:24>(v4623)
  t665 = extract<23:16>(v4623)
  t666 = extract<15:8>(v4623)
  t667 = (extract<31:0>(v4643) & extract<31:0>(v4542))
  t668 = extract<63:56>(v4695)
  t669 = extract<55:48>(v4695)
  t670 = extract<47:40>(v4695)
  t671 = extract<39:32>(v4695)
  t672 = extract<31:24>(v4694)
  t673 = extract<23:16>(v4694)
  t674 = extract<15:8>(v4694)
  t675 = extract<63:56>(v4764)
  t676 = extract<55:48>(v4764)
  t677 = extract<47:40>(v4764)
  t678 = extract<39:32>(v4764)
  t679 = extract<31:24>(v4764)
  t680 = extract<23:16>(v4764)
  t681 = extract<15:8>(v4764)
  t682 = extract<63:56>(v4953)
  t683 = extract<55:48>(v4953)
  t684 = extract<47:40>(v4953)
  t685 = extract<39:32>(v4953)
  t686 = extract<31:24>(v4953)
  t687 = extract<23:16>(v4953)
  t688 = extract<15:8>(v4953)
  t689 = (v5081 - v5088)
  t690 = (v5387 - v5394)
  t691 = (v5471 - v5478)
  t692 = (v5567 - v5574)
  t693 = (extract<31:0>(v5591) & extract<31:0>(v5495))
  t694 = extract<63:56>(v5756)
  t695 = extract<55:48>(v5756)
  t696 = extract<47:40>(v5756)
  t697 = extract<39:32>(v5756)
  t698 = extract<31:24>(v5756)
  t699 = extract<23:16>(v5756)
  t700 = extract<15:8>(v5756)
  t701 = (extract<31:0>(v5802) & 0x1)
  t702 = extract<63:56>(v6073)
  t703 = extract<55:48>(v6073)
  t704 = extract<47:40>(v6073)
  t705 = extract<39:32>(v6073)
  t706 = extract<31:24>(v6073)
  t707 = extract<23:16>(v6073)
  t708 = extract<15:8>(v6073)
  t709 = extract<63:56>(v6063)
  t710 = extract<55:48>(v6063)
  t711 = extract<47:40>(v6063)
  t712 = extract<39:32>(v6063)
  t713 = extract<31:24>(v6063)
  t714 = extract<23:16>(v6063)
  t715 = extract<15:8>(v6063)
  t716 = extract<63:56>(v6177)
  t717 = extract<55:48>(v6177)
  t718 = extract<47:40>(v6177)
  t719 = extract<39:32>(v6177)
  t720 = extract<31:24>(v6177)
  t721 = extract<23:16>(v6177)
  t722 = extract<15:8>(v6177)
  t723 = extract<63:56>(v6229)
  t724 = extract<55:48>(v6229)
  t725 = extract<47:40>(v6229)
  t726 = extract<39:32>(v6229)
  t727 = extract<31:24>(v6229)
  t728 = extract<23:16>(v6229)
  t729 = extract<15:8>(v6229)
  t730 = extract<63:56>(v6294)
  t731 = extract<55:48>(v6294)
  t732 = extract<47:40>(v6294)
  t733 = extract<39:32>(v6294)
  t734 = extract<31:24>(v6294)
  t735 = extract<23:16>(v6294)
  t736 = extract<15:8>(v6294)
  t737 = extract<63:56>(v6329)
  t738 = extract<55:48>(v6329)
  t739 = extract<47:40>(v6329)
  t740 = extract<39:32>(v6329)
  t741 = extract<31:24>(v6329)
  t742 = extract<23:16>(v6329)
  t743 = extract<15:8>(v6329)
  t744 = extract<63:56>(v6376)
  t745 = extract<55:48>(v6376)
  t746 = extract<47:40>(v6376)
  t747 = extract<39:32>(v6376)
  t748 = extract<31:24>(v6376)
  t749 = extract<23:16>(v6376)
  t750 = extract<15:8>(v6376)
  t751 = extract<63:56>(v6415)
  t752 = extract<55:48>(v6415)
  t753 = extract<47:40>(v6415)
  t754 = extract<39:32>(v6415)
  t755 = extract<31:24>(v6415)
  t756 = extract<23:16>(v6415)
  t757 = extract<15:8>(v6415)
  t758 = extract<63:56>(v6496)
  t759 = extract<55:48>(v6496)
  t760 = extract<47:40>(v6496)
  t761 = extract<39:32>(v6496)
  t762 = extract<31:24>(v6496)
  t763 = extract<23:16>(v6496)
  t764 = extract<15:8>(v6496)
  t765 = (v6538 - v6557)
  t766 = extract<63:56>(v6615)
  t767 = extract<55:48>(v6615)
  t768 = extract<47:40>(v6615)
  t769 = extract<39:32>(v6615)
  t770 = extract<31:24>(v6615)
  t771 = extract<23:16>(v6615)
  t772 = extract<15:8>(v6615)
  t773 = extract<63:56>(v6645)
  t774 = extract<55:48>(v6645)
  t775 = extract<47:40>(v6645)
  t776 = extract<39:32>(v6645)
  t777 = extract<31:24>(v6645)
  t778 = extract<23:16>(v6645)
  t779 = extract<15:8>(v6645)
  t780 = extract<63:56>(v6664)
  t781 = extract<55:48>(v6664)
  t782 = extract<47:40>(v6664)
  t783 = extract<39:32>(v6664)
  t784 = extract<31:24>(v6664)
  t785 = extract<23:16>(v6664)
  t786 = extract<15:8>(v6664)
  t787 = (v6538 - v6687)
  t788 = extract<63:56>(v6781)
  t789 = extract<55:48>(v6781)
  t790 = extract<47:40>(v6781)
  t791 = extract<39:32>(v6781)
  t792 = extract<31:24>(v6781)
  t793 = extract<23:16>(v6781)
  t794 = extract<15:8>(v6781)
  t795 = extract<63:56>(v6794)
  t796 = extract<55:48>(v6794)
  t797 = extract<47:40>(v6794)
  t798 = extract<39:32>(v6794)
  t799 = extract<31:24>(v6794)
  t800 = extract<23:16>(v6794)
  t801 = extract<15:8>(v6794)
  t802 = extract<63:56>(v6807)
  t803 = extract<55:48>(v6807)
  t804 = extract<47:40>(v6807)
  t805 = extract<39:32>(v6807)
  t806 = extract<31:24>(v6807)
  t807 = extract<23:16>(v6807)
  t808 = extract<15:8>(v6807)
  t809 = extract<63:56>(v6820)
  t810 = extract<55:48>(v6820)
  t811 = extract<47:40>(v6820)
  t812 = extract<39:32>(v6820)
  t813 = extract<31:24>(v6820)
  t814 = extract<23:16>(v6820)
  t815 = extract<15:8>(v6820)
  t816 = extract<63:56>(v6833)
  t817 = extract<55:48>(v6833)
  t818 = extract<47:40>(v6833)
  t819 = extract<39:32>(v6833)
  t820 = extract<31:24>(v6833)
  t821 = extract<23:16>(v6833)
  t822 = extract<15:8>(v6833)
  t823 = extract<63:56>(v6846)
  t824 = extract<55:48>(v6846)
  t825 = extract<47:40>(v6846)
  t826 = extract<39:32>(v6846)
  t827 = extract<31:24>(v6846)
  t828 = extract<23:16>(v6846)
  t829 = extract<15:8>(v6846)
  t830 = extract<63:56>(v6859)
  t831 = extract<55:48>(v6859)
  t832 = extract<47:40>(v6859)
  t833 = extract<39:32>(v6859)
  t834 = extract<31:24>(v6859)
  t835 = extract<23:16>(v6859)
  t836 = extract<15:8>(v6859)
  t837 = extract<63:56>(v6769)
  t838 = extract<55:48>(v6769)
  t839 = extract<47:40>(v6769)
  t840 = extract<39:32>(v6769)
  t841 = extract<31:24>(v6769)
  t842 = extract<23:16>(v6769)
  t843 = extract<15:8>(v6769)
  t844 = extract<63:56>(v6925)
  t845 = extract<55:48>(v6925)
  t846 = extract<47:40>(v6925)
  t847 = extract<39:32>(v6925)
  t848 = extract<31:24>(v6925)
  t849 = extract<23:16>(v6925)
  t850 = extract<15:8>(v6925)
  t851 = extract<63:56>(v7027)
  t852 = extract<55:48>(v7027)
  t853 = extract<47:40>(v7027)
  t854 = extract<39:32>(v7027)
  t855 = extract<31:24>(v7027)
  t856 = extract<23:16>(v7027)
  t857 = extract<15:8>(v7027)
  t858 = extract<63:56>(v7046)
  t859 = extract<55:48>(v7046)
  t860 = extract<47:40>(v7046)
  t861 = extract<39:32>(v7046)
  t862 = extract<31:24>(v7046)
  t863 = extract<23:16>(v7046)
  t864 = extract<15:8>(v7046)
  t865 = extract<63:56>(v6538)
  t866 = extract<55:48>(v6538)
  t867 = extract<47:40>(v6538)
  t868 = extract<39:32>(v6538)
  t869 = extract<31:24>(v6538)
  t870 = extract<23:16>(v6538)
  t871 = extract<15:8>(v6538)
  t872 = extract<31:0>(v6538)
  t873 = (v7484 ^ 0x90ec91d7)
  t874 = (v7487 - 0x2c45611d)
  t875 = (v7506 + 0xc6e61fa6)
  t876 = (v7515 * concat(v7021, v7022, v7023, v7024))
  t877 = (v7524 + 0x2c45611d)
  t878 = extract<63:56>(v7582)
  t879 = extract<55:48>(v7582)
  t880 = extract<47:40>(v7582)
  t881 = extract<39:32>(v7582)
  t882 = extract<31:24>(v7582)
  t883 = extract<23:16>(v7582)
  t884 = extract<15:8>(v7582)
  t885 = extract<63:56>(v7929)
  t886 = extract<55:48>(v7929)
  t887 = extract<47:40>(v7929)
  t888 = extract<39:32>(v7929)
  t889 = extract<31:24>(v7929)
  t890 = extract<23:16>(v7929)
  t891 = extract<15:8>(v7929)
  t892 = extract<63:56>(v8050)
  t893 = extract<55:48>(v8050)
  t894 = extract<47:40>(v8050)
  t895 = extract<39:32>(v8050)
  t896 = extract<31:24>(v8050)
  t897 = extract<23:16>(v8050)
  t898 = extract<15:8>(v8050)
  t899 = extract<63:56>(v8261)
  t900 = extract<55:48>(v8261)
  t901 = extract<47:40>(v8261)
  t902 = extract<39:32>(v8261)
  t903 = extract<31:24>(v8261)
  t904 = extract<23:16>(v8261)
  t905 = extract<15:8>(v8261)
  t906 = extract<63:56>(v8360)
  t907 = extract<55:48>(v8360)
  t908 = extract<47:40>(v8360)
  t909 = extract<39:32>(v8360)
  t910 = extract<31:24>(v8360)
  t911 = extract<23:16>(v8360)
  t912 = extract<15:8>(v8360)
  t913 = extract<31:24>(v7529)
  t914 = extract<23:16>(v7529)
  t915 = extract<15:8>(v7529)
  t916 = extract<7:0>(v7529)
  t917 = (extract<31:0>(v8380) & extract<31:0>(v8279))
  t918 = extract<63:56>(v8432)
  t919 = extract<55:48>(v8432)
  t920 = extract<47:40>(v8432)
  t921 = extract<39:32>(v8432)
  t922 = extract<31:24>(v8431)
  t923 = extract<23:16>(v8431)
  t924 = extract<15:8>(v8431)
  t925 = extract<63:56>(v8501)
  t926 = extract<55:48>(v8501)
  t927 = extract<47:40>(v8501)
  t928 = extract<39:32>(v8501)
  t929 = extract<31:24>(v8501)
  t930 = extract<23:16>(v8501)
  t931 = extract<15:8>(v8501)
  t932 = extract<63:56>(v8690)
  t933 = extract<55:48>(v8690)
  t934 = extract<47:40>(v8690)
  t935 = extract<39:32>(v8690)
  t936 = extract<31:24>(v8690)
  t937 = extract<23:16>(v8690)
  t938 = extract<15:8>(v8690)
  t939 = extract<31:0>(v7872)
  t940 = (v8705 & extract<31:0>(v8708))
  t941 = extract<63:56>(v8711)
  t942 = extract<55:48>(v8711)
  t943 = extract<47:40>(v8711)
  t944 = extract<39:32>(v8711)
  t945 = extract<31:24>(v8710)
  t946 = extract<23:16>(v8710)
  t947 = extract<15:8>(v8710)
  t948 = (v8820 - v8827)
  t949 = ((((~(v6568) & ~(v6572)) == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0))
  t950 = zext<?>(v8888)
  t951 = (extract<31:0>(v8846) & v8889)
  t952 = extract<63:56>(v8893)
  t953 = extract<55:48>(v8893)
  t954 = extract<47:40>(v8893)
  t955 = extract<39:32>(v8893)
  t956 = extract<31:24>(v8892)
  t957 = extract<23:16>(v8892)
  t958 = extract<15:8>(v8892)
  t959 = extract<63:56>(v8751)
  t960 = extract<55:48>(v8751)
  t961 = extract<47:40>(v8751)
  t962 = extract<39:32>(v8751)
  t963 = extract<31:24>(v8751)
  t964 = extract<23:16>(v8751)
  t965 = extract<15:8>(v8751)
  t966 = extract<63:56>(v8966)
  t967 = extract<55:48>(v8966)
  t968 = extract<47:40>(v8966)
  t969 = extract<39:32>(v8966)
  t970 = extract<31:24>(v8966)
  t971 = extract<23:16>(v8966)
  t972 = extract<15:8>(v8966)
  t973 = extract<31:0>(v9101)
  t974 = ((((~(v6698) & ~(v6702)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7872))
  t975 = zext<?>(v9113)
  t976 = extract<63:56>(v9115)
  t977 = extract<55:48>(v9115)
  t978 = extract<47:40>(v9115)
  t979 = extract<39:32>(v9115)
  t980 = extract<31:24>(v9114)
  t981 = extract<23:16>(v9114)
  t982 = extract<15:8>(v9114)
  t983 = (v9132 - v9139)
  t984 = (extract<31:0>(v9156) & extract<31:0>(v9101))
  t985 = (v9217 - v9224)
  t986 = extract<63:56>(v9289)
  t987 = extract<55:48>(v9289)
  t988 = extract<47:40>(v9289)
  t989 = extract<39:32>(v9289)
  t990 = extract<31:24>(v9289)
  t991 = extract<23:16>(v9289)
  t992 = extract<15:8>(v9289)
  t993 = (v9313 - v9320)
  t994 = (extract<31:0>(v9337) & extract<31:0>(v9241))
  t995 = (v9339 & v9198)
  t996 = extract<63:56>(v9503)
  t997 = extract<55:48>(v9503)
  t998 = extract<47:40>(v9503)
  t999 = extract<39:32>(v9503)
  t1000 = extract<31:24>(v9503)
  t1001 = extract<23:16>(v9503)
  t1002 = extract<15:8>(v9503)
  t1003 = extract<63:56>(v9747)
  t1004 = extract<55:48>(v9747)
  t1005 = extract<47:40>(v9747)
  t1006 = extract<39:32>(v9747)
  t1007 = extract<31:24>(v9747)
  t1008 = extract<23:16>(v9747)
  t1009 = extract<15:8>(v9747)
  t1010 = extract<63:56>(v9819)
  t1011 = extract<55:48>(v9819)
  t1012 = extract<47:40>(v9819)
  t1013 = extract<39:32>(v9819)
  t1014 = extract<31:24>(v9819)
  t1015 = extract<23:16>(v9819)
  t1016 = extract<15:8>(v9819)
  t1017 = extract<63:56>(v9809)
  t1018 = extract<55:48>(v9809)
  t1019 = extract<47:40>(v9809)
  t1020 = extract<39:32>(v9809)
  t1021 = extract<31:24>(v9809)
  t1022 = extract<23:16>(v9809)
  t1023 = extract<15:8>(v9809)
  t1024 = extract<63:56>(v9923)
  t1025 = extract<55:48>(v9923)
  t1026 = extract<47:40>(v9923)
  t1027 = extract<39:32>(v9923)
  t1028 = extract<31:24>(v9923)
  t1029 = extract<23:16>(v9923)
  t1030 = extract<15:8>(v9923)
  t1031 = extract<63:56>(v9975)
  t1032 = extract<55:48>(v9975)
  t1033 = extract<47:40>(v9975)
  t1034 = extract<39:32>(v9975)
  t1035 = extract<31:24>(v9975)
  t1036 = extract<23:16>(v9975)
  t1037 = extract<15:8>(v9975)
  t1038 = extract<63:56>(v10040)
  t1039 = extract<55:48>(v10040)
  t1040 = extract<47:40>(v10040)
  t1041 = extract<39:32>(v10040)
  t1042 = extract<31:24>(v10040)
  t1043 = extract<23:16>(v10040)
  t1044 = extract<15:8>(v10040)
  t1045 = extract<63:56>(v10075)
  t1046 = extract<55:48>(v10075)
  t1047 = extract<47:40>(v10075)
  t1048 = extract<39:32>(v10075)
  t1049 = extract<31:24>(v10075)
  t1050 = extract<23:16>(v10075)
  t1051 = extract<15:8>(v10075)
  t1052 = extract<63:56>(v10122)
  t1053 = extract<55:48>(v10122)
  t1054 = extract<47:40>(v10122)
  t1055 = extract<39:32>(v10122)
  t1056 = extract<31:24>(v10122)
  t1057 = extract<23:16>(v10122)
  t1058 = extract<15:8>(v10122)
  t1059 = extract<63:56>(v10161)
  t1060 = extract<55:48>(v10161)
  t1061 = extract<47:40>(v10161)
  t1062 = extract<39:32>(v10161)
  t1063 = extract<31:24>(v10161)
  t1064 = extract<23:16>(v10161)
  t1065 = extract<15:8>(v10161)
  t1066 = extract<63:56>(v10296)
  t1067 = extract<55:48>(v10296)
  t1068 = extract<47:40>(v10296)
  t1069 = extract<39:32>(v10296)
  t1070 = extract<31:24>(v10296)
  t1071 = extract<23:16>(v10296)
  t1072 = extract<15:8>(v10296)
  t1073 = extract<63:56>(v10272)
  t1074 = extract<55:48>(v10272)
  t1075 = extract<47:40>(v10272)
  t1076 = extract<39:32>(v10272)
  t1077 = extract<31:24>(v10272)
  t1078 = extract<23:16>(v10272)
  t1079 = extract<15:8>(v10272)
  t1080 = extract<63:56>(v10294)
  t1081 = extract<55:48>(v10294)
  t1082 = extract<47:40>(v10294)
  t1083 = extract<39:32>(v10294)
  t1084 = extract<31:24>(v10294)
  t1085 = extract<23:16>(v10294)
  t1086 = extract<15:8>(v10294)
  t1087 = extract<63:56>(v10280)
  t1088 = extract<55:48>(v10280)
  t1089 = extract<47:40>(v10280)
  t1090 = extract<39:32>(v10280)
  t1091 = extract<31:24>(v10280)
  t1092 = extract<23:16>(v10280)
  t1093 = extract<15:8>(v10280)
  t1094 = extract<63:56>(v10312)
  t1095 = extract<55:48>(v10312)
  t1096 = extract<47:40>(v10312)
  t1097 = extract<39:32>(v10312)
  t1098 = extract<31:24>(v10312)
  t1099 = extract<23:16>(v10312)
  t1100 = extract<15:8>(v10312)
  t1101 = extract<63:56>(v10302)
  t1102 = extract<55:48>(v10302)
  t1103 = extract<47:40>(v10302)
  t1104 = extract<39:32>(v10302)
  t1105 = extract<31:24>(v10302)
  t1106 = extract<23:16>(v10302)
  t1107 = extract<15:8>(v10302)
  t1108 = extract<63:56>(v10310)
  t1109 = extract<55:48>(v10310)
  t1110 = extract<47:40>(v10310)
  t1111 = extract<39:32>(v10310)
  t1112 = extract<31:24>(v10310)
  t1113 = extract<23:16>(v10310)
  t1114 = extract<15:8>(v10310)
  t1115 = extract<63:56>(v10316)
  t1116 = extract<55:48>(v10316)
  t1117 = extract<47:40>(v10316)
  t1118 = extract<39:32>(v10316)
  t1119 = extract<31:24>(v10316)
  t1120 = extract<23:16>(v10316)
  t1121 = extract<15:8>(v10316)
  t1122 = extract<63:56>(v10533)
  t1123 = extract<55:48>(v10533)
  t1124 = extract<47:40>(v10533)
  t1125 = extract<39:32>(v10533)
  t1126 = extract<31:24>(v10533)
  t1127 = extract<23:16>(v10533)
  t1128 = extract<15:8>(v10533)
  t1129 = extract<63:56>(v10444)
  t1130 = extract<55:48>(v10444)
  t1131 = extract<47:40>(v10444)
  t1132 = extract<39:32>(v10444)
  t1133 = extract<31:24>(v10444)
  t1134 = extract<23:16>(v10444)
  t1135 = extract<15:8>(v10444)
  t1136 = extract<63:56>(v10442)
  t1137 = extract<55:48>(v10442)
  t1138 = extract<47:40>(v10442)
  t1139 = extract<39:32>(v10442)
  t1140 = extract<31:24>(v10442)
  t1141 = extract<23:16>(v10442)
  t1142 = extract<15:8>(v10442)
  t1143 = extract<63:56>(v10461)
  t1144 = extract<55:48>(v10461)
  t1145 = extract<47:40>(v10461)
  t1146 = extract<39:32>(v10461)
  t1147 = extract<31:24>(v10461)
  t1148 = extract<23:16>(v10461)
  t1149 = extract<15:8>(v10461)
  t1150 = extract<63:56>(v10695)
  t1151 = extract<55:48>(v10695)
  t1152 = extract<47:40>(v10695)
  t1153 = extract<39:32>(v10695)
  t1154 = extract<31:24>(v10695)
  t1155 = extract<23:16>(v10695)
  t1156 = extract<15:8>(v10695)
  t1157 = extract<63:56>(v10745)
  t1158 = extract<55:48>(v10745)
  t1159 = extract<47:40>(v10745)
  t1160 = extract<39:32>(v10745)
  t1161 = extract<31:24>(v10745)
  t1162 = extract<23:16>(v10745)
  t1163 = extract<15:8>(v10745)
  t1164 = (v10950 & v10935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f58bce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413d596f: mov rbp, rsp
    rbp = v2770;

    // 0x1413d5979: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1413d5981: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413d598d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413d59b7: mov rdi, rdx
    rdi = v2843;

    // 0x1413d59c5: mov rdx, rcx
    rdx = v2858;

    // 0x1413d59c8: mov r10, rcx
    r10 = v2858;

    // 0x1413d59fc: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1413d5a01: add rsi, rdx
    rsi = t1;

    // 0x1413d5a0b: add rdx, qword ptr [r12 + 0x158]
    rdx = t2;

    // 0x1413d5a3f: mov rdx, r8
    rdx = v2792;

    // 0x1413d5a42: mov r11, r8
    r11 = v2792;

    // 0x1413d5a4c: mov rbx, r10
    rbx = v2862;

    // 0x1413d5a7d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1413d5a85: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1413d5a91: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1413d5a9d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1413d5aac: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413d5abb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1413d5aca: lea rsi, [rax + rcx]
    rsi = v2818;

    // 0x1413d5b3c: mov rdx, r11
    rdx = v2986;

    // 0x1413d5b52: sub rdx, rcx
    rdx = v3259;

    // 0x1413d5baa: mov rsi, rax
    rsi = v3397;

    // 0x1413d5bc8: mov rdi, rsi
    rdi = v3404;

    // 0x1413d5be4: mov r12, r8
    r12 = v3143;

    // 0x1413d5be7: xor r12, r14
    r12 = v3465;

    // 0x1413d5bee: mov rcx, r12
    rcx = v3487;

    // 0x1413d5bf5: mov rdx, r12
    rdx = v3487;

    // 0x1413d5c09: mov rsi, r8
    rsi = v3143;

    // 0x1413d5c0c: xor rsi, r13
    rsi = v3516;

    // 0x1413d5c13: mov rcx, rsi
    rcx = v3527;

    // 0x1413d5c1a: mov r9, rsi
    r9 = v3527;

    // 0x1413d5c4c: mov r9, r8
    r9 = v3143;

    // 0x1413d5c4f: xor r9, rsi
    r9 = v3594;

    // 0x1413d5c56: mov rcx, r9
    rcx = v3605;

    // 0x1413d5c5d: mov r12, r9
    r12 = v3605;

    // 0x1413d5c88: mov r9, r8
    r9 = v3143;

    // 0x1413d5c8b: xor r9, rsi
    r9 = v3661;

    // 0x1413d5c92: mov rcx, r9
    rcx = v3672;

    // 0x1413d5c99: mov r12, r9
    r12 = v3672;

    // 0x1413d5d0e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3194;

    // 0x1413d5d19: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3296;

    // 0x1413d5db4: imul r14, rax
    r14 = v3830;

    // 0x1413d5db8: mov r10, rax
    r10 = v4095;

    // 0x1413d5dc4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2843;

    // 0x1413d5dd6: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x1413d5de0: sub rax, rcx
    rax = v4144;

    // 0x1413d5df4: add r14, rcx
    r14 = v4170;

    // 0x1413d5df7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2973;

    // 0x1413d5dff: add r14, rsi
    r14 = v4178;

    // 0x1413d5e41: mov r9, rsi
    r9 = v4257;

    // 0x1413d5e52: mov r14, qword ptr [rbp - 0x40]
    r14 = v3076;

    // 0x1413d5e56: mov r8, r14
    r8 = v4273;

    // 0x1413d5e59: xor r8, rdi
    r8 = t3;

    // 0x1413d5e5c: imul r8, rdi
    r8 = t4;

    // 0x1413d5e60: mov rcx, r8
    rcx = v4284;

    // 0x1413d5e63: shr rcx, 0x3c
    rcx = t5;

    // 0x1413d5e67: mov rsi, r8
    rsi = v4284;

    // 0x1413d5e6a: shr rsi, 0x20
    rsi = t6;

    // 0x1413d5e6e: shr rsi, cl
    rsi = t7;

    // 0x1413d5e71: add r9, rax
    r9 = v4265;

    // 0x1413d5e7b: xor rsi, r8
    rsi = t8;

    // 0x1413d5e7e: imul rsi, rdi
    rsi = t9;

    // 0x1413d5e8c: mov r8, r14
    r8 = v4273;

    // 0x1413d5e8f: xor r8, rdi
    r8 = t10;

    // 0x1413d5e92: imul r8, rdi
    r8 = t11;

    // 0x1413d5e96: mov rcx, r8
    rcx = v4354;

    // 0x1413d5e99: shr rcx, 0x3c
    rcx = t12;

    // 0x1413d5e9d: mov rax, r8
    rax = v4354;

    // 0x1413d5ea0: shr rax, 0x20
    rax = t13;

    // 0x1413d5ea4: shr rax, cl
    rax = t14;

    // 0x1413d5ea7: xor rax, r8
    rax = t15;

    // 0x1413d5eaa: imul rax, rdi
    rax = t16;

    // 0x1413d5eae: xor rsi, rax
    rsi = t17;

    // 0x1413d5ebb: xor r8, rsi
    r8 = t18;

    // 0x1413d5ec8: mov rdi, r14
    rdi = v4273;

    // 0x1413d5ecb: xor rdi, rsi
    rdi = t19;

    // 0x1413d5ece: imul rdi, rsi
    rdi = t20;

    // 0x1413d5ed2: mov rcx, rdi
    rcx = v4421;

    // 0x1413d5ed5: shr rcx, 0x3c
    rcx = t21;

    // 0x1413d5ed9: mov r9, rdi
    r9 = v4421;

    // 0x1413d5edc: shr r9, 0x20
    r9 = t22;

    // 0x1413d5ee0: shr r9, cl
    r9 = t23;

    // 0x1413d5ee3: xor r9, rdi
    r9 = t24;

    // 0x1413d5ee6: imul r9, rsi
    r9 = t25;

    // 0x1413d5eea: xor r9, rax
    r9 = t26;

    // 0x1413d5ef7: xor rdi, r9
    rdi = t27;

    // 0x1413d5f0c: imul rcx, r10
    rcx = v4481;

    // 0x1413d5f14: mov r15, r10
    r15 = v4101;

    // 0x1413d5f20: or rdi, r8
    rdi = t28;

    // 0x1413d5f2a: sete sil
    rsi = t29;

    // 0x1413d5f38: mov r9, r14
    r9 = v4273;

    // 0x1413d5f3b: xor r9, rdi
    r9 = t30;

    // 0x1413d5f3e: imul r9, rdi
    r9 = t31;

    // 0x1413d5f42: mov rcx, r9
    rcx = v4555;

    // 0x1413d5f45: shr rcx, 0x3c
    rcx = t32;

    // 0x1413d5f49: mov r10, r9
    r10 = v4555;

    // 0x1413d5f4c: shr r10, 0x20
    r10 = t33;

    // 0x1413d5f50: shr r10, cl
    r10 = t34;

    // 0x1413d5f5d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3128;

    // 0x1413d5f64: xor r10, r9
    r10 = t35;

    // 0x1413d5f67: imul r10, rdi
    r10 = t36;

    // 0x1413d5f6b: xor r10, rax
    r10 = t37;

    // 0x1413d5f7a: xor rdi, r10
    rdi = t38;

    // 0x1413d5f81: sete cl
    rcx = t39;

    // 0x1413d5f84: mov r13, rcx
    r13 = v4641;

    // 0x1413d5f91: mov r9, r14
    r9 = v4273;

    // 0x1413d5f94: xor r9, rdi
    r9 = t40;

    // 0x1413d5f97: imul r9, rdi
    r9 = t41;

    // 0x1413d5f9b: mov rcx, r9
    rcx = v4656;

    // 0x1413d5f9e: shr rcx, 0x3c
    rcx = t42;

    // 0x1413d5fa2: mov r10, r9
    r10 = v4656;

    // 0x1413d5fa5: shr r10, 0x20
    r10 = t43;

    // 0x1413d5fa9: shr r10, cl
    r10 = t44;

    // 0x1413d5fac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3315;

    // 0x1413d5fb4: and r13d, esi
    r13 = t45;

    // 0x1413d5fbe: xor r10, r9
    r10 = t46;

    // 0x1413d5fc1: imul r10, rdi
    r10 = t47;

    // 0x1413d5fcf: mov rdi, r14
    rdi = v4273;

    // 0x1413d5fd2: xor rdi, rsi
    rdi = t48;

    // 0x1413d5fd5: imul rdi, rsi
    rdi = t49;

    // 0x1413d5fd9: mov rcx, rdi
    rcx = v4735;

    // 0x1413d5fdc: shr rcx, 0x3c
    rcx = t50;

    // 0x1413d5fe0: mov rdx, rdi
    rdx = v4735;

    // 0x1413d5fe3: shr rdx, 0x20
    rdx = t51;

    // 0x1413d5fe7: shr rdx, cl
    rdx = t52;

    // 0x1413d5fea: xor r10, rax
    r10 = t53;

    // 0x1413d5ff1: xor rdx, rdi
    rdx = t54;

    // 0x1413d5ff4: imul rdx, rsi
    rdx = t55;

    // 0x1413d6002: mov rsi, r14
    rsi = v4273;

    // 0x1413d6005: xor rsi, rax
    rsi = t56;

    // 0x1413d6008: imul rsi, rax
    rsi = t57;

    // 0x1413d600c: mov rcx, rsi
    rcx = v4804;

    // 0x1413d600f: shr rcx, 0x3c
    rcx = t58;

    // 0x1413d6013: mov rdi, rsi
    rdi = v4804;

    // 0x1413d6016: shr rdi, 0x20
    rdi = t59;

    // 0x1413d601a: shr rdi, cl
    rdi = t60;

    // 0x1413d601d: xor rdi, rsi
    rdi = t61;

    // 0x1413d6020: imul rdi, rax
    rdi = t62;

    // 0x1413d6024: xor rdi, rdx
    rdi = t63;

    // 0x1413d6031: xor rax, rdi
    rax = t64;

    // 0x1413d603e: mov rdi, r14
    rdi = v4273;

    // 0x1413d6041: xor rdi, rsi
    rdi = t65;

    // 0x1413d6044: imul rdi, rsi
    rdi = t66;

    // 0x1413d6048: mov rcx, rdi
    rcx = v4871;

    // 0x1413d604b: shr rcx, 0x3c
    rcx = t67;

    // 0x1413d604f: mov r8, rdi
    r8 = v4871;

    // 0x1413d6052: shr r8, 0x20
    r8 = t68;

    // 0x1413d6056: shr r8, cl
    r8 = t69;

    // 0x1413d6059: xor r8, rdi
    r8 = t70;

    // 0x1413d605c: imul r8, rsi
    r8 = t71;

    // 0x1413d6060: xor r8, rdx
    r8 = t72;

    // 0x1413d606d: xor rcx, r8
    rcx = t73;

    // 0x1413d607a: mov r9, r15
    r9 = v4504;

    // 0x1413d607d: imul r9, rsi
    r9 = v4927;

    // 0x1413d608b: add r8, r10
    r8 = t74;

    // 0x1413d608e: add r8, r9
    r8 = t75;

    // 0x1413d6091: imul r8, r13
    r8 = t76;

    // 0x1413d609c: mov rsi, rbx
    rsi = v4127;

    // 0x1413d60a5: sub r9, r8
    r9 = t77;

    // 0x1413d60b2: add r8, r9
    r8 = t78;

    // 0x1413d60b9: mov r11, r8
    r11 = v5008;

    // 0x1413d60bc: or rcx, rax
    rcx = t79;

    // 0x1413d60bf: sete al
    rax = t80;

    // 0x1413d60cc: mov r8, r14
    r8 = v4273;

    // 0x1413d60cf: xor r8, rdi
    r8 = t81;

    // 0x1413d60d2: imul r8, rdi
    r8 = t82;

    // 0x1413d60d6: mov rcx, r8
    rcx = v5034;

    // 0x1413d60d9: shr rcx, 0x3c
    rcx = t83;

    // 0x1413d60dd: mov r10, r8
    r10 = v5034;

    // 0x1413d60e0: shr r10, 0x20
    r10 = t84;

    // 0x1413d60e4: shr r10, cl
    r10 = t85;

    // 0x1413d60e7: xor r10, r8
    r10 = t86;

    // 0x1413d60ea: imul r10, rdi
    r10 = t87;

    // 0x1413d60f1: xor r10, rdx
    r10 = t88;

    // 0x1413d6103: sete cl
    rcx = t89;

    // 0x1413d6106: mov r8, rcx
    r8 = v5105;

    // 0x1413d6113: mov rdi, r14
    rdi = v4273;

    // 0x1413d6116: xor rdi, rax
    rdi = t90;

    // 0x1413d6119: imul rdi, rax
    rdi = t91;

    // 0x1413d611d: mov rcx, rdi
    rcx = v5120;

    // 0x1413d6120: shr rcx, 0x3c
    rcx = t92;

    // 0x1413d6124: mov r13, rdi
    r13 = v5120;

    // 0x1413d6127: shr r13, 0x20
    r13 = t93;

    // 0x1413d612b: shr r13, cl
    r13 = t94;

    // 0x1413d6139: xor r13, rdi
    r13 = t95;

    // 0x1413d613c: imul r13, rax
    r13 = t96;

    // 0x1413d6140: xor r13, rdx
    r13 = t97;

    // 0x1413d6143: lea rax, [r9 + r13]
    rax = t98;

    // 0x1413d6147: mov rcx, r11
    rcx = v5012;

    // 0x1413d614e: sub rax, r11
    rax = v5187;

    // 0x1413d615b: add r11, rax
    r11 = t99;

    // 0x1413d616a: mov rax, r9
    rax = v4990;

    // 0x1413d616d: sub rax, rdx
    rax = v5237;

    // 0x1413d617a: add r15, rax
    r15 = t100;

    // 0x1413d6187: mov rdi, r14
    rdi = v4273;

    // 0x1413d618a: xor rdi, rbx
    rdi = t101;

    // 0x1413d618d: imul rdi, rbx
    rdi = t102;

    // 0x1413d6191: mov rcx, rdi
    rcx = v5268;

    // 0x1413d6194: shr rcx, 0x3c
    rcx = t103;

    // 0x1413d6198: mov rsi, rdi
    rsi = v5268;

    // 0x1413d619b: shr rsi, 0x20
    rsi = t104;

    // 0x1413d619f: shr rsi, cl
    rsi = t105;

    // 0x1413d61a2: xor rsi, rdi
    rsi = t106;

    // 0x1413d61af: mov rdx, r14
    rdx = v4273;

    // 0x1413d61b2: xor rdx, rdi
    rdx = t107;

    // 0x1413d61b5: imul rdx, rdi
    rdx = t108;

    // 0x1413d61b9: mov rcx, rdx
    rcx = v5315;

    // 0x1413d61bc: shr rcx, 0x3c
    rcx = t109;

    // 0x1413d61c0: mov rax, rdx
    rax = v5315;

    // 0x1413d61c3: shr rax, 0x20
    rax = t110;

    // 0x1413d61c7: shr rax, cl
    rax = t111;

    // 0x1413d61ca: imul rsi, rbx
    rsi = t112;

    // 0x1413d61ce: xor rax, rdx
    rax = t113;

    // 0x1413d61d1: imul rax, rdi
    rax = t114;

    // 0x1413d61d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v2973;

    // 0x1413d61ea: xor rax, rsi
    rax = t115;

    // 0x1413d61fc: sete dil
    rdi = t116;

    // 0x1413d620a: mov rdx, r14
    rdx = v4273;

    // 0x1413d620d: xor rdx, rax
    rdx = t117;

    // 0x1413d6210: imul rdx, rax
    rdx = t118;

    // 0x1413d6214: mov rcx, rdx
    rcx = v5424;

    // 0x1413d6217: shr rcx, 0x3c
    rcx = t119;

    // 0x1413d621b: mov rbx, rdx
    rbx = v5424;

    // 0x1413d621e: shr rbx, 0x20
    rbx = t120;

    // 0x1413d6222: shr rbx, cl
    rbx = t121;

    // 0x1413d6228: xor rbx, rdx
    rbx = t122;

    // 0x1413d622b: imul rbx, rax
    rbx = t123;

    // 0x1413d622f: xor rbx, rsi
    rbx = t124;

    // 0x1413d6241: sete dl
    rdx = t125;

    // 0x1413d624e: mov rax, r14
    rax = v4273;

    // 0x1413d6251: mov r8, r14
    r8 = v4273;

    // 0x1413d6254: xor rax, r10
    rax = t126;

    // 0x1413d6257: imul rax, r10
    rax = t127;

    // 0x1413d625b: mov rcx, rax
    rcx = v5510;

    // 0x1413d625e: shr rcx, 0x3c
    rcx = t128;

    // 0x1413d6262: mov rbx, rax
    rbx = v5510;

    // 0x1413d6265: shr rbx, 0x20
    rbx = t129;

    // 0x1413d6269: shr rbx, cl
    rbx = t130;

    // 0x1413d6276: mov r14, qword ptr [rbp - 0x30]
    r14 = v4192;

    // 0x1413d627a: mov r12, qword ptr [rbp - 0x88]
    r12 = v4313;

    // 0x1413d6285: xor rbx, rax
    rbx = t131;

    // 0x1413d6288: imul rbx, r10
    rbx = t132;

    // 0x1413d628c: xor rbx, rsi
    rbx = t133;

    // 0x1413d629f: sete r14b
    r14 = t134;

    // 0x1413d62a3: and r14d, edx
    r14 = t135;

    // 0x1413d62b3: xor r8, rdx
    r8 = t136;

    // 0x1413d62b6: imul r8, rdx
    r8 = t137;

    // 0x1413d62ba: mov rcx, r8
    rcx = v5617;

    // 0x1413d62bd: shr rcx, 0x3c
    rcx = t138;

    // 0x1413d62c1: mov rax, r8
    rax = v5617;

    // 0x1413d62c4: shr rax, 0x20
    rax = t139;

    // 0x1413d62c8: shr rax, cl
    rax = t140;

    // 0x1413d62cb: xor rax, r8
    rax = t141;

    // 0x1413d62ce: imul rax, rdx
    rax = t142;

    // 0x1413d62d2: xor rax, rsi
    rax = t143;

    // 0x1413d62d5: add r9, rax
    r9 = t144;

    // 0x1413d62d8: sub r9, qword ptr [rbp - 0x60]
    r9 = v5664;

    // 0x1413d62dc: sub r9, r11
    r9 = v5672;

    // 0x1413d62df: sub r9, r15
    r9 = v5680;

    // 0x1413d62ec: add rcx, r9
    rcx = t145;

    // 0x1413d62ef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3050;

    // 0x1413d62f3: mov rdi, qword ptr [rbp - 8]
    rdi = v4489;

    // 0x1413d62fa: add rdi, qword ptr [rbp - 0x70]
    rdi = t146;

    // 0x1413d62fe: add rdi, qword ptr [rbp - 0x68]
    rdi = v5718;

    // 0x1413d6302: add rdi, r15
    rdi = v5726;

    // 0x1413d6313: add rdi, rsi
    rdi = t147;

    // 0x1413d6316: add rdi, rcx
    rdi = v5748;

    // 0x1413d631d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5151;

    // 0x1413d6321: mov r9, qword ptr [rbp - 0x78]
    r9 = v4972;

    // 0x1413d6325: or rcx, r9
    rcx = v5777;

    // 0x1413d632a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4623;

    // 0x1413d632e: or rsi, qword ptr [rbp - 0xa0]
    rsi = t148;

    // 0x1413d6335: setne bl
    rbx = t149;

    // 0x1413d6345: mov r15, qword ptr [rbp - 0x98]
    r15 = v4101;

    // 0x1413d6356: imul r12, r15
    r12 = v5816;

    // 0x1413d6368: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4695;

    // 0x1413d636f: imul rsi, rdx
    rsi = t150;

    // 0x1413d6373: imul rdx, r8
    rdx = t151;

    // 0x1413d6381: sub rdi, rdx
    rdi = t152;

    // 0x1413d6388: lea r9, [rdx + rdi]
    r9 = v5832;

    // 0x1413d638c: sub r13, r9
    r13 = t153;

    // 0x1413d6399: add r11, r13
    r11 = t154;

    // 0x1413d63a1: sub r8, rdx
    r8 = t155;

    // 0x1413d63a4: sub r8, rdi
    r8 = v5874;

    // 0x1413d63a7: sub rax, qword ptr [rbp - 0x20]
    rax = t156;

    // 0x1413d63b5: add rdi, rax
    rdi = t157;

    // 0x1413d63b8: and ebx, r15d
    rbx = t158;

    // 0x1413d63bb: or rbx, rcx
    rbx = v5909;

    // 0x1413d63be: sub r12, rsi
    r12 = t159;

    // 0x1413d63cb: add rdx, r12
    rdx = t160;

    // 0x1413d63d2: sub r12, rdx
    r12 = v5923;

    // 0x1413d63df: add rcx, r12
    rcx = t161;

    // 0x1413d63e2: mov rax, qword ptr [rbp - 0x28]
    rax = v5370;

    // 0x1413d63ea: sub r12, rcx
    r12 = v5945;

    // 0x1413d63ed: add r12, r10
    r12 = t162;

    // 0x1413d63f0: sub r8, r11
    r8 = v5882;

    // 0x1413d6403: or r14, rax
    r14 = v5963;

    // 0x1413d6406: mov rax, qword ptr [rbp - 0xd8]
    rax = v2914;

    // 0x1413d640d: imul rax, rbx
    rax = t163;

    // 0x1413d6411: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2933;

    // 0x1413d6418: sub r13, rax
    r13 = t164;

    // 0x1413d641b: add rax, qword ptr [rbp - 0xe8]
    rax = t165;

    // 0x1413d6422: mov r10, rax
    r10 = v6039;

    // 0x1413d642f: add rax, r10
    rax = t166;

    // 0x1413d6436: add rax, r13
    rax = v6051;

    // 0x1413d6439: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1413d6440: mov r10, qword ptr [rbp - 8]
    r10 = v5756;

    // 0x1413d645f: imul r13, r15
    r13 = v6101;

    // 0x1413d646d: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x1413d6474: mov r10, qword ptr [rbp - 0x58]
    r10 = v2794;

    // 0x1413d647f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3063;

    // 0x1413d6486: sub r10, r13
    r10 = t167;

    // 0x1413d6489: add r10, rax
    r10 = t168;

    // 0x1413d6496: add rax, r10
    rax = t169;

    // 0x1413d649d: add rax, r13
    rax = v6145;

    // 0x1413d64b2: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3089;

    // 0x1413d64b9: sub rax, r13
    rax = t170;

    // 0x1413d64c6: add r10, rax
    r10 = t171;

    // 0x1413d64cd: add r10, r13
    r10 = v6205;

    // 0x1413d64d8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3102;

    // 0x1413d64df: mov rax, qword ptr [rbp - 0xa8]
    rax = v3458;

    // 0x1413d64e9: imul r10, rbx
    r10 = t172;

    // 0x1413d64ed: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3194;

    // 0x1413d64f4: add rax, r10
    rax = t173;

    // 0x1413d64f7: sub rbx, r10
    rbx = t174;

    // 0x1413d64fe: add rbx, rax
    rbx = v6274;

    // 0x1413d6509: mov rax, qword ptr [rbp - 0x40]
    rax = v3076;

    // 0x1413d650d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3115;

    // 0x1413d6514: sub rax, r10
    rax = t175;

    // 0x1413d651b: add rax, r10
    rax = v6315;

    // 0x1413d6526: mov r10, qword ptr [rbp - 0x48]
    r10 = v3050;

    // 0x1413d652a: add r9, r10
    r9 = t176;

    // 0x1413d652d: add r9, r11
    r9 = v6350;

    // 0x1413d653a: add rax, r9
    rax = t177;

    // 0x1413d653d: add rax, r8
    rax = v6368;

    // 0x1413d6548: mov r8, qword ptr [rbp - 0x20]
    r8 = v4764;

    // 0x1413d654c: add r8, r10
    r8 = t178;

    // 0x1413d6559: add rax, r8
    rax = t179;

    // 0x1413d655c: add rax, rdi
    rax = v6407;

    // 0x1413d6567: mov rax, qword ptr [rbp - 0x10]
    rax = v6126;

    // 0x1413d656b: add rax, rsi
    rax = t180;

    // 0x1413d656e: add rax, rdx
    rax = v6436;

    // 0x1413d6571: add rax, rcx
    rax = v6444;

    // 0x1413d6574: add rax, qword ptr [rbp - 0x18]
    rax = v6452;

    // 0x1413d6578: mov rcx, rax
    rcx = v6460;

    // 0x1413d6585: add rax, rcx
    rax = t181;

    // 0x1413d6588: add rax, qword ptr [rbp - 8]
    rax = t182;

    // 0x1413d6593: pop rbp
    rbp = v2057;

    // 0x1413d596f: mov rbp, rsp
    rbp = v6501;

    // 0x1413d5979: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1413d5981: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413d598d: mov r15, qword ptr [r12 + 0x198]
    r15 = v6376;

    // 0x1413d599f: xor rax, r15
    rax = t183;

    // 0x1413d59a2: add rax, rcx
    rax = t184;

    // 0x1413d59b4: seta dl
    rdx = t185;

    // 0x1413d59b7: mov rdi, rdx
    rdi = v6574;

    // 0x1413d59c5: mov rdx, rcx
    rdx = v6589;

    // 0x1413d59c8: mov r10, rcx
    r10 = v6589;

    // 0x1413d59cb: sub rdx, rax
    rdx = t186;

    // 0x1413d59d8: add rcx, rdx
    rcx = t187;

    // 0x1413d59e5: xor rsi, r15
    rsi = t188;

    // 0x1413d59f9: sub rdx, rsi
    rdx = t189;

    // 0x1413d59fc: mov rsi, qword ptr [r12 + 8]
    rsi = v6063;

    // 0x1413d5a01: add rsi, rdx
    rsi = t190;

    // 0x1413d5a0b: add rdx, qword ptr [r12 + 0x158]
    rdx = t191;

    // 0x1413d5a1a: imul rcx, rdi
    rcx = t192;

    // 0x1413d5a2e: seta r9b
    r9 = t193;

    // 0x1413d5a3c: xor rsi, r15
    rsi = t194;

    // 0x1413d5a3f: mov rdx, r8
    rdx = v6523;

    // 0x1413d5a42: mov r11, r8
    r11 = v6523;

    // 0x1413d5a4c: mov rbx, r10
    rbx = v6593;

    // 0x1413d5a4f: add rsi, rdx
    rsi = t195;

    // 0x1413d5a5c: add rdi, rsi
    rdi = t196;

    // 0x1413d5a69: xor rsi, r15
    rsi = t197;

    // 0x1413d5a76: add r10, rsi
    r10 = t198;

    // 0x1413d5a79: imul rdi, r9
    rdi = t199;

    // 0x1413d5a7d: mov rsi, qword ptr [r12]
    rsi = v6073;

    // 0x1413d5a85: mov rsi, qword ptr [r12 + 0x30]
    rsi = v6177;

    // 0x1413d5a91: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1413d5a9d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v6229;

    // 0x1413d5aac: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6294;

    // 0x1413d5abb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6329;

    // 0x1413d5aca: lea rsi, [rax + rcx]
    rsi = t200;

    // 0x1413d5aee: xor rdi, r15
    rdi = t201;

    // 0x1413d5af1: add rdi, rdx
    rdi = t202;

    // 0x1413d5afe: add rsi, rdi
    rsi = t203;

    // 0x1413d5b0b: xor rdi, r15
    rdi = t204;

    // 0x1413d5b18: add r10, rdi
    r10 = t205;

    // 0x1413d5b29: xor rdi, r15
    rdi = t206;

    // 0x1413d5b2c: add rdi, rdx
    rdi = t207;

    // 0x1413d5b39: add r10, rdi
    r10 = t208;

    // 0x1413d5b3c: mov rdx, r11
    rdx = v6717;

    // 0x1413d5b3f: sub rdx, rax
    rdx = t209;

    // 0x1413d5b4c: xor rax, r15
    rax = t210;

    // 0x1413d5b4f: add rdx, rax
    rdx = t211;

    // 0x1413d5b52: sub rdx, rcx
    rdx = t212;

    // 0x1413d5b5f: add rax, rdx
    rax = t213;

    // 0x1413d5b66: imul rsi, r9
    rsi = t214;

    // 0x1413d5b6e: imul r10, r9
    r10 = t215;

    // 0x1413d5b72: imul rax, r9
    rax = t216;

    // 0x1413d5baa: mov rsi, rax
    rsi = v7128;

    // 0x1413d5bc8: mov rdi, rsi
    rdi = v7135;

    // 0x1413d5be4: mov r12, r8
    r12 = v6874;

    // 0x1413d5bee: mov rcx, r12
    rcx = v7218;

    // 0x1413d5bf5: mov rdx, r12
    rdx = v7218;

    // 0x1413d5c09: mov rsi, r8
    rsi = v6874;

    // 0x1413d5c13: mov rcx, rsi
    rcx = v7258;

    // 0x1413d5c1a: mov r9, rsi
    r9 = v7258;

    // 0x1413d5c4c: mov r9, r8
    r9 = v6874;

    // 0x1413d5c56: mov rcx, r9
    rcx = v7336;

    // 0x1413d5c5d: mov r12, r9
    r12 = v7336;

    // 0x1413d5c88: mov r9, r8
    r9 = v6874;

    // 0x1413d5c92: mov rcx, r9
    rcx = v7403;

    // 0x1413d5c99: mov r12, r9
    r12 = v7403;

    // 0x1413d5cc5: mov edx, r15d
    rdx = t217;

    // 0x1413d5cc8: xor edx, 0x90ec91d7
    rdx = t218;

    // 0x1413d5cd5: sub edx, edi
    rdx = t219;

    // 0x1413d5cd7: add edx, 0xc6e61fa6
    rdx = t220;

    // 0x1413d5cdd: imul edx, dword ptr [rbp - 0x18]
    rdx = t221;

    // 0x1413d5ce1: add edx, edi
    rdx = t222;

    // 0x1413d5ced: xor r12, r15
    r12 = t223;

    // 0x1413d5d08: sub r14, r12
    r14 = t224;

    // 0x1413d5d0e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6925;

    // 0x1413d5d19: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7027;

    // 0x1413d5d25: setne sil
    rsi = t225;

    // 0x1413d5db8: mov r10, rax
    r10 = v7832;

    // 0x1413d5dbb: sub rcx, r12
    rcx = t226;

    // 0x1413d5dbe: sub rcx, r14
    rcx = v7840;

    // 0x1413d5dc1: add r14, r12
    r14 = v7540;

    // 0x1413d5dc4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6574;

    // 0x1413d5dc8: imul rcx, rbx
    rcx = t227;

    // 0x1413d5dd6: mov r12, qword ptr [rbp - 0x38]
    r12 = v6538;

    // 0x1413d5dda: xor rax, r12
    rax = t228;

    // 0x1413d5ddd: sub rax, r14
    rax = t229;

    // 0x1413d5de0: sub rax, rcx
    rax = t230;

    // 0x1413d5ded: add rsi, rax
    rsi = t231;

    // 0x1413d5df0: add r14, qword ptr [rbp - 8]
    r14 = t232;

    // 0x1413d5df4: add r14, rcx
    r14 = t233;

    // 0x1413d5df7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6704;

    // 0x1413d5dfb: imul rsi, rdi
    rsi = t234;

    // 0x1413d5dff: add r14, rsi
    r14 = t235;

    // 0x1413d5e10: xor rcx, r12
    rcx = t236;

    // 0x1413d5e1d: xor rsi, r12
    rsi = t237;

    // 0x1413d5e20: sub rsi, rcx
    rsi = t238;

    // 0x1413d5e2d: add rax, rsi
    rax = t239;

    // 0x1413d5e30: add rcx, qword ptr [rbp - 0x58]
    rcx = t240;

    // 0x1413d5e3e: add rsi, rcx
    rsi = t241;

    // 0x1413d5e41: mov r9, rsi
    r9 = v7994;

    // 0x1413d5e44: imul rax, rdi
    rax = t242;

    // 0x1413d5e52: mov r14, qword ptr [rbp - 0x40]
    r14 = v6807;

    // 0x1413d5e56: mov r8, r14
    r8 = v8010;

    // 0x1413d5e59: xor r8, rdi
    r8 = t243;

    // 0x1413d5e5c: imul r8, rdi
    r8 = t244;

    // 0x1413d5e60: mov rcx, r8
    rcx = v8021;

    // 0x1413d5e63: shr rcx, 0x3c
    rcx = t245;

    // 0x1413d5e67: mov rsi, r8
    rsi = v8021;

    // 0x1413d5e6a: shr rsi, 0x20
    rsi = t246;

    // 0x1413d5e6e: shr rsi, cl
    rsi = t247;

    // 0x1413d5e71: add r9, rax
    r9 = t248;

    // 0x1413d5e7b: xor rsi, r8
    rsi = t249;

    // 0x1413d5e7e: imul rsi, rdi
    rsi = t250;

    // 0x1413d5e8c: mov r8, r14
    r8 = v8010;

    // 0x1413d5e8f: xor r8, rdi
    r8 = t251;

    // 0x1413d5e92: imul r8, rdi
    r8 = t252;

    // 0x1413d5e96: mov rcx, r8
    rcx = v8091;

    // 0x1413d5e99: shr rcx, 0x3c
    rcx = t253;

    // 0x1413d5e9d: mov rax, r8
    rax = v8091;

    // 0x1413d5ea0: shr rax, 0x20
    rax = t254;

    // 0x1413d5ea4: shr rax, cl
    rax = t255;

    // 0x1413d5ea7: xor rax, r8
    rax = t256;

    // 0x1413d5eaa: imul rax, rdi
    rax = t257;

    // 0x1413d5eae: xor rsi, rax
    rsi = t258;

    // 0x1413d5ebb: xor r8, rsi
    r8 = t259;

    // 0x1413d5ec8: mov rdi, r14
    rdi = v8010;

    // 0x1413d5ecb: xor rdi, rsi
    rdi = t260;

    // 0x1413d5ece: imul rdi, rsi
    rdi = t261;

    // 0x1413d5ed2: mov rcx, rdi
    rcx = v8158;

    // 0x1413d5ed5: shr rcx, 0x3c
    rcx = t262;

    // 0x1413d5ed9: mov r9, rdi
    r9 = v8158;

    // 0x1413d5edc: shr r9, 0x20
    r9 = t263;

    // 0x1413d5ee0: shr r9, cl
    r9 = t264;

    // 0x1413d5ee3: xor r9, rdi
    r9 = t265;

    // 0x1413d5ee6: imul r9, rsi
    r9 = t266;

    // 0x1413d5eea: xor r9, rax
    r9 = t267;

    // 0x1413d5ef7: xor rdi, r9
    rdi = t268;

    // 0x1413d5f14: mov r15, r10
    r15 = v7838;

    // 0x1413d5f20: or rdi, r8
    rdi = t269;

    // 0x1413d5f2a: sete sil
    rsi = t270;

    // 0x1413d5f38: mov r9, r14
    r9 = v8010;

    // 0x1413d5f3b: xor r9, rdi
    r9 = t271;

    // 0x1413d5f3e: imul r9, rdi
    r9 = t272;

    // 0x1413d5f42: mov rcx, r9
    rcx = v8292;

    // 0x1413d5f45: shr rcx, 0x3c
    rcx = t273;

    // 0x1413d5f49: mov r10, r9
    r10 = v8292;

    // 0x1413d5f4c: shr r10, 0x20
    r10 = t274;

    // 0x1413d5f50: shr r10, cl
    r10 = t275;

    // 0x1413d5f5d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6859;

    // 0x1413d5f61: add r8, rcx
    r8 = t276;

    // 0x1413d5f64: xor r10, r9
    r10 = t277;

    // 0x1413d5f67: imul r10, rdi
    r10 = t278;

    // 0x1413d5f6b: xor r10, rax
    r10 = t279;

    // 0x1413d5f7a: xor rdi, r10
    rdi = t280;

    // 0x1413d5f81: sete cl
    rcx = t281;

    // 0x1413d5f84: mov r13, rcx
    r13 = v8378;

    // 0x1413d5f91: mov r9, r14
    r9 = v8010;

    // 0x1413d5f94: xor r9, rdi
    r9 = t282;

    // 0x1413d5f97: imul r9, rdi
    r9 = t283;

    // 0x1413d5f9b: mov rcx, r9
    rcx = v8393;

    // 0x1413d5f9e: shr rcx, 0x3c
    rcx = t284;

    // 0x1413d5fa2: mov r10, r9
    r10 = v8393;

    // 0x1413d5fa5: shr r10, 0x20
    r10 = t285;

    // 0x1413d5fa9: shr r10, cl
    r10 = t286;

    // 0x1413d5fac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7046;

    // 0x1413d5fb4: and r13d, esi
    r13 = t287;

    // 0x1413d5fbe: xor r10, r9
    r10 = t288;

    // 0x1413d5fc1: imul r10, rdi
    r10 = t289;

    // 0x1413d5fcf: mov rdi, r14
    rdi = v8010;

    // 0x1413d5fd2: xor rdi, rsi
    rdi = t290;

    // 0x1413d5fd5: imul rdi, rsi
    rdi = t291;

    // 0x1413d5fd9: mov rcx, rdi
    rcx = v8472;

    // 0x1413d5fdc: shr rcx, 0x3c
    rcx = t292;

    // 0x1413d5fe0: mov rdx, rdi
    rdx = v8472;

    // 0x1413d5fe3: shr rdx, 0x20
    rdx = t293;

    // 0x1413d5fe7: shr rdx, cl
    rdx = t294;

    // 0x1413d5fea: xor r10, rax
    r10 = t295;

    // 0x1413d5ff1: xor rdx, rdi
    rdx = t296;

    // 0x1413d5ff4: imul rdx, rsi
    rdx = t297;

    // 0x1413d6002: mov rsi, r14
    rsi = v8010;

    // 0x1413d6005: xor rsi, rax
    rsi = t298;

    // 0x1413d6008: imul rsi, rax
    rsi = t299;

    // 0x1413d600c: mov rcx, rsi
    rcx = v8541;

    // 0x1413d600f: shr rcx, 0x3c
    rcx = t300;

    // 0x1413d6013: mov rdi, rsi
    rdi = v8541;

    // 0x1413d6016: shr rdi, 0x20
    rdi = t301;

    // 0x1413d601a: shr rdi, cl
    rdi = t302;

    // 0x1413d601d: xor rdi, rsi
    rdi = t303;

    // 0x1413d6020: imul rdi, rax
    rdi = t304;

    // 0x1413d6024: xor rdi, rdx
    rdi = t305;

    // 0x1413d6031: xor rax, rdi
    rax = t306;

    // 0x1413d603e: mov rdi, r14
    rdi = v8010;

    // 0x1413d6041: xor rdi, rsi
    rdi = t307;

    // 0x1413d6044: imul rdi, rsi
    rdi = t308;

    // 0x1413d6048: mov rcx, rdi
    rcx = v8608;

    // 0x1413d604b: shr rcx, 0x3c
    rcx = t309;

    // 0x1413d604f: mov r8, rdi
    r8 = v8608;

    // 0x1413d6052: shr r8, 0x20
    r8 = t310;

    // 0x1413d6056: shr r8, cl
    r8 = t311;

    // 0x1413d6059: xor r8, rdi
    r8 = t312;

    // 0x1413d605c: imul r8, rsi
    r8 = t313;

    // 0x1413d6060: xor r8, rdx
    r8 = t314;

    // 0x1413d606d: xor rcx, r8
    rcx = t315;

    // 0x1413d607a: mov r9, r15
    r9 = v8241;

    // 0x1413d608b: add r8, r10
    r8 = t316;

    // 0x1413d608e: add r8, r9
    r8 = v8674;

    // 0x1413d6091: imul r8, r13
    r8 = t317;

    // 0x1413d6099: mov edi, r12d
    rdi = t318;

    // 0x1413d609c: mov rsi, rbx
    rsi = v7864;

    // 0x1413d609f: and edi, esi
    rdi = t319;

    // 0x1413d60a5: sub r9, r8
    r9 = t320;

    // 0x1413d60b2: add r8, r9
    r8 = t321;

    // 0x1413d60b5: imul r8, rdi
    r8 = t322;

    // 0x1413d60b9: mov r11, r8
    r11 = v8747;

    // 0x1413d60bc: or rcx, rax
    rcx = t323;

    // 0x1413d60bf: sete al
    rax = t324;

    // 0x1413d60cc: mov r8, r14
    r8 = v8010;

    // 0x1413d60cf: xor r8, rdi
    r8 = t325;

    // 0x1413d60d2: imul r8, rdi
    r8 = t326;

    // 0x1413d60d6: mov rcx, r8
    rcx = v8773;

    // 0x1413d60d9: shr rcx, 0x3c
    rcx = t327;

    // 0x1413d60dd: mov r10, r8
    r10 = v8773;

    // 0x1413d60e0: shr r10, 0x20
    r10 = t328;

    // 0x1413d60e4: shr r10, cl
    r10 = t329;

    // 0x1413d60e7: xor r10, r8
    r10 = t330;

    // 0x1413d60ea: imul r10, rdi
    r10 = t331;

    // 0x1413d60ee: and sil, al
    rsi = t332;

    // 0x1413d60f1: xor r10, rdx
    r10 = t333;

    // 0x1413d6103: sete cl
    rcx = t334;

    // 0x1413d6106: mov r8, rcx
    r8 = v8844;

    // 0x1413d6113: mov rdi, r14
    rdi = v8010;

    // 0x1413d6116: xor rdi, rax
    rdi = t335;

    // 0x1413d6119: imul rdi, rax
    rdi = t336;

    // 0x1413d611d: mov rcx, rdi
    rcx = v8859;

    // 0x1413d6120: shr rcx, 0x3c
    rcx = t337;

    // 0x1413d6124: mov r13, rdi
    r13 = v8859;

    // 0x1413d6127: shr r13, 0x20
    r13 = t338;

    // 0x1413d612b: shr r13, cl
    r13 = t339;

    // 0x1413d612e: movzx ecx, sil
    rcx = t340;

    // 0x1413d6132: and r8d, ecx
    r8 = t341;

    // 0x1413d6139: xor r13, rdi
    r13 = t342;

    // 0x1413d613c: imul r13, rax
    r13 = t343;

    // 0x1413d6140: xor r13, rdx
    r13 = t344;

    // 0x1413d6143: lea rax, [r9 + r13]
    rax = t345;

    // 0x1413d6147: mov rcx, r11
    rcx = v8751;

    // 0x1413d614e: sub rax, r11
    rax = t346;

    // 0x1413d615b: add r11, rax
    r11 = t347;

    // 0x1413d615e: imul r11, r8
    r11 = t348;

    // 0x1413d6162: lea rdx, [rcx + r11]
    rdx = t349;

    // 0x1413d616a: mov rax, r9
    rax = v8729;

    // 0x1413d616d: sub rax, rdx
    rax = t350;

    // 0x1413d617a: add r15, rax
    r15 = t351;

    // 0x1413d6187: mov rdi, r14
    rdi = v8010;

    // 0x1413d618a: xor rdi, rbx
    rdi = t352;

    // 0x1413d618d: imul rdi, rbx
    rdi = t353;

    // 0x1413d6191: mov rcx, rdi
    rcx = v9010;

    // 0x1413d6194: shr rcx, 0x3c
    rcx = t354;

    // 0x1413d6198: mov rsi, rdi
    rsi = v9010;

    // 0x1413d619b: shr rsi, 0x20
    rsi = t355;

    // 0x1413d619f: shr rsi, cl
    rsi = t356;

    // 0x1413d61a2: xor rsi, rdi
    rsi = t357;

    // 0x1413d61af: mov rdx, r14
    rdx = v8010;

    // 0x1413d61b2: xor rdx, rdi
    rdx = t358;

    // 0x1413d61b5: imul rdx, rdi
    rdx = t359;

    // 0x1413d61b9: mov rcx, rdx
    rcx = v9057;

    // 0x1413d61bc: shr rcx, 0x3c
    rcx = t360;

    // 0x1413d61c0: mov rax, rdx
    rax = v9057;

    // 0x1413d61c3: shr rax, 0x20
    rax = t361;

    // 0x1413d61c7: shr rax, cl
    rax = t362;

    // 0x1413d61ca: imul rsi, rbx
    rsi = t363;

    // 0x1413d61ce: xor rax, rdx
    rax = t364;

    // 0x1413d61d1: imul rax, rdi
    rax = t365;

    // 0x1413d61d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6704;

    // 0x1413d61d9: mov ecx, r8d
    rcx = t366;

    // 0x1413d61dc: and cl, r12b
    rcx = t367;

    // 0x1413d61df: movzx ecx, cl
    rcx = t368;

    // 0x1413d61e6: imul r15, rcx
    r15 = t369;

    // 0x1413d61ea: xor rax, rsi
    rax = t370;

    // 0x1413d61fc: sete dil
    rdi = t371;

    // 0x1413d620a: mov rdx, r14
    rdx = v8010;

    // 0x1413d620d: xor rdx, rax
    rdx = t372;

    // 0x1413d6210: imul rdx, rax
    rdx = t373;

    // 0x1413d6214: mov rcx, rdx
    rcx = v9169;

    // 0x1413d6217: shr rcx, 0x3c
    rcx = t374;

    // 0x1413d621b: mov rbx, rdx
    rbx = v9169;

    // 0x1413d621e: shr rbx, 0x20
    rbx = t375;

    // 0x1413d6222: shr rbx, cl
    rbx = t376;

    // 0x1413d6225: and edi, r8d
    rdi = t377;

    // 0x1413d6228: xor rbx, rdx
    rbx = t378;

    // 0x1413d622b: imul rbx, rax
    rbx = t379;

    // 0x1413d622f: xor rbx, rsi
    rbx = t380;

    // 0x1413d6241: sete dl
    rdx = t381;

    // 0x1413d624e: mov rax, r14
    rax = v8010;

    // 0x1413d6251: mov r8, r14
    r8 = v8010;

    // 0x1413d6254: xor rax, r10
    rax = t382;

    // 0x1413d6257: imul rax, r10
    rax = t383;

    // 0x1413d625b: mov rcx, rax
    rcx = v9256;

    // 0x1413d625e: shr rcx, 0x3c
    rcx = t384;

    // 0x1413d6262: mov rbx, rax
    rbx = v9256;

    // 0x1413d6265: shr rbx, 0x20
    rbx = t385;

    // 0x1413d6269: shr rbx, cl
    rbx = t386;

    // 0x1413d6276: mov r14, qword ptr [rbp - 0x30]
    r14 = v7929;

    // 0x1413d627a: mov r12, qword ptr [rbp - 0x88]
    r12 = v8050;

    // 0x1413d6285: xor rbx, rax
    rbx = t387;

    // 0x1413d6288: imul rbx, r10
    rbx = t388;

    // 0x1413d628c: xor rbx, rsi
    rbx = t389;

    // 0x1413d629f: sete r14b
    r14 = t390;

    // 0x1413d62a3: and r14d, edx
    r14 = t391;

    // 0x1413d62a6: and r14d, edi
    r14 = t392;

    // 0x1413d62b3: xor r8, rdx
    r8 = t393;

    // 0x1413d62b6: imul r8, rdx
    r8 = t394;

    // 0x1413d62ba: mov rcx, r8
    rcx = v9364;

    // 0x1413d62bd: shr rcx, 0x3c
    rcx = t395;

    // 0x1413d62c1: mov rax, r8
    rax = v9364;

    // 0x1413d62c4: shr rax, 0x20
    rax = t396;

    // 0x1413d62c8: shr rax, cl
    rax = t397;

    // 0x1413d62cb: xor rax, r8
    rax = t398;

    // 0x1413d62ce: imul rax, rdx
    rax = t399;

    // 0x1413d62d2: xor rax, rsi
    rax = t400;

    // 0x1413d62d5: add r9, rax
    r9 = t401;

    // 0x1413d62d8: sub r9, qword ptr [rbp - 0x60]
    r9 = t402;

    // 0x1413d62dc: sub r9, r11
    r9 = t403;

    // 0x1413d62df: sub r9, r15
    r9 = t404;

    // 0x1413d62ec: add rcx, r9
    rcx = t405;

    // 0x1413d62ef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6781;

    // 0x1413d62f3: mov rdi, qword ptr [rbp - 8]
    rdi = v8226;

    // 0x1413d62f7: add rdi, rdx
    rdi = v9453;

    // 0x1413d62fa: add rdi, qword ptr [rbp - 0x70]
    rdi = t406;

    // 0x1413d62fe: add rdi, qword ptr [rbp - 0x68]
    rdi = t407;

    // 0x1413d6302: add rdi, r15
    rdi = t408;

    // 0x1413d6305: imul rcx, r14
    rcx = t409;

    // 0x1413d6313: add rdi, rsi
    rdi = t410;

    // 0x1413d6316: add rdi, rcx
    rdi = t411;

    // 0x1413d631d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8893;

    // 0x1413d6321: mov r9, qword ptr [rbp - 0x78]
    r9 = v8711;

    // 0x1413d6325: or rcx, r9
    rcx = t412;

    // 0x1413d632a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8360;

    // 0x1413d632e: or rsi, qword ptr [rbp - 0xa0]
    rsi = t413;

    // 0x1413d6335: setne bl
    rbx = t414;

    // 0x1413d6342: sub r8, rdx
    r8 = t415;

    // 0x1413d6345: mov r15, qword ptr [rbp - 0x98]
    r15 = v7838;

    // 0x1413d6364: lea rsi, [r12 + r10]
    rsi = v9569;

    // 0x1413d6368: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8432;

    // 0x1413d636f: imul rsi, rdx
    rsi = t416;

    // 0x1413d6373: imul rdx, r8
    rdx = t417;

    // 0x1413d6381: sub rdi, rdx
    rdi = t418;

    // 0x1413d6384: imul rdi, r9
    rdi = t419;

    // 0x1413d6388: lea r9, [rdx + rdi]
    r9 = t420;

    // 0x1413d638c: sub r13, r9
    r13 = t421;

    // 0x1413d6399: add r11, r13
    r11 = t422;

    // 0x1413d639c: imul r11, qword ptr [rbp - 0x10]
    r11 = t423;

    // 0x1413d63a1: sub r8, rdx
    r8 = t424;

    // 0x1413d63a4: sub r8, rdi
    r8 = t425;

    // 0x1413d63a7: sub rax, qword ptr [rbp - 0x20]
    rax = t426;

    // 0x1413d63b5: add rdi, rax
    rdi = t427;

    // 0x1413d63bb: or rbx, rcx
    rbx = v9526;

    // 0x1413d63be: sub r12, rsi
    r12 = t428;

    // 0x1413d63cb: add rdx, r12
    rdx = t429;

    // 0x1413d63ce: imul rdx, rcx
    rdx = t430;

    // 0x1413d63d2: sub r12, rdx
    r12 = t431;

    // 0x1413d63df: add rcx, r12
    rcx = t432;

    // 0x1413d63e2: mov rax, qword ptr [rbp - 0x28]
    rax = v9115;

    // 0x1413d63e6: imul rcx, rax
    rcx = t433;

    // 0x1413d63ea: sub r12, rcx
    r12 = t434;

    // 0x1413d63ed: add r12, r10
    r12 = t435;

    // 0x1413d63f0: sub r8, r11
    r8 = t436;

    // 0x1413d63f3: imul r8, r14
    r8 = t437;

    // 0x1413d63f7: imul rdi, r14
    rdi = t438;

    // 0x1413d63fb: imul r12, r14
    r12 = t439;

    // 0x1413d6403: or r14, rax
    r14 = t440;

    // 0x1413d6406: mov rax, qword ptr [rbp - 0xd8]
    rax = v6645;

    // 0x1413d640d: imul rax, rbx
    rax = t441;

    // 0x1413d6411: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6664;

    // 0x1413d6418: sub r13, rax
    r13 = t442;

    // 0x1413d641b: add rax, qword ptr [rbp - 0xe8]
    rax = t443;

    // 0x1413d6422: mov r10, rax
    r10 = v9785;

    // 0x1413d642f: add rax, r10
    rax = t444;

    // 0x1413d6432: imul r13, r14
    r13 = t445;

    // 0x1413d6436: add rax, r13
    rax = t446;

    // 0x1413d6439: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6071;

    // 0x1413d6440: mov r10, qword ptr [rbp - 8]
    r10 = v9503;

    // 0x1413d646d: mov r15, qword ptr [rbp - 0x38]
    r15 = v6538;

    // 0x1413d6471: xor rax, r15
    rax = t447;

    // 0x1413d6474: mov r10, qword ptr [rbp - 0x58]
    r10 = v6525;

    // 0x1413d6478: add r13, r10
    r13 = v9870;

    // 0x1413d647f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6794;

    // 0x1413d6486: sub r10, r13
    r10 = t448;

    // 0x1413d6489: add r10, rax
    r10 = t449;

    // 0x1413d6496: add rax, r10
    rax = t450;

    // 0x1413d6499: imul rax, r14
    rax = t451;

    // 0x1413d649d: add rax, r13
    rax = t452;

    // 0x1413d64af: xor rax, r15
    rax = t453;

    // 0x1413d64b2: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6820;

    // 0x1413d64b9: sub rax, r13
    rax = t454;

    // 0x1413d64c6: add r10, rax
    r10 = t455;

    // 0x1413d64c9: imul r10, r14
    r10 = t456;

    // 0x1413d64cd: add r10, r13
    r10 = t457;

    // 0x1413d64d8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6833;

    // 0x1413d64df: mov rax, qword ptr [rbp - 0xa8]
    rax = v7189;

    // 0x1413d64e6: sub r10, rax
    r10 = t458;

    // 0x1413d64e9: imul r10, rbx
    r10 = t459;

    // 0x1413d64ed: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6925;

    // 0x1413d64f1: sub rbx, rax
    rbx = t460;

    // 0x1413d64f4: add rax, r10
    rax = t461;

    // 0x1413d64f7: sub rbx, r10
    rbx = t462;

    // 0x1413d64fa: imul rbx, r14
    rbx = t463;

    // 0x1413d64fe: add rbx, rax
    rbx = t464;

    // 0x1413d6509: mov rax, qword ptr [rbp - 0x40]
    rax = v6807;

    // 0x1413d650d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6846;

    // 0x1413d6514: sub rax, r10
    rax = t465;

    // 0x1413d6517: imul rax, r14
    rax = t466;

    // 0x1413d651b: add rax, r10
    rax = t467;

    // 0x1413d6526: mov r10, qword ptr [rbp - 0x48]
    r10 = v6781;

    // 0x1413d652a: add r9, r10
    r9 = t468;

    // 0x1413d652d: add r9, r11
    r9 = t469;

    // 0x1413d653a: add rax, r9
    rax = t470;

    // 0x1413d653d: add rax, r8
    rax = t471;

    // 0x1413d6548: mov r8, qword ptr [rbp - 0x20]
    r8 = v8501;

    // 0x1413d654c: add r8, r10
    r8 = t472;

    // 0x1413d6559: add rax, r8
    rax = t473;

    // 0x1413d655c: add rax, rdi
    rax = t474;

    // 0x1413d6567: mov rax, qword ptr [rbp - 0x10]
    rax = v9872;

    // 0x1413d656b: add rax, rsi
    rax = t475;

    // 0x1413d656e: add rax, rdx
    rax = t476;

    // 0x1413d6571: add rax, rcx
    rax = t477;

    // 0x1413d6574: add rax, qword ptr [rbp - 0x18]
    rax = t478;

    // 0x1413d6578: mov rcx, rax
    rcx = v10206;

    // 0x1413d6585: add rax, rcx
    rax = t479;

    // 0x1413d6588: add rax, qword ptr [rbp - 8]
    rax = t480;

    // 0x1413d6593: pop rbp
    rbp = v6496;

    // 0x1403a1193: mov rsp, r12
    rsp = v9817;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9809;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9923;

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
    r9 = v9975;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10040;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10075;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v10290;

    // 0x1401c07ec: mov rsi, r8
    rsi = v10266;

    // 0x1401c07f4: mov r15, rcx
    r15 = v10260;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t222;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6769;

    // 0x1401c0824: mov r8, rbx
    r8 = v10461;

    // 0x1401c0827: imul r8, rdx
    r8 = t481;

    // 0x1401c082b: mov r13, r8
    r13 = v10471;

    // 0x1401c082e: shr r13, 0x20
    r13 = t482;

    // 0x1401c0832: mov rcx, r8
    rcx = v10471;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t483;

    // 0x1401c0839: shr r13, cl
    r13 = t484;

    // 0x1401c083c: xor r13, r8
    r13 = t485;

    // 0x1401c083f: imul r13, rdx
    r13 = t486;

    // 0x1401c0843: xor r13, rbx
    r13 = t487;

    // 0x1401c0850: imul rcx, r13
    rcx = t488;

    // 0x1401c085e: xor r14, rcx
    r14 = t489;

    // 0x1401c0861: imul r14, rax
    r14 = t490;

    // 0x1401c086f: imul rax, r13
    rax = t491;

    // 0x1401c087a: neg rax
    rax = t492;

    // 0x1401c088b: imul rax, r13
    rax = t493;

    // 0x1401c0896: neg rax
    rax = t494;

    // 0x1401c08a7: imul rax, r13
    rax = t495;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t496;

    // 0x1401c08b8: xor rbp, rax
    rbp = t497;

    // 0x1401c08bb: mov r9, rcx
    r9 = v10553;

    // 0x1401c08c5: imul r12, r13
    r12 = t498;

    // 0x1401c08d0: sub rax, r12
    rax = t499;

    // 0x1401c08d3: mov r8, rbp
    r8 = v10588;

    // 0x14014ff78: mov rsi, r8
    rsi = v10625;

    // 0x14014ff7b: mov rax, rcx
    rax = v10604;

    // 0x14014ff88: mov r10, rsi
    r10 = v10695;

    // 0x14014ff8b: imul r10, r8
    r10 = t500;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10703;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t501;

    // 0x14014ff96: mov rcx, r10
    rcx = v10703;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t502;

    // 0x14014ff9d: shr rbx, cl
    rbx = t503;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10571;

    // 0x14014ffa3: xor rbx, r10
    rbx = t504;

    // 0x14014ffa6: imul rbx, r8
    rbx = t505;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t506;

    // 0x14014ffb1: or rax, r9
    rax = v10597;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t507;

    // 0x14014ffc9: neg rcx
    rcx = t508;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t509;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t510;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t511;

    // 0x14014fff8: imul rdx, rbx
    rdx = t512;

    // 0x140150003: sub r9, rdx
    r9 = t513;

    // 0x140150006: mov rdx, rax
    rdx = v10759;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v10822;

    // 0x140097d94: mov rax, rcx
    rax = v10799;

    // 0x140097da1: mov r10, rcx
    r10 = v10799;

    // 0x140097da4: imul r10, rdx
    r10 = t514;

    // 0x140097da8: mov rsi, r10
    rsi = v10880;

    // 0x140097dab: shr rsi, 0x20
    rsi = t515;

    // 0x140097daf: mov rcx, r10
    rcx = v10880;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t516;

    // 0x140097db6: shr rsi, cl
    rsi = t517;

    // 0x140097db9: xor rsi, r10
    rsi = t518;

    // 0x140097dbc: imul rsi, rdx
    rsi = t519;

    // 0x140097dc0: xor rsi, rax
    rsi = t520;

    // 0x140097dcd: imul rax, rsi
    rax = t521;

    // 0x140097ddb: xor rcx, rax
    rcx = t522;

    // 0x140097de8: imul rax, rsi
    rax = t523;

    // 0x140097df6: xor r11, rax
    r11 = t524;

    // 0x140097e03: imul rax, rsi
    rax = t525;

    // 0x140097e11: xor rsi, rax
    rsi = t526;

    // 0x140097e14: mov r10, rcx
    r10 = v10935;

    // 0x140097e1c: mov rax, r10
    rax = v10972;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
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
    *(uint8_t*)0x7fff001fee77 = t534;
    *(uint8_t*)0x7fff001fee76 = t535;
    *(uint8_t*)0x7fff001fee75 = t536;
    *(uint8_t*)0x7fff001fee74 = t537;
    *(uint8_t*)0x7fff001fee73 = t538;
    *(uint8_t*)0x7fff001fee72 = t539;
    *(uint8_t*)0x7fff001fee71 = t540;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t541;
    *(uint8_t*)0x7fff001fee96 = t542;
    *(uint8_t*)0x7fff001fee95 = t543;
    *(uint8_t*)0x7fff001fee94 = t544;
    *(uint8_t*)0x7fff001fee93 = t545;
    *(uint8_t*)0x7fff001fee92 = t546;
    *(uint8_t*)0x7fff001fee91 = t547;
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
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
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
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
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
    *(uint8_t*)0x7fff001fef2f = t562;
    *(uint8_t*)0x7fff001fef2e = t563;
    *(uint8_t*)0x7fff001fef2d = t564;
    *(uint8_t*)0x7fff001fef2c = t565;
    *(uint8_t*)0x7fff001fef2b = t566;
    *(uint8_t*)0x7fff001fef2a = t567;
    *(uint8_t*)0x7fff001fef29 = t568;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t569;
    *(uint8_t*)0x7fff001fef3e = t570;
    *(uint8_t*)0x7fff001fef3d = t571;
    *(uint8_t*)0x7fff001fef3c = t572;
    *(uint8_t*)0x7fff001fef3b = t573;
    *(uint8_t*)0x7fff001fef3a = t574;
    *(uint8_t*)0x7fff001fef39 = t575;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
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
    *(uint8_t*)0x7fff001fef67 = t583;
    *(uint8_t*)0x7fff001fef66 = t584;
    *(uint8_t*)0x7fff001fef65 = t585;
    *(uint8_t*)0x7fff001fef64 = t586;
    *(uint8_t*)0x7fff001fef63 = t587;
    *(uint8_t*)0x7fff001fef62 = t588;
    *(uint8_t*)0x7fff001fef61 = t589;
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
    *(uint8_t*)0x7fff001fef97 = t590;
    *(uint8_t*)0x7fff001fef96 = t591;
    *(uint8_t*)0x7fff001fef95 = t592;
    *(uint8_t*)0x7fff001fef94 = t593;
    *(uint8_t*)0x7fff001fef93 = t594;
    *(uint8_t*)0x7fff001fef92 = t595;
    *(uint8_t*)0x7fff001fef91 = t596;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t597;
    *(uint8_t*)0x7fff001fef9e = t598;
    *(uint8_t*)0x7fff001fef9d = t599;
    *(uint8_t*)0x7fff001fef9c = t600;
    *(uint8_t*)0x7fff001fef9b = t601;
    *(uint8_t*)0x7fff001fef9a = t602;
    *(uint8_t*)0x7fff001fef99 = t603;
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
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042f590: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f58bdf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f58bf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413d596e: push rbp
    *(uint8_t*)0x7fff001fee37 = t583;
    *(uint8_t*)0x7fff001fee36 = t584;
    *(uint8_t*)0x7fff001fee35 = t585;
    *(uint8_t*)0x7fff001fee34 = t586;
    *(uint8_t*)0x7fff001fee33 = t587;
    *(uint8_t*)0x7fff001fee32 = t588;
    *(uint8_t*)0x7fff001fee31 = t589;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413d5989: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1413d59b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xee65828c90490a82;

    // 0x1413d59ba: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2843;

    // 0x1413d59e8: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2884;

    // 0x1413d5a04: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t611;
    *(uint8_t*)0x7fff001fed5e = t612;
    *(uint8_t*)0x7fff001fed5d = t613;
    *(uint8_t*)0x7fff001fed5c = t614;
    *(uint8_t*)0x7fff001fed5b = t615;
    *(uint8_t*)0x7fff001fed5a = t616;
    *(uint8_t*)0x7fff001fed59 = t617;
    *(uint64_t*)0x7fff001fed58 = v2914;

    // 0x1413d5a13: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t618;
    *(uint8_t*)0x7fff001fed66 = t619;
    *(uint8_t*)0x7fff001fed65 = t620;
    *(uint8_t*)0x7fff001fed64 = t621;
    *(uint8_t*)0x7fff001fed63 = t622;
    *(uint8_t*)0x7fff001fed62 = t623;
    *(uint8_t*)0x7fff001fed61 = t624;
    *(uint64_t*)0x7fff001fed60 = v2933;

    // 0x1413d5a2b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xcbee7d9cb7967832;

    // 0x1413d5a45: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1413d5a81: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3050;

    // 0x1413d5a8a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t625;
    *(uint8_t*)0x7fff001fed7e = t626;
    *(uint8_t*)0x7fff001fed7d = t627;
    *(uint8_t*)0x7fff001fed7c = t628;
    *(uint8_t*)0x7fff001fed7b = t629;
    *(uint8_t*)0x7fff001fed7a = t630;
    *(uint8_t*)0x7fff001fed79 = t631;
    *(uint64_t*)0x7fff001fed78 = v3063;

    // 0x1413d5a99: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t632;
    *(uint8_t*)0x7fff001fedf6 = t633;
    *(uint8_t*)0x7fff001fedf5 = t634;
    *(uint8_t*)0x7fff001fedf4 = t635;
    *(uint8_t*)0x7fff001fedf3 = t636;
    *(uint8_t*)0x7fff001fedf2 = t637;
    *(uint8_t*)0x7fff001fedf1 = t638;
    *(uint64_t*)0x7fff001fedf0 = v3076;

    // 0x1413d5aa5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v3089;

    // 0x1413d5ab4: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3102;

    // 0x1413d5ac3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t646;
    *(uint8_t*)0x7fff001fed56 = t647;
    *(uint8_t*)0x7fff001fed55 = t648;
    *(uint8_t*)0x7fff001fed54 = t649;
    *(uint8_t*)0x7fff001fed53 = t650;
    *(uint8_t*)0x7fff001fed52 = t651;
    *(uint8_t*)0x7fff001fed51 = t652;
    *(uint64_t*)0x7fff001fed50 = v3115;

    // 0x1413d5ace: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3128;

    // 0x1413d5ae0: mov qword ptr [rdi + rbx], r10
    *(uint64_t*)0x7fff001fed40 = v3038;

    // 0x1413d5b1b: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3194;

    // 0x1413d5b62: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2973;

    // 0x1413d5b6a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3296;

    // 0x1413d5b76: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3315;

    // 0x1413d5b99: cmp cx, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413d5bb6: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5bdd: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1413d5cc1: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1413d5cce: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3458;

    // 0x1413d5d1d: mov qword ptr [rdi + r13], rsi
    *(uint64_t*)0x7fff001fed40 = v3845;

    // 0x1413d5d21: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001fed47 = 0x6a;
    *(uint8_t*)0x7fff001fed46 = 0x5c;
    *(uint8_t*)0x7fff001fed45 = 0x1f;
    *(uint8_t*)0x7fff001fed44 = 0xcb;
    *(uint8_t*)0x7fff001fed43 = 0x2c;
    *(uint8_t*)0x7fff001fed42 = 0x45;
    *(uint8_t*)0x7fff001fed41 = 0x61;
    *(uint64_t*)0x7fff001fed40 = v3845;

    // 0x1413d5d32: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d58: cmp r15w, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d67: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d74: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5e02: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4192;

    // 0x1413d5e74: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4313;

    // 0x1413d5f10: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4489;

    // 0x1413d5f17: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v4101;

    // 0x1413d5f23: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t653;
    *(uint8_t*)0x7fff001fed96 = t654;
    *(uint8_t*)0x7fff001fed95 = t655;
    *(uint8_t*)0x7fff001fed94 = t656;
    *(uint8_t*)0x7fff001fed93 = t657;
    *(uint8_t*)0x7fff001fed92 = t658;
    *(uint8_t*)0x7fff001fed91 = t659;
    *(uint64_t*)0x7fff001fed90 = v4524;

    // 0x1413d5f7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t660;
    *(uint8_t*)0x7fff001fedb6 = t661;
    *(uint8_t*)0x7fff001fedb5 = t662;
    *(uint8_t*)0x7fff001fedb4 = t663;
    *(uint8_t*)0x7fff001fedb3 = t664;
    *(uint8_t*)0x7fff001fedb2 = t665;
    *(uint8_t*)0x7fff001fedb1 = t666;
    *(uint64_t*)0x7fff001fedb0 = v4623;

    // 0x1413d5fb0: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x140331f87 = 0x0;
    *(uint8_t*)0x140331f86 = 0x0;
    *(uint8_t*)0x140331f85 = 0x0;
    *(uint8_t*)0x140331f84 = 0x1;
    *(uint32_t*)0x140331f84 = 0x1;

    // 0x1413d5fb4: and r13d, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1413d5fb7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t668;
    *(uint8_t*)0x7fff001feda6 = t669;
    *(uint8_t*)0x7fff001feda5 = t670;
    *(uint8_t*)0x7fff001feda4 = t671;
    *(uint8_t*)0x7fff001feda3 = t672;
    *(uint8_t*)0x7fff001feda2 = t673;
    *(uint8_t*)0x7fff001feda1 = t674;
    *(uint64_t*)0x7fff001feda0 = v4695;

    // 0x1413d5fed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t675;
    *(uint8_t*)0x7fff001fee16 = t676;
    *(uint8_t*)0x7fff001fee15 = t677;
    *(uint8_t*)0x7fff001fee14 = t678;
    *(uint8_t*)0x7fff001fee13 = t679;
    *(uint8_t*)0x7fff001fee12 = t680;
    *(uint8_t*)0x7fff001fee11 = t681;
    *(uint64_t*)0x7fff001fee10 = v4764;

    // 0x1413d6095: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t682;
    *(uint8_t*)0x7fff001fedc6 = t683;
    *(uint8_t*)0x7fff001fedc5 = t684;
    *(uint8_t*)0x7fff001fedc4 = t685;
    *(uint8_t*)0x7fff001fedc3 = t686;
    *(uint8_t*)0x7fff001fedc2 = t687;
    *(uint8_t*)0x7fff001fedc1 = t688;
    *(uint64_t*)0x7fff001fedc0 = v4953;

    // 0x1413d60a1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4972;

    // 0x1413d6100: cmp r10, rax
    *(bytes<0>*)<sym> = t689;

    // 0x1413d6135: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5151;

    // 0x1413d614a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v5012;

    // 0x1413d6166: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5224;

    // 0x1413d61e2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5370;

    // 0x1413d61f9: cmp rax, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x1413d623e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x1413d6281: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5543;

    // 0x1413d629c: cmp rbx, rax
    *(bytes<0>*)<sym> = t692;

    // 0x1413d62a3: and r14d, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1413d6319: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t694;
    *(uint8_t*)0x7fff001fee2e = t695;
    *(uint8_t*)0x7fff001fee2d = t696;
    *(uint8_t*)0x7fff001fee2c = t697;
    *(uint8_t*)0x7fff001fee2b = t698;
    *(uint8_t*)0x7fff001fee2a = t699;
    *(uint8_t*)0x7fff001fee29 = t700;
    *(uint64_t*)0x7fff001fee28 = v5756;

    // 0x1413d63b8: and ebx, r15d
    *(bytes<0>*)<sym> = t701;

    // 0x1413d63ff: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6001;

    // 0x1413d6444: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t702;
    *(uint8_t*)0x7fff001fee46 = t703;
    *(uint8_t*)0x7fff001fee45 = t704;
    *(uint8_t*)0x7fff001fee44 = t705;
    *(uint8_t*)0x7fff001fee43 = t706;
    *(uint8_t*)0x7fff001fee42 = t707;
    *(uint8_t*)0x7fff001fee41 = t708;
    *(uint64_t*)0x7fff001fee40 = v6073;

    // 0x1413d6448: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t709;
    *(uint8_t*)0x7fff001fee4e = t710;
    *(uint8_t*)0x7fff001fee4d = t711;
    *(uint8_t*)0x7fff001fee4c = t712;
    *(uint8_t*)0x7fff001fee4b = t713;
    *(uint8_t*)0x7fff001fee4a = t714;
    *(uint8_t*)0x7fff001fee49 = t715;
    *(uint64_t*)0x7fff001fee48 = v6063;

    // 0x1413d647b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6126;

    // 0x1413d64a0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t716;
    *(uint8_t*)0x7fff001fee76 = t717;
    *(uint8_t*)0x7fff001fee75 = t718;
    *(uint8_t*)0x7fff001fee74 = t719;
    *(uint8_t*)0x7fff001fee73 = t720;
    *(uint8_t*)0x7fff001fee72 = t721;
    *(uint8_t*)0x7fff001fee71 = t722;
    *(uint64_t*)0x7fff001fee70 = v6177;

    // 0x1413d64d0: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v6229;

    // 0x1413d6501: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v6294;

    // 0x1413d651e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v6329;

    // 0x1413d6540: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint8_t*)0x7fff001fefdb = t748;
    *(uint8_t*)0x7fff001fefda = t749;
    *(uint8_t*)0x7fff001fefd9 = t750;
    *(uint64_t*)0x7fff001fefd8 = v6376;

    // 0x1413d655f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v6415;

    // 0x1413d596e: push rbp
    *(uint8_t*)0x7fff001fee37 = t758;
    *(uint8_t*)0x7fff001fee36 = t759;
    *(uint8_t*)0x7fff001fee35 = t760;
    *(uint8_t*)0x7fff001fee34 = t761;
    *(uint8_t*)0x7fff001fee33 = t762;
    *(uint8_t*)0x7fff001fee32 = t763;
    *(uint8_t*)0x7fff001fee31 = t764;
    *(uint64_t*)0x7fff001fee30 = v6496;

    // 0x1413d5989: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v6525;

    // 0x1413d59b1: cmp r15, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x1413d59ba: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6574;

    // 0x1413d59e8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t766;
    *(uint8_t*)0x7fff001fed4e = t767;
    *(uint8_t*)0x7fff001fed4d = t768;
    *(uint8_t*)0x7fff001fed4c = t769;
    *(uint8_t*)0x7fff001fed4b = t770;
    *(uint8_t*)0x7fff001fed4a = t771;
    *(uint8_t*)0x7fff001fed49 = t772;
    *(uint64_t*)0x7fff001fed48 = v6615;

    // 0x1413d5a04: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t773;
    *(uint8_t*)0x7fff001fed5e = t774;
    *(uint8_t*)0x7fff001fed5d = t775;
    *(uint8_t*)0x7fff001fed5c = t776;
    *(uint8_t*)0x7fff001fed5b = t777;
    *(uint8_t*)0x7fff001fed5a = t778;
    *(uint8_t*)0x7fff001fed59 = t779;
    *(uint64_t*)0x7fff001fed58 = v6645;

    // 0x1413d5a13: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t780;
    *(uint8_t*)0x7fff001fed66 = t781;
    *(uint8_t*)0x7fff001fed65 = t782;
    *(uint8_t*)0x7fff001fed64 = t783;
    *(uint8_t*)0x7fff001fed63 = t784;
    *(uint8_t*)0x7fff001fed62 = t785;
    *(uint8_t*)0x7fff001fed61 = t786;
    *(uint64_t*)0x7fff001fed60 = v6664;

    // 0x1413d5a2b: cmp r15, rdx
    *(bytes<0>*)<sym> = t787;

    // 0x1413d5a45: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6523;

    // 0x1413d5a81: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t788;
    *(uint8_t*)0x7fff001fedee = t789;
    *(uint8_t*)0x7fff001feded = t790;
    *(uint8_t*)0x7fff001fedec = t791;
    *(uint8_t*)0x7fff001fedeb = t792;
    *(uint8_t*)0x7fff001fedea = t793;
    *(uint8_t*)0x7fff001fede9 = t794;
    *(uint64_t*)0x7fff001fede8 = v6781;

    // 0x1413d5a8a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t795;
    *(uint8_t*)0x7fff001fed7e = t796;
    *(uint8_t*)0x7fff001fed7d = t797;
    *(uint8_t*)0x7fff001fed7c = t798;
    *(uint8_t*)0x7fff001fed7b = t799;
    *(uint8_t*)0x7fff001fed7a = t800;
    *(uint8_t*)0x7fff001fed79 = t801;
    *(uint64_t*)0x7fff001fed78 = v6794;

    // 0x1413d5a99: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t802;
    *(uint8_t*)0x7fff001fedf6 = t803;
    *(uint8_t*)0x7fff001fedf5 = t804;
    *(uint8_t*)0x7fff001fedf4 = t805;
    *(uint8_t*)0x7fff001fedf3 = t806;
    *(uint8_t*)0x7fff001fedf2 = t807;
    *(uint8_t*)0x7fff001fedf1 = t808;
    *(uint64_t*)0x7fff001fedf0 = v6807;

    // 0x1413d5aa5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t809;
    *(uint8_t*)0x7fff001fed76 = t810;
    *(uint8_t*)0x7fff001fed75 = t811;
    *(uint8_t*)0x7fff001fed74 = t812;
    *(uint8_t*)0x7fff001fed73 = t813;
    *(uint8_t*)0x7fff001fed72 = t814;
    *(uint8_t*)0x7fff001fed71 = t815;
    *(uint64_t*)0x7fff001fed70 = v6820;

    // 0x1413d5ab4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t816;
    *(uint8_t*)0x7fff001fed6e = t817;
    *(uint8_t*)0x7fff001fed6d = t818;
    *(uint8_t*)0x7fff001fed6c = t819;
    *(uint8_t*)0x7fff001fed6b = t820;
    *(uint8_t*)0x7fff001fed6a = t821;
    *(uint8_t*)0x7fff001fed69 = t822;
    *(uint64_t*)0x7fff001fed68 = v6833;

    // 0x1413d5ac3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t823;
    *(uint8_t*)0x7fff001fed56 = t824;
    *(uint8_t*)0x7fff001fed55 = t825;
    *(uint8_t*)0x7fff001fed54 = t826;
    *(uint8_t*)0x7fff001fed53 = t827;
    *(uint8_t*)0x7fff001fed52 = t828;
    *(uint8_t*)0x7fff001fed51 = t829;
    *(uint64_t*)0x7fff001fed50 = v6846;

    // 0x1413d5ace: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t830;
    *(uint8_t*)0x7fff001fee16 = t831;
    *(uint8_t*)0x7fff001fee15 = t832;
    *(uint8_t*)0x7fff001fee14 = t833;
    *(uint8_t*)0x7fff001fee13 = t834;
    *(uint8_t*)0x7fff001fee12 = t835;
    *(uint8_t*)0x7fff001fee11 = t836;
    *(uint64_t*)0x7fff001fee10 = v6859;

    // 0x1413d5ae0: mov qword ptr [rdi + rbx], r10
    *(uint8_t*)0x7fff001ff03f = t837;
    *(uint8_t*)0x7fff001ff03e = t838;
    *(uint8_t*)0x7fff001ff03d = t839;
    *(uint8_t*)0x7fff001ff03c = t840;
    *(uint8_t*)0x7fff001ff03b = t841;
    *(uint8_t*)0x7fff001ff03a = t842;
    *(uint8_t*)0x7fff001ff039 = t843;
    *(uint64_t*)0x7fff001ff038 = v6769;

    // 0x1413d5b1b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t844;
    *(uint8_t*)0x7fff001fede6 = t845;
    *(uint8_t*)0x7fff001fede5 = t846;
    *(uint8_t*)0x7fff001fede4 = t847;
    *(uint8_t*)0x7fff001fede3 = t848;
    *(uint8_t*)0x7fff001fede2 = t849;
    *(uint8_t*)0x7fff001fede1 = t850;
    *(uint64_t*)0x7fff001fede0 = v6925;

    // 0x1413d5b62: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6704;

    // 0x1413d5b6a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t851;
    *(uint8_t*)0x7fff001fee06 = t852;
    *(uint8_t*)0x7fff001fee05 = t853;
    *(uint8_t*)0x7fff001fee04 = t854;
    *(uint8_t*)0x7fff001fee03 = t855;
    *(uint8_t*)0x7fff001fee02 = t856;
    *(uint8_t*)0x7fff001fee01 = t857;
    *(uint64_t*)0x7fff001fee00 = v7027;

    // 0x1413d5b76: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t858;
    *(uint8_t*)0x7fff001fee26 = t859;
    *(uint8_t*)0x7fff001fee25 = t860;
    *(uint8_t*)0x7fff001fee24 = t861;
    *(uint8_t*)0x7fff001fee23 = t862;
    *(uint8_t*)0x7fff001fee22 = t863;
    *(uint8_t*)0x7fff001fee21 = t864;
    *(uint64_t*)0x7fff001fee20 = v7046;

    // 0x1413d5b99: cmp cx, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413d5bb6: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5bdd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6071;

    // 0x1413d5cc1: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t865;
    *(uint8_t*)0x7fff001fedfe = t866;
    *(uint8_t*)0x7fff001fedfd = t867;
    *(uint8_t*)0x7fff001fedfc = t868;
    *(uint8_t*)0x7fff001fedfb = t869;
    *(uint8_t*)0x7fff001fedfa = t870;
    *(uint8_t*)0x7fff001fedf9 = t871;
    *(uint64_t*)0x7fff001fedf8 = v6538;

    // 0x1413d5cc5: mov edx, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x1413d5cc8: xor edx, 0x90ec91d7
    *(bytes<0>*)<sym> = t873;

    // 0x1413d5cce: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x2c;
    *(uint8_t*)0x7fff001fed8a = 0x45;
    *(uint8_t*)0x7fff001fed89 = 0x61;
    *(uint64_t*)0x7fff001fed88 = v7189;

    // 0x1413d5cd5: sub edx, edi
    *(bytes<0>*)<sym> = t874;

    // 0x1413d5cd7: add edx, 0xc6e61fa6
    *(bytes<0>*)<sym> = t875;

    // 0x1413d5cdd: imul edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t876;

    // 0x1413d5ce1: add edx, edi
    *(bytes<0>*)<sym> = t877;

    // 0x1413d5d1d: mov qword ptr [rdi + r13], rsi
    *(uint8_t*)0x7fff001ff02f = t878;
    *(uint8_t*)0x7fff001ff02e = t879;
    *(uint8_t*)0x7fff001ff02d = t880;
    *(uint8_t*)0x7fff001ff02c = t881;
    *(uint8_t*)0x7fff001ff02b = t882;
    *(uint8_t*)0x7fff001ff02a = t883;
    *(uint8_t*)0x7fff001ff029 = t884;
    *(uint64_t*)0x7fff001ff028 = v7582;

    // 0x1413d5d21: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001ff037 = t878;
    *(uint8_t*)0x7fff001ff036 = t879;
    *(uint8_t*)0x7fff001ff035 = t880;
    *(uint8_t*)0x7fff001ff034 = t881;
    *(uint8_t*)0x7fff001ff033 = t882;
    *(uint8_t*)0x7fff001ff032 = t883;
    *(uint8_t*)0x7fff001ff031 = t884;
    *(uint64_t*)0x7fff001ff030 = v7582;

    // 0x1413d5d32: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x1ee4;

    // 0x1413d5d58: cmp r15w, 2
    *(bytes<0>*)<sym> = 0x1ee4;

    // 0x1413d5d67: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x1dd4;

    // 0x1413d5d74: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1dd4;

    // 0x1413d5e02: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t885;
    *(uint8_t*)0x7fff001fee06 = t886;
    *(uint8_t*)0x7fff001fee05 = t887;
    *(uint8_t*)0x7fff001fee04 = t888;
    *(uint8_t*)0x7fff001fee03 = t889;
    *(uint8_t*)0x7fff001fee02 = t890;
    *(uint8_t*)0x7fff001fee01 = t891;
    *(uint64_t*)0x7fff001fee00 = v7929;

    // 0x1413d5e74: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t892;
    *(uint8_t*)0x7fff001fedae = t893;
    *(uint8_t*)0x7fff001fedad = t894;
    *(uint8_t*)0x7fff001fedac = t895;
    *(uint8_t*)0x7fff001fedab = t896;
    *(uint8_t*)0x7fff001fedaa = t897;
    *(uint8_t*)0x7fff001feda9 = t898;
    *(uint64_t*)0x7fff001feda8 = v8050;

    // 0x1413d5f10: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8226;

    // 0x1413d5f17: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7838;

    // 0x1413d5f23: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t899;
    *(uint8_t*)0x7fff001fed96 = t900;
    *(uint8_t*)0x7fff001fed95 = t901;
    *(uint8_t*)0x7fff001fed94 = t902;
    *(uint8_t*)0x7fff001fed93 = t903;
    *(uint8_t*)0x7fff001fed92 = t904;
    *(uint8_t*)0x7fff001fed91 = t905;
    *(uint64_t*)0x7fff001fed90 = v8261;

    // 0x1413d5f7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t906;
    *(uint8_t*)0x7fff001fedb6 = t907;
    *(uint8_t*)0x7fff001fedb5 = t908;
    *(uint8_t*)0x7fff001fedb4 = t909;
    *(uint8_t*)0x7fff001fedb3 = t910;
    *(uint8_t*)0x7fff001fedb2 = t911;
    *(uint8_t*)0x7fff001fedb1 = t912;
    *(uint64_t*)0x7fff001fedb0 = v8360;

    // 0x1413d5fb0: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001ff023 = t913;
    *(uint8_t*)0x7fff001ff022 = t914;
    *(uint8_t*)0x7fff001ff021 = t915;
    *(uint8_t*)0x7fff001ff020 = t916;
    *(uint32_t*)0x7fff001ff020 = v7529;

    // 0x1413d5fb4: and r13d, esi
    *(bytes<0>*)<sym> = t917;

    // 0x1413d5fb7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t918;
    *(uint8_t*)0x7fff001feda6 = t919;
    *(uint8_t*)0x7fff001feda5 = t920;
    *(uint8_t*)0x7fff001feda4 = t921;
    *(uint8_t*)0x7fff001feda3 = t922;
    *(uint8_t*)0x7fff001feda2 = t923;
    *(uint8_t*)0x7fff001feda1 = t924;
    *(uint64_t*)0x7fff001feda0 = v8432;

    // 0x1413d5fed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t925;
    *(uint8_t*)0x7fff001fee16 = t926;
    *(uint8_t*)0x7fff001fee15 = t927;
    *(uint8_t*)0x7fff001fee14 = t928;
    *(uint8_t*)0x7fff001fee13 = t929;
    *(uint8_t*)0x7fff001fee12 = t930;
    *(uint8_t*)0x7fff001fee11 = t931;
    *(uint64_t*)0x7fff001fee10 = v8501;

    // 0x1413d6095: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t932;
    *(uint8_t*)0x7fff001fedc6 = t933;
    *(uint8_t*)0x7fff001fedc5 = t934;
    *(uint8_t*)0x7fff001fedc4 = t935;
    *(uint8_t*)0x7fff001fedc3 = t936;
    *(uint8_t*)0x7fff001fedc2 = t937;
    *(uint8_t*)0x7fff001fedc1 = t938;
    *(uint64_t*)0x7fff001fedc0 = v8690;

    // 0x1413d6099: mov edi, r12d
    *(bytes<0>*)<sym> = t939;

    // 0x1413d609f: and edi, esi
    *(bytes<0>*)<sym> = t940;

    // 0x1413d60a1: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t941;
    *(uint8_t*)0x7fff001fedbe = t942;
    *(uint8_t*)0x7fff001fedbd = t943;
    *(uint8_t*)0x7fff001fedbc = t944;
    *(uint8_t*)0x7fff001fedbb = t945;
    *(uint8_t*)0x7fff001fedba = t946;
    *(uint8_t*)0x7fff001fedb9 = t947;
    *(uint64_t*)0x7fff001fedb8 = v8711;

    // 0x1413d6100: cmp r10, rax
    *(bytes<0>*)<sym> = t948;

    // 0x1413d612e: movzx ecx, sil
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x1413d6132: and r8d, ecx
    *(bytes<0>*)<sym> = t951;

    // 0x1413d6135: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t952;
    *(uint8_t*)0x7fff001fee26 = t953;
    *(uint8_t*)0x7fff001fee25 = t954;
    *(uint8_t*)0x7fff001fee24 = t955;
    *(uint8_t*)0x7fff001fee23 = t956;
    *(uint8_t*)0x7fff001fee22 = t957;
    *(uint8_t*)0x7fff001fee21 = t958;
    *(uint64_t*)0x7fff001fee20 = v8893;

    // 0x1413d614a: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t959;
    *(uint8_t*)0x7fff001fedd6 = t960;
    *(uint8_t*)0x7fff001fedd5 = t961;
    *(uint8_t*)0x7fff001fedd4 = t962;
    *(uint8_t*)0x7fff001fedd3 = t963;
    *(uint8_t*)0x7fff001fedd2 = t964;
    *(uint8_t*)0x7fff001fedd1 = t965;
    *(uint64_t*)0x7fff001fedd0 = v8751;

    // 0x1413d6166: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t966;
    *(uint8_t*)0x7fff001fedce = t967;
    *(uint8_t*)0x7fff001fedcd = t968;
    *(uint8_t*)0x7fff001fedcc = t969;
    *(uint8_t*)0x7fff001fedcb = t970;
    *(uint8_t*)0x7fff001fedca = t971;
    *(uint8_t*)0x7fff001fedc9 = t972;
    *(uint64_t*)0x7fff001fedc8 = v8966;

    // 0x1413d61d9: mov ecx, r8d
    *(bytes<0>*)<sym> = t973;

    // 0x1413d61df: movzx ecx, cl
    *(bytes<0>*)<sym> = t974;
    *(bytes<0>*)<sym> = t975;

    // 0x1413d61e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t976;
    *(uint8_t*)0x7fff001fee0e = t977;
    *(uint8_t*)0x7fff001fee0d = t978;
    *(uint8_t*)0x7fff001fee0c = t979;
    *(uint8_t*)0x7fff001fee0b = t980;
    *(uint8_t*)0x7fff001fee0a = t981;
    *(uint8_t*)0x7fff001fee09 = t982;
    *(uint64_t*)0x7fff001fee08 = v9115;

    // 0x1413d61f9: cmp rax, rcx
    *(bytes<0>*)<sym> = t983;

    // 0x1413d6225: and edi, r8d
    *(bytes<0>*)<sym> = t984;

    // 0x1413d623e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t985;

    // 0x1413d6281: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = t986;
    *(uint8_t*)0x7fff001ff00e = t987;
    *(uint8_t*)0x7fff001ff00d = t988;
    *(uint8_t*)0x7fff001ff00c = t989;
    *(uint8_t*)0x7fff001ff00b = t990;
    *(uint8_t*)0x7fff001ff00a = t991;
    *(uint8_t*)0x7fff001ff009 = t992;
    *(uint64_t*)0x7fff001ff008 = v9289;

    // 0x1413d629c: cmp rbx, rax
    *(bytes<0>*)<sym> = t993;

    // 0x1413d62a3: and r14d, edx
    *(bytes<0>*)<sym> = t994;

    // 0x1413d62a6: and r14d, edi
    *(bytes<0>*)<sym> = t995;

    // 0x1413d6319: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t996;
    *(uint8_t*)0x7fff001fee2e = t997;
    *(uint8_t*)0x7fff001fee2d = t998;
    *(uint8_t*)0x7fff001fee2c = t999;
    *(uint8_t*)0x7fff001fee2b = t1000;
    *(uint8_t*)0x7fff001fee2a = t1001;
    *(uint8_t*)0x7fff001fee29 = t1002;
    *(uint64_t*)0x7fff001fee28 = v9503;

    // 0x1413d63ff: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t1003;
    *(uint8_t*)0x7fff001fee1e = t1004;
    *(uint8_t*)0x7fff001fee1d = t1005;
    *(uint8_t*)0x7fff001fee1c = t1006;
    *(uint8_t*)0x7fff001fee1b = t1007;
    *(uint8_t*)0x7fff001fee1a = t1008;
    *(uint8_t*)0x7fff001fee19 = t1009;
    *(uint64_t*)0x7fff001fee18 = v9747;

    // 0x1413d6444: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t1010;
    *(uint8_t*)0x7fff001fee46 = t1011;
    *(uint8_t*)0x7fff001fee45 = t1012;
    *(uint8_t*)0x7fff001fee44 = t1013;
    *(uint8_t*)0x7fff001fee43 = t1014;
    *(uint8_t*)0x7fff001fee42 = t1015;
    *(uint8_t*)0x7fff001fee41 = t1016;
    *(uint64_t*)0x7fff001fee40 = v9819;

    // 0x1413d6448: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1017;
    *(uint8_t*)0x7fff001fee4e = t1018;
    *(uint8_t*)0x7fff001fee4d = t1019;
    *(uint8_t*)0x7fff001fee4c = t1020;
    *(uint8_t*)0x7fff001fee4b = t1021;
    *(uint8_t*)0x7fff001fee4a = t1022;
    *(uint8_t*)0x7fff001fee49 = t1023;
    *(uint64_t*)0x7fff001fee48 = v9809;

    // 0x1413d647b: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v9872;

    // 0x1413d64a0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1024;
    *(uint8_t*)0x7fff001fee76 = t1025;
    *(uint8_t*)0x7fff001fee75 = t1026;
    *(uint8_t*)0x7fff001fee74 = t1027;
    *(uint8_t*)0x7fff001fee73 = t1028;
    *(uint8_t*)0x7fff001fee72 = t1029;
    *(uint8_t*)0x7fff001fee71 = t1030;
    *(uint64_t*)0x7fff001fee70 = v9923;

    // 0x1413d64d0: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t1031;
    *(uint8_t*)0x7fff001fef2e = t1032;
    *(uint8_t*)0x7fff001fef2d = t1033;
    *(uint8_t*)0x7fff001fef2c = t1034;
    *(uint8_t*)0x7fff001fef2b = t1035;
    *(uint8_t*)0x7fff001fef2a = t1036;
    *(uint8_t*)0x7fff001fef29 = t1037;
    *(uint64_t*)0x7fff001fef28 = v9975;

    // 0x1413d6501: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t1038;
    *(uint8_t*)0x7fff001fef36 = t1039;
    *(uint8_t*)0x7fff001fef35 = t1040;
    *(uint8_t*)0x7fff001fef34 = t1041;
    *(uint8_t*)0x7fff001fef33 = t1042;
    *(uint8_t*)0x7fff001fef32 = t1043;
    *(uint8_t*)0x7fff001fef31 = t1044;
    *(uint64_t*)0x7fff001fef30 = v10040;

    // 0x1413d651e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1045;
    *(uint8_t*)0x7fff001fefb6 = t1046;
    *(uint8_t*)0x7fff001fefb5 = t1047;
    *(uint8_t*)0x7fff001fefb4 = t1048;
    *(uint8_t*)0x7fff001fefb3 = t1049;
    *(uint8_t*)0x7fff001fefb2 = t1050;
    *(uint8_t*)0x7fff001fefb1 = t1051;
    *(uint64_t*)0x7fff001fefb0 = v10075;

    // 0x1413d6540: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1052;
    *(uint8_t*)0x7fff001fefde = t1053;
    *(uint8_t*)0x7fff001fefdd = t1054;
    *(uint8_t*)0x7fff001fefdc = t1055;
    *(uint8_t*)0x7fff001fefdb = t1056;
    *(uint8_t*)0x7fff001fefda = t1057;
    *(uint8_t*)0x7fff001fefd9 = t1058;
    *(uint64_t*)0x7fff001fefd8 = v10122;

    // 0x1413d655f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1059;
    *(uint8_t*)0x7fff001fefe6 = t1060;
    *(uint8_t*)0x7fff001fefe5 = t1061;
    *(uint8_t*)0x7fff001fefe4 = t1062;
    *(uint8_t*)0x7fff001fefe3 = t1063;
    *(uint8_t*)0x7fff001fefe2 = t1064;
    *(uint8_t*)0x7fff001fefe1 = t1065;
    *(uint64_t*)0x7fff001fefe0 = v10161;

    // 0x1403a1196: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403a119b;

    // 0x1403a11a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403a11a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t1066;
    *(uint8_t*)0x7fff001feff6 = t1067;
    *(uint8_t*)0x7fff001feff5 = t1068;
    *(uint8_t*)0x7fff001feff4 = t1069;
    *(uint8_t*)0x7fff001feff3 = t1070;
    *(uint8_t*)0x7fff001feff2 = t1071;
    *(uint8_t*)0x7fff001feff1 = t1072;
    *(uint64_t*)0x7fff001feff0 = v10296;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t1073;
    *(uint8_t*)0x7fff001fefee = t1074;
    *(uint8_t*)0x7fff001fefed = t1075;
    *(uint8_t*)0x7fff001fefec = t1076;
    *(uint8_t*)0x7fff001fefeb = t1077;
    *(uint8_t*)0x7fff001fefea = t1078;
    *(uint8_t*)0x7fff001fefe9 = t1079;
    *(uint64_t*)0x7fff001fefe8 = v10272;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t1080;
    *(uint8_t*)0x7fff001fefe6 = t1081;
    *(uint8_t*)0x7fff001fefe5 = t1082;
    *(uint8_t*)0x7fff001fefe4 = t1083;
    *(uint8_t*)0x7fff001fefe3 = t1084;
    *(uint8_t*)0x7fff001fefe2 = t1085;
    *(uint8_t*)0x7fff001fefe1 = t1086;
    *(uint64_t*)0x7fff001fefe0 = v10294;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10270;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1087;
    *(uint8_t*)0x7fff001fefd6 = t1088;
    *(uint8_t*)0x7fff001fefd5 = t1089;
    *(uint8_t*)0x7fff001fefd4 = t1090;
    *(uint8_t*)0x7fff001fefd3 = t1091;
    *(uint8_t*)0x7fff001fefd2 = t1092;
    *(uint8_t*)0x7fff001fefd1 = t1093;
    *(uint64_t*)0x7fff001fefd0 = v10280;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t1094;
    *(uint8_t*)0x7fff001fefce = t1095;
    *(uint8_t*)0x7fff001fefcd = t1096;
    *(uint8_t*)0x7fff001fefcc = t1097;
    *(uint8_t*)0x7fff001fefcb = t1098;
    *(uint8_t*)0x7fff001fefca = t1099;
    *(uint8_t*)0x7fff001fefc9 = t1100;
    *(uint64_t*)0x7fff001fefc8 = v10312;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1101;
    *(uint8_t*)0x7fff001fefc6 = t1102;
    *(uint8_t*)0x7fff001fefc5 = t1103;
    *(uint8_t*)0x7fff001fefc4 = t1104;
    *(uint8_t*)0x7fff001fefc3 = t1105;
    *(uint8_t*)0x7fff001fefc2 = t1106;
    *(uint8_t*)0x7fff001fefc1 = t1107;
    *(uint64_t*)0x7fff001fefc0 = v10302;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t1108;
    *(uint8_t*)0x7fff001fefbe = t1109;
    *(uint8_t*)0x7fff001fefbd = t1110;
    *(uint8_t*)0x7fff001fefbc = t1111;
    *(uint8_t*)0x7fff001fefbb = t1112;
    *(uint8_t*)0x7fff001fefba = t1113;
    *(uint8_t*)0x7fff001fefb9 = t1114;
    *(uint64_t*)0x7fff001fefb8 = v10310;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t1115;
    *(uint8_t*)0x7fff001fef16 = t1116;
    *(uint8_t*)0x7fff001fef15 = t1117;
    *(uint8_t*)0x7fff001fef14 = t1118;
    *(uint8_t*)0x7fff001fef13 = t1119;
    *(uint8_t*)0x7fff001fef12 = t1120;
    *(uint8_t*)0x7fff001fef11 = t1121;
    *(uint64_t*)0x7fff001fef10 = v10316;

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
    *(uint8_t*)0x7fff001feed7 = t1122;
    *(uint8_t*)0x7fff001feed6 = t1123;
    *(uint8_t*)0x7fff001feed5 = t1124;
    *(uint8_t*)0x7fff001feed4 = t1125;
    *(uint8_t*)0x7fff001feed3 = t1126;
    *(uint8_t*)0x7fff001feed2 = t1127;
    *(uint8_t*)0x7fff001feed1 = t1128;
    *(uint64_t*)0x7fff001feed0 = v10533;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t1129;
    *(uint8_t*)0x7fff001feece = t1130;
    *(uint8_t*)0x7fff001feecd = t1131;
    *(uint8_t*)0x7fff001feecc = t1132;
    *(uint8_t*)0x7fff001feecb = t1133;
    *(uint8_t*)0x7fff001feeca = t1134;
    *(uint8_t*)0x7fff001feec9 = t1135;
    *(uint64_t*)0x7fff001feec8 = v10444;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t1136;
    *(uint8_t*)0x7fff001feec6 = t1137;
    *(uint8_t*)0x7fff001feec5 = t1138;
    *(uint8_t*)0x7fff001feec4 = t1139;
    *(uint8_t*)0x7fff001feec3 = t1140;
    *(uint8_t*)0x7fff001feec2 = t1141;
    *(uint8_t*)0x7fff001feec1 = t1142;
    *(uint64_t*)0x7fff001feec0 = v10442;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t1143;
    *(uint8_t*)0x7fff001feebe = t1144;
    *(uint8_t*)0x7fff001feebd = t1145;
    *(uint8_t*)0x7fff001feebc = t1146;
    *(uint8_t*)0x7fff001feebb = t1147;
    *(uint8_t*)0x7fff001feeba = t1148;
    *(uint8_t*)0x7fff001feeb9 = t1149;
    *(uint64_t*)0x7fff001feeb8 = v10461;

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
    *(uint8_t*)0x7fff001fee87 = t1150;
    *(uint8_t*)0x7fff001fee86 = t1151;
    *(uint8_t*)0x7fff001fee85 = t1152;
    *(uint8_t*)0x7fff001fee84 = t1153;
    *(uint8_t*)0x7fff001fee83 = t1154;
    *(uint8_t*)0x7fff001fee82 = t1155;
    *(uint8_t*)0x7fff001fee81 = t1156;
    *(uint64_t*)0x7fff001fee80 = v10695;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10732;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t1157;
    *(uint8_t*)0x7fff001fee76 = t1158;
    *(uint8_t*)0x7fff001fee75 = t1159;
    *(uint8_t*)0x7fff001fee74 = t1160;
    *(uint8_t*)0x7fff001fee73 = t1161;
    *(uint8_t*)0x7fff001fee72 = t1162;
    *(uint8_t*)0x7fff001fee71 = t1163;
    *(uint64_t*)0x7fff001fee70 = v10745;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1164;
```
