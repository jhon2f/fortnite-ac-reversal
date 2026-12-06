# Devirtualized pseudocode — chain bdll_1803e6887

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6887` |
| seed | `0x899464353d37bc13` |
| insns_emulated | `4000` |
| expected_insns | `2219` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234277ce9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2082 |
| raw mem_writes | 5531 |
| stmts after lifting | 7613 |
| constant-only writes before fold | 5463 |
| constant-only writes after fold  | 5463 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 4786 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234277ceb
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3121)
    t2 = zext<?>(v3256)
    t3 = (v3261 + v3106)
    t4 = (v3276 - v3268)
    t5 = (v3286 + v3278)
    t6 = (v3307 + v3268)
    t7 = concat(v3330, v3331, v3332, v3333, v3334, v3335, v3336, v3337)
    t8 = (v3464 * v3093)
    t9 = (v3472 & v3470)
   t10 = -(v3492)
   t11 = (v3494 & v3470)
   t12 = (v3509 - v3421)
   t13 = (v3519 >> 0x23)
   t14 = (v3421 >> 0x23)
   t15 = (v3511 & v3470)
   t16 = zext<?>(v3550)
   t17 = zext<?>(v3553)
   t18 = zext<?>(v3570)
   t19 = zext<?>(v3579)
   t20 = (v3580 << 0x23)
   t21 = (v3588 | v3535)
   t22 = (v3604 ^ v3602)
   t23 = (v3606 * v3602)
   t24 = (v3617 >> 0x3c)
   t25 = (v3626 >> 0x20)
   t26 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t27 = (v3635 ^ v3613)
   t28 = (v3651 ^ v3649)
   t29 = (v3653 * v3649)
   t30 = (v3664 >> 0x3c)
   t31 = (v3673 >> 0x20)
   t32 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
   t33 = (v3642 * v3602)
   t34 = (v3682 ^ v3660)
   t35 = (v3693 * v3649)
   t36 = (v3689 ^ v3700)
   t37 = (v3711 ^ v3704)
   t38 = concat(0x0, ((v3725 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3740)
   t40 = (v3752 ^ v3750)
   t41 = (v3754 * v3750)
   t42 = (v3765 >> 0x3c)
   t43 = (v3774 >> 0x20)
   t44 = (v3776 >> (zext<64>(extract<7:0>(v3767)) & 0x3f))
   t45 = (v3783 ^ v3761)
   t46 = (v3790 * v3750)
   t47 = (v3797 ^ v3700)
   t48 = (v3819 ^ v3801)
   t49 = concat(0x0, ((v3833 == 1) ? 0x1 : 0x0))
   t50 = (v3861 ^ v3859)
   t51 = (v3863 * v3859)
   t52 = (v3874 >> 0x3c)
   t53 = (v3883 >> 0x20)
   t54 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t55 = (v3892 ^ v3870)
   t56 = (v3899 * v3859)
   t57 = zext<?>(v3910)
   t58 = zext<?>(v3913)
   t59 = (v3906 ^ v3700)
   t60 = (v3928 ^ v3921)
   t61 = concat(0x0, ((v3942 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3957)
   t63 = zext<?>(v3997)
   t64 = (v3454 * v3998)
   t65 = (v3989 + v4005)
   t66 = zext<?>(v4076)
   t67 = (0x10 + v3466)
   t68 = (v4090 & v4092)
   t69 = zext<?>(v4109)
   t70 = (v4110 << 0x23)
   t71 = (v4118 | v4094)
   t72 = (v4134 - v4125)
   t73 = (v4136 * v4009)
   t74 = (v4148 - v4125)
   t75 = (v4125 + v4144)
   t76 = (v4150 - v4144)
   t77 = (v4197 * v4009)
   t78 = (v2931 - v4205)
   t79 = (v4205 + v2955)
   t80 = zext<?>(v4231)
   t81 = (v4236 * v4234)
   t82 = (v4238 + v4132)
   t83 = (v4238 + v4070)
   t84 = (v4242 * v4009)
   t85 = (v3466 + v4254)
   t86 = (v4246 - v4254)
   t87 = (v4367 * v4258)
   t88 = (v4402 + v4377)
   t89 = (v4438 - v4070)
   t90 = concat(v4289, v4290, v4291, v4292, v4293, v4294, v4295, v4296)
   t91 = (v4511 * v4406)
   t92 = (v4529 + v4523)
   t93 = (v4464 + 0x14)
   t94 = (v4572 & v4580)
   t95 = (v4559 >> 0x23)
   t96 = zext<?>(v4664)
   t97 = (v4685 ^ v4681)
   t98 = (v4687 * v4681)
   t99 = (v4698 >> 0x3c)
  t100 = (v4707 >> 0x20)
  t101 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
  t102 = (v4665 << 0x23)
  t103 = (v4673 + v4723)
  t104 = (v4716 ^ v4694)
  t105 = (v4738 * v4681)
  t106 = (v4751 ^ v4749)
  t107 = (v4755 * v4749)
  t108 = (v4766 >> 0x3c)
  t109 = (v4775 >> 0x20)
  t110 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
  t111 = (v4784 ^ v4762)
  t112 = (v4791 * v4749)
  t113 = (v4745 ^ v4798)
  t114 = (v4811 ^ v4809)
  t115 = (v4813 * v4809)
  t116 = (v4824 >> 0x3c)
  t117 = (v4833 >> 0x20)
  t118 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
  t119 = (v4849 + v4802)
  t120 = (v4842 ^ v4820)
  t121 = (v4859 * v4809)
  t122 = (v4866 ^ v4798)
  t123 = (v4879 ^ v4877)
  t124 = (v4881 * v4877)
  t125 = (v4892 >> 0x3c)
  t126 = (v4901 >> 0x20)
  t127 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
  t128 = (v4917 ^ v4870)
  t129 = (v4910 ^ v4888)
  t130 = (v4926 * v4877)
  t131 = (v4933 ^ v4798)
  t132 = (v4944 ^ v4937)
  t133 = (v4946 | v4919)
  t134 = concat(0x0, ((v4988 == 1) ? 0x1 : 0x0))
  t135 = (v4994 ^ v4992)
  t136 = (v4996 * v4992)
  t137 = (v5007 >> 0x3c)
  t138 = (v5016 >> 0x20)
  t139 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
  t140 = (v5025 ^ v5003)
  t141 = (v5032 * v4992)
  t142 = (v5039 ^ v4798)
  t143 = concat(0x0, ((v5065 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5111)
  t145 = (v4851 * v5119)
  t146 = (v5316 - v5301)
  t147 = (v5545 - v5537)
  t148 = (v5555 + v5547)
  t149 = (v3595 ^ v5577)
  t150 = (v5579 * v5577)
  t151 = (v5590 >> 0x3c)
  t152 = (v5599 >> 0x20)
  t153 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
  t154 = (v5608 ^ v5586)
  t155 = (v5615 * v5577)
  t156 = (v5622 ^ v3700)
  t157 = (v5644 - v5569)
  t158 = (v5626 - v5682)
  t159 = (v5692 + v5684)
  t160 = -(v5682)
  t161 = (v5762 + v5754)
  t162 = (v5808 + v5800)
  t163 = zext<?>(v5820)
  t164 = zext<?>(v5823)
  t165 = zext<?>(v5834)
  t166 = zext<?>(v5846)
  t167 = zext<?>(v5855)
  t168 = zext<?>(v5867)
  t169 = zext<?>(v5875)
  t170 = zext<?>(v5878)
  t171 = concat(0x0, (((~(v5895) & ~(v5899)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, ((v5915 == 0) ? 0x1 : 0x0))
  t173 = zext<?>(v5919)
  t174 = zext<?>(v5930)
  t175 = zext<?>(v5939)
  t176 = zext<?>(v5950)
  t177 = zext<?>(v5958)
  t178 = zext<?>(v5966)
  t179 = zext<?>(v5976)
  t180 = zext<?>(v5984)
  t181 = zext<?>(v5987)
  t182 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6011)
  t184 = zext<?>(v6019)
  t185 = zext<?>(v6028)
  t186 = zext<?>(v6037)
  t187 = concat(0x0, (((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6062)
  t189 = concat(0x0, ((v6089 == 0) ? 0x1 : 0x0))
  t190 = concat(0x0, ((v6089 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6095)
  t192 = zext<?>(v6103)
  t193 = zext<?>(v6111)
  t194 = zext<?>(v6120)
  t195 = zext<?>(v6129)
  t196 = zext<?>(v6138)
  t197 = zext<?>(v6146)
  t198 = zext<?>(v6154)
  t199 = (v6162 + v6155)
  t200 = -(v6179)
  t201 = concat(0x0, ((v6187 == 0) ? 0x1 : 0x0))
  t202 = (v6191 - v6155)
  t203 = concat(0x0, (((~(v6210) & ~(v6214)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((v6230 == 0) ? 0x1 : 0x0))
  t205 = (v6237 ^ v6235)
  t206 = (v6239 * v6235)
  t207 = (v6250 >> 0x3c)
  t208 = (v6259 >> 0x20)
  t209 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t210 = (v6268 ^ v6246)
  t211 = (v6292 * v6235)
  t212 = (v6305 ^ v6303)
  t213 = (v6309 * v6303)
  t214 = (v6320 >> 0x3c)
  t215 = (v6329 >> 0x20)
  t216 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t217 = (v6338 ^ v6316)
  t218 = (v6345 * v6303)
  t219 = (v6352 ^ v6299)
  t220 = (v6363 ^ v6356)
  t221 = (v6155 ^ v6372)
  t222 = (v6385 * v6372)
  t223 = (v6396 >> 0x3c)
  t224 = (v6405 >> 0x20)
  t225 = (v6407 >> (zext<64>(extract<7:0>(v6398)) & 0x3f))
  t226 = (v6414 ^ v6392)
  t227 = (v6421 * v6372)
  t228 = (v6428 ^ v6299)
  t229 = (v6441 ^ v6439)
  t230 = (v6443 * v6439)
  t231 = (v6454 >> 0x3c)
  t232 = (v6463 >> 0x20)
  t233 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t234 = (v6479 ^ v6432)
  t235 = (v6481 | v6365)
  t236 = (v6472 ^ v6450)
  t237 = (v6495 * v6439)
  t238 = (v6502 ^ v6299)
  t239 = (v6513 ^ v6506)
  t240 = (v6515 | v6488)
  t241 = concat(0x0, ((v6534 == 0) ? 0x1 : 0x0))
  t242 = zext<?>(v6538)
  t243 = (v6164 * v6539)
  t244 = (v6557 + 0x803f)
  t245 = zext<?>(v6569)
  t246 = zext<?>(v6572)
  t247 = zext<?>(v6582)
  t248 = zext<?>(v6587)
  t249 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v6612)
  t251 = zext<?>(v6615)
  t252 = zext<?>(v6626)
  t253 = concat(0x0, ((v6643 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v6651)
  t255 = concat(0x0, ((v6666 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6670)
  t257 = zext<?>(v6678)
  t258 = zext<?>(v6686)
  t259 = zext<?>(v6689)
  t260 = zext<?>(v6697)
  t261 = zext<?>(v6706)
  t262 = concat(0x0, (((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v6731)
  t264 = zext<?>(v6739)
  t265 = zext<?>(v6742)
  t266 = concat(0x0, ((v6763 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6767)
  t268 = zext<?>(v6775)
  t269 = zext<?>(v6784)
  t270 = zext<?>(v6793)
  t271 = concat(0x0, (((~(v6810) & ~(v6814)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v6818)
  t273 = zext<?>(v6826)
  t274 = zext<?>(v6837)
  t275 = zext<?>(v6845)
  t276 = zext<?>(v6854)
  t277 = concat(0x0, ((v6871 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v6879)
  t279 = concat(0x0, ((v6901 == 0) ? 0x1 : 0x0))
  t280 = zext<?>(v6905)
  t281 = zext<?>(v6914)
  t282 = zext<?>(v6923)
  t283 = zext<?>(v6926)
  t284 = concat(0x0, ((v6947 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v6951)
  t286 = zext<?>(v6959)
  t287 = concat(0x0, ((v6987 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, ((v6987 == 0) ? 0x1 : 0x0))
  t289 = zext<?>(v6993)
  t290 = zext<?>(v7001)
  t291 = zext<?>(v7009)
  t292 = zext<?>(v7018)
  t293 = zext<?>(v7027)
  t294 = (v5569 + v2989)
  t295 = (v7068 + v7060)
  t296 = zext<?>(v7078)
  t297 = -(v7131)
  t298 = (v7157 + v7165)
  t299 = zext<?>(v7189)
  t300 = (v7194 | v7192)
  t301 = (v7192 + v7190)
  t302 = -(v7196)
  t303 = concat(0x0, (((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0))
  t304 = (v7211 + v7190)
  t305 = (v7236 + 0xffc0)
  t306 = zext<?>(v7260)
  t307 = (v7269 & v7244)
  t308 = (v7261 << 0x26)
  t309 = (v7271 | v7278)
  t310 = (v7292 * v7285)
  t311 = (v7294 + v7181)
  t312 = (v7285 + v7181)
  t313 = (v7348 * v7350)
  t314 = (v7356 | v7131)
  t315 = (v7352 + v7131)
  t316 = (v7365 - v7358)
  t317 = zext<?>(v7379)
  t318 = (v7380 + v7369)
  t319 = zext<?>(v7384)
  t320 = (v7382 - v7385)
  t321 = (v7404 & v7402)
  t322 = (v7367 & v7402)
  t323 = (v7377 & v7402)
  t324 = (v7392 & v7402)
  t325 = (v7131 >> 0x24)
  t326 = (v7441 >> 0x24)
  t327 = zext<?>(v7450)
  t328 = zext<?>(v7453)
  t329 = concat(0x0, (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, (((~(v7487) & ~(v7491)) == 1) ? 0x1 : 0x0))
  t331 = (v7394 & v7402)
  t332 = zext<?>(v7510)
  t333 = zext<?>(v7519)
  t334 = zext<?>(v7536)
  t335 = zext<?>(v7545)
  t336 = (v7546 << 0x24)
  t337 = (v7554 | v7495)
  t338 = (v7577 - v7561)
  t339 = concat(extract<63:8>(v7413), 0x1)
  t340 = (v7647 + v7561)
  t341 = (v7653 - v7651)
  t342 = (v7579 - v7647)
  t343 = (v7706 - v7561)
  t344 = (v7708 - v7647)
  t345 = (v7786 * v7784)
  t346 = (v7788 + v7352)
  t347 = (v7780 * v7800)
  t348 = (v7806 * v7778)
  t349 = (v7778 * v7784)
  t350 = (v7808 + v7816)
  t351 = (v7818 + v7802)
  t352 = (v7808 + v7698)
  t353 = (v7832 + v7802)
  t354 = (v7848 + v7812)
  t355 = (v7916 * v7918)
  t356 = (v7976 * v3080)
  t357 = (v7982 - v7984)
  t358 = (v8000 * v7984)
  t359 = (v8072 | v3720)
  t360 = concat(extract<63:8>(v8026), 0x6c)
  t361 = concat(extract<63:8>(v8026), 0x6d)
  t362 = (v8074 | v3828)
  t363 = concat(0x7fff001fee, ((v8097 == 0) ? 0x1 : 0x0))
  t364 = (v8173 * v3080)
  t365 = concat(0x7fff001fee, (((v8097 == 0) ? 0x1 : 0x0) | 0x1))
  t366 = concat(0x7fff001fee, ((((v8097 == 0) ? 0x1 : 0x0) | 0x1) & 0x6d))
  t367 = zext<?>(v8194)
  t368 = (v8175 * v8197)
  t369 = (v8204 + v7978)
  t370 = (v8274 - v8267)
  t371 = (v8284 + v8276)
  t372 = (v8286 * v6539)
  t373 = (v8294 + v8267)
  t374 = (v8300 * v8298)
  t375 = -(v8240)
  t376 = (v8322 + v8314)
  t377 = (v8324 + v8302)
  t378 = (v8314 + v8267)
  t379 = (v8340 + v8294)
  t380 = (v8378 + v8370)
  t381 = (v8404 - v8402)
  t382 = (v8432 - v8402)
  t383 = (v8402 + v8428)
  t384 = (v8434 - v8428)
  t385 = (v8470 * v4077)
  t386 = extract<63:0>(v4231)
  t387 = (v8669 * v8667)
  t388 = (v8667 * v8675)
  t389 = extract<127:64>((zext<?>(v8667) * 0x79c57656b9d31715))
  t390 = (v8678 + v8671)
  t391 = zext<?>(v8690)
  t392 = extract<63:0>(v8690)
  t393 = (v8693 * v8675)
  t394 = (v8695 + v8682)
  t395 = (v8699 - zext<?>(v8711))
  t396 = extract<63:0>(v3256)
  t397 = zext<?>(v8802)
  t398 = extract<63:0>(v8802)
  t399 = (v8805 - zext<?>(v8796))
  t400 = (v8807 - zext<?>(v8853))
  t401 = zext<?>(v8867)
  t402 = zext<?>(v8879)
  t403 = (v9212 * v9214)
  t404 = (v9216 + v9048)
  t405 = (v9413 * v9214)
  t406 = (v9419 + v9415)
  t407 = (v9441 + v9433)
  t408 = (v9463 + v9455)
  t409 = (v9485 + v9477)
  t410 = (v9507 + v9499)
  t411 = (v9553 + v7110)
  t412 = (v9569 + v9561)
  t413 = (v9778 * v9698)
  t414 = (v9780 + v8208)
  t415 = (v9833 + v9825)
  t416 = (v9825 + v2057)
  t417 = (v10444 ^ v10440)
  t418 = (v10446 * v10440)
  t419 = (v10457 >> 0x3c)
  t420 = (v10466 >> 0x20)
  t421 = (v10468 >> (zext<64>(extract<7:0>(v10459)) & 0x3f))
  t422 = (v10484 ^ v10482)
  t423 = (v10488 * v10482)
  t424 = (v10499 >> 0x3c)
  t425 = (v10508 >> 0x20)
  t426 = (v10510 >> (zext<64>(extract<7:0>(v10501)) & 0x3f))
  t427 = (v10475 ^ v10453)
  t428 = (v10524 * v10440)
  t429 = (v10517 ^ v10495)
  t430 = (v10537 * v10482)
  t431 = (v10550 ^ v10548)
  t432 = (v10552 * v10548)
  t433 = (v10563 >> 0x3c)
  t434 = (v10572 >> 0x20)
  t435 = (v10574 >> (zext<64>(extract<7:0>(v10565)) & 0x3f))
  t436 = (v10581 ^ v10559)
  t437 = (v10588 * v10548)
  t438 = (v10595 ^ v10544)
  t439 = (v10608 ^ v10606)
  t440 = (v10610 * v10606)
  t441 = (v10621 >> 0x3c)
  t442 = (v10630 >> 0x20)
  t443 = (v10632 >> (zext<64>(extract<7:0>(v10623)) & 0x3f))
  t444 = (v10646 ^ v10599)
  t445 = (v10639 ^ v10617)
  t446 = (v10655 * v10606)
  t447 = (v10662 ^ v10544)
  t448 = (v10673 ^ v10666)
  t449 = (v10535 ^ v10544)
  t450 = (v10700 + v10682)
  t451 = (v10675 | v10648)
  t452 = concat(0x0, ((v10722 == 1) ? 0x1 : 0x0))
  t453 = (v10728 ^ v10726)
  t454 = (v10730 * v10726)
  t455 = (v10741 >> 0x3c)
  t456 = (v10761 >> 0x20)
  t457 = (v10763 >> (zext<64>(extract<7:0>(v10743)) & 0x3f))
  t458 = (v10770 ^ v10737)
  t459 = (v10777 * v10726)
  t460 = (v10784 ^ v10544)
  t461 = concat(0x0, ((v10810 == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v10854)
  t463 = (v10702 * v10855)
  t464 = (v11068 - v11018)
  t465 = (v11078 + v11018)
  t466 = (v11280 - v11272)
  t467 = (v11290 + v11282)
  t468 = (v11542 - v11304)
  t469 = (v11786 - v11304)
  t470 = (v11815 + v11796)
  t471 = (v12037 - v12029)
  t472 = (v12276 - v11304)
  t473 = (v12310 + v12302)
  t474 = (v12029 + v9873)
  t475 = (v12328 + v12351)
  t476 = (v12390 * v12398)
  t477 = (v12406 - v12400)
  t478 = (v12418 * v12420)
  t479 = (v12420 + v12426)
  t480 = (v12428 + v12410)
  t481 = (v12422 + v12410)
  t482 = (v12444 - v12463)
  t483 = (v12467 + v12426)
  t484 = (v12400 + v12485)
  t485 = (v12436 - v12463)
  t486 = (v12489 + v12463)
  t487 = (v12557 + v12549)
  t488 = (v12808 - v12810)
  t489 = (v12820 + v12810)
  t490 = (v12820 * v12826)
  t491 = (v12832 + v12828)
  t492 = (v12858 * v12806)
  t493 = (v12868 + v12836)
  t494 = (v12806 + v12836)
  t495 = (v12836 + v12860)
  t496 = (v12978 * v12824)
  t497 = (v12980 * v10855)
  t498 = (v12875 - v12984)
  t499 = (v12996 + v12988)
  t500 = (v13006 * v12824)
  t501 = (v12883 - v12984)
  t502 = (v12891 - v12984)
  t503 = (v13008 + v12984)
  t504 = (v13012 - v13036)
  t505 = (v13020 - v13036)
  t506 = (v13028 + v13036)
  t507 = (v13128 * v13130)
  t508 = (v13136 + v13132)
  t509 = (v13146 * v13130)
  t510 = (v13152 + v13148)
  t511 = (v13154 + v13171)
  t512 = (v13183 * v13130)
  t513 = (v13189 + v9784)
  t514 = (v13203 + v13185)
  t515 = (v13205 + v13199)
  t516 = concat(extract<63:8>(v12988), 0x1)
  t517 = (v13495 + v13452)
  t518 = (v13527 - v13520)
  t519 = (v13537 + v13529)
  t520 = (v13549 + v13547)
  t521 = (v13570 + v13551)
  t522 = (v13635 + v13629)
  t523 = (v13736 - v13547)
  t524 = (v13738 * v13746)
  t525 = (v13752 - v13748)
  t526 = (v13762 + v13754)
  t527 = (v13798 * v13746)
  t528 = (v13804 + v13800)
  t529 = (v13800 - v13814)
  t530 = (v13846 + v13838)
  t531 = (v14021 + v13452)
  t532 = (v14055 * v13746)
  t533 = (v14063 + v14067)
  t534 = (v14067 - v14079)
  t535 = (v14081 - v14077)
  t536 = (v14099 + v14089)
  t537 = (v14121 - v14077)
  t538 = (v14143 - v14077)
  t539 = (v14171 + v14169)
  t540 = (v13748 + v14079)
  t541 = (v14217 + v14209)
  t542 = (v14248 + v13551)
  t543 = (v14270 + v14268)
  t544 = (v14326 + v14079)
  t545 = (v14328 + v10682)
  t546 = (v14363 + v14355)
  t547 = (v14385 + v14377)
  t548 = (v14399 + v13814)
  t549 = (v14433 + v14425)
  t550 = (v14435 + v12361)
  t551 = concat(extract<63:8>(v14511), 0x1)
  t552 = extract<63:56>(v2059)
  t553 = extract<55:48>(v2059)
  t554 = extract<47:40>(v2059)
  t555 = extract<39:32>(v2059)
  t556 = extract<31:24>(v2059)
  t557 = extract<23:16>(v2059)
  t558 = extract<15:8>(v2059)
  t559 = extract<63:56>(v2050)
  t560 = extract<55:48>(v2050)
  t561 = extract<47:40>(v2050)
  t562 = extract<39:32>(v2050)
  t563 = extract<31:24>(v2050)
  t564 = extract<23:16>(v2050)
  t565 = extract<15:8>(v2050)
  t566 = extract<63:56>(v2056)
  t567 = extract<55:48>(v2056)
  t568 = extract<47:40>(v2056)
  t569 = extract<39:32>(v2056)
  t570 = extract<31:24>(v2056)
  t571 = extract<23:16>(v2056)
  t572 = extract<15:8>(v2056)
  t573 = extract<63:56>(v2048)
  t574 = extract<55:48>(v2048)
  t575 = extract<47:40>(v2048)
  t576 = extract<39:32>(v2048)
  t577 = extract<31:24>(v2048)
  t578 = extract<23:16>(v2048)
  t579 = extract<15:8>(v2048)
  t580 = extract<63:56>(v2049)
  t581 = extract<55:48>(v2049)
  t582 = extract<47:40>(v2049)
  t583 = extract<39:32>(v2049)
  t584 = extract<31:24>(v2049)
  t585 = extract<23:16>(v2049)
  t586 = extract<15:8>(v2049)
  t587 = extract<63:56>(v2055)
  t588 = extract<55:48>(v2055)
  t589 = extract<47:40>(v2055)
  t590 = extract<39:32>(v2055)
  t591 = extract<31:24>(v2055)
  t592 = extract<23:16>(v2055)
  t593 = extract<15:8>(v2055)
  t594 = extract<63:56>(v2054)
  t595 = extract<55:48>(v2054)
  t596 = extract<47:40>(v2054)
  t597 = extract<39:32>(v2054)
  t598 = extract<31:24>(v2054)
  t599 = extract<23:16>(v2054)
  t600 = extract<15:8>(v2054)
  t601 = extract<63:56>(v2051)
  t602 = extract<55:48>(v2051)
  t603 = extract<47:40>(v2051)
  t604 = extract<39:32>(v2051)
  t605 = extract<31:24>(v2051)
  t606 = extract<23:16>(v2051)
  t607 = extract<15:8>(v2051)
  t608 = extract<63:56>(v2247)
  t609 = extract<55:48>(v2247)
  t610 = extract<47:40>(v2247)
  t611 = extract<39:32>(v2247)
  t612 = extract<31:24>(v2247)
  t613 = extract<23:16>(v2247)
  t614 = extract<15:8>(v2247)
  t615 = extract<63:56>(v2058)
  t616 = extract<55:48>(v2058)
  t617 = extract<47:40>(v2058)
  t618 = extract<39:32>(v2058)
  t619 = extract<31:24>(v2058)
  t620 = extract<23:16>(v2058)
  t621 = extract<15:8>(v2058)
  t622 = extract<63:56>(v2053)
  t623 = extract<55:48>(v2053)
  t624 = extract<47:40>(v2053)
  t625 = extract<39:32>(v2053)
  t626 = extract<31:24>(v2053)
  t627 = extract<23:16>(v2053)
  t628 = extract<15:8>(v2053)
  t629 = extract<63:56>(v2057)
  t630 = extract<55:48>(v2057)
  t631 = extract<47:40>(v2057)
  t632 = extract<39:32>(v2057)
  t633 = extract<31:24>(v2057)
  t634 = extract<23:16>(v2057)
  t635 = extract<15:8>(v2057)
  t636 = extract<63:56>(v3002)
  t637 = extract<55:48>(v3002)
  t638 = extract<47:40>(v3002)
  t639 = extract<39:32>(v3002)
  t640 = extract<31:24>(v3002)
  t641 = extract<23:16>(v3002)
  t642 = extract<15:8>(v3002)
  t643 = extract<63:56>(v3028)
  t644 = extract<55:48>(v3028)
  t645 = extract<47:40>(v3028)
  t646 = extract<39:32>(v3028)
  t647 = extract<31:24>(v3028)
  t648 = extract<23:16>(v3028)
  t649 = extract<15:8>(v3028)
  t650 = extract<63:56>(v3041)
  t651 = extract<55:48>(v3041)
  t652 = extract<47:40>(v3041)
  t653 = extract<39:32>(v3041)
  t654 = extract<31:24>(v3041)
  t655 = extract<23:16>(v3041)
  t656 = extract<15:8>(v3041)
  t657 = extract<63:56>(v3067)
  t658 = extract<55:48>(v3067)
  t659 = extract<47:40>(v3067)
  t660 = extract<39:32>(v3067)
  t661 = extract<31:24>(v3067)
  t662 = extract<23:16>(v3067)
  t663 = extract<15:8>(v3067)
  t664 = extract<63:56>(v3080)
  t665 = extract<55:48>(v3080)
  t666 = extract<47:40>(v3080)
  t667 = extract<39:32>(v3080)
  t668 = extract<31:24>(v3080)
  t669 = extract<23:16>(v3080)
  t670 = extract<15:8>(v3080)
  t671 = extract<63:56>(v3093)
  t672 = extract<55:48>(v3093)
  t673 = extract<47:40>(v3093)
  t674 = extract<39:32>(v3093)
  t675 = extract<31:24>(v3093)
  t676 = extract<23:16>(v3093)
  t677 = extract<15:8>(v3093)
  t678 = extract<63:56>(v3106)
  t679 = extract<55:48>(v3106)
  t680 = extract<47:40>(v3106)
  t681 = extract<39:32>(v3106)
  t682 = extract<31:24>(v3106)
  t683 = extract<23:16>(v3106)
  t684 = extract<15:8>(v3106)
  t685 = extract<31:0>(v2058)
  t686 = extract<63:56>(v3137)
  t687 = extract<55:48>(v3137)
  t688 = extract<47:40>(v3137)
  t689 = extract<39:32>(v3137)
  t690 = extract<31:24>(v3137)
  t691 = extract<23:16>(v3137)
  t692 = extract<15:8>(v3137)
  t693 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3190, v3191, v3192, v3193)
  t694 = extract<63:56>(v3474)
  t695 = extract<55:48>(v3474)
  t696 = extract<47:40>(v3474)
  t697 = extract<39:32>(v3474)
  t698 = extract<31:24>(v3474)
  t699 = extract<23:16>(v3474)
  t700 = extract<15:8>(v3474)
  t701 = (v3535 - v3502)
  t702 = extract<31:0>(v3521)
  t703 = (v3550 + zext<?>(v3544))
  t704 = (v3502 - 0x1)
  t705 = ((v3553 + 0xffffffff) + zext<?>(v3564))
  t706 = (v3570 - extract<31:0>(v3528))
  t707 = extract<63:56>(v3720)
  t708 = extract<55:48>(v3720)
  t709 = extract<47:40>(v3720)
  t710 = extract<39:32>(v3720)
  t711 = extract<31:24>(v3720)
  t712 = extract<23:16>(v3720)
  t713 = extract<15:8>(v3720)
  t714 = extract<31:0>(v3738)
  t715 = extract<63:56>(v3700)
  t716 = extract<55:48>(v3700)
  t717 = extract<47:40>(v3700)
  t718 = extract<39:32>(v3700)
  t719 = extract<31:24>(v3700)
  t720 = extract<23:16>(v3700)
  t721 = extract<15:8>(v3700)
  t722 = extract<63:56>(v3828)
  t723 = extract<55:48>(v3828)
  t724 = extract<47:40>(v3828)
  t725 = extract<39:32>(v3828)
  t726 = extract<31:24>(v3828)
  t727 = extract<23:16>(v3828)
  t728 = extract<15:8>(v3828)
  t729 = extract<31:0>(v3846)
  t730 = (v3910 & v3740)
  t731 = extract<63:56>(v3937)
  t732 = extract<55:48>(v3937)
  t733 = extract<47:40>(v3937)
  t734 = extract<39:32>(v3937)
  t735 = extract<31:24>(v3937)
  t736 = extract<23:16>(v3937)
  t737 = extract<15:8>(v3937)
  t738 = extract<31:0>(v3955)
  t739 = ((v3942 == 1) ? 0x1 : 0x0)
  t740 = (v3913 & v3957)
  t741 = extract<63:56>(v4077)
  t742 = extract<55:48>(v4077)
  t743 = extract<47:40>(v4077)
  t744 = extract<39:32>(v4077)
  t745 = (v4094 - v3474)
  t746 = (extract<31:0>(v3521) + zext<?>(v4103))
  t747 = concat(v3322, v3323, v3324, v3325, v3326, v3327, v3328, v3329, v3330, v3331, v3332, v3333, v4181, v4182, v4183, v4184)
  t748 = (v4582 - 0x14)
  t749 = (extract<31:0>(v4649) + zext<?>(v4658))
  t750 = (v5043 - v5050)
  t751 = (extract<31:0>(v5069) & extract<31:0>(v4990))
  t752 = extract<63:56>(v5112)
  t753 = extract<55:48>(v5112)
  t754 = extract<47:40>(v5112)
  t755 = extract<39:32>(v5112)
  t756 = extract<31:24>(v5111)
  t757 = extract<23:16>(v5111)
  t758 = extract<15:8>(v5111)
  t759 = extract<31:0>(v5818)
  t760 = -(v5820)
  t761 = (v5823 & 0x7ff)
  t762 = (v4076 - extract<31:0>(v5818))
  t763 = (v5846 & 0x7ff)
  t764 = (v4076 >> 0xb)
  t765 = (v5875 >> 0xb)
  t766 = (extract<15:0>(v5834) - extract<15:0>(v5855))
  t767 = (v5867 + extract<31:0>(v5901))
  t768 = (v5919 - v5878)
  t769 = (v5930 - extract<31:0>(v5917))
  t770 = (v5939 << 0xb)
  t771 = (v5950 | v5855)
  t772 = (v5939 & 0x7ff)
  t773 = (v4076 >> 0x16)
  t774 = (v5984 >> 0x16)
  t775 = (v5919 & 0x7ff)
  t776 = (extract<31:0>(v6009) & extract<31:0>(v5901))
  t777 = (v5878 + extract<31:0>(v5917))
  t778 = -(v6019)
  t779 = (v6028 & 0x7ff)
  t780 = (extract<15:0>(v6037) - extract<15:0>(v5966))
  t781 = (extract<31:0>(v6060) | v6011)
  t782 = (extract<31:0>(v6093) & extract<31:0>(v5917))
  t783 = (v6095 | extract<31:0>(v6091))
  t784 = (v6103 + v5987)
  t785 = (v6062 + v5976)
  t786 = (v6120 - v6111)
  t787 = (v6129 << 0x16)
  t788 = (v5958 & 0x3fffff)
  t789 = (v6146 | v6138)
  t790 = (v6181 - v6193)
  t791 = (extract<31:0>(v6216) - extract<31:0>(v6189))
  t792 = extract<63:56>(v6155)
  t793 = extract<55:48>(v6155)
  t794 = extract<47:40>(v6155)
  t795 = extract<39:32>(v6155)
  t796 = extract<31:24>(v6154)
  t797 = extract<23:16>(v6154)
  t798 = extract<15:8>(v6154)
  t799 = (extract<31:0>(v6233) & extract<31:0>(v6536))
  t800 = extract<63:56>(v6539)
  t801 = extract<55:48>(v6539)
  t802 = extract<47:40>(v6539)
  t803 = extract<39:32>(v6539)
  t804 = extract<31:24>(v6538)
  t805 = extract<23:16>(v6538)
  t806 = extract<15:8>(v6538)
  t807 = extract<31:0>(v6561)
  t808 = (v6569 >> 0xb)
  t809 = extract<31:0>((v6561 + v6580))
  t810 = (v6582 & 0x7ff)
  t811 = (v6587 - 0x7c0)
  t812 = extract<31:0>((v6610 + v6573))
  t813 = (v6612 + 0x1f)
  t814 = (v6615 & 0x7ff)
  t815 = (extract<15:0>(v6626) - 0x1f)
  t816 = (v6651 & 0x7ff)
  t817 = (extract<31:0>(v6668) & extract<31:0>(v6610))
  t818 = (v6670 | extract<31:0>(v6649))
  t819 = (v6686 | 0x7c0)
  t820 = (v6582 - v6689)
  t821 = (v6697 & 0x7ff)
  t822 = (extract<15:0>(v6706) - extract<15:0>(v6587))
  t823 = (v6572 | 0x1f)
  t824 = extract<31:0>((v6732 + v6729))
  t825 = -(v6739)
  t826 = (v6742 & 0x7e1)
  t827 = (extract<31:0>(v6765) & extract<31:0>(v6729))
  t828 = (v6615 - v6731)
  t829 = (v6775 - extract<31:0>(v6729))
  t830 = (v6784 & 0x7ff)
  t831 = (extract<15:0>(v6793) - extract<15:0>(v6626))
  t832 = (extract<31:0>(v6816) | v6767)
  t833 = (v6689 - extract<31:0>(v6561))
  t834 = (v6826 & 0x7ff)
  t835 = (v6826 + 0x241)
  t836 = (v6845 & 0x7ff)
  t837 = (v6854 - 0x201)
  t838 = (v6731 - v6651)
  t839 = (v6837 - 0x7c0)
  t840 = (v6879 + extract<31:0>(v6729))
  t841 = (v6905 - extract<31:0>(v6903))
  t842 = extract<31:0>((v6915 + v6877))
  t843 = (v6923 & 0x7ff)
  t844 = (extract<15:0>(v6926) - 0x1f)
  t845 = (extract<31:0>(v6949) & extract<31:0>(v6877))
  t846 = (v6914 & 0x7ff)
  t847 = (extract<15:0>(v6959) - 0x1f)
  t848 = (extract<31:0>(v6989) & extract<31:0>(v6903))
  t849 = (extract<31:0>(v6991) | v6993)
  t850 = (v7001 + v6678)
  t851 = (v6951 + v6818)
  t852 = (v7018 - v7009)
  t853 = (v7027 >> 0x9)
  t854 = extract<63:56>(v7110)
  t855 = extract<55:48>(v7110)
  t856 = extract<47:40>(v7110)
  t857 = extract<39:32>(v7110)
  t858 = extract<31:24>(v7110)
  t859 = extract<23:16>(v7110)
  t860 = extract<15:8>(v7110)
  t861 = (v7190 - v7203)
  t862 = (v7203 - v7244)
  t863 = (extract<31:0>(v7234) - zext<?>(v7254))
  t864 = extract<31:0>((0x1 + v7352))
  t865 = (extract<31:0>(v7369) & v7379)
  t866 = extract<31:0>(v7443)
  t867 = (v7450 | extract<31:0>(v7434))
  t868 = (v7406 - v7413)
  t869 = (v7420 - v7413)
  t870 = (v7427 - v7495)
  t871 = ((extract<31:0>(v7493) + v7453) + zext<?>(v7504))
  t872 = (extract<31:0>(v7443) + extract<31:0>(v7434))
  t873 = (v7427 - v7420)
  t874 = ((v7519 + extract<31:0>(v7476)) + zext<?>(v7530))
  t875 = (v7536 - v7510)
  t876 = extract<63:56>(v8101)
  t877 = extract<55:48>(v8101)
  t878 = extract<47:40>(v8101)
  t879 = extract<39:32>(v8101)
  t880 = extract<31:24>(v8101)
  t881 = extract<23:16>(v8101)
  t882 = extract<15:8>(v8101)
  t883 = extract<63:56>(v7338)
  t884 = extract<55:48>(v7338)
  t885 = extract<47:40>(v7338)
  t886 = extract<39:32>(v7338)
  t887 = extract<31:24>(v7338)
  t888 = extract<23:16>(v7338)
  t889 = extract<15:8>(v7338)
  t890 = extract<63:56>(v7768)
  t891 = extract<55:48>(v7768)
  t892 = extract<47:40>(v7768)
  t893 = extract<39:32>(v7768)
  t894 = extract<31:24>(v7768)
  t895 = extract<23:16>(v7768)
  t896 = extract<15:8>(v7768)
  t897 = extract<63:56>(v7908)
  t898 = extract<55:48>(v7908)
  t899 = extract<47:40>(v7908)
  t900 = extract<39:32>(v7908)
  t901 = extract<31:24>(v7908)
  t902 = extract<23:16>(v7908)
  t903 = extract<15:8>(v7908)
  t904 = extract<63:56>(v8064)
  t905 = extract<55:48>(v8064)
  t906 = extract<47:40>(v8064)
  t907 = extract<39:32>(v8064)
  t908 = extract<31:24>(v8064)
  t909 = extract<23:16>(v8064)
  t910 = extract<15:8>(v8064)
  t911 = ((((v8097 == 0) ? 0x1 : 0x0) | 0x1) & 0x6d)
  t912 = zext<?>(v8193)
  t913 = extract<63:56>(v8208)
  t914 = extract<55:48>(v8208)
  t915 = extract<47:40>(v8208)
  t916 = extract<39:32>(v8208)
  t917 = extract<31:24>(v8208)
  t918 = extract<23:16>(v8208)
  t919 = extract<15:8>(v8208)
  t920 = concat(extract<31:0>((v4231 >> 0x60)), extract<31:0>((v4231 >> 0x40)), extract<31:0>((v4231 >> 0x60)), extract<31:0>((v4231 >> 0x40)))
  t921 = extract<63:56>(v8394)
  t922 = extract<55:48>(v8394)
  t923 = extract<47:40>(v8394)
  t924 = extract<39:32>(v8394)
  t925 = extract<31:24>(v8394)
  t926 = extract<23:16>(v8394)
  t927 = extract<15:8>(v8394)
  t928 = concat(extract<31:0>((v3256 >> 0x60)), extract<31:0>((v3256 >> 0x40)), extract<31:0>((v3256 >> 0x60)), extract<31:0>((v3256 >> 0x40)))
  t929 = extract<63:56>(v8462)
  t930 = extract<55:48>(v8462)
  t931 = extract<47:40>(v8462)
  t932 = extract<39:32>(v8462)
  t933 = extract<31:24>(v8462)
  t934 = extract<23:16>(v8462)
  t935 = extract<15:8>(v8462)
  t936 = (extract<31:0>(v8877) & extract<31:0>(v3955))
  t937 = extract<63:56>(v9587)
  t938 = extract<55:48>(v9587)
  t939 = extract<47:40>(v9587)
  t940 = extract<39:32>(v9587)
  t941 = extract<31:24>(v9587)
  t942 = extract<23:16>(v9587)
  t943 = extract<15:8>(v9587)
  t944 = extract<63:56>(v9698)
  t945 = extract<55:48>(v9698)
  t946 = extract<47:40>(v9698)
  t947 = extract<39:32>(v9698)
  t948 = extract<31:24>(v9698)
  t949 = extract<23:16>(v9698)
  t950 = extract<15:8>(v9698)
  t951 = extract<63:56>(v9784)
  t952 = extract<55:48>(v9784)
  t953 = extract<47:40>(v9784)
  t954 = extract<39:32>(v9784)
  t955 = extract<31:24>(v9784)
  t956 = extract<23:16>(v9784)
  t957 = extract<15:8>(v9784)
  t958 = extract<63:56>(v9835)
  t959 = extract<55:48>(v9835)
  t960 = extract<47:40>(v9835)
  t961 = extract<39:32>(v9835)
  t962 = extract<31:24>(v9835)
  t963 = extract<23:16>(v9835)
  t964 = extract<15:8>(v9835)
  t965 = extract<63:56>(v9854)
  t966 = extract<55:48>(v9854)
  t967 = extract<47:40>(v9854)
  t968 = extract<39:32>(v9854)
  t969 = extract<31:24>(v9854)
  t970 = extract<23:16>(v9854)
  t971 = extract<15:8>(v9854)
  t972 = extract<63:56>(v9873)
  t973 = extract<55:48>(v9873)
  t974 = extract<47:40>(v9873)
  t975 = extract<39:32>(v9873)
  t976 = extract<31:24>(v9873)
  t977 = extract<23:16>(v9873)
  t978 = extract<15:8>(v9873)
  t979 = extract<63:56>(v9886)
  t980 = extract<55:48>(v9886)
  t981 = extract<47:40>(v9886)
  t982 = extract<39:32>(v9886)
  t983 = extract<31:24>(v9886)
  t984 = extract<23:16>(v9886)
  t985 = extract<15:8>(v9886)
  t986 = extract<63:56>(v9899)
  t987 = extract<55:48>(v9899)
  t988 = extract<47:40>(v9899)
  t989 = extract<39:32>(v9899)
  t990 = extract<31:24>(v9899)
  t991 = extract<23:16>(v9899)
  t992 = extract<15:8>(v9899)
  t993 = extract<63:56>(v9912)
  t994 = extract<55:48>(v9912)
  t995 = extract<47:40>(v9912)
  t996 = extract<39:32>(v9912)
  t997 = extract<31:24>(v9912)
  t998 = extract<23:16>(v9912)
  t999 = extract<15:8>(v9912)
  t1000 = extract<63:56>(v9925)
  t1001 = extract<55:48>(v9925)
  t1002 = extract<47:40>(v9925)
  t1003 = extract<39:32>(v9925)
  t1004 = extract<31:24>(v9925)
  t1005 = extract<23:16>(v9925)
  t1006 = extract<15:8>(v9925)
  t1007 = extract<63:56>(v9940)
  t1008 = extract<55:48>(v9940)
  t1009 = extract<47:40>(v9940)
  t1010 = extract<39:32>(v9940)
  t1011 = extract<31:24>(v9940)
  t1012 = extract<23:16>(v9940)
  t1013 = extract<15:8>(v9940)
  t1014 = extract<63:56>(v9955)
  t1015 = extract<55:48>(v9955)
  t1016 = extract<47:40>(v9955)
  t1017 = extract<39:32>(v9955)
  t1018 = extract<31:24>(v9955)
  t1019 = extract<23:16>(v9955)
  t1020 = extract<15:8>(v9955)
  t1021 = extract<63:56>(v10682)
  t1022 = extract<55:48>(v10682)
  t1023 = extract<47:40>(v10682)
  t1024 = extract<39:32>(v10682)
  t1025 = extract<31:24>(v10682)
  t1026 = extract<23:16>(v10682)
  t1027 = extract<15:8>(v10682)
  t1028 = (v10788 - v10795)
  t1029 = (extract<31:0>(v10812) & extract<31:0>(v10724))
  t1030 = extract<63:56>(v10855)
  t1031 = extract<55:48>(v10855)
  t1032 = extract<47:40>(v10855)
  t1033 = extract<39:32>(v10855)
  t1034 = extract<31:24>(v10854)
  t1035 = extract<23:16>(v10854)
  t1036 = extract<15:8>(v10854)
  t1037 = extract<63:56>(v12361)
  t1038 = extract<55:48>(v12361)
  t1039 = extract<47:40>(v12361)
  t1040 = extract<39:32>(v12361)
  t1041 = extract<31:24>(v12361)
  t1042 = extract<23:16>(v12361)
  t1043 = extract<15:8>(v12361)
  t1044 = extract<63:56>(v12591)
  t1045 = extract<55:48>(v12591)
  t1046 = extract<47:40>(v12591)
  t1047 = extract<39:32>(v12591)
  t1048 = extract<31:24>(v12591)
  t1049 = extract<23:16>(v12591)
  t1050 = extract<15:8>(v12591)
  t1051 = extract<63:56>(v13340)
  t1052 = extract<55:48>(v13340)
  t1053 = extract<47:40>(v13340)
  t1054 = extract<39:32>(v13340)
  t1055 = extract<31:24>(v13340)
  t1056 = extract<23:16>(v13340)
  t1057 = extract<15:8>(v13340)
  t1058 = extract<63:56>(v13353)
  t1059 = extract<55:48>(v13353)
  t1060 = extract<47:40>(v13353)
  t1061 = extract<39:32>(v13353)
  t1062 = extract<31:24>(v13353)
  t1063 = extract<23:16>(v13353)
  t1064 = extract<15:8>(v13353)
  t1065 = extract<63:56>(v13120)
  t1066 = extract<55:48>(v13120)
  t1067 = extract<47:40>(v13120)
  t1068 = extract<39:32>(v13120)
  t1069 = extract<31:24>(v13120)
  t1070 = extract<23:16>(v13120)
  t1071 = extract<15:8>(v13120)
  t1072 = extract<63:56>(v13175)
  t1073 = extract<55:48>(v13175)
  t1074 = extract<47:40>(v13175)
  t1075 = extract<39:32>(v13175)
  t1076 = extract<31:24>(v13175)
  t1077 = extract<23:16>(v13175)
  t1078 = extract<15:8>(v13175)
  t1079 = extract<63:56>(v13213)
  t1080 = extract<55:48>(v13213)
  t1081 = extract<47:40>(v13213)
  t1082 = extract<39:32>(v13213)
  t1083 = extract<31:24>(v13213)
  t1084 = extract<23:16>(v13213)
  t1085 = extract<15:8>(v13213)
  t1086 = extract<63:56>(v13499)
  t1087 = extract<55:48>(v13499)
  t1088 = extract<47:40>(v13499)
  t1089 = extract<39:32>(v13499)
  t1090 = extract<31:24>(v13499)
  t1091 = extract<23:16>(v13499)
  t1092 = extract<15:8>(v13499)
  t1093 = extract<63:56>(v13551)
  t1094 = extract<55:48>(v13551)
  t1095 = extract<47:40>(v13551)
  t1096 = extract<39:32>(v13551)
  t1097 = extract<31:24>(v13551)
  t1098 = extract<23:16>(v13551)
  t1099 = extract<15:8>(v13551)
  t1100 = extract<63:56>(v13643)
  t1101 = extract<55:48>(v13643)
  t1102 = extract<47:40>(v13643)
  t1103 = extract<39:32>(v13643)
  t1104 = extract<31:24>(v13643)
  t1105 = extract<23:16>(v13643)
  t1106 = extract<15:8>(v13643)
  t1107 = extract<63:56>(v14025)
  t1108 = extract<55:48>(v14025)
  t1109 = extract<47:40>(v14025)
  t1110 = extract<39:32>(v14025)
  t1111 = extract<31:24>(v14025)
  t1112 = extract<23:16>(v14025)
  t1113 = extract<15:8>(v14025)
  t1114 = extract<63:56>(v14227)
  t1115 = extract<55:48>(v14227)
  t1116 = extract<47:40>(v14227)
  t1117 = extract<39:32>(v14227)
  t1118 = extract<31:24>(v14227)
  t1119 = extract<23:16>(v14227)
  t1120 = extract<15:8>(v14227)
  t1121 = extract<63:56>(v14336)
  t1122 = extract<55:48>(v14336)
  t1123 = extract<47:40>(v14336)
  t1124 = extract<39:32>(v14336)
  t1125 = extract<31:24>(v14336)
  t1126 = extract<23:16>(v14336)
  t1127 = extract<15:8>(v14336)
  t1128 = extract<63:56>(v14499)
  t1129 = extract<55:48>(v14499)
  t1130 = extract<47:40>(v14499)
  t1131 = extract<39:32>(v14499)
  t1132 = extract<31:24>(v14499)
  t1133 = extract<23:16>(v14499)
  t1134 = extract<15:8>(v14499)
  t1135 = extract<63:56>(v14503)
  t1136 = extract<55:48>(v14503)
  t1137 = extract<47:40>(v14503)
  t1138 = extract<39:32>(v14503)
  t1139 = extract<31:24>(v14503)
  t1140 = extract<23:16>(v14503)
  t1141 = extract<15:8>(v14503)
  t1142 = extract<63:56>(v14523)
  t1143 = extract<55:48>(v14523)
  t1144 = extract<47:40>(v14523)
  t1145 = extract<39:32>(v14523)
  t1146 = extract<31:24>(v14523)
  t1147 = extract<23:16>(v14523)
  t1148 = extract<15:8>(v14523)
  t1149 = extract<63:56>(v14519)
  t1150 = extract<55:48>(v14519)
  t1151 = extract<47:40>(v14519)
  t1152 = extract<39:32>(v14519)
  t1153 = extract<31:24>(v14519)
  t1154 = extract<23:16>(v14519)
  t1155 = extract<15:8>(v14519)
  t1156 = extract<63:56>(v14477)
  t1157 = extract<55:48>(v14477)
  t1158 = extract<47:40>(v14477)
  t1159 = extract<39:32>(v14477)
  t1160 = extract<31:24>(v14477)
  t1161 = extract<23:16>(v14477)
  t1162 = extract<15:8>(v14477)
  t1163 = extract<63:56>(v14533)
  t1164 = extract<55:48>(v14533)
  t1165 = extract<47:40>(v14533)
  t1166 = extract<39:32>(v14533)
  t1167 = extract<31:24>(v14533)
  t1168 = extract<23:16>(v14533)
  t1169 = extract<15:8>(v14533)
  t1170 = extract<63:56>(v14511)
  t1171 = extract<55:48>(v14511)
  t1172 = extract<47:40>(v14511)
  t1173 = extract<39:32>(v14511)
  t1174 = extract<31:24>(v14511)
  t1175 = extract<23:16>(v14511)
  t1176 = extract<15:8>(v14511)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017b82d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810a2dfa: mov rbp, rsp
    rbp = v2770;

    // 0x1810a2e04: mov rdx, r12
    rdx = v2673;

    // 0x1810a2e07: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1810a2e0f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1810a2e24: mov r9, rax
    r9 = v2800;

    // 0x1810a2e79: mov rax, rcx
    rax = v2894;

    // 0x1810a2e7c: mov rbx, rcx
    rbx = v2894;

    // 0x1810a2e82: mov r15, rax
    r15 = v2900;

    // 0x1810a2e99: mov rcx, r15
    rcx = v2931;

    // 0x1810a2e9c: imul rcx, r12
    rcx = v2939;

    // 0x1810a2eb0: mov r13, rsi
    r13 = v2955;

    // 0x1810a2eb7: mov rsi, rdx
    rsi = v2792;

    // 0x1810a2ec1: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x1810a2ecb: mov rdx, qword ptr [rsi + 0x38]
    rdx = v2050;

    // 0x1810a2ed6: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2234;

    // 0x1810a2ee1: mov rdx, qword ptr [rsi + 0x78]
    rdx = v2048;

    // 0x1810a2ee9: mov rdx, qword ptr [rsi + 0x80]
    rdx = v2049;

    // 0x1810a2f05: mov rdx, qword ptr [rsi + 0xa0]
    rdx = v2055;

    // 0x1810a2f10: mov rdx, qword ptr [rsi + 0xb8]
    rdx = v2054;

    // 0x1810a2f1b: mov r9, qword ptr [rsi + 0xc8]
    r9 = v2051;

    // 0x1810a2f29: mov r8, qword ptr [rsi + 0xf0]
    r8 = v2247;

    // 0x1810a2f3e: mov edx, dword ptr [rsi + 0x120]
    rdx = t1;

    // 0x1810a2f44: mov rdi, qword ptr [rsi + 0x170]
    rdi = v2411;

    // 0x1810a2f52: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1810a2fa8: imul rdx, r12
    rdx = v3215;

    // 0x1810a2fc0: movdqu xmm0, xmmword ptr [rax + rcx]
    zmm0 = t2;

    // 0x1810a2fd2: add rax, r8
    rax = t3;

    // 0x1810a2fd5: mov rcx, rbx
    rcx = v2898;

    // 0x1810a2fd8: sub rcx, rax
    rcx = t4;

    // 0x1810a2fe5: add rdx, rcx
    rdx = t5;

    // 0x1810a2fec: imul rdx, r12
    rdx = v3288;

    // 0x1810a2ff0: add rdx, rax
    rdx = t6;

    // 0x1810a3013: mov rcx, rbx
    rcx = v2898;

    // 0x1810a302d: imul rdx, r12
    rdx = v3391;

    // 0x1810a3041: mov rcx, qword ptr [rcx + rax]
    rcx = t7;

    // 0x1810a305c: mov rax, r8
    rax = v3434;

    // 0x1810a307d: imul r10, r9
    r10 = t8;

    // 0x1810a308b: mov rax, r10
    rax = v3466;

    // 0x1810a308e: and rax, rsi
    rax = t9;

    // 0x1810a3095: mov rax, rcx
    rax = v3421;

    // 0x1810a3098: neg rax
    rax = t10;

    // 0x1810a309b: and rax, rsi
    rax = t11;

    // 0x1810a309e: mov r9, r10
    r9 = v3466;

    // 0x1810a30a1: sub r9, rcx
    r9 = t12;

    // 0x1810a30a4: mov rdx, r10
    rdx = v3466;

    // 0x1810a30a7: shr rdx, 0x23
    rdx = t13;

    // 0x1810a30ab: shr rcx, 0x23
    rcx = t14;

    // 0x1810a30af: and r9, rsi
    r9 = t15;

    // 0x1810a30b5: mov r12d, edx
    r12 = t16;

    // 0x1810a30b8: adc r12d, 0
    r12 = t17;

    // 0x1810a30c0: adc r12d, -1
    r12 = t18;

    // 0x1810a30c4: sub r12d, ecx
    r12 = t19;

    // 0x1810a30c7: shl r12, 0x23
    r12 = t20;

    // 0x1810a30cb: or r12, r9
    r12 = t21;

    // 0x1810a30d8: mov r14, r12
    r14 = v3595;

    // 0x1810a30db: xor r14, r9
    r14 = t22;

    // 0x1810a30de: imul r14, r9
    r14 = t23;

    // 0x1810a30e2: mov rcx, r14
    rcx = v3613;

    // 0x1810a30e5: shr rcx, 0x3c
    rcx = t24;

    // 0x1810a30e9: mov rax, r14
    rax = v3613;

    // 0x1810a30ec: shr rax, 0x20
    rax = t25;

    // 0x1810a30f0: shr rax, cl
    rax = t26;

    // 0x1810a30f3: xor rax, r14
    rax = t27;

    // 0x1810a3100: mov r11, r12
    r11 = v3595;

    // 0x1810a3103: xor r11, r14
    r11 = t28;

    // 0x1810a3106: imul r11, r14
    r11 = t29;

    // 0x1810a310a: mov rcx, r11
    rcx = v3660;

    // 0x1810a310d: shr rcx, 0x3c
    rcx = t30;

    // 0x1810a3111: mov rdi, r11
    rdi = v3660;

    // 0x1810a3114: shr rdi, 0x20
    rdi = t31;

    // 0x1810a3118: shr rdi, cl
    rdi = t32;

    // 0x1810a311b: imul rax, r9
    rax = t33;

    // 0x1810a311f: xor rdi, r11
    rdi = t34;

    // 0x1810a3122: imul rdi, r14
    rdi = t35;

    // 0x1810a3126: xor rax, rdi
    rax = t36;

    // 0x1810a3135: xor rsi, rax
    rsi = t37;

    // 0x1810a313f: sete cl
    rcx = t38;

    // 0x1810a3142: mov r14d, ecx
    r14 = t39;

    // 0x1810a3155: mov r9, r12
    r9 = v3595;

    // 0x1810a3158: xor r9, rax
    r9 = t40;

    // 0x1810a315b: imul r9, rax
    r9 = t41;

    // 0x1810a315f: mov rcx, r9
    rcx = v3761;

    // 0x1810a3162: shr rcx, 0x3c
    rcx = t42;

    // 0x1810a3166: mov r11, r9
    r11 = v3761;

    // 0x1810a3169: shr r11, 0x20
    r11 = t43;

    // 0x1810a316d: shr r11, cl
    r11 = t44;

    // 0x1810a3170: xor r11, r9
    r11 = t45;

    // 0x1810a3173: imul r11, rax
    r11 = t46;

    // 0x1810a3177: xor r11, rdi
    r11 = t47;

    // 0x1810a318a: xor rcx, r11
    rcx = t48;

    // 0x1810a3194: sete al
    rax = t49;

    // 0x1810a31a8: mov r9, r12
    r9 = v3595;

    // 0x1810a31ab: xor r9, rsi
    r9 = t50;

    // 0x1810a31ae: imul r9, rsi
    r9 = t51;

    // 0x1810a31b2: mov rcx, r9
    rcx = v3870;

    // 0x1810a31b5: shr rcx, 0x3c
    rcx = t52;

    // 0x1810a31b9: mov r11, r9
    r11 = v3870;

    // 0x1810a31bc: shr r11, 0x20
    r11 = t53;

    // 0x1810a31c0: shr r11, cl
    r11 = t54;

    // 0x1810a31c3: xor r11, r9
    r11 = t55;

    // 0x1810a31c6: imul r11, rsi
    r11 = t56;

    // 0x1810a31ca: mov r9d, eax
    r9 = t57;

    // 0x1810a31cd: and r9d, r14d
    r9 = t58;

    // 0x1810a31d0: xor r11, rdi
    r11 = t59;

    // 0x1810a31df: xor rcx, r11
    rcx = t60;

    // 0x1810a31e9: sete al
    rax = t61;

    // 0x1810a31ec: mov esi, eax
    rsi = t62;

    // 0x1810a31f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1810a3212: and r9d, esi
    r9 = t63;

    // 0x1810a3215: imul r13, r9
    r13 = t64;

    // 0x1810a3219: mov r11, r9
    r11 = v3998;

    // 0x1810a321c: add rax, r13
    rax = t65;

    // 0x1810a321f: mov r13, qword ptr [rbp - 0x88]
    r13 = v2856;

    // 0x1810a3234: mov r14, qword ptr [rbp - 0x48]
    r14 = v2796;

    // 0x1810a323e: sub rsi, rax
    rsi = v4036;

    // 0x1810a324e: add rax, rdi
    rax = v3969;

    // 0x1810a3251: mov rbx, rdi
    rbx = v3969;

    // 0x1810a3259: mov edi, dword ptr [r9 + rax]
    rdi = t66;

    // 0x1810a3264: lea rax, [r10 + 0x10]
    rax = t67;

    // 0x1810a3272: and rax, rsi
    rax = t68;

    // 0x1810a3279: adc edx, 0
    rdx = t69;

    // 0x1810a327c: shl rdx, 0x23
    rdx = t70;

    // 0x1810a3280: or rdx, rax
    rdx = t71;

    // 0x1810a328a: mov rax, r9
    rax = v4132;

    // 0x1810a328d: sub rax, rdx
    rax = t72;

    // 0x1810a3290: imul rax, r11
    rax = t73;

    // 0x1810a3294: mov rsi, rbx
    rsi = v4070;

    // 0x1810a3297: sub rsi, rdx
    rsi = t74;

    // 0x1810a329a: add rdx, rax
    rdx = t75;

    // 0x1810a329d: sub rsi, rax
    rsi = t76;

    // 0x1810a32a0: mov rax, qword ptr [rbp - 0x60]
    rax = v2892;

    // 0x1810a32a4: imul rsi, rax
    rsi = v4166;

    // 0x1810a32bc: imul r8, r11
    r8 = t77;

    // 0x1810a32c0: sub r15, r8
    r15 = t78;

    // 0x1810a32c3: add r8, qword ptr [rbp - 0x30]
    r8 = t79;

    // 0x1810a32c7: imul r15, rax
    r15 = v4209;

    // 0x1810a32cb: mov rsi, rax
    rsi = v4174;

    // 0x1810a32ce: movdqu xmm1, xmmword ptr [r15 + r8]
    zmm1 = t80;

    // 0x1810a32de: mov rax, qword ptr [rbp - 0xb8]
    rax = v3093;

    // 0x1810a32e5: imul rax, rdx
    rax = t81;

    // 0x1810a32e9: lea rdx, [rax + r9]
    rdx = t82;

    // 0x1810a32ed: mov r15, r9
    r15 = v4132;

    // 0x1810a32f0: add rax, rbx
    rax = t83;

    // 0x1810a32f3: imul rdx, r11
    rdx = t84;

    // 0x1810a32f7: mov r9, r11
    r9 = v4009;

    // 0x1810a32fa: add r10, rdx
    r10 = t85;

    // 0x1810a32fd: sub rax, rdx
    rax = t86;

    // 0x1810a3300: imul rax, rsi
    rax = v4268;

    // 0x1810a330a: mov rax, qword ptr [rbp - 0x10]
    rax = v3119;

    // 0x1810a330e: mov rsi, rax
    rsi = v4299;

    // 0x1810a3334: mov r10, r14
    r10 = v4027;

    // 0x1810a3344: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x1810a336b: imul rax, r9
    rax = t87;

    // 0x1810a336f: mov r14, r9
    r14 = v4258;

    // 0x1810a3372: add rax, r11
    rax = t88;

    // 0x1810a3375: mov r9, r13
    r9 = v4019;

    // 0x1810a337c: sub rsi, rax
    rsi = v4394;

    // 0x1810a337f: add rax, rbx
    rax = v4070;

    // 0x1810a3382: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3137;

    // 0x1810a3386: sub rcx, rbx
    rcx = t89;

    // 0x1810a3396: mov r8, qword ptr [rbp - 0x40]
    r8 = v2826;

    // 0x1810a339e: mov rdi, qword ptr [rdi + rax]
    rdi = t90;

    // 0x1810a33c5: mov rsi, r15
    rsi = v4244;

    // 0x1810a33dc: imul rdx, r14
    rdx = t91;

    // 0x1810a33e0: mov r13, r14
    r13 = v4406;

    // 0x1810a33e3: sub r11, rcx
    r11 = v4377;

    // 0x1810a33e6: add r11, rdx
    r11 = t92;

    // 0x1810a33ed: mov r15, r9
    r15 = v4416;

    // 0x1810a33f0: add r11, rcx
    r11 = v4519;

    // 0x1810a33f3: mov rdx, rdi
    rdx = v4464;

    // 0x1810a33fa: add rdi, 0x14
    rdi = t93;

    // 0x1810a3408: and rdi, rcx
    rdi = t94;

    // 0x1810a340b: lea rcx, [r11 + rbp]
    rcx = v2782;

    // 0x1810a3433: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3124;

    // 0x1810a344c: shr rdx, 0x23
    rdx = t95;

    // 0x1810a3454: adc edx, 0
    rdx = t96;

    // 0x1810a3457: add rdi, rcx
    rdi = v4582;

    // 0x1810a3464: mov r11, qword ptr [rbp - 0x80]
    r11 = v3080;

    // 0x1810a3468: mov r9, r11
    r9 = v4683;

    // 0x1810a346b: xor r9, r8
    r9 = t97;

    // 0x1810a346e: imul r9, r8
    r9 = t98;

    // 0x1810a3472: mov rcx, r9
    rcx = v4694;

    // 0x1810a3475: shr rcx, 0x3c
    rcx = t99;

    // 0x1810a3479: mov r10, r9
    r10 = v4694;

    // 0x1810a347c: shr r10, 0x20
    r10 = t100;

    // 0x1810a3480: shr r10, cl
    r10 = t101;

    // 0x1810a3483: shl rdx, 0x23
    rdx = t102;

    // 0x1810a3487: add rdi, rdx
    rdi = t103;

    // 0x1810a348a: xor r10, r9
    r10 = t104;

    // 0x1810a348d: imul r10, r8
    r10 = t105;

    // 0x1810a349b: mov r8, r11
    r8 = v4683;

    // 0x1810a349e: mov r14, r11
    r14 = v4683;

    // 0x1810a34a1: xor r8, rdx
    r8 = t106;

    // 0x1810a34a4: imul r8, rdx
    r8 = t107;

    // 0x1810a34a8: mov rcx, r8
    rcx = v4762;

    // 0x1810a34ab: shr rcx, 0x3c
    rcx = t108;

    // 0x1810a34af: mov r9, r8
    r9 = v4762;

    // 0x1810a34b2: shr r9, 0x20
    r9 = t109;

    // 0x1810a34b6: shr r9, cl
    r9 = t110;

    // 0x1810a34b9: xor r9, r8
    r9 = t111;

    // 0x1810a34bc: imul r9, rdx
    r9 = t112;

    // 0x1810a34c0: xor r10, r9
    r10 = t113;

    // 0x1810a34cd: mov rbx, r14
    rbx = v4753;

    // 0x1810a34d0: xor rbx, r11
    rbx = t114;

    // 0x1810a34d3: imul rbx, r11
    rbx = t115;

    // 0x1810a34d7: mov rcx, rbx
    rcx = v4820;

    // 0x1810a34da: shr rcx, 0x3c
    rcx = t116;

    // 0x1810a34de: mov r8, rbx
    r8 = v4820;

    // 0x1810a34e1: shr r8, 0x20
    r8 = t117;

    // 0x1810a34e5: shr r8, cl
    r8 = t118;

    // 0x1810a34f2: add rdx, r10
    rdx = t119;

    // 0x1810a34f5: xor r8, rbx
    r8 = t120;

    // 0x1810a34f8: imul r8, r11
    r8 = t121;

    // 0x1810a34fc: xor r8, r9
    r8 = t122;

    // 0x1810a3509: mov r11, r14
    r11 = v4753;

    // 0x1810a350c: xor r11, r10
    r11 = t123;

    // 0x1810a350f: imul r11, r10
    r11 = t124;

    // 0x1810a3513: mov rcx, r11
    rcx = v4888;

    // 0x1810a3516: shr rcx, 0x3c
    rcx = t125;

    // 0x1810a351a: mov rbx, r11
    rbx = v4888;

    // 0x1810a351d: shr rbx, 0x20
    rbx = t126;

    // 0x1810a3521: shr rbx, cl
    rbx = t127;

    // 0x1810a352e: xor rcx, r8
    rcx = t128;

    // 0x1810a3531: xor rbx, r11
    rbx = t129;

    // 0x1810a3534: imul rbx, r10
    rbx = t130;

    // 0x1810a3538: xor rbx, r9
    rbx = t131;

    // 0x1810a3545: xor r8, rbx
    r8 = t132;

    // 0x1810a354c: add rdi, rsi
    rdi = v4639;

    // 0x1810a3555: or r8, rcx
    r8 = t133;

    // 0x1810a3558: sete bl
    rbx = t134;

    // 0x1810a3565: mov r10, r14
    r10 = v4753;

    // 0x1810a3568: xor r10, r8
    r10 = t135;

    // 0x1810a356b: imul r10, r8
    r10 = t136;

    // 0x1810a356f: mov rcx, r10
    rcx = v5003;

    // 0x1810a3572: shr rcx, 0x3c
    rcx = t137;

    // 0x1810a3576: mov r11, r10
    r11 = v5003;

    // 0x1810a3579: shr r11, 0x20
    r11 = t138;

    // 0x1810a357d: shr r11, cl
    r11 = t139;

    // 0x1810a3580: xor r11, r10
    r11 = t140;

    // 0x1810a3583: imul r11, r8
    r11 = t141;

    // 0x1810a3587: xor r11, r9
    r11 = t142;

    // 0x1810a359a: sete r8b
    r8 = t143;

    // 0x1810a359e: mov r11, r8
    r11 = v5067;

    // 0x1810a35ab: mov r10, rsi
    r10 = v4639;

    // 0x1810a35ae: xor r10, r8
    r10 = v5071;

    // 0x1810a35b5: mov rcx, r10
    rcx = v5082;

    // 0x1810a35bc: mov r9, r10
    r9 = v5082;

    // 0x1810a35c6: and r11d, ebx
    r11 = t144;

    // 0x1810a35c9: mov r14, r11
    r14 = v5112;

    // 0x1810a35e4: mov r11, rsi
    r11 = v4639;

    // 0x1810a35e7: xor r11, r10
    r11 = v5143;

    // 0x1810a35ee: mov rcx, r11
    rcx = v5154;

    // 0x1810a35f5: mov r8, r11
    r8 = v5154;

    // 0x1810a3613: mov r11, rsi
    r11 = v4639;

    // 0x1810a3616: xor r11, r10
    r11 = v5201;

    // 0x1810a361d: mov rcx, r11
    rcx = v5212;

    // 0x1810a3624: mov rbx, r11
    rbx = v5212;

    // 0x1810a363b: mov r8, rcx
    r8 = v5243;

    // 0x1810a3663: imul rdx, r14
    rdx = t145;

    // 0x1810a3669: mov r15, qword ptr [rbp - 0x48]
    r15 = v2796;

    // 0x1810a367a: sub r10, rdx
    r10 = t146;

    // 0x1810a3688: mov rcx, r8
    rcx = v5250;

    // 0x1810a369b: mov r11, rsi
    r11 = v4639;

    // 0x1810a369e: xor r11, r8
    r11 = v5354;

    // 0x1810a36a5: mov rcx, r11
    rcx = v5365;

    // 0x1810a36ac: mov r14, r11
    r14 = v5365;

    // 0x1810a36db: mov r11, rax
    r11 = v5446;

    // 0x1810a36e8: xor rsi, rax
    rsi = v5450;

    // 0x1810a36ef: mov rcx, rsi
    rcx = v5459;

    // 0x1810a36f6: mov r8, rsi
    r8 = v5459;

    // 0x1810a371b: add r10, rdx
    r10 = v5301;

    // 0x1810a371e: mov rax, r8
    rax = v5519;

    // 0x1810a3721: sub rax, r10
    rax = t147;

    // 0x1810a372e: add r8, rax
    r8 = t148;

    // 0x1810a3735: add r8, r10
    r8 = v5537;

    // 0x1810a3742: xor r12, rax
    r12 = t149;

    // 0x1810a3745: imul r12, rax
    r12 = t150;

    // 0x1810a3749: mov rcx, r12
    rcx = v5586;

    // 0x1810a374c: shr rcx, 0x3c
    rcx = t151;

    // 0x1810a3750: mov rdx, r12
    rdx = v5586;

    // 0x1810a3753: shr rdx, 0x20
    rdx = t152;

    // 0x1810a3757: shr rdx, cl
    rdx = t153;

    // 0x1810a375a: xor rdx, r12
    rdx = t154;

    // 0x1810a375d: imul rdx, rax
    rdx = t155;

    // 0x1810a3761: xor rdx, qword ptr [rbp - 0x28]
    rdx = t156;

    // 0x1810a3765: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2856;

    // 0x1810a377b: sub rdi, r8
    rdi = t157;

    // 0x1810a3790: lea rax, [r8 + rdi]
    rax = v5569;

    // 0x1810a3794: sub rdx, rax
    rdx = t158;

    // 0x1810a37a1: add rdi, rdx
    rdi = t159;

    // 0x1810a37a4: mov rdx, r13
    rdx = v4527;

    // 0x1810a37b8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2826;

    // 0x1810a37bf: neg rax
    rax = t160;

    // 0x1810a37c2: sub rax, rdi
    rax = v5746;

    // 0x1810a37cf: add rdx, rax
    rdx = t161;

    // 0x1810a37e4: sub rax, rdx
    rax = v5754;

    // 0x1810a37f1: add rbx, rax
    rbx = t162;

    // 0x1810a37f4: mov r13, qword ptr [rbp - 0x30]
    r13 = v4464;

    // 0x1810a37f8: mov esi, r13d
    rsi = t163;

    // 0x1810a37fb: neg esi
    rsi = t164;

    // 0x1810a3803: and esi, r11d
    rsi = t165;

    // 0x1810a3806: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4077;

    // 0x1810a380d: mov eax, ecx
    rax = t66;

    // 0x1810a380f: sub eax, r13d
    rax = t166;

    // 0x1810a3812: and eax, r11d
    rax = t167;

    // 0x1810a3815: mov r10d, ecx
    r10 = t66;

    // 0x1810a3818: mov r15, rcx
    r15 = v5842;

    // 0x1810a381b: shr r10d, 0xb
    r10 = t168;

    // 0x1810a381f: mov edx, r13d
    rdx = t169;

    // 0x1810a3822: shr edx, 0xb
    rdx = t170;

    // 0x1810a382b: seta r9b
    r9 = t171;

    // 0x1810a3833: setne cl
    rcx = t172;

    // 0x1810a3836: add r10d, r9d
    r10 = t173;

    // 0x1810a3839: mov edi, r10d
    rdi = t173;

    // 0x1810a383c: sub edi, edx
    rdi = t174;

    // 0x1810a383e: sub edi, ecx
    rdi = t175;

    // 0x1810a3840: mov r14d, edi
    r14 = t175;

    // 0x1810a3843: shl edi, 0xb
    rdi = t176;

    // 0x1810a3846: or edi, eax
    rdi = t177;

    // 0x1810a3848: and r14d, r11d
    r14 = t178;

    // 0x1810a384b: mov eax, r15d
    rax = t66;

    // 0x1810a384e: shr eax, 0x16
    rax = t179;

    // 0x1810a3851: mov esi, r13d
    rsi = t180;

    // 0x1810a3854: shr esi, 0x16
    rsi = t181;

    // 0x1810a3861: sete r15b
    r15 = t182;

    // 0x1810a3865: and r15d, r9d
    r15 = t183;

    // 0x1810a3868: add edx, ecx
    rdx = t184;

    // 0x1810a386a: neg edx
    rdx = t185;

    // 0x1810a386c: and edx, r11d
    rdx = t186;

    // 0x1810a3876: seta r9b
    r9 = t187;

    // 0x1810a387a: or r9d, r15d
    r9 = t188;

    // 0x1810a3885: setne r10b
    r10 = t189;

    // 0x1810a3889: sete r14b
    r14 = t190;

    // 0x1810a388d: and r14d, ecx
    r14 = t191;

    // 0x1810a3890: or r14d, r10d
    r14 = t192;

    // 0x1810a3893: add r14d, esi
    r14 = t193;

    // 0x1810a3896: add r9d, eax
    r9 = t194;

    // 0x1810a3899: sub r9d, r14d
    r9 = t195;

    // 0x1810a389c: shl r9d, 0x16
    r9 = t196;

    // 0x1810a38a0: and edi, 0x3fffff
    rdi = t197;

    // 0x1810a38a6: or edi, r9d
    rdi = t198;

    // 0x1810a38b3: add r9, rdi
    r9 = t199;

    // 0x1810a38b8: mov rcx, rdi
    rcx = v6155;

    // 0x1810a38bb: neg rcx
    rcx = t200;

    // 0x1810a38be: setne al
    rax = t201;

    // 0x1810a38c6: sub rdx, rdi
    rdx = t202;

    // 0x1810a38ce: seta sil
    rsi = t203;

    // 0x1810a38d7: setns r15b
    r15 = t204;

    // 0x1810a38e5: mov rdx, rdi
    rdx = v6155;

    // 0x1810a38e8: xor rdx, rax
    rdx = t205;

    // 0x1810a38eb: imul rdx, rax
    rdx = t206;

    // 0x1810a38ef: mov rcx, rdx
    rcx = v6246;

    // 0x1810a38f2: shr rcx, 0x3c
    rcx = t207;

    // 0x1810a38f6: mov r14, rdx
    r14 = v6246;

    // 0x1810a38f9: shr r14, 0x20
    r14 = t208;

    // 0x1810a38fd: shr r14, cl
    r14 = t209;

    // 0x1810a3900: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4591;

    // 0x1810a3904: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4618;

    // 0x1810a3908: mov r10, qword ptr [rbp - 0x68]
    r10 = v4957;

    // 0x1810a3910: xor r14, rdx
    r14 = t210;

    // 0x1810a3913: imul r14, rax
    r14 = t211;

    // 0x1810a3921: mov rdx, rdi
    rdx = v6155;

    // 0x1810a3924: mov r10, rdi
    r10 = v6155;

    // 0x1810a3927: xor rdx, rax
    rdx = t212;

    // 0x1810a392a: imul rdx, rax
    rdx = t213;

    // 0x1810a392e: mov rcx, rdx
    rcx = v6316;

    // 0x1810a3931: shr rcx, 0x3c
    rcx = t214;

    // 0x1810a3935: mov rsi, rdx
    rsi = v6316;

    // 0x1810a3938: shr rsi, 0x20
    rsi = t215;

    // 0x1810a393c: shr rsi, cl
    rsi = t216;

    // 0x1810a393f: xor rsi, rdx
    rsi = t217;

    // 0x1810a3942: imul rsi, rax
    rsi = t218;

    // 0x1810a3946: xor rsi, r14
    rsi = t219;

    // 0x1810a3953: xor rax, rsi
    rax = t220;

    // 0x1810a3967: xor rdi, rsi
    rdi = t221;

    // 0x1810a396a: imul rdi, rsi
    rdi = t222;

    // 0x1810a396e: mov rcx, rdi
    rcx = v6392;

    // 0x1810a3971: shr rcx, 0x3c
    rcx = t223;

    // 0x1810a3975: mov rdx, rdi
    rdx = v6392;

    // 0x1810a3978: shr rdx, 0x20
    rdx = t224;

    // 0x1810a397c: shr rdx, cl
    rdx = t225;

    // 0x1810a397f: xor rdx, rdi
    rdx = t226;

    // 0x1810a3982: imul rdx, rsi
    rdx = t227;

    // 0x1810a3986: xor rdx, r14
    rdx = t228;

    // 0x1810a3993: mov rdi, r10
    rdi = v6307;

    // 0x1810a3996: xor rdi, rsi
    rdi = t229;

    // 0x1810a3999: imul rdi, rsi
    rdi = t230;

    // 0x1810a399d: mov rcx, rdi
    rcx = v6450;

    // 0x1810a39a0: shr rcx, 0x3c
    rcx = t231;

    // 0x1810a39a4: mov r10, rdi
    r10 = v6450;

    // 0x1810a39a7: shr r10, 0x20
    r10 = t232;

    // 0x1810a39ab: shr r10, cl
    r10 = t233;

    // 0x1810a39b8: xor rcx, rdx
    rcx = t234;

    // 0x1810a39bb: or rcx, rax
    rcx = t235;

    // 0x1810a39be: xor r10, rdi
    r10 = t236;

    // 0x1810a39c1: imul r10, rsi
    r10 = t237;

    // 0x1810a39c5: xor r10, r14
    r10 = t238;

    // 0x1810a39d2: xor rax, r10
    rax = t239;

    // 0x1810a39d7: or rax, rcx
    rax = t240;

    // 0x1810a39da: setne dl
    rdx = t241;

    // 0x1810a39dd: and r15d, edx
    r15 = t242;

    // 0x1810a39e4: imul r9, r15
    r9 = t243;

    // 0x1810a39e8: add r9, 0x803f
    r9 = t244;

    // 0x1810a39ef: mov edi, r9d
    rdi = t245;

    // 0x1810a39f2: shr edi, 0xb
    rdi = t246;

    // 0x1810a39fb: lea r12d, [r9 + r10]
    r12 = t247;

    // 0x1810a39ff: mov edx, r12d
    rdx = t247;

    // 0x1810a3a02: and edx, r11d
    rdx = t248;

    // 0x1810a3a0a: setb al
    rax = t249;

    // 0x1810a3a0d: lea ecx, [rax + rdi]
    rcx = t250;

    // 0x1810a3a10: add ecx, 0x1f
    rcx = t251;

    // 0x1810a3a13: mov esi, ecx
    rsi = t251;

    // 0x1810a3a15: and esi, r11d
    rsi = t252;

    // 0x1810a3a1f: setb r13b
    r13 = t253;

    // 0x1810a3a23: lea r15d, [rax + rdi]
    r15 = t254;

    // 0x1810a3a31: sete r14b
    r14 = t255;

    // 0x1810a3a35: and r14d, eax
    r14 = t256;

    // 0x1810a3a38: or r14d, r13d
    r14 = t257;

    // 0x1810a3a3b: mov eax, r9d
    rax = t258;

    // 0x1810a3a3e: or eax, r10d
    rax = t259;

    // 0x1810a3a41: sub r12d, eax
    r12 = t260;

    // 0x1810a3a44: and r12d, r11d
    r12 = t261;

    // 0x1810a3a4e: seta r13b
    r13 = t262;

    // 0x1810a3a52: or edi, 0x1f
    rdi = t263;

    // 0x1810a3a55: lea edx, [rdi + r13]
    rdx = t264;

    // 0x1810a3a59: neg edx
    rdx = t265;

    // 0x1810a3a64: sete r12b
    r12 = t266;

    // 0x1810a3a68: and r12d, r13d
    r12 = t267;

    // 0x1810a3a6b: sub ecx, edi
    rcx = t268;

    // 0x1810a3a6d: sub ecx, r13d
    rcx = t269;

    // 0x1810a3a70: and ecx, r11d
    rcx = t270;

    // 0x1810a3a78: seta dl
    rdx = t271;

    // 0x1810a3a7b: or edx, r12d
    rdx = t272;

    // 0x1810a3a7e: sub eax, r9d
    rax = t273;

    // 0x1810a3a81: mov ecx, eax
    rcx = t273;

    // 0x1810a3a83: and ecx, r11d
    rcx = t274;

    // 0x1810a3a86: add eax, 0x241
    rax = t275;

    // 0x1810a3a8b: and eax, r11d
    rax = t276;

    // 0x1810a3a95: setb sil
    rsi = t277;

    // 0x1810a3a99: sub edi, r15d
    rdi = t278;

    // 0x1810a3aa1: setne al
    rax = t279;

    // 0x1810a3aa4: add edi, r13d
    rdi = t280;

    // 0x1810a3aa7: sub edi, eax
    rdi = t281;

    // 0x1810a3aa9: lea r10d, [rdi + rsi]
    r10 = t282;

    // 0x1810a3aad: and r10d, r11d
    r10 = t283;

    // 0x1810a3ab7: sete cl
    rcx = t284;

    // 0x1810a3aba: and ecx, esi
    rcx = t285;

    // 0x1810a3abc: and edi, r11d
    rdi = t286;

    // 0x1810a3ac8: sete sil
    rsi = t287;

    // 0x1810a3acc: setne r10b
    r10 = t288;

    // 0x1810a3ad0: and esi, eax
    rsi = t289;

    // 0x1810a3ad2: or r10d, esi
    r10 = t290;

    // 0x1810a3ad5: add r10d, r14d
    r10 = t291;

    // 0x1810a3ad8: add ecx, edx
    rcx = t292;

    // 0x1810a3ada: sub ecx, r10d
    rcx = t293;

    // 0x1810a3add: add r8, qword ptr [rbp - 0xc0]
    r8 = t294;

    // 0x1810a3ae4: add r8, qword ptr [rbp - 0xd8]
    r8 = v7036;

    // 0x1810a3aeb: add r8, qword ptr [rbp - 0xd0]
    r8 = v7044;

    // 0x1810a3af2: add r8, qword ptr [rbp - 0xc8]
    r8 = v7052;

    // 0x1810a3b03: add rax, r8
    rax = t295;

    // 0x1810a3b06: shr ecx, 9
    rcx = t296;

    // 0x1810a3b10: mov r10, rcx
    r10 = v7086;

    // 0x1810a3b17: add rax, rbx
    rax = v7070;

    // 0x1810a3b1e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5654;

    // 0x1810a3b22: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3002;

    // 0x1810a3b49: add rax, rbx
    rax = v7131;

    // 0x1810a3b4c: sub rsi, rbx
    rsi = t297;

    // 0x1810a3b4f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3137;

    // 0x1810a3b53: lea rdx, [rsi + rcx]
    rdx = t298;

    // 0x1810a3b5c: add rax, rdx
    rax = v7149;

    // 0x1810a3b5f: sub rsi, rdx
    rsi = v7157;

    // 0x1810a3b62: mov edx, r9d
    rdx = t299;

    // 0x1810a3b6a: mov r8, rdx
    r8 = v7190;

    // 0x1810a3b6d: or r8, rdi
    r8 = t300;

    // 0x1810a3b70: add rdi, rdx
    rdi = t301;

    // 0x1810a3b73: neg r8
    r8 = t302;

    // 0x1810a3b7c: seta r9b
    r9 = t303;

    // 0x1810a3b80: add r8, rdx
    r8 = t304;

    // 0x1810a3b83: add r8, 0xffc0
    r8 = t305;

    // 0x1810a3b8d: sbb r9d, 0
    r9 = t306;

    // 0x1810a3b9b: and rdx, r8
    rdx = t307;

    // 0x1810a3b9e: shl r9, 0x26
    r9 = t308;

    // 0x1810a3ba2: or rdx, r9
    rdx = t309;

    // 0x1810a3baf: imul rdi, rdx
    rdi = t310;

    // 0x1810a3bb3: add rdi, rsi
    rdi = t311;

    // 0x1810a3bb6: add rdx, rsi
    rdx = t312;

    // 0x1810a3bbe: add rax, rdi
    rax = v7173;

    // 0x1810a3bc1: sub rdx, rdi
    rdx = v7306;

    // 0x1810a3bc8: add rdx, rax
    rdx = v7318;

    // 0x1810a3bd9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3041;

    // 0x1810a3be0: imul r10, rdi
    r10 = t313;

    // 0x1810a3be4: mov rax, r10
    rax = v7352;

    // 0x1810a3be7: or rax, rbx
    rax = t314;

    // 0x1810a3bea: lea r11, [r10 + rbx]
    r11 = t315;

    // 0x1810a3bee: mov r8, r11
    r8 = v7365;

    // 0x1810a3bf1: sub r11, rax
    r11 = t316;

    // 0x1810a3bf4: mov rsi, r11
    rsi = v7369;

    // 0x1810a3bf7: lea r9d, [r10 + 1]
    r9 = t317;

    // 0x1810a3bfb: lea rax, [r9 + r11]
    rax = t318;

    // 0x1810a3bff: and r11d, r9d
    r11 = t319;

    // 0x1810a3c02: mov r9, rax
    r9 = v7382;

    // 0x1810a3c05: sub rax, r11
    rax = t320;

    // 0x1810a3c12: mov r12, rbx
    r12 = v7131;

    // 0x1810a3c15: and r12, r14
    r12 = t321;

    // 0x1810a3c18: and r8, r14
    r8 = t322;

    // 0x1810a3c1b: and rsi, r14
    rsi = t323;

    // 0x1810a3c1e: and r9, r14
    r9 = t324;

    // 0x1810a3c21: shr rbx, 0x24
    rbx = t325;

    // 0x1810a3c25: mov r11, r10
    r11 = v7352;

    // 0x1810a3c28: shr r11, 0x24
    r11 = t326;

    // 0x1810a3c2c: mov r13d, r11d
    r13 = t327;

    // 0x1810a3c2f: or r13d, ebx
    r13 = t328;

    // 0x1810a3c37: seta cl
    rcx = t329;

    // 0x1810a3c40: seta r12b
    r12 = t330;

    // 0x1810a3c44: and rax, r14
    rax = t331;

    // 0x1810a3c4a: adc r12d, r13d
    r12 = t332;

    // 0x1810a3c4d: add r11d, ebx
    r11 = t333;

    // 0x1810a3c53: adc r11d, ecx
    r11 = t334;

    // 0x1810a3c56: sub r11d, r12d
    r11 = t335;

    // 0x1810a3c59: shl r11, 0x24
    r11 = t336;

    // 0x1810a3c5d: or r11, rax
    r11 = t337;

    // 0x1810a3c60: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5428;

    // 0x1810a3c6e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3028;

    // 0x1810a3c72: sub rbx, r11
    rbx = t338;

    // 0x1810a3c75: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2796;

    // 0x1810a3c80: mov r8b, byte ptr [rbp - 1]
    r8 = t339;

    // 0x1810a3c96: mov rax, qword ptr [rbp - 0x18]
    rax = v5654;

    // 0x1810a3ca0: mov rcx, r8
    rcx = v7643;

    // 0x1810a3ca3: imul rcx, rbx
    rcx = v7579;

    // 0x1810a3ca7: lea r14, [rcx + r11]
    r14 = t340;

    // 0x1810a3cab: mov r9, qword ptr [rbp - 0x30]
    r9 = v4464;

    // 0x1810a3caf: sub r9, r14
    r9 = t341;

    // 0x1810a3cb2: mov r13, qword ptr [rbp - 0x20]
    r13 = v5704;

    // 0x1810a3cba: sub rbx, rcx
    rbx = t342;

    // 0x1810a3cbd: sub rbx, r9
    rbx = v7669;

    // 0x1810a3cc0: mov rax, rbx
    rax = v7677;

    // 0x1810a3cdd: mov r12, r15
    r12 = v7698;

    // 0x1810a3ce0: sub r12, r11
    r12 = t343;

    // 0x1810a3ce3: sub r12, rcx
    r12 = t344;

    // 0x1810a3ce6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5772;

    // 0x1810a3cee: sub r12, rax
    r12 = v7716;

    // 0x1810a3cf1: sub r12, r9
    r12 = v7730;

    // 0x1810a3cf4: add r9, r14
    r9 = v7651;

    // 0x1810a3cf7: add r9, rax
    r9 = v7746;

    // 0x1810a3cfa: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7086;

    // 0x1810a3d02: add r9, r12
    r9 = v7754;

    // 0x1810a3d05: mov r14, r8
    r14 = v7643;

    // 0x1810a3d08: mov rax, rdi
    rax = v7350;

    // 0x1810a3d0b: imul r14, rdi
    r14 = v7350;

    // 0x1810a3d19: mov r11, r14
    r11 = v7780;

    // 0x1810a3d1c: imul r11, rcx
    r11 = t345;

    // 0x1810a3d20: add r11, r10
    r11 = t346;

    // 0x1810a3d2d: imul r14, rdi
    r14 = t347;

    // 0x1810a3d35: imul rdi, rax
    rdi = t348;

    // 0x1810a3d39: imul rax, rcx
    rax = t349;

    // 0x1810a3d3d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3106;

    // 0x1810a3d44: lea r10, [rdi + rcx]
    r10 = t350;

    // 0x1810a3d48: add r10, r14
    r10 = t351;

    // 0x1810a3d4f: add rdi, r15
    rdi = t352;

    // 0x1810a3d52: add rdi, r14
    rdi = t353;

    // 0x1810a3d55: sub r14, r10
    r14 = v7802;

    // 0x1810a3d58: add r14, rax
    r14 = t354;

    // 0x1810a3d5b: mov r12, rsi
    r12 = v7724;

    // 0x1810a3d62: sub rdi, r14
    rdi = v7840;

    // 0x1810a3d65: sub rdi, r10
    rdi = v7870;

    // 0x1810a3d68: add r10, r11
    r10 = v7792;

    // 0x1810a3d6b: add r10, r14
    r10 = v7886;

    // 0x1810a3d6e: mov rsi, rbx
    rsi = v7762;

    // 0x1810a3d75: add r10, rdi
    r10 = v7894;

    // 0x1810a3d82: mov r14, qword ptr [rbp - 0x98]
    r14 = v6155;

    // 0x1810a3d89: imul rcx, r14
    rcx = t355;

    // 0x1810a3d8d: mov rax, qword ptr [rbp - 0x130]
    rax = v3054;

    // 0x1810a3d94: sub rcx, rax
    rcx = v7920;

    // 0x1810a3d9b: mov rbx, r12
    rbx = v7864;

    // 0x1810a3d9e: sub r14, rax
    r14 = v7918;

    // 0x1810a3da1: sub r14, rcx
    r14 = v7940;

    // 0x1810a3da8: add r14, rcx
    r14 = v7934;

    // 0x1810a3dab: add r14, rax
    r14 = v7924;

    // 0x1810a3db8: imul r11, qword ptr [rbp - 0x80]
    r11 = t356;

    // 0x1810a3dbd: mov rcx, r11
    rcx = v7978;

    // 0x1810a3dc0: mov rax, qword ptr [rbp - 0x78]
    rax = v3067;

    // 0x1810a3dc4: sub rcx, rax
    rcx = t357;

    // 0x1810a3dc7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5654;

    // 0x1810a3dd9: imul r12, rax
    r12 = t358;

    // 0x1810a3ddd: sub r12, rcx
    r12 = v8002;

    // 0x1810a3de4: add r12, rcx
    r12 = v7996;

    // 0x1810a3de7: add rax, r12
    rax = v7984;

    // 0x1810a3ded: or rsi, rbx
    rsi = v7938;

    // 0x1810a3df8: add r12, rax
    r12 = v8026;

    // 0x1810a3dfb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3937;

    // 0x1810a3e02: or rcx, qword ptr [rbp - 0x128]
    rcx = t359;

    // 0x1810a3e0c: mov al, byte ptr [rbp - 0x70]
    rax = t360;

    // 0x1810a3e0f: or al, bl
    rax = t361;

    // 0x1810a3e11: or rcx, qword ptr [rbp - 0x120]
    rcx = t362;

    // 0x1810a3e18: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2792;

    // 0x1810a3e1f: mov r13, qword ptr [rbp - 0x50]
    r13 = v7110;

    // 0x1810a3e43: mov r12, rcx
    r12 = v8099;

    // 0x1810a3e46: setne cl
    rcx = t363;

    // 0x1810a3e53: imul rdx, qword ptr [rbp - 0x80]
    rdx = t364;

    // 0x1810a3e58: or cl, bl
    rcx = t365;

    // 0x1810a3e5a: and cl, al
    rcx = t366;

    // 0x1810a3e5c: movzx ecx, cl
    rcx = t367;

    // 0x1810a3e5f: or rcx, rsi
    rcx = v8195;

    // 0x1810a3e62: imul rdx, rcx
    rdx = t368;

    // 0x1810a3e66: add rdx, r11
    rdx = t369;

    // 0x1810a3e71: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5704;

    // 0x1810a3e75: mov rcx, rbx
    rcx = v8227;

    // 0x1810a3e78: or rcx, rdi
    rcx = v7994;

    // 0x1810a3e7b: mov r13, rdi
    r13 = v7994;

    // 0x1810a3e7e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3093;

    // 0x1810a3eb6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6155;

    // 0x1810a3ebd: sub rsi, rcx
    rsi = t370;

    // 0x1810a3eca: add rdx, rsi
    rdx = t371;

    // 0x1810a3ecd: imul rdx, qword ptr [rbp - 0x68]
    rdx = t372;

    // 0x1810a3ed2: lea rsi, [rdx + rcx]
    rsi = t373;

    // 0x1810a3ee0: imul r9, rsi
    r9 = t374;

    // 0x1810a3ee4: add rax, r10
    rax = v8240;

    // 0x1810a3ee7: sub rdi, r10
    rdi = t375;

    // 0x1810a3ef4: add rsi, rdi
    rsi = t376;

    // 0x1810a3ef7: add rsi, r9
    rsi = t377;

    // 0x1810a3efa: add rdi, rcx
    rdi = t378;

    // 0x1810a3efd: add rdi, rdx
    rdi = t379;

    // 0x1810a3f00: mov r14, qword ptr [rbp - 0x28]
    r14 = v5772;

    // 0x1810a3f08: add rax, rsi
    rax = v8306;

    // 0x1810a3f0b: sub rdi, rsi
    rdi = v8348;

    // 0x1810a3f18: add r9, rdi
    r9 = t380;

    // 0x1810a3f1b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7086;

    // 0x1810a3f23: add r9, rax
    r9 = v8362;

    // 0x1810a3f26: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3137;

    // 0x1810a3f2a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3106;

    // 0x1810a3f31: sub rdx, rcx
    rdx = t381;

    // 0x1810a3f34: or r8, r14
    r8 = v7643;

    // 0x1810a3f37: or r8, rbx
    r8 = v8414;

    // 0x1810a3f3a: imul r8, rdx
    r8 = v8406;

    // 0x1810a3f3e: mov r10, r15
    r10 = v7698;

    // 0x1810a3f41: sub r10, rcx
    r10 = t382;

    // 0x1810a3f44: add rcx, r8
    rcx = t383;

    // 0x1810a3f47: sub r10, r8
    r10 = t384;

    // 0x1810a3f4e: add r10, rcx
    r10 = v8442;

    // 0x1810a3f5b: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t385;

    // 0x1810a3f63: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5490;

    // 0x1810a3f67: or rdx, qword ptr [rbp - 0x60]
    rdx = v5326;

    // 0x1810a3f6f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3124;

    // 0x1810a3f99: mov rdx, rax
    rdx = v8517;

    // 0x1810a3f9c: sub rdx, rsi
    rdx = v8521;

    // 0x1810a3f9f: add rdx, rcx
    rdx = v8472;

    // 0x1810a3fb0: sub r15, rsi
    r15 = v7698;

    // 0x1810a3fb3: add rdi, rsi
    rdi = v8496;

    // 0x1810a3fba: sub r15, rdx
    r15 = v8545;

    // 0x1810a3fbd: add r15, rax
    r15 = v8565;

    // 0x1810a3fc0: mov rcx, rax
    rcx = v8517;

    // 0x1810a3fc3: sub rcx, rdx
    rcx = v8581;

    // 0x1810a3fc6: add rdi, rdx
    rdi = v8561;

    // 0x1810a3fc9: add r8, rcx
    r8 = v8583;

    // 0x1810a3fd0: sub rcx, r8
    rcx = v8583;

    // 0x1810a3fd3: sub r15, r8
    r15 = v8573;

    // 0x1810a3fd6: add rdi, r8
    rdi = v8607;

    // 0x1810a3fdd: sub r15, rcx
    r15 = v8619;

    // 0x1810a3fe0: add rdi, rcx
    rdi = v8635;

    // 0x1810a3fe7: add rdi, r15
    rdi = v8655;

    // 0x1810a3fea: movq rax, xmm1
    rax = t386;

    // 0x1810a3ff9: imul rcx, rax
    rcx = t387;

    // 0x1810a4007: mul r8
    rax = t388;
    rdx = t389;

    // 0x1810a400a: add rdx, rcx
    rdx = t390;

    // 0x1810a400d: pshufd xmm1, xmm1, 0xee
    zmm1 = t391;

    // 0x1810a4012: movq r11, xmm1
    r11 = t392;

    // 0x1810a4017: imul r11, r8
    r11 = t393;

    // 0x1810a401b: add r11, rdx
    r11 = t394;

    // 0x1810a401e: mov r8, qword ptr [rbp - 0x148]
    r8 = v3163;

    // 0x1810a4025: sub rax, r8
    rax = v8677;

    // 0x1810a4028: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3150;

    // 0x1810a402f: sbb r11, rbx
    r11 = t395;

    // 0x1810a4032: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2796;

    // 0x1810a4038: mov r15, qword ptr [rbp - 0x88]
    r15 = v2856;

    // 0x1810a404a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2826;

    // 0x1810a4050: mov r13, rdx
    r13 = v8727;

    // 0x1810a4053: mov rdx, rax
    rdx = v8744;

    // 0x1810a4056: add rdx, r8
    rdx = v8707;

    // 0x1810a4059: mov rcx, r8
    rcx = v8707;

    // 0x1810a405c: mov r8, r11
    r8 = v8740;

    // 0x1810a406a: movq r14, xmm0
    r14 = t396;

    // 0x1810a406f: sub r14, rcx
    r14 = v8792;

    // 0x1810a4072: pshufd xmm0, xmm0, 0xee
    zmm0 = t397;

    // 0x1810a4077: movq rcx, xmm0
    rcx = t398;

    // 0x1810a407c: sbb rcx, rbx
    rcx = t399;

    // 0x1810a4082: mov rbx, rax
    rbx = v8744;

    // 0x1810a4088: sbb r9, r11
    r9 = v8815;

    // 0x1810a4093: sub r14, rax
    r14 = v8794;

    // 0x1810a4096: sbb rcx, r11
    rcx = t400;

    // 0x1810a4099: mov eax, dword ptr [rbp - 0x90]
    rax = t401;

    // 0x1810a40a2: mov r10, qword ptr [rbp - 0x140]
    r10 = v3846;

    // 0x1810a40a9: and r10d, dword ptr [rbp - 0x8c]
    r10 = t402;

    // 0x1810a40bb: add rdx, r14
    rdx = v8898;

    // 0x1810a40c9: sub rbx, r14
    rbx = v8824;

    // 0x1810a40cc: sbb r9, rcx
    r9 = v8832;

    // 0x1810a40cf: mov rax, rsi
    rax = v8750;

    // 0x1810a40d2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7086;

    // 0x1810a40e0: add rbx, rdx
    rbx = v8902;

    // 0x1810a40f6: mov rax, qword ptr [rbp - 0x158]
    rax = v3176;

    // 0x1810a40fd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4464;

    // 0x1810a4101: sub rcx, rax
    rcx = v9004;

    // 0x1810a4109: add rcx, rax
    rcx = v9002;

    // 0x1810a412b: mov r8, qword ptr [rbp - 0x160]
    r8 = v3015;

    // 0x1810a4138: mov r14, qword ptr [rbp - 0x38]
    r14 = v8478;

    // 0x1810a4140: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2989;

    // 0x1810a4147: mov rdx, r10
    rdx = v9072;

    // 0x1810a414a: sub rdx, rcx
    rdx = v9074;

    // 0x1810a415a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5654;

    // 0x1810a4162: add rax, rcx
    rax = v9068;

    // 0x1810a4172: mov rdx, r8
    rdx = v9048;

    // 0x1810a4175: sub rdx, rax
    rdx = v9117;

    // 0x1810a4185: sub rcx, rax
    rcx = v9135;

    // 0x1810a4188: mov r13, qword ptr [rbp - 0x28]
    r13 = v5772;

    // 0x1810a4190: sub rdx, rcx
    rdx = v9127;

    // 0x1810a41a0: add rcx, rax
    rcx = v9100;

    // 0x1810a41ad: add rax, rcx
    rax = v9177;

    // 0x1810a41b4: mov rbx, rsi
    rbx = v8947;

    // 0x1810a41b7: add rax, rdi
    rax = v9179;

    // 0x1810a41cc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5112;

    // 0x1810a41d3: imul rax, rsi
    rax = t403;

    // 0x1810a41d7: add rax, r8
    rax = t404;

    // 0x1810a41f1: sub rcx, rdi
    rcx = v9228;

    // 0x1810a421a: sub r10, rdi
    r10 = v9072;

    // 0x1810a421d: sub r10, r8
    r10 = v9278;

    // 0x1810a4231: sub rcx, r8
    rcx = v9238;

    // 0x1810a4234: sub rcx, r11
    rcx = v9308;

    // 0x1810a4241: add r8, rdi
    r8 = v9234;

    // 0x1810a4244: add r8, r11
    r8 = v9304;

    // 0x1810a4251: add rdx, r8
    rdx = v9356;

    // 0x1810a4258: add rdx, rcx
    rdx = v9358;

    // 0x1810a4287: imul rcx, rsi
    rcx = t405;

    // 0x1810a4295: add rdx, rcx
    rdx = t406;

    // 0x1810a429c: sub rcx, rdx
    rcx = v9415;

    // 0x1810a42a9: add rsi, rcx
    rsi = t407;

    // 0x1810a42b0: sub rcx, rsi
    rcx = v9433;

    // 0x1810a42bd: add rdi, rcx
    rdi = t408;

    // 0x1810a42c5: sub rcx, rdi
    rcx = v9455;

    // 0x1810a42d2: add r8, rcx
    r8 = t409;

    // 0x1810a42d9: sub rcx, r8
    rcx = v9477;

    // 0x1810a42e6: add r9, rcx
    r9 = t410;

    // 0x1810a42ed: add rax, rdx
    rax = v9220;

    // 0x1810a42f0: add rax, rsi
    rax = v9521;

    // 0x1810a42f3: add rax, rdi
    rax = v9529;

    // 0x1810a42f6: add rax, r8
    rax = v9537;

    // 0x1810a42f9: add rax, r9
    rax = v9545;

    // 0x1810a42fc: add rax, qword ptr [rbp - 0x50]
    rax = t411;

    // 0x1810a430a: add rcx, rax
    rcx = t412;

    // 0x1810a4314: pop rbp
    rbp = v2057;

    // 0x180d7db6b: mov rbp, rsp
    rbp = v9592;

    // 0x180d7db75: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d7db81: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v9270;

    // 0x180d7dba0: mov rdx, rax
    rdx = v9646;

    // 0x180d7dbd9: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v8064;

    // 0x180d7dc24: add rcx, r8
    rcx = v9638;

    // 0x180d7dc31: imul r8, rdx
    r8 = t413;

    // 0x180d7dc35: add r8, qword ptr [r12 + 0xb8]
    r8 = t414;

    // 0x180d7dc62: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8462;

    // 0x180d7dc6a: add rdx, r8
    rdx = t415;

    // 0x180d7dc74: add r8, qword ptr [r12 + 0x178]
    r8 = t416;

    // 0x180d7dc83: mov rdx, qword ptr [r12]
    rdx = v8101;

    // 0x180d7dc8e: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180d7dc97: mov rdx, qword ptr [r12 + 0x38]
    rdx = v7338;

    // 0x180d7dca0: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7768;

    // 0x180d7dca9: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7908;

    // 0x180d7dcb8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180d7dcc0: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v8394;

    // 0x180d7dcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180d7dce6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8659;

    // 0x180d7dcf5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9193;

    // 0x180d7dd04: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9370;

    // 0x180d7dd40: mov rcx, rax
    rcx = v10033;

    // 0x180d7dd5a: add r8, r11
    r8 = v10065;

    // 0x180d7dd6a: mov rcx, rax
    rcx = v10033;

    // 0x180d7dd84: add rdx, r11
    rdx = v10114;

    // 0x180d7dd98: mov rcx, rax
    rcx = v10033;

    // 0x180d7ddb4: mov rdx, r15
    rdx = v10022;

    // 0x180d7de16: sub rbx, r14
    rbx = v10317;

    // 0x180d7de29: add r9, r14
    r9 = v10343;

    // 0x180d7de30: add r9, rcx
    r9 = v10351;

    // 0x180d7de5b: add rdx, rcx
    rdx = v10413;

    // 0x180d7de6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9899;

    // 0x180d7de70: mov r10, rsi
    r10 = v10442;

    // 0x180d7de73: xor r10, rdx
    r10 = t417;

    // 0x180d7de76: imul r10, rdx
    r10 = t418;

    // 0x180d7de7a: mov rcx, r10
    rcx = v10453;

    // 0x180d7de7d: shr rcx, 0x3c
    rcx = t419;

    // 0x180d7de81: mov rax, r10
    rax = v10453;

    // 0x180d7de84: shr rax, 0x20
    rax = t420;

    // 0x180d7de88: shr rax, cl
    rax = t421;

    // 0x180d7de95: mov r14, rsi
    r14 = v10442;

    // 0x180d7de98: mov r9, rsi
    r9 = v10442;

    // 0x180d7de9b: xor r14, rbx
    r14 = t422;

    // 0x180d7de9e: imul r14, rbx
    r14 = t423;

    // 0x180d7dea2: mov rcx, r14
    rcx = v10495;

    // 0x180d7dea5: shr rcx, 0x3c
    rcx = t424;

    // 0x180d7dea9: mov rsi, r14
    rsi = v10495;

    // 0x180d7deac: shr rsi, 0x20
    rsi = t425;

    // 0x180d7deb0: shr rsi, cl
    rsi = t426;

    // 0x180d7deb3: xor rax, r10
    rax = t427;

    // 0x180d7deb6: imul rax, rdx
    rax = t428;

    // 0x180d7deba: mov rdx, rax
    rdx = v10531;

    // 0x180d7debd: xor rsi, r14
    rsi = t429;

    // 0x180d7dec0: imul rsi, rbx
    rsi = t430;

    // 0x180d7dece: mov rbx, r9
    rbx = v10486;

    // 0x180d7ded1: xor rbx, r10
    rbx = t431;

    // 0x180d7ded4: imul rbx, r10
    rbx = t432;

    // 0x180d7ded8: mov rcx, rbx
    rcx = v10559;

    // 0x180d7dedb: shr rcx, 0x3c
    rcx = t433;

    // 0x180d7dedf: mov rax, rbx
    rax = v10559;

    // 0x180d7dee2: shr rax, 0x20
    rax = t434;

    // 0x180d7dee6: shr rax, cl
    rax = t435;

    // 0x180d7dee9: xor rax, rbx
    rax = t436;

    // 0x180d7deec: imul rax, r10
    rax = t437;

    // 0x180d7def0: xor rax, rsi
    rax = t438;

    // 0x180d7defd: mov rbx, r9
    rbx = v10486;

    // 0x180d7df00: xor rbx, r10
    rbx = t439;

    // 0x180d7df03: imul rbx, r10
    rbx = t440;

    // 0x180d7df07: mov rcx, rbx
    rcx = v10617;

    // 0x180d7df0a: shr rcx, 0x3c
    rcx = t441;

    // 0x180d7df0e: mov r14, rbx
    r14 = v10617;

    // 0x180d7df11: shr r14, 0x20
    r14 = t442;

    // 0x180d7df15: shr r14, cl
    r14 = t443;

    // 0x180d7df22: xor rcx, rax
    rcx = t444;

    // 0x180d7df25: xor r14, rbx
    r14 = t445;

    // 0x180d7df28: imul r14, r10
    r14 = t446;

    // 0x180d7df2c: xor r14, rsi
    r14 = t447;

    // 0x180d7df39: xor r10, r14
    r10 = t448;

    // 0x180d7df3c: xor rdx, rsi
    rdx = t449;

    // 0x180d7df50: add rax, rdx
    rax = t450;

    // 0x180d7df55: or r10, rcx
    r10 = t451;

    // 0x180d7df58: sete bl
    rbx = t452;

    // 0x180d7df65: mov r14, r9
    r14 = v10486;

    // 0x180d7df68: xor r14, r10
    r14 = t453;

    // 0x180d7df6b: imul r14, r10
    r14 = t454;

    // 0x180d7df6f: mov rcx, r14
    rcx = v10737;

    // 0x180d7df72: shr rcx, 0x3c
    rcx = t455;

    // 0x180d7df7d: mov r12, r14
    r12 = v10737;

    // 0x180d7df80: shr r12, 0x20
    r12 = t456;

    // 0x180d7df84: shr r12, cl
    r12 = t457;

    // 0x180d7df87: xor r12, r14
    r12 = t458;

    // 0x180d7df8a: imul r12, r10
    r12 = t459;

    // 0x180d7df8e: xor r12, rsi
    r12 = t460;

    // 0x180d7dfa0: sete dl
    rdx = t461;

    // 0x180d7dfad: mov r14, r15
    r14 = v10022;

    // 0x180d7dfb0: xor r14, rsi
    r14 = v10814;

    // 0x180d7dfb7: mov rcx, r14
    rcx = v10825;

    // 0x180d7dfbe: mov r10, r14
    r10 = v10825;

    // 0x180d7dfc8: and edx, ebx
    rdx = t462;

    // 0x180d7dfdf: mov r14, r15
    r14 = v10022;

    // 0x180d7dfe2: xor r14, rbx
    r14 = v10884;

    // 0x180d7dfe9: mov rcx, r14
    rcx = v10895;

    // 0x180d7dff0: mov rsi, r14
    rsi = v10895;

    // 0x180d7e00e: mov r14, r15
    r14 = v10022;

    // 0x180d7e011: xor r14, rbx
    r14 = v10942;

    // 0x180d7e018: mov rcx, r14
    rcx = v10953;

    // 0x180d7e01f: mov r12, r14
    r12 = v10953;

    // 0x180d7e04d: imul rax, rdx
    rax = t463;

    // 0x180d7e05d: mov r9, r13
    r9 = v9627;

    // 0x180d7e077: sub r10, rax
    r10 = t464;

    // 0x180d7e07a: imul r10, rdx
    r10 = v11070;

    // 0x180d7e08e: mov r13, r15
    r13 = v10022;

    // 0x180d7e098: xor r13, r14
    r13 = v11091;

    // 0x180d7e09f: mov rcx, r13
    rcx = v11113;

    // 0x180d7e0a6: mov r12, r13
    r12 = v11113;

    // 0x180d7e0d8: mov rdi, rdx
    rdi = v11183;

    // 0x180d7e0e9: mov rbx, r15
    rbx = v10022;

    // 0x180d7e0ec: xor rbx, rdx
    rbx = v11203;

    // 0x180d7e0f3: mov rcx, rbx
    rcx = v11214;

    // 0x180d7e0fa: mov r14, rbx
    r14 = v11214;

    // 0x180d7e115: add r10, rax
    r10 = t465;

    // 0x180d7e118: mov rax, r14
    rax = v11254;

    // 0x180d7e11b: sub rax, r10
    rax = t466;

    // 0x180d7e128: add r14, rax
    r14 = t467;

    // 0x180d7e12f: add r14, r10
    r14 = v11272;

    // 0x180d7e13c: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9968;

    // 0x180d7e151: mov rsi, rcx
    rsi = v11316;

    // 0x180d7e154: mov rdi, rcx
    rdi = v11316;

    // 0x180d7e157: xor rsi, rax
    rsi = v11320;

    // 0x180d7e15e: mov rcx, rsi
    rcx = v11333;

    // 0x180d7e165: mov rdx, rsi
    rdx = v11333;

    // 0x180d7e17c: mov rbx, rdi
    rbx = v11324;

    // 0x180d7e17f: xor rbx, r10
    rbx = v11369;

    // 0x180d7e186: mov rcx, rbx
    rcx = v11380;

    // 0x180d7e18d: mov rsi, rbx
    rsi = v11380;

    // 0x180d7e1af: mov r10, rdi
    r10 = v11324;

    // 0x180d7e1b2: xor r10, rax
    r10 = v11431;

    // 0x180d7e1b9: mov rcx, r10
    rcx = v11442;

    // 0x180d7e1c0: mov rbx, r10
    rbx = v11442;

    // 0x180d7e1d7: mov rsi, rcx
    rsi = v11473;

    // 0x180d7e213: sub r11, r14
    r11 = t468;

    // 0x180d7e224: mov rcx, rsi
    rcx = v11480;

    // 0x180d7e237: mov r10, rdi
    r10 = v11324;

    // 0x180d7e23a: mov rax, rdi
    rax = v11324;

    // 0x180d7e244: xor r10, rsi
    r10 = v11580;

    // 0x180d7e24b: mov rcx, r10
    rcx = v11604;

    // 0x180d7e252: mov r12, r10
    r12 = v11604;

    // 0x180d7e266: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10189;

    // 0x180d7e2b3: mov rdi, rax
    rdi = v11584;

    // 0x180d7e2b6: xor rdi, rsi
    rdi = v11717;

    // 0x180d7e2bd: mov rcx, rdi
    rcx = v11728;

    // 0x180d7e2c4: mov r8, rdi
    r8 = v11728;

    // 0x180d7e2df: mov rcx, r8
    rcx = v11768;

    // 0x180d7e2e2: sub rcx, r14
    rcx = t469;

    // 0x180d7e2e5: sub rcx, r11
    rcx = v11788;

    // 0x180d7e2f6: add r9, rcx
    r9 = t470;

    // 0x180d7e303: mov r10, r13
    r10 = v11314;

    // 0x180d7e306: xor r10, rsi
    r10 = v11825;

    // 0x180d7e30d: mov rcx, r10
    rcx = v11836;

    // 0x180d7e314: mov rdx, r10
    rdx = v11836;

    // 0x180d7e328: mov r12, r13
    r12 = v11314;

    // 0x180d7e32b: xor r12, rbx
    r12 = v11865;

    // 0x180d7e332: mov rcx, r12
    rcx = v11876;

    // 0x180d7e339: mov r8, r12
    r8 = v11876;

    // 0x180d7e340: shr r8, cl
    r8 = v11891;

    // 0x180d7e36b: mov r10, r13
    r10 = v11314;

    // 0x180d7e36e: xor r10, rdx
    r10 = v11943;

    // 0x180d7e375: mov rcx, r10
    rcx = v11954;

    // 0x180d7e37c: mov rbx, r10
    rbx = v11954;

    // 0x180d7e3a1: mov rax, qword ptr [rbp - 0x78]
    rax = v9627;

    // 0x180d7e3a7: mov rax, qword ptr [rbp - 0x50]
    rax = v10279;

    // 0x180d7e3b1: add rdi, r14
    rdi = v11304;

    // 0x180d7e3be: sub rdx, rdi
    rdx = t471;

    // 0x180d7e3dd: mov r10, r13
    r10 = v11314;

    // 0x180d7e3e0: xor r10, rsi
    r10 = v12073;

    // 0x180d7e3e7: mov rcx, r10
    rcx = v12084;

    // 0x180d7e3ee: mov r12, r10
    r12 = v12084;

    // 0x180d7e402: mov r15, qword ptr [rbp - 0x40]
    r15 = v10122;

    // 0x180d7e431: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10363;

    // 0x180d7e44a: mov rax, qword ptr [rbp - 0x58]
    rax = v10421;

    // 0x180d7e463: mov rbx, rsi
    rbx = v12198;

    // 0x180d7e470: mov r10, r13
    r10 = v11314;

    // 0x180d7e473: xor r10, rsi
    r10 = v12207;

    // 0x180d7e47a: mov rcx, r10
    rcx = v12218;

    // 0x180d7e481: mov r11, r10
    r11 = v12218;

    // 0x180d7e499: mov rcx, r11
    rcx = v12258;

    // 0x180d7e49c: sub rcx, r14
    rcx = t472;

    // 0x180d7e49f: sub rcx, qword ptr [rbp - 0x48]
    rcx = v12278;

    // 0x180d7e4a3: sub rcx, r9
    rcx = v12286;

    // 0x180d7e4a6: sub rcx, rdx
    rcx = v12294;

    // 0x180d7e4b3: add rax, rcx
    rax = t473;

    // 0x180d7e4b6: add rdi, qword ptr [rbp - 0xb0]
    rdi = t474;

    // 0x180d7e4bd: add rdi, rdx
    rdi = v12320;

    // 0x180d7e4d2: add rdi, rcx
    rdi = t475;

    // 0x180d7e4d5: add rdi, rax
    rdi = v12353;

    // 0x180d7e4e6: mov r9, qword ptr [rbp - 0x98]
    r9 = v9614;

    // 0x180d7e4fe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10855;

    // 0x180d7e502: imul rax, rcx
    rax = t476;

    // 0x180d7e514: sub rsi, rax
    rsi = t477;

    // 0x180d7e521: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9886;

    // 0x180d7e525: imul rdx, rcx
    rdx = t478;

    // 0x180d7e533: add rcx, rdi
    rcx = t479;

    // 0x180d7e536: add rcx, rsi
    rcx = t480;

    // 0x180d7e539: add rdx, rsi
    rdx = t481;

    // 0x180d7e53c: mov r10, qword ptr [rbp - 0x70]
    r10 = v11183;

    // 0x180d7e540: mov rsi, r10
    rsi = v12452;

    // 0x180d7e543: or rsi, qword ptr [rbp - 0x88]
    rsi = v11050;

    // 0x180d7e54a: imul rsi, rcx
    rsi = v12436;

    // 0x180d7e54e: sub rdx, rsi
    rdx = t482;

    // 0x180d7e551: add rdx, rdi
    rdx = t483;

    // 0x180d7e562: add rax, rdi
    rax = t484;

    // 0x180d7e565: sub rcx, rsi
    rcx = t485;

    // 0x180d7e568: add rax, rsi
    rax = t486;

    // 0x180d7e56b: mov r9, qword ptr [rbp - 0x90]
    r9 = v11699;

    // 0x180d7e572: mov rsi, r9
    rsi = v12513;

    // 0x180d7e575: mov r12, qword ptr [rbp - 0xb8]
    r12 = v11552;

    // 0x180d7e57c: or rsi, r12
    rsi = v12517;

    // 0x180d7e587: sub rcx, rdx
    rcx = v12497;

    // 0x180d7e58a: add rax, rdx
    rax = v12505;

    // 0x180d7e597: add rdx, rax
    rdx = t487;

    // 0x180d7e59a: mov rax, rbx
    rax = v12205;

    // 0x180d7e59d: or rax, qword ptr [rbp - 0x20]
    rax = v12047;

    // 0x180d7e5a9: add rdx, rcx
    rdx = v12559;

    // 0x180d7e5b0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9899;

    // 0x180d7e5b4: sub rdx, r15
    rdx = v12610;

    // 0x180d7e5b7: mov r8, qword ptr [rbp - 0x100]
    r8 = v9742;

    // 0x180d7e5be: or r12, r8
    r12 = v12620;

    // 0x180d7e5ce: mov rcx, r10
    rcx = v12452;

    // 0x180d7e5d1: or rcx, r15
    rcx = v12642;

    // 0x180d7e5d4: mov r13, qword ptr [rbp - 0x110]
    r13 = v10249;

    // 0x180d7e5db: or r13, r15
    r13 = v12658;

    // 0x180d7e5de: or r15, r12
    r15 = v12622;

    // 0x180d7e5e1: or r15, rax
    r15 = v12569;

    // 0x180d7e5e4: or r15, r9
    r15 = v12513;

    // 0x180d7e5e7: or r15, r10
    r15 = v12452;

    // 0x180d7e5f8: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10022;

    // 0x180d7e617: or rdx, rsi
    rdx = v12744;

    // 0x180d7e61a: or r12, r9
    r12 = v12513;

    // 0x180d7e61d: or r12, rcx
    r12 = v12651;

    // 0x180d7e620: or rcx, r8
    rcx = v12620;

    // 0x180d7e623: mov rax, qword ptr [rbp - 0xa8]
    rax = v10007;

    // 0x180d7e637: mov r11, qword ptr [rbp - 0x108]
    r11 = v9925;

    // 0x180d7e63e: mov rsi, r11
    rsi = v12806;

    // 0x180d7e641: mov r8, qword ptr [rbp - 0x128]
    r8 = v9994;

    // 0x180d7e648: sub rsi, r8
    rsi = t488;

    // 0x180d7e64b: imul rsi, rax
    rsi = v12812;

    // 0x180d7e64f: lea rdi, [rsi + r8]
    rdi = t489;

    // 0x180d7e661: imul rsi, r10
    rsi = t490;

    // 0x180d7e665: add rsi, r8
    rsi = t491;

    // 0x180d7e668: mov r8, qword ptr [rbp - 0x28]
    r8 = v9912;

    // 0x180d7e66c: sub r8, rdx
    r8 = v12844;

    // 0x180d7e67d: imul r10, r11
    r10 = t492;

    // 0x180d7e68b: mov r14, qword ptr [rbp - 0x78]
    r14 = v9627;

    // 0x180d7e692: add rbx, rsi
    rbx = t493;

    // 0x180d7e695: add r11, rsi
    r11 = t494;

    // 0x180d7e698: add rsi, r10
    rsi = t495;

    // 0x180d7e69b: sub r10, rdx
    r10 = v12860;

    // 0x180d7e69e: add rdx, rcx
    rdx = v12854;

    // 0x180d7e6a1: sub r10, rcx
    r10 = v12899;

    // 0x180d7e6a4: sub r8, rcx
    r8 = v12846;

    // 0x180d7e6a7: mov rax, qword ptr [rbp - 0x18]
    rax = v12519;

    // 0x180d7e6af: add rdx, r10
    rdx = v12933;

    // 0x180d7e6b2: sub r8, r10
    r8 = v12923;

    // 0x180d7e6b5: mov r9, qword ptr [rbp - 0x30]
    r9 = v12569;

    // 0x180d7e6bd: add r8, rdx
    r8 = v12937;

    // 0x180d7e6ce: imul rdx, rdi
    rdx = t496;

    // 0x180d7e6d2: imul rdx, qword ptr [rbp - 0x80]
    rdx = t497;

    // 0x180d7e6d7: sub rbx, rdx
    rbx = t498;

    // 0x180d7e6e4: add r10, rbx
    r10 = t499;

    // 0x180d7e6f1: imul rcx, rdi
    rcx = t500;

    // 0x180d7e6f5: sub r11, rdx
    r11 = t501;

    // 0x180d7e6f8: sub rsi, rdx
    rsi = t502;

    // 0x180d7e6fb: add rcx, rdx
    rcx = t503;

    // 0x180d7e6fe: imul r10, qword ptr [rbp - 0x88]
    r10 = v12998;

    // 0x180d7e706: sub r11, r10
    r11 = t504;

    // 0x180d7e709: sub rsi, r10
    rsi = t505;

    // 0x180d7e70c: add rcx, r10
    rcx = t506;

    // 0x180d7e70f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11183;

    // 0x180d7e717: sub rsi, rdx
    rsi = v13048;

    // 0x180d7e71a: sub r11, rdx
    r11 = v13040;

    // 0x180d7e71d: add rcx, rdx
    rcx = v13056;

    // 0x180d7e724: sub r11, rsi
    r11 = v13078;

    // 0x180d7e727: add rcx, rsi
    rcx = v13086;

    // 0x180d7e72e: mov r8, r9
    r8 = v12953;

    // 0x180d7e731: add rcx, r11
    rcx = v13106;

    // 0x180d7e73e: mov r9, qword ptr [rbp - 0x130]
    r9 = v9698;

    // 0x180d7e745: imul rdx, r9
    rdx = t507;

    // 0x180d7e753: add rsi, rdx
    rsi = t508;

    // 0x180d7e760: imul rdi, r9
    rdi = t509;

    // 0x180d7e76e: add rdx, rdi
    rdx = t510;

    // 0x180d7e771: mov r11, qword ptr [rbp - 0x38]
    r11 = v12205;

    // 0x180d7e775: or r13, r11
    r13 = v12660;

    // 0x180d7e778: imul rsi, r13
    rsi = v13138;

    // 0x180d7e77c: add rdx, rsi
    rdx = t511;

    // 0x180d7e789: imul rdi, r9
    rdi = t512;

    // 0x180d7e797: add r9, qword ptr [rbp - 0x140]
    r9 = t513;

    // 0x180d7e79e: imul r9, r13
    r9 = v13191;

    // 0x180d7e7ac: add rsi, rdi
    rsi = t514;

    // 0x180d7e7af: add rsi, r9
    rsi = t515;

    // 0x180d7e7b2: mov rax, qword ptr [rbp - 0xd0]
    rax = v12162;

    // 0x180d7e7b9: add r15, rax
    r15 = v13221;

    // 0x180d7e7ca: mov r10, qword ptr [rbp - 0x138]
    r10 = v9940;

    // 0x180d7e7d1: mov rax, qword ptr [rbp - 0x50]
    rax = v12179;

    // 0x180d7e7d5: sub r10, rax
    r10 = v13237;

    // 0x180d7e7dc: sub rdi, rax
    rdi = v13233;

    // 0x180d7e7e3: sub rdi, r12
    rdi = v13253;

    // 0x180d7e7e6: sub r10, r12
    r10 = v13241;

    // 0x180d7e7ee: add r9, rdi
    r9 = v13279;

    // 0x180d7e7f1: sub r10, rdi
    r10 = v13271;

    // 0x180d7e7f8: add r10, r9
    r10 = v13283;

    // 0x180d7e7fb: mov rax, qword ptr [rbp - 0xe0]
    rax = v11675;

    // 0x180d7e809: mov bl, byte ptr [rbp - 0x68]
    rbx = t516;

    // 0x180d7e80c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12629;

    // 0x180d7e81a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8169;

    // 0x180d7e821: mov rax, qword ptr [rbp - 0x40]
    rax = v12361;

    // 0x180d7e829: mov rax, qword ptr [rbp - 0x48]
    rax = v12591;

    // 0x180d7e837: mov rax, qword ptr [rbp - 0x28]
    rax = v12959;

    // 0x180d7e87d: mov rcx, r8
    rcx = v13118;

    // 0x180d7e880: or rsi, r8
    rsi = v13471;

    // 0x180d7e887: mov rax, qword ptr [rbp - 0x150]
    rax = v9835;

    // 0x180d7e88e: imul rax, rsi
    rax = v13493;

    // 0x180d7e892: add rax, rdx
    rax = t517;

    // 0x180d7e8aa: mov rax, qword ptr [rbp - 0x148]
    rax = v9955;

    // 0x180d7e8b1: sub rax, r9
    rax = t518;

    // 0x180d7e8be: add r11, rax
    r11 = t519;

    // 0x180d7e8c1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9873;

    // 0x180d7e8c8: mov rax, qword ptr [rbp - 0x98]
    rax = v9614;

    // 0x180d7e8cf: add rax, r10
    rax = t520;

    // 0x180d7e8e0: add rdx, rax
    rdx = t521;

    // 0x180d7e8e3: mov rax, qword ptr [rbp - 0xb8]
    rax = v11552;

    // 0x180d7e8f2: mov r8, qword ptr [rbp - 0x88]
    r8 = v11050;

    // 0x180d7e8f9: or rax, r8
    rax = v13597;

    // 0x180d7e8fc: or rax, rcx
    rax = v13599;

    // 0x180d7e8ff: or rax, qword ptr [rbp - 0x90]
    rax = v13606;

    // 0x180d7e906: mov r13, qword ptr [rbp - 0x70]
    r13 = v11183;

    // 0x180d7e90a: or rax, r13
    rax = v13613;

    // 0x180d7e90d: imul rax, r11
    rax = v13539;

    // 0x180d7e91e: add rcx, rax
    rcx = t522;

    // 0x180d7e929: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9968;

    // 0x180d7e930: mov rdx, r9
    rdx = v13662;

    // 0x180d7e933: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9981;

    // 0x180d7e93d: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v13668;

    // 0x180d7e95e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10189;

    // 0x180d7e965: add rdi, rdx
    rdi = v13692;

    // 0x180d7e97a: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v11324;

    // 0x180d7e981: add rbx, rdx
    rbx = v13692;

    // 0x180d7e984: add rcx, rdx
    rcx = v13692;

    // 0x180d7e991: sub r9, r10
    r9 = t523;

    // 0x180d7e994: mov r10, qword ptr [rbp - 0x80]
    r10 = v10855;

    // 0x180d7e998: imul r9, r10
    r9 = t524;

    // 0x180d7e99c: mov rax, qword ptr [rbp - 0x120]
    rax = v11254;

    // 0x180d7e9a3: sub rax, r9
    rax = t525;

    // 0x180d7e9b0: add r15, rax
    r15 = t526;

    // 0x180d7e9c5: sub rdi, rdx
    rdi = v13702;

    // 0x180d7e9cc: mov rax, r8
    rax = v13597;

    // 0x180d7e9cf: mov r8, rdi
    r8 = v13790;

    // 0x180d7e9dc: imul rdi, r10
    rdi = t527;

    // 0x180d7e9ea: add r14, rdi
    r14 = t528;

    // 0x180d7e9ed: imul r14, rax
    r14 = v13806;

    // 0x180d7e9f1: sub rsi, rdx
    rsi = v13716;

    // 0x180d7e9f4: sub rsi, r8
    rsi = v13818;

    // 0x180d7e9fb: sub rdi, r14
    rdi = t529;

    // 0x180d7ea08: add r11, rdi
    r11 = t530;

    // 0x180d7ea13: sub rbx, rdx
    rbx = v13720;

    // 0x180d7ea16: sub rbx, r8
    rbx = v13864;

    // 0x180d7ea19: sub rbx, r13
    rbx = v13872;

    // 0x180d7ea21: sub rcx, rdx
    rcx = v13728;

    // 0x180d7ea24: sub rcx, r8
    rcx = v13892;

    // 0x180d7ea27: sub rcx, r13
    rcx = v13900;

    // 0x180d7ea2a: sub rcx, rbx
    rcx = v13908;

    // 0x180d7ea2d: add rbx, r13
    rbx = v13860;

    // 0x180d7ea3e: add r13, rdx
    r13 = v13778;

    // 0x180d7ea41: add r13, r8
    r13 = v13796;

    // 0x180d7ea44: sub rsi, rbx
    rsi = v13826;

    // 0x180d7ea47: add r13, rbx
    r13 = v13924;

    // 0x180d7ea4a: mov r8, qword ptr [rbp - 0x20]
    r8 = v12047;

    // 0x180d7ea52: sub rsi, rcx
    rsi = v13954;

    // 0x180d7ea55: add r13, rcx
    r13 = v13972;

    // 0x180d7ea58: mov r12, qword ptr [rbp - 0x38]
    r12 = v12205;

    // 0x180d7ea60: add r13, rsi
    r13 = v13994;

    // 0x180d7ea63: mov rax, qword ptr [rbp - 0xa0]
    rax = v8169;

    // 0x180d7ea71: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13475;

    // 0x180d7ea75: imul rcx, qword ptr [rbp - 0x168]
    rcx = v9854;

    // 0x180d7ea7d: add rcx, qword ptr [rbp - 0x10]
    rcx = t531;

    // 0x180d7eaa7: imul rsi, r10
    rsi = t532;

    // 0x180d7eaab: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9614;

    // 0x180d7eab2: add rsi, rcx
    rsi = t533;

    // 0x180d7eab5: lea rdx, [r9 + r15]
    rdx = v13748;

    // 0x180d7eab9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9873;

    // 0x180d7eac0: sub rcx, rbx
    rcx = t534;

    // 0x180d7eac3: sub rcx, rdx
    rcx = t535;

    // 0x180d7ead3: add r10, rcx
    r10 = t536;

    // 0x180d7ead6: mov r13, qword ptr [rbp - 0x18]
    r13 = v12519;

    // 0x180d7eae8: sub rcx, rdx
    rcx = t537;

    // 0x180d7eaeb: sub rcx, r10
    rcx = v14123;

    // 0x180d7eaf2: mov rax, qword ptr [rbp - 0x58]
    rax = v12258;

    // 0x180d7eaf6: sub rax, rdx
    rax = t538;

    // 0x180d7eaf9: sub rax, r10
    rax = v14145;

    // 0x180d7eafc: sub rax, rcx
    rax = v14153;

    // 0x180d7eaff: mov rdx, rax
    rdx = v14161;

    // 0x180d7eb0c: add rax, rdx
    rax = t539;

    // 0x180d7eb13: add r9, rbx
    r9 = t540;

    // 0x180d7eb16: add r9, r15
    r9 = v14185;

    // 0x180d7eb19: add r9, r10
    r9 = v14193;

    // 0x180d7eb1c: add r9, rcx
    r9 = v14201;

    // 0x180d7eb29: add rcx, r9
    rcx = t541;

    // 0x180d7eb2c: add rcx, rax
    rcx = v14219;

    // 0x180d7eb2f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8169;

    // 0x180d7eb3e: mov rax, qword ptr [rbp - 0x118]
    rax = v11768;

    // 0x180d7eb45: add rax, qword ptr [rbp - 0x68]
    rax = t542;

    // 0x180d7eb49: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13582;

    // 0x180d7eb4d: sub rax, rdx
    rax = v14250;

    // 0x180d7eb50: mov rcx, rax
    rcx = v14260;

    // 0x180d7eb5d: add rax, rcx
    rax = t543;

    // 0x180d7eb72: add rcx, rdx
    rcx = v14284;

    // 0x180d7eb75: add rcx, rax
    rcx = v14286;

    // 0x180d7eb9c: add rax, rbx
    rax = t544;

    // 0x180d7eb9f: add rax, qword ptr [rbp - 0x158]
    rax = t545;

    // 0x180d7ebae: sub rdi, r11
    rdi = v13838;

    // 0x180d7ebbb: add rax, rdi
    rax = t546;

    // 0x180d7ebc2: sub rdi, rax
    rdi = v14355;

    // 0x180d7ebcf: add rcx, rdi
    rcx = t547;

    // 0x180d7ebd7: mov rdx, rsi
    rdx = v14069;

    // 0x180d7ebda: add rdx, r14
    rdx = t548;

    // 0x180d7ebdd: add rdx, r11
    rdx = v14401;

    // 0x180d7ebe0: add rdx, rax
    rdx = v14409;

    // 0x180d7ebe3: add rdx, rcx
    rdx = v14417;

    // 0x180d7ebf0: add rax, rdx
    rax = t549;

    // 0x180d7ebf3: add rax, qword ptr [rbp - 0x40]
    rax = t550;

    // 0x180d7ebfe: pop rbp
    rbp = v9587;

    // 0x1803aff63: mov rsp, r12
    rsp = v14235;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13353;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13223;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13377;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13120;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7968;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13175;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13213;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13303;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13499;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13643;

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
    rax = v13998;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14025;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9018;

    // 0x1801ddadf: mov r15, r8
    r15 = v14483;

    // 0x1801ddae2: mov r14, rdx
    r14 = v14493;

    // 0x1801ddae5: mov rax, rcx
    rax = v14491;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t551;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v11635;

    // 0x1801ddb05: mov rdi, r8
    rdi = v14671;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v14671;

    // 0x1801ddb16: xor rdi, r8
    rdi = v14693;

    // 0x1801ddb1d: xor rdi, r15
    rdi = v14707;

    // 0x1801ddb24: or rsi, rax
    rsi = v14663;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = 0x23e0;

    // 0x1801ddb50: xor rcx, r15
    rcx = v14754;

    // 0x1801ddb53: xor rcx, rax
    rcx = v14756;

    // 0x1801ddb60: imul rax, rdi
    rax = 0x0;

    // 0x1801ddb6b: sub r8, rax
    r8 = v14776;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v14746;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t552;
    *(uint8_t*)0x7fff001fee4e = t553;
    *(uint8_t*)0x7fff001fee4d = t554;
    *(uint8_t*)0x7fff001fee4c = t555;
    *(uint8_t*)0x7fff001fee4b = t556;
    *(uint8_t*)0x7fff001fee4a = t557;
    *(uint8_t*)0x7fff001fee49 = t558;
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
    *(uint8_t*)0x7fff001fee7f = t559;
    *(uint8_t*)0x7fff001fee7e = t560;
    *(uint8_t*)0x7fff001fee7d = t561;
    *(uint8_t*)0x7fff001fee7c = t562;
    *(uint8_t*)0x7fff001fee7b = t563;
    *(uint8_t*)0x7fff001fee7a = t564;
    *(uint8_t*)0x7fff001fee79 = t565;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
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
    *(uint8_t*)0x7fff001feebf = t573;
    *(uint8_t*)0x7fff001feebe = t574;
    *(uint8_t*)0x7fff001feebd = t575;
    *(uint8_t*)0x7fff001feebc = t576;
    *(uint8_t*)0x7fff001feebb = t577;
    *(uint8_t*)0x7fff001feeba = t578;
    *(uint8_t*)0x7fff001feeb9 = t579;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t580;
    *(uint8_t*)0x7fff001feec6 = t581;
    *(uint8_t*)0x7fff001feec5 = t582;
    *(uint8_t*)0x7fff001feec4 = t583;
    *(uint8_t*)0x7fff001feec3 = t584;
    *(uint8_t*)0x7fff001feec2 = t585;
    *(uint8_t*)0x7fff001feec1 = t586;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t587;
    *(uint8_t*)0x7fff001feee6 = t588;
    *(uint8_t*)0x7fff001feee5 = t589;
    *(uint8_t*)0x7fff001feee4 = t590;
    *(uint8_t*)0x7fff001feee3 = t591;
    *(uint8_t*)0x7fff001feee2 = t592;
    *(uint8_t*)0x7fff001feee1 = t593;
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
    *(uint8_t*)0x7fff001feeff = t594;
    *(uint8_t*)0x7fff001feefe = t595;
    *(uint8_t*)0x7fff001feefd = t596;
    *(uint8_t*)0x7fff001feefc = t597;
    *(uint8_t*)0x7fff001feefb = t598;
    *(uint8_t*)0x7fff001feefa = t599;
    *(uint8_t*)0x7fff001feef9 = t600;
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
    *(uint8_t*)0x7fff001fef0f = t601;
    *(uint8_t*)0x7fff001fef0e = t602;
    *(uint8_t*)0x7fff001fef0d = t603;
    *(uint8_t*)0x7fff001fef0c = t604;
    *(uint8_t*)0x7fff001fef0b = t605;
    *(uint8_t*)0x7fff001fef0a = t606;
    *(uint8_t*)0x7fff001fef09 = t607;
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
    *(uint8_t*)0x7fff001fef37 = t608;
    *(uint8_t*)0x7fff001fef36 = t609;
    *(uint8_t*)0x7fff001fef35 = t610;
    *(uint8_t*)0x7fff001fef34 = t611;
    *(uint8_t*)0x7fff001fef33 = t612;
    *(uint8_t*)0x7fff001fef32 = t613;
    *(uint8_t*)0x7fff001fef31 = t614;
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
    *(uint8_t*)0x7fff001fef67 = t615;
    *(uint8_t*)0x7fff001fef66 = t616;
    *(uint8_t*)0x7fff001fef65 = t617;
    *(uint8_t*)0x7fff001fef64 = t618;
    *(uint8_t*)0x7fff001fef63 = t619;
    *(uint8_t*)0x7fff001fef62 = t620;
    *(uint8_t*)0x7fff001fef61 = t621;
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
    *(uint8_t*)0x7fff001fef7f = t622;
    *(uint8_t*)0x7fff001fef7e = t623;
    *(uint8_t*)0x7fff001fef7d = t624;
    *(uint8_t*)0x7fff001fef7c = t625;
    *(uint8_t*)0x7fff001fef7b = t626;
    *(uint8_t*)0x7fff001fef7a = t627;
    *(uint8_t*)0x7fff001fef79 = t628;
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
    *(uint8_t*)0x7fff001fefbf = t629;
    *(uint8_t*)0x7fff001fefbe = t630;
    *(uint8_t*)0x7fff001fefbd = t631;
    *(uint8_t*)0x7fff001fefbc = t632;
    *(uint8_t*)0x7fff001fefbb = t633;
    *(uint8_t*)0x7fff001fefba = t634;
    *(uint8_t*)0x7fff001fefb9 = t635;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e689e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017b83e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017b84f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810a2df9: push rbp
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810a2e33: cmp r10, rax
    *(bytes<0>*)<sym> = 0x55a4543697619942;

    // 0x1810a2e3a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2826;

    // 0x1810a2e4a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb7169ca6099f1b62;

    // 0x1810a2e51: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2856;

    // 0x1810a2e62: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb7169ca6099f1b61;

    // 0x1810a2e68: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1810a2e85: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1810a2eb3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2955;

    // 0x1810a2eba: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1810a2ec4: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v2989;

    // 0x1810a2ecf: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t636;
    *(uint8_t*)0x7fff001fed3e = t637;
    *(uint8_t*)0x7fff001fed3d = t638;
    *(uint8_t*)0x7fff001fed3c = t639;
    *(uint8_t*)0x7fff001fed3b = t640;
    *(uint8_t*)0x7fff001fed3a = t641;
    *(uint8_t*)0x7fff001fed39 = t642;
    *(uint64_t*)0x7fff001fed38 = v3002;

    // 0x1810a2eda: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3015;

    // 0x1810a2ee5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t643;
    *(uint8_t*)0x7fff001fedc6 = t644;
    *(uint8_t*)0x7fff001fedc5 = t645;
    *(uint8_t*)0x7fff001fedc4 = t646;
    *(uint8_t*)0x7fff001fedc3 = t647;
    *(uint8_t*)0x7fff001fedc2 = t648;
    *(uint8_t*)0x7fff001fedc1 = t649;
    *(uint64_t*)0x7fff001fedc0 = v3028;

    // 0x1810a2ef0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t650;
    *(uint8_t*)0x7fff001fed26 = t651;
    *(uint8_t*)0x7fff001fed25 = t652;
    *(uint8_t*)0x7fff001fed24 = t653;
    *(uint8_t*)0x7fff001fed23 = t654;
    *(uint8_t*)0x7fff001fed22 = t655;
    *(uint8_t*)0x7fff001fed21 = t656;
    *(uint64_t*)0x7fff001fed20 = v3041;

    // 0x1810a2efe: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3054;

    // 0x1810a2f0c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t657;
    *(uint8_t*)0x7fff001fedbe = t658;
    *(uint8_t*)0x7fff001fedbd = t659;
    *(uint8_t*)0x7fff001fedbc = t660;
    *(uint8_t*)0x7fff001fedbb = t661;
    *(uint8_t*)0x7fff001fedba = t662;
    *(uint8_t*)0x7fff001fedb9 = t663;
    *(uint64_t*)0x7fff001fedb8 = v3067;

    // 0x1810a2f17: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t664;
    *(uint8_t*)0x7fff001fedb6 = t665;
    *(uint8_t*)0x7fff001fedb5 = t666;
    *(uint8_t*)0x7fff001fedb4 = t667;
    *(uint8_t*)0x7fff001fedb3 = t668;
    *(uint8_t*)0x7fff001fedb2 = t669;
    *(uint8_t*)0x7fff001fedb1 = t670;
    *(uint64_t*)0x7fff001fedb0 = v3080;

    // 0x1810a2f22: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t671;
    *(uint8_t*)0x7fff001fed7e = t672;
    *(uint8_t*)0x7fff001fed7d = t673;
    *(uint8_t*)0x7fff001fed7c = t674;
    *(uint8_t*)0x7fff001fed7b = t675;
    *(uint8_t*)0x7fff001fed7a = t676;
    *(uint8_t*)0x7fff001fed79 = t677;
    *(uint64_t*)0x7fff001fed78 = v3093;

    // 0x1810a2f30: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t678;
    *(uint8_t*)0x7fff001fed86 = t679;
    *(uint8_t*)0x7fff001fed85 = t680;
    *(uint8_t*)0x7fff001fed84 = t681;
    *(uint8_t*)0x7fff001fed83 = t682;
    *(uint8_t*)0x7fff001fed82 = t683;
    *(uint8_t*)0x7fff001fed81 = t684;
    *(uint64_t*)0x7fff001fed80 = v3106;

    // 0x1810a2f3e: mov edx, dword ptr [rsi + 0x120]
    *(bytes<0>*)<sym> = t685;

    // 0x1810a2f4b: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x1810a2f59: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t686;
    *(uint8_t*)0x7fff001fedfe = t687;
    *(uint8_t*)0x7fff001fedfd = t688;
    *(uint8_t*)0x7fff001fedfc = t689;
    *(uint8_t*)0x7fff001fedfb = t690;
    *(uint8_t*)0x7fff001fedfa = t691;
    *(uint8_t*)0x7fff001fedf9 = t692;
    *(uint64_t*)0x7fff001fedf8 = v3137;

    // 0x1810a2f64: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3150;

    // 0x1810a2f72: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v3163;

    // 0x1810a2f80: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v3176;

    // 0x1810a2f87: mov dword ptr [rcx + r13], edx
    *(uint8_t*)0x7fff001fecc3 = t619;
    *(uint8_t*)0x7fff001fecc2 = t620;
    *(uint8_t*)0x7fff001fecc1 = t621;
    *(uint32_t*)0x7fff001fecc0 = v3121;

    // 0x1810a2faf: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1810a2fc0: movdqu xmm0, xmmword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x1810a2fe8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2892;

    // 0x1810a2ffd: movdqu xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fecc3 = v3190;
    *(uint8_t*)0x7fff001fecc2 = v3191;
    *(uint8_t*)0x7fff001fecc1 = v3192;
    *(uint128_t*)0x7fff001fecc0 = v3256;

    // 0x1810a300f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1810a3016: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3119;

    // 0x1810a3091: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t694;
    *(uint8_t*)0x7fff001fedde = t695;
    *(uint8_t*)0x7fff001feddd = t696;
    *(uint8_t*)0x7fff001feddc = t697;
    *(uint8_t*)0x7fff001feddb = t698;
    *(uint8_t*)0x7fff001fedda = t699;
    *(uint8_t*)0x7fff001fedd9 = t700;
    *(uint64_t*)0x7fff001fedd8 = v3474;

    // 0x1810a30b2: cmp r9, rax
    *(bytes<0>*)<sym> = t701;

    // 0x1810a30b5: mov r12d, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1810a30b8: adc r12d, 0
    *(bytes<0>*)<sym> = t703;

    // 0x1810a30bc: cmp rax, 1
    *(bytes<0>*)<sym> = t704;

    // 0x1810a30c0: adc r12d, -1
    *(bytes<0>*)<sym> = t705;

    // 0x1810a30c4: sub r12d, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1810a3138: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t707;
    *(uint8_t*)0x7fff001fed0e = t708;
    *(uint8_t*)0x7fff001fed0d = t709;
    *(uint8_t*)0x7fff001fed0c = t710;
    *(uint8_t*)0x7fff001fed0b = t711;
    *(uint8_t*)0x7fff001fed0a = t712;
    *(uint8_t*)0x7fff001fed09 = t713;
    *(uint64_t*)0x7fff001fed08 = v3720;

    // 0x1810a3142: mov r14d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x1810a3145: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = t714;

    // 0x1810a317a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t715;
    *(uint8_t*)0x7fff001fee0e = t716;
    *(uint8_t*)0x7fff001fee0d = t717;
    *(uint8_t*)0x7fff001fee0c = t718;
    *(uint8_t*)0x7fff001fee0b = t719;
    *(uint8_t*)0x7fff001fee0a = t720;
    *(uint8_t*)0x7fff001fee09 = t721;
    *(uint64_t*)0x7fff001fee08 = v3700;

    // 0x1810a318d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t722;
    *(uint8_t*)0x7fff001fed16 = t723;
    *(uint8_t*)0x7fff001fed15 = t724;
    *(uint8_t*)0x7fff001fed14 = t725;
    *(uint8_t*)0x7fff001fed13 = t726;
    *(uint8_t*)0x7fff001fed12 = t727;
    *(uint8_t*)0x7fff001fed11 = t728;
    *(uint64_t*)0x7fff001fed10 = v3828;

    // 0x1810a3197: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3846;

    // 0x1810a31ca: mov r9d, eax
    *(bytes<0>*)<sym> = t729;

    // 0x1810a31cd: and r9d, r14d
    *(bytes<0>*)<sym> = t730;

    // 0x1810a31e2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t731;
    *(uint8_t*)0x7fff001fed1e = t732;
    *(uint8_t*)0x7fff001fed1d = t733;
    *(uint8_t*)0x7fff001fed1c = t734;
    *(uint8_t*)0x7fff001fed1b = t735;
    *(uint8_t*)0x7fff001fed1a = t736;
    *(uint8_t*)0x7fff001fed19 = t737;
    *(uint64_t*)0x7fff001fed18 = v3937;

    // 0x1810a31ec: mov esi, eax
    *(bytes<0>*)<sym> = t738;

    // 0x1810a31ee: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda4 = t739;
    *(uint32_t*)0x7fff001feda4 = t738;

    // 0x1810a3212: and r9d, esi
    *(bytes<0>*)<sym> = t740;

    // 0x1810a3259: mov edi, dword ptr [r9 + rax]
    *(bytes<0>*)<sym> = t685;

    // 0x1810a325d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t741;
    *(uint8_t*)0x7fff001fed96 = t742;
    *(uint8_t*)0x7fff001fed95 = t743;
    *(uint8_t*)0x7fff001fed94 = t744;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v4077;

    // 0x1810a3275: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t745;

    // 0x1810a3279: adc edx, 0
    *(bytes<0>*)<sym> = t746;

    // 0x1810a32a8: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7fff001fecc3 = t619;
    *(uint8_t*)0x7fff001fecc2 = t620;
    *(uint8_t*)0x7fff001fecc1 = t621;
    *(uint32_t*)0x7fff001fecc0 = v4076;

    // 0x1810a32ce: movdqu xmm1, xmmword ptr [r15 + r8]
    *(bytes<0>*)<sym> = t747;

    // 0x1810a3304: movdqu xmmword ptr [rax + r10], xmm1
    *(uint8_t*)0x7fff001feccf = v3322;
    *(uint8_t*)0x7fff001fecce = v3323;
    *(uint8_t*)0x7fff001feccd = v3324;
    *(uint8_t*)0x7fff001feccc = v3325;
    *(uint8_t*)0x7fff001feccb = v3326;
    *(uint8_t*)0x7fff001fecca = v3327;
    *(uint8_t*)0x7fff001fecc9 = v3328;
    *(uint8_t*)0x7fff001fecc7 = v3330;
    *(uint8_t*)0x7fff001fecc6 = v3331;
    *(uint8_t*)0x7fff001fecc5 = v3332;
    *(uint8_t*)0x7fff001fecc4 = v3333;
    *(uint8_t*)0x7fff001fecc3 = v4181;
    *(uint8_t*)0x7fff001fecc2 = v4182;
    *(uint8_t*)0x7fff001fecc1 = v4183;
    *(uint128_t*)0x7fff001fecc0 = v4231;

    // 0x1810a33ac: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe9017fc238674d37;

    // 0x1810a33bf: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xe9017fc238674d38;

    // 0x1810a33f6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = v4289;
    *(uint8_t*)0x7fff001fee06 = v4290;
    *(uint8_t*)0x7fff001fee05 = v4291;
    *(uint8_t*)0x7fff001fee04 = v4292;
    *(uint8_t*)0x7fff001fee03 = v4293;
    *(uint8_t*)0x7fff001fee02 = v4294;
    *(uint8_t*)0x7fff001fee01 = v4295;
    *(uint64_t*)0x7fff001fee00 = v4464;

    // 0x1810a3416: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4591;

    // 0x1810a3421: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4618;

    // 0x1810a3450: cmp rdi, 0x14
    *(bytes<0>*)<sym> = t748;

    // 0x1810a3454: adc edx, 0
    *(bytes<0>*)<sym> = t749;

    // 0x1810a354f: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4957;

    // 0x1810a3597: cmp r11, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x1810a35c6: and r11d, ebx
    *(bytes<0>*)<sym> = t751;

    // 0x1810a35cc: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t752;
    *(uint8_t*)0x7fff001fed2e = t753;
    *(uint8_t*)0x7fff001fed2d = t754;
    *(uint8_t*)0x7fff001fed2c = t755;
    *(uint8_t*)0x7fff001fed2b = t756;
    *(uint8_t*)0x7fff001fed2a = t757;
    *(uint8_t*)0x7fff001fed29 = t758;
    *(uint64_t*)0x7fff001fed28 = v5112;

    // 0x1810a363e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5243;

    // 0x1810a365c: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5283;

    // 0x1810a3680: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5326;

    // 0x1810a36d1: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5428;

    // 0x1810a3706: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5490;

    // 0x1810a3714: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5519;

    // 0x1810a3781: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5654;

    // 0x1810a3789: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x1810a37a9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5704;

    // 0x1810a37b1: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v5722;

    // 0x1810a37d5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5772;

    // 0x1810a37dd: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5785;

    // 0x1810a37f8: mov esi, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x1810a37fb: neg esi
    *(bytes<0>*)<sym> = t760;

    // 0x1810a3803: and esi, r11d
    *(bytes<0>*)<sym> = t761;

    // 0x1810a380f: sub eax, r13d
    *(bytes<0>*)<sym> = t762;

    // 0x1810a3812: and eax, r11d
    *(bytes<0>*)<sym> = t763;

    // 0x1810a381b: shr r10d, 0xb
    *(bytes<0>*)<sym> = t764;

    // 0x1810a381f: mov edx, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x1810a3822: shr edx, 0xb
    *(bytes<0>*)<sym> = t765;

    // 0x1810a3828: cmp si, ax
    *(bytes<0>*)<sym> = t766;

    // 0x1810a3831: test esi, esi
    *(bytes<0>*)<sym> = v5834;

    // 0x1810a3836: add r10d, r9d
    *(bytes<0>*)<sym> = t767;

    // 0x1810a383c: sub edi, edx
    *(bytes<0>*)<sym> = t768;

    // 0x1810a383e: sub edi, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1810a3843: shl edi, 0xb
    *(bytes<0>*)<sym> = t770;

    // 0x1810a3846: or edi, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1810a3848: and r14d, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x1810a384e: shr eax, 0x16
    *(bytes<0>*)<sym> = t773;

    // 0x1810a3851: mov esi, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x1810a3854: shr esi, 0x16
    *(bytes<0>*)<sym> = t774;

    // 0x1810a385a: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t775;

    // 0x1810a3865: and r15d, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x1810a3868: add edx, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x1810a386a: neg edx
    *(bytes<0>*)<sym> = t778;

    // 0x1810a386c: and edx, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x1810a3872: cmp dx, r14w
    *(bytes<0>*)<sym> = t780;

    // 0x1810a387a: or r9d, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x1810a3883: test edx, edx
    *(bytes<0>*)<sym> = v6037;

    // 0x1810a388d: and r14d, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x1810a3890: or r14d, r10d
    *(bytes<0>*)<sym> = t783;

    // 0x1810a3893: add r14d, esi
    *(bytes<0>*)<sym> = t784;

    // 0x1810a3896: add r9d, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1810a3899: sub r9d, r14d
    *(bytes<0>*)<sym> = t786;

    // 0x1810a389c: shl r9d, 0x16
    *(bytes<0>*)<sym> = t787;

    // 0x1810a38a0: and edi, 0x3fffff
    *(bytes<0>*)<sym> = t788;

    // 0x1810a38a6: or edi, r9d
    *(bytes<0>*)<sym> = t789;

    // 0x1810a38cb: cmp rcx, rdx
    *(bytes<0>*)<sym> = t790;

    // 0x1810a38d5: cmp esi, eax
    *(bytes<0>*)<sym> = t791;

    // 0x1810a390c: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6279;

    // 0x1810a3960: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t792;
    *(uint8_t*)0x7fff001fed9e = t793;
    *(uint8_t*)0x7fff001fed9d = t794;
    *(uint8_t*)0x7fff001fed9c = t795;
    *(uint8_t*)0x7fff001fed9b = t796;
    *(uint8_t*)0x7fff001fed9a = t797;
    *(uint8_t*)0x7fff001fed99 = t798;
    *(uint64_t*)0x7fff001fed98 = v6155;

    // 0x1810a39dd: and r15d, edx
    *(bytes<0>*)<sym> = t799;

    // 0x1810a39e0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t800;
    *(uint8_t*)0x7fff001fedce = t801;
    *(uint8_t*)0x7fff001fedcd = t802;
    *(uint8_t*)0x7fff001fedcc = t803;
    *(uint8_t*)0x7fff001fedcb = t804;
    *(uint8_t*)0x7fff001fedca = t805;
    *(uint8_t*)0x7fff001fedc9 = t806;
    *(uint64_t*)0x7fff001fedc8 = v6539;

    // 0x1810a39ef: mov edi, r9d
    *(bytes<0>*)<sym> = t807;

    // 0x1810a39f2: shr edi, 0xb
    *(bytes<0>*)<sym> = t808;

    // 0x1810a39fb: lea r12d, [r9 + r10]
    *(bytes<0>*)<sym> = t809;

    // 0x1810a3a02: and edx, r11d
    *(bytes<0>*)<sym> = t810;

    // 0x1810a3a07: cmp edx, r10d
    *(bytes<0>*)<sym> = t811;

    // 0x1810a3a0d: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t812;

    // 0x1810a3a10: add ecx, 0x1f
    *(bytes<0>*)<sym> = t813;

    // 0x1810a3a15: and esi, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x1810a3a1b: cmp si, 0x1f
    *(bytes<0>*)<sym> = t815;

    // 0x1810a3a23: lea r15d, [rax + rdi]
    *(bytes<0>*)<sym> = t812;

    // 0x1810a3a2a: test r15d, 0x7ff
    *(bytes<0>*)<sym> = t816;

    // 0x1810a3a35: and r14d, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1810a3a38: or r14d, r13d
    *(bytes<0>*)<sym> = t818;

    // 0x1810a3a3b: mov eax, r9d
    *(bytes<0>*)<sym> = t807;

    // 0x1810a3a3e: or eax, r10d
    *(bytes<0>*)<sym> = t819;

    // 0x1810a3a41: sub r12d, eax
    *(bytes<0>*)<sym> = t820;

    // 0x1810a3a44: and r12d, r11d
    *(bytes<0>*)<sym> = t821;

    // 0x1810a3a4a: cmp r12w, dx
    *(bytes<0>*)<sym> = t822;

    // 0x1810a3a52: or edi, 0x1f
    *(bytes<0>*)<sym> = t823;

    // 0x1810a3a55: lea edx, [rdi + r13]
    *(bytes<0>*)<sym> = t824;

    // 0x1810a3a59: neg edx
    *(bytes<0>*)<sym> = t825;

    // 0x1810a3a5e: test edx, 0x7e1
    *(bytes<0>*)<sym> = t826;

    // 0x1810a3a68: and r12d, r13d
    *(bytes<0>*)<sym> = t827;

    // 0x1810a3a6b: sub ecx, edi
    *(bytes<0>*)<sym> = t828;

    // 0x1810a3a6d: sub ecx, r13d
    *(bytes<0>*)<sym> = t829;

    // 0x1810a3a70: and ecx, r11d
    *(bytes<0>*)<sym> = t830;

    // 0x1810a3a75: cmp cx, si
    *(bytes<0>*)<sym> = t831;

    // 0x1810a3a7b: or edx, r12d
    *(bytes<0>*)<sym> = t832;

    // 0x1810a3a7e: sub eax, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x1810a3a83: and ecx, r11d
    *(bytes<0>*)<sym> = t834;

    // 0x1810a3a86: add eax, 0x241
    *(bytes<0>*)<sym> = t835;

    // 0x1810a3a8b: and eax, r11d
    *(bytes<0>*)<sym> = t836;

    // 0x1810a3a90: cmp eax, 0x201
    *(bytes<0>*)<sym> = t837;

    // 0x1810a3a99: sub edi, r15d
    *(bytes<0>*)<sym> = t838;

    // 0x1810a3a9e: cmp ecx, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x1810a3aa4: add edi, r13d
    *(bytes<0>*)<sym> = t840;

    // 0x1810a3aa7: sub edi, eax
    *(bytes<0>*)<sym> = t841;

    // 0x1810a3aa9: lea r10d, [rdi + rsi]
    *(bytes<0>*)<sym> = t842;

    // 0x1810a3aad: and r10d, r11d
    *(bytes<0>*)<sym> = t843;

    // 0x1810a3ab2: cmp r10w, 0x1f
    *(bytes<0>*)<sym> = t844;

    // 0x1810a3aba: and ecx, esi
    *(bytes<0>*)<sym> = t845;

    // 0x1810a3abc: and edi, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x1810a3ac4: cmp di, 0x1f
    *(bytes<0>*)<sym> = t847;

    // 0x1810a3ad0: and esi, eax
    *(bytes<0>*)<sym> = t848;

    // 0x1810a3ad2: or r10d, esi
    *(bytes<0>*)<sym> = t849;

    // 0x1810a3ad5: add r10d, r14d
    *(bytes<0>*)<sym> = t850;

    // 0x1810a3ad8: add ecx, edx
    *(bytes<0>*)<sym> = t851;

    // 0x1810a3ada: sub ecx, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x1810a3b06: shr ecx, 9
    *(bytes<0>*)<sym> = t853;

    // 0x1810a3b13: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7086;

    // 0x1810a3b1a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t854;
    *(uint8_t*)0x7fff001fede6 = t855;
    *(uint8_t*)0x7fff001fede5 = t856;
    *(uint8_t*)0x7fff001fede4 = t857;
    *(uint8_t*)0x7fff001fede3 = t858;
    *(uint8_t*)0x7fff001fede2 = t859;
    *(uint8_t*)0x7fff001fede1 = t860;
    *(uint64_t*)0x7fff001fede0 = v7110;

    // 0x1810a3b62: mov edx, r9d
    *(bytes<0>*)<sym> = t807;

    // 0x1810a3b79: cmp rdx, rdi
    *(bytes<0>*)<sym> = t861;

    // 0x1810a3b8a: cmp rdi, r8
    *(bytes<0>*)<sym> = t862;

    // 0x1810a3b8d: sbb r9d, 0
    *(bytes<0>*)<sym> = t863;

    // 0x1810a3bf7: lea r9d, [r10 + 1]
    *(bytes<0>*)<sym> = t864;

    // 0x1810a3bff: and r11d, r9d
    *(bytes<0>*)<sym> = t865;

    // 0x1810a3c2c: mov r13d, r11d
    *(bytes<0>*)<sym> = t866;

    // 0x1810a3c2f: or r13d, ebx
    *(bytes<0>*)<sym> = t867;

    // 0x1810a3c34: cmp r12, r8
    *(bytes<0>*)<sym> = t868;

    // 0x1810a3c3d: cmp rsi, r8
    *(bytes<0>*)<sym> = t869;

    // 0x1810a3c47: cmp r9, rax
    *(bytes<0>*)<sym> = t870;

    // 0x1810a3c4a: adc r12d, r13d
    *(bytes<0>*)<sym> = t871;

    // 0x1810a3c4d: add r11d, ebx
    *(bytes<0>*)<sym> = t872;

    // 0x1810a3c50: cmp r9, rsi
    *(bytes<0>*)<sym> = t873;

    // 0x1810a3c53: adc r11d, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x1810a3c56: sub r11d, r12d
    *(bytes<0>*)<sym> = t875;

    // 0x1810a3df4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8042;

    // 0x1810a3e23: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t876;
    *(uint8_t*)0x7fff001fee46 = t877;
    *(uint8_t*)0x7fff001fee45 = t878;
    *(uint8_t*)0x7fff001fee44 = t879;
    *(uint8_t*)0x7fff001fee43 = t880;
    *(uint8_t*)0x7fff001fee42 = t881;
    *(uint8_t*)0x7fff001fee41 = t882;
    *(uint64_t*)0x7fff001fee40 = v8101;

    // 0x1810a3e26: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t883;
    *(uint8_t*)0x7fff001fee7e = t884;
    *(uint8_t*)0x7fff001fee7d = t885;
    *(uint8_t*)0x7fff001fee7c = t886;
    *(uint8_t*)0x7fff001fee7b = t887;
    *(uint8_t*)0x7fff001fee7a = t888;
    *(uint8_t*)0x7fff001fee79 = t889;
    *(uint64_t*)0x7fff001fee78 = v7338;

    // 0x1810a3e2a: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v7768;

    // 0x1810a3e2e: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t897;
    *(uint8_t*)0x7fff001feec6 = t898;
    *(uint8_t*)0x7fff001feec5 = t899;
    *(uint8_t*)0x7fff001feec4 = t900;
    *(uint8_t*)0x7fff001feec3 = t901;
    *(uint8_t*)0x7fff001feec2 = t902;
    *(uint8_t*)0x7fff001feec1 = t903;
    *(uint64_t*)0x7fff001feec0 = v7908;

    // 0x1810a3e35: mov qword ptr [rcx + 0x88], r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7968;

    // 0x1810a3e3c: mov qword ptr [rcx + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t904;
    *(uint8_t*)0x7fff001feee6 = t905;
    *(uint8_t*)0x7fff001feee5 = t906;
    *(uint8_t*)0x7fff001feee4 = t907;
    *(uint8_t*)0x7fff001feee3 = t908;
    *(uint8_t*)0x7fff001feee2 = t909;
    *(uint8_t*)0x7fff001feee1 = t910;
    *(uint64_t*)0x7fff001feee0 = v8064;

    // 0x1810a3e5c: movzx ecx, cl
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x1810a3e69: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t913;
    *(uint8_t*)0x7fff001feefe = t914;
    *(uint8_t*)0x7fff001feefd = t915;
    *(uint8_t*)0x7fff001feefc = t916;
    *(uint8_t*)0x7fff001feefb = t917;
    *(uint8_t*)0x7fff001feefa = t918;
    *(uint8_t*)0x7fff001feef9 = t919;
    *(uint64_t*)0x7fff001feef8 = v8208;

    // 0x1810a3f6b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8478;

    // 0x1810a400d: pshufd xmm1, xmm1, 0xee
    *(bytes<0>*)<sym> = t920;

    // 0x1810a4062: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t921;
    *(uint8_t*)0x7fff001fef0e = t922;
    *(uint8_t*)0x7fff001fef0d = t923;
    *(uint8_t*)0x7fff001fef0c = t924;
    *(uint8_t*)0x7fff001fef0b = t925;
    *(uint8_t*)0x7fff001fef0a = t926;
    *(uint8_t*)0x7fff001fef09 = t927;
    *(uint64_t*)0x7fff001fef08 = v8394;

    // 0x1810a4072: pshufd xmm0, xmm0, 0xee
    *(bytes<0>*)<sym> = t928;

    // 0x1810a408b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t929;
    *(uint8_t*)0x7fff001fef36 = t930;
    *(uint8_t*)0x7fff001fef35 = t931;
    *(uint8_t*)0x7fff001fef34 = t932;
    *(uint8_t*)0x7fff001fef33 = t933;
    *(uint8_t*)0x7fff001fef32 = t934;
    *(uint8_t*)0x7fff001fef31 = t935;
    *(uint64_t*)0x7fff001fef30 = v8462;

    // 0x1810a4099: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t714;

    // 0x1810a40a9: and r10d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t936;

    // 0x1810a40c1: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v8659;

    // 0x1810a40e6: mov qword ptr [r12 + 0x180], rbx
    *(uint64_t*)0x7fff001fefc0 = v8964;

    // 0x1810a40ee: mov qword ptr [r12 + 0x188], r9
    *(uint64_t*)0x7fff001fefc8 = v8972;

    // 0x1810a410c: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9018;

    // 0x1810a41ba: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9193;

    // 0x1810a425b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9370;

    // 0x1810a426d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9389;

    // 0x1810a4275: mov qword ptr [r12 + 0x1b0], r9
    *(uint64_t*)0x7fff001feff0 = v9270;

    // 0x180d7db6a: push rbp
    *(uint8_t*)0x7fff001fee37 = t937;
    *(uint8_t*)0x7fff001fee36 = t938;
    *(uint8_t*)0x7fff001fee35 = t939;
    *(uint8_t*)0x7fff001fee34 = t940;
    *(uint8_t*)0x7fff001fee33 = t941;
    *(uint8_t*)0x7fff001fee32 = t942;
    *(uint8_t*)0x7fff001fee31 = t943;
    *(uint64_t*)0x7fff001fee30 = v9587;

    // 0x180d7db7a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v9614;

    // 0x180d7dbbd: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xcfbfeac5c57661c5;

    // 0x180d7dbce: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xcfbfeac5c57661c6;

    // 0x180d7dbe1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t944;
    *(uint8_t*)0x7fff001fed06 = t945;
    *(uint8_t*)0x7fff001fed05 = t946;
    *(uint8_t*)0x7fff001fed04 = t947;
    *(uint8_t*)0x7fff001fed03 = t948;
    *(uint8_t*)0x7fff001fed02 = t949;
    *(uint8_t*)0x7fff001fed01 = t950;
    *(uint64_t*)0x7fff001fed00 = v9698;

    // 0x180d7dbf4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1b9c7b2b7e1a66ce;

    // 0x180d7dc05: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1b9c7b2b7e1a66cd;

    // 0x180d7dc11: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9742;

    // 0x180d7dc3d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t951;
    *(uint8_t*)0x7fff001fecf6 = t952;
    *(uint8_t*)0x7fff001fecf5 = t953;
    *(uint8_t*)0x7fff001fecf4 = t954;
    *(uint8_t*)0x7fff001fecf3 = t955;
    *(uint8_t*)0x7fff001fecf2 = t956;
    *(uint8_t*)0x7fff001fecf1 = t957;
    *(uint64_t*)0x7fff001fecf0 = v9784;

    // 0x180d7dc51: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9805;

    // 0x180d7dc6d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t958;
    *(uint8_t*)0x7fff001fece6 = t959;
    *(uint8_t*)0x7fff001fece5 = t960;
    *(uint8_t*)0x7fff001fece4 = t961;
    *(uint8_t*)0x7fff001fece3 = t962;
    *(uint8_t*)0x7fff001fece2 = t963;
    *(uint8_t*)0x7fff001fece1 = t964;
    *(uint64_t*)0x7fff001fece0 = v9835;

    // 0x180d7dc7c: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t965;
    *(uint8_t*)0x7fff001fecce = t966;
    *(uint8_t*)0x7fff001feccd = t967;
    *(uint8_t*)0x7fff001feccc = t968;
    *(uint8_t*)0x7fff001feccb = t969;
    *(uint8_t*)0x7fff001fecca = t970;
    *(uint8_t*)0x7fff001fecc9 = t971;
    *(uint64_t*)0x7fff001fecc8 = v9854;

    // 0x180d7dc87: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t972;
    *(uint8_t*)0x7fff001fed86 = t973;
    *(uint8_t*)0x7fff001fed85 = t974;
    *(uint8_t*)0x7fff001fed84 = t975;
    *(uint8_t*)0x7fff001fed83 = t976;
    *(uint8_t*)0x7fff001fed82 = t977;
    *(uint8_t*)0x7fff001fed81 = t978;
    *(uint64_t*)0x7fff001fed80 = v9873;

    // 0x180d7dc93: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t979;
    *(uint8_t*)0x7fff001fee1e = t980;
    *(uint8_t*)0x7fff001fee1d = t981;
    *(uint8_t*)0x7fff001fee1c = t982;
    *(uint8_t*)0x7fff001fee1b = t983;
    *(uint8_t*)0x7fff001fee1a = t984;
    *(uint8_t*)0x7fff001fee19 = t985;
    *(uint64_t*)0x7fff001fee18 = v9886;

    // 0x180d7dc9c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t986;
    *(uint8_t*)0x7fff001fee26 = t987;
    *(uint8_t*)0x7fff001fee25 = t988;
    *(uint8_t*)0x7fff001fee24 = t989;
    *(uint8_t*)0x7fff001fee23 = t990;
    *(uint8_t*)0x7fff001fee22 = t991;
    *(uint8_t*)0x7fff001fee21 = t992;
    *(uint64_t*)0x7fff001fee20 = v9899;

    // 0x180d7dca5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t993;
    *(uint8_t*)0x7fff001fee0e = t994;
    *(uint8_t*)0x7fff001fee0d = t995;
    *(uint8_t*)0x7fff001fee0c = t996;
    *(uint8_t*)0x7fff001fee0b = t997;
    *(uint8_t*)0x7fff001fee0a = t998;
    *(uint8_t*)0x7fff001fee09 = t999;
    *(uint64_t*)0x7fff001fee08 = v9912;

    // 0x180d7dcb1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t1000;
    *(uint8_t*)0x7fff001fed2e = t1001;
    *(uint8_t*)0x7fff001fed2d = t1002;
    *(uint8_t*)0x7fff001fed2c = t1003;
    *(uint8_t*)0x7fff001fed2b = t1004;
    *(uint8_t*)0x7fff001fed2a = t1005;
    *(uint8_t*)0x7fff001fed29 = t1006;
    *(uint64_t*)0x7fff001fed28 = v9925;

    // 0x180d7dcc8: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t1007;
    *(uint8_t*)0x7fff001fecfe = t1008;
    *(uint8_t*)0x7fff001fecfd = t1009;
    *(uint8_t*)0x7fff001fecfc = t1010;
    *(uint8_t*)0x7fff001fecfb = t1011;
    *(uint8_t*)0x7fff001fecfa = t1012;
    *(uint8_t*)0x7fff001fecf9 = t1013;
    *(uint64_t*)0x7fff001fecf8 = v9940;

    // 0x180d7dcdf: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t1014;
    *(uint8_t*)0x7fff001fecee = t1015;
    *(uint8_t*)0x7fff001feced = t1016;
    *(uint8_t*)0x7fff001fecec = t1017;
    *(uint8_t*)0x7fff001feceb = t1018;
    *(uint8_t*)0x7fff001fecea = t1019;
    *(uint8_t*)0x7fff001fece9 = t1020;
    *(uint64_t*)0x7fff001fece8 = v9955;

    // 0x180d7dcee: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9968;

    // 0x180d7dcfd: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x7;
    *(uint8_t*)0x7fff001fecd6 = 0xb3;
    *(uint8_t*)0x7fff001fecd5 = 0x82;
    *(uint8_t*)0x7fff001fecd4 = 0xce;
    *(uint8_t*)0x7fff001fecd3 = 0xf1;
    *(uint8_t*)0x7fff001fecd2 = 0xee;
    *(uint8_t*)0x7fff001fecd1 = 0xb4;
    *(uint64_t*)0x7fff001fecd0 = v9981;

    // 0x180d7dd0c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xf2;
    *(uint8_t*)0x7fff001fed0e = 0x99;
    *(uint8_t*)0x7fff001fed0d = 0x2;
    *(uint8_t*)0x7fff001fed0c = 0x9a;
    *(uint8_t*)0x7fff001fed0b = 0x7b;
    *(uint8_t*)0x7fff001fed0a = 0x9e;
    *(uint8_t*)0x7fff001fed09 = 0x95;
    *(uint64_t*)0x7fff001fed08 = v9994;

    // 0x180d7dd1b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v10007;

    // 0x180d7dd87: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10122;

    // 0x180d7ddba: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10189;

    // 0x180d7dddd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x703850581dd9bb6b;

    // 0x180d7dde3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10249;

    // 0x180d7ddf6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x703850581dd9bb6c;

    // 0x180d7ddfc: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10279;

    // 0x180d7de33: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v10363;

    // 0x180d7de5e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10421;

    // 0x180d7df3f: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t1021;
    *(uint8_t*)0x7fff001fecde = t1022;
    *(uint8_t*)0x7fff001fecdd = t1023;
    *(uint8_t*)0x7fff001fecdc = t1024;
    *(uint8_t*)0x7fff001fecdb = t1025;
    *(uint8_t*)0x7fff001fecda = t1026;
    *(uint8_t*)0x7fff001fecd9 = t1027;
    *(uint64_t*)0x7fff001fecd8 = v10682;

    // 0x180d7df76: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8169;

    // 0x180d7df9d: cmp r12, rcx
    *(bytes<0>*)<sym> = t1028;

    // 0x180d7dfc8: and edx, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x180d7dfca: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t1030;
    *(uint8_t*)0x7fff001fedb6 = t1031;
    *(uint8_t*)0x7fff001fedb5 = t1032;
    *(uint8_t*)0x7fff001fedb4 = t1033;
    *(uint8_t*)0x7fff001fedb3 = t1034;
    *(uint8_t*)0x7fff001fedb2 = t1035;
    *(uint8_t*)0x7fff001fedb1 = t1036;
    *(uint64_t*)0x7fff001fedb0 = v10855;

    // 0x180d7e057: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x180d7e060: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0x4e;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0xb7;
    *(uint8_t*)0x7fff001fedbb = 0x71;
    *(uint8_t*)0x7fff001fedba = 0xd6;
    *(uint8_t*)0x7fff001fedb9 = 0x23;
    *(uint64_t*)0x7fff001fedb8 = v9627;

    // 0x180d7e066: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11050;

    // 0x180d7e091: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10022;

    // 0x180d7e0c7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x66a45c81beba1da;

    // 0x180d7e0db: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11183;

    // 0x180d7e10e: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x13;
    *(uint8_t*)0x7fff001fed16 = 0xb1;
    *(uint8_t*)0x7fff001fed15 = 0x17;
    *(uint8_t*)0x7fff001fed14 = 0xe4;
    *(uint8_t*)0x7fff001fed13 = 0x1b;
    *(uint8_t*)0x7fff001fed12 = 0xf1;
    *(uint8_t*)0x7fff001fed11 = 0x22;
    *(uint64_t*)0x7fff001fed10 = v11254;

    // 0x180d7e1da: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x10;
    *(uint8_t*)0x7fff001fed4e = 0x9;
    *(uint8_t*)0x7fff001fed4d = 0xc1;
    *(uint8_t*)0x7fff001fed4c = 0x35;
    *(uint8_t*)0x7fff001fed4b = 0x9f;
    *(uint8_t*)0x7fff001fed4a = 0x6;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v11473;

    // 0x180d7e1f8: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xae;
    *(uint8_t*)0x7fff001fed46 = 0x6d;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0x5b;
    *(uint8_t*)0x7fff001fed42 = 0xb;
    *(uint8_t*)0x7fff001fed41 = 0x9;
    *(uint64_t*)0x7fff001fed40 = v11513;

    // 0x180d7e219: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11552;

    // 0x180d7e23d: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11324;

    // 0x180d7e26d: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v11635;

    // 0x180d7e28b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x31;
    *(uint8_t*)0x7fff001fed56 = 0x94;
    *(uint8_t*)0x7fff001fed55 = 0x54;
    *(uint8_t*)0x7fff001fed54 = 0x1b;
    *(uint8_t*)0x7fff001fed53 = 0x8d;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0x55;
    *(uint64_t*)0x7fff001fed50 = v11675;

    // 0x180d7e2a2: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11699;

    // 0x180d7e2d8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x9;
    *(uint8_t*)0x7fff001fed1e = 0xe8;
    *(uint8_t*)0x7fff001fed1d = 0x68;
    *(uint8_t*)0x7fff001fed1c = 0x8b;
    *(uint8_t*)0x7fff001fed1b = 0x6;
    *(uint8_t*)0x7fff001fed1a = 0x37;
    *(uint8_t*)0x7fff001fed19 = 0x8a;
    *(uint64_t*)0x7fff001fed18 = v11768;

    // 0x180d7e2e8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v11565;

    // 0x180d7e3c5: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12047;

    // 0x180d7e40a: mov byte ptr [rcx + r15], r11b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180d7e424: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2edc3869684b6442;

    // 0x180d7e439: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12162;

    // 0x180d7e451: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12179;

    // 0x180d7e495: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x95;
    *(uint8_t*)0x7fff001feddd = 0xc7;
    *(uint8_t*)0x7fff001feddc = 0x66;
    *(uint8_t*)0x7fff001feddb = 0x71;
    *(uint8_t*)0x7fff001fedda = 0xaa;
    *(uint8_t*)0x7fff001fedd9 = 0xc9;
    *(uint64_t*)0x7fff001fedd8 = v12258;

    // 0x180d7e4c4: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12205;

    // 0x180d7e4d8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t1037;
    *(uint8_t*)0x7fff001fedf6 = t1038;
    *(uint8_t*)0x7fff001fedf5 = t1039;
    *(uint8_t*)0x7fff001fedf4 = t1040;
    *(uint8_t*)0x7fff001fedf3 = t1041;
    *(uint8_t*)0x7fff001fedf2 = t1042;
    *(uint8_t*)0x7fff001fedf1 = t1043;
    *(uint64_t*)0x7fff001fedf0 = v12361;

    // 0x180d7e57f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12519;

    // 0x180d7e5a5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12569;

    // 0x180d7e5ac: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1044;
    *(uint8_t*)0x7fff001fedee = t1045;
    *(uint8_t*)0x7fff001feded = t1046;
    *(uint8_t*)0x7fff001fedec = t1047;
    *(uint8_t*)0x7fff001fedeb = t1048;
    *(uint8_t*)0x7fff001fedea = t1049;
    *(uint8_t*)0x7fff001fede9 = t1050;
    *(uint64_t*)0x7fff001fede8 = v12591;

    // 0x180d7e5c6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v12629;

    // 0x180d7e630: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12788;

    // 0x180d7e6c0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v12959;

    // 0x180d7e825: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1051;
    *(uint8_t*)0x7fff001fee46 = t1052;
    *(uint8_t*)0x7fff001fee45 = t1053;
    *(uint8_t*)0x7fff001fee44 = t1054;
    *(uint8_t*)0x7fff001fee43 = t1055;
    *(uint8_t*)0x7fff001fee42 = t1056;
    *(uint8_t*)0x7fff001fee41 = t1057;
    *(uint64_t*)0x7fff001fee40 = v13340;

    // 0x180d7e82d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1058;
    *(uint8_t*)0x7fff001fee4e = t1059;
    *(uint8_t*)0x7fff001fee4d = t1060;
    *(uint8_t*)0x7fff001fee4c = t1061;
    *(uint8_t*)0x7fff001fee4b = t1062;
    *(uint8_t*)0x7fff001fee4a = t1063;
    *(uint8_t*)0x7fff001fee49 = t1064;
    *(uint64_t*)0x7fff001fee48 = v13353;

    // 0x180d7e832: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13223;

    // 0x180d7e83b: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13377;

    // 0x180d7e840: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1065;
    *(uint8_t*)0x7fff001feec6 = t1066;
    *(uint8_t*)0x7fff001feec5 = t1067;
    *(uint8_t*)0x7fff001feec4 = t1068;
    *(uint8_t*)0x7fff001feec3 = t1069;
    *(uint8_t*)0x7fff001feec2 = t1070;
    *(uint8_t*)0x7fff001feec1 = t1071;
    *(uint64_t*)0x7fff001feec0 = v13120;

    // 0x180d7e848: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t1072;
    *(uint8_t*)0x7fff001feee6 = t1073;
    *(uint8_t*)0x7fff001feee5 = t1074;
    *(uint8_t*)0x7fff001feee4 = t1075;
    *(uint8_t*)0x7fff001feee3 = t1076;
    *(uint8_t*)0x7fff001feee2 = t1077;
    *(uint8_t*)0x7fff001feee1 = t1078;
    *(uint64_t*)0x7fff001feee0 = v13175;

    // 0x180d7e850: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t1079;
    *(uint8_t*)0x7fff001feefe = t1080;
    *(uint8_t*)0x7fff001feefd = t1081;
    *(uint8_t*)0x7fff001feefc = t1082;
    *(uint8_t*)0x7fff001feefb = t1083;
    *(uint8_t*)0x7fff001feefa = t1084;
    *(uint8_t*)0x7fff001feef9 = t1085;
    *(uint64_t*)0x7fff001feef8 = v13213;

    // 0x180d7e858: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v13303;

    // 0x180d7e876: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0xca;
    *(uint8_t*)0x7fff001fee25 = 0xe0;
    *(uint8_t*)0x7fff001fee24 = 0x4;
    *(uint8_t*)0x7fff001fee23 = 0xe7;
    *(uint8_t*)0x7fff001fee22 = 0x53;
    *(uint8_t*)0x7fff001fee21 = 0xc7;
    *(uint64_t*)0x7fff001fee20 = v13452;

    // 0x180d7e883: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13475;

    // 0x180d7e895: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1086;
    *(uint8_t*)0x7fff001fef36 = t1087;
    *(uint8_t*)0x7fff001fef35 = t1088;
    *(uint8_t*)0x7fff001fef34 = t1089;
    *(uint8_t*)0x7fff001fef33 = t1090;
    *(uint8_t*)0x7fff001fef32 = t1091;
    *(uint8_t*)0x7fff001fef31 = t1092;
    *(uint64_t*)0x7fff001fef30 = v13499;

    // 0x180d7e8d2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1093;
    *(uint8_t*)0x7fff001fedce = t1094;
    *(uint8_t*)0x7fff001fedcd = t1095;
    *(uint8_t*)0x7fff001fedcc = t1096;
    *(uint8_t*)0x7fff001fedcb = t1097;
    *(uint8_t*)0x7fff001fedca = t1098;
    *(uint8_t*)0x7fff001fedc9 = t1099;
    *(uint64_t*)0x7fff001fedc8 = v13551;

    // 0x180d7e8ee: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13582;

    // 0x180d7e921: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1100;
    *(uint8_t*)0x7fff001fef66 = t1101;
    *(uint8_t*)0x7fff001fef65 = t1102;
    *(uint8_t*)0x7fff001fef64 = t1103;
    *(uint8_t*)0x7fff001fef63 = t1104;
    *(uint8_t*)0x7fff001fef62 = t1105;
    *(uint8_t*)0x7fff001fef61 = t1106;
    *(uint64_t*)0x7fff001fef60 = v13643;

    // 0x180d7ea6a: mov qword ptr [rax + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13998;

    // 0x180d7ea81: mov qword ptr [rax + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1107;
    *(uint8_t*)0x7fff001fefbe = t1108;
    *(uint8_t*)0x7fff001fefbd = t1109;
    *(uint8_t*)0x7fff001fefbc = t1110;
    *(uint8_t*)0x7fff001fefbb = t1111;
    *(uint8_t*)0x7fff001fefba = t1112;
    *(uint8_t*)0x7fff001fefb9 = t1113;
    *(uint64_t*)0x7fff001fefb8 = v14025;

    // 0x180d7eb36: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1114;
    *(uint8_t*)0x7fff001fefde = t1115;
    *(uint8_t*)0x7fff001fefdd = t1116;
    *(uint8_t*)0x7fff001fefdc = t1117;
    *(uint8_t*)0x7fff001fefdb = t1118;
    *(uint8_t*)0x7fff001fefda = t1119;
    *(uint8_t*)0x7fff001fefd9 = t1120;
    *(uint64_t*)0x7fff001fefd8 = v14227;

    // 0x180d7eb78: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14294;

    // 0x180d7eb8a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14313;

    // 0x180d7eba6: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1121;
    *(uint8_t*)0x7fff001feff6 = t1122;
    *(uint8_t*)0x7fff001feff5 = t1123;
    *(uint8_t*)0x7fff001feff4 = t1124;
    *(uint8_t*)0x7fff001feff3 = t1125;
    *(uint8_t*)0x7fff001feff2 = t1126;
    *(uint8_t*)0x7fff001feff1 = t1127;
    *(uint64_t*)0x7fff001feff0 = v14336;

    // 0x1803aff66: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1803aff6b;

    // 0x1803aff73: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1803aff78;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t1128;
    *(uint8_t*)0x7fff001feff6 = t1129;
    *(uint8_t*)0x7fff001feff5 = t1130;
    *(uint8_t*)0x7fff001feff4 = t1131;
    *(uint8_t*)0x7fff001feff3 = t1132;
    *(uint8_t*)0x7fff001feff2 = t1133;
    *(uint8_t*)0x7fff001feff1 = t1134;
    *(uint64_t*)0x7fff001feff0 = v14499;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t1135;
    *(uint8_t*)0x7fff001fefee = t1136;
    *(uint8_t*)0x7fff001fefed = t1137;
    *(uint8_t*)0x7fff001fefec = t1138;
    *(uint8_t*)0x7fff001fefeb = t1139;
    *(uint8_t*)0x7fff001fefea = t1140;
    *(uint8_t*)0x7fff001fefe9 = t1141;
    *(uint64_t*)0x7fff001fefe8 = v14503;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1142;
    *(uint8_t*)0x7fff001fefe6 = t1143;
    *(uint8_t*)0x7fff001fefe5 = t1144;
    *(uint8_t*)0x7fff001fefe4 = t1145;
    *(uint8_t*)0x7fff001fefe3 = t1146;
    *(uint8_t*)0x7fff001fefe2 = t1147;
    *(uint8_t*)0x7fff001fefe1 = t1148;
    *(uint64_t*)0x7fff001fefe0 = v14523;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14513;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1149;
    *(uint8_t*)0x7fff001fefd6 = t1150;
    *(uint8_t*)0x7fff001fefd5 = t1151;
    *(uint8_t*)0x7fff001fefd4 = t1152;
    *(uint8_t*)0x7fff001fefd3 = t1153;
    *(uint8_t*)0x7fff001fefd2 = t1154;
    *(uint8_t*)0x7fff001fefd1 = t1155;
    *(uint64_t*)0x7fff001fefd0 = v14519;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1156;
    *(uint8_t*)0x7fff001fefce = t1157;
    *(uint8_t*)0x7fff001fefcd = t1158;
    *(uint8_t*)0x7fff001fefcc = t1159;
    *(uint8_t*)0x7fff001fefcb = t1160;
    *(uint8_t*)0x7fff001fefca = t1161;
    *(uint8_t*)0x7fff001fefc9 = t1162;
    *(uint64_t*)0x7fff001fefc8 = v14477;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1163;
    *(uint8_t*)0x7fff001fefc6 = t1164;
    *(uint8_t*)0x7fff001fefc5 = t1165;
    *(uint8_t*)0x7fff001fefc4 = t1166;
    *(uint8_t*)0x7fff001fefc3 = t1167;
    *(uint8_t*)0x7fff001fefc2 = t1168;
    *(uint8_t*)0x7fff001fefc1 = t1169;
    *(uint64_t*)0x7fff001fefc0 = v14533;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1170;
    *(uint8_t*)0x7fff001fefbe = t1171;
    *(uint8_t*)0x7fff001fefbd = t1172;
    *(uint8_t*)0x7fff001fefbc = t1173;
    *(uint8_t*)0x7fff001fefbb = t1174;
    *(uint8_t*)0x7fff001fefba = t1175;
    *(uint8_t*)0x7fff001fefb9 = t1176;
    *(uint64_t*)0x7fff001fefb8 = v14511;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint32_t*)0x7fff001fef40 = 0x0;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint32_t*)0x7fff001fef7c = 0x0;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234277ce9: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
