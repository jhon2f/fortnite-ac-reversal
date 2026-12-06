# Devirtualized pseudocode — chain bdll_1803a7b25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7b25` |
| seed | `0xdd667a16fd8005a3` |
| insns_emulated | `4238` |
| expected_insns | `1887` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7b0e0c1664b7d841` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1771 |
| raw mem_writes | 6474 |
| stmts after lifting | 3859 |
| constant-only writes before fold | 1833 |
| constant-only writes after fold  | 1833 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1215 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x7b0e0c1664b7c6cf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0x7b0e0c1664b7d843
```

## CSE common sub-expressions

```
    t1 = (v3177 & v2829)
    t2 = (v3179 * 0x2)
    t3 = (v3081 + v2829)
    t4 = (v3208 - v3206)
    t5 = (v3231 >> 0x25)
    t6 = zext<?>(v3251)
    t7 = (v3210 & v3259)
    t8 = (v2829 >> 0x26)
    t9 = zext<?>(v3297)
   t10 = (v3212 & v3259)
   t11 = zext<?>(v3321)
   t12 = (v3322 << 0x26)
   t13 = (v3330 | v3306)
   t14 = (v3079 - v2927)
   t15 = (v3407 + v3400)
   t16 = (v3423 + v3415)
   t17 = concat(extract<63:8>(v3244), 0x0)
   t18 = (v4262 ^ v4258)
   t19 = (v4264 * v4258)
   t20 = (v4275 >> 0x3c)
   t21 = (v4284 >> 0x20)
   t22 = (v4286 >> (zext<64>(extract<7:0>(v4277)) & 0x3f))
   t23 = (v4293 ^ v4271)
   t24 = (v4309 ^ v4307)
   t25 = (v4311 * v4307)
   t26 = (v4322 >> 0x3c)
   t27 = (v4331 >> 0x20)
   t28 = (v4333 >> (zext<64>(extract<7:0>(v4324)) & 0x3f))
   t29 = (v4300 * v4258)
   t30 = (v4340 ^ v4318)
   t31 = (v4351 * v4307)
   t32 = (v4358 ^ v4347)
   t33 = (v4371 ^ v4369)
   t34 = (v4373 * v4369)
   t35 = (v4384 >> 0x3c)
   t36 = (v4393 >> 0x20)
   t37 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t38 = (v4409 ^ v4362)
   t39 = (v4402 ^ v4380)
   t40 = (v4418 * v4369)
   t41 = (v4425 ^ v4347)
   t42 = (v4436 ^ v4429)
   t43 = (v4438 | v4411)
   t44 = (v4454 ^ v4452)
   t45 = (v4456 * v4452)
   t46 = (v4467 >> 0x3c)
   t47 = (v4476 >> 0x20)
   t48 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t49 = (v4485 ^ v4463)
   t50 = (v4492 * v4452)
   t51 = (v4499 ^ v4347)
   t52 = (v4510 ^ v4503)
   t53 = (v4512 | v4445)
   t54 = concat(0x0, ((v4582 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4586)
   t56 = (v4596 ^ v4594)
   t57 = (v4598 * v4594)
   t58 = (v4609 >> 0x3c)
   t59 = (v4618 >> 0x20)
   t60 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t61 = (v4627 ^ v4605)
   t62 = (v4634 * v4594)
   t63 = (v4641 ^ v4347)
   t64 = (v4663 - v4250)
   t65 = (v4665 - v4566)
   t66 = (v4681 + v4673)
   t67 = (v4695 ^ v4691)
   t68 = (v4697 * v4691)
   t69 = (v4708 >> 0x3c)
   t70 = (v4717 >> 0x20)
   t71 = (v4719 >> (zext<64>(extract<7:0>(v4710)) & 0x3f))
   t72 = (v4726 ^ v4704)
   t73 = (v4742 ^ v4740)
   t74 = (v4744 * v4740)
   t75 = (v4755 >> 0x3c)
   t76 = (v4764 >> 0x20)
   t77 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t78 = (v4733 * v4691)
   t79 = (v4773 ^ v4751)
   t80 = (v4784 * v4740)
   t81 = (v4780 ^ v4791)
   t82 = (v4804 ^ v4802)
   t83 = (v4806 * v4802)
   t84 = (v4817 >> 0x3c)
   t85 = (v4826 >> 0x20)
   t86 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t87 = (v4842 ^ v4795)
   t88 = (v4835 ^ v4813)
   t89 = (v4851 * v4802)
   t90 = (v4858 ^ v4791)
   t91 = (v4869 ^ v4862)
   t92 = (v4871 | v4844)
   t93 = (v4887 ^ v4885)
   t94 = (v4889 * v4885)
   t95 = (v4900 >> 0x3c)
   t96 = (v4909 >> 0x20)
   t97 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t98 = (v4918 ^ v4896)
   t99 = (v4925 * v4885)
  t100 = (v4932 ^ v4791)
  t101 = (v4943 ^ v4936)
  t102 = (v4683 * v4587)
  t103 = (v4566 + v4952)
  t104 = (v4978 + v4250)
  t105 = (v4988 - v4980)
  t106 = (v4945 | v4878)
  t107 = concat(0x0, ((v5027 == 1) ? 0x1 : 0x0))
  t108 = (v4693 ^ v5031)
  t109 = (v5033 * v5031)
  t110 = (v5044 >> 0x3c)
  t111 = (v5053 >> 0x20)
  t112 = zext<?>(v5062)
  t113 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
  t114 = zext<?>(v5072)
  t115 = (v5065 ^ v5040)
  t116 = (v5080 * v5031)
  t117 = (v5087 ^ v4791)
  t118 = (v5091 - v4250)
  t119 = (v5098 - v4566)
  t120 = (v5106 - v4952)
  t121 = (v5114 - v5011)
  t122 = (v5130 + v5122)
  t123 = (v4980 + v5140)
  t124 = (v5142 + v5011)
  t125 = (v5158 + v5150)
  t126 = (v5132 * v5073)
  t127 = (v5160 + v5168)
  t128 = (v5189 - v5191)
  t129 = (v5201 | v4587)
  t130 = (v5212 | v5073)
  t131 = (v5219 | v5203)
  t132 = (v5193 * v5237)
  t133 = (v5244 + v5191)
  t134 = (v5383 - v5376)
  t135 = (v5385 * v5248)
  t136 = (v5406 + v5376)
  t137 = (v5442 - v5440)
  t138 = (v5444 - v5433)
  t139 = (v5462 + v5460)
  t140 = (v5464 * v5393)
  t141 = (v5482 + v5490)
  t142 = (v5588 * v5233)
  t143 = (v5578 - v5598)
  t144 = (v5610 + v5602)
  t145 = (v5624 | v5073)
  t146 = (v5631 | v5596)
  t147 = (v5652 - v5654)
  t148 = (v5645 * v5656)
  t149 = (v5664 + v5654)
  t150 = (v5696 - v5689)
  t151 = (v5706 + v5698)
  t152 = (v5708 * v5726)
  t153 = (v5718 + v5728)
  t154 = -(v5753)
  t155 = (v5755 * v5726)
  t156 = (v5763 + v5753)
  t157 = (v5815 + v4645)
  t158 = (v5817 * v4587)
  t159 = (v5843 + v5825)
  t160 = (v5602 - v5620)
  t161 = (v5884 + v5876)
  t162 = (v5886 * v5073)
  t163 = (v5906 + v5598)
  t164 = (v5914 + v5620)
  t165 = (v5922 + v5894)
  t166 = (v5938 + v5930)
  t167 = (v5940 + v5172)
  t168 = (v6073 + v6056)
  t169 = (v6111 - v6101)
  t170 = (v6123 + v6115)
  t171 = zext<?>(v6729)
  t172 = zext<?>(v6753)
  t173 = zext<?>(v6756)
  t174 = zext<?>(v6761)
  t175 = (v6770 >> 0x17)
  t176 = zext<?>(v6788)
  t177 = zext<?>(v6798)
  t178 = zext<?>(v6801)
  t179 = zext<?>(v6809)
  t180 = zext<?>(v6817)
  t181 = (v6834 >> 0x18)
  t182 = zext<?>(v6843)
  t183 = zext<?>(v6846)
  t184 = concat(0x0, (((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6888)
  t187 = zext<?>(v6899)
  t188 = zext<?>(v6907)
  t189 = zext<?>(v6916)
  t190 = zext<?>(v6925)
  t191 = (v6917 << 0x18)
  t192 = (v6818 | v6933)
  t193 = (v6956 >> 0x2f)
  t194 = (v6727 >> 0x30)
  t195 = concat(0x0, (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7014)
  t197 = concat(0x0, ((v7035 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7039)
  t199 = zext<?>(v7047)
  t200 = concat(0x0, (((~(v7064) & ~(v7068)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7072)
  t202 = zext<?>(v7081)
  t203 = concat(0x0, ((v7102 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7106)
  t205 = zext<?>(v7114)
  t206 = zext<?>(v7130)
  t207 = zext<?>(v7139)
  t208 = zext<?>(v7148)
  t209 = (v7157 & v6940)
  t210 = (v7149 << 0x30)
  t211 = (v7159 | v7166)
  t212 = (v7195 - v7173)
  t213 = (v7210 + v7202)
  t214 = (v7709 - v7476)
  t215 = (v7744 + v7711)
  t216 = (v7759 + v7751)
  t217 = (v7838 - v7836)
  t218 = (v7840 + v7827)
  t219 = (v7858 + v7856)
  t220 = zext<?>(v7870)
  t221 = (v7875 ^ v7873)
  t222 = (v7879 * v7873)
  t223 = (v7890 >> 0x3c)
  t224 = (v7899 >> 0x20)
  t225 = (v7901 >> (zext<64>(extract<7:0>(v7892)) & 0x3f))
  t226 = (v7908 ^ v7886)
  t227 = (v7924 ^ v7922)
  t228 = (v7926 * v7922)
  t229 = (v7937 >> 0x3c)
  t230 = (v7946 >> 0x20)
  t231 = (v7948 >> (zext<64>(extract<7:0>(v7939)) & 0x3f))
  t232 = (v7915 * v7873)
  t233 = (v7955 ^ v7933)
  t234 = (v7966 * v7922)
  t235 = (v7973 ^ v7962)
  t236 = concat(extract<63:8>(v7962), ((v7998 == 1) ? 0x1 : 0x0))
  t237 = (v8019 ^ v8006)
  t238 = (v8021 * v8006)
  t239 = (v8032 >> 0x3c)
  t240 = (v8041 >> 0x20)
  t241 = (v8043 >> (zext<64>(extract<7:0>(v8034)) & 0x3f))
  t242 = (v8050 ^ v8028)
  t243 = (v8057 * v8006)
  t244 = (v8064 ^ v7988)
  t245 = concat(extract<63:8>(v7988), ((v8096 == 1) ? 0x1 : 0x0))
  t246 = (v8106 ^ v8104)
  t247 = (v8108 * v8104)
  t248 = (v8119 >> 0x3c)
  t249 = (v8128 >> 0x20)
  t250 = (v8130 >> (zext<64>(extract<7:0>(v8121)) & 0x3f))
  t251 = (v8137 ^ v8115)
  t252 = (v8144 * v8104)
  t253 = zext<?>(v8155)
  t254 = concat(extract<63:8>(v8156), (((v8096 == 1) ? 0x1 : 0x0) & ((v7998 == 1) ? 0x1 : 0x0)))
  t255 = (v8151 ^ v8068)
  t256 = concat(0x0, ((v8180 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8194)
  t258 = zext<?>(v8197)
  t259 = (v7860 * v8198)
  t260 = (v8228 + v8216)
  t261 = (v8256 ^ v8254)
  t262 = (v8258 * v8254)
  t263 = (v8269 >> 0x3c)
  t264 = (v8278 >> 0x20)
  t265 = (v8280 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t266 = (v8287 ^ v8265)
  t267 = (v8303 ^ v8301)
  t268 = (v8305 * v8301)
  t269 = (v8316 >> 0x3c)
  t270 = (v8325 >> 0x20)
  t271 = (v8327 >> (zext<64>(extract<7:0>(v8318)) & 0x3f))
  t272 = (v8294 * v8254)
  t273 = (v8334 ^ v8312)
  t274 = (v8345 * v8301)
  t275 = (v8352 ^ v8341)
  t276 = (v8365 ^ v8363)
  t277 = (v8367 * v8363)
  t278 = (v8378 >> 0x3c)
  t279 = (v8387 >> 0x20)
  t280 = (v8389 >> (zext<64>(extract<7:0>(v8380)) & 0x3f))
  t281 = (v8403 + v8356)
  t282 = (v8396 ^ v8374)
  t283 = (v8413 * v8363)
  t284 = (v8420 ^ v8341)
  t285 = (v8431 ^ v8424)
  t286 = (v8442 ^ v8440)
  t287 = (v8444 * v8440)
  t288 = (v8455 >> 0x3c)
  t289 = (v8464 >> 0x20)
  t290 = (v8466 >> (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t291 = (v8473 ^ v8451)
  t292 = (v8480 * v8440)
  t293 = (v8487 ^ v8341)
  t294 = (v8498 ^ v8491)
  t295 = (v8500 | v8433)
  t296 = concat(0x0, ((v8534 == 1) ? 0x1 : 0x0))
  t297 = (v7868 ^ v8538)
  t298 = (v8540 * v8538)
  t299 = (v8551 >> 0x3c)
  t300 = (v8560 >> 0x20)
  t301 = (v8562 >> (zext<64>(extract<7:0>(v8553)) & 0x3f))
  t302 = (v8569 ^ v8547)
  t303 = (v8576 * v8538)
  t304 = (v8583 ^ v8341)
  t305 = concat(0x0, ((v8609 == 1) ? 0x1 : 0x0))
  t306 = (v8619 ^ v8615)
  t307 = (v8621 * v8615)
  t308 = (v8632 >> 0x3c)
  t309 = (v8641 >> 0x20)
  t310 = (v8643 >> (zext<64>(extract<7:0>(v8634)) & 0x3f))
  t311 = zext<?>(v8657)
  t312 = (v8650 ^ v8628)
  t313 = (v8678 * v8615)
  t314 = (v8691 ^ v8689)
  t315 = (v8693 * v8689)
  t316 = (v8704 >> 0x3c)
  t317 = (v8713 >> 0x20)
  t318 = (v8715 >> (zext<64>(extract<7:0>(v8706)) & 0x3f))
  t319 = (v8722 ^ v8700)
  t320 = (v8729 * v8689)
  t321 = (v8405 * v8665)
  t322 = (v8764 - v8740)
  t323 = (v8766 + 0x3fcff)
  t324 = (v8736 ^ v8685)
  t325 = concat(0x0, ((v8808 == 1) ? 0x1 : 0x0))
  t326 = (v8821 ^ v8819)
  t327 = (v8823 * v8819)
  t328 = (v8834 >> 0x3c)
  t329 = (v8843 >> 0x20)
  t330 = (v8845 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t331 = (v8852 ^ v8830)
  t332 = (v8859 * v8819)
  t333 = (v8866 ^ v8685)
  t334 = concat(0x0, ((v8892 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v8917)
  t336 = (v8929 ^ v8927)
  t337 = (v8931 * v8927)
  t338 = (v8942 >> 0x3c)
  t339 = (v8951 >> 0x20)
  t340 = (v8953 >> (zext<64>(extract<7:0>(v8944)) & 0x3f))
  t341 = (v8960 ^ v8938)
  t342 = (v8984 * v8927)
  t343 = (v8991 ^ v8685)
  t344 = concat(0x0, ((v9017 == 1) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v9123), (((v8892 == 1) ? 0x1 : 0x0) & ((v8808 == 1) ? 0x1 : 0x0)))
  t346 = zext<?>(v9132)
  t347 = (v8617 ^ v9142)
  t348 = (v9144 * v9142)
  t349 = (v9155 >> 0x3c)
  t350 = (v9164 >> 0x20)
  t351 = (v9166 >> (zext<64>(extract<7:0>(v9157)) & 0x3f))
  t352 = zext<?>(v9181)
  t353 = (v9173 ^ v9151)
  t354 = (v9191 * v9142)
  t355 = (v9198 ^ v8685)
  t356 = (v9228 - v9220)
  t357 = (v9238 + v9230)
  t358 = (v9377 - v9252)
  t359 = (v9737 - v9252)
  t360 = (v9757 ^ v9755)
  t361 = (v9759 * v9755)
  t362 = (v9770 >> 0x3c)
  t363 = (v9779 >> 0x20)
  t364 = (v9781 >> (zext<64>(extract<7:0>(v9772)) & 0x3f))
  t365 = (v9795 + v9747)
  t366 = (v9788 ^ v9766)
  t367 = (v9805 * v9755)
  t368 = (v9812 ^ v7988)
  t369 = (v9848 - v9252)
  t370 = (v9885 - v9840)
  t371 = (v9909 + v9901)
  t372 = (v9840 + v5991)
  t373 = (v9935 + v9927)
  t374 = (v9995 - v9997)
  t375 = (v10007 * v9988)
  t376 = -(v9997)
  t377 = (v9997 + v10011)
  t378 = (v10015 - v10011)
  t379 = (v10009 - v10011)
  t380 = (v10161 * v10163)
  t381 = (v9986 * v10171)
  t382 = -(v10183)
  t383 = (v10165 - v10183)
  t384 = (v10171 - v10225)
  t385 = (v10342 * v10344)
  t386 = (v10344 + v10350)
  t387 = (v10352 + v10334)
  t388 = (v10346 + v10334)
  t389 = (v10314 * v10360)
  t390 = (v10368 - v10376)
  t391 = (v10380 + v10350)
  t392 = (v10360 - v10376)
  t393 = (v10406 + v10376)
  t394 = (v10442 + v10434)
  t395 = (v10475 - v10473)
  t396 = (v10477 * v10300)
  t397 = (v10485 + v10473)
  t398 = concat(extract<63:8>(v10376), 0x1)
  t399 = concat(extract<63:8>(v10265), 0x1)
  t400 = (v10676 - v10669)
  t401 = (v10686 + v10678)
  t402 = (v10688 * v10300)
  t403 = (v10702 + v10696)
  t404 = (v10834 * v10836)
  t405 = (v9988 * v10844)
  t406 = (v10856 - v10852)
  t407 = (v10844 - v10852)
  t408 = (v10935 - v10942)
  t409 = (v10952 + v10944)
  t410 = -(v10942)
  t411 = (v10976 * v10942)
  t412 = concat(0x0, ((v7998 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v11375)
  t414 = concat(extract<63:8>(v11418), 0x0)
  t415 = (v11506 + v11508)
  t416 = (v11512 + v11510)
  t417 = (v11514 + v9202)
  t418 = zext<?>(v11541)
  t419 = zext<?>(v11544)
  t420 = zext<?>(v11552)
  t421 = (v11573 + v11510)
  t422 = (v11575 + 0x47697)
  t423 = zext<?>(v11585)
  t424 = zext<?>(v11588)
  t425 = zext<?>(v11608)
  t426 = zext<?>(v11628)
  t427 = zext<?>(v11645)
  t428 = zext<?>(v11701)
  t429 = zext<?>(v11770)
  t430 = concat(extract<63:8>(v11771), (((v8808 == 1) ? 0x1 : 0x0) & v9120))
  t431 = concat(extract<63:8>(v11553), (((v8892 == 1) ? 0x1 : 0x0) & (((v8808 == 1) ? 0x1 : 0x0) & v9120)))
  t432 = (v11794 >> 0x20)
  t433 = (v11803 >> 0x20)
  t434 = concat(extract<63:8>(v11805), (extract<7:0>(v11805) - extract<7:0>(v11796)))
  t435 = concat(0x0, extract<7:0>(v11796))
  t436 = concat(0x53389a, (0x3c - extract<7:0>(v11796)))
  t437 = (v11880 + v5991)
  t438 = zext<?>(v11890)
  t439 = concat(extract<63:8>(v11891), (extract<7:0>(v11882) - extract<7:0>(v11796)))
  t440 = concat(extract<63:16>(v11891), 0x0)
  t441 = zext<?>(v11913)
  t442 = concat(extract<63:8>(v11914), extract<7:0>((v11835 + v11878)))
  t443 = concat(0x0, -(extract<7:0>(v11796)))
  t444 = zext<?>(v11981)
  t445 = concat(extract<63:16>(v11982), 0x0)
  t446 = concat(extract<63:8>(v11986), extract<7:0>((v11835 + v11878)))
  t447 = zext<?>(v11998)
  t448 = (v11577 >> 0x28)
  t449 = (v11533 >> 0x28)
  t450 = zext<?>(v12022)
  t451 = zext<?>(v12035)
  t452 = zext<?>(v12053)
  t453 = (v12066 + v12068)
  t454 = (v12070 + v9816)
  t455 = zext<?>(v12086)
  t456 = zext<?>(v12089)
  t457 = zext<?>(v12097)
  t458 = zext<?>(v12106)
  t459 = zext<?>(v12109)
  t460 = zext<?>(v12187)
  t461 = (v11882 >> 0x20)
  t462 = zext<?>(v12213)
  t463 = (v12234 >> 0x18)
  t464 = zext<?>(v12243)
  t465 = (v11573 + v12068)
  t466 = (v12279 + v12068)
  t467 = (v12281 + v9719)
  t468 = zext<?>(v12297)
  t469 = concat(extract<63:8>(v12298), (extract<7:0>(v12289) - extract<7:0>(v12271)))
  t470 = (v12078 >> 0x38)
  t471 = concat(extract<63:8>(v12316), (extract<7:0>(v12316) - extract<7:0>(v12271)))
  t472 = zext<?>(v12339)
  t473 = concat(extract<63:16>(v12340), 0x0)
  t474 = zext<?>(v12346)
  t475 = concat(extract<63:8>(v12342), extract<7:0>(v12346))
  t476 = (v12271 >> 0x8)
  t477 = (v12289 >> 0x8)
  t478 = (v12379 - v12372)
  t479 = (v12410 >> 0x30)
  t480 = (v12402 >> 0x20)
  t481 = (v12540 + v9958)
  t482 = (v12556 + v12548)
  t483 = (v12804 * v12802)
  t484 = (v12810 >> 0x20)
  t485 = (v12819 >> 0x3c)
  t486 = (v12812 >> (zext<64>(extract<7:0>(v12821)) & 0x3f))
  t487 = (v12828 ^ v12806)
  t488 = (v12835 * v12802)
  t489 = (v12842 ^ v12792)
  t490 = (v12794 * v12846)
  t491 = -(v12879)
  t492 = (v12798 * v12846)
  t493 = -(v12895)
  t494 = (v12800 * v12846)
  t495 = (v12917 * v12846)
  t496 = (v12923 ^ v12792)
  t497 = (v12925 ^ v12919)
  t498 = -(v12911)
  t499 = (v12796 * v12846)
  t500 = (v12964 - v12960)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2048)
  t523 = extract<55:48>(v2048)
  t524 = extract<47:40>(v2048)
  t525 = extract<39:32>(v2048)
  t526 = extract<31:24>(v2048)
  t527 = extract<23:16>(v2048)
  t528 = extract<15:8>(v2048)
  t529 = extract<63:56>(v2049)
  t530 = extract<55:48>(v2049)
  t531 = extract<47:40>(v2049)
  t532 = extract<39:32>(v2049)
  t533 = extract<31:24>(v2049)
  t534 = extract<23:16>(v2049)
  t535 = extract<15:8>(v2049)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2054)
  t544 = extract<55:48>(v2054)
  t545 = extract<47:40>(v2054)
  t546 = extract<39:32>(v2054)
  t547 = extract<31:24>(v2054)
  t548 = extract<23:16>(v2054)
  t549 = extract<15:8>(v2054)
  t550 = extract<63:56>(v2051)
  t551 = extract<55:48>(v2051)
  t552 = extract<47:40>(v2051)
  t553 = extract<39:32>(v2051)
  t554 = extract<31:24>(v2051)
  t555 = extract<23:16>(v2051)
  t556 = extract<15:8>(v2051)
  t557 = extract<63:56>(v2247)
  t558 = extract<55:48>(v2247)
  t559 = extract<47:40>(v2247)
  t560 = extract<39:32>(v2247)
  t561 = extract<31:24>(v2247)
  t562 = extract<23:16>(v2247)
  t563 = extract<15:8>(v2247)
  t564 = extract<63:56>(v2058)
  t565 = extract<55:48>(v2058)
  t566 = extract<47:40>(v2058)
  t567 = extract<39:32>(v2058)
  t568 = extract<31:24>(v2058)
  t569 = extract<23:16>(v2058)
  t570 = extract<15:8>(v2058)
  t571 = extract<63:56>(v2053)
  t572 = extract<55:48>(v2053)
  t573 = extract<47:40>(v2053)
  t574 = extract<39:32>(v2053)
  t575 = extract<31:24>(v2053)
  t576 = extract<23:16>(v2053)
  t577 = extract<15:8>(v2053)
  t578 = extract<63:56>(v2057)
  t579 = extract<55:48>(v2057)
  t580 = extract<47:40>(v2057)
  t581 = extract<39:32>(v2057)
  t582 = extract<31:24>(v2057)
  t583 = extract<23:16>(v2057)
  t584 = extract<15:8>(v2057)
  t585 = extract<63:56>(v3001)
  t586 = extract<55:48>(v3001)
  t587 = extract<47:40>(v3001)
  t588 = extract<39:32>(v3001)
  t589 = extract<31:24>(v3001)
  t590 = extract<23:16>(v3001)
  t591 = extract<15:8>(v3001)
  t592 = extract<63:56>(v3027)
  t593 = extract<55:48>(v3027)
  t594 = extract<47:40>(v3027)
  t595 = extract<39:32>(v3027)
  t596 = extract<31:24>(v3027)
  t597 = extract<23:16>(v3027)
  t598 = extract<15:8>(v3027)
  t599 = extract<63:56>(v3040)
  t600 = extract<55:48>(v3040)
  t601 = extract<47:40>(v3040)
  t602 = extract<39:32>(v3040)
  t603 = extract<31:24>(v3040)
  t604 = extract<23:16>(v3040)
  t605 = extract<15:8>(v3040)
  t606 = extract<63:56>(v3053)
  t607 = extract<55:48>(v3053)
  t608 = extract<47:40>(v3053)
  t609 = extract<39:32>(v3053)
  t610 = extract<31:24>(v3053)
  t611 = extract<23:16>(v3053)
  t612 = extract<15:8>(v3053)
  t613 = extract<63:56>(v3066)
  t614 = extract<55:48>(v3066)
  t615 = extract<47:40>(v3066)
  t616 = extract<39:32>(v3066)
  t617 = extract<31:24>(v3066)
  t618 = extract<23:16>(v3066)
  t619 = extract<15:8>(v3066)
  t620 = extract<63:56>(v3083)
  t621 = extract<55:48>(v3083)
  t622 = extract<47:40>(v3083)
  t623 = extract<39:32>(v3083)
  t624 = extract<31:24>(v3083)
  t625 = extract<23:16>(v3083)
  t626 = extract<15:8>(v3083)
  t627 = extract<63:56>(v2829)
  t628 = extract<55:48>(v2829)
  t629 = extract<47:40>(v2829)
  t630 = extract<39:32>(v2829)
  t631 = extract<31:24>(v2829)
  t632 = extract<23:16>(v2829)
  t633 = extract<15:8>(v2829)
  t634 = (0x300 & extract<31:0>(v3244))
  t635 = (v3268 - v3261)
  t636 = ((extract<31:0>(v3282) + 0x180) + zext<?>(v3291))
  t637 = (v3268 - v3306)
  t638 = (v3297 - (v3251 + zext<?>(v3315)))
  t639 = extract<63:56>(v3337)
  t640 = extract<55:48>(v3337)
  t641 = extract<47:40>(v3337)
  t642 = extract<39:32>(v3337)
  t643 = extract<31:24>(v3337)
  t644 = extract<23:16>(v3337)
  t645 = extract<15:8>(v3337)
  t646 = (0x1 & extract<31:0>(v4584))
  t647 = extract<63:56>(v4645)
  t648 = extract<55:48>(v4645)
  t649 = extract<47:40>(v4645)
  t650 = extract<39:32>(v4645)
  t651 = extract<31:24>(v4645)
  t652 = extract<23:16>(v4645)
  t653 = extract<15:8>(v4645)
  t654 = extract<63:56>(v4587)
  t655 = extract<55:48>(v4587)
  t656 = extract<47:40>(v4587)
  t657 = extract<39:32>(v4587)
  t658 = extract<31:24>(v4586)
  t659 = extract<23:16>(v4586)
  t660 = extract<15:8>(v4586)
  t661 = extract<31:0>(v5046)
  t662 = (extract<31:0>(v5029) & 0x1)
  t663 = extract<63:56>(v5172)
  t664 = extract<55:48>(v5172)
  t665 = extract<47:40>(v5172)
  t666 = extract<39:32>(v5172)
  t667 = extract<31:24>(v5172)
  t668 = extract<23:16>(v5172)
  t669 = extract<15:8>(v5172)
  t670 = extract<63:56>(v5250)
  t671 = extract<55:48>(v5250)
  t672 = extract<47:40>(v5250)
  t673 = extract<39:32>(v5250)
  t674 = extract<31:24>(v5250)
  t675 = extract<23:16>(v5250)
  t676 = extract<15:8>(v5250)
  t677 = extract<63:56>(v5248)
  t678 = extract<55:48>(v5248)
  t679 = extract<47:40>(v5248)
  t680 = extract<39:32>(v5248)
  t681 = extract<31:24>(v5248)
  t682 = extract<23:16>(v5248)
  t683 = extract<15:8>(v5248)
  t684 = extract<63:56>(v5410)
  t685 = extract<55:48>(v5410)
  t686 = extract<47:40>(v5410)
  t687 = extract<39:32>(v5410)
  t688 = extract<31:24>(v5410)
  t689 = extract<23:16>(v5410)
  t690 = extract<15:8>(v5410)
  t691 = extract<63:56>(v5494)
  t692 = extract<55:48>(v5494)
  t693 = extract<47:40>(v5494)
  t694 = extract<39:32>(v5494)
  t695 = extract<31:24>(v5494)
  t696 = extract<23:16>(v5494)
  t697 = extract<15:8>(v5494)
  t698 = extract<63:56>(v5668)
  t699 = extract<55:48>(v5668)
  t700 = extract<47:40>(v5668)
  t701 = extract<39:32>(v5668)
  t702 = extract<31:24>(v5668)
  t703 = extract<23:16>(v5668)
  t704 = extract<15:8>(v5668)
  t705 = extract<63:56>(v5732)
  t706 = extract<55:48>(v5732)
  t707 = extract<47:40>(v5732)
  t708 = extract<39:32>(v5732)
  t709 = extract<31:24>(v5732)
  t710 = extract<23:16>(v5732)
  t711 = extract<15:8>(v5732)
  t712 = extract<63:56>(v5767)
  t713 = extract<55:48>(v5767)
  t714 = extract<47:40>(v5767)
  t715 = extract<39:32>(v5767)
  t716 = extract<31:24>(v5767)
  t717 = extract<23:16>(v5767)
  t718 = extract<15:8>(v5767)
  t719 = extract<63:56>(v5851)
  t720 = extract<55:48>(v5851)
  t721 = extract<47:40>(v5851)
  t722 = extract<39:32>(v5851)
  t723 = extract<31:24>(v5851)
  t724 = extract<23:16>(v5851)
  t725 = extract<15:8>(v5851)
  t726 = extract<63:56>(v5964)
  t727 = extract<55:48>(v5964)
  t728 = extract<47:40>(v5964)
  t729 = extract<39:32>(v5964)
  t730 = extract<31:24>(v5964)
  t731 = extract<23:16>(v5964)
  t732 = extract<15:8>(v5964)
  t733 = extract<63:56>(v5991)
  t734 = extract<55:48>(v5991)
  t735 = extract<47:40>(v5991)
  t736 = extract<39:32>(v5991)
  t737 = extract<31:24>(v5991)
  t738 = extract<23:16>(v5991)
  t739 = extract<15:8>(v5991)
  t740 = extract<63:56>(v6004)
  t741 = extract<55:48>(v6004)
  t742 = extract<47:40>(v6004)
  t743 = extract<39:32>(v6004)
  t744 = extract<31:24>(v6004)
  t745 = extract<23:16>(v6004)
  t746 = extract<15:8>(v6004)
  t747 = extract<63:56>(v6017)
  t748 = extract<55:48>(v6017)
  t749 = extract<47:40>(v6017)
  t750 = extract<39:32>(v6017)
  t751 = extract<31:24>(v6017)
  t752 = extract<23:16>(v6017)
  t753 = extract<15:8>(v6017)
  t754 = extract<63:56>(v6043)
  t755 = extract<55:48>(v6043)
  t756 = extract<47:40>(v6043)
  t757 = extract<39:32>(v6043)
  t758 = extract<31:24>(v6043)
  t759 = extract<23:16>(v6043)
  t760 = extract<15:8>(v6043)
  t761 = extract<63:56>(v6056)
  t762 = extract<55:48>(v6056)
  t763 = extract<47:40>(v6056)
  t764 = extract<39:32>(v6056)
  t765 = extract<31:24>(v6056)
  t766 = extract<23:16>(v6056)
  t767 = extract<15:8>(v6056)
  t768 = extract<63:56>(v6133)
  t769 = extract<55:48>(v6133)
  t770 = extract<47:40>(v6133)
  t771 = extract<39:32>(v6133)
  t772 = extract<31:24>(v6133)
  t773 = extract<23:16>(v6133)
  t774 = extract<15:8>(v6133)
  t775 = extract<63:56>(v6158)
  t776 = extract<55:48>(v6158)
  t777 = extract<47:40>(v6158)
  t778 = extract<39:32>(v6158)
  t779 = extract<31:24>(v6158)
  t780 = extract<23:16>(v6158)
  t781 = extract<15:8>(v6158)
  t782 = extract<63:56>(v6173)
  t783 = extract<55:48>(v6173)
  t784 = extract<47:40>(v6173)
  t785 = extract<39:32>(v6173)
  t786 = extract<31:24>(v6173)
  t787 = extract<23:16>(v6173)
  t788 = extract<15:8>(v6173)
  t789 = extract<63:56>(v6186)
  t790 = extract<55:48>(v6186)
  t791 = extract<47:40>(v6186)
  t792 = extract<39:32>(v6186)
  t793 = extract<31:24>(v6186)
  t794 = extract<23:16>(v6186)
  t795 = extract<15:8>(v6186)
  t796 = extract<63:56>(v6212)
  t797 = extract<55:48>(v6212)
  t798 = extract<47:40>(v6212)
  t799 = extract<39:32>(v6212)
  t800 = extract<31:24>(v6212)
  t801 = extract<23:16>(v6212)
  t802 = extract<15:8>(v6212)
  t803 = extract<63:56>(v6225)
  t804 = extract<55:48>(v6225)
  t805 = extract<47:40>(v6225)
  t806 = extract<39:32>(v6225)
  t807 = extract<31:24>(v6225)
  t808 = extract<23:16>(v6225)
  t809 = extract<15:8>(v6225)
  t810 = extract<63:56>(v6238)
  t811 = extract<55:48>(v6238)
  t812 = extract<47:40>(v6238)
  t813 = extract<39:32>(v6238)
  t814 = extract<31:24>(v6238)
  t815 = extract<23:16>(v6238)
  t816 = extract<15:8>(v6238)
  t817 = (0x400 & extract<31:0>(v6727))
  t818 = extract<31:0>((v6730 * 0x2))
  t819 = extract<31:0>((v6723 + v6727))
  t820 = (v6756 - v6753)
  t821 = (0xc00000 & extract<31:0>(v6772))
  t822 = extract<31:0>(v6727)
  t823 = (v6798 & 0xffffff)
  t824 = (v6756 & 0xffffff)
  t825 = (v6761 & 0xffffff)
  t826 = extract<31:0>((v6827 + v6836))
  t827 = (extract<31:0>(v6836) & 0xffffff)
  t828 = (v6801 - v6809)
  t829 = (v6817 - v6809)
  t830 = (v6843 + extract<31:0>(v6869))
  t831 = (v6888 & 0xffffff)
  t832 = (v6888 - v6788)
  t833 = (v6907 - extract<31:0>(v6886))
  t834 = (0xffffff & v6916)
  t835 = (v6846 - v6899)
  t836 = (0x600000 + extract<31:0>(v6869))
  t837 = (v7014 & 0xffffff)
  t838 = (extract<31:0>(v7037) & extract<31:0>(v6869))
  t839 = (v7039 | extract<31:0>(v7012))
  t840 = (v6925 - v6899)
  t841 = (v6788 + extract<31:0>(v6886))
  t842 = -(v7072)
  t843 = (v7081 & 0xffffff)
  t844 = (extract<31:0>(v7104) & extract<31:0>(v6886))
  t845 = (v7106 | extract<31:0>(v7070))
  t846 = extract<31:0>(v6979)
  t847 = (v7130 + v7047)
  t848 = (v7139 - v7114)
  t849 = extract<63:56>(v7173)
  t850 = extract<55:48>(v7173)
  t851 = extract<47:40>(v7173)
  t852 = extract<39:32>(v7173)
  t853 = extract<31:24>(v7173)
  t854 = extract<23:16>(v7173)
  t855 = extract<15:8>(v7173)
  t856 = extract<63:56>(v7226)
  t857 = extract<55:48>(v7226)
  t858 = extract<47:40>(v7226)
  t859 = extract<39:32>(v7226)
  t860 = extract<31:24>(v7226)
  t861 = extract<23:16>(v7226)
  t862 = extract<15:8>(v7226)
  t863 = extract<31:0>(v7868)
  t864 = (v7981 - v7990)
  t865 = ((v7998 == 1) ? 0x1 : 0x0)
  t866 = extract<63:56>(v7877)
  t867 = extract<55:48>(v7877)
  t868 = extract<47:40>(v7877)
  t869 = extract<39:32>(v7877)
  t870 = extract<31:24>(v7868)
  t871 = extract<23:16>(v7868)
  t872 = extract<15:8>(v7868)
  t873 = extract<63:56>(v7988)
  t874 = extract<55:48>(v7988)
  t875 = extract<47:40>(v7988)
  t876 = extract<39:32>(v7988)
  t877 = extract<31:24>(v7988)
  t878 = extract<23:16>(v7988)
  t879 = extract<15:8>(v7988)
  t880 = (v8081 - v8088)
  t881 = ((v8096 == 1) ? 0x1 : 0x0)
  t882 = extract<31:0>(v8098)
  t883 = (v8165 - v8172)
  t884 = ((v8180 == 1) ? 0x1 : 0x0)
  t885 = extract<31:0>(v8184)
  t886 = (((v8096 == 1) ? 0x1 : 0x0) & ((v7998 == 1) ? 0x1 : 0x0))
  t887 = zext<?>(v8193)
  t888 = (v8194 & extract<31:0>(v8184))
  t889 = extract<63:56>(v8198)
  t890 = extract<55:48>(v8198)
  t891 = extract<47:40>(v8198)
  t892 = extract<39:32>(v8198)
  t893 = extract<31:24>(v8197)
  t894 = extract<23:16>(v8197)
  t895 = extract<15:8>(v8197)
  t896 = (v8587 - v8594)
  t897 = (extract<31:0>(v8613) & extract<31:0>(v8536))
  t898 = extract<63:56>(v8658)
  t899 = extract<55:48>(v8658)
  t900 = extract<47:40>(v8658)
  t901 = extract<39:32>(v8658)
  t902 = extract<31:24>(v8657)
  t903 = extract<23:16>(v8657)
  t904 = extract<15:8>(v8657)
  t905 = (v8786 - v8793)
  t906 = extract<31:0>(v8810)
  t907 = (v8870 - v8877)
  t908 = extract<31:0>(v8915)
  t909 = extract<63:56>(v8971)
  t910 = extract<55:48>(v8971)
  t911 = extract<47:40>(v8971)
  t912 = extract<39:32>(v8971)
  t913 = extract<31:24>(v8971)
  t914 = extract<23:16>(v8971)
  t915 = extract<15:8>(v8971)
  t916 = (v8995 - v9002)
  t917 = extract<31:0>(v9114)
  t918 = (((v8892 == 1) ? 0x1 : 0x0) & ((v8808 == 1) ? 0x1 : 0x0))
  t919 = zext<?>(v9180)
  t920 = extract<63:56>(v9202)
  t921 = extract<55:48>(v9202)
  t922 = extract<47:40>(v9202)
  t923 = extract<39:32>(v9202)
  t924 = extract<31:24>(v9202)
  t925 = extract<23:16>(v9202)
  t926 = extract<15:8>(v9202)
  t927 = extract<63:56>(v9816)
  t928 = extract<55:48>(v9816)
  t929 = extract<47:40>(v9816)
  t930 = extract<39:32>(v9816)
  t931 = extract<31:24>(v9816)
  t932 = extract<23:16>(v9816)
  t933 = extract<15:8>(v9816)
  t934 = extract<63:56>(v10126)
  t935 = extract<55:48>(v10126)
  t936 = extract<47:40>(v10126)
  t937 = extract<39:32>(v10126)
  t938 = extract<31:24>(v10126)
  t939 = extract<23:16>(v10126)
  t940 = extract<15:8>(v10126)
  t941 = extract<63:56>(v9958)
  t942 = extract<55:48>(v9958)
  t943 = extract<47:40>(v9958)
  t944 = extract<39:32>(v9958)
  t945 = extract<31:24>(v9958)
  t946 = extract<23:16>(v9958)
  t947 = extract<15:8>(v9958)
  t948 = extract<63:56>(v10540)
  t949 = extract<55:48>(v10540)
  t950 = extract<47:40>(v10540)
  t951 = extract<39:32>(v10540)
  t952 = extract<31:24>(v10540)
  t953 = extract<23:16>(v10540)
  t954 = extract<15:8>(v10540)
  t955 = extract<63:56>(v10489)
  t956 = extract<55:48>(v10489)
  t957 = extract<47:40>(v10489)
  t958 = extract<39:32>(v10489)
  t959 = extract<31:24>(v10489)
  t960 = extract<23:16>(v10489)
  t961 = extract<15:8>(v10489)
  t962 = extract<63:56>(v10265)
  t963 = extract<55:48>(v10265)
  t964 = extract<47:40>(v10265)
  t965 = extract<39:32>(v10265)
  t966 = extract<31:24>(v10265)
  t967 = extract<23:16>(v10265)
  t968 = extract<15:8>(v10265)
  t969 = extract<63:56>(v10456)
  t970 = extract<55:48>(v10456)
  t971 = extract<47:40>(v10456)
  t972 = extract<39:32>(v10456)
  t973 = extract<31:24>(v10456)
  t974 = extract<23:16>(v10456)
  t975 = extract<15:8>(v10456)
  t976 = extract<63:56>(v10619)
  t977 = extract<55:48>(v10619)
  t978 = extract<47:40>(v10619)
  t979 = extract<39:32>(v10619)
  t980 = extract<31:24>(v10619)
  t981 = extract<23:16>(v10619)
  t982 = extract<15:8>(v10619)
  t983 = extract<63:56>(v10710)
  t984 = extract<55:48>(v10710)
  t985 = extract<47:40>(v10710)
  t986 = extract<39:32>(v10710)
  t987 = extract<31:24>(v10710)
  t988 = extract<23:16>(v10710)
  t989 = extract<15:8>(v10710)
  t990 = extract<63:56>(v10745)
  t991 = extract<55:48>(v10745)
  t992 = extract<47:40>(v10745)
  t993 = extract<39:32>(v10745)
  t994 = extract<31:24>(v10745)
  t995 = extract<23:16>(v10745)
  t996 = extract<15:8>(v10745)
  t997 = extract<63:56>(v10815)
  t998 = extract<55:48>(v10815)
  t999 = extract<47:40>(v10815)
  t1000 = extract<39:32>(v10815)
  t1001 = extract<31:24>(v10815)
  t1002 = extract<23:16>(v10815)
  t1003 = extract<15:8>(v10815)
  t1004 = extract<63:56>(v10914)
  t1005 = extract<55:48>(v10914)
  t1006 = extract<47:40>(v10914)
  t1007 = extract<39:32>(v10914)
  t1008 = extract<31:24>(v10914)
  t1009 = extract<23:16>(v10914)
  t1010 = extract<15:8>(v10914)
  t1011 = extract<63:56>(v11058)
  t1012 = extract<55:48>(v11058)
  t1013 = extract<47:40>(v11058)
  t1014 = extract<39:32>(v11058)
  t1015 = extract<31:24>(v11058)
  t1016 = extract<23:16>(v11058)
  t1017 = extract<15:8>(v11058)
  t1018 = extract<63:56>(v11510)
  t1019 = extract<55:48>(v11510)
  t1020 = extract<47:40>(v11510)
  t1021 = extract<39:32>(v11510)
  t1022 = extract<31:24>(v11510)
  t1023 = extract<23:16>(v11510)
  t1024 = extract<15:8>(v11510)
  t1025 = (v11541 & extract<31:0>(v9114))
  t1026 = extract<31:0>(v11533)
  t1027 = (v11585 - extract<31:0>(v11577))
  t1028 = extract<31:0>(v11577)
  t1029 = -(v11608)
  t1030 = (0x650f5c0a - v11608)
  t1031 = extract<31:24>(v11577)
  t1032 = extract<23:16>(v11577)
  t1033 = extract<15:8>(v11577)
  t1034 = extract<7:0>(v11577)
  t1035 = extract<31:0>(v11780)
  t1036 = extract<31:0>(v11882)
  t1037 = extract<31:0>((v11835 + v11878))
  t1038 = extract<31:0>(v11973)
  t1039 = zext<?>(v11791)
  t1040 = (extract<31:0>(v12015) - extract<31:0>(v12008))
  t1041 = extract<31:0>(v12008)
  t1042 = (0x53389a - v12035)
  t1043 = (v12086 >> 0x8)
  t1044 = (v12089 - v12035)
  t1045 = extract<31:0>(v12078)
  t1046 = (v12106 - v12035)
  t1047 = extract<15:8>(v12008)
  t1048 = extract<7:0>(v12008)
  t1049 = extract<15:0>(v12008)
  t1050 = (v12035 >> 0x10)
  t1051 = extract<7:0>(v12187)
  t1052 = (extract<31:0>(v12206) - 0x9adb746b)
  t1053 = (extract<31:0>(v12236) - 0x9adb746b)
  t1054 = extract<31:0>(v12289)
  t1055 = extract<31:0>(v12331)
  t1056 = (0x9adb0000 + extract<31:0>(v12271))
  t1057 = extract<7:0>(v12412)
  t1058 = extract<31:24>(v12402)
  t1059 = extract<23:16>(v12402)
  t1060 = extract<15:8>(v12402)
  t1061 = extract<7:0>(v12402)
  t1062 = extract<31:0>(v12402)
  t1063 = extract<15:8>(v12430)
  t1064 = extract<7:0>(v12430)
  t1065 = extract<15:0>(v12430)
  t1066 = extract<63:56>(v12614)
  t1067 = extract<55:48>(v12614)
  t1068 = extract<47:40>(v12614)
  t1069 = extract<39:32>(v12614)
  t1070 = extract<31:24>(v12614)
  t1071 = extract<23:16>(v12614)
  t1072 = extract<15:8>(v12614)
  t1073 = extract<63:56>(v12618)
  t1074 = extract<55:48>(v12618)
  t1075 = extract<47:40>(v12618)
  t1076 = extract<39:32>(v12618)
  t1077 = extract<31:24>(v12618)
  t1078 = extract<23:16>(v12618)
  t1079 = extract<15:8>(v12618)
  t1080 = extract<63:56>(v12638)
  t1081 = extract<55:48>(v12638)
  t1082 = extract<47:40>(v12638)
  t1083 = extract<39:32>(v12638)
  t1084 = extract<31:24>(v12638)
  t1085 = extract<23:16>(v12638)
  t1086 = extract<15:8>(v12638)
  t1087 = extract<63:56>(v12634)
  t1088 = extract<55:48>(v12634)
  t1089 = extract<47:40>(v12634)
  t1090 = extract<39:32>(v12634)
  t1091 = extract<31:24>(v12634)
  t1092 = extract<23:16>(v12634)
  t1093 = extract<15:8>(v12634)
  t1094 = extract<63:56>(v12592)
  t1095 = extract<55:48>(v12592)
  t1096 = extract<47:40>(v12592)
  t1097 = extract<39:32>(v12592)
  t1098 = extract<31:24>(v12592)
  t1099 = extract<23:16>(v12592)
  t1100 = extract<15:8>(v12592)
  t1101 = extract<63:56>(v12648)
  t1102 = extract<55:48>(v12648)
  t1103 = extract<47:40>(v12648)
  t1104 = extract<39:32>(v12648)
  t1105 = extract<31:24>(v12648)
  t1106 = extract<23:16>(v12648)
  t1107 = extract<15:8>(v12648)
  t1108 = extract<63:56>(v12626)
  t1109 = extract<55:48>(v12626)
  t1110 = extract<47:40>(v12626)
  t1111 = extract<39:32>(v12626)
  t1112 = extract<31:24>(v12626)
  t1113 = extract<23:16>(v12626)
  t1114 = extract<15:8>(v12626)
  t1115 = extract<63:56>(v12608)
  t1116 = extract<55:48>(v12608)
  t1117 = extract<47:40>(v12608)
  t1118 = extract<39:32>(v12608)
  t1119 = extract<31:24>(v12608)
  t1120 = extract<23:16>(v12608)
  t1121 = extract<15:8>(v12608)
  t1122 = extract<31:24>(v12606)
  t1123 = extract<23:16>(v12606)
  t1124 = extract<15:8>(v12606)
  t1125 = extract<7:0>(v12606)
  t1126 = extract<31:0>(v12606)
  t1127 = extract<63:56>(v12620)
  t1128 = extract<55:48>(v12620)
  t1129 = extract<47:40>(v12620)
  t1130 = extract<39:32>(v12620)
  t1131 = extract<31:24>(v12620)
  t1132 = extract<23:16>(v12620)
  t1133 = extract<15:8>(v12620)
  t1134 = extract<63:56>(v12598)
  t1135 = extract<55:48>(v12598)
  t1136 = extract<47:40>(v12598)
  t1137 = extract<39:32>(v12598)
  t1138 = extract<31:24>(v12598)
  t1139 = extract<23:16>(v12598)
  t1140 = extract<15:8>(v12598)
  t1141 = extract<63:56>(v12911)
  t1142 = extract<55:48>(v12911)
  t1143 = extract<47:40>(v12911)
  t1144 = extract<39:32>(v12911)
  t1145 = extract<31:24>(v12911)
  t1146 = extract<23:16>(v12911)
  t1147 = extract<15:8>(v12911)
  t1148 = extract<63:56>(v12960)
  t1149 = extract<55:48>(v12960)
  t1150 = extract<47:40>(v12960)
  t1151 = extract<39:32>(v12960)
  t1152 = extract<31:24>(v12960)
  t1153 = extract<23:16>(v12960)
  t1154 = extract<15:8>(v12960)
  t1155 = extract<63:56>(v12932)
  t1156 = extract<55:48>(v12932)
  t1157 = extract<47:40>(v12932)
  t1158 = extract<39:32>(v12932)
  t1159 = extract<31:24>(v12932)
  t1160 = extract<23:16>(v12932)
  t1161 = extract<15:8>(v12932)
  t1162 = extract<7:0>(v12977)
  t1163 = (0x2 * extract<7:0>(v12977))
  t1164 = (0x3 * extract<7:0>(v12977))
  t1165 = (0x4 * extract<7:0>(v12977))
  t1166 = (0x5 * extract<7:0>(v12977))
  t1167 = (0x6 * extract<7:0>(v12977))
  t1168 = (0x7 * extract<7:0>(v12977))
  t1169 = (0x8 * extract<7:0>(v12977))
  t1170 = (0x9 * extract<7:0>(v12977))
  t1171 = (0xa * extract<7:0>(v12977))
  t1172 = (0xb * extract<7:0>(v12977))
  t1173 = (0xc * extract<7:0>(v12977))
  t1174 = (0xd * extract<7:0>(v12977))
  t1175 = (0xe * extract<7:0>(v12977))
  t1176 = (0xf * extract<7:0>(v12977))
  t1177 = (0x10 * extract<7:0>(v12977))
  t1178 = (0x11 * extract<7:0>(v12977))
  t1179 = (0x12 * extract<7:0>(v12977))
  t1180 = (0x13 * extract<7:0>(v12977))
  t1181 = (0x14 * extract<7:0>(v12977))
  t1182 = (0x15 * extract<7:0>(v12977))
  t1183 = (0x16 * extract<7:0>(v12977))
  t1184 = (0x17 * extract<7:0>(v12977))
  t1185 = (0x18 * extract<7:0>(v12977))
  t1186 = (0x19 * extract<7:0>(v12977))
  t1187 = (0x1a * extract<7:0>(v12977))
  t1188 = (0x1b * extract<7:0>(v12977))
  t1189 = (0x1c * extract<7:0>(v12977))
  t1190 = (0x1d * extract<7:0>(v12977))
  t1191 = (0x1e * extract<7:0>(v12977))
  t1192 = (0x1f * extract<7:0>(v12977))
  t1193 = (0x20 * extract<7:0>(v12977))
  t1194 = (0x21 * extract<7:0>(v12977))
  t1195 = (0x22 * extract<7:0>(v12977))
  t1196 = (0x23 * extract<7:0>(v12977))
  t1197 = (0x24 * extract<7:0>(v12977))
  t1198 = (0x25 * extract<7:0>(v12977))
  t1199 = (0x26 * extract<7:0>(v12977))
  t1200 = (0x27 * extract<7:0>(v12977))
  t1201 = (0x28 * extract<7:0>(v12977))
  t1202 = (0x29 * extract<7:0>(v12977))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812af44b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805999d0: mov rbp, rsp
    rbp = v2783;

    // 0x1805999de: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805999e6: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1805999eb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1805999f3: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180599a1a: mov r9, rcx
    r9 = v2861;

    // 0x180599a47: mov rax, rcx
    rax = v2912;

    // 0x180599a58: mov rdi, r13
    rdi = v2927;

    // 0x180599a5e: mov rcx, rdi
    rcx = v2931;

    // 0x180599a7a: imul rsi, r9
    rsi = v2951;

    // 0x180599a8b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180599a97: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180599aa3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180599aac: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180599abb: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180599aca: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180599ad9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180599ae9: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180599af5: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180599b01: mov r12, qword ptr [r12 + 0x198]
    r12 = v2729;

    // 0x180599b3b: imul r10, r9
    r10 = v3145;

    // 0x180599b4a: mov rdi, rsi
    rdi = v3081;

    // 0x180599b4d: and rdi, r8
    rdi = t1;

    // 0x180599b5c: lea r10, [r9 + rdi*2]
    r10 = t2;

    // 0x180599b60: lea rdi, [rsi + r8]
    rdi = t3;

    // 0x180599b64: mov r9, rdi
    r9 = v3208;

    // 0x180599b67: sub rdi, r10
    rdi = t4;

    // 0x180599b6a: mov r10, rsi
    r10 = v3081;

    // 0x180599b6d: mov r11, rsi
    r11 = v3081;

    // 0x180599b74: mov rbx, r8
    rbx = v2829;

    // 0x180599b7b: shr rbx, 0x25
    rbx = t5;

    // 0x180599b7f: and esi, ebx
    rsi = t6;

    // 0x180599b8e: and r9, rax
    r9 = t7;

    // 0x180599b95: shr r8, 0x26
    r8 = t8;

    // 0x180599b9c: adc r8d, r11d
    r8 = t9;

    // 0x180599b9f: and rdi, rax
    rdi = t10;

    // 0x180599ba5: sbb r8d, esi
    r8 = t11;

    // 0x180599ba8: shl r8, 0x26
    r8 = t12;

    // 0x180599bac: or r8, rdi
    r8 = t13;

    // 0x180599be8: sub rcx, r13
    rcx = t14;

    // 0x180599beb: add rcx, rdx
    rcx = t15;

    // 0x180599bf8: add rdx, rcx
    rdx = t16;

    // 0x180599bfb: imul rdx, rsi
    rdx = v3425;

    // 0x180599c16: mov rsi, r12
    rsi = v3109;

    // 0x180599c20: mov rcx, rsi
    rcx = v3469;

    // 0x180599c27: mov rax, rsi
    rax = v3469;

    // 0x180599c3e: mov r9, r12
    r9 = v3109;

    // 0x180599c48: mov rcx, r9
    rcx = v3516;

    // 0x180599c4f: mov rsi, r9
    rsi = v3516;

    // 0x180599c71: mov r9, r12
    r9 = v3109;

    // 0x180599c7b: mov rcx, r9
    rcx = v3578;

    // 0x180599c82: mov r10, r9
    r10 = v3578;

    // 0x180599cba: mov r9, r12
    r9 = v3109;

    // 0x180599cc8: mov rcx, r9
    rcx = v3666;

    // 0x180599ccf: mov r10, r9
    r10 = v3666;

    // 0x180599cd6: shr r10, cl
    r10 = v3681;

    // 0x180599d0a: mov rcx, r12
    rcx = v3747;

    // 0x180599d11: mov r10, r12
    r10 = v3747;

    // 0x180599d47: mov r11, qword ptr [rbp - 0x20]
    r11 = v3096;

    // 0x180599d4b: mov rdi, r11
    rdi = v3826;

    // 0x180599d4e: xor rdi, rsi
    rdi = v3824;

    // 0x180599d55: mov rcx, rdi
    rcx = v3837;

    // 0x180599d5c: mov rdx, rdi
    rdx = v3837;

    // 0x180599d63: shr rdx, cl
    rdx = v3852;

    // 0x180599d70: mov r10, r11
    r10 = v3826;

    // 0x180599d73: mov r8, r11
    r8 = v3826;

    // 0x180599d76: xor r10, r9
    r10 = v3866;

    // 0x180599d7d: mov rcx, r10
    rcx = v3879;

    // 0x180599d84: mov r11, r10
    r11 = v3879;

    // 0x180599db6: mov r9, r8
    r9 = v3870;

    // 0x180599db9: xor r9, rsi
    r9 = v3946;

    // 0x180599dc0: mov rcx, r9
    rcx = v3957;

    // 0x180599dc7: mov r10, r9
    r10 = v3957;

    // 0x180599dfc: sub rsi, rax
    rsi = v4033;

    // 0x180599dff: imul rsi, r9
    rsi = v4035;

    // 0x180599e06: sete bl
    rbx = t17;

    // 0x180599e13: mov r9, r8
    r9 = v3870;

    // 0x180599e16: xor r9, rdi
    r9 = v4056;

    // 0x180599e1d: mov rcx, r9
    rcx = v4067;

    // 0x180599e24: mov r10, r9
    r10 = v4067;

    // 0x180599e4e: mov r11, rdi
    r11 = v4138;

    // 0x180599e5b: mov r9, r8
    r9 = v3870;

    // 0x180599e5e: xor r9, rdi
    r9 = v4142;

    // 0x180599e65: mov rcx, r9
    rcx = v4153;

    // 0x180599e6c: mov r10, r9
    r10 = v4153;

    // 0x180599e8b: add rsi, rax
    rsi = v4043;

    // 0x180599ea2: add r12, rsi
    r12 = v4220;

    // 0x180599eaf: mov r10, qword ptr [rbp - 0x18]
    r10 = v3027;

    // 0x180599eb3: mov rsi, r10
    rsi = v4260;

    // 0x180599eb6: xor rsi, rdx
    rsi = t18;

    // 0x180599eb9: imul rsi, rdx
    rsi = t19;

    // 0x180599ebd: mov rcx, rsi
    rcx = v4271;

    // 0x180599ec0: shr rcx, 0x3c
    rcx = t20;

    // 0x180599ec4: mov rax, rsi
    rax = v4271;

    // 0x180599ec7: shr rax, 0x20
    rax = t21;

    // 0x180599ecb: shr rax, cl
    rax = t22;

    // 0x180599ece: xor rax, rsi
    rax = t23;

    // 0x180599edb: mov r8, r10
    r8 = v4260;

    // 0x180599ede: xor r8, rdi
    r8 = t24;

    // 0x180599ee1: imul r8, rdi
    r8 = t25;

    // 0x180599ee5: mov rcx, r8
    rcx = v4318;

    // 0x180599ee8: shr rcx, 0x3c
    rcx = t26;

    // 0x180599eec: mov rsi, r8
    rsi = v4318;

    // 0x180599eef: shr rsi, 0x20
    rsi = t27;

    // 0x180599ef3: shr rsi, cl
    rsi = t28;

    // 0x180599ef6: imul rax, rdx
    rax = t29;

    // 0x180599efa: xor rsi, r8
    rsi = t30;

    // 0x180599efd: imul rsi, rdi
    rsi = t31;

    // 0x180599f01: xor rsi, rax
    rsi = t32;

    // 0x180599f0e: mov rdi, r10
    rdi = v4260;

    // 0x180599f11: xor rdi, rdx
    rdi = t33;

    // 0x180599f14: imul rdi, rdx
    rdi = t34;

    // 0x180599f18: mov rcx, rdi
    rcx = v4380;

    // 0x180599f1b: shr rcx, 0x3c
    rcx = t35;

    // 0x180599f1f: mov r8, rdi
    r8 = v4380;

    // 0x180599f22: shr r8, 0x20
    r8 = t36;

    // 0x180599f26: shr r8, cl
    r8 = t37;

    // 0x180599f33: xor rcx, rsi
    rcx = t38;

    // 0x180599f36: xor r8, rdi
    r8 = t39;

    // 0x180599f39: imul r8, rdx
    r8 = t40;

    // 0x180599f3d: xor r8, rax
    r8 = t41;

    // 0x180599f4a: xor rdx, r8
    rdx = t42;

    // 0x180599f4d: or rdx, rcx
    rdx = t43;

    // 0x180599f5a: mov rdi, r10
    rdi = v4260;

    // 0x180599f5d: xor rdi, rsi
    rdi = t44;

    // 0x180599f60: imul rdi, rsi
    rdi = t45;

    // 0x180599f64: mov rcx, rdi
    rcx = v4463;

    // 0x180599f67: shr rcx, 0x3c
    rcx = t46;

    // 0x180599f6b: mov r8, rdi
    r8 = v4463;

    // 0x180599f6e: shr r8, 0x20
    r8 = t47;

    // 0x180599f72: shr r8, cl
    r8 = t48;

    // 0x180599f75: xor r8, rdi
    r8 = t49;

    // 0x180599f78: imul r8, rsi
    r8 = t50;

    // 0x180599f7c: xor r8, rax
    r8 = t51;

    // 0x180599f89: xor rcx, r8
    rcx = t52;

    // 0x180599f8c: mov r9, r15
    r9 = v2833;

    // 0x180599f96: mov r13, qword ptr [rbp - 8]
    r13 = v2861;

    // 0x180599fb1: imul r15, rsi
    r15 = v4545;

    // 0x180599fb7: or rcx, rdx
    rcx = t53;

    // 0x180599fba: sete sil
    rsi = t54;

    // 0x180599fbe: and r13d, esi
    r13 = t55;

    // 0x180599fcb: mov rsi, r10
    rsi = v4260;

    // 0x180599fce: xor rsi, rdx
    rsi = t56;

    // 0x180599fd1: imul rsi, rdx
    rsi = t57;

    // 0x180599fd5: mov rcx, rsi
    rcx = v4605;

    // 0x180599fd8: shr rcx, 0x3c
    rcx = t58;

    // 0x180599fdc: mov rdi, rsi
    rdi = v4605;

    // 0x180599fdf: shr rdi, 0x20
    rdi = t59;

    // 0x180599fe3: shr rdi, cl
    rdi = t60;

    // 0x180599fe6: xor rdi, rsi
    rdi = t61;

    // 0x180599fe9: imul rdi, rdx
    rdi = t62;

    // 0x180599fed: xor rdi, rax
    rdi = t63;

    // 0x180599ff4: mov rax, rdi
    rax = v4645;

    // 0x180599ff7: sub rax, r12
    rax = t64;

    // 0x180599ffa: sub rax, r15
    rax = t65;

    // 0x18059a007: add r11, rax
    r11 = t66;

    // 0x18059a014: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2829;

    // 0x18059a018: mov rsi, rdi
    rsi = v4693;

    // 0x18059a01b: xor rsi, rdx
    rsi = t67;

    // 0x18059a01e: imul rsi, rdx
    rsi = t68;

    // 0x18059a022: mov rcx, rsi
    rcx = v4704;

    // 0x18059a025: shr rcx, 0x3c
    rcx = t69;

    // 0x18059a029: mov rax, rsi
    rax = v4704;

    // 0x18059a02c: shr rax, 0x20
    rax = t70;

    // 0x18059a030: shr rax, cl
    rax = t71;

    // 0x18059a033: xor rax, rsi
    rax = t72;

    // 0x18059a040: mov rbx, rdi
    rbx = v4693;

    // 0x18059a043: xor rbx, rsi
    rbx = t73;

    // 0x18059a046: imul rbx, rsi
    rbx = t74;

    // 0x18059a04a: mov rcx, rbx
    rcx = v4751;

    // 0x18059a04d: shr rcx, 0x3c
    rcx = t75;

    // 0x18059a051: mov r10, rbx
    r10 = v4751;

    // 0x18059a054: shr r10, 0x20
    r10 = t76;

    // 0x18059a058: shr r10, cl
    r10 = t77;

    // 0x18059a05b: imul rax, rdx
    rax = t78;

    // 0x18059a05f: xor r10, rbx
    r10 = t79;

    // 0x18059a062: imul r10, rsi
    r10 = t80;

    // 0x18059a066: xor rax, r10
    rax = t81;

    // 0x18059a073: mov rsi, rdi
    rsi = v4693;

    // 0x18059a076: xor rsi, rdx
    rsi = t82;

    // 0x18059a079: imul rsi, rdx
    rsi = t83;

    // 0x18059a07d: mov rcx, rsi
    rcx = v4813;

    // 0x18059a080: shr rcx, 0x3c
    rcx = t84;

    // 0x18059a084: mov rbx, rsi
    rbx = v4813;

    // 0x18059a087: shr rbx, 0x20
    rbx = t85;

    // 0x18059a08b: shr rbx, cl
    rbx = t86;

    // 0x18059a098: xor rcx, rax
    rcx = t87;

    // 0x18059a09b: xor rbx, rsi
    rbx = t88;

    // 0x18059a09e: imul rbx, rdx
    rbx = t89;

    // 0x18059a0a2: xor rbx, r10
    rbx = t90;

    // 0x18059a0af: xor r14, rbx
    r14 = t91;

    // 0x18059a0b2: or r14, rcx
    r14 = t92;

    // 0x18059a0bf: mov rsi, rdi
    rsi = v4693;

    // 0x18059a0c2: xor rsi, rax
    rsi = t93;

    // 0x18059a0c5: imul rsi, rax
    rsi = t94;

    // 0x18059a0c9: mov rcx, rsi
    rcx = v4896;

    // 0x18059a0cc: shr rcx, 0x3c
    rcx = t95;

    // 0x18059a0d0: mov rbx, rsi
    rbx = v4896;

    // 0x18059a0d3: shr rbx, 0x20
    rbx = t96;

    // 0x18059a0d7: shr rbx, cl
    rbx = t97;

    // 0x18059a0da: xor rbx, rsi
    rbx = t98;

    // 0x18059a0dd: imul rbx, rax
    rbx = t99;

    // 0x18059a0e1: xor rbx, r10
    rbx = t100;

    // 0x18059a0ee: xor rcx, rbx
    rcx = t101;

    // 0x18059a0f1: imul r11, r13
    r11 = t102;

    // 0x18059a0f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v3385;

    // 0x18059a103: lea rdx, [r15 + r11]
    rdx = t103;

    // 0x18059a107: add rdx, r12
    rdx = t104;

    // 0x18059a114: sub rsi, rdx
    rsi = t105;

    // 0x18059a11e: imul rsi, rax
    rsi = v4990;

    // 0x18059a124: or rcx, r14
    rcx = t106;

    // 0x18059a127: sete bl
    rbx = t107;

    // 0x18059a134: xor rdi, r9
    rdi = t108;

    // 0x18059a137: imul rdi, r9
    rdi = t109;

    // 0x18059a13b: mov rax, rdi
    rax = v5040;

    // 0x18059a13e: shr rax, 0x3c
    rax = t110;

    // 0x18059a142: mov r14, rdi
    r14 = v5040;

    // 0x18059a145: shr r14, 0x20
    r14 = t111;

    // 0x18059a149: mov ecx, eax
    rcx = t112;

    // 0x18059a14b: shr r14, cl
    r14 = t113;

    // 0x18059a14e: and ebx, r8d
    rbx = t114;

    // 0x18059a151: xor r14, rdi
    r14 = t115;

    // 0x18059a154: imul r14, r9
    r14 = t116;

    // 0x18059a158: xor r14, r10
    r14 = t117;

    // 0x18059a15b: sub r14, r12
    r14 = t118;

    // 0x18059a15e: sub r14, r15
    r14 = t119;

    // 0x18059a161: sub r14, r11
    r14 = t120;

    // 0x18059a164: sub r14, rsi
    r14 = t121;

    // 0x18059a171: add rcx, r14
    rcx = t122;

    // 0x18059a174: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2816;

    // 0x18059a178: add rdx, rdi
    rdx = t123;

    // 0x18059a17b: add rdx, rsi
    rdx = t124;

    // 0x18059a188: add r10, rdx
    r10 = t125;

    // 0x18059a18b: imul rcx, rbx
    rcx = t126;

    // 0x18059a18f: add r10, rcx
    r10 = t127;

    // 0x18059a192: mov rax, qword ptr [rbp - 0x10]
    rax = v3188;

    // 0x18059a196: or rax, qword ptr [rbp - 0x98]
    rax = v2912;

    // 0x18059a19d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3001;

    // 0x18059a1a4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3083;

    // 0x18059a1a8: sub rcx, rdx
    rcx = t128;

    // 0x18059a1ab: mov r12, qword ptr [rbp - 0x48]
    r12 = v4553;

    // 0x18059a1af: or r12, r13
    r12 = t129;

    // 0x18059a1b2: mov r13, qword ptr [rbp - 0x30]
    r13 = v4998;

    // 0x18059a1b6: or rax, r13
    rax = v5210;

    // 0x18059a1b9: or rax, rbx
    rax = t130;

    // 0x18059a1bc: or rax, r12
    rax = t131;

    // 0x18059a1bf: mov r14, r12
    r14 = v5203;

    // 0x18059a1c2: mov r8, qword ptr [rbp - 0x50]
    r8 = v4184;

    // 0x18059a1c6: or rax, r8
    rax = v5226;

    // 0x18059a1c9: imul rcx, rax
    rcx = t132;

    // 0x18059a1cd: mov r9, rax
    r9 = v5237;

    // 0x18059a1d0: add rcx, rdx
    rcx = t133;

    // 0x18059a1d3: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x18059a1e5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3113;

    // 0x18059a1ec: mov rcx, rsi
    rcx = v5284;

    // 0x18059a1f5: add rcx, rsi
    rcx = v5284;

    // 0x18059a1ff: add rsi, rax
    rsi = v5282;

    // 0x18059a221: or rcx, rdx
    rcx = v5362;

    // 0x18059a224: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x18059a228: sub rax, rcx
    rax = t134;

    // 0x18059a22b: mov r11, r9
    r11 = v5248;

    // 0x18059a232: imul rax, r9
    rax = t135;

    // 0x18059a236: add rax, rcx
    rax = t136;

    // 0x18059a248: mov r9, qword ptr [rbp - 0x38]
    r9 = v2833;

    // 0x18059a24f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2831;

    // 0x18059a256: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3040;

    // 0x18059a25d: sub rcx, rdx
    rcx = t137;

    // 0x18059a260: sub rcx, rax
    rcx = t138;

    // 0x18059a263: mov rsi, rcx
    rsi = v5452;

    // 0x18059a270: add rcx, rsi
    rcx = t139;

    // 0x18059a283: imul rcx, r11
    rcx = t140;

    // 0x18059a287: add rdx, rcx
    rdx = t141;

    // 0x18059a29f: mov rax, rdi
    rax = v5140;

    // 0x18059a2b2: imul rdx, r13
    rdx = v5534;

    // 0x18059a2c7: mov r15, qword ptr [rbp - 0x70]
    r15 = v4015;

    // 0x18059a2cb: imul r11, r15
    r11 = v5548;

    // 0x18059a2dc: mov rax, r8
    rax = v5235;

    // 0x18059a2e3: sub r11, rsi
    r11 = v5558;

    // 0x18059a2f3: mov r8, r14
    r8 = v5233;

    // 0x18059a2f6: imul rdi, r14
    rdi = t142;

    // 0x18059a2fa: sub r11, rdi
    r11 = t143;

    // 0x18059a307: add r14, r11
    r14 = t144;

    // 0x18059a30a: imul r14, r13
    r14 = v5612;

    // 0x18059a30e: or r13, r15
    r13 = v5210;

    // 0x18059a311: or r13, rbx
    r13 = t145;

    // 0x18059a314: or r13, r8
    r13 = t146;

    // 0x18059a317: or r13, rax
    r13 = v5638;

    // 0x18059a31a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3053;

    // 0x18059a321: mov r8, qword ptr [rbp - 0x78]
    r8 = v3109;

    // 0x18059a325: sub rax, r8
    rax = t147;

    // 0x18059a328: imul r13, rax
    r13 = t148;

    // 0x18059a32c: add r13, r8
    r13 = t149;

    // 0x18059a344: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3066;

    // 0x18059a34b: sub r9, rax
    r9 = t150;

    // 0x18059a358: add r8, r9
    r8 = t151;

    // 0x18059a368: mov r13, qword ptr [rbp - 0x10]
    r13 = v5248;

    // 0x18059a36c: imul r8, r13
    r8 = t152;

    // 0x18059a370: add r9, r8
    r9 = t153;

    // 0x18059a37b: mov rax, qword ptr [rbp - 0x20]
    rax = v3096;

    // 0x18059a37f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3337;

    // 0x18059a386: sub rax, r8
    rax = t154;

    // 0x18059a389: imul rax, r13
    rax = t155;

    // 0x18059a38d: add rax, r8
    rax = t156;

    // 0x18059a3ba: add rax, qword ptr [rbp - 0x58]
    rax = t157;

    // 0x18059a3be: imul rax, qword ptr [rbp - 8]
    rax = t158;

    // 0x18059a3c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2816;

    // 0x18059a3c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3014;

    // 0x18059a3de: add rcx, rax
    rcx = t159;

    // 0x18059a3f3: imul rax, r15
    rax = v5870;

    // 0x18059a3f7: sub r11, r14
    r11 = t160;

    // 0x18059a404: add rcx, r11
    rcx = t161;

    // 0x18059a407: imul rcx, rbx
    rcx = t162;

    // 0x18059a40e: add rax, rsi
    rax = v5898;

    // 0x18059a411: add rax, rdi
    rax = t163;

    // 0x18059a414: add rax, r14
    rax = t164;

    // 0x18059a417: add rax, rcx
    rax = t165;

    // 0x18059a424: add rcx, rax
    rcx = t166;

    // 0x18059a427: add rcx, r10
    rcx = t167;

    // 0x18059a431: pop rbp
    rbp = v2057;

    // 0x181160392: mov rbp, rsp
    rbp = v5969;

    // 0x18116039c: mov rax, qword ptr [r12]
    rax = v5172;

    // 0x1811603a7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811603b0: mov rax, qword ptr [r12 + 0x38]
    rax = v5250;

    // 0x1811603bc: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811603c8: mov rax, qword ptr [r12 + 0x78]
    rax = v5410;

    // 0x1811603d4: mov r8, qword ptr [r12 + 0xa0]
    r8 = v5668;

    // 0x1811603e0: mov r13, qword ptr [r12 + 0x198]
    r13 = v5796;

    // 0x181160407: mov rsi, rdx
    rsi = v6097;

    // 0x18116040a: add rax, r8
    rax = t168;

    // 0x181160414: mov rcx, rdx
    rcx = v6109;

    // 0x181160417: mov r11, rdx
    r11 = v6109;

    // 0x18116041a: sub rcx, rax
    rcx = t169;

    // 0x181160427: add rdx, rcx
    rdx = t170;

    // 0x18116042a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5494;

    // 0x18116043d: add rdx, rax
    rdx = v6101;

    // 0x181160440: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18116044c: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181160454: mov rax, qword ptr [r12 + 0xc8]
    rax = v5732;

    // 0x181160463: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181160481: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181160490: mov rax, qword ptr [r12 + 0x170]
    rax = v5767;

    // 0x18116049f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1811604cc: sub rax, r8
    rax = v6264;

    // 0x1811604e7: mov r10, rcx
    r10 = v6301;

    // 0x1811604ee: mov rdx, rsi
    rdx = v6099;

    // 0x18116051b: mov rax, r11
    rax = v6113;

    // 0x18116051e: sub rax, r8
    rax = v6364;

    // 0x181160521: sub rax, r10
    rax = v6366;

    // 0x18116052c: mov r8, rcx
    r8 = v6362;

    // 0x181160540: mov rax, r9
    rax = v6171;

    // 0x181160561: mov rdi, rdx
    rdi = v6318;

    // 0x18116057d: mov rbx, rax
    rbx = v6419;

    // 0x181160591: mov rax, r11
    rax = v6468;

    // 0x18116059b: mov rdx, r11
    rdx = v6468;

    // 0x1811605c7: sub rax, rdi
    rax = v6582;

    // 0x1811605ed: sub rsi, rdi
    rsi = v6452;

    // 0x1811605f3: add r15, rdi
    r15 = v6659;

    // 0x1811605f6: sub rsi, rax
    rsi = v6651;

    // 0x1811605f9: add r15, rax
    r15 = v6667;

    // 0x181160600: add r15, rsi
    r15 = v6683;

    // 0x18116060c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6199;

    // 0x181160615: mov r8, qword ptr [rbp - 0x18]
    r8 = v6004;

    // 0x181160619: and ecx, r8d
    rcx = t171;

    // 0x181160628: lea ecx, [rax + rcx*2]
    rcx = t172;

    // 0x18116062b: lea esi, [rdx + r8]
    rsi = t173;

    // 0x18116062f: mov eax, esi
    rax = t173;

    // 0x181160631: sub esi, ecx
    rsi = t174;

    // 0x181160633: mov rcx, r8
    rcx = v6727;

    // 0x181160636: shr rcx, 0x17
    rcx = t175;

    // 0x18116063a: mov rdi, rdx
    rdi = v6723;

    // 0x181160641: and edi, ecx
    rdi = t176;

    // 0x181160648: mov ecx, r8d
    rcx = t177;

    // 0x18116064b: and ecx, ebx
    rcx = t178;

    // 0x18116064d: and eax, ebx
    rax = t179;

    // 0x18116064f: and esi, ebx
    rsi = t180;

    // 0x181160651: mov r10, rdx
    r10 = v6723;

    // 0x181160658: mov r13, r8
    r13 = v6727;

    // 0x18116065b: shr r13, 0x18
    r13 = t181;

    // 0x18116065f: lea r14d, [r10 + r13]
    r14 = t182;

    // 0x181160663: and r13d, ebx
    r13 = t183;

    // 0x18116066b: seta r11b
    r11 = t184;

    // 0x181160674: seta r9b
    r9 = t185;

    // 0x181160678: add r14d, r11d
    r14 = t186;

    // 0x18116067b: mov r15d, r14d
    r15 = t186;

    // 0x18116067e: and r15d, ebx
    r15 = t187;

    // 0x181160681: sub r14d, edi
    r14 = t188;

    // 0x181160684: sub r14d, r9d
    r14 = t189;

    // 0x181160687: and ebx, r14d
    rbx = t190;

    // 0x18116068a: shl r14, 0x18
    r14 = t191;

    // 0x18116068e: or rsi, r14
    rsi = t192;

    // 0x181160691: mov rax, rdx
    rax = v6723;

    // 0x181160698: mov rcx, r8
    rcx = v6727;

    // 0x18116069b: shr rcx, 0x2f
    rcx = t193;

    // 0x1811606a5: shr r8, 0x30
    r8 = t194;

    // 0x1811606b6: seta r12b
    r12 = t195;

    // 0x1811606ba: add r10d, r11d
    r10 = t196;

    // 0x1811606c7: sete r13b
    r13 = t197;

    // 0x1811606cb: and r13d, r11d
    r13 = t198;

    // 0x1811606ce: or r13d, r12d
    r13 = t199;

    // 0x1811606d7: seta r10b
    r10 = t200;

    // 0x1811606db: add edi, r9d
    rdi = t201;

    // 0x1811606de: neg edi
    rdi = t202;

    // 0x1811606e8: sete bl
    rbx = t203;

    // 0x1811606eb: and ebx, r9d
    rbx = t204;

    // 0x1811606ee: or ebx, r10d
    rbx = t205;

    // 0x1811606f1: add ebx, eax
    rbx = t205;

    // 0x1811606f3: add r8d, edx
    r8 = t206;

    // 0x1811606f6: add r8d, r13d
    r8 = t207;

    // 0x1811606f9: sub r8d, ebx
    r8 = t208;

    // 0x181160706: and rcx, rsi
    rcx = t209;

    // 0x181160709: shl r8, 0x30
    r8 = t210;

    // 0x18116070d: or rcx, r8
    rcx = t211;

    // 0x18116071e: mov r14, qword ptr [rbp - 0x58]
    r14 = v6069;

    // 0x181160725: sub rax, rcx
    rax = t212;

    // 0x181160732: add rsi, rax
    rsi = t213;

    // 0x181160735: mov r10, qword ptr [rbp - 0x38]
    r10 = v6362;

    // 0x18116073d: add rsi, rcx
    rsi = v7173;

    // 0x181160749: mov r8, qword ptr [rbp - 0x88]
    r8 = v6468;

    // 0x181160764: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6520;

    // 0x181160785: mov rcx, rdi
    rcx = v7314;

    // 0x18116078e: imul rcx, rsi
    rcx = v7318;

    // 0x1811607a0: mov r11, qword ptr [rbp - 0x10]
    r11 = v6500;

    // 0x1811607ba: mov rax, rdi
    rax = v7314;

    // 0x1811607c0: imul rax, rsi
    rax = v7399;

    // 0x1811607ed: mov rcx, rdi
    rcx = v7314;

    // 0x1811607f3: imul rdi, rsi
    rdi = v7478;

    // 0x18116081e: mov rax, rcx
    rax = v7476;

    // 0x181160824: imul rax, rsi
    rax = v7555;

    // 0x18116084f: mov rax, rcx
    rax = v7476;

    // 0x181160855: imul rax, rsi
    rax = v7632;

    // 0x181160882: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6056;

    // 0x181160886: mov rax, rdi
    rax = v7707;

    // 0x181160889: sub rax, rcx
    rax = t214;

    // 0x18116088f: imul rcx, rsi
    rcx = v7719;

    // 0x1811608a7: add rcx, rax
    rcx = t215;

    // 0x1811608b4: add rax, rcx
    rax = t216;

    // 0x1811608d4: mov rcx, rdx
    rcx = v7268;

    // 0x1811608f1: mov rbx, r14
    rbx = v7193;

    // 0x1811608fb: mov rdx, rdi
    rdx = v7707;

    // 0x1811608fe: sub rdx, r15
    rdx = t217;

    // 0x181160901: add rdx, rcx
    rdx = t218;

    // 0x181160904: mov rcx, rdx
    rcx = v7848;

    // 0x181160911: add rdx, rcx
    rdx = t219;

    // 0x181160914: mov r8, qword ptr [rbp - 0x110]
    r8 = v6225;

    // 0x18116091b: mov ecx, r8d
    rcx = t220;

    // 0x181160928: mov r11, rcx
    r11 = v7871;

    // 0x18116092b: mov r13, rcx
    r13 = v7871;

    // 0x18116092e: xor r11, rdi
    r11 = t221;

    // 0x181160931: imul r11, rdi
    r11 = t222;

    // 0x181160935: mov rcx, r11
    rcx = v7886;

    // 0x181160938: shr rcx, 0x3c
    rcx = t223;

    // 0x18116093c: mov rsi, r11
    rsi = v7886;

    // 0x18116093f: shr rsi, 0x20
    rsi = t224;

    // 0x181160943: shr rsi, cl
    rsi = t225;

    // 0x181160946: xor rsi, r11
    rsi = t226;

    // 0x181160953: mov r14, r13
    r14 = v7877;

    // 0x181160956: xor r14, r11
    r14 = t227;

    // 0x181160959: imul r14, r11
    r14 = t228;

    // 0x18116095d: mov rcx, r14
    rcx = v7933;

    // 0x181160960: shr rcx, 0x3c
    rcx = t229;

    // 0x181160964: mov r12, r14
    r12 = v7933;

    // 0x181160967: shr r12, 0x20
    r12 = t230;

    // 0x18116096b: shr r12, cl
    r12 = t231;

    // 0x18116096e: imul rsi, rdi
    rsi = t232;

    // 0x181160972: xor r12, r14
    r12 = t233;

    // 0x181160975: imul r12, r11
    r12 = t234;

    // 0x18116097d: xor r12, rsi
    r12 = t235;

    // 0x181160980: mov r10, rsi
    r10 = v7962;

    // 0x181160990: sete sil
    rsi = t236;

    // 0x1811609a6: mov r11, r13
    r11 = v7877;

    // 0x1811609a9: xor r11, rdi
    r11 = t237;

    // 0x1811609ac: imul r11, rdi
    r11 = t238;

    // 0x1811609b0: mov rcx, r11
    rcx = v8028;

    // 0x1811609b3: shr rcx, 0x3c
    rcx = t239;

    // 0x1811609b7: mov r14, r11
    r14 = v8028;

    // 0x1811609ba: shr r14, 0x20
    r14 = t240;

    // 0x1811609be: shr r14, cl
    r14 = t241;

    // 0x1811609c1: xor r14, r11
    r14 = t242;

    // 0x1811609c4: imul r14, rdi
    r14 = t243;

    // 0x1811609c8: mov r12, r10
    r12 = v7988;

    // 0x1811609d2: xor r14, r10
    r14 = t244;

    // 0x1811609e2: sete r10b
    r10 = t245;

    // 0x1811609f4: mov r11, r13
    r11 = v7877;

    // 0x1811609f7: xor r11, rdi
    r11 = t246;

    // 0x1811609fa: imul r11, rdi
    r11 = t247;

    // 0x1811609fe: mov rcx, r11
    rcx = v8115;

    // 0x181160a01: shr rcx, 0x3c
    rcx = t248;

    // 0x181160a05: mov r14, r11
    r14 = v8115;

    // 0x181160a08: shr r14, 0x20
    r14 = t249;

    // 0x181160a0c: shr r14, cl
    r14 = t250;

    // 0x181160a0f: xor r14, r11
    r14 = t251;

    // 0x181160a12: imul r14, rdi
    r14 = t252;

    // 0x181160a16: mov ecx, r10d
    rcx = t253;

    // 0x181160a19: and cl, sil
    rcx = t254;

    // 0x181160a1c: xor r14, r12
    r14 = t255;

    // 0x181160a31: sete sil
    rsi = t256;

    // 0x181160a3b: movzx ecx, cl
    rcx = t257;

    // 0x181160a3e: and ecx, esi
    rcx = t258;

    // 0x181160a44: imul rdx, rcx
    rdx = t259;

    // 0x181160a4b: sub r15, r9
    r15 = v8220;

    // 0x181160a4e: add r15, rdx
    r15 = t260;

    // 0x181160a51: mov r10, r15
    r10 = v8236;

    // 0x181160a54: add r9, rax
    r9 = v7790;

    // 0x181160a61: mov rdi, r8
    rdi = v7868;

    // 0x181160a64: xor rdi, rdx
    rdi = t261;

    // 0x181160a67: imul rdi, rdx
    rdi = t262;

    // 0x181160a6b: mov rcx, rdi
    rcx = v8265;

    // 0x181160a6e: shr rcx, 0x3c
    rcx = t263;

    // 0x181160a72: mov rax, rdi
    rax = v8265;

    // 0x181160a75: shr rax, 0x20
    rax = t264;

    // 0x181160a79: shr rax, cl
    rax = t265;

    // 0x181160a7c: xor rax, rdi
    rax = t266;

    // 0x181160a89: mov r14, r8
    r14 = v7868;

    // 0x181160a8c: xor r14, rdi
    r14 = t267;

    // 0x181160a8f: imul r14, rdi
    r14 = t268;

    // 0x181160a93: mov rcx, r14
    rcx = v8312;

    // 0x181160a96: shr rcx, 0x3c
    rcx = t269;

    // 0x181160a9a: mov r11, r14
    r11 = v8312;

    // 0x181160a9d: shr r11, 0x20
    r11 = t270;

    // 0x181160aa1: shr r11, cl
    r11 = t271;

    // 0x181160aa4: imul rax, rdx
    rax = t272;

    // 0x181160aa8: xor r11, r14
    r11 = t273;

    // 0x181160aab: imul r11, rdi
    r11 = t274;

    // 0x181160aaf: xor r11, rax
    r11 = t275;

    // 0x181160abc: mov r14, r8
    r14 = v7868;

    // 0x181160abf: xor r14, rdx
    r14 = t276;

    // 0x181160ac2: imul r14, rdx
    r14 = t277;

    // 0x181160ac6: mov rcx, r14
    rcx = v8374;

    // 0x181160ac9: shr rcx, 0x3c
    rcx = t278;

    // 0x181160acd: mov r12, r14
    r12 = v8374;

    // 0x181160ad0: shr r12, 0x20
    r12 = t279;

    // 0x181160ad4: shr r12, cl
    r12 = t280;

    // 0x181160ae1: add r15, r11
    r15 = t281;

    // 0x181160ae4: xor r12, r14
    r12 = t282;

    // 0x181160ae7: imul r12, rdx
    r12 = t283;

    // 0x181160aeb: xor r12, rax
    r12 = t284;

    // 0x181160af8: xor r11, r12
    r11 = t285;

    // 0x181160b05: mov r14, r8
    r14 = v7868;

    // 0x181160b08: xor r14, rdx
    r14 = t286;

    // 0x181160b0b: imul r14, rdx
    r14 = t287;

    // 0x181160b0f: mov rcx, r14
    rcx = v8451;

    // 0x181160b12: shr rcx, 0x3c
    rcx = t288;

    // 0x181160b16: mov r12, r14
    r12 = v8451;

    // 0x181160b19: shr r12, 0x20
    r12 = t289;

    // 0x181160b1d: shr r12, cl
    r12 = t290;

    // 0x181160b20: xor r12, r14
    r12 = t291;

    // 0x181160b23: imul r12, rdx
    r12 = t292;

    // 0x181160b27: xor r12, rax
    r12 = t293;

    // 0x181160b34: xor rcx, r12
    rcx = t294;

    // 0x181160b45: or rcx, r11
    rcx = t295;

    // 0x181160b48: sete sil
    rsi = t296;

    // 0x181160b56: xor r8, r11
    r8 = t297;

    // 0x181160b59: imul r8, r11
    r8 = t298;

    // 0x181160b5d: mov rcx, r8
    rcx = v8547;

    // 0x181160b60: shr rcx, 0x3c
    rcx = t299;

    // 0x181160b64: mov r12, r8
    r12 = v8547;

    // 0x181160b67: shr r12, 0x20
    r12 = t300;

    // 0x181160b6b: shr r12, cl
    r12 = t301;

    // 0x181160b6e: xor r12, r8
    r12 = t302;

    // 0x181160b71: imul r12, r11
    r12 = t303;

    // 0x181160b75: xor r12, rax
    r12 = t304;

    // 0x181160b87: sete cl
    rcx = t305;

    // 0x181160b8a: mov rax, rcx
    rax = v8611;

    // 0x181160b97: mov r10, qword ptr [rbp - 0x70]
    r10 = v6158;

    // 0x181160b9b: mov r12, r10
    r12 = v8617;

    // 0x181160b9e: xor r12, r14
    r12 = t306;

    // 0x181160ba1: imul r12, r14
    r12 = t307;

    // 0x181160ba5: mov rcx, r12
    rcx = v8628;

    // 0x181160ba8: shr rcx, 0x3c
    rcx = t308;

    // 0x181160bac: mov rdx, r12
    rdx = v8628;

    // 0x181160baf: shr rdx, 0x20
    rdx = t309;

    // 0x181160bb3: shr rdx, cl
    rdx = t310;

    // 0x181160bb6: and eax, esi
    rax = t311;

    // 0x181160bb8: mov rsi, rax
    rsi = v8658;

    // 0x181160bc2: xor rdx, r12
    rdx = t312;

    // 0x181160bc5: imul rdx, r14
    rdx = t313;

    // 0x181160bd3: mov r14, r10
    r14 = v8617;

    // 0x181160bd6: xor r14, rax
    r14 = t314;

    // 0x181160bd9: imul r14, rax
    r14 = t315;

    // 0x181160bdd: mov rcx, r14
    rcx = v8700;

    // 0x181160be0: shr rcx, 0x3c
    rcx = t316;

    // 0x181160be4: mov r12, r14
    r12 = v8700;

    // 0x181160be7: shr r12, 0x20
    r12 = t317;

    // 0x181160beb: shr r12, cl
    r12 = t318;

    // 0x181160bee: xor r12, r14
    r12 = t319;

    // 0x181160bf1: imul r12, rax
    r12 = t320;

    // 0x181160bf5: imul r15, rsi
    r15 = t321;

    // 0x181160bf9: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6099;

    // 0x181160c14: sub rsi, r15
    rsi = t322;

    // 0x181160c17: add rsi, 0x3fcff
    rsi = t323;

    // 0x181160c22: xor r12, rdx
    r12 = t324;

    // 0x181160c34: sete bl
    rbx = t325;

    // 0x181160c44: mov rax, r10
    rax = v8617;

    // 0x181160c47: xor rax, r14
    rax = t326;

    // 0x181160c4a: imul rax, r14
    rax = t327;

    // 0x181160c4e: mov rcx, rax
    rcx = v8830;

    // 0x181160c51: shr rcx, 0x3c
    rcx = t328;

    // 0x181160c55: mov r12, rax
    r12 = v8830;

    // 0x181160c58: shr r12, 0x20
    r12 = t329;

    // 0x181160c5c: shr r12, cl
    r12 = t330;

    // 0x181160c5f: xor r12, rax
    r12 = t331;

    // 0x181160c62: imul r12, r14
    r12 = t332;

    // 0x181160c66: xor r12, rdx
    r12 = t333;

    // 0x181160c78: mov rax, qword ptr [rbp - 0x98]
    rax = v6253;

    // 0x181160c7f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6301;

    // 0x181160c87: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6382;

    // 0x181160c95: sete cl
    rcx = t334;

    // 0x181160c98: mov edi, ecx
    rdi = t335;

    // 0x181160ca7: mov r14, r10
    r14 = v8617;

    // 0x181160caa: xor r14, rax
    r14 = t336;

    // 0x181160cad: imul r14, rax
    r14 = t337;

    // 0x181160cb1: mov rcx, r14
    rcx = v8938;

    // 0x181160cb4: shr rcx, 0x3c
    rcx = t338;

    // 0x181160cb8: mov r12, r14
    r12 = v8938;

    // 0x181160cbb: shr r12, 0x20
    r12 = t339;

    // 0x181160cbf: shr r12, cl
    r12 = t340;

    // 0x181160ccc: mov r13, qword ptr [rbp - 0x48]
    r13 = v6695;

    // 0x181160cd0: mov r11, qword ptr [rbp - 0x40]
    r11 = v7226;

    // 0x181160cd8: xor r12, r14
    r12 = t341;

    // 0x181160cdb: imul r12, rax
    r12 = t342;

    // 0x181160cdf: xor r12, rdx
    r12 = t343;

    // 0x181160cf1: mov rax, qword ptr [rbp - 0x78]
    rax = v7287;

    // 0x181160cf5: mov r11, qword ptr [rbp - 0x60]
    r11 = v7328;

    // 0x181160d04: mov rax, qword ptr [rbp - 0xe8]
    rax = v7379;

    // 0x181160d0b: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7407;

    // 0x181160d1d: mov rax, qword ptr [rbp - 0xd0]
    rax = v7458;

    // 0x181160d24: mov r11, qword ptr [rbp - 0xc8]
    r11 = v7486;

    // 0x181160d2f: mov rax, qword ptr [rbp - 0xc0]
    rax = v7535;

    // 0x181160d36: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7563;

    // 0x181160d41: mov rax, qword ptr [rbp - 0xb0]
    rax = v7612;

    // 0x181160d48: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7640;

    // 0x181160d5a: mov rax, qword ptr [rbp - 0xa0]
    rax = v7689;

    // 0x181160d61: mov r11, qword ptr [rbp - 0x148]
    r11 = v7727;

    // 0x181160d73: mov rax, qword ptr [rbp - 0x128]
    rax = v8507;

    // 0x181160d82: sete cl
    rcx = t344;

    // 0x181160d88: mov eax, edi
    rax = t335;

    // 0x181160d8a: and al, bl
    rax = t345;

    // 0x181160d8c: mov r11d, ecx
    r11 = t346;

    // 0x181160d9c: xor r10, r8
    r10 = t347;

    // 0x181160d9f: imul r10, r8
    r10 = t348;

    // 0x181160da3: mov rcx, r10
    rcx = v9151;

    // 0x181160da6: shr rcx, 0x3c
    rcx = t349;

    // 0x181160daa: mov rdi, r10
    rdi = v9151;

    // 0x181160dad: shr rdi, 0x20
    rdi = t350;

    // 0x181160db1: shr rdi, cl
    rdi = t351;

    // 0x181160db4: movzx eax, al
    rax = t352;

    // 0x181160dba: xor rdi, r10
    rdi = t353;

    // 0x181160dbd: imul rdi, r8
    rdi = t354;

    // 0x181160dc1: xor rdi, rdx
    rdi = t355;

    // 0x181160dcb: add rsi, r15
    rsi = v8740;

    // 0x181160dce: mov rax, rdi
    rax = v9202;

    // 0x181160dd1: sub rax, rsi
    rax = t356;

    // 0x181160dde: add r9, rax
    r9 = t357;

    // 0x181160de5: add r9, rsi
    r9 = v9220;

    // 0x181160df2: mov rdx, r14
    rdx = v9063;

    // 0x181160df5: xor rdx, rax
    rdx = v9260;

    // 0x181160dfc: mov rcx, rdx
    rcx = v9271;

    // 0x181160e03: mov rdi, rdx
    rdi = v9271;

    // 0x181160e17: mov r8, r14
    r8 = v9063;

    // 0x181160e1a: mov r15, r14
    r15 = v9063;

    // 0x181160e1d: xor r8, rsi
    r8 = v9300;

    // 0x181160e24: mov rcx, r8
    rcx = v9313;

    // 0x181160e2b: mov r14, r8
    r14 = v9313;

    // 0x181160e43: mov rax, qword ptr [rbp - 0x58]
    rax = v6069;

    // 0x181160e49: mov r10, qword ptr [rbp - 0x38]
    r10 = v6362;

    // 0x181160e5a: sub rax, r9
    rax = t358;

    // 0x181160e90: mov r14, r15
    r14 = v9304;

    // 0x181160e93: mov rsi, r15
    rsi = v9304;

    // 0x181160e96: xor rsi, rdx
    rsi = v9438;

    // 0x181160e9d: mov rcx, rsi
    rcx = v9451;

    // 0x181160ea4: mov r8, rsi
    r8 = v9451;

    // 0x181160ee4: mov rsi, r14
    rsi = v9440;

    // 0x181160ee7: mov r10, r14
    r10 = v9440;

    // 0x181160ef1: xor rsi, rdx
    rsi = v9543;

    // 0x181160ef8: mov rcx, rsi
    rcx = v9567;

    // 0x181160eff: mov r14, rsi
    r14 = v9567;

    // 0x181160f3f: mov r14, r10
    r14 = v9547;

    // 0x181160f42: xor r14, rsi
    r14 = v9652;

    // 0x181160f49: mov rcx, r14
    rcx = v9663;

    // 0x181160f50: mov r10, r14
    r10 = v9663;

    // 0x181160f74: mov rdi, r10
    rdi = v9719;

    // 0x181160f77: sub rdi, r9
    rdi = t359;

    // 0x181160f7a: sub rdi, rax
    rdi = v9739;

    // 0x181160f87: mov r10, qword ptr [rbp - 0x10]
    r10 = v7877;

    // 0x181160f8b: xor r10, rsi
    r10 = t360;

    // 0x181160f8e: imul r10, rsi
    r10 = t361;

    // 0x181160f92: mov rcx, r10
    rcx = v9766;

    // 0x181160f95: shr rcx, 0x3c
    rcx = t362;

    // 0x181160f99: mov r8, r10
    r8 = v9766;

    // 0x181160f9c: shr r8, 0x20
    r8 = t363;

    // 0x181160fa0: shr r8, cl
    r8 = t364;

    // 0x181160fad: add rcx, rdi
    rcx = t365;

    // 0x181160fb0: xor r8, r10
    r8 = t366;

    // 0x181160fb3: imul r8, rsi
    r8 = t367;

    // 0x181160fb7: xor r8, qword ptr [rbp - 0xe0]
    r8 = t368;

    // 0x181160fcd: add rsi, r9
    rsi = v9252;

    // 0x181160fd0: mov rdi, r8
    rdi = v9816;

    // 0x181160fd3: sub rdi, r9
    rdi = t369;

    // 0x181160fd6: sub rdi, rax
    rdi = v9850;

    // 0x181160fd9: sub rdi, rcx
    rdi = v9858;

    // 0x181160fdc: mov rax, qword ptr [rbp - 0x58]
    rax = v6069;

    // 0x181160fe0: mov r8, qword ptr [rbp - 0x30]
    r8 = v6638;

    // 0x181160ff1: sub rcx, rsi
    rcx = t370;

    // 0x181160ffc: sub rdi, rcx
    rdi = v9866;

    // 0x181161009: add rax, rdi
    rax = t371;

    // 0x18116100c: add rsi, qword ptr [rbp - 0xf8]
    rsi = t372;

    // 0x181161013: add rsi, rcx
    rsi = v9919;

    // 0x181161020: add r9, rsi
    r9 = t373;

    // 0x181161023: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8198;

    // 0x18116102e: add r9, rax
    r9 = v9937;

    // 0x181161031: mov r15, r11
    r15 = v9184;

    // 0x181161034: or r15, qword ptr [rbp - 0x138]
    r15 = v8746;

    // 0x18116103f: mov r11, qword ptr [rbp - 0x140]
    r11 = v8658;

    // 0x181161046: or r15, r11
    r15 = v9986;

    // 0x181161049: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6004;

    // 0x18116104d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7173;

    // 0x181161051: sub rsi, rdi
    rsi = t374;

    // 0x181161054: mov rax, rsi
    rax = v9999;

    // 0x181161057: mov r13, rsi
    r13 = v9999;

    // 0x18116105a: imul rax, r15
    rax = t375;

    // 0x18116105e: sub r12, rdi
    r12 = t376;

    // 0x181161061: add rdi, rax
    rdi = t377;

    // 0x181161064: sub r12, rax
    r12 = t378;

    // 0x181161067: sub r13, rax
    r13 = t379;

    // 0x18116106a: mov rsi, rdx
    rsi = v9701;

    // 0x18116106d: or rsi, rbx
    rsi = v9387;

    // 0x181161078: add rdi, r12
    rdi = v10023;

    // 0x18116107b: mov r10, r13
    r10 = v10039;

    // 0x18116107e: sub r10, r12
    r10 = v10079;

    // 0x181161081: mov r8, rcx
    r8 = v9947;

    // 0x181161084: mov r13, rcx
    r13 = v9947;

    // 0x18116108b: or r8, r14
    r8 = v9895;

    // 0x181161099: add r10, rdi
    r10 = v10071;

    // 0x1811610a0: mov rdi, r14
    rdi = v9895;

    // 0x1811610a3: or rdi, rbx
    rdi = v9387;

    // 0x1811610a6: or rdi, r11
    rdi = v9986;

    // 0x1811610b3: mov rax, qword ptr [rbp - 0x178]
    rax = v6043;

    // 0x1811610ba: imul r10, rax
    r10 = t380;

    // 0x1811610be: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8902;

    // 0x1811610c5: sub rax, rcx
    rax = v10163;

    // 0x1811610c8: imul r11, rax
    r11 = t381;

    // 0x1811610cc: lea r14, [r11 + rcx]
    r14 = v10179;

    // 0x1811610d0: mov r12, qword ptr [rbp - 0x28]
    r12 = v9101;

    // 0x1811610d4: sub r12, r14
    r12 = t382;

    // 0x1811610d7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9968;

    // 0x1811610df: sub r10, r14
    r10 = t383;

    // 0x1811610e2: add r14, r12
    r14 = v10183;

    // 0x1811610e5: sub r10, r12
    r10 = v10201;

    // 0x1811610e8: add r12, r11
    r12 = v10179;

    // 0x1811610eb: sub rax, r12
    rax = t384;

    // 0x1811610f2: add r14, r10
    r14 = v10209;

    // 0x1811610f5: sub rax, r10
    rax = v10233;

    // 0x1811610fc: add rax, r14
    rax = v10245;

    // 0x1811610ff: or rdi, rcx
    rdi = v10154;

    // 0x181161102: mov rsi, r13
    rsi = v10091;

    // 0x181161109: or rdi, r13
    rdi = v10273;

    // 0x18116110c: or rdi, rdx
    rdi = v10293;

    // 0x18116110f: or rbx, r15
    rbx = v9988;

    // 0x181161112: or rbx, rdx
    rbx = v10307;

    // 0x18116111f: mov r13, qword ptr [rbp - 0x58]
    r13 = v6069;

    // 0x181161126: mov r12, qword ptr [rbp - 0x170]
    r12 = v6421;

    // 0x18116113a: mov r10, qword ptr [rbp - 0x180]
    r10 = v6133;

    // 0x181161141: imul r11, r10
    r11 = t385;

    // 0x18116114f: add r10, r14
    r10 = t386;

    // 0x181161152: add r10, r12
    r10 = t387;

    // 0x181161155: add r11, r12
    r11 = t388;

    // 0x181161158: imul rbx, r10
    rbx = t389;

    // 0x18116115c: sub r11, rbx
    r11 = t390;

    // 0x18116115f: add r11, r14
    r11 = t391;

    // 0x181161162: sub r10, rbx
    r10 = t392;

    // 0x181161165: mov r14, qword ptr [rbp - 0x168]
    r14 = v6419;

    // 0x18116116f: add rdx, rbx
    rdx = t393;

    // 0x181161177: sub r10, r11
    r10 = v10396;

    // 0x18116117a: add rdx, r11
    rdx = v10414;

    // 0x181161187: add r11, rdx
    r11 = t394;

    // 0x18116118e: add r11, r10
    r11 = v10444;

    // 0x181161191: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9623;

    // 0x18116119f: mov r10, qword ptr [rbp - 0x188]
    r10 = v6212;

    // 0x1811611a6: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6017;

    // 0x1811611ad: sub rdx, r10
    rdx = t395;

    // 0x1811611b0: imul rdx, rdi
    rdx = t396;

    // 0x1811611b4: add rdx, r10
    rdx = t397;

    // 0x1811611b7: mov r8, qword ptr [rbp - 0x70]
    r8 = v6158;

    // 0x1811611bb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9086;

    // 0x1811611c2: sub r8, rsi
    r8 = v10497;

    // 0x1811611c5: mov bl, byte ptr [rbp - 1]
    rbx = t398;

    // 0x1811611d7: mov r12, qword ptr [rbp - 0x160]
    r12 = v5258;

    // 0x1811611e2: mov r9, qword ptr [rbp - 0x18]
    r9 = v10126;

    // 0x1811611fd: setne al
    rax = t399;

    // 0x181161200: or al, bl
    rax = t399;

    // 0x181161202: and al, cl
    rax = t399;

    // 0x181161207: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10104;

    // 0x18116120e: or rax, rbx
    rax = v10602;

    // 0x181161211: mov rdx, r8
    rdx = v10501;

    // 0x181161214: imul rdx, rax
    rdx = v10613;

    // 0x181161218: add rdx, rsi
    rdx = v10615;

    // 0x181161231: imul rdx, rax
    rdx = v10640;

    // 0x181161251: mov r9, qword ptr [rbp - 0x190]
    r9 = v6173;

    // 0x181161258: sub r9, rdx
    r9 = t400;

    // 0x181161265: add r8, r9
    r8 = t401;

    // 0x181161268: imul r8, rdi
    r8 = t402;

    // 0x181161279: add rdi, r8
    rdi = t403;

    // 0x181161284: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6186;

    // 0x18116128b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9023;

    // 0x181161292: sub rdx, rcx
    rdx = v10729;

    // 0x181161295: imul rdx, rax
    rdx = v10733;

    // 0x181161299: add rdx, rcx
    rdx = v10741;

    // 0x1811612a4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6199;

    // 0x1811612ab: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9069;

    // 0x1811612b2: sub rdx, rcx
    rdx = v10764;

    // 0x1811612b5: imul rdx, rax
    rdx = v10768;

    // 0x1811612b9: add rdx, rcx
    rdx = v10776;

    // 0x1811612c4: mov rdx, r10
    rdx = v10473;

    // 0x1811612c7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9440;

    // 0x1811612ce: sub rdx, rcx
    rdx = v10799;

    // 0x1811612d1: imul rdx, rax
    rdx = v10803;

    // 0x1811612d5: add rdx, rcx
    rdx = v10811;

    // 0x1811612ea: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6225;

    // 0x1811612f1: imul rax, rdx
    rax = t404;

    // 0x1811612f5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6253;

    // 0x1811612fc: sub rdx, rdi
    rdx = v10836;

    // 0x1811612ff: imul r15, rdx
    r15 = t405;

    // 0x181161303: sub rax, rdi
    rax = v10838;

    // 0x181161306: add rdi, r15
    rdi = v10852;

    // 0x181161309: sub rax, r15
    rax = t406;

    // 0x18116130c: sub rdx, r15
    rdx = t407;

    // 0x18116130f: mov r8, qword ptr [rbp - 0x68]
    r8 = v10049;

    // 0x181161317: add rdi, rax
    rdi = v10864;

    // 0x18116131a: sub rdx, rax
    rdx = v10880;

    // 0x181161321: add rdx, rdi
    rdx = v10894;

    // 0x181161339: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v6238;

    // 0x181161340: sub rcx, rdx
    rcx = t408;

    // 0x18116134d: add rax, rcx
    rax = t409;

    // 0x181161355: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9040;

    // 0x18116135c: sub rdi, rdx
    rdi = t410;

    // 0x181161369: imul rcx, rdx
    rcx = t411;

    // 0x18116136d: add rdx, rax
    rdx = v10942;

    // 0x181161370: sub rdi, rax
    rdi = v10968;

    // 0x181161377: add rax, rdi
    rax = v10998;

    // 0x18116137a: add rdi, rdx
    rdi = v10982;

    // 0x18116137d: sub rcx, rax
    rcx = v10978;

    // 0x181161385: add rax, rcx
    rax = v11026;

    // 0x181161388: add rdi, rcx
    rdi = v11010;

    // 0x181161393: add rdi, rax
    rdi = v11038;

    // 0x18116139e: mov r8, qword ptr [rbp - 0x28]
    r8 = v9101;

    // 0x1811613a5: mov r11, qword ptr [rbp - 0x108]
    r11 = v8902;

    // 0x1811613ba: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6362;

    // 0x1811613f2: mov rax, qword ptr [rbp - 0x30]
    rax = v6638;

    // 0x181161400: mov bl, byte ptr [rbp - 2]
    rbx = t412;

    // 0x181161405: mov rcx, rax
    rcx = v11169;

    // 0x181161410: mov r14, rcx
    r14 = v11204;

    // 0x181161424: mov rcx, r11
    rcx = v11081;

    // 0x18116142d: mov rdi, r8
    rdi = v11077;

    // 0x18116144d: mov r8, r14
    r8 = v11211;

    // 0x181161468: mov edi, dword ptr [rbp - 0xfc]
    rdi = t413;

    // 0x181161480: mov ebx, edi
    rbx = t413;

    // 0x181161482: and bl, cl
    rbx = t414;

    // 0x1811614c1: mov rax, qword ptr [rbp - 0x118]
    rax = v6030;

    // 0x1811614c8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5991;

    // 0x1811614cf: lea rsi, [rax + rcx]
    rsi = t415;

    // 0x1811614dd: add rdx, rsi
    rdx = t416;

    // 0x1811614e4: add rdx, qword ptr [rbp - 0xd8]
    rdx = t417;

    // 0x1811614eb: mov ecx, dword ptr [rbp - 0x80]
    rcx = t418;

    // 0x1811614ee: and ecx, dword ptr [rbp - 0x78]
    rcx = t419;

    // 0x1811614f1: mov r13d, dword ptr [rbp - 0x50]
    r13 = t420;

    // 0x1811614f5: mov eax, r13d
    rax = t420;

    // 0x1811614f8: mov r14, qword ptr [rbp - 0xf0]
    r14 = v6099;

    // 0x18116150e: lea r9, [r15 + rsi]
    r9 = t421;

    // 0x181161512: add r9, 0x47697
    r9 = t422;

    // 0x181161519: mov ecx, edx
    rcx = t423;

    // 0x18116151b: sub ecx, r9d
    rcx = t424;

    // 0x181161528: add eax, r9d
    rax = t425;

    // 0x18116152b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9101;

    // 0x18116152f: mov rsi, rbx
    rsi = v11617;

    // 0x181161536: sub esi, eax
    rsi = t426;

    // 0x18116153c: lea edi, [rax + rsi]
    rdi = t425;

    // 0x181161544: sub ecx, edi
    rcx = t427;

    // 0x18116154a: add edi, ecx
    rdi = t425;

    // 0x181161553: mov r8, rbx
    r8 = v11617;

    // 0x181161563: sub r10d, eax
    r10 = t428;

    // 0x18116156f: add r10d, eax
    r10 = t428;

    // 0x181161572: sub r10d, esi
    r10 = t428;

    // 0x181161575: sub r10d, ecx
    r10 = t428;

    // 0x18116157d: add r10d, edi
    r10 = t425;

    // 0x181161588: mov eax, dword ptr [rbp - 0x80]
    rax = t429;

    // 0x18116158b: and al, byte ptr [rbp - 0x78]
    rax = t430;

    // 0x18116158e: and r13b, al
    r13 = t431;

    // 0x181161595: mov rcx, r9
    rcx = v11577;

    // 0x181161598: shr rcx, 0x20
    rcx = t432;

    // 0x18116159c: mov rsi, rdx
    rsi = v11533;

    // 0x18116159f: shr rsi, 0x20
    rsi = t433;

    // 0x1811615a3: sub sil, cl
    rsi = t434;

    // 0x1811615b1: add sil, cl
    rsi = t435;

    // 0x1811615d2: sub cl, sil
    rcx = t436;

    // 0x1811615e9: add rcx, qword ptr [rbp - 0xf8]
    rcx = t437;

    // 0x1811615f0: mov eax, ecx
    rax = t438;

    // 0x1811615f2: sub al, sil
    rax = t439;

    // 0x1811615f5: sub al, dil
    rax = t439;

    // 0x1811615f8: mul byte ptr [rbp - 0x70]
    rax = t440;

    // 0x1811615fb: lea r11d, [rsi + rdi]
    r11 = t441;

    // 0x1811615ff: add r11b, al
    r11 = t442;

    // 0x181161602: mov r13, qword ptr [rbp - 0x28]
    r13 = v9101;

    // 0x181161615: sub r13b, sil
    r13 = t443;

    // 0x18116161b: add r13b, bl
    r13 = t443;

    // 0x18116161e: sub r13b, dil
    r13 = t443;

    // 0x181161621: sub r13b, al
    r13 = t443;

    // 0x181161624: mov eax, r13d
    rax = t444;

    // 0x18116162e: mul r13b
    rax = t445;

    // 0x181161631: add al, r11b
    rax = t446;

    // 0x181161634: movzx esi, byte ptr [rbp - 0x50]
    rsi = t447;

    // 0x18116163b: shr r9, 0x28
    r9 = t448;

    // 0x18116163f: shr rdx, 0x28
    rdx = t449;

    // 0x181161643: sub edx, r9d
    rdx = t450;

    // 0x181161649: add esi, r9d
    rsi = t451;

    // 0x181161652: sub edi, esi
    rdi = t452;

    // 0x181161662: mov r9, qword ptr [rbp - 0x38]
    r9 = v11510;

    // 0x181161666: add rdx, r9
    rdx = t453;

    // 0x181161669: add rdx, qword ptr [rbp - 0xe0]
    rdx = t454;

    // 0x181161670: mov ebx, ecx
    rbx = t455;

    // 0x181161672: shr ebx, 8
    rbx = t456;

    // 0x181161675: sub ebx, esi
    rbx = t457;

    // 0x181161677: mov r8d, edx
    r8 = t458;

    // 0x18116167a: sub r8d, esi
    r8 = t459;

    // 0x18116167d: add esi, edi
    rsi = t451;

    // 0x18116167f: sub ebx, edi
    rbx = t457;

    // 0x181161681: sub r8d, edi
    r8 = t459;

    // 0x181161684: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11211;

    // 0x18116168b: add esi, ebx
    rsi = t451;

    // 0x18116168d: sub r8d, ebx
    r8 = t459;

    // 0x181161697: add r8d, esi
    r8 = t451;

    // 0x1811616ab: shr r8d, 0x10
    r8 = t460;

    // 0x1811616bb: shr rcx, 0x20
    rcx = t461;

    // 0x1811616bf: sub ecx, r10d
    rcx = t462;

    // 0x1811616c8: mov rax, rdx
    rax = v12078;

    // 0x1811616cb: shr rax, 0x18
    rax = t463;

    // 0x1811616cf: sub eax, ecx
    rax = t464;

    // 0x1811616de: add r15, r9
    r15 = t465;

    // 0x1811616eb: add rsi, r9
    rsi = t466;

    // 0x1811616ee: add rsi, qword ptr [rbp - 0xe8]
    rsi = t467;

    // 0x1811616f5: mov ecx, esi
    rcx = t468;

    // 0x1811616f7: sub cl, r15b
    rcx = t469;

    // 0x181161701: shr rdx, 0x38
    rdx = t470;

    // 0x181161705: sub dl, r15b
    rdx = t471;

    // 0x181161708: sub dl, al
    rdx = t471;

    // 0x18116170a: mov eax, edx
    rax = t472;

    // 0x18116170c: mul r13b
    rax = t473;

    // 0x18116170f: add ecx, r15d
    rcx = t474;

    // 0x181161712: add al, cl
    rax = t475;

    // 0x18116171e: shr r15, 8
    r15 = t476;

    // 0x181161722: shr rsi, 8
    rsi = t477;

    // 0x181161726: sub rsi, r15
    rsi = t478;

    // 0x181161735: add rcx, r15
    rcx = v12372;

    // 0x181161738: mov rax, rcx
    rax = v12402;

    // 0x18116173b: shr rax, 0x30
    rax = t479;

    // 0x18116174f: shr rcx, 0x20
    rcx = t480;

    // 0x181161766: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9968;

    // 0x181161786: add rcx, rsi
    rcx = v12456;

    // 0x18116178e: sub rsi, rcx
    rsi = v12452;

    // 0x18116179b: add rdx, rsi
    rdx = v12478;

    // 0x1811617a3: sub rsi, rdx
    rsi = v12470;

    // 0x1811617a6: mov rdi, rsi
    rdi = v12492;

    // 0x1811617b3: add rsi, rdi
    rsi = v12502;

    // 0x1811617bb: add rax, qword ptr [rbp - 0x118]
    rax = v6030;

    // 0x1811617c2: add rax, rcx
    rax = v12516;

    // 0x1811617c5: add rax, rdx
    rax = v12524;

    // 0x1811617c8: add rax, rsi
    rax = v12532;

    // 0x1811617cb: add rax, qword ptr [r12]
    rax = t481;

    // 0x1811617d9: add rcx, rax
    rcx = t482;

    // 0x1811617e3: pop rbp
    rbp = v5964;

    // 0x180397738: mov rsp, r12
    rsp = v10527;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10540;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10489;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10265;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10456;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5668;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10619;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10710;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10745;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10780;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10815;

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
    rax = v10914;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11058;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v8971;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v12792;

    // 0x1801a2b05: imul rdx, rax
    rdx = t483;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v12806;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t484;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v12806;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t485;

    // 0x1801a2b17: shr rbp, cl
    rbp = t486;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t487;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t488;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t489;

    // 0x1801a2b34: imul r14, rbp
    r14 = t490;

    // 0x1801a2b3f: neg r14
    r14 = t491;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t492;

    // 0x1801a2b51: neg rbx
    rbx = t493;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t494;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t495;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t496;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t497;

    // 0x1801a2b89: neg rsi
    rsi = t498;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t499;

    // 0x1801a2ba0: sub rax, r10
    rax = t500;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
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
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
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
    *(uint8_t*)0x7fff001feebf = t522;
    *(uint8_t*)0x7fff001feebe = t523;
    *(uint8_t*)0x7fff001feebd = t524;
    *(uint8_t*)0x7fff001feebc = t525;
    *(uint8_t*)0x7fff001feebb = t526;
    *(uint8_t*)0x7fff001feeba = t527;
    *(uint8_t*)0x7fff001feeb9 = t528;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t529;
    *(uint8_t*)0x7fff001feec6 = t530;
    *(uint8_t*)0x7fff001feec5 = t531;
    *(uint8_t*)0x7fff001feec4 = t532;
    *(uint8_t*)0x7fff001feec3 = t533;
    *(uint8_t*)0x7fff001feec2 = t534;
    *(uint8_t*)0x7fff001feec1 = t535;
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
    *(uint8_t*)0x7fff001feee7 = t536;
    *(uint8_t*)0x7fff001feee6 = t537;
    *(uint8_t*)0x7fff001feee5 = t538;
    *(uint8_t*)0x7fff001feee4 = t539;
    *(uint8_t*)0x7fff001feee3 = t540;
    *(uint8_t*)0x7fff001feee2 = t541;
    *(uint8_t*)0x7fff001feee1 = t542;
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
    *(uint8_t*)0x7fff001feeff = t543;
    *(uint8_t*)0x7fff001feefe = t544;
    *(uint8_t*)0x7fff001feefd = t545;
    *(uint8_t*)0x7fff001feefc = t546;
    *(uint8_t*)0x7fff001feefb = t547;
    *(uint8_t*)0x7fff001feefa = t548;
    *(uint8_t*)0x7fff001feef9 = t549;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t550;
    *(uint8_t*)0x7fff001fef0e = t551;
    *(uint8_t*)0x7fff001fef0d = t552;
    *(uint8_t*)0x7fff001fef0c = t553;
    *(uint8_t*)0x7fff001fef0b = t554;
    *(uint8_t*)0x7fff001fef0a = t555;
    *(uint8_t*)0x7fff001fef09 = t556;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t557;
    *(uint8_t*)0x7fff001fef36 = t558;
    *(uint8_t*)0x7fff001fef35 = t559;
    *(uint8_t*)0x7fff001fef34 = t560;
    *(uint8_t*)0x7fff001fef33 = t561;
    *(uint8_t*)0x7fff001fef32 = t562;
    *(uint8_t*)0x7fff001fef31 = t563;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t564;
    *(uint8_t*)0x7fff001fef66 = t565;
    *(uint8_t*)0x7fff001fef65 = t566;
    *(uint8_t*)0x7fff001fef64 = t567;
    *(uint8_t*)0x7fff001fef63 = t568;
    *(uint8_t*)0x7fff001fef62 = t569;
    *(uint8_t*)0x7fff001fef61 = t570;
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
    *(uint8_t*)0x7fff001fef7f = t571;
    *(uint8_t*)0x7fff001fef7e = t572;
    *(uint8_t*)0x7fff001fef7d = t573;
    *(uint8_t*)0x7fff001fef7c = t574;
    *(uint8_t*)0x7fff001fef7b = t575;
    *(uint8_t*)0x7fff001fef7a = t576;
    *(uint8_t*)0x7fff001fef79 = t577;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t578;
    *(uint8_t*)0x7fff001fefbe = t579;
    *(uint8_t*)0x7fff001fefbd = t580;
    *(uint8_t*)0x7fff001fefbc = t581;
    *(uint8_t*)0x7fff001fefbb = t582;
    *(uint8_t*)0x7fff001fefba = t583;
    *(uint8_t*)0x7fff001fefb9 = t584;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a7b3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812af45c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812af46a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1812af47f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805999cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805999da: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1805999e2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2816;

    // 0x180599a14: cmp r15, rax
    *(bytes<0>*)<sym> = 0x740831b50a5c4306;

    // 0x180599a1d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2861;

    // 0x180599a2e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa672f2aa423cd4b6;

    // 0x180599a41: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa672f2aa423cd4b5;

    // 0x180599a4a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2912;

    // 0x180599a81: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x180599a90: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t585;
    *(uint8_t*)0x7fff001fedae = t586;
    *(uint8_t*)0x7fff001fedad = t587;
    *(uint8_t*)0x7fff001fedac = t588;
    *(uint8_t*)0x7fff001fedab = t589;
    *(uint8_t*)0x7fff001fedaa = t590;
    *(uint8_t*)0x7fff001feda9 = t591;
    *(uint64_t*)0x7fff001feda8 = v3001;

    // 0x180599a9c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3014;

    // 0x180599aa8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t592;
    *(uint8_t*)0x7fff001fee1e = t593;
    *(uint8_t*)0x7fff001fee1d = t594;
    *(uint8_t*)0x7fff001fee1c = t595;
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x180599ab4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v3040;

    // 0x180599ac3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t606;
    *(uint8_t*)0x7fff001fed7e = t607;
    *(uint8_t*)0x7fff001fed7d = t608;
    *(uint8_t*)0x7fff001fed7c = t609;
    *(uint8_t*)0x7fff001fed7b = t610;
    *(uint8_t*)0x7fff001fed7a = t611;
    *(uint8_t*)0x7fff001fed79 = t612;
    *(uint64_t*)0x7fff001fed78 = v3053;

    // 0x180599ad2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v3066;

    // 0x180599af1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t620;
    *(uint8_t*)0x7fff001fedb6 = t621;
    *(uint8_t*)0x7fff001fedb5 = t622;
    *(uint8_t*)0x7fff001fedb4 = t623;
    *(uint8_t*)0x7fff001fedb3 = t624;
    *(uint8_t*)0x7fff001fedb2 = t625;
    *(uint8_t*)0x7fff001fedb1 = t626;
    *(uint64_t*)0x7fff001fedb0 = v3083;

    // 0x180599afd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3096;

    // 0x180599b17: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3113;

    // 0x180599b58: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3188;

    // 0x180599b77: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t627;
    *(uint8_t*)0x7fff001fedd6 = t628;
    *(uint8_t*)0x7fff001fedd5 = t629;
    *(uint8_t*)0x7fff001fedd4 = t630;
    *(uint8_t*)0x7fff001fedd3 = t631;
    *(uint8_t*)0x7fff001fedd2 = t632;
    *(uint8_t*)0x7fff001fedd1 = t633;
    *(uint64_t*)0x7fff001fedd0 = v2829;

    // 0x180599b7f: and esi, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x180599b99: cmp r9, r10
    *(bytes<0>*)<sym> = t635;

    // 0x180599b9c: adc r8d, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x180599ba2: cmp r9, rdi
    *(bytes<0>*)<sym> = t637;

    // 0x180599ba5: sbb r8d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x180599baf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t639;
    *(uint8_t*)0x7fff001fed86 = t640;
    *(uint8_t*)0x7fff001fed85 = t641;
    *(uint8_t*)0x7fff001fed84 = t642;
    *(uint8_t*)0x7fff001fed83 = t643;
    *(uint8_t*)0x7fff001fed82 = t644;
    *(uint8_t*)0x7fff001fed81 = t645;
    *(uint64_t*)0x7fff001fed80 = v3337;

    // 0x180599bc0: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fed67 = t639;
    *(uint8_t*)0x7fff001fed66 = t640;
    *(uint8_t*)0x7fff001fed65 = t641;
    *(uint8_t*)0x7fff001fed64 = t642;
    *(uint8_t*)0x7fff001fed63 = t643;
    *(uint8_t*)0x7fff001fed62 = t644;
    *(uint8_t*)0x7fff001fed61 = t645;
    *(uint64_t*)0x7fff001fed60 = v3337;

    // 0x180599bd0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x19c24318fc5a77a2;

    // 0x180599bd7: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3385;

    // 0x180599c08: mov byte ptr [rdx + r13], cl
    *(uint8_t*)0x61 = 0x1;

    // 0x180599cbd: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3109;

    // 0x180599d31: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5f4a8bbe7ba9297b;

    // 0x180599dee: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4015;

    // 0x180599e47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbfdbb41e81f44c6f;

    // 0x180599e7d: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4184;

    // 0x180599f8f: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x180599fad: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4553;

    // 0x180599fbe: and r13d, esi
    *(bytes<0>*)<sym> = t646;

    // 0x180599ff0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v4645;

    // 0x18059a0f5: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t654;
    *(uint8_t*)0x7fff001fee2e = t655;
    *(uint8_t*)0x7fff001fee2d = t656;
    *(uint8_t*)0x7fff001fee2c = t657;
    *(uint8_t*)0x7fff001fee2b = t658;
    *(uint8_t*)0x7fff001fee2a = t659;
    *(uint8_t*)0x7fff001fee29 = t660;
    *(uint64_t*)0x7fff001fee28 = v4587;

    // 0x18059a11a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4998;

    // 0x18059a149: mov ecx, eax
    *(bytes<0>*)<sym> = t661;

    // 0x18059a14e: and ebx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x18059a1d7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t663;
    *(uint8_t*)0x7fff001fee46 = t664;
    *(uint8_t*)0x7fff001fee45 = t665;
    *(uint8_t*)0x7fff001fee44 = t666;
    *(uint8_t*)0x7fff001fee43 = t667;
    *(uint8_t*)0x7fff001fee42 = t668;
    *(uint8_t*)0x7fff001fee41 = t669;
    *(uint64_t*)0x7fff001fee40 = v5172;

    // 0x18059a1db: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t670;
    *(uint8_t*)0x7fff001fee7e = t671;
    *(uint8_t*)0x7fff001fee7d = t672;
    *(uint8_t*)0x7fff001fee7c = t673;
    *(uint8_t*)0x7fff001fee7b = t674;
    *(uint8_t*)0x7fff001fee7a = t675;
    *(uint8_t*)0x7fff001fee79 = t676;
    *(uint64_t*)0x7fff001fee78 = v5250;

    // 0x18059a204: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059a20a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059a22e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v5248;

    // 0x18059a239: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t684;
    *(uint8_t*)0x7fff001feebe = t685;
    *(uint8_t*)0x7fff001feebd = t686;
    *(uint8_t*)0x7fff001feebc = t687;
    *(uint8_t*)0x7fff001feebb = t688;
    *(uint8_t*)0x7fff001feeba = t689;
    *(uint8_t*)0x7fff001feeb9 = t690;
    *(uint64_t*)0x7fff001feeb8 = v5410;

    // 0x18059a28a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t691;
    *(uint8_t*)0x7fff001feec6 = t692;
    *(uint8_t*)0x7fff001feec5 = t693;
    *(uint8_t*)0x7fff001feec4 = t694;
    *(uint8_t*)0x7fff001feec3 = t695;
    *(uint8_t*)0x7fff001feec2 = t696;
    *(uint8_t*)0x7fff001feec1 = t697;
    *(uint64_t*)0x7fff001feec0 = v5494;

    // 0x18059a32f: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t698;
    *(uint8_t*)0x7fff001feee6 = t699;
    *(uint8_t*)0x7fff001feee5 = t700;
    *(uint8_t*)0x7fff001feee4 = t701;
    *(uint8_t*)0x7fff001feee3 = t702;
    *(uint8_t*)0x7fff001feee2 = t703;
    *(uint8_t*)0x7fff001feee1 = t704;
    *(uint64_t*)0x7fff001feee0 = v5668;

    // 0x18059a373: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t705;
    *(uint8_t*)0x7fff001fef0e = t706;
    *(uint8_t*)0x7fff001fef0d = t707;
    *(uint8_t*)0x7fff001fef0c = t708;
    *(uint8_t*)0x7fff001fef0b = t709;
    *(uint8_t*)0x7fff001fef0a = t710;
    *(uint8_t*)0x7fff001fef09 = t711;
    *(uint64_t*)0x7fff001fef08 = v5732;

    // 0x18059a390: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t712;
    *(uint8_t*)0x7fff001fefb6 = t713;
    *(uint8_t*)0x7fff001fefb5 = t714;
    *(uint8_t*)0x7fff001fefb4 = t715;
    *(uint8_t*)0x7fff001fefb3 = t716;
    *(uint8_t*)0x7fff001fefb2 = t717;
    *(uint8_t*)0x7fff001fefb1 = t718;
    *(uint64_t*)0x7fff001fefb0 = v5767;

    // 0x18059a3a8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5796;

    // 0x18059a3e1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t719;
    *(uint8_t*)0x7fff001fefe6 = t720;
    *(uint8_t*)0x7fff001fefe5 = t721;
    *(uint8_t*)0x7fff001fefe4 = t722;
    *(uint8_t*)0x7fff001fefe3 = t723;
    *(uint8_t*)0x7fff001fefe2 = t724;
    *(uint8_t*)0x7fff001fefe1 = t725;
    *(uint64_t*)0x7fff001fefe0 = v5851;

    // 0x181160391: push rbp
    *(uint8_t*)0x7fff001fee37 = t726;
    *(uint8_t*)0x7fff001fee36 = t727;
    *(uint8_t*)0x7fff001fee35 = t728;
    *(uint8_t*)0x7fff001fee34 = t729;
    *(uint8_t*)0x7fff001fee33 = t730;
    *(uint8_t*)0x7fff001fee32 = t731;
    *(uint8_t*)0x7fff001fee31 = t732;
    *(uint64_t*)0x7fff001fee30 = v5964;

    // 0x1811603a0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t733;
    *(uint8_t*)0x7fff001fed3e = t734;
    *(uint8_t*)0x7fff001fed3d = t735;
    *(uint8_t*)0x7fff001fed3c = t736;
    *(uint8_t*)0x7fff001fed3b = t737;
    *(uint8_t*)0x7fff001fed3a = t738;
    *(uint8_t*)0x7fff001fed39 = t739;
    *(uint64_t*)0x7fff001fed38 = v5991;

    // 0x1811603ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t740;
    *(uint8_t*)0x7fff001fee1e = t741;
    *(uint8_t*)0x7fff001fee1d = t742;
    *(uint8_t*)0x7fff001fee1c = t743;
    *(uint8_t*)0x7fff001fee1b = t744;
    *(uint8_t*)0x7fff001fee1a = t745;
    *(uint8_t*)0x7fff001fee19 = t746;
    *(uint64_t*)0x7fff001fee18 = v6004;

    // 0x1811603b5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t747;
    *(uint8_t*)0x7fff001fec9e = t748;
    *(uint8_t*)0x7fff001fec9d = t749;
    *(uint8_t*)0x7fff001fec9c = t750;
    *(uint8_t*)0x7fff001fec9b = t751;
    *(uint8_t*)0x7fff001fec9a = t752;
    *(uint8_t*)0x7fff001fec99 = t753;
    *(uint64_t*)0x7fff001fec98 = v6017;

    // 0x1811603c1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v6030;

    // 0x1811603cd: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t754;
    *(uint8_t*)0x7fff001fecbe = t755;
    *(uint8_t*)0x7fff001fecbd = t756;
    *(uint8_t*)0x7fff001fecbc = t757;
    *(uint8_t*)0x7fff001fecbb = t758;
    *(uint8_t*)0x7fff001fecba = t759;
    *(uint8_t*)0x7fff001fecb9 = t760;
    *(uint64_t*)0x7fff001fecb8 = v6043;

    // 0x1811603dc: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t761;
    *(uint8_t*)0x7fff001fee16 = t762;
    *(uint8_t*)0x7fff001fee15 = t763;
    *(uint8_t*)0x7fff001fee14 = t764;
    *(uint8_t*)0x7fff001fee13 = t765;
    *(uint8_t*)0x7fff001fee12 = t766;
    *(uint8_t*)0x7fff001fee11 = t767;
    *(uint64_t*)0x7fff001fee10 = v6056;

    // 0x181160401: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfaddce80c1cac5a2;

    // 0x181160432: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t768;
    *(uint8_t*)0x7fff001fecb6 = t769;
    *(uint8_t*)0x7fff001fecb5 = t770;
    *(uint8_t*)0x7fff001fecb4 = t771;
    *(uint8_t*)0x7fff001fecb3 = t772;
    *(uint8_t*)0x7fff001fecb2 = t773;
    *(uint8_t*)0x7fff001fecb1 = t774;
    *(uint64_t*)0x7fff001fecb0 = v6133;

    // 0x181160448: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t775;
    *(uint8_t*)0x7fff001fedc6 = t776;
    *(uint8_t*)0x7fff001fedc5 = t777;
    *(uint8_t*)0x7fff001fedc4 = t778;
    *(uint8_t*)0x7fff001fedc3 = t779;
    *(uint8_t*)0x7fff001fedc2 = t780;
    *(uint8_t*)0x7fff001fedc1 = t781;
    *(uint64_t*)0x7fff001fedc0 = v6158;

    // 0x18116045c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t782;
    *(uint8_t*)0x7fff001feca6 = t783;
    *(uint8_t*)0x7fff001feca5 = t784;
    *(uint8_t*)0x7fff001feca4 = t785;
    *(uint8_t*)0x7fff001feca3 = t786;
    *(uint8_t*)0x7fff001feca2 = t787;
    *(uint8_t*)0x7fff001feca1 = t788;
    *(uint64_t*)0x7fff001feca0 = v6173;

    // 0x18116046b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t789;
    *(uint8_t*)0x7fff001fec96 = t790;
    *(uint8_t*)0x7fff001fec95 = t791;
    *(uint8_t*)0x7fff001fec94 = t792;
    *(uint8_t*)0x7fff001fec93 = t793;
    *(uint8_t*)0x7fff001fec92 = t794;
    *(uint8_t*)0x7fff001fec91 = t795;
    *(uint64_t*)0x7fff001fec90 = v6186;

    // 0x18116047a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v6199;

    // 0x181160489: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t796;
    *(uint8_t*)0x7fff001fecae = t797;
    *(uint8_t*)0x7fff001fecad = t798;
    *(uint8_t*)0x7fff001fecac = t799;
    *(uint8_t*)0x7fff001fecab = t800;
    *(uint8_t*)0x7fff001fecaa = t801;
    *(uint8_t*)0x7fff001feca9 = t802;
    *(uint64_t*)0x7fff001feca8 = v6212;

    // 0x181160498: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t803;
    *(uint8_t*)0x7fff001fed26 = t804;
    *(uint8_t*)0x7fff001fed25 = t805;
    *(uint8_t*)0x7fff001fed24 = t806;
    *(uint8_t*)0x7fff001fed23 = t807;
    *(uint8_t*)0x7fff001fed22 = t808;
    *(uint8_t*)0x7fff001fed21 = t809;
    *(uint64_t*)0x7fff001fed20 = v6225;

    // 0x1811604a7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t810;
    *(uint8_t*)0x7fff001fec8e = t811;
    *(uint8_t*)0x7fff001fec8d = t812;
    *(uint8_t*)0x7fff001fec8c = t813;
    *(uint8_t*)0x7fff001fec8b = t814;
    *(uint8_t*)0x7fff001fec8a = t815;
    *(uint8_t*)0x7fff001fec89 = t816;
    *(uint64_t*)0x7fff001fec88 = v6238;

    // 0x1811604cf: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6253;

    // 0x1811604ea: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6301;

    // 0x1811604f1: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6099;

    // 0x181160502: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcfe04c0af826e069;

    // 0x181160515: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcfe04c0af826e06a;

    // 0x181160528: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6382;

    // 0x18116052f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6362;

    // 0x181160546: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0x80;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xe0;
    *(uint8_t*)0x7fff001fecc1 = 0x10;
    *(uint64_t*)0x7fff001fecc0 = v6421;

    // 0x181160576: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xf1;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0x9f;
    *(uint8_t*)0x7fff001fedac = 0xc6;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0xac;
    *(uint8_t*)0x7fff001feda9 = 0x70;
    *(uint64_t*)0x7fff001feda8 = v6468;

    // 0x181160580: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v6419;

    // 0x181160597: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6500;

    // 0x1811605a2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6520;

    // 0x1811605b3: cmp rax, r10
    *(bytes<0>*)<sym> = 0xa4ac7000;

    // 0x1811605de: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0x67;
    *(uint8_t*)0x7fff001feddc = 0xfc;
    *(uint8_t*)0x7fff001feddb = 0x86;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0x75;
    *(uint64_t*)0x7fff001fedd8 = v6069;

    // 0x1811605e2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa1a2f9ccd206438a;

    // 0x1811605e9: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6638;

    // 0x181160603: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6695;

    // 0x181160619: and ecx, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x18116061f: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0xd2;
    *(uint32_t*)0x7fff001fed30 = 0xd2;

    // 0x181160628: lea ecx, [rax + rcx*2]
    *(bytes<0>*)<sym> = t818;

    // 0x18116062b: lea esi, [rdx + r8]
    *(bytes<0>*)<sym> = t819;

    // 0x181160631: sub esi, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x181160641: and edi, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x181160648: mov ecx, r8d
    *(bytes<0>*)<sym> = t822;

    // 0x18116064b: and ecx, ebx
    *(bytes<0>*)<sym> = t823;

    // 0x18116064d: and eax, ebx
    *(bytes<0>*)<sym> = t824;

    // 0x18116064f: and esi, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x18116065f: lea r14d, [r10 + r13]
    *(bytes<0>*)<sym> = t826;

    // 0x181160663: and r13d, ebx
    *(bytes<0>*)<sym> = t827;

    // 0x181160669: cmp ecx, eax
    *(bytes<0>*)<sym> = t828;

    // 0x181160672: cmp esi, eax
    *(bytes<0>*)<sym> = t829;

    // 0x181160678: add r14d, r11d
    *(bytes<0>*)<sym> = t830;

    // 0x18116067e: and r15d, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x181160681: sub r14d, edi
    *(bytes<0>*)<sym> = t832;

    // 0x181160684: sub r14d, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x181160687: and ebx, r14d
    *(bytes<0>*)<sym> = t834;

    // 0x1811606a9: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v5258;

    // 0x1811606b3: cmp r13d, r15d
    *(bytes<0>*)<sym> = t835;

    // 0x1811606ba: add r10d, r11d
    *(bytes<0>*)<sym> = t836;

    // 0x1811606c0: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t837;

    // 0x1811606cb: and r13d, r11d
    *(bytes<0>*)<sym> = t838;

    // 0x1811606ce: or r13d, r12d
    *(bytes<0>*)<sym> = t839;

    // 0x1811606d4: cmp ebx, r15d
    *(bytes<0>*)<sym> = t840;

    // 0x1811606db: add edi, r9d
    *(bytes<0>*)<sym> = t841;

    // 0x1811606de: neg edi
    *(bytes<0>*)<sym> = t842;

    // 0x1811606e2: test edi, 0xffffff
    *(bytes<0>*)<sym> = t843;

    // 0x1811606eb: and ebx, r9d
    *(bytes<0>*)<sym> = t844;

    // 0x1811606ee: or ebx, r10d
    *(bytes<0>*)<sym> = t845;

    // 0x1811606f3: add r8d, edx
    *(bytes<0>*)<sym> = t846;

    // 0x1811606f6: add r8d, r13d
    *(bytes<0>*)<sym> = t847;

    // 0x1811606f9: sub r8d, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x181160710: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t849;
    *(uint8_t*)0x7fff001fedce = t850;
    *(uint8_t*)0x7fff001fedcd = t851;
    *(uint8_t*)0x7fff001fedcc = t852;
    *(uint8_t*)0x7fff001fedcb = t853;
    *(uint8_t*)0x7fff001fedca = t854;
    *(uint8_t*)0x7fff001fedc9 = t855;
    *(uint64_t*)0x7fff001fedc8 = v7173;

    // 0x181160740: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t856;
    *(uint8_t*)0x7fff001fedf6 = t857;
    *(uint8_t*)0x7fff001fedf5 = t858;
    *(uint8_t*)0x7fff001fedf4 = t859;
    *(uint8_t*)0x7fff001fedf3 = t860;
    *(uint8_t*)0x7fff001fedf2 = t861;
    *(uint8_t*)0x7fff001fedf1 = t862;
    *(uint64_t*)0x7fff001fedf0 = v7226;

    // 0x181160761: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa4ac7000;

    // 0x181160774: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xf1;
    *(uint8_t*)0x7fff001fedbe = 0xa2;
    *(uint8_t*)0x7fff001fedbd = 0x9f;
    *(uint8_t*)0x7fff001fedbc = 0xc6;
    *(uint64_t*)0x7fff001fedb8 = v7287;

    // 0x181160792: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0xe0;
    *(uint8_t*)0x7fff001fedd4 = 0x38;
    *(uint64_t*)0x7fff001fedd0 = v7328;

    // 0x1811607a4: cmp rax, r11
    *(bytes<0>*)<sym> = 0x298;

    // 0x1811607b3: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v7379;

    // 0x1811607c4: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7407;

    // 0x1811607d7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa4ac7000;

    // 0x1811607e6: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7458;

    // 0x1811607f7: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v7486;

    // 0x181160808: cmp rax, r11
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x181160817: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0xa2;
    *(uint8_t*)0x7fff001fed75 = 0x9f;
    *(uint8_t*)0x7fff001fed74 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v7535;

    // 0x181160828: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7563;

    // 0x181160839: cmp rax, r11
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x181160848: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v7612;

    // 0x181160859: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7640;

    // 0x18116086a: cmp rax, r11
    *(bytes<0>*)<sym> = 0x2b8;

    // 0x18116087b: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v7689;

    // 0x181160893: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xe;
    *(uint8_t*)0x7fff001fecee = 0x5d;
    *(uint8_t*)0x7fff001feced = 0xe0;
    *(uint8_t*)0x7fff001fecec = 0x38;
    *(uint8_t*)0x7fff001feceb = 0x5b;
    *(uint8_t*)0x7fff001fecea = 0x73;
    *(uint8_t*)0x7fff001fece9 = 0x7a;
    *(uint64_t*)0x7fff001fece8 = v7727;

    // 0x1811608c9: cmp r9, r11
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x18116091b: mov ecx, r8d
    *(bytes<0>*)<sym> = t863;

    // 0x18116098d: cmp r12, rcx
    *(bytes<0>*)<sym> = t864;

    // 0x181160994: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t865;
    *(uint8_t*)0x7fff001fee2e = t865;

    // 0x1811609a2: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t866;
    *(uint8_t*)0x7fff001fee26 = t867;
    *(uint8_t*)0x7fff001fee25 = t868;
    *(uint8_t*)0x7fff001fee24 = t869;
    *(uint8_t*)0x7fff001fee23 = t870;
    *(uint8_t*)0x7fff001fee22 = t871;
    *(uint8_t*)0x7fff001fee21 = t872;
    *(uint64_t*)0x7fff001fee20 = v7877;

    // 0x1811609cb: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t873;
    *(uint8_t*)0x7fff001fed56 = t874;
    *(uint8_t*)0x7fff001fed55 = t875;
    *(uint8_t*)0x7fff001fed54 = t876;
    *(uint8_t*)0x7fff001fed53 = t877;
    *(uint8_t*)0x7fff001fed52 = t878;
    *(uint8_t*)0x7fff001fed51 = t879;
    *(uint64_t*)0x7fff001fed50 = v7988;

    // 0x1811609df: cmp r14, rcx
    *(bytes<0>*)<sym> = t880;

    // 0x1811609e6: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t881;
    *(uint8_t*)0x7fff001fee2d = t881;

    // 0x181160a16: mov ecx, r10d
    *(bytes<0>*)<sym> = t882;

    // 0x181160a29: cmp r14, rdi
    *(bytes<0>*)<sym> = t883;

    // 0x181160a35: mov dword ptr [rbp - 0xfc], esi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t884;
    *(uint32_t*)0x7fff001fed34 = t885;

    // 0x181160a3b: movzx ecx, cl
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x181160a3e: and ecx, esi
    *(bytes<0>*)<sym> = t888;

    // 0x181160a40: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t889;
    *(uint8_t*)0x7fff001fee16 = t890;
    *(uint8_t*)0x7fff001fee15 = t891;
    *(uint8_t*)0x7fff001fee14 = t892;
    *(uint8_t*)0x7fff001fee13 = t893;
    *(uint8_t*)0x7fff001fee12 = t894;
    *(uint8_t*)0x7fff001fee11 = t895;
    *(uint64_t*)0x7fff001fee10 = v8198;

    // 0x181160b3c: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8507;

    // 0x181160b84: cmp r12, rax
    *(bytes<0>*)<sym> = t896;

    // 0x181160bb6: and eax, esi
    *(bytes<0>*)<sym> = t897;

    // 0x181160bbb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t898;
    *(uint8_t*)0x7fff001fecf6 = t899;
    *(uint8_t*)0x7fff001fecf5 = t900;
    *(uint8_t*)0x7fff001fecf4 = t901;
    *(uint8_t*)0x7fff001fecf3 = t902;
    *(uint8_t*)0x7fff001fecf2 = t903;
    *(uint8_t*)0x7fff001fecf1 = t904;
    *(uint64_t*)0x7fff001fecf0 = v8658;

    // 0x181160c03: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8746;

    // 0x181160c31: cmp r12, rcx
    *(bytes<0>*)<sym> = t905;

    // 0x181160c37: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t906;

    // 0x181160c75: cmp r12, rax
    *(bytes<0>*)<sym> = t907;

    // 0x181160c8e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8902;

    // 0x181160c98: mov edi, ecx
    *(bytes<0>*)<sym> = t908;

    // 0x181160c9a: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = t908;

    // 0x181160cd4: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff027 = t909;
    *(uint8_t*)0x7fff001ff026 = t910;
    *(uint8_t*)0x7fff001ff025 = t911;
    *(uint8_t*)0x7fff001ff024 = t912;
    *(uint8_t*)0x7fff001ff023 = t913;
    *(uint8_t*)0x7fff001ff022 = t914;
    *(uint8_t*)0x7fff001ff021 = t915;
    *(uint64_t*)0x7fff001ff020 = v8971;

    // 0x181160cee: cmp r12, rax
    *(bytes<0>*)<sym> = t916;

    // 0x181160cfd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9023;

    // 0x181160d16: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9040;

    // 0x181160d53: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9069;

    // 0x181160d6c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9086;

    // 0x181160d7e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9101;

    // 0x181160d85: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t917;

    // 0x181160d8c: mov r11d, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x181160db4: movzx eax, al
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x181160dc4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t920;
    *(uint8_t*)0x7fff001fed5e = t921;
    *(uint8_t*)0x7fff001fed5d = t922;
    *(uint8_t*)0x7fff001fed5c = t923;
    *(uint8_t*)0x7fff001fed5b = t924;
    *(uint8_t*)0x7fff001fed5a = t925;
    *(uint8_t*)0x7fff001fed59 = t926;
    *(uint64_t*)0x7fff001fed58 = v9202;

    // 0x181160e76: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x15;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0x6e;
    *(uint8_t*)0x7fff001fed7c = 0xe0;
    *(uint8_t*)0x7fff001fed7b = 0xe2;
    *(uint8_t*)0x7fff001fed7a = 0x8c;
    *(uint8_t*)0x7fff001fed79 = 0x13;
    *(uint64_t*)0x7fff001fed78 = v9409;

    // 0x181160eca: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xbc;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0xc6;
    *(uint8_t*)0x7fff001fed84 = 0x71;
    *(uint8_t*)0x7fff001fed83 = 0x5b;
    *(uint8_t*)0x7fff001fed82 = 0x79;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v9514;

    // 0x181160ed7: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181160eea: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9440;

    // 0x181160f22: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x62;
    *(uint8_t*)0x7fff001fed8e = 0x5b;
    *(uint8_t*)0x7fff001fed8d = 0xcd;
    *(uint8_t*)0x7fff001fed8c = 0xef;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0x2c;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v9623;

    // 0x181160f2f: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181160f6d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x4c;
    *(uint8_t*)0x7fff001fed4e = 0x34;
    *(uint8_t*)0x7fff001fed4d = 0x4a;
    *(uint8_t*)0x7fff001fed4c = 0xa2;
    *(uint8_t*)0x7fff001fed4b = 0x30;
    *(uint8_t*)0x7fff001fed4a = 0x3c;
    *(uint8_t*)0x7fff001fed49 = 0xea;
    *(uint64_t*)0x7fff001fed48 = v9719;

    // 0x181160fbe: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t927;
    *(uint8_t*)0x7fff001fed56 = t928;
    *(uint8_t*)0x7fff001fed55 = t929;
    *(uint8_t*)0x7fff001fed54 = t930;
    *(uint8_t*)0x7fff001fed53 = t931;
    *(uint8_t*)0x7fff001fed52 = t932;
    *(uint8_t*)0x7fff001fed51 = t933;
    *(uint64_t*)0x7fff001fed50 = v9816;

    // 0x18116103b: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9968;

    // 0x181161074: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10049;

    // 0x181161087: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9895;

    // 0x181161092: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10104;

    // 0x18116109c: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t934;
    *(uint8_t*)0x7fff001fee1e = t935;
    *(uint8_t*)0x7fff001fee1d = t936;
    *(uint8_t*)0x7fff001fee1c = t937;
    *(uint8_t*)0x7fff001fee1b = t938;
    *(uint8_t*)0x7fff001fee1a = t939;
    *(uint8_t*)0x7fff001fee19 = t940;
    *(uint64_t*)0x7fff001fee18 = v10126;

    // 0x181161105: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10091;

    // 0x1811611de: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t941;
    *(uint8_t*)0x7fff001fee46 = t942;
    *(uint8_t*)0x7fff001fee45 = t943;
    *(uint8_t*)0x7fff001fee44 = t944;
    *(uint8_t*)0x7fff001fee43 = t945;
    *(uint8_t*)0x7fff001fee42 = t946;
    *(uint8_t*)0x7fff001fee41 = t947;
    *(uint64_t*)0x7fff001fee40 = v9958;

    // 0x1811611e6: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t948;
    *(uint8_t*)0x7fff001fee4e = t949;
    *(uint8_t*)0x7fff001fee4d = t950;
    *(uint8_t*)0x7fff001fee4c = t951;
    *(uint8_t*)0x7fff001fee4b = t952;
    *(uint8_t*)0x7fff001fee4a = t953;
    *(uint8_t*)0x7fff001fee49 = t954;
    *(uint64_t*)0x7fff001fee48 = v10540;

    // 0x1811611eb: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t955;
    *(uint8_t*)0x7fff001fee7e = t956;
    *(uint8_t*)0x7fff001fee7d = t957;
    *(uint8_t*)0x7fff001fee7c = t958;
    *(uint8_t*)0x7fff001fee7b = t959;
    *(uint8_t*)0x7fff001fee7a = t960;
    *(uint8_t*)0x7fff001fee79 = t961;
    *(uint64_t*)0x7fff001fee78 = v10489;

    // 0x1811611f0: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t962;
    *(uint8_t*)0x7fff001feebe = t963;
    *(uint8_t*)0x7fff001feebd = t964;
    *(uint8_t*)0x7fff001feebc = t965;
    *(uint8_t*)0x7fff001feebb = t966;
    *(uint8_t*)0x7fff001feeba = t967;
    *(uint8_t*)0x7fff001feeb9 = t968;
    *(uint64_t*)0x7fff001feeb8 = v10265;

    // 0x1811611f5: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t969;
    *(uint8_t*)0x7fff001feec6 = t970;
    *(uint8_t*)0x7fff001feec5 = t971;
    *(uint8_t*)0x7fff001feec4 = t972;
    *(uint8_t*)0x7fff001feec3 = t973;
    *(uint8_t*)0x7fff001feec2 = t974;
    *(uint8_t*)0x7fff001feec1 = t975;
    *(uint64_t*)0x7fff001feec0 = v10456;

    // 0x18116121b: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t976;
    *(uint8_t*)0x7fff001feefe = t977;
    *(uint8_t*)0x7fff001feefd = t978;
    *(uint8_t*)0x7fff001feefc = t979;
    *(uint8_t*)0x7fff001feefb = t980;
    *(uint8_t*)0x7fff001feefa = t981;
    *(uint8_t*)0x7fff001feef9 = t982;
    *(uint64_t*)0x7fff001feef8 = v10619;

    // 0x18116123c: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10648;

    // 0x18116127c: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t983;
    *(uint8_t*)0x7fff001fef0e = t984;
    *(uint8_t*)0x7fff001fef0d = t985;
    *(uint8_t*)0x7fff001fef0c = t986;
    *(uint8_t*)0x7fff001fef0b = t987;
    *(uint8_t*)0x7fff001fef0a = t988;
    *(uint8_t*)0x7fff001fef09 = t989;
    *(uint64_t*)0x7fff001fef08 = v10710;

    // 0x18116129c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t990;
    *(uint8_t*)0x7fff001fef36 = t991;
    *(uint8_t*)0x7fff001fef35 = t992;
    *(uint8_t*)0x7fff001fef34 = t993;
    *(uint8_t*)0x7fff001fef33 = t994;
    *(uint8_t*)0x7fff001fef32 = t995;
    *(uint8_t*)0x7fff001fef31 = t996;
    *(uint64_t*)0x7fff001fef30 = v10745;

    // 0x1811612bc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10780;

    // 0x1811612d8: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t997;
    *(uint8_t*)0x7fff001fef66 = t998;
    *(uint8_t*)0x7fff001fef65 = t999;
    *(uint8_t*)0x7fff001fef64 = t1000;
    *(uint8_t*)0x7fff001fef63 = t1001;
    *(uint8_t*)0x7fff001fef62 = t1002;
    *(uint8_t*)0x7fff001fef61 = t1003;
    *(uint64_t*)0x7fff001fef60 = v10815;

    // 0x181161324: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1004;
    *(uint8_t*)0x7fff001fefb6 = t1005;
    *(uint8_t*)0x7fff001fefb5 = t1006;
    *(uint8_t*)0x7fff001fefb4 = t1007;
    *(uint8_t*)0x7fff001fefb3 = t1008;
    *(uint8_t*)0x7fff001fefb2 = t1009;
    *(uint8_t*)0x7fff001fefb1 = t1010;
    *(uint64_t*)0x7fff001fefb0 = v10914;

    // 0x181161396: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t1011;
    *(uint8_t*)0x7fff001fefbe = t1012;
    *(uint8_t*)0x7fff001fefbd = t1013;
    *(uint8_t*)0x7fff001fefbc = t1014;
    *(uint8_t*)0x7fff001fefbb = t1015;
    *(uint8_t*)0x7fff001fefba = t1016;
    *(uint8_t*)0x7fff001fefb9 = t1017;
    *(uint64_t*)0x7fff001fefb8 = v11058;

    // 0x1811613e3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18116143d: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181161450: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11211;

    // 0x181161468: mov edi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t885;

    // 0x181161470: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1811614ad: mov word ptr [r12 + 0x199], dx
    *(uint16_t*)0x7fff001fefd9 = 0x0;

    // 0x1811614e0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t1018;
    *(uint8_t*)0x7fff001fedfe = t1019;
    *(uint8_t*)0x7fff001fedfd = t1020;
    *(uint8_t*)0x7fff001fedfc = t1021;
    *(uint8_t*)0x7fff001fedfb = t1022;
    *(uint8_t*)0x7fff001fedfa = t1023;
    *(uint8_t*)0x7fff001fedf9 = t1024;
    *(uint64_t*)0x7fff001fedf8 = v11510;

    // 0x1811614eb: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t906;

    // 0x1811614ee: and ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t1025;

    // 0x1811614f1: mov r13d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t908;

    // 0x181161519: mov ecx, edx
    *(bytes<0>*)<sym> = t1026;

    // 0x18116151b: sub ecx, r9d
    *(bytes<0>*)<sym> = t1027;

    // 0x181161528: add eax, r9d
    *(bytes<0>*)<sym> = t1028;

    // 0x181161536: sub esi, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x181161544: sub ecx, edi
    *(bytes<0>*)<sym> = t1030;

    // 0x18116155c: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181161563: sub r10d, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x181161580: mov dword ptr [r12 + 0x19c], r10d
    *(uint8_t*)0x7fff001fefdf = t1031;
    *(uint8_t*)0x7fff001fefde = t1032;
    *(uint8_t*)0x7fff001fefdd = t1033;
    *(uint8_t*)0x7fff001fefdc = t1034;
    *(uint32_t*)0x7fff001fefdc = v11608;

    // 0x181161588: mov eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t906;

    // 0x181161591: mov dword ptr [rbp - 0x50], r13d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t1035;

    // 0x1811615f0: mov eax, ecx
    *(bytes<0>*)<sym> = t1036;

    // 0x1811615fb: lea r11d, [rsi + rdi]
    *(bytes<0>*)<sym> = t1037;

    // 0x18116160a: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181161624: mov eax, r13d
    *(bytes<0>*)<sym> = t1038;

    // 0x181161634: movzx esi, byte ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1039;

    // 0x181161643: sub edx, r9d
    *(bytes<0>*)<sym> = t1040;

    // 0x181161649: add esi, r9d
    *(bytes<0>*)<sym> = t1041;

    // 0x181161652: sub edi, esi
    *(bytes<0>*)<sym> = t1042;

    // 0x181161670: mov ebx, ecx
    *(bytes<0>*)<sym> = t1036;

    // 0x181161672: shr ebx, 8
    *(bytes<0>*)<sym> = t1043;

    // 0x181161675: sub ebx, esi
    *(bytes<0>*)<sym> = t1044;

    // 0x181161677: mov r8d, edx
    *(bytes<0>*)<sym> = t1045;

    // 0x18116167a: sub r8d, esi
    *(bytes<0>*)<sym> = t1046;

    // 0x1811616a2: mov word ptr [r12 + 0x1a1], r8w
    *(uint8_t*)0x7fff001fefe2 = t1047;
    *(uint8_t*)0x7fff001fefe1 = t1048;
    *(uint16_t*)0x7fff001fefe1 = t1049;

    // 0x1811616ab: shr r8d, 0x10
    *(bytes<0>*)<sym> = t1050;

    // 0x1811616af: mov byte ptr [r12 + 0x1a3], r8b
    *(uint8_t*)0x7fff001fefe3 = t1051;
    *(uint8_t*)0x7fff001fefe3 = t1051;

    // 0x1811616bf: sub ecx, r10d
    *(bytes<0>*)<sym> = t1052;

    // 0x1811616cf: sub eax, ecx
    *(bytes<0>*)<sym> = t1053;

    // 0x1811616d6: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x9adb746b;

    // 0x1811616f5: mov ecx, esi
    *(bytes<0>*)<sym> = t1054;

    // 0x18116170a: mov eax, edx
    *(bytes<0>*)<sym> = t1055;

    // 0x18116170f: add ecx, r15d
    *(bytes<0>*)<sym> = t1056;

    // 0x18116173f: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = t1057;
    *(uint8_t*)0x7fff001fefef = t1057;

    // 0x181161747: mov dword ptr [r12 + 0x1a9], ecx
    *(uint8_t*)0x7fff001fefec = t1058;
    *(uint8_t*)0x7fff001fefeb = t1059;
    *(uint8_t*)0x7fff001fefea = t1060;
    *(uint8_t*)0x7fff001fefe9 = t1061;
    *(uint32_t*)0x7fff001fefe9 = t1062;

    // 0x181161753: mov word ptr [r12 + 0x1ad], cx
    *(uint8_t*)0x7fff001fefee = t1063;
    *(uint8_t*)0x7fff001fefed = t1064;
    *(uint16_t*)0x7fff001fefed = t1065;

    // 0x18039773b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x180397740;

    // 0x180397748: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x18039774d;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t1066;
    *(uint8_t*)0x7fff001feff6 = t1067;
    *(uint8_t*)0x7fff001feff5 = t1068;
    *(uint8_t*)0x7fff001feff4 = t1069;
    *(uint8_t*)0x7fff001feff3 = t1070;
    *(uint8_t*)0x7fff001feff2 = t1071;
    *(uint8_t*)0x7fff001feff1 = t1072;
    *(uint64_t*)0x7fff001feff0 = v12614;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t1073;
    *(uint8_t*)0x7fff001fefee = t1074;
    *(uint8_t*)0x7fff001fefed = t1075;
    *(uint8_t*)0x7fff001fefec = t1076;
    *(uint8_t*)0x7fff001fefeb = t1077;
    *(uint8_t*)0x7fff001fefea = t1078;
    *(uint8_t*)0x7fff001fefe9 = t1079;
    *(uint64_t*)0x7fff001fefe8 = v12618;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1080;
    *(uint8_t*)0x7fff001fefe6 = t1081;
    *(uint8_t*)0x7fff001fefe5 = t1082;
    *(uint8_t*)0x7fff001fefe4 = t1083;
    *(uint8_t*)0x7fff001fefe3 = t1084;
    *(uint8_t*)0x7fff001fefe2 = t1085;
    *(uint8_t*)0x7fff001fefe1 = t1086;
    *(uint64_t*)0x7fff001fefe0 = v12638;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12628;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1087;
    *(uint8_t*)0x7fff001fefd6 = t1088;
    *(uint8_t*)0x7fff001fefd5 = t1089;
    *(uint8_t*)0x7fff001fefd4 = t1090;
    *(uint8_t*)0x7fff001fefd3 = t1091;
    *(uint8_t*)0x7fff001fefd2 = t1092;
    *(uint8_t*)0x7fff001fefd1 = t1093;
    *(uint64_t*)0x7fff001fefd0 = v12634;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1094;
    *(uint8_t*)0x7fff001fefce = t1095;
    *(uint8_t*)0x7fff001fefcd = t1096;
    *(uint8_t*)0x7fff001fefcc = t1097;
    *(uint8_t*)0x7fff001fefcb = t1098;
    *(uint8_t*)0x7fff001fefca = t1099;
    *(uint8_t*)0x7fff001fefc9 = t1100;
    *(uint64_t*)0x7fff001fefc8 = v12592;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1101;
    *(uint8_t*)0x7fff001fefc6 = t1102;
    *(uint8_t*)0x7fff001fefc5 = t1103;
    *(uint8_t*)0x7fff001fefc4 = t1104;
    *(uint8_t*)0x7fff001fefc3 = t1105;
    *(uint8_t*)0x7fff001fefc2 = t1106;
    *(uint8_t*)0x7fff001fefc1 = t1107;
    *(uint64_t*)0x7fff001fefc0 = v12648;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1108;
    *(uint8_t*)0x7fff001fefbe = t1109;
    *(uint8_t*)0x7fff001fefbd = t1110;
    *(uint8_t*)0x7fff001fefbc = t1111;
    *(uint8_t*)0x7fff001fefbb = t1112;
    *(uint8_t*)0x7fff001fefba = t1113;
    *(uint8_t*)0x7fff001fefb9 = t1114;
    *(uint64_t*)0x7fff001fefb8 = v12626;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = t1115;
    *(uint8_t*)0x7fff001fef9e = t1116;
    *(uint8_t*)0x7fff001fef9d = t1117;
    *(uint8_t*)0x7fff001fef9c = t1118;
    *(uint8_t*)0x7fff001fef9b = t1119;
    *(uint8_t*)0x7fff001fef9a = t1120;
    *(uint8_t*)0x7fff001fef99 = t1121;
    *(uint64_t*)0x7fff001fef98 = v12608;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = t1122;
    *(uint8_t*)0x7fff001fef5e = t1123;
    *(uint8_t*)0x7fff001fef5d = t1124;
    *(uint8_t*)0x7fff001fef5c = t1125;
    *(uint32_t*)0x7fff001fef5c = t1126;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = t1127;
    *(uint8_t*)0x7fff001fef8e = t1128;
    *(uint8_t*)0x7fff001fef8d = t1129;
    *(uint8_t*)0x7fff001fef8c = t1130;
    *(uint8_t*)0x7fff001fef8b = t1131;
    *(uint8_t*)0x7fff001fef8a = t1132;
    *(uint8_t*)0x7fff001fef89 = t1133;
    *(uint64_t*)0x7fff001fef88 = v12620;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t1134;
    *(uint8_t*)0x7fff001fef86 = t1135;
    *(uint8_t*)0x7fff001fef85 = t1136;
    *(uint8_t*)0x7fff001fef84 = t1137;
    *(uint8_t*)0x7fff001fef83 = t1138;
    *(uint8_t*)0x7fff001fef82 = t1139;
    *(uint8_t*)0x7fff001fef81 = t1140;
    *(uint64_t*)0x7fff001fef80 = v12598;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t1141;
    *(uint8_t*)0x7fff001fefb6 = t1142;
    *(uint8_t*)0x7fff001fefb5 = t1143;
    *(uint8_t*)0x7fff001fefb4 = t1144;
    *(uint8_t*)0x7fff001fefb3 = t1145;
    *(uint8_t*)0x7fff001fefb2 = t1146;
    *(uint8_t*)0x7fff001fefb1 = t1147;
    *(uint64_t*)0x7fff001fefb0 = v12911;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t1148;
    *(uint8_t*)0x7fff001fef56 = t1149;
    *(uint8_t*)0x7fff001fef55 = t1150;
    *(uint8_t*)0x7fff001fef54 = t1151;
    *(uint8_t*)0x7fff001fef53 = t1152;
    *(uint8_t*)0x7fff001fef52 = t1153;
    *(uint8_t*)0x7fff001fef51 = t1154;
    *(uint64_t*)0x7fff001fef50 = v12960;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t1155;
    *(uint8_t*)0x7fff001fef4e = t1156;
    *(uint8_t*)0x7fff001fef4d = t1157;
    *(uint8_t*)0x7fff001fef4c = t1158;
    *(uint8_t*)0x7fff001fef4b = t1159;
    *(uint8_t*)0x7fff001fef4a = t1160;
    *(uint8_t*)0x7fff001fef49 = t1161;
    *(uint64_t*)0x7fff001fef48 = v12932;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0x7b0e0c1664b7c6cf: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1162;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1162;

    // 0x7b0e0c1664b7c6d1: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1163;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1163;

    // 0x7b0e0c1664b7c6d3: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1164;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1164;

    // 0x7b0e0c1664b7c6d5: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1165;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1165;

    // 0x7b0e0c1664b7c6d7: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1166;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1166;

    // 0x7b0e0c1664b7c6d9: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1167;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1167;

    // 0x7b0e0c1664b7c6db: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1168;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1168;

    // 0x7b0e0c1664b7c6dd: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1169;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1169;

    // 0x7b0e0c1664b7c6df: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1170;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1170;

    // 0x7b0e0c1664b7c6e1: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1171;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1171;

    // 0x7b0e0c1664b7c6e3: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1172;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1172;

    // 0x7b0e0c1664b7c6e5: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1173;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1173;

    // 0x7b0e0c1664b7c6e7: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1174;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1174;

    // 0x7b0e0c1664b7c6e9: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1175;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1175;

    // 0x7b0e0c1664b7c6eb: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1176;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1176;

    // 0x7b0e0c1664b7c6ed: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1177;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1177;

    // 0x7b0e0c1664b7c6ef: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1178;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1178;

    // 0x7b0e0c1664b7c6f1: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1179;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1179;

    // 0x7b0e0c1664b7c6f3: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1180;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1180;

    // 0x7b0e0c1664b7c6f5: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1181;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1181;

    // 0x7b0e0c1664b7c6f7: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1182;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1182;

    // 0x7b0e0c1664b7c6f9: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1183;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1183;

    // 0x7b0e0c1664b7c6fb: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1184;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1184;

    // 0x7b0e0c1664b7c6fd: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1185;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1185;

    // 0x7b0e0c1664b7c6ff: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1186;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1186;

    // 0x7b0e0c1664b7c701: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1187;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1187;

    // 0x7b0e0c1664b7c703: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1188;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1188;

    // 0x7b0e0c1664b7c705: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1189;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1189;

    // 0x7b0e0c1664b7c707: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1190;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1190;

    // 0x7b0e0c1664b7c709: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1191;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1191;

    // 0x7b0e0c1664b7c70b: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1192;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1192;

    // 0x7b0e0c1664b7c70d: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1193;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1193;

    // 0x7b0e0c1664b7c70f: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1194;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1194;

    // 0x7b0e0c1664b7c711: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1195;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1195;

    // 0x7b0e0c1664b7c713: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1196;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1196;

    // 0x7b0e0c1664b7c715: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1197;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1197;

    // 0x7b0e0c1664b7c717: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1198;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1198;

    // 0x7b0e0c1664b7c719: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1199;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1199;

    // 0x7b0e0c1664b7c71b: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1200;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1200;

    // 0x7b0e0c1664b7c71d: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1201;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1201;

    // 0x7b0e0c1664b7c71f: add byte ptr [rax], al
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1202;
    *(uint8_t*)0x7b0e0c1664b7c6cf = t1202;
```
