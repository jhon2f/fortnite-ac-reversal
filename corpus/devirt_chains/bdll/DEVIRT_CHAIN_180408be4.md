# Devirtualized pseudocode — chain bdll_180408be4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408be4` |
| seed | `0xd52f6658152af751` |
| insns_emulated | `4000` |
| expected_insns | `1543` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf74c582c874d4738` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1480 |
| raw mem_writes | 6284 |
| stmts after lifting | 3142 |
| constant-only writes before fold | 1429 |
| constant-only writes after fold  | 1429 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 889 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.17 |

## Final register state (meta.final_regs)

```
   rax = 0x5c5897c6460dd94c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf74c582c874d473a
```

## CSE common sub-expressions

```
    t1 = (v3518 - v3391)
    t2 = (v3551 ^ v3549)
    t3 = (v3553 * v3549)
    t4 = (v3564 >> 0x3c)
    t5 = (v3573 >> 0x20)
    t6 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
    t7 = (v3591 ^ v3589)
    t8 = (v3593 * v3589)
    t9 = (v3604 >> 0x3c)
   t10 = (v3613 >> 0x20)
   t11 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
   t12 = (v3582 ^ v3560)
   t13 = (v3629 * v3549)
   t14 = (v3622 ^ v3600)
   t15 = (v3640 * v3589)
   t16 = (v3653 ^ v3651)
   t17 = (v3655 * v3651)
   t18 = (v3666 >> 0x3c)
   t19 = (v3675 >> 0x20)
   t20 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t21 = (v3684 ^ v3662)
   t22 = (v3691 * v3651)
   t23 = (v3698 ^ v3636)
   t24 = (v3711 ^ v3709)
   t25 = (v3713 * v3709)
   t26 = (v3724 >> 0x3c)
   t27 = (v3733 >> 0x20)
   t28 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t29 = (v3749 ^ v3702)
   t30 = (v3742 ^ v3720)
   t31 = (v3758 * v3709)
   t32 = (v3765 ^ v3636)
   t33 = (v3776 ^ v3769)
   t34 = (v3647 ^ v3636)
   t35 = (v3818 + v3800)
   t36 = (v3778 | v3751)
   t37 = concat(0x0, ((v3840 == 1) ? 0x1 : 0x0))
   t38 = (v2820 ^ v3844)
   t39 = (v3846 * v3844)
   t40 = (v3857 >> 0x3c)
   t41 = (v3866 >> 0x20)
   t42 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t43 = (v3875 ^ v3853)
   t44 = (v3882 * v3844)
   t45 = (v3889 ^ v3636)
   t46 = concat(0x0, ((v3908 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3914)
   t48 = (v3820 * v3922)
   t49 = (v4163 - v4126)
   t50 = (v4173 + v4126)
   t51 = (v4345 - v4352)
   t52 = (v4368 + v4360)
   t53 = (v4386 ^ v4382)
   t54 = (v4388 * v4382)
   t55 = (v4399 >> 0x3c)
   t56 = (v4408 >> 0x20)
   t57 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t58 = (v4424 - v4352)
   t59 = (v4417 ^ v4395)
   t60 = (v4442 * v4382)
   t61 = (v4455 ^ v4453)
   t62 = (v4457 * v4453)
   t63 = (v4468 >> 0x3c)
   t64 = (v4477 >> 0x20)
   t65 = (v4479 >> (zext<64>(extract<7:0>(v4470)) & 0x3f))
   t66 = (v4486 ^ v4464)
   t67 = (v4493 * v4453)
   t68 = (v4449 ^ v4500)
   t69 = (v4513 ^ v4511)
   t70 = (v4515 * v4511)
   t71 = (v4526 >> 0x3c)
   t72 = (v4535 >> 0x20)
   t73 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t74 = (v4551 ^ v4504)
   t75 = (v4544 ^ v4522)
   t76 = (v4560 * v4511)
   t77 = (v4567 ^ v4500)
   t78 = (v4578 ^ v4571)
   t79 = (v4580 | v4553)
   t80 = (v4596 ^ v4594)
   t81 = (v4598 * v4594)
   t82 = (v4609 >> 0x3c)
   t83 = (v4618 >> 0x20)
   t84 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t85 = (v4627 ^ v4605)
   t86 = (v4634 * v4594)
   t87 = (v4641 ^ v4500)
   t88 = (v4652 ^ v4645)
   t89 = (v4654 | v4587)
   t90 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4698)
   t92 = (v4708 ^ v4706)
   t93 = (v4710 * v4706)
   t94 = (v4721 >> 0x3c)
   t95 = (v4730 >> 0x20)
   t96 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t97 = (v4739 ^ v4717)
   t98 = (v4746 * v4706)
   t99 = (v4753 ^ v4500)
  t100 = (v4764 - v4352)
  t101 = (v4774 - v4683)
  t102 = (v4790 + v4782)
  t103 = (v4352 + v2794)
  t104 = (v4808 + v4683)
  t105 = (v4792 * v4699)
  t106 = (v4816 + v4824)
  t107 = (v4860 >> 0x28)
  t108 = (v4858 + v4869)
  t109 = (v4871 & v4873)
  t110 = zext<?>(v4890)
  t111 = (v4891 << 0x28)
  t112 = (v4916 | v4875)
  t113 = (v4943 & v4939)
  t114 = (v4945 + v4945)
  t115 = (v4939 + v4941)
  t116 = (v4960 - v4952)
  t117 = (v4978 & v4873)
  t118 = (v4968 & v4873)
  t119 = (v4970 & v4873)
  t120 = (v5001 - v4923)
  t121 = (v4699 | v4670)
  t122 = (v5029 | v4932)
  t123 = (v5038 * v5003)
  t124 = (v5040 + v4923)
  t125 = (v5063 >> 0x28)
  t126 = (v5072 >> 0x27)
  t127 = zext<?>(v5081)
  t128 = concat(0x0, (((~(v5098) & ~(v5102)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5106)
  t130 = zext<?>(v5122)
  t131 = zext<?>(v5148)
  t132 = zext<?>(v5157)
  t133 = (v5158 << 0x28)
  t134 = (v5166 | v4994)
  t135 = (v5180 - v5173)
  t136 = (v5190 * v5192)
  t137 = (v5209 ^ v5217)
  t138 = (v5226 - v5173)
  t139 = (v5173 + v5194)
  t140 = (v5228 - v5194)
  t141 = (v5182 - v5194)
  t142 = (v5236 + v5260)
  t143 = (v5252 - v5260)
  t144 = (v5272 * v5022)
  t145 = (v5280 + v5264)
  t146 = (v5292 - v5294)
  t147 = (v5296 * v5031)
  t148 = (v5304 + v5294)
  t149 = (v5316 - v4923)
  t150 = (v5326 * v5192)
  t151 = (v4923 + v5328)
  t152 = (v5340 - v5328)
  t153 = (v5318 - v5328)
  t154 = (v5332 + v5358)
  t155 = (v5350 - v5358)
  t156 = (v5370 * v5022)
  t157 = (v5378 + v5362)
  t158 = (v5219 - v4941)
  t159 = (v5217 - v4941)
  t160 = (v5398 - v5406)
  t161 = (v5421 * v5022)
  t162 = (v5429 + v5406)
  t163 = (v5433 + v4941)
  t164 = (0x3534b + (v5603 + v5605))
  t165 = (v5768 * v5784)
  t166 = (v5776 + v5786)
  t167 = (v5830 - v5828)
  t168 = (v5832 - v5840)
  t169 = (v5820 + v5842)
  t170 = (v4757 - v5840)
  t171 = (v5862 - v5858)
  t172 = (v5878 + v5870)
  t173 = (v5840 + v5828)
  t174 = (v5888 + v5858)
  t175 = (v5904 + v5896)
  t176 = (v5880 * v5784)
  t177 = (v5906 + v5914)
  t178 = (v5603 * v5970)
  t179 = (v5976 * v5970)
  t180 = (v5982 + v5978)
  t181 = (v5978 - v5992)
  t182 = (v6004 + v5996)
  t183 = (v5996 - v6014)
  t184 = (v6026 + v6018)
  t185 = (v6028 * v5784)
  t186 = (v5972 + v5937)
  t187 = (v6040 + v5992)
  t188 = (v6048 + v6014)
  t189 = (v6056 + v6036)
  t190 = (v6072 + v6064)
  t191 = (v6074 + v5607)
  t192 = (v6135 + v6133)
  t193 = (v6156 + v6133)
  t194 = (v6137 + v2234)
  t195 = (v6185 + v6177)
  t196 = (v6260 ^ v6258)
  t197 = concat(0x0, (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
  t198 = (v6327 - v6262)
  t199 = (v6337 + v6329)
  t200 = (v6339 * v6313)
  t201 = (v6262 + v6315)
  t202 = (v6377 + v6360)
  t203 = (v6629 ^ v6258)
  t204 = (v6638 - v6631)
  t205 = (v6640 + v6648)
  t206 = (v6650 - v6315)
  t207 = (v6640 + v6319)
  t208 = (v6922 - v6930)
  t209 = (v6631 + v6660)
  t210 = (v6942 + v6930)
  t211 = (v6934 * v6364)
  t212 = (v6950 + v6958)
  t213 = (v7713 ^ v7715)
  t214 = (v7717 + v7705)
  t215 = (v7732 + v7724)
  t216 = (v7742 ^ v7715)
  t217 = (v7744 + v7705)
  t218 = (v7759 + v7751)
  t219 = zext<?>(v7771)
  t220 = (v7734 * v7772)
  t221 = (v7761 * v7772)
  t222 = (v7779 + v7789)
  t223 = (v7783 + v7789)
  t224 = (v8080 * v8088)
  t225 = (v7837 * v8088)
  t226 = (v7845 * v8088)
  t227 = (v8345 ^ v8341)
  t228 = (v8347 * v8341)
  t229 = (v8358 >> 0x3c)
  t230 = (v8367 >> 0x20)
  t231 = (v8369 >> (zext<64>(extract<7:0>(v8360)) & 0x3f))
  t232 = (v8385 ^ v8383)
  t233 = (v8387 * v8383)
  t234 = (v8398 >> 0x3c)
  t235 = (v8407 >> 0x20)
  t236 = (v8409 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t237 = (v8376 ^ v8354)
  t238 = (v8423 * v8341)
  t239 = (v8416 ^ v8394)
  t240 = (v8434 * v8383)
  t241 = (v8441 ^ v8430)
  t242 = (v8452 ^ v8445)
  t243 = (v8463 ^ v8461)
  t244 = (v8465 * v8461)
  t245 = (v8476 >> 0x3c)
  t246 = (v8485 >> 0x20)
  t247 = (v8487 >> (zext<64>(extract<7:0>(v8478)) & 0x3f))
  t248 = (v8494 ^ v8472)
  t249 = (v8501 * v8461)
  t250 = (v8508 ^ v8430)
  t251 = (v8519 ^ v8512)
  t252 = zext<?>(v8528)
  t253 = concat(extract<63:8>(v8529), ((((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0) & v6308))
  t254 = zext<?>(v8549)
  t255 = (v8540 * v8550)
  t256 = zext<?>(v8569)
  t257 = concat(extract<63:8>(v8570), (extract<7:0>(v8567) & (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0)))
  t258 = (v8333 + v8563)
  t259 = (v8581 - v8579)
  t260 = zext<?>(v8592)
  t261 = (v8583 * v8593)
  t262 = (v8521 | v8454)
  t263 = concat(extract<63:8>(v8593), ((v8615 == 1) ? 0x1 : 0x0))
  t264 = concat(extract<63:8>(v8593), (((v8615 == 1) ? 0x1 : 0x0) & (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0)))
  t265 = (v8628 ^ v8626)
  t266 = (v8630 * v8626)
  t267 = (v8641 >> 0x3c)
  t268 = (v8650 >> 0x20)
  t269 = (v8652 >> (zext<64>(extract<7:0>(v8643)) & 0x3f))
  t270 = (v8659 ^ v8637)
  t271 = (v8666 * v8626)
  t272 = (v8673 ^ v8430)
  t273 = concat(0x0, ((v8692 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8699)
  t275 = zext<?>(v8702)
  t276 = (v8712 ^ v8710)
  t277 = (v8714 * v8710)
  t278 = (v8725 >> 0x3c)
  t279 = (v8734 >> 0x20)
  t280 = (v8736 >> (zext<64>(extract<7:0>(v8727)) & 0x3f))
  t281 = (v8743 ^ v8721)
  t282 = (v8750 * v8710)
  t283 = (v8757 ^ v8430)
  t284 = (v8761 - v8333)
  t285 = (v8768 - v8563)
  t286 = (v8776 - v8606)
  t287 = (v8792 + v8784)
  t288 = (v8802 + v8579)
  t289 = (v8804 + v8606)
  t290 = (v8820 + v8812)
  t291 = (v8794 * v8703)
  t292 = (v8822 + v8830)
  t293 = (v9063 - v9061)
  t294 = (v9079 - v9075)
  t295 = (v9065 - v9075)
  t296 = (v9115 ^ v9117)
  t297 = (v9126 + v9119)
  t298 = (v9136 ^ v9117)
  t299 = (v9147 + v9138)
  t300 = (v9128 & v9155)
  t301 = (v9163 - v9061)
  t302 = (v9170 - v9075)
  t303 = (v9075 + v8941)
  t304 = (v9204 * v8550)
  t305 = (v9178 - v9206)
  t306 = (v9202 - v9206)
  t307 = (v9226 + v9206)
  t308 = (v9218 * v8593)
  t309 = (v9234 - v9250)
  t310 = (v9242 + v9250)
  t311 = (v9254 * v8703)
  t312 = (v9262 + v9274)
  t313 = (v9421 & v9423)
  t314 = (v9425 + v9425)
  t315 = (v9413 + v9423)
  t316 = (v9440 - v9432)
  t317 = (v9465 >> 0x24)
  t318 = zext<?>(v9483)
  t319 = (v9491 & v9493)
  t320 = (v9455 & v9493)
  t321 = (v9509 >> 0x25)
  t322 = zext<?>(v9533)
  t323 = (v9457 & v9493)
  t324 = zext<?>(v9557)
  t325 = (v9558 << 0x25)
  t326 = (v9592 | v9542)
  t327 = (v9619 ^ v9117)
  t328 = (v9628 + v9621)
  t329 = (v9630 ^ v9423)
  t330 = (v9674 - v9606)
  t331 = (v9701 ^ v9117)
  t332 = (v9703 + v9710)
  t333 = (v9712 - v9693)
  t334 = zext<?>(v9733)
  t335 = concat(extract<63:8>(v9734), (extract<7:0>(v9117) ^ 0x19))
  t336 = concat(extract<63:8>(v9734), ((extract<7:0>(v9117) ^ 0x19) + 0x64))
  t337 = (v9155 >> (zext<64>(((extract<7:0>(v9117) ^ 0x19) + 0x64)) & 0x3f))
  t338 = (v9725 + v9758)
  t339 = (v9760 * v9768)
  t340 = (v9751 - v9693)
  t341 = (v9782 - v9693)
  t342 = (v9693 + v9770)
  t343 = (v9774 - v9770)
  t344 = (v9784 - v9770)
  t345 = (v9794 * v9810)
  t346 = (v9792 + v9812)
  t347 = (v9802 - v9812)
  t348 = (v9824 * v8703)
  t349 = (v9834 + v9816)
  t350 = (v9951 - v9943)
  t351 = (v9941 - v9965)
  t352 = (v9981 ^ v9117)
  t353 = (v9990 + v9983)
  t354 = (v10000 - v9943)
  t355 = (v10002 - v9961)
  t356 = (v9992 ^ v6471)
  t357 = (v10018 - v9943)
  t358 = (v10025 - v9961)
  t359 = (v10041 - v9943)
  t360 = (v10043 - v9961)
  t361 = (v9961 + v9943)
  t362 = (v10071 * v9768)
  t363 = (v10079 - v10105)
  t364 = (v10089 - v10105)
  t365 = (v10097 + v10105)
  t366 = (v10111 * v9810)
  t367 = (v10119 - v10137)
  t368 = (v10127 + v10137)
  t369 = (v10141 * v9832)
  t370 = (v10149 + v10170)
  t371 = (v10193 - v9710)
  t372 = (v10195 - v9703)
  t373 = zext<?>(v10211)
  t374 = concat(extract<63:8>(v9117), (extract<7:0>(v9117) ^ 0x8e))
  t375 = concat(extract<63:8>(v9117), ((extract<7:0>(v9117) ^ 0x8e) + 0x86))
  t376 = zext<?>(v10229)
  t377 = (v10232 >> (zext<64>(((extract<7:0>(v9117) ^ 0x8e) + 0x86)) & 0x3f))
  t378 = (v10252 + v10203)
  t379 = -(v10234)
  t380 = -(v10278)
  t381 = (v10264 - v10302)
  t382 = (v10109 | v10135)
  t383 = (v10331 | v10157)
  t384 = (v10403 - v10294)
  t385 = (v10405 - v10298)
  t386 = (v10429 * v10327)
  t387 = (v10443 * v10327)
  t388 = concat(extract<63:8>(v10212), ~(extract<7:0>(v9117)))
  t389 = concat(extract<63:8>(v10212), (~(extract<7:0>(v9117)) | ((v6273 == 1) ? 0x1 : 0x0)))
  t390 = (v10464 - v10294)
  t391 = (v10466 - v10298)
  t392 = (v10484 - v10431)
  t393 = (v10492 * v10329)
  t394 = (v10437 - v10451)
  t395 = (v10514 + v10506)
  t396 = (v10516 * v10329)
  t397 = concat(extract<63:8>(v10528), (v8591 | (~(extract<7:0>(v9117)) | ((v6273 == 1) ? 0x1 : 0x0))))
  t398 = zext<?>(v10538)
  t399 = zext<?>(v10541)
  t400 = (v10542 | v10549)
  t401 = (v10551 * v10254)
  t402 = (v10562 + v10564)
  t403 = (v10566 + v10558)
  t404 = (v10298 + v10474)
  t405 = (v10421 - v10431)
  t406 = (v10603 + v10431)
  t407 = (v10611 - v10504)
  t408 = (v10619 + v10504)
  t409 = (v10627 * v10549)
  t410 = (v10635 + v10643)
  t411 = (v10666 - v10668)
  t412 = (v10670 * v10367)
  t413 = (v10678 + v10668)
  t414 = (v10705 + v6484)
  t415 = (v10735 * v10338)
  t416 = (v10747 + v10743)
  t417 = (v10506 - v10524)
  t418 = (v10788 + v10796)
  t419 = (v10798 * v10549)
  t420 = (v10451 + v10780)
  t421 = (v10810 + v10524)
  t422 = (v10818 + v10806)
  t423 = (v10826 + v8834)
  t424 = (v10842 + v10834)
  t425 = (v11028 * v11026)
  t426 = (v11034 >> 0x20)
  t427 = (v11043 >> 0x3c)
  t428 = (v11036 >> (zext<64>(extract<7:0>(v11045)) & 0x3f))
  t429 = (v11052 ^ v11030)
  t430 = (v11061 * v11026)
  t431 = (v11068 ^ v11024)
  t432 = (v11079 * v11072)
  t433 = -(v11081)
  t434 = (v11097 * v11072)
  t435 = -(v11099)
  t436 = (v11115 * v11072)
  t437 = -(v11117)
  t438 = (v11133 * v11072)
  t439 = (v11139 ^ v11024)
  t440 = (v11141 ^ v11135)
  t441 = (v11155 * v11072)
  t442 = (v11161 - v11157)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2807)
  t528 = extract<55:48>(v2807)
  t529 = extract<47:40>(v2807)
  t530 = extract<39:32>(v2807)
  t531 = extract<31:24>(v2807)
  t532 = extract<23:16>(v2807)
  t533 = extract<15:8>(v2807)
  t534 = extract<63:56>(v2897)
  t535 = extract<55:48>(v2897)
  t536 = extract<47:40>(v2897)
  t537 = extract<39:32>(v2897)
  t538 = extract<31:24>(v2897)
  t539 = extract<23:16>(v2897)
  t540 = extract<15:8>(v2897)
  t541 = extract<63:56>(v2941)
  t542 = extract<55:48>(v2941)
  t543 = extract<47:40>(v2941)
  t544 = extract<39:32>(v2941)
  t545 = extract<31:24>(v2941)
  t546 = extract<23:16>(v2941)
  t547 = extract<15:8>(v2941)
  t548 = extract<63:56>(v2954)
  t549 = extract<55:48>(v2954)
  t550 = extract<47:40>(v2954)
  t551 = extract<39:32>(v2954)
  t552 = extract<31:24>(v2954)
  t553 = extract<23:16>(v2954)
  t554 = extract<15:8>(v2954)
  t555 = extract<63:56>(v2969)
  t556 = extract<55:48>(v2969)
  t557 = extract<47:40>(v2969)
  t558 = extract<39:32>(v2969)
  t559 = extract<31:24>(v2969)
  t560 = extract<23:16>(v2969)
  t561 = extract<15:8>(v2969)
  t562 = extract<63:56>(v2984)
  t563 = extract<55:48>(v2984)
  t564 = extract<47:40>(v2984)
  t565 = extract<39:32>(v2984)
  t566 = extract<31:24>(v2984)
  t567 = extract<23:16>(v2984)
  t568 = extract<15:8>(v2984)
  t569 = extract<63:56>(v2967)
  t570 = extract<55:48>(v2967)
  t571 = extract<47:40>(v2967)
  t572 = extract<39:32>(v2967)
  t573 = extract<31:24>(v2967)
  t574 = extract<23:16>(v2967)
  t575 = extract<15:8>(v2967)
  t576 = extract<63:56>(v3785)
  t577 = extract<55:48>(v3785)
  t578 = extract<47:40>(v3785)
  t579 = extract<39:32>(v3785)
  t580 = extract<31:24>(v3785)
  t581 = extract<23:16>(v3785)
  t582 = extract<15:8>(v3785)
  t583 = extract<63:56>(v3800)
  t584 = extract<55:48>(v3800)
  t585 = extract<47:40>(v3800)
  t586 = extract<39:32>(v3800)
  t587 = extract<31:24>(v3800)
  t588 = extract<23:16>(v3800)
  t589 = extract<15:8>(v3800)
  t590 = (v3893 - v3900)
  t591 = (extract<31:0>(v3912) & extract<31:0>(v3842))
  t592 = extract<63:56>(v3915)
  t593 = extract<55:48>(v3915)
  t594 = extract<47:40>(v3915)
  t595 = extract<39:32>(v3915)
  t596 = extract<31:24>(v3914)
  t597 = extract<23:16>(v3914)
  t598 = extract<15:8>(v3914)
  t599 = (extract<31:0>(v4696) & 0x1)
  t600 = extract<63:56>(v4699)
  t601 = extract<55:48>(v4699)
  t602 = extract<47:40>(v4699)
  t603 = extract<39:32>(v4699)
  t604 = extract<31:24>(v4698)
  t605 = extract<23:16>(v4698)
  t606 = extract<15:8>(v4698)
  t607 = extract<63:56>(v4839)
  t608 = extract<55:48>(v4839)
  t609 = extract<47:40>(v4839)
  t610 = extract<39:32>(v4839)
  t611 = extract<31:24>(v4839)
  t612 = extract<23:16>(v4839)
  t613 = extract<15:8>(v4839)
  t614 = (v4875 - v4869)
  t615 = (extract<31:0>(v4862) + zext<?>(v4884))
  t616 = extract<63:56>(v5003)
  t617 = extract<55:48>(v5003)
  t618 = extract<47:40>(v5003)
  t619 = extract<39:32>(v5003)
  t620 = extract<31:24>(v5003)
  t621 = extract<23:16>(v5003)
  t622 = extract<15:8>(v5003)
  t623 = extract<63:56>(v5044)
  t624 = extract<55:48>(v5044)
  t625 = extract<47:40>(v5044)
  t626 = extract<39:32>(v5044)
  t627 = extract<31:24>(v5044)
  t628 = extract<23:16>(v5044)
  t629 = extract<15:8>(v5044)
  t630 = (extract<31:0>(v5074) & 0x7df39c)
  t631 = (v4994 - v4987)
  t632 = (extract<31:0>(v5104) | v5081)
  t633 = (v4987 - v4980)
  t634 = (extract<31:0>(v5065) + zext<?>(v5116))
  t635 = (v5122 - v5106)
  t636 = (v5148 + 0xffbef9ce)
  t637 = extract<63:56>(v5441)
  t638 = extract<55:48>(v5441)
  t639 = extract<47:40>(v5441)
  t640 = extract<39:32>(v5441)
  t641 = extract<31:24>(v5441)
  t642 = extract<23:16>(v5441)
  t643 = extract<15:8>(v5441)
  t644 = extract<63:56>(v5607)
  t645 = extract<55:48>(v5607)
  t646 = extract<47:40>(v5607)
  t647 = extract<39:32>(v5607)
  t648 = extract<31:24>(v5607)
  t649 = extract<23:16>(v5607)
  t650 = extract<15:8>(v5607)
  t651 = extract<63:56>(v5620)
  t652 = extract<55:48>(v5620)
  t653 = extract<47:40>(v5620)
  t654 = extract<39:32>(v5620)
  t655 = extract<31:24>(v5620)
  t656 = extract<23:16>(v5620)
  t657 = extract<15:8>(v5620)
  t658 = extract<63:56>(v5284)
  t659 = extract<55:48>(v5284)
  t660 = extract<47:40>(v5284)
  t661 = extract<39:32>(v5284)
  t662 = extract<31:24>(v5284)
  t663 = extract<23:16>(v5284)
  t664 = extract<15:8>(v5284)
  t665 = extract<63:56>(v5382)
  t666 = extract<55:48>(v5382)
  t667 = extract<47:40>(v5382)
  t668 = extract<39:32>(v5382)
  t669 = extract<31:24>(v5382)
  t670 = extract<23:16>(v5382)
  t671 = extract<15:8>(v5382)
  t672 = extract<63:56>(v5308)
  t673 = extract<55:48>(v5308)
  t674 = extract<47:40>(v5308)
  t675 = extract<39:32>(v5308)
  t676 = extract<31:24>(v5308)
  t677 = extract<23:16>(v5308)
  t678 = extract<15:8>(v5308)
  t679 = extract<63:56>(v5666)
  t680 = extract<55:48>(v5666)
  t681 = extract<47:40>(v5666)
  t682 = extract<39:32>(v5666)
  t683 = extract<31:24>(v5666)
  t684 = extract<23:16>(v5666)
  t685 = extract<15:8>(v5666)
  t686 = extract<63:56>(v5790)
  t687 = extract<55:48>(v5790)
  t688 = extract<47:40>(v5790)
  t689 = extract<39:32>(v5790)
  t690 = extract<31:24>(v5790)
  t691 = extract<23:16>(v5790)
  t692 = extract<15:8>(v5790)
  t693 = extract<63:56>(v5918)
  t694 = extract<55:48>(v5918)
  t695 = extract<47:40>(v5918)
  t696 = extract<39:32>(v5918)
  t697 = extract<31:24>(v5918)
  t698 = extract<23:16>(v5918)
  t699 = extract<15:8>(v5918)
  t700 = extract<63:56>(v6104)
  t701 = extract<55:48>(v6104)
  t702 = extract<47:40>(v6104)
  t703 = extract<39:32>(v6104)
  t704 = extract<31:24>(v6104)
  t705 = extract<23:16>(v6104)
  t706 = extract<15:8>(v6104)
  t707 = extract<63:56>(v6137)
  t708 = extract<55:48>(v6137)
  t709 = extract<47:40>(v6137)
  t710 = extract<39:32>(v6137)
  t711 = extract<31:24>(v6137)
  t712 = extract<23:16>(v6137)
  t713 = extract<15:8>(v6137)
  t714 = extract<63:56>(v6158)
  t715 = extract<55:48>(v6158)
  t716 = extract<47:40>(v6158)
  t717 = extract<39:32>(v6158)
  t718 = extract<31:24>(v6158)
  t719 = extract<23:16>(v6158)
  t720 = extract<15:8>(v6158)
  t721 = extract<63:56>(v6219)
  t722 = extract<55:48>(v6219)
  t723 = extract<47:40>(v6219)
  t724 = extract<39:32>(v6219)
  t725 = extract<31:24>(v6219)
  t726 = extract<23:16>(v6219)
  t727 = extract<15:8>(v6219)
  t728 = extract<63:56>(v6232)
  t729 = extract<55:48>(v6232)
  t730 = extract<47:40>(v6232)
  t731 = extract<39:32>(v6232)
  t732 = extract<31:24>(v6232)
  t733 = extract<23:16>(v6232)
  t734 = extract<15:8>(v6232)
  t735 = extract<63:56>(v6245)
  t736 = extract<55:48>(v6245)
  t737 = extract<47:40>(v6245)
  t738 = extract<39:32>(v6245)
  t739 = extract<31:24>(v6245)
  t740 = extract<23:16>(v6245)
  t741 = extract<15:8>(v6245)
  t742 = (v6258 - v6269)
  t743 = ((v6273 == 1) ? 0x1 : 0x0)
  t744 = (v6258 - v6283)
  t745 = extract<63:56>(v6258)
  t746 = extract<55:48>(v6258)
  t747 = extract<47:40>(v6258)
  t748 = extract<39:32>(v6258)
  t749 = extract<31:24>(v6258)
  t750 = extract<23:16>(v6258)
  t751 = extract<15:8>(v6258)
  t752 = extract<63:56>(v6393)
  t753 = extract<55:48>(v6393)
  t754 = extract<47:40>(v6393)
  t755 = extract<39:32>(v6393)
  t756 = extract<31:24>(v6393)
  t757 = extract<23:16>(v6393)
  t758 = extract<15:8>(v6393)
  t759 = extract<63:56>(v6406)
  t760 = extract<55:48>(v6406)
  t761 = extract<47:40>(v6406)
  t762 = extract<39:32>(v6406)
  t763 = extract<31:24>(v6406)
  t764 = extract<23:16>(v6406)
  t765 = extract<15:8>(v6406)
  t766 = extract<63:56>(v6419)
  t767 = extract<55:48>(v6419)
  t768 = extract<47:40>(v6419)
  t769 = extract<39:32>(v6419)
  t770 = extract<31:24>(v6419)
  t771 = extract<23:16>(v6419)
  t772 = extract<15:8>(v6419)
  t773 = extract<63:56>(v6432)
  t774 = extract<55:48>(v6432)
  t775 = extract<47:40>(v6432)
  t776 = extract<39:32>(v6432)
  t777 = extract<31:24>(v6432)
  t778 = extract<23:16>(v6432)
  t779 = extract<15:8>(v6432)
  t780 = extract<63:56>(v6445)
  t781 = extract<55:48>(v6445)
  t782 = extract<47:40>(v6445)
  t783 = extract<39:32>(v6445)
  t784 = extract<31:24>(v6445)
  t785 = extract<23:16>(v6445)
  t786 = extract<15:8>(v6445)
  t787 = extract<63:56>(v6458)
  t788 = extract<55:48>(v6458)
  t789 = extract<47:40>(v6458)
  t790 = extract<39:32>(v6458)
  t791 = extract<31:24>(v6458)
  t792 = extract<23:16>(v6458)
  t793 = extract<15:8>(v6458)
  t794 = extract<63:56>(v6471)
  t795 = extract<55:48>(v6471)
  t796 = extract<47:40>(v6471)
  t797 = extract<39:32>(v6471)
  t798 = extract<31:24>(v6471)
  t799 = extract<23:16>(v6471)
  t800 = extract<15:8>(v6471)
  t801 = extract<63:56>(v6484)
  t802 = extract<55:48>(v6484)
  t803 = extract<47:40>(v6484)
  t804 = extract<39:32>(v6484)
  t805 = extract<31:24>(v6484)
  t806 = extract<23:16>(v6484)
  t807 = extract<15:8>(v6484)
  t808 = extract<63:56>(v6497)
  t809 = extract<55:48>(v6497)
  t810 = extract<47:40>(v6497)
  t811 = extract<39:32>(v6497)
  t812 = extract<31:24>(v6497)
  t813 = extract<23:16>(v6497)
  t814 = extract<15:8>(v6497)
  t815 = (extract<31:0>(v7769) & 0x1)
  t816 = extract<63:56>(v8190)
  t817 = extract<55:48>(v8190)
  t818 = extract<47:40>(v8190)
  t819 = extract<39:32>(v8190)
  t820 = extract<31:24>(v8190)
  t821 = extract<23:16>(v8190)
  t822 = extract<15:8>(v8190)
  t823 = extract<31:0>(v8088)
  t824 = ((((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0) & v6308)
  t825 = zext<?>(v8548)
  t826 = extract<63:56>(v8550)
  t827 = extract<55:48>(v8550)
  t828 = extract<47:40>(v8550)
  t829 = extract<39:32>(v8550)
  t830 = extract<31:24>(v8549)
  t831 = extract<23:16>(v8549)
  t832 = extract<15:8>(v8549)
  t833 = extract<31:0>(v8567)
  t834 = (extract<7:0>(v8567) & (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
  t835 = zext<?>(v8591)
  t836 = extract<63:56>(v8593)
  t837 = extract<55:48>(v8593)
  t838 = extract<47:40>(v8593)
  t839 = extract<39:32>(v8593)
  t840 = extract<31:24>(v8592)
  t841 = extract<23:16>(v8592)
  t842 = extract<15:8>(v8592)
  t843 = (v8677 - v8684)
  t844 = (((v8615 == 1) ? 0x1 : 0x0) & (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
  t845 = zext<?>(v8698)
  t846 = (extract<31:0>(v8696) & v8699)
  t847 = extract<63:56>(v8834)
  t848 = extract<55:48>(v8834)
  t849 = extract<47:40>(v8834)
  t850 = extract<39:32>(v8834)
  t851 = extract<31:24>(v8834)
  t852 = extract<23:16>(v8834)
  t853 = extract<15:8>(v8834)
  t854 = (extract<31:0>(v9467) & 0x50f663c)
  t855 = (v9502 - v9495)
  t856 = ((0x287b31e + extract<31:0>(v9511)) + zext<?>(v9527))
  t857 = (v9502 - v9542)
  t858 = (v9533 - (v9483 + zext<?>(v9551)))
  t859 = extract<63:56>(v9568)
  t860 = extract<55:48>(v9568)
  t861 = extract<47:40>(v9568)
  t862 = extract<39:32>(v9568)
  t863 = extract<31:24>(v9568)
  t864 = extract<23:16>(v9568)
  t865 = extract<15:8>(v9568)
  t866 = extract<63:56>(v9316)
  t867 = extract<55:48>(v9316)
  t868 = extract<47:40>(v9316)
  t869 = extract<39:32>(v9316)
  t870 = extract<31:24>(v9316)
  t871 = extract<23:16>(v9316)
  t872 = extract<15:8>(v9316)
  t873 = extract<63:56>(v9599)
  t874 = extract<55:48>(v9599)
  t875 = extract<47:40>(v9599)
  t876 = extract<39:32>(v9599)
  t877 = extract<31:24>(v9599)
  t878 = extract<23:16>(v9599)
  t879 = extract<15:8>(v9599)
  t880 = extract<63:56>(v9712)
  t881 = extract<55:48>(v9712)
  t882 = extract<47:40>(v9712)
  t883 = extract<39:32>(v9712)
  t884 = extract<31:24>(v9712)
  t885 = extract<23:16>(v9712)
  t886 = extract<15:8>(v9712)
  t887 = extract<31:0>(v9117)
  t888 = extract<63:56>(v9838)
  t889 = extract<55:48>(v9838)
  t890 = extract<47:40>(v9838)
  t891 = extract<39:32>(v9838)
  t892 = extract<31:24>(v9838)
  t893 = extract<23:16>(v9838)
  t894 = extract<15:8>(v9838)
  t895 = extract<63:56>(v9832)
  t896 = extract<55:48>(v9832)
  t897 = extract<47:40>(v9832)
  t898 = extract<39:32>(v9832)
  t899 = extract<31:24>(v8702)
  t900 = extract<23:16>(v8702)
  t901 = extract<15:8>(v8702)
  t902 = extract<63:56>(v10174)
  t903 = extract<55:48>(v10174)
  t904 = extract<47:40>(v10174)
  t905 = extract<39:32>(v10174)
  t906 = extract<31:24>(v10174)
  t907 = extract<23:16>(v10174)
  t908 = extract<15:8>(v10174)
  t909 = extract<31:0>(v10221)
  t910 = extract<63:56>(v10367)
  t911 = extract<55:48>(v10367)
  t912 = extract<47:40>(v10367)
  t913 = extract<39:32>(v10367)
  t914 = extract<31:24>(v10367)
  t915 = extract<23:16>(v10367)
  t916 = extract<15:8>(v10367)
  t917 = (v8591 | (~(extract<7:0>(v9117)) | ((v6273 == 1) ? 0x1 : 0x0)))
  t918 = zext<?>(v10537)
  t919 = (v10538 & 0x1)
  t920 = extract<63:56>(v10574)
  t921 = extract<55:48>(v10574)
  t922 = extract<47:40>(v10574)
  t923 = extract<39:32>(v10574)
  t924 = extract<31:24>(v10574)
  t925 = extract<23:16>(v10574)
  t926 = extract<15:8>(v10574)
  t927 = extract<63:56>(v10647)
  t928 = extract<55:48>(v10647)
  t929 = extract<47:40>(v10647)
  t930 = extract<39:32>(v10647)
  t931 = extract<31:24>(v10647)
  t932 = extract<23:16>(v10647)
  t933 = extract<15:8>(v10647)
  t934 = extract<63:56>(v10682)
  t935 = extract<55:48>(v10682)
  t936 = extract<47:40>(v10682)
  t937 = extract<39:32>(v10682)
  t938 = extract<31:24>(v10682)
  t939 = extract<23:16>(v10682)
  t940 = extract<15:8>(v10682)
  t941 = extract<63:56>(v10755)
  t942 = extract<55:48>(v10755)
  t943 = extract<47:40>(v10755)
  t944 = extract<39:32>(v10755)
  t945 = extract<31:24>(v10755)
  t946 = extract<23:16>(v10755)
  t947 = extract<15:8>(v10755)
  t948 = extract<63:56>(v10900)
  t949 = extract<55:48>(v10900)
  t950 = extract<47:40>(v10900)
  t951 = extract<39:32>(v10900)
  t952 = extract<31:24>(v10900)
  t953 = extract<23:16>(v10900)
  t954 = extract<15:8>(v10900)
  t955 = extract<63:56>(v10904)
  t956 = extract<55:48>(v10904)
  t957 = extract<47:40>(v10904)
  t958 = extract<39:32>(v10904)
  t959 = extract<31:24>(v10904)
  t960 = extract<23:16>(v10904)
  t961 = extract<15:8>(v10904)
  t962 = extract<63:56>(v10920)
  t963 = extract<55:48>(v10920)
  t964 = extract<47:40>(v10920)
  t965 = extract<39:32>(v10920)
  t966 = extract<31:24>(v10920)
  t967 = extract<23:16>(v10920)
  t968 = extract<15:8>(v10920)
  t969 = extract<63:56>(v10878)
  t970 = extract<55:48>(v10878)
  t971 = extract<47:40>(v10878)
  t972 = extract<39:32>(v10878)
  t973 = extract<31:24>(v10878)
  t974 = extract<23:16>(v10878)
  t975 = extract<15:8>(v10878)
  t976 = extract<63:56>(v10912)
  t977 = extract<55:48>(v10912)
  t978 = extract<47:40>(v10912)
  t979 = extract<39:32>(v10912)
  t980 = extract<31:24>(v10912)
  t981 = extract<23:16>(v10912)
  t982 = extract<15:8>(v10912)
  t983 = extract<7:0>(v11157)
  t984 = (0x2 * extract<7:0>(v11157))
  t985 = (0x3 * extract<7:0>(v11157))
  t986 = (0x4 * extract<7:0>(v11157))
  t987 = (0x5 * extract<7:0>(v11157))
  t988 = (0x6 * extract<7:0>(v11157))
  t989 = (0x7 * extract<7:0>(v11157))
  t990 = (0x8 * extract<7:0>(v11157))
  t991 = (0x9 * extract<7:0>(v11157))
  t992 = (0xa * extract<7:0>(v11157))
  t993 = (0xb * extract<7:0>(v11157))
  t994 = (0xc * extract<7:0>(v11157))
  t995 = (0xd * extract<7:0>(v11157))
  t996 = (0xe * extract<7:0>(v11157))
  t997 = (0xf * extract<7:0>(v11157))
  t998 = (0x10 * extract<7:0>(v11157))
  t999 = (0x11 * extract<7:0>(v11157))
  t1000 = (0x12 * extract<7:0>(v11157))
  t1001 = (0x13 * extract<7:0>(v11157))
  t1002 = (0x14 * extract<7:0>(v11157))
  t1003 = (0x15 * extract<7:0>(v11157))
  t1004 = (0x16 * extract<7:0>(v11157))
  t1005 = (0x17 * extract<7:0>(v11157))
  t1006 = (0x18 * extract<7:0>(v11157))
  t1007 = (0x19 * extract<7:0>(v11157))
  t1008 = (0x1a * extract<7:0>(v11157))
  t1009 = (0x1b * extract<7:0>(v11157))
  t1010 = (0x1c * extract<7:0>(v11157))
  t1011 = (0x1d * extract<7:0>(v11157))
  t1012 = (0x1e * extract<7:0>(v11157))
  t1013 = (0x1f * extract<7:0>(v11157))
  t1014 = (0x20 * extract<7:0>(v11157))
  t1015 = (0x21 * extract<7:0>(v11157))
  t1016 = (0x22 * extract<7:0>(v11157))
  t1017 = (0x23 * extract<7:0>(v11157))
  t1018 = (0x24 * extract<7:0>(v11157))
  t1019 = (0x25 * extract<7:0>(v11157))
  t1020 = (0x26 * extract<7:0>(v11157))
  t1021 = (0x27 * extract<7:0>(v11157))
  t1022 = (0x28 * extract<7:0>(v11157))
  t1023 = (0x29 * extract<7:0>(v11157))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c2d57b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18064acd6: mov rbp, rsp
    rbp = v2770;

    // 0x18064ace0: mov r10, r12
    r10 = v2673;

    // 0x18064ace3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18064aceb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18064acf4: mov r14, qword ptr [r12 + 0x38]
    r14 = v2050;

    // 0x18064acf9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18064ad02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18064ad2b: mov r13, qword ptr [r10 + 0xc0]
    r13 = v2398;

    // 0x18064ad39: mov rcx, rdi
    rcx = v2869;

    // 0x18064ad4c: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x18064ad57: imul r8, r12
    r8 = v2889;

    // 0x18064ad68: mov rax, qword ptr [r10 + 0x80]
    rax = v2049;

    // 0x18064ad73: mov rax, qword ptr [r10 + 0xa0]
    rax = v2055;

    // 0x18064ad7e: mov r8, qword ptr [r10 + 0xb8]
    r8 = v2054;

    // 0x18064ad85: mov r11, qword ptr [r10 + 0xf0]
    r11 = v2247;

    // 0x18064ad97: mov rsi, qword ptr [r10 + 0x120]
    rsi = v2058;

    // 0x18064ada2: mov r9, qword ptr [r10 + 0x170]
    r9 = v2411;

    // 0x18064adc8: mov r9, rdi
    r9 = v2869;

    // 0x18064addb: imul r10, r12
    r10 = v3044;

    // 0x18064ae00: mov r8, rdi
    r8 = v2869;

    // 0x18064ae13: imul r9, r12
    r9 = v3106;

    // 0x18064ae38: mov rdx, rdi
    rdx = v2869;

    // 0x18064ae4b: imul r8, r12
    r8 = v3168;

    // 0x18064ae70: mov rdx, rdi
    rdx = v2869;

    // 0x18064ae83: imul r8, r12
    r8 = v3230;

    // 0x18064aea8: mov rdx, rdi
    rdx = v2869;

    // 0x18064aebb: imul r8, r12
    r8 = v3292;

    // 0x18064af0d: mov rdx, rsi
    rdx = v3391;

    // 0x18064af20: imul rax, r12
    rax = v3405;

    // 0x18064af59: imul rdi, r12
    rdi = v3485;

    // 0x18064af6e: mov r10, qword ptr [rbp - 8]
    r10 = v2954;

    // 0x18064af72: sub r10, rsi
    r10 = t1;

    // 0x18064af85: mov rsi, rbx
    rsi = v2835;

    // 0x18064af96: mov r9, r14
    r9 = v2820;

    // 0x18064af99: xor r9, r8
    r9 = t2;

    // 0x18064af9c: imul r9, r8
    r9 = t3;

    // 0x18064afa0: mov rcx, r9
    rcx = v3560;

    // 0x18064afa3: shr rcx, 0x3c
    rcx = t4;

    // 0x18064afa7: mov rdx, r9
    rdx = v3560;

    // 0x18064afaa: shr rdx, 0x20
    rdx = t5;

    // 0x18064afae: shr rdx, cl
    rdx = t6;

    // 0x18064afbb: mov rbx, r14
    rbx = v2820;

    // 0x18064afbe: xor rbx, r11
    rbx = t7;

    // 0x18064afc1: imul rbx, r11
    rbx = t8;

    // 0x18064afc5: mov rcx, rbx
    rcx = v3600;

    // 0x18064afc8: shr rcx, 0x3c
    rcx = t9;

    // 0x18064afcc: mov rax, rbx
    rax = v3600;

    // 0x18064afcf: shr rax, 0x20
    rax = t10;

    // 0x18064afd3: shr rax, cl
    rax = t11;

    // 0x18064afd6: xor rdx, r9
    rdx = t12;

    // 0x18064afd9: imul rdx, r8
    rdx = t13;

    // 0x18064afdd: xor rax, rbx
    rax = t14;

    // 0x18064afe0: imul rax, r11
    rax = t15;

    // 0x18064afee: mov r11, r14
    r11 = v2820;

    // 0x18064aff1: xor r11, r9
    r11 = t16;

    // 0x18064aff4: imul r11, r9
    r11 = t17;

    // 0x18064aff8: mov rcx, r11
    rcx = v3662;

    // 0x18064affb: shr rcx, 0x3c
    rcx = t18;

    // 0x18064afff: mov r8, r11
    r8 = v3662;

    // 0x18064b002: shr r8, 0x20
    r8 = t19;

    // 0x18064b006: shr r8, cl
    r8 = t20;

    // 0x18064b009: xor r8, r11
    r8 = t21;

    // 0x18064b00c: imul r8, r9
    r8 = t22;

    // 0x18064b010: xor r8, rdx
    r8 = t23;

    // 0x18064b01d: mov r11, r14
    r11 = v2820;

    // 0x18064b020: xor r11, r9
    r11 = t24;

    // 0x18064b023: imul r11, r9
    r11 = t25;

    // 0x18064b027: mov rcx, r11
    rcx = v3720;

    // 0x18064b02a: shr rcx, 0x3c
    rcx = t26;

    // 0x18064b02e: mov rbx, r11
    rbx = v3720;

    // 0x18064b031: shr rbx, 0x20
    rbx = t27;

    // 0x18064b035: shr rbx, cl
    rbx = t28;

    // 0x18064b042: xor rcx, r8
    rcx = t29;

    // 0x18064b045: xor rbx, r11
    rbx = t30;

    // 0x18064b048: imul rbx, r9
    rbx = t31;

    // 0x18064b04c: xor rbx, rdx
    rbx = t32;

    // 0x18064b059: xor r9, rbx
    r9 = t33;

    // 0x18064b05c: imul r10, r13
    r10 = v3520;

    // 0x18064b064: xor rax, rdx
    rax = t34;

    // 0x18064b078: add rbx, rax
    rbx = t35;

    // 0x18064b07e: or r9, rcx
    r9 = t36;

    // 0x18064b081: sete r8b
    r8 = t37;

    // 0x18064b08f: xor r14, r9
    r14 = t38;

    // 0x18064b092: imul r14, r9
    r14 = t39;

    // 0x18064b096: mov rcx, r14
    rcx = v3853;

    // 0x18064b099: shr rcx, 0x3c
    rcx = t40;

    // 0x18064b09d: mov r11, r14
    r11 = v3853;

    // 0x18064b0a0: shr r11, 0x20
    r11 = t41;

    // 0x18064b0a4: shr r11, cl
    r11 = t42;

    // 0x18064b0a7: xor r11, r14
    r11 = t43;

    // 0x18064b0aa: imul r11, r9
    r11 = t44;

    // 0x18064b0ae: xor r11, rdx
    r11 = t45;

    // 0x18064b0c3: sete al
    rax = t46;

    // 0x18064b0c6: and eax, r8d
    rax = t47;

    // 0x18064b0c9: mov r10, rax
    r10 = v3915;

    // 0x18064b0da: mov rax, qword ptr [rbp - 0x50]
    rax = v2997;

    // 0x18064b0de: mov r9, rax
    r9 = v3937;

    // 0x18064b0e1: xor r9, r8
    r9 = v3935;

    // 0x18064b0e8: mov rcx, r9
    rcx = v3948;

    // 0x18064b0ef: mov rdx, r9
    rdx = v3948;

    // 0x18064b0f6: shr rdx, cl
    rdx = v3963;

    // 0x18064b103: mov r15, rax
    r15 = v3937;

    // 0x18064b106: mov r14, rax
    r14 = v3937;

    // 0x18064b109: xor r15, r11
    r15 = v3977;

    // 0x18064b110: mov rcx, r15
    rcx = v3990;

    // 0x18064b117: mov rax, r15
    rax = v3990;

    // 0x18064b149: mov r15, r14
    r15 = v3981;

    // 0x18064b14c: mov r9, r14
    r9 = v3981;

    // 0x18064b14f: xor r9, rdx
    r9 = v4057;

    // 0x18064b156: mov rcx, r9
    rcx = v4070;

    // 0x18064b15d: mov r11, r9
    r11 = v4070;

    // 0x18064b17e: imul rbx, r10
    rbx = t48;

    // 0x18064b182: mov r9, rsi
    r9 = v3545;

    // 0x18064b19d: sub r14, rbx
    r14 = t49;

    // 0x18064b1a0: imul r14, rdx
    r14 = v4165;

    // 0x18064b1b4: mov r11, r15
    r11 = v4059;

    // 0x18064b1b7: mov rsi, r15
    rsi = v4059;

    // 0x18064b1ba: xor r11, r8
    r11 = v4186;

    // 0x18064b1c1: mov rcx, r11
    rcx = v4199;

    // 0x18064b1c8: mov r15, r11
    r15 = v4199;

    // 0x18064b1d2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3355;

    // 0x18064b1d6: mov r10, qword ptr [rbp - 0x28]
    r10 = v3499;

    // 0x18064b20e: xor rsi, rdx
    rsi = v4296;

    // 0x18064b215: mov rcx, rsi
    rcx = v4305;

    // 0x18064b21c: mov r8, rsi
    r8 = v4305;

    // 0x18064b230: add r14, rbx
    r14 = t50;

    // 0x18064b233: sub r8, r14
    r8 = t51;

    // 0x18064b240: add rdx, r8
    rdx = t52;

    // 0x18064b251: mov r10, qword ptr [rbp - 0x30]
    r10 = v2807;

    // 0x18064b255: mov r11, r10
    r11 = v4384;

    // 0x18064b258: xor r11, rax
    r11 = t53;

    // 0x18064b25b: imul r11, rax
    r11 = t54;

    // 0x18064b25f: mov rcx, r11
    rcx = v4395;

    // 0x18064b262: shr rcx, 0x3c
    rcx = t55;

    // 0x18064b266: mov r8, r11
    r8 = v4395;

    // 0x18064b269: shr r8, 0x20
    r8 = t56;

    // 0x18064b26d: shr r8, cl
    r8 = t57;

    // 0x18064b27a: sub rsi, r14
    rsi = t58;

    // 0x18064b27d: sub rsi, rdx
    rsi = v4426;

    // 0x18064b280: xor r8, r11
    r8 = t59;

    // 0x18064b283: imul r8, rax
    r8 = t60;

    // 0x18064b291: mov rbx, r10
    rbx = v4384;

    // 0x18064b294: xor rbx, r11
    rbx = t61;

    // 0x18064b297: imul rbx, r11
    rbx = t62;

    // 0x18064b29b: mov rcx, rbx
    rcx = v4464;

    // 0x18064b29e: shr rcx, 0x3c
    rcx = t63;

    // 0x18064b2a2: mov rax, rbx
    rax = v4464;

    // 0x18064b2a5: shr rax, 0x20
    rax = t64;

    // 0x18064b2a9: shr rax, cl
    rax = t65;

    // 0x18064b2ac: xor rax, rbx
    rax = t66;

    // 0x18064b2af: imul rax, r11
    rax = t67;

    // 0x18064b2b3: xor r8, rax
    r8 = t68;

    // 0x18064b2c0: mov rbx, r10
    rbx = v4384;

    // 0x18064b2c3: xor rbx, r11
    rbx = t69;

    // 0x18064b2c6: imul rbx, r11
    rbx = t70;

    // 0x18064b2ca: mov rcx, rbx
    rcx = v4522;

    // 0x18064b2cd: shr rcx, 0x3c
    rcx = t71;

    // 0x18064b2d1: mov r15, rbx
    r15 = v4522;

    // 0x18064b2d4: shr r15, 0x20
    r15 = t72;

    // 0x18064b2d8: shr r15, cl
    r15 = t73;

    // 0x18064b2e5: xor rcx, r8
    rcx = t74;

    // 0x18064b2e8: xor r15, rbx
    r15 = t75;

    // 0x18064b2eb: imul r15, r11
    r15 = t76;

    // 0x18064b2ef: xor r15, rax
    r15 = t77;

    // 0x18064b2fc: xor r8, r15
    r8 = t78;

    // 0x18064b2ff: or r8, rcx
    r8 = t79;

    // 0x18064b30c: mov rbx, r10
    rbx = v4384;

    // 0x18064b30f: xor rbx, r11
    rbx = t80;

    // 0x18064b312: imul rbx, r11
    rbx = t81;

    // 0x18064b316: mov rcx, rbx
    rcx = v4605;

    // 0x18064b319: shr rcx, 0x3c
    rcx = t82;

    // 0x18064b31d: mov r15, rbx
    r15 = v4605;

    // 0x18064b320: shr r15, 0x20
    r15 = t83;

    // 0x18064b324: shr r15, cl
    r15 = t84;

    // 0x18064b327: xor r15, rbx
    r15 = t85;

    // 0x18064b32a: imul r15, r11
    r15 = t86;

    // 0x18064b32e: xor r15, rax
    r15 = t87;

    // 0x18064b33b: xor rcx, r15
    rcx = t88;

    // 0x18064b34c: imul rsi, r9
    rsi = v4434;

    // 0x18064b350: or rcx, r8
    rcx = t89;

    // 0x18064b359: sete r15b
    r15 = t90;

    // 0x18064b35d: and r15d, r13d
    r15 = t91;

    // 0x18064b36a: mov r11, r10
    r11 = v4384;

    // 0x18064b36d: xor r11, r8
    r11 = t92;

    // 0x18064b370: imul r11, r8
    r11 = t93;

    // 0x18064b374: mov rcx, r11
    rcx = v4717;

    // 0x18064b377: shr rcx, 0x3c
    rcx = t94;

    // 0x18064b37b: mov r13, r11
    r13 = v4717;

    // 0x18064b37e: shr r13, 0x20
    r13 = t95;

    // 0x18064b382: shr r13, cl
    r13 = t96;

    // 0x18064b385: xor r13, r11
    r13 = t97;

    // 0x18064b388: imul r13, r8
    r13 = t98;

    // 0x18064b38c: xor r13, rax
    r13 = t99;

    // 0x18064b38f: mov rax, r13
    rax = v4757;

    // 0x18064b392: sub rax, r14
    rax = t100;

    // 0x18064b395: sub rax, rdx
    rax = v4766;

    // 0x18064b398: sub rax, rsi
    rax = t101;

    // 0x18064b3a5: add rcx, rax
    rcx = t102;

    // 0x18064b3a8: add r14, qword ptr [rbp - 0x70]
    r14 = t103;

    // 0x18064b3ac: add r14, rdx
    r14 = v4800;

    // 0x18064b3af: add r14, rsi
    r14 = t104;

    // 0x18064b3b2: imul rcx, r15
    rcx = t105;

    // 0x18064b3bd: add r14, rcx
    r14 = t106;

    // 0x18064b3c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2941;

    // 0x18064b3c8: mov r9, rcx
    r9 = v4858;

    // 0x18064b3cb: shr r9, 0x28
    r9 = t107;

    // 0x18064b3d4: lea rsi, [rcx + rax]
    rsi = t108;

    // 0x18064b3e2: and rsi, r8
    rsi = t109;

    // 0x18064b3e8: adc r9d, 0
    r9 = t110;

    // 0x18064b3f6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3417;

    // 0x18064b3fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3499;

    // 0x18064b402: shl r9, 0x28
    r9 = t111;

    // 0x18064b406: or r9, rsi
    r9 = t112;

    // 0x18064b409: mov r14, qword ptr [rbp - 0x20]
    r14 = v4145;

    // 0x18064b40d: or r14, rdi
    r14 = v4930;

    // 0x18064b41a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2897;

    // 0x18064b421: mov rdi, rbx
    rdi = v4941;

    // 0x18064b424: and rdi, rsi
    rdi = t113;

    // 0x18064b427: add rdi, rdi
    rdi = t114;

    // 0x18064b42a: add rsi, rbx
    rsi = t115;

    // 0x18064b42d: mov rdx, rsi
    rdx = v4960;

    // 0x18064b430: sub rsi, rdi
    rsi = t116;

    // 0x18064b433: mov rdi, rbx
    rdi = v4941;

    // 0x18064b436: and rdi, r8
    rdi = t117;

    // 0x18064b439: and rdx, r8
    rdx = t118;

    // 0x18064b43c: and rsi, r8
    rsi = t119;

    // 0x18064b43f: mov rax, r10
    rax = v4384;

    // 0x18064b442: sub rax, r9
    rax = t120;

    // 0x18064b449: or r15, qword ptr [rbp - 0x10]
    r15 = t121;

    // 0x18064b44d: mov r10, r15
    r10 = v5022;

    // 0x18064b450: or r10, r14
    r10 = t122;

    // 0x18064b453: mov rcx, r10
    rcx = v5031;

    // 0x18064b456: imul rcx, rax
    rcx = t123;

    // 0x18064b45a: add rcx, r9
    rcx = t124;

    // 0x18064b461: mov r8, rbx
    r8 = v4941;

    // 0x18064b464: shr r8, 0x28
    r8 = t125;

    // 0x18064b468: mov r11, rbx
    r11 = v4941;

    // 0x18064b46b: shr r11, 0x27
    r11 = t126;

    // 0x18064b46f: and r11d, 0x7df39c
    r11 = t127;

    // 0x18064b47b: seta al
    rax = t128;

    // 0x18064b47e: or eax, r11d
    rax = t129;

    // 0x18064b484: adc r8d, 0
    r8 = t130;

    // 0x18064b48c: mov rdx, qword ptr [rbp - 8]
    rdx = v3785;

    // 0x18064b498: sub r8d, eax
    r8 = t131;

    // 0x18064b49b: add r8d, 0xffbef9ce
    r8 = t132;

    // 0x18064b4a2: shl r8, 0x28
    r8 = t133;

    // 0x18064b4a6: or r8, rsi
    r8 = t134;

    // 0x18064b4a9: mov r11, rbx
    r11 = v4941;

    // 0x18064b4ac: sub r11, r8
    r11 = t135;

    // 0x18064b4af: mov rdx, r11
    rdx = v5182;

    // 0x18064b4b2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3915;

    // 0x18064b4b6: imul rdx, rsi
    rdx = t136;

    // 0x18064b4d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x18064b4d9: xor rcx, r12
    rcx = t137;

    // 0x18064b4dc: mov rax, rcx
    rax = v5219;

    // 0x18064b4df: sub rax, r8
    rax = t138;

    // 0x18064b4e2: add r8, rdx
    r8 = t139;

    // 0x18064b4e5: sub rax, rdx
    rax = t140;

    // 0x18064b4e8: sub r11, rdx
    r11 = t141;

    // 0x18064b4eb: imul rax, r14
    rax = v5244;

    // 0x18064b4ef: add r8, rax
    r8 = t142;

    // 0x18064b4f2: sub r11, rax
    r11 = t143;

    // 0x18064b4f5: imul r11, r15
    r11 = t144;

    // 0x18064b4f9: add r11, r8
    r11 = t145;

    // 0x18064b4fc: mov r8, qword ptr [rbp - 0x68]
    r8 = v2969;

    // 0x18064b500: mov rax, qword ptr [rbp - 0x58]
    rax = v2941;

    // 0x18064b504: sub r8, rax
    r8 = t146;

    // 0x18064b507: imul r8, r10
    r8 = t147;

    // 0x18064b50b: add r8, rax
    r8 = t148;

    // 0x18064b50e: mov r10, rax
    r10 = v5294;

    // 0x18064b511: sub r10, r9
    r10 = t149;

    // 0x18064b514: mov rax, r10
    rax = v5318;

    // 0x18064b517: imul rax, rsi
    rax = t150;

    // 0x18064b51b: add r9, rax
    r9 = t151;

    // 0x18064b51e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5003;

    // 0x18064b522: sub rdx, rax
    rdx = t152;

    // 0x18064b525: sub r10, rax
    r10 = t153;

    // 0x18064b528: imul rdx, r14
    rdx = v5342;

    // 0x18064b52c: add r9, rdx
    r9 = t154;

    // 0x18064b52f: sub r10, rdx
    r10 = t155;

    // 0x18064b532: imul r10, r15
    r10 = t156;

    // 0x18064b536: add r10, r9
    r10 = t157;

    // 0x18064b539: sub rcx, rbx
    rcx = t158;

    // 0x18064b53c: sub r12, rbx
    r12 = t159;

    // 0x18064b53f: imul rcx, r14
    rcx = v5390;

    // 0x18064b547: sub r12, rcx
    r12 = t160;

    // 0x18064b54a: imul r12, r15
    r12 = t161;

    // 0x18064b54e: add r12, rcx
    r12 = t162;

    // 0x18064b551: add r12, rbx
    r12 = t163;

    // 0x18064b56c: imul rdx, r14
    rdx = v5470;

    // 0x18064b575: mov r14, qword ptr [rbp - 8]
    r14 = v5135;

    // 0x18064b584: mov r9, r14
    r9 = v5484;

    // 0x18064b597: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x18064b5d1: mov r9, qword ptr [rbp - 0x80]
    r9 = v4839;

    // 0x18064b5d5: lea r9, [rdi + r9 + 0x3534b]
    r9 = t164;

    // 0x18064b5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5044;

    // 0x18064b5ff: mov r8, qword ptr [rbp - 0x38]
    r8 = v5441;

    // 0x18064b620: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3447;

    // 0x18064b638: add rax, rcx
    rax = v5730;

    // 0x18064b63b: add rsi, qword ptr [rbp - 0x50]
    rsi = v5722;

    // 0x18064b643: mov r10, qword ptr [rbp - 0x10]
    r10 = v4670;

    // 0x18064b647: imul rax, r10
    rax = v5738;

    // 0x18064b651: mov r11, qword ptr [rbp - 0x88]
    r11 = v4699;

    // 0x18064b658: imul rsi, r11
    rsi = t165;

    // 0x18064b65c: add rdx, rsi
    rdx = t166;

    // 0x18064b682: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2794;

    // 0x18064b686: mov rax, qword ptr [rbp - 0x68]
    rax = v2969;

    // 0x18064b68a: sub rax, rdx
    rax = t167;

    // 0x18064b68d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3800;

    // 0x18064b694: sub rax, rsi
    rax = t168;

    // 0x18064b697: add rcx, rax
    rcx = t169;

    // 0x18064b69a: imul rcx, r10
    rcx = v5850;

    // 0x18064b69e: sub r13, rsi
    r13 = t170;

    // 0x18064b6a1: sub r13, rcx
    r13 = t171;

    // 0x18064b6ae: add rax, r13
    rax = t172;

    // 0x18064b6b1: add rsi, rdx
    rsi = t173;

    // 0x18064b6b4: add rsi, rcx
    rsi = t174;

    // 0x18064b6c1: add rcx, rsi
    rcx = t175;

    // 0x18064b6c4: imul rax, r11
    rax = t176;

    // 0x18064b6c8: add rcx, rax
    rcx = t177;

    // 0x18064b6d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2822;

    // 0x18064b6d7: mov rcx, rdx
    rcx = v5828;

    // 0x18064b6f2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3915;

    // 0x18064b6f6: imul rdi, rcx
    rdi = t178;

    // 0x18064b704: imul rax, rcx
    rax = t179;

    // 0x18064b712: add rcx, rax
    rcx = t180;

    // 0x18064b715: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5984;

    // 0x18064b71a: sub rax, rcx
    rax = t181;

    // 0x18064b727: add rdx, rax
    rdx = t182;

    // 0x18064b72a: imul rdx, r10
    rdx = v6006;

    // 0x18064b72e: sub rax, rdx
    rax = t183;

    // 0x18064b73b: add rsi, rax
    rsi = t184;

    // 0x18064b73e: imul rsi, r11
    rsi = t185;

    // 0x18064b742: add rdi, r8
    rdi = t186;

    // 0x18064b745: add rdi, rcx
    rdi = t187;

    // 0x18064b748: add rdi, rdx
    rdi = t188;

    // 0x18064b74b: add rdi, rsi
    rdi = t189;

    // 0x18064b758: add rax, rdi
    rax = t190;

    // 0x18064b75b: add rax, r9
    rax = t191;

    // 0x18064b765: pop rbp
    rbp = v2057;

    // 0x18040431c: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v5951;

    // 0x180404324: mov rax, qword ptr [r12 + 0x170]
    rax = v5790;

    // 0x18040432c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v5918;

    // 0x180e11e77: mov rax, qword ptr [r12]
    rax = v5607;

    // 0x180e11e85: add rcx, rax
    rcx = t192;

    // 0x180e11e96: add rdx, rax
    rdx = t193;

    // 0x180e11ea1: add rcx, qword ptr [r12 + 0x50]
    rcx = t194;

    // 0x180e11eb0: add rax, rcx
    rax = t195;

    // 0x1814d8321: mov rbp, rsp
    rbp = v6197;

    // 0x1814d832b: mov rax, qword ptr [r12]
    rax = v6137;

    // 0x1814d8333: mov rax, qword ptr [r12 + 8]
    rax = v5620;

    // 0x1814d833f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814d8348: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6158;

    // 0x1814d835a: xor rcx, r14
    rcx = t196;

    // 0x1814d8381: seta sil
    rsi = t197;

    // 0x1814d8385: mov r8, rsi
    r8 = v6311;

    // 0x1814d8388: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1814d839a: mov rdx, rax
    rdx = v6319;

    // 0x1814d839d: sub rdx, rcx
    rdx = t198;

    // 0x1814d83aa: add rsi, rdx
    rsi = t199;

    // 0x1814d83ad: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1814d83b9: imul rsi, r8
    rsi = t200;

    // 0x1814d83bd: mov r13, r8
    r13 = v6313;

    // 0x1814d83c4: add rcx, r9
    rcx = t201;

    // 0x1814d83c7: add rcx, rsi
    rcx = t202;

    // 0x1814d83ca: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5284;

    // 0x1814d83d6: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5382;

    // 0x1814d83e5: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1814d83f4: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1814d8403: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1814d8412: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5308;

    // 0x1814d841e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v5666;

    // 0x1814d842a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5790;

    // 0x1814d8436: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1814d8442: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6118;

    // 0x1814d8469: mov rsi, r10
    rsi = v6525;

    // 0x1814d846c: xor rsi, rdx
    rsi = v6527;

    // 0x1814d8473: mov rcx, rsi
    rcx = v6538;

    // 0x1814d847a: mov r11, rsi
    r11 = v6538;

    // 0x1814d848e: mov r8, r10
    r8 = v6525;

    // 0x1814d8491: xor r8, rdi
    r8 = v6567;

    // 0x1814d8498: mov rcx, r8
    rcx = v6578;

    // 0x1814d849f: mov rbx, r8
    rbx = v6578;

    // 0x1814d84c1: xor rdx, r14
    rdx = t203;

    // 0x1814d84ce: sub rsi, rdx
    rsi = t204;

    // 0x1814d84d8: lea rdi, [rsi + rcx]
    rdi = t205;

    // 0x1814d84dc: sub rdi, r9
    rdi = t206;

    // 0x1814d84df: mov r15, r9
    r15 = v6315;

    // 0x1814d8509: mov rbx, r10
    rbx = v6525;

    // 0x1814d850c: xor rbx, r8
    rbx = v6709;

    // 0x1814d8513: mov rcx, rbx
    rcx = v6720;

    // 0x1814d851a: mov r14, rbx
    r14 = v6720;

    // 0x1814d854b: or rcx, r9
    rcx = v6689;

    // 0x1814d855b: mov r9, r10
    r9 = v6525;

    // 0x1814d855e: xor r9, r8
    r9 = v6812;

    // 0x1814d8565: mov rcx, r9
    rcx = v6823;

    // 0x1814d856c: mov r14, r9
    r14 = v6823;

    // 0x1814d85a9: add rsi, rax
    rsi = t207;

    // 0x1814d85ac: imul rdi, rcx
    rdi = v6652;

    // 0x1814d85b0: sub rsi, rdi
    rsi = t208;

    // 0x1814d85b3: add rdx, r15
    rdx = t209;

    // 0x1814d85b6: add rdx, rdi
    rdx = t210;

    // 0x1814d85b9: imul rsi, r13
    rsi = t211;

    // 0x1814d85bd: add rdx, rsi
    rdx = t212;

    // 0x1814d85ca: mov rax, r10
    rax = v6525;

    // 0x1814d85da: add rsi, r10
    rsi = v6981;

    // 0x1814d85e0: mov rcx, r10
    rcx = v6525;

    // 0x1814d85fb: mov r13, qword ptr [rax + rdx]
    r13 = v3447;

    // 0x1814d8614: mov r14, r13
    r14 = v7027;

    // 0x1814d861b: mov rdx, r13
    rdx = v7027;

    // 0x1814d861e: mov rsi, rdi
    rsi = v6970;

    // 0x1814d8624: mov rdi, r13
    rdi = v7027;

    // 0x1814d862d: mov r8, r10
    r8 = v6525;

    // 0x1814d8633: mov rax, r8
    rax = v7103;

    // 0x1814d8675: mov rdi, r10
    rdi = v6525;

    // 0x1814d867b: mov r8, rsi
    r8 = v7075;

    // 0x1814d8681: mov rsi, r13
    rsi = v7027;

    // 0x1814d8684: sub rsi, r10
    rsi = v7250;

    // 0x1814d86d4: mov rdx, r9
    rdx = v7379;

    // 0x1814d86de: mov rcx, rdx
    rcx = v7397;

    // 0x1814d86e5: mov r12, rdx
    r12 = v7397;

    // 0x1814d86f9: mov rsi, r9
    rsi = v7379;

    // 0x1814d8703: mov rcx, rsi
    rcx = v7437;

    // 0x1814d870a: mov rax, rsi
    rax = v7437;

    // 0x1814d8711: shr rax, cl
    rax = v7452;

    // 0x1814d873c: mov r8, r9
    r8 = v7379;

    // 0x1814d8746: mov rcx, r8
    rcx = v7515;

    // 0x1814d874d: mov r10, r8
    r10 = v7515;

    // 0x1814d8782: mov rcx, r9
    rcx = v7587;

    // 0x1814d8789: mov r8, r9
    r8 = v7587;

    // 0x1814d87c4: mov r12, qword ptr [rbp - 0x28]
    r12 = v6904;

    // 0x1814d87c8: or r15, r12
    r15 = v7688;

    // 0x1814d87cb: imul r15, rbx
    r15 = v7056;

    // 0x1814d87cf: mov rax, qword ptr [rbp - 0x70]
    rax = v6315;

    // 0x1814d87e7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6258;

    // 0x1814d87eb: xor rcx, rsi
    rcx = t213;

    // 0x1814d87ee: add rcx, rax
    rcx = t214;

    // 0x1814d87fb: add rbx, rcx
    rbx = t215;

    // 0x1814d8808: xor rcx, rsi
    rcx = t216;

    // 0x1814d880b: add rcx, rax
    rcx = t217;

    // 0x1814d8818: add r14, rcx
    r14 = t218;

    // 0x1814d881b: mov rax, qword ptr [rbp - 0x68]
    rax = v6484;

    // 0x1814d881f: and eax, 1
    rax = t219;

    // 0x1814d8822: imul rbx, rax
    rbx = t220;

    // 0x1814d8826: imul r14, rax
    r14 = t221;

    // 0x1814d883e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6525;

    // 0x1814d8842: xor rsi, rax
    rsi = v7797;

    // 0x1814d8849: mov rcx, rsi
    rcx = v7808;

    // 0x1814d8850: mov rdi, rsi
    rdi = v7808;

    // 0x1814d885a: add rbx, r8
    rbx = t222;

    // 0x1814d885d: add r14, r8
    r14 = t223;

    // 0x1814d8881: mov rdi, r13
    rdi = v7027;

    // 0x1814d888b: mov rcx, rdi
    rcx = v7892;

    // 0x1814d8892: mov rax, rdi
    rax = v7892;

    // 0x1814d88a9: mov r10, r13
    r10 = v7027;

    // 0x1814d88b3: mov rcx, r10
    rcx = v7939;

    // 0x1814d88ba: mov rdi, r10
    rdi = v7939;

    // 0x1814d88dc: mov r9, r13
    r9 = v7027;

    // 0x1814d88e6: mov rcx, r9
    rcx = v8001;

    // 0x1814d88ed: mov r10, r9
    r10 = v8001;

    // 0x1814d8922: mov r9, r10
    r9 = v8066;

    // 0x1814d8925: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7036;

    // 0x1814d892f: mov r11, qword ptr [rbp - 0x38]
    r11 = v6313;

    // 0x1814d8933: imul r9, r11
    r9 = t224;

    // 0x1814d8937: imul rbx, r11
    rbx = t225;

    // 0x1814d893b: imul r14, r11
    r14 = t226;

    // 0x1814d893f: imul r8, r12
    r8 = v7873;

    // 0x1814d894c: mov rcx, qword ptr [r9 + rcx]
    rcx = v3447;

    // 0x1814d896d: mov rdi, r13
    rdi = v7027;

    // 0x1814d8977: mov rcx, rdi
    rcx = v8161;

    // 0x1814d897e: mov r9, rdi
    r9 = v8161;

    // 0x1814d8988: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6458;

    // 0x1814d89b1: mov rdi, rcx
    rdi = v8235;

    // 0x1814d89c9: mov rcx, r13
    rcx = v8264;

    // 0x1814d89d0: mov rsi, r13
    rsi = v8264;

    // 0x1814d89f8: add rax, r8
    rax = v8102;

    // 0x1814d8a05: mov r14, qword ptr [rbp - 0x40]
    r14 = v6497;

    // 0x1814d8a09: mov rdi, r14
    rdi = v8343;

    // 0x1814d8a0c: xor rdi, rdx
    rdi = t227;

    // 0x1814d8a0f: imul rdi, rdx
    rdi = t228;

    // 0x1814d8a13: mov rcx, rdi
    rcx = v8354;

    // 0x1814d8a16: shr rcx, 0x3c
    rcx = t229;

    // 0x1814d8a1a: mov rsi, rdi
    rsi = v8354;

    // 0x1814d8a1d: shr rsi, 0x20
    rsi = t230;

    // 0x1814d8a21: shr rsi, cl
    rsi = t231;

    // 0x1814d8a2e: mov r9, r14
    r9 = v8343;

    // 0x1814d8a31: xor r9, r8
    r9 = t232;

    // 0x1814d8a34: imul r9, r8
    r9 = t233;

    // 0x1814d8a38: mov rcx, r9
    rcx = v8394;

    // 0x1814d8a3b: shr rcx, 0x3c
    rcx = t234;

    // 0x1814d8a3f: mov r10, r9
    r10 = v8394;

    // 0x1814d8a42: shr r10, 0x20
    r10 = t235;

    // 0x1814d8a46: shr r10, cl
    r10 = t236;

    // 0x1814d8a49: xor rsi, rdi
    rsi = t237;

    // 0x1814d8a4c: imul rsi, rdx
    rsi = t238;

    // 0x1814d8a50: xor r10, r9
    r10 = t239;

    // 0x1814d8a53: imul r10, r8
    r10 = t240;

    // 0x1814d8a57: xor r10, rsi
    r10 = t241;

    // 0x1814d8a64: xor r9, r10
    r9 = t242;

    // 0x1814d8a71: mov rdi, r14
    rdi = v8343;

    // 0x1814d8a74: xor rdi, rdx
    rdi = t243;

    // 0x1814d8a77: imul rdi, rdx
    rdi = t244;

    // 0x1814d8a7b: mov rcx, rdi
    rcx = v8472;

    // 0x1814d8a7e: shr rcx, 0x3c
    rcx = t245;

    // 0x1814d8a82: mov r8, rdi
    r8 = v8472;

    // 0x1814d8a85: shr r8, 0x20
    r8 = t246;

    // 0x1814d8a89: shr r8, cl
    r8 = t247;

    // 0x1814d8a8c: xor r8, rdi
    r8 = t248;

    // 0x1814d8a8f: imul r8, rdx
    r8 = t249;

    // 0x1814d8a93: xor r8, rsi
    r8 = t250;

    // 0x1814d8aa0: xor rcx, r8
    rcx = t251;

    // 0x1814d8aa3: mov edx, r11d
    rdx = t252;

    // 0x1814d8aa6: and dl, byte ptr [rbp - 0x50]
    rdx = t253;

    // 0x1814d8ab6: movzx edx, dl
    rdx = t254;

    // 0x1814d8abd: imul rbx, rdx
    rbx = t255;

    // 0x1814d8ac1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6484;

    // 0x1814d8ac5: mov edi, edx
    rdi = t256;

    // 0x1814d8ac7: and dil, r11b
    rdi = t257;

    // 0x1814d8aca: lea r8, [rax + rbx]
    r8 = t258;

    // 0x1814d8ad8: sub rdx, r8
    rdx = t259;

    // 0x1814d8adb: movzx edi, dil
    rdi = t260;

    // 0x1814d8ae6: imul rdx, rdi
    rdx = t261;

    // 0x1814d8aea: or rcx, r9
    rcx = t262;

    // 0x1814d8aed: sete dil
    rdi = t263;

    // 0x1814d8af1: and dil, r11b
    rdi = t264;

    // 0x1814d8afe: mov r10, r14
    r10 = v8343;

    // 0x1814d8b01: xor r10, r9
    r10 = t265;

    // 0x1814d8b04: imul r10, r9
    r10 = t266;

    // 0x1814d8b08: mov rcx, r10
    rcx = v8637;

    // 0x1814d8b0b: shr rcx, 0x3c
    rcx = t267;

    // 0x1814d8b0f: mov r11, r10
    r11 = v8637;

    // 0x1814d8b12: shr r11, 0x20
    r11 = t268;

    // 0x1814d8b16: shr r11, cl
    r11 = t269;

    // 0x1814d8b19: xor r11, r10
    r11 = t270;

    // 0x1814d8b1c: imul r11, r9
    r11 = t271;

    // 0x1814d8b20: xor r11, rsi
    r11 = t272;

    // 0x1814d8b36: sete r15b
    r15 = t273;

    // 0x1814d8b3a: movzx ecx, dil
    rcx = t274;

    // 0x1814d8b3e: and r15d, ecx
    r15 = t275;

    // 0x1814d8b4b: mov r10, r14
    r10 = v8343;

    // 0x1814d8b4e: xor r10, rdi
    r10 = t276;

    // 0x1814d8b51: imul r10, rdi
    r10 = t277;

    // 0x1814d8b55: mov rcx, r10
    rcx = v8721;

    // 0x1814d8b58: shr rcx, 0x3c
    rcx = t278;

    // 0x1814d8b5c: mov r9, r10
    r9 = v8721;

    // 0x1814d8b5f: shr r9, 0x20
    r9 = t279;

    // 0x1814d8b63: shr r9, cl
    r9 = t280;

    // 0x1814d8b66: xor r9, r10
    r9 = t281;

    // 0x1814d8b69: imul r9, rdi
    r9 = t282;

    // 0x1814d8b6d: xor r9, rsi
    r9 = t283;

    // 0x1814d8b70: sub r9, rax
    r9 = t284;

    // 0x1814d8b73: sub r9, rbx
    r9 = t285;

    // 0x1814d8b76: sub r9, rdx
    r9 = t286;

    // 0x1814d8b83: add rax, r9
    rax = t287;

    // 0x1814d8b86: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6219;

    // 0x1814d8b8a: add rcx, r8
    rcx = t288;

    // 0x1814d8b8d: add rcx, rdx
    rcx = t289;

    // 0x1814d8b9a: add rdx, rcx
    rdx = t290;

    // 0x1814d8b9d: imul rax, r15
    rax = t291;

    // 0x1814d8ba1: add rdx, rax
    rdx = t292;

    // 0x1814d8bb0: mov rdx, rcx
    rdx = v8853;

    // 0x1814d8be7: or rcx, rdi
    rcx = v8934;

    // 0x1814d8bea: mov r13, qword ptr [rbp - 0x58]
    r13 = v6525;

    // 0x1814d8bf1: mov rsi, rdx
    rsi = v8950;

    // 0x1814d8bf4: or rsi, rax
    rsi = v8855;

    // 0x1814d8bf7: add rax, rdx
    rax = v8855;

    // 0x1814d8c06: add rdx, rsi
    rdx = v8969;

    // 0x1814d8c1d: or rdx, rdi
    rdx = v9026;

    // 0x1814d8c23: mov r8, qword ptr [rbp - 0x60]
    r8 = v7675;

    // 0x1814d8c2b: lea r10, [rcx + r8]
    r10 = v8941;

    // 0x1814d8c2f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6245;

    // 0x1814d8c33: sub r11, r10
    r11 = t293;

    // 0x1814d8c36: mov rsi, r11
    rsi = v9065;

    // 0x1814d8c39: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9073;

    // 0x1814d8c3e: sub rdx, r8
    rdx = v9047;

    // 0x1814d8c41: sub rdx, rsi
    rdx = t294;

    // 0x1814d8c49: sub r11, rsi
    r11 = t295;

    // 0x1814d8c4c: sub r11, rdx
    r11 = v9099;

    // 0x1814d8c59: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6258;

    // 0x1814d8c5d: xor rax, rbx
    rax = t296;

    // 0x1814d8c6a: add r9, rax
    r9 = t297;

    // 0x1814d8c77: xor rdi, rbx
    rdi = t298;

    // 0x1814d8c88: add rax, rdi
    rax = t299;

    // 0x1814d8c8b: and r9, rax
    r9 = t300;

    // 0x1814d8c8e: sub r9, r10
    r9 = t301;

    // 0x1814d8c91: sub r9, rsi
    r9 = t302;

    // 0x1814d8c94: add rsi, rcx
    rsi = t303;

    // 0x1814d8c97: add rsi, r8
    rsi = v9186;

    // 0x1814d8c9a: mov rdi, r11
    rdi = v9107;

    // 0x1814d8c9d: mov rcx, r11
    rcx = v9107;

    // 0x1814d8ca0: imul rcx, qword ptr [rbp - 0x80]
    rcx = t304;

    // 0x1814d8ca5: sub r9, rcx
    r9 = t305;

    // 0x1814d8ca8: sub r9, rdx
    r9 = v9210;

    // 0x1814d8cab: add rsi, rdx
    rsi = v9194;

    // 0x1814d8cae: sub rdi, rcx
    rdi = t306;

    // 0x1814d8cb1: add rsi, rcx
    rsi = t307;

    // 0x1814d8cb4: imul r9, qword ptr [rbp - 0x88]
    r9 = t308;

    // 0x1814d8cbc: sub rdi, r9
    rdi = t309;

    // 0x1814d8cbf: add rsi, r9
    rsi = t310;

    // 0x1814d8cc2: imul rdi, r15
    rdi = t311;

    // 0x1814d8cc6: mov r10, rdi
    r10 = v9270;

    // 0x1814d8cd3: mov r8, r13
    r8 = v8948;

    // 0x1814d8cd6: xor r8, rdi
    r8 = v9276;

    // 0x1814d8cdd: mov rcx, r8
    rcx = v9287;

    // 0x1814d8ce4: mov rdx, r8
    rdx = v9287;

    // 0x1814d8cee: add rsi, r10
    rsi = t312;

    // 0x1814d8d02: xor r13, rdi
    r13 = v9335;

    // 0x1814d8d09: mov rcx, r13
    rcx = v9344;

    // 0x1814d8d10: mov r9, r13
    r9 = v9344;

    // 0x1814d8d42: mov rdi, rdx
    rdi = v9413;

    // 0x1814d8d45: mov r10, qword ptr [rbp - 0x78]
    r10 = v6471;

    // 0x1814d8d49: and rdi, r10
    rdi = t313;

    // 0x1814d8d4c: add rdi, rdi
    rdi = t314;

    // 0x1814d8d4f: lea rcx, [rdx + r10]
    rcx = t315;

    // 0x1814d8d53: mov r11, rdx
    r11 = v9413;

    // 0x1814d8d5a: mov rdx, rcx
    rdx = v9440;

    // 0x1814d8d5d: sub rcx, rdi
    rcx = t316;

    // 0x1814d8d60: mov rdi, r10
    rdi = v9423;

    // 0x1814d8d63: shr rdi, 0x24
    rdi = t317;

    // 0x1814d8d67: mov r8, r11
    r8 = v9442;

    // 0x1814d8d6e: and edi, r8d
    rdi = t318;

    // 0x1814d8d71: mov r8, r10
    r8 = v9423;

    // 0x1814d8d7e: and r8, r14
    r8 = t319;

    // 0x1814d8d81: and rdx, r14
    rdx = t320;

    // 0x1814d8d84: mov r9, r10
    r9 = v9423;

    // 0x1814d8d87: shr r9, 0x25
    r9 = t321;

    // 0x1814d8d92: adc r11d, r9d
    r11 = t322;

    // 0x1814d8d95: and rcx, r14
    rcx = t323;

    // 0x1814d8d9b: sbb r11d, edi
    r11 = t324;

    // 0x1814d8d9e: mov r14, qword ptr [rbp - 0x90]
    r14 = v5531;

    // 0x1814d8da5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8834;

    // 0x1814d8db0: shl r11, 0x25
    r11 = t325;

    // 0x1814d8db4: or r11, rcx
    r11 = t326;

    // 0x1814d8db7: mov rdx, r11
    rdx = v9599;

    // 0x1814d8dcb: xor rcx, rbx
    rcx = t327;

    // 0x1814d8dd8: add rsi, rcx
    rsi = t328;

    // 0x1814d8ddb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6696;

    // 0x1814d8ddf: or rcx, qword ptr [rbp - 0x98]
    rcx = v6887;

    // 0x1814d8de6: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6783;

    // 0x1814d8ded: mov r11, qword ptr [rbp - 0x10]
    r11 = v8235;

    // 0x1814d8df1: or rcx, r11
    rcx = v9654;

    // 0x1814d8df8: xor rsi, r10
    rsi = t329;

    // 0x1814d8dfb: sub rsi, rdx
    rsi = t330;

    // 0x1814d8e02: add rsi, rdx
    rsi = v9606;

    // 0x1814d8e0f: xor rdx, rbx
    rdx = t331;

    // 0x1814d8e12: mov r12, qword ptr [rbp - 0x70]
    r12 = v6315;

    // 0x1814d8e16: lea rdi, [rdx + r12]
    rdi = t332;

    // 0x1814d8e21: sub rdi, rsi
    rdi = t333;

    // 0x1814d8e24: mov ecx, ebx
    rcx = t334;

    // 0x1814d8e26: xor cl, 0x19
    rcx = t335;

    // 0x1814d8e29: add cl, 0x64
    rcx = t336;

    // 0x1814d8e2c: shr rax, cl
    rax = t337;

    // 0x1814d8e39: add rdi, rcx
    rdi = t338;

    // 0x1814d8e3c: mov r13, qword ptr [rbp - 0x80]
    r13 = v8550;

    // 0x1814d8e40: imul rdi, r13
    rdi = t339;

    // 0x1814d8e44: sub rax, rsi
    rax = t340;

    // 0x1814d8e47: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6393;

    // 0x1814d8e4e: sub r8, rsi
    r8 = t341;

    // 0x1814d8e51: lea rcx, [rsi + rdi]
    rcx = t342;

    // 0x1814d8e55: sub rax, rdi
    rax = t343;

    // 0x1814d8e58: sub r8, rdi
    r8 = t344;

    // 0x1814d8e5b: mov r10, qword ptr [rbp - 0x88]
    r10 = v8593;

    // 0x1814d8e62: imul rax, r10
    rax = t345;

    // 0x1814d8e66: add rcx, rax
    rcx = t346;

    // 0x1814d8e69: sub r8, rax
    r8 = t347;

    // 0x1814d8e6c: mov r9, r15
    r9 = v8703;

    // 0x1814d8e6f: imul r8, r15
    r8 = t348;

    // 0x1814d8e73: add r8, rcx
    r8 = t349;

    // 0x1814d8e7a: mov rax, qword ptr [rbp - 0xe0]
    rax = v7252;

    // 0x1814d8e96: mov rcx, rax
    rcx = v9869;

    // 0x1814d8e99: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7321;

    // 0x1814d8eba: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7675;

    // 0x1814d8ec2: mov r15, rsi
    r15 = v9927;

    // 0x1814d8ec5: add rax, rcx
    rax = v9905;

    // 0x1814d8ec8: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6232;

    // 0x1814d8ecf: sub rdi, rax
    rdi = t350;

    // 0x1814d8ed2: imul rdi, qword ptr [rbp - 0x28]
    rdi = v9953;

    // 0x1814d8ed7: add rcx, rdi
    rcx = v9961;

    // 0x1814d8eda: sub r15, rcx
    r15 = t351;

    // 0x1814d8ee7: xor rsi, rbx
    rsi = t352;

    // 0x1814d8ef4: add rcx, rsi
    rcx = t353;

    // 0x1814d8ef7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6432;

    // 0x1814d8efe: sub rsi, rax
    rsi = t354;

    // 0x1814d8f01: sub rsi, rdi
    rsi = t355;

    // 0x1814d8f04: xor rcx, qword ptr [rbp - 0x78]
    rcx = t356;

    // 0x1814d8f08: sub rcx, rax
    rcx = t357;

    // 0x1814d8f0b: sub rcx, rdi
    rcx = t358;

    // 0x1814d8f0e: mov r8, qword ptr [rbp - 0x100]
    r8 = v6406;

    // 0x1814d8f15: sub r8, rax
    r8 = t359;

    // 0x1814d8f18: sub r8, rdi
    r8 = t360;

    // 0x1814d8f1b: add rdi, rax
    rdi = t361;

    // 0x1814d8f22: sub rsi, r15
    rsi = v10010;

    // 0x1814d8f25: sub rcx, r15
    rcx = v10033;

    // 0x1814d8f28: mov rax, r8
    rax = v10051;

    // 0x1814d8f2b: sub rax, r15
    rax = v10087;

    // 0x1814d8f2e: add rdi, r15
    rdi = v10059;

    // 0x1814d8f31: imul rsi, r13
    rsi = t362;

    // 0x1814d8f35: mov r11, r13
    r11 = v9768;

    // 0x1814d8f38: sub rcx, rsi
    rcx = t363;

    // 0x1814d8f3b: sub rax, rsi
    rax = t364;

    // 0x1814d8f3e: add rdi, rsi
    rdi = t365;

    // 0x1814d8f41: mov rsi, r10
    rsi = v9810;

    // 0x1814d8f44: imul rcx, r10
    rcx = t366;

    // 0x1814d8f48: sub rax, rcx
    rax = t367;

    // 0x1814d8f4b: add rdi, rcx
    rdi = t368;

    // 0x1814d8f4e: mov r15, r9
    r15 = v9832;

    // 0x1814d8f58: imul rax, r9
    rax = t369;

    // 0x1814d8f5c: add rdi, rax
    rdi = t370;

    // 0x1814d8f66: mov rax, qword ptr [rbp - 0x110]
    rax = v6419;

    // 0x1814d8f6d: sub rax, r12
    rax = t371;

    // 0x1814d8f70: sub rax, rdx
    rax = t372;

    // 0x1814d8f73: mov r13d, ebx
    r13 = t373;

    // 0x1814d8f76: xor bl, 0x8e
    rbx = t374;

    // 0x1814d8f79: add bl, 0x86
    rbx = t375;

    // 0x1814d8f7c: mov ecx, ebx
    rcx = t376;

    // 0x1814d8f7e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8122;

    // 0x1814d8f82: shr rdx, cl
    rdx = t377;

    // 0x1814d8f85: mov r8, qword ptr [rbp - 0x58]
    r8 = v6525;

    // 0x1814d8f89: mov r10, r8
    r10 = v10241;

    // 0x1814d8f99: add r12, rax
    r12 = t378;

    // 0x1814d8f9c: mov rcx, rdx
    rcx = v10234;

    // 0x1814d8f9f: sub r10, rdx
    r10 = t379;

    // 0x1814d8fa2: mov rax, qword ptr [rbp - 0x60]
    rax = v7675;

    // 0x1814d8faa: add rcx, rax
    rcx = v10262;

    // 0x1814d8fad: sub r8, rcx
    r8 = t380;

    // 0x1814d8fb0: mov r9, rcx
    r9 = v10278;

    // 0x1814d8fb3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6904;

    // 0x1814d8fb7: imul r8, rcx
    r8 = v10286;

    // 0x1814d8fbb: add rax, r8
    rax = v10298;

    // 0x1814d8fbe: sub r10, rax
    r10 = t381;

    // 0x1814d8fc1: mov rax, qword ptr [rbp - 0x30]
    rax = v6696;

    // 0x1814d8fc5: or rax, qword ptr [rbp - 0xa0]
    rax = v6783;

    // 0x1814d8fcc: mov rdi, r11
    rdi = v10109;

    // 0x1814d8fcf: mov rbx, rsi
    rbx = v10135;

    // 0x1814d8fd2: or r11, rsi
    r11 = t382;

    // 0x1814d8fd5: or r11, r15
    r11 = t383;

    // 0x1814d8fd8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6887;

    // 0x1814d8fdf: or rdx, r11
    rdx = v10338;

    // 0x1814d8fe2: or rax, rdx
    rax = v10347;

    // 0x1814d8fe5: mov r14, qword ptr [rbp - 0x10]
    r14 = v8235;

    // 0x1814d8fed: or rax, r14
    rax = v10354;

    // 0x1814d8ff4: or r14, rcx
    r14 = v10296;

    // 0x1814d8ffb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6445;

    // 0x1814d9002: sub rdx, r9
    rdx = t384;

    // 0x1814d9005: sub rdx, r8
    rdx = t385;

    // 0x1814d9008: sub rdx, r10
    rdx = v10413;

    // 0x1814d900b: mov rsi, rdx
    rsi = v10421;

    // 0x1814d900e: imul rsi, rdi
    rsi = t386;

    // 0x1814d901c: imul rax, r14
    rax = v10435;

    // 0x1814d902d: imul rcx, rdi
    rcx = t387;

    // 0x1814d9031: not r13b
    r13 = t388;

    // 0x1814d9034: or r13b, byte ptr [rbp - 1]
    r13 = t389;

    // 0x1814d9038: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8135;

    // 0x1814d903f: sub rdi, r9
    rdi = t390;

    // 0x1814d9042: mov r14, r9
    r14 = v10294;

    // 0x1814d9045: sub rdi, r8
    rdi = t391;

    // 0x1814d9048: sub rdi, r10
    rdi = v10476;

    // 0x1814d904b: sub rdi, rsi
    rdi = t392;

    // 0x1814d904e: imul rdi, rbx
    rdi = t393;

    // 0x1814d9052: mov r9, rdi
    r9 = v10500;

    // 0x1814d9055: sub rax, rcx
    rax = t394;

    // 0x1814d9062: add rdi, rax
    rdi = t395;

    // 0x1814d9065: imul rdi, rbx
    rdi = t396;

    // 0x1814d9069: mov r15d, ebx
    r15 = t260;

    // 0x1814d906c: or r15b, r13b
    r15 = t397;

    // 0x1814d906f: movzx ebx, r15b
    rbx = t398;

    // 0x1814d9073: and ebx, 1
    rbx = t399;

    // 0x1814d9076: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9832;

    // 0x1814d907d: or rbx, r15
    rbx = t400;

    // 0x1814d9080: imul rbx, r12
    rbx = t401;

    // 0x1814d9084: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9712;

    // 0x1814d9095: add r13, r12
    r13 = t402;

    // 0x1814d9098: add r13, rbx
    r13 = t403;

    // 0x1814d909b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5531;

    // 0x1814d90a9: add r8, r14
    r8 = t404;

    // 0x1814d90ac: add r8, r10
    r8 = v10595;

    // 0x1814d90af: sub rdx, rsi
    rdx = t405;

    // 0x1814d90b2: add r8, rsi
    r8 = t406;

    // 0x1814d90b5: sub rdx, r9
    rdx = t407;

    // 0x1814d90b8: add r8, r9
    r8 = t408;

    // 0x1814d90bb: imul rdx, r15
    rdx = t409;

    // 0x1814d90bf: add r8, rdx
    r8 = t410;

    // 0x1814d90c9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6471;

    // 0x1814d90cd: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9599;

    // 0x1814d90d4: sub rsi, r8
    rsi = t411;

    // 0x1814d90d7: imul rsi, qword ptr [rbp - 0x30]
    rsi = t412;

    // 0x1814d90dc: add rsi, r8
    rsi = t413;

    // 0x1814d90e6: mov r12, rbx
    r12 = v10582;

    // 0x1814d90f7: mov r8, qword ptr [rbp - 0x120]
    r8 = v6510;

    // 0x1814d90fe: add r8, rsi
    r8 = v10705;

    // 0x1814d9106: add rsi, qword ptr [rbp - 0x68]
    rsi = t414;

    // 0x1814d910a: sub rsi, r8
    rsi = v10727;

    // 0x1814d910d: imul rsi, r11
    rsi = t415;

    // 0x1814d9111: add r8, qword ptr [rbp - 0x40]
    r8 = v9413;

    // 0x1814d9115: add r8, rsi
    r8 = t416;

    // 0x1814d9129: imul rsi, qword ptr [rbp - 0x10]
    rsi = v10774;

    // 0x1814d9135: sub rax, rdi
    rax = t417;

    // 0x1814d9142: add rax, rdx
    rax = t418;

    // 0x1814d9145: imul rax, r15
    rax = t419;

    // 0x1814d9149: add rcx, rsi
    rcx = t420;

    // 0x1814d914c: add rcx, rdi
    rcx = t421;

    // 0x1814d914f: add rcx, rax
    rcx = t422;

    // 0x1814d9152: add rcx, qword ptr [rbp - 0x18]
    rcx = t423;

    // 0x1814d9160: add rax, rcx
    rax = t424;

    // 0x1814d916a: pop rbp
    rbp = v6102;

    // 0x1803b64e7: mov rsp, r12
    rsp = v10701;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5620;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9316;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9838;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10174;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10574;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10647;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5308;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10682;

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
    rax = v10755;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10892;

    // 0x180198970: mov r8, rcx
    r8 = v10892;

    // 0x180198973: imul r8, rax
    r8 = t425;

    // 0x180198977: mov r14, r8
    r14 = v11030;

    // 0x18019897a: shr r14, 0x20
    r14 = t426;

    // 0x18019897e: mov rcx, r8
    rcx = v11030;

    // 0x180198981: shr rcx, 0x3c
    rcx = t427;

    // 0x180198985: shr r14, cl
    r14 = t428;

    // 0x180198988: mov rsi, rdx
    rsi = v10894;

    // 0x18019898b: xor r14, r8
    r14 = t429;

    // 0x18019898e: imul r14, rax
    r14 = t430;

    // 0x180198992: xor r14, rdi
    r14 = t431;

    // 0x18019899f: imul rax, r14
    rax = t432;

    // 0x1801989aa: neg rax
    rax = t433;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t434;

    // 0x1801989c6: neg rax
    rax = t435;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t436;

    // 0x1801989e2: neg rax
    rax = t437;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t438;

    // 0x180198a01: xor r8, rdi
    r8 = t439;

    // 0x180198a04: xor r8, rax
    r8 = t440;

    // 0x180198a11: imul rax, r14
    rax = t441;

    // 0x180198a1c: sub r9, rax
    r9 = t442;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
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
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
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
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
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
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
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
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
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
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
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

    // 0x180408bfb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c2d58c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c2d59d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18064acd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18064ace7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x18064acf0: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t527;
    *(uint8_t*)0x7fff001fee06 = t528;
    *(uint8_t*)0x7fff001fee05 = t529;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint8_t*)0x7fff001fee03 = t531;
    *(uint8_t*)0x7fff001fee02 = t532;
    *(uint8_t*)0x7fff001fee01 = t533;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x18064acfe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x18064ad24: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x473af457a4aaf866;

    // 0x18064ad50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t534;
    *(uint8_t*)0x7fff001feda6 = t535;
    *(uint8_t*)0x7fff001feda5 = t536;
    *(uint8_t*)0x7fff001feda4 = t537;
    *(uint8_t*)0x7fff001feda3 = t538;
    *(uint8_t*)0x7fff001feda2 = t539;
    *(uint8_t*)0x7fff001feda1 = t540;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x18064ad61: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x18064ad6f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t541;
    *(uint8_t*)0x7fff001fedde = t542;
    *(uint8_t*)0x7fff001feddd = t543;
    *(uint8_t*)0x7fff001feddc = t544;
    *(uint8_t*)0x7fff001feddb = t545;
    *(uint8_t*)0x7fff001fedda = t546;
    *(uint8_t*)0x7fff001fedd9 = t547;
    *(uint64_t*)0x7fff001fedd8 = v2941;

    // 0x18064ad7a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t548;
    *(uint8_t*)0x7fff001fee2e = t549;
    *(uint8_t*)0x7fff001fee2d = t550;
    *(uint8_t*)0x7fff001fee2c = t551;
    *(uint8_t*)0x7fff001fee2b = t552;
    *(uint8_t*)0x7fff001fee2a = t553;
    *(uint8_t*)0x7fff001fee29 = t554;
    *(uint64_t*)0x7fff001fee28 = v2954;

    // 0x18064ad8c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t555;
    *(uint8_t*)0x7fff001fedce = t556;
    *(uint8_t*)0x7fff001fedcd = t557;
    *(uint8_t*)0x7fff001fedcc = t558;
    *(uint8_t*)0x7fff001fedcb = t559;
    *(uint8_t*)0x7fff001fedca = t560;
    *(uint8_t*)0x7fff001fedc9 = t561;
    *(uint64_t*)0x7fff001fedc8 = v2969;

    // 0x18064ad9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t562;
    *(uint8_t*)0x7fff001fedfe = t563;
    *(uint8_t*)0x7fff001fedfd = t564;
    *(uint8_t*)0x7fff001fedfc = t565;
    *(uint8_t*)0x7fff001fedfb = t566;
    *(uint8_t*)0x7fff001fedfa = t567;
    *(uint8_t*)0x7fff001fedf9 = t568;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x18064ada9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2997;

    // 0x18064adb7: mov qword ptr [r9 + rdx], rax
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v2954;

    // 0x18064adef: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v2967;

    // 0x18064ae27: mov qword ptr [r8 + rdx], rcx
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x18064ae5f: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedbf = t562;
    *(uint8_t*)0x7fff001fedbe = t563;
    *(uint8_t*)0x7fff001fedbd = t564;
    *(uint8_t*)0x7fff001fedbc = t565;
    *(uint8_t*)0x7fff001fedbb = t566;
    *(uint8_t*)0x7fff001fedba = t567;
    *(uint8_t*)0x7fff001fedb9 = t568;
    *(uint64_t*)0x7fff001fedb8 = v2984;

    // 0x18064ae97: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fedbf = t527;
    *(uint8_t*)0x7fff001fedbe = t528;
    *(uint8_t*)0x7fff001fedbd = t529;
    *(uint8_t*)0x7fff001fedbc = t530;
    *(uint8_t*)0x7fff001fedbb = t531;
    *(uint8_t*)0x7fff001fedba = t532;
    *(uint8_t*)0x7fff001fedb9 = t533;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x18064aec2: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2865;

    // 0x18064aed6: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fedbf = t555;
    *(uint8_t*)0x7fff001fedbe = t556;
    *(uint8_t*)0x7fff001fedbd = t557;
    *(uint8_t*)0x7fff001fedbc = t558;
    *(uint8_t*)0x7fff001fedbb = t559;
    *(uint8_t*)0x7fff001fedba = t560;
    *(uint8_t*)0x7fff001fedb9 = t561;
    *(uint64_t*)0x7fff001fedb8 = v2969;

    // 0x18064aef4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x18064af27: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3417;

    // 0x18064af45: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa1;
    *(uint8_t*)0x7fff001fed8e = 0x7;
    *(uint8_t*)0x7fff001fed8d = 0x6e;
    *(uint8_t*)0x7fff001fed8c = 0xc7;
    *(uint8_t*)0x7fff001fed8b = 0x99;
    *(uint8_t*)0x7fff001fed8a = 0x2f;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v3447;

    // 0x18064af4f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3466;

    // 0x18064af6a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3499;

    // 0x18064af82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdad597f134f09b4;

    // 0x18064b060: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2e = t577;
    *(uint8_t*)0x7fff001fee2d = t578;
    *(uint8_t*)0x7fff001fee2c = t579;
    *(uint8_t*)0x7fff001fee2b = t580;
    *(uint8_t*)0x7fff001fee2a = t581;
    *(uint8_t*)0x7fff001fee29 = t582;
    *(uint64_t*)0x7fff001fee28 = v3785;

    // 0x18064b067: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t583;
    *(uint8_t*)0x7fff001fed96 = t584;
    *(uint8_t*)0x7fff001fed95 = t585;
    *(uint8_t*)0x7fff001fed94 = t586;
    *(uint8_t*)0x7fff001fed93 = t587;
    *(uint8_t*)0x7fff001fed92 = t588;
    *(uint8_t*)0x7fff001fed91 = t589;
    *(uint64_t*)0x7fff001fed90 = v3800;

    // 0x18064b0bb: cmp r11, rax
    *(bytes<0>*)<sym> = t590;

    // 0x18064b0c6: and eax, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x18064b0cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t592;
    *(uint8_t*)0x7fff001fedf6 = t593;
    *(uint8_t*)0x7fff001fedf5 = t594;
    *(uint8_t*)0x7fff001fedf4 = t595;
    *(uint8_t*)0x7fff001fedf3 = t596;
    *(uint8_t*)0x7fff001fedf2 = t597;
    *(uint8_t*)0x7fff001fedf1 = t598;
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x18064b185: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3545;

    // 0x18064b18f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4145;

    // 0x18064b1da: mov qword ptr [rdi + r10], rcx
    *(uint64_t*)0x7fff001fedb8 = v4228;

    // 0x18064b1f7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ec6372d57f1bfc4;

    // 0x18064b348: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4670;

    // 0x18064b35d: and r15d, r13d
    *(bytes<0>*)<sym> = t599;

    // 0x18064b3b6: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t600;
    *(uint8_t*)0x7fff001fedae = t601;
    *(uint8_t*)0x7fff001fedad = t602;
    *(uint8_t*)0x7fff001fedac = t603;
    *(uint8_t*)0x7fff001fedab = t604;
    *(uint8_t*)0x7fff001fedaa = t605;
    *(uint8_t*)0x7fff001feda9 = t606;
    *(uint64_t*)0x7fff001feda8 = v4699;

    // 0x18064b3c0: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t607;
    *(uint8_t*)0x7fff001fedb6 = t608;
    *(uint8_t*)0x7fff001fedb5 = t609;
    *(uint8_t*)0x7fff001fedb4 = t610;
    *(uint8_t*)0x7fff001fedb3 = t611;
    *(uint8_t*)0x7fff001fedb2 = t612;
    *(uint8_t*)0x7fff001fedb1 = t613;
    *(uint64_t*)0x7fff001fedb0 = v4839;

    // 0x18064b3e5: cmp rsi, rax
    *(bytes<0>*)<sym> = t614;

    // 0x18064b3e8: adc r9d, 0
    *(bytes<0>*)<sym> = t615;

    // 0x18064b3fe: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fedb8 = v4903;

    // 0x18064b445: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v5003;

    // 0x18064b45d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t623;
    *(uint8_t*)0x7fff001fee1e = t624;
    *(uint8_t*)0x7fff001fee1d = t625;
    *(uint8_t*)0x7fff001fee1c = t626;
    *(uint8_t*)0x7fff001fee1b = t627;
    *(uint8_t*)0x7fff001fee1a = t628;
    *(uint8_t*)0x7fff001fee19 = t629;
    *(uint64_t*)0x7fff001fee18 = v5044;

    // 0x18064b46f: and r11d, 0x7df39c
    *(bytes<0>*)<sym> = t630;

    // 0x18064b478: cmp rsi, rdx
    *(bytes<0>*)<sym> = t631;

    // 0x18064b47e: or eax, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x18064b481: cmp rdx, rdi
    *(bytes<0>*)<sym> = t633;

    // 0x18064b484: adc r8d, 0
    *(bytes<0>*)<sym> = t634;

    // 0x18064b494: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5135;

    // 0x18064b498: sub r8d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x18064b49b: add r8d, 0xffbef9ce
    *(bytes<0>*)<sym> = t636;

    // 0x18064b543: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4932;

    // 0x18064b554: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t637;
    *(uint8_t*)0x7fff001fedfe = t638;
    *(uint8_t*)0x7fff001fedfd = t639;
    *(uint8_t*)0x7fff001fedfc = t640;
    *(uint8_t*)0x7fff001fedfb = t641;
    *(uint8_t*)0x7fff001fedfa = t642;
    *(uint8_t*)0x7fff001fedf9 = t643;
    *(uint64_t*)0x7fff001fedf8 = v5441;

    // 0x18064b58e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5b6: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5c5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5dd: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v5607;

    // 0x18064b5e5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v5620;

    // 0x18064b5ea: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t658;
    *(uint8_t*)0x7fff001feebe = t659;
    *(uint8_t*)0x7fff001feebd = t660;
    *(uint8_t*)0x7fff001feebc = t661;
    *(uint8_t*)0x7fff001feebb = t662;
    *(uint8_t*)0x7fff001feeba = t663;
    *(uint8_t*)0x7fff001feeb9 = t664;
    *(uint64_t*)0x7fff001feeb8 = v5284;

    // 0x18064b5ef: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t665;
    *(uint8_t*)0x7fff001feec6 = t666;
    *(uint8_t*)0x7fff001feec5 = t667;
    *(uint8_t*)0x7fff001feec4 = t668;
    *(uint8_t*)0x7fff001feec3 = t669;
    *(uint8_t*)0x7fff001feec2 = t670;
    *(uint8_t*)0x7fff001feec1 = t671;
    *(uint64_t*)0x7fff001feec0 = v5382;

    // 0x18064b5f7: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t672;
    *(uint8_t*)0x7fff001fef36 = t673;
    *(uint8_t*)0x7fff001fef35 = t674;
    *(uint8_t*)0x7fff001fef34 = t675;
    *(uint8_t*)0x7fff001fef33 = t676;
    *(uint8_t*)0x7fff001fef32 = t677;
    *(uint8_t*)0x7fff001fef31 = t678;
    *(uint64_t*)0x7fff001fef30 = v5308;

    // 0x18064b603: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t679;
    *(uint8_t*)0x7fff001fef66 = t680;
    *(uint8_t*)0x7fff001fef65 = t681;
    *(uint8_t*)0x7fff001fef64 = t682;
    *(uint8_t*)0x7fff001fef63 = t683;
    *(uint8_t*)0x7fff001fef62 = t684;
    *(uint8_t*)0x7fff001fef61 = t685;
    *(uint64_t*)0x7fff001fef60 = v5666;

    // 0x18064b65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v5790;

    // 0x18064b6cb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t693;
    *(uint8_t*)0x7fff001fefde = t694;
    *(uint8_t*)0x7fff001fefdd = t695;
    *(uint8_t*)0x7fff001fefdc = t696;
    *(uint8_t*)0x7fff001fefdb = t697;
    *(uint8_t*)0x7fff001fefda = t698;
    *(uint8_t*)0x7fff001fefd9 = t699;
    *(uint64_t*)0x7fff001fefd8 = v5918;

    // 0x18064b6ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5951;

    // 0x180404334: xchg qword ptr [rbx], rax
    *(uint8_t*)0x13e7 = t700;
    *(uint8_t*)0x13e6 = t701;
    *(uint8_t*)0x13e5 = t702;
    *(uint8_t*)0x13e4 = t703;
    *(uint8_t*)0x13e3 = t704;
    *(uint8_t*)0x13e2 = t705;
    *(uint8_t*)0x13e1 = t706;
    *(uint64_t*)0x13e0 = v6104;

    // 0x180404337: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6118;

    // 0x180e11e88: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v6137;

    // 0x180e11e99: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t714;
    *(uint8_t*)0x7fff001fefe6 = t715;
    *(uint8_t*)0x7fff001fefe5 = t716;
    *(uint8_t*)0x7fff001fefe4 = t717;
    *(uint8_t*)0x7fff001fefe3 = t718;
    *(uint8_t*)0x7fff001fefe2 = t719;
    *(uint8_t*)0x7fff001fefe1 = t720;
    *(uint64_t*)0x7fff001fefe0 = v6158;

    // 0x1814d8320: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3d;
    *(uint8_t*)0x7fff001fee31 = 0x16;
    *(uint64_t*)0x7fff001fee30 = v6102;

    // 0x1814d832f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t721;
    *(uint8_t*)0x7fff001fee1e = t722;
    *(uint8_t*)0x7fff001fee1d = t723;
    *(uint8_t*)0x7fff001fee1c = t724;
    *(uint8_t*)0x7fff001fee1b = t725;
    *(uint8_t*)0x7fff001fee1a = t726;
    *(uint8_t*)0x7fff001fee19 = t727;
    *(uint64_t*)0x7fff001fee18 = v6219;

    // 0x1814d8338: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t728;
    *(uint8_t*)0x7fff001fed2e = t729;
    *(uint8_t*)0x7fff001fed2d = t730;
    *(uint8_t*)0x7fff001fed2c = t731;
    *(uint8_t*)0x7fff001fed2b = t732;
    *(uint8_t*)0x7fff001fed2a = t733;
    *(uint8_t*)0x7fff001fed29 = t734;
    *(uint64_t*)0x7fff001fed28 = v6232;

    // 0x1814d8344: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t735;
    *(uint8_t*)0x7fff001fedee = t736;
    *(uint8_t*)0x7fff001feded = t737;
    *(uint8_t*)0x7fff001fedec = t738;
    *(uint8_t*)0x7fff001fedeb = t739;
    *(uint8_t*)0x7fff001fedea = t740;
    *(uint8_t*)0x7fff001fede9 = t741;
    *(uint64_t*)0x7fff001fede8 = v6245;

    // 0x1814d8367: cmp r14, rax
    *(bytes<0>*)<sym> = t742;

    // 0x1814d836a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t743;
    *(uint8_t*)0x7fff001fee2f = t743;

    // 0x1814d837a: cmp r14, rax
    *(bytes<0>*)<sym> = t744;

    // 0x1814d837d: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t745;
    *(uint8_t*)0x7fff001fede6 = t746;
    *(uint8_t*)0x7fff001fede5 = t747;
    *(uint8_t*)0x7fff001fede4 = t748;
    *(uint8_t*)0x7fff001fede3 = t749;
    *(uint8_t*)0x7fff001fede2 = t750;
    *(uint8_t*)0x7fff001fede1 = t751;
    *(uint64_t*)0x7fff001fede0 = v6258;

    // 0x1814d83b2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v6347;

    // 0x1814d83c0: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6313;

    // 0x1814d83cf: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t752;
    *(uint8_t*)0x7fff001fed46 = t753;
    *(uint8_t*)0x7fff001fed45 = t754;
    *(uint8_t*)0x7fff001fed44 = t755;
    *(uint8_t*)0x7fff001fed43 = t756;
    *(uint8_t*)0x7fff001fed42 = t757;
    *(uint8_t*)0x7fff001fed41 = t758;
    *(uint64_t*)0x7fff001fed40 = v6393;

    // 0x1814d83de: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t759;
    *(uint8_t*)0x7fff001fed36 = t760;
    *(uint8_t*)0x7fff001fed35 = t761;
    *(uint8_t*)0x7fff001fed34 = t762;
    *(uint8_t*)0x7fff001fed33 = t763;
    *(uint8_t*)0x7fff001fed32 = t764;
    *(uint8_t*)0x7fff001fed31 = t765;
    *(uint64_t*)0x7fff001fed30 = v6406;

    // 0x1814d83ed: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t766;
    *(uint8_t*)0x7fff001fed26 = t767;
    *(uint8_t*)0x7fff001fed25 = t768;
    *(uint8_t*)0x7fff001fed24 = t769;
    *(uint8_t*)0x7fff001fed23 = t770;
    *(uint8_t*)0x7fff001fed22 = t771;
    *(uint8_t*)0x7fff001fed21 = t772;
    *(uint64_t*)0x7fff001fed20 = v6419;

    // 0x1814d83fc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t773;
    *(uint8_t*)0x7fff001fed3e = t774;
    *(uint8_t*)0x7fff001fed3d = t775;
    *(uint8_t*)0x7fff001fed3c = t776;
    *(uint8_t*)0x7fff001fed3b = t777;
    *(uint8_t*)0x7fff001fed3a = t778;
    *(uint8_t*)0x7fff001fed39 = t779;
    *(uint64_t*)0x7fff001fed38 = v6432;

    // 0x1814d840b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t780;
    *(uint8_t*)0x7fff001fed1e = t781;
    *(uint8_t*)0x7fff001fed1d = t782;
    *(uint8_t*)0x7fff001fed1c = t783;
    *(uint8_t*)0x7fff001fed1b = t784;
    *(uint8_t*)0x7fff001fed1a = t785;
    *(uint8_t*)0x7fff001fed19 = t786;
    *(uint64_t*)0x7fff001fed18 = v6445;

    // 0x1814d841a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t787;
    *(uint8_t*)0x7fff001fee26 = t788;
    *(uint8_t*)0x7fff001fee25 = t789;
    *(uint8_t*)0x7fff001fee24 = t790;
    *(uint8_t*)0x7fff001fee23 = t791;
    *(uint8_t*)0x7fff001fee22 = t792;
    *(uint8_t*)0x7fff001fee21 = t793;
    *(uint64_t*)0x7fff001fee20 = v6458;

    // 0x1814d8426: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t794;
    *(uint8_t*)0x7fff001fedbe = t795;
    *(uint8_t*)0x7fff001fedbd = t796;
    *(uint8_t*)0x7fff001fedbc = t797;
    *(uint8_t*)0x7fff001fedbb = t798;
    *(uint8_t*)0x7fff001fedba = t799;
    *(uint8_t*)0x7fff001fedb9 = t800;
    *(uint64_t*)0x7fff001fedb8 = v6471;

    // 0x1814d8432: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t801;
    *(uint8_t*)0x7fff001fedce = t802;
    *(uint8_t*)0x7fff001fedcd = t803;
    *(uint8_t*)0x7fff001fedcc = t804;
    *(uint8_t*)0x7fff001fedcb = t805;
    *(uint8_t*)0x7fff001fedca = t806;
    *(uint8_t*)0x7fff001fedc9 = t807;
    *(uint64_t*)0x7fff001fedc8 = v6484;

    // 0x1814d843e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t808;
    *(uint8_t*)0x7fff001fedf6 = t809;
    *(uint8_t*)0x7fff001fedf5 = t810;
    *(uint8_t*)0x7fff001fedf4 = t811;
    *(uint8_t*)0x7fff001fedf3 = t812;
    *(uint8_t*)0x7fff001fedf2 = t813;
    *(uint8_t*)0x7fff001fedf1 = t814;
    *(uint64_t*)0x7fff001fedf0 = v6497;

    // 0x1814d844a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6510;

    // 0x1814d84e2: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v6315;

    // 0x1814d84fb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6696;

    // 0x1814d8542: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6783;

    // 0x1814d858d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d8594: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6887;

    // 0x1814d85a5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6904;

    // 0x1814d85e7: cmp rsi, rax
    *(bytes<0>*)<sym> = v6991;

    // 0x1814d8606: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7036;

    // 0x1814d8639: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d8643: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x1866d073e5;

    // 0x1814d8658: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1814d865b: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v5531;

    // 0x1814d8671: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6525;

    // 0x1814d8687: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa1;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0x6e;
    *(uint8_t*)0x7fff001fed54 = 0xc7;
    *(uint8_t*)0x7fff001fed53 = 0x99;
    *(uint8_t*)0x7fff001fed52 = 0x2f;
    *(uint8_t*)0x7fff001fed51 = 0x8c;
    *(uint64_t*)0x7fff001fed50 = v7252;

    // 0x1814d8691: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0x99;
    *(uint8_t*)0x7fff001fed4a = 0x2f;
    *(uint8_t*)0x7fff001fed49 = 0x8c;
    *(uint64_t*)0x7fff001fed48 = v7271;

    // 0x1814d8698: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d869f: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814d86aa: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0x3b;
    *(uint64_t*)0x7fff001fed60 = v7321;

    // 0x1814d87c0: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7675;

    // 0x1814d881f: and eax, 1
    *(bytes<0>*)<sym> = t815;

    // 0x1814d8950: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xa1;
    *(uint8_t*)0x7fff001fee16 = 0x7;
    *(uint8_t*)0x7fff001fee15 = 0x6e;
    *(uint8_t*)0x7fff001fee14 = 0xc7;
    *(uint8_t*)0x7fff001fee13 = 0x99;
    *(uint8_t*)0x7fff001fee12 = 0x2f;
    *(uint8_t*)0x7fff001fee11 = 0x8c;
    *(uint64_t*)0x7fff001fee10 = v8122;

    // 0x1814d8958: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v8135;

    // 0x1814d898c: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fed87 = t816;
    *(uint8_t*)0x7fff001fed86 = t817;
    *(uint8_t*)0x7fff001fed85 = t818;
    *(uint8_t*)0x7fff001fed84 = t819;
    *(uint8_t*)0x7fff001fed83 = t820;
    *(uint8_t*)0x7fff001fed82 = t821;
    *(uint8_t*)0x7fff001fed81 = t822;
    *(uint64_t*)0x7fff001fed80 = v8190;

    // 0x1814d89a4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x34e57e9f66798cfb;

    // 0x1814d89b4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8235;

    // 0x1814d8aa3: mov edx, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x1814d8ab6: movzx edx, dl
    *(bytes<0>*)<sym> = t824;
    *(bytes<0>*)<sym> = t825;

    // 0x1814d8ab9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t826;
    *(uint8_t*)0x7fff001fedb6 = t827;
    *(uint8_t*)0x7fff001fedb5 = t828;
    *(uint8_t*)0x7fff001fedb4 = t829;
    *(uint8_t*)0x7fff001fedb3 = t830;
    *(uint8_t*)0x7fff001fedb2 = t831;
    *(uint8_t*)0x7fff001fedb1 = t832;
    *(uint64_t*)0x7fff001fedb0 = v8550;

    // 0x1814d8ac5: mov edi, edx
    *(bytes<0>*)<sym> = t833;

    // 0x1814d8adb: movzx edi, dil
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x1814d8adf: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t836;
    *(uint8_t*)0x7fff001fedae = t837;
    *(uint8_t*)0x7fff001fedad = t838;
    *(uint8_t*)0x7fff001fedac = t839;
    *(uint8_t*)0x7fff001fedab = t840;
    *(uint8_t*)0x7fff001fedaa = t841;
    *(uint8_t*)0x7fff001feda9 = t842;
    *(uint64_t*)0x7fff001feda8 = v8593;

    // 0x1814d8b2d: cmp r11, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x1814d8b3a: movzx ecx, dil
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x1814d8b3e: and r15d, ecx
    *(bytes<0>*)<sym> = t846;

    // 0x1814d8ba4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t847;
    *(uint8_t*)0x7fff001fee1e = t848;
    *(uint8_t*)0x7fff001fee1d = t849;
    *(uint8_t*)0x7fff001fee1c = t850;
    *(uint8_t*)0x7fff001fee1b = t851;
    *(uint8_t*)0x7fff001fee1a = t852;
    *(uint8_t*)0x7fff001fee19 = t853;
    *(uint64_t*)0x7fff001fee18 = v8834;

    // 0x1814d8bbf: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814d8bd0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x992f8dff;

    // 0x1814d8bff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814d8c10: cmp rax, rdx
    *(bytes<0>*)<sym> = v8961;

    // 0x1814d8d31: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x2c;
    *(uint8_t*)0x7fff001fedee = 0xa3;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0x7;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0xd1;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v9393;

    // 0x1814d8d56: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0xf6;
    *(uint8_t*)0x7fff001fedf5 = 0x63;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0x66;
    *(uint8_t*)0x7fff001fedf2 = 0xb8;
    *(uint8_t*)0x7fff001fedf1 = 0x4f;
    *(uint64_t*)0x7fff001fedf0 = v9413;

    // 0x1814d8d6e: and edi, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x1814d8d8f: cmp rdx, r8
    *(bytes<0>*)<sym> = t855;

    // 0x1814d8d92: adc r11d, r9d
    *(bytes<0>*)<sym> = t856;

    // 0x1814d8d98: cmp rdx, rcx
    *(bytes<0>*)<sym> = t857;

    // 0x1814d8d9b: sbb r11d, edi
    *(bytes<0>*)<sym> = t858;

    // 0x1814d8da9: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t859;
    *(uint8_t*)0x7fff001fee46 = t860;
    *(uint8_t*)0x7fff001fee45 = t861;
    *(uint8_t*)0x7fff001fee44 = t862;
    *(uint8_t*)0x7fff001fee43 = t863;
    *(uint8_t*)0x7fff001fee42 = t864;
    *(uint8_t*)0x7fff001fee41 = t865;
    *(uint64_t*)0x7fff001fee40 = v9568;

    // 0x1814d8dac: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t866;
    *(uint8_t*)0x7fff001fee7e = t867;
    *(uint8_t*)0x7fff001fee7d = t868;
    *(uint8_t*)0x7fff001fee7c = t869;
    *(uint8_t*)0x7fff001fee7b = t870;
    *(uint8_t*)0x7fff001fee7a = t871;
    *(uint8_t*)0x7fff001fee79 = t872;
    *(uint64_t*)0x7fff001fee78 = v9316;

    // 0x1814d8dba: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t873;
    *(uint8_t*)0x7fff001fed76 = t874;
    *(uint8_t*)0x7fff001fed75 = t875;
    *(uint8_t*)0x7fff001fed74 = t876;
    *(uint8_t*)0x7fff001fed73 = t877;
    *(uint8_t*)0x7fff001fed72 = t878;
    *(uint8_t*)0x7fff001fed71 = t879;
    *(uint64_t*)0x7fff001fed70 = v9599;

    // 0x1814d8df4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9656;

    // 0x1814d8e1a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t880;
    *(uint8_t*)0x7fff001fed6e = t881;
    *(uint8_t*)0x7fff001fed6d = t882;
    *(uint8_t*)0x7fff001fed6c = t883;
    *(uint8_t*)0x7fff001fed6b = t884;
    *(uint8_t*)0x7fff001fed6a = t885;
    *(uint8_t*)0x7fff001fed69 = t886;
    *(uint64_t*)0x7fff001fed68 = v9712;

    // 0x1814d8e24: mov ecx, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x1814d8e76: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t888;
    *(uint8_t*)0x7fff001feebe = t889;
    *(uint8_t*)0x7fff001feebd = t890;
    *(uint8_t*)0x7fff001feebc = t891;
    *(uint8_t*)0x7fff001feebb = t892;
    *(uint8_t*)0x7fff001feeba = t893;
    *(uint8_t*)0x7fff001feeb9 = t894;
    *(uint64_t*)0x7fff001feeb8 = v9838;

    // 0x1814d8e92: cmp rax, 0x27
    *(bytes<0>*)<sym> = 0x7992f8c1a;

    // 0x1814d8f51: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t895;
    *(uint8_t*)0x7fff001fed7e = t896;
    *(uint8_t*)0x7fff001fed7d = t897;
    *(uint8_t*)0x7fff001fed7c = t898;
    *(uint8_t*)0x7fff001fed7b = t899;
    *(uint8_t*)0x7fff001fed7a = t900;
    *(uint8_t*)0x7fff001fed79 = t901;
    *(uint64_t*)0x7fff001fed78 = v9832;

    // 0x1814d8f5f: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t902;
    *(uint8_t*)0x7fff001feec6 = t903;
    *(uint8_t*)0x7fff001feec5 = t904;
    *(uint8_t*)0x7fff001feec4 = t905;
    *(uint8_t*)0x7fff001feec3 = t906;
    *(uint8_t*)0x7fff001feec2 = t907;
    *(uint8_t*)0x7fff001feec1 = t908;
    *(uint64_t*)0x7fff001feec0 = v10174;

    // 0x1814d8f73: mov r13d, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x1814d8f7c: mov ecx, ebx
    *(bytes<0>*)<sym> = t909;

    // 0x1814d8ff0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t910;
    *(uint8_t*)0x7fff001fee06 = t911;
    *(uint8_t*)0x7fff001fee05 = t912;
    *(uint8_t*)0x7fff001fee04 = t913;
    *(uint8_t*)0x7fff001fee03 = t914;
    *(uint8_t*)0x7fff001fee02 = t915;
    *(uint8_t*)0x7fff001fee01 = t916;
    *(uint64_t*)0x7fff001fee00 = v10367;

    // 0x1814d8ff7: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10385;

    // 0x1814d906f: movzx ebx, r15b
    *(bytes<0>*)<sym> = t917;
    *(bytes<0>*)<sym> = t918;

    // 0x1814d9073: and ebx, 1
    *(bytes<0>*)<sym> = t919;

    // 0x1814d90a2: mov qword ptr [rbx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t920;
    *(uint8_t*)0x7fff001feee6 = t921;
    *(uint8_t*)0x7fff001feee5 = t922;
    *(uint8_t*)0x7fff001feee4 = t923;
    *(uint8_t*)0x7fff001feee3 = t924;
    *(uint8_t*)0x7fff001feee2 = t925;
    *(uint8_t*)0x7fff001feee1 = t926;
    *(uint64_t*)0x7fff001feee0 = v10574;

    // 0x1814d90c2: mov qword ptr [rbx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t927;
    *(uint8_t*)0x7fff001fef0e = t928;
    *(uint8_t*)0x7fff001fef0d = t929;
    *(uint8_t*)0x7fff001fef0c = t930;
    *(uint8_t*)0x7fff001fef0b = t931;
    *(uint8_t*)0x7fff001fef0a = t932;
    *(uint8_t*)0x7fff001fef09 = t933;
    *(uint64_t*)0x7fff001fef08 = v10647;

    // 0x1814d90df: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t934;
    *(uint8_t*)0x7fff001fef66 = t935;
    *(uint8_t*)0x7fff001fef65 = t936;
    *(uint8_t*)0x7fff001fef64 = t937;
    *(uint8_t*)0x7fff001fef63 = t938;
    *(uint8_t*)0x7fff001fef62 = t939;
    *(uint8_t*)0x7fff001fef61 = t940;
    *(uint64_t*)0x7fff001fef60 = v10682;

    // 0x1814d9118: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t941;
    *(uint8_t*)0x7fff001fefb6 = t942;
    *(uint8_t*)0x7fff001fefb5 = t943;
    *(uint8_t*)0x7fff001fefb4 = t944;
    *(uint8_t*)0x7fff001fefb3 = t945;
    *(uint8_t*)0x7fff001fefb2 = t946;
    *(uint8_t*)0x7fff001fefb1 = t947;
    *(uint64_t*)0x7fff001fefb0 = v10755;

    // 0x1803b64ea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803b64ef;

    // 0x1803b64f7: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803b64fc;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t948;
    *(uint8_t*)0x7fff001feff6 = t949;
    *(uint8_t*)0x7fff001feff5 = t950;
    *(uint8_t*)0x7fff001feff4 = t951;
    *(uint8_t*)0x7fff001feff3 = t952;
    *(uint8_t*)0x7fff001feff2 = t953;
    *(uint8_t*)0x7fff001feff1 = t954;
    *(uint64_t*)0x7fff001feff0 = v10900;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t955;
    *(uint8_t*)0x7fff001fefee = t956;
    *(uint8_t*)0x7fff001fefed = t957;
    *(uint8_t*)0x7fff001fefec = t958;
    *(uint8_t*)0x7fff001fefeb = t959;
    *(uint8_t*)0x7fff001fefea = t960;
    *(uint8_t*)0x7fff001fefe9 = t961;
    *(uint64_t*)0x7fff001fefe8 = v10904;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t962;
    *(uint8_t*)0x7fff001fefe6 = t963;
    *(uint8_t*)0x7fff001fefe5 = t964;
    *(uint8_t*)0x7fff001fefe4 = t965;
    *(uint8_t*)0x7fff001fefe3 = t966;
    *(uint8_t*)0x7fff001fefe2 = t967;
    *(uint8_t*)0x7fff001fefe1 = t968;
    *(uint64_t*)0x7fff001fefe0 = v10920;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v10878;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t976;
    *(uint8_t*)0x7fff001fefd6 = t977;
    *(uint8_t*)0x7fff001fefd5 = t978;
    *(uint8_t*)0x7fff001fefd4 = t979;
    *(uint8_t*)0x7fff001fefd3 = t980;
    *(uint8_t*)0x7fff001fefd2 = t981;
    *(uint8_t*)0x7fff001fefd1 = t982;
    *(uint64_t*)0x7fff001fefd0 = v10912;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xf74c582c874d34da: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t983;
    *(uint8_t*)0x5c5897c6460dd94c = t983;

    // 0xf74c582c874d34dc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t984;
    *(uint8_t*)0x5c5897c6460dd94c = t984;

    // 0xf74c582c874d34de: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t985;
    *(uint8_t*)0x5c5897c6460dd94c = t985;

    // 0xf74c582c874d34e0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t986;
    *(uint8_t*)0x5c5897c6460dd94c = t986;

    // 0xf74c582c874d34e2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t987;
    *(uint8_t*)0x5c5897c6460dd94c = t987;

    // 0xf74c582c874d34e4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t988;
    *(uint8_t*)0x5c5897c6460dd94c = t988;

    // 0xf74c582c874d34e6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t989;
    *(uint8_t*)0x5c5897c6460dd94c = t989;

    // 0xf74c582c874d34e8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t990;
    *(uint8_t*)0x5c5897c6460dd94c = t990;

    // 0xf74c582c874d34ea: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t991;
    *(uint8_t*)0x5c5897c6460dd94c = t991;

    // 0xf74c582c874d34ec: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t992;
    *(uint8_t*)0x5c5897c6460dd94c = t992;

    // 0xf74c582c874d34ee: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t993;
    *(uint8_t*)0x5c5897c6460dd94c = t993;

    // 0xf74c582c874d34f0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t994;
    *(uint8_t*)0x5c5897c6460dd94c = t994;

    // 0xf74c582c874d34f2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t995;
    *(uint8_t*)0x5c5897c6460dd94c = t995;

    // 0xf74c582c874d34f4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t996;
    *(uint8_t*)0x5c5897c6460dd94c = t996;

    // 0xf74c582c874d34f6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t997;
    *(uint8_t*)0x5c5897c6460dd94c = t997;

    // 0xf74c582c874d34f8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t998;
    *(uint8_t*)0x5c5897c6460dd94c = t998;

    // 0xf74c582c874d34fa: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t999;
    *(uint8_t*)0x5c5897c6460dd94c = t999;

    // 0xf74c582c874d34fc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1000;
    *(uint8_t*)0x5c5897c6460dd94c = t1000;

    // 0xf74c582c874d34fe: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1001;
    *(uint8_t*)0x5c5897c6460dd94c = t1001;

    // 0xf74c582c874d3500: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1002;
    *(uint8_t*)0x5c5897c6460dd94c = t1002;

    // 0xf74c582c874d3502: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1003;
    *(uint8_t*)0x5c5897c6460dd94c = t1003;

    // 0xf74c582c874d3504: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1004;
    *(uint8_t*)0x5c5897c6460dd94c = t1004;

    // 0xf74c582c874d3506: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1005;
    *(uint8_t*)0x5c5897c6460dd94c = t1005;

    // 0xf74c582c874d3508: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1006;
    *(uint8_t*)0x5c5897c6460dd94c = t1006;

    // 0xf74c582c874d350a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1007;
    *(uint8_t*)0x5c5897c6460dd94c = t1007;

    // 0xf74c582c874d350c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1008;
    *(uint8_t*)0x5c5897c6460dd94c = t1008;

    // 0xf74c582c874d350e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1009;
    *(uint8_t*)0x5c5897c6460dd94c = t1009;

    // 0xf74c582c874d3510: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1010;
    *(uint8_t*)0x5c5897c6460dd94c = t1010;

    // 0xf74c582c874d3512: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1011;
    *(uint8_t*)0x5c5897c6460dd94c = t1011;

    // 0xf74c582c874d3514: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1012;
    *(uint8_t*)0x5c5897c6460dd94c = t1012;

    // 0xf74c582c874d3516: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1013;
    *(uint8_t*)0x5c5897c6460dd94c = t1013;

    // 0xf74c582c874d3518: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1014;
    *(uint8_t*)0x5c5897c6460dd94c = t1014;

    // 0xf74c582c874d351a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1015;
    *(uint8_t*)0x5c5897c6460dd94c = t1015;

    // 0xf74c582c874d351c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1016;
    *(uint8_t*)0x5c5897c6460dd94c = t1016;

    // 0xf74c582c874d351e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1017;
    *(uint8_t*)0x5c5897c6460dd94c = t1017;

    // 0xf74c582c874d3520: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1018;
    *(uint8_t*)0x5c5897c6460dd94c = t1018;

    // 0xf74c582c874d3522: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1019;
    *(uint8_t*)0x5c5897c6460dd94c = t1019;

    // 0xf74c582c874d3524: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1020;
    *(uint8_t*)0x5c5897c6460dd94c = t1020;

    // 0xf74c582c874d3526: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1021;
    *(uint8_t*)0x5c5897c6460dd94c = t1021;

    // 0xf74c582c874d3528: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1022;
    *(uint8_t*)0x5c5897c6460dd94c = t1022;

    // 0xf74c582c874d352a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t1023;
    *(uint8_t*)0x5c5897c6460dd94c = t1023;
```
