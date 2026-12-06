# Devirtualized pseudocode — chain bdll_1803e403a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e403a` |
| seed | `0xe3ec638a48998b7c` |
| insns_emulated | `4000` |
| expected_insns | `1342` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaade02e5c52dd9ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1327 |
| raw mem_writes | 6460 |
| stmts after lifting | 2791 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 869 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xaade02e5c52dc5d4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xa3e08f6ab83ac306
   rsp = 0x7fff001fef18
   rip = 0xaade02e5c52dd9ae
```

## CSE common sub-expressions

```
    t1 = (v3236 ^ v2058)
    t2 = (v3596 ^ v3594)
    t3 = (v3598 * v3594)
    t4 = (v3609 >> 0x3c)
    t5 = (v3618 >> 0x20)
    t6 = (v3620 >> (zext<64>(extract<7:0>(v3611)) & 0x3f))
    t7 = (v3627 ^ v3605)
    t8 = (v3642 * v3594)
    t9 = (v3655 ^ v3653)
   t10 = (v3657 * v3653)
   t11 = (v3668 >> 0x3c)
   t12 = (v3677 >> 0x20)
   t13 = (v3679 >> (zext<64>(extract<7:0>(v3670)) & 0x3f))
   t14 = (v3686 ^ v3664)
   t15 = (v3693 * v3653)
   t16 = (v3649 ^ v3700)
   t17 = (v3711 + v3704)
   t18 = (v3723 ^ v3721)
   t19 = (v3725 * v3721)
   t20 = (v3736 >> 0x3c)
   t21 = (v3745 >> 0x20)
   t22 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t23 = (v3754 ^ v3732)
   t24 = (v3761 * v3721)
   t25 = (v3768 ^ v3700)
   t26 = (v3781 ^ v3779)
   t27 = (v3783 * v3779)
   t28 = (v3794 >> 0x3c)
   t29 = (v3803 >> 0x20)
   t30 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t31 = (v3819 ^ v3772)
   t32 = (v3812 ^ v3790)
   t33 = (v3828 * v3779)
   t34 = (v3835 ^ v3700)
   t35 = (v3846 ^ v3839)
   t36 = (v3848 | v3821)
   t37 = concat(0x0, ((v3897 == 1) ? 0x1 : 0x0))
   t38 = (v3903 ^ v3901)
   t39 = (v3905 * v3901)
   t40 = (v3916 >> 0x3c)
   t41 = (v3936 >> 0x20)
   t42 = (v3938 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t43 = (v3945 ^ v3912)
   t44 = (v3952 * v3901)
   t45 = (v3959 ^ v3700)
   t46 = concat(0x0, ((v3978 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3984)
   t48 = (v3713 * v3985)
   t49 = (v4076 - v4072)
   t50 = (v4086 + v4078)
   t51 = (v4096 + v4072)
   t52 = (v4319 - v4142)
   t53 = (v4506 - v4142)
   t54 = (v4508 - v4329)
   t55 = (v4524 + v4516)
   t56 = (v4572 ^ v4570)
   t57 = (v4574 * v4570)
   t58 = (v4585 >> 0x3c)
   t59 = (v4594 >> 0x20)
   t60 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t61 = (v4618 - v4616)
   t62 = (v4620 - v4142)
   t63 = (v4603 ^ v4581)
   t64 = (v4636 * v4570)
   t65 = (v4649 ^ v4647)
   t66 = (v4651 * v4647)
   t67 = (v4662 >> 0x3c)
   t68 = (v4671 >> 0x20)
   t69 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t70 = (v4680 ^ v4658)
   t71 = (v4687 * v4647)
   t72 = (v4643 ^ v4694)
   t73 = (v4707 ^ v4705)
   t74 = (v4709 * v4705)
   t75 = (v4720 >> 0x3c)
   t76 = (v4729 >> 0x20)
   t77 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
   t78 = (v4745 ^ v4698)
   t79 = (v4738 ^ v4716)
   t80 = (v4754 * v4705)
   t81 = (v4761 ^ v4694)
   t82 = (v4772 ^ v4765)
   t83 = (v4774 | v4747)
   t84 = (v4790 ^ v4788)
   t85 = (v4792 * v4788)
   t86 = (v4803 >> 0x3c)
   t87 = (v4812 >> 0x20)
   t88 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t89 = (v4821 ^ v4799)
   t90 = (v4828 * v4788)
   t91 = (v4835 ^ v4694)
   t92 = (v4846 ^ v4839)
   t93 = (v4848 | v4781)
   t94 = concat(0x0, ((v4886 == 1) ? 0x1 : 0x0))
   t95 = (v3292 ^ v4897)
   t96 = (v4899 * v4897)
   t97 = (v4910 >> 0x3c)
   t98 = (v4919 >> 0x20)
   t99 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
  t100 = (v4928 ^ v4906)
  t101 = (v4935 * v4897)
  t102 = (v4942 ^ v4694)
  t103 = (v4946 - v4142)
  t104 = (v4953 - v4329)
  t105 = (v4985 + v4977)
  t106 = (v4142 + v4995)
  t107 = (v4997 + v4616)
  t108 = (v5120 + v5027)
  t109 = (v5122 + 0x3101a)
  t110 = (v5162 * v5164)
  t111 = (v5170 + v5166)
  t112 = (v5166 - v5182)
  t113 = (v5205 + v5197)
  t114 = (v5197 - v5215)
  t115 = (v5143 + v5230)
  t116 = (v5281 & v5346)
  t117 = (v5346 >> 0x33)
  t118 = (v5362 * v5364)
  t119 = (v5364 - v5355)
  t120 = (v5378 * v5164)
  t121 = (v5366 - v5355)
  t122 = (v5355 + v5380)
  t123 = (v5384 - v5380)
  t124 = (v5370 - v5380)
  t125 = (v5392 + v5418)
  t126 = (v5408 - v5418)
  t127 = (v5400 - v5418)
  t128 = (v5422 + v5448)
  t129 = (v5438 - v5448)
  t130 = (v5430 - v5448)
  t131 = (v5558 * v5560)
  t132 = (v5560 - v5298)
  t133 = (v5574 + v5566)
  t134 = (v5576 * v5164)
  t135 = (v5606 * v5164)
  t136 = (v5612 * v5164)
  t137 = (v5627 | v5261)
  t138 = (v5634 | v5641)
  t139 = (v5650 - v5348)
  t140 = (v5652 * v5643)
  t141 = (v5660 + v5348)
  t142 = (v5562 - v5685)
  t143 = (v5687 - v5584)
  t144 = (v5695 + v5703)
  t145 = (v5566 - v5584)
  t146 = (v5719 - v5715)
  t147 = (v5727 + v5703)
  t148 = (v5584 + v5685)
  t149 = (v5705 - v5715)
  t150 = (v5743 + v5715)
  t151 = (v5751 - v5769)
  t152 = (v5735 - v5769)
  t153 = (v5759 + v5769)
  t154 = (v5819 + v5811)
  t155 = (v5856 - v5858)
  t156 = (v5860 - v5868)
  t157 = (v5880 + v5878)
  t158 = (v5882 * v5643)
  t159 = (v5904 + v5890)
  t160 = (v5931 - v5608)
  t161 = (v5941 + v5949)
  t162 = (v5596 - v5608)
  t163 = (v5963 - v5959)
  t164 = (v5971 + v5949)
  t165 = (v5608 + v3495)
  t166 = (v5951 - v5959)
  t167 = (v5987 + v5959)
  t168 = (v5995 - v6011)
  t169 = (v5979 - v6011)
  t170 = (v6003 + v6011)
  t171 = (v6188 + v6180)
  t172 = (v6212 + v6202)
  t173 = (v5614 + v2792)
  t174 = (v6226 + v5182)
  t175 = (v6234 + v5215)
  t176 = (v6274 + v6266)
  t177 = (v6276 + v5124)
  t178 = (v6517 ^ v6515)
  t179 = (v6519 * v6515)
  t180 = (v6530 >> 0x3c)
  t181 = (v6539 >> 0x20)
  t182 = (v6541 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t183 = (v6548 ^ v6526)
  t184 = (v6565 * v6515)
  t185 = (v6578 ^ v6576)
  t186 = (v6580 * v6576)
  t187 = (v6591 >> 0x3c)
  t188 = (v6600 >> 0x20)
  t189 = (v6602 >> (zext<64>(extract<7:0>(v6593)) & 0x3f))
  t190 = (v6609 ^ v6587)
  t191 = (v6616 * v6576)
  t192 = (v6572 ^ v6623)
  t193 = (v6634 ^ v6627)
  t194 = (v6645 ^ v6643)
  t195 = (v6647 * v6643)
  t196 = (v6658 >> 0x3c)
  t197 = (v6667 >> 0x20)
  t198 = (v6669 >> (zext<64>(extract<7:0>(v6660)) & 0x3f))
  t199 = (v6676 ^ v6654)
  t200 = (v6683 * v6643)
  t201 = (v6690 ^ v6623)
  t202 = (v6712 ^ v6694)
  t203 = (v6714 | v6636)
  t204 = concat(0x0, ((v6733 == 1) ? 0x1 : 0x0))
  t205 = (v6739 ^ v6737)
  t206 = (v6741 * v6737)
  t207 = (v6752 >> 0x3c)
  t208 = (v6761 >> 0x20)
  t209 = (v6763 >> (zext<64>(extract<7:0>(v6754)) & 0x3f))
  t210 = (v6770 ^ v6748)
  t211 = (v6777 * v6737)
  t212 = (v6784 ^ v6623)
  t213 = concat(0x0, ((v6803 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6809)
  t215 = (v6557 * v6810)
  t216 = (v6848 + v6856)
  t217 = (v6881 ^ v6877)
  t218 = (v6883 * v6877)
  t219 = (v6894 >> 0x3c)
  t220 = (v6903 >> 0x20)
  t221 = (v6905 >> (zext<64>(extract<7:0>(v6896)) & 0x3f))
  t222 = (v6912 ^ v6890)
  t223 = (v6929 * v6877)
  t224 = (v6942 ^ v6940)
  t225 = (v6944 * v6940)
  t226 = (v6955 >> 0x3c)
  t227 = (v6964 >> 0x20)
  t228 = (v6966 >> (zext<64>(extract<7:0>(v6957)) & 0x3f))
  t229 = (v6984 ^ v6980)
  t230 = (v6986 * v6980)
  t231 = (v6997 >> 0x3c)
  t232 = (v7006 >> 0x20)
  t233 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
  t234 = (v6973 ^ v6951)
  t235 = (v7022 * v6940)
  t236 = (v7015 ^ v6993)
  t237 = (v7033 * v6980)
  t238 = (v7040 ^ v6936)
  t239 = (v7051 ^ v7044)
  t240 = (v7073 ^ v7060)
  t241 = (v7075 * v7060)
  t242 = (v7086 >> 0x3c)
  t243 = (v7095 >> 0x20)
  t244 = (v7097 >> (zext<64>(extract<7:0>(v7088)) & 0x3f))
  t245 = (v7104 ^ v7082)
  t246 = (v7111 * v7060)
  t247 = (v7118 ^ v6936)
  t248 = (v7129 ^ v7122)
  t249 = (v7029 ^ v6936)
  t250 = (v7160 + v7142)
  t251 = (v7131 | v7053)
  t252 = concat(0x0, ((v7182 == 1) ? 0x1 : 0x0))
  t253 = (v7283 ^ v7281)
  t254 = (v7285 * v7281)
  t255 = (v7296 >> 0x3c)
  t256 = (v7305 >> 0x20)
  t257 = (v7307 >> (zext<64>(extract<7:0>(v7298)) & 0x3f))
  t258 = (v7314 ^ v7292)
  t259 = (v7334 * v7281)
  t260 = (v7341 ^ v6936)
  t261 = concat(0x0, ((v7367 == 1) ? 0x1 : 0x0))
  t262 = (v7375 ^ v7373)
  t263 = (v7377 * v7373)
  t264 = (v7388 >> 0x3c)
  t265 = (v7397 >> 0x20)
  t266 = (v7399 >> (zext<64>(extract<7:0>(v7390)) & 0x3f))
  t267 = zext<?>(v7413)
  t268 = (v7406 ^ v7384)
  t269 = (v7434 * v7373)
  t270 = (v7447 ^ v7445)
  t271 = (v7449 * v7445)
  t272 = (v7460 >> 0x3c)
  t273 = (v7469 >> 0x20)
  t274 = (v7471 >> (zext<64>(extract<7:0>(v7462)) & 0x3f))
  t275 = (v7478 ^ v7456)
  t276 = (v7485 * v7445)
  t277 = (v7441 ^ v7492)
  t278 = (v7503 ^ v7496)
  t279 = (v7514 ^ v7512)
  t280 = (v7516 * v7512)
  t281 = (v7527 >> 0x3c)
  t282 = (v7536 >> 0x20)
  t283 = (v7538 >> (zext<64>(extract<7:0>(v7529)) & 0x3f))
  t284 = (v7545 ^ v7523)
  t285 = (v7552 * v7512)
  t286 = (v7559 ^ v7492)
  t287 = (v7572 ^ v7570)
  t288 = (v7574 * v7570)
  t289 = (v7585 >> 0x3c)
  t290 = (v7594 >> 0x20)
  t291 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t292 = (v7610 ^ v7563)
  t293 = (v7612 | v7505)
  t294 = (v7603 ^ v7581)
  t295 = (v7626 * v7570)
  t296 = (v7633 ^ v7492)
  t297 = (v7644 ^ v7637)
  t298 = (v7162 * v7421)
  t299 = (v7681 - v7653)
  t300 = (v7646 | v7619)
  t301 = concat(0x0, ((v7700 == 1) ? 0x1 : 0x0))
  t302 = (v7221 ^ v7726)
  t303 = (v7728 * v7726)
  t304 = (v7739 >> 0x3c)
  t305 = (v7748 >> 0x20)
  t306 = (v7750 >> (zext<64>(extract<7:0>(v7741)) & 0x3f))
  t307 = (v7757 ^ v7735)
  t308 = (v7764 * v7726)
  t309 = (v7771 ^ v7492)
  t310 = (v7801 - v7793)
  t311 = (v7811 + v7803)
  t312 = (v8096 - v7893)
  t313 = (v8312 - v7893)
  t314 = (v8339 ^ v8335)
  t315 = (v8341 * v8335)
  t316 = (v8352 >> 0x3c)
  t317 = (v8361 >> 0x20)
  t318 = (v8363 >> (zext<64>(extract<7:0>(v8354)) & 0x3f))
  t319 = (v8377 + v8327)
  t320 = (v8370 ^ v8348)
  t321 = (v8387 * v8335)
  t322 = (v8400 ^ v8398)
  t323 = (v8402 * v8398)
  t324 = (v8413 >> 0x3c)
  t325 = (v8422 >> 0x20)
  t326 = (v8424 >> (zext<64>(extract<7:0>(v8415)) & 0x3f))
  t327 = (v8431 ^ v8409)
  t328 = (v8438 * v8398)
  t329 = (v8445 ^ v8394)
  t330 = (v8456 ^ v8449)
  t331 = (v8467 ^ v8465)
  t332 = (v8469 * v8465)
  t333 = (v8480 >> 0x3c)
  t334 = (v8489 >> 0x20)
  t335 = (v8491 >> (zext<64>(extract<7:0>(v8482)) & 0x3f))
  t336 = (v8498 ^ v8476)
  t337 = (v8505 * v8465)
  t338 = (v8512 ^ v8394)
  t339 = (v8525 ^ v8523)
  t340 = (v8527 * v8523)
  t341 = (v8538 >> 0x3c)
  t342 = (v8547 >> 0x20)
  t343 = (v8549 >> (zext<64>(extract<7:0>(v8540)) & 0x3f))
  t344 = (v8563 ^ v8516)
  t345 = (v8565 | v8458)
  t346 = (v8556 ^ v8534)
  t347 = (v8579 * v8523)
  t348 = (v8586 ^ v8394)
  t349 = (v8597 ^ v8590)
  t350 = (v8633 - v8625)
  t351 = (v8599 | v8572)
  t352 = concat(0x0, ((v8672 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v8676)
  t354 = (v8691 - v8337)
  t355 = concat(extract<63:8>(v8572), 0x1)
  t356 = concat(extract<63:8>(v8572), 0x73)
  t357 = (v8726 + v8337)
  t358 = (v8337 ^ v8738)
  t359 = (v8740 * v8738)
  t360 = (v8751 >> 0x3c)
  t361 = (v8760 >> 0x20)
  t362 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
  t363 = (v8769 ^ v8747)
  t364 = (v8776 * v8738)
  t365 = (v8783 ^ v6623)
  t366 = (v8794 - v7893)
  t367 = (v8828 + v8820)
  t368 = (v8625 + v7195)
  t369 = (v8854 + v8846)
  t370 = (v8941 * v8901)
  t371 = (v8889 ^ v8947)
  t372 = (v8956 - v8943)
  t373 = (v8901 - v8943)
  t374 = (v9033 ^ v8947)
  t375 = (v9050 - v9043)
  t376 = (v9069 * v9052)
  t377 = (v9076 + v9043)
  t378 = (v9041 - v9097)
  t379 = concat(extract<63:8>(v9043), 0x1)
  t380 = concat(extract<63:8>(v9080), 0x1)
  t381 = (v9196 + v9097)
  t382 = (v9221 - v9228)
  t383 = (v9230 - v9238)
  t384 = (v9248 + v9240)
  t385 = (v8787 - v9238)
  t386 = (v9278 + v9270)
  t387 = (v9238 + v9228)
  t388 = (v9304 + v9296)
  t389 = (v9337 + v7775)
  t390 = (v9228 + v9351)
  t391 = (v9361 + v9353)
  t392 = (v9390 * v9392)
  t393 = (v9398 + v9394)
  t394 = (v9429 + v9421)
  t395 = (v9451 + v9443)
  t396 = (v9392 * v9465)
  t397 = (v9471 + v9465)
  t398 = (v9467 + v9351)
  t399 = (v9531 + v9523)
  t400 = (v9533 + v8868)
  t401 = (v9767 * v9765)
  t402 = (v9773 >> 0x20)
  t403 = (v9782 >> 0x3c)
  t404 = (v9775 >> (zext<64>(extract<7:0>(v9784)) & 0x3f))
  t405 = (v9791 ^ v9769)
  t406 = (v9802 * v9765)
  t407 = (v9809 ^ v9759)
  t408 = (v9846 * v9813)
  t409 = -(v9848)
  t410 = (v9864 * v9813)
  t411 = -(v9866)
  t412 = (v9763 * v9813)
  t413 = -(v9899)
  t414 = (v9911 * v9813)
  t415 = (v9917 ^ v9759)
  t416 = (v9919 ^ v9913)
  t417 = (v9798 * v9813)
  t418 = (v9937 - v9933)
  t419 = extract<63:56>(v2059)
  t420 = extract<55:48>(v2059)
  t421 = extract<47:40>(v2059)
  t422 = extract<39:32>(v2059)
  t423 = extract<31:24>(v2059)
  t424 = extract<23:16>(v2059)
  t425 = extract<15:8>(v2059)
  t426 = extract<63:56>(v2050)
  t427 = extract<55:48>(v2050)
  t428 = extract<47:40>(v2050)
  t429 = extract<39:32>(v2050)
  t430 = extract<31:24>(v2050)
  t431 = extract<23:16>(v2050)
  t432 = extract<15:8>(v2050)
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2048)
  t441 = extract<55:48>(v2048)
  t442 = extract<47:40>(v2048)
  t443 = extract<39:32>(v2048)
  t444 = extract<31:24>(v2048)
  t445 = extract<23:16>(v2048)
  t446 = extract<15:8>(v2048)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2055)
  t455 = extract<55:48>(v2055)
  t456 = extract<47:40>(v2055)
  t457 = extract<39:32>(v2055)
  t458 = extract<31:24>(v2055)
  t459 = extract<23:16>(v2055)
  t460 = extract<15:8>(v2055)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2051)
  t469 = extract<55:48>(v2051)
  t470 = extract<47:40>(v2051)
  t471 = extract<39:32>(v2051)
  t472 = extract<31:24>(v2051)
  t473 = extract<23:16>(v2051)
  t474 = extract<15:8>(v2051)
  t475 = extract<63:56>(v2247)
  t476 = extract<55:48>(v2247)
  t477 = extract<47:40>(v2247)
  t478 = extract<39:32>(v2247)
  t479 = extract<31:24>(v2247)
  t480 = extract<23:16>(v2247)
  t481 = extract<15:8>(v2247)
  t482 = extract<63:56>(v2058)
  t483 = extract<55:48>(v2058)
  t484 = extract<47:40>(v2058)
  t485 = extract<39:32>(v2058)
  t486 = extract<31:24>(v2058)
  t487 = extract<23:16>(v2058)
  t488 = extract<15:8>(v2058)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2057)
  t497 = extract<55:48>(v2057)
  t498 = extract<47:40>(v2057)
  t499 = extract<39:32>(v2057)
  t500 = extract<31:24>(v2057)
  t501 = extract<23:16>(v2057)
  t502 = extract<15:8>(v2057)
  t503 = extract<63:56>(v3261)
  t504 = extract<55:48>(v3261)
  t505 = extract<47:40>(v3261)
  t506 = extract<39:32>(v3261)
  t507 = extract<31:24>(v3261)
  t508 = extract<23:16>(v3261)
  t509 = extract<15:8>(v3261)
  t510 = extract<63:56>(v3294)
  t511 = extract<55:48>(v3294)
  t512 = extract<47:40>(v3294)
  t513 = extract<39:32>(v3294)
  t514 = extract<31:24>(v3294)
  t515 = extract<23:16>(v3294)
  t516 = extract<15:8>(v3294)
  t517 = extract<63:56>(v3307)
  t518 = extract<55:48>(v3307)
  t519 = extract<47:40>(v3307)
  t520 = extract<39:32>(v3307)
  t521 = extract<31:24>(v3307)
  t522 = extract<23:16>(v3307)
  t523 = extract<15:8>(v3307)
  t524 = extract<63:56>(v3320)
  t525 = extract<55:48>(v3320)
  t526 = extract<47:40>(v3320)
  t527 = extract<39:32>(v3320)
  t528 = extract<31:24>(v3320)
  t529 = extract<23:16>(v3320)
  t530 = extract<15:8>(v3320)
  t531 = extract<63:56>(v3335)
  t532 = extract<55:48>(v3335)
  t533 = extract<47:40>(v3335)
  t534 = extract<39:32>(v3335)
  t535 = extract<31:24>(v3335)
  t536 = extract<23:16>(v3335)
  t537 = extract<15:8>(v3335)
  t538 = (v3963 - v3970)
  t539 = (extract<31:0>(v3982) & extract<31:0>(v3899))
  t540 = extract<63:56>(v3985)
  t541 = extract<55:48>(v3985)
  t542 = extract<47:40>(v3985)
  t543 = extract<39:32>(v3985)
  t544 = extract<31:24>(v3984)
  t545 = extract<23:16>(v3984)
  t546 = extract<15:8>(v3984)
  t547 = extract<63:56>(v5124)
  t548 = extract<55:48>(v5124)
  t549 = extract<47:40>(v5124)
  t550 = extract<39:32>(v5124)
  t551 = extract<31:24>(v5124)
  t552 = extract<23:16>(v5124)
  t553 = extract<15:8>(v5124)
  t554 = extract<63:56>(v5182)
  t555 = extract<55:48>(v5182)
  t556 = extract<47:40>(v5182)
  t557 = extract<39:32>(v5182)
  t558 = extract<31:24>(v5182)
  t559 = extract<23:16>(v5182)
  t560 = extract<15:8>(v5182)
  t561 = extract<63:56>(v5215)
  t562 = extract<55:48>(v5215)
  t563 = extract<47:40>(v5215)
  t564 = extract<39:32>(v5215)
  t565 = extract<31:24>(v5215)
  t566 = extract<23:16>(v5215)
  t567 = extract<15:8>(v5215)
  t568 = extract<63:56>(v5526)
  t569 = extract<55:48>(v5526)
  t570 = extract<47:40>(v5526)
  t571 = extract<39:32>(v5526)
  t572 = extract<31:24>(v5526)
  t573 = extract<23:16>(v5526)
  t574 = extract<15:8>(v5526)
  t575 = extract<63:56>(v5664)
  t576 = extract<55:48>(v5664)
  t577 = extract<47:40>(v5664)
  t578 = extract<39:32>(v5664)
  t579 = extract<31:24>(v5664)
  t580 = extract<23:16>(v5664)
  t581 = extract<15:8>(v5664)
  t582 = extract<63:56>(v5835)
  t583 = extract<55:48>(v5835)
  t584 = extract<47:40>(v5835)
  t585 = extract<39:32>(v5835)
  t586 = extract<31:24>(v5835)
  t587 = extract<23:16>(v5835)
  t588 = extract<15:8>(v5835)
  t589 = extract<63:56>(v5912)
  t590 = extract<55:48>(v5912)
  t591 = extract<47:40>(v5912)
  t592 = extract<39:32>(v5912)
  t593 = extract<31:24>(v5912)
  t594 = extract<23:16>(v5912)
  t595 = extract<15:8>(v5912)
  t596 = extract<63:56>(v6063)
  t597 = extract<55:48>(v6063)
  t598 = extract<47:40>(v6063)
  t599 = extract<39:32>(v6063)
  t600 = extract<31:24>(v6063)
  t601 = extract<23:16>(v6063)
  t602 = extract<15:8>(v6063)
  t603 = extract<63:56>(v6300)
  t604 = extract<55:48>(v6300)
  t605 = extract<47:40>(v6300)
  t606 = extract<39:32>(v6300)
  t607 = extract<31:24>(v6300)
  t608 = extract<23:16>(v6300)
  t609 = extract<15:8>(v6300)
  t610 = extract<63:56>(v6623)
  t611 = extract<55:48>(v6623)
  t612 = extract<47:40>(v6623)
  t613 = extract<39:32>(v6623)
  t614 = extract<31:24>(v6623)
  t615 = extract<23:16>(v6623)
  t616 = extract<15:8>(v6623)
  t617 = (v6788 - v6795)
  t618 = (extract<31:0>(v6807) & extract<31:0>(v6735))
  t619 = extract<63:56>(v6810)
  t620 = extract<55:48>(v6810)
  t621 = extract<47:40>(v6810)
  t622 = extract<39:32>(v6810)
  t623 = extract<31:24>(v6809)
  t624 = extract<23:16>(v6809)
  t625 = extract<15:8>(v6809)
  t626 = extract<63:56>(v6879)
  t627 = extract<55:48>(v6879)
  t628 = extract<47:40>(v6879)
  t629 = extract<39:32>(v6879)
  t630 = extract<31:24>(v6879)
  t631 = extract<23:16>(v6879)
  t632 = extract<15:8>(v6879)
  t633 = extract<63:56>(v7142)
  t634 = extract<55:48>(v7142)
  t635 = extract<47:40>(v7142)
  t636 = extract<39:32>(v7142)
  t637 = extract<31:24>(v7142)
  t638 = extract<23:16>(v7142)
  t639 = extract<15:8>(v7142)
  t640 = extract<63:56>(v7195)
  t641 = extract<55:48>(v7195)
  t642 = extract<47:40>(v7195)
  t643 = extract<39:32>(v7195)
  t644 = extract<31:24>(v7195)
  t645 = extract<23:16>(v7195)
  t646 = extract<15:8>(v7195)
  t647 = extract<63:56>(v7208)
  t648 = extract<55:48>(v7208)
  t649 = extract<47:40>(v7208)
  t650 = extract<39:32>(v7208)
  t651 = extract<31:24>(v7208)
  t652 = extract<23:16>(v7208)
  t653 = extract<15:8>(v7208)
  t654 = extract<63:56>(v7223)
  t655 = extract<55:48>(v7223)
  t656 = extract<47:40>(v7223)
  t657 = extract<39:32>(v7223)
  t658 = extract<31:24>(v7223)
  t659 = extract<23:16>(v7223)
  t660 = extract<15:8>(v7223)
  t661 = extract<63:56>(v7236)
  t662 = extract<55:48>(v7236)
  t663 = extract<47:40>(v7236)
  t664 = extract<39:32>(v7236)
  t665 = extract<31:24>(v7236)
  t666 = extract<23:16>(v7236)
  t667 = extract<15:8>(v7236)
  t668 = extract<63:56>(v7249)
  t669 = extract<55:48>(v7249)
  t670 = extract<47:40>(v7249)
  t671 = extract<39:32>(v7249)
  t672 = extract<31:24>(v7249)
  t673 = extract<23:16>(v7249)
  t674 = extract<15:8>(v7249)
  t675 = (v7345 - v7352)
  t676 = (extract<31:0>(v7371) & extract<31:0>(v7279))
  t677 = extract<63:56>(v7414)
  t678 = extract<55:48>(v7414)
  t679 = extract<47:40>(v7414)
  t680 = extract<39:32>(v7414)
  t681 = extract<31:24>(v7413)
  t682 = extract<23:16>(v7413)
  t683 = extract<15:8>(v7413)
  t684 = extract<63:56>(v7775)
  t685 = extract<55:48>(v7775)
  t686 = extract<47:40>(v7775)
  t687 = extract<39:32>(v7775)
  t688 = extract<31:24>(v7775)
  t689 = extract<23:16>(v7775)
  t690 = extract<15:8>(v7775)
  t691 = (extract<31:0>(v8674) | v6809)
  t692 = extract<63:56>(v8868)
  t693 = extract<55:48>(v8868)
  t694 = extract<47:40>(v8868)
  t695 = extract<39:32>(v8868)
  t696 = extract<31:24>(v8868)
  t697 = extract<23:16>(v8868)
  t698 = extract<15:8>(v8868)
  t699 = extract<63:56>(v8730)
  t700 = extract<55:48>(v8730)
  t701 = extract<47:40>(v8730)
  t702 = extract<39:32>(v8730)
  t703 = extract<31:24>(v8730)
  t704 = extract<23:16>(v8730)
  t705 = extract<15:8>(v8730)
  t706 = extract<63:56>(v9014)
  t707 = extract<55:48>(v9014)
  t708 = extract<47:40>(v9014)
  t709 = extract<39:32>(v9014)
  t710 = extract<31:24>(v9014)
  t711 = extract<23:16>(v9014)
  t712 = extract<15:8>(v9014)
  t713 = extract<63:56>(v9080)
  t714 = extract<55:48>(v9080)
  t715 = extract<47:40>(v9080)
  t716 = extract<39:32>(v9080)
  t717 = extract<31:24>(v9080)
  t718 = extract<23:16>(v9080)
  t719 = extract<15:8>(v9080)
  t720 = extract<63:56>(v9200)
  t721 = extract<55:48>(v9200)
  t722 = extract<47:40>(v9200)
  t723 = extract<39:32>(v9200)
  t724 = extract<31:24>(v9200)
  t725 = extract<23:16>(v9200)
  t726 = extract<15:8>(v9200)
  t727 = extract<63:56>(v9318)
  t728 = extract<55:48>(v9318)
  t729 = extract<47:40>(v9318)
  t730 = extract<39:32>(v9318)
  t731 = extract<31:24>(v9318)
  t732 = extract<23:16>(v9318)
  t733 = extract<15:8>(v9318)
  t734 = extract<63:56>(v9371)
  t735 = extract<55:48>(v9371)
  t736 = extract<47:40>(v9371)
  t737 = extract<39:32>(v9371)
  t738 = extract<31:24>(v9371)
  t739 = extract<23:16>(v9371)
  t740 = extract<15:8>(v9371)
  t741 = extract<63:56>(v9599)
  t742 = extract<55:48>(v9599)
  t743 = extract<47:40>(v9599)
  t744 = extract<39:32>(v9599)
  t745 = extract<31:24>(v9599)
  t746 = extract<23:16>(v9599)
  t747 = extract<15:8>(v9599)
  t748 = extract<63:56>(v9603)
  t749 = extract<55:48>(v9603)
  t750 = extract<47:40>(v9603)
  t751 = extract<39:32>(v9603)
  t752 = extract<31:24>(v9603)
  t753 = extract<23:16>(v9603)
  t754 = extract<15:8>(v9603)
  t755 = extract<63:56>(v9623)
  t756 = extract<55:48>(v9623)
  t757 = extract<47:40>(v9623)
  t758 = extract<39:32>(v9623)
  t759 = extract<31:24>(v9623)
  t760 = extract<23:16>(v9623)
  t761 = extract<15:8>(v9623)
  t762 = extract<63:56>(v9619)
  t763 = extract<55:48>(v9619)
  t764 = extract<47:40>(v9619)
  t765 = extract<39:32>(v9619)
  t766 = extract<31:24>(v9619)
  t767 = extract<23:16>(v9619)
  t768 = extract<15:8>(v9619)
  t769 = extract<63:56>(v9577)
  t770 = extract<55:48>(v9577)
  t771 = extract<47:40>(v9577)
  t772 = extract<39:32>(v9577)
  t773 = extract<31:24>(v9577)
  t774 = extract<23:16>(v9577)
  t775 = extract<15:8>(v9577)
  t776 = extract<63:56>(v9633)
  t777 = extract<55:48>(v9633)
  t778 = extract<47:40>(v9633)
  t779 = extract<39:32>(v9633)
  t780 = extract<31:24>(v9633)
  t781 = extract<23:16>(v9633)
  t782 = extract<15:8>(v9633)
  t783 = extract<63:56>(v9611)
  t784 = extract<55:48>(v9611)
  t785 = extract<47:40>(v9611)
  t786 = extract<39:32>(v9611)
  t787 = extract<31:24>(v9611)
  t788 = extract<23:16>(v9611)
  t789 = extract<15:8>(v9611)
  t790 = extract<63:56>(v9761)
  t791 = extract<55:48>(v9761)
  t792 = extract<47:40>(v9761)
  t793 = extract<39:32>(v9761)
  t794 = extract<31:24>(v9761)
  t795 = extract<23:16>(v9761)
  t796 = extract<15:8>(v9761)
  t797 = extract<63:56>(v9882)
  t798 = extract<55:48>(v9882)
  t799 = extract<47:40>(v9882)
  t800 = extract<39:32>(v9882)
  t801 = extract<31:24>(v9882)
  t802 = extract<23:16>(v9882)
  t803 = extract<15:8>(v9882)
  t804 = extract<63:56>(v9933)
  t805 = extract<55:48>(v9933)
  t806 = extract<47:40>(v9933)
  t807 = extract<39:32>(v9933)
  t808 = extract<31:24>(v9933)
  t809 = extract<23:16>(v9933)
  t810 = extract<15:8>(v9933)
  t811 = extract<7:0>(v9950)
  t812 = (0x2 * extract<7:0>(v9950))
  t813 = (0x3 * extract<7:0>(v9950))
  t814 = (0x4 * extract<7:0>(v9950))
  t815 = (0x5 * extract<7:0>(v9950))
  t816 = (0x6 * extract<7:0>(v9950))
  t817 = (0x7 * extract<7:0>(v9950))
  t818 = (0x8 * extract<7:0>(v9950))
  t819 = (0x9 * extract<7:0>(v9950))
  t820 = (0xa * extract<7:0>(v9950))
  t821 = (0xb * extract<7:0>(v9950))
  t822 = (0xc * extract<7:0>(v9950))
  t823 = (0xd * extract<7:0>(v9950))
  t824 = (0xe * extract<7:0>(v9950))
  t825 = (0xf * extract<7:0>(v9950))
  t826 = (0x10 * extract<7:0>(v9950))
  t827 = (0x11 * extract<7:0>(v9950))
  t828 = (0x12 * extract<7:0>(v9950))
  t829 = (0x13 * extract<7:0>(v9950))
  t830 = (0x14 * extract<7:0>(v9950))
  t831 = (0x15 * extract<7:0>(v9950))
  t832 = (0x16 * extract<7:0>(v9950))
  t833 = (0x17 * extract<7:0>(v9950))
  t834 = (0x18 * extract<7:0>(v9950))
  t835 = (0x19 * extract<7:0>(v9950))
  t836 = (0x1a * extract<7:0>(v9950))
  t837 = (0x1b * extract<7:0>(v9950))
  t838 = (0x1c * extract<7:0>(v9950))
  t839 = (0x1d * extract<7:0>(v9950))
  t840 = (0x1e * extract<7:0>(v9950))
  t841 = (0x1f * extract<7:0>(v9950))
  t842 = (0x20 * extract<7:0>(v9950))
  t843 = (0x21 * extract<7:0>(v9950))
  t844 = (0x22 * extract<7:0>(v9950))
  t845 = (0x23 * extract<7:0>(v9950))
  t846 = (0x24 * extract<7:0>(v9950))
  t847 = (0x25 * extract<7:0>(v9950))
  t848 = (0x26 * extract<7:0>(v9950))
  t849 = (0x27 * extract<7:0>(v9950))
  t850 = (0x28 * extract<7:0>(v9950))
  t851 = (0x29 * extract<7:0>(v9950))
  t852 = (0x2a * extract<7:0>(v9950))
  t853 = (0x2b * extract<7:0>(v9950))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812141f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18054b48d: mov rbp, rsp
    rbp = v2770;

    // 0x18054b497: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x18054b49c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18054b4a8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18054b4ca: mov r9, rax
    r9 = v2818;

    // 0x18054b4cd: xor r9, r8
    r9 = v2820;

    // 0x18054b4d4: mov rcx, r9
    rcx = v2831;

    // 0x18054b4db: mov rdx, r9
    rdx = v2831;

    // 0x18054b503: mov r10, rax
    r10 = v2818;

    // 0x18054b506: xor r10, r9
    r10 = v2881;

    // 0x18054b50d: mov rcx, r10
    rcx = v2892;

    // 0x18054b514: mov r8, r10
    r8 = v2892;

    // 0x18054b532: mov r10, rax
    r10 = v2818;

    // 0x18054b539: xor r10, r11
    r10 = v2939;

    // 0x18054b540: mov rcx, r10
    rcx = v2961;

    // 0x18054b547: mov rbx, r10
    rbx = v2961;

    // 0x18054b585: or rcx, r14
    rcx = v2992;

    // 0x18054b595: mov r11, rax
    r11 = v2818;

    // 0x18054b598: xor r11, r8
    r11 = v3054;

    // 0x18054b59f: mov rcx, r11
    rcx = v3065;

    // 0x18054b5a6: mov r14, r11
    r14 = v3065;

    // 0x18054b5d1: imul r10, rcx
    r10 = v3010;

    // 0x18054b5d5: mov r14, rcx
    r14 = v3126;

    // 0x18054b5fc: imul rdi, r8
    rdi = v3176;

    // 0x18054b61a: mov rax, r13
    rax = v2807;

    // 0x18054b635: xor r10, qword ptr [r12 + 0x120]
    r10 = t1;

    // 0x18054b644: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18054b64c: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x18054b651: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18054b65d: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18054b669: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18054b678: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x18054b680: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18054b6a9: mov rbx, r10
    rbx = v3333;

    // 0x18054b6c4: imul r10, r14
    r10 = v3383;

    // 0x18054b6d4: mov r13, rbx
    r13 = v3363;

    // 0x18054b6e1: imul rdi, r8
    rdi = v3416;

    // 0x18054b73e: imul r9, r14
    r9 = v3546;

    // 0x18054b74b: imul rsi, r8
    rsi = v3566;

    // 0x18054b759: mov r10, r11
    r10 = v3292;

    // 0x18054b75c: xor r10, rdi
    r10 = t2;

    // 0x18054b75f: imul r10, rdi
    r10 = t3;

    // 0x18054b763: mov rcx, r10
    rcx = v3605;

    // 0x18054b766: shr rcx, 0x3c
    rcx = t4;

    // 0x18054b76a: mov r9, r10
    r9 = v3605;

    // 0x18054b76d: shr r9, 0x20
    r9 = t5;

    // 0x18054b771: shr r9, cl
    r9 = t6;

    // 0x18054b777: xor r9, r10
    r9 = t7;

    // 0x18054b77a: imul r9, rdi
    r9 = t8;

    // 0x18054b788: mov r10, r11
    r10 = v3292;

    // 0x18054b78b: xor r10, rsi
    r10 = t9;

    // 0x18054b78e: imul r10, rsi
    r10 = t10;

    // 0x18054b792: mov rcx, r10
    rcx = v3664;

    // 0x18054b795: shr rcx, 0x3c
    rcx = t11;

    // 0x18054b799: mov rdi, r10
    rdi = v3664;

    // 0x18054b79c: shr rdi, 0x20
    rdi = t12;

    // 0x18054b7a0: shr rdi, cl
    rdi = t13;

    // 0x18054b7a3: xor rdi, r10
    rdi = t14;

    // 0x18054b7a6: imul rdi, rsi
    rdi = t15;

    // 0x18054b7aa: xor r9, rdi
    r9 = t16;

    // 0x18054b7b7: add rsi, r9
    rsi = t17;

    // 0x18054b7c4: mov r14, r11
    r14 = v3292;

    // 0x18054b7c7: xor r14, r10
    r14 = t18;

    // 0x18054b7ca: imul r14, r10
    r14 = t19;

    // 0x18054b7ce: mov rcx, r14
    rcx = v3732;

    // 0x18054b7d1: shr rcx, 0x3c
    rcx = t20;

    // 0x18054b7d5: mov r9, r14
    r9 = v3732;

    // 0x18054b7d8: shr r9, 0x20
    r9 = t21;

    // 0x18054b7dc: shr r9, cl
    r9 = t22;

    // 0x18054b7df: xor r9, r14
    r9 = t23;

    // 0x18054b7e2: imul r9, r10
    r9 = t24;

    // 0x18054b7e6: xor r9, rdi
    r9 = t25;

    // 0x18054b7f3: mov r14, r11
    r14 = v3292;

    // 0x18054b7f6: xor r14, r10
    r14 = t26;

    // 0x18054b7f9: imul r14, r10
    r14 = t27;

    // 0x18054b7fd: mov rcx, r14
    rcx = v3790;

    // 0x18054b800: shr rcx, 0x3c
    rcx = t28;

    // 0x18054b804: mov r15, r14
    r15 = v3790;

    // 0x18054b807: shr r15, 0x20
    r15 = t29;

    // 0x18054b80b: shr r15, cl
    r15 = t30;

    // 0x18054b818: xor rcx, r9
    rcx = t31;

    // 0x18054b81b: xor r15, r14
    r15 = t32;

    // 0x18054b81e: imul r15, r10
    r15 = t33;

    // 0x18054b822: xor r15, rdi
    r15 = t34;

    // 0x18054b82f: xor r10, r15
    r10 = t35;

    // 0x18054b832: mov r13, rax
    r13 = v3225;

    // 0x18054b847: or r10, rcx
    r10 = t36;

    // 0x18054b84a: sete r9b
    r9 = t37;

    // 0x18054b858: mov r15, r11
    r15 = v3292;

    // 0x18054b85b: xor r15, r10
    r15 = t38;

    // 0x18054b85e: imul r15, r10
    r15 = t39;

    // 0x18054b862: mov rcx, r15
    rcx = v3912;

    // 0x18054b865: shr rcx, 0x3c
    rcx = t40;

    // 0x18054b86d: mov r12, r15
    r12 = v3912;

    // 0x18054b870: shr r12, 0x20
    r12 = t41;

    // 0x18054b874: shr r12, cl
    r12 = t42;

    // 0x18054b877: xor r12, r15
    r12 = t43;

    // 0x18054b87a: imul r12, r10
    r12 = t44;

    // 0x18054b87e: xor r12, rdi
    r12 = t45;

    // 0x18054b893: sete al
    rax = t46;

    // 0x18054b896: and eax, r9d
    rax = t47;

    // 0x18054b8aa: mov r10, qword ptr [rbp - 8]
    r10 = v2818;

    // 0x18054b8ae: xor r10, rdi
    r10 = v4003;

    // 0x18054b8b5: mov rcx, r10
    rcx = v4014;

    // 0x18054b8bc: mov r9, r10
    r9 = v4014;

    // 0x18054b8d4: imul rsi, rax
    rsi = t48;

    // 0x18054b8d8: mov rax, r9
    rax = v4054;

    // 0x18054b8db: sub rax, rsi
    rax = t49;

    // 0x18054b8e8: add rdx, rax
    rdx = t50;

    // 0x18054b8eb: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4088;

    // 0x18054b8fa: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x18054b8fe: mov r9, r10
    r9 = v4102;

    // 0x18054b901: xor r9, rdi
    r9 = v4100;

    // 0x18054b908: mov rcx, r9
    rcx = v4113;

    // 0x18054b90f: mov rax, r9
    rax = v4113;

    // 0x18054b919: add rdx, rsi
    rdx = t51;

    // 0x18054b92d: mov rdi, r10
    rdi = v4102;

    // 0x18054b930: mov r9, r10
    r9 = v4102;

    // 0x18054b933: xor rdi, rsi
    rdi = v4161;

    // 0x18054b93a: mov rcx, rdi
    rcx = v4174;

    // 0x18054b941: mov r10, rdi
    r10 = v4174;

    // 0x18054b96c: mov rsi, r9
    rsi = v4165;

    // 0x18054b96f: mov r15, r9
    r15 = v4165;

    // 0x18054b972: xor rsi, rax
    rsi = v4230;

    // 0x18054b979: mov rcx, rsi
    rcx = v4243;

    // 0x18054b980: mov r9, rsi
    r9 = v4243;

    // 0x18054b9b5: sub rsi, rdx
    rsi = t52;

    // 0x18054b9b8: imul rsi, rcx
    rsi = v4321;

    // 0x18054b9cc: mov r9, r15
    r9 = v4234;

    // 0x18054b9cf: xor r9, rdi
    r9 = v4342;

    // 0x18054b9d6: mov rcx, r9
    rcx = v4353;

    // 0x18054b9dd: mov r12, r9
    r12 = v4353;

    // 0x18054ba06: mov r9, rcx
    r9 = v4424;

    // 0x18054ba13: mov rdi, r15
    rdi = v4234;

    // 0x18054ba16: xor rdi, rax
    rdi = v4428;

    // 0x18054ba1d: mov rcx, rdi
    rcx = v4439;

    // 0x18054ba24: mov r13, rdi
    r13 = v4439;

    // 0x18054ba43: mov rax, r13
    rax = v4499;

    // 0x18054ba46: sub rax, rdx
    rax = t53;

    // 0x18054ba49: sub rax, rsi
    rax = t54;

    // 0x18054ba56: add r8, rax
    r8 = t55;

    // 0x18054ba69: mov r10, qword ptr [rbp - 0x38]
    r10 = v3225;

    // 0x18054ba81: mov r9, r11
    r9 = v3292;

    // 0x18054ba84: xor r9, rax
    r9 = t56;

    // 0x18054ba87: imul r9, rax
    r9 = t57;

    // 0x18054ba8b: mov rcx, r9
    rcx = v4581;

    // 0x18054ba8e: shr rcx, 0x3c
    rcx = t58;

    // 0x18054ba92: mov rdi, r9
    rdi = v4581;

    // 0x18054ba95: shr rdi, 0x20
    rdi = t59;

    // 0x18054ba99: shr rdi, cl
    rdi = t60;

    // 0x18054baaa: lea r15, [rsi + r8]
    r15 = v4329;

    // 0x18054bab8: sub rbx, r15
    rbx = t61;

    // 0x18054babb: sub rbx, rdx
    rbx = t62;

    // 0x18054babe: xor rdi, r9
    rdi = t63;

    // 0x18054bac1: imul rdi, rax
    rdi = t64;

    // 0x18054bacf: mov r14, r11
    r14 = v3292;

    // 0x18054bad2: xor r14, r9
    r14 = t65;

    // 0x18054bad5: imul r14, r9
    r14 = t66;

    // 0x18054bad9: mov rcx, r14
    rcx = v4658;

    // 0x18054badc: shr rcx, 0x3c
    rcx = t67;

    // 0x18054bae0: mov rax, r14
    rax = v4658;

    // 0x18054bae3: shr rax, 0x20
    rax = t68;

    // 0x18054bae7: shr rax, cl
    rax = t69;

    // 0x18054baea: xor rax, r14
    rax = t70;

    // 0x18054baed: imul rax, r9
    rax = t71;

    // 0x18054baf1: xor rdi, rax
    rdi = t72;

    // 0x18054bafe: mov r14, r11
    r14 = v3292;

    // 0x18054bb01: xor r14, r9
    r14 = t73;

    // 0x18054bb04: imul r14, r9
    r14 = t74;

    // 0x18054bb08: mov rcx, r14
    rcx = v4716;

    // 0x18054bb0b: shr rcx, 0x3c
    rcx = t75;

    // 0x18054bb0f: mov r12, r14
    r12 = v4716;

    // 0x18054bb12: shr r12, 0x20
    r12 = t76;

    // 0x18054bb16: shr r12, cl
    r12 = t77;

    // 0x18054bb23: xor rcx, rdi
    rcx = t78;

    // 0x18054bb26: xor r12, r14
    r12 = t79;

    // 0x18054bb29: imul r12, r9
    r12 = t80;

    // 0x18054bb2d: xor r12, rax
    r12 = t81;

    // 0x18054bb3a: xor rdi, r12
    rdi = t82;

    // 0x18054bb3d: or rdi, rcx
    rdi = t83;

    // 0x18054bb4a: mov r14, r11
    r14 = v3292;

    // 0x18054bb4d: xor r14, r9
    r14 = t84;

    // 0x18054bb50: imul r14, r9
    r14 = t85;

    // 0x18054bb54: mov rcx, r14
    rcx = v4799;

    // 0x18054bb57: shr rcx, 0x3c
    rcx = t86;

    // 0x18054bb5b: mov r12, r14
    r12 = v4799;

    // 0x18054bb5e: shr r12, 0x20
    r12 = t87;

    // 0x18054bb62: shr r12, cl
    r12 = t88;

    // 0x18054bb65: xor r12, r14
    r12 = t89;

    // 0x18054bb68: imul r12, r9
    r12 = t90;

    // 0x18054bb6c: xor r12, rax
    r12 = t91;

    // 0x18054bb79: xor rcx, r12
    rcx = t92;

    // 0x18054bb7f: mov r14, qword ptr [rbp - 0x28]
    r14 = v4557;

    // 0x18054bb8e: mov r10, r9
    r10 = v4866;

    // 0x18054bb94: or rcx, rdi
    rcx = t93;

    // 0x18054bb97: sete r9b
    r9 = t94;

    // 0x18054bba8: xor r11, rdi
    r11 = t95;

    // 0x18054bbab: imul r11, rdi
    r11 = t96;

    // 0x18054bbaf: mov rcx, r11
    rcx = v4906;

    // 0x18054bbb2: shr rcx, 0x3c
    rcx = t97;

    // 0x18054bbb6: mov r9, r11
    r9 = v4906;

    // 0x18054bbb9: shr r9, 0x20
    r9 = t98;

    // 0x18054bbbd: shr r9, cl
    r9 = t99;

    // 0x18054bbc0: xor r9, r11
    r9 = t100;

    // 0x18054bbc3: imul r9, rdi
    r9 = t101;

    // 0x18054bbc7: xor r9, rax
    r9 = t102;

    // 0x18054bbca: sub r9, rdx
    r9 = t103;

    // 0x18054bbcd: sub r9, rsi
    r9 = t104;

    // 0x18054bbd0: sub r9, r8
    r9 = v4961;

    // 0x18054bbd3: sub r9, rbx
    r9 = v4969;

    // 0x18054bbe0: add rax, r9
    rax = t105;

    // 0x18054bbe3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3279;

    // 0x18054bbe7: add rdx, rcx
    rdx = t106;

    // 0x18054bbea: add rdx, r15
    rdx = t107;

    // 0x18054bbed: add rdx, rbx
    rdx = v5005;

    // 0x18054bbf4: mov r8, r14
    r8 = v4890;

    // 0x18054bbf7: add rdx, rax
    rdx = v5013;

    // 0x18054bbfa: mov rax, qword ptr [rbp - 8]
    rax = v4054;

    // 0x18054bc15: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4301;

    // 0x18054bc19: imul rsi, rcx
    rsi = v5058;

    // 0x18054bc45: lea r9, [rax + rdx]
    r9 = t108;

    // 0x18054bc49: add r9, 0x3101a
    r9 = t109;

    // 0x18054bc54: mov rdx, rax
    rdx = v5120;

    // 0x18054bc57: mov r15, qword ptr [rbp - 0x18]
    r15 = v4470;

    // 0x18054bc6d: mov r12, qword ptr [rbp - 0x98]
    r12 = v3985;

    // 0x18054bc74: imul rbx, r12
    rbx = t110;

    // 0x18054bc82: add rax, rbx
    rax = t111;

    // 0x18054bc85: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3137;

    // 0x18054bc89: imul rax, rdi
    rax = v5172;

    // 0x18054bc91: sub rbx, rax
    rbx = t112;

    // 0x18054bc9e: add rsi, rbx
    rsi = t113;

    // 0x18054bca1: imul rsi, rcx
    rsi = v5207;

    // 0x18054bca9: sub rbx, rsi
    rbx = t114;

    // 0x18054bcac: add rdx, rbx
    rdx = t115;

    // 0x18054bcb7: or r15, rcx
    r15 = v5066;

    // 0x18054bcc4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3225;

    // 0x18054bce5: mov r13, rax
    r13 = v5291;

    // 0x18054bd03: mov rax, qword ptr [rbp - 0xa0]
    rax = v3261;

    // 0x18054bd0a: and r14, rax
    r14 = t116;

    // 0x18054bd0d: shr rax, cl
    rax = t117;

    // 0x18054bd1a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3294;

    // 0x18054bd21: imul rcx, rdx
    rcx = t118;

    // 0x18054bd25: sub rdx, rax
    rdx = t119;

    // 0x18054bd28: mov rsi, rdx
    rsi = v5370;

    // 0x18054bd2b: imul rsi, r12
    rsi = t120;

    // 0x18054bd2f: sub rcx, rax
    rcx = t121;

    // 0x18054bd32: add rax, rsi
    rax = t122;

    // 0x18054bd35: sub rcx, rsi
    rcx = t123;

    // 0x18054bd38: sub rdx, rsi
    rdx = t124;

    // 0x18054bd3b: mov rsi, rdi
    rsi = v5180;

    // 0x18054bd3e: imul rsi, rcx
    rsi = v5400;

    // 0x18054bd42: add rax, rsi
    rax = t125;

    // 0x18054bd45: sub rdx, rsi
    rdx = t126;

    // 0x18054bd48: sub rcx, rsi
    rcx = t127;

    // 0x18054bd4b: mov rsi, rdx
    rsi = v5430;

    // 0x18054bd4e: imul rsi, r15
    rsi = v5446;

    // 0x18054bd52: add rax, rsi
    rax = t128;

    // 0x18054bd55: sub rcx, rsi
    rcx = t129;

    // 0x18054bd58: sub rdx, rsi
    rdx = t130;

    // 0x18054bd5b: mov r11, r10
    r11 = v4872;

    // 0x18054bd66: add rax, rcx
    rax = v5452;

    // 0x18054bd69: sub rdx, rcx
    rdx = v5468;

    // 0x18054bd6c: mov r10, r8
    r10 = v5025;

    // 0x18054bd77: add rdx, rax
    rdx = v5493;

    // 0x18054bd7a: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x18054bd8f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3320;

    // 0x18054bd96: imul rax, rcx
    rax = t131;

    // 0x18054bd9a: sub rcx, r13
    rcx = t132;

    // 0x18054bda7: add rdx, rcx
    rdx = t133;

    // 0x18054bdaa: imul rdx, r12
    rdx = t134;

    // 0x18054bdb8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2794;

    // 0x18054bdd2: imul r8, r12
    r8 = t135;

    // 0x18054bde0: imul r9, r12
    r9 = t136;

    // 0x18054bde4: mov rdi, r12
    rdi = v5164;

    // 0x18054bde7: or rdi, r11
    rdi = v5618;

    // 0x18054bdea: or rdi, r10
    rdi = v5620;

    // 0x18054bded: or rdi, r15
    rdi = t137;

    // 0x18054bdf0: mov r10, qword ptr [rbp - 0x10]
    r10 = v3137;

    // 0x18054bdf4: or rdi, r10
    rdi = t138;

    // 0x18054bdf7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3307;

    // 0x18054bdfe: sub r12, r14
    r12 = t139;

    // 0x18054be01: imul r12, rdi
    r12 = t140;

    // 0x18054be05: add r12, r14
    r12 = t141;

    // 0x18054be08: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x18054be10: mov r14, qword ptr [rbp - 0x18]
    r14 = v5291;

    // 0x18054be14: sub rax, r14
    rax = t142;

    // 0x18054be17: sub rax, rdx
    rax = t143;

    // 0x18054be24: add rax, r12
    rax = t144;

    // 0x18054be27: mov r11, r10
    r11 = v5641;

    // 0x18054be2a: imul r11, rax
    r11 = v5705;

    // 0x18054be2e: sub rcx, rdx
    rcx = t145;

    // 0x18054be31: sub rcx, r11
    rcx = t146;

    // 0x18054be34: add rcx, r12
    rcx = t147;

    // 0x18054be37: add rdx, r14
    rdx = t148;

    // 0x18054be3a: sub rax, r11
    rax = t149;

    // 0x18054be3d: add rdx, r11
    rdx = t150;

    // 0x18054be40: mov r11, rcx
    r11 = v5735;

    // 0x18054be43: imul r11, r15
    r11 = v5767;

    // 0x18054be47: sub rax, r11
    rax = t151;

    // 0x18054be4a: sub rcx, r11
    rcx = t152;

    // 0x18054be4d: add rdx, r11
    rdx = t153;

    // 0x18054be50: mov r14, qword ptr [rbp - 0x58]
    r14 = v4872;

    // 0x18054be58: sub rcx, rax
    rcx = v5781;

    // 0x18054be5b: add rdx, rax
    rdx = v5789;

    // 0x18054be68: add rax, rdx
    rax = t154;

    // 0x18054be6b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5025;

    // 0x18054be73: add rax, rcx
    rax = v5821;

    // 0x18054be76: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x18054be82: mov rax, qword ptr [rbp - 0xd0]
    rax = v3335;

    // 0x18054be89: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3363;

    // 0x18054be90: sub rax, rdx
    rax = t155;

    // 0x18054be93: mov r10, qword ptr [rbp - 0x20]
    r10 = v5313;

    // 0x18054be97: sub rax, r10
    rax = t156;

    // 0x18054be9a: mov rcx, rax
    rcx = v5870;

    // 0x18054bea7: add rax, rcx
    rax = t157;

    // 0x18054beaa: imul rax, rdi
    rax = t158;

    // 0x18054bebe: add rcx, rax
    rcx = t159;

    // 0x18054becd: mov rax, qword ptr [rbp - 0x10]
    rax = v3137;

    // 0x18054bed1: sub r13, r8
    r13 = t160;

    // 0x18054bede: add r13, rcx
    r13 = t161;

    // 0x18054bee1: imul rax, r13
    rax = v5951;

    // 0x18054bee5: sub rsi, r8
    rsi = t162;

    // 0x18054bee8: sub rsi, rax
    rsi = t163;

    // 0x18054beeb: add rsi, rcx
    rsi = t164;

    // 0x18054beee: add r8, qword ptr [rbp - 0xc8]
    r8 = t165;

    // 0x18054bef5: sub r13, rax
    r13 = t166;

    // 0x18054bef8: add r8, rax
    r8 = t167;

    // 0x18054befb: imul r15, rsi
    r15 = v5979;

    // 0x18054beff: sub r13, r15
    r13 = t168;

    // 0x18054bf02: sub rsi, r15
    rsi = t169;

    // 0x18054bf05: add r8, r15
    r8 = t170;

    // 0x18054bf0c: sub rsi, r13
    rsi = v6023;

    // 0x18054bf0f: add r8, r13
    r8 = v6031;

    // 0x18054bf16: add r8, rsi
    r8 = v6051;

    // 0x18054bf21: mov rcx, qword ptr [rbp - 8]
    rcx = v5083;

    // 0x18054bf25: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5147;

    // 0x18054bf29: add rcx, rsi
    rcx = v6082;

    // 0x18054bf39: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5068;

    // 0x18054bf47: add rcx, rsi
    rcx = v6106;

    // 0x18054bf4a: mov rsi, rcx
    rsi = v6114;

    // 0x18054bf5e: add rcx, rax
    rcx = v6126;

    // 0x18054bf7f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5246;

    // 0x18054bf83: sub rbx, rsi
    rbx = v5230;

    // 0x18054bf90: add rax, rbx
    rax = t171;

    // 0x18054bf97: sub rbx, rax
    rbx = v6180;

    // 0x18054bf9a: mov rcx, rax
    rcx = v6198;

    // 0x18054bfa7: add rax, rbx
    rax = t172;

    // 0x18054bfae: add r9, qword ptr [rbp - 0xd8]
    r9 = t173;

    // 0x18054bfb5: add r9, qword ptr [rbp - 0x78]
    r9 = t174;

    // 0x18054bfb9: add r9, qword ptr [rbp - 0x70]
    r9 = t175;

    // 0x18054bfbd: add r9, rsi
    r9 = v6242;

    // 0x18054bfc0: add r9, rcx
    r9 = v6250;

    // 0x18054bfc3: add r9, rax
    r9 = v6258;

    // 0x18054bfd0: add rax, r9
    rax = t176;

    // 0x18054bfd3: add rax, qword ptr [rbp - 0x60]
    rax = t177;

    // 0x18054bfde: pop rbp
    rbp = v2057;

    // 0x18110e644: mov rbp, rsp
    rbp = v6305;

    // 0x18110e64e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18110e65a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18110e662: mov r13, qword ptr [r12 + 0x170]
    r13 = v6063;

    // 0x18110e66a: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v6159;

    // 0x18110e68e: mov rdx, r8
    rdx = v6344;

    // 0x18110e6b3: add rsi, rcx
    rsi = v6387;

    // 0x18110e6c0: mov r9, rdx
    r9 = v6372;

    // 0x18110e6f0: mov rax, r9
    rax = v6429;

    // 0x18110e713: mov r15, r13
    r15 = v6342;

    // 0x18110e716: xor r15, r14
    r15 = t178;

    // 0x18110e719: imul r15, r14
    r15 = t179;

    // 0x18110e71d: mov rcx, r15
    rcx = v6526;

    // 0x18110e720: shr rcx, 0x3c
    rcx = t180;

    // 0x18110e724: mov r10, r15
    r10 = v6526;

    // 0x18110e727: shr r10, 0x20
    r10 = t181;

    // 0x18110e72b: shr r10, cl
    r10 = t182;

    // 0x18110e73b: xor r10, r15
    r10 = t183;

    // 0x18110e73e: imul r10, r14
    r10 = t184;

    // 0x18110e74c: mov r14, r13
    r14 = v6342;

    // 0x18110e74f: xor r14, rbx
    r14 = t185;

    // 0x18110e752: imul r14, rbx
    r14 = t186;

    // 0x18110e756: mov rcx, r14
    rcx = v6587;

    // 0x18110e759: shr rcx, 0x3c
    rcx = t187;

    // 0x18110e75d: mov r11, r14
    r11 = v6587;

    // 0x18110e760: shr r11, 0x20
    r11 = t188;

    // 0x18110e764: shr r11, cl
    r11 = t189;

    // 0x18110e767: xor r11, r14
    r11 = t190;

    // 0x18110e76a: imul r11, rbx
    r11 = t191;

    // 0x18110e76e: xor r10, r11
    r10 = t192;

    // 0x18110e77b: xor r14, r10
    r14 = t193;

    // 0x18110e788: mov rbx, r13
    rbx = v6342;

    // 0x18110e78b: xor rbx, r10
    rbx = t194;

    // 0x18110e78e: imul rbx, r10
    rbx = t195;

    // 0x18110e792: mov rcx, rbx
    rcx = v6654;

    // 0x18110e795: shr rcx, 0x3c
    rcx = t196;

    // 0x18110e799: mov r15, rbx
    r15 = v6654;

    // 0x18110e79c: shr r15, 0x20
    r15 = t197;

    // 0x18110e7a0: shr r15, cl
    r15 = t198;

    // 0x18110e7a3: xor r15, rbx
    r15 = t199;

    // 0x18110e7a6: imul r15, r10
    r15 = t200;

    // 0x18110e7aa: xor r15, r11
    r15 = t201;

    // 0x18110e7be: xor rcx, r15
    rcx = t202;

    // 0x18110e7c3: or rcx, r14
    rcx = t203;

    // 0x18110e7c6: sete bl
    rbx = t204;

    // 0x18110e7d3: mov r14, r13
    r14 = v6342;

    // 0x18110e7d6: xor r14, r10
    r14 = t205;

    // 0x18110e7d9: imul r14, r10
    r14 = t206;

    // 0x18110e7dd: mov rcx, r14
    rcx = v6748;

    // 0x18110e7e0: shr rcx, 0x3c
    rcx = t207;

    // 0x18110e7e4: mov r15, r14
    r15 = v6748;

    // 0x18110e7e7: shr r15, 0x20
    r15 = t208;

    // 0x18110e7eb: shr r15, cl
    r15 = t209;

    // 0x18110e7ee: xor r15, r14
    r15 = t210;

    // 0x18110e7f1: imul r15, r10
    r15 = t211;

    // 0x18110e7f5: xor r15, r11
    r15 = t212;

    // 0x18110e80a: sete cl
    rcx = t213;

    // 0x18110e80d: and ecx, ebx
    rcx = t214;

    // 0x18110e82d: imul r9, rcx
    r9 = t215;

    // 0x18110e831: add r10, r9
    r10 = t216;

    // 0x18110e84b: mov rax, r13
    rax = v6342;

    // 0x18110e84e: mov rbx, r13
    rbx = v6342;

    // 0x18110e851: xor rbx, r9
    rbx = t217;

    // 0x18110e854: imul rbx, r9
    rbx = t218;

    // 0x18110e858: mov rcx, rbx
    rcx = v6890;

    // 0x18110e85b: shr rcx, 0x3c
    rcx = t219;

    // 0x18110e85f: mov r8, rbx
    r8 = v6890;

    // 0x18110e862: shr r8, 0x20
    r8 = t220;

    // 0x18110e866: shr r8, cl
    r8 = t221;

    // 0x18110e876: xor r8, rbx
    r8 = t222;

    // 0x18110e879: imul r8, r9
    r8 = t223;

    // 0x18110e887: mov r9, r13
    r9 = v6342;

    // 0x18110e88a: xor r9, rdi
    r9 = t224;

    // 0x18110e88d: imul r9, rdi
    r9 = t225;

    // 0x18110e891: mov rcx, r9
    rcx = v6951;

    // 0x18110e894: shr rcx, 0x3c
    rcx = t226;

    // 0x18110e898: mov rbx, r9
    rbx = v6951;

    // 0x18110e89b: shr rbx, 0x20
    rbx = t227;

    // 0x18110e89f: shr rbx, cl
    rbx = t228;

    // 0x18110e8ac: mov r11, r12
    r11 = v5843;

    // 0x18110e8af: mov r12, r13
    r12 = v6342;

    // 0x18110e8b2: xor r12, r15
    r12 = t229;

    // 0x18110e8b5: imul r12, r15
    r12 = t230;

    // 0x18110e8b9: mov rcx, r12
    rcx = v6993;

    // 0x18110e8bc: shr rcx, 0x3c
    rcx = t231;

    // 0x18110e8c0: mov r13, r12
    r13 = v6993;

    // 0x18110e8c3: shr r13, 0x20
    r13 = t232;

    // 0x18110e8c7: shr r13, cl
    r13 = t233;

    // 0x18110e8ca: xor rbx, r9
    rbx = t234;

    // 0x18110e8cd: imul rbx, rdi
    rbx = t235;

    // 0x18110e8d1: xor r13, r12
    r13 = t236;

    // 0x18110e8d4: imul r13, r15
    r13 = t237;

    // 0x18110e8d8: xor r13, r8
    r13 = t238;

    // 0x18110e8e5: xor rdi, r13
    rdi = t239;

    // 0x18110e8f6: mov r15, rax
    r15 = v6879;

    // 0x18110e8f9: xor r15, r9
    r15 = t240;

    // 0x18110e8fc: imul r15, r9
    r15 = t241;

    // 0x18110e900: mov rcx, r15
    rcx = v7082;

    // 0x18110e903: shr rcx, 0x3c
    rcx = t242;

    // 0x18110e907: mov r12, r15
    r12 = v7082;

    // 0x18110e90a: shr r12, 0x20
    r12 = t243;

    // 0x18110e90e: shr r12, cl
    r12 = t244;

    // 0x18110e911: xor r12, r15
    r12 = t245;

    // 0x18110e914: imul r12, r9
    r12 = t246;

    // 0x18110e918: xor r12, r8
    r12 = t247;

    // 0x18110e925: xor rcx, r12
    rcx = t248;

    // 0x18110e92c: xor rbx, r8
    rbx = t249;

    // 0x18110e940: add r9, rbx
    r9 = t250;

    // 0x18110e946: or rcx, rdi
    rcx = t251;

    // 0x18110e950: mov rcx, qword ptr [r11]
    rcx = v5124;

    // 0x18110e957: mov rcx, qword ptr [r11 + 8]
    rcx = v2059;

    // 0x18110e962: mov rdi, qword ptr [r11 + 0x38]
    rdi = v5526;

    // 0x18110e966: mov rcx, qword ptr [r11 + 0x78]
    rcx = v5664;

    // 0x18110e971: mov rcx, qword ptr [r11 + 0x80]
    rcx = v5835;

    // 0x18110e97f: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x18110e98d: mov r13, qword ptr [r11 + 0x198]
    r13 = v6138;

    // 0x18110e9a9: sete r15b
    r15 = t252;

    // 0x18110e9b7: mov r11, rax
    r11 = v6879;

    // 0x18110e9ba: xor r11, rsi
    r11 = t253;

    // 0x18110e9bd: imul r11, rsi
    r11 = t254;

    // 0x18110e9c1: mov rcx, r11
    rcx = v7292;

    // 0x18110e9c4: shr rcx, 0x3c
    rcx = t255;

    // 0x18110e9c8: mov r12, r11
    r12 = v7292;

    // 0x18110e9cb: shr r12, 0x20
    r12 = t256;

    // 0x18110e9cf: shr r12, cl
    r12 = t257;

    // 0x18110e9da: xor r12, r11
    r12 = t258;

    // 0x18110e9dd: imul r12, rsi
    r12 = t259;

    // 0x18110e9e1: xor r12, r8
    r12 = t260;

    // 0x18110e9f3: sete dl
    rdx = t261;

    // 0x18110e9f6: mov r10, rdx
    r10 = v7369;

    // 0x18110ea03: mov rsi, rdi
    rsi = v7221;

    // 0x18110ea06: xor rsi, rdx
    rsi = t262;

    // 0x18110ea09: imul rsi, rdx
    rsi = t263;

    // 0x18110ea0d: mov rcx, rsi
    rcx = v7384;

    // 0x18110ea10: shr rcx, 0x3c
    rcx = t264;

    // 0x18110ea14: mov r8, rsi
    r8 = v7384;

    // 0x18110ea17: shr r8, 0x20
    r8 = t265;

    // 0x18110ea1b: shr r8, cl
    r8 = t266;

    // 0x18110ea1e: and r10d, r15d
    r10 = t267;

    // 0x18110ea21: mov rbx, r10
    rbx = v7414;

    // 0x18110ea28: xor r8, rsi
    r8 = t268;

    // 0x18110ea2b: imul r8, rdx
    r8 = t269;

    // 0x18110ea39: mov r10, rdi
    r10 = v7221;

    // 0x18110ea3c: xor r10, rsi
    r10 = t270;

    // 0x18110ea3f: imul r10, rsi
    r10 = t271;

    // 0x18110ea43: mov rcx, r10
    rcx = v7456;

    // 0x18110ea46: shr rcx, 0x3c
    rcx = t272;

    // 0x18110ea4a: mov rdx, r10
    rdx = v7456;

    // 0x18110ea4d: shr rdx, 0x20
    rdx = t273;

    // 0x18110ea51: shr rdx, cl
    rdx = t274;

    // 0x18110ea54: xor rdx, r10
    rdx = t275;

    // 0x18110ea57: imul rdx, rsi
    rdx = t276;

    // 0x18110ea5b: xor r8, rdx
    r8 = t277;

    // 0x18110ea68: xor rsi, r8
    rsi = t278;

    // 0x18110ea75: mov r11, rdi
    r11 = v7221;

    // 0x18110ea78: xor r11, r10
    r11 = t279;

    // 0x18110ea7b: imul r11, r10
    r11 = t280;

    // 0x18110ea7f: mov rcx, r11
    rcx = v7523;

    // 0x18110ea82: shr rcx, 0x3c
    rcx = t281;

    // 0x18110ea86: mov r8, r11
    r8 = v7523;

    // 0x18110ea89: shr r8, 0x20
    r8 = t282;

    // 0x18110ea8d: shr r8, cl
    r8 = t283;

    // 0x18110ea90: xor r8, r11
    r8 = t284;

    // 0x18110ea93: imul r8, r10
    r8 = t285;

    // 0x18110ea97: xor r8, rdx
    r8 = t286;

    // 0x18110eaa4: mov r11, rdi
    r11 = v7221;

    // 0x18110eaa7: xor r11, r10
    r11 = t287;

    // 0x18110eaaa: imul r11, r10
    r11 = t288;

    // 0x18110eaae: mov rcx, r11
    rcx = v7581;

    // 0x18110eab1: shr rcx, 0x3c
    rcx = t289;

    // 0x18110eab5: mov r14, r11
    r14 = v7581;

    // 0x18110eab8: shr r14, 0x20
    r14 = t290;

    // 0x18110eabc: shr r14, cl
    r14 = t291;

    // 0x18110eac9: xor rcx, r8
    rcx = t292;

    // 0x18110eacc: or rcx, rsi
    rcx = t293;

    // 0x18110eacf: xor r14, r11
    r14 = t294;

    // 0x18110ead2: imul r14, r10
    r14 = t295;

    // 0x18110ead6: xor r14, rdx
    r14 = t296;

    // 0x18110eae3: xor r8, r14
    r8 = t297;

    // 0x18110eae6: imul r9, rbx
    r9 = t298;

    // 0x18110eaea: mov r11, qword ptr [rbp - 0x48]
    r11 = v6429;

    // 0x18110eaf1: mov rax, qword ptr [rbp - 0x10]
    rax = v6374;

    // 0x18110eb06: sub rsi, r9
    rsi = t299;

    // 0x18110eb0d: or r8, rcx
    r8 = t300;

    // 0x18110eb15: sete cl
    rcx = t301;

    // 0x18110eb1a: mov r8, rcx
    r8 = v7706;

    // 0x18110eb2b: xor rdi, rax
    rdi = t302;

    // 0x18110eb2e: imul rdi, rax
    rdi = t303;

    // 0x18110eb32: mov rcx, rdi
    rcx = v7735;

    // 0x18110eb35: shr rcx, 0x3c
    rcx = t304;

    // 0x18110eb39: mov r10, rdi
    r10 = v7735;

    // 0x18110eb3c: shr r10, 0x20
    r10 = t305;

    // 0x18110eb40: shr r10, cl
    r10 = t306;

    // 0x18110eb43: xor r10, rdi
    r10 = t307;

    // 0x18110eb46: imul r10, rax
    r10 = t308;

    // 0x18110eb4a: xor r10, rdx
    r10 = t309;

    // 0x18110eb51: add rsi, r9
    rsi = v7653;

    // 0x18110eb54: mov rax, r10
    rax = v7775;

    // 0x18110eb57: sub rax, rsi
    rax = t310;

    // 0x18110eb64: add rbx, rax
    rbx = t311;

    // 0x18110eb75: mov r10, r11
    r10 = v7657;

    // 0x18110eb99: mov r8, r13
    r8 = v7262;

    // 0x18110eba3: mov rcx, r8
    rcx = v7864;

    // 0x18110ebaa: mov rdi, r8
    rdi = v7864;

    // 0x18110ebb4: add rbx, rsi
    rbx = v7793;

    // 0x18110ebc8: mov r8, r13
    r8 = v7262;

    // 0x18110ebd2: mov rcx, r8
    rcx = v7923;

    // 0x18110ebd9: mov rdx, r8
    rdx = v7923;

    // 0x18110ebfa: mov r11, rcx
    r11 = v7972;

    // 0x18110ec0b: mov rdi, r13
    rdi = v7262;

    // 0x18110ec15: mov rcx, rdi
    rcx = v8003;

    // 0x18110ec1c: mov r8, rdi
    r8 = v8003;

    // 0x18110ec41: mov rsi, r10
    rsi = v7827;

    // 0x18110ec4e: mov r12, r10
    r12 = v7827;

    // 0x18110ec5d: sub r14, rbx
    r14 = t312;

    // 0x18110ec6b: mov rcx, r11
    rcx = v7979;

    // 0x18110ec7f: mov r8, r13
    r8 = v7262;

    // 0x18110ec8d: mov rcx, r8
    rcx = v8156;

    // 0x18110ec94: mov r11, r8
    r11 = v8156;

    // 0x18110ecc1: mov r9, rax
    r9 = v8237;

    // 0x18110ecce: mov r8, r13
    r8 = v7262;

    // 0x18110ecd8: mov rcx, r8
    rcx = v8252;

    // 0x18110ecdf: mov rsi, r8
    rsi = v8252;

    // 0x18110ecfe: sub rsi, rbx
    rsi = t313;

    // 0x18110ed01: sub rsi, r14
    rsi = v8319;

    // 0x18110ed0e: mov r15, qword ptr [rbp - 0x68]
    r15 = v6879;

    // 0x18110ed12: mov rdi, r15
    rdi = v8337;

    // 0x18110ed15: xor rdi, rax
    rdi = t314;

    // 0x18110ed18: imul rdi, rax
    rdi = t315;

    // 0x18110ed1c: mov rcx, rdi
    rcx = v8348;

    // 0x18110ed1f: shr rcx, 0x3c
    rcx = t316;

    // 0x18110ed23: mov rdx, rdi
    rdx = v8348;

    // 0x18110ed26: shr rdx, 0x20
    rdx = t317;

    // 0x18110ed2a: shr rdx, cl
    rdx = t318;

    // 0x18110ed37: add r10, rsi
    r10 = t319;

    // 0x18110ed3a: xor rdx, rdi
    rdx = t320;

    // 0x18110ed3d: imul rdx, rax
    rdx = t321;

    // 0x18110ed4b: mov rsi, r15
    rsi = v8337;

    // 0x18110ed4e: xor rsi, rax
    rsi = t322;

    // 0x18110ed51: imul rsi, rax
    rsi = t323;

    // 0x18110ed55: mov rcx, rsi
    rcx = v8409;

    // 0x18110ed58: shr rcx, 0x3c
    rcx = t324;

    // 0x18110ed5c: mov rdi, rsi
    rdi = v8409;

    // 0x18110ed5f: shr rdi, 0x20
    rdi = t325;

    // 0x18110ed63: shr rdi, cl
    rdi = t326;

    // 0x18110ed66: xor rdi, rsi
    rdi = t327;

    // 0x18110ed69: imul rdi, rax
    rdi = t328;

    // 0x18110ed6d: xor rdi, rdx
    rdi = t329;

    // 0x18110ed7a: xor r8, rdi
    r8 = t330;

    // 0x18110ed87: mov r11, r15
    r11 = v8337;

    // 0x18110ed8a: xor r11, rdi
    r11 = t331;

    // 0x18110ed8d: imul r11, rdi
    r11 = t332;

    // 0x18110ed91: mov rcx, r11
    rcx = v8476;

    // 0x18110ed94: shr rcx, 0x3c
    rcx = t333;

    // 0x18110ed98: mov rsi, r11
    rsi = v8476;

    // 0x18110ed9b: shr rsi, 0x20
    rsi = t334;

    // 0x18110ed9f: shr rsi, cl
    rsi = t335;

    // 0x18110eda2: xor rsi, r11
    rsi = t336;

    // 0x18110eda5: imul rsi, rdi
    rsi = t337;

    // 0x18110eda9: xor rsi, rdx
    rsi = t338;

    // 0x18110edb6: mov rax, r15
    rax = v8337;

    // 0x18110edb9: xor rax, rdi
    rax = t339;

    // 0x18110edbc: imul rax, rdi
    rax = t340;

    // 0x18110edc0: mov rcx, rax
    rcx = v8534;

    // 0x18110edc3: shr rcx, 0x3c
    rcx = t341;

    // 0x18110edc7: mov r11, rax
    r11 = v8534;

    // 0x18110edca: shr r11, 0x20
    r11 = t342;

    // 0x18110edce: shr r11, cl
    r11 = t343;

    // 0x18110eddb: xor rcx, rsi
    rcx = t344;

    // 0x18110edde: or rcx, r8
    rcx = t345;

    // 0x18110ede1: xor r11, rax
    r11 = t346;

    // 0x18110ede4: imul r11, rdi
    r11 = t347;

    // 0x18110ede8: xor r11, rdx
    r11 = t348;

    // 0x18110edf5: xor rdx, r11
    rdx = t349;

    // 0x18110edfc: mov r8, qword ptr [rbp - 0x88]
    r8 = v6460;

    // 0x18110ee06: mov r9, r12
    r9 = v8087;

    // 0x18110ee10: add rax, rbx
    rax = v7893;

    // 0x18110ee1d: sub rsi, rax
    rsi = t350;

    // 0x18110ee2f: or rdx, rcx
    rdx = t351;

    // 0x18110ee32: sete r12b
    r12 = t352;

    // 0x18110ee36: or r12d, dword ptr [rbp - 0xa8]
    r12 = t353;

    // 0x18110ee40: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7208;

    // 0x18110ee47: sub rdi, r15
    rdi = t354;

    // 0x18110ee4a: mov cl, byte ptr [rbp - 3]
    rcx = t355;

    // 0x18110ee4d: or cl, byte ptr [rbp - 1]
    rcx = t356;

    // 0x18110ee56: or rdx, r12
    rdx = v8712;

    // 0x18110ee59: imul rdx, rdi
    rdx = v8693;

    // 0x18110ee5d: add rdx, r15
    rdx = t357;

    // 0x18110ee6a: xor r15, rdi
    r15 = t358;

    // 0x18110ee6d: imul r15, rdi
    r15 = t359;

    // 0x18110ee71: mov rcx, r15
    rcx = v8747;

    // 0x18110ee74: shr rcx, 0x3c
    rcx = t360;

    // 0x18110ee78: mov r11, r15
    r11 = v8747;

    // 0x18110ee7b: shr r11, 0x20
    r11 = t361;

    // 0x18110ee7f: shr r11, cl
    r11 = t362;

    // 0x18110ee82: xor r11, r15
    r11 = t363;

    // 0x18110ee85: imul r11, rdi
    r11 = t364;

    // 0x18110ee89: xor r11, qword ptr [rbp - 0xd0]
    r11 = t365;

    // 0x18110ee90: mov rcx, r11
    rcx = v8787;

    // 0x18110ee93: sub rcx, rbx
    rcx = t366;

    // 0x18110ee96: sub rcx, r14
    rcx = v8796;

    // 0x18110ee99: sub rcx, r10
    rcx = v8804;

    // 0x18110ee9c: sub rcx, rsi
    rcx = v8812;

    // 0x18110eea9: add rdi, rcx
    rdi = t367;

    // 0x18110eeac: add rax, qword ptr [rbp - 0x30]
    rax = t368;

    // 0x18110eeb0: add rax, rsi
    rax = v8838;

    // 0x18110eebd: add r13, rax
    r13 = t369;

    // 0x18110eec4: add r13, rdi
    r13 = v8856;

    // 0x18110eed1: mov r10, r9
    r10 = v8614;

    // 0x18110eee4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7223;

    // 0x18110eeeb: mov r8, qword ptr [rbp - 0x98]
    r8 = v7266;

    // 0x18110eef2: sub r14, r8
    r14 = v8897;

    // 0x18110eef5: mov r15, qword ptr [rbp - 0x80]
    r15 = v7663;

    // 0x18110eef9: or r15, qword ptr [rbp - 0x10]
    r15 = v7706;

    // 0x18110eefd: mov rax, qword ptr [rbp - 0x28]
    rax = v8106;

    // 0x18110ef01: or rax, qword ptr [rbp - 0x38]
    rax = v7414;

    // 0x18110ef05: or rax, qword ptr [rbp - 0x20]
    rax = v8920;

    // 0x18110ef09: or rax, r15
    rax = v8927;

    // 0x18110ef0c: mov rdi, rax
    rdi = v8934;

    // 0x18110ef0f: imul rdi, r14
    rdi = t370;

    // 0x18110ef13: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7249;

    // 0x18110ef1a: xor rsi, rbx
    rsi = t371;

    // 0x18110ef1d: sub rsi, r8
    rsi = v8949;

    // 0x18110ef20: add r8, rdi
    r8 = v8943;

    // 0x18110ef23: sub rsi, rdi
    rsi = t372;

    // 0x18110ef26: sub r14, rdi
    r14 = t373;

    // 0x18110ef29: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8643;

    // 0x18110ef31: add r8, rsi
    r8 = v8964;

    // 0x18110ef34: sub r14, rsi
    r14 = v8980;

    // 0x18110ef3b: add r14, r8
    r14 = v8994;

    // 0x18110ef58: mov r8, rbx
    r8 = v8947;

    // 0x18110ef5b: xor rdi, rbx
    rdi = t374;

    // 0x18110ef5e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7236;

    // 0x18110ef65: sub rbx, rdi
    rbx = t375;

    // 0x18110ef68: mov rsi, rcx
    rsi = v8988;

    // 0x18110ef6b: or rsi, r12
    rsi = v8684;

    // 0x18110ef6e: or rax, rsi
    rax = v8934;

    // 0x18110ef71: imul rax, rbx
    rax = t376;

    // 0x18110ef75: add rax, rdi
    rax = t377;

    // 0x18110ef78: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8219;

    // 0x18110ef80: mov r9, qword ptr [rbp - 0x50]
    r9 = v7262;

    // 0x18110ef84: sub r8, r9
    r8 = t378;

    // 0x18110ef87: mov dil, byte ptr [rbp - 2]
    rdi = t379;

    // 0x18110ef95: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6982;

    // 0x18110efae: setne al
    rax = t380;

    // 0x18110efb1: or al, dil
    rax = t380;

    // 0x18110efb4: and al, cl
    rax = t380;

    // 0x18110efb9: or rax, rsi
    rax = v9187;

    // 0x18110efbc: imul rax, r8
    rax = v9099;

    // 0x18110efc0: add rax, r9
    rax = t381;

    // 0x18110efd7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7195;

    // 0x18110efdb: sub rax, rsi
    rax = t382;

    // 0x18110efde: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7142;

    // 0x18110efe5: sub rax, rdi
    rax = t383;

    // 0x18110eff2: add rdx, rax
    rdx = t384;

    // 0x18110eff9: sub r11, rdi
    r11 = t385;

    // 0x18110effc: sub r11, rdx
    r11 = v9262;

    // 0x18110f009: add rax, r11
    rax = t386;

    // 0x18110f00c: add rdi, rsi
    rdi = t387;

    // 0x18110f00f: add rdi, rdx
    rdi = v9288;

    // 0x18110f01c: add rdx, rdi
    rdx = t388;

    // 0x18110f023: add rdx, rax
    rdx = v9306;

    // 0x18110f037: add rax, qword ptr [rbp - 0x60]
    rax = t389;

    // 0x18110f040: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6327;

    // 0x18110f047: add rsi, r11
    rsi = t390;

    // 0x18110f054: add rdx, rsi
    rdx = t391;

    // 0x18110f057: add rdx, rax
    rdx = v9363;

    // 0x18110f06b: mov r10, qword ptr [rbp - 0x38]
    r10 = v7414;

    // 0x18110f06f: imul rax, r10
    rax = t392;

    // 0x18110f07d: add rdx, rax
    rdx = t393;

    // 0x18110f084: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8283;

    // 0x18110f088: or rcx, qword ptr [rbp - 0x28]
    rcx = v8106;

    // 0x18110f08c: sub rax, rdx
    rax = v9394;

    // 0x18110f099: add rsi, rax
    rsi = t394;

    // 0x18110f0a0: sub rax, rsi
    rax = v9421;

    // 0x18110f0ad: add rdi, rax
    rdi = t395;

    // 0x18110f0bf: imul r10, r8
    r10 = t396;

    // 0x18110f0c3: sub rax, rdi
    rax = v9443;

    // 0x18110f0c6: add rax, r8
    rax = t397;

    // 0x18110f0cd: add r10, r11
    r10 = t398;

    // 0x18110f0d0: add r10, rdx
    r10 = v9491;

    // 0x18110f0d3: add r10, rsi
    r10 = v9499;

    // 0x18110f0d6: add r10, rdi
    r10 = v9507;

    // 0x18110f0d9: add r10, rax
    r10 = v9515;

    // 0x18110f0e6: add rax, r10
    rax = t399;

    // 0x18110f0e9: add rax, r13
    rax = t400;

    // 0x18110f0ec: mov r12, rbx
    r12 = v9125;

    // 0x18110f0f6: pop rbp
    rbp = v6300;

    // 0x1803dd925: mov rsp, r12
    rsp = v9549;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8730;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5526;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9014;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9080;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5912;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9200;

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
    rax = v6063;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v9593;

    // 0x1801a268a: mov rax, rcx
    rax = v9591;

    // 0x1801a26a1: mov r8, rbx
    r8 = v9759;

    // 0x1801a26a4: imul r8, rdx
    r8 = t401;

    // 0x1801a26a8: mov r13, r8
    r13 = v9769;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t402;

    // 0x1801a26af: mov rcx, r8
    rcx = v9769;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t403;

    // 0x1801a26b6: shr r13, cl
    r13 = t404;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t405;

    // 0x1801a26d0: imul r13, rdx
    r13 = t406;

    // 0x1801a26d4: xor r13, rbx
    r13 = t407;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t408;

    // 0x1801a2706: neg rax
    rax = t409;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t410;

    // 0x1801a2722: neg rax
    rax = t411;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t412;

    // 0x1801a2739: mov rdx, r9
    rdx = v9882;

    // 0x1801a273c: neg rdx
    rdx = t413;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t414;

    // 0x1801a275b: xor rsi, rbx
    rsi = t415;

    // 0x1801a275e: xor rsi, rax
    rsi = t416;

    // 0x1801a2761: imul r10, r13
    r10 = t417;

    // 0x1801a2774: sub rax, r10
    rax = t418;

    // 0x1801a2777: mov r8, rsi
    r8 = v9926;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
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
    *(uint8_t*)0x7fff001fee7f = t426;
    *(uint8_t*)0x7fff001fee7e = t427;
    *(uint8_t*)0x7fff001fee7d = t428;
    *(uint8_t*)0x7fff001fee7c = t429;
    *(uint8_t*)0x7fff001fee7b = t430;
    *(uint8_t*)0x7fff001fee7a = t431;
    *(uint8_t*)0x7fff001fee79 = t432;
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
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001feebf = t440;
    *(uint8_t*)0x7fff001feebe = t441;
    *(uint8_t*)0x7fff001feebd = t442;
    *(uint8_t*)0x7fff001feebc = t443;
    *(uint8_t*)0x7fff001feebb = t444;
    *(uint8_t*)0x7fff001feeba = t445;
    *(uint8_t*)0x7fff001feeb9 = t446;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t447;
    *(uint8_t*)0x7fff001feec6 = t448;
    *(uint8_t*)0x7fff001feec5 = t449;
    *(uint8_t*)0x7fff001feec4 = t450;
    *(uint8_t*)0x7fff001feec3 = t451;
    *(uint8_t*)0x7fff001feec2 = t452;
    *(uint8_t*)0x7fff001feec1 = t453;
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
    *(uint8_t*)0x7fff001feee7 = t454;
    *(uint8_t*)0x7fff001feee6 = t455;
    *(uint8_t*)0x7fff001feee5 = t456;
    *(uint8_t*)0x7fff001feee4 = t457;
    *(uint8_t*)0x7fff001feee3 = t458;
    *(uint8_t*)0x7fff001feee2 = t459;
    *(uint8_t*)0x7fff001feee1 = t460;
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
    *(uint8_t*)0x7fff001feeff = t461;
    *(uint8_t*)0x7fff001feefe = t462;
    *(uint8_t*)0x7fff001feefd = t463;
    *(uint8_t*)0x7fff001feefc = t464;
    *(uint8_t*)0x7fff001feefb = t465;
    *(uint8_t*)0x7fff001feefa = t466;
    *(uint8_t*)0x7fff001feef9 = t467;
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
    *(uint8_t*)0x7fff001fef0f = t468;
    *(uint8_t*)0x7fff001fef0e = t469;
    *(uint8_t*)0x7fff001fef0d = t470;
    *(uint8_t*)0x7fff001fef0c = t471;
    *(uint8_t*)0x7fff001fef0b = t472;
    *(uint8_t*)0x7fff001fef0a = t473;
    *(uint8_t*)0x7fff001fef09 = t474;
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
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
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
    *(uint8_t*)0x7fff001fef7f = t489;
    *(uint8_t*)0x7fff001fef7e = t490;
    *(uint8_t*)0x7fff001fef7d = t491;
    *(uint8_t*)0x7fff001fef7c = t492;
    *(uint8_t*)0x7fff001fef7b = t493;
    *(uint8_t*)0x7fff001fef7a = t494;
    *(uint8_t*)0x7fff001fef79 = t495;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t496;
    *(uint8_t*)0x7fff001fefbe = t497;
    *(uint8_t*)0x7fff001fefbd = t498;
    *(uint8_t*)0x7fff001fefbc = t499;
    *(uint8_t*)0x7fff001fefbb = t500;
    *(uint8_t*)0x7fff001fefba = t501;
    *(uint8_t*)0x7fff001fefb9 = t502;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e4051: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181214206: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181214217: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18054b48c: push rbp
    *(uint8_t*)0x7fff001fee37 = t496;
    *(uint8_t*)0x7fff001fee36 = t497;
    *(uint8_t*)0x7fff001fee35 = t498;
    *(uint8_t*)0x7fff001fee34 = t499;
    *(uint8_t*)0x7fff001fee33 = t500;
    *(uint8_t*)0x7fff001fee32 = t501;
    *(uint8_t*)0x7fff001fee31 = t502;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18054b4a4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x18054b535: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x18054b5c4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054b5e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x722bebdad258934a;

    // 0x18054b600: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18054b63d: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t503;
    *(uint8_t*)0x7fff001fed96 = t504;
    *(uint8_t*)0x7fff001fed95 = t505;
    *(uint8_t*)0x7fff001fed94 = t506;
    *(uint8_t*)0x7fff001fed93 = t507;
    *(uint8_t*)0x7fff001fed92 = t508;
    *(uint8_t*)0x7fff001fed91 = t509;
    *(uint64_t*)0x7fff001fed90 = v3261;

    // 0x18054b648: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3279;

    // 0x18054b656: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t510;
    *(uint8_t*)0x7fff001fed8e = t511;
    *(uint8_t*)0x7fff001fed8d = t512;
    *(uint8_t*)0x7fff001fed8c = t513;
    *(uint8_t*)0x7fff001fed8b = t514;
    *(uint8_t*)0x7fff001fed8a = t515;
    *(uint8_t*)0x7fff001fed89 = t516;
    *(uint64_t*)0x7fff001fed88 = v3294;

    // 0x18054b662: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t517;
    *(uint8_t*)0x7fff001fed76 = t518;
    *(uint8_t*)0x7fff001fed75 = t519;
    *(uint8_t*)0x7fff001fed74 = t520;
    *(uint8_t*)0x7fff001fed73 = t521;
    *(uint8_t*)0x7fff001fed72 = t522;
    *(uint8_t*)0x7fff001fed71 = t523;
    *(uint64_t*)0x7fff001fed70 = v3307;

    // 0x18054b671: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v3320;

    // 0x18054b688: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t531;
    *(uint8_t*)0x7fff001fed66 = t532;
    *(uint8_t*)0x7fff001fed65 = t533;
    *(uint8_t*)0x7fff001fed64 = t534;
    *(uint8_t*)0x7fff001fed63 = t535;
    *(uint8_t*)0x7fff001fed62 = t536;
    *(uint8_t*)0x7fff001fed61 = t537;
    *(uint64_t*)0x7fff001fed60 = v3335;

    // 0x18054b6c0: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3137;

    // 0x18054b6d7: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3363;

    // 0x18054b6f8: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3474;

    // 0x18054b709: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3495;

    // 0x18054b71a: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0x8a;
    *(uint8_t*)0x7fff001fed4d = 0x8a;
    *(uint8_t*)0x7fff001fed4c = 0x5d;
    *(uint8_t*)0x7fff001fed4b = 0x81;
    *(uint8_t*)0x7fff001fed4a = 0xd2;
    *(uint8_t*)0x7fff001fed49 = 0x98;
    *(uint64_t*)0x7fff001fed48 = v3495;

    // 0x18054b835: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3225;

    // 0x18054b869: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x18054b88b: cmp r12, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x18054b896: and eax, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x18054b899: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v3985;

    // 0x18054b8d0: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4054;

    // 0x18054b9a7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4301;

    // 0x18054ba00: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbcf1682bf0053fea;

    // 0x18054ba35: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4470;

    // 0x18054ba6d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6fe0ec1a4ef31c2;

    // 0x18054ba73: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4557;

    // 0x18054bc01: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5037;

    // 0x18054bc1d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5068;

    // 0x18054bc27: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2c = 0xae;
    *(uint8_t*)0x7fff001fee2b = 0x9;
    *(uint8_t*)0x7fff001fee2a = 0x20;
    *(uint8_t*)0x7fff001fee29 = 0x48;
    *(uint64_t*)0x7fff001fee28 = v5083;

    // 0x18054bc50: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v5124;

    // 0x18054bc5f: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5147;

    // 0x18054bc8d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t554;
    *(uint8_t*)0x7fff001fedbe = t555;
    *(uint8_t*)0x7fff001fedbd = t556;
    *(uint8_t*)0x7fff001fedbc = t557;
    *(uint8_t*)0x7fff001fedbb = t558;
    *(uint8_t*)0x7fff001fedba = t559;
    *(uint8_t*)0x7fff001fedb9 = t560;
    *(uint64_t*)0x7fff001fedb8 = v5182;

    // 0x18054bca5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t561;
    *(uint8_t*)0x7fff001fedc6 = t562;
    *(uint8_t*)0x7fff001fedc5 = t563;
    *(uint8_t*)0x7fff001fedc4 = t564;
    *(uint8_t*)0x7fff001fedc3 = t565;
    *(uint8_t*)0x7fff001fedc2 = t566;
    *(uint8_t*)0x7fff001fedc1 = t567;
    *(uint64_t*)0x7fff001fedc0 = v5215;

    // 0x18054bcb3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5246;

    // 0x18054bce8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5291;

    // 0x18054bcf9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5313;

    // 0x18054bd5e: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4872;

    // 0x18054bd6f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5025;

    // 0x18054bd7e: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v5124;

    // 0x18054bd81: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t568;
    *(uint8_t*)0x7fff001fee7e = t569;
    *(uint8_t*)0x7fff001fee7d = t570;
    *(uint8_t*)0x7fff001fee7c = t571;
    *(uint8_t*)0x7fff001fee7b = t572;
    *(uint8_t*)0x7fff001fee7a = t573;
    *(uint8_t*)0x7fff001fee79 = t574;
    *(uint64_t*)0x7fff001fee78 = v5526;

    // 0x18054be0c: mov qword ptr [r11 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t575;
    *(uint8_t*)0x7fff001feebe = t576;
    *(uint8_t*)0x7fff001feebd = t577;
    *(uint8_t*)0x7fff001feebc = t578;
    *(uint8_t*)0x7fff001feebb = t579;
    *(uint8_t*)0x7fff001feeba = t580;
    *(uint8_t*)0x7fff001feeb9 = t581;
    *(uint64_t*)0x7fff001feeb8 = v5664;

    // 0x18054be7a: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t582;
    *(uint8_t*)0x7fff001feec6 = t583;
    *(uint8_t*)0x7fff001feec5 = t584;
    *(uint8_t*)0x7fff001feec4 = t585;
    *(uint8_t*)0x7fff001feec3 = t586;
    *(uint8_t*)0x7fff001feec2 = t587;
    *(uint8_t*)0x7fff001feec1 = t588;
    *(uint64_t*)0x7fff001feec0 = v5835;

    // 0x18054bec1: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t589;
    *(uint8_t*)0x7fff001fef0e = t590;
    *(uint8_t*)0x7fff001fef0d = t591;
    *(uint8_t*)0x7fff001fef0c = t592;
    *(uint8_t*)0x7fff001fef0b = t593;
    *(uint8_t*)0x7fff001fef0a = t594;
    *(uint8_t*)0x7fff001fef09 = t595;
    *(uint64_t*)0x7fff001fef08 = v5912;

    // 0x18054bf19: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v6063;

    // 0x18054bf61: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6138;

    // 0x18054bf77: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6159;

    // 0x18110e643: push rbp
    *(uint8_t*)0x7fff001fee37 = t603;
    *(uint8_t*)0x7fff001fee36 = t604;
    *(uint8_t*)0x7fff001fee35 = t605;
    *(uint8_t*)0x7fff001fee34 = t606;
    *(uint8_t*)0x7fff001fee33 = t607;
    *(uint8_t*)0x7fff001fee32 = t608;
    *(uint8_t*)0x7fff001fee31 = t609;
    *(uint64_t*)0x7fff001fee30 = v6300;

    // 0x18110e653: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v6327;

    // 0x18110e68b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf82640938d19a11e;

    // 0x18110e694: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6374;

    // 0x18110e6c3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x78959450ad2b25c3;

    // 0x18110e6c6: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18110e6d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78959450ad2b25c4;

    // 0x18110e6dc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6460;

    // 0x18110e6f3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x26;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x17;
    *(uint8_t*)0x7fff001fedeb = 0x4c;
    *(uint8_t*)0x7fff001fedea = 0xe4;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = v6429;

    // 0x18110e7ad: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t610;
    *(uint8_t*)0x7fff001fed66 = t611;
    *(uint8_t*)0x7fff001fed65 = t612;
    *(uint8_t*)0x7fff001fed64 = t613;
    *(uint8_t*)0x7fff001fed63 = t614;
    *(uint8_t*)0x7fff001fed62 = t615;
    *(uint8_t*)0x7fff001fed61 = t616;
    *(uint64_t*)0x7fff001fed60 = v6623;

    // 0x18110e802: cmp r15, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x18110e80d: and ecx, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x18110e80f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t619;
    *(uint8_t*)0x7fff001fed8e = t620;
    *(uint8_t*)0x7fff001fed8d = t621;
    *(uint8_t*)0x7fff001fed8c = t622;
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint64_t*)0x7fff001fed88 = v6810;

    // 0x18110e8f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t626;
    *(uint8_t*)0x7fff001fedce = t627;
    *(uint8_t*)0x7fff001fedcd = t628;
    *(uint8_t*)0x7fff001fedcc = t629;
    *(uint8_t*)0x7fff001fedcb = t630;
    *(uint8_t*)0x7fff001fedca = t631;
    *(uint8_t*)0x7fff001fedc9 = t632;
    *(uint64_t*)0x7fff001fedc8 = v6879;

    // 0x18110e92f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t633;
    *(uint8_t*)0x7fff001fed6e = t634;
    *(uint8_t*)0x7fff001fed6d = t635;
    *(uint8_t*)0x7fff001fed6c = t636;
    *(uint8_t*)0x7fff001fed6b = t637;
    *(uint8_t*)0x7fff001fed6a = t638;
    *(uint8_t*)0x7fff001fed69 = t639;
    *(uint64_t*)0x7fff001fed68 = v7142;

    // 0x18110e949: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6982;

    // 0x18110e953: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v7195;

    // 0x18110e95b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v7208;

    // 0x18110e96a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t654;
    *(uint8_t*)0x7fff001fed96 = t655;
    *(uint8_t*)0x7fff001fed95 = t656;
    *(uint8_t*)0x7fff001fed94 = t657;
    *(uint8_t*)0x7fff001fed93 = t658;
    *(uint8_t*)0x7fff001fed92 = t659;
    *(uint8_t*)0x7fff001fed91 = t660;
    *(uint64_t*)0x7fff001fed90 = v7223;

    // 0x18110e978: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t661;
    *(uint8_t*)0x7fff001fed7e = t662;
    *(uint8_t*)0x7fff001fed7d = t663;
    *(uint8_t*)0x7fff001fed7c = t664;
    *(uint8_t*)0x7fff001fed7b = t665;
    *(uint8_t*)0x7fff001fed7a = t666;
    *(uint8_t*)0x7fff001fed79 = t667;
    *(uint64_t*)0x7fff001fed78 = v7236;

    // 0x18110e986: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t668;
    *(uint8_t*)0x7fff001fed86 = t669;
    *(uint8_t*)0x7fff001fed85 = t670;
    *(uint8_t*)0x7fff001fed84 = t671;
    *(uint8_t*)0x7fff001fed83 = t672;
    *(uint8_t*)0x7fff001fed82 = t673;
    *(uint8_t*)0x7fff001fed81 = t674;
    *(uint64_t*)0x7fff001fed80 = v7249;

    // 0x18110e9a2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7266;

    // 0x18110e9d6: mov qword ptr [r10 + rax], r14
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xe4;
    *(uint8_t*)0x7fff001fedf4 = 0xf9;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x2b;
    *(uint8_t*)0x7fff001fedf1 = 0x41;
    *(uint64_t*)0x7fff001fedf0 = v6921;

    // 0x18110e9f0: cmp r12, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x18110ea1e: and r10d, r15d
    *(bytes<0>*)<sym> = t676;

    // 0x18110ea24: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t677;
    *(uint8_t*)0x7fff001fedfe = t678;
    *(uint8_t*)0x7fff001fedfd = t679;
    *(uint8_t*)0x7fff001fedfc = t680;
    *(uint8_t*)0x7fff001fedfb = t681;
    *(uint8_t*)0x7fff001fedfa = t682;
    *(uint8_t*)0x7fff001fedf9 = t683;
    *(uint64_t*)0x7fff001fedf8 = v7414;

    // 0x18110eaf8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7663;

    // 0x18110eb1d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7706;

    // 0x18110eb4d: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t684;
    *(uint8_t*)0x7fff001fedd6 = t685;
    *(uint8_t*)0x7fff001fedd5 = t686;
    *(uint8_t*)0x7fff001fedd4 = t687;
    *(uint8_t*)0x7fff001fedd3 = t688;
    *(uint8_t*)0x7fff001fedd2 = t689;
    *(uint8_t*)0x7fff001fedd1 = t690;
    *(uint64_t*)0x7fff001fedd0 = v7775;

    // 0x18110eb78: cmp r11, rax
    *(bytes<0>*)<sym> = 0x80d1593d318fd551;

    // 0x18110eb7b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18110eb89: cmp r11, rax
    *(bytes<0>*)<sym> = 0x80d1593d318fd552;

    // 0x18110ebfd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0x32;
    *(uint8_t*)0x7fff001fedc5 = 0x57;
    *(uint8_t*)0x7fff001fedc4 = 0x73;
    *(uint8_t*)0x7fff001fedc3 = 0x3b;
    *(uint8_t*)0x7fff001fedc2 = 0xaf;
    *(uint8_t*)0x7fff001fedc1 = 0x76;
    *(uint64_t*)0x7fff001fedc0 = v7972;

    // 0x18110ec3d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x4b;
    *(uint8_t*)0x7fff001fedbe = 0x31;
    *(uint8_t*)0x7fff001fedbd = 0xa7;
    *(uint8_t*)0x7fff001fedbc = 0xf8;
    *(uint8_t*)0x7fff001fedbb = 0xbd;
    *(uint8_t*)0x7fff001fedba = 0xd7;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v8052;

    // 0x18110ec49: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x72;

    // 0x18110ec63: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8106;

    // 0x18110ec82: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x40;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x67;
    *(uint8_t*)0x7fff001fede4 = 0xc;
    *(uint8_t*)0x7fff001fede3 = 0xa3;
    *(uint8_t*)0x7fff001fede2 = 0x65;
    *(uint8_t*)0x7fff001fede1 = 0xf9;
    *(uint64_t*)0x7fff001fede0 = v7262;

    // 0x18110ecba: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x49;
    *(uint8_t*)0x7fff001fedde = 0xc9;
    *(uint8_t*)0x7fff001feddd = 0xe4;
    *(uint8_t*)0x7fff001feddc = 0x82;
    *(uint8_t*)0x7fff001feddb = 0x12;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0xd;
    *(uint64_t*)0x7fff001fedd8 = v8219;

    // 0x18110ecf0: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8283;

    // 0x18110ee24: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8643;

    // 0x18110ee36: or r12d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t691;

    // 0x18110ef9c: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v8868;

    // 0x18110ef9f: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v8730;

    // 0x18110efa3: mov qword ptr [rbx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t706;
    *(uint8_t*)0x7fff001feebe = t707;
    *(uint8_t*)0x7fff001feebd = t708;
    *(uint8_t*)0x7fff001feebc = t709;
    *(uint8_t*)0x7fff001feebb = t710;
    *(uint8_t*)0x7fff001feeba = t711;
    *(uint8_t*)0x7fff001feeb9 = t712;
    *(uint64_t*)0x7fff001feeb8 = v9014;

    // 0x18110efa7: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t713;
    *(uint8_t*)0x7fff001feec6 = t714;
    *(uint8_t*)0x7fff001feec5 = t715;
    *(uint8_t*)0x7fff001feec4 = t716;
    *(uint8_t*)0x7fff001feec3 = t717;
    *(uint8_t*)0x7fff001feec2 = t718;
    *(uint8_t*)0x7fff001feec1 = t719;
    *(uint64_t*)0x7fff001feec0 = v9080;

    // 0x18110efc3: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v9200;

    // 0x18110f026: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t727;
    *(uint8_t*)0x7fff001fefde = t728;
    *(uint8_t*)0x7fff001fefdd = t729;
    *(uint8_t*)0x7fff001fefdc = t730;
    *(uint8_t*)0x7fff001fefdb = t731;
    *(uint8_t*)0x7fff001fefda = t732;
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint64_t*)0x7fff001fefd8 = v9318;

    // 0x18110f05a: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t734;
    *(uint8_t*)0x7fff001fefe6 = t735;
    *(uint8_t*)0x7fff001fefe5 = t736;
    *(uint8_t*)0x7fff001fefe4 = t737;
    *(uint8_t*)0x7fff001fefe3 = t738;
    *(uint8_t*)0x7fff001fefe2 = t739;
    *(uint8_t*)0x7fff001fefe1 = t740;
    *(uint64_t*)0x7fff001fefe0 = v9371;

    // 0x1803dd928: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd92d;

    // 0x1803dd935: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd93a;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t741;
    *(uint8_t*)0x7fff001feff6 = t742;
    *(uint8_t*)0x7fff001feff5 = t743;
    *(uint8_t*)0x7fff001feff4 = t744;
    *(uint8_t*)0x7fff001feff3 = t745;
    *(uint8_t*)0x7fff001feff2 = t746;
    *(uint8_t*)0x7fff001feff1 = t747;
    *(uint64_t*)0x7fff001feff0 = v9599;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t748;
    *(uint8_t*)0x7fff001fefee = t749;
    *(uint8_t*)0x7fff001fefed = t750;
    *(uint8_t*)0x7fff001fefec = t751;
    *(uint8_t*)0x7fff001fefeb = t752;
    *(uint8_t*)0x7fff001fefea = t753;
    *(uint8_t*)0x7fff001fefe9 = t754;
    *(uint64_t*)0x7fff001fefe8 = v9603;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t755;
    *(uint8_t*)0x7fff001fefe6 = t756;
    *(uint8_t*)0x7fff001fefe5 = t757;
    *(uint8_t*)0x7fff001fefe4 = t758;
    *(uint8_t*)0x7fff001fefe3 = t759;
    *(uint8_t*)0x7fff001fefe2 = t760;
    *(uint8_t*)0x7fff001fefe1 = t761;
    *(uint64_t*)0x7fff001fefe0 = v9623;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9613;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t762;
    *(uint8_t*)0x7fff001fefd6 = t763;
    *(uint8_t*)0x7fff001fefd5 = t764;
    *(uint8_t*)0x7fff001fefd4 = t765;
    *(uint8_t*)0x7fff001fefd3 = t766;
    *(uint8_t*)0x7fff001fefd2 = t767;
    *(uint8_t*)0x7fff001fefd1 = t768;
    *(uint64_t*)0x7fff001fefd0 = v9619;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t769;
    *(uint8_t*)0x7fff001fefce = t770;
    *(uint8_t*)0x7fff001fefcd = t771;
    *(uint8_t*)0x7fff001fefcc = t772;
    *(uint8_t*)0x7fff001fefcb = t773;
    *(uint8_t*)0x7fff001fefca = t774;
    *(uint8_t*)0x7fff001fefc9 = t775;
    *(uint64_t*)0x7fff001fefc8 = v9577;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t776;
    *(uint8_t*)0x7fff001fefc6 = t777;
    *(uint8_t*)0x7fff001fefc5 = t778;
    *(uint8_t*)0x7fff001fefc4 = t779;
    *(uint8_t*)0x7fff001fefc3 = t780;
    *(uint8_t*)0x7fff001fefc2 = t781;
    *(uint8_t*)0x7fff001fefc1 = t782;
    *(uint64_t*)0x7fff001fefc0 = v9633;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t783;
    *(uint8_t*)0x7fff001fefbe = t784;
    *(uint8_t*)0x7fff001fefbd = t785;
    *(uint8_t*)0x7fff001fefbc = t786;
    *(uint8_t*)0x7fff001fefbb = t787;
    *(uint8_t*)0x7fff001fefba = t788;
    *(uint8_t*)0x7fff001fefb9 = t789;
    *(uint64_t*)0x7fff001fefb8 = v9611;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t790;
    *(uint8_t*)0x7fff001fefb6 = t791;
    *(uint8_t*)0x7fff001fefb5 = t792;
    *(uint8_t*)0x7fff001fefb4 = t793;
    *(uint8_t*)0x7fff001fefb3 = t794;
    *(uint8_t*)0x7fff001fefb2 = t795;
    *(uint8_t*)0x7fff001fefb1 = t796;
    *(uint64_t*)0x7fff001fefb0 = v9761;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t797;
    *(uint8_t*)0x7fff001fef5e = t798;
    *(uint8_t*)0x7fff001fef5d = t799;
    *(uint8_t*)0x7fff001fef5c = t800;
    *(uint8_t*)0x7fff001fef5b = t801;
    *(uint8_t*)0x7fff001fef5a = t802;
    *(uint8_t*)0x7fff001fef59 = t803;
    *(uint64_t*)0x7fff001fef58 = v9882;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t804;
    *(uint8_t*)0x7fff001fefa6 = t805;
    *(uint8_t*)0x7fff001fefa5 = t806;
    *(uint8_t*)0x7fff001fefa4 = t807;
    *(uint8_t*)0x7fff001fefa3 = t808;
    *(uint8_t*)0x7fff001fefa2 = t809;
    *(uint8_t*)0x7fff001fefa1 = t810;
    *(uint64_t*)0x7fff001fefa0 = v9933;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xaade02e5c52dc5d4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t811;
    *(uint8_t*)0xaade02e5c52dc5d4 = t811;

    // 0xaade02e5c52dc5d6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t812;
    *(uint8_t*)0xaade02e5c52dc5d4 = t812;

    // 0xaade02e5c52dc5d8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t813;
    *(uint8_t*)0xaade02e5c52dc5d4 = t813;

    // 0xaade02e5c52dc5da: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t814;
    *(uint8_t*)0xaade02e5c52dc5d4 = t814;

    // 0xaade02e5c52dc5dc: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t815;
    *(uint8_t*)0xaade02e5c52dc5d4 = t815;

    // 0xaade02e5c52dc5de: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t816;
    *(uint8_t*)0xaade02e5c52dc5d4 = t816;

    // 0xaade02e5c52dc5e0: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t817;
    *(uint8_t*)0xaade02e5c52dc5d4 = t817;

    // 0xaade02e5c52dc5e2: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t818;
    *(uint8_t*)0xaade02e5c52dc5d4 = t818;

    // 0xaade02e5c52dc5e4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t819;
    *(uint8_t*)0xaade02e5c52dc5d4 = t819;

    // 0xaade02e5c52dc5e6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t820;
    *(uint8_t*)0xaade02e5c52dc5d4 = t820;

    // 0xaade02e5c52dc5e8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t821;
    *(uint8_t*)0xaade02e5c52dc5d4 = t821;

    // 0xaade02e5c52dc5ea: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t822;
    *(uint8_t*)0xaade02e5c52dc5d4 = t822;

    // 0xaade02e5c52dc5ec: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t823;
    *(uint8_t*)0xaade02e5c52dc5d4 = t823;

    // 0xaade02e5c52dc5ee: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t824;
    *(uint8_t*)0xaade02e5c52dc5d4 = t824;

    // 0xaade02e5c52dc5f0: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t825;
    *(uint8_t*)0xaade02e5c52dc5d4 = t825;

    // 0xaade02e5c52dc5f2: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t826;
    *(uint8_t*)0xaade02e5c52dc5d4 = t826;

    // 0xaade02e5c52dc5f4: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t827;
    *(uint8_t*)0xaade02e5c52dc5d4 = t827;

    // 0xaade02e5c52dc5f6: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t828;
    *(uint8_t*)0xaade02e5c52dc5d4 = t828;

    // 0xaade02e5c52dc5f8: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t829;
    *(uint8_t*)0xaade02e5c52dc5d4 = t829;

    // 0xaade02e5c52dc5fa: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t830;
    *(uint8_t*)0xaade02e5c52dc5d4 = t830;

    // 0xaade02e5c52dc5fc: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t831;
    *(uint8_t*)0xaade02e5c52dc5d4 = t831;

    // 0xaade02e5c52dc5fe: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t832;
    *(uint8_t*)0xaade02e5c52dc5d4 = t832;

    // 0xaade02e5c52dc600: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t833;
    *(uint8_t*)0xaade02e5c52dc5d4 = t833;

    // 0xaade02e5c52dc602: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t834;
    *(uint8_t*)0xaade02e5c52dc5d4 = t834;

    // 0xaade02e5c52dc604: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t835;
    *(uint8_t*)0xaade02e5c52dc5d4 = t835;

    // 0xaade02e5c52dc606: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t836;
    *(uint8_t*)0xaade02e5c52dc5d4 = t836;

    // 0xaade02e5c52dc608: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t837;
    *(uint8_t*)0xaade02e5c52dc5d4 = t837;

    // 0xaade02e5c52dc60a: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t838;
    *(uint8_t*)0xaade02e5c52dc5d4 = t838;

    // 0xaade02e5c52dc60c: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t839;
    *(uint8_t*)0xaade02e5c52dc5d4 = t839;

    // 0xaade02e5c52dc60e: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t840;
    *(uint8_t*)0xaade02e5c52dc5d4 = t840;

    // 0xaade02e5c52dc610: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t841;
    *(uint8_t*)0xaade02e5c52dc5d4 = t841;

    // 0xaade02e5c52dc612: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t842;
    *(uint8_t*)0xaade02e5c52dc5d4 = t842;

    // 0xaade02e5c52dc614: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t843;
    *(uint8_t*)0xaade02e5c52dc5d4 = t843;

    // 0xaade02e5c52dc616: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t844;
    *(uint8_t*)0xaade02e5c52dc5d4 = t844;

    // 0xaade02e5c52dc618: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t845;
    *(uint8_t*)0xaade02e5c52dc5d4 = t845;

    // 0xaade02e5c52dc61a: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t846;
    *(uint8_t*)0xaade02e5c52dc5d4 = t846;

    // 0xaade02e5c52dc61c: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t847;
    *(uint8_t*)0xaade02e5c52dc5d4 = t847;

    // 0xaade02e5c52dc61e: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t848;
    *(uint8_t*)0xaade02e5c52dc5d4 = t848;

    // 0xaade02e5c52dc620: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t849;
    *(uint8_t*)0xaade02e5c52dc5d4 = t849;

    // 0xaade02e5c52dc622: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t850;
    *(uint8_t*)0xaade02e5c52dc5d4 = t850;

    // 0xaade02e5c52dc624: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t851;
    *(uint8_t*)0xaade02e5c52dc5d4 = t851;

    // 0xaade02e5c52dc626: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t852;
    *(uint8_t*)0xaade02e5c52dc5d4 = t852;

    // 0xaade02e5c52dc628: add byte ptr [rax], al
    *(uint8_t*)0xaade02e5c52dc5d4 = t853;
    *(uint8_t*)0xaade02e5c52dc5d4 = t853;
```
