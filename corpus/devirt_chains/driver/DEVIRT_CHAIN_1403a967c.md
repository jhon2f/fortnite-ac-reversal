# Devirtualized pseudocode — chain driver_1403a967c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a967c` |
| seed | `0xb1b7861bb7d43573` |
| insns_emulated | `1601` |
| expected_insns | `1470` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1449 |
| raw mem_writes | 1515 |
| stmts after lifting | 2964 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 23 |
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
    t1 = (v2916 - v2794)
    t2 = (v2926 - v2800)
    t3 = (v2936 + v2928)
    t4 = (v2800 + v2794)
    t5 = (v3142 - v3135)
    t6 = (v3152 + v3144)
    t7 = (v3135 + v2794)
    t8 = (v3236 - v2794)
    t9 = (v3226 + v2918)
   t10 = (v3208 + v2794)
   t11 = (v3336 + v3324)
   t12 = (v3600 ^ v3598)
   t13 = (v3602 * v3598)
   t14 = (v3613 >> 0x3c)
   t15 = (v3622 >> 0x20)
   t16 = (v3624 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t17 = (v3640 ^ v3638)
   t18 = (v3642 * v3638)
   t19 = (v3653 >> 0x3c)
   t20 = (v3662 >> 0x20)
   t21 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t22 = (v3631 ^ v3609)
   t23 = (v3678 * v3598)
   t24 = (v3671 ^ v3649)
   t25 = (v3689 * v3638)
   t26 = (v3702 ^ v3700)
   t27 = (v3704 * v3700)
   t28 = (v3715 >> 0x3c)
   t29 = (v3724 >> 0x20)
   t30 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t31 = (v3733 ^ v3711)
   t32 = (v3740 * v3700)
   t33 = (v3747 ^ v3696)
   t34 = (v3760 ^ v3758)
   t35 = (v3762 * v3758)
   t36 = (v3773 >> 0x3c)
   t37 = (v3782 >> 0x20)
   t38 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t39 = (v3798 ^ v3751)
   t40 = (v3791 ^ v3769)
   t41 = (v3807 * v3758)
   t42 = (v3814 ^ v3696)
   t43 = (v3825 ^ v3818)
   t44 = (v3685 ^ v3696)
   t45 = (v3867 + v3849)
   t46 = (v3827 | v3800)
   t47 = concat(0x0, ((v3889 == 1) ? 0x1 : 0x0))
   t48 = (v3071 ^ v3893)
   t49 = (v3895 * v3893)
   t50 = (v3906 >> 0x3c)
   t51 = (v3915 >> 0x20)
   t52 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
   t53 = (v3924 ^ v3902)
   t54 = (v3931 * v3893)
   t55 = (v3938 ^ v3696)
   t56 = concat(0x0, ((v3964 == 1) ? 0x1 : 0x0))
   t57 = (v3972 ^ v3968)
   t58 = (v3974 * v3968)
   t59 = (v3985 >> 0x3c)
   t60 = (v3994 >> 0x20)
   t61 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t62 = zext<?>(v4021)
   t63 = (v4003 ^ v3981)
   t64 = (v4042 * v3968)
   t65 = (v4055 ^ v4053)
   t66 = (v4057 * v4053)
   t67 = (v4068 >> 0x3c)
   t68 = (v4077 >> 0x20)
   t69 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t70 = (v4086 ^ v4064)
   t71 = (v4093 * v4053)
   t72 = (v4100 ^ v4049)
   t73 = (v4113 ^ v4111)
   t74 = (v4115 * v4111)
   t75 = (v4126 >> 0x3c)
   t76 = (v4135 >> 0x20)
   t77 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t78 = (v4151 ^ v4104)
   t79 = (v4144 ^ v4122)
   t80 = (v4160 * v4111)
   t81 = (v4167 ^ v4049)
   t82 = (v4178 ^ v4171)
   t83 = (v4180 | v4153)
   t84 = (v4196 ^ v4194)
   t85 = (v4198 * v4194)
   t86 = (v4209 >> 0x3c)
   t87 = (v4218 >> 0x20)
   t88 = (v4220 >> (zext<64>(extract<7:0>(v4211)) & 0x3f))
   t89 = (v4227 ^ v4205)
   t90 = (v4234 * v4194)
   t91 = (v4241 ^ v4049)
   t92 = (v4252 ^ v4245)
   t93 = (v3869 * v4029)
   t94 = (v4289 - v4261)
   t95 = (v4254 | v4187)
   t96 = concat(0x0, ((v4315 == 1) ? 0x1 : 0x0))
   t97 = (v4323 ^ v4321)
   t98 = (v4325 * v4321)
   t99 = (v4336 >> 0x3c)
  t100 = (v4345 >> 0x20)
  t101 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
  t102 = zext<?>(v4361)
  t103 = (v4354 ^ v4332)
  t104 = (v4380 * v4321)
  t105 = (v4387 ^ v4049)
  t106 = (v4299 + v4261)
  t107 = (v4406 - v4398)
  t108 = (v4416 + v4408)
  t109 = (v4418 * v4362)
  t110 = (v4426 + v4398)
  t111 = (v4460 - v4430)
  t112 = (v4509 - v4507)
  t113 = (v4573 - v4523)
  t114 = (v4924 - v4430)
  t115 = (v4958 + v4950)
  t116 = (v4430 + v3045)
  t117 = (v5000 + v4992)
  t118 = -(v5118)
  t119 = (v5306 + v2794)
  t120 = (v5342 - v5313)
  t121 = (v5332 + v5344)
  t122 = (v5360 + v3849)
  t123 = (v5362 * v5370)
  t124 = (v5376 - v5372)
  t125 = (v5388 + v5372)
  t126 = (v4391 - v5392)
  t127 = (v5408 + v5400)
  t128 = (v5410 * v5418)
  t129 = (v5424 * v5370)
  t130 = (v5430 + v5426)
  t131 = (v5426 - v5440)
  t132 = (v5463 + v5455)
  t133 = (v5465 * v5418)
  t134 = (v5418 | v5386)
  t135 = (v5488 * v5352)
  t136 = (v5495 + v5313)
  t137 = (v5507 * v5370)
  t138 = (v5509 + v5340)
  t139 = (v5521 - v5499)
  t140 = (v5554 + v5546)
  t141 = (v5420 + v5523)
  t142 = (v5578 + v5392)
  t143 = (v5455 - v5473)
  t144 = (v5615 + v5607)
  t145 = (v5637 + v5629)
  t146 = (v5659 + v5651)
  t147 = (v5681 + v5673)
  t148 = (v5691 - v5570)
  t149 = (v5705 - v5594)
  t150 = -(v5819)
  t151 = (v5861 - v5854)
  t152 = (v5871 + v5863)
  t153 = (v5894 + v5888)
  t154 = (v5921 + v5570)
  t155 = (v5950 + v5586)
  t156 = (v5513 + v5440)
  t157 = (v6000 + v5473)
  t158 = (v6048 + v6040)
  t159 = (v6050 + v5014)
  t160 = (v6130 + v6128)
  t161 = (v6151 + v6128)
  t162 = (v6132 + v2390)
  t163 = (v6180 + v6172)
  t164 = (v6222 ^ v6220)
  t165 = (v6235 - v6224)
  t166 = (v6251 + v6243)
  t167 = concat(0x0, (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0))
  t168 = (v6629 - v6216)
  t169 = (v6650 ^ v6220)
  t170 = (v6642 - v6224)
  t171 = (v6652 + v6659)
  t172 = (v6683 + v6675)
  t173 = (v6685 * v6605)
  t174 = concat(0x0, (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0))
  t175 = (v6741 ^ v6220)
  t176 = (v6743 + v6530)
  t177 = -(v6750)
  t178 = (v6752 + v6204)
  t179 = (v6760 + 0xffffffffffffff18)
  t180 = (v6776 + v6768)
  t181 = (v6743 + v6659)
  t182 = (v6830 - v6693)
  t183 = (v6846 + v6838)
  t184 = (v6856 + v6216)
  t185 = (v6866 + v6693)
  t186 = (v6848 * v6882)
  t187 = (v6874 + v6884)
  t188 = (v6907 ^ v6220)
  t189 = (v6926 - v6909)
  t190 = (v6936 + v6928)
  t191 = (v6950 ^ v6220)
  t192 = (v6952 - v6959)
  t193 = (v6969 + v6961)
  t194 = (v6979 ^ v6220)
  t195 = (v6918 - v6981)
  t196 = (v6996 + v6988)
  t197 = (v6981 - v6959)
  t198 = (v6971 * v7026)
  t199 = (v7018 - v7028)
  t200 = (v7040 + v7032)
  t201 = (v6909 + v6916)
  t202 = (v7058 + v7028)
  t203 = (v7042 * v6882)
  t204 = (v7066 + v7074)
  t205 = (v7210 ^ v6220)
  t206 = (v7413 + v7223)
  t207 = (v7400 - v7415)
  t208 = (v7431 + v7423)
  t209 = (v7441 ^ v6220)
  t210 = (v7443 - v7223)
  t211 = (v7433 * v7026)
  t212 = (v7450 - v7458)
  t213 = (v7470 + v7462)
  t214 = (v7458 + v7415)
  t215 = (v7488 + v7480)
  t216 = (v7472 * v6882)
  t217 = (v7490 + v7498)
  t218 = (v7514 ^ v7512)
  t219 = (v7516 * v7512)
  t220 = (v7527 >> 0x3c)
  t221 = (v7536 >> 0x20)
  t222 = (v7538 >> (zext<64>(extract<7:0>(v7529)) & 0x3f))
  t223 = (v7545 ^ v7523)
  t224 = (v7561 ^ v7559)
  t225 = (v7563 * v7559)
  t226 = (v7574 >> 0x3c)
  t227 = (v7583 >> 0x20)
  t228 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t229 = (v7552 * v7512)
  t230 = (v7592 ^ v7570)
  t231 = (v7603 * v7559)
  t232 = (v7616 ^ v7614)
  t233 = (v7618 * v7614)
  t234 = (v7629 >> 0x3c)
  t235 = (v7638 >> 0x20)
  t236 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t237 = (v7647 ^ v7625)
  t238 = (v7654 * v7614)
  t239 = (v7661 ^ v7599)
  t240 = (v7672 ^ v7665)
  t241 = (v7683 ^ v7681)
  t242 = (v7685 * v7681)
  t243 = (v7696 >> 0x3c)
  t244 = (v7705 >> 0x20)
  t245 = (v7707 >> (zext<64>(extract<7:0>(v7698)) & 0x3f))
  t246 = (v7714 ^ v7692)
  t247 = (v7721 * v7681)
  t248 = (v7728 ^ v7599)
  t249 = (v7739 ^ v7732)
  t250 = (v7610 ^ v7599)
  t251 = (v7766 + v7748)
  t252 = (v7741 | v7674)
  t253 = concat(0x0, ((v7788 == 1) ? 0x1 : 0x0))
  t254 = (v7904 ^ v7902)
  t255 = (v7906 * v7902)
  t256 = (v7917 >> 0x3c)
  t257 = (v7926 >> 0x20)
  t258 = (v7928 >> (zext<64>(extract<7:0>(v7919)) & 0x3f))
  t259 = (v7935 ^ v7913)
  t260 = (v7955 * v7902)
  t261 = (v7962 ^ v7599)
  t262 = concat(0x0, ((v7988 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v8032)
  t264 = (v7768 * v8033)
  t265 = (v8084 - v8080)
  t266 = (v8094 + v8086)
  t267 = (v8118 ^ v8116)
  t268 = (v8120 * v8116)
  t269 = (v8131 >> 0x3c)
  t270 = (v8140 >> 0x20)
  t271 = (v8142 >> (zext<64>(extract<7:0>(v8133)) & 0x3f))
  t272 = (v8149 ^ v8127)
  t273 = (v8165 ^ v8163)
  t274 = (v8167 * v8163)
  t275 = (v8178 >> 0x3c)
  t276 = (v8187 >> 0x20)
  t277 = (v8189 >> (zext<64>(extract<7:0>(v8180)) & 0x3f))
  t278 = (v8156 * v8116)
  t279 = (v8196 ^ v8174)
  t280 = (v8207 * v8163)
  t281 = (v8214 ^ v8203)
  t282 = (v8227 ^ v8225)
  t283 = (v8229 * v8225)
  t284 = (v8240 >> 0x3c)
  t285 = (v8249 >> 0x20)
  t286 = (v8251 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t287 = (v8265 ^ v8218)
  t288 = (v8258 ^ v8236)
  t289 = (v8274 * v8225)
  t290 = (v8281 ^ v8203)
  t291 = (v8292 ^ v8285)
  t292 = (v8294 | v8267)
  t293 = (v8310 ^ v8308)
  t294 = (v8312 * v8308)
  t295 = (v8323 >> 0x3c)
  t296 = (v8332 >> 0x20)
  t297 = (v8334 >> (zext<64>(extract<7:0>(v8325)) & 0x3f))
  t298 = (v8341 ^ v8319)
  t299 = (v8348 * v8308)
  t300 = (v8355 ^ v8203)
  t301 = (v8366 ^ v8359)
  t302 = zext<?>(v8377)
  t303 = zext<?>(v8382)
  t304 = (v8401 - v8108)
  t305 = (v8403 * v8383)
  t306 = (v8368 | v8301)
  t307 = concat(0x0, ((v8427 == 1) ? 0x1 : 0x0))
  t308 = (v7510 ^ v8431)
  t309 = (v8433 * v8431)
  t310 = (v8444 >> 0x3c)
  t311 = (v8453 >> 0x20)
  t312 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t313 = zext<?>(v8469)
  t314 = (v8462 ^ v8440)
  t315 = (v8488 * v8431)
  t316 = (v8495 ^ v8203)
  t317 = (v8517 - v8108)
  t318 = (v8519 - v8411)
  t319 = (v8535 + v8527)
  t320 = (v8537 * v8470)
  t321 = zext<?>(v8549)
  t322 = concat(extract<63:8>(v8550), (extract<7:0>(v8375) & (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0)))
  t323 = (v8411 + v8545)
  t324 = (v8561 + v8108)
  t325 = (v8582 - v8574)
  t326 = zext<?>(v8593)
  t327 = (v8584 * v8594)
  t328 = (v8574 + v8607)
  t329 = (v8621 ^ v8619)
  t330 = (v8623 * v8619)
  t331 = (v8634 >> 0x3c)
  t332 = (v8643 >> 0x20)
  t333 = (v8645 >> (zext<64>(extract<7:0>(v8636)) & 0x3f))
  t334 = (v8659 - v8611)
  t335 = (v8652 ^ v8630)
  t336 = (v8669 * v8619)
  t337 = (v8682 ^ v8680)
  t338 = (v8684 * v8680)
  t339 = (v8695 >> 0x3c)
  t340 = (v8704 >> 0x20)
  t341 = (v8706 >> (zext<64>(extract<7:0>(v8697)) & 0x3f))
  t342 = (v8713 ^ v8691)
  t343 = (v8720 * v8680)
  t344 = (v8676 ^ v8727)
  t345 = (v8738 ^ v8731)
  t346 = (v8749 ^ v8747)
  t347 = (v8751 * v8747)
  t348 = (v8762 >> 0x3c)
  t349 = (v8771 >> 0x20)
  t350 = (v8773 >> (zext<64>(extract<7:0>(v8764)) & 0x3f))
  t351 = (v8780 ^ v8758)
  t352 = (v8787 * v8747)
  t353 = (v8794 ^ v8727)
  t354 = (v8805 ^ v8798)
  t355 = zext<?>(v8816)
  t356 = concat(extract<63:8>(v8817), 0x0)
  t357 = (v8807 | v8740)
  t358 = concat(extract<63:8>(v8740), ((v8848 == 1) ? 0x1 : 0x0))
  t359 = concat(extract<63:8>(v8740), (((v8848 == 1) ? 0x1 : 0x0) & (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0)))
  t360 = (v8861 ^ v8859)
  t361 = (v8863 * v8859)
  t362 = (v8874 >> 0x3c)
  t363 = (v8883 >> 0x20)
  t364 = (v8885 >> (zext<64>(extract<7:0>(v8876)) & 0x3f))
  t365 = (v8892 ^ v8870)
  t366 = (v8899 * v8859)
  t367 = (v8906 ^ v8727)
  t368 = concat(0x0, ((v8925 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v8932)
  t370 = zext<?>(v8935)
  t371 = (v7855 ^ v8943)
  t372 = (v8945 * v8943)
  t373 = (v8956 >> 0x3c)
  t374 = (v8965 >> 0x20)
  t375 = (v8967 >> (zext<64>(extract<7:0>(v8958)) & 0x3f))
  t376 = (v8974 ^ v8952)
  t377 = (v8981 * v8943)
  t378 = (v8988 ^ v8727)
  t379 = (v8992 - v8108)
  t380 = (v8999 - v8411)
  t381 = (v9007 - v8545)
  t382 = (v9015 - v8607)
  t383 = (v9039 + v9031)
  t384 = (v8108 + v7790)
  t385 = (v9049 + v8561)
  t386 = (v9057 + v8607)
  t387 = (v9081 + v9073)
  t388 = zext<?>(v9093)
  t389 = concat(extract<63:8>(v9094), (extract<7:0>(v9091) ^ 0x2f))
  t390 = concat(extract<63:8>(v9094), ((extract<7:0>(v9091) ^ 0x2f) + 0xbe))
  t391 = (v9041 * v8936)
  t392 = (v9083 + v9122)
  t393 = (v9168 * v9147)
  t394 = (v9174 | v8383)
  t395 = (v9176 | v9194)
  t396 = -(v9170)
  t397 = (v9213 * v9196)
  t398 = (v9233 - v9170)
  t399 = (v9225 + v9221)
  t400 = (v9235 - v9221)
  t401 = (v9251 * v9263)
  t402 = (v9281 + v9243)
  t403 = (v9317 ^ v9091)
  t404 = (v9328 - v9319)
  t405 = (v9338 + v9330)
  t406 = (v9350 | v9194)
  t407 = (v9357 | v9366)
  t408 = (v9377 | v9368)
  t409 = (v9391 + v9319)
  t410 = (v9340 * v9384)
  t411 = (v9393 + v9401)
  t412 = (v9527 * v9384)
  t413 = (v9558 ^ v9326)
  t414 = (v9569 - v9562)
  t415 = (v9595 + v9571)
  t416 = (v9613 * v9587)
  t417 = (v9597 - v9615)
  t418 = (v9619 * v9366)
  t419 = (v9605 - v9615)
  t420 = (v9615 + v9627)
  t421 = (v9631 - v9627)
  t422 = (v9587 - v9639)
  t423 = (v9562 + v9639)
  t424 = (v9671 * v9364)
  t425 = (v9647 - v9673)
  t426 = (v9655 - v9673)
  t427 = (v9663 + v9673)
  t428 = (v9721 + v9713)
  t429 = (v9705 * v8936)
  t430 = (v9723 + v9731)
  t431 = concat(0x0, (0x1 | ((v6701 == 1) ? 0x1 : 0x0)))
  t432 = zext<?>(v9777)
  t433 = (v9778 | v8936)
  t434 = (v9780 * v7191)
  t435 = (v9812 ^ v9560)
  t436 = (v9823 + v9816)
  t437 = (v9161 * v9837)
  t438 = (v9857 - v9849)
  t439 = (v9825 + v9859)
  t440 = (v9867 * v9366)
  t441 = (v9879 ^ v9814)
  t442 = (v9881 - v9849)
  t443 = (v9888 - v9875)
  t444 = (v9904 + v9896)
  t445 = (v9845 + v9875)
  t446 = (v9922 - v9914)
  t447 = (v9906 * v9364)
  t448 = (v9924 - v9932)
  t449 = (v9938 * v9263)
  t450 = (v9875 + v9849)
  t451 = (v9950 + v9932)
  t452 = (v9958 + v9946)
  t453 = (v9985 + v9987)
  t454 = (v10007 + v9999)
  t455 = (v10009 + v8062)
  t456 = (v10027 + v9999)
  t457 = (v10029 + v10025)
  t458 = (v10059 + v10051)
  t459 = (v10061 * v10085)
  t460 = (v10077 - v10087)
  t461 = (v10107 + v10099)
  t462 = (v9989 + v7748)
  t463 = (v10161 * v10163)
  t464 = (v10169 * v10163)
  t465 = (v10175 + v10171)
  t466 = (v10197 + v10189)
  t467 = (v10199 * v8383)
  t468 = (v10189 - v10207)
  t469 = (v10219 + v10211)
  t470 = (v10221 * v10085)
  t471 = (v10211 - v10229)
  t472 = (v10233 + v10241)
  t473 = (v10243 * v9936)
  t474 = (v10233 - v10245)
  t475 = (v10257 + v10249)
  t476 = (v10271 + v10241)
  t477 = (v10279 * v9787)
  t478 = (v10165 + v10025)
  t479 = (v10299 + v10207)
  t480 = (v10307 + v10229)
  t481 = (v10315 + v10245)
  t482 = (v10331 + v10287)
  t483 = (v10347 + v10339)
  t484 = (v10349 + v9126)
  t485 = (v10533 * v10531)
  t486 = (v10539 >> 0x20)
  t487 = (v10548 >> 0x3c)
  t488 = (v10541 >> (zext<64>(extract<7:0>(v10550)) & 0x3f))
  t489 = (v10557 ^ v10535)
  t490 = (v10566 * v10531)
  t491 = (v10573 ^ v10527)
  t492 = (v10529 << 0x30)
  t493 = (v10584 | v10423)
  t494 = (v10598 * v10577)
  t495 = -(v10600)
  t496 = (v10616 * v10577)
  t497 = (v10622 ^ v10527)
  t498 = (v10624 ^ v10618)
  t499 = (v10638 * v10577)
  t500 = (v10644 - v10640)
  t501 = (v10710 * v10708)
  t502 = (v10716 >> 0x20)
  t503 = (v10725 >> 0x3c)
  t504 = (v10718 >> (zext<64>(extract<7:0>(v10727)) & 0x3f))
  t505 = (v10734 ^ v10712)
  t506 = (v10741 * v10708)
  t507 = (v10748 ^ v10706)
  t508 = (v10759 * v10752)
  t509 = (v10765 ^ v10761)
  t510 = (v10774 * v10752)
  t511 = (v10780 ^ v10776)
  t512 = (v10789 * v10752)
  t513 = (v10795 ^ v10791)
  t514 = (v10814 * v10704)
  t515 = extract<127:64>((zext<?>(v10814) * zext<?>(v10704)))
  t516 = extract<63:0>(bvudiv(concat(v10817, v10816), 0x0))
  t517 = extract<63:0>(bvurem(concat(v10817, v10816), 0x0))
  t518 = extract<63:56>(v2048)
  t519 = extract<55:48>(v2048)
  t520 = extract<47:40>(v2048)
  t521 = extract<39:32>(v2048)
  t522 = extract<31:24>(v2048)
  t523 = extract<23:16>(v2048)
  t524 = extract<15:8>(v2048)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2054)
  t533 = extract<55:48>(v2054)
  t534 = extract<47:40>(v2054)
  t535 = extract<39:32>(v2054)
  t536 = extract<31:24>(v2054)
  t537 = extract<23:16>(v2054)
  t538 = extract<15:8>(v2054)
  t539 = extract<63:56>(v2058)
  t540 = extract<55:48>(v2058)
  t541 = extract<47:40>(v2058)
  t542 = extract<39:32>(v2058)
  t543 = extract<31:24>(v2058)
  t544 = extract<23:16>(v2058)
  t545 = extract<15:8>(v2058)
  t546 = extract<63:56>(v2056)
  t547 = extract<55:48>(v2056)
  t548 = extract<47:40>(v2056)
  t549 = extract<39:32>(v2056)
  t550 = extract<31:24>(v2056)
  t551 = extract<23:16>(v2056)
  t552 = extract<15:8>(v2056)
  t553 = extract<63:56>(v2051)
  t554 = extract<55:48>(v2051)
  t555 = extract<47:40>(v2051)
  t556 = extract<39:32>(v2051)
  t557 = extract<31:24>(v2051)
  t558 = extract<23:16>(v2051)
  t559 = extract<15:8>(v2051)
  t560 = extract<63:56>(v2053)
  t561 = extract<55:48>(v2053)
  t562 = extract<47:40>(v2053)
  t563 = extract<39:32>(v2053)
  t564 = extract<31:24>(v2053)
  t565 = extract<23:16>(v2053)
  t566 = extract<15:8>(v2053)
  t567 = extract<63:56>(v2055)
  t568 = extract<55:48>(v2055)
  t569 = extract<47:40>(v2055)
  t570 = extract<39:32>(v2055)
  t571 = extract<31:24>(v2055)
  t572 = extract<23:16>(v2055)
  t573 = extract<15:8>(v2055)
  t574 = extract<63:56>(v2057)
  t575 = extract<55:48>(v2057)
  t576 = extract<47:40>(v2057)
  t577 = extract<39:32>(v2057)
  t578 = extract<31:24>(v2057)
  t579 = extract<23:16>(v2057)
  t580 = extract<15:8>(v2057)
  t581 = extract<63:56>(v2403)
  t582 = extract<55:48>(v2403)
  t583 = extract<47:40>(v2403)
  t584 = extract<39:32>(v2403)
  t585 = extract<31:24>(v2403)
  t586 = extract<23:16>(v2403)
  t587 = extract<15:8>(v2403)
  t588 = extract<63:56>(v2059)
  t589 = extract<55:48>(v2059)
  t590 = extract<47:40>(v2059)
  t591 = extract<39:32>(v2059)
  t592 = extract<31:24>(v2059)
  t593 = extract<23:16>(v2059)
  t594 = extract<15:8>(v2059)
  t595 = extract<63:56>(v2049)
  t596 = extract<55:48>(v2049)
  t597 = extract<47:40>(v2049)
  t598 = extract<39:32>(v2049)
  t599 = extract<31:24>(v2049)
  t600 = extract<23:16>(v2049)
  t601 = extract<15:8>(v2049)
  t602 = extract<63:56>(v3026)
  t603 = extract<55:48>(v3026)
  t604 = extract<47:40>(v3026)
  t605 = extract<39:32>(v3026)
  t606 = extract<31:24>(v3026)
  t607 = extract<23:16>(v3026)
  t608 = extract<15:8>(v3026)
  t609 = extract<63:56>(v3058)
  t610 = extract<55:48>(v3058)
  t611 = extract<47:40>(v3058)
  t612 = extract<39:32>(v3058)
  t613 = extract<31:24>(v3058)
  t614 = extract<23:16>(v3058)
  t615 = extract<15:8>(v3058)
  t616 = extract<63:56>(v3073)
  t617 = extract<55:48>(v3073)
  t618 = extract<47:40>(v3073)
  t619 = extract<39:32>(v3073)
  t620 = extract<31:24>(v3073)
  t621 = extract<23:16>(v3073)
  t622 = extract<15:8>(v3073)
  t623 = extract<63:56>(v3101)
  t624 = extract<55:48>(v3101)
  t625 = extract<47:40>(v3101)
  t626 = extract<39:32>(v3101)
  t627 = extract<31:24>(v3101)
  t628 = extract<23:16>(v3101)
  t629 = extract<15:8>(v3101)
  t630 = extract<63:56>(v3114)
  t631 = extract<55:48>(v3114)
  t632 = extract<47:40>(v3114)
  t633 = extract<39:32>(v3114)
  t634 = extract<31:24>(v3114)
  t635 = extract<23:16>(v3114)
  t636 = extract<15:8>(v3114)
  t637 = extract<63:56>(v2794)
  t638 = extract<55:48>(v2794)
  t639 = extract<47:40>(v2794)
  t640 = extract<39:32>(v2794)
  t641 = extract<31:24>(v2794)
  t642 = extract<23:16>(v2794)
  t643 = extract<15:8>(v2794)
  t644 = extract<63:56>(v3344)
  t645 = extract<55:48>(v3344)
  t646 = extract<47:40>(v3344)
  t647 = extract<39:32>(v3344)
  t648 = extract<31:24>(v3344)
  t649 = extract<23:16>(v3344)
  t650 = extract<15:8>(v3344)
  t651 = extract<63:56>(v3849)
  t652 = extract<55:48>(v3849)
  t653 = extract<47:40>(v3849)
  t654 = extract<39:32>(v3849)
  t655 = extract<31:24>(v3849)
  t656 = extract<23:16>(v3849)
  t657 = extract<15:8>(v3849)
  t658 = (v3942 - v3949)
  t659 = (extract<31:0>(v3966) & extract<31:0>(v3891))
  t660 = extract<63:56>(v4022)
  t661 = extract<55:48>(v4022)
  t662 = extract<47:40>(v4022)
  t663 = extract<39:32>(v4022)
  t664 = extract<31:24>(v4021)
  t665 = extract<23:16>(v4021)
  t666 = extract<15:8>(v4021)
  t667 = (extract<31:0>(v4319) & 0x1)
  t668 = extract<63:56>(v4362)
  t669 = extract<55:48>(v4362)
  t670 = extract<47:40>(v4362)
  t671 = extract<39:32>(v4362)
  t672 = extract<31:24>(v4361)
  t673 = extract<23:16>(v4361)
  t674 = extract<15:8>(v4361)
  t675 = extract<63:56>(v5014)
  t676 = extract<55:48>(v5014)
  t677 = extract<47:40>(v5014)
  t678 = extract<39:32>(v5014)
  t679 = extract<31:24>(v5014)
  t680 = extract<23:16>(v5014)
  t681 = extract<15:8>(v5014)
  t682 = extract<63:56>(v5272)
  t683 = extract<55:48>(v5272)
  t684 = extract<47:40>(v5272)
  t685 = extract<39:32>(v5272)
  t686 = extract<31:24>(v5272)
  t687 = extract<23:16>(v5272)
  t688 = extract<15:8>(v5272)
  t689 = extract<63:56>(v5440)
  t690 = extract<55:48>(v5440)
  t691 = extract<47:40>(v5440)
  t692 = extract<39:32>(v5440)
  t693 = extract<31:24>(v5440)
  t694 = extract<23:16>(v5440)
  t695 = extract<15:8>(v5440)
  t696 = extract<63:56>(v5473)
  t697 = extract<55:48>(v5473)
  t698 = extract<47:40>(v5473)
  t699 = extract<39:32>(v5473)
  t700 = extract<31:24>(v5473)
  t701 = extract<23:16>(v5473)
  t702 = extract<15:8>(v5473)
  t703 = extract<63:56>(v5586)
  t704 = extract<55:48>(v5586)
  t705 = extract<47:40>(v5586)
  t706 = extract<39:32>(v5586)
  t707 = extract<31:24>(v5586)
  t708 = extract<23:16>(v5586)
  t709 = extract<15:8>(v5586)
  t710 = extract<63:56>(v5800)
  t711 = extract<55:48>(v5800)
  t712 = extract<47:40>(v5800)
  t713 = extract<39:32>(v5800)
  t714 = extract<31:24>(v5800)
  t715 = extract<23:16>(v5800)
  t716 = extract<15:8>(v5800)
  t717 = extract<63:56>(v5833)
  t718 = extract<55:48>(v5833)
  t719 = extract<47:40>(v5833)
  t720 = extract<39:32>(v5833)
  t721 = extract<31:24>(v5833)
  t722 = extract<23:16>(v5833)
  t723 = extract<15:8>(v5833)
  t724 = extract<63:56>(v5902)
  t725 = extract<55:48>(v5902)
  t726 = extract<47:40>(v5902)
  t727 = extract<39:32>(v5902)
  t728 = extract<31:24>(v5902)
  t729 = extract<23:16>(v5902)
  t730 = extract<15:8>(v5902)
  t731 = extract<63:56>(v5931)
  t732 = extract<55:48>(v5931)
  t733 = extract<47:40>(v5931)
  t734 = extract<39:32>(v5931)
  t735 = extract<31:24>(v5931)
  t736 = extract<23:16>(v5931)
  t737 = extract<15:8>(v5931)
  t738 = extract<63:56>(v5960)
  t739 = extract<55:48>(v5960)
  t740 = extract<47:40>(v5960)
  t741 = extract<39:32>(v5960)
  t742 = extract<31:24>(v5960)
  t743 = extract<23:16>(v5960)
  t744 = extract<15:8>(v5960)
  t745 = extract<63:56>(v6132)
  t746 = extract<55:48>(v6132)
  t747 = extract<47:40>(v6132)
  t748 = extract<39:32>(v6132)
  t749 = extract<31:24>(v6132)
  t750 = extract<23:16>(v6132)
  t751 = extract<15:8>(v6132)
  t752 = extract<63:56>(v6153)
  t753 = extract<55:48>(v6153)
  t754 = extract<47:40>(v6153)
  t755 = extract<39:32>(v6153)
  t756 = extract<31:24>(v6153)
  t757 = extract<23:16>(v6153)
  t758 = extract<15:8>(v6153)
  t759 = extract<63:56>(v6080)
  t760 = extract<55:48>(v6080)
  t761 = extract<47:40>(v6080)
  t762 = extract<39:32>(v6080)
  t763 = extract<31:24>(v6080)
  t764 = extract<23:16>(v6080)
  t765 = extract<15:8>(v6080)
  t766 = (v6220 - v6586)
  t767 = extract<63:56>(v6530)
  t768 = extract<55:48>(v6530)
  t769 = extract<47:40>(v6530)
  t770 = extract<39:32>(v6530)
  t771 = extract<31:24>(v6530)
  t772 = extract<23:16>(v6530)
  t773 = extract<15:8>(v6530)
  t774 = (v6220 - v6697)
  t775 = ((v6701 == 1) ? 0x1 : 0x0)
  t776 = (v6220 - v6711)
  t777 = extract<63:56>(v6888)
  t778 = extract<55:48>(v6888)
  t779 = extract<47:40>(v6888)
  t780 = extract<39:32>(v6888)
  t781 = extract<31:24>(v6888)
  t782 = extract<23:16>(v6888)
  t783 = extract<15:8>(v6888)
  t784 = extract<63:56>(v7191)
  t785 = extract<55:48>(v7191)
  t786 = extract<47:40>(v7191)
  t787 = extract<39:32>(v7191)
  t788 = extract<31:24>(v7191)
  t789 = extract<23:16>(v7191)
  t790 = extract<15:8>(v7191)
  t791 = extract<63:56>(v6220)
  t792 = extract<55:48>(v6220)
  t793 = extract<47:40>(v6220)
  t794 = extract<39:32>(v6220)
  t795 = extract<31:24>(v6220)
  t796 = extract<23:16>(v6220)
  t797 = extract<15:8>(v6220)
  t798 = extract<63:56>(v7748)
  t799 = extract<55:48>(v7748)
  t800 = extract<47:40>(v7748)
  t801 = extract<39:32>(v7748)
  t802 = extract<31:24>(v7748)
  t803 = extract<23:16>(v7748)
  t804 = extract<15:8>(v7748)
  t805 = extract<63:56>(v7790)
  t806 = extract<55:48>(v7790)
  t807 = extract<47:40>(v7790)
  t808 = extract<39:32>(v7790)
  t809 = extract<31:24>(v7790)
  t810 = extract<23:16>(v7790)
  t811 = extract<15:8>(v7790)
  t812 = extract<63:56>(v7803)
  t813 = extract<55:48>(v7803)
  t814 = extract<47:40>(v7803)
  t815 = extract<39:32>(v7803)
  t816 = extract<31:24>(v7803)
  t817 = extract<23:16>(v7803)
  t818 = extract<15:8>(v7803)
  t819 = extract<63:56>(v7816)
  t820 = extract<55:48>(v7816)
  t821 = extract<47:40>(v7816)
  t822 = extract<39:32>(v7816)
  t823 = extract<31:24>(v7816)
  t824 = extract<23:16>(v7816)
  t825 = extract<15:8>(v7816)
  t826 = extract<63:56>(v7829)
  t827 = extract<55:48>(v7829)
  t828 = extract<47:40>(v7829)
  t829 = extract<39:32>(v7829)
  t830 = extract<31:24>(v7829)
  t831 = extract<23:16>(v7829)
  t832 = extract<15:8>(v7829)
  t833 = extract<63:56>(v7857)
  t834 = extract<55:48>(v7857)
  t835 = extract<47:40>(v7857)
  t836 = extract<39:32>(v7857)
  t837 = extract<31:24>(v7857)
  t838 = extract<23:16>(v7857)
  t839 = extract<15:8>(v7857)
  t840 = extract<63:56>(v7502)
  t841 = extract<55:48>(v7502)
  t842 = extract<47:40>(v7502)
  t843 = extract<39:32>(v7502)
  t844 = extract<31:24>(v7502)
  t845 = extract<23:16>(v7502)
  t846 = extract<15:8>(v7502)
  t847 = (v7966 - v7973)
  t848 = (extract<31:0>(v7990) & extract<31:0>(v7900))
  t849 = extract<63:56>(v8033)
  t850 = extract<55:48>(v8033)
  t851 = extract<47:40>(v8033)
  t852 = extract<39:32>(v8033)
  t853 = extract<31:24>(v8032)
  t854 = extract<23:16>(v8032)
  t855 = extract<15:8>(v8032)
  t856 = extract<31:0>(v8375)
  t857 = (v8377 & extract<31:0>(v8380))
  t858 = extract<63:56>(v8383)
  t859 = extract<55:48>(v8383)
  t860 = extract<47:40>(v8383)
  t861 = extract<39:32>(v8383)
  t862 = extract<31:24>(v8382)
  t863 = extract<23:16>(v8382)
  t864 = extract<15:8>(v8382)
  t865 = (extract<31:0>(v8429) & extract<31:0>(v8380))
  t866 = extract<63:56>(v8470)
  t867 = extract<55:48>(v8470)
  t868 = extract<47:40>(v8470)
  t869 = extract<39:32>(v8470)
  t870 = extract<31:24>(v8469)
  t871 = extract<23:16>(v8469)
  t872 = extract<15:8>(v8469)
  t873 = extract<63:56>(v8499)
  t874 = extract<55:48>(v8499)
  t875 = extract<47:40>(v8499)
  t876 = extract<39:32>(v8499)
  t877 = extract<31:24>(v8499)
  t878 = extract<23:16>(v8499)
  t879 = extract<15:8>(v8499)
  t880 = extract<63:56>(v8561)
  t881 = extract<55:48>(v8561)
  t882 = extract<47:40>(v8561)
  t883 = extract<39:32>(v8561)
  t884 = extract<31:24>(v8561)
  t885 = extract<23:16>(v8561)
  t886 = extract<15:8>(v8561)
  t887 = (extract<7:0>(v8375) & (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v8592)
  t889 = extract<63:56>(v8594)
  t890 = extract<55:48>(v8594)
  t891 = extract<47:40>(v8594)
  t892 = extract<39:32>(v8594)
  t893 = extract<31:24>(v8593)
  t894 = extract<23:16>(v8593)
  t895 = extract<15:8>(v8593)
  t896 = extract<31:0>(v8814)
  t897 = (v8910 - v8917)
  t898 = (((v8848 == 1) ? 0x1 : 0x0) & (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0))
  t899 = zext<?>(v8931)
  t900 = (extract<31:0>(v8929) & v8932)
  t901 = extract<31:0>(v9091)
  t902 = extract<63:56>(v9126)
  t903 = extract<55:48>(v9126)
  t904 = extract<47:40>(v9126)
  t905 = extract<39:32>(v9126)
  t906 = extract<31:24>(v9126)
  t907 = extract<23:16>(v9126)
  t908 = extract<15:8>(v9126)
  t909 = extract<63:56>(v9176)
  t910 = extract<55:48>(v9176)
  t911 = extract<47:40>(v9176)
  t912 = extract<39:32>(v9176)
  t913 = extract<31:24>(v9176)
  t914 = extract<23:16>(v9176)
  t915 = extract<15:8>(v9176)
  t916 = extract<63:56>(v9263)
  t917 = extract<55:48>(v9263)
  t918 = extract<47:40>(v9263)
  t919 = extract<39:32>(v9263)
  t920 = extract<31:24>(v8935)
  t921 = extract<23:16>(v8935)
  t922 = extract<15:8>(v8935)
  t923 = extract<63:56>(v9285)
  t924 = extract<55:48>(v9285)
  t925 = extract<47:40>(v9285)
  t926 = extract<39:32>(v9285)
  t927 = extract<31:24>(v9285)
  t928 = extract<23:16>(v9285)
  t929 = extract<15:8>(v9285)
  t930 = extract<63:56>(v9405)
  t931 = extract<55:48>(v9405)
  t932 = extract<47:40>(v9405)
  t933 = extract<39:32>(v9405)
  t934 = extract<31:24>(v9405)
  t935 = extract<23:16>(v9405)
  t936 = extract<15:8>(v9405)
  t937 = extract<63:56>(v9539)
  t938 = extract<55:48>(v9539)
  t939 = extract<47:40>(v9539)
  t940 = extract<39:32>(v9539)
  t941 = extract<31:24>(v9539)
  t942 = extract<23:16>(v9539)
  t943 = extract<15:8>(v9539)
  t944 = extract<63:56>(v9735)
  t945 = extract<55:48>(v9735)
  t946 = extract<47:40>(v9735)
  t947 = extract<39:32>(v9735)
  t948 = extract<31:24>(v9735)
  t949 = extract<23:16>(v9735)
  t950 = extract<15:8>(v9735)
  t951 = (0x1 | ((v6701 == 1) ? 0x1 : 0x0))
  t952 = zext<?>(v9776)
  t953 = extract<63:56>(v9793)
  t954 = extract<55:48>(v9793)
  t955 = extract<47:40>(v9793)
  t956 = extract<39:32>(v9793)
  t957 = extract<31:24>(v9793)
  t958 = extract<23:16>(v9793)
  t959 = extract<15:8>(v9793)
  t960 = extract<63:56>(v9966)
  t961 = extract<55:48>(v9966)
  t962 = extract<47:40>(v9966)
  t963 = extract<39:32>(v9966)
  t964 = extract<31:24>(v9966)
  t965 = extract<23:16>(v9966)
  t966 = extract<15:8>(v9966)
  t967 = extract<63:56>(v10123)
  t968 = extract<55:48>(v10123)
  t969 = extract<47:40>(v10123)
  t970 = extract<39:32>(v10123)
  t971 = extract<31:24>(v10123)
  t972 = extract<23:16>(v10123)
  t973 = extract<15:8>(v10123)
  t974 = extract<63:56>(v10142)
  t975 = extract<55:48>(v10142)
  t976 = extract<47:40>(v10142)
  t977 = extract<39:32>(v10142)
  t978 = extract<31:24>(v10142)
  t979 = extract<23:16>(v10142)
  t980 = extract<15:8>(v10142)
  t981 = extract<63:56>(v10405)
  t982 = extract<55:48>(v10405)
  t983 = extract<47:40>(v10405)
  t984 = extract<39:32>(v10405)
  t985 = extract<31:24>(v10405)
  t986 = extract<23:16>(v10405)
  t987 = extract<15:8>(v10405)
  t988 = extract<63:56>(v10413)
  t989 = extract<55:48>(v10413)
  t990 = extract<47:40>(v10413)
  t991 = extract<39:32>(v10413)
  t992 = extract<31:24>(v10413)
  t993 = extract<23:16>(v10413)
  t994 = extract<15:8>(v10413)
  t995 = extract<63:56>(v10445)
  t996 = extract<55:48>(v10445)
  t997 = extract<47:40>(v10445)
  t998 = extract<39:32>(v10445)
  t999 = extract<31:24>(v10445)
  t1000 = extract<23:16>(v10445)
  t1001 = extract<15:8>(v10445)
  t1002 = extract<63:56>(v10443)
  t1003 = extract<55:48>(v10443)
  t1004 = extract<47:40>(v10443)
  t1005 = extract<39:32>(v10443)
  t1006 = extract<31:24>(v10443)
  t1007 = extract<23:16>(v10443)
  t1008 = extract<15:8>(v10443)
  t1009 = extract<63:56>(v10527)
  t1010 = extract<55:48>(v10527)
  t1011 = extract<47:40>(v10527)
  t1012 = extract<39:32>(v10527)
  t1013 = extract<31:24>(v10527)
  t1014 = extract<23:16>(v10527)
  t1015 = extract<15:8>(v10527)
  t1016 = extract<63:56>(v10564)
  t1017 = extract<55:48>(v10564)
  t1018 = extract<47:40>(v10564)
  t1019 = extract<39:32>(v10564)
  t1020 = extract<31:24>(v10564)
  t1021 = extract<23:16>(v10564)
  t1022 = extract<15:8>(v10564)
  t1023 = extract<63:56>(v10577)
  t1024 = extract<55:48>(v10577)
  t1025 = extract<47:40>(v10577)
  t1026 = extract<39:32>(v10577)
  t1027 = extract<31:24>(v10577)
  t1028 = extract<23:16>(v10577)
  t1029 = extract<15:8>(v10577)
  t1030 = (v10782 & v10767)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14190f992: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400e0641: mov rbp, rsp
    rbp = v2770;

    // 0x1400e064b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1400e0653: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1400e065b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1400e0683: mov r15, rsi
    r15 = v2824;

    // 0x1400e06d5: sub rdx, r11
    rdx = t1;

    // 0x1400e06d8: mov rcx, rdx
    rcx = v2918;

    // 0x1400e06db: sub rcx, rax
    rcx = t2;

    // 0x1400e06e8: add rsi, rcx
    rsi = t3;

    // 0x1400e06ef: add rax, r11
    rax = t4;

    // 0x1400e06f2: add rax, rsi
    rax = v2950;

    // 0x1400e0701: mov rdi, r8
    rdi = v2792;

    // 0x1400e0721: add rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e0730: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1400e0738: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1400e0741: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x1400e0746: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1400e0752: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1400e075a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e0766: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1400e0775: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1400e079f: mov r8, rdx
    r8 = v2918;

    // 0x1400e07a2: sub r8, r12
    r8 = t5;

    // 0x1400e07af: add r9, r8
    r9 = t6;

    // 0x1400e07b6: add r12, r11
    r12 = t7;

    // 0x1400e07b9: add r12, r9
    r12 = v3166;

    // 0x1400e07f5: sub r9, r11
    r9 = t8;

    // 0x1400e0816: add r8, rdx
    r8 = t9;

    // 0x1400e0819: mov rdx, r15
    rdx = v2826;

    // 0x1400e081c: or rdx, rax
    rdx = v3305;

    // 0x1400e081f: mov rsi, rax
    rsi = v3295;

    // 0x1400e0822: sub r8, r9
    r8 = v3297;

    // 0x1400e0825: imul r8, rdx
    r8 = v3316;

    // 0x1400e0829: add r13, r11
    r13 = t10;

    // 0x1400e082c: add r13, r9
    r13 = v3328;

    // 0x1400e082f: add r13, r8
    r13 = t11;

    // 0x1400e087f: add r8, r9
    r8 = v3428;

    // 0x1400e0892: mov r13, qword ptr [rbp - 0x80]
    r13 = v2856;

    // 0x1400e089a: add rax, r8
    rax = v3408;

    // 0x1400e08a4: sub rdx, r8
    rdx = v3457;

    // 0x1400e08b4: mov rdi, rax
    rdi = v3500;

    // 0x1400e08fa: add rax, r8
    rax = v3556;

    // 0x1400e090e: mov r9, r14
    r9 = v3071;

    // 0x1400e0911: xor r9, rdx
    r9 = t12;

    // 0x1400e0914: imul r9, rdx
    r9 = t13;

    // 0x1400e0918: mov rcx, r9
    rcx = v3609;

    // 0x1400e091b: shr rcx, 0x3c
    rcx = t14;

    // 0x1400e091f: mov rax, r9
    rax = v3609;

    // 0x1400e0922: shr rax, 0x20
    rax = t15;

    // 0x1400e0926: shr rax, cl
    rax = t16;

    // 0x1400e0933: mov r15, r14
    r15 = v3071;

    // 0x1400e0936: xor r15, rbx
    r15 = t17;

    // 0x1400e0939: imul r15, rbx
    r15 = t18;

    // 0x1400e093d: mov rcx, r15
    rcx = v3649;

    // 0x1400e0940: shr rcx, 0x3c
    rcx = t19;

    // 0x1400e0944: mov r8, r15
    r8 = v3649;

    // 0x1400e0947: shr r8, 0x20
    r8 = t20;

    // 0x1400e094b: shr r8, cl
    r8 = t21;

    // 0x1400e094e: xor rax, r9
    rax = t22;

    // 0x1400e0951: imul rax, rdx
    rax = t23;

    // 0x1400e0955: xor r8, r15
    r8 = t24;

    // 0x1400e0958: imul r8, rbx
    r8 = t25;

    // 0x1400e0966: mov rbx, r14
    rbx = v3071;

    // 0x1400e0969: xor rbx, r9
    rbx = t26;

    // 0x1400e096c: imul rbx, r9
    rbx = t27;

    // 0x1400e0970: mov rcx, rbx
    rcx = v3711;

    // 0x1400e0973: shr rcx, 0x3c
    rcx = t28;

    // 0x1400e0977: mov rdx, rbx
    rdx = v3711;

    // 0x1400e097a: shr rdx, 0x20
    rdx = t29;

    // 0x1400e097e: shr rdx, cl
    rdx = t30;

    // 0x1400e0981: xor rdx, rbx
    rdx = t31;

    // 0x1400e0984: imul rdx, r9
    rdx = t32;

    // 0x1400e0988: xor rdx, r8
    rdx = t33;

    // 0x1400e0995: mov rbx, r14
    rbx = v3071;

    // 0x1400e0998: xor rbx, r9
    rbx = t34;

    // 0x1400e099b: imul rbx, r9
    rbx = t35;

    // 0x1400e099f: mov rcx, rbx
    rcx = v3769;

    // 0x1400e09a2: shr rcx, 0x3c
    rcx = t36;

    // 0x1400e09a6: mov r15, rbx
    r15 = v3769;

    // 0x1400e09a9: shr r15, 0x20
    r15 = t37;

    // 0x1400e09ad: shr r15, cl
    r15 = t38;

    // 0x1400e09ba: xor rcx, rdx
    rcx = t39;

    // 0x1400e09bd: xor r15, rbx
    r15 = t40;

    // 0x1400e09c0: imul r15, r9
    r15 = t41;

    // 0x1400e09c4: xor r15, r8
    r15 = t42;

    // 0x1400e09d1: xor rbx, r15
    rbx = t43;

    // 0x1400e09df: xor rax, r8
    rax = t44;

    // 0x1400e09f0: add rdx, rax
    rdx = t45;

    // 0x1400e09f6: or rbx, rcx
    rbx = t46;

    // 0x1400e09f9: sete r9b
    r9 = t47;

    // 0x1400e0a07: xor r14, rbx
    r14 = t48;

    // 0x1400e0a0a: imul r14, rbx
    r14 = t49;

    // 0x1400e0a0e: mov rcx, r14
    rcx = v3902;

    // 0x1400e0a11: shr rcx, 0x3c
    rcx = t50;

    // 0x1400e0a15: mov r15, r14
    r15 = v3902;

    // 0x1400e0a18: shr r15, 0x20
    r15 = t51;

    // 0x1400e0a1c: shr r15, cl
    r15 = t52;

    // 0x1400e0a1f: xor r15, r14
    r15 = t53;

    // 0x1400e0a22: imul r15, rbx
    r15 = t54;

    // 0x1400e0a26: xor r15, r8
    r15 = t55;

    // 0x1400e0a38: sete al
    rax = t56;

    // 0x1400e0a45: mov r11, qword ptr [rbp - 0x30]
    r11 = v3073;

    // 0x1400e0a49: mov r14, r11
    r14 = v3970;

    // 0x1400e0a4c: xor r14, rbx
    r14 = t57;

    // 0x1400e0a4f: imul r14, rbx
    r14 = t58;

    // 0x1400e0a53: mov rcx, r14
    rcx = v3981;

    // 0x1400e0a56: shr rcx, 0x3c
    rcx = t59;

    // 0x1400e0a5a: mov r8, r14
    r8 = v3981;

    // 0x1400e0a5d: shr r8, 0x20
    r8 = t60;

    // 0x1400e0a61: shr r8, cl
    r8 = t61;

    // 0x1400e0a75: and eax, r9d
    rax = t62;

    // 0x1400e0a78: mov rsi, rax
    rsi = v4022;

    // 0x1400e0a7f: xor r8, r14
    r8 = t63;

    // 0x1400e0a82: imul r8, rbx
    r8 = t64;

    // 0x1400e0a90: mov r9, r11
    r9 = v3970;

    // 0x1400e0a93: xor r9, rdi
    r9 = t65;

    // 0x1400e0a96: imul r9, rdi
    r9 = t66;

    // 0x1400e0a9a: mov rcx, r9
    rcx = v4064;

    // 0x1400e0a9d: shr rcx, 0x3c
    rcx = t67;

    // 0x1400e0aa1: mov rax, r9
    rax = v4064;

    // 0x1400e0aa4: shr rax, 0x20
    rax = t68;

    // 0x1400e0aa8: shr rax, cl
    rax = t69;

    // 0x1400e0aab: xor rax, r9
    rax = t70;

    // 0x1400e0aae: imul rax, rdi
    rax = t71;

    // 0x1400e0ab2: xor rax, r8
    rax = t72;

    // 0x1400e0abf: mov r9, r11
    r9 = v3970;

    // 0x1400e0ac2: xor r9, rdi
    r9 = t73;

    // 0x1400e0ac5: imul r9, rdi
    r9 = t74;

    // 0x1400e0ac9: mov rcx, r9
    rcx = v4122;

    // 0x1400e0acc: shr rcx, 0x3c
    rcx = t75;

    // 0x1400e0ad0: mov rbx, r9
    rbx = v4122;

    // 0x1400e0ad3: shr rbx, 0x20
    rbx = t76;

    // 0x1400e0ad7: shr rbx, cl
    rbx = t77;

    // 0x1400e0ae4: xor rcx, rax
    rcx = t78;

    // 0x1400e0ae7: xor rbx, r9
    rbx = t79;

    // 0x1400e0aea: imul rbx, rdi
    rbx = t80;

    // 0x1400e0aee: xor rbx, r8
    rbx = t81;

    // 0x1400e0afb: xor rdi, rbx
    rdi = t82;

    // 0x1400e0afe: or rdi, rcx
    rdi = t83;

    // 0x1400e0b0b: mov r9, r11
    r9 = v3970;

    // 0x1400e0b0e: xor r9, rax
    r9 = t84;

    // 0x1400e0b11: imul r9, rax
    r9 = t85;

    // 0x1400e0b15: mov rcx, r9
    rcx = v4205;

    // 0x1400e0b18: shr rcx, 0x3c
    rcx = t86;

    // 0x1400e0b1c: mov rbx, r9
    rbx = v4205;

    // 0x1400e0b1f: shr rbx, 0x20
    rbx = t87;

    // 0x1400e0b23: shr rbx, cl
    rbx = t88;

    // 0x1400e0b26: xor rbx, r9
    rbx = t89;

    // 0x1400e0b29: imul rbx, rax
    rbx = t90;

    // 0x1400e0b2d: xor rbx, r8
    rbx = t91;

    // 0x1400e0b3a: xor rcx, rbx
    rcx = t92;

    // 0x1400e0b3d: imul rdx, rsi
    rdx = t93;

    // 0x1400e0b41: mov rsi, r10
    rsi = v2796;

    // 0x1400e0b5e: sub rax, rdx
    rax = t94;

    // 0x1400e0b61: imul rax, r9
    rax = v4291;

    // 0x1400e0b68: or rcx, rdi
    rcx = t95;

    // 0x1400e0b6b: sete r9b
    r9 = t96;

    // 0x1400e0b6f: mov r14, r9
    r14 = v4317;

    // 0x1400e0b7c: mov r9, r11
    r9 = v3970;

    // 0x1400e0b7f: xor r9, rdi
    r9 = t97;

    // 0x1400e0b82: imul r9, rdi
    r9 = t98;

    // 0x1400e0b86: mov rcx, r9
    rcx = v4332;

    // 0x1400e0b89: shr rcx, 0x3c
    rcx = t99;

    // 0x1400e0b8d: mov r10, r9
    r10 = v4332;

    // 0x1400e0b90: shr r10, 0x20
    r10 = t100;

    // 0x1400e0b94: shr r10, cl
    r10 = t101;

    // 0x1400e0b97: and r14d, ebx
    r14 = t102;

    // 0x1400e0ba1: xor r10, r9
    r10 = t103;

    // 0x1400e0ba4: imul r10, rdi
    r10 = t104;

    // 0x1400e0ba8: xor r10, r8
    r10 = t105;

    // 0x1400e0bab: add rax, rdx
    rax = t106;

    // 0x1400e0bae: mov rcx, r10
    rcx = v4391;

    // 0x1400e0bb1: sub rcx, rax
    rcx = t107;

    // 0x1400e0bbe: add rdx, rcx
    rdx = t108;

    // 0x1400e0bc1: imul rdx, r14
    rdx = t109;

    // 0x1400e0bc5: add rdx, rax
    rdx = t110;

    // 0x1400e0bca: mov r14, rsi
    r14 = v4265;

    // 0x1400e0bde: sub rdi, rdx
    rdi = t111;

    // 0x1400e0bf8: lea r8, [rdx + rdi]
    r8 = v4430;

    // 0x1400e0c06: sub r11, r8
    r11 = t112;

    // 0x1400e0c0d: add r8, r11
    r8 = v4507;

    // 0x1400e0c1a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2792;

    // 0x1400e0c1e: mov r15, rbx
    r15 = v4533;

    // 0x1400e0c21: xor r15, r9
    r15 = v4531;

    // 0x1400e0c28: mov rcx, r15
    rcx = v4544;

    // 0x1400e0c2f: mov rax, r15
    rax = v4544;

    // 0x1400e0c43: sub rsi, r8
    rsi = t113;

    // 0x1400e0c57: mov r15, rbx
    r15 = v4533;

    // 0x1400e0c5a: xor r15, r9
    r15 = v4594;

    // 0x1400e0c61: mov rcx, r15
    rcx = v4605;

    // 0x1400e0c68: mov r8, r15
    r8 = v4605;

    // 0x1400e0c86: mov r15, rbx
    r15 = v4533;

    // 0x1400e0c89: xor r15, r9
    r15 = v4652;

    // 0x1400e0c90: mov rcx, r15
    rcx = v4663;

    // 0x1400e0c97: mov r12, r15
    r12 = v4663;

    // 0x1400e0cc8: mov r13, qword ptr [rbp - 0x20]
    r13 = v3314;

    // 0x1400e0cd7: mov r14, r9
    r14 = v4739;

    // 0x1400e0ceb: mov r15, rbx
    r15 = v4533;

    // 0x1400e0cee: xor r15, r9
    r15 = v4756;

    // 0x1400e0cf5: mov rcx, r15
    rcx = v4767;

    // 0x1400e0cfc: mov r12, r15
    r12 = v4767;

    // 0x1400e0d2d: mov r9, qword ptr [rbp - 0x38]
    r9 = v3344;

    // 0x1400e0d4a: mov r9, rbx
    r9 = v4533;

    // 0x1400e0d4d: xor r9, r8
    r9 = v4855;

    // 0x1400e0d54: mov rcx, r9
    rcx = v4866;

    // 0x1400e0d5b: mov r12, r9
    r12 = v4866;

    // 0x1400e0d73: mov rax, r12
    rax = v4906;

    // 0x1400e0d76: sub rax, rdx
    rax = t114;

    // 0x1400e0d79: sub rax, rdi
    rax = v4926;

    // 0x1400e0d7c: sub rax, r11
    rax = v4934;

    // 0x1400e0d7f: sub rax, rsi
    rax = v4942;

    // 0x1400e0d8c: add rcx, rax
    rcx = t115;

    // 0x1400e0d8f: add rdx, qword ptr [rbp - 0x10]
    rdx = t116;

    // 0x1400e0d93: add rdx, rdi
    rdx = v4968;

    // 0x1400e0d96: add rdx, r11
    rdx = v4976;

    // 0x1400e0d99: add rdx, rsi
    rdx = v4984;

    // 0x1400e0da6: add r9, rdx
    r9 = t117;

    // 0x1400e0dad: add r9, rcx
    r9 = v5002;

    // 0x1400e0dbe: mov rcx, rbx
    rcx = v4533;

    // 0x1400e0dc1: or rcx, rax
    rcx = v5033;

    // 0x1400e0dc4: add rax, rbx
    rax = v5033;

    // 0x1400e0dc7: mov rdi, rbx
    rdi = v4533;

    // 0x1400e0dca: mov rdx, rax
    rdx = v5044;

    // 0x1400e0dd0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4265;

    // 0x1400e0dd8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2824;

    // 0x1400e0ddf: mov rcx, qword ptr [rbp - 8]
    rcx = v4494;

    // 0x1400e0de6: mov r11, qword ptr [rbp - 0x48]
    r11 = v3058;

    // 0x1400e0dea: sub r11, r15
    r11 = v5088;

    // 0x1400e0df7: imul rcx, r11
    rcx = v5090;

    // 0x1400e0e05: mov r8, rdi
    r8 = v5052;

    // 0x1400e0e23: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3471;

    // 0x1400e0e2a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3579;

    // 0x1400e0e31: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3834;

    // 0x1400e0e40: sub rax, r15
    rax = v5163;

    // 0x1400e0e43: add rax, r8
    rax = v5203;

    // 0x1400e0e46: lea rdx, [rcx + r15]
    rdx = v5118;

    // 0x1400e0e4a: sub rax, rcx
    rax = t118;

    // 0x1400e0e4d: mov rsi, r11
    rsi = v5090;

    // 0x1400e0e53: mov r12, r14
    r12 = v4745;

    // 0x1400e0e5a: add rdx, rax
    rdx = v5226;

    // 0x1400e0e5d: sub rsi, rax
    rsi = v5238;

    // 0x1400e0e64: add rsi, rdx
    rsi = v5252;

    // 0x1400e0e67: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1400e0e7f: add rdi, qword ptr [rbp - 0x50]
    rdi = t119;

    // 0x1400e0e9d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3088;

    // 0x1400e0ea1: mov rax, rdx
    rax = v5340;

    // 0x1400e0ea4: sub rax, rdi
    rax = t120;

    // 0x1400e0ea7: add rcx, rax
    rcx = t121;

    // 0x1400e0eb4: add rax, qword ptr [rbp - 0x40]
    rax = t122;

    // 0x1400e0eb8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4022;

    // 0x1400e0ebc: imul rax, rsi
    rax = t123;

    // 0x1400e0ec7: sub r11, rax
    r11 = t124;

    // 0x1400e0eca: mov r8, qword ptr [rbp - 0x90]
    r8 = v4271;

    // 0x1400e0ed1: imul r11, r8
    r11 = v5378;

    // 0x1400e0ed5: add r11, rax
    r11 = t125;

    // 0x1400e0ed8: sub r10, r11
    r10 = t126;

    // 0x1400e0ee5: add r9, r10
    r9 = t127;

    // 0x1400e0ee8: mov r14, qword ptr [rbp - 0x88]
    r14 = v4362;

    // 0x1400e0eef: imul r9, r14
    r9 = t128;

    // 0x1400e0efd: imul rax, rsi
    rax = t129;

    // 0x1400e0f0b: add r10, rax
    r10 = t130;

    // 0x1400e0f0e: imul r10, r8
    r10 = v5432;

    // 0x1400e0f16: sub rax, r10
    rax = t131;

    // 0x1400e0f23: add r10, rax
    r10 = t132;

    // 0x1400e0f26: imul r10, r14
    r10 = t133;

    // 0x1400e0f2e: or r14, r8
    r14 = t134;

    // 0x1400e0f31: imul r14, rcx
    r14 = t135;

    // 0x1400e0f35: add r14, rdi
    r14 = t136;

    // 0x1400e0f42: imul rdi, rsi
    rdi = t137;

    // 0x1400e0f46: add rdi, rdx
    rdi = t138;

    // 0x1400e0f49: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3045;

    // 0x1400e0f62: sub rsi, r14
    rsi = t139;

    // 0x1400e0f6f: add rdx, rsi
    rdx = t140;

    // 0x1400e0f72: mov rsi, qword ptr [rbp - 8]
    rsi = v4494;

    // 0x1400e0f7a: add rdx, r14
    rdx = v5499;

    // 0x1400e0f7d: add r9, rcx
    r9 = t141;

    // 0x1400e0f80: add r9, r11
    r9 = t142;

    // 0x1400e0f83: mov r8, r9
    r8 = v5586;

    // 0x1400e0f8a: sub rax, r10
    rax = t143;

    // 0x1400e0f97: add rbx, rax
    rbx = t144;

    // 0x1400e0f9f: sub rax, rbx
    rax = v5607;

    // 0x1400e0fac: add r14, rax
    r14 = t145;

    // 0x1400e0fb3: sub rax, r14
    rax = v5629;

    // 0x1400e0fc0: add r11, rax
    r11 = t146;

    // 0x1400e0fc7: sub rax, r11
    rax = v5651;

    // 0x1400e0fd4: add r15, rax
    r15 = t147;

    // 0x1400e0fe1: sub r9, rdx
    r9 = t148;

    // 0x1400e0ff2: sub r10, r8
    r10 = t149;

    // 0x1400e0ffd: or r13, r12
    r13 = v5246;

    // 0x1400e1000: mov rax, qword ptr [rbp - 0x78]
    rax = v3217;

    // 0x1400e1009: or rax, qword ptr [rbp - 0x70]
    rax = v5739;

    // 0x1400e100d: or rax, r13
    rax = v5741;

    // 0x1400e101a: imul rcx, rax
    rcx = v5755;

    // 0x1400e102b: mov r8, qword ptr [rbp - 0x60]
    r8 = v2792;

    // 0x1400e1033: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x1400e1050: imul rax, qword ptr [rbp - 0xb8]
    rax = v3026;

    // 0x1400e1058: add rax, rcx
    rax = v5796;

    // 0x1400e1062: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3101;

    // 0x1400e1069: sub r8, rcx
    r8 = t150;

    // 0x1400e1070: add r8, rcx
    r8 = v5819;

    // 0x1400e1088: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3114;

    // 0x1400e108f: sub r12, rax
    r12 = t151;

    // 0x1400e109c: add rcx, r12
    rcx = t152;

    // 0x1400e109f: or r13, qword ptr [rbp - 0x48]
    r13 = v5100;

    // 0x1400e10a3: imul r13, rcx
    r13 = v5873;

    // 0x1400e10b4: add rcx, r13
    rcx = t153;

    // 0x1400e10c8: add rax, rdx
    rax = t154;

    // 0x1400e10cb: add rax, r9
    rax = v5923;

    // 0x1400e10df: add rax, qword ptr [rbp - 0x10]
    rax = t155;

    // 0x1400e10e3: add rax, r10
    rax = v5952;

    // 0x1400e10ed: mov rax, qword ptr [rbp - 0x18]
    rax = v5527;

    // 0x1400e10fc: add rdi, qword ptr [rbp - 0x50]
    rdi = t156;

    // 0x1400e1100: add rdi, qword ptr [rbp - 0x40]
    rdi = t157;

    // 0x1400e1104: add rdi, rbx
    rdi = v6008;

    // 0x1400e1107: add rdi, r14
    rdi = v6016;

    // 0x1400e110a: add rdi, r11
    rdi = v6024;

    // 0x1400e110d: add rdi, r15
    rdi = v6032;

    // 0x1400e111a: add rax, rdi
    rax = t158;

    // 0x1400e111d: add rax, qword ptr [rbp - 0x20]
    rax = t159;

    // 0x1400e1121: mov r12, rsi
    r12 = v5777;

    // 0x1400e112b: pop rbp
    rbp = v2057;

    // 0x14043c97b: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v5960;

    // 0x14043c983: mov rax, qword ptr [r12 + 0x198]
    rax = v5931;

    // 0x14043c996: xor rbx, rbx
    rbx = v5625;

    // 0x1400520e8: mov rax, qword ptr [r12]
    rax = v5014;

    // 0x1400520f6: add rcx, rax
    rcx = t160;

    // 0x140052107: add rdx, rax
    rdx = t161;

    // 0x140052112: add rcx, qword ptr [r12 + 0xc0]
    rcx = t162;

    // 0x140052124: add rax, rcx
    rax = t163;

    // 0x142a07045: mov rbp, rsp
    rbp = v6192;

    // 0x142a0704f: mov r15, r12
    r15 = v6066;

    // 0x142a07052: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142a0705a: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v6097;

    // 0x142a07062: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v6153;

    // 0x142a07074: xor rbx, r14
    rbx = t164;

    // 0x142a0707e: mov rdi, r12
    rdi = v6231;

    // 0x142a07084: sub rdi, rbx
    rdi = t165;

    // 0x142a0709b: mov r9, rsi
    r9 = v6218;

    // 0x142a0709e: mov r10, rsi
    r10 = v6218;

    // 0x142a070a1: xor r9, r8
    r9 = v6253;

    // 0x142a070a8: mov rcx, r9
    rcx = v6266;

    // 0x142a070af: mov rsi, r9
    rsi = v6266;

    // 0x142a070b9: add rdx, rdi
    rdx = t166;

    // 0x142a070cd: mov r9, r10
    r9 = v6257;

    // 0x142a070d0: xor r9, rdi
    r9 = v6314;

    // 0x142a070d7: mov rcx, r9
    rcx = v6325;

    // 0x142a070de: mov r8, r9
    r8 = v6325;

    // 0x142a07109: mov r9, r10
    r9 = v6257;

    // 0x142a0710c: mov r13, r10
    r13 = v6257;

    // 0x142a07113: xor r9, rsi
    r9 = v6381;

    // 0x142a0711a: mov rcx, r9
    rcx = v6405;

    // 0x142a07121: mov r10, r9
    r10 = v6405;

    // 0x142a07135: mov rax, r8
    rax = v6361;

    // 0x142a0715c: mov r9, r13
    r9 = v6385;

    // 0x142a0715f: xor r9, rdi
    r9 = v6490;

    // 0x142a07166: mov rcx, r9
    rcx = v6501;

    // 0x142a0716d: mov r10, r9
    r10 = v6501;

    // 0x142a07177: mov r8, qword ptr [r15 + 0x120]
    r8 = v2057;

    // 0x142a071b6: seta sil
    rsi = t167;

    // 0x142a071ba: mov rax, rsi
    rax = v6603;

    // 0x142a071c8: mov rsi, r8
    rsi = v6530;

    // 0x142a071cf: sub rsi, r11
    rsi = t168;

    // 0x142a071dc: xor rdi, r14
    rdi = t169;

    // 0x142a071df: sub rsi, rbx
    rsi = t170;

    // 0x142a071e2: add rdi, rsi
    rdi = t171;

    // 0x142a071e5: sub rdi, rdx
    rdi = v6667;

    // 0x142a071f2: add rcx, rdi
    rcx = t172;

    // 0x142a071f5: imul rcx, rax
    rcx = t173;

    // 0x142a07219: seta al
    rax = t174;

    // 0x142a0722a: xor rdi, r14
    rdi = t175;

    // 0x142a0722d: lea r9, [rdi + r8]
    r9 = t176;

    // 0x142a07231: neg r9
    r9 = t177;

    // 0x142a07234: add r9, rbp
    r9 = t178;

    // 0x142a07237: add r9, -0xe8
    r9 = t179;

    // 0x142a07248: add r10, r9
    r10 = t180;

    // 0x142a0724b: add rdi, rsi
    rdi = t181;

    // 0x142a0724e: mov r9, r15
    r9 = v6214;

    // 0x142a07251: mov r13, qword ptr [r15 + 0xf0]
    r13 = v5773;

    // 0x142a07266: add rdi, r10
    rdi = v6786;

    // 0x142a07269: sub rdi, rdx
    rdi = v6822;

    // 0x142a0726c: sub rdi, rcx
    rdi = t182;

    // 0x142a07279: add rsi, rdi
    rsi = t183;

    // 0x142a0727c: mov rdi, rbx
    rdi = v6224;

    // 0x142a0727f: add rdi, r11
    rdi = t184;

    // 0x142a07282: add rdi, rdx
    rdi = v6858;

    // 0x142a07285: add rdi, rcx
    rdi = t185;

    // 0x142a07288: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6728;

    // 0x142a0728c: imul rsi, rbx
    rsi = t186;

    // 0x142a07290: add rdi, rsi
    rdi = t187;

    // 0x142a072a1: xor r8, r14
    r8 = t188;

    // 0x142a072a4: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x142a072ae: mov rsi, r12
    rsi = v6918;

    // 0x142a072b1: sub rsi, r8
    rsi = t189;

    // 0x142a072be: add rdx, rsi
    rdx = t190;

    // 0x142a072d0: xor rdi, r14
    rdi = t191;

    // 0x142a072d3: lea r10, [r8 + rdx]
    r10 = v6909;

    // 0x142a072d7: sub rdi, r10
    rdi = t192;

    // 0x142a072e4: add rsi, rdi
    rsi = t193;

    // 0x142a072f1: xor rdi, r14
    rdi = t194;

    // 0x142a072f4: sub r12, rdi
    r12 = t195;

    // 0x142a07301: add r11, r12
    r11 = t196;

    // 0x142a07304: sub rdi, r10
    rdi = t197;

    // 0x142a0730b: add rdi, r11
    rdi = v7006;

    // 0x142a0730e: mov r15, qword ptr [rbp - 0x20]
    r15 = v6603;

    // 0x142a07312: imul rsi, r15
    rsi = t198;

    // 0x142a07316: sub rdi, rsi
    rdi = t199;

    // 0x142a07323: add rax, rdi
    rax = t200;

    // 0x142a07326: add r8, rcx
    r8 = t201;

    // 0x142a07329: add r8, rdx
    r8 = v7050;

    // 0x142a0732c: add r8, rsi
    r8 = t202;

    // 0x142a0732f: imul rax, rbx
    rax = t203;

    // 0x142a07333: add r8, rax
    r8 = t204;

    // 0x142a07336: mov rsi, r13
    rsi = v6796;

    // 0x142a07347: mov rax, rsi
    rax = v7088;

    // 0x142a0734d: mov rcx, rax
    rcx = v7099;

    // 0x142a0739c: mov r12, r9
    r12 = v6794;

    // 0x142a0739f: add rsi, qword ptr [r9 + 0x150]
    rsi = v5800;

    // 0x142a073bb: xor rsi, r14
    rsi = t205;

    // 0x142a073be: add rax, rcx
    rax = v7104;

    // 0x142a073cd: mov r11, rax
    r11 = v7230;

    // 0x142a073d3: add r11, r11
    r11 = v7250;

    // 0x142a073d6: lea rcx, [rax + rdi]
    rcx = v7246;

    // 0x142a073da: mov r10, rcx
    r10 = v7265;

    // 0x142a073dd: sub rcx, r11
    rcx = v7265;

    // 0x142a073e3: mov r9, rax
    r9 = v7230;

    // 0x142a07428: mov rcx, r9
    rcx = v7393;

    // 0x142a0742f: mov rax, qword ptr [rbp - 0x70]
    rax = v6216;

    // 0x142a07433: add rax, rsi
    rax = t206;

    // 0x142a07436: sub rcx, rax
    rcx = t207;

    // 0x142a07443: add rdx, rcx
    rdx = t208;

    // 0x142a07450: xor rcx, r14
    rcx = t209;

    // 0x142a07453: sub rcx, rsi
    rcx = t210;

    // 0x142a07456: imul rdx, r15
    rdx = t211;

    // 0x142a0745a: sub rcx, rdx
    rcx = t212;

    // 0x142a07467: add rsi, rcx
    rsi = t213;

    // 0x142a0746a: add rdx, rax
    rdx = t214;

    // 0x142a07477: add rax, rdx
    rax = t215;

    // 0x142a0747a: imul rsi, rbx
    rsi = t216;

    // 0x142a0747e: add rax, rsi
    rax = t217;

    // 0x142a07481: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142a07490: mov r10, r9
    r10 = v7510;

    // 0x142a07493: xor r10, rsi
    r10 = t218;

    // 0x142a07496: imul r10, rsi
    r10 = t219;

    // 0x142a0749a: mov rcx, r10
    rcx = v7523;

    // 0x142a0749d: shr rcx, 0x3c
    rcx = t220;

    // 0x142a074a1: mov rdx, r10
    rdx = v7523;

    // 0x142a074a4: shr rdx, 0x20
    rdx = t221;

    // 0x142a074a8: shr rdx, cl
    rdx = t222;

    // 0x142a074ab: xor rdx, r10
    rdx = t223;

    // 0x142a074b8: mov r11, r9
    r11 = v7510;

    // 0x142a074bb: xor r11, r10
    r11 = t224;

    // 0x142a074be: imul r11, r10
    r11 = t225;

    // 0x142a074c2: mov rcx, r11
    rcx = v7570;

    // 0x142a074c5: shr rcx, 0x3c
    rcx = t226;

    // 0x142a074c9: mov rdi, r11
    rdi = v7570;

    // 0x142a074cc: shr rdi, 0x20
    rdi = t227;

    // 0x142a074d0: shr rdi, cl
    rdi = t228;

    // 0x142a074d3: imul rdx, rsi
    rdx = t229;

    // 0x142a074d7: xor rdi, r11
    rdi = t230;

    // 0x142a074da: imul rdi, r10
    rdi = t231;

    // 0x142a074e8: mov r10, r9
    r10 = v7510;

    // 0x142a074eb: xor r10, rsi
    r10 = t232;

    // 0x142a074ee: imul r10, rsi
    r10 = t233;

    // 0x142a074f2: mov rcx, r10
    rcx = v7625;

    // 0x142a074f5: shr rcx, 0x3c
    rcx = t234;

    // 0x142a074f9: mov r11, r10
    r11 = v7625;

    // 0x142a074fc: shr r11, 0x20
    r11 = t235;

    // 0x142a07500: shr r11, cl
    r11 = t236;

    // 0x142a07503: xor r11, r10
    r11 = t237;

    // 0x142a07506: imul r11, rsi
    r11 = t238;

    // 0x142a0750a: xor r11, rdx
    r11 = t239;

    // 0x142a07517: xor r10, r11
    r10 = t240;

    // 0x142a07524: mov r11, r9
    r11 = v7510;

    // 0x142a07527: xor r11, rsi
    r11 = t241;

    // 0x142a0752a: imul r11, rsi
    r11 = t242;

    // 0x142a0752e: mov rcx, r11
    rcx = v7692;

    // 0x142a07531: shr rcx, 0x3c
    rcx = t243;

    // 0x142a07535: mov r14, r11
    r14 = v7692;

    // 0x142a07538: shr r14, 0x20
    r14 = t244;

    // 0x142a0753c: shr r14, cl
    r14 = t245;

    // 0x142a0753f: xor r14, r11
    r14 = t246;

    // 0x142a07542: imul r14, rsi
    r14 = t247;

    // 0x142a07546: xor r14, rdx
    r14 = t248;

    // 0x142a07553: xor rcx, r14
    rcx = t249;

    // 0x142a07556: xor rdi, rdx
    rdi = t250;

    // 0x142a0756a: add r14, rdi
    r14 = t251;

    // 0x142a0756f: or rcx, r10
    rcx = t252;

    // 0x142a07572: mov rcx, qword ptr [r12]
    rcx = v6132;

    // 0x142a0757a: mov rcx, qword ptr [r12 + 8]
    rcx = v5272;

    // 0x142a07583: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a0758f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a0759e: mov rcx, r12
    rcx = v7189;

    // 0x142a075a8: mov r12, qword ptr [r12 + 0x158]
    r12 = v5833;

    // 0x142a075b0: mov rdi, qword ptr [rcx + 0x170]
    rdi = v5902;

    // 0x142a075be: mov rcx, qword ptr [rcx + 0x198]
    rcx = v6084;

    // 0x142a075d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6888;

    // 0x142a075df: sete sil
    rsi = t253;

    // 0x142a075ed: mov rdi, r9
    rdi = v7510;

    // 0x142a075f0: xor rdi, r10
    rdi = t254;

    // 0x142a075f3: imul rdi, r10
    rdi = t255;

    // 0x142a075f7: mov rcx, rdi
    rcx = v7913;

    // 0x142a075fa: shr rcx, 0x3c
    rcx = t256;

    // 0x142a075fe: mov rbx, rdi
    rbx = v7913;

    // 0x142a07601: shr rbx, 0x20
    rbx = t257;

    // 0x142a07605: shr rbx, cl
    rbx = t258;

    // 0x142a07616: xor rbx, rdi
    rbx = t259;

    // 0x142a07619: imul rbx, r10
    rbx = t260;

    // 0x142a0761d: xor rbx, rdx
    rbx = t261;

    // 0x142a0762f: sete dl
    rdx = t262;

    // 0x142a0763c: mov r8, qword ptr [rbp - 0x10]
    r8 = v6257;

    // 0x142a07640: xor r8, rax
    r8 = v7992;

    // 0x142a07647: mov rcx, r8
    rcx = v8003;

    // 0x142a0764e: mov rdi, r8
    rdi = v8003;

    // 0x142a07658: and edx, esi
    rdx = t263;

    // 0x142a07670: imul r14, rdx
    r14 = t264;

    // 0x142a07674: mov rax, rdi
    rax = v8062;

    // 0x142a07677: sub rax, r14
    rax = t265;

    // 0x142a07684: add rsi, rax
    rsi = t266;

    // 0x142a0768c: add rsi, r14
    rsi = v8080;

    // 0x142a07699: mov rdi, r9
    rdi = v7510;

    // 0x142a0769c: xor rdi, rax
    rdi = t267;

    // 0x142a0769f: imul rdi, rax
    rdi = t268;

    // 0x142a076a3: mov rcx, rdi
    rcx = v8127;

    // 0x142a076a6: shr rcx, 0x3c
    rcx = t269;

    // 0x142a076aa: mov rdx, rdi
    rdx = v8127;

    // 0x142a076ad: shr rdx, 0x20
    rdx = t270;

    // 0x142a076b1: shr rdx, cl
    rdx = t271;

    // 0x142a076b4: xor rdx, rdi
    rdx = t272;

    // 0x142a076c1: mov r10, r9
    r10 = v7510;

    // 0x142a076c4: xor r10, rdi
    r10 = t273;

    // 0x142a076c7: imul r10, rdi
    r10 = t274;

    // 0x142a076cb: mov rcx, r10
    rcx = v8174;

    // 0x142a076ce: shr rcx, 0x3c
    rcx = t275;

    // 0x142a076d2: mov r8, r10
    r8 = v8174;

    // 0x142a076d5: shr r8, 0x20
    r8 = t276;

    // 0x142a076d9: shr r8, cl
    r8 = t277;

    // 0x142a076dc: imul rdx, rax
    rdx = t278;

    // 0x142a076e0: xor r8, r10
    r8 = t279;

    // 0x142a076e3: imul r8, rdi
    r8 = t280;

    // 0x142a076e7: xor r8, rdx
    r8 = t281;

    // 0x142a076f4: mov rdi, r9
    rdi = v7510;

    // 0x142a076f7: xor rdi, rax
    rdi = t282;

    // 0x142a076fa: imul rdi, rax
    rdi = t283;

    // 0x142a076fe: mov rcx, rdi
    rcx = v8236;

    // 0x142a07701: shr rcx, 0x3c
    rcx = t284;

    // 0x142a07705: mov r10, rdi
    r10 = v8236;

    // 0x142a07708: shr r10, 0x20
    r10 = t285;

    // 0x142a0770c: shr r10, cl
    r10 = t286;

    // 0x142a07719: xor rcx, r8
    rcx = t287;

    // 0x142a0771c: xor r10, rdi
    r10 = t288;

    // 0x142a0771f: imul r10, rax
    r10 = t289;

    // 0x142a07723: xor r10, rdx
    r10 = t290;

    // 0x142a07730: xor rax, r10
    rax = t291;

    // 0x142a07733: or rax, rcx
    rax = t292;

    // 0x142a07740: mov r8, r9
    r8 = v7510;

    // 0x142a07743: xor r8, rdi
    r8 = t293;

    // 0x142a07746: imul r8, rdi
    r8 = t294;

    // 0x142a0774a: mov rcx, r8
    rcx = v8319;

    // 0x142a0774d: shr rcx, 0x3c
    rcx = t295;

    // 0x142a07751: mov r10, r8
    r10 = v8319;

    // 0x142a07754: shr r10, 0x20
    r10 = t296;

    // 0x142a07758: shr r10, cl
    r10 = t297;

    // 0x142a0775b: xor r10, r8
    r10 = t298;

    // 0x142a0775e: imul r10, rdi
    r10 = t299;

    // 0x142a07762: xor r10, rdx
    r10 = t300;

    // 0x142a0776f: xor rcx, r10
    rcx = t301;

    // 0x142a07772: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6220;

    // 0x142a07776: mov r8d, edi
    r8 = t302;

    // 0x142a07779: mov r11, r15
    r11 = v7026;

    // 0x142a0777c: and r8d, r11d
    r8 = t303;

    // 0x142a0778d: sub rbx, rsi
    rbx = t304;

    // 0x142a07790: imul rbx, r8
    rbx = t305;

    // 0x142a07797: or rcx, rax
    rcx = t306;

    // 0x142a0779a: sete r8b
    r8 = t307;

    // 0x142a077a8: xor r9, rax
    r9 = t308;

    // 0x142a077ab: imul r9, rax
    r9 = t309;

    // 0x142a077af: mov rcx, r9
    rcx = v8440;

    // 0x142a077b2: shr rcx, 0x3c
    rcx = t310;

    // 0x142a077b6: mov r10, r9
    r10 = v8440;

    // 0x142a077b9: shr r10, 0x20
    r10 = t311;

    // 0x142a077bd: shr r10, cl
    r10 = t312;

    // 0x142a077c0: and r8d, r11d
    r8 = t313;

    // 0x142a077c7: xor r10, r9
    r10 = t314;

    // 0x142a077ca: imul r10, rax
    r10 = t315;

    // 0x142a077ce: xor r10, rdx
    r10 = t316;

    // 0x142a077d8: mov rax, r10
    rax = v8499;

    // 0x142a077db: sub rax, rsi
    rax = t317;

    // 0x142a077de: sub rax, rbx
    rax = t318;

    // 0x142a077eb: add r9, rax
    r9 = t319;

    // 0x142a077ee: imul r9, r8
    r9 = t320;

    // 0x142a077f2: mov ecx, edi
    rcx = t321;

    // 0x142a077f4: mov r10, qword ptr [rbp - 0x18]
    r10 = v6728;

    // 0x142a077f8: and cl, r10b
    rcx = t322;

    // 0x142a077fb: lea rax, [rbx + r9]
    rax = t323;

    // 0x142a07803: add rax, rsi
    rax = t324;

    // 0x142a07810: sub r8, rax
    r8 = t325;

    // 0x142a07813: movzx ecx, cl
    rcx = t326;

    // 0x142a0781d: imul r8, rcx
    r8 = t327;

    // 0x142a07821: add rax, r8
    rax = t328;

    // 0x142a0782e: mov r11, r12
    r11 = v7855;

    // 0x142a07831: xor r11, rdx
    r11 = t329;

    // 0x142a07834: imul r11, rdx
    r11 = t330;

    // 0x142a07838: mov rcx, r11
    rcx = v8630;

    // 0x142a0783b: shr rcx, 0x3c
    rcx = t331;

    // 0x142a0783f: mov r14, r11
    r14 = v8630;

    // 0x142a07842: shr r14, 0x20
    r14 = t332;

    // 0x142a07846: shr r14, cl
    r14 = t333;

    // 0x142a07853: sub rdi, rax
    rdi = t334;

    // 0x142a07856: xor r14, r11
    r14 = t335;

    // 0x142a07859: imul r14, rdx
    r14 = t336;

    // 0x142a07867: mov r11, r12
    r11 = v7855;

    // 0x142a0786a: xor r11, rdx
    r11 = t337;

    // 0x142a0786d: imul r11, rdx
    r11 = t338;

    // 0x142a07871: mov rcx, r11
    rcx = v8691;

    // 0x142a07874: shr rcx, 0x3c
    rcx = t339;

    // 0x142a07878: mov rax, r11
    rax = v8691;

    // 0x142a0787b: shr rax, 0x20
    rax = t340;

    // 0x142a0787f: shr rax, cl
    rax = t341;

    // 0x142a07882: xor rax, r11
    rax = t342;

    // 0x142a07885: imul rax, rdx
    rax = t343;

    // 0x142a07889: xor r14, rax
    r14 = t344;

    // 0x142a07896: xor rdx, r14
    rdx = t345;

    // 0x142a078a3: mov r15, r12
    r15 = v7855;

    // 0x142a078a6: xor r15, r11
    r15 = t346;

    // 0x142a078a9: imul r15, r11
    r15 = t347;

    // 0x142a078ad: mov rcx, r15
    rcx = v8758;

    // 0x142a078b0: shr rcx, 0x3c
    rcx = t348;

    // 0x142a078b4: mov r14, r15
    r14 = v8758;

    // 0x142a078b7: shr r14, 0x20
    r14 = t349;

    // 0x142a078bb: shr r14, cl
    r14 = t350;

    // 0x142a078be: xor r14, r15
    r14 = t351;

    // 0x142a078c1: imul r14, r11
    r14 = t352;

    // 0x142a078c5: xor r14, rax
    r14 = t353;

    // 0x142a078d2: xor rcx, r14
    rcx = t354;

    // 0x142a078d5: mov r14, r10
    r14 = v8552;

    // 0x142a078d8: mov r11d, r14d
    r11 = t355;

    // 0x142a078db: and r11b, byte ptr [rbp - 0x78]
    r11 = t356;

    // 0x142a078eb: or rcx, rdx
    rcx = t357;

    // 0x142a078ee: sete dl
    rdx = t358;

    // 0x142a078f1: and dl, r14b
    rdx = t359;

    // 0x142a078fe: mov r14, r12
    r14 = v7855;

    // 0x142a07901: xor r14, r11
    r14 = t360;

    // 0x142a07904: imul r14, r11
    r14 = t361;

    // 0x142a07908: mov rcx, r14
    rcx = v8870;

    // 0x142a0790b: shr rcx, 0x3c
    rcx = t362;

    // 0x142a0790f: mov r15, r14
    r15 = v8870;

    // 0x142a07912: shr r15, 0x20
    r15 = t363;

    // 0x142a07916: shr r15, cl
    r15 = t364;

    // 0x142a07919: xor r15, r14
    r15 = t365;

    // 0x142a0791c: imul r15, r11
    r15 = t366;

    // 0x142a07920: xor r15, rax
    r15 = t367;

    // 0x142a07936: sete r10b
    r10 = t368;

    // 0x142a0793a: movzx ecx, dl
    rcx = t369;

    // 0x142a0793d: and r10d, ecx
    r10 = t370;

    // 0x142a0794a: xor r12, rdx
    r12 = t371;

    // 0x142a0794d: imul r12, rdx
    r12 = t372;

    // 0x142a07951: mov rcx, r12
    rcx = v8952;

    // 0x142a07954: shr rcx, 0x3c
    rcx = t373;

    // 0x142a07958: mov r11, r12
    r11 = v8952;

    // 0x142a0795b: shr r11, 0x20
    r11 = t374;

    // 0x142a0795f: shr r11, cl
    r11 = t375;

    // 0x142a07962: xor r11, r12
    r11 = t376;

    // 0x142a07965: imul r11, rdx
    r11 = t377;

    // 0x142a07969: xor r11, rax
    r11 = t378;

    // 0x142a0796c: sub r11, rsi
    r11 = t379;

    // 0x142a0796f: sub r11, rbx
    r11 = t380;

    // 0x142a07972: sub r11, r9
    r11 = t381;

    // 0x142a07975: sub r11, r8
    r11 = t382;

    // 0x142a07978: sub r11, rdi
    r11 = v9023;

    // 0x142a07985: add rax, r11
    rax = t383;

    // 0x142a07988: add rsi, qword ptr [rbp - 0x68]
    rsi = t384;

    // 0x142a0798c: add rsi, qword ptr [rbp - 0x40]
    rsi = t385;

    // 0x142a07990: add rsi, r8
    rsi = t386;

    // 0x142a07993: add rsi, rdi
    rsi = v9065;

    // 0x142a079a0: add rbx, rsi
    rbx = t387;

    // 0x142a079a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v6220;

    // 0x142a079a7: mov ecx, r9d
    rcx = t388;

    // 0x142a079aa: xor cl, 0x2f
    rcx = t389;

    // 0x142a079ad: add cl, 0xbe
    rcx = t390;

    // 0x142a079b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v7870;

    // 0x142a079b4: mov rdx, r14
    rdx = v9111;

    // 0x142a079ba: imul rax, r10
    rax = t391;

    // 0x142a079be: add rbx, rax
    rbx = t392;

    // 0x142a079c5: mov rax, qword ptr [rbp - 0x48]
    rax = v7803;

    // 0x142a079c9: sub rax, rdx
    rax = v9145;

    // 0x142a079cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v6564;

    // 0x142a079d0: mov r13, r11
    r13 = v9155;

    // 0x142a079d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v8033;

    // 0x142a079d7: or r13, r15
    r13 = v9159;

    // 0x142a079da: mov rcx, r13
    rcx = v9161;

    // 0x142a079dd: imul rcx, rax
    rcx = t393;

    // 0x142a079e1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8470;

    // 0x142a079e5: or rsi, qword ptr [rbp - 0x28]
    rsi = t394;

    // 0x142a079ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v8594;

    // 0x142a079f4: or rsi, r12
    rsi = t395;

    // 0x142a079f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v7887;

    // 0x142a079fb: sub r8, rdx
    r8 = v9203;

    // 0x142a079fe: sub r8, rcx
    r8 = t396;

    // 0x142a07a01: imul r8, rsi
    r8 = t397;

    // 0x142a07a05: add rdx, rcx
    rdx = v9170;

    // 0x142a07a08: mov rsi, rax
    rsi = v9147;

    // 0x142a07a0b: sub rsi, rcx
    rsi = t398;

    // 0x142a07a0e: add rdx, r8
    rdx = t399;

    // 0x142a07a11: sub rsi, r8
    rsi = t400;

    // 0x142a07a14: mov rcx, r10
    rcx = v8936;

    // 0x142a07a17: mov rax, qword ptr [rbp - 0x10]
    rax = v8826;

    // 0x142a07a1b: or rcx, rax
    rcx = v9259;

    // 0x142a07a22: imul rsi, rcx
    rsi = t401;

    // 0x142a07a26: add rsi, rdx
    rsi = t402;

    // 0x142a07a29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7189;

    // 0x142a07a41: xor rsi, r9
    rsi = t403;

    // 0x142a07a44: mov rcx, r9
    rcx = v9091;

    // 0x142a07a47: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7816;

    // 0x142a07a4e: sub rdx, rsi
    rdx = t404;

    // 0x142a07a5b: add r8, rdx
    r8 = t405;

    // 0x142a07a5e: mov r9, r15
    r9 = v9159;

    // 0x142a07a61: or r9, rax
    r9 = v9348;

    // 0x142a07a64: or r9, r12
    r9 = t406;

    // 0x142a07a67: mov rax, r12
    rax = v9194;

    // 0x142a07a6a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9176;

    // 0x142a07a6e: or r9, rbx
    r9 = t407;

    // 0x142a07a71: mov rdx, r10
    rdx = v8936;

    // 0x142a07a74: or rdx, r11
    rdx = v9375;

    // 0x142a07a77: or rdx, r9
    rdx = t408;

    // 0x142a07a84: add r9, rsi
    r9 = t409;

    // 0x142a07a87: imul r8, rdx
    r8 = t410;

    // 0x142a07a8b: add r9, r8
    r9 = t411;

    // 0x142a07a92: mov rsi, r14
    rsi = v9111;

    // 0x142a07ab3: and r11, r15
    r11 = v9446;

    // 0x142a07ad3: or r12, r15
    r12 = v9480;

    // 0x142a07ad6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7829;

    // 0x142a07add: sub rsi, r12
    rsi = v9525;

    // 0x142a07ae0: imul rsi, rdx
    rsi = t412;

    // 0x142a07ae4: add rsi, r12
    rsi = v9535;

    // 0x142a07af8: mov r11, rcx
    r11 = v9326;

    // 0x142a07afb: xor rdx, rcx
    rdx = t413;

    // 0x142a07b08: sub r9, rdx
    r9 = t414;

    // 0x142a07b15: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6796;

    // 0x142a07b20: add rsi, r9
    rsi = v9571;

    // 0x142a07b23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7393;

    // 0x142a07b27: add rcx, r9
    rcx = t415;

    // 0x142a07b2a: add r8, r9
    r8 = v9571;

    // 0x142a07b2d: mov r9, r13
    r9 = v9161;

    // 0x142a07b30: imul r9, rsi
    r9 = t416;

    // 0x142a07b34: sub rcx, r9
    rcx = t417;

    // 0x142a07b37: imul rcx, rbx
    rcx = t418;

    // 0x142a07b3b: sub r8, r9
    r8 = t419;

    // 0x142a07b3e: add r9, rcx
    r9 = t420;

    // 0x142a07b41: sub r8, rcx
    r8 = t421;

    // 0x142a07b44: sub rsi, r9
    rsi = t422;

    // 0x142a07b47: add rdx, r9
    rdx = t423;

    // 0x142a07b4a: mov r9, rsi
    r9 = v9655;

    // 0x142a07b4d: imul r9, rax
    r9 = t424;

    // 0x142a07b51: sub r8, r9
    r8 = t425;

    // 0x142a07b54: sub rsi, r9
    rsi = t426;

    // 0x142a07b57: add rdx, r9
    rdx = t427;

    // 0x142a07b5f: sub rsi, r8
    rsi = v9685;

    // 0x142a07b62: add rdx, r8
    rdx = v9693;

    // 0x142a07b6f: add r8, rdx
    r8 = t428;

    // 0x142a07b72: imul rsi, r10
    rsi = t429;

    // 0x142a07b76: add r8, rsi
    r8 = t430;

    // 0x142a07b92: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6800;

    // 0x142a07b9a: or sil, byte ptr [rbp - 1]
    rsi = t431;

    // 0x142a07b9e: movzx esi, sil
    rsi = t432;

    // 0x142a07ba2: or rsi, r10
    rsi = t433;

    // 0x142a07ba5: mov r15, r10
    r15 = v8936;

    // 0x142a07ba8: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t434;

    // 0x142a07bb0: add rsi, rdx
    rsi = v9789;

    // 0x142a07bc4: mov r8, r11
    r8 = v9560;

    // 0x142a07bc7: xor rsi, r11
    rsi = t435;

    // 0x142a07bd4: add rdx, rsi
    rdx = t436;

    // 0x142a07bd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v7887;

    // 0x142a07bdb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7857;

    // 0x142a07be2: sub r11, r9
    r11 = v9835;

    // 0x142a07be5: imul r13, r11
    r13 = t437;

    // 0x142a07be9: add r9, r13
    r9 = v9845;

    // 0x142a07bec: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6530;

    // 0x142a07bf3: sub rsi, r9
    rsi = t438;

    // 0x142a07bf6: add rdx, rsi
    rdx = t439;

    // 0x142a07bf9: imul rdx, rbx
    rdx = t440;

    // 0x142a07c07: xor rsi, r8
    rsi = t441;

    // 0x142a07c0a: sub rsi, r9
    rsi = t442;

    // 0x142a07c0d: sub rsi, rdx
    rsi = t443;

    // 0x142a07c1a: add r8, rsi
    r8 = t444;

    // 0x142a07c1d: add r13, rdx
    r13 = t445;

    // 0x142a07c20: mov rsi, r11
    rsi = v9837;

    // 0x142a07c23: sub rsi, r13
    rsi = t446;

    // 0x142a07c26: imul r8, rax
    r8 = t447;

    // 0x142a07c2a: mov r11, rax
    r11 = v9364;

    // 0x142a07c2d: sub rsi, r8
    rsi = t448;

    // 0x142a07c30: imul rsi, qword ptr [rbp - 0x48]
    rsi = t449;

    // 0x142a07c35: add rdx, r9
    rdx = t450;

    // 0x142a07c38: add rdx, r8
    rdx = t451;

    // 0x142a07c3b: add rdx, rsi
    rdx = t452;

    // 0x142a07c4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7790;

    // 0x142a07c53: add rax, rcx
    rax = t453;

    // 0x142a07c56: mov r9, qword ptr [rbp - 0x60]
    r9 = v7870;

    // 0x142a07c5a: sub rcx, r9
    rcx = v9987;

    // 0x142a07c67: add rdx, rcx
    rdx = t454;

    // 0x142a07c6a: add rdx, qword ptr [rbp - 0xb8]
    rdx = t455;

    // 0x142a07c71: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6216;

    // 0x142a07c75: mov r10, qword ptr [rbp - 0x90]
    r10 = v8499;

    // 0x142a07c7c: add r10, rcx
    r10 = t456;

    // 0x142a07c7f: add r10, rbx
    r10 = t457;

    // 0x142a07c82: mov r8, qword ptr [rbp - 0x38]
    r8 = v6564;

    // 0x142a07c8a: sub r10, rdx
    r10 = v10037;

    // 0x142a07c97: add rsi, r10
    rsi = t458;

    // 0x142a07c9a: add r9, rdx
    r9 = v10047;

    // 0x142a07c9d: sub rcx, rdx
    rcx = v9999;

    // 0x142a07ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v8470;

    // 0x142a07ca4: imul rsi, r10
    rsi = t459;

    // 0x142a07ca8: add r9, rsi
    r9 = v10087;

    // 0x142a07cab: sub rcx, rsi
    rcx = t460;

    // 0x142a07cb8: add rdx, rcx
    rdx = t461;

    // 0x142a07cbb: mov r14, qword ptr [rbp - 0x10]
    r14 = v8826;

    // 0x142a07cc3: add rdx, r9
    rdx = v10091;

    // 0x142a07ccd: add rax, qword ptr [rbp - 0xc0]
    rax = t462;

    // 0x142a07ce5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8033;

    // 0x142a07ce9: imul rax, rdx
    rax = t463;

    // 0x142a07cf7: imul rcx, rdx
    rcx = t464;

    // 0x142a07d05: add rdx, rcx
    rdx = t465;

    // 0x142a07d0c: sub rcx, rdx
    rcx = v10171;

    // 0x142a07d19: add rsi, rcx
    rsi = t466;

    // 0x142a07d1c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t467;

    // 0x142a07d21: sub rcx, rsi
    rcx = t468;

    // 0x142a07d2e: add r8, rcx
    r8 = t469;

    // 0x142a07d31: imul r8, r10
    r8 = t470;

    // 0x142a07d35: sub rcx, r8
    rcx = t471;

    // 0x142a07d42: lea r10, [rcx + r9]
    r10 = t472;

    // 0x142a07d46: imul r10, r11
    r10 = t473;

    // 0x142a07d4a: sub rcx, r10
    rcx = t474;

    // 0x142a07d57: add r11, rcx
    r11 = t475;

    // 0x142a07d5e: sub rcx, r11
    rcx = v10249;

    // 0x142a07d61: add rcx, r9
    rcx = t476;

    // 0x142a07d64: imul rcx, r15
    rcx = t477;

    // 0x142a07d68: add rax, rbx
    rax = t478;

    // 0x142a07d6b: add rax, rdx
    rax = v10291;

    // 0x142a07d6e: add rax, rsi
    rax = t479;

    // 0x142a07d71: add rax, r8
    rax = t480;

    // 0x142a07d74: add rax, r10
    rax = t481;

    // 0x142a07d77: add rax, r11
    rax = v10323;

    // 0x142a07d7a: add rax, rcx
    rax = t482;

    // 0x142a07d87: add rcx, rax
    rcx = t483;

    // 0x142a07d8a: add rcx, qword ptr [rbp - 0x18]
    rcx = t484;

    // 0x142a07d8e: mov r12, rdi
    r12 = v9293;

    // 0x142a07d98: pop rbp
    rbp = v6080;

    // 0x1403d1f8d: mov rsp, r12
    rsp = v10365;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9285;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9405;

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
    r9 = v9539;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9735;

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
    rbx = v9793;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5833;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9966;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10399;

    // 0x14014ff7b: mov rax, rcx
    rax = v10393;

    // 0x14014ff88: mov r10, rsi
    r10 = v10527;

    // 0x14014ff8b: imul r10, r8
    r10 = t485;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10535;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t486;

    // 0x14014ff96: mov rcx, r10
    rcx = v10535;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t487;

    // 0x14014ff9d: shr rbx, cl
    rbx = t488;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10449;

    // 0x14014ffa3: xor rbx, r10
    rbx = t489;

    // 0x14014ffa6: imul rbx, r8
    rbx = t490;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t491;

    // 0x14014ffad: shl rax, 0x30
    rax = t492;

    // 0x14014ffb1: or rax, r9
    rax = t493;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t494;

    // 0x14014ffc9: neg rcx
    rcx = t495;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t496;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t497;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t498;

    // 0x14014fff8: imul rdx, rbx
    rdx = t499;

    // 0x140150003: sub r9, rdx
    r9 = t500;

    // 0x140150006: mov rdx, rax
    rdx = v10591;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v10654;

    // 0x140097d94: mov rax, rcx
    rax = v10631;

    // 0x140097da1: mov r10, rcx
    r10 = v10631;

    // 0x140097da4: imul r10, rdx
    r10 = t501;

    // 0x140097da8: mov rsi, r10
    rsi = v10712;

    // 0x140097dab: shr rsi, 0x20
    rsi = t502;

    // 0x140097daf: mov rcx, r10
    rcx = v10712;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t503;

    // 0x140097db6: shr rsi, cl
    rsi = t504;

    // 0x140097db9: xor rsi, r10
    rsi = t505;

    // 0x140097dbc: imul rsi, rdx
    rsi = t506;

    // 0x140097dc0: xor rsi, rax
    rsi = t507;

    // 0x140097dcd: imul rax, rsi
    rax = t508;

    // 0x140097ddb: xor rcx, rax
    rcx = t509;

    // 0x140097de8: imul rax, rsi
    rax = t510;

    // 0x140097df6: xor r11, rax
    r11 = t511;

    // 0x140097e03: imul rax, rsi
    rax = t512;

    // 0x140097e11: xor rsi, rax
    rsi = t513;

    // 0x140097e14: mov r10, rcx
    r10 = v10767;

    // 0x140097e1c: mov rax, r10
    rax = v10804;

    // 0x140097e1f: mul r9
    rax = t514;
    rdx = t515;

    // 0x140097e22: div r8
    rax = t516;
    rdx = t517;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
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
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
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
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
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
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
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
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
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
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t567;
    *(uint8_t*)0x7fff001fef46 = t568;
    *(uint8_t*)0x7fff001fef45 = t569;
    *(uint8_t*)0x7fff001fef44 = t570;
    *(uint8_t*)0x7fff001fef43 = t571;
    *(uint8_t*)0x7fff001fef42 = t572;
    *(uint8_t*)0x7fff001fef41 = t573;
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
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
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
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t588;
    *(uint8_t*)0x7fff001fef9e = t589;
    *(uint8_t*)0x7fff001fef9d = t590;
    *(uint8_t*)0x7fff001fef9c = t591;
    *(uint8_t*)0x7fff001fef9b = t592;
    *(uint8_t*)0x7fff001fef9a = t593;
    *(uint8_t*)0x7fff001fef99 = t594;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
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

    // 0x1403a9693: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14190f9a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14190f9b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400e0640: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400e067c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2d403687cd6318f;

    // 0x1400e0686: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2824;

    // 0x1400e0696: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2d403687cd63190;

    // 0x1400e069d: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2856;

    // 0x1400e06ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9a391fd569e60dc;

    // 0x1400e06b4: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1400e06c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9a391fd569e60db;

    // 0x1400e0704: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1400e0708: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2983;

    // 0x1400e071d: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1400e0729: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t602;
    *(uint8_t*)0x7fff001fed7e = t603;
    *(uint8_t*)0x7fff001fed7d = t604;
    *(uint8_t*)0x7fff001fed7c = t605;
    *(uint8_t*)0x7fff001fed7b = t606;
    *(uint8_t*)0x7fff001fed7a = t607;
    *(uint8_t*)0x7fff001fed79 = t608;
    *(uint64_t*)0x7fff001fed78 = v3026;

    // 0x1400e0734: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3045;

    // 0x1400e073d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t609;
    *(uint8_t*)0x7fff001fedee = t610;
    *(uint8_t*)0x7fff001feded = t611;
    *(uint8_t*)0x7fff001fedec = t612;
    *(uint8_t*)0x7fff001fedeb = t613;
    *(uint8_t*)0x7fff001fedea = t614;
    *(uint8_t*)0x7fff001fede9 = t615;
    *(uint64_t*)0x7fff001fede8 = v3058;

    // 0x1400e074e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v3073;

    // 0x1400e0762: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3088;

    // 0x1400e076e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t623;
    *(uint8_t*)0x7fff001fed86 = t624;
    *(uint8_t*)0x7fff001fed85 = t625;
    *(uint8_t*)0x7fff001fed84 = t626;
    *(uint8_t*)0x7fff001fed83 = t627;
    *(uint8_t*)0x7fff001fed82 = t628;
    *(uint8_t*)0x7fff001fed81 = t629;
    *(uint64_t*)0x7fff001fed80 = v3101;

    // 0x1400e077d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v3114;

    // 0x1400e078e: mov byte ptr [r8 + rax], bl
    *(uint8_t*)0x1af = 0x0;

    // 0x1400e07c9: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1400e07f8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t637;
    *(uint8_t*)0x7fff001fede6 = t638;
    *(uint8_t*)0x7fff001fede5 = t639;
    *(uint8_t*)0x7fff001fede4 = t640;
    *(uint8_t*)0x7fff001fede3 = t641;
    *(uint8_t*)0x7fff001fede2 = t642;
    *(uint8_t*)0x7fff001fede1 = t643;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1400e0800: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3217;

    // 0x1400e0810: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd36c7ebb341d481e;

    // 0x1400e0832: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t644;
    *(uint8_t*)0x7fff001fedfe = t645;
    *(uint8_t*)0x7fff001fedfd = t646;
    *(uint8_t*)0x7fff001fedfc = t647;
    *(uint8_t*)0x7fff001fedfb = t648;
    *(uint8_t*)0x7fff001fedfa = t649;
    *(uint8_t*)0x7fff001fedf9 = t650;
    *(uint64_t*)0x7fff001fedf8 = v3344;

    // 0x1400e089d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3471;

    // 0x1400e08f2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x1400e08fd: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3579;

    // 0x1400e09d8: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3834;

    // 0x1400e09e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t651;
    *(uint8_t*)0x7fff001fedf6 = t652;
    *(uint8_t*)0x7fff001fedf5 = t653;
    *(uint8_t*)0x7fff001fedf4 = t654;
    *(uint8_t*)0x7fff001fedf3 = t655;
    *(uint8_t*)0x7fff001fedf2 = t656;
    *(uint8_t*)0x7fff001fedf1 = t657;
    *(uint64_t*)0x7fff001fedf0 = v3849;

    // 0x1400e0a35: cmp r15, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x1400e0a71: mov dword ptr [rcx + r12], esi
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x1400e0a75: and eax, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x1400e0a7b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t660;
    *(uint8_t*)0x7fff001fee0e = t661;
    *(uint8_t*)0x7fff001fee0d = t662;
    *(uint8_t*)0x7fff001fee0c = t663;
    *(uint8_t*)0x7fff001fee0b = t664;
    *(uint8_t*)0x7fff001fee0a = t665;
    *(uint8_t*)0x7fff001fee09 = t666;
    *(uint64_t*)0x7fff001fee08 = v4022;

    // 0x1400e0b4d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4271;

    // 0x1400e0b97: and r14d, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1400e0b9a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t668;
    *(uint8_t*)0x7fff001fedae = t669;
    *(uint8_t*)0x7fff001fedad = t670;
    *(uint8_t*)0x7fff001fedac = t671;
    *(uint8_t*)0x7fff001fedab = t672;
    *(uint8_t*)0x7fff001fedaa = t673;
    *(uint8_t*)0x7fff001feda9 = t674;
    *(uint64_t*)0x7fff001feda8 = v4362;

    // 0x1400e0bcd: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4265;

    // 0x1400e0be4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4470;

    // 0x1400e0bf4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4494;

    // 0x1400e0d20: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7321d72023e2bb8;

    // 0x1400e0d6f: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4906;

    // 0x1400e0db0: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t675;
    *(uint8_t*)0x7fff001fee16 = t676;
    *(uint8_t*)0x7fff001fee15 = t677;
    *(uint8_t*)0x7fff001fee14 = t678;
    *(uint8_t*)0x7fff001fee13 = t679;
    *(uint8_t*)0x7fff001fee12 = t680;
    *(uint8_t*)0x7fff001fee11 = t681;
    *(uint64_t*)0x7fff001fee10 = v5014;

    // 0x1400e0df3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5100;

    // 0x1400e0e12: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5133;

    // 0x1400e0e1c: cmp rdx, rax
    *(bytes<0>*)<sym> = v5133;

    // 0x1400e0e38: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed58 = v5188;

    // 0x1400e0e6b: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v5014;

    // 0x1400e0e6e: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v5272;

    // 0x1400e0f12: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t689;
    *(uint8_t*)0x7fff001fede6 = t690;
    *(uint8_t*)0x7fff001fede5 = t691;
    *(uint8_t*)0x7fff001fede4 = t692;
    *(uint8_t*)0x7fff001fede3 = t693;
    *(uint8_t*)0x7fff001fede2 = t694;
    *(uint8_t*)0x7fff001fede1 = t695;
    *(uint64_t*)0x7fff001fede0 = v5440;

    // 0x1400e0f2a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t696;
    *(uint8_t*)0x7fff001fedf6 = t697;
    *(uint8_t*)0x7fff001fedf5 = t698;
    *(uint8_t*)0x7fff001fedf4 = t699;
    *(uint8_t*)0x7fff001fedf3 = t700;
    *(uint8_t*)0x7fff001fedf2 = t701;
    *(uint8_t*)0x7fff001fedf1 = t702;
    *(uint64_t*)0x7fff001fedf0 = v5473;

    // 0x1400e0f5e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5527;

    // 0x1400e0f86: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t703;
    *(uint8_t*)0x7fff001fee26 = t704;
    *(uint8_t*)0x7fff001fee25 = t705;
    *(uint8_t*)0x7fff001fee24 = t706;
    *(uint8_t*)0x7fff001fee23 = t707;
    *(uint8_t*)0x7fff001fee22 = t708;
    *(uint8_t*)0x7fff001fee21 = t709;
    *(uint64_t*)0x7fff001fee20 = v5586;

    // 0x1400e1037: mov qword ptr [rsi + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v5773;

    // 0x1400e105b: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t710;
    *(uint8_t*)0x7fff001fef96 = t711;
    *(uint8_t*)0x7fff001fef95 = t712;
    *(uint8_t*)0x7fff001fef94 = t713;
    *(uint8_t*)0x7fff001fef93 = t714;
    *(uint8_t*)0x7fff001fef92 = t715;
    *(uint8_t*)0x7fff001fef91 = t716;
    *(uint64_t*)0x7fff001fef90 = v5800;

    // 0x1400e1073: mov qword ptr [rsi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t717;
    *(uint8_t*)0x7fff001fef9e = t718;
    *(uint8_t*)0x7fff001fef9d = t719;
    *(uint8_t*)0x7fff001fef9c = t720;
    *(uint8_t*)0x7fff001fef9b = t721;
    *(uint8_t*)0x7fff001fef9a = t722;
    *(uint8_t*)0x7fff001fef99 = t723;
    *(uint64_t*)0x7fff001fef98 = v5833;

    // 0x1400e10b7: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v5902;

    // 0x1400e10ce: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v5931;

    // 0x1400e10e6: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t738;
    *(uint8_t*)0x7fff001fefe6 = t739;
    *(uint8_t*)0x7fff001fefe5 = t740;
    *(uint8_t*)0x7fff001fefe4 = t741;
    *(uint8_t*)0x7fff001fefe3 = t742;
    *(uint8_t*)0x7fff001fefe2 = t743;
    *(uint8_t*)0x7fff001fefe1 = t744;
    *(uint64_t*)0x7fff001fefe0 = v5960;

    // 0x1400e10f5: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5981;

    // 0x14043c98e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6084;

    // 0x14043c999: mov qword ptr [r12 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v6097;

    // 0x14043c9a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6084;

    // 0x1400520f9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t745;
    *(uint8_t*)0x7fff001fee46 = t746;
    *(uint8_t*)0x7fff001fee45 = t747;
    *(uint8_t*)0x7fff001fee44 = t748;
    *(uint8_t*)0x7fff001fee43 = t749;
    *(uint8_t*)0x7fff001fee42 = t750;
    *(uint8_t*)0x7fff001fee41 = t751;
    *(uint64_t*)0x7fff001fee40 = v6132;

    // 0x14005210a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t752;
    *(uint8_t*)0x7fff001feff6 = t753;
    *(uint8_t*)0x7fff001feff5 = t754;
    *(uint8_t*)0x7fff001feff4 = t755;
    *(uint8_t*)0x7fff001feff3 = t756;
    *(uint8_t*)0x7fff001feff2 = t757;
    *(uint8_t*)0x7fff001feff1 = t758;
    *(uint64_t*)0x7fff001feff0 = v6153;

    // 0x142a07044: push rbp
    *(uint8_t*)0x7fff001fee37 = t759;
    *(uint8_t*)0x7fff001fee36 = t760;
    *(uint8_t*)0x7fff001fee35 = t761;
    *(uint8_t*)0x7fff001fee34 = t762;
    *(uint8_t*)0x7fff001fee33 = t763;
    *(uint8_t*)0x7fff001fee32 = t764;
    *(uint8_t*)0x7fff001fee31 = t765;
    *(uint64_t*)0x7fff001fee30 = v6080;

    // 0x142a0710f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6257;

    // 0x142a07138: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6361;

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
    *(uint64_t*)0x7fff001fedf8 = v6564;

    // 0x142a071b3: cmp r14, rcx
    *(bytes<0>*)<sym> = t766;

    // 0x142a071bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6603;

    // 0x142a071c1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t767;
    *(uint8_t*)0x7fff001fed56 = t768;
    *(uint8_t*)0x7fff001fed55 = t769;
    *(uint8_t*)0x7fff001fed54 = t770;
    *(uint8_t*)0x7fff001fed53 = t771;
    *(uint8_t*)0x7fff001fed52 = t772;
    *(uint8_t*)0x7fff001fed51 = t773;
    *(uint64_t*)0x7fff001fed50 = v6530;

    // 0x142a071cb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6216;

    // 0x142a07203: cmp r14, rdi
    *(bytes<0>*)<sym> = t774;

    // 0x142a07206: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t775;
    *(uint8_t*)0x7fff001fee2f = t775;

    // 0x142a07216: cmp r14, rdi
    *(bytes<0>*)<sym> = t776;

    // 0x142a0721c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6728;

    // 0x142a07262: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6800;

    // 0x142a07293: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t777;
    *(uint8_t*)0x7fff001fee06 = t778;
    *(uint8_t*)0x7fff001fee05 = t779;
    *(uint8_t*)0x7fff001fee04 = t780;
    *(uint8_t*)0x7fff001fee03 = t781;
    *(uint8_t*)0x7fff001fee02 = t782;
    *(uint8_t*)0x7fff001fee01 = t783;
    *(uint64_t*)0x7fff001fee00 = v6888;

    // 0x142a0736e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6796;

    // 0x142a07387: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7170;

    // 0x142a073a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t784;
    *(uint8_t*)0x7fff001fed5e = t785;
    *(uint8_t*)0x7fff001fed5d = t786;
    *(uint8_t*)0x7fff001fed5c = t787;
    *(uint8_t*)0x7fff001fed5b = t788;
    *(uint8_t*)0x7fff001fed5a = t789;
    *(uint8_t*)0x7fff001fed59 = t790;
    *(uint64_t*)0x7fff001fed58 = v7191;

    // 0x142a073b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t791;
    *(uint8_t*)0x7fff001fede6 = t792;
    *(uint8_t*)0x7fff001fede5 = t793;
    *(uint8_t*)0x7fff001fede4 = t794;
    *(uint8_t*)0x7fff001fede3 = t795;
    *(uint8_t*)0x7fff001fede2 = t796;
    *(uint8_t*)0x7fff001fede1 = t797;
    *(uint64_t*)0x7fff001fede0 = v6220;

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
    *(uint64_t*)0x7fff001fedb0 = v7393;

    // 0x142a07559: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t798;
    *(uint8_t*)0x7fff001fed76 = t799;
    *(uint8_t*)0x7fff001fed75 = t800;
    *(uint8_t*)0x7fff001fed74 = t801;
    *(uint8_t*)0x7fff001fed73 = t802;
    *(uint8_t*)0x7fff001fed72 = t803;
    *(uint8_t*)0x7fff001fed71 = t804;
    *(uint64_t*)0x7fff001fed70 = v7748;

    // 0x142a07576: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t805;
    *(uint8_t*)0x7fff001fedce = t806;
    *(uint8_t*)0x7fff001fedcd = t807;
    *(uint8_t*)0x7fff001fedcc = t808;
    *(uint8_t*)0x7fff001fedcb = t809;
    *(uint8_t*)0x7fff001fedca = t810;
    *(uint8_t*)0x7fff001fedc9 = t811;
    *(uint64_t*)0x7fff001fedc8 = v7790;

    // 0x142a0757f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t812;
    *(uint8_t*)0x7fff001fedee = t813;
    *(uint8_t*)0x7fff001feded = t814;
    *(uint8_t*)0x7fff001fedec = t815;
    *(uint8_t*)0x7fff001fedeb = t816;
    *(uint8_t*)0x7fff001fedea = t817;
    *(uint8_t*)0x7fff001fede9 = t818;
    *(uint64_t*)0x7fff001fede8 = v7803;

    // 0x142a07588: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t819;
    *(uint8_t*)0x7fff001fed96 = t820;
    *(uint8_t*)0x7fff001fed95 = t821;
    *(uint8_t*)0x7fff001fed94 = t822;
    *(uint8_t*)0x7fff001fed93 = t823;
    *(uint8_t*)0x7fff001fed92 = t824;
    *(uint8_t*)0x7fff001fed91 = t825;
    *(uint64_t*)0x7fff001fed90 = v7816;

    // 0x142a07597: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t826;
    *(uint8_t*)0x7fff001fed8e = t827;
    *(uint8_t*)0x7fff001fed8d = t828;
    *(uint8_t*)0x7fff001fed8c = t829;
    *(uint8_t*)0x7fff001fed8b = t830;
    *(uint8_t*)0x7fff001fed8a = t831;
    *(uint8_t*)0x7fff001fed89 = t832;
    *(uint64_t*)0x7fff001fed88 = v7829;

    // 0x142a075a1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7189;

    // 0x142a075b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t833;
    *(uint8_t*)0x7fff001fed86 = t834;
    *(uint8_t*)0x7fff001fed85 = t835;
    *(uint8_t*)0x7fff001fed84 = t836;
    *(uint8_t*)0x7fff001fed83 = t837;
    *(uint8_t*)0x7fff001fed82 = t838;
    *(uint8_t*)0x7fff001fed81 = t839;
    *(uint64_t*)0x7fff001fed80 = v7857;

    // 0x142a075c5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7870;

    // 0x142a075db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7887;

    // 0x142a07612: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t840;
    *(uint8_t*)0x7fff001ff00e = t841;
    *(uint8_t*)0x7fff001ff00d = t842;
    *(uint8_t*)0x7fff001ff00c = t843;
    *(uint8_t*)0x7fff001ff00b = t844;
    *(uint8_t*)0x7fff001ff00a = t845;
    *(uint8_t*)0x7fff001ff009 = t846;
    *(uint64_t*)0x7fff001ff008 = v7502;

    // 0x142a0762c: cmp rbx, rax
    *(bytes<0>*)<sym> = t847;

    // 0x142a07658: and edx, esi
    *(bytes<0>*)<sym> = t848;

    // 0x142a0765a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t849;
    *(uint8_t*)0x7fff001fedde = t850;
    *(uint8_t*)0x7fff001feddd = t851;
    *(uint8_t*)0x7fff001feddc = t852;
    *(uint8_t*)0x7fff001feddb = t853;
    *(uint8_t*)0x7fff001fedda = t854;
    *(uint8_t*)0x7fff001fedd9 = t855;
    *(uint64_t*)0x7fff001fedd8 = v8033;

    // 0x142a07669: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xf8;
    *(uint8_t*)0x7fff001fed7d = 0xbc;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0x9d;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v8062;

    // 0x142a07776: mov r8d, edi
    *(bytes<0>*)<sym> = t856;

    // 0x142a0777c: and r8d, r11d
    *(bytes<0>*)<sym> = t857;

    // 0x142a0777f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t858;
    *(uint8_t*)0x7fff001fee0e = t859;
    *(uint8_t*)0x7fff001fee0d = t860;
    *(uint8_t*)0x7fff001fee0c = t861;
    *(uint8_t*)0x7fff001fee0b = t862;
    *(uint8_t*)0x7fff001fee0a = t863;
    *(uint8_t*)0x7fff001fee09 = t864;
    *(uint64_t*)0x7fff001fee08 = v8383;

    // 0x142a077c0: and r8d, r11d
    *(bytes<0>*)<sym> = t865;

    // 0x142a077c3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t866;
    *(uint8_t*)0x7fff001fee16 = t867;
    *(uint8_t*)0x7fff001fee15 = t868;
    *(uint8_t*)0x7fff001fee14 = t869;
    *(uint8_t*)0x7fff001fee13 = t870;
    *(uint8_t*)0x7fff001fee12 = t871;
    *(uint8_t*)0x7fff001fee11 = t872;
    *(uint64_t*)0x7fff001fee10 = v8470;

    // 0x142a077d1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t873;
    *(uint8_t*)0x7fff001feda6 = t874;
    *(uint8_t*)0x7fff001feda5 = t875;
    *(uint8_t*)0x7fff001feda4 = t876;
    *(uint8_t*)0x7fff001feda3 = t877;
    *(uint8_t*)0x7fff001feda2 = t878;
    *(uint8_t*)0x7fff001feda1 = t879;
    *(uint64_t*)0x7fff001feda0 = v8499;

    // 0x142a077f2: mov ecx, edi
    *(bytes<0>*)<sym> = t856;

    // 0x142a077ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t880;
    *(uint8_t*)0x7fff001fedf6 = t881;
    *(uint8_t*)0x7fff001fedf5 = t882;
    *(uint8_t*)0x7fff001fedf4 = t883;
    *(uint8_t*)0x7fff001fedf3 = t884;
    *(uint8_t*)0x7fff001fedf2 = t885;
    *(uint8_t*)0x7fff001fedf1 = t886;
    *(uint64_t*)0x7fff001fedf0 = v8561;

    // 0x142a07813: movzx ecx, cl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x142a07816: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t889;
    *(uint8_t*)0x7fff001fedae = t890;
    *(uint8_t*)0x7fff001fedad = t891;
    *(uint8_t*)0x7fff001fedac = t892;
    *(uint8_t*)0x7fff001fedab = t893;
    *(uint8_t*)0x7fff001fedaa = t894;
    *(uint8_t*)0x7fff001feda9 = t895;
    *(uint64_t*)0x7fff001feda8 = v8594;

    // 0x142a078d8: mov r11d, r14d
    *(bytes<0>*)<sym> = t896;

    // 0x142a078e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8826;

    // 0x142a0792d: cmp r15, rcx
    *(bytes<0>*)<sym> = t897;

    // 0x142a0793a: movzx ecx, dl
    *(bytes<0>*)<sym> = t898;
    *(bytes<0>*)<sym> = t899;

    // 0x142a0793d: and r10d, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x142a079a7: mov ecx, r9d
    *(bytes<0>*)<sym> = t901;

    // 0x142a079c1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t902;
    *(uint8_t*)0x7fff001fee1e = t903;
    *(uint8_t*)0x7fff001fee1d = t904;
    *(uint8_t*)0x7fff001fee1c = t905;
    *(uint8_t*)0x7fff001fee1b = t906;
    *(uint8_t*)0x7fff001fee1a = t907;
    *(uint8_t*)0x7fff001fee19 = t908;
    *(uint64_t*)0x7fff001fee18 = v9126;

    // 0x142a079e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t909;
    *(uint8_t*)0x7fff001fedf6 = t910;
    *(uint8_t*)0x7fff001fedf5 = t911;
    *(uint8_t*)0x7fff001fedf4 = t912;
    *(uint8_t*)0x7fff001fedf3 = t913;
    *(uint8_t*)0x7fff001fedf2 = t914;
    *(uint8_t*)0x7fff001fedf1 = t915;
    *(uint64_t*)0x7fff001fedf0 = v9176;

    // 0x142a07a1e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t916;
    *(uint8_t*)0x7fff001fedee = t917;
    *(uint8_t*)0x7fff001feded = t918;
    *(uint8_t*)0x7fff001fedec = t919;
    *(uint8_t*)0x7fff001fedeb = t920;
    *(uint8_t*)0x7fff001fedea = t921;
    *(uint8_t*)0x7fff001fede9 = t922;
    *(uint64_t*)0x7fff001fede8 = v9263;

    // 0x142a07a30: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t902;
    *(uint8_t*)0x7fff001fee46 = t903;
    *(uint8_t*)0x7fff001fee45 = t904;
    *(uint8_t*)0x7fff001fee44 = t905;
    *(uint8_t*)0x7fff001fee43 = t906;
    *(uint8_t*)0x7fff001fee42 = t907;
    *(uint8_t*)0x7fff001fee41 = t908;
    *(uint64_t*)0x7fff001fee40 = v9126;

    // 0x142a07a33: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t923;
    *(uint8_t*)0x7fff001fee4e = t924;
    *(uint8_t*)0x7fff001fee4d = t925;
    *(uint8_t*)0x7fff001fee4c = t926;
    *(uint8_t*)0x7fff001fee4b = t927;
    *(uint8_t*)0x7fff001fee4a = t928;
    *(uint8_t*)0x7fff001fee49 = t929;
    *(uint64_t*)0x7fff001fee48 = v9285;

    // 0x142a07a8e: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t930;
    *(uint8_t*)0x7fff001fee76 = t931;
    *(uint8_t*)0x7fff001fee75 = t932;
    *(uint8_t*)0x7fff001fee74 = t933;
    *(uint8_t*)0x7fff001fee73 = t934;
    *(uint8_t*)0x7fff001fee72 = t935;
    *(uint8_t*)0x7fff001fee71 = t936;
    *(uint64_t*)0x7fff001fee70 = v9405;

    // 0x142a07ab9: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07ac6: cmp r11, r15
    *(bytes<0>*)<sym> = v9448;

    // 0x142a07ae7: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t937;
    *(uint8_t*)0x7fff001fef2e = t938;
    *(uint8_t*)0x7fff001fef2d = t939;
    *(uint8_t*)0x7fff001fef2c = t940;
    *(uint8_t*)0x7fff001fef2b = t941;
    *(uint8_t*)0x7fff001fef2a = t942;
    *(uint8_t*)0x7fff001fef29 = t943;
    *(uint64_t*)0x7fff001fef28 = v9539;

    // 0x142a07b79: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t944;
    *(uint8_t*)0x7fff001fef36 = t945;
    *(uint8_t*)0x7fff001fef35 = t946;
    *(uint8_t*)0x7fff001fef34 = t947;
    *(uint8_t*)0x7fff001fef33 = t948;
    *(uint8_t*)0x7fff001fef32 = t949;
    *(uint8_t*)0x7fff001fef31 = t950;
    *(uint64_t*)0x7fff001fef30 = v9735;

    // 0x142a07b9e: movzx esi, sil
    *(bytes<0>*)<sym> = t951;
    *(bytes<0>*)<sym> = t952;

    // 0x142a07bb3: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t953;
    *(uint8_t*)0x7fff001fef96 = t954;
    *(uint8_t*)0x7fff001fef95 = t955;
    *(uint8_t*)0x7fff001fef94 = t956;
    *(uint8_t*)0x7fff001fef93 = t957;
    *(uint8_t*)0x7fff001fef92 = t958;
    *(uint8_t*)0x7fff001fef91 = t959;
    *(uint64_t*)0x7fff001fef90 = v9793;

    // 0x142a07c3e: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t960;
    *(uint8_t*)0x7fff001fefb6 = t961;
    *(uint8_t*)0x7fff001fefb5 = t962;
    *(uint8_t*)0x7fff001fefb4 = t963;
    *(uint8_t*)0x7fff001fefb3 = t964;
    *(uint8_t*)0x7fff001fefb2 = t965;
    *(uint8_t*)0x7fff001fefb1 = t966;
    *(uint64_t*)0x7fff001fefb0 = v9966;

    // 0x142a07cc6: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t967;
    *(uint8_t*)0x7fff001fefde = t968;
    *(uint8_t*)0x7fff001fefdd = t969;
    *(uint8_t*)0x7fff001fefdc = t970;
    *(uint8_t*)0x7fff001fefdb = t971;
    *(uint8_t*)0x7fff001fefda = t972;
    *(uint8_t*)0x7fff001fefd9 = t973;
    *(uint64_t*)0x7fff001fefd8 = v10123;

    // 0x142a07cd4: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t974;
    *(uint8_t*)0x7fff001feff6 = t975;
    *(uint8_t*)0x7fff001feff5 = t976;
    *(uint8_t*)0x7fff001feff4 = t977;
    *(uint8_t*)0x7fff001feff3 = t978;
    *(uint8_t*)0x7fff001feff2 = t979;
    *(uint8_t*)0x7fff001feff1 = t980;
    *(uint64_t*)0x7fff001feff0 = v10142;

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
    *(uint8_t*)0x7fff001feff7 = t981;
    *(uint8_t*)0x7fff001feff6 = t982;
    *(uint8_t*)0x7fff001feff5 = t983;
    *(uint8_t*)0x7fff001feff4 = t984;
    *(uint8_t*)0x7fff001feff3 = t985;
    *(uint8_t*)0x7fff001feff2 = t986;
    *(uint8_t*)0x7fff001feff1 = t987;
    *(uint64_t*)0x7fff001feff0 = v10405;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t988;
    *(uint8_t*)0x7fff001fefee = t989;
    *(uint8_t*)0x7fff001fefed = t990;
    *(uint8_t*)0x7fff001fefec = t991;
    *(uint8_t*)0x7fff001fefeb = t992;
    *(uint8_t*)0x7fff001fefea = t993;
    *(uint8_t*)0x7fff001fefe9 = t994;
    *(uint64_t*)0x7fff001fefe8 = v10413;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t995;
    *(uint8_t*)0x7fff001fefe6 = t996;
    *(uint8_t*)0x7fff001fefe5 = t997;
    *(uint8_t*)0x7fff001fefe4 = t998;
    *(uint8_t*)0x7fff001fefe3 = t999;
    *(uint8_t*)0x7fff001fefe2 = t1000;
    *(uint8_t*)0x7fff001fefe1 = t1001;
    *(uint64_t*)0x7fff001fefe0 = v10445;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1002;
    *(uint8_t*)0x7fff001fefde = t1003;
    *(uint8_t*)0x7fff001fefdd = t1004;
    *(uint8_t*)0x7fff001fefdc = t1005;
    *(uint8_t*)0x7fff001fefdb = t1006;
    *(uint8_t*)0x7fff001fefda = t1007;
    *(uint8_t*)0x7fff001fefd9 = t1008;
    *(uint64_t*)0x7fff001fefd8 = v10443;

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
    *(uint8_t*)0x7fff001fefa7 = t1009;
    *(uint8_t*)0x7fff001fefa6 = t1010;
    *(uint8_t*)0x7fff001fefa5 = t1011;
    *(uint8_t*)0x7fff001fefa4 = t1012;
    *(uint8_t*)0x7fff001fefa3 = t1013;
    *(uint8_t*)0x7fff001fefa2 = t1014;
    *(uint8_t*)0x7fff001fefa1 = t1015;
    *(uint64_t*)0x7fff001fefa0 = v10527;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1016;
    *(uint8_t*)0x7fff001fef9e = t1017;
    *(uint8_t*)0x7fff001fef9d = t1018;
    *(uint8_t*)0x7fff001fef9c = t1019;
    *(uint8_t*)0x7fff001fef9b = t1020;
    *(uint8_t*)0x7fff001fef9a = t1021;
    *(uint8_t*)0x7fff001fef99 = t1022;
    *(uint64_t*)0x7fff001fef98 = v10564;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1023;
    *(uint8_t*)0x7fff001fef96 = t1024;
    *(uint8_t*)0x7fff001fef95 = t1025;
    *(uint8_t*)0x7fff001fef94 = t1026;
    *(uint8_t*)0x7fff001fef93 = t1027;
    *(uint8_t*)0x7fff001fef92 = t1028;
    *(uint8_t*)0x7fff001fef91 = t1029;
    *(uint64_t*)0x7fff001fef90 = v10577;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1030;
```
