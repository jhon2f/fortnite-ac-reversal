# Devirtualized pseudocode — chain bdll_1803df313

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df313` |
| seed | `0xd2fa2d89a44fa31f` |
| insns_emulated | `4000` |
| expected_insns | `1539` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180697976` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3548 |
| raw mem_writes | 3141 |
| stmts after lifting | 6689 |
| constant-only writes before fold | 4450 |
| constant-only writes after fold  | 4450 |
| byte-stores coalesced | 390 |
| stmts killed by DCE | 3245 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x8c8c2e
   rcx = 0xa
   rdx = 0x2a4b9b
   r12 = 0x16da3922b4937769
   r13 = 0x4301d88
   rsp = 0x7fff001fea00
   rip = 0x18069797a
```

## CSE common sub-expressions

```
    t1 = (v4104 >> 0x10)
    t2 = (v4124 - v4078)
    t3 = (v4134 + v4126)
    t4 = (v4146 + v4154)
    t5 = (v4177 ^ v3031)
    t6 = (v4179 - v4197)
    t7 = (v4207 + v4197)
    t8 = zext<?>(v4238)
    t9 = (v4239 - v4236)
   t10 = (v4254 + v4236)
   t11 = (v4328 - v4236)
   t12 = zext<?>(v4584)
   t13 = zext<?>(v4587)
   t14 = zext<?>(v4595)
   t15 = zext<?>(v4600)
   t16 = zext<?>(v4608)
   t17 = zext<?>(v4617)
   t18 = zext<?>(v4620)
   t19 = zext<?>(v4631)
   t20 = concat(extract<63:8>(v4582), 0x1)
   t21 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((~(v4728) & ~(v4732)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4736)
   t24 = zext<?>(v4739)
   t25 = (v4748 << 0x17)
   t26 = (v4632 | v4750)
   t27 = zext<?>(v4764)
   t28 = zext<?>(v4779)
   t29 = zext<?>(v4782)
   t30 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4793)
   t32 = concat(0x0, (((~(v4810) & ~(v4814)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4838)
   t34 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4849)
   t36 = zext<?>(v4857)
   t37 = zext<?>(v4865)
   t38 = (v4874 & v4757)
   t39 = (v4866 << 0x2e)
   t40 = (v4876 + v4892)
   t41 = (v4911 + v4883)
   t42 = (v4942 + v4892)
   t43 = (v4944 - v4927)
   t44 = (v4927 + v4055)
   t45 = (v4995 ^ v4991)
   t46 = (v4997 * v4991)
   t47 = (v5008 >> 0x3c)
   t48 = (v5017 >> 0x20)
   t49 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t50 = (v5026 ^ v5004)
   t51 = (v5042 ^ v5040)
   t52 = (v5044 * v5040)
   t53 = (v5055 >> 0x3c)
   t54 = (v5064 >> 0x20)
   t55 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t56 = (v5033 * v4991)
   t57 = (v5073 ^ v5051)
   t58 = (v5084 * v5040)
   t59 = (v5080 ^ v5091)
   t60 = (v5104 ^ v5102)
   t61 = (v5106 * v5102)
   t62 = (v5117 >> 0x3c)
   t63 = (v5126 >> 0x20)
   t64 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t65 = (v5142 ^ v5095)
   t66 = (v5135 ^ v5113)
   t67 = (v5151 * v5102)
   t68 = (v5158 ^ v5091)
   t69 = (v5169 ^ v5162)
   t70 = (v5171 | v5144)
   t71 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t72 = (v5227 ^ v5225)
   t73 = (v5231 * v5225)
   t74 = (v5242 >> 0x3c)
   t75 = (v5251 >> 0x20)
   t76 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t77 = (v5260 ^ v5238)
   t78 = (v5299 * v5225)
   t79 = (v5306 ^ v5091)
   t80 = concat(0x0, ((v5325 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5331)
   t82 = (v5201 * v5332)
   t83 = (v5358 - v5339)
   t84 = (v5376 + v5339)
   t85 = (v5384 + v5392)
   t86 = (v5460 ^ v5456)
   t87 = (v5462 * v5456)
   t88 = (v5473 >> 0x3c)
   t89 = (v5482 >> 0x20)
   t90 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t91 = (v5491 ^ v5469)
   t92 = (v5517 * v5456)
   t93 = (v5532 ^ v5530)
   t94 = (v5536 * v5530)
   t95 = (v5547 >> 0x3c)
   t96 = (v5556 >> 0x20)
   t97 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t98 = (v5565 ^ v5543)
   t99 = (v5581 ^ v5579)
  t100 = (v5583 * v5579)
  t101 = (v5594 >> 0x3c)
  t102 = (v5603 >> 0x20)
  t103 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t104 = (v5572 * v5530)
  t105 = (v5612 ^ v5590)
  t106 = (v5623 * v5579)
  t107 = (v5630 ^ v5619)
  t108 = (v5643 ^ v5641)
  t109 = (v5645 * v5641)
  t110 = (v5656 >> 0x3c)
  t111 = (v5665 >> 0x20)
  t112 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t113 = (v5681 ^ v5634)
  t114 = (v5674 ^ v5652)
  t115 = (v5690 * v5641)
  t116 = (v5697 ^ v5619)
  t117 = (v5708 ^ v5701)
  t118 = (v5528 ^ v5619)
  t119 = (v5759 + v5741)
  t120 = (v5710 | v5683)
  t121 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t122 = (v5787 ^ v5785)
  t123 = (v5789 * v5785)
  t124 = (v5800 >> 0x3c)
  t125 = (v5809 >> 0x20)
  t126 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t127 = (v5818 ^ v5796)
  t128 = (v5838 * v5785)
  t129 = (v5845 ^ v5619)
  t130 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t131 = (v5877 ^ v5875)
  t132 = (v5879 * v5875)
  t133 = (v5890 >> 0x3c)
  t134 = (v5899 >> 0x20)
  t135 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t136 = zext<?>(v5915)
  t137 = (v5908 ^ v5886)
  t138 = (v5934 * v5875)
  t139 = (v5941 ^ v5091)
  t140 = (v5761 * v5916)
  t141 = (v5967 - v5963)
  t142 = (v5977 + v5969)
  t143 = (v5979 * v5343)
  t144 = (v5987 + v5963)
  t145 = (v6234 - v5991)
  t146 = (v6453 - v5991)
  t147 = (v6460 - v6261)
  t148 = (v6478 + v6470)
  t149 = (v6581 - v5991)
  t150 = (v6583 - v6468)
  t151 = (v6611 ^ v6607)
  t152 = (v6613 * v6607)
  t153 = (v6624 >> 0x3c)
  t154 = (v6633 >> 0x20)
  t155 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t156 = (v6649 + v6599)
  t157 = (v6642 ^ v6620)
  t158 = (v6659 * v6607)
  t159 = (v6672 ^ v6670)
  t160 = (v6676 * v6670)
  t161 = (v6687 >> 0x3c)
  t162 = (v6696 >> 0x20)
  t163 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
  t164 = (v6705 ^ v6683)
  t165 = (v6712 * v6670)
  t166 = (v6666 ^ v6719)
  t167 = (v6732 ^ v6730)
  t168 = (v6734 * v6730)
  t169 = (v6745 >> 0x3c)
  t170 = (v6754 >> 0x20)
  t171 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t172 = (v6770 ^ v6723)
  t173 = (v6763 ^ v6741)
  t174 = (v6779 * v6730)
  t175 = (v6786 ^ v6719)
  t176 = (v6797 ^ v6790)
  t177 = (v6821 + v5991)
  t178 = (v6876 - v6868)
  t179 = (v6799 | v6772)
  t180 = concat(extract<63:8>(v6914), ((v6919 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6914), 0x0)
  t182 = (v6932 ^ v6930)
  t183 = (v6934 * v6930)
  t184 = (v6945 >> 0x3c)
  t185 = (v6954 >> 0x20)
  t186 = (v6956 >> (zext<64>(extract<7:0>(v6947)) & 0x3f))
  t187 = (v6963 ^ v6941)
  t188 = (v6970 * v6930)
  t189 = (v6977 ^ v6719)
  t190 = concat(0x0, ((v6996 == 1) ? 0x1 : 0x0))
  t191 = (v7024 ^ v7022)
  t192 = (v7026 * v7022)
  t193 = (v7037 >> 0x3c)
  t194 = (v7046 >> 0x20)
  t195 = (v7048 >> (zext<64>(extract<7:0>(v7039)) & 0x3f))
  t196 = (v7055 ^ v7033)
  t197 = (v7062 * v7022)
  t198 = (v7069 ^ v6719)
  t199 = (v7091 - v5991)
  t200 = (v7093 - v6836)
  t201 = (v7137 + v7129)
  t202 = (v7172 - v7164)
  t203 = (v7186 ^ v7182)
  t204 = (v7188 * v7182)
  t205 = (v7199 >> 0x3c)
  t206 = (v7208 >> 0x20)
  t207 = (v7210 >> (zext<64>(extract<7:0>(v7201)) & 0x3f))
  t208 = (v7226 ^ v7224)
  t209 = (v7228 * v7224)
  t210 = (v7239 >> 0x3c)
  t211 = (v7248 >> 0x20)
  t212 = (v7250 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t213 = (v7217 ^ v7195)
  t214 = (v7264 * v7182)
  t215 = (v7257 ^ v7235)
  t216 = (v7275 * v7224)
  t217 = (v7271 ^ v7282)
  t218 = (v7293 ^ v7286)
  t219 = (v7304 ^ v7302)
  t220 = (v7306 * v7302)
  t221 = (v7317 >> 0x3c)
  t222 = (v7326 >> 0x20)
  t223 = (v7328 >> (zext<64>(extract<7:0>(v7319)) & 0x3f))
  t224 = (v7335 ^ v7313)
  t225 = (v7342 * v7302)
  t226 = (v7349 ^ v7282)
  t227 = (v7360 ^ v7353)
  t228 = (v7371 ^ v7369)
  t229 = (v7373 * v7369)
  t230 = (v7384 >> 0x3c)
  t231 = (v7393 >> 0x20)
  t232 = (v7395 >> (zext<64>(extract<7:0>(v7386)) & 0x3f))
  t233 = (v7362 | v7295)
  t234 = (v7402 ^ v7380)
  t235 = (v7416 * v7369)
  t236 = (v7423 ^ v7282)
  t237 = (v7434 ^ v7427)
  t238 = (v7436 | v7409)
  t239 = concat(v3592, v3593, v3594, v3595, v5832, v5833, v5834, v5835)
  t240 = concat(0x0, ((v7476 == 1) ? 0x1 : 0x0))
  t241 = (v7499 ^ v7497)
  t242 = (v7501 * v7497)
  t243 = (v7512 >> 0x3c)
  t244 = (v7521 >> 0x20)
  t245 = (v7523 >> (zext<64>(extract<7:0>(v7514)) & 0x3f))
  t246 = (v7530 ^ v7508)
  t247 = (v7537 * v7497)
  t248 = (v7544 ^ v7282)
  t249 = (v7566 - v7568)
  t250 = (v7570 - v6468)
  t251 = (v7626 + v7618)
  t252 = (v7636 + v2792)
  t253 = (v7638 + v6821)
  t254 = zext<?>(v7714)
  t255 = zext<?>(v7717)
  t256 = (v7725 >> 0xa)
  t257 = (v7734 & v7727)
  t258 = zext<?>(v7743)
  t259 = zext<?>(v7751)
  t260 = (v7752 | v7744)
  t261 = (v7736 | v7759)
  t262 = (v7759 << 0x28)
  t263 = zext<?>(v7780)
  t264 = zext<?>(v7783)
  t265 = (v7784 << 0x1e)
  t266 = (v7791 | v7773)
  t267 = (v7805 & v7798)
  t268 = (v7482 + v7798)
  t269 = (v7798 & v7482)
  t270 = (v7814 - v7816)
  t271 = (v7823 & v7833)
  t272 = (v7482 >> 0x29)
  t273 = (v7766 >> 0x1)
  t274 = zext<?>(v7856)
  t275 = zext<?>(v7859)
  t276 = zext<?>(v7875)
  t277 = (v7825 & v7833)
  t278 = zext<?>(v7899)
  t279 = (v7900 << 0x29)
  t280 = (v7921 | v7884)
  t281 = (v7935 | v5332)
  t282 = (v7946 - v7928)
  t283 = (v7956 * v7937)
  t284 = (v7944 >> 0x16)
  t285 = (v7992 - v7928)
  t286 = (v7994 - v7960)
  t287 = (v7958 - v7960)
  t288 = (v7960 + v7928)
  t289 = (v8018 + v8035)
  t290 = (v8010 - v8035)
  t291 = (v8221 + v8213)
  t292 = (v8231 * v7964)
  t293 = (v8250 + v8213)
  t294 = (v8252 - v8246)
  t295 = (v8175 ^ v8291)
  t296 = (v8194 & v8293)
  t297 = (v8293 >> 0x3a)
  t298 = (v8223 - v8246)
  t299 = (v8314 - v8272)
  t300 = (v8307 + v8213)
  t301 = (v8330 - v8246)
  t302 = (v8246 + v8204)
  t303 = (v8362 - v8272)
  t304 = (v8346 + v8272)
  t305 = (v8424 + v8416)
  t306 = (v8479 - v7928)
  t307 = (v8489 * v8233)
  t308 = (v7928 + v8491)
  t309 = -(v8495)
  t310 = (v8491 + v8526)
  t311 = (v8481 - v8530)
  t312 = (v8558 - v8495)
  t313 = (v8565 - v8526)
  t314 = (v8589 + v8581)
  t315 = (v8495 + v8526)
  t316 = (v8634 ^ v8291)
  t317 = (v8642 - v8495)
  t318 = (v8649 - v8526)
  t319 = (v8781 + v8760)
  t320 = (v8791 * v7964)
  t321 = zext<?>(v8798)
  t322 = (v8799 + v8760)
  t323 = (v8801 - v8793)
  t324 = (v8783 - v8793)
  t325 = (v8823 - v8819)
  t326 = (v8300 + v8809)
  t327 = (v8843 - v8793)
  t328 = (v8870 - v8819)
  t329 = (v8906 + v8809)
  t330 = (v8908 - v8793)
  t331 = (v8918 - v8819)
  t332 = (v8793 + v8936)
  t333 = (v8944 + v8819)
  t334 = (0x5ce92 + (v9087 + v9089))
  t335 = concat(extract<63:8>(v9038), 0x1)
  t336 = concat(extract<63:8>(v9038), 0x0)
  t337 = (v9219 - v9217)
  t338 = (v9229 * v9221)
  t339 = (v9221 - v9231)
  t340 = (v9231 + v9217)
  t341 = (v9251 - v9243)
  t342 = (v9243 + v9263)
  t343 = (v9235 - v9263)
  t344 = (v9289 ^ v9287)
  t345 = (v9291 * v9287)
  t346 = (v9302 >> 0x3c)
  t347 = (v9311 >> 0x20)
  t348 = (v9313 >> (zext<64>(extract<7:0>(v9304)) & 0x3f))
  t349 = (v9320 ^ v9298)
  t350 = (v9346 * v9287)
  t351 = (v9359 ^ v9357)
  t352 = (v9361 * v9357)
  t353 = (v9372 >> 0x3c)
  t354 = (v9381 >> 0x20)
  t355 = (v9383 >> (zext<64>(extract<7:0>(v9374)) & 0x3f))
  t356 = (v9390 ^ v9368)
  t357 = (v9397 * v9357)
  t358 = (v9404 ^ v9353)
  t359 = (v9415 ^ v9408)
  t360 = (v9424 + v9417)
  t361 = (v9434 & v9436)
  t362 = (v9426 + v9445)
  t363 = (v9447 & v9436)
  t364 = (v9456 * v9445)
  t365 = (v9462 * v9458)
  t366 = (v9458 * v9468)
  t367 = (v9470 + v9445)
  t368 = (v9482 - v9445)
  t369 = (v9426 >> 0x29)
  t370 = zext<?>(v9516)
  t371 = (v9517 << 0x29)
  t372 = (v9525 | v9449)
  t373 = (v9539 * v9532)
  t374 = (v9541 + v9484)
  t375 = (v9545 * v9553)
  t376 = (v9474 + v9555)
  t377 = (v9464 - v9555)
  t378 = (v9559 + v9583)
  t379 = (v9575 + v9567)
  t380 = (v9595 - v9583)
  t381 = (v9567 - v9583)
  t382 = (v9666 | v9668)
  t383 = (v9709 - v9707)
  t384 = (v9700 * v9711)
  t385 = (v9753 >> 0x18)
  t386 = (v9719 + v9707)
  t387 = (v9762 - v9755)
  t388 = (v9727 - v9755)
  t389 = (v9807 + v9799)
  t390 = (v9872 - v9870)
  t391 = (v9884 * v9874)
  t392 = (v9870 + v9886)
  t393 = (v9874 - v9886)
  t394 = (v9755 - v9890)
  t395 = (v9890 + v9916)
  t396 = (v9898 - v9916)
  t397 = (v9972 + v4179)
  t398 = (v9986 * v9976)
  t399 = (v9978 - v9990)
  t400 = (v9976 - v9990)
  t401 = (v10006 - v10002)
  t402 = (v9990 + v4055)
  t403 = (v10026 + v10002)
  t404 = (v10061 ^ v9408)
  t405 = (v10074 * v10070)
  t406 = (v10063 * v10070)
  t407 = (v10076 + v10084)
  t408 = (v10094 * v10086)
  t409 = (v10100 + v10096)
  t410 = (v10080 - v10102)
  t411 = (v10120 + v10110)
  t412 = (v10072 - v10118)
  t413 = (v10122 * v9553)
  t414 = (v10130 - v10138)
  t415 = (v10142 + v10150)
  t416 = (v10162 - v10096)
  t417 = (v10096 + v10138)
  t418 = (v10170 - v10138)
  t419 = (v10188 * v9988)
  t420 = (v10194 + v10190)
  t421 = (v10086 - v10178)
  t422 = (v10214 - v10210)
  t423 = (v10180 - v10210)
  t424 = (v8936 + v10178)
  t425 = (v10152 - v10244)
  t426 = (v10260 + v10244)
  t427 = (v10365 + v7073)
  t428 = (v10432 - v10430)
  t429 = (v10442 + v10434)
  t430 = (v10444 * v9553)
  t431 = (v10452 + v10430)
  t432 = (v10464 - v10456)
  t433 = (v10474 + v10466)
  t434 = (v10488 - v10456)
  t435 = (v10508 + v10506)
  t436 = (v10456 + v10363)
  t437 = (v10534 + v10526)
  t438 = (v10190 - v10206)
  t439 = (v10569 + v10567)
  t440 = (v10591 + v10583)
  t441 = (v10613 + v10605)
  t442 = (v10637 + v10627)
  t443 = (v10651 * v10567)
  t444 = (v10657 + v10567)
  t445 = (v10653 + v2920)
  t446 = (v10677 + v10206)
  t447 = (v10733 + v10725)
  t448 = (v10735 + v9091)
  t449 = (v11609 * v11605)
  t450 = (v11676 * v11605)
  t451 = (v11678 + v11696)
  t452 = (v11704 - v11630)
  t453 = (v11720 + v11712)
  t454 = (v11743 + v11630)
  t455 = (v11764 + v11785)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2050)
  t464 = extract<55:48>(v2050)
  t465 = extract<47:40>(v2050)
  t466 = extract<39:32>(v2050)
  t467 = extract<31:24>(v2050)
  t468 = extract<23:16>(v2050)
  t469 = extract<15:8>(v2050)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2048)
  t478 = extract<55:48>(v2048)
  t479 = extract<47:40>(v2048)
  t480 = extract<39:32>(v2048)
  t481 = extract<31:24>(v2048)
  t482 = extract<23:16>(v2048)
  t483 = extract<15:8>(v2048)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2054)
  t499 = extract<55:48>(v2054)
  t500 = extract<47:40>(v2054)
  t501 = extract<39:32>(v2054)
  t502 = extract<31:24>(v2054)
  t503 = extract<23:16>(v2054)
  t504 = extract<15:8>(v2054)
  t505 = extract<63:56>(v2051)
  t506 = extract<55:48>(v2051)
  t507 = extract<47:40>(v2051)
  t508 = extract<39:32>(v2051)
  t509 = extract<31:24>(v2051)
  t510 = extract<23:16>(v2051)
  t511 = extract<15:8>(v2051)
  t512 = extract<63:56>(v2247)
  t513 = extract<55:48>(v2247)
  t514 = extract<47:40>(v2247)
  t515 = extract<39:32>(v2247)
  t516 = extract<31:24>(v2247)
  t517 = extract<23:16>(v2247)
  t518 = extract<15:8>(v2247)
  t519 = extract<63:56>(v2058)
  t520 = extract<55:48>(v2058)
  t521 = extract<47:40>(v2058)
  t522 = extract<39:32>(v2058)
  t523 = extract<31:24>(v2058)
  t524 = extract<23:16>(v2058)
  t525 = extract<15:8>(v2058)
  t526 = extract<63:56>(v2053)
  t527 = extract<55:48>(v2053)
  t528 = extract<47:40>(v2053)
  t529 = extract<39:32>(v2053)
  t530 = extract<31:24>(v2053)
  t531 = extract<23:16>(v2053)
  t532 = extract<15:8>(v2053)
  t533 = extract<63:56>(v2057)
  t534 = extract<55:48>(v2057)
  t535 = extract<47:40>(v2057)
  t536 = extract<39:32>(v2057)
  t537 = extract<31:24>(v2057)
  t538 = extract<23:16>(v2057)
  t539 = extract<15:8>(v2057)
  t540 = extract<63:56>(v2805)
  t541 = extract<55:48>(v2805)
  t542 = extract<47:40>(v2805)
  t543 = extract<39:32>(v2805)
  t544 = extract<31:24>(v2805)
  t545 = extract<23:16>(v2805)
  t546 = extract<15:8>(v2805)
  t547 = extract<63:56>(v2818)
  t548 = extract<55:48>(v2818)
  t549 = extract<47:40>(v2818)
  t550 = extract<39:32>(v2818)
  t551 = extract<31:24>(v2818)
  t552 = extract<23:16>(v2818)
  t553 = extract<15:8>(v2818)
  t554 = extract<63:56>(v2953)
  t555 = extract<55:48>(v2953)
  t556 = extract<47:40>(v2953)
  t557 = extract<39:32>(v2953)
  t558 = extract<31:24>(v2953)
  t559 = extract<23:16>(v2953)
  t560 = extract<15:8>(v2953)
  t561 = extract<63:56>(v2966)
  t562 = extract<55:48>(v2966)
  t563 = extract<47:40>(v2966)
  t564 = extract<39:32>(v2966)
  t565 = extract<31:24>(v2966)
  t566 = extract<23:16>(v2966)
  t567 = extract<15:8>(v2966)
  t568 = extract<63:56>(v2979)
  t569 = extract<55:48>(v2979)
  t570 = extract<47:40>(v2979)
  t571 = extract<39:32>(v2979)
  t572 = extract<31:24>(v2979)
  t573 = extract<23:16>(v2979)
  t574 = extract<15:8>(v2979)
  t575 = extract<63:56>(v2992)
  t576 = extract<55:48>(v2992)
  t577 = extract<47:40>(v2992)
  t578 = extract<39:32>(v2992)
  t579 = extract<31:24>(v2992)
  t580 = extract<23:16>(v2992)
  t581 = extract<15:8>(v2992)
  t582 = extract<63:56>(v3005)
  t583 = extract<55:48>(v3005)
  t584 = extract<47:40>(v3005)
  t585 = extract<39:32>(v3005)
  t586 = extract<31:24>(v3005)
  t587 = extract<23:16>(v3005)
  t588 = extract<15:8>(v3005)
  t589 = extract<63:56>(v3018)
  t590 = extract<55:48>(v3018)
  t591 = extract<47:40>(v3018)
  t592 = extract<39:32>(v3018)
  t593 = extract<31:24>(v3018)
  t594 = extract<23:16>(v3018)
  t595 = extract<15:8>(v3018)
  t596 = extract<63:56>(v3031)
  t597 = extract<55:48>(v3031)
  t598 = extract<47:40>(v3031)
  t599 = extract<39:32>(v3031)
  t600 = extract<31:24>(v3031)
  t601 = extract<23:16>(v3031)
  t602 = extract<15:8>(v3031)
  t603 = extract<63:56>(v3046)
  t604 = extract<55:48>(v3046)
  t605 = extract<47:40>(v3046)
  t606 = extract<39:32>(v3046)
  t607 = extract<31:24>(v3046)
  t608 = extract<23:16>(v3046)
  t609 = extract<15:8>(v3046)
  t610 = extract<63:56>(v4106)
  t611 = extract<55:48>(v4106)
  t612 = extract<47:40>(v4106)
  t613 = extract<39:32>(v4106)
  t614 = extract<31:24>(v4106)
  t615 = extract<23:16>(v4106)
  t616 = extract<15:8>(v4106)
  t617 = extract<63:56>(v4158)
  t618 = extract<55:48>(v4158)
  t619 = extract<47:40>(v4158)
  t620 = extract<39:32>(v4158)
  t621 = extract<31:24>(v4158)
  t622 = extract<23:16>(v4158)
  t623 = extract<15:8>(v4158)
  t624 = extract<63:56>(v4179)
  t625 = extract<55:48>(v4179)
  t626 = extract<47:40>(v4179)
  t627 = extract<39:32>(v4179)
  t628 = extract<31:24>(v4179)
  t629 = extract<23:16>(v4179)
  t630 = extract<15:8>(v4179)
  t631 = (0xffffff & extract<31:0>(v4236))
  t632 = extract<31:0>(v4582)
  t633 = (v4584 | 0x3fffff)
  t634 = extract<31:0>((v4582 + v4580))
  t635 = (v4595 & 0x7fffff)
  t636 = -(v4587)
  t637 = extract<31:0>((v4582 + v4609))
  t638 = (v4617 + 0x3fffff)
  t639 = (v4620 & 0x7fffff)
  t640 = extract<63:56>(v4661)
  t641 = extract<55:48>(v4661)
  t642 = extract<47:40>(v4661)
  t643 = extract<39:32>(v4661)
  t644 = extract<31:24>(v4661)
  t645 = extract<23:16>(v4661)
  t646 = extract<15:8>(v4661)
  t647 = (v4600 - 0x3fffff)
  t648 = (v4631 - v4600)
  t649 = extract<31:0>(v4717)
  t650 = (v4736 - extract<31:0>(v4734))
  t651 = (extract<31:0>(v4629) >> 0x17)
  t652 = (v4779 + v4764)
  t653 = (extract<31:0>(v4791) & extract<31:0>(v4717))
  t654 = (v4739 - v4782)
  t655 = extract<63:56>(v4211)
  t656 = extract<55:48>(v4211)
  t657 = extract<47:40>(v4211)
  t658 = extract<39:32>(v4211)
  t659 = extract<31:24>(v4211)
  t660 = extract<23:16>(v4211)
  t661 = extract<15:8>(v4211)
  t662 = (v4764 + extract<31:0>(v4734))
  t663 = (extract<31:0>(v4847) & extract<31:0>(v4734))
  t664 = (v4849 | extract<31:0>(v4816))
  t665 = (v4793 - v4857)
  t666 = extract<63:56>(v4972)
  t667 = extract<55:48>(v4972)
  t668 = extract<47:40>(v4972)
  t669 = extract<39:32>(v4972)
  t670 = extract<31:24>(v4972)
  t671 = extract<23:16>(v4972)
  t672 = extract<15:8>(v4972)
  t673 = extract<63:56>(v4258)
  t674 = extract<55:48>(v4258)
  t675 = extract<47:40>(v4258)
  t676 = extract<39:32>(v4258)
  t677 = extract<31:24>(v4258)
  t678 = extract<23:16>(v4258)
  t679 = extract<15:8>(v4258)
  t680 = extract<63:56>(v5282)
  t681 = extract<55:48>(v5282)
  t682 = extract<47:40>(v5282)
  t683 = extract<39:32>(v5282)
  t684 = extract<31:24>(v5282)
  t685 = extract<23:16>(v5282)
  t686 = extract<15:8>(v5282)
  t687 = (v5310 - v5317)
  t688 = (extract<31:0>(v5329) & extract<31:0>(v5223))
  t689 = extract<63:56>(v5332)
  t690 = extract<55:48>(v5332)
  t691 = extract<47:40>(v5332)
  t692 = extract<39:32>(v5332)
  t693 = extract<31:24>(v5331)
  t694 = extract<23:16>(v5331)
  t695 = extract<15:8>(v5331)
  t696 = extract<63:56>(v5396)
  t697 = extract<55:48>(v5396)
  t698 = extract<47:40>(v5396)
  t699 = extract<39:32>(v5396)
  t700 = extract<31:24>(v5396)
  t701 = extract<23:16>(v5396)
  t702 = extract<15:8>(v5396)
  t703 = extract<63:56>(v5741)
  t704 = extract<55:48>(v5741)
  t705 = extract<47:40>(v5741)
  t706 = extract<39:32>(v5741)
  t707 = extract<31:24>(v5741)
  t708 = extract<23:16>(v5741)
  t709 = extract<15:8>(v5741)
  t710 = (v5849 - v5856)
  t711 = (extract<31:0>(v5873) & extract<31:0>(v5783))
  t712 = extract<63:56>(v5916)
  t713 = extract<55:48>(v5916)
  t714 = extract<47:40>(v5916)
  t715 = extract<39:32>(v5916)
  t716 = extract<31:24>(v5915)
  t717 = extract<23:16>(v5915)
  t718 = extract<15:8>(v5915)
  t719 = extract<63:56>(v5945)
  t720 = extract<55:48>(v5945)
  t721 = extract<47:40>(v5945)
  t722 = extract<39:32>(v5945)
  t723 = extract<31:24>(v5945)
  t724 = extract<23:16>(v5945)
  t725 = extract<15:8>(v5945)
  t726 = extract<63:56>(v6318)
  t727 = extract<55:48>(v6318)
  t728 = extract<47:40>(v6318)
  t729 = extract<39:32>(v6318)
  t730 = extract<31:24>(v6318)
  t731 = extract<23:16>(v6318)
  t732 = extract<15:8>(v6318)
  t733 = extract<63:56>(v6821)
  t734 = extract<55:48>(v6821)
  t735 = extract<47:40>(v6821)
  t736 = extract<39:32>(v6821)
  t737 = extract<31:24>(v6821)
  t738 = extract<23:16>(v6821)
  t739 = extract<15:8>(v6821)
  t740 = extract<63:56>(v6468)
  t741 = extract<55:48>(v6468)
  t742 = extract<47:40>(v6468)
  t743 = extract<39:32>(v6468)
  t744 = extract<31:24>(v6468)
  t745 = extract<23:16>(v6468)
  t746 = extract<15:8>(v6468)
  t747 = extract<63:56>(v5991)
  t748 = extract<55:48>(v5991)
  t749 = extract<47:40>(v5991)
  t750 = extract<39:32>(v5991)
  t751 = extract<31:24>(v5991)
  t752 = extract<23:16>(v5991)
  t753 = extract<15:8>(v5991)
  t754 = (v6981 - v6988)
  t755 = extract<63:56>(v7073)
  t756 = extract<55:48>(v7073)
  t757 = extract<47:40>(v7073)
  t758 = extract<39:32>(v7073)
  t759 = extract<31:24>(v7073)
  t760 = extract<23:16>(v7073)
  t761 = extract<15:8>(v7073)
  t762 = extract<63:56>(v7548)
  t763 = extract<55:48>(v7548)
  t764 = extract<47:40>(v7548)
  t765 = extract<39:32>(v7548)
  t766 = extract<31:24>(v7548)
  t767 = extract<23:16>(v7548)
  t768 = extract<15:8>(v7548)
  t769 = extract<63:56>(v7693)
  t770 = extract<55:48>(v7693)
  t771 = extract<47:40>(v7693)
  t772 = extract<39:32>(v7693)
  t773 = extract<31:24>(v7693)
  t774 = extract<23:16>(v7693)
  t775 = extract<15:8>(v7693)
  t776 = extract<31:0>(v7712)
  t777 = (v7714 & 0xffc00)
  t778 = (extract<31:0>(v7727) & 0x3ffffc00)
  t779 = (v7717 >> 0xa)
  t780 = (v7780 & 0x3ff)
  t781 = extract<31:0>(v7842)
  t782 = (v7856 & extract<31:0>(v7849))
  t783 = (v7835 - v7807)
  t784 = ((extract<31:0>(v7842) + extract<31:0>(v7849)) + zext<?>(v7869))
  t785 = (v7835 - v7884)
  t786 = (v7875 - (v7859 + zext<?>(v7893)))
  t787 = extract<63:56>(v8143)
  t788 = extract<55:48>(v8143)
  t789 = extract<47:40>(v8143)
  t790 = extract<39:32>(v8143)
  t791 = extract<31:24>(v8143)
  t792 = extract<23:16>(v8143)
  t793 = extract<15:8>(v8143)
  t794 = extract<63:56>(v7964)
  t795 = extract<55:48>(v7964)
  t796 = extract<47:40>(v7964)
  t797 = extract<39:32>(v7964)
  t798 = extract<31:24>(v7964)
  t799 = extract<23:16>(v7964)
  t800 = extract<15:8>(v7964)
  t801 = extract<63:56>(v8460)
  t802 = extract<55:48>(v8460)
  t803 = extract<47:40>(v8460)
  t804 = extract<39:32>(v8460)
  t805 = extract<31:24>(v8460)
  t806 = extract<23:16>(v8460)
  t807 = extract<15:8>(v8460)
  t808 = extract<15:0>(v2992)
  t809 = zext<?>(v8797)
  t810 = extract<63:56>(v9091)
  t811 = extract<55:48>(v9091)
  t812 = extract<47:40>(v9091)
  t813 = extract<39:32>(v9091)
  t814 = extract<31:24>(v9091)
  t815 = extract<23:16>(v9091)
  t816 = extract<15:8>(v9091)
  t817 = extract<63:56>(v9117)
  t818 = extract<55:48>(v9117)
  t819 = extract<47:40>(v9117)
  t820 = extract<39:32>(v9117)
  t821 = extract<31:24>(v9117)
  t822 = extract<23:16>(v9117)
  t823 = extract<15:8>(v9117)
  t824 = extract<63:56>(v9130)
  t825 = extract<55:48>(v9130)
  t826 = extract<47:40>(v9130)
  t827 = extract<39:32>(v9130)
  t828 = extract<31:24>(v9130)
  t829 = extract<23:16>(v9130)
  t830 = extract<15:8>(v9130)
  t831 = extract<63:56>(v8741)
  t832 = extract<55:48>(v8741)
  t833 = extract<47:40>(v8741)
  t834 = extract<39:32>(v8741)
  t835 = extract<31:24>(v8741)
  t836 = extract<23:16>(v8741)
  t837 = extract<15:8>(v8741)
  t838 = extract<63:56>(v9038)
  t839 = extract<55:48>(v9038)
  t840 = extract<47:40>(v9038)
  t841 = extract<39:32>(v9038)
  t842 = extract<31:24>(v9038)
  t843 = extract<23:16>(v9038)
  t844 = extract<15:8>(v9038)
  t845 = extract<63:56>(v9327)
  t846 = extract<55:48>(v9327)
  t847 = extract<47:40>(v9327)
  t848 = extract<39:32>(v9327)
  t849 = extract<31:24>(v9327)
  t850 = extract<23:16>(v9327)
  t851 = extract<15:8>(v9327)
  t852 = (v9449 - v9438)
  t853 = ((extract<31:0>(v9501) + 0x3f) + zext<?>(v9510))
  t854 = extract<63:56>(v9645)
  t855 = extract<55:48>(v9645)
  t856 = extract<47:40>(v9645)
  t857 = extract<39:32>(v9645)
  t858 = extract<31:24>(v9645)
  t859 = extract<23:16>(v9645)
  t860 = extract<15:8>(v9645)
  t861 = extract<63:56>(v9851)
  t862 = extract<55:48>(v9851)
  t863 = extract<47:40>(v9851)
  t864 = extract<39:32>(v9851)
  t865 = extract<31:24>(v9851)
  t866 = extract<23:16>(v9851)
  t867 = extract<15:8>(v9851)
  t868 = extract<63:56>(v9942)
  t869 = extract<55:48>(v9942)
  t870 = extract<47:40>(v9942)
  t871 = extract<39:32>(v9942)
  t872 = extract<31:24>(v9942)
  t873 = extract<23:16>(v9942)
  t874 = extract<15:8>(v9942)
  t875 = extract<63:56>(v9764)
  t876 = extract<55:48>(v9764)
  t877 = extract<47:40>(v9764)
  t878 = extract<39:32>(v9764)
  t879 = extract<31:24>(v9764)
  t880 = extract<23:16>(v9764)
  t881 = extract<15:8>(v9764)
  t882 = extract<63:56>(v10042)
  t883 = extract<55:48>(v10042)
  t884 = extract<47:40>(v10042)
  t885 = extract<39:32>(v10042)
  t886 = extract<31:24>(v10042)
  t887 = extract<23:16>(v10042)
  t888 = extract<15:8>(v10042)
  t889 = extract<63:56>(v10342)
  t890 = extract<55:48>(v10342)
  t891 = extract<47:40>(v10342)
  t892 = extract<39:32>(v10342)
  t893 = extract<31:24>(v10342)
  t894 = extract<23:16>(v10342)
  t895 = extract<15:8>(v10342)
  t896 = extract<63:56>(v10548)
  t897 = extract<55:48>(v10548)
  t898 = extract<47:40>(v10548)
  t899 = extract<39:32>(v10548)
  t900 = extract<31:24>(v10548)
  t901 = extract<23:16>(v10548)
  t902 = extract<15:8>(v10548)
  t903 = extract<63:56>(v10779)
  t904 = extract<55:48>(v10779)
  t905 = extract<47:40>(v10779)
  t906 = extract<39:32>(v10779)
  t907 = extract<31:24>(v10779)
  t908 = extract<23:16>(v10779)
  t909 = extract<15:8>(v10779)
  t910 = extract<63:56>(v10833)
  t911 = extract<55:48>(v10833)
  t912 = extract<47:40>(v10833)
  t913 = extract<39:32>(v10833)
  t914 = extract<31:24>(v10833)
  t915 = extract<23:16>(v10833)
  t916 = extract<15:8>(v10833)
  t917 = extract<63:56>(v10785)
  t918 = extract<55:48>(v10785)
  t919 = extract<47:40>(v10785)
  t920 = extract<39:32>(v10785)
  t921 = extract<31:24>(v10785)
  t922 = extract<23:16>(v10785)
  t923 = extract<15:8>(v10785)
  t924 = extract<63:56>(v10921)
  t925 = extract<55:48>(v10921)
  t926 = extract<47:40>(v10921)
  t927 = extract<39:32>(v10921)
  t928 = extract<31:24>(v10921)
  t929 = extract<23:16>(v10921)
  t930 = extract<15:8>(v10921)
  t931 = extract<63:56>(v10813)
  t932 = extract<55:48>(v10813)
  t933 = extract<47:40>(v10813)
  t934 = extract<39:32>(v10813)
  t935 = extract<31:24>(v10813)
  t936 = extract<23:16>(v10813)
  t937 = extract<15:8>(v10813)
  t938 = extract<63:56>(v10793)
  t939 = extract<55:48>(v10793)
  t940 = extract<47:40>(v10793)
  t941 = extract<39:32>(v10793)
  t942 = extract<31:24>(v10793)
  t943 = extract<23:16>(v10793)
  t944 = extract<15:8>(v10793)
  t945 = extract<63:56>(v10795)
  t946 = extract<55:48>(v10795)
  t947 = extract<47:40>(v10795)
  t948 = extract<39:32>(v10795)
  t949 = extract<31:24>(v10795)
  t950 = extract<23:16>(v10795)
  t951 = extract<15:8>(v10795)
  t952 = extract<63:56>(v10805)
  t953 = extract<55:48>(v10805)
  t954 = extract<47:40>(v10805)
  t955 = extract<39:32>(v10805)
  t956 = extract<31:24>(v10805)
  t957 = extract<23:16>(v10805)
  t958 = extract<15:8>(v10805)
  t959 = extract<63:56>(v11048)
  t960 = extract<55:48>(v11048)
  t961 = extract<47:40>(v11048)
  t962 = extract<39:32>(v11048)
  t963 = extract<31:24>(v11048)
  t964 = extract<23:16>(v11048)
  t965 = extract<15:8>(v11048)
  t966 = extract<63:56>(v10807)
  t967 = extract<55:48>(v10807)
  t968 = extract<47:40>(v10807)
  t969 = extract<39:32>(v10807)
  t970 = extract<31:24>(v10807)
  t971 = extract<23:16>(v10807)
  t972 = extract<15:8>(v10807)
  t973 = extract<63:56>(v11045)
  t974 = extract<55:48>(v11045)
  t975 = extract<47:40>(v11045)
  t976 = extract<39:32>(v11045)
  t977 = extract<31:24>(v11045)
  t978 = extract<23:16>(v11045)
  t979 = extract<15:8>(v11045)
  t980 = extract<63:56>(v10821)
  t981 = extract<55:48>(v10821)
  t982 = extract<47:40>(v10821)
  t983 = extract<39:32>(v10821)
  t984 = extract<31:24>(v10821)
  t985 = extract<23:16>(v10821)
  t986 = extract<15:8>(v10821)
  t987 = extract<63:56>(v10825)
  t988 = extract<55:48>(v10825)
  t989 = extract<47:40>(v10825)
  t990 = extract<39:32>(v10825)
  t991 = extract<31:24>(v10825)
  t992 = extract<23:16>(v10825)
  t993 = extract<15:8>(v10825)
  t994 = extract<63:56>(v11209)
  t995 = extract<55:48>(v11209)
  t996 = extract<47:40>(v11209)
  t997 = extract<39:32>(v11209)
  t998 = extract<31:24>(v11209)
  t999 = extract<23:16>(v11209)
  t1000 = extract<15:8>(v11209)
  t1001 = extract<63:56>(v10835)
  t1002 = extract<55:48>(v10835)
  t1003 = extract<47:40>(v10835)
  t1004 = extract<39:32>(v10835)
  t1005 = extract<31:24>(v10835)
  t1006 = extract<23:16>(v10835)
  t1007 = extract<15:8>(v10835)
  t1008 = extract<63:56>(v11605)
  t1009 = extract<55:48>(v11605)
  t1010 = extract<47:40>(v11605)
  t1011 = extract<39:32>(v11605)
  t1012 = extract<31:24>(v11605)
  t1013 = extract<23:16>(v11605)
  t1014 = extract<15:8>(v11605)
  t1015 = extract<63:56>(v11730)
  t1016 = extract<55:48>(v11730)
  t1017 = extract<47:40>(v11730)
  t1018 = extract<39:32>(v11730)
  t1019 = extract<31:24>(v11730)
  t1020 = extract<23:16>(v11730)
  t1021 = extract<15:8>(v11730)
  t1022 = extract<63:56>(v11808)
  t1023 = extract<55:48>(v11808)
  t1024 = extract<47:40>(v11808)
  t1025 = extract<39:32>(v11808)
  t1026 = extract<31:24>(v11808)
  t1027 = extract<23:16>(v11808)
  t1028 = extract<15:8>(v11808)
  t1029 = extract<63:56>(v11834)
  t1030 = extract<55:48>(v11834)
  t1031 = extract<47:40>(v11834)
  t1032 = extract<39:32>(v11834)
  t1033 = extract<31:24>(v11834)
  t1034 = extract<23:16>(v11834)
  t1035 = extract<15:8>(v11834)
  t1036 = extract<63:56>(v11847)
  t1037 = extract<55:48>(v11847)
  t1038 = extract<47:40>(v11847)
  t1039 = extract<39:32>(v11847)
  t1040 = extract<31:24>(v11847)
  t1041 = extract<23:16>(v11847)
  t1042 = extract<15:8>(v11847)
  t1043 = extract<63:56>(v11860)
  t1044 = extract<55:48>(v11860)
  t1045 = extract<47:40>(v11860)
  t1046 = extract<39:32>(v11860)
  t1047 = extract<31:24>(v11860)
  t1048 = extract<23:16>(v11860)
  t1049 = extract<15:8>(v11860)
  t1050 = extract<63:56>(v11875)
  t1051 = extract<55:48>(v11875)
  t1052 = extract<47:40>(v11875)
  t1053 = extract<39:32>(v11875)
  t1054 = extract<31:24>(v11875)
  t1055 = extract<23:16>(v11875)
  t1056 = extract<15:8>(v11875)
  t1057 = extract<63:56>(v11888)
  t1058 = extract<55:48>(v11888)
  t1059 = extract<47:40>(v11888)
  t1060 = extract<39:32>(v11888)
  t1061 = extract<31:24>(v11888)
  t1062 = extract<23:16>(v11888)
  t1063 = extract<15:8>(v11888)
  t1064 = extract<63:56>(v11901)
  t1065 = extract<55:48>(v11901)
  t1066 = extract<47:40>(v11901)
  t1067 = extract<39:32>(v11901)
  t1068 = extract<31:24>(v11901)
  t1069 = extract<23:16>(v11901)
  t1070 = extract<15:8>(v11901)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e995d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18041b4fd: mov rbp, rsp
    rbp = v2770;

    // 0x18041b507: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18041b512: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x18041b51b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18041b527: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18041b52f: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18041b573: mov rdx, rax
    rdx = v2879;

    // 0x18041b576: mov r11, rax
    r11 = v2879;

    // 0x18041b58d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18041b599: imul rsi, r14
    rsi = v2912;

    // 0x18041b5a3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18041b5af: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18041b5be: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18041b5cd: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18041b5d9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18041b5e8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18041b5f7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18041b606: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18041b60e: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18041b638: mov rdx, r11
    rdx = v2889;

    // 0x18041b64b: imul rsi, r14
    rsi = v3093;

    // 0x18041b670: mov rdx, r11
    rdx = v2889;

    // 0x18041b683: imul rsi, r14
    rsi = v3155;

    // 0x18041b6a8: mov rcx, r11
    rcx = v2889;

    // 0x18041b6bb: imul rdx, r14
    rdx = v3217;

    // 0x18041b701: mov rax, r10
    rax = v3044;

    // 0x18041b704: xor r10, rdi
    r10 = v3304;

    // 0x18041b70b: mov rcx, r10
    rcx = v3315;

    // 0x18041b712: mov rsi, r10
    rsi = v3315;

    // 0x18041b729: mov rbx, rax
    rbx = v3306;

    // 0x18041b72c: mov r15, rax
    r15 = v3306;

    // 0x18041b72f: xor rbx, r10
    rbx = v3351;

    // 0x18041b736: mov rcx, rbx
    rcx = v3364;

    // 0x18041b73d: mov rax, rbx
    rax = v3364;

    // 0x18041b75f: mov r10, r15
    r10 = v3355;

    // 0x18041b769: xor r10, rdi
    r10 = v3415;

    // 0x18041b770: mov rcx, r10
    rcx = v3437;

    // 0x18041b777: mov rbx, r10
    rbx = v3437;

    // 0x18041b7d0: mov rbx, r15
    rbx = v3355;

    // 0x18041b7d3: xor rbx, r10
    rbx = v3549;

    // 0x18041b7da: mov rcx, rbx
    rcx = v3560;

    // 0x18041b7e1: mov r15, rbx
    r15 = v3560;

    // 0x18041b82e: mov rsi, rax
    rsi = v3634;

    // 0x18041b831: add rcx, r11
    rcx = v3651;

    // 0x18041b834: imul rcx, r14
    rcx = v3665;

    // 0x18041b85b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2879;

    // 0x18041b85f: mov rdx, rbx
    rdx = v3710;

    // 0x18041b875: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2831;

    // 0x18041b886: mov r13, rax
    r13 = v3708;

    // 0x18041b88d: add r12, rdi
    r12 = v3750;

    // 0x18041b8b7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3267;

    // 0x18041b8bb: mov rdx, rdi
    rdx = v3811;

    // 0x18041b8ef: add rdx, r8
    rdx = v3852;

    // 0x18041b8f2: imul rdx, r14
    rdx = v3864;

    // 0x18041b8f6: mov rcx, rbx
    rcx = v3710;

    // 0x18041b916: add r11, r8
    r11 = v3912;

    // 0x18041b92a: mov rdx, rdi
    rdx = v3811;

    // 0x18041b95e: mov r13, rsi
    r13 = v3663;

    // 0x18041b965: add r10, r8
    r10 = v3991;

    // 0x18041b98c: mov rsi, rcx
    rsi = v4055;

    // 0x18041b9a6: mov r11, r9
    r11 = v2833;

    // 0x18041b9af: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x18041b9b3: shr rdi, cl
    rdi = t1;

    // 0x18041b9bd: mov rcx, rdi
    rcx = v4106;

    // 0x18041b9c0: sub rcx, rdx
    rcx = t2;

    // 0x18041b9cd: add r8, rcx
    r8 = t3;

    // 0x18041b9dd: imul r8, r14
    r8 = v4136;

    // 0x18041b9e1: add rcx, r8
    rcx = t4;

    // 0x18041b9eb: mov r9, rax
    r9 = v3794;

    // 0x18041b9ee: xor r9, qword ptr [rbp - 0xf0]
    r9 = t5;

    // 0x18041b9fc: mov rax, qword ptr [rbp - 0x110]
    rax = v3046;

    // 0x18041ba03: sub r9, rax
    r9 = t6;

    // 0x18041ba06: imul r9, r14
    r9 = v4199;

    // 0x18041ba0a: add r9, rax
    r9 = t7;

    // 0x18041ba0d: mov rdx, r11
    rdx = v4087;

    // 0x18041ba1e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3018;

    // 0x18041ba25: and r11d, eax
    r11 = t8;

    // 0x18041ba28: sub r11, rax
    r11 = t9;

    // 0x18041ba2b: imul r11, r14
    r11 = v4246;

    // 0x18041ba2f: add r11, rax
    r11 = t10;

    // 0x18041ba32: mov rcx, r10
    rcx = v4016;

    // 0x18041ba35: imul rcx, r14
    rcx = v4266;

    // 0x18041ba39: mov r10, r14
    r10 = v2875;

    // 0x18041ba3c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x18041ba46: mov r14, qword ptr [rbp - 0x10]
    r14 = v3708;

    // 0x18041ba60: sub rbx, rax
    rbx = t11;

    // 0x18041ba72: mov rdi, rdx
    rdi = v4219;

    // 0x18041ba89: mov r8, qword ptr [rbp - 0x18]
    r8 = v3267;

    // 0x18041bab1: mov rsi, r15
    rsi = v3740;

    // 0x18041bacb: add rax, rdx
    rax = v4436;

    // 0x18041badb: mov r13, rdi
    r13 = v4355;

    // 0x18041bae1: imul rax, r10
    rax = v4448;

    // 0x18041bb06: sub rdx, rcx
    rdx = v4511;

    // 0x18041bb09: mov rsi, rdx
    rsi = v4519;

    // 0x18041bb1c: add rax, rcx
    rax = v4539;

    // 0x18041bb1f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4357;

    // 0x18041bb27: add rax, rdx
    rax = v4547;

    // 0x18041bb33: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x18041bb37: mov ecx, edx
    rcx = t12;

    // 0x18041bb39: or ecx, eax
    rcx = t13;

    // 0x18041bb3b: lea esi, [rdx + rax]
    rsi = t14;

    // 0x18041bb44: and esi, r8d
    rsi = t15;

    // 0x18041bb47: neg ecx
    rcx = t16;

    // 0x18041bb49: lea edi, [rdx + rcx]
    rdi = t17;

    // 0x18041bb4c: add edi, 0x3fffff
    rdi = t18;

    // 0x18041bb52: mov rcx, rdx
    rcx = v4582;

    // 0x18041bb55: and edi, r8d
    rdi = t19;

    // 0x18041bb58: mov dl, byte ptr [rbp - 0x40]
    rdx = t20;

    // 0x18041bb5b: or dl, r14b
    rdx = t20;

    // 0x18041bb68: imul rbx, rdx
    rbx = v4330;

    // 0x18041bb73: mov rbx, r13
    rbx = v4465;

    // 0x18041bb8c: setb dl
    rdx = t21;

    // 0x18041bb94: seta r8b
    r8 = t22;

    // 0x18041bb98: mov esi, edx
    rsi = t23;

    // 0x18041bb9a: sub esi, r8d
    rsi = t24;

    // 0x18041bb9d: mov rax, rsi
    rax = v4740;

    // 0x18041bba0: shl rax, 0x17
    rax = t25;

    // 0x18041bba4: or rdi, rax
    rdi = t26;

    // 0x18041bba7: shr ecx, 0x17
    rcx = t27;

    // 0x18041bbac: mov r14d, edx
    r14 = t28;

    // 0x18041bbaf: add r14d, ecx
    r14 = t29;

    // 0x18041bbb2: sete al
    rax = t30;

    // 0x18041bbb5: and eax, edx
    rax = t31;

    // 0x18041bbbc: seta dl
    rdx = t32;

    // 0x18041bbcf: add ecx, r8d
    rcx = t33;

    // 0x18041bbd2: sete sil
    rsi = t34;

    // 0x18041bbd6: and esi, r8d
    rsi = t35;

    // 0x18041bbd9: or esi, edx
    rsi = t36;

    // 0x18041bbdb: sub eax, esi
    rax = t37;

    // 0x18041bbe7: and rcx, rdi
    rcx = t38;

    // 0x18041bbea: shl rax, 0x2e
    rax = t39;

    // 0x18041bbee: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4026;

    // 0x18041bbff: add rcx, r13
    rcx = t40;

    // 0x18041bc02: add rcx, rax
    rcx = t41;

    // 0x18041bc05: imul rcx, r10
    rcx = v4919;

    // 0x18041bc10: mov rax, qword ptr [rbp - 0x78]
    rax = v2992;

    // 0x18041bc14: add rax, r13
    rax = t42;

    // 0x18041bc17: sub rax, rcx
    rax = t43;

    // 0x18041bc1f: add rcx, qword ptr [rbp - 0x108]
    rcx = t44;

    // 0x18041bc26: add rcx, rax
    rcx = v4964;

    // 0x18041bc37: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2818;

    // 0x18041bc3e: mov rsi, r14
    rsi = v4993;

    // 0x18041bc41: xor rsi, rdx
    rsi = t45;

    // 0x18041bc44: imul rsi, rdx
    rsi = t46;

    // 0x18041bc48: mov rcx, rsi
    rcx = v5004;

    // 0x18041bc4b: shr rcx, 0x3c
    rcx = t47;

    // 0x18041bc4f: mov rax, rsi
    rax = v5004;

    // 0x18041bc52: shr rax, 0x20
    rax = t48;

    // 0x18041bc56: shr rax, cl
    rax = t49;

    // 0x18041bc59: xor rax, rsi
    rax = t50;

    // 0x18041bc66: mov r9, r14
    r9 = v4993;

    // 0x18041bc69: xor r9, rdi
    r9 = t51;

    // 0x18041bc6c: imul r9, rdi
    r9 = t52;

    // 0x18041bc70: mov rcx, r9
    rcx = v5051;

    // 0x18041bc73: shr rcx, 0x3c
    rcx = t53;

    // 0x18041bc77: mov r15, r9
    r15 = v5051;

    // 0x18041bc7a: shr r15, 0x20
    r15 = t54;

    // 0x18041bc7e: shr r15, cl
    r15 = t55;

    // 0x18041bc81: imul rax, rdx
    rax = t56;

    // 0x18041bc85: xor r15, r9
    r15 = t57;

    // 0x18041bc88: imul r15, rdi
    r15 = t58;

    // 0x18041bc8c: xor rax, r15
    rax = t59;

    // 0x18041bc99: mov rdi, r14
    rdi = v4993;

    // 0x18041bc9c: xor rdi, rdx
    rdi = t60;

    // 0x18041bc9f: imul rdi, rdx
    rdi = t61;

    // 0x18041bca3: mov rcx, rdi
    rcx = v5113;

    // 0x18041bca6: shr rcx, 0x3c
    rcx = t62;

    // 0x18041bcaa: mov r9, rdi
    r9 = v5113;

    // 0x18041bcad: shr r9, 0x20
    r9 = t63;

    // 0x18041bcb1: shr r9, cl
    r9 = t64;

    // 0x18041bcbe: xor rcx, rax
    rcx = t65;

    // 0x18041bcc1: xor r9, rdi
    r9 = t66;

    // 0x18041bcc4: imul r9, rdx
    r9 = t67;

    // 0x18041bcc8: xor r9, r15
    r9 = t68;

    // 0x18041bcd5: xor rdi, r9
    rdi = t69;

    // 0x18041bce2: mov r12, rbx
    r12 = v4678;

    // 0x18041bcf5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3267;

    // 0x18041bcfe: or rdi, rcx
    rdi = t70;

    // 0x18041bd01: sete dl
    rdx = t71;

    // 0x18041bd0e: mov r9, r14
    r9 = v4993;

    // 0x18041bd11: mov r13, r14
    r13 = v4993;

    // 0x18041bd14: xor r9, rdi
    r9 = t72;

    // 0x18041bd17: imul r9, rdi
    r9 = t73;

    // 0x18041bd1b: mov rcx, r9
    rcx = v5238;

    // 0x18041bd1e: shr rcx, 0x3c
    rcx = t74;

    // 0x18041bd22: mov r14, r9
    r14 = v5238;

    // 0x18041bd25: shr r14, 0x20
    r14 = t75;

    // 0x18041bd29: shr r14, cl
    r14 = t76;

    // 0x18041bd36: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3924;

    // 0x18041bd3e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4158;

    // 0x18041bd45: mov r11, qword ptr [rbp - 0x38]
    r11 = v4294;

    // 0x18041bd49: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4309;

    // 0x18041bd51: xor r14, r9
    r14 = t77;

    // 0x18041bd54: imul r14, rdi
    r14 = t78;

    // 0x18041bd58: xor r14, r15
    r14 = t79;

    // 0x18041bd6d: sete cl
    rcx = t80;

    // 0x18041bd70: and ecx, edx
    rcx = t81;

    // 0x18041bd72: imul r8, rcx
    r8 = t82;

    // 0x18041bd76: mov r14, rcx
    r14 = v5332;

    // 0x18041bd80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x18041bd87: sub rax, r8
    rax = t83;

    // 0x18041bd8a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2831;

    // 0x18041bd94: add rsi, r8
    rsi = t84;

    // 0x18041bd97: imul rax, r10
    rax = v5366;

    // 0x18041bd9b: add rsi, rax
    rsi = t85;

    // 0x18041bdbf: imul rax, qword ptr [rbp - 0xc8]
    rax = v5434;

    // 0x18041bdca: mov r11, rdx
    r11 = v5446;

    // 0x18041bdd7: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2953;

    // 0x18041bdde: mov rdi, r9
    rdi = v5458;

    // 0x18041bde1: xor rdi, rdx
    rdi = t86;

    // 0x18041bde4: imul rdi, rdx
    rdi = t87;

    // 0x18041bde8: mov rcx, rdi
    rcx = v5469;

    // 0x18041bdeb: shr rcx, 0x3c
    rcx = t88;

    // 0x18041bdef: mov r10, rdi
    r10 = v5469;

    // 0x18041bdf2: shr r10, 0x20
    r10 = t89;

    // 0x18041bdf6: shr r10, cl
    r10 = t90;

    // 0x18041be00: xor r10, rdi
    r10 = t91;

    // 0x18041be03: imul r10, rdx
    r10 = t92;

    // 0x18041be07: mov r11, r10
    r11 = v5524;

    // 0x18041be14: mov rdi, r9
    rdi = v5458;

    // 0x18041be17: mov rbx, r9
    rbx = v5458;

    // 0x18041be1a: xor rdi, rax
    rdi = t93;

    // 0x18041be1d: imul rdi, rax
    rdi = t94;

    // 0x18041be21: mov rcx, rdi
    rcx = v5543;

    // 0x18041be24: shr rcx, 0x3c
    rcx = t95;

    // 0x18041be28: mov rdx, rdi
    rdx = v5543;

    // 0x18041be2b: shr rdx, 0x20
    rdx = t96;

    // 0x18041be2f: shr rdx, cl
    rdx = t97;

    // 0x18041be32: xor rdx, rdi
    rdx = t98;

    // 0x18041be3f: mov r10, rbx
    r10 = v5534;

    // 0x18041be42: xor r10, r9
    r10 = t99;

    // 0x18041be45: imul r10, r9
    r10 = t100;

    // 0x18041be49: mov rcx, r10
    rcx = v5590;

    // 0x18041be4c: shr rcx, 0x3c
    rcx = t101;

    // 0x18041be50: mov rdi, r10
    rdi = v5590;

    // 0x18041be53: shr rdi, 0x20
    rdi = t102;

    // 0x18041be57: shr rdi, cl
    rdi = t103;

    // 0x18041be5a: imul rdx, rax
    rdx = t104;

    // 0x18041be5e: xor rdi, r10
    rdi = t105;

    // 0x18041be61: imul rdi, r9
    rdi = t106;

    // 0x18041be65: xor rdi, rdx
    rdi = t107;

    // 0x18041be72: mov r9, rbx
    r9 = v5534;

    // 0x18041be75: xor r9, rax
    r9 = t108;

    // 0x18041be78: imul r9, rax
    r9 = t109;

    // 0x18041be7c: mov rcx, r9
    rcx = v5652;

    // 0x18041be7f: shr rcx, 0x3c
    rcx = t110;

    // 0x18041be83: mov r10, r9
    r10 = v5652;

    // 0x18041be86: shr r10, 0x20
    r10 = t111;

    // 0x18041be8a: shr r10, cl
    r10 = t112;

    // 0x18041be97: xor rcx, rdi
    rcx = t113;

    // 0x18041be9a: xor r10, r9
    r10 = t114;

    // 0x18041be9d: imul r10, rax
    r10 = t115;

    // 0x18041bea1: xor r10, rdx
    r10 = t116;

    // 0x18041beae: xor r9, r10
    r9 = t117;

    // 0x18041bec4: xor r11, rdx
    r11 = t118;

    // 0x18041bed8: add rdi, r11
    rdi = t119;

    // 0x18041bedd: or r9, rcx
    r9 = t120;

    // 0x18041bee0: sete al
    rax = t121;

    // 0x18041beed: mov r10, rbx
    r10 = v5534;

    // 0x18041bef0: xor r10, r9
    r10 = t122;

    // 0x18041bef3: imul r10, r9
    r10 = t123;

    // 0x18041bef7: mov rcx, r10
    rcx = v5796;

    // 0x18041befa: shr rcx, 0x3c
    rcx = t124;

    // 0x18041befe: mov r11, r10
    r11 = v5796;

    // 0x18041bf01: shr r11, 0x20
    r11 = t125;

    // 0x18041bf05: shr r11, cl
    r11 = t126;

    // 0x18041bf08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3018;

    // 0x18041bf0f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4661;

    // 0x18041bf1c: xor r11, r10
    r11 = t127;

    // 0x18041bf1f: imul r11, r9
    r11 = t128;

    // 0x18041bf23: xor r11, rdx
    r11 = t129;

    // 0x18041bf35: sete bl
    rbx = t130;

    // 0x18041bf42: mov r9, r13
    r9 = v5229;

    // 0x18041bf45: xor r9, rdx
    r9 = t131;

    // 0x18041bf48: imul r9, rdx
    r9 = t132;

    // 0x18041bf4c: mov rcx, r9
    rcx = v5886;

    // 0x18041bf4f: shr rcx, 0x3c
    rcx = t133;

    // 0x18041bf53: mov r10, r9
    r10 = v5886;

    // 0x18041bf56: shr r10, 0x20
    r10 = t134;

    // 0x18041bf5a: shr r10, cl
    r10 = t135;

    // 0x18041bf5d: and ebx, eax
    rbx = t136;

    // 0x18041bf63: xor r10, r9
    r10 = t137;

    // 0x18041bf66: imul r10, rdx
    r10 = t138;

    // 0x18041bf6a: xor r10, r15
    r10 = t139;

    // 0x18041bf74: imul rdi, rbx
    rdi = t140;

    // 0x18041bf78: mov rax, r10
    rax = v5945;

    // 0x18041bf7b: sub rax, rdi
    rax = t141;

    // 0x18041bf88: add r13, rax
    r13 = t142;

    // 0x18041bf8b: imul r13, r14
    r13 = t143;

    // 0x18041bf8f: add r13, rdi
    r13 = t144;

    // 0x18041bf9c: mov r11, qword ptr [rbp - 0x90]
    r11 = v3355;

    // 0x18041bfa3: mov rax, r11
    rax = v6001;

    // 0x18041bfa6: xor rax, rsi
    rax = v5999;

    // 0x18041bfad: mov rcx, rax
    rcx = v6012;

    // 0x18041bfb4: mov rdx, rax
    rdx = v6012;

    // 0x18041bfcb: mov r10, r11
    r10 = v6001;

    // 0x18041bfce: mov r9, r11
    r9 = v6001;

    // 0x18041bfd1: xor r10, rdi
    r10 = v6048;

    // 0x18041bfd8: mov rcx, r10
    rcx = v6061;

    // 0x18041bfdf: mov rax, r10
    rax = v6061;

    // 0x18041c001: mov rdi, r11
    rdi = v6001;

    // 0x18041c004: xor rdi, rsi
    rdi = v6112;

    // 0x18041c00b: mov rcx, rdi
    rcx = v6123;

    // 0x18041c012: mov r10, rdi
    r10 = v6123;

    // 0x18041c029: mov rdx, rcx
    rdx = v6154;

    // 0x18041c051: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4272;

    // 0x18041c06b: sub rdi, r13
    rdi = t145;

    // 0x18041c075: imul rdi, rcx
    rdi = v6236;

    // 0x18041c079: mov r14, rdi
    r14 = v6257;

    // 0x18041c07c: mov rcx, rdx
    rcx = v6161;

    // 0x18041c08f: mov r10, r11
    r10 = v6001;

    // 0x18041c092: xor r10, rsi
    r10 = v6274;

    // 0x18041c099: mov rcx, r10
    rcx = v6285;

    // 0x18041c0a0: mov r11, r10
    r11 = v6285;

    // 0x18041c0b4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4561;

    // 0x18041c0b8: mov r15, qword ptr [rbp - 0x80]
    r15 = v4972;

    // 0x18041c0ee: mov rdi, rsi
    rdi = v6382;

    // 0x18041c0ff: mov rsi, r9
    rsi = v6052;

    // 0x18041c102: xor rsi, rdx
    rsi = v6402;

    // 0x18041c109: mov rcx, rsi
    rcx = v6413;

    // 0x18041c110: mov r10, rsi
    r10 = v6413;

    // 0x18041c124: sub r10, r13
    r10 = t146;

    // 0x18041c127: mov r15, r14
    r15 = v6261;

    // 0x18041c12a: sub r10, r14
    r10 = t147;

    // 0x18041c137: add r8, r10
    r8 = t148;

    // 0x18041c13a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3663;

    // 0x18041c14f: mov rdx, r9
    rdx = v6052;

    // 0x18041c152: xor rdx, rax
    rdx = v6508;

    // 0x18041c159: mov rcx, rdx
    rcx = v6519;

    // 0x18041c160: mov rsi, rdx
    rsi = v6519;

    // 0x18041c180: mov rax, rsi
    rax = v6559;

    // 0x18041c183: sub rax, r13
    rax = t149;

    // 0x18041c186: sub rax, r15
    rax = t150;

    // 0x18041c189: sub rax, r8
    rax = v6591;

    // 0x18041c196: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x18041c19a: mov r10, rdi
    r10 = v6609;

    // 0x18041c19d: xor r10, rsi
    r10 = t151;

    // 0x18041c1a0: imul r10, rsi
    r10 = t152;

    // 0x18041c1a4: mov rcx, r10
    rcx = v6620;

    // 0x18041c1a7: shr rcx, 0x3c
    rcx = t153;

    // 0x18041c1ab: mov rdx, r10
    rdx = v6620;

    // 0x18041c1ae: shr rdx, 0x20
    rdx = t154;

    // 0x18041c1b2: shr rdx, cl
    rdx = t155;

    // 0x18041c1bf: add rbx, rax
    rbx = t156;

    // 0x18041c1c2: xor rdx, r10
    rdx = t157;

    // 0x18041c1c5: imul rdx, rsi
    rdx = t158;

    // 0x18041c1d3: mov r10, rdi
    r10 = v6609;

    // 0x18041c1d6: mov r9, rdi
    r9 = v6609;

    // 0x18041c1d9: xor r10, rsi
    r10 = t159;

    // 0x18041c1dc: imul r10, rsi
    r10 = t160;

    // 0x18041c1e0: mov rcx, r10
    rcx = v6683;

    // 0x18041c1e3: shr rcx, 0x3c
    rcx = t161;

    // 0x18041c1e7: mov rax, r10
    rax = v6683;

    // 0x18041c1ea: shr rax, 0x20
    rax = t162;

    // 0x18041c1ee: shr rax, cl
    rax = t163;

    // 0x18041c1f1: xor rax, r10
    rax = t164;

    // 0x18041c1f4: imul rax, rsi
    rax = t165;

    // 0x18041c1f8: xor rdx, rax
    rdx = t166;

    // 0x18041c205: mov r10, rdi
    r10 = v6609;

    // 0x18041c208: xor r10, rsi
    r10 = t167;

    // 0x18041c20b: imul r10, rsi
    r10 = t168;

    // 0x18041c20f: mov rcx, r10
    rcx = v6741;

    // 0x18041c212: shr rcx, 0x3c
    rcx = t169;

    // 0x18041c216: mov r11, r10
    r11 = v6741;

    // 0x18041c219: shr r11, 0x20
    r11 = t170;

    // 0x18041c21d: shr r11, cl
    r11 = t171;

    // 0x18041c22a: xor rcx, rdx
    rcx = t172;

    // 0x18041c22d: xor r11, r10
    r11 = t173;

    // 0x18041c230: imul r11, rsi
    r11 = t174;

    // 0x18041c234: xor r11, rax
    r11 = t175;

    // 0x18041c241: xor r10, r11
    r10 = t176;

    // 0x18041c24b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3708;

    // 0x18041c252: lea rdx, [r15 + r8]
    rdx = v6468;

    // 0x18041c256: mov r14, r8
    r14 = v6577;

    // 0x18041c260: mov r8, r15
    r8 = v6468;

    // 0x18041c26a: add rdx, r13
    rdx = t177;

    // 0x18041c271: add rdx, rbx
    rdx = v6849;

    // 0x18041c27e: sub r15, rdx
    r15 = t178;

    // 0x18041c294: or r10, rcx
    r10 = t179;

    // 0x18041c297: sete r10b
    r10 = t180;

    // 0x18041c29b: and r10b, dil
    r10 = t181;

    // 0x18041c2a8: mov r15, r9
    r15 = v6674;

    // 0x18041c2ab: xor r15, r11
    r15 = t182;

    // 0x18041c2ae: imul r15, r11
    r15 = t183;

    // 0x18041c2b2: mov rcx, r15
    rcx = v6941;

    // 0x18041c2b5: shr rcx, 0x3c
    rcx = t184;

    // 0x18041c2b9: mov r12, r15
    r12 = v6941;

    // 0x18041c2bc: shr r12, 0x20
    r12 = t185;

    // 0x18041c2c0: shr r12, cl
    r12 = t186;

    // 0x18041c2c3: xor r12, r15
    r12 = t187;

    // 0x18041c2c6: imul r12, r11
    r12 = t188;

    // 0x18041c2ca: xor r12, rax
    r12 = t189;

    // 0x18041c2df: sete sil
    rsi = t190;

    // 0x18041c2f7: mov r11, r9
    r11 = v6674;

    // 0x18041c2fa: xor r11, r10
    r11 = t191;

    // 0x18041c2fd: imul r11, r10
    r11 = t192;

    // 0x18041c301: mov rcx, r11
    rcx = v7033;

    // 0x18041c304: shr rcx, 0x3c
    rcx = t193;

    // 0x18041c308: mov rdi, r11
    rdi = v7033;

    // 0x18041c30b: shr rdi, 0x20
    rdi = t194;

    // 0x18041c30f: shr rdi, cl
    rdi = t195;

    // 0x18041c312: xor rdi, r11
    rdi = t196;

    // 0x18041c315: imul rdi, r10
    rdi = t197;

    // 0x18041c319: xor rdi, rax
    rdi = t198;

    // 0x18041c323: mov rax, rdi
    rax = v7073;

    // 0x18041c326: sub rax, r13
    rax = t199;

    // 0x18041c329: sub rax, r8
    rax = t200;

    // 0x18041c32c: sub rax, r14
    rax = v7101;

    // 0x18041c32f: sub rax, rbx
    rax = v7109;

    // 0x18041c332: mov r8, rbx
    r8 = v6806;

    // 0x18041c335: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6899;

    // 0x18041c33c: sub rax, rbx
    rax = v7117;

    // 0x18041c349: add r13, rax
    r13 = t201;

    // 0x18041c358: add rdx, rax
    rdx = v6868;

    // 0x18041c365: sub r12, rdx
    r12 = t202;

    // 0x18041c372: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x18041c376: mov r11, r15
    r11 = v7184;

    // 0x18041c379: xor r11, rdi
    r11 = t203;

    // 0x18041c37c: imul r11, rdi
    r11 = t204;

    // 0x18041c380: mov rcx, r11
    rcx = v7195;

    // 0x18041c383: shr rcx, 0x3c
    rcx = t205;

    // 0x18041c387: mov r10, r11
    r10 = v7195;

    // 0x18041c38a: shr r10, 0x20
    r10 = t206;

    // 0x18041c38e: shr r10, cl
    r10 = t207;

    // 0x18041c39b: mov rax, r15
    rax = v7184;

    // 0x18041c39e: xor rax, rsi
    rax = t208;

    // 0x18041c3a1: imul rax, rsi
    rax = t209;

    // 0x18041c3a5: mov rcx, rax
    rcx = v7235;

    // 0x18041c3a8: shr rcx, 0x3c
    rcx = t210;

    // 0x18041c3ac: mov rdx, rax
    rdx = v7235;

    // 0x18041c3af: shr rdx, 0x20
    rdx = t211;

    // 0x18041c3b3: shr rdx, cl
    rdx = t212;

    // 0x18041c3b6: xor r10, r11
    r10 = t213;

    // 0x18041c3b9: imul r10, rdi
    r10 = t214;

    // 0x18041c3bd: xor rdx, rax
    rdx = t215;

    // 0x18041c3c0: imul rdx, rsi
    rdx = t216;

    // 0x18041c3c4: xor r10, rdx
    r10 = t217;

    // 0x18041c3d1: xor rax, r10
    rax = t218;

    // 0x18041c3de: mov rdi, r15
    rdi = v7184;

    // 0x18041c3e1: xor rdi, rsi
    rdi = t219;

    // 0x18041c3e4: imul rdi, rsi
    rdi = t220;

    // 0x18041c3e8: mov rcx, rdi
    rcx = v7313;

    // 0x18041c3eb: shr rcx, 0x3c
    rcx = t221;

    // 0x18041c3ef: mov r11, rdi
    r11 = v7313;

    // 0x18041c3f2: shr r11, 0x20
    r11 = t222;

    // 0x18041c3f6: shr r11, cl
    r11 = t223;

    // 0x18041c3f9: xor r11, rdi
    r11 = t224;

    // 0x18041c3fc: imul r11, rsi
    r11 = t225;

    // 0x18041c400: xor r11, rdx
    r11 = t226;

    // 0x18041c40d: xor r10, r11
    r10 = t227;

    // 0x18041c41a: mov rdi, r15
    rdi = v7184;

    // 0x18041c41d: xor rdi, rsi
    rdi = t228;

    // 0x18041c420: imul rdi, rsi
    rdi = t229;

    // 0x18041c424: mov rcx, rdi
    rcx = v7380;

    // 0x18041c427: shr rcx, 0x3c
    rcx = t230;

    // 0x18041c42b: mov r11, rdi
    r11 = v7380;

    // 0x18041c42e: shr r11, 0x20
    r11 = t231;

    // 0x18041c432: shr r11, cl
    r11 = t232;

    // 0x18041c435: or r10, rax
    r10 = t233;

    // 0x18041c438: xor r11, rdi
    r11 = t234;

    // 0x18041c43b: imul r11, rsi
    r11 = t235;

    // 0x18041c43f: xor r11, rdx
    r11 = t236;

    // 0x18041c44c: xor rax, r11
    rax = t237;

    // 0x18041c44f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5180;

    // 0x18041c453: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4357;

    // 0x18041c465: or rax, r10
    rax = t238;

    // 0x18041c472: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5396;

    // 0x18041c476: mov r10, qword ptr [rax + rcx]
    r10 = t239;

    // 0x18041c47f: sete al
    rax = t240;

    // 0x18041c484: mov r9, rax
    r9 = v7488;

    // 0x18041c491: mov rsi, r15
    rsi = v7184;

    // 0x18041c494: xor rsi, rax
    rsi = t241;

    // 0x18041c497: imul rsi, rax
    rsi = t242;

    // 0x18041c49b: mov rcx, rsi
    rcx = v7508;

    // 0x18041c49e: shr rcx, 0x3c
    rcx = t243;

    // 0x18041c4a2: mov rdi, rsi
    rdi = v7508;

    // 0x18041c4a5: shr rdi, 0x20
    rdi = t244;

    // 0x18041c4a9: shr rdi, cl
    rdi = t245;

    // 0x18041c4ac: xor rdi, rsi
    rdi = t246;

    // 0x18041c4af: imul rdi, rax
    rdi = t247;

    // 0x18041c4b3: xor rdi, rdx
    rdi = t248;

    // 0x18041c4bd: mov rax, rdi
    rax = v7548;

    // 0x18041c4c0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5991;

    // 0x18041c4c4: sub rax, rdx
    rax = t249;

    // 0x18041c4c7: sub rax, qword ptr [rbp - 0xa0]
    rax = t250;

    // 0x18041c4ce: sub rax, r14
    rax = v7578;

    // 0x18041c4d1: sub rax, r8
    rax = v7586;

    // 0x18041c4d4: sub rax, rbx
    rax = v7594;

    // 0x18041c4d7: sub rax, r13
    rax = v7602;

    // 0x18041c4da: sub rax, r12
    rax = v7610;

    // 0x18041c4e7: add rcx, rax
    rcx = t251;

    // 0x18041c4ea: mov rax, rdx
    rax = v7568;

    // 0x18041c4ed: add rax, qword ptr [rbp - 0x118]
    rax = t252;

    // 0x18041c4f4: add rax, qword ptr [rbp - 0xa8]
    rax = t253;

    // 0x18041c4fb: add rax, r8
    rax = v7646;

    // 0x18041c4fe: add rax, qword ptr [rbp - 0x10]
    rax = v7654;

    // 0x18041c502: add rax, r12
    rax = v7662;

    // 0x18041c50d: add rax, rcx
    rax = v7670;

    // 0x18041c514: mov r14, qword ptr [rbp - 0x100]
    r14 = v2966;

    // 0x18041c51b: mov ecx, r14d
    rcx = t254;

    // 0x18041c51e: and ecx, 0xffc00
    rcx = t255;

    // 0x18041c524: mov rdx, r14
    rdx = v7712;

    // 0x18041c527: shr rdx, 0xa
    rdx = t256;

    // 0x18041c535: and rax, rdx
    rax = t257;

    // 0x18041c538: and edx, 0x3ffffc00
    rdx = t258;

    // 0x18041c53e: shr ecx, 0xa
    rcx = t259;

    // 0x18041c541: or rcx, rdx
    rcx = t260;

    // 0x18041c544: or rax, rcx
    rax = t261;

    // 0x18041c547: shl rcx, 0x28
    rcx = t262;

    // 0x18041c54b: mov edx, r14d
    rdx = t263;

    // 0x18041c54e: and edx, 0x3ff
    rdx = t264;

    // 0x18041c554: shl rdx, 0x1e
    rdx = t265;

    // 0x18041c558: or rdx, rcx
    rdx = t266;

    // 0x18041c565: and rsi, rdx
    rsi = t267;

    // 0x18041c568: lea rcx, [r10 + rdx]
    rcx = t268;

    // 0x18041c56c: and rdx, r10
    rdx = t269;

    // 0x18041c56f: mov rdi, rcx
    rdi = v7814;

    // 0x18041c572: sub rcx, rdx
    rcx = t270;

    // 0x18041c57f: and rdi, r8
    rdi = t271;

    // 0x18041c582: shr r10, 0x29
    r10 = t272;

    // 0x18041c586: shr rax, 1
    rax = t273;

    // 0x18041c589: mov edx, r10d
    rdx = t274;

    // 0x18041c58c: and edx, eax
    rdx = t275;

    // 0x18041c591: adc r10d, eax
    r10 = t276;

    // 0x18041c594: and rcx, r8
    rcx = t277;

    // 0x18041c59a: sbb r10d, edx
    r10 = t278;

    // 0x18041c5a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5498;

    // 0x18041c5b4: shl r10, 0x29
    r10 = t279;

    // 0x18041c5b8: or r10, rcx
    r10 = t280;

    // 0x18041c5bb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041c5bf: or rcx, qword ptr [rbp - 0x88]
    rcx = t281;

    // 0x18041c5c6: mov r11, r15
    r11 = v7184;

    // 0x18041c5c9: mov rdx, r15
    rdx = v7184;

    // 0x18041c5cc: sub rdx, r10
    rdx = t282;

    // 0x18041c5cf: mov rax, rdx
    rax = v7948;

    // 0x18041c5d2: mov r8, rdx
    r8 = v7948;

    // 0x18041c5d5: imul rax, rcx
    rax = t283;

    // 0x18041c5d9: mov r15, rcx
    r15 = v7937;

    // 0x18041c5dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5180;

    // 0x18041c5e8: shr r11, cl
    r11 = t284;

    // 0x18041c5eb: mov rcx, r11
    rcx = v7985;

    // 0x18041c5ee: sub rcx, r10
    rcx = t285;

    // 0x18041c5f1: sub rcx, rax
    rcx = t286;

    // 0x18041c5f4: sub r8, rax
    r8 = t287;

    // 0x18041c5f7: add rax, r10
    rax = t288;

    // 0x18041c5fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6382;

    // 0x18041c5fe: or rsi, qword ptr [rbp - 0x40]
    rsi = v6244;

    // 0x18041c602: imul rcx, rsi
    rcx = v8002;

    // 0x18041c606: mov r12, rsi
    r12 = v8028;

    // 0x18041c609: add rax, rcx
    rax = t289;

    // 0x18041c60c: sub r8, rcx
    r8 = t290;

    // 0x18041c60f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7004;

    // 0x18041c613: or rcx, qword ptr [rbp - 0x18]
    rcx = v6886;

    // 0x18041c61b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7454;

    // 0x18041c61f: or rsi, r9
    rsi = v7495;

    // 0x18041c626: mov rdi, rcx
    rdi = v8059;

    // 0x18041c629: or rdi, rsi
    rdi = v8079;

    // 0x18041c633: mov r13, qword ptr [rbp - 0x70]
    r13 = v6490;

    // 0x18041c637: mov rcx, r13
    rcx = v8117;

    // 0x18041c63a: or rcx, rdi
    rcx = v8099;

    // 0x18041c645: add r8, rax
    r8 = v8041;

    // 0x18041c65c: mov rdi, rdx
    rdi = v7966;

    // 0x18041c6a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x18041c6a7: add rax, rsi
    rax = t291;

    // 0x18041c6aa: mov r8, rax
    r8 = v8223;

    // 0x18041c6ad: mov r9, r15
    r9 = v7964;

    // 0x18041c6b4: imul r8, r15
    r8 = t292;

    // 0x18041c6b8: mov rcx, r11
    rcx = v7985;

    // 0x18041c6bb: add rcx, rsi
    rcx = t293;

    // 0x18041c6be: sub rcx, r8
    rcx = t294;

    // 0x18041c6c1: imul rcx, r12
    rcx = v8260;

    // 0x18041c6c5: mov r15, rcx
    r15 = v8268;

    // 0x18041c6d0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3031;

    // 0x18041c6d7: xor r14, r11
    r14 = t295;

    // 0x18041c6da: and rbx, r14
    rbx = t296;

    // 0x18041c6dd: shr r14, cl
    r14 = t297;

    // 0x18041c6e0: sub rax, r8
    rax = t298;

    // 0x18041c6e3: sub rax, r15
    rax = t299;

    // 0x18041c6e6: add r14, rsi
    r14 = t300;

    // 0x18041c6e9: sub r14, r8
    r14 = t301;

    // 0x18041c6ec: add r8, rdx
    r8 = t302;

    // 0x18041c6ef: mov rdx, r13
    rdx = v8117;

    // 0x18041c6f2: mov rcx, r13
    rcx = v8117;

    // 0x18041c6f9: sub r14, rcx
    r14 = v8338;

    // 0x18041c6fc: sub r14, r15
    r14 = t303;

    // 0x18041c6ff: add r8, r15
    r8 = t304;

    // 0x18041c702: sub rax, rcx
    rax = v8322;

    // 0x18041c705: add r8, rcx
    r8 = v8378;

    // 0x18041c708: mov r13, qword ptr [rbp - 0x18]
    r13 = v6886;

    // 0x18041c710: sub rax, r14
    rax = v8386;

    // 0x18041c713: add r8, r14
    r8 = v8394;

    // 0x18041c720: add rsi, r8
    rsi = t305;

    // 0x18041c723: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8079;

    // 0x18041c727: mov r14, qword ptr [rbp - 0x60]
    r14 = v7004;

    // 0x18041c72b: or rcx, r14
    rcx = v8436;

    // 0x18041c739: add rsi, rax
    rsi = v8426;

    // 0x18041c743: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2953;

    // 0x18041c74a: sub r15, r10
    r15 = t306;

    // 0x18041c74d: mov rax, r15
    rax = v8481;

    // 0x18041c750: imul rax, r9
    rax = t307;

    // 0x18041c754: add r10, rax
    r10 = t308;

    // 0x18041c757: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3355;

    // 0x18041c75e: sub rcx, r10
    rcx = t309;

    // 0x18041c761: mov r9, r12
    r9 = v8039;

    // 0x18041c76b: imul rcx, r12
    rcx = v8505;

    // 0x18041c76f: add rax, rcx
    rax = t310;

    // 0x18041c772: sub r15, rax
    r15 = t311;

    // 0x18041c775: mov rax, r15
    rax = v8538;

    // 0x18041c77c: mov r12, rdx
    r12 = v8354;

    // 0x18041c789: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5180;

    // 0x18041c790: sub rdx, r10
    rdx = t312;

    // 0x18041c793: sub rdx, rcx
    rdx = t313;

    // 0x18041c796: sub rdx, rax
    rdx = v8573;

    // 0x18041c7a3: add rdi, rdx
    rdi = t314;

    // 0x18041c7aa: lea rdx, [r10 + rcx]
    rdx = t315;

    // 0x18041c7b2: add rdx, r8
    rdx = v8603;

    // 0x18041c7b5: sub r15, r8
    r15 = v8538;

    // 0x18041c7d2: xor r13, r11
    r13 = t316;

    // 0x18041c7d5: sub r13, r10
    r13 = t317;

    // 0x18041c7d8: sub r13, rcx
    r13 = t318;

    // 0x18041c7db: sub r13, rax
    r13 = v8657;

    // 0x18041c7de: sub r13, rdi
    r13 = v8665;

    // 0x18041c7e1: mov rax, r15
    rax = v8615;

    // 0x18041c7e4: mov r11, r14
    r11 = v8436;

    // 0x18041c7eb: add rdx, rax
    rdx = v8607;

    // 0x18041c7ee: sub r13, rax
    r13 = v8673;

    // 0x18041c7f1: sub r15, rax
    r15 = v8615;

    // 0x18041c7f4: mov r8, qword ptr [rbp - 0x58]
    r8 = v7454;

    // 0x18041c7fc: add rdx, r13
    rdx = v8689;

    // 0x18041c7ff: sub r15, r13
    r15 = v8705;

    // 0x18041c802: mov r14, qword ptr [rbp - 0x38]
    r14 = v7495;

    // 0x18041c80a: add r15, rdx
    r15 = v8719;

    // 0x18041c827: mov rsi, rcx
    rsi = v8751;

    // 0x18041c831: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2966;

    // 0x18041c838: add rdi, rax
    rdi = t319;

    // 0x18041c83b: mov rcx, rdi
    rcx = v8783;

    // 0x18041c83e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t320;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    r10 = t321;

    // 0x18041c848: add r10, rax
    r10 = t322;

    // 0x18041c84b: mov r13, rax
    r13 = v8760;

    // 0x18041c84e: sub r10, rcx
    r10 = t323;

    // 0x18041c851: imul r10, r9
    r10 = v8811;

    // 0x18041c855: sub rdi, rcx
    rdi = t324;

    // 0x18041c858: sub rdi, r10
    rdi = t325;

    // 0x18041c85f: add rbx, r13
    rbx = t326;

    // 0x18041c869: sub rbx, rcx
    rbx = t327;

    // 0x18041c86c: sub rbx, r12
    rbx = v8862;

    // 0x18041c86f: sub rbx, r10
    rbx = t328;

    // 0x18041c877: sub rdi, r12
    rdi = v8831;

    // 0x18041c87a: sub rdi, rbx
    rdi = v8890;

    // 0x18041c87d: mov r9, qword ptr [rbp - 0x188]
    r9 = v2979;

    // 0x18041c884: lea rax, [r9 + r13]
    rax = t329;

    // 0x18041c888: sub rax, rcx
    rax = t330;

    // 0x18041c88b: sub rax, r12
    rax = v8910;

    // 0x18041c88e: sub rax, r10
    rax = t331;

    // 0x18041c89e: add rcx, r13
    rcx = t332;

    // 0x18041c8a1: add rcx, r10
    rcx = t333;

    // 0x18041c8a4: add rcx, r12
    rcx = v8952;

    // 0x18041c8a7: mov rdx, rdi
    rdx = v8898;

    // 0x18041c8ae: sub rax, rdx
    rax = v8926;

    // 0x18041c8b1: sub rax, rbx
    rax = v8974;

    // 0x18041c8b4: add rcx, rbx
    rcx = v8960;

    // 0x18041c8b7: sub rdi, rdx
    rdi = v8898;

    // 0x18041c8ba: add rcx, rdx
    rcx = v8990;

    // 0x18041c8c1: sub rdi, rax
    rdi = v8998;

    // 0x18041c8c4: add rcx, rax
    rcx = v9006;

    // 0x18041c8cb: add rcx, rdi
    rcx = v9026;

    // 0x18041c8ce: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6358;

    // 0x18041c8dc: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041c8e2: mov rdi, r9
    rdi = v8906;

    // 0x18041c8e5: mov r8, qword ptr [rbp - 0x90]
    r8 = v3355;

    // 0x18041c8ec: sub rdi, r8
    rdi = v9059;

    // 0x18041c905: mov r9, qword ptr [rbp - 0x20]
    r9 = v7693;

    // 0x18041c909: lea rsi, [rsi + r9 + 0x5ce92]
    rsi = t334;

    // 0x18041c915: mov r14, qword ptr [rbp - 0x178]
    r14 = v2673;

    // 0x18041c91f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8143;

    // 0x18041c92a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8460;

    // 0x18041c940: setne cl
    rcx = t335;

    // 0x18041c943: or cl, dl
    rcx = t335;

    // 0x18041c945: and cl, al
    rcx = t336;

    // 0x18041c94b: mov rax, r15
    rax = v9181;

    // 0x18041c94e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8121;

    // 0x18041c952: or rax, rdx
    rax = v9185;

    // 0x18041c959: add rax, r8
    rax = v9061;

    // 0x18041c963: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2818;

    // 0x18041c96a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2992;

    // 0x18041c96e: sub r8, rdi
    r8 = t337;

    // 0x18041c971: mov rax, qword ptr [rbp - 0x10]
    rax = v7964;

    // 0x18041c975: imul rax, r8
    rax = t338;

    // 0x18041c979: sub r8, rax
    r8 = t339;

    // 0x18041c97c: add rax, rdi
    rax = t340;

    // 0x18041c97f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4106;

    // 0x18041c986: sub rcx, rax
    rcx = t341;

    // 0x18041c989: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8039;

    // 0x18041c990: imul rcx, rbx
    rcx = v9253;

    // 0x18041c994: add rax, rcx
    rax = t342;

    // 0x18041c997: sub r8, rcx
    r8 = t343;

    // 0x18041c9a8: mov r9, rdi
    r9 = v9217;

    // 0x18041c9ab: xor r9, rsi
    r9 = t344;

    // 0x18041c9ae: imul r9, rsi
    r9 = t345;

    // 0x18041c9b2: mov rcx, r9
    rcx = v9298;

    // 0x18041c9b5: shr rcx, 0x3c
    rcx = t346;

    // 0x18041c9b9: mov rdx, r9
    rdx = v9298;

    // 0x18041c9bc: shr rdx, 0x20
    rdx = t347;

    // 0x18041c9c0: shr rdx, cl
    rdx = t348;

    // 0x18041c9c3: add r8, rax
    r8 = v9267;

    // 0x18041c9cd: xor rdx, r9
    rdx = t349;

    // 0x18041c9d0: imul rdx, rsi
    rdx = t350;

    // 0x18041c9de: mov rsi, rdi
    rsi = v9217;

    // 0x18041c9e1: xor rsi, rax
    rsi = t351;

    // 0x18041c9e4: imul rsi, rax
    rsi = t352;

    // 0x18041c9e8: mov rcx, rsi
    rcx = v9368;

    // 0x18041c9eb: shr rcx, 0x3c
    rcx = t353;

    // 0x18041c9ef: mov r12, rsi
    r12 = v9368;

    // 0x18041c9f2: shr r12, 0x20
    r12 = t354;

    // 0x18041c9f6: shr r12, cl
    r12 = t355;

    // 0x18041c9f9: xor r12, rsi
    r12 = t356;

    // 0x18041c9fc: imul r12, rax
    r12 = t357;

    // 0x18041ca00: xor r12, rdx
    r12 = t358;

    // 0x18041ca0d: xor rax, r12
    rax = t359;

    // 0x18041ca1a: add rsi, rax
    rsi = t360;

    // 0x18041ca1d: mov r9, rsi
    r9 = v9426;

    // 0x18041ca2a: and r9, rax
    r9 = t361;

    // 0x18041ca2d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2831;

    // 0x18041ca34: lea r10, [rsi + r8]
    r10 = t362;

    // 0x18041ca38: and r10, rax
    r10 = t363;

    // 0x18041ca3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041ca3f: imul rcx, r8
    rcx = t364;

    // 0x18041ca4d: imul rax, rcx
    rax = t365;

    // 0x18041ca5b: imul rcx, r11
    rcx = t366;

    // 0x18041ca5f: add rcx, r8
    rcx = t367;

    // 0x18041ca62: mov rdi, rax
    rdi = v9464;

    // 0x18041ca65: sub rdi, r8
    rdi = t368;

    // 0x18041ca68: mov rdx, r8
    rdx = v9445;

    // 0x18041ca6f: shr rsi, 0x29
    rsi = t369;

    // 0x18041ca76: adc esi, edx
    rsi = t370;

    // 0x18041ca78: shl rsi, 0x29
    rsi = t371;

    // 0x18041ca7c: or rsi, r10
    rsi = t372;

    // 0x18041ca83: imul rdx, rsi
    rdx = t373;

    // 0x18041ca87: add rdx, rdi
    rdx = t374;

    // 0x18041ca8a: mov r9, qword ptr [rbp - 0x88]
    r9 = v5332;

    // 0x18041ca91: imul rdx, r9
    rdx = t375;

    // 0x18041ca95: add rcx, rdx
    rcx = t376;

    // 0x18041ca98: sub rax, rdx
    rax = t377;

    // 0x18041ca9f: mov rdx, rbx
    rdx = v9261;

    // 0x18041caa2: mov r11, rbx
    r11 = v9261;

    // 0x18041caa5: imul rdx, rax
    rdx = v9567;

    // 0x18041caa9: add rcx, rdx
    rcx = t378;

    // 0x18041caac: add r8, rax
    r8 = t379;

    // 0x18041caaf: sub r8, rdx
    r8 = t380;

    // 0x18041cab2: sub rax, rdx
    rax = t381;

    // 0x18041cab5: mov r10, qword ptr [rbp - 0x70]
    r10 = v6490;

    // 0x18041cabd: add rcx, r8
    rcx = v9587;

    // 0x18041cac0: sub rax, r8
    rax = v9611;

    // 0x18041cacb: add rax, rcx
    rax = v9625;

    // 0x18041cace: mov rbx, r14
    rbx = v9104;

    // 0x18041cad8: mov rax, qword ptr [rbp - 0x40]
    rax = v6244;

    // 0x18041cadc: mov r14, qword ptr [rbp - 0x10]
    r14 = v7964;

    // 0x18041cae0: or rax, r14
    rax = t382;

    // 0x18041cae3: or rax, qword ptr [rbp - 0x50]
    rax = v9670;

    // 0x18041cae7: mov r8, qword ptr [rbp - 0x48]
    r8 = v8079;

    // 0x18041caeb: or r8, r10
    r8 = v9619;

    // 0x18041caee: or r8, rax
    r8 = v9677;

    // 0x18041caf1: or r8, qword ptr [rbp - 0x80]
    r8 = v9693;

    // 0x18041caf5: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3005;

    // 0x18041cafc: mov rax, qword ptr [rbp - 0xf0]
    rax = v3031;

    // 0x18041cb03: sub rax, rsi
    rax = t383;

    // 0x18041cb06: imul r8, rax
    r8 = t384;

    // 0x18041cb14: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041cb23: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3018;

    // 0x18041cb2a: mov rax, rdi
    rax = v9751;

    // 0x18041cb2d: shr rax, cl
    rax = t385;

    // 0x18041cb30: mov rcx, rsi
    rcx = v9707;

    // 0x18041cb33: add r8, rsi
    r8 = t386;

    // 0x18041cb36: sub rcx, rax
    rcx = t387;

    // 0x18041cb39: or r15, r10
    r15 = v9619;

    // 0x18041cb40: sub rdx, rax
    rdx = t388;

    // 0x18041cb43: sub rdx, r15
    rdx = v9791;

    // 0x18041cb50: add rsi, rdx
    rsi = t389;

    // 0x18041cb53: sub rcx, r15
    rcx = v9772;

    // 0x18041cb56: lea rdx, [r15 + rax]
    rdx = v9755;

    // 0x18041cb5f: add rdx, rsi
    rdx = v9825;

    // 0x18041cb62: sub rcx, rsi
    rcx = v9817;

    // 0x18041cb6d: add rcx, rdx
    rcx = v9831;

    // 0x18041cb77: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2953;

    // 0x18041cb7e: mov rsi, rdi
    rsi = v9751;

    // 0x18041cb81: sub rsi, rdx
    rsi = t390;

    // 0x18041cb84: mov rdi, r14
    rdi = v9668;

    // 0x18041cb87: mov rcx, r14
    rcx = v9668;

    // 0x18041cb8a: imul rcx, rsi
    rcx = t391;

    // 0x18041cb8e: add rdx, rcx
    rdx = t392;

    // 0x18041cb91: sub rsi, rcx
    rsi = t393;

    // 0x18041cb94: sub rax, rdx
    rax = t394;

    // 0x18041cb97: mov r14, r11
    r14 = v9581;

    // 0x18041cb9a: imul rax, r11
    rax = v9906;

    // 0x18041cb9e: add rdx, rax
    rdx = t395;

    // 0x18041cba1: sub rsi, rax
    rsi = t396;

    // 0x18041cba4: mov r10, qword ptr [rbp - 0x30]
    r10 = v8121;

    // 0x18041cbac: add rsi, rdx
    rsi = v9920;

    // 0x18041cbbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4892;

    // 0x18041cbc4: mov r11, qword ptr [rbp - 0x90]
    r11 = v3355;

    // 0x18041cbcb: lea rax, [rdx + r11]
    rax = v9972;

    // 0x18041cbcf: add rdx, qword ptr [rbp - 0x180]
    rdx = t397;

    // 0x18041cbd6: mov rcx, rdi
    rcx = v9882;

    // 0x18041cbd9: mov r15, rdi
    r15 = v9882;

    // 0x18041cbdc: imul rcx, rax
    rcx = t398;

    // 0x18041cbe0: sub rdx, rcx
    rdx = t399;

    // 0x18041cbe3: imul rdx, r14
    rdx = v9994;

    // 0x18041cbe7: sub rax, rcx
    rax = t400;

    // 0x18041cbea: sub rax, rdx
    rax = t401;

    // 0x18041cbf1: add rcx, qword ptr [rbp - 0x108]
    rcx = t402;

    // 0x18041cbf8: add rcx, rdx
    rcx = t403;

    // 0x18041cbfb: add rcx, rax
    rcx = v10034;

    // 0x18041cc0f: xor rax, r12
    rax = t404;

    // 0x18041cc1c: mov r8, qword ptr [rbp - 0x110]
    r8 = v3046;

    // 0x18041cc23: mov rcx, r8
    rcx = v10072;

    // 0x18041cc26: imul rcx, rdx
    rcx = t405;

    // 0x18041cc2a: imul rax, rdx
    rax = t406;

    // 0x18041cc2e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8809;

    // 0x18041cc35: add rcx, r10
    rcx = t407;

    // 0x18041cc38: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5916;

    // 0x18041cc3c: imul rdi, rcx
    rdi = t408;

    // 0x18041cc40: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8751;

    // 0x18041cc47: add rdx, rdi
    rdx = t409;

    // 0x18041cc4a: sub rax, rdx
    rax = t410;

    // 0x18041cc4d: mov rsi, rdx
    rsi = v10102;

    // 0x18041cc5a: add rdx, rax
    rdx = t411;

    // 0x18041cc5d: sub r8, rsi
    r8 = t412;

    // 0x18041cc60: imul rdx, r9
    rdx = t413;

    // 0x18041cc64: sub r8, rdx
    r8 = t414;

    // 0x18041cc71: add r8, rax
    r8 = t415;

    // 0x18041cc77: add rsi, r10
    rsi = v10084;

    // 0x18041cc7a: sub rsi, rdi
    rsi = t416;

    // 0x18041cc7d: lea rax, [rdi + rdx]
    rax = t417;

    // 0x18041cc81: sub rsi, rdx
    rsi = t418;

    // 0x18041cc8e: imul rdi, r15
    rdi = t419;

    // 0x18041cc9c: add r10, rdi
    r10 = t420;

    // 0x18041cc9f: mov rdx, r14
    rdx = v9914;

    // 0x18041cca2: imul r10, r14
    r10 = v10196;

    // 0x18041cca6: imul rdx, r8
    rdx = v10152;

    // 0x18041ccaa: sub rcx, rax
    rcx = t421;

    // 0x18041ccad: sub rcx, rdx
    rcx = t422;

    // 0x18041ccb0: mov r12, qword ptr [rbp - 0x70]
    r12 = v6490;

    // 0x18041ccb8: sub rsi, rdx
    rsi = t423;

    // 0x18041ccbb: add rdx, rcx
    rdx = v10210;

    // 0x18041ccbe: sub rsi, rcx
    rsi = v10236;

    // 0x18041ccc1: add r13, rax
    r13 = t424;

    // 0x18041ccc4: sub r8, rdx
    r8 = t425;

    // 0x18041ccc7: add r13, rdx
    r13 = t426;

    // 0x18041ccca: mov rax, qword ptr [rbp - 0x50]
    rax = v8059;

    // 0x18041ccd2: sub rsi, rax
    rsi = v10252;

    // 0x18041ccd5: sub r8, rax
    r8 = v10268;

    // 0x18041ccd8: add r13, rax
    r13 = v10276;

    // 0x18041ccdb: mov r11, qword ptr [rbp - 0x58]
    r11 = v7454;

    // 0x18041cce3: sub r8, rsi
    r8 = v10298;

    // 0x18041cce6: add r13, rsi
    r13 = v10306;

    // 0x18041cce9: mov r14, qword ptr [rbp - 0x38]
    r14 = v7495;

    // 0x18041ccf1: add r13, r8
    r13 = v10328;

    // 0x18041cd05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2792;

    // 0x18041cd0f: add rax, qword ptr [rbp - 0x168]
    rax = t427;

    // 0x18041cd16: mov r8, qword ptr [rbp - 0x60]
    r8 = v7004;

    // 0x18041cd28: sub rcx, rax
    rcx = v10387;

    // 0x18041cd35: add rdx, rax
    rdx = v10397;

    // 0x18041cd3c: add rdx, rcx
    rdx = v10399;

    // 0x18041cd46: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5741;

    // 0x18041cd4d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5945;

    // 0x18041cd54: sub rdx, rcx
    rdx = t428;

    // 0x18041cd61: add rax, rdx
    rax = t429;

    // 0x18041cd64: imul rax, r9
    rax = t430;

    // 0x18041cd68: add rax, rcx
    rax = t431;

    // 0x18041cd6b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6559;

    // 0x18041cd72: sub rdx, rax
    rdx = t432;

    // 0x18041cd7f: add rcx, rdx
    rcx = t433;

    // 0x18041cd86: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7548;

    // 0x18041cd8d: sub rdx, rax
    rdx = t434;

    // 0x18041cd90: sub rdx, rcx
    rdx = v10490;

    // 0x18041cd93: mov r9, rdx
    r9 = v10498;

    // 0x18041cda0: add rdx, r9
    rdx = t435;

    // 0x18041cda3: add rax, rsi
    rax = t436;

    // 0x18041cda6: add rax, rcx
    rax = v10518;

    // 0x18041cdb3: add rcx, rax
    rcx = t437;

    // 0x18041cdba: add rcx, rdx
    rcx = v10536;

    // 0x18041cdce: sub rdi, r10
    rdi = t438;

    // 0x18041cdd1: lea rax, [rdi + rdx]
    rax = t439;

    // 0x18041cdd9: sub rdi, rax
    rdi = v10569;

    // 0x18041cde6: add rcx, rdi
    rcx = t440;

    // 0x18041cdee: sub rdi, rcx
    rdi = v10583;

    // 0x18041cdfb: add rsi, rdi
    rsi = t441;

    // 0x18041ce02: sub rdi, rsi
    rdi = v10605;

    // 0x18041ce05: mov r9, rsi
    r9 = v10623;

    // 0x18041ce12: add rsi, rdi
    rsi = t442;

    // 0x18041ce19: mov r8, qword ptr [rbp - 0x10]
    r8 = v7964;

    // 0x18041ce1d: imul r8, rdx
    r8 = t443;

    // 0x18041ce21: sub rdi, rsi
    rdi = v10627;

    // 0x18041ce24: add rdi, rdx
    rdi = t444;

    // 0x18041ce2b: add r8, qword ptr [rbp - 0x120]
    r8 = t445;

    // 0x18041ce32: add r8, r10
    r8 = t446;

    // 0x18041ce35: add r8, rax
    r8 = v10685;

    // 0x18041ce38: add r8, rcx
    r8 = v10693;

    // 0x18041ce3b: add r8, r9
    r8 = v10701;

    // 0x18041ce3e: add r8, rsi
    r8 = v10709;

    // 0x18041ce41: add r8, rdi
    r8 = v10717;

    // 0x18041ce4e: add rax, r8
    rax = t447;

    // 0x18041ce51: add rax, qword ptr [rbp - 0x20]
    rax = t448;

    // 0x18041ce55: mov r12, rbx
    r12 = v9653;

    // 0x18041ce5f: pop rbp
    rbp = v2057;

    // 0x1803e4d9a: mov rsp, r12
    rsp = v10751;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9117;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9130;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8741;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9038;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9198;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9327;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9851;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9942;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9764;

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
    rax = v10042;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10342;

    // 0x180390143: pop rax
    rax = v10833;

    // 0x18039025e: pop rbx
    rbx = v10813;

    // 0x18039025f: pop rax
    rax = v10921;

    // 0x1803901b4: pop rax
    rax = v11048;

    // 0x181065b02: mov rax, qword ptr [r12]
    rax = v11475;

    // 0x180695752: mov rbp, rsp
    rbp = v11568;

    // 0x180695755: sub rsp, 0x420
    rsp = 0x7fff001fea00;

    // 0x18069575c: mov rax, qword ptr [r12]
    rax = v11508;

    // 0x180695767: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10801;

    // 0x18069576f: mov rdi, qword ptr [r12 + 0x170]
    rdi = v11209;

    // 0x180695785: imul rcx, rdi
    rcx = t449;

    // 0x180695790: mov r13, qword ptr [r12 + 0x198]
    r13 = v11529;

    // 0x1806957e2: imul rsi, rdi
    rsi = t450;

    // 0x1806957f4: add rdi, rbp
    rdi = v11580;

    // 0x1806957fe: add rsi, rdi
    rsi = t451;

    // 0x180695801: sub rsi, rdx
    rsi = t452;

    // 0x18069580e: add rdi, rsi
    rdi = t453;

    // 0x180695811: mov rsi, qword ptr [r12 + 8]
    rsi = v10779;

    // 0x18069581d: add rax, rcx
    rax = v11611;

    // 0x18069582c: add rax, rdx
    rax = t454;

    // 0x18069583b: imul rdi, r9
    rdi = v11722;

    // 0x180695843: add rax, rdi
    rax = t455;

    // 0x180695846: mov rcx, qword ptr [r12 + 0x38]
    rcx = v10785;

    // 0x180695852: mov rcx, qword ptr [r12 + 0x50]
    rcx = v11032;

    // 0x18069585e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10793;

    // 0x18069586a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10795;

    // 0x180695879: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v10805;

    // 0x180695888: mov r11, qword ptr [r12 + 0xc0]
    r11 = v11196;

    // 0x180695890: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v10807;

    // 0x18069589f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11045;

    // 0x1806958ae: mov rcx, qword ptr [r12 + 0x120]
    rcx = v10821;

    // 0x18069593c: add rcx, rdx
    rcx = v11981;

    // 0x18069594f: mov r10, rdx
    r10 = v12046;

    // 0x18069595f: mov rdi, rcx
    rdi = v12058;

    // 0x180695978: mov r14, rsi
    r14 = v11953;

    // 0x18069597f: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180695999: imul r10, r9
    r10 = v12054;

    // 0x1806959a5: add rsi, rdx
    rsi = v12145;

    // 0x180695a65: mov r13, r14
    r13 = v12092;

    // 0x180695b2f: mov rdi, rdx
    rdi = v12781;

    // 0x180695b32: xor rdi, rsi
    rdi = v12788;

    // 0x180695b39: mov rcx, rdi
    rcx = v12799;

    // 0x180695b40: mov r9, rdi
    r9 = v12799;

    // 0x180695b5b: mov r10, rdx
    r10 = v12781;

    // 0x180695b5e: xor r10, rdi
    r10 = v12839;

    // 0x180695b65: mov rcx, r10
    rcx = v12850;

    // 0x180695b6c: mov rsi, r10
    rsi = v12850;

    // 0x180695b97: mov r10, rdx
    r10 = v12781;

    // 0x180695b9a: xor r10, r9
    r10 = v12906;

    // 0x180695ba1: mov rcx, r10
    rcx = v12917;

    // 0x180695ba8: mov r11, r10
    r11 = v12917;

    // 0x180695bd3: xor rdx, r10
    rdx = v12973;

    // 0x180695bda: mov rcx, rdx
    rcx = v12982;

    // 0x180695be1: mov r11, rdx
    r11 = v12982;

    // 0x180695c2d: mov r10, r13
    r10 = v12456;

    // 0x180695c6c: mov rax, qword ptr [rbp - 0x80]
    rax = v11626;

    // 0x180695c76: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12318;

    // 0x180695ca6: mov rbx, r10
    rbx = v13120;

    // 0x180695cae: mov r8, qword ptr [rbp - 0x68]
    r8 = v12184;

    // 0x180695cfc: mov rax, r15
    rax = v12079;

    // 0x180695d03: mov rdx, rbx
    rdx = v13322;

    // 0x180695d0d: mov rcx, rbx
    rcx = v13322;

    // 0x180695d31: mov rcx, r8
    rcx = v13333;

    // 0x180695d34: mov rax, r8
    rax = v13333;

    // 0x180695d64: mov rbx, rax
    rbx = v13606;

    // 0x180695d6d: mov r8, rdx
    r8 = v13624;

    // 0x180695d7e: mov r12, rbx
    r12 = v13615;

    // 0x180695db1: mov r12, r8
    r12 = v13631;

    // 0x180695e54: mov rdi, rdx
    rdi = v13981;

    // 0x180695e57: xor rdi, rsi
    rdi = v13988;

    // 0x180695e5e: mov rcx, rdi
    rcx = v13999;

    // 0x180695e65: mov r14, rdi
    r14 = v13999;

    // 0x180695e80: mov rbx, rdx
    rbx = v13981;

    // 0x180695e83: xor rbx, rdi
    rbx = v14039;

    // 0x180695e8a: mov rcx, rbx
    rcx = v14050;

    // 0x180695e91: mov rsi, rbx
    rsi = v14050;

    // 0x180695eaf: mov rbx, rdx
    rbx = v13981;

    // 0x180695eb2: xor rbx, rdi
    rbx = v14097;

    // 0x180695eb9: mov rcx, rbx
    rcx = v14108;

    // 0x180695ec0: mov r13, rbx
    r13 = v14108;

    // 0x180695eeb: xor rdx, rdi
    rdx = v14164;

    // 0x180695ef2: mov rcx, rdx
    rcx = v14173;

    // 0x180695ef9: mov rbx, rdx
    rbx = v14173;

    // 0x180695f31: mov rsi, qword ptr [rbp - 0x230]
    rsi = v13322;

    // 0x180695f62: mov rdi, rsi
    rdi = v14279;

    // 0x180695f8a: mov r15, qword ptr [rbp - 0x80]
    r15 = v11626;

    // 0x180695fb8: mov r14, r11
    r14 = v14461;

    // 0x180695fff: mov r8, qword ptr [rbp - 0x158]
    r8 = v12318;

    // 0x18069605a: mov rax, qword ptr [rbp - 0x18]
    rax = v13223;

    // 0x180696098: mov rsi, rax
    rsi = v14808;

    // 0x18069609b: xor rsi, r11
    rsi = v14815;

    // 0x1806960a2: mov rcx, rsi
    rcx = v14826;

    // 0x1806960a9: mov r10, rsi
    r10 = v14826;

    // 0x1806960c0: mov rbx, rax
    rbx = v14808;

    // 0x1806960c3: xor rbx, r8
    rbx = v14862;

    // 0x1806960ca: mov rcx, rbx
    rcx = v14873;

    // 0x1806960d1: mov rsi, rbx
    rsi = v14873;

    // 0x1806960f3: mov r11, rax
    r11 = v14808;

    // 0x1806960f6: xor r11, r8
    r11 = v14924;

    // 0x1806960fd: mov rcx, r11
    rcx = v14935;

    // 0x180696104: mov rbx, r11
    rbx = v14935;

    // 0x18069613f: xor rax, r8
    rax = v15007;

    // 0x180696146: mov rcx, rax
    rcx = v15016;

    // 0x18069614d: mov r11, rax
    r11 = v15016;

    // 0x18069616e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11626;

    // 0x1806961da: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12079;

    // 0x1806961e1: mov rsi, r8
    rsi = v15276;

    // 0x1806961e8: mov r10, qword ptr [rbp - 0x230]
    r10 = v13322;

    // 0x1806961ef: mov rdi, r10
    rdi = v15287;

    // 0x180696203: mov r12, qword ptr [rbp - 0x68]
    r12 = v12184;

    // 0x180696207: mov rdi, r12
    rdi = v15319;

    // 0x18069621d: mov rdi, r12
    rdi = v15319;

    // 0x18069622b: mov r9, r8
    r9 = v15276;

    // 0x18069622e: mov r11, r8
    r11 = v15276;

    // 0x180696235: mov rdi, r10
    rdi = v15287;

    // 0x18069626f: mov rdx, r12
    rdx = v15319;

    // 0x18069627d: mov rdx, r11
    rdx = v15379;

    // 0x180696284: mov r8, r10
    r8 = v15287;

    // 0x180696294: mov rdi, r12
    rdi = v15319;

    // 0x1806962a2: mov r9, r11
    r9 = v15379;

    // 0x18069639e: mov r9, rax
    r9 = v15935;

    // 0x1806963a1: xor r9, r8
    r9 = v15942;

    // 0x1806963a8: mov rcx, r9
    rcx = v15953;

    // 0x1806963af: mov rsi, r9
    rsi = v15953;

    // 0x1806963d0: mov r9, rax
    r9 = v15935;

    // 0x1806963d3: xor r9, r8
    r9 = v16008;

    // 0x1806963da: mov rcx, r9
    rcx = v16019;

    // 0x1806963e1: mov rdx, r9
    rdx = v16019;

    // 0x1806963ff: mov r10, rax
    r10 = v15935;

    // 0x180696402: xor r10, r9
    r10 = v16066;

    // 0x180696409: mov rcx, r10
    rcx = v16077;

    // 0x180696410: mov r8, r10
    r8 = v16077;

    // 0x18069643b: xor rax, rsi
    rax = v16133;

    // 0x180696442: mov rcx, rax
    rcx = v16142;

    // 0x180696449: mov r9, rax
    r9 = v16142;

    // 0x180696484: mov r13, qword ptr [rbp - 0xa8]
    r13 = v14261;

    // 0x1806964a1: mov r8, qword ptr [rbp - 0x230]
    r8 = v13322;

    // 0x1806964a8: mov r11, r8
    r11 = v16276;

    // 0x1806964af: mov r15, qword ptr [rbp - 0xb0]
    r15 = v12079;

    // 0x1806964b6: mov rsi, r15
    rsi = v16287;

    // 0x1806964ff: mov rax, qword ptr [rbp - 0x18]
    rax = v13223;

    // 0x180696503: mov r9, qword ptr [rbp - 0x188]
    r9 = v15456;

    // 0x180696538: mov rax, r12
    rax = v15319;

    // 0x18069654d: mov rcx, r8
    rcx = v16276;

    // 0x180696554: mov rsi, r12
    rsi = v15319;

    // 0x180696562: mov r10, r15
    r10 = v16287;

    // 0x180696565: mov r9, r15
    r9 = v16287;

    // 0x180696592: mov rax, r15
    rax = v16287;

    // 0x18069659d: mov rcx, r8
    rcx = v16276;

    // 0x1806965a4: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v11940;

    // 0x1806965cd: mov rax, r12
    rax = v15319;

    // 0x1806965e6: mov rax, r10
    rax = v16548;

    // 0x1806965ed: mov r10, rax
    r10 = v16749;

    // 0x180696610: mov r11, r8
    r11 = v16769;

    // 0x1806966e6: mov rbx, r10
    rbx = v17125;

    // 0x1806966e9: xor rbx, rax
    rbx = v17132;

    // 0x1806966f0: mov rcx, rbx
    rcx = v17143;

    // 0x1806966f7: mov r11, rbx
    r11 = v17143;

    // 0x18069670b: mov r8, r10
    r8 = v17125;

    // 0x18069670e: xor r8, r13
    r8 = v17172;

    // 0x180696715: mov rcx, r8
    rcx = v17183;

    // 0x18069671c: mov rdx, r8
    rdx = v17183;

    // 0x180696730: mov rdi, r10
    rdi = v17125;

    // 0x180696733: xor rdi, rax
    rdi = v17212;

    // 0x18069673a: mov rcx, rdi
    rcx = v17223;

    // 0x180696741: mov rsi, rdi
    rsi = v17223;

    // 0x180696755: xor r10, r12
    r10 = v17252;

    // 0x18069675c: mov rcx, r10
    rcx = v17261;

    // 0x180696763: mov r9, r10
    r9 = v17261;

    // 0x18069676d: mov rax, r15
    rax = v16656;

    // 0x180696770: mov rcx, qword ptr [rbp - 0x230]
    rcx = v13322;

    // 0x18069677c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12079;

    // 0x180696783: mov r15, qword ptr [rbp - 0x68]
    r15 = v12184;

    // 0x18069679c: mov r15, rax
    r15 = v17312;

    // 0x180696840: mov rsi, qword ptr [rbp - 0x298]
    rsi = v16618;

    // 0x18069687c: mov rsi, r15
    rsi = v17610;

    // 0x18069687f: xor rsi, rax
    rsi = v17617;

    // 0x180696886: mov rcx, rsi
    rcx = v17628;

    // 0x18069688d: mov r14, rsi
    r14 = v17628;

    // 0x1806968a1: mov r9, r15
    r9 = v17610;

    // 0x1806968a4: xor r9, rbx
    r9 = v17657;

    // 0x1806968ab: mov rcx, r9
    rcx = v17668;

    // 0x1806968b2: mov r10, r9
    r10 = v17668;

    // 0x1806968bc: mov rdx, r15
    rdx = v17610;

    // 0x1806968c9: xor rdx, r12
    rdx = v17699;

    // 0x1806968d0: mov rcx, rdx
    rcx = v17708;

    // 0x1806968d7: mov r8, rdx
    r8 = v17708;

    // 0x1806968eb: xor r15, r13
    r15 = v17737;

    // 0x1806968f2: mov rcx, r15
    rcx = v17746;

    // 0x1806968f9: mov rax, r15
    rax = v17746;

    // 0x180696963: mov rax, qword ptr [rbp - 0x108]
    rax = v16677;

    // 0x18069696e: mov r8, rax
    r8 = v17887;

    // 0x18069698b: mov r13, qword ptr [rbp - 0x80]
    r13 = v11626;

    // 0x1806969bb: mov r8, qword ptr [rbp - 0x298]
    r8 = v16618;

    // 0x1806969e5: mov r8, qword ptr [rbp - 0x188]
    r8 = v15456;

    // 0x180696a29: mov rcx, qword ptr [rbp - 0x180]
    rcx = v16769;

    // 0x180696aab: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v11940;

    // 0x180696ab7: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v12389;

    // 0x180696ac5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12184;

    // 0x180696acb: mov rcx, rdi
    rcx = v18431;

    // 0x180696ad2: mov r8, rsi
    r8 = v18461;

    // 0x180696ad5: mov rsi, rcx
    rsi = v18465;

    // 0x180696b08: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v12409;

    // 0x180696b7c: mov rsi, r9
    rsi = v18654;

    // 0x180696bf5: mov r9, r14
    r9 = v18905;

    // 0x180696bf8: xor r9, rax
    r9 = v18912;

    // 0x180696bff: mov rcx, r9
    rcx = v18923;

    // 0x180696c06: mov r10, r9
    r10 = v18923;

    // 0x180696c1a: mov rbx, r14
    rbx = v18905;

    // 0x180696c1d: xor rbx, rax
    rbx = v18952;

    // 0x180696c24: mov rcx, rbx
    rcx = v18963;

    // 0x180696c2b: mov r15, rbx
    r15 = v18963;

    // 0x180696c3f: mov rsi, r14
    rsi = v18905;

    // 0x180696c42: xor rsi, rax
    rsi = v18992;

    // 0x180696c49: mov rcx, rsi
    rcx = v19003;

    // 0x180696c50: mov rdi, rsi
    rdi = v19003;

    // 0x180696c67: xor r14, r13
    r14 = v19040;

    // 0x180696c6e: mov rcx, r14
    rcx = v19049;

    // 0x180696c75: mov rdx, r14
    rdx = v19049;

    // 0x180696c89: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v11940;

    // 0x180696d45: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v18713;

    // 0x180696d8c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12188;

    // 0x180696db4: mov rsi, rdx
    rsi = v19457;

    // 0x180696df5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v13375;

    // 0x180696e04: mov rdi, rcx
    rdi = v19582;

    // 0x180696e27: mov r8, qword ptr [rbp - 0x110]
    r8 = v13337;

    // 0x180696e69: mov rdx, r12
    rdx = v19099;

    // 0x180696e70: mov r11, qword ptr [rbp - 0x150]
    r11 = v13544;

    // 0x180696e97: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13564;

    // 0x180696ea2: mov r15, r8
    r15 = v19770;

    // 0x180696f10: mov rbx, r11
    rbx = v19757;

    // 0x180696f7f: mov r11, r10
    r11 = v20148;

    // 0x180696f82: xor r11, rax
    r11 = v20155;

    // 0x180696f89: mov rcx, r11
    rcx = v20166;

    // 0x180696f90: mov r12, r11
    r12 = v20166;

    // 0x180696fa4: mov r9, r10
    r9 = v20148;

    // 0x180696fa7: xor r9, rax
    r9 = v20195;

    // 0x180696fae: mov rcx, r9
    rcx = v20206;

    // 0x180696fb5: mov rdx, r9
    rdx = v20206;

    // 0x180696fc9: mov r8, r10
    r8 = v20148;

    // 0x180696fcc: xor r8, r13
    r8 = v20235;

    // 0x180696fd3: mov rcx, r8
    rcx = v20246;

    // 0x180696fda: mov rsi, r8
    rsi = v20246;

    // 0x180696fee: xor r10, r15
    r10 = v20275;

    // 0x180696ff5: mov rcx, r10
    rcx = v20284;

    // 0x180696ffc: mov r14, r10
    r14 = v20284;

    // 0x180697013: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12184;

    // 0x1806970cd: mov rsi, qword ptr [rbp - 0x110]
    rsi = v19700;

    // 0x1806970fd: mov rdi, rsi
    rdi = v20637;

    // 0x180697100: xor rdi, rax
    rdi = v20644;

    // 0x180697107: mov rcx, rdi
    rcx = v20655;

    // 0x18069710e: mov r8, rdi
    r8 = v20655;

    // 0x180697122: mov r12, rsi
    r12 = v20637;

    // 0x180697125: xor r12, rbx
    r12 = v20684;

    // 0x18069712c: mov rcx, r12
    rcx = v20695;

    // 0x180697133: mov r13, r12
    r13 = v20695;

    // 0x180697147: mov rdx, rsi
    rdx = v20637;

    // 0x18069714a: xor rdx, r10
    rdx = v20724;

    // 0x180697151: mov rcx, rdx
    rcx = v20735;

    // 0x180697158: mov r11, rdx
    r11 = v20735;

    // 0x18069716c: xor rsi, r15
    rsi = v20764;

    // 0x180697173: mov rcx, rsi
    rcx = v20773;

    // 0x18069717a: mov rax, rsi
    rax = v20773;

    // 0x1806971e3: mov rax, qword ptr [rbp - 0x148]
    rax = v19718;

    // 0x1806971ee: mov rsi, rax
    rsi = v20914;

    // 0x180697211: mov r11, qword ptr [rbp - 0x80]
    r11 = v11626;

    // 0x180697244: mov rdi, qword ptr [rbp - 0x110]
    rdi = v19700;

    // 0x18069726f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v19487;

    // 0x1806972bd: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v19770;

    // 0x180697311: mov r8, qword ptr [rbp - 0x218]
    r8 = v19390;

    // 0x18069732b: mov rax, r8
    rax = v21406;

    // 0x18069733c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v18713;

    // 0x18069734f: mov r14, qword ptr [rbp - 0x170]
    r14 = v19320;

    // 0x1806973a6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v19457;

    // 0x18069740c: mov rcx, qword ptr [rbp - 0x228]
    rcx = v11927;

    // 0x180697423: mov rsi, rcx
    rsi = v21721;

    // 0x180697433: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v11940;

    // 0x18069743a: mov rdx, r8
    rdx = v21770;

    // 0x180697441: mov r9, qword ptr [rbp - 0xc8]
    r9 = v15323;

    // 0x18069747b: mov rsi, r8
    rsi = v21770;

    // 0x18069747e: mov r11, r8
    r11 = v21770;

    // 0x180697485: mov r8, qword ptr [rbp - 0xb8]
    r8 = v15359;

    // 0x1806974ab: mov r10, r8
    r10 = v21940;

    // 0x1806974b5: mov rdx, r11
    rdx = v21870;

    // 0x1806974bc: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v15499;

    // 0x1806974db: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v15553;

    // 0x1806974e8: mov rdi, r11
    rdi = v21870;

    // 0x180697588: mov rsi, r15
    rsi = v22151;

    // 0x1806975dd: mov r9, rax
    r9 = v22382;

    // 0x1806975e0: xor r9, rcx
    r9 = v22389;

    // 0x1806975e7: mov rcx, r9
    rcx = v22400;

    // 0x1806975ee: mov r11, r9
    r11 = v22400;

    // 0x180697602: mov r8, rax
    r8 = v22382;

    // 0x180697605: xor r8, rdx
    r8 = v22429;

    // 0x18069760c: mov rcx, r8
    rcx = v22440;

    // 0x180697613: mov rsi, r8
    rsi = v22440;

    // 0x180697627: mov r10, rax
    r10 = v22382;

    // 0x18069762a: xor r10, r15
    r10 = v22469;

    // 0x180697631: mov rcx, r10
    rcx = v22480;

    // 0x180697638: mov r12, r10
    r12 = v22480;

    // 0x18069764c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v20344;

    // 0x18069766a: xor rax, rdi
    rax = v22562;

    // 0x180697671: mov rcx, rax
    rcx = v22571;

    // 0x180697678: mov r13, rax
    r13 = v22571;

    // 0x18069771a: mov rax, qword ptr [rbp - 0x18]
    rax = v13223;

    // 0x18069771e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v21940;

    // 0x180697732: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v11940;

    // 0x180697739: mov rdi, r8
    rdi = v22834;

    // 0x180697740: mov r9, qword ptr [rbp - 0x140]
    r9 = v16485;

    // 0x18069777a: mov rsi, r8
    rsi = v22834;

    // 0x18069777d: mov r11, r8
    r11 = v22834;

    // 0x180697784: mov r8, qword ptr [rbp - 0x130]
    r8 = v16530;

    // 0x1806977b0: mov rsi, r11
    rsi = v22935;

    // 0x1806977b3: mov rcx, r11
    rcx = v22935;

    // 0x1806977ba: mov rdi, qword ptr [rbp - 0x100]
    rdi = v16711;

    // 0x1806977d9: mov r8, qword ptr [rbp - 0x118]
    r8 = v16729;

    // 0x1806977eb: mov r10, rsi
    r10 = v23092;

    // 0x1806977fc: mov r14, r8
    r14 = v23081;

    // 0x1806978a6: sub r11b, al
    r11 = 0x0;

    // 0x1806978e9: mov r10, r9
    r10 = v23455;

    // 0x1806978ec: xor r10, rax
    r10 = v23462;

    // 0x1806978ef: imul r10, rax
    r10 = 0x4301d880d0a0bc99;

    // 0x1806978f3: mov rcx, r10
    rcx = v23473;

    // 0x1806978fa: mov r13, r10
    r13 = v23473;

    // 0x180697901: shr r13, cl
    r13 = 0x4301d88;

    // 0x180697904: movabs r12, 0x16da3922b4937769
    r12 = 0x16da3922b4937769;

    // 0x18069790e: mov r8, r9
    r8 = v23455;

    // 0x180697911: xor r8, r12
    r8 = v23502;

    // 0x180697914: imul r8, r12
    r8 = 0x8c8c2ec20248c911;

    // 0x180697918: mov rcx, r8
    rcx = v23513;

    // 0x18069791f: mov rax, r8
    rax = v23513;

    // 0x180697926: shr rax, cl
    rax = 0x8c8c2e;

    // 0x180697929: movabs r15, 0x9c7455126a776e9d
    r15 = 0x9c7455126a776e9d;

    // 0x180697933: mov rdi, r9
    rdi = v23455;

    // 0x180697936: xor rdi, r15
    rdi = v23542;

    // 0x180697939: imul rdi, r15
    rdi = 0xaceef6609c14c49;

    // 0x18069793d: mov rcx, rdi
    rcx = v23553;

    // 0x180697944: mov rsi, rdi
    rsi = v23553;

    // 0x18069794b: shr rsi, cl
    rsi = v23568;

    // 0x18069794e: movabs rbx, 0xbba6a2ab4965a8dd
    rbx = 0xbba6a2ab4965a8dd;

    // 0x180697958: xor r9, rbx
    r9 = v23582;

    // 0x18069795b: imul r9, rbx
    r9 = 0xa92e6deab7c4cec9;

    // 0x18069795f: mov rcx, r9
    rcx = v23591;

    // 0x180697962: shr rcx, 0x3c
    rcx = 0xa;

    // 0x180697966: mov rdx, r9
    rdx = v23591;

    // 0x18069796d: shr rdx, cl
    rdx = 0x2a4b9b;

    // 0x180697976: and r14b, 2
    r14 = 0x2;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t463;
    *(uint8_t*)0x7fff001fee7e = t464;
    *(uint8_t*)0x7fff001fee7d = t465;
    *(uint8_t*)0x7fff001fee7c = t466;
    *(uint8_t*)0x7fff001fee7b = t467;
    *(uint8_t*)0x7fff001fee7a = t468;
    *(uint8_t*)0x7fff001fee79 = t469;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t477;
    *(uint8_t*)0x7fff001feebe = t478;
    *(uint8_t*)0x7fff001feebd = t479;
    *(uint8_t*)0x7fff001feebc = t480;
    *(uint8_t*)0x7fff001feebb = t481;
    *(uint8_t*)0x7fff001feeba = t482;
    *(uint8_t*)0x7fff001feeb9 = t483;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t484;
    *(uint8_t*)0x7fff001feec6 = t485;
    *(uint8_t*)0x7fff001feec5 = t486;
    *(uint8_t*)0x7fff001feec4 = t487;
    *(uint8_t*)0x7fff001feec3 = t488;
    *(uint8_t*)0x7fff001feec2 = t489;
    *(uint8_t*)0x7fff001feec1 = t490;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t491;
    *(uint8_t*)0x7fff001feee6 = t492;
    *(uint8_t*)0x7fff001feee5 = t493;
    *(uint8_t*)0x7fff001feee4 = t494;
    *(uint8_t*)0x7fff001feee3 = t495;
    *(uint8_t*)0x7fff001feee2 = t496;
    *(uint8_t*)0x7fff001feee1 = t497;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t498;
    *(uint8_t*)0x7fff001feefe = t499;
    *(uint8_t*)0x7fff001feefd = t500;
    *(uint8_t*)0x7fff001feefc = t501;
    *(uint8_t*)0x7fff001feefb = t502;
    *(uint8_t*)0x7fff001feefa = t503;
    *(uint8_t*)0x7fff001feef9 = t504;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t505;
    *(uint8_t*)0x7fff001fef0e = t506;
    *(uint8_t*)0x7fff001fef0d = t507;
    *(uint8_t*)0x7fff001fef0c = t508;
    *(uint8_t*)0x7fff001fef0b = t509;
    *(uint8_t*)0x7fff001fef0a = t510;
    *(uint8_t*)0x7fff001fef09 = t511;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t519;
    *(uint8_t*)0x7fff001fef66 = t520;
    *(uint8_t*)0x7fff001fef65 = t521;
    *(uint8_t*)0x7fff001fef64 = t522;
    *(uint8_t*)0x7fff001fef63 = t523;
    *(uint8_t*)0x7fff001fef62 = t524;
    *(uint8_t*)0x7fff001fef61 = t525;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t526;
    *(uint8_t*)0x7fff001fef7e = t527;
    *(uint8_t*)0x7fff001fef7d = t528;
    *(uint8_t*)0x7fff001fef7c = t529;
    *(uint8_t*)0x7fff001fef7b = t530;
    *(uint8_t*)0x7fff001fef7a = t531;
    *(uint8_t*)0x7fff001fef79 = t532;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t533;
    *(uint8_t*)0x7fff001fefbe = t534;
    *(uint8_t*)0x7fff001fefbd = t535;
    *(uint8_t*)0x7fff001fefbc = t536;
    *(uint8_t*)0x7fff001fefbb = t537;
    *(uint8_t*)0x7fff001fefba = t538;
    *(uint8_t*)0x7fff001fefb9 = t539;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803df32a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e996e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e997f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18041b4fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t533;
    *(uint8_t*)0x7fff001fee36 = t534;
    *(uint8_t*)0x7fff001fee35 = t535;
    *(uint8_t*)0x7fff001fee34 = t536;
    *(uint8_t*)0x7fff001fee33 = t537;
    *(uint8_t*)0x7fff001fee32 = t538;
    *(uint8_t*)0x7fff001fee31 = t539;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18041b50b: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x18041b517: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t540;
    *(uint8_t*)0x7fff001fedee = t541;
    *(uint8_t*)0x7fff001feded = t542;
    *(uint8_t*)0x7fff001fedec = t543;
    *(uint8_t*)0x7fff001fedeb = t544;
    *(uint8_t*)0x7fff001fedea = t545;
    *(uint8_t*)0x7fff001fede9 = t546;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18041b520: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t547;
    *(uint8_t*)0x7fff001fed66 = t548;
    *(uint8_t*)0x7fff001fed65 = t549;
    *(uint8_t*)0x7fff001fed64 = t550;
    *(uint8_t*)0x7fff001fed63 = t551;
    *(uint8_t*)0x7fff001fed62 = t552;
    *(uint8_t*)0x7fff001fed61 = t553;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x18041b54e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24acba80d47d89c1;

    // 0x18041b562: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24acba80d47d89c2;

    // 0x18041b579: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x18041b592: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v2920;

    // 0x18041b5a8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t554;
    *(uint8_t*)0x7fff001fed56 = t555;
    *(uint8_t*)0x7fff001fed55 = t556;
    *(uint8_t*)0x7fff001fed54 = t557;
    *(uint8_t*)0x7fff001fed53 = t558;
    *(uint8_t*)0x7fff001fed52 = t559;
    *(uint8_t*)0x7fff001fed51 = t560;
    *(uint64_t*)0x7fff001fed50 = v2953;

    // 0x18041b5b7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t561;
    *(uint8_t*)0x7fff001fed36 = t562;
    *(uint8_t*)0x7fff001fed35 = t563;
    *(uint8_t*)0x7fff001fed34 = t564;
    *(uint8_t*)0x7fff001fed33 = t565;
    *(uint8_t*)0x7fff001fed32 = t566;
    *(uint8_t*)0x7fff001fed31 = t567;
    *(uint64_t*)0x7fff001fed30 = v2966;

    // 0x18041b5c6: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t568;
    *(uint8_t*)0x7fff001fecae = t569;
    *(uint8_t*)0x7fff001fecad = t570;
    *(uint8_t*)0x7fff001fecac = t571;
    *(uint8_t*)0x7fff001fecab = t572;
    *(uint8_t*)0x7fff001fecaa = t573;
    *(uint8_t*)0x7fff001feca9 = t574;
    *(uint64_t*)0x7fff001feca8 = v2979;

    // 0x18041b5d5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t575;
    *(uint8_t*)0x7fff001fedbe = t576;
    *(uint8_t*)0x7fff001fedbd = t577;
    *(uint8_t*)0x7fff001fedbc = t578;
    *(uint8_t*)0x7fff001fedbb = t579;
    *(uint8_t*)0x7fff001fedba = t580;
    *(uint8_t*)0x7fff001fedb9 = t581;
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x18041b5e1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t582;
    *(uint8_t*)0x7fff001feca6 = t583;
    *(uint8_t*)0x7fff001feca5 = t584;
    *(uint8_t*)0x7fff001feca4 = t585;
    *(uint8_t*)0x7fff001feca3 = t586;
    *(uint8_t*)0x7fff001feca2 = t587;
    *(uint8_t*)0x7fff001feca1 = t588;
    *(uint64_t*)0x7fff001feca0 = v3005;

    // 0x18041b5f0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t589;
    *(uint8_t*)0x7fff001fed3e = t590;
    *(uint8_t*)0x7fff001fed3d = t591;
    *(uint8_t*)0x7fff001fed3c = t592;
    *(uint8_t*)0x7fff001fed3b = t593;
    *(uint8_t*)0x7fff001fed3a = t594;
    *(uint8_t*)0x7fff001fed39 = t595;
    *(uint64_t*)0x7fff001fed38 = v3018;

    // 0x18041b5ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t596;
    *(uint8_t*)0x7fff001fed46 = t597;
    *(uint8_t*)0x7fff001fed45 = t598;
    *(uint8_t*)0x7fff001fed44 = t599;
    *(uint8_t*)0x7fff001fed43 = t600;
    *(uint8_t*)0x7fff001fed42 = t601;
    *(uint8_t*)0x7fff001fed41 = t602;
    *(uint64_t*)0x7fff001fed40 = v3031;

    // 0x18041b616: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t603;
    *(uint8_t*)0x7fff001fed26 = t604;
    *(uint8_t*)0x7fff001fed25 = t605;
    *(uint8_t*)0x7fff001fed24 = t606;
    *(uint8_t*)0x7fff001fed23 = t607;
    *(uint8_t*)0x7fff001fed22 = t608;
    *(uint8_t*)0x7fff001fed21 = t609;
    *(uint64_t*)0x7fff001fed20 = v3046;

    // 0x18041b627: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed0f = t568;
    *(uint8_t*)0x7fff001fed0e = t569;
    *(uint8_t*)0x7fff001fed0d = t570;
    *(uint8_t*)0x7fff001fed0c = t571;
    *(uint8_t*)0x7fff001fed0b = t572;
    *(uint8_t*)0x7fff001fed0a = t573;
    *(uint8_t*)0x7fff001fed09 = t574;
    *(uint64_t*)0x7fff001fed08 = v2979;

    // 0x18041b65f: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed0f = t575;
    *(uint8_t*)0x7fff001fed0e = t576;
    *(uint8_t*)0x7fff001fed0d = t577;
    *(uint8_t*)0x7fff001fed0c = t578;
    *(uint8_t*)0x7fff001fed0b = t579;
    *(uint8_t*)0x7fff001fed0a = t580;
    *(uint8_t*)0x7fff001fed09 = t581;
    *(uint64_t*)0x7fff001fed08 = v2992;

    // 0x18041b697: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed0f = t596;
    *(uint8_t*)0x7fff001fed0e = t597;
    *(uint8_t*)0x7fff001fed0d = t598;
    *(uint8_t*)0x7fff001fed0c = t599;
    *(uint8_t*)0x7fff001fed0b = t600;
    *(uint8_t*)0x7fff001fed0a = t601;
    *(uint8_t*)0x7fff001fed09 = t602;
    *(uint64_t*)0x7fff001fed08 = v3031;

    // 0x18041b6bf: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x18041b6e3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3267;

    // 0x18041b762: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3355;

    // 0x18041b795: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3404;

    // 0x18041b7a9: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x18041b7f5: mov qword ptr [rcx + r8], r13
    *(uint8_t*)0x7fff001fed0f = t540;
    *(uint8_t*)0x7fff001fed0e = t541;
    *(uint8_t*)0x7fff001fed0d = t542;
    *(uint8_t*)0x7fff001fed0c = t543;
    *(uint8_t*)0x7fff001fed0b = t544;
    *(uint8_t*)0x7fff001fed0a = t545;
    *(uint8_t*)0x7fff001fed09 = t546;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18041b80d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x54ccd67411a47021;

    // 0x18041b842: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe2bffaf0d2cfd101;

    // 0x18041b855: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe2bffaf0d2cfd102;

    // 0x18041b889: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3708;

    // 0x18041b919: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3924;

    // 0x18041b961: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3663;

    // 0x18041b975: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4026;

    // 0x18041b98f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x6e;
    *(uint8_t*)0x7fff001fed2e = 0x2;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0x93;
    *(uint8_t*)0x7fff001fed2b = 0xb5;
    *(uint8_t*)0x7fff001fed2a = 0xa5;
    *(uint8_t*)0x7fff001fed29 = 0x5e;
    *(uint64_t*)0x7fff001fed28 = v4055;

    // 0x18041b9b6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t610;
    *(uint8_t*)0x7fff001fecc6 = t611;
    *(uint8_t*)0x7fff001fecc5 = t612;
    *(uint8_t*)0x7fff001fecc4 = t613;
    *(uint8_t*)0x7fff001fecc3 = t614;
    *(uint8_t*)0x7fff001fecc2 = t615;
    *(uint8_t*)0x7fff001fecc1 = t616;
    *(uint64_t*)0x7fff001fecc0 = v4106;

    // 0x18041b9e4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t617;
    *(uint8_t*)0x7fff001fedae = t618;
    *(uint8_t*)0x7fff001fedad = t619;
    *(uint8_t*)0x7fff001fedac = t620;
    *(uint8_t*)0x7fff001fedab = t621;
    *(uint8_t*)0x7fff001fedaa = t622;
    *(uint8_t*)0x7fff001feda9 = t623;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x18041b9f5: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t624;
    *(uint8_t*)0x7fff001fecb6 = t625;
    *(uint8_t*)0x7fff001fecb5 = t626;
    *(uint8_t*)0x7fff001fecb4 = t627;
    *(uint8_t*)0x7fff001fecb3 = t628;
    *(uint8_t*)0x7fff001fecb2 = t629;
    *(uint8_t*)0x7fff001fecb1 = t630;
    *(uint64_t*)0x7fff001fecb0 = v4179;

    // 0x18041ba25: and r11d, eax
    *(bytes<0>*)<sym> = t631;

    // 0x18041ba4e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4294;

    // 0x18041ba55: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4309;

    // 0x18041ba6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcc6e37a732ebd418;

    // 0x18041ba78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4357;

    // 0x18041bb2a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4561;

    // 0x18041bb37: mov ecx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x18041bb39: or ecx, eax
    *(bytes<0>*)<sym> = t633;

    // 0x18041bb3b: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t634;

    // 0x18041bb44: and esi, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x18041bb47: neg ecx
    *(bytes<0>*)<sym> = t636;

    // 0x18041bb49: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t637;

    // 0x18041bb4c: add edi, 0x3fffff
    *(bytes<0>*)<sym> = t638;

    // 0x18041bb55: and edi, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x18041bb61: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4648;

    // 0x18041bb6c: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t640;
    *(uint8_t*)0x7fff001fedf6 = t641;
    *(uint8_t*)0x7fff001fedf5 = t642;
    *(uint8_t*)0x7fff001fedf4 = t643;
    *(uint8_t*)0x7fff001fedf3 = t644;
    *(uint8_t*)0x7fff001fedf2 = t645;
    *(uint8_t*)0x7fff001fedf1 = t646;
    *(uint64_t*)0x7fff001fedf0 = v4661;

    // 0x18041bb8a: cmp esi, eax
    *(bytes<0>*)<sym> = t647;

    // 0x18041bb92: cmp edi, esi
    *(bytes<0>*)<sym> = t648;

    // 0x18041bb98: mov esi, edx
    *(bytes<0>*)<sym> = t649;

    // 0x18041bb9a: sub esi, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x18041bba7: shr ecx, 0x17
    *(bytes<0>*)<sym> = t651;

    // 0x18041bbac: mov r14d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x18041bbaf: add r14d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x18041bbb5: and eax, edx
    *(bytes<0>*)<sym> = t653;

    // 0x18041bbb9: cmp esi, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x18041bbc9: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001ff03f = t655;
    *(uint8_t*)0x7fff001ff03e = t656;
    *(uint8_t*)0x7fff001ff03d = t657;
    *(uint8_t*)0x7fff001ff03c = t658;
    *(uint8_t*)0x7fff001ff03b = t659;
    *(uint8_t*)0x7fff001ff03a = t660;
    *(uint8_t*)0x7fff001ff039 = t661;
    *(uint64_t*)0x7fff001ff038 = v4211;

    // 0x18041bbcf: add ecx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x18041bbd6: and esi, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x18041bbd9: or esi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x18041bbdb: sub eax, esi
    *(bytes<0>*)<sym> = t665;

    // 0x18041bbf8: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v4892;

    // 0x18041bc09: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4272;

    // 0x18041bc29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t666;
    *(uint8_t*)0x7fff001fedb6 = t667;
    *(uint8_t*)0x7fff001fedb5 = t668;
    *(uint8_t*)0x7fff001fedb4 = t669;
    *(uint8_t*)0x7fff001fedb3 = t670;
    *(uint8_t*)0x7fff001fedb2 = t671;
    *(uint8_t*)0x7fff001fedb1 = t672;
    *(uint64_t*)0x7fff001fedb0 = v4972;

    // 0x18041bd3a: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff02f = t673;
    *(uint8_t*)0x7fff001ff02e = t674;
    *(uint8_t*)0x7fff001ff02d = t675;
    *(uint8_t*)0x7fff001ff02c = t676;
    *(uint8_t*)0x7fff001ff02b = t677;
    *(uint8_t*)0x7fff001ff02a = t678;
    *(uint8_t*)0x7fff001ff029 = t679;
    *(uint64_t*)0x7fff001ff028 = v4258;

    // 0x18041bd4d: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001ff027 = t680;
    *(uint8_t*)0x7fff001ff026 = t681;
    *(uint8_t*)0x7fff001ff025 = t682;
    *(uint8_t*)0x7fff001ff024 = t683;
    *(uint8_t*)0x7fff001ff023 = t684;
    *(uint8_t*)0x7fff001ff022 = t685;
    *(uint8_t*)0x7fff001ff021 = t686;
    *(uint64_t*)0x7fff001ff020 = v5282;

    // 0x18041bd65: cmp r14, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x18041bd70: and ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x18041bd79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t689;
    *(uint8_t*)0x7fff001fedae = t690;
    *(uint8_t*)0x7fff001fedad = t691;
    *(uint8_t*)0x7fff001fedac = t692;
    *(uint8_t*)0x7fff001fedab = t693;
    *(uint8_t*)0x7fff001fedaa = t694;
    *(uint8_t*)0x7fff001feda9 = t695;
    *(uint64_t*)0x7fff001feda8 = v5332;

    // 0x18041bd9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t696;
    *(uint8_t*)0x7fff001fedfe = t697;
    *(uint8_t*)0x7fff001fedfd = t698;
    *(uint8_t*)0x7fff001fedfc = t699;
    *(uint8_t*)0x7fff001fedfb = t700;
    *(uint8_t*)0x7fff001fedfa = t701;
    *(uint8_t*)0x7fff001fedf9 = t702;
    *(uint64_t*)0x7fff001fedf8 = v5396;

    // 0x18041bdfc: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5498;

    // 0x18041bebe: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x46e45479;

    // 0x18041bec7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t703;
    *(uint8_t*)0x7fff001fed6e = t704;
    *(uint8_t*)0x7fff001fed6d = t705;
    *(uint8_t*)0x7fff001fed6c = t706;
    *(uint8_t*)0x7fff001fed6b = t707;
    *(uint8_t*)0x7fff001fed6a = t708;
    *(uint8_t*)0x7fff001fed69 = t709;
    *(uint64_t*)0x7fff001fed68 = v5741;

    // 0x18041bf32: cmp r11, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x18041bf5d: and ebx, eax
    *(bytes<0>*)<sym> = t711;

    // 0x18041bf5f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t712;
    *(uint8_t*)0x7fff001fee0e = t713;
    *(uint8_t*)0x7fff001fee0d = t714;
    *(uint8_t*)0x7fff001fee0c = t715;
    *(uint8_t*)0x7fff001fee0b = t716;
    *(uint8_t*)0x7fff001fee0a = t717;
    *(uint8_t*)0x7fff001fee09 = t718;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x18041bf6d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t719;
    *(uint8_t*)0x7fff001fed76 = t720;
    *(uint8_t*)0x7fff001fed75 = t721;
    *(uint8_t*)0x7fff001fed74 = t722;
    *(uint8_t*)0x7fff001fed73 = t723;
    *(uint8_t*)0x7fff001fed72 = t724;
    *(uint8_t*)0x7fff001fed71 = t725;
    *(uint64_t*)0x7fff001fed70 = v5945;

    // 0x18041c02c: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v6154;

    // 0x18041c04a: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v6194;

    // 0x18041c05a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5180;

    // 0x18041c071: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6244;

    // 0x18041c0bc: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff037 = t726;
    *(uint8_t*)0x7fff001ff036 = t727;
    *(uint8_t*)0x7fff001ff035 = t728;
    *(uint8_t*)0x7fff001ff034 = t729;
    *(uint8_t*)0x7fff001ff033 = t730;
    *(uint8_t*)0x7fff001ff032 = t731;
    *(uint8_t*)0x7fff001ff031 = t732;
    *(uint64_t*)0x7fff001ff030 = v6318;

    // 0x18041c0d9: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6358;

    // 0x18041c0f1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6382;

    // 0x18041c141: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6490;

    // 0x18041c175: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6559;

    // 0x18041c259: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t733;
    *(uint8_t*)0x7fff001fed8e = t734;
    *(uint8_t*)0x7fff001fed8d = t735;
    *(uint8_t*)0x7fff001fed8c = t736;
    *(uint8_t*)0x7fff001fed8b = t737;
    *(uint8_t*)0x7fff001fed8a = t738;
    *(uint8_t*)0x7fff001fed89 = t739;
    *(uint64_t*)0x7fff001fed88 = v6821;

    // 0x18041c263: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t740;
    *(uint8_t*)0x7fff001fed96 = t741;
    *(uint8_t*)0x7fff001fed95 = t742;
    *(uint8_t*)0x7fff001fed94 = t743;
    *(uint8_t*)0x7fff001fed93 = t744;
    *(uint8_t*)0x7fff001fed92 = t745;
    *(uint8_t*)0x7fff001fed91 = t746;
    *(uint64_t*)0x7fff001fed90 = v6468;

    // 0x18041c26d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t747;
    *(uint8_t*)0x7fff001fee16 = t748;
    *(uint8_t*)0x7fff001fee15 = t749;
    *(uint8_t*)0x7fff001fee14 = t750;
    *(uint8_t*)0x7fff001fee13 = t751;
    *(uint8_t*)0x7fff001fee12 = t752;
    *(uint8_t*)0x7fff001fee11 = t753;
    *(uint64_t*)0x7fff001fee10 = v5991;

    // 0x18041c285: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6886;

    // 0x18041c28d: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v6899;

    // 0x18041c2d7: cmp r12, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x18041c2e9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7004;

    // 0x18041c31c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t755;
    *(uint8_t*)0x7fff001fecce = t756;
    *(uint8_t*)0x7fff001feccd = t757;
    *(uint8_t*)0x7fff001feccc = t758;
    *(uint8_t*)0x7fff001feccb = t759;
    *(uint8_t*)0x7fff001fecca = t760;
    *(uint8_t*)0x7fff001fecc9 = t761;
    *(uint64_t*)0x7fff001fecc8 = v7073;

    // 0x18041c354: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7151;

    // 0x18041c45d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7454;

    // 0x18041c4b6: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t762;
    *(uint8_t*)0x7fff001fecd6 = t763;
    *(uint8_t*)0x7fff001fecd5 = t764;
    *(uint8_t*)0x7fff001fecd4 = t765;
    *(uint8_t*)0x7fff001fecd3 = t766;
    *(uint8_t*)0x7fff001fecd2 = t767;
    *(uint8_t*)0x7fff001fecd1 = t768;
    *(uint64_t*)0x7fff001fecd0 = v7548;

    // 0x18041c509: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7495;

    // 0x18041c510: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t769;
    *(uint8_t*)0x7fff001fee16 = t770;
    *(uint8_t*)0x7fff001fee15 = t771;
    *(uint8_t*)0x7fff001fee14 = t772;
    *(uint8_t*)0x7fff001fee13 = t773;
    *(uint8_t*)0x7fff001fee12 = t774;
    *(uint8_t*)0x7fff001fee11 = t775;
    *(uint64_t*)0x7fff001fee10 = v7693;

    // 0x18041c51b: mov ecx, r14d
    *(bytes<0>*)<sym> = t776;

    // 0x18041c51e: and ecx, 0xffc00
    *(bytes<0>*)<sym> = t777;

    // 0x18041c538: and edx, 0x3ffffc00
    *(bytes<0>*)<sym> = t778;

    // 0x18041c53e: shr ecx, 0xa
    *(bytes<0>*)<sym> = t779;

    // 0x18041c54b: mov edx, r14d
    *(bytes<0>*)<sym> = t776;

    // 0x18041c54e: and edx, 0x3ff
    *(bytes<0>*)<sym> = t780;

    // 0x18041c589: mov edx, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x18041c58c: and edx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x18041c58e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t783;

    // 0x18041c591: adc r10d, eax
    *(bytes<0>*)<sym> = t784;

    // 0x18041c597: cmp rdi, rcx
    *(bytes<0>*)<sym> = t785;

    // 0x18041c59a: sbb r10d, edx
    *(bytes<0>*)<sym> = t786;

    // 0x18041c5b1: mov dword ptr [rax + rdx], esi
    *(uint32_t*)0x7fff001fed08 = 0x46e45479;

    // 0x18041c617: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8059;

    // 0x18041c622: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8079;

    // 0x18041c62c: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v8099;

    // 0x18041c63d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8121;

    // 0x18041c648: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t787;
    *(uint8_t*)0x7fff001fecf6 = t788;
    *(uint8_t*)0x7fff001fecf5 = t789;
    *(uint8_t*)0x7fff001fecf4 = t790;
    *(uint8_t*)0x7fff001fecf3 = t791;
    *(uint8_t*)0x7fff001fecf2 = t792;
    *(uint8_t*)0x7fff001fecf1 = t793;
    *(uint64_t*)0x7fff001fecf0 = v8143;

    // 0x18041c6b0: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t794;
    *(uint8_t*)0x7fff001fee26 = t795;
    *(uint8_t*)0x7fff001fee25 = t796;
    *(uint8_t*)0x7fff001fee24 = t797;
    *(uint8_t*)0x7fff001fee23 = t798;
    *(uint8_t*)0x7fff001fee22 = t799;
    *(uint8_t*)0x7fff001fee21 = t800;
    *(uint64_t*)0x7fff001fee20 = v7964;

    // 0x18041c72e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8438;

    // 0x18041c73c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t801;
    *(uint8_t*)0x7fff001fecfe = t802;
    *(uint8_t*)0x7fff001fecfd = t803;
    *(uint8_t*)0x7fff001fecfc = t804;
    *(uint8_t*)0x7fff001fecfb = t805;
    *(uint8_t*)0x7fff001fecfa = t806;
    *(uint8_t*)0x7fff001fecf9 = t807;
    *(uint64_t*)0x7fff001fecf8 = v8460;

    // 0x18041c764: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v8039;

    // 0x18041c82a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8b;
    *(uint8_t*)0x7fff001fed9e = 0x13;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x86;
    *(uint8_t*)0x7fff001fed9b = 0x75;
    *(uint8_t*)0x7fff001fed9a = 0xce;
    *(uint8_t*)0x7fff001fed99 = 0x12;
    *(uint64_t*)0x7fff001fed98 = v8751;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x18041c862: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0xfe;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint64_t*)0x7fff001fed90 = v8809;

    // 0x18041c911: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t810;
    *(uint8_t*)0x7fff001fee16 = t811;
    *(uint8_t*)0x7fff001fee15 = t812;
    *(uint8_t*)0x7fff001fee14 = t813;
    *(uint8_t*)0x7fff001fee13 = t814;
    *(uint8_t*)0x7fff001fee12 = t815;
    *(uint8_t*)0x7fff001fee11 = t816;
    *(uint64_t*)0x7fff001fee10 = v9091;

    // 0x18041c91c: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t810;
    *(uint8_t*)0x7fff001fee46 = t811;
    *(uint8_t*)0x7fff001fee45 = t812;
    *(uint8_t*)0x7fff001fee44 = t813;
    *(uint8_t*)0x7fff001fee43 = t814;
    *(uint8_t*)0x7fff001fee42 = t815;
    *(uint8_t*)0x7fff001fee41 = t816;
    *(uint64_t*)0x7fff001fee40 = v9091;

    // 0x18041c926: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t817;
    *(uint8_t*)0x7fff001fee4e = t818;
    *(uint8_t*)0x7fff001fee4d = t819;
    *(uint8_t*)0x7fff001fee4c = t820;
    *(uint8_t*)0x7fff001fee4b = t821;
    *(uint8_t*)0x7fff001fee4a = t822;
    *(uint8_t*)0x7fff001fee49 = t823;
    *(uint64_t*)0x7fff001fee48 = v9117;

    // 0x18041c931: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t824;
    *(uint8_t*)0x7fff001fee7e = t825;
    *(uint8_t*)0x7fff001fee7d = t826;
    *(uint8_t*)0x7fff001fee7c = t827;
    *(uint8_t*)0x7fff001fee7b = t828;
    *(uint8_t*)0x7fff001fee7a = t829;
    *(uint8_t*)0x7fff001fee79 = t830;
    *(uint64_t*)0x7fff001fee78 = v9130;

    // 0x18041c935: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t831;
    *(uint8_t*)0x7fff001feebe = t832;
    *(uint8_t*)0x7fff001feebd = t833;
    *(uint8_t*)0x7fff001feebc = t834;
    *(uint8_t*)0x7fff001feebb = t835;
    *(uint8_t*)0x7fff001feeba = t836;
    *(uint8_t*)0x7fff001feeb9 = t837;
    *(uint64_t*)0x7fff001feeb8 = v8741;

    // 0x18041c939: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t838;
    *(uint8_t*)0x7fff001feec6 = t839;
    *(uint8_t*)0x7fff001feec5 = t840;
    *(uint8_t*)0x7fff001feec4 = t841;
    *(uint8_t*)0x7fff001feec3 = t842;
    *(uint8_t*)0x7fff001feec2 = t843;
    *(uint8_t*)0x7fff001feec1 = t844;
    *(uint64_t*)0x7fff001feec0 = v9038;

    // 0x18041c95c: mov qword ptr [r14 + 0xa0], rax
    *(uint64_t*)0x7fff001feee0 = v9198;

    // 0x18041c9c6: mov qword ptr [r14 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t845;
    *(uint8_t*)0x7fff001feefe = t846;
    *(uint8_t*)0x7fff001feefd = t847;
    *(uint8_t*)0x7fff001feefc = t848;
    *(uint8_t*)0x7fff001feefb = t849;
    *(uint8_t*)0x7fff001feefa = t850;
    *(uint8_t*)0x7fff001feef9 = t851;
    *(uint64_t*)0x7fff001feef8 = v9327;

    // 0x18041ca73: cmp r10, r9
    *(bytes<0>*)<sym> = t852;

    // 0x18041ca76: adc esi, edx
    *(bytes<0>*)<sym> = t853;

    // 0x18041cad1: mov qword ptr [r14 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t854;
    *(uint8_t*)0x7fff001fef06 = t855;
    *(uint8_t*)0x7fff001fef05 = t856;
    *(uint8_t*)0x7fff001fef04 = t857;
    *(uint8_t*)0x7fff001fef03 = t858;
    *(uint8_t*)0x7fff001fef02 = t859;
    *(uint8_t*)0x7fff001fef01 = t860;
    *(uint64_t*)0x7fff001fef00 = v9645;

    // 0x18041cb70: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t861;
    *(uint8_t*)0x7fff001fef0e = t862;
    *(uint8_t*)0x7fff001fef0d = t863;
    *(uint8_t*)0x7fff001fef0c = t864;
    *(uint8_t*)0x7fff001fef0b = t865;
    *(uint8_t*)0x7fff001fef0a = t866;
    *(uint8_t*)0x7fff001fef09 = t867;
    *(uint64_t*)0x7fff001fef08 = v9851;

    // 0x18041cbaf: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t868;
    *(uint8_t*)0x7fff001fef36 = t869;
    *(uint8_t*)0x7fff001fef35 = t870;
    *(uint8_t*)0x7fff001fef34 = t871;
    *(uint8_t*)0x7fff001fef33 = t872;
    *(uint8_t*)0x7fff001fef32 = t873;
    *(uint8_t*)0x7fff001fef31 = t874;
    *(uint64_t*)0x7fff001fef30 = v9942;

    // 0x18041cbb6: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t875;
    *(uint8_t*)0x7fff001fef66 = t876;
    *(uint8_t*)0x7fff001fef65 = t877;
    *(uint8_t*)0x7fff001fef64 = t878;
    *(uint8_t*)0x7fff001fef63 = t879;
    *(uint8_t*)0x7fff001fef62 = t880;
    *(uint8_t*)0x7fff001fef61 = t881;
    *(uint64_t*)0x7fff001fef60 = v9764;

    // 0x18041cbfe: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t882;
    *(uint8_t*)0x7fff001fefb6 = t883;
    *(uint8_t*)0x7fff001fefb5 = t884;
    *(uint8_t*)0x7fff001fefb4 = t885;
    *(uint8_t*)0x7fff001fefb3 = t886;
    *(uint8_t*)0x7fff001fefb2 = t887;
    *(uint8_t*)0x7fff001fefb1 = t888;
    *(uint64_t*)0x7fff001fefb0 = v10042;

    // 0x18041ccf4: mov qword ptr [rbx + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t889;
    *(uint8_t*)0x7fff001fefbe = t890;
    *(uint8_t*)0x7fff001fefbd = t891;
    *(uint8_t*)0x7fff001fefbc = t892;
    *(uint8_t*)0x7fff001fefbb = t893;
    *(uint8_t*)0x7fff001fefba = t894;
    *(uint8_t*)0x7fff001fefb9 = t895;
    *(uint64_t*)0x7fff001fefb8 = v10342;

    // 0x18041cd3f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x70;
    *(uint8_t*)0x7fff001fefde = 0xd;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0xc0;
    *(uint8_t*)0x7fff001fefdb = 0x48;
    *(uint8_t*)0x7fff001fefda = 0x4;
    *(uint8_t*)0x7fff001fefd9 = 0x67;
    *(uint64_t*)0x7fff001fefd8 = v10411;

    // 0x18041cdbd: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t896;
    *(uint8_t*)0x7fff001fefe6 = t897;
    *(uint8_t*)0x7fff001fefe5 = t898;
    *(uint8_t*)0x7fff001fefe4 = t899;
    *(uint8_t*)0x7fff001fefe3 = t900;
    *(uint8_t*)0x7fff001fefe2 = t901;
    *(uint8_t*)0x7fff001fefe1 = t902;
    *(uint64_t*)0x7fff001fefe0 = v10548;

    // 0x1803e4daa: call 0x180201461
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4daf;

    // 0x1803dfabe: call 0x180390136
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3d;
    *(uint8_t*)0x7fff001fee31 = 0xfa;
    *(uint64_t*)0x7fff001fee30 = 0x1803dfac3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee47 = t903;
    *(uint8_t*)0x7fff001fee46 = t904;
    *(uint8_t*)0x7fff001fee45 = t905;
    *(uint8_t*)0x7fff001fee44 = t906;
    *(uint8_t*)0x7fff001fee43 = t907;
    *(uint8_t*)0x7fff001fee42 = t908;
    *(uint8_t*)0x7fff001fee41 = t909;
    *(uint64_t*)0x7fff001fee40 = v10779;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee2f = t910;
    *(uint8_t*)0x7fff001fee2e = t911;
    *(uint8_t*)0x7fff001fee2d = t912;
    *(uint8_t*)0x7fff001fee2c = t913;
    *(uint8_t*)0x7fff001fee2b = t914;
    *(uint8_t*)0x7fff001fee2a = t915;
    *(uint8_t*)0x7fff001fee29 = t916;
    *(uint64_t*)0x7fff001fee28 = v10833;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10907;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee77 = t917;
    *(uint8_t*)0x7fff001fee76 = t918;
    *(uint8_t*)0x7fff001fee75 = t919;
    *(uint8_t*)0x7fff001fee74 = t920;
    *(uint8_t*)0x7fff001fee73 = t921;
    *(uint8_t*)0x7fff001fee72 = t922;
    *(uint8_t*)0x7fff001fee71 = t923;
    *(uint64_t*)0x7fff001fee70 = v10785;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee27 = t924;
    *(uint8_t*)0x7fff001fee26 = t925;
    *(uint8_t*)0x7fff001fee25 = t926;
    *(uint8_t*)0x7fff001fee24 = t927;
    *(uint8_t*)0x7fff001fee23 = t928;
    *(uint8_t*)0x7fff001fee22 = t929;
    *(uint8_t*)0x7fff001fee21 = t930;
    *(uint64_t*)0x7fff001fee20 = v10921;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee1f = t931;
    *(uint8_t*)0x7fff001fee1e = t932;
    *(uint8_t*)0x7fff001fee1d = t933;
    *(uint8_t*)0x7fff001fee1c = t934;
    *(uint8_t*)0x7fff001fee1b = t935;
    *(uint8_t*)0x7fff001fee1a = t936;
    *(uint8_t*)0x7fff001fee19 = t937;
    *(uint64_t*)0x7fff001fee18 = v10813;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xb6;
    *(uint64_t*)0x7fff001fee88 = v11032;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feeb7 = t938;
    *(uint8_t*)0x7fff001feeb6 = t939;
    *(uint8_t*)0x7fff001feeb5 = t940;
    *(uint8_t*)0x7fff001feeb4 = t941;
    *(uint8_t*)0x7fff001feeb3 = t942;
    *(uint8_t*)0x7fff001feeb2 = t943;
    *(uint8_t*)0x7fff001feeb1 = t944;
    *(uint64_t*)0x7fff001feeb0 = v10793;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feebf = t945;
    *(uint8_t*)0x7fff001feebe = t946;
    *(uint8_t*)0x7fff001feebd = t947;
    *(uint8_t*)0x7fff001feebc = t948;
    *(uint8_t*)0x7fff001feebb = t949;
    *(uint8_t*)0x7fff001feeba = t950;
    *(uint8_t*)0x7fff001feeb9 = t951;
    *(uint64_t*)0x7fff001feeb8 = v10795;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10797;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10801;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feef7 = t952;
    *(uint8_t*)0x7fff001feef6 = t953;
    *(uint8_t*)0x7fff001feef5 = t954;
    *(uint8_t*)0x7fff001feef4 = t955;
    *(uint8_t*)0x7fff001feef3 = t956;
    *(uint8_t*)0x7fff001feef2 = t957;
    *(uint8_t*)0x7fff001feef1 = t958;
    *(uint64_t*)0x7fff001feef0 = v10805;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee2f = t959;
    *(uint8_t*)0x7fff001fee2e = t960;
    *(uint8_t*)0x7fff001fee2d = t961;
    *(uint8_t*)0x7fff001fee2c = t962;
    *(uint8_t*)0x7fff001fee2b = t963;
    *(uint8_t*)0x7fff001fee2a = t964;
    *(uint8_t*)0x7fff001fee29 = t965;
    *(uint64_t*)0x7fff001fee28 = v11048;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v11196;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef07 = t966;
    *(uint8_t*)0x7fff001fef06 = t967;
    *(uint8_t*)0x7fff001fef05 = t968;
    *(uint8_t*)0x7fff001fef04 = t969;
    *(uint8_t*)0x7fff001fef03 = t970;
    *(uint8_t*)0x7fff001fef02 = t971;
    *(uint8_t*)0x7fff001fef01 = t972;
    *(uint64_t*)0x7fff001fef00 = v10807;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef2f = t973;
    *(uint8_t*)0x7fff001fef2e = t974;
    *(uint8_t*)0x7fff001fef2d = t975;
    *(uint8_t*)0x7fff001fef2c = t976;
    *(uint8_t*)0x7fff001fef2b = t977;
    *(uint8_t*)0x7fff001fef2a = t978;
    *(uint8_t*)0x7fff001fef29 = t979;
    *(uint64_t*)0x7fff001fef28 = v11045;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v10815;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef5f = t980;
    *(uint8_t*)0x7fff001fef5e = t981;
    *(uint8_t*)0x7fff001fef5d = t982;
    *(uint8_t*)0x7fff001fef5c = t983;
    *(uint8_t*)0x7fff001fef5b = t984;
    *(uint8_t*)0x7fff001fef5a = t985;
    *(uint8_t*)0x7fff001fef59 = t986;
    *(uint64_t*)0x7fff001fef58 = v10821;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef77 = t987;
    *(uint8_t*)0x7fff001fef76 = t988;
    *(uint8_t*)0x7fff001fef75 = t989;
    *(uint8_t*)0x7fff001fef74 = t990;
    *(uint8_t*)0x7fff001fef73 = t991;
    *(uint8_t*)0x7fff001fef72 = t992;
    *(uint8_t*)0x7fff001fef71 = t993;
    *(uint64_t*)0x7fff001fef70 = v10825;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefaf = t994;
    *(uint8_t*)0x7fff001fefae = t995;
    *(uint8_t*)0x7fff001fefad = t996;
    *(uint8_t*)0x7fff001fefac = t997;
    *(uint8_t*)0x7fff001fefab = t998;
    *(uint8_t*)0x7fff001fefaa = t999;
    *(uint8_t*)0x7fff001fefa9 = t1000;
    *(uint64_t*)0x7fff001fefa8 = v11209;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefb7 = t1001;
    *(uint8_t*)0x7fff001fefb6 = t1002;
    *(uint8_t*)0x7fff001fefb5 = t1003;
    *(uint8_t*)0x7fff001fefb4 = t1004;
    *(uint8_t*)0x7fff001fefb3 = t1005;
    *(uint8_t*)0x7fff001fefb2 = t1006;
    *(uint8_t*)0x7fff001fefb1 = t1007;
    *(uint64_t*)0x7fff001fefb0 = v10835;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10839;

    // 0x1803dfacd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v11475;

    // 0x181065b13: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee3f = 0x43;
    *(uint8_t*)0x7fff001fee3e = 0x78;
    *(uint8_t*)0x7fff001fee3d = 0xdf;
    *(uint8_t*)0x7fff001fee3c = 0x82;
    *(uint8_t*)0x7fff001fee3b = 0xe3;
    *(uint8_t*)0x7fff001fee3a = 0xca;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = v11508;

    // 0x181065b24: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefd7 = 0xf3;
    *(uint8_t*)0x7fff001fefd6 = 0xa4;
    *(uint8_t*)0x7fff001fefd5 = 0xc0;
    *(uint8_t*)0x7fff001fefd4 = 0x6f;
    *(uint8_t*)0x7fff001fefd3 = 0x79;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xca;
    *(uint64_t*)0x7fff001fefd0 = v11529;

    // 0x180695751: push rbp
    *(uint8_t*)0x7fff001fee27 = t1001;
    *(uint8_t*)0x7fff001fee26 = t1002;
    *(uint8_t*)0x7fff001fee25 = t1003;
    *(uint8_t*)0x7fff001fee24 = t1004;
    *(uint8_t*)0x7fff001fee23 = t1005;
    *(uint8_t*)0x7fff001fee22 = t1006;
    *(uint8_t*)0x7fff001fee21 = t1007;
    *(uint64_t*)0x7fff001fee20 = v10835;

    // 0x180695760: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feaff = 0x43;
    *(uint8_t*)0x7fff001feafe = 0x78;
    *(uint8_t*)0x7fff001feafd = 0xdf;
    *(uint8_t*)0x7fff001feafc = 0x82;
    *(uint8_t*)0x7fff001feafb = 0xe3;
    *(uint8_t*)0x7fff001feafa = 0xca;
    *(uint8_t*)0x7fff001feaf9 = 0xe8;
    *(uint64_t*)0x7fff001feaf8 = v11590;

    // 0x180695789: mov qword ptr [rbp - 0x420], rdi
    *(uint8_t*)0x7fff001fea07 = t1008;
    *(uint8_t*)0x7fff001fea06 = t1009;
    *(uint8_t*)0x7fff001fea05 = t1010;
    *(uint8_t*)0x7fff001fea04 = t1011;
    *(uint8_t*)0x7fff001fea03 = t1012;
    *(uint8_t*)0x7fff001fea02 = t1013;
    *(uint8_t*)0x7fff001fea01 = t1014;
    *(uint64_t*)0x7fff001fea00 = v11605;

    // 0x1806957bd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x801e22372e990ca7;

    // 0x1806957c0: setb byte ptr [rbp - 0x2c]
    *(uint8_t*)0x7fff001fedf4 = 0x0;

    // 0x1806957d1: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x801e22372e990ca8;

    // 0x180695816: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec37 = t1015;
    *(uint8_t*)0x7fff001fec36 = t1016;
    *(uint8_t*)0x7fff001fec35 = t1017;
    *(uint8_t*)0x7fff001fec34 = t1018;
    *(uint8_t*)0x7fff001fec33 = t1019;
    *(uint8_t*)0x7fff001fec32 = t1020;
    *(uint8_t*)0x7fff001fec31 = t1021;
    *(uint64_t*)0x7fff001fec30 = v11730;

    // 0x180695825: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v11751;

    // 0x180695834: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v11772;

    // 0x18069583f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11674;

    // 0x18069584b: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb27 = t1022;
    *(uint8_t*)0x7fff001feb26 = t1023;
    *(uint8_t*)0x7fff001feb25 = t1024;
    *(uint8_t*)0x7fff001feb24 = t1025;
    *(uint8_t*)0x7fff001feb23 = t1026;
    *(uint8_t*)0x7fff001feb22 = t1027;
    *(uint8_t*)0x7fff001feb21 = t1028;
    *(uint64_t*)0x7fff001feb20 = v11808;

    // 0x180695857: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint8_t*)0x7fff001feb83 = 0x7f;
    *(uint8_t*)0x7fff001feb82 = 0xff;
    *(uint8_t*)0x7fff001feb81 = 0xb6;
    *(uint64_t*)0x7fff001feb80 = v11821;

    // 0x180695863: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febd7 = t1029;
    *(uint8_t*)0x7fff001febd6 = t1030;
    *(uint8_t*)0x7fff001febd5 = t1031;
    *(uint8_t*)0x7fff001febd4 = t1032;
    *(uint8_t*)0x7fff001febd3 = t1033;
    *(uint8_t*)0x7fff001febd2 = t1034;
    *(uint8_t*)0x7fff001febd1 = t1035;
    *(uint64_t*)0x7fff001febd0 = v11834;

    // 0x180695872: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec8f = t1036;
    *(uint8_t*)0x7fff001fec8e = t1037;
    *(uint8_t*)0x7fff001fec8d = t1038;
    *(uint8_t*)0x7fff001fec8c = t1039;
    *(uint8_t*)0x7fff001fec8b = t1040;
    *(uint8_t*)0x7fff001fec8a = t1041;
    *(uint8_t*)0x7fff001fec89 = t1042;
    *(uint64_t*)0x7fff001fec88 = v11847;

    // 0x180695881: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febef = t1043;
    *(uint8_t*)0x7fff001febee = t1044;
    *(uint8_t*)0x7fff001febed = t1045;
    *(uint8_t*)0x7fff001febec = t1046;
    *(uint8_t*)0x7fff001febeb = t1047;
    *(uint8_t*)0x7fff001febea = t1048;
    *(uint8_t*)0x7fff001febe9 = t1049;
    *(uint64_t*)0x7fff001febe8 = v11860;

    // 0x180695898: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb0f = t1050;
    *(uint8_t*)0x7fff001feb0e = t1051;
    *(uint8_t*)0x7fff001feb0d = t1052;
    *(uint8_t*)0x7fff001feb0c = t1053;
    *(uint8_t*)0x7fff001feb0b = t1054;
    *(uint8_t*)0x7fff001feb0a = t1055;
    *(uint8_t*)0x7fff001feb09 = t1056;
    *(uint64_t*)0x7fff001feb08 = v11875;

    // 0x1806958a7: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb7f = t1057;
    *(uint8_t*)0x7fff001feb7e = t1058;
    *(uint8_t*)0x7fff001feb7d = t1059;
    *(uint8_t*)0x7fff001feb7c = t1060;
    *(uint8_t*)0x7fff001feb7b = t1061;
    *(uint8_t*)0x7fff001feb7a = t1062;
    *(uint8_t*)0x7fff001feb79 = t1063;
    *(uint64_t*)0x7fff001feb78 = v11888;

    // 0x1806958b6: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb07 = t1064;
    *(uint8_t*)0x7fff001feb06 = t1065;
    *(uint8_t*)0x7fff001feb05 = t1066;
    *(uint8_t*)0x7fff001feb04 = t1067;
    *(uint8_t*)0x7fff001feb03 = t1068;
    *(uint8_t*)0x7fff001feb02 = t1069;
    *(uint8_t*)0x7fff001feb01 = t1070;
    *(uint64_t*)0x7fff001feb00 = v11901;

    // 0x1806958c5: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11914;

    // 0x1806958d4: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11927;

    // 0x1806958e3: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11940;

    // 0x18069590e: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001feda7 = 0xf3;
    *(uint8_t*)0x7fff001feda6 = 0xa4;
    *(uint8_t*)0x7fff001feda5 = 0xc0;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0x79;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xca;
    *(uint64_t*)0x7fff001feda0 = v11626;

    // 0x18069591c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v11981;

    // 0x180695920: mov qword ptr [rbp - 0x220], r11
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xef;
    *(uint64_t*)0x7fff001fec00 = v11873;

    // 0x180695931: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11603;

    // 0x180695962: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x69;
    *(uint8_t*)0x7fff001fec5e = 0x62;
    *(uint8_t*)0x7fff001fec5d = 0xdf;
    *(uint8_t*)0x7fff001fec5c = 0xa6;
    *(uint8_t*)0x7fff001fec5b = 0x8d;
    *(uint8_t*)0x7fff001fec5a = 0xbb;
    *(uint8_t*)0x7fff001fec59 = 0xf2;
    *(uint64_t*)0x7fff001fec58 = v12058;

    // 0x180695995: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12115;

    // 0x18069599d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fedcf = 0x96;
    *(uint8_t*)0x7fff001fedce = 0x9d;
    *(uint8_t*)0x7fff001fedcd = 0x20;
    *(uint8_t*)0x7fff001fedcc = 0x59;
    *(uint8_t*)0x7fff001fedcb = 0x72;
    *(uint8_t*)0x7fff001fedca = 0x44;
    *(uint8_t*)0x7fff001fedc9 = 0x8;
    *(uint64_t*)0x7fff001fedc8 = v12130;

    // 0x1806959a8: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x69;
    *(uint8_t*)0x7fff001fec4e = 0x63;
    *(uint8_t*)0x7fff001fec4d = 0x5f;
    *(uint8_t*)0x7fff001fec4c = 0xa5;
    *(uint8_t*)0x7fff001fec4b = 0x8d;
    *(uint8_t*)0x7fff001fec4a = 0xdb;
    *(uint8_t*)0x7fff001fec49 = 0xe2;
    *(uint64_t*)0x7fff001fec48 = v12147;

    // 0x1806959c5: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fece8 = v12188;

    // 0x1806959df: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806959e9: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695a0f: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12318;

    // 0x180695a31: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedb8 = v12184;

    // 0x180695a3b: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v12389;

    // 0x180695a48: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec40 = v12409;

    // 0x180695a6e: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695a82: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695a8d: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695ab0: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695abf: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180695acc: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695ad9: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695aea: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180695af0: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12694;

    // 0x180695afa: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180695b0f: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180695c44: mov dword ptr [rbp - 0x44], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180695c72: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee08 = v13223;

    // 0x180695c96: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180695cb8: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed10 = v13337;

    // 0x180695cd1: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecc0 = v13375;

    // 0x180695ce6: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695cf6: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695d06: mov qword ptr [rbp - 0x230], rbx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v13322;

    // 0x180695d23: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13513;

    // 0x180695d3b: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fecd0 = v13544;

    // 0x180695d47: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13564;

    // 0x180695d4e: mov qword ptr [rbp - 0x308], r12
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xee;
    *(uint64_t*)0x7fff001feb18 = v11471;

    // 0x180695d58: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12079;

    // 0x180695d78: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695d81: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed18 = v13615;

    // 0x180695d94: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695d9e: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695dc2: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695dc8: mov byte ptr [rbp - 0x290], bl
    *(uint8_t*)0x7fff001feb90 = 0x0;

    // 0x180695dda: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180695de5: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695de8: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x180695df6: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180695e07: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180695e0d: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x180695e1e: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x180695e31: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x180695f3b: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed78 = v14261;

    // 0x180695f65: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14279;

    // 0x180696032: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18069603d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180696061: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee13 = 0x79;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xca;
    *(uint32_t*)0x7fff001fee10 = 0x79ffcafa;

    // 0x180696064: mov qword ptr [rbp - 0x408], r14
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v14469;

    // 0x180696172: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v14697;

    // 0x18069620e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15323;

    // 0x180696224: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed68 = v15359;

    // 0x180696242: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069624c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069625b: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15456;

    // 0x180696276: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15499;

    // 0x18069629b: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec50 = v15553;

    // 0x1806962b7: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806962cc: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806962d7: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806962ef: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806962f5: mov byte ptr [rbp - 0x91], r10b
    *(uint8_t*)0x7fff001fed8f = 0x0;

    // 0x18069630c: mov byte ptr [rbp - 0x92], r10b
    *(uint8_t*)0x7fff001fed8e = 0x0;

    // 0x180696313: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696320: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069633a: cmp r14b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180696344: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696355: cmp sil, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069635d: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x18069636d: mov dword ptr [rbp - 0x2dc], eax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x18069637b: mov dword ptr [rbp - 0x2e4], ecx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x1806964d7: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16237;

    // 0x1806964fb: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x18069652b: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18069653f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16485;

    // 0x18069655b: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fecf0 = v16530;

    // 0x180696572: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069657c: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069658b: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v16618;

    // 0x1806965ba: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed18 = v16677;

    // 0x1806965d4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16711;

    // 0x1806965df: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16729;

    // 0x1806965f0: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecb0 = v16749;

    // 0x180696609: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696613: mov qword ptr [rbp - 0x180], r8
    *(uint64_t*)0x7fff001feca0 = v16769;

    // 0x180696627: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696632: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696659: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069666a: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180696678: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696684: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696693: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180696699: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v17036;

    // 0x1806966a3: mov dword ptr [rbp - 0x2d4], edx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x1806966ad: mov dword ptr [rbp - 0x2d8], ecx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x180696818: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17349;

    // 0x18069683a: mov byte ptr [rbp - 0x2b], dl
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x18069685e: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180696971: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17887;

    // 0x180696988: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x180696a1b: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180696a24: cmp bl, dl
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180696a36: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18206;

    // 0x180696b22: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b37: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b42: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b5a: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b6b: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b72: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18713;

    // 0x180696b85: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696b96: cmp bl, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180696b9f: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696bad: cmp cl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696bba: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v18837;

    // 0x180696bcf: mov dword ptr [rbp - 0x2d0], eax
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x180696d26: mov dword ptr [rbp - 0xbc], r11d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180696d50: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19320;

    // 0x180696d7f: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec08 = v19390;

    // 0x180696d9e: cmp sil, byte ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696dad: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696db7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19457;

    // 0x180696ddb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19487;

    // 0x180696e34: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696e3e: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696e4d: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19700;

    // 0x180696e58: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fecd8 = v19718;

    // 0x180696e91: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696ea5: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed40 = v19770;

    // 0x180696eb5: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696ec0: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696edb: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696eef: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696ef5: mov dword ptr [rbp - 0x2c8], esi
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x180696f03: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696f1a: cmp r12b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180696f2b: cmp dl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696f31: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180696f42: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v20078;

    // 0x180696f59: mov dword ptr [rbp - 0x2cc], eax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x18069701e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20344;

    // 0x1806970a6: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20362;

    // 0x1806970c7: mov byte ptr [rbp - 0x2a], dl
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x1806971f1: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20914;

    // 0x1806972ae: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806972b7: cmp bl, sil
    *(bytes<0>*)<sym> = 0x7e;

    // 0x1806972ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21237;

    // 0x18069736f: mov byte ptr [rbp - 0x200], dil
    *(uint8_t*)0x7fff001fec20 = 0x0;

    // 0x180697386: mov byte ptr [rbp - 0x1f8], r9b
    *(uint8_t*)0x7fff001fec28 = 0x0;

    // 0x180697396: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21550;

    // 0x18069742c: mov dword ptr [rbp - 0xd0], r10d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18069745a: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18069745f: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180697469: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21832;

    // 0x180697492: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069749c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806974ae: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21940;

    // 0x1806974cf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x1806974f5: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069750a: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697515: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697528: mov dword ptr [rbp - 0x2bc], r11d
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x180697535: mov byte ptr [rbp - 0x8f], sil
    *(uint8_t*)0x7fff001fed91 = 0x0;

    // 0x18069753c: cmp sil, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180697546: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069755a: mov byte ptr [rbp - 0x8e], sil
    *(uint8_t*)0x7fff001fed92 = 0x0;

    // 0x180697564: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697577: cmp sil, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697582: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697591: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806975a8: mov dword ptr [rbp - 0x2c4], esi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x1806975b1: mov dword ptr [rbp - 0x2c0], ecx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x1806976ed: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v22532;

    // 0x1806976f6: mov byte ptr [rbp - 0x1b8], cl
    *(uint8_t*)0x7fff001fec68 = 0x0;

    // 0x18069772c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee0f = 0xf3;
    *(uint8_t*)0x7fff001fee0e = 0xa4;
    *(uint8_t*)0x7fff001fee0d = 0xc0;
    *(uint8_t*)0x7fff001fee0c = 0x6f;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v22811;

    // 0x180697763: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x180697791: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069779a: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806977a9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23005;

    // 0x1806977ce: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v23053;

    // 0x1806977f5: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069780c: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697817: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v23099;

    // 0x18069781e: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697836: mov byte ptr [rbp - 0x8d], r8b
    *(uint8_t*)0x7fff001fed93 = 0x0;

    // 0x18069783d: cmp r8b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x18069784d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069785f: mov byte ptr [rbp - 0x8c], r8b
    *(uint8_t*)0x7fff001fed94 = 0x0;

    // 0x18069786a: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069787d: cmp r8b, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697888: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180697892: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x18069789c: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806978ac: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x1806978c3: mov dword ptr [rbp - 0x2b8], eax
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;
```
